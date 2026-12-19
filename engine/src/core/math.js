export function clamp01(v) {
  return Math.max(0, Math.min(1, v));
}

export function lerp(a, b, t) {
  return a + (b - a) * t;
}

export function lerp2(a, b, t) {
  return [lerp(a[0], b[0], t), lerp(a[1], b[1], t)];
}

export function lerp3(a, b, t) {
  return [lerp(a[0], b[0], t), lerp(a[1], b[1], t), lerp(a[2], b[2], t)];
}

export const EASINGS = {
  linear: (t) => clamp01(t),
  easeInOut: (t) => {
    const x = clamp01(t);
    return x < 0.5 ? 2 * x * x : 1 - Math.pow(-2 * x + 2, 2) / 2;
  },
  easeOutCubic: (t) => 1 - Math.pow(1 - clamp01(t), 3),
  easeInCubic: (t) => Math.pow(clamp01(t), 3),
  easeExpoOut: (t) => {
    const x = clamp01(t);
    return x === 1 ? 1 : 1 - Math.pow(2, -10 * x);
  }
};

export function getEasing(name) {
  return EASINGS[name] || EASINGS.easeInOut;
}

export function mulberry32(seed) {
  let a = seed >>> 0;
  return () => {
    a |= 0;
    a = (a + 0x6D2B79F5) | 0;
    let t = Math.imul(a ^ (a >>> 15), 1 | a);
    t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
}

export function fadeWindow(t, start, end, fade = 0.2, immediateZero = true) {
  if (t < start || t > end) return 0;
  const inA = (immediateZero && start <= 0.001) ? 1 : clamp01((t - start) / fade);
  const outA = clamp01((end - t) / fade);
  return Math.min(inA, outA);
}

// Parse target coordinate expressions like "A2->(82,93)" or "(60,40)"
export function parseCoordString(str) {
  if (!str || typeof str !== 'string') return null;
  const m = str.match(/\(\s*(-?\d+(?:\.\d+)?)\s*,\s*(-?\d+(?:\.\d+)?)\s*\)/);
  if (!m) return null;
  return { x: parseFloat(m[1]), y: parseFloat(m[2]) };
}
