# EP040 — Drive and Kick: Spacing Makes It Work · storyboard.md

## Three panels (docs/TECNICA_VISUAL.md)

Designed from panel 3 backwards. Panel 3 must answer panel 1: on the last image the viewer can point at the answer. Juan's script approval covers these panels; no production without it.

- **Drawable answer:** The shooter spaces to the corner three; if his defender helps, the kick-out leaves him too far to recover.
- **Fixed reference (the ladder):** White ground mark at O1's starting spot (55,50) plus the court/field lines; anchored to the ground, never moves with a player or the camera, in frame from the setup through the explanation.
- **Single variable:** Only what Shooter (O3) does changes; camera, scale, start, every other actor's path and speed are identical until +0 s into the play.
- **Visible stake (the larva):** the question in the headline stays open until the B freeze.

| Panel | Drawing (positions, direction of movement) | VO EN |
|---|---|---|
| 1. The question | Start state. O1 (Ball handler (THE DRIVER)) at (55,50); O3 (Shooter) at (82,30); X3 (Guards O3 (THE HELPER)) at (79,34). Headline on screen from frame 0. | Same drive, same pass. One shot is open, one isn't. |
| 2. The obstacle (same side, same framing) | A, frozen on the error: O1 (Ball handler (THE DRIVER)) at (76,44); O3 (Shooter) at (82,30); X3 (Guards O3 (THE HELPER)) at (81,32). Movement: O1 drive → (76,44); X1 trail → (72,46); X3 help → (78,41); O1 chest pass → (82,30). | He stands near the paint. His defender helps, then recovers in one step. |
| 3. The proof | B, frozen on the answer: O1 (Ball handler (THE DRIVER)) at (76,44); O3 (Shooter) at (90,6); X3 (Guards O3 (THE HELPER)) at (86,14). Movement: O3 space to corner → (90,6); X3 follow partially → (84,16); O1 drive → (76,44); X1 trail → (72,46). | Now he spaces to the corner. His defender helps, and the kick-out leaves him too far away. |

