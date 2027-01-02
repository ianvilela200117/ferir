#!/usr/bin/env python3
"""provas_ramos_mundo.py — a área 10, parte 2 (o que já foi feito, o dever, o inimigo, perder, trair, o mundo). Numa CÓPIA do save (pasta temporária): o save não é tocado.
Uso: python3 provas_ramos_mundo.py [DIAS]      (DIAS: os dias do jogo de verdade no fim; 60 se não se diz)"""
import contextlib, copy, io, json, os, pickle, random, secrets, shutil, sys, tempfile, time

sys.dont_write_bytecode = True; AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI); os.chdir(AQUI)
_TMP = tempfile.TemporaryDirectory(prefix='provas_ramos_mundo_'); PASTA = os.path.join(_TMP.name, 'mundo')
shutil.copytree(os.path.join(AQUI, 'mundo'), PASTA, ignore=shutil.ignore_patterns('saidas', 'eventos.jsonl', '*.md', '*.svg')); os.makedirs(os.path.join(PASTA, 'saidas')); open(os.path.join(PASTA, 'eventos.jsonl'), 'w').close()
os.environ['MOTOR10_MUNDO'] = PASTA
_R = random.Random(9); secrets.randbelow = lambda n: _R.randrange(n); secrets.choice = lambda x: _R.choice(x)

import tabelas_mundo as M, estado, ato, caixa, etapa_variedade, ganchos as G, ramos, ramos_mundo as RM, tabelas_ramos as TR, tabelas_ramos_mundo as T, classe, gente
json.dump = lambda o, f, **k: f.write(json.dumps(o, ensure_ascii=False))
__import__('porta').mede_caca = lambda *a, **k: (.6, .05, .7)
FALHAS = []; T0 = time.process_time(); DIAS = int(sys.argv[1]) if len(sys.argv) > 1 else 60


def confere(ok, texto):
    print(('  passa  ' if ok else '  FALHA  ') + texto); sys.stdout.flush()
    if not ok: FALHAS.append(texto)


def calado(fn, *a, **k):
    with contextlib.redirect_stdout(io.StringIO()):
        try: return fn(*a, **k)
        except SystemExit as e: return 'SAIU ' + str(e.code)


E = calado(estado.carrega)
if not G.vale(E): calado(etapa_variedade.entra, E, frentes=('materiais', 'reacoes', 'feras', 'forja_alta', 'armas_var', 'vestes', 'elementos', 'reinos', 'alma', 'terras', 'tramas', 'oficina_viva', 'ativas', 'passivas', 'cena', 'indole', 'ramos'))
estado.da_etapa_registra(E)
EU = estado.eu(E); V0 = set(map(str, estado.valida(E))); BYTES = pickle.dumps(E)


def novo():
    E = pickle.loads(BYTES); estado.da_etapa_registra(E); return E


def ap(E, *ef, tipo='mestre'): estado.aplica(E, tipo, list(ef), texto='(segredo do Mestre) da prova')


def classe_de(E, chave, degrau=1):
    p = E['gente'][EU]
    if p.get('classe'): ap(E, ['pessoa', EU, 'classe', 'deixa', True])
    ap(E, ['pessoa', EU, 'classe', 'toma', dict(chave=chave, via='mestre')], tipo='mestre')
    for d in range(1, degrau + 1): ap(E, ['pessoa', EU, 'classe', 'degrau', d])


def com_lado(E, k, degrau=1):
    """a classe posta por evento, o FEZ pelo contador, e a escolha pela porta do jogador"""
    chave = dict(aco='C:haste', escudo='guarda_linha', lamina='pelejador', guerra='armador', rua='malhador', tempera='temperador').get(TR.LADOS[k]['par']) or TR.NUCLEO_PAR[TR.LADOS[k]['par']][0]
    classe_de(E, chave, degrau)
    f0 = RM.fez; RM.fez = lambda *a: (True, '')      # aqui o FEZ não é o que se prova (P2.1 prova a conta)
    try: out = ramos.c_escolhe(E, EU, [k, 'sim'], {})
    finally: RM.fez = f0
    assert RM._atual(E, EU).get('lado') == k, out
    return out


def dias(E, n, passo=None):
    """só o relógio dos lados (a virada desta área), um dia de cada vez"""
    for i in range(n):
        E['relogio']['dia'] += 1; RM.vira(E)
        if passo: passo(E, i)


def recados(E): return [x[1] for x in (E['mundo'].get('oculto') or {}).get('ramos/recado') or []]
def prata(E): return etapa_variedade.prata(E)


print('P2.0 · as listas')
F = TR.FEITOS
confere(set(TR.LADOS) == set(T.FEZ) == set(T.DEVERES) == set(T.RESPOSTA), 'FEZ, DEVERES e RESPOSTA têm as linhas dos 37')
confere({TR.LADOS[k]['inimigo'] for k in TR.LADOS} <= set(T.PAPEIS_INIMIGO), 'todo inimigo dos 37 tem quem o seja')
confere(set(T.TRAI) == set(TR.PARES) == set(T.TRAI_ALEM) and len(TR.PARES) == 20, 'uma traição e uma paga para cada um dos 20 pares')
confere(all(T.DEVERES[k]['t'] == TR.LADOS[k]['dever'] for k in TR.LADOS), 'o tipo do dever é o da tabela dos lados')
confere(all(T.DEVERES[k]['t'] == 'nunca' or k in T.CUMPRE or k in T.CUMPRE_COM for k in F), 'todo dever ligado tem como ser cumprido')

