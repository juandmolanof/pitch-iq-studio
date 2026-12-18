"""EP032 · football · Attack the Near Post (2027-W03)."""
from epkit import *

def build():
    E = Ep("EP032", "football", "2027-W03", "2027-01-20",
      title=("Attack the Near Post", "Ataca el primer palo"),
      brand=("PITCH IQ · NEAR POST", "PITCH IQ · PRIMER PALO"),
      hook=("Great cross. Nobody gets there. Whose fault?", "Gran centro. Nadie llega. ¿De quién es la culpa?"),
      cta=("Near post or far post: where do you go?", "¿Primer o segundo palo: adónde vas?"),
      objective=("Attack the near post in front of the defender instead of waiting for the cross to arrive", "Atacar el primer palo por delante del defensor en lugar de esperar a que llegue el centro"),
      problem="The striker waits on the penalty spot; the defender steps across in front of him and clears the low cross.",
      solution="Feint toward the far post, then dart to the near post as the crosser lifts his head, getting in front of the defender first.",
      takeaway="Don't wait for the cross; attack the near post in front of the defender.",
      fmt="error / rewind / solution", category="finishing movement", difficulty="beginner", score=4.3,
      hypothesis="Striker movement for young players: does 'whose fault?' framing increase comments?",
      risk_notes="Freeze at the moment of contact with the ball; no goal or save shown. The striker is behind the ball at the cross (not offside).",
      key=["A9", "A7", "D4"],
      research=[
        "Soccer Coach Weekly (fuente 1): dirigirse primero al segundo palo antes de atacar el primero; anticipar el centro cuando el compañero levanta la cabeza o llega a la línea de fondo.",
        "En el video, el delantero está detrás del balón cuando sale el centro (no hay fuera de juego).",
      ],
      sources=[("Soccer Coach Weekly — Attack the near post", "https://www.soccercoachweekly.net/practice-plans/smart-sessions-core-skills/attack-the-near-post/", "Head toward the far post before attacking the near post; anticipate the cross.")],
      assumptions=["Centro raso desde la línea de fondo derecha. Arco en x 100; palos en y 44,6 y 55,4."],
      glossary=[("near post", "primer palo"), ("far post", "segundo palo"), ("cross", "centro"), ("byline", "línea de fondo")],
      vo_notes_en=["S5 fast and punchy."], vo_notes_es=["S5 rápido."],
      handoff=["S3: A9 espera quieto en el punto penal; D4 se cruza por delante y despeja. Congelar en el despeje.",
               "S5: A9 amaga al segundo palo y entra al primero por delante de D4. Congelar en el contacto, sin gol ni atajada."],
      qa=["A9 behind the ball when the cross is played", "No goal or save shown"],
      pub={"en": dict(titles=["Attack the near post", "Great cross, nobody gets there. Whose fault?"],
                      desc="Waiting on the penalty spot lets the defender step in front and clear the cross. Feint to the far post, then dart to the near post as the crosser lifts his head, and get there first.",
                      cover="DON'T WAIT / *attack the near post*", tags=["#football", "#soccer", "#footballtactics", "#striker", "#finishing", "#footballiq"]),
           "es": dict(titles=["Ataca el primer palo", "Gran centro, nadie llega. ¿De quién es la culpa?"],
                      desc="Si esperas en el punto penal, el defensor se cruza por delante y despeja. Amaga al segundo palo y entra al primero cuando el que centra levanta la cabeza: llegas primero.",
                      cover="NO ESPERES / *ataca el primer palo*", tags=["#fútbol", "#tácticadefútbol", "#delantero", "#definición", "#entrenadordefútbol", "#inteligenciatáctica"])},
      social={"en": dict(ig="Great cross. Nobody gets there. Whose fault? 🎯\n\n🔴 Wait on the penalty spot → the defender steps in front → cleared\n🟢 Feint far post, dart to the near post as he lifts his head → first to the ball\n\nDon't wait for the cross. Attack it.",
                         tt="Don't wait for the cross 🎯 Attack the near post.", yt="Attack the near post ⚽",
                         pin="Near post or far post: where do you go? 👇"),
              "es": dict(ig="Gran centro. Nadie llega. ¿De quién es la culpa? 🎯\n\n🔴 Esperar en el punto penal → el defensor se cruza → despeje\n🟢 Amagar al segundo palo y entrar al primero cuando levanta la cabeza → llegas primero\n\nNo esperes el centro. Atácalo.",
                         tt="No esperes el centro 🎯 Ataca el primer palo.", yt="Ataca el primer palo ⚽",
                         pin="¿Primer o segundo palo: adónde vas tú? 👇")})
    p = E.p
    p("A7", "A", "Right winger (ON THE BALL, at the byline)", "Extremo derecho (CON BALÓN, en la línea de fondo)", 94, 88); p("A9", "A", "Striker", "Delantero", 87, 48)
    p("A10", "A", "Attacking midfielder", "Mediapunta", 80, 40); p("D4", "D", "Centre-back", "Central", 90, 52); p("D5", "D", "Centre-back", "Central", 91, 42)
    p("D2", "D", "Full-back", "Lateral", 92, 82); p("D1", "D", "Goalkeeper", "Arquero", 99, 51)
    E.setup(holder="A7", ball=(94.6, 87.5), cam_target=(92, 55), fov=52, cam_desc="High behind the goal line on the far side, ~22 m from target, 18 m high, looking at the six-yard box")
    E.scene("Hook: nobody gets there", 3.5, ("WHOSE FAULT?", "¿DE QUIÉN?"), ("Great cross. Nobody gets there. Whose fault?", "Gran centro. Nadie llega. ¿De quién es la culpa?"),
            [hl(0.2, "A9", 3.3)], [o(0.6, 3.5, "label_chip_question", "?", "?", "A9")], move="slow push-in 5%", sfx=[(0.0, "low stadium ambience bed"), (3.2, "short riser 0.3 s")])
    E.scene("Setup: byline", 3.5, ("THE SETUP", "EL PUNTO DE PARTIDA"), ("Your winger reaches the byline. Watch the near post.", "Tu extremo llega al fondo. Mira el primer palo."),
            [hl(0.3, "A7", 3.0)], [o(0.6, 3.5, "ground_zone_neutral", "NEAR POST", "PRIMER PALO", "polygon:(94,52)(100,52)(100,60)(94,60)")])
    E.scene("A · Waits", 6.5, ("A · WAITS", "A · ESPERA"), ("He waits on the spot. The defender steps across in front of him and clears it.", "Espera en el punto penal. El defensor se cruza por delante y despeja."),
            [mv(0.0, "A9", (88, 49), 0.6, "wait"), mv(0.6, "D4", (93, 57), 0.6, "step_across"), ball(0.8, "A7", "cross_ground", "D4", 0.7),
             ball(1.5, "D4", "clearance", None, 0.8, to=(75, 75)), freeze_at(1.7, 4.8, "Freeze on the clearance.")],
            [o(0.8, 1.5, "pass_line_solid_white", "", "", "A7->D4"), o(1.7, 6.5, "red_x_icon_and_ring", "CLEARED", "DESPEJADO", "D4")],
            transition="rewind_effect", sfx=[(0.8, "cross"), (1.5, "clearance"), (1.7, "freeze click + short negative tone")])
    E.rewind(risk="Must end in the exact S2 state.")
    E.scene("B · Attacks the near post", 8.0, ("B · NEAR POST", "B · PRIMER PALO"), ("Now he feints to the far post, then darts to the near post as the winger lifts his head. First to the ball.", "Ahora amaga al segundo palo y entra al primero cuando el extremo levanta la cabeza. Llega primero."),
            [mv(0.0, "A9", (88, 42), 0.6, "fake_far_post"), mv(0.6, "A9", (95, 56), 1.4, "near_post_dart"), mv(0.8, "D4", (92, 53), 0.8, "react_late"),
             ball(1.4, "A7", "cross_ground", "A9", 0.7), freeze_at(2.1, 5.9, "Freeze at the contact, no goal or save.")],
            [o(0.0, 0.6, "run_line_dashed_blue", "", "", "A9 feint"), o(0.6, 2.0, "run_line_dashed_green", "", "", "A9 dart"),
             o(1.4, 2.1, "pass_line_solid_white", "", "", "A7->A9"), o(2.1, 8.0, "label_chip_green_check", "FIRST TO IT", "LLEGA PRIMERO", "A9")],
            transition="flash_to_freeze", sfx=[(1.4, "cross"), (2.1, "freeze click")])
    E.still("Why: in front of him", 6.0, ("WHY", "POR QUÉ"), ("Get in front of the defender and he can't clear it. Waiting gives him the ball.", "Si te pones por delante del defensor, no puede despejar. Esperar le regala el balón."),
            of=5, at=2.0, ghosts=((3, 1.4), ["A9"]), events=[hl(0.2, "A9", 5.5)],
            overlays=[o(0.2, 6.0, "label_chip_white", "IN FRONT", "POR DELANTE", "A9")],
            transition="dark_dissolve_0.4s", sfx=[(0.0, "freeze click + ambience ducks -12 dB")])
    E.rule(5.0, ("Don't wait for the cross, attack the near post. Where do you go?", "No esperes el centro, ataca el primer palo. ¿Adónde vas?"),
           ("NEAR POST", "PRIMER PALO"), [("Feint far, then go near", "Amaga al segundo, entra al primero"), ("Get in front of the defender", "Ponte por delante del defensor")],
           ("Near post or far post: where do you go?", "¿Primer o segundo palo: adónde vas?"))
    return E
