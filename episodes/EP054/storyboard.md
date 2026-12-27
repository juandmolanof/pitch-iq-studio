# EP054 — Serve +1: Plan Your Next Shot · storyboard.md

## Three panels (docs/TECNICA_VISUAL.md)

Designed from panel 3 backwards. Panel 3 must answer panel 1: on the last image the viewer can point at the answer. Juan's script approval covers these panels; no production without it.

- **Drawable answer:** Plan the +1 before serving: wide serve, then the first groundstroke into the open court, away from the returner.
- **Fixed reference (the ladder):** White ground mark at PA's starting spot (10,53) plus the court/field lines; anchored to the ground, never moves with a player or the camera, in frame from the setup through the explanation.
- **Single variable:** Only what Our server (PA) does changes; camera, scale, start, every other actor's path and speed are identical until +2.1 s into the play.
- **Visible stake (the larva):** the question in the headline stays open until the B freeze.

| Panel | Drawing (positions, direction of movement) | VO EN |
|---|---|---|
| 1. The question | Start state. PA (Our server) at (10,53); PB (Returner) at (89,35). Headline on screen from frame 0. | Great serve. Then he hits it right back to him. |
| 2. The obstacle (same side, same framing) | A, frozen on the error: PA (Our server) at (12,50); PB (Returner) at (84,30). Movement: PB stretch wide → (72,18); PA recover → (12,50); PA serve → (72,18); PB return → (12,50). | Wide serve, good return. Then he hits it right back to the returner, and the advantage is gone. |
| 3. The proof | B, frozen on the answer: PA (Our server) at (12,50); PB (Returner) at (84,58). Movement: PB stretch wide → (72,18); PA recover → (12,50); PA serve → (72,18); PB return → (12,50). | Same serve, same return. Now the next shot goes into the open court, and he's stretched. |

