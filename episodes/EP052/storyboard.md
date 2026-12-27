# EP052 — Fast Break: Fill the Lanes · storyboard.md

One master timeline (EN only). Source of truth: `production.json` (this file is generated from it).

**Coordinates:** normalized 0-100; units: normalized 0-100 over the FULL court; x: 0 = defensive baseline of the offense, 100 = attacking baseline (offense attacks +x); y: 0 = left sideline, 100 = right sideline, as seen by the offense; landmarks: half-court line x 50; attacking rim (94.4, 50); own rim (5.6, 50); attacking 3-pt arc 7.24 m from rim; conversion: x_m = x*0.2865, y_m = y*0.1524

```json
{
 "units": "normalized 0-100 over the FULL court",
 "x": "0 = defensive baseline of the offense, 100 = attacking baseline (offense attacks +x)",
 "y": "0 = left sideline, 100 = right sideline, as seen by the offense",
 "size_m": {
  "x": 28.65,
  "y": 15.24
 },
 "landmarks": "half-court line x 50; attacking rim (94.4, 50); own rim (5.6, 50); attacking 3-pt arc 7.24 m from rim",
 "conversion": "x_m = x*0.2865, y_m = y*0.1524"
}
```

## Teams and actors (initial position)

| ID | Team | ROLE EN | x | y |
|---|---|---|---|---|
| O1 | O | Ball handler (middle lane) | 40 | 50 |
| O2 | O | Wing (left lane) | 38 | 40 |
| O3 | O | Wing (right lane) | 38 | 60 |
| X1 | X | Defender (stops the ball) | 70 | 45 |
| X2 | X | Defender (last back) | 78 | 55 |

