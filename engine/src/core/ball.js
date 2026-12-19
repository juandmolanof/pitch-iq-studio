import * as THREE from 'three';

function createFootballTexture() {
  const c = document.createElement('canvas');
  c.width = 512; c.height = 256;
  const ctx = c.getContext('2d');
  ctx.fillStyle = '#F7F9FA';
  ctx.fillRect(0, 0, 512, 256);
  ctx.fillStyle = '#18202B';
  for (const [cx, cy] of [[64,64],[192,64],[320,64],[448,64],[128,128],[256,128],[384,128],[64,192],[192,192],[320,192],[448,192]]) {
    ctx.beginPath();
    for (let i = 0; i < 5; i++) {
      const a = (i * Math.PI * 2) / 5 - Math.PI / 2;
      const px = cx + Math.cos(a) * 20;
      const py = cy + Math.sin(a) * 20;
      i === 0 ? ctx.moveTo(px, py) : ctx.lineTo(px, py);
    }
    ctx.closePath();
    ctx.fill();
  }
  const tex = new THREE.CanvasTexture(c);
  tex.colorSpace = THREE.SRGBColorSpace;
  return tex;
}

function createBasketballTexture() {
  const c = document.createElement('canvas');
  c.width = 512; c.height = 256;
  const ctx = c.getContext('2d');
  ctx.fillStyle = '#EA6A1A';
  ctx.fillRect(0, 0, 512, 256);
  ctx.strokeStyle = '#1C1410';
  ctx.lineWidth = 7;
  ctx.beginPath(); ctx.moveTo(0, 128); ctx.lineTo(512, 128); ctx.stroke();
  for (const x of [128, 384]) {
    ctx.beginPath(); ctx.moveTo(x, 0); ctx.lineTo(x, 256); ctx.stroke();
  }
  const tex = new THREE.CanvasTexture(c);
  tex.colorSpace = THREE.SRGBColorSpace;
  return tex;
}

function createGridironBallTexture() {
  const c = document.createElement('canvas');
  c.width = 256; c.height = 128;
  const ctx = c.getContext('2d');
  ctx.fillStyle = '#7C3E1D';
  ctx.fillRect(0, 0, 256, 128);
  // White stripes + laces
  ctx.fillStyle = '#F8FAFC';
  ctx.fillRect(40, 0, 12, 128);
  ctx.fillRect(204, 0, 12, 128);
  ctx.fillRect(102, 58, 52, 6);
  for (let lx = 108; lx <= 148; lx += 8) ctx.fillRect(lx, 50, 3, 22);
  const tex = new THREE.CanvasTexture(c);
  tex.colorSpace = THREE.SRGBColorSpace;
  return tex;
}

export function createBallSystem(scene, sport, sportAdapter) {
  if (sportAdapter.hasBall === false) {
    return { mesh: null, update() {} };
  }

  const radius = sportAdapter.ballRadius ?? 0.45;
  let mesh;

  if (sport === 'american_football') {
    const geo = new THREE.SphereGeometry(radius, 18, 14);
    geo.scale(1.45, 0.85, 0.85);
    mesh = new THREE.Mesh(
      geo,
      new THREE.MeshStandardMaterial({ map: createGridironBallTexture(), roughness: 0.55 })
    );
  } else if (sport === 'basketball') {
    mesh = new THREE.Mesh(
      new THREE.SphereGeometry(radius, 20, 16),
      new THREE.MeshStandardMaterial({ map: createBasketballTexture(), roughness: 0.62 })
    );
  } else {
    mesh = new THREE.Mesh(
      new THREE.SphereGeometry(radius, 20, 16),
      new THREE.MeshStandardMaterial({ map: createFootballTexture(), roughness: 0.42 })
    );
  }
  mesh.castShadow = true;
  scene.add(mesh);

  const shadow = new THREE.Mesh(
    new THREE.CircleGeometry(radius * 1.2, 16),
    new THREE.MeshBasicMaterial({ color: 0x09160a, transparent: true, opacity: 0.42, depthWrite: false })
  );
  shadow.rotation.x = -Math.PI / 2;
  shadow.position.y = 0.016;
  scene.add(shadow);

  function update(ballState, t) {
    if (!ballState || !ballState.visible) {
      mesh.visible = false;
      shadow.visible = false;
      return;
    }
    mesh.visible = true;
    shadow.visible = true;

    const [bx, byRaw, bz] = ballState.pos;
    let by = Math.max(radius, byRaw ?? radius);
    // Dribble bounce for basketball when held by a player
    if (sport === 'basketball' && ballState.dribbling) {
      by = radius + Math.abs(Math.sin(t * 9.5)) * 0.85;
    }

    mesh.position.set(bx, by, bz);
    mesh.rotation.z = -bx * 1.4;
    mesh.rotation.x = bz * 1.4;
    shadow.position.set(bx, 0.016, bz);
    shadow.scale.setScalar(Math.max(0.4, 1 - (by - radius) * 0.12));
  }

  return { mesh, update };
}