print('P2.1 · o que já foi feito nasce do ponto real')
E = novo(); alheio = next(k for k, it in E['itens']['itens'].items() if it.get('dono') not in (None, EU))
for i in range(5): RM.conserto(E, EU, alheio, 1)
confere(RM.fez(E, EU, 'fila')[0], f"5 consertos pelo ponto: {RM.conta(E, EU, 'consertos')}")
S = dict(fim='A', r=3, itens={'w': dict(dur=[0, 10], dono='outro')}, L=[dict(id=EU, nome='Ele', lado='A', estado='pe'), dict(nome='B1', lado='B', estado='rendido', agressor='Ele', arma=dict(item='w')), dict(nome='B2', lado='B', estado='caido', agressor='Ele')])
ef = RM.luta_volta(E, S, S['L'][0], EU, []); ap(E, *ef, tipo='luta')
confere(RM.fez(E, EU, 'ferro_partido')[0] and RM.conta(E, EU, 'ninguem_de_pe') == 1, f"a luta conta: vencidos vivos {RM.conta(E, EU, 'vencido_vivo')}, arma quebrada {RM.conta(E, EU, 'quebrou_arma')}")
q = next(k for k in RM._perto_gente(E, EU, 0))
for i in range(3):
    S = dict(fim='A', r=3, itens={}, L=[dict(id=EU, nome='Ele', lado='A', estado='pe', pv=5, pvmax=20), dict(id=q, nome='Ela', lado='A', estado='pe', pv=20, pvmax=20), dict(nome='B1', lado='B', estado='caido')])
    ap(E, *RM.luta_volta(E, S, S['L'][0], EU, []), tipo='luta')
confere(RM.fez(E, EU, 'de_um')[0], f"ferido por ela, três vezes: {RM.conta(E, EU, 'cobriu')}")
confere(not RM.fez(E, EU, 'aguas')[0] and RM.fez(E, EU, 'aguas')[1].endswith('(você tem 0 de 3)'), 'o que não se fez diz quanto tem de quanto')

E = novo(); q = next(k for k in RM._perto_gente(E, EU, 0))
G.avisa('conserto', E, EU, alheio, 1); confere(RM.conta(E, EU, 'consertos') >= 1, 'o ponto `conserto` do quadro chega à conta')
import luta
R0 = RM.conta(E, EU, 'duelo') + RM.conta(E, EU, 'ninguem_de_pe') + RM.conta(E, EU, 'vencido_vivo'); n_ = 0
for i in range(8):
    E = novo(); S = luta.nova([estado.lutador(E, EU)], [estado.lutador(E, q)], var=True, quieto=True); calado(luta.corre, S)
    t = calado(ato.luta_fecha, E, S)
    if str(t).startswith('SAIU'): break
    n_ += RM.conta(E, EU, 'ninguem_de_pe')
    if n_: break
confere(n_ >= 1, f'uma luta fechada pela porta de sempre conta ({n_}): {str(t)[:80]}')

print('P2.2 · o relógio do dever')
VENCE = set()
for k in [k for k in F if T.DEVERES[k]['t'] != 'nunca']:
    E = novo(); com_lado(E, k); ab = []; duas = []; r = random.Random(k)

    def passo(E, i, ab=ab):
        if k == 'ferro_partido':      # uma arma partida no registro da luta (a luta de verdade que o escreve está em provas_ramos.py cadeia)
            q = next(i for i, x in sorted(E['itens']['itens'].items()) if x.get('tipo') == 'arma' and x.get('dur'))
            ap(E, ['item', q, 'dur', 'soma', -E['itens']['itens'][q]['dur'][0]], ramos.poe('ramos/quebradas', {q: E['relogio']['dia']}))
        if k == 'propria_pele' and i == 0:
            import materiais; ap(E, ['pessoa', EU, 'carga.' + materiais.chave(next(iter(materiais.MAT))), 'soma', 1])
        if T.DEVERES[k]['t'] == 'vem' or k in T.COM_MOTIVO:
            if i % 5 == 0: calado(RM.c_viu, E, EU, ['motivo', k, next(q for q in RM._perto_gente(E, EU, 0)), 'pede'], {})
        d = RM._atual(E, EU).get('dev')
        if d and (not ab or ab[-1][0] != d['abre']):
            ab.append((d['abre'], d['lado']))
            if d.get('xid'): calado(caixa.responde, E, d['xid'], r.choice('abc'))
        elif d and r.random() < .1 and k in T.CUMPRE_COM:
            ef, L = RM.cumpre(E, EU, k); ap(E, *ef, tipo='servico') if ef else None
    dias(E, 200, passo)
    gaps = [b[0] - a[0] for a, b in zip(ab, ab[1:])]
    confere(bool(ab) and all(g >= 14 for g in gaps) and len(ab) <= 15, f"{k}: {len(ab)} aberturas em 200 dias, a menor distância {min(gaps, default='-')}")
