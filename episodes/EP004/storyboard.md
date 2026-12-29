# EP004 — The Second Defender Decides the Pick-and-Roll · storyboard.md

One master timeline (EN only). Source of truth: `production.json` (this file is generated from it).

**Coordinates:** normalized 0-100; units: normalized 0-100 over a HALF court; x: 0 = half-court line, 100 = attacking baseline (offense attacks +x); y: 0 = left sideline, 100 = right sideline, as seen by the offense facing the basket; conversion: x_m = x*0.1433 from half-court line; y_m = y*0.1524 from left sideline; landmarks: rim centre (88.8,50); free-throw line x=59.5; lane (paint) y 34-66 from x=59.5 to 100; 3-pt arc radius 7.24 m around the rim (top of arc x~38.3); dimensions follow NBA court; FIBA courts are slightly smaller (adapter may scale); z: ball height not specified except shots (arc to rim height 3.05 m)

```json
{
 "units": "normalized 0-100 over a HALF court",
 "x": "0 = half-court line, 100 = attacking baseline (offense attacks +x)",
 "y": "0 = left sideline, 100 = right sideline, as seen by the offense facing the basket",
 "size_m": {
  "x": 14.33,
  "y": 15.24
 },
 "conversion": "x_m = x*0.1433 from half-court line; y_m = y*0.1524 from left sideline",
 "landmarks": "rim centre (88.8,50); free-throw line x=59.5; lane (paint) y 34-66 from x=59.5 to 100; 3-pt arc radius 7.24 m around the rim (top of arc x~38.3); dimensions follow NBA court; FIBA courts are slightly smaller (adapter may scale)",
 "z": "ball height not specified except shots (arc to rim height 3.05 m)"
}
```

## Teams and actors (initial position)

| ID | Team | ROLE EN | x | y |
|---|---|---|---|---|
| O1 | O | Ball handler (point guard) | 30 | 50 |
| O5 | O | Screener (center) - sets the screen, then rolls | 52 | 62 |
| O2 | O | Left corner shooter (spacing, faded 40%) | 80 | 6 |
| O3 | O | Right corner shooter (spacing, faded 40%) | 80 | 94 |
| O4 | O | Left wing (spacing, faded 40%) | 46 | 12 |
| X1 | X | On-ball defender (guards O1) | 35 | 50 |
| X5 | X | SECOND DEFENDER: guards the screener O5 | 56 | 60 |
| X2 | X | Guards O2 (faded 40%) | 75 | 12 |
| X3 | X | Guards O3 (faded 40%; helps in branch B) | 76 | 88 |
| X4 | X | Guards O4 (faded 40%) | 50 | 18 |

