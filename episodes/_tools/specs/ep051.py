"""EP051 · football · The Goalkeeper Behind a High Line (2027-W06). Lesson for the defending team (orange)."""
from epkit import *

def build():
    E = Ep("EP051", "football", "2027-W06", "2027-02-12",
      title=("High Line? Your Keeper Starts High", "¿Línea alta? Tu arquero arranca adelantado"),
      brand=("PITCH IQ · SWEEPER KEEPER", "PITCH IQ · ARQUERO LÍBERO"),
      hook=("Great high line. One ball over the top and it's over. Whose job was it?", "Gran línea alta. Un balón a la espalda y se acabó. ¿De quién era?"),
      cta=("Goalkeepers: on your line or off it?", "Arqueros: ¿en la línea o adelantados?"),
      objective=("With a high defensive line, the goalkeeper starts high to defend the space behind it", "Con la línea defensiva alta, el arquero se adelanta para defender el espacio a la espalda"),
      problem="The back line is high but the goalkeeper stays on his goal line; a ball over the top leaves the striker alone with a huge space.",
      solution="The goalkeeper starts high, near the edge of his box, reads the pass early and gets to the ball first, clearing it with his feet.",
      takeaway="A high line needs a high keeper; someone has to own the space behind.",
      fmt="error / rewind / solution", category="goalkeeping / defending", difficulty="intermediate", score=4.2,
      hypothesis="Goalkeeper-specific topic: do goalkeepers save and share a role-specific episode more?",
      risk_notes="Outside his area the goalkeeper can't handle the ball: he clears with his feet. No goal shown.",
      key=["D1", "A9", "D4"],
      research=[
        "Elite GK Academy (fuente 1): el 'sweeper keeper' toma una posición de inicio agresiva para defender el espacio a la espalda de una línea alta y anular los balones filtrados.",
        "Sparkle Soccer Academy (fuente 2): una línea alta necesita un arquero que la acompañe; empieza alto, lee el pase pronto y llega primero.",
        "Regla 12: fuera de su área el arquero no puede tocar el balón con la mano; en el video despeja con el pie.",
      ],
      sources=[("Elite GK Academy — What is a sweeper keeper?", "https://elitegkacademy.com/what-is-a-sweeper-keeper/", "Aggressive start position to defend the space behind a high line."),
               ("Sparkle Soccer Academy — Sweeper keeper explained simply", "https://www.sparklesocceracademy.com/sweeper-keeper-explained/", "Starts high, reads the pass early, gets there first.")],
      assumptions=["El 'tú' del video es el arquero naranja (D1). Arco de la defensa en x 100; borde del área en x 84,3."],
      glossary=[("sweeper keeper", "arquero líbero / arquero que juega adelantado"), ("high line", "línea alta"), ("over the top", "a la espalda"), ("starting position", "posición de inicio")],
      vo_notes_en=["S1 dramatic, then calm."], vo_notes_es=["S1 dramático, luego calmo."],
      handoff=["Este episodio habla al arquero naranja. Barra de distancia D1 -> espacio a la espalda en S2, S3 y S5.",
               "S3: D1 en su línea; balón a la espalda; A9 recoge solo. Congelar antes del remate.",
               "S5: D1 empieza cerca del borde del área, sale y despeja con el pie fuera del área antes que A9. Sin manos fuera del área."],
      qa=["S3: A9 onside at the pass", "S5: D1 clears with his feet outside the box", "No goal shown"],
      pub={"en": dict(titles=["High line? Your keeper starts high", "One ball over the top. Whose job was it?"],
                      desc="A high back line with a goalkeeper on his goal line leaves a huge space behind. The keeper has to start high, near the edge of his box, read the pass early and get there first.",
                      cover="HIGH LINE / *high keeper*", tags=["#football", "#soccer", "#goalkeeper", "#sweeperkeeper", "#footballtactics", "#footballiq"]),
           "es": dict(titles=["¿Línea alta? Tu arquero arranca adelantado", "Un balón a la espalda. ¿De quién era?"],
                      desc="Una defensa adelantada con el arquero en su línea deja un espacio enorme a la espalda. El arquero tiene que arrancar alto, cerca del borde del área, leer el pase y llegar primero.",
                      cover="LÍNEA ALTA / *arquero adelantado*", tags=["#fútbol", "#arquero", "#portero", "#tácticadefútbol", "#entrenadordearqueros", "#inteligenciatáctica"])},
      social={"en": dict(ig="Great high line. One ball over the top and it's over. Whose job was it? 🧤\n\n🔴 Keeper on his goal line → huge space behind the defence\n🟢 Keeper starts high near the edge of the box → reads it early → gets there first\n\nA high line needs a high keeper.",
                         tt="High line? 🧤 Your keeper starts high.", yt="High line? Your keeper starts high ⚽",
                         pin="Goalkeepers: on your line or off it? 👇"),
              "es": dict(ig="Gran línea alta. Un balón a la espalda y se acabó. ¿De quién era? 🧤\n\n🔴 Arquero en su línea → espacio enorme a la espalda\n🟢 Arquero adelantado cerca del borde del área → lee el pase → llega primero\n\nUna línea alta necesita un arquero adelantado.",
                         tt="¿Línea alta? 🧤 Arquero adelantado.", yt="¿Línea alta? Tu arquero arranca adelantado ⚽",
                         pin="Arqueros: ¿en la línea o adelantados? 👇")})
    p = E.p
    p("A8", "A", "Their midfielder (ON THE BALL)", "Su volante (CON BALÓN)", 45, 50); p("A9", "A", "Their striker", "Su delantero", 66, 48)
    p("D4", "D", "Our centre-back (high line)", "Nuestro central (línea alta)", 66, 44); p("D5", "D", "Our centre-back (high line)", "Nuestro central (línea alta)", 66, 58)
    p("D1", "D", "Our goalkeeper (YOU)", "Nuestro arquero (TÚ)", 99, 50); p("D6", "D", "Our midfielder", "Nuestro volante", 52, 54)
    E.setup(holder="A8", ball=(45.6, 50), cam_target=(76, 50), fov=60, cam_desc="High side-on view, ~35 m from target, 30 m high; the high line and the goalkeeper both in frame")
    E.scene("Hook: whose job?", 3.5, ("WHOSE JOB?", "¿DE QUIÉN?"), ("One ball over the top. Whose job was it?", "Un balón a la espalda y se acabó. ¿De quién era?"),
            [hl(0.2, "D1", 3.3)], [o(0.6, 3.5, "label_chip_question", "YOU?", "¿TÚ?", "D1")], move="slow push-in 5%", sfx=[(0.0, "low stadium ambience bed"), (3.2, "short riser 0.3 s")])
    E.scene("Setup: the space behind", 4.0, ("THE SETUP", "EL PUNTO DE PARTIDA"), ("Your line is high. Look at the space behind it.", "Tu línea está alta. Mira el espacio a su espalda."),
            [hl(0.3, "D1", 3.5)], [o(0.3, 4.0, "ground_zone_neutral", "SPACE BEHIND", "ESPACIO A LA ESPALDA", "polygon:(66,30)(99,30)(99,70)(66,70)")])
    E.scene("A · On his line", 6.5, ("A · ON THE LINE", "A · EN LA LÍNEA"), ("The keeper stays on his line. Ball over the top, and the striker is alone.", "El arquero se queda en su línea. Balón a la espalda, y el delantero queda solo."),
            [ball(0.8, "A8", "through_pass", None, 1.4, to=(82, 48)), mv(0.8, "A9", (82, 48), 1.8, "run_in_behind"), mv(1.0, "D4", (74, 46), 1.6, "turn_and_chase"),
             mv(1.0, "D1", (93, 49), 1.2, "late_start"), freeze_at(2.7, 3.8, "A9 alone, before the shot.")],
            [o(0.8, 2.2, "pass_arc_white", "", "", "A8->(82,48)"), o(2.7, 6.5, "red_x_icon_and_ring", "ALONE", "SOLO", "A9")],
            transition="rewind_effect", sfx=[(0.8, "long pass"), (2.7, "freeze click + short negative tone")])
    E.rewind(risk="Must end in the exact S2 state.")
    E.scene("B · Starts high", 8.0, ("B · START HIGH", "B · ADELANTADO"), ("Now the keeper starts high, near the edge of his box. He reads it early and clears it first, with his feet.", "Ahora el arquero arranca alto, cerca del borde del área. Lo lee pronto y despeja primero, con el pie."),
            [mv(0.0, "D1", (86, 50), 1.6, "step_up_with_line"), ball(0.8, "A8", "through_pass", "D1", 1.6), mv(1.6, "D1", (81, 48), 0.9, "sweep"),
             mv(0.8, "A9", (77, 48), 1.6, "run_in_behind"), ball(2.5, "D1", "clearance", None, 1.1, to=(62, 85)), freeze_at(2.7, 5.3, "D1 clears with his feet outside the box.")],
            [o(0.0, 1.6, "arrow_orange", "STEP UP", "ADELÁNTATE", "D1"), o(0.8, 2.4, "pass_arc_white", "", "", "A8->D1"), o(2.7, 8.0, "label_chip_green_check", "FIRST TO IT", "LLEGA PRIMERO", "D1")],
            transition="flash_to_freeze", sfx=[(0.8, "long pass"), (2.5, "clearance"), (2.7, "freeze click")])
    E.still("Why: own the space", 6.0, ("WHY", "POR QUÉ"), ("A high line needs a high keeper. Someone has to own the space behind it.", "Una línea alta necesita un arquero adelantado. Alguien tiene que ser dueño de ese espacio."),
            of=5, at=0.8, ghosts=((3, 0.8), ["D1"]), events=[hl(0.2, "D1", 5.5)],
            overlays=[o(0.2, 6.0, "ground_zone_green_translucent", "HIS SPACE", "SU ESPACIO", "polygon:(66,30)(90,30)(90,70)(66,70)")],
            transition="dark_dissolve_0.4s", sfx=[(0.0, "freeze click + ambience ducks -12 dB")])
    E.rule(5.0, ("A high line needs a high keeper. On your line or off it?", "Línea alta, arquero adelantado. ¿En la línea o afuera?"),
           ("SWEEPER KEEPER", "ARQUERO LÍBERO"), [("Line goes up, you go up", "Sube la línea, subes tú"), ("Read it early, get there first", "Léelo pronto, llega primero")],
           ("Goalkeepers: on your line or off it?", "Arqueros: ¿en la línea o adelantados?"))
    return E
