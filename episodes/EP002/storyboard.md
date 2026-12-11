# EP002 — Overlap vs. Underlap / Desdoblamiento exterior vs. interior · storyboard.md

Línea temporal maestra única para EN y ES. Fuente de verdad: `production.json` (este documento se genera a partir de él). Coordenadas normalizadas 0–100: x longitudinal (0 = arco propio de A, 100 = arco rival), y transversal (0 = banda izquierda, 100 = banda derecha mirando hacia donde ataca A). Cancha de 105×68 m: x_m = x·1.05, y_m = y·0.68.

## Equipos y jugadores (posición inicial)

| ID | Equipo | Rol EN | Rol ES | x | y |
|---|---|---|---|---|---|
| A1 | A | Goalkeeper | Arquero | 8 | 50 |
| A4 | A | Centre-back | Central | 40 | 38 |
| A5 | A | Centre-back | Central | 40 | 62 |
| A3 | A | Left-back | Lateral izquierdo | 58 | 14 |
| A2 | A | Right-back (THE RUNNER) | Lateral derecho (EL QUE SE DESDOBLA) | 60 | 88 |
| A6 | A | Holding midfielder | Mediocampista de contención | 52 | 50 |
| A8 | A | Right central midfielder | Mediocampista interior derecho | 66 | 66 |
| A10 | A | Left central midfielder | Mediocampista interior izquierdo | 68 | 38 |
| A11 | A | Left winger | Extremo izquierdo | 78 | 16 |
| A9 | A | Striker | Delantero centro | 81.5 | 50 |
| A7 | A | Right winger (ON THE BALL) | Extremo derecho (CON BALÓN) | 70 | 84 |
| D1 | D | Goalkeeper | Arquero | 98 | 50 |
| D2 | D | Full-back (far side) | Lateral (lado lejano) | 82 | 26 |
| D4 | D | Centre-back | Central | 83 | 44 |
| D5 | D | Centre-back (near side) | Central (lado cercano) | 82 | 62 |
| D3 | D | Full-back marking A7 (THE KEY DEFENDER) | Lateral que marca a A7 (EL DEFENSOR CLAVE) | 76 | 85 |
| D6 | D | Central midfielder | Mediocampista central | 68 | 42 |
| D8 | D | Central midfielder | Mediocampista central | 68 | 58 |
| D7 | D | Winger tracking A2 (late) | Extremo que sigue a A2 (tarde) | 60 | 79 |
| D11 | D | Winger | Extremo | 62 | 24 |
| D9 | D | Forward | Delantero | 52 | 40 |
| D10 | D | Forward | Delantero | 52 | 58 |

Colores: A #2F6BFF (azul), D #FF7A1A (naranja). Balón inicial: {'holder': 'A7', 'position': {'x': 70.6, 'y': 84.0, 'z_m': 0.11}}

## S1 · Hook: one runner, two possible runs · 00.00–03.00 s

**Objetivo:** Hook: one runner, two possible runs.  **Cámara:** tactical_high, objetivo (74,80), FOV 56°, slow push-in 5%.

**Estado inicial (clave):** poseedor A7; A7 (70,84); A2 (60,88); D3 (76,85); D5 (82,62); D7 (60,79); A9 (81.5,50); A8 (66,66); balón {'x': 70.6, 'y': 84.0, 'z_m': 0.11}

| t (s) | Evento | Actor | Destino | Desde → Hasta | Dur (s) | Notas |
|---|---|---|---|---|---|---|
| 00.00 | idle | A7 | — | — | 0.0 | Freeze-like idle: A7 on the ball, D3 goal-side. A2 jogging on the spot. |
| 00.40 | highlight | A2 | — | — | 2.6 | Two ghost arrows from A2: OUTSIDE A7 (to 82,93) and INSIDE A7 (to 83,75). Both pulse. |

**Marcas visuales / overlays:**
- brand_chip_top_left → **PITCH IQ · OVERLAP vs UNDERLAP** (screen, 00.00–03.00) · ES: **PITCH IQ · POR FUERA vs POR DENTRO**
- ghost_arrow_dashed_white (A2->(82,93), 00.40–03.00) · ES: **—**
- ghost_arrow_dashed_white (A2->(83,75), 00.40–03.00) · ES: **—**
- label_chip_question → **OUTSIDE OR INSIDE?** (A2, 00.80–03.00) · ES: **¿POR FUERA O POR DENTRO?**
- section_chip_top_left_2 → **OVER OR UNDER?** (screen, 00.00–03.00) · ES: **¿POR FUERA O POR DENTRO?**

