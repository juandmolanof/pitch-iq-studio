# EP037 — The Cutback: Pass It Back to the Spot / El pase atrás: al punto penal · storyboard.md

## Three panels (docs/TECNICA_VISUAL.md)

Designed from panel 3 backwards. Panel 3 must answer panel 1: on the last image the viewer can point at the answer. Juan's script approval covers these panels; no production without it.

- **Drawable answer:** The winger pulls the ball back to the penalty-spot area, where a late runner arrives facing goal while defenders run toward their own goal.
- **Fixed reference (the ladder):** White ground mark at A7's starting spot (97,80) plus the pitch lines and mowing stripes; anchored to the ground, never moves with a player or the camera, in frame from the setup through the explanation.
- **Single variable:** Only what Right winger (ON THE BALL, at the byline) (A7) does changes; camera, scale, start, every other actor's path and speed are identical until +0.6 s into the play.  
  ES: Solo cambia lo que hace Extremo derecho (CON BALÓN, en la línea de fondo) (A7); cámara, escala, inicio y el recorrido y la velocidad de los demás son idénticos hasta +0.6 s de la jugada.
- **Visible stake (the larva):** the question in the headline stays open until the B freeze.

| Panel | Drawing (positions, direction of movement) | VO EN | VO ES |
|---|---|---|---|
| 1. The question | Start state. A7 (Right winger (ON THE BALL, at the byline)) at (97,80); A8 (Central midfielder (THE LATE RUNNER)) at (78,55); D4 (Centre-back) at (92,50). Headline on screen from frame 0. | He reaches the byline. Why not just cross it? | Llega al fondo. ¿Por qué no centra y ya? |
| 2. The obstacle (same side, same framing) | A, frozen on the error: A7 (Right winger (ON THE BALL, at the byline)) at (97,80); A8 (Central midfielder (THE LATE RUNNER)) at (88.5,53); D4 (Centre-back) at (95,52). Movement: A8 late run to spot → (88.5,53); A9 attack six yard box → (95,50); D4 retreat → (95,52); D5 retreat → (95,60). | He lifts it into the crowd. The defender is facing it, and heads it away. | La levanta al montón. El defensor la ve de frente y la despeja. |
| 3. The proof | B, frozen on the answer: A7 (Right winger (ON THE BALL, at the byline)) at (97,80); A8 (Central midfielder (THE LATE RUNNER)) at (88.5,53); D4 (Centre-back) at (95,52). Movement: A8 late run to spot → (88.5,53); A9 attack six yard box → (95,50); D4 retreat → (95,52); D5 retreat → (95,60). | Now he pulls it back to the spot. The late runner arrives facing goal, and nobody is with him. | Ahora tira el pase atrás al punto penal. El que llega lo hace de frente, y nadie lo marca. |

