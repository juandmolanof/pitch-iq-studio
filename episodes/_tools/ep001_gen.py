import json, math, sys

OUT = sys.argv[1]

PITCH_M = (105.0, 68.0)
def dist_m(a, b):
    return math.hypot((a[0]-b[0])*PITCH_M[0]/100, (a[1]-b[1])*PITCH_M[1]/100)

teams = [
    {"id": "A", "name_en": "Attacking team (in possession)", "name_es": "Equipo atacante (con balón)",
     "kit_primary": "#2F6BFF", "kit_secondary": "#FFFFFF", "attack_direction": "+x"},
    {"id": "D", "name_en": "Defending team", "name_es": "Equipo defensor",
     "kit_primary": "#FF7A1A", "kit_secondary": "#1A1A1A", "attack_direction": "-x"},
]

def P(id, team, en, es, x, y, notes=""):
    d = {"id": id, "team": team, "role_en": en, "role_es": es, "initial_position": {"x": x, "y": y}}
    if notes: d["notes"] = notes
    return d

players = [
    P("A1", "A", "Goalkeeper", "Arquero", 6, 50),
    P("A2", "A", "Left-back", "Lateral izquierdo", 48, 10),
    P("A4", "A", "Centre-back (on the ball, passer 1)", "Central (con balón, pasador 1)", 36, 42),
    P("A5", "A", "Centre-back", "Central", 34, 62),
    P("A3", "A", "Right-back", "Lateral derecho", 50, 90),
    P("A6", "A", "Holding midfielder", "Mediocampista de contención", 42, 52),
    P("A10", "A", "Left central midfielder", "Mediocampista interior izquierdo", 55, 32),
    P("A8", "A", "Right central midfielder (THE THIRD MAN)", "Mediocampista interior derecho (EL TERCER HOMBRE)", 48, 60),
    P("A7", "A", "Left winger", "Extremo izquierdo", 70, 12),
    P("A9", "A", "Striker (layoff player 2)", "Delantero centro (descarga, jugador 2)", 64, 48),
    P("A11", "A", "Right winger", "Extremo derecho", 70, 88),
    P("D1", "D", "Goalkeeper", "Arquero", 98, 50),
    P("D2", "D", "Full-back (their right, our left side of screen)", "Lateral", 72, 14),
    P("D4", "D", "Centre-back", "Central", 71, 30),
    P("D5", "D", "Centre-back marking A9", "Central que marca a A9", 68, 46),
    P("D3", "D", "Centre-back", "Central", 70, 64),
    P("D12", "D", "Full-back", "Lateral", 72, 86),
    P("D7", "D", "Wide midfielder", "Volante externo", 54, 20),
    P("D8", "D", "Central midfielder", "Mediocampista central", 54, 36),
    P("D6", "D", "Central midfielder marking A8 (ball-watcher)", "Mediocampista que marca a A8 (mira el balón)", 51, 57),
    P("D11", "D", "Wide midfielder", "Volante externo", 55, 80),
    P("D9", "D", "Forward", "Delantero", 44, 34),
    P("D10", "D", "Forward", "Delantero", 46, 52),
]
PIDS = {p["id"] for p in players}
INIT = {p["id"]: dict(p["initial_position"]) for p in players}

def ev(t, type, actor, frm=None, to=None, dur=None, target=None, notes=""):
    e = {"time_sec": t, "type": type, "actor_id": actor}
    if target: e["target_id"] = target
    if frm is not None: e["from"] = {"x": frm[0], "y": frm[1]}
    if to is not None: e["to"] = {"x": to[0], "y": to[1]}
    if dur is not None: e["duration_sec"] = dur
    e["notes"] = notes
    return e

def ov(s, e, type, en, es, target):
    return {"start_sec": s, "end_sec": e, "type": type, "text_en": en, "text_es": es, "target": target}

def state(pos=None, holder="A4", ball=None, extra=None):
    p = {k: dict(v) for k, v in INIT.items()}
    if pos:
        for k, v in pos.items(): p[k] = {"x": v[0], "y": v[1]}
    s = {"positions": p, "ball_holder": holder}
    if ball: s["ball_position"] = {"x": ball[0], "y": ball[1], "z_m": ball[2] if len(ball) > 2 else 0.11}
    if extra: s.update(extra)
    return s

