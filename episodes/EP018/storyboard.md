# EP018 — Beat the Denial: the Backdoor Cut · storyboard.md

## Three panels (docs/TECNICA_VISUAL.md)

Designed from panel 3 backwards. Panel 3 must answer panel 1: on the last image the viewer can point at the answer. Juan's script approval covers these panels; no production without it.

- **Drawable answer:** Take one step out to sell it; when the defender jumps the lane, cut behind him (backdoor) for a bounce pass at the rim.
- **Fixed reference (the ladder):** White ground mark at O1's starting spot (36,50) plus the court/field lines; anchored to the ground, never moves with a player or the camera, in frame from the setup through the explanation.
- **Single variable:** Only what Right wing (DENIED) (O2) does changes; camera, scale, start, every other actor's path and speed are identical until +0 s into the play.
- **Visible stake (the larva):** the question in the headline stays open until the B freeze.

| Panel | Drawing (positions, direction of movement) | VO EN |
|---|---|---|
| 1. The question | Start state. O1 (Ball handler at the top) at (36,50); O2 (Right wing (DENIED)) at (60,84); X2 (Overplays O2 (DENIAL)) at (58,78). Headline on screen from frame 0. | He's denied every time. So stop fighting for the ball. |
| 2. The obstacle (same side, same framing) | A, frozen on the error: O1 (Ball handler at the top) at (36,50); O2 (Right wing (DENIED)) at (52,92); X2 (Overplays O2 (DENIAL)) at (51,86). Movement: O2 pop out → (52,92); X2 deny stay in lane → (51,86); O1 chest pass → (51,86). | He keeps popping out further. The defender stays in the lane, and the pass gets deflected. |
| 3. The proof | B, frozen on the answer: O1 (Ball handler at the top) at (36,50); O2 (Right wing (DENIED)) at (84,60); X2 (Overplays O2 (DENIAL)) at (66,74). Movement: O2 jab step out → (57,88); X2 jump the lane → (55,85); O2 backdoor cut → (84,60); X2 turn and chase → (66,74). | Now he takes one step out. The defender jumps it, and he cuts right behind him. Bounce pass. Open at the rim. |

