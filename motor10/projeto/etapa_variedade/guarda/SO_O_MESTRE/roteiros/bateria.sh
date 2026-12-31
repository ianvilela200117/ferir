#!/bin/bash
# bateria.sh PASTA_MOTOR10 PASTA_SAIDA : uma prova por vez, pula as já feitas (pode ser religada depois de queda)
M=$1; O=$2; mkdir -p $O; cd $M; touch $O/_resumo.txt
for f in $(ls -S -r provas*.py | grep -v '^provas_mundo.py$'); do grep -q "^$f " $O/_resumo.txt && continue
 t0=$(date +%s); timeout 7200 python3 $f > $O/${f%.py}.txt 2>&1; r=$?
 echo "$f rc=$r t=$(( $(date +%s)-t0 ))s :: $(tail -1 $O/${f%.py}.txt | cut -c1-200)" >> $O/_resumo.txt; done; grep -q FIM $O/_resumo.txt || echo FIM >> $O/_resumo.txt
