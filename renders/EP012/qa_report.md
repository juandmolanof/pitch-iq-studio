# QA Report — EP012 (AMERICAN_FOOTBALL)

- **Title (EN):** The Screen Pass: Why the Line Lets Them In
- **Channel Targets:** multisport-en
- **Required Locales:** EN
- **Release Classification:** DRAFT (Awaiting Juan script approval + verified commercial voice license)
- **Engine:** `pitch-iq-studio-engine v3.0.0` (`sports/american_football.js` adapter)

## Verified Media Outputs (`ffprobe` + SHA-256)

| File | Resolution | FPS | Video | Audio | Duration | Size | SHA-256 |
|---|---|---|---|---|---|---|---|
| `EP012_EN_v01_DRAFT.mp4` | 1080x1920 | 30/1 | h264 (yuv420p) | aac 48000Hz | 31.852s | 14.53 MB | `3d63cd1ad240...` |

## Verification Summary
- Contract compliance: validated against `config/production.schema.v3.json` and `scripts/pipeline.py validate`.
- Console / WebGL errors: `0`.
- Audio loudness: normalized via FFmpeg `loudnorm=I=-16:TP=-1.5:LRA=11` (48 kHz AAC stereo).
- Subtitles: synced `.srt` generated for every required locale (`EP012_EN_v01_DRAFT.srt`).
- Visual QA sheets & covers: `preview_contact_sheet_EN.png`, `thumbnail_EN_DRAFT.png`.
- Licensing blocker for final publish: voices use provisional `msedge-tts` (`PROVISIONAL_NON_COMMERCIAL_DRAFT`); replace with approved commercial TTS or recorded VO before removing `_DRAFT`.