**Sources:** [Targetbound Sports — Unlock the serve +1 advantage](https://targetboundsports.com/en/unlock-the-serve-1-advantage-research-insights); [Brain Game Tennis — The serve plus one](https://braingametennis.com/courses/the-serve-plus-one/)
  
**Simplifications:** No point outcome shown; freeze as the opponent stretches. No statistics on screen.
  
**Hardest shot:** S5 B · Into the open court: the contact frame and the plant foot (no gap between foot and ball, no sliding). See the 4-second rehearsal in `handoff.md`.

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
| PA | PA | Our server | 10 | 53 |
| PB | PB | Returner | 89 | 35 |

Teams: PA = Player A / our side (blue) (#2F6BFF); PB = Player B / opponent (orange) (#FF7A1A)
Initial state: {"ball_holder": "PA", "ball_position": {"x": 10.5, "y": 53, "z_m": 1.0}, "positions": "players[].initial_position"}

## S1 · Hook: right back to him · 00.00–03.50 s

**Camera:** behind_baseline_high, target (50,50), FOV 50°, OPEN TIGHT: frame 0-1.2 s close-up on the key duel (players fill ~35-40% of frame height, ball visible), then pull out to the tactical framing by 2.0 s; then slow push-in 5%.

**Initial state (key actors):** ball holder PA; PA (10,53); PB (89,35); ball {'x': 10.5, 'y': 53, 'z_m': 1.0}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 00.20 | highlight | PA | — | — | 3.3 |  |

**Overlays:**
- hook_headline_xl (screen, 00.00–02.50) → EN: **GREAT SERVE
then what?**
- label_chip_question (PA, 00.60–03.50) → EN: **THEN WHAT?**
- section_chip_top_left_2 (screen, 00.00–03.50) → EN: **WHY?**
- brand_chip_top_left (screen, 00.00–03.50) → EN: **SPORT IQ · SERVE +1**

**VO EN:** Great serve. Then he hits it right back to him.  

**Transition:** cut.  **Audio/SFX:** 0.0 s court ambience; 3.2 s short riser 0.3 s

## S2 · Setup: the plan · 03.50–07.00 s

**Camera:** behind_baseline_high, target (50,50), FOV 50°, static.

**Initial state (key actors):** ball holder PA; PA (10,53); PB (89,35); ball {'x': 10, 'y': 53, 'z_m': 1.0}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 03.80 | highlight | PB | — | — | 3.0 |  |

**Overlays:**
- target_zone_white ((66,24), 03.50–07.00) → EN: **WIDE**
- fixed_reference_ground_mark ((10,53), 03.50–07.00)
- section_chip_top_left_2 (screen, 03.50–07.00) → EN: **THE SETUP**
- brand_chip_top_left (screen, 03.50–07.00) → EN: **SPORT IQ · SERVE +1**

**VO EN:** A wide serve pulls him out of the court.  

**Transition:** cut.  **Audio/SFX:** —

## S3 · A · Back to him · 07.00–14.00 s

**Camera:** behind_baseline_high, target (50,50), FOV 50°, static.

**Initial state (key actors):** ball holder PA; PA (10,53); PB (89,35); ball {'x': 10, 'y': 53, 'z_m': 1.0}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 07.20 | stretch_wide | PB | — | (89,35) → (72,18) | 0.8 |  |
| 07.30 | recover | PA | — | (10,53) → (12,50) | 0.7 |  |
| 07.30 | serve | PA | PB | (10,53) → (72,18) | 0.7 |  |
| 08.10 | return | PB | PA | (72,18) → (12,50) | 0.9 |  |
| 08.20 | recover | PB | — | (72,18) → (84,30) | 0.9 |  |
| 09.10 | groundstroke | PA | PB | (12,50) → (84,30) | 0.9 |  |
| 10.00 | freeze_frame | None | — | — | 4.0 | PB balanced, rally neutral. |

**Overlays:**
- shot_line_white (PA->PB, 10.00–14.00)
- red_x_icon_and_ring (PB, 10.00–14.00) → EN: **BACK TO HIM**
- fixed_reference_ground_mark ((10,53), 07.00–14.00)
- section_chip_top_left_2 (screen, 07.00–14.00) → EN: **A · BACK TO HIM**
- brand_chip_top_left (screen, 07.00–14.00) → EN: **SPORT IQ · SERVE +1**

**VO EN:** Wide serve, good return. Then he hits it right back to the returner, and the advantage is gone.  

**Transition:** rewind_effect.  **Audio/SFX:** 7.3 s serve; 8.1 s racquet hit; 9.1 s racquet hit; 10.0 s freeze click + short negative tone

## S4 · Reset: same start · 14.00–16.00 s

**Camera:** behind_baseline_high, target (50,50), FOV 50°, ease back to the setup framing.

**Initial state (key actors):** ball holder PB; PA (12,50); PB (84,30); ball {'x': 84, 'y': 30, 'z_m': 1.0}

**Rewind restore:** ends exactly on `restore_state_at_end` (master time 0.0 s).

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 14.00 | rewind | None | — | — | 2.0 | Reverse the previous motion at ~4x with rewind treatment (desaturate 40%, chevrons) and end EXACTLY on restore_state_at_end (state at master time 0.0 s). |

**Overlays:**
- rewind_chevrons_center (screen, 14.00–16.00) → EN: **SAME START**
- fixed_reference_ground_mark ((10,53), 14.00–16.00)
- section_chip_top_left_2 (screen, 14.00–16.00) → EN: **RESET**
- brand_chip_top_left (screen, 14.00–16.00) → EN: **SPORT IQ · SERVE +1**

**VO EN:** Same start.  

**Transition:** cut.  **Audio/SFX:** 14.0 s rewind whoosh (original/licensed)

## S5 · B · Into the open court · 16.00–23.50 s

**Camera:** behind_baseline_high, target (50,50), FOV 50°, static.

**Initial state (key actors):** ball holder PA; PA (10,53); PB (89,35); ball {'x': 10.5, 'y': 53, 'z_m': 1.0}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 16.20 | stretch_wide | PB | — | (89,35) → (72,18) | 0.8 |  |
| 16.30 | recover | PA | — | (10,53) → (12,50) | 0.7 |  |
| 16.30 | serve | PA | PB | (10,53) → (72,18) | 0.7 |  |
| 17.10 | return | PB | PA | (72,18) → (12,50) | 0.9 |  |
| 17.20 | recover | PB | — | (72,18) → (84,30) | 0.9 |  |
| 18.10 | groundstroke | PA | — | (12,50) → (80,74) | 0.9 |  |
| 18.20 | chase | PB | — | (84,30) → (84,58) | 0.8 |  |
| 19.00 | freeze_frame | None | — | — | 4.5 | PB stretched toward the open court. |

**Overlays:**
- ground_zone_green_translucent (polygon:(70,55)(90,55)(90,78)(70,78), 17.20–23.50) → EN: **OPEN COURT**
- shot_line_white (PA->(80,74), 19.00–23.50)
- label_chip_green_check (PB, 19.00–23.50) → EN: **STRETCHED**
- fixed_reference_ground_mark ((10,53), 16.00–23.50)
- section_chip_top_left_2 (screen, 16.00–23.50) → EN: **B · OPEN COURT**
- brand_chip_top_left (screen, 16.00–23.50) → EN: **SPORT IQ · SERVE +1**

**VO EN:** Same serve, same return. Now the next shot goes into the open court, and he's stretched.  

**Transition:** flash_to_freeze.  **Audio/SFX:** 16.3 s serve; 17.1 s racquet hit; 18.1 s racquet hit; 19.0 s freeze click

## S6 · Why: plan two shots · 23.50–29.50 s

**Camera:** behind_baseline_high, target (50,50), FOV 50°, slow 6-degree orbit.

**Initial state (key actors):** ball holder None; PA (12,50); PB (84,30); ball {'x': 12.0, 'y': 50.0, 'z_m': 0.11}. Freeze of master time 18.1 s.

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 23.70 | highlight | PB | — | — | 5.5 |  |

**Overlays:**
- two_step_panel (screen, 23.70–29.50) → EN: **SERVE → +1**
- fixed_reference_ground_mark ((10,53), 23.50–29.50)
- section_chip_top_left_2 (screen, 23.50–29.50) → EN: **WHY**
- brand_chip_top_left (screen, 23.50–29.50) → EN: **SPORT IQ · SERVE +1**

**VO EN:** The serve opens the court. The plus one goes where he isn't. Plan both before you serve.  

**Transition:** dark_dissolve_0.4s.  **Audio/SFX:** 23.5 s freeze click + ambience ducks -12 dB

## S7 · Rule card + CTA · 29.50–38.00 s

**Camera:** behind_baseline_high, target (50,50), FOV 50°, static; frozen pitch blurred behind 80% dark overlay.

**Initial state (key actors):** ball holder None; PA (12,50); PB (84,58); ball {'x': 80, 'y': 74, 'z_m': 0.11}. Freeze of master time 23.5 s.

**Overlays:**
- title_card (screen, 29.60–38.00) → EN: **SERVE +1**
- rule_line_1 (screen, 30.00–38.00) → EN: **Serve to open the court**
- rule_line_2 (screen, 30.80–38.00) → EN: **+1 where he isn't**
- cta_chip (screen, 32.30–34.50) → EN: **Do you plan your next shot before you serve?**
- follow_cta_card (screen, 34.50–38.00) → EN: **FOLLOW · NEW PLAY TUE · THU · SAT**
- section_chip_top_left_2 (screen, 29.50–38.00) → EN: **KEY PRINCIPLE**
- brand_chip_top_left (screen, 29.50–38.00) → EN: **SPORT IQ · SERVE +1**

**VO EN:** The serve opens it, the plus one goes where he isn't. Do you plan it? Follow for a new play every Tuesday, Thursday and Saturday.  

**Transition:** end.  **Audio/SFX:** 30.0 s soft UI tick per rule line

## Risks per scene

- **S4:** Must end in the exact S2 state.

## Per-shot notes (gaze, motion, sound, cut)

| Shot | Dur | Framing | Gaze starts → ends | What moves | What stays fixed | Sound | Why we cut |
|---|---|---|---|---|---|---|---|
| S1 | 3.5 s | behind_baseline_high, OPEN TIGHT: frame 0-1.2 s close-up on the key duel (players fill ~35-4 | PA → PA | nothing (still) | ground mark + lines; whole frame (still) | court ambience; short riser 0.3 s | The question is on screen; cut to the setup so the viewer sees what is at stake. |
| S2 | 3.5 s | behind_baseline_high, static | PB → PB | nothing (still) | ground mark + lines; whole frame (still) | VO + ambience | The setup is known; cut to option A to show the obstacle. |
| S3 | 7.0 s | behind_baseline_high, static | PB → PB | PA, PB | ground mark + lines; freeze at the end | serve; racquet hit; racquet hit; freeze click + short negative tone | A ends frozen on the error; the open question is 'what if...?', so rewind. |
| S4 | 2.0 s | behind_baseline_high, ease back to the setup framing | PB → PB | nothing (still) | ground mark + lines; whole frame (still) | rewind whoosh (original/licensed) | Back on the identical start, so only the variable can explain the difference. |
| S5 | 7.5 s | behind_baseline_high, static | PB → PB | PA, PB | ground mark + lines; freeze at the end | serve; racquet hit; racquet hit; freeze click | B ends frozen on the answer; cut to explain why while the image stays. |
| S6 | 6.0 s | behind_baseline_high, slow 6-degree orbit | PB → PB | nothing (still) | ground mark + lines; whole frame (still) | freeze click + ambience ducks -12 dB | The 'why' is answered; cut to the rule. |
| S7 | 8.5 s | behind_baseline_high, static; frozen pitch blurred behind 80% dark overlay | centre → centre | nothing (still) | ground mark + lines; whole frame (still) | soft UI tick per rule line | End: rule + follow card. |

Cuts: overlap the last frame of a shot with the first of the next and match the centre and size of the focus (rule 10). In a zoom the focus does not move on screen.
