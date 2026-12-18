# EP010 — Help the Helper: Who Covers the Corner? · storyboard.md

One master timeline (EN only). Source of truth: `production.json` (this file is generated from it).

**Coordinates:** normalized 0-100; units: normalized 0-100 over a HALF court; x: 0 = half-court line, 100 = attacking baseline (offense attacks +x); y: 0 = left sideline, 100 = right sideline, as seen by the offense facing the basket; landmarks: rim centre (88.8, 50); three-point arc 7.24 m from rim (corners y 5.9 / 94.1); free-throw line x 60.0; lane y 37.5-62.5; conversion: x_m = x*0.1433, y_m = y*0.1524

```json
{
 "units": "normalized 0-100 over a HALF court",
 "x": "0 = half-court line, 100 = attacking baseline (offense attacks +x)",
 "y": "0 = left sideline, 100 = right sideline, as seen by the offense facing the basket",
 "size_m": {
  "x": 14.33,
  "y": 15.24
 },
 "landmarks": "rim centre (88.8, 50); three-point arc 7.24 m from rim (corners y 5.9 / 94.1); free-throw line x 60.0; lane y 37.5-62.5",
 "conversion": "x_m = x*0.1433, y_m = y*0.1524"
}
```

## Teams and actors (initial position)

| ID | Team | ROLE EN | x | y |
|---|---|---|---|---|
| O1 | O | Ball handler on the right wing (THE DRIVER) | 62 | 82 |
| O4 | O | Weak-side corner shooter | 92 | 6 |
| O2 | O | Weak-side wing | 60 | 18 |
| O3 | O | Strong-side corner | 92 | 94 |
| O5 | O | Top of the key | 40 | 50 |
| X1 | X | On-ball defender (guards O1) | 65 | 79 |
| X4 | X | LOW MAN: guards O4, first helper | 85 | 38 |
| X2 | X | Guards O2: THE SECOND HELPER | 62 | 30 |
| X3 | X | Guards O3 | 88 | 88 |
| X5 | X | Guards O5 | 46 | 50 |

