# QA Report — EP014 (FOOTBALL | WHITEBOARD)

- **Title (EN):** Defending 1v1: Don't Dive In
- **Channel Targets:** football-en, football-es
- **Required Locales:** EN, ES
- **Release Classification:** DRAFT (Awaiting Juan script approval + verified commercial voice license)
- **Engine:** `pitch-iq-studio-engine v3.2.0` (style=`whiteboard`, sport=`football`)

## Verified Media Outputs (`ffprobe` + SHA-256)

| File | Resolution | FPS | Video | Audio | Duration | Size | SHA-256 |
|---|---|---|---|---|---|---|---|
| `EP014_EN_v01_WB_DRAFT.mp4` | 1080x1920 | 30/1 | h264 (yuv420p) | aac 48000Hz | 33.09s | 5.07 MB | `23b7ec896386...` |
| `EP014_ES_v01_WB_DRAFT.mp4` | 1080x1920 | 30/1 | h264 (yuv420p) | aac 48000Hz | 30.532s | 4.76 MB | `cf21db9eca31...` |

## Verification Summary
- Contract compliance: validated against `config/production.schema.v3.json` and `scripts/pipeline.py validate`.
- Console / WebGL errors: `0`.
- Audio loudness: normalized via FFmpeg `loudnorm=I=-16:TP=-1.5:LRA=11` (48 kHz AAC stereo).
- Subtitles: synced `.srt` generated for every required locale (`EP014_EN_v01_DRAFT.srt`, `EP014_ES_v01_DRAFT.srt`).
- Visual QA sheets & covers: `preview_contact_sheet_EN_WB.png`, `thumbnail_EN_WB_DRAFT.png`; `preview_contact_sheet_ES_WB.png`, `thumbnail_ES_WB_DRAFT.png`.
- Licensing blocker for final publish: voices use provisional `msedge-tts` (`PROVISIONAL_NON_COMMERCIAL_DRAFT`); replace with approved commercial TTS or recorded VO before removing `_DRAFT`.
