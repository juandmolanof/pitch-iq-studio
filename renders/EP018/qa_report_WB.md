# QA Report — EP018 (BASKETBALL | WHITEBOARD)

- **Title (EN):** Beat the Denial: the Backdoor Cut
- **Channel Targets:** multisport-en
- **Required Locales:** EN
- **Release Classification:** FINAL
- **Engine:** `pitch-iq-studio-engine v3.2.0` (style=`whiteboard`, sport=`basketball`)

## Verified Media Outputs (`ffprobe` + SHA-256)

| File | Resolution | FPS | Video | Audio | Duration | Size | SHA-256 |
|---|---|---|---|---|---|---|---|
| `EP018_EN_v02_WB.mp4` | 1080x1920 | 30/1 | h264 (yuv420p) | aac 48000Hz | 33.232s | 6.23 MB | `d1729d9cb450...` |

## Verification Summary
- Contract compliance: validated against `config/production.schema.v3.json` and `scripts/pipeline.py validate`.
- Console / WebGL errors: `0`.
- Audio loudness: normalized via FFmpeg `loudnorm=I=-16:TP=-1.5:LRA=11` (48 kHz AAC stereo).
- Subtitles: synced `.srt` generated for every required locale (`EP018_EN_v02.srt`).
- Visual QA sheets & covers: `preview_contact_sheet_EN_WB.png`, `thumbnail_EN_WB.png`.
- Voices: Kokoro-82M (Apache-2.0), generated locally.
