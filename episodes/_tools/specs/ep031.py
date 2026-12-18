"""EP031 · football · The False Nine (2027-W03)."""
from epkit import *

def build():
    E = Ep("EP031", "football", "2027-W03", "2027-01-18",
      title=("The False Nine: Drop to Open the Door", "El falso nueve: bajar para abrir la puerta"),
      brand=("PITCH IQ · FALSE NINE", "PITCH IQ · FALSO NUEVE"),
      hook=("The striker runs away from goal. On purpose. Why?", "El delantero se aleja del arco. A propósito. ¿Por qué?"),
      cta=("Classic nine or false nine?", "¿Nueve clásico o falso nueve?"),
      objective=("Show how a striker dropping deep drags a centre-back out and opens space behind for a runner", "Mostrar cómo el delantero que baja arrastra a un central y abre espacio a la espalda para otro"),
      problem="The striker stays high between two centre-backs: two against one, back to goal, nothing opens.",
      solution="The striker drops into midfield; if a centre-back follows, the space he leaves is attacked by a winger's diagonal run.",
      takeaway="If he follows you, someone else gets his space.",
      fmt="error / rewind / solution", category="movement / roles", difficulty="intermediate", score=4.3,
      hypothesis="Role explainer: does a famous-concept title ('false nine') outperform principle titles in search and saves?",
      risk_notes="Real players are not named or shown. If the centre-back doesn't follow, the false nine is free between the lines (mentioned in the still).",
      key=["A9", "A11", "D4", "A8"],
      research=[
        "El falso nueve juega como delantero que retrocede al mediocampo; al bajar, puede arrastrar a los centrales fuera de posición y crear espacio detrás de la defensa para extremos o mediapuntas (fuente 1).",
        "Si el central no lo sigue, el delantero recibe libre entre líneas: es el dilema que crea el rol (fuente 1).",
        "El video muestra el caso en que el central sigue al delantero y el extremo ataca el espacio.",
      ],
      sources=[("FC Barcelona US — The false nine: origin and strategy explained", "https://fcbarcelona.us/false-nine-soccer/", "Dropping deep drags central defenders out, creating space behind for wingers or attacking midfielders."),
               ("Coaches' Voice — The half-spaces: football tactics explained", "https://learning.coachesvoice.com/cv/half-spaces-football-tactics-explained/", "Context: receiving between the lines and runners into channels.")],
      assumptions=["Se muestra el frente de ataque: 6 atacantes y 6 defensores."],
      glossary=[("false nine", "falso nueve"), ("drop deep", "bajar / retrasarse"), ("diagonal run", "diagonal / desmarque en diagonal"), ("drag a defender", "arrastrar a un defensor")],
      vo_notes_en=["Stress 'on purpose' in S1."], vo_notes_es=["Marcar 'a propósito' en S1."],
      handoff=["S3: A9 se queda entre D4 y D5; recibe de espaldas y los dos centrales cierran. Congelar sin pérdida.",
               "S5: A9 baja a x 68; D4 lo sigue; el hueco de D4 en verde; A11 ataca en diagonal. A11 en posición legal al salir el pase (detrás de D5)."],
      qa=["S5: A11 behind D5's line at the pass", "D4 visibly leaves the back line", "No goal shown"],
      pub={"en": dict(titles=["The false nine: drop to open the door", "The striker runs away from goal on purpose. Why?"],
                      desc="A striker who stays high between two centre-backs is two against one. Drop into midfield and if a centre-back follows, the space he leaves is attacked by a winger's diagonal run.",
                      cover="AWAY FROM GOAL / *on purpose*", tags=["#football", "#soccer", "#footballtactics", "#falsenine", "#soccercoaching", "#footballiq"]),
           "es": dict(titles=["El falso nueve: bajar para abrir la puerta", "El delantero se aleja del arco a propósito. ¿Por qué?"],
                      desc="Un delantero que se queda entre dos centrales juega dos contra uno. Si baja al medio y un central lo sigue, el espacio que deja lo ataca un extremo en diagonal.",
                      cover="LEJOS DEL ARCO / *a propósito*", tags=["#fútbol", "#tácticadefútbol", "#falsonueve", "#delantero", "#entrenadordefútbol", "#inteligenciatáctica"])},
      social={"en": dict(ig="The striker runs away from goal. On purpose. Why? 🚪\n\n🔴 Stays between two centre-backs → 2 v 1, back to goal\n🟢 Drops into midfield → a centre-back follows → the winger attacks the space he left\n\nIf he follows you, someone else gets his space.",
                         tt="Away from goal, on purpose 🚪 The false nine.", yt="The false nine: drop to open the door ⚽",
                         pin="Classic nine or false nine: which do you prefer? 👇"),
              "es": dict(ig="El delantero se aleja del arco. A propósito. ¿Por qué? 🚪\n\n🔴 Se queda entre dos centrales → 2 contra 1, de espaldas\n🟢 Baja al medio → un central lo sigue → el extremo ataca el espacio que dejó\n\nSi te sigue, otro se queda con su espacio.",
                         tt="Lejos del arco, a propósito 🚪 El falso nueve.", yt="El falso nueve: bajar para abrir la puerta ⚽",
                         pin="¿Nueve clásico o falso nueve? 👇")})
    p = E.p
    p("A8", "A", "Central midfielder (ON THE BALL)", "Interior (CON BALÓN)", 58, 55); p("A9", "A", "Striker (THE FALSE NINE)", "Delantero (EL FALSO NUEVE)", 82, 48)
    p("A11", "A", "Left winger (THE RUNNER)", "Extremo izquierdo (EL QUE ATACA)", 76, 22); p("A7", "A", "Right winger", "Extremo derecho", 76, 82)
    p("D4", "D", "Centre-back", "Central", 84, 44); p("D5", "D", "Centre-back", "Central", 84, 56); p("D2", "D", "Full-back", "Lateral", 82, 20)
    p("D3", "D", "Full-back", "Lateral", 82, 82); p("D6", "D", "Midfielder", "Volante", 70, 58)
    E.setup(holder="A8", ball=(58.6, 55), cam_target=(76, 46), fov=58, cam_desc="High behind the attack, ~28 m behind target, 26 m high, looking toward +x; frame x 54-100")
    E.scene("Hook: away from goal", 3.5, ("WHY?", "¿POR QUÉ?"), ("The striker runs away from goal. On purpose.", "El delantero se aleja del arco. A propósito."),
            [hl(0.2, "A9", 3.3)], [o(0.6, 3.5, "label_chip_question", "ON PURPOSE?", "¿A PROPÓSITO?", "A9")], move="slow push-in 5%", sfx=[(0.0, "low stadium ambience bed"), (3.2, "short riser 0.3 s")])
    E.scene("Setup: between two", 4.0, ("THE SETUP", "EL PUNTO DE PARTIDA"), ("Your striker is between two centre-backs.", "Tu delantero está entre dos centrales."),
            [hl(0.3, "A9", 3.5)], [o(0.6, 4.0, "count_chip_orange", "2 v 1", "2 contra 1", "D4, D5")])
    E.scene("A · Stays high", 6.5, ("A · STAYS", "A · SE QUEDA"), ("He stays high. He gets it with his back to goal, and both centre-backs close him.", "Se queda arriba. La recibe de espaldas y los dos centrales lo cierran."),
            [ball(0.6, "A8", "pass_ground", "A9", 0.8), mv(1.0, "D4", (81, 46.5), 0.5, "close"), mv(1.0, "D5", (81, 51), 0.5, "close"), freeze_at(1.6, 4.9)],
            [o(0.6, 1.4, "pass_line_solid_white", "", "", "A8->A9"), o(1.6, 6.5, "red_x_icon_and_ring", "BACK TO GOAL", "DE ESPALDAS", "A9")],
            transition="rewind_effect", sfx=[(0.6, "pass kick"), (1.6, "freeze click + short negative tone")])
    E.rewind(risk="Must end in the exact S2 state.")
    E.scene("B · Drops", 8.5, ("B · DROPS", "B · BAJA"), ("Now he drops into midfield. A centre-back follows him, and the winger attacks the space he left.", "Ahora baja al medio. Un central lo sigue, y el extremo ataca el espacio que dejó."),
            [mv(0.0, "A9", (68, 50), 1.8, "drop_deep"), mv(0.2, "D4", (73, 49), 1.8, "follow_out"), mv(0.8, "A11", (90, 40), 2.2, "diagonal_run"),
             mv(1.2, "D2", (86, 30), 1.6, "chase"), ball(1.8, "A8", "through_pass", "A11", 1.1), freeze_at(3.0, 5.5, "Freeze as A11 collects in the space, no shot.")],
            [o(0.4, 8.5, "ground_zone_green_translucent", "HIS SPACE", "SU ESPACIO", "polygon:(80,36)(92,36)(92,50)(80,50)"),
             o(1.8, 2.9, "pass_line_solid_white", "", "", "A8->A11"), o(3.0, 8.5, "label_chip_green_check", "DOOR OPEN", "PUERTA ABIERTA", "A11")],
            transition="flash_to_freeze", sfx=[(1.8, "pass kick"), (3.0, "freeze click")])
    E.still("Why: follow or stay", 6.0, ("WHY", "POR QUÉ"), ("If he follows, the space opens behind. If he stays, the striker is free. Either way, you win.", "Si lo sigue, se abre la espalda. Si se queda, el delantero está libre. Ganas igual."),
            of=5, at=1.8, events=[hl(0.2, "D4", 5.5)], overlays=[o(0.2, 6.0, "split_arrows_orange", "FOLLOW OR STAY?", "¿SEGUIR O QUEDARSE?", "D4")],
            transition="dark_dissolve_0.4s", sfx=[(0.0, "freeze click + ambience ducks -12 dB")])
    E.rule(5.0, ("If he follows you, someone gets his space. Classic or false nine?", "Si te sigue, otro gana su espacio. ¿Nueve clásico o falso?"),
           ("FALSE NINE", "FALSO NUEVE"), [("Drop into midfield", "Baja al medio"), ("A runner takes his space", "Otro ataca su espacio")],
           ("Classic nine or false nine?", "¿Nueve clásico o falso nueve?"))
    return E
