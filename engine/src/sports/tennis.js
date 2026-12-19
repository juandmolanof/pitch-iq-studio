import * as THREE from 'three';
import { lerp } from '../core/math.js';

// Championship Tennis Hard Court (exact EP011 normalized 0-100 mapping):
// x: 0 = 3.5m behind Player A baseline, 100 = 3.5m behind Player B baseline -> total 30.77m
//    Player A baseline x = 11.37, Net x = 50.0, Player B baseline x = 88.63
// y: 0..100 -> 16.97m wide (doubles court 10.97m centered + 3m side run-off each side)
const WIN_L = 30.77;
const WIN_W = 16.97;

function createTennisCourtTexture() {
  const c = document.createElement('canvas');
  c.width = 2048; c.height = 1130;
  const ctx = c.getContext('2d');

  // Outer emerald championship run-off apron
  ctx.fillStyle = '#1E6B47';
  ctx.fillRect(0, 0, c.width, c.height);

  const xPx = (xn) => (xn / 100) * c.width;
  const yPx = (yn) => (yn / 100) * c.height;

  // Inner cobalt blue hard court (x: 11.37..88.63, y: 17.7..82.3 -> 10.97m doubles width)
  const cx0 = xPx(11.37), cx1 = xPx(88.63);
  const cy0 = yPx(17.7),  cy1 = yPx(82.3);
  const cw = cx1 - cx0, ch = cy1 - cy0;

  ctx.fillStyle = '#1D5B9B';
  ctx.fillRect(cx0, cy0, cw, ch);

  // Subtle court surface micro-sheen gradient
  const grad = ctx.createLinearGradient(cx0, 0, cx1, 0);
  grad.addColorStop(0, 'rgba(255,255,255,0.04)');
  grad.addColorStop(0.5, 'rgba(255,255,255,0.0)');
  grad.addColorStop(1, 'rgba(0,0,0,0.06)');
  ctx.fillStyle = grad;
  ctx.fillRect(cx0, cy0, cw, ch);

  // Crisp white court lines
  ctx.strokeStyle = '#F8FAFC';
  ctx.lineWidth = 7;

  // Outer doubles perimeter
  ctx.strokeRect(cx0, cy0, cw, ch);

  // Singles sidelines (8.23m centered -> 1.37m inside each doubles sideline)
  const alleyPx = (1.37 / 10.97) * ch;
  const sy0 = cy0 + alleyPx, sy1 = cy1 - alleyPx;
  ctx.beginPath();
  ctx.moveTo(cx0, sy0); ctx.lineTo(cx1, sy0);
  ctx.moveTo(cx0, sy1); ctx.lineTo(cx1, sy1);
  ctx.stroke();

  // Service lines (6.40m from net -> 5.485m from each baseline)
  const servOff = (5.485 / 23.77) * cw;
  const slA = cx0 + servOff, slB = cx1 - servOff;
  ctx.beginPath();
  ctx.moveTo(slA, sy0); ctx.lineTo(slA, sy1);
  ctx.moveTo(slB, sy0); ctx.lineTo(slB, sy1);
  // Center service line
  const midY = (cy0 + cy1) / 2;
  ctx.moveTo(slA, midY); ctx.lineTo(slB, midY);
  // Center baseline marks
  ctx.moveTo(cx0, midY); ctx.lineTo(cx0 + 18, midY);
  ctx.moveTo(cx1, midY); ctx.lineTo(cx1 - 18, midY);
  ctx.stroke();

  // Subtle net shadow line at x = 50
  ctx.strokeStyle = 'rgba(10, 20, 32, 0.35)';
  ctx.lineWidth = 10;
  ctx.beginPath(); ctx.moveTo(xPx(50), cy0 - 20); ctx.lineTo(xPx(50), cy1 + 20); ctx.stroke();

  const tex = new THREE.CanvasTexture(c);
  tex.colorSpace = THREE.SRGBColorSpace;
  tex.anisotropy = 8;
  return tex;
}

