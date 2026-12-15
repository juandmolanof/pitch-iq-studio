# EP004 — The Second Defender Decides the Pick-and-Roll · research.md

Estado: **SCRIPT_READY v01 (2026-12-11)**, sobre el calendario W51 de Codex (planning_status REVIEWED, PR #4). Pendiente de la aprobación de Juan. Canal: **SPORT IQ Multisport (multisport-en), solo inglés.** No existe ni existirá versión ES.

Concepto: Codex W51: *The Second Defender Decides the Pick-and-Roll* · hook *The screen worked. Why is the shot still wrong?* · objetivo: leer si el defensor del bloqueador cae (drop) o sube (step up/hedge) antes de elegir pase o tiro · CTA *Which defender would you read first?*

## 1. Formato y diferenciación
- Mismo lenguaje visual que PITCH IQ (chip de marca + chip de sección, azul #2F6BFF ataque, naranja #FF7A1A defensa, verde = solución, rojo = error siempre con icono), pero con la marca **SPORT IQ**.
- Lógica propia de `basketball`: no se usan conceptos ni vocabulario de fútbol.
- Comparación desde un mismo estado inicial y congelado del "por qué", mejoras tomadas del análisis del piloto (`episodes/_notes/reference-ep01-analysis.md`).

## 2. Verificación

**Definiciones (fuentes 1–3):**
- *Drop:* el defensor del bloqueador retrocede hacia el aro para proteger el aro y el roll; concede el tiro en suspensión (pull-up) de media distancia (fuentes 2 y 3).
- *Hedge / step up:* el defensor del bloqueador sale por encima del bloqueo para frenar al manejador; concede el roll y el pase picado o *pocket pass* al bloqueador (fuente 2).
- Codex (fuente 1, Jr. NBA): leer al defensor del bloqueo (hedge, drop o split) en un 2v2 simplificado.
- Bloqueo legal: el bloqueador debe estar quieto al contacto (fuente 4). En EP004 O5 está inmóvil desde 5.2 s.

**Cómo se aplica (simulación, no jugada real):** media cancha, x = 0 línea de medio campo → 100 línea de fondo, aro en (88.8, 50). O1 manejador, O5 bloqueador, X1 y X5 sus defensores; O2–O4/X2–X4 atenuados.
- S3 (error): X5 sube y O1 tira igual, con dos defensores encima. Congelado en 9.6 s, sin mostrar si entra.
- S5 (A · drop): X5 cae; el espacio de pull-up delante de él es la zona verde. Congelado en 17.4 s.
- S7 (B · step up): dos defensores en el balón → O5 libre en el roll; pase picado por debajo de las manos de X5. Congelado en 26.8 s.
- Velocidades verificadas por el generador (≤ 8 m/s jugadores).
- **Límite que decimos:** no hay una respuesta fija; también cuentan las ayudas del lado débil (tag al roller) y el tirador. El video no promete canasta.

## 3. Fuentes (consultadas 2026-12-11)

1. Jr. NBA, *MVP Practice Plans — Pick & Roll Situational Shooting* (fuente de Codex). https://jr.nba.com/basketball-practice-plans/mvp/
2. Elite Hoops (Jordan Morgan), *Pick and Roll Coverages Explained: Drop, Hedge, Switch, and Ice*. https://elitehoopsapp.com/pick-and-roll-coverages-explained-drop-hedge-switch-ice
3. Transforming Basketball, *Pick and Roll in Basketball: Coverages and How to Coach It*. https://transformingbball.com/basketball-pick-and-roll
4. Reglamento oficial NBA, regla 12B sección VII (bloqueos ilegales): verificar texto vigente al revisar. https://official.nba.com/

Las fuentes 2 y 3 se leyeron como extracto de búsqueda el 2026-12-11; la 4 queda para que Codex/Juan confirmen el artículo exacto (no se cita texto).

## 4. Derechos y supuestos
- Animación, jugada y textos originales. Sin ligas, equipos, logos, personas reales ni metraje.
- Voz, música, SFX y tipografía: **pendientes de licencia**.
- VO: 88 palabras.
