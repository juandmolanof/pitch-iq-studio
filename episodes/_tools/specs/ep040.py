"""EP040 · basketball · Drive and Kick: Spacing (2027-W04), multisport-en."""
from epkit import *

def build():
    E = Ep("EP040", "basketball", "2027-W04", "2027-01-26", variable=dict(actors=["O3"]),
      title=("Drive and Kick: Spacing Makes It Work",),
      brand="SPORT IQ · DRIVE & KICK",
      hook=("Same drive, same pass. One shot is open, one isn't. Why?",),
      cta=("Where do you stand when a teammate drives?",),
      objective=("Space to the corner three when a teammate drives, so the help defender has too far to recover",),
      problem="The shooter stands too close to the paint; his defender helps on the drive and recovers in one step.",
      solution="The shooter spaces to the corner three; if his defender helps, the kick-out leaves him too far to recover.",
      takeaway="When a teammate drives, get wide: distance makes the kick-out open.",
      fmt="error / rewind / solution", category="offense / spacing", difficulty="beginner", score=4.2,
      hypothesis="Spacing told through one player: does a 'same drive, same pass' hook clarify an abstract idea?",
      risk_notes="No shot result shown; freeze on the catch with the defender's distance visible.",
      key=["O1", "O3", "X3"],
      research=[
        "Breakthrough Basketball, Drive-Kick-Swing (fuente 1): penetrar a la pintura obliga a la defensa a ayudar; los jugadores sin balón deben estar bien espaciados y llenar los lugares abiertos.",
        "El video muestra una sola variable: dónde está el tirador cuando su defensor ayuda.",
      ],
      sources=[("Breakthrough Basketball — Drive-kick-swing drills (Nate Steege)", "https://www.breakthroughbasketball.com/drills/steege-drive-kick-swing", "Drive to force help; stay spaced ready to receive; fill open spots."),
               ("Drive and kick basketball drills (video)", "https://www.youtube.com/watch?v=DUIDA6WjJhY", "Attack the basket, draw defenders, find open shooters.")],
      assumptions=["Media cancha 5 contra 5 genérica; sin equipos ni jugadores reales."],
      glossary=[("drive", "dribbling toward the basket"), ("kick-out", "a pass from the paint out to a shooter"), ("help defender", "a defender who leaves his man to stop the drive"), ("spacing", "distance between offensive players")],
      vo_notes_en=["S6: stress 'too far'."],
      handoff=["S3: O3 parado cerca de la pintura (82,30); X3 ayuda y recupera en un paso; tiro contestado. Congelar en la recepción.",
               "S5: O3 se abre a la esquina (90,6) antes de la penetración; X3 ayuda y no llega a recuperar. Anillo de distancia en la recepción."],
      qa=["Same drive path in A and B", "S5: X3 clearly farther from O3 at the catch", "No shot result shown"],
      pub={"en": dict(titles=["Drive and kick: spacing makes it work", "Same drive, same pass: why is one shot open?"],
                      desc="If the shooter stands near the paint, his defender can help on the drive and still recover in one step. Space to the corner three: when the defender helps, the kick-out leaves him too far away.",
                      cover="GET WIDE / *get open*", tags=["#basketball", "#hoops", "#basketballiq", "#basketballcoach", "#sportsiq"])},
      social={"en": dict(ig="Same drive, same pass. One shot is open, one isn't. Why? 🏀\n\n🔴 Shooter near the paint → his defender helps and recovers in one step\n🟢 Shooter in the corner → help leaves him too far to recover\n\nWhen a teammate drives, get wide.",
                         tt="Same drive, same pass 🏀 Spacing is the difference.", yt="Drive and kick: spacing makes it work 🏀",
                         pin="Where do you stand when a teammate drives? 👇")})
    p = E.p
    p("O1", "O", "Ball handler (THE DRIVER)", 55, 50); p("O3", "O", "Shooter", 82, 30); p("O2", "O", "Wing", 62, 85); p("O5", "O", "Big man", 84, 66)
    p("X1", "X", "Guards O1", 60, 50); p("X3", "X", "Guards O3 (THE HELPER)", 79, 34); p("X2", "X", "Guards O2", 66, 80); p("X5", "X", "Guards O5", 86, 62)
    E.setup(holder="O1", ball=(55.5, 50), cam_target=(76, 38), fov=52, cam_type="overhead_tilted", cam_desc="Overhead tilted from the top of the key, ~10 m high, framing the lane and the left corner")
    E.scene("Hook: one open, one not", 3.5, "WHY?", ("Same drive, same pass. One shot is open, one isn't.",),
            [hl(0.2, "O3", 3.3)], [o(0.6, 3.5, "label_chip_question", "OPEN?", "", "O3")], move="slow push-in 5%", sfx=[(0.0, "gym ambience"), (3.2, "short riser 0.3 s")])
    E.scene("Setup: the drive is coming", 3.5, "THE SETUP", ("Your teammate is about to drive. Where do you stand?",),
            [hl(0.3, "O3", 3.0)], [o(0.0, 3.5, "label_chip_white", "SHOOTER", "", "O3"), o(0.6, 3.5, "label_chip_orange_ring", "HELPER", "", "X3")])
    E.scene("A · Too close", 7.0, "A · TOO CLOSE", ("He stands near the paint. His defender helps, then recovers in one step.",),
            [mv(0.4, "O1", (76, 44), 1.0, "drive"), mv(0.4, "X1", (72, 46), 1.0, "trail"), mv(0.9, "X3", (78, 41), 0.4, "help"),
             ball(1.4, "O1", "chest_pass", "O3", 0.4), mv(1.5, "X3", (81, 32), 0.4, "recover"), freeze_at(1.9, 5.1, "Catch contested.")],
            [o(1.4, 1.8, "pass_line_solid_white", "", "", "O1->O3"), o(1.9, 7.0, "red_x_icon_and_ring", "CONTESTED", "", "O3")],
            transition="rewind_effect", sfx=[(1.4, "pass"), (1.9, "freeze click + short negative tone")])
    E.rewind(risk="Must end in the exact S2 state.")
    E.scene("B · In the corner", 7.5, "B · GET WIDE", ("Now he spaces to the corner. His defender helps, and the kick-out leaves him too far away.",),
            [mv(0.0, "O3", (90, 6), 0.8, "space_to_corner"), mv(0.0, "X3", (84, 16), 0.8, "follow_partially"), mv(0.4, "O1", (76, 44), 1.0, "drive"),
             mv(0.4, "X1", (72, 46), 1.0, "trail"), mv(1.0, "X3", (78, 40), 0.6, "help"), ball(1.5, "O1", "chest_pass", "O3", 0.5),
             mv(1.7, "X3", (86, 14), 0.6, "recover_late"), freeze_at(2.0, 5.5, "Catch: X3 still far.")],
            [o(1.5, 2.0, "pass_line_solid_white", "", "", "O1->O3"), o(2.0, 7.5, "distance_ring_green", "OPEN", "", "O3")],
            transition="flash_to_freeze", sfx=[(1.5, "pass"), (2.0, "freeze click")])
    E.still("Why: distance", 6.0, "WHY", ("The farther you are, the longer his recovery. Spacing turns his help into your open shot.",),
            of=5, at=2.0, ghosts=((3, 1.9), ["O3", "X3"]), events=[hl(0.2, "X3", 5.5)],
            overlays=[o(0.2, 6.0, "distance_bar_green", "TOO FAR", "", "X3->O3")],
            transition="dark_dissolve_0.4s", sfx=[(0.0, "freeze click + ambience ducks -12 dB")])
    E.rule(5.0, ("When a teammate drives, get wide. Where do you stand?",), ("DRIVE AND KICK", ""),
           [("Space to the corner", ""), ("Make the help travel", "")], ("Where do you stand when a teammate drives?", ""))
    return E
