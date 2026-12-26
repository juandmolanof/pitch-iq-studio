# QA Report — EP013 (FOOTBALL | WHITEBOARD)

- **Title (EN):** Switch of Play: Overload to Isolate
- **Channel Targets:** football-en, football-es
- **Required Locales:** EN, ES
- **Release Classification:** DRAFT (Awaiting Juan script approval + verified commercial voice license)
- **Engine:** `pitch-iq-studio-engine v3.2.0` (style=`whiteboard`, sport=`football`)

## Verified Media Outputs (`ffprobe` + SHA-256)

| File | Resolution | FPS | Video | Audio | Duration | Size | SHA-256 |
|---|---|---|---|---|---|---|---|
| `EP013_EN_v01_WB_DRAFT.mp4` | 1080x1920 | 30/1 | h264 (yuv420p) | aac 48000Hz | 32.902s | 8.92 MB | `a1b030fd3161...` |
| `EP013_ES_v01_WB_DRAFT.mp4` | 1080x1920 | 30/1 | h264 (yuv420p) | aac 48000Hz | 29.634s | 8.23 MB | `b5e2a5e864bb...` |

## Verification Summary
- Contract compliance: validated against `config/production.schema.v3.json` and `scripts/pipeline.py validate`.
- Console / WebGL errors: `0`.
- Audio loudness: normalized via FFmpeg `loudnorm=I=-16:TP=-1.5:LRA=11` (48 kHz AAC stereo).
- Subtitles: synced `.srt` generated for every required locale (`EP013_EN_v01_DRAFT.srt`, `EP013_ES_v01_DRAFT.srt`).
- Visual QA sheets & covers: `preview_contact_sheet_EN_WB.png`, `thumbnail_EN_WB_DRAFT.png`; `preview_contact_sheet_ES_WB.png`, `thumbnail_ES_WB_DRAFT.png`.
- Licensing blocker for final publish: voices use provisional `msedge-tts` (`PROVISIONAL_NON_COMMERCIAL_DRAFT`); replace with approved commercial TTS or recorded VO before removing `_DRAFT`.
