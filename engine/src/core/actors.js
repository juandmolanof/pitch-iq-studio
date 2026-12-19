import * as THREE from 'three';

const SKIN_TONES = [0xf0c29e, 0xd9a17a, 0x8f5b3c, 0xc48b66, 0xe8b791];
const HAIR_TONES = [0x1c1917, 0x3b2a1e, 0x5c3c21, 0x111111];

function resolveTeamColors(playerCfg, teamsMap) {
  const tm = teamsMap[playerCfg.team] || {};
  const isGK = Boolean(playerCfg.is_goalkeeper) || /goalkeeper|portero|arquero/i.test(playerCfg.role_en || '');
  const primary = tm.kit_primary || tm.primary_color || '#2F6BFF';
  const secondary = tm.kit_secondary || tm.trim_color || '#FFFFFF';
  if (isGK) {
    return {
      jersey: playerCfg.team === 'A' ? '#14B8A6' : '#E11D48',
      trim: '#F8FAFC',
      shorts: '#121824',
      socks: '#F8FAFC'
    };
  }
  return {
    jersey: primary,
    trim: secondary,
    shorts: secondary === '#1A1A1A' ? '#141820' : '#18202C',
    socks: secondary
  };
}

function createF1CarRig(playerCfg, teamsMap, scale) {
  const root = new THREE.Group();
  const colors = resolveTeamColors(playerCfg, teamsMap);

  const bodyMat = new THREE.MeshStandardMaterial({ color: colors.jersey, roughness: 0.32, metalness: 0.35 });
  const accentMat = new THREE.MeshStandardMaterial({ color: colors.trim, roughness: 0.4, metalness: 0.2 });
  const carbonMat = new THREE.MeshStandardMaterial({ color: 0x151921, roughness: 0.65, metalness: 0.25 });
  const tyreMat = new THREE.MeshStandardMaterial({ color: 0x1a1c20, roughness: 0.85 });
  const tyreStripeMat = new THREE.MeshBasicMaterial({ color: 0xf59e0b }); // switches amber (worn) <-> emerald/red (fresh)

  const shadow = new THREE.Mesh(
    new THREE.PlaneGeometry(4.4, 2.2),
    new THREE.MeshBasicMaterial({ color: 0x05080d, transparent: true, opacity: 0.48, depthWrite: false })
  );
  shadow.rotation.x = -Math.PI / 2;
  shadow.position.y = 0.02;
  root.add(shadow);

  const haloMat = new THREE.MeshBasicMaterial({ color: colors.jersey, transparent: true, opacity: 0, side: THREE.DoubleSide, depthWrite: false });
  const haloRing = new THREE.Mesh(new THREE.RingGeometry(2.3, 2.7, 36), haloMat);
  haloRing.rotation.x = -Math.PI / 2;
  haloRing.position.y = 0.04;
  root.add(haloRing);

  const body = new THREE.Group();
  root.add(body);

  // Chassis nose + monocoque (+Z is forward for consistency with atan2(vx, vz))
  const chassis = new THREE.Mesh(new THREE.BoxGeometry(0.92, 0.38, 3.3), bodyMat);
  chassis.position.set(0, 0.36, 0.1);
  chassis.castShadow = true;
  body.add(chassis);

  const nose = new THREE.Mesh(new THREE.BoxGeometry(0.46, 0.22, 1.35), bodyMat);
  nose.position.set(0, 0.28, 2.1);
  body.add(nose);

  // Sidepods
  const sidepods = new THREE.Mesh(new THREE.BoxGeometry(1.55, 0.34, 1.65), bodyMat);
  sidepods.position.set(0, 0.34, -0.25);
  body.add(sidepods);

  // Front & Rear Wings
  const frontWing = new THREE.Mesh(new THREE.BoxGeometry(1.88, 0.08, 0.42), accentMat);
  frontWing.position.set(0, 0.16, 2.65);
  body.add(frontWing);

  const rearWing = new THREE.Mesh(new THREE.BoxGeometry(1.68, 0.36, 0.32), carbonMat);
  rearWing.position.set(0, 0.72, -1.78);
  body.add(rearWing);

  const rearWingTop = new THREE.Mesh(new THREE.BoxGeometry(1.70, 0.07, 0.34), accentMat);
  rearWingTop.position.set(0, 0.90, -1.78);
  body.add(rearWingTop);

  // Cockpit + Driver Helmet
  const cockpit = new THREE.Mesh(new THREE.BoxGeometry(0.54, 0.22, 0.9), carbonMat);
  cockpit.position.set(0, 0.58, 0.05);
  body.add(cockpit);
  const helmet = new THREE.Mesh(new THREE.SphereGeometry(0.22, 12, 10), accentMat);
  helmet.position.set(0, 0.74, -0.05);
  body.add(helmet);

  // 4 Open Wheels with Tyre Compound Glow Ring
  const wheelGeo = new THREE.CylinderGeometry(0.32, 0.32, 0.34, 14);
  wheelGeo.rotateZ(Math.PI / 2);
  const stripeGeo = new THREE.RingGeometry(0.18, 0.26, 16);
  stripeGeo.rotateY(Math.PI / 2);

  for (const [wx, wz] of [[-0.95, 1.55], [0.95, 1.55], [-0.98, -1.3], [0.98, -1.3]]) {
    const w = new THREE.Mesh(wheelGeo, tyreMat);
    w.position.set(wx, 0.32, wz);
    body.add(w);
    const st = new THREE.Mesh(stripeGeo, tyreStripeMat);
    st.position.set(wx + (wx > 0 ? 0.175 : -0.175), 0.32, wz);
    body.add(st);
  }

  body.scale.setScalar(scale);

  return {
    id: playerCfg.id,
    kind: 'f1_car',
    root,
    body,
    haloRing,
    haloMat,
    tyreStripeMat,
    phaseOffset: 0
  };
}

