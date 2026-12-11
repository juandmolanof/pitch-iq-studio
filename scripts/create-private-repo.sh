#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
command -v gh >/dev/null || { echo 'Install GitHub CLI and run gh auth login first.'; exit 1; }
command -v git >/dev/null
python3 scripts/pipeline.py validate
python3 -m unittest discover -s tests -v
gh auth status
if git rev-parse --is-inside-work-tree >/dev/null 2>&1; then
  echo 'Existing Git repository detected; aborting to avoid overwriting. Use a dedicated clone/branch.'; exit 1
fi
if gh repo view pitch-iq-studio >/dev/null 2>&1; then
  echo 'Repository already exists. Clone it; do not overwrite.'; exit 1
fi
read -r -p 'Create a NEW PRIVATE pitch-iq-studio repository in the authenticated account? Type PRIVATE: ' answer
[[ "$answer" == PRIVATE ]] || exit 1
git init -b main
git add .
git commit -m 'Initialize PITCH IQ bilingual studio'
gh repo create pitch-iq-studio --private --source=. --remote=origin --push
gh repo view --json nameWithOwner,isPrivate,url
