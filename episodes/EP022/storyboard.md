# EP022 — Rugby 2-on-1: Draw Before You Pass · storyboard.md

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
| A10 | A | Ball carrier | 60 | 40 |
| A13 | A | Support runner | 56 | 55 |
| D13 | D | Last defender | 72 | 48 |
| D12 | D | Defender (beaten, inside) | 64 | 30 |

Teams: A = Attacking team (in possession) (#2F6BFF); D = Defending team (#FF7A1A)
Initial state: {"ball_holder": "A10", "ball_position": {"x": 60.6, "y": 40.5, "z_m": 1.0}, "positions": "players[].initial_position"}

## S1 · Hook: still tackled · 00.00–03.50 s

**Camera:** tactical_high, target (66,48), FOV 55°, slow push-in 5%.

**Initial state (key actors):** ball holder A10; A10 (60,40); A13 (56,55); D13 (72,48); ball {'x': 60.6, 'y': 40.5, 'z_m': 1.0}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 00.20 | highlight | D13 | — | — | 3.3 |  |

**Overlays:**
- count_chip_white (screen, 00.60–03.50) → EN: **2 v 1**
- section_chip_top_left_2 (screen, 00.00–03.50) → EN: **WHY?**
- brand_chip_top_left (screen, 00.00–03.50) → EN: **SPORT IQ · RUGBY 2-ON-1**

**VO EN:** Two attackers, one defender. Why do they still get tackled?  

**Transition:** cut.  **Audio/SFX:** 0.0 s stadium ambience; 3.2 s short riser 0.3 s

## S2 · Setup: the 2-on-1 · 03.50–07.00 s

**Camera:** tactical_high, target (66,48), FOV 55°, static.

**Initial state (key actors):** ball holder A10; A10 (60,40); A13 (56,55); D13 (72,48); ball {'x': 60, 'y': 40, 'z_m': 1.0}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 03.80 | highlight | A13 | — | — | 3.0 |  |

**Overlays:**
- label_chip_white (A10, 03.50–07.00) → EN: **CARRIER**
- label_chip_white (A13, 03.90–07.00) → EN: **SUPPORT**
- label_chip_orange_ring (D13, 04.30–07.00) → EN: **DEFENDER**
- section_chip_top_left_2 (screen, 03.50–07.00) → EN: **THE SETUP**
- brand_chip_top_left (screen, 03.50–07.00) → EN: **SPORT IQ · RUGBY 2-ON-1**

**VO EN:** Ball carrier, support runner, and one defender.  

**Transition:** cut.  **Audio/SFX:** —

## S3 · A · Pass early · 07.00–13.50 s

**Camera:** tactical_high, target (66,48), FOV 55°, static.

**Initial state (key actors):** ball holder A10; A10 (60,40); A13 (56,55); D13 (72,48); ball {'x': 60, 'y': 40, 'z_m': 1.0}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 07.00 | carry | A10 | — | (60,40) → (62,41) | 0.4 |  |
| 07.00 | support_run | A13 | — | (56,55) → (60,56) | 0.9 |  |
| 07.40 | spin_pass | A10 | A13 | (62,41) → (60,56) | 0.5 | Early pass, backward. |
| 07.50 | drift | D13 | — | (72,48) → (66,57) | 1.3 | D13 drifts onto A13. |
| 07.90 | carry | A13 | — | (60,56) → (63,57) | 0.9 |  |
| 08.90 | freeze_frame | None | — | — | 4.6 | Freeze just before the tackle. |

**Overlays:**
- pass_line_solid_white (A10->A13, 07.40–07.90)
- red_x_icon_and_ring (A13, 08.90–13.50) → EN: **2 v 1 BECAME 1 v 1**
- section_chip_top_left_2 (screen, 07.00–13.50) → EN: **A · EARLY**
- brand_chip_top_left (screen, 07.00–13.50) → EN: **SPORT IQ · RUGBY 2-ON-1**

**VO EN:** He passes early. The defender just drifts across and catches the receiver.  

**Transition:** rewind_effect.  **Audio/SFX:** 7.4 s pass; 8.9 s freeze click + short negative tone

## S4 · Reset: same start · 13.50–15.50 s

**Camera:** tactical_high, target (66,48), FOV 55°, ease back to the setup framing.

**Initial state (key actors):** ball holder A13; A10 (62,41); A13 (63,57); D13 (66,57); ball {'x': 63, 'y': 57, 'z_m': 1.0}

**Rewind restore:** ends exactly on `restore_state_at_end` (master time 0.0 s).

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 13.50 | rewind | None | — | — | 2.0 | Reverse the previous motion at ~4x with rewind treatment (desaturate 40%, chevrons) and end EXACTLY on restore_state_at_end (state at master time 0.0 s). |

**Overlays:**
- rewind_chevrons_center (screen, 13.50–15.50) → EN: **SAME START**
- section_chip_top_left_2 (screen, 13.50–15.50) → EN: **RESET**
- brand_chip_top_left (screen, 13.50–15.50) → EN: **SPORT IQ · RUGBY 2-ON-1**

**VO EN:** Same start.  

**Transition:** cut.  **Audio/SFX:** 13.5 s rewind whoosh (original/licensed)

## S5 · B · Fix, then pass · 15.50–23.50 s

**Camera:** tactical_high, target (66,48), FOV 55°, static.

**Initial state (key actors):** ball holder A10; A10 (60,40); A13 (56,55); D13 (72,48); ball {'x': 60.6, 'y': 40.5, 'z_m': 1.0}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 15.50 | carry_at_inside_shoulder | A10 | — | (60,40) → (70,46) | 1.4 |  |
| 15.50 | support_run | A13 | — | (56,55) → (67,58) | 1.8 | Stays behind the carrier. |
| 15.90 | commit_to_carrier | D13 | — | (72,48) → (71.5,45.5) | 1.0 | D13 has to take the carrier. |
| 16.90 | spin_pass | A10 | A13 | (70,46) → (67.0,58.0) | 0.4 | Late pass, backward. |
| 17.50 | line_break | A13 | — | (67,58) → (80,60) | 1.2 |  |
| 18.70 | freeze_frame | None | — | — | 4.8 | Freeze as A13 breaks the line, no try. |

**Overlays:**
- run_line_dashed_blue (A10 path, 15.50–16.90)
- pass_line_solid_white (A10->A13, 16.90–17.30)
- label_chip_green_check (A13, 18.70–23.50) → EN: **SPACE**
- section_chip_top_left_2 (screen, 15.50–23.50) → EN: **B · FIX HIM**
- brand_chip_top_left (screen, 15.50–23.50) → EN: **SPORT IQ · RUGBY 2-ON-1**

**VO EN:** Now he runs straight at the defender's inside shoulder. The defender commits, the pass goes late, and the support runner is in space.  

**Transition:** flash_to_freeze.  **Audio/SFX:** 16.9 s pass; 18.7 s freeze click

## S6 · Why: one defender, one choice · 23.50–29.50 s

**Camera:** tactical_high, target (66,48), FOV 55°, slow 6-degree orbit.

**Initial state (key actors):** ball holder None; A10 (70,46); A13 (64.56,57.33); D13 (71.5,45.5); ball {'x': 70.0, 'y': 46.0, 'z_m': 0.11}. Freeze of master time 16.9 s.

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 23.70 | highlight | D13 | — | — | 5.5 | D13 ring; dotted line D13 -> A13 crossed out. |

**Overlays:**
- label_chip_orange (D13, 23.70–29.50) → EN: **COMMITTED**
- blocked_line_red (D13->A13, 24.70–29.50) → EN: **TOO FAR**
- section_chip_top_left_2 (screen, 23.50–29.50) → EN: **WHY**
- brand_chip_top_left (screen, 23.50–29.50) → EN: **SPORT IQ · RUGBY 2-ON-1**

**VO EN:** Once the defender commits to the carrier, he can't get to the support runner.  

**Transition:** dark_dissolve_0.4s.  **Audio/SFX:** 23.5 s freeze click + ambience ducks -12 dB

## S7 · Rule card + CTA · 29.50–34.50 s

**Camera:** tactical_high, target (66,48), FOV 55°, static; frozen pitch blurred behind 80% dark overlay.

**Initial state (key actors):** ball holder A13; A10 (70,46); A13 (80,60); D13 (71.5,45.5); ball {'x': 80, 'y': 60, 'z_m': 1.0}. Freeze of master time 23.5 s.

**Overlays:**
- title_card (screen, 29.60–34.50) → EN: **RUGBY 2-ON-1**
- rule_line_1 (screen, 30.00–34.50) → EN: **Run at his inside shoulder**
- rule_line_2 (screen, 30.80–34.50) → EN: **Pass once he commits**
- cta_chip (screen, 32.30–34.50) → EN: **When would you pass: early or late?**
- section_chip_top_left_2 (screen, 29.50–34.50) → EN: **KEY PRINCIPLE**
- brand_chip_top_left (screen, 29.50–34.50) → EN: **SPORT IQ · RUGBY 2-ON-1**

**VO EN:** Fix the defender, then pass. Early or late: when would you pass?  

**Transition:** end.  **Audio/SFX:** 30.0 s soft UI tick per rule line

## Risks per scene

- **S4:** Must end in the exact S2 state.
