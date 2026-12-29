"""EP028 · basketball · The Closeout (2027-W02), multisport-en."""
from epkit import *

def build():
    E = Ep("EP028", "basketball", "2027-W02", "2027-01-12",
      title=("The Closeout: Sprint, Then Chop",),
      brand="SPORT IQ · CLOSEOUT",
      hook=("He sprints out to stop the shot. And gets beaten anyway. Why?",),
      cta=("Do you fly at shooters or chop your feet?",),
      objective=("Close out on a shooter: sprint most of the way, then short choppy steps with a high hand to arrive balanced",),
      problem="The help defender sprints all the way out to the shooter; one pump fake and he flies past, and the shooter drives.",
      solution="Sprint the first part, then break down with short choppy steps and one hand high, arriving balanced: contest the shot and still guard the drive.",
      takeaway="Sprint, then chop your feet; arrive balanced with a high hand.",
      fmt="error / rewind / solution", category="defense / technique", difficulty="beginner", score=4.2,
      hypothesis="Pure technique in a tactics frame: does a footwork lesson perform as well as team concepts on SPORT IQ?",
      risk_notes="Show a clean closeout without contact; no foul, no shot result shown.",
      key=["X3", "O3"],
      research=[
        "Breakthrough Basketball (fuente 1): en el closeout hay que estar en posición defensiva, con pasos cortos y controlados; las manos arriba lo justo.",
        "WBCA, ejercicios de closeout (fuente 2): esprintar hacia el tirador, frenar y cerrar con la mano alta y pies rápidos.",
      ],
      sources=[("Breakthrough Basketball — Defensive close out fundamentals: 5 keys", "https://www.breakthroughbasketball.com/defense/keys-close-outs", "Defensive stance, short choppy steps, under control."),
               ("WBCA — Closeout drills (PDF)", "https://wbca.org/wp-content/uploads/2023/11/Closeout%20Drills%20(6%20Drills).pdf", "Sprint out, break down, close out with a high hand and fast feet.")],
      assumptions=["Media cancha 5 contra 5 genérica; sin equipos ni jugadores reales."],
      glossary=[("closeout", "running out to guard a player who just caught the ball"), ("pump fake", "faking a shot"), ("choppy steps", "short, quick steps to slow down")],
      vo_notes_en=["S5: rhythm in the voice: 'sprint... then chop, chop, chop'."],
      handoff=["S3: X3 llega a toda velocidad, salta con la finta de tiro de O3 y pasa de largo; O3 penetra por línea de fondo. Sin contacto.",
               "S5: X3 esprinta 2/3 del camino, luego pasos cortos con la mano alta; llega equilibrado a 1 m. O3 no tira ni penetra.",
               "Marca de pasos en el suelo: largos (azul claro) y cortos (verde) en S5."],
      qa=["S5: X3 arrives balanced ~1 m from O3", "No contact or foul", "No shot result shown"],
      pub={"en": dict(titles=["The closeout: sprint, then chop", "He sprints out to stop the shot... and gets beaten"],
                      desc="Flying at a shooter feels like effort, but one pump fake and you're gone. Sprint the first part, then short choppy steps with a high hand, and arrive balanced: you contest the shot and can still guard the drive.",
                      cover="DON'T FLY / *chop your feet*", tags=["#basketball", "#basketballdefense", "#hoops", "#basketballcoach", "#sportsiq"])},
      social={"en": dict(ig="He sprints out to stop the shot. And gets beaten anyway. Why? 🏀\n\n🔴 Sprint all the way → pump fake → he flies past\n🟢 Sprint, then short choppy steps, hand high → arrive balanced\n\nContest the shot AND guard the drive.",
                         tt="Don't fly at shooters 🏀 Sprint, then chop.", yt="The closeout: sprint, then chop 🏀",
                         pin="Coaches: what's your closeout cue? 👇")})
    p = E.p
    p("O1", "O", "Ball handler at the top", 55, 50); p("O3", "O", "Corner shooter", 90, 8); p("O2", "O", "Wing", 62, 85)
    p("O5", "O", "Big man on the block", 84, 62); p("X1", "X", "Guards O1", 60, 50); p("X3", "X", "Help defender (THE CLOSEOUT)", 80, 36)
    p("X2", "X", "Guards O2", 66, 80); p("X5", "X", "Guards O5", 86, 58)
    E.setup(holder="O1", ball=(55.5, 50), cam_target=(80, 30), fov=50, cam_type="overhead_tilted", cam_desc="Overhead tilted from the top of the key side, ~10 m high, framing the left corner and the lane")
    E.scene("Hook: beaten anyway", 3.5, "WHY?", ("He sprints out to stop the shot. And gets beaten anyway.",),
            [hl(0.2, "X3", 3.3)], [o(0.6, 3.5, "label_chip_question", "TOO FAST?", "", "X3")], move="slow push-in 5%", sfx=[(0.0, "gym ambience"), (3.2, "short riser 0.3 s")])
    E.scene("Setup: help, then shooter", 3.5, "THE SETUP", ("He's helping in the lane. His man waits in the corner.",),
            [hl(0.3, "X3", 3.0)], [o(0.0, 3.5, "label_chip_orange_ring", "HELP", "", "X3"), o(0.6, 3.5, "label_chip_white", "SHOOTER", "", "O3")])
    E.scene("A · Flies at him", 6.5, "A · FLIES", ("He sprints all the way. One pump fake, he flies past, and the shooter drives.",),
            [ball(0.2, "O1", "skip_pass", "O3", 0.6), mv(0.2, "X3", (89, 10), 0.8, "sprint_closeout"), act(0.9, "sell_fake", "O3", 0.3, "Pump fake."),
             mv(1.0, "X3", (93, 4), 0.4, "fly_by"), mv(1.3, "O3", (90, 30), 0.8, "baseline_drive"), freeze_at(2.2, 4.3, "Freeze with X3 out of the play.")],
            [o(0.2, 0.8, "pass_line_solid_white", "", "", "O1->O3"), o(2.2, 6.5, "red_x_icon_and_ring", "OUT OF THE PLAY", "", "X3")],
            transition="rewind_effect", sfx=[(0.2, "pass"), (1.0, "sneaker squeak"), (2.2, "freeze click + short negative tone")])
    E.rewind(risk="Must end in the exact S2 state.")
    E.scene("B · Sprint, then chop", 7.5, "B · CHOP", ("Now he sprints, then chops his feet with a high hand. He arrives balanced: no shot, no drive.",),
            [ball(0.2, "O1", "skip_pass", "O3", 0.6), mv(0.2, "X3", (86, 18), 0.5, "sprint"), mv(0.7, "X3", (87.5, 13), 0.6, "choppy_steps_high_hand"),
             act(1.3, "sell_fake", "O3", 0.3, "Pump fake: X3 stays down."), freeze_at(1.8, 5.7, "Freeze: X3 balanced ~1 m away, hand high.")],
            [o(0.2, 0.8, "pass_line_solid_white", "", "", "O1->O3"), o(0.7, 7.5, "footstep_marks_green", "CHOP", "", "X3 path"),
             o(1.8, 7.5, "label_chip_green_check", "BALANCED", "", "X3")],
            transition="flash_to_freeze", sfx=[(0.2, "pass"), (0.7, "quick squeaks"), (1.8, "freeze click")])
    E.still("Why: balanced beats fast", 6.0, "WHY", ("Arrive balanced and you can still contest the shot, and still slide with the drive.",),
            of=5, at=1.6, ghosts=((3, 1.2), ["X3"]), events=[hl(0.2, "X3", 5.5)],
            overlays=[o(0.2, 6.0, "two_arrow_icon_green", "SHOT + DRIVE COVERED", "", "X3")],
            transition="dark_dissolve_0.4s", sfx=[(0.0, "freeze click + ambience ducks -12 dB")])
    E.rule(5.0, ("Sprint, then chop. Do you fly at shooters or chop your feet?",), ("THE CLOSEOUT", ""),
           [("Sprint the first part", ""), ("Chop your feet, hand high", "")], ("Do you fly at shooters or chop your feet?", ""))
    return E
