# EP053 — The Bootleg: Why the End Must Stay Outside · storyboard.md

## Three panels (docs/TECNICA_VISUAL.md)

Designed from panel 3 backwards. Panel 3 must answer panel 1: on the last image the viewer can point at the answer. Juan's script approval covers these panels; no production without it.

- **Drawable answer:** The end squeezes down but keeps outside leverage; when the quarterback bootlegs, he runs straight into him.
- **Fixed reference (the ladder):** White ground mark at O1's starting spot (27,50) plus the court/field lines; anchored to the ground, never moves with a player or the camera, in frame from the setup through the explanation.
- **Single variable:** Only what Backside defensive end (CONTAIN) (D1) does changes; camera, scale, start, every other actor's path and speed are identical until +0.3 s into the play.
- **Visible stake (the larva):** the question in the headline stays open until the B freeze.

| Panel | Drawing (positions, direction of movement) | VO EN |
|---|---|---|
| 1. The question | Start state. O1 (Quarterback (under center)) at (27,50); O2 (Running back (THE FAKE)) at (22,50); D1 (Backside defensive end (CONTAIN)) at (31.5,36). Headline on screen from frame 0. | He chased the running back. The quarterback had the ball. |
| 2. The obstacle (same side, same framing) | A, frozen on the error: O1 (Quarterback (under center)) at (24,30); O2 (Running back (THE FAKE)) at (27,58); D1 (Backside defensive end (CONTAIN)) at (28,42). Movement: O5 snap → (27,50); O2 run fake right → (27,58); D1 crash down → (30,50); O11 drag → (33,32). | He crashes inside on the run fake. The quarterback keeps it and runs outside. Nobody's there. |
| 3. The proof | B, frozen on the answer: O1 (Quarterback (under center)) at (25,38); O2 (Running back (THE FAKE)) at (27,58); D1 (Backside defensive end (CONTAIN)) at (25.5,35.5). Movement: O5 snap → (27,50); O2 run fake right → (27,58); D1 squeeze keep contain → (28,40); O11 drag → (33,32). | Now he squeezes, but stays outside. The quarterback rolls out, straight into him. |

