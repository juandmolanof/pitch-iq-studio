# EP049 — Low Block: Slide Together / Bloque bajo: muévanse juntos · storyboard.md

## Three panels (docs/TECNICA_VISUAL.md)

Designed from panel 3 backwards. Panel 3 must answer panel 1: on the last image the viewer can point at the answer. Juan's script approval covers these panels; no production without it.

- **Drawable answer:** When the ball travels, the whole block slides together toward the ball; the gaps stay small and the runner finds no space.
- **Fixed reference (the ladder):** White ground mark at D5's starting spot (86,58) plus the pitch lines and mowing stripes; anchored to the ground, never moves with a player or the camera, in frame from the setup through the explanation.
- **Single variable:** Only what Our centre-back (D5) does changes; camera, scale, start, every other actor's path and speed are identical until +0.4 s into the play.  
  ES: Solo cambia lo que hace Nuestro central (D5); cámara, escala, inicio y el recorrido y la velocidad de los demás son idénticos hasta +0.4 s de la jugada.
- **Visible stake (the larva):** the question in the headline stays open until the B freeze.

| Panel | Drawing (positions, direction of movement) | VO EN | VO ES |
|---|---|---|---|
| 1. The question | Start state. D5 (Our centre-back) at (86,58); D2 (Our right-back) at (86,75); A8 (Their midfielder (THE RUNNER)) at (74,66). Headline on screen from frame 0. | Eight defenders in the box. And still a gap. | Ocho defensores atrás. Y aun así un hueco. |
| 2. The obstacle (same side, same framing) | A, frozen on the error: D5 (Our centre-back) at (86,58); D2 (Our right-back) at (84,84); A8 (Their midfielder (THE RUNNER)) at (84,72). Movement: A6 switch pass → (70,88); D2 go to ball → (84,84); D7 go to ball → (75,82); A8 run into gap → (84,72). | Only the nearest players move. The gap opens beside the centre-back, and a runner gets in. | Solo se mueven los más cercanos. Se abre el hueco junto al central, y alguien se mete. |
| 3. The proof | B, frozen on the answer: D5 (Our centre-back) at (86,64); D2 (Our right-back) at (85,82); A8 (Their midfielder (THE RUNNER)) at (80,70). Movement: D3 slide → (86,35); D4 slide → (86,50); D5 slide → (86,64); D2 slide → (85,82). | Now the whole block slides with the ball. Same distances, and the runner finds no space. | Ahora todo el bloque se desliza con el balón. Mismas distancias, y el que entra no encuentra espacio. |

