# Análisis del video piloto `references/ep01-third-man-run_final.mp4`

Nota de Claude (creativo), 2026-12-11. Sirve de referencia de estilo para EP002 en adelante. **No modifica EP001**, que Juan ya tiene terminado (guion y videos EN/ES).

| Archivo | Acceso | Verificado | No verificado |
|---|---|---|---|
| `references/ep01-third-man-run_final.mp4` (video propio de referencia, en el repo; SHA256 coincide con `references/SHA256SUMS`) | **Sí**, fotogramas (1 por segundo + cuadro completo a 16 s) y medición de audio con ffmpeg. 2026-12-11. | 33.784 s, 1080×1920, 30 fps, H.264 + AAC estéreo 48 kHz. Subtítulos quemados en inglés (leídos en pantalla, ver §2). Audio continuo hasta 32.6 s, luego 1.2 s de silencio; volumen medio −24.5 dB, pico −6.1 dB. | El contenido del audio (voz, música, licencias): **no transcrito ni escuchado**; no hay ASR en este entorno. |

## Diagnóstico

**Lo que muestra el video (observado):**

| Tiempo aprox. | Chip de sección | Subtítulo en pantalla (literal) | Imagen |
|---|---|---|---|
| 0–6 s | THE MISTAKE | "You've got the ball at center-back, and your midfielder is tightly marked. If you force the direct pass anyway…" | Cámara alta, central con aro amarillo "YOU", rival con anillos rojos "MARKER", línea roja discontinua del pase |
| 6–9 s | THE MISTAKE | "their marker jumps it, steals it, and buries the counter." | Banner rojo "INTERCEPTED!", luego "GOAL CONCEDED", cámara sigue la contra hasta el arco propio |
| 9–11 s | REWIND | "Let's rewind." | Chip "REWIND" centrado, imagen desaturada |
| 11–20 s | THE FIX · 3RD MAN | "This time, skip the marked man. Fire a firm vertical pass straight into your striker's feet. Their defender drops in, and your midfielder glides into open space." | Etiquetas "STRIKER (BOUNCE)", "DRAWN IN", "OPEN POCKET" (zona verde circular), badge "1" sobre la línea del pase |
| 20–24 s | THE FIX · 3RD MAN | "One-touch layoff to the third man— facing forward, completely free." | "THIRD MAN", "1-TOUCH LAYOFF" |
| 24–26 s | THE FIX · 3RD MAN | "He slips the winger through… and finishes." | Banner "GOAL! · 3RD MAN FINISH". Quien remata es el extremo, no el tercer hombre |
| 26–34 s | KEY PRINCIPLE | "Don't pass to the marked man. Bounce it to unlock the third man. Clean! One more for your next match." | Diagrama congelado: "1 · BOUNCE", "2 · LAYOFF", "3RD MAN FREE" |

Estilo: chip de marca "PITCH IQ · 11v11" + chip de sección arriba a la izquierda; subtítulos blancos gruesos centrados con palabras clave coloreadas (rojo en el error, amarillo/verde en la solución); equipos amarillo/negro vs azul; jugadores low-poly pequeños; banners de estado arriba ("INTERCEPTED!", "GOAL CONCEDED").

**Fortalezas que conservamos:**
- Estructura error → rewind → solución → principio. Funciona y es fácil de seguir.
- Chip de sección por bloque (THE MISTAKE / REWIND / THE FIX / KEY PRINCIPLE): orienta al espectador. **Lo adoptamos en EP002 y EP003 (overlay `section_chip_top_left_2`).**
- Etiquetas de rol sobre los jugadores y zona verde de "espacio libre".
- Subtítulos con palabra clave coloreada: se propone a Antigravity como estilo de subtítulo (ver handoff).

**Oportunidades de mejora (observadas):**
1. **Encuadre:** en casi todo el video, la franja superior (~20–25 % de la altura) muestra tribunas y árboles. En vertical ese espacio vale mucho. Proponemos cámara más inclinada para que la cancha llene el cuadro y los jugadores se vean más grandes en el móvil.
2. **Jugadores pequeños:** las etiquetas son legibles, pero las figuras y el balón son pequeños. Pedimos ≥ 26 px de alto de texto y aros más gruesos.
3. **Sin "por qué":** el video muestra el qué, pero no se detiene en la causa (el marcador mira el balón y la carrera pasa a su espalda). Los episodios nuevos añaden un freeze con la causa.
4. **El remate lo hace otro jugador** (el extremo), lo que diluye la idea "el tercer hombre llega libre".
5. **Hook:** el video empieza explicando ("You've got the ball…"). Preferimos abrir con una pregunta o afirmación que cree tensión.
6. **Cierre "Clean! One more for your next match."** es ambiguo como CTA. Usamos una regla de una línea + CTA claro.
7. **Bilingüe:** la referencia es solo en inglés; los episodios nuevos usan una línea temporal maestra con EN y ES.

