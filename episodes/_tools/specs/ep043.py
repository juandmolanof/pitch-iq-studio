"""EP043 · football · Counterattack: Run Wide (2027-W05)."""
from epkit import *

def build():
    E = Ep("EP043", "football", "2027-W05", "2027-02-01",
      title=("Counterattack: Run Wide, Open the Middle", "Contraataque: abre la carrera, abre el centro"),
      brand=("PITCH IQ · COUNTER", "PITCH IQ · CONTRAATAQUE"),
      hook=("Four attackers against two defenders. Why does it fail?", "Cuatro atacantes contra dos defensores. ¿Por qué falla?"),
      cta=("On the counter: run wide or straight?", "En el contraataque: ¿abres o vas recto?"),
      objective=("On a counterattack, wide runners stretch the retreating defenders so the central lane opens for the ball carrier", "En el contraataque, los que corren por fuera abren a los defensores que repliegan y se abre el carril central para el que lleva el balón"),
      problem="Every runner sprints straight down the middle; two retreating defenders can cover all of them in one narrow space.",
      solution="The wide runners split toward the touchlines; the two defenders have to spread, and the lane opens in the middle for the ball carrier.",
      takeaway="On the counter, the wide runs open the middle.",
      fmt="error / rewind / solution", category="attacking transition", difficulty="beginner", score=4.25,
      hypothesis="Numbers hook ('4 v 2, why does it fail?'): does a paradox hook beat a principle hook in watch time?",
      risk_notes="No passes in the clip, so no offside question. Freeze before the shot.",
      key=["A10", "A7", "A11", "D4", "D5"],
      research=[
        "Sport Session Planner, 'Creating space' (fuente 1): usar todo el ancho del campo para estirar al rival y crear líneas de pase (amplitud y profundidad).",
        "Sport Session Planner, defensa en transición (fuente 2): al perder el balón, el objetivo defensivo es cerrar el centro y bloquear el camino directo al arco; el ataque busca lo contrario.",
      ],
      sources=[("Sport Session Planner — 2014 P2: Creating space", "https://www.sportsessionplanner.com/s/pZb8i/2014-P2-Creating-Space.html?interface=en", "Width and depth: use the full width to stretch the opposition."),
               ("Sport Session Planner — Condensing the space in the centre", "https://www.sportsessionplanner.com/s/T0LHh/Condensing-the-space-in-the-centre-and-blocking-the-direct-path-to-goal.html?interface=en", "Defensive transition aims to condense the centre and block the direct path.")],
      assumptions=["El equipo azul acaba de recuperar el balón en su campo."],
      glossary=[("counterattack", "contraataque / contragolpe"), ("stretch", "abrir / estirar"), ("lane", "carril"), ("retreating defenders", "defensores en repliegue")],
      vo_notes_en=["Fast, urgent."], vo_notes_es=["Rápido, urgente."],
      handoff=["S3: A7 y A11 corren hacia el centro; D4 y D5 se cierran y tapan todo. Zona roja 'TODOS EN UN CARRIL'.",
               "S5: A7 y A11 abren hacia las bandas; D4 y D5 se separan; carril verde por el centro para A10. Congelar antes del remate."],
      qa=["Same start in A and B", "No pass, so no offside", "No shot or goal shown"],
      pub={"en": dict(titles=["Counterattack: run wide, open the middle", "4 attackers v 2 defenders. Why does it fail?"],
                      desc="On a counter, if every runner sprints down the middle, two defenders can cover them all. Split wide toward the touchlines: the defenders have to spread, and the lane opens in the middle for the ball carrier.",
                      cover="4 v 2 / *and it fails?*", tags=["#football", "#soccer", "#footballtactics", "#counterattack", "#soccercoaching", "#footballiq"]),
           "es": dict(titles=["Contraataque: abre la carrera, abre el centro", "4 contra 2 y falla. ¿Por qué?"],
                      desc="En un contraataque, si todos corren por el centro, dos defensores tapan a todos. Abran hacia las bandas: los defensores se separan y se abre el carril central para el que lleva el balón.",
                      cover="4 CONTRA 2 / *¿y falla?*", tags=["#fútbol", "#tácticadefútbol", "#contraataque", "#transición", "#entrenadordefútbol", "#inteligenciatáctica"])},
      social={"en": dict(ig="Four attackers against two defenders. Why does it fail? ⚡\n\n🔴 Everyone runs down the middle → two defenders cover it all\n🟢 Wide runners split to the touchlines → defenders spread → the middle opens\n\nOn the counter, the wide runs open the middle.",
                         tt="4 v 2 and it fails? ⚡ Run wide.", yt="Counterattack: run wide, open the middle ⚽",
                         pin="On the counter: run wide or straight? 👇"),
              "es": dict(ig="Cuatro atacantes contra dos defensores. ¿Por qué falla? ⚡\n\n🔴 Todos corren por el centro → dos defensores tapan todo\n🟢 Los de fuera abren a las bandas → los defensores se separan → se abre el centro\n\nEn el contraataque, abrir la carrera abre el centro.",
                         tt="4 contra 2 y falla ⚡ Abre la carrera.", yt="Contraataque: abre la carrera, abre el centro ⚽",
                         pin="En el contraataque: ¿abres o vas recto? 👇")})
    p = E.p
    p("A10", "A", "Ball carrier", "El que lleva el balón", 50, 50); p("A7", "A", "Right runner", "El que corre por la derecha", 45, 70)
    p("A11", "A", "Left runner", "El que corre por la izquierda", 45, 30); p("A9", "A", "Striker", "Delantero", 58, 54)
    p("D4", "D", "Retreating defender", "Defensor en repliegue", 75, 45); p("D5", "D", "Retreating defender", "Defensor en repliegue", 75, 58); p("D6", "D", "Chasing midfielder", "Volante que persigue", 44, 52)
    E.setup(holder="A10", ball=(50.6, 50), cam_target=(64, 50), fov=60, cam_desc="High behind the counterattack, ~30 m behind target, 28 m high, looking toward +x; full width visible")
    E.scene("Hook: 4 v 2 fails", 3.5, ("WHY?", "¿POR QUÉ?"), ("Four attackers against two defenders. Why does it fail?", "Cuatro contra dos. ¿Por qué falla?"),
            [hl(0.2, "A10", 3.3)], [o(0.6, 3.5, "count_chip_white", "4 v 2", "4 contra 2", "screen")], move="slow push-in 5%", sfx=[(0.0, "low stadium ambience bed"), (3.2, "short riser 0.3 s")])
    E.scene("Setup: the counter", 3.5, ("THE SETUP", "EL PUNTO DE PARTIDA"), ("You win it back. Two defenders are retreating.", "Recuperas el balón. Dos defensores vuelven."),
            [hl(0.3, "D4", 3.0)], [o(0.4, 3.5, "arrow_orange", "RETREATING", "EN REPLIEGUE", "D4, D5")])
    E.scene("A · All down the middle", 7.0, ("A · MIDDLE", "A · CENTRO"), ("Everyone sprints down the middle. Two defenders can cover all of them.", "Todos corren por el centro. Dos defensores los tapan a todos."),
            [mv(0.0, "A10", (62, 50), 2.6, "carry"), mv(0.2, "A7", (65, 56), 2.6, "run_straight"), mv(0.2, "A11", (65, 44), 2.6, "run_straight"),
             mv(0.2, "A9", (68, 52), 2.4, "run_straight"), mv(0.2, "D4", (72, 48), 1.4, "retreat_narrow"), mv(0.2, "D5", (72, 54), 1.4, "retreat_narrow"),
             freeze_at(2.9, 4.1, "Four attackers in one narrow lane.")],
            [o(2.9, 7.0, "ground_zone_red_translucent", "ONE LANE", "UN CARRIL", "polygon:(60,42)(74,42)(74,58)(60,58)")],
            transition="rewind_effect", sfx=[(2.9, "freeze click + short negative tone")])
    E.rewind(risk="Must end in the exact S2 state.")
    E.scene("B · Run wide", 7.5, ("B · WIDE", "B · ABIERTOS"), ("Now the runners split wide. The defenders have to spread, and the middle opens for the ball.", "Ahora los de fuera abren. Los defensores se separan, y el centro se abre para el balón."),
            [mv(0.0, "A10", (64, 50), 2.6, "carry"), mv(0.2, "A7", (66, 82), 2.6, "run_wide"), mv(0.2, "A11", (66, 18), 2.6, "run_wide"),
             mv(0.2, "A9", (70, 56), 2.4, "run"), mv(0.6, "D4", (73, 38), 1.4, "track_wide"), mv(0.6, "D5", (73, 64), 1.4, "track_wide"),
             freeze_at(2.9, 4.6, "Central lane open for A10.")],
            [o(2.9, 7.5, "lane_green", "MIDDLE OPEN", "CENTRO ABIERTO", "A10->(80,50)")],
            transition="flash_to_freeze", sfx=[(2.9, "freeze click")])
    E.still("Why: make them spread", 6.0, ("WHY", "POR QUÉ"), ("Two defenders can't cover the width and the middle. Make them spread, then go through.", "Dos defensores no pueden cubrir las bandas y el centro. Sepáralos y pasa por el medio."),
            of=5, at=2.9, ghosts=((3, 2.9), ["D4", "D5"]), events=[hl(0.2, "D4", 5.5)],
            overlays=[o(0.2, 6.0, "gap_bracket_green", "THE GAP", "EL HUECO", "D4-D5")],
            transition="dark_dissolve_0.4s", sfx=[(0.0, "freeze click + ambience ducks -12 dB")])
    E.rule(5.0, ("On the counter, the wide runs open the middle. Wide or straight?", "En el contraataque, abrir la carrera abre el centro. ¿Abres o vas recto?"),
           ("THE COUNTER", "EL CONTRAATAQUE"), [("Runners split wide", "Los de fuera abren"), ("The middle opens", "El centro se abre")],
           ("On the counter: run wide or straight?", "En el contraataque: ¿abres o vas recto?"))
    return E
