# EP028 — The Closeout: Sprint, Then Chop · storyboard.md

## Three panels (docs/TECNICA_VISUAL.md)

Designed from panel 3 backwards. Panel 3 must answer panel 1: on the last image the viewer can point at the answer. Juan's script approval covers these panels; no production without it.

- **Drawable answer:** Sprint the first part, then break down with short choppy steps and one hand high, arriving balanced: contest the shot and still guard the drive.
- **Fixed reference (the ladder):** White ground mark at X3's starting spot (80,36) plus the court/field lines; anchored to the ground, never moves with a player or the camera, in frame from the setup through the explanation.
- **Single variable:** Only what Help defender (THE CLOSEOUT) (X3) does changes; camera, scale, start, every other actor's path and speed are identical until +0.2 s into the play.
- **Visible stake (the larva):** the question in the headline stays open until the B freeze.

| Panel | Drawing (positions, direction of movement) | VO EN |
|---|---|---|
| 1. The question | Start state. X3 (Help defender (THE CLOSEOUT)) at (80,36); O3 (Corner shooter) at (90,8). Headline on screen from frame 0. | He sprints out to stop the shot. And gets beaten anyway. |
| 2. The obstacle (same side, same framing) | A, frozen on the error: X3 (Help defender (THE CLOSEOUT)) at (93,4); O3 (Corner shooter) at (90,30). Movement: X3 sprint closeout → (89,10); O1 skip pass → (90,8); X3 fly by → (93,4); O3 baseline drive → (90,30). | He sprints all the way. One pump fake, he flies past, and the shooter drives. |
| 3. The proof | B, frozen on the answer: X3 (Help defender (THE CLOSEOUT)) at (87.5,13); O3 (Corner shooter) at (90,8). Movement: X3 sprint → (86,18); O1 skip pass → (90,8); X3 choppy steps high hand → (87.5,13). | Now he sprints, then chops his feet with a high hand. He arrives balanced: no shot, no drive. |

