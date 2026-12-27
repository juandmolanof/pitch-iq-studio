# EP034 — Approach Down the Line, Not Cross-Court · storyboard.md

## Three panels (docs/TECNICA_VISUAL.md)

Designed from panel 3 backwards. Panel 3 must answer panel 1: on the last image the viewer can point at the answer. Juan's script approval covers these panels; no production without it.

- **Drawable answer:** Approach down the line and follow the ball to the net, slightly to that side: the line is covered and the cross-court pass is a harder, longer shot.
- **Fixed reference (the ladder):** White ground mark at PA's starting spot (30,40) plus the court/field lines; anchored to the ground, never moves with a player or the camera, in frame from the setup through the explanation.
- **Single variable:** Only what Our player (ON THE BALL, inside the court) (PA) does changes; camera, scale, start, every other actor's path and speed are identical until +0.3 s into the play.
- **Visible stake (the larva):** the question in the headline stays open until the B freeze.

| Panel | Drawing (positions, direction of movement) | VO EN |
|---|---|---|
| 1. The question | Start state. PA (Our player (ON THE BALL, inside the court)) at (30,40); PB (Opponent) at (90,55). Headline on screen from frame 0. | Good approach. Perfect net position. Still passed. |
| 2. The obstacle (same side, same framing) | A, frozen on the error: PA (Our player (ON THE BALL, inside the court)) at (43,50); PB (Opponent) at (87,72). Movement: PB move to ball → (87,72); PA approach shot → (87,72); PA approach to net → (43,50); PB passing shot → (20,76). | You go cross-court and run to the middle. The line is wide open for his pass. |
| 3. The proof | B, frozen on the answer: PA (Our player (ON THE BALL, inside the court)) at (45,38); PB (Opponent) at (88,37). Movement: PB move to ball → (88,37); PA approach shot → (88,37); PA follow the ball → (43,42); PB passing shot → (45,38). | Now you go down the line and follow the ball. His pass comes straight to your volley. |

