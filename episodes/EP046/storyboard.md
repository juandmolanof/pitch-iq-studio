# EP046 — Box Out: Find Him Before the Ball · storyboard.md

## Three panels (docs/TECNICA_VISUAL.md)

Designed from panel 3 backwards. Panel 3 must answer panel 1: on the last image the viewer can point at the answer. Juan's script approval covers these panels; no production without it.

- **Drawable answer:** When the shot goes up, find your man, put your back into him and hold him out, then go to the ball.
- **Fixed reference (the ladder):** White ground mark at X4's starting spot (80,34) plus the court/field lines; anchored to the ground, never moves with a player or the camera, in frame from the setup through the explanation.
- **Single variable:** Only what Guards O4 (YOU) (X4) does changes; camera, scale, start, every other actor's path and speed are identical until +0.5 s into the play.
- **Visible stake (the larva):** the question in the headline stays open until the B freeze.

| Panel | Drawing (positions, direction of movement) | VO EN |
|---|---|---|
| 1. The question | Start state. X4 (Guards O4 (YOU)) at (80,34); O4 (Forward (crashes the glass)) at (77.5,31). Headline on screen from frame 0. | He's taller, he jumps higher. And loses the rebound. |
| 2. The obstacle (same side, same framing) | A, frozen on the error: X4 (Guards O4 (YOU)) at (84,40); O4 (Forward (crashes the glass)) at (86,44). Movement: O1 jump shot → (88.8,50); X4 watch ball → (84,40); O4 crash glass → (86,44). | He turns to watch the ball. His man runs right past him and takes the rebound. |
| 3. The proof | B, frozen on the answer: X4 (Guards O4 (YOU)) at (83,40); O4 (Forward (crashes the glass)) at (77,31). Movement: O1 jump shot → (88.8,50); X4 find man → (79,32.5); O4 held out → (77,31); X4 go get it → (83,40). | Now he finds his man first, puts his back into him and holds him out. Then he goes and gets it. |

