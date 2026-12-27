#!/bin/bash
# bash montar.sh PASTA_DE_RASCUNHO   (rodar de dentro do repositório; recria as cópias, os planos e os roteiros)
set -e
S=$(realpath -m "$1"); G=$(cd "$(dirname "$0")" && pwd); R=$(git rev-parse --show-toplevel); cd "$R"; mkdir -p "$S/wt" "$S/ensaio"
git fetch -q "$G/rascunhos.bundle" '+refs/rascunhos/*:refs/rascunhos/*'
for a in a04 a06 a07 a08 a09 a11 a16 c03 c05; do
  [ -d "$S/wt/$a" ] || { git worktree add -q --detach "$S/wt/$a" "refs/rascunhos/$a^"; (cd "$S/wt/$a"; git read-tree -m -u HEAD "refs/rascunhos/$a"; git reset -q; F=$(git ls-files -o --exclude-standard); [ -z "$F" ] || git add -N $F); }
  echo "$a: $(git -C "$S/wt/$a" diff --shortstat HEAD)"
done
cp "$G"/abertos/*.json "$G"/planos/*.md "$S"/; cp "$G"/roteiros/* "$S"/; mv "$S/ensaio.py" "$S/ensaio/"
sed -i "s#__SCRATCH__#$S#g" "$S"/*.js "$S"/*.json "$S"/*.py "$S"/*.sh "$S"/*.txt "$S"/ensaio/*.py
echo "PRONTO em $S"
