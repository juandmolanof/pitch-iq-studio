import * as THREE from 'three';
import { getSportAdapter } from './sports/registry.js';
import { createActorSystem } from './core/actors.js';
import { createBallSystem } from './core/ball.js';
import { createTacticalOverlaySystem3D } from './core/tactical-overlays-3d.js';
import { compileProductionTimeline } from './core/timeline-compiler.js';
import { createHudSystem } from './core/hud.js';

const WIDTH = 1080;
const HEIGHT = 1920;

const CHANNEL_BRANDS = {
  'football-en':   { label: 'PITCH IQ • FOOTBALL', accentColor: '#2F6BFF' },
  'football-es':   { label: 'PITCH IQ • FÚTBOL',   accentColor: '#22E58A' },
  'multisport-en': { label: 'SPORT IQ • MULTISPORT', accentColor: '#FF7A1A' }
};

async function boot() {
  const params = new URLSearchParams(window.location.search);
  const epId = params.get('ep') || 'EP002';
  const lang = (params.get('lang') || 'en').toLowerCase();
  const isDraft = params.get('draft') === '1';
  const isThumb = params.get('thumb') === '1';

  const prodResp = await fetch(`/episodes/${epId}/production.json`);
  if (!prodResp.ok) throw new Error(`Missing episodes/${epId}/production.json`);
  const production = await prodResp.json();

  let audioSync = null;
  if (lang !== 'clean') {
    const syncResp = await fetch(`/renders/${epId}/audio/sync_${lang.toUpperCase()}.json`);
    if (syncResp.ok) audioSync = await syncResp.json();
  }

  const sportAdapter = getSportAdapter(production.sport);
  const fps = production.fps || 30;
  const timeline = compileProductionTimeline(production, sportAdapter, isThumb ? 'clean' : lang, audioSync);
  const totalFrames = Math.ceil(timeline.durationSec * fps);

  const channelKey = production.sport === 'football'
    ? (lang === 'es' ? 'football-es' : 'football-en')
    : 'multisport-en';
  const channelBrand = CHANNEL_BRANDS[channelKey];

  // Deterministic WebGL Renderer
  const renderer = new THREE.WebGLRenderer({
    antialias: true,
    preserveDrawingBuffer: true,
    powerPreference: 'high-performance'
  });
  renderer.setPixelRatio(1);
  renderer.setSize(WIDTH, HEIGHT, false);
  renderer.toneMapping = THREE.ACESFilmicToneMapping;
  renderer.toneMappingExposure = 1.04;
  renderer.outputColorSpace = THREE.SRGBColorSpace;
  renderer.shadowMap.enabled = true;
  renderer.shadowMap.type = THREE.PCFSoftShadowMap;
  document.getElementById('canvas-host').appendChild(renderer.domElement);

  const scene = new THREE.Scene();
  scene.background = new THREE.Color(sportAdapter.skyColor || '#131B26');
  scene.fog = new THREE.FogExp2(sportAdapter.skyColor || '#131B26', sportAdapter.fogDensity ?? 0.0022);

  const camera = new THREE.PerspectiveCamera(40, WIDTH / HEIGHT, 0.5, 420);

  // Shared 3-point + hemisphere studio lighting
  scene.add(new THREE.HemisphereLight('#E2F0FF', '#3A5A38', 0.96));
  const keyLight = new THREE.DirectionalLight('#FFF4DF', 2.0);
  keyLight.position.set(36, 56, 34);
  keyLight.castShadow = true;
  keyLight.shadow.mapSize.set(2048, 2048);
  keyLight.shadow.camera.left = -70;
  keyLight.shadow.camera.right = 70;
  keyLight.shadow.camera.top = 56;
  keyLight.shadow.camera.bottom = -56;
  keyLight.shadow.near = 5;
  keyLight.shadow.far = 180;
  keyLight.shadow.bias = -0.0004;
  keyLight.shadow.normalBias = 0.02;
  scene.add(keyLight);

  const rimLight = new THREE.DirectionalLight('#B8D8FF', 0.65);
  rimLight.position.set(-40, 30, -44);
  scene.add(rimLight);

  // Mount Sport Module + Shared Actor/Ball/Overlay/HUD systems
  const env = sportAdapter.buildEnvironment(scene);
  const actors = createActorSystem(scene, production, sportAdapter);
  const ball = createBallSystem(scene, production.sport, sportAdapter);
  const overlays3D = createTacticalOverlaySystem3D(scene, sportAdapter);
  const hud = createHudSystem(isThumb ? 'clean' : lang, isDraft, channelBrand);

  // Configure Thumbnail Cover Mode
  if (isThumb) {
    const thumbBox = document.getElementById('thumb-overlay');
    const title = lang === 'es' ? (production.title_es || production.title_en) : production.title_en;
    const sportLabel = production.sport.replace(/_/g, ' ').toUpperCase();
    document.getElementById('thumb-pill').textContent = `${channelBrand.label} · ${sportLabel}`;
    const parts = title.split(':');
    document.getElementById('thumb-headline').textContent = parts[0].trim();
    document.getElementById('thumb-sub').textContent = (parts[1] || (lang === 'es' ? 'ANÁLISIS TÁCTICO' : 'TACTICAL BREAKDOWN')).trim();
    if (isDraft) {
      const stamp = document.getElementById('thumb-draft-stamp');
      stamp.style.display = 'block';
      stamp.textContent = lang === 'es' ? 'BORRADOR • DRAFT' : 'DRAFT PREVIEW';
    }
    thumbBox.style.display = 'flex';
  }

  window.__EPISODE_META__ = {
    episode_id: production.episode_id,
    sport: production.sport,
    lang,
    fps,
    durationSec: timeline.durationSec,
    totalFrames,
    thumbnailTimeSec: Math.min(timeline.durationSec - 1, timeline.durationSec * 0.62)
  };

  window.renderFrame = function renderFrame(frameIndex, fpsArg = fps) {
    const t = frameIndex / fpsArg;
    const dt = 0.035;
    const state = timeline.evaluate(t);
    const stateNext = timeline.evaluate(Math.min(timeline.durationSec, t + dt));

    camera.position.set(state.camera.pos[0], state.camera.pos[1], state.camera.pos[2]);
    camera.lookAt(state.camera.target[0], state.camera.target[1], state.camera.target[2]);
    if (camera.fov !== (state.camera.fov || 40)) {
      camera.fov = state.camera.fov || 40;
      camera.updateProjectionMatrix();
    }
    camera.updateMatrixWorld(true);

    ball.update(state.ball, t);
    actors.update(t, dt, state, stateNext);
    env.update(t, state.goalRipple);
    overlays3D.update(t, state);

    renderer.render(scene, camera);
    hud.update(t, timeline.durationSec, camera, actors.map, state);
  };

  window.renderFrame(0, fps);
  window.__ENGINE_READY__ = true;
}

boot().catch((err) => {
  console.error('ENGINE_V3_BOOT_ERROR:', err);
  window.__ENGINE_ERROR__ = String(err);
});
