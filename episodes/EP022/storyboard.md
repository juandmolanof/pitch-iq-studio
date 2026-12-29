# EP022 — Transition Defense: Stop the Ball First · storyboard.md

## Three panels (docs/TECNICA_VISUAL.md)

Designed from panel 3 backwards. Panel 3 must answer panel 1: on the last image the viewer can point at the answer. Juan's script approval covers these panels; no production without it.

- **Drawable answer:** The first defender back sprints to the paint and steps up to stop the ball; the others match up behind him.
- **Fixed reference (the ladder):** White ground mark at X1's starting spot (60,48) plus the court/field lines; anchored to the ground, never moves with a player or the camera, in frame from the setup through the explanation.
- **Single variable:** Only what First defender back (YOU) (X1) does changes; camera, scale, start, every other actor's path and speed are identical until +0 s into the play.
- **Visible stake (the larva):** the question in the headline stays open until the B freeze.

| Panel | Drawing (positions, direction of movement) | VO EN |
|---|---|---|
| 1. The question | Start state. X1 (First defender back (YOU)) at (60,48); O1 (Ball handler) at (40,50). Headline on screen from frame 0. | Everyone found their man. Nobody stopped the ball. |
| 2. The obstacle (same side, same framing) | A, frozen on the error: X1 (First defender back (YOU)) at (74,82); O1 (Ball handler) at (84,50). Movement: O2 run wide lane → (78,14); O3 run wide lane → (76,86); O1 dribble to rim → (84,50); X1 chase own man → (74,82). | Everyone runs to find his own man. The ball goes straight to the rim. |
| 3. The proof | B, frozen on the answer: X1 (First defender back (YOU)) at (78,50); O1 (Ball handler) at (72,50). Movement: O2 run wide lane → (78,14); O3 run wide lane → (76,86); O1 dribble push → (72,50); X1 sprint to paint → (86,50). | Now the first one back sprints to the paint, then steps up to stop the ball. The others match up. |

