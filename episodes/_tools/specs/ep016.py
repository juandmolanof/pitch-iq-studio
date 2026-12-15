"""EP016 · formula_1 · Overtake Mode: Earn the Attack a Lap Early (W53), multisport-en. Schematic map."""
from epkit import *

def build():
    E = Ep("EP016", "formula_1", "2026-W53", "2026-12-29",
      title=("F1 2026: Why the Attack Starts a Lap Earlier",),
      brand="SPORT IQ · F1 OVERTAKE MODE",
      hook=("No DRS anymore. So how does the car behind attack?",),
      cta=("Where would you attack: the straight or the braking zone?",),
      objective=("Understand the 2026 Overtake Mode: within one second at the detection point earns extra electrical energy for the next lap",),
      problem="The chasing car arrives at the detection point more than one second behind, so it gets no extra energy for the next lap and cannot attack.",
      solution="Push through the corners before the detection point to be within one second there; the next lap the car can use extra electrical energy to attack.",
      takeaway="The overtake is earned a lap earlier, at one point on the track.",
      fmt="comparison A/B", category="rules explained", difficulty="beginner", score=4.2, illustrative=True,
      hypothesis="Rule-change explainer: does a 'what replaced DRS' hook attract new F1 fans?",
      risk_notes="Use only what F1's official 2026 beginner's guide states (within 1 s at a designated point, extra power for the whole next lap, +0.5 MJ). Gaps on screen are ILLUSTRATIVE. No real teams, drivers or circuit.",
      key=["CA", "CB"],
      research=[
        "Guía oficial de F1 para 2026 (fuente 1): Overtake Mode es nuevo en 2026. Si un coche llega a menos de un segundo del que persigue en un punto designado de la pista, durante toda la vuelta siguiente puede usar (y recargar) un poco más de energía eléctrica, +0,5 MJ.",
        "La misma guía explica que Overtake Mode reemplaza en la práctica al DRS, y que la aerodinámica activa (alerón móvil) ya la usan todos, todo el tiempo.",
        "Fuente 2 (Keith Prowse, divulgativa) confirma el umbral de un segundo en el punto de detección y que el beneficio es eléctrico, no aerodinámico.",
        "Las distancias en el mapa son esquemáticas; los tiempos de diferencia (1,2 s y 0,9 s) son ILUSTRATIVOS y llevan esa etiqueta en pantalla (regla de Juan).",
      ],
      sources=[("Formula 1 — The beginner's guide to the 2026 regulations", "https://www.formula1.com/en/latest/article/the-beginners-guide-to-the-2026-regulations.6j0tS0hrHG2T01tpmK6XYz", "Overtake Mode: within one second at a designated point; extra electrical power (+0.5 MJ) for the whole next lap; replaces DRS."),
               ("Keith Prowse — What is DRS? (and what replaced it in 2026)", "https://www.keithprowsetravel.com/blog/what-is-drs/", "Active Aero for all cars; Overtake Mode within one second at a detection point.")],
      assumptions=["Mapa esquemático, no es un circuito real. Dos coches genéricos sin marcas.", "No se explican otros modos (Boost, Recharge) para mantener una sola idea."],
      glossary=[("Overtake Mode", "2026 F1 system: extra electrical energy for the next lap if within one second at the detection point"),
                ("detection point", "the designated place on track where the gap is measured"), ("DRS", "Drag Reduction System, the rear-wing flap used until 2025")],
      vo_notes_en=["Clear and factual; say 'one second' slowly. 'Overtake Mode' capitalised as a name."],
      handoff=["Mapa esquemático (adaptador de EP006). Línea de detección en x 30, recta principal de x 30 a x 92 (y 70).",
               "Todas las cifras de diferencia llevan la etiqueta visible ILLUSTRATIVE.",
               "S5: chip 'NEXT LAP' y halo eléctrico (azul claro) en CA cuando tiene Overtake Mode. Congelar lado a lado, sin completar el adelantamiento.",
               "No usar logos de F1, FIA, equipos ni pilotos."],
      qa=["Gap chips show ILLUSTRATIVE", "S3: CA crosses the detection line > 1 s behind; S5: < 1 s", "Overtake not completed on screen"],
      pub={"en": dict(titles=["F1 2026: why the attack starts a lap earlier", "No DRS anymore: how does the car behind attack?"],
                      desc="In 2026, DRS is gone. If the car behind is within one second at the detection point, it gets extra electrical energy for the whole next lap. So the real fight starts a lap before the overtake.",
                      cover="NO MORE DRS / *what now?*", tags=["#f1", "#formula1", "#f12026", "#motorsport", "#sportsiq"])},
      social={"en": dict(ig="No DRS anymore. So how does the car behind attack? 🏎️\n\n1️⃣ Get within one second at the detection point\n2️⃣ Next lap: extra electrical energy (Overtake Mode)\n3️⃣ Now you can attack\n\nThe overtake is earned a lap earlier. (Gaps shown are illustrative.)",
                         tt="No more DRS 🏎️ The 2026 overtake starts a lap earlier.", yt="F1 2026: why the attack starts a lap earlier 🏎️",
                         pin="Do you miss DRS or prefer Overtake Mode? 👇")})
    p = E.p
    p("CA", "TA", "Car A: the chasing car (blue)", 18, 70)
    p("CB", "TB", "Car B: the car ahead (orange)", 26, 70)
    E.setup(cam_target=(50, 55), fov=0, cam_type="schematic_topdown", cam_desc="Top-down schematic map in the top 55% of the frame; timing panel below")
    E.scene("Hook: no DRS", 3.5, "NO DRS?", ("No DRS anymore. So how does the car behind attack?",),
            [hl(0.2, "CA", 3.3)], [o(0.4, 3.5, "crossed_icon", "DRS", "", "screen"), o(1.0, 3.5, "label_chip_question", "ATTACK HOW?", "", "CA")],
            move="static", sfx=[(0.0, "minimal electronic pulse"), (3.2, "short riser 0.3 s")])
    E.scene("Setup: the detection point", 4.0, "THE SETUP", ("Car A chases car B. Watch the line before the straight.",),
            [hl(0.3, "CA", 3.5)], [o(0.6, 4.0, "detection_line_marker", "DETECTION POINT", "", "x 30 line"), o(1.2, 4.0, "gap_chip", "GAP: ? s", "", "CA-CB")])
    E.scene("A · More than one second", 7.0, "A · TOO FAR",
            ("He crosses the line more than a second behind. No extra energy next lap. He's stuck.",),
            [mv(0.2, "CB", (78, 70), 3.0, "drive"), mv(0.2, "CA", (64, 70), 3.0, "drive"),
             freeze_at(3.4, 3.6, "Freeze on the straight, gap unchanged.")],
            [o(1.0, 7.0, "gap_chip_red", "GAP 1.2 s · ILLUSTRATIVE", "", "CA-CB at detection"), o(3.4, 7.0, "red_x_icon_and_ring", "NO OVERTAKE MODE", "", "CA")],
            transition="rewind_effect", sfx=[(1.0, "timing beep (low)"), (3.4, "freeze click + short negative tone")])
    E.rewind(vo=("Same chase.",), section="RESET", label=("SAME CHASE", ""), risk="Must end in the exact S2 state.")
    E.scene("B · Within one second", 8.5, "B · WITHIN 1 s",
            ("Now he pushes through the last corners and crosses within one second. Next lap: extra electrical energy. Now he can attack.",),
            [mv(0.2, "CB", (78, 70), 3.0, "drive"), mv(0.2, "CA", (72, 70), 3.0, "drive_push", "Better exit from the final corners; closes the gap before the line."),
             mv(3.6, "CB", (90, 70), 1.6, "drive_next_lap", "NEXT LAP (schematic jump shown with a chip)."), mv(3.6, "CA", (90, 64), 1.6, "attack_with_overtake_mode", "Pulls alongside."),
             freeze_at(5.4, 3.1, "Freeze side by side. Overtake not completed.")],
            [o(1.0, 8.5, "gap_chip_green", "GAP 0.9 s · ILLUSTRATIVE", "", "CA-CB at detection"), o(3.4, 8.5, "next_lap_chip", "NEXT LAP", "", "screen"),
             o(3.6, 8.5, "energy_glow_blue", "OVERTAKE MODE", "", "CA")],
            transition="flash_to_freeze", sfx=[(1.0, "timing beep (high)"), (3.6, "electric whine rising"), (5.4, "freeze click")])
    E.still("Why: earned a lap earlier", 6.0, "WHY",
            ("The pass is earned a lap earlier, at one point on the track. The fight starts before the straight.",),
            of=5, at=1.0, events=[hl(0.2, "CA", 5.5, "Detection line pulses.")],
            overlays=[o(0.2, 6.0, "detection_line_marker", "WITHIN 1 s HERE", "", "x 30 line"), o(1.4, 6.0, "info_chip", "= EXTRA ENERGY NEXT LAP", "", "screen"),
                      o(2.4, 6.0, "source_chip_small", "Source: F1 2026 beginner's guide", "", "screen")],
            transition="dark_dissolve_0.4s", sfx=[(0.0, "freeze click + music ducks -12 dB")])
    E.rule(5.0, ("Within one second at the line, attack next lap. Where would you attack?",), ("OVERTAKE MODE", ""),
           [("Within 1 s at the detection point", ""), ("Extra energy for the next lap", "")], ("Where would you attack: the straight or the braking zone?", ""))
    return E