CAM_TACT = {"type": "tactical_high", "position_desc": "Behind and above the attacking team, ~30 m behind the target, 25 m high, looking toward +x",
            "target": {"x": 50, "y": 50}, "fov_deg_vertical": 58, "movement": "static"}

scenes = []

# S1 HOOK 0.0-3.0
scenes.append({
 "id": "S1", "name": "Hook: the pass that looks open", "start_sec": 0.0, "end_sec": 3.0,
 "camera": {**CAM_TACT, "target": {"x": 46, "y": 52}, "movement": "slow push-in 6% over the scene"},
 "initial_state": state(),
 "events": [
   ev(0.0, "idle_scan", "A4", notes="A4 on the ball, head up, body open to the right. Small touch to (36.5,42.5) at 0.8 s."),
   ev(0.8, "dribble_touch", "A4", (36, 42), (36.5, 42.5), 0.4, notes="Ball stays at A4's feet."),
   ev(0.0, "jog", "A8", (48, 60), (48, 60), 3.0, notes="A8 stands still, calls for the ball (arm raise at 1.2 s)."),
   ev(0.0, "shadow_mark", "D6", (51, 57), (51, 57), 3.0, notes="D6 stays goal-side and slightly ball-side of A8, inside the A4->A8 lane. Body half-open to ball."),
 ],
 "overlays": [
   ov(0.3, 3.0, "pass_line_dashed_white", "", "", "A4->A8"),
   ov(0.6, 3.0, "label_chip_question", "OPEN?", "¿LIBRE?", "A8"),
   ov(0.0, 35.0, "brand_chip_top_left", "PITCH IQ · THIRD-MAN RUN", "PITCH IQ · EL TERCER HOMBRE", "screen"),
 ],
 "voiceover_en": "That pass looks open. It isn't.",
 "voiceover_es": "Ese pase parece libre. No lo está.",
 "caption_cues_en": [{"start_sec": 0.2, "end_sec": 1.6, "text": "That pass looks open."}, {"start_sec": 1.6, "end_sec": 2.9, "text": "It isn't."}],
 "caption_cues_es": [{"start_sec": 0.2, "end_sec": 1.7, "text": "Ese pase parece libre."}, {"start_sec": 1.7, "end_sec": 2.9, "text": "No lo está."}],
 "transition": "cut",
 "sfx": [{"time_sec": 0.0, "desc": "low stadium ambience bed starts"}, {"time_sec": 2.7, "desc": "short tension riser (0.3 s)"}],
})

# S2 ERROR 3.0-8.0
scenes.append({
 "id": "S2", "name": "Error: direct pass intercepted", "start_sec": 3.0, "end_sec": 8.0,
 "camera": {**CAM_TACT, "target": {"x": 46, "y": 55}, "movement": "follow ball, 0.15 s lag"},
 "initial_state": state(pos={"A4": (36.5, 42.5)}, ball=(37.1, 43.0)),
 "events": [
   ev(4.0, "pass_ground", "A4", (37.1, 43.0), (48, 60), 0.9, target="A8", notes="Intended target A8. Ball never arrives: intercepted at 4.8 s at (46,57)."),
   ev(4.0, "step_to_intercept", "D6", (51, 57), (46, 57), 0.8, notes="D6 reads the pass, steps across the lane."),
   ev(4.8, "interception", "D6", (46, 57), (46, 57), 0.0, target="A4", notes="Ball stops at D6's feet. New ball holder: D6. Playback 0.5x from 4.6 to 5.2 s of master time (speed ramp is visual only; master timeline unchanged)."),
   ev(5.2, "counter_carry", "D6", (46, 57), (40, 55), 1.6, notes="D6 carries toward A's goal (-x). Ball at D6's feet."),
   ev(5.2, "counter_run", "D10", (46, 52), (36, 50), 1.6, notes="D10 attacks the space."),
   ev(5.0, "recovery_run", "A8", (48, 60), (44, 58), 1.8, notes="A8 too late."),
   ev(5.0, "recovery_run", "A6", (42, 52), (39, 52), 1.8),
 ],
 "overlays": [
   ov(4.0, 4.8, "pass_line_solid_white", "", "", "A4->(46,57)"),
   ov(4.8, 8.0, "red_x_icon_and_ring", "INTERCEPTED", "INTERCEPTADO", "D6"),
   ov(4.8, 8.0, "label_chip_red", "MARKER", "MARCADOR", "D6"),
 ],
 "voiceover_en": "His marker reads it, steps in, and the ball is gone.",
 "voiceover_es": "Su marcador lo lee, se anticipa y perdiste el balón.",
 "caption_cues_en": [{"start_sec": 3.3, "end_sec": 5.2, "text": "His marker reads it, steps in,"}, {"start_sec": 5.2, "end_sec": 7.0, "text": "and the ball is gone."}],
 "caption_cues_es": [{"start_sec": 3.3, "end_sec": 5.3, "text": "Su marcador lo lee, se anticipa"}, {"start_sec": 5.3, "end_sec": 7.0, "text": "y perdiste el balón."}],
 "transition": "rewind_effect",
 "sfx": [{"time_sec": 4.0, "desc": "pass kick"}, {"time_sec": 4.8, "desc": "interception thud + negative 'buzz' (short, not a referee whistle)"}],
})

