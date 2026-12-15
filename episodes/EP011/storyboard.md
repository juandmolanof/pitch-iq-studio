# EP011 — Tennis: Why Cross-Court Buys Time · storyboard.md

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
| PA | PA | Player A (us): pulled wide on the forehand | 8 | 82 |
| PB | PB | Player B (opponent) | 90 | 45 |

Teams: PA = Player A / our side (blue) (#2F6BFF); PB = Player B / opponent (orange) (#FF7A1A)
Initial state: {"ball_holder": null, "ball_position": {"x": 10, "y": 84, "z_m": 0.11}, "positions": "players[].initial_position"}

## S1 · Hook: two choices from wide · 00.00–03.50 s

**Camera:** behind_baseline_high, target (50,50), FOV 58°, slow push-in 5%.

**Initial state (key actors):** ball holder None; PA (8,82); PB (90,45); ball {'x': 10, 'y': 84, 'z_m': 0.11}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 00.20 | highlight | PA | — | — | 3.3 | Two ghost arrows from PA: down the line and cross-court. |

**Overlays:**
- ghost_arrow_dashed_white (PA->(82,74), 00.20–03.50)
- ghost_arrow_dashed_white (PA->(84,26), 00.20–03.50)
- label_chip_question (PA, 00.80–03.50) → EN: **WHICH WAY?**
- section_chip_top_left_2 (screen, 00.00–03.50) → EN: **RISKY CHOICE?**
- brand_chip_top_left (screen, 00.00–03.50) → EN: **SPORT IQ · CROSS-COURT**

**VO EN:** Pulled wide. Why is down the line the risky choice?  

**Transition:** cut.  **Audio/SFX:** 0.0 s outdoor court ambience; 3.2 s short riser 0.3 s

## S2 · Setup: stretched on the forehand · 03.50–07.50 s

**Camera:** behind_baseline_high, target (50,50), FOV 58°, static.

**Initial state (key actors):** ball holder None; PA (8,82); PB (90,45); ball {'x': 10, 'y': 84, 'z_m': 0.11}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 03.80 | highlight | PA | — | — | 3.5 | Blue ring under PA, outside the singles sideline. |

**Overlays:**
- label_chip_white (PA, 03.80–07.50) → EN: **STRETCHED**
- label_chip_orange_ring (PB, 04.50–07.50) → EN: **OPPONENT**
- section_chip_top_left_2 (screen, 03.50–07.50) → EN: **THE SETUP**
- brand_chip_top_left (screen, 03.50–07.50) → EN: **SPORT IQ · CROSS-COURT**

**VO EN:** Your player is stretched wide. Where should the ball go?  

**Transition:** cut.  **Audio/SFX:** —

## S3 · A · Down the line · 07.50–15.00 s

**Camera:** behind_baseline_high, target (50,50), FOV 58°, static.

**Initial state (key actors):** ball holder None; PA (8,82); PB (90,45); ball {'x': 10, 'y': 84, 'z_m': 0.11}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 07.70 | groundstroke | PA | — | (10,84) → (82,74) | 1.1 | Forehand down the line from a stretched position; crosses the net near the singles stick. |
| 07.80 | move_to_ball | PB | — | (90,45) → (86,72) | 1.0 | PB reaches the ball comfortably. |
| 07.90 | recovery_shuffle | PA | — | (8,82) → (10,58) | 1.6 | Long recovery across the baseline. |
| 08.80 | groundstroke_contact | PB | — | — | 0.0 | PB swings: reply into the open court (to 16,25). |
| 09.10 | freeze_frame | None | — | — | 5.9 | Freeze as PB's reply leaves the racket toward the open court; PA still far from it. No point outcome. |

**Overlays:**
- ball_path_white_arc (PA->(82,74), 07.70–08.80)
- ghost_arrow_dashed_red (PB->(16,25), 08.80–15.00) → EN: **OPEN COURT**
- distance_bar_red (PA->(14,30), 09.30–15.00) → EN: **LONG WAY BACK**
- section_chip_top_left_2 (screen, 07.50–15.00) → EN: **A · DOWN THE LINE**
- brand_chip_top_left (screen, 07.50–15.00) → EN: **SPORT IQ · CROSS-COURT**

**VO EN:** Down the line: over the higher part of the net, with less court. And now he has a long way back.  

**Transition:** rewind_effect.  **Audio/SFX:** 7.7 s racket hit; 8.8 s racket hit; 9.1 s freeze click + short negative tone

## S4 · Reset: same ball · 15.00–17.00 s

**Camera:** behind_baseline_high, target (50,50), FOV 58°, ease back to the setup framing.

**Initial state (key actors):** ball holder None; PA (10,58); PB (86,72); ball {'x': 82, 'y': 74, 'z_m': 0.11}

**Rewind restore:** ends exactly on `restore_state_at_end` (master time 0.0 s).

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 15.00 | rewind | None | — | — | 2.0 | Reverse the previous motion at ~4x with rewind treatment (desaturate 40%, chevrons) and end EXACTLY on restore_state_at_end (state at master time 0.0 s). |

**Overlays:**
- rewind_chevrons_center (screen, 15.00–17.00) → EN: **SAME BALL**
- section_chip_top_left_2 (screen, 15.00–17.00) → EN: **RESET**
- brand_chip_top_left (screen, 15.00–17.00) → EN: **SPORT IQ · CROSS-COURT**

**VO EN:** Same ball.  

**Transition:** cut.  **Audio/SFX:** 15.0 s rewind whoosh (original/licensed)

## S5 · B · Cross-court · 17.00–24.50 s

**Camera:** behind_baseline_high, target (50,50), FOV 58°, static.

**Initial state (key actors):** ball holder None; PA (8,82); PB (90,45); ball {'x': 10, 'y': 84, 'z_m': 0.11}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 17.20 | groundstroke | PA | — | (10,84) → (84,26) | 1.2 | Deep cross-court forehand; crosses the net near the centre. |
| 17.30 | move_to_ball | PB | — | (90,45) → (88,28) | 1.1 | PB has to move wide himself. |
| 17.40 | recovery_shuffle | PA | — | (8,82) → (10,62) | 1.0 | Short recovery to a spot slightly right of centre (bisecting PB's angles). |
| 18.60 | freeze_frame | None | — | — | 5.9 | Freeze with PA already set and PB still reaching the ball. No point outcome. |

**Overlays:**
- ball_path_white_arc (PA->(84,26), 17.20–18.40)
- distance_bar_green (PA (8,82)->(10,62), 18.40–24.50) → EN: **SHORT WAY BACK**
- label_chip_green_check (PA, 18.60–24.50) → EN: **BACK IN THE POINT**
- section_chip_top_left_2 (screen, 17.00–24.50) → EN: **B · CROSS-COURT**
- brand_chip_top_left (screen, 17.00–24.50) → EN: **SPORT IQ · CROSS-COURT**

**VO EN:** Cross-court: over the lowest part of the net, with more court. And a much shorter way back.  

**Transition:** flash_to_freeze.  **Audio/SFX:** 17.2 s racket hit; 18.6 s freeze click

## S6 · Why: lower net, longer court · 24.50–30.50 s

**Camera:** behind_baseline_high, target (50,50), FOV 58°, slow 6-degree orbit.

**Initial state (key actors):** ball holder None; PA (9.2,70.0); PB (88.73,34.18); ball {'x': 59.33, 'y': 45.33, 'z_m': 0.11}. Freeze of master time 18.0 s.

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 24.70 | highlight | PA | — | — | 5.5 | Net heights labelled; diagonal vs straight length compared. |

**Overlays:**
- net_height_label (net centre (50,50), 24.70–30.50) → EN: **0.914 m CENTRE**
- net_height_label (net post (50,22.5), 25.10–30.50) → EN: **1.07 m AT THE POST**
- length_compare_bars (court, 25.90–30.50) → EN: **DIAGONAL LONGER**
- source_chip_small (screen, 26.70–30.50) → EN: **ITF Rules of Tennis**
- section_chip_top_left_2 (screen, 24.50–30.50) → EN: **WHY**
- brand_chip_top_left (screen, 24.50–30.50) → EN: **SPORT IQ · CROSS-COURT**

**VO EN:** Cross-court gives you a lower net, a longer court, and less ground to recover. That's time.  

**Transition:** dark_dissolve_0.4s.  **Audio/SFX:** 24.5 s freeze click + ambience ducks -12 dB

## S7 · Rule card + CTA · 30.50–35.50 s

**Camera:** behind_baseline_high, target (50,50), FOV 58°, static; frozen pitch blurred behind 80% dark overlay.

**Initial state (key actors):** ball holder None; PA (10,62); PB (88,28); ball {'x': 84, 'y': 26, 'z_m': 0.11}. Freeze of master time 24.5 s.

**Overlays:**
- title_card (screen, 30.60–35.50) → EN: **CROSS-COURT BUYS TIME**
- rule_line_1 (screen, 31.00–35.50) → EN: **Under pressure: cross-court**
- rule_line_2 (screen, 31.80–35.50) → EN: **In control: change direction**
- cta_chip (screen, 33.30–35.50) → EN: **When would you change direction?**
- section_chip_top_left_2 (screen, 30.50–35.50) → EN: **KEY PRINCIPLE**
- brand_chip_top_left (screen, 30.50–35.50) → EN: **SPORT IQ · CROSS-COURT**

**VO EN:** Under pressure, go cross-court. When would you change direction?  

**Transition:** end.  **Audio/SFX:** 31.0 s soft UI tick per rule line

## Risks per scene

- **S3:** Do not show the ball bouncing past PA: freeze when PB hits.
- **S4:** Must end in the exact S2 state.
- **S6:** The two net heights are official ITF figures; keep the source chip visible.
