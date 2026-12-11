# EP001 — Third-Man Run / El tercer hombre · storyboard.md

Línea temporal maestra única para EN y ES. Fuente de verdad: `production.json` (este documento se genera a partir de él). Coordenadas normalizadas 0–100: x longitudinal (0 = arco propio de A, 100 = arco rival), y transversal (0 = banda izquierda, 100 = banda derecha mirando hacia donde ataca A). Cancha de 105×68 m: x_m = x·1.05, y_m = y·0.68.

## Equipos y jugadores (posición inicial)

| ID | Equipo | Rol EN | Rol ES | x | y |
|---|---|---|---|---|---|
| A1 | A | Goalkeeper | Arquero | 6 | 50 |
| A2 | A | Left-back | Lateral izquierdo | 48 | 10 |
| A4 | A | Centre-back (on the ball, passer 1) | Central (con balón, pasador 1) | 36 | 42 |
| A5 | A | Centre-back | Central | 34 | 62 |
| A3 | A | Right-back | Lateral derecho | 50 | 90 |
| A6 | A | Holding midfielder | Mediocampista de contención | 42 | 52 |
| A10 | A | Left central midfielder | Mediocampista interior izquierdo | 55 | 32 |
| A8 | A | Right central midfielder (THE THIRD MAN) | Mediocampista interior derecho (EL TERCER HOMBRE) | 48 | 60 |
| A7 | A | Left winger | Extremo izquierdo | 70 | 12 |
| A9 | A | Striker (layoff player 2) | Delantero centro (descarga, jugador 2) | 64 | 48 |
| A11 | A | Right winger | Extremo derecho | 70 | 88 |
| D1 | D | Goalkeeper | Arquero | 98 | 50 |
| D2 | D | Full-back (their right, our left side of screen) | Lateral | 72 | 14 |
| D4 | D | Centre-back | Central | 71 | 30 |
| D5 | D | Centre-back marking A9 | Central que marca a A9 | 68 | 46 |
| D3 | D | Centre-back | Central | 70 | 64 |
| D12 | D | Full-back | Lateral | 72 | 86 |
| D7 | D | Wide midfielder | Volante externo | 54 | 20 |
| D8 | D | Central midfielder | Mediocampista central | 54 | 36 |
| D6 | D | Central midfielder marking A8 (ball-watcher) | Mediocampista que marca a A8 (mira el balón) | 51 | 57 |
| D11 | D | Wide midfielder | Volante externo | 55 | 80 |
| D9 | D | Forward | Delantero | 44 | 34 |
| D10 | D | Forward | Delantero | 46 | 52 |

Colores: A #2F6BFF (azul), D #FF7A1A (naranja). Balón inicial: {'holder': 'A4', 'position': {'x': 36.6, 'y': 42.6, 'z_m': 0.11}}

## S1 · Hook: the pass that looks open · 00.00–03.00 s

**Objetivo:** Hook: the pass that looks open.  **Cámara:** tactical_high, objetivo (46,52), FOV 58°, slow push-in 6% over the scene.

**Estado inicial (clave):** poseedor A4; A4 (36,42); A8 (48,60); A9 (64,48); D5 (68,46); D6 (51,57); D3 (70,64); D1 (98,50)

| t (s) | Evento | Actor | Destino | Desde → Hasta | Dur (s) | Notas |
|---|---|---|---|---|---|---|
| 00.00 | idle_scan | A4 | — | — | 0.0 | A4 on the ball, head up, body open to the right. Small touch to (36.5,42.5) at 0.8 s. |
| 00.00 | jog | A8 | — | (48,60) → (48,60) | 3.0 | A8 stands still, calls for the ball (arm raise at 1.2 s). |
| 00.00 | shadow_mark | D6 | — | (51,57) → (51,57) | 3.0 | D6 stays goal-side and slightly ball-side of A8, inside the A4->A8 lane. Body half-open to ball. |
| 00.80 | dribble_touch | A4 | — | (36,42) → (36.5,42.5) | 0.4 | Ball stays at A4's feet. |

