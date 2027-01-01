#!/bin/bash
# roda_provas.sh PASTA_MOTOR10 PASTA_SAIDA [N paralelo] [lista...]
M=$1; S=$2; J=${3:-4}; shift 3
mkdir -p $S
cd $M
L="$@"; [ -z "$L" ] && L=$(ls provas*.py | grep -v '^provas_mundo.py$')
um() { f=provas_${1#provas_}; f=${f%.py}.py; [ $f = provas_provas.py ] && f=provas.py; S=$2; t0=$(date +%s); timeout 10000 python3 $f > $S/${f%.py}.txt 2>&1; r=$?; t1=$(date +%s); echo "$f rc=$r t=$((t1-t0))s :: $(tail -1 $S/${f%.py}.txt | cut -c1-200)" >> $S/_resumo.txt; }
export -f um
rm -f $S/_resumo.txt
echo $L | tr ' ' '\n' | xargs -P $J -I{} bash -c "um {} $S"
echo FIM >> $S/_resumo.txt
