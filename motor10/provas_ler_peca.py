#!/usr/bin/env python3
"""provas_ler_peca.py — O LER A PEÇA NA BANCADA (REGRAS 29.14), numa CÓPIA do save. Uso: python3 provas_ler_peca.py"""
import os, shutil, sys, tempfile
_P = tempfile.mkdtemp(prefix='m10_ler_'); shutil.copytree(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'mundo'), _P + '/mundo', ignore=shutil.ignore_patterns('saidas')); os.environ['MOTOR10_MUNDO'] = _P + '/mundo'
import estado, oficio, ato
E = estado.carrega(); eu = estado.eu(E); R = []
def ok(n, c): R.append(bool(c)); print(('ok  ' if c else 'FALHA ') + n)
def zera(): E['gente'][eu]['corpo'] = dict(fome=0, sono=0, cansaco=0)
def reg(): return E['gente'][eu]['habilidades']['ler_peca']
def amanha():
    d = E['relogio']['dia']
    while E['relogio']['dia'] == d: zera(); ato.passa(E, eu, 1, 'esperar', para=False)
def serve(n=1, **k): zera(); return oficio.jornal(E, eu, n, **k)['texto']
amanha(); reg().update(grau=1, marcas=16)
serve(); ok('LP1 um dia de bancada dá 1 marca', reg()['marcas'] == 17)
serve(); ok('LP2 uma só por dia', reg()['marcas'] == 17)
for _ in range(13): amanha(); t = serve()
ok('LP3 14 dias levam de 16 a 30, e sobe ao Adepto', reg()['marcas'] == 30 and reg()['grau'] == 2 and 'SOBE' in t)
amanha(); serve(); ok('LP4 no Adepto a bancada já não ensina', reg()['marcas'] == 30)
ok('LP5 o estado é inteiro', not estado.valida(E)); shutil.rmtree(_P); print(f'{sum(R)} de {len(R)}'); sys.exit(0 if all(R) else 1)
