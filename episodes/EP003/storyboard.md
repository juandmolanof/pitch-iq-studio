# EP003 — Scan Before You Receive / Escanea antes de recibir · storyboard.md

One master timeline for EN and ES. Source of truth: `production.json` (this file is generated from it).

**Coordinates:** normalized 0-100; units: normalized 0-100; x: longitudinal: 0 = team A own goal line, 100 = opponent goal line (A attacks +x); y: transversal: 0 = left touchline, 100 = right touchline, as seen by team A facing +x; origin: corner of team A goal line and left touchline; conversion: x_m = x*1.05, y_m = y*0.68; z: ball height z_m; ground ball 0.11; head_orientation: scan_head_turn events: render head yaw >= 60 deg away from the ball for >= 0.3 s; vision cone 60 deg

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
 "z": "ball height z_m; ground ball 0.11",
 "head_orientation": "scan_head_turn events: render head yaw >= 60 deg away from the ball for >= 0.3 s; vision cone 60 deg"
}
```

## Teams and actors (initial position)

| ID | Team | ROLE EN | ROLE ES | x | y |
|---|---|---|---|---|---|
| A1 | A | Goalkeeper | Arquero | 6 | 50 |
| A4 | A | Centre-back (passer) | Central (pasador) | 30 | 40 |
| A5 | A | Centre-back | Central | 30 | 62 |
| A3 | A | Left-back | Lateral izquierdo | 42 | 10 |
| A2 | A | Right-back | Lateral derecho | 42 | 90 |
| A6 | A | Holding midfielder (THE RECEIVER) | Mediocampista de contención (EL QUE RECIBE) | 44 | 50 |
| A8 | A | Right central midfielder | Mediocampista interior derecho | 56 | 72 |
| A10 | A | Left central midfielder (between the lines) | Mediocampista interior izquierdo (entre líneas) | 60 | 62 |
| A7 | A | Right winger | Extremo derecho | 70 | 90 |
| A11 | A | Left winger | Extremo izquierdo | 70 | 12 |
| A9 | A | Striker | Delantero centro | 74 | 50 |
| D1 | D | Goalkeeper | Arquero | 96 | 50 |
| D2 | D | Full-back | Lateral | 76 | 16 |
| D4 | D | Centre-back | Central | 76 | 42 |
| D5 | D | Centre-back | Central | 76 | 58 |
| D3 | D | Full-back | Lateral | 76 | 84 |
| D8 | D | Central midfielder (THE PRESSER, blind side of A6) | Mediocampista central (EL QUE PRESIONA, a la espalda de A6) | 54 | 44 |
| D6 | D | Central midfielder | Mediocampista central | 62 | 52 |
| D7 | D | Wide midfielder | Volante externo | 58 | 84 |
| D11 | D | Wide midfielder | Volante externo | 58 | 18 |
| D9 | D | Forward | Delantero | 40 | 34 |
| D10 | D | Forward | Delantero | 38 | 58 |

Teams: A = Attacking team (in possession) (#2F6BFF); D = Defending team (#FF7A1A)
Initial state: {"ball_holder": "A4", "ball_position": {"x": 30.6, "y": 40.4, "z_m": 0.11}, "positions": "players[].initial_position"}

## S1 · Hook: the pressure you cannot see · 00.00–03.50 s

**Camera:** tactical_high, target (46,50), FOV 54°, slow push-in 6% toward A6.

**Initial state (key actors):** ball holder A4; A4 (30,40); A6 (44,50); D8 (54,44); A10 (60,62); D6 (62,52); D5 (76,58); A9 (74,50); ball {'x': 30.6, 'y': 40.4, 'z_m': 0.11}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 00.00 | idle | A6 | — | — | 0.0 | A6 faces the ball (toward -x), back to D8. Vision cone (white, 60 deg) points at A4. |
| 00.60 | highlight | D8 | — | — | 2.9 | D8 outside A6's vision cone, softly outlined with a question mark. |

**Overlays:**
- brand_chip_top_left (screen, 00.00–03.50) → EN: **PITCH IQ · SCANNING** · ES: **PITCH IQ · ESCANEAR**
- vision_cone_white (A6, 00.20–03.50)
- label_chip_question (D8, 00.80–03.50) → EN: **?** · ES: **?**
- section_chip_top_left_2 (screen, 00.00–03.50) → EN: **THE QUESTION** · ES: **LA PREGUNTA**

**VO EN:** The ball's coming. Where's the pressure you can't see?  
**VO ES:** Llega el balón. ¿Dónde está la presión que no ves?  

**Transition:** cut.  **Audio/SFX:** 0.0 s low ambience bed; 2.7 s short riser

## S2 · Error: only watching the ball, turns into pressure · 03.50–09.00 s

**Camera:** tactical_high, target (46,50), FOV 54°, follow ball, 0.15 s lag.

**Initial state (key actors):** ball holder A4; A4 (30,40); A6 (44,50); D8 (54,44); A10 (60,62); D6 (62,52); D5 (76,58); A9 (74,50); ball {'x': 30.6, 'y': 40.4, 'z_m': 0.11}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 03.50 | idle | A6 | — | — | 0.0 | Head fixed on the ball for the whole scene (no head turns). Vision cone stays on the ball. |
| 04.00 | pass_ground | A4 | A6 | (30.6,40.4) → (43.5,49.5) | 1.0 | Firm pass into A6. Arrives 5.0 s. |
| 04.00 | press_from_blind_side | D8 | — | (54,44) → (45.6,48.6) | 1.3 | D8 sprints at A6's back. Never inside A6's vision cone. |
| 04.00 | adjust | A6 | — | (44,50) → (43.5,49.5) | 0.8 | Small step to meet the ball. |
| 05.00 | touch_turn | A6 | — | (43.5,49.5) → (45,48.3) | 0.35 | Unaware, A6 takes a first touch turning toward +x, straight into D8's path. |
| 05.35 | tackle | D8 | A6 | (45.6,48.6) → (45.3,48.4) | 0.2 | D8 wins the ball. New ball holder: D8. |
| 05.60 | counter_carry | D8 | — | (45.6,48.6) → (38.5,46) | 1.4 | D8 carries toward A's goal. |
| 05.60 | counter_run | D10 | — | (38,58) → (32,52) | 1.4 |  |
| 05.60 | counter_run | D9 | — | (40,34) → (33,40) | 1.4 |  |
| 05.60 | recover | A6 | — | (43.5,49.5) → (41,48.5) | 1.6 | A6 too late. |

**Overlays:**
- vision_cone_white (A6, 03.50–05.40)
- pass_line_solid_white (A4->A6, 04.00–05.00)
- follow_arrow_orange (D8 path, 04.00–05.40)
- red_x_icon_and_ring (D8, 05.35–09.00) → EN: **BALL LOST** · ES: **BALÓN PERDIDO**
- section_chip_top_left_2 (screen, 03.50–09.00) → EN: **THE MISTAKE** · ES: **EL ERROR**
- brand_chip_top_left (screen, 03.50–09.00) → EN: **PITCH IQ · SCANNING** · ES: **PITCH IQ · ESCANEAR**

**VO EN:** He only watches the ball. Pressure comes from behind, and he turns into it.  
**VO ES:** Solo está mirando el balón. La presión llega por la espalda y gira hacia ella.  

**Transition:** rewind_effect.  **Audio/SFX:** 4.0 s pass kick; 5.35 s tackle thud + short negative buzz (not a whistle)

## S3 · Rewind · 09.00–11.00 s

**Camera:** tactical_high, target (46,50), FOV 54°, ease back to S1 framing.

**Initial state (key actors):** ball holder D8; A4 (30,40); A6 (41,48.5); D8 (38.5,46); A10 (60,62); D6 (62,52); D5 (76,58); A9 (74,50); ball {'x': 39.1, 'y': 46.2, 'z_m': 0.11}

**Rewind restore:** ends exactly on `restore_state_at_end` (master time 3.5 s).

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 09.00 | rewind | None | — | — | 2.0 | Reverse S2 motion (7.0 -> 3.5 s master) at ~2x with rewind treatment. Ends EXACTLY at restore_state_at_end. |

**Overlays:**
- rewind_chevrons_center (screen, 09.00–11.00) → EN: **REWIND** · ES: **RETROCEDAMOS**
- section_chip_top_left_2 (screen, 09.00–11.00) → EN: **REWIND** · ES: **RETROCEDAMOS**
- brand_chip_top_left (screen, 09.00–11.00) → EN: **PITCH IQ · SCANNING** · ES: **PITCH IQ · ESCANEAR**

**VO EN:** Let's rewind.  
**VO ES:** Retrocedamos.  

**Transition:** cut.  **Audio/SFX:** 9.0 s rewind whoosh

## S4 · Fix: scan, scan again, first touch away from pressure · 11.00–17.00 s

**Camera:** tactical_high, target (46,50), FOV 54°, static until 14.0 s, then follow ball 0.15 s lag.

**Initial state (key actors):** ball holder A4; A4 (30,40); A6 (44,50); D8 (54,44); A10 (60,62); D6 (62,52); D5 (76,58); A9 (74,50); ball {'x': 30.6, 'y': 40.4, 'z_m': 0.11}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 11.20 | scan_head_turn | A6 | — | — | 0.5 | Head turns over the shoulder toward +x / low y (toward D8). Vision cone sweeps there and back. D8 lights up orange. |
| 11.90 | scan_head_turn | A6 | — | — | 0.5 | Second look, toward +x / high y. Vision cone sweeps over open space and A10 (60,62). Space lights up green. |
| 12.40 | adjust_open_body | A6 | — | (44,50) → (43,52) | 0.6 | Opens hips toward the space (half-turned stance). |
| 13.00 | pass_ground | A4 | A6 | (30.6,40.4) → (42.6,52) | 1.0 | Same pass speed as S2. Arrives 14.0 s. |
| 13.00 | press_from_blind_side | D8 | — | (54,44) → (46,49) | 1.4 | Same pressing run, now seen by A6. |
| 13.40 | scan_head_turn | A6 | — | — | 0.3 | Quick third check while the ball travels. |
| 14.00 | receive_open_body | A6 | — | (42.6,52) → (45,56) | 0.5 | Ball path of the first touch: back foot, away from D8 toward +x / high y. A6 collects it at (45,56) while carrying. |
| 14.00 | carry | A6 | — | (43,52) → (50,61) | 1.3 | A6 follows the touch and carries away from pressure. Ball at feet from 14.5 s. |
| 14.20 | check_to_ball | A10 | — | (60,62) → (61,60) | 1.0 | A10 shows between the lines. |
| 14.40 | late_chase | D8 | — | (46,49) → (48.5,55) | 1.2 | D8 arrives where A6 used to be. |
| 15.30 | pass_ground | A6 | A10 | (50.6,61) → (61,60) | 0.8 | Forward pass between the lines. Arrives 16.1 s. New ball holder: A10. |
| 15.30 | step_late | D6 | — | (62,52) → (61.5,56) | 1.2 | D6 too late to close A10. |

**Overlays:**
- vision_cone_sweep (A6 scan 1, 11.20–11.70)
- label_chip_orange (D8, 11.30–17.00) → EN: **PRESSURE** · ES: **PRESIÓN**
- vision_cone_sweep (A6 scan 2, 11.90–12.40)
- pov_inset_top_right (A6 head camera: first D8 approaching, then open space and A10, 11.20–12.40) → EN: **WHAT HE SEES** · ES: **LO QUE VE**
- ground_zone_green_translucent (polygon:(45,55)(54,55)(54,66)(45,66), 12.00–15.30) → EN: **SPACE** · ES: **ESPACIO**
- pass_line_solid_white (A4->A6, 13.00–14.00)
- touch_arrow_green (A6 first touch, 14.00–15.30)
- pass_line_solid_green (A6->A10, 15.30–16.10)
- section_chip_top_left_2 (screen, 11.00–17.00) → EN: **THE FIX** · ES: **LA SOLUCIÓN**
- brand_chip_top_left (screen, 11.00–17.00) → EN: **PITCH IQ · SCANNING** · ES: **PITCH IQ · ESCANEAR**

**VO EN:** Now he checks his shoulders first. Pressure here. Space there. First touch away from it.  
**VO ES:** Ahora mira por encima del hombro. Presión aquí. Espacio allá. Toque lejos de la presión.  

**Transition:** continuous.  **Audio/SFX:** 11.2 s soft 'swish' per head check (11.2, 11.9, 13.4); 13.0 s pass kick; 15.3 s pass kick

## S5 · Result: forward, line broken · 17.00–22.50 s

**Camera:** tactical_high, target (62,58), FOV 54°, follow A10.

**Initial state (key actors):** ball holder A10; A4 (30,40); A6 (50,61); D8 (48.5,55); A10 (61,60); D6 (61.5,56); D5 (76,58); A9 (74,50); ball {'x': 61.6, 'y': 59.8, 'z_m': 0.11}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 17.00 | turn_and_carry | A10 | — | (61,60) → (69,57) | 1.6 | A10 turns and drives at the back line. |
| 17.20 | step_out | D5 | — | (76,58) → (72,57.5) | 1.2 | D5 has to step out. |
| 17.20 | run_in_behind | A9 | — | (74,50) → (80,54) | 1.8 | A9 offers a run behind D5 as support. No pass is played in this scene. |
| 18.80 | freeze_frame | None | — | — | 3.7 | Freeze 18.8-22.5 s. No shot shown: the lesson is the turn, not a goal. |

**Overlays:**
- label_chip_green_check (A10, 17.00–22.50) → EN: **LINE BROKEN** · ES: **LÍNEA SUPERADA**
- line_marker_orange (D midfield line x~54-62, 17.00–22.50)
- section_chip_top_left_2 (screen, 17.00–22.50) → EN: **THE FIX** · ES: **LA SOLUCIÓN**
- brand_chip_top_left (screen, 17.00–22.50) → EN: **PITCH IQ · SCANNING** · ES: **PITCH IQ · ESCANEAR**

**VO EN:** Now he plays forward, and their midfield line is beaten.  
**VO ES:** Ahora juega hacia adelante y supera su línea de medio campo.  

**Transition:** dark_dissolve_0.4s.  **Audio/SFX:** 18.8 s freeze click

## S6 · Why: a mental map before the ball arrives (and what research says) · 22.50–29.50 s

**Camera:** tactical_high, target (46,52), FOV 54°, slow 8-degree orbit.

**Initial state (key actors):** ball holder None; A4 (30,40); A6 (43,52); D8 (48.86,47.21); A10 (60,62); D6 (62,52); D5 (76,58); A9 (74,50); ball {'x': 41.4, 'y': 50.8, 'z_m': 0.11}. Freeze of master time 13.9 s. Static freeze 0.1 s before A6 receives. Ball in flight.

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 22.60 | highlight | A6 | — | — | 3.0 | Replay the vision-cone sweeps as faint arcs around A6's head (not numbered: the episode does not prescribe a fixed number of checks). |
| 25.60 | highlight | D8 | — | — | 3.9 | Mini-map inset top-right: dots for D8 (orange, PRESSURE) and the green SPACE zone, labelled 'what he knows'. |

**Overlays:**
- scan_arcs (A6, 22.60–29.50)
- mini_map_inset (top-right, 23.00–29.50) → EN: **WHAT HE KNOWS** · ES: **LO QUE SABE**
- source_chip_small (bottom, 25.60–29.50) → EN: **Study: Jordet et al., 2020 · small effect** · ES: **Estudio: Jordet et al., 2020 · efecto pequeño**
- section_chip_top_left_2 (screen, 22.50–29.50) → EN: **WHY IT WORKS** · ES: **POR QUÉ FUNCIONA**
- brand_chip_top_left (screen, 22.50–29.50) → EN: **PITCH IQ · SCANNING** · ES: **PITCH IQ · ESCANEAR**

**VO EN:** He already knows the picture. A Premier League study linked more scanning to more completed passes.  
**VO ES:** Ya conoce la jugada. Un estudio en la Premier League asoció escanear más con más pases completados.  

**Transition:** dark_dissolve_0.4s.  **Audio/SFX:** 22.5 s freeze click + ambience ducks -12 dB

## S7 · Rule card + CTA · 29.50–35.00 s

**Camera:** tactical_high, target (46,50), FOV 54°, static; frozen pitch blurred behind 80% overlay.

**Initial state (key actors):** ball holder None; A4 (30,40); A6 (43,52); D8 (48.86,47.21); A10 (60,62); D6 (62,52); D5 (76,58); A9 (74,50); ball {'x': 41.4, 'y': 50.8, 'z_m': 0.11}. Freeze of master time 13.9 s.

**Overlays:**
- title_card (screen, 29.60–35.00) → EN: **SCAN BEFORE YOU RECEIVE** · ES: **ESCANEA ANTES DE RECIBIR**
- rule_line_1 (screen, 29.90–35.00) → EN: **1  Look before the pass** · ES: **1  Mira antes del pase**
- rule_line_2 (screen, 30.30–35.00) → EN: **2  Look again as it travels** · ES: **2  Vuelve a mirar mientras viaja**
- rule_line_3 (screen, 30.70–35.00) → EN: **3  First touch away from pressure** · ES: **3  Primer toque lejos de la presión**
- cta_chip (screen, 33.20–35.00) → EN: **What would you check before the pass?** · ES: **¿Qué mirarías antes del pase?**
- section_chip_top_left_2 (screen, 29.50–35.00) → EN: **KEY PRINCIPLE** · ES: **PRINCIPIO CLAVE**
- brand_chip_top_left (screen, 29.50–35.00) → EN: **PITCH IQ · SCANNING** · ES: **PITCH IQ · ESCANEAR**

**VO EN:** Look before it arrives, and you already know your next move.  
**VO ES:** Mira antes de que llegue, y ya sabrás tu siguiente jugada.  

**Transition:** end.  **Audio/SFX:** 29.9 s soft UI tick per rule line (29.9, 30.3, 30.7)

## Risks per scene

- **S1:** El cono de visión debe ser legible en móvil (blanco al 25% de opacidad).
- **S2:** La cabeza de A6 no gira nunca. D8 nunca entra en su cono antes del robo.
- **S3:** El rewind termina exactamente en el estado inicial de S2.
- **S4:** Los tres giros de cabeza son la clave visual: ≥ 0.3 s y ≥ 60°. El pase y la presión deben ser idénticos a S2.
- **S5:** No mostrar remate ni gol: la lección es el giro y el pase adelante.
- **S6:** El dato del estudio es una asociación con efecto pequeño. El chip de fuente debe verse al menos 3 s.
- **S7:** La tarjeta ES es más larga: revisar el ajuste de línea.
