# EP002 — Overlap vs. Underlap / Desdoblamiento exterior vs. interior · research.md

Estado: **SCRIPT_READY v02 (2026-12-11)**, sobre el calendario W51 revisado por Codex (planning_status REVIEWED, PR #4). Pendiente de la aprobación de Juan. Canales: football-en + football-es (una animación maestra, EN y ES).

Concepto del calendario (Codex W51). Hook v02 (Codex): EN "Outside or inside? Which run changes his choice?" / ES "¿Por fuera o por dentro? ¿Cuál cambia su decisión?". CTA v02 (Codex): "Which lane would you choose?" / "¿Qué espacio elegirías?". Concepto original de la semilla: *Same teammate, two very different runs* · formato comparación A/B · objetivo: distinguir el desmarque exterior del interior · regla: elegir la carrera según el espacio disponible.

## 1. Referencias y formato

- **Video piloto `references/ep01-third-man-run_final.mp4`** (analizado en `episodes/_notes/reference-ep01-analysis.md`): se adopta el chip de sección, las etiquetas de rol y la zona verde de espacio. Se evita lo que mejoramos allí: cámara con mucha tribuna, jugadores pequeños y ausencia de un "por qué".
- **Estudio de referentes del proyecto** (`research/estudio-referentes_2026-12-11.md` en los archivos del proyecto): duración objetivo de 25–35 s. No se vio ningún reel ajeno sobre este tema en esta sesión; no se afirma nada sobre cómo lo tratan otros perfiles.
- **Diferenciación:** muchos videos explican el overlap y el underlap por separado o como dos movimientos "buenos". EP002 los compara **desde el mismo estado exacto** (reinicio en S4) y enseña **quién decide**: el lateral rival. La regla no es "haz overlap" o "haz underlap", sino "lee dónde está su lateral".

## 2. Verificación táctica

**Definiciones (fuentes 1–3):**
- *Overlapping run / desdoblamiento exterior:* un compañero corre por **fuera** del jugador con balón.
- *Underlapping run / desdoblamiento interior:* un compañero corre por **dentro** del jugador con balón, entre el lateral y el central rival.
- Ambos buscan superioridad en la banda y obligan a un defensor a decidir entre dos atacantes (fuente 2). El underlap suele ser menos visible para el defensor y deja al corredor más cerca del arco y en mejor ángulo para pase o remate; el overlap ofrece amplitud y centro (fuente 2).
- Coaches' Voice (fuente 4): en una sobrecarga, la calidad del pase (peso, ángulo, momento) decide si el corredor puede controlar sin frenar; y el defensor usa la banda como "un defensor más". Por eso en EP002 el pase del overlap va al espacio, delante del corredor.
- Coaches' Voice sobre los half-spaces (fuente 5): los interiores y laterales atacan el carril interior cuando los extremos fijan la banda. Es el contexto del underlap.

**Cómo se aplica en EP002 (simulación, no jugada real):**
- **Mismo estado inicial (S2):** A7 (extremo) con balón en (70,84). D3 (lateral rival) en (76,85). A2 (nuestro lateral) en (60,88). D5 (central rival) en (82,62).
- **A · overlap (S3):** A7 conduce hacia adentro y **D3 lo sigue**. La banda queda vacía. A2 corre por fuera (y > y de A7) y recibe en (82,93). En el pase (7.8 s), A2 está en x≈74.1 y el balón en x=75: **detrás del balón → no hay fuera de juego** (IFAB, Regla 11). Centro rasante al primer palo; congelado antes de cualquier resultado.
- **B · underlap (S5):** A7 conduce hacia la banda y **D3 sale con él**. Se abre un canal de ~19 m entre D3 y D5. A2 corre por dentro (y < y de A7) y recibe en (83,75). En el pase (18.0 s), A2 está en x≈72.9 y el balón en x=74: detrás del balón → habilitado. Pase atrás (cutback) para A8; congelado antes de cualquier resultado.
- **Velocidades** (las calcula el generador): carreras de A2 de 8.3 y 8.0 m/s (sprint), pases de 10–22 m/s, defensores de 2.6–7 m/s. Realistas para fútbol adulto.
- **Límites que decimos:** "You don't pick the run first" / "No eliges el desmarque antes". No es una regla absoluta: también cuentan el pie hábil, la ayuda del central y el volante que sigue al corredor. El video no promete gol.

**Glosario EN/ES**

| EN | ES (LatAm neutro) | Nota |
|---|---|---|
| overlap / overlapping run | desdoblamiento exterior, pasar por fuera | "desdoblamiento" es el término habitual en contenido táctico en español (p. ej. el título "Desdoblamientos de lateral: cuándo ir por fuera y cuándo por dentro", fuente 6, usado solo como evidencia de uso) |
| underlap / underlapping run | desdoblamiento interior, pasar por dentro | |
| full-back | lateral | |
| winger | extremo | |
| channel / gap | canal / hueco | |
| cutback | pase atrás (al borde del área) | |
| touchline | línea de banda | |

## 3. Fuentes (consultadas 2026-12-11)

1. Soccer Coach Weekly, "Overlapping Run / Underlapping Run". https://www.soccercoachweekly.net/tactics/overlapping-run-underlapping-run/
2. Tactical Football Analysis (Phillip le Roux), "Overlapping Vs Underlapping Runs In Football, Explained", publicado 31 oct 2026, modificado 1 nov 2026. https://tacticalfootballanalysis.com/tactical-theory-overlapping-and-underlapping-runs-tactical-analysis-tactics/
3. Sport Session Planner, "Overlap, Underlap, Blindside Run and Thirdman Run" (definiciones por fuera / por dentro). https://www.sportsessionplanner.com/s/iAnci/Overlap-Underlap-Blindside-Run-and-Thirdman-Run..html?interface=en
4. The Coaches' Voice, "Overloads: football tactics explained". https://learning.coachesvoice.com/cv/overloads-football-tactics-explained-guardiola-liverpool-messi/
5. The Coaches' Voice, "The half-spaces: football tactics explained". https://learning.coachesvoice.com/cv/half-spaces-football-tactics-explained/
6. YouTube Short "Desdoblamientos de lateral: cuándo ir por fuera y cuándo por dentro" (solo el título, como evidencia de uso del término; no se vio el video). https://www.youtube.com/shorts/F6KeYHEswQM
7. IFAB, Laws of the Game, Law 11 Offside. https://www.theifab.com/laws/latest/offside/
8. The FA, "In possession and on the move: how running off the ball is the engine behind great attacks" (fuente del calendario de Codex). https://community.thefa.com/coaching/b/insights-analysis-blogs/posts/in-possession-and-on-the-move-how-running-off-the-ball-is-the-engine-behind-great-attacks

Las fuentes 1, 3 y 6 se leyeron solo como fragmento de búsqueda; la 2 como resumen de la página. La 8 la aportó Codex en el calendario W51.

## 4. Derechos y supuestos

- Animación, jugada y textos originales. Sin clubes, escudos, jugadores reales ni metraje.
- Voz, música, SFX y tipografía: **pendientes de licencia**; no se inventa ninguna ruta.
- El CTA v02 "Which lane would you choose?" / "¿Qué espacio elegirías?" viene del calendario W51 de Codex (sustituye al CTA de la semilla).