**Sources:** [Jr. NBA — How to box out and rebound](https://jr.nba.com/video/how-to-box-out-and-rebound/); [US Sports Camps — How to box out in basketball](https://www.ussportscamps.com/tips/basketball/basketball-tip-boxing-out)
  
**Simplifications:** Legal contact only (no push or hold with the arms). No score shown.
  
**Hardest shot:** S5 B · Find, hit, hold: the contact frame and the plant foot (no gap between foot and ball, no sliding). See the 4-second rehearsal in `handoff.md`.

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
| O1 | O | Shooter | 62 | 50 |
| O4 | O | Forward (crashes the glass) | 77.5 | 31 |
| O2 | O | Wing | 64 | 85 |
| X1 | X | Guards O1 | 66 | 50 |
| X4 | X | Guards O4 (YOU) | 80 | 34 |
| X2 | X | Guards O2 | 68 | 80 |

Teams: O = Offense (#2F6BFF); X = Defense (#FF7A1A)
Initial state: {"ball_holder": "O1", "ball_position": {"x": 62.5, "y": 50, "z_m": 1.0}, "positions": "players[].initial_position"}

## S1 · Hook: loses the rebound · 00.00–03.50 s

**Camera:** overhead_tilted, target (80,40), FOV 50°, OPEN TIGHT: frame 0-1.2 s close-up on the key duel (players fill ~35-40% of frame height, ball visible), then pull out to the tactical framing by 2.0 s; then slow push-in 5%.

**Initial state (key actors):** ball holder O1; X4 (80,34); O4 (77.5,31); ball {'x': 62.5, 'y': 50, 'z_m': 1.0}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 00.20 | highlight | X4 | — | — | 3.3 |  |

**Overlays:**
- hook_headline_xl (screen, 00.00–02.50) → EN: **WATCH THE BALL?
find your man**
- label_chip_question (X4, 00.60–03.50) → EN: **WHY?**
- section_chip_top_left_2 (screen, 00.00–03.50) → EN: **WHY?**
- brand_chip_top_left (screen, 00.00–03.50) → EN: **SPORT IQ · BOX OUT**

**VO EN:** He's taller, he jumps higher. And loses the rebound.  

**Transition:** cut.  **Audio/SFX:** 0.0 s gym ambience; 3.2 s short riser 0.3 s

## S2 · Setup: shot coming · 03.50–07.00 s

**Camera:** overhead_tilted, target (80,40), FOV 50°, static.

**Initial state (key actors):** ball holder O1; X4 (80,34); O4 (77.5,31); ball {'x': 62, 'y': 50, 'z_m': 1.0}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 03.80 | highlight | O4 | — | — | 3.0 |  |

**Overlays:**
- label_chip_white (X4, 03.50–07.00) → EN: **YOU**
- label_chip_orange_ring (O4, 04.10–07.00) → EN: **HIS MAN**
- fixed_reference_ground_mark ((80,34), 03.50–07.00)
- section_chip_top_left_2 (screen, 03.50–07.00) → EN: **THE SETUP**
- brand_chip_top_left (screen, 03.50–07.00) → EN: **SPORT IQ · BOX OUT**

**VO EN:** The shot goes up. His man is right behind him.  

**Transition:** cut.  **Audio/SFX:** —

## S3 · A · Watches the ball · 07.00–13.50 s

**Camera:** overhead_tilted, target (80,40), FOV 50°, static.

**Initial state (key actors):** ball holder O1; X4 (80,34); O4 (77.5,31); ball {'x': 62, 'y': 50, 'z_m': 1.0}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 07.40 | jump_shot | O1 | — | (62,50) → (88.8,50) | 0.9 |  |
| 07.60 | watch_ball | X4 | — | (80,34) → (84,40) | 0.6 |  |
| 07.60 | crash_glass | O4 | — | (77.5,31) → (86,44) | 0.8 |  |
| 08.30 | rim_miss | None | O4 | (88.8,50) → (86,44) | 0.5 |  |
| 08.90 | freeze_frame | None | — | — | 4.6 | O4 has the rebound. |

**Overlays:**
- shot_arc_white (O1->rim, 08.90–13.50)
- red_x_icon_and_ring (O4, 08.90–13.50) → EN: **THEIR BALL**
- fixed_reference_ground_mark ((80,34), 07.00–13.50)
- section_chip_top_left_2 (screen, 07.00–13.50) → EN: **A · WATCHES**
- brand_chip_top_left (screen, 07.00–13.50) → EN: **SPORT IQ · BOX OUT**

**VO EN:** He turns to watch the ball. His man runs right past him and takes the rebound.  

**Transition:** rewind_effect.  **Audio/SFX:** 7.4 s shot release; 8.3 s rim clang; 8.9 s freeze click + short negative tone

## S4 · Reset: same start · 13.50–15.50 s

**Camera:** overhead_tilted, target (80,40), FOV 50°, ease back to the setup framing.

**Initial state (key actors):** ball holder O4; X4 (84,40); O4 (86,44); ball {'x': 86, 'y': 44, 'z_m': 1.0}

**Rewind restore:** ends exactly on `restore_state_at_end` (master time 0.0 s).

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 13.50 | rewind | None | — | — | 2.0 | Reverse the previous motion at ~4x with rewind treatment (desaturate 40%, chevrons) and end EXACTLY on restore_state_at_end (state at master time 0.0 s). |

**Overlays:**
- rewind_chevrons_center (screen, 13.50–15.50) → EN: **SAME START**
- fixed_reference_ground_mark ((80,34), 13.50–15.50)
- section_chip_top_left_2 (screen, 13.50–15.50) → EN: **RESET**
- brand_chip_top_left (screen, 13.50–15.50) → EN: **SPORT IQ · BOX OUT**

**VO EN:** Same start.  

**Transition:** cut.  **Audio/SFX:** 13.5 s rewind whoosh (original/licensed)

## S5 · B · Find, hit, hold · 15.50–23.00 s

**Camera:** overhead_tilted, target (80,40), FOV 50°, static.

**Initial state (key actors):** ball holder O1; X4 (80,34); O4 (77.5,31); ball {'x': 62.5, 'y': 50, 'z_m': 1.0}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 15.90 | jump_shot | O1 | — | (62,50) → (88.8,50) | 0.9 |  |
| 16.00 | find_man | X4 | — | (80,34) → (79,32.5) | 0.3 |  |
| 16.30 | held_out | O4 | — | (77.5,31) → (77,31) | 0.4 |  |
| 16.30 | box_out_contact | X4 | — | — | 0.8 | Legal back contact. |
| 16.80 | rim_miss | None | X4 | (88.8,50) → (83,40) | 0.7 |  |
| 17.10 | go_get_it | X4 | — | (79,32.5) → (83,40) | 0.4 |  |
| 17.60 | freeze_frame | None | — | — | 5.4 | X4 secures the rebound. |

**Overlays:**
- shot_arc_white (O1->rim, 17.60–23.00)
- contact_icon (X4-O4, 16.30–17.10) → EN: **HOLD**
- label_chip_green_check (X4, 17.60–23.00) → EN: **OUR BALL**
- fixed_reference_ground_mark ((80,34), 15.50–23.00)
- section_chip_top_left_2 (screen, 15.50–23.00) → EN: **B · BOX OUT**
- brand_chip_top_left (screen, 15.50–23.00) → EN: **SPORT IQ · BOX OUT**

**VO EN:** Now he finds his man first, puts his back into him and holds him out. Then he goes and gets it.  

**Transition:** flash_to_freeze.  **Audio/SFX:** 15.9 s shot release; 16.3 s body contact thud; 16.8 s rim clang; 17.6 s freeze click

## S6 · Why: the man before the ball · 23.00–29.00 s

**Camera:** overhead_tilted, target (80,40), FOV 50°, slow 6-degree orbit.

**Initial state (key actors):** ball holder None; X4 (79,32.5); O4 (77,31); ball {'x': 85.82, 'y': 50.0, 'z_m': 0.11}. Freeze of master time 16.7 s.

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 23.20 | highlight | X4 | — | — | 5.5 |  |

**Overlays:**
- three_step_panel (screen, 23.20–29.00) → EN: **FIND · HIT · HOLD**
- fixed_reference_ground_mark ((80,34), 23.00–29.00)
- section_chip_top_left_2 (screen, 23.00–29.00) → EN: **WHY**
- brand_chip_top_left (screen, 23.00–29.00) → EN: **SPORT IQ · BOX OUT**

**VO EN:** Height doesn't matter if he gets there first. Find, hit, hold, then the ball.  

**Transition:** dark_dissolve_0.4s.  **Audio/SFX:** 23.0 s freeze click + ambience ducks -12 dB

## S7 · Rule card + CTA · 29.00–37.50 s

**Camera:** overhead_tilted, target (80,40), FOV 50°, static; frozen pitch blurred behind 80% dark overlay.

**Initial state (key actors):** ball holder X4; X4 (83,40); O4 (77,31); ball {'x': 83, 'y': 40, 'z_m': 1.0}. Freeze of master time 23.0 s.

**Overlays:**
- title_card (screen, 29.10–37.50) → EN: **BOX OUT**
- rule_line_1 (screen, 29.50–37.50) → EN: **Find your man first**
- rule_line_2 (screen, 30.30–37.50) → EN: **Hold him, then go get it**
- cta_chip (screen, 31.80–34.00) → EN: **Do you find your man or chase the ball?**
- follow_cta_card (screen, 34.00–37.50) → EN: **FOLLOW · NEW PLAY TUE · THU · SAT**
- section_chip_top_left_2 (screen, 29.00–37.50) → EN: **KEY PRINCIPLE**
- brand_chip_top_left (screen, 29.00–37.50) → EN: **SPORT IQ · BOX OUT**

**VO EN:** Find, hit, hold, then the ball. Your man or the ball? Follow for a new play every Tuesday, Thursday and Saturday.  

**Transition:** end.  **Audio/SFX:** 29.5 s soft UI tick per rule line

## Risks per scene

- **S4:** Must end in the exact S2 state.

## Per-shot notes (gaze, motion, sound, cut)

| Shot | Dur | Framing | Gaze starts → ends | What moves | What stays fixed | Sound | Why we cut |
|---|---|---|---|---|---|---|---|
| S1 | 3.5 s | overhead_tilted, OPEN TIGHT: frame 0-1.2 s close-up on the key duel (players fill ~35-4 | X4 → X4 | nothing (still) | ground mark + lines; whole frame (still) | gym ambience; short riser 0.3 s | The question is on screen; cut to the setup so the viewer sees what is at stake. |
| S2 | 3.5 s | overhead_tilted, static | O4 → O4 | nothing (still) | ground mark + lines; whole frame (still) | VO + ambience | The setup is known; cut to option A to show the obstacle. |
| S3 | 6.5 s | overhead_tilted, static | O1 → O4 | O1, O4, X4 | ground mark + lines; freeze at the end | shot release; rim clang; freeze click + short negative tone | A ends frozen on the error; the open question is 'what if...?', so rewind. |
| S4 | 2.0 s | overhead_tilted, ease back to the setup framing | O4 → O4 | nothing (still) | ground mark + lines; whole frame (still) | rewind whoosh (original/licensed) | Back on the identical start, so only the variable can explain the difference. |
| S5 | 7.5 s | overhead_tilted, static | O1 → X4 | O1, O4, X4 | ground mark + lines; freeze at the end | shot release; body contact thud; rim clang; freeze click | B ends frozen on the answer; cut to explain why while the image stays. |
| S6 | 6.0 s | overhead_tilted, slow 6-degree orbit | X4 → X4 | nothing (still) | ground mark + lines; whole frame (still) | freeze click + ambience ducks -12 dB | The 'why' is answered; cut to the rule. |
| S7 | 8.5 s | overhead_tilted, static; frozen pitch blurred behind 80% dark overlay | X4 → X4 | nothing (still) | ground mark + lines; whole frame (still) | soft UI tick per rule line | End: rule + follow card. |

Cuts: overlap the last frame of a shot with the first of the next and match the centre and size of the focus (rule 10). In a zoom the focus does not move on screen.
