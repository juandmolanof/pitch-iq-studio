# EP023 — The RPO: One Defender, Two Jobs · storyboard.md

## Three panels (docs/TECNICA_VISUAL.md)

Designed from panel 3 backwards. Panel 3 must answer panel 1: on the last image the viewer can point at the answer. Juan's script approval covers these panels; no production without it.

- **Drawable answer:** RPO: the offense runs inside zone and a quick slant together; the quarterback watches that linebacker and does the opposite of what he does.
- **Fixed reference (the ladder):** White ground mark at O1's starting spot (24,50) plus the court/field lines; anchored to the ground, never moves with a player or the camera, in frame from the setup through the explanation.
- **Single variable:** Only what Linebacker (THE READ) (D6) does changes; camera, scale, start, every other actor's path and speed are identical until +0.3 s into the play.
- **Visible stake (the larva):** the question in the headline stays open until the B freeze.

| Panel | Drawing (positions, direction of movement) | VO EN |
|---|---|---|
| 1. The question | Start state. O1 (Quarterback (shotgun)) at (24,50); O2 (Running back) at (24,58); O8 (Slot receiver (SLANT)) at (29.5,72). Headline on screen from frame 0. | Run or pass? The quarterback lets one defender decide. |
| 2. The obstacle (same side, same framing) | A, frozen on the error: O1 (Quarterback (shotgun)) at (24,50); O2 (Running back) at (30,47); O8 (Slot receiver (SLANT)) at (37,62). Movement: O5 snap → (24,50); O2 mesh → (25,52); D6 fill run → (34,58); O8 slant → (37,62). | He steps up to stop the run. So the quarterback pulls it and throws behind him. |
| 3. The proof | B, frozen on the answer: O1 (Quarterback (shotgun)) at (24,50); O2 (Running back) at (36,56); O8 (Slot receiver (SLANT)) at (37,62). Movement: O5 snap → (24,50); O2 mesh → (25,52); D6 drop to slant → (40,63); O8 slant → (37,62). | Same play. This time he drops to cover the slant. So the quarterback hands it off. |

