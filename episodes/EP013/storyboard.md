# EP013 — Switch of Play: Overload to Isolate / Cambio de frente: cargar para aislar · storyboard.md

## Three panels (docs/TECNICA_VISUAL.md)

Designed from panel 3 backwards. Panel 3 must answer panel 1: on the last image the viewer can point at the answer. Juan's script approval covers these panels; no production without it.

- **Drawable answer:** Keep the overload as bait, play back into the middle and switch quickly to the isolated winger before the defence slides.
- **Fixed reference (the ladder):** White ground mark at A8's starting spot (62,30) plus the pitch lines and mowing stripes; anchored to the ground, never moves with a player or the camera, in frame from the setup through the explanation.
- **Single variable:** Only what Left central midfielder (ON THE BALL) (A8) does changes; camera, scale, start, every other actor's path and speed are identical until +0.4 s into the play.  
  ES: Solo cambia lo que hace Interior izquierdo (CON BALÓN) (A8); cámara, escala, inicio y el recorrido y la velocidad de los demás son idénticos hasta +0.4 s de la jugada.
- **Visible stake (the larva):** the question in the headline stays open until the B freeze.

| Panel | Drawing (positions, direction of movement) | VO EN | VO ES |
|---|---|---|---|
| 1. The question | Start state. A8 (Left central midfielder (ON THE BALL)) at (62,30); A6 (Holding midfielder (THE SWITCHER)) at (55,50); A7 (Right winger (ISOLATED)) at (78,92). Headline on screen from frame 0. | Five players near the ball. The best option is far away. | Cinco jugadores junto al balón. La mejor opción está lejos. |
| 2. The obstacle (same side, same framing) | A, frozen on the error: A8 (Left central midfielder (ON THE BALL)) at (62,30); A6 (Holding midfielder (THE SWITCHER)) at (55,50); A7 (Right winger (ISOLATED)) at (78,92). Movement: D3 step in lane → (74,15); D11 close down → (60,33); A8 pass ground → (74,15). | He keeps forcing it on the crowded side. Too many defenders there. Ball lost. | Insiste por el lado cargado. Ahí hay demasiados rivales. Balón perdido. |
| 3. The proof | B, frozen on the answer: A8 (Left central midfielder (ON THE BALL)) at (62,30); A6 (Holding midfielder (THE SWITCHER)) at (55,50); A7 (Right winger (ISOLATED)) at (78,92). Movement: D3 step in lane → (74,15); D11 close down → (60,33); A8 pass ground → (55,50); A6 switch pass → (78,92). | Now the crowd stays on one side, and the ball goes to the other. Your winger is one against one, with space. | Ahora la gente se queda en un lado y el balón va al otro. Tu extremo queda uno contra uno, con espacio. |

