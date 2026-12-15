# EP042 — Rugby: Kick Behind a Rushing Line · storyboard.md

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
| A10 | A | Fly-half (ON THE BALL) | 60 | 45 |
| A12 | A | Inside centre | 57 | 55 |
| A13 | A | Outside centre (THE CHASER) | 54 | 65 |
| D10 | D | Rushing defender | 68 | 44 |
| D12 | D | Rushing defender | 68 | 55 |
| D13 | D | Rushing defender | 68 | 66 |
| D15 | D | Fullback (deep) | 92 | 50 |

Teams: A = Attacking team (in possession) (#2F6BFF); D = Defending team (#FF7A1A)
Initial state: {"ball_holder": "A10", "ball_position": {"x": 60.6, "y": 45.5, "z_m": 1.0}, "positions": "players[].initial_position"}

## S1 · Hook: why kick? · 00.00–03.50 s

**Camera:** tactical_high, target (72,52), FOV 56°, slow push-in 5%.

**Initial state (key actors):** ball holder A10; A10 (60,45); A13 (54,65); D12 (68,55); ball {'x': 60.6, 'y': 45.5, 'z_m': 1.0}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 00.20 | highlight | D12 | — | — | 3.3 |  |

**Overlays:**
- line_band_orange (D10-D12-D13, 00.60–03.50) → EN: **FLAT LINE**
- section_chip_top_left_2 (screen, 00.00–03.50) → EN: **WHY KICK?**
- brand_chip_top_left (screen, 00.00–03.50) → EN: **SPORT IQ · GRUBBER KICK**

**VO EN:** The defence rushes up flat. Why kick instead of pass?  

**Transition:** cut.  **Audio/SFX:** 0.0 s stadium ambience; 3.2 s short riser 0.3 s

## S2 · Setup: the rush · 03.50–07.00 s

**Camera:** tactical_high, target (72,52), FOV 56°, static.

**Initial state (key actors):** ball holder A10; A10 (60,45); A13 (54,65); D12 (68,55); ball {'x': 60, 'y': 45, 'z_m': 1.0}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 03.80 | highlight | D15 | — | — | 3.0 |  |

**Overlays:**
- label_chip_orange (D12, 03.50–07.00) → EN: **RUSH**
- label_chip_white (D15, 04.10–07.00) → EN: **ONE DEEP**
- section_chip_top_left_2 (screen, 03.50–07.00) → EN: **THE SETUP**
- brand_chip_top_left (screen, 03.50–07.00) → EN: **SPORT IQ · GRUBBER KICK**

**VO EN:** Their line rushes up together. One man stays deep.  

**Transition:** cut.  **Audio/SFX:** —

## S3 · A · Pass into the rush · 07.00–13.50 s

**Camera:** tactical_high, target (72,52), FOV 56°, static.

**Initial state (key actors):** ball holder A10; A10 (60,45); A13 (54,65); D12 (68,55); ball {'x': 60, 'y': 45, 'z_m': 1.0}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 07.00 | rush | D10 | — | (68,44) → (63,44) | 0.8 |  |
| 07.00 | rush | D12 | — | (68,55) → (62,55) | 0.8 |  |
| 07.00 | rush | D13 | — | (68,66) → (63,66) | 0.8 |  |
| 07.40 | spin_pass | A10 | A12 | (60,45) → (57,55) | 0.4 |  |
| 07.80 | close | D12 | — | (62,55) → (60,55) | 0.4 |  |
| 08.20 | freeze_frame | None | — | — | 5.3 | Freeze before the tackle, behind the gain line. |

**Overlays:**
- gain_line_white (x 60, 07.00–13.50) → EN: **GAIN LINE**
- red_x_icon_and_ring (A12, 08.20–13.50) → EN: **STOPPED**
- section_chip_top_left_2 (screen, 07.00–13.50) → EN: **A · PASS**
- brand_chip_top_left (screen, 07.00–13.50) → EN: **SPORT IQ · GRUBBER KICK**

**VO EN:** He passes along the line. The rush arrives first, and the receiver is stopped behind the gain line.  

**Transition:** rewind_effect.  **Audio/SFX:** 7.4 s pass; 8.2 s freeze click + short negative tone

## S4 · Reset: same start · 13.50–15.50 s

**Camera:** tactical_high, target (72,52), FOV 56°, ease back to the setup framing.

**Initial state (key actors):** ball holder A12; A10 (60,45); A13 (54,65); D12 (60,55); ball {'x': 57, 'y': 55, 'z_m': 1.0}

**Rewind restore:** ends exactly on `restore_state_at_end` (master time 0.0 s).

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 13.50 | rewind | None | — | — | 2.0 | Reverse the previous motion at ~4x with rewind treatment (desaturate 40%, chevrons) and end EXACTLY on restore_state_at_end (state at master time 0.0 s). |

**Overlays:**
- rewind_chevrons_center (screen, 13.50–15.50) → EN: **SAME START**
- section_chip_top_left_2 (screen, 13.50–15.50) → EN: **RESET**
- brand_chip_top_left (screen, 13.50–15.50) → EN: **SPORT IQ · GRUBBER KICK**

**VO EN:** Same start.  

**Transition:** cut.  **Audio/SFX:** 13.5 s rewind whoosh (original/licensed)

## S5 · B · Grubber · 15.50–23.50 s

**Camera:** tactical_high, target (72,52), FOV 56°, static.

**Initial state (key actors):** ball holder A10; A10 (60,45); A13 (54,65); D12 (68,55); ball {'x': 60.6, 'y': 45.5, 'z_m': 1.0}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 15.50 | rush | D10 | — | (68,44) → (63,44) | 0.8 |  |
| 15.50 | rush | D12 | — | (68,55) → (63,55) | 0.8 |  |
| 15.50 | rush | D13 | — | (68,66) → (63,66) | 0.8 |  |
| 16.00 | chase_kick | A13 | — | (54,65) → (79,52) | 1.7 |  |
| 16.00 | come_up | D15 | — | (92,50) → (86,50) | 1.6 |  |
| 16.00 | grubber_kick | A10 | A13 | (60,45) → (79,52) | 1.7 | Low kick between D10 and D12; A13 is behind A10 at the kick. |
| 16.40 | turn | D12 | — | (63,55) → (66,54) | 0.8 |  |
| 17.80 | freeze_frame | None | — | — | 5.7 | A13 gathers, no try. |

**Overlays:**
- kick_path_white (A10->A13, 16.00–17.70)
- ground_zone_green_translucent (polygon:(68,40)(84,40)(84,62)(68,62), 15.50–23.50) → EN: **SPACE BEHIND**
- label_chip_green_check (A13, 17.80–23.50) → EN: **BEHIND THEM**
- section_chip_top_left_2 (screen, 15.50–23.50) → EN: **B · GRUBBER**
- brand_chip_top_left (screen, 15.50–23.50) → EN: **SPORT IQ · GRUBBER KICK**

**VO EN:** Now he rolls a grubber through the gap. His chaser runs onto it, and the rushers have to turn.  

**Transition:** flash_to_freeze.  **Audio/SFX:** 16.0 s grubber kick; 17.8 s freeze click

## S6 · Why: the rush can't turn · 23.50–29.50 s

**Camera:** tactical_high, target (72,52), FOV 56°, slow 6-degree orbit.

**Initial state (key actors):** ball holder None; A10 (60,45); A13 (59.88,61.94); D12 (63,55); ball {'x': 64.47, 'y': 46.65, 'z_m': 0.11}. Freeze of master time 16.4 s.

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 23.70 | highlight | D12 | — | — | 5.5 |  |

**Overlays:**
- ground_zone_green_translucent (polygon:(68,40)(84,40)(84,62)(68,62), 23.70–29.50) → EN: **SPACE BEHIND**
- section_chip_top_left_2 (screen, 23.50–29.50) → EN: **WHY**
- brand_chip_top_left (screen, 23.50–29.50) → EN: **SPORT IQ · GRUBBER KICK**

**VO EN:** The faster they rush up, the bigger the space behind them, and the harder it is to turn.  

**Transition:** dark_dissolve_0.4s.  **Audio/SFX:** 23.5 s freeze click + ambience ducks -12 dB

## S7 · Rule card + CTA · 29.50–34.50 s

**Camera:** tactical_high, target (72,52), FOV 56°, static; frozen pitch blurred behind 80% dark overlay.

**Initial state (key actors):** ball holder A13; A10 (60,45); A13 (79,52); D12 (66,54); ball {'x': 79, 'y': 52, 'z_m': 1.0}. Freeze of master time 23.5 s.

**Overlays:**
- title_card (screen, 29.60–34.50) → EN: **THE GRUBBER**
- rule_line_1 (screen, 30.00–34.50) → EN: **Flat, rushing line?**
- rule_line_2 (screen, 30.80–34.50) → EN: **The space is behind it**
- cta_chip (screen, 32.30–34.50) → EN: **Pass or kick: what's your call against a rush?**
- section_chip_top_left_2 (screen, 29.50–34.50) → EN: **KEY PRINCIPLE**
- brand_chip_top_left (screen, 29.50–34.50) → EN: **SPORT IQ · GRUBBER KICK**

**VO EN:** If they rush up flat, kick behind them. Pass or kick?  

**Transition:** end.  **Audio/SFX:** 30.0 s soft UI tick per rule line

## Risks per scene

- **S4:** Must end in the exact S2 state.
