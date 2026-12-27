# EP038 — Move Onto the Pass / Ataca el pase · storyboard.md

## Three panels (docs/TECNICA_VISUAL.md)

Designed from panel 3 backwards. Panel 3 must answer panel 1: on the last image the viewer can point at the answer. Juan's script approval covers these panels; no production without it.

- **Drawable answer:** Move onto the pass: meet the ball first, already running, so the defender has to react to you.
- **Fixed reference (the ladder):** White ground mark at A9's starting spot (80,50) plus the pitch lines and mowing stripes; anchored to the ground, never moves with a player or the camera, in frame from the setup through the explanation.
- **Single variable:** Only what YOU (striker) (A9) does changes; camera, scale, start, every other actor's path and speed are identical until +0.1 s into the play.  
  ES: Solo cambia lo que hace TÚ (delantero) (A9); cámara, escala, inicio y el recorrido y la velocidad de los demás son idénticos hasta +0.1 s de la jugada.
- **Visible stake (the larva):** the question in the headline stays open until the B freeze.

| Panel | Drawing (positions, direction of movement) | VO EN | VO ES |
|---|---|---|---|
| 1. The question | Start state. A9 (YOU (striker)) at (80,50); B4 (Their centre-back (ON YOU)) at (84.5,52); A8 (Your midfielder (PASSER)) at (64,36). Headline on screen from frame 0. | You wait for the ball. And the defender gets there first. | Esperas el balón. Y el defensor llega primero. |
| 2. The obstacle (same side, same framing) | A, frozen on the error: A9 (YOU (striker)) at (80,50); B4 (Their centre-back (ON YOU)) at (81.5,50.5); A8 (Your midfielder (PASSER)) at (64,36). Movement: B4 step in tight → (81.5,50.5); A8 pass ground → (80,50). | You stand still and wait. He steps in tight before the ball arrives. | Te quedas quieto y esperas. Él se te pega antes de que llegue el balón. |
| 3. The proof | B, frozen on the answer: A9 (YOU (striker)) at (80,44); B4 (Their centre-back (ON YOU)) at (83,48); A8 (Your midfielder (PASSER)) at (64,36). Movement: A9 move onto pass → (75,45); A8 pass ground → (75,45); B4 react and turn → (83,48); A9 carry with momentum → (80,44). | Now you move onto the pass. You meet it first, and you're already running at him. | Ahora atacas el pase. Llegas primero, y ya vas corriendo hacia él. |

