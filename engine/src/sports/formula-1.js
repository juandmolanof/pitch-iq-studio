import * as THREE from 'three';
import { clamp01, lerp2 } from '../core/math.js';

// Schematic Circuit Loop (normalized 0-100 coordinates matching EP006 contract):
// Main straight y=80 (left -> right), right sweep up to y=22, top straight (right -> left), left hairpin back to y=80
const LOOP_PTS = [
  [18, 80], [82, 80],
  [90, 77], [93, 67], [92, 34], [87, 23],
  [76, 20], [54, 20], [46, 30], [36, 30], [26, 20],
  [14, 22], [9, 34], [9, 67], [12, 77], [18, 80]
];

const PIT_PTS = [
  [22, 80], [25, 90], [50, 90], [75, 90], [84, 80]
];

// Precompute cumulative arc-length along the closed circuit loop for smooth constant-speed lap motion
function buildPolylineLookup(pts) {
  const cum = [0];
  for (let i = 1; i < pts.length; i++) {
    const d = Math.hypot(pts[i][0] - pts[i - 1][0], pts[i][1] - pts[i - 1][1]);
    cum.push(cum[i - 1] + d);
  }
  const total = cum[cum.length - 1];
  function sampleAtDist(dist) {
    const d = ((dist % total) + total) % total;
    for (let i = 1; i < cum.length; i++) {
      if (d <= cum[i]) {
        const u = (d - cum[i - 1]) / Math.max(0.0001, cum[i] - cum[i - 1]);
        return lerp2(pts[i - 1], pts[i], u);
      }
    }
    return pts[0];
  }
  function projectToDist(x, y) {
    let bestD = Infinity;
    let bestS = 0;
    for (let i = 1; i < pts.length; i++) {
      const [ax, ay] = pts[i - 1];
      const [bx, by] = pts[i];
      const vx = bx - ax, vy = by - ay;
      const l2 = vx * vx + vy * vy || 1;
      const t = clamp01(((x - ax) * vx + (y - ay) * vy) / l2);
      const px = ax + t * vx, py = ay + t * vy;
      const dist = Math.hypot(x - px, y - py);
      if (dist < bestD) {
        bestD = dist;
        bestS = cum[i - 1] + t * Math.sqrt(l2);
      }
    }
    return bestS;
  }
  return { total, sampleAtDist, projectToDist };
}

const LOOP = buildPolylineLookup(LOOP_PTS);

function normToWorldF1(xNorm, yNorm) {
  // Map 0..100 into a 66m x 52m schematic world plane
  return [(xNorm / 100 - 0.5) * 66, (yNorm / 100 - 0.5) * 52];
}

