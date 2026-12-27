# EP045 — The Inverted Full-Back: Why He Steps Inside / El lateral por dentro: por qué se mete al medio · storyboard.md

## Three panels (docs/TECNICA_VISUAL.md)

Designed from panel 3 backwards. Panel 3 must answer panel 1: on the last image the viewer can point at the answer. Juan's script approval covers these panels; no production without it.

- **Drawable answer:** The full-back steps inside next to the holding midfielder; the two pressers can't mark both, so one of them is free to receive.
- **Fixed reference (the ladder):** White ground mark at A2's starting spot (35,90) plus the pitch lines and mowing stripes; anchored to the ground, never moves with a player or the camera, in frame from the setup through the explanation.
- **Single variable:** Only what Right-back (THE INVERTED FULL-BACK) (A2) does changes; camera, scale, start, every other actor's path and speed are identical until +0 s into the play.  
  ES: Solo cambia lo que hace Lateral derecho (EL QUE SE METE) (A2); cámara, escala, inicio y el recorrido y la velocidad de los demás son idénticos hasta +0 s de la jugada.
- **Visible stake (the larva):** the question in the headline stays open until the B freeze.

| Panel | Drawing (positions, direction of movement) | VO EN | VO ES |
|---|---|---|---|
| 1. The question | Start state. A2 (Right-back (THE INVERTED FULL-BACK)) at (35,90); A6 (Holding midfielder) at (36,52); A4 (Centre-back (ON THE BALL)) at (22,40). Headline on screen from frame 0. | A full-back in midfield? He's lost. Or is he? | ¿Un lateral en el medio? Está perdido. ¿O no? |
| 2. The obstacle (same side, same framing) | A, frozen on the error: A2 (Right-back (THE INVERTED FULL-BACK)) at (35,90); A6 (Holding midfielder) at (36,52); A4 (Centre-back (ON THE BALL)) at (22,40). Movement: D10 close → (38,54); D9 close → (37,49); A4 pass ground → (38,54). | He stays wide. The holding midfielder is alone against two, and the pass is cut. | Se queda abierto. El volante está solo contra dos, y le cortan el pase. |
| 3. The proof | B, frozen on the answer: A2 (Right-back (THE INVERTED FULL-BACK)) at (36,64); A6 (Holding midfielder) at (36,52); A4 (Centre-back (ON THE BALL)) at (22,40). Movement: A2 invert → (36,64); D10 stay on A6 → (38,54); D9 press ball → (30,44); A4 pass ground → (36,64). | Now he steps inside next to him. Two against two, they can't mark both, and he's free. | Ahora se mete a su lado. Dos contra dos, no pueden marcar a ambos, y queda libre. |

