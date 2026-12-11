# EP001 — Third-Man Run / El tercer hombre · research.md

Estado: **borrador v02 (2026-12-11), pendiente de la revisión del calendario W51 por Codex.** El registro sigue en PLANNED; pasa a SCRIPT_READY cuando el calendario esté en REVIEWED. Después, aprobación de Juan.

Cambios v02 frente a v01: análisis real del video de referencia (§1–2), chip de sección por bloque (como en la referencia), adaptación de `production.json` al contrato del repo (coordinate_system como texto, assets como lista, `duration_sec` en todos los eventos, `actor_id: null` en eventos de sistema, overlays recortados por escena, gol dentro del rango 0–100). La jugada, los tiempos y los textos no cambian.

## 1. Referencias analizadas y bloqueos

| Referencia | Acceso real | Qué se verificó | Qué NO se verificó |
|---|---|---|---|
| `references/ep01-third-man-run_final.mp4` (video propio de referencia, en el repo; SHA256 coincide con `references/SHA256SUMS`) | **Sí**, fotogramas (1 por segundo + cuadro completo a 16 s) y medición de audio con ffmpeg. 2026-12-11. | 33.784 s, 1080×1920, 30 fps, H.264 + AAC estéreo 48 kHz. Subtítulos quemados en inglés (leídos en pantalla, ver §2). Audio continuo hasta 32.6 s, luego 1.2 s de silencio; volumen medio −24.5 dB, pico −6.1 dB. | El contenido del audio (voz, música, licencias): **no transcrito ni escuchado**; no hay ASR en este entorno. |
| Reel de @tukitelocuenta, "Doble 5 en fútbol 11" (instagram.com/reels/Dgc2K0ghOjO), revisado 2026-12-11 | Sí, fotogramas (sin audio) | 31.7 s, 9:16. Cámara 3D alta tipo transmisión, que sigue el balón. Jugadores low-poly en 2 colores. Rótulo sobre el jugador del espectador ("VOS", "TU COMPAÑERO"). Chip arriba a la izquierda ("FÚTBOL 11"). Subtítulo blanco grueso con sombra en el tercio inferior, frases de 3–5 palabras. Narración en segunda persona (deducida de los subtítulos). | Audio, música, voz. |
| Perfil @ojo.tactico (portadas de la cuadrícula), revisado 2026-12-11 | Sí, solo portadas | Portadas con titular de 2 tonos (blanco + palabra clave resaltada en verde), fondo oscuro, un jugador 3D con foco/halo, sticker amarillo con frase corta. Una portada usa **cono de visión** ("Los mejores MIRAN ANTES de recibir"). Mezcla animación 3D y video real de entrenamiento. | Contenido de los reels, audio. |

Uso: solo principios de formato. No se copian guiones, gráficos, marcas, nombres de cuenta ni audio.

## 2. Diagnóstico de la referencia ep01 (con evidencia de fotogramas)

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
- Chip de sección por bloque (THE MISTAKE / REWIND / THE FIX / KEY PRINCIPLE): orienta al espectador. **Lo adoptamos en EP001–EP003 (overlay `section_chip_top_left_2`).**
- Etiquetas de rol sobre los jugadores y zona verde de "espacio libre".
- Subtítulos con palabra clave coloreada: se propone a Antigravity como estilo de subtítulo (ver handoff).

**Oportunidades de mejora (observadas):**
1. **Encuadre:** en casi todo el video, la franja superior (~20–25 % de la altura) muestra tribunas y árboles. En vertical ese espacio vale mucho. Proponemos cámara más inclinada para que la cancha llene el cuadro y los jugadores se vean más grandes en el móvil.
2. **Jugadores pequeños:** las etiquetas son legibles, pero las figuras y el balón son pequeños. Pedimos ≥ 26 px de alto de texto y aros más gruesos.
3. **Sin "por qué":** el video muestra el qué, pero no se detiene en la causa (el marcador mira el balón y la carrera pasa a su espalda). EP001 añade el freeze S7 con cono de visión.
4. **El remate lo hace otro jugador** (el extremo), lo que diluye la idea "el tercer hombre llega libre". En EP001 el que recibe de frente es el protagonista y no hace falta mostrar más pases.
5. **Hook:** el video empieza explicando ("You've got the ball…"). EP001 abre con una afirmación que crea tensión: "Ese pase parece libre. No lo está."
6. **Cierre "Clean! One more for your next match."** es ambiguo como CTA. Usamos una regla de una línea + CTA claro.
7. **Bilingüe:** la referencia es solo en inglés. EP001 mantiene una línea temporal maestra con EN y ES.

