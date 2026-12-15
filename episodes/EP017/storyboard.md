# EP017 — Volleyball: Defend the Hole the Block Leaves · storyboard.md

One master timeline (EN only). Source of truth: `production.json` (this file is generated from it).

**Coordinates:** normalized 0-100; units: normalized 0-100 over a window around an 18 x 9 m indoor court; x: 0 = 2 m behind our end line, 100 = 2 m behind the opponent end line. Our end line x 9.09, net x 50, opponent end line x 90.91; attack lines x 36.4 / 63.6; y: 0 = 2 m outside our left sideline, 100 = 2 m outside our right sideline (as seen by our team facing the net). Sidelines y 15.4 / 84.6

```json
{
 "units": "normalized 0-100 over a window around an 18 x 9 m indoor court",
 "x": "0 = 2 m behind our end line, 100 = 2 m behind the opponent end line. Our end line x 9.09, net x 50, opponent end line x 90.91; attack lines x 36.4 / 63.6",
 "y": "0 = 2 m outside our left sideline, 100 = 2 m outside our right sideline (as seen by our team facing the net). Sidelines y 15.4 / 84.6",
 "size_m": {
  "x": 22.0,
  "y": 13.0
 }
}
```

## Teams and actors (initial position)

| ID | Team | ROLE EN | x | y |
|---|---|---|---|---|
| H | PB | Opponent outside hitter | 56 | 82 |
| S | PB | Opponent setter (ON THE BALL) | 53 | 58 |
| RB | PA | Our right-side blocker (takes line) | 48 | 79 |
| MB | PA | Our middle blocker | 48 | 70 |
| BR | PA | Our back-right defender (THE KEY DEFENDER) | 18 | 78 |
| BM | PA | Our middle-back defender | 14 | 50 |
| BL | PA | Our back-left defender | 18 | 22 |
| LF | PA | Our left-front player | 42 | 26 |

