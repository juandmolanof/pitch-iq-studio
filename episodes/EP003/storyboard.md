# EP003 — Scan Before You Receive / Escanea antes de recibir · storyboard.md

Línea temporal maestra única para EN y ES. Fuente de verdad: `production.json` (este documento se genera a partir de él). Coordenadas normalizadas 0–100: x longitudinal (0 = arco propio de A, 100 = arco rival), y transversal (0 = banda izquierda, 100 = banda derecha mirando hacia donde ataca A). Cancha de 105×68 m: x_m = x·1.05, y_m = y·0.68.

## Equipos y jugadores (posición inicial)

| ID | Equipo | Rol EN | Rol ES | x | y |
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

Colores: A #2F6BFF (azul), D #FF7A1A (naranja). Balón inicial: {'holder': 'A4', 'position': {'x': 30.6, 'y': 40.4, 'z_m': 0.11}}

## S1 · Hook: what is behind you? · 00.00–03.00 s

**Objetivo:** Hook: what is behind you?.  **Cámara:** tactical_high, objetivo (46,50), FOV 54°, slow push-in 6% toward A6.

**Estado inicial (clave):** poseedor A4; A4 (30,40); A6 (44,50); D8 (54,44); A10 (60,62); D6 (62,52); D5 (76,58); A9 (74,50); balón {'x': 30.6, 'y': 40.4, 'z_m': 0.11}

| t (s) | Evento | Actor | Destino | Desde → Hasta | Dur (s) | Notas |
|---|---|---|---|---|---|---|
| 00.00 | idle | A6 | — | — | 0.0 | A6 faces the ball (toward -x), back to D8. Vision cone (white, 60 deg) points at A4. |
| 00.60 | highlight | D8 | — | — | 2.4 | D8 outside A6's vision cone, softly outlined with a question mark. |

**Marcas visuales / overlays:**
- brand_chip_top_left → **PITCH IQ · SCANNING** (screen, 00.00–03.00) · ES: **PITCH IQ · ESCANEAR**
- vision_cone_white (A6, 00.20–03.00) · ES: **—**
- label_chip_question → **?** (D8, 00.80–03.00) · ES: **?**
- section_chip_top_left_2 → **THE QUESTION** (screen, 00.00–03.00) · ES: **LA PREGUNTA**

**VO EN:** What should you see before it arrives?  
**VO ES:** ¿Qué debes ver antes de recibir?

**Transición:** cut.  **Audio/SFX:** 0.0 s low ambience bed; 2.7 s short riser

## S2 · Error: only watching the ball, turns into pressure · 03.00–09.00 s

**Objetivo:** Error: only watching the ball, turns into pressure.  **Cámara:** tactical_high, objetivo (46,50), FOV 54°, follow ball, 0.15 s lag.

**Estado inicial (clave):** poseedor A4; A4 (30,40); A6 (44,50); D8 (54,44); A10 (60,62); D6 (62,52); D5 (76,58); A9 (74,50); balón {'x': 30.6, 'y': 40.4, 'z_m': 0.11}

| t (s) | Evento | Actor | Destino | Desde → Hasta | Dur (s) | Notas |
|---|---|---|---|---|---|---|
| 03.00 | idle | A6 | — | — | 0.0 | Head fixed on the ball for the whole scene (no head turns). Vision cone stays on the ball. |
| 04.00 | pass_ground | A4 | A6 | (30.6,40.4) → (43.5,49.5) | 1.0 | Firm pass into A6. Arrives 5.0 s. |
| 04.00 | press_from_blind_side | D8 | — | (54,44) → (45.6,48.6) | 1.3 | D8 sprints at A6's back. Never inside A6's vision cone. |
| 04.00 | adjust | A6 | — | (44,50) → (43.5,49.5) | 0.8 | Small step to meet the ball. |
| 05.00 | touch_turn | A6 | — | (43.5,49.5) → (45,48.3) | 0.35 | Unaware, A6 takes a first touch turning toward +x, straight into D8's path. |
| 05.35 | tackle | D8 | A6 | (45.6,48.6) → (45.3,48.4) | 0.2 | D8 wins the ball. New ball holder: D8. |
| 05.60 | counter_carry | D8 | — | (45.6,48.6) → (38.5,46) | 1.4 | D8 carries toward A's goal. |
| 05.60 | counter_run | D10 | — | (38,58) → (32,52) | 1.4 |  |
| 05.60 | counter_run | D9 | — | (40,34) → (33,40) | 1.4 |  |
| 05.60 | recover | A6 | — | (43.5,49.5) → (41,48.5) | 1.6 | A6 too late. |

