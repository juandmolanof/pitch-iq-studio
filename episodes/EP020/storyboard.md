# EP020 — Tight or Loose? Read It Before You Receive / ¿Encima o lejos? Léelo antes de recibir · storyboard.md

## Three panels (docs/TECNICA_VISUAL.md)

Designed from panel 3 backwards. Panel 3 must answer panel 1: on the last image the viewer can point at the answer. Juan's script approval covers these panels; no production without it.

- **Drawable answer:** Check the shoulder before the pass. Loose defender: first touch forward with the front foot, turn and face him 1v1.
- **Fixed reference (the ladder):** White ground mark where you receive (70,48) plus the mowing stripes; anchored to the ground, in frame from the setup through the explanation.
- **Single variable:** Only whether you check your shoulder before the pass, and so your first touch; the pass, the camera and the defender's run are identical until your touch.  
  ES: Solo cambia si miras por encima del hombro antes del pase, y por eso tu primer toque; el pase, la cámara y la carrera del defensor son idénticos hasta tu toque.
- **Visible stake (the larva):** the question in the headline stays open until the B freeze.

| Panel | Drawing (positions, direction of movement) | VO EN | VO ES |
|---|---|---|---|
| 1. The question | Start state. A10 (YOU (receiving)) at (70,48); B4 (Their centre-back (ON YOU)) at (77,50); A6 (Your midfielder (PASSER)) at (55,40). Headline on screen from frame 0. | Your back to goal. Do you turn, or play it back? | De espaldas al arco. ¿Te giras o la devuelves? |
| 2. The obstacle (same side, same framing) | A, frozen on the error: A10 (YOU (receiving)) at (70,48); B4 (Their centre-back (ON YOU)) at (72.5,49); A6 (Your midfielder (PASSER)) at (55,40). Movement: B4 close down → (75,49.5); A6 pass ground → (70,48); B4 close down → (72.5,49); A10 pass ground → (55,40). | Back to goal, you wait. He closes you down, and you play it back. | De espaldas, esperas. Te cierra, y la tienes que devolver. |
| 3. The proof | B, frozen on the answer: A10 (YOU (receiving)) at (74,46); B4 (Their centre-back (ON YOU)) at (76,47.5); A6 (Your midfielder (PASSER)) at (55,40). Movement: B4 close down → (75,49.5); A6 pass ground → (70,48); A10 open first touch turn → (74,46); B4 react jockey → (76,47.5). | Now you check first. He's loose, so your first touch goes forward: you turn and face him. | Ahora miras antes. Está lejos, así que tu primer toque va adelante: te giras y lo encaras. |

