import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pitchlib import *
OUT, REPO = sys.argv[1], (sys.argv[2] if len(sys.argv) > 2 else None)

teams = [{"id": "A", "name_en": "Attacking team (in possession)", "name_es": "Equipo atacante (con balón)", "kit_primary": "#2F6BFF", "kit_secondary": "#FFFFFF", "attack_direction": "+x"},
         {"id": "D", "name_en": "Defending team", "name_es": "Equipo defensor", "kit_primary": "#FF7A1A", "kit_secondary": "#1A1A1A", "attack_direction": "-x"}]
players = [
 P("A1","A","Goalkeeper","Arquero",6,50), P("A4","A","Centre-back (passer)","Central (pasador)",30,40), P("A5","A","Centre-back","Central",30,62),
 P("A3","A","Left-back","Lateral izquierdo",42,10), P("A2","A","Right-back","Lateral derecho",42,90),
 P("A6","A","Holding midfielder (THE RECEIVER)","Mediocampista de contención (EL QUE RECIBE)",44,50),
 P("A8","A","Right central midfielder","Mediocampista interior derecho",56,72), P("A10","A","Left central midfielder (between the lines)","Mediocampista interior izquierdo (entre líneas)",60,62),
 P("A7","A","Right winger","Extremo derecho",70,90), P("A11","A","Left winger","Extremo izquierdo",70,12), P("A9","A","Striker","Delantero centro",74,50),
 P("D1","D","Goalkeeper","Arquero",96,50), P("D2","D","Full-back","Lateral",76,16), P("D4","D","Centre-back","Central",76,42),
 P("D5","D","Centre-back","Central",76,58), P("D3","D","Full-back","Lateral",76,84),
 P("D8","D","Central midfielder (THE PRESSER, blind side of A6)","Mediocampista central (EL QUE PRESIONA, a la espalda de A6)",54,44),
 P("D6","D","Central midfielder","Mediocampista central",62,52), P("D7","D","Wide midfielder","Volante externo",58,84),
 P("D11","D","Wide midfielder","Volante externo",58,18), P("D9","D","Forward","Delantero",40,34), P("D10","D","Forward","Delantero",38,58),
]
PIDS = {p["id"] for p in players}
INIT = {p["id"]: (p["initial_position"]["x"], p["initial_position"]["y"]) for p in players}
BALL0 = (30.6, 40.4)
CAM = {"type": "tactical_high", "position_desc": "Behind and above team A's centre-backs, ~25 m behind target, 22 m high, looking toward +x",
       "target": {"x": 46, "y": 50}, "fov_deg_vertical": 54, "movement": "static"}
def st(pos=None, holder="A4", ball=BALL0, **kw):
    p = dict(INIT); p.update(pos or {}); return mk_state(p, holder, ball, **kw)
scenes = []

s1 = {"id": "S1", "name": "Hook: the pressure you cannot see", "start_sec": 0.0, "end_sec": 3.5,
 "camera": {**CAM, "movement": "slow push-in 6% toward A6"}, "initial_state": st(),
 "events": [ev(0.0, "idle", "A6", notes="A6 faces the ball (toward -x), back to D8. Vision cone (white, 60 deg) points at A4."),
            ev(0.6, "highlight", "D8", dur=2.9, notes="D8 outside A6's vision cone, softly outlined with a question mark.")],
 "overlays": [ov(0.0, 3.5, "brand_chip_top_left", "PITCH IQ · SCANNING", "PITCH IQ · ESCANEAR", "screen"),
              ov(0.2, 3.5, "vision_cone_white", "", "", "A6"), ov(0.8, 3.5, "label_chip_question", "?", "?", "D8")],
 "voiceover_en": "The ball's coming. Where's the pressure you can't see?", "voiceover_es": "Llega el balón. ¿Dónde está la presión que no ves?",
 "caption_cues_en": [cue(0.2, 1.3, "The ball's coming."), cue(1.3, 3.4, "Where's the pressure you can't see?")],
 "caption_cues_es": [cue(0.2, 1.3, "Llega el balón."), cue(1.3, 3.4, "¿Dónde está la presión que no ves?")],
 "transition": "cut", "sfx": [{"time_sec": 0.0, "desc": "low ambience bed"}, {"time_sec": 2.7, "desc": "short riser"}]}
scenes.append(s1)