**Sources:** [The Key Play — Bread and butter: the bootleg](https://www.thekeyplay.com/content/2013/may/14/bread-and-butter-bootleg); [CoachYouths — Cutback control](https://www.footballplaybookdesigner.com/library/article/cutback-control)
  
**Simplifications:** No sack, hit or touchdown shown; freeze on the confrontation. Linemen stay behind the line of scrimmage.
  
**Hardest shot:** S5 B · Keep contain: the contact frame and the plant foot (no gap between foot and ball, no sliding). See the 4-second rehearsal in `handoff.md`.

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
| O1 | O | Quarterback (under center) | 27 | 50 |
| O2 | O | Running back (THE FAKE) | 22 | 50 |
| O3 | O | Left tackle | 29 | 42 |
| O4 | O | Left guard | 29 | 46 |
| O5 | O | Center | 29 | 50 |
| O6 | O | Right guard | 29 | 54 |
| O7 | O | Right tackle | 29 | 58 |
| O8 | O | Wide receiver left | 30 | 10 |
| O9 | O | Wide receiver right | 30 | 90 |
| O10 | O | Slot right | 29.5 | 76 |
| O11 | O | Tight end right (drag route) | 29 | 62 |
| D1 | D | Backside defensive end (CONTAIN) | 31.5 | 36 |
| D2 | D | Defensive tackle | 31.5 | 46 |
| D3 | D | Defensive tackle | 31.5 | 54 |
| D4 | D | Defensive end | 31.5 | 63 |
| D5 | D | Linebacker | 39 | 44 |
| D6 | D | Linebacker | 39 | 58 |
| D7 | D | Cornerback left | 36 | 10 |
| D8 | D | Cornerback right | 36 | 90 |
| D9 | D | Safety | 52 | 50 |

Teams: O = Offense (#2F6BFF); D = Defense (#FF7A1A)
Initial state: {"ball_holder": "O5", "ball_position": {"x": 29.5, "y": 50, "z_m": 1.0}, "positions": "players[].initial_position"}

## S1 · Hook: wrong guy · 00.00–03.50 s

**Camera:** all22_high, target (30,44), FOV 54°, OPEN TIGHT: frame 0-1.2 s close-up on the key duel (players fill ~35-40% of frame height, ball visible), then pull out to the tactical framing by 2.0 s; then slow push-in 5%.

**Initial state (key actors):** ball holder O5; O1 (27,50); O2 (22,50); D1 (31.5,36); ball {'x': 29.5, 'y': 50, 'z_m': 1.0}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 00.20 | highlight | D1 | — | — | 3.3 |  |

**Overlays:**
- hook_headline_xl (screen, 00.00–02.50) → EN: **WRONG GUY
keep contain**
- label_chip_question (D1, 00.60–03.50) → EN: **WHO HAS IT?**
- section_chip_top_left_2 (screen, 00.00–03.50) → EN: **WRONG GUY**
- brand_chip_top_left (screen, 00.00–03.50) → EN: **SPORT IQ · BOOTLEG**

**VO EN:** He chased the running back. The quarterback had the ball.  

**Transition:** cut.  **Audio/SFX:** 0.0 s stadium ambience; 3.2 s short riser 0.3 s

## S2 · Setup: his job · 03.50–07.00 s

**Camera:** all22_high, target (30,44), FOV 54°, static.

**Initial state (key actors):** ball holder O5; O1 (27,50); O2 (22,50); D1 (31.5,36); ball {'x': 29, 'y': 50, 'z_m': 1.0}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 03.80 | highlight | D1 | — | — | 3.0 |  |

**Overlays:**
- label_chip_orange_ring (D1, 03.50–07.00) → EN: **CONTAIN**
- zone_shade_orange_light (polygon:(26,20)(34,20)(34,36)(26,36), 04.10–07.00) → EN: **OUTSIDE**
- fixed_reference_ground_mark ((27,50), 03.50–07.00)
- section_chip_top_left_2 (screen, 03.50–07.00) → EN: **THE SETUP**
- brand_chip_top_left (screen, 03.50–07.00) → EN: **SPORT IQ · BOOTLEG**

**VO EN:** This end has one job on this side: keep the outside.  

**Transition:** cut.  **Audio/SFX:** —

## S3 · A · Crashes inside · 07.00–14.00 s

**Camera:** all22_high, target (30,44), FOV 54°, static.

**Initial state (key actors):** ball holder O5; O1 (27,50); O2 (22,50); D1 (31.5,36); ball {'x': 29, 'y': 50, 'z_m': 1.0}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 07.20 | snap | O5 | O1 | (29,50) → (27,50) | 0.2 |  |
| 07.30 | run_fake_right | O2 | — | (22,50) → (27,58) | 0.6 |  |
| 07.30 | crash_down | D1 | — | (31.5,36) → (30,50) | 0.8 |  |
| 07.30 | drag | O11 | — | (29,62) → (33,32) | 1.7 |  |
| 07.40 | fake_handoff | O1 | — | (27,50) → (26,52) | 0.4 |  |
| 07.90 | bootleg_left | O1 | — | (26,52) → (24,30) | 1.2 |  |
| 08.20 | turn_late | D1 | — | (30,50) → (28,42) | 0.6 |  |
| 09.20 | freeze_frame | None | — | — | 4.8 | QB outside, edge empty. |

**Overlays:**
- arrow_orange (D1 -> inside, 09.20–14.00)
- red_x_icon_and_ring (O1, 09.20–14.00) → EN: **EDGE OPEN**
- fixed_reference_ground_mark ((27,50), 07.00–14.00)
- section_chip_top_left_2 (screen, 07.00–14.00) → EN: **A · CRASH**
- brand_chip_top_left (screen, 07.00–14.00) → EN: **SPORT IQ · BOOTLEG**

**VO EN:** He crashes inside on the run fake. The quarterback keeps it and runs outside. Nobody's there.  

**Transition:** rewind_effect.  **Audio/SFX:** 7.2 s snap; 9.2 s freeze click + short negative tone

## S4 · Reset: same start · 14.00–16.00 s

**Camera:** all22_high, target (30,44), FOV 54°, ease back to the setup framing.

**Initial state (key actors):** ball holder O1; O1 (24,30); O2 (27,58); D1 (28,42); ball {'x': 24, 'y': 30, 'z_m': 1.0}

**Rewind restore:** ends exactly on `restore_state_at_end` (master time 0.0 s).

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 14.00 | rewind | None | — | — | 2.0 | Reverse the previous motion at ~4x with rewind treatment (desaturate 40%, chevrons) and end EXACTLY on restore_state_at_end (state at master time 0.0 s). |

**Overlays:**
- rewind_chevrons_center (screen, 14.00–16.00) → EN: **SAME START**
- fixed_reference_ground_mark ((27,50), 14.00–16.00)
- section_chip_top_left_2 (screen, 14.00–16.00) → EN: **RESET**
- brand_chip_top_left (screen, 14.00–16.00) → EN: **SPORT IQ · BOOTLEG**

**VO EN:** Same start.  

**Transition:** cut.  **Audio/SFX:** 14.0 s rewind whoosh (original/licensed)

## S5 · B · Keep contain · 16.00–23.50 s

**Camera:** all22_high, target (30,44), FOV 54°, static.

**Initial state (key actors):** ball holder O5; O1 (27,50); O2 (22,50); D1 (31.5,36); ball {'x': 29.5, 'y': 50, 'z_m': 1.0}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 16.20 | snap | O5 | O1 | (29,50) → (27,50) | 0.2 |  |
| 16.30 | run_fake_right | O2 | — | (22,50) → (27,58) | 0.6 |  |
| 16.30 | squeeze_keep_contain | D1 | — | (31.5,36) → (28,40) | 0.8 |  |
| 16.30 | drag | O11 | — | (29,62) → (33,32) | 1.7 |  |
| 16.40 | fake_handoff | O1 | — | (27,50) → (26,52) | 0.4 |  |
| 16.90 | bootleg_left | O1 | — | (26,52) → (25,38) | 0.8 |  |
| 17.10 | contain | D1 | — | (28,40) → (25.5,35.5) | 0.5 |  |
| 17.80 | freeze_frame | None | — | — | 5.7 | QB meets D1; no contact shown. |

**Overlays:**
- arrow_orange (D1 squeeze, 17.80–23.50)
- label_chip_green_check (D1, 17.80–23.50) → EN: **CONTAINED**
- fixed_reference_ground_mark ((27,50), 16.00–23.50)
- section_chip_top_left_2 (screen, 16.00–23.50) → EN: **B · CONTAIN**
- brand_chip_top_left (screen, 16.00–23.50) → EN: **SPORT IQ · BOOTLEG**

**VO EN:** Now he squeezes, but stays outside. The quarterback rolls out, straight into him.  

**Transition:** flash_to_freeze.  **Audio/SFX:** 16.2 s snap; 17.8 s freeze click

## S6 · Why: someone owns the edge · 23.50–29.50 s

**Camera:** all22_high, target (30,44), FOV 54°, slow 6-degree orbit.

**Initial state (key actors):** ball holder O1; O1 (25.12,39.75); O2 (27,58); D1 (25.5,35.5); ball {'x': 25.12, 'y': 39.75, 'z_m': 1.0}. Freeze of master time 17.6 s.

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 23.70 | highlight | D1 | — | — | 5.5 |  |

**Overlays:**
- zone_shade_orange (polygon:(22,28)(32,28)(32,40)(22,40), 23.70–29.50) → EN: **HIS EDGE**
- fixed_reference_ground_mark ((27,50), 23.50–29.50)
- section_chip_top_left_2 (screen, 23.50–29.50) → EN: **WHY**
- brand_chip_top_left (screen, 23.50–29.50) → EN: **SPORT IQ · BOOTLEG**

**VO EN:** The fake pulls everyone inside. One player has to own the edge. That's him.  

**Transition:** dark_dissolve_0.4s.  **Audio/SFX:** 23.5 s freeze click + ambience ducks -12 dB

## S7 · Rule card + CTA · 29.50–38.00 s

**Camera:** all22_high, target (30,44), FOV 54°, static; frozen pitch blurred behind 80% dark overlay.

**Initial state (key actors):** ball holder O1; O1 (25,38); O2 (27,58); D1 (25.5,35.5); ball {'x': 25, 'y': 38, 'z_m': 1.0}. Freeze of master time 23.5 s.

**Overlays:**
- title_card (screen, 29.60–38.00) → EN: **KEEP CONTAIN**
- rule_line_1 (screen, 30.00–38.00) → EN: **Squeeze the run**
- rule_line_2 (screen, 30.80–38.00) → EN: **Never give up the outside**
- cta_chip (screen, 32.30–34.50) → EN: **Defensive ends: crash or keep contain?**
- follow_cta_card (screen, 34.50–38.00) → EN: **FOLLOW · NEW PLAY TUE · THU · SAT**
- section_chip_top_left_2 (screen, 29.50–38.00) → EN: **KEY PRINCIPLE**
- brand_chip_top_left (screen, 29.50–38.00) → EN: **SPORT IQ · BOOTLEG**

**VO EN:** Squeeze, but never give up the outside. Crash or contain? Follow for a new play every Tuesday, Thursday and Saturday.  

**Transition:** end.  **Audio/SFX:** 30.0 s soft UI tick per rule line

## Risks per scene

- **S4:** Must end in the exact S2 state.

## Per-shot notes (gaze, motion, sound, cut)

| Shot | Dur | Framing | Gaze starts → ends | What moves | What stays fixed | Sound | Why we cut |
|---|---|---|---|---|---|---|---|
| S1 | 3.5 s | all22_high, OPEN TIGHT: frame 0-1.2 s close-up on the key duel (players fill ~35-4 | D1 → D1 | nothing (still) | ground mark + lines; whole frame (still) | stadium ambience; short riser 0.3 s | The question is on screen; cut to the setup so the viewer sees what is at stake. |
| S2 | 3.5 s | all22_high, static | D1 → D1 | nothing (still) | ground mark + lines; whole frame (still) | VO + ambience | The setup is known; cut to option A to show the obstacle. |
| S3 | 7.0 s | all22_high, static | O5 → D1 | D1, O1, O11, O2, O5 | ground mark + lines; freeze at the end | snap; freeze click + short negative tone | A ends frozen on the error; the open question is 'what if...?', so rewind. |
| S4 | 2.0 s | all22_high, ease back to the setup framing | O1 → O1 | nothing (still) | ground mark + lines; whole frame (still) | rewind whoosh (original/licensed) | Back on the identical start, so only the variable can explain the difference. |
| S5 | 7.5 s | all22_high, static | O5 → D1 | D1, O1, O11, O2, O5 | ground mark + lines; freeze at the end | snap; freeze click | B ends frozen on the answer; cut to explain why while the image stays. |
| S6 | 6.0 s | all22_high, slow 6-degree orbit | D1 → D1 | nothing (still) | ground mark + lines; whole frame (still) | freeze click + ambience ducks -12 dB | The 'why' is answered; cut to the rule. |
| S7 | 8.5 s | all22_high, static; frozen pitch blurred behind 80% dark overlay | O1 → O1 | nothing (still) | ground mark + lines; whole frame (still) | soft UI tick per rule line | End: rule + follow card. |

Cuts: overlap the last frame of a shot with the first of the next and match the centre and size of the focus (rule 10). In a zoom the focus does not move on screen.
