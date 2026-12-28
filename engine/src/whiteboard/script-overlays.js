import { drawSketchLine, drawSketchArrow, drawSketchCircle, hashSeed } from './sketch-draw.js';

// Overlay types used by the weekly scripts that need no dedicated drawing code in whiteboard-core.
// Returns false when the type is unknown, so the delivery check can stop the render.

const COLORS = { green: '#16A34A', red: '#DC2626', orange: '#EA580C', blue: '#2563EB', grey: '#64748B', white: '#18181B' };
const colorOf = (tp) => COLORS[Object.keys(COLORS).find((c) => tp.includes(c))] || '#18181B';
const variantOf = (tp) => (tp.includes('green') ? 'green' : /red|orange/.test(tp) ? 'red' : 'yellow');
const rgba = (hex, a) => `rgba(${[1, 3, 5].map((i) => parseInt(hex.slice(i, i + 2), 16)).join(',')},${a})`;

export function drawScriptOverlay(env) {
  const { ctx, tp, target, text, op, drawP, players, teams, at, tag, card, vp, up, sport } = env;
  const color = colorOf(tp);
  const seed = hashSeed(tp + target);
  const line = (a, b, o = {}) => drawSketchLine(ctx, a.x, a.y, b.x, b.y, { color, width: 5, progress: drawP, seed, alpha: op, ...o });

  // "A7", "(20,30)", "goal" or "rim" -> screen point
  const point = (str) => {
    const c = str.match(/\(\s*(-?[\d.]+)\s*,\s*(-?[\d.]+)\s*\)/);
    if (c) return at(+c[1], +c[2]);
    const id = (str.match(/\b[A-Z]{1,2}\d*\b/g) || []).find((m) => players[m]);
    if (id) return players[id];
    if (/goal/i.test(str)) return at(100, 50);
    if (/rim/i.test(str)) return at(94, 50);
    return null;
  };
  // "A10->B4", "D6-D8-D7", "D10-O10, D11-O11" -> list of polylines
  const chains = () => target.split(/,(?![^(]*\))/).map((part) => part.split(/->|-(?=[A-Z(])/).map(point).filter(Boolean)).filter((c) => c.length > 1);
  const ids = () => (target.match(/\b[A-Z]{1,2}\d*\b/g) || []).filter((id) => players[id]);
  const middle = (pts) => ({ x: pts.reduce((s, p) => s + p.x, 0) / pts.length, y: pts.reduce((s, p) => s + p.y, 0) / pts.length });
  const label = (p, dy = 0) => { if (text && p) tag(p.x, p.y + dy, text, variantOf(tp)); };

  if (tp === 'fixed_reference_ground_mark') {
    // Paint mark on the ground: stays put so the viewer can measure how far the play moved
    const p = point(target);
    if (!p) return true;
    ctx.save();
    ctx.globalAlpha = op;
    ctx.fillStyle = '#FACC15';
    ctx.strokeStyle = '#18181B';
    ctx.lineWidth = 3 * up(1);
    ctx.beginPath();
    ctx.ellipse(p.x, p.y, 17 * up(1), 9 * up(1), 0, 0, Math.PI * 2);
    ctx.fill();
    ctx.stroke();
    ctx.restore();
    return true;
  }

  if (target === 'screen' && /label_chip|red_x/.test(tp)) {
    card(tp.includes('red_x') ? `✕ ${text}` : text, 'tray');
    return true;
  }

  if (tp === 'player_tag_you') {
    const p = point(target);
    if (p) tag(p.x, p.y - up(62), text, 'you');
    return true;
  }

  if (tp === 'rewind_chevrons_center') {
    card(`◀◀ ${text}`, 'center');
    return true;
  }

  if (tp === 'split_card_two_cases') {
    card(text.split('|').map((s) => s.trim()), 'split');
    return true;
  }
  if (/^(two|three)_step_panel$/.test(tp)) {
    card(text, 'tray');
    return true;
  }
  if (tp === 'source_chip_small') {
    card(text, 'source');
    return true;
  }

  if (tp.startsWith('distance_bar_')) {
    const [chain] = chains();
    if (!chain) return false;
    const [a, b] = chain;
    const c = tp.includes('neutral') ? '#18181B' : color;
    const len = Math.max(1, Math.hypot(b.x - a.x, b.y - a.y));
    const nx = (-(b.y - a.y) / len) * 13, ny = ((b.x - a.x) / len) * 13;
    line(a, b, { color: c, width: 7 });
    for (const p of [a, b]) line({ x: p.x - nx, y: p.y - ny }, { x: p.x + nx, y: p.y + ny }, { color: c, width: 6 });
    if (text) tag((a.x + b.x) / 2, Math.min(a.y, b.y) - up(70), text, variantOf(tp));
    return true;
  }

  // Areas: polygon, "x 55-80" band, "D7 zone" or a whole unit
  if (/^(zone_|deep_thirds|three_lanes)/.test(tp)) {
    const fill = rgba(color, tp.includes('light') ? 0.12 : 0.2);
    const box = (x0, y0, x1, y1) => {
      const a = at(x0, y0), b = at(x1, y1);
      const l = Math.min(a.x, b.x), t = Math.min(a.y, b.y), w = Math.abs(a.x - b.x), h = Math.abs(a.y - b.y);
      ctx.save();
      ctx.globalAlpha = op;
      ctx.fillStyle = fill;
      ctx.strokeStyle = color;
      ctx.lineWidth = 4;
      ctx.setLineDash([14, 10]);
      ctx.fillRect(l, t, w, h);
      ctx.strokeRect(l, t, w, h);
      ctx.restore();
      return { x: l + w / 2, y: t + h / 2, top: t };
    };
    const pts = [...target.matchAll(/\(\s*([\d.]+)\s*,\s*([\d.]+)\s*\)/g)].map((m) => [+m[1], +m[2]]);
    const band = target.match(/x\s*([\d.]+)\s*-\s*([\d.]+)/);
    if (/three_lanes|deep_thirds/.test(tp)) {
      const [x0, x1] = band ? [+band[1], +band[2]] : [50, 98];
      const names = text.split('·').map((s) => s.trim());
      for (let i = 0; i < 3; i++) {
        const c = box(x0, 2 + i * 32, x1, 2 + (i + 1) * 32);
        if (names[i]) tag(c.x, c.top + 54, names[i], tp.includes('white') ? 'white' : 'red');
      }
      return true;
    }
    if (pts.length >= 3) {
      const xs = pts.map((p) => p[0]), ys = pts.map((p) => p[1]);
      const c = box(Math.min(...xs), Math.min(...ys), Math.max(...xs), Math.max(...ys));
      label(c);
      return true;
    }
    if (band) { label(box(+band[1], 4, +band[2], 96)); return true; }
    const members = ids().length ? ids() : (teams.defense || []);
    for (const id of members) {
      const p = players[id];
      drawSketchCircle(ctx, p.x, p.y, 92, 66, { color, fill, width: 4, progress: drawP, seed: hashSeed(id), alpha: op });
    }
    if (members.length) label(middle(members.map((id) => players[id])), -80);
    return members.length > 0;
  }

  if (tp === 'angle_wedge_red') {
    const p = point(target);
    if (!p) return false;
    const posts = sport === 'tennis' ? [at(12, 28), at(12, 50)] : [at(100, 44), at(100, 56)];
    ctx.save();
    ctx.globalAlpha = op * 0.22;
    ctx.fillStyle = color;
    ctx.beginPath();
    ctx.moveTo(p.x, p.y);
    posts.forEach((q) => ctx.lineTo(q.x, q.y));
    ctx.fill();
    ctx.restore();
    posts.forEach((q) => line(p, q, { dashed: true }));
    label(middle([p, ...posts]));
    return true;
  }

  if (tp === 'offside_line_white') {
    const x = +(target.match(/([\d.]+)/)?.[1] || 80);
    line(at(x, 4), at(x, 96), { color: '#DC2626', dashed: true });
    label(at(x, 12));
    return true;
  }

  if (tp === 'distance_lines_green' && !chains().length) {
    const block = (teams.defense || []).map((id) => players[id]).sort((a, b) => a.y - b.y);
    for (let i = 0; i < block.length - 1; i++) line(block[i], block[i + 1], { dashed: true });
    if (block.length) label(middle(block), -40);
    return block.length > 0;
  }

  if (tp === 'flow_arrows_grey' || (tp === 'arrow_orange' && target === 'defense')) {
    for (const id of teams.defense || []) {
      const p = players[id];
      drawSketchArrow(ctx, p.x, p.y + up(20), p.x + up(70), p.y + up(20), { color, width: 6, progress: drawP, seed: hashSeed(id), alpha: op });
    }
    if (teams.defense?.length) label(middle(teams.defense.map((id) => players[id])), -up(70));
    return true;
  }

  // Two choices for one player: an arrow to each side
  if (/^(split_arrows|two_arrow_icon)/.test(tp)) {
    const p = point(target);
    if (!p) return false;
    for (const side of [-1, 1]) {
      drawSketchArrow(ctx, p.x + side * up(24), p.y - up(18), p.x + side * up(84), p.y - up(36), { color, width: 6.5, progress: drawP, seed: seed + side, alpha: op });
    }
    label(p, -up(66));
    return true;
  }

  // Everything that joins points: passes, shots, lanes, bands, tethers, pins, brackets
  if (/(^|_)(line|lines|lane|arc|option|bracket|tether|pin|cover|band)(_|$)/.test(tp) || tp === 'goal_line_marker') {
    const list = chains();
    if (!list.length) { const p = point(target); label(p); return !!p; }
    const wide = /lane|band|cover_angle/.test(tp) && !tp.includes('thin');
    const arc = tp.includes('arc');
    const arrow = /pass|shot|back|arc/.test(tp) && !/lane/.test(tp);
    const dashed = /dashed|dotted|option|tether|distance|man_|level/.test(tp);
    for (const chain of list) {
      for (let i = 0; i < chain.length - 1; i++) {
        const a = chain[i], b = chain[i + 1];
        if (wide) {
          ctx.save();
          ctx.globalAlpha = op * 0.26;
          ctx.strokeStyle = color;
          ctx.lineWidth = 44;
          ctx.lineCap = 'round';
          ctx.beginPath();
          ctx.moveTo(a.x, a.y);
          ctx.lineTo(a.x + (b.x - a.x) * drawP, a.y + (b.y - a.y) * drawP);
          ctx.stroke();
          ctx.restore();
        }
        if (arc) {
          const steps = 12;
          let prev = a;
          for (let k = 1; k <= steps * drawP; k++) {
            const u = k / steps;
            const q = { x: a.x + (b.x - a.x) * u - Math.sin(u * Math.PI) * 60, y: a.y + (b.y - a.y) * u };
            if (k === steps) drawSketchArrow(ctx, prev.x, prev.y, b.x, b.y, { color, width: 6, seed, alpha: op });
            else line(prev, q, { progress: 1, width: 6 });
            prev = q;
          }
        } else if (arrow) {
          drawSketchArrow(ctx, a.x, a.y, b.x, b.y, { color, width: 6.5, dashed, progress: drawP, seed, alpha: op });
        } else {
          line(a, b, { dashed, width: tp.includes('thin') ? 3.5 : 5.5 });
        }
      }
    }
    label(middle(list[0]), -24);
    return true;
  }

  // Chips and icons pinned to one player
  if (/label_chip|_icon|flag_icon|contact/.test(tp)) {
    const p = point(target);
    if (!p) return false;
    label(p, -up(66));
    return true;
  }
  return false;
}
