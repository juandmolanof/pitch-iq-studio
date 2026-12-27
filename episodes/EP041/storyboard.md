# EP041 — Mesh: Why the Receivers Cross So Close · storyboard.md

## Three panels (docs/TECNICA_VISUAL.md)

Designed from panel 3 backwards. Panel 3 must answer panel 1: on the last image the viewer can point at the answer. Juan's script approval covers these panels; no production without it.

- **Drawable answer:** The two receivers cross shoulder to shoulder; a defender chasing his man runs into traffic and his receiver comes out free.
- **Fixed reference (the ladder):** White ground mark at O10's starting spot (29.5,36) plus the court/field lines; anchored to the ground, never moves with a player or the camera, in frame from the setup through the explanation.
- **Single variable:** Only what Receiver (crosser left) (O10) does changes; camera, scale, start, every other actor's path and speed are identical until +0.4 s into the play.
- **Visible stake (the larva):** the question in the headline stays open until the B freeze.

| Panel | Drawing (positions, direction of movement) | VO EN |
|---|---|---|
| 1. The question | Start state. O10 (Receiver (crosser left)) at (29.5,36); O11 (Receiver (crosser right)) at (29.5,64); D10 (Man on O10) at (35,36). Headline on screen from frame 0. | Two receivers almost collide on purpose. Why? |
| 2. The obstacle (same side, same framing) | A, frozen on the error: O10 (Receiver (crosser left)) at (36,58); O11 (Receiver (crosser right)) at (44,40); D10 (Man on O10) at (37,56). Movement: O5 snap → (20,50); O8 go route → (50,10); D7 trail → (49,11); O9 go route → (50,90). | They cross far apart. Each defender just follows his man. Nobody is open. |
| 3. The proof | B, frozen on the answer: O10 (Receiver (crosser left)) at (37,62); O11 (Receiver (crosser right)) at (37.5,38); D10 (Man on O10) at (36,52). Movement: O5 snap → (20,50); O8 go route → (50,10); D7 trail → (49,11); O9 go route → (50,90). | Now they cross shoulder to shoulder. His defender runs into traffic, and the receiver comes out free. |

