# EP009 — Pressing Triggers: the Back Pass / Señales de presión: el pase atrás · storyboard.md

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
| A9 | A | Our striker (THE PRESSER) | Nuestro delantero (EL QUE PRESIONA) | 76 | 48 |
| A10 | A | Our attacking midfielder | Nuestro mediapunta | 70 | 54 |
| A7 | A | Our right winger | Nuestro extremo derecho | 72 | 80 |
| A11 | A | Our left winger | Nuestro extremo izquierdo | 72 | 20 |
| B1 | B | Their goalkeeper | Su arquero | 96 | 50 |
| B4 | B | Their centre-back (ON THE BALL) | Su central (CON BALÓN) | 86 | 38 |
| B5 | B | Their other centre-back | Su otro central | 86 | 62 |
| B6 | B | Their holding midfielder | Su volante de contención | 74 | 50 |
| B2 | B | Their full-back | Su lateral | 78 | 12 |
| B3 | B | Their full-back | Su lateral | 78 | 88 |

Teams: A = Our team (pressing, out of possession) (#2F6BFF); B = Opponent (in possession, building up) (#FF7A1A)
Initial state: {"ball_holder": "B4", "ball_position": {"x": 85.4, "y": 38, "z_m": 0.11}, "positions": "players[].initial_position"}

## S1 · Hook: the hardest worker · 00.00–03.50 s

**Camera:** tactical_high, target (82,50), FOV 56°, slow push-in 5%.

**Initial state (key actors):** ball holder B4; A9 (76,48); B4 (86,38); B5 (86,62); B1 (96,50); A7 (72,80); ball {'x': 85.4, 'y': 38, 'z_m': 0.11}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 00.20 | highlight | A9 | — | — | 3.3 | Sweat/energy icon over A9 (stylised). |

**Overlays:**
- label_chip_question (A9, 00.60–03.50) → EN: **ALL THAT RUNNING?** · ES: **¿TANTO CORRER?**
- section_chip_top_left_2 (screen, 00.00–03.50) → EN: **WHY NOTHING?** · ES: **¿POR QUÉ NADA?**
- brand_chip_top_left (screen, 00.00–03.50) → EN: **PITCH IQ · PRESSING TRIGGER** · ES: **PITCH IQ · SEÑAL DE PRESIÓN**

**VO EN:** He runs the most. Why does he win nothing?  
**VO ES:** Es el que más corre. ¿Por qué no recupera nada?  

**Transition:** cut.  **Audio/SFX:** 0.0 s low stadium ambience bed; 3.2 s short riser 0.3 s

## S2 · Setup: they build from the back · 03.50–07.50 s

**Camera:** tactical_high, target (82,50), FOV 56°, static.

**Initial state (key actors):** ball holder B4; A9 (76,48); B4 (86,38); B5 (86,62); B1 (96,50); A7 (72,80); ball {'x': 86, 'y': 38, 'z_m': 0.11}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 03.80 | highlight | B4 | — | — | 3.5 | Orange ring under B4 (ball). |

**Overlays:**
- label_chip_white (A9, 03.50–07.50) → EN: **YOUR STRIKER** · ES: **TU DELANTERO**
- label_chip_orange_ring (B4, 04.10–07.50) → EN: **BALL** · ES: **BALÓN**
- section_chip_top_left_2 (screen, 03.50–07.50) → EN: **THE SETUP** · ES: **EL PUNTO DE PARTIDA**
- brand_chip_top_left (screen, 03.50–07.50) → EN: **PITCH IQ · PRESSING TRIGGER** · ES: **PITCH IQ · SEÑAL DE PRESIÓN**

**VO EN:** They're building from the back. Your striker has to press.  
**VO ES:** Salen jugando desde atrás. Tu delantero tiene que presionar.  

**Transition:** cut.  **Audio/SFX:** —

## S3 · A · Presses with no trigger · 07.50–14.50 s

**Camera:** tactical_high, target (82,50), FOV 56°, static.

**Initial state (key actors):** ball holder B4; A9 (76,48); B4 (86,38); B5 (86,62); B1 (96,50); A7 (72,80); ball {'x': 86, 'y': 38, 'z_m': 0.11}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 07.80 | sprint_press | A9 | — | (76,48) → (83.5,40.5) | 1.1 | Straight sprint at B4, who has time and a free teammate. |
| 08.40 | pass_ground | B4 | B5 | (86,38) → (86,62) | 0.9 | Calm square pass to B5. |
| 09.40 | carry | B5 | — | (86,62) → (80,64) | 1.0 | B5 steps in with the ball, unpressed. |
| 10.50 | freeze_frame | None | — | — | 4.0 | Hold the frame. No outcome is shown. |

**Overlays:**
- run_line_dashed_red (A9 path, 07.80–14.50)
- pass_line_solid_white (B4->B5, 08.40–09.30)
- red_x_icon_and_ring (A9, 10.50–14.50) → EN: **BEATEN BY ONE PASS** · ES: **SUPERADO CON UN PASE**
- section_chip_top_left_2 (screen, 07.50–14.50) → EN: **A · NO TRIGGER** · ES: **A · SIN SEÑAL**
- brand_chip_top_left (screen, 07.50–14.50) → EN: **PITCH IQ · PRESSING TRIGGER** · ES: **PITCH IQ · SEÑAL DE PRESIÓN**

**VO EN:** He presses with no trigger. The centre-back just passes around him. The press is broken.  
**VO ES:** Presiona sin señal. El central lo supera con un pase. La presión ya se rompió.  

**Transition:** rewind_effect.  **Audio/SFX:** 8.4 s pass kick; 10.5 s freeze click + short negative tone

## S4 · Reset: same start · 14.50–16.50 s

**Camera:** tactical_high, target (82,50), FOV 56°, ease back to the setup framing.

**Initial state (key actors):** ball holder B5; A9 (83.5,40.5); B4 (86,38); B5 (80,64); B1 (96,50); A7 (72,80); ball {'x': 80, 'y': 64, 'z_m': 0.11}

**Rewind restore:** ends exactly on `restore_state_at_end` (master time 0.0 s).

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 14.50 | rewind | None | — | — | 2.0 | Reverse the previous motion at ~4x with rewind treatment (desaturate 40%, chevrons) and end EXACTLY on restore_state_at_end (state at master time 0.0 s). |

**Overlays:**
- rewind_chevrons_center (screen, 14.50–16.50) → EN: **SAME START** · ES: **MISMO INICIO**
- prediction_card_lower_third (screen, 15.00–16.50) → EN: **WHEN WOULD YOU PRESS?** · ES: **¿CUÁNDO PRESIONARÍAS?**
- section_chip_top_left_2 (screen, 14.50–16.50) → EN: **RESET** · ES: **MISMO INICIO**
- brand_chip_top_left (screen, 14.50–16.50) → EN: **PITCH IQ · PRESSING TRIGGER** · ES: **PITCH IQ · SEÑAL DE PRESIÓN**

**VO EN:** Same start.  
**VO ES:** Mismo inicio.  

**Transition:** cut.  **Audio/SFX:** 14.5 s rewind whoosh (original/licensed)

## S5 · B · Waits for the back pass · 16.50–25.00 s

**Camera:** tactical_high, target (82,50), FOV 56°, static.

**Initial state (key actors):** ball holder B4; A9 (76,48); B4 (86,38); B5 (86,62); B1 (96,50); A7 (72,80); ball {'x': 85.4, 'y': 38, 'z_m': 0.11}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 16.70 | hold_cover_position | A9 | — | (76,48) → (78,50) | 0.6 | A9 holds between B4 and B5, ready. |
| 17.50 | curved_press | A9 | — | (78,50) → (91,56) | 1.6 | Sprint starts with the pass; curved path (via 86,55) that shadows B5. |
| 17.50 | pass_ground | B4 | B1 | (86,38) → (96,50) | 1.2 | Back pass to the goalkeeper: THE TRIGGER. |
| 17.60 | jump_to_fullback_lane | A7 | — | (72,80) → (80,66) | 1.6 | A7 pushes up toward B5 and B3. |
| 17.60 | mark_pivot | A10 | — | (70,54) → (75,51) | 1.0 | A10 steps onto B6. |
| 17.60 | jump_to_cb_lane | A11 | — | (72,20) → (80,30) | 1.6 | A11 steps up toward B4 so the keeper's pass back to B4 is covered too (pressing chain). |
| 19.30 | freeze_frame | None | — | — | 5.7 | Freeze as the keeper takes his first touch with A9 arriving. No outcome. |

**Overlays:**
- pass_line_solid_white (B4->B1, 17.50–18.70)
- trigger_flash_chip (B1, 17.50–18.40) → EN: **TRIGGER!** · ES: **¡SEÑAL!**
- run_line_dashed_green (A9 curved path, 17.50–25.00)
- cover_shadow_grey (behind A9 toward B5, 18.50–25.00)
- label_chip_green_check (A9, 19.30–25.00) → EN: **PRESS ON** · ES: **PRESIÓN**
- section_chip_top_left_2 (screen, 16.50–25.00) → EN: **B · TRIGGER** · ES: **B · LA SEÑAL**
- brand_chip_top_left (screen, 16.50–25.00) → EN: **PITCH IQ · PRESSING TRIGGER** · ES: **PITCH IQ · SEÑAL DE PRESIÓN**

**VO EN:** Now he waits. Back pass to the keeper: that's the trigger. He sprints while the ball travels and curves his run.  
**VO ES:** Ahora espera. Pase atrás al arquero: esa es la señal. Sale mientras viaja el balón y curva su carrera.  

**Transition:** flash_to_freeze.  **Audio/SFX:** 17.5 s pass kick + short alert tick; 19.3 s freeze click

## S6 · Why: travel time = sprint time · 25.00–31.00 s

**Camera:** tactical_high, target (82,50), FOV 56°, slow 6-degree orbit.

**Initial state (key actors):** ball holder B1; A9 (87.75,54.5); B4 (86,38); B5 (86,62); B1 (96,50); A7 (77.5,70.38); ball {'x': 96, 'y': 50, 'z_m': 0.11}. Freeze of master time 18.7 s.

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 25.20 | highlight | A9 | — | — | 5.5 | Stopwatch icon between B4 and B1; grey shadow covers the B1->B5 lane. |

**Overlays:**
- stopwatch_icon (B4->B1, 25.20–31.00) → EN: **BALL TRAVELS = YOU RUN** · ES: **VIAJA EL BALÓN = CORRES**
- cover_shadow_grey (A9->B5 lane, 26.20–31.00)
- label_chip_orange (B5, 27.40–31.00) → EN: **LANE BLOCKED** · ES: **LÍNEA TAPADA**
- section_chip_top_left_2 (screen, 25.00–31.00) → EN: **WHY** · ES: **POR QUÉ**
- brand_chip_top_left (screen, 25.00–31.00) → EN: **PITCH IQ · PRESSING TRIGGER** · ES: **PITCH IQ · SEÑAL DE PRESIÓN**

**VO EN:** The ball's travel time is your sprint time. The curve blocks the easy pass out.  
**VO ES:** El tiempo que viaja el balón es tu tiempo para correr. La curva le tapa la salida fácil.  

**Transition:** dark_dissolve_0.4s.  **Audio/SFX:** 25.0 s freeze click + ambience ducks -12 dB

## S7 · Rule card + CTA · 31.00–36.50 s

**Camera:** tactical_high, target (82,50), FOV 56°, static; frozen pitch blurred behind 80% dark overlay.

**Initial state (key actors):** ball holder B1; A9 (91,56); B4 (86,38); B5 (86,62); B1 (96,50); A7 (80,66); ball {'x': 96, 'y': 50, 'z_m': 0.11}. Freeze of master time 25.0 s.

**Overlays:**
- title_card (screen, 31.10–36.50) → EN: **PRESSING TRIGGER** · ES: **SEÑAL DE PRESIÓN**
- rule_line_1 (screen, 31.50–36.50) → EN: **Wait for the trigger** · ES: **Espera la señal**
- rule_line_2 (screen, 32.30–36.50) → EN: **Sprint while the ball travels** · ES: **Corre mientras viaja el balón**
- cta_chip (screen, 34.30–36.50) → EN: **What's your team's pressing trigger?** · ES: **¿Cuál es la señal de presión de tu equipo?**
- section_chip_top_left_2 (screen, 31.00–36.50) → EN: **KEY PRINCIPLE** · ES: **PRINCIPIO CLAVE**
- brand_chip_top_left (screen, 31.00–36.50) → EN: **PITCH IQ · PRESSING TRIGGER** · ES: **PITCH IQ · SEÑAL DE PRESIÓN**

**VO EN:** Don't press on hope. Press on a trigger. What's your team's trigger?  
**VO ES:** No presiones por ilusión. Presiona con una señal. ¿Cuál es la de tu equipo?  

**Transition:** end.  **Audio/SFX:** 31.5 s soft UI tick per rule line

## Risks per scene

- **S3:** A9's sprint is straight (no curve) so the square lane stays open.
- **S4:** Must end in the exact S2 state. Prediction pause: the card asks the viewer before the answer.
- **S5:** A9 must start exactly with the pass, not before. Curve visible.
