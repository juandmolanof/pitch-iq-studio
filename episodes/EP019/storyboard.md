# EP019 — Receive Between the Lines / Recibe entre líneas · storyboard.md

## Three panels (docs/TECNICA_VISUAL.md)

Designed from panel 3 backwards. Panel 3 must answer panel 1: on the last image the viewer can point at the answer. Juan's script approval covers these panels; no production without it.

- **Drawable answer:** Move up into the pocket between two opponent midfielders and in front of the defence, so one pass through the gap breaks the midfield line.
- **Fixed reference (the ladder):** White ground mark at A5's starting spot (40,60) plus the pitch lines and mowing stripes; anchored to the ground, never moves with a player or the camera, in frame from the setup through the explanation.
- **Single variable:** Only what Attacking midfielder (THE RECEIVER) (A10) does changes; camera, scale, start, every other actor's path and speed are identical until +0.1 s into the play.  
  ES: Solo cambia lo que hace Mediapunta (EL QUE RECIBE) (A10); cámara, escala, inicio y el recorrido y la velocidad de los demás son idénticos hasta +0.1 s de la jugada.
- **Visible stake (the larva):** the question in the headline stays open until the B freeze.

| Panel | Drawing (positions, direction of movement) | VO EN | VO ES |
|---|---|---|---|
| 1. The question | Start state. A5 (Centre-back (ON THE BALL)) at (40,60); A10 (Attacking midfielder (THE RECEIVER)) at (55,52); D6 (Midfielder (left of gap)) at (58,42). Headline on screen from frame 0. | He comes closer to help. Why does that help nobody? | Se acerca para ayudar. ¿Por qué no ayuda a nadie? |
| 2. The obstacle (same side, same framing) | A, frozen on the error: A5 (Centre-back (ON THE BALL)) at (40,60); A10 (Attacking midfielder (THE RECEIVER)) at (49,55); D6 (Midfielder (left of gap)) at (58,42). Movement: A10 come short → (49,55); D8 follow tight → (53,56); A5 pass ground → (49,55). | He drops in front of their midfield. He gets it, but he's marked and facing his own goal. No line broken. | Baja por delante de su medio. La recibe, pero marcado y de espaldas. Ninguna línea rota. |
| 3. The proof | B, frozen on the answer: A5 (Centre-back (ON THE BALL)) at (40,60); A10 (Attacking midfielder (THE RECEIVER)) at (65,50); D6 (Midfielder (left of gap)) at (58,42). Movement: A10 move into pocket → (65,50); A5 through pass → (65,50); D5 step late → (71,55). | Now he moves up, behind their midfield and in front of their defence. One pass through the gap breaks the line. | Ahora sube, detrás de su medio y delante de su defensa. Un pase por el hueco rompe la línea. |

