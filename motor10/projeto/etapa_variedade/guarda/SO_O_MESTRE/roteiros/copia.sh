#!/bin/bash
# guarda os rascunhos no ramo (sem mexer nas cópias)
set -e
S=$(cd "$(dirname "$0")" && pwd); R=/home/user/ferir; G=$R/motor10/projeto/etapa_variedade/guarda/SO_O_MESTRE; cd $R
refs=""
for d in $S/wt/n?? $S/wt/j??; do [ -d "$d" ] || continue; a=$(basename $d); [ -f $S/fechada_$a ] && continue
 I=$(mktemp -u $S/idx.XXXX); cp "$(git -C $d rev-parse --git-path index)" $I
 T=$(cd $d; GIT_INDEX_FILE=$I git add -A >/dev/null; GIT_INDEX_FILE=$I git write-tree); rm -f $I
 C=$(git commit-tree $T -p $(git -C $d rev-parse HEAD) -m "rascunho $a"); git update-ref refs/rascunhos/$a $C; refs="$refs refs/rascunhos/$a"; done
git bundle create -q $G/rascunhos.bundle $refs --not HEAD
mkdir -p $G/relatorios/volta; cp $S/rel/* $G/relatorios/volta/ 2>/dev/null || true
sed -i "s#$S#/tmp/claude-0/s/431089497192/scratchpad#g" $G/relatorios/volta/* 2>/dev/null || true
cp $S/plano_10.md $G/planos/ 2>/dev/null || true; cp $S/gen.js $S/copia.sh $S/LICOES.md $S/roda_provas.sh $G/roteiros/; mkdir -p $G/ordens; cp $S/ped/a08_* $S/ped/a09_* $S/ped/a11_* $S/ped/a10_* $G/ordens/ 2>/dev/null || true; sed -i "s#$S#/tmp/claude-0/s/431089497192/scratchpad#g" $G/ordens/*
git add $G; git commit -qm "Variedade: cópia de segurança dos rascunhos

Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01FVsaoQj1MAGi4feQ6iQnu6" && git push -q origin HEAD
git log --oneline -1; du -h $G/rascunhos.bundle
