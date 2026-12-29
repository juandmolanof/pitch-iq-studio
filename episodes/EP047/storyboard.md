# EP047 — Four Verticals: Four Runners, Three Deep · storyboard.md

## Three panels (docs/TECNICA_VISUAL.md)

Designed from panel 3 backwards. Panel 3 must answer panel 1: on the last image the viewer can point at the answer. Juan's script approval covers these panels; no production without it.

- **Drawable answer:** All four receivers go vertical; the middle safety can only take one seam, so the quarterback throws to the other.
- **Fixed reference (the ladder):** White ground mark at O10's starting spot (29.5,72) plus the court/field lines; anchored to the ground, never moves with a player or the camera, in frame from the setup through the explanation.
- **Single variable:** Only what Slot right (O10) does changes; camera, scale, start, every other actor's path and speed are identical until +0.3 s into the play.
- **Visible stake (the larva):** the question in the headline stays open until the B freeze.

| Panel | Drawing (positions, direction of movement) | VO EN |
|---|---|---|
| 1. The question | Start state. O10 (Slot right) at (29.5,72); D9 (Safety (deep middle third)) at (55,50); O1 (Quarterback (shotgun)) at (20,50). Headline on screen from frame 0. | Three defenders deep. Four receivers running at them. |
| 2. The obstacle (same side, same framing) | A, frozen on the error: O10 (Slot right) at (40,82); D9 (Safety (deep middle third)) at (58,50); O1 (Quarterback (shotgun)) at (16,50). Movement: O5 snap → (20,50); O8 go route → (60,10); O9 go route → (60,90); D7 bail deep third → (62,12). | Only two receivers go deep. Three defenders cover them easily. |
| 3. The proof | B, frozen on the answer: O10 (Slot right) at (62,70); D9 (Safety (deep middle third)) at (60,40); O1 (Quarterback (shotgun)) at (16,50). Movement: O5 snap → (20,50); O8 go route → (60,10); O9 go route → (60,90); D7 bail deep third → (62,12). | Now all four go deep. The middle safety can only take one seam, so the ball goes to the other. |