**Marcas visuales / overlays:**
- vision_cone_white (A6, 03.00–05.40) · ES: **—**
- pass_line_solid_white (A4->A6, 04.00–05.00) · ES: **—**
- follow_arrow_orange (D8 path, 04.00–05.40) · ES: **—**
- red_x_icon_and_ring → **BALL LOST** (D8, 05.35–09.00) · ES: **BALÓN PERDIDO**
- section_chip_top_left_2 → **THE MISTAKE** (screen, 03.00–09.00) · ES: **EL ERROR**
- brand_chip_top_left → **PITCH IQ · SCANNING** (screen, 03.00–09.00) · ES: **PITCH IQ · ESCANEAR**

**VO EN:** He only watches the ball. Pressure comes from behind, and he turns into it.  
**VO ES:** Solo está mirando el balón. La presión llega por la espalda y gira hacia ella.

**Transición:** rewind_effect.  **Audio/SFX:** 4.0 s pass kick; 5.35 s tackle thud + short negative buzz (not a whistle)

## S3 · Rewind · 09.00–11.00 s

**Objetivo:** Rewind.  **Cámara:** tactical_high, objetivo (46,50), FOV 54°, ease back to S1 framing.

**Estado inicial (clave):** poseedor D8; A4 (30,40); A6 (41,48.5); D8 (38.5,46); A10 (60,62); D6 (62,52); D5 (76,58); A9 (74,50); balón {'x': 39.1, 'y': 46.2, 'z_m': 0.11}

**Restauración al final del rewind:** el estado vuelve exactamente al de `restore_state_at_end` (tiempo maestro 3.0 s).

| t (s) | Evento | Actor | Destino | Desde → Hasta | Dur (s) | Notas |
|---|---|---|---|---|---|---|
| 09.00 | rewind | None | — | — | 2.0 | Reverse S2 motion (7.0 -> 3.0 s master) at ~2x with rewind treatment. Ends EXACTLY at restore_state_at_end. |

**Marcas visuales / overlays:**
- rewind_chevrons_center → **REWIND** (screen, 09.00–11.00) · ES: **RETROCEDAMOS**
- section_chip_top_left_2 → **REWIND** (screen, 09.00–11.00) · ES: **RETROCEDAMOS**
- brand_chip_top_left → **PITCH IQ · SCANNING** (screen, 09.00–11.00) · ES: **PITCH IQ · ESCANEAR**

**VO EN:** Let's rewind.  
**VO ES:** Retrocedamos.

**Transición:** cut.  **Audio/SFX:** 9.0 s rewind whoosh

## S4 · Fix: scan, scan again, first touch away from pressure · 11.00–17.00 s

**Objetivo:** Fix: scan, scan again, first touch away from pressure.  **Cámara:** tactical_high, objetivo (46,50), FOV 54°, static until 14.0 s, then follow ball 0.15 s lag.

**Estado inicial (clave):** poseedor A4; A4 (30,40); A6 (44,50); D8 (54,44); A10 (60,62); D6 (62,52); D5 (76,58); A9 (74,50); balón {'x': 30.6, 'y': 40.4, 'z_m': 0.11}

| t (s) | Evento | Actor | Destino | Desde → Hasta | Dur (s) | Notas |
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