# S3 REWIND 8.0-10.5
scenes.append({
 "id": "S3", "name": "Rewind to the decision moment", "start_sec": 8.0, "end_sec": 10.5,
 "camera": {**CAM_TACT, "target": {"x": 46, "y": 52}, "movement": "eases back to S1 framing"},
 "initial_state": state(pos={"D6": (40, 55), "D10": (36, 50), "A8": (44, 58), "A6": (39, 52), "A4": (36.5, 42.5)}, holder="D6", ball=(40.6, 55.0)),
 "events": [
   ev(8.0, "rewind", "ALL", notes="Play all motion from 6.8 s back to 3.0 s in reverse at ~1.7x, with rewind visual treatment (desaturate 40%, scanlines, chevron icon). Ends at 10.5 s holding EXACTLY the restore_state."),
 ],
 "restore_state_at_end": state(pos={"A4": (36.5, 42.5)}, ball=(37.1, 43.0), extra={"restored_from_time_sec": 3.0}),
 "overlays": [
   ov(8.0, 10.5, "rewind_chevrons_center", "REWIND", "RETROCEDAMOS", "screen"),
 ],
 "voiceover_en": "Let's rewind.",
 "voiceover_es": "Retrocedamos.",
 "caption_cues_en": [{"start_sec": 8.3, "end_sec": 10.0, "text": "Let's rewind."}],
 "caption_cues_es": [{"start_sec": 8.3, "end_sec": 10.0, "text": "Retrocedamos."}],
 "transition": "cut",
 "sfx": [{"time_sec": 8.0, "desc": "tape-rewind whoosh (original/licensed)"}],
})

# S4 SETUP 10.5-15.5
scenes.append({
 "id": "S4", "name": "Setup: striker drops, drags his centre-back", "start_sec": 10.5, "end_sec": 15.5,
 "camera": {**CAM_TACT, "target": {"x": 56, "y": 52}, "movement": "slow pan forward to frame A4, A9, A8, D5, D6 and the gap"},
 "initial_state": state(pos={"A4": (36.5, 42.5)}, ball=(37.1, 43.0)),
 "events": [
   ev(10.6, "check_short", "A9", (64, 48), (57.5, 47), 1.4, notes="A9 drops toward the ball, back to goal, showing for feet."),
   ev(10.7, "follow_tight", "D5", (68, 46), (61, 46.5), 1.5, notes="D5 follows A9 out of the back line. This opens the gap behind."),
   ev(10.6, "body_orientation", "D6", (51, 57), (51, 57), 4.9, notes="D6 turns hips and head toward the ball (A4). He keeps A8 in peripheral vision only."),
   ev(12.5, "feint", "A8", (48, 60), (47.5, 60.5), 0.6, notes="A8 takes a small step back toward own goal to sell 'I want it short'. Returns to (48,60) by 13.6 s."),
   ev(13.1, "feint_return", "A8", (47.5, 60.5), (48, 60), 0.5),
 ],
 "overlays": [
   ov(10.6, 15.5, "label_chip_white", "STRIKER", "DELANTERO", "A9"),
   ov(11.0, 15.5, "label_chip_orange", "THEIR CENTRE-BACK", "SU CENTRAL", "D5"),
   ov(12.2, 19.0, "ground_zone_green_translucent", "SPACE", "ESPACIO", "polygon:(62,50)(70,50)(70,62)(62,62)"),
   ov(12.0, 15.5, "follow_arrow_orange", "", "", "D5 path"),
 ],
 "voiceover_en": "Same moment. This time, the striker drops short and drags his centre-back with him.",
 "voiceover_es": "Mismo momento. Ahora el delantero baja a recibir y arrastra a su central.",
 "caption_cues_en": [{"start_sec": 10.6, "end_sec": 11.6, "text": "Same moment."}, {"start_sec": 11.6, "end_sec": 13.5, "text": "This time, the striker drops short"}, {"start_sec": 13.5, "end_sec": 15.3, "text": "and drags his centre-back with him."}],
 "caption_cues_es": [{"start_sec": 10.6, "end_sec": 11.6, "text": "Mismo momento."}, {"start_sec": 11.6, "end_sec": 13.5, "text": "Ahora el delantero baja a recibir"}, {"start_sec": 13.5, "end_sec": 15.3, "text": "y arrastra a su central."}],
 "transition": "cut",
 "sfx": [],
})

