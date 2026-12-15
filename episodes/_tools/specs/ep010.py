"""EP010 · basketball · Help the Helper (W52), multisport-en."""
from epkit import *

def build():
    E = Ep("EP010", "basketball", "2026-W52", "2026-12-22",
      title=("Help the Helper: Who Covers the Corner?",),
      brand="SPORT IQ · HELP THE HELPER",
      hook=("Great help defense. So why is the corner wide open?",),
      cta=("Who should cover the corner here?",),
      objective=("When a teammate helps on a drive, rotate to cover the player he left (help the helper)",),
      problem="The weak-side low man helps on a baseline drive and nobody rotates behind him, so the kick-out to the weak-side corner is open.",
      solution="As the low man helps, the weak-side wing defender sinks to the corner (help the helper); the pass that remains is the longer one to the wing.",
      takeaway="When your teammate helps, you help the helper.",
      fmt="error / rewind / solution", category="team defense", difficulty="intermediate", score=4.4,
      hypothesis="Follow-up to EP004 (pick-and-roll): does a defensive rotation keep the same audience?",
      risk_notes="Rotations vary by coaching system (sink-and-fill, X-out). Present it as one common rule, not the only one. No shot results shown.",
      key=["O1", "X1", "X4", "X2", "O4"],
      research=[
        "En la defensa de ayuda, cuando el 'low man' (el defensor más cercano al aro del lado débil) ayuda en una penetración o marca al que corta, el siguiente defensor debe cubrir al hombre que él dejó: 'help the helper' (fuentes 1 y 2).",
        "THINK. Basketball (fuente 2) lo resume: una ayuda que se queda demasiado tiempo deja el tiro de esquina; ayuda, y luego vuelve. Level Up Basket (fuente 1) muestra la cadena: tag del bajo y un segundo ayudante cubre la esquina.",
        "Se usa una rotación simple (el defensor del ala débil baja a la esquina). Existen variantes (X-out, sink and fill); el video no dice que sea la única.",
        "No se muestra ningún tiro anotado ni fallado: se congela en el pase o en la rotación.",
      ],
      sources=[("Level Up Basket — Low-man and tag rotations in basketball defense", "https://www.levelupbasket.com/blog/basketball-low-man-tag-rotation-explained", "Low helper tags; a second helper covers the corner (help the helper)."),
               ("THINK. Basketball — Help defense explained", "https://think.basketball/help-defense-explained/", "Over-helping leaves the corner three; help, then get back.")],
      assumptions=["Media cancha 4 contra 4 más un jugador en la cima; el resto del espaciado es ilustrativo.", "Sin nombres, equipos ni logos reales."],
      glossary=[("low man", "the weak-side defender closest to the rim; first helper on drives"), ("help the helper", "the next defender covers the player the helper left"),
                ("kick-out", "pass from a driver to an open perimeter shooter"), ("weak side", "the side of the court away from the ball")],
      vo_notes_en=["Basketball words only: 'drive', 'help', 'rotate', 'corner', 'kick-out'. No football terms."],
      handoff=["Media cancha (adaptador de EP004). Ataque azul hacia +x (aro en 88.8, 50).",
               "S3: X2 se queda en el ala (no rota) y O4 queda solo en la esquina izquierda. S5: X2 baja a la esquina mientras X4 ayuda.",
               "Congelar antes de cualquier tiro. Sin canastas ni fallos.",
               "Flechas de rotación naranja (defensa) diferenciadas de las líneas de pase blancas."],
      qa=["S3: X4 helps and X2 stays at the wing -> O4 open in the corner", "S5: X2 rotates to the corner during X4's help", "Freeze before any shot"],
      pub={"en": dict(titles=["Help the helper: who covers the corner?", "Great help defense... and a wide-open corner"],
                      desc="Your low man helps on the baseline drive. Great. But if nobody rotates behind him, the kick-out to the corner is wide open. When your teammate helps, you help the helper: sink to the corner and leave the longer pass.",
                      cover="GREAT HELP... / *open corner?*", tags=["#basketball", "#basketballdefense", "#hoops", "#basketballcoach", "#basketballiq", "#sportsiq"])},
      social={"en": dict(ig="Great help defense. So why is the corner wide open? 🏀\n\n🔴 Low man helps, nobody rotates → easy kick-out to the corner\n🟢 Low man helps, the wing defender sinks to the corner → only the long pass is left\n\nWhen your teammate helps, you help the helper.",
                         tt="Help the helper 🏀 Who covers the corner when the low man helps?", yt="Help the helper: who covers the corner? 🏀",
                         pin="Does your team sink-and-fill or X-out on this rotation? 👇")})
    p = E.p
    p("O1", "O", "Ball handler on the right wing (THE DRIVER)", 62, 82)
    p("O4", "O", "Weak-side corner shooter", 92, 6)
    p("O2", "O", "Weak-side wing", 60, 18)
    p("O3", "O", "Strong-side corner", 92, 94)
    p("O5", "O", "Top of the key", 40, 50)
    p("X1", "X", "On-ball defender (guards O1)", 65, 79)
    p("X4", "X", "LOW MAN: guards O4, first helper", 85, 38)
    p("X2", "X", "Guards O2: THE SECOND HELPER", 62, 30)
    p("X3", "X", "Guards O3", 88, 88)
    p("X5", "X", "Guards O5", 46, 50)
    E.setup(holder="O1", ball=(62, 82), cam_target=(72, 50), fov=50, cam_type="overhead_tilted",
            cam_desc="High behind the offense at half court, tilted ~55 deg down, looking toward the basket (+x); frame x 35-100, full width")
    drive = lambda: [mv(0.3, "O1", (84, 70), 1.0, "baseline_drive", "O1 beats X1 baseline."), mv(0.3, "X1", (80, 74), 1.0, "trail_drive", "X1 is beaten, trails on the hip."),
                     mv(0.6, "X4", (85, 60), 0.8, "low_man_help", "X4 slides into the drive's path (help).")]
    E.scene("Hook: good help, open corner", 3.5, "WHY OPEN?", ("Great help defense. So why is the corner wide open?",),
            [hl(0.2, "O4", 3.3, "Green ring pulses on O4 in the corner.")], [o(0.6, 3.5, "label_chip_question", "WHY OPEN?", "", "O4")],
            move="slow push-in 5%", sfx=[(0.0, "gym ambience, ball dribble loop"), (3.2, "short riser 0.3 s")])
    E.scene("Setup: drive coming baseline", 4.0, "THE SETUP", ("Ball on the wing. The low man is ready to help.",),
            [hl(0.3, "X4", 3.5, "Orange ring under X4.")],
            [o(0.0, 4.0, "label_chip_white", "DRIVER", "", "O1"), o(0.6, 4.0, "label_chip_orange_ring", "LOW MAN", "", "X4"), o(1.2, 4.0, "label_chip_white", "CORNER", "", "O4")])
    E.scene("A · Help, but nobody rotates", 7.0, "A · NO ROTATION",
            ("He drives, the low man helps. Good. But nobody covers his man. Easy kick-out to the corner.",),
            drive() + [ball(1.4, "O1", "skip_pass", "O4", 0.9, notes="Kick-out over the defense to the open weak-side corner."), freeze_at(2.4, 4.6, "Freeze as O4 catches. No shot shown.")],
            [o(0.6, 7.0, "rotation_arrow_orange", "", "", "X4 help"), o(1.4, 2.3, "pass_line_solid_white", "", "", "O1->O4"),
             o(2.4, 7.0, "red_x_icon_and_ring", "NOBODY THERE", "", "O4")],
            transition="rewind_effect", sfx=[(0.3, "sneaker squeak"), (1.4, "pass"), (2.4, "freeze click + short negative tone")],
            risk="X2 must visibly stay at the wing in S3. No shot.")
    E.rewind(vo=("Same drive.",), section="RESET", label=("SAME DRIVE", ""), risk="Must end in the exact S2 state.")
    E.scene("B · Help the helper", 8.0, "B · ROTATE",
            ("Now, as the low man helps, the wing defender sinks to the corner. He helps the helper. The easy pass is gone.",),
            drive() + [mv(0.6, "X2", (84, 12), 1.0, "sink_to_corner", "X2 rotates down to take O4 as X4 leaves."),
                       freeze_at(1.7, 6.3, "Freeze with O1 looking at a covered corner. No pass, no shot.")],
            [o(0.6, 8.0, "rotation_arrow_orange", "", "", "X4 help"), o(0.6, 8.0, "rotation_arrow_green", "", "", "X2 -> corner"),
             o(1.7, 8.0, "label_chip_green_check", "CORNER COVERED", "", "X2")],
            transition="flash_to_freeze", sfx=[(0.3, "sneaker squeak"), (1.7, "freeze click")],
            risk="X2's rotation must start as X4 leaves (same instant), not before.")
    E.still("Why: one help, one rotation", 6.0, "WHY",
            ("One defender helps, the next one fills his spot. The only pass left is the longest one.",),
            of=5, at=1.7, events=[hl(0.2, "X2", 5.5, "Chain icon X4 -> X2; dashed long pass line O1 -> O2 in grey.")],
            overlays=[o(0.2, 6.0, "chain_icon", "HELP → ROTATE", "", "X4->X2"), o(1.4, 6.0, "pass_line_dashed_grey", "LONG PASS = TIME", "", "O1->O2")],
            transition="dark_dissolve_0.4s", sfx=[(0.0, "freeze click + ambience ducks -12 dB")])
    E.rule(5.5, ("Help, then rotate. Who should cover the corner here?",), ("HELP THE HELPER", ""),
           [("Teammate helps? Cover his man", ""), ("Leave the longest pass", "")], ("Who should cover the corner here?", ""))
    return E