**Marcas visuales / overlays:**
- pass_line_dashed_white (A4->A8, 00.30–03.00) · ES: **—**
- label_chip_question → **OPEN?** (A8, 00.60–03.00) · ES: **¿LIBRE?**
- brand_chip_top_left → **PITCH IQ · THIRD-MAN RUN** (screen, 00.00–03.00) · ES: **PITCH IQ · EL TERCER HOMBRE**
- section_chip_top_left_2 → **THE MISTAKE** (screen, 00.00–03.00) · ES: **EL ERROR**

**VO EN:** That pass looks open. It isn't.  
**VO ES:** Ese pase parece libre. No lo está.

**Transición:** cut.  **Audio/SFX:** 0.0 s low stadium ambience bed starts; 2.7 s short tension riser (0.3 s)

## S2 · Error: direct pass intercepted · 03.00–08.00 s

**Objetivo:** Error: direct pass intercepted.  **Cámara:** tactical_high, objetivo (46,55), FOV 58°, follow ball, 0.15 s lag.

**Estado inicial (clave):** poseedor A4; A4 (36.5,42.5); A8 (48,60); A9 (64,48); D5 (68,46); D6 (51,57); D3 (70,64); D1 (98,50); balón {'x': 37.1, 'y': 43.0, 'z_m': 0.11}

| t (s) | Evento | Actor | Destino | Desde → Hasta | Dur (s) | Notas |
|---|---|---|---|---|---|---|
| 04.00 | pass_ground | A4 | A8 | (37.1,43.0) → (48,60) | 0.9 | Intended target A8. Ball never arrives: intercepted at 4.8 s at (46,57). |
| 04.00 | step_to_intercept | D6 | — | (51,57) → (46,57) | 0.8 | D6 reads the pass, steps across the lane. |
| 04.80 | interception | D6 | A4 | (46,57) → (46,57) | 0.0 | Ball stops at D6's feet. New ball holder: D6. Playback 0.5x from 4.6 to 5.2 s of master time (speed ramp is visual only; master timeline unchanged). |
| 05.00 | recovery_run | A8 | — | (48,60) → (44,58) | 1.8 | A8 too late. |
| 05.00 | recovery_run | A6 | — | (42,52) → (39,52) | 1.8 |  |
| 05.20 | counter_carry | D6 | — | (46,57) → (40,55) | 1.6 | D6 carries toward A's goal (-x). Ball at D6's feet. |
| 05.20 | counter_run | D10 | — | (46,52) → (36,50) | 1.6 | D10 attacks the space. |

**Marcas visuales / overlays:**
- brand_chip_top_left → **PITCH IQ · THIRD-MAN RUN** (screen, 03.00–08.00) · ES: **PITCH IQ · EL TERCER HOMBRE**
- pass_line_solid_white (A4->(46,57), 04.00–04.80) · ES: **—**
- red_x_icon_and_ring → **INTERCEPTED** (D6, 04.80–08.00) · ES: **INTERCEPTADO**
- label_chip_red → **MARKER** (D6, 04.80–08.00) · ES: **MARCADOR**
- section_chip_top_left_2 → **THE MISTAKE** (screen, 03.00–08.00) · ES: **EL ERROR**

**VO EN:** His marker reads it, steps in, and the ball is gone.  
**VO ES:** Su marcador lo lee, se anticipa y perdiste el balón.

**Transición:** rewind_effect.  **Audio/SFX:** 4.0 s pass kick; 4.8 s interception thud + negative 'buzz' (short, not a referee whistle)

## S3 · Rewind to the decision moment · 08.00–10.50 s

**Objetivo:** Rewind to the decision moment.  **Cámara:** tactical_high, objetivo (46,52), FOV 58°, eases back to S1 framing.

