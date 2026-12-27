# EP032 — Wide 1v1: Take What He Gives You / 1 contra 1 por la banda: toma lo que te da · storyboard.md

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
| A7 | A | YOU (right winger, on the ball) | TÚ (extremo derecho, con balón) | 74 | 82 |
| A9 | A | Your striker | Tu delantero | 88 | 50 |
| A8 | A | Your midfielder | Tu volante | 64 | 62 |
| A2 | A | Your right-back | Tu lateral derecho | 60 | 90 |
| B2 | B | Their full-back (ON YOU) | Su lateral (SOBRE TI) | 80 | 86 |
| B4 | B | Their centre-back | Su central | 88 | 56 |
| B5 | B | Their centre-back | Su central | 90 | 42 |
| B6 | B | Their midfielder | Su volante | 76 | 60 |

Teams: A = Your team (#2F6BFF); B = Opponent (#FF7A1A)
Initial state: {"ball_holder": "A7", "ball_position": {"x": 74.6, "y": 81.5, "z_m": 0.11}, "positions": "players[].initial_position"}

## S1 · Hook: outside or inside · 00.00–03.50 s

**Camera:** tactical_high, target (80,72), FOV 50°, OPEN TIGHT: frame 0-1.2 s close-up on the key duel (players fill ~35-40% of frame height, ball visible), then pull out to the tactical framing by 2.0 s; then slow push-in 5%.

**Initial state (key actors):** ball holder A7; A7 (74,82); B2 (80,86); B4 (88,56); ball {'x': 74.6, 'y': 81.5, 'z_m': 0.11}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 00.20 | highlight | A7 | — | — | 3.3 |  |

**Overlays:**
- hook_headline_xl (screen, 00.00–02.50) → EN: **OUTSIDE OR INSIDE?
read his feet** · ES: **¿POR FUERA O POR DENTRO?
mírale los pies**
- player_tag_you (A7, 00.00–03.50) → EN: **YOU** · ES: **TÚ**
- two_arrow_icon_question (A7, 00.60–03.50) → EN: **OUT? IN?** · ES: **¿AFUERA? ¿ADENTRO?**
- section_chip_top_left_2 (screen, 00.00–03.50) → EN: **1 V 1** · ES: **1 CONTRA 1**
- brand_chip_top_left (screen, 00.00–03.50) → EN: **PITCH IQ · 1V1** · ES: **PITCH IQ · 1V1**

**VO EN:** One v one on the wing. Outside or inside?  
**VO ES:** Uno contra uno por la banda. ¿Por fuera o por dentro?  

**Transition:** cut.  **Audio/SFX:** 0.0 s low stadium ambience bed; 3.2 s short riser 0.3 s

## S2 · Setup: where he stands · 03.50–07.50 s

**Camera:** tactical_high, target (80,72), FOV 50°, static.

**Initial state (key actors):** ball holder A7; A7 (74,82); B2 (80,86); B4 (88,56); ball {'x': 74, 'y': 82, 'z_m': 0.11}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 03.80 | highlight | B2 | — | — | 3.5 |  |

**Overlays:**
- player_tag_you (A7, 03.50–07.50) → EN: **YOU** · ES: **TÚ**
- ground_zone_orange_translucent (polygon:(78,84)(92,84)(92,98)(78,98), 04.10–07.50) → EN: **CLOSED** · ES: **CERRADO**
- ground_zone_green_translucent (polygon:(78,66)(90,66)(90,80)(78,80), 04.40–07.50) → EN: **OPEN** · ES: **LIBRE**
- section_chip_top_left_2 (screen, 03.50–07.50) → EN: **THE SETUP** · ES: **EL PUNTO DE PARTIDA**
- brand_chip_top_left (screen, 03.50–07.50) → EN: **PITCH IQ · 1V1** · ES: **PITCH IQ · 1V1**

**VO EN:** Look at his feet: he's standing on your outside.  
**VO ES:** Mírale los pies: está parado por tu lado de afuera.  

**Transition:** cut.  **Audio/SFX:** —

## S3 · A · Down the line anyway · 07.50–14.50 s

**Camera:** tactical_high, target (80,72), FOV 50°, static.

**Initial state (key actors):** ball holder A7; A7 (74,82); B2 (80,86); B4 (88,56); ball {'x': 74, 'y': 82, 'z_m': 0.11}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 07.80 | dribble_down_line | A7 | — | (74,82) → (84,92) | 1.6 |  |
| 07.80 | jockey_outside | B2 | — | (80,86) → (85,92) | 1.2 |  |
| 09.50 | freeze_frame | None | — | — | 5.0 | Freeze before contact: A7 pushed toward the corner flag. |

**Overlays:**
- player_tag_you (A7, 07.50–14.50) → EN: **YOU** · ES: **TÚ**
- red_x_icon_and_ring (A7, 09.50–14.50) → EN: **PUSHED WIDE** · ES: **CONTRA LA LÍNEA**
- section_chip_top_left_2 (screen, 07.50–14.50) → EN: **A · OUTSIDE** · ES: **A · POR FUERA**
- brand_chip_top_left (screen, 07.50–14.50) → EN: **PITCH IQ · 1V1** · ES: **PITCH IQ · 1V1**

**VO EN:** You go outside anyway. Straight into him, and toward the corner.  
**VO ES:** Igual vas por fuera. Directo hacia él, y hacia el córner.  

**Transition:** rewind_effect.  **Audio/SFX:** 7.8 s dribble touches; 9.5 s freeze click + short negative tone

## S4 · Reset: same start · 14.50–16.50 s

**Camera:** tactical_high, target (80,72), FOV 50°, ease back to the setup framing.

**Initial state (key actors):** ball holder A7; A7 (84,92); B2 (85,92); B4 (88,56); ball {'x': 84, 'y': 92, 'z_m': 0.11}

**Rewind restore:** ends exactly on `restore_state_at_end` (master time 0.0 s).

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 14.50 | rewind | None | — | — | 2.0 | Reverse the previous motion at ~4x with rewind treatment (desaturate 40%, chevrons) and end EXACTLY on restore_state_at_end (state at master time 0.0 s). |

**Overlays:**
- rewind_chevrons_center (screen, 14.50–16.50) → EN: **SAME START** · ES: **MISMO INICIO**
- section_chip_top_left_2 (screen, 14.50–16.50) → EN: **RESET** · ES: **MISMO INICIO**
- brand_chip_top_left (screen, 14.50–16.50) → EN: **PITCH IQ · 1V1** · ES: **PITCH IQ · 1V1**

**VO EN:** Same start.  
**VO ES:** Mismo inicio.  

**Transition:** cut.  **Audio/SFX:** 14.5 s rewind whoosh (original/licensed)

## S5 · B · Inside, toward goal · 16.50–24.50 s

**Camera:** tactical_high, target (80,72), FOV 50°, static.

**Initial state (key actors):** ball holder A7; A7 (74,82); B2 (80,86); B4 (88,56); ball {'x': 74.6, 'y': 81.5, 'z_m': 0.11}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 16.90 | drive_inside | A7 | — | (74,82) → (84,70) | 1.5 |  |
| 17.10 | turn_and_recover | B2 | — | (80,86) → (84,78) | 1.2 |  |
| 17.10 | step_across | B4 | — | (88,56) → (88,62) | 1.2 |  |
| 18.50 | freeze_frame | None | — | — | 6.0 | Freeze: A7 inside with an open shooting lane and A9 available. |

**Overlays:**
- player_tag_you (A7, 16.50–24.50) → EN: **YOU** · ES: **TÚ**
- arrow_blue_dribble (A7 path, 16.90–18.40)
- shot_lane_green (A7->goal, 18.50–24.50) → EN: **SHOT OR PASS** · ES: **TIRO O PASE**
- section_chip_top_left_2 (screen, 16.50–24.50) → EN: **B · INSIDE** · ES: **B · POR DENTRO**
- brand_chip_top_left (screen, 16.50–24.50) → EN: **PITCH IQ · 1V1** · ES: **PITCH IQ · 1V1**

**VO EN:** Now you take what he gives you: inside, toward goal.  
**VO ES:** Ahora tomas lo que te da: por dentro, hacia el arco.  

**Transition:** flash_to_freeze.  **Audio/SFX:** 16.9 s dribble touches; 18.5 s freeze click

## S6 · Why: he closed one side · 24.50–30.50 s

**Camera:** tactical_high, target (80,72), FOV 50°, slow 6-degree orbit.

**Initial state (key actors):** ball holder A7; A7 (84,70); B2 (84,78); B4 (88,62); ball {'x': 84, 'y': 70, 'z_m': 0.11}. Freeze of master time 18.4 s.

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 24.70 | highlight | A7 | — | — | 5.5 |  |

**Overlays:**
- player_tag_you (A7, 24.50–30.50) → EN: **YOU** · ES: **TÚ**
- shot_lane_green (A7->goal, 24.90–30.50)
- pass_option_dashed_white (A7->A9, 25.30–30.50)
- source_chip_small (screen, 26.10–30.50) → EN: **FIFA Training Centre** · ES: **FIFA Training Centre**
- section_chip_top_left_2 (screen, 24.50–30.50) → EN: **WHY** · ES: **POR QUÉ**
- brand_chip_top_left (screen, 24.50–30.50) → EN: **PITCH IQ · 1V1** · ES: **PITCH IQ · 1V1**

**VO EN:** He closed the outside, so the inside is open. Inside means a shot or a pass.  
**VO ES:** Cerró el lado de afuera, así que el de adentro está libre. Por dentro hay tiro o pase.  

**Transition:** dark_dissolve_0.4s.  **Audio/SFX:** 24.5 s freeze click + ambience ducks -12 dB

## S7 · Rule card + CTA · 30.50–39.00 s

**Camera:** tactical_high, target (80,72), FOV 50°, static; frozen pitch blurred behind 80% dark overlay.

**Initial state (key actors):** ball holder A7; A7 (84,70); B2 (84,78); B4 (88,62); ball {'x': 84, 'y': 70, 'z_m': 0.11}. Freeze of master time 24.5 s.

**Overlays:**
- title_card (screen, 30.60–39.00) → EN: **TAKE WHAT HE GIVES** · ES: **TOMA LO QUE TE DA**
- rule_line_1 (screen, 31.00–39.00) → EN: **He blocks outside? Go inside** · ES: **¿Cierra afuera? Ve por dentro**
- rule_line_2 (screen, 31.80–39.00) → EN: **He blocks inside? Outside or combine** · ES: **¿Cierra adentro? Por fuera o combina**
- cta_chip (screen, 33.30–35.50) → EN: **Outside or inside?** · ES: **¿Por fuera o por dentro?**
- follow_cta_card (screen, 35.50–39.00) → EN: **FOLLOW · NEW PLAY MON · WED · FRI** · ES: **SÍGUENOS · JUGADA NUEVA LUN · MIÉ · VIE**
- section_chip_top_left_2 (screen, 30.50–39.00) → EN: **KEY PRINCIPLE** · ES: **PRINCIPIO CLAVE**
- brand_chip_top_left (screen, 30.50–39.00) → EN: **PITCH IQ · 1V1** · ES: **PITCH IQ · 1V1**

**VO EN:** Take the side he leaves open. Outside or inside? Follow for a new play every Monday, Wednesday and Friday.  
**VO ES:** Toma el lado que te deja libre. ¿Por fuera o por dentro? Síguenos: una jugada nueva cada lunes, miércoles y viernes.  

**Transition:** end.  **Audio/SFX:** 31.0 s soft UI tick per rule line

## Risks per scene

- **S4:** Must end in the exact S2 state.