function createAthleteRig(playerCfg, teamsMap, index, sport, scale) {
  const root = new THREE.Group();
  const colors = resolveTeamColors(playerCfg, teamsMap);
  const isFaded = /faded\s*40%/i.test(playerCfg.role_en || '');
  const baseOpacity = isFaded ? 0.48 : 1.0;

  const matOpts = (extra = {}) => ({
    transparent: isFaded,
    opacity: baseOpacity,
    ...extra
  });

  const jerseyMat = new THREE.MeshStandardMaterial(matOpts({ color: colors.jersey, roughness: 0.55 }));
  const trimMat = new THREE.MeshStandardMaterial(matOpts({ color: colors.trim, roughness: 0.5 }));
  const shortsMat = new THREE.MeshStandardMaterial(matOpts({ color: colors.shorts, roughness: 0.72 }));
  const sockMat = new THREE.MeshStandardMaterial(matOpts({ color: colors.socks, roughness: 0.7 }));
  const bootMat = new THREE.MeshStandardMaterial(matOpts({ color: 0x14171d, roughness: 0.5 }));
  const skinMat = new THREE.MeshStandardMaterial(matOpts({ color: SKIN_TONES[index % SKIN_TONES.length], roughness: 0.65 }));
  const hairMat = new THREE.MeshStandardMaterial(matOpts({ color: HAIR_TONES[(index * 3) % HAIR_TONES.length], roughness: 0.85 }));

  const shadowRadius = 0.52 * scale;
  const shadowDisc = new THREE.Mesh(
    new THREE.CircleGeometry(shadowRadius, 20),
    new THREE.MeshBasicMaterial({ color: 0x09160a, transparent: true, opacity: isFaded ? 0.16 : 0.38, depthWrite: false })
  );
  shadowDisc.rotation.x = -Math.PI / 2;
  shadowDisc.position.y = 0.014;
  root.add(shadowDisc);

  const haloMat = new THREE.MeshBasicMaterial({
    color: 0xffffff,
    transparent: true,
    opacity: 0,
    side: THREE.DoubleSide,
    depthWrite: false
  });
  const haloRing = new THREE.Mesh(new THREE.RingGeometry(0.76 * scale, 0.98 * scale, 36), haloMat);
  haloRing.rotation.x = -Math.PI / 2;
  haloRing.position.y = 0.032;
  root.add(haloRing);

  const body = new THREE.Group();
  root.add(body);

  const pelvis = new THREE.Mesh(new THREE.BoxGeometry(0.46, 0.28, 0.28), shortsMat);
  pelvis.position.y = 0.86;
  pelvis.castShadow = !isFaded;
  body.add(pelvis);

  const torso = new THREE.Group();
  torso.position.y = 0.98;
  body.add(torso);

  // American football gets wider shoulder pads; basketball gets sleek sleeveless silhouette
  const chestW = sport === 'american_football' ? 0.70 : 0.54;
  const chestD = sport === 'american_football' ? 0.36 : 0.30;
  const chest = new THREE.Mesh(new THREE.BoxGeometry(chestW, 0.56, chestD), jerseyMat);
  chest.position.y = 0.28;
  chest.castShadow = !isFaded;
  torso.add(chest);

  const stripe = new THREE.Mesh(new THREE.BoxGeometry(chestW + 0.02, 0.09, chestD + 0.02), trimMat);
  stripe.position.y = 0.50;
  torso.add(stripe);

  // Articulated Head Pivot (supports >= 60 deg head-turn scan animation in EP003!)
  const headPivot = new THREE.Group();
  headPivot.position.y = 0.74;
  torso.add(headPivot);

  if (sport === 'american_football') {
    const helmet = new THREE.Mesh(new THREE.SphereGeometry(0.24, 14, 12), trimMat);
    helmet.castShadow = !isFaded;
    headPivot.add(helmet);
    const helmetStripe = new THREE.Mesh(new THREE.BoxGeometry(0.06, 0.25, 0.44), jerseyMat);
    helmetStripe.position.y = 0.08;
    headPivot.add(helmetStripe);
    const mask = new THREE.Mesh(new THREE.BoxGeometry(0.26, 0.14, 0.12), new THREE.MeshStandardMaterial({ color: 0x334155, roughness: 0.4 }));
    mask.position.set(0, -0.05, 0.22);
    headPivot.add(mask);
  } else {
    const head = new THREE.Mesh(new THREE.SphereGeometry(0.20, 14, 12), skinMat);
    head.castShadow = !isFaded;
    headPivot.add(head);
    const hair = new THREE.Mesh(new THREE.SphereGeometry(0.21, 14, 10, 0, Math.PI * 2, 0, Math.PI * 0.56), hairMat);
    hair.position.set(0, 0.02, -0.02);
    headPivot.add(hair);
  }

  function makeArm(side) {
    const pivot = new THREE.Group();
    pivot.position.set(side * (chestW / 2 + 0.07), 0.48, 0);
    const sleeveMat = sport === 'basketball' ? skinMat : jerseyMat;
    const sleeve = new THREE.Mesh(new THREE.CylinderGeometry(0.082, 0.072, 0.22, 8), sleeveMat);
    sleeve.position.y = -0.10;
    sleeve.castShadow = !isFaded;
    pivot.add(sleeve);
    const forearm = new THREE.Mesh(new THREE.CylinderGeometry(0.066, 0.056, 0.34, 8), skinMat);
    forearm.position.y = -0.35;
    forearm.castShadow = !isFaded;
    pivot.add(forearm);
    // Add stylized 3D tennis racket to right hand in tennis mode!
    if (sport === 'tennis' && side === 1) {
      const racket = new THREE.Group();
      racket.position.set(0, -0.52, 0.14);
      racket.rotation.x = Math.PI * 0.35;
      const handle = new THREE.Mesh(new THREE.CylinderGeometry(0.025, 0.025, 0.32, 8), new THREE.MeshStandardMaterial({ color: 0x111827 }));
      handle.position.y = 0.16;
      racket.add(handle);
      const hoop = new THREE.Mesh(new THREE.TorusGeometry(0.18, 0.022, 8, 20), new THREE.MeshStandardMaterial({ color: 0x22e58a }));
      hoop.position.y = 0.48;
      hoop.scale.set(0.85, 1.15, 1);
      racket.add(hoop);
      const strings = new THREE.Mesh(
        new THREE.CircleGeometry(0.16, 16),
        new THREE.MeshBasicMaterial({ color: 0xffffff, wireframe: true, transparent: true, opacity: 0.75 })
      );
      strings.position.y = 0.48;
      strings.scale.set(0.85, 1.15, 1);
      racket.add(strings);
      pivot.add(racket);
    }
    torso.add(pivot);
    return pivot;
  }

  function makeLeg(side) {
    const pivot = new THREE.Group();
    pivot.position.set(side * 0.14, 0.80, 0);
    const thigh = new THREE.Mesh(new THREE.CylinderGeometry(0.105, 0.085, 0.34, 8), shortsMat);
    thigh.position.y = -0.16;
    thigh.castShadow = !isFaded;
    pivot.add(thigh);
    const calf = new THREE.Mesh(new THREE.CylinderGeometry(0.075, 0.065, 0.36, 8), sport === 'basketball' ? skinMat : sockMat);
    calf.position.y = -0.50;
    calf.castShadow = !isFaded;
    pivot.add(calf);
    const boot = new THREE.Mesh(new THREE.BoxGeometry(0.14, 0.12, 0.26), bootMat);
    boot.position.set(0, -0.74, 0.05);
    boot.castShadow = !isFaded;
    pivot.add(boot);
    body.add(pivot);
    return pivot;
  }

  const leftArm = makeArm(-1);
  const rightArm = makeArm(1);
  const leftLeg = makeLeg(-1);
  const rightLeg = makeLeg(1);

  body.scale.setScalar(scale);

  return {
    id: playerCfg.id,
    kind: 'athlete',
    root,
    body,
    torso,
    headPivot,
    leftArm,
    rightArm,
    leftLeg,
    rightLeg,
    haloRing,
    haloMat,
    phaseOffset: index * 1.17
  };
}

