# EP002 — Overlap vs. Underlap / Desdoblamiento exterior vs. interior · storyboard.md

One master timeline for EN and ES. Source of truth: `production.json` (this file is generated from it).

**Coordinates:** normalized 0-100; units: normalized 0-100; x: longitudinal: 0 = team A own goal line, 100 = opponent goal line (A attacks +x); y: transversal: 0 = left touchline, 100 = right touchline, as seen by team A facing +x; origin: corner of team A goal line and left touchline; conversion: x_m = x*1.05, y_m = y*0.68; penalty_area: x >= 84.29, y 20.35-79.65; z: ball height z_m; ground ball z_m = 0.11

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
 "penalty_area": "x >= 84.29, y 20.35-79.65",
 "z": "ball height z_m; ground ball z_m = 0.11"
}
```

## Teams and actors (initial position)

| ID | Team | ROLE EN | ROLE ES | x | y |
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

Teams: A = Attacking team (in possession) (#2F6BFF); D = Defending team (#FF7A1A)
Initial state: {"ball_holder": "A7", "ball_position": {"x": 70.6, "y": 84.0, "z_m": 0.11}, "positions": "players[].initial_position"}

## S1 · Hook: one runner, two possible runs · 00.00–03.00 s

**Camera:** tactical_high, target (74,80), FOV 56°, slow push-in 5%.

**Initial state (key actors):** ball holder A7; A7 (70,84); A2 (60,88); D3 (76,85); D5 (82,62); D7 (60,79); A9 (81.5,50); A8 (66,66); ball {'x': 70.6, 'y': 84.0, 'z_m': 0.11}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 00.00 | idle | A7 | — | — | 0.0 | Freeze-like idle: A7 on the ball, D3 goal-side. A2 jogging on the spot. |
| 00.40 | highlight | A2 | — | — | 2.6 | Two ghost arrows from A2: OUTSIDE A7 (to 82,93) and INSIDE A7 (to 83,75). Both pulse. |

**Overlays:**
- brand_chip_top_left (screen, 00.00–03.00) → EN: **PITCH IQ · OVERLAP vs UNDERLAP** · ES: **PITCH IQ · POR FUERA vs POR DENTRO**
- ghost_arrow_dashed_white (A2->(82,93), 00.40–03.00)
- ghost_arrow_dashed_white (A2->(83,75), 00.40–03.00)
- label_chip_question (A2, 00.80–03.00) → EN: **OUTSIDE OR INSIDE?** · ES: **¿POR FUERA O POR DENTRO?**
- section_chip_top_left_2 (screen, 00.00–03.00) → EN: **OVER OR UNDER?** · ES: **¿POR FUERA O POR DENTRO?**

**VO EN:** Outside or inside? Which run changes his choice?  
**VO ES:** ¿Por fuera o por dentro? ¿Cuál cambia su decisión?  

**Transition:** cut.  **Audio/SFX:** 0.0 s low stadium ambience bed; 2.7 s short riser 0.3 s

## S2 · Setup: winger on the ball, watch their full-back · 03.00–06.00 s

**Camera:** tactical_high, target (74,80), FOV 56°, static.

**Initial state (key actors):** ball holder A7; A7 (70,84); A2 (60,88); D3 (76,85); D5 (82,62); D7 (60,79); A9 (81.5,50); A8 (66,66); ball {'x': 70.6, 'y': 84.0, 'z_m': 0.11}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 03.00 | idle | A7 | — | — | 0.0 | A7 shields, faces D3. Ball at A7's feet. |
| 03.20 | highlight | D3 | — | — | 2.8 | Orange ring under D3. |

**Overlays:**
- label_chip_white (A7, 03.00–06.00) → EN: **YOUR WINGER** · ES: **TU EXTREMO**
- label_chip_white (A2, 03.00–06.00) → EN: **YOUR FULL-BACK** · ES: **TU LATERAL**
- label_chip_orange_ring (D3, 03.60–06.00) → EN: **THEIR FULL-BACK** · ES: **SU LATERAL**
- section_chip_top_left_2 (screen, 03.00–06.00) → EN: **THE SETUP** · ES: **EL PUNTO DE PARTIDA**
- brand_chip_top_left (screen, 03.00–06.00) → EN: **PITCH IQ · OVERLAP vs UNDERLAP** · ES: **PITCH IQ · POR FUERA vs POR DENTRO**

**VO EN:** Your winger has the ball. Watch their full-back.  
**VO ES:** Balón para tu extremo. Mira a su lateral.  

**Transition:** cut.  **Audio/SFX:** —

## S3 · A · Overlap: full-back drawn inside, run around · 06.00–14.00 s

**Camera:** tactical_high, target (74,80), FOV 56°, follow ball, 0.2 s lag; ease to frame box edge by 10.0 s.

**Initial state (key actors):** ball holder A7; A7 (70,84); A2 (60,88); D3 (76,85); D5 (82,62); D7 (60,79); A9 (81.5,50); A8 (66,66); ball {'x': 70.6, 'y': 84.0, 'z_m': 0.11}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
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

**Overlays:**
- run_line_dashed_green (A2 path, 06.20–14.00)
- follow_arrow_orange (D3 path, 06.40–08.00)
- ground_zone_green_translucent (polygon:(74,88)(90,88)(90,99)(74,99), 07.00–14.00) → EN: **SPACE OUTSIDE** · ES: **ESPACIO AFUERA**
- pass_line_solid_white (A7->A2, 07.80–08.80)
- label_chip_green_check (A2, 11.30–14.00) → EN: **OVERLAP** · ES: **DESDOBLAMIENTO EXTERIOR**
- section_chip_top_left_2 (screen, 06.00–14.00) → EN: **A · OVERLAP** · ES: **A · POR FUERA**
- brand_chip_top_left (screen, 06.00–14.00) → EN: **PITCH IQ · OVERLAP vs UNDERLAP** · ES: **PITCH IQ · POR FUERA vs POR DENTRO**

**VO EN:** He follows the winger inside. So the space is outside. Go around him: that's the overlap.  
**VO ES:** Lo sigue hacia adentro. Entonces el espacio está afuera. Pasa por fuera: eso es el desdoblamiento exterior.  

**Transition:** rewind_effect.  **Audio/SFX:** 7.8 s pass kick; 10.2 s cross strike; 11.3 s freeze click

## S4 · Reset: same start · 14.00–16.00 s

**Camera:** tactical_high, target (74,80), FOV 56°, ease back to S2 framing.

**Initial state (key actors):** ball holder A2; A7 (75,76); A2 (88,90); D3 (85,86); D5 (83,68); D7 (70,88); A9 (92,55); A8 (66,66); ball {'x': 92.5, 'y': 55.5, 'z_m': 0.11} Frozen end of version A; ball frozen near A9 at (92.5,55.5).

**Rewind restore:** ends exactly on `restore_state_at_end` (master time 6.0 s).

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 14.00 | rewind | None | — | — | 2.0 | Reverse all motion of S3 (13.99 -> 6.0 s master time) at ~4x with rewind treatment (desaturate 40%, chevrons). Ends EXACTLY at restore_state_at_end. |

**Overlays:**
- rewind_chevrons_center (screen, 14.00–16.00) → EN: **SAME START** · ES: **MISMO INICIO**
- section_chip_top_left_2 (screen, 14.00–16.00) → EN: **RESET** · ES: **MISMO INICIO**
- brand_chip_top_left (screen, 14.00–16.00) → EN: **PITCH IQ · OVERLAP vs UNDERLAP** · ES: **PITCH IQ · POR FUERA vs POR DENTRO**

**VO EN:** Same start.  
**VO ES:** Mismo inicio.  

**Transition:** cut.  **Audio/SFX:** 14.0 s rewind whoosh (original/licensed)

## S5 · B · Underlap: full-back pulled wide, run through the gap · 16.00–24.00 s

**Camera:** tactical_high, target (74,80), FOV 56°, follow ball, 0.2 s lag; ease toward box by 19.5 s.

**Initial state (key actors):** ball holder A7; A7 (70,84); A2 (60,88); D3 (76,85); D5 (82,62); D7 (60,79); A9 (81.5,50); A8 (66,66); ball {'x': 70.6, 'y': 84.0, 'z_m': 0.11}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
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

**Overlays:**
- run_line_dashed_green (A2 path, 16.20–24.00)
- follow_arrow_orange (D3 path, 16.20–17.60)
- ground_zone_green_translucent (polygon:(78,68)(90,68)(90,84)(78,84), 17.00–24.00) → EN: **GAP INSIDE** · ES: **HUECO ADENTRO**
- pass_line_solid_white (A7->A2, 18.00–19.40)
- label_chip_green_check (A2, 21.20–24.00) → EN: **UNDERLAP** · ES: **DESDOBLAMIENTO INTERIOR**
- section_chip_top_left_2 (screen, 16.00–24.00) → EN: **B · UNDERLAP** · ES: **B · POR DENTRO**
- brand_chip_top_left (screen, 16.00–24.00) → EN: **PITCH IQ · OVERLAP vs UNDERLAP** · ES: **PITCH IQ · POR FUERA vs POR DENTRO**

**VO EN:** Now their full-back goes wide with the winger. The gap opens inside. Run through it: that's the underlap.  
**VO ES:** Ahora su lateral sale a cerrar al extremo. Queda un hueco por dentro. Atácalo: eso es el desdoblamiento interior.  

**Transition:** flash_to_freeze.  **Audio/SFX:** 18.0 s pass kick; 20.6 s cutback kick; 21.2 s freeze click

## S6 · Why: their full-back shows you the door · 24.00–29.50 s

**Camera:** tactical_high, target (76,84), FOV 56°, slow 6-degree orbit right.

**Initial state (key actors):** ball holder A7; A7 (74,90); A2 (72.94,80.69); D3 (78,90); D5 (82.62,65.75); D7 (70.67,79.67); A9 (81.5,50); A8 (66,66); ball {'x': 74.6, 'y': 90.0, 'z_m': 0.11}. Freeze of master time 18.0 s. Static freeze of version B at the pass instant. Version A positions of A7, D3, A2 shown as 35% opacity ghosts.

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 24.20 | highlight | D3 | — | — | 2.0 | Ghost D3 (inside, from A) and real D3 (wide, from B) both ringed in orange. |
| 25.40 | highlight | A2 | — | — | 4.0 | Ghost green arrow OUTSIDE (A) and solid green arrow INSIDE (B). A doorway icon appears where D3 is NOT. |

**Overlays:**
- ghost_label_chip (ghost D3, 24.20–29.50) → EN: **INSIDE → GO AROUND** · ES: **ADENTRO → POR FUERA**
- label_chip_orange (D3, 24.60–29.50) → EN: **WIDE → GO THROUGH** · ES: **AFUERA → POR DENTRO**
- door_icon_green (space not covered by D3, 25.40–29.50)
- section_chip_top_left_2 (screen, 24.00–29.50) → EN: **WHY** · ES: **POR QUÉ**
- brand_chip_top_left (screen, 24.00–29.50) → EN: **PITCH IQ · OVERLAP vs UNDERLAP** · ES: **PITCH IQ · POR FUERA vs POR DENTRO**

**VO EN:** You don't pick the run first. Their full-back shows you the door.  
**VO ES:** No eliges el desmarque antes. Su lateral te muestra la puerta.  

**Transition:** dark_dissolve_0.4s.  **Audio/SFX:** 24.0 s freeze click + ambience ducks -12 dB

## S7 · Rule card + CTA · 29.50–35.00 s

**Camera:** tactical_high, target (74,80), FOV 56°, static; frozen pitch blurred behind 80% dark overlay.

**Initial state (key actors):** ball holder A7; A7 (74,90); A2 (72.94,80.69); D3 (78,90); D5 (82.62,65.75); D7 (70.67,79.67); A9 (81.5,50); A8 (66,66); ball {'x': 74.6, 'y': 90.0, 'z_m': 0.11}. Freeze of master time 18.0 s.

**Overlays:**
- title_card (screen, 29.60–35.00) → EN: **OVERLAP vs UNDERLAP** · ES: **POR FUERA vs POR DENTRO**
- rule_line_1 (screen, 30.00–35.00) → EN: **Defender inside → go around** · ES: **Defensor adentro → por fuera**
- rule_line_2 (screen, 30.80–35.00) → EN: **Defender wide → go through** · ES: **Defensor afuera → por dentro**
- cta_chip (screen, 33.00–35.00) → EN: **Which lane would you choose here?** · ES: **¿Qué espacio elegirías aquí?**
- section_chip_top_left_2 (screen, 29.50–35.00) → EN: **KEY PRINCIPLE** · ES: **PRINCIPIO CLAVE**
- brand_chip_top_left (screen, 29.50–35.00) → EN: **PITCH IQ · OVERLAP vs UNDERLAP** · ES: **PITCH IQ · POR FUERA vs POR DENTRO**

**VO EN:** Space outside? Go around. Gap inside? Go through. Which lane would you choose?  
**VO ES:** ¿Espacio afuera? Por fuera. ¿Hueco adentro? Por dentro. ¿Qué espacio elegirías?  

**Transition:** end.  **Audio/SFX:** 30.0 s soft UI tick per rule line (30.0, 30.8)

## Risks per scene

- **S1:** Las dos flechas fantasma no deben parecer pases: líneas discontinuas blancas, sin balón.
- **S3:** A2 debe pasar POR FUERA de A7 (y mayor que A7) y por detrás del balón en 7.8 s (fuera de juego). No mostrar gol.
- **S4:** El reinicio debe terminar en el estado exacto de S2. Si hay deriva, la comparación A/B deja de ser justa.
- **S5:** A2 debe pasar POR DENTRO de A7 (y menor que A7). El hueco entre D3 y D5 debe verse claramente (~19 m). No mostrar gol.
- **S6:** Los fantasmas de la versión A al 35% de opacidad y sin sombra, para que no se confundan con jugadores reales.
- **S7:** La tarjeta ES es más larga: revisar el ajuste de línea.
