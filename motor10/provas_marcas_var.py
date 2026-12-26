#!/usr/bin/env python3
"""provas_marcas_var.py — A ETAPA DA VARIEDADE, área 2, parte 3: A PROVA DAS MARCAS (marcas_var.py; o desenho: projeto/etapa_variedade/areas/02_efeitos.md, §3, §4, §9, §12).

As metas, escritas ANTES de rodar:
  MA1 O SORTEIO: sem matéria de nome nem núcleo, o peso é o de sempre; com eles, o peso fica entre 0,3 e 5, nenhum efeito passa de 35%, e cada fonte a mais puxa mais.
  MA2 O DECRETO: cada um dos oito faz o que diz, para os dois lados, e acaba (3 rodadas, dono no chão, dono que foge); a luta com decreto anda, guarda-se em JSON, reabre e termina igual.
  MA3 A FORÇA: no duelo de iguais, dito na primeira ação, nenhum decreto passa de +8 pontos nem de -18 (a meta do desenho é -3 a +5: `mede 400` a confere; a folga aqui é o ruído de 120 lutas, e a ação que ele custa);
      com a regra do robô, só dita quando ajuda; nenhuma luta passa de 60 rodadas.
  MA4 A LEMBRANÇA: nasce do que se viveu, uma por peça, pergunta quando já havia outra, e o que ela dá e cobra acontece.
  MA5 O NOME: dez e só dez; sem nome não serve; raspado se cala; quebrado, o poder anda e pousa noutra. Cada poder faz e cobra.
  MA6 A PRESENÇA: muda a frente, o céu, as estradas; cobra; acaba e devolve o que mexeu; duas Míticas se calam; quem é do mundo a usa sozinho.
  MA7 A ENTRADA: nada de prata, dado nem ficha; os ocupados saem do sorteio; até três peças estranhas, nunca do jogador.
  MA8 E CALA: no mundo sem o marco nada disto existe.

Nada é gravado no save: o mundo é gerado, em memória, numa pasta temporária.
Uso: python3 provas_marcas_var.py            tudo (menos de 1 minuto)
     python3 provas_marcas_var.py mede [N] [forcado]   só a força, com N lutas por célula (padrão 500); forcado: dito na primeira ação, sem a regra do robô"""
import contextlib, copy, io, json, os, random, secrets, sys, tempfile, time
sys.dont_write_bytecode = True; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
_TMP = tempfile.TemporaryDirectory(prefix='provas_marcas_'); os.environ['MOTOR10_MUNDO'] = _TMP.name
_R = random.Random(7); secrets.randbelow = lambda n: _R.randrange(n); secrets.choice = lambda x: _R.choice(x)      # o dado do mundo, repetível só aqui

import estado, ato, gera, cria, luta, itens, regiao, oficio, frentes, ceu, peso, viagem, fala, gente, mercado
import ganchos as G, tabelas as T, tabelas_marcas_var as X, tabelas_mundo as M
import cozinha, tabelas_cozinha as KZ, marcas_var as V
from pessoas import padrao, veste
RES = {}; SO = []


def diz(nome, ok, mais=''): RES[nome] = bool(ok); print(('ok     ' if ok else 'FALHA  ') + nome + (f'   {mais}' if mais != '' and not ok else ''))
def q(fn, *a, **k):
    with contextlib.redirect_stdout(io.StringIO()) as b:
        try: r = fn(*a, **k)
        except SystemExit as e: return 'SAIU ' + str(e)
    return b.getvalue() if r is None or r is True else r


# ---------- a luta de banco
def P(nm, fam='espada', nv=50, mv=None, **kw):
    p = veste(padrao(nm, nv, molde='arqueiro' if fam in ('arco', 'besta') else 'guerreiro', **kw), arma=(fam, 2), armadura=('malha', 2), escudo=2 if T.FAMILIAS[fam]['maos'] == 1 else None)
    if mv: p['da_var'] = ['mv']; p['mv'] = copy.deepcopy(mv)
    return p
def mago(nm, mv=None):
    p = veste(padrao(nm, 50, molde='mago', maestria={'arcano': 4, 'cajado': 2}, feiticos=['seta', 'prender', 'escudo', 'lança-de-fogo'], tradicao='arcano'), armadura=('couro', 2), foco=('cajado', 2))
    if mv: p['da_var'] = ['mv']; p['mv'] = copy.deepcopy(mv)
    return p
def D(k, cat=5, iid='x1'): return dict(dec=[dict(iid=iid, k=k, cat=cat, nome='o Aço da Prova')])
def nova(A, B, s=3, **k): S = luta.nova(A, B, var=True, **k); luta.semente(s); return S
def quem(S, n): return next(f for f in S['L'] if f['nome'] == n)
def dito(k, A=None, B=None, **kw): S = nova(A or [P('Eu', mv=D(k))], B or [P('Ele')], inicio=kw.pop('inicio', 'colado'), **kw); V.dita(S, quem(S, 'Eu')); return S, quem(S, 'Eu'), quem(S, 'Ele')


