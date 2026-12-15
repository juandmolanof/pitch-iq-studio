import * as THREE from 'three';
import { mulberry32, lerp } from '../core/math.js';

const PITCH_L = 105;
const PITCH_W = 68;
const HALF_L = PITCH_L / 2;
const HALF_W = PITCH_W / 2;

function createPitchTexture() {
  const c = document.createElement('canvas');
  c.width = 2048; c.height = 1326;
  const ctx = c.getContext('2d');
  const stripes = 18;
  const sw = c.width / stripes;
  for (let i = 0; i < stripes; i++) {
    ctx.fillStyle = i % 2 === 0 ? '#559648' : '#4A883E';
    ctx.fillRect(i * sw, 0, Math.ceil(sw) + 1, c.height);
  }
  const rng = mulberry32(1337);
  for (let i = 0; i < 40000; i++) {
    ctx.fillStyle = rng() > 0.5 ? 'rgba(255,255,235,0.03)' : 'rgba(18,45,15,0.036)';
    ctx.fillRect(rng() * c.width, rng() * c.height, 1 + rng() * 3, 1.5);
  }
  const padX = 88, padY = 64;
  const fw = c.width - padX * 2, fh = c.height - padY * 2;
  const pxPerM = fw / PITCH_L;
  ctx.strokeStyle = 'rgba(246, 250, 245, 0.94)';
  ctx.fillStyle = 'rgba(246, 250, 245, 0.94)';
  ctx.lineWidth = 4.2;
  ctx.strokeRect(padX, padY, fw, fh);
  const midX = padX + fw / 2, midY = padY + fh / 2;
  ctx.beginPath(); ctx.moveTo(midX, padY); ctx.lineTo(midX, padY + fh); ctx.stroke();
  ctx.beginPath(); ctx.arc(midX, midY, 9.15 * pxPerM, 0, Math.PI * 2); ctx.stroke();
  ctx.beginPath(); ctx.arc(midX, midY, 5.5, 0, Math.PI * 2); ctx.fill();

  const penD = 16.5 * pxPerM, penH = 40.32 * pxPerM;
  const sixD = 5.5 * pxPerM, sixH = 18.32 * pxPerM;
  const spotDist = 11 * pxPerM, arcR = 9.15 * pxPerM;
  const arcAngle = Math.acos((penD - spotDist) / arcR);

  ctx.strokeRect(padX, midY - penH / 2, penD, penH);
  ctx.strokeRect(padX, midY - sixH / 2, sixD, sixH);
  ctx.beginPath(); ctx.arc(padX + spotDist, midY, 4.5, 0, Math.PI * 2); ctx.fill();
  ctx.beginPath(); ctx.arc(padX + spotDist, midY, arcR, -arcAngle, arcAngle); ctx.stroke();

  ctx.strokeRect(padX + fw - penD, midY - penH / 2, penD, penH);
  ctx.strokeRect(padX + fw - sixD, midY - sixH / 2, sixD, sixH);
  ctx.beginPath(); ctx.arc(padX + fw - spotDist, midY, 4.5, 0, Math.PI * 2); ctx.fill();
  ctx.beginPath(); ctx.arc(padX + fw - spotDist, midY, arcR, Math.PI - arcAngle, Math.PI + arcAngle); ctx.stroke();

  const cr = 1.4 * pxPerM;
  ctx.beginPath(); ctx.arc(padX, padY, cr, 0, Math.PI / 2); ctx.stroke();
  ctx.beginPath(); ctx.arc(padX + fw, padY, cr, Math.PI / 2, Math.PI); ctx.stroke();
  ctx.beginPath(); ctx.arc(padX, padY + fh, cr, -Math.PI / 2, 0); ctx.stroke();
  ctx.beginPath(); ctx.arc(padX + fw, padY + fh, cr, Math.PI, Math.PI * 1.5); ctx.stroke();

  const tex = new THREE.CanvasTexture(c);
  tex.colorSpace = THREE.SRGBColorSpace;
  tex.anisotropy = 8;
  return { tex, padRatioX: padX / c.width, padRatioY: padY / c.height };
}

