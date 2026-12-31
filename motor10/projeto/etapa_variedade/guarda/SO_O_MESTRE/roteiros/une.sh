#!/bin/bash
# une.sh aNN jN : cópia nova do ramo + a área por cima
S=$(cd "$(dirname "$0")" && pwd); R=/home/user/ferir; a=$1; j=$2
cd $S/wt/$a; F=$(git ls-files -o --exclude-standard); [ -z "$F" ] || git add -N $F
git diff --binary HEAD > $S/$a.patch; git diff --stat HEAD -- motor10/mundo | tail -1
cd $R; git worktree add -q --detach $S/wt/$j HEAD; cd $S/wt/$j; git apply --3way --index $S/$a.patch 2>&1 | grep -v "cleanly"
echo CONFLITOS:; git diff --name-only --diff-filter=U; git status --short | cut -c1-90
