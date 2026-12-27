# EP021 — The Wall Pass / La pared · storyboard.md

## Three panels (docs/TECNICA_VISUAL.md)

Designed from panel 3 backwards. Panel 3 must answer panel 1: on the last image the viewer can point at the answer. Juan's script approval covers these panels; no production without it.

- **Drawable answer:** Dribble at the defender to commit him, pass into a teammate beside him and sprint past for the one-touch return.
- **Fixed reference (the ladder):** White ground mark at A8's starting spot (60,50) plus the pitch lines and mowing stripes; anchored to the ground, never moves with a player or the camera, in frame from the setup through the explanation.
- **Single variable:** Only what Central midfielder (ON THE BALL) (A8) does changes; camera, scale, start, every other actor's path and speed are identical until +0 s into the play.  
  ES: Solo cambia lo que hace Interior (CON BALÓN) (A8); cámara, escala, inicio y el recorrido y la velocidad de los demás son idénticos hasta +0 s de la jugada.
- **Visible stake (the larva):** the question in the headline stays open until the B freeze.

| Panel | Drawing (positions, direction of movement) | VO EN | VO ES |
|---|---|---|---|
| 1. The question | Start state. A8 (Central midfielder (ON THE BALL)) at (60,50); A9 (Striker (THE WALL)) at (70,60); D6 (Midfielder facing A8) at (68,50). Headline on screen from frame 0. | One defender. Two passes. He's out of the game. | Un defensor. Dos pases. Queda fuera de la jugada. |
| 2. The obstacle (same side, same framing) | A, frozen on the error: A8 (Central midfielder (ON THE BALL)) at (66,50); A9 (Striker (THE WALL)) at (70,60); D6 (Midfielder facing A8) at (68,50). Movement: A8 dribble at → (66,50); A8 dispossessed → (68,50). | He tries to beat him alone. The defender just waits, and wins it. | Intenta superarlo solo. El defensor solo espera, y se la roba. |
| 3. The proof | B, frozen on the answer: A8 (Central midfielder (ON THE BALL)) at (76,52); A9 (Striker (THE WALL)) at (70,60); D6 (Midfielder facing A8) at (66,51). Movement: A8 dribble at → (64.5,51); D6 step to ball → (66,51); A8 pass ground → (70,60); A8 run past → (76,52). | Now he draws the defender, plays it into his teammate, and runs past. One touch back, and the defender is out of the game. | Ahora atrae al defensor, se la da al compañero y lo pasa corriendo. Devolución de primera, y el defensor queda fuera. |