s2 = {"id": "S2", "name": "Error: only watching the ball, turns into pressure", "start_sec": 3.5, "end_sec": 9.0,
 "camera": {**CAM, "movement": "follow ball, 0.15 s lag"}, "initial_state": st(),
 "events": [
  ev(3.5, "idle", "A6", notes="Head fixed on the ball for the whole scene (no head turns). Vision cone stays on the ball."),
  ev(4.0, "pass_ground", "A4", (30.6, 40.4), (43.5, 49.5), 1.0, target="A6", notes="Firm pass into A6. Arrives 5.0 s."),
  ev(4.0, "press_from_blind_side", "D8", (54, 44), (45.6, 48.6), 1.3, notes="D8 sprints at A6's back. Never inside A6's vision cone."),
  ev(4.0, "adjust", "A6", (44, 50), (43.5, 49.5), 0.8, notes="Small step to meet the ball."),
  ev(5.0, "touch_turn", "A6", (43.5, 49.5), (45, 48.3), 0.35, notes="Unaware, A6 takes a first touch turning toward +x, straight into D8's path."),
  ev(5.35, "tackle", "D8", (45.6, 48.6), (45.3, 48.4), 0.2, target="A6", notes="D8 wins the ball. New ball holder: D8."),
  ev(5.6, "counter_carry", "D8", (45.6, 48.6), (38.5, 46), 1.4, notes="D8 carries toward A's goal."),
  ev(5.6, "counter_run", "D10", (38, 58), (32, 52), 1.4), ev(5.6, "counter_run", "D9", (40, 34), (33, 40), 1.4),
  ev(5.6, "recover", "A6", (43.5, 49.5), (41, 48.5), 1.6, notes="A6 too late."),
 ],
 "overlays": [ov(3.5, 5.4, "vision_cone_white", "", "", "A6"), ov(4.0, 5.0, "pass_line_solid_white", "", "", "A4->A6"),
              ov(4.0, 5.4, "follow_arrow_orange", "", "", "D8 path"), ov(5.35, 9.0, "red_x_icon_and_ring", "BALL LOST", "BALÓN PERDIDO", "D8")],
 "voiceover_en": "He only watches the ball. Pressure comes from behind, and he turns into it.",
 "voiceover_es": "Solo está mirando el balón. La presión llega por la espalda y gira hacia ella.",
 "caption_cues_en": [cue(3.6, 4.8, "He only watches the ball."), cue(4.8, 6.8, "Pressure comes from behind,"), cue(6.8, 8.7, "and he turns into it.")],
 "caption_cues_es": [cue(3.6, 4.8, "Solo está mirando el balón."), cue(4.8, 6.9, "La presión llega por la espalda"), cue(6.9, 8.7, "y gira hacia ella.")],
 "transition": "rewind_effect", "sfx": [{"time_sec": 4.0, "desc": "pass kick"}, {"time_sec": 5.35, "desc": "tackle thud + short negative buzz (not a whistle)"}]}
scenes.append(s2)

s3 = {"id": "S3", "name": "Rewind", "start_sec": 9.0, "end_sec": 11.0,
 "camera": {**CAM, "movement": "ease back to S1 framing"}, "initial_state": mk_state(end_positions(s2), "D8", (39.1, 46.2)),
 "events": [ev(9.0, "rewind", None, dur=2.0, notes="Reverse S2 motion (7.0 -> 3.5 s master) at ~2x with rewind treatment. Ends EXACTLY at restore_state_at_end.")],
 "restore_state_at_end": st(restored_from_time_sec=3.5),
 "overlays": [ov(9.0, 11.0, "rewind_chevrons_center", "REWIND", "RETROCEDAMOS", "screen")],
 "voiceover_en": "Let's rewind.", "voiceover_es": "Retrocedamos.",
 "caption_cues_en": [cue(9.2, 10.6, "Let's rewind.")], "caption_cues_es": [cue(9.2, 10.6, "Retrocedamos.")],
 "transition": "cut", "sfx": [{"time_sec": 9.0, "desc": "rewind whoosh"}]}
scenes.append(s3)