# S5 EXECUTION 15.5-19.0
scenes.append({
 "id": "S5", "name": "Execution: into feet, one-touch layoff, third man arrives", "start_sec": 15.5, "end_sec": 19.0,
 "camera": {**CAM_TACT, "target": {"x": 58, "y": 53}, "movement": "follow ball, 0.15 s lag; optional 0.6x speed ramp 16.4-17.7 s (visual only)"},
 "initial_state": state(pos={"A4": (36.5, 42.5), "A9": (57.5, 47), "D5": (61, 46.5)}, ball=(37.1, 43.0)),
 "events": [
   ev(15.5, "pass_ground", "A4", (37.1, 43.0), (57.0, 47.0), 1.1, target="A9", notes="Pass 1, firm into A9's feet. Arrives 16.6 s."),
   ev(15.5, "third_man_run", "A8", (48, 60), (63.5, 57.2), 2.1, notes="Starts as A4 strikes the ball. Curved path behind D6's back: via (55,60.5). Arrives 17.6 s. ~7.8 m/s."),
   ev(16.65, "layoff_one_touch", "A9", (57.0, 47.0), (63.8, 57.2), 0.9, target="A8", notes="Pass 2: first-time 'set' into A8's path. At this instant A8 is at ~(56.5,60.4), level with/behind the ball (x=57) -> onside."),
   ev(16.7, "late_turn", "D5", (61, 46.5), (62, 47.5), 0.8, notes="D5 tight on A9's back; cannot turn in time."),
   ev(17.2, "late_turn_chase", "D6", (51, 57), (57, 58.5), 1.6, notes="D6 only reacts after the layoff. Too late."),
   ev(17.6, "receive_facing_goal", "A8", (63.5, 57.2), (63.8, 57.2), 0.0, notes="A8 receives on the move, open body, facing +x. New ball holder: A8."),
   ev(17.6, "carry", "A8", (63.8, 57.2), (70, 56), 1.4, notes="Carry forward."),
   ev(17.3, "step_up", "D3", (70, 64), (72, 59), 1.7, notes="D3 shifts across to cover."),
   ev(17.3, "shift", "D4", (71, 30), (73, 40), 1.7),
 ],
 "overlays": [
   ov(15.5, 19.0, "number_badge", "1", "1", "A4"),
   ov(16.6, 19.0, "number_badge", "2", "2", "A9"),
   ov(15.6, 19.0, "number_badge_green_with_label", "3 THIRD MAN", "3 TERCER HOMBRE", "A8"),
   ov(15.5, 19.0, "run_line_dashed_green", "", "", "A8 path"),
   ov(15.5, 16.6, "pass_line_solid_white", "", "", "A4->A9"),
   ov(16.65, 17.6, "pass_line_solid_green", "", "", "A9->A8"),
 ],
 "voiceover_en": "Pass into his feet. One touch, into the runner.",
 "voiceover_es": "Pase al pie. Descarga de primera para el que llega.",
 "caption_cues_en": [{"start_sec": 15.6, "end_sec": 16.6, "text": "Pass into his feet."}, {"start_sec": 16.6, "end_sec": 18.6, "text": "One touch, into the runner."}],
 "caption_cues_es": [{"start_sec": 15.6, "end_sec": 16.6, "text": "Pase al pie."}, {"start_sec": 16.6, "end_sec": 18.6, "text": "Descarga de primera para el que llega."}],
 "transition": "continuous",
 "sfx": [{"time_sec": 15.5, "desc": "pass kick"}, {"time_sec": 16.65, "desc": "one-touch kick (lighter)"}, {"time_sec": 17.6, "desc": "first touch + crowd rise"}],
})