**Estado inicial (clave):** poseedor D6; A4 (36.5,42.5); A8 (44,58); A9 (64,48); D5 (68,46); D6 (40,55); D3 (70,64); D1 (98,50); balón {'x': 40.6, 'y': 55.0, 'z_m': 0.11}

**Restauración al final del rewind:** idéntico al estado inicial de S2 (tiempo maestro 3.0 s).

| t (s) | Evento | Actor | Destino | Desde → Hasta | Dur (s) | Notas |
|---|---|---|---|---|---|---|
| 08.00 | rewind | None | — | — | 0.0 | Play all motion from 6.8 s back to 3.0 s in reverse at ~1.7x, with rewind visual treatment (desaturate 40%, scanlines, chevron icon). Ends at 10.5 s holding EXACTLY the restore_state. |

**Marcas visuales / overlays:**
- brand_chip_top_left → **PITCH IQ · THIRD-MAN RUN** (screen, 08.00–10.50) · ES: **PITCH IQ · EL TERCER HOMBRE**
- rewind_chevrons_center → **REWIND** (screen, 08.00–10.50) · ES: **RETROCEDAMOS**
- section_chip_top_left_2 → **REWIND** (screen, 08.00–10.50) · ES: **RETROCEDAMOS**

**VO EN:** Let's rewind.  
**VO ES:** Retrocedamos.

**Transición:** cut.  **Audio/SFX:** 8.0 s tape-rewind whoosh (original/licensed)

## S4 · Setup: striker drops, drags his centre-back · 10.50–15.50 s

**Objetivo:** Setup: striker drops, drags his centre-back.  **Cámara:** tactical_high, objetivo (56,52), FOV 58°, slow pan forward to frame A4, A9, A8, D5, D6 and the gap.

**Estado inicial (clave):** poseedor A4; A4 (36.5,42.5); A8 (48,60); A9 (64,48); D5 (68,46); D6 (51,57); D3 (70,64); D1 (98,50); balón {'x': 37.1, 'y': 43.0, 'z_m': 0.11}

| t (s) | Evento | Actor | Destino | Desde → Hasta | Dur (s) | Notas |
|---|---|---|---|---|---|---|
| 10.60 | check_short | A9 | — | (64,48) → (57.5,47) | 1.4 | A9 drops toward the ball, back to goal, showing for feet. |
| 10.60 | body_orientation | D6 | — | (51,57) → (51,57) | 4.9 | D6 turns hips and head toward the ball (A4). He keeps A8 in peripheral vision only. |
| 10.70 | follow_tight | D5 | — | (68,46) → (61,46.5) | 1.5 | D5 follows A9 out of the back line. This opens the gap behind. |
| 12.50 | feint | A8 | — | (48,60) → (47.5,60.5) | 0.6 | A8 takes a small step back toward own goal to sell 'I want it short'. Returns to (48,60) by 13.6 s. |
| 13.10 | feint_return | A8 | — | (47.5,60.5) → (48,60) | 0.5 |  |

**Marcas visuales / overlays:**
- brand_chip_top_left → **PITCH IQ · THIRD-MAN RUN** (screen, 10.50–15.50) · ES: **PITCH IQ · EL TERCER HOMBRE**
- label_chip_white → **STRIKER** (A9, 10.60–15.50) · ES: **DELANTERO**
- label_chip_orange → **THEIR CENTRE-BACK** (D5, 11.00–15.50) · ES: **SU CENTRAL**
- ground_zone_green_translucent → **SPACE** (polygon:(62,50)(70,50)(70,62)(62,62), 12.20–15.50) · ES: **ESPACIO**
- follow_arrow_orange (D5 path, 12.00–15.50) · ES: **—**
- section_chip_top_left_2 → **THE FIX** (screen, 10.50–15.50) · ES: **LA SOLUCIÓN**

