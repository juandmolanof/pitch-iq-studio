# EP043 — Counterattack: Run Wide, Open the Middle / Contraataque: abre la carrera, abre el centro · storyboard.md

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
| A10 | A | Ball carrier | El que lleva el balón | 50 | 50 |
| A7 | A | Right runner | El que corre por la derecha | 45 | 70 |
| A11 | A | Left runner | El que corre por la izquierda | 45 | 30 |
| A9 | A | Striker | Delantero | 58 | 54 |
| D4 | D | Retreating defender | Defensor en repliegue | 75 | 45 |
| D5 | D | Retreating defender | Defensor en repliegue | 75 | 58 |
| D6 | D | Chasing midfielder | Volante que persigue | 44 | 52 |

Teams: A = Attacking team (in possession) (#2F6BFF); D = Defending team (#FF7A1A)
Initial state: {"ball_holder": "A10", "ball_position": {"x": 50.6, "y": 50, "z_m": 0.11}, "positions": "players[].initial_position"}

## S1 · Hook: 4 v 2 fails · 00.00–03.50 s

**Camera:** tactical_high, target (64,50), FOV 60°, OPEN TIGHT: frame 0-1.2 s close-up on the key duel (players fill ~35-40% of frame height, ball visible), then pull out to the tactical framing by 2.0 s; then slow push-in 5%.

**Initial state (key actors):** ball holder A10; A10 (50,50); A7 (45,70); A11 (45,30); D4 (75,45); D5 (75,58); ball {'x': 50.6, 'y': 50, 'z_m': 0.11}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 00.20 | highlight | A10 | — | — | 3.3 |  |

**Overlays:**
- hook_headline_xl (screen, 00.00–02.50) → EN: **4 v 2
and it fails?** · ES: **4 CONTRA 2
¿y falla?**
- count_chip_white (screen, 00.60–03.50) → EN: **4 v 2** · ES: **4 contra 2**
- section_chip_top_left_2 (screen, 00.00–03.50) → EN: **WHY?** · ES: **¿POR QUÉ?**
- brand_chip_top_left (screen, 00.00–03.50) → EN: **PITCH IQ · COUNTER** · ES: **PITCH IQ · CONTRAATAQUE**

**VO EN:** Four attackers against two defenders. Why does it fail?  
**VO ES:** Cuatro contra dos. ¿Por qué falla?  

**Transition:** cut.  **Audio/SFX:** 0.0 s low stadium ambience bed; 3.2 s short riser 0.3 s

## S2 · Setup: the counter · 03.50–07.00 s

**Camera:** tactical_high, target (64,50), FOV 60°, static.

**Initial state (key actors):** ball holder A10; A10 (50,50); A7 (45,70); A11 (45,30); D4 (75,45); D5 (75,58); ball {'x': 50, 'y': 50, 'z_m': 0.11}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 03.80 | highlight | D4 | — | — | 3.0 |  |

**Overlays:**
- arrow_orange (D4, D5, 03.90–07.00) → EN: **RETREATING** · ES: **EN REPLIEGUE**
- section_chip_top_left_2 (screen, 03.50–07.00) → EN: **THE SETUP** · ES: **EL PUNTO DE PARTIDA**
- brand_chip_top_left (screen, 03.50–07.00) → EN: **PITCH IQ · COUNTER** · ES: **PITCH IQ · CONTRAATAQUE**

**VO EN:** You win it back. Two defenders are retreating.  
**VO ES:** Recuperas el balón. Dos defensores vuelven.  

**Transition:** cut.  **Audio/SFX:** —

## S3 · A · All down the middle · 07.00–14.00 s

**Camera:** tactical_high, target (64,50), FOV 60°, static.

**Initial state (key actors):** ball holder A10; A10 (50,50); A7 (45,70); A11 (45,30); D4 (75,45); D5 (75,58); ball {'x': 50, 'y': 50, 'z_m': 0.11}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 07.00 | carry | A10 | — | (50,50) → (62,50) | 2.6 |  |
| 07.20 | run_straight | A7 | — | (45,70) → (65,56) | 2.6 |  |
| 07.20 | run_straight | A11 | — | (45,30) → (65,44) | 2.6 |  |
| 07.20 | run_straight | A9 | — | (58,54) → (68,52) | 2.4 |  |
| 07.20 | retreat_narrow | D4 | — | (75,45) → (72,48) | 1.4 |  |
| 07.20 | retreat_narrow | D5 | — | (75,58) → (72,54) | 1.4 |  |
| 09.90 | freeze_frame | None | — | — | 4.1 | Four attackers in one narrow lane. |

**Overlays:**
- ground_zone_red_translucent (polygon:(60,42)(74,42)(74,58)(60,58), 09.90–14.00) → EN: **ONE LANE** · ES: **UN CARRIL**
- section_chip_top_left_2 (screen, 07.00–14.00) → EN: **A · MIDDLE** · ES: **A · CENTRO**
- brand_chip_top_left (screen, 07.00–14.00) → EN: **PITCH IQ · COUNTER** · ES: **PITCH IQ · CONTRAATAQUE**

**VO EN:** Everyone sprints down the middle. Two defenders can cover all of them.  
**VO ES:** Todos corren por el centro. Dos defensores los tapan a todos.  

**Transition:** rewind_effect.  **Audio/SFX:** 9.9 s freeze click + short negative tone

## S4 · Reset: same start · 14.00–16.00 s

**Camera:** tactical_high, target (64,50), FOV 60°, ease back to the setup framing.

**Initial state (key actors):** ball holder A10; A10 (62,50); A7 (65,56); A11 (65,44); D4 (72,48); D5 (72,54); ball {'x': 62, 'y': 50, 'z_m': 0.11}

**Rewind restore:** ends exactly on `restore_state_at_end` (master time 0.0 s).

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 14.00 | rewind | None | — | — | 2.0 | Reverse the previous motion at ~4x with rewind treatment (desaturate 40%, chevrons) and end EXACTLY on restore_state_at_end (state at master time 0.0 s). |

**Overlays:**
- rewind_chevrons_center (screen, 14.00–16.00) → EN: **SAME START** · ES: **MISMO INICIO**
- section_chip_top_left_2 (screen, 14.00–16.00) → EN: **RESET** · ES: **MISMO INICIO**
- brand_chip_top_left (screen, 14.00–16.00) → EN: **PITCH IQ · COUNTER** · ES: **PITCH IQ · CONTRAATAQUE**

**VO EN:** Same start.  
**VO ES:** Mismo inicio.  

**Transition:** cut.  **Audio/SFX:** 14.0 s rewind whoosh (original/licensed)

## S5 · B · Run wide · 16.00–23.50 s

**Camera:** tactical_high, target (64,50), FOV 60°, static.

**Initial state (key actors):** ball holder A10; A10 (50,50); A7 (45,70); A11 (45,30); D4 (75,45); D5 (75,58); ball {'x': 50.6, 'y': 50, 'z_m': 0.11}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 16.00 | carry | A10 | — | (50,50) → (64,50) | 2.6 |  |
| 16.20 | run_wide | A7 | — | (45,70) → (66,82) | 2.6 |  |
| 16.20 | run_wide | A11 | — | (45,30) → (66,18) | 2.6 |  |
| 16.20 | run | A9 | — | (58,54) → (70,56) | 2.4 |  |
| 16.60 | track_wide | D4 | — | (75,45) → (73,38) | 1.4 |  |
| 16.60 | track_wide | D5 | — | (75,58) → (73,64) | 1.4 |  |
| 18.90 | freeze_frame | None | — | — | 4.6 | Central lane open for A10. |

**Overlays:**
- lane_green (A10->(80,50), 18.90–23.50) → EN: **MIDDLE OPEN** · ES: **CENTRO ABIERTO**
- section_chip_top_left_2 (screen, 16.00–23.50) → EN: **B · WIDE** · ES: **B · ABIERTOS**
- brand_chip_top_left (screen, 16.00–23.50) → EN: **PITCH IQ · COUNTER** · ES: **PITCH IQ · CONTRAATAQUE**

**VO EN:** Now the runners split wide. The defenders have to spread, and the middle opens for the ball.  
**VO ES:** Ahora los de fuera abren. Los defensores se separan, y el centro se abre para el balón.  

**Transition:** flash_to_freeze.  **Audio/SFX:** 18.9 s freeze click

## S6 · Why: make them spread · 23.50–29.50 s

**Camera:** tactical_high, target (64,50), FOV 60°, slow 6-degree orbit.

**Initial state (key actors):** ball holder A10; A10 (64,50); A7 (66,82); A11 (66,18); D4 (73,38); D5 (73,64); ball {'x': 64, 'y': 50, 'z_m': 0.11}. Freeze of master time 18.9 s.

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 23.70 | highlight | D4 | — | — | 5.5 |  |

**Overlays:**
- gap_bracket_green (D4-D5, 23.70–29.50) → EN: **THE GAP** · ES: **EL HUECO**
- section_chip_top_left_2 (screen, 23.50–29.50) → EN: **WHY** · ES: **POR QUÉ**
- brand_chip_top_left (screen, 23.50–29.50) → EN: **PITCH IQ · COUNTER** · ES: **PITCH IQ · CONTRAATAQUE**

**VO EN:** Two defenders can't cover the width and the middle. Make them spread, then go through.  
**VO ES:** Dos defensores no pueden cubrir las bandas y el centro. Sepáralos y pasa por el medio.  

**Transition:** dark_dissolve_0.4s.  **Audio/SFX:** 23.5 s freeze click + ambience ducks -12 dB

## S7 · Rule card + CTA · 29.50–38.00 s

**Camera:** tactical_high, target (64,50), FOV 60°, static; frozen pitch blurred behind 80% dark overlay.

**Initial state (key actors):** ball holder A10; A10 (64,50); A7 (66,82); A11 (66,18); D4 (73,38); D5 (73,64); ball {'x': 64, 'y': 50, 'z_m': 0.11}. Freeze of master time 23.5 s.

**Overlays:**
- title_card (screen, 29.60–38.00) → EN: **THE COUNTER** · ES: **EL CONTRAATAQUE**
- rule_line_1 (screen, 30.00–38.00) → EN: **Runners split wide** · ES: **Los de fuera abren**
- rule_line_2 (screen, 30.80–38.00) → EN: **The middle opens** · ES: **El centro se abre**
- cta_chip (screen, 32.30–34.50) → EN: **On the counter: run wide or straight?** · ES: **En el contraataque: ¿abres o vas recto?**
- follow_cta_card (screen, 34.50–38.00) → EN: **FOLLOW · NEW PLAY MON · WED · FRI** · ES: **SÍGUENOS · JUGADA NUEVA LUN · MIÉ · VIE**
- section_chip_top_left_2 (screen, 29.50–38.00) → EN: **KEY PRINCIPLE** · ES: **PRINCIPIO CLAVE**
- brand_chip_top_left (screen, 29.50–38.00) → EN: **PITCH IQ · COUNTER** · ES: **PITCH IQ · CONTRAATAQUE**

**VO EN:** On the counter, the wide runs open the middle. Wide or straight? Follow for a new play every Monday, Wednesday and Friday.  
**VO ES:** En el contraataque, abrir la carrera abre el centro. ¿Abres o vas recto? Síguenos: una jugada nueva cada lunes, miércoles y viernes.  

**Transition:** end.  **Audio/SFX:** 30.0 s soft UI tick per rule line

## Risks per scene

- **S4:** Must end in the exact S2 state.
