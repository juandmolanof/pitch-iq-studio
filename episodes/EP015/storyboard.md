# EP015 — Counter-Press: The Seconds After Losing It / Presión tras pérdida · storyboard.md

## Three panels (docs/TECNICA_VISUAL.md)

Designed from panel 3 backwards. Panel 3 must answer panel 1: on the last image the viewer can point at the answer. Juan's script approval covers these panels; no production without it.

- **Drawable answer:** The nearest players press at once, surround the ball and close the forward passing lane while the opponent is still disorganised.
- **Fixed reference (the ladder):** White ground mark at A10's starting spot (71,50) plus the pitch lines and mowing stripes; anchored to the ground, never moves with a player or the camera, in frame from the setup through the explanation.
- **Single variable:** Only what Our attacking midfielder (lost the ball) (A10) does changes; camera, scale, start, every other actor's path and speed are identical until +0 s into the play.  
  ES: Solo cambia lo que hace Nuestro mediapunta (perdió el balón) (A10); cámara, escala, inicio y el recorrido y la velocidad de los demás son idénticos hasta +0 s de la jugada.
- **Visible stake (the larva):** the question in the headline stays open until the B freeze.

| Panel | Drawing (positions, direction of movement) | VO EN | VO ES |
|---|---|---|---|
| 1. The question | Start state. A10 (Our attacking midfielder (lost the ball)) at (71,50); A8 (Our central midfielder) at (64,60); A9 (Our striker) at (76,45). Headline on screen from frame 0. | You lose the ball. The next seconds decide everything. | Pierdes el balón. Los segundos siguientes lo deciden todo. |
| 2. The obstacle (same side, same framing) | A, frozen on the error: A10 (Our attacking midfielder (lost the ball)) at (64,50); A8 (Our central midfielder) at (57,58); A9 (Our striker) at (70,47). Movement: A10 jog back → (64,50); A8 jog back → (57,58); A9 jog back → (70,47); B6 turn with ball → (66,48). | They turn and jog back. He has time to turn, and the counter-attack is on. | Se giran y trotan hacia atrás. Él tiene tiempo para girar, y llega el contragolpe. |
| 3. The proof | B, frozen on the answer: A10 (Our attacking midfielder (lost the ball)) at (69,46); A8 (Our central midfielder) at (66,51); A9 (Our striker) at (70,44). Movement: A10 counter press → (69,46); A8 close forward lane → (66,51); A9 press from behind → (70,44); A6 step to striker → (54,51). | Now the closest players press at once. They surround the ball and close the forward pass. | Ahora los más cercanos presionan ya. Rodean el balón y cierran el pase adelante. |

