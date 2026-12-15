"""EP025 · football · Stay Onside: Curve Your Run (2027-W02)."""
from epkit import *

def build():
    E = Ep("EP025", "football", "2027-W02", "2027-01-11",
      title=("Stay Onside: Curve Your Run", "No quedes en fuera de juego: curva tu desmarque"),
      brand=("PITCH IQ · STAY ONSIDE", "PITCH IQ · HABILITADO"),
      hook=("Fastest player on the pitch. Flagged every time. Why?", "El más rápido de la cancha. Siempre en fuera de juego. ¿Por qué?"),
      cta=("Do you run straight or curve your run?", "¿Corres recto o curvas tu desmarque?"),
      objective=("Time and shape the run so you are level or behind the last defender when the pass is played", "Dar tiempo y forma al desmarque para estar en línea o detrás del último defensor cuando sale el pase"),
      problem="The striker sprints straight in behind before the pass is played and is in an offside position at the moment of the pass.",
      solution="Run across, along the defensive line, and bend the run forward only as the pass is played, so he is level or behind and already moving.",
      takeaway="Run along the line, then bend it forward when the pass is played.",
      fmt="error / rewind / solution", category="movement / rules", difficulty="beginner", score=4.3,
      hypothesis="Rule + movement: does the offside line graphic (Law 11 moment of the pass) raise saves among younger players?",
      risk_notes="Offside position is judged when a team-mate plays or touches the ball (Law 11); level with the second-last opponent is onside. The video shows a clear case, not a marginal one.",
      key=["A9", "A8", "D4", "D5"],
      research=[
        "Regla 11 de la IFAB (fuente 1) y su versión de la FA (fuente 2): se está en posición de fuera de juego si alguna parte de la cabeza, el cuerpo o los pies está en campo rival y más cerca de la línea de meta que el balón y el penúltimo adversario; no lo está si está en línea con el penúltimo adversario.",
        "La posición se juzga en el momento en que un compañero juega o toca el balón (fuente 1).",
        "Recurso de entrenamiento (deducción didáctica): correr en curva a lo largo de la línea mantiene al delantero en línea hasta el pase y le permite salir ya en movimiento.",
      ],
      sources=[("IFAB — Law 11: Offside", "https://www.theifab.com/laws/latest/offside/", "Offside position judged when the ball is played by a team-mate; level is not offside."),
               ("The FA — Law 11: Offside", "https://www.thefa.com/football-rules-governance/lawsandrules/laws/football-11-11/law-11---offside", "Not in an offside position if level with the second-last opponent.")],
      assumptions=["El arquero rival es el último adversario; la línea D4-D5 marca al penúltimo."],
      glossary=[("offside", "fuera de juego / offside"), ("onside", "habilitado / en posición legal"), ("curved run", "desmarque en curva / en diagonal"), ("the line", "la línea defensiva")],
      vo_notes_en=["S6: 'when the pass is played' slower."], vo_notes_es=["S6: 'cuando sale el pase' más lento."],
      handoff=["Línea de fuera de juego vertical (blanca) a la altura del penúltimo defensor, visible en S3, S5 y S6.",
               "S3: congelar EXACTAMENTE en el instante del pase, con A9 por delante de la línea, banderín del asistente.",
               "S5: en el instante del pase A9 está detrás de la línea; congelar con A9 recibiendo, sin remate."],
      qa=["S3 at the pass: A9 ahead of D4/D5 (clear offside)", "S5 at the pass: A9 behind the line", "No goal shown"],
      pub={"en": dict(titles=["Stay onside: curve your run", "Fastest player, flagged every time. Why?"],
                      desc="Offside is judged the moment the pass is played. Sprint straight in behind too early and you're flagged. Run along the line, then bend it forward as the pass is played: level, onside and already moving.",
                      cover="FLAGGED AGAIN? / *curve it*", tags=["#football", "#soccer", "#footballtactics", "#offside", "#strikertips", "#footballiq"]),
           "es": dict(titles=["No quedes en fuera de juego: curva tu desmarque", "El más rápido, siempre en offside. ¿Por qué?"],
                      desc="El fuera de juego se juzga cuando sale el pase. Si arrancas recto demasiado pronto, te pitan. Corre a lo largo de la línea y curva hacia adelante cuando sale el pase: habilitado y ya en carrera.",
                      cover="¿OTRA VEZ OFFSIDE? / *curva la carrera*", tags=["#fútbol", "#tácticadefútbol", "#fueradejuego", "#delantero", "#entrenadordefútbol", "#inteligenciatáctica"])},
      social={"en": dict(ig="Fastest player on the pitch. Flagged every time. Why? 🚩\n\n📘 Offside is judged the moment the pass is played\n🔴 Sprint straight in behind too early → flagged\n🟢 Run along the line, bend it forward as the pass is played → onside and already moving",
                         tt="Flagged every time? 🚩 Curve your run.", yt="Stay onside: curve your run ⚽",
                         pin="Tag the striker who's always offside 😅👇"),
              "es": dict(ig="El más rápido de la cancha. Siempre en fuera de juego. ¿Por qué? 🚩\n\n📘 El offside se juzga cuando sale el pase\n🔴 Arrancar recto demasiado pronto → banderín\n🟢 Correr a lo largo de la línea y curvar cuando sale el pase → habilitado y en carrera",
                         tt="¿Siempre en offside? 🚩 Curva tu desmarque.", yt="No quedes en fuera de juego: curva tu desmarque ⚽",
                         pin="Etiqueta al delantero que siempre queda en offside 😅👇")})
    p = E.p
    p("A8", "A", "Central midfielder (ON THE BALL)", "Interior (CON BALÓN)", 60, 55); p("A9", "A", "Striker (THE RUNNER)", "Delantero (EL QUE CORRE)", 78, 40)
    p("A10", "A", "Attacking midfielder", "Mediapunta", 68, 66); p("D4", "D", "Centre-back", "Central", 80, 44); p("D5", "D", "Centre-back", "Central", 80, 58)
    p("D6", "D", "Midfielder", "Volante", 66, 50); p("D1", "D", "Goalkeeper", "Arquero", 98, 50)
    E.setup(holder="A8", ball=(60.6, 55), cam_target=(78, 50), fov=54, cam_desc="Side-high camera along the offside line, ~25 m from target, 20 m high; the offside line reads vertically in frame")
    E.scene("Hook: flagged", 3.5, ("WHY?", "¿POR QUÉ?"), ("Fastest player on the pitch. Flagged every time. Why?", "El más rápido de la cancha. Siempre en offside. ¿Por qué?"),
            [hl(0.2, "A9", 3.3)], [o(0.6, 3.5, "flag_icon_red", "OFFSIDE", "FUERA DE JUEGO", "A9")], move="slow push-in 5%", sfx=[(0.0, "low stadium ambience bed"), (3.2, "short riser 0.3 s")])
    E.scene("Setup: the line", 4.0, ("THE SETUP", "EL PUNTO DE PARTIDA"), ("Offside is judged the moment the pass is played.", "El fuera de juego se juzga cuando sale el pase."),
            [hl(0.3, "A9", 3.5)], [o(0.3, 4.0, "offside_line_white", "THE LINE", "LA LÍNEA", "x 80")])
    E.scene("A · Straight, too early", 6.5, ("A · TOO EARLY", "A · DEMASIADO PRONTO"), ("He sprints straight in behind too early. At the pass, he's past the line.", "Arranca recto demasiado pronto. Cuando sale el pase, ya pasó la línea."),
            [mv(0.2, "A9", (84, 42), 1.0, "straight_run"), ball(1.0, "A8", "through_pass", None, 1.0, to=(92, 44)), freeze_at(1.05, 5.45, "Freeze at the instant of the pass.")],
            [o(0.0, 6.5, "offside_line_white", "", "", "x 80"), o(1.05, 6.5, "flag_icon_red", "OFFSIDE", "FUERA DE JUEGO", "A9")],
            transition="rewind_effect", sfx=[(1.0, "pass kick"), (1.05, "whistle + freeze click")])
    E.rewind(risk="Must end in the exact S2 state.")
    E.scene("B · Along the line, then bend", 8.0, ("B · CURVE IT", "B · CURVA"),
            ("Now he runs along the line and bends it forward as the pass is played. Onside, and already moving.", "Ahora corre a lo largo de la línea y curva hacia adelante cuando sale el pase. Habilitado y ya en carrera."),
            [mv(0.0, "A9", (79.5, 50), 1.0, "curved_run_along_line"), ball(1.0, "A8", "through_pass", "A9", 1.4),
             mv(1.0, "A9", (90, 50), 1.4, "bend_in_behind"), mv(1.2, "D4", (86, 47), 1.4, "turn_and_chase"), mv(1.2, "D5", (85, 56), 1.4, "turn_and_chase"),
             freeze_at(2.5, 5.5, "Freeze as A9 collects in behind, no shot.")],
            [o(0.0, 8.0, "offside_line_white", "", "", "x 80"), o(0.0, 1.0, "run_line_dashed_blue", "", "", "A9 curve"),
             o(1.0, 2.4, "pass_line_solid_white", "", "", "A8->A9"), o(1.05, 8.0, "label_chip_green_check", "ONSIDE", "HABILITADO", "A9")],
            transition="flash_to_freeze", sfx=[(1.0, "pass kick"), (2.5, "freeze click")])
    E.still("Why: level at the pass", 6.0, ("WHY", "POR QUÉ"),
            ("Level when the pass is played, then already running. The defenders have to turn.", "En línea cuando sale el pase, y ya corriendo. Los defensores tienen que girarse."),
            of=5, at=1.0, ghosts=((3, 1.0), ["A9"]), events=[hl(0.2, "A9", 5.5)],
            overlays=[o(0.2, 6.0, "offside_line_white", "AT THE PASS", "CUANDO SALE EL PASE", "x 80"), o(1.6, 6.0, "source_chip_small", "IFAB Law 11", "Regla 11 IFAB", "screen")],
            transition="dark_dissolve_0.4s", sfx=[(0.0, "freeze click + ambience ducks -12 dB")])
    E.rule(5.0, ("Run along the line, bend it on the pass. Straight or curved?", "Corre por la línea, curva con el pase. ¿Recto o en curva?"),
           ("STAY ONSIDE", "HABILITADO"), [("Run along the line", "Corre a lo largo de la línea"), ("Bend it as the pass is played", "Curva cuando sale el pase")],
           ("Do you run straight or curve your run?", "¿Corres recto o curvas tu desmarque?"))
    return E
