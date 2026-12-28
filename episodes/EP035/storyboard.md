# EP035 — Beat the 2-3 Zone: Get to the Middle · storyboard.md

## Three panels (docs/TECNICA_VISUAL.md)

Designed from panel 3 backwards. Panel 3 must answer panel 1: on the last image the viewer can point at the answer. Juan's script approval covers these panels; no production without it.

- **Drawable answer:** A player flashes into the free-throw line between the zone's lines; when the middle defender steps up, the baseline opens.
- **Fixed reference (the ladder):** White ground mark at O5's starting spot (88,76) plus the court/field lines; anchored to the ground, never moves with a player or the camera, in frame from the setup through the explanation.
- **Single variable:** Only what Forward (THE FLASH) (O5) does changes; camera, scale, start, every other actor's path and speed are identical until +0.2 s into the play.
- **Visible stake (the larva):** the question in the headline stays open until the B freeze.

| Panel | Drawing (positions, direction of movement) | VO EN |
|---|---|---|
| 1. The question | Start state. O5 (Forward (THE FLASH)) at (88,76); X4 (Zone middle) at (82,50); O4 (Forward (baseline left)) at (90,22). Headline on screen from frame 0. | They pass it around the zone. Then take a bad shot. |
| 2. The obstacle (same side, same framing) | A, frozen on the error: O5 (Forward (THE FLASH)) at (88,76); X4 (Zone middle) at (82,50); O4 (Forward (baseline left)) at (90,22). Movement: X1 shift → (66,22); X3 shift → (82,16); O1 chest pass → (66,12); X1 shift → (62,40). | They swing it around the outside. The zone just shifts with every pass. |
| 3. The proof | B, frozen on the answer: O5 (Forward (THE FLASH)) at (62,52); X4 (Zone middle) at (70,51); O4 (Forward (baseline left)) at (88,34). Movement: O5 flash high post → (62,52); O1 chest pass → (62,52); X4 step up → (70,51); O4 slide baseline → (88,34). | Now one player flashes to the free-throw line. The middle defender steps up, and the baseline opens. |