**VO EN:** Same moment. This time, the striker drops short and drags his centre-back with him.  
**VO ES:** Mismo momento. Ahora el delantero baja a recibir y arrastra a su central.

**Transición:** cut.  **Audio/SFX:** —

## S5 · Execution: into feet, one-touch layoff, third man arrives · 15.50–19.00 s

**Objetivo:** Execution: into feet, one-touch layoff, third man arrives.  **Cámara:** tactical_high, objetivo (58,53), FOV 58°, follow ball, 0.15 s lag; optional 0.6x speed ramp 16.4-17.7 s (visual only).

**Estado inicial (clave):** poseedor A4; A4 (36.5,42.5); A8 (48,60); A9 (57.5,47); D5 (61,46.5); D6 (51,57); D3 (70,64); D1 (98,50); balón {'x': 37.1, 'y': 43.0, 'z_m': 0.11}

| t (s) | Evento | Actor | Destino | Desde → Hasta | Dur (s) | Notas |
|---|---|---|---|---|---|---|
| 15.50 | pass_ground | A4 | A9 | (37.1,43.0) → (57.0,47.0) | 1.1 | Pass 1, firm into A9's feet. Arrives 16.6 s. |
| 15.50 | third_man_run | A8 | — | (48,60) → (63.5,57.2) | 2.1 | Starts as A4 strikes the ball. Curved path behind D6's back: via (55,60.5). Arrives 17.6 s. ~7.8 m/s. |
| 16.65 | layoff_one_touch | A9 | A8 | (57.0,47.0) → (63.8,57.2) | 0.9 | Pass 2: first-time 'set' into A8's path. At this instant A8 is at ~(56.5,60.4), level with/behind the ball (x=57) -> onside. |
| 16.70 | late_turn | D5 | — | (61,46.5) → (62,47.5) | 0.8 | D5 tight on A9's back; cannot turn in time. |
| 17.20 | late_turn_chase | D6 | — | (51,57) → (57,58.5) | 1.6 | D6 only reacts after the layoff. Too late. |
| 17.30 | step_up | D3 | — | (70,64) → (72,59) | 1.7 | D3 shifts across to cover. |
| 17.30 | shift | D4 | — | (71,30) → (73,40) | 1.7 |  |
| 17.60 | receive_facing_goal | A8 | — | (63.5,57.2) → (63.8,57.2) | 0.0 | A8 receives on the move, open body, facing +x. New ball holder: A8. |
| 17.60 | carry | A8 | — | (63.8,57.2) → (70,56) | 1.4 | Carry forward. |

**Marcas visuales / overlays:**
- brand_chip_top_left → **PITCH IQ · THIRD-MAN RUN** (screen, 15.50–19.00) · ES: **PITCH IQ · EL TERCER HOMBRE**
- ground_zone_green_translucent → **SPACE** (polygon:(62,50)(70,50)(70,62)(62,62), 15.50–19.00) · ES: **ESPACIO**
- number_badge → **1** (A4, 15.50–19.00) · ES: **1**
- number_badge → **2** (A9, 16.60–19.00) · ES: **2**
- number_badge_green_with_label → **3 THIRD MAN** (A8, 15.60–19.00) · ES: **3 TERCER HOMBRE**
- run_line_dashed_green (A8 path, 15.50–19.00) · ES: **—**
- pass_line_solid_white (A4->A9, 15.50–16.60) · ES: **—**
- pass_line_solid_green (A9->A8, 16.65–17.60) · ES: **—**
- section_chip_top_left_2 → **THE FIX** (screen, 15.50–19.00) · ES: **LA SOLUCIÓN**

**VO EN:** Pass into his feet. One touch, into the runner.  
**VO ES:** Pase al pie. Descarga de primera para el que llega.

**Transición:** continuous.  **Audio/SFX:** 15.5 s pass kick; 16.65 s one-touch kick (lighter); 17.6 s first touch + crowd rise

