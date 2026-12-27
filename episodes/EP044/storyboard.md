# EP044 — First Touch Past Him / Primer toque para superarlo · storyboard.md

One master timeline for EN and ES. Source of truth: `production.json` (this file is generated from it).

**Coordinates:** normalized 0-100; units: normalized 0-100; x: longitudinal: 0 = team A own goal line, 100 = opponent goal line (A attacks +x); y: transversal: 0 = left touchline, 100 = right touchline, as seen by team A facing +x; origin: corner of team A goal line and left touchline; conversion: x_m = x*1.05, y_m = y*0.68; penalty_area: x >= 84.29 (own box x <= 15.71), y 20.35-79.65; z: ball height z_m; ground ball z_m = 0.11

```json
{
 "units": "normalized 0-100",
 "x": "longitudinal: 0 = team A own goal line, 100 = opponent goal line (A attacks +x)",
 "y": "transversal: 0 = left touchline, 100 = right touchline, as seen by team A facing +x",
 "origin": "corner of team A goal line and left touchline",
 "pitch_size_m": {
  "length": 105,
  "width": 68
 },
 "conversion": "x_m = x*1.05, y_m = y*0.68",
 "penalty_area": "x >= 84.29 (own box x <= 15.71), y 20.35-79.65",
 "z": "ball height z_m; ground ball z_m = 0.11"
}
```

## Teams and actors (initial position)

| ID | Team | ROLE EN | ROLE ES | x | y |
|---|---|---|---|---|---|
| A6 | A | Your midfielder (PASSER) | Tu volante (PASADOR) | 55 | 45 |
| A7 | A | YOU (receiving) | TÚ (recibes) | 68 | 30 |
| A9 | A | Your striker | Tu delantero | 86 | 48 |
| A3 | A | Your left-back | Tu lateral izquierdo | 58 | 10 |
| B3 | B | Their defender (PRESSING YOU) | Su defensor (TE PRESIONA) | 77 | 33 |
| B4 | B | Their centre-back | Su central | 88 | 44 |
| B6 | B | Their midfielder | Su volante | 64 | 50 |
| B2 | B | Their full-back | Su lateral | 82 | 14 |

