"""EP024 · american_football · The Middle Screen: Let Them Rush (2027-W01), multisport-en. Replaces the tennis split step (Juan, 2026-12-27: only American football and basketball for two weeks)."""
from epkit import *

def build():
    E = Ep("EP024", "american_football", "2027-W01", "2027-01-09", variable=dict(actors=["O1", "O2"], en="Only the timing of the screen (quarterback and back): throw at once or wait; snap, camera, the four rushers and the linemen are identical"),
      title=("The Middle Screen: Let Them Rush",),
      brand="SPORT IQ · SCREEN",
      hook=("Their rush is coming hard. What if you let them in?",),
      cta=("Screen: throw early or wait for the rush?",),
      objective=("Run a middle screen: sell the drop, invite the rush, wait for it to clear, then lift the ball to the back settled behind it with linemen releasing in front",),
      problem="The quarterback throws the screen too early, before the rush has cleared; the rushers are still in the throwing lane.",
      solution="Sell a normal drop, let the rushers run upfield past the back, then loft the ball over them; interior linemen release and lead through the middle.",
      takeaway="Patience creates the screen: let them rush, then lift it over.",
      fmt="error / rewind / solution", category="offense / screen", difficulty="beginner", score=4.2,
      hypothesis="Contrarian hook ('let them in') on SPORT IQ, American football focus for two weeks (growth test).",
      risk_notes="Concept described as in the coaching source (counter to aggressive rushes; common youth mistake: throwing too early). No yardage, no tackle, no touchdown shown.",
      key=["O1", "O2", "D2", "D3"],
      research=[
        "CoachYouths, Middle Screen (fuente 1): pantalla retardada que ataca el centro tras atraer a los pass rushers hacia arriba; contraataque contra rushes agresivos. El QB vende el drop, invita al rush y lanza por encima; el receptor se retrasa y se acomoda detrás del rush; la línea vende protección y luego suelta. Errores comunes en juveniles: lanzar demasiado pronto, soltar a los bloqueadores demasiado pronto. 'La paciencia crea la pantalla.'",
        "CoachYouths, cómo defender pantallas (fuente 2): una pantalla busca frenar un pass rush agresivo, llevar el balón al espacio rápido y usar bloqueadores delante del balón.",
        "No se da ninguna cifra de yardas ni porcentaje.",
      ],
      sources=[("CoachYouths — Middle Screen", "https://www.footballplaybookdesigner.com/library/article/middle-screen", "Delayed screen after drawing rushers upfield; sell the drop, invite the rush; common mistake: throwing too early."),
               ("CoachYouths — How to Defend Screen Plays", "https://www.footballplaybookdesigner.com/library/article/how-to-defend-screen-plays", "A screen tries to slow an aggressive pass rush, get the ball into space and use blockers in front of the ball.")],
      assumptions=["Formación de escopeta genérica con un corredor; sin equipos ni jugadores reales."],
      glossary=[("screen", "a short pass behind the rush with blockers in front"), ("rush", "defenders attacking the quarterback"), ("release", "linemen stop pass-blocking and run to block downfield")],
      vo_notes_en=["S5: slow down on 'and waits'."],
      handoff=["S3: O1 lanza pronto; D3 sigue en la línea de pase (anillo rojo). Sin intercepción: congelar en el aire.",
               "S5: O1 retrocede más, los rushers pasan de largo; O2 se acomoda detrás; O4-O6 sueltan y se colocan delante; pase bombeado por encima. Congelar en la recepción con los bloqueadores delante."],
      qa=["Same snap in A and B", "S5: rushers past O2 before the throw", "No tackle, yardage or touchdown shown"],
      pub={"en": dict(titles=["The middle screen: let them rush", "Their rush is coming hard. Let them in."],
                      desc="An aggressive pass rush wants the quarterback. Throw the screen too early and the rushers are still in the lane. Sell the drop, let them run past the back, then lift it over with your linemen in front.",
                      cover="LET THEM COME / *then screen*", tags=["#americanfootball", "#nfl", "#footballiq", "#screenpass", "#sportsiq"])},
      social={"en": dict(ig="Their rush is coming hard. What if you let them in? 🏈\n\n🔴 Throw the screen early → the rushers are still in the lane\n🟢 Sell the drop, wait → the rush runs past → linemen release → lift it over\n\nPatience creates the screen.",
                         tt="Let them rush 🏈 Then screen.", yt="The middle screen: let them rush 🏈",
                         pin="Coaches: what's your best screen vs a blitz-happy defense? 👇")})
    p = E.p
    p("O1", "O", "Quarterback (shotgun)", 20, 50); p("O2", "O", "Running back (SCREEN)", 20, 56)
    for i, y in zip(range(3, 8), (42, 46, 50, 54, 58)): p(f"O{i}", "O", ["Left tackle", "Left guard", "Center", "Right guard", "Right tackle"][i-3], 29, y)
    p("O8", "O", "Wide receiver left", 30, 10); p("O9", "O", "Wide receiver right", 30, 90); p("O10", "O", "Slot right", 29.5, 76); p("O11", "O", "Slot left", 29.5, 26)
    p("D1", "D", "Defensive end", 31.5, 40); p("D2", "D", "Defensive tackle", 31.5, 47); p("D3", "D", "Defensive tackle", 31.5, 53); p("D4", "D", "Defensive end", 31.5, 60)
    p("D5", "D", "Linebacker", 38, 46); p("D6", "D", "Linebacker", 38, 58); p("D7", "D", "Cornerback left", 36, 10); p("D8", "D", "Cornerback right", 36, 90)
    p("D9", "D", "Safety", 52, 40); p("D10", "D", "Safety", 52, 66)
    E.setup(holder="O5", ball=(29.5, 50), cam_target=(26, 52), fov=54, cam_type="all22_high", cam_desc="All-22 style: high behind the offense, ~20 m up, tilted 55 deg; frame x 8-50, middle of the field")
    E.scene("Hook: let them in", 3.5, "SCREEN", ("Their rush is coming hard. What if you let them in?",),
            [hl(0.2, "D3", 3.3)], [o(0.6, 3.5, "label_chip_orange_ring", "THE RUSH", "", "D2,D3")], move="slow push-in 5%", sfx=[(0.0, "stadium ambience"), (3.2, "short riser 0.3 s")])
    E.scene("Setup: the bait", 3.5, "THE SETUP", ("Four rushers want the quarterback. That's the bait.",),
            [hl(0.3, "O1", 3.0)], [o(0.3, 3.5, "arrow_orange", "", "", "D1-D4 -> O1")])
    E.scene("A · Too early", 6.5, "A · TOO EARLY", ("He throws too early. The rushers are still in the way.",),
            [ball(0.2, "O5", "snap", "O1", 0.3), mv(0.5, "O1", (18, 50), 0.4, "drop"), mv(0.5, "O2", (22, 54), 0.5, "screen_release"),
             mv(0.3, "D3", (16, 53), 1.4, "rush_upfield"), mv(0.3, "D2", (16, 47), 1.4, "rush_upfield"), mv(0.3, "D1", (17, 42), 1.4, "rush"), mv(0.3, "D4", (17, 60), 1.4, "rush"),
             ball(0.9, "O1", "throw", "O2", 0.5),
             freeze_at(1.1, 5.4, "Freeze with the ball in the air and D3 in the lane.")],
            [o(0.9, 1.1, "pass_line_solid_white", "", "", "O1->O2"), o(1.1, 6.5, "red_x_icon_and_ring", "TOO EARLY", "", "D3")],
            transition="rewind_effect", sfx=[(0.2, "snap"), (0.9, "throw"), (1.1, "freeze click + short negative tone")])
    E.rewind(risk="Must end in the exact S2 state.")
    E.scene("B · Wait, then lift it", 7.5, "B · LET THEM RUSH", ("Now he sells the drop and waits. The rush runs past, the linemen release, and he lifts it over.",),
            [ball(0.2, "O5", "snap", "O1", 0.3), mv(0.5, "O1", (13, 50), 0.9, "sell_deep_drop"), mv(1.2, "O2", (23, 55), 0.6, "delay_and_settle"),
             mv(0.3, "D3", (16, 53), 1.4, "rush_upfield"), mv(0.3, "D2", (16, 47), 1.4, "rush_upfield"), mv(0.3, "D1", (17, 42), 1.4, "rush"), mv(0.3, "D4", (17, 60), 1.4, "rush"),
             mv(1.0, "O5", (31, 50), 0.8, "release_lead"), mv(1.0, "O4", (30, 46), 0.8, "release_lead"), mv(1.0, "O6", (30, 58), 0.8, "release_lead"),
             ball(1.8, "O1", "throw", "O2", 0.5, notes="Touch pass lofted over the rushers."), freeze_at(2.4, 5.1, "Freeze on the catch, blockers in front.")],
            [o(1.0, 1.8, "arrow_blue_dribble", "RELEASE", "", "O4,O5,O6"), o(1.8, 2.3, "pass_arc_white", "", "", "O1->O2"), o(2.4, 7.5, "label_chip_green_check", "BLOCKERS IN FRONT", "", "O2")],
            transition="flash_to_freeze", sfx=[(0.2, "snap"), (1.8, "soft throw"), (2.4, "freeze click")])
    E.still("Why: they ran past", 6.0, "WHY", ("The harder they rush, the more space they leave behind them.",),
            of=5, at=2.3, events=[hl(0.2, "O2", 5.5)], overlays=[o(0.2, 6.0, "ground_zone_green_translucent", "SPACE THEY LEFT", "", "polygon:(22,44)(34,44)(34,62)(22,62)"),
                                                                  o(1.6, 6.0, "source_chip_small", "CoachYouths · Middle Screen", "", "screen")],
            transition="dark_dissolve_0.4s", sfx=[(0.0, "freeze click + ambience ducks -12 dB")])
    E.rule(5.0, ("Patience creates the screen. Throw early, or wait for the rush?",), ("LET THEM RUSH", ""),
           [("Sell the drop, invite the rush", ""), ("Wait, then lift it over", "")], ("Screen: throw early or wait for the rush?", ""))
    return E