def decretos():
    S, a, b = dito('ninguem_foge'); r = G.primeiro('luta.recusa', S, b, ('fugir',)); r2 = G.primeiro('luta.recusa', S, a, ('fugir',)); diz('Ninguém Foge: ninguém dos dois lados foge, e quem quebra fica', r and r2 and G.primeiro('luta.quebra', S, b, False) == 'fica', (r, r2))
    S, a, b = dito('so_aco'); diz('Só o Aço: nem feitiço nem elixir, dos dois lados', all(G.primeiro('luta.vai_lancar', S, f, 'raio', None) and G.primeiro('luta.recusa', S, f, ('bebe', 'x')) for f in (a, b)))
    S, a, b = dito('um_por_um', B=[P('Ele'), P('Outro')]); o = quem(S, 'Outro'); w = luta.arma_de(S, a); d1, d2, d3 = G.passa('luta.dano', 40, S, a, b, w), G.passa('luta.dano', 40, S, a, o, w), G.passa('luta.dano', 40, S, o, a, luta.arma_de(S, o)); diz('Um Por Um: no par, inteiro; fora do par, metade, para todos', (d1, d2, d3) == (40, 20, 20), (d1, d2, d3))
    S, a, b = dito('ninguem_morre'); b['pv'] = 0; luta._cai(S, b, 5); diz('Ninguém Morre Aqui: cai vivo e firme', b['estado'] == 'caido' and b['morte'] == [3, 0] and not b['sangra'], (b['estado'], b['morte']))
    S, a, b = dito('ninguem_morre'); b['pv'] = 0; luta._cai(S, b, 9999); diz('nem o golpe maciço mata', b['estado'] == 'caido' and b['morte'] == [3, 0], b['estado'])
    S, a, b = dito('meio_dia', B=[dict(P('Ele'), feiticos=['raio'], tradicao='arcano')]); c = copy.deepcopy(b); c.pop('feiticos', None); G.avisa('luta.esconde', S, c); diz('Meio-Dia: o que ele trazia, vê-se', c.get('feiticos') == b.get('feiticos') and b.get('feiticos'), c.get('feiticos'))
    S = nova([P('Eu', mv=D('sem_ordem')), P('Meu')], [P('Ele'), P('Outro')], inicio='perto'); a, m, b = quem(S, 'Eu'), quem(S, 'Meu'), quem(S, 'Ele'); b['guarda'] = 'Outro'; a['controla'] = True; S['ordens']['Meu'] = dict(acao='segurar'); V.dita(S, a)
    sem = b['guarda'] is None and 'Meu' not in S['ordens']; r = q(G.primeiro, 'luta.ordem', S, m, 'segurar'); r2 = G.primeiro('luta.recusa', S, b, ('animar',)); V._acaba(S); diz('Cada Um Sabe de Si: nem guarda nem ordem nem brado; no fim, volta tudo', sem and str(r).startswith('SAIU') and r2 and b['guarda'] == 'Outro' and S['ordens']['Meu']['acao'] == 'segurar', (sem, r, r2, b['guarda']))
    S = nova([P('Eu', mv=D('sem_ordem'), controla=True), P('Meu')], [P('Ele')], inicio='perto'); V.dita(S, quem(S, 'Eu')); q(luta.ordem, S, 'Meu: recuar'); G.avisa('luta.turno', S, quem(S, 'Meu')); diz('a ordem dada depois também não chega', 'Meu' not in S['ordens'], S['ordens'])
    S, a, b = dito('pe_no_chao', inicio='perto'); diz('Pé no Chão: ninguém muda de casa', not luta._livre(S, a, a['x'] + 1, True) and not luta._livre(S, b, b['x'] + 1, True) and G.primeiro('luta.recusa', S, b, ('anda', 1, False, None)))
    S, a, b = dito('quem_fere_sangra'); p0 = b['pv']; G.avisa('luta.golpeou', S, b, a, luta.arma_de(S, b), 40, 'tronco'); diz('Quem Fere Sangra: um quarto volta em quem bateu', p0 - b['pv'] == 10, p0 - b['pv'])
    S, a, b = dito('quem_fere_sangra'); b['pv'] = 1; a['estado'] = 'caido'; G.avisa('luta.golpeou', S, b, a, luta.arma_de(S, b), 40, 'tronco'); diz('o golpe que acaba a luta não derruba os dois', b['pv'] == 1 and b['estado'] == 'pe')
    # o prazo, o dono, o choque
    S, a, b = dito('ninguem_foge'); S['r'] = V._mv(S)['dec']['ate']; G.avisa('luta.fecha_rodada', S); diz('o decreto acaba na terceira rodada', V.decreto(S) is None)
    S, a, b = dito('ninguem_foge'); a['pv'] = 0; luta._cai(S, a, 5); diz('derrubado o dono, a lei cai (e a peça não dorme)', V.decreto(S) is None and not V._mv(S).get('dorme'))
    S, a, b = dito('meio_dia'); a['estado'] = 'fugiu'; V._confere(S); diz('quem foge do que ditou: a lei cai e a peça dorme', V.decreto(S) is None and V._mv(S).get('dorme') == ['x1'])
    for ca, cb, sai in ((5, 5, None), (6, 5, 'pe_no_chao'), (5, 6, 'meio_dia')):
        S = nova([P('Eu', mv=D('pe_no_chao', ca))], [P('Ele', mv=D('meio_dia', cb, 'x2'))]); V.dita(S, quem(S, 'Eu')); V.dita(S, quem(S, 'Ele')); diz(f'dois decretos, {ca} e {cb}: ' + ('caem os dois' if sai is None else 'vale o de aço maior'), V.decreto(S) == sai, V.decreto(S))
    S = nova([P('Eu', mv=D('pe_no_chao'), controla=True)], [P('Ele')]); r = q(luta.ordem, S, 'Eu: chamar decreto'); luta.corre(S, interativo=False); diz('a ordem `chamar decreto` dita', not str(r).startswith('SAIU') and any('PÉ NO CHÃO' in x for x in S['log']), r)
    S = nova([P('Eu', controla=True)], [P('Ele')]); diz('quem não tem, não dita', str(q(luta.ordem, S, 'Eu: chamar decreto')).startswith('SAIU'))
    # guarda e reabre
    era = V.quer; V.quer = lambda S, f, k: True; mal = []; longa = 0
    try:
        for i, k in enumerate(X.DECRETOS):
            faz = lambda: nova([P('Eu', mv=D(k)), P('Meu', 'arco')], [P('Ele', mv=D(list(X.DECRETOS)[(i + 3) % 8], 5, 'x2')), P('Outro')], s=20 + i, quieto=True)
            S = faz(); luta.corre(S); S2 = faz(); T_ = json.loads(json.dumps(S2)); luta.semente(20 + i); luta.corre(T_); longa = max(longa, S['r'])
            if not S['fim'] or (S['fim'], S['r']) != (T_['fim'], T_['r']): mal.append((k, S['fim'], S['r'], T_['fim'], T_['r']))
        S, a, b = dito('sem_ordem'); S = json.loads(json.dumps(S)); luta.corre(S); mal += [] if S['fim'] else ['reaberta']
    finally: V.quer = era
    diz('a luta com decreto dos dois lados termina, e guardada em JSON termina igual', not mal and longa < 60, (mal, longa))
    # a queda e a mancha
    S = nova([P('Eu', 'arco', mv=dict(lembra=dict(a_queda=dict(iid='x', com=None, nome='a Malha'))))], [P('Ele')], inicio='colado'); a = quem(S, 'Eu'); x0 = a['x']; n1 = V._chao(S, a); a['pv'] = a['pvmax'] // 5; ok = V._chao(S, a) is None and V._acao(S, a, ('chao',)); diz('a queda: só abaixo de um quarto; rola para trás; uma vez', n1 and ok and 1 <= abs(a['x'] - x0) <= 2 and V._chao(S, a), (n1, ok, a['x'] - x0))
    S = nova([P('Eu', mv=dict(lembra=dict(a_vergonha=dict(iid='x', com=None, nome='a Faca'))))], [P('Ele')]); b = quem(S, 'Ele'); b['pv'] = int(b['pvmax'] * 0.3); r = G.primeiro('luta.quebra', S, b, False); b['pv'] = b['pvmax']; diz('a mancha: ferido, ele se rende em vez de fugir', r == 'rende' and G.primeiro('luta.quebra', S, b, False) is None, r)
    S = nova([P('Eu', mv=dict(poupa={'z9': 'Ele'}))], [P('Ele')]); a, b = quem(S, 'Eu'), quem(S, 'Ele'); S['itens'][a['arma']['item']]['id'] = 'z9'; diz('a que Poupa: não o fere', G.passa('luta.dano', 40, S, a, b, luta.arma_de(S, a)) == 0)


