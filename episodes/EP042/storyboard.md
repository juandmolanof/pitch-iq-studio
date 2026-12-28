# EP042 — Doubles: Down the Middle · storyboard.md

## Three panels (docs/TECNICA_VISUAL.md)

Designed from panel 3 backwards. Panel 3 must answer panel 1: on the last image the viewer can point at the answer. Juan's script approval covers these panels; no production without it.

- **Drawable answer:** He hits down the middle between both opponents: no angle to play, and a moment of 'yours or mine?'.
- **Fixed reference (the ladder):** White ground mark at A1's starting spot (10,40) plus the court/field lines; anchored to the ground, never moves with a player or the camera, in frame from the setup through the explanation.
- **Single variable:** Only what Our baseliner (A1) does changes; camera, scale, start, every other actor's path and speed are identical until +1.3 s into the play.
- **Visible stake (the larva):** the question in the headline stays open until the B freeze.

| Panel | Drawing (positions, direction of movement) | VO EN |
|---|---|---|
| 1. The question | Start state. A1 (Our baseliner) at (10,40); B1 (Opponent baseliner) at (89,64); B2 (Opponent net player) at (62,38). Headline on screen from frame 0. | Two players, one ball. Who takes it? |
| 2. The obstacle (same side, same framing) | A, frozen on the error: A1 (Our baseliner) at (12,38); B1 (Opponent baseliner) at (86,84); B2 (Opponent net player) at (62,38). Movement: B1 groundstroke → (14,36); A1 set up → (12,38); A1 groundstroke → (84,84); B1 pulled wide → (86,84). | He goes for the alley. The ball pulls their player wide, and gives him a sharp angle back. |
| 3. The proof | B, frozen on the answer: A1 (Our baseliner) at (12,38); B1 (Opponent baseliner) at (84,55); B2 (Opponent net player) at (66,46). Movement: B1 groundstroke → (14,36); A1 set up → (12,38); A1 groundstroke → (80,50); B1 hesitate → (84,55). | Now he hits it down the middle, between both. No angle, and a question: yours or mine? |

