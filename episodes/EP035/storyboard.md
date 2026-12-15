# EP035 — Rugby: The Runner Who Never Gets the Ball · storyboard.md

One master timeline (EN only). Source of truth: `production.json` (this file is generated from it).

**Coordinates:** normalized 0-100; units: normalized 0-100 over a 50 m window of a rugby union pitch; x: 0 = 50 m from the opponent try line, 100 = the opponent try line (attack +x); 22 m line at x 56; y: 0 = left touchline, 100 = right touchline as seen by the attack (pitch width 70 m)

```json
{
 "units": "normalized 0-100 over a 50 m window of a rugby union pitch",
 "x": "0 = 50 m from the opponent try line, 100 = the opponent try line (attack +x); 22 m line at x 56",
 "y": "0 = left touchline, 100 = right touchline as seen by the attack (pitch width 70 m)",
 "size_m": {
  "x": 50,
  "y": 70
 }
}
```

## Teams and actors (initial position)

| ID | Team | ROLE EN | x | y |
|---|---|---|---|---|
| A10 | A | Fly-half (ON THE BALL) | 61 | 40 |
| A12 | A | Inside centre (THE DECOY) | 58 | 52 |
| A13 | A | Outside centre (THE RUNNER) | 55 | 62 |
| D10 | D | Defender | 72 | 38 |
| D12 | D | Defender (held by the decoy) | 72 | 50 |
| D13 | D | Defender | 72 | 64 |