**Sources:** [Coaching Football Insights — RPO football: the complete guide](https://www.coachingfootballinsights.com/post/rpo-football-the-complete-guide-to); [NFL Analytic — Explainer: run-pass option](https://nflanalytic.com/explainer-rpo-run-pass-option.html)
  
**Simplifications:** Linemen stay within 1 yd of the line of scrimmage on the pass branch (ineligible-downfield rules differ by level). No tackle, touchdown or interception shown.
  
**Hardest shot:** S5 B · He drops: the contact frame and the plant foot (no gap between foot and ball, no sliding). See the 4-second rehearsal in `handoff.md`.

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
| O8 | O | Slot receiver (SLANT) | 29.5 | 72 |
| O9 | O | Wide receiver right | 30 | 88 |
| O10 | O | Wide receiver left | 30 | 12 |
| O11 | O | Tight end left | 29 | 37 |
| D1 | D | Defensive end | 31.5 | 40 |
| D2 | D | Defensive tackle | 31.5 | 47 |
| D3 | D | Defensive tackle | 31.5 | 53 |
| D4 | D | Defensive end | 31.5 | 60 |
| D5 | D | Middle linebacker | 39 | 48 |
| D6 | D | Linebacker (THE READ) | 38 | 66 |
| D7 | D | Cornerback right | 36 | 88 |
| D8 | D | Safety | 52 | 55 |

Teams: O = Offense (#2F6BFF); D = Defense (#FF7A1A)
Initial state: {"ball_holder": "O5", "ball_position": {"x": 29.5, "y": 50, "z_m": 1.0}, "positions": "players[].initial_position"}

## S1 · Hook: one defender decides · 00.00–03.50 s

**Camera:** all22_high, target (32,58), FOV 52°, OPEN TIGHT: frame 0-1.2 s close-up on the key duel (players fill ~35-40% of frame height, ball visible), then pull out to the tactical framing by 2.0 s; then slow push-in 5%.

**Initial state (key actors):** ball holder O5; O1 (24,50); O2 (24,58); O8 (29.5,72); D6 (38,66); ball {'x': 29.5, 'y': 50, 'z_m': 1.0}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 00.20 | highlight | D6 | — | — | 3.3 |  |

**Overlays:**
- hook_headline_xl (screen, 00.00–02.50) → EN: **RUN OR PASS?
he decides**
- label_chip_question (D6, 00.60–03.50) → EN: **HE DECIDES**
- section_chip_top_left_2 (screen, 00.00–03.50) → EN: **RUN OR PASS?**
- brand_chip_top_left (screen, 00.00–03.50) → EN: **SPORT IQ · RPO**

**VO EN:** Run or pass? The quarterback lets one defender decide.  

**Transition:** cut.  **Audio/SFX:** 0.0 s stadium ambience; 3.2 s short riser 0.3 s

## S2 · Setup: two jobs · 03.50–07.50 s

**Camera:** all22_high, target (32,58), FOV 52°, static.

**Initial state (key actors):** ball holder O5; O1 (24,50); O2 (24,58); O8 (29.5,72); D6 (38,66); ball {'x': 29, 'y': 50, 'z_m': 1.0}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 03.80 | highlight | D6 | — | — | 3.5 |  |

**Overlays:**
- split_arrows_orange (D6, 03.80–07.50) → EN: **RUN OR SLANT?**
- label_chip_white (O8, 04.30–07.50) → EN: **SLANT**
- fixed_reference_ground_mark ((24,50), 03.50–07.50)
- section_chip_top_left_2 (screen, 03.50–07.50) → EN: **THE SETUP**
- brand_chip_top_left (screen, 03.50–07.50) → EN: **SPORT IQ · RPO**

**VO EN:** This linebacker has two jobs: stop the run, and cover the slant.  

**Transition:** cut.  **Audio/SFX:** —

## S3 · A · He steps up · 07.50–14.00 s

**Camera:** all22_high, target (32,58), FOV 52°, static.

**Initial state (key actors):** ball holder O5; O1 (24,50); O2 (24,58); O8 (29.5,72); D6 (38,66); ball {'x': 29, 'y': 50, 'z_m': 1.0}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 07.70 | snap | O5 | O1 | (29,50) → (24,50) | 0.3 |  |
| 07.80 | mesh | O2 | — | (24,58) → (25,52) | 0.6 |  |
| 07.80 | fill_run | D6 | — | (38,66) → (34,58) | 0.7 |  |
| 07.90 | slant | O8 | — | (29.5,72) → (37,62) | 1.2 |  |
| 07.90 | run_block | O6 | — | (29,54) → (31.5,54) | 1.0 |  |
| 07.90 | run_block | O7 | — | (29,58) → (31.5,58) | 1.0 |  |
| 07.90 | engage | D3 | — | (31.5,53) → (31,53) | 0.6 |  |
| 08.40 | fake_run | O2 | — | (25,52) → (30,47) | 0.8 | No ball: the QB pulled it. |
| 08.70 | throw | O1 | O8 | (24,50) → (37,62) | 0.4 | Quick throw behind D6. |
| 09.30 | freeze_frame | None | — | — | 4.7 | Freeze on the catch, no tackle. |

**Overlays:**
- arrow_orange (D6 -> run, 09.30–14.00)
- pass_line_solid_white (O1->O8, 09.30–14.00)
- label_chip_green_check (O8, 09.30–14.00) → EN: **THROW BEHIND HIM**
- fixed_reference_ground_mark ((24,50), 07.50–14.00)
- section_chip_top_left_2 (screen, 07.50–14.00) → EN: **A · HE STEPS UP**
- brand_chip_top_left (screen, 07.50–14.00) → EN: **SPORT IQ · RPO**

**VO EN:** He steps up to stop the run. So the quarterback pulls it and throws behind him.  

**Transition:** rewind_effect.  **Audio/SFX:** 7.7 s snap; 8.7 s throw; 9.3 s catch + freeze click

## S4 · Reset: same start · 14.00–16.00 s

**Camera:** all22_high, target (32,58), FOV 52°, ease back to the setup framing.

**Initial state (key actors):** ball holder O8; O1 (24,50); O2 (30,47); O8 (37,62); D6 (34,58); ball {'x': 37, 'y': 62, 'z_m': 1.0}

**Rewind restore:** ends exactly on `restore_state_at_end` (master time 0.0 s).

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 14.00 | rewind | None | — | — | 2.0 | Reverse the previous motion at ~4x with rewind treatment (desaturate 40%, chevrons) and end EXACTLY on restore_state_at_end (state at master time 0.0 s). |

**Overlays:**
- rewind_chevrons_center (screen, 14.00–16.00) → EN: **SAME START**
- fixed_reference_ground_mark ((24,50), 14.00–16.00)
- section_chip_top_left_2 (screen, 14.00–16.00) → EN: **RESET**
- brand_chip_top_left (screen, 14.00–16.00) → EN: **SPORT IQ · RPO**

**VO EN:** Same start.  

**Transition:** cut.  **Audio/SFX:** 14.0 s rewind whoosh (original/licensed)

## S5 · B · He drops · 16.00–23.00 s

**Camera:** all22_high, target (32,58), FOV 52°, static.

**Initial state (key actors):** ball holder O5; O1 (24,50); O2 (24,58); O8 (29.5,72); D6 (38,66); ball {'x': 29.5, 'y': 50, 'z_m': 1.0}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 16.20 | snap | O5 | O1 | (29,50) → (24,50) | 0.3 |  |
| 16.30 | mesh | O2 | — | (24,58) → (25,52) | 0.6 |  |
| 16.30 | drop_to_slant | D6 | — | (38,66) → (40,63) | 0.7 |  |
| 16.40 | slant | O8 | — | (29.5,72) → (37,62) | 1.2 |  |
| 16.40 | run_block | O6 | — | (29,54) → (31.5,54) | 1.0 |  |
| 16.40 | run_block | O7 | — | (29,58) → (31.5,58) | 1.0 |  |
| 16.40 | engage | D3 | — | (31.5,53) → (31,53) | 0.6 |  |
| 16.90 | handoff | O1 | O2 | (24,50) → (25,52) | 0.2 |  |
| 17.10 | inside_zone | O2 | — | (25,52) → (36,56) | 1.0 |  |
| 18.10 | freeze_frame | None | — | — | 4.9 | Freeze as the running back gets past the line, no tackle. |

**Overlays:**
- arrow_orange (D6 -> slant, 18.10–23.00)
- label_chip_green_check (O2, 18.10–23.00) → EN: **HAND IT OFF**
- fixed_reference_ground_mark ((24,50), 16.00–23.00)
- section_chip_top_left_2 (screen, 16.00–23.00) → EN: **B · HE DROPS**
- brand_chip_top_left (screen, 16.00–23.00) → EN: **SPORT IQ · RPO**

**VO EN:** Same play. This time he drops to cover the slant. So the quarterback hands it off.  

**Transition:** flash_to_freeze.  **Audio/SFX:** 16.2 s snap; 16.9 s handoff; 18.1 s freeze click

## S6 · Why: whatever he picks · 23.00–29.00 s

**Camera:** all22_high, target (32,58), FOV 52°, slow 6-degree orbit.

**Initial state (key actors):** ball holder None; O1 (24,50); O2 (25,52); O8 (33.25,67.0); D6 (40,63); ball {'x': 24.5, 'y': 51.0, 'z_m': 0.11}. Freeze of master time 17.0 s.

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 23.20 | highlight | D6 | — | — | 5.5 |  |

**Overlays:**
- split_arrows_orange (D6, 23.20–29.00) → EN: **RUN OR SLANT?**
- fixed_reference_ground_mark ((24,50), 23.00–29.00)
- section_chip_top_left_2 (screen, 23.00–29.00) → EN: **WHY**
- brand_chip_top_left (screen, 23.00–29.00) → EN: **SPORT IQ · RPO**

**VO EN:** One defender, two jobs. Whatever he picks, the quarterback takes the other.  

**Transition:** dark_dissolve_0.4s.  **Audio/SFX:** 23.0 s freeze click + ambience ducks -12 dB

## S7 · Rule card + CTA · 29.00–37.50 s

**Camera:** all22_high, target (32,58), FOV 52°, static; frozen pitch blurred behind 80% dark overlay.

**Initial state (key actors):** ball holder O2; O1 (24,50); O2 (36,56); O8 (37,62); D6 (40,63); ball {'x': 36, 'y': 56, 'z_m': 1.0}. Freeze of master time 23.0 s.

**Overlays:**
- title_card (screen, 29.10–37.50) → EN: **THE RPO**
- rule_line_1 (screen, 29.50–37.50) → EN: **Read one defender**
- rule_line_2 (screen, 30.30–37.50) → EN: **He picks one, you take the other**
- cta_chip (screen, 31.80–34.00) → EN: **Which read would you make?**
- follow_cta_card (screen, 34.00–37.50) → EN: **FOLLOW · NEW PLAY TUE · THU · SAT**
- section_chip_top_left_2 (screen, 29.00–37.50) → EN: **KEY PRINCIPLE**
- brand_chip_top_left (screen, 29.00–37.50) → EN: **SPORT IQ · RPO**

**VO EN:** Read the defender with two jobs. Which read would you make? Follow for a new play every Tuesday, Thursday and Saturday.  

**Transition:** end.  **Audio/SFX:** 29.5 s soft UI tick per rule line

## Risks per scene

- **S3:** Linemen at x <= 32 at the throw.
- **S4:** Must end in the exact S2 state.

## Per-shot notes (gaze, motion, sound, cut)

| Shot | Dur | Framing | Gaze starts → ends | What moves | What stays fixed | Sound | Why we cut |
|---|---|---|---|---|---|---|---|
| S1 | 3.5 s | all22_high, OPEN TIGHT: frame 0-1.2 s close-up on the key duel (players fill ~35-4 | D6 → D6 | nothing (still) | ground mark + lines; whole frame (still) | stadium ambience; short riser 0.3 s | The question is on screen; cut to the setup so the viewer sees what is at stake. |
| S2 | 4.0 s | all22_high, static | D6 → D6 | nothing (still) | ground mark + lines; whole frame (still) | VO + ambience | The setup is known; cut to option A to show the obstacle. |
| S3 | 6.5 s | all22_high, static | O5 → O8 | D3, D6, O1, O2, O5, O6, O7, O8 | ground mark + lines; freeze at the end | snap; throw; catch + freeze click | A ends frozen on the error; the open question is 'what if...?', so rewind. |
| S4 | 2.0 s | all22_high, ease back to the setup framing | O8 → O8 | nothing (still) | ground mark + lines; whole frame (still) | rewind whoosh (original/licensed) | Back on the identical start, so only the variable can explain the difference. |
| S5 | 7.0 s | all22_high, static | O5 → O2 | D3, D6, O1, O2, O5, O6, O7, O8 | ground mark + lines; freeze at the end | snap; handoff; freeze click | B ends frozen on the answer; cut to explain why while the image stays. |
| S6 | 6.0 s | all22_high, slow 6-degree orbit | D6 → D6 | nothing (still) | ground mark + lines; whole frame (still) | freeze click + ambience ducks -12 dB | The 'why' is answered; cut to the rule. |
| S7 | 8.5 s | all22_high, static; frozen pitch blurred behind 80% dark overlay | O2 → O2 | nothing (still) | ground mark + lines; whole frame (still) | soft UI tick per rule line | End: rule + follow card. |

Cuts: overlap the last frame of a shot with the first of the next and match the centre and size of the focus (rule 10). In a zoom the focus does not move on screen.