**Sources:** [Sport Session Planner — DP1 Low-block protection](https://www.sportsessionplanner.com/s/cshFi/SSE---Tactical-Session---DP1-Low-Block-Protection.html?interface=en); [Coaches' Voice — The low block: football tactics explained](https://learning.coachesvoice.com/cv/low-block-football-tactics-explained-simeone-dyche-mourinho/)
  
**Simplifications:** Show only the shift, no goal. The block is a generic 4-4; no real teams.
  
**Hardest shot:** S5 B · Slide together: the contact frame and the plant foot (no gap between foot and ball, no sliding). See the 4-second rehearsal in `handoff.md`.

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
| A6 | A | Their midfielder (ON THE BALL) | Su volante (CON BALÓN) | 62 | 50 |
| A2 | A | Their right-back (far side) | Su lateral derecho (lado lejano) | 70 | 88 |
| A8 | A | Their midfielder (THE RUNNER) | Su volante (EL QUE ENTRA) | 74 | 66 |
| A9 | A | Their striker | Su delantero | 82 | 50 |
| D3 | D | Our left-back | Nuestro lateral izquierdo | 86 | 25 |
| D4 | D | Our centre-back | Nuestro central | 86 | 42 |
| D5 | D | Our centre-back | Nuestro central | 86 | 58 |
| D2 | D | Our right-back | Nuestro lateral derecho | 86 | 75 |
| D11 | D | Our wide midfielder | Nuestro volante por fuera | 76 | 28 |
| D6 | D | Our midfielder | Nuestro volante | 76 | 44 |
| D8 | D | Our midfielder | Nuestro volante | 76 | 58 |
| D7 | D | Our wide midfielder | Nuestro volante por fuera | 76 | 72 |

Teams: A = Attacking team (in possession) (#2F6BFF); D = Defending team (#FF7A1A)
Initial state: {"ball_holder": "A6", "ball_position": {"x": 62.6, "y": 50, "z_m": 0.11}, "positions": "players[].initial_position"}

## S1 · Hook: still a gap · 00.00–03.50 s

**Camera:** tactical_high, target (80,52), FOV 60°, OPEN TIGHT: frame 0-1.2 s close-up on the key duel (players fill ~35-40% of frame height, ball visible), then pull out to the tactical framing by 2.0 s; then slow push-in 5%.

**Initial state (key actors):** ball holder A6; D5 (86,58); D2 (86,75); A8 (74,66); A2 (70,88); ball {'x': 62.6, 'y': 50, 'z_m': 0.11}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 00.20 | highlight | D5 | — | — | 3.3 |  |

**Overlays:**
- hook_headline_xl (screen, 00.00–02.50) → EN: **8 BACK
still a gap?** · ES: **8 ATRÁS
¿y un hueco?**
- count_chip_orange (screen, 00.60–03.50) → EN: **8 BACK** · ES: **8 ATRÁS**
- section_chip_top_left_2 (screen, 00.00–03.50) → EN: **HOW?** · ES: **¿CÓMO?**
- brand_chip_top_left (screen, 00.00–03.50) → EN: **PITCH IQ · LOW BLOCK** · ES: **PITCH IQ · BLOQUE BAJO**

**VO EN:** Eight defenders in the box. And still a gap.  
**VO ES:** Ocho defensores atrás. Y aun así un hueco.  

**Transition:** cut.  **Audio/SFX:** 0.0 s low stadium ambience bed; 3.2 s short riser 0.3 s

## S2 · Setup: the block · 03.50–07.00 s

**Camera:** tactical_high, target (80,52), FOV 60°, static.

**Initial state (key actors):** ball holder A6; D5 (86,58); D2 (86,75); A8 (74,66); A2 (70,88); ball {'x': 62, 'y': 50, 'z_m': 0.11}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 03.80 | highlight | A2 | — | — | 3.0 |  |

**Overlays:**
- distance_lines_white (D3-D4-D5-D2, D11-D6-D8-D7, 03.50–07.00)
- fixed_reference_ground_mark ((86,58), 03.50–07.00)
- section_chip_top_left_2 (screen, 03.50–07.00) → EN: **THE SETUP** · ES: **EL PUNTO DE PARTIDA**
- brand_chip_top_left (screen, 03.50–07.00) → EN: **PITCH IQ · LOW BLOCK** · ES: **PITCH IQ · BLOQUE BAJO**

**VO EN:** Your block is compact. Now they switch the ball.  
**VO ES:** Tu bloque está compacto. Ahora cambian de frente.  

**Transition:** cut.  **Audio/SFX:** —

## S3 · A · Only some move · 07.00–14.00 s

**Camera:** tactical_high, target (80,52), FOV 60°, static.

**Initial state (key actors):** ball holder A6; D5 (86,58); D2 (86,75); A8 (74,66); A2 (70,88); ball {'x': 62, 'y': 50, 'z_m': 0.11}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 07.40 | switch_pass | A6 | A2 | (62,50) → (70,88) | 1.2 |  |
| 07.60 | go_to_ball | D2 | — | (86,75) → (84,84) | 1.0 |  |
| 07.60 | go_to_ball | D7 | — | (76,72) → (75,82) | 1.0 |  |
| 07.80 | run_into_gap | A8 | — | (74,66) → (84,72) | 1.4 |  |
| 08.80 | pass_ground | A2 | A8 | (70,88) → (84,72) | 0.6 |  |
| 09.50 | freeze_frame | None | — | — | 4.5 | A8 receives in the gap. |

**Overlays:**
- pass_arc_white (A6->A2, 09.50–14.00)
- gap_bracket_red (D5-D2, 08.60–14.00) → EN: **GAP** · ES: **HUECO**
- red_x_icon_and_ring (A8, 09.50–14.00) → EN: **IN BEHIND** · ES: **SE METIÓ**
- fixed_reference_ground_mark ((86,58), 07.00–14.00)
- section_chip_top_left_2 (screen, 07.00–14.00) → EN: **A · SOME MOVE** · ES: **A · SOLO ALGUNOS**
- brand_chip_top_left (screen, 07.00–14.00) → EN: **PITCH IQ · LOW BLOCK** · ES: **PITCH IQ · BLOQUE BAJO**

**VO EN:** Only the nearest players move. The gap opens beside the centre-back, and a runner gets in.  
**VO ES:** Solo se mueven los más cercanos. Se abre el hueco junto al central, y alguien se mete.  

**Transition:** rewind_effect.  **Audio/SFX:** 7.4 s long pass; 8.8 s pass; 9.5 s freeze click + short negative tone

## S4 · Reset: same start · 14.00–16.00 s

**Camera:** tactical_high, target (80,52), FOV 60°, ease back to the setup framing.

**Initial state (key actors):** ball holder A8; D5 (86,58); D2 (84,84); A8 (84,72); A2 (70,88); ball {'x': 84, 'y': 72, 'z_m': 0.11}

**Rewind restore:** ends exactly on `restore_state_at_end` (master time 0.0 s).

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 14.00 | rewind | None | — | — | 2.0 | Reverse the previous motion at ~4x with rewind treatment (desaturate 40%, chevrons) and end EXACTLY on restore_state_at_end (state at master time 0.0 s). |

**Overlays:**
- rewind_chevrons_center (screen, 14.00–16.00) → EN: **SAME START** · ES: **MISMO INICIO**
- fixed_reference_ground_mark ((86,58), 14.00–16.00)
- section_chip_top_left_2 (screen, 14.00–16.00) → EN: **RESET** · ES: **MISMO INICIO**
- brand_chip_top_left (screen, 14.00–16.00) → EN: **PITCH IQ · LOW BLOCK** · ES: **PITCH IQ · BLOQUE BAJO**

**VO EN:** Same start.  
**VO ES:** Mismo inicio.  

**Transition:** cut.  **Audio/SFX:** 14.0 s rewind whoosh (original/licensed)

## S5 · B · Slide together · 16.00–23.50 s

**Camera:** tactical_high, target (80,52), FOV 60°, static.

**Initial state (key actors):** ball holder A6; D5 (86,58); D2 (86,75); A8 (74,66); A2 (70,88); ball {'x': 62.6, 'y': 50, 'z_m': 0.11}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 16.40 | slide | D3 | — | (86,25) → (86,35) | 1.2 |  |
| 16.40 | slide | D4 | — | (86,42) → (86,50) | 1.2 |  |
| 16.40 | slide | D5 | — | (86,58) → (86,64) | 1.2 |  |
| 16.40 | slide | D2 | — | (86,75) → (85,82) | 1.2 |  |
| 16.40 | slide | D11 | — | (76,28) → (76,38) | 1.2 |  |
| 16.40 | slide | D6 | — | (76,44) → (76,54) | 1.2 |  |
| 16.40 | slide | D8 | — | (76,58) → (76,66) | 1.2 |  |
| 16.40 | slide | D7 | — | (76,72) → (75,80) | 1.2 |  |
| 16.40 | switch_pass | A6 | A2 | (62,50) → (70,88) | 1.2 |  |
| 16.80 | look_for_gap | A8 | — | (74,66) → (80,70) | 1.2 |  |
| 18.20 | freeze_frame | None | — | — | 5.3 | No gap; A2 has no forward pass. |

**Overlays:**
- pass_arc_white (A6->A2, 18.20–23.50)
- distance_lines_green (block, 17.60–23.50) → EN: **SAME DISTANCES** · ES: **MISMAS DISTANCIAS**
- label_chip_green_check (D5, 18.20–23.50) → EN: **NO GAP** · ES: **SIN HUECO**
- fixed_reference_ground_mark ((86,58), 16.00–23.50)
- section_chip_top_left_2 (screen, 16.00–23.50) → EN: **B · TOGETHER** · ES: **B · JUNTOS**
- brand_chip_top_left (screen, 16.00–23.50) → EN: **PITCH IQ · LOW BLOCK** · ES: **PITCH IQ · BLOQUE BAJO**

**VO EN:** Now the whole block slides with the ball. Same distances, and the runner finds no space.  
**VO ES:** Ahora todo el bloque se desliza con el balón. Mismas distancias, y el que entra no encuentra espacio.  

**Transition:** flash_to_freeze.  **Audio/SFX:** 16.4 s long pass; 18.2 s freeze click

## S6 · Why: one unit · 23.50–29.50 s

**Camera:** tactical_high, target (80,52), FOV 60°, slow 6-degree orbit.

**Initial state (key actors):** ball holder A2; D5 (86,64); D2 (85,82); A8 (78.0,68.67); A2 (70,88); ball {'x': 70, 'y': 88, 'z_m': 0.11}. Freeze of master time 17.6 s.

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 23.70 | highlight | D5 | — | — | 5.5 |  |

**Overlays:**
- distance_lines_green (block, 23.70–29.50) → EN: **ONE UNIT** · ES: **UN SOLO BLOQUE**
- fixed_reference_ground_mark ((86,58), 23.50–29.50)
- section_chip_top_left_2 (screen, 23.50–29.50) → EN: **THE RULE** · ES: **LA REGLA**
- brand_chip_top_left (screen, 23.50–29.50) → EN: **PITCH IQ · LOW BLOCK** · ES: **PITCH IQ · BLOQUE BAJO**

**VO EN:** Ball moves, everyone moves. The block is only as strong as its biggest gap.  
**VO ES:** Se mueve el balón, nos movemos todos. El bloque vale lo que su hueco más grande.  

**Transition:** dark_dissolve_0.4s.  **Audio/SFX:** 23.5 s freeze click + ambience ducks -12 dB

## S7 · Rule card + CTA · 29.50–38.00 s

**Camera:** tactical_high, target (80,52), FOV 60°, static; frozen pitch blurred behind 80% dark overlay.

**Initial state (key actors):** ball holder A2; D5 (86,64); D2 (85,82); A8 (80,70); A2 (70,88); ball {'x': 70, 'y': 88, 'z_m': 0.11}. Freeze of master time 23.5 s.

**Overlays:**
- title_card (screen, 29.60–38.00) → EN: **LOW BLOCK** · ES: **BLOQUE BAJO**
- rule_line_1 (screen, 30.00–38.00) → EN: **Slide toward the ball together** · ES: **Deslícense juntos hacia el balón**
- rule_line_2 (screen, 30.80–38.00) → EN: **Keep the same distances** · ES: **Mantengan las distancias**
- cta_chip (screen, 32.30–34.50) → EN: **Does your team slide together?** · ES: **¿Tu equipo se mueve junto?**
- follow_cta_card (screen, 34.50–38.00) → EN: **FOLLOW · NEW PLAY MON · WED · FRI** · ES: **SÍGUENOS · JUGADA NUEVA LUN · MIÉ · VIE**
- section_chip_top_left_2 (screen, 29.50–38.00) → EN: **KEY PRINCIPLE** · ES: **PRINCIPIO CLAVE**
- brand_chip_top_left (screen, 29.50–38.00) → EN: **PITCH IQ · LOW BLOCK** · ES: **PITCH IQ · BLOQUE BAJO**

**VO EN:** Ball moves, everyone moves. Does your team slide together? Follow for a new play every Monday, Wednesday and Friday.  
**VO ES:** Se mueve el balón, nos movemos todos. ¿Tu equipo bascula junto? Síguenos: una jugada nueva cada lunes, miércoles y viernes.  

**Transition:** end.  **Audio/SFX:** 30.0 s soft UI tick per rule line

## Risks per scene

- **S4:** Must end in the exact S2 state.

## Per-shot notes (gaze, motion, sound, cut)

| Shot | Dur | Framing | Gaze starts → ends | What moves | What stays fixed | Sound | Why we cut |
|---|---|---|---|---|---|---|---|
| S1 | 3.5 s | tactical_high, OPEN TIGHT: frame 0-1.2 s close-up on the key duel (players fill ~35-4 | D5 → D5 | nothing (still) | ground mark + lines; whole frame (still) | low stadium ambience bed; short riser 0.3 s | The question is on screen; cut to the setup so the viewer sees what is at stake. |
| S2 | 3.5 s | tactical_high, static | A2 → A2 | nothing (still) | ground mark + lines; whole frame (still) | VO + ambience | The setup is known; cut to option A to show the obstacle. |
| S3 | 7.0 s | tactical_high, static | A6 → A8 | A2, A6, A8, D2, D7 | ground mark + lines; freeze at the end | long pass; pass; freeze click + short negative tone | A ends frozen on the error; the open question is 'what if...?', so rewind. |
| S4 | 2.0 s | tactical_high, ease back to the setup framing | A8 → A8 | nothing (still) | ground mark + lines; whole frame (still) | rewind whoosh (original/licensed) | Back on the identical start, so only the variable can explain the difference. |
| S5 | 7.5 s | tactical_high, static | D3 → A8 | A6, A8, D11, D2, D3, D4, D5, D6, D7, D8 | ground mark + lines; freeze at the end | long pass; freeze click | B ends frozen on the answer; cut to explain why while the image stays. |
| S6 | 6.0 s | tactical_high, slow 6-degree orbit | D5 → D5 | nothing (still) | ground mark + lines; whole frame (still) | freeze click + ambience ducks -12 dB | The 'why' is answered; cut to the rule. |
| S7 | 8.5 s | tactical_high, static; frozen pitch blurred behind 80% dark overlay | A2 → A2 | nothing (still) | ground mark + lines; whole frame (still) | soft UI tick per rule line | End: rule + follow card. |

Cuts: overlap the last frame of a shot with the first of the next and match the centre and size of the focus (rule 10). In a zoom the focus does not move on screen.
