"""EP047 · formula_1 · Defending the Inside (2027-W05), multisport-en. Schematic, no numbers."""
from epkit import *

def build():
    E = Ep("EP047", "formula_1", "2027-W05", "2027-02-04",
      title=("F1: Why Defenders Cover the Inside",),
      brand="SPORT IQ · F1 DEFENDING",
      hook=("He leaves the racing line on purpose. Why?",),
      cta=("Cover the inside or keep the racing line?",),
      objective=("Understand defending into a corner: one move to the inside forces the attacker around the longer outside line",),
      problem="The leading car stays on the racing line; the car behind dives up the inside under braking and takes the corner.",
      solution="The leader makes one move to the inside before the braking zone; the attacker has to go around the outside, which is longer, and stays behind.",
      takeaway="Cover the inside with one move; make him take the long way round.",
      fmt="comparison A/B", category="racecraft / rules", difficulty="beginner", score=4.1,
      hypothesis="Racecraft + rule: does showing the 'one move' limit make the clip shareable among F1 fans debating penalties?",
      risk_notes="Driving Standards are guidelines; the 'more than one change of direction to defend is not permitted' line is quoted from the F1 explainer. Covering the inside costs exit speed (said in the still). No real circuit, team or driver.",
      key=["CA", "CB"],
      research=[
        "Formula 1, explicación de las Driving Standards Guidelines (fuente 1): citando el Código Deportivo Internacional (Apéndice L, Cap. IV, Art. 2), 'no se permite más de un cambio de dirección para defender una posición'.",
        "FIA, Driving Standards Guidelines v4.1 (fuente 2): son guías, no reglamento; incluyen criterios para adelantar por dentro (llegar controlado, sin 'tirarse').",
        "Deducción didáctica: por fuera la trayectoria es más larga; defender por dentro sacrifica velocidad de salida a cambio de mantener la posición.",
      ],
      sources=[("Formula 1 — Explained: F1's Driving Standards Guidelines", "https://www.formula1.com/en/latest/article/explained-everything-you-need-to-know-about-f1s-driving-standards-guidelines.6VnN5LyImVruJmzaq7kZbh", "More than one change of direction to defend a position is not permitted."),
               ("FIA — F1 Driving Standards Guidelines v4.1 (PDF)", "https://www.fia.com/sites/default/files/f1_driving_standards_guidelines_version_4.1_feb_20_2025.pdf", "Guidelines, not regulations; overtaking on the inside criteria.")],
      assumptions=["Mapa esquemático de una curva a la derecha al final de una recta; no es un circuito real.", "Dos coches genéricos sin marcas."],
      glossary=[("racing line", "the fastest path through a corner"), ("braking zone", "where drivers brake before a corner"), ("cover the inside", "move to the inside of the corner to block a pass")],
      vo_notes_en=["Say 'one move' clearly."],
      handoff=["Mapa: recta en y ~36-46 de x 20 a 80, curva a la derecha con vértice en (86,54), salida hacia abajo.",
               "S5: el único cambio de dirección de CA ocurre ANTES de la zona de frenada; chip 'ONE MOVE'.",
               "Sin números; sin logos de F1, FIA, equipos ni pilotos."],
      qa=["CA makes a single change of direction in S5", "No numbers on screen", "No real branding"],
      pub={"en": dict(titles=["F1: why defenders cover the inside", "He leaves the racing line on purpose. Why?"],
                      desc="Stay on the racing line and the car behind dives up the inside under braking. Make one move to the inside before the braking zone, and the attacker has to go around the outside, the longer way.",
                      cover="OFF THE LINE / *on purpose*", tags=["#f1", "#formula1", "#racecraft", "#motorsport", "#sportsiq"])},
      social={"en": dict(ig="He leaves the racing line on purpose. Why? 🏎️\n\n🔴 Stay on the racing line → the car behind dives up the inside\n🟢 One move to the inside before braking → he has to go the long way round\n\nOnly one move is allowed. Make it count.",
                         tt="Off the racing line, on purpose 🏎️ Cover the inside.", yt="F1: why defenders cover the inside 🏎️",
                         pin="Cover the inside or keep the racing line? 👇")})
    p = E.p
    p("CA", "TA", "Car A: defending (blue)", 40, 36); p("CB", "TB", "Car B: attacking (orange)", 30, 36)
    E.setup(cam_target=(60, 50), fov=0, cam_type="schematic_topdown", cam_desc="Top-down schematic of a straight into a right-hand corner")
    E.scene("Hook: off the line", 3.5, "WHY?", ("He leaves the racing line on purpose. Why?",),
            [hl(0.2, "CA", 3.3)], [o(0.6, 3.5, "label_chip_question", "ON PURPOSE?", "", "CA")], move="static", sfx=[(0.0, "minimal electronic pulse"), (3.2, "short riser 0.3 s")])
    E.scene("Setup: right-hand corner", 3.5, "THE SETUP", ("A right-hand corner. The car behind is close.",),
            [hl(0.3, "CB", 3.0)], [o(0.4, 3.5, "corner_inside_marker", "INSIDE", "", "(84,48)")])
    E.scene("A · Racing line", 7.0, "A · RACING LINE", ("He stays on the racing line. The car behind dives up the inside under braking.",),
            [mv(0.2, "CA", (72, 36), 1.6, "racing_line"), mv(0.2, "CB", (66, 36), 1.0, "slipstream"), mv(1.2, "CB", (76, 46), 0.8, "dive_inside"),
             mv(1.8, "CA", (84, 46), 0.6, "turn_in"), mv(2.0, "CB", (86, 56), 0.6, "apex_inside"), freeze_at(2.7, 4.3, "CB ahead at the apex.")],
            [o(1.2, 7.0, "racing_line_red", "", "", "CB path"), o(2.7, 7.0, "red_x_icon_and_ring", "PASSED", "", "CA")],
            transition="rewind_effect", sfx=[(1.2, "engine downshift"), (2.7, "freeze click + short negative tone")])
    E.rewind(risk="Must end in the exact S2 state.")
    E.scene("B · One move inside", 7.5, "B · COVER", ("Now he makes one move to the inside before braking. The attacker has to go round the outside, and stays behind.",),
            [mv(0.2, "CA", (60, 45), 1.0, "one_move_to_inside"), mv(1.2, "CA", (80, 46), 0.8, "brake_on_inside"), mv(0.2, "CB", (66, 36), 1.0, "slipstream"),
             mv(1.2, "CB", (80, 34), 0.8, "go_outside"), mv(2.0, "CA", (86, 54), 0.6, "apex"), mv(2.0, "CB", (92, 50), 0.6, "long_way_round"),
             freeze_at(2.7, 4.8, "CA still ahead.")],
            [o(0.2, 1.2, "move_chip_white", "ONE MOVE", "", "CA"), o(1.2, 7.5, "racing_line_orange", "LONG WAY", "", "CB path"),
             o(2.7, 7.5, "label_chip_green_check", "STILL AHEAD", "", "CA")],
            transition="flash_to_freeze", sfx=[(1.2, "engine downshift"), (2.7, "freeze click")])
    E.still("Why: the long way round", 6.0, "WHY", ("The outside is longer. He gives up some exit speed, but keeps the place. And only one move.",),
            of=5, at=2.6, ghosts=((3, 2.6), ["CB"]), events=[hl(0.2, "CA", 5.5)],
            overlays=[o(0.2, 6.0, "racing_line_orange", "LONGER", "", "CB path"), o(1.6, 6.0, "source_chip_small", "F1 Driving Standards", "", "screen")],
            transition="dark_dissolve_0.4s", sfx=[(0.0, "freeze click + music ducks -12 dB")])
    E.rule(5.0, ("Cover the inside with one move. Inside or racing line?",), ("DEFENDING", ""),
           [("One move, before braking", ""), ("Make him go the long way", "")], ("Cover the inside or keep the racing line?", ""))
    return E
