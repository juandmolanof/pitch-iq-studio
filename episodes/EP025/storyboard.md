# EP025 — Stay Onside: Curve Your Run / No quedes en fuera de juego: curva tu desmarque · storyboard.md

## Three panels (docs/TECNICA_VISUAL.md)

Designed from panel 3 backwards. Panel 3 must answer panel 1: on the last image the viewer can point at the answer. Juan's script approval covers these panels; no production without it.

- **Drawable answer:** Run across, along the defensive line, and bend the run forward only as the pass is played, so he is level or behind and already moving.
- **Fixed reference (the ladder):** White ground mark at A9's starting spot (78,40) plus the pitch lines and mowing stripes; anchored to the ground, never moves with a player or the camera, in frame from the setup through the explanation.
- **Single variable:** Only what Striker (THE RUNNER) (A9) does changes; camera, scale, start, every other actor's path and speed are identical until +0 s into the play.  
  ES: Solo cambia lo que hace Delantero (EL QUE CORRE) (A9); cámara, escala, inicio y el recorrido y la velocidad de los demás son idénticos hasta +0 s de la jugada.
- **Visible stake (the larva):** the question in the headline stays open until the B freeze.

| Panel | Drawing (positions, direction of movement) | VO EN | VO ES |
|---|---|---|---|
| 1. The question | Start state. A9 (Striker (THE RUNNER)) at (78,40); A8 (Central midfielder (ON THE BALL)) at (60,55); D4 (Centre-back) at (80,44). Headline on screen from frame 0. | Fastest player on the pitch. Flagged every time. Why? | El más rápido de la cancha. Siempre en offside. ¿Por qué? |
| 2. The obstacle (same side, same framing) | A, frozen on the error: A9 (Striker (THE RUNNER)) at (84,42); A8 (Central midfielder (ON THE BALL)) at (60,55); D4 (Centre-back) at (80,44). Movement: A9 straight run → (84,42); A8 through pass → (92,44). | He sprints straight in behind too early. At the pass, he's past the line. | Arranca recto demasiado pronto. Cuando sale el pase, ya pasó la línea. |
| 3. The proof | B, frozen on the answer: A9 (Striker (THE RUNNER)) at (90,50); A8 (Central midfielder (ON THE BALL)) at (60,55); D4 (Centre-back) at (86,47). Movement: A9 curved run along line → (79.5,50); A9 bend in behind → (90,50); A8 through pass → (90,50); D4 turn and chase → (86,47). | Now he runs along the line and bends it forward as the pass is played. Onside, and already moving. | Ahora corre a lo largo de la línea y curva hacia adelante cuando sale el pase. Habilitado y ya en carrera. |

