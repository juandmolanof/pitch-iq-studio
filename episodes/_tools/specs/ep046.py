"""EP046 · basketball · The Box Out (2027-W05), multisport-en."""
from epkit import *

def build():
    E = Ep("EP046", "basketball", "2027-W05", "2027-02-02",
      title=("Box Out: Find Him Before the Ball",),
      brand="SPORT IQ · BOX OUT",
      hook=("He's taller, he jumps higher. And he loses the rebound. Why?",),
      cta=("Do you find your man or chase the ball?",),
      objective=("On a shot, find your man first, make contact and hold him away from the basket, then go get the ball",),
      problem="The defender turns to watch the ball; his man runs past him and grabs the offensive rebound.",
      solution="When the shot goes up, find your man, put your back into him and hold him out, then go to the ball.",
      takeaway="Find, hit, hold: then go get the ball.",
      fmt="error / rewind / solution", category="defense / rebounding", difficulty="beginner", score=4.15,
      hypothesis="Fundamentals with a paradox hook ('taller, jumps higher, loses'): does it attract youth players?",
      risk_notes="Legal contact only (no push or hold with the arms). No score shown.",
      key=["X4", "O4"],
      research=[
        "Jr. NBA (fuente 1): aprender a hacer box out para mantener al rival lejos del balón.",
        "US Sports Camps (fuente 2): comunicar el tiro ('¡tiro!') y luego bloquear al rival antes de ir al balón.",
      ],
      sources=[("Jr. NBA — How to box out and rebound", "https://jr.nba.com/video/how-to-box-out-and-rebound/", "Box out to keep your opponent away from the ball."),
               ("US Sports Camps — How to box out in basketball", "https://www.ussportscamps.com/tips/basketball/basketball-tip-boxing-out", "Communicate the shot, then box out before going to the ball.")],
      assumptions=["Media cancha genérica; sin equipos ni jugadores reales."],
      glossary=[("box out", "using your body to keep an opponent away from the rebound"), ("offensive rebound", "the shooting team gets its own miss back"), ("seal", "holding the opponent behind you")],
      vo_notes_en=["S6: 'find, hit, hold' as three beats."],
      handoff=["S3: X4 se gira a mirar el balón; O4 lo pasa y toma el rebote. Congelar en la recepción.",
               "S5: X4 busca a O4, contacto legal con la espalda, lo mantiene atrás; después va al balón y lo atrapa. Sin empujones con los brazos."],
      qa=["Legal contact only", "Same shot and miss in A and B", "No score shown"],
      pub={"en": dict(titles=["Box out: find him before the ball", "Taller, jumps higher, loses the rebound. Why?"],
                      desc="Watch the ball and your man runs right past you for the rebound. When the shot goes up, find your man, put your back into him and hold him out. Then go get the ball.",
                      cover="WATCH THE BALL? / *find your man*", tags=["#basketball", "#rebounding", "#hoops", "#basketballcoach", "#sportsiq"])},
      social={"en": dict(ig="He's taller, he jumps higher. And he loses the rebound. Why? 🏀\n\n🔴 Turn and watch the ball → your man runs past you\n🟢 Find him, hit him, hold him → then go get the ball\n\nFind, hit, hold.",
                         tt="Taller but loses the rebound? 🏀 Box out.", yt="Box out: find him before the ball 🏀",
                         pin="Coaches: what's your box-out cue? 👇")})
    p = E.p
    p("O1", "O", "Shooter", 62, 50); p("O4", "O", "Forward (crashes the glass)", 77.5, 31); p("O2", "O", "Wing", 64, 85)
    p("X1", "X", "Guards O1", 66, 50); p("X4", "X", "Guards O4 (YOU)", 80, 34); p("X2", "X", "Guards O2", 68, 80)
    E.setup(holder="O1", ball=(62.5, 50), cam_target=(80, 40), fov=50, cam_type="overhead_tilted", cam_desc="Overhead tilted from the wing, ~10 m high, framing rim and left block")
    E.scene("Hook: loses the rebound", 3.5, "WHY?", ("He's taller, he jumps higher. And loses the rebound.",),
            [hl(0.2, "X4", 3.3)], [o(0.6, 3.5, "label_chip_question", "WHY?", "", "X4")], move="slow push-in 5%", sfx=[(0.0, "gym ambience"), (3.2, "short riser 0.3 s")])
    E.scene("Setup: shot coming", 3.5, "THE SETUP", ("The shot goes up. His man is right behind him.",),
            [hl(0.3, "O4", 3.0)], [o(0.0, 3.5, "label_chip_white", "YOU", "", "X4"), o(0.6, 3.5, "label_chip_orange_ring", "HIS MAN", "", "O4")])
    E.scene("A · Watches the ball", 6.5, "A · WATCHES", ("He turns to watch the ball. His man runs right past him and takes the rebound.",),
            [ball(0.4, "O1", "jump_shot", None, 0.9, to=(88.8, 50)), mv(0.6, "X4", (84, 40), 0.6, "watch_ball"), mv(0.6, "O4", (86, 44), 0.8, "crash_glass"),
             ball(1.3, None, "rim_miss", "O4", 0.5), freeze_at(1.9, 4.6, "O4 has the rebound.")],
            [o(0.4, 1.3, "shot_arc_white", "", "", "O1->rim"), o(1.9, 6.5, "red_x_icon_and_ring", "THEIR BALL", "", "O4")],
            transition="rewind_effect", sfx=[(0.4, "shot release"), (1.3, "rim clang"), (1.9, "freeze click + short negative tone")])
    E.rewind(risk="Must end in the exact S2 state.")
    E.scene("B · Find, hit, hold", 7.5, "B · BOX OUT", ("Now he finds his man first, puts his back into him and holds him out. Then he goes and gets it.",),
            [ball(0.4, "O1", "jump_shot", None, 0.9, to=(88.8, 50)), mv(0.5, "X4", (79, 32.5), 0.3, "find_man"), act(0.8, "box_out_contact", "X4", 0.8, "Legal back contact."),
             mv(0.8, "O4", (77, 31), 0.4, "held_out"), mv(1.6, "X4", (83, 40), 0.4, "go_get_it"), ball(1.3, None, "rim_miss", "X4", 0.7), freeze_at(2.1, 5.4, "X4 secures the rebound.")],
            [o(0.4, 1.3, "shot_arc_white", "", "", "O1->rim"), o(0.8, 1.6, "contact_icon", "HOLD", "", "X4-O4"), o(2.1, 7.5, "label_chip_green_check", "OUR BALL", "", "X4")],
            transition="flash_to_freeze", sfx=[(0.4, "shot release"), (0.8, "body contact thud"), (1.3, "rim clang"), (2.1, "freeze click")])
    E.still("Why: the man before the ball", 6.0, "WHY", ("Height doesn't matter if he gets there first. Find, hit, hold, then the ball.",),
            of=5, at=1.2, ghosts=((3, 1.2), ["X4", "O4"]), events=[hl(0.2, "X4", 5.5)],
            overlays=[o(0.2, 6.0, "three_step_panel", "FIND · HIT · HOLD", "", "screen")],
            transition="dark_dissolve_0.4s", sfx=[(0.0, "freeze click + ambience ducks -12 dB")])
    E.rule(5.0, ("Find, hit, hold, then the ball. Your man or the ball?",), ("BOX OUT", ""),
           [("Find your man first", ""), ("Hold him, then go get it", "")], ("Do you find your man or chase the ball?", ""))
    return E
