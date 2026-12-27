# EP024 — The Split Step: Why You're Always Late · storyboard.md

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
| PA | PA | Our player | 12 | 36 |
| PB | PB | Opponent (about to hit) | 88 | 40 |

Teams: PA = Player A / our side (blue) (#2F6BFF); PB = Player B / opponent (orange) (#FF7A1A)
Initial state: {"ball_holder": "PB", "ball_position": {"x": 87.5, "y": 41, "z_m": 1.0}, "positions": "players[].initial_position"}

## S1 · Hook: always late · 00.00–03.50 s

**Camera:** behind_baseline_high, target (40,50), FOV 50°, OPEN TIGHT: frame 0-1.2 s close-up on the key duel (players fill ~35-40% of frame height, ball visible), then pull out to the tactical framing by 2.0 s; then slow push-in 5%.

**Initial state (key actors):** ball holder PB; PA (12,36); PB (88,40); ball {'x': 87.5, 'y': 41, 'z_m': 1.0}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 00.20 | highlight | PA | — | — | 3.3 |  |

**Overlays:**
- hook_headline_xl (screen, 00.00–02.50) → EN: **NOT SLOW
just late**
- label_chip_question (PA, 00.60–03.50) → EN: **LATE?**
- section_chip_top_left_2 (screen, 00.00–03.50) → EN: **WHY LATE?**
- brand_chip_top_left (screen, 00.00–03.50) → EN: **SPORT IQ · SPLIT STEP**

**VO EN:** You're fast. So why are you always late to the ball?  

**Transition:** cut.  **Audio/SFX:** 0.0 s court ambience; 3.2 s short riser 0.3 s

## S2 · Setup: recovering · 03.50–07.00 s

**Camera:** behind_baseline_high, target (40,50), FOV 50°, static.

**Initial state (key actors):** ball holder PB; PA (12,36); PB (88,40); ball {'x': 88, 'y': 40, 'z_m': 1.0}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 03.80 | highlight | PB | — | — | 3.0 |  |

**Overlays:**
- timing_bar (screen, 03.50–07.00) → EN: **OPPONENT HITS**
- section_chip_top_left_2 (screen, 03.50–07.00) → EN: **THE SETUP**
- brand_chip_top_left (screen, 03.50–07.00) → EN: **SPORT IQ · SPLIT STEP**

**VO EN:** You've just hit. Your opponent is about to hit back.  

**Transition:** cut.  **Audio/SFX:** —

## S3 · A · Still walking · 07.00–13.50 s

**Camera:** behind_baseline_high, target (40,50), FOV 50°, static.

**Initial state (key actors):** ball holder PB; PA (12,36); PB (88,40); ball {'x': 88, 'y': 40, 'z_m': 1.0}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 07.00 | recover_walk | PA | — | (12,36) → (11,45) | 1.2 | Still walking at the opponent's contact (0.6). |
| 07.60 | groundstroke | PB | — | (88,40) → (16,74) | 1.1 | Cross-court groundstroke. |
| 08.20 | late_first_step | PA | — | (11,45) → (13,66) | 0.8 |  |
| 09.00 | freeze_frame | None | — | — | 4.5 | Freeze: ball past, PA short. |

**Overlays:**
- timing_bar_marker_red (screen, 07.60–13.50) → EN: **STILL MOVING**
- red_x_icon_and_ring (PA, 09.00–13.50) → EN: **LATE**
- section_chip_top_left_2 (screen, 07.00–13.50) → EN: **A · STILL WALKING**
- brand_chip_top_left (screen, 07.00–13.50) → EN: **SPORT IQ · SPLIT STEP**

**VO EN:** You're still walking when he hits. Your first step starts late, and the ball gets past you.  

**Transition:** rewind_effect.  **Audio/SFX:** 7.6 s racquet hit; 9.0 s freeze click + short negative tone

## S4 · Reset: same start · 13.50–15.50 s

**Camera:** behind_baseline_high, target (40,50), FOV 50°, ease back to the setup framing.

**Initial state (key actors):** ball holder None; PA (13,66); PB (88,40); ball {'x': 16, 'y': 74, 'z_m': 0.11}

**Rewind restore:** ends exactly on `restore_state_at_end` (master time 0.0 s).

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 13.50 | rewind | None | — | — | 2.0 | Reverse the previous motion at ~4x with rewind treatment (desaturate 40%, chevrons) and end EXACTLY on restore_state_at_end (state at master time 0.0 s). |

**Overlays:**
- rewind_chevrons_center (screen, 13.50–15.50) → EN: **SAME START**
- section_chip_top_left_2 (screen, 13.50–15.50) → EN: **RESET**
- brand_chip_top_left (screen, 13.50–15.50) → EN: **SPORT IQ · SPLIT STEP**

**VO EN:** Same start.  

**Transition:** cut.  **Audio/SFX:** 13.5 s rewind whoosh (original/licensed)

## S5 · B · Split step · 15.50–23.00 s

**Camera:** behind_baseline_high, target (40,50), FOV 50°, static.

**Initial state (key actors):** ball holder PB; PA (12,36); PB (88,40); ball {'x': 87.5, 'y': 41, 'z_m': 1.0}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 15.50 | recover | PA | — | (12,36) → (11,48) | 0.4 |  |
| 15.95 | split_step | PA | — | — | 0.2 | Lands as PB makes contact. |
| 16.10 | groundstroke | PB | PA | (88,40) → (14,70) | 1.1 | Same cross-court groundstroke. |
| 16.20 | first_step_explosive | PA | — | (11,48) → (14,70) | 0.9 |  |
| 17.30 | freeze_frame | None | — | — | 5.7 | Freeze with PA set to hit. |

**Overlays:**
- timing_bar_marker_green (screen, 15.95–23.00) → EN: **SPLIT STEP**
- label_chip_green_check (PA, 17.30–23.00) → EN: **ON TIME**
- section_chip_top_left_2 (screen, 15.50–23.00) → EN: **B · SPLIT STEP**
- brand_chip_top_left (screen, 15.50–23.00) → EN: **SPORT IQ · SPLIT STEP**

**VO EN:** Now you recover, then split step just before he hits. You land ready, and your first step is on time.  

**Transition:** flash_to_freeze.  **Audio/SFX:** 15.95 s soft hop; 16.1 s racquet hit; 17.3 s freeze click

## S6 · Why: timing, not speed · 23.00–29.00 s

**Camera:** behind_baseline_high, target (40,50), FOV 50°, slow 6-degree orbit.

**Initial state (key actors):** ball holder None; PA (11,48); PB (88,40); ball {'x': 81.27, 'y': 42.73, 'z_m': 0.11}. Freeze of master time 16.2 s.

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 23.20 | highlight | PA | — | — | 5.5 |  |

**Overlays:**
- timing_bar_compare (screen, 23.20–29.00) → EN: **SAME SPEED, EARLIER START**
- section_chip_top_left_2 (screen, 23.00–29.00) → EN: **WHY**
- brand_chip_top_left (screen, 23.00–29.00) → EN: **SPORT IQ · SPLIT STEP**

**VO EN:** Same speed, same shot. The only difference is when your first step starts.  

**Transition:** dark_dissolve_0.4s.  **Audio/SFX:** 23.0 s freeze click + ambience ducks -12 dB

## S7 · Rule card + CTA · 29.00–37.50 s

**Camera:** behind_baseline_high, target (40,50), FOV 50°, static; frozen pitch blurred behind 80% dark overlay.

**Initial state (key actors):** ball holder PA; PA (14,70); PB (88,40); ball {'x': 14, 'y': 70, 'z_m': 1.0}. Freeze of master time 23.0 s.

**Overlays:**
- title_card (screen, 29.10–37.50) → EN: **THE SPLIT STEP**
- rule_line_1 (screen, 29.50–37.50) → EN: **Recover first**
- rule_line_2 (screen, 30.30–37.50) → EN: **Split step just before they hit**
- cta_chip (screen, 31.80–34.00) → EN: **Do you split step on every shot?**
- follow_cta_card (screen, 34.00–37.50) → EN: **FOLLOW · NEW PLAY TUE · THU · SAT**
- section_chip_top_left_2 (screen, 29.00–37.50) → EN: **KEY PRINCIPLE**
- brand_chip_top_left (screen, 29.00–37.50) → EN: **SPORT IQ · SPLIT STEP**

**VO EN:** Split step just before they hit. Do you do it on every shot? Follow for a new play every Tuesday, Thursday and Saturday.  

**Transition:** end.  **Audio/SFX:** 29.5 s soft UI tick per rule line

## Risks per scene

- **S4:** Must end in the exact S2 state.