**Sources:** [Essential Tennis — Approach shot strategy: cross court vs down the line (post)](https://www.facebook.com/essentialtennis/posts/the-target-you-pick-on-an-approach-is-not-free-go-cross-court-and-the-correct-ne/1749963120507005/); [How to approach the net in tennis: cross vs down the line (video)](https://www.youtube.com/watch?v=vZ5aWXoSStE)
  
**Simplifications:** A general guideline, not an absolute rule (cross-court approaches exist). No point won or lost shown.
  
**Hardest shot:** S5 B · Down the line: the contact frame and the plant foot (no gap between foot and ball, no sliding). See the 4-second rehearsal in `handoff.md`.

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
| PA | PA | Our player (ON THE BALL, inside the court) | 30 | 40 |
| PB | PB | Opponent | 90 | 55 |

Teams: PA = Player A / our side (blue) (#2F6BFF); PB = Player B / opponent (orange) (#FF7A1A)
Initial state: {"ball_holder": "PA", "ball_position": {"x": 30.5, "y": 40, "z_m": 1.0}, "positions": "players[].initial_position"}

## S1 · Hook: still passed · 00.00–03.50 s

**Camera:** behind_baseline_high, target (55,50), FOV 50°, OPEN TIGHT: frame 0-1.2 s close-up on the key duel (players fill ~35-40% of frame height, ball visible), then pull out to the tactical framing by 2.0 s; then slow push-in 5%.

**Initial state (key actors):** ball holder PA; PA (30,40); PB (90,55); ball {'x': 30.5, 'y': 40, 'z_m': 1.0}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 00.20 | highlight | PA | — | — | 3.3 |  |

**Overlays:**
- hook_headline_xl (screen, 00.00–02.50) → EN: **STILL PASSED?
go down the line**
- label_chip_question (PA, 00.60–03.50) → EN: **WHY?**
- section_chip_top_left_2 (screen, 00.00–03.50) → EN: **WHY?**
- brand_chip_top_left (screen, 00.00–03.50) → EN: **SPORT IQ · APPROACH SHOT**

**VO EN:** Good approach. Perfect net position. Still passed.  

**Transition:** cut.  **Audio/SFX:** 0.0 s court ambience; 3.2 s short riser 0.3 s

## S2 · Setup: short ball · 03.50–07.00 s

**Camera:** behind_baseline_high, target (55,50), FOV 50°, static.

**Initial state (key actors):** ball holder PA; PA (30,40); PB (90,55); ball {'x': 30, 'y': 40, 'z_m': 1.0}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 03.80 | highlight | PA | — | — | 3.0 |  |

**Overlays:**
- label_chip_white (PA, 03.50–07.00) → EN: **APPROACH**
- fixed_reference_ground_mark ((30,40), 03.50–07.00)
- section_chip_top_left_2 (screen, 03.50–07.00) → EN: **THE SETUP**
- brand_chip_top_left (screen, 03.50–07.00) → EN: **SPORT IQ · APPROACH SHOT**

**VO EN:** A short ball. You step in to approach the net.  

**Transition:** cut.  **Audio/SFX:** —

## S3 · A · Cross-court · 07.00–14.00 s

**Camera:** behind_baseline_high, target (55,50), FOV 50°, static.

**Initial state (key actors):** ball holder PA; PA (30,40); PB (90,55); ball {'x': 30, 'y': 40, 'z_m': 1.0}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 07.30 | move_to_ball | PB | — | (90,55) → (87,72) | 0.9 |  |
| 07.30 | approach_shot | PA | PB | (30,40) → (87,72) | 1.0 |  |
| 07.40 | approach_to_net | PA | — | (30,40) → (43,50) | 1.0 |  |
| 08.40 | passing_shot | PB | — | (87,72) → (20,76) | 0.8 |  |
| 09.00 | freeze_frame | None | — | — | 5.0 | Ball past PA down the line. |

**Overlays:**
- shot_line_white (PA->PB, 09.00–14.00)
- lane_red (PB->(20,76), 08.40–14.00) → EN: **OPEN LANE**
- red_x_icon_and_ring (PA, 09.00–14.00) → EN: **PASSED**
- fixed_reference_ground_mark ((30,40), 07.00–14.00)
- section_chip_top_left_2 (screen, 07.00–14.00) → EN: **A · CROSS**
- brand_chip_top_left (screen, 07.00–14.00) → EN: **SPORT IQ · APPROACH SHOT**

**VO EN:** You go cross-court and run to the middle. The line is wide open for his pass.  

**Transition:** rewind_effect.  **Audio/SFX:** 7.3 s racquet hit; 8.4 s racquet hit; 9.0 s freeze click + short negative tone

## S4 · Reset: same start · 14.00–16.00 s

**Camera:** behind_baseline_high, target (55,50), FOV 50°, ease back to the setup framing.

**Initial state (key actors):** ball holder None; PA (43,50); PB (87,72); ball {'x': 20, 'y': 76, 'z_m': 0.11}

**Rewind restore:** ends exactly on `restore_state_at_end` (master time 0.0 s).

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 14.00 | rewind | None | — | — | 2.0 | Reverse the previous motion at ~4x with rewind treatment (desaturate 40%, chevrons) and end EXACTLY on restore_state_at_end (state at master time 0.0 s). |

**Overlays:**
- rewind_chevrons_center (screen, 14.00–16.00) → EN: **SAME START**
- fixed_reference_ground_mark ((30,40), 14.00–16.00)
- section_chip_top_left_2 (screen, 14.00–16.00) → EN: **RESET**
- brand_chip_top_left (screen, 14.00–16.00) → EN: **SPORT IQ · APPROACH SHOT**

**VO EN:** Same start.  

**Transition:** cut.  **Audio/SFX:** 14.0 s rewind whoosh (original/licensed)

## S5 · B · Down the line · 16.00–23.50 s

**Camera:** behind_baseline_high, target (55,50), FOV 50°, static.

**Initial state (key actors):** ball holder PA; PA (30,40); PB (90,55); ball {'x': 30.5, 'y': 40, 'z_m': 1.0}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 16.30 | move_to_ball | PB | — | (90,55) → (88,37) | 0.9 |  |
| 16.30 | approach_shot | PA | PB | (30,40) → (88,37) | 1.0 |  |
| 16.40 | follow_the_ball | PA | — | (30,40) → (43,42) | 1.0 |  |
| 17.40 | passing_shot | PB | PA | (88,37) → (45,38) | 0.6 |  |
| 17.50 | cover_line | PA | — | (43,42) → (45,38) | 0.4 |  |
| 18.00 | freeze_frame | None | — | — | 5.5 | PA set to volley, no point shown. |

**Overlays:**
- shot_line_white (PA->PB, 18.00–23.50)
- lane_green (PB->PA, 17.40–23.50) → EN: **COVERED**
- label_chip_green_check (PA, 18.00–23.50) → EN: **IN THE WAY**
- fixed_reference_ground_mark ((30,40), 16.00–23.50)
- section_chip_top_left_2 (screen, 16.00–23.50) → EN: **B · DOWN THE LINE**
- brand_chip_top_left (screen, 16.00–23.50) → EN: **SPORT IQ · APPROACH SHOT**

**VO EN:** Now you go down the line and follow the ball. His pass comes straight to your volley.  

**Transition:** flash_to_freeze.  **Audio/SFX:** 16.3 s racquet hit; 17.4 s racquet hit; 18.0 s freeze click

## S6 · Why: follow the ball · 23.50–29.50 s

**Camera:** behind_baseline_high, target (55,50), FOV 50°, slow 6-degree orbit.

**Initial state (key actors):** ball holder None; PA (43,42); PB (88,37); ball {'x': 88.0, 'y': 37.0, 'z_m': 0.11}. Freeze of master time 17.4 s.

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 23.70 | highlight | PA | — | — | 5.5 |  |

**Overlays:**
- lane_green (PB->(20,30), 23.70–29.50) → EN: **LINE COVERED**
- lane_orange_thin (PB->(35,80), 24.70–29.50) → EN: **HARD ANGLE**
- fixed_reference_ground_mark ((30,40), 23.50–29.50)
- section_chip_top_left_2 (screen, 23.50–29.50) → EN: **WHY**
- brand_chip_top_left (screen, 23.50–29.50) → EN: **SPORT IQ · APPROACH SHOT**

**VO EN:** Follow your shot and you cover the line. The only pass left is the hard one.  

**Transition:** dark_dissolve_0.4s.  **Audio/SFX:** 23.5 s freeze click + ambience ducks -12 dB

## S7 · Rule card + CTA · 29.50–38.00 s

**Camera:** behind_baseline_high, target (55,50), FOV 50°, static; frozen pitch blurred behind 80% dark overlay.

**Initial state (key actors):** ball holder PA; PA (45,38); PB (88,37); ball {'x': 45, 'y': 38, 'z_m': 1.0}. Freeze of master time 23.5 s.

**Overlays:**
- title_card (screen, 29.60–38.00) → EN: **THE APPROACH**
- rule_line_1 (screen, 30.00–38.00) → EN: **Approach down the line**
- rule_line_2 (screen, 30.80–38.00) → EN: **Follow the ball to the net**
- cta_chip (screen, 32.30–34.50) → EN: **Where do you hit your approach?**
- follow_cta_card (screen, 34.50–38.00) → EN: **FOLLOW · NEW PLAY TUE · THU · SAT**
- section_chip_top_left_2 (screen, 29.50–38.00) → EN: **KEY PRINCIPLE**
- brand_chip_top_left (screen, 29.50–38.00) → EN: **SPORT IQ · APPROACH SHOT**

**VO EN:** Down the line, follow the ball. Where do you hit your approach? Follow for a new play every Tuesday, Thursday and Saturday.  

**Transition:** end.  **Audio/SFX:** 30.0 s soft UI tick per rule line

## Risks per scene

- **S4:** Must end in the exact S2 state.

## Per-shot notes (gaze, motion, sound, cut)

| Shot | Dur | Framing | Gaze starts → ends | What moves | What stays fixed | Sound | Why we cut |
|---|---|---|---|---|---|---|---|
| S1 | 3.5 s | behind_baseline_high, OPEN TIGHT: frame 0-1.2 s close-up on the key duel (players fill ~35-4 | PA → PA | nothing (still) | ground mark + lines; whole frame (still) | court ambience; short riser 0.3 s | The question is on screen; cut to the setup so the viewer sees what is at stake. |
| S2 | 3.5 s | behind_baseline_high, static | PA → PA | nothing (still) | ground mark + lines; whole frame (still) | VO + ambience | The setup is known; cut to option A to show the obstacle. |
| S3 | 7.0 s | behind_baseline_high, static | PB → PB | PA, PB | ground mark + lines; freeze at the end | racquet hit; racquet hit; freeze click + short negative tone | A ends frozen on the error; the open question is 'what if...?', so rewind. |
| S4 | 2.0 s | behind_baseline_high, ease back to the setup framing | centre → centre | nothing (still) | ground mark + lines; whole frame (still) | rewind whoosh (original/licensed) | Back on the identical start, so only the variable can explain the difference. |
| S5 | 7.5 s | behind_baseline_high, static | PB → PA | PA, PB | ground mark + lines; freeze at the end | racquet hit; racquet hit; freeze click | B ends frozen on the answer; cut to explain why while the image stays. |
| S6 | 6.0 s | behind_baseline_high, slow 6-degree orbit | PA → PA | nothing (still) | ground mark + lines; whole frame (still) | freeze click + ambience ducks -12 dB | The 'why' is answered; cut to the rule. |
| S7 | 8.5 s | behind_baseline_high, static; frozen pitch blurred behind 80% dark overlay | PA → PA | nothing (still) | ground mark + lines; whole frame (still) | soft UI tick per rule line | End: rule + follow card. |

Cuts: overlap the last frame of a shot with the first of the next and match the centre and size of the focus (rule 10). In a zoom the focus does not move on screen.
