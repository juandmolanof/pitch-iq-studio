# EP048 — He Rushed the Net? Go Over Him · storyboard.md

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
| PA | PA | Our player | 10 | 50 |
| PB | PB | Opponent (rushes the net) | 72 | 50 |

Teams: PA = Player A / our side (blue) (#2F6BFF); PB = Player B / opponent (orange) (#FF7A1A)
Initial state: {"ball_holder": "PB", "ball_position": {"x": 71.5, "y": 50, "z_m": 1.0}, "positions": "players[].initial_position"}

## S1 · Hook: at him again · 00.00–03.50 s

**Camera:** behind_baseline_high, target (50,50), FOV 50°, OPEN TIGHT: frame 0-1.2 s close-up on the key duel (players fill ~35-40% of frame height, ball visible), then pull out to the tactical framing by 2.0 s; then slow push-in 5%.

**Initial state (key actors):** ball holder PB; PA (10,50); PB (72,50); ball {'x': 71.5, 'y': 50, 'z_m': 1.0}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 00.20 | highlight | PB | — | — | 3.3 |  |

**Overlays:**
- hook_headline_xl (screen, 00.00–02.50) → EN: **AT THE NET?
go over**
- label_chip_question (PB, 00.60–03.50) → EN: **AT HIM?**
- section_chip_top_left_2 (screen, 00.00–03.50) → EN: **WHY?**
- brand_chip_top_left (screen, 00.00–03.50) → EN: **SPORT IQ · THE LOB**

**VO EN:** He's glued to the net. You keep hitting it at him.  

**Transition:** cut.  **Audio/SFX:** 0.0 s court ambience; 3.2 s short riser 0.3 s

## S2 · Setup: he's coming in · 03.50–07.00 s

**Camera:** behind_baseline_high, target (50,50), FOV 50°, static.

**Initial state (key actors):** ball holder PB; PA (10,50); PB (72,50); ball {'x': 72, 'y': 50, 'z_m': 1.0}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 03.80 | highlight | PB | — | — | 3.0 |  |

**Overlays:**
- arrow_orange (PB, 03.80–07.00) → EN: **CLOSING IN**
- section_chip_top_left_2 (screen, 03.50–07.00) → EN: **THE SETUP**
- brand_chip_top_left (screen, 03.50–07.00) → EN: **SPORT IQ · THE LOB**

**VO EN:** He hits an approach and closes on the net.  

**Transition:** cut.  **Audio/SFX:** —

## S3 · A · Drive at him · 07.00–13.50 s

**Camera:** behind_baseline_high, target (50,50), FOV 50°, static.

**Initial state (key actors):** ball holder PB; PA (10,50); PB (72,50); ball {'x': 72, 'y': 50, 'z_m': 1.0}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 07.30 | close_net | PB | — | (72,50) → (58,52) | 1.0 |  |
| 07.30 | approach_shot | PB | — | (72,50) → (16,44) | 1.1 |  |
| 07.40 | set_up | PA | — | (10,50) → (12,46) | 0.8 |  |
| 08.40 | passing_shot | PA | PB | (16,44) → (58,52) | 0.6 |  |
| 09.00 | freeze_frame | None | — | — | 4.5 | PB set for an easy volley. |

**Overlays:**
- shot_line_white (PA->PB, 08.40–09.00)
- red_x_icon_and_ring (PB, 09.00–13.50) → EN: **EASY VOLLEY**
- section_chip_top_left_2 (screen, 07.00–13.50) → EN: **A · AT HIM**
- brand_chip_top_left (screen, 07.00–13.50) → EN: **SPORT IQ · THE LOB**

**VO EN:** You drive it hard, right at him. Easy volley.  

**Transition:** rewind_effect.  **Audio/SFX:** 7.3 s racquet hit; 8.4 s racquet hit; 9.0 s freeze click + short negative tone

## S4 · Reset: same start · 13.50–15.50 s

**Camera:** behind_baseline_high, target (50,50), FOV 50°, ease back to the setup framing.

**Initial state (key actors):** ball holder PB; PA (12,46); PB (58,52); ball {'x': 58, 'y': 52, 'z_m': 1.0}

**Rewind restore:** ends exactly on `restore_state_at_end` (master time 0.0 s).

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 13.50 | rewind | None | — | — | 2.0 | Reverse the previous motion at ~4x with rewind treatment (desaturate 40%, chevrons) and end EXACTLY on restore_state_at_end (state at master time 0.0 s). |

**Overlays:**
- rewind_chevrons_center (screen, 13.50–15.50) → EN: **SAME START**
- section_chip_top_left_2 (screen, 13.50–15.50) → EN: **RESET**
- brand_chip_top_left (screen, 13.50–15.50) → EN: **SPORT IQ · THE LOB**

**VO EN:** Same start.  

**Transition:** cut.  **Audio/SFX:** 13.5 s rewind whoosh (original/licensed)

## S5 · B · Over him · 15.50–23.00 s

**Camera:** behind_baseline_high, target (50,50), FOV 50°, static.

**Initial state (key actors):** ball holder PB; PA (10,50); PB (72,50); ball {'x': 71.5, 'y': 50, 'z_m': 1.0}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 15.80 | close_net | PB | — | (72,50) → (58,52) | 1.0 |  |
| 15.80 | approach_shot | PB | — | (72,50) → (16,44) | 1.1 |  |
| 15.90 | set_up | PA | — | (10,50) → (12,46) | 0.8 |  |
| 16.90 | lob | PA | — | (16,44) → (84,54) | 1.6 |  |
| 17.10 | turn_and_chase | PB | — | (58,52) → (68,53) | 1.0 |  |
| 18.10 | freeze_frame | None | — | — | 4.9 | PB turned, running back. |

**Overlays:**
- lob_arc_white (PA->(84,54), 16.90–18.50)
- ground_zone_green_translucent (polygon:(66,30)(89,30)(89,70)(66,70), 16.90–23.00) → EN: **BEHIND HIM**
- label_chip_green_check (PB, 18.10–23.00) → EN: **OFF THE NET**
- section_chip_top_left_2 (screen, 15.50–23.00) → EN: **B · OVER HIM**
- brand_chip_top_left (screen, 15.50–23.00) → EN: **SPORT IQ · THE LOB**

**VO EN:** Now you lift it over him, deep. He has to turn and run back.  

**Transition:** flash_to_freeze.  **Audio/SFX:** 15.8 s racquet hit; 16.9 s racquet hit; 18.1 s freeze click

## S6 · Why: the space behind · 23.00–29.00 s

**Camera:** behind_baseline_high, target (50,50), FOV 50°, slow 6-degree orbit.

**Initial state (key actors):** ball holder None; PA (12,46); PB (58,52); ball {'x': 16.0, 'y': 44.0, 'z_m': 0.11}. Freeze of master time 16.9 s.

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 23.20 | highlight | PB | — | — | 5.5 |  |

**Overlays:**
- ground_zone_green_translucent (polygon:(66,30)(89,30)(89,70)(66,70), 23.20–29.00) → EN: **HIS EMPTY COURT**
- section_chip_top_left_2 (screen, 23.00–29.00) → EN: **WHY**
- brand_chip_top_left (screen, 23.00–29.00) → EN: **SPORT IQ · THE LOB**

**VO EN:** The closer he comes to the net, the more space he leaves behind him.  

**Transition:** dark_dissolve_0.4s.  **Audio/SFX:** 23.0 s freeze click + ambience ducks -12 dB

## S7 · Rule card + CTA · 29.00–37.50 s

**Camera:** behind_baseline_high, target (50,50), FOV 50°, static; frozen pitch blurred behind 80% dark overlay.

**Initial state (key actors):** ball holder None; PA (12,46); PB (68,53); ball {'x': 84, 'y': 54, 'z_m': 0.11}. Freeze of master time 23.0 s.

**Overlays:**
- title_card (screen, 29.10–37.50) → EN: **GO OVER HIM**
- rule_line_1 (screen, 29.50–37.50) → EN: **He closes in tight**
- rule_line_2 (screen, 30.30–37.50) → EN: **Lift it over, deep**
- cta_chip (screen, 31.80–34.00) → EN: **Against a net rusher: pass or lob?**
- follow_cta_card (screen, 34.00–37.50) → EN: **FOLLOW · NEW PLAY TUE · THU · SAT**
- section_chip_top_left_2 (screen, 29.00–37.50) → EN: **KEY PRINCIPLE**
- brand_chip_top_left (screen, 29.00–37.50) → EN: **SPORT IQ · THE LOB**

**VO EN:** The closer he comes, the more space behind him. Pass or lob? Follow for a new play every Tuesday, Thursday and Saturday.  

**Transition:** end.  **Audio/SFX:** 29.5 s soft UI tick per rule line

## Risks per scene

- **S4:** Must end in the exact S2 state.
