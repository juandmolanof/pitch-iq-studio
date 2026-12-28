# EP033 — Cover Your Teammate: The Second Defender / Cubre a tu compañero: el segundo defensor · storyboard.md

## Three panels (docs/TECNICA_VISUAL.md)

Designed from panel 3 backwards. Panel 3 must answer panel 1: on the last image the viewer can point at the answer. Juan's script approval covers these panels; no production without it.

- **Drawable answer:** The second defender drops goal-side at an angle behind the presser, so if the presser is beaten the cover is already there to engage.
- **Fixed reference (the ladder):** White ground mark at D6's starting spot (66,50) plus the pitch lines and mowing stripes; anchored to the ground, never moves with a player or the camera, in frame from the setup through the explanation.
- **Single variable:** Only what Our midfielder (YOU: THE COVER) (D8) does changes; camera, scale, start, every other actor's path and speed are identical until +0 s into the play.  
  ES: Solo cambia lo que hace Nuestro volante (TÚ: LA COBERTURA) (D8); cámara, escala, inicio y el recorrido y la velocidad de los demás son idénticos hasta +0 s de la jugada.
- **Visible stake (the larva):** the question in the headline stays open until the B freeze.

| Panel | Drawing (positions, direction of movement) | VO EN | VO ES |
|---|---|---|---|
| 1. The question | Start state. D6 (Our midfielder (THE PRESSER)) at (66,50); D8 (Our midfielder (YOU: THE COVER)) at (66,60); A10 (Their attacking midfielder (ON THE BALL)) at (62,50). Headline on screen from frame 0. | One dribble beats two defenders. How is that possible? | Un regate supera a dos defensores. ¿Cómo es posible? |
| 2. The obstacle (same side, same framing) | A, frozen on the error: D6 (Our midfielder (THE PRESSER)) at (66,47); D8 (Our midfielder (YOU: THE COVER)) at (66,60); A10 (Their attacking midfielder (ON THE BALL)) at (73,45). Movement: D6 press → (64,50); A10 beat presser → (73,45); D6 turn → (66,47). | You stand level with him. One dribble past him, and you're both beaten. | Te pones en línea con él. Un regate y quedan los dos superados. |
| 3. The proof | B, frozen on the answer: D6 (Our midfielder (THE PRESSER)) at (66,47); D8 (Our midfielder (YOU: THE COVER)) at (73,47); A10 (Their attacking midfielder (ON THE BALL)) at (73,45). Movement: D8 cover angle → (72,55); D6 press → (64,50); A10 beat presser → (73,45); D6 turn → (66,47). | Now you drop behind him, at an angle. He gets beaten, but you're already there. | Ahora te pones detrás de él, en ángulo. Lo superan, pero tú ya estás ahí. |