**Sources:** [Breakthrough Basketball — Defensive close out fundamentals: 5 keys](https://www.breakthroughbasketball.com/defense/keys-close-outs); [WBCA — Closeout drills (PDF)](https://wbca.org/wp-content/uploads/2023/11/Closeout%20Drills%20(6%20Drills).pdf)
  
**Simplifications:** Show a clean closeout without contact; no foul, no shot result shown.
  
**Hardest shot:** S5 B · Sprint, then chop: the contact frame and the plant foot (no gap between foot and ball, no sliding). See the 4-second rehearsal in `handoff.md`.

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
| O3 | O | Corner shooter | 90 | 8 |
| O2 | O | Wing | 62 | 85 |
| O5 | O | Big man on the block | 84 | 62 |
| X1 | X | Guards O1 | 60 | 50 |
| X3 | X | Help defender (THE CLOSEOUT) | 80 | 36 |
| X2 | X | Guards O2 | 66 | 80 |
| X5 | X | Guards O5 | 86 | 58 |

Teams: O = Offense (#2F6BFF); X = Defense (#FF7A1A)
Initial state: {"ball_holder": "O1", "ball_position": {"x": 55.5, "y": 50, "z_m": 1.0}, "positions": "players[].initial_position"}

## S1 · Hook: beaten anyway · 00.00–03.50 s

**Camera:** overhead_tilted, target (80,30), FOV 50°, OPEN TIGHT: frame 0-1.2 s close-up on the key duel (players fill ~35-40% of frame height, ball visible), then pull out to the tactical framing by 2.0 s; then slow push-in 5%.

**Initial state (key actors):** ball holder O1; X3 (80,36); O3 (90,8); ball {'x': 55.5, 'y': 50, 'z_m': 1.0}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 00.20 | highlight | X3 | — | — | 3.3 |  |

**Overlays:**
- hook_headline_xl (screen, 00.00–02.50) → EN: **DON'T FLY
chop your feet**
- label_chip_question (X3, 00.60–03.50) → EN: **TOO FAST?**
- section_chip_top_left_2 (screen, 00.00–03.50) → EN: **WHY?**
- brand_chip_top_left (screen, 00.00–03.50) → EN: **SPORT IQ · CLOSEOUT**

**VO EN:** He sprints out to stop the shot. And gets beaten anyway.  

**Transition:** cut.  **Audio/SFX:** 0.0 s gym ambience; 3.2 s short riser 0.3 s

## S2 · Setup: help, then shooter · 03.50–07.00 s

**Camera:** overhead_tilted, target (80,30), FOV 50°, static.

**Initial state (key actors):** ball holder O1; X3 (80,36); O3 (90,8); ball {'x': 55, 'y': 50, 'z_m': 1.0}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 03.80 | highlight | X3 | — | — | 3.0 |  |

**Overlays:**
- label_chip_orange_ring (X3, 03.50–07.00) → EN: **HELP**
- label_chip_white (O3, 04.10–07.00) → EN: **SHOOTER**
- fixed_reference_ground_mark ((80,36), 03.50–07.00)
- section_chip_top_left_2 (screen, 03.50–07.00) → EN: **THE SETUP**
- brand_chip_top_left (screen, 03.50–07.00) → EN: **SPORT IQ · CLOSEOUT**

**VO EN:** He's helping in the lane. His man waits in the corner.  

**Transition:** cut.  **Audio/SFX:** —

## S3 · A · Flies at him · 07.00–13.50 s

**Camera:** overhead_tilted, target (80,30), FOV 50°, static.

**Initial state (key actors):** ball holder O1; X3 (80,36); O3 (90,8); ball {'x': 55, 'y': 50, 'z_m': 1.0}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 07.20 | sprint_closeout | X3 | — | (80,36) → (89,10) | 0.8 |  |
| 07.20 | skip_pass | O1 | O3 | (55,50) → (90,8) | 0.6 |  |
| 07.90 | sell_fake | O3 | — | — | 0.3 | Pump fake. |
| 08.00 | fly_by | X3 | — | (89,10) → (93,4) | 0.4 |  |
| 08.30 | baseline_drive | O3 | — | (90,8) → (90,30) | 0.8 |  |
| 09.20 | freeze_frame | None | — | — | 4.3 | Freeze with X3 out of the play. |

**Overlays:**
- pass_line_solid_white (O1->O3, 09.20–13.50)
- red_x_icon_and_ring (X3, 09.20–13.50) → EN: **OUT OF THE PLAY**
- fixed_reference_ground_mark ((80,36), 07.00–13.50)
- section_chip_top_left_2 (screen, 07.00–13.50) → EN: **A · FLIES**
- brand_chip_top_left (screen, 07.00–13.50) → EN: **SPORT IQ · CLOSEOUT**

**VO EN:** He sprints all the way. One pump fake, he flies past, and the shooter drives.  

**Transition:** rewind_effect.  **Audio/SFX:** 7.2 s pass; 8.0 s sneaker squeak; 9.2 s freeze click + short negative tone

## S4 · Reset: same start · 13.50–15.50 s

**Camera:** overhead_tilted, target (80,30), FOV 50°, ease back to the setup framing.

**Initial state (key actors):** ball holder O3; X3 (93,4); O3 (90,30); ball {'x': 90, 'y': 30, 'z_m': 1.0}

**Rewind restore:** ends exactly on `restore_state_at_end` (master time 0.0 s).

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 13.50 | rewind | None | — | — | 2.0 | Reverse the previous motion at ~4x with rewind treatment (desaturate 40%, chevrons) and end EXACTLY on restore_state_at_end (state at master time 0.0 s). |

**Overlays:**
- rewind_chevrons_center (screen, 13.50–15.50) → EN: **SAME START**
- fixed_reference_ground_mark ((80,36), 13.50–15.50)
- section_chip_top_left_2 (screen, 13.50–15.50) → EN: **RESET**
- brand_chip_top_left (screen, 13.50–15.50) → EN: **SPORT IQ · CLOSEOUT**

**VO EN:** Same start.  

**Transition:** cut.  **Audio/SFX:** 13.5 s rewind whoosh (original/licensed)

## S5 · B · Sprint, then chop · 15.50–23.00 s

**Camera:** overhead_tilted, target (80,30), FOV 50°, static.

**Initial state (key actors):** ball holder O1; X3 (80,36); O3 (90,8); ball {'x': 55.5, 'y': 50, 'z_m': 1.0}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 15.70 | sprint | X3 | — | (80,36) → (86,18) | 0.5 |  |
| 15.70 | skip_pass | O1 | O3 | (55,50) → (90,8) | 0.6 |  |
| 16.20 | choppy_steps_high_hand | X3 | — | (86,18) → (87.5,13) | 0.6 |  |
| 16.80 | sell_fake | O3 | — | — | 0.3 | Pump fake: X3 stays down. |
| 17.30 | freeze_frame | None | — | — | 5.7 | Freeze: X3 balanced ~1 m away, hand high. |

**Overlays:**
- pass_line_solid_white (O1->O3, 17.30–23.00)
- footstep_marks_green (X3 path, 16.20–23.00) → EN: **CHOP**
- label_chip_green_check (X3, 17.30–23.00) → EN: **BALANCED**
- fixed_reference_ground_mark ((80,36), 15.50–23.00)
- section_chip_top_left_2 (screen, 15.50–23.00) → EN: **B · CHOP**
- brand_chip_top_left (screen, 15.50–23.00) → EN: **SPORT IQ · CLOSEOUT**

**VO EN:** Now he sprints, then chops his feet with a high hand. He arrives balanced: no shot, no drive.  

**Transition:** flash_to_freeze.  **Audio/SFX:** 15.7 s pass; 16.2 s quick squeaks; 17.3 s freeze click

## S6 · Why: balanced beats fast · 23.00–29.00 s

**Camera:** overhead_tilted, target (80,30), FOV 50°, slow 6-degree orbit.

**Initial state (key actors):** ball holder O3; X3 (87.5,13); O3 (90,8); ball {'x': 90, 'y': 8, 'z_m': 1.0}. Freeze of master time 17.1 s.

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 23.20 | highlight | X3 | — | — | 5.5 |  |

**Overlays:**
- two_arrow_icon_green (X3, 23.20–29.00) → EN: **SHOT + DRIVE COVERED**
- fixed_reference_ground_mark ((80,36), 23.00–29.00)
- section_chip_top_left_2 (screen, 23.00–29.00) → EN: **WHY**
- brand_chip_top_left (screen, 23.00–29.00) → EN: **SPORT IQ · CLOSEOUT**

**VO EN:** Arrive balanced and you can still contest the shot, and still slide with the drive.  

**Transition:** dark_dissolve_0.4s.  **Audio/SFX:** 23.0 s freeze click + ambience ducks -12 dB

## S7 · Rule card + CTA · 29.00–37.50 s

**Camera:** overhead_tilted, target (80,30), FOV 50°, static; frozen pitch blurred behind 80% dark overlay.

**Initial state (key actors):** ball holder O3; X3 (87.5,13); O3 (90,8); ball {'x': 90, 'y': 8, 'z_m': 1.0}. Freeze of master time 23.0 s.

**Overlays:**
- title_card (screen, 29.10–37.50) → EN: **THE CLOSEOUT**
- rule_line_1 (screen, 29.50–37.50) → EN: **Sprint the first part**
- rule_line_2 (screen, 30.30–37.50) → EN: **Chop your feet, hand high**
- cta_chip (screen, 31.80–34.00) → EN: **Do you fly at shooters or chop your feet?**
- follow_cta_card (screen, 34.00–37.50) → EN: **FOLLOW · NEW PLAY TUE · THU · SAT**
- section_chip_top_left_2 (screen, 29.00–37.50) → EN: **KEY PRINCIPLE**
- brand_chip_top_left (screen, 29.00–37.50) → EN: **SPORT IQ · CLOSEOUT**

**VO EN:** Sprint, then chop. Do you fly at shooters or chop your feet? Follow for a new play every Tuesday, Thursday and Saturday.  

**Transition:** end.  **Audio/SFX:** 29.5 s soft UI tick per rule line

## Risks per scene

- **S4:** Must end in the exact S2 state.

## Per-shot notes (gaze, motion, sound, cut)

| Shot | Dur | Framing | Gaze starts → ends | What moves | What stays fixed | Sound | Why we cut |
|---|---|---|---|---|---|---|---|
| S1 | 3.5 s | overhead_tilted, OPEN TIGHT: frame 0-1.2 s close-up on the key duel (players fill ~35-4 | X3 → X3 | nothing (still) | ground mark + lines; whole frame (still) | gym ambience; short riser 0.3 s | The question is on screen; cut to the setup so the viewer sees what is at stake. |
| S2 | 3.5 s | overhead_tilted, static | X3 → X3 | nothing (still) | ground mark + lines; whole frame (still) | VO + ambience | The setup is known; cut to option A to show the obstacle. |
| S3 | 6.5 s | overhead_tilted, static | X3 → O3 | O1, O3, X3 | ground mark + lines; freeze at the end | pass; sneaker squeak; freeze click + short negative tone | A ends frozen on the error; the open question is 'what if...?', so rewind. |
| S4 | 2.0 s | overhead_tilted, ease back to the setup framing | O3 → O3 | nothing (still) | ground mark + lines; whole frame (still) | rewind whoosh (original/licensed) | Back on the identical start, so only the variable can explain the difference. |
| S5 | 7.5 s | overhead_tilted, static | X3 → O3 | O1, X3 | ground mark + lines; freeze at the end | pass; quick squeaks; freeze click | B ends frozen on the answer; cut to explain why while the image stays. |
| S6 | 6.0 s | overhead_tilted, slow 6-degree orbit | X3 → X3 | nothing (still) | ground mark + lines; whole frame (still) | freeze click + ambience ducks -12 dB | The 'why' is answered; cut to the rule. |
| S7 | 8.5 s | overhead_tilted, static; frozen pitch blurred behind 80% dark overlay | O3 → O3 | nothing (still) | ground mark + lines; whole frame (still) | soft UI tick per rule line | End: rule + follow card. |

Cuts: overlap the last frame of a shot with the first of the next and match the centre and size of the focus (rule 10). In a zoom the focus does not move on screen.
