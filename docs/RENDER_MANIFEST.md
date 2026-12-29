# Render manifest / Manifiesto de producción
Write `renders/EPxxx/manifest.json` with shape below; `media_path` is repo-relative under `renders/EPxxx/` for local verification; remote storage URI can be documented separately in `storage_note` (no secrets). `sha256` is actual file checksum; do not fill placeholders. Versions are independent and must not overwrite previously approved files. Both languages share the tactical master ID.
```json
{
  "episode_id": "EP001",
  "visual_master_id": "EP001-base-v01",
  "versions": {
    "EN": {"media_path":"renders/EP001/EP001_EN_v01.mp4","sha256":"<64 hex>","duration_sec":34.0},
    "ES": {"media_path":"renders/EP001/EP001_ES_v01.mp4","sha256":"<64 hex>","duration_sec":34.0}
  },
  "storage_note":"Private media folder; access managed by Juan"
}
```
`qa_report.md`: include actual commands, ffprobe results, frames reviewed, audio listened, subtitles aligned, language parity, license evidence, blockers. Both versions must have PASS in registry before advancing to QA_PASSED. Do not mark PASS if review incomplete. Use `python3 scripts/pipeline.py media-check EP001` on the workstation with both MP4s and ffprobe. CI validates manifest structure and approval hashes, not the absent binary files.

## Manifest v3
For a new package add `schema_version:3`, `channel_targets`, and `required_locales`. Football versions must be exactly EN and ES and route to football-en and football-es. Multisport versions must be exactly EN and route to multisport-en; no ES placeholder. Each version has a repo-relative `renders/EPxxx/EPxxx_LANG_vNN.mp4`, actual sha256 and duration. `visual_master_id` remains required. QA and publication links are required only for those locales. `media-check` verifies every required local file, hash, H.264 1080×1920 30 fps, audio and duration; it does not establish visual correctness or rights. Existing v1 manifests remain bilingual.