**Sources:** [Breakthrough Basketball — Drive-kick-swing drills (Nate Steege)](https://www.breakthroughbasketball.com/drills/steege-drive-kick-swing); [Drive and kick basketball drills (video)](https://www.youtube.com/watch?v=DUIDA6WjJhY)
  
**Simplifications:** No shot result shown; freeze on the catch with the defender's distance visible.
  
**Hardest shot:** S5 B · In the corner: the contact frame and the plant foot (no gap between foot and ball, no sliding). See the 4-second rehearsal in `handoff.md`.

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
| O1 | O | Ball handler (THE DRIVER) | 55 | 50 |
| O3 | O | Shooter | 82 | 30 |
| O2 | O | Wing | 62 | 85 |
| O5 | O | Big man | 84 | 66 |
| X1 | X | Guards O1 | 60 | 50 |
| X3 | X | Guards O3 (THE HELPER) | 79 | 34 |
| X2 | X | Guards O2 | 66 | 80 |
| X5 | X | Guards O5 | 86 | 62 |

Teams: O = Offense (#2F6BFF); X = Defense (#FF7A1A)
Initial state: {"ball_holder": "O1", "ball_position": {"x": 55.5, "y": 50, "z_m": 1.0}, "positions": "players[].initial_position"}

## S1 · Hook: one open, one not · 00.00–03.50 s

**Camera:** overhead_tilted, target (76,38), FOV 52°, OPEN TIGHT: frame 0-1.2 s close-up on the key duel (players fill ~35-40% of frame height, ball visible), then pull out to the tactical framing by 2.0 s; then slow push-in 5%.

**Initial state (key actors):** ball holder O1; O1 (55,50); O3 (82,30); X3 (79,34); ball {'x': 55.5, 'y': 50, 'z_m': 1.0}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 00.20 | highlight | O3 | — | — | 3.3 |  |

**Overlays:**
- hook_headline_xl (screen, 00.00–02.50) → EN: **GET WIDE
get open**
- label_chip_question (O3, 00.60–03.50) → EN: **OPEN?**
- section_chip_top_left_2 (screen, 00.00–03.50) → EN: **WHY?**
- brand_chip_top_left (screen, 00.00–03.50) → EN: **SPORT IQ · DRIVE & KICK**

**VO EN:** Same drive, same pass. One shot is open, one isn't.  

**Transition:** cut.  **Audio/SFX:** 0.0 s gym ambience; 3.2 s short riser 0.3 s

## S2 · Setup: the drive is coming · 03.50–07.00 s

**Camera:** overhead_tilted, target (76,38), FOV 52°, static.

**Initial state (key actors):** ball holder O1; O1 (55,50); O3 (82,30); X3 (79,34); ball {'x': 55, 'y': 50, 'z_m': 1.0}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 03.80 | highlight | O3 | — | — | 3.0 |  |

**Overlays:**
- label_chip_white (O3, 03.50–07.00) → EN: **SHOOTER**
- label_chip_orange_ring (X3, 04.10–07.00) → EN: **HELPER**
- fixed_reference_ground_mark ((55,50), 03.50–07.00)
- section_chip_top_left_2 (screen, 03.50–07.00) → EN: **THE SETUP**
- brand_chip_top_left (screen, 03.50–07.00) → EN: **SPORT IQ · DRIVE & KICK**

**VO EN:** Your teammate is about to drive. Where do you stand?  

**Transition:** cut.  **Audio/SFX:** —

## S3 · A · Too close · 07.00–14.00 s

**Camera:** overhead_tilted, target (76,38), FOV 52°, static.

**Initial state (key actors):** ball holder O1; O1 (55,50); O3 (82,30); X3 (79,34); ball {'x': 55, 'y': 50, 'z_m': 1.0}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 07.40 | drive | O1 | — | (55,50) → (76,44) | 1.0 |  |
| 07.40 | trail | X1 | — | (60,50) → (72,46) | 1.0 |  |
| 07.90 | help | X3 | — | (79,34) → (78,41) | 0.4 |  |
| 08.40 | chest_pass | O1 | O3 | (76,44) → (82,30) | 0.4 |  |
| 08.50 | recover | X3 | — | (78,41) → (81,32) | 0.4 |  |
| 08.90 | freeze_frame | None | — | — | 5.1 | Catch contested. |

**Overlays:**
- pass_line_solid_white (O1->O3, 08.90–14.00)
- red_x_icon_and_ring (O3, 08.90–14.00) → EN: **CONTESTED**
- fixed_reference_ground_mark ((55,50), 07.00–14.00)
- section_chip_top_left_2 (screen, 07.00–14.00) → EN: **A · TOO CLOSE**
- brand_chip_top_left (screen, 07.00–14.00) → EN: **SPORT IQ · DRIVE & KICK**

**VO EN:** He stands near the paint. His defender helps, then recovers in one step.  

**Transition:** rewind_effect.  **Audio/SFX:** 8.4 s pass; 8.9 s freeze click + short negative tone

## S4 · Reset: same start · 14.00–16.00 s

**Camera:** overhead_tilted, target (76,38), FOV 52°, ease back to the setup framing.

**Initial state (key actors):** ball holder O3; O1 (76,44); O3 (82,30); X3 (81,32); ball {'x': 82, 'y': 30, 'z_m': 1.0}

**Rewind restore:** ends exactly on `restore_state_at_end` (master time 0.0 s).

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 14.00 | rewind | None | — | — | 2.0 | Reverse the previous motion at ~4x with rewind treatment (desaturate 40%, chevrons) and end EXACTLY on restore_state_at_end (state at master time 0.0 s). |

**Overlays:**
- rewind_chevrons_center (screen, 14.00–16.00) → EN: **SAME START**
- fixed_reference_ground_mark ((55,50), 14.00–16.00)
- section_chip_top_left_2 (screen, 14.00–16.00) → EN: **RESET**
- brand_chip_top_left (screen, 14.00–16.00) → EN: **SPORT IQ · DRIVE & KICK**

**VO EN:** Same start.  

**Transition:** cut.  **Audio/SFX:** 14.0 s rewind whoosh (original/licensed)

## S5 · B · In the corner · 16.00–23.50 s

**Camera:** overhead_tilted, target (76,38), FOV 52°, static.

**Initial state (key actors):** ball holder O1; O1 (55,50); O3 (82,30); X3 (79,34); ball {'x': 55.5, 'y': 50, 'z_m': 1.0}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 16.00 | space_to_corner | O3 | — | (82,30) → (90,6) | 0.8 |  |
| 16.00 | follow_partially | X3 | — | (79,34) → (84,16) | 0.8 |  |
| 16.40 | drive | O1 | — | (55,50) → (76,44) | 1.0 |  |
| 16.40 | trail | X1 | — | (60,50) → (72,46) | 1.0 |  |
| 17.00 | help | X3 | — | (84,16) → (78,40) | 0.6 |  |
| 17.50 | chest_pass | O1 | O3 | (76,44) → (90,6) | 0.5 |  |
| 17.70 | recover_late | X3 | — | (78,40) → (86,14) | 0.6 |  |
| 18.00 | freeze_frame | None | — | — | 5.5 | Catch: X3 still far. |

**Overlays:**
- pass_line_solid_white (O1->O3, 18.00–23.50)
- distance_ring_green (O3, 18.00–23.50) → EN: **OPEN**
- fixed_reference_ground_mark ((55,50), 16.00–23.50)
- section_chip_top_left_2 (screen, 16.00–23.50) → EN: **B · GET WIDE**
- brand_chip_top_left (screen, 16.00–23.50) → EN: **SPORT IQ · DRIVE & KICK**

**VO EN:** Now he spaces to the corner. His defender helps, and the kick-out leaves him too far away.  

**Transition:** flash_to_freeze.  **Audio/SFX:** 17.5 s pass; 18.0 s freeze click

## S6 · Why: distance · 23.50–29.50 s

**Camera:** overhead_tilted, target (76,38), FOV 52°, slow 6-degree orbit.

**Initial state (key actors):** ball holder O3; O1 (76,44); O3 (90,6); X3 (82.0,27.0); ball {'x': 90, 'y': 6, 'z_m': 1.0}. Freeze of master time 18.0 s.

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 23.70 | highlight | X3 | — | — | 5.5 |  |

**Overlays:**
- distance_bar_green (X3->O3, 23.70–29.50) → EN: **TOO FAR**
- fixed_reference_ground_mark ((55,50), 23.50–29.50)
- section_chip_top_left_2 (screen, 23.50–29.50) → EN: **WHY**
- brand_chip_top_left (screen, 23.50–29.50) → EN: **SPORT IQ · DRIVE & KICK**

**VO EN:** The farther you are, the longer his recovery. Spacing turns his help into your open shot.  

**Transition:** dark_dissolve_0.4s.  **Audio/SFX:** 23.5 s freeze click + ambience ducks -12 dB

## S7 · Rule card + CTA · 29.50–38.00 s

**Camera:** overhead_tilted, target (76,38), FOV 52°, static; frozen pitch blurred behind 80% dark overlay.

**Initial state (key actors):** ball holder O3; O1 (76,44); O3 (90,6); X3 (86,14); ball {'x': 90, 'y': 6, 'z_m': 1.0}. Freeze of master time 23.5 s.

**Overlays:**
- title_card (screen, 29.60–38.00) → EN: **DRIVE AND KICK**
- rule_line_1 (screen, 30.00–38.00) → EN: **Space to the corner**
- rule_line_2 (screen, 30.80–38.00) → EN: **Make the help travel**
- cta_chip (screen, 32.30–34.50) → EN: **Where do you stand when a teammate drives?**
- follow_cta_card (screen, 34.50–38.00) → EN: **FOLLOW · NEW PLAY TUE · THU · SAT**
- section_chip_top_left_2 (screen, 29.50–38.00) → EN: **KEY PRINCIPLE**
- brand_chip_top_left (screen, 29.50–38.00) → EN: **SPORT IQ · DRIVE & KICK**

**VO EN:** When a teammate drives, get wide. Where do you stand? Follow for a new play every Tuesday, Thursday and Saturday.  

**Transition:** end.  **Audio/SFX:** 30.0 s soft UI tick per rule line

## Risks per scene

- **S4:** Must end in the exact S2 state.

## Per-shot notes (gaze, motion, sound, cut)

| Shot | Dur | Framing | Gaze starts → ends | What moves | What stays fixed | Sound | Why we cut |
|---|---|---|---|---|---|---|---|
| S1 | 3.5 s | overhead_tilted, OPEN TIGHT: frame 0-1.2 s close-up on the key duel (players fill ~35-4 | O3 → O3 | nothing (still) | ground mark + lines; whole frame (still) | gym ambience; short riser 0.3 s | The question is on screen; cut to the setup so the viewer sees what is at stake. |
| S2 | 3.5 s | overhead_tilted, static | O3 → O3 | nothing (still) | ground mark + lines; whole frame (still) | VO + ambience | The setup is known; cut to option A to show the obstacle. |
| S3 | 7.0 s | overhead_tilted, static | O1 → X3 | O1, X1, X3 | ground mark + lines; freeze at the end | pass; freeze click + short negative tone | A ends frozen on the error; the open question is 'what if...?', so rewind. |
| S4 | 2.0 s | overhead_tilted, ease back to the setup framing | O3 → O3 | nothing (still) | ground mark + lines; whole frame (still) | rewind whoosh (original/licensed) | Back on the identical start, so only the variable can explain the difference. |
| S5 | 7.5 s | overhead_tilted, static | O3 → X3 | O1, O3, X1, X3 | ground mark + lines; freeze at the end | pass; freeze click | B ends frozen on the answer; cut to explain why while the image stays. |
| S6 | 6.0 s | overhead_tilted, slow 6-degree orbit | X3 → X3 | nothing (still) | ground mark + lines; whole frame (still) | freeze click + ambience ducks -12 dB | The 'why' is answered; cut to the rule. |
| S7 | 8.5 s | overhead_tilted, static; frozen pitch blurred behind 80% dark overlay | O3 → O3 | nothing (still) | ground mark + lines; whole frame (still) | soft UI tick per rule line | End: rule + follow card. |

Cuts: overlap the last frame of a shot with the first of the next and match the centre and size of the focus (rule 10). In a zoom the focus does not move on screen.
