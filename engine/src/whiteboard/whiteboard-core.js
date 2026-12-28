import { clamp01, lerp, lerp2, getEasing, fadeWindow, parseCoordString } from '../core/math.js';
import {
  hashSeed,
  makeRng,
  drawSketchLine,
  drawSketchArrow,
  drawSketchCircle,
  drawSketchX,
  drawSketchPlayer,
  drawMarkerHand,
  drawWhiteboardEraser
} from './sketch-draw.js';
import { opensTight, planOpening, openingAmount, openingTransform, drawnPlayerHeight, OPEN_END_SEC } from './opening.js';
import { drawScriptOverlay } from './script-overlays.js';
import { getVenueViewport, createWhiteboardMapper, drawWhiteboardVenue } from './venues.js';

const WIDTH = 1080;
const HEIGHT = 1920;

const BALL_FLIGHT_TYPES = new Set([
  'pass', 'pass_ground', 'through_pass', 'cross_ground', 'cutback', 'bounce_pass',
  'skip_pass', 'switch_pass', 'chest_pass', 'groundstroke', 'passing_shot', 'throw', 'snap', 'shot', 'jump_shot'
]);
const BALL_POSSESS_TYPES = new Set([
  'carry', 'carry_inside', 'carry_wide', 'carry_forced_wide', 'counter_carry', 'carry_deep', 'dribble', 'dribble_in_place',
  'drive', 'drive_off_screen', 'baseline_drive', 'retreat_dribble', 'receive', 'receive_open_body', 'receive_on_the_move',
  'touch_turn', 'turn_and_carry', 'turn_with_ball', 'knock_past_inside', 'catch', 'handoff', 'inside_run', 'tackle',
  'interception', 'deflection', 'groundstroke_contact'
]);
const NON_MOTION_TYPES = new Set([
  'idle', 'highlight', 'freeze_frame', 'pre_snap_set', 'scan_head_turn', 'pit_stop', 'pass_attempt_fails', 'groundstroke_contact'
]);

// Subtle tactile whiteboard paper background texture cached once
function createPaperCanvas() {
  const c = document.createElement('canvas');
  c.width = WIDTH; c.height = HEIGHT;
  const ctx = c.getContext('2d');
  ctx.fillStyle = '#FAF8F2';
  ctx.fillRect(0, 0, WIDTH, HEIGHT);

  // Subtle dot-grid coaching notebook texture
  ctx.fillStyle = 'rgba(24, 24, 27, 0.055)';
  for (let x = 24; x < WIDTH; x += 36) {
    for (let y = 24; y < HEIGHT; y += 36) {
      ctx.fillRect(x, y, 2, 2);
    }
  }
  const rng = makeRng(2027);
  for (let i = 0; i < 9000; i++) {
    ctx.fillStyle = rng() > 0.5 ? 'rgba(180, 165, 140, 0.045)' : 'rgba(255, 255, 255, 0.06)';
    ctx.fillRect(rng() * WIDTH, rng() * HEIGHT, 3, 2);
  }
  // Gentle warm studio vignette
  const v = ctx.createRadialGradient(WIDTH / 2, HEIGHT / 2, 420, WIDTH / 2, HEIGHT / 2, 1180);
  v.addColorStop(0, 'rgba(250,248,242,0)');
  v.addColorStop(1, 'rgba(148,136,115,0.16)');
  ctx.fillStyle = v;
  ctx.fillRect(0, 0, WIDTH, HEIGHT);
  return c;
}

function buildTimeRemapper(production, audioSync) {
  if (!audioSync || !Array.isArray(audioSync.scene_map) || audioSync.scene_map.length === 0) {
    return { remap: (tp) => tp, durationSec: production.duration_sec };
  }
  const map = audioSync.scene_map;
  function remap(tProd) {
    for (const seg of map) {
      if (tProd <= seg.prod_end + 0.0001) {
        const span = Math.max(0.0001, seg.prod_end - seg.prod_start);
        return seg.real_start + clamp01((tProd - seg.prod_start) / span) * (seg.real_end - seg.real_start);
      }
    }
    const last = map[map.length - 1];
    return last.real_end + (tProd - last.prod_end);
  }
  return { remap, durationSec: audioSync.duration_sec || production.duration_sec };
}

function formatKineticWhiteboardCaption(text, progress = 0) {
  if (!text) return '';
  const words = text.trim().split(/\s+/);
  if (!words.length) return '';
  const activeIdx = Math.min(words.length - 1, Math.floor(progress * words.length));
  return words
    .map((w, i) => (i === activeIdx ? `<span class="kw-active">${w}</span>` : i < activeIdx ? `<span class="kw-spoken">${w}</span>` : `<span class="kw-next">${w}</span>`))
    .join(' ');
}

function drawSketchBall(ctx, x, y, sport, scale = 1, trailPts = []) {
  // Hand-drawn dotted motion trail behind ball!
  if (trailPts.length > 0) {
    ctx.save();
    trailPts.forEach((pt, idx) => {
      const f = 1 - idx / trailPts.length;
      ctx.globalAlpha = 0.52 * f;
      ctx.fillStyle = sport === 'tennis' ? '#A3E635' : sport === 'basketball' ? '#F97316' : '#2563EB';
      ctx.beginPath();
      ctx.arc(pt.x, pt.y, (3 + 7 * f) * scale, 0, Math.PI * 2);
      ctx.fill();
    });
    ctx.restore();
  }

  ctx.save();
  const r = (sport === 'tennis' ? 11 : 13.5) * scale;
  ctx.fillStyle = sport === 'tennis' ? '#D9F99D' : sport === 'basketball' ? '#FB923C' : sport === 'american_football' ? '#92400E' : '#FFFFFF';
  ctx.strokeStyle = '#18181B';
  ctx.lineWidth = 3.5;
  ctx.beginPath();
  if (sport === 'american_football') {
    ctx.ellipse(x, y, r * 1.35, r * 0.85, -0.35, 0, Math.PI * 2);
  } else {
    ctx.arc(x, y, r, 0, Math.PI * 2);
  }
  ctx.fill();
  ctx.stroke();

  if (sport === 'football') {
    ctx.fillStyle = '#18181B';
    ctx.beginPath(); ctx.arc(x, y, 4.2 * scale, 0, Math.PI * 2); ctx.fill();
  } else if (sport === 'tennis') {
    ctx.strokeStyle = '#16A34A'; ctx.lineWidth = 2.5;
    ctx.beginPath(); ctx.arc(x, y, r * 0.72, 0.3, 2.5); ctx.stroke();
  }
  ctx.restore();
}

