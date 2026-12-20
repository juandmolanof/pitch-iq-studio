import fs from 'node:fs';
import path from 'node:path';
import http from 'node:http';
import { spawn, execFileSync } from 'node:child_process';
import { chromium } from 'playwright-core';

const REPO_ROOT = path.resolve(path.dirname(new URL(import.meta.url).pathname), '../..');
const args = process.argv.slice(2);
const getArg = (f, d) => { const i = args.indexOf(f); return i >= 0 ? args[i + 1] : d; };

const EP_ID = getArg('--ep', 'EP002');
const LANG = getArg('--lang', 'en').toLowerCase();
const VERSION = getArg('--version', 'v01');
const STYLE = getArg('--style', '3d').toLowerCase();
const STYLE_TAG = STYLE === 'whiteboard' ? '_WB' : '';
const IS_QA = args.includes('--qa');
const IS_THUMB = args.includes('--thumb');
const IS_DRAFT = !args.includes('--final');

const RENDER_DIR = path.join(REPO_ROOT, 'renders', EP_ID);
fs.mkdirSync(RENDER_DIR, { recursive: true });

const CHROME_EXEC =
  process.env.CHROME_PATH ||
  '/Users/juandi/Library/Caches/ms-playwright/chromium-1259/chrome-mac-arm64/Google Chrome for Testing.app/Contents/MacOS/Google Chrome for Testing';

const MIME = {
  '.html': 'text/html; charset=utf-8',
  '.js': 'application/javascript; charset=utf-8',
  '.mjs': 'application/javascript; charset=utf-8',
  '.json': 'application/json; charset=utf-8',
  '.css': 'text/css; charset=utf-8',
  '.png': 'image/png',
  '.jpg': 'image/jpeg'
};

function startServer() {
  return new Promise((resolve) => {
    const server = http.createServer((req, res) => {
      const cleanUrl = (req.url || '/').split('?')[0];
      const rel = cleanUrl === '/' ? 'engine/src/index.html' : cleanUrl.replace(/^\/+/, '');
      const fullPath = path.join(REPO_ROOT, rel);
      if (!fullPath.startsWith(REPO_ROOT) || !fs.existsSync(fullPath) || fs.statSync(fullPath).isDirectory()) {
        res.writeHead(404); res.end('Not Found'); return;
      }
      res.writeHead(200, { 'Content-Type': MIME[path.extname(fullPath)] || 'application/octet-stream' });
      fs.createReadStream(fullPath).pipe(res);
    });
    server.listen(0, '127.0.0.1', () => resolve({ server, port: server.address().port }));
  });
}

