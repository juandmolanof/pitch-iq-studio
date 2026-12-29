import { drawSketchLine, drawSketchCircle } from './sketch-draw.js';

// Hand-drawn editorial whiteboard venues for ALL sports (Football, Basketball, American Football, Tennis, Formula 1)
// Drawn with soft watercolor washes + progressive hand-inked chalk/marker lines on warm studio whiteboard paper!

export function getVenueViewport(sport, isThumb = false) {
  if (isThumb) {
    // Covers: TikTok and Instagram grids crop 9:16 to about 3:4 (y 240-1680) and TikTok lays the date or
    // view count over the bottom of that crop, so header + board stay inside y 270-1510, centred.
    const vertical = sport === 'tennis' || sport === 'basketball' || sport === 'american_football';
    const w = sport === 'formula_1' ? 900 : 790;
    const h = sport === 'formula_1' ? 684 : 850;
    return { x: (1080 - w) / 2, y: 642 + (850 - h) / 2, w, h, rotateVertical: vertical };
  }
  const yBase = 365;
  const hBase = 1005;
  // Board drawing area inside 1080x1920 vertical frame (clear of top header/cards tray & bottom kinetic captions!)
  if (sport === 'tennis') {
    return { x: 96, y: yBase, w: 888, h: hBase, rotateVertical: true };
  }
  if (sport === 'basketball') {
    return { x: 76, y: yBase, w: 928, h: hBase, rotateVertical: true };
  }
  if (sport === 'american_football') {
    return { x: 74, y: yBase, w: 932, h: hBase, rotateVertical: true };
  }
  if (sport === 'formula_1') {
    return { x: 66, y: yBase + 40, w: 948, h: 720, rotateVertical: false };
  }
  // Football: clean tactical half/zone board filling the central sweet spot!
  return { x: 62, y: yBase, w: 956, h: hBase, rotateVertical: false };
}

// Convert normalized 0–100 coordinates into whiteboard pixel (px, py) with dynamic zoom/pan support!
export function createWhiteboardMapper(sport, vp, fov = 54) {
  return function toScreen(xNorm, yNorm, focusX = 50, focusY = 50, zoom = 1.0) {
    if (vp.rotateVertical) {
      // Attack (+x) goes UP the vertical phone screen (bottom -> top)!
      // yNorm (0..100) goes left -> right across phone width!
      const uX = (yNorm - 50) / 100;
      const uY = (50 - xNorm) / 100;
      const fX = (focusY - 50) / 100;
      const fY = (50 - focusX) / 100;
      const yBias = sport === 'american_football' ? 0.85 : 0.25;
      return {
        x: vp.x + vp.w / 2 + (uX - fX * 0.22) * vp.w * zoom,
        y: vp.y + vp.h / 2 + (uY - fY * yBias) * vp.h * zoom
      };
    }
    // Horizontal orientation (Football & F1): xNorm left->right, yNorm top->bottom
    const wideFootball = sport === 'football' && fov >= 60;
    const spanX = sport === 'football' ? (wideFootball ? 62 : 54) : 100;
    const spanY = sport === 'football' ? (wideFootball ? 108 : 78) : 100;
    const dx = (xNorm - focusX) / spanX;
    const dy = (yNorm - focusY) / spanY;
    return {
      x: vp.x + vp.w / 2 + dx * vp.w * zoom,
      y: vp.y + vp.h / 2 + dy * vp.h * zoom
    };
  };
}