export function createActorSystem(scene, production, sportAdapter) {
  const teamsMap = {};
  for (const tm of production.teams || []) teamsMap[tm.id] = tm;

  const map = new Map();
  const scale = sportAdapter.actorScale ?? 1.6;

  production.players.forEach((pCfg, idx) => {
    const rig = production.sport === 'formula_1'
      ? createF1CarRig(pCfg, teamsMap, scale)
      : createAthleteRig(pCfg, teamsMap, idx, production.sport, scale);
    scene.add(rig.root);
    map.set(pCfg.id, rig);
  });

  function update(t, dt, state, stateNext) {
    const ballPos = state.ball?.pos || [0, 0, 0];

    for (const [id, rig] of map.entries()) {
      const ps = state.players[id];
      const psN = stateNext.players[id];
      if (!ps) continue;

      const [x, z] = ps.pos;
      rig.root.position.set(x, 0, z);

      const vx = (psN.pos[0] - x) / dt;
      const vz = (psN.pos[1] - z) / dt;
      const speed = Math.hypot(vx, vz);

      if (rig.kind === 'f1_car') {
        if (speed > 0.25) {
          rig.body.rotation.y = Math.atan2(vx, vz);
        } else {
          rig.body.rotation.y = ps.facing ?? (Math.PI / 2);
        }
        if (rig.tyreStripeMat) {
          const isFresh = ps.tyreState === 'fresh' || ps.tyreState === 'new';
          rig.tyreStripeMat.color.set(isFresh ? '#22E58A' : '#F59E0B');
        }
      } else {
        let yaw = ps.facing ?? Math.atan2(ballPos[0] - x, ballPos[2] - z);
        if (speed > 0.45 && ps.facing == null) {
          yaw = Math.atan2(vx, vz);
        }
        rig.body.rotation.y = yaw;
        rig.headPivot.rotation.y = ps.headYaw || 0;

        const stride = Math.min(1, speed / (sportAdapter.sprintSpeedRef || 6.5));
        const phase = t * 11.5 + rig.phaseOffset;
        const kickSwing = ps.kickAmount || 0;
        const shootRaise = ps.armRaise || 0;

        if (stride > 0.08) {
          const swing = Math.sin(phase) * 0.70 * stride;
          rig.leftLeg.rotation.x = swing;
          rig.rightLeg.rotation.x = -swing + kickSwing * -0.9;
          rig.leftArm.rotation.x = -swing * 0.85 - shootRaise * 2.1;
          rig.rightArm.rotation.x = swing * 0.85 - shootRaise * 2.3;
          rig.torso.rotation.x = 0.12 * stride;
          rig.body.position.y = Math.abs(Math.sin(phase)) * 0.10 * stride;
        } else {
          const breathe = Math.sin(t * 3.1 + rig.phaseOffset);
          rig.leftLeg.rotation.x = 0.04 * breathe;
          rig.rightLeg.rotation.x = -0.04 * breathe + kickSwing * -1.0;
          rig.leftArm.rotation.x = -0.06 + 0.05 * breathe - shootRaise * 2.2;
          rig.rightArm.rotation.x = -0.06 - 0.05 * breathe - shootRaise * 2.4;
          rig.torso.rotation.x = 0.04 + 0.02 * breathe;
          rig.body.position.y = 0;
        }
      }

      if (ps.ring && ps.ring.opacity > 0.01) {
        rig.haloMat.color.set(ps.ring.color || '#FFFFFF');
        const pulse = 1 + 0.07 * Math.sin(t * 7.5);
        rig.haloRing.scale.setScalar((ps.ring.scale || 1.15) * pulse);
        rig.haloMat.opacity = ps.ring.opacity;
      } else {
        rig.haloMat.opacity = 0;
      }
    }
  }

  return { map, update };
}