Teams: A = Your team (#2F6BFF); B = Opponent (#FF7A1A)
Initial state: {"ball_holder": "A6", "ball_position": {"x": 55.6, "y": 44.5, "z_m": 0.11}, "positions": "players[].initial_position"}

## S1 · Hook: beat him with one touch · 00.00–03.50 s

**Camera:** tactical_high, target (70,32), FOV 50°, OPEN TIGHT: frame 0-1.2 s close-up on the key duel (players fill ~35-40% of frame height, ball visible), then pull out to the tactical framing by 2.0 s; then slow push-in 5%.

**Initial state (key actors):** ball holder A6; A7 (68,30); B3 (77,33); A6 (55,45); ball {'x': 55.6, 'y': 44.5, 'z_m': 0.11}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 00.20 | highlight | A7 | — | — | 3.3 |  |

**Overlays:**
- hook_headline_xl (screen, 00.00–02.50) → EN: **ONE TOUCH
and he's gone** · ES: **UN TOQUE
y lo pasaste**
- player_tag_you (A7, 00.00–03.50) → EN: **YOU** · ES: **TÚ**
- label_chip_orange (B3, 00.60–03.50) → EN: **PRESSING** · ES: **PRESIONA**
- section_chip_top_left_2 (screen, 00.00–03.50) → EN: **ONE TOUCH** · ES: **UN TOQUE**
- brand_chip_top_left (screen, 00.00–03.50) → EN: **PITCH IQ · 1V1** · ES: **PITCH IQ · 1V1**

**VO EN:** Your first touch can beat him before he even arrives.  
**VO ES:** Tu primer toque puede superarlo antes de que llegue.  

**Transition:** cut.  **Audio/SFX:** 0.0 s low stadium ambience bed; 3.2 s short riser 0.3 s

## S2 · Setup: he's coming · 03.50–07.50 s

**Camera:** tactical_high, target (70,32), FOV 50°, static.

**Initial state (key actors):** ball holder A6; A7 (68,30); B3 (77,33); A6 (55,45); ball {'x': 55, 'y': 45, 'z_m': 0.11}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 03.80 | highlight | B3 | — | — | 3.5 |  |

**Overlays:**
- player_tag_you (A7, 03.50–07.50) → EN: **YOU** · ES: **TÚ**
- arrow_orange (B3->A7, 04.10–07.50)
- section_chip_top_left_2 (screen, 03.50–07.50) → EN: **THE SETUP** · ES: **EL PUNTO DE PARTIDA**
- brand_chip_top_left (screen, 03.50–07.50) → EN: **PITCH IQ · 1V1** · ES: **PITCH IQ · 1V1**

**VO EN:** The ball comes to you. He's sprinting to press.  
**VO ES:** El balón viene a ti. Él corre a presionarte.  

**Transition:** cut.  **Audio/SFX:** —

## S3 · A · Stopped dead · 07.50–14.50 s

**Camera:** tactical_high, target (70,32), FOV 50°, static.

**Initial state (key actors):** ball holder A6; A7 (68,30); B3 (77,33); A6 (55,45); ball {'x': 55, 'y': 45, 'z_m': 0.11}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 07.80 | pass_ground | A6 | A7 | (55,45) → (68,30) | 0.8 |  |
| 08.00 | press | B3 | — | (77,33) → (70.5,31) | 1.2 |  |
| 08.60 | sole_stop | A7 | — | — | 0.3 | Ball stopped dead under the sole. |
| 09.40 | freeze_frame | None | — | — | 5.1 | Freeze: B3 on A7, no way forward. |

**Overlays:**
- player_tag_you (A7, 07.50–14.50) → EN: **YOU** · ES: **TÚ**
- pass_line_solid_white (A6->A7, 07.80–08.60)
- red_x_icon_and_ring (A7, 09.40–14.50) → EN: **STUCK** · ES: **ATRAPADO**
- section_chip_top_left_2 (screen, 07.50–14.50) → EN: **A · STOPPED** · ES: **A · PARADA**
- brand_chip_top_left (screen, 07.50–14.50) → EN: **PITCH IQ · 1V1** · ES: **PITCH IQ · 1V1**

**VO EN:** You stop it dead under your foot. He arrives, and you're stuck.  
**VO ES:** La paras en seco bajo tu pie. Él llega, y quedas atrapado.  

**Transition:** rewind_effect.  **Audio/SFX:** 7.8 s pass; 8.6 s dead stop; 9.4 s freeze click + short negative tone

## S4 · Reset: same start · 14.50–16.50 s

**Camera:** tactical_high, target (70,32), FOV 50°, ease back to the setup framing.

**Initial state (key actors):** ball holder A7; A7 (68,30); B3 (70.5,31); A6 (55,45); ball {'x': 68, 'y': 30, 'z_m': 0.11}

**Rewind restore:** ends exactly on `restore_state_at_end` (master time 0.0 s).

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 14.50 | rewind | None | — | — | 2.0 | Reverse the previous motion at ~4x with rewind treatment (desaturate 40%, chevrons) and end EXACTLY on restore_state_at_end (state at master time 0.0 s). |

**Overlays:**
- rewind_chevrons_center (screen, 14.50–16.50) → EN: **SAME START** · ES: **MISMO INICIO**
- section_chip_top_left_2 (screen, 14.50–16.50) → EN: **RESET** · ES: **MISMO INICIO**
- brand_chip_top_left (screen, 14.50–16.50) → EN: **PITCH IQ · 1V1** · ES: **PITCH IQ · 1V1**

**VO EN:** Same start.  
**VO ES:** Mismo inicio.  

**Transition:** cut.  **Audio/SFX:** 14.5 s rewind whoosh (original/licensed)

## S5 · B · Touch past him · 16.50–24.50 s

**Camera:** tactical_high, target (70,32), FOV 50°, static.

**Initial state (key actors):** ball holder A6; A7 (68,30); B3 (77,33); A6 (55,45); ball {'x': 55.6, 'y': 44.5, 'z_m': 0.11}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 16.80 | pass_ground | A6 | A7 | (55,45) → (68,30) | 0.8 |  |
| 17.00 | press | B3 | — | (77,33) → (72,31) | 0.9 |  |
| 17.60 | directional_first_touch_past | A7 | — | (68,30) → (74,24) | 0.9 | Touch away from B3's run, into the space on his outside. |
| 18.60 | freeze_frame | None | — | — | 5.9 | Freeze: A7 level with/past B3, ball ahead. |

**Overlays:**
- player_tag_you (A7, 16.50–24.50) → EN: **YOU** · ES: **TÚ**
- pass_line_solid_white (A6->A7, 16.80–17.60)
- touch_arrow_green (A7 path, 17.60–18.50)
- label_chip_green_check (A7, 18.60–24.50) → EN: **PAST HIM** · ES: **LO PASASTE**
- section_chip_top_left_2 (screen, 16.50–24.50) → EN: **B · TOUCH PAST** · ES: **B · TOCA Y PASA**
- brand_chip_top_left (screen, 16.50–24.50) → EN: **PITCH IQ · 1V1** · ES: **PITCH IQ · 1V1**

**VO EN:** Now your first touch goes into the space beside him. One touch, and you're past.  
**VO ES:** Ahora tu primer toque va al espacio a su lado. Un toque, y ya lo pasaste.  

**Transition:** flash_to_freeze.  **Audio/SFX:** 16.8 s pass; 17.6 s crisp first touch; 18.6 s freeze click

## S6 · Why: he can't stop · 24.50–30.50 s

**Camera:** tactical_high, target (70,32), FOV 50°, slow 6-degree orbit.

**Initial state (key actors):** ball holder A7; A7 (70.67,27.33); B3 (72,31); A6 (55,45); ball {'x': 70.67, 'y': 27.33, 'z_m': 0.11}. Freeze of master time 18.0 s.

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 24.70 | highlight | B3 | — | — | 5.5 |  |

**Overlays:**
- player_tag_you (A7, 24.50–30.50) → EN: **YOU** · ES: **TÚ**
- arrow_orange (B3 path, 24.90–30.50) → EN: **HIS RUN** · ES: **SU CARRERA**
- touch_arrow_green (A7 path, 25.30–30.50) → EN: **YOUR TOUCH** · ES: **TU TOQUE**
- source_chip_small (screen, 26.10–30.50) → EN: **FIFA Training Centre** · ES: **FIFA Training Centre**
- section_chip_top_left_2 (screen, 24.50–30.50) → EN: **WHY** · ES: **POR QUÉ**
- brand_chip_top_left (screen, 24.50–30.50) → EN: **PITCH IQ · 1V1** · ES: **PITCH IQ · 1V1**

**VO EN:** He's running one way. Your touch takes the ball the other way, before he can stop.  
**VO ES:** Él corre hacia un lado. Tu toque lleva el balón al otro, antes de que pueda frenar.  

**Transition:** dark_dissolve_0.4s.  **Audio/SFX:** 24.5 s freeze click + ambience ducks -12 dB

## S7 · Rule card + CTA · 30.50–39.00 s

**Camera:** tactical_high, target (70,32), FOV 50°, static; frozen pitch blurred behind 80% dark overlay.

**Initial state (key actors):** ball holder A7; A7 (74,24); B3 (72,31); A6 (55,45); ball {'x': 74, 'y': 24, 'z_m': 0.11}. Freeze of master time 24.5 s.

**Overlays:**
- title_card (screen, 30.60–39.00) → EN: **TOUCH PAST HIM** · ES: **TOCA Y SUPÉRALO**
- rule_line_1 (screen, 31.00–39.00) → EN: **Don't stop it dead** · ES: **No la pares en seco**
- rule_line_2 (screen, 31.80–39.00) → EN: **Touch it away from his run** · ES: **Tócala lejos de su carrera**
- cta_chip (screen, 33.30–35.50) → EN: **Stop it, or take it past him?** · ES: **¿La paras o lo superas?**
- follow_cta_card (screen, 35.50–39.00) → EN: **FOLLOW · NEW PLAY MON · WED · FRI** · ES: **SÍGUENOS · JUGADA NUEVA LUN · MIÉ · VIE**
- section_chip_top_left_2 (screen, 30.50–39.00) → EN: **KEY PRINCIPLE** · ES: **PRINCIPIO CLAVE**
- brand_chip_top_left (screen, 30.50–39.00) → EN: **PITCH IQ · 1V1** · ES: **PITCH IQ · 1V1**

**VO EN:** Make your first touch a move. Stop it, or take it past him? Follow for a new play every Monday, Wednesday and Friday.  
**VO ES:** Que tu primer toque sea un movimiento. ¿La paras o lo superas? Síguenos: una jugada nueva cada lunes, miércoles y viernes.  

**Transition:** end.  **Audio/SFX:** 31.0 s soft UI tick per rule line

## Risks per scene

- **S4:** Must end in the exact S2 state.