**Sources:** [Playspedia — Pressure, cover, balance in soccer](https://playspedia.com/articles/pressure-cover-balance-soccer); [Holliston Soccer — Basic defending (PDF)](https://hollistonsoccer.org/wp-content/uploads/2014/05/Basic-Defending.pdf)
  
**Simplifications:** Distances are approximate ('a few metres'); no numbers on screen. Different from EP014 (that was the presser's own technique); this is the teammate's position.
  
**Hardest shot:** S5 B · Behind, at an angle: the contact frame and the plant foot (no gap between foot and ball, no sliding). See the 4-second rehearsal in `handoff.md`.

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
| A10 | A | Their attacking midfielder (ON THE BALL) | Su mediapunta (CON BALÓN) | 62 | 50 |
| A9 | A | Their striker | Su delantero | 82 | 62 |
| A8 | A | Their midfielder | Su volante | 58 | 70 |
| D6 | D | Our midfielder (THE PRESSER) | Nuestro volante (EL QUE PRESIONA) | 66 | 50 |
| D8 | D | Our midfielder (YOU: THE COVER) | Nuestro volante (TÚ: LA COBERTURA) | 66 | 60 |
| D4 | D | Our centre-back | Nuestro central | 84 | 50 |
| D5 | D | Our centre-back | Nuestro central | 84 | 64 |

Teams: A = Attacking team (in possession) (#2F6BFF); D = Defending team (#FF7A1A)
Initial state: {"ball_holder": "A10", "ball_position": {"x": 62.6, "y": 50, "z_m": 0.11}, "positions": "players[].initial_position"}

## S1 · Hook: two beaten · 00.00–03.50 s

**Camera:** tactical_high, target (70,55), FOV 52°, OPEN TIGHT: frame 0-1.2 s close-up on the key duel (players fill ~35-40% of frame height, ball visible), then pull out to the tactical framing by 2.0 s; then slow push-in 5%.

**Initial state (key actors):** ball holder A10; D6 (66,50); D8 (66,60); A10 (62,50); ball {'x': 62.6, 'y': 50, 'z_m': 0.11}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 00.20 | highlight | D8 | — | — | 3.3 |  |

**Overlays:**
- hook_headline_xl (screen, 00.00–02.50) → EN: **NEVER LEVEL
cover him** · ES: **NUNCA EN LÍNEA
cúbrelo**
- label_chip_question (D8, 00.60–03.50) → EN: **YOU** · ES: **TÚ**
- section_chip_top_left_2 (screen, 00.00–03.50) → EN: **HOW?** · ES: **¿CÓMO?**
- brand_chip_top_left (screen, 00.00–03.50) → EN: **PITCH IQ · COVER** · ES: **PITCH IQ · COBERTURA**

**VO EN:** One dribble beats two defenders. How is that possible?  
**VO ES:** Un regate supera a dos defensores. ¿Cómo es posible?  

**Transition:** cut.  **Audio/SFX:** 0.0 s low stadium ambience bed; 3.2 s short riser 0.3 s

## S2 · Setup: presser and cover · 03.50–07.50 s

**Camera:** tactical_high, target (70,55), FOV 52°, static.

**Initial state (key actors):** ball holder A10; D6 (66,50); D8 (66,60); A10 (62,50); ball {'x': 62, 'y': 50, 'z_m': 0.11}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 03.80 | highlight | D8 | — | — | 3.5 |  |

**Overlays:**
- label_chip_orange_ring (D6, 03.50–07.50) → EN: **PRESSER** · ES: **PRESIONA**
- label_chip_white (D8, 04.10–07.50) → EN: **YOU** · ES: **TÚ**
- fixed_reference_ground_mark ((66,50), 03.50–07.50)
- section_chip_top_left_2 (screen, 03.50–07.50) → EN: **THE SETUP** · ES: **EL PUNTO DE PARTIDA**
- brand_chip_top_left (screen, 03.50–07.50) → EN: **PITCH IQ · COVER** · ES: **PITCH IQ · COBERTURA**

**VO EN:** Your teammate presses the ball. Where do you stand?  
**VO ES:** Tu compañero presiona el balón. ¿Dónde te pones tú?  

**Transition:** cut.  **Audio/SFX:** —

## S3 · A · Level · 07.50–14.00 s

**Camera:** tactical_high, target (70,55), FOV 52°, static.

**Initial state (key actors):** ball holder A10; D6 (66,50); D8 (66,60); A10 (62,50); ball {'x': 62, 'y': 50, 'z_m': 0.11}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 07.70 | press | D6 | — | (66,50) → (64,50) | 0.4 |  |
| 08.10 | beat_presser | A10 | — | (62,50) → (73,45) | 1.5 |  |
| 08.30 | turn | D6 | — | (64,50) → (66,47) | 0.6 |  |
| 09.70 | freeze_frame | None | — | — | 4.3 | A10 past both, open space ahead. |

**Overlays:**
- level_line_red (D6-D8, 07.50–14.00) → EN: **LEVEL** · ES: **EN LÍNEA**
- red_x_icon_and_ring (D8, 09.70–14.00) → EN: **BOTH BEATEN** · ES: **LOS DOS SUPERADOS**
- fixed_reference_ground_mark ((66,50), 07.50–14.00)
- section_chip_top_left_2 (screen, 07.50–14.00) → EN: **A · LEVEL** · ES: **A · EN LÍNEA**
- brand_chip_top_left (screen, 07.50–14.00) → EN: **PITCH IQ · COVER** · ES: **PITCH IQ · COBERTURA**

**VO EN:** You stand level with him. One dribble past him, and you're both beaten.  
**VO ES:** Te pones en línea con él. Un regate y quedan los dos superados.  

**Transition:** rewind_effect.  **Audio/SFX:** 8.1 s touch; 9.7 s freeze click + short negative tone

## S4 · Reset: same start · 14.00–16.00 s

**Camera:** tactical_high, target (70,55), FOV 52°, ease back to the setup framing.

**Initial state (key actors):** ball holder A10; D6 (66,47); D8 (66,60); A10 (73,45); ball {'x': 73, 'y': 45, 'z_m': 0.11}

**Rewind restore:** ends exactly on `restore_state_at_end` (master time 0.0 s).

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 14.00 | rewind | None | — | — | 2.0 | Reverse the previous motion at ~4x with rewind treatment (desaturate 40%, chevrons) and end EXACTLY on restore_state_at_end (state at master time 0.0 s). |

**Overlays:**
- rewind_chevrons_center (screen, 14.00–16.00) → EN: **SAME START** · ES: **MISMO INICIO**
- fixed_reference_ground_mark ((66,50), 14.00–16.00)
- section_chip_top_left_2 (screen, 14.00–16.00) → EN: **RESET** · ES: **MISMO INICIO**
- brand_chip_top_left (screen, 14.00–16.00) → EN: **PITCH IQ · COVER** · ES: **PITCH IQ · COBERTURA**

**VO EN:** Same start.  
**VO ES:** Mismo inicio.  

**Transition:** cut.  **Audio/SFX:** 14.0 s rewind whoosh (original/licensed)

## S5 · B · Behind, at an angle · 16.00–24.00 s

**Camera:** tactical_high, target (70,55), FOV 52°, static.

**Initial state (key actors):** ball holder A10; D6 (66,50); D8 (66,60); A10 (62,50); ball {'x': 62.6, 'y': 50, 'z_m': 0.11}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 16.00 | cover_angle | D8 | — | (66,60) → (72,55) | 0.8 |  |
| 16.20 | press | D6 | — | (66,50) → (64,50) | 0.4 |  |
| 16.60 | beat_presser | A10 | — | (62,50) → (73,45) | 1.5 |  |
| 16.80 | turn | D6 | — | (64,50) → (66,47) | 0.6 |  |
| 17.40 | engage | D8 | — | (72,55) → (73,47) | 0.8 |  |
| 18.30 | freeze_frame | None | — | — | 5.7 | D8 engages A10, no foul. |

**Overlays:**
- cover_angle_green (D6-D8, 16.00–24.00) → EN: **COVER** · ES: **COBERTURA**
- label_chip_green_check (D8, 18.30–24.00) → EN: **ALREADY THERE** · ES: **YA ESTÁS AHÍ**
- fixed_reference_ground_mark ((66,50), 16.00–24.00)
- section_chip_top_left_2 (screen, 16.00–24.00) → EN: **B · COVER** · ES: **B · COBERTURA**
- brand_chip_top_left (screen, 16.00–24.00) → EN: **PITCH IQ · COVER** · ES: **PITCH IQ · COBERTURA**

**VO EN:** Now you drop behind him, at an angle. He gets beaten, but you're already there.  
**VO ES:** Ahora te pones detrás de él, en ángulo. Lo superan, pero tú ya estás ahí.  

**Transition:** flash_to_freeze.  **Audio/SFX:** 17.0 s touch; 18.3 s freeze click

## S6 · Why: behind, at an angle · 24.00–30.00 s

**Camera:** tactical_high, target (70,55), FOV 52°, slow 6-degree orbit.

**Initial state (key actors):** ball holder A10; D6 (64,50); D8 (72,55); A10 (63.47,49.33); ball {'x': 63.47, 'y': 49.33, 'z_m': 0.11}. Freeze of master time 16.8 s.

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 24.20 | highlight | D8 | — | — | 5.5 |  |

**Overlays:**
- cover_angle_green (D6-D8, 24.20–30.00) → EN: **BEHIND · ANGLE** · ES: **DETRÁS · ÁNGULO**
- fixed_reference_ground_mark ((66,50), 24.00–30.00)
- section_chip_top_left_2 (screen, 24.00–30.00) → EN: **THE RULE** · ES: **LA REGLA**
- brand_chip_top_left (screen, 24.00–30.00) → EN: **PITCH IQ · COVER** · ES: **PITCH IQ · COBERTURA**

**VO EN:** Behind, at an angle, never level. And with cover, your teammate can press harder.  
**VO ES:** Detrás, en ángulo, nunca en línea. Y con cobertura, tu compañero puede presionar más fuerte.  

**Transition:** dark_dissolve_0.4s.  **Audio/SFX:** 24.0 s freeze click + ambience ducks -12 dB

## S7 · Rule card + CTA · 30.00–38.50 s

**Camera:** tactical_high, target (70,55), FOV 52°, static; frozen pitch blurred behind 80% dark overlay.

**Initial state (key actors):** ball holder A10; D6 (66,47); D8 (73,47); A10 (73,45); ball {'x': 73, 'y': 45, 'z_m': 0.11}. Freeze of master time 24.0 s.

**Overlays:**
- title_card (screen, 30.10–38.50) → EN: **THE SECOND DEFENDER** · ES: **EL SEGUNDO DEFENSOR**
- rule_line_1 (screen, 30.50–38.50) → EN: **Behind your teammate** · ES: **Detrás de tu compañero**
- rule_line_2 (screen, 31.30–38.50) → EN: **At an angle, never level** · ES: **En ángulo, nunca en línea**
- cta_chip (screen, 32.80–35.00) → EN: **Do you stand level or behind your teammate?** · ES: **¿Te pones en línea o detrás de tu compañero?**
- follow_cta_card (screen, 35.00–38.50) → EN: **FOLLOW · NEW PLAY MON · WED · FRI** · ES: **SÍGUENOS · JUGADA NUEVA LUN · MIÉ · VIE**
- section_chip_top_left_2 (screen, 30.00–38.50) → EN: **KEY PRINCIPLE** · ES: **PRINCIPIO CLAVE**
- brand_chip_top_left (screen, 30.00–38.50) → EN: **PITCH IQ · COVER** · ES: **PITCH IQ · COBERTURA**

**VO EN:** Behind, at an angle, never level. Where do you stand? Follow for a new play every Monday, Wednesday and Friday.  
**VO ES:** Detrás, en ángulo, nunca en línea. ¿Dónde te pones? Síguenos: una jugada nueva cada lunes, miércoles y viernes.  

**Transition:** end.  **Audio/SFX:** 30.5 s soft UI tick per rule line

## Risks per scene

- **S4:** Must end in the exact S2 state.

## Per-shot notes (gaze, motion, sound, cut)

| Shot | Dur | Framing | Gaze starts → ends | What moves | What stays fixed | Sound | Why we cut |
|---|---|---|---|---|---|---|---|
| S1 | 3.5 s | tactical_high, OPEN TIGHT: frame 0-1.2 s close-up on the key duel (players fill ~35-4 | D8 → D8 | nothing (still) | ground mark + lines; whole frame (still) | low stadium ambience bed; short riser 0.3 s | The question is on screen; cut to the setup so the viewer sees what is at stake. |
| S2 | 4.0 s | tactical_high, static | D8 → D8 | nothing (still) | ground mark + lines; whole frame (still) | VO + ambience | The setup is known; cut to option A to show the obstacle. |
| S3 | 6.5 s | tactical_high, static | D6 → D6 | A10, D6 | ground mark + lines; freeze at the end | touch; freeze click + short negative tone | A ends frozen on the error; the open question is 'what if...?', so rewind. |
| S4 | 2.0 s | tactical_high, ease back to the setup framing | A10 → A10 | nothing (still) | ground mark + lines; whole frame (still) | rewind whoosh (original/licensed) | Back on the identical start, so only the variable can explain the difference. |
| S5 | 8.0 s | tactical_high, static | D8 → D8 | A10, D6, D8 | ground mark + lines; freeze at the end | touch; freeze click | B ends frozen on the answer; cut to explain why while the image stays. |
| S6 | 6.0 s | tactical_high, slow 6-degree orbit | D8 → D8 | nothing (still) | ground mark + lines; whole frame (still) | freeze click + ambience ducks -12 dB | The 'why' is answered; cut to the rule. |
| S7 | 8.5 s | tactical_high, static; frozen pitch blurred behind 80% dark overlay | A10 → A10 | nothing (still) | ground mark + lines; whole frame (still) | soft UI tick per rule line | End: rule + follow card. |

Cuts: overlap the last frame of a shot with the first of the next and match the centre and size of the focus (rule 10). In a zoom the focus does not move on screen.
