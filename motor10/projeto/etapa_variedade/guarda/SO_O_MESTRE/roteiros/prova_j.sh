#!/bin/bash
# prova_j.sh jN frentes provas... : ensaio, 60 mundos e as provas
S=$(cd "$(dirname "$0")" && pwd); j=$1; F=$2; shift 2; M=$S/wt/$j/motor10; O=$S/p$j; mkdir -p $O; rm -f $O/*
(python3 $S/ensaio/ensaio.py $M $F 30 > $O/ensaio.log 2>&1; for i in 0 20 40; do python3 $S/entra60.py $M $i $((i+20)) $F; done > $O/e60.log 2>&1) &
bash $S/roda_provas.sh $M $O 2 $@; wait; cut -c1-300 $O/_resumo.txt; cut -c1-400 $O/ensaio.log; cut -c1-300 $O/e60.log; grep -c . $O/_resumo.txt