confere(RM._ap.n == 0, f'nenhuma recusa no relógio ({RM._ap.n}: {RM._ap.ultimo})')

E = novo(); com_lado(E, 'porta'); m = RM._atual(E, EU); m.update(par2='praca', fundo='traiu'); ap(E, RM._poe_ramo(EU, m))
m = RM._atual(E, EU); m['par2'] = 'fila'; m['prox']['fila'] = E['relogio']['dia'] + 14; ap(E, RM._poe_ramo(EU, m)); ab = []


def dois(E, i):
    d = RM._atual(E, EU).get('dev')
    if d and (not ab or ab[-1][0] != d['abre']): ab.append((d['abre'], d['lado']))


dias(E, 300, dois); gaps = [b[0] - a[0] for a, b in zip(ab, ab[1:])]
confere(ab and all(g >= 14 for g in gaps), f'dois deveres (o traidor): {len(ab)} aberturas, a menor distância {min(gaps, default="-")}')

print('P2.3 · perder: dois avisos antes, e a volta')
E = novo(); com_lado(E, 'fila'); avisos = []
dias(E, 200, lambda E, i: avisos.extend(x for x in recados(E) if x not in avisos))
p = E['gente'][EU]
confere(sum('primeira falta' in x for x in avisos) == 1 and sum('Segunda falta' in x for x in avisos) == 1, f'os dois avisos chegaram ao recado: {len(avisos)} recados')
confere(not RM._atual(E, EU).get('lado') and 'fila' in p['marca'].get('ramos_velhos', []) and p['classe'] and not p['classe'].get('apagada') and p['classe']['chave'] not in (p.get('classes_fechadas') or []),
        'sem cumprir: a classe volta acesa, sem o lado, e não se fecha')
E = novo(); com_lado(E, 'fila')
for i in range(200):
    dias(E, 1)
    if RM._atual(E, EU).get('perde'): break
confere(bool(E['gente'][EU]['classe'].get('apagada')), 'a terceira falta apaga a classe')
E['relogio']['dia'] += 10; calado(classe.virada, E); confere(bool(E['gente'][EU].get('classe')), 'dez dias pulados: a classe.virada não a tira')
for i in range(2):
    E['relogio']['dia'] += RM.VOLTA_ENTRE if i else 0; m = RM._atual(E, EU); ef, L = RM._volta_perdida(E, EU, m); ap(E, *ef, tipo='classe')
c = E['gente'][EU]['classe']; confere(not c.get('apagada') and c['degrau'] == 1 and RM._atual(E, EU).get('lado') == 'fila', f"cumprir em dobro: acesa, degrau {c['degrau']}, com o lado")

print('P2.4 · o dever com gente, prata e porta')
E = novo(); com_lado(E, 'fogo_so'); q = next(k for k in RM._perto_gente(E, EU, 0)); P0 = prata(E)
calado(RM.c_viu, E, EU, ['motivo', 'fogo_so', q, 'pede', 'fogo'], {})
for i in range(40):
    dias(E, 1); d = RM._atual(E, EU).get('dev')
    if d: break
    if i % 5 == 4: calado(RM.c_viu, E, EU, ['motivo', 'fogo_so', q, 'pede', 'fogo'], {})
confere(bool(d) and d.get('xid') in E['mundo']['caixa'], 'o dever que vem chega à caixa, com três respostas')
if d:
    t = calado(RM.c_cumpre, E, EU, [], {})
    confere(not str(t).startswith('SAIU') and not RM._atual(E, EU).get('dev'), f'`cumpre` fecha o dever: {str(t)[:90]}')
confere(abs(prata(E) - P0) < 1e-6, 'a prata do mundo não muda')

print('P2.5 · o inimigo')
E = novo(); com_lado(E, 'fila'); RM._inimigo_anda(E, EU); i0 = RM._atual(E, EU).get('inimigo')
confere(bool(i0) and E['gente'][i0['pid']]['estado'] == 'vivo' and i0['pid'] != EU, 'o inimigo é gente viva do save')
if i0:
    ap(E, ['pessoa', i0['pid'], 'estado', 'poe', 'morto']); RM._inimigo_anda(E, EU); i1 = RM._atual(E, EU).get('inimigo')
    confere(i1 is None or (E['gente'][i1['pid']]['estado'] == 'vivo' and i1.get('herdou')), 'morreu: o filho herda, ou ninguém')
    RM._inimigo_anda(E, EU); m = RM._atual(E, EU); m['faltas'] = 1; ap(E, RM._poe_ramo(EU, m))
    for n in range(3):
        m = RM._atual(E, EU)
        if not m.get('inimigo'): break
        E['relogio']['dia'] = max(E['relogio']['dia'] + 1, m['inimigo']['d']); RM._inimigo_anda(E, EU)
    m = RM._atual(E, EU); cx = [x for _, x in caixa.abertos(E) if 'entre vocês' in x['pede']]
    confere((m.get('inimigo') or {}).get('passo') == 3 and len(cx) == 1, f"os três passos, e o último chega à caixa ({(m.get('inimigo') or {}).get('passo')})")

