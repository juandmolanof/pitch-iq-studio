# EP017 — Tennis: Stop Running Back to the Centre · storyboard.md

One master timeline (EN only). Source of truth: `production.json` (this file is generated from it).

**Coordinates:** normalized 0-100; units: normalized 0-100 over a window around a full tennis court; x: 0 = 3.5 m behind player A's baseline, 100 = 3.5 m behind player B's baseline. A's baseline x 11.37, net x 50, B's baseline x 88.63; service lines x 32.6 / 67.4; y: 0 = 2 m outside A's left doubles sideline, 100 = 2 m outside the right one (as seen by A). Singles sidelines y 22.5 / 77.5, centre line y 50; court: singles 23.77 x 8.23 m (ITF)

```json
{
 "units": "normalized 0-100 over a window around a full tennis court",
 "x": "0 = 3.5 m behind player A's baseline, 100 = 3.5 m behind player B's baseline. A's baseline x 11.37, net x 50, B's baseline x 88.63; service lines x 32.6 / 67.4",
 "y": "0 = 2 m outside A's left doubles sideline, 100 = 2 m outside the right one (as seen by A). Singles sidelines y 22.5 / 77.5, centre line y 50",
 "size_m": {
  "x": 30.77,
  "y": 14.97
 },
 "court": "singles 23.77 x 8.23 m (ITF)"
}
```

## Teams and actors (initial position)

| ID | Team | ROLE EN | x | y |
|---|---|---|---|---|
| PA | PA | Our player | 10 | 66 |
| PB | PB | Opponent | 90 | 50 |

