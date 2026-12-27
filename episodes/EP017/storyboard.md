# EP017 — Tennis: Stop Running Back to the Centre · storyboard.md

## Three panels (docs/TECNICA_VISUAL.md)

Designed from panel 3 backwards. Panel 3 must answer panel 1: on the last image the viewer can point at the answer. Juan's script approval covers these panels; no production without it.

- **Drawable answer:** He recovers to the bisector of the opponent's angles, a step short of the centre on the side he hit to, and both shots are within reach.
- **Fixed reference (the ladder):** White ground mark at PA's starting spot (10,66) plus the court/field lines; anchored to the ground, never moves with a player or the camera, in frame from the setup through the explanation.
- **Single variable:** Only what Our player (PA) does changes; camera, scale, start, every other actor's path and speed are identical until +0.5 s into the play.
- **Visible stake (the larva):** the question in the headline stays open until the B freeze.

| Panel | Drawing (positions, direction of movement) | VO EN |
|---|---|---|
| 1. The question | Start state. PA (Our player) at (10,66); PB (Opponent) at (90,50). Headline on screen from frame 0. | You ran back to the middle. And still got passed. |
| 2. The obstacle (same side, same framing) | A, frozen on the error: PA (Our player) at (12,28); PB (Opponent) at (88,30). Movement: PB move to ball → (88,30); PA groundstroke → (86,30); PA recover → (10,50); PB passing shot → (16,25). | You run back to the centre mark. He goes down the line, and you're stretched. |
| 3. The proof | B, frozen on the answer: PA (Our player) at (12,28); PB (Opponent) at (88,30). Movement: PB move to ball → (88,30); PA groundstroke → (86,30); PA recover → (10,42); PB passing shot → (16,25). | Now you stop a step short, in the middle of his angles. Same shot, and it's in reach. |

