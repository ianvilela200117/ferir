#!/usr/bin/env python3
"""provas_ritmo.py — O RITMO DO MUNDO (REGRAS 52), numa CÓPIA do save. Uso: python3 provas_ritmo.py [dias=84] [sem] (sem: o mundo sem o ritmo, para comparar)
RT1 toda semana cheia tem 3 ou mais · RT2 a prata e a matéria não nascem dele · RT3 o estado é inteiro · RT4 nenhum 6º passo sai dele · RT5 varia · RT6 sem ligar, nada muda"""
import collections, contextlib, io, os, random, shutil, sys, tempfile, time
op = dict(x.split('=', 1) for x in sys.argv[1:] if '=' in x); N = int(op.get('dias', 84)); SEM = 'sem' in sys.argv
_P = tempfile.mkdtemp(prefix='m10_ritmo_'); shutil.copytree(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'mundo'), _P + '/mundo', ignore=shutil.ignore_patterns('saidas')); os.environ['MOTOR10_MUNDO'] = _P + '/mundo'
import estado, ritmo, ato, frentes, oficio
E = estado.carrega(); eu = estado.eu(E); E['mundo']['oculto'].pop(ritmo.BASE, None); R = []
def ok(n, c): R.append(bool(c)); print(('ok  ' if c else 'FALHA ') + n)
def prata(): return sum(q.get('moedas') or 0 for q in E['gente'].values() if isinstance(q, dict)) + sum((l.get('estoque') or {}).get('prata', 0) for l in E['lugares'].values() if isinstance(l, dict))
a = repr(E['mundo']['frentes']); ritmo.virada(E); ok('RT6 sem ligar, nada muda', a == repr(E['mundo']['frentes']))
B = E['relogio']['dia']
if not SEM: estado.aplica(E, 'entrada', [['mundo', 'oculto', ritmo.BASE, 'poe', B]], texto='prova')
tipos = []; nasceu = []; seis = []; visto = {}; faz = ritmo.faz
def espia(E, perto=False):
    p = prata(); m = oficio.materia_do_mundo(E); f0 = {k for k, f in frentes.todas(E).items() if f['passo'] >= 6}; t = faz(E, perto); tipos.append(t)
    if t == 'caravana' and (prata() != p or oficio.materia_do_mundo(E) != m): nasceu.append(t)
    if {k for k, f in frentes.todas(E).items() if f['passo'] >= 6} - f0: seis.append(t)
    return t
ritmo.faz = espia; t0 = time.time(); pop0 = sum(l.get('pop') or 0 for l in E['lugares'].values() if isinstance(l, dict))
while E['relogio']['dia'] < B + N:
    E['gente'][eu]['corpo'] = dict(fome=0, sono=0, cansaco=0)
    with contextlib.redirect_stdout(io.StringIO()): ato.passa(E, eu, 1, 'esperar', para=False)
    for n in ritmo.grandes(E, B): visto[n['dia'], n['texto']] = 1
sem = collections.Counter((d - B) // 7 for d, _ in visto); S = [sem[i] for i in range(N // 7)]
print('por semana:', S, '· média', round(sum(S) / len(S), 1), '·', collections.Counter(tipos), f'· {time.time() - t0:.0f}s')
fr = frentes.todas(E).values(); print('frentes vivas', len(frentes.ativas(E)), '· desfechos no período', sum(f.get('fim') == 'desfecho' and (f.get('ult') or 0) > B for f in fr), '· povo', pop0, '→', sum(l.get('pop') or 0 for l in E['lugares'].values() if isinstance(l, dict)), '· mato fechado', sum(1 for l in E['lugares'].values() if isinstance(l, dict) and l.get('fechada')))
for d, t in sorted(visto)[:14]: print('  Dia', d, t[:130])
if not SEM:
    ok('RT1 toda semana tem 3 ou mais', min(S) >= ritmo.PISO); ok('RT2 a caravana não cria prata nem matéria', not nasceu); ok('RT4 nenhum desfecho sai do ritmo', not seis); ok('RT5 pelo menos três tipos', len(set(tipos)) >= 3)
ok('RT3 o estado é inteiro', not estado.valida(E)); shutil.rmtree(_P); print(f'{sum(R)} de {len(R)}'); sys.exit(0 if all(R) else 1)
