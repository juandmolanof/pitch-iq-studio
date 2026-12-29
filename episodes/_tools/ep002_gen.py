import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pitchlib import *
OUT, REPO = sys.argv[1], (sys.argv[2] if len(sys.argv) > 2 else None)

teams = [{"id": "A", "name_en": "Attacking team (in possession)", "name_es": "Equipo atacante (con balón)", "kit_primary": "#2F6BFF", "kit_secondary": "#FFFFFF", "attack_direction": "+x"},
         {"id": "D", "name_en": "Defending team", "name_es": "Equipo defensor", "kit_primary": "#FF7A1A", "kit_secondary": "#1A1A1A", "attack_direction": "-x"}]
players = [
 P("A1","A","Goalkeeper","Arquero",8,50), P("A4","A","Centre-back","Central",40,38), P("A5","A","Centre-back","Central",40,62),
 P("A3","A","Left-back","Lateral izquierdo",58,14), P("A2","A","Right-back (THE RUNNER)","Lateral derecho (EL QUE SE DESDOBLA)",60,88),
 P("A6","A","Holding midfielder","Mediocampista de contención",52,50), P("A8","A","Right central midfielder","Mediocampista interior derecho",66,66),
 P("A10","A","Left central midfielder","Mediocampista interior izquierdo",68,38), P("A11","A","Left winger","Extremo izquierdo",78,16),
 P("A9","A","Striker","Delantero centro",81.5,50), P("A7","A","Right winger (ON THE BALL)","Extremo derecho (CON BALÓN)",70,84),
 P("D1","D","Goalkeeper","Arquero",98,50), P("D2","D","Full-back (far side)","Lateral (lado lejano)",82,26),
 P("D4","D","Centre-back","Central",83,44), P("D5","D","Centre-back (near side)","Central (lado cercano)",82,62),
 P("D3","D","Full-back marking A7 (THE KEY DEFENDER)","Lateral que marca a A7 (EL DEFENSOR CLAVE)",76,85),
 P("D6","D","Central midfielder","Mediocampista central",68,42), P("D8","D","Central midfielder","Mediocampista central",68,58),
 P("D7","D","Winger tracking A2 (late)","Extremo que sigue a A2 (tarde)",60,79), P("D11","D","Winger","Extremo",62,24),
 P("D9","D","Forward","Delantero",52,40), P("D10","D","Forward","Delantero",52,58),
]
PIDS = {p["id"] for p in players}
INIT = {p["id"]: (p["initial_position"]["x"], p["initial_position"]["y"]) for p in players}
BALL0 = (70.6, 84.0)
CAM = {"type": "tactical_high", "position_desc": "Behind and above team A, ~28 m behind target, 24 m high, looking toward +x; frame the right flank",
       "target": {"x": 74, "y": 80}, "fov_deg_vertical": 56, "movement": "static"}
def st(pos=None, holder="A7", ball=BALL0, **kw):
    p = dict(INIT); p.update(pos or {}); return mk_state(p, holder, ball, **kw)
scenes = []

# S1 HOOK 0-3
s1 = {"id": "S1", "name": "Hook: one runner, two possible runs", "start_sec": 0.0, "end_sec": 3.0,
 "camera": {**CAM, "movement": "slow push-in 5%"}, "initial_state": st(),
 "events": [ev(0.0, "idle", "A7", notes="Freeze-like idle: A7 on the ball, D3 goal-side. A2 jogging on the spot."),
            ev(0.4, "highlight", "A2", dur=2.6, notes="Two ghost arrows from A2: OUTSIDE A7 (to 82,93) and INSIDE A7 (to 83,75). Both pulse.")],
 "overlays": [ov(0.0, 3.0, "brand_chip_top_left", "PITCH IQ · OVERLAP vs UNDERLAP", "PITCH IQ · POR FUERA vs POR DENTRO", "screen"),
              ov(0.4, 3.0, "ghost_arrow_dashed_white", "", "", "A2->(82,93)"), ov(0.4, 3.0, "ghost_arrow_dashed_white", "", "", "A2->(83,75)"),
              ov(0.8, 3.0, "label_chip_question", "OUTSIDE OR INSIDE?", "¿POR FUERA O POR DENTRO?", "A2")],
 "voiceover_en": "Outside or inside? Which run changes his choice?", "voiceover_es": "¿Por fuera o por dentro? ¿Cuál cambia su decisión?",
 "caption_cues_en": [cue(0.2, 1.3, "Outside or inside?"), cue(1.3, 2.9, "Which run changes his choice?")],
 "caption_cues_es": [cue(0.2, 1.4, "¿Por fuera o por dentro?"), cue(1.4, 2.9, "¿Cuál cambia su decisión?")],
 "transition": "cut", "sfx": [{"time_sec": 0.0, "desc": "low stadium ambience bed"}, {"time_sec": 2.7, "desc": "short riser 0.3 s"}]}
