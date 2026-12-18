"""EP016 · american_football · Hot Route vs the Blitz (2026-W53), multisport-en."""
from epkit import *

def build():
    E = Ep("EP016", "american_football", "2026-W53", "2026-12-29",
      title=("The Blitz: Throw Where He Came From",),
      brand="SPORT IQ · HOT ROUTE",
      hook=("He blitzed. The quarterback held the ball. You know the rest.",),
      cta=("Quarterbacks: hold it or throw hot?",),
      objective=("Against a blitz, throw the hot route right away into the space the blitzer just left",),
      problem="A linebacker blitzes; the quarterback keeps looking deep and holds the ball, and the extra rusher is unblocked.",
      solution="The quarterback sees the blitz and throws at once to the quick route in the space the blitzer vacated.",
      takeaway="When he comes, throw where he came from.",
      fmt="error / rewind / solution", category="offense vs pressure", difficulty="beginner", score=4.3,
      hypothesis="Blitz/hot route is a high-interest NFL concept: does an AF topic outperform previous non-football sports, as Juan expects?",
      risk_notes="No sack or hit shown: freeze before contact. Generic teams, no logos.",
      key=["O1", "O10", "D6"],
      research=[
        "Buccaneers 'RED Chalk Talk' (fuente 1): cuando el quarterback anticipa un blitz, avisa a uno o más receptores; eso es una 'hot route'.",
        "Explicación de 'hot throw' (fuente 2): es la respuesta incorporada del quarterback cuando la defensa manda más jugadores de los que la ofensiva puede bloquear.",
        "Deducción didáctica: el linebacker que entra al blitz deja libre su zona; la ruta rápida va a ese espacio.",
      ],
      sources=[("Tampa Bay Buccaneers — RED Chalk Talk: Audible/Hot Route", "https://www.buccaneers.com/news/red-chalk-talk-audible-hot-route-16047899", "When the QB predicts a blitz he signals a receiver: a hot route."),
               ("Hot throw vs sight adjustment explained (QB coaching video)", "https://www.facebook.com/Wood7Walker/videos/whats-the-difference-between-a-hit-and-a-sight-adjustment-qs/1152033610761276/", "A hot throw is the built-in answer when the defense sends more rushers than can be blocked.")],
      assumptions=["11 contra 11 simplificado; quarterback en shotgun. Sin equipos, logos ni jugadores reales."],
      glossary=[("blitz", "sending an extra defender (here a linebacker) to rush the quarterback"), ("hot route", "a quick route the QB throws to right away against a blitz"), ("unblocked", "a rusher nobody is assigned to block")],
      vo_notes_en=["S1 deadpan, 'you know the rest' with a beat of silence after."],
      handoff=["Ventana de 50 yardas, LOS en x 30. D6 (linebacker que hace blitz) con anillo naranja; O10 con anillo azul.",
               "S3: O1 mira largo y retiene; D6 entra libre. Congelar antes del contacto (sin sack).",
               "S5: mismo snap y blitz; O1 lanza enseguida a O10 en el espacio que dejó D6. Congelar en la recepción."],
      qa=["Same snap and blitz in A and B", "No sack or hit shown", "Linemen behind the line before the pass"],
      pub={"en": dict(titles=["The blitz: throw where he came from", "He blitzed. The QB held the ball."],
                      desc="When a linebacker blitzes, the space he leaves is open for a moment. Hold the ball and the extra rusher arrives. Throw the hot route right away, into the space he just left.",
                      cover="BLITZ / *throw hot*", tags=["#americanfootball", "#nfl", "#footballiq", "#quarterback", "#sportsiq"])},
      social={"en": dict(ig="He blitzed. The quarterback held the ball. You know the rest. 🏈\n\n🔴 QB looks deep and holds it → the extra rusher is free\n🟢 QB throws hot right away → into the space the blitzer left\n\nWhen he comes, throw where he came from.",
                         tt="Blitz coming? 🏈 Throw hot.", yt="The blitz: throw where he came from 🏈",
                         pin="Quarterbacks: hold it or throw hot? 👇")})
    p = E.p
    p("O1", "O", "Quarterback (shotgun)", 20, 50); p("O2", "O", "Running back", 20, 56)
    for i, y in zip(range(3, 8), (42, 46, 50, 54, 58)): p(f"O{i}", "O", ["Left tackle", "Left guard", "Center", "Right guard", "Right tackle"][i-3], 29, y)
    p("O8", "O", "Wide receiver left", 30, 10); p("O9", "O", "Wide receiver right", 30, 90); p("O10", "O", "Slot right (HOT)", 29.5, 76); p("O11", "O", "Slot left", 29.5, 26)
    p("D1", "D", "Defensive end", 31.5, 40); p("D2", "D", "Defensive tackle", 31.5, 47); p("D3", "D", "Defensive tackle", 31.5, 53); p("D4", "D", "Defensive end", 31.5, 60)
    p("D5", "D", "Linebacker", 38, 46); p("D6", "D", "Linebacker (BLITZ)", 37, 66); p("D7", "D", "Cornerback left", 36, 10); p("D8", "D", "Cornerback right", 36, 90)
    p("D9", "D", "Safety", 52, 40); p("D10", "D", "Safety", 50, 76)
    E.setup(holder="O5", ball=(29.5, 50), cam_target=(30, 58), fov=54, cam_type="all22_high", cam_desc="All-22 style: high behind the offense, ~20 m up, tilted 55 deg; frame x 12-55, right side emphasised")
    E.scene("Hook: you know the rest", 3.5, "BLITZ", ("He blitzed. The quarterback held the ball. You know the rest.",),
            [hl(0.2, "D6", 3.3)], [o(0.6, 3.5, "label_chip_orange_ring", "BLITZ", "", "D6")], move="slow push-in 5%", sfx=[(0.0, "stadium ambience"), (3.2, "short riser 0.3 s")])
    E.scene("Setup: who's coming", 3.5, "THE SETUP", ("Five blockers, six rushers. Someone is free.",),
            [hl(0.3, "D6", 3.0)], [o(0.3, 3.5, "count_chip_white", "5 v 6", "", "screen")])
    E.scene("A · Holds it", 6.5, "A · HOLDS IT", ("He looks deep and holds the ball. The blitzer is free.",),
            [ball(0.2, "O5", "snap", "O1", 0.3), mv(0.5, "O1", (18, 50), 0.4, "drop"), mv(0.3, "D6", (22, 54), 1.2, "blitz"),
             mv(0.3, "O10", (36, 64), 0.8, "quick_slant"), mv(0.3, "O9", (50, 90), 1.2, "go_route"), hl(0.6, "O9", 1.0, "QB eyes on the deep route"),
             freeze_at(1.6, 4.9, "D6 unblocked, before contact.")],
            [o(0.3, 1.5, "arrow_orange", "", "", "D6 path"), o(1.6, 6.5, "red_x_icon_and_ring", "UNBLOCKED", "", "D6"), o(1.6, 6.5, "ground_zone_neutral", "EMPTY", "", "polygon:(33,58)(40,58)(40,70)(33,70)")],
            transition="rewind_effect", sfx=[(0.2, "snap"), (1.6, "freeze click + short negative tone")])
    E.rewind(risk="Must end in the exact S2 state.")
    E.scene("B · Throw hot", 7.0, "B · THROW HOT", ("Now he sees the blitz and throws right away, into the space the blitzer just left.",),
            [ball(0.2, "O5", "snap", "O1", 0.3), mv(0.5, "O1", (18, 50), 0.4, "drop"), mv(0.3, "D6", (22, 54), 1.2, "blitz"),
             mv(0.3, "O10", (36, 64), 0.8, "quick_slant"), mv(0.3, "O9", (50, 90), 1.2, "go_route"), ball(0.9, "O1", "throw", "O10", 0.5),
             freeze_at(1.5, 5.5, "O10 catches in the vacated space.")],
            [o(0.9, 1.4, "pass_line_solid_white", "", "", "O1->O10"), o(1.5, 7.0, "label_chip_green_check", "WHERE HE CAME FROM", "", "O10")],
            transition="flash_to_freeze", sfx=[(0.2, "snap"), (0.9, "throw"), (1.5, "freeze click")])
    E.still("Why: he left a space", 6.0, "WHY", ("A blitzer has to leave his spot to rush. That spot is your answer.",),
            of=5, at=0.5, events=[hl(0.2, "D6", 5.5)], overlays=[o(0.2, 6.0, "ground_zone_green_translucent", "HIS SPOT", "", "polygon:(33,58)(40,58)(40,72)(33,72)")],
            transition="dark_dissolve_0.4s", sfx=[(0.0, "freeze click + ambience ducks -12 dB")])
    E.rule(5.0, ("When he comes, throw where he came from. Hold it or throw hot?",), ("THROW HOT", ""),
           [("See the blitz early", ""), ("Throw where he left", "")], ("Quarterbacks: hold it or throw hot?", ""))
    return E
