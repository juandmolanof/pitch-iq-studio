# EP008 — Receive on the Half-Turn / Recibe perfilado · storyboard.md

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
| A6 | A | Holding midfielder (THE RECEIVER) | Volante de contención (EL QUE RECIBE) | 42 | 50 |
| A8 | A | Right central midfielder | Interior derecho | 52 | 74 |
| A10 | A | Attacking midfielder between the lines | Mediapunta entre líneas | 58 | 62 |
| A2 | A | Right-back | Lateral derecho | 40 | 90 |
| D8 | D | Midfielder pressing from behind (THE PRESSURE) | Volante que presiona por la espalda (LA PRESIÓN) | 50 | 56 |
| D10 | D | Midfielder | Volante | 48 | 36 |
| D9 | D | Striker | Delantero | 38 | 44 |
| D6 | D | Holding midfielder | Volante de contención | 63 | 50 |
| D7 | D | Winger | Extremo | 48 | 82 |
| D4 | D | Centre-back | Central | 70 | 56 |

Teams: A = Attacking team (in possession) (#2F6BFF); D = Defending team (#FF7A1A)
Initial state: {"ball_holder": "A4", "ball_position": {"x": 30.6, "y": 40, "z_m": 0.11}, "positions": "players[].initial_position"}

## S1 · Hook: same pass, two outcomes · 00.00–03.50 s

**Camera:** tactical_high, target (46,54), FOV 56°, slow push-in 5%.

**Initial state (key actors):** ball holder A4; A4 (30,40); A6 (42,50); A10 (58,62); D8 (50,56); ball {'x': 30.6, 'y': 40, 'z_m': 0.11}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 00.20 | highlight | A6 | — | — | 3.3 | Split-screen feel: A6 pulsing. |

**Overlays:**
- label_chip_question (A6, 00.60–03.50) → EN: **FORWARD?** · ES: **¿ADELANTE?**
- section_chip_top_left_2 (screen, 00.00–03.50) → EN: **SAME PASS?** · ES: **¿MISMO PASE?**
- brand_chip_top_left (screen, 00.00–03.50) → EN: **PITCH IQ · HALF-TURN** · ES: **PITCH IQ · PERFILADO**

**VO EN:** Same pass. Why can only one play forward?  
**VO ES:** Mismo pase. ¿Por qué solo uno juega hacia adelante?  

**Transition:** cut.  **Audio/SFX:** 0.0 s low stadium ambience bed; 3.2 s short riser 0.3 s

## S2 · Setup: pass into midfield, pressure behind · 03.50–07.50 s

**Camera:** tactical_high, target (46,54), FOV 56°, static.

**Initial state (key actors):** ball holder A4; A4 (30,40); A6 (42,50); A10 (58,62); D8 (50,56); ball {'x': 30, 'y': 40, 'z_m': 0.11}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 03.80 | highlight | D8 | — | — | 3.5 | Orange ring under D8. |

**Overlays:**
- label_chip_white (A6, 03.50–07.50) → EN: **YOUR MIDFIELDER** · ES: **TU VOLANTE**
- label_chip_orange_ring (D8, 04.10–07.50) → EN: **PRESSURE** · ES: **PRESIÓN**
- label_chip_white (A10, 04.70–07.50) → EN: **FREE BETWEEN LINES** · ES: **LIBRE ENTRE LÍNEAS**
- section_chip_top_left_2 (screen, 03.50–07.50) → EN: **THE SETUP** · ES: **EL PUNTO DE PARTIDA**
- brand_chip_top_left (screen, 03.50–07.50) → EN: **PITCH IQ · HALF-TURN** · ES: **PITCH IQ · PERFILADO**

**VO EN:** Your centre-back plays into midfield. Pressure comes from behind.  
**VO ES:** Tu central juega al medio. La presión llega por la espalda.  

**Transition:** cut.  **Audio/SFX:** —

## S3 · A · Closed body: only backwards · 07.50–14.50 s

**Camera:** tactical_high, target (46,54), FOV 56°, static.

**Initial state (key actors):** ball holder A4; A4 (30,40); A6 (42,50); A10 (58,62); D8 (50,56); ball {'x': 30, 'y': 40, 'z_m': 0.11}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 07.90 | press_from_behind | D8 | — | (50,56) → (45,53) | 1.3 | Identical in A and B: D8 closes A6 from behind. |
| 07.90 | pass_ground | A4 | A6 | (30,40) → (42,50) | 0.8 | A4 -> A6. A6 faces A4 (square to own goal). |
| 08.70 | first_touch | A6 | — | — | 0.0 | Touch stops the ball under him, still facing his own goal. |
| 09.30 | pass_ground | A6 | A4 | (42,50) → (30,40) | 0.8 | Forced back pass to A4. |
| 10.10 | freeze_frame | None | — | — | 4.4 | Hold the frame. No outcome is shown. |

**Overlays:**
- vision_wedge_red (A6 facing -x, 07.70–14.50)
- pass_line_solid_white (A6->A4, 09.30–10.10)
- red_x_icon_and_ring (A6, 10.10–14.50) → EN: **BACK AGAIN** · ES: **OTRA VEZ ATRÁS**
- section_chip_top_left_2 (screen, 07.50–14.50) → EN: **A · CLOSED** · ES: **A · CERRADO**
- brand_chip_top_left (screen, 07.50–14.50) → EN: **PITCH IQ · HALF-TURN** · ES: **PITCH IQ · PERFILADO**

**VO EN:** Closed body. He receives facing his own goal. Pressure arrives, and the only pass is backwards.  
**VO ES:** Cuerpo cerrado. Recibe mirando su propio arco. Llega la presión y el único pase es hacia atrás.  

**Transition:** rewind_effect.  **Audio/SFX:** 7.9 s pass kick; 9.3 s pass kick; 10.1 s freeze click + short negative tone

## S4 · Reset: same start · 14.50–16.50 s

**Camera:** tactical_high, target (46,54), FOV 56°, ease back to the setup framing.

**Initial state (key actors):** ball holder A4; A4 (30,40); A6 (42,50); A10 (58,62); D8 (45,53); ball {'x': 30, 'y': 40, 'z_m': 0.11}

**Rewind restore:** ends exactly on `restore_state_at_end` (master time 0.0 s).

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 14.50 | rewind | None | — | — | 2.0 | Reverse the previous motion at ~4x with rewind treatment (desaturate 40%, chevrons) and end EXACTLY on restore_state_at_end (state at master time 0.0 s). |

**Overlays:**
- rewind_chevrons_center (screen, 14.50–16.50) → EN: **SAME START** · ES: **MISMO INICIO**
- section_chip_top_left_2 (screen, 14.50–16.50) → EN: **RESET** · ES: **MISMO INICIO**
- brand_chip_top_left (screen, 14.50–16.50) → EN: **PITCH IQ · HALF-TURN** · ES: **PITCH IQ · PERFILADO**

**VO EN:** Same start.  
**VO ES:** Mismo inicio.  

**Transition:** cut.  **Audio/SFX:** 14.5 s rewind whoosh (original/licensed)

## S5 · B · Side-on: forward pass in view · 16.50–24.50 s

**Camera:** tactical_high, target (46,54), FOV 56°, static.

**Initial state (key actors):** ball holder A4; A4 (30,40); A6 (42,50); A10 (58,62); D8 (50,56); ball {'x': 30.6, 'y': 40, 'z_m': 0.11}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 16.50 | open_body_adjust | A6 | — | (42,50) → (42,52.5) | 0.5 | Two small steps: side-on, chest toward the right touchline, before the pass. |
| 16.90 | press_from_behind | D8 | — | (50,56) → (45,53) | 1.3 | Identical in A and B: D8 closes A6 from behind. |
| 16.90 | pass_ground | A4 | A6 | (30,40) → (42,52.5) | 0.8 | Same pass as S3. |
| 17.70 | receive_open_body | A6 | — | — | 0.0 | Back-foot (right foot) touch, ball moves forward. |
| 18.10 | pass_ground | A6 | A10 | (42,52.5) → (58,62) | 0.8 | Forward pass between the lines before D8 arrives. |
| 19.10 | freeze_frame | None | — | — | 5.4 | Freeze as A10 receives. No outcome after. |

**Overlays:**
- vision_wedge_green (A6 side-on, 16.70–24.50)
- pass_line_solid_white (A6->A10, 18.10–18.90)
- label_chip_green_check (A10, 19.10–24.50) → EN: **FORWARD** · ES: **ADELANTE**
- section_chip_top_left_2 (screen, 16.50–24.50) → EN: **B · OPEN** · ES: **B · PERFILADO**
- brand_chip_top_left (screen, 16.50–24.50) → EN: **PITCH IQ · HALF-TURN** · ES: **PITCH IQ · PERFILADO**

**VO EN:** Now he opens his body before the ball arrives. Back-foot touch, and the forward pass is already in front of him.  
**VO ES:** Ahora abre el cuerpo antes de que llegue el balón. Controla con el pie lejano y ya tiene el pase adelante.  

**Transition:** flash_to_freeze.  **Audio/SFX:** 16.9 s pass kick; 18.1 s pass kick; 19.1 s freeze click

## S6 · Why: side-on sees both · 24.50–30.50 s

**Camera:** tactical_high, target (46,54), FOV 56°, slow 6-degree orbit.

**Initial state (key actors):** ball holder A6; A4 (30,40); A6 (42,52.5); A10 (58,62); D8 (46.92,54.15); ball {'x': 42, 'y': 52.5, 'z_m': 0.11}. Freeze of master time 17.7 s.

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 24.70 | highlight | A6 | — | — | 5.0 | Green wedge covers A10 and D8. Ghost of closed A6 (from S3) faces the other way. |

**Overlays:**
- vision_wedge_green (A6, 24.70–30.50)
- label_chip_orange (D8, 25.30–30.50) → EN: **PRESSURE IN VIEW** · ES: **VE LA PRESIÓN**
- label_chip_green (A10, 26.10–30.50) → EN: **PASS IN VIEW** · ES: **VE EL PASE**
- section_chip_top_left_2 (screen, 24.50–30.50) → EN: **WHY** · ES: **POR QUÉ**
- brand_chip_top_left (screen, 24.50–30.50) → EN: **PITCH IQ · HALF-TURN** · ES: **PITCH IQ · PERFILADO**

**VO EN:** Side-on, he sees both things: the pressure and the pass forward.  
**VO ES:** Perfilado ve las dos cosas: la presión y el pase adelante.  

**Transition:** dark_dissolve_0.4s.  **Audio/SFX:** 24.5 s freeze click + ambience ducks -12 dB

## S7 · Rule card + CTA · 30.50–35.50 s

**Camera:** tactical_high, target (46,54), FOV 56°, static; frozen pitch blurred behind 80% dark overlay.

**Initial state (key actors):** ball holder A10; A4 (30,40); A6 (42,52.5); A10 (58,62); D8 (45,53); ball {'x': 58, 'y': 62, 'z_m': 0.11}. Freeze of master time 24.5 s.

**Overlays:**
- title_card (screen, 30.60–35.50) → EN: **RECEIVE ON THE HALF-TURN** · ES: **RECIBE PERFILADO**
- rule_line_1 (screen, 31.00–35.50) → EN: **Open your body before the ball** · ES: **Ábrete antes del balón**
- rule_line_2 (screen, 31.80–35.50) → EN: **Back foot if the space is ahead** · ES: **Pie lejano si el espacio está adelante**
- cta_chip (screen, 33.30–35.50) → EN: **Which foot do you receive with?** · ES: **¿Con qué pie recibes tú?**
- section_chip_top_left_2 (screen, 30.50–35.50) → EN: **KEY PRINCIPLE** · ES: **PRINCIPIO CLAVE**
- brand_chip_top_left (screen, 30.50–35.50) → EN: **PITCH IQ · HALF-TURN** · ES: **PITCH IQ · PERFILADO**

**VO EN:** Open before it arrives. Which foot do you receive with?  
**VO ES:** Ábrete antes de que llegue. ¿Con qué pie recibes tú?  

**Transition:** end.  **Audio/SFX:** 31.0 s soft UI tick per rule line

## Risks per scene

- **S3:** A6 must clearly face his own goal before and during the reception. D8 path identical to S5.
- **S4:** Must end in the exact S2 state.
- **S5:** Body turn must happen BEFORE the ball arrives (by 0.5 s into the scene). First touch with the far (right) foot.
- **S6:** Ghost A6 at 35% opacity, rotated to face his own goal.