async function run() {
  const L = LANG.toUpperCase();
  const suffix = IS_DRAFT ? '_DRAFT' : '';
  const { server, port } = await startServer();

  const query = new URLSearchParams({
    ep: EP_ID,
    lang: LANG,
    draft: IS_DRAFT ? '1' : '0',
    thumb: IS_THUMB ? '1' : '0'
  });
  const entryHtml = STYLE === 'whiteboard' ? 'engine/src/whiteboard/index.html' : 'engine/src/index.html';
  const url = `http://127.0.0.1:${port}/${entryHtml}?${query.toString()}`;

  const browser = await chromium.launch({
    executablePath: fs.existsSync(CHROME_EXEC) ? CHROME_EXEC : undefined,
    headless: true,
    args: ['--no-sandbox', '--disable-setuid-sandbox', '--use-gl=angle', '--use-angle=metal', '--enable-webgl', '--ignore-gpu-blocklist', '--window-size=1080,1920']
  });
  const context = await browser.newContext({ viewport: { width: 1080, height: 1920 }, deviceScaleFactor: 1 });
  const page = await context.newPage();

  const consoleErrors = [];
  const pageErrors = [];
  page.on('console', (m) => { if (m.type() === 'error' || m.type() === 'warning') consoleErrors.push(`[${m.type()}] ${m.text()}`); });
  page.on('pageerror', (e) => pageErrors.push(String(e)));

  try {
    await page.goto(url, { waitUntil: 'networkidle' });
    await page.waitForFunction(() => window.__ENGINE_READY__ === true || window.__ENGINE_ERROR__, { timeout: 25000 });
    const bootErr = await page.evaluate(() => window.__ENGINE_ERROR__ || null);
    if (bootErr) throw new Error(bootErr);

    const meta = await page.evaluate(() => window.__EPISODE_META__);
    const fps = meta.fps || 30;
    const totalFrames = meta.totalFrames;

    if (IS_THUMB) {
      const f = Math.min(totalFrames - 1, Math.round(meta.thumbnailTimeSec * fps));
      await page.evaluate(({ frame, fpsVal }) => window.renderFrame(frame, fpsVal), { frame: f, fpsVal: fps });
      const out = path.join(RENDER_DIR, `thumbnail_${L}${STYLE_TAG}${suffix}.png`);
      await page.screenshot({ path: out, type: 'png' });
      console.log(`[${EP_ID} ${L}${STYLE_TAG}] Thumbnail -> ${out} (err=${consoleErrors.length + pageErrors.length})`);
    } else if (IS_QA) {
      const tmp = path.join(RENDER_DIR, `_qa_${L}${STYLE_TAG}`);
      const fDir = path.join(tmp, 'f'), lDir = path.join(tmp, 'l');
      fs.mkdirSync(fDir, { recursive: true }); fs.mkdirSync(lDir, { recursive: true });
      const fracs = [0, 0.09, 0.19, 0.29, 0.39, 0.49, 0.59, 0.69, 0.78, 0.86, 0.93, 0.98];
      const frames = fracs.map((fr) => Math.min(totalFrames - 1, Math.round(fr * (totalFrames - 1))));
      for (let i = 0; i < frames.length; i++) {
        const f = frames[i];
        await page.evaluate(({ frame, fpsVal }) => window.renderFrame(frame, fpsVal), { frame: f, fpsVal: fps });
        const raw = path.join(fDir, `f_${String(i + 1).padStart(2, '0')}.png`);
        await page.screenshot({ path: raw, type: 'png' });
        const sec = (f / fps).toFixed(1);
        execFileSync('ffmpeg', [
          '-y', '-i', raw,
          '-vf', `scale=420:-1,drawbox=x=0:y=0:w=260:h=34:color=black@0.75:t=fill,drawtext=text='${EP_ID} ${L}${STYLE_TAG} F${f} (${sec}s)':x=10:y=8:fontsize=18:fontcolor=white`,
          path.join(lDir, `l_${String(i + 1).padStart(2, '0')}.png`)
        ], { stdio: 'ignore' });
      }
      const sheet = path.join(RENDER_DIR, `preview_contact_sheet_${L}${STYLE_TAG}.png`);
      execFileSync('ffmpeg', ['-y', '-i', path.join(lDir, 'l_%02d.png'), '-vf', 'tile=4x3:padding=6:color=0x111518', sheet], { stdio: 'ignore' });
      fs.rmSync(tmp, { recursive: true, force: true });
      console.log(`[${EP_ID} ${L}${STYLE_TAG}] QA Sheet -> ${sheet} (err=${consoleErrors.length + pageErrors.length})`);
    } else {
      const outFile = LANG === 'clean'
        ? path.join(RENDER_DIR, `${EP_ID}_BASE_CLEAN_${VERSION}${STYLE_TAG}.mp4`)
        : path.join(RENDER_DIR, `${EP_ID}_${L}_${VERSION}${STYLE_TAG}${suffix}.mp4`);
      const styledAudio = path.join(RENDER_DIR, 'audio', `master_${L}${STYLE_TAG}.wav`);
      const audioFile = (STYLE_TAG && fs.existsSync(styledAudio))
        ? styledAudio
        : path.join(RENDER_DIR, 'audio', `master_${L}.wav`);

      const ffArgs = ['-y', '-f', 'image2pipe', '-vcodec', 'mjpeg', '-framerate', String(fps), '-i', 'pipe:0'];
      if (LANG !== 'clean' && fs.existsSync(audioFile)) {
        ffArgs.push('-i', audioFile, '-map', '0:v:0', '-map', '1:a:0', '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-shortest');
      } else {
        ffArgs.push('-map', '0:v:0', '-an');
      }
      ffArgs.push('-vf', 'format=yuv420p', '-c:v', 'libx264', '-preset', 'medium', '-crf', '18', '-pix_fmt', 'yuv420p', '-color_range', 'tv', '-movflags', '+faststart', outFile);

      const ff = spawn('ffmpeg', ffArgs, { stdio: ['pipe', 'ignore', 'pipe'] });
      let ffErr = '';
      ff.stderr.on('data', (d) => { ffErr += d.toString(); });

      const t0 = Date.now();
      for (let f = 0; f < totalFrames; f++) {
        await page.evaluate(({ frame, fpsVal }) => window.renderFrame(frame, fpsVal), { frame: f, fpsVal: fps });
        const buf = await page.screenshot({ type: 'jpeg', quality: 93 });
        if (!ff.stdin.write(buf)) await new Promise((r) => ff.stdin.once('drain', r));
      }
      ff.stdin.end();
      const code = await new Promise((r) => ff.on('close', r));
      if (code !== 0) throw new Error(`FFmpeg (${code}): ${ffErr.slice(-500)}`);
      console.log(`[${EP_ID} ${L}] MP4 (${totalFrames}f, ${((Date.now() - t0) / 1000).toFixed(1)}s) -> ${outFile} (err=${consoleErrors.length + pageErrors.length})`);
    }
    if (consoleErrors.length) console.error('Console:', consoleErrors);
    if (pageErrors.length) console.error('PageErrors:', pageErrors);
  } finally {
    await browser.close();
    server.close();
  }
}

run().catch((e) => { console.error(e); process.exit(1); });
