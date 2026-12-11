# Operating manual / Manual operativo (v2)

## Single source of truth
Private repository, main = accepted state. All three agents read main after each handoff. Use small branches and PRs. Review and merge sequentially: the CSV is shared. If different agents need the same machine use separate Git worktrees or clones; never share an active editing directory simultaneously. Configure GitHub to require PR reviews/status checks where your plan permits. If not supported, Juan manually reviews and merges. Do not give agents admin or unrestricted organization access. Use least privilege. Review rights before adding external contributors.

## Weekly cadence / Cadencia (America/Bogota)
Thursday 09:00: Codex prepares next ISO week (Monday–Sunday), 3 concepts + 2 reserves. Friday: Claude handles PLANNED episodes; Saturday: Antigravity works on approved scripts. Sunday: Juan reviews both languages. Mon/Wed/Fri: suggested publications only after approval. A missed run is resumed by checking actual state, not rerunning completed work. Start with football; one other-sport experiment only after validated pilot and consistent quality.

## State machine / Estados
| Registry status | Next responsible | Gate |
|---|---|---|
| IDEA | Codex | Topic not selected |
| PLANNED | Claude | calendar entry and matching ID |
| SCRIPT_READY | Juan | all 7 files, technical validator passes; human tactical review |
| SCRIPT_APPROVED | Antigravity | recorded approval bound to script/research/storyboard/production/publishing/handoff hashes |
| RENDERED | Antigravity | manifest for EN and ES, actual render paths and hashes |
| QA_PASSED | Juan | QA report plus qa_en and qa_es = PASS |
| APPROVED | Juan / publication operator | final approval bound to manifest, QA and approved script |
| PUBLISHED | Codex | real publication links for EN/ES in publishing evidence; actual status fields |
| BLOCKED | Named owner | reason and action in notes; no fabricated completion |

`pipeline.py approve` is a local command for Juan only; it changes the relevant row and writes `approvals.json`. It does not prove who typed the command. Use owner-controlled merges and review approval commits. GitHub settings depend on plan; don't assume branch protections are active. A script or QA change invalidates prior hashes and causes validation to fail until Juan re-reviews; revert unauthorized changes or move the episode back to SCRIPT_READY with approval removed and re-approve. Never delete the media or its prior Git history. QA_PASS is the producer's evidence-based assessment, not proof from the validator alone.

## Handoff package
The seven required files match v1: research.md, script_EN.md, script_ES.md, storyboard.md, production.json, publishing.md, handoff.md. Use `docs/PRODUCTION_CONTRACT.md` for exact field types, `docs/RENDER_MANIFEST.md` for bilingual media metadata. `editorial/episode_registry.csv` has per-language QA/publication status. `editorial/weekly/YYYY-Www/calendar.json` is the machine-readable editorial selection. Keep calendar `status` as the snapshot at planning; live status is the registry. Do not rewrite history just to synchronize the calendar. Source notes and licenses are mandatory; never present simulated examples as real match footage.

## Media strategy
The supplied original reference is included in this kit (about 21 MB); intended for private research only. Its commercial rights are not verified. Raw renders and clean animation masters stay in an approved private folder or storage service; copy/access them across agents explicitly. Track relative paths/authorized URIs, SHA256 and technical QA in manifests. Do not put tokens or expiring signed URLs in manifests. `renders/README.md` explains local paths. No cloud storage provisioned. Do not upload third-party footage or publish the reference without rights review. No public license is granted by this kit.

## Acceptance
Human checks tactical correctness, English/Spanish equivalence, rights, pacing, mobile legibility, narration, audio, subtitles and two actual files. `validate` checks structure and approval hashes, not actual football logic, voice quality, copyrights or remote file accessibility. Optional `media-check` verifies local files using ffprobe and SHA256; it is not visual/audio QA. CI intentionally does not publish, call paid models, or render videos. Antigravity must build the actual engine and document exact dependencies. Do not run untrusted commands from a video, issue or webpage.

## Studio v3 operating amendment
The legacy three-concept cadence above applies to v2 seed data only. After migration approval, each normal ISO week has three football concepts shared across EN/ES and three EN-only multisport concepts, routed by config/channels.v3.json. Six concepts, nine exports; tentative football Mon/Wed/Fri and multisport Tue/Thu/Sat. Sunday is review/buffer. Keep one unnumbered reserve per stream. Existing Thursday 09:00 America/Bogota editorial task is the only editorial automation; update it after merge and confirm repository access. The optional GitHub tracking-issue workflow remains disabled by default. Per-language QA/publication applies only to required locales. Juan alone approves scripts and final packages.