function createNetTexture() {
  const c = document.createElement('canvas');
  c.width = 256; c.height = 256;
  const ctx = c.getContext('2d');
  ctx.strokeStyle = 'rgba(245, 250, 248, 0.74)';
  ctx.lineWidth = 3;
  for (let i = 0; i <= 256; i += 24) {
    ctx.beginPath(); ctx.moveTo(i, 0); ctx.lineTo(i, 256); ctx.stroke();
    ctx.beginPath(); ctx.moveTo(0, i); ctx.lineTo(256, i); ctx.stroke();
  }
  const tex = new THREE.CanvasTexture(c);
  tex.wrapS = THREE.RepeatWrapping; tex.wrapT = THREE.RepeatWrapping; tex.repeat.set(3, 1.5);
  return tex;
}

function createGoal(sideSign, netTex) {
  const g = new THREE.Group();
  const goalW = 7.32, goalH = 2.44, goalD = 2.3;
  const postMat = new THREE.MeshStandardMaterial({ color: 0xf7faf8, roughness: 0.35 });
  const netMat = new THREE.MeshStandardMaterial({ map: netTex, transparent: true, opacity: 0.8, side: THREE.DoubleSide, depthWrite: false });
  const postGeo = new THREE.CylinderGeometry(0.11, 0.11, goalH, 12);
  for (const sz of [-goalW / 2, goalW / 2]) {
    const post = new THREE.Mesh(postGeo, postMat);
    post.position.set(0, goalH / 2, sz); post.castShadow = true; g.add(post);
  }
  const barGeo = new THREE.CylinderGeometry(0.11, 0.11, goalW + 0.22, 12);
  barGeo.rotateX(Math.PI / 2);
  const bar = new THREE.Mesh(barGeo, postMat);
  bar.position.set(0, goalH, 0); g.add(bar);

  const backX = sideSign * goalD;
  const netGroup = new THREE.Group();
  const backNet = new THREE.Mesh(new THREE.PlaneGeometry(goalW, goalH), netMat);
  backNet.rotation.y = Math.PI / 2; backNet.position.set(backX, goalH / 2, 0); netGroup.add(backNet);
  const topNet = new THREE.Mesh(new THREE.PlaneGeometry(goalD, goalW), netMat);
  topNet.rotation.x = Math.PI / 2; topNet.position.set(backX / 2, goalH, 0); netGroup.add(topNet);
  for (const sz of [-goalW / 2, goalW / 2]) {
    const sideNet = new THREE.Mesh(new THREE.PlaneGeometry(goalD, goalH), netMat);
    sideNet.position.set(backX / 2, goalH / 2, sz); netGroup.add(sideNet);
  }
  g.add(netGroup);
  g.position.set(sideSign * HALF_L, 0, 0);
  return { group: g, netGroup };
}