**Sources:** [BCoach — Basketball defense drills (transition defense: stop the ball)](https://basket.bcoach.app/en/basketball-defense-drills/); [r/BasketballTips — Transition defense](https://www.reddit.com/r/BasketballTips/comments/1murrgq/transition_defense/)
  
**Simplifications:** Freeze before the layup; no score shown. Generic teams.
  
**Hardest shot:** S5 B · Stop the ball: the contact frame and the plant foot (no gap between foot and ball, no sliding). See the 4-second rehearsal in `handoff.md`.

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
| O1 | O | Ball handler | 40 | 50 |
| O2 | O | Wing (left) | 38 | 22 |
| O3 | O | Wing (right) | 36 | 80 |
| X1 | X | First defender back (YOU) | 60 | 48 |
| X2 | X | Defender | 52 | 30 |
| X3 | X | Defender (trailing) | 46 | 68 |

Teams: O = Offense (#2F6BFF); X = Defense (#FF7A1A)
Initial state: {"ball_holder": "O1", "ball_position": {"x": 40.5, "y": 50, "z_m": 1.0}, "positions": "players[].initial_position"}

## S1 · Hook: nobody on the ball · 00.00–03.50 s

**Camera:** overhead_tilted, target (66,50), FOV 60°, OPEN TIGHT: frame 0-1.2 s close-up on the key duel (players fill ~35-40% of frame height, ball visible), then pull out to the tactical framing by 2.0 s; then slow push-in 5%.

**Initial state (key actors):** ball holder O1; X1 (60,48); O1 (40,50); ball {'x': 40.5, 'y': 50, 'z_m': 1.0}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 00.20 | highlight | O1 | — | — | 3.3 |  |

**Overlays:**
- hook_headline_xl (screen, 00.00–02.50) → EN: **NOBODY ON THE BALL
stop it first**
- label_chip_question (O1, 00.60–03.50) → EN: **WHO'S ON THE BALL?**
- section_chip_top_left_2 (screen, 00.00–03.50) → EN: **WHO?**
- brand_chip_top_left (screen, 00.00–03.50) → EN: **SPORT IQ · GET BACK**

**VO EN:** Everyone found their man. Nobody stopped the ball.  

**Transition:** cut.  **Audio/SFX:** 0.0 s gym ambience; 3.2 s short riser 0.3 s

## S2 · Setup: they're running · 03.50–07.00 s

**Camera:** overhead_tilted, target (66,50), FOV 60°, static.

**Initial state (key actors):** ball holder O1; X1 (60,48); O1 (40,50); ball {'x': 40, 'y': 50, 'z_m': 1.0}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 03.80 | highlight | X1 | — | — | 3.0 |  |

**Overlays:**
- arrow_blue (O1, 03.80–07.00) → EN: **PUSH**
- fixed_reference_ground_mark ((60,48), 03.50–07.00)
- section_chip_top_left_2 (screen, 03.50–07.00) → EN: **THE SETUP**
- brand_chip_top_left (screen, 03.50–07.00) → EN: **SPORT IQ · GET BACK**

**VO EN:** You just missed. They're running the other way.  

**Transition:** cut.  **Audio/SFX:** —

## S3 · A · Find your man · 07.00–13.50 s

**Camera:** overhead_tilted, target (66,50), FOV 60°, static.

**Initial state (key actors):** ball holder O1; X1 (60,48); O1 (40,50); ball {'x': 40, 'y': 50, 'z_m': 1.0}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 07.00 | run_wide_lane | O2 | — | (38,22) → (78,14) | 1.8 |  |
| 07.00 | run_wide_lane | O3 | — | (36,80) → (76,86) | 1.8 |  |
| 07.00 | dribble_to_rim | O1 | — | (40,50) → (84,50) | 1.8 |  |
| 07.20 | chase_own_man | X1 | — | (60,48) → (74,82) | 1.4 |  |
| 07.20 | chase_own_man | X2 | — | (52,30) → (72,18) | 1.4 |  |
| 07.30 | trail | X3 | — | (46,68) → (62,60) | 1.4 |  |
| 08.90 | freeze_frame | None | — | — | 4.6 | O1 alone in the lane, before the layup. |

**Overlays:**
- ground_zone_red_translucent (polygon:(78,40)(94,40)(94,60)(78,60), 08.90–13.50) → EN: **OPEN LANE**
- red_x_icon_and_ring (O1, 08.90–13.50) → EN: **NOBODY ON THE BALL**
- fixed_reference_ground_mark ((60,48), 07.00–13.50)
- section_chip_top_left_2 (screen, 07.00–13.50) → EN: **A · YOUR MAN**
- brand_chip_top_left (screen, 07.00–13.50) → EN: **SPORT IQ · GET BACK**

**VO EN:** Everyone runs to find his own man. The ball goes straight to the rim.  

**Transition:** rewind_effect.  **Audio/SFX:** 8.9 s freeze click + short negative tone

## S4 · Reset: same start · 13.50–15.50 s

**Camera:** overhead_tilted, target (66,50), FOV 60°, ease back to the setup framing.

**Initial state (key actors):** ball holder O1; X1 (74,82); O1 (84,50); ball {'x': 84, 'y': 50, 'z_m': 1.0}

**Rewind restore:** ends exactly on `restore_state_at_end` (master time 0.0 s).

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 13.50 | rewind | None | — | — | 2.0 | Reverse the previous motion at ~4x with rewind treatment (desaturate 40%, chevrons) and end EXACTLY on restore_state_at_end (state at master time 0.0 s). |

**Overlays:**
- rewind_chevrons_center (screen, 13.50–15.50) → EN: **SAME START**
- fixed_reference_ground_mark ((60,48), 13.50–15.50)
- section_chip_top_left_2 (screen, 13.50–15.50) → EN: **RESET**
- brand_chip_top_left (screen, 13.50–15.50) → EN: **SPORT IQ · GET BACK**

**VO EN:** Same start.  

**Transition:** cut.  **Audio/SFX:** 13.5 s rewind whoosh (original/licensed)

## S5 · B · Stop the ball · 15.50–23.00 s

**Camera:** overhead_tilted, target (66,50), FOV 60°, static.

**Initial state (key actors):** ball holder O1; X1 (60,48); O1 (40,50); ball {'x': 40.5, 'y': 50, 'z_m': 1.0}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 15.50 | run_wide_lane | O2 | — | (38,22) → (78,14) | 1.8 |  |
| 15.50 | run_wide_lane | O3 | — | (36,80) → (76,86) | 1.8 |  |
| 15.50 | dribble_push | O1 | — | (40,50) → (72,50) | 1.6 |  |
| 15.50 | sprint_to_paint | X1 | — | (60,48) → (86,50) | 1.0 |  |
| 15.70 | match_up | X2 | — | (52,30) → (80,20) | 1.6 |  |
| 15.80 | match_up | X3 | — | (46,68) → (74,80) | 1.6 |  |
| 16.50 | step_up_stop_ball | X1 | — | (86,50) → (78,50) | 0.6 |  |
| 17.30 | freeze_frame | None | — | — | 5.7 | O1 stopped; everyone matched. |

**Overlays:**
- label_chip_green_check (X1, 16.50–23.00) → EN: **BALL STOPPED**
- label_chip_white (screen, 17.30–23.00) → EN: **1 RIM · 2 BALL · 3 MAN**
- fixed_reference_ground_mark ((60,48), 15.50–23.00)
- section_chip_top_left_2 (screen, 15.50–23.00) → EN: **B · STOP IT**
- brand_chip_top_left (screen, 15.50–23.00) → EN: **SPORT IQ · GET BACK**

**VO EN:** Now the first one back sprints to the paint, then steps up to stop the ball. The others match up.  

**Transition:** flash_to_freeze.  **Audio/SFX:** 17.3 s freeze click

## S6 · Why: the order · 23.00–29.00 s

**Camera:** overhead_tilted, target (66,50), FOV 60°, slow 6-degree orbit.

**Initial state (key actors):** ball holder O1; X1 (86,50); O1 (60.0,50.0); ball {'x': 60.0, 'y': 50.0, 'z_m': 1.0}. Freeze of master time 16.5 s.

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 23.20 | highlight | X1 | — | — | 5.5 |  |

**Overlays:**
- label_chip_white (screen, 23.20–29.00) → EN: **RIM → BALL → MAN**
- fixed_reference_ground_mark ((60,48), 23.00–29.00)
- section_chip_top_left_2 (screen, 23.00–29.00) → EN: **WHY**
- brand_chip_top_left (screen, 23.00–29.00) → EN: **SPORT IQ · GET BACK**

**VO EN:** Your man can't score if the ball is already at the rim. Rim, ball, then your man.  

**Transition:** dark_dissolve_0.4s.  **Audio/SFX:** 23.0 s freeze click + ambience ducks -12 dB

## S7 · Rule card + CTA · 29.00–37.50 s

**Camera:** overhead_tilted, target (66,50), FOV 60°, static; frozen pitch blurred behind 80% dark overlay.

**Initial state (key actors):** ball holder O1; X1 (78,50); O1 (72,50); ball {'x': 72, 'y': 50, 'z_m': 1.0}. Freeze of master time 23.0 s.

**Overlays:**
- title_card (screen, 29.10–37.50) → EN: **GET BACK RIGHT**
- rule_line_1 (screen, 29.50–37.50) → EN: **Sprint to the paint**
- rule_line_2 (screen, 30.30–37.50) → EN: **Stop the ball, then match up**
- cta_chip (screen, 31.80–34.00) → EN: **Getting back on defense: find your man or stop the ball?**
- follow_cta_card (screen, 34.00–37.50) → EN: **FOLLOW · NEW PLAY TUE · THU · SAT**
- section_chip_top_left_2 (screen, 29.00–37.50) → EN: **KEY PRINCIPLE**
- brand_chip_top_left (screen, 29.00–37.50) → EN: **SPORT IQ · GET BACK**

**VO EN:** Rim first, ball second, your man third. Which do you do? Follow for a new play every Tuesday, Thursday and Saturday.  

**Transition:** end.  **Audio/SFX:** 29.5 s soft UI tick per rule line

## Risks per scene

- **S4:** Must end in the exact S2 state.

## Per-shot notes (gaze, motion, sound, cut)

| Shot | Dur | Framing | Gaze starts → ends | What moves | What stays fixed | Sound | Why we cut |
|---|---|---|---|---|---|---|---|
| S1 | 3.5 s | overhead_tilted, OPEN TIGHT: frame 0-1.2 s close-up on the key duel (players fill ~35-4 | O1 → O1 | nothing (still) | ground mark + lines; whole frame (still) | gym ambience; short riser 0.3 s | The question is on screen; cut to the setup so the viewer sees what is at stake. |
| S2 | 3.5 s | overhead_tilted, static | X1 → X1 | nothing (still) | ground mark + lines; whole frame (still) | VO + ambience | The setup is known; cut to option A to show the obstacle. |
| S3 | 6.5 s | overhead_tilted, static | O2 → X3 | O1, O2, O3, X1, X2, X3 | ground mark + lines; freeze at the end | freeze click + short negative tone | A ends frozen on the error; the open question is 'what if...?', so rewind. |
| S4 | 2.0 s | overhead_tilted, ease back to the setup framing | O1 → O1 | nothing (still) | ground mark + lines; whole frame (still) | rewind whoosh (original/licensed) | Back on the identical start, so only the variable can explain the difference. |
| S5 | 7.5 s | overhead_tilted, static | O2 → X1 | O1, O2, O3, X1, X2, X3 | ground mark + lines; freeze at the end | freeze click | B ends frozen on the answer; cut to explain why while the image stays. |
| S6 | 6.0 s | overhead_tilted, slow 6-degree orbit | X1 → X1 | nothing (still) | ground mark + lines; whole frame (still) | freeze click + ambience ducks -12 dB | The 'why' is answered; cut to the rule. |
| S7 | 8.5 s | overhead_tilted, static; frozen pitch blurred behind 80% dark overlay | O1 → O1 | nothing (still) | ground mark + lines; whole frame (still) | soft UI tick per rule line | End: rule + follow card. |

Cuts: overlap the last frame of a shot with the first of the next and match the centre and size of the focus (rule 10). In a zoom the focus does not move on screen.