s4 = {"id": "S4", "name": "Fix: scan, scan again, first touch away from pressure", "start_sec": 11.0, "end_sec": 17.0,
 "camera": {**CAM, "movement": "static until 14.0 s, then follow ball 0.15 s lag"}, "initial_state": st(),
 "events": [
  ev(11.2, "scan_head_turn", "A6", dur=0.5, notes="Head turns over the shoulder toward +x / low y (toward D8). Vision cone sweeps there and back. D8 lights up orange."),
  ev(11.9, "scan_head_turn", "A6", dur=0.5, notes="Second look, toward +x / high y. Vision cone sweeps over open space and A10 (60,62). Space lights up green."),
  ev(12.4, "adjust_open_body", "A6", (44, 50), (43, 52), 0.6, notes="Opens hips toward the space (half-turned stance)."),
  ev(13.0, "pass_ground", "A4", (30.6, 40.4), (42.6, 52), 1.0, target="A6", notes="Same pass speed as S2. Arrives 14.0 s."),
  ev(13.0, "press_from_blind_side", "D8", (54, 44), (46, 49), 1.4, notes="Same pressing run, now seen by A6."),
  ev(13.4, "scan_head_turn", "A6", dur=0.3, notes="Quick third check while the ball travels."),
  ev(14.0, "receive_open_body", "A6", (42.6, 52), (45, 56), 0.5, notes="Ball path of the first touch: back foot, away from D8 toward +x / high y. A6 collects it at (45,56) while carrying."),
  ev(14.0, "carry", "A6", (43, 52), (50, 61), 1.3, notes="A6 follows the touch and carries away from pressure. Ball at feet from 14.5 s."),
  ev(14.4, "late_chase", "D8", (46, 49), (48.5, 55), 1.2, notes="D8 arrives where A6 used to be."),
  ev(14.2, "check_to_ball", "A10", (60, 62), (61, 60), 1.0, notes="A10 shows between the lines."),
  ev(15.3, "pass_ground", "A6", (50.6, 61), (61, 60), 0.8, target="A10", notes="Forward pass between the lines. Arrives 16.1 s. New ball holder: A10."),
  ev(15.3, "step_late", "D6", (62, 52), (61.5, 56), 1.2, notes="D6 too late to close A10."),
 ],
 "overlays": [ov(11.2, 11.7, "vision_cone_sweep", "", "", "A6 scan 1"), ov(11.3, 17.0, "label_chip_orange", "PRESSURE", "PRESIÓN", "D8"),
              ov(11.9, 12.4, "vision_cone_sweep", "", "", "A6 scan 2"), ov(11.2, 12.4, "pov_inset_top_right", "WHAT HE SEES", "LO QUE VE", "A6 head camera: first D8 approaching, then open space and A10"), ov(12.0, 15.3, "ground_zone_green_translucent", "SPACE", "ESPACIO", "polygon:(45,55)(54,55)(54,66)(45,66)"),
              ov(13.0, 14.0, "pass_line_solid_white", "", "", "A4->A6"), ov(14.0, 15.3, "touch_arrow_green", "", "", "A6 first touch"),
              ov(15.3, 16.1, "pass_line_solid_green", "", "", "A6->A10")],
 "voiceover_en": "Now he checks his shoulders first. Pressure here. Space there. First touch away from it.",
 "voiceover_es": "Ahora mira por encima del hombro. Presión aquí. Espacio allá. Toque lejos de la presión.",
 "caption_cues_en": [cue(11.1, 13.0, "Now he checks his shoulders first."), cue(13.0, 14.0, "Pressure here."), cue(14.0, 14.9, "Space there."), cue(14.9, 16.8, "First touch away from it.")],
 "caption_cues_es": [cue(11.1, 13.0, "Ahora mira por encima del hombro."), cue(13.0, 14.0, "Presión aquí."), cue(14.0, 14.9, "Espacio allá."), cue(14.9, 16.9, "Toque lejos de la presión.")],
 "transition": "continuous", "sfx": [{"time_sec": 11.2, "desc": "soft 'swish' per head check (11.2, 11.9, 13.4)"}, {"time_sec": 13.0, "desc": "pass kick"}, {"time_sec": 15.3, "desc": "pass kick"}]}
scenes.append(s4)

s5 = {"id": "S5", "name": "Result: forward, line broken", "start_sec": 17.0, "end_sec": 22.5,
 "camera": {**CAM, "target": {"x": 62, "y": 58}, "movement": "follow A10"}, "initial_state": mk_state(end_positions(s4), "A10", (61.6, 59.8)),
 "events": [
  ev(17.0, "turn_and_carry", "A10", (61, 60), (69, 57), 1.6, notes="A10 turns and drives at the back line."),
  ev(17.2, "step_out", "D5", (76, 58), (72, 57.5), 1.2, notes="D5 has to step out."),
  ev(17.2, "run_in_behind", "A9", (74, 50), (80, 54), 1.8, notes="A9 offers a run behind D5 as support. No pass is played in this scene."),
  ev(18.8, "freeze_frame", None, dur=3.7, notes="Freeze 18.8-22.5 s. No shot shown: the lesson is the turn, not a goal."),
 ],
 "overlays": [ov(17.0, 22.5, "label_chip_green_check", "LINE BROKEN", "LÍNEA SUPERADA", "A10"), ov(17.0, 22.5, "line_marker_orange", "", "", "D midfield line x~54-62")],
 "voiceover_en": "Now he plays forward, and their midfield line is beaten.",
 "voiceover_es": "Ahora juega hacia adelante y supera su línea de medio campo.",
 "caption_cues_en": [cue(17.1, 18.9, "Now he plays forward,"), cue(18.9, 21.2, "and their midfield line is beaten.")],
 "caption_cues_es": [cue(17.1, 18.9, "Ahora juega hacia adelante"), cue(18.9, 21.6, "y supera su línea de medio campo.")],
 "transition": "dark_dissolve_0.4s", "sfx": [{"time_sec": 18.8, "desc": "freeze click"}]}
