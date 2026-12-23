#!/bin/bash
# nasce1.sh CODIGO: um nascimento inteiro numa cópia do save, com o código do ensaio
S=/tmp/ferir_obra; C=$S/tmp_junta/nas/${1//./_}; mkdir -p $C/motor10; cd $S/obra/ensaio/motor10
tar cf - --exclude=./mundo/saidas --exclude=__pycache__ --exclude=./projeto . | (cd $C/motor10 && tar xf -); cp -r /home/user/ferir/motor10/mundo/. $C/motor10/mundo/ 2>/dev/null; cd $C/motor10; export MOTOR10_MUNDO=$PWD/mundo PYTHONDONTWRITEBYTECODE=1
{ python3 turno.py responde "$1"; echo "== rc $?"; python3 cria.py nasce nome=Teste; echo "== rc $?"; python3 turno.py abre > mesa.txt; echo "== abre rc $? $(wc -c < mesa.txt) bytes"; python3 -c "
import estado; E=estado.carrega(); print('valida', estado.valida(E)); print('eu', estado.eu(E), E['gente'][estado.eu(E)]['nome'])"; python3 historia_publica.py | tail -1; } > $C/log.txt 2>&1