scenes.append(s1)

# S2 SETUP 3-6
s2 = {"id": "S2", "name": "Setup: winger on the ball, watch their full-back", "start_sec": 3.0, "end_sec": 6.0,
 "camera": {**CAM, "movement": "static"}, "initial_state": st(),
 "events": [ev(3.0, "idle", "A7", notes="A7 shields, faces D3. Ball at A7's feet."),
            ev(3.2, "highlight", "D3", dur=2.8, notes="Orange ring under D3.")],
 "overlays": [ov(3.0, 6.0, "label_chip_white", "YOUR WINGER", "TU EXTREMO", "A7"), ov(3.0, 6.0, "label_chip_white", "YOUR FULL-BACK", "TU LATERAL", "A2"),
              ov(3.6, 6.0, "label_chip_orange_ring", "THEIR FULL-BACK", "SU LATERAL", "D3")],
 "voiceover_en": "Your winger has the ball. Watch their full-back.", "voiceover_es": "Balón para tu extremo. Mira a su lateral.",
 "caption_cues_en": [cue(3.1, 4.4, "Your winger has the ball."), cue(4.4, 5.9, "Watch their full-back.")],
 "caption_cues_es": [cue(3.1, 4.5, "Balón para tu extremo."), cue(4.5, 5.9, "Mira a su lateral.")],
 "transition": "cut", "sfx": []}
scenes.append(s2)

