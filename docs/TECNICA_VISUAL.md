# Técnica visual obligatoria: que el espectador señale la respuesta

Pedida por Juan el 2026-12-27 para todos los agentes. Origen: [guía de @Yanki3l en X](https://x.com/yanki3l/status/2136957480240292117), adaptada a PITCH IQ y SPORT IQ. Aplica desde EP013 a todo episodio sin guion aprobado. EP001–EP012 y los guiones ya aprobados no se modifican. No sustituye las compuertas de aprobación de `docs/OPERATIONS.md`.

**Idea central:** cada plano existe porque responde una pregunta que el plano anterior dejó abierta. El espectador ve la respuesta antes de que la voz la explique. Al final debe poder señalar con el dedo, en la última imagen, la respuesta a la primera.

## Las 12 reglas

1. **Respuesta dibujable.** Antes de escribir, contesta en una frase «¿qué tendría que ver para creerlo?». Si la frase no se puede dibujar, el concepto todavía no está listo.
2. **Dos fuentes por afirmación importante.** Guarda enlace y pasaje o figura de cada una. Las cifras llevan unidad y condiciones de medición. Si las fuentes discrepan, limita la explicación a lo demostrable. Separa lo comprobado de lo simplificado y rotula en pantalla lo exagerado o ilustrativo.
3. **Una referencia fija («la escalera»).** Elige algo del escenario que permita medir distancia, avance o tiempo: una línea del campo, una franja del césped, la marca donde se recibió el balón. Está anclada al suelo y sigue en cuadro mientras ocurre la acción. Si viaja con el jugador o la cámara, está mal.
4. **Una intriga visible («la larva»).** Muestra pronto lo que está en juego y mantenlo pendiente hasta el desenlace.
5. **Cada elemento entra cuando hace falta.** Primero se ve el obstáculo, después se quita lo que estorba. Si al quitar un plano la pregunta siguiente se entiende igual, prueba el montaje sin él.
6. **Tres viñetas antes de todo.** Se diseñan empezando por la tercera y se presentan así, cada una con una frase de voz debajo: (1) la pregunta, (2) el obstáculo, sin cambiar de lado, (3) la prueba.
7. **Comparar es cambiar una sola cosa.** En un A/B se conservan cámara, escala, trayectoria inicial y velocidad. Cambia solo la variable que se enseña. La acción termina antes de que la voz explique por qué salió distinto.
8. **El instante clave se repite.** Si el contacto o la decisión dura un instante, rebobina hasta justo antes y repítelo a cámara lenta, con posiciones intermedias calculadas y la reacción del otro extremo en cuadro.
9. **Las líneas llegan después del movimiento.** Deja que la acción llegue al contacto, congela y dibuja el recorrido sobre el camino que se acaba de ver. Retira la línea al reanudar. Reserva un color para lo que se sigue con la mirada.
10. **La mirada no salta en el corte.** Superpón el último fotograma de una toma y el primero de la siguiente; ajusta centro y tamaño del foco hasta que coincidan. En un zoom, el foco no se desplaza en pantalla.
11. **El sonido marca el contacto.** Voz, ambiente y efectos van en pistas separadas. El golpe cae en el primer fotograma de contacto y se deja extinguir. La voz explica solo lo que cuesta deducir mirando, y si revela el resultado antes de tiempo, se retrasa.
12. **Nada tapa la acción.** Subtítulos de una o dos líneas. Se revisa la toma entera con los controles del teléfono visibles y toda la trayectoria libre.

## Qué hace cada agente

### Codex (calendario)
En `production_notes` de cada episodio de `calendar.json`, y en `calendar.md`, añade cuatro líneas:
- `PREGUNTA:` lo que el espectador quiere resolver.
- `RESPUESTA DIBUJABLE:` la frase de la regla 1.
- `REFERENCIA FIJA:` la escalera de la regla 3.
- `VARIABLE:` lo único que cambia entre A y B, o `NINGUNA` si no hay comparación.

Entrega dos fuentes por afirmación importante. Descarta o reformula un concepto que no tenga respuesta dibujable.

### Claude (guiones y storyboard)
1. Abre `storyboard.md` con la sección **Tres viñetas**: dibujo, o esquema con posiciones y dirección del movimiento, y la frase de voz de cada una en los idiomas del episodio. Debajo: fuentes, simplificaciones y riesgo del plano más difícil. La aprobación del guion por Juan cubre también las viñetas; sin ella no hay producción.
2. Anota por toma: duración, encuadre, dónde empieza y termina la mirada, qué se mueve, qué queda fijo, qué se oye y por qué se corta. Sin motivo de corte, no hay corte.
3. Incluye en `handoff.md` el **ensayo de 4 segundos** del plano más difícil, por fotogramas a 30 fps, con el fotograma exacto del contacto.
4. En `production.json`, cada línea de recorrido (`overlay`) empieza en el contacto o después. Una línea de opción futura se rotula como opción. Añade a `qa_checks` la referencia fija, la variable única y la pregunta de comprensión.
5. Si estudias un video ajeno, anota qué mirabas antes de cada corte, qué descubriste después y qué quedó por resolver. Separa lo observado de lo propuesto y usa escenas propias.

### Antigravity (producción)
Orden obligatorio. Solo con guion aprobado se produce el video final; sin aprobación, la exportación sale igual de limpia (nunca DRAFT ni BORRADOR) y el manifiesto dice `PENDING_APPROVAL`. La apertura, el cierre y la revisión de entrega están en "Reglas de producción" de `03_ANTIGRAVITY_PRODUCTION.md`:
1. **Animática** con los dibujos, voz provisional y los sonidos que marcan el ritmo. Deja una pausa para que el espectador anticipe el resultado.
2. **Gris.** Plano general y detalle en una misma escena 3D, con escala, ejes y cámaras fijos. Resuelve los contactos sin materiales: un hueco entre pie y balón invalida el plano.
3. **Ensayo de 4 segundos** del plano más difícil a resolución final. Corrige brillos que borren bordes y texturas que parpadeen antes de renderizar el resto. En personas, compara silueta, proporciones y apoyos con grabaciones del gesto real; el pie de apoyo no patina.
4. **Render completo:** 1080 × 1920, 30 fps.
5. **Revisión:** entero sin sonido; después solo audio con la pantalla apagada; después a velocidad normal; por último, cuadro a cuadro en contactos, cortes y último segundo. Tras cada corrección, revisa las dos tomas vecinas.
6. **Prueba de comprensión:** alguien ve el video sin sonido y contesta la pregunta de la viñeta 1. Si falla, vuelve al plano de la prueba y repite. Un agente no puede inventar esa respuesta: si nadie lo vio, escribe `PENDIENTE: Juan` en `qa_report.md`.
7. **Entrega:** MP4 y SRT por idioma, proyecto editable, fuentes, y qué se corrigió y en qué segundo. Si falta una herramienta, entrega lo producido y detalla qué falta.

## Lista de control (copiar en el PR)
- [ ] Las tres viñetas existen y la tercera responde la primera
- [ ] La referencia fija está anclada al suelo y en cuadro durante la acción
- [ ] En el A/B cambia una sola variable
- [ ] Las líneas aparecen después del movimiento
- [ ] La voz no adelanta el resultado
- [ ] Golpes de sonido en el fotograma de contacto
- [ ] Trayectoria libre de textos y controles del teléfono
- [ ] Prueba sin sonido hecha por una persona, o marcada PENDIENTE

## Lo que adaptamos de la guía original
| La guía pide | Aquí se hace | Motivo |
|---|---|---|
| Voz en español y subtítulos en inglés | Fútbol: versiones EN y ES, cada una con voz y subtítulos en su idioma. Multideporte: solo EN | Contrato de canales del estudio |
| Revisar las viñetas antes de producir | Van dentro del paquete SCRIPT_READY que revisa Juan | Una sola aprobación de guion |
| Abrir con la pregunta | El titular desde el fotograma 0 es la pregunta de la viñeta 1 | Convive con la regla de crecimiento |

**Sin comprobar:** la guía cita segundos de un video tutorial adjunto y de dos ejemplos (bomba de agua, pájaro carpintero). No se pudo abrir ese material; las reglas salen del texto. Nadie debe afirmar que lo vio si no lo vio.

Ejemplo aplicado: [`docs/examples/EP020_tres_vinetas.md`](examples/EP020_tres_vinetas.md).
