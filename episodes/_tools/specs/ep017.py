"""EP017 · tennis · Recover to the Bisector, Not the Centre (2026-W53), multisport-en."""
from epkit import *

def build():
    E = Ep("EP017", "tennis", "2026-W53", "2026-12-31",
      title=("Tennis: Stop Running Back to the Centre",),
      brand="SPORT IQ · RECOVERY",
      hook=("You ran back to the middle like your coach said. And still got passed.",),
      cta=("After a cross-court shot, where do you recover?",),
      objective=("After you hit, recover to the middle of your opponent's possible angles, not automatically to the centre mark",),
      problem="After a cross-court shot the player runs back to the centre mark; the opponent's down-the-line shot is now further away than it needs to be.",
      solution="He recovers to the bisector of the opponent's angles, a step short of the centre on the side he hit to, and both shots are within reach.",
      takeaway="Recover to the middle of his angles, not the middle of the court.",
      fmt="error / rewind / solution", category="singles positioning", difficulty="intermediate", score=4.2,
      hypothesis="'Your coach told you X' contrarian hook: does it drive comments from club players?",
      risk_notes="Geometry is illustrative; no point outcome or statistics shown.",
      key=["PA", "PB"],
      research=[
        "Video 'Singles positioning: how to bisect angles on the tennis court' (fuente 1): no recuperar siempre al centro de la pista; ubicarse en la bisectriz de los ángulos del rival.",
        "Guía 3D 'Recovery angle bisector' (fuente 2): trazar las dos líneas extremas desde donde golpea el rival; la posición de recuperación está sobre la bisectriz de ese ángulo.",
        "La posición exacta del video es ilustrativa (geometría simplificada).",
      ],
      sources=[("YouTube — Singles positioning: how to bisect angles on the tennis court", "https://www.youtube.com/watch?v=8vdXddmZxUE", "Stop always recovering to the middle; bisect the angles."),
               ("Instagram reel — Stop running to center! Recovery angle bisector", "https://www.instagram.com/reel/Dg1E6cTihRI/", "Your recovery spot sits on the bisector of the opponent's two extreme shots.")],
      assumptions=["Individuales, ambos diestros. Sin jugadores, marcas ni torneos reales."],
      glossary=[("recovery position", "where you move to after hitting, ready for the next ball"), ("bisector", "the line that splits the opponent's possible angles in half"), ("down the line", "a shot parallel to the sideline")],
      vo_notes_en=["S6: 'middle of his angles, not the middle of the court' slowly."],
      handoff=["Mostrar en S2, S5 y S6 las dos líneas extremas desde PB (paralela y cruzada) y la bisectriz en verde.",
               "S3: PA vuelve a la marca central (y 50); PB juega paralelo; PA llega estirado. Congelar.",
               "S5: PA se recupera a la bisectriz (y 42); mismo paralelo; PA llega cómodo. Congelar sin punto."],
      qa=["Same cross-court shot in A and B", "Ball clears the net", "No point outcome shown"],
      pub={"en": dict(titles=["Tennis: stop running back to the centre", "Back to the middle, and still passed. Why?"],
                      desc="After a cross-court shot, the centre mark is not always the right place to recover. Draw your opponent's two extreme shots and stand in the middle of that angle: a step short of the centre on the side you hit to.",
                      cover="BACK TO THE MIDDLE? / *not quite*", tags=["#tennis", "#tennistips", "#tennisstrategy", "#sportsiq", "#tenniscoach"])},
      social={"en": dict(ig="You ran back to the middle like your coach said. And still got passed. 🎾\n\n🔴 Recover to the centre mark → down the line is a stretch\n🟢 Recover to the middle of his angles → both shots in reach\n\nMiddle of his angles, not the middle of the court.",
                         tt="Back to the middle? 🎾 Not quite.", yt="Tennis: stop running back to the centre 🎾",
                         pin="After a cross-court shot, where do you recover? 👇")})
    p = E.p
    p("PA", "PA", "Our player", 10, 66); p("PB", "PB", "Opponent", 90, 50)
    E.setup(holder="PA", ball=(10.5, 66), cam_target=(50, 50), fov=50, cam_type="behind_baseline_high", cam_desc="Behind our baseline, ~6 m behind, 9 m high, looking toward +x")
    def rally(recover_to):
        return [ball(0.3, "PA", "groundstroke", None, 0.9, to=(86, 30)), mv(0.2, "PB", (88, 30), 1.0, "move_to_ball"),
                mv(0.5, "PA", recover_to, 0.9, "recover"), ball(1.3, "PB", "passing_shot", None, 0.9, to=(16, 25)), mv(1.5, "PA", (12, 28), 0.7, "chase")]
    E.scene("Hook: still passed", 3.5, "WHY?", ("You ran back to the middle. And still got passed.",),
            [hl(0.2, "PA", 3.3)], [o(0.6, 3.5, "label_chip_question", "THE MIDDLE?", "", "PA")], move="slow push-in 5%", sfx=[(0.0, "court ambience"), (3.2, "short riser 0.3 s")])
    E.scene("Setup: his two shots", 3.5, "THE SETUP", ("You hit cross-court. Now he has two shots: line or cross.",),
            [hl(0.3, "PB", 3.0)], [o(0.3, 3.5, "two_lines_white", "LINE · CROSS", "", "from (86,30)")])
    E.scene("A · Back to the centre", 7.0, "A · CENTRE", ("You run back to the centre mark. He goes down the line, and you're stretched.",),
            rally((10, 50)) + [freeze_at(2.2, 4.8, "PA stretched, ball passing.")],
            [o(0.5, 1.4, "target_zone_white", "CENTRE", "", "(10,50)"), o(2.2, 7.0, "red_x_icon_and_ring", "STRETCHED", "", "PA")],
            transition="rewind_effect", sfx=[(0.3, "racquet hit"), (1.3, "racquet hit"), (2.2, "freeze click + short negative tone")])
    E.rewind(risk="Must end in the exact S2 state.")
    E.scene("B · The bisector", 7.5, "B · BISECTOR", ("Now you stop a step short, in the middle of his angles. Same shot, and it's in reach.",),
            rally((10, 42)) + [freeze_at(2.2, 5.3, "PA balanced on the ball.")],
            [o(0.5, 7.5, "bisector_line_green", "MIDDLE OF HIS ANGLES", "", "from (86,30)"), o(2.2, 7.5, "label_chip_green_check", "IN REACH", "", "PA")],
            transition="flash_to_freeze", sfx=[(0.3, "racquet hit"), (1.3, "racquet hit"), (2.2, "freeze click")])
    E.still("Why: split his angle", 6.0, "WHY", ("Draw his line and his cross. Stand in the middle of those, not the middle of the court.",),
            of=5, at=1.4, ghosts=((3, 1.4), ["PA"]), events=[hl(0.2, "PA", 5.5)], overlays=[o(0.2, 6.0, "bisector_line_green", "HIS ANGLE, SPLIT", "", "from (86,30)")],
            transition="dark_dissolve_0.4s", sfx=[(0.0, "freeze click + ambience ducks -12 dB")])
    E.rule(5.0, ("Middle of his angles, not the middle of the court. Where do you recover?",), ("RECOVER SMART", ""),
           [("Draw his two shots", ""), ("Split the angle", "")], ("After a cross-court shot, where do you recover?", ""))
    return E
