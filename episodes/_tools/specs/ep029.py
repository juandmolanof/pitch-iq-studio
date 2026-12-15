"""EP029 · formula_1 · The Late Apex (2027-W02), multisport-en. Schematic map, no numbers."""
from epkit import *

def build():
    E = Ep("EP029", "formula_1", "2027-W02", "2027-01-14",
      title=("Why F1 Drivers Turn In Late",),
      brand="SPORT IQ · F1 LATE APEX",
      hook=("He's slower into the corner. And faster down the straight. How?",),
      cta=("Early apex or late apex: which corner on your track?",),
      objective=("Understand the late apex: turn in later so the exit is straighter and full power comes earlier onto a straight",),
      problem="An early apex carries speed in, but the car runs wide on exit and has to wait for full throttle.",
      solution="Brake in a straight line, turn in later and clip the apex later: the exit is straighter, full power comes earlier, and the car is faster all the way down the straight.",
      takeaway="Before a long straight, the exit matters more than the entry.",
      fmt="comparison A/B", category="driving technique", difficulty="beginner", score=4.1,
      hypothesis="Driving-technique explainer without numbers: does a schematic ghost comparison hold attention as well as rule explainers?",
      risk_notes="No speeds or lap-time numbers are given; the comparison is relative and schematic. No real circuit, team or driver.",
      key=["CA"],
      research=[
        "DrivingFast.net (fuente 1): si la curva desemboca en una recta, puede ser mejor un vértice tardío, enderezar el coche y acelerar antes para salir rápido.",
        "SimRacing Pro (fuente 2): vértice tardío = salida más recta y rápida; vértice temprano = más velocidad de entrada pero peor salida.",
        "Sin cifras: la diferencia se muestra con un 'fantasma' del coche y chips LIFT / FULL POWER.",
      ],
      sources=[("DrivingFast.net — The racing line", "https://www.drivingfast.net/racing-line/", "Late apex before a straight: straighten the car, power on earlier, high-speed exit."),
               ("SimRacing Pro — What is the apex? Early vs late apex", "https://simracing-pro.com/what-is-apex/", "Late apex gives a straighter, faster exit; early apex costs exit speed.")],
      assumptions=["Mapa esquemático de una curva de 90° a la derecha seguida de una recta; no es un circuito real.", "Un solo coche, mostrado dos veces (A y B) y como fantasma en S6."],
      glossary=[("apex", "the inside point of a corner the car passes closest to"), ("turn-in", "where the driver starts steering"), ("late apex", "clipping the apex later in the corner for a straighter exit")],
      vo_notes_en=["Calm, explanatory. 'apex' = AY-pex."],
      handoff=["Mapa esquemático: recta de bajada x 20 (y 80 a 40), curva de 90° a la derecha, recta principal en y ~25 de x 25 a 95.",
               "Trazada A (vértice temprano) y B (vértice tardío) dibujadas con líneas de color; B termina más adelante en la recta en el mismo tiempo.",
               "Sin números de velocidad: solo chips LIFT (rojo) y FULL POWER (verde)."],
      qa=["Same time window in A and B; B ends further down the straight", "No numbers on screen", "No real circuit or branding"],
      pub={"en": dict(titles=["Why F1 drivers turn in late", "Slower into the corner, faster down the straight"],
                      desc="Turn in early and you carry speed in, but run wide on exit and wait for full power. Turn in later, clip a late apex, and the exit is straighter: full power earlier, faster all the way down the straight.",
                      cover="SLOWER IN / *faster out*", tags=["#f1", "#formula1", "#racingline", "#motorsport", "#sportsiq"])},
      social={"en": dict(ig="He's slower into the corner. And faster down the straight. How? 🏎️\n\n🔴 Early apex → runs wide on exit → waits for full power\n🟢 Late apex → straighter exit → full power earlier\n\nBefore a long straight, the exit matters more than the entry.",
                         tt="Slower in, faster out 🏎️ The late apex.", yt="Why F1 drivers turn in late 🏎️",
                         pin="Sim racers: which corner do you always get wrong? 👇")})
    p = E.p
    p("CA", "TA", "The car", 20, 80)
    E.setup(cam_target=(50, 50), fov=0, cam_type="schematic_topdown", cam_desc="Top-down schematic map in the top 55% of the frame; throttle bar below")
    E.scene("Hook: slower in, faster out", 3.5, "HOW?", ("He's slower into the corner. And faster down the straight.",),
            [hl(0.2, "CA", 3.3)], [o(0.6, 3.5, "label_chip_question", "SLOWER = FASTER?", "", "CA")], move="static", sfx=[(0.0, "minimal electronic pulse"), (3.2, "short riser 0.3 s")])
    E.scene("Setup: corner, then straight", 4.0, "THE SETUP", ("A right-hand corner, then the longest straight on the lap.",),
            [hl(0.3, "CA", 3.5)], [o(0.4, 4.0, "track_highlight", "LONG STRAIGHT", "", "y 25, x 25-95")])
    E.scene("A · Early apex", 7.0, "A · EARLY", ("Early turn-in, early apex. He runs wide on the exit and has to wait for full power.",),
            [mv(0.2, "CA", (20, 52), 0.8, "brake"), mv(1.0, "CA", (24, 34), 0.6, "early_apex"), mv(1.6, "CA", (34, 17), 0.7, "run_wide_lift"),
             mv(2.3, "CA", (66, 20), 1.4, "straight_late_power"), freeze_at(3.7, 3.3, "Freeze on the straight.")],
            [o(1.0, 7.0, "racing_line_red", "", "", "CA path"), o(1.6, 3.0, "throttle_chip_red", "LIFT", "", "CA"), o(3.7, 7.0, "position_marker_red", "HERE", "", "CA")],
            transition="rewind_effect", sfx=[(0.2, "engine downshift"), (1.6, "engine lift"), (3.7, "freeze click + short negative tone")])
    E.rewind(risk="Must end in the exact S2 state.")
    E.scene("B · Late apex", 7.5, "B · LATE", ("Now he brakes straight, turns in later, and clips a late apex. Straighter exit, full power sooner.",),
            [mv(0.2, "CA", (19, 44), 0.9, "brake_straight"), mv(1.1, "CA", (26, 30), 0.6, "late_apex"), mv(1.7, "CA", (36, 26), 0.5, "exit_full_power"),
             mv(2.2, "CA", (80, 25), 1.5, "straight_full_power"), freeze_at(3.7, 3.8, "Freeze on the straight, further ahead than in A.")],
            [o(1.1, 7.5, "racing_line_green", "", "", "CA path"), o(1.7, 3.5, "throttle_chip_green", "FULL POWER", "", "CA"), o(3.7, 7.5, "position_marker_green", "FURTHER", "", "CA")],
            transition="flash_to_freeze", sfx=[(0.2, "engine downshift"), (1.7, "engine full throttle"), (3.7, "freeze click")])
    E.still("Why: the exit wins the straight", 6.0, "WHY", ("A better exit gains speed all the way down the straight. That's why the exit matters more.",),
            of=5, at=3.7, ghosts=((3, 3.7), ["CA"]), events=[hl(0.2, "CA", 5.5, "Ghost of A behind the real car.")],
            overlays=[o(0.2, 6.0, "gap_bracket_green", "SAME TIME, FURTHER AHEAD", "", "ghost CA - CA")],
            transition="dark_dissolve_0.4s", sfx=[(0.0, "freeze click + music ducks -12 dB")])
    E.rule(5.0, ("Before a straight, the exit matters most. Early or late apex?",), ("THE LATE APEX", ""),
           [("Brake straight, turn in later", ""), ("Straighter exit, full power sooner", "")], ("Early apex or late apex: which corner on your track?", ""))
    return E
