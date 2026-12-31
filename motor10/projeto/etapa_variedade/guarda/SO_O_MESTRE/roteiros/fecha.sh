#!/bin/bash
# fecha.sh aNN jN "título" "linha do progresso" : leva a cópia junta ao ramo
set -e
S=$(cd "$(dirname "$0")" && pwd); R=/home/user/ferir; a=$1; j=$2
cd $S/wt/$j; git add -A; [ -z "$(git diff --cached --name-only | grep '^motor10/mundo/')" ] || { echo MUNDO MEXIDO; exit 1; }
git diff --cached --binary HEAD > $S/$j.patch; cd $R; git apply --3way --index $S/$j.patch 2>&1 | grep -v cleanly || true
echo "$4" >> motor10/projeto/etapa_variedade/PROGRESSO.md; cp $S/rel/${a}_*.json motor10/projeto/etapa_variedade/guarda/SO_O_MESTRE/relatorios/volta/ 2>/dev/null || true
git add -A motor10; git commit -qm "$3

Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01FVsaoQrptQcMYPJWS2TBSX"; git push -q origin HEAD; touch $S/fechada_$a; git worktree remove --force $S/wt/$j; git log --oneline -1; git status --short | head -3
