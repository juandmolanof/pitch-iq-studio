# EP020 — Goal Kicks: Use the Box / Saque de meta: usa el área · storyboard.md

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
| A1 | A | Our goalkeeper (TAKES THE GOAL KICK) | Nuestro arquero (SACA) | 5 | 50 |
| A4 | A | Our left centre-back | Nuestro central izquierdo | 8 | 30 |
| A5 | A | Our right centre-back | Nuestro central derecho | 8 | 70 |
| A6 | A | Our holding midfielder | Nuestro volante de contención | 22 | 50 |
| A2 | A | Our right-back | Nuestro lateral derecho | 22 | 92 |
| A3 | A | Our left-back | Nuestro lateral izquierdo | 22 | 8 |
| A9 | A | Our striker | Nuestro delantero | 50 | 50 |
| B9 | B | Their forward | Su delantero | 19 | 42 |
| B10 | B | Their forward | Su delantero | 19 | 58 |
| B8 | B | Their midfielder on A6 | Su volante sobre A6 | 26 | 50 |
| B7 | B | Their winger | Su extremo | 32 | 78 |
| B11 | B | Their winger | Su extremo | 32 | 22 |
| B4 | B | Their centre-back | Su central | 56 | 50 |

Teams: A = Our team (goal kick) (#2F6BFF); B = Opponent (pressing) (#FF7A1A)
Initial state: {"ball_holder": "A1", "ball_position": {"x": 5.6, "y": 50, "z_m": 0.11}, "positions": "players[].initial_position"}

## S1 · Hook: free time · 00.00–03.50 s

**Camera:** tactical_high, target (20,52), FOV 58°, OPEN TIGHT: frame 0-1.2 s close-up on the key duel (players fill ~35-40% of frame height, ball visible), then pull out to the tactical framing by 2.0 s; then slow push-in 5%.

**Initial state (key actors):** ball holder A1; A1 (5,50); A4 (8,30); A5 (8,70); A2 (22,92); B9 (19,42); B10 (19,58); ball {'x': 5.6, 'y': 50, 'z_m': 0.11}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 00.20 | highlight | A1 | — | — | 3.3 |  |

**Overlays:**
- hook_headline_xl (screen, 00.00–02.50) → EN: **FREE TIME
from the rulebook** · ES: **TIEMPO GRATIS
del reglamento**
- box_outline_white (penalty area, 00.60–03.50)
- section_chip_top_left_2 (screen, 00.00–03.50) → EN: **FREE TIME?** · ES: **¿TIEMPO GRATIS?**
- brand_chip_top_left (screen, 00.00–03.50) → EN: **PITCH IQ · GOAL KICK** · ES: **PITCH IQ · SAQUE DE META**

**VO EN:** Goal kicks give you free time. Do you use it?  
**VO ES:** El saque de meta te regala tiempo. ¿Lo usas?  

**Transition:** cut.  **Audio/SFX:** 0.0 s low stadium ambience bed; 3.2 s short riser 0.3 s

## S2 · Setup: goal kick · 03.50–07.50 s

**Camera:** tactical_high, target (20,52), FOV 58°, static.

**Initial state (key actors):** ball holder A1; A1 (5,50); A4 (8,30); A5 (8,70); A2 (22,92); B9 (19,42); B10 (19,58); ball {'x': 5, 'y': 50, 'z_m': 0.11}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 03.80 | highlight | A5 | — | — | 3.5 |  |

**Overlays:**
- box_outline_white (penalty area, 03.50–07.50)
- label_chip_orange (B9,B10, 04.10–07.50) → EN: **MUST WAIT OUTSIDE** · ES: **DEBEN ESPERAR AFUERA**
- section_chip_top_left_2 (screen, 03.50–07.50) → EN: **THE SETUP** · ES: **EL PUNTO DE PARTIDA**
- brand_chip_top_left (screen, 03.50–07.50) → EN: **PITCH IQ · GOAL KICK** · ES: **PITCH IQ · SAQUE DE META**

**VO EN:** Goal kick. Your centre-backs are split wide, inside the box.  
**VO ES:** Saque de meta. Tus centrales están abiertos, dentro del área.  

**Transition:** cut.  **Audio/SFX:** —

## S3 · A · Long by default · 07.50–14.50 s

**Camera:** tactical_high, target (20,52), FOV 58°, static.

**Initial state (key actors):** ball holder A1; A1 (5,50); A4 (8,30); A5 (8,70); A2 (22,92); B9 (19,42); B10 (19,58); ball {'x': 5, 'y': 50, 'z_m': 0.11}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 07.80 | goal_kick | A1 | — | (5,50) → (52,50) | 2.0 | High long goal kick to the halfway line. |
| 08.10 | attack_the_ball | B4 | — | (56,50) → (53,50) | 1.4 |  |
| 08.10 | challenge_run | A9 | — | (50,50) → (51.5,50) | 1.2 |  |
| 09.80 | aerial_duel | B4 | — | — | 0.4 | Aerial contest; freeze before the outcome. |
| 10.00 | freeze_frame | None | — | — | 4.5 | Hold the frame. No outcome is shown. |

**Overlays:**
- pass_arc_white (A1->(52,50), 07.80–09.80)
- coin_icon_red ((52,50), 10.00–14.50) → EN: **50 / 50** · ES: **50 / 50**
- section_chip_top_left_2 (screen, 07.50–14.50) → EN: **A · LONG** · ES: **A · LARGO**
- brand_chip_top_left (screen, 07.50–14.50) → EN: **PITCH IQ · GOAL KICK** · ES: **PITCH IQ · SAQUE DE META**

**VO EN:** He kicks it long without looking. A fifty-fifty in midfield: it's a coin toss.  
**VO ES:** Saca largo sin mirar. Balón dividido en el medio: es una moneda al aire.  

**Transition:** rewind_effect.  **Audio/SFX:** 7.8 s long kick; 10.0 s freeze click + short negative tone

## S4 · Reset: same start · 14.50–16.50 s

**Camera:** tactical_high, target (20,52), FOV 58°, ease back to the setup framing.

**Initial state (key actors):** ball holder None; A1 (5,50); A4 (8,30); A5 (8,70); A2 (22,92); B9 (19,42); B10 (19,58); ball {'x': 52, 'y': 50, 'z_m': 0.11}

**Rewind restore:** ends exactly on `restore_state_at_end` (master time 0.0 s).

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 14.50 | rewind | None | — | — | 2.0 | Reverse the previous motion at ~4x with rewind treatment (desaturate 40%, chevrons) and end EXACTLY on restore_state_at_end (state at master time 0.0 s). |

**Overlays:**
- rewind_chevrons_center (screen, 14.50–16.50) → EN: **SAME START** · ES: **MISMO INICIO**
- section_chip_top_left_2 (screen, 14.50–16.50) → EN: **RESET** · ES: **MISMO INICIO**
- brand_chip_top_left (screen, 14.50–16.50) → EN: **PITCH IQ · GOAL KICK** · ES: **PITCH IQ · SAQUE DE META**

**VO EN:** Same start.  
**VO ES:** Mismo inicio.  

**Transition:** cut.  **Audio/SFX:** 14.5 s rewind whoosh (original/licensed)

## S5 · B · Short, inside the box · 16.50–24.50 s

**Camera:** tactical_high, target (20,52), FOV 58°, static.

**Initial state (key actors):** ball holder A1; A1 (5,50); A4 (8,30); A5 (8,70); A2 (22,92); B9 (19,42); B10 (19,58); ball {'x': 5.6, 'y': 50, 'z_m': 0.11}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 16.80 | press_after_kick | B10 | — | (19,58) → (13,64) | 1.3 | B10 may only enter the box once the ball is in play. |
| 16.80 | press_after_kick | B9 | — | (19,42) → (14,50) | 1.3 |  |
| 16.80 | goal_kick | A1 | A5 | (5,50) → (8,70) | 0.8 | Short goal kick to A5 inside the box. Ball in play when kicked and clearly moves. |
| 18.10 | pass_ground | A5 | A2 | (8,70) → (22,92) | 0.9 | A5 plays out to A2 before B10 arrives. |
| 19.10 | freeze_frame | None | — | — | 5.4 | Freeze with A2 on the ball and space ahead. |

**Overlays:**
- box_outline_white (penalty area, 16.50–24.50)
- pass_line_solid_white (A1->A5, 16.80–17.60)
- pass_line_solid_white (A5->A2, 18.10–19.00)
- label_chip_green_check (A2, 19.10–24.50) → EN: **TIME TO PLAY** · ES: **TIEMPO PARA JUGAR**
- section_chip_top_left_2 (screen, 16.50–24.50) → EN: **B · USE THE BOX** · ES: **B · USA EL ÁREA**
- brand_chip_top_left (screen, 16.50–24.50) → EN: **PITCH IQ · GOAL KICK** · ES: **PITCH IQ · SAQUE DE META**

**VO EN:** Now he plays short, inside the box. Their forwards had to wait outside, so your centre-back has time to play.  
**VO ES:** Ahora juega corto, dentro del área. Sus delanteros tuvieron que esperar afuera, así que tu central tiene tiempo para jugar.  

**Transition:** flash_to_freeze.  **Audio/SFX:** 16.8 s short pass; 18.1 s pass kick; 19.1 s freeze click

## S6 · Why: Law 16 · 24.50–30.50 s

**Camera:** tactical_high, target (20,52), FOV 58°, slow 6-degree orbit.

**Initial state (key actors):** ball holder None; A1 (5,50); A4 (8,30); A5 (8,70); A2 (22,92); B9 (19,42); B10 (19,58); ball {'x': 5.0, 'y': 50.0, 'z_m': 0.11}. Freeze of master time 16.8 s.

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 24.70 | highlight | B10 | — | — | 5.5 | Distance B10 -> A5 drawn. |

**Overlays:**
- box_outline_white (penalty area, 24.70–30.50)
- distance_bar_green (B10->A5, 25.10–30.50) → EN: **YOUR TIME** · ES: **TU TIEMPO**
- source_chip_small (screen, 26.10–30.50) → EN: **IFAB Law 16** · ES: **Regla 16 IFAB**
- section_chip_top_left_2 (screen, 24.50–30.50) → EN: **WHY** · ES: **POR QUÉ**
- brand_chip_top_left (screen, 24.50–30.50) → EN: **PITCH IQ · GOAL KICK** · ES: **PITCH IQ · SAQUE DE META**

**VO EN:** Law sixteen: opponents stay outside the box until the ball is kicked and moves. That distance is your time.  
**VO ES:** Regla dieciséis: los rivales fuera del área hasta que se patea. Esa distancia es tu tiempo.  

**Transition:** dark_dissolve_0.4s.  **Audio/SFX:** 24.5 s freeze click + ambience ducks -12 dB

## S7 · Rule card + CTA · 30.50–39.00 s

**Camera:** tactical_high, target (20,52), FOV 58°, static; frozen pitch blurred behind 80% dark overlay.

**Initial state (key actors):** ball holder A2; A1 (5,50); A4 (8,30); A5 (8,70); A2 (22,92); B9 (14,50); B10 (13,64); ball {'x': 22, 'y': 92, 'z_m': 0.11}. Freeze of master time 24.5 s.

**Overlays:**
- title_card (screen, 30.60–39.00) → EN: **USE THE BOX** · ES: **USA EL ÁREA**
- rule_line_1 (screen, 31.00–39.00) → EN: **Split wide inside the box** · ES: **Ábranse dentro del área**
- rule_line_2 (screen, 31.80–39.00) → EN: **They wait outside: use the time** · ES: **Ellos esperan afuera: usa el tiempo**
- cta_chip (screen, 33.30–35.50) → EN: **Short or long: what does your team do?** · ES: **¿Corto o largo: qué hace tu equipo?**
- follow_cta_card (screen, 35.50–39.00) → EN: **FOLLOW · NEW PLAY MON · WED · FRI** · ES: **SÍGUENOS · JUGADA NUEVA LUN · MIÉ · VIE**
- section_chip_top_left_2 (screen, 30.50–39.00) → EN: **KEY PRINCIPLE** · ES: **PRINCIPIO CLAVE**
- brand_chip_top_left (screen, 30.50–39.00) → EN: **PITCH IQ · GOAL KICK** · ES: **PITCH IQ · SAQUE DE META**

**VO EN:** Split wide inside the box. Short or long: what does your team do? Follow for a new play every Monday, Wednesday and Friday.  
**VO ES:** Ábranse dentro del área. ¿Corto o largo: qué hace tu equipo? Síguenos: una jugada nueva cada lunes, miércoles y viernes.  

**Transition:** end.  **Audio/SFX:** 31.0 s soft UI tick per rule line

## Risks per scene

- **S4:** Must end in the exact S2 state.