**Sources:** [Basketball HQ — How to score against a 2-3 zone](https://www.basketballhq.com/how-to-score-against-a-2-3-zone-in-basketball-2); [Ron Sen Basketball — Attacking the 2-3 zone](https://ronsenbasketball.blogspot.com/2022/06/attacking-2-3-zone.html)
  
**Simplifications:** Freeze on the pass to the open player; no score shown.
  
**Hardest shot:** S5 B · Flash the middle: the contact frame and the plant foot (no gap between foot and ball, no sliding). See the 4-second rehearsal in `handoff.md`.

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
| O1 | O | Point guard | 50 | 50 |
| O2 | O | Wing left | 66 | 12 |
| O3 | O | Wing right | 66 | 88 |
| O4 | O | Forward (baseline left) | 90 | 22 |
| O5 | O | Forward (THE FLASH) | 88 | 76 |
| X1 | X | Zone top left | 62 | 40 |
| X2 | X | Zone top right | 62 | 60 |
| X3 | X | Zone baseline left | 80 | 24 |
| X4 | X | Zone middle | 82 | 50 |
| X5 | X | Zone baseline right | 80 | 76 |

Teams: O = Offense (#2F6BFF); X = Defense (#FF7A1A)
Initial state: {"ball_holder": "O1", "ball_position": {"x": 50.5, "y": 50, "z_m": 1.0}, "positions": "players[].initial_position"}

## S1 · Hook: twenty seconds · 00.00–03.50 s

**Camera:** overhead_tilted, target (72,50), FOV 54°, OPEN TIGHT: frame 0-1.2 s close-up on the key duel (players fill ~35-40% of frame height, ball visible), then pull out to the tactical framing by 2.0 s; then slow push-in 5%.

**Initial state (key actors):** ball holder O1; O5 (88,76); X4 (82,50); O4 (90,22); ball {'x': 50.5, 'y': 50, 'z_m': 1.0}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 00.20 | highlight | O1 | — | — | 3.3 |  |

**Overlays:**
- hook_headline_xl (screen, 00.00–02.50) → EN: **ZONE?
get to the middle**
- label_chip_question (screen, 00.60–03.50) → EN: **THEN WHAT?**
- section_chip_top_left_2 (screen, 00.00–03.50) → EN: **WHY?**
- brand_chip_top_left (screen, 00.00–03.50) → EN: **SPORT IQ · ZONE OFFENSE**

**VO EN:** They pass it around the zone. Then take a bad shot.  

**Transition:** cut.  **Audio/SFX:** 0.0 s gym ambience; 3.2 s short riser 0.3 s

## S2 · Setup: the 2-3 · 03.50–07.00 s

**Camera:** overhead_tilted, target (72,50), FOV 54°, static.

**Initial state (key actors):** ball holder O1; O5 (88,76); X4 (82,50); O4 (90,22); ball {'x': 50, 'y': 50, 'z_m': 1.0}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 03.80 | highlight | X4 | — | — | 3.0 |  |

**Overlays:**
- zone_areas_orange (defense, 03.50–07.00) → EN: **2-3**
- fixed_reference_ground_mark ((88,76), 03.50–07.00)
- section_chip_top_left_2 (screen, 03.50–07.00) → EN: **THE SETUP**
- brand_chip_top_left (screen, 03.50–07.00) → EN: **SPORT IQ · ZONE OFFENSE**

**VO EN:** A 2-3 zone. Two up top, three along the baseline.  

**Transition:** cut.  **Audio/SFX:** —

## S3 · A · Around the outside · 07.00–14.00 s

**Camera:** overhead_tilted, target (72,50), FOV 54°, static.

**Initial state (key actors):** ball holder O1; O5 (88,76); X4 (82,50); O4 (90,22); ball {'x': 50, 'y': 50, 'z_m': 1.0}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 07.30 | shift | X1 | — | (62,40) → (66,22) | 0.6 |  |
| 07.30 | shift | X3 | — | (80,24) → (82,16) | 0.6 |  |
| 07.30 | chest_pass | O1 | O2 | (50,50) → (66,12) | 0.5 |  |
| 08.10 | shift | X1 | — | (66,22) → (62,40) | 0.6 |  |
| 08.10 | shift | X3 | — | (82,16) → (80,24) | 0.6 |  |
| 08.10 | chest_pass | O2 | O1 | (66,12) → (50,50) | 0.5 |  |
| 08.90 | shift | X2 | — | (62,60) → (66,78) | 0.6 |  |
| 08.90 | shift | X5 | — | (80,76) → (82,84) | 0.6 |  |
| 08.90 | chest_pass | O1 | O3 | (50,50) → (66,88) | 0.5 |  |
| 09.60 | freeze_frame | None | — | — | 4.4 | O3 contested, nothing open. |

**Overlays:**
- red_x_icon_and_ring (O3, 09.60–14.00) → EN: **NOTHING OPEN**
- fixed_reference_ground_mark ((88,76), 07.00–14.00)
- section_chip_top_left_2 (screen, 07.00–14.00) → EN: **A · OUTSIDE**
- brand_chip_top_left (screen, 07.00–14.00) → EN: **SPORT IQ · ZONE OFFENSE**

**VO EN:** They swing it around the outside. The zone just shifts with every pass.  

**Transition:** rewind_effect.  **Audio/SFX:** 7.3 s pass; 8.1 s pass; 8.9 s pass; 9.6 s freeze click + short negative tone

## S4 · Reset: same start · 14.00–16.00 s

**Camera:** overhead_tilted, target (72,50), FOV 54°, ease back to the setup framing.

**Initial state (key actors):** ball holder O3; O5 (88,76); X4 (82,50); O4 (90,22); ball {'x': 66, 'y': 88, 'z_m': 1.0}

**Rewind restore:** ends exactly on `restore_state_at_end` (master time 0.0 s).

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 14.00 | rewind | None | — | — | 2.0 | Reverse the previous motion at ~4x with rewind treatment (desaturate 40%, chevrons) and end EXACTLY on restore_state_at_end (state at master time 0.0 s). |

**Overlays:**
- rewind_chevrons_center (screen, 14.00–16.00) → EN: **SAME START**
- fixed_reference_ground_mark ((88,76), 14.00–16.00)
- section_chip_top_left_2 (screen, 14.00–16.00) → EN: **RESET**
- brand_chip_top_left (screen, 14.00–16.00) → EN: **SPORT IQ · ZONE OFFENSE**

**VO EN:** Same start.  

**Transition:** cut.  **Audio/SFX:** 14.0 s rewind whoosh (original/licensed)

## S5 · B · Flash the middle · 16.00–24.00 s

**Camera:** overhead_tilted, target (72,50), FOV 54°, static.

**Initial state (key actors):** ball holder O1; O5 (88,76); X4 (82,50); O4 (90,22); ball {'x': 50.5, 'y': 50, 'z_m': 1.0}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 16.20 | flash_high_post | O5 | — | (88,76) → (62,52) | 1.0 |  |
| 17.20 | chest_pass | O1 | O5 | (50,50) → (62,52) | 0.4 |  |
| 17.40 | step_up | X4 | — | (82,50) → (70,51) | 0.5 |  |
| 17.40 | slide_baseline | O4 | — | (90,22) → (88,34) | 0.5 |  |
| 18.00 | bounce_pass | O5 | O4 | (62,52) → (88,34) | 0.5 |  |
| 18.60 | freeze_frame | None | — | — | 5.4 | O4 open under the rim. |

**Overlays:**
- run_line_dashed_blue (O5 path, 18.60–24.00) → EN: **FLASH**
- pass_line_solid_white (O1->O5, 18.60–24.00)
- pass_line_solid_white (O5->O4, 18.60–24.00)
- label_chip_green_check (O4, 18.60–24.00) → EN: **BASELINE OPEN**
- fixed_reference_ground_mark ((88,76), 16.00–24.00)
- section_chip_top_left_2 (screen, 16.00–24.00) → EN: **B · THE MIDDLE**
- brand_chip_top_left (screen, 16.00–24.00) → EN: **SPORT IQ · ZONE OFFENSE**

**VO EN:** Now one player flashes to the free-throw line. The middle defender steps up, and the baseline opens.  

**Transition:** flash_to_freeze.  **Audio/SFX:** 17.2 s pass; 18.0 s pass; 18.6 s freeze click

## S6 · Why: the middle moves everyone · 24.00–30.00 s

**Camera:** overhead_tilted, target (72,50), FOV 54°, slow 6-degree orbit.

**Initial state (key actors):** ball holder O5; O5 (62,52); X4 (77.2,50.4); O4 (89.2,26.8); ball {'x': 62, 'y': 52, 'z_m': 1.0}. Freeze of master time 17.6 s.

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 24.20 | highlight | X4 | — | — | 5.5 |  |

**Overlays:**
- arrow_orange (X4, 24.20–30.00) → EN: **STEPS UP**
- label_chip_white (O4, 25.00–30.00) → EN: **LEFT BEHIND**
- fixed_reference_ground_mark ((88,76), 24.00–30.00)
- section_chip_top_left_2 (screen, 24.00–30.00) → EN: **WHY**
- brand_chip_top_left (screen, 24.00–30.00) → EN: **SPORT IQ · ZONE OFFENSE**

**VO EN:** A ball in the middle forces the zone to choose. Whoever steps up leaves someone behind.  

**Transition:** dark_dissolve_0.4s.  **Audio/SFX:** 24.0 s freeze click + ambience ducks -12 dB

## S7 · Rule card + CTA · 30.00–38.50 s

**Camera:** overhead_tilted, target (72,50), FOV 54°, static; frozen pitch blurred behind 80% dark overlay.

**Initial state (key actors):** ball holder O4; O5 (62,52); X4 (70,51); O4 (88,34); ball {'x': 88, 'y': 34, 'z_m': 1.0}. Freeze of master time 24.0 s.

**Overlays:**
- title_card (screen, 30.10–38.50) → EN: **BEAT THE ZONE**
- rule_line_1 (screen, 30.50–38.50) → EN: **Flash to the free-throw line**
- rule_line_2 (screen, 31.30–38.50) → EN: **Make the middle step up**
- cta_chip (screen, 32.80–35.00) → EN: **Against a zone: swing it outside or get to the middle?**
- follow_cta_card (screen, 35.00–38.50) → EN: **FOLLOW · NEW PLAY TUE · THU · SAT**
- section_chip_top_left_2 (screen, 30.00–38.50) → EN: **KEY PRINCIPLE**
- brand_chip_top_left (screen, 30.00–38.50) → EN: **SPORT IQ · ZONE OFFENSE**

**VO EN:** Against a zone, get the ball to the middle. Swing it or flash? Follow for a new play every Tuesday, Thursday and Saturday.  

**Transition:** end.  **Audio/SFX:** 30.5 s soft UI tick per rule line

## Risks per scene

- **S4:** Must end in the exact S2 state.

## Per-shot notes (gaze, motion, sound, cut)

| Shot | Dur | Framing | Gaze starts → ends | What moves | What stays fixed | Sound | Why we cut |
|---|---|---|---|---|---|---|---|
| S1 | 3.5 s | overhead_tilted, OPEN TIGHT: frame 0-1.2 s close-up on the key duel (players fill ~35-4 | O1 → O1 | nothing (still) | ground mark + lines; whole frame (still) | gym ambience; short riser 0.3 s | The question is on screen; cut to the setup so the viewer sees what is at stake. |
| S2 | 3.5 s | overhead_tilted, static | X4 → X4 | nothing (still) | ground mark + lines; whole frame (still) | VO + ambience | The setup is known; cut to option A to show the obstacle. |
| S3 | 7.0 s | overhead_tilted, static | X1 → O3 | O1, O2, X1, X2, X3, X5 | ground mark + lines; freeze at the end | pass; pass; pass; freeze click + short negative tone | A ends frozen on the error; the open question is 'what if...?', so rewind. |
| S4 | 2.0 s | overhead_tilted, ease back to the setup framing | O3 → O3 | nothing (still) | ground mark + lines; whole frame (still) | rewind whoosh (original/licensed) | Back on the identical start, so only the variable can explain the difference. |
| S5 | 8.0 s | overhead_tilted, static | O5 → O4 | O1, O4, O5, X4 | ground mark + lines; freeze at the end | pass; pass; freeze click | B ends frozen on the answer; cut to explain why while the image stays. |
| S6 | 6.0 s | overhead_tilted, slow 6-degree orbit | X4 → X4 | nothing (still) | ground mark + lines; whole frame (still) | freeze click + ambience ducks -12 dB | The 'why' is answered; cut to the rule. |
| S7 | 8.5 s | overhead_tilted, static; frozen pitch blurred behind 80% dark overlay | O4 → O4 | nothing (still) | ground mark + lines; whole frame (still) | soft UI tick per rule line | End: rule + follow card. |

Cuts: overlap the last frame of a shot with the first of the next and match the centre and size of the focus (rule 10). In a zoom the focus does not move on screen.