**VO EN:** Same teammate. Two very different runs.  
**VO ES:** El mismo compañero. Dos desmarques muy distintos.

**Transición:** cut.  **Audio/SFX:** 0.0 s low stadium ambience bed; 2.7 s short riser 0.3 s

## S2 · Setup: winger on the ball, watch their full-back · 03.00–06.00 s

**Objetivo:** Setup: winger on the ball, watch their full-back.  **Cámara:** tactical_high, objetivo (74,80), FOV 56°, static.

**Estado inicial (clave):** poseedor A7; A7 (70,84); A2 (60,88); D3 (76,85); D5 (82,62); D7 (60,79); A9 (81.5,50); A8 (66,66); balón {'x': 70.6, 'y': 84.0, 'z_m': 0.11}

| t (s) | Evento | Actor | Destino | Desde → Hasta | Dur (s) | Notas |
|---|---|---|---|---|---|---|
| 03.00 | idle | A7 | — | — | 0.0 | A7 shields, faces D3. Ball at A7's feet. |
| 03.20 | highlight | D3 | — | — | 2.8 | Orange ring under D3. |

**Marcas visuales / overlays:**
- label_chip_white → **YOUR WINGER** (A7, 03.00–06.00) · ES: **TU EXTREMO**
- label_chip_white → **YOUR FULL-BACK** (A2, 03.00–06.00) · ES: **TU LATERAL**
- label_chip_orange_ring → **THEIR FULL-BACK** (D3, 03.60–06.00) · ES: **SU LATERAL**
- section_chip_top_left_2 → **THE SETUP** (screen, 03.00–06.00) · ES: **EL PUNTO DE PARTIDA**
- brand_chip_top_left → **PITCH IQ · OVERLAP vs UNDERLAP** (screen, 03.00–06.00) · ES: **PITCH IQ · POR FUERA vs POR DENTRO**

**VO EN:** Your winger has the ball. Watch their full-back.  
**VO ES:** Balón para tu extremo. Mira a su lateral.

**Transición:** cut.  **Audio/SFX:** —

## S3 · A · Overlap: full-back drawn inside, run around · 06.00–14.00 s

**Objetivo:** A · Overlap: full-back drawn inside, run around.  **Cámara:** tactical_high, objetivo (74,80), FOV 56°, follow ball, 0.2 s lag; ease to frame box edge by 10.0 s.

**Estado inicial (clave):** poseedor A7; A7 (70,84); A2 (60,88); D3 (76,85); D5 (82,62); D7 (60,79); A9 (81.5,50); A8 (66,66); balón {'x': 70.6, 'y': 84.0, 'z_m': 0.11}

| t (s) | Evento | Actor | Destino | Desde → Hasta | Dur (s) | Notas |
|---|---|---|---|---|---|---|
| 06.00 | overlap_run | A2 | — | (60,88) → (82,93) | 2.8 | Curved run OUTSIDE A7 (via 70,92), starts as A7 shapes to cut inside. ~8.3 m/s. At the pass (7.8 s) A2 is at x~74.1, behind the ball (x=75) -> onside. |
| 06.20 | carry_inside | A7 | — | (70,84) → (75,76) | 1.4 | A7 dribbles diagonally inside. Ball at feet. |
| 06.30 | follow_inside | D3 | — | (76,85) → (79,77) | 1.4 | D3 follows A7 inside, shoulder to shoulder. This empties the touchline lane. |
| 06.40 | track_late | D7 | — | (60,79) → (70,88) | 2.0 | D7 tracks A2 but starts late; finishes ~5 m behind. |
| 06.50 | shift | D5 | — | (82,62) → (83,68) | 1.5 | D5 slides across but stays inside to protect the box. |
| 07.80 | through_pass | A7 | A2 | (75,76) → (82,93) | 1.0 | Pass into A2's path along the touchline lane. Arrives 8.8 s. |
| 08.80 | receive | A2 | — | (82,93) → (82,93) | 0.0 | A2 receives on the run. New ball holder: A2. |
| 08.90 | carry | A2 | — | (82,93) → (88,90) | 1.2 | A2 carries toward the byline. |
| 08.90 | recover | D3 | — | (79,77) → (85,86) | 1.6 | D3 turns and chases. Late. |
| 09.00 | near_post_run | A9 | — | (81.5,50) → (92,55) | 2.0 | A9 attacks the near post. At the cross (10.2 s) A9 x~87.8 is behind the ball (x=88) -> onside. |
| 09.00 | track | D4 | — | (83,44) → (92,52) | 2.0 | D4 tracks A9 goal-side. |
| 10.20 | cross_ground | A2 | A9 | (88,90) → (92.5,55.5) | 1.1 | Low cross toward near post. Freeze at 11.3 s BEFORE any outcome. |
| 11.30 | freeze_frame | None | — | — | 2.7 | Hold the frame 11.3-14.0 s. No goal shown: the lesson is the space, not the finish. |