# S3 VERSION A: OVERLAP 6-14
s3 = {"id": "S3", "name": "A · Overlap: full-back drawn inside, run around", "start_sec": 6.0, "end_sec": 14.0,
 "camera": {**CAM, "movement": "follow ball, 0.2 s lag; ease to frame box edge by 10.0 s"}, "initial_state": st(),
 "events": [
  ev(6.2, "carry_inside", "A7", (70, 84), (75, 76), 1.4, notes="A7 dribbles diagonally inside. Ball at feet."),
  ev(6.3, "follow_inside", "D3", (76, 85), (79, 77), 1.4, notes="D3 follows A7 inside, shoulder to shoulder. This empties the touchline lane."),
  ev(6.0, "overlap_run", "A2", (60, 88), (82, 93), 2.8, notes="Curved run OUTSIDE A7 (via 70,92), starts as A7 shapes to cut inside. ~8.3 m/s. At the pass (7.8 s) A2 is at x~74.1, behind the ball (x=75) -> onside."),
  ev(6.4, "track_late", "D7", (60, 79), (70, 88), 2.0, notes="D7 tracks A2 but starts late; finishes ~5 m behind."),
  ev(6.5, "shift", "D5", (82, 62), (83, 68), 1.5, notes="D5 slides across but stays inside to protect the box."),
  ev(7.8, "through_pass", "A7", (75, 76), (82, 93), 1.0, target="A2", notes="Pass into A2's path along the touchline lane. Arrives 8.8 s."),
  ev(8.8, "receive", "A2", (82, 93), (82, 93), 0.0, notes="A2 receives on the run. New ball holder: A2."),
  ev(8.9, "carry", "A2", (82, 93), (88, 90), 1.2, notes="A2 carries toward the byline."),
  ev(8.9, "recover", "D3", (79, 77), (85, 86), 1.6, notes="D3 turns and chases. Late."),
  ev(9.0, "near_post_run", "A9", (81.5, 50), (92, 55), 2.0, notes="A9 attacks the near post. At the cross (10.2 s) A9 x~87.8 is behind the ball (x=88) -> onside."),
  ev(9.0, "track", "D4", (83, 44), (92, 52), 2.0, notes="D4 tracks A9 goal-side."),
  ev(10.2, "cross_ground", "A2", (88, 90), (92.5, 55.5), 1.1, target="A9", notes="Low cross toward near post. Freeze at 11.3 s BEFORE any outcome."),
  ev(11.3, "freeze_frame", None, dur=2.7, notes="Hold the frame 11.3-14.0 s. No goal shown: the lesson is the space, not the finish."),
 ],
 "overlays": [ov(6.2, 14.0, "run_line_dashed_green", "", "", "A2 path"), ov(6.4, 8.0, "follow_arrow_orange", "", "", "D3 path"),
              ov(7.0, 14.0, "ground_zone_green_translucent", "SPACE OUTSIDE", "ESPACIO AFUERA", "polygon:(74,88)(90,88)(90,99)(74,99)"),
              ov(7.8, 8.8, "pass_line_solid_white", "", "", "A7->A2"), ov(11.3, 14.0, "label_chip_green_check", "OVERLAP", "DESDOBLAMIENTO EXTERIOR", "A2")],
 "voiceover_en": "He follows the winger inside. So the space is outside. Go around him: that's the overlap.",
 "voiceover_es": "Lo sigue hacia adentro. Entonces el espacio está afuera. Pasa por fuera: eso es el desdoblamiento exterior.",
 "caption_cues_en": [cue(6.3, 8.0, "He follows the winger inside."), cue(8.0, 9.8, "So the space is outside."), cue(9.8, 11.4, "Go around him:"), cue(11.4, 13.6, "that's the overlap.")],
 "caption_cues_es": [cue(6.3, 7.9, "Lo sigue hacia adentro."), cue(7.9, 9.8, "Entonces el espacio está afuera."), cue(9.8, 11.3, "Pasa por fuera:"), cue(11.3, 13.8, "eso es el desdoblamiento exterior.")],
 "transition": "rewind_effect", "sfx": [{"time_sec": 7.8, "desc": "pass kick"}, {"time_sec": 10.2, "desc": "cross strike"}, {"time_sec": 11.3, "desc": "freeze click"}]}
scenes.append(s3)

# S4 RESET 14-16
s4_init = mk_state(end_positions(s3), "A2", (92.5, 55.5), note="Frozen end of version A; ball frozen near A9 at (92.5,55.5).")
s4 = {"id": "S4", "name": "Reset: same start", "start_sec": 14.0, "end_sec": 16.0,
 "camera": {**CAM, "movement": "ease back to S2 framing"}, "initial_state": s4_init,
 "events": [ev(14.0, "rewind", None, dur=2.0, notes="Reverse all motion of S3 (13.99 -> 6.0 s master time) at ~4x with rewind treatment (desaturate 40%, chevrons). Ends EXACTLY at restore_state_at_end.")],
 "restore_state_at_end": st(restored_from_time_sec=6.0),
 "overlays": [ov(14.0, 16.0, "rewind_chevrons_center", "SAME START", "MISMO INICIO", "screen")],
 "voiceover_en": "Same start.", "voiceover_es": "Mismo inicio.",
 "caption_cues_en": [cue(14.2, 15.6, "Same start.")], "caption_cues_es": [cue(14.2, 15.6, "Mismo inicio.")],
 "transition": "cut", "sfx": [{"time_sec": 14.0, "desc": "rewind whoosh (original/licensed)"}]}
scenes.append(s4)