Teams: A = Attacking team (in possession) (#2F6BFF); D = Defending team (#FF7A1A)
Initial state: {"ball_holder": "A10", "ball_position": {"x": 61.6, "y": 40.5, "z_m": 1.0}, "positions": "players[].initial_position"}

## S1 · Hook: never touched it · 00.00–03.50 s

**Camera:** tactical_high, target (66,52), FOV 55°, slow push-in 5%.

**Initial state (key actors):** ball holder A10; A10 (61,40); A12 (58,52); A13 (55,62); D12 (72,50); ball {'x': 61.6, 'y': 40.5, 'z_m': 1.0}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 00.20 | highlight | A12 | — | — | 3.3 |  |

**Overlays:**
- label_chip_question (A12, 00.60–03.50) → EN: **NO BALL?**
- section_chip_top_left_2 (screen, 00.00–03.50) → EN: **THE DECOY**
- brand_chip_top_left (screen, 00.00–03.50) → EN: **SPORT IQ · DECOY RUNNER**

**VO EN:** His best run of the game. He never touched the ball.  

**Transition:** cut.  **Audio/SFX:** 0.0 s stadium ambience; 3.2 s short riser 0.3 s

## S2 · Setup: three on three · 03.50–07.00 s

**Camera:** tactical_high, target (66,52), FOV 55°, static.

**Initial state (key actors):** ball holder A10; A10 (61,40); A12 (58,52); A13 (55,62); D12 (72,50); ball {'x': 61, 'y': 40, 'z_m': 1.0}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 03.80 | highlight | A10 | — | — | 3.0 |  |

**Overlays:**
- count_chip_white (screen, 03.50–07.00) → EN: **3 v 3**
- section_chip_top_left_2 (screen, 03.50–07.00) → EN: **THE SETUP**
- brand_chip_top_left (screen, 03.50–07.00) → EN: **SPORT IQ · DECOY RUNNER**

**VO EN:** Three attackers, three defenders. No space yet.  

**Transition:** cut.  **Audio/SFX:** —

## S3 · A · Straight to him · 07.00–13.50 s

**Camera:** tactical_high, target (66,52), FOV 55°, static.

**Initial state (key actors):** ball holder A10; A10 (61,40); A12 (58,52); A13 (55,62); D12 (72,50); ball {'x': 61, 'y': 40, 'z_m': 1.0}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 07.00 | carry | A10 | — | (61,40) → (63,41) | 0.4 |  |
| 07.00 | support_run | A12 | — | (58,52) → (59,52) | 0.8 |  |
| 07.40 | spin_pass | A10 | A12 | (63,41) → (59.0,52.0) | 0.4 |  |
| 07.60 | drift | D12 | — | (72,50) → (66,53) | 1.0 |  |
| 07.60 | drift | D13 | — | (72,64) → (67,63) | 1.0 |  |
| 07.80 | carry | A12 | — | (59,52) → (63,53) | 0.8 |  |
| 08.80 | freeze_frame | None | — | — | 4.7 | Freeze just before the tackle. |

**Overlays:**
- pass_line_solid_white (A10->A12, 07.40–07.80)
- red_x_icon_and_ring (A12, 08.80–13.50) → EN: **NO SPACE**
- section_chip_top_left_2 (screen, 07.00–13.50) → EN: **A · OBVIOUS**
- brand_chip_top_left (screen, 07.00–13.50) → EN: **SPORT IQ · DECOY RUNNER**

**VO EN:** He passes straight to the next man. The defenders drift together, and he's tackled.  

**Transition:** rewind_effect.  **Audio/SFX:** 7.4 s pass; 8.8 s freeze click + short negative tone

## S4 · Reset: same start · 13.50–15.50 s

**Camera:** tactical_high, target (66,52), FOV 55°, ease back to the setup framing.

**Initial state (key actors):** ball holder A12; A10 (63,41); A12 (63,53); A13 (55,62); D12 (66,53); ball {'x': 63, 'y': 53, 'z_m': 1.0}

**Rewind restore:** ends exactly on `restore_state_at_end` (master time 0.0 s).

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 13.50 | rewind | None | — | — | 2.0 | Reverse the previous motion at ~4x with rewind treatment (desaturate 40%, chevrons) and end EXACTLY on restore_state_at_end (state at master time 0.0 s). |

**Overlays:**
- rewind_chevrons_center (screen, 13.50–15.50) → EN: **SAME START**
- section_chip_top_left_2 (screen, 13.50–15.50) → EN: **RESET**
- brand_chip_top_left (screen, 13.50–15.50) → EN: **SPORT IQ · DECOY RUNNER**

**VO EN:** Same start.  

**Transition:** cut.  **Audio/SFX:** 13.5 s rewind whoosh (original/licensed)

## S5 · B · The decoy · 15.50–23.50 s

**Camera:** tactical_high, target (66,52), FOV 55°, static.

**Initial state (key actors):** ball holder A10; A10 (61,40); A12 (58,52); A13 (55,62); D12 (72,50); ball {'x': 61.6, 'y': 40.5, 'z_m': 1.0}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 15.50 | carry | A10 | — | (61,40) → (64,41) | 0.8 |  |
| 15.50 | decoy_hard_line | A12 | — | (58,52) → (66,48) | 1.0 | Stops short of D12: no contact. |
| 15.50 | run_at_gap | A13 | — | (55,62) → (62,60) | 1.0 |  |
| 15.90 | hold_for_decoy | D12 | — | (72,50) → (69,49) | 0.8 |  |
| 16.30 | spin_pass | A10 | A13 | (64,41) → (62,60) | 0.5 | Out the back, behind the decoy. |
| 16.50 | hold | D13 | — | (72,64) → (72,66) | 0.6 |  |
| 16.80 | hit_the_gap | A13 | — | (62,60) → (76,58) | 1.2 |  |
| 18.00 | freeze_frame | None | — | — | 5.5 | Freeze with A13 through the gap, no try. |

**Overlays:**
- run_line_dashed_blue (A12 path, 15.50–16.50) → EN: **DECOY**
- pass_line_solid_white (A10->A13, 16.30–16.80)
- label_chip_green_check (A13, 18.00–23.50) → EN: **THE GAP**
- section_chip_top_left_2 (screen, 15.50–23.50) → EN: **B · DECOY**
- brand_chip_top_left (screen, 15.50–23.50) → EN: **SPORT IQ · DECOY RUNNER**

**VO EN:** Now he runs a hard line, like he'll get it. The defender has to hold, and the pass goes behind him into the gap.  

**Transition:** flash_to_freeze.  **Audio/SFX:** 16.3 s pass; 18.0 s freeze click

## S6 · Why: he has to respect it · 23.50–29.50 s

**Camera:** tactical_high, target (66,52), FOV 55°, slow 6-degree orbit.

**Initial state (key actors):** ball holder None; A10 (64,41); A12 (66,48); A13 (62,60); D12 (69.75,49.25); ball {'x': 63.2, 'y': 48.6, 'z_m': 0.11}. Freeze of master time 16.5 s.

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 23.70 | highlight | D12 | — | — | 5.5 |  |

**Overlays:**
- label_chip_orange (D12, 23.70–29.50) → EN: **HELD**
- ground_zone_green_translucent (polygon:(68,52)(76,52)(76,62)(68,62), 24.70–29.50) → EN: **THE GAP**
- section_chip_top_left_2 (screen, 23.50–29.50) → EN: **WHY**
- brand_chip_top_left (screen, 23.50–29.50) → EN: **SPORT IQ · DECOY RUNNER**

**VO EN:** If the decoy runs like he'll get the ball, the defender has to respect it. That's the gap.  

**Transition:** dark_dissolve_0.4s.  **Audio/SFX:** 23.5 s freeze click + ambience ducks -12 dB

## S7 · Rule card + CTA · 29.50–34.50 s

**Camera:** tactical_high, target (66,52), FOV 55°, static; frozen pitch blurred behind 80% dark overlay.

**Initial state (key actors):** ball holder A13; A10 (64,41); A12 (66,48); A13 (76,58); D12 (69,49); ball {'x': 76, 'y': 58, 'z_m': 1.0}. Freeze of master time 23.5 s.

**Overlays:**
- title_card (screen, 29.60–34.50) → EN: **THE DECOY RUNNER**
- rule_line_1 (screen, 30.00–34.50) → EN: **Run like you'll get it**
- rule_line_2 (screen, 30.80–34.50) → EN: **Pass behind the decoy**
- cta_chip (screen, 32.30–34.50) → EN: **Would you trust the decoy, or take the easy pass?**
- section_chip_top_left_2 (screen, 29.50–34.50) → EN: **KEY PRINCIPLE**
- brand_chip_top_left (screen, 29.50–34.50) → EN: **SPORT IQ · DECOY RUNNER**

**VO EN:** The decoy makes the space. Trust the decoy, or take the easy pass?  

**Transition:** end.  **Audio/SFX:** 30.0 s soft UI tick per rule line

## Risks per scene

- **S4:** Must end in the exact S2 state.