**Marcas visuales / overlays:**
- run_line_dashed_green (A2 path, 06.20–14.00) · ES: **—**
- follow_arrow_orange (D3 path, 06.40–08.00) · ES: **—**
- ground_zone_green_translucent → **SPACE OUTSIDE** (polygon:(74,88)(90,88)(90,99)(74,99), 07.00–14.00) · ES: **ESPACIO AFUERA**
- pass_line_solid_white (A7->A2, 07.80–08.80) · ES: **—**
- label_chip_green_check → **OVERLAP** (A2, 11.30–14.00) · ES: **DESDOBLAMIENTO EXTERIOR**
- section_chip_top_left_2 → **A · OVERLAP** (screen, 06.00–14.00) · ES: **A · POR FUERA**
- brand_chip_top_left → **PITCH IQ · OVERLAP vs UNDERLAP** (screen, 06.00–14.00) · ES: **PITCH IQ · POR FUERA vs POR DENTRO**

**VO EN:** He follows the winger inside. So the space is outside. Go around him: that's the overlap.  
**VO ES:** Lo sigue hacia adentro. Entonces el espacio está afuera. Pasa por fuera: eso es el desdoblamiento exterior.

**Transición:** rewind_effect.  **Audio/SFX:** 7.8 s pass kick; 10.2 s cross strike; 11.3 s freeze click

## S4 · Reset: same start · 14.00–16.00 s

**Objetivo:** Reset: same start.  **Cámara:** tactical_high, objetivo (74,80), FOV 56°, ease back to S2 framing.

**Estado inicial (clave):** poseedor A2; A7 (75,76); A2 (88,90); D3 (85,86); D5 (83,68); D7 (70,88); A9 (92,55); A8 (66,66); balón {'x': 92.5, 'y': 55.5, 'z_m': 0.11}

**Restauración al final del rewind:** el estado vuelve exactamente al de `restore_state_at_end` (tiempo maestro 6.0 s).

| t (s) | Evento | Actor | Destino | Desde → Hasta | Dur (s) | Notas |
|---|---|---|---|---|---|---|
| 14.00 | rewind | None | — | — | 2.0 | Reverse all motion of S3 (13.99 -> 6.0 s master time) at ~4x with rewind treatment (desaturate 40%, chevrons). Ends EXACTLY at restore_state_at_end. |

**Marcas visuales / overlays:**
- rewind_chevrons_center → **SAME START** (screen, 14.00–16.00) · ES: **MISMO INICIO**
- section_chip_top_left_2 → **RESET** (screen, 14.00–16.00) · ES: **MISMO INICIO**
- brand_chip_top_left → **PITCH IQ · OVERLAP vs UNDERLAP** (screen, 14.00–16.00) · ES: **PITCH IQ · POR FUERA vs POR DENTRO**

**VO EN:** Same start.  
**VO ES:** Mismo inicio.

**Transición:** cut.  **Audio/SFX:** 14.0 s rewind whoosh (original/licensed)

## S5 · B · Underlap: full-back pulled wide, run through the gap · 16.00–24.00 s

**Objetivo:** B · Underlap: full-back pulled wide, run through the gap.  **Cámara:** tactical_high, objetivo (74,80), FOV 56°, follow ball, 0.2 s lag; ease toward box by 19.5 s.

