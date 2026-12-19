import { clamp01, lerp, lerp2, lerp3, getEasing, fadeWindow, parseCoordString } from './math.js';

// Universal Multi-Sport Timeline Compiler (v3 + v1 compatible)
// Interprets Claude's production.json directly across Football, Basketball, American Football, Formula 1, and future sports!

const BALL_FLIGHT_TYPES = new Set([
  'pass', 'pass_ground', 'through_pass', 'cross_ground', 'cutback', 'bounce_pass',
  'skip_pass', 'groundstroke', 'throw', 'snap', 'shot', 'jump_shot'
]);

const BALL_POSSESS_TYPES = new Set([
  'carry', 'carry_inside', 'carry_wide', 'counter_carry', 'carry_deep', 'dribble', 'dribble_in_place',
  'drive', 'drive_off_screen', 'baseline_drive', 'retreat_dribble', 'receive', 'receive_open_body',
  'touch_turn', 'turn_and_carry', 'catch', 'handoff', 'inside_run', 'tackle', 'interception', 'groundstroke_contact'
]);

const NON_MOTION_TYPES = new Set([
  'idle', 'highlight', 'freeze_frame', 'pre_snap_set', 'scan_head_turn', 'pit_stop', 'pass_attempt_fails', 'groundstroke_contact'
]);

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