**Sources:** [Soccer Coach Weekly — Between the lines](https://www.soccercoachweekly.net/practice-plans/smart-sessions-advanced-skills/between-the-lines/); [Sport Session Planner — Defending the lines](https://www.sportsessionplanner.com/s/Wv1Ri/Defending-the-Lines.html?interface=en)
  
**Simplifications:** 'Between the lines' needs the pass lane open; it is not always available. Freeze on the reception, no goal.
  
**Hardest shot:** S5 B · Finds the pocket: the contact frame and the plant foot (no gap between foot and ball, no sliding). See the 4-second rehearsal in `handoff.md`.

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
| A5 | A | Centre-back (ON THE BALL) | Central (CON BALÓN) | 40 | 60 |
| A4 | A | Centre-back | Central | 40 | 38 |
| A6 | A | Holding midfielder | Volante de contención | 47 | 48 |
| A10 | A | Attacking midfielder (THE RECEIVER) | Mediapunta (EL QUE RECIBE) | 55 | 52 |
| A9 | A | Striker | Delantero | 80 | 52 |
| A7 | A | Right winger | Extremo derecho | 70 | 88 |
| D6 | D | Midfielder (left of gap) | Volante (izquierda del hueco) | 58 | 42 |
| D8 | D | Midfielder (right of gap) | Volante (derecha del hueco) | 58 | 60 |
| D7 | D | Wide midfielder | Volante por fuera | 56 | 78 |
| D4 | D | Centre-back | Central | 74 | 44 |
| D5 | D | Centre-back | Central | 74 | 58 |

Teams: A = Attacking team (in possession) (#2F6BFF); D = Defending team (#FF7A1A)
Initial state: {"ball_holder": "A5", "ball_position": {"x": 40.6, "y": 60, "z_m": 0.11}, "positions": "players[].initial_position"}

## S1 · Hook: coming closer · 00.00–03.50 s

**Camera:** tactical_high, target (58,52), FOV 56°, OPEN TIGHT: frame 0-1.2 s close-up on the key duel (players fill ~35-40% of frame height, ball visible), then pull out to the tactical framing by 2.0 s; then slow push-in 5%.

**Initial state (key actors):** ball holder A5; A5 (40,60); A10 (55,52); D6 (58,42); D8 (58,60); D4 (74,44); D5 (74,58); ball {'x': 40.6, 'y': 60, 'z_m': 0.11}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 00.20 | highlight | A10 | — | — | 3.3 |  |

**Overlays:**
- hook_headline_xl (screen, 00.00–02.50) → EN: **STOP COMING SHORT
find the gap** · ES: **NO VENGAS CORTO
busca el hueco**
- label_chip_question (A10, 00.60–03.50) → EN: **HELPING?** · ES: **¿AYUDA?**
- section_chip_top_left_2 (screen, 00.00–03.50) → EN: **WHY NOT?** · ES: **¿POR QUÉ NO?**
- brand_chip_top_left (screen, 00.00–03.50) → EN: **PITCH IQ · BETWEEN THE LINES** · ES: **PITCH IQ · ENTRE LÍNEAS**

**VO EN:** He comes closer to help. Why does that help nobody?  
**VO ES:** Se acerca para ayudar. ¿Por qué no ayuda a nadie?  

**Transition:** cut.  **Audio/SFX:** 0.0 s low stadium ambience bed; 3.2 s short riser 0.3 s

## S2 · Setup: two lines · 03.50–07.50 s

**Camera:** tactical_high, target (58,52), FOV 56°, static.

**Initial state (key actors):** ball holder A5; A5 (40,60); A10 (55,52); D6 (58,42); D8 (58,60); D4 (74,44); D5 (74,58); ball {'x': 40, 'y': 60, 'z_m': 0.11}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 03.80 | highlight | A10 | — | — | 3.5 |  |

**Overlays:**
- line_band_orange (D6-D8-D7, 03.80–07.50) → EN: **MIDFIELD LINE** · ES: **LÍNEA DE MEDIOS**
- line_band_orange (D4-D5, 04.50–07.50) → EN: **DEFENSIVE LINE** · ES: **LÍNEA DEFENSIVA**
- fixed_reference_ground_mark ((40,60), 03.50–07.50)
- section_chip_top_left_2 (screen, 03.50–07.50) → EN: **THE SETUP** · ES: **EL PUNTO DE PARTIDA**
- brand_chip_top_left (screen, 03.50–07.50) → EN: **PITCH IQ · BETWEEN THE LINES** · ES: **PITCH IQ · ENTRE LÍNEAS**

**VO EN:** Their midfield is one line. Their defence is another.  
**VO ES:** Su medio es una línea. Su defensa es otra.  

**Transition:** cut.  **Audio/SFX:** —

## S3 · A · Comes short · 07.50–14.50 s

**Camera:** tactical_high, target (58,52), FOV 56°, static.

**Initial state (key actors):** ball holder A5; A5 (40,60); A10 (55,52); D6 (58,42); D8 (58,60); D4 (74,44); D5 (74,58); ball {'x': 40, 'y': 60, 'z_m': 0.11}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 07.70 | come_short | A10 | — | (55,52) → (49,55) | 0.9 |  |
| 07.80 | follow_tight | D8 | — | (58,60) → (53,56) | 0.9 | D8 follows him, stays touch-tight. |
| 08.70 | pass_ground | A5 | A10 | (40,60) → (49,55) | 0.7 | Short pass in front of the midfield line. |
| 09.70 | freeze_frame | None | — | — | 4.8 | Hold the frame. No outcome is shown. |

**Overlays:**
- pass_line_solid_white (A5->A10, 09.70–14.50)
- red_x_icon_and_ring (A10, 09.70–14.50) → EN: **NO LINE BROKEN** · ES: **NINGUNA LÍNEA ROTA**
- fixed_reference_ground_mark ((40,60), 07.50–14.50)
- section_chip_top_left_2 (screen, 07.50–14.50) → EN: **A · COMES SHORT** · ES: **A · VIENE CORTO**
- brand_chip_top_left (screen, 07.50–14.50) → EN: **PITCH IQ · BETWEEN THE LINES** · ES: **PITCH IQ · ENTRE LÍNEAS**

**VO EN:** He drops in front of their midfield. He gets it, but he's marked and facing his own goal. No line broken.  
**VO ES:** Baja por delante de su medio. La recibe, pero marcado y de espaldas. Ninguna línea rota.  

**Transition:** rewind_effect.  **Audio/SFX:** 8.7 s pass kick; 9.7 s freeze click + short negative tone

## S4 · Reset: same start · 14.50–16.50 s

**Camera:** tactical_high, target (58,52), FOV 56°, ease back to the setup framing.

**Initial state (key actors):** ball holder A10; A5 (40,60); A10 (49,55); D6 (58,42); D8 (53,56); D4 (74,44); D5 (74,58); ball {'x': 49, 'y': 55, 'z_m': 0.11}

**Rewind restore:** ends exactly on `restore_state_at_end` (master time 0.0 s).

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 14.50 | rewind | None | — | — | 2.0 | Reverse the previous motion at ~4x with rewind treatment (desaturate 40%, chevrons) and end EXACTLY on restore_state_at_end (state at master time 0.0 s). |

**Overlays:**
- rewind_chevrons_center (screen, 14.50–16.50) → EN: **SAME START** · ES: **MISMO INICIO**
- fixed_reference_ground_mark ((40,60), 14.50–16.50)
- section_chip_top_left_2 (screen, 14.50–16.50) → EN: **RESET** · ES: **MISMO INICIO**
- brand_chip_top_left (screen, 14.50–16.50) → EN: **PITCH IQ · BETWEEN THE LINES** · ES: **PITCH IQ · ENTRE LÍNEAS**

**VO EN:** Same start.  
**VO ES:** Mismo inicio.  

**Transition:** cut.  **Audio/SFX:** 14.5 s rewind whoosh (original/licensed)

## S5 · B · Finds the pocket · 16.50–24.50 s

**Camera:** tactical_high, target (58,52), FOV 56°, static.

**Initial state (key actors):** ball holder A5; A5 (40,60); A10 (55,52); D6 (58,42); D8 (58,60); D4 (74,44); D5 (74,58); ball {'x': 40.6, 'y': 60, 'z_m': 0.11}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 16.60 | move_into_pocket | A10 | — | (55,52) → (65,50) | 1.4 | Behind D6/D8, in front of D4/D5; D6 and D8 are watching the ball. |
| 18.10 | through_pass | A5 | A10 | (40,60) → (65,50) | 1.0 | Pass through the gap between D6 and D8. |
| 18.50 | step_late | D5 | — | (74,58) → (71,55) | 0.8 |  |
| 19.30 | freeze_frame | None | — | — | 5.2 | Freeze on A10's half-turned reception. |

**Overlays:**
- ground_zone_green_translucent (polygon:(60,44)(70,44)(70,58)(60,58), 16.70–24.50) → EN: **THE POCKET** · ES: **EL HUECO**
- pass_line_solid_white (A5->A10, 19.30–24.50)
- label_chip_green_check (A10, 19.30–24.50) → EN: **LINE BROKEN** · ES: **LÍNEA ROTA**
- fixed_reference_ground_mark ((40,60), 16.50–24.50)
- section_chip_top_left_2 (screen, 16.50–24.50) → EN: **B · THE POCKET** · ES: **B · EL HUECO**
- brand_chip_top_left (screen, 16.50–24.50) → EN: **PITCH IQ · BETWEEN THE LINES** · ES: **PITCH IQ · ENTRE LÍNEAS**

**VO EN:** Now he moves up, behind their midfield and in front of their defence. One pass through the gap breaks the line.  
**VO ES:** Ahora sube, detrás de su medio y delante de su defensa. Un pase por el hueco rompe la línea.  

**Transition:** flash_to_freeze.  **Audio/SFX:** 18.1 s pass kick; 19.3 s freeze click

## S6 · Why: behind them, they can't see you · 24.50–30.50 s

**Camera:** tactical_high, target (58,52), FOV 56°, slow 6-degree orbit.

**Initial state (key actors):** ball holder A10; A5 (40,60); A10 (65,50); D6 (58,42); D8 (58,60); D4 (74,44); D5 (71.75,55.75); ball {'x': 65, 'y': 50, 'z_m': 0.11}. Freeze of master time 19.1 s.

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 24.70 | highlight | D6 | — | — | 5.5 | D6, D7, D8 dimmed: out of the play. |

**Overlays:**
- count_chip_orange (D6, D7, D8, 24.70–30.50) → EN: **3 OUT OF THE PLAY** · ES: **3 FUERA DE LA JUGADA**
- fixed_reference_ground_mark ((40,60), 24.50–30.50)
- section_chip_top_left_2 (screen, 24.50–30.50) → EN: **WHY** · ES: **POR QUÉ**
- brand_chip_top_left (screen, 24.50–30.50) → EN: **PITCH IQ · BETWEEN THE LINES** · ES: **PITCH IQ · ENTRE LÍNEAS**

**VO EN:** Behind their midfield, they can't see you. And one pass leaves three of them out of the play.  
**VO ES:** Detrás de su medio no te ven. Y un pase deja a tres de ellos fuera de la jugada.  

**Transition:** dark_dissolve_0.4s.  **Audio/SFX:** 24.5 s freeze click + ambience ducks -12 dB

## S7 · Rule card + CTA · 30.50–39.00 s

**Camera:** tactical_high, target (58,52), FOV 56°, static; frozen pitch blurred behind 80% dark overlay.

**Initial state (key actors):** ball holder A10; A5 (40,60); A10 (65,50); D6 (58,42); D8 (58,60); D4 (74,44); D5 (71,55); ball {'x': 65, 'y': 50, 'z_m': 0.11}. Freeze of master time 24.5 s.

**Overlays:**
- title_card (screen, 30.60–39.00) → EN: **BETWEEN THE LINES** · ES: **ENTRE LÍNEAS**
- rule_line_1 (screen, 31.00–39.00) → EN: **Don't come short in front** · ES: **No vengas corto por delante**
- rule_line_2 (screen, 31.80–39.00) → EN: **Find the gap behind their midfield** · ES: **Busca el hueco detrás de su medio**
- cta_chip (screen, 33.30–35.50) → EN: **Where would you ask for the ball?** · ES: **¿Dónde pedirías el balón?**
- follow_cta_card (screen, 35.50–39.00) → EN: **FOLLOW · NEW PLAY MON · WED · FRI** · ES: **SÍGUENOS · JUGADA NUEVA LUN · MIÉ · VIE**
- section_chip_top_left_2 (screen, 30.50–39.00) → EN: **KEY PRINCIPLE** · ES: **PRINCIPIO CLAVE**
- brand_chip_top_left (screen, 30.50–39.00) → EN: **PITCH IQ · BETWEEN THE LINES** · ES: **PITCH IQ · ENTRE LÍNEAS**

**VO EN:** Don't come short. Find the gap. Where would you ask for it? Follow for a new play every Monday, Wednesday and Friday.  
**VO ES:** No vengas corto. Busca el hueco. ¿Dónde la pedirías? Síguenos: una jugada nueva cada lunes, miércoles y viernes.  

**Transition:** end.  **Audio/SFX:** 31.0 s soft UI tick per rule line

## Risks per scene

- **S4:** Must end in the exact S2 state.

## Per-shot notes (gaze, motion, sound, cut)

| Shot | Dur | Framing | Gaze starts → ends | What moves | What stays fixed | Sound | Why we cut |
|---|---|---|---|---|---|---|---|
| S1 | 3.5 s | tactical_high, OPEN TIGHT: frame 0-1.2 s close-up on the key duel (players fill ~35-4 | A10 → A10 | nothing (still) | ground mark + lines; whole frame (still) | low stadium ambience bed; short riser 0.3 s | The question is on screen; cut to the setup so the viewer sees what is at stake. |
| S2 | 4.0 s | tactical_high, static | A10 → A10 | nothing (still) | ground mark + lines; whole frame (still) | VO + ambience | The setup is known; cut to option A to show the obstacle. |
| S3 | 7.0 s | tactical_high, static | A10 → A10 | A10, A5, D8 | ground mark + lines; freeze at the end | pass kick; freeze click + short negative tone | A ends frozen on the error; the open question is 'what if...?', so rewind. |
| S4 | 2.0 s | tactical_high, ease back to the setup framing | A10 → A10 | nothing (still) | ground mark + lines; whole frame (still) | rewind whoosh (original/licensed) | Back on the identical start, so only the variable can explain the difference. |
| S5 | 8.0 s | tactical_high, static | A10 → D5 | A10, A5, D5 | ground mark + lines; freeze at the end | pass kick; freeze click | B ends frozen on the answer; cut to explain why while the image stays. |
| S6 | 6.0 s | tactical_high, slow 6-degree orbit | D6 → D6 | nothing (still) | ground mark + lines; whole frame (still) | freeze click + ambience ducks -12 dB | The 'why' is answered; cut to the rule. |
| S7 | 8.5 s | tactical_high, static; frozen pitch blurred behind 80% dark overlay | A10 → A10 | nothing (still) | ground mark + lines; whole frame (still) | soft UI tick per rule line | End: rule + follow card. |

Cuts: overlap the last frame of a shot with the first of the next and match the centre and size of the focus (rule 10). In a zoom the focus does not move on screen.
