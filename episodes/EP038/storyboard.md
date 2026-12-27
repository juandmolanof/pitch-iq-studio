# EP038 — Short Corners: Why Play It Short? / Córner en corto: ¿para qué? · storyboard.md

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
| A7 | A | Corner taker | El que patea el córner | 99.5 | 99 |
| A2 | A | Right-back (THE SHORT OPTION) | Lateral derecho (LA OPCIÓN CORTA) | 90 | 95 |
| A9 | A | Striker | Delantero | 92 | 55 |
| A4 | A | Centre-back (up for the corner) | Central (sube al córner) | 90 | 45 |
| A5 | A | Centre-back (up for the corner) | Central (sube al córner) | 89 | 62 |
| D7 | D | Defender at the short option | Defensor en la opción corta | 92 | 89 |
| D4 | D | Centre-back | Central | 95 | 52 |
| D5 | D | Centre-back | Central | 95 | 60 |
| D1 | D | Goalkeeper | Arquero | 99 | 50 |

Teams: A = Attacking team (in possession) (#2F6BFF); D = Defending team (#FF7A1A)
Initial state: {"ball_holder": "A7", "ball_position": {"x": 99.6, "y": 99.4, "z_m": 0.11}, "positions": "players[].initial_position"}

## S1 · Hook: waste of time? · 00.00–03.50 s

**Camera:** tactical_high, target (93,72), FOV 56°, OPEN TIGHT: frame 0-1.2 s close-up on the key duel (players fill ~35-40% of frame height, ball visible), then pull out to the tactical framing by 2.0 s; then slow push-in 5%.

**Initial state (key actors):** ball holder A7; A7 (99.5,99); A2 (90,95); D7 (92,89); ball {'x': 99.6, 'y': 99.4, 'z_m': 0.11}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 00.20 | highlight | A2 | — | — | 3.3 |  |

**Overlays:**
- hook_headline_xl (screen, 00.00–02.50) → EN: **WASTE OF TIME?
2 v 1** · ES: **¿PÉRDIDA DE TIEMPO?
2 contra 1**
- label_chip_question (A2, 00.60–03.50) → EN: **WHY SHORT?** · ES: **¿POR QUÉ CORTO?**
- section_chip_top_left_2 (screen, 00.00–03.50) → EN: **WASTE?** · ES: **¿PÉRDIDA?**
- brand_chip_top_left (screen, 00.00–03.50) → EN: **PITCH IQ · SHORT CORNER** · ES: **PITCH IQ · CÓRNER CORTO**

**VO EN:** A corner, and they play it short. Waste of time?  
**VO ES:** Un córner y lo juegan en corto. ¿Pérdida de tiempo?  

**Transition:** cut.  **Audio/SFX:** 0.0 s low stadium ambience bed; 3.2 s short riser 0.3 s

## S2 · Setup: one comes out · 03.50–07.50 s

**Camera:** tactical_high, target (93,72), FOV 56°, static.

**Initial state (key actors):** ball holder A7; A7 (99.5,99); A2 (90,95); D7 (92,89); ball {'x': 99.5, 'y': 99, 'z_m': 0.11}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 03.80 | highlight | D7 | — | — | 3.5 |  |

**Overlays:**
- distance_ring_white (corner arc, 03.50–07.50) → EN: **9.15 m** · ES: **9,15 m**
- count_chip_white (A7, A2, D7, 04.30–07.50) → EN: **2 v 1** · ES: **2 contra 1**
- section_chip_top_left_2 (screen, 03.50–07.50) → EN: **THE SETUP** · ES: **EL PUNTO DE PARTIDA**
- brand_chip_top_left (screen, 03.50–07.50) → EN: **PITCH IQ · SHORT CORNER** · ES: **PITCH IQ · CÓRNER CORTO**

**VO EN:** Only one defender comes out. Two of yours are there.  
**VO ES:** Solo un defensor sale al banderín. Allí hay dos de los tuyos.  

**Transition:** cut.  **Audio/SFX:** —

## S3 · A · Direct · 07.50–14.00 s

**Camera:** tactical_high, target (93,72), FOV 56°, static.

**Initial state (key actors):** ball holder A7; A7 (99.5,99); A2 (90,95); D7 (92,89); ball {'x': 99.5, 'y': 99, 'z_m': 0.11}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 07.90 | attack_the_ball | D4 | — | (95,52) → (95,55) | 1.0 |  |
| 07.90 | cross_lofted | A7 | D4 | (99.5,99) → (95,55) | 1.2 |  |
| 09.10 | header | D4 | — | (95,55) → (82,62) | 0.8 |  |
| 09.30 | freeze_frame | None | — | — | 4.7 | Hold the frame. No outcome is shown. |

**Overlays:**
- pass_arc_white (A7->D4, 07.90–09.10)
- red_x_icon_and_ring (D4, 09.30–14.00) → EN: **CLEARED** · ES: **DESPEJADO**
- section_chip_top_left_2 (screen, 07.50–14.00) → EN: **A · DIRECT** · ES: **A · DIRECTO**
- brand_chip_top_left (screen, 07.50–14.00) → EN: **PITCH IQ · SHORT CORNER** · ES: **PITCH IQ · CÓRNER CORTO**

**VO EN:** He sends it straight in. The box is set, and the defender heads it clear.  
**VO ES:** La manda directo. El área está armada y el defensor la despeja.  

**Transition:** rewind_effect.  **Audio/SFX:** 7.9 s corner kick; 9.1 s header; 9.3 s freeze click + short negative tone

## S4 · Reset: same start · 14.00–16.00 s

**Camera:** tactical_high, target (93,72), FOV 56°, ease back to the setup framing.

**Initial state (key actors):** ball holder None; A7 (99.5,99); A2 (90,95); D7 (92,89); ball {'x': 82, 'y': 62, 'z_m': 0.11}

**Rewind restore:** ends exactly on `restore_state_at_end` (master time 0.0 s).

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 14.00 | rewind | None | — | — | 2.0 | Reverse the previous motion at ~4x with rewind treatment (desaturate 40%, chevrons) and end EXACTLY on restore_state_at_end (state at master time 0.0 s). |

**Overlays:**
- rewind_chevrons_center (screen, 14.00–16.00) → EN: **SAME START** · ES: **MISMO INICIO**
- section_chip_top_left_2 (screen, 14.00–16.00) → EN: **RESET** · ES: **MISMO INICIO**
- brand_chip_top_left (screen, 14.00–16.00) → EN: **PITCH IQ · SHORT CORNER** · ES: **PITCH IQ · CÓRNER CORTO**

**VO EN:** Same start.  
**VO ES:** Mismo inicio.  

**Transition:** cut.  **Audio/SFX:** 14.0 s rewind whoosh (original/licensed)

## S5 · B · Short · 16.00–24.00 s

**Camera:** tactical_high, target (93,72), FOV 56°, static.

**Initial state (key actors):** ball holder A7; A7 (99.5,99); A2 (90,95); D7 (92,89); ball {'x': 99.6, 'y': 99.4, 'z_m': 0.11}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 16.00 | show_short | A2 | — | (90,95) → (94,95) | 0.6 |  |
| 16.30 | short_corner | A7 | A2 | (99.5,99) → (94,95) | 0.6 |  |
| 16.60 | press_short | D7 | — | (92,89) → (93.5,93) | 0.6 |  |
| 16.90 | step_inside_behind_ball | A7 | — | (99.5,99) → (93,86) | 1.4 |  |
| 17.90 | pass_ground | A2 | A7 | (94,95) → (93,86) | 0.4 |  |
| 18.40 | freeze_frame | None | — | — | 5.6 | Freeze on A7's touch, new angle, before the cross. |

**Overlays:**
- pass_line_solid_white (A7->A2, 16.30–16.90)
- pass_line_solid_white (A2->A7, 17.90–18.30)
- angle_wedge_green (A7->box, 18.40–24.00) → EN: **NEW ANGLE** · ES: **ÁNGULO NUEVO**
- section_chip_top_left_2 (screen, 16.00–24.00) → EN: **B · SHORT** · ES: **B · CORTO**
- brand_chip_top_left (screen, 16.00–24.00) → EN: **PITCH IQ · SHORT CORNER** · ES: **PITCH IQ · CÓRNER CORTO**

**VO EN:** Now he plays it short. The defender comes out, and the return gives him a new angle with one defender gone from the box.  
**VO ES:** Ahora la juega en corto. El defensor sale, y la devolución le da un ángulo nuevo con un defensor menos en el área.  

**Transition:** flash_to_freeze.  **Audio/SFX:** 16.3 s short pass; 17.9 s pass; 18.4 s freeze click

## S6 · Why: change the picture · 24.00–30.00 s

**Camera:** tactical_high, target (93,72), FOV 56°, slow 6-degree orbit.

**Initial state (key actors):** ball holder A7; A7 (93,86); A2 (94,95); D7 (93.5,93); ball {'x': 93, 'y': 86, 'z_m': 0.11}. Freeze of master time 18.3 s.

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 24.20 | highlight | D7 | — | — | 5.5 |  |

**Overlays:**
- label_chip_orange (D7, 24.20–30.00) → EN: **OUT OF THE BOX** · ES: **FUERA DEL ÁREA**
- angle_wedge_green (A7->box, 25.20–30.00) → EN: **NEW ANGLE** · ES: **ÁNGULO NUEVO**
- section_chip_top_left_2 (screen, 24.00–30.00) → EN: **WHY** · ES: **POR QUÉ**
- brand_chip_top_left (screen, 24.00–30.00) → EN: **PITCH IQ · SHORT CORNER** · ES: **PITCH IQ · CÓRNER CORTO**

**VO EN:** The box was set for one delivery. Two passes later, the angle is new and one defender is out.  
**VO ES:** El área estaba armada para un centro. Dos pases después, el ángulo es nuevo y hay un defensor afuera.  

**Transition:** dark_dissolve_0.4s.  **Audio/SFX:** 24.0 s freeze click + ambience ducks -12 dB

## S7 · Rule card + CTA · 30.00–38.50 s

**Camera:** tactical_high, target (93,72), FOV 56°, static; frozen pitch blurred behind 80% dark overlay.

**Initial state (key actors):** ball holder A7; A7 (93,86); A2 (94,95); D7 (93.5,93); ball {'x': 93, 'y': 86, 'z_m': 0.11}. Freeze of master time 24.0 s.

**Overlays:**
- title_card (screen, 30.10–38.50) → EN: **SHORT CORNER** · ES: **CÓRNER CORTO**
- rule_line_1 (screen, 30.50–38.50) → EN: **Only one comes out? Play short** · ES: **¿Sale solo uno? Juega corto**
- rule_line_2 (screen, 31.30–38.50) → EN: **Change the angle, then deliver** · ES: **Cambia el ángulo y centra**
- cta_chip (screen, 32.80–35.00) → EN: **Short corner: smart or a waste?** · ES: **Córner en corto: ¿inteligente o pérdida de tiempo?**
- follow_cta_card (screen, 35.00–38.50) → EN: **FOLLOW · NEW PLAY MON · WED · FRI** · ES: **SÍGUENOS · JUGADA NUEVA LUN · MIÉ · VIE**
- section_chip_top_left_2 (screen, 30.00–38.50) → EN: **KEY PRINCIPLE** · ES: **PRINCIPIO CLAVE**
- brand_chip_top_left (screen, 30.00–38.50) → EN: **PITCH IQ · SHORT CORNER** · ES: **PITCH IQ · CÓRNER CORTO**

**VO EN:** Two against one at the flag: change the angle. Smart or a waste? Follow for a new play every Monday, Wednesday and Friday.  
**VO ES:** Dos contra uno en el banderín: cambia el ángulo. ¿Inteligente o no? Síguenos: una jugada nueva cada lunes, miércoles y viernes.  

**Transition:** end.  **Audio/SFX:** 30.5 s soft UI tick per rule line

## Risks per scene

- **S4:** Must end in the exact S2 state.
