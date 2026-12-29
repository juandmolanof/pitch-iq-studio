# EP007 — The Blind-Side Run / El desmarque por el lado ciego · storyboard.md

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
| A8 | A | Central midfielder (ON THE BALL) | Volante (CON BALÓN) | 62 | 62 |
| A9 | A | Striker (THE RUNNER) | Delantero (EL QUE SE DESMARCA) | 78 | 57 |
| A10 | A | Attacking midfielder | Mediapunta | 68 | 40 |
| A7 | A | Right winger | Extremo derecho | 75 | 88 |
| A11 | A | Left winger | Extremo izquierdo | 76 | 14 |
| D5 | D | Right centre-back (THE KEY DEFENDER) | Central derecho (EL DEFENSOR CLAVE) | 80.5 | 56 |
| D4 | D | Left centre-back | Central izquierdo | 81 | 42 |
| D2 | D | Full-back marking A7 | Lateral que marca a A7 | 79 | 80 |
| D3 | D | Full-back (far side) | Lateral (lado lejano) | 79 | 22 |
| D6 | D | Holding midfielder | Mediocampista de contención | 66 | 55 |
| D1 | D | Goalkeeper | Arquero | 97 | 50 |

Teams: A = Attacking team (in possession) (#2F6BFF); D = Defending team (#FF7A1A)
Initial state: {"ball_holder": "A8", "ball_position": {"x": 62.6, "y": 62, "z_m": 0.11}, "positions": "players[].initial_position"}

## S1 · Hook: marked striker · 00.00–03.50 s

**Camera:** tactical_high, target (76,54), FOV 54°, slow push-in 5%.

**Initial state (key actors):** ball holder A8; A8 (62,62); A9 (78,57); D5 (80.5,56); D4 (81,42); ball {'x': 62.6, 'y': 62, 'z_m': 0.11}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 00.20 | highlight | D5 | — | — | 2.8 | Vision cone from D5 toward the ball; A9 inside it. |
| 00.60 | highlight | A9 | — | — | 2.4 |  |

**Overlays:**
- vision_cone_white (D5->ball, 00.20–03.50)
- label_chip_question (A9, 00.80–03.50) → EN: **IN BEHIND?** · ES: **¿A LA ESPALDA?**
- section_chip_top_left_2 (screen, 00.00–03.50) → EN: **HOW DOES HE GET IN?** · ES: **¿CÓMO SE METE?**
- brand_chip_top_left (screen, 00.00–03.50) → EN: **PITCH IQ · BLIND-SIDE RUN** · ES: **PITCH IQ · LADO CIEGO**

**VO EN:** The defender sees him. How does he get in behind?  
**VO ES:** El central lo ve. ¿Cómo se mete a la espalda?  

**Transition:** cut.  **Audio/SFX:** 0.0 s low stadium ambience bed; 2.7 s short riser 0.3 s

## S2 · Setup: ball in midfield, space behind · 03.50–07.50 s

**Camera:** tactical_high, target (76,54), FOV 54°, static.

**Initial state (key actors):** ball holder A8; A8 (62,62); A9 (78,57); D5 (80.5,56); D4 (81,42); ball {'x': 62, 'y': 62, 'z_m': 0.11}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 03.50 | idle | A8 | — | — | 0.0 | A8 on the ball, head up. |
| 03.80 | highlight | D5 | — | — | 3.2 | Orange ring under D5. |

**Overlays:**
- label_chip_white (A8, 03.50–07.00) → EN: **YOUR MIDFIELDER** · ES: **TU VOLANTE**
- label_chip_white (A9, 03.90–07.00) → EN: **YOUR STRIKER** · ES: **TU DELANTERO**
- ground_zone_green_translucent (polygon:(84,46)(95,46)(95,68)(84,68), 04.30–07.00) → EN: **SPACE** · ES: **ESPACIO**
- section_chip_top_left_2 (screen, 03.50–07.50) → EN: **THE SETUP** · ES: **EL PUNTO DE PARTIDA**
- brand_chip_top_left (screen, 03.50–07.50) → EN: **PITCH IQ · BLIND-SIDE RUN** · ES: **PITCH IQ · LADO CIEGO**

**VO EN:** Your midfielder has the ball. Your striker wants in behind.  
**VO ES:** Tu volante tiene el balón. Tu delantero quiere la espalda.  

**Transition:** cut.  **Audio/SFX:** —

## S3 · A · Runs in front: defender sees it · 07.50–14.50 s

**Camera:** tactical_high, target (76,54), FOV 54°, static.

**Initial state (key actors):** ball holder A8; A8 (62,62); A9 (78,57); D5 (80.5,56); D4 (81,42); ball {'x': 62, 'y': 62, 'z_m': 0.11}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 07.80 | run_in_front | A9 | — | (78,57) → (88,61) | 1.6 | Straight run across D5's face, inside his vision cone. |
| 07.90 | track_goal_side | D5 | — | (80.5,56) → (88.5,59.5) | 1.5 | D5 sees the run early, turns and stays goal-side. |
| 08.00 | cover_shift | D4 | — | (81,42) → (84,50) | 1.4 |  |
| 08.70 | through_pass | A8 | D5 | (62,62) → (88.5,59.5) | 1.0 | Through pass toward the channel. D5 is already there: interception at 2.2 s. |
| 09.70 | interception | D5 | — | — | 0.0 | D5 intercepts. New ball holder: D5. |
| 09.90 | freeze_frame | None | — | — | 4.6 | Hold the frame. No outcome is shown. |

**Overlays:**
- run_line_dashed_red (A9 path, 07.80–14.50)
- vision_cone_white (D5->ball, 07.80–14.50)
- red_x_icon_and_ring (D5, 09.90–14.50) → EN: **HE SAW IT** · ES: **LO VIO**
- section_chip_top_left_2 (screen, 07.50–14.50) → EN: **A · IN FRONT** · ES: **A · POR DELANTE**
- brand_chip_top_left (screen, 07.50–14.50) → EN: **PITCH IQ · BLIND-SIDE RUN** · ES: **PITCH IQ · LADO CIEGO**

**VO EN:** He runs in front of the defender. The defender sees it, goes with him and wins the ball.  
**VO ES:** Corre por delante del defensor. El defensor lo ve, lo acompaña y gana el balón.  

**Transition:** rewind_effect.  **Audio/SFX:** 8.7 s pass kick; 9.7 s interception thud; 9.9 s freeze click + short negative tone

## S4 · Reset: same start · 14.50–16.50 s

**Camera:** tactical_high, target (76,54), FOV 54°, ease back to the setup framing.

**Initial state (key actors):** ball holder D5; A8 (62,62); A9 (88,61); D5 (88.5,59.5); D4 (84,50); ball {'x': 88.5, 'y': 59.5, 'z_m': 0.11}

**Rewind restore:** ends exactly on `restore_state_at_end` (master time 0.0 s).

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 14.50 | rewind | None | — | — | 2.0 | Reverse the previous motion at ~4x with rewind treatment (desaturate 40%, chevrons) and end EXACTLY on restore_state_at_end (state at master time 0.0 s). |

**Overlays:**
- rewind_chevrons_center (screen, 14.50–16.50) → EN: **SAME START** · ES: **MISMO INICIO**
- section_chip_top_left_2 (screen, 14.50–16.50) → EN: **RESET** · ES: **MISMO INICIO**
- brand_chip_top_left (screen, 14.50–16.50) → EN: **PITCH IQ · BLIND-SIDE RUN** · ES: **PITCH IQ · LADO CIEGO**

**VO EN:** Same start.  
**VO ES:** Mismo inicio.  

**Transition:** cut.  **Audio/SFX:** 14.5 s rewind whoosh (original/licensed)

## S5 · B · Blind side first, then in behind · 16.50–25.50 s

**Camera:** tactical_high, target (76,54), FOV 54°, follow ball, 0.2 s lag.

**Initial state (key actors):** ball holder A8; A8 (62,62); A9 (78,57); D5 (80.5,56); D4 (81,42); ball {'x': 62.6, 'y': 62, 'z_m': 0.11}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 16.70 | drift_blind_side | A9 | — | (78,57) → (79.6,47) | 1.4 | A9 walks/jogs behind D5's far shoulder, away from the ball. Outside the vision cone from 1.0 s. |
| 16.90 | ball_watch_step | D5 | — | (80.5,56) → (80,57.5) | 1.0 | D5 steps toward the ball, eyes on A8. |
| 18.70 | run_off_shoulder | A9 | — | (79.6,47) → (90,58) | 1.7 | Curved run behind D5 into the channel. Level with D4 (x 81) at the pass -> onside. |
| 18.80 | through_pass | A8 | A9 | (62,62) → (87.55,55.41) | 1.2 | Pass into A9's path. Arrives 3.5 s. |
| 18.90 | cover_shift | D4 | — | (81,42) → (84,47) | 1.4 |  |
| 19.20 | turn_late | D5 | — | (80,57.5) → (85,56) | 1.3 | D5 only reacts when the ball is played: late. |
| 20.70 | freeze_frame | None | — | — | 4.8 | Freeze on A9's first touch. No shot, no goal. |

**Overlays:**
- vision_cone_white (D5->ball, 16.70–25.50)
- label_chip_green (A9, 17.10–18.70) → EN: **BLIND SIDE** · ES: **LADO CIEGO**
- run_line_dashed_green (A9 path, 18.70–25.50)
- pass_line_solid_white (A8->A9, 18.80–20.00)
- offside_line_dashed_white (line at D4 x 81, A9 level, 18.80–19.60) → EN: **ONSIDE** · ES: **HABILITADO**
- label_chip_green_check (A9, 20.70–25.50) → EN: **IN BEHIND** · ES: **A LA ESPALDA**
- section_chip_top_left_2 (screen, 16.50–25.50) → EN: **B · BLIND SIDE** · ES: **B · LADO CIEGO**
- brand_chip_top_left (screen, 16.50–25.50) → EN: **PITCH IQ · BLIND-SIDE RUN** · ES: **PITCH IQ · LADO CIEGO**

**VO EN:** Now he drifts to the defender's blind side. The defender can't watch him and the ball at once. Then he goes in behind.  
**VO ES:** Ahora se va al lado ciego del defensor. No puede mirarlo a él y al balón a la vez. Entonces ataca la espalda.  

**Transition:** flash_to_freeze.  **Audio/SFX:** 18.8 s pass kick; 20.7 s freeze click

## S6 · Why: he can't watch both · 25.50–31.00 s

**Camera:** tactical_high, target (76,54), FOV 54°, slow 6-degree orbit.

**Initial state (key actors):** ball holder A8; A8 (62,62); A9 (79.6,47); D5 (80,57.5); D4 (81,42); ball {'x': 62, 'y': 62, 'z_m': 0.11}. Freeze of master time 18.3 s.

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 25.70 | highlight | D5 | — | — | 2.5 | Vision cone pulses: ball inside, A9 outside. |
| 27.30 | highlight | A9 | — | — | 3.5 | Green eye-slash icon over A9. |

**Overlays:**
- vision_cone_white (D5->ball, 25.70–31.00)
- label_chip_orange (D5, 26.10–31.00) → EN: **WATCHING THE BALL** · ES: **MIRA EL BALÓN**
- eye_slash_icon_green (A9, 27.30–31.00) → EN: **OUT OF SIGHT** · ES: **FUERA DE SU VISTA**
- section_chip_top_left_2 (screen, 25.50–31.00) → EN: **WHY** · ES: **POR QUÉ**
- brand_chip_top_left (screen, 25.50–31.00) → EN: **PITCH IQ · BLIND-SIDE RUN** · ES: **PITCH IQ · LADO CIEGO**

**VO EN:** The defender watches the ball. Stand where his eyes can't follow you.  
**VO ES:** El defensor mira el balón. Ubícate donde sus ojos no te sigan.  

**Transition:** dark_dissolve_0.4s.  **Audio/SFX:** 25.5 s freeze click + ambience ducks -12 dB

## S7 · Rule card + CTA · 31.00–36.00 s

**Camera:** tactical_high, target (76,54), FOV 54°, static; frozen pitch blurred behind 80% dark overlay.

**Initial state (key actors):** ball holder A9; A8 (62,62); A9 (90,58); D5 (85,56); D4 (84,47); ball {'x': 90, 'y': 58, 'z_m': 0.11}. Freeze of master time 25.5 s.

**Overlays:**
- title_card (screen, 31.10–36.00) → EN: **BLIND-SIDE RUN** · ES: **DESMARQUE AL LADO CIEGO**
- rule_line_1 (screen, 31.50–36.00) → EN: **Get out of his sight** · ES: **Sal de su vista**
- rule_line_2 (screen, 32.30–36.00) → EN: **Then run in behind** · ES: **Luego ataca su espalda**
- cta_chip (screen, 33.80–36.00) → EN: **Where would you start your run?** · ES: **¿Desde dónde arrancarías tu desmarque?**
- section_chip_top_left_2 (screen, 31.00–36.00) → EN: **KEY PRINCIPLE** · ES: **PRINCIPIO CLAVE**
- brand_chip_top_left (screen, 31.00–36.00) → EN: **PITCH IQ · BLIND-SIDE RUN** · ES: **PITCH IQ · LADO CIEGO**

**VO EN:** Out of his sight, then in behind. Where would you start your run?  
**VO ES:** Fuera de su vista, y luego a la espalda. ¿Desde dónde arrancarías?  

**Transition:** end.  **Audio/SFX:** 31.5 s soft UI tick per rule line

## Risks per scene

- **S3:** A9 must stay inside the vision cone the whole run; D5 wins the ball cleanly (no foul). No counter-attack shown.
- **S4:** Must end in the exact S2 state.
- **S5:** A9 must leave the vision cone before running. Onside at the pass (18.8 s master).
- **S6:** Ghost of A9 from version A (35% opacity) shows where he was seen.