Teams: PA = Player A / our side (blue) (#2F6BFF); PB = Player B / opponent (orange) (#FF7A1A)
Initial state: {"ball_holder": "PA", "ball_position": {"x": 10.5, "y": 66, "z_m": 1.0}, "positions": "players[].initial_position"}

## S1 · Hook: still passed · 00.00–03.50 s

**Camera:** behind_baseline_high, target (50,50), FOV 50°, OPEN TIGHT: frame 0-1.2 s close-up on the key duel (players fill ~35-40% of frame height, ball visible), then pull out to the tactical framing by 2.0 s; then slow push-in 5%.

**Initial state (key actors):** ball holder PA; PA (10,66); PB (90,50); ball {'x': 10.5, 'y': 66, 'z_m': 1.0}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 00.20 | highlight | PA | — | — | 3.3 |  |

**Overlays:**
- hook_headline_xl (screen, 00.00–02.50) → EN: **BACK TO THE MIDDLE?
not quite**
- label_chip_question (PA, 00.60–03.50) → EN: **THE MIDDLE?**
- section_chip_top_left_2 (screen, 00.00–03.50) → EN: **WHY?**
- brand_chip_top_left (screen, 00.00–03.50) → EN: **SPORT IQ · RECOVERY**

**VO EN:** You ran back to the middle. And still got passed.  

**Transition:** cut.  **Audio/SFX:** 0.0 s court ambience; 3.2 s short riser 0.3 s

## S2 · Setup: his two shots · 03.50–07.00 s

**Camera:** behind_baseline_high, target (50,50), FOV 50°, static.

**Initial state (key actors):** ball holder PA; PA (10,66); PB (90,50); ball {'x': 10, 'y': 66, 'z_m': 1.0}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 03.80 | highlight | PB | — | — | 3.0 |  |

**Overlays:**
- two_lines_white (from (86,30), 03.80–07.00) → EN: **LINE · CROSS**
- section_chip_top_left_2 (screen, 03.50–07.00) → EN: **THE SETUP**
- brand_chip_top_left (screen, 03.50–07.00) → EN: **SPORT IQ · RECOVERY**

**VO EN:** You hit cross-court. Now he has two shots: line or cross.  

**Transition:** cut.  **Audio/SFX:** —

## S3 · A · Back to the centre · 07.00–14.00 s

**Camera:** behind_baseline_high, target (50,50), FOV 50°, static.

**Initial state (key actors):** ball holder PA; PA (10,66); PB (90,50); ball {'x': 10, 'y': 66, 'z_m': 1.0}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 07.20 | move_to_ball | PB | — | (90,50) → (88,30) | 1.0 |  |
| 07.30 | groundstroke | PA | — | (10,66) → (86,30) | 0.9 |  |
| 07.50 | recover | PA | — | (10,66) → (10,50) | 0.9 |  |
| 08.30 | passing_shot | PB | — | (86,30) → (16,25) | 0.9 |  |
| 08.50 | chase | PA | — | (10,50) → (12,28) | 0.7 |  |
| 09.20 | freeze_frame | None | — | — | 4.8 | PA stretched, ball passing. |

**Overlays:**
- target_zone_white ((10,50), 07.50–08.40) → EN: **CENTRE**
- red_x_icon_and_ring (PA, 09.20–14.00) → EN: **STRETCHED**
- section_chip_top_left_2 (screen, 07.00–14.00) → EN: **A · CENTRE**
- brand_chip_top_left (screen, 07.00–14.00) → EN: **SPORT IQ · RECOVERY**

**VO EN:** You run back to the centre mark. He goes down the line, and you're stretched.  

**Transition:** rewind_effect.  **Audio/SFX:** 7.3 s racquet hit; 8.3 s racquet hit; 9.2 s freeze click + short negative tone

## S4 · Reset: same start · 14.00–16.00 s

**Camera:** behind_baseline_high, target (50,50), FOV 50°, ease back to the setup framing.

**Initial state (key actors):** ball holder None; PA (12,28); PB (88,30); ball {'x': 16, 'y': 25, 'z_m': 0.11}

**Rewind restore:** ends exactly on `restore_state_at_end` (master time 0.0 s).

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 14.00 | rewind | None | — | — | 2.0 | Reverse the previous motion at ~4x with rewind treatment (desaturate 40%, chevrons) and end EXACTLY on restore_state_at_end (state at master time 0.0 s). |

**Overlays:**
- rewind_chevrons_center (screen, 14.00–16.00) → EN: **SAME START**
- section_chip_top_left_2 (screen, 14.00–16.00) → EN: **RESET**
- brand_chip_top_left (screen, 14.00–16.00) → EN: **SPORT IQ · RECOVERY**

**VO EN:** Same start.  

**Transition:** cut.  **Audio/SFX:** 14.0 s rewind whoosh (original/licensed)

## S5 · B · The bisector · 16.00–23.50 s

**Camera:** behind_baseline_high, target (50,50), FOV 50°, static.

**Initial state (key actors):** ball holder PA; PA (10,66); PB (90,50); ball {'x': 10.5, 'y': 66, 'z_m': 1.0}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 16.20 | move_to_ball | PB | — | (90,50) → (88,30) | 1.0 |  |
| 16.30 | groundstroke | PA | — | (10,66) → (86,30) | 0.9 |  |
| 16.50 | recover | PA | — | (10,66) → (10,42) | 0.9 |  |
| 17.30 | passing_shot | PB | — | (86,30) → (16,25) | 0.9 |  |
| 17.50 | chase | PA | — | (10,42) → (12,28) | 0.7 |  |
| 18.20 | freeze_frame | None | — | — | 5.3 | PA balanced on the ball. |

**Overlays:**
- bisector_line_green (from (86,30), 16.50–23.50) → EN: **MIDDLE OF HIS ANGLES**
- label_chip_green_check (PA, 18.20–23.50) → EN: **IN REACH**
- section_chip_top_left_2 (screen, 16.00–23.50) → EN: **B · BISECTOR**
- brand_chip_top_left (screen, 16.00–23.50) → EN: **SPORT IQ · RECOVERY**

**VO EN:** Now you stop a step short, in the middle of his angles. Same shot, and it's in reach.  

**Transition:** flash_to_freeze.  **Audio/SFX:** 16.3 s racquet hit; 17.3 s racquet hit; 18.2 s freeze click

## S6 · Why: split his angle · 23.50–29.50 s

**Camera:** behind_baseline_high, target (50,50), FOV 50°, slow 6-degree orbit.

**Initial state (key actors):** ball holder None; PA (10,42); PB (88,30); ball {'x': 78.22, 'y': 29.44, 'z_m': 0.11}. Freeze of master time 17.4 s.

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 23.70 | highlight | PA | — | — | 5.5 |  |

**Overlays:**
- bisector_line_green (from (86,30), 23.70–29.50) → EN: **HIS ANGLE, SPLIT**
- section_chip_top_left_2 (screen, 23.50–29.50) → EN: **WHY**
- brand_chip_top_left (screen, 23.50–29.50) → EN: **SPORT IQ · RECOVERY**

**VO EN:** Draw his line and his cross. Stand in the middle of those, not the middle of the court.  

**Transition:** dark_dissolve_0.4s.  **Audio/SFX:** 23.5 s freeze click + ambience ducks -12 dB

## S7 · Rule card + CTA · 29.50–38.00 s

**Camera:** behind_baseline_high, target (50,50), FOV 50°, static; frozen pitch blurred behind 80% dark overlay.

**Initial state (key actors):** ball holder None; PA (12,28); PB (88,30); ball {'x': 16, 'y': 25, 'z_m': 0.11}. Freeze of master time 23.5 s.

**Overlays:**
- title_card (screen, 29.60–38.00) → EN: **RECOVER SMART**
- rule_line_1 (screen, 30.00–38.00) → EN: **Draw his two shots**
- rule_line_2 (screen, 30.80–38.00) → EN: **Split the angle**
- cta_chip (screen, 32.30–34.50) → EN: **After a cross-court shot, where do you recover?**
- follow_cta_card (screen, 34.50–38.00) → EN: **FOLLOW · NEW PLAY TUE · THU · SAT**
- section_chip_top_left_2 (screen, 29.50–38.00) → EN: **KEY PRINCIPLE**
- brand_chip_top_left (screen, 29.50–38.00) → EN: **SPORT IQ · RECOVERY**

**VO EN:** Middle of his angles, not the middle of the court. Where do you recover? Follow for a new play every Tuesday, Thursday and Saturday.  

**Transition:** end.  **Audio/SFX:** 30.0 s soft UI tick per rule line

## Risks per scene

- **S4:** Must end in the exact S2 state.
