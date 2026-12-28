import fs from 'node:fs';
import path from 'node:path';
import { execFileSync } from 'node:child_process';

const REPO_ROOT = path.resolve(path.dirname(new URL(import.meta.url).pathname), '../..');
const args = process.argv.slice(2);
const getArg = (f, d) => { const i = args.indexOf(f); return i >= 0 ? args[i + 1] : d; };

const EP_ID = getArg('--ep', 'EP002');
const VERSION = getArg('--version', 'v01');
const STYLE = getArg('--style', '3d').toLowerCase();
const STYLE_TAG = STYLE === 'whiteboard' ? '_WB' : '';
const REUSE_TTS = args.includes('--reuse-tts');
// kokoro = local Kokoro-82M (Apache-2.0, cleared for publishing) and the only provider allowed: every export is clean, so it could be published
const TTS_PROVIDER = (process.env.TTS_PROVIDER || 'kokoro').toLowerCase();
if (TTS_PROVIDER !== 'kokoro') {
  throw new Error('Only the approved Kokoro voices are allowed: unset TTS_PROVIDER (msedge-tts is not licensed for publishing)');
}
const KOKORO_PROFILES = {
  es: { voice: process.env.KOKORO_VOICE_ES || 'em_alex', lang: 'es-419', speed: '1.08' },
  football: { voice: process.env.KOKORO_VOICE_EN_FB || 'bm_george', lang: 'en-gb', speed: '1.08' },
  multisport: { voice: process.env.KOKORO_VOICE_EN_MS || 'am_michael', lang: 'en-us', speed: '1.08' }
};
const PROD_PATH = path.join(REPO_ROOT, 'episodes', EP_ID, 'production.json');
const RENDER_DIR = path.join(REPO_ROOT, 'renders', EP_ID);
const AUDIO_DIR = path.join(RENDER_DIR, 'audio');
const SFX_DIR = path.join(AUDIO_DIR, 'sfx');

fs.mkdirSync(SFX_DIR, { recursive: true });

function ffprobeDuration(filePath) {
  const out = execFileSync('ffprobe', [
    '-v', 'error', '-show_entries', 'format=duration', '-of', 'default=noprint_wrappers=1:nokey=1', filePath
  ], { encoding: 'utf8' }).trim();
  return parseFloat(out);
}

function formatSrtTime(sec) {
  const ms = Math.max(0, Math.round(sec * 1000));
  const h = Math.floor(ms / 3600000);
  const m = Math.floor((ms % 3600000) / 60000);
  const s = Math.floor((ms % 60000) / 1000);
  const rem = ms % 1000;
  return `${String(h).padStart(2, '0')}:${String(m).padStart(2, '0')}:${String(s).padStart(2, '0')},${String(rem).padStart(3, '0')}`;
}

function writeSrt(filePath, captions) {
  const blocks = captions.map((c, idx) => `${idx + 1}\n${formatSrtTime(c.start)} --> ${formatSrtTime(c.end)}\n${c.text}\n`);
  fs.writeFileSync(filePath, blocks.join('\n'), 'utf8');
}

function writeWav(filePath, samples, sampleRate = 48000) {
  const buffer = Buffer.alloc(44 + samples.length * 2);
  buffer.write('RIFF', 0);
  buffer.writeUInt32LE(36 + samples.length * 2, 4);
  buffer.write('WAVE', 8);
  buffer.write('fmt ', 12);
  buffer.writeUInt32LE(16, 16);
  buffer.writeUInt16LE(1, 20);
  buffer.writeUInt16LE(1, 22);
  buffer.writeUInt32LE(sampleRate, 24);
  buffer.writeUInt32LE(sampleRate * 2, 28);
  buffer.writeUInt16LE(2, 32);
  buffer.writeUInt16LE(16, 34);
  buffer.write('data', 36);
  buffer.writeUInt32LE(samples.length * 2, 40);
  for (let i = 0; i < samples.length; i++) {
    buffer.writeInt16LE(Math.round(Math.max(-1, Math.min(1, samples[i])) * 32767), 44 + i * 2);
  }
  fs.writeFileSync(filePath, buffer);
}

