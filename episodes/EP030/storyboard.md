# EP030 — Serve the Seam, Not the Passer · storyboard.md

One master timeline (EN only). Source of truth: `production.json` (this file is generated from it).

**Coordinates:** normalized 0-100; units: normalized 0-100 over a window around an 18 x 9 m indoor court; x: 0 = 2 m behind our end line, 100 = 2 m behind the opponent end line. Our end line x 9.09, net x 50, opponent end line x 90.91; attack lines x 36.4 / 63.6; y: 0 = 2 m outside our left sideline, 100 = 2 m outside our right sideline (as seen by our team facing the net). Sidelines y 15.4 / 84.6

```json
{
 "units": "normalized 0-100 over a window around an 18 x 9 m indoor court",
 "x": "0 = 2 m behind our end line, 100 = 2 m behind the opponent end line. Our end line x 9.09, net x 50, opponent end line x 90.91; attack lines x 36.4 / 63.6",
 "y": "0 = 2 m outside our left sideline, 100 = 2 m outside our right sideline (as seen by our team facing the net). Sidelines y 15.4 / 84.6",
 "size_m": {
  "x": 22.0,
  "y": 13.0
 }
}
```

## Teams and actors (initial position)

| ID | Team | ROLE EN | x | y |
|---|---|---|---|---|
| S | PA | Our server | 5 | 70 |
| ST | PB | Opponent setter | 54 | 62 |
| R1 | PB | Opponent passer (left) | 76 | 25 |
| L | PB | Opponent best passer (middle) | 77 | 46 |
| R2 | PB | Opponent passer (right) | 76 | 70 |
| F1 | PA | Our front-row player | 44 | 30 |
| F2 | PA | Our front-row player | 44 | 55 |

