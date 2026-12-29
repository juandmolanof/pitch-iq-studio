"""EP053 · american_football · Keep Contain vs the Bootleg (2027-W06), multisport-en."""
from epkit import *

def build():
    E = Ep("EP053", "american_football", "2027-W06", "2027-02-11", variable=dict(actors=["D1"]),
      title=("The Bootleg: Why the End Must Stay Outside",),
      brand="SPORT IQ · BOOTLEG",
      hook=("He chased the running back. The quarterback had the ball.",),
      cta=("Defensive ends: crash or keep contain?",),
      objective=("Show why the backside defensive end must keep contain (outside position) against play-action bootlegs",),
      problem="The backside defensive end crashes inside to chase the run fake; the quarterback keeps the ball and runs outside with nobody there.",
      solution="The end squeezes down but keeps outside leverage; when the quarterback bootlegs, he runs straight into him.",
      takeaway="Backside end: squeeze, but never give up the outside.",
      fmt="error / rewind / solution", category="defense vs play-action", difficulty="intermediate", score=4.1,
      hypothesis="Defensive-assignment episode: does a 'he chased the wrong player' hook work for casual fans?",
      risk_notes="No sack, hit or touchdown shown; freeze on the confrontation. Linemen stay behind the line of scrimmage.",
      key=["O1", "O2", "D1"],
      research=[
        "The Key Play, 'Bread and butter: the bootleg' (fuente 1): el quarterback tiene que superar la contención del defensive end; si el end ataca hacia arriba manteniendo la contención, el bootleg pierde efecto.",
        "CoachYouths, 'Cutback control' (fuente 2): mantener ventaja por fuera (outside leverage) y cerrar de fuera hacia adentro.",
        "El video muestra la responsabilidad de un solo jugador: el end del lado contrario a la finta.",
      ],
      sources=[("The Key Play — Bread and butter: the bootleg", "https://www.thekeyplay.com/content/2013/may/14/bread-and-butter-bootleg", "The QB must get outside the contain rush of the defensive end."),
               ("CoachYouths — Cutback control", "https://www.footballplaybookdesigner.com/library/article/cutback-control", "Maintain outside leverage and close outside-in.")],
      assumptions=["11 contra 11 simplificado: 11 ofensivos y 9 defensivos visibles.", "Sin equipos, logos ni jugadores reales."],
      glossary=[("bootleg", "QB fakes a handoff one way and rolls out the other way"), ("contain", "keeping the ball carrier inside by staying outside him"), ("play-action", "a pass play that starts with a run fake")],
      vo_notes_en=["S1 deadpan humour."],
      handoff=["Ventana de 50 yardas, LOS en x 30. D1 (end izquierdo de la defensa vista desde la ofensiva) con anillo naranja todo el video.",
               "S3: D1 se cierra hacia la finta; O1 sale por fuera sin nadie. Congelar.",
               "S5: D1 aprieta pero se queda por fuera; O1 sale y se encuentra con D1. Congelar sin contacto (sin sack)."],
      qa=["Same snap and fake in A and B", "No sack or hit shown", "Linemen behind the line"],
      pub={"en": dict(titles=["The bootleg: why the end must stay outside", "He chased the running back. The QB had the ball."],
                      desc="On a bootleg, the quarterback fakes the handoff one way and runs the other. If the backside defensive end crashes inside on the fake, the outside is empty. Squeeze, but keep contain.",
                      cover="WRONG GUY / *keep contain*", tags=["#americanfootball", "#nfl", "#footballiq", "#defense", "#sportsiq"])},
      social={"en": dict(ig="He chased the running back. The quarterback had the ball. 🏈\n\n🔴 End crashes inside on the run fake → QB runs outside, nobody there\n🟢 End squeezes but keeps the outside → QB runs right into him\n\nBackside end: never give up the outside.",
                         tt="Chased the wrong guy 🏈 Keep contain.", yt="The bootleg: why the end must stay outside 🏈",
                         pin="Defensive ends: crash or keep contain? 👇")})
    p = E.p
    p("O1", "O", "Quarterback (under center)", 27, 50); p("O2", "O", "Running back (THE FAKE)", 22, 50)
    p("O3", "O", "Left tackle", 29, 42); p("O4", "O", "Left guard", 29, 46); p("O5", "O", "Center", 29, 50); p("O6", "O", "Right guard", 29, 54); p("O7", "O", "Right tackle", 29, 58)
    p("O8", "O", "Wide receiver left", 30, 10); p("O9", "O", "Wide receiver right", 30, 90); p("O10", "O", "Slot right", 29.5, 76); p("O11", "O", "Tight end right (drag route)", 29, 62)
    p("D1", "D", "Backside defensive end (CONTAIN)", 31.5, 36); p("D2", "D", "Defensive tackle", 31.5, 46); p("D3", "D", "Defensive tackle", 31.5, 54)
    p("D4", "D", "Defensive end", 31.5, 63); p("D5", "D", "Linebacker", 39, 44); p("D6", "D", "Linebacker", 39, 58); p("D7", "D", "Cornerback left", 36, 10)
    p("D8", "D", "Cornerback right", 36, 90); p("D9", "D", "Safety", 52, 50)
    E.setup(holder="O5", ball=(29.5, 50), cam_target=(30, 44), fov=54, cam_type="all22_high", cam_desc="All-22 style: high behind the offense, ~20 m up, tilted 55 deg; frame x 12-55, left side emphasised")
    E.scene("Hook: wrong guy", 3.5, "WRONG GUY", ("He chased the running back. The quarterback had the ball.",),
            [hl(0.2, "D1", 3.3)], [o(0.6, 3.5, "label_chip_question", "WHO HAS IT?", "", "D1")], move="slow push-in 5%", sfx=[(0.0, "stadium ambience"), (3.2, "short riser 0.3 s")])
    E.scene("Setup: his job", 3.5, "THE SETUP", ("This end has one job on this side: keep the outside.",),
            [hl(0.3, "D1", 3.0)], [o(0.0, 3.5, "label_chip_orange_ring", "CONTAIN", "", "D1"), o(0.6, 3.5, "zone_shade_orange_light", "OUTSIDE", "", "polygon:(26,20)(34,20)(34,36)(26,36)")])
    E.scene("A · Crashes inside", 7.0, "A · CRASH", ("He crashes inside on the run fake. The quarterback keeps it and runs outside. Nobody's there.",),
            [ball(0.2, "O5", "snap", "O1", 0.2), mv(0.3, "O2", (27, 58), 0.6, "run_fake_right"), mv(0.4, "O1", (26, 52), 0.4, "fake_handoff"),
             mv(0.3, "D1", (30, 50), 0.8, "crash_down"), mv(0.9, "O1", (24, 30), 1.2, "bootleg_left"), mv(1.2, "D1", (28, 42), 0.6, "turn_late"),
             mv(0.3, "O11", (33, 32), 1.7, "drag"), freeze_at(2.2, 4.8, "QB outside, edge empty.")],
            [o(0.3, 1.1, "arrow_orange", "", "", "D1 -> inside"), o(2.2, 7.0, "red_x_icon_and_ring", "EDGE OPEN", "", "O1")],
            transition="rewind_effect", sfx=[(0.2, "snap"), (2.2, "freeze click + short negative tone")])
    E.rewind(risk="Must end in the exact S2 state.")
    E.scene("B · Keep contain", 7.5, "B · CONTAIN", ("Now he squeezes, but stays outside. The quarterback rolls out, straight into him.",),
            [ball(0.2, "O5", "snap", "O1", 0.2), mv(0.3, "O2", (27, 58), 0.6, "run_fake_right"), mv(0.4, "O1", (26, 52), 0.4, "fake_handoff"),
             mv(0.3, "D1", (28, 40), 0.8, "squeeze_keep_contain"), mv(0.9, "O1", (25, 38), 0.8, "bootleg_left"), mv(1.1, "D1", (25.5, 35.5), 0.5, "contain"),
             mv(0.3, "O11", (33, 32), 1.7, "drag"), freeze_at(1.8, 5.7, "QB meets D1; no contact shown.")],
            [o(0.3, 1.1, "arrow_orange", "", "", "D1 squeeze"), o(1.8, 7.5, "label_chip_green_check", "CONTAINED", "", "D1")],
            transition="flash_to_freeze", sfx=[(0.2, "snap"), (1.8, "freeze click")])
    E.still("Why: someone owns the edge", 6.0, "WHY", ("The fake pulls everyone inside. One player has to own the edge. That's him.",),
            of=5, at=1.6, ghosts=((3, 1.6), ["D1"]), events=[hl(0.2, "D1", 5.5)],
            overlays=[o(0.2, 6.0, "zone_shade_orange", "HIS EDGE", "", "polygon:(22,28)(32,28)(32,40)(22,40)")],
            transition="dark_dissolve_0.4s", sfx=[(0.0, "freeze click + ambience ducks -12 dB")])
    E.rule(5.0, ("Squeeze, but never give up the outside. Crash or contain?",), ("KEEP CONTAIN", ""),
           [("Squeeze the run", ""), ("Never give up the outside", "")], ("Defensive ends: crash or keep contain?", ""))
    return E
