// Deterministic hand-drawn ink & marker drawing primitives (Canvas 2D)
// Produces authentic editorial whiteboard strokes (Tifo Football x Sketchocalypse vibe)
// with zero frame-to-frame jitter (100% deterministic seeded wobble!).

export function hashSeed(str) {
  let h = 2166136261 >>> 0;
  for (let i = 0; i < str.length; i++) {
    h ^= str.charCodeAt(i);
    h = Math.imul(h, 16777619);
  }
  return h >>> 0;
}

export function makeRng(seed) {
  let a = seed >>> 0;
  return () => {
    a |= 0;
    a = (a + 0x6D2B79F5) | 0;
    let t = Math.imul(a ^ (a >>> 15), 1 | a);
    t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
}

// Draw a hand-inked line segment with subtle organic wobble & progressive draw (0..1).
// Returns the exact tip position { x, y } so the animated marker hand can track it live!
export function drawSketchLine(ctx, x0, y0, x1, y1, opts = {}) {
  const {
    color = '#1E293B',
    width = 5,
    progress = 1,
    dashed = false,
    wobble = 2.4,
    seed = 42,
    alpha = 1,
    doublePass = true
  } = opts;
  if (progress <= 0.005 || alpha <= 0.005) return null;

  const dx = x1 - x0;
  const dy = y1 - y0;
  const dist = Math.hypot(dx, dy);
  if (dist < 1) return { x: x0, y: y0 };

  const ux = dx / dist;
  const uy = dy / dist;
  const nx = -uy;
  const ny = ux;
  const steps = Math.max(4, Math.min(40, Math.floor(dist / 14)));
  const rng = makeRng(seed);

  const pts = [];
  for (let i = 0; i <= steps; i++) {
    const f = i / steps;
    const w = (i === 0 || i === steps) ? 0 : (rng() - 0.5) * 2 * wobble;
    pts.push({ x: x0 + dx * f + nx * w, y: y0 + dy * f + ny * w });
  }

  const maxIdx = progress * steps;
  const fullSteps = Math.floor(maxIdx);
  const rem = maxIdx - fullSteps;
  const tip = fullSteps >= steps
    ? pts[steps]
    : {
        x: pts[fullSteps].x + (pts[fullSteps + 1].x - pts[fullSteps].x) * rem,
        y: pts[fullSteps].y + (pts[fullSteps + 1].y - pts[fullSteps].y) * rem
      };

  ctx.save();
  ctx.globalAlpha = alpha;
  ctx.strokeStyle = color;
  ctx.lineWidth = width;
  ctx.lineCap = 'round';
  ctx.lineJoin = 'round';
  if (dashed) ctx.setLineDash([18, 13]);

  const passes = doublePass && !dashed ? 2 : 1;
  for (let p = 0; p < passes; p++) {
    ctx.beginPath();
    const ox = p === 1 ? 1.2 : 0;
    const oy = p === 1 ? -0.9 : 0;
    ctx.moveTo(pts[0].x + ox, pts[0].y + oy);
    for (let i = 1; i <= fullSteps; i++) {
      ctx.lineTo(pts[i].x + ox, pts[i].y + oy);
    }
    if (fullSteps < steps) {
      ctx.lineTo(tip.x + ox, tip.y + oy);
    }
    ctx.stroke();
  }
  ctx.restore();
  return tip;
}

// Draw a hand-inked arrow (straight or gently curved) with marker arrowhead & live tip coordinate
export function drawSketchArrow(ctx, x0, y0, x1, y1, opts = {}) {
  const {
    color = '#16A34A',
    width = 7,
    progress = 1,
    dashed = false,
    seed = 101,
    alpha = 1
  } = opts;
  if (progress <= 0.01 || alpha <= 0.01) return null;

  const tip = drawSketchLine(ctx, x0, y0, x1, y1, {
    color, width, progress, dashed, wobble: 3.0, seed, alpha, doublePass: !dashed
  });
  if (!tip) return null;

  if (progress > 0.25) {
    const ang = Math.atan2(y1 - y0, x1 - x0);
    const headLen = Math.min(26, width * 3.4) * Math.min(1, (progress - 0.25) / 0.25);
    ctx.save();
    ctx.globalAlpha = alpha;
    ctx.strokeStyle = color;
    ctx.lineWidth = width;
    ctx.lineCap = 'round';
    ctx.lineJoin = 'round';
    ctx.beginPath();
    ctx.moveTo(tip.x - Math.cos(ang - 0.52) * headLen, tip.y - Math.sin(ang - 0.52) * headLen);
    ctx.lineTo(tip.x, tip.y);
    ctx.lineTo(tip.x - Math.cos(ang + 0.52) * headLen, tip.y - Math.sin(ang + 0.52) * headLen);
    ctx.stroke();
    ctx.restore();
  }
  return tip;
}

// Draw a hand-inked circle / oval highlight (with optional watercolor fill & progressive stroke)
export function drawSketchCircle(ctx, cx, cy, rx, ry, opts = {}) {
  const {
    color = '#16A34A',
    fill = null,
    width = 5,
    progress = 1,
    seed = 77,
    alpha = 1
  } = opts;
  if (progress <= 0.01 || alpha <= 0.01) return null;

  const segs = 36;
  const rng = makeRng(seed);
  const pts = [];
  for (let i = 0; i <= segs; i++) {
    const a = (i / segs) * Math.PI * 2 - Math.PI / 2;
    const jx = (rng() - 0.5) * 4.5;
    const jy = (rng() - 0.5) * 4.5;
    pts.push({ x: cx + Math.cos(a) * rx + jx, y: cy + Math.sin(a) * ry + jy });
  }

  const maxIdx = Math.min(segs, progress * segs);
  const full = Math.floor(maxIdx);
  const rem = maxIdx - full;
  const tip = full >= segs
    ? pts[segs]
    : {
        x: pts[full].x + (pts[full + 1].x - pts[full].x) * rem,
        y: pts[full].y + (pts[full + 1].y - pts[full].y) * rem
      };

  ctx.save();
  ctx.globalAlpha = alpha;
  if (fill && progress > 0.35) {
    ctx.save();
    ctx.globalAlpha = alpha * Math.min(1, (progress - 0.35) / 0.45);
    ctx.fillStyle = fill;
    ctx.beginPath();
    ctx.ellipse(cx, cy, rx, ry, 0, 0, Math.PI * 2);
    ctx.fill();
    ctx.restore();
  }
  ctx.strokeStyle = color;
  ctx.lineWidth = width;
  ctx.lineCap = 'round';
  ctx.beginPath();
  ctx.moveTo(pts[0].x, pts[0].y);
  for (let i = 1; i <= full; i++) ctx.lineTo(pts[i].x, pts[i].y);
  if (full < segs) ctx.lineTo(tip.x, tip.y);
  ctx.stroke();
  ctx.restore();
  return tip;
}

// Draw an illustrated red marker X-out
export function drawSketchX(ctx, cx, cy, size, progress = 1, alpha = 1) {
  if (progress <= 0.01 || alpha <= 0.01) return null;
  const p1 = Math.min(1, progress * 2);
  const p2 = Math.max(0, (progress - 0.5) * 2);
  const t1 = drawSketchLine(ctx, cx - size, cy - size, cx + size, cy + size, {
    color: '#DC2626', width: 8, progress: p1, seed: 301, alpha
  });
  const t2 = p2 > 0
    ? drawSketchLine(ctx, cx + size, cy - size, cx - size, cy + size, {
        color: '#DC2626', width: 8, progress: p2, seed: 302, alpha
      })
    : null;
  return t2 || t1;
}

// Draw an expressive hand-inked editorial athlete (Tifo Football x Whiteboard Sketch style!)
// Features jersey color, bold ink outline, striding legs, AND expressive eyes that actually look where the player is looking!
export function drawSketchPlayer(ctx, x, y, opts = {}) {
  const {
    jerseyColor = '#2563EB',
    trimColor = '#FFFFFF',
    lookAngle = 0,     // radians in screen space where eyes look!
    stridePhase = 0,
    speedNorm = 0,     // 0..1
    scale = 1.0,
    alpha = 1.0,
    labelId = '',
    sport = 'football',
    ringColor = null,
    ringProgress = 1
  } = opts;

  ctx.save();
  ctx.globalAlpha = alpha;

  // Highlight marker circle around feet
  if (ringColor) {
    drawSketchCircle(ctx, x, y + 6 * scale, 26 * scale, 16 * scale, {
      color: ringColor,
      fill: ringColor === '#DC2626' ? 'rgba(220,38,38,0.14)' : 'rgba(22,163,74,0.14)',
      width: 4.5,
      progress: ringProgress,
      seed: hashSeed(labelId || 'ring'),
      alpha
    });
  }

  // Soft pencil ground shadow
  ctx.fillStyle = 'rgba(15, 23, 42, 0.16)';
  ctx.beginPath();
  ctx.ellipse(x, y + 10 * scale, 16 * scale, 7 * scale, 0, 0, Math.PI * 2);
  ctx.fill();

  const bounce = Math.abs(Math.sin(stridePhase)) * 5 * speedNorm * scale;
  const py = y - bounce;

  // Animated striding sketch legs
  const legSwing = Math.sin(stridePhase) * 9 * speedNorm * scale;
  ctx.strokeStyle = '#18181B';
  ctx.lineWidth = 4.2 * scale;
  ctx.lineCap = 'round';
  ctx.beginPath();
  ctx.moveTo(x - 5 * scale, py - 8 * scale);
  ctx.lineTo(x - 7 * scale + legSwing, py + 8 * scale);
  ctx.moveTo(x + 5 * scale, py - 8 * scale);
  ctx.lineTo(x + 7 * scale - legSwing, py + 8 * scale);
  ctx.stroke();

  // Torso / Marker-filled Jersey (bold ink outline)
  const w = (sport === 'american_football' ? 28 : 22) * scale;
  const h = 24 * scale;
  ctx.fillStyle = jerseyColor;
  ctx.strokeStyle = '#18181B';
  ctx.lineWidth = 3.6 * scale;
  ctx.beginPath();
  ctx.roundRect(x - w / 2, py - 30 * scale, w, h, 7 * scale);
  ctx.fill();
  ctx.stroke();

  // Jersey accent stripe
  ctx.fillStyle = trimColor;
  ctx.globalAlpha = alpha * 0.85;
  ctx.fillRect(x - w / 2 + 3 * scale, py - 27 * scale, w - 6 * scale, 4 * scale);
  ctx.globalAlpha = alpha;

  // Expressive arms (+ racket in tennis!)
  const armSwing = -legSwing * 0.85;
  ctx.strokeStyle = '#18181B';
  ctx.lineWidth = 3.6 * scale;
  ctx.beginPath();
  ctx.moveTo(x - w / 2, py - 24 * scale);
  ctx.lineTo(x - w / 2 - 7 * scale, py - 12 * scale + armSwing);
  ctx.moveTo(x + w / 2, py - 24 * scale);
  ctx.lineTo(x + w / 2 + 8 * scale, py - 14 * scale - armSwing);
  ctx.stroke();

  if (sport === 'tennis') {
    const rx = x + w / 2 + 14 * scale;
    const ry = py - 24 * scale - armSwing;
    ctx.strokeStyle = '#16A34A';
    ctx.lineWidth = 3.2 * scale;
    ctx.beginPath();
    ctx.moveTo(x + w / 2 + 7 * scale, py - 14 * scale - armSwing);
    ctx.lineTo(rx, ry);
    ctx.stroke();
    ctx.fillStyle = 'rgba(255,255,255,0.7)';
    ctx.beginPath();
    ctx.ellipse(rx + 4 * scale, ry - 7 * scale, 7 * scale, 10 * scale, 0.35, 0, Math.PI * 2);
    ctx.fill();
    ctx.stroke();
  }

  // Expressive Head + Eyes looking along lookAngle!
  const headR = 13.5 * scale;
  const headY = py - 42 * scale;
  ctx.fillStyle = sport === 'american_football' ? trimColor : '#FDE6C4';
  ctx.strokeStyle = '#18181B';
  ctx.lineWidth = 3.6 * scale;
  ctx.beginPath();
  ctx.arc(x, headY, headR, 0, Math.PI * 2);
  ctx.fill();
  ctx.stroke();

  // Helmet stripe for NFL, hair swoosh for others
  if (sport === 'american_football') {
    ctx.strokeStyle = jerseyColor;
    ctx.lineWidth = 4 * scale;
    ctx.beginPath();
    ctx.moveTo(x, headY - headR);
    ctx.lineTo(x, headY + headR * 0.4);
    ctx.stroke();
  }

  // Expressive white eyes + pupils tracking lookAngle (instantly readable storytelling!)
  const ex = Math.cos(lookAngle) * 3.6 * scale;
  const ey = Math.sin(lookAngle) * 2.4 * scale;
  for (const side of [-4.2 * scale, 4.2 * scale]) {
    ctx.fillStyle = '#FFFFFF';
    ctx.beginPath();
    ctx.arc(x + side + ex * 0.5, headY - 1 * scale + ey * 0.5, 3.3 * scale, 0, Math.PI * 2);
    ctx.fill();
    ctx.fillStyle = '#111827';
    ctx.beginPath();
    ctx.arc(x + side + ex, headY - 1 * scale + ey, 1.7 * scale, 0, Math.PI * 2);
    ctx.fill();
  }

  ctx.restore();
}

// Draw the iconic animated Hand Holding a Dry-Erase Marker right at the live drawing tip!
export function drawMarkerHand(ctx, tipX, tipY, inkColor = '#18181B') {
  if (tipX == null || tipY == null) return;
  ctx.save();
  ctx.translate(tipX, tipY);
  ctx.rotate(-0.55); // natural right-hand writing angle

  // Drop shadow under hand & marker
  ctx.shadowColor = 'rgba(15, 23, 42, 0.28)';
  ctx.shadowBlur = 18;
  ctx.shadowOffsetX = 8;
  ctx.shadowOffsetY = 12;

  // Felt chisel nib touching (0, 0)
  ctx.fillStyle = inkColor;
  ctx.beginPath();
  ctx.moveTo(0, 0);
  ctx.lineTo(14, -6);
  ctx.lineTo(14, 6);
  ctx.closePath();
  ctx.fill();

  // Marker collar & white barrel
  ctx.fillStyle = '#18181B';
  ctx.fillRect(13, -9, 14, 18);
  ctx.fillStyle = '#F8FAFC';
  ctx.strokeStyle = '#18181B';
  ctx.lineWidth = 3.5;
  ctx.beginPath();
  ctx.roundRect(26, -13, 128, 26, 8);
  ctx.fill();
  ctx.stroke();

  // Colored stripe on marker barrel matching ink color
  ctx.fillStyle = inkColor;
  ctx.fillRect(46, -13, 42, 26);

  // Stylized clean illustrated hand gripping marker (editorial vector look — clean & iconic!)
  ctx.fillStyle = '#F7C9A2';
  ctx.strokeStyle = '#18181B';
  ctx.lineWidth = 4;
  // Palm / wrist cuff extending off bottom-right
  ctx.beginPath();
  ctx.roundRect(62, -22, 120, 68, 28);
  ctx.fill();
  ctx.stroke();
  // Index & middle finger curled over barrel
  ctx.beginPath();
  ctx.roundRect(44, -20, 44, 18, 9);
  ctx.fill();
  ctx.stroke();
  // Thumb gripping bottom of barrel
  ctx.beginPath();
  ctx.roundRect(52, 8, 42, 18, 9);
  ctx.fill();
  ctx.stroke();
  // Dark sleeve cuff
  ctx.fillStyle = '#1E293B';
  ctx.beginPath();
  ctx.roundRect(156, -26, 90, 78, 12);
  ctx.fill();
  ctx.stroke();

  ctx.restore();
}

// Draw a physical Felt Whiteboard Eraser sweeping across during REWIND!
export function drawWhiteboardEraser(ctx, ex, ey) {
  ctx.save();
  ctx.translate(ex, ey);
  ctx.rotate(-0.18);
  ctx.shadowColor = 'rgba(15, 23, 42, 0.30)';
  ctx.shadowBlur = 22;
  ctx.shadowOffsetY = 12;

  // Felt bottom pad
  ctx.fillStyle = '#334155';
  ctx.strokeStyle = '#18181B';
  ctx.lineWidth = 4;
  ctx.beginPath();
  ctx.roundRect(-84, 12, 168, 24, 6);
  ctx.fill();
  ctx.stroke();

  // Wooden/Slate ergonomic eraser body
  ctx.fillStyle = '#F59E0B';
  ctx.beginPath();
  ctx.roundRect(-80, -30, 160, 46, 12);
  ctx.fill();
  ctx.stroke();

  // Label
  ctx.fillStyle = '#18181B';
  ctx.font = '900 22px -apple-system, sans-serif';
  ctx.textAlign = 'center';
  ctx.fillText('REWIND', 0, 2);
  ctx.restore();
}
