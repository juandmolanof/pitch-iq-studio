# EP014 — Defending 1v1: Don't Dive In / Defender el uno contra uno: no te lances · storyboard.md

## Three panels (docs/TECNICA_VISUAL.md)

Designed from panel 3 backwards. Panel 3 must answer panel 1: on the last image the viewer can point at the answer. Juan's script approval covers these panels; no production without it.

- **Drawable answer:** Close fast, then slow down at about two metres, get side-on and show the attacker toward the touchline while cover arrives.
- **Fixed reference (the ladder):** White ground mark at A2's starting spot (20,70) plus the pitch lines and mowing stripes; anchored to the ground, never moves with a player or the camera, in frame from the setup through the explanation.
- **Single variable:** Only what Our right-back (THE DEFENDER) (A2) does changes; camera, scale, start, every other actor's path and speed are identical until +0 s into the play.  
  ES: Solo cambia lo que hace Nuestro lateral derecho (EL QUE DEFIENDE) (A2); cámara, escala, inicio y el recorrido y la velocidad de los demás son idénticos hasta +0 s de la jugada.
- **Visible stake (the larva):** the question in the headline stays open until the B freeze.

| Panel | Drawing (positions, direction of movement) | VO EN | VO ES |
|---|---|---|---|
| 1. The question | Start state. A2 (Our right-back (THE DEFENDER)) at (20,70); B7 (Their winger (ON THE BALL)) at (30,75); A5 (Our centre-back (COVER)) at (14,52). Headline on screen from frame 0. | Want to lose a one-on-one? Dive in. | ¿Quieres perder el uno contra uno? Lánzate. |
| 2. The obstacle (same side, same framing) | A, frozen on the error: A2 (Our right-back (THE DEFENDER)) at (27,74); B7 (Their winger (ON THE BALL)) at (18,64); A5 (Our centre-back (COVER)) at (17,58). Movement: A2 close and lunge → (27,74); B7 knock past inside → (18,64); A5 cover late → (17,58). | He dives in. One touch, and the attacker is past him, heading for goal. | Se lanza. Un toque y el atacante lo deja atrás, rumbo al arco. |
| 3. The proof | B, frozen on the answer: A2 (Our right-back (THE DEFENDER)) at (23,82); B7 (Their winger (ON THE BALL)) at (24,86); A5 (Our centre-back (COVER)) at (17,62). Movement: A2 close fast → (25.5,72); A2 jockey side on → (23,82); A5 cover arrives → (17,62); B7 carry forced wide → (24,86). | Now: close fast, then slow down. Side-on, and show him the touchline. Help is coming. | Ahora: cierra rápido y frena. De perfil, y muéstrale la banda. La ayuda ya llega. |

