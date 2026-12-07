#!/usr/bin/env bash
set -euo pipefail
REPO_URL="https://github.com/avescheong/Stock_Specialist_Research.git"

if [ ! -d ".git" ]; then
  git init -b main
  git remote add origin "$REPO_URL"
else
  git remote set-url origin "$REPO_URL" || git remote add origin "$REPO_URL"
fi

git add index.html SSR_Sovereign_Studio_v1.5.2_Offline.html README.md .gitignore ANTIGRAVITY_HANDOVER.md data/
git commit -m "Release SSR Sovereign Research Studio v1.5.2 (Portfolio Stress Test, 12M Div Calendar, Holdings Tracker & 6/6 Veto Parity)" || echo "Nothing new to commit."
git push -u origin main
echo "DONE: Pushed v1.5.2 to $REPO_URL"