async function boot() {
  const params = new URLSearchParams(window.location.search);
  const epId = params.get('ep') || 'EP007';
  const lang = (params.get('lang') || 'es').toLowerCase();
  const isThumb = params.get('thumb') === '1';

  const prodResp = await fetch(`/episodes/${epId}/production.json`);
  if (!prodResp.ok) throw new Error(`Missing episodes/${epId}/production.json`);
  const production = await prodResp.json();

  let audioSync = null;
  if (lang !== 'clean') {
    const syncResp = await fetch(`/renders/${epId}/audio/sync_${lang.toUpperCase()}.json`);
    if (syncResp.ok) audioSync = await syncResp.json();
  }

  const fps = production.fps || 30;
  const { remap, durationSec } = buildTimeRemapper(production, audioSync);
  const totalFrames = Math.ceil(durationSec * fps);

  const baseFov = production.scenes?.[0]?.camera?.fov_deg_vertical || 54;
  const vp = getVenueViewport(production.sport, isThumb);
  const mapToBoard = createWhiteboardMapper(production.sport, vp, baseFov);
  // Covers only: vertical pan that centres the play on half-court boards (0 in the video)
  let coverPanY = 0;
  const toScreen = (x, y, fx, fy, z) => {
    const p = mapToBoard(x, y, fx, fy, z);
    const q = { x: p.x, y: p.y + coverPanY };
    return openShot ? openShot.map(q) : q;
  };
  const pScale = production.sport === 'tennis' ? 1.35 : production.sport === 'basketball' ? 1.15 : 0.96;
  // First two seconds of "OPEN TIGHT" scripts: { k, map } close-up on the duel, null the rest of the time
  const openTight = !isThumb && opensTight(production);
  let openShot = null;
  const up = (n) => n * (openShot ? openShot.k : 1); // sizes that must grow with the close-up
  const paperCanvas = createPaperCanvas();
  const canvas = document.getElementById('wb-canvas');
  const ctx = canvas.getContext('2d');

  // Team lookup
  const teamsMap = {};
  for (const tm of production.teams || []) teamsMap[tm.id] = tm;
  const playerIds = production.players.map((p) => p.id);
  const playerSet = new Set(playerIds);
  // The defending unit, for overlays aimed at "defense" or "block"
  const defenseIds = production.players.filter((p) => /defen/i.test(teamsMap[p.team]?.name_en || '')).map((p) => p.id);

  // Pre-compile scene tracks in normalized 0..100 space
  const scenes = production.scenes.map((sc, sIdx) => {
    const startT = remap(sc.start_sec);
    const endT = remap(sc.end_sec);
    const nextScene = production.scenes[sIdx + 1] || null;
    const initNorm = {};
    for (const p of production.players) initNorm[p.id] = sc.initial_state?.positions?.[p.id] || p.initial_position;

    const actorMoves = {};
    for (const pid of playerIds) actorMoves[pid] = [];
    const running = { ...initNorm };
    const ballFlights = [];
    const possessorChanges = [];
    const scanEvents = [];
    let rewindEv = null;

    const sorted = [...(sc.events || [])].sort((a, b) => a.time_sec - b.time_sec);
    for (const ev of sorted) {
      const t0 = remap(ev.time_sec);
      const t1 = remap(ev.time_sec + Math.max(0, ev.duration_sec || 0));
      if (ev.type === 'rewind') { rewindEv = { t0, t1: Math.max(t0 + 0.35, t1) }; continue; }
      if (ev.type === 'scan_head_turn' && ev.actor_id) { scanEvents.push({ actorId: ev.actor_id, t0, t1: Math.max(t0 + 0.35, t1) }); continue; }
      if (BALL_FLIGHT_TYPES.has(ev.type)) {
        const fromPt = ev.from || (ev.actor_id ? running[ev.actor_id] : null);
        const toPt = ev.to || (ev.target_id ? running[ev.target_id] : fromPt);
        if (fromPt && toPt) {
          ballFlights.push({ t0, t1: Math.max(t0 + 0.18, t1), from: fromPt, to: toPt, nextHolder: ev.target_id || null });
        }
        continue;
      }
      if (ev.actor_id && playerSet.has(ev.actor_id)) {
        if (BALL_POSSESS_TYPES.has(ev.type)) {
          possessorChanges.push({ t: t0, holder: ev.type === 'handoff' && ev.target_id ? ev.target_id : ev.actor_id });
        }
        if (ev.to && !NON_MOTION_TYPES.has(ev.type)) {
          const fromPt = ev.from || running[ev.actor_id];
          actorMoves[ev.actor_id].push({ t0, t1: Math.max(t0 + 0.08, t1), from: fromPt, to: ev.to });
          running[ev.actor_id] = ev.to;
        }
      }
    }

    const rewindTarget = {};
    if (rewindEv && nextScene?.initial_state?.positions) {
      for (const pid of playerIds) rewindTarget[pid] = nextScene.initial_state.positions[pid] || initNorm[pid];
    }

    return { raw: sc, startT, endT, initNorm, actorMoves, ballFlights, possessorChanges, scanEvents, rewindEv, rewindTarget };
  });

  const allOverlays = [];
  for (let sIdx = 0; sIdx < production.scenes.length; sIdx++) {
    const sc = production.scenes[sIdx];
    const isLastScene = sIdx === production.scenes.length - 1;
    for (const ov of sc.overlays || []) {
      allOverlays.push({
        ...ov,
        startT: remap(ov.start_sec),
        endT: isLastScene && ov.end_sec >= sc.end_sec - 0.15 ? durationSec + 0.1 : remap(ov.end_sec)
      });
    }
  }

  let captions = [];
  if (lang !== 'clean') {
    if (audioSync?.captions) captions = audioSync.captions;
    else {
      const k = lang === 'es' ? 'caption_cues_es' : 'caption_cues_en';
      for (const sc of production.scenes) {
        for (const c of sc[k] || []) captions.push({ start: remap(c.start_sec), end: remap(c.end_sec), text: c.text });
      }
    }
  }

  // DOM handles
  const brandTextEl = document.getElementById('brand-text');
  const brandDotEl = document.getElementById('brand-dot');
  const sectionEl = document.getElementById('section-chip');
  const tagsLayer = document.getElementById('tags-layer');
  const cardsLayer = document.getElementById('cards-layer');
  const hookEl = document.getElementById('hook-headline');
  const followEl = document.getElementById('follow-card');
  const sourceEl = document.getElementById('source-chip');
  const textOf = (ov) => (lang === 'es' ? (ov.text_es || ov.text_en || '') : (ov.text_en || ov.text_es || ''));
  const hookOverlay = allOverlays.find((o) => o.type === 'hook_headline_xl');
  const unhandled = new Set();
  const captionEl = document.getElementById('caption-text');
  const ctaEl = document.getElementById('cta-pill');
  const progressFill = document.getElementById('progress-fill');

  if (production.sport !== 'football') brandDotEl.style.background = '#F97316';
  if (isThumb) {
    document.querySelector('.top-bar').style.display = 'none';
    document.getElementById('caption-wrap').style.display = 'none';
    const title = lang === 'es' ? (production.title_es || production.title_en) : production.title_en;
    // The cover carries the same words as the headline of the first frame
    const parts = hookOverlay ? textOf(hookOverlay).split('\n') : title.split(':');
    document.getElementById('thumb-pill').textContent = production.sport === 'football'
      ? (lang === 'es' ? 'PITCH IQ · PIZARRA TÁCTICA' : 'PITCH IQ · TACTICAL BOARD')
      : `SPORT IQ · ${production.sport.replace(/_/g, ' ').toUpperCase()}`;
    document.getElementById('thumb-title').textContent = parts[0].trim();
    document.getElementById('thumb-sub').textContent = (parts[1] || (lang === 'es' ? 'EXPLICADO EN 30 SEGUNDOS' : 'DRAWN LIVE IN 30 SEC')).trim();
    document.getElementById('progress-track').style.display = 'none';
    const thumbBox = document.getElementById('thumb-overlay');
    thumbBox.style.display = 'flex';
    // Largest title that keeps the whole header inside its fixed box
    const titleEl = document.getElementById('thumb-title');
    await document.fonts.ready;
    for (let size = 104; size > 48; size -= 2) {
      titleEl.style.fontSize = `${size}px`;
      if (thumbBox.scrollHeight <= thumbBox.clientHeight && titleEl.scrollWidth <= thumbBox.clientWidth) break;
    }
  }

  if (hookOverlay && !isThumb && lang !== 'clean') {
    const [big, small] = textOf(hookOverlay).split('\n');
    const bigEl = document.getElementById('hook-big');
    bigEl.textContent = big;
    document.getElementById('hook-small').textContent = small || '';
    hookEl.style.display = 'flex';
    await document.fonts.ready;
    for (let size = 118; size > 60; size -= 2) {
      bigEl.style.fontSize = `${size}px`;
      if (bigEl.scrollWidth <= hookEl.clientWidth) break;
    }
  }

  // Pick an iconic hero frame where a tactical arrow or key play is active
  const heroArrow = allOverlays.find((o) =>
    (o.type || '').includes('green') && ((o.type || '').includes('arrow') || (o.type || '').includes('line_dashed') || (o.type || '').includes('line_solid') || (o.type || '').includes('bisector'))
  ) || allOverlays.find((o) => (o.type || '').includes('pass_arc') || (o.type || '').includes('arrow') || (o.type || '').includes('line_dashed'));
  const thumbTime = heroArrow
    ? Math.min(durationSec - 1, heroArrow.startT + Math.min(1.1, (heroArrow.endT - heroArrow.startT) * 0.55))
    : Math.min(durationSec - 1, durationSec * 0.52);

  window.__EPISODE_META__ = {
    episode_id: production.episode_id,
    sport: production.sport,
    style: 'whiteboard',
    lang,
    fps,
    durationSec,
    totalFrames,
    thumbnailTimeSec: thumbTime
  };

  // Framed once from the first frame, so the close-up stays still while it holds
  let openPlan = null;
  const planFirstFrame = (sc) => {
    const { x: fx, y: fy } = sc.raw.camera?.target || { x: 50, y: 50 };
    const screen = Object.fromEntries(playerIds.map((pid) => [pid, toScreen(sc.initNorm[pid].x, sc.initNorm[pid].y, fx, fy, 1)]));
    const bp = sc.raw.initial_state?.ball_position;
    return planOpening(production, screen, bp ? toScreen(bp.x, bp.y, fx, fy, 1) : null, vp, pScale);
  };

  window.renderFrame = function renderFrame(frameIndex, fpsArg = fps) {
    const t = frameIndex / fpsArg;
    const dt = 0.035;

    let sc = scenes[0];
    for (const c of scenes) if (t >= c.startT - 0.0001) sc = c;
    const sceneU = clamp01((t - sc.startT) / Math.max(0.001, sc.endT - sc.startT));

    // Focus & lively subtle whiteboard zoom-in
    const tgt = sc.raw.camera?.target || { x: 50, y: 50 };
    const focusX = tgt.x;
    const focusY = tgt.y;
    const zoom = lerp(1.0, 1.07, getEasing('easeInOut')(sceneU));

    // 1. Paint tactile studio whiteboard paper
    ctx.drawImage(paperCanvas, 0, 0);

    // 3. Evaluate players in normalized space
    const evalPos = (time) => {
      const out = {};
      for (const pid of playerIds) {
        let pos = sc.initNorm[pid];
        if (sc.rewindEv && time >= sc.rewindEv.t0 && sc.rewindTarget[pid]) {
          const ru = getEasing('easeExpoOut')((time - sc.rewindEv.t0) / Math.max(0.01, sc.rewindEv.t1 - sc.rewindEv.t0));
          pos = { x: lerp(sc.initNorm[pid].x, sc.rewindTarget[pid].x, ru), y: lerp(sc.initNorm[pid].y, sc.rewindTarget[pid].y, ru) };
        } else {
          for (const m of sc.actorMoves[pid]) {
            if (time < m.t0) break;
            if (time <= m.t1) {
              const mu = getEasing('easeInOut')((time - m.t0) / Math.max(0.001, m.t1 - m.t0));
              pos = { x: lerp(m.from.x, m.to.x, mu), y: lerp(m.from.y, m.to.y, mu) };
            } else {
              pos = m.to;
            }
          }
        }
        out[pid] = pos;
      }
      return out;
    };

    const normNow = evalPos(t);
    openShot = null;
    if (openTight && t < OPEN_END_SEC) {
      openPlan ||= planFirstFrame(sc);
      openShot = openingTransform(openPlan, openingAmount(t), vp);
    }
    if (isThumb && (production.sport === 'basketball' || production.sport === 'american_football')) {
      const ys = playerIds.map((pid) => mapToBoard(normNow[pid].x, normNow[pid].y, focusX, focusY, zoom).y);
      coverPanY = vp.y + vp.h / 2 - (Math.min(...ys) + Math.max(...ys)) / 2;
    }

    // 2. Draw hand-inked venue (progressively sketches in during first 1.1s for immediate scroll-stop!)
    const venueDrawProg = isThumb || openTight ? 1 : clamp01(0.42 + (t / 1.15) * 0.58);
    drawWhiteboardVenue(ctx, production.sport, vp, toScreen, focusX, focusY, zoom, venueDrawProg);
    const normNext = evalPos(Math.min(durationSec, t + dt));
    const screenPlayers = {};
    for (const pid of playerIds) {
      screenPlayers[pid] = toScreen(normNow[pid].x, normNow[pid].y, focusX, focusY, zoom);
    }

    // 4. Evaluate ball + trail
    let ballScreen = null;
    let ballTrail = [];
    if (production.sport !== 'formula_1') {
      let flight = null;
      for (const bf of sc.ballFlights) {
        if (t >= bf.t0 && t <= bf.t1) { flight = bf; break; }
      }
      if (flight) {
        const u = clamp01((t - flight.t0) / Math.max(0.001, flight.t1 - flight.t0));
        const bx = lerp(flight.from.x, flight.to.x, u);
        const by = lerp(flight.from.y, flight.to.y, u);
        ballScreen = toScreen(bx, by, focusX, focusY, zoom);
        // Subtle loft arc height offset on canvas for tennis/throws!
        const arcLift = production.sport === 'tennis' ? Math.sin(u * Math.PI) * 44 : 0;
        ballScreen = { x: ballScreen.x, y: ballScreen.y - arcLift };
        for (let k = 1; k <= 10; k++) {
          const tu = u - k * 0.035;
          if (tu >= 0) {
            const tp = toScreen(lerp(flight.from.x, flight.to.x, tu), lerp(flight.from.y, flight.to.y, tu), focusX, focusY, zoom);
            const tl = production.sport === 'tennis' ? Math.sin(tu * Math.PI) * 44 : 0;
            ballTrail.push({ x: tp.x, y: tp.y - tl });
          }
        }
      } else {
        let holder = sc.raw.initial_state?.ball_holder || null;
        for (const bf of sc.ballFlights) if (t > bf.t1) holder = bf.nextHolder;
        for (const pc of sc.possessorChanges) if (t >= pc.t) holder = pc.holder;
        if (holder && screenPlayers[holder]) {
          ballScreen = { x: screenPlayers[holder].x + up(22), y: screenPlayers[holder].y + up(8) };
        } else if (sc.raw.initial_state?.ball_position) {
          const bp = sc.raw.initial_state.ball_position;
          ballScreen = toScreen(bp.x, bp.y, focusX, focusY, zoom);
        }
      }
    }

    // 5. Draw pitch/court-layer hand-inked overlays & track active marker tip!
    let activeMarker = null; // { x, y, color }
    const playerRings = {};
    const domTags = [];
    const screenCards = [];
    let brandText = production.sport === 'football'
      ? (lang === 'es' ? 'PITCH IQ · PIZARRA' : 'PITCH IQ · BOARD')
      : `SPORT IQ · ${production.sport.toUpperCase()}`;
    let sectionText = '';
    let ctaText = '';
    let followText = '';
    let sourceText = '';
    let hookOpacity = 0;

    for (const ov of allOverlays) {
      if (t < ov.startT || t > ov.endT) continue;
      const op = fadeWindow(t, ov.startT, ov.endT, 0.18, true);
      const drawP = clamp01((t - ov.startT) / 0.65);
      const txt = textOf(ov);
      const tp = ov.type || '';
      const targetStr = String(ov.target || '');

      if (tp === 'brand_chip_top_left' && txt) { brandText = txt; continue; }
      if (tp === 'section_chip_top_left_2' && txt) { sectionText = txt; continue; }
      if (tp === 'cta_chip' && txt) { ctaText = txt; continue; }
      if (tp === 'hook_headline_xl') { hookOpacity = op; continue; }
      if (tp === 'follow_cta_card') { followText = txt; continue; }

      if (
        tp === 'title_card' || tp === 'question_card_center' || tp.startsWith('rule_line_') ||
        tp === 'trigger_flash_chip' || tp === 'prediction_card_lower_third' ||
        tp === 'countdown_3_2_1' || tp === 'length_compare_bars' || tp === 'net_height_label' ||
        (tp.startsWith('distance_bar_') && !targetStr.includes('->'))
      ) {
        screenCards.push({ type: tp, text: txt, opacity: op });
        continue;
      }

      const scripted = () => drawScriptOverlay({
        ctx, tp, target: targetStr, text: isThumb || lang === 'clean' ? '' : txt, op, drawP: isThumb ? 1 : drawP,
        players: screenPlayers, teams: { defense: defenseIds }, sport: production.sport, up,
        at: (x, y) => toScreen(x, y, focusX, focusY, zoom),
        tag: (x, y, text, variant) => domTags.push({ x, y, text, variant, opacity: op }),
        card: (text, kind) => {
          if (kind === 'source') sourceText = text;
          else screenCards.push({ type: kind === 'tray' ? tp : `script_${kind}`, text, opacity: op });
        }
      });
      // Two-way and whole-unit arrows, before the generic arrow branch below
      if (/^(split_arrows|two_arrow_icon|flow_arrows)/.test(tp) || (tp === 'arrow_orange' && targetStr === 'defense')) {
        if (scripted()) continue;
      }

      // Count chips (e.g. "5 v 4", "1 v 1", "5 v 6")
      if (tp.startsWith('count_chip')) {
        if (txt && !isThumb && lang !== 'clean') {
          const variant = tp.includes('green') ? 'green' : tp.includes('orange') ? 'red' : 'yellow';
          const ids = [...targetStr.matchAll(/\b([A-Z]\d+)\b/g)].map((m) => m[1]);
          if (ids.length >= 1 && screenPlayers[ids[0]]) {
            const p0 = screenPlayers[ids[0]];
            const p1 = ids[1] && screenPlayers[ids[1]] ? screenPlayers[ids[1]] : p0;
            domTags.push({ x: (p0.x + p1.x) / 2, y: Math.min(p0.y, p1.y) - 56, text: txt, variant, opacity: op });
          } else if (/left side/i.test(targetStr)) {
            const posL = toScreen(68, 22, focusX, focusY, zoom);
            domTags.push({ x: posL.x, y: posL.y, text: txt, variant, opacity: op });
          } else {
            screenCards.push({ type: tp, text: txt, opacity: op });
          }
        }
        continue;
      }

      // Picture-in-Picture Whiteboard Inset Boxes (EP013 weak_side_inset_top_right, EP014 pov_inset_top_right)
      if (tp === 'weak_side_inset_top_right' || tp === 'pov_inset_top_right') {
        const bw = 248;
        const bh = 176;
        const bx = vp.x + vp.w - bw - 18;
        const by = vp.y + 18;
        ctx.save();
        ctx.globalAlpha = op;
        ctx.fillStyle = 'rgba(250, 248, 242, 0.96)';
        ctx.strokeStyle = '#18181B';
        ctx.lineWidth = 4;
        ctx.beginPath();
        ctx.roundRect(bx, by, bw, bh, 16);
        ctx.fill();
        ctx.stroke();

        // Header bar inside inset
        ctx.fillStyle = '#18181B';
        ctx.beginPath();
        ctx.roundRect(bx + 10, by + 10, bw - 20, 32, 8);
        ctx.fill();
        ctx.fillStyle = '#FFE047';
        ctx.font = '900 17px -apple-system, BlinkMacSystemFont, sans-serif';
        ctx.textAlign = 'center';
        ctx.textBaseline = 'middle';
        ctx.fillText((txt || 'ZOOM').toUpperCase(), bx + bw / 2, by + 26);

        if (tp === 'weak_side_inset_top_right') {
          // Mini duel: A7 (blue) isolated vs D2 (orange) with open space arrow
          ctx.fillStyle = 'rgba(34, 197, 94, 0.16)';
          ctx.fillRect(bx + 16, by + 50, bw - 32, bh - 64);
          drawSketchPlayer(ctx, bx + 68, by + 126, { jerseyColor: '#2563EB', scale: 0.72, labelId: 'A7', sport: 'football', ringColor: '#16A34A', ringProgress: drawP });
          drawSketchPlayer(ctx, bx + 158, by + 102, { jerseyColor: '#EA580C', scale: 0.72, labelId: 'D2', sport: 'football' });
          drawSketchArrow(ctx, bx + 84, by + 120, bx + 194, by + 146, { color: '#16A34A', width: 5, dashed: true, progress: isThumb ? 1 : drawP, seed: 413, alpha: op });
        } else {
          // Defender POV eye-line toward attacker & ball
          drawSketchPlayer(ctx, bx + 64, by + 130, { jerseyColor: '#2563EB', scale: 0.74, labelId: 'A2', sport: 'football', ringColor: '#16A34A', ringProgress: drawP });
          drawSketchPlayer(ctx, bx + 174, by + 98, { jerseyColor: '#EA580C', scale: 0.74, labelId: 'B7', sport: 'football' });
          drawSketchBall(ctx, bx + 160, by + 118, 'football', 0.75);
          drawSketchLine(ctx, bx + 78, by + 112, bx + 162, by + 96, { color: '#16A34A', width: 4, dashed: true, progress: isThumb ? 1 : drawP, seed: 414, alpha: op });
        }
        ctx.restore();
        continue;
      }

      // Ground highlight circles / polygons
      if (tp.startsWith('ground_zone')) {
        const polyMatches = [...targetStr.matchAll(/\(\s*([\d.]+)\s*,\s*([\d.]+)\s*\)/g)];
        let center;
        let rx = 72, ry = 54;
        if (polyMatches.length >= 3) {
          const pts = polyMatches.map((m) => toScreen(parseFloat(m[1]), parseFloat(m[2]), focusX, focusY, zoom));
          const xs = pts.map((p) => p.x), ys = pts.map((p) => p.y);
          const minX = Math.min(...xs), maxX = Math.max(...xs), minY = Math.min(...ys), maxY = Math.max(...ys);
          center = { x: (minX + maxX) / 2, y: (minY + maxY) / 2 };
          rx = Math.max(46, (maxX - minX) * 0.54);
          ry = Math.max(40, (maxY - minY) * 0.54);
        } else {
          const coord = parseCoordString(targetStr);
          const pidMatch = targetStr.match(/\b([A-Z]\d+)\b/)?.[1];
          center = coord ? toScreen(coord.x, coord.y, focusX, focusY, zoom) : (screenPlayers[pidMatch || targetStr] || { x: vp.x + vp.w / 2, y: vp.y + vp.h / 2 });
        }
        const col = tp.includes('green') ? '#16A34A' : tp.includes('orange') ? '#EA580C' : '#2563EB';
        const fill = col === '#16A34A' ? 'rgba(34,197,94,0.20)' : col === '#EA580C' ? 'rgba(249,115,22,0.16)' : 'rgba(37,99,235,0.14)';
        const tip = drawSketchCircle(ctx, center.x, center.y, rx, ry, {
          color: col,
          fill,
          width: 5,
          progress: isThumb ? 1 : drawP,
          seed: hashSeed(tp + targetStr),
          alpha: op
        });
        if (txt && !isThumb && lang !== 'clean') {
          const variant = tp.includes('green') ? 'green' : tp.includes('orange') ? 'red' : 'white';
          domTags.push({ x: center.x, y: center.y - ry * 0.5, text: txt, variant, opacity: op });
        }
        if (!isThumb && drawP < 0.96 && tip) activeMarker = { x: tip.x, y: tip.y, color: col };
        continue;
      }

      // Blue Triangle Pressing Outline (EP015)
      if (tp === 'triangle_outline_blue') {
        const ids = [...targetStr.matchAll(/\b([A-Z]\d+)\b/g)].map((m) => m[1]);
        const pts = ids.map((id) => screenPlayers[id]).filter(Boolean);
        if (pts.length >= 3) {
          ctx.save();
          ctx.globalAlpha = op * 0.14;
          ctx.fillStyle = '#2563EB';
          ctx.beginPath();
          ctx.moveTo(pts[0].x, pts[0].y);
          pts.slice(1).forEach((p) => ctx.lineTo(p.x, p.y));
          ctx.closePath();
          ctx.fill();
          ctx.restore();
          for (let i = 0; i < pts.length; i++) {
            const p0 = pts[i], p1 = pts[(i + 1) % pts.length];
            drawSketchLine(ctx, p0.x, p0.y, p1.x, p1.y, {
              color: '#2563EB', width: 4.5, dashed: true, progress: isThumb ? 1 : drawP, seed: 520 + i, alpha: op * 0.92
            });
          }
        }
        continue;
      }

      // Stopwatch Icon (EP014, EP015)
      if (tp === 'stopwatch_icon') {
        const pid = targetStr.match(/\b([A-Z]\d+)\b/)?.[1];
        const p = screenPlayers[pid];
        if (p) {
          const sx = p.x + 36;
          const sy = p.y - 42;
          ctx.save();
          ctx.globalAlpha = op;
          ctx.fillStyle = '#FEF9C3';
          ctx.strokeStyle = '#18181B';
          ctx.lineWidth = 3.5;
          ctx.beginPath();
          ctx.arc(sx, sy, 18, 0, Math.PI * 2);
          ctx.fill();
          ctx.stroke();
          ctx.beginPath();
          ctx.moveTo(sx, sy - 18); ctx.lineTo(sx, sy - 24);
          ctx.moveTo(sx - 6, sy - 24); ctx.lineTo(sx + 6, sy - 24);
          ctx.moveTo(sx, sy); ctx.lineTo(sx, sy - 10);
          ctx.moveTo(sx, sy); ctx.lineTo(sx + 8, sy + 4);
          ctx.stroke();
          ctx.restore();
          if (txt && !isThumb && lang !== 'clean') {
            domTags.push({ x: p.x, y: p.y - 68, text: txt, variant: 'yellow', opacity: op });
          }
        }
        continue;
      }

      // Tennis Geometry Overlays (EP017: two_lines_white, target_zone_white, bisector_line_green)
      if (tp === 'two_lines_white' || tp === 'bisector_line_green') {
        const origin = parseCoordString(targetStr) || { x: 86, y: 30 };
        const pOrigin = toScreen(origin.x, origin.y, focusX, focusY, zoom);
        const pLine = toScreen(10, 26, focusX, focusY, zoom);
        const pCross = toScreen(10, 74, focusX, focusY, zoom);
        const pMid = toScreen(10, 42, focusX, focusY, zoom);
        if (tp === 'two_lines_white') {
          drawSketchArrow(ctx, pOrigin.x, pOrigin.y, pLine.x, pLine.y, { color: '#1E3A5F', width: 5.5, dashed: true, progress: isThumb ? 1 : drawP, seed: 701, alpha: op });
          const tip = drawSketchArrow(ctx, pOrigin.x, pOrigin.y, pCross.x, pCross.y, { color: '#1E3A5F', width: 5.5, dashed: true, progress: isThumb ? 1 : drawP, seed: 702, alpha: op });
          if (!isThumb && drawP < 0.96 && tip) activeMarker = { x: tip.x, y: tip.y, color: '#1E3A5F' };
          if (txt && !isThumb && lang !== 'clean') {
            const pNet = toScreen(48, 50, focusX, focusY, zoom);
            domTags.push({ x: pNet.x, y: pNet.y - 20, text: txt, variant: 'white', opacity: op });
          }
        } else {
          drawSketchLine(ctx, pOrigin.x, pOrigin.y, pLine.x, pLine.y, { color: '#64748B', width: 3.5, dashed: true, progress: isThumb ? 1 : drawP, seed: 703, alpha: op * 0.55 });
          drawSketchLine(ctx, pOrigin.x, pOrigin.y, pCross.x, pCross.y, { color: '#64748B', width: 3.5, dashed: true, progress: isThumb ? 1 : drawP, seed: 704, alpha: op * 0.55 });
          const tip = drawSketchArrow(ctx, pOrigin.x, pOrigin.y, pMid.x, pMid.y, { color: '#16A34A', width: 7.5, progress: isThumb ? 1 : drawP, seed: 705, alpha: op });
          drawSketchCircle(ctx, pMid.x, pMid.y, 28, 22, { color: '#16A34A', fill: 'rgba(34,197,94,0.22)', width: 4.5, progress: isThumb ? 1 : drawP, seed: 706, alpha: op });
          if (!isThumb && drawP < 0.96 && tip) activeMarker = { x: tip.x, y: tip.y, color: '#16A34A' };
          if (txt && !isThumb && lang !== 'clean') {
            domTags.push({ x: pMid.x, y: pMid.y - 44, text: txt, variant: 'green', opacity: op });
          }
        }
        continue;
      }

      if (tp === 'target_zone_white') {
        const coord = parseCoordString(targetStr) || { x: 10, y: 50 };
        const c = toScreen(coord.x, coord.y, focusX, focusY, zoom);
        drawSketchCircle(ctx, c.x, c.y, 32, 24, { color: '#DC2626', fill: 'rgba(220,38,38,0.14)', width: 4.5, progress: isThumb ? 1 : drawP, seed: 709, alpha: op });
        if (txt && !isThumb && lang !== 'clean') {
          domTags.push({ x: c.x, y: c.y - 42, text: txt, variant: 'red', opacity: op });
        }
        continue;
      }

      // Vision cone / vision wedge / cover shadow (whiteboard highlighter wedge + dashed sightlines!)
      if (tp.startsWith('vision_cone') || tp.startsWith('vision_wedge') || tp === 'cover_shadow_grey') {
        const idMatches = [...targetStr.matchAll(/\b([A-Z]\d+)\b/g)].map((m) => m[1]);
        const anchorId = idMatches[0] || targetStr.split('->')[0].trim();
        const secondId = idMatches[1] || null;
        const p = screenPlayers[anchorId] || screenPlayers.D5 || screenPlayers.A6 || screenPlayers.D4;
        if (p) {
          ctx.save();
          const isGreen = tp.includes('green');
          const isRed = tp.includes('red');
          const isGrey = tp === 'cover_shadow_grey';
          ctx.globalAlpha = op * (isGrey ? 0.30 : 0.28);
          ctx.fillStyle = isGrey ? '#64748B' : isGreen ? '#22C55E' : isRed ? '#EF4444' : '#FACC15';

          let ang = ballScreen ? Math.atan2(ballScreen.y - p.y, ballScreen.x - p.x) : 0;
          let halfSpan = 0.50;
          let coneR = 205;
          if (/facing\s*-x/i.test(targetStr) || isRed) {
            ang = Math.PI;
            halfSpan = 0.42;
            coneR = 175;
          } else if (/side-on/i.test(targetStr) || isGreen) {
            ang = 0.12;
            halfSpan = 0.92;
            coneR = 235;
          } else if (isGrey && secondId && screenPlayers[secondId]) {
            ang = Math.atan2(screenPlayers[secondId].y - p.y, screenPlayers[secondId].x - p.x);
            halfSpan = 0.34;
            coneR = Math.min(260, Math.hypot(screenPlayers[secondId].x - p.x, screenPlayers[secondId].y - p.y) + 25);
          }

          ctx.beginPath();
          ctx.moveTo(p.x, p.y - 18);
          ctx.arc(p.x, p.y - 18, coneR, ang - halfSpan, ang + halfSpan);
          ctx.closePath();
          ctx.fill();
          ctx.globalAlpha = op * 0.60;
          ctx.strokeStyle = isGrey ? '#475569' : isGreen ? '#15803D' : isRed ? '#B91C1C' : '#CA8A04';
          ctx.lineWidth = 3.2;
          ctx.setLineDash([9, 8]);
          ctx.beginPath();
          ctx.moveTo(p.x, p.y - 18);
          ctx.lineTo(p.x + Math.cos(ang - halfSpan) * coneR, p.y - 18 + Math.sin(ang - halfSpan) * coneR);
          ctx.moveTo(p.x, p.y - 18);
          ctx.lineTo(p.x + Math.cos(ang + halfSpan) * coneR, p.y - 18 + Math.sin(ang + halfSpan) * coneR);
          ctx.stroke();
          ctx.restore();
        }
        continue;
      }

      // Chain / link connector (e.g. basketball help-the-helper X4->X2)
      if (tp === 'chain_icon') {
        const idMatches = [...targetStr.matchAll(/\b([A-Z]\d+)\b/g)].map((m) => m[1]);
        if (idMatches.length >= 2 && screenPlayers[idMatches[0]] && screenPlayers[idMatches[1]]) {
          const p0 = screenPlayers[idMatches[0]], p1 = screenPlayers[idMatches[1]];
          drawSketchLine(ctx, p0.x, p0.y, p1.x, p1.y, {
            color: '#EA580C', width: 5, dashed: true, progress: isThumb ? 1 : drawP, seed: hashSeed(targetStr), alpha: op * 0.9
          });
        }
        continue;
      }

      // Offside / LOS dashed line
      if (tp === 'offside_line_dashed_white' || tp === 'line_of_scrimmage') {
        const c = parseCoordString(targetStr);
        const xMatch = targetStr.match(/x\s*[:=]?\s*(\d+(?:\.\d+)?)/i);
        const xn = c ? c.x : (xMatch ? parseFloat(xMatch[1]) : (tp === 'offside_line_dashed_white' ? 81 : 30));
        const a = toScreen(xn, 4, focusX, focusY, zoom);
        const b = toScreen(xn, 96, focusX, focusY, zoom);
        drawSketchLine(ctx, a.x, a.y, b.x, b.y, {
          color: tp === 'line_of_scrimmage' ? '#2563EB' : '#DC2626',
          width: 4.5, dashed: true, progress: isThumb ? 1 : drawP, seed: 912, alpha: op * 0.85
        });
        continue;
      }

      // Hand-drawn arrows (ghost, run, pass, rotation, rush, release, tennis arc, AND player path curves!)
      if (tp.includes('arrow') || /^(run_|footstep)/.test(tp) || tp.includes('line_solid') || tp.includes('line_dashed') || tp.includes('pass_arc') || tp === 'ball_path_white_arc') {
        const col = tp.includes('green') ? '#16A34A'
          : tp.includes('red') ? '#DC2626'
          : tp.includes('orange') ? '#EA580C'
          : tp.includes('blue') ? '#2563EB'
          : tp.includes('grey') ? '#64748B'
          : '#18181B';
        const dashed = tp.includes('dashed') || tp.includes('ghost');

        const drawCurvedArcArrow = (p0, p1, seedTag) => {
          const mx = (p0.x + p1.x) / 2 - 48;
          const my = (p0.y + p1.y) / 2;
          const segs = 10;
          const pts = [];
          for (let k = 0; k <= segs; k++) {
            const u = k / segs;
            const iu = 1 - u;
            pts.push({
              x: iu * iu * p0.x + 2 * iu * u * mx + u * u * p1.x,
              y: iu * iu * p0.y + 2 * iu * u * my + u * u * p1.y
            });
          }
          const prog = isThumb ? 1 : drawP;
          const maxSeg = prog * segs;
          let lastTip = pts[0];
          for (let k = 0; k < segs; k++) {
            const localP = clamp01(maxSeg - k);
            if (localP <= 0) break;
            if (k === segs - 1 && localP > 0.35) {
              lastTip = drawSketchArrow(ctx, pts[k].x, pts[k].y, pts[k + 1].x, pts[k + 1].y, {
                color: col, width: 7.5, progress: localP, dashed, seed: hashSeed(seedTag + k), alpha: op
              }) || lastTip;
            } else {
              lastTip = drawSketchLine(ctx, pts[k].x, pts[k].y, pts[k + 1].x, pts[k + 1].y, {
                color: col, width: 7.5, progress: localP, dashed, seed: hashSeed(seedTag + k), alpha: op
              }) || lastTip;
            }
          }
          return lastTip;
        };

        const drawPlayerPathArrow = (pid, seedTag) => {
          const tSampleEnd = Math.min(sc.endT - 0.05, Math.max(ov.endT, sc.startT + 1.2));
          const steps = 10;
          const pts = [];
          for (let k = 0; k <= steps; k++) {
            const tk = lerp(ov.startT, tSampleEnd, k / steps);
            const pNorm = evalPos(tk)[pid];
            if (pNorm) pts.push(toScreen(pNorm.x, pNorm.y, focusX, focusY, zoom));
          }
          if (pts.length >= 2 && Math.hypot(pts[pts.length - 1].x - pts[0].x, pts[pts.length - 1].y - pts[0].y) > 12) {
            const progPath = isThumb ? 1 : clamp01((t - ov.startT) / Math.max(0.55, Math.min(1.25, (ov.endT - ov.startT) * 0.55)));
            const segCount = pts.length - 1;
            const maxSeg = progPath * segCount;
            let lastTip = pts[0];
            for (let k = 0; k < segCount; k++) {
              const localP = clamp01(maxSeg - k);
              if (localP <= 0) break;
              const isLast = k === segCount - 1;
              if (isLast && localP > 0.35) {
                lastTip = drawSketchArrow(ctx, pts[k].x, pts[k].y, pts[k + 1].x, pts[k + 1].y, {
                  color: col, width: 7.5, progress: localP, dashed, seed: hashSeed(seedTag + k), alpha: op
                }) || lastTip;
              } else {
                lastTip = drawSketchLine(ctx, pts[k].x, pts[k].y, pts[k + 1].x, pts[k + 1].y, {
                  color: col, width: 7.5, progress: localP, dashed, seed: hashSeed(seedTag + k), alpha: op
                }) || lastTip;
              }
            }
            if (!isThumb && progPath < 0.97 && lastTip) activeMarker = { x: lastTip.x, y: lastTip.y, color: col };
            return true;
          }
          return false;
        };

        const parts = targetStr.split('->');
        if (parts.length === 2) {
          const c1 = parseCoordString(parts[1]);
          const destId = parts[1].trim().match(/\b([A-Z]\d+)\b/)?.[1] || parts[1].trim();
          let p1 = c1 ? toScreen(c1.x, c1.y, focusX, focusY, zoom) : screenPlayers[destId];
          if (!p1 && /touchline/i.test(parts[1])) {
            p1 = toScreen(24, 96, focusX, focusY, zoom);
          }
          const srcTokens = parts[0].split(',').map((s) => s.trim()).filter(Boolean);
          let drewAny = false;
          for (const st of srcTokens) {
            const c0 = parseCoordString(st);
            const srcId = st.match(/\b([A-Z]\d+)\b/)?.[1] || st;
            const p0 = c0 ? toScreen(c0.x, c0.y, focusX, focusY, zoom) : screenPlayers[srcId];
            if (p0 && p1) {
              const tip = tp.includes('pass_arc')
                ? drawCurvedArcArrow(p0, p1, st + destId)
                : drawSketchArrow(ctx, p0.x, p0.y, p1.x, p1.y, {
                    color: col, width: 7.5, progress: isThumb ? 1 : drawP, dashed, seed: hashSeed(st + destId), alpha: op
                  });
              if (!isThumb && drawP < 0.96 && tip) activeMarker = { x: tip.x, y: tip.y, color: col };
              drewAny = true;
            }
          }
          if (!drewAny && srcTokens.length > 0) {
            const firstId = srcTokens[0].match(/\b([A-Z]\d+)\b/)?.[1] || srcTokens[0];
            if (screenPlayers[firstId]) drawPlayerPathArrow(firstId, targetStr);
          }
        } else {
          // Handles "A9 path", "A9 curved path", "X4 help", "O5,O6,O7"
          const pids = [...targetStr.matchAll(/\b([A-Z]\d+)\b/g)].map((m) => m[1]);
          for (const pid of pids) {
            if (screenPlayers[pid]) {
              const drew = drawPlayerPathArrow(pid, targetStr + pid);
              if (tp === 'body_shape_arrow_green') {
                const sp = screenPlayers[pid];
                drawSketchLine(ctx, sp.x - 26, sp.y + 14, sp.x + 26, sp.y - 12, {
                  color: '#16A34A', width: 5.5, progress: isThumb ? 1 : drawP, seed: 614, alpha: op
                });
              } else if (!drew && txt && !isThumb && lang !== 'clean') {
                domTags.push({ x: screenPlayers[pid].x, y: screenPlayers[pid].y - 58, text: txt, variant: 'green', opacity: op });
              }
            }
          }
          if (txt && pids[0] && screenPlayers[pids[0]] && tp === 'body_shape_arrow_green' && !isThumb && lang !== 'clean') {
            domTags.push({ x: screenPlayers[pids[0]].x, y: screenPlayers[pids[0]].y - 58, text: txt, variant: 'green', opacity: op });
          }
        }
        continue;
      }

      // Rings, Red X-outs, Eye-Slash Blind-Side icon, and Handwritten Callout Tags
      if (tp.includes('ring') || tp.includes('red_x') || tp.includes('label_chip') || tp.includes('ghost_label') || tp.includes('eye_slash')) {
        const firstId = targetStr.split(',')[0].trim();
        const variant = tp.includes('green') ? 'green'
          : (tp.includes('red') || tp.includes('orange')) ? 'red'
          : tp.includes('question') ? 'yellow' : 'white';

        if (screenPlayers[firstId]) {
          if (tp.includes('ring') || tp.includes('red_x') || tp.includes('green_check') || tp.includes('eye_slash')) {
            playerRings[firstId] = {
              color: variant === 'green' ? '#16A34A' : variant === 'red' ? '#DC2626' : '#2563EB',
              progress: isThumb ? 1 : drawP
            };
          }
          if (tp.includes('red_x')) {
            const tip = drawSketchX(ctx, screenPlayers[firstId].x, screenPlayers[firstId].y - 52, 22, isThumb ? 1 : drawP, op);
            if (!isThumb && drawP < 0.96 && tip) activeMarker = { x: tip.x, y: tip.y, color: '#DC2626' };
          }
          if (txt && !isThumb && lang !== 'clean') {
            domTags.push({ x: screenPlayers[firstId].x, y: screenPlayers[firstId].y - up(62), text: txt, variant, opacity: op });
          }
          continue;
        }
      }

      if (!scripted()) unhandled.add(`${tp} (${targetStr})`);
    }
    if (openShot) activeMarker = null; // no hand over the duel

    if (openShot) {
      ctx.save();
      ctx.beginPath();
      ctx.roundRect(vp.x - 14, vp.y - 14, vp.w + 28, vp.h + 28, 24);
      ctx.clip();
    }

    // 6. Draw all Expressive Sketch Players (sorted by screen Y for clean overlap depth!)
    const sortedPlayers = [...production.players].sort((a, b) => screenPlayers[a.id].y - screenPlayers[b.id].y);

    for (const pCfg of sortedPlayers) {
      const pid = pCfg.id;
      const sp = screenPlayers[pid];
      // Skip players outside the whiteboard viewport
      if (!openShot && (sp.x < vp.x - 10 || sp.x > vp.x + vp.w + 10 || sp.y < vp.y - 10 || sp.y > vp.y + vp.h + 10)) continue;

      const spN = toScreen(normNext[pid].x, normNext[pid].y, focusX, focusY, zoom);
      const vx = (spN.x - sp.x) / dt;
      const vy = (spN.y - sp.y) / dt;
      const speed = Math.hypot(vx, vy);
      const speedNorm = Math.min(1, speed / 180);

      // Eyes look at ball (or shoulder-check during scan_head_turn!)
      let lookAngle = ballScreen ? Math.atan2(ballScreen.y - sp.y, ballScreen.x - sp.x) : 0;
      for (const se of sc.scanEvents) {
        if (se.actorId === pid && t >= se.t0 && t <= se.t1) {
          lookAngle += Math.sin(((t - se.t0) / Math.max(0.01, se.t1 - se.t0)) * Math.PI) * 1.8;
        }
      }

      const tm = teamsMap[pCfg.team] || {};
      const isFaded = /faded\s*40%/i.test(pCfg.role_en || '');
      const ring = playerRings[pid];

      drawSketchPlayer(ctx, sp.x, sp.y, {
        jerseyColor: tm.kit_primary || '#2563EB',
        trimColor: tm.kit_secondary || '#FFFFFF',
        lookAngle,
        stridePhase: t * 13 + hashSeed(pid) * 0.001,
        speedNorm,
        scale: up(pScale),
        alpha: isFaded ? 0.42 : 1.0,
        labelId: pid,
        sport: production.sport,
        ringColor: ring?.color || null,
        ringProgress: ring?.progress ?? 1
      });
    }

    // 7. Draw Ball + Trail on top of players
    if (ballScreen) {
      drawSketchBall(ctx, ballScreen.x, ballScreen.y, production.sport, up(1.05), ballTrail);
    }
    if (openShot) ctx.restore();

    // 8. Draw Animated Felt Eraser during REWIND, OR Animated Marker Hand during active drawing!
    if (sc.rewindEv && t >= sc.rewindEv.t0 && t <= sc.rewindEv.t1 && !isThumb) {
      const ru = (t - sc.rewindEv.t0) / Math.max(0.01, sc.rewindEv.t1 - sc.rewindEv.t0);
      const ex = vp.x + vp.w * (0.15 + 0.7 * Math.abs(Math.sin(ru * Math.PI * 2.2)));
      const ey = vp.y + vp.h * (0.2 + 0.6 * ru);
      // Soft chalky wipe streak
      ctx.save();
      ctx.fillStyle = 'rgba(250, 248, 242, 0.48)';
      ctx.fillRect(vp.x, vp.y, vp.w, vp.h * Math.sin(ru * Math.PI) * 0.35);
      ctx.restore();
      drawWhiteboardEraser(ctx, ex, ey);
    } else if (activeMarker && !isThumb) {
      drawMarkerHand(ctx, activeMarker.x, activeMarker.y, activeMarker.color);
    } else if (t < 1.15 && !isThumb && !openTight) {
      // Opening 1.15s: marker hand finishes sketching the board frame for an irresistible 0-second hook!
      const u = t / 1.15;
      drawMarkerHand(ctx, vp.x + vp.w * (0.2 + 0.65 * u), vp.y + vp.h * (0.15 + 0.55 * Math.sin(u * Math.PI)), '#1F4B2C');
    }

    // 9. Update Editorial HUD (Tags, Rule Cards, Kinetic Highlighter Captions)
    progressFill.style.width = `${Math.min(100, (t / Math.max(0.01, durationSec)) * 100).toFixed(2)}%`;
    if (isThumb || lang === 'clean') return;

    brandTextEl.textContent = brandText;
    if (sectionText) {
      sectionEl.style.display = 'block';
      sectionEl.textContent = sectionText;
    } else {
      sectionEl.style.display = 'none';
    }

    hookEl.style.opacity = hookOpacity.toFixed(2);
    sourceEl.textContent = sourceText;
    sourceEl.style.display = sourceText ? 'block' : 'none';
    followEl.style.display = followText ? 'flex' : 'none';
    if (followText) {
      const [verb, ...rest] = followText.split(' · ');
      document.getElementById('follow-verb').textContent = verb;
      document.getElementById('follow-days').textContent = rest.join(' · ');
    }

    // Anti-overlap tags
    const placed = [];
    tagsLayer.innerHTML = domTags.map((tg) => {
      const half = Math.max(125, tg.text.length * 8 + 40);
      let cx = Math.max(half, Math.min(WIDTH - half, tg.x));
      let cy = Math.max(260, Math.min(1240, tg.y));
      for (const prev of placed) {
        if (Math.abs(cx - prev.x) < 170 && Math.abs(cy - prev.y) < 48) cy = Math.max(260, prev.y - 54);
      }
      placed.push({ x: cx, y: cy });
      return `<div class="wb-tag wb-tag-${tg.variant}" style="left:${cx.toFixed(1)}px;top:${cy.toFixed(1)}px;opacity:${tg.opacity.toFixed(2)}">${tg.text}</div>`;
    }).join('');

    const rules = screenCards.filter((c) => c.type.startsWith('rule_line_'));
    const others = screenCards.filter((c) => !c.type.startsWith('rule_line_'));
    const cardsHtml = [];
    const centerHtml = [];
    for (const c of others) {
      if (!c.text || hookOpacity > 0) continue; // the headline owns the top tray
      if (c.type === 'script_center') {
        centerHtml.push(`<div class="wb-card wb-card-center" style="opacity:${c.opacity.toFixed(2)}">${c.text}</div>`);
        continue;
      }
      if (c.type === 'script_split') {
        cardsHtml.push(`<div class="wb-split" style="opacity:${c.opacity.toFixed(2)}">${c.text.map((s) => `<div class="wb-card">${s}</div>`).join('')}</div>`);
        continue;
      }
      const cls = c.type.startsWith('distance_bar_green') ? 'wb-card wb-bar-green'
        : c.type.startsWith('distance_bar_red') ? 'wb-card wb-bar-red'
        : 'wb-card';
      cardsHtml.push(`<div class="${cls}" style="opacity:${c.opacity.toFixed(2)}">${c.text}</div>`);
    }
    if (rules.length) {
      const op = Math.max(...rules.map((r) => r.opacity));
      cardsHtml.push(`<div class="wb-card-rule" style="opacity:${op.toFixed(2)}">${rules.map((r) => `<div class="wb-rule-line">${r.text}</div>`).join('')}</div>`);
    }
    cardsLayer.innerHTML = cardsHtml.join('');
    tagsLayer.insertAdjacentHTML('beforeend', centerHtml.join(''));

    const activeCap = captions.find((c) => t >= c.start - 0.04 && t <= c.end + 0.08);
    if (activeCap) {
      const cp = clamp01((t - activeCap.start) / Math.max(0.08, activeCap.end - activeCap.start));
      captionEl.innerHTML = formatKineticWhiteboardCaption(activeCap.text, cp);
      captionEl.style.opacity = '1';
    } else {
      captionEl.innerHTML = '';
      captionEl.style.opacity = '0';
    }

    if (ctaText) {
      ctaEl.style.display = 'inline-block';
      ctaEl.textContent = ctaText;
    } else {
      ctaEl.style.display = 'none';
    }
  };

  // Facts the delivery check reads (engine/scripts/check-delivery.mjs)
  window.__DELIVERY__ = {
    openTight,
    unhandled: () => [...unhandled],
    playerHeightShare: () => up(drawnPlayerHeight(pScale)) / vp.h
  };

  window.renderFrame(0, fps);
  window.__ENGINE_READY__ = true;
}

boot().catch((err) => {
  console.error('WHITEBOARD_BOOT_ERROR:', err);
  window.__ENGINE_ERROR__ = String(err);
});
