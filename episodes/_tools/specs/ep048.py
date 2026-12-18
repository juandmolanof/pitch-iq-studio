"""EP048 · tennis · Lob the Net Rusher (2027-W05), multisport-en."""
from epkit import *

def build():
    E = Ep("EP048", "tennis", "2027-W05", "2027-02-06",
      title=("He Rushed the Net? Go Over Him",),
      brand="SPORT IQ · THE LOB",
      hook=("He's glued to the net. You keep hitting it at him. Why?",),
      cta=("Against a net rusher: pass or lob?",),
      objective=("When an opponent closes in tight on the net, lob over him deep instead of trying to pass through him",),
      problem="The opponent closes on the net; the player tries a hard drive at him and hands him an easy volley.",
      solution="He lifts the ball over him, deep; the net player has to turn and run back and loses the net.",
      takeaway="The closer he comes, the more space there is behind him.",
      fmt="error / rewind / solution", category="singles tactics", difficulty="beginner", score=4.1,
      hypothesis="Simple, satisfying shot (the lob) as a payoff: do 'go over him' visuals drive shares?",
      risk_notes="No point outcome; freeze as the opponent turns. No real players.",
      key=["PA", "PB"],
      research=[
        "BasePlay Tennis Academy (fuente 1): el globo es un golpe alto y en arco que pasa por encima del rival, típicamente cuando avanza o está cerca de la red, y cae profundo.",
        "Noah Rabbi, 'How to lob' (fuente 2): el globo es más efectivo en situaciones concretas, como cuando el rival sube a la red.",
      ],
      sources=[("BasePlay Tennis Academy — What is a lob in tennis?", "https://www.baseplaytennisacademy.com/posts/playing-the-lob", "A high arcing shot over an opponent moving forward or near the net, landing deep."),
               ("Noah Rabbi — How to lob in tennis", "https://noahrabbi.com/how-to-lob-in-tennis", "The lob is most effective when the opponent is rushing the net.")],
      assumptions=["Individuales. Sin jugadores, marcas ni torneos reales."],
      glossary=[("lob", "a high shot over the opponent's head"), ("net rusher", "a player who moves forward to volley at the net"), ("volley", "hitting the ball before it bounces")],
      vo_notes_en=["S5: 'over him' with lift in the voice."],
      handoff=["S3: PB cerca de la red; PA pega fuerte hacia él; PB prepara una volea fácil. Congelar.",
               "S5: mismo ataque; PA lanza un globo profundo; PB gira y corre hacia atrás. Congelar con PB de espaldas a la red.",
               "Zona verde 'detrás de él' en S5 y S6."],
      qa=["Same approach in A and B", "Lob clearly higher than reach", "No point outcome shown"],
      pub={"en": dict(titles=["He rushed the net? Go over him", "He's glued to the net. Why hit it at him?"],
                      desc="When your opponent closes in tight on the net, a hard drive at him is just an easy volley. Lift it over him, deep: he has to turn and run back.",
                      cover="AT THE NET? / *go over*", tags=["#tennis", "#tennistips", "#lob", "#sportsiq", "#tennisstrategy"])},
      social={"en": dict(ig="He's glued to the net. You keep hitting it at him. Why? 🎾\n\n🔴 Hard drive at him → easy volley\n🟢 Lob over him, deep → he turns and runs back\n\nThe closer he comes, the more space behind him.",
                         tt="Glued to the net? 🎾 Go over him.", yt="He rushed the net? Go over him 🎾",
                         pin="Against a net rusher: pass or lob? 👇")})
    p = E.p
    p("PA", "PA", "Our player", 10, 50); p("PB", "PB", "Opponent (rushes the net)", 72, 50)
    E.setup(holder="PB", ball=(71.5, 50), cam_target=(50, 50), fov=50, cam_type="behind_baseline_high", cam_desc="Behind our baseline, ~6 m behind, 9 m high, looking toward +x")
    approach = lambda: [ball(0.3, "PB", "approach_shot", None, 1.1, to=(16, 44)), mv(0.3, "PB", (58, 52), 1.0, "close_net"), mv(0.4, "PA", (12, 46), 0.8, "set_up")]
    E.scene("Hook: at him again", 3.5, "WHY?", ("He's glued to the net. You keep hitting it at him.",),
            [hl(0.2, "PB", 3.3)], [o(0.6, 3.5, "label_chip_question", "AT HIM?", "", "PB")], move="slow push-in 5%", sfx=[(0.0, "court ambience"), (3.2, "short riser 0.3 s")])
    E.scene("Setup: he's coming in", 3.5, "THE SETUP", ("He hits an approach and closes on the net.",),
            [hl(0.3, "PB", 3.0)], [o(0.3, 3.5, "arrow_orange", "CLOSING IN", "", "PB")])
    E.scene("A · Drive at him", 6.5, "A · AT HIM", ("You drive it hard, right at him. Easy volley.",),
            approach() + [ball(1.4, "PA", "passing_shot", "PB", 0.6), freeze_at(2.0, 4.5, "PB set for an easy volley.")],
            [o(1.4, 2.0, "shot_line_white", "", "", "PA->PB"), o(2.0, 6.5, "red_x_icon_and_ring", "EASY VOLLEY", "", "PB")],
            transition="rewind_effect", sfx=[(0.3, "racquet hit"), (1.4, "racquet hit"), (2.0, "freeze click + short negative tone")])
    E.rewind(risk="Must end in the exact S2 state.")
    E.scene("B · Over him", 7.5, "B · OVER HIM", ("Now you lift it over him, deep. He has to turn and run back.",),
            approach() + [ball(1.4, "PA", "lob", None, 1.6, to=(84, 54)), mv(1.6, "PB", (68, 53), 1.0, "turn_and_chase"),
                          freeze_at(2.6, 4.9, "PB turned, running back.")],
            [o(1.4, 3.0, "lob_arc_white", "", "", "PA->(84,54)"), o(1.4, 7.5, "ground_zone_green_translucent", "BEHIND HIM", "", "polygon:(66,30)(89,30)(89,70)(66,70)"),
             o(2.6, 7.5, "label_chip_green_check", "OFF THE NET", "", "PB")],
            transition="flash_to_freeze", sfx=[(0.3, "racquet hit"), (1.4, "racquet hit"), (2.6, "freeze click")])
    E.still("Why: the space behind", 6.0, "WHY", ("The closer he comes to the net, the more space he leaves behind him.",),
            of=5, at=1.4, events=[hl(0.2, "PB", 5.5)], overlays=[o(0.2, 6.0, "ground_zone_green_translucent", "HIS EMPTY COURT", "", "polygon:(66,30)(89,30)(89,70)(66,70)")],
            transition="dark_dissolve_0.4s", sfx=[(0.0, "freeze click + ambience ducks -12 dB")])
    E.rule(5.0, ("The closer he comes, the more space behind him. Pass or lob?",), ("GO OVER HIM", ""),
           [("He closes in tight", ""), ("Lift it over, deep", "")], ("Against a net rusher: pass or lob?", ""))
    return E
