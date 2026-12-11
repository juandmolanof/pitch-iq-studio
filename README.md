# PITCH IQ Studio | Private bilingual sports studio

Repositorio privado propuesto: `pitch-iq-studio`. Propietario y aprobador: Juan. Nombre de marca provisional. EN + ES son dos localizaciones de un concepto, no dos episodios. Start here: [manual operativo](docs/OPERATIONS.md).

## Estado real / Actual status
- Kit v2: instrucciones, referencia MP4 original (privada), calendario semilla W51, registro, CLI de control, pruebas y workflows de GitHub Actions. La semilla es una propuesta evergreen sin investigación de tendencias ni métricas: Codex debe validarla antes de producción.
- EP001 reservado para Third Man Run; no se ha publicado ni generado de nuevo. El motor, guiones completos, voces y renders finales todavía no existen.
- No se ha creado el remoto ni conectado a los tres agentes. Ningún workflow ha corrido en GitHub todavía. Las pruebas locales son independientes del futuro render.

## Inicio rápido / Quick start
1. Descomprime. Abre la carpeta en tu terminal. Requiere Git, Python 3.11+ y, para publicar, GitHub CLI autenticado. No necesitas paquetes de Python para los controles.
2. Ejecuta `python3 scripts/pipeline.py validate` y `python3 -m unittest discover -s tests -v`.
3. Ejecuta `bash scripts/create-private-repo.sh` solo si todavía no existe el repositorio remoto y quieres crear uno nuevo. Revisa la cuenta que muestra `gh auth status`. El script exige confirmación y crea exclusivamente un repo privado. Si ya existe, clónalo y agrega este kit en una rama; nunca fuerces un push.
4. Abre la misma raíz en Codex, Claude Code y Antigravity (o clones separados del mismo repo). Usa `docs/AGENT_LAUNCH.md`. La instrucción común es `AGENTS.md`; `CLAUDE.md` y `GEMINI.md` son entradas específicas. Si la interfaz no las carga, lee explícitamente el archivo correspondiente.
5. Consulta `python3 scripts/pipeline.py next` para ver el próximo responsable, o `python3 scripts/pipeline.py prompt codex` para obtener el mensaje de trabajo. Véase `docs/AUTOMATION.md` para ejecución programada y adaptadores opcionales.

## Directorios / Directory map
| Path | Owner | Purpose |
|---|---|---|
| `editorial/` | Codex | Calendar, registry, analytics |
| `episodes/EPxxx/` | Claude | Research, bilingual scripts, storyboard, JSON, approval records |
| `engine/` | Antigravity | Reusable animation source; no engine implemented yet |
| `renders/` | Antigravity | Local media; track only manifests and QA reports |
| `references/` | Juan | Original private pilot, metadata, checksum |
| `licenses/` | All | Rights evidence; no publishing with unresolved rights |
| `scripts/`, `.github/` | Maintenance | Validation, approvals, dispatch and CI |

Do not publish or spend money without Juan's explicit approval. Never make this repository public without an explicit new decision. Do not copy raw clips into a public repository or expose credentials in Git, issues, CI logs or prompts.

## Studio v3 migration (Issue #1)
The channel contract is `config/channels.v3.json`: PITCH IQ English (football EN), PITCH IQ Español (football ES), SPORT IQ Multisport (working name, non-football EN). The normal week has six unique concepts and nine exports. This PR changes routing and validation; it does not publish or produce media. The existing W51 calendar is a v2 seed, and EP001–EP003 and the private pilot remain intact. Read [migration and compatibility](docs/CHANNEL_MIGRATION.md). The older quick-start status above predates the live remote; this private repository is now the shared source of truth.
