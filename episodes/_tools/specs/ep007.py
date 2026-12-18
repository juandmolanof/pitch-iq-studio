"""EP007 · football · The Blind-Side Run (W52)."""
from epkit import *

def build():
    E = Ep("EP007", "football", "2026-W52", "2026-12-21",
      title=("The Blind-Side Run", "El desmarque por el lado ciego"),
      brand=("PITCH IQ · BLIND-SIDE RUN", "PITCH IQ · LADO CIEGO"),
      hook=("The defender sees him. How does he get in behind?", "El central lo ve. ¿Cómo se mete a la espalda?"),
      cta=("Where would you start your run?", "¿Desde dónde arrancarías tu desmarque?"),
      objective=("Start the run from the defender's blind side before attacking the space behind", "Arrancar el desmarque desde el lado ciego del defensor antes de atacar su espalda"),
      problem="The striker runs in front of the centre-back, inside his field of vision, and the defender simply goes with him.",
      solution="Drift first to the side of the defender away from the ball (his blind side), then run off his shoulder into the space behind.",
      takeaway="Get out of his sight first, then run in behind.",
      fmt="error / rewind / solution", category="movement off the ball", difficulty="beginner", score=4.4,
      hypothesis="Does a vision-cone graphic on the defender raise saves versus EP001-EP003 (which had no vision graphic)?",
      risk_notes="Offside: the striker must be level with or behind the second-last defender at the pass. Never show a goal.",
      key=["A8", "A9", "D5", "D4"],
      research=[
        "Un desmarque al lado ciego es una carrera que arranca por detrás del hombro del defensor, del lado contrario al balón, donde no puede ver al balón y al atacante a la vez (fuentes 1 y 2).",
        "La sesión de Elite Soccer (fuente 1) lo plantea para romper la última línea en el último tercio; Sport Session Planner (fuente 2) insiste en que el atacante se aleje primero del balón hacia el lado ciego del defensor mientras el balón viaja.",
        "La lección del video es la secuencia: primero salir de su vista, luego atacar la espalda en el momento del pase. No se promete gol: el congelado ocurre antes del remate.",
        "Fuera de juego (Regla 11 IFAB, conocimiento general): en el pase, A9 está a la altura o por detrás del penúltimo defensor; lo verifica el QA del storyboard.",
        "Revisión Codex 2026-12-17 (verificada 2026-12-18): el Grupo de Estudio Técnico de FIFA (fuente 3) recomienda carreras por el lado ciego, fuera de la línea de visión del defensor, y cronometradas para no estar en fuera de juego al pase. Coincide con el paquete; se añade una línea de fuera de juego visible en el fotograma del pase (Regla 11, fuente 4).",
      ],
      sources=[("Elite Soccer Coaching — Blind side runs", "https://elitesoccercoaching.net/attacking/blind-side-runs2/", "Blind-side runs to break the last line in the final third."),
               ("Sport Session Planner — Blind run in the attacking 3rd", "https://www.sportsessionplanner.com/s/OeGU/Blind-run-in-the-attacking-3rd.html?interface=en", "Pull away to the defender's blind side while the ball is travelling, then run."),
               ("FIFA Training Centre — Inner channel runs: the best attacking run in football (TSG, U-17 World Cup 2025)", "https://www.fifatrainingcentre.com/en/game/tournaments/fu17wc/2025/inner-channel-runs-the-best-attacking-run-in-football.php", "Key points: blindside runs behind defenders and out of their line of sight; timing so the runner is not offside; pass weight to receive in stride (Codex review, read 2026-12-18)."),
               ("IFAB — Laws of the Game, Law 11 Offside", "https://www.theifab.com/laws/latest/offside/", "Onside if level with the second-last opponent when the ball is played (Codex review).")],
      assumptions=["Se simplifica la cancha a los 11 jugadores relevantes del sector; el resto queda fuera de cuadro.", "El cono de visión del defensor es un recurso gráfico didáctico, no una medida."],
      glossary=[("blind-side run", "desmarque por el lado ciego"), ("off the shoulder", "a la espalda / al hombro del defensor"), ("centre-back", "central / zaguero central"), ("through pass", "pase filtrado")],
      pron=[("shoulder", "SHOWL-der")],
      vo_notes_en=["Stress 'see' in S3 and 'can't' in S5.", "'Centre-back' = the opponent defender D5; 'your striker' = A9."],
      vo_notes_es=["Acentuar 've' en S3 y 'no puede' en S5.", "'Central' = el defensor rival D5; 'tu delantero' = A9."],
      handoff=["**Cono de visión** de D5: triángulo translúcido blanco desde su cabeza hacia el balón, visible en S2, S3, S5 y S6. A9 queda DENTRO del cono en S3 y FUERA en S5/S6.",
               "S3 y S5 empiezan del estado exacto de S2; S4 termina en `restore_state_at_end`.",
               "En S3 D5 intercepta el pase: no mostrar contragolpe. En S5 congelar en la recepción de A9, antes de cualquier remate.",
               "Fuera de juego: en el pase de S5 (master 18.8 s) A9 está a la altura de D4 o por detrás. Revisar en el render."],
      qa=["S3: A9 runs in FRONT of D5 (inside the vision cone); S5: A9 starts on D5's far side (outside the cone) and runs behind him",
          "A9 onside at both passes (level with or behind the second-last defender)", "No goal shown", "Pass frame of S5 (master 18.8 s) checked frame by frame: A9 level with or behind D4 (x 81); ONSIDE line visible 18.8-19.6 s"],
      pub={"en": dict(titles=["The blind-side run: get out of sight, then go", "Why your striker keeps getting caught: the blind side"],
                      desc="Your striker wants the space behind the centre-back. Run in front of him and he just goes with you. Drift to his blind side first, where he can't watch you and the ball together, then run in behind.",
                      cover="HE CAN'T MARK / *what he can't see*", tags=["#football", "#soccer", "#footballtactics", "#striker", "#soccercoaching", "#footballiq"]),
           "es": dict(titles=["Desmarque al lado ciego: sal de su vista y ataca", "Por qué el central siempre te gana: el lado ciego"],
                      desc="Tu delantero quiere el espacio a la espalda del central. Si corre por delante, el central lo ve y lo acompaña. Primero ubícate en su lado ciego, donde no puede mirarte a ti y al balón a la vez, y luego ataca su espalda.",
                      cover="NO PUEDE MARCAR / *lo que no ve*", tags=["#fútbol", "#tácticadefútbol", "#delantero", "#desmarque", "#entrenadordefútbol", "#inteligenciatáctica"])},
      social={"en": dict(ig="The defender sees him. How does he get in behind? 👀\n\n🔴 Run in front of the defender → he sees it and goes with you\n🟢 Drift to his blind side first → he can't watch you and the ball together → then run in behind\n\nGet out of his sight first.",
                         tt="He can't mark what he can't see 👀 Drift to the blind side, then go.", yt="The blind-side run: get out of sight, then go ⚽",
                         pin="Strikers: do you start your runs in front of the defender or behind his shoulder? 👇"),
              "es": dict(ig="El central lo ve. ¿Cómo se mete a la espalda? 👀\n\n🔴 Corre por delante del defensor → te ve y te acompaña\n🟢 Primero vete a su lado ciego → no puede mirarte a ti y al balón → luego ataca la espalda\n\nPrimero sal de su vista.",
                         tt="No puede marcar lo que no ve 👀 Vete a su lado ciego y luego ataca.", yt="Desmarque al lado ciego: sal de su vista ⚽",
                         pin="Delanteros: ¿arrancan por delante del defensor o detrás de su hombro? 👇")})
    p = E.p
    p("A8", "A", "Central midfielder (ON THE BALL)", "Volante (CON BALÓN)", 62, 62)
    p("A9", "A", "Striker (THE RUNNER)", "Delantero (EL QUE SE DESMARCA)", 78, 57)
    p("A10", "A", "Attacking midfielder", "Mediapunta", 68, 40)
    p("A7", "A", "Right winger", "Extremo derecho", 75, 88)
    p("A11", "A", "Left winger", "Extremo izquierdo", 76, 14)
    p("D5", "D", "Right centre-back (THE KEY DEFENDER)", "Central derecho (EL DEFENSOR CLAVE)", 80.5, 56)
    p("D4", "D", "Left centre-back", "Central izquierdo", 81, 42)
    p("D2", "D", "Full-back marking A7", "Lateral que marca a A7", 79, 80)
    p("D3", "D", "Full-back (far side)", "Lateral (lado lejano)", 79, 22)
    p("D6", "D", "Holding midfielder", "Mediocampista de contención", 66, 55)
    p("D1", "D", "Goalkeeper", "Arquero", 97, 50)
    E.setup(holder="A8", ball=(62.6, 62), cam_target=(76, 54), fov=54,
            cam_desc="Behind and above team A, ~26 m behind target, 22 m high, looking toward +x; frame x 58-98")
    E.scene("Hook: marked striker", 3.5, ("HOW DOES HE GET IN?", "¿CÓMO SE METE?"),
            ("The defender sees him. How does he get in behind?", "El central lo ve. ¿Cómo se mete a la espalda?"),
            [hl(0.2, "D5", 2.8, "Vision cone from D5 toward the ball; A9 inside it."), hl(0.6, "A9", 2.4)],
            [o(0.2, 3.5, "vision_cone_white", "", "", "D5->ball"), o(0.8, 3.5, "label_chip_question", "IN BEHIND?", "¿A LA ESPALDA?", "A9")], move="slow push-in 5%",
            sfx=[(0.0, "low stadium ambience bed"), (2.7, "short riser 0.3 s")])
    E.scene("Setup: ball in midfield, space behind", 4.0, ("THE SETUP", "EL PUNTO DE PARTIDA"),
            ("Your midfielder has the ball. Your striker wants in behind.", "Tu volante tiene el balón. Tu delantero quiere la espalda."),
            [act(0.0, "idle", "A8", 0.0, "A8 on the ball, head up."), hl(0.3, "D5", 3.2, "Orange ring under D5.")],
            [o(0.0, 3.5, "label_chip_white", "YOUR MIDFIELDER", "TU VOLANTE", "A8"), o(0.4, 3.5, "label_chip_white", "YOUR STRIKER", "TU DELANTERO", "A9"),
             o(0.8, 3.5, "ground_zone_green_translucent", "SPACE", "ESPACIO", "polygon:(84,46)(95,46)(95,68)(84,68)")])
    E.scene("A · Runs in front: defender sees it", 7.0, ("A · IN FRONT", "A · POR DELANTE"),
            ("He runs in front of the defender. The defender sees it, goes with him and wins the ball.", "Corre por delante del defensor. El defensor lo ve, lo acompaña y gana el balón."),
            [mv(0.3, "A9", (88, 61), 1.6, "run_in_front", "Straight run across D5's face, inside his vision cone."),
             mv(0.4, "D5", (88.5, 59.5), 1.5, "track_goal_side", "D5 sees the run early, turns and stays goal-side."),
             mv(0.5, "D4", (84, 50), 1.4, "cover_shift"),
             ball(1.2, "A8", "through_pass", "D5", 1.0, notes="Through pass toward the channel. D5 is already there: interception at 2.2 s."),
             act(2.2, "interception", "D5", 0.0, "D5 intercepts. New ball holder: D5."), freeze_at(2.4, 4.6)],
            [o(0.3, 7.0, "run_line_dashed_red", "", "", "A9 path"), o(0.3, 7.0, "vision_cone_white", "", "", "D5->ball"),
             o(2.4, 7.0, "red_x_icon_and_ring", "HE SAW IT", "LO VIO", "D5")],
            transition="rewind_effect", sfx=[(1.2, "pass kick"), (2.2, "interception thud"), (2.4, "freeze click + short negative tone")],
            risk="A9 must stay inside the vision cone the whole run; D5 wins the ball cleanly (no foul). No counter-attack shown.")
    E.rewind(risk="Must end in the exact S2 state.")
    E.scene("B · Blind side first, then in behind", 9.0, ("B · BLIND SIDE", "B · LADO CIEGO"),
            ("Now he drifts to the defender's blind side. The defender can't watch him and the ball at once. Then he goes in behind.",
             "Ahora se va al lado ciego del defensor. No puede mirarlo a él y al balón a la vez. Entonces ataca la espalda."),
            [mv(0.2, "A9", (79.6, 47), 1.4, "drift_blind_side", "A9 walks/jogs behind D5's far shoulder, away from the ball. Outside the vision cone from 1.0 s."),
             mv(0.4, "D5", (80, 57.5), 1.0, "ball_watch_step", "D5 steps toward the ball, eyes on A8."),
             mv(2.2, "A9", (90, 58), 1.7, "run_off_shoulder", "Curved run behind D5 into the channel. Level with D4 (x 81) at the pass -> onside."),
             ball(2.3, "A8", "through_pass", "A9", 1.2, notes="Pass into A9's path. Arrives 3.5 s."),
             mv(2.7, "D5", (85, 56), 1.3, "turn_late", "D5 only reacts when the ball is played: late."),
             mv(2.4, "D4", (84, 47), 1.4, "cover_shift"), freeze_at(4.2, 4.8, "Freeze on A9's first touch. No shot, no goal.")],
            [o(0.2, 9.0, "vision_cone_white", "", "", "D5->ball"), o(0.6, 2.2, "label_chip_green", "BLIND SIDE", "LADO CIEGO", "A9"),
             o(2.2, 9.0, "run_line_dashed_green", "", "", "A9 path"), o(2.3, 3.5, "pass_line_solid_white", "", "", "A8->A9"), o(2.3, 3.1, "offside_line_dashed_white", "ONSIDE", "HABILITADO", "line at D4 x 81, A9 level"),
             o(4.2, 9.0, "label_chip_green_check", "IN BEHIND", "A LA ESPALDA", "A9")],
            move="follow ball, 0.2 s lag", transition="flash_to_freeze", sfx=[(2.3, "pass kick"), (4.2, "freeze click")],
            risk="A9 must leave the vision cone before running. Onside at the pass (18.8 s master).")
    E.still("Why: he can't watch both", 5.5, ("WHY", "POR QUÉ"),
            ("The defender watches the ball. Stand where his eyes can't follow you.", "El defensor mira el balón. Ubícate donde sus ojos no te sigan."),
            of=5, at=1.8, events=[hl(0.2, "D5", 2.5, "Vision cone pulses: ball inside, A9 outside."), hl(1.8, "A9", 3.5, "Green eye-slash icon over A9.")],
            overlays=[o(0.2, 5.5, "vision_cone_white", "", "", "D5->ball"), o(0.6, 5.5, "label_chip_orange", "WATCHING THE BALL", "MIRA EL BALÓN", "D5"),
                      o(1.8, 5.5, "eye_slash_icon_green", "OUT OF SIGHT", "FUERA DE SU VISTA", "A9")],
            ghosts=((3, 1.0), ["A9"]), sfx=[(0.0, "freeze click + ambience ducks -12 dB")], transition="dark_dissolve_0.4s",
            risk="Ghost of A9 from version A (35% opacity) shows where he was seen.")
    E.rule(5.0, ("Out of his sight, then in behind. Where would you start your run?", "Fuera de su vista, y luego a la espalda. ¿Desde dónde arrancarías?"),
           ("BLIND-SIDE RUN", "DESMARQUE AL LADO CIEGO"), [("Get out of his sight", "Sal de su vista"), ("Then run in behind", "Luego ataca su espalda")],
           ("Where would you start your run?", "¿Desde dónde arrancarías tu desmarque?"))
    return E
