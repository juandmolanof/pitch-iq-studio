# EP036 — Beat Cover 2: Drop It in the Hole · storyboard.md

## Three panels (docs/TECNICA_VISUAL.md)

Designed from panel 3 backwards. Panel 3 must answer panel 1: on the last image the viewer can point at the answer. Juan's script approval covers these panels; no production without it.

- **Drawable answer:** The receiver releases outside and settles in the hole between the corner (sitting in the flat) and the safety (deep half); the ball is dropped in over the corner before the safety arrives.
- **Fixed reference (the ladder):** White ground mark at O1's starting spot (24,50) plus the court/field lines; anchored to the ground, never moves with a player or the camera, in frame from the setup through the explanation.
- **Single variable:** Only what Wide receiver right (THE HOLE) (O9) does changes; camera, scale, start, every other actor's path and speed are identical until +0.4 s into the play.
- **Visible stake (the larva):** the question in the headline stays open until the B freeze.

| Panel | Drawing (positions, direction of movement) | VO EN |
|---|---|---|
| 1. The question | Start state. O1 (Quarterback (shotgun)) at (24,50); O9 (Wide receiver right (THE HOLE)) at (30,90); D7 (Cornerback right (FLAT)) at (33,88). Headline on screen from frame 0. | Two deep safeties. So where's the open space? |
| 2. The obstacle (same side, same framing) | A, frozen on the error: O1 (Quarterback (shotgun)) at (20,50); O9 (Wide receiver right (THE HOLE)) at (76,92); D7 (Cornerback right (FLAT)) at (38,90). Movement: O5 snap → (23.33,50); O1 dropback → (20,50); O9 go route → (76,92); D7 sit in flat → (38,90). | He throws deep down the sideline. The safety is already there. |
| 3. The proof | B, frozen on the answer: O1 (Quarterback (shotgun)) at (20,50); O9 (Wide receiver right (THE HOLE)) at (58,93); D7 (Cornerback right (FLAT)) at (38,90). Movement: O5 snap → (23.33,50); O1 dropback → (20,50); O9 hole shot → (58,93); D7 sit in flat → (38,90). | Now he settles behind the corner, in front of the safety. The ball drops in over the corner. |

