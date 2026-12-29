# QA Report — EP013 (FOOTBALL | WHITEBOARD)

- **Title (EN):** Switch of Play: Overload to Isolate
- **Channel Targets:** football-en, football-es
- **Required Locales:** EN, ES
- **Release Classification:** FINAL
- **Engine:** `pitch-iq-studio-engine v3.2.0` (style=`whiteboard`, sport=`football`)

## Verified Media Outputs (`ffprobe` + SHA-256)

| File | Resolution | FPS | Video | Audio | Duration | Size | SHA-256 |
|---|---|---|---|---|---|---|---|
| `EP013_EN_v02_WB.mp4` | 1080x1920 | 30/1 | h264 (yuv420p) | aac 48000Hz | 31.994s | 7.18 MB | `284e46a5190d...` |
| `EP013_ES_v02_WB.mp4` | 1080x1920 | 30/1 | h264 (yuv420p) | aac 48000Hz | 29.214s | 6.71 MB | `526b0617ce6e...` |

## Verification Summary
- Contract compliance: validated against `config/production.schema.v3.json` and `scripts/pipeline.py validate`.
- Console / WebGL errors: `0`.
- Audio loudness: normalized via FFmpeg `loudnorm=I=-16:TP=-1.5:LRA=11` (48 kHz AAC stereo).
- Subtitles: synced `.srt` generated for every required locale (`EP013_EN_v02.srt`, `EP013_ES_v02.srt`).
- Visual QA sheets & covers: `preview_contact_sheet_EN_WB.png`, `thumbnail_EN_WB.png`; `preview_contact_sheet_ES_WB.png`, `thumbnail_ES_WB.png`.
- Voices: Kokoro-82M (Apache-2.0), generated locally.
