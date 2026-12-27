"""EP013 · football · Switch of Play: Overload to Isolate (W53)."""
from epkit import *

def build():
    E = Ep("EP013", "football", "2026-W53", "2026-12-28",
      title=("Switch of Play: Overload to Isolate", "Cambio de frente: cargar para aislar"),
      brand=("PITCH IQ · SWITCH OF PLAY", "PITCH IQ · CAMBIO DE FRENTE"),
      hook=("Five players near the ball. The best option is far away.", "Cinco jugadores junto al balón. La mejor opción está lejos."),
      cta=("Would you switch it or keep it?", "¿Cambiarías de frente o insistirías?"),
      objective=("Use a crowded side to drag defenders, then switch the ball to isolate a 1v1 on the far side", "Usar un lado cargado para atraer rivales y cambiar de frente para dejar un uno contra uno en el lado contrario"),
      problem="The team keeps forcing passes on the crowded side, where the defenders are, and loses the ball.",
      solution="Keep the overload as bait, play back into the middle and switch quickly to the isolated winger before the defence slides.",
      takeaway="Overload one side; finish on the other.",
      fmt="error / rewind / solution", category="build-up / in possession", difficulty="intermediate", score=4.3,
      hypothesis="Wide camera test: does a wider frame (whole width) keep retention on mobile?",
      risk_notes="Player counts on screen (5 v 4, 1 v 1) are counts in this simulated scene, not statistics. Switch must be quick enough to be credible (~1.6 s flight).",
      key=["A8", "A6", "A7", "D2", "D3"],
      research=[
        "Sobrecargar para aislar (overload to isolate): un equipo acumula jugadores en un lado, atrae defensores hacia allí y luego cambia de frente para atacar el lado débil (fuentes 2 y 3).",
        "FIFA Training Centre (fuente 1) plantea un juego 8v6 donde cambiar de frente desde el lado fuerte del rival al débil crea superioridades 3v2 o 2v1.",
        "La lección: la superioridad del lado cargado no es para terminar allí, sino para abrir el otro lado. El cambio debe ser rápido; si el balón tarda, la defensa bascula.",
        "Ejemplo simulado. Los números en pantalla son conteos de jugadores de esta escena, no estadísticas.",
        "Revisión Codex 2026-12-24 (verificada 2026-12-25): FIFA (fuente nueva) explica el cambio de frente como mover al rival para abrir espacio en el otro lado. Coincide con el paquete. Se añade un recuadro del lado débil en S2 y S5, la única variable que Codex quiere medir.",
      ],
      sources=[("FIFA Training Centre — 8v6 small-sided game: switching play and creating overloads", "https://www.fifatrainingcentre.com/en/practice/talent-coach-programme/create-and-finish/8v6-small-sided-game-attacking-unbalanced-overloads.php", "Switching from the strong side to the weak side creates 3v2 / 2v1."),
               ("The Coaches' Voice — Overloads: football tactics explained", "https://learning.coachesvoice.com/cv/overloads-football-tactics-explained-guardiola-liverpool-messi/", "Overload-to-isolate principle."),
               ("Elite Soccer Coaching — Overload with a switch of play", "https://elitesoccercoaching.net/in-possession/overload-with-a-switch-of-play", "Movement to gain space for the switch."),
               ("FIFA Training Centre — Switch of play (in possession)", "https://www.fifatrainingcentre.com/en/game/game-analysis/in-possession/switch-of-play.php", "Moving the opponent opens spaces; switching exploits the far side (Codex review, read 2026-12-25).")],
      assumptions=["Se muestran 17 jugadores en un plano amplio de todo el ancho; el resto queda fuera de cuadro."],
      glossary=[("switch of play", "cambio de frente"), ("overload", "sobrecarga / superioridad"), ("isolate", "aislar"), ("weak side", "lado débil / lado contrario")],
      vo_notes_en=["Stress 'other' in the rule."], vo_notes_es=["'Cambio de frente' sin pausa. Acentuar 'otro' en la regla."],
      handoff=["Plano AMPLIO: todo el ancho (y 0-100) visible, cámara más alta que en EP007.",
               "Contadores en S6: '5 v 4' sobre el lado izquierdo y '1 v 1' sobre A7 vs D2. Son conteos de la escena, sin etiqueta ILLUSTRATIVE.",
               "Pase largo de A6 a A7 con parábola visible (z hasta ~6 m).", "Congelar en la recepción de A7. No mostrar regate ni gol."],
      qa=["S3: pass into the crowded side intercepted by D3", "S5: switch reaches A7 before D5/D8 finish sliding", "No goal shown", "Weak-side inset (FAR SIDE) visible in S2 and at the start of S5; it never covers the ball or the crowded side"],
      pub={"en": dict(titles=["Switch of play: overload one side, attack the other", "Five players near the ball... the answer is far away"],
                      desc="Five teammates on one side, five defenders following them. Forcing it there loses the ball. Use the crowd as bait: play back into the middle and switch quickly to the winger who is one against one.",
                      cover="OVERLOAD HERE, / *attack there*", tags=["#football", "#soccer", "#footballtactics", "#switchofplay", "#soccercoaching", "#footballiq"]),
           "es": dict(titles=["Cambio de frente: carga un lado, ataca el otro", "Cinco jugadores junto al balón... y la respuesta está lejos"],
                      desc="Cinco compañeros en un lado y cinco rivales siguiéndolos. Si insistes ahí, pierdes el balón. Usa la acumulación como carnada: vuelve al medio y cambia de frente rápido hacia el extremo que está uno contra uno.",
                      cover="CARGA AQUÍ, / *ataca allá*", tags=["#fútbol", "#tácticadefútbol", "#cambiodefrente", "#entrenadordefútbol", "#futbolamateur", "#inteligenciatáctica"])},
      social={"en": dict(ig="Five players near the ball. The best option is far away. 🔄\n\n🔴 Force it on the crowded side → ball lost\n🟢 Back to the middle → quick switch → your winger is 1v1 with space\n\nOverload one side, finish on the other.",
                         tt="Overload here, attack there 🔄 The switch of play.", yt="Switch of play: overload one side, attack the other ⚽",
                         pin="Who's the best switcher of play you've seen? 👇"),
              "es": dict(ig="Cinco jugadores junto al balón. La mejor opción está lejos. 🔄\n\n🔴 Insistir en el lado cargado → balón perdido\n🟢 Al medio → cambio de frente rápido → tu extremo queda uno contra uno con espacio\n\nCarga un lado y termina en el otro.",
                         tt="Carga aquí, ataca allá 🔄 El cambio de frente.", yt="Cambio de frente: carga un lado, ataca el otro ⚽",
                         pin="¿Quién es el mejor que has visto cambiando de frente? 👇")})
    p = E.p
    p("A8", "A", "Left central midfielder (ON THE BALL)", "Interior izquierdo (CON BALÓN)", 62, 30)
    p("A11", "A", "Left winger", "Extremo izquierdo", 76, 12); p("A3", "A", "Left-back", "Lateral izquierdo", 66, 8)
    p("A10", "A", "Attacking midfielder", "Mediapunta", 72, 34); p("A9", "A", "Striker", "Delantero", 80, 46)
    p("A6", "A", "Holding midfielder (THE SWITCHER)", "Volante de contención (EL DEL CAMBIO)", 55, 50)
    p("A7", "A", "Right winger (ISOLATED)", "Extremo derecho (AISLADO)", 78, 92); p("A2", "A", "Right-back", "Lateral derecho", 60, 80)
    p("D3", "D", "Full-back on A11", "Lateral sobre A11", 78, 16); p("D7", "D", "Winger tracking A3", "Extremo que sigue a A3", 68, 16)
    p("D6", "D", "Midfielder", "Volante", 66, 34); p("D8", "D", "Midfielder", "Volante", 70, 44)
    p("D4", "D", "Centre-back", "Central", 82, 32); p("D5", "D", "Centre-back", "Central", 82, 46)
    p("D11", "D", "Forward pressing A8", "Delantero que presiona a A8", 58, 36); p("D2", "D", "Far full-back on A7 (ALONE)", "Lateral lejano sobre A7 (SOLO)", 79, 84)
    p("D1", "D", "Goalkeeper", "Arquero", 97, 50)
    E.setup(holder="A8", ball=(62, 30), cam_target=(70, 50), fov=64,
            cam_desc="High behind team A, ~34 m behind target, 32 m high, looking toward +x; WIDE frame: full width y 0-100, x 50-100")
    E.scene("Hook: crowd on one side", 3.5, ("WHERE'S THE SPACE?", "¿DÓNDE ESTÁ EL ESPACIO?"),
            ("Five players near the ball. The best option is far away.", "Cinco jugadores junto al balón. La mejor opción está lejos."),
            [hl(0.2, "A7", 3.3, "Green ring pulses on the isolated A7.")], [o(0.6, 3.5, "label_chip_question", "FAR AWAY?", "¿LEJOS?", "A7")],
            move="slow push-in 3%", sfx=[(0.0, "low stadium ambience bed"), (3.2, "short riser 0.3 s")])
    E.scene("Setup: left side overloaded", 4.0, ("THE SETUP", "EL PUNTO DE PARTIDA"),
            ("Your team is crowding the left. Their defence followed.", "Tu equipo carga la izquierda. Su defensa los siguió."),
            [hl(0.3, "A8", 3.5)],
            [o(0.3, 4.0, "ground_zone_orange_translucent", "CROWDED", "CARGADO", "polygon:(56,4)(84,4)(84,48)(56,48)"),
             o(1.2, 4.0, "ground_zone_green_translucent", "FREE SIDE", "LADO LIBRE", "polygon:(66,70)(92,70)(92,99)(66,99)"),
             o(1.6, 4.0, "weak_side_inset_top_right", "FAR SIDE", "LADO DÉBIL", "inset: A7 vs D2 close-up")])
    E.scene("A · Forces it on the crowded side", 7.0, ("A · FORCE IT", "A · INSISTIR"),
            ("He keeps forcing it on the crowded side. Too many defenders there. Ball lost.", "Insiste por el lado cargado. Ahí hay demasiados rivales. Balón perdido."),
            [mv(0.3, "D3", (74, 15), 0.6, "step_in_lane", "D3 reads the pass and steps in."), mv(0.3, "D11", (60, 33), 0.6, "close_down"),
             ball(0.6, "A8", "pass_ground", "D3", 0.8, notes="Forced pass toward A11 in traffic: intercepted by D3."),
             act(1.4, "interception", "D3", 0.0, "New ball holder: D3."), freeze_at(1.6, 5.4)],
            [o(0.6, 1.4, "pass_line_solid_white", "", "", "A8->A11 (cut by D3)"), o(1.6, 7.0, "red_x_icon_and_ring", "TOO CROWDED", "DEMASIADA GENTE", "D3")],
            transition="rewind_effect", sfx=[(0.6, "pass kick"), (1.4, "interception thud"), (1.6, "freeze click + short negative tone")])
    E.rewind(risk="Must end in the exact S2 state.")
    E.scene("B · Back, then switch", 8.5, ("B · SWITCH", "B · CAMBIO"),
            ("Now the crowd stays on one side, and the ball goes to the other. Your winger is one against one, with space.",
             "Ahora la gente se queda en un lado y el balón va al otro. Tu extremo queda uno contra uno, con espacio."),
            [mv(0.3, "D3", (74, 15), 0.6, "step_in_lane", "Same read as in A: D3 steps in."), mv(0.3, "D11", (60, 33), 0.6, "close_down"),
             ball(0.4, "A8", "pass_ground", "A6", 0.8, notes="Back into the middle."),
             ball(1.4, "A6", "switch_pass", "A7", 1.6, notes="Long diagonal switch, ~37 m, lofted (z up to ~6 m)."),
             mv(1.6, "D5", (83, 56), 1.6, "slide_late"), mv(1.6, "D8", (70, 54), 1.6, "slide_late"),
             mv(2.0, "D2", (80, 86), 1.0, "set_1v1", "D2 alone against A7."), freeze_at(3.2, 5.3, "Freeze on A7's first touch: 1v1 with space. No outcome.")],
            [o(0.4, 1.2, "pass_line_solid_white", "", "", "A8->A6"), o(1.4, 3.0, "pass_arc_white", "", "", "A6->A7"),
             o(3.2, 8.5, "label_chip_green_check", "1 v 1 + SPACE", "1 v 1 + ESPACIO", "A7"), o(0.4, 1.4, "weak_side_inset_top_right", "FAR SIDE", "LADO DÉBIL", "inset: A7 vs D2 close-up")],
            move="wide follow of the ball, 0.3 s lag", transition="flash_to_freeze", sfx=[(0.4, "pass kick"), (1.4, "long pass strike"), (3.2, "freeze click")],
            risk="The switch must arrive before D5/D8 finish sliding (master ~22.9 s).")
    E.still("Why: the crowd is bait", 6.0, ("WHY", "POR QUÉ"),
            ("The crowd isn't there to finish the move. It's there to pull them over.", "La acumulación no está para terminar la jugada. Está para arrastrarlos."),
            of=5, at=1.4, events=[hl(0.2, "A6", 5.5, "Counters appear over each side.")],
            overlays=[o(0.2, 6.0, "count_chip_orange", "5 v 4", "5 v 4", "left side"), o(1.2, 6.0, "count_chip_green", "1 v 1", "1 v 1", "A7 vs D2"),
                      o(2.0, 6.0, "pass_arc_white_dashed", "", "", "A6->A7")],
            transition="dark_dissolve_0.4s", sfx=[(0.0, "freeze click + ambience ducks -12 dB")])
    E.rule(5.0, ("Overload one side, finish on the other. Would you switch it?", "Carga un lado y termina en el otro. ¿Cambiarías de frente?"),
           ("OVERLOAD TO ISOLATE", "CARGAR PARA AISLAR"), [("Overload one side", "Carga un lado"), ("Then switch to the free side", "Luego cambia al lado libre")],
           ("Would you switch it or keep it?", "¿Cambiarías de frente o insistirías?"))
    return E
