import * as THREE from 'three';

export function createTacticalOverlaySystem3D(scene, sportAdapter) {
  const group = new THREE.Group();
  scene.add(group);

  const scaleFactor = sportAdapter.id === 'basketball' ? 0.32 : sportAdapter.id === 'american_football' ? 0.65 : 1.0;

  // Up to 10 simultaneous dashed/solid arrows
  const arrowSlots = [];
  const dashGeo = new THREE.BoxGeometry(0.32 * scaleFactor, 0.03, 1.05 * scaleFactor);
  const coneGeo = new THREE.ConeGeometry(0.75 * scaleFactor, 1.45 * scaleFactor, 3);
  coneGeo.rotateX(Math.PI / 2);

  for (let i = 0; i < 10; i++) {
    const lg = new THREE.Group();
    const mat = new THREE.MeshBasicMaterial({ color: 0xffffff, transparent: true, opacity: 0.9, depthWrite: false });
    const segs = [];
    for (let s = 0; s < 48; s++) {
      const m = new THREE.Mesh(dashGeo, mat);
      m.visible = false;
      lg.add(m);
      segs.push(m);
    }
    const tip = new THREE.Mesh(coneGeo, mat);
    tip.visible = false;
    lg.add(tip);
    group.add(lg);
    arrowSlots.push({ mat, segs, tip });
  }

  // Up to 5 translucent ground highlight zones
  const zoneSlots = [];
  for (let i = 0; i < 5; i++) {
    const zg = new THREE.Group();
    const fillMat = new THREE.MeshBasicMaterial({ color: 0x22e58a, transparent: true, opacity: 0, depthWrite: false });
    const fill = new THREE.Mesh(new THREE.CircleGeometry(1, 40), fillMat);
    fill.rotation.x = -Math.PI / 2; fill.position.y = 0.025;
    zg.add(fill);

    const ringMat = new THREE.MeshBasicMaterial({ color: 0x22e58a, transparent: true, opacity: 0, side: THREE.DoubleSide, depthWrite: false });
    const ring = new THREE.Mesh(new THREE.RingGeometry(0.92, 1.0, 44), ringMat);
    ring.rotation.x = -Math.PI / 2; ring.position.y = 0.029;
    zg.add(ring);

    zg.visible = false;
    group.add(zg);
    zoneSlots.push({ group: zg, fillMat, ringMat });
  }

  // 60-degree Vision Cone mesh (EP003 scanning!)
  const coneMat = new THREE.MeshBasicMaterial({
    color: 0xffffff,
    transparent: true,
    opacity: 0,
    side: THREE.DoubleSide,
    depthWrite: false
  });
  const visionCone = new THREE.Mesh(
    new THREE.CircleGeometry(10 * scaleFactor, 28, -Math.PI / 6, Math.PI / 3),
    coneMat
  );
  visionCone.rotation.x = -Math.PI / 2;
  visionCone.position.y = 0.036;
  visionCone.visible = false;
  group.add(visionCone);

  // Glowing Line of Scrimmage bar (EP005 American Football!)
  const losMat = new THREE.MeshBasicMaterial({ color: 0x3b82f6, transparent: true, opacity: 0, depthWrite: false });
  const losMesh = new THREE.Mesh(new THREE.PlaneGeometry(0.42, 50), losMat);
  losMesh.rotation.x = -Math.PI / 2;
  losMesh.position.y = 0.038;
  losMesh.visible = false;
  group.add(losMesh);

  function updateArrow(slot, cfg) {
    if (!cfg || cfg.progress <= 0.01 || cfg.opacity <= 0.01) {
      for (const s of slot.segs) s.visible = false;
      slot.tip.visible = false;
      return;
    }
    slot.mat.color.set(cfg.color || '#FFFFFF');
    slot.mat.opacity = cfg.opacity;

    const dx = cfg.to[0] - cfg.from[0];
    const dz = cfg.to[1] - cfg.from[1];
    const totalDist = Math.hypot(dx, dz);
    if (totalDist < 0.15) return;

    const ux = dx / totalDist;
    const uz = dz / totalDist;
    const angleY = Math.atan2(ux, uz);
    const drawDist = totalDist * Math.min(1, cfg.progress);
    const step = (cfg.solid ? 0.95 : 1.95) * scaleFactor;
    const count = Math.min(slot.segs.length, Math.floor((drawDist - 0.8 * scaleFactor) / Math.max(0.25, step)));

    for (let i = 0; i < slot.segs.length; i++) {
      const seg = slot.segs[i];
      if (i < count) {
        const d = (0.5 * scaleFactor) + i * step;
        seg.position.set(cfg.from[0] + ux * d, 0.055, cfg.from[1] + uz * d);
        seg.rotation.y = angleY;
        seg.visible = true;
      } else {
        seg.visible = false;
      }
    }
    if (cfg.arrow !== false && drawDist > 0.7 * scaleFactor) {
      slot.tip.position.set(cfg.from[0] + ux * drawDist, 0.065, cfg.from[1] + uz * drawDist);
      slot.tip.rotation.y = angleY;
      slot.tip.visible = true;
    } else {
      slot.tip.visible = false;
    }
  }

  function update(t, state) {
    const lines = state.lines || [];
    for (let i = 0; i < arrowSlots.length; i++) updateArrow(arrowSlots[i], lines[i]);

    const zones = state.zones || [];
    for (let i = 0; i < zoneSlots.length; i++) {
      const slot = zoneSlots[i];
      const zc = zones[i];
      if (!zc || zc.opacity <= 0.01) {
        slot.group.visible = false;
      } else {
        slot.group.visible = true;
        const pulse = 1 + 0.04 * Math.sin(t * 5.0);
        slot.group.position.set(zc.pos[0], 0, zc.pos[1]);
        slot.group.scale.setScalar((zc.radius || 4.2 * scaleFactor) * pulse);
        slot.fillMat.color.set(zc.color || '#22E58A');
        slot.fillMat.opacity = zc.opacity * 0.28;
        slot.ringMat.color.set(zc.color || '#22E58A');
        slot.ringMat.opacity = zc.opacity * 0.85;
      }
    }

    if (state.visionCone && state.visionCone.opacity > 0.01) {
      visionCone.visible = true;
      visionCone.position.set(state.visionCone.pos[0], 0.036, state.visionCone.pos[1]);
      visionCone.rotation.z = state.visionCone.angle || 0;
      coneMat.color.set(state.visionCone.color || '#FFFFFF');
      coneMat.opacity = state.visionCone.opacity * 0.28;
    } else {
      visionCone.visible = false;
    }

    if (state.losLine && state.losLine.opacity > 0.01) {
      losMesh.visible = true;
      losMesh.position.set(state.losLine.worldX, 0.038, 0);
      losMat.opacity = state.losLine.opacity * 0.85;
    } else {
      losMesh.visible = false;
    }
  }

  return { update };
}