**Sources:** [FIFA Training Centre — 1v1 finishing: Beating the defender and scoring (3-05-6)](https://www.fifatrainingcentre.com/en/practice/talent-coach-programme/create-and-finish/1v1-finishing-beating-the-defender-and-score.php); [FIFA Training Centre — Finishing exercise: Feinting and finishing (11-3)](https://www.fifatrainingcentre.com/en/practice/talent-coach-programme/create-and-finish/11finishing-exercise-feinting-and-finishing.php)
  
**Simplifications:** FIFA coaching point quoted as written (defender not tight → positive first touch with the front foot instead of receiving on the safe side with the back to goal). No distance in metres is claimed as a rule.
  
**Hardest shot:** S5 B · Loose: touch forward: the contact frame and the plant foot (no gap between foot and ball, no sliding). See the 4-second rehearsal in `handoff.md`.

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
| A6 | A | Your midfielder (PASSER) | Tu volante (PASADOR) | 55 | 40 |
| A10 | A | YOU (receiving) | TÚ (recibes) | 70 | 48 |
| A9 | A | Your striker | Tu delantero | 86 | 40 |
| A7 | A | Your winger | Tu extremo | 72 | 88 |
| A4 | A | Your centre-back | Tu central | 38 | 45 |
| B4 | B | Their centre-back (ON YOU) | Su central (SOBRE TI) | 77 | 50 |
| B5 | B | Their centre-back | Su central | 88 | 36 |
| B6 | B | Their midfielder | Su volante | 62 | 58 |
| B8 | B | Their midfielder | Su volante | 60 | 30 |
| B2 | B | Their full-back | Su lateral | 82 | 80 |

Teams: A = Your team (#2F6BFF); B = Opponent (#FF7A1A)
Initial state: {"ball_holder": "A6", "ball_position": {"x": 55.6, "y": 40, "z_m": 0.11}, "positions": "players[].initial_position"}

## S1 · Hook: turn or play back · 00.00–03.50 s

**Camera:** tactical_high, target (70,48), FOV 50°, OPEN TIGHT: frame 0-1.2 s close-up on the key duel (players fill ~35-40% of frame height, ball visible), then pull out to the tactical framing by 2.0 s; then slow push-in 5%.

**Initial state (key actors):** ball holder A6; A10 (70,48); B4 (77,50); A6 (55,40); ball {'x': 55.6, 'y': 40, 'z_m': 0.11}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 00.20 | highlight | A10 | — | — | 3.3 |  |

**Overlays:**
- hook_headline_xl (screen, 00.00–02.50) → EN: **TIGHT OR LOOSE?
read it first** · ES: **¿ENCIMA O LEJOS?
léelo antes**
- player_tag_you (A10, 00.00–03.50) → EN: **YOU** · ES: **TÚ**
- label_chip_question (B4, 00.60–03.50) → EN: **TIGHT OR LOOSE?** · ES: **¿ENCIMA O LEJOS?**
- section_chip_top_left_2 (screen, 00.00–03.50) → EN: **TURN?** · ES: **¿GIRAR?**
- brand_chip_top_left (screen, 00.00–03.50) → EN: **PITCH IQ · 1V1** · ES: **PITCH IQ · 1V1**

**VO EN:** Your back to goal. Do you turn, or play it back?  
**VO ES:** De espaldas al arco. ¿Te giras o la devuelves?  

**Transition:** cut.  **Audio/SFX:** 0.0 s low stadium ambience bed; 3.2 s short riser 0.3 s

## S2 · Setup: check first · 03.50–07.50 s

**Camera:** tactical_high, target (70,48), FOV 50°, static.

**Initial state (key actors):** ball holder A6; A10 (70,48); B4 (77,50); A6 (55,40); ball {'x': 55, 'y': 40, 'z_m': 0.11}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 03.90 | scan_head_turn | A10 | — | — | 0.5 | Shoulder check toward B4. |

**Overlays:**
- player_tag_you (A10, 03.50–07.50) → EN: **YOU** · ES: **TÚ**
- distance_bar_neutral (A10->B4, 04.30–07.50)
- fixed_reference_ground_mark ((70,48), 03.50–07.50)
- section_chip_top_left_2 (screen, 03.50–07.50) → EN: **THE SETUP** · ES: **EL PUNTO DE PARTIDA**
- brand_chip_top_left (screen, 03.50–07.50) → EN: **PITCH IQ · 1V1** · ES: **PITCH IQ · 1V1**

**VO EN:** Before the pass, check your shoulder: how close is he?  
**VO ES:** Antes del pase, mira por encima del hombro: ¿qué tan cerca está?  

**Transition:** cut.  **Audio/SFX:** —

## S3 · A · Back to goal by habit · 07.50–14.50 s

**Camera:** tactical_high, target (70,48), FOV 50°, static.

**Initial state (key actors):** ball holder A6; A10 (70,48); B4 (77,50); A6 (55,40); ball {'x': 55, 'y': 40, 'z_m': 0.11}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 07.80 | close_down | B4 | — | (77,50) → (75,49.5) | 0.8 |  |
| 07.80 | pass_ground | A6 | A10 | (55,40) → (70,48) | 0.8 | A10 receives facing his own goal. |
| 08.60 | close_down | B4 | — | (75,49.5) → (72.5,49) | 0.6 | Keeps closing: you waited. |
| 09.50 | pass_ground | A10 | A6 | (70,48) → (55,40) | 0.8 | Safe pass back. |
| 10.40 | freeze_frame | None | — | — | 4.1 | Freeze: ball back with A6, nobody beaten. |

**Overlays:**
- player_tag_you (A10, 07.50–14.50) → EN: **YOU** · ES: **TÚ**
- pass_line_solid_white (A6->A10, 10.40–14.50)
- pass_line_back_red (A10->A6, 10.40–14.50)
- red_x_icon_and_ring (A10, 10.40–14.50) → EN: **PLAYED BACK** · ES: **DEVUELTA**
- fixed_reference_ground_mark ((70,48), 07.50–14.50)
- section_chip_top_left_2 (screen, 07.50–14.50) → EN: **A · BY HABIT** · ES: **A · POR COSTUMBRE**
- brand_chip_top_left (screen, 07.50–14.50) → EN: **PITCH IQ · 1V1** · ES: **PITCH IQ · 1V1**

**VO EN:** Back to goal, you wait. He closes you down, and you play it back.  
**VO ES:** De espaldas, esperas. Te cierra, y la tienes que devolver.  

**Transition:** rewind_effect.  **Audio/SFX:** 7.8 s pass; 9.5 s pass; 10.4 s freeze click + short negative tone

## S4 · Reset: same start · 14.50–16.50 s

**Camera:** tactical_high, target (70,48), FOV 50°, ease back to the setup framing.

**Initial state (key actors):** ball holder A6; A10 (70,48); B4 (72.5,49); A6 (55,40); ball {'x': 55, 'y': 40, 'z_m': 0.11}

**Rewind restore:** ends exactly on `restore_state_at_end` (master time 0.0 s).

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 14.50 | rewind | None | — | — | 2.0 | Reverse the previous motion at ~4x with rewind treatment (desaturate 40%, chevrons) and end EXACTLY on restore_state_at_end (state at master time 0.0 s). |

**Overlays:**
- rewind_chevrons_center (screen, 14.50–16.50) → EN: **SAME START** · ES: **MISMO INICIO**
- fixed_reference_ground_mark ((70,48), 14.50–16.50)
- section_chip_top_left_2 (screen, 14.50–16.50) → EN: **RESET** · ES: **MISMO INICIO**
- brand_chip_top_left (screen, 14.50–16.50) → EN: **PITCH IQ · 1V1** · ES: **PITCH IQ · 1V1**

**VO EN:** Same start.  
**VO ES:** Mismo inicio.  

**Transition:** cut.  **Audio/SFX:** 14.5 s rewind whoosh (original/licensed)

## S5 · B · Loose: touch forward · 16.50–24.50 s

**Camera:** tactical_high, target (70,48), FOV 50°, static.

**Initial state (key actors):** ball holder A6; A10 (70,48); B4 (77,50); A6 (55,40); ball {'x': 55.6, 'y': 40, 'z_m': 0.11}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 16.50 | scan_head_turn | A10 | — | — | 0.4 | Shoulder check before the pass. |
| 16.80 | close_down | B4 | — | (77,50) → (75,49.5) | 0.8 | Same run as in A until your touch. |
| 16.80 | pass_ground | A6 | A10 | (55,40) → (70,48) | 0.8 |  |
| 17.60 | open_first_touch_turn | A10 | — | (70,48) → (74,46) | 0.8 | Front-foot touch forward, body opens to face B4. |
| 17.60 | react_jockey | B4 | — | (75,49.5) → (76,47.5) | 0.6 |  |
| 18.50 | freeze_frame | None | — | — | 6.0 | Freeze: A10 facing B4 with the ball, space to attack. |

**Overlays:**
- player_tag_you (A10, 16.50–24.50) → EN: **YOU** · ES: **TÚ**
- distance_bar_green (A10->B4, 16.50–17.50) → EN: **LOOSE** · ES: **LEJOS**
- pass_line_solid_white (A6->A10, 18.50–24.50)
- label_chip_green_check (A10, 18.50–24.50) → EN: **FACE HIM** · ES: **ENCÁRALO**
- fixed_reference_ground_mark ((70,48), 16.50–24.50)
- section_chip_top_left_2 (screen, 16.50–24.50) → EN: **B · TURN** · ES: **B · GÍRATE**
- brand_chip_top_left (screen, 16.50–24.50) → EN: **PITCH IQ · 1V1** · ES: **PITCH IQ · 1V1**

**VO EN:** Now you check first. He's loose, so your first touch goes forward: you turn and face him.  
**VO ES:** Ahora miras antes. Está lejos, así que tu primer toque va adelante: te giras y lo encaras.  

**Transition:** flash_to_freeze.  **Audio/SFX:** 16.8 s pass; 17.6 s soft first touch; 18.5 s freeze click

## S6 · Why: read it first · 24.50–30.50 s

**Camera:** tactical_high, target (70,48), FOV 50°, slow 6-degree orbit.

**Initial state (key actors):** ball holder A10; A10 (74.0,46.0); B4 (76,47.5); A6 (55,40); ball {'x': 74.0, 'y': 46.0, 'z_m': 0.11}. Freeze of master time 18.4 s.

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 24.70 | highlight | A10 | — | — | 5.5 |  |

**Overlays:**
- player_tag_you (A10, 24.50–30.50) → EN: **YOU** · ES: **TÚ**
- split_card_two_cases (screen, 24.90–30.50) → EN: **TIGHT → PROTECT | LOOSE → TURN** · ES: **ENCIMA → PROTEGE | LEJOS → GÍRATE**
- source_chip_small (screen, 26.10–30.50) → EN: **FIFA Training Centre** · ES: **FIFA Training Centre**
- fixed_reference_ground_mark ((70,48), 24.50–30.50)
- section_chip_top_left_2 (screen, 24.50–30.50) → EN: **WHY** · ES: **POR QUÉ**
- brand_chip_top_left (screen, 24.50–30.50) → EN: **PITCH IQ · 1V1** · ES: **PITCH IQ · 1V1**

**VO EN:** If he's tight, protect it on the safe side. If he's loose, turn and attack him.  
**VO ES:** Si está encima, protégela del lado seguro. Si está lejos, gírate y encáralo.  

**Transition:** dark_dissolve_0.4s.  **Audio/SFX:** 24.5 s freeze click + ambience ducks -12 dB

## S7 · Rule card + CTA · 30.50–39.00 s

**Camera:** tactical_high, target (70,48), FOV 50°, static; frozen pitch blurred behind 80% dark overlay.

**Initial state (key actors):** ball holder A10; A10 (74,46); B4 (76,47.5); A6 (55,40); ball {'x': 74, 'y': 46, 'z_m': 0.11}. Freeze of master time 24.5 s.

**Overlays:**
- title_card (screen, 30.60–39.00) → EN: **TIGHT OR LOOSE?** · ES: **¿ENCIMA O LEJOS?**
- rule_line_1 (screen, 31.00–39.00) → EN: **Tight: protect on the safe side** · ES: **Encima: protégela del lado seguro**
- rule_line_2 (screen, 31.80–39.00) → EN: **Loose: first touch forward** · ES: **Lejos: primer toque adelante**
- cta_chip (screen, 33.30–35.50) → EN: **Do you turn or play it back?** · ES: **¿Te giras o la devuelves?**
- follow_cta_card (screen, 35.50–39.00) → EN: **FOLLOW · NEW PLAY MON · WED · FRI** · ES: **SÍGUENOS · JUGADA NUEVA LUN · MIÉ · VIE**
- section_chip_top_left_2 (screen, 30.50–39.00) → EN: **KEY PRINCIPLE** · ES: **PRINCIPIO CLAVE**
- brand_chip_top_left (screen, 30.50–39.00) → EN: **PITCH IQ · 1V1** · ES: **PITCH IQ · 1V1**

**VO EN:** Read him before the ball arrives. Do you turn or play it back? Follow for a new play every Monday, Wednesday and Friday.  
**VO ES:** Léelo antes de que llegue el balón. ¿Te giras o la devuelves? Síguenos: una jugada nueva cada lunes, miércoles y viernes.  

**Transition:** end.  **Audio/SFX:** 31.0 s soft UI tick per rule line

## Risks per scene

- **S4:** Must end in the exact S2 state.

## Per-shot notes (gaze, motion, sound, cut)

| Shot | Dur | Framing | Gaze starts → ends | What moves | What stays fixed | Sound | Why we cut |
|---|---|---|---|---|---|---|---|
| S1 | 3.5 s | tactical_high, OPEN TIGHT: frame 0-1.2 s close-up on the key duel (players fill ~35-4 | A10 → A10 | nothing (still) | ground mark + lines; whole frame (still) | low stadium ambience bed; short riser 0.3 s | The question is on screen; cut to the setup so the viewer sees what is at stake. |
| S2 | 4.0 s | tactical_high, static | A10 → A10 | nothing (still) | ground mark + lines; whole frame (still) | VO + ambience | The setup is known; cut to option A to show the obstacle. |
| S3 | 7.0 s | tactical_high, static | B4 → A6 | A10, A6, B4 | ground mark + lines; freeze at the end | pass; pass; freeze click + short negative tone | A ends frozen on the error; the open question is 'what if...?', so rewind. |
| S4 | 2.0 s | tactical_high, ease back to the setup framing | A6 → A6 | nothing (still) | ground mark + lines; whole frame (still) | rewind whoosh (original/licensed) | Back on the identical start, so only the variable can explain the difference. |
| S5 | 8.0 s | tactical_high, static | A10 → B4 | A10, A6, B4 | ground mark + lines; freeze at the end | pass; soft first touch; freeze click | B ends frozen on the answer; cut to explain why while the image stays. |
| S6 | 6.0 s | tactical_high, slow 6-degree orbit | A10 → A10 | nothing (still) | ground mark + lines; whole frame (still) | freeze click + ambience ducks -12 dB | The 'why' is answered; cut to the rule. |
| S7 | 8.5 s | tactical_high, static; frozen pitch blurred behind 80% dark overlay | A10 → A10 | nothing (still) | ground mark + lines; whole frame (still) | soft UI tick per rule line | End: rule + follow card. |

Cuts: overlap the last frame of a shot with the first of the next and match the centre and size of the focus (rule 10). In a zoom the focus does not move on screen.