**Sources:** [Coach Princeton Basketball — Backdoor cut basketball drills](https://coachprincetonbasketball.com/backdoor-cut-basketball-drill/); [Scholar Basketball — Backdoor cut drill (social post)](https://www.facebook.com/scholarbasketball/posts/backdoor-cut-1-defender-denies-the-pass-take-one-step-out2-defender-jumps-the-pa/1819072859946162/)
  
**Simplifications:** Needs an empty baseline area; other offensive players spaced. No made layup shown.
  
**Hardest shot:** S5 B · Step out, then backdoor: the contact frame and the plant foot (no gap between foot and ball, no sliding). See the 4-second rehearsal in `handoff.md`.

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
| O1 | O | Ball handler at the top | 36 | 50 |
| O2 | O | Right wing (DENIED) | 60 | 84 |
| O3 | O | Left wing (spacing) | 60 | 16 |
| O4 | O | Left corner (spacing) | 92 | 6 |
| O5 | O | Big at the left block | 86 | 30 |
| X1 | X | Guards O1 | 42 | 50 |
| X2 | X | Overplays O2 (DENIAL) | 58 | 78 |
| X3 | X | Guards O3 | 62 | 26 |
| X4 | X | Guards O4 | 86 | 12 |
| X5 | X | Guards O5 | 84 | 38 |

Teams: O = Offense (#2F6BFF); X = Defense (#FF7A1A)
Initial state: {"ball_holder": "O1", "ball_position": {"x": 36.6, "y": 50, "z_m": 1.0}, "positions": "players[].initial_position"}

## S1 · Hook: denied · 00.00–03.50 s

**Camera:** overhead_tilted, target (64,60), FOV 50°, OPEN TIGHT: frame 0-1.2 s close-up on the key duel (players fill ~35-40% of frame height, ball visible), then pull out to the tactical framing by 2.0 s; then slow push-in 5%.

**Initial state (key actors):** ball holder O1; O1 (36,50); O2 (60,84); X2 (58,78); ball {'x': 36.6, 'y': 50, 'z_m': 1.0}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 00.20 | highlight | X2 | — | — | 3.3 |  |

**Overlays:**
- hook_headline_xl (screen, 00.00–02.50) → EN: **DENIED?
go behind him**
- label_chip_question (O2, 00.60–03.50) → EN: **STOP FIGHTING?**
- section_chip_top_left_2 (screen, 00.00–03.50) → EN: **DENIED**
- brand_chip_top_left (screen, 00.00–03.50) → EN: **SPORT IQ · BACKDOOR CUT**

**VO EN:** He's denied every time. So stop fighting for the ball.  

**Transition:** cut.  **Audio/SFX:** 0.0 s gym ambience; 3.2 s short riser 0.3 s

## S2 · Setup: the overplay · 03.50–07.50 s

**Camera:** overhead_tilted, target (64,60), FOV 50°, static.

**Initial state (key actors):** ball holder O1; O1 (36,50); O2 (60,84); X2 (58,78); ball {'x': 36, 'y': 50, 'z_m': 1.0}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 03.80 | highlight | X2 | — | — | 3.5 |  |

**Overlays:**
- label_chip_orange_ring (X2, 03.80–07.50) → EN: **OVERPLAY**
- ground_zone_green_translucent (polygon:(70,56)(92,56)(92,76)(70,76), 04.50–07.50) → EN: **EMPTY BEHIND**
- fixed_reference_ground_mark ((36,50), 03.50–07.50)
- section_chip_top_left_2 (screen, 03.50–07.50) → EN: **THE SETUP**
- brand_chip_top_left (screen, 03.50–07.50) → EN: **SPORT IQ · BACKDOOR CUT**

**VO EN:** His defender is in the passing lane, a hand in the way.  

**Transition:** cut.  **Audio/SFX:** —

## S3 · A · Keeps popping out · 07.50–14.00 s

**Camera:** overhead_tilted, target (64,60), FOV 50°, static.

**Initial state (key actors):** ball holder O1; O1 (36,50); O2 (60,84); X2 (58,78); ball {'x': 36, 'y': 50, 'z_m': 1.0}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 07.70 | pop_out | O2 | — | (60,84) → (52,92) | 1.0 |  |
| 07.70 | deny_stay_in_lane | X2 | — | (58,78) → (51,86) | 1.0 |  |
| 08.50 | chest_pass | O1 | X2 | (36,50) → (51,86) | 0.5 | Pass to O2 is deflected by X2. |
| 09.00 | deflection | X2 | — | — | 0.0 | Deflection; ball loose (no fast break shown). |
| 09.20 | freeze_frame | None | — | — | 4.8 | Hold the frame. No outcome is shown. |

**Overlays:**
- red_x_icon_and_ring (X2, 09.20–14.00) → EN: **DEFLECTED**
- fixed_reference_ground_mark ((36,50), 07.50–14.00)
- section_chip_top_left_2 (screen, 07.50–14.00) → EN: **A · FIGHT FOR IT**
- brand_chip_top_left (screen, 07.50–14.00) → EN: **SPORT IQ · BACKDOOR CUT**

**VO EN:** He keeps popping out further. The defender stays in the lane, and the pass gets deflected.  

**Transition:** rewind_effect.  **Audio/SFX:** 8.5 s pass; 9.0 s slap; 9.2 s freeze click + short negative tone

## S4 · Reset: same denial · 14.00–16.00 s

**Camera:** overhead_tilted, target (64,60), FOV 50°, ease back to the setup framing.

**Initial state (key actors):** ball holder X2; O1 (36,50); O2 (52,92); X2 (51,86); ball {'x': 51, 'y': 86, 'z_m': 1.0}

**Rewind restore:** ends exactly on `restore_state_at_end` (master time 0.0 s).

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 14.00 | rewind | None | — | — | 2.0 | Reverse the previous motion at ~4x with rewind treatment (desaturate 40%, chevrons) and end EXACTLY on restore_state_at_end (state at master time 0.0 s). |

**Overlays:**
- rewind_chevrons_center (screen, 14.00–16.00) → EN: **SAME DENIAL**
- fixed_reference_ground_mark ((36,50), 14.00–16.00)
- section_chip_top_left_2 (screen, 14.00–16.00) → EN: **RESET**
- brand_chip_top_left (screen, 14.00–16.00) → EN: **SPORT IQ · BACKDOOR CUT**

**VO EN:** Same denial.  

**Transition:** cut.  **Audio/SFX:** 14.0 s rewind whoosh (original/licensed)

## S5 · B · Step out, then backdoor · 16.00–24.00 s

**Camera:** overhead_tilted, target (64,60), FOV 50°, static.

**Initial state (key actors):** ball holder O1; O1 (36,50); O2 (60,84); X2 (58,78); ball {'x': 36.6, 'y': 50, 'z_m': 1.0}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 16.00 | jab_step_out | O2 | — | (60,84) → (57,88) | 0.5 | Sells the pop-out. |
| 16.10 | jump_the_lane | X2 | — | (58,78) → (55,85) | 0.5 | X2 bites. |
| 16.70 | backdoor_cut | O2 | — | (57,88) → (84,60) | 1.2 | Hard cut behind X2, baseline side, to the rim. |
| 16.90 | turn_and_chase | X2 | — | (55,85) → (66,74) | 1.0 | Late. |
| 17.30 | bounce_pass | O1 | O2 | (36,50) → (84,60) | 0.6 | Bounce pass leading O2 to the rim. |
| 18.00 | freeze_frame | None | — | — | 6.0 | Freeze on the catch. No layup shown. |

**Overlays:**
- run_line_dashed_green (O2 cut, 18.00–24.00)
- pass_line_solid_white (O1->O2 bounce, 18.00–24.00)
- label_chip_green_check (O2, 18.00–24.00) → EN: **OPEN AT THE RIM**
- fixed_reference_ground_mark ((36,50), 16.00–24.00)
- section_chip_top_left_2 (screen, 16.00–24.00) → EN: **B · BACKDOOR**
- brand_chip_top_left (screen, 16.00–24.00) → EN: **SPORT IQ · BACKDOOR CUT**

**VO EN:** Now he takes one step out. The defender jumps it, and he cuts right behind him. Bounce pass. Open at the rim.  

**Transition:** flash_to_freeze.  **Audio/SFX:** 17.3 s bounce pass; 18.0 s freeze click

## S6 · Why: denial leaves space behind · 24.00–30.00 s

**Camera:** overhead_tilted, target (64,60), FOV 50°, slow 6-degree orbit.

**Initial state (key actors):** ball holder O1; O1 (36,50); O2 (57,88); X2 (55,85); ball {'x': 36, 'y': 50, 'z_m': 1.0}. Freeze of master time 16.6 s.

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 24.20 | highlight | X2 | — | — | 5.5 |  |

**Overlays:**
- label_chip_orange (X2, 24.20–30.00) → EN: **FACING THE BALL**
- ground_zone_green_translucent (polygon:(66,58)(90,58)(90,80)(66,80), 25.20–30.00) → EN: **SPACE BEHIND**
- fixed_reference_ground_mark ((36,50), 24.00–30.00)
- section_chip_top_left_2 (screen, 24.00–30.00) → EN: **WHY**
- brand_chip_top_left (screen, 24.00–30.00) → EN: **SPORT IQ · BACKDOOR CUT**

**VO EN:** The harder he denies the pass, the more space he leaves behind him.  

**Transition:** dark_dissolve_0.4s.  **Audio/SFX:** 24.0 s freeze click + ambience ducks -12 dB

## S7 · Rule card + CTA · 30.00–38.50 s

**Camera:** overhead_tilted, target (64,60), FOV 50°, static; frozen pitch blurred behind 80% dark overlay.

**Initial state (key actors):** ball holder O2; O1 (36,50); O2 (84,60); X2 (66,74); ball {'x': 84, 'y': 60, 'z_m': 1.0}. Freeze of master time 24.0 s.

**Overlays:**
- title_card (screen, 30.10–38.50) → EN: **BACKDOOR CUT**
- rule_line_1 (screen, 30.50–38.50) → EN: **Overplayed? Go backdoor**
- rule_line_2 (screen, 31.30–38.50) → EN: **Step out, then cut behind**
- cta_chip (screen, 32.80–35.00) → EN: **Fight for the ball or go backdoor?**
- follow_cta_card (screen, 35.00–38.50) → EN: **FOLLOW · NEW PLAY TUE · THU · SAT**
- section_chip_top_left_2 (screen, 30.00–38.50) → EN: **KEY PRINCIPLE**
- brand_chip_top_left (screen, 30.00–38.50) → EN: **SPORT IQ · BACKDOOR CUT**

**VO EN:** Overplayed? Go backdoor. Would you fight for the ball, or go behind him? Follow for a new play every Tuesday, Thursday and Saturday.  

**Transition:** end.  **Audio/SFX:** 30.5 s soft UI tick per rule line

## Risks per scene

- **S4:** Must end in the exact S2 state.

## Per-shot notes (gaze, motion, sound, cut)

| Shot | Dur | Framing | Gaze starts → ends | What moves | What stays fixed | Sound | Why we cut |
|---|---|---|---|---|---|---|---|
| S1 | 3.5 s | overhead_tilted, OPEN TIGHT: frame 0-1.2 s close-up on the key duel (players fill ~35-4 | X2 → X2 | nothing (still) | ground mark + lines; whole frame (still) | gym ambience; short riser 0.3 s | The question is on screen; cut to the setup so the viewer sees what is at stake. |
| S2 | 4.0 s | overhead_tilted, static | X2 → X2 | nothing (still) | ground mark + lines; whole frame (still) | VO + ambience | The setup is known; cut to option A to show the obstacle. |
| S3 | 6.5 s | overhead_tilted, static | O2 → X2 | O1, O2, X2 | ground mark + lines; freeze at the end | pass; slap; freeze click + short negative tone | A ends frozen on the error; the open question is 'what if...?', so rewind. |
| S4 | 2.0 s | overhead_tilted, ease back to the setup framing | X2 → X2 | nothing (still) | ground mark + lines; whole frame (still) | rewind whoosh (original/licensed) | Back on the identical start, so only the variable can explain the difference. |
| S5 | 8.0 s | overhead_tilted, static | O2 → O2 | O1, O2, X2 | ground mark + lines; freeze at the end | bounce pass; freeze click | B ends frozen on the answer; cut to explain why while the image stays. |
| S6 | 6.0 s | overhead_tilted, slow 6-degree orbit | X2 → X2 | nothing (still) | ground mark + lines; whole frame (still) | freeze click + ambience ducks -12 dB | The 'why' is answered; cut to the rule. |
| S7 | 8.5 s | overhead_tilted, static; frozen pitch blurred behind 80% dark overlay | O2 → O2 | nothing (still) | ground mark + lines; whole frame (still) | soft UI tick per rule line | End: rule + follow card. |

Cuts: overlap the last frame of a shot with the first of the next and match the centre and size of the focus (rule 10). In a zoom the focus does not move on screen.
