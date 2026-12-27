# EP050 — The Blind-Side Run / La carrera a la espalda · storyboard.md

## Three panels (docs/TECNICA_VISUAL.md)

Designed from panel 3 backwards. Panel 3 must answer panel 1: on the last image the viewer can point at the answer. Juan's script approval covers these panels; no production without it.

- **Drawable answer:** Wait until the defender watches the ball, then run around his back (blind side) into the space behind him; start level with him so you are onside when the pass is played.
- **Fixed reference (the ladder):** White ground mark at A9's starting spot (82,58) plus the pitch lines and mowing stripes; anchored to the ground, never moves with a player or the camera, in frame from the setup through the explanation.
- **Single variable:** Only what YOU (striker) (A9) does changes; camera, scale, start, every other actor's path and speed are identical until +0.2 s into the play.  
  ES: Solo cambia lo que hace TÚ (delantero) (A9); cámara, escala, inicio y el recorrido y la velocidad de los demás son idénticos hasta +0.2 s de la jugada.
- **Visible stake (the larva):** the question in the headline stays open until the B freeze.

| Panel | Drawing (positions, direction of movement) | VO EN | VO ES |
|---|---|---|---|
| 1. The question | Start state. A9 (YOU (striker)) at (82,58); B5 (Their centre-back (YOUR MARKER)) at (84,55); A10 (Your attacking midfielder (ON THE BALL)) at (65,40). Headline on screen from frame 0. | Want to get behind him? Go where he can't see you. | ¿Quieres ganarle la espalda? Ve donde no te ve. |
| 2. The obstacle (same side, same framing) | A, frozen on the error: A9 (YOU (striker)) at (77,52); B5 (Their centre-back (YOUR MARKER)) at (78.5,51); A10 (Your attacking midfielder (ON THE BALL)) at (65,40). Movement: A9 come to ball → (77,52); B5 step in to intercept → (78.5,51); A10 pass ground → (77,52). | You come in front of him. He sees you, and steps in to cut it out. | Te pones delante de él. Te ve, y se adelanta para cortar. |
| 3. The proof | B, frozen on the answer: A9 (YOU (striker)) at (93,50); B5 (Their centre-back (YOUR MARKER)) at (88,53); A10 (Your attacking midfielder (ON THE BALL)) at (65,40). Movement: A9 drift blind side → (83,63); A9 blind side run in behind → (93,50); A10 pass ground → (91.67,51.73); B5 late turn → (88,53). | Now, while he watches the ball, you run around his back, starting level with him. | Ahora, mientras él mira el balón, corres por su espalda, saliendo en línea con él. |