Teams: O = Offense (#2F6BFF); X = Defense (#FF7A1A)
Initial state: {"ball_holder": "O1", "ball_position": {"x": 30.8, "y": 50, "z_m": 1.0}, "positions": "players[].initial_position"}

## S1 · Hook: the screen worked, the shot is wrong · 00.00–03.00 s

**Camera:** overhead_tilted, target (55,55), FOV 50°, slow push-in 5% on O1.

**Initial state (key actors):** ball holder None; O1 (38,63); O5 (54.57,54.43); X1 (35.5,58.0); X5 (41.5,62.5); ball {'x': 38.6, 'y': 62.8, 'z_m': 0.11}. Freeze of master time 9.6 s. Preview: exact state of S3 at 9.6 s (shot just released).

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 00.30 | highlight | O5 | — | — | 2.7 | Green check over the screen. Red X over the shot. |

**Overlays:**
- brand_chip_top_left (screen, 00.00–03.00) → EN: **SPORT IQ · PICK-AND-ROLL**
- label_chip_green_check (O5, 00.30–03.00) → EN: **SCREEN ✓**
- label_chip_red_x (O1, 01.20–03.00) → EN: **SHOT ✗**
- section_chip_top_left_2 (screen, 00.00–03.00) → EN: **THE QUESTION**

**VO EN:** The screen worked. Why is the shot still wrong?  

**Transition:** cut.  **Audio/SFX:** 0.0 s gym ambience, dribble echo; 2.7 s short riser

## S2 · Setup: two defenders, one decides · 03.00–08.00 s

**Camera:** overhead_tilted, target (55,55), FOV 50°, static.

**Initial state (key actors):** ball holder O1; O1 (30,50); O5 (52,62); X1 (35,50); X5 (56,60); ball {'x': 30.8, 'y': 50, 'z_m': 0.11}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 03.20 | dribble_in_place | O1 | — | — | 0.0 | O1 holds the ball at the top, live dribble, eyes up. |
| 04.00 | set_screen | O5 | — | (52,62) → (36,55.5) | 1.2 | O5 sprints up and sets a screen on X1's right hip. Arrives 5.2 s and is STATIONARY from then on (legal screen). |
| 04.00 | follow_to_level | X5 | — | (56,60) → (44,57) | 1.2 | X5 follows O5 up to a neutral spot, two steps below the screen. |

**Overlays:**
- label_chip_white (O1, 03.20–08.00) → EN: **BALL HANDLER**
- label_chip_white (O5, 04.20–08.00) → EN: **SCREENER**
- label_chip_orange_ring (X5, 05.40–08.00) → EN: **SECOND DEFENDER**
- screen_marker (O5, 05.20–08.00)
- section_chip_top_left_2 (screen, 03.00–08.00) → EN: **THE SETUP**
- brand_chip_top_left (screen, 03.00–08.00) → EN: **SPORT IQ · PICK-AND-ROLL**

**VO EN:** Two defenders guard the pick-and-roll. The second one decides it.  

**Transition:** cut.  **Audio/SFX:** 3.0 s ball dribble loop (gym ambience); 5.2 s sneaker squeak as screen is set

## S3 · Mistake: shoots without reading the second defender · 08.00–13.00 s

**Camera:** overhead_tilted, target (55,55), FOV 50°, slight push-in on O1.

**Initial state (key actors):** ball holder O1; O1 (30,50); O5 (36,55.5); X1 (35,50); X5 (44,57); ball {'x': 30.8, 'y': 50, 'z_m': 0.11}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 08.20 | drive_off_screen | O1 | — | (30,50) → (38,63) | 0.7 | O1 uses the screen to his right, tight to O5's hip. |
| 08.20 | into_screen | X1 | — | (35,50) → (36.5,53.5) | 0.6 | X1 runs into the screen (contact on O5's chest) and has to go over it. |
| 08.40 | step_up_hedge | X5 | — | (44,57) → (41.5,62.5) | 0.8 | X5 steps up into O1's path (show/hedge). |
| 08.60 | roll | O5 | — | (36,55.5) → (62,54) | 1.4 | O5 rolls to the rim. Nobody is with him. |
| 08.80 | trail_over_screen | X1 | — | (36.5,53.5) → (35.5,58) | 0.8 | X1 recovers over the top. |
| 09.30 | jump_shot | O1 | — | (38,63) → (88.8,50) | 1.0 | Pull-up jumper with X5's hand up ~0.5 m away. FREEZE at 9.6 s (ball just released, outcome never shown). |
| 09.60 | freeze_frame | None | — | — | 3.4 | Hold 9.6-13.0 s. |

**Overlays:**
- red_x_icon_and_ring (O1, 09.60–13.00) → EN: **CONTESTED**
- label_chip_green_faded (O5, 09.80–13.00) → EN: **OPEN**
- run_line_dashed_white (O5 path, 08.60–10.00)
- section_chip_top_left_2 (screen, 08.00–13.00) → EN: **THE MISTAKE**
- brand_chip_top_left (screen, 08.00–13.00) → EN: **SPORT IQ · PICK-AND-ROLL**

**VO EN:** He shoots without reading him. The second defender already stepped up.  

**Transition:** rewind_effect.  **Audio/SFX:** 9.3 s shot release; 9.6 s freeze click + short negative tone

## S4 · Rewind to the screen · 13.00–15.00 s

**Camera:** overhead_tilted, target (55,55), FOV 50°, ease back to S2 framing.

**Initial state (key actors):** ball holder None; O1 (38,63); O5 (62,54); X1 (35.5,58); X5 (41.5,62.5); ball {'x': 38.6, 'y': 62.8, 'z_m': 0.11}

**Rewind restore:** ends exactly on `restore_state_at_end` (master time 8.0 s).

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 13.00 | rewind | None | — | — | 2.0 | Reverse S3 (12.99 -> 8.0 s master) at ~2.5x with rewind treatment. Ends EXACTLY at restore_state_at_end (screen set, O1 with the ball). |

**Overlays:**
- rewind_chevrons_center (screen, 13.00–15.00) → EN: **REWIND**
- section_chip_top_left_2 (screen, 13.00–15.00) → EN: **REWIND**
- brand_chip_top_left (screen, 13.00–15.00) → EN: **SPORT IQ · PICK-AND-ROLL**

**VO EN:** Rewind.  

**Transition:** cut.  **Audio/SFX:** 13.0 s rewind whoosh

## S5 · Branch A: the second defender drops -> pull-up space · 15.00–22.00 s

**Camera:** overhead_tilted, target (55,55), FOV 50°, follow ball, 0.15 s lag.

**Initial state (key actors):** ball holder O1; O1 (30,50); O5 (36,55.5); X1 (35,50); X5 (44,57); ball {'x': 30.8, 'y': 50, 'z_m': 0.11}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 15.20 | drive_off_screen | O1 | — | (30,50) → (38,63) | 0.7 | O1 uses the screen to his right, tight to O5's hip. |
| 15.20 | into_screen | X1 | — | (35,50) → (36.5,53.5) | 0.6 | X1 runs into the screen (contact on O5's chest) and has to go over it. |
| 15.30 | drop | X5 | — | (44,57) → (62,55) | 1.2 | X5 backs up toward the rim (drop): protects the paint and the roll. |
| 15.60 | roll | O5 | — | (36,55.5) → (66,53) | 1.6 | O5 rolls; X5 stays between him and the ball. |
| 15.80 | chase_over | X1 | — | (36.5,53.5) → (44,60) | 1.6 | X1 chases over the screen, a step behind O1. |
| 15.90 | drive | O1 | — | (38,63) → (48,60) | 1.1 | O1 attacks the open space in front of X5. |
| 17.10 | jump_shot | O1 | — | (48,60) → (88.8,50) | 1.0 | Open pull-up ~6 m from the rim (inside the arc). X5 ~2 m away. FREEZE at 17.4 s, outcome never shown. |
| 17.40 | freeze_frame | None | — | — | 4.6 | Hold 17.4-22.0 s. |

**Overlays:**
- label_chip_orange (X5, 15.40–22.00) → EN: **DROPS**
- ground_zone_green_translucent (polygon:(44,55)(56,55)(56,66)(44,66), 15.60–22.00) → EN: **SPACE**
- label_chip_green_check (O1, 17.40–22.00) → EN: **PULL UP**
- section_chip_top_left_2 (screen, 15.00–22.00) → EN: **A · DROP**
- brand_chip_top_left (screen, 15.00–22.00) → EN: **SPORT IQ · PICK-AND-ROLL**

**VO EN:** Branch A: he drops back to protect the rim. The space is in front of him. Pull up.  

**Transition:** cut.  **Audio/SFX:** 17.1 s shot release; 17.4 s freeze click

## S6 · Reset: same screen · 22.00–24.00 s

**Camera:** overhead_tilted, target (55,55), FOV 50°, ease back to S2 framing.

**Initial state (key actors):** ball holder None; O1 (48,60); O5 (66,53); X1 (44,60); X5 (62,55); ball {'x': 49, 'y': 59.7, 'z_m': 0.11}

**Rewind restore:** ends exactly on `restore_state_at_end` (master time 15.0 s).

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 22.00 | rewind | None | — | — | 2.0 | Reverse S5 to master 15.0 s. Ends EXACTLY at restore_state_at_end. |

**Overlays:**
- rewind_chevrons_center (screen, 22.00–24.00) → EN: **SAME SCREEN**
- section_chip_top_left_2 (screen, 22.00–24.00) → EN: **SAME SCREEN**
- brand_chip_top_left (screen, 22.00–24.00) → EN: **SPORT IQ · PICK-AND-ROLL**

**VO EN:** Same screen.  

**Transition:** cut.  **Audio/SFX:** 22.0 s rewind whoosh

## S7 · Branch B: the second defender steps up -> hit the roll · 24.00–32.00 s

**Camera:** overhead_tilted, target (55,55), FOV 50°, follow ball, 0.15 s lag.

**Initial state (key actors):** ball holder O1; O1 (30,50); O5 (36,55.5); X1 (35,50); X5 (44,57); ball {'x': 30.8, 'y': 50, 'z_m': 0.11}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 24.20 | drive_off_screen | O1 | — | (30,50) → (38,63) | 0.7 | O1 uses the screen to his right, tight to O5's hip. |
| 24.20 | into_screen | X1 | — | (35,50) → (36.5,53.5) | 0.6 | X1 runs into the screen (contact on O5's chest) and has to go over it. |
| 24.40 | step_up_hedge | X5 | — | (44,57) → (41.5,62.5) | 0.8 | X5 steps up into O1's path. Same move as S3. |
| 24.60 | roll | O5 | — | (36,55.5) → (64,54) | 1.6 | O5 rolls into the lane behind X5. |
| 24.80 | trail_over_screen | X1 | — | (36.5,53.5) → (37.5,61) | 1.0 | X1 recovers: two defenders are now on the ball. |
| 25.00 | retreat_dribble | O1 | — | (38,63) → (36,65) | 0.5 | O1 protects the dribble and keeps his eyes up. |
| 25.80 | late_help | X3 | — | (76,88) → (70,70) | 1.2 | X3 tries to help from the corner, too late. |
| 25.80 | bounce_pass | O1 | O5 | (36,65) → (63.8,54) | 0.6 | Bounce pass into O5's path. Arrives 26.4 s. |
| 26.40 | receive | O5 | — | (64,54) → (64,54) | 0.0 | O5 catches in the lane ~3.6 m from the rim. New ball holder: O5. FREEZE at 26.8 s; finish not shown. |
| 26.80 | freeze_frame | None | — | — | 5.2 | Hold 26.8-32.0 s. |

**Overlays:**
- label_chip_orange (X5, 24.60–32.00) → EN: **STEPS UP**
- two_on_ball_bracket (O1, 25.00–32.00) → EN: **2 ON THE BALL**
- pass_line_solid_green (O1->O5, 25.80–26.40)
- label_chip_green_check (O5, 26.80–32.00) → EN: **HIT THE ROLL**
- section_chip_top_left_2 (screen, 24.00–32.00) → EN: **B · STEP UP**
- brand_chip_top_left (screen, 24.00–32.00) → EN: **SPORT IQ · PICK-AND-ROLL**

**VO EN:** Branch B: he steps up. Now two defenders are on the ball, so your screener is open. Hit the roll.  

**Transition:** dark_dissolve_0.4s.  **Audio/SFX:** 25.8 s bounce pass thud; 26.8 s freeze click

## S8 · Rule card + CTA · 32.00–38.00 s

**Camera:** overhead_tilted, target (55,55), FOV 50°, static; frozen court blurred behind 80% overlay.

**Initial state (key actors):** ball holder O5; O1 (36,65); O5 (64,54); X1 (37.5,61); X5 (41.5,62.5); ball {'x': 64, 'y': 54, 'z_m': 0.11}. Freeze of master time 26.8 s.

**Overlays:**
- title_card (screen, 32.10–38.00) → EN: **THE SCREEN CREATES A DECISION**
- rule_line_1 (screen, 32.60–38.00) → EN: **Second defender drops → pull up**
- rule_line_2 (screen, 33.20–38.00) → EN: **Second defender steps up → hit the roll**
- cta_chip (screen, 35.60–38.00) → EN: **Which defender would you read first?**
- section_chip_top_left_2 (screen, 32.00–38.00) → EN: **KEY PRINCIPLE**
- brand_chip_top_left (screen, 32.00–38.00) → EN: **SPORT IQ · PICK-AND-ROLL**

**VO EN:** The screen doesn't give you the answer. The second defender does. Which defender would you read first?  

**Transition:** end.  **Audio/SFX:** 32.6 s soft UI tick per rule line

## Risks per scene

- **S1:** Hook freeze is a still of S3 at 9.6 s: the shooter's contest must be readable at thumbnail size.
- **S3:** X5 must clearly show both hands up at the handler (hedge/step up) before the shot. No made or missed shot shown.
- **S4:** Rewind must end in the exact S2 state (screen set at (36,55.5)).
- **S5:** X5 drops toward the rim; the pull-up space in front of him must be the green zone. Do not show the shot result.
- **S7:** Bounce pass passes under X5's hands; O5 rolls to the rim. The screen must look legal: screener stationary from 5.2 s.
- **S8:** Rule card two lines max.
