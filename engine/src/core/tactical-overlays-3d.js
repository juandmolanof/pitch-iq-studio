import * as THREE from 'three';

export function createTacticalOverlaySystem3D(scene, sportAdapter) {
  const group = new THREE.Group();
  scene.add(group);

  const scaleFactor = sportAdapter.id === 'basketball'
    ? 0.34
    : sportAdapter.id === 'tennis'
      ? 0.45
      : sportAdapter.id === 'american_football'
        ? 0.68
        : 1.0;

  // Up to 12 simultaneous animated arrows (v3.1 marching forward flow!)
  const arrowSlots = [];
  const dashGeo = new THREE.BoxGeometry(0.36 * scaleFactor, 0.035, 1.12 * scaleFactor);
  const coneGeo = new THREE.ConeGeometry(0.82 * scaleFactor, 1.55 * scaleFactor, 3);
  coneGeo.rotateX(Math.PI / 2);

  for (let i = 0; i < 12; i++) {
    const lg = new THREE.Group();
    const mat = new THREE.MeshBasicMaterial({ color: 0xffffff, transparent: true, opacity: 0.94, depthWrite: false });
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

  // Up to 5 translucent pulsing ground zones
  const zoneSlots = [];
  for (let i = 0; i < 5; i++) {
    const zg = new THREE.Group();
    const fillMat = new THREE.MeshBasicMaterial({ color: 0x22e58a, transparent: true, opacity: 0, depthWrite: false });
    const fill = new THREE.Mesh(new THREE.CircleGeometry(1, 40), fillMat);
    fill.rotation.x = -Math.PI / 2; fill.position.y = 0.025;
    zg.add(fill);

    const ringMat = new THREE.MeshBasicMaterial({ color: 0x22e58a, transparent: true, opacity: 0, side: THREE.DoubleSide, depthWrite: false });
    const ring = new THREE.Mesh(new THREE.RingGeometry(0.90, 1.0, 44), ringMat);
    ring.rotation.x = -Math.PI / 2; ring.position.y = 0.029;
    zg.add(ring);

    zg.visible = false;
    group.add(zg);
    zoneSlots.push({ group: zg, fillMat, ringMat });
  }

  // 60-degree Vision Cone / Cover Shadow Wedge (EP003, EP009)
  const coneMat = new THREE.MeshBasicMaterial({ color: 0xffffff, transparent: true, opacity: 0, side: THREE.DoubleSide, depthWrite: false });
  const visionCone = new THREE.Mesh(new THREE.CircleGeometry(11 * scaleFactor, 28, -Math.PI / 6, Math.PI / 3), coneMat);
  visionCone.rotation.x = -Math.PI / 2;
  visionCone.position.y = 0.036;
  visionCone.visible = false;
  group.add(visionCone);

  // Full-width tactical line (LOS for NFL / Offside line for EP007)
  const fieldLineMat = new THREE.MeshBasicMaterial({ color: 0x3b82f6, transparent: true, opacity: 0, depthWrite: false });
  const fieldLineMesh = new THREE.Mesh(new THREE.PlaneGeometry(0.45, 72), fieldLineMat);
  fieldLineMesh.rotation.x = -Math.PI / 2;
  fieldLineMesh.position.y = 0.038;
  fieldLineMesh.visible = false;
  group.add(fieldLineMesh);

  function updateArrow(slot, cfg, t) {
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
    const step = (cfg.solid ? 0.92 : 2.05) * scaleFactor;
    // v3.1 Animated marching flow along dashed lines!
    const marchOffset = cfg.solid ? 0 : ((t * 4.8 * scaleFactor) % step);
    const maxLen = Math.max(0, drawDist - 0.8 * scaleFactor);
    const count = Math.min(slot.segs.length, Math.floor(maxLen / Math.max(0.25, step)));

    for (let i = 0; i < slot.segs.length; i++) {
      const seg = slot.segs[i];
      if (i < count) {
        const d = 0.35 * scaleFactor + marchOffset + i * step;
        if (d < maxLen) {
          seg.position.set(cfg.from[0] + ux * d, 0.058, cfg.from[1] + uz * d);
          seg.rotation.y = angleY;
          seg.visible = true;
        } else {
          seg.visible = false;
        }
      } else {
        seg.visible = false;
      }
    }
    if (cfg.arrow !== false && drawDist > 0.7 * scaleFactor) {
      const tipPulse = 1 + 0.08 * Math.sin(t * 9.0);
      slot.tip.position.set(cfg.from[0] + ux * drawDist, 0.068, cfg.from[1] + uz * drawDist);
      slot.tip.rotation.y = angleY;
      slot.tip.scale.setScalar(tipPulse);
      slot.tip.visible = true;
    } else {
      slot.tip.visible = false;
    }
  }

  function update(t, state) {
    const lines = state.lines || [];
    for (let i = 0; i < arrowSlots.length; i++) updateArrow(arrowSlots[i], lines[i], t);

    const zones = state.zones || [];
    for (let i = 0; i < zoneSlots.length; i++) {
      const slot = zoneSlots[i];
      const zc = zones[i];
      if (!zc || zc.opacity <= 0.01) {
        slot.group.visible = false;
      } else {
        slot.group.visible = true;
        const pulse = 1 + 0.06 * Math.sin(t * 6.5);
        slot.group.position.set(zc.pos[0], 0, zc.pos[1]);
        slot.group.scale.setScalar((zc.radius || 4.4 * scaleFactor) * pulse);
        slot.fillMat.color.set(zc.color || '#22E58A');
        slot.fillMat.opacity = zc.opacity * 0.30;
        slot.ringMat.color.set(zc.color || '#22E58A');
        slot.ringMat.opacity = zc.opacity * 0.90;
      }
    }

    if (state.visionCone && state.visionCone.opacity > 0.01) {
      visionCone.visible = true;
      visionCone.position.set(state.visionCone.pos[0], 0.036, state.visionCone.pos[1]);
      visionCone.rotation.z = state.visionCone.angle || 0;
      coneMat.color.set(state.visionCone.color || '#FFFFFF');
      coneMat.opacity = state.visionCone.opacity * 0.32;
    } else {
      visionCone.visible = false;
    }

    if (state.losLine && state.losLine.opacity > 0.01) {
      fieldLineMesh.visible = true;
      fieldLineMesh.position.set(state.losLine.worldX, 0.038, 0);
      fieldLineMat.color.set(state.losLine.color || '#3B82F6');
      fieldLineMat.opacity = state.losLine.opacity * 0.86;
    } else {
      fieldLineMesh.visible = false;
    }
  }

  return { update };
}
