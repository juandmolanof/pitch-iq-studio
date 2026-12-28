// Delivery check: stops an episode whose opening, ending, language or cover breaks the production rules.
// Usage: node engine/scripts/check-delivery.mjs --eps EP019,EP020 [--script-only]
// Writes renders/EPxxx/first_frame_<LANG>_WB.png and last_frame_<LANG>_WB.png for the visual review.
import fs from 'node:fs';
import path from 'node:path';
import { REPO_ROOT, startServer, launchBrowser } from './browser.mjs';

const FIRST_EPISODE = 19; // EP013-EP018 were published with the previous opening
const args = process.argv.slice(2);
const eps = (args[args.indexOf('--eps') + 1] || '').split(',').map((s) => s.trim()).filter(Boolean);
const scriptOnly = args.includes('--script-only');

const DAYS = {
  football: { en: ['Monday', 'Wednesday', 'Friday'], es: ['lunes', 'miércoles', 'viernes'] },
  other: { en: ['Tuesday', 'Thursday', 'Saturday'] }
};
const MIN_PLAYER_SHARE = 0.35; // of the board height, on frame 0
const COVER_SAFE = { top: 270, bottom: 1510 };

function checkScript(prod, lang) {
  const errors = [];
  const first = prod.scenes[0];
  const last = prod.scenes[prod.scenes.length - 1];
  const text = (o) => (lang === 'es' ? o.text_es : o.text_en) || '';
  const hook = (first.overlays || []).find((o) => o.type === 'hook_headline_xl' && o.start_sec <= 0.001);
  if (!hook || !text(hook).trim()) errors.push('falta el titular XL (hook_headline_xl) desde el segundo 0');
  if (!/^OPEN TIGHT/i.test(first.camera?.movement || '')) errors.push('la primera escena no abre en primer plano (camera.movement OPEN TIGHT)');
  const follow = (last.overlays || []).find((o) => o.type === 'follow_cta_card');
  if (!follow || !text(follow).trim()) errors.push('falta la tarjeta de seguir (follow_cta_card) al final');
  const days = DAYS[prod.sport === 'football' ? 'football' : 'other'][lang] || [];
  const voice = last[`voiceover_${lang}`] || '';
  if (!(lang === 'es' ? /s[íi]guenos/i : /\bfollow\b/i).test(voice) || !days.every((d) => voice.includes(d))) {
    errors.push(`la voz del final no dice la línea de seguir con los días (${days.join(', ')})`);
  }
  if (lang === 'es') {
    for (const sc of prod.scenes) for (const o of sc.overlays || []) {
      if (o.text_en && !o.text_es) errors.push(`rótulo sin texto en español: "${o.text_en}" (${sc.id})`);
    }
  }
  if (/DRAFT|BORRADOR/i.test(JSON.stringify(prod.scenes.map((s) => s.overlays)))) errors.push('hay un rótulo DRAFT o BORRADOR');
  return errors;
}

async function openEpisode(browser, port, epId, lang, thumb) {
  const page = await browser.newPage({ viewport: { width: 1080, height: 1920 } });
  await page.goto(`http://127.0.0.1:${port}/engine/src/whiteboard/index.html?ep=${epId}&lang=${lang}&thumb=${thumb ? 1 : 0}`, { waitUntil: 'networkidle' });
  await page.waitForFunction(() => window.__ENGINE_READY__ || window.__ENGINE_ERROR__, { timeout: 25000 });
  const bootError = await page.evaluate(() => window.__ENGINE_ERROR__ || null);
  if (bootError) throw new Error(bootError);
  return page;
}