**Sources:** [Coaches' Voice — Inverted full-backs: football tactics explained](https://learning.coachesvoice.com/cv/inverted-full-backs-guardiola-cancelo-trent-alexander-arnold-lahm-football-tactics/); [Decoding Soccer (Mark Caron) — Inverted fullback training session](https://decoding-soccer.medium.com/inverted-fullback-training-session-391b272b2446)
  
**Simplifications:** Real players or coaches are not named. Inverting leaves the flank to the winger; mentioned in the still. No turnover consequence beyond the freeze.
  
**Hardest shot:** S5 B · Steps inside: the contact frame and the plant foot (no gap between foot and ball, no sliding). See the 4-second rehearsal in `handoff.md`.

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
| A4 | A | Centre-back (ON THE BALL) | Central (CON BALÓN) | 22 | 40 |
| A5 | A | Centre-back | Central | 22 | 62 |
| A6 | A | Holding midfielder | Volante de contención | 36 | 52 |
| A2 | A | Right-back (THE INVERTED FULL-BACK) | Lateral derecho (EL QUE SE METE) | 35 | 90 |
| A7 | A | Right winger | Extremo derecho | 55 | 94 |
| D9 | D | Pressing forward | Delantero que presiona | 40 | 48 |
| D10 | D | Pressing midfielder | Volante que presiona | 42 | 58 |
| D11 | D | Wide midfielder | Volante por fuera | 44 | 84 |

Teams: A = Attacking team (in possession) (#2F6BFF); D = Defending team (#FF7A1A)
Initial state: {"ball_holder": "A4", "ball_position": {"x": 22.6, "y": 40, "z_m": 0.11}, "positions": "players[].initial_position"}

## S1 · Hook: lost? · 00.00–03.50 s

**Camera:** tactical_high, target (34,60), FOV 58°, OPEN TIGHT: frame 0-1.2 s close-up on the key duel (players fill ~35-40% of frame height, ball visible), then pull out to the tactical framing by 2.0 s; then slow push-in 5%.

**Initial state (key actors):** ball holder A4; A2 (35,90); A6 (36,52); A4 (22,40); D9 (40,48); D10 (42,58); ball {'x': 22.6, 'y': 40, 'z_m': 0.11}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 00.20 | highlight | A2 | — | — | 3.3 |  |

**Overlays:**
- hook_headline_xl (screen, 00.00–02.50) → EN: **LOST?
on purpose** · ES: **¿PERDIDO?
a propósito**
- label_chip_question (A2, 00.60–03.50) → EN: **LOST?** · ES: **¿PERDIDO?**
- section_chip_top_left_2 (screen, 00.00–03.50) → EN: **LOST?** · ES: **¿PERDIDO?**
- brand_chip_top_left (screen, 00.00–03.50) → EN: **PITCH IQ · INVERTED FULL-BACK** · ES: **PITCH IQ · LATERAL POR DENTRO**

**VO EN:** A full-back in midfield? He's lost. Or is he?  
**VO ES:** ¿Un lateral en el medio? Está perdido. ¿O no?  

**Transition:** cut.  **Audio/SFX:** 0.0 s low stadium ambience bed; 3.2 s short riser 0.3 s

## S2 · Setup: two pressers · 03.50–07.00 s

**Camera:** tactical_high, target (34,60), FOV 58°, static.

**Initial state (key actors):** ball holder A4; A2 (35,90); A6 (36,52); A4 (22,40); D9 (40,48); D10 (42,58); ball {'x': 22, 'y': 40, 'z_m': 0.11}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 03.80 | highlight | A6 | — | — | 3.0 |  |

**Overlays:**
- count_chip_orange (A6, 03.90–07.00) → EN: **1 v 2** · ES: **1 contra 2**
- fixed_reference_ground_mark ((35,90), 03.50–07.00)
- section_chip_top_left_2 (screen, 03.50–07.00) → EN: **THE SETUP** · ES: **EL PUNTO DE PARTIDA**
- brand_chip_top_left (screen, 03.50–07.00) → EN: **PITCH IQ · INVERTED FULL-BACK** · ES: **PITCH IQ · LATERAL POR DENTRO**

**VO EN:** Building from the back. Two of them press the middle.  
**VO ES:** Salida desde atrás. Dos rivales presionan el medio.  

**Transition:** cut.  **Audio/SFX:** —

## S3 · A · Stays wide · 07.00–14.00 s

**Camera:** tactical_high, target (34,60), FOV 58°, static.

**Initial state (key actors):** ball holder A4; A2 (35,90); A6 (36,52); A4 (22,40); D9 (40,48); D10 (42,58); ball {'x': 22, 'y': 40, 'z_m': 0.11}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 07.60 | close | D10 | — | (42,58) → (38,54) | 0.8 |  |
| 07.60 | close | D9 | — | (40,48) → (37,49) | 0.8 |  |
| 07.80 | pass_ground | A4 | D10 | (22,40) → (38,54) | 0.7 | Cut out by D10. |
| 08.60 | freeze_frame | None | — | — | 5.4 | D10 intercepts. |

**Overlays:**
- count_chip_orange (A6, 07.00–14.00) → EN: **1 v 2** · ES: **1 contra 2**
- red_x_icon_and_ring (D10, 08.60–14.00) → EN: **CUT OUT** · ES: **CORTADO**
- fixed_reference_ground_mark ((35,90), 07.00–14.00)
- section_chip_top_left_2 (screen, 07.00–14.00) → EN: **A · WIDE** · ES: **A · ABIERTO**
- brand_chip_top_left (screen, 07.00–14.00) → EN: **PITCH IQ · INVERTED FULL-BACK** · ES: **PITCH IQ · LATERAL POR DENTRO**

**VO EN:** He stays wide. The holding midfielder is alone against two, and the pass is cut.  
**VO ES:** Se queda abierto. El volante está solo contra dos, y le cortan el pase.  

**Transition:** rewind_effect.  **Audio/SFX:** 7.8 s pass; 8.6 s freeze click + short negative tone

## S4 · Reset: same start · 14.00–16.00 s

**Camera:** tactical_high, target (34,60), FOV 58°, ease back to the setup framing.

**Initial state (key actors):** ball holder D10; A2 (35,90); A6 (36,52); A4 (22,40); D9 (37,49); D10 (38,54); ball {'x': 38, 'y': 54, 'z_m': 0.11}

**Rewind restore:** ends exactly on `restore_state_at_end` (master time 0.0 s).

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 14.00 | rewind | None | — | — | 2.0 | Reverse the previous motion at ~4x with rewind treatment (desaturate 40%, chevrons) and end EXACTLY on restore_state_at_end (state at master time 0.0 s). |

**Overlays:**
- rewind_chevrons_center (screen, 14.00–16.00) → EN: **SAME START** · ES: **MISMO INICIO**
- fixed_reference_ground_mark ((35,90), 14.00–16.00)
- section_chip_top_left_2 (screen, 14.00–16.00) → EN: **RESET** · ES: **MISMO INICIO**
- brand_chip_top_left (screen, 14.00–16.00) → EN: **PITCH IQ · INVERTED FULL-BACK** · ES: **PITCH IQ · LATERAL POR DENTRO**

**VO EN:** Same start.  
**VO ES:** Mismo inicio.  

**Transition:** cut.  **Audio/SFX:** 14.0 s rewind whoosh (original/licensed)

## S5 · B · Steps inside · 16.00–24.00 s

**Camera:** tactical_high, target (34,60), FOV 58°, static.

**Initial state (key actors):** ball holder A4; A2 (35,90); A6 (36,52); A4 (22,40); D9 (40,48); D10 (42,58); ball {'x': 22.6, 'y': 40, 'z_m': 0.11}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 16.00 | invert | A2 | — | (35,90) → (36,64) | 2.2 |  |
| 16.60 | stay_on_A6 | D10 | — | (42,58) → (38,54) | 0.8 |  |
| 16.60 | press_ball | D9 | — | (40,48) → (30,44) | 1.3 |  |
| 18.20 | pass_ground | A4 | A2 | (22,40) → (36,64) | 0.8 |  |
| 19.10 | freeze_frame | None | — | — | 4.9 | A2 receives facing forward. |

**Overlays:**
- count_chip_white (A2, A6, 16.00–24.00) → EN: **2 v 2** · ES: **2 contra 2**
- pass_line_solid_white (A4->A2, 19.10–24.00)
- label_chip_green_check (A2, 19.10–24.00) → EN: **FREE** · ES: **LIBRE**
- fixed_reference_ground_mark ((35,90), 16.00–24.00)
- section_chip_top_left_2 (screen, 16.00–24.00) → EN: **B · INSIDE** · ES: **B · POR DENTRO**
- brand_chip_top_left (screen, 16.00–24.00) → EN: **PITCH IQ · INVERTED FULL-BACK** · ES: **PITCH IQ · LATERAL POR DENTRO**

**VO EN:** Now he steps inside next to him. Two against two, they can't mark both, and he's free.  
**VO ES:** Ahora se mete a su lado. Dos contra dos, no pueden marcar a ambos, y queda libre.  

**Transition:** flash_to_freeze.  **Audio/SFX:** 18.2 s pass; 19.1 s freeze click

## S6 · Why: one more in the middle · 24.00–30.00 s

**Camera:** tactical_high, target (34,60), FOV 58°, slow 6-degree orbit.

**Initial state (key actors):** ball holder None; A2 (36,64); A6 (36,52); A4 (22,40); D9 (30,44); D10 (38,54); ball {'x': 22.0, 'y': 40.0, 'z_m': 0.11}. Freeze of master time 18.2 s.

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 24.20 | highlight | A2 | — | — | 3.0 |  |
| 27.00 | highlight | A7 | — | — | 2.7 |  |

**Overlays:**
- count_chip_white (A2, 24.20–30.00) → EN: **+1 IN THE MIDDLE** · ES: **+1 EN EL MEDIO**
- label_chip_white (A7, 27.00–30.00) → EN: **WIDTH** · ES: **AMPLITUD**
- fixed_reference_ground_mark ((35,90), 24.00–30.00)
- section_chip_top_left_2 (screen, 24.00–30.00) → EN: **WHY** · ES: **POR QUÉ**
- brand_chip_top_left (screen, 24.00–30.00) → EN: **PITCH IQ · INVERTED FULL-BACK** · ES: **PITCH IQ · LATERAL POR DENTRO**

**VO EN:** One more in the middle and they can't mark both. The winger keeps the width.  
**VO ES:** Uno más en el medio y no pueden marcar a ambos. El extremo mantiene la amplitud.  

**Transition:** dark_dissolve_0.4s.  **Audio/SFX:** 24.0 s freeze click + ambience ducks -12 dB

## S7 · Rule card + CTA · 30.00–38.50 s

**Camera:** tactical_high, target (34,60), FOV 58°, static; frozen pitch blurred behind 80% dark overlay.

**Initial state (key actors):** ball holder A2; A2 (36,64); A6 (36,52); A4 (22,40); D9 (30,44); D10 (38,54); ball {'x': 36, 'y': 64, 'z_m': 0.11}. Freeze of master time 24.0 s.

**Overlays:**
- title_card (screen, 30.10–38.50) → EN: **INVERTED FULL-BACK** · ES: **LATERAL POR DENTRO**
- rule_line_1 (screen, 30.50–38.50) → EN: **Step inside next to the six** · ES: **Métete junto al volante**
- rule_line_2 (screen, 31.30–38.50) → EN: **Two v two beats one v two** · ES: **Dos contra dos gana a uno contra dos**
- cta_chip (screen, 32.80–35.00) → EN: **Full-back: wide or inside in build-up?** · ES: **Lateral: ¿abierto o por dentro en la salida?**
- follow_cta_card (screen, 35.00–38.50) → EN: **FOLLOW · NEW PLAY MON · WED · FRI** · ES: **SÍGUENOS · JUGADA NUEVA LUN · MIÉ · VIE**
- section_chip_top_left_2 (screen, 30.00–38.50) → EN: **KEY PRINCIPLE** · ES: **PRINCIPIO CLAVE**
- brand_chip_top_left (screen, 30.00–38.50) → EN: **PITCH IQ · INVERTED FULL-BACK** · ES: **PITCH IQ · LATERAL POR DENTRO**

**VO EN:** Step inside, win the middle. Wide or inside? Follow for a new play every Monday, Wednesday and Friday.  
**VO ES:** Por dentro ganas el medio. ¿Abierto o por dentro? Síguenos: una jugada nueva cada lunes, miércoles y viernes.  

**Transition:** end.  **Audio/SFX:** 30.5 s soft UI tick per rule line

## Risks per scene

- **S4:** Must end in the exact S2 state.

## Per-shot notes (gaze, motion, sound, cut)

| Shot | Dur | Framing | Gaze starts → ends | What moves | What stays fixed | Sound | Why we cut |
|---|---|---|---|---|---|---|---|
| S1 | 3.5 s | tactical_high, OPEN TIGHT: frame 0-1.2 s close-up on the key duel (players fill ~35-4 | A2 → A2 | nothing (still) | ground mark + lines; whole frame (still) | low stadium ambience bed; short riser 0.3 s | The question is on screen; cut to the setup so the viewer sees what is at stake. |
| S2 | 3.5 s | tactical_high, static | A6 → A6 | nothing (still) | ground mark + lines; whole frame (still) | VO + ambience | The setup is known; cut to option A to show the obstacle. |
| S3 | 7.0 s | tactical_high, static | D10 → D10 | A4, D10, D9 | ground mark + lines; freeze at the end | pass; freeze click + short negative tone | A ends frozen on the error; the open question is 'what if...?', so rewind. |
| S4 | 2.0 s | tactical_high, ease back to the setup framing | D10 → D10 | nothing (still) | ground mark + lines; whole frame (still) | rewind whoosh (original/licensed) | Back on the identical start, so only the variable can explain the difference. |
| S5 | 8.0 s | tactical_high, static | A2 → A2 | A2, A4, D10, D9 | ground mark + lines; freeze at the end | pass; freeze click | B ends frozen on the answer; cut to explain why while the image stays. |
| S6 | 6.0 s | tactical_high, slow 6-degree orbit | A2 → A2 | nothing (still) | ground mark + lines; whole frame (still) | freeze click + ambience ducks -12 dB | The 'why' is answered; cut to the rule. |
| S7 | 8.5 s | tactical_high, static; frozen pitch blurred behind 80% dark overlay | A2 → A2 | nothing (still) | ground mark + lines; whole frame (still) | soft UI tick per rule line | End: rule + follow card. |

Cuts: overlap the last frame of a shot with the first of the next and match the centre and size of the focus (rule 10). In a zoom the focus does not move on screen.
