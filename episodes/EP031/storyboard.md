# EP031 — The False Nine: Drop to Open the Door / El falso nueve: bajar para abrir la puerta · storyboard.md

## Three panels (docs/TECNICA_VISUAL.md)

Designed from panel 3 backwards. Panel 3 must answer panel 1: on the last image the viewer can point at the answer. Juan's script approval covers these panels; no production without it.

- **Drawable answer:** The striker drops into midfield; if a centre-back follows, the space he leaves is attacked by a winger's diagonal run.
- **Fixed reference (the ladder):** White ground mark at A9's starting spot (82,48) plus the pitch lines and mowing stripes; anchored to the ground, never moves with a player or the camera, in frame from the setup through the explanation.
- **Single variable:** Only what Striker (THE FALSE NINE) (A9) does changes; camera, scale, start, every other actor's path and speed are identical until +0 s into the play.  
  ES: Solo cambia lo que hace Delantero (EL FALSO NUEVE) (A9); cámara, escala, inicio y el recorrido y la velocidad de los demás son idénticos hasta +0 s de la jugada.
- **Visible stake (the larva):** the question in the headline stays open until the B freeze.

| Panel | Drawing (positions, direction of movement) | VO EN | VO ES |
|---|---|---|---|
| 1. The question | Start state. A9 (Striker (THE FALSE NINE)) at (82,48); A11 (Left winger (THE RUNNER)) at (76,22); D4 (Centre-back) at (84,44). Headline on screen from frame 0. | The striker runs away from goal. On purpose. | El delantero se aleja del arco. A propósito. |
| 2. The obstacle (same side, same framing) | A, frozen on the error: A9 (Striker (THE FALSE NINE)) at (82,48); A11 (Left winger (THE RUNNER)) at (76,22); D4 (Centre-back) at (81,46.5). Movement: A8 pass ground → (82,48); D4 close → (81,46.5); D5 close → (81,51). | He stays high. He gets it with his back to goal, and both centre-backs close him. | Se queda arriba. La recibe de espaldas y los dos centrales lo cierran. |
| 3. The proof | B, frozen on the answer: A9 (Striker (THE FALSE NINE)) at (68,50); A11 (Left winger (THE RUNNER)) at (90,40); D4 (Centre-back) at (73,49). Movement: A9 drop deep → (68,50); D4 follow out → (73,49); A11 diagonal run → (90,40); D2 chase → (86,30). | Now he drops into midfield. A centre-back follows him, and the winger attacks the space he left. | Ahora baja al medio. Un central lo sigue, y el extremo ataca el espacio que dejó. |

