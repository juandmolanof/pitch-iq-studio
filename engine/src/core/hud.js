import * as THREE from 'three';

const WIDTH = 1080;
const HEIGHT = 1920;

function formatCaptionHtml(text, lang) {
  if (!text) return '';
  if (lang === 'es') {
    return text
      .replace(/\b(desdoblamiento exterior|desdoblamiento interior|por fuera|por dentro|escanea|escanear|libre|abierta|tercer hombre|espacio libre)\b/gi, '<span class="hl-emerald">$1</span>')
      .replace(/\b(trampa|error|robo|contraataque|cierras|ciego|presion)\b/gi, '<span class="hl-danger">$1</span>')
      .replace(/\b(Rebobinemos|rebobinar|primero|puerta|segundo|perfilado)\b/gi, '<span class="hl-gold">$1</span>');
  }
  return text
    .replace(/\b(overlap|underlap|open|free|scan|undercut|fresh tyres|window|crossing route|roll|pull-up|clean)\b/gi, '<span class="hl-emerald">$1</span>')
    .replace(/\b(trap|blind side|bite|drop|hedge|dirty air|stuck|stolen|steals|tackle)\b/gi, '<span class="hl-danger">$1</span>')
    .replace(/\b(rewind|play-action|second defender|one step|pit stop|before the ball)\b/gi, '<span class="hl-gold">$1</span>');
}

