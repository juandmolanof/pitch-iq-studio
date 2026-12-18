"""EP041 · american_football · Mesh vs Man Coverage (2027-W04), multisport-en."""
from epkit import *

def build():
    E = Ep("EP041", "american_football", "2027-W04", "2027-01-28",
      title=("Mesh: Why the Receivers Cross So Close",),
      brand="SPORT IQ · MESH",
      hook=("Two receivers almost collide on purpose. Why?",),
      cta=("Seen this on Sundays? Spot the mesh next time 👇",),
      objective=("Show how two shallow crossing routes run close together create traffic that frees a receiver against man coverage",),
      problem="Against man coverage, two crossing routes run far apart: each defender just follows his man and nobody gets open.",
      solution="The two receivers cross shoulder to shoulder; a defender chasing his man runs into traffic and his receiver comes out free.",
      takeaway="Against man, make them run through traffic.",
      fmt="error / rewind / solution", category="offense vs man coverage", difficulty="intermediate", score=4.25,
      hypothesis="Recognisable NFL concept with a visual 'near collision' hook: does curiosity drive watch time?",
      risk_notes="Receivers cross each other; they never block a defender (that would be offensive pass interference). Freeze on the catch.",
      key=["O10", "O11", "D10"],
      research=[
        "Win With The Pass, 'Mesh concept explained' (fuente 1): dos receptores cruzan por el medio a poca profundidad (4-6 yardas), creando un 'roce' o tráfico natural para los defensores en marca personal.",
        "CoachYouths, 'Mesh' (fuente 2): el mesh está diseñado para vencer la cobertura hombre a hombre; los defensores tienen que perseguir a través del tráfico.",
        "Nota de reglamento en el video: los receptores no bloquean al defensor; solo se cruzan.",
      ],
      sources=[("Win With The Pass — Mesh concept explained: how to beat man coverage", "https://winwiththepass.com/mesh-concept-explained-how-to-beat-man-coverage/", "Two shallow crossers create a natural rub for man defenders."),
               ("CoachYouths — Mesh passing concept", "https://www.footballplaybookdesigner.com/library/article/mesh", "Mesh is designed to beat man; defenders chase across traffic.")],
      assumptions=["Cobertura hombre a hombre con un safety profundo. Sin equipos, logos ni jugadores reales."],
      glossary=[("mesh", "two receivers crossing each other at short depth"), ("man coverage", "each defender follows one receiver"), ("traffic / rub", "the crowd of bodies a chasing defender has to get through")],
      vo_notes_en=["S1 curious tone."],
      handoff=["LOS en x 30. O10 y O11 con anillo azul; D10 y D11 con anillo naranja; líneas punteadas de marca personal entre cada par.",
               "S3: cruces separados por profundidad; los defensores siguen pegados. Congelar.",
               "S5: cruce hombro con hombro en x 37; D10 queda atrapado detrás de O11; pase a O10 libre. Congelar en la recepción."],
      qa=["No receiver blocks a defender", "Same snap and alignment in A and B", "No hit after the catch"],
      pub={"en": dict(titles=["Mesh: why the receivers cross so close", "Two receivers almost collide on purpose"],
                      desc="Against man coverage, crossing routes run far apart are easy to follow. Run them shoulder to shoulder and a chasing defender has to go through traffic, and his receiver comes out free. Receivers cross; they never block.",
                      cover="ON PURPOSE / *the mesh*", tags=["#americanfootball", "#nfl", "#footballiq", "#playbook", "#sportsiq"])},
      social={"en": dict(ig="Two receivers almost collide. On purpose. Why? 🏈\n\n🔴 Crossers far apart → each defender follows his man, nobody open\n🟢 Crossers shoulder to shoulder → the chasing defender hits traffic → receiver free\n\nAgainst man, make them run through traffic.",
                         tt="Almost collide on purpose? 🏈 The mesh.", yt="Mesh: why the receivers cross so close 🏈",
                         pin="Seen this on Sundays? Spot the mesh next time 👇")})
    p = E.p
    p("O1", "O", "Quarterback (shotgun)", 20, 50); p("O2", "O", "Running back", 20, 57)
    for i, y in zip(range(3, 8), (42, 46, 50, 54, 58)): p(f"O{i}", "O", ["Left tackle", "Left guard", "Center", "Right guard", "Right tackle"][i-3], 29, y)
    p("O8", "O", "Wide receiver left", 30, 10); p("O9", "O", "Wide receiver right", 30, 90); p("O10", "O", "Receiver (crosser left)", 29.5, 36); p("O11", "O", "Receiver (crosser right)", 29.5, 64)
    p("D1", "D", "Defensive end", 31.5, 40); p("D2", "D", "Defensive tackle", 31.5, 47); p("D3", "D", "Defensive tackle", 31.5, 53); p("D4", "D", "Defensive end", 31.5, 60)
    p("D5", "D", "Linebacker", 40, 50); p("D7", "D", "Cornerback on O8", 36, 10); p("D8", "D", "Cornerback on O9", 36, 90)
    p("D10", "D", "Man on O10", 35, 36); p("D11", "D", "Man on O11", 35, 64); p("D9", "D", "Deep safety", 56, 50)
    E.setup(holder="O5", ball=(29.5, 50), cam_target=(34, 50), fov=54, cam_type="all22_high", cam_desc="All-22 style: high behind the offense, ~20 m up, tilted 55 deg; frame x 15-55")
    base = lambda: [ball(0.2, "O5", "snap", "O1", 0.3), mv(0.5, "O1", (18, 50), 0.4, "drop"), mv(0.3, "O8", (50, 10), 1.2, "go_route"), mv(0.3, "D7", (49, 11), 1.2, "trail"),
                    mv(0.3, "O9", (50, 90), 1.2, "go_route"), mv(0.3, "D8", (49, 89), 1.2, "trail")]
    E.scene("Hook: on purpose", 3.5, "WHY?", ("Two receivers almost collide on purpose. Why?",),
            [hl(0.2, "O10", 3.3), hl(0.2, "O11", 3.3)], [o(0.6, 3.5, "label_chip_question", "ON PURPOSE?", "", "screen")], move="slow push-in 5%", sfx=[(0.0, "stadium ambience"), (3.2, "short riser 0.3 s")])
    E.scene("Setup: man coverage", 3.5, "THE SETUP", ("Man coverage: every defender follows one receiver.",),
            [hl(0.3, "D10", 3.0)], [o(0.3, 3.5, "man_lines_orange_dashed", "MAN", "", "D10-O10, D11-O11")])
    E.scene("A · Far apart", 6.5, "A · FAR APART", ("They cross far apart. Each defender just follows his man. Nobody is open.",),
            base() + [mv(0.4, "O10", (36, 58), 1.4, "shallow_cross"), mv(0.4, "D10", (37, 56), 1.4, "trail"),
                      mv(0.4, "O11", (44, 40), 1.6, "deep_cross"), mv(0.4, "D11", (45, 42), 1.6, "trail"), freeze_at(2.0, 4.5, "Both crossers covered.")],
            [o(2.0, 6.5, "red_x_icon_and_ring", "COVERED", "", "O10"), o(2.0, 6.5, "red_x_icon_and_ring", "COVERED", "", "O11")],
            transition="rewind_effect", sfx=[(0.2, "snap"), (2.0, "freeze click + short negative tone")])
    E.rewind(risk="Must end in the exact S2 state.")
    E.scene("B · Cross close", 7.5, "B · THE MESH", ("Now they cross shoulder to shoulder. His defender runs into traffic, and the receiver comes out free.",),
            base() + [mv(0.4, "O10", (37, 62), 1.4, "mesh_cross"), mv(0.4, "O11", (37.5, 38), 1.4, "mesh_cross"),
                      mv(0.4, "D10", (36, 48), 1.0, "trail"), mv(1.4, "D10", (36, 52), 0.6, "caught_in_traffic"), mv(0.4, "D11", (39, 42), 1.4, "trail_over_top"),
                      ball(1.5, "O1", "throw", "O10", 0.5), freeze_at(2.1, 5.4, "O10 catches with space.")],
            [o(0.9, 1.5, "label_chip_white", "TRAFFIC", "", "(37,50)"), o(1.5, 2.0, "pass_line_solid_white", "", "", "O1->O10"), o(2.1, 7.5, "label_chip_green_check", "FREE", "", "O10")],
            transition="flash_to_freeze", sfx=[(0.2, "snap"), (1.5, "throw"), (2.1, "freeze click")])
    E.still("Why: traffic", 6.0, "WHY", ("In man coverage he has to follow his man. Make him run through a crowd to do it.",),
            of=5, at=1.0, ghosts=((3, 1.0), ["O10", "O11"]), events=[hl(0.2, "D10", 5.5)],
            overlays=[o(0.2, 6.0, "label_chip_white", "NO BLOCK, JUST A CROSS", "", "(37,50)")],
            transition="dark_dissolve_0.4s", sfx=[(0.0, "freeze click + ambience ducks -12 dB")])
    E.rule(5.0, ("Against man, make them run through traffic. Spot the mesh next time.",), ("THE MESH", ""),
           [("Cross shoulder to shoulder", ""), ("Never block, just cross", "")], ("Seen this on Sundays? Spot the mesh next time 👇", ""))
    return E
