# EP039 — Recovery Run: Run to Your Goal, Not the Ball / Repliegue: corre a tu arco, no al balón · storyboard.md

## Three panels (docs/TECNICA_VISUAL.md)

Designed from panel 3 backwards. Panel 3 must answer panel 1: on the last image the viewer can point at the answer. Juan's script approval covers these panels; no production without it.

- **Drawable answer:** Sprint on a line toward your own goal, get goal-side of the attacker, then slow down and engage.
- **Fixed reference (the ladder):** White ground mark at D2's starting spot (60,30) plus the pitch lines and mowing stripes; anchored to the ground, never moves with a player or the camera, in frame from the setup through the explanation.
- **Single variable:** Only what Our right-back (YOU) (D2) does changes; camera, scale, start, every other actor's path and speed are identical until +0.2 s into the play.  
  ES: Solo cambia lo que hace Nuestro lateral derecho (TÚ) (D2); cámara, escala, inicio y el recorrido y la velocidad de los demás son idénticos hasta +0.2 s de la jugada.
- **Visible stake (the larva):** the question in the headline stays open until the B freeze.

| Panel | Drawing (positions, direction of movement) | VO EN | VO ES |
|---|---|---|---|
| 1. The question | Start state. D2 (Our right-back (YOU)) at (60,30); A11 (Their winger (ON THE BALL)) at (62,20). Headline on screen from frame 0. | He sprints his hardest. And it doesn't help. | Corre con todo. Y no sirve de nada. |
| 2. The obstacle (same side, same framing) | A, frozen on the error: D2 (Our right-back (YOU)) at (75,30); A11 (Their winger (ON THE BALL)) at (80,36). Movement: A11 dribble → (74,24); D2 chase ball → (71,23); A11 cut inside → (80,36); D2 chase ball → (75,30). | You chase the ball from behind. He just cuts inside, and you never get in front. | Persigues el balón por detrás. Él se mete hacia adentro, y nunca llegas por delante. |
| 3. The proof | B, frozen on the answer: D2 (Our right-back (YOU)) at (77.5,29); A11 (Their winger (ON THE BALL)) at (76,26). Movement: A11 dribble → (74,24); D2 recovery run to goal → (76,32); A11 slow down → (76,26); D2 engage → (77.5,29). | Now you sprint toward your own goal. You get goal-side, then slow down and face him. | Ahora corres hacia tu propio arco. Te pones entre él y el arco, y después frenas y lo encaras. |

