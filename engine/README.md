# PITCH IQ Studio — Modular Multi-Sport 3D Engine (v3)

Data-driven, deterministic 3D tactical animation & video production engine built with **Three.js + Headless Chromium (Playwright) + FFmpeg**, natively compliant with `config/production.schema.v3.json`, `config/channels.v3.json`, and `config/render-manifest.schema.v3.json`.

Produces **9 weekly exports** across **3 independent channels** directly from Claude's `episodes/EPxxx/production.json` contracts without rewriting scene code per episode:
- **Football (`football-en`, `football-es`)**: shared visual master + localized `EN` and `ES` videos, SRTs, and thumbnails.
- **Multisport (`multisport-en`)**: `EN`-only videos, SRTs, and thumbnails with independent channel branding (`SPORT IQ`).

---

## Architecture

```text
engine/
  package.json
  README.md
  src/
    index.html                         # Fixed 1080x1920 film viewport, channel HUD, F1 timing panel, thumbnail mode
    engine-core.js                     # Shared deterministic Three.js core (ACESFilmic, sRGB, 3-point lighting, window.renderFrame)
    core/
      math.js                          # Clamping, easings, seeded PRNG, coordinate parsing
      timeline-compiler.js             # Universal v3 compiler: scene initial_state, events, ball physics, rewind, head-scan, F1 loop
      tactical-overlays-3d.js          # Dashed/solid arrows, pulsing ground zones, 60° vision cone sweep, LOS bar
      actors.js                        # Multi-sport 3D athletes (football, basketball, gridiron helmets/pads) + 3D open-wheel F1 cars
      ball.js                          # Sport-specific equipment (football, basketball w/ dribble, prolate gridiron ball, none for F1)
      hud.js                           # Channel-configurable branding, 3D-tracked chips, rule cards, F1 timing tower, safe-zone captions
    sports/
      registry.js                      # Sport adapter router (9 sports registered)
      football.js                      # 105×68m mowed grass pitch, goals + net physics, stadium stands, trees, skyline
      basketball.js                    # NBA hardwood half-court, paint, 3-pt arc, 3D backboard/rim/net, indoor arena stands
      american-football.js             # 50-yd NFL turf window, 5-yd stripes, hashes, yard numbers, LOS, All-22 End-Zone camera
      formula-1.js                     # Top-55% 3D schematic asphalt circuit + kerbs + pit lane/box + bottom-45% timing panel
      scaffolds.js                     # Pluggable adapter scaffolds: ice_hockey, baseball, rugby, volleyball
      tennis.js                        # 3D Grand Slam hard-court + rackets
    whiteboard/
      index.html                       # Editorial Tactical Whiteboard 1080x1920 viewport + kinetic highlighter captions
      sketch-draw.js                   # Hand-inked stroke primitives, expressive players, animated marker hand & felt eraser
      venues.js                        # Watercolor + hand-inked boards for Football, Tennis, Basketball, American Football & F1
      whiteboard-core.js               # Universal v3 Whiteboard renderer (reads exact same production.json contracts!)
  scripts/
    generate-audio.mjs                 # Locale-aware voice synthesis + sport/whiteboard ASMR SFX + loudnorm (-16 LUFS) + .srt export
    render-episode.mjs                 # Deterministic Chromium -> FFmpeg renderer (--style 3d | --style whiteboard)
    produce-week.mjs                   # Batch orchestrator + ffprobe/SHA-256 verification + manifest & qa_report generator
```

---

## Setup & Commands

```bash
cd engine
npm install
```

### Produce a full week (e.g. W51: `EP002–EP006`)
```bash
# Clean exports for Juan's review: no DRAFT/BORRADOR label in the image or the file name, manifest marked PENDING_APPROVAL
node engine/scripts/produce-week.mjs --eps EP002,EP003,EP004,EP005,EP006 --version v01

# QA sheets + thumbnails + audio only (fast review pass before MP4 encoding)
node engine/scripts/produce-week.mjs --eps EP002,EP003,EP004,EP005,EP006 --version v01 --skip-mp4

# After Juan approves: --final writes manifest.json with release_mode FINAL (same clean media)
# Licensed voices (required for every export): pip install kokoro-onnx soundfile, download kokoro-v1.0.onnx + voices-v1.0.bin into KOKORO_DIR,
# then export KOKORO_DIR=/path/to/models (KOKORO_PYTHON if python3 is not the right interpreter)
node engine/scripts/produce-week.mjs --eps EP002 --version v01 --final
```

### Delivery check (runs inside `produce-week.mjs`)
```bash
node engine/scripts/check-delivery.mjs --eps EP019,EP020
```
From EP019 on, it fails when the headline, the tight opening, the follow line, the overlay language or the cover break the production rules, or when a script asks for an overlay the engine cannot draw. It saves `first_frame_<LANG>_WB.png` and `last_frame_<LANG>_WB.png` for the visual review.

### Single-episode granular commands
```bash
# 3D Style (default)
node engine/scripts/generate-audio.mjs --ep EP004 --version v01
node engine/scripts/render-episode.mjs --ep EP004 --lang en --version v01 --qa
node engine/scripts/render-episode.mjs --ep EP004 --lang en --version v01 --thumb
node engine/scripts/render-episode.mjs --ep EP004 --lang en --version v01

# Viral Tactical Whiteboard Style (hand-drawn live + marker/eraser ASMR SFX)
node engine/scripts/generate-audio.mjs --ep EP007 --style whiteboard --reuse-tts
node engine/scripts/render-episode.mjs --ep EP007 --lang es --style whiteboard --qa
node engine/scripts/render-episode.mjs --ep EP007 --lang es --style whiteboard --thumb
node engine/scripts/render-episode.mjs --ep EP007 --lang es --style whiteboard
```

---

## Verification & Governance Rules
- Always run `python3 scripts/pipeline.py validate` and `python3 -m unittest discover -s tests` before pushing.
- Never write `manifest.json` without `--final` + Juan's `approvals.json` + commercial voice licensing; unapproved runs emit `manifest_PENDING_APPROVAL.json`. Media is always clean and never carries a DRAFT/BORRADOR label (Juan, 2026-12-28); approval lives in the manifest and the registry, and nothing is published without it.
- Bump `--version` for every change so an approved file is never overwritten.
- Never commit binary `.mp4` or intermediate audio files (protected by `.gitignore`); commit code, `qa_report.md`, `*.srt`, and docs via Pull Requests.