print('P2.6 · trair')
E = novo(); com_lado(E, 'porta'); v, q = RM._perto_gente(E, EU, 0)[:2]
ap(E, ['pessoa', v, f'afeto.{EU}', 'soma', dict(a=60, r=0)]); ap(E, ['pessoa', q, 'moedas', 'soma', 100], ['pessoa', v, 'moedas', 'soma', 0])
m = RM._atual(E, EU); m['inimigo'] = dict(pid=q, passo=2, d=E['relogio']['dia'] + 99); ap(E, RM._poe_ramo(EU, m))
RM._oferta_trai(E, EU); of = (E['mundo']['oculto']).get('ramos/oferta')
confere(bool(of) and of['vitima'] != of['quem'], 'a oferta tem quem paga, quanto e contra quem')
if of:
    P0 = prata(E); t = calado(RM.c_trai, E, EU, [], {}); confere('ramos.py trai sim' in t and E['gente'][of['vitima']]['nome'] in t and str(of['preco']) in t, 'a tela diz nome, preço e vítima antes')
    antes = E['gente'][EU]['moedas']; t = calado(RM.c_trai, E, EU, ['sim'], {}); m = RM._atual(E, EU)
    confere(E['gente'][EU]['moedas'] >= antes + of['preco'] and m.get('par2') == 'praca' and ramos.ativo(E, EU, 'praca') is not False and abs(prata(E) - P0) < 1e-6, f'paga dita = paga feita, os dois lados agem, a prata do mundo não muda: {str(t)[:60]}')
    confere('não volta' in calado(ramos.c_plena, E, EU, ['remate', 'sim'], {}) or 'SAIU' in calado(ramos.c_plena, E, EU, ['remate', 'sim'], {}), 'quem traiu não tem remate')

print('P2.7 · o mundo dos lados')
E = novo(); com_lado(E, 'porta'); E['mundo']['oculto']['ramos/desde'] = E['relogio']['dia']
n0 = sum(1 for p in E['gente'].values() if not p.get('jogador') and (p.get('marca') or {}).get('ramo'))
dias(E, 365)
n1 = sum(1 for p in E['gente'].values() if not p.get('jogador') and (p.get('marca') or {}).get('ramo'))
confere(RM._ap.n == 0 and n1 >= n0 and n1 - n0 <= 14, f'um ano: {n1 - n0} lados a mais no mundo, sem recusa ({RM._ap.n} {RM._ap.ultimo})')
confere(all(RM.do_mundo(E, p) is None or RM.do_mundo(E, p)['lado'] in F for p in E['gente'].values()), 'o mundo só lê lado que está ligado')

print('P2.8 · presença e fila')
E = novo(); com_lado(E, 'fila'); E['mundo']['oculto']['ramos/desde'] = E['relogio']['dia'] - 100
import tabelas_segredo
n = len(tabelas_segredo.RAMOS.get('FILA') or [])
for i in range(n * 30):
    E['relogio']['dia'] += 1; RM._fila(E, EU)
confere((E['mundo']['oculto'].get('ramos/fila_n') or 0) == n and RM._ap.n == 0, f"a fila anda até o fim sem travar: {E['mundo']['oculto'].get('ramos/fila_n')} de {n} ({RM._ap.n} {RM._ap.ultimo})")
E = novo(); com_lado(E, 'porta'); P1 = prata(E)
for c in ('cumpre', 'trai', 'sinal'):
    t = calado(RM.COMANDOS[c], E, EU, [], {}); confere('Nada mudou' in str(t), f'`{c}` sem o que fazer recusa: {str(t)[:70]}')

E = novo(); com_lado(E, 'porta'); import reinos, reinos_vida
r = reinos.reino_de(E, E['gente'][EU]['lugar']); h = E['relogio']['dia']
ap(E, ['pessoa', EU, 'marca.cidadania', 'poe', {r: dict(desde=h - 80, deve=h + 3, muro=0)}]); m = RM._atual(E, EU); m['dev'] = dict(lado='porta', abre=h, vence=h + 7); ap(E, RM._poe_ramo(EU, m))
ef, L = RM.cumpre(E, EU, 'porta'); ap(E, *ef, tipo='servico'); t = calado(reinos_vida.jura, E, EU, [reinos.nome(E, r), 'nome']); P1 = RM.paga_cidadao(E, EU)
confere(any('jura REINO nome' in x for x in L) and E['gente'][EU]['marca']['cidadania'][r]['deve'] > h + 3 and not P1, f'o dever do lado paga o de cidadão, uma vez: {str(t)[:90]}')

print('P2.10 · o segundo passo do inimigo: a resposta de cada lado ligado')
ruins = []; tipos = {}
for k in F:
    E = novo(); com_lado(E, k); q = next(x for x in RM._perto_gente(E, EU, 2) if x != EU)
    try:
        ef, t = RM._resposta(E, EU, k, q)
        assert t and '{' not in t and ef is not None
        if ef: estado.aplica(E, 'variedade', ef, quem=[EU], texto='(segredo do Mestre) resposta')
        tipos[T.RESPOSTA[k][0]] = tipos.get(T.RESPOSTA[k][0], 0) + 1
    except BaseException as x: ruins.append((k, str(x)[:90]))
