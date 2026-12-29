import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from docslib import build_docs
HDR = {
 "en": dict(title="EP003 — Scan Before You Receive · script_EN.md", lang="English (international). 'Scan' / 'check your shoulder'.",
            hook="The ball's coming. Where's the pressure you can't see? (0–3.5 s)", cta="On-screen: 'What would you check before the pass?' (Codex W51 calendar). The spoken close is the rule.",
            notes=["Tone: calm coach. S2 not mocking: the mistake is normal.",
                   "Pace ~150 wpm. 'Pressure here. Space there.' = two short beats synced to the on-screen markers.",
                   "Never say left/right: A6 faces his own goal, so it would be ambiguous.",
                   "Research line: say 'linked', not 'proved' or 'makes'. Do not read the citation aloud."]),
 "es": dict(title="EP003 — Escanea antes de recibir · script_ES.md", lang="Español latinoamericano neutro (tuteo). 'Escanear' / 'mirar por encima del hombro'.",
            hook="Llega el balón. ¿Dónde está la presión que no ves? (0–3.5 s)", cta="En pantalla: '¿Qué mirarías antes del pase?' (calendario W51 de Codex). El cierre hablado es la regla.",
            notes=["Tono: entrenador tranquilo. En S2 no burlarse: el error es normal.",
                   "Ritmo ~150 ppm. 'Presión aquí. Espacio allá.' = dos golpes cortos sincronizados con los marcadores.",
                   "No decir izquierda/derecha: A6 mira hacia su propio arco y sería ambiguo.",
                   "Frase del estudio: 'asoció', no 'demostró'. No leer la cita en voz alta."]),
}
risks = {
 "S1": "El cono de visión debe ser legible en móvil (blanco al 25% de opacidad).",
 "S2": "La cabeza de A6 no gira nunca. D8 nunca entra en su cono antes del robo.",
 "S3": "El rewind termina exactamente en el estado inicial de S2.",
 "S4": "Los tres giros de cabeza son la clave visual: ≥ 0.3 s y ≥ 60°. El pase y la presión deben ser idénticos a S2.",
 "S5": "No mostrar remate ni gol: la lección es el giro y el pase adelante.",
 "S6": "El dato del estudio es una asociación con efecto pequeño. El chip de fuente debe verse al menos 3 s.",
 "S7": "La tarjeta ES es más larga: revisar el ajuste de línea.",
}
build_docs(sys.argv[1], HDR, risks, ["A4", "A6", "D8", "A10", "D6", "D5", "A9"], "# EP003 — Scan Before You Receive / Escanea antes de recibir")
print("ok")
