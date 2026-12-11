# episodes/_tools (Claude, creative)

Generators for each episode's `production.json` and the documents derived from it (`script_EN.md`, `script_ES.md`, `storyboard.md`). `research.md`, `publishing.md` and `handoff.md` are written by hand.

```
python3 episodes/_tools/ep002_gen.py episodes/EP002/production.json .   # writes JSON, checks, runs repo validate_production
python3 episodes/_tools/ep002_docs.py episodes/EP002                     # rebuilds scripts + storyboard from the JSON
```

Checks in `pitchlib.check`: contiguous scenes, events/cues inside their scene, actors exist, movement starts where the actor is, continuity between scenes, player speed <= 9.5 m/s and ball <= 35 m/s, captions identical to the voiceover, <= 42 chars per cue. `contract.normalize` adapts to `docs/PRODUCTION_CONTRACT.md` (string coordinate_system, list assets, duration_sec on every event, null actor for system events, overlays clipped per scene).

These checks are structural and physical sanity checks. They do not replace Juan's tactical review.
