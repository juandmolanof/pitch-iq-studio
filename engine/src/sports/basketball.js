import * as THREE from 'three';
import { mulberry32, lerp } from '../core/math.js';

// NBA Half-Court mapping (02_CLAUDE_CREATIVE / EP004):
// x in [0, 100]: 0 = half-court line (-7.165m), 100 = attacking baseline (+7.165m) -> 14.33m
// y in [0, 100]: 0 = left sideline (-7.62m), 100 = right sideline (+7.62m) -> 15.24m
// Rim center at (88.8, 50) -> x = +5.56m, z = 0, rim height = 3.05m
const COURT_L = 14.33;
const COURT_W = 15.24;

function createHardwoodTexture() {
  const c = document.createElement('canvas');
  c.width = 1600; c.height = 1700;
  const ctx = c.getContext('2d');

  // Warm maple hardwood planks
  const rng = mulberry32(2026);
  const plankH = 20;
  for (let y = 0; y < c.height; y += plankH) {
    let x = -(rng() * 140);
    while (x < c.width) {
      const pw = 110 + rng() * 140;
      const tone = 204 + Math.floor((rng() - 0.5) * 24);
      ctx.fillStyle = `rgb(${tone}, ${Math.floor(tone * 0.78)}, ${Math.floor(tone * 0.50)})`;
      ctx.fillRect(x, y, pw - 1, plankH - 1);
      ctx.strokeStyle = 'rgba(92, 58, 28, 0.16)';
      ctx.lineWidth = 1;
      ctx.strokeRect(x, y, pw, plankH);
      x += pw;
    }
  }

  const padX = 110, padY = 110;
  const cw = c.width - padX * 2, ch = c.height - padY * 2;
  const pxX = cw / COURT_L;
  const pxY = ch / COURT_W;

  // Dark slate/navy painted key (x = 59.5..100, y = 34..66)
  const keyX0 = padX + 0.595 * cw;
  const keyW = 0.405 * cw;
  const keyY0 = padY + 0.34 * ch;
  const keyH = 0.32 * ch;
  ctx.fillStyle = 'rgba(22, 34, 52, 0.88)';
  ctx.fillRect(keyX0, keyY0, keyW, keyH);

  // Subtle dark border apron
  ctx.strokeStyle = '#FFFFFF';
  ctx.lineWidth = 6;
  ctx.strokeRect(padX, padY, cw, ch);

  // Paint outline + free-throw line + circle
  ctx.strokeStyle = '#F8FAFC';
  ctx.lineWidth = 5;
  ctx.strokeRect(keyX0, keyY0, keyW, keyH);
  const midY = padY + ch / 2;
  ctx.beginPath();
  ctx.arc(keyX0, midY, 1.83 * pxY, 0, Math.PI * 2);
  ctx.stroke();

  // Half-court center circle arc on left edge
  ctx.beginPath();
  ctx.arc(padX, midY, 1.83 * pxY, -Math.PI / 2, Math.PI / 2);
  ctx.stroke();

  // 3-point arc (radius 7.24m around rim at (88.8, 50)) + corner 3 lines
  const rimX = padX + 0.888 * cw;
  const cornerMargin = 0.91 * pxY;
  const arcR = 7.24 * pxX;
  const dyCorner = (ch / 2) - cornerMargin;
  const cornerAngle = Math.asin(Math.min(0.95, dyCorner / arcR));
  const cornerX = rimX - Math.cos(cornerAngle) * arcR;

  ctx.beginPath();
  ctx.moveTo(padX + cw, padY + cornerMargin);
  ctx.lineTo(cornerX, padY + cornerMargin);
  ctx.arc(rimX, midY, arcR, Math.PI + cornerAngle, Math.PI - cornerAngle, true);
  ctx.lineTo(padX + cw, padY + ch - cornerMargin);
  ctx.stroke();

  // Restricted area arc
  ctx.beginPath();
  ctx.arc(rimX, midY, 1.22 * pxX, Math.PI / 2, Math.PI * 1.5);
  ctx.stroke();

  const tex = new THREE.CanvasTexture(c);
  tex.colorSpace = THREE.SRGBColorSpace;
  tex.anisotropy = 8;
  return { tex, padRatioX: padX / c.width, padRatioY: padY / c.height };
}

