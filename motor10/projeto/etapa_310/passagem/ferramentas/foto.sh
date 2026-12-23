#!/bin/bash
# foto.sh NOME: copia o motor do ensaio (sem as saídas velhas nem os projetos) para S/fotos/NOME/motor10: as provas longas rodam na foto, e o ensaio segue mudando
S=/tmp/ferir_obra; D=$S/fotos/$1/motor10; mkdir -p $D
cd ${2:-$S/obra/ensaio}/motor10 && tar cf - --exclude=./mundo/saidas --exclude=__pycache__ --exclude=./projeto . | (cd $D && tar xf -); mkdir -p $D/mundo/saidas $D/projeto; cp -r projeto/etapa_310 $D/projeto/; echo "$D $(ls $D/*.py | wc -l) módulos"