# S5 VERSION B: UNDERLAP 16-24
s5 = {"id": "S5", "name": "B · Underlap: full-back pulled wide, run through the gap", "start_sec": 16.0, "end_sec": 24.0,
 "camera": {**CAM, "movement": "follow ball, 0.2 s lag; ease toward box by 19.5 s"}, "initial_state": st(),
 "events": [
  ev(16.2, "carry_wide", "A7", (70, 84), (74, 90), 1.2, notes="A7 carries toward the touchline, inviting D3 out."),
  ev(16.2, "press_wide", "D3", (76, 85), (78, 90), 1.2, notes="D3 goes wide with A7. The channel between D3 and D5 opens (~19 m)."),
  ev(16.2, "underlap_run", "A2", (60, 88), (83, 75), 3.2, notes="Diagonal run INSIDE A7, into the channel. ~8 m/s. At the pass (18.0 s) A2 is at x~72.9, behind the ball (x=74) -> onside."),
  ev(16.4, "track_late", "D7", (60, 79), (76, 80), 2.4, notes="D7 chases from behind; cannot catch up."),
  ev(17.0, "hesitate_shift", "D5", (82, 62), (83, 68), 1.6, notes="D5 hesitates between A9 and the runner; arrives late."),
  ev(18.0, "through_pass", "A7", (74, 90), (83, 75), 1.4, target="A2", notes="Weighted pass into the channel. Arrives 19.4 s."),
  ev(19.4, "receive", "A2", (83, 75), (83, 75), 0.0, notes="A2 receives in the channel. New ball holder: A2."),
  ev(19.5, "carry", "A2", (83, 75), (89, 70), 1.0, notes="A2 drives into the box."),
  ev(19.5, "close_down", "D5", (83, 68), (88, 67), 1.0),
  ev(18.6, "late_run_edge_of_box", "A8", (66, 66), (83, 58), 2.4, notes="A8 arrives at the edge of the box for the cutback."),
  ev(20.6, "cutback", "A2", (89, 70), (83, 58), 0.6, target="A8", notes="Cutback. Freeze at 21.2 s BEFORE any outcome."),
  ev(21.2, "freeze_frame", None, dur=2.8, notes="Hold the frame 21.2-24.0 s. No goal shown."),
 ],
 "overlays": [ov(16.2, 24.0, "run_line_dashed_green", "", "", "A2 path"), ov(16.2, 17.6, "follow_arrow_orange", "", "", "D3 path"),
              ov(17.0, 24.0, "ground_zone_green_translucent", "GAP INSIDE", "HUECO ADENTRO", "polygon:(78,68)(90,68)(90,84)(78,84)"),
              ov(18.0, 19.4, "pass_line_solid_white", "", "", "A7->A2"), ov(21.2, 24.0, "label_chip_green_check", "UNDERLAP", "DESDOBLAMIENTO INTERIOR", "A2")],
 "voiceover_en": "Now their full-back goes wide with the winger. The gap opens inside. Run through it: that's the underlap.",
 "voiceover_es": "Ahora su lateral sale a cerrar al extremo. Queda un hueco por dentro. Atácalo: eso es el desdoblamiento interior.",
 "caption_cues_en": [cue(16.1, 18.2, "Now their full-back goes wide"), cue(18.2, 19.3, "with the winger."), cue(19.3, 20.9, "The gap opens inside."), cue(20.9, 22.1, "Run through it:"), cue(22.1, 23.8, "that's the underlap.")],
 "caption_cues_es": [cue(16.1, 18.3, "Ahora su lateral sale a cerrar"), cue(18.3, 19.3, "al extremo."), cue(19.3, 20.9, "Queda un hueco por dentro."), cue(20.9, 21.8, "Atácalo:"), cue(21.8, 23.9, "eso es el desdoblamiento interior.")],
 "transition": "flash_to_freeze", "sfx": [{"time_sec": 18.0, "desc": "pass kick"}, {"time_sec": 20.6, "desc": "cutback kick"}, {"time_sec": 21.2, "desc": "freeze click"}]}
scenes.append(s5)