**Sources:** [FC Barcelona US — The false nine: origin and strategy explained](https://fcbarcelona.us/false-nine-soccer/); [Coaches' Voice — The half-spaces: football tactics explained](https://learning.coachesvoice.com/cv/half-spaces-football-tactics-explained/)
  
**Simplifications:** Real players are not named or shown. If the centre-back doesn't follow, the false nine is free between the lines (mentioned in the still).
  
**Hardest shot:** S5 B · Drops: the contact frame and the plant foot (no gap between foot and ball, no sliding). See the 4-second rehearsal in `handoff.md`.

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
| A8 | A | Central midfielder (ON THE BALL) | Interior (CON BALÓN) | 58 | 55 |
| A9 | A | Striker (THE FALSE NINE) | Delantero (EL FALSO NUEVE) | 82 | 48 |
| A11 | A | Left winger (THE RUNNER) | Extremo izquierdo (EL QUE ATACA) | 76 | 22 |
| A7 | A | Right winger | Extremo derecho | 76 | 82 |
| D4 | D | Centre-back | Central | 84 | 44 |
| D5 | D | Centre-back | Central | 84 | 56 |
| D2 | D | Full-back | Lateral | 82 | 20 |
| D3 | D | Full-back | Lateral | 82 | 82 |
| D6 | D | Midfielder | Volante | 70 | 58 |

Teams: A = Attacking team (in possession) (#2F6BFF); D = Defending team (#FF7A1A)
Initial state: {"ball_holder": "A8", "ball_position": {"x": 58.6, "y": 55, "z_m": 0.11}, "positions": "players[].initial_position"}

## S1 · Hook: away from goal · 00.00–03.50 s

**Camera:** tactical_high, target (76,46), FOV 58°, OPEN TIGHT: frame 0-1.2 s close-up on the key duel (players fill ~35-40% of frame height, ball visible), then pull out to the tactical framing by 2.0 s; then slow push-in 5%.

**Initial state (key actors):** ball holder A8; A9 (82,48); A11 (76,22); D4 (84,44); A8 (58,55); ball {'x': 58.6, 'y': 55, 'z_m': 0.11}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 00.20 | highlight | A9 | — | — | 3.3 |  |

**Overlays:**
- hook_headline_xl (screen, 00.00–02.50) → EN: **AWAY FROM GOAL
on purpose** · ES: **LEJOS DEL ARCO
a propósito**
- label_chip_question (A9, 00.60–03.50) → EN: **ON PURPOSE?** · ES: **¿A PROPÓSITO?**
- section_chip_top_left_2 (screen, 00.00–03.50) → EN: **WHY?** · ES: **¿POR QUÉ?**
- brand_chip_top_left (screen, 00.00–03.50) → EN: **PITCH IQ · FALSE NINE** · ES: **PITCH IQ · FALSO NUEVE**

**VO EN:** The striker runs away from goal. On purpose.  
**VO ES:** El delantero se aleja del arco. A propósito.  

**Transition:** cut.  **Audio/SFX:** 0.0 s low stadium ambience bed; 3.2 s short riser 0.3 s

## S2 · Setup: between two · 03.50–07.50 s

**Camera:** tactical_high, target (76,46), FOV 58°, static.

**Initial state (key actors):** ball holder A8; A9 (82,48); A11 (76,22); D4 (84,44); A8 (58,55); ball {'x': 58, 'y': 55, 'z_m': 0.11}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 03.80 | highlight | A9 | — | — | 3.5 |  |

**Overlays:**
- count_chip_orange (D4, D5, 04.10–07.50) → EN: **2 v 1** · ES: **2 contra 1**
- fixed_reference_ground_mark ((82,48), 03.50–07.50)
- section_chip_top_left_2 (screen, 03.50–07.50) → EN: **THE SETUP** · ES: **EL PUNTO DE PARTIDA**
- brand_chip_top_left (screen, 03.50–07.50) → EN: **PITCH IQ · FALSE NINE** · ES: **PITCH IQ · FALSO NUEVE**

**VO EN:** Your striker is between two centre-backs.  
**VO ES:** Tu delantero está entre dos centrales.  

**Transition:** cut.  **Audio/SFX:** —

## S3 · A · Stays high · 07.50–14.00 s

**Camera:** tactical_high, target (76,46), FOV 58°, static.

**Initial state (key actors):** ball holder A8; A9 (82,48); A11 (76,22); D4 (84,44); A8 (58,55); ball {'x': 58, 'y': 55, 'z_m': 0.11}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 08.10 | pass_ground | A8 | A9 | (58,55) → (82,48) | 0.8 |  |
| 08.50 | close | D4 | — | (84,44) → (81,46.5) | 0.5 |  |
| 08.50 | close | D5 | — | (84,56) → (81,51) | 0.5 |  |
| 09.10 | freeze_frame | None | — | — | 4.9 | Hold the frame. No outcome is shown. |

**Overlays:**
- pass_line_solid_white (A8->A9, 09.10–14.00)
- red_x_icon_and_ring (A9, 09.10–14.00) → EN: **BACK TO GOAL** · ES: **DE ESPALDAS**
- fixed_reference_ground_mark ((82,48), 07.50–14.00)
- section_chip_top_left_2 (screen, 07.50–14.00) → EN: **A · STAYS** · ES: **A · SE QUEDA**
- brand_chip_top_left (screen, 07.50–14.00) → EN: **PITCH IQ · FALSE NINE** · ES: **PITCH IQ · FALSO NUEVE**

**VO EN:** He stays high. He gets it with his back to goal, and both centre-backs close him.  
**VO ES:** Se queda arriba. La recibe de espaldas y los dos centrales lo cierran.  

**Transition:** rewind_effect.  **Audio/SFX:** 8.1 s pass kick; 9.1 s freeze click + short negative tone

## S4 · Reset: same start · 14.00–16.00 s

**Camera:** tactical_high, target (76,46), FOV 58°, ease back to the setup framing.

**Initial state (key actors):** ball holder A9; A9 (82,48); A11 (76,22); D4 (81,46.5); A8 (58,55); ball {'x': 82, 'y': 48, 'z_m': 0.11}

**Rewind restore:** ends exactly on `restore_state_at_end` (master time 0.0 s).

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 14.00 | rewind | None | — | — | 2.0 | Reverse the previous motion at ~4x with rewind treatment (desaturate 40%, chevrons) and end EXACTLY on restore_state_at_end (state at master time 0.0 s). |

**Overlays:**
- rewind_chevrons_center (screen, 14.00–16.00) → EN: **SAME START** · ES: **MISMO INICIO**
- fixed_reference_ground_mark ((82,48), 14.00–16.00)
- section_chip_top_left_2 (screen, 14.00–16.00) → EN: **RESET** · ES: **MISMO INICIO**
- brand_chip_top_left (screen, 14.00–16.00) → EN: **PITCH IQ · FALSE NINE** · ES: **PITCH IQ · FALSO NUEVE**

**VO EN:** Same start.  
**VO ES:** Mismo inicio.  

**Transition:** cut.  **Audio/SFX:** 14.0 s rewind whoosh (original/licensed)

## S5 · B · Drops · 16.00–24.50 s

**Camera:** tactical_high, target (76,46), FOV 58°, static.

**Initial state (key actors):** ball holder A8; A9 (82,48); A11 (76,22); D4 (84,44); A8 (58,55); ball {'x': 58.6, 'y': 55, 'z_m': 0.11}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 16.00 | drop_deep | A9 | — | (82,48) → (68,50) | 1.8 |  |
| 16.20 | follow_out | D4 | — | (84,44) → (73,49) | 1.8 |  |
| 16.80 | diagonal_run | A11 | — | (76,22) → (90,40) | 2.2 |  |
| 17.20 | chase | D2 | — | (82,20) → (86,30) | 1.6 |  |
| 17.80 | through_pass | A8 | A11 | (58,55) → (89.36,39.18) | 1.1 |  |
| 19.00 | freeze_frame | None | — | — | 5.5 | Freeze as A11 collects in the space, no shot. |

**Overlays:**
- ground_zone_green_translucent (polygon:(80,36)(92,36)(92,50)(80,50), 16.40–24.50) → EN: **HIS SPACE** · ES: **SU ESPACIO**
- pass_line_solid_white (A8->A11, 19.00–24.50)
- label_chip_green_check (A11, 19.00–24.50) → EN: **DOOR OPEN** · ES: **PUERTA ABIERTA**
- fixed_reference_ground_mark ((82,48), 16.00–24.50)
- section_chip_top_left_2 (screen, 16.00–24.50) → EN: **B · DROPS** · ES: **B · BAJA**
- brand_chip_top_left (screen, 16.00–24.50) → EN: **PITCH IQ · FALSE NINE** · ES: **PITCH IQ · FALSO NUEVE**

**VO EN:** Now he drops into midfield. A centre-back follows him, and the winger attacks the space he left.  
**VO ES:** Ahora baja al medio. Un central lo sigue, y el extremo ataca el espacio que dejó.  

**Transition:** flash_to_freeze.  **Audio/SFX:** 17.8 s pass kick; 19.0 s freeze click

## S6 · Why: follow or stay · 24.50–30.50 s

**Camera:** tactical_high, target (76,46), FOV 58°, slow 6-degree orbit.

**Initial state (key actors):** ball holder None; A9 (68,50); A11 (82.36,30.18); D4 (74.22,48.44); A8 (58,55); ball {'x': 58.0, 'y': 55.0, 'z_m': 0.11}. Freeze of master time 17.8 s.

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 24.70 | highlight | D4 | — | — | 5.5 |  |

**Overlays:**
- split_arrows_orange (D4, 24.70–30.50) → EN: **FOLLOW OR STAY?** · ES: **¿SEGUIR O QUEDARSE?**
- fixed_reference_ground_mark ((82,48), 24.50–30.50)
- section_chip_top_left_2 (screen, 24.50–30.50) → EN: **WHY** · ES: **POR QUÉ**
- brand_chip_top_left (screen, 24.50–30.50) → EN: **PITCH IQ · FALSE NINE** · ES: **PITCH IQ · FALSO NUEVE**

**VO EN:** If he follows, the space opens behind. If he stays, the striker is free. Either way, you win.  
**VO ES:** Si lo sigue, se abre la espalda. Si se queda, el delantero está libre. Ganas igual.  

**Transition:** dark_dissolve_0.4s.  **Audio/SFX:** 24.5 s freeze click + ambience ducks -12 dB

## S7 · Rule card + CTA · 30.50–39.00 s

**Camera:** tactical_high, target (76,46), FOV 58°, static; frozen pitch blurred behind 80% dark overlay.

**Initial state (key actors):** ball holder A11; A9 (68,50); A11 (90,40); D4 (73,49); A8 (58,55); ball {'x': 90, 'y': 40, 'z_m': 0.11}. Freeze of master time 24.5 s.

**Overlays:**
- title_card (screen, 30.60–39.00) → EN: **FALSE NINE** · ES: **FALSO NUEVE**
- rule_line_1 (screen, 31.00–39.00) → EN: **Drop into midfield** · ES: **Baja al medio**
- rule_line_2 (screen, 31.80–39.00) → EN: **A runner takes his space** · ES: **Otro ataca su espacio**
- cta_chip (screen, 33.30–35.50) → EN: **Classic nine or false nine?** · ES: **¿Nueve clásico o falso nueve?**
- follow_cta_card (screen, 35.50–39.00) → EN: **FOLLOW · NEW PLAY MON · WED · FRI** · ES: **SÍGUENOS · JUGADA NUEVA LUN · MIÉ · VIE**
- section_chip_top_left_2 (screen, 30.50–39.00) → EN: **KEY PRINCIPLE** · ES: **PRINCIPIO CLAVE**
- brand_chip_top_left (screen, 30.50–39.00) → EN: **PITCH IQ · FALSE NINE** · ES: **PITCH IQ · FALSO NUEVE**

**VO EN:** If he follows you, someone gets his space. Classic or false nine? Follow for a new play every Monday, Wednesday and Friday.  
**VO ES:** Si te sigue, otro gana su espacio. ¿Nueve clásico o falso? Síguenos: una jugada nueva cada lunes, miércoles y viernes.  

**Transition:** end.  **Audio/SFX:** 31.0 s soft UI tick per rule line

## Risks per scene

- **S4:** Must end in the exact S2 state.

## Per-shot notes (gaze, motion, sound, cut)

| Shot | Dur | Framing | Gaze starts → ends | What moves | What stays fixed | Sound | Why we cut |
|---|---|---|---|---|---|---|---|
| S1 | 3.5 s | tactical_high, OPEN TIGHT: frame 0-1.2 s close-up on the key duel (players fill ~35-4 | A9 → A9 | nothing (still) | ground mark + lines; whole frame (still) | low stadium ambience bed; short riser 0.3 s | The question is on screen; cut to the setup so the viewer sees what is at stake. |
| S2 | 4.0 s | tactical_high, static | A9 → A9 | nothing (still) | ground mark + lines; whole frame (still) | VO + ambience | The setup is known; cut to option A to show the obstacle. |
| S3 | 6.5 s | tactical_high, static | A8 → D5 | A8, D4, D5 | ground mark + lines; freeze at the end | pass kick; freeze click + short negative tone | A ends frozen on the error; the open question is 'what if...?', so rewind. |
| S4 | 2.0 s | tactical_high, ease back to the setup framing | A9 → A9 | nothing (still) | ground mark + lines; whole frame (still) | rewind whoosh (original/licensed) | Back on the identical start, so only the variable can explain the difference. |
| S5 | 8.5 s | tactical_high, static | A9 → A11 | A11, A8, A9, D2, D4 | ground mark + lines; freeze at the end | pass kick; freeze click | B ends frozen on the answer; cut to explain why while the image stays. |
| S6 | 6.0 s | tactical_high, slow 6-degree orbit | D4 → D4 | nothing (still) | ground mark + lines; whole frame (still) | freeze click + ambience ducks -12 dB | The 'why' is answered; cut to the rule. |
| S7 | 8.5 s | tactical_high, static; frozen pitch blurred behind 80% dark overlay | A11 → A11 | nothing (still) | ground mark + lines; whole frame (still) | soft UI tick per rule line | End: rule + follow card. |

Cuts: overlap the last frame of a shot with the first of the next and match the centre and size of the focus (rule 10). In a zoom the focus does not move on screen.
