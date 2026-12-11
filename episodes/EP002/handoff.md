# EP002 · handoff.md — para Google Antigravity

**Episodio:** EP002 · Overlap vs. Underlap / Desdoblamiento exterior vs. interior · v01
**Estado:** borrador; el registro sigue en PLANNED hasta que Codex revise el calendario W51. Luego SCRIPT_READY y aprobación de Juan. **No producir el render final hasta SCRIPT_APPROVED.** Al aprobarse, seguir `03_ANTIGRAVITY_PRODUCTION.md`.

## Archivos
- `episodes/EP002/production.json`: **fuente de verdad** (posiciones, eventos, overlays, VO, cues, QA). Pasa `validate_production` del repo.
- `episodes/EP002/storyboard.md`: el mismo contenido en tablas, generado desde el JSON.
- `episodes/EP002/script_EN.md`, `script_ES.md`: textos literales de locución.
- `episodes/EP002/research.md`: verificación táctica y fuentes.
- `episodes/_tools/ep002_gen.py` + `ep002_docs.py`: regeneran el JSON y los documentos. Cambiar la jugada ahí, no a mano.

## Instrucciones de producción
1. Una animación maestra de 35.0 s, 30 fps, 1080×1920. EN y ES comparten la animación; cambian VO, subtítulos, rótulos, tarjeta y miniatura.
2. **Comparación justa:** S3 (versión A) y S5 (versión B) empiezan en el estado EXACTO de S2. S4 reproduce S3 en reversa (~4x) y termina en `restore_state_at_end`.
3. Mismo encuadre de cámara al inicio de S3 y S5. Misma música en ambas versiones (ninguna debe parecer "la buena").
4. **A · overlap:** A2 pasa por FUERA de A7 (por (70,92)). **B · underlap:** A2 pasa por DENTRO de A7, por el canal entre D3 y D5. Revisar en el render que el lado sea inequívoco.
5. No mostrar gol en ninguna versión. Congelar en 11.3 s (A) y 21.2 s (B).
6. **S6:** congelado de B en 18.0 s con fantasmas al 35 % (sin sombra) de A7, D3 y A2 en su posición de A a los 7.8 s (`ghost_positions`). Icono de puerta verde donde D3 NO está.
7. Interpolar con easing suave; nada se teletransporta. El poseedor del balón solo cambia con pase o recepción.
8. Subtítulos provisionales: re-alinear con la voz real. Máximo 2 líneas, ≤ 42 caracteres por cue, zona segura y 250–1500 px. Palabra clave coloreada (estilo de la referencia).
9. Si una locución no cabe en su escena, avisar a Claude/Juan para reescribir la frase. No mover eventos.

## Dependencias y licencias (bloquean el render final)
- Voz EN/ES, música, SFX y tipografía: **PENDIENTES**, documentar en `licenses/`.
- Material fantasma (35 %) e icono de puerta: crear en `engine/` (original).
- Prohibido: retransmisiones, escudos, jugadores reales, voces o música de terceros.

## Criterios de aceptación (QA)
- Todos los `qa_checks` de `production.json` en verde.
- A2 detrás del balón en 7.8 s y 18.0 s; A9 detrás del balón al centro (10.2 s).
- Ni un texto del otro idioma en cada versión.
- Audio −14 LUFS integrados, pico real ≤ −1.5 dBTP.
- Entregables en `renders/EP002/`: `EP002_EN_v01.mp4`, `EP002_ES_v01.mp4`, `.srt` por idioma, `thumbnail_EN.png`, `thumbnail_ES.png`, `qa_report.md`, `manifest.json`.

## Riesgos
- S4 dura 2 s: el reinicio a ~4x puede marear. Alternativa aceptable: corte con destello + chip "SAME START / MISMO INICIO", siempre que el estado final sea idéntico.
- El rótulo ES "DESDOBLAMIENTO EXTERIOR" es largo; usar 2 líneas o reducir el cuerpo.