scenes.append(s5)

fz = {pid: pos_at(s4, pid, 13.9) for pid in [p["id"] for p in players]}
s6 = {"id": "S6", "name": "Why: a mental map before the ball arrives (and what research says)", "start_sec": 22.5, "end_sec": 29.5,
 "camera": {**CAM, "target": {"x": 46, "y": 52}, "movement": "slow 8-degree orbit"},
 "initial_state": mk_state(fz, None, (41.4, 50.8), freeze_of_master_time_sec=13.9, note="Static freeze 0.1 s before A6 receives. Ball in flight."),
 "events": [ev(22.6, "highlight", "A6", dur=3.0, notes="Replay the vision-cone sweeps as faint arcs around A6's head (not numbered: the episode does not prescribe a fixed number of checks)."),
            ev(25.6, "highlight", "D8", dur=3.9, notes="Mini-map inset top-right: dots for D8 (orange, PRESSURE) and the green SPACE zone, labelled 'what he knows'.")],
 "overlays": [ov(22.6, 29.5, "scan_arcs", "", "", "A6"), ov(23.0, 29.5, "mini_map_inset", "WHAT HE KNOWS", "LO QUE SABE", "top-right"),
              ov(25.6, 29.5, "source_chip_small", "Study: Jordet et al., 2020 · small effect", "Estudio: Jordet et al., 2020 · efecto pequeño", "bottom")],
 "voiceover_en": "He already knows the picture. A Premier League study linked more scanning to more completed passes.",
 "voiceover_es": "Ya conoce la jugada. Un estudio en la Premier League asoció escanear más con más pases completados.",
 "caption_cues_en": [cue(22.6, 24.6, "He already knows the picture."), cue(24.6, 26.6, "A Premier League study linked"), cue(26.6, 29.2, "more scanning to more completed passes.")],
 "caption_cues_es": [cue(22.6, 24.4, "Ya conoce la jugada."), cue(24.4, 26.8, "Un estudio en la Premier League asoció"), cue(26.8, 29.3, "escanear más con más pases completados.")],
 "transition": "dark_dissolve_0.4s", "sfx": [{"time_sec": 22.5, "desc": "freeze click + ambience ducks -12 dB"}]}
scenes.append(s6)

s7 = {"id": "S7", "name": "Rule card + CTA", "start_sec": 29.5, "end_sec": 35.0,
 "camera": {**CAM, "movement": "static; frozen pitch blurred behind 80% overlay"}, "initial_state": mk_state(fz, None, (41.4, 50.8), freeze_of_master_time_sec=13.9), "events": [],
 "overlays": [ov(29.6, 35.0, "title_card", "SCAN BEFORE YOU RECEIVE", "ESCANEA ANTES DE RECIBIR", "screen"),
              ov(29.9, 35.0, "rule_line_1", "1  Look before the pass", "1  Mira antes del pase", "screen"),
              ov(30.3, 35.0, "rule_line_2", "2  Look again as it travels", "2  Vuelve a mirar mientras viaja", "screen"),
              ov(30.7, 35.0, "rule_line_3", "3  First touch away from pressure", "3  Primer toque lejos de la presión", "screen"),
              ov(33.2, 35.0, "cta_chip", "What would you check before the pass?", "¿Qué mirarías antes del pase?", "screen")],
 "voiceover_en": "Look before it arrives, and you already know your next move.",
 "voiceover_es": "Mira antes de que llegue, y ya sabrás tu siguiente jugada.",
 "caption_cues_en": [cue(29.6, 31.4, "Look before it arrives,"), cue(31.4, 33.6, "and you already know your next move.")],
 "caption_cues_es": [cue(29.6, 31.5, "Mira antes de que llegue,"), cue(31.5, 33.8, "y ya sabrás tu siguiente jugada.")],
 "transition": "end", "sfx": [{"time_sec": 29.9, "desc": "soft UI tick per rule line (29.9, 30.3, 30.7)"}]}
scenes.append(s7)

