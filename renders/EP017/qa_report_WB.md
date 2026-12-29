# QA Report — EP017 (TENNIS | WHITEBOARD)

- **Title (EN):** Tennis: Stop Running Back to the Centre
- **Channel Targets:** multisport-en
- **Required Locales:** EN
- **Release Classification:** FINAL
- **Engine:** `pitch-iq-studio-engine v3.2.0` (style=`whiteboard`, sport=`tennis`)

## Verified Media Outputs (`ffprobe` + SHA-256)

| File | Resolution | FPS | Video | Audio | Duration | Size | SHA-256 |
|---|---|---|---|---|---|---|---|
| `EP017_EN_v02_WB.mp4` | 1080x1920 | 30/1 | h264 (yuv420p) | aac 48000Hz | 29.562s | 4.8 MB | `139d21cdd62d...` |

## Verification Summary
- Contract compliance: validated against `config/production.schema.v3.json` and `scripts/pipeline.py validate`.
- Console / WebGL errors: `0`.
- Audio loudness: normalized via FFmpeg `loudnorm=I=-16:TP=-1.5:LRA=11` (48 kHz AAC stereo).
- Subtitles: synced `.srt` generated for every required locale (`EP017_EN_v02.srt`).
- Visual QA sheets & covers: `preview_contact_sheet_EN_WB.png`, `thumbnail_EN_WB.png`.
- Voices: Kokoro-82M (Apache-2.0), generated locally.