**Marcas visuales / overlays:**
- vision_cone_sweep (A6 scan 1, 11.20–11.70) · ES: **—**
- label_chip_orange → **PRESSURE** (D8, 11.30–17.00) · ES: **PRESIÓN**
- vision_cone_sweep (A6 scan 2, 11.90–12.40) · ES: **—**
- ground_zone_green_translucent → **SPACE** (polygon:(45,55)(54,55)(54,66)(45,66), 12.00–15.30) · ES: **ESPACIO**
- pass_line_solid_white (A4->A6, 13.00–14.00) · ES: **—**
- touch_arrow_green (A6 first touch, 14.00–15.30) · ES: **—**
- pass_line_solid_green (A6->A10, 15.30–16.10) · ES: **—**
- section_chip_top_left_2 → **THE FIX** (screen, 11.00–17.00) · ES: **LA SOLUCIÓN**
- brand_chip_top_left → **PITCH IQ · SCANNING** (screen, 11.00–17.00) · ES: **PITCH IQ · ESCANEAR**

**VO EN:** Now he checks his shoulders first. Pressure here. Space there. First touch away from it.  
**VO ES:** Ahora mira por encima del hombro. Presión aquí. Espacio allá. Toque lejos de la presión.

**Transición:** continuous.  **Audio/SFX:** 11.2 s soft 'swish' per head check (11.2, 11.9, 13.4); 13.0 s pass kick; 15.3 s pass kick

## S5 · Result: forward, line broken · 17.00–22.50 s

**Objetivo:** Result: forward, line broken.  **Cámara:** tactical_high, objetivo (62,58), FOV 54°, follow A10.

**Estado inicial (clave):** poseedor A10; A4 (30,40); A6 (50,61); D8 (48.5,55); A10 (61,60); D6 (61.5,56); D5 (76,58); A9 (74,50); balón {'x': 61.6, 'y': 59.8, 'z_m': 0.11}

| t (s) | Evento | Actor | Destino | Desde → Hasta | Dur (s) | Notas |
|---|---|---|---|---|---|---|
| 17.00 | turn_and_carry | A10 | — | (61,60) → (69,57) | 1.6 | A10 turns and drives at the back line. |
| 17.20 | step_out | D5 | — | (76,58) → (72,57.5) | 1.2 | D5 has to step out. |
| 17.20 | run_in_behind | A9 | — | (74,50) → (80,54) | 1.8 | A9 offers a run behind D5 as support. No pass is played in this scene. |
| 18.80 | freeze_frame | None | — | — | 3.7 | Freeze 18.8-22.5 s. No shot shown: the lesson is the turn, not a goal. |

**Marcas visuales / overlays:**
- label_chip_green_check → **LINE BROKEN** (A10, 17.00–22.50) · ES: **LÍNEA SUPERADA**
- line_marker_orange (D midfield line x~54-62, 17.00–22.50) · ES: **—**
- section_chip_top_left_2 → **THE FIX** (screen, 17.00–22.50) · ES: **LA SOLUCIÓN**
- brand_chip_top_left → **PITCH IQ · SCANNING** (screen, 17.00–22.50) · ES: **PITCH IQ · ESCANEAR**

**VO EN:** Now he plays forward, and their midfield line is beaten.  
**VO ES:** Ahora juega hacia adelante y supera su línea de medio campo.

**Transición:** dark_dissolve_0.4s.  **Audio/SFX:** 18.8 s freeze click

## S6 · Why: a mental map before the ball arrives (and what research says) · 22.50–29.50 s

**Objetivo:** Why: a mental map before the ball arrives (and what research says).  **Cámara:** tactical_high, objetivo (46,52), FOV 54°, slow 8-degree orbit.

**Estado inicial (clave):** poseedor None; A4 (30,40); A6 (43,52); D8 (48.86,47.21); A10 (60,62); D6 (62,52); D5 (76,58); A9 (74,50); balón {'x': 41.4, 'y': 50.8, 'z_m': 0.11}. Freeze del tiempo maestro 13.9 s.