async function checkPicture(browser, port, epId, prod, lang) {
  const errors = [];
  const L = lang.toUpperCase();
  const dir = path.join(REPO_ROOT, 'renders', epId);
  fs.mkdirSync(dir, { recursive: true });

  const page = await openEpisode(browser, port, epId, lang, false);
  const start = await page.evaluate(() => {
    window.renderFrame(0);
    const el = document.getElementById('hook-headline');
    const big = document.getElementById('hook-big');
    return {
      headline: Number(getComputedStyle(el).opacity) > 0.95 && el.offsetHeight > 0 ? big.textContent : '',
      fits: big.scrollWidth <= el.clientWidth && document.getElementById('hook-small').offsetWidth <= el.clientWidth,
      players: window.__DELIVERY__.playerHeightShare()
    };
  });
  await page.screenshot({ path: path.join(dir, `first_frame_${L}_WB.png`) });
  if (!start.headline) errors.push('el titular no se ve en el fotograma 0');
  if (!start.fits) errors.push('el titular se sale de la pantalla');
  if (start.players < MIN_PLAYER_SHARE) errors.push(`los jugadores del fotograma 0 miden ${Math.round(start.players * 100)}% de la cancha (mínimo 35%)`);

  const end = await page.evaluate(() => {
    const { totalFrames, fps } = window.__EPISODE_META__;
    for (let f = 0; f < totalFrames; f += Math.round(fps / 3)) window.renderFrame(f);
    window.renderFrame(totalFrames - 2);
    const card = document.getElementById('follow-card');
    return { follow: card.offsetHeight > 0 ? card.textContent.trim() : '', unhandled: window.__DELIVERY__.unhandled() };
  });
  await page.screenshot({ path: path.join(dir, `last_frame_${L}_WB.png`) });
  if (!end.follow) errors.push('la tarjeta de seguir no se ve en el último fotograma');
  for (const u of end.unhandled) errors.push(`el motor no sabe dibujar: ${u}`);
  await page.close();

  const cover = await openEpisode(browser, port, epId, lang, true);
  const box = await cover.evaluate(() => {
    const parts = ['thumb-pill', 'thumb-title', 'thumb-sub'].map((id) => document.getElementById(id));
    const rects = parts.map((el) => el.getBoundingClientRect());
    return {
      top: Math.min(...rects.map((r) => r.top)),
      bottom: Math.max(...rects.map((r) => r.bottom)),
      left: Math.min(...rects.map((r) => r.left)),
      right: Math.max(...rects.map((r) => r.right)),
      title: parts[1].textContent
    };
  });
  await cover.close();
  if (box.top < COVER_SAFE.top - 1 || box.bottom > COVER_SAFE.bottom || box.left < 0 || box.right > 1080) errors.push('el texto de la portada se sale de la zona que muestran TikTok e Instagram');
  if (start.headline && box.title !== start.headline) errors.push('la portada no lleva el mismo texto que el titular');
  return errors;
}

if (!eps.length) {
  console.error('Usage: node engine/scripts/check-delivery.mjs --eps EP019,EP020 [--script-only]');
  process.exit(2);
}

let failed = 0;
const env = scriptOnly ? null : { ...(await startServer()), browser: await launchBrowser() };
try {
  for (const epId of eps) {
    if (parseInt(epId.slice(2), 10) < FIRST_EPISODE) {
      console.log(`[${epId}] Sin revisión: es anterior a EP0${FIRST_EPISODE}`);
      continue;
    }
    const prod = JSON.parse(fs.readFileSync(path.join(REPO_ROOT, 'episodes', epId, 'production.json'), 'utf8'));
    const locales = prod.required_locales || ['EN'];
    if (prod.sport !== 'football' && locales.join() !== 'EN') { failed++; console.error(`[${epId}] NO PASA: multideporte va solo en inglés`); }
    for (const loc of locales) {
      const lang = loc.toLowerCase();
      const errors = checkScript(prod, lang);
      if (env) errors.push(...await checkPicture(env.browser, env.port, epId, prod, lang));
      if (errors.length) failed++;
      console[errors.length ? 'error' : 'log'](`[${epId} ${loc}] ${errors.length ? 'NO PASA' : 'PASA'}${errors.map((e) => `\n  - ${e}`).join('')}`);
    }
  }
} finally {
  await env?.browser.close();
  env?.server.close();
}
process.exit(failed ? 1 : 0);