**Sources:** [CoachYouths — Cover 2 (library)](https://www.footballplaybookdesigner.com/library/article/cover-2)
  
**Simplifications:** Show zones as simple shading; no interception or touchdown shown. Linemen pass protect behind the line of scrimmage.
  
**Hardest shot:** S5 B · The hole: the contact frame and the plant foot (no gap between foot and ball, no sliding). See the 4-second rehearsal in `handoff.md`.

One master timeline (EN only). Source of truth: `production.json` (this file is generated from it).

**Coordinates:** normalized 0-100; units: normalized 0-100 over a 50-yard window of the field; x: 0 = 15 yd behind the line of scrimmage, 100 = 35 yd beyond it; the offense attacks +x; LOS at x = 30; 1 yd = 2 x-units; y: 0 = left sideline, 100 = right sideline, as seen by the offense (field width 53.33 yd; 1 yd = 1.875 y-units); hashes: college/NFL-style hashes drawn generically at y 43.3 / 56.7 (NFL hash width 18.5 ft)

```json
{
 "units": "normalized 0-100 over a 50-yard window of the field",
 "x": "0 = 15 yd behind the line of scrimmage, 100 = 35 yd beyond it; the offense attacks +x; LOS at x = 30; 1 yd = 2 x-units",
 "y": "0 = left sideline, 100 = right sideline, as seen by the offense (field width 53.33 yd; 1 yd = 1.875 y-units)",
 "size_m": {
  "x": 45.72,
  "y": 48.77
 },
 "hashes": "college/NFL-style hashes drawn generically at y 43.3 / 56.7 (NFL hash width 18.5 ft)"
}
```

## Teams and actors (initial position)

| ID | Team | ROLE EN | x | y |
|---|---|---|---|---|
| O1 | O | Quarterback (shotgun) | 24 | 50 |
| O2 | O | Running back | 24 | 58 |
| O3 | O | Left tackle | 29 | 42 |
| O4 | O | Left guard | 29 | 46 |
| O5 | O | Center | 29 | 50 |
| O6 | O | Right guard | 29 | 54 |
| O7 | O | Right tackle | 29 | 58 |
| O8 | O | Wide receiver left | 30 | 10 |
| O9 | O | Wide receiver right (THE HOLE) | 30 | 90 |
| O10 | O | Tight end | 29 | 63 |
| O11 | O | Slot left | 29.5 | 25 |
| D1 | D | Defensive end | 31.5 | 40 |
| D2 | D | Defensive tackle | 31.5 | 47 |
| D3 | D | Defensive tackle | 31.5 | 53 |
| D4 | D | Defensive end | 31.5 | 61 |
| D5 | D | Linebacker | 39 | 44 |
| D6 | D | Linebacker | 39 | 60 |
| D7 | D | Cornerback right (FLAT) | 33 | 88 |
| D8 | D | Cornerback left (FLAT) | 33 | 12 |
| D9 | D | Safety right (DEEP HALF) | 56 | 72 |
| D10 | D | Safety left (DEEP HALF) | 56 | 28 |

Teams: O = Offense (#2F6BFF); D = Defense (#FF7A1A)
Initial state: {"ball_holder": "O5", "ball_position": {"x": 29.5, "y": 50, "z_m": 1.0}, "positions": "players[].initial_position"}

## S1 · Hook: two deep · 00.00–03.50 s

**Camera:** all22_high, target (42,70), FOV 56°, OPEN TIGHT: frame 0-1.2 s close-up on the key duel (players fill ~35-40% of frame height, ball visible), then pull out to the tactical framing by 2.0 s; then slow push-in 5%.

**Initial state (key actors):** ball holder O5; O1 (24,50); O9 (30,90); D7 (33,88); D9 (56,72); ball {'x': 29.5, 'y': 50, 'z_m': 1.0}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 00.20 | highlight | D9 | — | — | 3.3 |  |

**Overlays:**
- hook_headline_xl (screen, 00.00–02.50) → EN: **2 DEEP?
find the hole**
- label_chip_question (screen, 00.60–03.50) → EN: **OPEN?**
- section_chip_top_left_2 (screen, 00.00–03.50) → EN: **WHERE?**
- brand_chip_top_left (screen, 00.00–03.50) → EN: **SPORT IQ · COVER 2**

**VO EN:** Two deep safeties. So where's the open space?  

**Transition:** cut.  **Audio/SFX:** 0.0 s stadium ambience; 3.2 s short riser 0.3 s

## S2 · Setup: Cover 2 · 03.50–07.50 s

**Camera:** all22_high, target (42,70), FOV 56°, static.

**Initial state (key actors):** ball holder O5; O1 (24,50); O9 (30,90); D7 (33,88); D9 (56,72); ball {'x': 29, 'y': 50, 'z_m': 1.0}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 03.80 | highlight | D7 | — | — | 3.5 |  |

**Overlays:**
- zone_shade_orange_light (D7 zone, 03.80–07.50) → EN: **FLAT**
- zone_shade_orange (D9 zone, 04.40–07.50) → EN: **DEEP HALF**
- fixed_reference_ground_mark ((24,50), 03.50–07.50)
- section_chip_top_left_2 (screen, 03.50–07.50) → EN: **THE SETUP**
- brand_chip_top_left (screen, 03.50–07.50) → EN: **SPORT IQ · COVER 2**

**VO EN:** Cover two: corners sit short, each safety takes a deep half.  

**Transition:** cut.  **Audio/SFX:** —

## S3 · A · Deep down the sideline · 07.50–14.00 s

**Camera:** all22_high, target (42,70), FOV 56°, static.

**Initial state (key actors):** ball holder O5; O1 (24,50); O9 (30,90); D7 (33,88); D9 (56,72); ball {'x': 29, 'y': 50, 'z_m': 1.0}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 07.70 | snap | O5 | O1 | (29,50) → (23.33,50.0) | 0.3 |  |
| 07.90 | dropback | O1 | — | (24,50) → (20,50) | 0.6 |  |
| 07.90 | go_route | O9 | — | (30,90) → (76,92) | 2.4 |  |
| 07.90 | sit_in_flat | D7 | — | (33,88) → (38,90) | 0.8 |  |
| 07.90 | deep_half | D9 | — | (56,72) → (74,88) | 2.4 |  |
| 09.10 | throw | O1 | — | (20,50) → (76,92) | 1.3 |  |
| 09.70 | freeze_frame | None | — | — | 4.3 | Ball in the air, safety arriving. No interception. |

**Overlays:**
- pass_arc_white (O1->(76,92), 09.70–14.00)
- red_x_icon_and_ring (D9, 09.70–14.00) → EN: **SAFETY'S BALL**
- fixed_reference_ground_mark ((24,50), 07.50–14.00)
- section_chip_top_left_2 (screen, 07.50–14.00) → EN: **A · DEEP**
- brand_chip_top_left (screen, 07.50–14.00) → EN: **SPORT IQ · COVER 2**

**VO EN:** He throws deep down the sideline. The safety is already there.  

**Transition:** rewind_effect.  **Audio/SFX:** 7.7 s snap; 9.1 s throw; 9.7 s freeze click + short negative tone

## S4 · Reset: same start · 14.00–16.00 s

**Camera:** all22_high, target (42,70), FOV 56°, ease back to the setup framing.

**Initial state (key actors):** ball holder None; O1 (20,50); O9 (76,92); D7 (38,90); D9 (74,88); ball {'x': 76, 'y': 92, 'z_m': 0.11}

**Rewind restore:** ends exactly on `restore_state_at_end` (master time 0.0 s).

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 14.00 | rewind | None | — | — | 2.0 | Reverse the previous motion at ~4x with rewind treatment (desaturate 40%, chevrons) and end EXACTLY on restore_state_at_end (state at master time 0.0 s). |

**Overlays:**
- rewind_chevrons_center (screen, 14.00–16.00) → EN: **SAME START**
- fixed_reference_ground_mark ((24,50), 14.00–16.00)
- section_chip_top_left_2 (screen, 14.00–16.00) → EN: **RESET**
- brand_chip_top_left (screen, 14.00–16.00) → EN: **SPORT IQ · COVER 2**

**VO EN:** Same start.  

**Transition:** cut.  **Audio/SFX:** 14.0 s rewind whoosh (original/licensed)

## S5 · B · The hole · 16.00–24.00 s

**Camera:** all22_high, target (42,70), FOV 56°, static.

**Initial state (key actors):** ball holder O5; O1 (24,50); O9 (30,90); D7 (33,88); D9 (56,72); ball {'x': 29.5, 'y': 50, 'z_m': 1.0}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 16.20 | snap | O5 | O1 | (29,50) → (23.33,50.0) | 0.3 |  |
| 16.40 | dropback | O1 | — | (24,50) → (20,50) | 0.6 |  |
| 16.40 | hole_shot | O9 | — | (30,90) → (58,93) | 1.6 |  |
| 16.40 | sit_in_flat | D7 | — | (33,88) → (38,90) | 0.8 |  |
| 16.60 | widen_late | D9 | — | (56,72) → (62,82) | 1.4 |  |
| 17.00 | throw | O1 | O9 | (20,50) → (58,93) | 1.0 |  |
| 18.10 | freeze_frame | None | — | — | 5.9 | Freeze on the catch, no tackle or touchdown. |

**Overlays:**
- zone_shade_green (polygon:(48,84)(64,84)(64,98)(48,98), 16.40–24.00) → EN: **THE HOLE**
- pass_arc_white (O1->O9, 18.10–24.00)
- label_chip_green_check (O9, 18.10–24.00) → EN: **IN THE HOLE**
- fixed_reference_ground_mark ((24,50), 16.00–24.00)
- section_chip_top_left_2 (screen, 16.00–24.00) → EN: **B · THE HOLE**
- brand_chip_top_left (screen, 16.00–24.00) → EN: **SPORT IQ · COVER 2**

**VO EN:** Now he settles behind the corner, in front of the safety. The ball drops in over the corner.  

**Transition:** flash_to_freeze.  **Audio/SFX:** 16.2 s snap; 17.0 s throw; 18.1 s catch + freeze click

## S6 · Why: between two jobs · 24.00–30.00 s

**Camera:** all22_high, target (42,70), FOV 56°, slow 6-degree orbit.

**Initial state (key actors):** ball holder None; O1 (20,50); O9 (40.5,91.12); D7 (36.75,89.5); D9 (57.71,74.86); ball {'x': 20.0, 'y': 50.0, 'z_m': 0.11}. Freeze of master time 17.0 s.

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 24.20 | highlight | D7 | — | — | 2.5 |  |
| 26.00 | highlight | D9 | — | — | 3.5 |  |

**Overlays:**
- zone_shade_orange_light (D7 zone, 24.20–30.00) → EN: **SHORT**
- zone_shade_orange (D9 zone, 24.80–30.00) → EN: **DEEP**
- zone_shade_green (polygon:(48,84)(64,84)(64,98)(48,98), 25.60–30.00) → EN: **NOBODY'S**
- fixed_reference_ground_mark ((24,50), 24.00–30.00)
- section_chip_top_left_2 (screen, 24.00–30.00) → EN: **WHY**
- brand_chip_top_left (screen, 24.00–30.00) → EN: **SPORT IQ · COVER 2**

**VO EN:** The corner stays short, the safety stays deep. The space between them belongs to nobody.  

**Transition:** dark_dissolve_0.4s.  **Audio/SFX:** 24.0 s freeze click + ambience ducks -12 dB

## S7 · Rule card + CTA · 30.00–38.50 s

**Camera:** all22_high, target (42,70), FOV 56°, static; frozen pitch blurred behind 80% dark overlay.

**Initial state (key actors):** ball holder O9; O1 (20,50); O9 (58,93); D7 (38,90); D9 (62,82); ball {'x': 58, 'y': 93, 'z_m': 1.0}. Freeze of master time 24.0 s.

**Overlays:**
- title_card (screen, 30.10–38.50) → EN: **BEAT COVER 2**
- rule_line_1 (screen, 30.50–38.50) → EN: **Over the corner**
- rule_line_2 (screen, 31.30–38.50) → EN: **In front of the safety**
- cta_chip (screen, 32.80–35.00) → EN: **Could you spot the hole before the snap?**
- follow_cta_card (screen, 35.00–38.50) → EN: **FOLLOW · NEW PLAY TUE · THU · SAT**
- section_chip_top_left_2 (screen, 30.00–38.50) → EN: **KEY PRINCIPLE**
- brand_chip_top_left (screen, 30.00–38.50) → EN: **SPORT IQ · COVER 2**

**VO EN:** Over the corner, in front of the safety. Could you spot the hole? Follow for a new play every Tuesday, Thursday and Saturday.  

**Transition:** end.  **Audio/SFX:** 30.5 s soft UI tick per rule line

## Risks per scene

- **S4:** Must end in the exact S2 state.

## Per-shot notes (gaze, motion, sound, cut)

| Shot | Dur | Framing | Gaze starts → ends | What moves | What stays fixed | Sound | Why we cut |
|---|---|---|---|---|---|---|---|
| S1 | 3.5 s | all22_high, OPEN TIGHT: frame 0-1.2 s close-up on the key duel (players fill ~35-4 | D9 → D9 | nothing (still) | ground mark + lines; whole frame (still) | stadium ambience; short riser 0.3 s | The question is on screen; cut to the setup so the viewer sees what is at stake. |
| S2 | 4.0 s | all22_high, static | D7 → D7 | nothing (still) | ground mark + lines; whole frame (still) | VO + ambience | The setup is known; cut to option A to show the obstacle. |
| S3 | 6.5 s | all22_high, static | O5 → O1 | D7, D9, O1, O5, O9 | ground mark + lines; freeze at the end | snap; throw; freeze click + short negative tone | A ends frozen on the error; the open question is 'what if...?', so rewind. |
| S4 | 2.0 s | all22_high, ease back to the setup framing | centre → centre | nothing (still) | ground mark + lines; whole frame (still) | rewind whoosh (original/licensed) | Back on the identical start, so only the variable can explain the difference. |
| S5 | 8.0 s | all22_high, static | O5 → O9 | D7, D9, O1, O5, O9 | ground mark + lines; freeze at the end | snap; throw; catch + freeze click | B ends frozen on the answer; cut to explain why while the image stays. |
| S6 | 6.0 s | all22_high, slow 6-degree orbit | D7 → D7 | nothing (still) | ground mark + lines; whole frame (still) | freeze click + ambience ducks -12 dB | The 'why' is answered; cut to the rule. |
| S7 | 8.5 s | all22_high, static; frozen pitch blurred behind 80% dark overlay | O9 → O9 | nothing (still) | ground mark + lines; whole frame (still) | soft UI tick per rule line | End: rule + follow card. |

Cuts: overlap the last frame of a shot with the first of the next and match the centre and size of the focus (rule 10). In a zoom the focus does not move on screen.
