# EP030 — Attack the Closeout: Read It Before the Catch · storyboard.md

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
| O1 | O | Ball handler at the top | 55 | 50 |
| O3 | O | YOU (corner) | 90 | 8 |
| O2 | O | Wing | 62 | 85 |
| O5 | O | Big man on the block | 84 | 62 |
| X1 | X | Guards O1 | 60 | 50 |
| X3 | X | Help defender (CLOSES OUT) | 80 | 36 |
| X2 | X | Guards O2 | 66 | 80 |
| X5 | X | Guards O5 | 86 | 58 |

Teams: O = Offense (#2F6BFF); X = Defense (#FF7A1A)
Initial state: {"ball_holder": "O1", "ball_position": {"x": 55.5, "y": 50, "z_m": 1.0}, "positions": "players[].initial_position"}

## S1 · Hook: open, then not · 00.00–03.50 s

**Camera:** overhead_tilted, target (84,22), FOV 50°, OPEN TIGHT: frame 0-1.2 s close-up on the key duel (players fill ~35-40% of frame height, ball visible), then pull out to the tactical framing by 2.0 s; then slow push-in 5%.

**Initial state (key actors):** ball holder O1; O3 (90,8); X3 (80,36); ball {'x': 55.5, 'y': 50, 'z_m': 1.0}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 00.20 | highlight | O3 | — | — | 3.3 |  |

**Overlays:**
- hook_headline_xl (screen, 00.00–02.50) → EN: **WIDE OPEN?
not for long**
- player_tag_you (O3, 00.00–03.50) → EN: **YOU**
- label_chip_question (O3, 00.60–03.50) → EN: **WIDE OPEN?**
- section_chip_top_left_2 (screen, 00.00–03.50) → EN: **WHY?**
- brand_chip_top_left (screen, 00.00–03.50) → EN: **SPORT IQ · CLOSEOUT**

**VO EN:** You catch it wide open. Two seconds later, you're not.  

**Transition:** cut.  **Audio/SFX:** 0.0 s gym ambience; 3.2 s short riser 0.3 s

## S2 · Setup: he has to run · 03.50–07.00 s

**Camera:** overhead_tilted, target (84,22), FOV 50°, static.

**Initial state (key actors):** ball holder O1; O3 (90,8); X3 (80,36); ball {'x': 55, 'y': 50, 'z_m': 1.0}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 03.80 | highlight | X3 | — | — | 3.0 |  |

**Overlays:**
- player_tag_you (O3, 03.50–07.00) → EN: **YOU**
- distance_bar_neutral (X3->O3, 04.10–07.00)
- section_chip_top_left_2 (screen, 03.50–07.00) → EN: **THE SETUP**
- brand_chip_top_left (screen, 03.50–07.00) → EN: **SPORT IQ · CLOSEOUT**

**VO EN:** The help defender has to run out to you.  

**Transition:** cut.  **Audio/SFX:** —

## S3 · A · Catch and hold · 07.00–13.50 s

**Camera:** overhead_tilted, target (84,22), FOV 50°, static.

**Initial state (key actors):** ball holder O1; O3 (90,8); X3 (80,36); ball {'x': 55, 'y': 50, 'z_m': 1.0}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 07.20 | controlled_closeout | X3 | — | (80,36) → (87.5,13) | 1.4 |  |
| 07.20 | skip_pass | O1 | O3 | (55,50) → (90,8) | 0.6 |  |
| 07.80 | catch_and_hold | O3 | — | — | 1.0 | Ball held at the chest, no decision. |
| 08.80 | freeze_frame | None | — | — | 4.7 | Freeze: X3 set in front of O3. |

**Overlays:**
- player_tag_you (O3, 07.00–13.50) → EN: **YOU**
- pass_line_solid_white (O1->O3, 07.20–07.80)
- red_x_icon_and_ring (O3, 08.80–13.50) → EN: **ADVANTAGE GONE**
- section_chip_top_left_2 (screen, 07.00–13.50) → EN: **A · HOLD**
- brand_chip_top_left (screen, 07.00–13.50) → EN: **SPORT IQ · CLOSEOUT**

**VO EN:** You catch and hold. He closes out, no problem.  

**Transition:** rewind_effect.  **Audio/SFX:** 7.2 s pass; 8.8 s freeze click + short negative tone

## S4 · Reset: same start · 13.50–15.50 s

**Camera:** overhead_tilted, target (84,22), FOV 50°, ease back to the setup framing.

**Initial state (key actors):** ball holder O3; O3 (90,8); X3 (87.5,13); ball {'x': 90, 'y': 8, 'z_m': 1.0}

**Rewind restore:** ends exactly on `restore_state_at_end` (master time 0.0 s).

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 13.50 | rewind | None | — | — | 2.0 | Reverse the previous motion at ~4x with rewind treatment (desaturate 40%, chevrons) and end EXACTLY on restore_state_at_end (state at master time 0.0 s). |

**Overlays:**
- rewind_chevrons_center (screen, 13.50–15.50) → EN: **SAME START**
- section_chip_top_left_2 (screen, 13.50–15.50) → EN: **RESET**
- brand_chip_top_left (screen, 13.50–15.50) → EN: **SPORT IQ · CLOSEOUT**

**VO EN:** Same start.  

**Transition:** cut.  **Audio/SFX:** 13.5 s rewind whoosh (original/licensed)

## S5 · B · Read it, then drive · 15.50–23.00 s

**Camera:** overhead_tilted, target (84,22), FOV 50°, static.

**Initial state (key actors):** ball holder O1; O3 (90,8); X3 (80,36); ball {'x': 55.5, 'y': 50, 'z_m': 1.0}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 15.50 | scan_head_turn | O3 | — | — | 0.4 | Reads X3 before the ball arrives. |
| 15.70 | hard_closeout | X3 | — | (80,36) → (88,11) | 0.6 |  |
| 15.70 | skip_pass | O1 | O3 | (55,50) → (90,8) | 0.6 |  |
| 16.30 | fly_by | X3 | — | (88,11) → (93,4) | 0.4 |  |
| 16.35 | baseline_drive_on_catch | O3 | — | (90,8) → (88,30) | 0.8 |  |
| 17.30 | freeze_frame | None | — | — | 5.7 | Freeze: O3 past X3, lane open, no shot. |

**Overlays:**
- player_tag_you (O3, 15.50–23.00) → EN: **YOU**
- pass_line_solid_white (O1->O3, 15.70–16.30)
- arrow_blue_dribble (O3 path, 16.35–17.20)
- label_chip_green_check (O3, 17.30–23.00) → EN: **ATTACK ON THE CATCH**
- section_chip_top_left_2 (screen, 15.50–23.00) → EN: **B · ATTACK**
- brand_chip_top_left (screen, 15.50–23.00) → EN: **SPORT IQ · CLOSEOUT**

**VO EN:** Now you read him before the catch. He's flying at you, so you drive on the catch.  

**Transition:** flash_to_freeze.  **Audio/SFX:** 15.7 s pass; 16.4 s dribble; 17.3 s freeze click

## S6 · Why: read the closeout · 23.00–29.00 s

**Camera:** overhead_tilted, target (84,22), FOV 50°, slow 6-degree orbit.

**Initial state (key actors):** ball holder O3; O3 (90,8); X3 (88,11); ball {'x': 90, 'y': 8, 'z_m': 1.0}. Freeze of master time 16.3 s.

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 23.20 | highlight | X3 | — | — | 5.5 |  |

**Overlays:**
- player_tag_you (O3, 23.00–29.00) → EN: **YOU**
- split_card_two_cases (screen, 23.40–29.00) → EN: **SHORT → SHOOT | HARD → DRIVE**
- source_chip_small (screen, 24.60–29.00) → EN: **Breakthrough Basketball**
- section_chip_top_left_2 (screen, 23.00–29.00) → EN: **WHY**
- brand_chip_top_left (screen, 23.00–29.00) → EN: **SPORT IQ · CLOSEOUT**

**VO EN:** Short closeout? Shoot. Hard closeout? Drive by him. You're most open on the catch.  

**Transition:** dark_dissolve_0.4s.  **Audio/SFX:** 23.0 s freeze click + ambience ducks -12 dB

## S7 · Rule card + CTA · 29.00–37.50 s

**Camera:** overhead_tilted, target (84,22), FOV 50°, static; frozen pitch blurred behind 80% dark overlay.

**Initial state (key actors):** ball holder O3; O3 (88,30); X3 (93,4); ball {'x': 88, 'y': 30, 'z_m': 1.0}. Freeze of master time 23.0 s.

**Overlays:**
- title_card (screen, 29.10–37.50) → EN: **ATTACK THE CLOSEOUT**
- rule_line_1 (screen, 29.50–37.50) → EN: **Read him before the catch**
- rule_line_2 (screen, 30.30–37.50) → EN: **Short: shoot. Hard: drive**
- cta_chip (screen, 31.80–34.00) → EN: **Do you catch and hold, or attack?**
- follow_cta_card (screen, 34.00–37.50) → EN: **FOLLOW · NEW PLAY TUE · THU · SAT**
- section_chip_top_left_2 (screen, 29.00–37.50) → EN: **KEY PRINCIPLE**
- brand_chip_top_left (screen, 29.00–37.50) → EN: **SPORT IQ · CLOSEOUT**

**VO EN:** You're most open on the catch. Catch and hold, or attack? Follow for a new play every Tuesday, Thursday and Saturday.  

**Transition:** end.  **Audio/SFX:** 29.5 s soft UI tick per rule line

## Risks per scene

- **S4:** Must end in the exact S2 state.