function createHoop(rimWorldX) {
  const g = new THREE.Group();
  const poleMat = new THREE.MeshStandardMaterial({ color: 0x1e293b, roughness: 0.45, metalness: 0.4 });
  const padMat = new THREE.MeshStandardMaterial({ color: 0x0f172a, roughness: 0.8 });
  const glassMat = new THREE.MeshStandardMaterial({ color: 0xe2f1ff, transparent: true, opacity: 0.42, roughness: 0.15, metalness: 0.1 });
  const rimMat = new THREE.MeshStandardMaterial({ color: 0xf97316, roughness: 0.35, metalness: 0.3 });

  // Stanchion behind baseline
  const base = new THREE.Mesh(new THREE.BoxGeometry(1.1, 1.4, 1.1), padMat);
  base.position.set(rimWorldX + 2.3, 0.7, 0); g.add(base);
  const mast = new THREE.Mesh(new THREE.BoxGeometry(0.28, 3.6, 0.28), poleMat);
  mast.position.set(rimWorldX + 2.1, 2.2, 0); g.add(mast);
  const boom = new THREE.Mesh(new THREE.BoxGeometry(1.8, 0.22, 0.22), poleMat);
  boom.position.set(rimWorldX + 1.25, 3.35, 0); g.add(boom);

  // Glass Backboard
  const board = new THREE.Mesh(new THREE.BoxGeometry(0.08, 1.07, 1.83), glassMat);
  board.position.set(rimWorldX + 0.36, 3.35, 0); g.add(board);
  const border = new THREE.Mesh(new THREE.BoxGeometry(0.09, 1.12, 1.88), new THREE.MeshBasicMaterial({ color: 0xffffff, wireframe: true }));
  border.position.copy(board.position); g.add(border);

  // Orange Rim (y = 3.05m) + tapered white net
  const rim = new THREE.Mesh(new THREE.TorusGeometry(0.24, 0.025, 10, 24), rimMat);
  rim.rotation.x = Math.PI / 2;
  rim.position.set(rimWorldX, 3.05, 0); g.add(rim);

  const net = new THREE.Mesh(
    new THREE.CylinderGeometry(0.24, 0.14, 0.45, 14, 1, true),
    new THREE.MeshBasicMaterial({ color: 0xf8fafc, wireframe: true, transparent: true, opacity: 0.85 })
  );
  net.position.set(rimWorldX, 2.82, 0); g.add(net);

  return g;
}

export const basketballAdapter = {
  id: 'basketball',
  hasBall: true,
  actorScale: 0.78,
  ballRadius: 0.26,
  sprintSpeedRef: 3.8,
  tagHeight: 2.35,
  skyColor: '#131B26',
  fogDensity: 0.008,

  normToWorld(xNorm, yNorm) {
    return [(xNorm / 100 - 0.5) * COURT_L, (yNorm / 100 - 0.5) * COURT_W];
  },

  computeCamera(camCfg, u = 0) {
    const tgt = camCfg?.target || { x: 55, y: 50 };
    const [fx, fz] = this.normToWorld(tgt.x, tgt.y);
    const push = /push-in/i.test(camCfg?.movement || '') ? lerp(1.0, 0.94, u) : 1.0;
    // Elevated behind-offense / overhead-tilted half-court angle framing the full 3pt arc + rim cleanly in 9:16!
    return {
      pos: [fx - 17.5 * push, 19.5 * push, fz * 0.25],
      target: [fx + 1.4, 0, fz * 0.15],
      fov: 44
    };
  },

  buildEnvironment(scene) {
    // Dark arena surround floor
    const floor = new THREE.Mesh(
      new THREE.PlaneGeometry(90, 90),
      new THREE.MeshStandardMaterial({ color: 0x16202e, roughness: 0.88 })
    );
    floor.rotation.x = -Math.PI / 2; floor.position.y = -0.04; floor.receiveShadow = true;
    scene.add(floor);

    const { tex, padRatioX, padRatioY } = createHardwoodTexture();
    const court = new THREE.Mesh(
      new THREE.PlaneGeometry(COURT_L / (1 - 2 * padRatioX), COURT_W / (1 - 2 * padRatioY)),
      new THREE.MeshStandardMaterial({ map: tex, roughness: 0.38, metalness: 0.08 })
    );
    court.rotation.x = -Math.PI / 2; court.receiveShadow = true;
    scene.add(court);

    // 3D Basketball Hoop at x = 88.8 -> world x = +5.56
    const [rimX] = this.normToWorld(88.8, 50);
    scene.add(createHoop(rimX));

    // Arena stepped baseline stands behind the hoop (visible at top of 9:16!)
    const standMat = new THREE.MeshStandardMaterial({ color: 0x1e293b, roughness: 0.85 });
    const seatAccent = new THREE.MeshStandardMaterial({ color: 0x334155, roughness: 0.8 });
    for (let r = 0; r < 6; r++) {
      const h = 0.55 + r * 0.45;
      const tier = new THREE.Mesh(new THREE.BoxGeometry(1.1, h, 30), r % 2 === 0 ? standMat : seatAccent);
      tier.position.set(COURT_L / 2 + 3.4 + r * 1.05, h / 2, 0);
      scene.add(tier);
    }
    // Glowing arena LED ribbon along baseline
    const led = new THREE.Mesh(new THREE.BoxGeometry(0.18, 0.55, 19), new THREE.MeshBasicMaterial({ color: 0x2f6bff }));
    led.position.set(COURT_L / 2 + 2.6, 0.32, 0);
    scene.add(led);

    return { update() {} };
  }
};
