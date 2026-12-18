"""EP021 · football · The Wall Pass (2027-W01)."""
from epkit import *

def build():
    E = Ep("EP021", "football", "2027-W01", "2027-01-08",
      title=("The Wall Pass", "La pared"),
      brand=("PITCH IQ · WALL PASS", "PITCH IQ · LA PARED"),
      hook=("One defender. Two passes. He's out of the game.", "Un defensor. Dos pases. Queda fuera de la jugada."),
      cta=("Who's your go-to wall pass partner?", "¿Con quién tiras más paredes?"),
      objective=("Draw the defender, pass into a teammate and run past for the first-time return", "Atraer al defensor, pasar al compañero y pasarlo corriendo para recibir la devolución de primera"),
      problem="The midfielder tries to beat the defender alone; the defender only has to wait and win the ball.",
      solution="Dribble at the defender to commit him, pass into a teammate beside him and sprint past for the one-touch return.",
      takeaway="Draw the defender first; pass, then run past him.",
      fmt="error / rewind / solution", category="combination play", difficulty="beginner", score=4.2,
      hypothesis="Simple combination for beginners: does a 'two passes' hook reach younger players (comments from players vs coaches)?",
      risk_notes="Timing is the key point; the passer must be close enough to commit the defender but not so close he is tackled. No goal shown.",
      key=["A8", "A9", "D6"],
      research=[
        "La pared (give-and-go / one-two): pasar a un compañero y desmarcarse para recibir la devolución de primera (fuentes 1 y 2).",
        "Coaching American Soccer (fuente 1) señala que el pasador y el receptor no deben acercarse demasiado al defensor y que el momento del pase es crítico.",
        "El momento clave del video es atraer al defensor: si no se compromete, la pared no lo deja atrás.",
      ],
      sources=[("Coaching American Soccer — Intermediate passing: the give-and-go", "https://coachingamericansoccer.com/intermediate-soccer-skills/soccer-give-and-go/", "Timing is critical; passer and receiver can't get too close to the defender."),
               ("Bennion Kearny — Give and go soccer drills", "https://www.bennionkearny.com/give-and-go-soccer-drills/", "The give and go / wall pass as a session theme.")],
      assumptions=["Se muestran 7 jugadores del sector central."],
      glossary=[("wall pass / one-two", "pared"), ("give-and-go", "pasa y va / pared"), ("first time", "de primera"), ("commit the defender", "comprometer / atraer al defensor")],
      vo_notes_en=["Short, punchy."], vo_notes_es=["'Pared' bien marcado."],
      handoff=["S3: A8 conduce contra D6 y lo pierde (D6 se queda quieto y roba sin falta).",
               "S5: el pase a A9 sale cuando D6 ya dio el paso hacia A8. Devolución de primera al espacio detrás de D6.",
               "Congelar con A8 recibiendo detrás de D6. Sin remate."],
      qa=["S5: pass to A9 only after D6 commits (steps toward A8)", "A9 returns first time", "A8 onside (behind D4/D5)"],
      pub={"en": dict(titles=["The wall pass: one defender, two passes", "Stop dribbling into him: play the one-two"],
                      desc="Trying to beat the defender alone, he only has to wait. Dribble at him so he commits, pass into your teammate beside him and run past for the first-time return. Two passes and the defender is out of the game.",
                      cover="2 PASSES / *1 defender out*", tags=["#football", "#soccer", "#footballtactics", "#onetwo", "#soccercoaching", "#footballiq"]),
           "es": dict(titles=["La pared: un defensor, dos pases", "Deja de chocar con él: tira la pared"],
                      desc="Si intentas superar al defensor solo, le basta con esperar. Condúcele encima para que se comprometa, pasa al compañero a su lado y pásalo corriendo para recibir de primera. Dos pases y el defensor queda fuera.",
                      cover="2 PASES / *1 defensor afuera*", tags=["#fútbol", "#tácticadefútbol", "#pared", "#futbolamateur", "#entrenadordefútbol", "#inteligenciatáctica"])},
      social={"en": dict(ig="One defender. Two passes. He's out of the game. 🧱\n\n🔴 Try to beat him alone → he just waits and wins it\n🟢 Dribble at him → he commits → pass → run past → first-time return\n\nThe defender can follow the ball or the runner. Not both.",
                         tt="One defender, two passes 🧱 The wall pass.", yt="The wall pass: one defender, two passes ⚽",
                         pin="Tag your favourite one-two partner 👇"),
              "es": dict(ig="Un defensor. Dos pases. Queda fuera de la jugada. 🧱\n\n🔴 Intentar superarlo solo → espera y te la roba\n🟢 Condúcele encima → se compromete → pase → lo pasas corriendo → devolución de primera\n\nEl defensor puede seguir el balón o al que corre. No las dos cosas.",
                         tt="Un defensor, dos pases 🧱 La pared.", yt="La pared: un defensor, dos pases ⚽",
                         pin="Etiqueta a tu compañero de paredes 👇")})
    p = E.p
    p("A8", "A", "Central midfielder (ON THE BALL)", "Interior (CON BALÓN)", 60, 50); p("A9", "A", "Striker (THE WALL)", "Delantero (LA PARED)", 70, 60)
    p("A10", "A", "Attacking midfielder", "Mediapunta", 66, 34); p("D6", "D", "Midfielder facing A8", "Volante frente a A8", 68, 50)
    p("D8", "D", "Midfielder", "Volante", 74, 64); p("D4", "D", "Centre-back", "Central", 82, 44); p("D5", "D", "Centre-back", "Central", 82, 58)
    E.setup(holder="A8", ball=(60.6, 50), cam_target=(68, 52), fov=52, cam_desc="Behind and above A8, ~20 m behind target, 18 m high, looking toward +x; frame x 54-90")
    E.scene("Hook: two passes", 3.5, ("TWO PASSES", "DOS PASES"), ("One defender. Two passes. He's out of the game.", "Un defensor. Dos pases. Queda fuera de la jugada."),
            [hl(0.2, "D6", 3.3)], [o(0.6, 3.5, "label_chip_question", "HOW?", "¿CÓMO?", "D6")], move="slow push-in 5%", sfx=[(0.0, "low stadium ambience bed"), (3.2, "short riser 0.3 s")])
    E.scene("Setup: one defender in the way", 3.5, ("THE SETUP", "EL PUNTO DE PARTIDA"), ("One defender in the way. A teammate right beside him.", "Un defensor en el camino. Un compañero justo a su lado."),
            [hl(0.3, "A9", 3.0)], [o(0.0, 3.5, "label_chip_orange_ring", "DEFENDER", "DEFENSOR", "D6"), o(0.6, 3.5, "label_chip_white", "TEAMMATE", "COMPAÑERO", "A9")])
    E.scene("A · Tries alone", 6.5, ("A · ALONE", "A · SOLO"), ("He tries to beat him alone. The defender just waits, and wins it.", "Intenta superarlo solo. El defensor solo espera, y se la roba."),
            [mv(0.2, "A8", (66, 50), 1.0, "dribble_at"), ball(1.3, "A8", "dispossessed", "D6", 0.2, notes="D6 pokes the ball away cleanly (no foul)."), freeze_at(1.7, 4.8)],
            [o(1.7, 6.5, "red_x_icon_and_ring", "ALONE = EASY", "SOLO = FÁCIL", "D6")], transition="rewind_effect",
            sfx=[(1.3, "poke tackle"), (1.7, "freeze click + short negative tone")])
    E.rewind(risk="Must end in the exact S2 state.")
    E.scene("B · Draw, pass, run", 8.0, ("B · ONE-TWO", "B · PARED"),
            ("Now he draws the defender, plays it into his teammate, and runs past. One touch back, and the defender is out of the game.",
             "Ahora atrae al defensor, se la da al compañero y lo pasa corriendo. Devolución de primera, y el defensor queda fuera."),
            [mv(0.0, "A8", (64.5, 51), 0.8, "dribble_at", "Draws D6."), mv(0.2, "D6", (66, 51), 0.6, "step_to_ball", "D6 commits."),
             ball(0.8, "A8", "pass_ground", "A9", 0.4, notes="Pass into A9's feet."), mv(0.9, "A8", (76, 52), 1.6, "run_past", "Sprints past D6's shoulder."),
             ball(1.3, "A9", "wall_pass_return", "A8", 0.6, notes="First-time return into A8's path."), freeze_at(2.1, 5.9, "Freeze as A8 collects behind D6.")],
            [o(0.8, 1.2, "pass_line_solid_white", "", "", "A8->A9"), o(0.9, 8.0, "run_line_dashed_green", "", "", "A8 path"),
             o(1.3, 1.9, "pass_line_solid_white", "", "", "A9->A8"), o(2.1, 8.0, "label_chip_green_check", "OUT OF THE GAME", "FUERA DE LA JUGADA", "D6")],
            transition="flash_to_freeze", sfx=[(0.8, "pass kick"), (1.3, "one-touch pass"), (2.1, "freeze click")])
    E.still("Why: ball or runner", 6.0, ("WHY", "POR QUÉ"),
            ("The defender can follow the ball or the runner. Not both.", "El defensor puede seguir el balón o al que corre. No las dos cosas."),
            of=5, at=1.0, events=[hl(0.2, "D6", 5.5, "Two arrows from D6: to the ball (A9) and to the runner (A8).")],
            overlays=[o(0.2, 6.0, "split_arrows_orange", "BALL OR RUNNER?", "¿BALÓN O CORREDOR?", "D6")],
            transition="dark_dissolve_0.4s", sfx=[(0.0, "freeze click + ambience ducks -12 dB")])
    E.rule(5.0, ("Draw him, pass, run past. Who's your wall pass partner?", "Atráelo, pasa y pásalo. ¿Con quién tiras paredes?"),
           ("THE WALL PASS", "LA PARED"), [("Draw the defender first", "Primero atrae al defensor"), ("Pass, then run past him", "Pasa y pásalo corriendo")],
           ("Who's your go-to wall pass partner?", "¿Con quién tiras más paredes?"))
    return E