confere(not ruins and prata(E) == prata(novo()), f'{len(F)} lados respondem e o gravador aceita {tipos} {ruins[:3]}')
E = novo(); com_lado(E, 'fila'); RM._inimigo_anda(E, EU)
for n in range(2):
    m = RM._atual(E, EU); m['faltas'] = 1; ap(E, RM._poe_ramo(EU, m)); E['relogio']['dia'] = max(E['relogio']['dia'] + 1, m['inimigo']['d']); RM._inimigo_anda(E, EU)
confere((RM._atual(E, EU).get('inimigo') or {}).get('passo') == 2 and any('rebit' not in x and 'fila' in x for x in recados(E)), f'o passo 2 usa a resposta do lado e vira recado: {[x for x in recados(E) if "fila" in x][:1]}')

print('P2.11 · trair, cada par ligado')
ruins = []; pagas = []
for par in TR.PARES_FEITOS:
    E = novo(); k = TR.PARES[par][1]; com_lado(E, k); m = RM._atual(E, EU); m['par'] = par
    gp = RM._perto_gente(E, EU, 0); v, q, c = gp[0], gp[1], gp[2]
    ap(E, ['pessoa', v, f'afeto.{EU}', 'soma', dict(a=60, r=0)], ['pessoa', q, 'moedas', 'soma', 100])
    m['inimigo'] = dict(pid=q, passo=2, d=E['relogio']['dia'] + 99); ap(E, RM._poe_ramo(EU, m)); RM._oferta_trai(E, EU)
    of = E['mundo']['oculto'].get('ramos/oferta')
    if not of: ruins.append((par, 'sem oferta')); continue
    P0 = prata(E); t = calado(RM.c_trai, E, EU, ['sim'], {})
    if str(t).startswith('SAIU') or abs(prata(E) - P0) > 1e-6 or RM._atual(E, EU).get('par2') != TR.PARES[par][2]: ruins.append((par, str(t)[:120]))
    else: pagas.append((par, T.TRAI_ALEM[par], str(t).split('não esquece.')[-1][:60]))
confere(not ruins, f'{len(TR.PARES_FEITOS)} pares: paga dita e feita, prata do mundo igual, os dois lados {ruins[:3]}')
for x in pagas[:20]: print('      ', x)

print('P2.12 · a lei do reino')
import reinos
E = novo(); com_lado(E, 'folha_rasgada'); orv = next(l for l in E['lugares'] if l != E['gente'][EU]['lugar'] and E['lugares'][l].get('pop')); R0 = reinos.reino_de
reinos.reino_de = lambda E, l: 'r_orvalia' if l == orv else R0(E, l)
if orv:
    casa = E['gente'][EU]['lugar']; ap(E, ['pessoa', EU, 'lugar', 'poe', orv]); RM._lei(E, EU)
    confere(not RM._atual(E, EU).get('dorme') and any('proibido' in x for x in recados(E)), 'a primeira chegada é só aviso')
    E['relogio']['dia'] += 1; RM._lei(E, EU); confere(RM._atual(E, EU).get('dorme') == 'lei' and not ramos.ativo(E, EU, 'folha_rasgada'), 'no dia seguinte o ato dorme ali')
    t = calado(RM.c_lei, E, EU, ['insiste', 'sim'], {}); confere(not str(t).startswith('SAIU') and not RM._atual(E, EU).get('dorme'), f'insistir acorda e cobra: {str(t)[:110]}')
    ap(E, ['pessoa', EU, 'lugar', 'poe', casa]); RM._lei(E, EU); confere(not RM._atual(E, EU).get('insiste'), 'saiu da terra: a insistência acaba')
reinos.reino_de = R0

print('P2.13 · a falta que Orvália compra, a discussão do grupo, a lição')
E = novo(); com_lado(E, 'fila'); m = RM._atual(E, EU); m['faltas'] = 1; ap(E, RM._poe_ramo(EU, m), ['pessoa', EU, 'marca.nos', 'poe', {'n1': dict(de='casa_mae', valor=20, juro=0, vence=E['relogio']['dia'] + 90, desde=E['relogio']['dia'], penhor=None, tipo='sangue')}])
RM._compra_falta(E, EU); cx = next(((i, x) for i, x in caixa.abertos(E) if 'Orvália' in x['pede']), None)
confere(bool(cx), 'a oferta chega à caixa')
if cx:
    calado(caixa.responde, E, cx[0], 'a'); RM._compra_falta(E, EU); confere(RM._atual(E, EU).get('faltas') == 0 and E['gente'][EU]['marca']['nos']['n1']['valor'] == 30, 'a falta some e o nó sobe 10')
E = novo(); com_lado(E, 'porta'); q = next(k for k in RM._perto_gente(E, EU, 0) if not E['gente'][EU].get('lacos', {}).get(k))
ap(E, ['pessoa', EU, f'lacos.{q}', 'poe', 'amigo'], ['pessoa', q, f'lacos.{EU}', 'poe', 'amigo'], ['pessoa', q, 'marca.ramo', 'poe', RM._novo_ramo(E, q, 'praca', 'aco')])
for i in range(90):
    E['relogio']['dia'] += 1; RM._discussao(E, EU)
    for xid, x in list(caixa.abertos(E)):
        if 'de que lado' in x['pede']: calado(caixa.responde, E, xid, 'c')
    if not E['gente'][EU]['lacos'].get(q): break
