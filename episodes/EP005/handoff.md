# EP005 · handoff.md — para Google Antigravity

**Episodio:** EP005 · Play-Action: One Step That Opens a Window · v01 · `american_football` · canal `multisport-en` · locales `EN`
**Estado:** SCRIPT_READY. **No producir el render final hasta que Juan lo pase a SCRIPT_APPROVED.** Al aprobarse, seguir `03_ANTIGRAVITY_PRODUCTION.md` y `docs/RENDER_MANIFEST.md`.

## Archivos (paquete multisport: 6 archivos, sin script_ES)
- `production.json`: **fuente de verdad** (contrato v3). Pasa `validate_production`.
- `storyboard.md`: tablas por escena, generadas desde el JSON.
- `script_EN.md`: texto literal de locución y subtítulos.
- `research.md`, `publishing.md`, `handoff.md`.
- Generadores: `episodes/_tools/ep005_gen.py` y `ep005_docs.py`. Cambiar la jugada ahí, no a mano.

## Instrucciones de producción
1. Una animación de 42.0 s, 30 fps, 1080×1920, cenital del campo (adaptador gridiron en `engine/`).
2. S5 empieza en el estado EXACTO de S2 (mismo snap). La finta debe ser idéntica a la entrega real de S3 hasta 9.2/18.7 s.
3. Pausa de predicción 19.4–21.0 s sin voz.
4. Línea de scrimmage y alineación legales (7 en la línea). Sin touchdown.
5. Uniformes genéricos azul/naranja; sin logos NFL/NCAA ni jugadores reales.
6. Interpolación suave; nada se teletransporta.
7. Subtítulos provisionales: re-alinear con la voz real. ≤ 42 caracteres por cue, máximo 2 líneas, zona segura.
8. Si una frase no cabe en su escena, avisar a Claude/Juan para reescribirla. No mover eventos.

## Licencias (bloquean el render final)
Voz EN, música, SFX y tipografía: **PENDIENTES**, documentar en `licenses/`.

## Criterios de aceptación (QA)
- Todos los `qa_checks` de `production.json` en verde.
- El balón no cambia de manos en la finta (S5): el RB no lo lleva.
- Ningún texto en español.
- Audio −14 LUFS integrados, pico real ≤ −1.5 dBTP.
- Entregables en `renders/EP005/`: `EP005_EN_v01.mp4`, `.srt` EN, `thumbnail_EN.png`, `qa_report.md`, `manifest.json`.