# S6 WHY 24-29.5: freeze of B at 18.0 (pass instant) with ghost of A at 7.8
fz = {pid: pos_at(s5, pid, 18.0) for pid in [p["id"] for p in players]}
ghostA = {pid: pos_at(s3, pid, 7.8) for pid in ("A7", "D3", "A2")}
s6 = {"id": "S6", "name": "Why: their full-back shows you the door", "start_sec": 24.0, "end_sec": 29.5,
 "camera": {**CAM, "target": {"x": 76, "y": 84}, "movement": "slow 6-degree orbit right"},
 "initial_state": mk_state(fz, "A7", (74.6, 90.0), freeze_of_master_time_sec=18.0,
     ghost_of_version_A_at_master_time_sec=7.8, ghost_positions={k: {"x": round(v[0], 2), "y": round(v[1], 2)} for k, v in ghostA.items()},
     note="Static freeze of version B at the pass instant. Version A positions of A7, D3, A2 shown as 35% opacity ghosts."),
 "events": [ev(24.2, "highlight", "D3", dur=2.0, notes="Ghost D3 (inside, from A) and real D3 (wide, from B) both ringed in orange."),
            ev(25.4, "highlight", "A2", dur=4.0, notes="Ghost green arrow OUTSIDE (A) and solid green arrow INSIDE (B). A doorway icon appears where D3 is NOT.")],
 "overlays": [ov(24.2, 29.5, "ghost_label_chip", "INSIDE → GO AROUND", "ADENTRO → POR FUERA", "ghost D3"),
              ov(24.6, 29.5, "label_chip_orange", "WIDE → GO THROUGH", "AFUERA → POR DENTRO", "D3"),
              ov(25.4, 29.5, "door_icon_green", "", "", "space not covered by D3")],
 "voiceover_en": "You don't pick the run first. Their full-back shows you the door.",
 "voiceover_es": "No eliges el desmarque antes. Su lateral te muestra la puerta.",
 "caption_cues_en": [cue(24.2, 26.0, "You don't pick the run first."), cue(26.0, 28.6, "Their full-back shows you the door.")],
 "caption_cues_es": [cue(24.2, 26.0, "No eliges el desmarque antes."), cue(26.0, 28.6, "Su lateral te muestra la puerta.")],
 "transition": "dark_dissolve_0.4s", "sfx": [{"time_sec": 24.0, "desc": "freeze click + ambience ducks -12 dB"}]}
scenes.append(s6)

# S7 RULE 29.5-35
s7 = {"id": "S7", "name": "Rule card + CTA", "start_sec": 29.5, "end_sec": 35.0,
 "camera": {**CAM, "movement": "static; frozen pitch blurred behind 80% dark overlay"},
 "initial_state": mk_state(fz, "A7", (74.6, 90.0), freeze_of_master_time_sec=18.0), "events": [],
 "overlays": [ov(29.6, 35.0, "title_card", "OVERLAP vs UNDERLAP", "POR FUERA vs POR DENTRO", "screen"),
              ov(30.0, 35.0, "rule_line_1", "Defender inside → go around", "Defensor adentro → por fuera", "screen"),
              ov(30.8, 35.0, "rule_line_2", "Defender wide → go through", "Defensor afuera → por dentro", "screen"),
              ov(33.0, 35.0, "cta_chip", "Which lane would you choose here?", "¿Qué espacio elegirías aquí?", "screen")],
 "voiceover_en": "Space outside? Go around. Gap inside? Go through. Which lane would you choose?",
 "voiceover_es": "¿Espacio afuera? Por fuera. ¿Hueco adentro? Por dentro. ¿Qué espacio elegirías?",
 "caption_cues_en": [cue(29.6, 31.0, "Space outside? Go around."), cue(31.0, 32.4, "Gap inside? Go through."), cue(32.4, 34.6, "Which lane would you choose?")],
 "caption_cues_es": [cue(29.6, 31.0, "¿Espacio afuera? Por fuera."), cue(31.0, 32.4, "¿Hueco adentro? Por dentro."), cue(32.4, 34.8, "¿Qué espacio elegirías?")],
 "transition": "end", "sfx": [{"time_sec": 30.0, "desc": "soft UI tick per rule line (30.0, 30.8)"}]}
scenes.append(s7)

SECTION = {"S1": ("OVER OR UNDER?", "¿POR FUERA O POR DENTRO?"), "S2": ("THE SETUP", "EL PUNTO DE PARTIDA"), "S3": ("A · OVERLAP", "A · POR FUERA"),
           "S4": ("RESET", "MISMO INICIO"), "S5": ("B · UNDERLAP", "B · POR DENTRO"), "S6": ("WHY", "POR QUÉ"), "S7": ("KEY PRINCIPLE", "PRINCIPIO CLAVE")}