**Sources:** [IFAB — Law 11: Offside](https://www.theifab.com/laws/latest/offside/); [The FA — Law 11: Offside](https://www.thefa.com/football-rules-governance/lawsandrules/laws/football-11-11/law-11---offside)
  
**Simplifications:** Offside position is judged when a team-mate plays or touches the ball (Law 11); level with the second-last opponent is onside. The video shows a clear case, not a marginal one.
  
**Hardest shot:** S5 B · Along the line, then bend: the contact frame and the plant foot (no gap between foot and ball, no sliding). See the 4-second rehearsal in `handoff.md`.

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
| A8 | A | Central midfielder (ON THE BALL) | Interior (CON BALÓN) | 60 | 55 |
| A9 | A | Striker (THE RUNNER) | Delantero (EL QUE CORRE) | 78 | 40 |
| A10 | A | Attacking midfielder | Mediapunta | 68 | 66 |
| D4 | D | Centre-back | Central | 80 | 44 |
| D5 | D | Centre-back | Central | 80 | 58 |
| D6 | D | Midfielder | Volante | 66 | 50 |
| D1 | D | Goalkeeper | Arquero | 98 | 50 |

Teams: A = Attacking team (in possession) (#2F6BFF); D = Defending team (#FF7A1A)
Initial state: {"ball_holder": "A8", "ball_position": {"x": 60.6, "y": 55, "z_m": 0.11}, "positions": "players[].initial_position"}

## S1 · Hook: flagged · 00.00–03.50 s

**Camera:** tactical_high, target (78,50), FOV 54°, OPEN TIGHT: frame 0-1.2 s close-up on the key duel (players fill ~35-40% of frame height, ball visible), then pull out to the tactical framing by 2.0 s; then slow push-in 5%.

**Initial state (key actors):** ball holder A8; A9 (78,40); A8 (60,55); D4 (80,44); D5 (80,58); ball {'x': 60.6, 'y': 55, 'z_m': 0.11}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 00.20 | highlight | A9 | — | — | 3.3 |  |

**Overlays:**
- hook_headline_xl (screen, 00.00–02.50) → EN: **FLAGGED AGAIN?
curve it** · ES: **¿OTRA VEZ OFFSIDE?
curva la carrera**
- flag_icon_red (A9, 00.60–03.50) → EN: **OFFSIDE** · ES: **FUERA DE JUEGO**
- section_chip_top_left_2 (screen, 00.00–03.50) → EN: **WHY?** · ES: **¿POR QUÉ?**
- brand_chip_top_left (screen, 00.00–03.50) → EN: **PITCH IQ · STAY ONSIDE** · ES: **PITCH IQ · HABILITADO**

**VO EN:** Fastest player on the pitch. Flagged every time. Why?  
**VO ES:** El más rápido de la cancha. Siempre en offside. ¿Por qué?  

**Transition:** cut.  **Audio/SFX:** 0.0 s low stadium ambience bed; 3.2 s short riser 0.3 s

## S2 · Setup: the line · 03.50–07.50 s

**Camera:** tactical_high, target (78,50), FOV 54°, static.

**Initial state (key actors):** ball holder A8; A9 (78,40); A8 (60,55); D4 (80,44); D5 (80,58); ball {'x': 60, 'y': 55, 'z_m': 0.11}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 03.80 | highlight | A9 | — | — | 3.5 |  |

**Overlays:**
- offside_line_white (x 80, 03.80–07.50) → EN: **THE LINE** · ES: **LA LÍNEA**
- fixed_reference_ground_mark ((78,40), 03.50–07.50)
- section_chip_top_left_2 (screen, 03.50–07.50) → EN: **THE SETUP** · ES: **EL PUNTO DE PARTIDA**
- brand_chip_top_left (screen, 03.50–07.50) → EN: **PITCH IQ · STAY ONSIDE** · ES: **PITCH IQ · HABILITADO**

**VO EN:** Offside is judged the moment the pass is played.  
**VO ES:** El fuera de juego se juzga cuando sale el pase.  

**Transition:** cut.  **Audio/SFX:** —

## S3 · A · Straight, too early · 07.50–14.00 s

**Camera:** tactical_high, target (78,50), FOV 54°, static.

**Initial state (key actors):** ball holder A8; A9 (78,40); A8 (60,55); D4 (80,44); D5 (80,58); ball {'x': 60, 'y': 55, 'z_m': 0.11}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 07.70 | straight_run | A9 | — | (78,40) → (84,42) | 1.0 |  |
| 08.50 | through_pass | A8 | — | (60,55) → (92,44) | 1.0 |  |
| 08.55 | freeze_frame | None | — | — | 5.45 | Freeze at the instant of the pass. |

**Overlays:**
- offside_line_white (x 80, 07.50–14.00)
- flag_icon_red (A9, 08.55–14.00) → EN: **OFFSIDE** · ES: **FUERA DE JUEGO**
- fixed_reference_ground_mark ((78,40), 07.50–14.00)
- section_chip_top_left_2 (screen, 07.50–14.00) → EN: **A · TOO EARLY** · ES: **A · DEMASIADO PRONTO**
- brand_chip_top_left (screen, 07.50–14.00) → EN: **PITCH IQ · STAY ONSIDE** · ES: **PITCH IQ · HABILITADO**

**VO EN:** He sprints straight in behind too early. At the pass, he's past the line.  
**VO ES:** Arranca recto demasiado pronto. Cuando sale el pase, ya pasó la línea.  

**Transition:** rewind_effect.  **Audio/SFX:** 8.5 s pass kick; 8.55 s whistle + freeze click

## S4 · Reset: same start · 14.00–16.00 s

**Camera:** tactical_high, target (78,50), FOV 54°, ease back to the setup framing.

**Initial state (key actors):** ball holder None; A9 (84,42); A8 (60,55); D4 (80,44); D5 (80,58); ball {'x': 92, 'y': 44, 'z_m': 0.11}

**Rewind restore:** ends exactly on `restore_state_at_end` (master time 0.0 s).

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 14.00 | rewind | None | — | — | 2.0 | Reverse the previous motion at ~4x with rewind treatment (desaturate 40%, chevrons) and end EXACTLY on restore_state_at_end (state at master time 0.0 s). |

**Overlays:**
- rewind_chevrons_center (screen, 14.00–16.00) → EN: **SAME START** · ES: **MISMO INICIO**
- fixed_reference_ground_mark ((78,40), 14.00–16.00)
- section_chip_top_left_2 (screen, 14.00–16.00) → EN: **RESET** · ES: **MISMO INICIO**
- brand_chip_top_left (screen, 14.00–16.00) → EN: **PITCH IQ · STAY ONSIDE** · ES: **PITCH IQ · HABILITADO**

**VO EN:** Same start.  
**VO ES:** Mismo inicio.  

**Transition:** cut.  **Audio/SFX:** 14.0 s rewind whoosh (original/licensed)

## S5 · B · Along the line, then bend · 16.00–24.00 s

**Camera:** tactical_high, target (78,50), FOV 54°, static.

**Initial state (key actors):** ball holder A8; A9 (78,40); A8 (60,55); D4 (80,44); D5 (80,58); ball {'x': 60.6, 'y': 55, 'z_m': 0.11}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 16.00 | curved_run_along_line | A9 | — | (78,40) → (79.5,50) | 1.0 |  |
| 17.00 | bend_in_behind | A9 | — | (79.5,50) → (90,50) | 1.4 |  |
| 17.00 | through_pass | A8 | A9 | (60,55) → (90,50) | 1.4 |  |
| 17.20 | turn_and_chase | D4 | — | (80,44) → (86,47) | 1.4 |  |
| 17.20 | turn_and_chase | D5 | — | (80,58) → (85,56) | 1.4 |  |
| 18.50 | freeze_frame | None | — | — | 5.5 | Freeze as A9 collects in behind, no shot. |

**Overlays:**
- offside_line_white (x 80, 16.00–24.00)
- run_line_dashed_blue (A9 curve, 18.50–24.00)
- pass_line_solid_white (A8->A9, 18.50–24.00)
- label_chip_green_check (A9, 17.05–24.00) → EN: **ONSIDE** · ES: **HABILITADO**
- fixed_reference_ground_mark ((78,40), 16.00–24.00)
- section_chip_top_left_2 (screen, 16.00–24.00) → EN: **B · CURVE IT** · ES: **B · CURVA**
- brand_chip_top_left (screen, 16.00–24.00) → EN: **PITCH IQ · STAY ONSIDE** · ES: **PITCH IQ · HABILITADO**

**VO EN:** Now he runs along the line and bends it forward as the pass is played. Onside, and already moving.  
**VO ES:** Ahora corre a lo largo de la línea y curva hacia adelante cuando sale el pase. Habilitado y ya en carrera.  

**Transition:** flash_to_freeze.  **Audio/SFX:** 17.0 s pass kick; 18.5 s freeze click

## S6 · Why: level at the pass · 24.00–30.00 s

**Camera:** tactical_high, target (78,50), FOV 54°, slow 6-degree orbit.

**Initial state (key actors):** ball holder None; A9 (79.5,50); A8 (60,55); D4 (80,44); D5 (80,58); ball {'x': 60.0, 'y': 55.0, 'z_m': 0.11}. Freeze of master time 17.0 s.

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 24.20 | highlight | A9 | — | — | 5.5 |  |

**Overlays:**
- offside_line_white (x 80, 24.20–30.00) → EN: **AT THE PASS** · ES: **CUANDO SALE EL PASE**
- source_chip_small (screen, 25.60–30.00) → EN: **IFAB Law 11** · ES: **Regla 11 IFAB**
- fixed_reference_ground_mark ((78,40), 24.00–30.00)
- section_chip_top_left_2 (screen, 24.00–30.00) → EN: **WHY** · ES: **POR QUÉ**
- brand_chip_top_left (screen, 24.00–30.00) → EN: **PITCH IQ · STAY ONSIDE** · ES: **PITCH IQ · HABILITADO**

**VO EN:** Level when the pass is played, then already running. The defenders have to turn.  
**VO ES:** En línea cuando sale el pase, y ya corriendo. Los defensores tienen que girarse.  

**Transition:** dark_dissolve_0.4s.  **Audio/SFX:** 24.0 s freeze click + ambience ducks -12 dB

## S7 · Rule card + CTA · 30.00–38.50 s

**Camera:** tactical_high, target (78,50), FOV 54°, static; frozen pitch blurred behind 80% dark overlay.

**Initial state (key actors):** ball holder A9; A9 (90,50); A8 (60,55); D4 (86,47); D5 (85,56); ball {'x': 90, 'y': 50, 'z_m': 0.11}. Freeze of master time 24.0 s.

**Overlays:**
- title_card (screen, 30.10–38.50) → EN: **STAY ONSIDE** · ES: **HABILITADO**
- rule_line_1 (screen, 30.50–38.50) → EN: **Run along the line** · ES: **Corre a lo largo de la línea**
- rule_line_2 (screen, 31.30–38.50) → EN: **Bend it as the pass is played** · ES: **Curva cuando sale el pase**
- cta_chip (screen, 32.80–35.00) → EN: **Do you run straight or curve your run?** · ES: **¿Corres recto o curvas tu desmarque?**
- follow_cta_card (screen, 35.00–38.50) → EN: **FOLLOW · NEW PLAY MON · WED · FRI** · ES: **SÍGUENOS · JUGADA NUEVA LUN · MIÉ · VIE**
- section_chip_top_left_2 (screen, 30.00–38.50) → EN: **KEY PRINCIPLE** · ES: **PRINCIPIO CLAVE**
- brand_chip_top_left (screen, 30.00–38.50) → EN: **PITCH IQ · STAY ONSIDE** · ES: **PITCH IQ · HABILITADO**

**VO EN:** Run along the line, bend it on the pass. Straight or curved? Follow for a new play every Monday, Wednesday and Friday.  
**VO ES:** Corre por la línea, curva con el pase. ¿Recto o en curva? Síguenos: una jugada nueva cada lunes, miércoles y viernes.  

**Transition:** end.  **Audio/SFX:** 30.5 s soft UI tick per rule line

## Risks per scene

- **S4:** Must end in the exact S2 state.

## Per-shot notes (gaze, motion, sound, cut)

| Shot | Dur | Framing | Gaze starts → ends | What moves | What stays fixed | Sound | Why we cut |
|---|---|---|---|---|---|---|---|
| S1 | 3.5 s | tactical_high, OPEN TIGHT: frame 0-1.2 s close-up on the key duel (players fill ~35-4 | A9 → A9 | nothing (still) | ground mark + lines; whole frame (still) | low stadium ambience bed; short riser 0.3 s | The question is on screen; cut to the setup so the viewer sees what is at stake. |
| S2 | 4.0 s | tactical_high, static | A9 → A9 | nothing (still) | ground mark + lines; whole frame (still) | VO + ambience | The setup is known; cut to option A to show the obstacle. |
| S3 | 6.5 s | tactical_high, static | A9 → A8 | A8, A9 | ground mark + lines; freeze at the end | pass kick; whistle + freeze click | A ends frozen on the error; the open question is 'what if...?', so rewind. |
| S4 | 2.0 s | tactical_high, ease back to the setup framing | centre → centre | nothing (still) | ground mark + lines; whole frame (still) | rewind whoosh (original/licensed) | Back on the identical start, so only the variable can explain the difference. |
| S5 | 8.0 s | tactical_high, static | A9 → D5 | A8, A9, D4, D5 | ground mark + lines; freeze at the end | pass kick; freeze click | B ends frozen on the answer; cut to explain why while the image stays. |
| S6 | 6.0 s | tactical_high, slow 6-degree orbit | A9 → A9 | nothing (still) | ground mark + lines; whole frame (still) | freeze click + ambience ducks -12 dB | The 'why' is answered; cut to the rule. |
| S7 | 8.5 s | tactical_high, static; frozen pitch blurred behind 80% dark overlay | A9 → A9 | nothing (still) | ground mark + lines; whole frame (still) | soft UI tick per rule line | End: rule + follow card. |

Cuts: overlap the last frame of a shot with the first of the next and match the centre and size of the focus (rule 10). In a zoom the focus does not move on screen.
