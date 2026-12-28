import { clamp01, lerp, getEasing } from '../core/math.js';

// "OPEN TIGHT" shot: the first frame is a close-up of the key duel, then the camera pulls out to the board.
// It is driven by production.json (scene 1 camera.movement), so nobody has to remember it at render time.
export const OPEN_HOLD_SEC = 1.2;
export const OPEN_END_SEC = 2.0;
export const OPEN_PLAYER_HEIGHT = 0.36; // drawn player height as a share of the board height

const SPRITE_HEIGHT = 64; // head to boots of drawSketchPlayer at scale 1
const SPRITE_WIDTH = 40;

export function opensTight(production) {
  return /^OPEN TIGHT/i.test(production.scenes?.[0]?.camera?.movement || '');
}

// Screen-space close-up on the duel: the highlighted player plus the nearest opponent, the ball
// holder or the ball if they fit at that size. `screen` maps player ids to unzoomed board pixels.
export function planOpening(production, screen, ballScreen, vp, playerScale) {
  const scene = production.scenes[0];
  const teamOf = Object.fromEntries(production.players.map((p) => [p.id, p.team]));
  const tagged = (scene.overlays || []).flatMap((o) => String(o.target || '').match(/\b[A-Z]{1,2}\d*\b/g) || []);
  const key = [...(scene.events || []).filter((e) => e.type === 'highlight').map((e) => e.actor_id), ...tagged]
    .find((id) => screen[id]) || scene.initial_state?.ball_holder || production.players[0].id;

  const scale = (OPEN_PLAYER_HEIGHT * vp.h) / (SPRITE_HEIGHT * playerScale);
  const dist = (p) => Math.hypot(p.x - screen[key].x, p.y - screen[key].y);
  const rivals = production.players
    .filter((p) => p.team !== teamOf[key])
    .map((p) => screen[p.id])
    .sort((a, b) => dist(a) - dist(b));
  const group = [screen[key]];
  const holder = screen[scene.initial_state?.ball_holder];
  for (const p of [rivals[0], holder, ballScreen]) {
    if (!p) continue;
    const xs = [...group, p].map((q) => q.x);
    const ys = [...group, p].map((q) => q.y);
    const fits = (Math.max(...xs) - Math.min(...xs) + SPRITE_WIDTH * playerScale) * scale <= vp.w
      && (Math.max(...ys) - Math.min(...ys) + SPRITE_HEIGHT * playerScale) * scale <= vp.h;
    if (fits) group.push(p);
  }
  const mid = (vals) => (Math.min(...vals) + Math.max(...vals)) / 2;
  return {
    key,
    scale,
    x: mid(group.map((p) => p.x)),
    // Sprites stand above their feet, so aim at the body, not at the ground point
    y: mid(group.map((p) => p.y)) - (SPRITE_HEIGHT * playerScale) * 0.36
  };
}

// 1 = full close-up, 0 = normal board framing
export function openingAmount(t) {
  return 1 - getEasing('easeInOut')(clamp01((t - OPEN_HOLD_SEC) / (OPEN_END_SEC - OPEN_HOLD_SEC)));
}

export function openingTransform(plan, amount, vp) {
  const k = lerp(1, plan.scale, amount);
  const cx = lerp(plan.x, vp.x + vp.w / 2, amount);
  const cy = lerp(plan.y, vp.y + vp.h / 2, amount);
  return { k, map: (p) => ({ x: cx + (p.x - plan.x) * k, y: cy + (p.y - plan.y) * k }) };
}

export function drawnPlayerHeight(playerScale) {
  return SPRITE_HEIGHT * playerScale;
}
