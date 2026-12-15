"""EP034 · tennis · Approach Down the Line (2027-W03), multisport-en."""
from epkit import *

def build():
    E = Ep("EP034", "tennis", "2027-W03", "2027-01-19",
      title=("Approach Down the Line, Not Cross-Court",),
      brand="SPORT IQ · APPROACH SHOT",
      hook=("Good approach. Perfect position at the net. Still passed. Why?",),
      cta=("Where do you hit your approach?",),
      objective=("Hit the approach shot down the line and follow it, so the net position covers the passing shots",),
      problem="The player approaches cross-court and runs to the middle of the net; the opponent has a wide-open line for the passing shot.",
      solution="Approach down the line and follow the ball to the net, slightly to that side: the line is covered and the cross-court pass is a harder, longer shot.",
      takeaway="Approach down the line, and follow the ball to the net.",
      fmt="error / rewind / solution", category="singles tactics", difficulty="intermediate", score=4.1,
      hypothesis="Court geometry explainer: do passing-lane graphics make tennis tactics clear to casual players?",
      risk_notes="A general guideline, not an absolute rule (cross-court approaches exist). No point won or lost shown.",
      key=["PA", "PB"],
      research=[
        "Essential Tennis (fuente 1): si se aproxima cruzado, la posición correcta en la red queda lejos de donde te deja tu golpe; si se aproxima paralelo, la posición en la red está en el camino.",
        "Video 'How to approach the net: cross vs down the line' (fuente 2): comparación de direcciones de aproximación y posición en la red.",
        "En el video se muestran solo dos 'carriles' de passing shot (paralelo y cruzado) para mantener una sola idea.",
      ],
      sources=[("Essential Tennis — Approach shot strategy: cross court vs down the line (post)", "https://www.facebook.com/essentialtennis/posts/the-target-you-pick-on-an-approach-is-not-free-go-cross-court-and-the-correct-ne/1749963120507005/", "Cross-court approach leaves you far from the correct net position."),
               ("How to approach the net in tennis: cross vs down the line (video)", "https://www.youtube.com/watch?v=vZ5aWXoSStE", "Direction and targets of approach shots.")],
      assumptions=["Individuales en pista dura genérica. Sin jugadores, marcas ni torneos reales."],
      glossary=[("approach shot", "a shot hit before moving forward to the net"), ("passing shot", "a shot that goes past a player at the net"), ("down the line", "parallel to the sideline")],
      vo_notes_en=["S6: slow on 'follow the ball'."],
      handoff=["Carriles de passing shot dibujados desde PB: paralelo (rojo si abierto, verde si cubierto) y cruzado.",
               "S3: aproximación cruzada; PA corre al centro de la red; passing shot paralelo pasa lejos de PA. Congelar.",
               "S5: aproximación paralela; PA sigue la bola y se ubica algo hacia ese lado; el passing paralelo llega a su volea. Congelar sin punto."],
      qa=["Ball clears the net in every shot", "S5: PA's net position on the ball's side", "No point outcome shown"],
      pub={"en": dict(titles=["Approach down the line, not cross-court", "Perfect net position, still passed. Why?"],
                      desc="Approach cross-court and run to the middle of the net, and the line is wide open for the passing shot. Approach down the line and follow the ball: the line is covered and the cross-court pass is a harder shot.",
                      cover="STILL PASSED? / *go down the line*", tags=["#tennis", "#tennistips", "#tennisstrategy", "#sportsiq", "#tenniscoach"])},
      social={"en": dict(ig="Good approach. Perfect position at the net. Still passed. Why? 🎾\n\n🔴 Approach cross-court → run to the middle → the line is wide open\n🟢 Approach down the line → follow the ball → the line is covered\n\nApproach down the line, follow the ball.",
                         tt="Still passed at the net? 🎾 Approach down the line.", yt="Approach down the line, not cross-court 🎾",
                         pin="Where do you hit your approach? 👇")})
    p = E.p
    p("PA", "PA", "Our player (ON THE BALL, inside the court)", 30, 40); p("PB", "PB", "Opponent", 90, 55)
    E.setup(holder="PA", ball=(30.5, 40), cam_target=(55, 50), fov=50, cam_type="behind_baseline_high",
            cam_desc="Behind our player's baseline, ~6 m behind, 8 m high, looking toward +x across the net")
    E.scene("Hook: still passed", 3.5, "WHY?", ("Good approach. Perfect net position. Still passed.",),
            [hl(0.2, "PA", 3.3)], [o(0.6, 3.5, "label_chip_question", "WHY?", "", "PA")], move="slow push-in 5%", sfx=[(0.0, "court ambience"), (3.2, "short riser 0.3 s")])
    E.scene("Setup: short ball", 3.5, "THE SETUP", ("A short ball. You step in to approach the net.",),
            [hl(0.3, "PA", 3.0)], [o(0.0, 3.5, "label_chip_white", "APPROACH", "", "PA")])
    E.scene("A · Cross-court", 7.0, "A · CROSS", ("You go cross-court and run to the middle. The line is wide open for his pass.",),
            [ball(0.3, "PA", "approach_shot", "PB", 1.0), mv(0.3, "PB", (87, 72), 0.9, "move_to_ball"), mv(0.4, "PA", (43, 50), 1.0, "approach_to_net"),
             ball(1.4, "PB", "passing_shot", None, 0.8, to=(20, 76)), freeze_at(2.0, 5.0, "Ball past PA down the line.")],
            [o(0.3, 1.3, "shot_line_white", "", "", "PA->PB"), o(1.4, 7.0, "lane_red", "OPEN LANE", "", "PB->(20,76)"), o(2.0, 7.0, "red_x_icon_and_ring", "PASSED", "", "PA")],
            transition="rewind_effect", sfx=[(0.3, "racquet hit"), (1.4, "racquet hit"), (2.0, "freeze click + short negative tone")])
    E.rewind(risk="Must end in the exact S2 state.")
    E.scene("B · Down the line", 7.5, "B · DOWN THE LINE", ("Now you go down the line and follow the ball. His pass comes straight to your volley.",),
            [ball(0.3, "PA", "approach_shot", "PB", 1.0), mv(0.3, "PB", (88, 37), 0.9, "move_to_ball"), mv(0.4, "PA", (43, 42), 1.0, "follow_the_ball"),
             mv(1.5, "PA", (45, 38), 0.4, "cover_line"), ball(1.4, "PB", "passing_shot", "PA", 0.6), freeze_at(2.0, 5.5, "PA set to volley, no point shown.")],
            [o(0.3, 1.3, "shot_line_white", "", "", "PA->PB"), o(1.4, 7.5, "lane_green", "COVERED", "", "PB->PA"), o(2.0, 7.5, "label_chip_green_check", "IN THE WAY", "", "PA")],
            transition="flash_to_freeze", sfx=[(0.3, "racquet hit"), (1.4, "racquet hit"), (2.0, "freeze click")])
    E.still("Why: follow the ball", 6.0, "WHY", ("Follow your shot and you cover the line. The only pass left is the hard one.",),
            of=5, at=1.4, ghosts=((3, 1.4), ["PA"]), events=[hl(0.2, "PA", 5.5)],
            overlays=[o(0.2, 6.0, "lane_green", "LINE COVERED", "", "PB->(20,30)"), o(1.2, 6.0, "lane_orange_thin", "HARD ANGLE", "", "PB->(35,80)")],
            transition="dark_dissolve_0.4s", sfx=[(0.0, "freeze click + ambience ducks -12 dB")])
    E.rule(5.0, ("Down the line, follow the ball. Where do you hit your approach?",), ("THE APPROACH", ""),
           [("Approach down the line", ""), ("Follow the ball to the net", "")], ("Where do you hit your approach?", ""))
    return E