def pares(a, b, n):
    """n lutas, cada uma com a sua semente: a mesma luta com e sem o decreto só se separa quando ele é dito"""
    R = []
    for i in range(n): luta.semente(1000 + i); R.append(luta.duelos(a, b, 1, var=True))
    return round(sum(r[0] for r in R) / n), sorted(r[1] for r in R)[n // 2]


def mede(N, limpo=True, forca=False):
    era = V.quer
    if forca: V.quer = lambda S, f, k: True
    try: return _mede(N, limpo)
    finally: V.quer = era


def _mede(N, limpo):
    cen = {'1x1 espada': (lambda m: [P('A', mv=m)], lambda: [P('B')]), 'um contra dois mais fracos': (lambda m: [P('A', nv=70, mv=m)], lambda: [P(f'B{i}', nv=40) for i in range(2)]),
           'um contra quatro fracos': (lambda m: [P('A', nv=90, mv=m)], lambda: [P(f'B{i}', nv=20) for i in range(4)]), '3x3': (lambda m: [P('A', mv=m), P('A2'), P('A3', 'arco')], lambda: [P(f'B{i}', 'arco' if i == 2 else 'espada') for i in range(3)]), 'arco contra espada': (lambda m: [P('A', 'arco', mv=m)], lambda: [P('B')]),
           'contra mago': (lambda m: [P('A', mv=m)], lambda: [mago('B')]), 'mago contra espada': (lambda m: [mago('A', m)], lambda: [P('B')]), '2 contra 2 com mago': (lambda m: [P('A', mv=m), P('A2')], lambda: [P('B'), mago('B2')])}
    if SO: cen = {k: v for k, v in cen.items() if any(x in k for x in SO)}
    out = {}
    for n, (a, b) in cen.items():
        if limpo and n != '1x1 espada': continue
        base = pares(lambda: a(None), b, N); L = {}
        for k in X.DECRETOS: r = pares(lambda: a(D(k)), b, N); L[k] = (r[0] - base[0], r[1])
        out[n] = L
        if not limpo: print(f'{n:28s} base {base[0]}% ({base[1]} rodadas) | ' + ' · '.join(f"{k} {v[0]:+d} ({v[1]})" for k, v in L.items()), flush=True)
    return out


# ---------- o mundo de prova
_E0 = {}
def mundo(marco=True, s=1):
    if s not in _E0: _E0[s] = q(gera.mundo, s)[0]; q(cria.nasce, _E0[s], 'humano', 2, 'fio', 'Prova'); q(peso.entrada, _E0[s])
    E = copy.deepcopy(_E0[s])
    if marco: estado.aplica(E, 'entrada', [['mundo', 'oculto', 'entrada/variedade', 'poe', 1]], texto='a etapa, na prova')
    estado.da_etapa_registra(E); return E, estado.eu(E)
def poe(E, tipo, cat, **k): estado.aplica(E, 'gera', [['item', 'nasce', itens.item(tipo, cat, **k)]], texto='a peça da prova'); return f"i{E['itens']['seq']:04d}"
def dela(E, i, **k): estado.aplica(E, 'mestre', [V._p(E, i, a, b) for a, b in k.items()], texto='a marca da prova')
def morre(E, m): E['gente'][m].update(estado='morto', moedas=0, carga={})
def veste_(E, pid, i, uso): [estado.aplica(E, 'mestre', [['item', k, 'uso', 'poe', None]], texto='tira') for k, it in list(E['itens']['itens'].items()) if it.get('dono') == pid and it.get('uso') == uso]; estado.aplica(E, 'mestre', [['item', i, 'uso', 'poe', uso]], texto='veste')
def vira(E, n=1):
    for _ in range(n): E['relogio']['dia'] += 1; V.virada(E)
def outro(E, pid, n=0): return sorted(k for k, x in E['gente'].items() if x['lugar'] == E['gente'][pid]['lugar'] and x['estado'] == 'vivo' and k != pid and x.get('papel') != 'criança')[n]
def cli(E, *a): return q(V.cli, E, list(a))
_n = [0]
def briga(E, pid, B, A=(), antes=None, **c):
    """uma luta do mundo, do cenário ao fecho"""
    _n[0] += 1; arq = os.path.join(_TMP.name, f'c{_n[0]}.json'); s = os.path.join(_TMP.name, f'l{_n[0]}.json'); json.dump(dict(c, A=[dict(id=pid)] + list(A), B=B), open(arq, 'w')); E['turno'].setdefault('lutas', [])
    tela = luta.situacao; luta.situacao = tela if _n[0] == 1 else lambda S, *a, **k: ''      # (o ensaio da tela é caro: uma vez basta)
    try: r = q(ato.luta_nova, E, arq, s)
    finally: luta.situacao = tela
    if not os.path.exists(s): return r, None
    S = json.load(open(s)); luta.semente(5)
    if antes: antes(S)
    [f.pop('controla', None) for f in S['L']]; q(luta.corre, S); r = q(ato.luta_fecha, E, S, s); return r, S


def lembrancas():
    E, pid = mundo(); i = poe(E, 'arma', 2, dono=pid, familia='espada'); veste_(E, pid, i, 'arma'); p = E['gente'][pid]; p['pv'] = estado.pv_max(p)
    def tres(S): quem_ = next(f for f in S['L'] if f.get('id') == pid); quem_['mv_bichos'] = {'lobo': 3}; quem_['pv'] = quem_['pvmax'] = 900
    r, S = briga(E, pid, [dict(bicho='lobo')], antes=tres); L = V._r(E, i).get('lembra') or {}; diz('o cheiro: a terceira fera da espécie, e a arma lembra', L.get('k') == 'o_bicho' and L.get('com') == 'lobo' and 'passou a lembrar' in str(r), (L, str(r)[-300:]))
    r, S = briga(E, pid, [dict(bicho='lobo')], antes=lambda S: next(f for f in S['L'] if f.get('id') == pid).update(pv=900, pvmax=900)); diz('ao abrir contra ela, o cheiro diz o que ela traz, e a página entra no caderno', any('conhece o cheiro' in x for x in S['log']) and __import__('caderno').sabe(E['gente'][pid], 'esp/lobo'), [x for x in S['log'] if 'cheiro' in x])
    f = next(f for f in S['L'] if f.get('id') == pid); b = next(x for x in S['L'] if x.get('bicho')); diz('e ela vai primeiro nele', G.primeiro('luta.alvo', S, b, [(f, 0)]) == (f, 0))
    ef, t = V.lembra_ef(E, pid, i, 'a_vergonha', None); estado.aplica(E, 'variedade', ef, texto='x'); diz('com uma lembrança, a outra pergunta', 'PERGUNTA' in t and V._r(E, i)['lembra']['k'] == 'o_bicho' and any('PERGUNTA' in x for x in V.mesa(E)), t)
    diz('a mesa cabe na cota', sum(len(x.encode()) + 1 for x in V.mesa(E)) <= 250, sum(len(x.encode()) for x in V.mesa(E)))
    r = cli(E, 'lembra', i, 'sim'); diz('`lembra sim` troca', V._r(E, i)['lembra']['k'] == 'a_vergonha' and not V._r(E, i).get('lembra_novo'), r)
    k = outro(E, pid); E['gente'][k]['papel'] = 'guarda'; a = [x for x in G.junta('fala.conta', E, pid, k, 0, 'firme') if 'mancha' in x[1]]; E['gente'][k]['papel'] = 'ladino'; b = [x for x in G.junta('fala.conta', E, pid, k, 0, 'firme') if 'mancha' in x[1]]; diz('a mancha pesa na fala com o honesto, e só com ele', a and a[0][0] == -6 and not b, (a, b))
    ef, t = V.lembra_ef(E, pid, i, 'o_bicho', 'lobo', 'lobo'); estado.aplica(E, 'variedade', ef, texto='x'); vira(E, 3); diz('sem resposta em três dias, fica a velha', V._r(E, i)['lembra']['k'] == 'a_vergonha' and not V._r(E, i).get('lembra_novo'))
    # o ombro
    e = poe(E, 'escudo', 2, dono=pid); veste_(E, pid, e, 'escudo'); k = outro(E, pid); dela(E, e, lembra=dict(k='a_guarda', com=k, dia=1)); a = [x for x in G.junta('fala.conta', E, pid, k, 0, 'firme') if 'ombro' in x[1]]; G.junta('fala.depois', E, pid, k, True, 'firme'); b = [x for x in G.junta('fala.conta', E, pid, k, 0, 'firme') if 'ombro' in x[1]]; diz('o ombro: um degrau a menos com quem ele guardou, uma vez a cada 28 dias', a and a[0][0] == 6 and not b, (a, b))
    def ombro(S): f = next(f for f in S['L'] if f.get('id') == pid); f['mv_ombro'] = k; f['pv'] = f['pvmax'] = 900
    dela(E, e, lembra=None); briga(E, pid, [dict(bicho='lobo')], antes=ombro); diz('quem levou o golpe no lugar de alguém ganha o ombro', (V._r(E, e).get('lembra') or {}).get('com') == k, V._r(E, e))
    # a saudade
    m, h = outro(E, pid, 1), pid; j = poe(E, 'amuleto', 2, dono=m); vira(E); morre(E, m); E['gente'][h].setdefault('lacos', {})[m] = 'amigo'; estado.aplica(E, 'mestre', [['item', j, 'dono', 'poe', h]], texto='x'); vira(E); diz('a saudade: de um morto a quem o conheceu', (V._r(E, j).get('lembra') or {}).get('k') == 'o_dono_antigo', V._r(E, j))
    veste_(E, pid, j, 'pescoco'); E['gente'][k].setdefault('lacos', {})[m] = 'irmão'; r = G.junta('fala.depois', E, pid, k, True, 'firme'); r2 = G.junta('fala.depois', E, pid, k, True, 'firme'); diz('quem o amou conta uma coisa, uma vez', any('reconhece' in x for x in r) and not any('reconhece' in x for x in r2), r)
    dela(E, j, pede=dict(quem=k, ate=E['relogio']['dia'] + 2)); op = gente.opiniao(E, k, pid)[0]; vira(E, 2); diz('negar a peça pesa', gente.opiniao(E, k, pid)[0] < op and not V._r(E, j).get('pede')); dela(E, j, pede=dict(quem=k, ate=9999)); r = cli(E, 'devolve', j); diz('devolver, também', E['itens']['itens'][j]['dono'] == k and gente.opiniao(E, k, pid)[0] > op, r)
    # a mão
    E, pid = mundo(); p = E['gente'][pid]; f = poe(E, 'ferramenta', 2, dono=pid, oficio='forja'); E['itens']['itens'][f]['oficio'] = 'forja'; dela(E, f, lembra=dict(k='a_obra', com='Rara', dia=1)); b = E['gente'][pid]['carga'].get('metal:1', 0); r = V._fechou(E, pid, None, dict(tipo='forjar', fim='perdeu', oficio='forja', materia={'metal:1': 9}, quem=pid)); r2 = V._fechou(E, pid, None, dict(tipo='forjar', fim='perdeu', oficio='forja', materia={'metal:1': 9}, quem=pid)); diz('a mão: a obra perdida só perde metade, uma vez a cada 28 dias', E['gente'][pid]['carga'].get('metal:1', 0) - b == 4 and r and not r2, (r, r2))
    it = E['itens']['itens'][f]; lid = p['lugar']; v1 = mercado.valor_em(E, lid, it); diz('e a praça paga mais por ela', abs(v1 - mercado.valor(it) * X.RIVAL_PAGA) <= 0.02 * v1 + 1, (v1, mercado.valor(it)))
    foi = False
    for _ in range(400):
        vira(E)
        if E['itens']['itens'][f]['dono'] != pid: foi = True; break
    diz('e um dia o rival manda buscar', foi and any('perguntando' in x for x in E['turno'].get('notas') or []))


def velas(E, pid, iid, m):
    """tenta-se erguer o morto velado, na luta e na masmorra, e não se consegue; o que ninguém velou se ergue"""
    import magia, masmorra
    m2 = outro(E, pid, 2); T = copy.deepcopy(E); morre(T, m2); F1, F2 = q(estado.lutador, T, m), q(estado.lutador, T, m2); sinal = (bool((F1.get('mv') or {}).get('velado')), bool((F2.get('mv') or {}).get('velado')))
    def ergue(quem_, dono=None):
        S = nova([P('Eu', mv=dono)], [P('Bruxo'), P('Corpo')]); c = quem(S, 'Corpo'); c['estado'] = 'morto'; c['mv'] = quem_; q(magia.ergue, S, quem(S, 'Bruxo'), 2); return sum('morto que anda' in f['nome'] for f in S['L']), S['log'][-1]
    a, b, c = ergue(F1.get('mv')), ergue(F2.get('mv') or {}), ergue({}, dict(vela=iid)); diz('  na luta, quem ergue os mortos tenta e não o levanta; o que ninguém velou levanta-se', sinal == (True, False) and a[0] == 0 and 'velou' in a[1] and b[0] == 1, (sinal, a, b)); diz('  com o dono de pé na luta, nenhum corpo se ergue', c[0] == 0, c)
    veste_(E, pid, iid, 'arma'); diz('  e quem a leva entra na luta com isso', (q(estado.lutador, E, pid).get('mv') or {}).get('vela') == iid)
    T = copy.deepcopy(E); lid = T['gente'][pid]['lugar']; estado.aplica(T, 'gera', masmorra.poe(T, masmorra.cripta(T, lid)), texto='a cripta'); so = [s for s in masmorra.salas(T, 'cripta') if masmorra.bichos_de(T, s)]; alvo = 'cripta_3'
    for s in ('cripta_2', alvo): T['lugares'][s]['bichos'] = {}
    T['gente'][pid]['marca']['masmorra'] = dict(masmorra='cripta', sala=alvo, fase='anda', lances=0, caminho=['cripta_1', alvo], com=[]); r = cli(T, 'enterra', iid); T['gente'][pid]['marca'].pop('masmorra', None)
    for _ in range(4): T['relogio']['dia'] += 10; q(masmorra.virada, T)
    diz('  na masmorra, o chefe ergue os seus de novo, menos os da sala que alguém velou', 'dormem de vez' in r and not masmorra.bichos_de(T, alvo) and masmorra.bichos_de(T, 'cripta_2'), (r, masmorra.bichos_de(T, alvo), masmorra.bichos_de(T, 'cripta_2')))


def nomes():
    E, pid = mundo(); p = E['gente'][pid]; T_ = {}
    for n in range(11):
        i = poe(E, 'arma', 4, dono=pid, familia='espada'); r = V._fechou(E, pid, i, dict(tipo='forjar', fim='acertou', oficio='forja', materia={}, quem=pid)); T_[i] = V._r(E, i).get('sing')
    ks = [k for k in T_.values() if k]; vivos = [k for k in X.SINGULARES if V._oc(E).get(f'singular/{k}') is not None]; diz('os nomes são dez e não se repetem; a seguinte nasce calada', len(ks) == len(set(ks)) and len(vivos) == 10 and V._r(E, i).get('calada') and 'calada' in ' '.join(r), (T_, r))
    por = {k: i for i, k in T_.items() if k}; falta = [k for k in X.SINGULARES if k not in por]; diz('(as Únicas que o mundo já tinha ocupam nomes também)', len(por) + len(falta) == 10)
    for k in falta: i = poe(E, 'arma', 4, dono=pid, familia='espada'); velho = V._oc(E)[f'singular/{k}']; estado.aplica(E, 'mestre', [V._m(f'singular/{k}', i), V._p(E, i, 'sing', k), V._p(E, velho, 'sing', None)], texto='x'); por[k] = i
    i = por['abre']; diz('sem nome, não serve', str(cli(E, 'abre', i, 'a arca')).startswith('SAIU')); r = cli(E, 'nome', i, 'Chave de Osso'); diz('o nome pega: na peça, na notícia', E['itens']['itens'][i]['nome'] == 'Chave de Osso' and '?' in r and not V._r(E, i).get('visto'), r)
    for k, j in por.items():
        if k != 'abre': cli(E, 'nome', j, 'Nome ' + k)
    r = cli(E, 'abre', i, 'a arca'); diz('a que Abre: abre, uma vez a cada 7 dias', 'se abre' in r and str(cli(E, 'abre', i, 'a arca')).startswith('SAIU'), r)
    lid = p['lugar']; c = E['lugares'][lid]['estoque'].get('comida', 0); r = cli(E, 'reparte', por['reparte']); diz('a que Reparte: um dia de comida para o lugar', E['lugares'][lid]['estoque']['comida'] > c and str(cli(E, 'reparte', por['reparte'])).startswith('SAIU'), r)
    E['gente'][pid]['corpo']['cansaco'] = 5; E['gente'][pid]['carga'].update({b if b in M.BENS else b + ':0': 99 for x in KZ.PRATOS.values() for b in x['leva']}); r = cozinha.porque_nao(E, pid, 'caldo'); diz('e o dono não sente gosto: prato nenhum lhe faz bem', 'gosto' in str(r), r)
    k = outro(E, pid); r = cli(E, 'poupa', por['poupa'], k); a = [x for x in G.junta('fala.conta', E, pid, k, 0, 'duro') if 'teme' in x[1]]; diz('a que Poupa: a escolha é uma, e a ameaça não pega', V._r(E, por['poupa'])['poupa'] == k and a and str(cli(E, 'poupa', por['poupa'], outro(E, pid, 1))).startswith('SAIU'), (r, a))
    veste_(E, pid, por['pesa'], 'arma'); r = q(fala.conta, E, pid, k, 'medio' if 'medio' in str(fala.degrau_de.__doc__) else 'pequeno', caminho='mentira'); r2 = q(fala.conta, E, pid, k, 'pequeno', caminho='negocio'); diz('a que Pesa: o dono não mente, e negocia', 'mentira não lhe sai' in str(r) and isinstance(r2, dict), (r, str(r2)[:80])); r = cli(E, 'segura', por['pesa'], k); diz('e quem a segura diz a verdade (ou não a toca)', 'mentir' in r or 'não põe a mão' in r, r)
    k9 = outro(E, pid, 3); import gente; estado.aplica(E, 'mestre', gente.lembra(E, k9, pid, 'ajudou-me', 8), texto='x'); E['gente'][k9].setdefault('marca', {})['alma'] = dict(segredo=dict(t='o poço')); r = cli(E, 'segura', por['pesa'], k9); s = V.so_mestre(E); diz('  o segredo de quem a segura vai ao bloco do Mestre, nunca à tela', 'mentir' in r and 'egredo' not in r and 'MESTRE' not in r and any(E['gente'][k9]['nome'] in x and 'segredo' in x for x in s), (r, s))
    estado.aplica(E, 'mestre', [['pessoa', k9, 'marca.alma', 'poe', None]], texto='x')
    j = por['testemunha']; cli(E, 'escuta', j, 'eu não fui'); diz('a que Repete: guarda a frase', 'eu não fui' in cli(E, 'escuta', j)); r = cli(E, 'aponta', por['aponta']); dela(E, por['aponta'], provou=dict(nome='x', id=k, dia=E['relogio']['dia'])); r2 = cli(E, 'aponta', por['aponta']); diz('a que Aponta: sem sangue, para o sangue do dono; com sangue, para quem sangrou', 'sangue' in r and 'cá mesmo' in r2, (r, r2))
    m = outro(E, pid, 2); morre(E, m); r = cli(E, 'enterra', por['guarda_luto'], m); diz('a que Vela: o morto dorme de vez', V.velado(E, m), r)
    velas(E, pid, por['guarda_luto'], m)
    diz('a que Volta: não se vende', G.primeiro('venda.recusa', E, pid, por['volta'], k)); estado.aplica(E, 'mestre', [['item', por['volta'], 'dono', 'poe', k]], texto='x'); vira(E); diz('e volta de quem a levou', E['itens']['itens'][por['volta']]['dono'] == pid and V._r(E, por['volta']).get('visto'))
    v = dict(acampa=True, com=[]); n = dict(tipo='bando', n=3); diz('a que Hospeda: a gente não acha o acampamento; o bicho acha', not G.passa('viagem.encontro', n, E, pid, v) and G.passa('viagem.encontro', dict(tipo='bicho'), E, pid, v) and G.passa('viagem.encontro', dict(n), E, pid, dict(com=[])))
    # herda
    E2, p2 = mundo(); m = outro(E2, p2); j = poe(E2, 'arma', 4, dono=m, familia='espada'); estado.aplica(E2, 'mestre', [V._p(E2, x[5:], 'sing', None) for x, y in V._oc(E2).items() if x.startswith('peca/') and y.get('sing') == 'herda'] + [V._m('singular/herda', j), V._p(E2, j, 'sing', 'herda'), V._p(E2, j, 'ult', m)], texto='x')
    E2['gente'][m]['habilidades'] = {'varrida': dict(grau=3, marcas=9, origem='C', desde=1, dia_grau=None, feitos=[])}; morre(E2, m); estado.aplica(E2, 'mestre', [['item', j, 'dono', 'poe', p2]], texto='x'); vira(E2); cli(E2, 'nome', j, 'Herança'); veste_(E2, p2, j, 'arma'); F = estado.lutador(E2, p2); diz('a que Herda: empresta a melhor técnica do morto', 'varrida' in (F.get('habilidades') or {}) and (F.get('mv') or {}).get('herda', {}).get('k') == 'varrida' and 'varrida' not in (E2['gente'][p2].get('habilidades') or {}), F.get('mv'))
    ca = E2['gente'][p2]['corpo']['cansaco']; r, S = briga(E2, p2, [dict(nome='Ladrão', nivel=5, veste=dict(arma=['maça', 'Comum']))], antes=lambda S: next(f for f in S['L'] if f.get('id') == p2).update(hab_usos={'varrida': 1}, pv=900, pvmax=900)); diz('e cobra o sonho', V._r(E2, j).get('u_herda') == E2['relogio']['dia'] and (estado.lutador(E2, p2).get('mv') or {}).get('herda') is None, r)
    # raspar, e o nome que anda
    E['gente'][k]['papel'] = 'ferreiro'; a = por['reparte']; r = cli(E, 'raspa', a); diz('raspada, cala-se; e a mesma mão não lhe dá outro nome', V._r(E, a).get('sing') and not V._r(E, a).get('nome') and str(cli(E, 'nome', a, 'Outra')).startswith('SAIU'), r)
    E['itens']['itens'][por['aponta']]['dur'][0] = 0; vira(E); s = V._oc(E).get('solto/aponta'); vira(E, X.SOLTO + 1); n = V._oc(E).get('singular/aponta'); diz('a que se partiu solta o nome, e ele pousa numa calada', s is not None and n and n != por['aponta'] and V._r(E, n).get('sing') == 'aponta' and not V._r(E, n).get('calada'), (s, n))
    ks = [V._oc(E).get(f'singular/{k}') for k in X.SINGULARES]; diz('ninguém tem dois, e nada de sobra', len([x for x in ks if x]) == len({x for x in ks if x}) and all(V._r(E, x).get('sing') for x in ks if x and x != 'fora'), ks); diz('o mundo segue inteiro', not estado.valida(E), estado.valida(E)[:3])
    # o decreto no mundo
    E, pid = mundo(); i = poe(E, 'arma', 5, dono=pid, familia='espada'); V._fechou(E, pid, i, dict(tipo='forjar', fim='acertou', oficio='forja', materia={}, quem=pid)); k = V._r(E, i).get('dec'); veste_(E, pid, i, 'arma'); diz('a Lendária nasce com um decreto', k in X.DECRETOS); r = cli(E, 'decreta', i); diz('numa sala, uma vez a cada 28 dias', X.DECRETOS[k]['nome'].upper() in r and V.na_sala(E, E['gente'][pid]['lugar']) and str(cli(E, 'decreta', i)).startswith('SAIU'), r)
    def larga(S): f = next(f for f in S['L'] if f.get('id') == pid); f['mv'].update(dec=[], ditou=[i]); S['mv'] = dict(dorme=[i]); f['pv'] = f['pvmax'] = 900
    briga(E, pid, [dict(nome='Ladrão', nivel=5, veste=dict(arma=['maça', 'Comum']))], antes=larga); F = estado.lutador(E, pid); diz('a peça que dorme: sem efeito nem decreto por 28 dias', V.dorme(E, i) and not (F['equip']['arma'] or {}).get('efeitos') and not (F.get('mv') or {}).get('dec'), V._r(E, i))


def presencas():
    E, pid = mundo(); p = E['gente'][pid]; lid = p['lugar']; l = lambda: E['lugares'][lid]; i = poe(E, 'arma', 6, dono=pid, familia='espada'); mi = lambda j, **k: dela(E, j, mitica=k)
    for e, it in list(E['itens']['itens'].items()):
        if it['cat'] >= 6 and e != i: it['cat'] = 3
    f = dict(onde=lid, molde='bando', tipo='ameaça', dono=None); g = dict(f, molde='seca', tipo='falta'); mi(i, presenca=['porta']); diz('sem presença, a frente anda o de sempre', G.soma('frente.anda', E, 'f1', f) == 0)
    l()['estoque']['comida'] = 5000; r = cli(E, 'presenca', i); diz('a Porta: o assalto não anda, a fome anda', V.presenca(E, lid).get('porta') and G.soma('frente.anda', E, 'f1', f) == -1 and G.soma('frente.anda', E, 'f2', g) == 0, r)
    c = l()['estoque']['comida']; vira(E); diz('e o lugar come o dobro', l()['estoque']['comida'] < c, (c, l()['estoque']['comida'])); diz('uma vez a cada 28 dias', str(cli(E, 'presenca', i)).startswith('SAIU'))
    j = poe(E, 'escudo', 6, dono=pid); diz('duas Míticas na mesma praça se calam', not V.presenca(E, lid) and G.soma('frente.anda', E, 'f1', f) == 0); E['itens']['itens'][j]['cat'] = 1; vira(E, 7); diz('em sete dias os reinos sabem', any('todos os reinos' in str(n) for n in E['mundo']['noticias'].values())); vira(E, 22); diz('e acaba', not V._oc(E).get('presenca/porta'))
    mi(i, presenca=['esquecida'], modo='inteira'); r = cli(E, 'presenca', i); es = [e for e, _ in regiao.estradas(E, lid)]; fe = all(E['lugares'][e].get('fechada') for e in es); d = V._oc(E)['presenca/esquecida']; diz('a Terra Esquecida: as estradas se fecham; a inteira dura 14 dias', fe and d['ate'] - d['desde'] == 14, (r, d)); vira(E, 15); diz('e devolve as estradas', not any((E['lugares'][e].get('fechada') or {}).get('por') == X.PRESENCAS['esquecida']['nome'] for e in es))
    vira(E, 28); mi(i, presenca=['ceu']); r = str(cli(E, 'presenca', i)); r2 = cli(E, 'presenca', i, 'chuva'); d = V._oc(E).get('presenca/ceu') or {}; t = estado.agora(E) + M.BLOCOS_DIA; diz('o Céu: pede qual; a terra obedece, a vizinha leva o contrário', r.startswith('SAIU') and d and ceu._em(E, d['terra'], t) == 'chuva' and (not d.get('vizinha') or ceu._em(E, d['vizinha'], t) == 'calor'), (r, r2, d))
    vira(E, 28); mi(i, presenca=['selo']); a, b = outro(E, pid), outro(E, pid, 1); r = cli(E, 'presenca', i, a, b); r2 = cli(E, 'quebrou', a); diz('a Palavra Jurada: quem quebra adoece', bool(estado_mal(E, a)) and not estado_mal(E, b), (r, r2))
    vira(E, 28); mi(i, presenca=['de_pe']); pr = dict(l().get('produz') or {}); r = cli(E, 'presenca', i); fs = V._oc(E)['presenca/de_pe']['frentes']; vira(E, 29); d = dict(l().get('produz') or {}); diz('o Exército de Pé: ao acabar, a vila produz menos', all(d[k] < v for k, v in pr.items() if isinstance(v, (int, float)) and v > 0), (pr, d)); vira(E, 365); diz('e um ano depois volta', dict(l().get('produz') or {}) == pr and not V._oc(E).get('presenca/de_pe'))
    diz('o mundo segue inteiro depois das presenças', not estado.valida(E), estado.valida(E)[:3])
    # quem é do mundo usa a dele
    E, pid = mundo(); k = next(k for k, x in sorted(E['gente'].items()) if k != pid and x['estado'] == 'vivo' and x.get('papel') in ('senhor', 'nobre', 'capitão')); lid = E['gente'][k]['lugar']; j = poe(E, 'arma', 6, dono=k, familia='espada'); dela(E, j, mitica=dict(presenca=['porta'])); f = next(iter(frentes.ativas(E))); E['mundo']['frentes'][f].update(onde=lid, molde='bando', dono=None)
    vira(E, 28); diz('quem é do mundo ergue a dele quando o cercam', (V._oc(E).get('presenca/porta') or {}).get('quem') == k or V._r(E, j).get('u_presenca') is not None, V._oc(E).get('presenca/porta'))


def estado_mal(E, k): return [x for x in (E['gente'][k].get('maldicoes') or E['gente'][k].get('maldicao') or []) if x]


def sorteio():
    da = {k: V.essencia_do_efeito(k) for k in X.ESSENCIA_DO_EFEITO}; diz('sem fonte, o dado de sempre', V.pesos_de(da, []) is None)
    it = itens.item('arma', 3, familia='espada'); it.update(id='x', efeitos=[], efeitos_livres=3); cabem = oficio.efeitos_que_cabem(it); da = {k: V.essencia_do_efeito(k) for k in cabem}; mal = []; r = random.Random(1); C = {}
    for e in ('sangue', 'peso', 'luz', 'sombra', 'fogo', 'espinho'):
        for n in (1, 2):
            w = V.pesos_de(da, [{e: 1}] * n)
            if w and (max(w.values()) / sum(w.values()) > X.PARTE_MAX + 1e-6 or max(w.values()) > X.PESO_MAX + 1e-9 or min(w.values()) < X.PESO_MIN - 1e-9): mal.append((e, n, w))
        C[e] = [V.chance(it, e, 3, cabem, F, r, 400) for F in ([], [{e: 1}], [{e: 1}] * 2)]
    diz('os pesos ficam entre 0,3 e 5, e ninguém passa de 35%', not mal, mal[:1]); diz('cada fonte a mais puxa mais', all(c[0] < c[1] <= c[2] + 0.04 for c in C.values() if c[0]), {k: [round(100 * x) for x in v] for k, v in C.items()})
    print('       a chance de sair um efeito da essência numa arma Épica (sem fonte, matéria, matéria e núcleo): ' + ' · '.join(f"{k} {'/'.join(str(round(100 * x)) for x in v)}" for k, v in C.items()))
    w = V.pesos_de({'a': 'fogo', 'b': 'luz'}, [{'fogo': 1}] * 2); diz('com dois na lista, nenhum passa da parte igual', w is None or abs(max(w.values()) / sum(w.values()) - 0.5) < 1e-6, w)
    E, pid = mundo(); i = poe(E, 'arma', 3, dono=pid, familia='espada'); it = E['itens']['itens'][i]; diz('no mundo, a peça sem matéria sorteia como antes', G.passa('obra.pesos', {k: 1.0 for k in cabem}, E, dict(quem=pid), it) == {k: 1.0 for k in cabem})
    m = next(iter(__import__('tabelas_materiais').MATERIAIS), None) if _ha('tabelas_materiais') else None
    if not m: it.update(nucleo_essencia='sangue', nucleo_cat=2, nucleo_de='lobo')
    w = G.passa('obra.pesos', {k: 1.0 for k in cabem}, E, dict(quem=pid), dict(it, **({'materia_de': m} if m else {}))); diz('com matéria ou núcleo, os pesos mudam', len(set(w.values())) > 1, w)


def par():
    import tabelas_efeitos_var as TV
    E, pid = mundo(); k = outro(E, pid); c, v = next((c, v) for c, v in TV.COMB.items() if v['pais'][0].rstrip('!') in ('brasa', 'segundo_golpe', 'luz')); a, b = (x.rstrip('!') for x in v['pais']); i = poe(E, 'arma', 3, dono=pid, familia='espada'); estado.aplica(E, 'mestre', [['item', i, 'efeito', 'junta', dict(chave=a)]], texto='x')
    j = poe(E, 'armadura', 3, dono=pid, material='malha'); o = dict(quem=k, para=pid); it = E['itens']['itens'][j]; s = V._par(E, k, o, it); E['gente'][k]['marca'].setdefault('caderno', {})[f'comb/{c}'] = dict(d=1, t='x'); s2 = V._par(E, k, o, it)
    diz('o ferreiro que sabe a combinação puxa o que falta do par; quem não sabe, não', not s and b in s2 and b not in V._par(E, pid, o, it), (c, s, s2))


def _ha(m):
    try: __import__(m); return True
    except ModuleNotFoundError: return False


def entrada():
    import etapa_variedade as EV
    E, pid = mundo(False); u = [i for i, it in E['itens']['itens'].items() if it['cat'] == 4 and it['tipo'] in V.PECAS][:1]; fichas = json.dumps(E['gente'][pid], sort_keys=True); dela_ = {i: json.dumps(it, sort_keys=True) for i, it in E['itens']['itens'].items() if it.get('dono') == pid}
    L = q(EV.entra, E, ('reacoes',))
    diz('a entrada passa pela alfândega (prata, relógio, ficha, mundo inteiro)', isinstance(L, list), L); diz('as peças do jogador ficam como estavam', json.dumps(E['gente'][pid], sort_keys=True) == fichas and all(json.dumps(E['itens']['itens'][i], sort_keys=True) == x for i, x in dela_.items()))
    foi = [i for i, it in E['itens']['itens'].items() if any('ninguém soube dizer' in str(h) for h in it.get('historia') or [])]; diz('até três peças estranhas, uma por dono, de gente viva', len(foi) <= X.ENTRA_N and len({E['itens']['itens'][i]['dono'] for i in foi}) == len(foi) and all(E['gente'][E['itens']['itens'][i]['dono']]['estado'] == 'vivo' for i in foi), foi); print(f'       peças estranhas neste mundo: {len(foi)}')
    diz('os ocupados saem do sorteio', len(V._livres(E)) <= 8, V._livres(E)); s = json.dumps(V.so_mestre(E), ensure_ascii=False); diz('o bloco do Mestre é uma linha', len(V.so_mestre(E)) <= 1 and len(s) < 400, s)
    for _ in range(12): E['relogio']['dia'] += 1; V.virada(E)
    diz('as novidades chegam pela fila, e o mundo segue inteiro', not estado.valida(E) and (V._oc(E).get('chegou/marcas') or []), V._oc(E).get('chegou/marcas'))
    t = time.time(); [V.virada(E) for _ in range(20)]; t = (time.time() - t) / 20; diz('a virada das marcas em até 0,01 s', t <= 0.012, t); print(f'       a virada: {1000 * t:.1f} ms')


def tortos():
    E, pid = mundo(); i = poe(E, 'arma', 4, dono=pid, familia='espada'); f = poe(E, 'arma', 5, dono=pid, familia='espada'); m = poe(E, 'arma', 6, dono=pid, familia='espada'); vira(E); k = outro(E, pid); P_ = [i, f, m, k, 'nada', '', '7', 'sim', 'chuva', 'cela', 'guardado', pid]; r = random.Random(2); mal = []
    for v in V.VERBOS:
        for _ in range(12):
            a = [v] + [r.choice(P_) for _ in range(r.randint(0, 3))]
            try: s = cli(E, *a)
            except Exception as x: mal.append((a, repr(x))); continue
            if not s: mal.append((a, s))
    diz('palavra torta em comando recusa com uma frase, e nada entorta o mundo', not mal and not estado.valida(E), (mal[:3], estado.valida(E)[:3]))


def cala():
    E, pid = mundo(False); i = poe(E, 'arma', 4, dono=pid, familia='espada'); x = json.dumps(E, sort_keys=True, default=str); V.virada(E); diz('sem o marco: a virada, a mesa e o Mestre calam', json.dumps(E, sort_keys=True, default=str) == x and not V.mesa(E) and not V.so_mestre(E)); diz('sem o marco: os comandos recusam', str(cli(E, 'nome', i, 'X')).startswith('SAIU')); diz('sem o marco: a frente e o céu são os de antes', G.soma('frente.anda', E, 'f', {}) == 0 and G.passa('ceu.tempo', 'chuva', E, 'z', 1) == 'chuva')
    S = luta.nova([P('Eu', mv=D('pe_no_chao'))], [P('Ele')], quieto=True); luta.corre(S); diz("sem S['var']: decreto nenhum", not S.get('mv') and S['fim'])


def main(a):
    if a[:1] == ['mede']: SO.extend(x[3:] for x in a if x.startswith('so=')); return mede(int(a[1]) if len(a) > 1 else 500, False, 'forcado' in a)
    t = time.time(); diz('os dicts estão certos', not V._confere_tabelas(), V._confere_tabelas()); G.carrega()
    for f in (sorteio, par, decretos, lembrancas, nomes, presencas, entrada, tortos, cala):
        t1 = time.time(); f(); print(f'       ({f.__name__}: {time.time() - t1:.1f} s)')
    m = mede(120, forca=True)['1x1 espada']; diz('MA3 dito sem pensar no duelo de iguais, nenhum decreto dá vantagem (custa a ação) nem perde a luta sozinho', all(-18 <= v[0] <= 8 for v in m.values()), m); print('       dito na primeira ação: ' + ' · '.join(f'{k} {v[0]:+d}' for k, v in m.items()))
    SO[:] = ['um contra dois']; m = mede(80, False)['um contra dois mais fracos']; diz('MA3 com a regra do robô, em menor número, nenhum prejudica quem dita', all(v[0] >= -3 for v in m.values()) and m['um_por_um'][0] > 0, m)
    print(f'{sum(RES.values())} de {len(RES)} passam ({time.time() - t:.0f} s)'); sys.exit(0 if all(RES.values()) else 1)


if __name__ == '__main__': main(sys.argv[1:])
