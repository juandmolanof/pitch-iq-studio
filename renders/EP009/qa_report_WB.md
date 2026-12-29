# QA Report — EP009 (FOOTBALL | WHITEBOARD)

- **Title (EN):** Pressing Triggers: the Back Pass
- **Channel Targets:** football-en, football-es
- **Required Locales:** EN, ES
- **Release Classification:** PENDING_APPROVAL (clean export; do not publish until Juan approves)
- **Engine:** `pitch-iq-studio-engine v3.2.0` (style=`whiteboard`, sport=`football`)

## Verified Media Outputs (`ffprobe` + SHA-256)

| File | Resolution | FPS | Video | Audio | Duration | Size | SHA-256 |
|---|---|---|---|---|---|---|---|
| `EP009_EN_v02_WB.mp4` | 1080x1920 | 30/1 | h264 (yuv420p) | aac 48000Hz | 33.016s | 4.8 MB | `2e9b820786ab...` |
| `EP009_ES_v02_WB.mp4` | 1080x1920 | 30/1 | h264 (yuv420p) | aac 48000Hz | 31.744s | 4.64 MB | `d17611346ae2...` |

## Verification Summary
- Contract compliance: validated against `config/production.schema.v3.json` and `scripts/pipeline.py validate`.
- Console / WebGL errors: `0`.
- Audio loudness: normalized via FFmpeg `loudnorm=I=-16:TP=-1.5:LRA=11` (48 kHz AAC stereo).
- Subtitles: synced `.srt` generated for every required locale (`EP009_EN_v02.srt`, `EP009_ES_v02.srt`).
- Visual QA sheets & covers: `preview_contact_sheet_EN_WB.png`, `thumbnail_EN_WB.png`; `preview_contact_sheet_ES_WB.png`, `thumbnail_ES_WB.png`.
- Voices: Kokoro-82M (Apache-2.0), generated locally.
