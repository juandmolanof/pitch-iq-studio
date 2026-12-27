# EP026 — Open Ball? Drop. / ¿Balón descubierto? Retrocede. · storyboard.md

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
| A8 | A | Their midfielder (ON THE BALL, head up) | Su volante (CON BALÓN, cabeza arriba) | 55 | 50 |
| A9 | A | Their striker | Su delantero | 71 | 45 |
| A11 | A | Their winger | Su extremo | 70 | 22 |
| D4 | D | Our centre-back | Nuestro central | 74 | 42 |
| D5 | D | Our centre-back | Nuestro central | 74 | 58 |
| D2 | D | Our right-back | Nuestro lateral derecho | 74 | 80 |
| D3 | D | Our left-back | Nuestro lateral izquierdo | 74 | 20 |
| D6 | D | Our midfielder (too far to press) | Nuestro volante (lejos para presionar) | 64 | 58 |

Teams: A = Attacking team (in possession) (#2F6BFF); D = Defending team (#FF7A1A)
Initial state: {"ball_holder": "A8", "ball_position": {"x": 55.6, "y": 50, "z_m": 0.11}, "positions": "players[].initial_position"}

## S1 · Hook: all beaten · 00.00–03.50 s

**Camera:** tactical_high, target (72,50), FOV 58°, OPEN TIGHT: frame 0-1.2 s close-up on the key duel (players fill ~35-40% of frame height, ball visible), then pull out to the tactical framing by 2.0 s; then slow push-in 5%.

**Initial state (key actors):** ball holder A8; A8 (55,50); A9 (71,45); D4 (74,42); D5 (74,58); ball {'x': 55.6, 'y': 50, 'z_m': 0.11}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 00.20 | highlight | D4 | — | — | 3.3 |  |

**Overlays:**
- hook_headline_xl (screen, 00.00–02.50) → EN: **OPEN BALL?
drop** · ES: **¿DESCUBIERTO?
atrás**
- line_band_orange (D3-D4-D5-D2, 00.60–03.50) → EN: **YOUR LINE** · ES: **TU LÍNEA**
- section_chip_top_left_2 (screen, 00.00–03.50) → EN: **WHY?** · ES: **¿POR QUÉ?**
- brand_chip_top_left (screen, 00.00–03.50) → EN: **PITCH IQ · BACK LINE** · ES: **PITCH IQ · LÍNEA DEFENSIVA**

**VO EN:** Your back line steps up. One pass, and they're all beaten.  
**VO ES:** Tu defensa sube. Un pase y quedan todos superados.  

**Transition:** cut.  **Audio/SFX:** 0.0 s low stadium ambience bed; 3.2 s short riser 0.3 s

## S2 · Setup: open ball · 03.50–07.50 s

**Camera:** tactical_high, target (72,50), FOV 58°, static.

**Initial state (key actors):** ball holder A8; A8 (55,50); A9 (71,45); D4 (74,42); D5 (74,58); ball {'x': 55, 'y': 50, 'z_m': 0.11}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 03.80 | highlight | A8 | — | — | 3.5 |  |

**Overlays:**
- label_chip_white (A8, 03.80–07.50) → EN: **HEAD UP** · ES: **CABEZA ARRIBA**
- label_chip_orange (D6, 04.50–07.50) → EN: **NO PRESSURE** · ES: **SIN PRESIÓN**
- section_chip_top_left_2 (screen, 03.50–07.50) → EN: **THE SETUP** · ES: **EL PUNTO DE PARTIDA**
- brand_chip_top_left (screen, 03.50–07.50) → EN: **PITCH IQ · BACK LINE** · ES: **PITCH IQ · LÍNEA DEFENSIVA**

**VO EN:** Their midfielder has time and his head up. That's an open ball.  
**VO ES:** Su volante tiene tiempo y la cabeza arriba. Balón descubierto.  

**Transition:** cut.  **Audio/SFX:** —

## S3 · A · Step up anyway · 07.50–14.50 s

**Camera:** tactical_high, target (72,50), FOV 58°, static.

**Initial state (key actors):** ball holder A8; A8 (55,50); A9 (71,45); D4 (74,42); D5 (74,58); ball {'x': 55, 'y': 50, 'z_m': 0.11}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 07.50 | step_up | D4 | — | (74,42) → (72,42) | 0.8 |  |
| 07.50 | step_up | D5 | — | (74,58) → (72,58) | 0.8 |  |
| 07.50 | step_up | D2 | — | (74,80) → (72,80) | 0.8 |  |
| 07.50 | step_up | D3 | — | (74,20) → (72,20) | 0.8 |  |
| 08.30 | run_in_behind | A9 | — | (71,45) → (86,44) | 1.8 | Level at the pass: onside. |
| 08.30 | through_pass | A8 | — | (55,50) → (88,44) | 1.2 |  |
| 08.50 | turn_and_chase | D4 | — | (72,42) → (81,43) | 1.6 |  |
| 10.10 | freeze_frame | None | — | — | 4.4 | Freeze with A9 ahead of D4, no shot. |

**Overlays:**
- pass_arc_white (A8->(88,44), 08.30–09.50)
- red_x_icon_and_ring (D4, 10.10–14.50) → EN: **BALL IN BEHIND** · ES: **BALÓN A LA ESPALDA**
- section_chip_top_left_2 (screen, 07.50–14.50) → EN: **A · STEP UP** · ES: **A · SUBIR**
- brand_chip_top_left (screen, 07.50–14.50) → EN: **PITCH IQ · BACK LINE** · ES: **PITCH IQ · LÍNEA DEFENSIVA**

**VO EN:** Your line steps up anyway. One ball over the top, and the striker is through.  
**VO ES:** Tu línea sube igual. Un balón a la espalda y el delantero se va solo.  

**Transition:** rewind_effect.  **Audio/SFX:** 8.3 s long pass; 10.1 s freeze click + short negative tone

## S4 · Reset: same start · 14.50–16.50 s

**Camera:** tactical_high, target (72,50), FOV 58°, ease back to the setup framing.

**Initial state (key actors):** ball holder None; A8 (55,50); A9 (86,44); D4 (81,43); D5 (72,58); ball {'x': 88, 'y': 44, 'z_m': 0.11}

**Rewind restore:** ends exactly on `restore_state_at_end` (master time 0.0 s).

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 14.50 | rewind | None | — | — | 2.0 | Reverse the previous motion at ~4x with rewind treatment (desaturate 40%, chevrons) and end EXACTLY on restore_state_at_end (state at master time 0.0 s). |

**Overlays:**
- rewind_chevrons_center (screen, 14.50–16.50) → EN: **SAME START** · ES: **MISMO INICIO**
- section_chip_top_left_2 (screen, 14.50–16.50) → EN: **RESET** · ES: **MISMO INICIO**
- brand_chip_top_left (screen, 14.50–16.50) → EN: **PITCH IQ · BACK LINE** · ES: **PITCH IQ · LÍNEA DEFENSIVA**

**VO EN:** Same start.  
**VO ES:** Mismo inicio.  

**Transition:** cut.  **Audio/SFX:** 14.5 s rewind whoosh (original/licensed)

## S5 · B · Drop · 16.50–24.00 s

**Camera:** tactical_high, target (72,50), FOV 58°, static.

**Initial state (key actors):** ball holder A8; A8 (55,50); A9 (71,45); D4 (74,42); D5 (74,58); ball {'x': 55.6, 'y': 50, 'z_m': 0.11}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 16.50 | drop | D4 | — | (74,42) → (80,42) | 1.2 |  |
| 16.50 | drop | D5 | — | (74,58) → (80,58) | 1.2 |  |
| 16.50 | drop | D2 | — | (74,80) → (80,80) | 1.2 |  |
| 16.50 | drop | D3 | — | (74,20) → (80,20) | 1.2 |  |
| 16.70 | hold_on_line | A9 | — | (71,45) → (76,45) | 1.0 |  |
| 17.90 | chase | A9 | — | (76,45) → (81,46) | 1.2 |  |
| 17.90 | through_pass | A8 | D4 | (55,50) → (84.0,44.0) | 1.2 | Ball over the top, cut out by D4. |
| 18.10 | collect | D4 | — | (80,42) → (84,44) | 1.0 |  |
| 19.20 | freeze_frame | None | — | — | 4.8 | Freeze as D4 collects first. |

**Overlays:**
- ground_zone_red_shrinking (x 80-95, 16.50–24.00) → EN: **SPACE BEHIND** · ES: **ESPACIO A LA ESPALDA**
- label_chip_green_check (D4, 19.20–24.00) → EN: **FIRST TO IT** · ES: **LLEGA PRIMERO**
- section_chip_top_left_2 (screen, 16.50–24.00) → EN: **B · DROP** · ES: **B · RETROCEDER**
- brand_chip_top_left (screen, 16.50–24.00) → EN: **PITCH IQ · BACK LINE** · ES: **PITCH IQ · LÍNEA DEFENSIVA**

**VO EN:** Now the line drops a few metres as soon as his head comes up. The space behind is gone.  
**VO ES:** Ahora la línea retrocede unos metros en cuanto levanta la cabeza. El espacio a la espalda desaparece.  

**Transition:** flash_to_freeze.  **Audio/SFX:** 17.9 s long pass; 19.2 s freeze click

## S6 · Why: read the ball · 24.00–30.00 s

**Camera:** tactical_high, target (72,50), FOV 58°, slow 6-degree orbit.

**Initial state (key actors):** ball holder A8; A8 (55,50); A9 (76,45); D4 (80,42); D5 (80,58); ball {'x': 55, 'y': 50, 'z_m': 0.11}. Freeze of master time 17.7 s.

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 24.20 | highlight | A8 | — | — | 5.5 |  |

**Overlays:**
- two_rule_panel (screen, 24.20–30.00) → EN: **OPEN → DROP · CLOSED → STEP UP** · ES: **DESCUBIERTO → ATRÁS · TAPADO → ARRIBA**
- section_chip_top_left_2 (screen, 24.00–30.00) → EN: **THE RULE** · ES: **LA REGLA**
- brand_chip_top_left (screen, 24.00–30.00) → EN: **PITCH IQ · BACK LINE** · ES: **PITCH IQ · LÍNEA DEFENSIVA**

**VO EN:** Open ball: drop. Closed ball: step up. Read the ball, not the striker.  
**VO ES:** Balón descubierto: atrás. Balón tapado: arriba. Lee el balón, no al delantero.  

**Transition:** dark_dissolve_0.4s.  **Audio/SFX:** 24.0 s freeze click + ambience ducks -12 dB

## S7 · Rule card + CTA · 30.00–38.50 s

**Camera:** tactical_high, target (72,50), FOV 58°, static; frozen pitch blurred behind 80% dark overlay.

**Initial state (key actors):** ball holder D4; A8 (55,50); A9 (81,46); D4 (84,44); D5 (80,58); ball {'x': 84, 'y': 44, 'z_m': 0.11}. Freeze of master time 24.0 s.

**Overlays:**
- title_card (screen, 30.10–38.50) → EN: **READ THE BALL** · ES: **LEE EL BALÓN**
- rule_line_1 (screen, 30.50–38.50) → EN: **Open ball: drop** · ES: **Descubierto: atrás**
- rule_line_2 (screen, 31.30–38.50) → EN: **Closed ball: step up** · ES: **Tapado: arriba**
- cta_chip (screen, 32.80–35.00) → EN: **Open ball or closed ball: what's your call?** · ES: **¿Balón descubierto o tapado: qué haces?**
- follow_cta_card (screen, 35.00–38.50) → EN: **FOLLOW · NEW PLAY MON · WED · FRI** · ES: **SÍGUENOS · JUGADA NUEVA LUN · MIÉ · VIE**
- section_chip_top_left_2 (screen, 30.00–38.50) → EN: **KEY PRINCIPLE** · ES: **PRINCIPIO CLAVE**
- brand_chip_top_left (screen, 30.00–38.50) → EN: **PITCH IQ · BACK LINE** · ES: **PITCH IQ · LÍNEA DEFENSIVA**

**VO EN:** Open ball, drop. Closed ball, step up. What's your call? Follow for a new play every Monday, Wednesday and Friday.  
**VO ES:** Descubierto, atrás. Tapado, arriba. ¿Qué haces tú? Síguenos: una jugada nueva cada lunes, miércoles y viernes.  

**Transition:** end.  **Audio/SFX:** 30.5 s soft UI tick per rule line

## Risks per scene

- **S4:** Must end in the exact S2 state.
