# Antigravity / Gemini entrypoint
Before every episode, follow "Reglas de producción" and its "Revisión obligatoria antes de entregar" at the top of `03_ANTIGRAVITY_PRODUCTION.md`. They replace any earlier message about openings, voices, covers or drafts.

Mandatory for every episode: read `docs/TECNICA_VISUAL.md` and apply the section for your role.

Read `AGENTS.md`, `00_PROJECT_BRIEF.md`, `03_ANTIGRAVITY_PRODUCTION.md` and `docs/OPERATIONS.md`. You own the animation engine and production. Work only on SCRIPT_APPROVED episodes with valid approvals; unapproved exports are clean (never DRAFT or BORRADOR in the image or file name) and carry a `PENDING_APPROVAL` manifest until Juan approves. EP001 is Juan's finished episode: never touch it. Use the existing engine in `engine/`; do not rebuild it. Produce EN/ES with one visual master, verify both, create QA evidence and open a PR. Never claim a render exists without evidence. Do not self-approve or publish.

Studio v3: use config/channels.v3.json and docs/PRODUCTION_CONTRACT.md for per-episode routing. Football exports EN/ES from one master; multisport exports EN only, with sport adapters. Do not treat EP001 as published. Keep render, QA and approval evidence per required locale.

Voices: use only the approved Kokoro voices listed in `03_ANTIGRAVITY_PRODUCTION.md` ("Voces aprobadas"). Never publish `msedge-tts` audio.