**Sources:** [YouTube — Singles positioning: how to bisect angles on the tennis court](https://www.youtube.com/watch?v=8vdXddmZxUE); [Instagram reel — Stop running to center! Recovery angle bisector](https://www.instagram.com/reel/Dg1E6cTihRI/)
  
**Simplifications:** Geometry is illustrative; no point outcome or statistics shown.
  
**Hardest shot:** S5 B · The bisector: the contact frame and the plant foot (no gap between foot and ball, no sliding). See the 4-second rehearsal in `handoff.md`.

One master timeline (EN only). Source of truth: `production.json` (this file is generated from it).

**Coordinates:** normalized 0-100; units: normalized 0-100 over a window around a full tennis court; x: 0 = 3.5 m behind player A's baseline, 100 = 3.5 m behind player B's baseline. A's baseline x 11.37, net x 50, B's baseline x 88.63; service lines x 32.6 / 67.4; y: 0 = 2 m outside A's left doubles sideline, 100 = 2 m outside the right one (as seen by A). Singles sidelines y 22.5 / 77.5, centre line y 50; court: singles 23.77 x 8.23 m (ITF)

```json
{
 "units": "normalized 0-100 over a window around a full tennis court",
 "x": "0 = 3.5 m behind player A's baseline, 100 = 3.5 m behind player B's baseline. A's baseline x 11.37, net x 50, B's baseline x 88.63; service lines x 32.6 / 67.4",
 "y": "0 = 2 m outside A's left doubles sideline, 100 = 2 m outside the right one (as seen by A). Singles sidelines y 22.5 / 77.5, centre line y 50",
 "size_m": {
  "x": 30.77,
  "y": 14.97
 },
 "court": "singles 23.77 x 8.23 m (ITF)"
}
```

## Teams and actors (initial position)

| ID | Team | ROLE EN | x | y |
|---|---|---|---|---|
| PA | PA | Our player | 10 | 66 |
| PB | PB | Opponent | 90 | 50 |

Teams: PA = Player A / our side (blue) (#2F6BFF); PB = Player B / opponent (orange) (#FF7A1A)
Initial state: {"ball_holder": "PA", "ball_position": {"x": 10.5, "y": 66, "z_m": 1.0}, "positions": "players[].initial_position"}

## S1 · Hook: still passed · 00.00–03.50 s

**Camera:** behind_baseline_high, target (50,50), FOV 50°, OPEN TIGHT: frame 0-1.2 s close-up on the key duel (players fill ~35-40% of frame height, ball visible), then pull out to the tactical framing by 2.0 s; then slow push-in 5%.

**Initial state (key actors):** ball holder PA; PA (10,66); PB (90,50); ball {'x': 10.5, 'y': 66, 'z_m': 1.0}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 00.20 | highlight | PA | — | — | 3.3 |  |

**Overlays:**
- hook_headline_xl (screen, 00.00–02.50) → EN: **BACK TO THE MIDDLE?
not quite**
- label_chip_question (PA, 00.60–03.50) → EN: **THE MIDDLE?**
- section_chip_top_left_2 (screen, 00.00–03.50) → EN: **WHY?**
- brand_chip_top_left (screen, 00.00–03.50) → EN: **SPORT IQ · RECOVERY**

**VO EN:** You ran back to the middle. And still got passed.  

**Transition:** cut.  **Audio/SFX:** 0.0 s court ambience; 3.2 s short riser 0.3 s

## S2 · Setup: his two shots · 03.50–07.00 s

**Camera:** behind_baseline_high, target (50,50), FOV 50°, static.

**Initial state (key actors):** ball holder PA; PA (10,66); PB (90,50); ball {'x': 10, 'y': 66, 'z_m': 1.0}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 03.80 | highlight | PB | — | — | 3.0 |  |

**Overlays:**
- two_lines_white (from (86,30), 03.80–07.00) → EN: **LINE · CROSS**
- fixed_reference_ground_mark ((10,66), 03.50–07.00)
- section_chip_top_left_2 (screen, 03.50–07.00) → EN: **THE SETUP**
- brand_chip_top_left (screen, 03.50–07.00) → EN: **SPORT IQ · RECOVERY**

**VO EN:** You hit cross-court. Now he has two shots: line or cross.  

**Transition:** cut.  **Audio/SFX:** —

## S3 · A · Back to the centre · 07.00–14.00 s

**Camera:** behind_baseline_high, target (50,50), FOV 50°, static.

**Initial state (key actors):** ball holder PA; PA (10,66); PB (90,50); ball {'x': 10, 'y': 66, 'z_m': 1.0}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 07.20 | move_to_ball | PB | — | (90,50) → (88,30) | 1.0 |  |
| 07.30 | groundstroke | PA | — | (10,66) → (86,30) | 0.9 |  |
| 07.50 | recover | PA | — | (10,66) → (10,50) | 0.9 |  |
| 08.30 | passing_shot | PB | — | (86,30) → (16,25) | 0.9 |  |
| 08.50 | chase | PA | — | (10,50) → (12,28) | 0.7 |  |
| 09.20 | freeze_frame | None | — | — | 4.8 | PA stretched, ball passing. |

**Overlays:**
- target_zone_white ((10,50), 07.50–08.40) → EN: **CENTRE**
- red_x_icon_and_ring (PA, 09.20–14.00) → EN: **STRETCHED**
- fixed_reference_ground_mark ((10,66), 07.00–14.00)
- section_chip_top_left_2 (screen, 07.00–14.00) → EN: **A · CENTRE**
- brand_chip_top_left (screen, 07.00–14.00) → EN: **SPORT IQ · RECOVERY**

**VO EN:** You run back to the centre mark. He goes down the line, and you're stretched.  

**Transition:** rewind_effect.  **Audio/SFX:** 7.3 s racquet hit; 8.3 s racquet hit; 9.2 s freeze click + short negative tone

## S4 · Reset: same start · 14.00–16.00 s

**Camera:** behind_baseline_high, target (50,50), FOV 50°, ease back to the setup framing.

**Initial state (key actors):** ball holder None; PA (12,28); PB (88,30); ball {'x': 16, 'y': 25, 'z_m': 0.11}

**Rewind restore:** ends exactly on `restore_state_at_end` (master time 0.0 s).

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 14.00 | rewind | None | — | — | 2.0 | Reverse the previous motion at ~4x with rewind treatment (desaturate 40%, chevrons) and end EXACTLY on restore_state_at_end (state at master time 0.0 s). |

**Overlays:**
- rewind_chevrons_center (screen, 14.00–16.00) → EN: **SAME START**
- fixed_reference_ground_mark ((10,66), 14.00–16.00)
- section_chip_top_left_2 (screen, 14.00–16.00) → EN: **RESET**
- brand_chip_top_left (screen, 14.00–16.00) → EN: **SPORT IQ · RECOVERY**

**VO EN:** Same start.  

**Transition:** cut.  **Audio/SFX:** 14.0 s rewind whoosh (original/licensed)

## S5 · B · The bisector · 16.00–23.50 s

**Camera:** behind_baseline_high, target (50,50), FOV 50°, static.

**Initial state (key actors):** ball holder PA; PA (10,66); PB (90,50); ball {'x': 10.5, 'y': 66, 'z_m': 1.0}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 16.20 | move_to_ball | PB | — | (90,50) → (88,30) | 1.0 |  |
| 16.30 | groundstroke | PA | — | (10,66) → (86,30) | 0.9 |  |
| 16.50 | recover | PA | — | (10,66) → (10,42) | 0.9 |  |
| 17.30 | passing_shot | PB | — | (86,30) → (16,25) | 0.9 |  |
| 17.50 | chase | PA | — | (10,42) → (12,28) | 0.7 |  |
| 18.20 | freeze_frame | None | — | — | 5.3 | PA balanced on the ball. |

**Overlays:**
- bisector_line_green (from (86,30), 16.50–23.50) → EN: **MIDDLE OF HIS ANGLES**
- label_chip_green_check (PA, 18.20–23.50) → EN: **IN REACH**
- fixed_reference_ground_mark ((10,66), 16.00–23.50)
- section_chip_top_left_2 (screen, 16.00–23.50) → EN: **B · BISECTOR**
- brand_chip_top_left (screen, 16.00–23.50) → EN: **SPORT IQ · RECOVERY**

**VO EN:** Now you stop a step short, in the middle of his angles. Same shot, and it's in reach.  

**Transition:** flash_to_freeze.  **Audio/SFX:** 16.3 s racquet hit; 17.3 s racquet hit; 18.2 s freeze click

## S6 · Why: split his angle · 23.50–29.50 s

**Camera:** behind_baseline_high, target (50,50), FOV 50°, slow 6-degree orbit.

**Initial state (key actors):** ball holder None; PA (10,42); PB (88,30); ball {'x': 78.22, 'y': 29.44, 'z_m': 0.11}. Freeze of master time 17.4 s.

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 23.70 | highlight | PA | — | — | 5.5 |  |

**Overlays:**
- bisector_line_green (from (86,30), 23.70–29.50) → EN: **HIS ANGLE, SPLIT**
- fixed_reference_ground_mark ((10,66), 23.50–29.50)
- section_chip_top_left_2 (screen, 23.50–29.50) → EN: **WHY**
- brand_chip_top_left (screen, 23.50–29.50) → EN: **SPORT IQ · RECOVERY**

**VO EN:** Draw his line and his cross. Stand in the middle of those, not the middle of the court.  

**Transition:** dark_dissolve_0.4s.  **Audio/SFX:** 23.5 s freeze click + ambience ducks -12 dB

## S7 · Rule card + CTA · 29.50–38.00 s

**Camera:** behind_baseline_high, target (50,50), FOV 50°, static; frozen pitch blurred behind 80% dark overlay.

**Initial state (key actors):** ball holder None; PA (12,28); PB (88,30); ball {'x': 16, 'y': 25, 'z_m': 0.11}. Freeze of master time 23.5 s.

**Overlays:**
- title_card (screen, 29.60–38.00) → EN: **RECOVER SMART**
- rule_line_1 (screen, 30.00–38.00) → EN: **Draw his two shots**
- rule_line_2 (screen, 30.80–38.00) → EN: **Split the angle**
- cta_chip (screen, 32.30–34.50) → EN: **After a cross-court shot, where do you recover?**
- follow_cta_card (screen, 34.50–38.00) → EN: **FOLLOW · NEW PLAY TUE · THU · SAT**
- section_chip_top_left_2 (screen, 29.50–38.00) → EN: **KEY PRINCIPLE**
- brand_chip_top_left (screen, 29.50–38.00) → EN: **SPORT IQ · RECOVERY**

**VO EN:** Middle of his angles, not the middle of the court. Where do you recover? Follow for a new play every Tuesday, Thursday and Saturday.  

**Transition:** end.  **Audio/SFX:** 30.0 s soft UI tick per rule line

## Risks per scene

- **S4:** Must end in the exact S2 state.

## Per-shot notes (gaze, motion, sound, cut)

| Shot | Dur | Framing | Gaze starts → ends | What moves | What stays fixed | Sound | Why we cut |
|---|---|---|---|---|---|---|---|
| S1 | 3.5 s | behind_baseline_high, OPEN TIGHT: frame 0-1.2 s close-up on the key duel (players fill ~35-4 | PA → PA | nothing (still) | ground mark + lines; whole frame (still) | court ambience; short riser 0.3 s | The question is on screen; cut to the setup so the viewer sees what is at stake. |
| S2 | 3.5 s | behind_baseline_high, static | PB → PB | nothing (still) | ground mark + lines; whole frame (still) | VO + ambience | The setup is known; cut to option A to show the obstacle. |
| S3 | 7.0 s | behind_baseline_high, static | PB → PA | PA, PB | ground mark + lines; freeze at the end | racquet hit; racquet hit; freeze click + short negative tone | A ends frozen on the error; the open question is 'what if...?', so rewind. |
| S4 | 2.0 s | behind_baseline_high, ease back to the setup framing | centre → centre | nothing (still) | ground mark + lines; whole frame (still) | rewind whoosh (original/licensed) | Back on the identical start, so only the variable can explain the difference. |
| S5 | 7.5 s | behind_baseline_high, static | PB → PA | PA, PB | ground mark + lines; freeze at the end | racquet hit; racquet hit; freeze click | B ends frozen on the answer; cut to explain why while the image stays. |
| S6 | 6.0 s | behind_baseline_high, slow 6-degree orbit | PA → PA | nothing (still) | ground mark + lines; whole frame (still) | freeze click + ambience ducks -12 dB | The 'why' is answered; cut to the rule. |
| S7 | 8.5 s | behind_baseline_high, static; frozen pitch blurred behind 80% dark overlay | centre → centre | nothing (still) | ground mark + lines; whole frame (still) | soft UI tick per rule line | End: rule + follow card. |

Cuts: overlap the last frame of a shot with the first of the next and match the centre and size of the focus (rule 10). In a zoom the focus does not move on screen.
