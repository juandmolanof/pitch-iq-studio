"""EP037 · football · The Cutback Zone (2027-W04)."""
from epkit import *

def build():
    E = Ep("EP037", "football", "2027-W04", "2027-01-25",
      title=("The Cutback: Pass It Back to the Spot", "El pase atrás: al punto penal"),
      brand=("PITCH IQ · CUTBACK", "PITCH IQ · PASE ATRÁS"),
      hook=("He reaches the byline. Why not just cross it?", "Llega a la línea de fondo. ¿Por qué no centra y ya?"),
      cta=("Cross or cutback: what do you choose?", "¿Centro o pase atrás: qué eliges?"),
      objective=("At the byline, pull the ball back to the penalty spot area for a late runner facing goal", "En la línea de fondo, tirar el pase atrás a la zona del punto penal para un compañero que llega de frente"),
      problem="The winger reaches the byline and lifts a high cross into a crowd of defenders and the goalkeeper.",
      solution="The winger pulls the ball back to the penalty-spot area, where a late runner arrives facing goal while defenders run toward their own goal.",
      takeaway="At the byline, look back: the late runner at the spot is facing goal.",
      fmt="error / rewind / solution", category="chance creation", difficulty="beginner", score=4.35,
      hypothesis="Chance-creation topic: does a 'why not just cross?' hook spark debate in comments?",
      risk_notes="A cross is not always wrong; the CTA asks the viewer. Freeze at the runner's first touch, no goal shown.",
      key=["A7", "A8", "D4"],
      research=[
        "Pase atrás (cutback): llegar a la línea de fondo y jugar el balón hacia atrás, hacia el punto penal, donde los defensores miran a su propio arco y queda un atacante libre (fuente 1).",
        "Futbol Island (fuente 2): indicar a los que llegan que se detengan cerca del punto penal en vez de entrar al área chica, porque el pase atrás viene hacia ellos.",
      ],
      sources=[("Sport Session Planner — Session 69: Cutback and finish", "https://www.sportsessionplanner.com/s/BN2ai/Session-69.-Cutback-and-finish..html?interface=en", "Session built on cutbacks from the byline."),
               ("Futbol Island — Cutback in soccer", "https://futbolisland.app/learn/soccer-terms/cutback", "Runners stop near the penalty spot instead of running into the goal area.")],
      assumptions=["Ataque por la derecha; arco en x 100."],
      glossary=[("cutback / pull-back", "pase atrás"), ("byline", "línea de fondo"), ("late runner", "el que llega desde atrás"), ("penalty spot", "punto penal")],
      vo_notes_en=["S5 tempo: quick."], vo_notes_es=["S5 rápido."],
      handoff=["S3: centro alto al segundo palo, D4 despeja de cabeza. Congelar en el despeje.",
               "S5: A7 tira el pase atrás a A8, que llega de frente al punto penal; los defensores corren hacia su arco. Congelar en el primer toque de A8, sin remate."],
      qa=["A8 behind the ball at the cutback", "No goal shown"],
      pub={"en": dict(titles=["The cutback: pass it back to the spot", "He reaches the byline. Why not just cross?"],
                      desc="A high cross from the byline goes into a crowd of defenders and the goalkeeper. Pull it back to the penalty spot instead: your late runner arrives facing goal while the defenders are running toward theirs.",
                      cover="DON'T CROSS / *look back*", tags=["#football", "#soccer", "#footballtactics", "#cutback", "#soccercoaching", "#footballiq"]),
           "es": dict(titles=["El pase atrás: al punto penal", "Llega a la línea de fondo. ¿Por qué no centra?"],
                      desc="Un centro alto desde la línea de fondo cae entre defensores y el arquero. Mejor el pase atrás al punto penal: tu compañero llega de frente mientras los defensores corren hacia su propio arco.",
                      cover="NO CENTRES / *mira atrás*", tags=["#fútbol", "#tácticadefútbol", "#paseatrás", "#extremo", "#entrenadordefútbol", "#inteligenciatáctica"])},
      social={"en": dict(ig="He reaches the byline. Why not just cross it? ↩️\n\n🔴 High cross → crowd of defenders + goalkeeper\n🟢 Pull it back to the penalty spot → late runner facing goal, defenders facing theirs\n\nAt the byline, look back.",
                         tt="At the byline, look back ↩️ The cutback.", yt="The cutback: pass it back to the spot ⚽",
                         pin="Cross or cutback: what do you choose? 👇"),
              "es": dict(ig="Llega a la línea de fondo. ¿Por qué no centra y ya? ↩️\n\n🔴 Centro alto → defensores + arquero\n🟢 Pase atrás al punto penal → el que llega de frente, los defensores mirando su arco\n\nEn la línea de fondo, mira atrás.",
                         tt="En la línea de fondo, mira atrás ↩️ El pase atrás.", yt="El pase atrás: al punto penal ⚽",
                         pin="¿Centro o pase atrás: qué eliges? 👇")})
    p = E.p
    p("A7", "A", "Right winger (ON THE BALL, at the byline)", "Extremo derecho (CON BALÓN, en la línea de fondo)", 97, 80); p("A9", "A", "Striker", "Delantero", 93, 52)
    p("A8", "A", "Central midfielder (THE LATE RUNNER)", "Interior (EL QUE LLEGA)", 78, 55); p("D4", "D", "Centre-back", "Central", 92, 50)
    p("D5", "D", "Centre-back", "Central", 92, 60); p("D2", "D", "Full-back", "Lateral", 94, 76); p("D1", "D", "Goalkeeper", "Arquero", 99, 51); p("D6", "D", "Midfielder (tracking late)", "Volante (llega tarde)", 76, 62)
    E.setup(holder="A7", ball=(97.5, 79.6), cam_target=(90, 60), fov=54, cam_desc="High behind the attack from the right, ~24 m from target, 20 m high, looking at the penalty area")
    E.scene("Hook: why not cross?", 3.5, ("WHY NOT?", "¿POR QUÉ NO?"), ("He reaches the byline. Why not just cross it?", "Llega al fondo. ¿Por qué no centra y ya?"),
            [hl(0.2, "A7", 3.3)], [o(0.6, 3.5, "label_chip_question", "CROSS?", "¿CENTRO?", "A7")], move="slow push-in 5%", sfx=[(0.0, "low stadium ambience bed"), (3.2, "short riser 0.3 s")])
    E.scene("Setup: defenders running back", 4.0, ("THE SETUP", "EL PUNTO DE PARTIDA"), ("Defenders are running toward their own goal.", "Los defensores corren hacia su propio arco."),
            [hl(0.3, "D4", 3.5)], [o(0.4, 4.0, "arrow_orange", "FACING THEIR GOAL", "MIRANDO SU ARCO", "D4, D5")])
    E.scene("A · High cross", 6.5, ("A · CROSS", "A · CENTRO"), ("He lifts it into the crowd. The defender is facing it, and heads it away.", "La levanta al montón. El defensor la ve de frente y la despeja."),
            [mv(0.0, "A8", (88.5, 53), 1.8, "late_run_to_spot"), mv(0.0, "A9", (95, 50), 1.0, "attack_six_yard_box", "Drags D4 deeper."),
             mv(0.2, "D4", (95, 52), 0.8, "retreat"), mv(0.2, "D5", (95, 60), 0.8, "retreat"), ball(0.6, "A7", "cross_lofted", "D4", 1.0),
             ball(1.6, "D4", "header", None, 0.8, to=(80, 62)), freeze_at(1.8, 4.7, "Freeze on the header clear.")],
            [o(0.6, 1.6, "pass_arc_white", "", "", "A7->D4"), o(1.8, 6.5, "red_x_icon_and_ring", "CLEARED", "DESPEJADO", "D4")],
            transition="rewind_effect", sfx=[(0.6, "cross"), (1.6, "header"), (1.8, "freeze click + short negative tone")])
    E.rewind(risk="Must end in the exact S2 state.")
    E.scene("B · Cutback", 8.0, ("B · CUTBACK", "B · PASE ATRÁS"), ("Now he pulls it back to the spot. The late runner arrives facing goal, and nobody is with him.", "Ahora tira el pase atrás al punto penal. El que llega lo hace de frente, y nadie lo marca."),
            [mv(0.2, "D4", (95, 52), 0.8, "retreat"), mv(0.2, "D5", (95, 60), 0.8, "retreat"), mv(0.0, "A8", (88.5, 53), 1.8, "late_run_to_spot"),
             mv(0.0, "A9", (95, 50), 1.0, "attack_six_yard_box", "Drags D4 deeper."), ball(1.2, "A7", "cutback", "A8", 0.7), freeze_at(2.0, 6.0, "Freeze on A8's first touch, no shot.")],
            [o(1.2, 1.9, "pass_line_solid_white", "", "", "A7->A8"), o(1.2, 8.0, "ground_zone_green_translucent", "THE ZONE", "LA ZONA", "polygon:(85,46)(91,46)(91,60)(85,60)"),
             o(2.0, 8.0, "label_chip_green_check", "FACING GOAL", "DE FRENTE", "A8")],
            transition="flash_to_freeze", sfx=[(1.2, "pass kick"), (2.0, "freeze click")])
    E.still("Why: who faces which way", 6.0, ("WHY", "POR QUÉ"), ("Defenders face their own goal. Your runner faces theirs. That's the difference.", "Los defensores miran su arco. Tu compañero mira el de ellos. Ahí está la diferencia."),
            of=5, at=1.9, events=[hl(0.2, "A8", 5.5)], overlays=[o(0.2, 6.0, "facing_arrows", "FACING GOAL vs FACING BACK", "DE FRENTE vs DE ESPALDAS", "A8, D4, D5")],
            transition="dark_dissolve_0.4s", sfx=[(0.0, "freeze click + ambience ducks -12 dB")])
    E.rule(5.0, ("At the byline, look back. Cross or cutback?", "En la línea de fondo, mira atrás. ¿Centro o pase atrás?"),
           ("THE CUTBACK", "EL PASE ATRÁS"), [("At the byline, look back", "En la línea de fondo, mira atrás"), ("Find the runner at the spot", "Busca al que llega al punto penal")],
           ("Cross or cutback: what do you choose?", "¿Centro o pase atrás: qué eliges?"))
    return E
