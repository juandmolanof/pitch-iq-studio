# EP048 — Cover Your Hitter: Win the Blocked Ball · storyboard.md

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
| S | PA | Our setter | 47 | 55 |
| H | PA | Our outside hitter (ON THE ATTACK) | 46 | 80 |
| MB | PA | Our middle | 44 | 60 |
| BR | PA | Our back-right defender | 20 | 75 |
| BM | PA | Our middle-back defender | 18 | 50 |
| BL | PA | Our back-left defender | 20 | 25 |
| B1 | PB | Opponent blocker | 52 | 80 |
| B2 | PB | Opponent blocker | 52 | 72 |

Teams: PA = Player A / our side (blue) (#2F6BFF); PB = Player B / opponent (orange) (#FF7A1A)
Initial state: {"ball_holder": "S", "ball_position": {"x": 47, "y": 55, "z_m": 2.0}, "positions": "players[].initial_position"}

## S1 · Hook: point lost? · 00.00–03.50 s

**Camera:** behind_endline_high, target (40,65), FOV 54°, slow push-in 5%.

**Initial state (key actors):** ball holder S; H (46,80); MB (44,60); BR (20,75); BM (18,50); ball {'x': 47, 'y': 55, 'z_m': 2.0}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 00.20 | highlight | H | — | — | 3.3 |  |

**Overlays:**
- label_chip_question (H, 00.60–03.50) → EN: **BLOCKED?**
- section_chip_top_left_2 (screen, 00.00–03.50) → EN: **LOST?**
- brand_chip_top_left (screen, 00.00–03.50) → EN: **SPORT IQ · HITTER COVERAGE**

**VO EN:** The spike gets blocked. Point lost? Not if you're ready.  

**Transition:** cut.  **Audio/SFX:** 0.0 s gym ambience; 3.2 s short riser 0.3 s

## S2 · Setup: the attack · 03.50–07.00 s

**Camera:** behind_endline_high, target (40,65), FOV 54°, static.

**Initial state (key actors):** ball holder S; H (46,80); MB (44,60); BR (20,75); BM (18,50); ball {'x': 47, 'y': 55, 'z_m': 2.0}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 03.80 | highlight | H | — | — | 3.0 |  |

**Overlays:**
- label_chip_white (H, 03.50–07.00) → EN: **HITTER**
- label_chip_orange_ring (B1, 04.10–07.00) → EN: **BLOCK**
- section_chip_top_left_2 (screen, 03.50–07.00) → EN: **THE SETUP**
- brand_chip_top_left (screen, 03.50–07.00) → EN: **SPORT IQ · HITTER COVERAGE**

**VO EN:** The set goes to your hitter. Two blockers are waiting.  

**Transition:** cut.  **Audio/SFX:** —

## S3 · A · Everyone watches · 07.00–13.50 s

**Camera:** behind_endline_high, target (40,65), FOV 54°, static.

**Initial state (key actors):** ball holder S; H (46,80); MB (44,60); BR (20,75); BM (18,50); ball {'x': 47, 'y': 55, 'z_m': 2.0}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 07.30 | set | S | H | (47,55) → (46,80) | 0.8 |  |
| 08.10 | spike | H | B1 | (46,80) → (52,80) | 0.15 |  |
| 08.25 | deflection_ball | B1 | — | (52,80) → (40,78) | 0.6 |  |
| 08.80 | freeze_frame | None | — | — | 4.7 | Ball about to hit our floor. |

**Overlays:**
- red_x_icon_and_ring ((40,78), 08.80–13.50) → EN: **NOBODY HOME**
- section_chip_top_left_2 (screen, 07.00–13.50) → EN: **A · WATCHING**
- brand_chip_top_left (screen, 07.00–13.50) → EN: **SPORT IQ · HITTER COVERAGE**

**VO EN:** Everyone stands and watches. The block sends it straight down, and nobody is there.  

**Transition:** rewind_effect.  **Audio/SFX:** 7.3 s set; 8.1 s spike; 8.25 s block smack; 8.8 s freeze click + short negative tone

## S4 · Reset: same start · 13.50–15.50 s

**Camera:** behind_endline_high, target (40,65), FOV 54°, ease back to the setup framing.

**Initial state (key actors):** ball holder None; H (46,80); MB (44,60); BR (20,75); BM (18,50); ball {'x': 40, 'y': 78, 'z_m': 0.11}

**Rewind restore:** ends exactly on `restore_state_at_end` (master time 0.0 s).

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 13.50 | rewind | None | — | — | 2.0 | Reverse the previous motion at ~4x with rewind treatment (desaturate 40%, chevrons) and end EXACTLY on restore_state_at_end (state at master time 0.0 s). |

**Overlays:**
- rewind_chevrons_center (screen, 13.50–15.50) → EN: **SAME START**
- section_chip_top_left_2 (screen, 13.50–15.50) → EN: **RESET**
- brand_chip_top_left (screen, 13.50–15.50) → EN: **SPORT IQ · HITTER COVERAGE**

**VO EN:** Same start.  

**Transition:** cut.  **Audio/SFX:** 13.5 s rewind whoosh (original/licensed)

## S5 · B · Cover · 15.50–23.00 s

**Camera:** behind_endline_high, target (40,65), FOV 54°, static.

**Initial state (key actors):** ball holder S; H (46,80); MB (44,60); BR (20,75); BM (18,50); ball {'x': 47, 'y': 55, 'z_m': 2.0}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 15.80 | set | S | H | (47,55) → (46,80) | 0.8 |  |
| 15.90 | cover_low | MB | — | (44,60) → (40,76) | 0.6 |  |
| 15.90 | cover_low | BR | — | (20,75) → (36,84) | 0.6 |  |
| 15.90 | cover_low | BM | — | (18,50) → (34,70) | 0.7 |  |
| 16.60 | spike | H | B1 | (46,80) → (52,80) | 0.15 |  |
| 16.75 | deflection_ball | B1 | MB | (52,80) → (40,76) | 0.6 |  |
| 17.40 | dig | MB | — | (40,76) → (44,60) | 0.8 |  |
| 17.50 | freeze_frame | None | — | — | 5.5 | MB digs it up. |

**Overlays:**
- cup_shape_green (H, 15.90–23.00) → EN: **THE CUP**
- label_chip_green_check (MB, 17.50–23.00) → EN: **STILL ALIVE**
- section_chip_top_left_2 (screen, 15.50–23.00) → EN: **B · COVER**
- brand_chip_top_left (screen, 15.50–23.00) → EN: **SPORT IQ · HITTER COVERAGE**

**VO EN:** Now, as the set goes up, they close in, low, facing the block. The blocked ball is dug up.  

**Transition:** flash_to_freeze.  **Audio/SFX:** 15.8 s set; 16.6 s spike; 16.75 s block smack; 17.4 s dig; 17.5 s freeze click

## S6 · Why: before the hit · 23.00–29.00 s

**Camera:** behind_endline_high, target (40,65), FOV 54°, slow 6-degree orbit.

**Initial state (key actors):** ball holder None; H (46,80); MB (40,76); BR (36,84); BM (34,70); ball {'x': 46.0, 'y': 80.0, 'z_m': 0.11}. Freeze of master time 16.6 s.

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 23.20 | highlight | MB | — | — | 5.5 |  |

**Overlays:**
- cup_shape_green (H, 23.20–29.00) → EN: **LOW · FACING THE BLOCK**
- section_chip_top_left_2 (screen, 23.00–29.00) → EN: **WHY**
- brand_chip_top_left (screen, 23.00–29.00) → EN: **SPORT IQ · HITTER COVERAGE**

**VO EN:** Get there before the hit. After the block, it's too late to move.  

**Transition:** dark_dissolve_0.4s.  **Audio/SFX:** 23.0 s freeze click + ambience ducks -12 dB

## S7 · Rule card + CTA · 29.00–34.00 s

**Camera:** behind_endline_high, target (40,65), FOV 54°, static; frozen pitch blurred behind 80% dark overlay.

**Initial state (key actors):** ball holder None; H (46,80); MB (40,76); BR (36,84); BM (34,70); ball {'x': 44, 'y': 60, 'z_m': 0.11}. Freeze of master time 23.0 s.

**Overlays:**
- title_card (screen, 29.10–34.00) → EN: **HITTER COVERAGE**
- rule_line_1 (screen, 29.50–34.00) → EN: **Close in before the hit**
- rule_line_2 (screen, 30.30–34.00) → EN: **Low, facing the block**
- cta_chip (screen, 31.80–34.00) → EN: **When your hitter swings: do you watch or cover?**
- section_chip_top_left_2 (screen, 29.00–34.00) → EN: **KEY PRINCIPLE**
- brand_chip_top_left (screen, 29.00–34.00) → EN: **SPORT IQ · HITTER COVERAGE**

**VO EN:** When your hitter swings, get low around her. Watch or cover?  

**Transition:** end.  **Audio/SFX:** 29.5 s soft UI tick per rule line

## Risks per scene

- **S4:** Must end in the exact S2 state.
