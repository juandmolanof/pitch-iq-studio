"""EP042 · tennis (doubles) · Down the Middle (2027-W04), multisport-en."""
from epkit import *

def build():
    E = Ep("EP042", "tennis", "2027-W04", "2027-01-30",
      title=("Doubles: Down the Middle",),
      brand="SPORT IQ · DOUBLES",
      hook=("Two players, one ball. Who takes it?",),
      cta=("In doubles, who takes the middle ball?",),
      objective=("In doubles, hit down the middle between the two opponents: it takes away their angles and makes them decide who takes it",),
      problem="The player goes for the wide alley; the ball pulls the opponent wide and opens a sharp angle back.",
      solution="He hits down the middle between both opponents: no angle to play, and a moment of 'yours or mine?'.",
      takeaway="In doubles, the middle takes away the angle and asks them a question.",
      fmt="error / rewind / solution", category="doubles tactics", difficulty="beginner", score=4.15,
      hypothesis="First doubles episode: does club-doubles content (and padel-adjacent audiences) widen reach?",
      risk_notes="No point outcome shown; freeze on the hesitation.",
      key=["A1", "B1", "B2"],
      research=[
        "The Tennis Garage, 'Basic doubles strategies' (fuente 1): en dobles, pegarla fuerte por el medio, entre los dos rivales.",
        "Deducción didáctica: un golpe al medio no ofrece ángulo de vuelta y obliga a los dos rivales a decidir quién la toma.",
      ],
      sources=[("The Tennis Garage — Basic doubles strategies: take control of the net", "https://thetennisgarage.com/blogs/news/basic-doubles-strategies-take-control-of-the-net", "Drill it straight down the middle between the two opposing players.")],
      assumptions=["Dobles, un jugador al fondo y uno en la red en cada pareja. Sin jugadores, marcas ni torneos reales."],
      glossary=[("doubles", "two players per side"), ("alley", "the extra strip on each side used only in doubles"), ("down the middle", "between the two opponents")],
      vo_notes_en=["S1 playful; S6 calm."],
      handoff=["Cuatro jugadores: A1 y A2 en azul, B1 y B2 en naranja. Pasillos de dobles visibles.",
               "S3: A1 juega abierto al pasillo; B1 sale abierto y tiene un ángulo cruzado. Congelar.",
               "S5: A1 juega al medio; B1 y B2 se miran ('¿tuya o mía?'). Congelar en la duda."],
      qa=["Same rally start in A and B", "Ball clears the net", "No point outcome shown"],
      pub={"en": dict(titles=["Doubles: down the middle", "Two players, one ball. Who takes it?"],
                      desc="In doubles, a wide ball pulls your opponent out and gives him an angle. Down the middle, between both players, there's no angle and they have to decide who takes it.",
                      cover="WHO TAKES IT? / *down the middle*", tags=["#tennis", "#doubles", "#tennistips", "#sportsiq", "#tennisstrategy"])},
      social={"en": dict(ig="Two players, one ball. Who takes it? 🎾\n\n🔴 Wide into the alley → he gets pulled out and finds an angle\n🟢 Down the middle → no angle, and a 'yours or mine?'\n\nIn doubles, the middle asks them a question.",
                         tt="Two players, one ball 🎾 Down the middle.", yt="Doubles: down the middle 🎾",
                         pin="In doubles, who takes the middle ball? 👇")})
    p = E.p
    p("A1", "PA", "Our baseliner", 10, 40); p("A2", "PA", "Our net player", 38, 62)
    p("B1", "PB", "Opponent baseliner", 89, 64); p("B2", "PB", "Opponent net player", 62, 38)
    E.setup(holder="B1", ball=(88.5, 64), cam_target=(50, 50), fov=54, cam_type="behind_baseline_high", cam_desc="Behind our baseline, ~7 m behind, 10 m high; all four players and both alleys in frame")
    start = lambda: [ball(0.3, "B1", "groundstroke", None, 1.0, to=(14, 36)), mv(0.4, "A1", (12, 38), 0.6, "set_up")]
    E.scene("Hook: who takes it?", 3.5, "WHO?", ("Two players, one ball. Who takes it?",),
            [hl(0.2, "B1", 3.3), hl(0.2, "B2", 3.3)], [o(0.6, 3.5, "label_chip_question", "WHO?", "", "screen")], move="slow push-in 5%", sfx=[(0.0, "court ambience"), (3.2, "short riser 0.3 s")])
    E.scene("Setup: doubles", 3.5, "THE SETUP", ("Doubles. One back, one up, on each side.",),
            [hl(0.3, "A1", 3.0)], [o(0.3, 3.5, "label_chip_white", "1 UP · 1 BACK", "", "screen")])
    E.scene("A · Wide", 7.0, "A · WIDE", ("He goes for the alley. The ball pulls their player wide, and gives him a sharp angle back.",),
            start() + [ball(1.3, "A1", "groundstroke", None, 1.0, to=(84, 84)), mv(1.4, "B1", (86, 84), 0.9, "pulled_wide"),
                       freeze_at(2.4, 4.6, "B1 wide with a sharp angle open.")],
            [o(2.4, 7.0, "angle_wedge_red", "HIS ANGLE", "", "from (86,84)"), o(2.4, 7.0, "red_x_icon_and_ring", "ANGLE GIVEN", "", "B1")],
            transition="rewind_effect", sfx=[(0.3, "racquet hit"), (1.3, "racquet hit"), (2.4, "freeze click + short negative tone")])
    E.rewind(risk="Must end in the exact S2 state.")
    E.scene("B · Down the middle", 7.5, "B · THE MIDDLE", ("Now he hits it down the middle, between both. No angle, and a question: yours or mine?",),
            start() + [ball(1.3, "A1", "groundstroke", None, 1.0, to=(80, 50)), mv(1.4, "B1", (84, 55), 0.7, "hesitate"), mv(1.4, "B2", (66, 46), 0.7, "hesitate"),
                       freeze_at(2.3, 5.2, "B1 and B2 both hesitate.")],
            [o(1.3, 2.3, "shot_line_white", "", "", "A1->(80,50)"), o(2.3, 7.5, "label_chip_question", "YOURS OR MINE?", "", "(78,50)"), o(2.3, 7.5, "label_chip_green_check", "NO ANGLE", "", "A1")],
            transition="flash_to_freeze", sfx=[(0.3, "racquet hit"), (1.3, "racquet hit"), (2.3, "freeze click")])
    E.still("Why: the middle asks a question", 6.0, "WHY", ("From the middle there's no angle back. And two players have to decide in a split second.",),
            of=5, at=2.0, events=[hl(0.2, "B1", 5.5), hl(0.2, "B2", 5.5)], overlays=[o(0.2, 6.0, "ground_zone_green_translucent", "THE MIDDLE", "", "polygon:(66,42)(90,42)(90,58)(66,58)")],
            transition="dark_dissolve_0.4s", sfx=[(0.0, "freeze click + ambience ducks -12 dB")])
    E.rule(5.0, ("In doubles, go down the middle. Who takes that ball on your team?",), ("DOWN THE MIDDLE", ""),
           [("No angle for them", ""), ("Make them decide", "")], ("In doubles, who takes the middle ball?", ""))
    return E