// Original procedural DSP SFX library across all 4 sports (zero third-party samples)
function ensureSfxLibrary() {
  const sr = 48000;
  const gen = (name, dur, fn) => {
    const len = Math.floor(sr * dur);
    const s = new Float32Array(len);
    for (let i = 0; i < len; i++) s[i] = fn(i / sr, dur);
    writeWav(path.join(SFX_DIR, `${name}.wav`), s, sr);
  };
  gen('kick', 0.22, (t) => (Math.sin(2 * Math.PI * (155 * Math.exp(-t * 22) + 52) * t) * Math.exp(-t * 28) * 0.85 + (Math.random() * 2 - 1) * Math.exp(-t * 140) * 0.32) * 0.72);
  gen('bounce', 0.18, (t) => Math.sin(2 * Math.PI * (220 * Math.exp(-t * 26) + 88) * t) * Math.exp(-t * 32) * 0.65);
  gen('swish', 0.45, (t) => (Math.random() * 2 - 1) * Math.sin(Math.min(1, t / 0.08) * Math.PI * 0.5) * Math.exp(-t * 7.5) * 0.42);
  gen('rewind', 0.68, (t, d) => {
    const u = t / d;
    const env = Math.sin(u * Math.PI) ** 1.3;
    const freq = 320 + 780 * Math.sin(u * Math.PI) ** 1.5;
    return Math.sin(2 * Math.PI * freq * t * 0.5) * env * 0.36;
  });
  gen('riser', 0.35, (t, d) => {
    const u = t / d;
    return Math.sin(2 * Math.PI * (260 + 520 * u * u) * t) * (u * (1 - u * 0.25)) * 0.28;
  });
  gen('ui_pop', 0.14, (t) => Math.sin(2 * Math.PI * (620 + 280 * Math.exp(-t * 45)) * t) * Math.exp(-t * 36) * 0.40);
  gen('chime', 0.55, (t) => (Math.sin(2 * Math.PI * 523.25 * t) + Math.sin(2 * Math.PI * 783.99 * t) * 0.6) * Math.sin(Math.min(1, t / 0.02) * Math.PI * 0.5) * Math.exp(-t * 6.5) * 0.26);
  gen('engine', 0.90, (t, d) => {
    const u = t / d;
    const f = 140 + 180 * Math.sin(u * Math.PI);
    return (Math.sin(2 * Math.PI * f * t) * 0.45 + Math.sin(2 * Math.PI * f * 2 * t) * 0.25) * Math.sin(u * Math.PI) * 0.32;
  });
  gen('pit_gun', 0.42, (t) => {
    const burst = Math.sin(2 * Math.PI * 18 * t) > 0 ? 1 : 0.25;
    return (Math.sin(2 * Math.PI * 820 * t) * 0.5 + (Math.random() * 2 - 1) * 0.25) * burst * Math.exp(-t * 5) * 0.35;
  });
  gen('whoosh', 0.26, (t, d) => {
    const u = t / d;
    const env = Math.sin(u * Math.PI) ** 1.6;
    const sweep = Math.sin(2 * Math.PI * (180 + 420 * u) * t) * 0.22;
    return (sweep + (Math.random() * 2 - 1) * 0.28) * env * 0.42;
  });
  gen('tennis_hit', 0.16, (t) => {
    const ping = Math.sin(2 * Math.PI * (340 * Math.exp(-t * 16) + 145) * t) * Math.exp(-t * 32);
    const snap = (Math.random() * 2 - 1) * Math.exp(-t * 90) * 0.38;
    return (ping * 0.78 + snap) * 0.75;
  });
  // Whiteboard ASMR tactile dry-erase marker scribble & felt eraser sweep (original DSP)
  gen('marker_draw', 0.34, (t, d) => {
    const u = t / d;
    const env = Math.sin(u * Math.PI) ** 0.75 * (0.65 + 0.35 * Math.sin(2 * Math.PI * 19 * t));
    const squeak = Math.sin(2 * Math.PI * (1550 + 380 * Math.sin(u * Math.PI * 2.2)) * t) * 0.22;
    const scratch = (Math.random() * 2 - 1) * 0.28 * Math.sin(2 * Math.PI * 1100 * t);
    return (squeak + scratch) * env * 0.34;
  });
  gen('eraser_wipe', 0.56, (t, d) => {
    const u = t / d;
    const strokeEnv = Math.sin(u * Math.PI) * (0.45 + 0.55 * Math.abs(Math.sin(u * Math.PI * 2.5)));
    const felt = (Math.random() * 2 - 1) * (0.35 + 0.25 * Math.sin(2 * Math.PI * 420 * t));
    const low = Math.sin(2 * Math.PI * (190 + 110 * u) * t) * 0.14;
    return (felt + low) * strokeEnv * 0.42;
  });
}