## S6 · Finish: third man attacks the space · 19.00–23.50 s

**Objetivo:** Finish: third man attacks the space.  **Cámara:** tactical_high, objetivo (82,52), FOV 58°, follow A8, ease to box framing by 20.0 s.

**Estado inicial (clave):** poseedor A8; A4 (36.5,42.5); A8 (70,56); A9 (57.5,47); D5 (62,47.5); D6 (57,58.5); D3 (72,59); D1 (98,50); balón {'x': 70.7, 'y': 55.9, 'z_m': 0.11}

| t (s) | Evento | Actor | Destino | Desde → Hasta | Dur (s) | Notas |
|---|---|---|---|---|---|---|
| 19.00 | carry | A8 | — | (70,56) → (79,53.6) | 1.2 | Fast carry toward the D-box edge. |
| 19.00 | close_down | D3 | — | (72,59) → (80.5,56) | 1.2 | D3 closes, arrives late. |
| 19.00 | spin_run | A9 | — | (57.5,47) → (72,44) | 1.8 | A9 spins and runs as support option. |
| 19.00 | recovery | D5 | — | (62,47.5) → (74,45) | 1.8 |  |
| 20.30 | shot_ground | A8 | — | (79.5,53.6) → (100,46.5) | 0.7 | Low shot to far post side (goal y range 44.6-55.4). Arrives 21.0 s. |
| 20.40 | dive | D1 | — | (98,50) → (98.5,47.6) | 0.5 | Full stretch, does not reach. |
| 21.00 | goal | A8 | — | (100,46.5) → (100,46.5) | 0.3 | Ball crosses the goal line at (100,46.5) and settles in the net (visual only, behind the line). Hold wide shot until 23.5 s. Goal is illustrative of the advantage created, not a guaranteed outcome. |

**Marcas visuales / overlays:**
- brand_chip_top_left → **PITCH IQ · THIRD-MAN RUN** (screen, 19.00–23.50) · ES: **PITCH IQ · EL TERCER HOMBRE**
- label_chip_green → **FACING GOAL** (A8, 19.00–20.80) · ES: **DE FRENTE AL ARCO**
- section_chip_top_left_2 → **THE FIX** (screen, 19.00–23.50) · ES: **LA SOLUCIÓN**

**VO EN:** The third man arrives facing goal, in space nobody was guarding.  
**VO ES:** El tercer hombre recibe de frente, en un espacio que nadie cuidaba.

**Transición:** flash_to_freeze.  **Audio/SFX:** 20.3 s shot strike; 21.0 s net ripple + crowd swell (original/licensed)

## S7 · Why it worked: freeze at the layoff · 23.50–29.00 s

**Objetivo:** Why it worked: freeze at the layoff.  **Cámara:** tactical_high, objetivo (55,54), FOV 58°, slow 8-degree orbit to the right around target over the scene.

**Estado inicial (clave):** poseedor A9; A4 (36.5,42.5); A8 (56.5,60.4); A9 (57.0,47.0); D5 (61.2,46.7); D6 (51,57); D3 (70,64); D1 (98,50); balón {'x': 57.0, 'y': 47.0, 'z_m': 0.11}. Freeze del tiempo maestro 16.65 s.

| t (s) | Evento | Actor | Destino | Desde → Hasta | Dur (s) | Notas |
|---|---|---|---|---|---|---|
| 23.60 | highlight | D6 | — | — | 0.0 | Vision cone from D6 pointing at the ball (A9), red-orange, 50 deg. |
| 24.80 | highlight | A8 | — | — | 0.0 | Replay A8's run path as a glowing green line drawn behind D6's back. |
| 26.20 | highlight | A4 | — | — | 0.0 | Draw triangle A4-A9-A8 in white, 3 numbered badges pulse in order 1,2,3. |

