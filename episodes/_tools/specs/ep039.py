"""EP039 · football · The Recovery Run (2027-W04). Lesson for the defending team (orange)."""
from epkit import *

def build():
    E = Ep("EP039", "football", "2027-W04", "2027-01-29",
      title=("Recovery Run: Run to Your Goal, Not the Ball", "Repliegue: corre a tu arco, no al balón"),
      brand=("PITCH IQ · RECOVERY RUN", "PITCH IQ · REPLIEGUE"),
      hook=("He sprints his hardest. And it doesn't help. Why?", "Corre con todo. Y no sirve de nada. ¿Por qué?"),
      cta=("When you lose it: chase the ball or run to your goal?", "Cuando la pierdes: ¿persigues el balón o corres a tu arco?"),
      objective=("After losing the ball, sprint on a line toward your own goal to get goal-side, then engage", "Tras perder el balón, correr en línea hacia el propio arco para quedar entre balón y arco, y después encarar"),
      problem="The defender chases the ball from behind; the attacker simply cuts inside and the defender can never get in front.",
      solution="Sprint on a line toward your own goal, get goal-side of the attacker, then slow down and engage.",
      takeaway="Recover toward your goal first, then toward the ball.",
      fmt="error / rewind / solution", category="defensive transition", difficulty="beginner", score=4.2,
      hypothesis="Effort-is-not-enough angle: does 'he sprints and it doesn't help' resonate with amateur players?",
      risk_notes="No foul or tackle from behind shown. Freeze when the defender is goal-side.",
      key=["D2", "A11"],
      research=[
        "Sport Session Planner, carreras de repliegue (fuente 1): reacción inmediata, esprintar de vuelta, cabeza arriba y ángulo de la carrera; llegar rápido para quedar entre el atacante y el arco y luego frenar para no ser superado.",
        "Women's Soccer Coaching (fuente 2): juegos donde, al perder el balón, los jugadores deben esprintar a través de una zona de repliegue antes de defender.",
      ],
      sources=[("Sport Session Planner — Defending in the initial 3rd: recovery runs", "https://www.sportsessionplanner.com/s/Q5v3i/Defending-in-the-initial-3rd---Recovery-Runs.html?interface=en", "Sprint back, head up, angle of the recovery run, get goal side, then slow down."),
               ("Women's Soccer Coaching — Defensive recovery runs", "https://www.womenssoccercoaching.com/soccer-drills-games/full-sessions/defensive-recovery-runs", "Sprint back through a recovery zone after losing the ball.")],
      assumptions=["El 'tú' del video es D2 (naranja). El arco de la defensa está en x 100."],
      glossary=[("recovery run", "repliegue / carrera de recuperación"), ("goal-side", "entre el balón y el arco"), ("cut inside", "meterse hacia adentro"), ("engage", "encarar / ir al duelo")],
      vo_notes_en=["S6 rule: 'goal first, then ball'."], vo_notes_es=["S6: 'primero el arco, después el balón'."],
      handoff=["Este episodio habla a la defensa (naranja). D2 lleva el anillo 'YOU / TÚ'. Línea punteada de D2 al centro del arco en S5 y S6.",
               "S3: D2 persigue al balón por detrás; A11 se mete hacia adentro y queda libre. Congelar.",
               "S5: D2 corre hacia su arco, queda entre A11 y el arco y frena para encarar. Sin entrada ni falta."],
      qa=["S5: D2 between A11 and goal at the freeze", "No tackle or foul shown"],
      pub={"en": dict(titles=["Recovery run: run to your goal, not the ball", "He sprints his hardest and it doesn't help. Why?"],
                      desc="Chasing the ball from behind means the attacker just cuts inside. After losing the ball, sprint toward your own goal first, get goal-side, then slow down and engage.",
                      cover="DON'T CHASE / *recover*", tags=["#football", "#soccer", "#footballtactics", "#defending", "#soccercoaching", "#footballiq"]),
           "es": dict(titles=["Repliegue: corre a tu arco, no al balón", "Corre con todo y no sirve. ¿Por qué?"],
                      desc="Perseguir el balón por detrás deja que el atacante se meta hacia adentro. Al perderla, corre primero hacia tu arco, ponte entre el balón y el arco, y después frena y encara.",
                      cover="NO PERSIGAS / *repliega*", tags=["#fútbol", "#tácticadefútbol", "#defensa", "#repliegue", "#entrenadordefútbol", "#inteligenciatáctica"])},
      social={"en": dict(ig="He sprints his hardest. And it doesn't help. Why? 🏃\n\n🔴 Chase the ball from behind → the attacker cuts inside\n🟢 Sprint toward your own goal → get goal-side → then engage\n\nGoal first, then ball.",
                         tt="Don't chase the ball 🏃 Recover to your goal.", yt="Recovery run: run to your goal, not the ball ⚽",
                         pin="When you lose it: chase or recover? 👇"),
              "es": dict(ig="Corre con todo. Y no sirve de nada. ¿Por qué? 🏃\n\n🔴 Perseguir el balón por detrás → el atacante se mete hacia adentro\n🟢 Correr hacia tu arco → ponerte entre balón y arco → después encarar\n\nPrimero el arco, después el balón.",
                         tt="No persigas el balón 🏃 Repliega a tu arco.", yt="Repliegue: corre a tu arco, no al balón ⚽",
                         pin="Cuando la pierdes: ¿persigues o repliegas? 👇")})
    p = E.p
    p("A11", "A", "Their winger (ON THE BALL)", "Su extremo (CON BALÓN)", 62, 20); p("A9", "A", "Their striker", "Su delantero", 78, 48)
    p("D2", "D", "Our right-back (YOU)", "Nuestro lateral derecho (TÚ)", 60, 30); p("D4", "D", "Our centre-back", "Nuestro central", 86, 45)
    p("D5", "D", "Our centre-back", "Nuestro central", 86, 56); p("D1", "D", "Our goalkeeper", "Nuestro arquero", 99, 50)
    E.setup(holder="A11", ball=(62.6, 20), cam_target=(74, 32), fov=56, cam_desc="High, behind and to the side of the play, ~26 m from target, 24 m high, looking toward +x (defenders' goal)")
    E.scene("Hook: doesn't help", 3.5, ("WHY?", "¿POR QUÉ?"), ("He sprints his hardest. And it doesn't help.", "Corre con todo. Y no sirve de nada."),
            [hl(0.2, "D2", 3.3)], [o(0.6, 3.5, "label_chip_question", "YOU", "TÚ", "D2")], move="slow push-in 5%", sfx=[(0.0, "low stadium ambience bed"), (3.2, "short riser 0.3 s")])
    E.scene("Setup: you just lost it", 3.5, ("THE SETUP", "EL PUNTO DE PARTIDA"), ("You just lost the ball. Their winger is away.", "Acabas de perder el balón. Su extremo arranca."),
            [hl(0.3, "A11", 3.0)], [o(0.6, 3.5, "goal_line_marker", "YOUR GOAL", "TU ARCO", "(100,50)")])
    E.scene("A · Chase the ball", 7.0, ("A · CHASE", "A · PERSEGUIR"), ("You chase the ball from behind. He just cuts inside, and you never get in front.", "Persigues el balón por detrás. Él se mete hacia adentro, y nunca llegas por delante."),
            [mv(0.0, "A11", (74, 24), 1.6, "dribble"), mv(0.2, "D2", (71, 23), 1.6, "chase_ball"), mv(1.6, "A11", (80, 36), 1.3, "cut_inside"),
             mv(1.8, "D2", (75, 30), 1.1, "chase_ball"), freeze_at(3.0, 4.0, "A11 free inside, D2 behind.")],
            [o(0.2, 1.8, "run_line_dashed_red", "", "", "D2 path"), o(3.0, 7.0, "red_x_icon_and_ring", "STILL BEHIND", "SIGUES DETRÁS", "D2")],
            transition="rewind_effect", sfx=[(3.0, "freeze click + short negative tone")])
    E.rewind(risk="Must end in the exact S2 state.")
    E.scene("B · Run to your goal", 7.5, ("B · RECOVER", "B · REPLIEGA"), ("Now you sprint toward your own goal. You get goal-side, then slow down and face him.", "Ahora corres hacia tu propio arco. Te pones entre él y el arco, y después frenas y lo encaras."),
            [mv(0.0, "A11", (74, 24), 1.6, "dribble"), mv(0.2, "D2", (76, 32), 1.9, "recovery_run_to_goal"), mv(1.6, "A11", (76, 26), 0.8, "slow_down"),
             mv(2.1, "D2", (77.5, 29), 0.5, "engage"), freeze_at(2.7, 4.8, "D2 goal-side, facing A11.")],
            [o(0.2, 2.1, "run_line_dashed_green", "", "", "D2 path"), o(0.2, 7.5, "goal_line_dotted", "", "", "D2->(100,50)"),
             o(2.7, 7.5, "label_chip_green_check", "GOAL-SIDE", "ENTRE BALÓN Y ARCO", "D2")],
            transition="flash_to_freeze", sfx=[(2.7, "freeze click")])
    E.still("Why: goal first", 6.0, ("THE RULE", "LA REGLA"), ("Goal first, then ball. From goal-side, you can stop him. From behind, you can't.", "Primero el arco, después el balón. Desde adelante puedes frenarlo. Desde atrás, no."),
            of=5, at=2.5, ghosts=((3, 2.5), ["D2"]), events=[hl(0.2, "D2", 5.5)],
            overlays=[o(0.2, 6.0, "goal_line_dotted", "GOAL FIRST", "PRIMERO EL ARCO", "D2->(100,50)")],
            transition="dark_dissolve_0.4s", sfx=[(0.0, "freeze click + ambience ducks -12 dB")])
    E.rule(5.0, ("Recover to your goal, then to the ball. Chase or recover?", "Repliega a tu arco, después al balón. ¿Persigues o repliegas?"),
           ("RECOVERY RUN", "REPLIEGUE"), [("Sprint toward your goal", "Corre hacia tu arco"), ("Get goal-side, then engage", "Ponte delante, después encara")],
           ("When you lose it: chase the ball or run to your goal?", "Cuando la pierdes: ¿persigues el balón o corres a tu arco?"))
    return E