Teams: O = Offense (#2F6BFF); X = Defense (#FF7A1A)
Initial state: {"ball_holder": "O1", "ball_position": {"x": 62, "y": 82, "z_m": 1.0}, "positions": "players[].initial_position"}

## S1 · Hook: good help, open corner · 00.00–03.50 s

**Camera:** overhead_tilted, target (72,50), FOV 50°, slow push-in 5%.

**Initial state (key actors):** ball holder O1; O1 (62,82); X1 (65,79); X4 (85,38); X2 (62,30); O4 (92,6); ball {'x': 62, 'y': 82, 'z_m': 1.0}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 00.20 | highlight | O4 | — | — | 3.3 | Green ring pulses on O4 in the corner. |

**Overlays:**
- label_chip_question (O4, 00.60–03.50) → EN: **WHY OPEN?**
- section_chip_top_left_2 (screen, 00.00–03.50) → EN: **WHY OPEN?**
- brand_chip_top_left (screen, 00.00–03.50) → EN: **SPORT IQ · HELP THE HELPER**

**VO EN:** Great help defense. So why is the corner wide open?  

**Transition:** cut.  **Audio/SFX:** 0.0 s gym ambience, ball dribble loop; 3.2 s short riser 0.3 s

## S2 · Setup: drive coming baseline · 03.50–07.50 s

**Camera:** overhead_tilted, target (72,50), FOV 50°, static.

**Initial state (key actors):** ball holder O1; O1 (62,82); X1 (65,79); X4 (85,38); X2 (62,30); O4 (92,6); ball {'x': 62, 'y': 82, 'z_m': 1.0}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 03.80 | highlight | X4 | — | — | 3.5 | Orange ring under X4. |

**Overlays:**
- label_chip_white (O1, 03.50–07.50) → EN: **DRIVER**
- label_chip_orange_ring (X4, 04.10–07.50) → EN: **LOW MAN**
- label_chip_white (O4, 04.70–07.50) → EN: **CORNER**
- section_chip_top_left_2 (screen, 03.50–07.50) → EN: **THE SETUP**
- brand_chip_top_left (screen, 03.50–07.50) → EN: **SPORT IQ · HELP THE HELPER**

**VO EN:** Ball on the wing. The low man is ready to help.  

**Transition:** cut.  **Audio/SFX:** —

## S3 · A · Help, but nobody rotates · 07.50–14.50 s

**Camera:** overhead_tilted, target (72,50), FOV 50°, static.

**Initial state (key actors):** ball holder O1; O1 (62,82); X1 (65,79); X4 (85,38); X2 (62,30); O4 (92,6); ball {'x': 62, 'y': 82, 'z_m': 1.0}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 07.80 | baseline_drive | O1 | — | (62,82) → (84,70) | 1.0 | O1 beats X1 baseline. |
| 07.80 | trail_drive | X1 | — | (65,79) → (80,74) | 1.0 | X1 is beaten, trails on the hip. |
| 08.10 | low_man_help | X4 | — | (85,38) → (85,60) | 0.8 | X4 slides into the drive's path (help). |
| 08.90 | skip_pass | O1 | O4 | (84,70) → (92,6) | 0.9 | Kick-out over the defense to the open weak-side corner. |
| 09.90 | freeze_frame | None | — | — | 4.6 | Freeze as O4 catches. No shot shown. |

**Overlays:**
- rotation_arrow_orange (X4 help, 08.10–14.50)
- pass_line_solid_white (O1->O4, 08.90–09.80)
- red_x_icon_and_ring (O4, 09.90–14.50) → EN: **NOBODY THERE**
- section_chip_top_left_2 (screen, 07.50–14.50) → EN: **A · NO ROTATION**
- brand_chip_top_left (screen, 07.50–14.50) → EN: **SPORT IQ · HELP THE HELPER**

**VO EN:** He drives, the low man helps. Good. But nobody covers his man. Easy kick-out to the corner.  

**Transition:** rewind_effect.  **Audio/SFX:** 7.8 s sneaker squeak; 8.9 s pass; 9.9 s freeze click + short negative tone

## S4 · Reset: same drive · 14.50–16.50 s

**Camera:** overhead_tilted, target (72,50), FOV 50°, ease back to the setup framing.

**Initial state (key actors):** ball holder O4; O1 (84,70); X1 (80,74); X4 (85,60); X2 (62,30); O4 (92,6); ball {'x': 92, 'y': 6, 'z_m': 1.0}

**Rewind restore:** ends exactly on `restore_state_at_end` (master time 0.0 s).

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 14.50 | rewind | None | — | — | 2.0 | Reverse the previous motion at ~4x with rewind treatment (desaturate 40%, chevrons) and end EXACTLY on restore_state_at_end (state at master time 0.0 s). |

**Overlays:**
- rewind_chevrons_center (screen, 14.50–16.50) → EN: **SAME DRIVE**
- section_chip_top_left_2 (screen, 14.50–16.50) → EN: **RESET**
- brand_chip_top_left (screen, 14.50–16.50) → EN: **SPORT IQ · HELP THE HELPER**

**VO EN:** Same drive.  

**Transition:** cut.  **Audio/SFX:** 14.5 s rewind whoosh (original/licensed)

## S5 · B · Help the helper · 16.50–24.50 s

**Camera:** overhead_tilted, target (72,50), FOV 50°, static.

**Initial state (key actors):** ball holder O1; O1 (62,82); X1 (65,79); X4 (85,38); X2 (62,30); O4 (92,6); ball {'x': 62, 'y': 82, 'z_m': 1.0}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 16.80 | baseline_drive | O1 | — | (62,82) → (84,70) | 1.0 | O1 beats X1 baseline. |
| 16.80 | trail_drive | X1 | — | (65,79) → (80,74) | 1.0 | X1 is beaten, trails on the hip. |
| 17.10 | low_man_help | X4 | — | (85,38) → (85,60) | 0.8 | X4 slides into the drive's path (help). |
| 17.10 | sink_to_corner | X2 | — | (62,30) → (84,12) | 1.0 | X2 rotates down to take O4 as X4 leaves. |
| 18.20 | freeze_frame | None | — | — | 6.3 | Freeze with O1 looking at a covered corner. No pass, no shot. |

**Overlays:**
- rotation_arrow_orange (X4 help, 17.10–24.50)
- rotation_arrow_green (X2 -> corner, 17.10–24.50)
- label_chip_green_check (X2, 18.20–24.50) → EN: **CORNER COVERED**
- section_chip_top_left_2 (screen, 16.50–24.50) → EN: **B · ROTATE**
- brand_chip_top_left (screen, 16.50–24.50) → EN: **SPORT IQ · HELP THE HELPER**

**VO EN:** Now, as the low man helps, the wing defender sinks to the corner. He helps the helper. The easy pass is gone.  

**Transition:** flash_to_freeze.  **Audio/SFX:** 16.8 s sneaker squeak; 18.2 s freeze click

## S6 · Why: one help, one rotation · 24.50–30.50 s

**Camera:** overhead_tilted, target (72,50), FOV 50°, slow 6-degree orbit.

**Initial state (key actors):** ball holder O1; O1 (84,70); X1 (80,74); X4 (85,60); X2 (84,12); O4 (92,6); ball {'x': 84, 'y': 70, 'z_m': 1.0}. Freeze of master time 18.2 s.

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 24.70 | highlight | X2 | — | — | 5.5 | Chain icon X4 -> X2; dashed long pass line O1 -> O2 in grey. |

**Overlays:**
- chain_icon (X4->X2, 24.70–30.50) → EN: **HELP → ROTATE**
- pass_line_dashed_grey (O1->O2, 25.90–30.50) → EN: **LONG PASS = TIME**
- section_chip_top_left_2 (screen, 24.50–30.50) → EN: **WHY**
- brand_chip_top_left (screen, 24.50–30.50) → EN: **SPORT IQ · HELP THE HELPER**

**VO EN:** One defender helps, the next one fills his spot. The only pass left is the longest one.  

**Transition:** dark_dissolve_0.4s.  **Audio/SFX:** 24.5 s freeze click + ambience ducks -12 dB

## S7 · Rule card + CTA · 30.50–36.00 s

**Camera:** overhead_tilted, target (72,50), FOV 50°, static; frozen pitch blurred behind 80% dark overlay.

**Initial state (key actors):** ball holder O1; O1 (84,70); X1 (80,74); X4 (85,60); X2 (84,12); O4 (92,6); ball {'x': 84, 'y': 70, 'z_m': 1.0}. Freeze of master time 24.5 s.

**Overlays:**
- title_card (screen, 30.60–36.00) → EN: **HELP THE HELPER**
- rule_line_1 (screen, 31.00–36.00) → EN: **Teammate helps? Cover his man**
- rule_line_2 (screen, 31.80–36.00) → EN: **Leave the longest pass**
- cta_chip (screen, 33.80–36.00) → EN: **Who should cover the corner here?**
- section_chip_top_left_2 (screen, 30.50–36.00) → EN: **KEY PRINCIPLE**
- brand_chip_top_left (screen, 30.50–36.00) → EN: **SPORT IQ · HELP THE HELPER**

**VO EN:** Help, then rotate. Who should cover the corner here?  

**Transition:** end.  **Audio/SFX:** 31.0 s soft UI tick per rule line

## Risks per scene

- **S3:** X2 must visibly stay at the wing in S3. No shot.
- **S4:** Must end in the exact S2 state.
- **S5:** X2's rotation must start as X4 leaves (same instant), not before.