**Sources:** [The Tennis Garage — Basic doubles strategies: take control of the net](https://thetennisgarage.com/blogs/news/basic-doubles-strategies-take-control-of-the-net)
  
**Simplifications:** No point outcome shown; freeze on the hesitation.
  
**Hardest shot:** S5 B · Down the middle: the contact frame and the plant foot (no gap between foot and ball, no sliding). See the 4-second rehearsal in `handoff.md`.

One master timeline (EN only). Source of truth: `production.json` (this file is generated from it).

**Coordinates:** normalized 0-100; units: normalized 0-100 over a window around a full tennis court; x: 0 = 3.5 m behind player A's baseline, 100 = 3.5 m behind player B's baseline. A's baseline x 11.37, net x 50, B's baseline x 88.63; service lines x 32.6 / 67.4; y: 0 = 2 m outside A's left doubles sideline, 100 = 2 m outside the right one (as seen by A). Singles sidelines y 22.5 / 77.5, centre line y 50; court: singles 23.77 x 8.23 m (ITF)

```json
{
 "units": "normalized 0-100 over a window around a full tennis court",
 "x": "0 = 3.5 m behind player A's baseline, 100 = 3.5 m behind player B's baseline. A's baseline x 11.37, net x 50, B's baseline x 88.63; service lines x 32.6 / 67.4",
 "y": "0 = 2 m outside A's left doubles sideline, 100 = 2 m outside the right one (as seen by A). Singles sidelines y 22.5 / 77.5, centre line y 50",
 "size_m": {
  "x": 30.77,
  "y": 14.97
 },
 "court": "singles 23.77 x 8.23 m (ITF)"
}
```

## Teams and actors (initial position)

| ID | Team | ROLE EN | x | y |
|---|---|---|---|---|
| A1 | PA | Our baseliner | 10 | 40 |
| A2 | PA | Our net player | 38 | 62 |
| B1 | PB | Opponent baseliner | 89 | 64 |
| B2 | PB | Opponent net player | 62 | 38 |

Teams: PA = Player A / our side (blue) (#2F6BFF); PB = Player B / opponent (orange) (#FF7A1A)
Initial state: {"ball_holder": "B1", "ball_position": {"x": 88.5, "y": 64, "z_m": 1.0}, "positions": "players[].initial_position"}

## S1 · Hook: who takes it? · 00.00–03.50 s

**Camera:** behind_baseline_high, target (50,50), FOV 54°, OPEN TIGHT: frame 0-1.2 s close-up on the key duel (players fill ~35-40% of frame height, ball visible), then pull out to the tactical framing by 2.0 s; then slow push-in 5%.

**Initial state (key actors):** ball holder B1; A1 (10,40); B1 (89,64); B2 (62,38); ball {'x': 88.5, 'y': 64, 'z_m': 1.0}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 00.20 | highlight | B1 | — | — | 3.3 |  |
| 00.20 | highlight | B2 | — | — | 3.3 |  |

**Overlays:**
- hook_headline_xl (screen, 00.00–02.50) → EN: **WHO TAKES IT?
down the middle**
- label_chip_question (screen, 00.60–03.50) → EN: **WHO?**
- section_chip_top_left_2 (screen, 00.00–03.50) → EN: **WHO?**
- brand_chip_top_left (screen, 00.00–03.50) → EN: **SPORT IQ · DOUBLES**

**VO EN:** Two players, one ball. Who takes it?  

**Transition:** cut.  **Audio/SFX:** 0.0 s court ambience; 3.2 s short riser 0.3 s

## S2 · Setup: doubles · 03.50–07.00 s

**Camera:** behind_baseline_high, target (50,50), FOV 54°, static.

**Initial state (key actors):** ball holder B1; A1 (10,40); B1 (89,64); B2 (62,38); ball {'x': 89, 'y': 64, 'z_m': 1.0}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 03.80 | highlight | A1 | — | — | 3.0 |  |

**Overlays:**
- label_chip_white (screen, 03.80–07.00) → EN: **1 UP · 1 BACK**
- fixed_reference_ground_mark ((10,40), 03.50–07.00)
- section_chip_top_left_2 (screen, 03.50–07.00) → EN: **THE SETUP**
- brand_chip_top_left (screen, 03.50–07.00) → EN: **SPORT IQ · DOUBLES**

**VO EN:** Doubles. One back, one up, on each side.  

**Transition:** cut.  **Audio/SFX:** —

## S3 · A · Wide · 07.00–14.00 s

**Camera:** behind_baseline_high, target (50,50), FOV 54°, static.

**Initial state (key actors):** ball holder B1; A1 (10,40); B1 (89,64); B2 (62,38); ball {'x': 89, 'y': 64, 'z_m': 1.0}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 07.30 | groundstroke | B1 | — | (89,64) → (14,36) | 1.0 |  |
| 07.40 | set_up | A1 | — | (10,40) → (12,38) | 0.6 |  |
| 08.30 | groundstroke | A1 | — | (14,36) → (84,84) | 1.0 |  |
| 08.40 | pulled_wide | B1 | — | (89,64) → (86,84) | 0.9 |  |
| 09.40 | freeze_frame | None | — | — | 4.6 | B1 wide with a sharp angle open. |

**Overlays:**
- angle_wedge_red (from (86,84), 09.40–14.00) → EN: **HIS ANGLE**
- red_x_icon_and_ring (B1, 09.40–14.00) → EN: **ANGLE GIVEN**
- fixed_reference_ground_mark ((10,40), 07.00–14.00)
- section_chip_top_left_2 (screen, 07.00–14.00) → EN: **A · WIDE**
- brand_chip_top_left (screen, 07.00–14.00) → EN: **SPORT IQ · DOUBLES**

**VO EN:** He goes for the alley. The ball pulls their player wide, and gives him a sharp angle back.  

**Transition:** rewind_effect.  **Audio/SFX:** 7.3 s racquet hit; 8.3 s racquet hit; 9.4 s freeze click + short negative tone

## S4 · Reset: same start · 14.00–16.00 s

**Camera:** behind_baseline_high, target (50,50), FOV 54°, ease back to the setup framing.

**Initial state (key actors):** ball holder None; A1 (12,38); B1 (86,84); B2 (62,38); ball {'x': 84, 'y': 84, 'z_m': 0.11}

**Rewind restore:** ends exactly on `restore_state_at_end` (master time 0.0 s).

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 14.00 | rewind | None | — | — | 2.0 | Reverse the previous motion at ~4x with rewind treatment (desaturate 40%, chevrons) and end EXACTLY on restore_state_at_end (state at master time 0.0 s). |

**Overlays:**
- rewind_chevrons_center (screen, 14.00–16.00) → EN: **SAME START**
- fixed_reference_ground_mark ((10,40), 14.00–16.00)
- section_chip_top_left_2 (screen, 14.00–16.00) → EN: **RESET**
- brand_chip_top_left (screen, 14.00–16.00) → EN: **SPORT IQ · DOUBLES**

**VO EN:** Same start.  

**Transition:** cut.  **Audio/SFX:** 14.0 s rewind whoosh (original/licensed)

## S5 · B · Down the middle · 16.00–23.50 s

**Camera:** behind_baseline_high, target (50,50), FOV 54°, static.

**Initial state (key actors):** ball holder B1; A1 (10,40); B1 (89,64); B2 (62,38); ball {'x': 88.5, 'y': 64, 'z_m': 1.0}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 16.30 | groundstroke | B1 | — | (89,64) → (14,36) | 1.0 |  |
| 16.40 | set_up | A1 | — | (10,40) → (12,38) | 0.6 |  |
| 17.30 | groundstroke | A1 | — | (14,36) → (80,50) | 1.0 |  |
| 17.40 | hesitate | B1 | — | (89,64) → (84,55) | 0.7 |  |
| 17.40 | hesitate | B2 | — | (62,38) → (66,46) | 0.7 |  |
| 18.30 | freeze_frame | None | — | — | 5.2 | B1 and B2 both hesitate. |

**Overlays:**
- shot_line_white (A1->(80,50), 18.30–23.50)
- label_chip_question ((78,50), 18.30–23.50) → EN: **YOURS OR MINE?**
- label_chip_green_check (A1, 18.30–23.50) → EN: **NO ANGLE**
- fixed_reference_ground_mark ((10,40), 16.00–23.50)
- section_chip_top_left_2 (screen, 16.00–23.50) → EN: **B · THE MIDDLE**
- brand_chip_top_left (screen, 16.00–23.50) → EN: **SPORT IQ · DOUBLES**

**VO EN:** Now he hits it down the middle, between both. No angle, and a question: yours or mine?  

**Transition:** flash_to_freeze.  **Audio/SFX:** 16.3 s racquet hit; 17.3 s racquet hit; 18.3 s freeze click

## S6 · Why: the middle asks a question · 23.50–29.50 s

**Camera:** behind_baseline_high, target (50,50), FOV 54°, slow 6-degree orbit.

**Initial state (key actors):** ball holder None; A1 (12,38); B1 (84.71,56.29); B2 (65.43,44.86); ball {'x': 60.2, 'y': 45.8, 'z_m': 0.11}. Freeze of master time 18.0 s.

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 23.70 | highlight | B1 | — | — | 5.5 |  |
| 23.70 | highlight | B2 | — | — | 5.5 |  |

**Overlays:**
- ground_zone_green_translucent (polygon:(66,42)(90,42)(90,58)(66,58), 23.70–29.50) → EN: **THE MIDDLE**
- fixed_reference_ground_mark ((10,40), 23.50–29.50)
- section_chip_top_left_2 (screen, 23.50–29.50) → EN: **WHY**
- brand_chip_top_left (screen, 23.50–29.50) → EN: **SPORT IQ · DOUBLES**

**VO EN:** From the middle there's no angle back. And two players have to decide in a split second.  

**Transition:** dark_dissolve_0.4s.  **Audio/SFX:** 23.5 s freeze click + ambience ducks -12 dB

## S7 · Rule card + CTA · 29.50–38.00 s

**Camera:** behind_baseline_high, target (50,50), FOV 54°, static; frozen pitch blurred behind 80% dark overlay.

**Initial state (key actors):** ball holder None; A1 (12,38); B1 (84,55); B2 (66,46); ball {'x': 80, 'y': 50, 'z_m': 0.11}. Freeze of master time 23.5 s.

**Overlays:**
- title_card (screen, 29.60–38.00) → EN: **DOWN THE MIDDLE**
- rule_line_1 (screen, 30.00–38.00) → EN: **No angle for them**
- rule_line_2 (screen, 30.80–38.00) → EN: **Make them decide**
- cta_chip (screen, 32.30–34.50) → EN: **In doubles, who takes the middle ball?**
- follow_cta_card (screen, 34.50–38.00) → EN: **FOLLOW · NEW PLAY TUE · THU · SAT**
- section_chip_top_left_2 (screen, 29.50–38.00) → EN: **KEY PRINCIPLE**
- brand_chip_top_left (screen, 29.50–38.00) → EN: **SPORT IQ · DOUBLES**

**VO EN:** In doubles, go down the middle. Who takes that ball on your team? Follow for a new play every Tuesday, Thursday and Saturday.  

**Transition:** end.  **Audio/SFX:** 30.0 s soft UI tick per rule line

## Risks per scene

- **S4:** Must end in the exact S2 state.

## Per-shot notes (gaze, motion, sound, cut)

| Shot | Dur | Framing | Gaze starts → ends | What moves | What stays fixed | Sound | Why we cut |
|---|---|---|---|---|---|---|---|
| S1 | 3.5 s | behind_baseline_high, OPEN TIGHT: frame 0-1.2 s close-up on the key duel (players fill ~35-4 | B1 → B1 | nothing (still) | ground mark + lines; whole frame (still) | court ambience; short riser 0.3 s | The question is on screen; cut to the setup so the viewer sees what is at stake. |
| S2 | 3.5 s | behind_baseline_high, static | A1 → A1 | nothing (still) | ground mark + lines; whole frame (still) | VO + ambience | The setup is known; cut to option A to show the obstacle. |
| S3 | 7.0 s | behind_baseline_high, static | B1 → B1 | A1, B1 | ground mark + lines; freeze at the end | racquet hit; racquet hit; freeze click + short negative tone | A ends frozen on the error; the open question is 'what if...?', so rewind. |
| S4 | 2.0 s | behind_baseline_high, ease back to the setup framing | centre → centre | nothing (still) | ground mark + lines; whole frame (still) | rewind whoosh (original/licensed) | Back on the identical start, so only the variable can explain the difference. |
| S5 | 7.5 s | behind_baseline_high, static | B1 → B2 | A1, B1, B2 | ground mark + lines; freeze at the end | racquet hit; racquet hit; freeze click | B ends frozen on the answer; cut to explain why while the image stays. |
| S6 | 6.0 s | behind_baseline_high, slow 6-degree orbit | B1 → B1 | nothing (still) | ground mark + lines; whole frame (still) | freeze click + ambience ducks -12 dB | The 'why' is answered; cut to the rule. |
| S7 | 8.5 s | behind_baseline_high, static; frozen pitch blurred behind 80% dark overlay | centre → centre | nothing (still) | ground mark + lines; whole frame (still) | soft UI tick per rule line | End: rule + follow card. |

Cuts: overlap the last frame of a shot with the first of the next and match the centre and size of the focus (rule 10). In a zoom the focus does not move on screen.