**Sources:** [Sport Session Planner — Defending in the initial 3rd: recovery runs](https://www.sportsessionplanner.com/s/Q5v3i/Defending-in-the-initial-3rd---Recovery-Runs.html?interface=en); [Women's Soccer Coaching — Defensive recovery runs](https://www.womenssoccercoaching.com/soccer-drills-games/full-sessions/defensive-recovery-runs)
  
**Simplifications:** No foul or tackle from behind shown. Freeze when the defender is goal-side.
  
**Hardest shot:** S5 B · Run to your goal: the contact frame and the plant foot (no gap between foot and ball, no sliding). See the 4-second rehearsal in `handoff.md`.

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
| A11 | A | Their winger (ON THE BALL) | Su extremo (CON BALÓN) | 62 | 20 |
| A9 | A | Their striker | Su delantero | 78 | 48 |
| D2 | D | Our right-back (YOU) | Nuestro lateral derecho (TÚ) | 60 | 30 |
| D4 | D | Our centre-back | Nuestro central | 86 | 45 |
| D5 | D | Our centre-back | Nuestro central | 86 | 56 |
| D1 | D | Our goalkeeper | Nuestro arquero | 99 | 50 |

Teams: A = Attacking team (in possession) (#2F6BFF); D = Defending team (#FF7A1A)
Initial state: {"ball_holder": "A11", "ball_position": {"x": 62.6, "y": 20, "z_m": 0.11}, "positions": "players[].initial_position"}

## S1 · Hook: doesn't help · 00.00–03.50 s

**Camera:** tactical_high, target (74,32), FOV 56°, OPEN TIGHT: frame 0-1.2 s close-up on the key duel (players fill ~35-40% of frame height, ball visible), then pull out to the tactical framing by 2.0 s; then slow push-in 5%.

**Initial state (key actors):** ball holder A11; D2 (60,30); A11 (62,20); ball {'x': 62.6, 'y': 20, 'z_m': 0.11}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 00.20 | highlight | D2 | — | — | 3.3 |  |

**Overlays:**
- hook_headline_xl (screen, 00.00–02.50) → EN: **DON'T CHASE
recover** · ES: **NO PERSIGAS
repliega**
- label_chip_question (D2, 00.60–03.50) → EN: **YOU** · ES: **TÚ**
- section_chip_top_left_2 (screen, 00.00–03.50) → EN: **WHY?** · ES: **¿POR QUÉ?**
- brand_chip_top_left (screen, 00.00–03.50) → EN: **PITCH IQ · RECOVERY RUN** · ES: **PITCH IQ · REPLIEGUE**

**VO EN:** He sprints his hardest. And it doesn't help.  
**VO ES:** Corre con todo. Y no sirve de nada.  

**Transition:** cut.  **Audio/SFX:** 0.0 s low stadium ambience bed; 3.2 s short riser 0.3 s

## S2 · Setup: you just lost it · 03.50–07.00 s

**Camera:** tactical_high, target (74,32), FOV 56°, static.

**Initial state (key actors):** ball holder A11; D2 (60,30); A11 (62,20); ball {'x': 62, 'y': 20, 'z_m': 0.11}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 03.80 | highlight | A11 | — | — | 3.0 |  |

**Overlays:**
- goal_line_marker ((100,50), 04.10–07.00) → EN: **YOUR GOAL** · ES: **TU ARCO**
- fixed_reference_ground_mark ((60,30), 03.50–07.00)
- section_chip_top_left_2 (screen, 03.50–07.00) → EN: **THE SETUP** · ES: **EL PUNTO DE PARTIDA**
- brand_chip_top_left (screen, 03.50–07.00) → EN: **PITCH IQ · RECOVERY RUN** · ES: **PITCH IQ · REPLIEGUE**

**VO EN:** You just lost the ball. Their winger is away.  
**VO ES:** Acabas de perder el balón. Su extremo arranca.  

**Transition:** cut.  **Audio/SFX:** —

## S3 · A · Chase the ball · 07.00–14.00 s

**Camera:** tactical_high, target (74,32), FOV 56°, static.

**Initial state (key actors):** ball holder A11; D2 (60,30); A11 (62,20); ball {'x': 62, 'y': 20, 'z_m': 0.11}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 07.00 | dribble | A11 | — | (62,20) → (74,24) | 1.6 |  |
| 07.20 | chase_ball | D2 | — | (60,30) → (71,23) | 1.6 |  |
| 08.60 | cut_inside | A11 | — | (74,24) → (80,36) | 1.3 |  |
| 08.80 | chase_ball | D2 | — | (71,23) → (75,30) | 1.1 |  |
| 10.00 | freeze_frame | None | — | — | 4.0 | A11 free inside, D2 behind. |

**Overlays:**
- run_line_dashed_red (D2 path, 10.00–14.00)
- red_x_icon_and_ring (D2, 10.00–14.00) → EN: **STILL BEHIND** · ES: **SIGUES DETRÁS**
- fixed_reference_ground_mark ((60,30), 07.00–14.00)
- section_chip_top_left_2 (screen, 07.00–14.00) → EN: **A · CHASE** · ES: **A · PERSEGUIR**
- brand_chip_top_left (screen, 07.00–14.00) → EN: **PITCH IQ · RECOVERY RUN** · ES: **PITCH IQ · REPLIEGUE**

**VO EN:** You chase the ball from behind. He just cuts inside, and you never get in front.  
**VO ES:** Persigues el balón por detrás. Él se mete hacia adentro, y nunca llegas por delante.  

**Transition:** rewind_effect.  **Audio/SFX:** 10.0 s freeze click + short negative tone

## S4 · Reset: same start · 14.00–16.00 s

**Camera:** tactical_high, target (74,32), FOV 56°, ease back to the setup framing.

**Initial state (key actors):** ball holder A11; D2 (75,30); A11 (80,36); ball {'x': 80, 'y': 36, 'z_m': 0.11}

**Rewind restore:** ends exactly on `restore_state_at_end` (master time 0.0 s).

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 14.00 | rewind | None | — | — | 2.0 | Reverse the previous motion at ~4x with rewind treatment (desaturate 40%, chevrons) and end EXACTLY on restore_state_at_end (state at master time 0.0 s). |

**Overlays:**
- rewind_chevrons_center (screen, 14.00–16.00) → EN: **SAME START** · ES: **MISMO INICIO**
- fixed_reference_ground_mark ((60,30), 14.00–16.00)
- section_chip_top_left_2 (screen, 14.00–16.00) → EN: **RESET** · ES: **MISMO INICIO**
- brand_chip_top_left (screen, 14.00–16.00) → EN: **PITCH IQ · RECOVERY RUN** · ES: **PITCH IQ · REPLIEGUE**

**VO EN:** Same start.  
**VO ES:** Mismo inicio.  

**Transition:** cut.  **Audio/SFX:** 14.0 s rewind whoosh (original/licensed)

## S5 · B · Run to your goal · 16.00–23.50 s

**Camera:** tactical_high, target (74,32), FOV 56°, static.

**Initial state (key actors):** ball holder A11; D2 (60,30); A11 (62,20); ball {'x': 62.6, 'y': 20, 'z_m': 0.11}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 16.00 | dribble | A11 | — | (62,20) → (74,24) | 1.6 |  |
| 16.20 | recovery_run_to_goal | D2 | — | (60,30) → (76,32) | 1.9 |  |
| 17.60 | slow_down | A11 | — | (74,24) → (76,26) | 0.8 |  |
| 18.10 | engage | D2 | — | (76,32) → (77.5,29) | 0.5 |  |
| 18.70 | freeze_frame | None | — | — | 4.8 | D2 goal-side, facing A11. |

**Overlays:**
- run_line_dashed_green (D2 path, 18.70–23.50)
- goal_line_dotted (D2->(100,50), 16.20–23.50)
- label_chip_green_check (D2, 18.70–23.50) → EN: **GOAL-SIDE** · ES: **ENTRE BALÓN Y ARCO**
- fixed_reference_ground_mark ((60,30), 16.00–23.50)
- section_chip_top_left_2 (screen, 16.00–23.50) → EN: **B · RECOVER** · ES: **B · REPLIEGA**
- brand_chip_top_left (screen, 16.00–23.50) → EN: **PITCH IQ · RECOVERY RUN** · ES: **PITCH IQ · REPLIEGUE**

**VO EN:** Now you sprint toward your own goal. You get goal-side, then slow down and face him.  
**VO ES:** Ahora corres hacia tu propio arco. Te pones entre él y el arco, y después frenas y lo encaras.  

**Transition:** flash_to_freeze.  **Audio/SFX:** 18.7 s freeze click

## S6 · Why: goal first · 23.50–29.50 s

**Camera:** tactical_high, target (74,32), FOV 56°, slow 6-degree orbit.

**Initial state (key actors):** ball holder A11; D2 (77.2,29.6); A11 (76,26); ball {'x': 76, 'y': 26, 'z_m': 0.11}. Freeze of master time 18.5 s.

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 23.70 | highlight | D2 | — | — | 5.5 |  |

**Overlays:**
- goal_line_dotted (D2->(100,50), 23.70–29.50) → EN: **GOAL FIRST** · ES: **PRIMERO EL ARCO**
- fixed_reference_ground_mark ((60,30), 23.50–29.50)
- section_chip_top_left_2 (screen, 23.50–29.50) → EN: **THE RULE** · ES: **LA REGLA**
- brand_chip_top_left (screen, 23.50–29.50) → EN: **PITCH IQ · RECOVERY RUN** · ES: **PITCH IQ · REPLIEGUE**

**VO EN:** Goal first, then ball. From goal-side, you can stop him. From behind, you can't.  
**VO ES:** Primero el arco, después el balón. Desde adelante puedes frenarlo. Desde atrás, no.  

**Transition:** dark_dissolve_0.4s.  **Audio/SFX:** 23.5 s freeze click + ambience ducks -12 dB

## S7 · Rule card + CTA · 29.50–38.00 s

**Camera:** tactical_high, target (74,32), FOV 56°, static; frozen pitch blurred behind 80% dark overlay.

**Initial state (key actors):** ball holder A11; D2 (77.5,29); A11 (76,26); ball {'x': 76, 'y': 26, 'z_m': 0.11}. Freeze of master time 23.5 s.

**Overlays:**
- title_card (screen, 29.60–38.00) → EN: **RECOVERY RUN** · ES: **REPLIEGUE**
- rule_line_1 (screen, 30.00–38.00) → EN: **Sprint toward your goal** · ES: **Corre hacia tu arco**
- rule_line_2 (screen, 30.80–38.00) → EN: **Get goal-side, then engage** · ES: **Ponte delante, después encara**
- cta_chip (screen, 32.30–34.50) → EN: **When you lose it: chase the ball or run to your goal?** · ES: **Cuando la pierdes: ¿persigues el balón o corres a tu arco?**
- follow_cta_card (screen, 34.50–38.00) → EN: **FOLLOW · NEW PLAY MON · WED · FRI** · ES: **SÍGUENOS · JUGADA NUEVA LUN · MIÉ · VIE**
- section_chip_top_left_2 (screen, 29.50–38.00) → EN: **KEY PRINCIPLE** · ES: **PRINCIPIO CLAVE**
- brand_chip_top_left (screen, 29.50–38.00) → EN: **PITCH IQ · RECOVERY RUN** · ES: **PITCH IQ · REPLIEGUE**

**VO EN:** Recover to your goal, then to the ball. Chase or recover? Follow for a new play every Monday, Wednesday and Friday.  
**VO ES:** Repliega a tu arco, después al balón. ¿Persigues o repliegas? Síguenos: una jugada nueva cada lunes, miércoles y viernes.  

**Transition:** end.  **Audio/SFX:** 30.0 s soft UI tick per rule line

## Risks per scene

- **S4:** Must end in the exact S2 state.

## Per-shot notes (gaze, motion, sound, cut)

| Shot | Dur | Framing | Gaze starts → ends | What moves | What stays fixed | Sound | Why we cut |
|---|---|---|---|---|---|---|---|
| S1 | 3.5 s | tactical_high, OPEN TIGHT: frame 0-1.2 s close-up on the key duel (players fill ~35-4 | D2 → D2 | nothing (still) | ground mark + lines; whole frame (still) | low stadium ambience bed; short riser 0.3 s | The question is on screen; cut to the setup so the viewer sees what is at stake. |
| S2 | 3.5 s | tactical_high, static | A11 → A11 | nothing (still) | ground mark + lines; whole frame (still) | VO + ambience | The setup is known; cut to option A to show the obstacle. |
| S3 | 7.0 s | tactical_high, static | A11 → D2 | A11, D2 | ground mark + lines; freeze at the end | freeze click + short negative tone | A ends frozen on the error; the open question is 'what if...?', so rewind. |
| S4 | 2.0 s | tactical_high, ease back to the setup framing | A11 → A11 | nothing (still) | ground mark + lines; whole frame (still) | rewind whoosh (original/licensed) | Back on the identical start, so only the variable can explain the difference. |
| S5 | 7.5 s | tactical_high, static | A11 → D2 | A11, D2 | ground mark + lines; freeze at the end | freeze click | B ends frozen on the answer; cut to explain why while the image stays. |
| S6 | 6.0 s | tactical_high, slow 6-degree orbit | D2 → D2 | nothing (still) | ground mark + lines; whole frame (still) | freeze click + ambience ducks -12 dB | The 'why' is answered; cut to the rule. |
| S7 | 8.5 s | tactical_high, static; frozen pitch blurred behind 80% dark overlay | A11 → A11 | nothing (still) | ground mark + lines; whole frame (still) | soft UI tick per rule line | End: rule + follow card. |

Cuts: overlap the last frame of a shot with the first of the next and match the centre and size of the focus (rule 10). In a zoom the focus does not move on screen.
