"""EP048 · volleyball · Cover Your Hitter (2027-W05), multisport-en."""
from epkit import *

def build():
    E = Ep("EP048", "volleyball", "2027-W05", "2027-02-06",
      title=("Cover Your Hitter: Win the Blocked Ball",),
      brand="SPORT IQ · HITTER COVERAGE",
      hook=("The spike gets blocked. Point lost? Not if you're ready.",),
      cta=("When your hitter swings: do you watch or cover?",),
      objective=("When a teammate attacks, get low around the hitter to dig a ball blocked back",),
      problem="Teammates stand and watch the spike; the block sends it straight down on our side and nobody is there.",
      solution="As the set goes up, teammates close in around the hitter, low and facing the block, so a blocked ball can be dug and replayed.",
      takeaway="When your hitter swings, get low around her.",
      fmt="error / rewind / solution", category="team defense", difficulty="beginner", score=4.1,
      hypothesis="Team-effort lesson: does a 'point lost? not if you're ready' hook increase shares to team chats?",
      risk_notes="No point outcome shown; freeze on the dig.",
      key=["H", "MB", "BR", "BM"],
      research=[
        "Coaching Volleyball (fuente 1): en la cobertura del atacante, los jugadores deben estar detenidos, de frente a los bloqueadores y bajos, ofreciendo la mayor superficie posible.",
        "Grupo de entrenadores (fuente 2): la mejor cobertura es proactiva, ubicándose antes del golpe leyendo a la colocadora y al atacante.",
      ],
      sources=[("Coaching Volleyball — Hitter coverage strategy", "https://coachingvb.com/hitter-coverage-strategy/", "Coverage players stopped, facing the blockers, low."),
               ("Coaching Volleyball group — What players stay back when hitting? (post)", "https://www.facebook.com/groups/coachingvolleyball/posts/3727565224057742/", "Position before the hit by reading setter and hitter.")],
      assumptions=["Nuestro campo a la izquierda (x < 50). Sin equipos ni jugadores reales."],
      glossary=[("hitter coverage", "teammates surrounding the attacker to dig a blocked ball"), ("block", "front-row players jumping to stop the spike"), ("dig", "a low pass to save a hard-driven ball")],
      vo_notes_en=["S5 energetic."],
      handoff=["S3: compañeras de pie mirando; el bloqueo devuelve el balón al suelo de nuestro lado. Congelar justo antes de que toque el piso.",
               "S5: copa de cobertura alrededor de H (MB, BR, BM bajos, de frente al bloqueo); MB recibe el rebote del bloqueo y lo levanta. Congelar en la defensa."],
      qa=["Same set and spike in A and B", "S5: coverage players low and facing the block", "No point shown"],
      pub={"en": dict(titles=["Cover your hitter: win the blocked ball", "Spike blocked. Point lost? Not if you're ready"],
                      desc="When a teammate attacks and everyone just watches, a blocked ball drops on your side. As the set goes up, close in around the hitter, low and facing the block, and you can dig it and attack again.",
                      cover="BLOCKED? / *covered*", tags=["#volleyball", "#volleyballtips", "#volleyballdefense", "#volleyballcoach", "#sportsiq"])},
      social={"en": dict(ig="The spike gets blocked. Point lost? Not if you're ready. 🏐\n\n🔴 Everyone watches the spike → blocked ball drops on your side\n🟢 Close in around the hitter, low, facing the block → dig it and go again\n\nWhen your hitter swings, get low around her.",
                         tt="Spike blocked? 🏐 Cover your hitter.", yt="Cover your hitter: win the blocked ball 🏐",
                         pin="Tag the teammate who always covers you 👇")})
    p = E.p
    p("S", "PA", "Our setter", 47, 55); p("H", "PA", "Our outside hitter (ON THE ATTACK)", 46, 80); p("MB", "PA", "Our middle", 44, 60)
    p("BR", "PA", "Our back-right defender", 20, 75); p("BM", "PA", "Our middle-back defender", 18, 50); p("BL", "PA", "Our back-left defender", 20, 25)
    p("B1", "PB", "Opponent blocker", 52, 80); p("B2", "PB", "Opponent blocker", 52, 72)
    E.setup(holder="S", ball=(47, 55), cam_target=(40, 65), fov=54, cam_type="behind_endline_high", cam_desc="Behind and above our end line, ~3 m back, 6 m high, looking toward the net")
    E.scene("Hook: point lost?", 3.5, "LOST?", ("The spike gets blocked. Point lost? Not if you're ready.",),
            [hl(0.2, "H", 3.3)], [o(0.6, 3.5, "label_chip_question", "BLOCKED?", "", "H")], move="slow push-in 5%", sfx=[(0.0, "gym ambience"), (3.2, "short riser 0.3 s")])
    E.scene("Setup: the attack", 3.5, "THE SETUP", ("The set goes to your hitter. Two blockers are waiting.",),
            [hl(0.3, "H", 3.0)], [o(0.0, 3.5, "label_chip_white", "HITTER", "", "H"), o(0.6, 3.5, "label_chip_orange_ring", "BLOCK", "", "B1")])
    E.scene("A · Everyone watches", 6.5, "A · WATCHING", ("Everyone stands and watches. The block sends it straight down, and nobody is there.",),
            [ball(0.3, "S", "set", "H", 0.8), ball(1.1, "H", "spike", "B1", 0.15), ball(1.25, "B1", "deflection_ball", None, 0.6, to=(40, 78)),
             freeze_at(1.8, 4.7, "Ball about to hit our floor.")],
            [o(1.8, 6.5, "red_x_icon_and_ring", "NOBODY HOME", "", "(40,78)")],
            transition="rewind_effect", sfx=[(0.3, "set"), (1.1, "spike"), (1.25, "block smack"), (1.8, "freeze click + short negative tone")])
    E.rewind(risk="Must end in the exact S2 state.")
    E.scene("B · Cover", 7.5, "B · COVER", ("Now, as the set goes up, they close in, low, facing the block. The blocked ball is dug up.",),
            [ball(0.3, "S", "set", "H", 0.8), mv(0.4, "MB", (40, 76), 0.6, "cover_low"), mv(0.4, "BR", (36, 84), 0.6, "cover_low"), mv(0.4, "BM", (34, 70), 0.7, "cover_low"),
             ball(1.1, "H", "spike", "B1", 0.15), ball(1.25, "B1", "deflection_ball", "MB", 0.6), ball(1.9, "MB", "dig", None, 0.8, to=(44, 60)),
             freeze_at(2.0, 5.5, "MB digs it up.")],
            [o(0.4, 7.5, "cup_shape_green", "THE CUP", "", "H"), o(2.0, 7.5, "label_chip_green_check", "STILL ALIVE", "", "MB")],
            transition="flash_to_freeze", sfx=[(0.3, "set"), (1.1, "spike"), (1.25, "block smack"), (1.9, "dig"), (2.0, "freeze click")])
    E.still("Why: before the hit", 6.0, "WHY", ("Get there before the hit. After the block, it's too late to move.",),
            of=5, at=1.1, events=[hl(0.2, "MB", 5.5)], overlays=[o(0.2, 6.0, "cup_shape_green", "LOW · FACING THE BLOCK", "", "H")],
            transition="dark_dissolve_0.4s", sfx=[(0.0, "freeze click + ambience ducks -12 dB")])
    E.rule(5.0, ("When your hitter swings, get low around her. Watch or cover?",), ("HITTER COVERAGE", ""),
           [("Close in before the hit", ""), ("Low, facing the block", "")], ("When your hitter swings: do you watch or cover?", ""))
    return E