Teams: PA = Player A / our side (blue) (#2F6BFF); PB = Player B / opponent (orange) (#FF7A1A)
Initial state: {"ball_holder": "S", "ball_position": {"x": 5.5, "y": 70, "z_m": 2.0}, "positions": "players[].initial_position"}

## S1 · Hook: same serve · 00.00–03.50 s

**Camera:** behind_endline_high, target (55,50), FOV 52°, slow push-in 5%.

**Initial state (key actors):** ball holder S; S (5,70); L (77,46); R2 (76,70); ST (54,62); ball {'x': 5.5, 'y': 70, 'z_m': 2.0}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 00.20 | highlight | S | — | — | 3.3 |  |

**Overlays:**
- label_chip_question (S, 00.60–03.50) → EN: **WHY?**
- section_chip_top_left_2 (screen, 00.00–03.50) → EN: **WHY?**
- brand_chip_top_left (screen, 00.00–03.50) → EN: **SPORT IQ · SERVE THE SEAM**

**VO EN:** Same serve, same speed. One gets a perfect pass.  

**Transition:** cut.  **Audio/SFX:** 0.0 s gym ambience; 3.2 s short riser 0.3 s

## S2 · Setup: three passers · 03.50–07.00 s

**Camera:** behind_endline_high, target (55,50), FOV 52°, static.

**Initial state (key actors):** ball holder S; S (5,70); L (77,46); R2 (76,70); ST (54,62); ball {'x': 5, 'y': 70, 'z_m': 2.0}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 03.80 | highlight | L | — | — | 3.0 |  |

**Overlays:**
- label_chip_orange_ring (L, 03.50–07.00) → EN: **BEST PASSER**
- seam_markers_white (L-R1, L-R2, 04.10–07.00) → EN: **SEAMS**
- section_chip_top_left_2 (screen, 03.50–07.00) → EN: **THE SETUP**
- brand_chip_top_left (screen, 03.50–07.00) → EN: **SPORT IQ · SERVE THE SEAM**

**VO EN:** Three passers. The best one is in the middle.  

**Transition:** cut.  **Audio/SFX:** —

## S3 · A · At the passer · 07.00–13.50 s

**Camera:** behind_endline_high, target (55,50), FOV 52°, static.

**Initial state (key actors):** ball holder S; S (5,70); L (77,46); R2 (76,70); ST (54,62); ball {'x': 5, 'y': 70, 'z_m': 2.0}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 07.30 | serve | S | L | (5,70) → (77,46) | 1.2 |  |
| 08.60 | bump_pass | L | ST | (77,46) → (54,62) | 0.9 |  |
| 09.60 | freeze_frame | None | — | — | 3.9 | Freeze: setter in perfect position. |

**Overlays:**
- serve_arc_white (S->L, 07.30–08.50)
- red_x_icon_and_ring (ST, 09.60–13.50) → EN: **PERFECT PASS**
- section_chip_top_left_2 (screen, 07.00–13.50) → EN: **A · AT HER**
- brand_chip_top_left (screen, 07.00–13.50) → EN: **SPORT IQ · SERVE THE SEAM**

**VO EN:** You serve straight at her. She doesn't even move, and the pass is perfect.  

**Transition:** rewind_effect.  **Audio/SFX:** 7.3 s serve hit; 8.5 s forearm pass; 9.6 s freeze click + short negative tone

## S4 · Reset: same start · 13.50–15.50 s

**Camera:** behind_endline_high, target (55,50), FOV 52°, ease back to the setup framing.

**Initial state (key actors):** ball holder ST; S (5,70); L (77,46); R2 (76,70); ST (54,62); ball {'x': 54, 'y': 62, 'z_m': 2.0}

**Rewind restore:** ends exactly on `restore_state_at_end` (master time 0.0 s).

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 13.50 | rewind | None | — | — | 2.0 | Reverse the previous motion at ~4x with rewind treatment (desaturate 40%, chevrons) and end EXACTLY on restore_state_at_end (state at master time 0.0 s). |

**Overlays:**
- rewind_chevrons_center (screen, 13.50–15.50) → EN: **SAME START**
- section_chip_top_left_2 (screen, 13.50–15.50) → EN: **RESET**
- brand_chip_top_left (screen, 13.50–15.50) → EN: **SPORT IQ · SERVE THE SEAM**

**VO EN:** Same start.  

**Transition:** cut.  **Audio/SFX:** 13.5 s rewind whoosh (original/licensed)

## S5 · B · The seam · 15.50–23.50 s

**Camera:** behind_endline_high, target (55,50), FOV 52°, static.

**Initial state (key actors):** ball holder S; S (5,70); L (77,46); R2 (76,70); ST (54,62); ball {'x': 5.5, 'y': 70, 'z_m': 2.0}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 15.80 | serve | S | R2 | (5,70) → (79,61) | 1.2 |  |
| 16.40 | hesitate | L | — | (77,46) → (79,55) | 0.6 |  |
| 16.40 | hesitate | R2 | — | (76,70) → (79,61) | 0.6 |  |
| 17.10 | bump_pass | R2 | — | (79,61) → (66,26) | 0.9 |  |
| 17.30 | chase_pass | ST | — | (54,62) → (60,34) | 0.8 |  |
| 18.10 | freeze_frame | None | — | — | 5.4 | Freeze: pass far from the net, setter chasing. |

**Overlays:**
- target_zone_green ((80,58), 15.50–23.50) → EN: **SEAM**
- speech_icon (L, R2, 16.40–17.00) → EN: **WHOSE?**
- label_chip_green_check (ST, 18.10–23.50) → EN: **OFF TARGET**
- section_chip_top_left_2 (screen, 15.50–23.50) → EN: **B · THE SEAM**
- brand_chip_top_left (screen, 15.50–23.50) → EN: **SPORT IQ · SERVE THE SEAM**

**VO EN:** Now aim at the seam. Two passers have to decide whose ball it is, and the pass often goes off target.  

**Transition:** flash_to_freeze.  **Audio/SFX:** 15.8 s serve hit; 17.0 s awkward forearm pass; 18.1 s freeze click

## S6 · Why: two players, one decision · 23.50–29.50 s

**Camera:** behind_endline_high, target (55,50), FOV 52°, slow 6-degree orbit.

**Initial state (key actors):** ball holder None; S (5,70); L (78.0,50.5); R2 (77.5,65.5); ST (54,62); ball {'x': 60.5, 'y': 63.25, 'z_m': 0.11}. Freeze of master time 16.7 s.

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 23.70 | highlight | L | — | — | 5.5 |  |

**Overlays:**
- split_arrows_orange (L, R2, 23.70–29.50) → EN: **WHOSE BALL?**
- section_chip_top_left_2 (screen, 23.50–29.50) → EN: **WHY**
- brand_chip_top_left (screen, 23.50–29.50) → EN: **SPORT IQ · SERVE THE SEAM**

**VO EN:** At the seam, two passers have to decide in a split second. That doubt costs the pass.  

**Transition:** dark_dissolve_0.4s.  **Audio/SFX:** 23.5 s freeze click + ambience ducks -12 dB

## S7 · Rule card + CTA · 29.50–34.50 s

**Camera:** behind_endline_high, target (55,50), FOV 52°, static; frozen pitch blurred behind 80% dark overlay.

**Initial state (key actors):** ball holder None; S (5,70); L (79,55); R2 (79,61); ST (60,34); ball {'x': 66, 'y': 26, 'z_m': 0.11}. Freeze of master time 23.5 s.

**Overlays:**
- title_card (screen, 29.60–34.50) → EN: **SERVE THE SEAM**
- rule_line_1 (screen, 30.00–34.50) → EN: **Not at the passer**
- rule_line_2 (screen, 30.80–34.50) → EN: **Between two passers**
- cta_chip (screen, 32.30–34.50) → EN: **Where do you aim your serve?**
- section_chip_top_left_2 (screen, 29.50–34.50) → EN: **KEY PRINCIPLE**
- brand_chip_top_left (screen, 29.50–34.50) → EN: **SPORT IQ · SERVE THE SEAM**

**VO EN:** Serve the seam, make two passers decide. Where do you aim?  

**Transition:** end.  **Audio/SFX:** 30.0 s soft UI tick per rule line

## Risks per scene

- **S4:** Must end in the exact S2 state.