**Sources:** [Coaching American Soccer — Intermediate passing: the give-and-go](https://coachingamericansoccer.com/intermediate-soccer-skills/soccer-give-and-go/); [Bennion Kearny — Give and go soccer drills](https://www.bennionkearny.com/give-and-go-soccer-drills/)
  
**Simplifications:** Timing is the key point; the passer must be close enough to commit the defender but not so close he is tackled. No goal shown.
  
**Hardest shot:** S5 B · Draw, pass, run: the contact frame and the plant foot (no gap between foot and ball, no sliding). See the 4-second rehearsal in `handoff.md`.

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
| A8 | A | Central midfielder (ON THE BALL) | Interior (CON BALÓN) | 60 | 50 |
| A9 | A | Striker (THE WALL) | Delantero (LA PARED) | 70 | 60 |
| A10 | A | Attacking midfielder | Mediapunta | 66 | 34 |
| D6 | D | Midfielder facing A8 | Volante frente a A8 | 68 | 50 |
| D8 | D | Midfielder | Volante | 74 | 64 |
| D4 | D | Centre-back | Central | 82 | 44 |
| D5 | D | Centre-back | Central | 82 | 58 |

Teams: A = Attacking team (in possession) (#2F6BFF); D = Defending team (#FF7A1A)
Initial state: {"ball_holder": "A8", "ball_position": {"x": 60.6, "y": 50, "z_m": 0.11}, "positions": "players[].initial_position"}

## S1 · Hook: two passes · 00.00–03.50 s

**Camera:** tactical_high, target (68,52), FOV 52°, OPEN TIGHT: frame 0-1.2 s close-up on the key duel (players fill ~35-40% of frame height, ball visible), then pull out to the tactical framing by 2.0 s; then slow push-in 5%.

**Initial state (key actors):** ball holder A8; A8 (60,50); A9 (70,60); D6 (68,50); ball {'x': 60.6, 'y': 50, 'z_m': 0.11}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 00.20 | highlight | D6 | — | — | 3.3 |  |

**Overlays:**
- hook_headline_xl (screen, 00.00–02.50) → EN: **2 PASSES
1 defender out** · ES: **2 PASES
1 defensor afuera**
- label_chip_question (D6, 00.60–03.50) → EN: **HOW?** · ES: **¿CÓMO?**
- section_chip_top_left_2 (screen, 00.00–03.50) → EN: **TWO PASSES** · ES: **DOS PASES**
- brand_chip_top_left (screen, 00.00–03.50) → EN: **PITCH IQ · WALL PASS** · ES: **PITCH IQ · LA PARED**

**VO EN:** One defender. Two passes. He's out of the game.  
**VO ES:** Un defensor. Dos pases. Queda fuera de la jugada.  

**Transition:** cut.  **Audio/SFX:** 0.0 s low stadium ambience bed; 3.2 s short riser 0.3 s

## S2 · Setup: one defender in the way · 03.50–07.00 s

**Camera:** tactical_high, target (68,52), FOV 52°, static.

**Initial state (key actors):** ball holder A8; A8 (60,50); A9 (70,60); D6 (68,50); ball {'x': 60, 'y': 50, 'z_m': 0.11}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 03.80 | highlight | A9 | — | — | 3.0 |  |

**Overlays:**
- label_chip_orange_ring (D6, 03.50–07.00) → EN: **DEFENDER** · ES: **DEFENSOR**
- label_chip_white (A9, 04.10–07.00) → EN: **TEAMMATE** · ES: **COMPAÑERO**
- fixed_reference_ground_mark ((60,50), 03.50–07.00)
- section_chip_top_left_2 (screen, 03.50–07.00) → EN: **THE SETUP** · ES: **EL PUNTO DE PARTIDA**
- brand_chip_top_left (screen, 03.50–07.00) → EN: **PITCH IQ · WALL PASS** · ES: **PITCH IQ · LA PARED**

**VO EN:** One defender in the way. A teammate right beside him.  
**VO ES:** Un defensor en el camino. Un compañero justo a su lado.  

**Transition:** cut.  **Audio/SFX:** —

## S3 · A · Tries alone · 07.00–13.50 s

**Camera:** tactical_high, target (68,52), FOV 52°, static.

**Initial state (key actors):** ball holder A8; A8 (60,50); A9 (70,60); D6 (68,50); ball {'x': 60, 'y': 50, 'z_m': 0.11}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 07.20 | dribble_at | A8 | — | (60,50) → (66,50) | 1.0 |  |
| 08.30 | dispossessed | A8 | D6 | (66,50) → (68,50) | 0.2 | D6 pokes the ball away cleanly (no foul). |
| 08.70 | freeze_frame | None | — | — | 4.8 | Hold the frame. No outcome is shown. |

**Overlays:**
- red_x_icon_and_ring (D6, 08.70–13.50) → EN: **ALONE = EASY** · ES: **SOLO = FÁCIL**
- fixed_reference_ground_mark ((60,50), 07.00–13.50)
- section_chip_top_left_2 (screen, 07.00–13.50) → EN: **A · ALONE** · ES: **A · SOLO**
- brand_chip_top_left (screen, 07.00–13.50) → EN: **PITCH IQ · WALL PASS** · ES: **PITCH IQ · LA PARED**

**VO EN:** He tries to beat him alone. The defender just waits, and wins it.  
**VO ES:** Intenta superarlo solo. El defensor solo espera, y se la roba.  

**Transition:** rewind_effect.  **Audio/SFX:** 8.3 s poke tackle; 8.7 s freeze click + short negative tone

## S4 · Reset: same start · 13.50–15.50 s

**Camera:** tactical_high, target (68,52), FOV 52°, ease back to the setup framing.

**Initial state (key actors):** ball holder D6; A8 (66,50); A9 (70,60); D6 (68,50); ball {'x': 68, 'y': 50, 'z_m': 0.11}

**Rewind restore:** ends exactly on `restore_state_at_end` (master time 0.0 s).

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 13.50 | rewind | None | — | — | 2.0 | Reverse the previous motion at ~4x with rewind treatment (desaturate 40%, chevrons) and end EXACTLY on restore_state_at_end (state at master time 0.0 s). |

**Overlays:**
- rewind_chevrons_center (screen, 13.50–15.50) → EN: **SAME START** · ES: **MISMO INICIO**
- fixed_reference_ground_mark ((60,50), 13.50–15.50)
- section_chip_top_left_2 (screen, 13.50–15.50) → EN: **RESET** · ES: **MISMO INICIO**
- brand_chip_top_left (screen, 13.50–15.50) → EN: **PITCH IQ · WALL PASS** · ES: **PITCH IQ · LA PARED**

**VO EN:** Same start.  
**VO ES:** Mismo inicio.  

**Transition:** cut.  **Audio/SFX:** 13.5 s rewind whoosh (original/licensed)

## S5 · B · Draw, pass, run · 15.50–23.50 s

**Camera:** tactical_high, target (68,52), FOV 52°, static.

**Initial state (key actors):** ball holder A8; A8 (60,50); A9 (70,60); D6 (68,50); ball {'x': 60.6, 'y': 50, 'z_m': 0.11}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 15.50 | dribble_at | A8 | — | (60,50) → (64.5,51) | 0.8 | Draws D6. |
| 15.70 | step_to_ball | D6 | — | (68,50) → (66,51) | 0.6 | D6 commits. |
| 16.30 | pass_ground | A8 | A9 | (64.5,51) → (70,60) | 0.4 | Pass into A9's feet. |
| 16.40 | run_past | A8 | — | (64.5,51) → (76,52) | 1.6 | Sprints past D6's shoulder. |
| 16.80 | wall_pass_return | A9 | A8 | (70,60) → (71.69,51.62) | 0.6 | First-time return into A8's path. |
| 17.60 | freeze_frame | None | — | — | 5.9 | Freeze as A8 collects behind D6. |

**Overlays:**
- pass_line_solid_white (A8->A9, 17.60–23.50)
- run_line_dashed_green (A8 path, 17.60–23.50)
- pass_line_solid_white (A9->A8, 17.60–23.50)
- label_chip_green_check (D6, 17.60–23.50) → EN: **OUT OF THE GAME** · ES: **FUERA DE LA JUGADA**
- fixed_reference_ground_mark ((60,50), 15.50–23.50)
- section_chip_top_left_2 (screen, 15.50–23.50) → EN: **B · ONE-TWO** · ES: **B · PARED**
- brand_chip_top_left (screen, 15.50–23.50) → EN: **PITCH IQ · WALL PASS** · ES: **PITCH IQ · LA PARED**

**VO EN:** Now he draws the defender, plays it into his teammate, and runs past. One touch back, and the defender is out of the game.  
**VO ES:** Ahora atrae al defensor, se la da al compañero y lo pasa corriendo. Devolución de primera, y el defensor queda fuera.  

**Transition:** flash_to_freeze.  **Audio/SFX:** 16.3 s pass kick; 16.8 s one-touch pass; 17.6 s freeze click

## S6 · Why: ball or runner · 23.50–29.50 s

**Camera:** tactical_high, target (68,52), FOV 52°, slow 6-degree orbit.

**Initial state (key actors):** ball holder None; A8 (65.22,51.06); A9 (70,60); D6 (66,51); ball {'x': 67.25, 'y': 55.5, 'z_m': 0.11}. Freeze of master time 16.5 s.

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 23.70 | highlight | D6 | — | — | 5.5 | Two arrows from D6: to the ball (A9) and to the runner (A8). |

**Overlays:**
- split_arrows_orange (D6, 23.70–29.50) → EN: **BALL OR RUNNER?** · ES: **¿BALÓN O CORREDOR?**
- fixed_reference_ground_mark ((60,50), 23.50–29.50)
- section_chip_top_left_2 (screen, 23.50–29.50) → EN: **WHY** · ES: **POR QUÉ**
- brand_chip_top_left (screen, 23.50–29.50) → EN: **PITCH IQ · WALL PASS** · ES: **PITCH IQ · LA PARED**

**VO EN:** The defender can follow the ball or the runner. Not both.  
**VO ES:** El defensor puede seguir el balón o al que corre. No las dos cosas.  

**Transition:** dark_dissolve_0.4s.  **Audio/SFX:** 23.5 s freeze click + ambience ducks -12 dB

## S7 · Rule card + CTA · 29.50–38.00 s

**Camera:** tactical_high, target (68,52), FOV 52°, static; frozen pitch blurred behind 80% dark overlay.

**Initial state (key actors):** ball holder A8; A8 (76,52); A9 (70,60); D6 (66,51); ball {'x': 76, 'y': 52, 'z_m': 0.11}. Freeze of master time 23.5 s.

**Overlays:**
- title_card (screen, 29.60–38.00) → EN: **THE WALL PASS** · ES: **LA PARED**
- rule_line_1 (screen, 30.00–38.00) → EN: **Draw the defender first** · ES: **Primero atrae al defensor**
- rule_line_2 (screen, 30.80–38.00) → EN: **Pass, then run past him** · ES: **Pasa y pásalo corriendo**
- cta_chip (screen, 32.30–34.50) → EN: **Who's your go-to wall pass partner?** · ES: **¿Con quién tiras más paredes?**
- follow_cta_card (screen, 34.50–38.00) → EN: **FOLLOW · NEW PLAY MON · WED · FRI** · ES: **SÍGUENOS · JUGADA NUEVA LUN · MIÉ · VIE**
- section_chip_top_left_2 (screen, 29.50–38.00) → EN: **KEY PRINCIPLE** · ES: **PRINCIPIO CLAVE**
- brand_chip_top_left (screen, 29.50–38.00) → EN: **PITCH IQ · WALL PASS** · ES: **PITCH IQ · LA PARED**

**VO EN:** Draw him, pass, run past. Who's your wall pass partner? Follow for a new play every Monday, Wednesday and Friday.  
**VO ES:** Atráelo, pasa y pásalo. ¿Con quién tiras paredes? Síguenos: una jugada nueva cada lunes, miércoles y viernes.  

**Transition:** end.  **Audio/SFX:** 30.0 s soft UI tick per rule line

## Risks per scene

- **S4:** Must end in the exact S2 state.

## Per-shot notes (gaze, motion, sound, cut)

| Shot | Dur | Framing | Gaze starts → ends | What moves | What stays fixed | Sound | Why we cut |
|---|---|---|---|---|---|---|---|
| S1 | 3.5 s | tactical_high, OPEN TIGHT: frame 0-1.2 s close-up on the key duel (players fill ~35-4 | D6 → D6 | nothing (still) | ground mark + lines; whole frame (still) | low stadium ambience bed; short riser 0.3 s | The question is on screen; cut to the setup so the viewer sees what is at stake. |
| S2 | 3.5 s | tactical_high, static | A9 → A9 | nothing (still) | ground mark + lines; whole frame (still) | VO + ambience | The setup is known; cut to option A to show the obstacle. |
| S3 | 6.5 s | tactical_high, static | A8 → D6 | A8 | ground mark + lines; freeze at the end | poke tackle; freeze click + short negative tone | A ends frozen on the error; the open question is 'what if...?', so rewind. |
| S4 | 2.0 s | tactical_high, ease back to the setup framing | D6 → D6 | nothing (still) | ground mark + lines; whole frame (still) | rewind whoosh (original/licensed) | Back on the identical start, so only the variable can explain the difference. |
| S5 | 8.0 s | tactical_high, static | A8 → A8 | A8, A9, D6 | ground mark + lines; freeze at the end | pass kick; one-touch pass; freeze click | B ends frozen on the answer; cut to explain why while the image stays. |
| S6 | 6.0 s | tactical_high, slow 6-degree orbit | D6 → D6 | nothing (still) | ground mark + lines; whole frame (still) | freeze click + ambience ducks -12 dB | The 'why' is answered; cut to the rule. |
| S7 | 8.5 s | tactical_high, static; frozen pitch blurred behind 80% dark overlay | A8 → A8 | nothing (still) | ground mark + lines; whole frame (still) | soft UI tick per rule line | End: rule + follow card. |

Cuts: overlap the last frame of a shot with the first of the next and match the centre and size of the focus (rule 10). In a zoom the focus does not move on screen.