| t (s) | Evento | Actor | Destino | Desde → Hasta | Dur (s) | Notas |
|---|---|---|---|---|---|---|
| 22.60 | highlight | A6 | — | — | 3.0 | Replay the three vision-cone sweeps as faint numbered arcs 1-2-3 around A6's head. |
| 25.60 | highlight | D8 | — | — | 3.9 | Mini-map inset top-right: dots for D8 (orange, PRESSURE) and the green SPACE zone, labelled 'what he knows'. |

**Marcas visuales / overlays:**
- scan_arcs_numbered (A6, 22.60–29.50) · ES: **—**
- mini_map_inset → **WHAT HE KNOWS** (top-right, 23.00–29.50) · ES: **LO QUE SABE**
- source_chip_small → **Study: Jordet et al., 2020 · small effect** (bottom, 25.60–29.50) · ES: **Estudio: Jordet et al., 2020 · efecto pequeño**
- section_chip_top_left_2 → **WHY IT WORKS** (screen, 22.50–29.50) · ES: **POR QUÉ FUNCIONA**
- brand_chip_top_left → **PITCH IQ · SCANNING** (screen, 22.50–29.50) · ES: **PITCH IQ · ESCANEAR**

**VO EN:** He already knows the picture. A Premier League study linked more scanning to more completed passes.  
**VO ES:** Ya conoce la jugada. Un estudio en la Premier League asoció escanear más con más pases completados.

**Transición:** dark_dissolve_0.4s.  **Audio/SFX:** 22.5 s freeze click + ambience ducks -12 dB

## S7 · Rule card + CTA · 29.50–35.00 s

**Objetivo:** Rule card + CTA.  **Cámara:** tactical_high, objetivo (46,50), FOV 54°, static; frozen pitch blurred behind 80% overlay.

**Estado inicial (clave):** poseedor None; A4 (30,40); A6 (43,52); D8 (48.86,47.21); A10 (60,62); D6 (62,52); D5 (76,58); A9 (74,50); balón {'x': 41.4, 'y': 50.8, 'z_m': 0.11}. Freeze del tiempo maestro 13.9 s.

**Marcas visuales / overlays:**
- title_card → **SCAN BEFORE YOU RECEIVE** (screen, 29.60–35.00) · ES: **ESCANEA ANTES DE RECIBIR**
- rule_line_1 → **1  Look before the pass** (screen, 29.90–35.00) · ES: **1  Mira antes del pase**
- rule_line_2 → **2  Look again as it travels** (screen, 30.30–35.00) · ES: **2  Vuelve a mirar mientras viaja**
- rule_line_3 → **3  First touch away from pressure** (screen, 30.70–35.00) · ES: **3  Primer toque lejos de la presión**
- cta_chip → **Save this for your next game** (screen, 33.20–35.00) · ES: **Guárdalo para tu próximo partido**
- section_chip_top_left_2 → **KEY PRINCIPLE** (screen, 29.50–35.00) · ES: **PRINCIPIO CLAVE**
- brand_chip_top_left → **PITCH IQ · SCANNING** (screen, 29.50–35.00) · ES: **PITCH IQ · ESCANEAR**

**VO EN:** Look before it arrives, and you already know your next move.  
**VO ES:** Mira antes de que llegue, y ya sabrás tu siguiente jugada.

**Transición:** end.  **Audio/SFX:** 29.9 s soft UI tick per rule line (29.9, 30.3, 30.7)

## Riesgos por escena

- **S1:** El cono de visión debe ser legible en móvil (blanco al 25% de opacidad).
- **S2:** La cabeza de A6 no gira nunca. D8 nunca entra en su cono antes del robo.
- **S3:** El rewind termina exactamente en el estado inicial de S2.
- **S4:** Los tres giros de cabeza son la clave visual: ≥ 0.3 s y ≥ 60°. El pase y la presión deben ser idénticos a S2.
- **S5:** No mostrar remate ni gol: la lección es el giro y el pase adelante.
- **S6:** El dato del estudio es una asociación con efecto pequeño. El chip de fuente debe verse al menos 3 s.
- **S7:** La tarjeta ES es más larga: revisar el ajuste de línea.