export function createHudSystem(lang = 'en', isDraft = false, channelBrand = {}) {
  const topBar = document.querySelector('.top-bar');
  const brandPillText = document.getElementById('brand-text');
  const brandAccent = document.getElementById('brand-accent');
  const sectionPill = document.getElementById('section-pill');
  const sectionText = document.getElementById('section-text');
  const draftPill = document.getElementById('draft-pill');
  const tagsLayer = document.getElementById('tags-layer');
  const cardsLayer = document.getElementById('cards-layer');
  const f1Panel = document.getElementById('f1-panel');
  const f1Content = document.getElementById('f1-content');
  const f1Illust = document.getElementById('f1-illustrative');
  const rewindOverlay = document.getElementById('rewind-overlay');
  const rewindBadge = document.querySelector('.rewind-center-badge');
  const captionText = document.getElementById('caption-text');
  const ctaWrap = document.getElementById('cta-chip');
  const sourceWrap = document.getElementById('source-chip');
  const progressFill = document.getElementById('progress-fill');

  if (channelBrand.accentColor) {
    brandAccent.style.background = channelBrand.accentColor;
    brandAccent.style.boxShadow = `0 0 10px ${channelBrand.accentColor}`;
  }

  if (lang === 'clean') {
    topBar.style.display = 'none';
    captionText.style.display = 'none';
    f1Panel.style.display = 'none';
  }
  if (draftPill) {
    draftPill.style.display = isDraft && lang !== 'clean' ? 'flex' : 'none';
    draftPill.textContent = lang === 'es' ? 'BORRADOR • DRAFT' : 'DRAFT';
  }

  const tmpVec = new THREE.Vector3();
  function project(camera, wx, wy, wz) {
    tmpVec.set(wx, wy, wz).project(camera);
    return {
      x: (tmpVec.x * 0.5 + 0.5) * WIDTH,
      y: (-tmpVec.y * 0.5 + 0.5) * HEIGHT,
      visible: tmpVec.z < 1.0
    };
  }

  function update(t, durationSec, camera, actorMap, state) {
    progressFill.style.width = `${Math.min(100, (t / Math.max(0.01, durationSec)) * 100).toFixed(2)}%`;

    rewindOverlay.style.opacity = String(state.rewindOverlay || 0);
    if (rewindBadge) {
      rewindBadge.style.display = lang === 'clean' ? 'none' : 'block';
      rewindBadge.textContent = state.rewindLabel || '⏪ REWIND';
    }

    if (lang === 'clean') {
      tagsLayer.innerHTML = '';
      cardsLayer.innerHTML = '';
      return;
    }

    // Top-left brand + section chip
    brandPillText.textContent = state.brandText || channelBrand.label || 'PITCH IQ';
    if (state.sectionText) {
      sectionPill.style.display = 'flex';
      sectionText.textContent = state.sectionText;
    } else {
      sectionPill.style.display = 'none';
    }

    // 3D-tracked floating player chips (with gentle anti-overlap nudging)
    const placed = [];
    const tagHtml = [];
    for (const tag of state.tags || []) {
      const rig = tag.playerId ? actorMap.get(tag.playerId) : null;
      const wx = tag.worldPos ? tag.worldPos[0] : rig?.root.position.x;
      const wz = tag.worldPos ? tag.worldPos[1] : rig?.root.position.z;
      if (wx == null || wz == null) continue;
      const pt = project(camera, wx, tag.height ?? 3.6, wz);
      if (!pt.visible) continue;
      let cx = Math.max(125, Math.min(WIDTH - 125, pt.x + (tag.offsetX || 0)));
      let cy = Math.max(195, Math.min(1220, pt.y + (tag.offsetY || 0)));
      // Avoid vertical tag stacking overlap
      for (const prev of placed) {
        if (Math.abs(cx - prev.x) < 170 && Math.abs(cy - prev.y) < 52) {
          cy = Math.max(195, prev.y - 58);
        }
      }
      placed.push({ x: cx, y: cy });
      tagHtml.push(
        `<div class="player-tag tag-${tag.variant || 'white'}" style="left:${cx.toFixed(1)}px;top:${cy.toFixed(1)}px;opacity:${(tag.opacity ?? 1).toFixed(2)}"><span class="tag-bar"></span>${tag.text}</div>`
      );
    }
    tagsLayer.innerHTML = tagHtml.join('');

    // Centered Rule / Question / Title cards
    const cardHtml = [];
    const rules = (state.screenCards || []).filter((c) => c.type.startsWith('rule_line_'));
    const otherCards = (state.screenCards || []).filter((c) => !c.type.startsWith('rule_line_'));

    for (const c of otherCards) {
      if (!c.text) continue;
      const cls = c.type === 'title_card' ? 'title-card' : 'question-card';
      cardHtml.push(`<div class="${cls}" style="opacity:${c.opacity.toFixed(2)}">${c.text}</div>`);
    }
    if (rules.length > 0) {
      const op = Math.max(...rules.map((r) => r.opacity));
      const items = rules.map((r) => `<div class="rule-row">${r.text}</div>`).join('');
      cardHtml.push(`<div class="rule-card" style="opacity:${op.toFixed(2)}">${items}</div>`);
    }
    cardsLayer.innerHTML = cardHtml.join('');

    // Formula 1 Telemetry & Timing Bars Panel (occupies bottom-middle cleanly above captions)
    if (state.f1Hud?.visible) {
      f1Panel.style.display = 'flex';
      const caFresh = state.players.CA?.tyreState === 'fresh' || state.players.CA?.tyreState === 'new';
      const cbFresh = state.players.CB?.tyreState === 'fresh' || state.players.CB?.tyreState === 'new';
      const caTyre = caFresh ? 'NEW TYRES' : 'WORN TYRES';
      const cbTyre = cbFresh ? 'NEW TYRES' : 'WORN TYRES';
      const chipsHtml = state.f1Hud.chips
        .filter((ch) => ch.text)
        .slice(0, 4)
        .map((ch) => {
          const isSwap = ch.type === 'position_swap_chip' || ch.type === 'time_gain_counter';
          const isA = ch.type === 'time_bar_A';
          const isB = ch.type === 'time_bar_B';
          const cls = isSwap ? 'f1-chip f1-chip-green' : isA ? 'f1-chip f1-chip-blue' : isB ? 'f1-chip f1-chip-orange' : 'f1-chip';
          return `<div class="${cls}" style="opacity:${ch.opacity.toFixed(2)}">${ch.text}</div>`;
        })
        .join('');
      f1Content.innerHTML = `
        <div class="f1-row">
          <span class="f1-car f1-blue">CAR A</span>
          <span class="f1-tyre ${caFresh ? 'tyre-fresh' : 'tyre-worn'}">${caTyre}</span>
          <span class="f1-car f1-orange">CAR B</span>
          <span class="f1-tyre ${cbFresh ? 'tyre-fresh' : 'tyre-worn'}">${cbTyre}</span>
        </div>
        <div class="f1-chips">${chipsHtml}</div>
      `;
      f1Illust.textContent = state.f1Hud.illustrative || 'ILLUSTRATIVE TIMING · SCHEMATIC CIRCUIT';
    } else {
      f1Panel.style.display = 'none';
    }

    // CTA & Source micro-chips (inside safe margins)
    if (state.ctaText) {
      ctaWrap.style.display = 'inline-flex';
      ctaWrap.textContent = state.ctaText;
    } else {
      ctaWrap.style.display = 'none';
    }
    if (state.sourceChip) {
      sourceWrap.style.display = 'block';
      sourceWrap.textContent = state.sourceChip;
    } else {
      sourceWrap.style.display = 'none';
    }

    // Safe-zone Captions
    if (state.caption) {
      captionText.innerHTML = formatCaptionHtml(state.caption, lang);
      captionText.style.opacity = '1';
    } else {
      captionText.innerHTML = '';
      captionText.style.opacity = '0';
    }
  }

  return { update };
}