SECTION = {"S1": ("THE QUESTION", "LA PREGUNTA"), "S2": ("THE MISTAKE", "EL ERROR"), "S3": ("REWIND", "RETROCEDAMOS"), "S4": ("THE FIX", "LA SOLUCIÓN"),
           "S5": ("THE FIX", "LA SOLUCIÓN"), "S6": ("WHY IT WORKS", "POR QUÉ FUNCIONA"), "S7": ("KEY PRINCIPLE", "PRINCIPIO CLAVE")}
for sc in scenes:
    en, es = SECTION[sc["id"]]; sc["overlays"].append(ov(sc["start_sec"], sc["end_sec"], "section_chip_top_left_2", en, es, "screen"))
    if sc["id"] != "S1": sc["overlays"].append(ov(sc["start_sec"], sc["end_sec"], "brand_chip_top_left", "PITCH IQ · SCANNING", "PITCH IQ · ESCANEAR", "screen"))

prod = {"episode_id": "EP003", "title_en": "Scan Before You Receive", "title_es": "Escanea antes de recibir",
 "status": "SCRIPT_READY", "version": "v02", "sport": "football", "visual_format": "error / rewind / solution",
 "duration_sec": 35.0, "fps": 30, "width": 1080, "height": 1920,
 "coordinate_system": {"units": "normalized 0-100", "x": "longitudinal: 0 = team A own goal line, 100 = opponent goal line (A attacks +x)",
   "y": "transversal: 0 = left touchline, 100 = right touchline, as seen by team A facing +x", "origin": "corner of team A goal line and left touchline",
   "pitch_size_m": {"length": 105, "width": 68}, "conversion": "x_m = x*1.05, y_m = y*0.68", "z": "ball height z_m; ground ball 0.11",
   "head_orientation": "scan_head_turn events: render head yaw >= 60 deg away from the ball for >= 0.3 s; vision cone 60 deg"},
 "teams": teams, "players": players, "initial_ball_state": {"holder": "A4", "position": {"x": BALL0[0], "y": BALL0[1], "z_m": 0.11}},
 "scenes": scenes,
 "audio": {"voiceover": {"en": {"style": "calm coach; ~150 wpm", "accent": "international English", "source_status": "PENDING: licensed TTS or human VO"},
                         "es": {"style": "mismo tono; ~150 ppm", "accent": "español latinoamericano neutro (tuteo)", "source_status": "PENDING: misma condición de licencia"},
                         "pronunciation": [{"term": "Jordet", "note": "YOR-det (Norwegian); only on screen, not spoken"}, {"term": "escanear", "note": "es-ca-ne-AR"}],
                         "word_count": {"en": None, "es": None}},
           "music": {"suggestion": "tense pulse 0-9 s; lighter and open from 11 s; low pad under S6-S7", "status": "PENDING: original or licensed"},
           "sfx_status": "PENDING: original or licensed", "mix_target": "-14 LUFS integrated, true peak <= -1.5 dBTP"},
 "assets": {"required": [{"name": "football engine pitch + player rig with head yaw control", "status": "to be built in engine/ (original); head turns are the core of this episode"},
                         {"name": "vision cone + sweep + numbered scan arcs", "status": "to be built (original)"},
                         {"name": "mini-map inset (S6)", "status": "to be built (original)"},
                         {"name": "font", "status": "PENDING: open licence (OFL)"}],
            "do_not_use": ["broadcast footage", "club crests", "real player likenesses or names", "photos of researchers", "third-party voices or music"]},
 "qa_checks": ["JSON validates against docs/PRODUCTION_CONTRACT.md",
   "S2: A6 head never turns; D8 never enters A6's vision cone before the tackle",
   "S4: visible head turns at 11.2, 11.9 and 13.4 s, each >= 0.3 s and >= 60 deg away from the ball (staging only; the VO never prescribes a number of checks)",
   "S2 and S4 pass have the same speed and D8 the same pressing run, so the only difference is the scanning",
   "S3 rewind ends exactly on restore_state_at_end (= S2 initial)",
   "Research claim worded as association ('linked'), never as cause or guarantee; source chip visible >= 3 s",
   "No left/right wording in VO (A6 faces his own goal, so left/right is ambiguous); use on-screen markers 'here/there'",
   "EN and ES share the same animation; no mixed language; captions <= 42 chars per cue in safe area"]}

prod = to_v3(prod, football=True, initial_state={"ball_holder": "A4", "ball_position": {"x": BALL0[0], "y": BALL0[1], "z_m": 0.11}, "positions": "players[].initial_position"})
finish(prod, PIDS, OUT, REPO)
