"""EP011 · tennis · Why Cross-Court Buys Time (W52), multisport-en."""
from epkit import *

def build():
    E = Ep("EP011", "tennis", "2026-W52", "2026-12-24",
      title=("Tennis: Why Cross-Court Buys Time",),
      brand="SPORT IQ · CROSS-COURT",
      hook=("Pulled wide. Why is down the line the risky choice?",),
      cta=("When would you change direction?",),
      objective=("Under pressure from a wide ball, choose cross-court to gain margin and recovery time",),
      problem="Pulled wide, the player goes down the line: higher net, shorter court, and a long way back to cover the open court.",
      solution="Go cross-court: the net is lower in the middle, the diagonal is longer, and the recovery to the middle is shorter.",
      takeaway="Under pressure, cross-court buys time; change direction when you're in control.",
      fmt="comparison A/B", category="shot selection", difficulty="beginner", score=4.2,
      hypothesis="First tennis episode: does a geometry-based explanation (with real ITF measurements) hold retention?",
      risk_notes="Down the line is not 'wrong': it is a good shot from a balanced position. The lesson is about shots from a stretched position.",
      key=["PA", "PB"],
      illustrative=False,
      research=[
        "Reglas ITF (fuente 1): la red mide 0,914 m en el centro y 1,07 m en los postes / palos de individuales; la cancha de individuales mide 23,77 × 8,23 m.",
        "Geometría derivada de esas medidas: la diagonal de esquina a esquina mide unos 25,1 m frente a 23,77 m de la línea recta, y un golpe cruzado pasa por la parte más baja de la red. Un golpe paralelo pasa cerca del palo, donde la red es más alta.",
        "Talking Tennis (fuente 2) y la explicación de Essential Tennis sobre la recuperación (fuente 3) describen el cruzado como la base del peloteo y el cambio de dirección como una decisión para cuando se está en control.",
        "La recuperación: tras un cruzado, el jugador vuelve a un punto algo desplazado del centro; tras un paralelo desde muy abierto, debe cruzar toda la cancha para cubrir el ángulo. Se muestra con distancias ilustrativas en la animación, sin cifras en pantalla salvo las de la ITF.",
      ],
      sources=[("ITF — Rules of Tennis 2026 (Rule 1, The Court)", "https://www.world.tennis/media/7221/2026-rules-of-tennis-english.pdf", "Net 0.914 m at the centre, 1.07 m at the posts; singles court 23.77 x 8.23 m."),
               ("Talking Tennis — How to practice consistent cross-court rallying", "https://talkingtennis.net/blog-posts/how-to-practice-consistent-cross-court-rallying", "Cross-court as the base rally pattern."),
               ("Essential Tennis — Direction change and recovery (social post)", "https://www.facebook.com/essentialtennis/posts/change-direction-down-the-line-out-of-a-cross-court-rally-and-you-have-justcreat/1733875102115807/", "Recovery after changing direction down the line.")],
      assumptions=["Individuales, cancha dura. Los dos jugadores son genéricos (azul = nosotros, naranja = rival).", "Las únicas cifras en pantalla (0,914 m / 1,07 m) son medidas oficiales ITF, no estadísticas."],
      glossary=[("cross-court", "a shot hit diagonally into the opponent's opposite corner"), ("down the line", "a shot hit straight along the sideline"),
                ("recovery", "moving back to the best covering position after hitting"), ("change of direction", "switching from cross-court to down the line")],
      vo_notes_en=["Tennis words only: 'rally', 'cross-court', 'down the line', 'recover'. Calm, analytical."],
      handoff=["Cancha completa de tenis vista desde detrás de PA (adaptador nuevo, ver coordinate_system). Individuales: resaltar las líneas de individuales.",
               "Altura de la red: en S6 mostrar las dos cifras ITF (0.914 m centro / 1.07 m palo) sobre la red. Son datos reales, NO llevan la etiqueta ILLUSTRATIVE.",
               "Trayectorias de la pelota con arco (z) visible; congelar antes de que se juegue el punto.",
               "S3 y S5 parten del mismo estado (PA abierto en su derecha, x 8, y 82)."],
      qa=["S3 shot crosses the net near the singles stick; S5 shot crosses near the centre strap", "Recovery distance visibly longer in S3 than in S5", "Point outcome never shown"],
      pub={"en": dict(titles=["Tennis: why cross-court buys time", "Pulled wide? Don't go down the line (yet)"],
                      desc="Pulled wide on your forehand, you have two choices. Down the line crosses the higher part of the net, has less court and leaves you a long way back. Cross-court goes over the lowest part of the net, has more court and a shorter recovery.",
                      cover="PULLED WIDE? / *go cross-court*", tags=["#tennis", "#tennistips", "#tennisstrategy", "#tenniscoach", "#sportsiq"])},
      social={"en": dict(ig="Pulled wide. Why is down the line the risky choice? 🎾\n\n🔴 Down the line → higher net, shorter court, long way back to cover\n🟢 Cross-court → lower net, longer court, shorter recovery\n\nNet: 0.914 m at the centre, 1.07 m at the posts (ITF rules).",
                         tt="Pulled wide? Cross-court buys you time 🎾", yt="Tennis: why cross-court buys time 🎾",
                         pin="When do you change direction down the line? 👇")})
    p = E.p
    p("PA", "PA", "Player A (us): pulled wide on the forehand", 8, 82)
    p("PB", "PB", "Player B (opponent)", 90, 45)
    E.setup(holder=None, ball=(10, 84), cam_target=(50, 50), fov=58, cam_type="behind_baseline_high",
            cam_desc="High behind player A's baseline, ~8 m behind and 9 m up, looking toward +x; whole court in frame")
    E.scene("Hook: two choices from wide", 3.5, "RISKY CHOICE?", ("Pulled wide. Why is down the line the risky choice?",),
            [hl(0.2, "PA", 3.3, "Two ghost arrows from PA: down the line and cross-court.")],
            [o(0.2, 3.5, "ghost_arrow_dashed_white", "", "", "PA->(82,74)"), o(0.2, 3.5, "ghost_arrow_dashed_white", "", "", "PA->(84,26)"),
             o(0.8, 3.5, "label_chip_question", "WHICH WAY?", "", "PA")],
            move="slow push-in 5%", sfx=[(0.0, "outdoor court ambience"), (3.2, "short riser 0.3 s")])
    E.scene("Setup: stretched on the forehand", 4.0, "THE SETUP", ("Your player is stretched wide. Where should the ball go?",),
            [hl(0.3, "PA", 3.5, "Blue ring under PA, outside the singles sideline.")],
            [o(0.3, 4.0, "label_chip_white", "STRETCHED", "", "PA"), o(1.0, 4.0, "label_chip_orange_ring", "OPPONENT", "", "PB")])
    E.scene("A · Down the line", 7.5, "A · DOWN THE LINE",
            ("Down the line: over the higher part of the net, with less court. And now he has a long way back.",),
            [ball(0.2, "PA", "groundstroke", None, 1.1, to=(82, 74), notes="Forehand down the line from a stretched position; crosses the net near the singles stick."),
             mv(0.4, "PA", (10, 58), 1.6, "recovery_shuffle", "Long recovery across the baseline."),
             mv(0.3, "PB", (86, 72), 1.0, "move_to_ball", "PB reaches the ball comfortably."),
             act(1.3, "groundstroke_contact", "PB", 0.0, "PB swings: reply into the open court (to 16,25)."),
             freeze_at(1.6, 5.9, "Freeze as PB's reply leaves the racket toward the open court; PA still far from it. No point outcome.")],
            [o(0.2, 1.3, "ball_path_white_arc", "", "", "PA->(82,74)"), o(1.3, 7.5, "ghost_arrow_dashed_red", "OPEN COURT", "", "PB->(16,25)"),
             o(1.8, 7.5, "distance_bar_red", "LONG WAY BACK", "", "PA->(14,30)")],
            transition="rewind_effect", sfx=[(0.2, "racket hit"), (1.3, "racket hit"), (1.6, "freeze click + short negative tone")],
            risk="Do not show the ball bouncing past PA: freeze when PB hits.")
    E.rewind(vo=("Same ball.",), section="RESET", label=("SAME BALL", ""), risk="Must end in the exact S2 state.")
    E.scene("B · Cross-court", 7.5, "B · CROSS-COURT",
            ("Cross-court: over the lowest part of the net, with more court. And a much shorter way back.",),
            [ball(0.2, "PA", "groundstroke", None, 1.2, to=(84, 26), notes="Deep cross-court forehand; crosses the net near the centre."),
             mv(0.4, "PA", (10, 62), 1.0, "recovery_shuffle", "Short recovery to a spot slightly right of centre (bisecting PB's angles)."),
             mv(0.3, "PB", (88, 28), 1.1, "move_to_ball", "PB has to move wide himself."),
             freeze_at(1.6, 5.9, "Freeze with PA already set and PB still reaching the ball. No point outcome.")],
            [o(0.2, 1.4, "ball_path_white_arc", "", "", "PA->(84,26)"), o(1.4, 7.5, "distance_bar_green", "SHORT WAY BACK", "", "PA (8,82)->(10,62)"),
             o(1.6, 7.5, "label_chip_green_check", "BACK IN THE POINT", "", "PA")],
            transition="flash_to_freeze", sfx=[(0.2, "racket hit"), (1.6, "freeze click")])
    E.still("Why: lower net, longer court", 6.0, "WHY",
            ("Cross-court gives you a lower net, a longer court, and less ground to recover. That's time.",),
            of=5, at=1.0, events=[hl(0.2, "PA", 5.5, "Net heights labelled; diagonal vs straight length compared.")],
            overlays=[o(0.2, 6.0, "net_height_label", "0.914 m CENTRE", "", "net centre (50,50)"), o(0.6, 6.0, "net_height_label", "1.07 m AT THE POST", "", "net post (50,22.5)"),
                      o(1.4, 6.0, "length_compare_bars", "DIAGONAL LONGER", "", "court"), o(2.2, 6.0, "source_chip_small", "ITF Rules of Tennis", "", "screen")],
            transition="dark_dissolve_0.4s", sfx=[(0.0, "freeze click + ambience ducks -12 dB")],
            risk="The two net heights are official ITF figures; keep the source chip visible.")
    E.rule(5.0, ("Under pressure, go cross-court. When would you change direction?",), ("CROSS-COURT BUYS TIME", ""),
           [("Under pressure: cross-court", ""), ("In control: change direction", "")], ("When would you change direction?", ""))
    return E