**Sources:** [Sport Session Planner — 1v1 Defending: applying pressure](https://www.sportsessionplanner.com/s/Lu2ab/1v1-Defending---Applying-Pressure.html?interface=en); [Lexington United — Teaching 1 vs. 1 defending (Dick Bate progression)](https://lexingtonunited.org/teaching-1-vs-1-defending/); [FIFA Training Centre — Defending in 1v1: orientating attackers away from goal](https://www.fifatrainingcentre.com/en/practice/talent-coach-programme/deny-and-protect/defending-in-1v1-orientating-attackers-away-from-goal.php); [FIFA Training Centre — Zonal defending 1](https://www.fifatrainingcentre.com/en/practice/talent-coach-programme/zonal-defending/zonal-defending-1.php)
  
**Simplifications:** 'Show outside' is a common default, not a universal rule (some teams show inside toward cover). Say 'away from goal'. No tackle injury or foul shown.
  
**Hardest shot:** S5 B · Close, slow, side-on: the contact frame and the plant foot (no gap between foot and ball, no sliding). See the 4-second rehearsal in `handoff.md`.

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
| A2 | A | Our right-back (THE DEFENDER) | Nuestro lateral derecho (EL QUE DEFIENDE) | 20 | 70 |
| A5 | A | Our centre-back (COVER) | Nuestro central (COBERTURA) | 14 | 52 |
| A4 | A | Our other centre-back | Nuestro otro central | 14 | 38 |
| A1 | A | Our goalkeeper | Nuestro arquero | 3 | 50 |
| B7 | B | Their winger (ON THE BALL) | Su extremo (CON BALÓN) | 30 | 75 |
| B9 | B | Their striker | Su delantero | 22 | 46 |

Teams: A = Our team (defending) (#2F6BFF); B = Opponent (attacking our goal at x = 0) (#FF7A1A)
Initial state: {"ball_holder": "B7", "ball_position": {"x": 29.4, "y": 75, "z_m": 0.11}, "positions": "players[].initial_position"}

## S1 · Hook: the 1v1 · 00.00–03.50 s

**Camera:** tactical_high, target (22,66), FOV 52°, OPEN TIGHT: frame 0-1.2 s close-up on the key duel (players fill ~35-40% of frame height, ball visible), then pull out to the tactical framing by 2.0 s; then slow push-in 5%.

**Initial state (key actors):** ball holder B7; A2 (20,70); B7 (30,75); A5 (14,52); ball {'x': 29.4, 'y': 75, 'z_m': 0.11}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 00.20 | highlight | A2 | — | — | 3.3 |  |

**Overlays:**
- hook_headline_xl (screen, 00.00–02.50) → EN: **DON'T DIVE IN
be patient** · ES: **NO TE LANCES
ten paciencia**
- label_chip_question (A2, 00.60–03.50) → EN: **DIVE IN?** · ES: **¿TE LANZAS?**
- section_chip_top_left_2 (screen, 00.00–03.50) → EN: **1 v 1** · ES: **1 v 1**
- brand_chip_top_left (screen, 00.00–03.50) → EN: **PITCH IQ · 1v1 DEFENDING** · ES: **PITCH IQ · DEFENDER 1v1**

**VO EN:** Want to lose a one-on-one? Dive in.  
**VO ES:** ¿Quieres perder el uno contra uno? Lánzate.  

**Transition:** cut.  **Audio/SFX:** 0.0 s low stadium ambience bed; 3.2 s short riser 0.3 s

## S2 · Setup: winger runs at your full-back · 03.50–07.50 s

**Camera:** tactical_high, target (22,66), FOV 52°, static.

**Initial state (key actors):** ball holder B7; A2 (20,70); B7 (30,75); A5 (14,52); ball {'x': 30, 'y': 75, 'z_m': 0.11}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 03.80 | highlight | B7 | — | — | 3.5 |  |

**Overlays:**
- label_chip_white (A2, 03.50–07.50) → EN: **YOUR FULL-BACK** · ES: **TU LATERAL**
- label_chip_orange_ring (B7, 04.10–07.50) → EN: **ATTACKER** · ES: **ATACANTE**
- fixed_reference_ground_mark ((20,70), 03.50–07.50)
- section_chip_top_left_2 (screen, 03.50–07.50) → EN: **THE SETUP** · ES: **EL PUNTO DE PARTIDA**
- brand_chip_top_left (screen, 03.50–07.50) → EN: **PITCH IQ · 1v1 DEFENDING** · ES: **PITCH IQ · DEFENDER 1v1**

**VO EN:** Their winger runs at your full-back. Your goal is behind him.  
**VO ES:** Su extremo encara a tu lateral. Tu arco está detrás.  

**Transition:** cut.  **Audio/SFX:** —

## S3 · A · Dives in · 07.50–14.50 s

**Camera:** tactical_high, target (22,66), FOV 52°, static.

**Initial state (key actors):** ball holder B7; A2 (20,70); B7 (30,75); A5 (14,52); ball {'x': 30, 'y': 75, 'z_m': 0.11}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 07.50 | close_and_lunge | A2 | — | (20,70) → (27,74) | 0.9 | Full sprint, then a lunge with the leg stretched. |
| 08.40 | tackle | A2 | — | — | 0.3 | Lunging tackle attempt: misses, off balance. No contact. |
| 08.50 | knock_past_inside | B7 | — | (30,75) → (18,64) | 1.8 | B7 touches past A2's planted leg, inside toward goal. |
| 09.10 | cover_late | A5 | — | (14,52) → (17,58) | 1.2 | A5 too far to help. |
| 10.50 | freeze_frame | None | — | — | 4.0 | Hold the frame. No outcome is shown. |

**Overlays:**
- run_line_dashed_red (A2 path, 10.50–14.50)
- red_x_icon_and_ring (A2, 10.50–14.50) → EN: **BEATEN** · ES: **SUPERADO**
- fixed_reference_ground_mark ((20,70), 07.50–14.50)
- section_chip_top_left_2 (screen, 07.50–14.50) → EN: **A · DIVES IN** · ES: **A · SE LANZA**
- brand_chip_top_left (screen, 07.50–14.50) → EN: **PITCH IQ · 1v1 DEFENDING** · ES: **PITCH IQ · DEFENDER 1v1**

**VO EN:** He dives in. One touch, and the attacker is past him, heading for goal.  
**VO ES:** Se lanza. Un toque y el atacante lo deja atrás, rumbo al arco.  

**Transition:** rewind_effect.  **Audio/SFX:** 8.4 s boot scrape; 10.5 s freeze click + short negative tone

## S4 · Reset: same start · 14.50–16.50 s

**Camera:** tactical_high, target (22,66), FOV 52°, ease back to the setup framing.

**Initial state (key actors):** ball holder B7; A2 (27,74); B7 (18,64); A5 (17,58); ball {'x': 18, 'y': 64, 'z_m': 0.11}

**Rewind restore:** ends exactly on `restore_state_at_end` (master time 0.0 s).

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 14.50 | rewind | None | — | — | 2.0 | Reverse the previous motion at ~4x with rewind treatment (desaturate 40%, chevrons) and end EXACTLY on restore_state_at_end (state at master time 0.0 s). |

**Overlays:**
- rewind_chevrons_center (screen, 14.50–16.50) → EN: **SAME START** · ES: **MISMO INICIO**
- fixed_reference_ground_mark ((20,70), 14.50–16.50)
- section_chip_top_left_2 (screen, 14.50–16.50) → EN: **RESET** · ES: **MISMO INICIO**
- brand_chip_top_left (screen, 14.50–16.50) → EN: **PITCH IQ · 1v1 DEFENDING** · ES: **PITCH IQ · DEFENDER 1v1**

**VO EN:** Same start.  
**VO ES:** Mismo inicio.  

**Transition:** cut.  **Audio/SFX:** 14.5 s rewind whoosh (original/licensed)

## S5 · B · Close, slow, side-on · 16.50–24.50 s

**Camera:** tactical_high, target (22,66), FOV 52°, static.

**Initial state (key actors):** ball holder B7; A2 (20,70); B7 (30,75); A5 (14,52); ball {'x': 29.4, 'y': 75, 'z_m': 0.11}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 16.50 | close_fast | A2 | — | (20,70) → (25.5,72) | 0.7 | Fast approach... |
| 17.20 | jockey_side_on | A2 | — | (25.5,72) → (23,82) | 1.4 | ...slows at ~2 m, side-on, right foot forward, blocking the inside. |
| 17.30 | cover_arrives | A5 | — | (14,52) → (17,62) | 1.4 | A5 arrives as cover. |
| 17.50 | carry_forced_wide | B7 | — | (30,75) → (24,86) | 1.6 | B7 is pushed toward the touchline. |
| 19.30 | freeze_frame | None | — | — | 5.2 | Freeze: B7 wide, A2 goal-side and inside, cover in place. No tackle shown. |

**Overlays:**
- body_shape_arrow_green (A2, 19.30–24.50) → EN: **SIDE-ON** · ES: **DE PERFIL**
- direction_arrow_green (B7 -> touchline, 19.30–24.50)
- label_chip_green_check (B7, 19.30–24.50) → EN: **AWAY FROM GOAL** · ES: **LEJOS DEL ARCO**
- pov_inset_top_right (inset: A2 eye line on B7 and the ball, 16.90–19.30) → EN: **DEFENDER'S VIEW** · ES: **LO QUE VE EL DEFENSOR**
- fixed_reference_ground_mark ((20,70), 16.50–24.50)
- section_chip_top_left_2 (screen, 16.50–24.50) → EN: **B · PATIENCE** · ES: **B · PACIENCIA**
- brand_chip_top_left (screen, 16.50–24.50) → EN: **PITCH IQ · 1v1 DEFENDING** · ES: **PITCH IQ · DEFENDER 1v1**

**VO EN:** Now: close fast, then slow down. Side-on, and show him the touchline. Help is coming.  
**VO ES:** Ahora: cierra rápido y frena. De perfil, y muéstrale la banda. La ayuda ya llega.  

**Transition:** flash_to_freeze.  **Audio/SFX:** 19.3 s freeze click

## S6 · Why: time for help · 24.50–30.50 s

**Camera:** tactical_high, target (22,66), FOV 52°, slow 6-degree orbit.

**Initial state (key actors):** ball holder B7; A2 (23,82); B7 (24,86); A5 (17,62); ball {'x': 24, 'y': 86, 'z_m': 0.11}. Freeze of master time 19.3 s.

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 24.70 | highlight | A5 | — | — | 5.5 | Stopwatch icon; cover arrow A5. |

**Overlays:**
- stopwatch_icon (A2, 24.70–30.50) → EN: **TIME = HELP** · ES: **TIEMPO = AYUDA**
- label_chip_green (A5, 25.50–30.50) → EN: **COVER** · ES: **COBERTURA**
- fixed_reference_ground_mark ((20,70), 24.50–30.50)
- section_chip_top_left_2 (screen, 24.50–30.50) → EN: **WHY** · ES: **POR QUÉ**
- brand_chip_top_left (screen, 24.50–30.50) → EN: **PITCH IQ · 1v1 DEFENDING** · ES: **PITCH IQ · DEFENDER 1v1**

**VO EN:** Patience wins the one-on-one. Every second you delay him, your team gets back.  
**VO ES:** La paciencia gana el uno contra uno. Cada segundo que lo frenas, tu equipo vuelve.  

**Transition:** dark_dissolve_0.4s.  **Audio/SFX:** 24.5 s freeze click + ambience ducks -12 dB

## S7 · Rule card + CTA · 30.50–39.00 s

**Camera:** tactical_high, target (22,66), FOV 52°, static; frozen pitch blurred behind 80% dark overlay.

**Initial state (key actors):** ball holder B7; A2 (23,82); B7 (24,86); A5 (17,62); ball {'x': 24, 'y': 86, 'z_m': 0.11}. Freeze of master time 24.5 s.

**Overlays:**
- title_card (screen, 30.60–39.00) → EN: **DEFENDING 1v1** · ES: **DEFENDER EL 1v1**
- rule_line_1 (screen, 31.00–39.00) → EN: **Close fast, then slow down** · ES: **Cierra rápido, luego frena**
- rule_line_2 (screen, 31.80–39.00) → EN: **Side-on: show him away from goal** · ES: **De perfil: lejos del arco**
- cta_chip (screen, 33.30–35.50) → EN: **Do you dive in or wait?** · ES: **¿Te lanzas o esperas?**
- follow_cta_card (screen, 35.50–39.00) → EN: **FOLLOW · NEW PLAY MON · WED · FRI** · ES: **SÍGUENOS · JUGADA NUEVA LUN · MIÉ · VIE**
- section_chip_top_left_2 (screen, 30.50–39.00) → EN: **KEY PRINCIPLE** · ES: **PRINCIPIO CLAVE**
- brand_chip_top_left (screen, 30.50–39.00) → EN: **PITCH IQ · 1v1 DEFENDING** · ES: **PITCH IQ · DEFENDER 1v1**

**VO EN:** Close fast, slow down, side-on. Do you dive in or wait? Follow for a new play every Monday, Wednesday and Friday.  
**VO ES:** Cierra rápido, frena, de perfil. ¿Te lanzas o esperas? Síguenos: una jugada nueva cada lunes, miércoles y viernes.  

**Transition:** end.  **Audio/SFX:** 31.0 s soft UI tick per rule line

## Risks per scene

- **S3:** No contact or foul; A2 simply misses and is off balance.
- **S4:** Must end in the exact S2 state.

## Per-shot notes (gaze, motion, sound, cut)

| Shot | Dur | Framing | Gaze starts → ends | What moves | What stays fixed | Sound | Why we cut |
|---|---|---|---|---|---|---|---|
| S1 | 3.5 s | tactical_high, OPEN TIGHT: frame 0-1.2 s close-up on the key duel (players fill ~35-4 | A2 → A2 | nothing (still) | ground mark + lines; whole frame (still) | low stadium ambience bed; short riser 0.3 s | The question is on screen; cut to the setup so the viewer sees what is at stake. |
| S2 | 4.0 s | tactical_high, static | B7 → B7 | nothing (still) | ground mark + lines; whole frame (still) | VO + ambience | The setup is known; cut to option A to show the obstacle. |
| S3 | 7.0 s | tactical_high, static | A2 → A5 | A2, A5, B7 | ground mark + lines; freeze at the end | boot scrape; freeze click + short negative tone | A ends frozen on the error; the open question is 'what if...?', so rewind. |
| S4 | 2.0 s | tactical_high, ease back to the setup framing | B7 → B7 | nothing (still) | ground mark + lines; whole frame (still) | rewind whoosh (original/licensed) | Back on the identical start, so only the variable can explain the difference. |
| S5 | 8.0 s | tactical_high, static | A2 → B7 | A2, A5, B7 | ground mark + lines; freeze at the end | freeze click | B ends frozen on the answer; cut to explain why while the image stays. |
| S6 | 6.0 s | tactical_high, slow 6-degree orbit | A5 → A5 | nothing (still) | ground mark + lines; whole frame (still) | freeze click + ambience ducks -12 dB | The 'why' is answered; cut to the rule. |
| S7 | 8.5 s | tactical_high, static; frozen pitch blurred behind 80% dark overlay | B7 → B7 | nothing (still) | ground mark + lines; whole frame (still) | soft UI tick per rule line | End: rule + follow card. |

Cuts: overlap the last frame of a shot with the first of the next and match the centre and size of the focus (rule 10). In a zoom the focus does not move on screen.