**Sources:** [FIFA Training Centre — 1v1 finishing: Beating the defender and scoring (3-05-6)](https://www.fifatrainingcentre.com/en/practice/talent-coach-programme/create-and-finish/1v1-finishing-beating-the-defender-and-score.php); [FIFA Training Centre — Finishing: Offering to receive and score (06-4)](https://www.fifatrainingcentre.com/en/practice/talent-coach-programme/create-and-finish/finishing-offering-to-receive-and-score.php)
  
**Simplifications:** FIFA wording paraphrased: 'move onto the pass to gain momentum and an advantage over the defender'. No interception or goal shown.
  
**Hardest shot:** S5 B · Meet the ball: the contact frame and the plant foot (no gap between foot and ball, no sliding). See the 4-second rehearsal in `handoff.md`.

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
| A8 | A | Your midfielder (PASSER) | Tu volante (PASADOR) | 64 | 36 |
| A9 | A | YOU (striker) | TÚ (delantero) | 80 | 50 |
| A7 | A | Your winger | Tu extremo | 80 | 86 |
| A10 | A | Your attacking midfielder | Tu mediapunta | 70 | 60 |
| B4 | B | Their centre-back (ON YOU) | Su central (SOBRE TI) | 84.5 | 52 |
| B5 | B | Their centre-back | Su central | 86 | 34 |
| B6 | B | Their midfielder | Su volante | 72 | 44 |
| B2 | B | Their full-back | Su lateral | 86 | 76 |

Teams: A = Your team (#2F6BFF); B = Opponent (#FF7A1A)
Initial state: {"ball_holder": "A8", "ball_position": {"x": 64.6, "y": 36.5, "z_m": 0.11}, "positions": "players[].initial_position"}

## S1 · Hook: he gets there first · 00.00–03.50 s

**Camera:** tactical_high, target (78,48), FOV 50°, OPEN TIGHT: frame 0-1.2 s close-up on the key duel (players fill ~35-40% of frame height, ball visible), then pull out to the tactical framing by 2.0 s; then slow push-in 5%.

**Initial state (key actors):** ball holder A8; A9 (80,50); B4 (84.5,52); A8 (64,36); ball {'x': 64.6, 'y': 36.5, 'z_m': 0.11}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 00.20 | highlight | A9 | — | — | 3.3 |  |

**Overlays:**
- hook_headline_xl (screen, 00.00–02.50) → EN: **DON'T WAIT
meet the ball** · ES: **NO ESPERES
ve al balón**
- player_tag_you (A9, 00.00–03.50) → EN: **YOU** · ES: **TÚ**
- label_chip_question (A9, 00.60–03.50) → EN: **WAITING?** · ES: **¿ESPERANDO?**
- section_chip_top_left_2 (screen, 00.00–03.50) → EN: **WHY?** · ES: **¿POR QUÉ?**
- brand_chip_top_left (screen, 00.00–03.50) → EN: **PITCH IQ · 1V1** · ES: **PITCH IQ · 1V1**

**VO EN:** You wait for the ball. And the defender gets there first.  
**VO ES:** Esperas el balón. Y el defensor llega primero.  

**Transition:** cut.  **Audio/SFX:** 0.0 s low stadium ambience bed; 3.2 s short riser 0.3 s

## S2 · Setup: the pass is coming · 03.50–07.50 s

**Camera:** tactical_high, target (78,48), FOV 50°, static.

**Initial state (key actors):** ball holder A8; A9 (80,50); B4 (84.5,52); A8 (64,36); ball {'x': 64, 'y': 36, 'z_m': 0.11}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 03.80 | highlight | A8 | — | — | 3.5 |  |

**Overlays:**
- player_tag_you (A9, 03.50–07.50) → EN: **YOU** · ES: **TÚ**
- pass_option_dashed_white (A8->A9, 04.10–07.50) → EN: **OPTION** · ES: **OPCIÓN**
- fixed_reference_ground_mark ((80,50), 03.50–07.50)
- section_chip_top_left_2 (screen, 03.50–07.50) → EN: **THE SETUP** · ES: **EL PUNTO DE PARTIDA**
- brand_chip_top_left (screen, 03.50–07.50) → EN: **PITCH IQ · 1V1** · ES: **PITCH IQ · 1V1**

**VO EN:** The pass is coming to you on the edge of the box.  
**VO ES:** El pase viene hacia ti en el borde del área.  

**Transition:** cut.  **Audio/SFX:** —

## S3 · A · Standing still · 07.50–14.50 s

**Camera:** tactical_high, target (78,48), FOV 50°, static.

**Initial state (key actors):** ball holder A8; A9 (80,50); B4 (84.5,52); A8 (64,36); ball {'x': 64, 'y': 36, 'z_m': 0.11}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 07.80 | step_in_tight | B4 | — | (84.5,52) → (81.5,50.5) | 1.0 |  |
| 07.80 | pass_ground | A8 | A9 | (64,36) → (80,50) | 1.0 |  |
| 08.90 | freeze_frame | None | — | — | 5.6 | Freeze on the reception: B4 tight on A9's back. |

**Overlays:**
- player_tag_you (A9, 07.50–14.50) → EN: **YOU** · ES: **TÚ**
- pass_line_solid_white (A8->A9, 08.90–14.50)
- red_x_icon_and_ring (B4, 08.90–14.50) → EN: **HE DECIDES** · ES: **DECIDE ÉL**
- fixed_reference_ground_mark ((80,50), 07.50–14.50)
- section_chip_top_left_2 (screen, 07.50–14.50) → EN: **A · WAITING** · ES: **A · ESPERANDO**
- brand_chip_top_left (screen, 07.50–14.50) → EN: **PITCH IQ · 1V1** · ES: **PITCH IQ · 1V1**

**VO EN:** You stand still and wait. He steps in tight before the ball arrives.  
**VO ES:** Te quedas quieto y esperas. Él se te pega antes de que llegue el balón.  

**Transition:** rewind_effect.  **Audio/SFX:** 7.8 s pass; 8.9 s freeze click + short negative tone

## S4 · Reset: same start · 14.50–16.50 s

**Camera:** tactical_high, target (78,48), FOV 50°, ease back to the setup framing.

**Initial state (key actors):** ball holder A9; A9 (80,50); B4 (81.5,50.5); A8 (64,36); ball {'x': 80, 'y': 50, 'z_m': 0.11}

**Rewind restore:** ends exactly on `restore_state_at_end` (master time 0.0 s).

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 14.50 | rewind | None | — | — | 2.0 | Reverse the previous motion at ~4x with rewind treatment (desaturate 40%, chevrons) and end EXACTLY on restore_state_at_end (state at master time 0.0 s). |

**Overlays:**
- rewind_chevrons_center (screen, 14.50–16.50) → EN: **SAME START** · ES: **MISMO INICIO**
- fixed_reference_ground_mark ((80,50), 14.50–16.50)
- section_chip_top_left_2 (screen, 14.50–16.50) → EN: **RESET** · ES: **MISMO INICIO**
- brand_chip_top_left (screen, 14.50–16.50) → EN: **PITCH IQ · 1V1** · ES: **PITCH IQ · 1V1**

**VO EN:** Same start.  
**VO ES:** Mismo inicio.  

**Transition:** cut.  **Audio/SFX:** 14.5 s rewind whoosh (original/licensed)

## S5 · B · Meet the ball · 16.50–24.50 s

**Camera:** tactical_high, target (78,48), FOV 50°, static.

**Initial state (key actors):** ball holder A8; A9 (80,50); B4 (84.5,52); A8 (64,36); ball {'x': 64.6, 'y': 36.5, 'z_m': 0.11}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 16.60 | move_onto_pass | A9 | — | (80,50) → (75,45) | 0.9 |  |
| 16.80 | pass_ground | A8 | A9 | (64,36) → (75,45) | 0.7 |  |
| 17.30 | react_and_turn | B4 | — | (84.5,52) → (83,48) | 1.0 |  |
| 17.60 | carry_with_momentum | A9 | — | (75,45) → (80,44) | 0.9 |  |
| 18.60 | freeze_frame | None | — | — | 5.9 | Freeze: A9 running at B4 with the ball. |

**Overlays:**
- player_tag_you (A9, 16.50–24.50) → EN: **YOU** · ES: **TÚ**
- run_arrow_blue (A9 path, 18.60–24.50)
- pass_line_solid_white (A8->A9, 18.60–24.50)
- label_chip_green_check (A9, 18.60–24.50) → EN: **YOU DECIDE** · ES: **DECIDES TÚ**
- fixed_reference_ground_mark ((80,50), 16.50–24.50)
- section_chip_top_left_2 (screen, 16.50–24.50) → EN: **B · ATTACK THE PASS** · ES: **B · ATACA EL PASE**
- brand_chip_top_left (screen, 16.50–24.50) → EN: **PITCH IQ · 1V1** · ES: **PITCH IQ · 1V1**

**VO EN:** Now you move onto the pass. You meet it first, and you're already running at him.  
**VO ES:** Ahora atacas el pase. Llegas primero, y ya vas corriendo hacia él.  

**Transition:** flash_to_freeze.  **Audio/SFX:** 16.8 s pass; 17.5 s first touch on the run; 18.6 s freeze click

## S6 · Why: moving beats waiting · 24.50–30.50 s

**Camera:** tactical_high, target (78,48), FOV 50°, slow 6-degree orbit.

**Initial state (key actors):** ball holder A9; A9 (80,44); B4 (83,48); A8 (64,36); ball {'x': 80, 'y': 44, 'z_m': 0.11}. Freeze of master time 18.5 s.

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 24.70 | highlight | A9 | — | — | 5.5 |  |

**Overlays:**
- player_tag_you (A9, 24.50–30.50) → EN: **YOU** · ES: **TÚ**
- momentum_arrow_green (A9, 24.90–30.50) → EN: **MOMENTUM** · ES: **IMPULSO**
- source_chip_small (screen, 26.10–30.50) → EN: **FIFA Training Centre** · ES: **FIFA Training Centre**
- fixed_reference_ground_mark ((80,50), 24.50–30.50)
- section_chip_top_left_2 (screen, 24.50–30.50) → EN: **WHY** · ES: **POR QUÉ**
- brand_chip_top_left (screen, 24.50–30.50) → EN: **PITCH IQ · 1V1** · ES: **PITCH IQ · 1V1**

**VO EN:** Standing still, he decides. Moving, you decide, and he has to react.  
**VO ES:** Quieto, decide él. En movimiento, decides tú, y él tiene que reaccionar.  

**Transition:** dark_dissolve_0.4s.  **Audio/SFX:** 24.5 s freeze click + ambience ducks -12 dB

## S7 · Rule card + CTA · 30.50–39.00 s

**Camera:** tactical_high, target (78,48), FOV 50°, static; frozen pitch blurred behind 80% dark overlay.

**Initial state (key actors):** ball holder A9; A9 (80,44); B4 (83,48); A8 (64,36); ball {'x': 80, 'y': 44, 'z_m': 0.11}. Freeze of master time 24.5 s.

**Overlays:**
- title_card (screen, 30.60–39.00) → EN: **MOVE ONTO THE PASS** · ES: **ATACA EL PASE**
- rule_line_1 (screen, 31.00–39.00) → EN: **Don't wait for the ball** · ES: **No esperes el balón**
- rule_line_2 (screen, 31.80–39.00) → EN: **Meet it with speed** · ES: **Ve a buscarlo con velocidad**
- cta_chip (screen, 33.30–35.50) → EN: **Do you wait or attack the pass?** · ES: **¿Esperas o atacas el pase?**
- follow_cta_card (screen, 35.50–39.00) → EN: **FOLLOW · NEW PLAY MON · WED · FRI** · ES: **SÍGUENOS · JUGADA NUEVA LUN · MIÉ · VIE**
- section_chip_top_left_2 (screen, 30.50–39.00) → EN: **KEY PRINCIPLE** · ES: **PRINCIPIO CLAVE**
- brand_chip_top_left (screen, 30.50–39.00) → EN: **PITCH IQ · 1V1** · ES: **PITCH IQ · 1V1**

**VO EN:** Meet the ball, don't wait for it. Do you wait or attack the pass? Follow for a new play every Monday, Wednesday and Friday.  
**VO ES:** Ve al balón, no lo esperes. ¿Esperas o atacas el pase? Síguenos: una jugada nueva cada lunes, miércoles y viernes.  

**Transition:** end.  **Audio/SFX:** 31.0 s soft UI tick per rule line

## Risks per scene

- **S4:** Must end in the exact S2 state.

## Per-shot notes (gaze, motion, sound, cut)

| Shot | Dur | Framing | Gaze starts → ends | What moves | What stays fixed | Sound | Why we cut |
|---|---|---|---|---|---|---|---|
| S1 | 3.5 s | tactical_high, OPEN TIGHT: frame 0-1.2 s close-up on the key duel (players fill ~35-4 | A9 → A9 | nothing (still) | ground mark + lines; whole frame (still) | low stadium ambience bed; short riser 0.3 s | The question is on screen; cut to the setup so the viewer sees what is at stake. |
| S2 | 4.0 s | tactical_high, static | A8 → A8 | nothing (still) | ground mark + lines; whole frame (still) | VO + ambience | The setup is known; cut to option A to show the obstacle. |
| S3 | 7.0 s | tactical_high, static | B4 → A9 | A8, B4 | ground mark + lines; freeze at the end | pass; freeze click + short negative tone | A ends frozen on the error; the open question is 'what if...?', so rewind. |
| S4 | 2.0 s | tactical_high, ease back to the setup framing | A9 → A9 | nothing (still) | ground mark + lines; whole frame (still) | rewind whoosh (original/licensed) | Back on the identical start, so only the variable can explain the difference. |
| S5 | 8.0 s | tactical_high, static | A9 → A9 | A8, A9, B4 | ground mark + lines; freeze at the end | pass; first touch on the run; freeze click | B ends frozen on the answer; cut to explain why while the image stays. |
| S6 | 6.0 s | tactical_high, slow 6-degree orbit | A9 → A9 | nothing (still) | ground mark + lines; whole frame (still) | freeze click + ambience ducks -12 dB | The 'why' is answered; cut to the rule. |
| S7 | 8.5 s | tactical_high, static; frozen pitch blurred behind 80% dark overlay | A9 → A9 | nothing (still) | ground mark + lines; whole frame (still) | soft UI tick per rule line | End: rule + follow card. |

Cuts: overlap the last frame of a shot with the first of the next and match the centre and size of the focus (rule 10). In a zoom the focus does not move on screen.