function mapSfxDescToFile(desc = '') {
  const d = desc.toLowerCase();
  if (/rewind|reverse/.test(d)) return 'rewind.wav';
  if (/riser|build/.test(d)) return 'riser.wav';
  if (/pit|gun|wrench|tyre|tire/.test(d)) return 'pit_gun.wav';
  if (/engine|car|pass-by|rev/.test(d)) return 'engine.wav';
  if (/racket|racquet|forehand|groundstroke|tennis|string/.test(d)) return 'tennis_hit.wav';
  if (/dribble|bounce|floor|sneaker/.test(d)) return 'bounce.wav';
  if (/swish|net|goal|score|catch/.test(d)) return 'swish.wav';
  if (/kick|pass|tackle|throw|snap|hit|pad/.test(d)) return 'kick.wav';
  if (/chime|rule|ding|swap|reveal|check|flash|trigger/.test(d)) return 'chime.wav';
  if (/ambience|bed/.test(d)) return null;
  return 'ui_pop.wav';
}

// v3.1 Original 112 BPM modern sports-doc percussive groove (100% original DSP synthesis, zero copyrighted music)
function generateAmbientBed(outPath, durationSec) {
  const sr = 48000;
  const len = Math.ceil(sr * durationSec);
  const s = new Float32Array(len);
  const beatDur = 60 / 112;
  const halfBeat = beatDur / 2;
  let pink = 0;
  for (let i = 0; i < len; i++) {
    const t = i / sr;
    const beatPos = (t % beatDur) / beatDur;
    const subPos = (t % halfBeat) / halfBeat;
    const beatIdx = Math.floor(t / beatDur);
    const roots = [73.42, 87.31, 65.41, 98.0];
    const root = roots[Math.floor(beatIdx / 4) % 4];
    // Punchy muted sports-doc kick on beats 1 & 3 (and subtle syncopated ghost kick)
    const isKick = (beatIdx % 2 === 0);
    const kick = isKick ? Math.sin(2 * Math.PI * (95 * Math.exp(-beatPos * 16) + 42) * (beatPos * beatDur)) * Math.exp(-beatPos * 14) * 0.42 : 0;
    // Crisp soft hi-hat pulse on 8th notes
    const n = Math.random() * 2 - 1;
    const hat = n * Math.exp(-subPos * 38) * (beatIdx % 2 === 1 ? 0.14 : 0.08);
    // Warm modern sub-bass + octave harmonic pulse
    const bass = Math.sin(2 * Math.PI * root * t) * (0.20 + 0.24 * Math.exp(-beatPos * 5.2));
    const pad = Math.sin(2 * Math.PI * (root * 2) * t) * 0.08;
    pink = pink * 0.96 + n * 0.04;
    const fade = Math.min(1, t / 0.5) * Math.min(1, Math.max(0, (durationSec - t) / 1.0));
    s[i] = (kick + hat + bass * 0.24 + pad * 0.12 + pink * 0.04) * fade;
  }
  writeWav(outPath, s, sr);
}