export function drawWhiteboardVenue(ctx, sport, vp, toScreen, focusX, focusY, zoom, drawProg = 1) {
  ctx.save();
  // Clip cleanly inside a hand-inked whiteboard tactical frame card
  ctx.beginPath();
  ctx.roundRect(vp.x - 16, vp.y - 16, vp.w + 32, vp.h + 32, 26);
  ctx.save();
  ctx.clip();

  const pt = (xn, yn) => toScreen(xn, yn, focusX, focusY, zoom);

  if (sport === 'football') {
    // Soft watercolor sage-green turf wash with mowed stripes
    ctx.fillStyle = '#E5F2E1';
    ctx.fillRect(vp.x - 20, vp.y - 20, vp.w + 40, vp.h + 40);
    for (let x = 0; x < 100; x += 10) {
      if ((x / 10) % 2 === 0) {
        const a = pt(x, 0), b = pt(x + 10, 100);
        ctx.fillStyle = 'rgba(134, 197, 128, 0.22)';
        ctx.fillRect(a.x, a.y, b.x - a.x, b.y - a.y);
      }
    }
    // Hand-inked pitch perimeter, halfway line, center circle, penalty boxes & goals
    const p00 = pt(0, 0), p100 = pt(100, 100);
    const ink = '#1F4B2C';
    drawSketchLine(ctx, p00.x, p00.y, p100.x, p00.y, { color: ink, width: 4.5, progress: drawProg, seed: 11 });
    drawSketchLine(ctx, p00.x, p100.y, p100.x, p100.y, { color: ink, width: 4.5, progress: drawProg, seed: 12 });
    drawSketchLine(ctx, p00.x, p00.y, p00.x, p100.y, { color: ink, width: 4.5, progress: drawProg, seed: 13 });
    drawSketchLine(ctx, p100.x, p00.y, p100.x, p100.y, { color: ink, width: 4.5, progress: drawProg, seed: 14 });
    // Halfway line & center circle
    const m0 = pt(50, 0), m1 = pt(50, 100), mc = pt(50, 50), mcr = pt(58.7, 50);
    drawSketchLine(ctx, m0.x, m0.y, m1.x, m1.y, { color: ink, width: 4, progress: drawProg, seed: 15 });
    const r = Math.abs(mcr.x - mc.x);
    drawSketchCircle(ctx, mc.x, mc.y, r, r, { color: ink, width: 4, progress: drawProg, seed: 16 });
    // Right & Left 18-yard boxes
    for (const [bx0, bx1, seedBase] of [[84.3, 100, 20], [0, 15.7, 30]]) {
      const tl = pt(bx0, 20.4), tr = pt(bx1, 20.4), br = pt(bx1, 79.6), bl = pt(bx0, 79.6);
      drawSketchLine(ctx, tl.x, tl.y, tr.x, tr.y, { color: ink, width: 4, progress: drawProg, seed: seedBase + 1 });
      drawSketchLine(ctx, bl.x, bl.y, br.x, br.y, { color: ink, width: 4, progress: drawProg, seed: seedBase + 2 });
      drawSketchLine(ctx, tl.x, tl.y, bl.x, bl.y, { color: ink, width: 4, progress: drawProg, seed: seedBase + 3 });
      drawSketchLine(ctx, tr.x, tr.y, br.x, br.y, { color: ink, width: 4, progress: drawProg, seed: seedBase + 4 });
    }
    // Right goal mouth highlight
    const gTop = pt(100, 44.6), gBot = pt(100, 55.4);
    ctx.fillStyle = 'rgba(24, 24, 27, 0.10)';
    ctx.fillRect(gTop.x, gTop.y, 24, gBot.y - gTop.y);
    drawSketchLine(ctx, gTop.x, gTop.y, gTop.x + 22, gTop.y, { color: '#18181B', width: 5, progress: drawProg, seed: 41 });
    drawSketchLine(ctx, gBot.x, gBot.y, gBot.x + 22, gBot.y, { color: '#18181B', width: 5, progress: drawProg, seed: 42 });
  } else if (sport === 'tennis') {
    // Editorial watercolor Grand Slam blue & emerald tennis whiteboard!
    ctx.fillStyle = '#E4F2EA';
    ctx.fillRect(vp.x - 20, vp.y - 20, vp.w + 40, vp.h + 40);
    const tl = pt(88.63, 17.7), br = pt(11.37, 82.3);
    ctx.fillStyle = 'rgba(37, 99, 235, 0.16)';
    ctx.fillRect(tl.x, tl.y, br.x - tl.x, br.y - tl.y);

    const ink = '#1E3A5F';
    // Doubles perimeter
    drawSketchLine(ctx, tl.x, tl.y, br.x, tl.y, { color: ink, width: 5, progress: drawProg, seed: 51 });
    drawSketchLine(ctx, tl.x, br.y, br.x, br.y, { color: ink, width: 5, progress: drawProg, seed: 52 });
    drawSketchLine(ctx, tl.x, tl.y, tl.x, br.y, { color: ink, width: 5, progress: drawProg, seed: 53 });
    drawSketchLine(ctx, br.x, tl.y, br.x, br.y, { color: ink, width: 5, progress: drawProg, seed: 54 });
    // Singles sidelines
    const sL0 = pt(88.63, 25.8), sL1 = pt(11.37, 25.8), sR0 = pt(88.63, 74.2), sR1 = pt(11.37, 74.2);
    drawSketchLine(ctx, sL0.x, sL0.y, sL1.x, sL1.y, { color: ink, width: 3.8, progress: drawProg, seed: 55 });
    drawSketchLine(ctx, sR0.x, sR0.y, sR1.x, sR1.y, { color: ink, width: 3.8, progress: drawProg, seed: 56 });
    // Service lines & center T
    const svT0 = pt(70.8, 25.8), svT1 = pt(70.8, 74.2), svB0 = pt(29.2, 25.8), svB1 = pt(29.2, 74.2);
    const midT = pt(70.8, 50), midB = pt(29.2, 50);
    drawSketchLine(ctx, svT0.x, svT0.y, svT1.x, svT1.y, { color: ink, width: 3.8, progress: drawProg, seed: 57 });
    drawSketchLine(ctx, svB0.x, svB0.y, svB1.x, svB1.y, { color: ink, width: 3.8, progress: drawProg, seed: 58 });
    drawSketchLine(ctx, midT.x, midT.y, midB.x, midB.y, { color: ink, width: 3.8, progress: drawProg, seed: 59 });
    // Bold hatched tennis net across x = 50
    const n0 = pt(50, 14), n1 = pt(50, 86);
    drawSketchLine(ctx, n0.x, n0.y, n1.x, n1.y, { color: '#18181B', width: 7, progress: drawProg, seed: 60 });
    drawSketchLine(ctx, n0.x, n0.y - 6, n1.x, n1.y - 6, { color: '#64748B', width: 2.5, dashed: true, progress: drawProg, seed: 61 });
  } else if (sport === 'basketball') {
    // Warm maple-cream basketball coaching board
    ctx.fillStyle = '#FDF4E3';
    ctx.fillRect(vp.x - 20, vp.y - 20, vp.w + 40, vp.h + 40);
    const tl = pt(100, 0), br = pt(0, 100);
    const ink = '#7C2D12';
    // Painted key wash
    const kTL = pt(100, 34), kBR = pt(59.5, 66);
    ctx.fillStyle = 'rgba(249, 115, 22, 0.14)';
    ctx.fillRect(kTL.x, kTL.y, kBR.x - kTL.x, kBR.y - kTL.y);
    drawSketchLine(ctx, kTL.x, kTL.y, kBR.x, kTL.y, { color: ink, width: 4.5, progress: drawProg, seed: 71 });
    drawSketchLine(ctx, kTL.x, kBR.y, kBR.x, kBR.y, { color: ink, width: 4.5, progress: drawProg, seed: 72 });
    drawSketchLine(ctx, kTL.x, kTL.y, kTL.x, kBR.y, { color: ink, width: 4.5, progress: drawProg, seed: 73 });
    drawSketchLine(ctx, kBR.x, kTL.y, kBR.x, kBR.y, { color: ink, width: 4.5, progress: drawProg, seed: 74 });
    // Rim & symmetrical 3-point arc (bottom arc around rim from right baseline to left baseline)
    const rim = pt(88.8, 50);
    const arcRef = pt(38.3, 50);
    const arcR = Math.abs(arcRef.y - rim.y);
    const rxArc = arcR * 0.92;
    const ryArc = arcR;
    const arcSteps = 28;
    const maxA = Math.floor(arcSteps * drawProg);
    for (let i = 0; i < maxA; i++) {
      const a0 = -0.08 * Math.PI + (i / arcSteps) * (1.16 * Math.PI);
      const a1 = -0.08 * Math.PI + ((i + 1) / arcSteps) * (1.16 * Math.PI);
      drawSketchLine(
        ctx,
        rim.x + Math.cos(a0) * rxArc,
        rim.y + Math.sin(a0) * ryArc,
        rim.x + Math.cos(a1) * rxArc,
        rim.y + Math.sin(a1) * ryArc,
        { color: ink, width: 4.2, wobble: 1.4, seed: 75 + i, doublePass: false }
      );
    }
    drawSketchCircle(ctx, rim.x, rim.y, 16, 16, { color: '#EA580C', fill: 'rgba(234,88,12,0.22)', width: 5, progress: drawProg, seed: 76 });
    drawSketchLine(ctx, tl.x, tl.y, br.x, tl.y, { color: ink, width: 4.5, progress: drawProg, seed: 77 });
  } else if (sport === 'american_football') {
    ctx.fillStyle = '#E3F0DF';
    ctx.fillRect(vp.x - 20, vp.y - 20, vp.w + 40, vp.h + 40);
    const ink = '#1F4B2C';
    for (let x = 10; x <= 90; x += 10) {
      const a = pt(x, 2), b = pt(x, 98);
      drawSketchLine(ctx, a.x, a.y, b.x, b.y, { color: x === 30 ? '#2563EB' : ink, width: x === 30 ? 6 : 3.2, progress: drawProg, seed: 80 + x });
    }
  }

  ctx.restore();

  // Hand-inked whiteboard outer frame border
  ctx.strokeStyle = '#18181B';
  ctx.lineWidth = 5;
  ctx.beginPath();
  ctx.roundRect(vp.x - 16, vp.y - 16, vp.w + 32, vp.h + 32, 26);
  ctx.stroke();
  ctx.restore();
}