# S6 FINISH 19.0-23.5
scenes.append({
 "id": "S6", "name": "Finish: third man attacks the space", "start_sec": 19.0, "end_sec": 23.5,
 "camera": {**CAM_TACT, "target": {"x": 82, "y": 52}, "movement": "follow A8, ease to box framing by 20.0 s"},
 "initial_state": state(pos={"A4": (36.5, 42.5), "A9": (57.5, 47), "D5": (62, 47.5), "A8": (70, 56), "D6": (57, 58.5), "D3": (72, 59), "D4": (73, 40)}, holder="A8", ball=(70.7, 55.9)),
 "events": [
   ev(19.0, "carry", "A8", (70, 56), (79, 53.6), 1.2, notes="Fast carry toward the D-box edge."),
   ev(19.0, "close_down", "D3", (72, 59), (80.5, 56), 1.2, notes="D3 closes, arrives late."),
   ev(19.0, "spin_run", "A9", (57.5, 47), (72, 44), 1.8, notes="A9 spins and runs as support option."),
   ev(19.0, "recovery", "D5", (62, 47.5), (74, 45), 1.8),
   ev(20.3, "shot_ground", "A8", (79.5, 53.6), (100, 46.5), 0.7, notes="Low shot to far post side (goal y range 44.6-55.4). Arrives 21.0 s."),
   ev(20.4, "dive", "D1", (98, 50), (98.5, 47.6), 0.5, notes="Full stretch, does not reach."),
   ev(21.0, "goal", "A8", (100, 46.5), (100, 46.5), 0.3, notes="Ball crosses the goal line at (100,46.5) and settles in the net (visual only, behind the line). Hold wide shot until 23.5 s. Goal is illustrative of the advantage created, not a guaranteed outcome."),
 ],
 "overlays": [
   ov(19.0, 20.8, "label_chip_green", "FACING GOAL", "DE FRENTE AL ARCO", "A8"),
 ],
 "voiceover_en": "The third man arrives facing goal, in space nobody was guarding.",
 "voiceover_es": "El tercer hombre recibe de frente, en un espacio que nadie cuidaba.",
 "caption_cues_en": [{"start_sec": 19.1, "end_sec": 20.8, "text": "The third man arrives facing goal,"}, {"start_sec": 20.8, "end_sec": 22.8, "text": "in space nobody was guarding."}],
 "caption_cues_es": [{"start_sec": 19.1, "end_sec": 20.9, "text": "El tercer hombre recibe de frente,"}, {"start_sec": 20.9, "end_sec": 23.2, "text": "en un espacio que nadie cuidaba."}],
 "transition": "flash_to_freeze",
 "sfx": [{"time_sec": 20.3, "desc": "shot strike"}, {"time_sec": 21.0, "desc": "net ripple + crowd swell (original/licensed)"}],
})

# S7 WHY 23.5-29.0
scenes.append({
 "id": "S7", "name": "Why it worked: freeze at the layoff", "start_sec": 23.5, "end_sec": 29.0,
 "camera": {**CAM_TACT, "target": {"x": 55, "y": 54}, "movement": "slow 8-degree orbit to the right around target over the scene"},
 "initial_state": state(pos={"A4": (36.5, 42.5), "A9": (57.0, 47.0), "D5": (61.2, 46.7), "A8": (56.5, 60.4), "D6": (51, 57)}, holder="A9", ball=(57.0, 47.0),
                        extra={"freeze_of_master_time_sec": 16.65, "note": "Static freeze of the exact state at 16.65 s (layoff instant). Desaturate background 30%."}),
 "events": [
   ev(23.6, "highlight", "D6", notes="Vision cone from D6 pointing at the ball (A9), red-orange, 50 deg."),
   ev(24.8, "highlight", "A8", notes="Replay A8's run path as a glowing green line drawn behind D6's back."),
   ev(26.2, "highlight", "A4", notes="Draw triangle A4-A9-A8 in white, 3 numbered badges pulse in order 1,2,3."),
 ],
 "overlays": [
   ov(23.6, 29.0, "vision_cone", "WATCHING THE BALL", "MIRANDO EL BALÓN", "D6"),
   ov(24.8, 29.0, "run_line_glow_green", "BLIND SIDE", "A SU ESPALDA", "A8 path"),
   ov(26.2, 29.0, "triangle_white", "", "", "A4,A9,A8"),
 ],
 "voiceover_en": "His marker was watching the ball. The run happened behind him.",
 "voiceover_es": "Su marcador miraba el balón. La carrera pasó a su espalda.",
 "caption_cues_en": [{"start_sec": 23.7, "end_sec": 25.8, "text": "His marker was watching the ball."}, {"start_sec": 25.8, "end_sec": 28.2, "text": "The run happened behind him."}],
 "caption_cues_es": [{"start_sec": 23.7, "end_sec": 25.8, "text": "Su marcador miraba el balón."}, {"start_sec": 25.8, "end_sec": 28.2, "text": "La carrera pasó a su espalda."}],
 "transition": "dark_dissolve_0.4s",
 "sfx": [{"time_sec": 23.5, "desc": "freeze 'click' + ambience ducks -12 dB"}],
})