**Sources:** [Win With The Pass — Mesh concept explained: how to beat man coverage](https://winwiththepass.com/mesh-concept-explained-how-to-beat-man-coverage/); [CoachYouths — Mesh passing concept](https://www.footballplaybookdesigner.com/library/article/mesh)
  
**Simplifications:** Receivers cross each other; they never block a defender (that would be offensive pass interference). Freeze on the catch.
  
**Hardest shot:** S5 B · Cross close: the contact frame and the plant foot (no gap between foot and ball, no sliding). See the 4-second rehearsal in `handoff.md`.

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
| O1 | O | Quarterback (shotgun) | 20 | 50 |
| O2 | O | Running back | 20 | 57 |
| O3 | O | Left tackle | 29 | 42 |
| O4 | O | Left guard | 29 | 46 |
| O5 | O | Center | 29 | 50 |
| O6 | O | Right guard | 29 | 54 |
| O7 | O | Right tackle | 29 | 58 |
| O8 | O | Wide receiver left | 30 | 10 |
| O9 | O | Wide receiver right | 30 | 90 |
| O10 | O | Receiver (crosser left) | 29.5 | 36 |
| O11 | O | Receiver (crosser right) | 29.5 | 64 |
| D1 | D | Defensive end | 31.5 | 40 |
| D2 | D | Defensive tackle | 31.5 | 47 |
| D3 | D | Defensive tackle | 31.5 | 53 |
| D4 | D | Defensive end | 31.5 | 60 |
| D5 | D | Linebacker | 40 | 50 |
| D7 | D | Cornerback on O8 | 36 | 10 |
| D8 | D | Cornerback on O9 | 36 | 90 |
| D10 | D | Man on O10 | 35 | 36 |
| D11 | D | Man on O11 | 35 | 64 |
| D9 | D | Deep safety | 56 | 50 |

Teams: O = Offense (#2F6BFF); D = Defense (#FF7A1A)
Initial state: {"ball_holder": "O5", "ball_position": {"x": 29.5, "y": 50, "z_m": 1.0}, "positions": "players[].initial_position"}

## S1 · Hook: on purpose · 00.00–03.50 s

**Camera:** all22_high, target (34,50), FOV 54°, OPEN TIGHT: frame 0-1.2 s close-up on the key duel (players fill ~35-40% of frame height, ball visible), then pull out to the tactical framing by 2.0 s; then slow push-in 5%.

**Initial state (key actors):** ball holder O5; O10 (29.5,36); O11 (29.5,64); D10 (35,36); ball {'x': 29.5, 'y': 50, 'z_m': 1.0}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 00.20 | highlight | O10 | — | — | 3.3 |  |
| 00.20 | highlight | O11 | — | — | 3.3 |  |

**Overlays:**
- hook_headline_xl (screen, 00.00–02.50) → EN: **ON PURPOSE
the mesh**
- label_chip_question (screen, 00.60–03.50) → EN: **ON PURPOSE?**
- section_chip_top_left_2 (screen, 00.00–03.50) → EN: **WHY?**
- brand_chip_top_left (screen, 00.00–03.50) → EN: **SPORT IQ · MESH**

**VO EN:** Two receivers almost collide on purpose. Why?  

**Transition:** cut.  **Audio/SFX:** 0.0 s stadium ambience; 3.2 s short riser 0.3 s

## S2 · Setup: man coverage · 03.50–07.00 s

**Camera:** all22_high, target (34,50), FOV 54°, static.

**Initial state (key actors):** ball holder O5; O10 (29.5,36); O11 (29.5,64); D10 (35,36); ball {'x': 29, 'y': 50, 'z_m': 1.0}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 03.80 | highlight | D10 | — | — | 3.0 |  |

**Overlays:**
- man_lines_orange_dashed (D10-O10, D11-O11, 03.80–07.00) → EN: **MAN**
- fixed_reference_ground_mark ((29.5,36), 03.50–07.00)
- section_chip_top_left_2 (screen, 03.50–07.00) → EN: **THE SETUP**
- brand_chip_top_left (screen, 03.50–07.00) → EN: **SPORT IQ · MESH**

**VO EN:** Man coverage: every defender follows one receiver.  

**Transition:** cut.  **Audio/SFX:** —

## S3 · A · Far apart · 07.00–13.50 s

**Camera:** all22_high, target (34,50), FOV 54°, static.

**Initial state (key actors):** ball holder O5; O10 (29.5,36); O11 (29.5,64); D10 (35,36); ball {'x': 29, 'y': 50, 'z_m': 1.0}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 07.20 | snap | O5 | O1 | (29,50) → (20,50) | 0.3 |  |
| 07.30 | go_route | O8 | — | (30,10) → (50,10) | 1.2 |  |
| 07.30 | trail | D7 | — | (36,10) → (49,11) | 1.2 |  |
| 07.30 | go_route | O9 | — | (30,90) → (50,90) | 1.2 |  |
| 07.30 | trail | D8 | — | (36,90) → (49,89) | 1.2 |  |
| 07.40 | shallow_cross | O10 | — | (29.5,36) → (36,58) | 1.4 |  |
| 07.40 | trail | D10 | — | (35,36) → (37,56) | 1.4 |  |
| 07.40 | deep_cross | O11 | — | (29.5,64) → (44,40) | 1.6 |  |
| 07.40 | trail | D11 | — | (35,64) → (45,42) | 1.6 |  |
| 07.50 | drop | O1 | — | (20,50) → (18,50) | 0.4 |  |
| 09.00 | freeze_frame | None | — | — | 4.5 | Both crossers covered. |

**Overlays:**
- red_x_icon_and_ring (O10, 09.00–13.50) → EN: **COVERED**
- red_x_icon_and_ring (O11, 09.00–13.50) → EN: **COVERED**
- fixed_reference_ground_mark ((29.5,36), 07.00–13.50)
- section_chip_top_left_2 (screen, 07.00–13.50) → EN: **A · FAR APART**
- brand_chip_top_left (screen, 07.00–13.50) → EN: **SPORT IQ · MESH**

**VO EN:** They cross far apart. Each defender just follows his man. Nobody is open.  

**Transition:** rewind_effect.  **Audio/SFX:** 7.2 s snap; 9.0 s freeze click + short negative tone

## S4 · Reset: same start · 13.50–15.50 s

**Camera:** all22_high, target (34,50), FOV 54°, ease back to the setup framing.

**Initial state (key actors):** ball holder O1; O10 (36,58); O11 (44,40); D10 (37,56); ball {'x': 18, 'y': 50, 'z_m': 1.0}

**Rewind restore:** ends exactly on `restore_state_at_end` (master time 0.0 s).

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 13.50 | rewind | None | — | — | 2.0 | Reverse the previous motion at ~4x with rewind treatment (desaturate 40%, chevrons) and end EXACTLY on restore_state_at_end (state at master time 0.0 s). |

**Overlays:**
- rewind_chevrons_center (screen, 13.50–15.50) → EN: **SAME START**
- fixed_reference_ground_mark ((29.5,36), 13.50–15.50)
- section_chip_top_left_2 (screen, 13.50–15.50) → EN: **RESET**
- brand_chip_top_left (screen, 13.50–15.50) → EN: **SPORT IQ · MESH**

**VO EN:** Same start.  

**Transition:** cut.  **Audio/SFX:** 13.5 s rewind whoosh (original/licensed)

## S5 · B · Cross close · 15.50–23.00 s

**Camera:** all22_high, target (34,50), FOV 54°, static.

**Initial state (key actors):** ball holder O5; O10 (29.5,36); O11 (29.5,64); D10 (35,36); ball {'x': 29.5, 'y': 50, 'z_m': 1.0}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 15.70 | snap | O5 | O1 | (29,50) → (20,50) | 0.3 |  |
| 15.80 | go_route | O8 | — | (30,10) → (50,10) | 1.2 |  |
| 15.80 | trail | D7 | — | (36,10) → (49,11) | 1.2 |  |
| 15.80 | go_route | O9 | — | (30,90) → (50,90) | 1.2 |  |
| 15.80 | trail | D8 | — | (36,90) → (49,89) | 1.2 |  |
| 15.90 | mesh_cross | O10 | — | (29.5,36) → (37,62) | 1.4 |  |
| 15.90 | mesh_cross | O11 | — | (29.5,64) → (37.5,38) | 1.4 |  |
| 15.90 | trail | D10 | — | (35,36) → (36,48) | 1.0 |  |
| 15.90 | trail_over_top | D11 | — | (35,64) → (39,42) | 1.4 |  |
| 16.00 | drop | O1 | — | (20,50) → (18,50) | 0.4 |  |
| 16.90 | caught_in_traffic | D10 | — | (36,48) → (36,52) | 0.6 |  |
| 17.00 | throw | O1 | O10 | (18,50) → (37,62) | 0.5 |  |
| 17.60 | freeze_frame | None | — | — | 5.4 | O10 catches with space. |

**Overlays:**
- label_chip_white ((37,50), 16.40–17.00) → EN: **TRAFFIC**
- pass_line_solid_white (O1->O10, 17.60–23.00)
- label_chip_green_check (O10, 17.60–23.00) → EN: **FREE**
- fixed_reference_ground_mark ((29.5,36), 15.50–23.00)
- section_chip_top_left_2 (screen, 15.50–23.00) → EN: **B · THE MESH**
- brand_chip_top_left (screen, 15.50–23.00) → EN: **SPORT IQ · MESH**

**VO EN:** Now they cross shoulder to shoulder. His defender runs into traffic, and the receiver comes out free.  

**Transition:** flash_to_freeze.  **Audio/SFX:** 15.7 s snap; 17.0 s throw; 17.6 s freeze click

## S6 · Why: traffic · 23.00–29.00 s

**Camera:** all22_high, target (34,50), FOV 54°, slow 6-degree orbit.

**Initial state (key actors):** ball holder O1; O10 (32.71,47.14); O11 (32.93,52.86); D10 (35.6,43.2); ball {'x': 18, 'y': 50, 'z_m': 1.0}. Freeze of master time 16.5 s.

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 23.20 | highlight | D10 | — | — | 5.5 |  |

**Overlays:**
- label_chip_white ((37,50), 23.20–29.00) → EN: **NO BLOCK, JUST A CROSS**
- fixed_reference_ground_mark ((29.5,36), 23.00–29.00)
- section_chip_top_left_2 (screen, 23.00–29.00) → EN: **WHY**
- brand_chip_top_left (screen, 23.00–29.00) → EN: **SPORT IQ · MESH**

**VO EN:** In man coverage he has to follow his man. Make him run through a crowd to do it.  

**Transition:** dark_dissolve_0.4s.  **Audio/SFX:** 23.0 s freeze click + ambience ducks -12 dB

## S7 · Rule card + CTA · 29.00–37.50 s

**Camera:** all22_high, target (34,50), FOV 54°, static; frozen pitch blurred behind 80% dark overlay.

**Initial state (key actors):** ball holder O10; O10 (37,62); O11 (37.5,38); D10 (36,52); ball {'x': 37, 'y': 62, 'z_m': 1.0}. Freeze of master time 23.0 s.

**Overlays:**
- title_card (screen, 29.10–37.50) → EN: **THE MESH**
- rule_line_1 (screen, 29.50–37.50) → EN: **Cross shoulder to shoulder**
- rule_line_2 (screen, 30.30–37.50) → EN: **Never block, just cross**
- cta_chip (screen, 31.80–34.00) → EN: **Seen this on Sundays? Spot the mesh next time 👇**
- follow_cta_card (screen, 34.00–37.50) → EN: **FOLLOW · NEW PLAY TUE · THU · SAT**
- section_chip_top_left_2 (screen, 29.00–37.50) → EN: **KEY PRINCIPLE**
- brand_chip_top_left (screen, 29.00–37.50) → EN: **SPORT IQ · MESH**

**VO EN:** Against man, make them run through traffic. Spot the mesh next time. Follow for a new play every Tuesday, Thursday and Saturday.  

**Transition:** end.  **Audio/SFX:** 29.5 s soft UI tick per rule line

## Risks per scene

- **S4:** Must end in the exact S2 state.

## Per-shot notes (gaze, motion, sound, cut)

| Shot | Dur | Framing | Gaze starts → ends | What moves | What stays fixed | Sound | Why we cut |
|---|---|---|---|---|---|---|---|
| S1 | 3.5 s | all22_high, OPEN TIGHT: frame 0-1.2 s close-up on the key duel (players fill ~35-4 | O10 → O10 | nothing (still) | ground mark + lines; whole frame (still) | stadium ambience; short riser 0.3 s | The question is on screen; cut to the setup so the viewer sees what is at stake. |
| S2 | 3.5 s | all22_high, static | D10 → D10 | nothing (still) | ground mark + lines; whole frame (still) | VO + ambience | The setup is known; cut to option A to show the obstacle. |
| S3 | 6.5 s | all22_high, static | O5 → O1 | D10, D11, D7, D8, O1, O10, O11, O5, O8, O9 | ground mark + lines; freeze at the end | snap; freeze click + short negative tone | A ends frozen on the error; the open question is 'what if...?', so rewind. |
| S4 | 2.0 s | all22_high, ease back to the setup framing | O1 → O1 | nothing (still) | ground mark + lines; whole frame (still) | rewind whoosh (original/licensed) | Back on the identical start, so only the variable can explain the difference. |
| S5 | 7.5 s | all22_high, static | O5 → O10 | D10, D11, D7, D8, O1, O10, O11, O5, O8, O9 | ground mark + lines; freeze at the end | snap; throw; freeze click | B ends frozen on the answer; cut to explain why while the image stays. |
| S6 | 6.0 s | all22_high, slow 6-degree orbit | D10 → D10 | nothing (still) | ground mark + lines; whole frame (still) | freeze click + ambience ducks -12 dB | The 'why' is answered; cut to the rule. |
| S7 | 8.5 s | all22_high, static; frozen pitch blurred behind 80% dark overlay | O10 → O10 | nothing (still) | ground mark + lines; whole frame (still) | soft UI tick per rule line | End: rule + follow card. |

Cuts: overlap the last frame of a shot with the first of the next and match the centre and size of the focus (rule 10). In a zoom the focus does not move on screen.