**Sources:** [FIFA Training Centre — 4v4 small-sided game: Winning your individual battles (3-05-5b)](https://www.fifatrainingcentre.com/en/practice/talent-coach-programme/create-and-finish/4v4-small-sided-game-winning-your-individual-battles.php); [IFAB — Law 11: Offside](https://www.theifab.com/laws/latest/offside/)
  
**Simplifications:** FIFA coaching point paraphrased (outside the marker's vision → blind-side run to attack the space behind the defender). Offside: A9 is level with the second-last defender when the pass is played (Law 11); clear, not marginal.
  
**Hardest shot:** S5 B · Around his back: the contact frame and the plant foot (no gap between foot and ball, no sliding). See the 4-second rehearsal in `handoff.md`.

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
| A10 | A | Your attacking midfielder (ON THE BALL) | Tu mediapunta (CON BALÓN) | 65 | 40 |
| A9 | A | YOU (striker) | TÚ (delantero) | 82 | 58 |
| A7 | A | Your winger | Tu extremo | 80 | 88 |
| A8 | A | Your midfielder | Tu volante | 58 | 60 |
| B5 | B | Their centre-back (YOUR MARKER) | Su central (TU MARCA) | 84 | 55 |
| B4 | B | Their centre-back | Su central | 84 | 38 |
| B2 | B | Their full-back | Su lateral | 82 | 78 |
| B6 | B | Their midfielder | Su volante | 70 | 48 |
| B1 | B | Their goalkeeper | Su arquero | 98 | 50 |

Teams: A = Your team (#2F6BFF); B = Opponent (#FF7A1A)
Initial state: {"ball_holder": "A10", "ball_position": {"x": 65.6, "y": 40.5, "z_m": 0.11}, "positions": "players[].initial_position"}

## S1 · Hook: where he can't see · 00.00–03.50 s

**Camera:** tactical_high, target (82,52), FOV 52°, OPEN TIGHT: frame 0-1.2 s close-up on the key duel (players fill ~35-40% of frame height, ball visible), then pull out to the tactical framing by 2.0 s; then slow push-in 5%.

**Initial state (key actors):** ball holder A10; A9 (82,58); B5 (84,55); A10 (65,40); ball {'x': 65.6, 'y': 40.5, 'z_m': 0.11}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 00.20 | highlight | A9 | — | — | 3.3 |  |

**Overlays:**
- hook_headline_xl (screen, 00.00–02.50) → EN: **HE CAN'T SEE YOU
run behind him** · ES: **NO TE VE
ve a su espalda**
- player_tag_you (A9, 00.00–03.50) → EN: **YOU** · ES: **TÚ**
- vision_cone_orange (B5, 00.60–03.50)
- section_chip_top_left_2 (screen, 00.00–03.50) → EN: **IN BEHIND?** · ES: **¿A LA ESPALDA?**
- brand_chip_top_left (screen, 00.00–03.50) → EN: **PITCH IQ · 1V1** · ES: **PITCH IQ · 1V1**

**VO EN:** Want to get behind him? Go where he can't see you.  
**VO ES:** ¿Quieres ganarle la espalda? Ve donde no te ve.  

**Transition:** cut.  **Audio/SFX:** 0.0 s low stadium ambience bed; 3.2 s short riser 0.3 s

## S2 · Setup: he watches the ball · 03.50–07.50 s

**Camera:** tactical_high, target (82,52), FOV 52°, static.

**Initial state (key actors):** ball holder A10; A9 (82,58); B5 (84,55); A10 (65,40); ball {'x': 65, 'y': 40, 'z_m': 0.11}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 03.80 | highlight | B5 | — | — | 3.5 |  |

**Overlays:**
- player_tag_you (A9, 03.50–07.50) → EN: **YOU** · ES: **TÚ**
- vision_cone_orange (B5, 03.80–07.50) → EN: **HE SEES** · ES: **LO QUE VE**
- fixed_reference_ground_mark ((82,58), 03.50–07.50)
- section_chip_top_left_2 (screen, 03.50–07.50) → EN: **THE SETUP** · ES: **EL PUNTO DE PARTIDA**
- brand_chip_top_left (screen, 03.50–07.50) → EN: **PITCH IQ · 1V1** · ES: **PITCH IQ · 1V1**

**VO EN:** He's watching the ball. You're behind his shoulder.  
**VO ES:** Él mira el balón. Tú estás detrás de su hombro.  

**Transition:** cut.  **Audio/SFX:** —

## S3 · A · In front of him · 07.50–14.50 s

**Camera:** tactical_high, target (82,52), FOV 52°, static.

**Initial state (key actors):** ball holder A10; A9 (82,58); B5 (84,55); A10 (65,40); ball {'x': 65, 'y': 40, 'z_m': 0.11}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 07.70 | come_to_ball | A9 | — | (82,58) → (77,52) | 0.9 |  |
| 08.30 | step_in_to_intercept | B5 | — | (84,55) → (78.5,51) | 0.8 |  |
| 08.40 | pass_ground | A10 | A9 | (65,40) → (77,52) | 0.7 |  |
| 09.10 | freeze_frame | None | — | — | 5.4 | Freeze as B5 reaches the passing lane, before the touch. |

**Overlays:**
- player_tag_you (A9, 07.50–14.50) → EN: **YOU** · ES: **TÚ**
- vision_cone_orange (B5, 07.50–09.10)
- pass_line_solid_white (A10->A9, 09.10–14.50)
- red_x_icon_and_ring (A9, 09.10–14.50) → EN: **HE SEES YOU** · ES: **TE VE**
- fixed_reference_ground_mark ((82,58), 07.50–14.50)
- section_chip_top_left_2 (screen, 07.50–14.50) → EN: **A · IN FRONT** · ES: **A · DELANTE**
- brand_chip_top_left (screen, 07.50–14.50) → EN: **PITCH IQ · 1V1** · ES: **PITCH IQ · 1V1**

**VO EN:** You come in front of him. He sees you, and steps in to cut it out.  
**VO ES:** Te pones delante de él. Te ve, y se adelanta para cortar.  

**Transition:** rewind_effect.  **Audio/SFX:** 8.4 s pass; 9.1 s freeze click + short negative tone

## S4 · Reset: same start · 14.50–16.50 s

**Camera:** tactical_high, target (82,52), FOV 52°, ease back to the setup framing.

**Initial state (key actors):** ball holder A9; A9 (77,52); B5 (78.5,51); A10 (65,40); ball {'x': 77, 'y': 52, 'z_m': 0.11}

**Rewind restore:** ends exactly on `restore_state_at_end` (master time 0.0 s).

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 14.50 | rewind | None | — | — | 2.0 | Reverse the previous motion at ~4x with rewind treatment (desaturate 40%, chevrons) and end EXACTLY on restore_state_at_end (state at master time 0.0 s). |

**Overlays:**
- rewind_chevrons_center (screen, 14.50–16.50) → EN: **SAME START** · ES: **MISMO INICIO**
- fixed_reference_ground_mark ((82,58), 14.50–16.50)
- section_chip_top_left_2 (screen, 14.50–16.50) → EN: **RESET** · ES: **MISMO INICIO**
- brand_chip_top_left (screen, 14.50–16.50) → EN: **PITCH IQ · 1V1** · ES: **PITCH IQ · 1V1**

**VO EN:** Same start.  
**VO ES:** Mismo inicio.  

**Transition:** cut.  **Audio/SFX:** 14.5 s rewind whoosh (original/licensed)

## S5 · B · Around his back · 16.50–24.50 s

**Camera:** tactical_high, target (82,52), FOV 52°, static.

**Initial state (key actors):** ball holder A10; A9 (82,58); B5 (84,55); A10 (65,40); ball {'x': 65.6, 'y': 40.5, 'z_m': 0.11}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 16.70 | drift_blind_side | A9 | — | (82,58) → (83,63) | 0.8 |  |
| 17.50 | blind_side_run_in_behind | A9 | — | (83,63) → (93,50) | 1.5 |  |
| 17.60 | pass_ground | A10 | A9 | (65,40) → (91.67,51.73) | 1.2 | Pass played with A9 just behind B5 (x ≈ 83.7 vs 84): onside. |
| 18.00 | late_turn | B5 | — | (84,55) → (88,53) | 0.9 |  |
| 19.10 | freeze_frame | None | — | — | 5.4 | Freeze on the reception in behind, no shot. |

**Overlays:**
- player_tag_you (A9, 16.50–24.50) → EN: **YOU** · ES: **TÚ**
- vision_cone_orange (B5, 16.50–18.00)
- offside_line_dashed_white (x=84, 17.50–18.10) → EN: **ONSIDE** · ES: **HABILITADO**
- pass_line_solid_white (A10->A9, 19.10–24.50)
- label_chip_green_check (A9, 19.10–24.50) → EN: **IN BEHIND** · ES: **A SU ESPALDA**
- fixed_reference_ground_mark ((82,58), 16.50–24.50)
- section_chip_top_left_2 (screen, 16.50–24.50) → EN: **B · BLIND SIDE** · ES: **B · LADO CIEGO**
- brand_chip_top_left (screen, 16.50–24.50) → EN: **PITCH IQ · 1V1** · ES: **PITCH IQ · 1V1**

**VO EN:** Now, while he watches the ball, you run around his back, starting level with him.  
**VO ES:** Ahora, mientras él mira el balón, corres por su espalda, saliendo en línea con él.  

**Transition:** flash_to_freeze.  **Audio/SFX:** 17.5 s sneaker burst; 17.6 s through pass; 19.1 s freeze click

## S6 · Why: he can't see you · 24.50–30.50 s

**Camera:** tactical_high, target (82,52), FOV 52°, slow 6-degree orbit.

**Initial state (key actors):** ball holder None; A9 (83.67,62.13); B5 (84,55); A10 (65,40); ball {'x': 65.0, 'y': 40.0, 'z_m': 0.11}. Freeze of master time 17.6 s.

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 24.70 | highlight | B5 | — | — | 5.5 |  |

**Overlays:**
- player_tag_you (A9, 24.50–30.50) → EN: **YOU** · ES: **TÚ**
- vision_cone_orange (B5, 24.70–30.50)
- offside_line_dashed_white (x=84, 25.10–30.50) → EN: **LEVEL = ONSIDE** · ES: **EN LÍNEA = HABILITADO**
- source_chip_small (screen, 26.10–30.50) → EN: **FIFA TC · IFAB Law 11** · ES: **FIFA TC · Regla 11 IFAB**
- fixed_reference_ground_mark ((82,58), 24.50–30.50)
- section_chip_top_left_2 (screen, 24.50–30.50) → EN: **WHY** · ES: **POR QUÉ**
- brand_chip_top_left (screen, 24.50–30.50) → EN: **PITCH IQ · 1V1** · ES: **PITCH IQ · 1V1**

**VO EN:** He can't mark what he can't see. Start level, so you stay onside.  
**VO ES:** No puede marcar lo que no ve. Sal en línea con él, para no quedar en fuera de juego.  

**Transition:** dark_dissolve_0.4s.  **Audio/SFX:** 24.5 s freeze click + ambience ducks -12 dB

## S7 · Rule card + CTA · 30.50–39.00 s

**Camera:** tactical_high, target (82,52), FOV 52°, static; frozen pitch blurred behind 80% dark overlay.

**Initial state (key actors):** ball holder A9; A9 (93,50); B5 (88,53); A10 (65,40); ball {'x': 93, 'y': 50, 'z_m': 0.11}. Freeze of master time 24.5 s.

**Overlays:**
- title_card (screen, 30.60–39.00) → EN: **BLIND-SIDE RUN** · ES: **CARRERA A LA ESPALDA**
- rule_line_1 (screen, 31.00–39.00) → EN: **Wait until he watches the ball** · ES: **Espera a que mire el balón**
- rule_line_2 (screen, 31.80–39.00) → EN: **Run behind his back, onside** · ES: **Corre a su espalda, habilitado**
- cta_chip (screen, 33.30–35.50) → EN: **Do you ask for it in front or behind?** · ES: **¿La pides delante o a la espalda?**
- follow_cta_card (screen, 35.50–39.00) → EN: **FOLLOW · NEW PLAY MON · WED · FRI** · ES: **SÍGUENOS · JUGADA NUEVA LUN · MIÉ · VIE**
- section_chip_top_left_2 (screen, 30.50–39.00) → EN: **KEY PRINCIPLE** · ES: **PRINCIPIO CLAVE**
- brand_chip_top_left (screen, 30.50–39.00) → EN: **PITCH IQ · 1V1** · ES: **PITCH IQ · 1V1**

**VO EN:** Run where he can't see you. Do you ask for it in front or behind? Follow for a new play every Monday, Wednesday and Friday.  
**VO ES:** Corre donde no te ve. ¿La pides delante o a la espalda? Síguenos: una jugada nueva cada lunes, miércoles y viernes.  

**Transition:** end.  **Audio/SFX:** 31.0 s soft UI tick per rule line

## Risks per scene

- **S4:** Must end in the exact S2 state.

## Per-shot notes (gaze, motion, sound, cut)

| Shot | Dur | Framing | Gaze starts → ends | What moves | What stays fixed | Sound | Why we cut |
|---|---|---|---|---|---|---|---|
| S1 | 3.5 s | tactical_high, OPEN TIGHT: frame 0-1.2 s close-up on the key duel (players fill ~35-4 | A9 → A9 | nothing (still) | ground mark + lines; whole frame (still) | low stadium ambience bed; short riser 0.3 s | The question is on screen; cut to the setup so the viewer sees what is at stake. |
| S2 | 4.0 s | tactical_high, static | B5 → B5 | nothing (still) | ground mark + lines; whole frame (still) | VO + ambience | The setup is known; cut to option A to show the obstacle. |
| S3 | 7.0 s | tactical_high, static | A9 → A9 | A10, A9, B5 | ground mark + lines; freeze at the end | pass; freeze click + short negative tone | A ends frozen on the error; the open question is 'what if...?', so rewind. |
| S4 | 2.0 s | tactical_high, ease back to the setup framing | A9 → A9 | nothing (still) | ground mark + lines; whole frame (still) | rewind whoosh (original/licensed) | Back on the identical start, so only the variable can explain the difference. |
| S5 | 8.0 s | tactical_high, static | A9 → B5 | A10, A9, B5 | ground mark + lines; freeze at the end | sneaker burst; through pass; freeze click | B ends frozen on the answer; cut to explain why while the image stays. |
| S6 | 6.0 s | tactical_high, slow 6-degree orbit | B5 → B5 | nothing (still) | ground mark + lines; whole frame (still) | freeze click + ambience ducks -12 dB | The 'why' is answered; cut to the rule. |
| S7 | 8.5 s | tactical_high, static; frozen pitch blurred behind 80% dark overlay | A9 → A9 | nothing (still) | ground mark + lines; whole frame (still) | soft UI tick per rule line | End: rule + follow card. |

Cuts: overlap the last frame of a shot with the first of the next and match the centre and size of the focus (rule 10). In a zoom the focus does not move on screen.
