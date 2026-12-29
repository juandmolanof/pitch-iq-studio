# Automation / Automatización

## 1. Existing weekly schedule
If Juan already has a Codex/ChatGPT weekly editorial task (Thursday 09:00 Colombia), reuse it. Do not create a duplicate. Update its workspace/checkout to this repository after connecting GitHub and verifying the scheduler can actually write to it. `pipeline.py next-week` computes the upcoming ISO week. Run this message:

> Lee AGENTS.md, 00_PROJECT_BRIEF.md, 01_CODEX_EDITOR.md y docs/OPERATIONS.md. Verifica el repositorio privado y su rama actual. Ejecuta el calendario de la próxima semana ISO (python3 scripts/pipeline.py next-week). Actualiza exclusivamente pendientes, valida, crea PR editorial y registra bloqueos. No publiques ni gastes. Si el scheduler no tiene acceso al repo, reporta el bloqueo y entrega archivos sin fingir escritura.

## 2. GitHub Actions included
`validate.yml` runs on pushes to main and PRs: structural checks and unit tests. `weekly-issue.yml` can open one tracking issue per ISO week (Thursday 14:00 UTC = 09:00 Bogotá). Scheduled creation is **disabled by default** to avoid duplicating the existing schedule. Enable only if wanted: Settings > Secrets and variables > Actions > Variables > `PITCH_IQ_WEEKLY_ISSUES=true`. Manual workflow dispatch works independently. Issue title is deterministic; checks open and closed issues, uses a concurrency group. It creates a tracking task, NOT an AI-generated calendar. GitHub schedules may be delayed. GitHub Actions permission/billing/availability must be verified in your account.

## 3. Local agent bridge (optional)
No agent CLI, subscription, token, GPU or authenticated session is bundled. On an authorized workstation, copy `docs/agents.example.json` to `.local/agents.json` and fill each role with an exact verified command array from that installed agent's documentation. The adapter must accept the task on standard input and exit nonzero on failure; if not, create a small trusted wrapper or leave the role manual. Never put secrets in the command file. The provided runner invokes no shell and holds a machine-local lock. It does not synchronize Git or authenticate; run only in the correct clean branch/worktree you prepared. Cross-machine locks are not guaranteed; use PRs and owner coordination.

- `python3 scripts/pipeline.py prompt codex` (prints actual next-week instructions)
- `python3 scripts/pipeline.py prompt claude --episode EP001`
- `python3 scripts/pipeline.py prompt antigravity --episode EP001` (blocked until script approval)
- `python3 scripts/pipeline.py run codex` (requires configured adapter; explicit operator action)
- `python3 scripts/pipeline.py run claude --episode EP001`
- `python3 scripts/pipeline.py run antigravity --episode EP001`

For hands-free execution, configure each verified adapter in your local OS scheduler or the tool's native scheduler, one stage at a time. Run `next` after merged outputs; if a human gate is pending, stop. A native app with no safe unattended interface stays a manual handoff. Do not start background automation by copying a prompt alone. Validate agent exit codes and produced files before merging. Do not use GitHub-hosted runners for private model credentials or GPU production until Juan explicitly approves a cost/security plan. No API costs authorized.

## 4. Human approval and publishing
Juan reviews the bilingual package in the correct branch and runs `python3 scripts/pipeline.py approve EP001 script --by Juan`, commits approval, then merges the PR. After QA and review of the actual files, run `python3 scripts/pipeline.py approve EP001 final --by Juan`. Never delegate approvals to agents. Publishing integrations are not enabled. Record actual URLs and status only after publication.

## Studio v3 schedule migration
Reuse the existing Thursday 09:00 America/Bogota editorial automation after this PR is merged and repository write access is confirmed. Its future prompt must plan six concepts and nine outputs using config/channels.v3.json, research both streams, maintain separate analytics and at least one reserve per stream, preserve IDs and open a PR. Do not create a second automation. The optional weekly-issue GitHub workflow remains disabled by default and never runs an agent. A PR or issue does not invoke Claude or Antigravity.
