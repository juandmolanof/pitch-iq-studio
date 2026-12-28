# EP024 — The Middle Screen: Let Them Rush · storyboard.md

## Three panels (docs/TECNICA_VISUAL.md)

Designed from panel 3 backwards. Panel 3 must answer panel 1: on the last image the viewer can point at the answer. Juan's script approval covers these panels; no production without it.

- **Drawable answer:** Sell a normal drop, let the rushers run upfield past the back, then loft the ball over them; interior linemen release and lead through the middle.
- **Fixed reference (the ladder):** White ground mark at O1's starting spot (20,50) plus the court/field lines; anchored to the ground, never moves with a player or the camera, in frame from the setup through the explanation.
- **Single variable:** Only the timing of the screen (quarterback and back): throw at once or wait; snap, camera, the four rushers and the linemen are identical.
- **Visible stake (the larva):** the question in the headline stays open until the B freeze.

| Panel | Drawing (positions, direction of movement) | VO EN |
|---|---|---|
| 1. The question | Start state. O1 (Quarterback (shotgun)) at (20,50); O2 (Running back (SCREEN)) at (20,56); D2 (Defensive tackle) at (31.5,47). Headline on screen from frame 0. | Their rush is coming hard. What if you let them in? |
| 2. The obstacle (same side, same framing) | A, frozen on the error: O1 (Quarterback (shotgun)) at (18,50); O2 (Running back (SCREEN)) at (22,54); D2 (Defensive tackle) at (16,47). Movement: O5 snap → (20,50); D3 rush upfield → (16,53); D2 rush upfield → (16,47); D1 rush → (17,42). | He throws too early. The rushers are still in the way. |
| 3. The proof | B, frozen on the answer: O1 (Quarterback (shotgun)) at (13,50); O2 (Running back (SCREEN)) at (23,55); D2 (Defensive tackle) at (16,47). Movement: O5 snap → (20,50); D3 rush upfield → (16,53); D2 rush upfield → (16,47); D1 rush → (17,42). | Now he sells the drop and waits. The rush runs past, the linemen release, and he lifts it over. |

