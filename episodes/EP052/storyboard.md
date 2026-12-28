# EP052 — Fast Break: Fill the Lanes · storyboard.md

## Three panels (docs/TECNICA_VISUAL.md)

Designed from panel 3 backwards. Panel 3 must answer panel 1: on the last image the viewer can point at the answer. Juan's script approval covers these panels; no production without it.

- **Drawable answer:** The wings sprint wide in the side lanes and the ball handler stays in the middle; one defender must stop the ball and the other can't cover both wings.
- **Fixed reference (the ladder):** White ground mark at O1's starting spot (40,50) plus the court/field lines; anchored to the ground, never moves with a player or the camera, in frame from the setup through the explanation.
- **Single variable:** Only what Ball handler (middle lane) (O1) does changes; camera, scale, start, every other actor's path and speed are identical until +0 s into the play.
- **Visible stake (the larva):** the question in the headline stays open until the B freeze.

| Panel | Drawing (positions, direction of movement) | VO EN |
|---|---|---|
| 1. The question | Start state. O1 (Ball handler (middle lane)) at (40,50); O2 (Wing (left lane)) at (38,40); O3 (Wing (right lane)) at (38,60). Headline on screen from frame 0. | Three on two, and they still can't score. Why? |
| 2. The obstacle (same side, same framing) | A, frozen on the error: O1 (Ball handler (middle lane)) at (66,50); O2 (Wing (left lane)) at (70,44); O3 (Wing (right lane)) at (70,56). Movement: O1 dribble push → (66,50); O2 run near ball → (70,44); O3 run near ball → (70,56); X1 stop ball → (76,47). | Everyone runs close to the ball. Two defenders can stop all three. |
| 3. The proof | B, frozen on the answer: O1 (Ball handler (middle lane)) at (68,50); O2 (Wing (left lane)) at (78,12); O3 (Wing (right lane)) at (78,88). Movement: O1 dribble push middle → (68,50); O2 sprint wide lane → (78,12); O3 sprint wide lane → (78,88); X1 stop ball → (74,50). | Now the wings sprint wide. One defender has to stop the ball, and the other can't guard both wings. |

**Sources:** [Breakthrough Basketball — Fastbreak lanes](https://www.breakthroughbasketball.com/playcreator/view.asp?ID=43&type=play); [Elite Hoops — Youth three-lane break](https://elitehoopsapp.com/plays/transition/transition-youth-three-lane-break)
  
**Simplifications:** Freeze on the catch before the layup; no score shown.
  
**Hardest shot:** S5 B · Fill the lanes: the contact frame and the plant foot (no gap between foot and ball, no sliding). See the 4-second rehearsal in `handoff.md`.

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
- fixed_reference_ground_mark ((40,50), 03.50–07.00)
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
- fixed_reference_ground_mark ((40,50), 07.00–13.50)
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
- fixed_reference_ground_mark ((40,50), 13.50–15.50)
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
- pass_line_solid_white (O1->O3, 17.80–23.00)
- label_chip_green_check (O3, 17.80–23.00) → EN: **OPEN LANE**
- fixed_reference_ground_mark ((40,50), 15.50–23.00)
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
- fixed_reference_ground_mark ((40,50), 23.00–29.00)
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

## Per-shot notes (gaze, motion, sound, cut)

| Shot | Dur | Framing | Gaze starts → ends | What moves | What stays fixed | Sound | Why we cut |
|---|---|---|---|---|---|---|---|
| S1 | 3.5 s | overhead_tilted, OPEN TIGHT: frame 0-1.2 s close-up on the key duel (players fill ~35-4 | O1 → O1 | nothing (still) | ground mark + lines; whole frame (still) | gym ambience; short riser 0.3 s | The question is on screen; cut to the setup so the viewer sees what is at stake. |
| S2 | 3.5 s | overhead_tilted, static | O1 → O1 | nothing (still) | ground mark + lines; whole frame (still) | VO + ambience | The setup is known; cut to option A to show the obstacle. |
| S3 | 6.5 s | overhead_tilted, static | O1 → X2 | O1, O2, O3, X1, X2 | ground mark + lines; freeze at the end | freeze click + short negative tone | A ends frozen on the error; the open question is 'what if...?', so rewind. |
| S4 | 2.0 s | overhead_tilted, ease back to the setup framing | O1 → O1 | nothing (still) | ground mark + lines; whole frame (still) | rewind whoosh (original/licensed) | Back on the identical start, so only the variable can explain the difference. |
| S5 | 7.5 s | overhead_tilted, static | O1 → O3 | O1, O2, O3, X1, X2 | ground mark + lines; freeze at the end | pass; freeze click | B ends frozen on the answer; cut to explain why while the image stays. |
| S6 | 6.0 s | overhead_tilted, slow 6-degree orbit | X2 → X2 | nothing (still) | ground mark + lines; whole frame (still) | freeze click + ambience ducks -12 dB | The 'why' is answered; cut to the rule. |
| S7 | 8.5 s | overhead_tilted, static; frozen pitch blurred behind 80% dark overlay | O3 → O3 | nothing (still) | ground mark + lines; whole frame (still) | soft UI tick per rule line | End: rule + follow card. |

Cuts: overlap the last frame of a shot with the first of the next and match the centre and size of the focus (rule 10). In a zoom the focus does not move on screen.