**Estado inicial (clave):** poseedor A7; A7 (70,84); A2 (60,88); D3 (76,85); D5 (82,62); D7 (60,79); A9 (81.5,50); A8 (66,66); balón {'x': 70.6, 'y': 84.0, 'z_m': 0.11}

| t (s) | Evento | Actor | Destino | Desde → Hasta | Dur (s) | Notas |
|---|---|---|---|---|---|---|
| 16.20 | carry_wide | A7 | — | (70,84) → (74,90) | 1.2 | A7 carries toward the touchline, inviting D3 out. |
| 16.20 | press_wide | D3 | — | (76,85) → (78,90) | 1.2 | D3 goes wide with A7. The channel between D3 and D5 opens (~19 m). |
| 16.20 | underlap_run | A2 | — | (60,88) → (83,75) | 3.2 | Diagonal run INSIDE A7, into the channel. ~8 m/s. At the pass (18.0 s) A2 is at x~72.9, behind the ball (x=74) -> onside. |
| 16.40 | track_late | D7 | — | (60,79) → (76,80) | 2.4 | D7 chases from behind; cannot catch up. |
| 17.00 | hesitate_shift | D5 | — | (82,62) → (83,68) | 1.6 | D5 hesitates between A9 and the runner; arrives late. |
| 18.00 | through_pass | A7 | A2 | (74,90) → (83,75) | 1.4 | Weighted pass into the channel. Arrives 19.4 s. |
| 18.60 | late_run_edge_of_box | A8 | — | (66,66) → (83,58) | 2.4 | A8 arrives at the edge of the box for the cutback. |
| 19.40 | receive | A2 | — | (83,75) → (83,75) | 0.0 | A2 receives in the channel. New ball holder: A2. |
| 19.50 | carry | A2 | — | (83,75) → (89,70) | 1.0 | A2 drives into the box. |
| 19.50 | close_down | D5 | — | (83,68) → (88,67) | 1.0 |  |
| 20.60 | cutback | A2 | A8 | (89,70) → (83,58) | 0.6 | Cutback. Freeze at 21.2 s BEFORE any outcome. |
| 21.20 | freeze_frame | None | — | — | 2.8 | Hold the frame 21.2-24.0 s. No goal shown. |

**Marcas visuales / overlays:**
- run_line_dashed_green (A2 path, 16.20–24.00) · ES: **—**
- follow_arrow_orange (D3 path, 16.20–17.60) · ES: **—**
- ground_zone_green_translucent → **GAP INSIDE** (polygon:(78,68)(90,68)(90,84)(78,84), 17.00–24.00) · ES: **HUECO ADENTRO**
- pass_line_solid_white (A7->A2, 18.00–19.40) · ES: **—**
- label_chip_green_check → **UNDERLAP** (A2, 21.20–24.00) · ES: **DESDOBLAMIENTO INTERIOR**
- section_chip_top_left_2 → **B · UNDERLAP** (screen, 16.00–24.00) · ES: **B · POR DENTRO**
- brand_chip_top_left → **PITCH IQ · OVERLAP vs UNDERLAP** (screen, 16.00–24.00) · ES: **PITCH IQ · POR FUERA vs POR DENTRO**

**VO EN:** Now their full-back goes wide with the winger. The gap opens inside. Run through it: that's the underlap.  
**VO ES:** Ahora su lateral sale a cerrar al extremo. Queda un hueco por dentro. Atácalo: eso es el desdoblamiento interior.

**Transición:** flash_to_freeze.  **Audio/SFX:** 18.0 s pass kick; 20.6 s cutback kick; 21.2 s freeze click

## S6 · Why: their full-back shows you the door · 24.00–29.50 s

**Objetivo:** Why: their full-back shows you the door.  **Cámara:** tactical_high, objetivo (76,84), FOV 56°, slow 6-degree orbit right.

**Estado inicial (clave):** poseedor A7; A7 (74,90); A2 (72.94,80.69); D3 (78,90); D5 (82.62,65.75); D7 (70.67,79.67); A9 (81.5,50); A8 (66,66); balón {'x': 74.6, 'y': 90.0, 'z_m': 0.11}. Freeze del tiempo maestro 18.0 s.