Teams: O = Offense (#2F6BFF); X = Defense (#FF7A1A)
Initial state: {"ball_holder": "O1", "ball_position": {"x": 40.5, "y": 50, "z_m": 1.0}, "positions": "players[].initial_position"}

## S1 · Hook: 3 on 2 · 00.00–03.50 s

**Camera:** overhead_tilted, target (62,50), FOV 60°, OPEN TIGHT: frame 0-1.2 s close-up on the key duel (players fill ~35-40% of frame height, ball visible), then pull out to the tactical framing by 2.0 s; then slow push-in 5%.

**Initial state (key actors):** ball holder O1; O1 (40,50); O2 (38,40); O3 (38,60); X2 (78,55); ball {'x': 40.5, 'y': 50, 'z_m': 1.0}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 00.20 | highlight | O1 | — | — | 3.3 |  |

**Overlays:**
- hook_headline_xl (screen, 00.00–02.50) → EN: **3 v 2
and no score?**
- count_chip_white (screen, 00.60–03.50) → EN: **3 v 2**
- section_chip_top_left_2 (screen, 00.00–03.50) → EN: **WHY?**
- brand_chip_top_left (screen, 00.00–03.50) → EN: **SPORT IQ · FAST BREAK**

**VO EN:** Three on two, and they still can't score. Why?  

**Transition:** cut.  **Audio/SFX:** 0.0 s gym ambience; 3.2 s short riser 0.3 s

## S2 · Setup: three lanes · 03.50–07.00 s

**Camera:** overhead_tilted, target (62,50), FOV 60°, static.

**Initial state (key actors):** ball holder O1; O1 (40,50); O2 (38,40); O3 (38,60); X2 (78,55); ball {'x': 40, 'y': 50, 'z_m': 1.0}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 03.80 | highlight | O1 | — | — | 3.0 |  |

**Overlays:**
- three_lanes_white (court, 03.50–07.00) → EN: **LEFT · MIDDLE · RIGHT**
- section_chip_top_left_2 (screen, 03.50–07.00) → EN: **THE SETUP**
- brand_chip_top_left (screen, 03.50–07.00) → EN: **SPORT IQ · FAST BREAK**

**VO EN:** Three lanes: left, middle, right.  

**Transition:** cut.  **Audio/SFX:** —

## S3 · A · All in the middle · 07.00–13.50 s

**Camera:** overhead_tilted, target (62,50), FOV 60°, static.

**Initial state (key actors):** ball holder O1; O1 (40,50); O2 (38,40); O3 (38,60); X2 (78,55); ball {'x': 40, 'y': 50, 'z_m': 1.0}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 07.00 | dribble_push | O1 | — | (40,50) → (66,50) | 1.6 |  |
| 07.00 | run_near_ball | O2 | — | (38,40) → (70,44) | 1.6 |  |
| 07.00 | run_near_ball | O3 | — | (38,60) → (70,56) | 1.6 |  |
| 07.20 | stop_ball | X1 | — | (70,45) → (76,47) | 0.8 |  |
| 07.20 | stay_middle | X2 | — | (78,55) → (80,53) | 0.8 |  |
| 08.80 | freeze_frame | None | — | — | 4.7 | Three attackers in one lane. |

**Overlays:**
- ground_zone_red_translucent (polygon:(64,40)(82,40)(82,60)(64,60), 08.80–13.50) → EN: **ONE LANE**
- section_chip_top_left_2 (screen, 07.00–13.50) → EN: **A · BUNCHED**
- brand_chip_top_left (screen, 07.00–13.50) → EN: **SPORT IQ · FAST BREAK**

**VO EN:** Everyone runs close to the ball. Two defenders can stop all three.  

**Transition:** rewind_effect.  **Audio/SFX:** 8.8 s freeze click + short negative tone

## S4 · Reset: same start · 13.50–15.50 s

**Camera:** overhead_tilted, target (62,50), FOV 60°, ease back to the setup framing.

**Initial state (key actors):** ball holder O1; O1 (66,50); O2 (70,44); O3 (70,56); X2 (80,53); ball {'x': 66, 'y': 50, 'z_m': 1.0}

**Rewind restore:** ends exactly on `restore_state_at_end` (master time 0.0 s).

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 13.50 | rewind | None | — | — | 2.0 | Reverse the previous motion at ~4x with rewind treatment (desaturate 40%, chevrons) and end EXACTLY on restore_state_at_end (state at master time 0.0 s). |

**Overlays:**
- rewind_chevrons_center (screen, 13.50–15.50) → EN: **SAME START**
- section_chip_top_left_2 (screen, 13.50–15.50) → EN: **RESET**
- brand_chip_top_left (screen, 13.50–15.50) → EN: **SPORT IQ · FAST BREAK**

**VO EN:** Same start.  

**Transition:** cut.  **Audio/SFX:** 13.5 s rewind whoosh (original/licensed)

## S5 · B · Fill the lanes · 15.50–23.00 s

**Camera:** overhead_tilted, target (62,50), FOV 60°, static.

**Initial state (key actors):** ball holder O1; O1 (40,50); O2 (38,40); O3 (38,60); X2 (78,55); ball {'x': 40.5, 'y': 50, 'z_m': 1.0}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 15.50 | dribble_push_middle | O1 | — | (40,50) → (68,50) | 1.6 |  |
| 15.50 | sprint_wide_lane | O2 | — | (38,40) → (78,12) | 1.6 |  |
| 15.50 | sprint_wide_lane | O3 | — | (38,60) → (78,88) | 1.6 |  |
| 15.90 | stop_ball | X1 | — | (70,45) → (74,50) | 1.0 |  |
| 15.90 | guess_left | X2 | — | (78,55) → (84,40) | 1.0 |  |
| 17.20 | chest_pass | O1 | O3 | (68,50) → (78,88) | 0.5 |  |
| 17.80 | freeze_frame | None | — | — | 5.2 | O3 catches with a clear lane to the rim. |

**Overlays:**
- three_lanes_white (court, 15.50–23.00)
- pass_line_solid_white (O1->O3, 17.20–17.70)
- label_chip_green_check (O3, 17.80–23.00) → EN: **OPEN LANE**
- section_chip_top_left_2 (screen, 15.50–23.00) → EN: **B · RUN WIDE**
- brand_chip_top_left (screen, 15.50–23.00) → EN: **SPORT IQ · FAST BREAK**

**VO EN:** Now the wings sprint wide. One defender has to stop the ball, and the other can't guard both wings.  

**Transition:** flash_to_freeze.  **Audio/SFX:** 17.2 s pass; 17.8 s freeze click

## S6 · Why: two can't guard three lanes · 23.00–29.00 s

**Camera:** overhead_tilted, target (62,50), FOV 60°, slow 6-degree orbit.

**Initial state (key actors):** ball holder None; O1 (68,50); O2 (78,12); O3 (78,88); X2 (84,40); ball {'x': 68.0, 'y': 50.0, 'z_m': 0.11}. Freeze of master time 17.2 s.

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 23.20 | highlight | X2 | — | — | 5.5 |  |

**Overlays:**
- split_arrows_orange (X2, 23.20–29.00) → EN: **LEFT OR RIGHT?**
- section_chip_top_left_2 (screen, 23.00–29.00) → EN: **WHY**
- brand_chip_top_left (screen, 23.00–29.00) → EN: **SPORT IQ · FAST BREAK**

**VO EN:** Two defenders can't guard three lanes. Make them choose, and pass to the one they didn't.  

**Transition:** dark_dissolve_0.4s.  **Audio/SFX:** 23.0 s freeze click + ambience ducks -12 dB

## S7 · Rule card + CTA · 29.00–37.50 s

**Camera:** overhead_tilted, target (62,50), FOV 60°, static; frozen pitch blurred behind 80% dark overlay.

**Initial state (key actors):** ball holder O3; O1 (68,50); O2 (78,12); O3 (78,88); X2 (84,40); ball {'x': 78, 'y': 88, 'z_m': 1.0}. Freeze of master time 23.0 s.

**Overlays:**
- title_card (screen, 29.10–37.50) → EN: **FILL THE LANES**
- rule_line_1 (screen, 29.50–37.50) → EN: **Wings sprint wide**
- rule_line_2 (screen, 30.30–37.50) → EN: **Ball stays in the middle**
- cta_chip (screen, 31.80–34.00) → EN: **On the break: do you run wide or follow the ball?**
- follow_cta_card (screen, 34.00–37.50) → EN: **FOLLOW · NEW PLAY TUE · THU · SAT**
- section_chip_top_left_2 (screen, 29.00–37.50) → EN: **KEY PRINCIPLE**
- brand_chip_top_left (screen, 29.00–37.50) → EN: **SPORT IQ · FAST BREAK**

**VO EN:** On the break, run wide. Run wide or follow the ball? Follow for a new play every Tuesday, Thursday and Saturday.  

**Transition:** end.  **Audio/SFX:** 29.5 s soft UI tick per rule line

## Risks per scene

- **S4:** Must end in the exact S2 state.
