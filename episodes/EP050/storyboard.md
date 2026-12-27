# EP050 — Nobody Pressing You? Carry It / ¿Nadie te presiona? Conduce · storyboard.md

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
| A4 | A | Centre-back (ON THE BALL) | Central (CON BALÓN) | 30 | 40 |
| A5 | A | Centre-back | Central | 30 | 62 |
| A6 | A | Holding midfielder | Volante de contención | 40 | 54 |
| A8 | A | Central midfielder | Interior | 52 | 34 |
| D9 | D | Forward | Delantero | 48 | 52 |
| D10 | D | Midfielder on A6 | Volante sobre A6 | 44 | 56 |
| D8 | D | Midfielder on A8 | Volante sobre A8 | 56 | 38 |

Teams: A = Attacking team (in possession) (#2F6BFF); D = Defending team (#FF7A1A)
Initial state: {"ball_holder": "A4", "ball_position": {"x": 30.6, "y": 40, "z_m": 0.11}, "positions": "players[].initial_position"}

## S1 · Hook: sideways · 00.00–03.50 s

**Camera:** tactical_high, target (42,44), FOV 56°, OPEN TIGHT: frame 0-1.2 s close-up on the key duel (players fill ~35-40% of frame height, ball visible), then pull out to the tactical framing by 2.0 s; then slow push-in 5%.

**Initial state (key actors):** ball holder A4; A4 (30,40); D8 (56,38); A8 (52,34); ball {'x': 30.6, 'y': 40, 'z_m': 0.11}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 00.20 | highlight | A4 | — | — | 3.3 |  |

**Overlays:**
- hook_headline_xl (screen, 00.00–02.50) → EN: **NO PRESSURE?
carry it** · ES: **¿SIN PRESIÓN?
conduce**
- ground_zone_neutral (polygon:(32,30)(46,30)(46,46)(32,46), 00.60–03.50) → EN: **SPACE** · ES: **ESPACIO**
- section_chip_top_left_2 (screen, 00.00–03.50) → EN: **WHY?** · ES: **¿POR QUÉ?**
- brand_chip_top_left (screen, 00.00–03.50) → EN: **PITCH IQ · CARRY** · ES: **PITCH IQ · CONDUCCIÓN**

**VO EN:** Space in front, no pressure. And he passes sideways.  
**VO ES:** Espacio adelante, sin presión. Y la pasa al costado.  

**Transition:** cut.  **Audio/SFX:** 0.0 s low stadium ambience bed; 3.2 s short riser 0.3 s

## S2 · Setup: free ball · 03.50–07.00 s

**Camera:** tactical_high, target (42,44), FOV 56°, static.

**Initial state (key actors):** ball holder A4; A4 (30,40); D8 (56,38); A8 (52,34); ball {'x': 30, 'y': 40, 'z_m': 0.11}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 03.80 | highlight | A4 | — | — | 3.0 |  |

**Overlays:**
- label_chip_white (A4, 03.90–07.00) → EN: **NO PRESSURE** · ES: **SIN PRESIÓN**
- section_chip_top_left_2 (screen, 03.50–07.00) → EN: **THE SETUP** · ES: **EL PUNTO DE PARTIDA**
- brand_chip_top_left (screen, 03.50–07.00) → EN: **PITCH IQ · CARRY** · ES: **PITCH IQ · CONDUCCIÓN**

**VO EN:** Nobody is pressing him. There's space ahead.  
**VO ES:** Nadie lo presiona. Hay espacio adelante.  

**Transition:** cut.  **Audio/SFX:** —

## S3 · A · Pass sideways · 07.00–13.50 s

**Camera:** tactical_high, target (42,44), FOV 56°, static.

**Initial state (key actors):** ball holder A4; A4 (30,40); D8 (56,38); A8 (52,34); ball {'x': 30, 'y': 40, 'z_m': 0.11}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 07.60 | shift_and_press | D9 | — | (48,52) → (38,58) | 1.4 |  |
| 07.60 | pass_ground | A4 | A5 | (30,40) → (30,62) | 0.8 |  |
| 09.00 | freeze_frame | None | — | — | 4.5 | A5 pressed, no progress. |

**Overlays:**
- pass_line_solid_white (A4->A5, 07.60–08.40)
- red_x_icon_and_ring (A5, 09.00–13.50) → EN: **NOTHING GAINED** · ES: **NADA GANADO**
- section_chip_top_left_2 (screen, 07.00–13.50) → EN: **A · SIDEWAYS** · ES: **A · AL COSTADO**
- brand_chip_top_left (screen, 07.00–13.50) → EN: **PITCH IQ · CARRY** · ES: **PITCH IQ · CONDUCCIÓN**

**VO EN:** He passes it sideways straight away. Nothing gained, and their forward just shifts across.  
**VO ES:** La pasa al costado enseguida. No gana nada, y su delantero solo se acomoda.  

**Transition:** rewind_effect.  **Audio/SFX:** 7.6 s pass; 9.0 s freeze click + short negative tone

## S4 · Reset: same start · 13.50–15.50 s

**Camera:** tactical_high, target (42,44), FOV 56°, ease back to the setup framing.

**Initial state (key actors):** ball holder A5; A4 (30,40); D8 (56,38); A8 (52,34); ball {'x': 30, 'y': 62, 'z_m': 0.11}

**Rewind restore:** ends exactly on `restore_state_at_end` (master time 0.0 s).

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 13.50 | rewind | None | — | — | 2.0 | Reverse the previous motion at ~4x with rewind treatment (desaturate 40%, chevrons) and end EXACTLY on restore_state_at_end (state at master time 0.0 s). |

**Overlays:**
- rewind_chevrons_center (screen, 13.50–15.50) → EN: **SAME START** · ES: **MISMO INICIO**
- section_chip_top_left_2 (screen, 13.50–15.50) → EN: **RESET** · ES: **MISMO INICIO**
- brand_chip_top_left (screen, 13.50–15.50) → EN: **PITCH IQ · CARRY** · ES: **PITCH IQ · CONDUCCIÓN**

**VO EN:** Same start.  
**VO ES:** Mismo inicio.  

**Transition:** cut.  **Audio/SFX:** 13.5 s rewind whoosh (original/licensed)

## S5 · B · Carry it · 15.50–23.50 s

**Camera:** tactical_high, target (42,44), FOV 56°, static.

**Initial state (key actors):** ball holder A4; A4 (30,40); D8 (56,38); A8 (52,34); ball {'x': 30.6, 'y': 40, 'z_m': 0.11}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 15.70 | carry_into_space | A4 | — | (30,40) → (42,38) | 1.6 |  |
| 16.00 | step_out | D8 | — | (56,38) → (48,39) | 1.2 |  |
| 16.50 | move_away | A8 | — | (52,34) → (55,30) | 0.8 |  |
| 17.40 | pass_ground | A4 | A8 | (42,38) → (55,30) | 0.6 |  |
| 18.10 | freeze_frame | None | — | — | 5.4 | A8 free, facing forward. |

**Overlays:**
- run_line_dashed_blue (A4 path, 15.70–17.30) → EN: **CARRY** · ES: **CONDUCE**
- pass_line_solid_white (A4->A8, 17.40–18.00)
- label_chip_green_check (A8, 18.10–23.50) → EN: **THE ONE HE LEFT** · ES: **EL QUE DEJÓ**
- section_chip_top_left_2 (screen, 15.50–23.50) → EN: **B · CARRY** · ES: **B · CONDUCE**
- brand_chip_top_left (screen, 15.50–23.50) → EN: **PITCH IQ · CARRY** · ES: **PITCH IQ · CONDUCCIÓN**

**VO EN:** Now he carries it into the space. A midfielder steps out to stop him, so he passes to the player that midfielder left.  
**VO ES:** Ahora conduce hacia el espacio. Un volante sale a frenarlo, y pasa al jugador que ese volante dejó.  

**Transition:** flash_to_freeze.  **Audio/SFX:** 17.4 s pass; 18.1 s freeze click

## S6 · Why: someone has to come · 23.50–29.50 s

**Camera:** tactical_high, target (42,44), FOV 56°, slow 6-degree orbit.

**Initial state (key actors):** ball holder A4; A4 (40.5,38.25); D8 (48.67,38.92); A8 (54.25,31.0); ball {'x': 40.5, 'y': 38.25, 'z_m': 0.11}. Freeze of master time 17.1 s.

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 23.70 | highlight | D8 | — | — | 5.5 |  |

**Overlays:**
- arrow_orange (D8, 23.70–29.50) → EN: **STEPS OUT** · ES: **SALE**
- label_chip_white (A8, 24.70–29.50) → EN: **FREE** · ES: **LIBRE**
- section_chip_top_left_2 (screen, 23.50–29.50) → EN: **WHY** · ES: **POR QUÉ**
- brand_chip_top_left (screen, 23.50–29.50) → EN: **PITCH IQ · CARRY** · ES: **PITCH IQ · CONDUCCIÓN**

**VO EN:** If you carry it, someone has to come. Whoever comes leaves a teammate free.  
**VO ES:** Si conduces, alguien tiene que salir. El que sale deja libre a un compañero.  

**Transition:** dark_dissolve_0.4s.  **Audio/SFX:** 23.5 s freeze click + ambience ducks -12 dB

## S7 · Rule card + CTA · 29.50–38.00 s

**Camera:** tactical_high, target (42,44), FOV 56°, static; frozen pitch blurred behind 80% dark overlay.

**Initial state (key actors):** ball holder A8; A4 (42,38); D8 (48,39); A8 (55,30); ball {'x': 55, 'y': 30, 'z_m': 0.11}. Freeze of master time 23.5 s.

**Overlays:**
- title_card (screen, 29.60–38.00) → EN: **CARRY IT** · ES: **CONDUCE**
- rule_line_1 (screen, 30.00–38.00) → EN: **No pressure? Carry it** · ES: **¿Sin presión? Conduce**
- rule_line_2 (screen, 30.80–38.00) → EN: **Pass to the one he left** · ES: **Pasa al que dejó libre**
- cta_chip (screen, 32.30–34.50) → EN: **Pass early or carry until someone comes?** · ES: **¿Pasas rápido o conduces hasta que alguien salga?**
- follow_cta_card (screen, 34.50–38.00) → EN: **FOLLOW · NEW PLAY MON · WED · FRI** · ES: **SÍGUENOS · JUGADA NUEVA LUN · MIÉ · VIE**
- section_chip_top_left_2 (screen, 29.50–38.00) → EN: **KEY PRINCIPLE** · ES: **PRINCIPIO CLAVE**
- brand_chip_top_left (screen, 29.50–38.00) → EN: **PITCH IQ · CARRY** · ES: **PITCH IQ · CONDUCCIÓN**

**VO EN:** Carry until someone comes, then pass to the one he left. Your call? Follow for a new play every Monday, Wednesday and Friday.  
**VO ES:** Conduce hasta que alguien salga y pasa al que dejó. ¿Qué haces? Síguenos: una jugada nueva cada lunes, miércoles y viernes.  

**Transition:** end.  **Audio/SFX:** 30.0 s soft UI tick per rule line

## Risks per scene

- **S4:** Must end in the exact S2 state.