confere(not E['gente'][EU]['lacos'].get(q), f'calar três vezes: um vai embora (no dia {i})')
E = novo(); q = next(k for k in RM._perto_gente(E, EU, 0))
ap(E, ['pessoa', q, 'marca.ramos_velhos', 'poe', ['fila']], ['pessoa', q, 'memoria', 'junta', dict(de=EU, o_que='me ajudou', peso=3, dia=E['relogio']['dia'])])
t = calado(RM.c_licao, E, EU, [q], {}); confere(RM.fez(E, EU, 'fila')[0], f'a lição de quem perdeu vale o FEZ: {str(t)[:100]}')

print('P2.14 · a classe que a rua dá')
import luta
for K, d in T.DADAS.items():
    E = novo(); h = E['relogio']['dia']
    if d['c']: ap(E, ['pessoa', EU, 'marca.ramo_conta', 'poe', {d['c']: d['n']}])
    else:
        q = next(x for x in RM._perto_gente(E, EU, 0)); modelo = next(it for it in E['itens']['itens'].values() if it.get('tipo') == 'arma')
        for i in range(6): E['itens']['itens'][f'prova{i}'] = dict(modelo, id=f'prova{i}', feito_por=EU, dono=q, uso=None)
    RM._dadas(E, EU); x = RM.dada(E, EU)
    ok1 = bool(x) and x[0] == K and x[1] == 1
    for passo in range(2):
        if d['c']: ap(E, ['pessoa', EU, 'marca.ramo_conta', 'poe', {d['c']: d['n'] + passo + 1}])
        else:
            i = 6 + passo; E['itens']['itens'][f'prova{i}'] = dict(modelo, id=f'prova{i}', feito_por=EU, dono=q, uso=None)
        E['relogio']['dia'] += 1; RM._dadas(E, EU)
    x = RM.dada(E, EU); tela = RM.dada_mesa(E)
    confere(ok1 and x and x[1] == 3 and tela, f'{K}: boca, rua, pele ({x}) e a tela diz: {tela[0][:70] if tela else ""}')
    t = calado(RM.c_dada, E, EU, ['nega'], {})
    if K in ('toque', 'na_frente'): confere(not RM.dada(E, EU) and 'lembram' in str(t), f'{K}: negar é um ato feito: {str(t)[:80]}')
    else: confere(str(t).startswith('SAIU'), f'{K}: negar sem o feito recusa: {str(t)[:90]}')
    if RM.dada(E, EU):
        t = calado(RM.c_dada, E, EU, ['veste', 'sim'], {}); confere(RM.dada(E, EU)[2] == 'veste', f'{K}: vestido: {str(t)[:70]}')
        if K == 'armeiro':
            fid = next((k for k, f in (E['mundo'].get('frentes') or {}).items() if not f.get('fim')), None)
            if fid:
                onde = E['mundo']['frentes'][fid]['onde']; D = copy.deepcopy(E['gente'][EU]['marca']['dada']); D[K]['onde'] = onde; ap(E, ['pessoa', EU, 'marca.dada', 'poe', D])
                t = calado(RM.c_dada, E, EU, ['segura'], {}); confere(G.soma('frente.anda', E, fid, E['mundo']['frentes'][fid]) <= -1, f'o não dele segura a frente: {str(t)[:80]}')
    if K == 'ultimo': E1 = pickle.loads(pickle.dumps(E)); estado.da_etapa_registra(E1)
# na luta: quem cai ao lado do que Voltou vive
E = E1; q = next(k for k in RM._perto_gente(E, EU, 0))
S = luta.nova([estado.lutador(E, EU), estado.lutador(E, q)], [estado.lutador(E, next(k for k in RM._perto_gente(E, EU, 0) if k != q))], var=True, quieto=True)
a, b = S['L'][0], S['L'][1]; b['x'] = a['x']; b['estado'] = 'morto'; b['morte'] = [0, 3]; G.avisa('luta.caiu', S, b)
confere(bool(a.get('ramo_dada')) and b['estado'] == 'caido' and b['morte'][0] == 3, f"na luta: o aliado colado fica caído e vivo ({b['estado']}, {a.get('ramo_dada')})")
E = novo(); S0 = luta.nova([estado.lutador(E, EU)], [estado.lutador(E, q)], var=True, quieto=True)
confere(not S0['L'][0].get('ramo_dada') and not S0.get('dada_frente'), 'sem nome da rua a luta é a de sempre')

print('P2.15 · a encomenda do lado')
import encomendas, tabelas_encomendas as XE
E = novo(); C = encomendas._candidatos(E, EU); cl = [c for c in C if c[0] == 'lado']
confere(bool(cl), f'há quem peça do jeito do lado ({len(cl)} de {len(C)})')
if cl:
    p = E['gente'][EU]; xid = None
    p['maestria']['forja'] = max(4, p['maestria'].get('forja', 0))
    for c in cl:
        xid = calado(encomendas.pede, E, EU, escolha=c)
        if xid and not str(xid).startswith('SAIU'): break
    confere(bool(xid) and 'para quem' in E['mundo']['caixa'][xid]['pede'], f"o pedido chega à caixa: {E['mundo']['caixa'].get(xid, {}).get('pede', xid)}")

