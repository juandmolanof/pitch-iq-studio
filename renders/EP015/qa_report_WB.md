# QA Report — EP015 (FOOTBALL | WHITEBOARD)

- **Title (EN):** Counter-Press: The Seconds After Losing It
- **Channel Targets:** football-en, football-es
- **Required Locales:** EN, ES
- **Release Classification:** FINAL
- **Engine:** `pitch-iq-studio-engine v3.2.0` (style=`whiteboard`, sport=`football`)

## Verified Media Outputs (`ffprobe` + SHA-256)

| File | Resolution | FPS | Video | Audio | Duration | Size | SHA-256 |
|---|---|---|---|---|---|---|---|
| `EP015_EN_v02_WB.mp4` | 1080x1920 | 30/1 | h264 (yuv420p) | aac 48000Hz | 31.138s | 4.75 MB | `ade15a4ebd7a...` |
| `EP015_ES_v02_WB.mp4` | 1080x1920 | 30/1 | h264 (yuv420p) | aac 48000Hz | 29.248s | 4.57 MB | `3c56d94fc487...` |

## Verification Summary
- Contract compliance: validated against `config/production.schema.v3.json` and `scripts/pipeline.py validate`.
- Console / WebGL errors: `0`.
- Audio loudness: normalized via FFmpeg `loudnorm=I=-16:TP=-1.5:LRA=11` (48 kHz AAC stereo).
- Subtitles: synced `.srt` generated for every required locale (`EP015_EN_v02.srt`, `EP015_ES_v02.srt`).
- Visual QA sheets & covers: `preview_contact_sheet_EN_WB.png`, `thumbnail_EN_WB.png`; `preview_contact_sheet_ES_WB.png`, `thumbnail_ES_WB.png`.
- Voices: Kokoro-82M (Apache-2.0), generated locally.
