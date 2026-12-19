import * as THREE from 'three';

// Pluggable sport adapter scaffolds for the remaining 5 sports in PITCH IQ Studio's multi-sport roadmap:
// Tennis, Ice Hockey, Baseball, Rugby, Volleyball.
// Each defines normalized 0–100 coordinate bounds, ball/equipment behavior, camera geometry, and court/rink/field surface
// so future episodes can be upgraded with bespoke 3D props without touching the shared core!

function makeGenericCourtAdapter({ id, lengthM, widthM, surfaceColor, lineColor, ballRadius = 0.25, actorScale = 1.1 }) {
  return {
    id,
    scaffold: true,
    hasBall: true,
    actorScale,
    ballRadius,
    sprintSpeedRef: 6.0,
    tagHeight: 2.8,
    skyColor: '#141D26',
    fogDensity: 0.004,
    normToWorld(xNorm, yNorm) {
      return [(xNorm / 100 - 0.5) * lengthM, (yNorm / 100 - 0.5) * widthM];
    },
    computeCamera(camCfg) {
      const tgt = camCfg?.target || { x: 50, y: 50 };
      const [fx, fz] = this.normToWorld(tgt.x, tgt.y);
      const span = Math.max(lengthM, widthM);
      return { pos: [fx, span * 0.72, fz + span * 0.65], target: [fx, 0, fz], fov: 42 };
    },
    buildEnvironment(scene) {
      const c = document.createElement('canvas');
      c.width = 1024; c.height = 1024;
      const ctx = c.getContext('2d');
      ctx.fillStyle = surfaceColor;
      ctx.fillRect(0, 0, 1024, 1024);
      ctx.strokeStyle = lineColor;
      ctx.lineWidth = 8;
      ctx.strokeRect(48, 48, 928, 928);
      ctx.beginPath(); ctx.moveTo(512, 48); ctx.lineTo(512, 976); ctx.stroke();
      const tex = new THREE.CanvasTexture(c);
      tex.colorSpace = THREE.SRGBColorSpace;
      const mesh = new THREE.Mesh(
        new THREE.PlaneGeometry(lengthM, widthM),
        new THREE.MeshStandardMaterial({ map: tex, roughness: 0.85 })
      );
      mesh.rotation.x = -Math.PI / 2; mesh.receiveShadow = true;
      scene.add(mesh);
      return { update() {} };
    }
  };
}

export const tennisAdapter = makeGenericCourtAdapter({
  id: 'tennis', lengthM: 23.77, widthM: 10.97, surfaceColor: '#256395', lineColor: '#FFFFFF', ballRadius: 0.14, actorScale: 0.85
});

export const iceHockeyAdapter = makeGenericCourtAdapter({
  id: 'ice_hockey', lengthM: 60.96, widthM: 25.91, surfaceColor: '#DCEBF7', lineColor: '#DC2626', ballRadius: 0.18, actorScale: 1.25
});

export const baseballAdapter = makeGenericCourtAdapter({
  id: 'baseball', lengthM: 90.0, widthM: 90.0, surfaceColor: '#48813D', lineColor: '#FFFFFF', ballRadius: 0.22, actorScale: 1.45
});

export const rugbyAdapter = makeGenericCourtAdapter({
  id: 'rugby', lengthM: 100.0, widthM: 70.0, surfaceColor: '#4D8B42', lineColor: '#FFFFFF', ballRadius: 0.40, actorScale: 1.55
});

export const volleyballAdapter = makeGenericCourtAdapter({
  id: 'volleyball', lengthM: 18.0, widthM: 9.0, surfaceColor: '#D68D4B', lineColor: '#FFFFFF', ballRadius: 0.20, actorScale: 0.82
});