print('P2.16 · matriz: cada ordem desta parte x onde o personagem está')
ORD = [['dever'], ['cumpre'], ['trai'], ['trai', 'sim'], ['sinal'], ['viu', 'venceu'], ['mestre'], ['trai', 'impede'], ['dada'], ['dada', 'veste', 'sim'], ['dada', 'nega'], ['dada', 'segura'], ['licao', 'eu_3'], ['lei', 'insiste', 'sim']]
def manda(c):
    b = io.StringIO()
    try:
        with contextlib.redirect_stdout(b): ramos.comando(list(c))
    except SystemExit as e:
        if e.code and 'Nada mudou' not in str(e.code) and 'parou' not in str(e.code) and 'uso:' not in str(e.code): return (c, str(e.code)[:100])
    except Exception as e: return (c, repr(e)[:160])
    return (c, 'NOME na tela') if ' NOME' in b.getvalue() else None
def _em(tipo):
    E = novo(); com_lado(E, 'fila'); casa = E['gente'][EU]['lugar']
    longe = next(l for l in sorted(E['lugares']) if l != casa and E['lugares'][l].get('pop'))
    if tipo == 'longe': ap(E, ['pessoa', EU, 'lugar', 'poe', longe])
    if tipo == 'estrada': E['gente'][EU]['marca']['viagem'] = dict(para=longe, chega=10 ** 6, por='estrada')
    if tipo == 'masmorra': E['gente'][EU]['marca']['descida'] = dict(onde=casa)
    if tipo == 'preso': E['gente'][EU]['marca']['cativo'] = dict(onde=casa, ate=10 ** 6); E['gente'][EU]['marca']['preso'] = dict(ate=10 ** 6)
    if tipo == 'luta aberta': E['turno'].setdefault('lutas', []).append(dict(arq='saidas/prova.json'))
    if tipo == 'morto': E['gente'][EU]['estado'] = 'morto'
    return E
for tipo in ('casa', 'longe', 'estrada', 'masmorra', 'preso', 'luta aberta', 'morto'):
    ruins = []
    for c in ORD:
        E = _em(tipo); estado.grava(E); x = manda(c)
        if x: ruins.append(x)
        # as ordens que agem não podem passar onde o personagem não pode
        if tipo in ('estrada', 'masmorra', 'preso', 'luta aberta', 'morto') and c[-1] == 'sim':
            E2 = calado(estado.carrega)
            if E2['relogio']['dia'] != E['relogio']['dia']: ruins.append((c, 'gastou tempo'))
    confere(not ruins, f'{tipo}: {len(ORD)} ordens sem exceção e toda recusa diz "Nada mudou" {ruins[:3]}')

print('P2.17 · 40 dias sem prata e sem metal, e o dado sem lado')
E = novo(); com_lado(E, 'fila'); p = E['gente'][EU]; p['moedas'] = 0
for k in list(p.get('carga') or {}):
    if k.startswith(('ferro', 'aço', 'cobre', 'bronze', 'prata', 'minério', 'metal', 'carvão')): p['carga'][k] = 0
n0 = RM._ap.n; dias(E, 40)
confere(RM._ap.n == n0 and ramos.ap_s.n == 0 and p['moedas'] >= 0, f'40 dias sem nada no bolso: sem recusa ({RM._ap.ultimo})')
def dado(E):
    _R.seed(5); h = []
    for i in range(20):
        E['relogio']['dia'] += 1; RM.vira(E); h.append(_R.randrange(10 ** 6))
    return h
A = novo(); B = novo(); estado.da_etapa_registra(A); ha = dado(A); _R.seed(5); hb = []
for i in range(20): hb.append(_R.randrange(10 ** 6))
confere(ha == hb, f'sem lado nenhum a virada não gasta dado (o que fala é o nome da rua e o mundo: {len(recados(A))} recados)')

print(f'P2.9 · {DIAS} dias do jogo de verdade, com as ordens do jogador no meio')
E = novo(); com_lado(E, 'fila'); estado.grava(E); r = random.Random(3); ruins = []; vistos = []; n_cmd = 0
CMDS = [['dever'], ['cumpre'], ['trai'], ['trai', 'sim'], ['sinal'], ['ver'], ['viu', 'venceu'], ['mestre'], ['trai', 'impede'], ['dada'], ['dada', 'veste'], ['dada', 'veste', 'sim'], ['dada', 'nega'], ['dada', 'segura'], ['licao', 'eu_3'], ['lei'], ['lei', 'insiste', 'sim']]
for d in range(DIAS):
    E = calado(estado.carrega); a = E['relogio']['dia']
    p = E['gente'][EU]
    if p['corpo']['fome']: ap(E, ['pessoa', EU, 'fome', 'soma', -p['corpo']['fome']])      # a prova não é sobre comer
    calado(ato.passa, E, EU, M.BLOCOS_DIA, 'dormir', dorme='cama', texto='a prova deixa o tempo passar', para=False)
    if E["gente"][EU]["estado"] != "vivo": print("  parou no dia", d, E["gente"][EU]["estado"], {k: E["gente"][EU].get(k) for k in ("fome", "sono", "cansaco", "pv", "feridas")}); break
    for xid, x in caixa.abertos(E):
        if r.random() < .3: calado(caixa.responde, E, xid, r.choice(sorted(x['opcoes'])))
    estado.grava(E)
    for c in r.sample(CMDS, 4):
        b = io.StringIO(); n_cmd += 1
        try:
            with contextlib.redirect_stdout(b): ramos.comando(list(c))
        except SystemExit as e:
            if not str(e.code).rstrip().endswith('Nada mudou.') and 'parou' not in str(e.code): ruins.append((c, str(e.code)[:120]))
        except Exception as e: ruins.append((c, repr(e)[:160]))
        if 'NOME' in b.getvalue(): ruins.append((c, 'NOME na tela'))
