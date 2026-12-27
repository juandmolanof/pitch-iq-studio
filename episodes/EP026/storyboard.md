# EP026 — Lose Your Marker: Fake, Then Go / Suelta a tu marca: amaga y sal · storyboard.md

## Three panels (docs/TECNICA_VISUAL.md)

Designed from panel 3 backwards. Panel 3 must answer panel 1: on the last image the viewer can point at the answer. Juan's script approval covers these panels; no production without it.

- **Drawable answer:** First move away (toward goal), the marker follows; then a sharp change of direction back into the space he left, and receive free.
- **Fixed reference (the ladder):** White ground mark at A10's starting spot (62,48) plus the pitch lines and mowing stripes; anchored to the ground, never moves with a player or the camera, in frame from the setup through the explanation.
- **Single variable:** Only what YOU (marked) (A10) does changes; camera, scale, start, every other actor's path and speed are identical until +0.2 s into the play.  
  ES: Solo cambia lo que hace TÚ (con marca) (A10); cámara, escala, inicio y el recorrido y la velocidad de los demás son idénticos hasta +0.2 s de la jugada.
- **Visible stake (the larva):** the question in the headline stays open until the B freeze.

| Panel | Drawing (positions, direction of movement) | VO EN | VO ES |
|---|---|---|---|
| 1. The question | Start state. A10 (YOU (marked)) at (62,48); B6 (Their midfielder (YOUR MARKER)) at (64.5,49); A4 (Your centre-back (ON THE BALL)) at (35,50). Headline on screen from frame 0. | You're marked tight. So how do you get free? | Te marcan encima. ¿Cómo te sueltas? |
| 2. The obstacle (same side, same framing) | A, frozen on the error: A10 (YOU (marked)) at (52,48); B6 (Their midfielder (YOUR MARKER)) at (54,48.5); A4 (Your centre-back (ON THE BALL)) at (35,50). Movement: A10 come short → (52,48); B6 track → (54,48.5); A4 pass ground → (52,48). | You come straight to the ball. He comes with you, and you receive under pressure. | Vas directo al balón. Él viene contigo, y recibes presionado. |
| 3. The proof | B, frozen on the answer: A10 (YOU (marked)) at (58,50); B6 (Their midfielder (YOUR MARKER)) at (64,49); A4 (Your centre-back (ON THE BALL)) at (35,50). Movement: A10 fake away → (68,44); B6 track → (69,46); A10 dart back short → (58,50); B6 late recover → (64,49). | Now go away first. He follows. Then you dart back into the space he left. | Ahora primero aléjate. Él te sigue. Luego vuelves rápido al espacio que dejó. |