**Sources:** [BlitzPlaybook — Football coverages explained](https://blitzplaybook.com/coverages); [r/MaddenUltimateTeam — Passing concepts vs coverages](https://www.reddit.com/r/MaddenUltimateTeam/comments/vxpmy7/looking_to_better_understand_what_passing/)
  
**Simplifications:** Freeze as the ball arrives; no catch-and-hit or touchdown shown.
  
**Hardest shot:** S5 B · Four deep: the contact frame and the plant foot (no gap between foot and ball, no sliding). See the 4-second rehearsal in `handoff.md`.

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
| O11 | O | Slot left | 29.5 | 28 |
| O10 | O | Slot right | 29.5 | 72 |
| O9 | O | Wide receiver right | 30 | 90 |
| D1 | D | Defensive end | 31.5 | 40 |
| D2 | D | Defensive tackle | 31.5 | 47 |
| D3 | D | Defensive tackle | 31.5 | 53 |
| D4 | D | Defensive end | 31.5 | 60 |
| D5 | D | Linebacker (hook) | 38 | 50 |
| D10 | D | Curl/flat left | 36 | 24 |
| D11 | D | Curl/flat right | 36 | 76 |
| D7 | D | Cornerback (deep third left) | 37 | 10 |
| D8 | D | Cornerback (deep third right) | 37 | 90 |
| D9 | D | Safety (deep middle third) | 55 | 50 |

Teams: O = Offense (#2F6BFF); D = Defense (#FF7A1A)
Initial state: {"ball_holder": "O5", "ball_position": {"x": 29.5, "y": 50, "z_m": 1.0}, "positions": "players[].initial_position"}

## S1 · Hook: do the math · 00.00–03.50 s

**Camera:** all22_high, target (45,50), FOV 60°, OPEN TIGHT: frame 0-1.2 s close-up on the key duel (players fill ~35-40% of frame height, ball visible), then pull out to the tactical framing by 2.0 s; then slow push-in 5%.

**Initial state (key actors):** ball holder O5; O10 (29.5,72); D9 (55,50); O1 (20,50); ball {'x': 29.5, 'y': 50, 'z_m': 1.0}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 00.20 | highlight | D9 | — | — | 3.3 |  |

**Overlays:**
- hook_headline_xl (screen, 00.00–02.50) → EN: **3 DEEP v 4
do the math**
- count_chip_white (screen, 00.60–03.50) → EN: **3 v 4**
- section_chip_top_left_2 (screen, 00.00–03.50) → EN: **DO THE MATH**
- brand_chip_top_left (screen, 00.00–03.50) → EN: **SPORT IQ · FOUR VERTS**

**VO EN:** Three defenders deep. Four receivers running at them.  

**Transition:** cut.  **Audio/SFX:** 0.0 s stadium ambience; 3.2 s short riser 0.3 s

## S2 · Setup: Cover 3 · 03.50–07.00 s

**Camera:** all22_high, target (45,50), FOV 60°, static.

**Initial state (key actors):** ball holder O5; O10 (29.5,72); D9 (55,50); O1 (20,50); ball {'x': 29, 'y': 50, 'z_m': 1.0}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 03.80 | highlight | D9 | — | — | 3.0 |  |

**Overlays:**
- deep_thirds_orange (x 55-80, 03.50–07.00) → EN: **THIRD · THIRD · THIRD**
- fixed_reference_ground_mark ((29.5,72), 03.50–07.00)
- section_chip_top_left_2 (screen, 03.50–07.00) → EN: **THE SETUP**
- brand_chip_top_left (screen, 03.50–07.00) → EN: **SPORT IQ · FOUR VERTS**

**VO EN:** Cover 3: three defenders, each guarding a deep third.  

**Transition:** cut.  **Audio/SFX:** —

## S3 · A · Two deep · 07.00–13.50 s

**Camera:** all22_high, target (45,50), FOV 60°, static.

**Initial state (key actors):** ball holder O5; O10 (29.5,72); D9 (55,50); O1 (20,50); ball {'x': 29, 'y': 50, 'z_m': 1.0}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 07.20 | snap | O5 | O1 | (29,50) → (20,50) | 0.3 |  |
| 07.30 | go_route | O8 | — | (30,10) → (60,10) | 1.8 |  |
| 07.30 | go_route | O9 | — | (30,90) → (60,90) | 1.8 |  |
| 07.30 | bail_deep_third | D7 | — | (37,10) → (62,12) | 1.8 |  |
| 07.30 | bail_deep_third | D8 | — | (37,90) → (62,88) | 1.8 |  |
| 07.30 | out_route | O11 | — | (29.5,28) → (40,18) | 1.0 |  |
| 07.30 | out_route | O10 | — | (29.5,72) → (40,82) | 1.0 |  |
| 07.30 | flat | D10 | — | (36,24) → (40,20) | 1.0 |  |
| 07.30 | flat | D11 | — | (36,76) → (40,80) | 1.0 |  |
| 07.30 | deep_middle | D9 | — | (55,50) → (58,50) | 1.2 |  |
| 07.50 | drop | O1 | — | (20,50) → (16,50) | 0.6 |  |
| 09.20 | freeze_frame | None | — | — | 4.3 | Every route covered. |

**Overlays:**
- red_x_icon_and_ring (screen, 09.20–13.50) → EN: **ALL COVERED**
- fixed_reference_ground_mark ((29.5,72), 07.00–13.50)
- section_chip_top_left_2 (screen, 07.00–13.50) → EN: **A · TWO DEEP**
- brand_chip_top_left (screen, 07.00–13.50) → EN: **SPORT IQ · FOUR VERTS**

**VO EN:** Only two receivers go deep. Three defenders cover them easily.  

**Transition:** rewind_effect.  **Audio/SFX:** 7.2 s snap; 9.2 s freeze click + short negative tone

## S4 · Reset: same start · 13.50–15.50 s

**Camera:** all22_high, target (45,50), FOV 60°, ease back to the setup framing.

**Initial state (key actors):** ball holder O1; O10 (40,82); D9 (58,50); O1 (16,50); ball {'x': 16, 'y': 50, 'z_m': 1.0}

**Rewind restore:** ends exactly on `restore_state_at_end` (master time 0.0 s).

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 13.50 | rewind | None | — | — | 2.0 | Reverse the previous motion at ~4x with rewind treatment (desaturate 40%, chevrons) and end EXACTLY on restore_state_at_end (state at master time 0.0 s). |

**Overlays:**
- rewind_chevrons_center (screen, 13.50–15.50) → EN: **SAME START**
- fixed_reference_ground_mark ((29.5,72), 13.50–15.50)
- section_chip_top_left_2 (screen, 13.50–15.50) → EN: **RESET**
- brand_chip_top_left (screen, 13.50–15.50) → EN: **SPORT IQ · FOUR VERTS**

**VO EN:** Same start.  

**Transition:** cut.  **Audio/SFX:** 13.5 s rewind whoosh (original/licensed)

## S5 · B · Four deep · 15.50–23.00 s

**Camera:** all22_high, target (45,50), FOV 60°, static.

**Initial state (key actors):** ball holder O5; O10 (29.5,72); D9 (55,50); O1 (20,50); ball {'x': 29.5, 'y': 50, 'z_m': 1.0}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 15.70 | snap | O5 | O1 | (29,50) → (20,50) | 0.3 |  |
| 15.80 | go_route | O8 | — | (30,10) → (60,10) | 1.8 |  |
| 15.80 | go_route | O9 | — | (30,90) → (60,90) | 1.8 |  |
| 15.80 | bail_deep_third | D7 | — | (37,10) → (62,12) | 1.8 |  |
| 15.80 | bail_deep_third | D8 | — | (37,90) → (62,88) | 1.8 |  |
| 15.80 | seam | O11 | — | (29.5,28) → (62,30) | 1.9 |  |
| 15.80 | seam | O10 | — | (29.5,72) → (62,70) | 1.9 |  |
| 15.80 | lean_to_seam | D9 | — | (55,50) → (60,40) | 1.5 |  |
| 15.80 | curl_drop | D10 | — | (36,24) → (42,26) | 1.0 |  |
| 15.80 | curl_drop | D11 | — | (36,76) → (42,74) | 1.0 |  |
| 16.00 | drop | O1 | — | (20,50) → (16,50) | 0.6 |  |
| 17.40 | throw | O1 | O10 | (16,50) → (62,70) | 1.0 |  |
| 18.20 | freeze_frame | None | — | — | 4.8 | Ball arriving in the right seam. |

**Overlays:**
- deep_thirds_orange (x 55-80, 16.50–23.00)
- pass_arc_white (O1->O10, 18.20–23.00)
- label_chip_green_check (O10, 18.20–23.00) → EN: **OPEN SEAM**
- fixed_reference_ground_mark ((29.5,72), 15.50–23.00)
- section_chip_top_left_2 (screen, 15.50–23.00) → EN: **B · FOUR DEEP**
- brand_chip_top_left (screen, 15.50–23.00) → EN: **SPORT IQ · FOUR VERTS**

**VO EN:** Now all four go deep. The middle safety can only take one seam, so the ball goes to the other.  

**Transition:** flash_to_freeze.  **Audio/SFX:** 15.7 s snap; 17.4 s throw; 18.2 s freeze click

## S6 · Why: three can't cover four · 23.00–29.00 s

**Camera:** all22_high, target (45,50), FOV 60°, slow 6-degree orbit.

**Initial state (key actors):** ball holder O1; O10 (55.16,70.42); D9 (60,40); O1 (16,50); ball {'x': 16, 'y': 50, 'z_m': 1.0}. Freeze of master time 17.3 s.

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 23.20 | highlight | D9 | — | — | 5.5 |  |

**Overlays:**
- split_arrows_orange (D9, 23.20–29.00) → EN: **ONE SEAM ONLY**
- fixed_reference_ground_mark ((29.5,72), 23.00–29.00)
- section_chip_top_left_2 (screen, 23.00–29.00) → EN: **WHY**
- brand_chip_top_left (screen, 23.00–29.00) → EN: **SPORT IQ · FOUR VERTS**

**VO EN:** Three can't cover four. Watch the middle safety, and throw away from him.  

**Transition:** dark_dissolve_0.4s.  **Audio/SFX:** 23.0 s freeze click + ambience ducks -12 dB

## S7 · Rule card + CTA · 29.00–37.50 s

**Camera:** all22_high, target (45,50), FOV 60°, static; frozen pitch blurred behind 80% dark overlay.

**Initial state (key actors):** ball holder O10; O10 (62,70); D9 (60,40); O1 (16,50); ball {'x': 62, 'y': 70, 'z_m': 1.0}. Freeze of master time 23.0 s.

**Overlays:**
- title_card (screen, 29.10–37.50) → EN: **FOUR VERTICALS**
- rule_line_1 (screen, 29.50–37.50) → EN: **Send four deep**
- rule_line_2 (screen, 30.30–37.50) → EN: **Throw away from the safety**
- cta_chip (screen, 31.80–34.00) → EN: **Which seam would you throw?**
- follow_cta_card (screen, 34.00–37.50) → EN: **FOLLOW · NEW PLAY TUE · THU · SAT**
- section_chip_top_left_2 (screen, 29.00–37.50) → EN: **KEY PRINCIPLE**
- brand_chip_top_left (screen, 29.00–37.50) → EN: **SPORT IQ · FOUR VERTS**

**VO EN:** Four deep against three. Which seam would you throw? Follow for a new play every Tuesday, Thursday and Saturday.  

**Transition:** end.  **Audio/SFX:** 29.5 s soft UI tick per rule line

## Risks per scene

- **S4:** Must end in the exact S2 state.

## Per-shot notes (gaze, motion, sound, cut)

| Shot | Dur | Framing | Gaze starts → ends | What moves | What stays fixed | Sound | Why we cut |
|---|---|---|---|---|---|---|---|
| S1 | 3.5 s | all22_high, OPEN TIGHT: frame 0-1.2 s close-up on the key duel (players fill ~35-4 | D9 → D9 | nothing (still) | ground mark + lines; whole frame (still) | stadium ambience; short riser 0.3 s | The question is on screen; cut to the setup so the viewer sees what is at stake. |
| S2 | 3.5 s | all22_high, static | D9 → D9 | nothing (still) | ground mark + lines; whole frame (still) | VO + ambience | The setup is known; cut to option A to show the obstacle. |
| S3 | 6.5 s | all22_high, static | O5 → O1 | D10, D11, D7, D8, D9, O1, O10, O11, O5, O8, O9 | ground mark + lines; freeze at the end | snap; freeze click + short negative tone | A ends frozen on the error; the open question is 'what if...?', so rewind. |
| S4 | 2.0 s | all22_high, ease back to the setup framing | O1 → O1 | nothing (still) | ground mark + lines; whole frame (still) | rewind whoosh (original/licensed) | Back on the identical start, so only the variable can explain the difference. |
| S5 | 7.5 s | all22_high, static | O5 → O10 | D10, D11, D7, D8, D9, O1, O10, O11, O5, O8, O9 | ground mark + lines; freeze at the end | snap; throw; freeze click | B ends frozen on the answer; cut to explain why while the image stays. |
| S6 | 6.0 s | all22_high, slow 6-degree orbit | D9 → D9 | nothing (still) | ground mark + lines; whole frame (still) | freeze click + ambience ducks -12 dB | The 'why' is answered; cut to the rule. |
| S7 | 8.5 s | all22_high, static; frozen pitch blurred behind 80% dark overlay | O10 → O10 | nothing (still) | ground mark + lines; whole frame (still) | soft UI tick per rule line | End: rule + follow card. |

Cuts: overlap the last frame of a shot with the first of the next and match the centre and size of the focus (rule 10). In a zoom the focus does not move on screen.
