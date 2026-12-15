"""EP050 · football · Carry It Into Space (2027-W06)."""
from epkit import *

def build():
    E = Ep("EP050", "football", "2027-W06", "2027-02-10",
      title=("Nobody Pressing You? Carry It", "¿Nadie te presiona? Conduce"),
      brand=("PITCH IQ · CARRY", "PITCH IQ · CONDUCCIÓN"),
      hook=("Space in front, no pressure. And he passes it sideways. Why?", "Espacio adelante, sin presión. Y la pasa al costado. ¿Por qué?"),
      cta=("Pass early or carry until someone comes?", "¿Pasas rápido o conduces hasta que alguien salga?"),
      objective=("When unpressured with space ahead, carry the ball forward until a defender steps out, then pass to the player he left", "Si nadie te presiona y hay espacio, conducir hacia adelante hasta que un defensor salga, y pasar al jugador que dejó libre"),
      problem="The centre-back has space and no pressure but passes sideways straight away; nothing is gained and the press shifts across.",
      solution="He carries the ball into the space; when a midfielder steps out to stop him, he passes to the teammate that midfielder just left.",
      takeaway="Carry until someone comes; then pass to the one he left.",
      fmt="error / rewind / solution", category="build-up / decision making", difficulty="intermediate", score=4.2,
      hypothesis="Decision lesson for defenders on the ball: does 'why pass sideways?' resonate with centre-backs?",
      risk_notes="Carrying is right only with space and no pressure; the VO says so. No turnover or goal shown.",
      key=["A4", "D8", "A8"],
      research=[
        "Consejo de comunidad r/bootroom (fuente 1): si tienes espacio y ninguna opción clara al recibir, conduce hacia el espacio hasta que alguien salga a presionarte, y entonces elige el pase.",
        "Reel 'Dribbling into space explained' (fuente 2): conducir hacia el espacio para atraer a un rival.",
        "Deducción didáctica: el defensor que sale a frenar al conductor deja libre a su marca; ese es el pase.",
      ],
      sources=[("r/bootroom — When to dribble and when to pass", "https://www.reddit.com/r/bootroom/comments/6ybiwr/when_to_dribble_and_when_to_pass_how_to_not_feel/", "Dribble into space until someone pressures you, then pick a pass (community advice)."),
               ("Instagram reel — Dribbling into space explained", "https://www.instagram.com/reel/DY2ITxJCebh/?hl=en", "Carrying into space to draw an opponent.")],
      assumptions=["Salida en campo propio, ataque hacia +x."],
      glossary=[("carry", "conducir"), ("unpressured", "sin presión"), ("step out", "salir (a presionar)"), ("draw a defender", "atraer a un defensor")],
      vo_notes_en=["S6: 'then pass to the one he left' slowly."], vo_notes_es=["S6: 'y pasa al que dejó libre' despacio."],
      handoff=["S3: A4 pasa de inmediato a A5; D9 se desplaza y presiona a A5. Congelar.",
               "S5: A4 conduce al espacio; D8 sale a frenarlo y deja a A8; pase a A8 libre. Congelar en la recepción."],
      qa=["S5: D8 visibly leaves A8 to step out", "Pass lane to A8 clear of D8", "No goal shown"],
      pub={"en": dict(titles=["Nobody pressing you? Carry it", "Space ahead, no pressure, and he passes sideways"],
                      desc="With space ahead and nobody pressing, an early sideways pass gains nothing. Carry the ball into the space until a defender steps out to stop you, then pass to the teammate he just left.",
                      cover="NO PRESSURE? / *carry it*", tags=["#football", "#soccer", "#footballtactics", "#buildup", "#soccercoaching", "#footballiq"]),
           "es": dict(titles=["¿Nadie te presiona? Conduce", "Espacio, sin presión... y la pasa al costado"],
                      desc="Con espacio adelante y sin presión, un pase lateral inmediato no gana nada. Conduce hacia el espacio hasta que un defensor salga a frenarte, y pasa al compañero que dejó libre.",
                      cover="¿SIN PRESIÓN? / *conduce*", tags=["#fútbol", "#tácticadefútbol", "#salidajugando", "#conducción", "#entrenadordefútbol", "#inteligenciatáctica"])},
      social={"en": dict(ig="Space in front, no pressure. And he passes it sideways. Why? ➡️\n\n🔴 Pass sideways straight away → nothing gained, the press shifts\n🟢 Carry into the space → a defender steps out → pass to the one he left\n\nCarry until someone comes.",
                         tt="No pressure? ➡️ Carry it.", yt="Nobody pressing you? Carry it ⚽",
                         pin="Centre-backs: pass early or carry? 👇"),
              "es": dict(ig="Espacio adelante, sin presión. Y la pasa al costado. ¿Por qué? ➡️\n\n🔴 Pase lateral inmediato → no ganas nada, la presión se acomoda\n🟢 Conduce al espacio → un rival sale → pasa al que dejó libre\n\nConduce hasta que alguien salga.",
                         tt="¿Sin presión? ➡️ Conduce.", yt="¿Nadie te presiona? Conduce ⚽",
                         pin="Centrales: ¿pasan rápido o conducen? 👇")})
    p = E.p
    p("A4", "A", "Centre-back (ON THE BALL)", "Central (CON BALÓN)", 30, 40); p("A5", "A", "Centre-back", "Central", 30, 62)
    p("A6", "A", "Holding midfielder", "Volante de contención", 40, 54); p("A8", "A", "Central midfielder", "Interior", 52, 34)
    p("D9", "D", "Forward", "Delantero", 48, 52); p("D10", "D", "Midfielder on A6", "Volante sobre A6", 44, 56); p("D8", "D", "Midfielder on A8", "Volante sobre A8", 56, 38)
    E.setup(holder="A4", ball=(30.6, 40), cam_target=(42, 44), fov=56, cam_desc="High behind our centre-backs, ~24 m behind target, 24 m high, looking toward +x")
    E.scene("Hook: sideways", 3.5, ("WHY?", "¿POR QUÉ?"), ("Space in front, no pressure. And he passes sideways.", "Espacio adelante, sin presión. Y la pasa al costado."),
            [hl(0.2, "A4", 3.3)], [o(0.6, 3.5, "ground_zone_neutral", "SPACE", "ESPACIO", "polygon:(32,30)(46,30)(46,46)(32,46)")], move="slow push-in 5%", sfx=[(0.0, "low stadium ambience bed"), (3.2, "short riser 0.3 s")])
    E.scene("Setup: free ball", 3.5, ("THE SETUP", "EL PUNTO DE PARTIDA"), ("Nobody is pressing him. There's space ahead.", "Nadie lo presiona. Hay espacio adelante."),
            [hl(0.3, "A4", 3.0)], [o(0.4, 3.5, "label_chip_white", "NO PRESSURE", "SIN PRESIÓN", "A4")])
    E.scene("A · Pass sideways", 6.5, ("A · SIDEWAYS", "A · AL COSTADO"), ("He passes it sideways straight away. Nothing gained, and their forward just shifts across.", "La pasa al costado enseguida. No gana nada, y su delantero solo se acomoda."),
            [ball(0.6, "A4", "pass_ground", "A5", 0.8), mv(0.6, "D9", (38, 58), 1.4, "shift_and_press"), freeze_at(2.0, 4.5, "A5 pressed, no progress.")],
            [o(0.6, 1.4, "pass_line_solid_white", "", "", "A4->A5"), o(2.0, 6.5, "red_x_icon_and_ring", "NOTHING GAINED", "NADA GANADO", "A5")],
            transition="rewind_effect", sfx=[(0.6, "pass"), (2.0, "freeze click + short negative tone")])
    E.rewind(risk="Must end in the exact S2 state.")
    E.scene("B · Carry it", 8.0, ("B · CARRY", "B · CONDUCE"), ("Now he carries it into the space. A midfielder steps out to stop him, so he passes to the player that midfielder left.", "Ahora conduce hacia el espacio. Un volante sale a frenarlo, y pasa al jugador que ese volante dejó."),
            [mv(0.2, "A4", (42, 38), 1.6, "carry_into_space"), mv(0.5, "D8", (48, 39), 1.2, "step_out"), mv(1.0, "A8", (55, 30), 0.8, "move_away"),
             ball(1.9, "A4", "pass_ground", "A8", 0.6), freeze_at(2.6, 5.4, "A8 free, facing forward.")],
            [o(0.2, 1.8, "run_line_dashed_blue", "CARRY", "CONDUCE", "A4 path"), o(1.9, 2.5, "pass_line_solid_white", "", "", "A4->A8"),
             o(2.6, 8.0, "label_chip_green_check", "THE ONE HE LEFT", "EL QUE DEJÓ", "A8")],
            transition="flash_to_freeze", sfx=[(1.9, "pass"), (2.6, "freeze click")])
    E.still("Why: someone has to come", 6.0, ("WHY", "POR QUÉ"), ("If you carry it, someone has to come. Whoever comes leaves a teammate free.", "Si conduces, alguien tiene que salir. El que sale deja libre a un compañero."),
            of=5, at=1.6, events=[hl(0.2, "D8", 5.5)], overlays=[o(0.2, 6.0, "arrow_orange", "STEPS OUT", "SALE", "D8"), o(1.2, 6.0, "label_chip_white", "FREE", "LIBRE", "A8")],
            transition="dark_dissolve_0.4s", sfx=[(0.0, "freeze click + ambience ducks -12 dB")])
    E.rule(5.0, ("Carry until someone comes, then pass to the one he left. Your call?", "Conduce hasta que alguien salga y pasa al que dejó. ¿Qué haces?"),
           ("CARRY IT", "CONDUCE"), [("No pressure? Carry it", "¿Sin presión? Conduce"), ("Pass to the one he left", "Pasa al que dejó libre")],
           ("Pass early or carry until someone comes?", "¿Pasas rápido o conduces hasta que alguien salga?"))
    return E