**Diferenciación frente a otros perfiles:** según el estudio de referentes del proyecto (`research/estudio-referentes_2026-12-11.md`), @ojo.tactico publicó un reel sobre el tercer hombre el 4 de diciembre. EP001 se diferencia porque abre con el error y el rewind, explica el porqué con un freeze y un cono de visión, y le habla al jugador amateur. El mismo estudio indica que los mejores reels duran entre 25 y 35 s, por eso EP001 dura 35 s. No vi ese reel; el dato viene del estudio.

## 3. Verificación táctica

**Definición de trabajo (síntesis de fuentes):** el movimiento del tercer hombre es una combinación entre tres jugadores. A pasa a B, y B, normalmente al primer toque, juega para C, que ya estaba en carrera hacia un espacio al que A no podía llegar con un pase directo.

- La FIFA lo divide en 4 fases: pase inicial, pase de descarga (bounce pass), carrera sin balón al espacio y pase final. Destaca que el tercer jugador recibe **de frente al arco rival**, que la carrera debe ser **"well-timed but unseen"** y que la descarga debe hacerse con pocos toques, idealmente de primera.
- Coaches' Voice: sirve para encontrar a un jugador que no se puede alcanzar con un pase directo. Funciona cuando un rival sale de su posición atraído por el balón y deja un espacio.
- The Football Analyst: los defensores tienden a fijarse en el balón y en los jugadores cercanos; la sincronización evita el fuera de juego; es un error frecuente mal-sincronizar la carrera, y un defensor inteligente puede anticiparla.

**Cómo se aplica en EP001 (simulación, no jugada real):**
- **Error (S2):** A4 intenta el pase directo a A8. D6 está goal-side y del lado del balón, dentro de la línea de pase. Intercepta. Es plausible: 16.3 m a 18 m/s, D6 recorre 5.2 m en 0.8 s.
- **Por qué funciona la solución (S4–S5):** A9 baja a recibir y **arrastra a D5** fuera de la línea defensiva. Eso abre un espacio entre D4 y D3. El pase de A4 a A9 tiene un carril libre (≥5 m de cualquier rival). D6 gira la cabeza hacia el balón, y A8 arranca a su espalda en el momento en que A4 golpea.
- **Fuera de juego:** cuando A9 descarga (16.65 s), A8 está en x≈56.5 y el balón en x=57. A8 está a la altura del balón o detrás, así que **no puede estar en fuera de juego** (Reglas de Juego IFAB, Regla 11: no hay posición de fuera de juego si el jugador no está más cerca de la línea de meta que el balón). Además está muy por detrás de la última línea defensiva (x≈70).
- **Velocidades revisadas** (generadas por el validador de production.json): pases de 18–19 m/s, descarga de 11 m/s, sprint de A8 de 7.8 m/s, conducción de 8 m/s y remate de 31.5 m/s. Todas son realistas para fútbol adulto.
- **Condiciones y límites que decimos o mostramos:** funciona si el pase inicial es firme al pie, la descarga es de primera y la carrera llega a tiempo. No es garantía. El gol de S6 ilustra la ventaja creada, y el guion no promete un resultado.

**Términos del glosario (revisados):**

