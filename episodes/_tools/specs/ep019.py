"""EP019 · football · Receive Between the Lines (2027-W01)."""
from epkit import *

def build():
    E = Ep("EP019", "football", "2027-W01", "2027-01-04", variable=dict(actors=["A10"]),
      title=("Receive Between the Lines", "Recibe entre líneas"),
      brand=("PITCH IQ · BETWEEN THE LINES", "PITCH IQ · ENTRE LÍNEAS"),
      hook=("He comes closer to help. Why does that help nobody?", "Se acerca para ayudar. ¿Por qué no ayuda a nadie?"),
      cta=("Where would you ask for the ball?", "¿Dónde pedirías el balón?"),
      objective=("Position in the gap behind the opponent midfield and in front of their defence to receive", "Ubicarse en el hueco detrás del medio rival y delante de su defensa para recibir"),
      problem="The attacking midfielder drops in front of the opponent midfield line to ask for the ball; he receives marked and facing his own goal, and no line is broken.",
      solution="Move up into the pocket between two opponent midfielders and in front of the defence, so one pass through the gap breaks the midfield line.",
      takeaway="Don't come short in front of them; find the gap behind their midfield.",
      fmt="error / rewind / solution", category="positioning in possession", difficulty="intermediate", score=4.3,
      hypothesis="Line graphics test: do drawn horizontal 'lines' (opponent midfield and defence) make the idea clearer than zones?",
      risk_notes="'Between the lines' needs the pass lane open; it is not always available. Freeze on the reception, no goal.",
      key=["A5", "A10", "D6", "D8", "D4", "D5"],
      research=[
        "Jugar entre líneas: ubicar jugadores y pases en los espacios que deja la estructura defensiva del rival, en especial entre su línea de medios y su defensa (fuente 1, Soccer Coach Weekly).",
        "Sport Session Planner (fuente 2) lo trata desde la defensa: cuando el medio rival se desordena, el espacio entre central y lateral o entre líneas debe cerrarse; es justo el espacio que el atacante busca.",
        "La lección compara dos ubicaciones del mismo jugador desde el mismo inicio: por delante de la línea de medios (no rompe ninguna línea) y detrás de ella (un pase rompe la línea).",
        "Matiz: si no hay línea de pase, recibir entre líneas no es posible; el video lo muestra con el pase abierto entre D6 y D8.",
      ],
      sources=[("Soccer Coach Weekly — Between the lines", "https://www.soccercoachweekly.net/practice-plans/smart-sessions-advanced-skills/between-the-lines/", "Getting players and passes into the spaces between the opponent's lines."),
               ("Sport Session Planner — Defending the lines", "https://www.sportsessionplanner.com/s/Wv1Ri/Defending-the-Lines.html?interface=en", "Defensive view of the same spaces.")],
      assumptions=["Se muestran 11 jugadores del sector central."],
      glossary=[("between the lines", "entre líneas"), ("pocket", "hueco / bolsillo"), ("break a line", "romper una línea"), ("come short", "venir a pedirla corto")],
      vo_notes_en=["Stress 'behind' in S5."], vo_notes_es=["Acentuar 'detrás' en S5."],
      handoff=["Dibujar dos líneas horizontales translúcidas: línea de medios rival (D6-D8-D7) y línea defensiva (D4-D5). El 'bolsillo' entre ellas en verde en S5/S6.",
               "S3: A10 baja y D8 lo sigue de cerca. S5: A10 sube al hueco; D6 y D8 no lo ven (miran el balón).", "Congelar en la recepción de A10, antes de cualquier giro completo o remate."],
      qa=["S5 pass passes between D6 and D8 (gap) and reaches A10 in front of D4/D5", "S3 pass does not cross the midfield line", "No goal shown"],
      pub={"en": dict(titles=["Receive between the lines: stop coming short", "He comes closer to help... and helps nobody"],
                      desc="Your attacking midfielder drops in front of their midfield to ask for the ball. He receives marked, facing his own goal, and no line is broken. Move up into the gap behind their midfield instead: one pass, one line broken.",
                      cover="STOP COMING SHORT / *find the gap*", tags=["#football", "#soccer", "#footballtactics", "#betweenthelines", "#soccercoaching", "#footballiq"]),
           "es": dict(titles=["Recibe entre líneas: deja de venir corto", "Se acerca para ayudar... y no ayuda a nadie"],
                      desc="Tu mediapunta baja por delante del medio rival a pedir el balón. Recibe marcado, de espaldas y sin romper ninguna línea. Mejor sube al hueco detrás de su medio: un pase, una línea rota.",
                      cover="NO VENGAS CORTO / *busca el hueco*", tags=["#fútbol", "#tácticadefútbol", "#entrelíneas", "#mediapunta", "#entrenadordefútbol", "#inteligenciatáctica"])},
      social={"en": dict(ig="He comes closer to help. Why does that help nobody? 🤔\n\n🔴 Drop in front of their midfield → marked, facing your own goal, no line broken\n🟢 Move into the gap behind their midfield → one pass breaks the line\n\nDon't come short. Find the gap.",
                         tt="Stop coming short 🤔 Find the gap between the lines.", yt="Receive between the lines: stop coming short ⚽",
                         pin="Which player do you think is the best at finding space between the lines? 👇"),
              "es": dict(ig="Se acerca para ayudar. ¿Por qué no ayuda a nadie? 🤔\n\n🔴 Bajar por delante de su medio → marcado, de espaldas, sin romper líneas\n🟢 Subir al hueco detrás de su medio → un pase rompe la línea\n\nNo vengas corto. Busca el hueco.",
                         tt="Deja de venir corto 🤔 Busca el hueco entre líneas.", yt="Recibe entre líneas: deja de venir corto ⚽",
                         pin="¿Quién es para ti el mejor encontrando espacios entre líneas? 👇")})
    p = E.p
    p("A5", "A", "Centre-back (ON THE BALL)", "Central (CON BALÓN)", 40, 60); p("A4", "A", "Centre-back", "Central", 40, 38)
    p("A6", "A", "Holding midfielder", "Volante de contención", 47, 48); p("A10", "A", "Attacking midfielder (THE RECEIVER)", "Mediapunta (EL QUE RECIBE)", 55, 52)
    p("A9", "A", "Striker", "Delantero", 80, 52); p("A7", "A", "Right winger", "Extremo derecho", 70, 88)
    p("D6", "D", "Midfielder (left of gap)", "Volante (izquierda del hueco)", 58, 42); p("D8", "D", "Midfielder (right of gap)", "Volante (derecha del hueco)", 58, 60)
    p("D7", "D", "Wide midfielder", "Volante por fuera", 56, 78); p("D4", "D", "Centre-back", "Central", 74, 44); p("D5", "D", "Centre-back", "Central", 74, 58)
    E.setup(holder="A5", ball=(40.6, 60), cam_target=(58, 52), fov=56, cam_desc="High behind team A's centre-backs, ~26 m behind target, 26 m high, looking toward +x; frame x 34-82")
    E.scene("Hook: coming closer", 3.5, ("WHY NOT?", "¿POR QUÉ NO?"), ("He comes closer to help. Why does that help nobody?", "Se acerca para ayudar. ¿Por qué no ayuda a nadie?"),
            [hl(0.2, "A10", 3.3)], [o(0.6, 3.5, "label_chip_question", "HELPING?", "¿AYUDA?", "A10")], move="slow push-in 5%", sfx=[(0.0, "low stadium ambience bed"), (3.2, "short riser 0.3 s")])
    E.scene("Setup: two lines", 4.0, ("THE SETUP", "EL PUNTO DE PARTIDA"), ("Their midfield is one line. Their defence is another.", "Su medio es una línea. Su defensa es otra."),
            [hl(0.3, "A10", 3.5)], [o(0.3, 4.0, "line_band_orange", "MIDFIELD LINE", "LÍNEA DE MEDIOS", "D6-D8-D7"), o(1.0, 4.0, "line_band_orange", "DEFENSIVE LINE", "LÍNEA DEFENSIVA", "D4-D5")])
    E.scene("A · Comes short", 7.0, ("A · COMES SHORT", "A · VIENE CORTO"),
            ("He drops in front of their midfield. He gets it, but he's marked and facing his own goal. No line broken.",
             "Baja por delante de su medio. La recibe, pero marcado y de espaldas. Ninguna línea rota."),
            [mv(0.2, "A10", (49, 55), 0.9, "come_short"), mv(0.3, "D8", (53, 56), 0.9, "follow_tight", "D8 follows him, stays touch-tight."),
             ball(1.2, "A5", "pass_ground", "A10", 0.7, notes="Short pass in front of the midfield line."), freeze_at(2.2, 4.8)],
            [o(1.2, 1.9, "pass_line_solid_white", "", "", "A5->A10"), o(2.2, 7.0, "red_x_icon_and_ring", "NO LINE BROKEN", "NINGUNA LÍNEA ROTA", "A10")],
            transition="rewind_effect", sfx=[(1.2, "pass kick"), (2.2, "freeze click + short negative tone")])
    E.rewind(risk="Must end in the exact S2 state.")
    E.scene("B · Finds the pocket", 8.0, ("B · THE POCKET", "B · EL HUECO"),
            ("Now he moves up, behind their midfield and in front of their defence. One pass through the gap breaks the line.",
             "Ahora sube, detrás de su medio y delante de su defensa. Un pase por el hueco rompe la línea."),
            [mv(0.1, "A10", (65, 50), 1.4, "move_into_pocket", "Behind D6/D8, in front of D4/D5; D6 and D8 are watching the ball."),
             ball(1.6, "A5", "through_pass", "A10", 1.0, notes="Pass through the gap between D6 and D8."),
             mv(2.0, "D5", (71, 55), 0.8, "step_late"), freeze_at(2.8, 5.2, "Freeze on A10's half-turned reception.")],
            [o(0.2, 8.0, "ground_zone_green_translucent", "THE POCKET", "EL HUECO", "polygon:(60,44)(70,44)(70,58)(60,58)"),
             o(1.6, 2.6, "pass_line_solid_white", "", "", "A5->A10"), o(2.8, 8.0, "label_chip_green_check", "LINE BROKEN", "LÍNEA ROTA", "A10")],
            transition="flash_to_freeze", sfx=[(1.6, "pass kick"), (2.8, "freeze click")])
    E.still("Why: behind them, they can't see you", 6.0, ("WHY", "POR QUÉ"),
            ("Behind their midfield, they can't see you. And one pass leaves three of them out of the play.", "Detrás de su medio no te ven. Y un pase deja a tres de ellos fuera de la jugada."),
            of=5, at=2.6, events=[hl(0.2, "D6", 5.5, "D6, D7, D8 dimmed: out of the play.")], ghosts=((3, 2.2), ["A10"]),
            overlays=[o(0.2, 6.0, "count_chip_orange", "3 OUT OF THE PLAY", "3 FUERA DE LA JUGADA", "D6, D7, D8")],
            transition="dark_dissolve_0.4s", sfx=[(0.0, "freeze click + ambience ducks -12 dB")])
    E.rule(5.0, ("Don't come short. Find the gap. Where would you ask for it?", "No vengas corto. Busca el hueco. ¿Dónde la pedirías?"),
           ("BETWEEN THE LINES", "ENTRE LÍNEAS"), [("Don't come short in front", "No vengas corto por delante"), ("Find the gap behind their midfield", "Busca el hueco detrás de su medio")],
           ("Where would you ask for the ball?", "¿Dónde pedirías el balón?"))
    return E