**Sources:** [CoachYouths — Middle Screen](https://www.footballplaybookdesigner.com/library/article/middle-screen); [CoachYouths — How to Defend Screen Plays](https://www.footballplaybookdesigner.com/library/article/how-to-defend-screen-plays)
  
**Simplifications:** Concept described as in the coaching source (counter to aggressive rushes; common youth mistake: throwing too early). No yardage, no tackle, no touchdown shown.
  
**Hardest shot:** S5 B · Wait, then lift it: the contact frame and the plant foot (no gap between foot and ball, no sliding). See the 4-second rehearsal in `handoff.md`.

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
| O2 | O | Running back (SCREEN) | 20 | 56 |
| O3 | O | Left tackle | 29 | 42 |
| O4 | O | Left guard | 29 | 46 |
| O5 | O | Center | 29 | 50 |
| O6 | O | Right guard | 29 | 54 |
| O7 | O | Right tackle | 29 | 58 |
| O8 | O | Wide receiver left | 30 | 10 |
| O9 | O | Wide receiver right | 30 | 90 |
| O10 | O | Slot right | 29.5 | 76 |
| O11 | O | Slot left | 29.5 | 26 |
| D1 | D | Defensive end | 31.5 | 40 |
| D2 | D | Defensive tackle | 31.5 | 47 |
| D3 | D | Defensive tackle | 31.5 | 53 |
| D4 | D | Defensive end | 31.5 | 60 |
| D5 | D | Linebacker | 38 | 46 |
| D6 | D | Linebacker | 38 | 58 |
| D7 | D | Cornerback left | 36 | 10 |
| D8 | D | Cornerback right | 36 | 90 |
| D9 | D | Safety | 52 | 40 |
| D10 | D | Safety | 52 | 66 |

Teams: O = Offense (#2F6BFF); D = Defense (#FF7A1A)
Initial state: {"ball_holder": "O5", "ball_position": {"x": 29.5, "y": 50, "z_m": 1.0}, "positions": "players[].initial_position"}

## S1 · Hook: let them in · 00.00–03.50 s

**Camera:** all22_high, target (26,52), FOV 54°, OPEN TIGHT: frame 0-1.2 s close-up on the key duel (players fill ~35-40% of frame height, ball visible), then pull out to the tactical framing by 2.0 s; then slow push-in 5%.

**Initial state (key actors):** ball holder O5; O1 (20,50); O2 (20,56); D2 (31.5,47); D3 (31.5,53); ball {'x': 29.5, 'y': 50, 'z_m': 1.0}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 00.20 | highlight | D3 | — | — | 3.3 |  |

**Overlays:**
- hook_headline_xl (screen, 00.00–02.50) → EN: **LET THEM COME
then screen**
- label_chip_orange_ring (D2,D3, 00.60–03.50) → EN: **THE RUSH**
- section_chip_top_left_2 (screen, 00.00–03.50) → EN: **SCREEN**
- brand_chip_top_left (screen, 00.00–03.50) → EN: **SPORT IQ · SCREEN**

**VO EN:** Their rush is coming hard. What if you let them in?  

**Transition:** cut.  **Audio/SFX:** 0.0 s stadium ambience; 3.2 s short riser 0.3 s

## S2 · Setup: the bait · 03.50–07.00 s

**Camera:** all22_high, target (26,52), FOV 54°, static.

**Initial state (key actors):** ball holder O5; O1 (20,50); O2 (20,56); D2 (31.5,47); D3 (31.5,53); ball {'x': 29, 'y': 50, 'z_m': 1.0}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 03.80 | highlight | O1 | — | — | 3.0 |  |

**Overlays:**
- arrow_orange (D1-D4 -> O1, 03.80–07.00)
- fixed_reference_ground_mark ((20,50), 03.50–07.00)
- section_chip_top_left_2 (screen, 03.50–07.00) → EN: **THE SETUP**
- brand_chip_top_left (screen, 03.50–07.00) → EN: **SPORT IQ · SCREEN**

**VO EN:** Four rushers want the quarterback. That's the bait.  

**Transition:** cut.  **Audio/SFX:** —

## S3 · A · Too early · 07.00–13.50 s

**Camera:** all22_high, target (26,52), FOV 54°, static.

**Initial state (key actors):** ball holder O5; O1 (20,50); O2 (20,56); D2 (31.5,47); D3 (31.5,53); ball {'x': 29, 'y': 50, 'z_m': 1.0}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 07.20 | snap | O5 | O1 | (29,50) → (20,50) | 0.3 |  |
| 07.30 | rush_upfield | D3 | — | (31.5,53) → (16,53) | 1.4 |  |
| 07.30 | rush_upfield | D2 | — | (31.5,47) → (16,47) | 1.4 |  |
| 07.30 | rush | D1 | — | (31.5,40) → (17,42) | 1.4 |  |
| 07.30 | rush | D4 | — | (31.5,60) → (17,60) | 1.4 |  |
| 07.50 | drop | O1 | — | (20,50) → (18,50) | 0.4 |  |
| 07.50 | screen_release | O2 | — | (20,56) → (22,54) | 0.5 |  |
| 07.90 | throw | O1 | O2 | (18,50) → (22,54) | 0.5 |  |
| 08.10 | freeze_frame | None | — | — | 5.4 | Freeze with the ball in the air and D3 in the lane. |

**Overlays:**
- pass_line_solid_white (O1->O2, 08.10–13.50)
- red_x_icon_and_ring (D3, 08.10–13.50) → EN: **TOO EARLY**
- fixed_reference_ground_mark ((20,50), 07.00–13.50)
- section_chip_top_left_2 (screen, 07.00–13.50) → EN: **A · TOO EARLY**
- brand_chip_top_left (screen, 07.00–13.50) → EN: **SPORT IQ · SCREEN**

**VO EN:** He throws too early. The rushers are still in the way.  

**Transition:** rewind_effect.  **Audio/SFX:** 7.2 s snap; 7.9 s throw; 8.1 s freeze click + short negative tone

## S4 · Reset: same start · 13.50–15.50 s

**Camera:** all22_high, target (26,52), FOV 54°, ease back to the setup framing.

**Initial state (key actors):** ball holder O2; O1 (18,50); O2 (22,54); D2 (16,47); D3 (16,53); ball {'x': 22, 'y': 54, 'z_m': 1.0}

**Rewind restore:** ends exactly on `restore_state_at_end` (master time 0.0 s).

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 13.50 | rewind | None | — | — | 2.0 | Reverse the previous motion at ~4x with rewind treatment (desaturate 40%, chevrons) and end EXACTLY on restore_state_at_end (state at master time 0.0 s). |

**Overlays:**
- rewind_chevrons_center (screen, 13.50–15.50) → EN: **SAME START**
- fixed_reference_ground_mark ((20,50), 13.50–15.50)
- section_chip_top_left_2 (screen, 13.50–15.50) → EN: **RESET**
- brand_chip_top_left (screen, 13.50–15.50) → EN: **SPORT IQ · SCREEN**

**VO EN:** Same start.  

**Transition:** cut.  **Audio/SFX:** 13.5 s rewind whoosh (original/licensed)

## S5 · B · Wait, then lift it · 15.50–23.00 s

**Camera:** all22_high, target (26,52), FOV 54°, static.

**Initial state (key actors):** ball holder O5; O1 (20,50); O2 (20,56); D2 (31.5,47); D3 (31.5,53); ball {'x': 29.5, 'y': 50, 'z_m': 1.0}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 15.70 | snap | O5 | O1 | (29,50) → (20,50) | 0.3 |  |
| 15.80 | rush_upfield | D3 | — | (31.5,53) → (16,53) | 1.4 |  |
| 15.80 | rush_upfield | D2 | — | (31.5,47) → (16,47) | 1.4 |  |
| 15.80 | rush | D1 | — | (31.5,40) → (17,42) | 1.4 |  |
| 15.80 | rush | D4 | — | (31.5,60) → (17,60) | 1.4 |  |
| 16.00 | sell_deep_drop | O1 | — | (20,50) → (13,50) | 0.9 |  |
| 16.50 | release_lead | O5 | — | (29,50) → (31,50) | 0.8 |  |
| 16.50 | release_lead | O4 | — | (29,46) → (30,46) | 0.8 |  |
| 16.50 | release_lead | O6 | — | (29,54) → (30,58) | 0.8 |  |
| 16.70 | delay_and_settle | O2 | — | (20,56) → (23,55) | 0.6 |  |
| 17.30 | throw | O1 | O2 | (13,50) → (23,55) | 0.5 | Touch pass lofted over the rushers. |
| 17.90 | freeze_frame | None | — | — | 5.1 | Freeze on the catch, blockers in front. |

**Overlays:**
- arrow_blue_dribble (O4,O5,O6, 17.90–23.00) → EN: **RELEASE**
- pass_arc_white (O1->O2, 17.90–23.00)
- label_chip_green_check (O2, 17.90–23.00) → EN: **BLOCKERS IN FRONT**
- fixed_reference_ground_mark ((20,50), 15.50–23.00)
- section_chip_top_left_2 (screen, 15.50–23.00) → EN: **B · LET THEM RUSH**
- brand_chip_top_left (screen, 15.50–23.00) → EN: **SPORT IQ · SCREEN**

**VO EN:** Now he sells the drop and waits. The rush runs past, the linemen release, and he lifts it over.  

**Transition:** flash_to_freeze.  **Audio/SFX:** 15.7 s snap; 17.3 s soft throw; 17.9 s freeze click

## S6 · Why: they ran past · 23.00–29.00 s

**Camera:** all22_high, target (26,52), FOV 54°, slow 6-degree orbit.

**Initial state (key actors):** ball holder O2; O1 (13,50); O2 (23,55); D2 (16,47); D3 (16,53); ball {'x': 23, 'y': 55, 'z_m': 1.0}. Freeze of master time 17.8 s.

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 23.20 | highlight | O2 | — | — | 5.5 |  |

**Overlays:**
- ground_zone_green_translucent (polygon:(22,44)(34,44)(34,62)(22,62), 23.20–29.00) → EN: **SPACE THEY LEFT**
- source_chip_small (screen, 24.60–29.00) → EN: **CoachYouths · Middle Screen**
- fixed_reference_ground_mark ((20,50), 23.00–29.00)
- section_chip_top_left_2 (screen, 23.00–29.00) → EN: **WHY**
- brand_chip_top_left (screen, 23.00–29.00) → EN: **SPORT IQ · SCREEN**

**VO EN:** The harder they rush, the more space they leave behind them.  

**Transition:** dark_dissolve_0.4s.  **Audio/SFX:** 23.0 s freeze click + ambience ducks -12 dB

## S7 · Rule card + CTA · 29.00–37.50 s

**Camera:** all22_high, target (26,52), FOV 54°, static; frozen pitch blurred behind 80% dark overlay.

**Initial state (key actors):** ball holder O2; O1 (13,50); O2 (23,55); D2 (16,47); D3 (16,53); ball {'x': 23, 'y': 55, 'z_m': 1.0}. Freeze of master time 23.0 s.

**Overlays:**
- title_card (screen, 29.10–37.50) → EN: **LET THEM RUSH**
- rule_line_1 (screen, 29.50–37.50) → EN: **Sell the drop, invite the rush**
- rule_line_2 (screen, 30.30–37.50) → EN: **Wait, then lift it over**
- cta_chip (screen, 31.80–34.00) → EN: **Screen: throw early or wait for the rush?**
- follow_cta_card (screen, 34.00–37.50) → EN: **FOLLOW · NEW PLAY TUE · THU · SAT**
- section_chip_top_left_2 (screen, 29.00–37.50) → EN: **KEY PRINCIPLE**
- brand_chip_top_left (screen, 29.00–37.50) → EN: **SPORT IQ · SCREEN**

**VO EN:** Patience creates the screen. Throw early, or wait for the rush? Follow for a new play every Tuesday, Thursday and Saturday.  

**Transition:** end.  **Audio/SFX:** 29.5 s soft UI tick per rule line

## Risks per scene

- **S4:** Must end in the exact S2 state.

## Per-shot notes (gaze, motion, sound, cut)

| Shot | Dur | Framing | Gaze starts → ends | What moves | What stays fixed | Sound | Why we cut |
|---|---|---|---|---|---|---|---|
| S1 | 3.5 s | all22_high, OPEN TIGHT: frame 0-1.2 s close-up on the key duel (players fill ~35-4 | D3 → D3 | nothing (still) | ground mark + lines; whole frame (still) | stadium ambience; short riser 0.3 s | The question is on screen; cut to the setup so the viewer sees what is at stake. |
| S2 | 3.5 s | all22_high, static | O1 → O1 | nothing (still) | ground mark + lines; whole frame (still) | VO + ambience | The setup is known; cut to option A to show the obstacle. |
| S3 | 6.5 s | all22_high, static | O5 → O2 | D1, D2, D3, D4, O1, O2, O5 | ground mark + lines; freeze at the end | snap; throw; freeze click + short negative tone | A ends frozen on the error; the open question is 'what if...?', so rewind. |
| S4 | 2.0 s | all22_high, ease back to the setup framing | O2 → O2 | nothing (still) | ground mark + lines; whole frame (still) | rewind whoosh (original/licensed) | Back on the identical start, so only the variable can explain the difference. |
| S5 | 7.5 s | all22_high, static | O5 → O2 | D1, D2, D3, D4, O1, O2, O4, O5, O6 | ground mark + lines; freeze at the end | snap; soft throw; freeze click | B ends frozen on the answer; cut to explain why while the image stays. |
| S6 | 6.0 s | all22_high, slow 6-degree orbit | O2 → O2 | nothing (still) | ground mark + lines; whole frame (still) | freeze click + ambience ducks -12 dB | The 'why' is answered; cut to the rule. |
| S7 | 8.5 s | all22_high, static; frozen pitch blurred behind 80% dark overlay | O2 → O2 | nothing (still) | ground mark + lines; whole frame (still) | soft UI tick per rule line | End: rule + follow card. |

Cuts: overlap the last frame of a shot with the first of the next and match the centre and size of the focus (rule 10). In a zoom the focus does not move on screen.
