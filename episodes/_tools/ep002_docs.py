import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from docslib import build_docs
HDR = {
 "en": dict(title="EP002 — Overlap vs. Underlap · script_EN.md", lang="English (international). 'Football' context; 'full-back', 'winger'.",
            hook="Same teammate. Two very different runs.", cta="Spoken + on-screen: 'Save this for your next game.' (from the Codex calendar seed).",
            notes=["Tone: calm coach, curious. The two versions (A and B) must sound equally positive: neither run is 'the wrong one'.",
                   "Pace ~150 wpm. Slight pause at each colon ('Go around him: that's the overlap.').",
                   "Pronunciation: 'underlap' = UN-der-lap.",
                   "'Their full-back' = the opponent defender (D3); 'your full-back' = our runner (A2). Stress 'their' in S2 and S5."]),
 "es": dict(title="EP002 — Desdoblamiento exterior vs. interior · script_ES.md", lang="Español latinoamericano neutro (tuteo; 'arco', 'balón', 'lateral', 'extremo').",
            hook="El mismo compañero. Dos desmarques muy distintos.", cta="Hablado + en pantalla: 'Guárdalo para tu próximo partido.' (del calendario semilla de Codex).",
            notes=["Tono: entrenador tranquilo. Las dos versiones (A y B) suenan igual de positivas: ninguna es 'la incorrecta'.",
                   "Ritmo ~150 ppm. Pausa breve en cada dos puntos.",
                   "Pronunciación: 'desdoblamiento' = des-do-bla-MIEN-to.",
                   "'Su lateral' = el defensor rival (D3); 'tu lateral' = nuestro corredor (A2). Acentuar 'su' en S2 y S5.",
                   "Términos: 'por fuera' / 'por dentro' en rótulos cortos; 'desdoblamiento exterior/interior' en la voz y el título."]),
}
risks = {
 "S1": "Las dos flechas fantasma no deben parecer pases: líneas discontinuas blancas, sin balón.",
 "S3": "A2 debe pasar POR FUERA de A7 (y mayor que A7) y por detrás del balón en 7.8 s (fuera de juego). No mostrar gol.",
 "S4": "El reinicio debe terminar en el estado exacto de S2. Si hay deriva, la comparación A/B deja de ser justa.",
 "S5": "A2 debe pasar POR DENTRO de A7 (y menor que A7). El hueco entre D3 y D5 debe verse claramente (~19 m). No mostrar gol.",
 "S6": "Los fantasmas de la versión A al 35% de opacidad y sin sombra, para que no se confundan con jugadores reales.",
 "S7": "La tarjeta ES es más larga: revisar el ajuste de línea.",
}
build_docs(sys.argv[1], HDR, risks, ["A7", "A2", "D3", "D5", "D7", "A9", "A8"], "# EP002 — Overlap vs. Underlap / Desdoblamiento exterior vs. interior")
print("ok")
