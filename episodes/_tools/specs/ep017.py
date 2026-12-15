"""EP017 · volleyball · Defend the Hole the Block Leaves (W53), multisport-en."""
from epkit import *

def build():
    E = Ep("EP017", "volleyball", "2026-W53", "2026-12-31",
      title=("Volleyball: Defend the Hole the Block Leaves",),
      brand="SPORT IQ · READ THE BLOCK",
      hook=("Great block. So why does the ball still land?",),
      cta=("Where would you stand here?",),
      objective=("Back-row defenders position into the area the block does not cover",),
      problem="The block takes the line, but the back-row defender also stands in the line, behind the block, so the angle is empty.",
      solution="Read the block: if it takes the line, move into the angle (and vice versa). Defend the hole the block leaves.",
      takeaway="Don't defend where your block already is: defend the hole it leaves.",
      fmt="error / rewind / solution", category="team defense", difficulty="beginner", score=4.1,
      hypothesis="First volleyball episode: does an over-the-shoulder camera from behind our end line read well on mobile?",
      risk_notes="Simplified: one hitter, two blockers, three back-row defenders. Real systems vary (rotational, perimeter). Never show the point outcome.",
      key=["H", "RB", "MB", "BR"],
      research=[
        "USA Volleyball (fuente 1): la posición de la defensa depende del pase, del armado y de la formación del bloqueo (línea o ángulo). Los bloqueadores deben comunicar si toman línea o ángulo para que la defensa de atrás se ubique y espere los huecos.",
        "La misma fuente señala que la mayoría de los ataques van en ángulo por ser el golpe más fácil, y que la aproximación del atacante (ángulo de entrada, hombros) da pistas de la dirección.",
        "La lección se simplifica a una regla: no defender donde ya está el bloqueo, sino el hueco que deja. Es una simplificación didáctica de sistemas defensivos reales.",
      ],
      sources=[("USA Volleyball — So you want to be a great defender? Learn to read the hitter", "https://usavolleyball.org/resource/so-you-want-to-be-a-great-defender-learn-to-read-the-hitter/", "Blockers communicate line/angle so the defense positions for the holes; most attacks go angle.")],
      assumptions=["Cancha de interior 18 × 9 m vista desde detrás de nuestra línea de fondo.", "Sin equipos, ligas ni jugadores reales."],
      glossary=[("line", "attack straight down the sideline"), ("angle", "attack cross-court"), ("block shadow", "the area behind the block that the block already protects"), ("dig", "a defensive pass of an attacked ball")],
      vo_notes_en=["Volleyball words only: block, line, angle, dig, hitter."],
      handoff=["Cancha de vóley (adaptador nuevo). Nuestro equipo (azul) defiende el lado x < 50; red en x 50.",
               "Dibujar la sombra del bloqueo (zona gris translúcida detrás de RB y MB, hacia la línea).",
               "S3: BR se queda dentro de la sombra; el balón va al ángulo vacío. S5: BR sale de la sombra al ángulo y el balón le llega.",
               "Congelar antes del contacto/caída del balón. Sin puntos."],
      qa=["Block shadow drawn consistently in S3, S5 and S6", "BR inside the shadow in S3, outside (in the angle) in S5", "Point outcome never shown"],
      pub={"en": dict(titles=["Volleyball: defend the hole the block leaves", "Great block... so why does the ball still land?"],
                      desc="The block takes the line. If the back-row defender also stands in the line, the angle is empty. Read your block: if it takes the line, defend the angle. Don't defend where your block already is.",
                      cover="GREAT BLOCK... / *wrong spot*", tags=["#volleyball", "#volleyballtips", "#volleyballcoach", "#volleyballdefense", "#sportsiq"])},
      social={"en": dict(ig="Great block. So why does the ball still land? 🏐\n\n🔴 Block takes the line and the defender stands in the line too → empty angle\n🟢 Block takes the line → defender moves into the angle\n\nDefend the hole the block leaves.",
                         tt="Don't defend where your block already is 🏐", yt="Volleyball: defend the hole the block leaves 🏐",
                         pin="Liberos and defenders: do your blockers tell you line or angle? 👇")})
    p = E.p
    p("H", "PB", "Opponent outside hitter", 56, 82); p("S", "PB", "Opponent setter (ON THE BALL)", 53, 58)
    p("RB", "PA", "Our right-side blocker (takes line)", 48, 79); p("MB", "PA", "Our middle blocker", 48, 70)
    p("BR", "PA", "Our back-right defender (THE KEY DEFENDER)", 18, 78); p("BM", "PA", "Our middle-back defender", 14, 50)
    p("BL", "PA", "Our back-left defender", 18, 22); p("LF", "PA", "Our left-front player", 42, 26)
    E.setup(holder="S", ball=(53, 58), cam_target=(40, 55), fov=56, cam_type="behind_endline_high",
            cam_desc="High behind OUR end line, ~5 m behind and 7 m up, looking over the net toward +x; whole court")
    play = lambda: [ball(0.2, "S", "set", "H", 1.0, notes="High set to the outside hitter."),
                    act(1.1, "block_jump", "RB", 0.4, "RB and MB jump; hands seal the LINE."), act(1.1, "block_jump", "MB", 0.4, "")]
    E.scene("Hook: great block, ball lands", 3.5, "WHY?", ("Great block. So why does the ball still land?",),
            [hl(0.2, "RB", 3.3)], [o(0.6, 3.5, "label_chip_question", "WHY?", "", "BR")], move="slow push-in 5%",
            sfx=[(0.0, "gym ambience"), (3.2, "short riser 0.3 s")])
    E.scene("Setup: the block takes the line", 4.0, "THE SETUP", ("The ball is set outside. Your block takes the line.",),
            [hl(0.3, "RB", 3.5)], [o(0.0, 4.0, "label_chip_white", "BLOCK", "", "RB"), o(0.8, 4.0, "block_shadow_grey", "LINE TAKEN", "", "behind RB toward line"),
             o(1.4, 4.0, "label_chip_white", "DEFENDER", "", "BR")])
    E.scene("A · Defender hides behind the block", 6.5, "A · IN THE SHADOW",
            ("But the defender also stands in the line, behind his own block. The angle is empty.",),
            play() + [ball(1.4, "H", "spike", None, 0.5, to=(22, 58), notes="Hard cross-court (angle) attack into the empty zone."), freeze_at(1.85, 4.65, "Freeze just before the ball lands. No point shown.")],
            [o(0.0, 6.5, "block_shadow_grey", "", "", "behind RB"), o(1.4, 1.9, "ball_path_white", "", "", "H->(22,58)"),
             o(1.85, 6.5, "red_x_icon_and_ring", "EMPTY ANGLE", "", "(22,58)")],
            transition="rewind_effect", sfx=[(1.4, "spike contact"), (1.85, "freeze click + short negative tone")])
    E.rewind(vo=("Same set.",), section="RESET", label=("SAME SET", ""), risk="Must end in the exact S2 state.")
    E.scene("B · Defender reads the block", 8.0, "B · READ IT",
            ("Now the defender reads his block. Line is taken, so he moves into the angle. And the ball comes to him.",),
            play() + [mv(0.4, "BR", (21, 60), 1.0, "shift_to_angle", "BR leaves the block shadow and sets in the angle seam."),
                      ball(1.4, "H", "spike", "BR", 0.5, notes="Same angle attack, now straight at BR."), freeze_at(1.9, 6.1, "Freeze on the dig platform contact. No point shown.")],
            [o(0.0, 8.0, "block_shadow_grey", "", "", "behind RB"), o(0.4, 8.0, "move_arrow_green", "", "", "BR -> angle"),
             o(1.9, 8.0, "label_chip_green_check", "IN THE HOLE", "", "BR")],
            transition="flash_to_freeze", sfx=[(1.4, "spike contact"), (1.9, "freeze click")])
    E.still("Why: the block already covers the line", 6.0, "WHY",
            ("Your block already covers the line. Your job is the hole it leaves.",),
            of=5, at=1.4, events=[hl(0.2, "BR", 5.5)], ghosts=((3, 1.4), ["BR"]),
            overlays=[o(0.2, 6.0, "block_shadow_grey", "BLOCK'S JOB", "", "behind RB"), o(1.2, 6.0, "ground_zone_green_translucent", "YOUR JOB", "", "polygon:(14,50)(30,50)(30,66)(14,66)")],
            transition="dark_dissolve_0.4s", sfx=[(0.0, "freeze click + ambience ducks -12 dB")])
    E.rule(5.0, ("Defend the hole the block leaves. Where would you stand here?",), ("READ THE BLOCK", ""),
           [("Block takes line → dig angle", ""), ("Block takes angle → dig line", "")], ("Where would you stand here?", ""))
    return E
