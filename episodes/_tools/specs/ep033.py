"""EP033 · football · Cover the Presser (2027-W03). Lesson for the defending team (orange)."""
from epkit import *

def build():
    E = Ep("EP033", "football", "2027-W03", "2027-01-22", variable=dict(actors=["D8"]),
      title=("Cover Your Teammate: The Second Defender", "Cubre a tu compañero: el segundo defensor"),
      brand=("PITCH IQ · COVER", "PITCH IQ · COBERTURA"),
      hook=("One dribble beats two defenders. How is that possible?", "Un regate supera a dos defensores. ¿Cómo es posible?"),
      cta=("Do you stand level or behind your teammate?", "¿Te pones en línea o detrás de tu compañero?"),
      objective=("Position as the second defender: goal-side of the presser, at an angle, a few metres behind", "Ubicarse como segundo defensor: entre el balón y el arco, en ángulo, unos metros detrás del que presiona"),
      problem="The second defender stands level with the presser; one dribble past the first defender beats both.",
      solution="The second defender drops goal-side at an angle behind the presser, so if the presser is beaten the cover is already there to engage.",
      takeaway="Second defender: behind, at an angle, never level.",
      fmt="error / rewind / solution", category="defending principles", difficulty="beginner", score=4.2,
      hypothesis="Defending principle for youth players: does the 'never level' rule get saved by coaches?",
      risk_notes="Distances are approximate ('a few metres'); no numbers on screen. Different from EP014 (that was the presser's own technique); this is the teammate's position.",
      key=["D6", "D8", "A10"],
      research=[
        "Playspedia (fuente 1): la cobertura es tarea del segundo defensor, que se coloca entre el balón y el arco, en ángulo, del lado que protege el que presiona, unos metros detrás.",
        "Holliston Soccer, 'Basic defending' (fuente 2): el segundo defensor es el segundo en llegar y su tarea es cubrir al primero.",
        "Distinto de EP014 (técnica del 1 contra 1): aquí se trata de la ubicación del compañero.",
      ],
      sources=[("Playspedia — Pressure, cover, balance in soccer", "https://playspedia.com/articles/pressure-cover-balance-soccer", "Cover: goal side of the presser, at an angle, a few yards behind."),
               ("Holliston Soccer — Basic defending (PDF)", "https://hollistonsoccer.org/wp-content/uploads/2014/05/Basic-Defending.pdf", "The second defender's job is to cover the first defender.")],
      assumptions=["El 'tú' del video es D8, el segundo defensor naranja."],
      glossary=[("cover", "cobertura"), ("presser / first defender", "el que presiona / primer defensor"), ("goal-side", "entre el balón y el arco"), ("level / square", "en línea / plano")],
      vo_notes_en=["S6 rule as a chant: 'behind, at an angle, never level'."], vo_notes_es=["S6: 'detrás, en ángulo, nunca en línea'."],
      handoff=["Este episodio habla a la defensa (naranja). D8 lleva el anillo 'YOU / TÚ'.",
               "S3: D8 en línea con D6 (misma x); A10 supera a D6 y queda solo. Congelar.",
               "S5: D8 se coloca detrás y en ángulo; A10 supera a D6 pero D8 sale a su encuentro. Sin falta."],
      qa=["S3: D8 level with D6", "S5: D8 goal-side and behind D6", "No foul shown"],
      pub={"en": dict(titles=["Cover your teammate: the second defender", "One dribble beats two defenders. How?"],
                      desc="If you stand level with your teammate who is pressing, one dribble beats you both. Drop goal-side, at an angle, a few metres behind: if he's beaten, you're already there.",
                      cover="NEVER LEVEL / *cover him*", tags=["#football", "#soccer", "#footballtactics", "#defending", "#soccercoaching", "#footballiq"]),
           "es": dict(titles=["Cubre a tu compañero: el segundo defensor", "Un regate supera a dos defensores. ¿Cómo?"],
                      desc="Si te pones en línea con tu compañero que presiona, un regate los supera a los dos. Ubícate detrás, en ángulo y entre el balón y el arco: si lo superan, ya estás ahí.",
                      cover="NUNCA EN LÍNEA / *cúbrelo*", tags=["#fútbol", "#tácticadefútbol", "#defensa", "#cobertura", "#entrenadordefútbol", "#inteligenciatáctica"])},
      social={"en": dict(ig="One dribble beats two defenders. How is that possible? 🛡️\n\n🔴 Second defender level with the presser → one dribble beats both\n🟢 Behind, at an angle, goal-side → if he's beaten, you're already there\n\nBehind. At an angle. Never level.",
                         tt="Never level 🛡️ Cover your teammate.", yt="Cover your teammate: the second defender ⚽",
                         pin="Defenders: tag the teammate who always covers you 👇"),
              "es": dict(ig="Un regate supera a dos defensores. ¿Cómo es posible? 🛡️\n\n🔴 Segundo defensor en línea con el que presiona → un regate supera a los dos\n🟢 Detrás, en ángulo, entre balón y arco → si lo superan, ya estás ahí\n\nDetrás. En ángulo. Nunca en línea.",
                         tt="Nunca en línea 🛡️ Cubre a tu compañero.", yt="Cubre a tu compañero: el segundo defensor ⚽",
                         pin="Defensores: etiqueta al compañero que siempre te cubre 👇")})
    p = E.p
    p("A10", "A", "Their attacking midfielder (ON THE BALL)", "Su mediapunta (CON BALÓN)", 62, 50); p("A9", "A", "Their striker", "Su delantero", 82, 62)
    p("A8", "A", "Their midfielder", "Su volante", 58, 70); p("D6", "D", "Our midfielder (THE PRESSER)", "Nuestro volante (EL QUE PRESIONA)", 66, 50)
    p("D8", "D", "Our midfielder (YOU: THE COVER)", "Nuestro volante (TÚ: LA COBERTURA)", 66, 60); p("D4", "D", "Our centre-back", "Nuestro central", 84, 50); p("D5", "D", "Our centre-back", "Nuestro central", 84, 64)
    E.setup(holder="A10", ball=(62.6, 50), cam_target=(70, 55), fov=52, cam_desc="High behind the attacking team, ~22 m behind target, 20 m high, looking toward +x")
    E.scene("Hook: two beaten", 3.5, ("HOW?", "¿CÓMO?"), ("One dribble beats two defenders. How is that possible?", "Un regate supera a dos defensores. ¿Cómo es posible?"),
            [hl(0.2, "D8", 3.3)], [o(0.6, 3.5, "label_chip_question", "YOU", "TÚ", "D8")], move="slow push-in 5%", sfx=[(0.0, "low stadium ambience bed"), (3.2, "short riser 0.3 s")])
    E.scene("Setup: presser and cover", 4.0, ("THE SETUP", "EL PUNTO DE PARTIDA"), ("Your teammate presses the ball. Where do you stand?", "Tu compañero presiona el balón. ¿Dónde te pones tú?"),
            [hl(0.3, "D8", 3.5)], [o(0.0, 4.0, "label_chip_orange_ring", "PRESSER", "PRESIONA", "D6"), o(0.6, 4.0, "label_chip_white", "YOU", "TÚ", "D8")])
    E.scene("A · Level", 6.5, ("A · LEVEL", "A · EN LÍNEA"), ("You stand level with him. One dribble past him, and you're both beaten.", "Te pones en línea con él. Un regate y quedan los dos superados."),
            [mv(0.2, "D6", (64, 50), 0.4, "press"), mv(0.6, "A10", (73, 45), 1.5, "beat_presser"), mv(0.8, "D6", (66, 47), 0.6, "turn"),
             freeze_at(2.2, 4.3, "A10 past both, open space ahead.")],
            [o(0.0, 6.5, "level_line_red", "LEVEL", "EN LÍNEA", "D6-D8"), o(2.2, 6.5, "red_x_icon_and_ring", "BOTH BEATEN", "LOS DOS SUPERADOS", "D8")],
            transition="rewind_effect", sfx=[(0.6, "touch"), (2.2, "freeze click + short negative tone")])
    E.rewind(risk="Must end in the exact S2 state.")
    E.scene("B · Behind, at an angle", 8.0, ("B · COVER", "B · COBERTURA"), ("Now you drop behind him, at an angle. He gets beaten, but you're already there.", "Ahora te pones detrás de él, en ángulo. Lo superan, pero tú ya estás ahí."),
            [mv(0.0, "D8", (72, 55), 0.8, "cover_angle"), mv(0.2, "D6", (64, 50), 0.4, "press"), mv(0.6, "A10", (73, 45), 1.5, "beat_presser"),
             mv(0.8, "D6", (66, 47), 0.6, "turn"), mv(1.4, "D8", (73, 47), 0.8, "engage"), freeze_at(2.3, 5.7, "D8 engages A10, no foul.")],
            [o(0.0, 8.0, "cover_angle_green", "COVER", "COBERTURA", "D6-D8"), o(2.3, 8.0, "label_chip_green_check", "ALREADY THERE", "YA ESTÁS AHÍ", "D8")],
            transition="flash_to_freeze", sfx=[(1.0, "touch"), (2.3, "freeze click")])
    E.still("Why: behind, at an angle", 6.0, ("THE RULE", "LA REGLA"), ("Behind, at an angle, never level. And with cover, your teammate can press harder.", "Detrás, en ángulo, nunca en línea. Y con cobertura, tu compañero puede presionar más fuerte."),
            of=5, at=0.8, ghosts=((3, 0.8), ["D8"]), events=[hl(0.2, "D8", 5.5)],
            overlays=[o(0.2, 6.0, "cover_angle_green", "BEHIND · ANGLE", "DETRÁS · ÁNGULO", "D6-D8")],
            transition="dark_dissolve_0.4s", sfx=[(0.0, "freeze click + ambience ducks -12 dB")])
    E.rule(5.0, ("Behind, at an angle, never level. Where do you stand?", "Detrás, en ángulo, nunca en línea. ¿Dónde te pones?"),
           ("THE SECOND DEFENDER", "EL SEGUNDO DEFENSOR"), [("Behind your teammate", "Detrás de tu compañero"), ("At an angle, never level", "En ángulo, nunca en línea")],
           ("Do you stand level or behind your teammate?", "¿Te pones en línea o detrás de tu compañero?"))
    return E
