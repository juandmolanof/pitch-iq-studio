# EP030 — Run Around It: The Inside-Out Forehand · storyboard.md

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
| PA | PA | Our player (right-handed) | 10 | 50 |
| PB | PB | Opponent (right-handed) | 90 | 50 |

Teams: PA = Player A / our side (blue) (#2F6BFF); PB = Player B / opponent (orange) (#FF7A1A)
Initial state: {"ball_holder": "PB", "ball_position": {"x": 89.5, "y": 50, "z_m": 1.0}, "positions": "players[].initial_position"}

## S1 · Hook: why run around? · 00.00–03.50 s

**Camera:** behind_baseline_high, target (50,50), FOV 50°, OPEN TIGHT: frame 0-1.2 s close-up on the key duel (players fill ~35-40% of frame height, ball visible), then pull out to the tactical framing by 2.0 s; then slow push-in 5%.

**Initial state (key actors):** ball holder PB; PA (10,50); PB (90,50); ball {'x': 89.5, 'y': 50, 'z_m': 1.0}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 00.20 | highlight | PA | — | — | 3.3 |  |

**Overlays:**
- hook_headline_xl (screen, 00.00–02.50) → EN: **WHY RUN AROUND?
inside-out**
- label_chip_question (PA, 00.60–03.50) → EN: **WHY?**
- section_chip_top_left_2 (screen, 00.00–03.50) → EN: **WHY?**
- brand_chip_top_left (screen, 00.00–03.50) → EN: **SPORT IQ · INSIDE-OUT**

**VO EN:** Why do pros run all the way around their backhand?  

**Transition:** cut.  **Audio/SFX:** 0.0 s court ambience; 3.2 s short riser 0.3 s

## S2 · Setup: a slow ball · 03.50–07.00 s

**Camera:** behind_baseline_high, target (50,50), FOV 50°, static.

**Initial state (key actors):** ball holder PB; PA (10,50); PB (90,50); ball {'x': 90, 'y': 50, 'z_m': 1.0}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 03.80 | highlight | PA | — | — | 3.0 |  |

**Overlays:**
- label_chip_white (PA, 03.80–07.00) → EN: **TIME**
- section_chip_top_left_2 (screen, 03.50–07.00) → EN: **THE SETUP**
- brand_chip_top_left (screen, 03.50–07.00) → EN: **SPORT IQ · INSIDE-OUT**

**VO EN:** A slow ball to your backhand side. You have time.  

**Transition:** cut.  **Audio/SFX:** —

## S3 · A · Backhand cross · 07.00–14.00 s

**Camera:** behind_baseline_high, target (50,50), FOV 50°, static.

**Initial state (key actors):** ball holder PB; PA (10,50); PB (90,50); ball {'x': 90, 'y': 50, 'z_m': 1.0}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 07.30 | groundstroke | PB | — | (90,50) → (14,38) | 1.2 |  |
| 07.40 | set_up_backhand | PA | — | (10,50) → (12,42) | 0.9 |  |
| 08.50 | groundstroke | PA | — | (14,38) → (84,30) | 1.0 |  |
| 08.60 | step_in_forehand | PB | — | (90,50) → (86,32) | 0.8 |  |
| 09.60 | freeze_frame | None | — | — | 4.4 | PB set on his forehand. |

**Overlays:**
- shot_line_white (PA->(84,30), 08.50–09.50)
- red_x_icon_and_ring (PB, 09.60–14.00) → EN: **HIS FOREHAND**
- section_chip_top_left_2 (screen, 07.00–14.00) → EN: **A · BACKHAND**
- brand_chip_top_left (screen, 07.00–14.00) → EN: **SPORT IQ · INSIDE-OUT**

**VO EN:** You hit a safe backhand cross-court. Straight into his forehand, and now he attacks.  

**Transition:** rewind_effect.  **Audio/SFX:** 7.3 s racquet hit; 8.5 s racquet hit; 9.6 s freeze click + short negative tone

## S4 · Reset: same start · 14.00–16.00 s

**Camera:** behind_baseline_high, target (50,50), FOV 50°, ease back to the setup framing.

**Initial state (key actors):** ball holder None; PA (12,42); PB (86,32); ball {'x': 84, 'y': 30, 'z_m': 0.11}

**Rewind restore:** ends exactly on `restore_state_at_end` (master time 0.0 s).

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 14.00 | rewind | None | — | — | 2.0 | Reverse the previous motion at ~4x with rewind treatment (desaturate 40%, chevrons) and end EXACTLY on restore_state_at_end (state at master time 0.0 s). |

**Overlays:**
- rewind_chevrons_center (screen, 14.00–16.00) → EN: **SAME START**
- section_chip_top_left_2 (screen, 14.00–16.00) → EN: **RESET**
- brand_chip_top_left (screen, 14.00–16.00) → EN: **SPORT IQ · INSIDE-OUT**

**VO EN:** Same start.  

**Transition:** cut.  **Audio/SFX:** 14.0 s rewind whoosh (original/licensed)

## S5 · B · Run around it · 16.00–23.50 s

**Camera:** behind_baseline_high, target (50,50), FOV 50°, static.

**Initial state (key actors):** ball holder PB; PA (10,50); PB (90,50); ball {'x': 89.5, 'y': 50, 'z_m': 1.0}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 16.30 | run_around | PA | — | (10,50) → (12,31) | 1.0 |  |
| 16.30 | groundstroke | PB | — | (90,50) → (14,38) | 1.2 |  |
| 17.50 | groundstroke | PA | — | (14,38) → (84,72) | 1.0 |  |
| 17.60 | stretch_backhand | PB | — | (90,50) → (86,68) | 0.9 |  |
| 18.60 | freeze_frame | None | — | — | 4.9 | PB stretched on his backhand. |

**Overlays:**
- run_line_dashed_blue (PA path, 16.30–17.30) → EN: **RUN AROUND**
- shot_line_white (PA->(84,72), 17.50–18.50)
- label_chip_green_check (PB, 18.60–23.50) → EN: **HIS BACKHAND**
- section_chip_top_left_2 (screen, 16.00–23.50) → EN: **B · INSIDE-OUT**
- brand_chip_top_left (screen, 16.00–23.50) → EN: **SPORT IQ · INSIDE-OUT**

**VO EN:** Now you run around it and hit your forehand inside-out, into his backhand corner. Only when you have time.  

**Transition:** flash_to_freeze.  **Audio/SFX:** 16.3 s racquet hit; 17.5 s racquet hit; 18.6 s freeze click

## S6 · Why: your best shot to his weaker side · 23.50–29.50 s

**Camera:** behind_baseline_high, target (50,50), FOV 50°, slow 6-degree orbit.

**Initial state (key actors):** ball holder None; PA (12,31); PB (90,50); ball {'x': 14.0, 'y': 38.0, 'z_m': 0.11}. Freeze of master time 17.5 s.

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 23.70 | highlight | PA | — | — | 5.5 |  |

**Overlays:**
- ground_zone_red_translucent (polygon:(11,55)(30,55)(30,78)(11,78), 23.70–29.50) → EN: **OPEN**
- section_chip_top_left_2 (screen, 23.50–29.50) → EN: **WHY**
- brand_chip_top_left (screen, 23.50–29.50) → EN: **SPORT IQ · INSIDE-OUT**

**VO EN:** Your best shot to his weaker side. The price: your forehand side opens.  

**Transition:** dark_dissolve_0.4s.  **Audio/SFX:** 23.5 s freeze click + ambience ducks -12 dB

## S7 · Rule card + CTA · 29.50–38.00 s

**Camera:** behind_baseline_high, target (50,50), FOV 50°, static; frozen pitch blurred behind 80% dark overlay.

**Initial state (key actors):** ball holder None; PA (12,31); PB (86,68); ball {'x': 84, 'y': 72, 'z_m': 0.11}. Freeze of master time 23.5 s.

**Overlays:**
- title_card (screen, 29.60–38.00) → EN: **INSIDE-OUT**
- rule_line_1 (screen, 30.00–38.00) → EN: **Only with time**
- rule_line_2 (screen, 30.80–38.00) → EN: **Forehand to his backhand**
- cta_chip (screen, 32.30–34.50) → EN: **Do you run around your backhand?**
- follow_cta_card (screen, 34.50–38.00) → EN: **FOLLOW · NEW PLAY TUE · THU · SAT**
- section_chip_top_left_2 (screen, 29.50–38.00) → EN: **KEY PRINCIPLE**
- brand_chip_top_left (screen, 29.50–38.00) → EN: **SPORT IQ · INSIDE-OUT**

**VO EN:** Time on the ball? Forehand to his backhand. Do you run around it? Follow for a new play every Tuesday, Thursday and Saturday.  

**Transition:** end.  **Audio/SFX:** 30.0 s soft UI tick per rule line

## Risks per scene

- **S4:** Must end in the exact S2 state.
