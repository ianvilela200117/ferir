#!/usr/bin/env python3
"""provas_parceria.py — A PARCERIA DE FERREIRO (REGRAS 51), numa CÓPIA do save. Uso: python3 provas_parceria.py [save=PASTA]"""
import copy, os, shutil, sys, tempfile
_S = next((x[5:] for x in sys.argv[1:] if x.startswith('save=')), os.path.join(os.path.dirname(os.path.abspath(__file__)), 'mundo'))
_P = tempfile.mkdtemp(prefix='m10_parc_'); shutil.copytree(_S, _P + '/mundo', ignore=shutil.ignore_patterns('saidas')); os.environ['MOTOR10_MUNDO'] = _P + '/mundo'
import estado, parceria as P, oficio, encomendas, gente

E0 = estado.carrega(); EU = estado.eu(E0); G = 'g_a_ordem_da_raposa'; SEDE = E0['mundo']['guildas'][G]['sede']; R = []
def ok(n, c): R.append(bool(c)); print(('ok  ' if c else 'FALHA ') + n)
def prata(E): return sum(q.get('moedas') or 0 for q in E['gente'].values() if isinstance(q, dict)) + sum((l.get('estoque') or {}).get('prata', 0) for l in E['lugares'].values())
def recusa(f, *a):
    try: f(*a)
    except SystemExit as e: return str(e)
def dia(E, d): E['relogio']['dia'] = d; P.virada(E)
def novo(firma=True):
    E = copy.deepcopy(E0); E['gente'][EU]['lugar'] = SEDE; E['gente'][EU]['marca'].pop('parceria', None)
    if firma: estado.aplica(E, 'mestre', [P._poe(EU, dict(g=G, lider='mushag', espera=True, L=[]))]); P.firma(E, EU)
    return E
def peca(E, z, cat=None, **kw):
    """uma peça dele, pronta, do feitio pedido"""
    q = z['pede']; base = next(i for i, x in E['itens']['itens'].items() if x['tipo'] == q['tipo'] and x.get('familia') == q.get('familia') and x.get('material') == q.get('material')); n = f'i9{len(E["itens"]["itens"])}'
    it = copy.deepcopy(E['itens']['itens'][base]); it.update(id=n, cat=q['cat'] if cat is None else cat, nome='peça de prova', dono=EU, onde=None, uso=None, feito_por=EU, dur=[20, 20], efeitos=[], historia=[], **kw)
    if q.get('cobre'): it['cobre'] = list(q['cobre'])
    E['itens']['itens'][n] = it; return n

E = novo(); m = P._m(E, EU); D = E['relogio']['dia']
print('\n'.join(P.mesa(E)))
ok('PC1 o primeiro pedido chega ao fechar: 1 a 3 Incomuns de forja, de membro vivo', 1 <= len(m['L']) <= 3 and all(z['pede']['cat'] == 1 and z['para'] in P.membros(E, G) for z in m['L']))
ok('PC2 paga 60% do valor', all(z['paga'] == round(encomendas._valor(z['pede']) * .6) for z in m['L']))
ok('PC3 a prata prometida cabe nas bolsas', sum(z['paga'] for z in m['L']) <= sum(P._folga(E, k) for k in P.membros(E, G)))
ok('PC4 uma parceria por vez', 'uma por vez' in (recusa(P.pede, E, EU, G) or ''))
T0 = prata(E); z = m['L'][0]; antes = E['gente'][EU]['moedas']
ok('PC5 recusa a peça pior, a em uso e a de outra mão', all(recusa(P.entrega, E, EU, peca(E, z, **k)) for k in (dict(cat=0),)) and [E['itens']['itens'][i].update(x) or recusa(P.entrega, E, EU, i) for i, x in ((peca(E, z), dict(uso='arma')), (peca(E, z), dict(feito_por='mushag')))].count(None) == 0)
i = peca(E, z); t = P.entrega(E, EU, i); print(t)
ok('PC6 a entrega paga o trato, muda o dono, e nenhuma prata nasce', E['gente'][EU]['moedas'] == antes + z['paga'] and E['itens']['itens'][i]['dono'] == z['para'] and prata(E) == T0)
ok('PC7 a linha entregue sai, e não se entrega duas vezes', len(P._m(E, EU)['L']) == len(m['L']) - 1 and recusa(P.entrega, E, EU, i))
E2 = copy.deepcopy(E); E2['gente'][EU]['lugar'] = 'varzea_da_nevoa'; ok('PC8 só na sede', 'sede' in (recusa(P.entrega, E2, EU, i) or ''))

