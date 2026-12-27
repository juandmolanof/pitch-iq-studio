# EP044 — Get Out of His Shadow: Support Angles / Sal de su sombra: ángulos de apoyo · storyboard.md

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
| A6 | A | Holding midfielder (ON THE BALL) | Volante de contención (CON BALÓN) | 40 | 50 |
| A8 | A | Central midfielder (THE SUPPORT) | Interior (EL APOYO) | 55 | 50 |
| A4 | A | Centre-back | Central | 30 | 36 |
| A10 | A | Attacking midfielder | Mediapunta | 66 | 40 |
| D9 | D | Pressing forward | Delantero que presiona | 46 | 50 |
| D8 | D | Midfielder | Volante | 60 | 64 |
| D6 | D | Midfielder | Volante | 62 | 42 |

Teams: A = Attacking team (in possession) (#2F6BFF); D = Defending team (#FF7A1A)
Initial state: {"ball_holder": "A6", "ball_position": {"x": 40.6, "y": 50, "z_m": 0.11}, "positions": "players[].initial_position"}

## S1 · Hook: open but no ball · 00.00–03.50 s

**Camera:** tactical_high, target (50,50), FOV 50°, OPEN TIGHT: frame 0-1.2 s close-up on the key duel (players fill ~35-40% of frame height, ball visible), then pull out to the tactical framing by 2.0 s; then slow push-in 5%.

**Initial state (key actors):** ball holder A6; A6 (40,50); A8 (55,50); D9 (46,50); ball {'x': 40.6, 'y': 50, 'z_m': 0.11}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 00.20 | highlight | A8 | — | — | 3.3 |  |

**Overlays:**
- hook_headline_xl (screen, 00.00–02.50) → EN: **OPEN?
not in his shadow** · ES: **¿SOLO?
no en su sombra**
- label_chip_question (A8, 00.60–03.50) → EN: **OPEN?** · ES: **¿SOLO?**
- section_chip_top_left_2 (screen, 00.00–03.50) → EN: **WHY?** · ES: **¿POR QUÉ?**
- brand_chip_top_left (screen, 00.00–03.50) → EN: **PITCH IQ · SUPPORT ANGLES** · ES: **PITCH IQ · APOYOS**

**VO EN:** He's open. So why can't he get the ball?  
**VO ES:** Está solo. ¿Por qué no le llega el balón?  

**Transition:** cut.  **Audio/SFX:** 0.0 s low stadium ambience bed; 3.2 s short riser 0.3 s

## S2 · Setup: the shadow · 03.50–07.50 s

**Camera:** tactical_high, target (50,50), FOV 50°, static.

**Initial state (key actors):** ball holder A6; A6 (40,50); A8 (55,50); D9 (46,50); ball {'x': 40, 'y': 50, 'z_m': 0.11}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 03.80 | highlight | D9 | — | — | 3.5 |  |

**Overlays:**
- cover_shadow_cone (D9 -> +x, 03.80–07.50) → EN: **SHADOW** · ES: **SOMBRA**
- section_chip_top_left_2 (screen, 03.50–07.50) → EN: **THE SETUP** · ES: **EL PUNTO DE PARTIDA**
- brand_chip_top_left (screen, 03.50–07.50) → EN: **PITCH IQ · SUPPORT ANGLES** · ES: **PITCH IQ · APOYOS**

**VO EN:** He's standing right behind the defender. In his shadow.  
**VO ES:** Está justo detrás del defensor. En su sombra.  

**Transition:** cut.  **Audio/SFX:** —

## S3 · A · In the shadow · 07.50–14.00 s

**Camera:** tactical_high, target (50,50), FOV 50°, static.

**Initial state (key actors):** ball holder A6; A6 (40,50); A8 (55,50); D9 (46,50); ball {'x': 40, 'y': 50, 'z_m': 0.11}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 07.70 | press | D9 | — | (46,50) → (44,50) | 0.4 |  |
| 08.10 | pass_ground | A6 | D9 | (40,50) → (44,50) | 0.3 | Blocked by D9. |
| 08.50 | freeze_frame | None | — | — | 5.5 | Interception. |

**Overlays:**
- cover_shadow_cone (D9 -> +x, 07.50–14.00)
- red_x_icon_and_ring (D9, 08.50–14.00) → EN: **BLOCKED** · ES: **TAPADO**
- section_chip_top_left_2 (screen, 07.50–14.00) → EN: **A · SHADOW** · ES: **A · SOMBRA**
- brand_chip_top_left (screen, 07.50–14.00) → EN: **PITCH IQ · SUPPORT ANGLES** · ES: **PITCH IQ · APOYOS**

**VO EN:** He asks for it from there. The defender's body is in the way, and the pass is cut out.  
**VO ES:** La pide desde ahí. El cuerpo del defensor tapa el pase, y se lo cortan.  

**Transition:** rewind_effect.  **Audio/SFX:** 8.1 s pass + block thud; 8.5 s freeze click + short negative tone

## S4 · Reset: same start · 14.00–16.00 s

**Camera:** tactical_high, target (50,50), FOV 50°, ease back to the setup framing.

**Initial state (key actors):** ball holder D9; A6 (40,50); A8 (55,50); D9 (44,50); ball {'x': 44, 'y': 50, 'z_m': 0.11}

**Rewind restore:** ends exactly on `restore_state_at_end` (master time 0.0 s).

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 14.00 | rewind | None | — | — | 2.0 | Reverse the previous motion at ~4x with rewind treatment (desaturate 40%, chevrons) and end EXACTLY on restore_state_at_end (state at master time 0.0 s). |

**Overlays:**
- rewind_chevrons_center (screen, 14.00–16.00) → EN: **SAME START** · ES: **MISMO INICIO**
- section_chip_top_left_2 (screen, 14.00–16.00) → EN: **RESET** · ES: **MISMO INICIO**
- brand_chip_top_left (screen, 14.00–16.00) → EN: **PITCH IQ · SUPPORT ANGLES** · ES: **PITCH IQ · APOYOS**

**VO EN:** Same start.  
**VO ES:** Mismo inicio.  

**Transition:** cut.  **Audio/SFX:** 14.0 s rewind whoosh (original/licensed)

## S5 · B · Two steps out · 16.00–23.50 s

**Camera:** tactical_high, target (50,50), FOV 50°, static.

**Initial state (key actors):** ball holder A6; A6 (40,50); A8 (55,50); D9 (46,50); ball {'x': 40.6, 'y': 50, 'z_m': 0.11}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 16.00 | step_out_of_shadow | A8 | — | (55,50) → (54,60) | 0.9 |  |
| 16.20 | press | D9 | — | (46,50) → (44,50) | 0.4 |  |
| 17.00 | pass_ground | A6 | A8 | (40,50) → (54,60) | 0.7 |  |
| 17.80 | freeze_frame | None | — | — | 5.7 | A8 receives facing forward. |

**Overlays:**
- cover_shadow_cone (D9 -> +x, 16.00–23.50)
- pass_line_solid_white (A6->A8, 17.00–17.70)
- triangle_lines_green (A4-A6-A8, 17.80–23.50) → EN: **TRIANGLE** · ES: **TRIÁNGULO**
- section_chip_top_left_2 (screen, 16.00–23.50) → EN: **B · STEP OUT** · ES: **B · SAL**
- brand_chip_top_left (screen, 16.00–23.50) → EN: **PITCH IQ · SUPPORT ANGLES** · ES: **PITCH IQ · APOYOS**

**VO EN:** Now he takes two steps sideways. Out of the shadow, a clear lane, and a triangle with the passer.  
**VO ES:** Ahora da dos pasos al costado. Fuera de la sombra, línea limpia, y un triángulo con el que la tiene.  

**Transition:** flash_to_freeze.  **Audio/SFX:** 17.0 s pass kick; 17.8 s freeze click

## S6 · Why: free isn't enough · 23.50–29.50 s

**Camera:** tactical_high, target (50,50), FOV 50°, slow 6-degree orbit.

**Initial state (key actors):** ball holder None; A6 (40,50); A8 (54,60); D9 (44,50); ball {'x': 40.0, 'y': 50.0, 'z_m': 0.11}. Freeze of master time 17.0 s.

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 23.70 | highlight | A8 | — | — | 5.5 |  |

**Overlays:**
- cover_shadow_cone (D9 -> +x, 23.70–29.50) → EN: **SHADOW** · ES: **SOMBRA**
- lane_green (A6->A8, 24.70–29.50) → EN: **CLEAR LANE** · ES: **LÍNEA LIMPIA**
- section_chip_top_left_2 (screen, 23.50–29.50) → EN: **WHY** · ES: **POR QUÉ**
- brand_chip_top_left (screen, 23.50–29.50) → EN: **PITCH IQ · SUPPORT ANGLES** · ES: **PITCH IQ · APOYOS**

**VO EN:** Free isn't enough. If you're in his shadow, the ball can't reach you.  
**VO ES:** Estar solo no basta. Si estás en su sombra, el balón no te llega.  

**Transition:** dark_dissolve_0.4s.  **Audio/SFX:** 23.5 s freeze click + ambience ducks -12 dB

## S7 · Rule card + CTA · 29.50–38.00 s

**Camera:** tactical_high, target (50,50), FOV 50°, static; frozen pitch blurred behind 80% dark overlay.

**Initial state (key actors):** ball holder A8; A6 (40,50); A8 (54,60); D9 (44,50); ball {'x': 54, 'y': 60, 'z_m': 0.11}. Freeze of master time 23.5 s.

**Overlays:**
- title_card (screen, 29.60–38.00) → EN: **SUPPORT ANGLES** · ES: **ÁNGULOS DE APOYO**
- rule_line_1 (screen, 30.00–38.00) → EN: **Not behind the defender** · ES: **No detrás del defensor**
- rule_line_2 (screen, 30.80–38.00) → EN: **Two steps out: a triangle** · ES: **Dos pasos al costado: triángulo**
- cta_chip (screen, 32.30–34.50) → EN: **Do you check your angle before asking for it?** · ES: **¿Miras tu ángulo antes de pedirla?**
- follow_cta_card (screen, 34.50–38.00) → EN: **FOLLOW · NEW PLAY MON · WED · FRI** · ES: **SÍGUENOS · JUGADA NUEVA LUN · MIÉ · VIE**
- section_chip_top_left_2 (screen, 29.50–38.00) → EN: **KEY PRINCIPLE** · ES: **PRINCIPIO CLAVE**
- brand_chip_top_left (screen, 29.50–38.00) → EN: **PITCH IQ · SUPPORT ANGLES** · ES: **PITCH IQ · APOYOS**

**VO EN:** Step out of his shadow. Do you check your angle first? Follow for a new play every Monday, Wednesday and Friday.  
**VO ES:** Sal de su sombra. ¿Miras tu ángulo antes? Síguenos: una jugada nueva cada lunes, miércoles y viernes.  

**Transition:** end.  **Audio/SFX:** 30.0 s soft UI tick per rule line

## Risks per scene

- **S4:** Must end in the exact S2 state.