**Sources:** [FIFA Training Centre — Finishing exercise: Feinting and finishing (11-3)](https://www.fifatrainingcentre.com/en/practice/talent-coach-programme/create-and-finish/11finishing-exercise-feinting-and-finishing.php); [FIFA Training Centre — 4v4 small-sided game: Winning your individual battles (3-05-5b)](https://www.fifatrainingcentre.com/en/practice/talent-coach-programme/create-and-finish/4v4-small-sided-game-winning-your-individual-battles.php)
  
**Simplifications:** The FIFA wording (double movements, darting into space to get away from a marker; finding ways to lose the marker) is paraphrased, not quoted as a rule. No result shown after receiving.
  
**Hardest shot:** S5 B · Away, then back: the contact frame and the plant foot (no gap between foot and ball, no sliding). See the 4-second rehearsal in `handoff.md`.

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
| A4 | A | Your centre-back (ON THE BALL) | Tu central (CON BALÓN) | 35 | 50 |
| A10 | A | YOU (marked) | TÚ (con marca) | 62 | 48 |
| A6 | A | Your midfielder | Tu volante | 45 | 30 |
| A9 | A | Your striker | Tu delantero | 80 | 50 |
| A5 | A | Your centre-back | Tu central | 35 | 72 |
| B6 | B | Their midfielder (YOUR MARKER) | Su volante (TU MARCA) | 64.5 | 49 |
| B9 | B | Their forward | Su delantero | 48 | 52 |
| B8 | B | Their midfielder | Su volante | 58 | 30 |
| B4 | B | Their centre-back | Su central | 84 | 46 |
| B5 | B | Their centre-back | Su central | 84 | 62 |

Teams: A = Your team (#2F6BFF); B = Opponent (#FF7A1A)
Initial state: {"ball_holder": "A4", "ball_position": {"x": 35.6, "y": 50, "z_m": 0.11}, "positions": "players[].initial_position"}

## S1 · Hook: marked tight · 00.00–03.50 s

**Camera:** tactical_high, target (56,48), FOV 54°, OPEN TIGHT: frame 0-1.2 s close-up on the key duel (players fill ~35-40% of frame height, ball visible), then pull out to the tactical framing by 2.0 s; then slow push-in 5%.

**Initial state (key actors):** ball holder A4; A10 (62,48); B6 (64.5,49); A4 (35,50); ball {'x': 35.6, 'y': 50, 'z_m': 0.11}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 00.20 | highlight | A10 | — | — | 3.3 |  |

**Overlays:**
- hook_headline_xl (screen, 00.00–02.50) → EN: **MARKED TIGHT?
fake, then go** · ES: **¿TE MARCAN ENCIMA?
amaga y sal**
- player_tag_you (A10, 00.00–03.50) → EN: **YOU** · ES: **TÚ**
- label_chip_orange (B6, 00.60–03.50) → EN: **GLUED TO YOU** · ES: **PEGADO A TI**
- section_chip_top_left_2 (screen, 00.00–03.50) → EN: **GET FREE?** · ES: **¿SOLTARTE?**
- brand_chip_top_left (screen, 00.00–03.50) → EN: **PITCH IQ · 1V1** · ES: **PITCH IQ · 1V1**

**VO EN:** You're marked tight. So how do you get free?  
**VO ES:** Te marcan encima. ¿Cómo te sueltas?  

**Transition:** cut.  **Audio/SFX:** 0.0 s low stadium ambience bed; 3.2 s short riser 0.3 s

## S2 · Setup: man-marked · 03.50–07.50 s

**Camera:** tactical_high, target (56,48), FOV 54°, static.

**Initial state (key actors):** ball holder A4; A10 (62,48); B6 (64.5,49); A4 (35,50); ball {'x': 35, 'y': 50, 'z_m': 0.11}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 03.80 | highlight | B6 | — | — | 3.5 |  |

**Overlays:**
- player_tag_you (A10, 03.50–07.50) → EN: **YOU** · ES: **TÚ**
- tether_line_orange (B6->A10, 04.10–07.50)
- fixed_reference_ground_mark ((62,48), 03.50–07.50)
- section_chip_top_left_2 (screen, 03.50–07.50) → EN: **THE SETUP** · ES: **EL PUNTO DE PARTIDA**
- brand_chip_top_left (screen, 03.50–07.50) → EN: **PITCH IQ · 1V1** · ES: **PITCH IQ · 1V1**

**VO EN:** Your centre-back has it. Your marker is glued to you.  
**VO ES:** Tu central tiene el balón. Tu marca está pegada a ti.  

**Transition:** cut.  **Audio/SFX:** —

## S3 · A · Straight to the ball · 07.50–14.50 s

**Camera:** tactical_high, target (56,48), FOV 54°, static.

**Initial state (key actors):** ball holder A4; A10 (62,48); B6 (64.5,49); A4 (35,50); ball {'x': 35, 'y': 50, 'z_m': 0.11}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 07.70 | come_short | A10 | — | (62,48) → (52,48) | 1.4 |  |
| 07.80 | track | B6 | — | (64.5,49) → (54,48.5) | 1.4 |  |
| 09.10 | pass_ground | A4 | A10 | (35,50) → (52,48) | 0.7 |  |
| 09.90 | freeze_frame | None | — | — | 4.6 | Freeze before contact: B6 on A10's back. |

**Overlays:**
- player_tag_you (A10, 07.50–14.50) → EN: **YOU** · ES: **TÚ**
- pass_line_solid_white (A4->A10, 09.90–14.50)
- red_x_icon_and_ring (A10, 09.90–14.50) → EN: **UNDER PRESSURE** · ES: **PRESIONADO**
- fixed_reference_ground_mark ((62,48), 07.50–14.50)
- section_chip_top_left_2 (screen, 07.50–14.50) → EN: **A · STRAIGHT** · ES: **A · DIRECTO**
- brand_chip_top_left (screen, 07.50–14.50) → EN: **PITCH IQ · 1V1** · ES: **PITCH IQ · 1V1**

**VO EN:** You come straight to the ball. He comes with you, and you receive under pressure.  
**VO ES:** Vas directo al balón. Él viene contigo, y recibes presionado.  

**Transition:** rewind_effect.  **Audio/SFX:** 9.1 s pass; 9.9 s freeze click + short negative tone

## S4 · Reset: same start · 14.50–16.50 s

**Camera:** tactical_high, target (56,48), FOV 54°, ease back to the setup framing.

**Initial state (key actors):** ball holder A10; A10 (52,48); B6 (54,48.5); A4 (35,50); ball {'x': 52, 'y': 48, 'z_m': 0.11}

**Rewind restore:** ends exactly on `restore_state_at_end` (master time 0.0 s).

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 14.50 | rewind | None | — | — | 2.0 | Reverse the previous motion at ~4x with rewind treatment (desaturate 40%, chevrons) and end EXACTLY on restore_state_at_end (state at master time 0.0 s). |

**Overlays:**
- rewind_chevrons_center (screen, 14.50–16.50) → EN: **SAME START** · ES: **MISMO INICIO**
- fixed_reference_ground_mark ((62,48), 14.50–16.50)
- section_chip_top_left_2 (screen, 14.50–16.50) → EN: **RESET** · ES: **MISMO INICIO**
- brand_chip_top_left (screen, 14.50–16.50) → EN: **PITCH IQ · 1V1** · ES: **PITCH IQ · 1V1**

**VO EN:** Same start.  
**VO ES:** Mismo inicio.  

**Transition:** cut.  **Audio/SFX:** 14.5 s rewind whoosh (original/licensed)

## S5 · B · Away, then back · 16.50–24.50 s

**Camera:** tactical_high, target (56,48), FOV 54°, static.

**Initial state (key actors):** ball holder A4; A10 (62,48); B6 (64.5,49); A4 (35,50); ball {'x': 35.6, 'y': 50, 'z_m': 0.11}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 16.70 | fake_away | A10 | — | (62,48) → (68,44) | 0.8 |  |
| 16.90 | track | B6 | — | (64.5,49) → (69,46) | 0.9 |  |
| 17.50 | dart_back_short | A10 | — | (68,44) → (58,50) | 1.3 |  |
| 17.90 | late_recover | B6 | — | (69,46) → (64,49) | 1.2 |  |
| 18.40 | pass_ground | A4 | A10 | (35,50) → (58,50) | 0.8 |  |
| 19.30 | freeze_frame | None | — | — | 5.2 | Freeze: A10 receives with a clear gap to B6. |

**Overlays:**
- player_tag_you (A10, 16.50–24.50) → EN: **YOU** · ES: **TÚ**
- run_trail_v_shape_blue (A10 path, 19.30–24.50)
- pass_line_solid_white (A4->A10, 19.30–24.50)
- label_chip_green_check (A10, 19.30–24.50) → EN: **FREE** · ES: **LIBRE**
- fixed_reference_ground_mark ((62,48), 16.50–24.50)
- section_chip_top_left_2 (screen, 16.50–24.50) → EN: **B · FAKE, THEN GO** · ES: **B · AMAGA Y SAL**
- brand_chip_top_left (screen, 16.50–24.50) → EN: **PITCH IQ · 1V1** · ES: **PITCH IQ · 1V1**

**VO EN:** Now go away first. He follows. Then you dart back into the space he left.  
**VO ES:** Ahora primero aléjate. Él te sigue. Luego vuelves rápido al espacio que dejó.  

**Transition:** flash_to_freeze.  **Audio/SFX:** 17.5 s sneaker cut; 18.4 s pass; 19.3 s freeze click

## S6 · Why: he reacts to move one · 24.50–30.50 s

**Camera:** tactical_high, target (56,48), FOV 54°, slow 6-degree orbit.

**Initial state (key actors):** ball holder A10; A10 (58,50); B6 (64,49); A4 (35,50); ball {'x': 58, 'y': 50, 'z_m': 0.11}. Freeze of master time 19.2 s.

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 24.70 | highlight | B6 | — | — | 5.5 |  |

**Overlays:**
- player_tag_you (A10, 24.50–30.50) → EN: **YOU** · ES: **TÚ**
- distance_bar_green (A10->B6, 24.90–30.50) → EN: **YOUR SPACE** · ES: **TU ESPACIO**
- source_chip_small (screen, 26.10–30.50) → EN: **FIFA Training Centre** · ES: **FIFA Training Centre**
- fixed_reference_ground_mark ((62,48), 24.50–30.50)
- section_chip_top_left_2 (screen, 24.50–30.50) → EN: **WHY** · ES: **POR QUÉ**
- brand_chip_top_left (screen, 24.50–30.50) → EN: **PITCH IQ · 1V1** · ES: **PITCH IQ · 1V1**

**VO EN:** He reacts to your first move. The second move is yours, and you're free.  
**VO ES:** Él reacciona a tu primer movimiento. El segundo es tuyo, y quedas libre.  

**Transition:** dark_dissolve_0.4s.  **Audio/SFX:** 24.5 s freeze click + ambience ducks -12 dB

## S7 · Rule card + CTA · 30.50–39.00 s

**Camera:** tactical_high, target (56,48), FOV 54°, static; frozen pitch blurred behind 80% dark overlay.

**Initial state (key actors):** ball holder A10; A10 (58,50); B6 (64,49); A4 (35,50); ball {'x': 58, 'y': 50, 'z_m': 0.11}. Freeze of master time 24.5 s.

**Overlays:**
- title_card (screen, 30.60–39.00) → EN: **FAKE, THEN GO** · ES: **AMAGA Y SAL**
- rule_line_1 (screen, 31.00–39.00) → EN: **Take him away first** · ES: **Primero llévatelo lejos**
- rule_line_2 (screen, 31.80–39.00) → EN: **Then dart into the space** · ES: **Luego entra al espacio**
- cta_chip (screen, 33.30–35.50) → EN: **How do you lose your marker?** · ES: **¿Cómo sueltas a tu marca?**
- follow_cta_card (screen, 35.50–39.00) → EN: **FOLLOW · NEW PLAY MON · WED · FRI** · ES: **SÍGUENOS · JUGADA NUEVA LUN · MIÉ · VIE**
- section_chip_top_left_2 (screen, 30.50–39.00) → EN: **KEY PRINCIPLE** · ES: **PRINCIPIO CLAVE**
- brand_chip_top_left (screen, 30.50–39.00) → EN: **PITCH IQ · 1V1** · ES: **PITCH IQ · 1V1**

**VO EN:** Fake, then go. How do you lose your marker? Follow for a new play every Monday, Wednesday and Friday.  
**VO ES:** Amaga y sal. ¿Cómo sueltas a tu marca? Síguenos: una jugada nueva cada lunes, miércoles y viernes.  

**Transition:** end.  **Audio/SFX:** 31.0 s soft UI tick per rule line

## Risks per scene

- **S4:** Must end in the exact S2 state.

## Per-shot notes (gaze, motion, sound, cut)

| Shot | Dur | Framing | Gaze starts → ends | What moves | What stays fixed | Sound | Why we cut |
|---|---|---|---|---|---|---|---|
| S1 | 3.5 s | tactical_high, OPEN TIGHT: frame 0-1.2 s close-up on the key duel (players fill ~35-4 | A10 → A10 | nothing (still) | ground mark + lines; whole frame (still) | low stadium ambience bed; short riser 0.3 s | The question is on screen; cut to the setup so the viewer sees what is at stake. |
| S2 | 4.0 s | tactical_high, static | B6 → B6 | nothing (still) | ground mark + lines; whole frame (still) | VO + ambience | The setup is known; cut to option A to show the obstacle. |
| S3 | 7.0 s | tactical_high, static | A10 → A10 | A10, A4, B6 | ground mark + lines; freeze at the end | pass; freeze click + short negative tone | A ends frozen on the error; the open question is 'what if...?', so rewind. |
| S4 | 2.0 s | tactical_high, ease back to the setup framing | A10 → A10 | nothing (still) | ground mark + lines; whole frame (still) | rewind whoosh (original/licensed) | Back on the identical start, so only the variable can explain the difference. |
| S5 | 8.0 s | tactical_high, static | A10 → A10 | A10, A4, B6 | ground mark + lines; freeze at the end | sneaker cut; pass; freeze click | B ends frozen on the answer; cut to explain why while the image stays. |
| S6 | 6.0 s | tactical_high, slow 6-degree orbit | B6 → B6 | nothing (still) | ground mark + lines; whole frame (still) | freeze click + ambience ducks -12 dB | The 'why' is answered; cut to the rule. |
| S7 | 8.5 s | tactical_high, static; frozen pitch blurred behind 80% dark overlay | A10 → A10 | nothing (still) | ground mark + lines; whole frame (still) | soft UI tick per rule line | End: rule + follow card. |

Cuts: overlap the last frame of a shot with the first of the next and match the centre and size of the focus (rule 10). In a zoom the focus does not move on screen.
