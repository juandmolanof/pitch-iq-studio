# PITCH IQ Studio — Resource & License Ledger

Last updated: `2026-12-14`

| Resource / Dependency | Source | License / Rights Status | Commercial Publish Ready? | Notes |
|---|---|---|---|---|
| **3D Venues (Football Pitch, NBA Half-Court, NFL Gridiron, Schematic F1 Circuit, 5 Sport Scaffolds)** | Original procedural Three.js + Canvas code (`engine/src/sports/*.js`) | Original Work (PITCH IQ Studio) | YES | Zero real stadium trademarks, club crests, or licensed broadcast footage. F1 circuit is explicitly schematic and non-real. |
| **3D Actors (Football, Basketball, Gridiron Players & Generic Open-Wheel F1 Cars)** | Original procedural Three.js code (`engine/src/core/actors.js`) | Original Work (PITCH IQ Studio) | YES | Generic team colors (`#2F6BFF` vs `#FF7A1A`); no real athlete likenesses or sponsor liveries. |
| **Sport Equipment / Balls** | Original procedural textures (`engine/src/core/ball.js`) | Original Work (PITCH IQ Studio) | YES | Football, basketball, and gridiron football generated via Canvas API. |
| **Procedural Sport SFX & Subtle Sub-Pulse Bed** | Original DSP WAV synthesis (`engine/scripts/generate-audio.mjs`) | Original Work (PITCH IQ Studio) | YES | Generic synthesized kick, bounce, swish, rewind, riser, UI pop, chime, generic engine hum, and pit airgun; zero real F1 engine recordings or third-party music. |
| **Provisional TTS Voices (`en-GB-RyanNeural`, `en-US-AndrewMultilingualNeural`, `es-CO-GonzaloNeural`)** | `msedge-tts` (Microsoft Edge Read Aloud endpoint) | **`PROVISIONAL_NON_COMMERCIAL_DRAFT`** | **NO (BLOCKER FOR FINAL)** | Strictly for `DRAFT` previews. Before final commercial release, replace with Juan's recorded VO, an approved commercial TTS plan (Azure AI Speech paid tier / ElevenLabs commercial), or an open-source Apache/MIT local TTS model (e.g., Kokoro-82M / Piper). |
| **Toolchain (`three`, `playwright-core`, Chromium, FFmpeg)** | npm / local workstation | MIT / Apache-2.0 / BSD-3-Clause / GPL-LGPL | YES (build tools) | Build/rendering infrastructure only. |