E = novo(); n = len(P._m(E, EU)['L']); op = gente.opiniao(E, 'mushag', EU)[0]
dia(E, D + 27); ok('PC9 no último dia do prazo nada vence', len(P._m(E, EU)['L']) == n and not P._m(E, EU)['falhas'])
dia(E, D + 28); m = P._m(E, EU); mem = E['gente']['mushag']['memoria'][-1]
ok('PC10 prazo perdido: um prazo contado, menos 2 por peça, pedido novo', m['falhas'] == 1 and mem['de'] == EU and mem['peso'] == max(-5, -2 * n) and m['L'] and all(z['ate'] == D + 55 for z in m['L'] if z['pede']['cat'] == 1))
dia(E, D + 56); ok('PC11 dois prazos perdidos: acaba', P._m(E, EU) is None)

E = novo(); estado.aplica(E, 'mestre', [P._poe(EU, dict(P._m(E, EU), L=[]))])
E['lugares'][SEDE]['estoque']['metal:2'] = 20; [E['gente'][k].update(moedas=5000) for k in P.membros(E, G)]
dia(E, D + 28); estado.aplica(E, 'mestre', [P._poe(EU, dict(P._m(E, EU), L=[]))]); T0 = prata(E); M0 = oficio.materia_do_mundo(E); dia(E, D + 56); m = P._m(E, EU); rr = [z for z in m['L'] if z['pede']['cat'] == 2]
ok('PC12 a Rara no Dia 56: uma, a 25% do valor, com a matéria comprada (prata e matéria do mundo iguais)', len(rr) == 1 and rr[0]['paga'] == round(encomendas._valor(rr[0]['pede']) * .25) and prata(E) == T0 and oficio.materia_do_mundo(E) == M0)
if rr:
    ca0 = dict(E['gente'][EU].get('carga') or {}); print(P.materia(E, EU)); ok('PC13 a matéria passa à carga, uma vez só', all(E['gente'][EU]['carga'].get(b, 0) == ca0.get(b, 0) + q for b, q in rr[0]['mat'].items()) and recusa(P.materia, E, EU))
    F = copy.deepcopy(E); P.entrega(F, EU, peca(F, rr[0])); ok('PC14 a Rara se entrega, e a prata do mundo é a mesma', prata(F) == T0 and not [z for z in P._m(F, EU)['L'] if z['pede']['cat'] == 2])
    estado.aplica(E, 'mestre', [P._poe(EU, dict(P._m(E, EU), L=[z for z in P._m(E, EU)['L'] if z['pede']['cat'] == 2], prox={'1': D + 999, '2': D + 999}))]); dia(E, D + 112); m = P._m(E, EU)
    ok('PC15 a Rara não feita: a matéria que sobrou volta ao líder', m['falhas'] == 1 and all(E['gente'][EU]['carga'].get(b, 0) == ca0.get(b, 0) for b in rr[0]['mat']) and oficio.materia_do_mundo(E) == M0)
E = novo(firma=False); [E['gente'][k].update(moedas=0) for k in P.membros(E, G)]; estado.aplica(E, 'mestre', [P._poe(EU, dict(g=G, lider='mushag', espera=True, L=[]))]); P.firma(E, EU)
ok('PC16 sem bolsa, não há pedido', not P._m(E, EU)['L'])
E = novo(); k = P._m(E, EU)['L'][0]['para']; estado.aplica(E, 'mestre', [['pessoa', 'mushag', 'estado', 'poe', 'morto']]); dia(E, D + 1); ok('PC17 morto o líder, a parceria acaba', P._m(E, EU) is None)
E = novo(); k = next(z['para'] for z in P._m(E, EU)['L'] if z['para'] != 'mushag'); estado.aplica(E, 'mestre', [['pessoa', k, 'estado', 'poe', 'morto']]); dia(E, D + 1); m = P._m(E, EU); ok('PC18 morto quem ia receber, o pedido dele cai sem falha', m and not m['falhas'] and all(z['para'] != k for z in m['L']))
E = novo(firma=False); visto = set()
for s in range(40):
    F = copy.deepcopy(E); F['relogio']['dia'] += s; F['relogio']['bloco'] = 3; P.pede(F, EU, G, 'manso', True)
    P.pede(F, EU, G, 'manso'); m = P._m(F, EU); visto.add('firme' if m and not m.get('espera') else 'preço' if m else 'não')
    if m and m.get('espera'): P.desiste(F, EU); assert P._m(F, EU) is None
print(visto); ok('PC19 o pedido ao líder: o sim abre, o preço espera, o não deixa como era', visto == {'firme', 'preço', 'não'})
ok('PC20 sem mostrar a conta, não rola', 'mostr' in (recusa(P.pede, copy.deepcopy(E), EU, G) or ''))
E = novo(); estado.grava(E); ok('PC21 o estado é inteiro e volta do disco', not estado.valida(estado.carrega()) and P._m(estado.carrega(), EU))
shutil.rmtree(_P); print(f"{sum(R)} de {len(R)}"); sys.exit(0 if all(R) else 1)
