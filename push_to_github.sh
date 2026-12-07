#!/usr/bin/env bash
set -euo pipefail
REPO_URL="https://github.com/avescheong/Stock_Specialist_Research.git"

if [ ! -d ".git" ]; then
  git init -b main
  git remote add origin "$REPO_URL"
else
  git remote set-url origin "$REPO_URL" || git remote add origin "$REPO_URL"
fi

git add index.html SSR_Sovereign_Studio_v1.4.9_Offline.html README.md .gitignore ANTIGRAVITY_HANDOVER.md data/
git commit -m "Release SSR Sovereign Research Studio v1.4.9 (13 Audited Counters + Smart Money Flow Tracker)" || echo "Nothing new to commit."
git push -u origin main
echo "DONE: Pushed v1.4.9 to $REPO_URL"