for sc in scenes:
    en, es = SECTION[sc["id"]]; sc["overlays"].append(ov(sc["start_sec"], sc["end_sec"], "section_chip_top_left_2", en, es, "screen"))
    if sc["id"] != "S1": sc["overlays"].append(ov(sc["start_sec"], sc["end_sec"], "brand_chip_top_left", s1["overlays"][0]["text_en"], s1["overlays"][0]["text_es"], "screen"))

prod = {"episode_id": "EP002", "title_en": "Overlap vs. Underlap", "title_es": "Desdoblamiento exterior vs. interior",
 "status": "SCRIPT_READY", "version": "v02", "sport": "football", "visual_format": "comparison A/B",
 "duration_sec": 35.0, "fps": 30, "width": 1080, "height": 1920,
 "coordinate_system": {"units": "normalized 0-100", "x": "longitudinal: 0 = team A own goal line, 100 = opponent goal line (A attacks +x)",
   "y": "transversal: 0 = left touchline, 100 = right touchline, as seen by team A facing +x", "origin": "corner of team A goal line and left touchline",
   "pitch_size_m": {"length": 105, "width": 68}, "conversion": "x_m = x*1.05, y_m = y*0.68", "penalty_area": "x >= 84.29, y 20.35-79.65",
   "z": "ball height z_m; ground ball z_m = 0.11"},
 "teams": teams, "players": players, "initial_ball_state": {"holder": "A7", "position": {"x": BALL0[0], "y": BALL0[1], "z_m": 0.11}},
 "scenes": scenes,
 "audio": {"voiceover": {"en": {"style": "calm, confident coach; ~150 wpm", "accent": "international English", "source_status": "PENDING: licensed TTS or human VO; record in licenses/"},
                         "es": {"style": "mismo tono, cercano; ~150 ppm", "accent": "español latinoamericano neutro (tuteo; 'arco', 'balón')", "source_status": "PENDING: misma condición de licencia"},
                         "pronunciation": [{"term": "underlap", "note": "UN-der-lap"}, {"term": "desdoblamiento", "note": "des-do-bla-MIEN-to"}],
                         "word_count": {"en": None, "es": None}},
           "music": {"suggestion": "light pulse; same 4-bar loop under A and B so the comparison feels equal; drop under S6", "status": "PENDING: original or licensed; none selected"},
           "sfx_status": "PENDING: original or licensed; list each file in licenses/", "mix_target": "-14 LUFS integrated, true peak <= -1.5 dBTP; VO ducks music 8-10 dB"},
 "assets": {"required": [{"name": "football engine pitch + player rig (same as EP001)", "status": "to be built in engine/ (original)"},
                         {"name": "ghost (35% opacity) player material for S6", "status": "to be built (original)"},
                         {"name": "door icon (S6)", "status": "to be drawn (original)"},
                         {"name": "font", "status": "PENDING: open licence (OFL), record in licenses/"}],
            "do_not_use": ["broadcast footage", "club crests", "real player likenesses or names", "third-party voices or music"]},
 "qa_checks": ["JSON validates against docs/PRODUCTION_CONTRACT.md",
   "S3 and S5 start from IDENTICAL state (S2 initial); S4 rewind ends exactly on restore_state_at_end",
   "A2 behind the ball at each pass instant (7.8 s and 18.0 s) -> onside; A9 not beyond second-last defender before the cross",
   "No goal is shown in either version; freeze happens before any outcome",
   "Overlap path passes OUTSIDE A7 (y > A7's y); underlap path passes INSIDE A7 (y < A7's y)",
   "S6 ghosts (version A) clearly distinguished from real players (35% opacity, no shadow)",
   "EN and ES share the same animation; only VO, captions and overlay text differ; no mixed language",
   "Captions max 2 lines, <= 42 chars per cue, inside safe area y 250-1500 px; re-align to real VO before render",
   "Blue/orange team pair; green/red meanings always also carried by icon and text"]}

prod = to_v3(prod, football=True, initial_state={"ball_holder": "A7", "ball_position": {"x": BALL0[0], "y": BALL0[1], "z_m": 0.11}, "positions": "players[].initial_position"})
finish(prod, PIDS, OUT, REPO)
