"""EP030 · volleyball · Serve the Seam (2027-W02), multisport-en."""
from epkit import *

def build():
    E = Ep("EP030", "volleyball", "2027-W02", "2027-01-16",
      title=("Serve the Seam, Not the Passer",),
      brand="SPORT IQ · SERVE THE SEAM",
      hook=("Same serve, same speed. One gets a perfect pass. Why?",),
      cta=("Where do you aim your serve?",),
      objective=("Aim the serve at the seam between two passers instead of straight at a passer",),
      problem="The server aims straight at the best passer; she doesn't have to move and passes perfectly to the setter.",
      solution="Aim at the seam between two passers: both have to decide whose ball it is, and the pass often comes off target.",
      takeaway="Serve the seam: make two passers decide.",
      fmt="error / rewind / solution", category="serving strategy", difficulty="beginner", score=4.1,
      hypothesis="Aiming lesson: does a target-zone graphic on the opponent court raise saves from players?",
      risk_notes="Serving the seam doesn't guarantee a bad pass; the video shows one likely outcome and the VO says 'often'. No point shown.",
      key=["S", "L", "R2", "ST"],
      research=[
        "US Sports Camps (fuente 1): el área entre dos jugadores se llama 'seam'; sacar ahí obliga a los rivales a comunicarse y hace más difícil la recepción.",
        "The Art of Coaching Volleyball (fuente 2): apuntar a las costuras (seams) para que el saque sea más difícil de recibir.",
      ],
      sources=[("US Sports Camps — Volleyball tip: serving strategies", "https://www.ussportscamps.com/tips/volleyball/volleyball-tip-serving-strategies", "Serving the seam makes the opponents communicate."),
               ("The Art of Coaching Volleyball — Serving to the seams", "https://www.theartofcoachingvolleyball.com/serving-to-the-seams/", "Target the seams for tougher serves.")],
      assumptions=["Recepción rival de 3 jugadores; sin equipos ni jugadores reales."],
      glossary=[("seam", "the space between two passers"), ("serve receive", "passing the opponent's serve"), ("setter", "the player who sets the attack")],
      vo_notes_en=["S5: 'whose ball?' as a quick aside."],
      handoff=["Cámara detrás de nuestra línea de fondo; el campo rival al fondo con zonas de recepción.",
               "S3: saque directo a L, que recibe sin moverse y pasa perfecto a ST (zona verde de la colocadora).",
               "S5: mismo saque a la costura L-R2; ambos dudan; R2 recibe incómoda y el pase sale lejos de la red. Congelar sin punto."],
      qa=["Serve crosses the net in both branches", "S5: pass lands far from the setter", "No point shown"],
      pub={"en": dict(titles=["Serve the seam, not the passer", "Same serve, same speed: why one gets a perfect pass"],
                      desc="Serve straight at a passer and she doesn't even have to move. Aim at the seam between two passers instead: both have to decide whose ball it is, and the pass often comes off target.",
                      cover="NOT AT HER / *between them*", tags=["#volleyball", "#volleyballserve", "#volleyballtips", "#volleyballcoach", "#sportsiq"])},
      social={"en": dict(ig="Same serve, same speed. One gets a perfect pass. Why? 🏐\n\n🔴 Serve at the passer → she doesn't move → perfect pass\n🟢 Serve the seam between two passers → 'whose ball?' → off-target pass\n\nMake two passers decide.",
                         tt="Serve the seam 🏐 Make them decide.", yt="Serve the seam, not the passer 🏐",
                         pin="Servers: where do you aim first? 👇")})
    p = E.p
    p("S", "PA", "Our server", 5, 70); p("ST", "PB", "Opponent setter", 54, 62)
    p("R1", "PB", "Opponent passer (left)", 76, 25); p("L", "PB", "Opponent best passer (middle)", 77, 46); p("R2", "PB", "Opponent passer (right)", 76, 70)
    p("F1", "PA", "Our front-row player", 44, 30); p("F2", "PA", "Our front-row player", 44, 55)
    E.setup(holder="S", ball=(5.5, 70), cam_target=(55, 50), fov=52, cam_type="behind_endline_high", cam_desc="Behind and above our server, ~4 m back, 6 m high, looking across the net at the receiving team")
    E.scene("Hook: same serve", 3.5, "WHY?", ("Same serve, same speed. One gets a perfect pass.",),
            [hl(0.2, "S", 3.3)], [o(0.6, 3.5, "label_chip_question", "WHY?", "", "S")], move="slow push-in 5%", sfx=[(0.0, "gym ambience"), (3.2, "short riser 0.3 s")])
    E.scene("Setup: three passers", 3.5, "THE SETUP", ("Three passers. The best one is in the middle.",),
            [hl(0.3, "L", 3.0)], [o(0.0, 3.5, "label_chip_orange_ring", "BEST PASSER", "", "L"), o(0.6, 3.5, "seam_markers_white", "SEAMS", "", "L-R1, L-R2")])
    E.scene("A · At the passer", 6.5, "A · AT HER", ("You serve straight at her. She doesn't even move, and the pass is perfect.",),
            [ball(0.3, "S", "serve", "L", 1.2), ball(1.6, "L", "bump_pass", "ST", 0.9), freeze_at(2.6, 3.9, "Freeze: setter in perfect position.")],
            [o(0.3, 1.5, "serve_arc_white", "", "", "S->L"), o(2.6, 6.5, "red_x_icon_and_ring", "PERFECT PASS", "", "ST")],
            transition="rewind_effect", sfx=[(0.3, "serve hit"), (1.5, "forearm pass"), (2.6, "freeze click + short negative tone")])
    E.rewind(risk="Must end in the exact S2 state.")
    E.scene("B · The seam", 8.0, "B · THE SEAM", ("Now aim at the seam. Two passers have to decide whose ball it is, and the pass often goes off target.",),
            [mv(0.9, "L", (79, 55), 0.6, "hesitate"), mv(0.9, "R2", (79, 61), 0.6, "hesitate"), ball(0.3, "S", "serve", "R2", 1.2),
             ball(1.6, "R2", "bump_pass", None, 0.9, to=(66, 26)), mv(1.8, "ST", (60, 34), 0.8, "chase_pass"), freeze_at(2.6, 5.4, "Freeze: pass far from the net, setter chasing.")],
            [o(0.0, 8.0, "target_zone_green", "SEAM", "", "(80,58)"), o(0.9, 1.5, "speech_icon", "WHOSE?", "", "L, R2"),
             o(2.6, 8.0, "label_chip_green_check", "OFF TARGET", "", "ST")],
            transition="flash_to_freeze", sfx=[(0.3, "serve hit"), (1.5, "awkward forearm pass"), (2.6, "freeze click")])
    E.still("Why: two players, one decision", 6.0, "WHY", ("At the seam, two passers have to decide in a split second. That doubt costs the pass.",),
            of=5, at=1.2, events=[hl(0.2, "L", 5.5)], overlays=[o(0.2, 6.0, "split_arrows_orange", "WHOSE BALL?", "", "L, R2")],
            transition="dark_dissolve_0.4s", sfx=[(0.0, "freeze click + ambience ducks -12 dB")])
    E.rule(5.0, ("Serve the seam, make two passers decide. Where do you aim?",), ("SERVE THE SEAM", ""),
           [("Not at the passer", ""), ("Between two passers", "")], ("Where do you aim your serve?", ""))
    return E
