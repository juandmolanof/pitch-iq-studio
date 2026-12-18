"""EP030 · tennis · Inside-Out Forehand (2027-W02), multisport-en."""
from epkit import *

def build():
    E = Ep("EP030", "tennis", "2027-W02", "2027-01-16",
      title=("Run Around It: The Inside-Out Forehand",),
      brand="SPORT IQ · INSIDE-OUT",
      hook=("Why do pros run all the way around their backhand?",),
      cta=("Do you run around your backhand?",),
      objective=("With time on a ball to your backhand side, run around it and hit an inside-out forehand into the opponent's backhand corner",),
      problem="A slow ball comes to the backhand side; the player hits a neutral backhand cross-court into the opponent's forehand and gives him the attack.",
      solution="He moves around the ball, hits a forehand inside-out to the opponent's backhand corner and keeps control of the rally.",
      takeaway="Time on the ball? Run around it and send your forehand to his backhand.",
      fmt="error / rewind / solution", category="singles patterns", difficulty="intermediate", score=4.2,
      hypothesis="'Why do pros...' hook: does a pro-pattern question beat a correction hook for tennis?",
      risk_notes="Only with time on the ball; the VO says running around leaves the forehand side open. No point outcome shown.",
      key=["PA", "PB"],
      research=[
        "Top Tennis Training (fuente 1): el drive invertido (inside-out) es cuando te mueves alrededor de tu revés para golpear de derecha cruzado hacia el revés de un diestro.",
        "Video 'Why is the inside out / in forehand so effective?' (fuente 2): los profesionales corren alrededor de su revés para usar más su derecha.",
        "Riesgo didáctico: correr alrededor deja abierta la zona de derecha; por eso el video dice 'si tienes tiempo'.",
      ],
      sources=[("Top Tennis Training — How to hit the perfect inside-out forehand", "https://www.top-tennis-training.com/how-to-hit-the-perfect-inside-out-forehand-in-tennis/", "Move around your backhand and hit the forehand cross-court into a right-hander's backhand."),
               ("YouTube — Why is the inside out / in forehand in tennis so effective?", "https://www.youtube.com/watch?v=ZMkiPrlJGKY", "Pros run around their backhand to maximise their forehand.")],
      assumptions=["Ambos jugadores diestros. Sin jugadores, marcas ni torneos reales."],
      glossary=[("inside-out forehand", "a forehand hit from the backhand side, cross-court"), ("run around", "moving so the ball is on your forehand side"), ("backhand corner", "the corner on the opponent's backhand side")],
      vo_notes_en=["S5: 'only when you have time' clearly."],
      handoff=["Ambos diestros: el revés de PB está en y alta (vista de A).",
               "S3: PA golpea de revés cruzado a la derecha de PB; PB ataca. Congelar.",
               "S5: PA se desplaza a la izquierda, golpea de derecha invertida a la esquina de revés de PB. Congelar con PB estirado de revés."],
      qa=["Same incoming ball in A and B", "PA's body clearly left of the ball in B", "No point outcome shown"],
      pub={"en": dict(titles=["Run around it: the inside-out forehand", "Why do pros run around their backhand?"],
                      desc="A slow ball to your backhand side: hit a neutral backhand cross-court and you feed his forehand. With time, run around it and send an inside-out forehand to his backhand corner. Only when you have time: it leaves your forehand side open.",
                      cover="WHY RUN AROUND? / *inside-out*", tags=["#tennis", "#tennistips", "#forehand", "#sportsiq", "#tenniscoach"])},
      social={"en": dict(ig="Why do pros run all the way around their backhand? 🎾\n\n🔴 Neutral backhand cross-court → into his forehand, he attacks\n🟢 Run around, inside-out forehand → into his backhand corner\n\nTime on the ball? Your forehand to his backhand.",
                         tt="Why run around the backhand? 🎾", yt="Run around it: the inside-out forehand 🎾",
                         pin="Do you run around your backhand? 👇")})
    p = E.p
    p("PA", "PA", "Our player (right-handed)", 10, 50); p("PB", "PB", "Opponent (right-handed)", 90, 50)
    E.setup(holder="PB", ball=(89.5, 50), cam_target=(50, 50), fov=50, cam_type="behind_baseline_high", cam_desc="Behind our baseline, ~6 m behind, 9 m high, looking toward +x")
    incoming = lambda: [ball(0.3, "PB", "groundstroke", None, 1.2, to=(14, 38))]
    E.scene("Hook: why run around?", 3.5, "WHY?", ("Why do pros run all the way around their backhand?",),
            [hl(0.2, "PA", 3.3)], [o(0.6, 3.5, "label_chip_question", "WHY?", "", "PA")], move="slow push-in 5%", sfx=[(0.0, "court ambience"), (3.2, "short riser 0.3 s")])
    E.scene("Setup: a slow ball", 3.5, "THE SETUP", ("A slow ball to your backhand side. You have time.",),
            [hl(0.3, "PA", 3.0)], [o(0.3, 3.5, "label_chip_white", "TIME", "", "PA")])
    E.scene("A · Backhand cross", 7.0, "A · BACKHAND", ("You hit a safe backhand cross-court. Straight into his forehand, and now he attacks.",),
            incoming() + [mv(0.4, "PA", (12, 42), 0.9, "set_up_backhand"), ball(1.5, "PA", "groundstroke", None, 1.0, to=(84, 30)),
                          mv(1.6, "PB", (86, 32), 0.8, "step_in_forehand"), freeze_at(2.6, 4.4, "PB set on his forehand.")],
            [o(1.5, 2.5, "shot_line_white", "", "", "PA->(84,30)"), o(2.6, 7.0, "red_x_icon_and_ring", "HIS FOREHAND", "", "PB")],
            transition="rewind_effect", sfx=[(0.3, "racquet hit"), (1.5, "racquet hit"), (2.6, "freeze click + short negative tone")])
    E.rewind(risk="Must end in the exact S2 state.")
    E.scene("B · Run around it", 7.5, "B · INSIDE-OUT", ("Now you run around it and hit your forehand inside-out, into his backhand corner. Only when you have time.",),
            incoming() + [mv(0.3, "PA", (12, 31), 1.0, "run_around"), ball(1.5, "PA", "groundstroke", None, 1.0, to=(84, 72)),
                          mv(1.6, "PB", (86, 68), 0.9, "stretch_backhand"), freeze_at(2.6, 4.9, "PB stretched on his backhand.")],
            [o(0.3, 1.3, "run_line_dashed_blue", "RUN AROUND", "", "PA path"), o(1.5, 2.5, "shot_line_white", "", "", "PA->(84,72)"), o(2.6, 7.5, "label_chip_green_check", "HIS BACKHAND", "", "PB")],
            transition="flash_to_freeze", sfx=[(0.3, "racquet hit"), (1.5, "racquet hit"), (2.6, "freeze click")])
    E.still("Why: your best shot to his weaker side", 6.0, "WHY", ("Your best shot to his weaker side. The price: your forehand side opens.",),
            of=5, at=1.5, events=[hl(0.2, "PA", 5.5)], overlays=[o(0.2, 6.0, "ground_zone_red_translucent", "OPEN", "", "polygon:(11,55)(30,55)(30,78)(11,78)")],
            transition="dark_dissolve_0.4s", sfx=[(0.0, "freeze click + ambience ducks -12 dB")])
    E.rule(5.0, ("Time on the ball? Forehand to his backhand. Do you run around it?",), ("INSIDE-OUT", ""),
           [("Only with time", ""), ("Forehand to his backhand", "")], ("Do you run around your backhand?", ""))
    return E
