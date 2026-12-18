"""EP022 · basketball (full court) · Transition Defense: Stop the Ball First (2027-W01), multisport-en."""
from epkit import *

def build():
    E = Ep("EP022", "basketball", "2027-W01", "2027-01-05", field="basketball_full",
      title=("Transition Defense: Stop the Ball First",),
      brand="SPORT IQ · GET BACK",
      hook=("Everyone found their man. Nobody stopped the ball.",),
      cta=("Getting back on defense: find your man or stop the ball?",),
      objective=("In transition defense, the first player back protects the rim and stops the ball; matching up comes after",),
      problem="After a miss, every defender runs to find his own man; nobody stops the ball handler and he goes straight to the rim.",
      solution="The first defender back sprints to the paint and steps up to stop the ball; the others match up behind him.",
      takeaway="In transition: rim first, ball second, your man third.",
      fmt="error / rewind / solution", category="defense / transition", difficulty="beginner", score=4.2,
      hypothesis="Basketball defensive priorities as a simple 'order' (1-2-3): does a numbered rule get saved?",
      risk_notes="Freeze before the layup; no score shown. Generic teams.",
      key=["X1", "O1"],
      research=[
        "BCoach, ejercicio de defensa en transición 'stop the ball' (fuente 1): los defensores priorizan el aro y detener el balón antes de emparejarse.",
        "Consejo de comunidad r/BasketballTips (fuente 2) sobre defensa en transición: la conversación gira en torno a frenar al que lleva el balón.",
        "La regla 'aro, balón, tu hombre' es una síntesis didáctica de esas prioridades.",
      ],
      sources=[("BCoach — Basketball defense drills (transition defense: stop the ball)", "https://basket.bcoach.app/en/basketball-defense-drills/", "Defenders prioritise the rim and stopping the ball."),
               ("r/BasketballTips — Transition defense", "https://www.reddit.com/r/BasketballTips/comments/1murrgq/transition_defense/", "Community discussion on stopping the ball in transition (community source).")],
      assumptions=["Cancha completa genérica (adaptador de EP052). Tres contra tres para claridad."],
      glossary=[("transition defense", "getting back on defense right after losing the ball"), ("stop the ball", "get in front of the ball handler to slow him down"), ("match up", "find the player you will guard")],
      vo_notes_en=["S6 as a count: 'rim, ball, man'."],
      handoff=["Cancha completa, ataque hacia +x. X1 con anillo naranja.",
               "S3: cada defensor corre hacia su hombre por fuera; O1 conduce al aro sin oposición. Congelar antes de la bandeja.",
               "S5: X1 corre a la pintura y sale a frenar a O1; X2 y X3 se emparejan. Congelar con O1 detenido."],
      qa=["Same start in A and B", "No score shown", "X1 reaches the paint before O1"],
      pub={"en": dict(titles=["Transition defense: stop the ball first", "Everyone found their man. Nobody stopped the ball."],
                      desc="After a miss, if every defender runs to find his own man, the ball handler goes straight to the rim. The first one back protects the paint and stops the ball; matching up comes after.",
                      cover="NOBODY ON THE BALL / *stop it first*", tags=["#basketball", "#defense", "#hoops", "#basketballcoach", "#sportsiq"])},
      social={"en": dict(ig="Everyone found their man. Nobody stopped the ball. 🏀\n\n🔴 Everyone runs to their own man → free lane to the rim\n🟢 First back sprints to the paint and stops the ball → others match up\n\nRim, ball, then your man.",
                         tt="Nobody stopped the ball? 🏀 Rim first.", yt="Transition defense: stop the ball first 🏀",
                         pin="Getting back: find your man or stop the ball? 👇")})
    p = E.p
    p("O1", "O", "Ball handler", 40, 50); p("O2", "O", "Wing (left)", 38, 22); p("O3", "O", "Wing (right)", 36, 80)
    p("X1", "X", "First defender back (YOU)", 60, 48); p("X2", "X", "Defender", 52, 30); p("X3", "X", "Defender (trailing)", 46, 68)
    E.setup(holder="O1", ball=(40.5, 50), cam_target=(66, 50), fov=60, cam_type="overhead_tilted", cam_desc="High overhead tilted along the full court, ~14 m high, framing x 30-100")
    wings = lambda: [mv(0.0, "O2", (78, 14), 1.8, "run_wide_lane"), mv(0.0, "O3", (76, 86), 1.8, "run_wide_lane")]
    E.scene("Hook: nobody on the ball", 3.5, "WHO?", ("Everyone found their man. Nobody stopped the ball.",),
            [hl(0.2, "O1", 3.3)], [o(0.6, 3.5, "label_chip_question", "WHO'S ON THE BALL?", "", "O1")], move="slow push-in 5%", sfx=[(0.0, "gym ambience"), (3.2, "short riser 0.3 s")])
    E.scene("Setup: they're running", 3.5, "THE SETUP", ("You just missed. They're running the other way.",),
            [hl(0.3, "X1", 3.0)], [o(0.3, 3.5, "arrow_blue", "PUSH", "", "O1")])
    E.scene("A · Find your man", 6.5, "A · YOUR MAN", ("Everyone runs to find his own man. The ball goes straight to the rim.",),
            wings() + [mv(0.0, "O1", (84, 50), 1.8, "dribble_to_rim"), mv(0.2, "X1", (74, 82), 1.4, "chase_own_man"), mv(0.2, "X2", (72, 18), 1.4, "chase_own_man"),
                       mv(0.3, "X3", (62, 60), 1.4, "trail"), freeze_at(1.9, 4.6, "O1 alone in the lane, before the layup.")],
            [o(1.9, 6.5, "ground_zone_red_translucent", "OPEN LANE", "", "polygon:(78,40)(94,40)(94,60)(78,60)"), o(1.9, 6.5, "red_x_icon_and_ring", "NOBODY ON THE BALL", "", "O1")],
            transition="rewind_effect", sfx=[(1.9, "freeze click + short negative tone")])
    E.rewind(risk="Must end in the exact S2 state.")
    E.scene("B · Stop the ball", 7.5, "B · STOP IT", ("Now the first one back sprints to the paint, then steps up to stop the ball. The others match up.",),
            wings() + [mv(0.0, "O1", (72, 50), 1.6, "dribble_push"), mv(0.0, "X1", (86, 50), 1.0, "sprint_to_paint"), mv(1.0, "X1", (78, 50), 0.6, "step_up_stop_ball"),
                       mv(0.2, "X2", (80, 20), 1.6, "match_up"), mv(0.3, "X3", (74, 80), 1.6, "match_up"), freeze_at(1.8, 5.7, "O1 stopped; everyone matched.")],
            [o(1.0, 7.5, "label_chip_green_check", "BALL STOPPED", "", "X1"), o(1.8, 7.5, "label_chip_white", "1 RIM · 2 BALL · 3 MAN", "", "screen")],
            transition="flash_to_freeze", sfx=[(1.8, "freeze click")])
    E.still("Why: the order", 6.0, "WHY", ("Your man can't score if the ball is already at the rim. Rim, ball, then your man.",),
            of=5, at=1.0, ghosts=((3, 1.0), ["X1"]), events=[hl(0.2, "X1", 5.5)], overlays=[o(0.2, 6.0, "label_chip_white", "RIM → BALL → MAN", "", "screen")],
            transition="dark_dissolve_0.4s", sfx=[(0.0, "freeze click + ambience ducks -12 dB")])
    E.rule(5.0, ("Rim first, ball second, your man third. Which do you do?",), ("GET BACK RIGHT", ""),
           [("Sprint to the paint", ""), ("Stop the ball, then match up", "")], ("Getting back on defense: find your man or stop the ball?", ""))
    return E