| t (s) | Evento | Actor | Destino | Desde → Hasta | Dur (s) | Notas |
|---|---|---|---|---|---|---|
| 24.20 | highlight | D3 | — | — | 2.0 | Ghost D3 (inside, from A) and real D3 (wide, from B) both ringed in orange. |
| 25.40 | highlight | A2 | — | — | 4.0 | Ghost green arrow OUTSIDE (A) and solid green arrow INSIDE (B). A doorway icon appears where D3 is NOT. |

**Marcas visuales / overlays:**
- ghost_label_chip → **INSIDE → GO AROUND** (ghost D3, 24.20–29.50) · ES: **ADENTRO → POR FUERA**
- label_chip_orange → **WIDE → GO THROUGH** (D3, 24.60–29.50) · ES: **AFUERA → POR DENTRO**
- door_icon_green (space not covered by D3, 25.40–29.50) · ES: **—**
- section_chip_top_left_2 → **WHY** (screen, 24.00–29.50) · ES: **POR QUÉ**
- brand_chip_top_left → **PITCH IQ · OVERLAP vs UNDERLAP** (screen, 24.00–29.50) · ES: **PITCH IQ · POR FUERA vs POR DENTRO**

**VO EN:** You don't pick the run first. Their full-back shows you the door.  
**VO ES:** No eliges el desmarque antes. Su lateral te muestra la puerta.

**Transición:** dark_dissolve_0.4s.  **Audio/SFX:** 24.0 s freeze click + ambience ducks -12 dB

## S7 · Rule card + CTA · 29.50–35.00 s

**Objetivo:** Rule card + CTA.  **Cámara:** tactical_high, objetivo (74,80), FOV 56°, static; frozen pitch blurred behind 80% dark overlay.

**Estado inicial (clave):** poseedor A7; A7 (74,90); A2 (72.94,80.69); D3 (78,90); D5 (82.62,65.75); D7 (70.67,79.67); A9 (81.5,50); A8 (66,66); balón {'x': 74.6, 'y': 90.0, 'z_m': 0.11}. Freeze del tiempo maestro 18.0 s.

**Marcas visuales / overlays:**
- title_card → **OVERLAP vs UNDERLAP** (screen, 29.60–35.00) · ES: **POR FUERA vs POR DENTRO**
- rule_line_1 → **Defender inside → go around** (screen, 30.00–35.00) · ES: **Defensor adentro → por fuera**
- rule_line_2 → **Defender wide → go through** (screen, 30.80–35.00) · ES: **Defensor afuera → por dentro**
- cta_chip → **Save this for your next game** (screen, 33.00–35.00) · ES: **Guárdalo para tu próximo partido**
- section_chip_top_left_2 → **KEY PRINCIPLE** (screen, 29.50–35.00) · ES: **PRINCIPIO CLAVE**
- brand_chip_top_left → **PITCH IQ · OVERLAP vs UNDERLAP** (screen, 29.50–35.00) · ES: **PITCH IQ · POR FUERA vs POR DENTRO**

**VO EN:** Space outside? Go around. Gap inside? Go through. Save this for your next game.  
**VO ES:** ¿Espacio afuera? Por fuera. ¿Hueco adentro? Por dentro. Guárdalo para tu próximo partido.

**Transición:** end.  **Audio/SFX:** 30.0 s soft UI tick per rule line (30.0, 30.8)

## Riesgos por escena

- **S1:** Las dos flechas fantasma no deben parecer pases: líneas discontinuas blancas, sin balón.
- **S3:** A2 debe pasar POR FUERA de A7 (y mayor que A7) y por detrás del balón en 7.8 s (fuera de juego). No mostrar gol.
- **S4:** El reinicio debe terminar en el estado exacto de S2. Si hay deriva, la comparación A/B deja de ser justa.
- **S5:** A2 debe pasar POR DENTRO de A7 (y menor que A7). El hueco entre D3 y D5 debe verse claramente (~19 m). No mostrar gol.
- **S6:** Los fantasmas de la versión A al 35% de opacidad y sin sombra, para que no se confundan con jugadores reales.
- **S7:** La tarjeta ES es más larga: revisar el ajuste de línea.