E = calado(estado.carrega)
confere(not ruins, f'{n_cmd} ordens: nenhuma exceção e toda recusa diz "Nada mudou" {ruins[:4]}')
confere(RM._ap.n == 0 and ramos.ap_s.n == 0, f'a virada não teve recusa calada: {RM._ap.n} {RM._ap.ultimo} / {ramos.ap_s.n} {getattr(ramos.ap_s, "ultimo", "")}')
novos = set(map(str, estado.valida(E))) - V0
confere(not novos, f'o mundo valida depois de {E["relogio"]["dia"] - pickle.loads(BYTES)["relogio"]["dia"]} dias: {sorted(novos)[:2]}')

print('o que a entrada credita soma às obras novas; sem cumprir, a sequência recomeça')
E = novo(); L0 = (E['gente'][EU]['marca'].get('oficina_propria') or E['gente'][EU]['lugar']); ramos = RM._R(); cred = [x for _, ef, _, _ in ramos.efeitos_entrada(E) for x in ef if 'ramos/conta/' in str(x[2])]
if cred:
    estado.aplica(E, 'entrada', [['pessoa', EU, 'marca.ramo_conta', 'poe', {}]] + cred, texto='prova'); n0 = RM.conta(E, EU, 'obra_mesmo_fogo').get(L0, 0)
    for lid, quer in ((L0, n0 + 1), ('outra_forja', 0), (L0, 1)):
        estado.aplica(E, 'forjar', RM.soma_ef(E, EU, {'obra_mesmo_fogo': (lid, 1)}), texto='prova'); v = RM.conta(E, EU, 'obra_mesmo_fogo').get(L0, 0); confere(v == quer, f'obra em {lid}: a conta de casa é {v} (esperado {quer})')

print('calar a carta da Porta estando em casa não é faltar; recusar é')
import caixa
for resp in (None, 'b'):
    E = novo(); com_lado(E, 'porta'); q = next(k for k in RM._perto_gente(E, EU, 0)); calado(RM.c_viu, E, EU, ['motivo', 'porta', q, 'pede', 'defesa'], {}); d = None
    for i in range(40):
        dias(E, 1); d = d or RM._atual(E, EU).get('dev')
        for xid, x in caixa.abertos(E):
            if d and xid == d.get('xid') and (resp or x['prazo'] < E['relogio']['dia']): calado(caixa._aplica_opcao, E, xid, resp or x['padrao'])
        if d and not RM._atual(E, EU).get('dev'): break
    n = RM._atual(E, EU).get('faltas', 0); confere(bool(d) and n == (1 if resp else 0), f'resposta {resp}: {n} falta(s)')
E = novo(); com_lado(E, 'estaca'); m = RM._atual(E, EU); m['dev'] = dict(lado='estaca', abre=1, vence=E['relogio']['dia'] - 1); ap(E, RM._poe_ramo(EU, m)); RM._relogio(E, EU)
confere(RM._faltou(E, EU, 'estaca', {}) != RM.T.FALTOU['estaca'], 'sem estaca fincada, a falta diz isso')
m = RM._atual(E, EU); m['fundo'] = 'solto'; ap(E, RM._poe_ramo(EU, m)); confere('solto' in RM.c_dever(E, EU, [], {}), 'quem está solto lê que não há dever')

E = novo(); com_lado(E, 'porta'); q = RM._perto_gente(E, EU, 0)[0]
for negou in (False, True):
    m = RM._atual(E, EU); m['faltas'] = 0; m['dev'] = dict(lado='todo_leito', abre=1, vence=E['relogio']['dia'] - 1, quem=q, **({'negou': True} if negou else {})); m['lado'] = 'todo_leito'; ap(E, RM._poe_ramo(EU, m))
    E['gente'][q]['estado'] = 'morto'; RM._relogio(E, EU); n = RM._atual(E, EU).get('faltas', 0); confere(n == int(negou), f'quem pedia morreu{", e ele já tinha negado" if negou else ""}: {n} falta(s)')

E = novo(); cid = [l for l, x in E['lugares'].items() if x.get('tipo') in ('cidade', 'capital')]; da = [[k for k in E['gente'] if any('a rua daqui' in y for y in RM.gente_ver(E, k)) and E['gente'][k]['lugar'] == l] for l in cid]
confere(all(len(x) <= 1 for x in da) and any(da), f'cada cidade tem uma pessoa a quem a rua deu nome, e a tela do Mestre a mostra de toda a gente sem quebrar: {[len(x) for x in da]}')

print(f'\n{len(FALHAS)} falhas · {time.process_time() - T0:.0f} s de processador')
sys.exit(1 if FALHAS else 0)
