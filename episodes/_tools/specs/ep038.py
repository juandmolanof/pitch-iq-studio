"""EP038 · football · The Short Corner (2027-W04)."""
from epkit import *

def build():
    E = Ep("EP038", "football", "2027-W04", "2027-01-27",
      title=("Short Corners: Why Play It Short?", "Córner en corto: ¿para qué?"),
      brand=("PITCH IQ · SHORT CORNER", "PITCH IQ · CÓRNER CORTO"),
      hook=("A corner, and they play it short. Waste of time?", "Un córner y lo juegan en corto. ¿Pérdida de tiempo?"),
      cta=("Short corner: smart or a waste?", "Córner en corto: ¿inteligente o pérdida de tiempo?"),
      objective=("Use a 2-on-1 at the corner flag to change the crossing angle and pull a defender out of the box", "Usar el 2 contra 1 junto al banderín para cambiar el ángulo del centro y sacar a un defensor del área"),
      problem="The direct corner goes into a set, crowded box; the defenders face the ball and head it clear.",
      solution="If only one defender comes out, play short: two against one near the flag, then the return pass gives a new crossing angle with a defender pulled out of the box.",
      takeaway="Two against one at the flag: change the angle, then deliver.",
      fmt="error / rewind / solution", category="set pieces", difficulty="beginner", score=4.2,
      hypothesis="Debate format: does an 'is this a waste of time?' hook raise comments versus teaching hooks?",
      risk_notes="Opponents start 9.15 m from the corner arc (Law 17). The return pass is made with the receiver behind the ball (no offside). Short corners are a choice, not always better.",
      key=["A7", "A2", "D7"],
      research=[
        "The Mastermind Site (fuente 1): los córners cortos abren pasillos para centrar desde otros ángulos, crean superioridad por fuera y desordenan al rival.",
        "Guía 'Successful corners' (fuente 2): practicar córners cortos para conseguir un mejor ángulo de centro.",
        "Regla 17 (IFAB): los adversarios deben estar al menos a 9,15 m del arco de esquina hasta que el balón esté en juego; en el video D7 respeta esa distancia.",
      ],
      sources=[("The Mastermind Site — The case for short corners", "https://themastermindsite.com/2022/11/01/the-case-for-short-corners/", "New crossing angles, overloads out wide, disorganising the opposition."),
               ("Successful corners (coaching PDF)", "https://cdn1.sportngin.com/attachments/document/0074/3320/successfulcorners.pdf", "Practise short corners to give a better angle to cross."),
               ("IFAB — Law 17: The corner kick", "https://www.theifab.com/laws/latest/the-corner-kick/", "Opponents at least 9.15 m from the corner arc until the ball is in play.")],
      assumptions=["Córner desde la derecha; arco en x 100."],
      glossary=[("short corner", "córner en corto"), ("crossing angle", "ángulo de centro"), ("2-on-1", "2 contra 1"), ("corner flag", "banderín de córner")],
      vo_notes_en=["S1 slightly sceptical tone."], vo_notes_es=["S1 tono escéptico."],
      handoff=["S3: centro directo; D4 despeja de cabeza. Congelar en el despeje.",
               "S5: pase corto a A2; D7 sale; A7 se mueve hacia adentro (DETRÁS del balón) y recibe la devolución con un nuevo ángulo. Congelar antes del centro.",
               "Mostrar la distancia de 9,15 m de D7 en S2."],
      qa=["D7 at 9.15 m from the arc in S2", "A7 behind the ball when A2 returns it", "No goal shown"],
      pub={"en": dict(titles=["Short corners: why play it short?", "A corner, played short. Waste of time?"],
                      desc="A direct corner goes into a set, crowded box. If only one defender comes out to the flag, play it short: two against one, a new crossing angle, and a defender pulled out of the box.",
                      cover="WASTE OF TIME? / *2 v 1*", tags=["#football", "#soccer", "#footballtactics", "#setpieces", "#corners", "#footballiq"]),
           "es": dict(titles=["Córner en corto: ¿para qué?", "Un córner jugado en corto. ¿Pérdida de tiempo?"],
                      desc="El córner directo cae en un área armada y llena. Si solo sale un defensor al banderín, juégalo en corto: dos contra uno, un ángulo nuevo para centrar y un defensor fuera del área.",
                      cover="¿PÉRDIDA DE TIEMPO? / *2 contra 1*", tags=["#fútbol", "#tácticadefútbol", "#balónparado", "#córner", "#entrenadordefútbol", "#inteligenciatáctica"])},
      social={"en": dict(ig="A corner, and they play it short. Waste of time? 🚩\n\n🔴 Direct corner → set, crowded box → headed clear\n🟢 Only one defender comes out → 2 v 1 at the flag → new crossing angle, one defender out of the box\n\nChange the angle, then deliver.",
                         tt="Short corner: waste of time? 🚩 Not if it's 2 v 1.", yt="Short corners: why play it short? ⚽",
                         pin="Short corner: smart or a waste? 👇"),
              "es": dict(ig="Un córner y lo juegan en corto. ¿Pérdida de tiempo? 🚩\n\n🔴 Córner directo → área armada y llena → despeje de cabeza\n🟢 Solo sale un defensor → 2 contra 1 en el banderín → nuevo ángulo y un defensor fuera del área\n\nCambia el ángulo y después centra.",
                         tt="¿Córner corto, pérdida de tiempo? 🚩 No si es 2 contra 1.", yt="Córner en corto: ¿para qué? ⚽",
                         pin="Córner en corto: ¿inteligente o pérdida de tiempo? 👇")})
    p = E.p
    p("A7", "A", "Corner taker", "El que patea el córner", 99.5, 99); p("A2", "A", "Right-back (THE SHORT OPTION)", "Lateral derecho (LA OPCIÓN CORTA)", 90, 95)
    p("A9", "A", "Striker", "Delantero", 92, 55); p("A4", "A", "Centre-back (up for the corner)", "Central (sube al córner)", 90, 45); p("A5", "A", "Centre-back (up for the corner)", "Central (sube al córner)", 89, 62)
    p("D7", "D", "Defender at the short option", "Defensor en la opción corta", 92, 89); p("D4", "D", "Centre-back", "Central", 95, 52)
    p("D5", "D", "Centre-back", "Central", 95, 60); p("D1", "D", "Goalkeeper", "Arquero", 99, 50)
    E.setup(holder="A7", ball=(99.6, 99.4), cam_target=(93, 72), fov=56, cam_desc="High from the corner side, ~24 m from target, 22 m high, framing flag and box")
    E.scene("Hook: waste of time?", 3.5, ("WASTE?", "¿PÉRDIDA?"), ("A corner, and they play it short. Waste of time?", "Un córner y lo juegan en corto. ¿Pérdida de tiempo?"),
            [hl(0.2, "A2", 3.3)], [o(0.6, 3.5, "label_chip_question", "WHY SHORT?", "¿POR QUÉ CORTO?", "A2")], move="slow push-in 5%", sfx=[(0.0, "low stadium ambience bed"), (3.2, "short riser 0.3 s")])
    E.scene("Setup: one comes out", 4.0, ("THE SETUP", "EL PUNTO DE PARTIDA"), ("Only one defender comes out. Two of yours are there.", "Solo un defensor sale al banderín. Allí hay dos de los tuyos."),
            [hl(0.3, "D7", 3.5)], [o(0.0, 4.0, "distance_ring_white", "9.15 m", "9,15 m", "corner arc"), o(0.8, 4.0, "count_chip_white", "2 v 1", "2 contra 1", "A7, A2, D7")])
    E.scene("A · Direct", 6.5, ("A · DIRECT", "A · DIRECTO"), ("He sends it straight in. The box is set, and the defender heads it clear.", "La manda directo. El área está armada y el defensor la despeja."),
            [mv(0.4, "D4", (95, 55), 1.0, "attack_the_ball"), ball(0.4, "A7", "cross_lofted", "D4", 1.2), ball(1.6, "D4", "header", None, 0.8, to=(82, 62)), freeze_at(1.8, 4.7)],
            [o(0.4, 1.6, "pass_arc_white", "", "", "A7->D4"), o(1.8, 6.5, "red_x_icon_and_ring", "CLEARED", "DESPEJADO", "D4")],
            transition="rewind_effect", sfx=[(0.4, "corner kick"), (1.6, "header"), (1.8, "freeze click + short negative tone")])
    E.rewind(risk="Must end in the exact S2 state.")
    E.scene("B · Short", 8.0, ("B · SHORT", "B · CORTO"), ("Now he plays it short. The defender comes out, and the return gives him a new angle with one defender gone from the box.", "Ahora la juega en corto. El defensor sale, y la devolución le da un ángulo nuevo con un defensor menos en el área."),
            [mv(0.0, "A2", (94, 95), 0.6, "show_short"), ball(0.3, "A7", "short_corner", "A2", 0.6), mv(0.6, "D7", (93.5, 93), 0.6, "press_short"),
             mv(0.9, "A7", (93, 86), 1.4, "step_inside_behind_ball"), ball(1.9, "A2", "pass_ground", "A7", 0.4), freeze_at(2.4, 5.6, "Freeze on A7's touch, new angle, before the cross.")],
            [o(0.3, 0.9, "pass_line_solid_white", "", "", "A7->A2"), o(1.9, 2.3, "pass_line_solid_white", "", "", "A2->A7"),
             o(2.4, 8.0, "angle_wedge_green", "NEW ANGLE", "ÁNGULO NUEVO", "A7->box")],
            transition="flash_to_freeze", sfx=[(0.3, "short pass"), (1.9, "pass"), (2.4, "freeze click")])
    E.still("Why: change the picture", 6.0, ("WHY", "POR QUÉ"), ("The box was set for one delivery. Two passes later, the angle is new and one defender is out.", "El área estaba armada para un centro. Dos pases después, el ángulo es nuevo y hay un defensor afuera."),
            of=5, at=2.3, events=[hl(0.2, "D7", 5.5)], overlays=[o(0.2, 6.0, "label_chip_orange", "OUT OF THE BOX", "FUERA DEL ÁREA", "D7"), o(1.2, 6.0, "angle_wedge_green", "NEW ANGLE", "ÁNGULO NUEVO", "A7->box")],
            transition="dark_dissolve_0.4s", sfx=[(0.0, "freeze click + ambience ducks -12 dB")])
    E.rule(5.0, ("Two against one at the flag: change the angle. Smart or a waste?", "Dos contra uno en el banderín: cambia el ángulo. ¿Inteligente o no?"),
           ("SHORT CORNER", "CÓRNER CORTO"), [("Only one comes out? Play short", "¿Sale solo uno? Juega corto"), ("Change the angle, then deliver", "Cambia el ángulo y centra")],
           ("Short corner: smart or a waste?", "Córner en corto: ¿inteligente o pérdida de tiempo?"))
    return E