export function compileProductionTimeline(production, sportAdapter, lang = 'en', audioSync = null) {
  const { remap, durationSec } = buildTimeRemapper(production, audioSync);
  const normToW = (pt) => sportAdapter.normToWorld(pt.x, pt.y);
  const ballR = sportAdapter.ballRadius ?? 0.45;
  const playerIds = production.players.map((p) => p.id);
  const playerSet = new Set(playerIds);

  // Per-scene compiled motion, ball, rewind, scan, and camera tracks
  const scenesCompiled = production.scenes.map((sc, sIdx) => {
    const startT = remap(sc.start_sec);
    const endT = remap(sc.end_sec);
    const nextScene = production.scenes[sIdx + 1] || null;

    // Initial normalized positions for every actor in this scene
    const initNorm = {};
    for (const p of production.players) {
      initNorm[p.id] = sc.initial_state?.positions?.[p.id] || p.initial_position;
    }

    // Build per-actor motion segments inside this scene
    const actorMoves = {};
    const scanEvents = [];
    const kickEvents = [];
    const armRaiseEvents = [];
    const ballFlights = [];
    const possessorChanges = [];
    let rewindEv = null;

    for (const pid of playerIds) actorMoves[pid] = [];

    const sortedEvs = [...(sc.events || [])].sort((a, b) => a.time_sec - b.time_sec);
    const runningNorm = { ...initNorm };

    for (const ev of sortedEvs) {
      const t0 = remap(ev.time_sec);
      const t1 = remap(ev.time_sec + Math.max(0, ev.duration_sec || 0));

      if (ev.type === 'rewind') {
        rewindEv = { t0, t1: Math.max(t0 + 0.35, t1) };
        continue;
      }

      if (ev.type === 'scan_head_turn' && ev.actor_id) {
        scanEvents.push({ actorId: ev.actor_id, t0, t1: Math.max(t0 + 0.35, t1) });
        continue;
      }

      if (BALL_FLIGHT_TYPES.has(ev.type)) {
        const fromPt = ev.from || (ev.actor_id ? runningNorm[ev.actor_id] : null);
        const toPt = ev.to || (ev.target_id ? runningNorm[ev.target_id] : fromPt);
        if (fromPt && toPt) {
          const fromW = normToW(fromPt);
          const toW = normToW(toPt);
          let loft = ballR;
          let endY = ballR;
          if (ev.type === 'jump_shot') {
            loft = 4.6;
            endY = 3.05;
            if (ev.actor_id) armRaiseEvents.push({ actorId: ev.actor_id, t0, t1: t0 + 0.7 });
          } else if (ev.type === 'throw') {
            loft = 4.0;
            endY = 1.4;
            if (ev.actor_id) armRaiseEvents.push({ actorId: ev.actor_id, t0, t1: t0 + 0.55 });
          } else if (ev.type === 'groundstroke') {
            loft = 2.6;
            endY = 0.85;
            if (ev.actor_id) armRaiseEvents.push({ actorId: ev.actor_id, t0, t1: t0 + 0.45 });
          } else if (ev.type === 'bounce_pass') {
            loft = 0.9;
            endY = 0.9;
          } else if (ev.type === 'snap') {
            loft = 1.0;
            endY = 1.0;
          } else if (ev.actor_id) {
            kickEvents.push({ actorId: ev.actor_id, t0 });
          }
          ballFlights.push({
            t0,
            t1: Math.max(t0 + 0.18, t1),
            from: [fromW[0], ev.type === 'jump_shot' ? 2.1 : ev.type === 'groundstroke' ? 1.0 : ballR, fromW[1]],
            to: [toW[0], endY, toW[1]],
            loft,
            nextHolder: ev.target_id || null,
            bounce: ev.type === 'bounce_pass',
            tennisBounce: ev.type === 'groundstroke'
          });
        }
        continue;
      }

      if (ev.actor_id && playerSet.has(ev.actor_id)) {
        if (BALL_POSSESS_TYPES.has(ev.type)) {
          possessorChanges.push({
            t: t0,
            holder: ev.type === 'handoff' && ev.target_id ? ev.target_id : ev.actor_id,
            dribbling: ev.type.includes('dribble') || ev.type === 'drive_off_screen'
          });
        }
        if (ev.to && !NON_MOTION_TYPES.has(ev.type)) {
          const fromPt = ev.from || runningNorm[ev.actor_id];
          actorMoves[ev.actor_id].push({
            t0,
            t1: Math.max(t0 + 0.08, t1),
            fromNorm: fromPt,
            toNorm: ev.to,
            type: ev.type
          });
          runningNorm[ev.actor_id] = ev.to;
        }
      }
    }

    // Target positions for rewind restoration (next scene's initial_state!)
    const rewindTargetNorm = {};
    if (rewindEv && nextScene?.initial_state?.positions) {
      for (const pid of playerIds) {
        rewindTargetNorm[pid] = nextScene.initial_state.positions[pid] || initNorm[pid];
      }
    }

    return {
      raw: sc,
      startT,
      endT,
      initNorm,
      actorMoves,
      scanEvents,
      kickEvents,
      armRaiseEvents,
      ballFlights,
      possessorChanges,
      rewindEv,
      rewindTargetNorm,
      tyres: sc.initial_state?.tyres || {}
    };
  });

  // Compile all overlays mapped onto real time
  const allOverlays = [];
  for (const sc of production.scenes) {
    for (const ov of sc.overlays || []) {
      allOverlays.push({
        ...ov,
        startT: remap(ov.start_sec),
        endT: remap(ov.end_sec)
      });
    }
  }

  // Captions from real audioSync or production.json fallback
  let captions = [];
  if (lang !== 'clean') {
    if (audioSync && Array.isArray(audioSync.captions)) {
      captions = audioSync.captions;
    } else {
      const key = lang === 'es' ? 'caption_cues_es' : 'caption_cues_en';
      for (const sc of production.scenes) {
        for (const c of sc[key] || []) {
          captions.push({ start: remap(c.start_sec), end: remap(c.end_sec), text: c.text });
        }
      }
    }
  }

  function evaluate(t) {
    // Locate active scene
    let sc = scenesCompiled[0];
    for (const candidate of scenesCompiled) {
      if (t >= candidate.startT - 0.0001) sc = candidate;
    }
    const sceneU = clamp01((t - sc.startT) / Math.max(0.001, sc.endT - sc.startT));

    // 1. Evaluate all actors inside active scene
    const players = {};
    for (const pid of playerIds) {
      let worldPos = normToW(sc.initNorm[pid]);

      if (sc.rewindEv && t >= sc.rewindEv.t0 && sc.rewindTargetNorm[pid]) {
        const ru = getEasing('easeExpoOut')((t - sc.rewindEv.t0) / Math.max(0.01, sc.rewindEv.t1 - sc.rewindEv.t0));
        worldPos = lerp2(normToW(sc.initNorm[pid]), normToW(sc.rewindTargetNorm[pid]), ru);
      } else {
        const moves = sc.actorMoves[pid];
        for (const m of moves) {
          if (t < m.t0) break;
          if (t <= m.t1) {
            const mu = getEasing('easeInOut')((t - m.t0) / Math.max(0.001, m.t1 - m.t0));
            worldPos = sportAdapter.interpolatePath
              ? sportAdapter.interpolatePath(m.fromNorm, m.toNorm, mu, m.type)
              : lerp2(normToW(m.fromNorm), normToW(m.toNorm), mu);
          } else {
            worldPos = normToW(m.toNorm);
          }
        }
      }

      // Scan head yaw (EP003 >= 60 deg = ~1.25 rad shoulder check!)
      let headYaw = 0;
      for (const se of sc.scanEvents) {
        if (se.actorId === pid && t >= se.t0 && t <= se.t1) {
          const su = (t - se.t0) / Math.max(0.01, se.t1 - se.t0);
          headYaw = Math.sin(su * Math.PI) * 1.28;
        }
      }

      // Kick / shoot impulses
      let kickAmount = 0;
      for (const ke of sc.kickEvents) {
        if (ke.actorId === pid && Math.abs(t - ke.t0) < 0.22) {
          kickAmount = Math.sin(clamp01((t - ke.t0 + 0.14) / 0.36) * Math.PI);
        }
      }
      let armRaise = 0;
      for (const ae of sc.armRaiseEvents) {
        if (ae.actorId === pid && t >= ae.t0 && t <= ae.t1) {
          armRaise = Math.sin(((t - ae.t0) / Math.max(0.01, ae.t1 - ae.t0)) * Math.PI);
        }
      }

      players[pid] = {
        pos: worldPos,
        headYaw,
        kickAmount,
        armRaise,
        ring: null,
        tyreState: sc.tyres[pid] || 'worn'
      };
    }

    // 2. Evaluate ball + v3.1 luminous comet trail & ground impact ripple!
    let ball = { visible: false, pos: [0, 0, 0], dribbling: false, trail: [], ripple: null };
    function sampleFlightPos(bf, uRaw) {
      const u = clamp01(uRaw);
      const x = lerp(bf.from[0], bf.to[0], u);
      const z = lerp(bf.from[2], bf.to[2], u);
      let y = lerp(bf.from[1], bf.to[1], u);
      if (bf.bounce) {
        y = u < 0.55 ? lerp(1.0, ballR, u / 0.55) : lerp(ballR, 1.0, (u - 0.55) / 0.45);
      } else if (bf.tennisBounce) {
        // Clears net high (~2.3m at u=0.45), bounces crisply on court at u=0.82, rises to strike height!
        if (u < 0.82) {
          const nu = u / 0.82;
          y = lerp(bf.from[1], ballR, nu) + Math.sin(nu * Math.PI) * 2.0;
        } else {
          const nu = (u - 0.82) / 0.18;
          y = lerp(ballR, 0.95, nu);
        }
      } else {
        y += Math.sin(u * Math.PI) * Math.max(0, bf.loft - Math.max(bf.from[1], bf.to[1]));
      }
      return [x, y, z];
    }

    if (sportAdapter.hasBall) {
      let inFlight = null;
      for (const bf of sc.ballFlights) {
        if (t >= bf.t0 && t <= bf.t1) { inFlight = bf; break; }
      }
      if (inFlight) {
        const dur = Math.max(0.001, inFlight.t1 - inFlight.t0);
        const u = clamp01((t - inFlight.t0) / dur);
        const curPos = sampleFlightPos(inFlight, u);
        // 12-point deterministic trailing comet behind moving ball
        const trail = [];
        for (let k = 1; k <= 12; k++) {
          const tu = u - k * 0.028;
          if (tu >= 0) trail.push(sampleFlightPos(inFlight, tu));
        }
        // Expanding ground ripple at launch (and at tennis bounce!)
        let ripple = null;
        if (t - inFlight.t0 < 0.45) {
          ripple = { pos: [inFlight.from[0], inFlight.from[2]], progress: (t - inFlight.t0) / 0.45 };
        } else if (inFlight.tennisBounce && u >= 0.82 && u <= 1.0) {
          const bp = sampleFlightPos(inFlight, 0.82);
          ripple = { pos: [bp[0], bp[2]], progress: (u - 0.82) / 0.18 };
        }
        ball = { visible: true, pos: curPos, dribbling: false, trail, ripple };
      } else {
        let holder = sc.raw.initial_state?.ball_holder || null;
        let dribbling = false;
        let recentRipple = null;
        for (const bf of sc.ballFlights) {
          if (t > bf.t1) {
            holder = bf.nextHolder;
            if (t - bf.t1 < 0.42) {
              recentRipple = { pos: [bf.to[0], bf.to[2]], progress: (t - bf.t1) / 0.42 };
            }
          }
        }
        for (const pc of sc.possessorChanges) {
          if (t >= pc.t) { holder = pc.holder; dribbling = pc.dribbling; }
        }
        if (holder && players[holder]) {
          const hp = players[holder].pos;
          const offset = sportAdapter.id === 'basketball' ? 0.55 : sportAdapter.id === 'tennis' ? 0.45 : 0.85;
          ball = { visible: true, pos: [hp[0] + offset, sportAdapter.id === 'basketball' ? 1.0 : ballR, hp[1] + 0.15], dribbling, trail: [], ripple: recentRipple };
        } else if (sc.raw.initial_state?.ball_position) {
          const bp = normToW(sc.raw.initial_state.ball_position);
          ball = { visible: true, pos: [bp[0], sc.raw.initial_state.ball_position.z_m || ballR, bp[1]], dribbling: false, trail: [], ripple: recentRipple };
        }
      }
    }

    // 3. v3.1 Dynamic Broadcast Cinema Camera (progressive dolly + subtle action lead + crisp scene cut punch!)
    const camBase = sportAdapter.computeCamera(sc.raw.camera, sceneU);
    let camNow = camBase;
    if (production.sport !== 'formula_1') {
      const cutPunch = Math.exp(-Math.max(0, t - sc.startT) * 7.5) * 0.045;
      const dolly = lerp(1.02, 0.91, getEasing('easeInOut')(sceneU)) + cutPunch;
      const dx = camBase.pos[0] - camBase.target[0];
      const dy = camBase.pos[1] - camBase.target[1];
      const dz = camBase.pos[2] - camBase.target[2];
      // Subtle ball lead so the frame breathes organically with live action
      const leadX = ball.visible ? (ball.pos[0] - camBase.target[0]) * 0.08 : 0;
      const leadZ = ball.visible ? (ball.pos[2] - camBase.target[2]) * 0.05 : 0;
      camNow = {
        pos: [camBase.target[0] + leadX + dx * dolly, camBase.target[1] + dy * dolly, camBase.target[2] + leadZ + dz * dolly],
        target: [camBase.target[0] + leadX, camBase.target[1], camBase.target[2] + leadZ],
        fov: camBase.fov
      };
    }

    // 4. Rewind overlay intensity
    let rewindOverlay = 0;
    if (sc.rewindEv && t >= sc.rewindEv.t0 && t <= sc.rewindEv.t1) {
      const ru = (t - sc.rewindEv.t0) / Math.max(0.01, sc.rewindEv.t1 - sc.rewindEv.t0);
      rewindOverlay = Math.sin(ru * Math.PI) * 0.92;
    }

    // 5. Evaluate ALL Claude overlays (universal semantic dispatcher!)
    const lines = [];
    const zones = [];
    const tags = [];
    const screenCards = [];
    const f1Hud = { visible: production.sport === 'formula_1', bars: [], chips: [], illustrative: '' };
    let brandText = production.sport === 'football'
      ? (lang === 'es' ? 'PITCH IQ • FÚTBOL 11' : 'PITCH IQ • 11v11')
      : 'SPORT IQ • MULTISPORT';
    let sectionText = '';
    let visionCone = null;
    let losLine = null;
    let ctaText = '';
    let sourceChip = '';

    for (const ov of allOverlays) {
      if (t < ov.startT || t > ov.endT) continue;
      const op = fadeWindow(t, ov.startT, ov.endT, 0.2, true);
      const txt = lang === 'es' ? (ov.text_es || ov.text_en || '') : (ov.text_en || ov.text_es || '');
      const tp = ov.type || '';
      const tgt = String(ov.target || '');

      // Brand & section chips
      if (tp === 'brand_chip_top_left' && txt) { brandText = txt; continue; }
      if (tp === 'section_chip_top_left_2' && txt) { sectionText = txt; continue; }
      if (tp === 'cta_chip' && txt) { ctaText = txt; continue; }
      if (tp === 'source_chip_small' && txt) { sourceChip = txt; continue; }

      // Rewind visual trigger
      if (tp === 'rewind_chevrons_center') {
        rewindOverlay = Math.max(rewindOverlay, op * 0.92);
        continue;
      }

      // Title / Question / Rule / Flash / Prediction / Countdown / Tennis compare cards
      if (
        tp === 'title_card' || tp === 'question_card_center' || tp.startsWith('rule_line_') ||
        tp === 'trigger_flash_chip' || tp === 'prediction_card_lower_third' ||
        tp === 'countdown_3_2_1' || tp === 'length_compare_bars' || tp === 'net_height_label' ||
        tp.startsWith('distance_bar_')
      ) {
        screenCards.push({ type: tp, text: txt, opacity: op });
        continue;
      }

      // F1 telemetry & timing panel overlays
      if (production.sport === 'formula_1' && (
        tp.startsWith('time_bar') || tp === 'gap_chip' || tp === 'equation_bars' ||
        tp === 'lap_compare_card' || tp === 'position_swap_chip' || tp === 'condition_chip' ||
        tp === 'equal_bars_cancel' || tp === 'time_gain_counter' || tp === 'illustrative_tag' || tp === 'tyre_icon_new'
      )) {
        if (tp === 'illustrative_tag') f1Hud.illustrative = txt;
        else f1Hud.chips.push({ type: tp, text: txt, target: tgt, opacity: op });
        continue;
      }

      // Line of scrimmage (EP005/EP012) & Offside line (EP007)
      if (tp === 'line_of_scrimmage' || tp === 'offside_line_dashed_white') {
        const coord = parseCoordString(tgt);
        const defX = tp === 'offside_line_dashed_white' ? 76 : 30;
        const [lx] = sportAdapter.normToWorld(coord ? coord.x : defX, 50);
        losLine = { worldX: lx, color: tp === 'offside_line_dashed_white' ? '#F8FAFC' : '#3B82F6', opacity: op };
        continue;
      }

      // Vision cone (EP003) & Cover Shadow Wedge (EP009)
      if (tp.startsWith('vision_cone') || tp === 'cover_shadow_grey') {
        const p = players[tgt] || players.A6 || players.A9;
        if (p) {
          const sweepAngle = tp.includes('sweep') ? Math.sin(t * 6.5) * 0.85 : 0;
          visionCone = {
            pos: p.pos,
            angle: sweepAngle,
            color: tp === 'cover_shadow_grey' ? '#94A3B8' : '#FFFFFF',
            opacity: op
          };
        }
        continue;
      }

      // Ground zones
      if (tp.startsWith('ground_zone')) {
        const coord = parseCoordString(tgt);
        const posW = coord ? normToW(coord) : (players[tgt]?.pos || sportAdapter.normToWorld(50, 50));
        const col = tp.includes('green') ? '#22E58A' : tp.includes('orange') ? '#FF7A1A' : '#FFFFFF';
        zones.push({ pos: posW, radius: sportAdapter.id === 'basketball' ? 2.4 : sportAdapter.id === 'tennis' ? 2.2 : 4.8, color: col, opacity: op });
        continue;
      }

      // Arrows & passing / run / rotation / release / rush / tennis ball path lines
      if (tp.includes('arrow') || tp.includes('line_solid') || tp.includes('line_dashed') || tp === 'ball_path_white_arc') {
        const col = tp.includes('green') ? '#22E58A'
          : tp.includes('red') ? '#FF4D4F'
          : tp.includes('orange') ? '#FF7A1A'
          : tp.includes('blue') ? '#3B82F6'
          : '#FFFFFF';
        const solid = tp.includes('solid') || tp === 'ball_path_white_arc';
        const parts = tgt.split('->');
        if (parts.length === 2) {
          const p0 = parseCoordString(parts[0]) ? normToW(parseCoordString(parts[0])) : players[parts[0].trim()]?.pos;
          const p1 = parseCoordString(parts[1]) ? normToW(parseCoordString(parts[1])) : players[parts[1].trim()]?.pos;
          if (p0 && p1) {
            const prog = getEasing('easeOutCubic')((t - ov.startT) / 0.65);
            lines.push({ from: p0, to: p1, color: col, solid, progress: prog, opacity: op * 0.94 });
          }
        }
        if (txt && players[tgt.split(',')[0].trim()]) {
          tags.push({ playerId: tgt.split(',')[0].trim(), text: txt, variant: col === '#FF7A1A' ? 'orange' : 'gold', opacity: op });
        }
        continue;
      }

      // Player rings + floating label chips
      if (tp.includes('ring') || tp.includes('red_x') || tp.includes('label_chip') || tp.includes('ghost_label') || tp === 'screen_marker') {
        const firstId = tgt.split(',')[0].trim();
        const variant = tp.includes('green') ? 'emerald'
          : (tp.includes('red') || tp.includes('orange')) ? 'danger'
          : tp.includes('question') ? 'gold' : 'white';

        if (players[firstId]) {
          if (tp.includes('ring') || tp.includes('red_x') || tp.includes('green_check')) {
            players[firstId].ring = {
              color: variant === 'emerald' ? '#22E58A' : variant === 'danger' ? '#FF4D4F' : '#FFD166',
              opacity: op * 0.95
            };
          }
          if (txt) {
            tags.push({
              playerId: firstId,
              text: txt,
              variant,
              height: sportAdapter.tagHeight,
              opacity: op
            });
          }
        } else if (txt) {
          const coord = parseCoordString(tgt);
          if (coord) {
            tags.push({ worldPos: normToW(coord), text: txt, variant, height: 1.5, opacity: op });
          }
        }
      }
    }

    // 6. Active caption + exact word progress (0..1) for v3.1 kinetic word-pop captions!
    const activeCap = captions.find((c) => t >= c.start - 0.04 && t <= c.end + 0.08);
    const captionProgress = activeCap
      ? clamp01((t - activeCap.start) / Math.max(0.08, activeCap.end - activeCap.start))
      : 0;

    return {
      players,
      ball,
      camera: camNow,
      brandText,
      sectionText,
      rewindOverlay,
      rewindLabel: lang === 'es' ? '⏪ REBOBINAR' : '⏪ REWIND',
      lines,
      zones,
      tags,
      screenCards,
      f1Hud,
      visionCone,
      losLine,
      ctaText,
      sourceChip,
      caption: activeCap ? activeCap.text : '',
      captionProgress
    };
  }

  return { durationSec, evaluate };
}