**Sources:** [Sport Session Planner — Session 69: Cutback and finish](https://www.sportsessionplanner.com/s/BN2ai/Session-69.-Cutback-and-finish..html?interface=en); [Futbol Island — Cutback in soccer](https://futbolisland.app/learn/soccer-terms/cutback)
  
**Simplifications:** A cross is not always wrong; the CTA asks the viewer. Freeze at the runner's first touch, no goal shown.
  
**Hardest shot:** S5 B · Cutback: the contact frame and the plant foot (no gap between foot and ball, no sliding). See the 4-second rehearsal in `handoff.md`.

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
| A7 | A | Right winger (ON THE BALL, at the byline) | Extremo derecho (CON BALÓN, en la línea de fondo) | 97 | 80 |
| A9 | A | Striker | Delantero | 93 | 52 |
| A8 | A | Central midfielder (THE LATE RUNNER) | Interior (EL QUE LLEGA) | 78 | 55 |
| D4 | D | Centre-back | Central | 92 | 50 |
| D5 | D | Centre-back | Central | 92 | 60 |
| D2 | D | Full-back | Lateral | 94 | 76 |
| D1 | D | Goalkeeper | Arquero | 99 | 51 |
| D6 | D | Midfielder (tracking late) | Volante (llega tarde) | 76 | 62 |

Teams: A = Attacking team (in possession) (#2F6BFF); D = Defending team (#FF7A1A)
Initial state: {"ball_holder": "A7", "ball_position": {"x": 97.5, "y": 79.6, "z_m": 0.11}, "positions": "players[].initial_position"}

## S1 · Hook: why not cross? · 00.00–03.50 s

**Camera:** tactical_high, target (90,60), FOV 54°, OPEN TIGHT: frame 0-1.2 s close-up on the key duel (players fill ~35-40% of frame height, ball visible), then pull out to the tactical framing by 2.0 s; then slow push-in 5%.

**Initial state (key actors):** ball holder A7; A7 (97,80); A8 (78,55); D4 (92,50); ball {'x': 97.5, 'y': 79.6, 'z_m': 0.11}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 00.20 | highlight | A7 | — | — | 3.3 |  |

**Overlays:**
- hook_headline_xl (screen, 00.00–02.50) → EN: **DON'T CROSS
look back** · ES: **NO CENTRES
mira atrás**
- label_chip_question (A7, 00.60–03.50) → EN: **CROSS?** · ES: **¿CENTRO?**
- section_chip_top_left_2 (screen, 00.00–03.50) → EN: **WHY NOT?** · ES: **¿POR QUÉ NO?**
- brand_chip_top_left (screen, 00.00–03.50) → EN: **PITCH IQ · CUTBACK** · ES: **PITCH IQ · PASE ATRÁS**

**VO EN:** He reaches the byline. Why not just cross it?  
**VO ES:** Llega al fondo. ¿Por qué no centra y ya?  

**Transition:** cut.  **Audio/SFX:** 0.0 s low stadium ambience bed; 3.2 s short riser 0.3 s

## S2 · Setup: defenders running back · 03.50–07.50 s

**Camera:** tactical_high, target (90,60), FOV 54°, static.

**Initial state (key actors):** ball holder A7; A7 (97,80); A8 (78,55); D4 (92,50); ball {'x': 97, 'y': 80, 'z_m': 0.11}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 03.80 | highlight | D4 | — | — | 3.5 |  |

**Overlays:**
- arrow_orange (D4, D5, 03.90–07.50) → EN: **FACING THEIR GOAL** · ES: **MIRANDO SU ARCO**
- fixed_reference_ground_mark ((97,80), 03.50–07.50)
- section_chip_top_left_2 (screen, 03.50–07.50) → EN: **THE SETUP** · ES: **EL PUNTO DE PARTIDA**
- brand_chip_top_left (screen, 03.50–07.50) → EN: **PITCH IQ · CUTBACK** · ES: **PITCH IQ · PASE ATRÁS**

**VO EN:** Defenders are running toward their own goal.  
**VO ES:** Los defensores corren hacia su propio arco.  

**Transition:** cut.  **Audio/SFX:** —

## S3 · A · High cross · 07.50–14.00 s

**Camera:** tactical_high, target (90,60), FOV 54°, static.

**Initial state (key actors):** ball holder A7; A7 (97,80); A8 (78,55); D4 (92,50); ball {'x': 97, 'y': 80, 'z_m': 0.11}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 07.50 | late_run_to_spot | A8 | — | (78,55) → (88.5,53) | 1.8 |  |
| 07.50 | attack_six_yard_box | A9 | — | (93,52) → (95,50) | 1.0 | Drags D4 deeper. |
| 07.70 | retreat | D4 | — | (92,50) → (95,52) | 0.8 |  |
| 07.70 | retreat | D5 | — | (92,60) → (95,60) | 0.8 |  |
| 08.10 | cross_lofted | A7 | D4 | (97,80) → (95,52) | 1.0 |  |
| 09.10 | header | D4 | — | (95,52) → (80,62) | 0.8 |  |
| 09.30 | freeze_frame | None | — | — | 4.7 | Freeze on the header clear. |

**Overlays:**
- pass_arc_white (A7->D4, 09.30–14.00)
- red_x_icon_and_ring (D4, 09.30–14.00) → EN: **CLEARED** · ES: **DESPEJADO**
- fixed_reference_ground_mark ((97,80), 07.50–14.00)
- section_chip_top_left_2 (screen, 07.50–14.00) → EN: **A · CROSS** · ES: **A · CENTRO**
- brand_chip_top_left (screen, 07.50–14.00) → EN: **PITCH IQ · CUTBACK** · ES: **PITCH IQ · PASE ATRÁS**

**VO EN:** He lifts it into the crowd. The defender is facing it, and heads it away.  
**VO ES:** La levanta al montón. El defensor la ve de frente y la despeja.  

**Transition:** rewind_effect.  **Audio/SFX:** 8.1 s cross; 9.1 s header; 9.3 s freeze click + short negative tone

## S4 · Reset: same start · 14.00–16.00 s

**Camera:** tactical_high, target (90,60), FOV 54°, ease back to the setup framing.

**Initial state (key actors):** ball holder None; A7 (97,80); A8 (88.5,53); D4 (95,52); ball {'x': 80, 'y': 62, 'z_m': 0.11}

**Rewind restore:** ends exactly on `restore_state_at_end` (master time 0.0 s).

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 14.00 | rewind | None | — | — | 2.0 | Reverse the previous motion at ~4x with rewind treatment (desaturate 40%, chevrons) and end EXACTLY on restore_state_at_end (state at master time 0.0 s). |

**Overlays:**
- rewind_chevrons_center (screen, 14.00–16.00) → EN: **SAME START** · ES: **MISMO INICIO**
- fixed_reference_ground_mark ((97,80), 14.00–16.00)
- section_chip_top_left_2 (screen, 14.00–16.00) → EN: **RESET** · ES: **MISMO INICIO**
- brand_chip_top_left (screen, 14.00–16.00) → EN: **PITCH IQ · CUTBACK** · ES: **PITCH IQ · PASE ATRÁS**

**VO EN:** Same start.  
**VO ES:** Mismo inicio.  

**Transition:** cut.  **Audio/SFX:** 14.0 s rewind whoosh (original/licensed)

## S5 · B · Cutback · 16.00–24.00 s

**Camera:** tactical_high, target (90,60), FOV 54°, static.

**Initial state (key actors):** ball holder A7; A7 (97,80); A8 (78,55); D4 (92,50); ball {'x': 97.5, 'y': 79.6, 'z_m': 0.11}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 16.00 | late_run_to_spot | A8 | — | (78,55) → (88.5,53) | 1.8 |  |
| 16.00 | attack_six_yard_box | A9 | — | (93,52) → (95,50) | 1.0 | Drags D4 deeper. |
| 16.20 | retreat | D4 | — | (92,50) → (95,52) | 0.8 |  |
| 16.20 | retreat | D5 | — | (92,60) → (95,60) | 0.8 |  |
| 17.20 | cutback | A7 | A8 | (97,80) → (88.5,53) | 0.7 |  |
| 18.00 | freeze_frame | None | — | — | 6.0 | Freeze on A8's first touch, no shot. |

**Overlays:**
- pass_line_solid_white (A7->A8, 18.00–24.00)
- ground_zone_green_translucent (polygon:(85,46)(91,46)(91,60)(85,60), 17.20–24.00) → EN: **THE ZONE** · ES: **LA ZONA**
- label_chip_green_check (A8, 18.00–24.00) → EN: **FACING GOAL** · ES: **DE FRENTE**
- fixed_reference_ground_mark ((97,80), 16.00–24.00)
- section_chip_top_left_2 (screen, 16.00–24.00) → EN: **B · CUTBACK** · ES: **B · PASE ATRÁS**
- brand_chip_top_left (screen, 16.00–24.00) → EN: **PITCH IQ · CUTBACK** · ES: **PITCH IQ · PASE ATRÁS**

**VO EN:** Now he pulls it back to the spot. The late runner arrives facing goal, and nobody is with him.  
**VO ES:** Ahora tira el pase atrás al punto penal. El que llega lo hace de frente, y nadie lo marca.  

**Transition:** flash_to_freeze.  **Audio/SFX:** 17.2 s pass kick; 18.0 s freeze click

## S6 · Why: who faces which way · 24.00–30.00 s

**Camera:** tactical_high, target (90,60), FOV 54°, slow 6-degree orbit.

**Initial state (key actors):** ball holder A8; A7 (97,80); A8 (88.5,53); D4 (95,52); ball {'x': 88.5, 'y': 53, 'z_m': 0.11}. Freeze of master time 17.9 s.

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 24.20 | highlight | A8 | — | — | 5.5 |  |

**Overlays:**
- facing_arrows (A8, D4, D5, 24.20–30.00) → EN: **FACING GOAL vs FACING BACK** · ES: **DE FRENTE vs DE ESPALDAS**
- fixed_reference_ground_mark ((97,80), 24.00–30.00)
- section_chip_top_left_2 (screen, 24.00–30.00) → EN: **WHY** · ES: **POR QUÉ**
- brand_chip_top_left (screen, 24.00–30.00) → EN: **PITCH IQ · CUTBACK** · ES: **PITCH IQ · PASE ATRÁS**

**VO EN:** Defenders face their own goal. Your runner faces theirs. That's the difference.  
**VO ES:** Los defensores miran su arco. Tu compañero mira el de ellos. Ahí está la diferencia.  

**Transition:** dark_dissolve_0.4s.  **Audio/SFX:** 24.0 s freeze click + ambience ducks -12 dB

## S7 · Rule card + CTA · 30.00–38.50 s

**Camera:** tactical_high, target (90,60), FOV 54°, static; frozen pitch blurred behind 80% dark overlay.

**Initial state (key actors):** ball holder A8; A7 (97,80); A8 (88.5,53); D4 (95,52); ball {'x': 88.5, 'y': 53, 'z_m': 0.11}. Freeze of master time 24.0 s.

**Overlays:**
- title_card (screen, 30.10–38.50) → EN: **THE CUTBACK** · ES: **EL PASE ATRÁS**
- rule_line_1 (screen, 30.50–38.50) → EN: **At the byline, look back** · ES: **En la línea de fondo, mira atrás**
- rule_line_2 (screen, 31.30–38.50) → EN: **Find the runner at the spot** · ES: **Busca al que llega al punto penal**
- cta_chip (screen, 32.80–35.00) → EN: **Cross or cutback: what do you choose?** · ES: **¿Centro o pase atrás: qué eliges?**
- follow_cta_card (screen, 35.00–38.50) → EN: **FOLLOW · NEW PLAY MON · WED · FRI** · ES: **SÍGUENOS · JUGADA NUEVA LUN · MIÉ · VIE**
- section_chip_top_left_2 (screen, 30.00–38.50) → EN: **KEY PRINCIPLE** · ES: **PRINCIPIO CLAVE**
- brand_chip_top_left (screen, 30.00–38.50) → EN: **PITCH IQ · CUTBACK** · ES: **PITCH IQ · PASE ATRÁS**

**VO EN:** At the byline, look back. Cross or cutback? Follow for a new play every Monday, Wednesday and Friday.  
**VO ES:** En la línea de fondo, mira atrás. ¿Centro o pase atrás? Síguenos: una jugada nueva cada lunes, miércoles y viernes.  

**Transition:** end.  **Audio/SFX:** 30.5 s soft UI tick per rule line

## Risks per scene

- **S4:** Must end in the exact S2 state.

## Per-shot notes (gaze, motion, sound, cut)

| Shot | Dur | Framing | Gaze starts → ends | What moves | What stays fixed | Sound | Why we cut |
|---|---|---|---|---|---|---|---|
| S1 | 3.5 s | tactical_high, OPEN TIGHT: frame 0-1.2 s close-up on the key duel (players fill ~35-4 | A7 → A7 | nothing (still) | ground mark + lines; whole frame (still) | low stadium ambience bed; short riser 0.3 s | The question is on screen; cut to the setup so the viewer sees what is at stake. |
| S2 | 4.0 s | tactical_high, static | D4 → D4 | nothing (still) | ground mark + lines; whole frame (still) | VO + ambience | The setup is known; cut to option A to show the obstacle. |
| S3 | 6.5 s | tactical_high, static | A8 → D4 | A7, A8, A9, D4, D5 | ground mark + lines; freeze at the end | cross; header; freeze click + short negative tone | A ends frozen on the error; the open question is 'what if...?', so rewind. |
| S4 | 2.0 s | tactical_high, ease back to the setup framing | centre → centre | nothing (still) | ground mark + lines; whole frame (still) | rewind whoosh (original/licensed) | Back on the identical start, so only the variable can explain the difference. |
| S5 | 8.0 s | tactical_high, static | A8 → A8 | A7, A8, A9, D4, D5 | ground mark + lines; freeze at the end | pass kick; freeze click | B ends frozen on the answer; cut to explain why while the image stays. |
| S6 | 6.0 s | tactical_high, slow 6-degree orbit | A8 → A8 | nothing (still) | ground mark + lines; whole frame (still) | freeze click + ambience ducks -12 dB | The 'why' is answered; cut to the rule. |
| S7 | 8.5 s | tactical_high, static; frozen pitch blurred behind 80% dark overlay | A8 → A8 | nothing (still) | ground mark + lines; whole frame (still) | soft UI tick per rule line | End: rule + follow card. |

Cuts: overlap the last frame of a shot with the first of the next and match the centre and size of the focus (rule 10). In a zoom the focus does not move on screen.
