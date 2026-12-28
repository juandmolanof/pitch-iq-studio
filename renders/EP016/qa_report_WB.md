# QA Report — EP016 (AMERICAN_FOOTBALL | WHITEBOARD)

- **Title (EN):** The Blitz: Throw Where He Came From
- **Channel Targets:** multisport-en
- **Required Locales:** EN
- **Release Classification:** FINAL
- **Engine:** `pitch-iq-studio-engine v3.2.0` (style=`whiteboard`, sport=`american_football`)

## Verified Media Outputs (`ffprobe` + SHA-256)

| File | Resolution | FPS | Video | Audio | Duration | Size | SHA-256 |
|---|---|---|---|---|---|---|---|
| `EP016_EN_v02_WB.mp4` | 1080x1920 | 30/1 | h264 (yuv420p) | aac 48000Hz | 27.37s | 6.22 MB | `ff934608d458...` |

## Verification Summary
- Contract compliance: validated against `config/production.schema.v3.json` and `scripts/pipeline.py validate`.
- Console / WebGL errors: `0`.
- Audio loudness: normalized via FFmpeg `loudnorm=I=-16:TP=-1.5:LRA=11` (48 kHz AAC stereo).
- Subtitles: synced `.srt` generated for every required locale (`EP016_EN_v02.srt`).
- Visual QA sheets & covers: `preview_contact_sheet_EN_WB.png`, `thumbnail_EN_WB.png`.
- Voices: Kokoro-82M (Apache-2.0), generated locally.
