import * as THREE from 'three';
import { mulberry32, lerp } from '../core/math.js';

// American Football 50-yard window (02_CLAUDE_CREATIVE / EP005):
// x in [0, 100]: 50 yards (45.72m), LOS at x = 30 (15 yd behind, 35 yd ahead)
// y in [0, 100]: 53.33 yards (48.77m)
const FIELD_L = 45.72;
const FIELD_W = 48.77;

function createGridironTexture() {
  const c = document.createElement('canvas');
  c.width = 2048; c.height = 2048;
  const ctx = c.getContext('2d');

  // 10 alternating 5-yard mowed turf bands along X
  const bands = 10;
  const bw = c.width / bands;
  for (let i = 0; i < bands; i++) {
    ctx.fillStyle = i % 2 === 0 ? '#3E7B3B' : '#356E33';
    ctx.fillRect(i * bw, 0, Math.ceil(bw) + 1, c.height);
  }
  const rng = mulberry32(9911);
  for (let i = 0; i < 36000; i++) {
    ctx.fillStyle = rng() > 0.5 ? 'rgba(255,255,240,0.025)' : 'rgba(10,30,10,0.032)';
    ctx.fillRect(rng() * c.width, rng() * c.height, 2, 2);
  }

  // Sidelines
  ctx.fillStyle = '#F8FAFC';
  ctx.fillRect(0, 0, c.width, 32);
  ctx.fillRect(0, c.height - 32, c.width, 32);

  // Yard lines every 5 yd (10 x-units)
  ctx.strokeStyle = 'rgba(248, 250, 252, 0.92)';
  ctx.lineWidth = 6;
  for (let i = 0; i <= 10; i++) {
    const x = i * bw;
    ctx.beginPath(); ctx.moveTo(x, 32); ctx.lineTo(x, c.height - 32); ctx.stroke();
  }

  // NFL Hash marks (y = 45.3% & 54.7%) every 1 yard (2 x-units)
  const h1 = 0.453 * c.height;
  const h2 = 0.547 * c.height;
  ctx.lineWidth = 5;
  for (let yd = 0; yd <= 50; yd++) {
    const x = (yd / 50) * c.width;
    ctx.beginPath(); ctx.moveTo(x, h1 - 14); ctx.lineTo(x, h1 + 14); ctx.stroke();
    ctx.beginPath(); ctx.moveTo(x, h2 - 14); ctx.lineTo(x, h2 + 14); ctx.stroke();
    // Sideline ticks
    ctx.beginPath(); ctx.moveTo(x, 42); ctx.lineTo(x, 68); ctx.stroke();
    ctx.beginPath(); ctx.moveTo(x, c.height - 68); ctx.lineTo(x, c.height - 42); ctx.stroke();
  }

  // Crisp stenciled yard numbers (20, 30, 40, 50, 40)
  ctx.fillStyle = 'rgba(248, 250, 252, 0.72)';
  ctx.font = 'bold 78px sans-serif';
  ctx.textAlign = 'center';
  ctx.textBaseline = 'middle';
  const labels = [[10, '20'], [30, '30'], [50, '40'], [70, '50'], [90, '40']];
  for (const [xn, txt] of labels) {
    const x = (xn / 100) * c.width;
    ctx.save(); ctx.translate(x, 0.22 * c.height); ctx.rotate(Math.PI / 2); ctx.fillText(txt, 0, 0); ctx.restore();
    ctx.save(); ctx.translate(x, 0.78 * c.height); ctx.rotate(-Math.PI / 2); ctx.fillText(txt, 0, 0); ctx.restore();
  }

  const tex = new THREE.CanvasTexture(c);
  tex.colorSpace = THREE.SRGBColorSpace;
  tex.anisotropy = 8;
  return tex;
}

export const americanFootballAdapter = {
  id: 'american_football',
  hasBall: true,
  actorScale: 1.25,
  ballRadius: 0.34,
  sprintSpeedRef: 6.2,
  tagHeight: 3.3,
  skyColor: '#1E2D3D',
  fogDensity: 0.0038,

  normToWorld(xNorm, yNorm) {
    return [(xNorm / 100 - 0.5) * FIELD_L, (yNorm / 100 - 0.5) * FIELD_W];
  },

  computeCamera(camCfg, u = 0) {
    // End-Zone All-22 broadcast view behind the offense looking +X (so LOS is in lower third of 9:16!)
    const tgt = camCfg?.target || { x: 38, y: 50 };
    const [fx, fz] = this.normToWorld(tgt.x, tgt.y);
    const push = /push-in/i.test(camCfg?.movement || '') ? lerp(1.0, 0.94, u) : 1.0;
    return {
      pos: [fx - 31.0 * push, 34.5 * push, fz * 0.2],
      target: [fx + 4.5, 0, fz * 0.15],
      fov: 48
    };
  },

  buildEnvironment(scene) {
    const apron = new THREE.Mesh(
      new THREE.PlaneGeometry(140, 140),
      new THREE.MeshStandardMaterial({ color: 0x223824, roughness: 0.95 })
    );
    apron.rotation.x = -Math.PI / 2; apron.position.y = -0.04; apron.receiveShadow = true;
    scene.add(apron);

    const field = new THREE.Mesh(
      new THREE.PlaneGeometry(FIELD_L, FIELD_W),
      new THREE.MeshStandardMaterial({ map: createGridironTexture(), roughness: 0.88 })
    );
    field.rotation.x = -Math.PI / 2; field.receiveShadow = true;
    scene.add(field);

    // Subtle stadium end-zone tiers far ahead (+X) so top 15% has stadium depth
    const standMat = new THREE.MeshStandardMaterial({ color: 0x334155, roughness: 0.9 });
    for (let r = 0; r < 6; r++) {
      const h = 1.1 + r * 0.85;
      const tier = new THREE.Mesh(new THREE.BoxGeometry(2.2, h, 80), standMat);
      tier.position.set(FIELD_L / 2 + 8 + r * 2.1, h / 2, 0);
      scene.add(tier);
    }

    return { update() {} };
  }
};
