"""EP030 · basketball · Attack the Closeout (2027-W02), multisport-en. Replaces the tennis inside-out forehand (Juan, 2026-12-27: only American football and basketball for two weeks). Offensive answer to EP028 (the closeout)."""
from epkit import *

def build():
    E = Ep("EP030", "basketball", "2027-W02", "2027-01-16",
      title=("Attack the Closeout: Read It Before the Catch",),
      brand="SPORT IQ · CLOSEOUT",
      hook=("You catch it wide open. Two seconds later, you're not.",),
      cta=("Do you catch and hold, or attack?",),
      objective=("Read the closeout before the catch: short closeout, be ready to shoot; hard closeout, attack on the catch",),
      problem="The shooter catches and holds the ball; the defender closes out without consequence and the advantage is gone.",
      solution="Scan before the catch. If the defender closes out short, shoot; if he flies at you, drive past him on the catch.",
      takeaway="You're most open on the catch: short closeout, shoot; hard closeout, drive.",
      fmt="error / rewind / solution", category="offense / 1v1", difficulty="beginner", score=4.3,
      hypothesis="Offensive 1v1 on SPORT IQ (growth test) and a direct pair with Tuesday's EP028 closeout: does the attack side get more shares?",
      risk_notes="Billy Donovan's view is reported by Breakthrough Basketball, not quoted from a primary source; the video does not name him. No shot result or foul shown.",
      key=["O3", "X3"],
      research=[
        "Breakthrough Basketball, Attacking Closeouts (fuente 1): el jugador suele estar más libre justo al recibir; si agarra y se queda con el balón, deja que el defensor cierre sin consecuencia. Si mira antes de recibir: closeout corto, listo para tirar; closeout fuerte, listo para atacar al recibir. (El artículo cuenta que Billy Donovan pondría esta habilidad como prioridad n.º 1 en juveniles; no se usa en el video.)",
        "Breakthrough Basketball, drill 1v1 fill cut (fuente 2): si el defensor cierra fuerte, atacar el aro; si no está en rango, finta de tiro para acercarlo y luego atacar.",
      ],
      sources=[("Breakthrough Basketball — Attacking Closeouts", "https://www.breakthroughbasketball.com/coaching/youth-attack-closeouts", "Most open on the catch; closing out short → shoot; closing out hard → attack on the catch."),
               ("Breakthrough Basketball — 1v1 fill cut drill", "https://www.breakthroughbasketball.com/drills/1v1-fill-cut", "If the defender is closing out hard, attack the rim.")],
      assumptions=["Media cancha 5 contra 5 genérica; mismo punto de partida que EP028 visto desde el ataque. Sin equipos ni jugadores reales."],
      glossary=[("closeout", "a defender running out to a player who just caught the ball"), ("catch and hold", "catching and keeping the ball without a quick decision"), ("drive", "dribbling hard toward the rim")],
      vo_notes_en=["S6: two short beats: 'Short closeout? Shoot. Hard closeout? Drive.'"],
      handoff=["Mismo punto de partida que EP028 (O3 en la esquina, X3 ayudando). Etiqueta 'YOU' sobre O3.",
               "S3: O3 recibe y se queda con el balón; X3 cierra tranquilo y queda bien plantado. S5: O3 mira antes de recibir; X3 llega volando; O3 penetra por línea de fondo al recibir. Congelar antes de cualquier tiro o contacto."],
      qa=["S5: O3 scans before the catch", "S5: drive starts on the catch, X3 past O3", "No shot result, contact or foul shown"],
      pub={"en": dict(titles=["Attack the closeout: read it before the catch", "You're most open on the catch"],
                      desc="You're most open the moment you catch it. Catch and hold, and the defender closes out for free. Read him before the catch: short closeout, shoot; hard closeout, drive past him.",
                      cover="WIDE OPEN? / *not for long*", tags=["#basketball", "#hoops", "#basketballtips", "#basketballcoach", "#sportsiq"])},
      social={"en": dict(ig="You catch it wide open. Two seconds later, you're not. 🏀\n\n🔴 Catch and hold → he closes out for free\n🟢 Read him before the catch → he flies at you → drive on the catch\n\nShort closeout? Shoot. Hard closeout? Drive.",
                         tt="Wide open? Not for long 🏀 Attack the closeout.", yt="Attack the closeout: read it before the catch 🏀",
                         pin="Shooters: what do you do when he flies at you? 👇")})
    p = E.p
    p("O1", "O", "Ball handler at the top", 55, 50); p("O3", "O", "YOU (corner)", 90, 8); p("O2", "O", "Wing", 62, 85)
    p("O5", "O", "Big man on the block", 84, 62); p("X1", "X", "Guards O1", 60, 50); p("X3", "X", "Help defender (CLOSES OUT)", 80, 36)
    p("X2", "X", "Guards O2", 66, 80); p("X5", "X", "Guards O5", 86, 58)
    E.setup(holder="O1", ball=(55.5, 50), cam_target=(84, 22), fov=50, cam_type="overhead_tilted", cam_desc="Overhead tilted from the top of the key side, ~10 m high, framing the left corner and baseline")
    E.scene("Hook: open, then not", 3.5, "WHY?", ("You catch it wide open. Two seconds later, you're not.",),
            [hl(0.2, "O3", 3.3)], [o(0.0, 3.5, "player_tag_you", "YOU", "", "O3"), o(0.6, 3.5, "label_chip_question", "WIDE OPEN?", "", "O3")],
            move="slow push-in 5%", sfx=[(0.0, "gym ambience"), (3.2, "short riser 0.3 s")])
    E.scene("Setup: he has to run", 3.5, "THE SETUP", ("The help defender has to run out to you.",),
            [hl(0.3, "X3", 3.0)], [o(0.0, 3.5, "player_tag_you", "YOU", "", "O3"), o(0.6, 3.5, "distance_bar_neutral", "", "", "X3->O3")])
    E.scene("A · Catch and hold", 6.5, "A · HOLD", ("You catch and hold. He closes out, no problem.",),
            [ball(0.2, "O1", "skip_pass", "O3", 0.6), act(0.8, "catch_and_hold", "O3", 1.0, "Ball held at the chest, no decision."),
             mv(0.2, "X3", (87.5, 13), 1.4, "controlled_closeout"), freeze_at(1.8, 4.7, "Freeze: X3 set in front of O3.")],
            [o(0.0, 6.5, "player_tag_you", "YOU", "", "O3"), o(0.2, 0.8, "pass_line_solid_white", "", "", "O1->O3"), o(1.8, 6.5, "red_x_icon_and_ring", "ADVANTAGE GONE", "", "O3")],
            transition="rewind_effect", sfx=[(0.2, "pass"), (1.8, "freeze click + short negative tone")])
    E.rewind(risk="Must end in the exact S2 state.")
    E.scene("B · Read it, then drive", 7.5, "B · ATTACK", ("Now you read him before the catch. He's flying at you, so you drive on the catch.",),
            [act(0.0, "scan_head_turn", "O3", 0.4, "Reads X3 before the ball arrives."), ball(0.2, "O1", "skip_pass", "O3", 0.6),
             mv(0.2, "X3", (88, 11), 0.6, "hard_closeout"), mv(0.8, "X3", (93, 4), 0.4, "fly_by"),
             mv(0.85, "O3", (88, 30), 0.8, "baseline_drive_on_catch"), freeze_at(1.8, 5.7, "Freeze: O3 past X3, lane open, no shot.")],
            [o(0.0, 7.5, "player_tag_you", "YOU", "", "O3"), o(0.2, 0.8, "pass_line_solid_white", "", "", "O1->O3"), o(0.85, 1.7, "arrow_blue_dribble", "", "", "O3 path"),
             o(1.8, 7.5, "label_chip_green_check", "ATTACK ON THE CATCH", "", "O3")],
            transition="flash_to_freeze", sfx=[(0.2, "pass"), (0.9, "dribble"), (1.8, "freeze click")])
    E.still("Why: read the closeout", 6.0, "WHY", ("Short closeout? Shoot. Hard closeout? Drive by him. You're most open on the catch.",),
            of=5, at=0.8, events=[hl(0.2, "X3", 5.5)],
            overlays=[o(0.0, 6.0, "player_tag_you", "YOU", "", "O3"), o(0.4, 6.0, "split_card_two_cases", "SHORT → SHOOT | HARD → DRIVE", "", "screen"),
                      o(1.6, 6.0, "source_chip_small", "Breakthrough Basketball", "", "screen")],
            transition="dark_dissolve_0.4s", sfx=[(0.0, "freeze click + ambience ducks -12 dB")])
    E.rule(5.0, ("You're most open on the catch. Catch and hold, or attack?",), ("ATTACK THE CLOSEOUT", ""),
           [("Read him before the catch", ""), ("Short: shoot. Hard: drive", "")], ("Do you catch and hold, or attack?", ""))
    return E