export const footballAdapter = {
  id: 'football',
  hasBall: true,
  actorScale: 1.62,
  ballRadius: 0.48,
  sprintSpeedRef: 7.2,
  tagHeight: 4.1,
  skyColor: '#C7D9CE',
  fogDensity: 0.0021,

  normToWorld(xNorm, yNorm) {
    return [(xNorm / 100 - 0.5) * PITCH_L, (yNorm / 100 - 0.5) * PITCH_W];
  },

  computeCamera(camCfg, u = 0) {
    const tgt = camCfg?.target || { x: 50, y: 50 };
    const [fx, fz] = this.normToWorld(tgt.x, tgt.y);
    const pushFactor = /push-in/i.test(camCfg?.movement || '') ? lerp(1.0, 0.94, u) : 1.0;
    // Clamp focusZ slightly toward far stands so pitch + bleachers/trees always frame cleanly in 9:16
    const clampedZ = Math.max(-14, Math.min(18, fz));
    return {
      pos: [fx, 46.5 * pushFactor, clampedZ + 52.5 * pushFactor],
      target: [fx, 0, clampedZ - 5.5],
      fov: 40
    };
  },

  buildEnvironment(scene) {
    const rng = mulberry32(4207);
    const apron = new THREE.Mesh(
      new THREE.PlaneGeometry(260, 190),
      new THREE.MeshStandardMaterial({ color: 0x3b6e35, roughness: 0.95 })
    );
    apron.rotation.x = -Math.PI / 2; apron.position.y = -0.04; apron.receiveShadow = true;
    scene.add(apron);

    const { tex, padRatioX, padRatioY } = createPitchTexture();
    const pitch = new THREE.Mesh(
      new THREE.PlaneGeometry(PITCH_L / (1 - 2 * padRatioX), PITCH_W / (1 - 2 * padRatioY)),
      new THREE.MeshStandardMaterial({ map: tex, roughness: 0.9 })
    );
    pitch.rotation.x = -Math.PI / 2; pitch.receiveShadow = true;
    scene.add(pitch);

    const netTex = createNetTexture();
    const leftGoal = createGoal(-1, netTex);
    const rightGoal = createGoal(1, netTex);
    scene.add(leftGoal.group); scene.add(rightGoal.group);

    // Bleachers, trees, skyline & floodlights on far side (z < -36)
    const concreteMat = new THREE.MeshStandardMaterial({ color: 0x9aa49e, roughness: 0.92 });
    const stairMat = new THREE.MeshStandardMaterial({ color: 0x828d86, roughness: 0.94 });
    const standBaseZ = -HALF_W - 7.8;

    const board = new THREE.Mesh(new THREE.BoxGeometry(118, 0.95, 0.35), new THREE.MeshStandardMaterial({ color: 0x162129, roughness: 0.65 }));
    board.position.set(0, 0.48, -HALF_W - 2.6); scene.add(board);
    const boardTrim = new THREE.Mesh(new THREE.BoxGeometry(118, 0.1, 0.38), new THREE.MeshStandardMaterial({ color: 0x22e58a, emissive: 0x0b4a2c, emissiveIntensity: 0.35 }));
    boardTrim.position.set(0, 0.94, -HALF_W - 2.6); scene.add(boardTrim);

    for (let row = 0; row < 7; row++) {
      const h = 0.65 + row * 0.52;
      const tier = new THREE.Mesh(new THREE.BoxGeometry(170, h, 1.35), row % 2 === 0 ? concreteMat : stairMat);
      tier.position.set(0, h / 2, standBaseZ - row * 1.25); tier.receiveShadow = true; scene.add(tier);
    }
    const trunkMat = new THREE.MeshStandardMaterial({ color: 0x5c4738, roughness: 0.95 });
    const foliageMats = [0x4c7c48, 0x5b8a52, 0x416d3e, 0x67945b].map((col) => new THREE.MeshStandardMaterial({ color: col, roughness: 0.88 }));
    for (let tx = -82; tx <= 82; tx += 5.4) {
      const s = 0.85 + rng() * 0.55;
      const tree = new THREE.Group();
      const trunk = new THREE.Mesh(new THREE.CylinderGeometry(0.28 * s, 0.42 * s, 3.6 * s, 7), trunkMat);
      trunk.position.y = 1.8 * s; tree.add(trunk);
      const crown = new THREE.Mesh(new THREE.DodecahedronGeometry(2.3 * s, 1), foliageMats[Math.floor(rng() * foliageMats.length)]);
      crown.position.y = 4.8 * s; tree.add(crown);
      tree.position.set(tx + (rng() - 0.5) * 2, 0, standBaseZ - 11.4 - rng() * 3.5);
      scene.add(tree);
    }
    const bldgColors = [0xa8b5ad, 0x99a8a0, 0xb2beb7, 0x8e9d95];
    for (let bx = -96; bx <= 96; bx += 11.5) {
      const bh = 16 + rng() * 14;
      const bldg = new THREE.Mesh(new THREE.BoxGeometry(7.2 + rng() * 4, bh, 6), new THREE.MeshStandardMaterial({ color: bldgColors[Math.floor(rng() * bldgColors.length)], roughness: 0.94 }));
      bldg.position.set(bx, bh / 2, standBaseZ - 19 - rng() * 6);
      scene.add(bldg);
    }

    return {
      update(t, ripple) {
        leftGoal.netGroup.scale.x = 1 + Math.sin(t * 28) * 0.14 * (ripple?.left || 0);
        rightGoal.netGroup.scale.x = 1 + Math.sin(t * 28) * 0.14 * (ripple?.right || 0);
      }
    };
  }
};
