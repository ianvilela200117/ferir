#!/bin/bash
# lista.sh PASTA_MOTOR10 PASTA_SAIDA provas... : em série, pula as feitas
M=$1; O=$2; shift 2; mkdir -p $O; cd $M; touch $O/_resumo.txt
for f in $@; do grep -q "^$f.py " $O/_resumo.txt && continue; t0=$(date +%s); timeout 7200 python3 $f.py > $O/$f.txt 2>&1; r=$?
 echo "$f.py rc=$r t=$(( $(date +%s)-t0 ))s :: $(tail -1 $O/$f.txt | cut -c1-200)" >> $O/_resumo.txt; done
