# EP032 — Attack the Near Post / Ataca el primer palo · storyboard.md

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
| A7 | A | Right winger (ON THE BALL, at the byline) | Extremo derecho (CON BALÓN, en la línea de fondo) | 94 | 88 |
| A9 | A | Striker | Delantero | 87 | 48 |
| A10 | A | Attacking midfielder | Mediapunta | 80 | 40 |
| D4 | D | Centre-back | Central | 90 | 52 |
| D5 | D | Centre-back | Central | 91 | 42 |
| D2 | D | Full-back | Lateral | 92 | 82 |
| D1 | D | Goalkeeper | Arquero | 99 | 51 |

Teams: A = Attacking team (in possession) (#2F6BFF); D = Defending team (#FF7A1A)
Initial state: {"ball_holder": "A7", "ball_position": {"x": 94.6, "y": 87.5, "z_m": 0.11}, "positions": "players[].initial_position"}

## S1 · Hook: nobody gets there · 00.00–03.50 s

**Camera:** tactical_high, target (92,55), FOV 52°, OPEN TIGHT: frame 0-1.2 s close-up on the key duel (players fill ~35-40% of frame height, ball visible), then pull out to the tactical framing by 2.0 s; then slow push-in 5%.

**Initial state (key actors):** ball holder A7; A9 (87,48); A7 (94,88); D4 (90,52); ball {'x': 94.6, 'y': 87.5, 'z_m': 0.11}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 00.20 | highlight | A9 | — | — | 3.3 |  |

**Overlays:**
- hook_headline_xl (screen, 00.00–02.50) → EN: **DON'T WAIT
attack the near post** · ES: **NO ESPERES
ataca el primer palo**
- label_chip_question (A9, 00.60–03.50) → EN: **?** · ES: **?**
- section_chip_top_left_2 (screen, 00.00–03.50) → EN: **WHOSE FAULT?** · ES: **¿DE QUIÉN?**
- brand_chip_top_left (screen, 00.00–03.50) → EN: **PITCH IQ · NEAR POST** · ES: **PITCH IQ · PRIMER PALO**

**VO EN:** Great cross. Nobody gets there. Whose fault?  
**VO ES:** Gran centro. Nadie llega. ¿De quién es la culpa?  

**Transition:** cut.  **Audio/SFX:** 0.0 s low stadium ambience bed; 3.2 s short riser 0.3 s

## S2 · Setup: byline · 03.50–07.00 s

**Camera:** tactical_high, target (92,55), FOV 52°, static.

**Initial state (key actors):** ball holder A7; A9 (87,48); A7 (94,88); D4 (90,52); ball {'x': 94, 'y': 88, 'z_m': 0.11}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 03.80 | highlight | A7 | — | — | 3.0 |  |

**Overlays:**
- ground_zone_neutral (polygon:(94,52)(100,52)(100,60)(94,60), 04.10–07.00) → EN: **NEAR POST** · ES: **PRIMER PALO**
- section_chip_top_left_2 (screen, 03.50–07.00) → EN: **THE SETUP** · ES: **EL PUNTO DE PARTIDA**
- brand_chip_top_left (screen, 03.50–07.00) → EN: **PITCH IQ · NEAR POST** · ES: **PITCH IQ · PRIMER PALO**

**VO EN:** Your winger reaches the byline. Watch the near post.  
**VO ES:** Tu extremo llega al fondo. Mira el primer palo.  

**Transition:** cut.  **Audio/SFX:** —

## S3 · A · Waits · 07.00–13.50 s

**Camera:** tactical_high, target (92,55), FOV 52°, static.

**Initial state (key actors):** ball holder A7; A9 (87,48); A7 (94,88); D4 (90,52); ball {'x': 94, 'y': 88, 'z_m': 0.11}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 07.00 | wait | A9 | — | (87,48) → (88,49) | 0.6 |  |
| 07.60 | step_across | D4 | — | (90,52) → (93,57) | 0.6 |  |
| 07.80 | cross_ground | A7 | D4 | (94,88) → (93,57) | 0.7 |  |
| 08.50 | clearance | D4 | — | (93,57) → (75,75) | 0.8 |  |
| 08.70 | freeze_frame | None | — | — | 4.8 | Freeze on the clearance. |

**Overlays:**
- pass_line_solid_white (A7->D4, 07.80–08.50)
- red_x_icon_and_ring (D4, 08.70–13.50) → EN: **CLEARED** · ES: **DESPEJADO**
- section_chip_top_left_2 (screen, 07.00–13.50) → EN: **A · WAITS** · ES: **A · ESPERA**
- brand_chip_top_left (screen, 07.00–13.50) → EN: **PITCH IQ · NEAR POST** · ES: **PITCH IQ · PRIMER PALO**

**VO EN:** He waits on the spot. The defender steps across in front of him and clears it.  
**VO ES:** Espera en el punto penal. El defensor se cruza por delante y despeja.  

**Transition:** rewind_effect.  **Audio/SFX:** 7.8 s cross; 8.5 s clearance; 8.7 s freeze click + short negative tone

## S4 · Reset: same start · 13.50–15.50 s

**Camera:** tactical_high, target (92,55), FOV 52°, ease back to the setup framing.

**Initial state (key actors):** ball holder None; A9 (88,49); A7 (94,88); D4 (93,57); ball {'x': 75, 'y': 75, 'z_m': 0.11}

**Rewind restore:** ends exactly on `restore_state_at_end` (master time 0.0 s).

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 13.50 | rewind | None | — | — | 2.0 | Reverse the previous motion at ~4x with rewind treatment (desaturate 40%, chevrons) and end EXACTLY on restore_state_at_end (state at master time 0.0 s). |

**Overlays:**
- rewind_chevrons_center (screen, 13.50–15.50) → EN: **SAME START** · ES: **MISMO INICIO**
- section_chip_top_left_2 (screen, 13.50–15.50) → EN: **RESET** · ES: **MISMO INICIO**
- brand_chip_top_left (screen, 13.50–15.50) → EN: **PITCH IQ · NEAR POST** · ES: **PITCH IQ · PRIMER PALO**

**VO EN:** Same start.  
**VO ES:** Mismo inicio.  

**Transition:** cut.  **Audio/SFX:** 13.5 s rewind whoosh (original/licensed)

## S5 · B · Attacks the near post · 15.50–23.50 s

**Camera:** tactical_high, target (92,55), FOV 52°, static.

**Initial state (key actors):** ball holder A7; A9 (87,48); A7 (94,88); D4 (90,52); ball {'x': 94.6, 'y': 87.5, 'z_m': 0.11}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 15.50 | fake_far_post | A9 | — | (87,48) → (88,42) | 0.6 |  |
| 16.10 | near_post_dart | A9 | — | (88,42) → (95,56) | 1.4 |  |
| 16.30 | react_late | D4 | — | (90,52) → (92,53) | 0.8 |  |
| 16.90 | cross_ground | A7 | A9 | (94,88) → (95,56) | 0.7 |  |
| 17.60 | freeze_frame | None | — | — | 5.9 | Freeze at the contact, no goal or save. |

**Overlays:**
- run_line_dashed_blue (A9 feint, 15.50–16.10)
- run_line_dashed_green (A9 dart, 16.10–17.50)
- pass_line_solid_white (A7->A9, 16.90–17.60)
- label_chip_green_check (A9, 17.60–23.50) → EN: **FIRST TO IT** · ES: **LLEGA PRIMERO**
- section_chip_top_left_2 (screen, 15.50–23.50) → EN: **B · NEAR POST** · ES: **B · PRIMER PALO**
- brand_chip_top_left (screen, 15.50–23.50) → EN: **PITCH IQ · NEAR POST** · ES: **PITCH IQ · PRIMER PALO**

**VO EN:** Now he feints to the far post, then darts to the near post as the winger lifts his head. First to the ball.  
**VO ES:** Ahora amaga al segundo palo y entra al primero cuando el extremo levanta la cabeza. Llega primero.  

**Transition:** flash_to_freeze.  **Audio/SFX:** 16.9 s cross; 17.6 s freeze click

## S6 · Why: in front of him · 23.50–29.50 s

**Camera:** tactical_high, target (92,55), FOV 52°, slow 6-degree orbit.

**Initial state (key actors):** ball holder None; A9 (95,56); A7 (94,88); D4 (92,53); ball {'x': 94.86, 'y': 60.57, 'z_m': 0.11}. Freeze of master time 17.5 s.

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 23.70 | highlight | A9 | — | — | 5.5 |  |

**Overlays:**
- label_chip_white (A9, 23.70–29.50) → EN: **IN FRONT** · ES: **POR DELANTE**
- section_chip_top_left_2 (screen, 23.50–29.50) → EN: **WHY** · ES: **POR QUÉ**
- brand_chip_top_left (screen, 23.50–29.50) → EN: **PITCH IQ · NEAR POST** · ES: **PITCH IQ · PRIMER PALO**

**VO EN:** Get in front of the defender and he can't clear it. Waiting gives him the ball.  
**VO ES:** Si te pones por delante del defensor, no puede despejar. Esperar le regala el balón.  

**Transition:** dark_dissolve_0.4s.  **Audio/SFX:** 23.5 s freeze click + ambience ducks -12 dB

## S7 · Rule card + CTA · 29.50–38.00 s

**Camera:** tactical_high, target (92,55), FOV 52°, static; frozen pitch blurred behind 80% dark overlay.

**Initial state (key actors):** ball holder A9; A9 (95,56); A7 (94,88); D4 (92,53); ball {'x': 95, 'y': 56, 'z_m': 0.11}. Freeze of master time 23.5 s.

**Overlays:**
- title_card (screen, 29.60–38.00) → EN: **NEAR POST** · ES: **PRIMER PALO**
- rule_line_1 (screen, 30.00–38.00) → EN: **Feint far, then go near** · ES: **Amaga al segundo, entra al primero**
- rule_line_2 (screen, 30.80–38.00) → EN: **Get in front of the defender** · ES: **Ponte por delante del defensor**
- cta_chip (screen, 32.30–34.50) → EN: **Near post or far post: where do you go?** · ES: **¿Primer o segundo palo: adónde vas?**
- follow_cta_card (screen, 34.50–38.00) → EN: **FOLLOW · NEW PLAY MON · WED · FRI** · ES: **SÍGUENOS · JUGADA NUEVA LUN · MIÉ · VIE**
- section_chip_top_left_2 (screen, 29.50–38.00) → EN: **KEY PRINCIPLE** · ES: **PRINCIPIO CLAVE**
- brand_chip_top_left (screen, 29.50–38.00) → EN: **PITCH IQ · NEAR POST** · ES: **PITCH IQ · PRIMER PALO**

**VO EN:** Don't wait for the cross, attack the near post. Where do you go? Follow for a new play every Monday, Wednesday and Friday.  
**VO ES:** No esperes el centro, ataca el primer palo. ¿Adónde vas? Síguenos: una jugada nueva cada lunes, miércoles y viernes.  

**Transition:** end.  **Audio/SFX:** 30.0 s soft UI tick per rule line

## Risks per scene

- **S4:** Must end in the exact S2 state.