**Sources:** [FIFA Training Centre — 8v6 small-sided game: switching play and creating overloads](https://www.fifatrainingcentre.com/en/practice/talent-coach-programme/create-and-finish/8v6-small-sided-game-attacking-unbalanced-overloads.php); [The Coaches' Voice — Overloads: football tactics explained](https://learning.coachesvoice.com/cv/overloads-football-tactics-explained-guardiola-liverpool-messi/); [Elite Soccer Coaching — Overload with a switch of play](https://elitesoccercoaching.net/in-possession/overload-with-a-switch-of-play); [FIFA Training Centre — Switch of play (in possession)](https://www.fifatrainingcentre.com/en/game/game-analysis/in-possession/switch-of-play.php)
  
**Simplifications:** Player counts on screen (5 v 4, 1 v 1) are counts in this simulated scene, not statistics. Switch must be quick enough to be credible (~1.6 s flight).
  
**Hardest shot:** S5 B · Back, then switch: the contact frame and the plant foot (no gap between foot and ball, no sliding). See the 4-second rehearsal in `handoff.md`.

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
| A8 | A | Left central midfielder (ON THE BALL) | Interior izquierdo (CON BALÓN) | 62 | 30 |
| A11 | A | Left winger | Extremo izquierdo | 76 | 12 |
| A3 | A | Left-back | Lateral izquierdo | 66 | 8 |
| A10 | A | Attacking midfielder | Mediapunta | 72 | 34 |
| A9 | A | Striker | Delantero | 80 | 46 |
| A6 | A | Holding midfielder (THE SWITCHER) | Volante de contención (EL DEL CAMBIO) | 55 | 50 |
| A7 | A | Right winger (ISOLATED) | Extremo derecho (AISLADO) | 78 | 92 |
| A2 | A | Right-back | Lateral derecho | 60 | 80 |
| D3 | D | Full-back on A11 | Lateral sobre A11 | 78 | 16 |
| D7 | D | Winger tracking A3 | Extremo que sigue a A3 | 68 | 16 |
| D6 | D | Midfielder | Volante | 66 | 34 |
| D8 | D | Midfielder | Volante | 70 | 44 |
| D4 | D | Centre-back | Central | 82 | 32 |
| D5 | D | Centre-back | Central | 82 | 46 |
| D11 | D | Forward pressing A8 | Delantero que presiona a A8 | 58 | 36 |
| D2 | D | Far full-back on A7 (ALONE) | Lateral lejano sobre A7 (SOLO) | 79 | 84 |
| D1 | D | Goalkeeper | Arquero | 97 | 50 |

Teams: A = Attacking team (in possession) (#2F6BFF); D = Defending team (#FF7A1A)
Initial state: {"ball_holder": "A8", "ball_position": {"x": 62, "y": 30, "z_m": 0.11}, "positions": "players[].initial_position"}

## S1 · Hook: crowd on one side · 00.00–03.50 s

**Camera:** tactical_high, target (70,50), FOV 64°, OPEN TIGHT: frame 0-1.2 s close-up on the key duel (players fill ~35-40% of frame height, ball visible), then pull out to the tactical framing by 2.0 s; then slow push-in 3%.

**Initial state (key actors):** ball holder A8; A8 (62,30); A6 (55,50); A7 (78,92); D2 (79,84); D3 (78,16); ball {'x': 62, 'y': 30, 'z_m': 0.11}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 00.20 | highlight | A7 | — | — | 3.3 | Green ring pulses on the isolated A7. |

**Overlays:**
- hook_headline_xl (screen, 00.00–02.50) → EN: **OVERLOAD HERE,
attack there** · ES: **CARGA AQUÍ,
ataca allá**
- label_chip_question (A7, 00.60–03.50) → EN: **FAR AWAY?** · ES: **¿LEJOS?**
- section_chip_top_left_2 (screen, 00.00–03.50) → EN: **WHERE'S THE SPACE?** · ES: **¿DÓNDE ESTÁ EL ESPACIO?**
- brand_chip_top_left (screen, 00.00–03.50) → EN: **PITCH IQ · SWITCH OF PLAY** · ES: **PITCH IQ · CAMBIO DE FRENTE**

**VO EN:** Five players near the ball. The best option is far away.  
**VO ES:** Cinco jugadores junto al balón. La mejor opción está lejos.  

**Transition:** cut.  **Audio/SFX:** 0.0 s low stadium ambience bed; 3.2 s short riser 0.3 s

## S2 · Setup: left side overloaded · 03.50–07.50 s

**Camera:** tactical_high, target (70,50), FOV 64°, static.

**Initial state (key actors):** ball holder A8; A8 (62,30); A6 (55,50); A7 (78,92); D2 (79,84); D3 (78,16); ball {'x': 62, 'y': 30, 'z_m': 0.11}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 03.80 | highlight | A8 | — | — | 3.5 |  |

**Overlays:**
- ground_zone_orange_translucent (polygon:(56,4)(84,4)(84,48)(56,48), 03.80–07.50) → EN: **CROWDED** · ES: **CARGADO**
- ground_zone_green_translucent (polygon:(66,70)(92,70)(92,99)(66,99), 04.70–07.50) → EN: **FREE SIDE** · ES: **LADO LIBRE**
- weak_side_inset_top_right (inset: A7 vs D2 close-up, 05.10–07.50) → EN: **FAR SIDE** · ES: **LADO DÉBIL**
- fixed_reference_ground_mark ((62,30), 03.50–07.50)
- section_chip_top_left_2 (screen, 03.50–07.50) → EN: **THE SETUP** · ES: **EL PUNTO DE PARTIDA**
- brand_chip_top_left (screen, 03.50–07.50) → EN: **PITCH IQ · SWITCH OF PLAY** · ES: **PITCH IQ · CAMBIO DE FRENTE**

**VO EN:** Your team is crowding the left. Their defence followed.  
**VO ES:** Tu equipo carga la izquierda. Su defensa los siguió.  

**Transition:** cut.  **Audio/SFX:** —

## S3 · A · Forces it on the crowded side · 07.50–14.50 s

**Camera:** tactical_high, target (70,50), FOV 64°, static.

**Initial state (key actors):** ball holder A8; A8 (62,30); A6 (55,50); A7 (78,92); D2 (79,84); D3 (78,16); ball {'x': 62, 'y': 30, 'z_m': 0.11}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 07.80 | step_in_lane | D3 | — | (78,16) → (74,15) | 0.6 | D3 reads the pass and steps in. |
| 07.80 | close_down | D11 | — | (58,36) → (60,33) | 0.6 |  |
| 08.10 | pass_ground | A8 | D3 | (62,30) → (74,15) | 0.8 | Forced pass toward A11 in traffic: intercepted by D3. |
| 08.90 | interception | D3 | — | — | 0.0 | New ball holder: D3. |
| 09.10 | freeze_frame | None | — | — | 5.4 | Hold the frame. No outcome is shown. |

**Overlays:**
- pass_line_solid_white (A8->A11 (cut by D3), 09.10–14.50)
- red_x_icon_and_ring (D3, 09.10–14.50) → EN: **TOO CROWDED** · ES: **DEMASIADA GENTE**
- fixed_reference_ground_mark ((62,30), 07.50–14.50)
- section_chip_top_left_2 (screen, 07.50–14.50) → EN: **A · FORCE IT** · ES: **A · INSISTIR**
- brand_chip_top_left (screen, 07.50–14.50) → EN: **PITCH IQ · SWITCH OF PLAY** · ES: **PITCH IQ · CAMBIO DE FRENTE**

**VO EN:** He keeps forcing it on the crowded side. Too many defenders there. Ball lost.  
**VO ES:** Insiste por el lado cargado. Ahí hay demasiados rivales. Balón perdido.  

**Transition:** rewind_effect.  **Audio/SFX:** 8.1 s pass kick; 8.9 s interception thud; 9.1 s freeze click + short negative tone

## S4 · Reset: same start · 14.50–16.50 s

**Camera:** tactical_high, target (70,50), FOV 64°, ease back to the setup framing.

**Initial state (key actors):** ball holder D3; A8 (62,30); A6 (55,50); A7 (78,92); D2 (79,84); D3 (74,15); ball {'x': 74, 'y': 15, 'z_m': 0.11}

**Rewind restore:** ends exactly on `restore_state_at_end` (master time 0.0 s).

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 14.50 | rewind | None | — | — | 2.0 | Reverse the previous motion at ~4x with rewind treatment (desaturate 40%, chevrons) and end EXACTLY on restore_state_at_end (state at master time 0.0 s). |

**Overlays:**
- rewind_chevrons_center (screen, 14.50–16.50) → EN: **SAME START** · ES: **MISMO INICIO**
- fixed_reference_ground_mark ((62,30), 14.50–16.50)
- section_chip_top_left_2 (screen, 14.50–16.50) → EN: **RESET** · ES: **MISMO INICIO**
- brand_chip_top_left (screen, 14.50–16.50) → EN: **PITCH IQ · SWITCH OF PLAY** · ES: **PITCH IQ · CAMBIO DE FRENTE**

**VO EN:** Same start.  
**VO ES:** Mismo inicio.  

**Transition:** cut.  **Audio/SFX:** 14.5 s rewind whoosh (original/licensed)

## S5 · B · Back, then switch · 16.50–25.00 s

**Camera:** tactical_high, target (70,50), FOV 64°, wide follow of the ball, 0.3 s lag.

**Initial state (key actors):** ball holder A8; A8 (62,30); A6 (55,50); A7 (78,92); D2 (79,84); D3 (78,16); ball {'x': 62, 'y': 30, 'z_m': 0.11}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 16.80 | step_in_lane | D3 | — | (78,16) → (74,15) | 0.6 | Same read as in A: D3 steps in. |
| 16.80 | close_down | D11 | — | (58,36) → (60,33) | 0.6 |  |
| 16.90 | pass_ground | A8 | A6 | (62,30) → (55,50) | 0.8 | Back into the middle. |
| 17.90 | switch_pass | A6 | A7 | (55,50) → (78,92) | 1.6 | Long diagonal switch, ~37 m, lofted (z up to ~6 m). |
| 18.10 | slide_late | D5 | — | (82,46) → (83,56) | 1.6 |  |
| 18.10 | slide_late | D8 | — | (70,44) → (70,54) | 1.6 |  |
| 18.50 | set_1v1 | D2 | — | (79,84) → (80,86) | 1.0 | D2 alone against A7. |
| 19.70 | freeze_frame | None | — | — | 5.3 | Freeze on A7's first touch: 1v1 with space. No outcome. |

**Overlays:**
- pass_line_solid_white (A8->A6, 19.70–25.00)
- pass_arc_white (A6->A7, 19.70–25.00)
- label_chip_green_check (A7, 19.70–25.00) → EN: **1 v 1 + SPACE** · ES: **1 v 1 + ESPACIO**
- weak_side_inset_top_right (inset: A7 vs D2 close-up, 16.90–17.90) → EN: **FAR SIDE** · ES: **LADO DÉBIL**
- fixed_reference_ground_mark ((62,30), 16.50–25.00)
- section_chip_top_left_2 (screen, 16.50–25.00) → EN: **B · SWITCH** · ES: **B · CAMBIO**
- brand_chip_top_left (screen, 16.50–25.00) → EN: **PITCH IQ · SWITCH OF PLAY** · ES: **PITCH IQ · CAMBIO DE FRENTE**

**VO EN:** Now the crowd stays on one side, and the ball goes to the other. Your winger is one against one, with space.  
**VO ES:** Ahora la gente se queda en un lado y el balón va al otro. Tu extremo queda uno contra uno, con espacio.  

**Transition:** flash_to_freeze.  **Audio/SFX:** 16.9 s pass kick; 17.9 s long pass strike; 19.7 s freeze click

## S6 · Why: the crowd is bait · 25.00–31.00 s

**Camera:** tactical_high, target (70,50), FOV 64°, slow 6-degree orbit.

**Initial state (key actors):** ball holder None; A8 (62,30); A6 (55,50); A7 (78,92); D2 (79,84); D3 (74,15); ball {'x': 55.0, 'y': 50.0, 'z_m': 0.11}. Freeze of master time 17.9 s.

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 25.20 | highlight | A6 | — | — | 5.5 | Counters appear over each side. |

**Overlays:**
- count_chip_orange (left side, 25.20–31.00) → EN: **5 v 4** · ES: **5 v 4**
- count_chip_green (A7 vs D2, 26.20–31.00) → EN: **1 v 1** · ES: **1 v 1**
- pass_arc_white_dashed (A6->A7, 27.00–31.00)
- fixed_reference_ground_mark ((62,30), 25.00–31.00)
- section_chip_top_left_2 (screen, 25.00–31.00) → EN: **WHY** · ES: **POR QUÉ**
- brand_chip_top_left (screen, 25.00–31.00) → EN: **PITCH IQ · SWITCH OF PLAY** · ES: **PITCH IQ · CAMBIO DE FRENTE**

**VO EN:** The crowd isn't there to finish the move. It's there to pull them over.  
**VO ES:** La acumulación no está para terminar la jugada. Está para arrastrarlos.  

**Transition:** dark_dissolve_0.4s.  **Audio/SFX:** 25.0 s freeze click + ambience ducks -12 dB

## S7 · Rule card + CTA · 31.00–39.50 s

**Camera:** tactical_high, target (70,50), FOV 64°, static; frozen pitch blurred behind 80% dark overlay.

**Initial state (key actors):** ball holder A7; A8 (62,30); A6 (55,50); A7 (78,92); D2 (80,86); D3 (74,15); ball {'x': 78, 'y': 92, 'z_m': 0.11}. Freeze of master time 25.0 s.

**Overlays:**
- title_card (screen, 31.10–39.50) → EN: **OVERLOAD TO ISOLATE** · ES: **CARGAR PARA AISLAR**
- rule_line_1 (screen, 31.50–39.50) → EN: **Overload one side** · ES: **Carga un lado**
- rule_line_2 (screen, 32.30–39.50) → EN: **Then switch to the free side** · ES: **Luego cambia al lado libre**
- cta_chip (screen, 33.80–36.00) → EN: **Would you switch it or keep it?** · ES: **¿Cambiarías de frente o insistirías?**
- follow_cta_card (screen, 36.00–39.50) → EN: **FOLLOW · NEW PLAY MON · WED · FRI** · ES: **SÍGUENOS · JUGADA NUEVA LUN · MIÉ · VIE**
- section_chip_top_left_2 (screen, 31.00–39.50) → EN: **KEY PRINCIPLE** · ES: **PRINCIPIO CLAVE**
- brand_chip_top_left (screen, 31.00–39.50) → EN: **PITCH IQ · SWITCH OF PLAY** · ES: **PITCH IQ · CAMBIO DE FRENTE**

**VO EN:** Overload one side, finish on the other. Would you switch it? Follow for a new play every Monday, Wednesday and Friday.  
**VO ES:** Carga un lado y termina en el otro. ¿Cambiarías de frente? Síguenos: una jugada nueva cada lunes, miércoles y viernes.  

**Transition:** end.  **Audio/SFX:** 31.5 s soft UI tick per rule line

## Risks per scene

- **S4:** Must end in the exact S2 state.
- **S5:** The switch must arrive before D5/D8 finish sliding (master ~22.9 s).

## Per-shot notes (gaze, motion, sound, cut)

| Shot | Dur | Framing | Gaze starts → ends | What moves | What stays fixed | Sound | Why we cut |
|---|---|---|---|---|---|---|---|
| S1 | 3.5 s | tactical_high, OPEN TIGHT: frame 0-1.2 s close-up on the key duel (players fill ~35-4 | A7 → A7 | nothing (still) | ground mark + lines; whole frame (still) | low stadium ambience bed; short riser 0.3 s | The question is on screen; cut to the setup so the viewer sees what is at stake. |
| S2 | 4.0 s | tactical_high, static | A8 → A8 | nothing (still) | ground mark + lines; whole frame (still) | VO + ambience | The setup is known; cut to option A to show the obstacle. |
| S3 | 7.0 s | tactical_high, static | D3 → D3 | A8, D11, D3 | ground mark + lines; freeze at the end | pass kick; interception thud; freeze click + short negative tone | A ends frozen on the error; the open question is 'what if...?', so rewind. |
| S4 | 2.0 s | tactical_high, ease back to the setup framing | D3 → D3 | nothing (still) | ground mark + lines; whole frame (still) | rewind whoosh (original/licensed) | Back on the identical start, so only the variable can explain the difference. |
| S5 | 8.5 s | tactical_high, wide follow of the ball, 0.3 s lag | D3 → D2 | A6, A8, D11, D2, D3, D5, D8 | ground mark + lines; freeze at the end | pass kick; long pass strike; freeze click | B ends frozen on the answer; cut to explain why while the image stays. |
| S6 | 6.0 s | tactical_high, slow 6-degree orbit | A6 → A6 | nothing (still) | ground mark + lines; whole frame (still) | freeze click + ambience ducks -12 dB | The 'why' is answered; cut to the rule. |
| S7 | 8.5 s | tactical_high, static; frozen pitch blurred behind 80% dark overlay | A7 → A7 | nothing (still) | ground mark + lines; whole frame (still) | soft UI tick per rule line | End: rule + follow card. |

Cuts: overlap the last frame of a shot with the first of the next and match the centre and size of the focus (rule 10). In a zoom the focus does not move on screen.
