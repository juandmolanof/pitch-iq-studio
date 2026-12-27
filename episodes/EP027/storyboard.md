# EP027 — Stay Wide to Open the Inside / Quédate abierto para abrir el centro · storyboard.md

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
| A6 | A | Holding midfielder (ON THE BALL) | Volante de contención (CON BALÓN) | 55 | 55 |
| A7 | A | Right winger | Extremo derecho | 72 | 93 |
| A8 | A | Right central midfielder (THE RUNNER) | Interior derecho (EL QUE ENTRA) | 62 | 68 |
| A9 | A | Striker | Delantero | 78 | 50 |
| D2 | D | Left-back | Lateral izquierdo | 74 | 85 |
| D5 | D | Centre-back | Central | 77 | 60 |
| D4 | D | Centre-back | Central | 77 | 45 |
| D8 | D | Midfielder | Volante | 64 | 60 |

Teams: A = Attacking team (in possession) (#2F6BFF); D = Defending team (#FF7A1A)
Initial state: {"ball_holder": "A6", "ball_position": {"x": 55.6, "y": 55, "z_m": 0.11}, "positions": "players[].initial_position"}

## S1 · Hook: touch it less · 00.00–03.50 s

**Camera:** tactical_high, target (70,70), FOV 56°, OPEN TIGHT: frame 0-1.2 s close-up on the key duel (players fill ~35-40% of frame height, ball visible), then pull out to the tactical framing by 2.0 s; then slow push-in 5%.

**Initial state (key actors):** ball holder A6; A7 (72,93); A8 (62,68); D2 (74,85); D5 (77,60); ball {'x': 55.6, 'y': 55, 'z_m': 0.11}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 00.20 | highlight | A7 | — | — | 3.3 |  |

**Overlays:**
- hook_headline_xl (screen, 00.00–02.50) → EN: **STAY WIDE
open the inside** · ES: **QUÉDATE ABIERTO
abre el centro**
- label_chip_question (A7, 00.60–03.50) → EN: **LESS = MORE?** · ES: **¿MENOS = MÁS?**
- section_chip_top_left_2 (screen, 00.00–03.50) → EN: **HOW?** · ES: **¿CÓMO?**
- brand_chip_top_left (screen, 00.00–03.50) → EN: **PITCH IQ · WIDTH** · ES: **PITCH IQ · AMPLITUD**

**VO EN:** The winger touches the ball less. The team creates more.  
**VO ES:** El extremo toca menos el balón. El equipo crea más.  

**Transition:** cut.  **Audio/SFX:** 0.0 s low stadium ambience bed; 3.2 s short riser 0.3 s

## S2 · Setup: winger and full-back · 03.50–07.50 s

**Camera:** tactical_high, target (70,70), FOV 56°, static.

**Initial state (key actors):** ball holder A6; A7 (72,93); A8 (62,68); D2 (74,85); D5 (77,60); ball {'x': 55, 'y': 55, 'z_m': 0.11}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 03.80 | highlight | D2 | — | — | 3.5 |  |

**Overlays:**
- ground_zone_neutral (polygon:(72,66)(80,66)(80,80)(72,80), 04.10–07.50) → EN: **THE GAP** · ES: **EL HUECO**
- section_chip_top_left_2 (screen, 03.50–07.50) → EN: **THE SETUP** · ES: **EL PUNTO DE PARTIDA**
- brand_chip_top_left (screen, 03.50–07.50) → EN: **PITCH IQ · WIDTH** · ES: **PITCH IQ · AMPLITUD**

**VO EN:** Their full-back marks your winger. Watch the gap beside him.  
**VO ES:** Su lateral marca a tu extremo. Mira el hueco a su lado.  

**Transition:** cut.  **Audio/SFX:** —

## S3 · A · Comes inside · 07.50–14.50 s

**Camera:** tactical_high, target (70,70), FOV 56°, static.

**Initial state (key actors):** ball holder A6; A7 (72,93); A8 (62,68); D2 (74,85); D5 (77,60); ball {'x': 55, 'y': 55, 'z_m': 0.11}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 07.70 | come_inside | A7 | — | (72,93) → (70,78) | 1.4 |  |
| 07.80 | follow | D2 | — | (74,85) → (73,76) | 1.4 |  |
| 08.10 | run_into_same_space | A8 | — | (62,68) → (68,70) | 1.0 |  |
| 09.30 | freeze_frame | None | — | — | 5.2 | Three players in one space. |

**Overlays:**
- ground_zone_red_translucent (polygon:(66,66)(76,66)(76,78)(66,78), 09.30–14.50) → EN: **CROWDED** · ES: **TODO LLENO**
- section_chip_top_left_2 (screen, 07.50–14.50) → EN: **A · INSIDE** · ES: **A · POR DENTRO**
- brand_chip_top_left (screen, 07.50–14.50) → EN: **PITCH IQ · WIDTH** · ES: **PITCH IQ · AMPLITUD**

**VO EN:** He comes inside to ask for it. The full-back follows, and the space gets crowded.  
**VO ES:** Se mete a pedirla. El lateral lo sigue y el espacio se llena.  

**Transition:** rewind_effect.  **Audio/SFX:** 9.3 s freeze click + short negative tone

## S4 · Reset: same start · 14.50–16.50 s

**Camera:** tactical_high, target (70,70), FOV 56°, ease back to the setup framing.

**Initial state (key actors):** ball holder A6; A7 (70,78); A8 (68,70); D2 (73,76); D5 (77,60); ball {'x': 55, 'y': 55, 'z_m': 0.11}

**Rewind restore:** ends exactly on `restore_state_at_end` (master time 0.0 s).

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 14.50 | rewind | None | — | — | 2.0 | Reverse the previous motion at ~4x with rewind treatment (desaturate 40%, chevrons) and end EXACTLY on restore_state_at_end (state at master time 0.0 s). |

**Overlays:**
- rewind_chevrons_center (screen, 14.50–16.50) → EN: **SAME START** · ES: **MISMO INICIO**
- section_chip_top_left_2 (screen, 14.50–16.50) → EN: **RESET** · ES: **MISMO INICIO**
- brand_chip_top_left (screen, 14.50–16.50) → EN: **PITCH IQ · WIDTH** · ES: **PITCH IQ · AMPLITUD**

**VO EN:** Same start.  
**VO ES:** Mismo inicio.  

**Transition:** cut.  **Audio/SFX:** 14.5 s rewind whoosh (original/licensed)

## S5 · B · Stays wide · 16.50–24.50 s

**Camera:** tactical_high, target (70,70), FOV 56°, static.

**Initial state (key actors):** ball holder A6; A7 (72,93); A8 (62,68); D2 (74,85); D5 (77,60); ball {'x': 55.6, 'y': 55, 'z_m': 0.11}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 16.50 | hold_width | A7 | — | (72,93) → (73,94) | 0.6 |  |
| 16.70 | pinned | D2 | — | (74,85) → (74,87) | 0.6 |  |
| 16.70 | run_into_channel | A8 | — | (62,68) → (75,74) | 1.6 |  |
| 17.70 | through_pass | A6 | A8 | (55,55) → (75,74) | 0.9 |  |
| 18.70 | freeze_frame | None | — | — | 5.8 | Freeze as A8 receives in the gap, no shot. |

**Overlays:**
- pin_line_blue (A7-D2, 16.50–24.50) → EN: **PINNED** · ES: **FIJADO**
- pass_line_solid_white (A6->A8, 17.70–18.60)
- label_chip_green_check (A8, 18.70–24.50) → EN: **GAP OPEN** · ES: **HUECO ABIERTO**
- section_chip_top_left_2 (screen, 16.50–24.50) → EN: **B · STAY WIDE** · ES: **B · ABIERTO**
- brand_chip_top_left (screen, 16.50–24.50) → EN: **PITCH IQ · WIDTH** · ES: **PITCH IQ · AMPLITUD**

**VO EN:** Now he stays on the touchline. The full-back can't leave him, so the gap opens inside for the runner.  
**VO ES:** Ahora se queda en la banda. El lateral no puede dejarlo, y el hueco se abre para el que entra.  

**Transition:** flash_to_freeze.  **Audio/SFX:** 17.7 s pass kick; 18.7 s freeze click

## S6 · Why: one defender, two jobs · 24.50–30.50 s

**Camera:** tactical_high, target (70,70), FOV 56°, slow 6-degree orbit.

**Initial state (key actors):** ball holder None; A7 (73,94); A8 (70.12,71.75); D2 (74,87); D5 (77,60); ball {'x': 55.0, 'y': 55.0, 'z_m': 0.11}. Freeze of master time 17.7 s.

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 24.70 | highlight | D2 | — | — | 5.5 |  |

**Overlays:**
- split_arrows_orange (D2, 24.70–30.50) → EN: **WINGER OR GAP?** · ES: **¿EXTREMO O HUECO?**
- section_chip_top_left_2 (screen, 24.50–30.50) → EN: **WHY** · ES: **POR QUÉ**
- brand_chip_top_left (screen, 24.50–30.50) → EN: **PITCH IQ · WIDTH** · ES: **PITCH IQ · AMPLITUD**

**VO EN:** The full-back can't mark the winger and close the gap. Width makes him choose.  
**VO ES:** El lateral no puede marcar al extremo y cerrar el hueco. La amplitud lo obliga a elegir.  

**Transition:** dark_dissolve_0.4s.  **Audio/SFX:** 24.5 s freeze click + ambience ducks -12 dB

## S7 · Rule card + CTA · 30.50–39.00 s

**Camera:** tactical_high, target (70,70), FOV 56°, static; frozen pitch blurred behind 80% dark overlay.

**Initial state (key actors):** ball holder A8; A7 (73,94); A8 (75,74); D2 (74,87); D5 (77,60); ball {'x': 75, 'y': 74, 'z_m': 0.11}. Freeze of master time 24.5 s.

**Overlays:**
- title_card (screen, 30.60–39.00) → EN: **WIDTH** · ES: **AMPLITUD**
- rule_line_1 (screen, 31.00–39.00) → EN: **Stay on the touchline** · ES: **Quédate en la banda**
- rule_line_2 (screen, 31.80–39.00) → EN: **The gap appears inside** · ES: **El hueco aparece por dentro**
- cta_chip (screen, 33.30–35.50) → EN: **Winger: stay wide or come inside?** · ES: **Extremo: ¿te quedas abierto o te metes?**
- follow_cta_card (screen, 35.50–39.00) → EN: **FOLLOW · NEW PLAY MON · WED · FRI** · ES: **SÍGUENOS · JUGADA NUEVA LUN · MIÉ · VIE**
- section_chip_top_left_2 (screen, 30.50–39.00) → EN: **KEY PRINCIPLE** · ES: **PRINCIPIO CLAVE**
- brand_chip_top_left (screen, 30.50–39.00) → EN: **PITCH IQ · WIDTH** · ES: **PITCH IQ · AMPLITUD**

**VO EN:** Stay wide, open the inside. Wide or inside: what do you do? Follow for a new play every Monday, Wednesday and Friday.  
**VO ES:** Abierto, abres el centro. ¿Abierto o por dentro? Síguenos: una jugada nueva cada lunes, miércoles y viernes.  

**Transition:** end.  **Audio/SFX:** 31.0 s soft UI tick per rule line

## Risks per scene

- **S4:** Must end in the exact S2 state.