Teams: PA = Player A / our side (blue) (#2F6BFF); PB = Player B / opponent (orange) (#FF7A1A)
Initial state: {"ball_holder": "S", "ball_position": {"x": 53, "y": 58, "z_m": 2.0}, "positions": "players[].initial_position"}

## S1 · Hook: great block, ball lands · 00.00–03.50 s

**Camera:** behind_endline_high, target (40,55), FOV 56°, slow push-in 5%.

**Initial state (key actors):** ball holder S; H (56,82); RB (48,79); MB (48,70); BR (18,78); ball {'x': 53, 'y': 58, 'z_m': 2.0}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 00.20 | highlight | RB | — | — | 3.3 |  |

**Overlays:**
- label_chip_question (BR, 00.60–03.50) → EN: **WHY?**
- section_chip_top_left_2 (screen, 00.00–03.50) → EN: **WHY?**
- brand_chip_top_left (screen, 00.00–03.50) → EN: **SPORT IQ · READ THE BLOCK**

**VO EN:** Great block. So why does the ball still land?  

**Transition:** cut.  **Audio/SFX:** 0.0 s gym ambience; 3.2 s short riser 0.3 s

## S2 · Setup: the block takes the line · 03.50–07.50 s

**Camera:** behind_endline_high, target (40,55), FOV 56°, static.

**Initial state (key actors):** ball holder S; H (56,82); RB (48,79); MB (48,70); BR (18,78); ball {'x': 53, 'y': 58, 'z_m': 2.0}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 03.80 | highlight | RB | — | — | 3.5 |  |

**Overlays:**
- label_chip_white (RB, 03.50–07.50) → EN: **BLOCK**
- block_shadow_grey (behind RB toward line, 04.30–07.50) → EN: **LINE TAKEN**
- label_chip_white (BR, 04.90–07.50) → EN: **DEFENDER**
- section_chip_top_left_2 (screen, 03.50–07.50) → EN: **THE SETUP**
- brand_chip_top_left (screen, 03.50–07.50) → EN: **SPORT IQ · READ THE BLOCK**

**VO EN:** The ball is set outside. Your block takes the line.  

**Transition:** cut.  **Audio/SFX:** —

## S3 · A · Defender hides behind the block · 07.50–14.00 s

**Camera:** behind_endline_high, target (40,55), FOV 56°, static.

**Initial state (key actors):** ball holder S; H (56,82); RB (48,79); MB (48,70); BR (18,78); ball {'x': 53, 'y': 58, 'z_m': 2.0}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 07.70 | set | S | H | (53,58) → (56,82) | 1.0 | High set to the outside hitter. |
| 08.60 | block_jump | RB | — | — | 0.4 | RB and MB jump; hands seal the LINE. |
| 08.60 | block_jump | MB | — | — | 0.4 |  |
| 08.90 | spike | H | — | (56,82) → (22,58) | 0.5 | Hard cross-court (angle) attack into the empty zone. |
| 09.35 | freeze_frame | None | — | — | 4.65 | Freeze just before the ball lands. No point shown. |

**Overlays:**
- block_shadow_grey (behind RB, 07.50–14.00)
- ball_path_white (H->(22,58), 08.90–09.40)
- red_x_icon_and_ring ((22,58), 09.35–14.00) → EN: **EMPTY ANGLE**
- section_chip_top_left_2 (screen, 07.50–14.00) → EN: **A · IN THE SHADOW**
- brand_chip_top_left (screen, 07.50–14.00) → EN: **SPORT IQ · READ THE BLOCK**

**VO EN:** But the defender also stands in the line, behind his own block. The angle is empty.  

**Transition:** rewind_effect.  **Audio/SFX:** 8.9 s spike contact; 9.35 s freeze click + short negative tone

## S4 · Reset: same set · 14.00–16.00 s

**Camera:** behind_endline_high, target (40,55), FOV 56°, ease back to the setup framing.

**Initial state (key actors):** ball holder None; H (56,82); RB (48,79); MB (48,70); BR (18,78); ball {'x': 22, 'y': 58, 'z_m': 0.11}

**Rewind restore:** ends exactly on `restore_state_at_end` (master time 0.0 s).

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 14.00 | rewind | None | — | — | 2.0 | Reverse the previous motion at ~4x with rewind treatment (desaturate 40%, chevrons) and end EXACTLY on restore_state_at_end (state at master time 0.0 s). |

**Overlays:**
- rewind_chevrons_center (screen, 14.00–16.00) → EN: **SAME SET**
- section_chip_top_left_2 (screen, 14.00–16.00) → EN: **RESET**
- brand_chip_top_left (screen, 14.00–16.00) → EN: **SPORT IQ · READ THE BLOCK**

**VO EN:** Same set.  

**Transition:** cut.  **Audio/SFX:** 14.0 s rewind whoosh (original/licensed)

## S5 · B · Defender reads the block · 16.00–24.00 s

**Camera:** behind_endline_high, target (40,55), FOV 56°, static.

**Initial state (key actors):** ball holder S; H (56,82); RB (48,79); MB (48,70); BR (18,78); ball {'x': 53, 'y': 58, 'z_m': 2.0}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 16.20 | set | S | H | (53,58) → (56,82) | 1.0 | High set to the outside hitter. |
| 16.40 | shift_to_angle | BR | — | (18,78) → (21,60) | 1.0 | BR leaves the block shadow and sets in the angle seam. |
| 17.10 | block_jump | RB | — | — | 0.4 | RB and MB jump; hands seal the LINE. |
| 17.10 | block_jump | MB | — | — | 0.4 |  |
| 17.40 | spike | H | BR | (56,82) → (21,60) | 0.5 | Same angle attack, now straight at BR. |
| 17.90 | freeze_frame | None | — | — | 6.1 | Freeze on the dig platform contact. No point shown. |

**Overlays:**
- block_shadow_grey (behind RB, 16.00–24.00)
- move_arrow_green (BR -> angle, 16.40–24.00)
- label_chip_green_check (BR, 17.90–24.00) → EN: **IN THE HOLE**
- section_chip_top_left_2 (screen, 16.00–24.00) → EN: **B · READ IT**
- brand_chip_top_left (screen, 16.00–24.00) → EN: **SPORT IQ · READ THE BLOCK**

**VO EN:** Now the defender reads his block. Line is taken, so he moves into the angle. And the ball comes to him.  

**Transition:** flash_to_freeze.  **Audio/SFX:** 17.4 s spike contact; 17.9 s freeze click

## S6 · Why: the block already covers the line · 24.00–30.00 s

**Camera:** behind_endline_high, target (40,55), FOV 56°, slow 6-degree orbit.

**Initial state (key actors):** ball holder None; H (56,82); RB (48,79); MB (48,70); BR (21,60); ball {'x': 56.0, 'y': 82.0, 'z_m': 0.11}. Freeze of master time 17.4 s.

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 24.20 | highlight | BR | — | — | 5.5 |  |

**Overlays:**
- block_shadow_grey (behind RB, 24.20–30.00) → EN: **BLOCK'S JOB**
- ground_zone_green_translucent (polygon:(14,50)(30,50)(30,66)(14,66), 25.20–30.00) → EN: **YOUR JOB**
- section_chip_top_left_2 (screen, 24.00–30.00) → EN: **WHY**
- brand_chip_top_left (screen, 24.00–30.00) → EN: **SPORT IQ · READ THE BLOCK**

**VO EN:** Your block already covers the line. Your job is the hole it leaves.  

**Transition:** dark_dissolve_0.4s.  **Audio/SFX:** 24.0 s freeze click + ambience ducks -12 dB

## S7 · Rule card + CTA · 30.00–35.00 s

**Camera:** behind_endline_high, target (40,55), FOV 56°, static; frozen pitch blurred behind 80% dark overlay.

**Initial state (key actors):** ball holder BR; H (56,82); RB (48,79); MB (48,70); BR (21,60); ball {'x': 21, 'y': 60, 'z_m': 2.0}. Freeze of master time 24.0 s.

**Overlays:**
- title_card (screen, 30.10–35.00) → EN: **READ THE BLOCK**
- rule_line_1 (screen, 30.50–35.00) → EN: **Block takes line → dig angle**
- rule_line_2 (screen, 31.30–35.00) → EN: **Block takes angle → dig line**
- cta_chip (screen, 32.80–35.00) → EN: **Where would you stand here?**
- section_chip_top_left_2 (screen, 30.00–35.00) → EN: **KEY PRINCIPLE**
- brand_chip_top_left (screen, 30.00–35.00) → EN: **SPORT IQ · READ THE BLOCK**

**VO EN:** Defend the hole the block leaves. Where would you stand here?  

**Transition:** end.  **Audio/SFX:** 30.5 s soft UI tick per rule line

## Risks per scene

- **S4:** Must end in the exact S2 state.