# S8 RULE 29.0-35.0
scenes.append({
 "id": "S8", "name": "Rule card + CTA", "start_sec": 29.0, "end_sec": 35.0,
 "camera": {**CAM_TACT, "target": {"x": 55, "y": 54}, "movement": "static, frozen pitch blurred behind dark overlay (80%)"},
 "initial_state": state(pos={"A4": (36.5, 42.5), "A9": (57.0, 47.0), "D5": (61.2, 46.7), "A8": (56.5, 60.4), "D6": (51, 57)}, holder="A9", ball=(57.0, 47.0),
                        extra={"freeze_of_master_time_sec": 16.65}),
 "events": [],
 "overlays": [
   ov(29.2, 35.0, "title_card", "THE THIRD-MAN RUN", "EL TERCER HOMBRE", "screen"),
   ov(29.8, 35.0, "rule_line_1", "1  Pass into feet", "1  Pase al pie", "screen"),
   ov(30.2, 35.0, "rule_line_2", "2  One-touch layoff", "2  Descarga de primera", "screen"),
   ov(30.6, 35.0, "rule_line_3", "3  Run on the blind side", "3  Desmarque a la espalda", "screen"),
   ov(33.0, 35.0, "cta_chip", "Follow for more", "Síguenos para más", "screen"),
 ],
 "voiceover_en": "Can't reach him directly? Reach him through someone. That's the third-man run.",
 "voiceover_es": "¿No le llega el pase directo? Encuéntralo a través de otro. Eso es el tercer hombre.",
 "caption_cues_en": [{"start_sec": 29.2, "end_sec": 30.8, "text": "Can't reach him directly?"}, {"start_sec": 30.8, "end_sec": 32.6, "text": "Reach him through someone."}, {"start_sec": 32.6, "end_sec": 34.6, "text": "That's the third-man run."}],
 "caption_cues_es": [{"start_sec": 29.2, "end_sec": 30.9, "text": "¿No le llega el pase directo?"}, {"start_sec": 30.9, "end_sec": 32.7, "text": "Encuéntralo a través de otro."}, {"start_sec": 32.7, "end_sec": 34.7, "text": "Eso es el tercer hombre."}],
 "transition": "end",
 "sfx": [{"time_sec": 29.2, "desc": "soft UI 'tick' per rule line (3 ticks at 29.8, 30.2, 30.6)"}],
})

SECTION = {"S1": ("THE MISTAKE", "EL ERROR"), "S2": ("THE MISTAKE", "EL ERROR"), "S3": ("REWIND", "RETROCEDAMOS"),
           "S4": ("THE FIX", "LA SOLUCIÓN"), "S5": ("THE FIX", "LA SOLUCIÓN"), "S6": ("THE FIX", "LA SOLUCIÓN"),
           "S7": ("WHY IT WORKS", "POR QUÉ FUNCIONA"), "S8": ("KEY PRINCIPLE", "PRINCIPIO CLAVE")}
for sc in scenes:
    en, es = SECTION[sc["id"]]
    sc["overlays"].append(ov(sc["start_sec"], sc["end_sec"], "section_chip_top_left_2", en, es, "screen"))