function createNetMesh() {
  const g = new THREE.Group();
  const netW = 12.2;
  const postMat = new THREE.MeshStandardMaterial({ color: 0x1e293b, roughness: 0.4, metalness: 0.4 });
  const tapeMat = new THREE.MeshStandardMaterial({ color: 0xffffff, roughness: 0.35 });

  // Posts at both ends of net (height 1.07m)
  for (const sz of [-netW / 2, netW / 2]) {
    const post = new THREE.Mesh(new THREE.CylinderGeometry(0.06, 0.06, 1.07, 10), postMat);
    post.position.set(0, 0.535, sz);
    post.castShadow = true;
    g.add(post);
  }

  // Woven net canvas texture
  const c = document.createElement('canvas');
  c.width = 512; c.height = 128;
  const ctx = c.getContext('2d');
  ctx.strokeStyle = 'rgba(240, 248, 255, 0.82)';
  ctx.lineWidth = 3;
  for (let x = 0; x <= 512; x += 16) { ctx.beginPath(); ctx.moveTo(x, 0); ctx.lineTo(x, 128); ctx.stroke(); }
  for (let y = 0; y <= 128; y += 16) { ctx.beginPath(); ctx.moveTo(0, y); ctx.lineTo(512, y); ctx.stroke(); }
  const netTex = new THREE.CanvasTexture(c);
  netTex.wrapS = THREE.RepeatWrapping; netTex.repeat.set(4, 1);

  const mesh = new THREE.Mesh(
    new THREE.PlaneGeometry(netW, 0.96),
    new THREE.MeshStandardMaterial({ map: netTex, transparent: true, opacity: 0.85, side: THREE.DoubleSide, depthWrite: false })
  );
  mesh.rotation.y = Math.PI / 2;
  mesh.position.set(0, 0.48, 0);
  g.add(mesh);

  // Crisp white top net tape + center strap (0.914m center!)
  const tape = new THREE.Mesh(new THREE.BoxGeometry(0.06, 0.09, netW), tapeMat);
  tape.position.set(0, 0.98, 0);
  g.add(tape);

  const strap = new THREE.Mesh(new THREE.BoxGeometry(0.07, 0.95, 0.08), tapeMat);
  strap.position.set(0, 0.475, 0);
  g.add(strap);

  return g;
}

export const tennisAdapter = {
  id: 'tennis',
  hasBall: true,
  actorScale: 0.96,
  ballRadius: 0.22,
  sprintSpeedRef: 4.5,
  tagHeight: 2.8,
  skyColor: '#122230',
  fogDensity: 0.0045,

  normToWorld(xNorm, yNorm) {
    return [(xNorm / 100 - 0.5) * WIN_L, (yNorm / 100 - 0.5) * WIN_W];
  },

  computeCamera(camCfg, u = 0) {
    // High behind Player A's baseline looking +X across the full Grand Slam court (both players cleanly framed!)
    const push = lerp(1.0, 0.93, u);
    return {
      pos: [-27.5 * push, 22.0 * push, 0],
      target: [-0.8, 0, 0],
      fov: 45
    };
  },

  buildEnvironment(scene) {
    const outer = new THREE.Mesh(
      new THREE.PlaneGeometry(120, 120),
      new THREE.MeshStandardMaterial({ color: 0x164a33, roughness: 0.92 })
    );
    outer.rotation.x = -Math.PI / 2; outer.position.y = -0.04; outer.receiveShadow = true;
    scene.add(outer);

    const court = new THREE.Mesh(
      new THREE.PlaneGeometry(WIN_L, WIN_W),
      new THREE.MeshStandardMaterial({ map: createTennisCourtTexture(), roughness: 0.72 })
    );
    court.rotation.x = -Math.PI / 2; court.receiveShadow = true;
    scene.add(court);

    // 3D Net at x = 50 -> world x = 0
    scene.add(createNetMesh());

    // Championship stadium back wall + tiered stands behind Player B's baseline (+X)
    const wall = new THREE.Mesh(
      new THREE.BoxGeometry(0.4, 2.2, 26),
      new THREE.MeshStandardMaterial({ color: 0x0f2d47, roughness: 0.65 })
    );
    wall.position.set(WIN_L / 2 + 2.2, 1.1, 0);
    scene.add(wall);

    const trim = new THREE.Mesh(
      new THREE.BoxGeometry(0.44, 0.16, 26),
      new THREE.MeshBasicMaterial({ color: 0x22e58a })
    );
    trim.position.set(WIN_L / 2 + 2.2, 2.15, 0);
    scene.add(trim);

    const standMat = new THREE.MeshStandardMaterial({ color: 0x1e293b, roughness: 0.88 });
    const seatMat = new THREE.MeshStandardMaterial({ color: 0x2a3b4f, roughness: 0.85 });
    for (let r = 0; r < 6; r++) {
      const h = 0.75 + r * 0.58;
      const tier = new THREE.Mesh(new THREE.BoxGeometry(1.25, h, 34), r % 2 === 0 ? standMat : seatMat);
      tier.position.set(WIN_L / 2 + 3.6 + r * 1.2, h / 2 + 1.5, 0);
      scene.add(tier);
    }

    // Umpire chair on sideline
    const chair = new THREE.Mesh(new THREE.BoxGeometry(0.7, 2.1, 0.7), new THREE.MeshStandardMaterial({ color: 0xf1f5f9, roughness: 0.5 }));
    chair.position.set(0, 1.05, -WIN_W / 2 + 1.1);
    scene.add(chair);

    return { update() {} };
  }
};
