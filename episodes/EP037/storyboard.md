# EP037 — The Cutback: Pass It Back to the Spot / El pase atrás: al punto penal · storyboard.md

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
| A7 | A | Right winger (ON THE BALL, at the byline) | Extremo derecho (CON BALÓN, en la línea de fondo) | 97 | 80 |
| A9 | A | Striker | Delantero | 93 | 52 |
| A8 | A | Central midfielder (THE LATE RUNNER) | Interior (EL QUE LLEGA) | 78 | 55 |
| D4 | D | Centre-back | Central | 92 | 50 |
| D5 | D | Centre-back | Central | 92 | 60 |
| D2 | D | Full-back | Lateral | 94 | 76 |
| D1 | D | Goalkeeper | Arquero | 99 | 51 |
| D6 | D | Midfielder (tracking late) | Volante (llega tarde) | 76 | 62 |

Teams: A = Attacking team (in possession) (#2F6BFF); D = Defending team (#FF7A1A)
Initial state: {"ball_holder": "A7", "ball_position": {"x": 97.5, "y": 79.6, "z_m": 0.11}, "positions": "players[].initial_position"}

## S1 · Hook: why not cross? · 00.00–03.50 s

**Camera:** tactical_high, target (90,60), FOV 54°, OPEN TIGHT: frame 0-1.2 s close-up on the key duel (players fill ~35-40% of frame height, ball visible), then pull out to the tactical framing by 2.0 s; then slow push-in 5%.

**Initial state (key actors):** ball holder A7; A7 (97,80); A8 (78,55); D4 (92,50); ball {'x': 97.5, 'y': 79.6, 'z_m': 0.11}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 00.20 | highlight | A7 | — | — | 3.3 |  |

**Overlays:**
- hook_headline_xl (screen, 00.00–02.50) → EN: **DON'T CROSS
look back** · ES: **NO CENTRES
mira atrás**
- label_chip_question (A7, 00.60–03.50) → EN: **CROSS?** · ES: **¿CENTRO?**
- section_chip_top_left_2 (screen, 00.00–03.50) → EN: **WHY NOT?** · ES: **¿POR QUÉ NO?**
- brand_chip_top_left (screen, 00.00–03.50) → EN: **PITCH IQ · CUTBACK** · ES: **PITCH IQ · PASE ATRÁS**

**VO EN:** He reaches the byline. Why not just cross it?  
**VO ES:** Llega al fondo. ¿Por qué no centra y ya?  

**Transition:** cut.  **Audio/SFX:** 0.0 s low stadium ambience bed; 3.2 s short riser 0.3 s

## S2 · Setup: defenders running back · 03.50–07.50 s

**Camera:** tactical_high, target (90,60), FOV 54°, static.

**Initial state (key actors):** ball holder A7; A7 (97,80); A8 (78,55); D4 (92,50); ball {'x': 97, 'y': 80, 'z_m': 0.11}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 03.80 | highlight | D4 | — | — | 3.5 |  |

**Overlays:**
- arrow_orange (D4, D5, 03.90–07.50) → EN: **FACING THEIR GOAL** · ES: **MIRANDO SU ARCO**
- section_chip_top_left_2 (screen, 03.50–07.50) → EN: **THE SETUP** · ES: **EL PUNTO DE PARTIDA**
- brand_chip_top_left (screen, 03.50–07.50) → EN: **PITCH IQ · CUTBACK** · ES: **PITCH IQ · PASE ATRÁS**

**VO EN:** Defenders are running toward their own goal.  
**VO ES:** Los defensores corren hacia su propio arco.  

**Transition:** cut.  **Audio/SFX:** —

## S3 · A · High cross · 07.50–14.00 s

**Camera:** tactical_high, target (90,60), FOV 54°, static.

**Initial state (key actors):** ball holder A7; A7 (97,80); A8 (78,55); D4 (92,50); ball {'x': 97, 'y': 80, 'z_m': 0.11}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 07.70 | retreat | D4 | — | (92,50) → (95,52) | 0.8 |  |
| 07.70 | retreat | D5 | — | (92,60) → (95,60) | 0.8 |  |
| 08.10 | cross_lofted | A7 | D4 | (97,80) → (95,52) | 1.0 |  |
| 09.10 | header | D4 | — | (95,52) → (80,62) | 0.8 |  |
| 09.30 | freeze_frame | None | — | — | 4.7 | Freeze on the header clear. |

**Overlays:**
- pass_arc_white (A7->D4, 08.10–09.10)
- red_x_icon_and_ring (D4, 09.30–14.00) → EN: **CLEARED** · ES: **DESPEJADO**
- section_chip_top_left_2 (screen, 07.50–14.00) → EN: **A · CROSS** · ES: **A · CENTRO**
- brand_chip_top_left (screen, 07.50–14.00) → EN: **PITCH IQ · CUTBACK** · ES: **PITCH IQ · PASE ATRÁS**

**VO EN:** He lifts it into the crowd. The defender is facing it, and heads it away.  
**VO ES:** La levanta al montón. El defensor la ve de frente y la despeja.  

**Transition:** rewind_effect.  **Audio/SFX:** 8.1 s cross; 9.1 s header; 9.3 s freeze click + short negative tone

## S4 · Reset: same start · 14.00–16.00 s

**Camera:** tactical_high, target (90,60), FOV 54°, ease back to the setup framing.

**Initial state (key actors):** ball holder None; A7 (97,80); A8 (78,55); D4 (95,52); ball {'x': 80, 'y': 62, 'z_m': 0.11}

**Rewind restore:** ends exactly on `restore_state_at_end` (master time 0.0 s).

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 14.00 | rewind | None | — | — | 2.0 | Reverse the previous motion at ~4x with rewind treatment (desaturate 40%, chevrons) and end EXACTLY on restore_state_at_end (state at master time 0.0 s). |

**Overlays:**
- rewind_chevrons_center (screen, 14.00–16.00) → EN: **SAME START** · ES: **MISMO INICIO**
- section_chip_top_left_2 (screen, 14.00–16.00) → EN: **RESET** · ES: **MISMO INICIO**
- brand_chip_top_left (screen, 14.00–16.00) → EN: **PITCH IQ · CUTBACK** · ES: **PITCH IQ · PASE ATRÁS**

**VO EN:** Same start.  
**VO ES:** Mismo inicio.  

**Transition:** cut.  **Audio/SFX:** 14.0 s rewind whoosh (original/licensed)

## S5 · B · Cutback · 16.00–24.00 s

**Camera:** tactical_high, target (90,60), FOV 54°, static.

**Initial state (key actors):** ball holder A7; A7 (97,80); A8 (78,55); D4 (92,50); ball {'x': 97.5, 'y': 79.6, 'z_m': 0.11}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 16.00 | late_run_to_spot | A8 | — | (78,55) → (88.5,53) | 1.8 |  |
| 16.00 | attack_six_yard_box | A9 | — | (93,52) → (95,50) | 1.0 | Drags D4 deeper. |
| 16.20 | retreat | D4 | — | (92,50) → (96,52) | 1.0 |  |
| 16.20 | retreat | D5 | — | (92,60) → (96,60) | 1.0 |  |
| 17.20 | cutback | A7 | A8 | (97,80) → (88.5,53) | 0.7 |  |
| 18.00 | freeze_frame | None | — | — | 6.0 | Freeze on A8's first touch, no shot. |

**Overlays:**
- pass_line_solid_white (A7->A8, 17.20–17.90)
- ground_zone_green_translucent (polygon:(85,46)(91,46)(91,60)(85,60), 17.20–24.00) → EN: **THE ZONE** · ES: **LA ZONA**
- label_chip_green_check (A8, 18.00–24.00) → EN: **FACING GOAL** · ES: **DE FRENTE**
- section_chip_top_left_2 (screen, 16.00–24.00) → EN: **B · CUTBACK** · ES: **B · PASE ATRÁS**
- brand_chip_top_left (screen, 16.00–24.00) → EN: **PITCH IQ · CUTBACK** · ES: **PITCH IQ · PASE ATRÁS**

**VO EN:** Now he pulls it back to the spot. The late runner arrives facing goal, and nobody is with him.  
**VO ES:** Ahora tira el pase atrás al punto penal. El que llega lo hace de frente, y nadie lo marca.  

**Transition:** flash_to_freeze.  **Audio/SFX:** 17.2 s pass kick; 18.0 s freeze click

## S6 · Why: who faces which way · 24.00–30.00 s

**Camera:** tactical_high, target (90,60), FOV 54°, slow 6-degree orbit.

**Initial state (key actors):** ball holder A8; A7 (97,80); A8 (88.5,53); D4 (96,52); ball {'x': 88.5, 'y': 53, 'z_m': 0.11}. Freeze of master time 17.9 s.

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 24.20 | highlight | A8 | — | — | 5.5 |  |

**Overlays:**
- facing_arrows (A8, D4, D5, 24.20–30.00) → EN: **FACING GOAL vs FACING BACK** · ES: **DE FRENTE vs DE ESPALDAS**
- section_chip_top_left_2 (screen, 24.00–30.00) → EN: **WHY** · ES: **POR QUÉ**
- brand_chip_top_left (screen, 24.00–30.00) → EN: **PITCH IQ · CUTBACK** · ES: **PITCH IQ · PASE ATRÁS**

**VO EN:** Defenders face their own goal. Your runner faces theirs. That's the difference.  
**VO ES:** Los defensores miran su arco. Tu compañero mira el de ellos. Ahí está la diferencia.  

**Transition:** dark_dissolve_0.4s.  **Audio/SFX:** 24.0 s freeze click + ambience ducks -12 dB

## S7 · Rule card + CTA · 30.00–38.50 s

**Camera:** tactical_high, target (90,60), FOV 54°, static; frozen pitch blurred behind 80% dark overlay.

**Initial state (key actors):** ball holder A8; A7 (97,80); A8 (88.5,53); D4 (96,52); ball {'x': 88.5, 'y': 53, 'z_m': 0.11}. Freeze of master time 24.0 s.

**Overlays:**
- title_card (screen, 30.10–38.50) → EN: **THE CUTBACK** · ES: **EL PASE ATRÁS**
- rule_line_1 (screen, 30.50–38.50) → EN: **At the byline, look back** · ES: **En la línea de fondo, mira atrás**
- rule_line_2 (screen, 31.30–38.50) → EN: **Find the runner at the spot** · ES: **Busca al que llega al punto penal**
- cta_chip (screen, 32.80–35.00) → EN: **Cross or cutback: what do you choose?** · ES: **¿Centro o pase atrás: qué eliges?**
- follow_cta_card (screen, 35.00–38.50) → EN: **FOLLOW · NEW PLAY MON · WED · FRI** · ES: **SÍGUENOS · JUGADA NUEVA LUN · MIÉ · VIE**
- section_chip_top_left_2 (screen, 30.00–38.50) → EN: **KEY PRINCIPLE** · ES: **PRINCIPIO CLAVE**
- brand_chip_top_left (screen, 30.00–38.50) → EN: **PITCH IQ · CUTBACK** · ES: **PITCH IQ · PASE ATRÁS**

**VO EN:** At the byline, look back. Cross or cutback? Follow for a new play every Monday, Wednesday and Friday.  
**VO ES:** En la línea de fondo, mira atrás. ¿Centro o pase atrás? Síguenos: una jugada nueva cada lunes, miércoles y viernes.  

**Transition:** end.  **Audio/SFX:** 30.5 s soft UI tick per rule line

## Risks per scene

- **S4:** Must end in the exact S2 state.