**Sources:** [The Bench View Soccer — Gegenpressing explained](https://thebenchviewsoccer.com/guides/gegenpressing); [Renderfoot — Gegenpressing explained](https://www.renderfoot.com/blog/gegenpressing-explained); [FIFA Training Centre — Counter-pressing session (Noureddine Boubou)](https://www.fifatrainingcentre.com/en/practice/elite-sessions/transition-to-defending/counter-pressing.php); [FIFA Training Centre — Reaccionar tras la pérdida de balón](https://www.fifatrainingcentre.com/es/the-game/team-performance/transition-to-defending/reaccionar-tras-la-perdida-de-balon.php)
  
**Simplifications:** Counter-pressing is a team choice with risks (can be bypassed). Present it as one option; CTA asks press or drop. Holiday publish date (1 Jan).
  
**Hardest shot:** S5 B · Press at once: the contact frame and the plant foot (no gap between foot and ball, no sliding). See the 4-second rehearsal in `handoff.md`.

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
| A10 | A | Our attacking midfielder (lost the ball) | Nuestro mediapunta (perdió el balón) | 71 | 50 |
| A8 | A | Our central midfielder | Nuestro interior | 64 | 60 |
| A9 | A | Our striker | Nuestro delantero | 76 | 45 |
| A6 | A | Our holding midfielder | Nuestro volante de contención | 58 | 46 |
| A11 | A | Our left winger | Nuestro extremo izquierdo | 72 | 28 |
| B6 | B | Their midfielder (JUST WON IT) | Su volante (ACABA DE RECUPERAR) | 68 | 47 |
| B9 | B | Their striker (wants it forward) | Su delantero (lo pide adelante) | 50 | 52 |
| B8 | B | Their midfielder | Su volante | 66 | 62 |
| B4 | B | Their centre-back | Su central | 80 | 40 |
| B7 | B | Their winger | Su extremo | 54 | 82 |

Teams: A = Our team (just lost the ball) (#2F6BFF); B = Opponent (just won the ball) (#FF7A1A)
Initial state: {"ball_holder": "B6", "ball_position": {"x": 68, "y": 47, "z_m": 0.11}, "positions": "players[].initial_position"}

## S1 · Hook: just lost it · 00.00–03.50 s

**Camera:** tactical_high, target (64,52), FOV 56°, OPEN TIGHT: frame 0-1.2 s close-up on the key duel (players fill ~35-40% of frame height, ball visible), then pull out to the tactical framing by 2.0 s; then slow push-in 5%.

**Initial state (key actors):** ball holder B6; A10 (71,50); A8 (64,60); A9 (76,45); B6 (68,47); B9 (50,52); ball {'x': 68, 'y': 47, 'z_m': 0.11}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 00.20 | highlight | B6 | — | — | 3.3 |  |

**Overlays:**
- hook_headline_xl (screen, 00.00–02.50) → EN: **LOST IT?
press now** · ES: **¿LA PERDISTE?
presiona ya**
- stopwatch_icon (B6, 00.60–03.50)
- section_chip_top_left_2 (screen, 00.00–03.50) → EN: **BALL LOST** · ES: **BALÓN PERDIDO**
- brand_chip_top_left (screen, 00.00–03.50) → EN: **PITCH IQ · COUNTER-PRESS** · ES: **PITCH IQ · PRESIÓN TRAS PÉRDIDA**

**VO EN:** You lose the ball. The next seconds decide everything.  
**VO ES:** Pierdes el balón. Los segundos siguientes lo deciden todo.  

**Transition:** cut.  **Audio/SFX:** 0.0 s low stadium ambience bed; 3.2 s short riser 0.3 s

## S2 · Setup: they just won it · 03.50–07.00 s

**Camera:** tactical_high, target (64,52), FOV 56°, static.

**Initial state (key actors):** ball holder B6; A10 (71,50); A8 (64,60); A9 (76,45); B6 (68,47); B9 (50,52); ball {'x': 68, 'y': 47, 'z_m': 0.11}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 03.80 | highlight | B9 | — | — | 3.0 |  |

**Overlays:**
- label_chip_orange_ring (B6, 03.50–07.00) → EN: **JUST WON IT** · ES: **RECUPERÓ**
- label_chip_orange (B9, 04.10–07.00) → EN: **WANTS IT** · ES: **LO PIDE**
- fixed_reference_ground_mark ((71,50), 03.50–07.00)
- section_chip_top_left_2 (screen, 03.50–07.00) → EN: **THE SETUP** · ES: **EL PUNTO DE PARTIDA**
- brand_chip_top_left (screen, 03.50–07.00) → EN: **PITCH IQ · COUNTER-PRESS** · ES: **PITCH IQ · PRESIÓN TRAS PÉRDIDA**

**VO EN:** They just won it in midfield. Their striker wants it forward.  
**VO ES:** Acaban de recuperar en el medio. Su delantero lo pide adelante.  

**Transition:** cut.  **Audio/SFX:** —

## S3 · A · Jog back · 07.00–14.00 s

**Camera:** tactical_high, target (64,52), FOV 56°, static.

**Initial state (key actors):** ball holder B6; A10 (71,50); A8 (64,60); A9 (76,45); B6 (68,47); B9 (50,52); ball {'x': 68, 'y': 47, 'z_m': 0.11}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 07.20 | jog_back | A10 | — | (71,50) → (64,50) | 1.6 |  |
| 07.20 | jog_back | A8 | — | (64,60) → (57,58) | 1.6 |  |
| 07.20 | jog_back | A9 | — | (76,45) → (70,47) | 1.6 |  |
| 07.30 | turn_with_ball | B6 | — | (68,47) → (66,48) | 0.8 | B6 turns to face forward. |
| 08.30 | receive_on_the_move | B9 | — | (50,52) → (46,54) | 1.2 |  |
| 08.30 | pass_ground | B6 | B9 | (66,48) → (46.67,53.67) | 1.0 | Forward pass to B9. |
| 09.60 | freeze_frame | None | — | — | 4.4 | Hold the frame. No outcome is shown. |

**Overlays:**
- run_line_dashed_red (A10, A8, A9 back, 09.60–14.00)
- pass_line_solid_white (B6->B9, 09.60–14.00)
- red_x_icon_and_ring (B9, 09.60–14.00) → EN: **COUNTER-ATTACK** · ES: **CONTRAGOLPE**
- fixed_reference_ground_mark ((71,50), 07.00–14.00)
- section_chip_top_left_2 (screen, 07.00–14.00) → EN: **A · JOG BACK** · ES: **A · REPLIEGUE LENTO**
- brand_chip_top_left (screen, 07.00–14.00) → EN: **PITCH IQ · COUNTER-PRESS** · ES: **PITCH IQ · PRESIÓN TRAS PÉRDIDA**

**VO EN:** They turn and jog back. He has time to turn, and the counter-attack is on.  
**VO ES:** Se giran y trotan hacia atrás. Él tiene tiempo para girar, y llega el contragolpe.  

**Transition:** rewind_effect.  **Audio/SFX:** 8.3 s pass kick; 9.6 s freeze click + short negative tone

## S4 · Reset: same start · 14.00–16.00 s

**Camera:** tactical_high, target (64,52), FOV 56°, ease back to the setup framing.

**Initial state (key actors):** ball holder B9; A10 (64,50); A8 (57,58); A9 (70,47); B6 (66,48); B9 (46,54); ball {'x': 46, 'y': 54, 'z_m': 0.11}

**Rewind restore:** ends exactly on `restore_state_at_end` (master time 0.0 s).

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 14.00 | rewind | None | — | — | 2.0 | Reverse the previous motion at ~4x with rewind treatment (desaturate 40%, chevrons) and end EXACTLY on restore_state_at_end (state at master time 0.0 s). |

**Overlays:**
- rewind_chevrons_center (screen, 14.00–16.00) → EN: **SAME START** · ES: **MISMO INICIO**
- prediction_card_lower_third (screen, 14.50–16.00) → EN: **PRESS OR DROP?** · ES: **¿PRESIONAR O REPLEGAR?**
- fixed_reference_ground_mark ((71,50), 14.00–16.00)
- section_chip_top_left_2 (screen, 14.00–16.00) → EN: **RESET** · ES: **MISMO INICIO**
- brand_chip_top_left (screen, 14.00–16.00) → EN: **PITCH IQ · COUNTER-PRESS** · ES: **PITCH IQ · PRESIÓN TRAS PÉRDIDA**

**VO EN:** Same start.  
**VO ES:** Mismo inicio.  

**Transition:** cut.  **Audio/SFX:** 14.0 s rewind whoosh (original/licensed)

## S5 · B · Press at once · 16.00–24.00 s

**Camera:** tactical_high, target (64,52), FOV 56°, static.

**Initial state (key actors):** ball holder B6; A10 (71,50); A8 (64,60); A9 (76,45); B6 (68,47); B9 (50,52); ball {'x': 68, 'y': 47, 'z_m': 0.11}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 16.00 | counter_press | A10 | — | (71,50) → (69,46) | 0.6 | Presses B6 immediately from the front. |
| 16.00 | close_forward_lane | A8 | — | (64,60) → (66,51) | 0.9 | Blocks the inside pass. |
| 16.00 | press_from_behind | A9 | — | (76,45) → (70,44) | 0.7 |  |
| 16.20 | step_to_striker | A6 | — | (58,46) → (54,51) | 1.0 | A6 tightens on B9. |
| 17.20 | pass_ground | B6 | A8 | (68,47) → (66,51) | 0.4 | B6's escape pass toward B8 is cut out by A8. |
| 17.60 | interception | A8 | — | — | 0.0 | Ball won back (simulated example). |
| 17.80 | freeze_frame | None | — | — | 6.2 | Freeze on the regain. |

**Overlays:**
- press_arrows_blue (A10, A8, A9 -> B6, 17.80–24.00)
- ground_zone_blue_ring (around B6, 16.60–24.00)
- label_chip_green_check (A8, 17.80–24.00) → EN: **PASS CUT OUT** · ES: **PASE CORTADO**
- fixed_reference_ground_mark ((71,50), 16.00–24.00)
- section_chip_top_left_2 (screen, 16.00–24.00) → EN: **B · PRESS NOW** · ES: **B · PRESIÓN YA**
- brand_chip_top_left (screen, 16.00–24.00) → EN: **PITCH IQ · COUNTER-PRESS** · ES: **PITCH IQ · PRESIÓN TRAS PÉRDIDA**

**VO EN:** Now the closest players press at once. They surround the ball and close the forward pass.  
**VO ES:** Ahora los más cercanos presionan ya. Rodean el balón y cierran el pase adelante.  

**Transition:** flash_to_freeze.  **Audio/SFX:** 17.2 s pass kick; 17.6 s interception thud; 17.8 s freeze click

## S6 · Why: they're not organised yet · 24.00–30.00 s

**Camera:** tactical_high, target (64,52), FOV 56°, slow 6-degree orbit.

**Initial state (key actors):** ball holder B6; A10 (69,46); A8 (66,51); A9 (70,44); B6 (68,47); B9 (50,52); ball {'x': 68, 'y': 47, 'z_m': 0.11}. Freeze of master time 17.0 s.

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 24.20 | highlight | B6 | — | — | 5.5 | Orange players shown scattered; blue triangle around the ball. |

**Overlays:**
- label_chip_orange (B9, 24.20–30.00) → EN: **NOT ORGANISED** · ES: **DESORDENADOS**
- triangle_outline_blue (A10,A8,A9, 25.20–30.00)
- fixed_reference_ground_mark ((71,50), 24.00–30.00)
- section_chip_top_left_2 (screen, 24.00–30.00) → EN: **WHY** · ES: **POR QUÉ**
- brand_chip_top_left (screen, 24.00–30.00) → EN: **PITCH IQ · COUNTER-PRESS** · ES: **PITCH IQ · PRESIÓN TRAS PÉRDIDA**

**VO EN:** They're not organised yet. Even without winning it, you stop the forward pass.  
**VO ES:** Todavía no están ordenados. Aunque no la recuperes, cortas el pase adelante.  

**Transition:** dark_dissolve_0.4s.  **Audio/SFX:** 24.0 s freeze click + ambience ducks -12 dB

## S7 · Rule card + CTA · 30.00–38.50 s

**Camera:** tactical_high, target (64,52), FOV 56°, static; frozen pitch blurred behind 80% dark overlay.

**Initial state (key actors):** ball holder A8; A10 (69,46); A8 (66,51); A9 (70,44); B6 (68,47); B9 (50,52); ball {'x': 66, 'y': 51, 'z_m': 0.11}. Freeze of master time 24.0 s.

**Overlays:**
- title_card (screen, 30.10–38.50) → EN: **COUNTER-PRESS** · ES: **PRESIÓN TRAS PÉRDIDA**
- rule_line_1 (screen, 30.50–38.50) → EN: **Lose it? Press at once** · ES: **¿La pierdes? Presiona ya**
- rule_line_2 (screen, 31.30–38.50) → EN: **Close the forward pass** · ES: **Cierra el pase adelante**
- cta_chip (screen, 32.80–35.00) → EN: **Does your team counter-press or drop?** · ES: **¿Tu equipo presiona tras pérdida o repliega?**
- follow_cta_card (screen, 35.00–38.50) → EN: **FOLLOW · NEW PLAY MON · WED · FRI** · ES: **SÍGUENOS · JUGADA NUEVA LUN · MIÉ · VIE**
- section_chip_top_left_2 (screen, 30.00–38.50) → EN: **KEY PRINCIPLE** · ES: **PRINCIPIO CLAVE**
- brand_chip_top_left (screen, 30.00–38.50) → EN: **PITCH IQ · COUNTER-PRESS** · ES: **PITCH IQ · PRESIÓN TRAS PÉRDIDA**

**VO EN:** Lose it, press at once. Does your team counter-press or drop? Follow for a new play every Monday, Wednesday and Friday.  
**VO ES:** ¿La pierdes? Presiona ya. ¿Tu equipo presiona o repliega? Síguenos: una jugada nueva cada lunes, miércoles y viernes.  

**Transition:** end.  **Audio/SFX:** 30.5 s soft UI tick per rule line

## Risks per scene

- **S4:** Must end in the exact lost-ball state. Pause at the loss: the card asks before the answer.

## Per-shot notes (gaze, motion, sound, cut)

| Shot | Dur | Framing | Gaze starts → ends | What moves | What stays fixed | Sound | Why we cut |
|---|---|---|---|---|---|---|---|
| S1 | 3.5 s | tactical_high, OPEN TIGHT: frame 0-1.2 s close-up on the key duel (players fill ~35-4 | B6 → B6 | nothing (still) | ground mark + lines; whole frame (still) | low stadium ambience bed; short riser 0.3 s | The question is on screen; cut to the setup so the viewer sees what is at stake. |
| S2 | 3.5 s | tactical_high, static | B9 → B9 | nothing (still) | ground mark + lines; whole frame (still) | VO + ambience | The setup is known; cut to option A to show the obstacle. |
| S3 | 7.0 s | tactical_high, static | A10 → B9 | A10, A8, A9, B6, B9 | ground mark + lines; freeze at the end | pass kick; freeze click + short negative tone | A ends frozen on the error; the open question is 'what if...?', so rewind. |
| S4 | 2.0 s | tactical_high, ease back to the setup framing | B9 → B9 | nothing (still) | ground mark + lines; whole frame (still) | rewind whoosh (original/licensed) | Back on the identical start, so only the variable can explain the difference. |
| S5 | 8.0 s | tactical_high, static | A10 → A8 | A10, A6, A8, A9, B6 | ground mark + lines; freeze at the end | pass kick; interception thud; freeze click | B ends frozen on the answer; cut to explain why while the image stays. |
| S6 | 6.0 s | tactical_high, slow 6-degree orbit | B6 → B6 | nothing (still) | ground mark + lines; whole frame (still) | freeze click + ambience ducks -12 dB | The 'why' is answered; cut to the rule. |
| S7 | 8.5 s | tactical_high, static; frozen pitch blurred behind 80% dark overlay | A8 → A8 | nothing (still) | ground mark + lines; whole frame (still) | soft UI tick per rule line | End: rule + follow card. |

Cuts: overlap the last frame of a shot with the first of the next and match the centre and size of the focus (rule 10). In a zoom the focus does not move on screen.
