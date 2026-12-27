# EP051 — High Line? Your Keeper Starts High / ¿Línea alta? Tu arquero arranca adelantado · storyboard.md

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
| A8 | A | Their midfielder (ON THE BALL) | Su volante (CON BALÓN) | 45 | 50 |
| A9 | A | Their striker | Su delantero | 66 | 48 |
| D4 | D | Our centre-back (high line) | Nuestro central (línea alta) | 66 | 44 |
| D5 | D | Our centre-back (high line) | Nuestro central (línea alta) | 66 | 58 |
| D1 | D | Our goalkeeper (YOU) | Nuestro arquero (TÚ) | 99 | 50 |
| D6 | D | Our midfielder | Nuestro volante | 52 | 54 |

Teams: A = Attacking team (in possession) (#2F6BFF); D = Defending team (#FF7A1A)
Initial state: {"ball_holder": "A8", "ball_position": {"x": 45.6, "y": 50, "z_m": 0.11}, "positions": "players[].initial_position"}

## S1 · Hook: whose job? · 00.00–03.50 s

**Camera:** tactical_high, target (76,50), FOV 60°, OPEN TIGHT: frame 0-1.2 s close-up on the key duel (players fill ~35-40% of frame height, ball visible), then pull out to the tactical framing by 2.0 s; then slow push-in 5%.

**Initial state (key actors):** ball holder A8; D1 (99,50); A9 (66,48); D4 (66,44); ball {'x': 45.6, 'y': 50, 'z_m': 0.11}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 00.20 | highlight | D1 | — | — | 3.3 |  |

**Overlays:**
- hook_headline_xl (screen, 00.00–02.50) → EN: **HIGH LINE
high keeper** · ES: **LÍNEA ALTA
arquero adelantado**
- label_chip_question (D1, 00.60–03.50) → EN: **YOU?** · ES: **¿TÚ?**
- section_chip_top_left_2 (screen, 00.00–03.50) → EN: **WHOSE JOB?** · ES: **¿DE QUIÉN?**
- brand_chip_top_left (screen, 00.00–03.50) → EN: **PITCH IQ · SWEEPER KEEPER** · ES: **PITCH IQ · ARQUERO LÍBERO**

**VO EN:** One ball over the top. Whose job was it?  
**VO ES:** Un balón a la espalda y se acabó. ¿De quién era?  

**Transition:** cut.  **Audio/SFX:** 0.0 s low stadium ambience bed; 3.2 s short riser 0.3 s

## S2 · Setup: the space behind · 03.50–07.50 s

**Camera:** tactical_high, target (76,50), FOV 60°, static.

**Initial state (key actors):** ball holder A8; D1 (99,50); A9 (66,48); D4 (66,44); ball {'x': 45, 'y': 50, 'z_m': 0.11}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 03.80 | highlight | D1 | — | — | 3.5 |  |

**Overlays:**
- ground_zone_neutral (polygon:(66,30)(99,30)(99,70)(66,70), 03.80–07.50) → EN: **SPACE BEHIND** · ES: **ESPACIO A LA ESPALDA**
- section_chip_top_left_2 (screen, 03.50–07.50) → EN: **THE SETUP** · ES: **EL PUNTO DE PARTIDA**
- brand_chip_top_left (screen, 03.50–07.50) → EN: **PITCH IQ · SWEEPER KEEPER** · ES: **PITCH IQ · ARQUERO LÍBERO**

**VO EN:** Your line is high. Look at the space behind it.  
**VO ES:** Tu línea está alta. Mira el espacio a su espalda.  

**Transition:** cut.  **Audio/SFX:** —

## S3 · A · On his line · 07.50–14.00 s

**Camera:** tactical_high, target (76,50), FOV 60°, static.

**Initial state (key actors):** ball holder A8; D1 (99,50); A9 (66,48); D4 (66,44); ball {'x': 45, 'y': 50, 'z_m': 0.11}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 08.30 | run_in_behind | A9 | — | (66,48) → (82,48) | 1.8 |  |
| 08.30 | through_pass | A8 | — | (45,50) → (82,48) | 1.4 |  |
| 08.50 | turn_and_chase | D4 | — | (66,44) → (74,46) | 1.6 |  |
| 08.50 | late_start | D1 | — | (99,50) → (93,49) | 1.2 |  |
| 10.20 | freeze_frame | None | — | — | 3.8 | A9 alone, before the shot. |

**Overlays:**
- pass_arc_white (A8->(82,48), 08.30–09.70)
- red_x_icon_and_ring (A9, 10.20–14.00) → EN: **ALONE** · ES: **SOLO**
- section_chip_top_left_2 (screen, 07.50–14.00) → EN: **A · ON THE LINE** · ES: **A · EN LA LÍNEA**
- brand_chip_top_left (screen, 07.50–14.00) → EN: **PITCH IQ · SWEEPER KEEPER** · ES: **PITCH IQ · ARQUERO LÍBERO**

**VO EN:** The keeper stays on his line. Ball over the top, and the striker is alone.  
**VO ES:** El arquero se queda en su línea. Balón a la espalda, y el delantero queda solo.  

**Transition:** rewind_effect.  **Audio/SFX:** 8.3 s long pass; 10.2 s freeze click + short negative tone

## S4 · Reset: same start · 14.00–16.00 s

**Camera:** tactical_high, target (76,50), FOV 60°, ease back to the setup framing.

**Initial state (key actors):** ball holder None; D1 (93,49); A9 (82,48); D4 (74,46); ball {'x': 82, 'y': 48, 'z_m': 0.11}

**Rewind restore:** ends exactly on `restore_state_at_end` (master time 0.0 s).

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 14.00 | rewind | None | — | — | 2.0 | Reverse the previous motion at ~4x with rewind treatment (desaturate 40%, chevrons) and end EXACTLY on restore_state_at_end (state at master time 0.0 s). |

**Overlays:**
- rewind_chevrons_center (screen, 14.00–16.00) → EN: **SAME START** · ES: **MISMO INICIO**
- section_chip_top_left_2 (screen, 14.00–16.00) → EN: **RESET** · ES: **MISMO INICIO**
- brand_chip_top_left (screen, 14.00–16.00) → EN: **PITCH IQ · SWEEPER KEEPER** · ES: **PITCH IQ · ARQUERO LÍBERO**

**VO EN:** Same start.  
**VO ES:** Mismo inicio.  

**Transition:** cut.  **Audio/SFX:** 14.0 s rewind whoosh (original/licensed)

## S5 · B · Starts high · 16.00–24.00 s

**Camera:** tactical_high, target (76,50), FOV 60°, static.

**Initial state (key actors):** ball holder A8; D1 (99,50); A9 (66,48); D4 (66,44); ball {'x': 45.6, 'y': 50, 'z_m': 0.11}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 16.00 | step_up_with_line | D1 | — | (99,50) → (86,50) | 1.6 |  |
| 16.80 | run_in_behind | A9 | — | (66,48) → (77,48) | 1.6 |  |
| 16.80 | through_pass | A8 | D1 | (45,50) → (81.56,48.22) | 1.6 |  |
| 17.60 | sweep | D1 | — | (86,50) → (81,48) | 0.9 |  |
| 18.50 | clearance | D1 | — | (81,48) → (62,85) | 1.1 |  |
| 18.70 | freeze_frame | None | — | — | 5.3 | D1 clears with his feet outside the box. |

**Overlays:**
- arrow_orange (D1, 16.00–17.60) → EN: **STEP UP** · ES: **ADELÁNTATE**
- pass_arc_white (A8->D1, 16.80–18.40)
- label_chip_green_check (D1, 18.70–24.00) → EN: **FIRST TO IT** · ES: **LLEGA PRIMERO**
- section_chip_top_left_2 (screen, 16.00–24.00) → EN: **B · START HIGH** · ES: **B · ADELANTADO**
- brand_chip_top_left (screen, 16.00–24.00) → EN: **PITCH IQ · SWEEPER KEEPER** · ES: **PITCH IQ · ARQUERO LÍBERO**

**VO EN:** Now the keeper starts high, near the edge of his box. He reads it early and clears it first, with his feet.  
**VO ES:** Ahora el arquero arranca alto, cerca del borde del área. Lo lee pronto y despeja primero, con el pie.  

**Transition:** flash_to_freeze.  **Audio/SFX:** 16.8 s long pass; 18.5 s clearance; 18.7 s freeze click

## S6 · Why: own the space · 24.00–30.00 s

**Camera:** tactical_high, target (76,50), FOV 60°, slow 6-degree orbit.

**Initial state (key actors):** ball holder None; D1 (92.5,50.0); A9 (66,48); D4 (66,44); ball {'x': 45.0, 'y': 50.0, 'z_m': 0.11}. Freeze of master time 16.8 s.

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 24.20 | highlight | D1 | — | — | 5.5 |  |

**Overlays:**
- ground_zone_green_translucent (polygon:(66,30)(90,30)(90,70)(66,70), 24.20–30.00) → EN: **HIS SPACE** · ES: **SU ESPACIO**
- section_chip_top_left_2 (screen, 24.00–30.00) → EN: **WHY** · ES: **POR QUÉ**
- brand_chip_top_left (screen, 24.00–30.00) → EN: **PITCH IQ · SWEEPER KEEPER** · ES: **PITCH IQ · ARQUERO LÍBERO**

**VO EN:** A high line needs a high keeper. Someone has to own the space behind it.  
**VO ES:** Una línea alta necesita un arquero adelantado. Alguien tiene que ser dueño de ese espacio.  

**Transition:** dark_dissolve_0.4s.  **Audio/SFX:** 24.0 s freeze click + ambience ducks -12 dB

## S7 · Rule card + CTA · 30.00–38.50 s

**Camera:** tactical_high, target (76,50), FOV 60°, static; frozen pitch blurred behind 80% dark overlay.

**Initial state (key actors):** ball holder None; D1 (81,48); A9 (77,48); D4 (66,44); ball {'x': 62, 'y': 85, 'z_m': 0.11}. Freeze of master time 24.0 s.

**Overlays:**
- title_card (screen, 30.10–38.50) → EN: **SWEEPER KEEPER** · ES: **ARQUERO LÍBERO**
- rule_line_1 (screen, 30.50–38.50) → EN: **Line goes up, you go up** · ES: **Sube la línea, subes tú**
- rule_line_2 (screen, 31.30–38.50) → EN: **Read it early, get there first** · ES: **Léelo pronto, llega primero**
- cta_chip (screen, 32.80–35.00) → EN: **Goalkeepers: on your line or off it?** · ES: **Arqueros: ¿en la línea o adelantados?**
- follow_cta_card (screen, 35.00–38.50) → EN: **FOLLOW · NEW PLAY MON · WED · FRI** · ES: **SÍGUENOS · JUGADA NUEVA LUN · MIÉ · VIE**
- section_chip_top_left_2 (screen, 30.00–38.50) → EN: **KEY PRINCIPLE** · ES: **PRINCIPIO CLAVE**
- brand_chip_top_left (screen, 30.00–38.50) → EN: **PITCH IQ · SWEEPER KEEPER** · ES: **PITCH IQ · ARQUERO LÍBERO**

**VO EN:** A high line needs a high keeper. On your line or off it? Follow for a new play every Monday, Wednesday and Friday.  
**VO ES:** Línea alta, arquero adelantado. ¿En la línea o afuera? Síguenos: una jugada nueva cada lunes, miércoles y viernes.  

**Transition:** end.  **Audio/SFX:** 30.5 s soft UI tick per rule line

## Risks per scene

- **S4:** Must end in the exact S2 state.