async function synthesizeLocale(production, locale) {
  const L = locale.toUpperCase();
  const l = locale.toLowerCase();
  const langDir = path.join(AUDIO_DIR, L);
  fs.mkdirSync(langDir, { recursive: true });

  // Approved Spanish voice profile for future football-es episodes: Gonzalo Enérgico
  // (es-CO-GonzaloNeural, rate +11%, pitch +4Hz; existing W51 videos stay untouched)
  const kokoro = l === 'es' ? KOKORO_PROFILES.es : KOKORO_PROFILES[production.sport === 'football' ? 'football' : 'multisport'];
  const voiceId = TTS_PROVIDER === 'kokoro' ? `kokoro-82m/${kokoro.voice}` : l === 'es'
    ? (process.env.TTS_VOICE_ES || 'es-CO-GonzaloNeural')
    : (production.sport === 'football'
      ? (process.env.TTS_VOICE_EN_FB || 'en-GB-RyanNeural')
      : (process.env.TTS_VOICE_EN_MS || 'en-US-GuyNeural'));
  const rate = l === 'es' ? (process.env.TTS_RATE_ES || '+11%') : '+5%';
  const pitch = l === 'es' ? (process.env.TTS_PITCH_ES || '+4Hz') : '+0Hz';

  async function synthWithRetry(outDir, rawText) {
    // Sanitize special unicode punctuation that can close Edge TTS WS prematurely
    const cleanText = rawText
      .replace(/[—–]/g, ', ')
      .replace(/[“”]/g, '"')
      .replace(/[‘’]/g, "'")
      .replace(/\s+/g, ' ')
      .trim();
    if (TTS_PROVIDER === 'kokoro') {
      const out = path.join(outDir, 'audio.wav');
      execFileSync(process.env.KOKORO_PYTHON || 'python3', [
        path.join(REPO_ROOT, 'engine/scripts/kokoro_tts.py'), kokoro.voice, kokoro.lang, kokoro.speed
      ], { input: JSON.stringify([{ text: cleanText, out }]), stdio: ['pipe', 'ignore', 'inherit'] });
      return out;
    }
    const { MsEdgeTTS, OUTPUT_FORMAT } = await import('msedge-tts');
    for (let attempt = 1; attempt <= 3; attempt++) {
      try {
        const tts = new MsEdgeTTS();
        await tts.setMetadata(voiceId, OUTPUT_FORMAT.AUDIO_24KHZ_96KBITRATE_MONO_MP3);
        const res = await tts.toFile(outDir, cleanText, { rate, pitch });
        return res.audioFilePath;
      } catch (err) {
        if (attempt === 3) throw err;
        console.warn(`  Retry ${attempt}/3 after TTS stream error: ${err.message}`);
        await new Promise((r) => setTimeout(r, 900 * attempt));
      }
    }
  }

  const sceneMap = [];
  const voiceClips = [];
  const captions = [];
  let cursor = 0;

  for (const sc of production.scenes) {
    const voText = (sc[`voiceover_${l}`] || '').trim();
    const rawCues = sc[`caption_cues_${l}`] || [];
    const plannedDur = sc.end_sec - sc.start_sec;
    const realStart = Number(cursor.toFixed(3));

    if (!voText) {
      const realEnd = Number((realStart + Math.max(0.8, plannedDur)).toFixed(3));
      sceneMap.push({ scene_id: sc.id, prod_start: sc.start_sec, prod_end: sc.end_sec, real_start: realStart, real_end: realEnd, vo_duration: 0 });
      cursor = realEnd;
      continue;
    }

    const cueDir = path.join(langDir, sc.id);
    fs.mkdirSync(cueDir, { recursive: true });
    const trimmedWav = path.join(langDir, `${sc.id}.wav`);
    if (REUSE_TTS && fs.existsSync(trimmedWav)) {
      console.log(`[${EP_ID} ${L}${STYLE_TAG}] ${sc.id} (reusing cached trimmed VO)`);
    } else {
      console.log(`[${EP_ID} ${L}${STYLE_TAG}] ${sc.id} (${voiceId})`);
      const audioFilePath = await synthWithRetry(cueDir, voText);
      execFileSync('ffmpeg', [
        '-y', '-i', audioFilePath,
        '-af', 'silenceremove=start_periods=1:start_silence=0.03:start_threshold=-42dB,areverse,silenceremove=start_periods=1:start_silence=0.05:start_threshold=-42dB,areverse,aresample=48000',
        '-ac', '1',
        trimmedWav
      ], { stdio: 'ignore' });
    }

    const voDur = ffprobeDuration(trimmedWav);
    const isRewind = (sc.events || []).some((e) => e.type === 'rewind');
    const prePad = isRewind ? 0.35 : 0.14;
    const postPad = isRewind ? 0.25 : 0.20;
    const voStart = Number((realStart + prePad).toFixed(3));
    const voEnd = Number((voStart + voDur).toFixed(3));
    const realDur = Math.max(voDur + prePad + postPad, Math.min(plannedDur * 1.05, voDur + prePad + postPad + 0.35));
    const realEnd = Number((realStart + realDur).toFixed(3));
    cursor = realEnd;

    sceneMap.push({ scene_id: sc.id, prod_start: sc.start_sec, prod_end: sc.end_sec, real_start: realStart, real_end: realEnd, vo_start: voStart, vo_end: voEnd, vo_duration: Number(voDur.toFixed(3)) });
    voiceClips.push({ wavPath: trimmedWav, start: voStart });

    if (rawCues.length > 0) {
      const weights = rawCues.map((c) => Math.max(4, c.text.replace(/\s+/g, '').length));
      const totalW = weights.reduce((a, b) => a + b, 0);
      let cCur = voStart;
      rawCues.forEach((c, i) => {
        const cEnd = i === rawCues.length - 1 ? voEnd : Number((cCur + (weights[i] / totalW) * voDur).toFixed(3));
        captions.push({ start: Number(cCur.toFixed(3)), end: cEnd, text: c.text });
        cCur = cEnd;
      });
    }
  }

  // Clamp total duration <= 58.5s (well inside 20–60s Shorts/Reels contract)
  const totalDuration = Number(Math.min(58.5, cursor + 0.85).toFixed(3));
  const remap = (tp) => {
    for (const seg of sceneMap) {
      if (tp <= seg.prod_end + 0.001) {
        const u = Math.max(0, Math.min(1, (tp - seg.prod_start) / Math.max(0.001, seg.prod_end - seg.prod_start)));
        return seg.real_start + u * (seg.real_end - seg.real_start);
      }
    }
    return totalDuration - 0.5;
  };

  const sfxEvents = [];
  let lastMarkerTime = -10;
  for (let sIdx = 0; sIdx < production.scenes.length; sIdx++) {
    const sc = production.scenes[sIdx];
    const isRewind = (sc.events || []).some((e) => e.type === 'rewind');
    // v3.1 Crisp subtle transition whoosh on scene changes (or eraser wipe on whiteboard rewind!)
    if (STYLE === 'whiteboard' && isRewind && sceneMap[sIdx]) {
      sfxEvents.push({ file: 'eraser_wipe.wav', time: Math.max(0, Number((sceneMap[sIdx].real_start + 0.04).toFixed(3))), gain: 0.44 });
    } else if (sIdx > 0 && !isRewind && sceneMap[sIdx]) {
      sfxEvents.push({ file: STYLE === 'whiteboard' ? 'marker_draw.wav' : 'whoosh.wav', time: Math.max(0, Number((sceneMap[sIdx].real_start - 0.02).toFixed(3))), gain: STYLE === 'whiteboard' ? 0.30 : 0.30 });
    }
    if (STYLE === 'whiteboard') {
      for (const ov of sc.overlays || []) {
        if (/arrow|line|arc|zone|bisector|triangle|inset|target_zone|two_lines/i.test(ov.type || '')) {
          const tDraw = Number(remap(ov.start_sec).toFixed(3));
          if (tDraw - lastMarkerTime >= 1.35) {
            sfxEvents.push({ file: 'marker_draw.wav', time: tDraw, gain: 0.28 });
            lastMarkerTime = tDraw;
          }
        }
      }
    }
    for (const s of sc.sfx || []) {
      const file = mapSfxDescToFile(s.desc || s.type || '');
      if (file && fs.existsSync(path.join(SFX_DIR, file))) {
        sfxEvents.push({ file, time: Number(remap(s.time_sec).toFixed(3)), gain: STYLE === 'whiteboard' ? 0.40 : 0.50 });
      }
    }
  }

  const bedPath = path.join(SFX_DIR, `bed_${L}.wav`);
  generateAmbientBed(bedPath, totalDuration);

  const inputs = ['-i', bedPath];
  const bedVol = STYLE === 'whiteboard' ? 0.17 : 0.22;
  const filterParts = [`[0:a]highpass=f=45,lowpass=f=5200,volume=${bedVol}[bed]`];
  const mixLabels = ['[bed]'];
  let idx = 1;

  for (const vc of voiceClips) {
    inputs.push('-i', vc.wavPath);
    const delayMs = Math.round(vc.start * 1000);
    filterParts.push(
      `[${idx}:a]highpass=f=85,equalizer=f=220:t=q:w=1.2:g=2.2,equalizer=f=3600:t=q:w=1.5:g=2.2,acompressor=threshold=-18dB:ratio=3:attack=8:release=100,volume=1.18,adelay=${delayMs}|${delayMs}[v${idx}]`
    );
    mixLabels.push(`[v${idx}]`);
    idx++;
  }
  for (const se of sfxEvents) {
    inputs.push('-i', path.join(SFX_DIR, se.file));
    const delayMs = Math.max(0, Math.round(se.time * 1000));
    filterParts.push(`[${idx}:a]volume=${se.gain},adelay=${delayMs}|${delayMs}[s${idx}]`);
    mixLabels.push(`[s${idx}]`);
    idx++;
  }

  const masterWav = path.join(AUDIO_DIR, `master_${L}${STYLE_TAG}.wav`);
  const masterMp3 = path.join(AUDIO_DIR, `master_${L}${STYLE_TAG}.mp3`);
  const filterComplex =
    filterParts.join(';') +
    `;${mixLabels.join('')}amix=inputs=${mixLabels.length}:duration=first:normalize=0,loudnorm=I=-16:TP=-1.5:LRA=11,aresample=48000[out]`;

  execFileSync('ffmpeg', [
    '-y', ...inputs,
    '-filter_complex', filterComplex,
    '-map', '[out]', '-ac', '2', '-t', String(totalDuration),
    masterWav
  ], { stdio: 'ignore' });

  execFileSync('ffmpeg', ['-y', '-i', masterWav, '-c:a', 'libmp3lame', '-b:a', '192k', masterMp3], { stdio: 'ignore' });

  const syncData = {
    episode_id: EP_ID,
    sport: production.sport,
    lang: L,
    voice_id: voiceId,
    voice_license_status: TTS_PROVIDER === 'kokoro' ? 'APACHE_2_0' : 'PROVISIONAL_NON_COMMERCIAL_DRAFT',
    fps: production.fps || 30,
    duration_sec: totalDuration,
    total_frames: Math.ceil(totalDuration * (production.fps || 30)),
    scene_map: sceneMap,
    captions
  };
  if (!REUSE_TTS || !fs.existsSync(path.join(AUDIO_DIR, `sync_${L}.json`))) {
    fs.writeFileSync(path.join(AUDIO_DIR, `sync_${L}.json`), JSON.stringify(syncData, null, 2));
  }

  const srtPath = path.join(RENDER_DIR, `${EP_ID}_${L}_${VERSION}.srt`);
  if (!REUSE_TTS || !fs.existsSync(srtPath)) {
    writeSrt(srtPath, captions);
  }
  console.log(`[${EP_ID} ${L}${STYLE_TAG}] Done -> ${totalDuration}s | ${sfxEvents.length} SFX -> ${masterWav}`);
}

const production = JSON.parse(fs.readFileSync(PROD_PATH, 'utf8'));
ensureSfxLibrary();
const reqLocales = production.required_locales || ['EN'];
if (REUSE_TTS) {
  for (const loc of reqLocales) {
    const syncPath = path.join(AUDIO_DIR, `sync_${loc.toUpperCase()}.json`);
    if (fs.existsSync(syncPath) && JSON.parse(fs.readFileSync(syncPath, 'utf8')).voice_license_status !== 'APACHE_2_0') {
      throw new Error(`${EP_ID} ${loc}: cached voice is not Kokoro; run again without --reuse-tts`);
    }
  }
}
for (const loc of reqLocales) {
  await synthesizeLocale(production, loc);
}