**Marcas visuales / overlays:**
- brand_chip_top_left → **PITCH IQ · THIRD-MAN RUN** (screen, 23.50–29.00) · ES: **PITCH IQ · EL TERCER HOMBRE**
- vision_cone → **WATCHING THE BALL** (D6, 23.60–29.00) · ES: **MIRANDO EL BALÓN**
- run_line_glow_green → **BLIND SIDE** (A8 path, 24.80–29.00) · ES: **A SU ESPALDA**
- triangle_white (A4,A9,A8, 26.20–29.00) · ES: **—**
- section_chip_top_left_2 → **WHY IT WORKS** (screen, 23.50–29.00) · ES: **POR QUÉ FUNCIONA**

**VO EN:** His marker was watching the ball. The run happened behind him.  
**VO ES:** Su marcador miraba el balón. La carrera pasó a su espalda.

**Transición:** dark_dissolve_0.4s.  **Audio/SFX:** 23.5 s freeze 'click' + ambience ducks -12 dB

## S8 · Rule card + CTA · 29.00–35.00 s

**Objetivo:** Rule card + CTA.  **Cámara:** tactical_high, objetivo (55,54), FOV 58°, static, frozen pitch blurred behind dark overlay (80%).

**Estado inicial (clave):** poseedor A9; A4 (36.5,42.5); A8 (56.5,60.4); A9 (57.0,47.0); D5 (61.2,46.7); D6 (51,57); D3 (70,64); D1 (98,50); balón {'x': 57.0, 'y': 47.0, 'z_m': 0.11}. Freeze del tiempo maestro 16.65 s.

**Marcas visuales / overlays:**
- brand_chip_top_left → **PITCH IQ · THIRD-MAN RUN** (screen, 29.00–35.00) · ES: **PITCH IQ · EL TERCER HOMBRE**
- title_card → **THE THIRD-MAN RUN** (screen, 29.20–35.00) · ES: **EL TERCER HOMBRE**
- rule_line_1 → **1  Pass into feet** (screen, 29.80–35.00) · ES: **1  Pase al pie**
- rule_line_2 → **2  One-touch layoff** (screen, 30.20–35.00) · ES: **2  Descarga de primera**
- rule_line_3 → **3  Run on the blind side** (screen, 30.60–35.00) · ES: **3  Desmarque a la espalda**
- cta_chip → **Follow for more** (screen, 33.00–35.00) · ES: **Síguenos para más**
- section_chip_top_left_2 → **KEY PRINCIPLE** (screen, 29.00–35.00) · ES: **PRINCIPIO CLAVE**

**VO EN:** Can't reach him directly? Reach him through someone. That's the third-man run.  
**VO ES:** ¿No le llega el pase directo? Encuéntralo a través de otro. Eso es el tercer hombre.

**Transición:** end.  **Audio/SFX:** 29.2 s soft UI 'tick' per rule line (3 ticks at 29.8, 30.2, 30.6)

## Riesgos por escena

- **S1:** Que el chip '¿LIBRE?' tape a A8: colócalo 40 px por encima de la cabeza.
- **S2:** Que la intercepción parezca 'teletransporte': D6 debe moverse antes de que llegue el balón (arranca en 4.0 s). La rampa 0.5x es solo visual.
- **S3:** El rewind debe terminar en el estado exacto. Cualquier deriva de posición rompe la comparación A/B.
- **S4:** Que no se vea el hueco: la zona verde debe quedar entre D4 y D3, detrás de D5.
- **S5:** Eventos muy seguidos (15.5–17.6 s): verificar que A8 nunca pase por delante de D6 (curva por detrás, vía (55,60.5)). Fuera de juego: A8 a la altura o detrás del balón en 16.65 s.
- **S6:** No sugerir un gol garantizado: la narración no menciona el gol.
- **S7:** El freeze debe ser del instante 16.65 s (descarga), no del gol.
- **S8:** Textos sin mezcla de idiomas; la tarjeta ES es más larga, así que revisar el ajuste de línea.
