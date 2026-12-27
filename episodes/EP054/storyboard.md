# EP054 — Serve +1: Plan Your Next Shot · storyboard.md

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
| PA | PA | Our server | 10 | 53 |
| PB | PB | Returner | 89 | 35 |

Teams: PA = Player A / our side (blue) (#2F6BFF); PB = Player B / opponent (orange) (#FF7A1A)
Initial state: {"ball_holder": "PA", "ball_position": {"x": 10.5, "y": 53, "z_m": 1.0}, "positions": "players[].initial_position"}

## S1 · Hook: right back to him · 00.00–03.50 s

**Camera:** behind_baseline_high, target (50,50), FOV 50°, OPEN TIGHT: frame 0-1.2 s close-up on the key duel (players fill ~35-40% of frame height, ball visible), then pull out to the tactical framing by 2.0 s; then slow push-in 5%.

**Initial state (key actors):** ball holder PA; PA (10,53); PB (89,35); ball {'x': 10.5, 'y': 53, 'z_m': 1.0}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 00.20 | highlight | PA | — | — | 3.3 |  |

**Overlays:**
- hook_headline_xl (screen, 00.00–02.50) → EN: **GREAT SERVE
then what?**
- label_chip_question (PA, 00.60–03.50) → EN: **THEN WHAT?**
- section_chip_top_left_2 (screen, 00.00–03.50) → EN: **WHY?**
- brand_chip_top_left (screen, 00.00–03.50) → EN: **SPORT IQ · SERVE +1**

**VO EN:** Great serve. Then he hits it right back to him.  

**Transition:** cut.  **Audio/SFX:** 0.0 s court ambience; 3.2 s short riser 0.3 s

## S2 · Setup: the plan · 03.50–07.00 s

**Camera:** behind_baseline_high, target (50,50), FOV 50°, static.

**Initial state (key actors):** ball holder PA; PA (10,53); PB (89,35); ball {'x': 10, 'y': 53, 'z_m': 1.0}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 03.80 | highlight | PB | — | — | 3.0 |  |

**Overlays:**
- target_zone_white ((66,24), 03.50–07.00) → EN: **WIDE**
- section_chip_top_left_2 (screen, 03.50–07.00) → EN: **THE SETUP**
- brand_chip_top_left (screen, 03.50–07.00) → EN: **SPORT IQ · SERVE +1**

**VO EN:** A wide serve pulls him out of the court.  

**Transition:** cut.  **Audio/SFX:** —

## S3 · A · Back to him · 07.00–14.00 s

**Camera:** behind_baseline_high, target (50,50), FOV 50°, static.

**Initial state (key actors):** ball holder PA; PA (10,53); PB (89,35); ball {'x': 10, 'y': 53, 'z_m': 1.0}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 07.20 | stretch_wide | PB | — | (89,35) → (72,18) | 0.8 |  |
| 07.30 | recover | PA | — | (10,53) → (12,50) | 0.7 |  |
| 07.30 | serve | PA | PB | (10,53) → (72,18) | 0.7 |  |
| 08.10 | return | PB | PA | (72,18) → (12,50) | 0.9 |  |
| 08.20 | recover | PB | — | (72,18) → (84,30) | 0.9 |  |
| 09.10 | groundstroke | PA | PB | (12,50) → (84,30) | 0.9 |  |
| 10.00 | freeze_frame | None | — | — | 4.0 | PB balanced, rally neutral. |

**Overlays:**
- shot_line_white (PA->PB, 09.10–10.00)
- red_x_icon_and_ring (PB, 10.00–14.00) → EN: **BACK TO HIM**
- section_chip_top_left_2 (screen, 07.00–14.00) → EN: **A · BACK TO HIM**
- brand_chip_top_left (screen, 07.00–14.00) → EN: **SPORT IQ · SERVE +1**

**VO EN:** Wide serve, good return. Then he hits it right back to the returner, and the advantage is gone.  

**Transition:** rewind_effect.  **Audio/SFX:** 7.3 s serve; 8.1 s racquet hit; 9.1 s racquet hit; 10.0 s freeze click + short negative tone

## S4 · Reset: same start · 14.00–16.00 s

**Camera:** behind_baseline_high, target (50,50), FOV 50°, ease back to the setup framing.

**Initial state (key actors):** ball holder PB; PA (12,50); PB (84,30); ball {'x': 84, 'y': 30, 'z_m': 1.0}

**Rewind restore:** ends exactly on `restore_state_at_end` (master time 0.0 s).

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 14.00 | rewind | None | — | — | 2.0 | Reverse the previous motion at ~4x with rewind treatment (desaturate 40%, chevrons) and end EXACTLY on restore_state_at_end (state at master time 0.0 s). |

**Overlays:**
- rewind_chevrons_center (screen, 14.00–16.00) → EN: **SAME START**
- section_chip_top_left_2 (screen, 14.00–16.00) → EN: **RESET**
- brand_chip_top_left (screen, 14.00–16.00) → EN: **SPORT IQ · SERVE +1**

**VO EN:** Same start.  

**Transition:** cut.  **Audio/SFX:** 14.0 s rewind whoosh (original/licensed)

## S5 · B · Into the open court · 16.00–23.50 s

**Camera:** behind_baseline_high, target (50,50), FOV 50°, static.

**Initial state (key actors):** ball holder PA; PA (10,53); PB (89,35); ball {'x': 10.5, 'y': 53, 'z_m': 1.0}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 16.20 | stretch_wide | PB | — | (89,35) → (72,18) | 0.8 |  |
| 16.30 | recover | PA | — | (10,53) → (12,50) | 0.7 |  |
| 16.30 | serve | PA | PB | (10,53) → (72,18) | 0.7 |  |
| 17.10 | return | PB | PA | (72,18) → (12,50) | 0.9 |  |
| 17.20 | recover | PB | — | (72,18) → (82,40) | 0.9 |  |
| 18.10 | groundstroke | PA | — | (12,50) → (80,74) | 0.9 |  |
| 18.20 | chase | PB | — | (82,40) → (84,58) | 0.8 |  |
| 19.00 | freeze_frame | None | — | — | 4.5 | PB stretched toward the open court. |

**Overlays:**
- ground_zone_green_translucent (polygon:(70,55)(90,55)(90,78)(70,78), 17.20–23.50) → EN: **OPEN COURT**
- shot_line_white (PA->(80,74), 18.10–19.00)
- label_chip_green_check (PB, 19.00–23.50) → EN: **STRETCHED**
- section_chip_top_left_2 (screen, 16.00–23.50) → EN: **B · OPEN COURT**
- brand_chip_top_left (screen, 16.00–23.50) → EN: **SPORT IQ · SERVE +1**

**VO EN:** Same serve, same return. Now the next shot goes into the open court, and he's stretched.  

**Transition:** flash_to_freeze.  **Audio/SFX:** 16.3 s serve; 17.1 s racquet hit; 18.1 s racquet hit; 19.0 s freeze click

## S6 · Why: plan two shots · 23.50–29.50 s

**Camera:** behind_baseline_high, target (50,50), FOV 50°, slow 6-degree orbit.

**Initial state (key actors):** ball holder None; PA (12,50); PB (82,40); ball {'x': 12.0, 'y': 50.0, 'z_m': 0.11}. Freeze of master time 18.1 s.

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 23.70 | highlight | PB | — | — | 5.5 |  |

**Overlays:**
- two_step_panel (screen, 23.70–29.50) → EN: **SERVE → +1**
- section_chip_top_left_2 (screen, 23.50–29.50) → EN: **WHY**
- brand_chip_top_left (screen, 23.50–29.50) → EN: **SPORT IQ · SERVE +1**

**VO EN:** The serve opens the court. The plus one goes where he isn't. Plan both before you serve.  

**Transition:** dark_dissolve_0.4s.  **Audio/SFX:** 23.5 s freeze click + ambience ducks -12 dB

## S7 · Rule card + CTA · 29.50–38.00 s

**Camera:** behind_baseline_high, target (50,50), FOV 50°, static; frozen pitch blurred behind 80% dark overlay.

**Initial state (key actors):** ball holder None; PA (12,50); PB (84,58); ball {'x': 80, 'y': 74, 'z_m': 0.11}. Freeze of master time 23.5 s.

**Overlays:**
- title_card (screen, 29.60–38.00) → EN: **SERVE +1**
- rule_line_1 (screen, 30.00–38.00) → EN: **Serve to open the court**
- rule_line_2 (screen, 30.80–38.00) → EN: **+1 where he isn't**
- cta_chip (screen, 32.30–34.50) → EN: **Do you plan your next shot before you serve?**
- follow_cta_card (screen, 34.50–38.00) → EN: **FOLLOW · NEW PLAY TUE · THU · SAT**
- section_chip_top_left_2 (screen, 29.50–38.00) → EN: **KEY PRINCIPLE**
- brand_chip_top_left (screen, 29.50–38.00) → EN: **SPORT IQ · SERVE +1**

**VO EN:** The serve opens it, the plus one goes where he isn't. Do you plan it? Follow for a new play every Tuesday, Thursday and Saturday.  

**Transition:** end.  **Audio/SFX:** 30.0 s soft UI tick per rule line

## Risks per scene

- **S4:** Must end in the exact S2 state.