prod = {
 "episode_id": "EP001",
 "title_en": "The Third-Man Run",
 "title_es": "El tercer hombre",
 "status": "DRAFT_PENDING_CODEX_CALENDAR_REVIEW",
 "version": "v02",
 "sport": "football (soccer)",
 "duration_sec": 35.0,
 "fps": 30, "width": 1080, "height": 1920,
 "coordinate_system": {
   "units": "normalized 0-100",
   "x": "longitudinal: 0 = attacking team's own goal line, 100 = opponent goal line (team A attacks toward +x)",
   "y": "transversal: 0 = left touchline, 100 = right touchline, as seen by team A facing its attacking direction",
   "origin": "corner where team A's own goal line meets the left touchline",
   "pitch_size_m": {"length": 105, "width": 68},
   "conversion": "x_m = x*1.05, y_m = y*0.68",
   "goal_mouth_y_range": [44.62, 55.38],
   "z": "ball height in metres where given (z_m); ground passes z_m = 0.11 (ball radius)"
 },
 "teams": teams,
 "players": players,
 "initial_ball_state": {"holder": "A4", "position": {"x": 36.6, "y": 42.6, "z_m": 0.11}},
 "scenes": scenes,
 "audio": {
   "voiceover": {
     "en": {"style": "calm, confident coach; not shouty; ~150 wpm with breathing pauses", "accent": "international English (neutral UK/US)", "source_status": "PENDING: choose licensed TTS or human VO; document licence in licenses/"},
     "es": {"style": "mismo tono, cercano y claro; ~150 ppm", "accent": "español latinoamericano neutro (sin voseo, 'arco', 'balón')", "source_status": "PENDING: misma condición de licencia"},
     "pronunciation": [{"term": "layoff", "note": "LAY-off"}, {"term": "descarga", "note": "des-CAR-ga"}],
     "word_count": {"en": None, "es": None}
   },
   "music": {"suggestion": "minimal tense pulse 0-8 s, lift at 15.5 s, resolve at 21.0 s, low pad under rule card", "status": "PENDING: original or commercially licensed; none selected; do not use platform-only trending audio in the master"},
   "sfx_status": "PENDING: original (synthesised) or licensed library; list each file in licenses/",
   "mix_target": "-14 LUFS integrated, true peak <= -1.5 dBTP; VO ducks music by 8-10 dB"
 },
 "assets": {
   "required": [
     {"name": "3D/2.5D pitch + stadium", "status": "to be built in engine/ (original)"},
     {"name": "player rig with run/pass/shot/dive animations, team colours from teams[]", "status": "to be built (original)"},
     {"name": "font", "status": "PENDING choice: open-licence (e.g. OFL family) - record licence in licenses/"},
     {"name": "PITCH IQ brand chip", "status": "text only; name not yet trademark-checked (see brief)"}
   ],
   "do_not_use": ["broadcast footage", "club crests", "real player likenesses or names", "third-party voices or music"]
 },
 "qa_checks": [
   "JSON validates against docs/PRODUCTION_CONTRACT.md; every actor_id/target_id exists in players (null = system event such as rewind/highlight)",
   "All positions within 0-100; goal mouth y 44.62-55.38",
   "Scenes are contiguous and non-overlapping, 0.0 to 35.0 s",
   "Every event time is inside its scene; ball never teleports (holder changes only via pass/interception/receive events)",
   "S3 rewind ends exactly on restore_state_at_end (= S2 initial_state)",
   "A8 is level with or behind the ball at the layoff instant 16.65 s -> onside",
   "EN and ES masters share identical animation timeline; only VO, captions, overlays text differ",
   "No mixed language in any final file (captions, chips, CTA, thumbnail)",
   "Captions max 2 lines, max ~32 chars/line, safe area: keep text between y=250 px and y=1500 px",
   "Caption cues are provisional; re-align to the real VO waveform before render",
   "Colour pair blue/orange is distinguishable for common colour-vision deficiencies; red/green meaning also carried by icons (X, check) and text"
 ]
}

# word counts
for lang in ("en", "es"):
    prod["audio"]["voiceover"]["word_count"][lang] = sum(len(s[f"voiceover_{lang}"].split()) for s in scenes)

sys.path.insert(0, __import__("os").path.dirname(__file__))
from contract import normalize, repo_validate
REPO = sys.argv[2] if len(sys.argv) > 2 else None
prod_out = normalize(prod)
json.dump(prod_out, open(OUT, "w"), ensure_ascii=False, indent=2)
if REPO: print(repo_validate(prod_out, REPO))