| EN | ES (LatAm neutro) | Nota |
|---|---|---|
| third-man run | movimiento / desmarque del tercer hombre | "tercer hombre" es de uso común en la prensa táctica hispana |
| layoff / set / bounce pass | descarga | evitar "pared": una pared es A→B→A |
| into feet | al pie | |
| one-touch / first-time | de primera | |
| blind side | a la espalda (del marcador) | |
| marker | marcador | |
| centre-back | central / defensa central | |
| striker | delantero (centro) | |
| goal (target) | arco | se prefiere "arco" en LatAm frente a "portería" |
| ball | balón | neutro; "pelota" también es válido, pero se evita mezclar |

## 4. Fuentes (consultadas 2026-12-11)

1. FIFA Training Centre, "Third-player combinations", 8 Nov 2021. https://www.fifatrainingcentre.com/en/game/game-analysis/in-possession/third-player-combinations.php
2. The Coaches' Voice, "Third-man runs: football tactics explained", 13 Jan 2022. https://learning.coachesvoice.com/?p=53456
3. The Football Analyst, "Third-Man Runs – Football Tactics Explained", 3 Feb 2025 (modificado 2 Mar 2025). https://the-footballanalyst.com/?p=6750
4. The Coaches' Voice en español, "Espacios entre líneas: principales estructuras", 22 Ene 2024 (vocabulario ES: tercer hombre, pared, desmarque). https://es.coachesvoice.com/?p=57199
5. IFAB, Laws of the Game, Law 11 Offside (regla general; verificar en la versión vigente antes de publicar). https://www.theifab.com/laws/latest/offside/

## 5. Derechos y supuestos

- La animación, la jugada y los textos son una reconstrucción original. No hay clubes, escudos, jugadores reales ni metraje de retransmisiones.
- **Pendiente de licencia:** voz EN/ES (TTS con licencia comercial o locutor), música, efectos y tipografía. Nada está elegido todavía y no se ha inventado ninguna ruta.
- Supuesto: "PITCH IQ" no está verificado como marca (según el brief).
- El prototipo previo "The Overlap" (`videos/the-overlap_tactics_EN.mp4`) se hizo antes del brief, lleva "GOALSTYLE" y no forma parte de PITCH IQ.

## 6. Metodología audiovisual reutilizable (propuesta para todos los EP)

**Plantilla de 8 bloques (30–40 s)** — adaptable a A/B, pausa-y-predice, explicación o error/solución:

| # | Bloque | Duración | Función |
|---|---|---|---|
| 1 | Hook | 0–3 s | Pregunta o afirmación visible y dibujada sobre la cancha ("¿LIBRE?") |
| 2 | Problema / error | 3–5 s | Mostrar el fallo con consecuencia clara (rojo + icono X) |
| 3 | Rewind / reinicio | 2–2.5 s | Restaurar el estado exacto |
| 4 | Preparación | 4–5 s | Rótulos de roles y espacio (zona verde) |
| 5 | Ejecución | 3–4 s | Números 1-2-3, líneas de pase sólidas y de carrera discontinuas |
| 6 | Resultado | 4–5 s | Ventaja creada (el gol es opcional) |
| 7 | Por qué | 5 s | Freeze con la causa (cono de visión, línea, espacio) |
| 8 | Regla + CTA | 5–6 s | 3 pasos guardables, CTA suave |

**Lenguaje visual fijo:** equipo con balón azul #2F6BFF, rival naranja #FF7A1A, verde = solución, rojo = riesgo (siempre con icono). Pase = línea sólida blanca, carrera = línea discontinua (verde si es la clave), rival = flecha naranja. Rótulos en chip sobre la cabeza y números 1-2-3 en badge. Subtítulos de máximo 2 líneas y ~32 caracteres por línea, dentro de la zona segura (y 250–1500 px). Chip de marca arriba a la izquierda.

**Guion:** 65–100 palabras, segunda o tercera persona y frases cortas. Una idea, nunca dos. Cerrar con una regla de una línea. Cada idioma se escribe por separado sobre la misma línea temporal; si la voz no cabe, se reescribe la frase y no se mueve la jugada.

**Control de calidad:** cada `production.json` se genera y valida con un script (IDs, rangos, continuidad, rewind, velocidades, fuera de juego, cues). Se publica el reporte junto al JSON.