function createCircuitTexture() {
  const c = document.createElement('canvas');
  c.width = 1800; c.height = 1420;
  const ctx = c.getContext('2d');

  // Deep matte dark-emerald motorsport circuit infield
  ctx.fillStyle = '#193228';
  ctx.fillRect(0, 0, c.width, c.height);

  // Subtle tactical grid overlay
  ctx.strokeStyle = 'rgba(255, 255, 255, 0.045)';
  ctx.lineWidth = 2;
  for (let x = 0; x < c.width; x += 90) { ctx.beginPath(); ctx.moveTo(x, 0); ctx.lineTo(x, c.height); ctx.stroke(); }
  for (let y = 0; y < c.height; y += 90) { ctx.beginPath(); ctx.moveTo(0, y); ctx.lineTo(c.width, y); ctx.stroke(); }

  const toPx = ([xn, yn]) => [(xn / 100) * c.width, (yn / 100) * c.height];

  function strokeSmooth(pts, closed, width, color, dash = []) {
    ctx.save();
    ctx.strokeStyle = color;
    ctx.lineWidth = width;
    ctx.lineCap = 'round';
    ctx.lineJoin = 'round';
    ctx.setLineDash(dash);
    ctx.beginPath();
    const p0 = toPx(pts[0]);
    ctx.moveTo(p0[0], p0[1]);
    for (let i = 1; i < pts.length; i++) {
      const p = toPx(pts[i]);
      ctx.lineTo(p[0], p[1]);
    }
    if (closed) ctx.closePath();
    ctx.stroke();
    ctx.restore();
  }

  // Pit lane asphalt + dashed entry/exit + pit box highlight
  strokeSmooth(PIT_PTS, false, 46, '#232B35');
  strokeSmooth(PIT_PTS, false, 36, '#303945');
  strokeSmooth(PIT_PTS, false, 3, 'rgba(255,209,102,0.55)', [14, 14]);

  // Pit box at (50, 90)
  const [pbx, pby] = toPx([50, 90]);
  ctx.fillStyle = 'rgba(255, 209, 102, 0.25)';
  ctx.fillRect(pbx - 58, pby - 20, 116, 40);
  ctx.strokeStyle = '#FFD166';
  ctx.lineWidth = 4;
  ctx.strokeRect(pbx - 58, pby - 20, 116, 40);
  ctx.fillStyle = '#FFD166';
  ctx.font = 'bold 24px sans-serif';
  ctx.textAlign = 'center';
  ctx.fillText('PIT BOX', pbx, pby + 48);

  // Main circuit run-off border + red/white kerbs + dark asphalt + racing line
  strokeSmooth(LOOP_PTS, true, 92, '#243F34');
  strokeSmooth(LOOP_PTS, true, 76, '#E11D48', [18, 18]);
  strokeSmooth(LOOP_PTS, true, 76, '#F8FAFC', [0, 18, 18, 0]);
  strokeSmooth(LOOP_PTS, true, 64, '#2A323D');
  strokeSmooth(LOOP_PTS, true, 3, 'rgba(255, 255, 255, 0.16)', [24, 24]);

  // Checkered start/finish line on main straight at (50, 80)
  const [sfx, sfy] = toPx([50, 80]);
  for (let row = 0; row < 6; row++) {
    for (let col = 0; col < 2; col++) {
      ctx.fillStyle = (row + col) % 2 === 0 ? '#FFFFFF' : '#111827';
      ctx.fillRect(sfx - 10 + col * 10, sfy - 30 + row * 10, 10, 10);
    }
  }

  const tex = new THREE.CanvasTexture(c);
  tex.colorSpace = THREE.SRGBColorSpace;
  tex.anisotropy = 8;
  return tex;
}

export const formula1Adapter = {
  id: 'formula_1',
  hasBall: false,
  actorScale: 1.55,
  ballRadius: 0,
  sprintSpeedRef: 18,
  tagHeight: 2.6,
  skyColor: '#0E151C',
  fogDensity: 0.0008,

  normToWorld: normToWorldF1,

  // Smoothly interpolate F1 cars ALONG the schematic circuit loop when driving around the track!
  interpolatePath(fromNorm, toNorm, u, eventType) {
    if (eventType === 'drive') {
      const s0 = LOOP.projectToDist(fromNorm.x, fromNorm.y);
      const s1 = LOOP.projectToDist(toNorm.x, toNorm.y);
      let delta = s1 - s0;
      // Forward lap wrap-around whenever target is behind start along loop
      if (delta <= 1.0) delta += LOOP.total;
      const [nx, ny] = LOOP.sampleAtDist(s0 + delta * u);
      return normToWorldF1(nx, ny);
    }
    return normToWorldF1(
      fromNorm.x + (toNorm.x - fromNorm.x) * u,
      fromNorm.y + (toNorm.y - fromNorm.y) * u
    );
  },

  computeCamera() {
    // Shift target downward (+Z) so the schematic circuit occupies the TOP 55% of the 9:16 screen,
    // leaving the bottom 45% cleanly open for the F1 Timing Tower & Comparative Bars panel!
    return {
      pos: [0, 128, 28],
      target: [0, 0, 26],
      fov: 44
    };
  },

  buildEnvironment(scene) {
    const bg = new THREE.Mesh(
      new THREE.PlaneGeometry(240, 240),
      new THREE.MeshStandardMaterial({ color: 0x0f1720, roughness: 0.95 })
    );
    bg.rotation.x = -Math.PI / 2; bg.position.y = -0.05;
    scene.add(bg);

    const mapMesh = new THREE.Mesh(
      new THREE.PlaneGeometry(66, 52),
      new THREE.MeshStandardMaterial({ map: createCircuitTexture(), roughness: 0.85 })
    );
    mapMesh.rotation.x = -Math.PI / 2;
    mapMesh.receiveShadow = true;
    scene.add(mapMesh);

    return { update() {} };
  }
};
