# episodes/_tools (Claude, creative)

Generators for each episode's `production.json` and the documents derived from it (`script_EN.md`, `script_ES.md`, `storyboard.md`). `research.md`, `publishing.md` and `handoff.md` are written by hand.

```
python3 episodes/_tools/ep002_gen.py episodes/EP002/production.json .   # writes JSON, checks, runs repo validate_production
python3 episodes/_tools/ep002_docs.py episodes/EP002                     # rebuilds scripts + storyboard from the JSON
```

Checks in `pitchlib.check`: contiguous scenes, events/cues inside their scene, actors exist, movement starts where the actor is, continuity between scenes, player speed <= 9.5 m/s and ball <= 35 m/s, captions identical to the voiceover, <= 42 chars per cue. `contract.normalize` adapts to `docs/PRODUCTION_CONTRACT.md` (string coordinate_system, list assets, duration_sec on every event, null actor for system events, overlays clipped per scene).

These checks are structural and physical sanity checks. They do not replace Juan's tactical review.

## Studio v3 (from W51)

- `pitchlib.to_v3(prod, football, initial_state)` adds `schema_version: 3`, `channel_targets`, `required_locales` and the root `initial_state`. Football → `football-en` + `football-es`, EN+ES. Multisport → `multisport-en`, EN only (no `_es` fields, no `script_ES.md`).
- Per-sport scale: set `pitchlib.PITCH_M` (metres for x/y 0–100) and `pitchlib.PLAYER_LIMIT` in each generator (basketball half court 14.33×15.24 m; American football 50-yd window; F1 schematic map disables speed checks).
- `docslib.build_docs` writes one `script_<LANG>.md` per required locale plus `storyboard.md`.

Weekly flow: Thursday Codex calendar → Friday Claude packages (this folder) → Saturday Antigravity → Sunday Juan review.

## epkit (from W52)

From W52 every episode is one spec in `specs/epNNN.py` (play, narration, research, publishing and social copy) built by `epkit.py`:

```
python3 episodes/_tools/build_week.py 2026-W52            # all 6 packages + calendar + registry rows + episodes/_social/copies-redes_<week>.md
python3 episodes/_tools/build_week.py 2026-W52 EP007      # one episode only
```

`specs/weeks.py` holds the week config (dates, reserves, experiment, blockers). The kit tracks positions so every move starts where the actor is, lands passes where the receiver is at arrival, splits captions from the narration, adds brand/section chips and runs `pitchlib.check` + the repo validator. W52 to 2027-W06 were planned by Claude at Juan's request (2026-12-15) because no Codex calendar existed; Codex review is pending.
