"""EP052 · basketball (full court) · Fill the Lanes (2027-W06), multisport-en."""
from epkit import *

def build():
    E = Ep("EP052", "basketball", "2027-W06", "2027-02-09", field="basketball_full",
      title=("Fast Break: Fill the Lanes",),
      brand="SPORT IQ · FAST BREAK",
      hook=("Three on two, and they still can't score. Why?",),
      cta=("On the break: do you run wide or follow the ball?",),
      objective=("On a fast break, wings sprint the wide lanes and the ball stays in the middle, so two defenders can't cover three",),
      problem="Everyone runs down the middle near the ball; two defenders can stop three players bunched together.",
      solution="The wings sprint wide in the side lanes and the ball handler stays in the middle; one defender must stop the ball and the other can't cover both wings.",
      takeaway="On the break, run wide: make two defenders guard three lanes.",
      fmt="error / rewind / solution", category="offense / transition", difficulty="beginner", score=4.15,
      hypothesis="Full-court view (new adapter): does a wider camera keep clarity on a phone?",
      risk_notes="Freeze on the catch before the layup; no score shown.",
      key=["O1", "O2", "O3", "X2"],
      research=[
        "Breakthrough Basketball, carriles de contraataque (fuente 1): sacar rápido, mirar adelante y llenar tu carril esprintando.",
        "Elite Hoops, contraataque de tres carriles (fuente 2): llenar un carril, correrlo abierto y no cortar al centro hasta la línea de tiros libres.",
      ],
      sources=[("Breakthrough Basketball — Fastbreak lanes", "https://www.breakthroughbasketball.com/playcreator/view.asp?ID=43&type=play", "Fill your lane, sprint."),
               ("Elite Hoops — Youth three-lane break", "https://elitehoopsapp.com/plays/transition/transition-youth-three-lane-break", "Fill a lane, run it wide, don't cut to the middle until the free-throw line.")],
      assumptions=["Cancha completa genérica (adaptador nuevo extendido desde EP004). Sin equipos ni jugadores reales."],
      glossary=[("fast break", "attacking quickly before the defense is set"), ("lanes", "the middle and the two side channels of the court"), ("3-on-2", "three attackers against two defenders")],
      vo_notes_en=["Energetic."],
      handoff=["Adaptador de cancha completa (x 0-100). Tres carriles dibujados en S2.",
               "S3: O2 y O3 corren cerca del balón; X1 y X2 frenan a los tres. Congelar.",
               "S5: O2 y O3 abren a las bandas; X1 frena el balón; X2 no cubre a ambos; pase a O3. Congelar en la recepción, sin bandeja."],
      qa=["Same start in A and B", "S5: X2 cannot cover both wings at the pass", "No score shown"],
      pub={"en": dict(titles=["Fast break: fill the lanes", "3 on 2 and they still can't score. Why?"],
                      desc="If everyone runs down the middle near the ball, two defenders can stop three. Sprint the wide lanes and keep the ball in the middle: one defender has to take the ball, and the other can't guard both wings.",
                      cover="3 v 2 / *and no score?*", tags=["#basketball", "#fastbreak", "#hoops", "#basketballcoach", "#sportsiq"])},
      social={"en": dict(ig="Three on two, and they still can't score. Why? 🏀\n\n🔴 Everyone runs in the middle → two defenders stop all three\n🟢 Wings sprint wide, ball in the middle → one defender for two wings\n\nOn the break, run wide.",
                         tt="3 v 2 and no score? 🏀 Fill the lanes.", yt="Fast break: fill the lanes 🏀",
                         pin="On the break: run wide or follow the ball? 👇")})
    p = E.p
    p("O1", "O", "Ball handler (middle lane)", 40, 50); p("O2", "O", "Wing (left lane)", 38, 40); p("O3", "O", "Wing (right lane)", 38, 60)
    p("X1", "X", "Defender (stops the ball)", 70, 45); p("X2", "X", "Defender (last back)", 78, 55)
    E.setup(holder="O1", ball=(40.5, 50), cam_target=(62, 50), fov=60, cam_type="overhead_tilted", cam_desc="High overhead tilted along the full court, ~14 m high, framing x 30-100")
    E.scene("Hook: 3 on 2", 3.5, "WHY?", ("Three on two, and they still can't score. Why?",),
            [hl(0.2, "O1", 3.3)], [o(0.6, 3.5, "count_chip_white", "3 v 2", "", "screen")], move="slow push-in 5%", sfx=[(0.0, "gym ambience"), (3.2, "short riser 0.3 s")])
    E.scene("Setup: three lanes", 3.5, "THE SETUP", ("Three lanes: left, middle, right.",),
            [hl(0.3, "O1", 3.0)], [o(0.0, 3.5, "three_lanes_white", "LEFT · MIDDLE · RIGHT", "", "court")])
    E.scene("A · All in the middle", 6.5, "A · BUNCHED", ("Everyone runs close to the ball. Two defenders can stop all three.",),
            [mv(0.0, "O1", (66, 50), 1.6, "dribble_push"), mv(0.0, "O2", (70, 44), 1.6, "run_near_ball"), mv(0.0, "O3", (70, 56), 1.6, "run_near_ball"),
             mv(0.2, "X1", (76, 47), 0.8, "stop_ball"), mv(0.2, "X2", (80, 53), 0.8, "stay_middle"), freeze_at(1.8, 4.7, "Three attackers in one lane.")],
            [o(1.8, 6.5, "ground_zone_red_translucent", "ONE LANE", "", "polygon:(64,40)(82,40)(82,60)(64,60)")],
            transition="rewind_effect", sfx=[(1.8, "freeze click + short negative tone")])
    E.rewind(risk="Must end in the exact S2 state.")
    E.scene("B · Fill the lanes", 7.5, "B · RUN WIDE", ("Now the wings sprint wide. One defender has to stop the ball, and the other can't guard both wings.",),
            [mv(0.0, "O1", (68, 50), 1.6, "dribble_push_middle"), mv(0.0, "O2", (78, 12), 1.6, "sprint_wide_lane"), mv(0.0, "O3", (78, 88), 1.6, "sprint_wide_lane"),
             mv(0.4, "X1", (74, 50), 1.0, "stop_ball"), mv(0.4, "X2", (84, 40), 1.0, "guess_left"), ball(1.7, "O1", "chest_pass", "O3", 0.5),
             freeze_at(2.3, 5.2, "O3 catches with a clear lane to the rim.")],
            [o(0.0, 7.5, "three_lanes_white", "", "", "court"), o(1.7, 2.2, "pass_line_solid_white", "", "", "O1->O3"), o(2.3, 7.5, "label_chip_green_check", "OPEN LANE", "", "O3")],
            transition="flash_to_freeze", sfx=[(1.7, "pass"), (2.3, "freeze click")])
    E.still("Why: two can't guard three lanes", 6.0, "WHY", ("Two defenders can't guard three lanes. Make them choose, and pass to the one they didn't.",),
            of=5, at=1.7, events=[hl(0.2, "X2", 5.5)], overlays=[o(0.2, 6.0, "split_arrows_orange", "LEFT OR RIGHT?", "", "X2")],
            transition="dark_dissolve_0.4s", sfx=[(0.0, "freeze click + ambience ducks -12 dB")])
    E.rule(5.0, ("On the break, run wide. Run wide or follow the ball?",), ("FILL THE LANES", ""),
           [("Wings sprint wide", ""), ("Ball stays in the middle", "")], ("On the break: do you run wide or follow the ball?", ""))
    return E