# ---------------- validation
errs = []
prev_end = 0.0
for s in scenes:
    if abs(s["start_sec"] - prev_end) > 1e-6: errs.append(f"{s['id']} not contiguous")
    prev_end = s["end_sec"]
    for e in s["events"]:
        if not (s["start_sec"] <= e["time_sec"] <= s["end_sec"]): errs.append(f"{s['id']} event {e['type']} time out of scene")
        if e["actor_id"] != "ALL" and e["actor_id"] not in PIDS: errs.append(f"bad actor {e['actor_id']}")
        if "target_id" in e and e["target_id"] not in PIDS: errs.append(f"bad target {e['target_id']}")
        for k in ("from", "to"):
            if k in e:
                x, y = e[k]["x"], e[k]["y"]
                if not (0 <= x <= 102 and 0 <= y <= 100): errs.append(f"{s['id']} {e['type']} {k} out of range")
        if "duration_sec" in e and e["time_sec"] + e["duration_sec"] > s["end_sec"] + 1e-6 and e["type"] not in ():
            errs.append(f"{s['id']} {e['type']} {e['actor_id']} runs past scene end")
    for lang in ("en", "es"):
        cues = s[f"caption_cues_{lang}"]
        for c in cues:
            if not (s["start_sec"] <= c["start_sec"] < c["end_sec"] <= s["end_sec"]): errs.append(f"{s['id']} cue out of scene: {c['text']}")
            if len(c["text"]) > 64: errs.append(f"cue too long: {c['text']}")
        for a, b in zip(cues, cues[1:]):
            if b["start_sec"] < a["end_sec"]: errs.append(f"{s['id']} cue overlap {lang}")
    for o in s["overlays"]:
        if o["start_sec"] < s["start_sec"]: errs.append(f"{s['id']} overlay starts before scene")
if abs(prev_end - prod["duration_sec"]) > 1e-6: errs.append("duration mismatch")
# continuity: end positions of moves in scene N should match initial_state of N+1 for movers
for a, b in zip(scenes, scenes[1:]):
    if b["id"] == "S4" or a["id"] == "S2":  # S2->S3 handled by rewind, S3->S4 via restore
        pass
    last = {}
    for e in sorted(a["events"], key=lambda e: e["time_sec"]):
        if "to" in e and e["actor_id"] in PIDS and e["type"] not in ("pass_ground", "layoff_one_touch", "shot_ground", "goal", "interception", "receive_facing_goal"):
            last[e["actor_id"]] = (e["to"]["x"], e["to"]["y"])
    if a["id"] in ("S7",) or "freeze_of_master_time_sec" in b["initial_state"]: continue
    src = a.get("restore_state_at_end")
    for pid, (x, y) in last.items():
        if src: continue
        nb = b["initial_state"]["positions"][pid]
        if abs(nb["x"] - x) > 0.6 or abs(nb["y"] - y) > 0.6:
            errs.append(f"continuity {a['id']}->{b['id']} {pid}: end {(x, y)} vs next init {(nb['x'], nb['y'])}")
# S3 restore == S2 initial
if scenes[2]["restore_state_at_end"]["positions"] != scenes[1]["initial_state"]["positions"]: errs.append("rewind restore mismatch")
# onside at 16.35: A8 x vs ball x
a8 = (48 + (63.5 - 48) * (16.65 - 15.5) / 2.1)
if a8 > 57.0: errs.append(f"A8 may be offside-relevant: x={a8:.1f}")
# pass speeds
for s in scenes:
    for e in s["events"]:
        if e["type"] in ("pass_ground", "layoff_one_touch", "shot_ground"):
            d = dist_m((e["from"]["x"], e["from"]["y"]), (e["to"]["x"], e["to"]["y"]))
            v = d / e["duration_sec"]
            print(f"  {e['type']:18s} {e['actor_id']:4s} {d:5.1f} m in {e['duration_sec']} s = {v:4.1f} m/s")
        if e["type"] in ("third_man_run", "step_to_intercept", "check_short", "follow_tight", "carry", "close_down"):
            d = dist_m((e["from"]["x"], e["from"]["y"]), (e["to"]["x"], e["to"]["y"]))
            print(f"  {e['type']:18s} {e['actor_id']:4s} {d:5.1f} m in {e['duration_sec']} s = {d/e['duration_sec']:4.1f} m/s")
print("word counts", prod["audio"]["voiceover"]["word_count"])
print("ERRORS:" if errs else "VALID: no errors", *errs, sep="\n  ")
