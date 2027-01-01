#!/usr/bin/env python3
"""provas_cena_fala.py: a área 11, a parte da fala, dos vivos, da lei do lugar e da palavra. `python3 provas_cena_fala.py [semente]` · `... medida` · `... varredura [N]`"""
import os, sys, json, copy, time, random, tempfile, contextlib, io, hashlib
RAIZ = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, RAIZ)
os.environ.setdefault('MOTOR10_MUNDO', tempfile.mkdtemp(prefix='prova_fala_'))
import ganchos as G, luta as L, provas as P
from provas import _g
import cena, cena_fala as F, indole, tabelas_cena_fala as TF, tabelas_indole as TI
G.carrega(); G.registra_banco()
ARGS = [a for a in sys.argv[1:]]; SEM = int(ARGS[0]) if ARGS and ARGS[0].isdigit() else 11
FALHAS = []; T0 = time.time()


def diz(nome, ok, mais=''):
    print(('ok   ' if ok else 'FALHA') + f' {nome}' + (f'  [{mais}]' if mais else ''), flush=True)
    if not ok: FALHAS.append(nome)


def q(fn, *a, **k):
    with contextlib.redirect_stdout(io.StringIO()): return fn(*a, **k)


def sai(fn, *a, **k):
    try: q(fn, *a, **k); return None
    except SystemExit as x: return str(x)


def cena3(ind=None, na=3, nb=3, nivel=8, semente=5, mo='soldo', **kw):
    L.semente(SEM + semente); a = [_g(f'A{i}', nivel=nivel) for i in range(na)]; b = [_g(f'salteador {i}', nivel=nivel) for i in range(nb)]
    S = L.nova(a, b, quieto=True, var=True, inicio='perto', **kw)
    if ind is not None: indole.poe(S, ind, mo=mo)
    S['r'] = 1
    for f in S['L']: f['controla'] = f['lado'] == 'A'
    return S, {f['nome']: f for f in S['L']}


@contextlib.contextmanager
def dado(v):
    """os 2d20 de cena presos num número"""
    era = cena.rola2; cena.rola2 = lambda: v
    try: yield
    finally: cena.rola2 = era


def diz_(S, f, jeito, alvo, extra=None, passa=True):
    f['turnos_n'] = f.get('turnos_n', 0) + 1
    with dado(999 if passa else -999): return F.fala(S, f, jeito, alvo, extra)


def nomes():
    N = 'cenario abre turno decide ordem acao recusa opcoes lugar linha fixo dano cai caiu golpeou errou feiticou ato fecha esconde volta depois bloco_ef chega dia conta_fala linha_mesa linhas_mestre efeitos_entrada destino quebrou quebra_palavra c_presos c_pergunta c_destino sem_olho fala conta'.split()
    f = [n for n in N if not callable(getattr(F, n, None))]; diz('CF0 todos os nomes combinados existem', not f, str(f))
    f = [n for n in ('veda', 'acordo', 'chance2', 'rola2', 'degrau') if not callable(getattr(cena, n, None))] + [n for n in ('tira', 'de', 'fala_resp', 'ouviu', 'quer_dinheiro', 'sabe_S', 'solto_ef', 'verdade', 'quebra_plano') if not callable(getattr(indole, n, None))]
    diz('CF0 o que a fala pede aos vizinhos existe', not f, str(f))


def igual():
    """sem S['var'], ou com ela e sem índole, coisa nem fala: não muda um byte"""
    def foto(S): return hashlib.md5(json.dumps([S['log'], [(f['nome'], f['estado'], f['pv']) for f in S['L']]], ensure_ascii=False, default=str).encode()).hexdigest()
    def uma(i, var):
        L.semente(SEM * 1000 + i); a = [_g(f'A{k}', nivel=8) for k in range(2)]; b = [_g(f'B{k}', nivel=8) for k in range(2)]
        S = L.nova(a, b, quieto=True, inicio='perto', var=var); L.corre(S); return foto(S)
    for var in (False, True):
        com = [uma(i, var) for i in range(30)]; era = cena.cena_fala; cena.cena_fala = None
        try: sem = [uma(i, var) for i in range(30)]
        finally: cena.cena_fala = era
        diz(f'CF1 sem fala, 30 lutas iguais byte a byte (var={var})', com == sem, f'{sum(x != y for x, y in zip(com, sem))} diferentes')


def contas():
    random.seed(SEM); L.semente(SEM)
    ruim = []
    for p in (10, 18, 26, 33, 45):
        n = 20000; m = sum(cena.rola2() >= p for _ in range(n)) / n
        if abs(m - cena.chance2(p)) > .012: ruim.append((p, round(m, 3), round(cena.chance2(p), 3)))
    diz('CF2 a chance calculada bate com 20000 rolagens', not ruim, str(ruim))
    S, f = cena3({}); a, e = f['A0'], f['salteador 1']; a['atributos'] = dict(a.get('atributos') or {}, Carisma=39); e['vontade_b'] = 5; e['coragem'] = 0; e.pop('ind', None); S.pop('ind', None)
    def pc(): c = F.conta(S, a, 'oferta', e, '40 prata'); return (c['precisa'], round(c['chance'] * 100)) if c else None
    r1 = pc(); ch = F._chefe(S, 'B'); ch['estado'] = 'caido'; e['pv'] = int(e['pvmax'] * .2); r2 = pc(); e['abalado'] = True; r3 = pc()
    diz('CF2 a hora decide: a oferta que era 1 em 4 passa a 2 em 3 e 3 em 4', r1 and r2 and r3 and r1[1] < 35 and r2[1] >= 55 and r3[1] >= 70, f'{r1} {r2} {r3}')
    antes = json.dumps(S, sort_keys=True, default=str); F.conta(S, a, 'oferta', e); F.opcoes(S, a); F.lugar(S); F.recusa(S, a, ('golpe', e['nome'])); F.fixo(S, a, 'defesa', None, e); F.linha(S, a)
    diz('CF2 perguntar não muda a luta nem rola', antes == json.dumps(S, sort_keys=True, default=str))


def jeitos():
    S, f = cena3({}); a, e = f['A0'], f['salteador 1']
    diz_(S, a, 'ameaca', e); diz('CF3 ameaçar que passa põe medo nele', e['medo_fontes'].get('fala', 0) >= 20)
    S, f = cena3({}); a, e = f['A0'], f['salteador 1']; diz_(S, a, 'ameaca', e, passa=False); diz('CF3 ameaçar que falha feio: ele vem em quem falou', e.get('cacado') == 'A0')
    S, f = cena3({}); a, e = f['A0'], f['salteador 1']; diz_(S, a, 'insulto', e)
    diz('CF3 o insulto cega: +2 no acerto, -2 na defesa', F.sem_olho(S, e) and F.fixo(S, e, 'acerto') == 2 and F.fixo(S, e, 'defesa') == -2 and e['cacado'] == 'A0')
    S, f = cena3({}); a, e = f['A0'], f['salteador 1']; e['reac'] = 1; diz_(S, a, 'nome', e); diz('CF3 o nome tira a reação dele', e['reac'] == 0)
    diz('CF3 quem não está por um fio não larga a arma, e a ordem recusa sem gastar', sai(F.ordem, S, a, 'falar largar com salteador 2') is not None)
    S, f = cena3({}); a, e = f['A0'], f['salteador 1']; e['abalado'] = True; diz_(S, a, 'largar', e); diz('CF3 mandar largar rende', e['estado'] == 'rendido' and S['fala']['tirou'] == 1)
    S, f = cena3({}); a, e = f['A0'], f['salteador 1']; e['abalado'] = True; diz_(S, a, 'largar', e, passa=False); diz('CF3 mandar largar que falha: encurralado, +2', e.get('encurralado') and F.fixo(S, e, 'acerto') == 2)
    S, f = cena3({}); a = f['A0']; S['cena_fala'] = dict(A0=dict(bolsa=500)); e = next(o for o in L.de_pe(S, 'B') if o is not F._chefe(S, 'B'))
    diz_(S, a, 'oferta', e, f'{F.preco(S, e)} prata'); diz('CF3 a oferta a um só tira um só, e a prata fica prometida', e['estado'] == 'saiu' and e.get('quite') and len(L.de_pe(S, 'B')) == 2 and S['fala']['prom'][0][2] == 'prata')
    diz_(S, a, 'oferta', F._chefe(S, 'B')); diz('CF3 a oferta ao chefe leva todos e encerra em acordo', not L.de_pe(S, 'B') and S.get('acordo') == 'fala', f"{S.get('acordo')} {S['fim']}")
    S, f = cena3({}); a = f['A0']; S['mundo'] = True; diz('CF3 sem prata não se oferece', sai(F.ordem, S, a, 'falar oferta com salteador 1 por 90 prata') is not None and not S.get('fala'))
    S, f = cena3({}); a = f['A0']; e = next(o for o in L.de_pe(S, 'B') if o is not F._chefe(S, 'B')); F._chefe(S, 'B')['curado'] = 1
    f['salteador 0']['estado'] = 'caido'; f['salteador 0']['estado'] = 'pe'
    for o in L.de_pe(S, 'B'): o['x'] = 4
    for n in ('salteador 0', 'salteador 2'):
        if f[n] is not F._chefe(S, 'B') and f[n] is not e: f[n]['estado'] = 'caido'; f[n]['x'] = 9
    ok = sai(F.ordem, S, a, f"falar semear com {e['nome']} por 4")
    diz('CF3 a dúvida pede um fato verdadeiro', ok is None or 'verdade' in ok or 'fato' in ok, str(ok))
    S.pop('fala', None); S['ordens'] = {}; F._chefe(S, 'B')['lider'] = True; diz_(S, a, 'semear', e, '4'); diz('CF3 a dúvida: ele para de caçar e o chefe não firma ninguém', S['fala']['sem_chefe'].get('B') and F.fixo(S, e, 'coragem') == -L_T(), str(F.fixo(S, e, 'coragem')))
    S, f = cena3({}); a, e = f['A0'], f['salteador 1']; diz_(S, a, 'blefe', e); diz('CF3 o blefe põe medo em quem tem lei a temer', all(o['medo_fontes'].get('fala') == 25 for o in L.de_pe(S, 'B')))
    S, f = cena3({}); a, e = f['A0'], f['salteador 1']; diz_(S, a, 'blefe', e, passa=False); diz('CF3 pego mentindo, tudo o que disser vale 4 a menos', ('mentiu', -4, True) in F._parcelas(S, a, 'ameaca', e, None))
    S, f = cena3({}); a, e = f['A0'], f['salteador 1']; diz_(S, a, 'ameaca', e); n = S['fala']['n']['A']
    diz('CF3 uma fala por turno', not F.fala(S, a, 'ameaca', e) and S['fala']['n']['A'] == n)
    diz('CF3 a segunda vez vale 4 a menos', ('segunda', -4, True) in F._parcelas(S, a, 'ameaca', e, None))
    for _ in range(3): diz_(S, a, 'insulto', e)
    diz('CF3 quatro por lado, e a ordem recusa a quinta', S['fala']['n']['A'] == 4 and sai(F.ordem, S, a, 'falar nome com salteador 1') is not None)
    S, f = cena3({}); a, ali = f['A0'], f['A1']; x = ali['x']; r = F.ordem(S, a, 'falar aviso com A1')
    diz('CF3 o aviso tira o companheiro do lugar sem gastar a ação', r == '' and (ali['x'] != x or any('não tem para onde' in t for t in S['log'])) and 'A0' not in S['ordens'])
    S, f = cena3({}); a, e = f['A0'], f['salteador 1']; S['cena'] = [dict(k='porta')]; era = cena.veda; cena.veda = lambda S, a, b: True
    try: diz('CF3 porta trancada: só se pede trégua ou se manda largar', 'porta' in (sai(F.ordem, S, a, 'falar ameaca com salteador 1') or ''))
    finally: cena.veda = era
    S, f = cena3({}, semente=9); a = f['A0']
    m = [sai(F.ordem, S, a, t) for t in ('falar', 'falar gritar com salteador 1', 'falar oferta', 'amarrar', 'acabar ninguem', 'falar embora')]
    diz('CF3 as recusas não mudam nada', all(m) and not S.get('fala') and not S['ordens'], str([x for x in m if not x]))


def L_T():
    import tabelas; return tabelas.MORAL_LIDER


def tregua():
    S, f = cena3({}); a = f['A0']; ch = F._chefe(S, 'B'); ch['pv'] = int(ch['pvmax'] * .4); S['r'] = 3
    diz_(S, a, 'tregua', ch); tg = S['fala']['tregua']; diz('CF4 a trégua vale na rodada seguinte', tg and not F._tregua(S))
    S['r'] += 1; e = f['salteador 1']
    diz('CF4 na trégua ninguém golpeia sem ordem nova', bool(F.recusa(S, e, ('golpe', 'A0'))) and F.decide(S, e, False)[0] == 'fala')
    for o in (a, e): F.acao(S, o, ('fala', 'tregua_faz', 'embora'))
    F.fecha(S); diz('CF4 os dois vão embora: acaba em trégua, sem quebrar palavra', S.get('acordo') == 'tregua' and not S.get('quebrou_palavra'), str(S.get('acordo')))
    S, f = cena3({}); a = f['A0']; ch = F._chefe(S, 'B'); ch['pv'] = int(ch['pvmax'] * .4); S['r'] = 3; diz_(S, a, 'tregua', ch); S['r'] += 1
    S['ordens']['A0'] = dict(acao='atacar', alvo=ch['nome']); diz('CF4 ordem nova na trégua rompe (não é recusada)', not F.recusa(S, a, ('golpe', ch['nome'])))
    F.golpeou(S, a, ch, None, 3); diz('CF4 golpe na trégua quebra a palavra', S.get('quebrou_palavra') and not S['fala']['tregua'])
    S, f = cena3({}); a = f['A0']; ch = F._chefe(S, 'B'); ch['pv'] = int(ch['pvmax'] * .4); S['r'] = 3; diz_(S, a, 'tregua', ch); S['r'] += 1; F.errou(S, a, ch, None)
    diz('CF4 golpe que erra na trégua também quebra', bool(S.get('quebrou_palavra')))


def vivos_na_luta():
    n = dict(chapa=0, fio=0, tot=0)
    for i in range(60):
        for modo in ('chapa', 'fio'):
            L.semente(SEM * 77 + i); a = [_g('A0', nivel=14)]; b = [_g('salteador 0', nivel=8)]
            S = L.nova(a, b, quieto=True, var=True, inicio='perto'); indole.poe(S, {}); S['L'][0]['chapa'] = modo == 'chapa'; L.corre(S)
            n[modo] += next(f for f in S['L'] if f['nome'] == 'salteador 0')['estado'] == 'rendido'
    diz('CF5 de chapa pega-se mais gente viva', n['chapa'] >= n['fio'] + 15, f"rendidos em 60: chapa {n['chapa']}, fio {n['fio']}")
    S, f = cena3({}); a, e = f['A0'], f['salteador 1']; a['x'] = e['x'] - 1; e['estado'] = 'rendido'
    r = F.ordem(S, a, 'amarrar salteador 1'); F.acao(S, a, S['ordens']['A0']['ac'])
    diz('CF5 amarrar o rendido ao lado', r == '' and e.get('atado'))
    r = F.ordem(S, a, 'acabar salteador 1'); F.acao(S, a, S['ordens']['A0']['ac'])
    diz('CF5 acabar o rendido: a tela diz o preço e a palavra fica quebrada', 'fama' in r and e['estado'] == 'morto' and S['rendido_morto'] == [['A0', 'salteador 1']] and S['quebrou_palavra'])
    n = [0, 0]
    for i in range(40):      # o golpe livre, de chapa, em quem foge com um fio de vida
        S, f = cena3({}, semente=100 + i); a, e = f['A0'], f['salteador 1']; a['x'] = e['x'] - 1; a['chapa'] = True; e['pv'] = 2; e['estado'] = 'fugiu'; L._golpe_livre(S, e, 'pelas costas', quem=[a]); n[0] += e['estado'] == 'rendido' and e['pv'] == 1; n[1] += e['estado'] in ('morto', 'caido') or e['pv'] <= 0
    diz('CF5 o golpe de chapa nas costas de quem foge rende, e não mata', n[0] >= 10 and not n[1], f'de 40: rendidos {n[0]}, derrubados {n[1]}')


# ---------- o mundo ----------
_W = {}


def mundo():
    if not _W:
        import gera, cria, peso, etapa_variedade, estado
        E = q(gera.mundo, 5)[0]; q(cria.nasce, E, 'humano', 2, 'fio', 'Prova'); q(peso.entrada, E); q(etapa_variedade.entra, E, frentes=('cena', 'indole'))
        _W['E'] = E; _W['eu'] = estado.eu(E)
        est = sorted(l for l, v in E['lugares'].items() if v.get('tipo') == 'estrada' and (v.get('bando') or 0) >= 4) or sorted(l for l, v in E['lugares'].items() if v.get('tipo') == 'estrada')
        _W['est'] = est[0]
    import estado
    E = copy.deepcopy(_W['E']); estado.da_etapa_registra(E); eu = _W['eu']; est = _W['est']
    estado.aplica(E, 'mestre', [['pessoa', eu, 'lugar', 'poe', est], ['pessoa', eu, 'moedas', 'soma', 200], ['lugar', est, 'bando', 'soma', max(0, 6 - (E['lugares'][est].get('bando') or 0))]], texto='(segredo do Mestre) da prova')
    return E, eu, est


def lutada(E, eu, est, como=('caido', 'rendido', 'rendido'), fim='A', mo='soldo', inds=('de_soldo', 'mao_fria', 'primeira')):
    import estado
    S, f = cena3({}, na=1, nb=len(como), mo=mo)
    f['A0']['id'] = eu; S['cena_lid'] = [est]; S['fim'] = fim; S['mundo'] = True
    for i, c in enumerate(como):
        o = f[f'salteador {i}']; o['estado'] = c; o['pv'] = 1; o['ind'] = dict(k=inds[i % len(inds)])
    return S, f


def vivos_no_mundo():
    import estado, mercado
    vistos = []
    @G.em('vencido', 99)
    def _v(E, pid, n, que, lid): vistos.append((n, que))
    ruins = []
    for chave in TF.DESTINOS:
        E, eu, est = mundo(); S, f = lutada(E, eu, est); b0 = E['lugares'][est]['bando']; p0 = mercado.prata_do_mundo(E)
        L_ = F.depois(E, S)
        if not F._presos(E): ruins.append((chave, 'sem presos', L_)); continue
        if chave == 'troca':
            pr = dict(F._presos(E), cabo='salteador 0'); estado.aplica(E, 'mestre', [F._o('presos', pr)], texto='(segredo do Mestre) da prova')
        vistos.clear(); m = sai(F.destino, E, eu, 'todos', chave)
        if m: ruins.append((chave, m)); continue
        if chave in ('solta', 'descalca', 'jura', 'mata') and F._presos(E): ruins.append((chave, 'sobrou preso', F._presos(E)))
        if len(vistos) != len(set(n for n, _ in vistos)): ruins.append((chave, 'vencido repetido', vistos))
        if chave == 'entrega':
            povo = next(l for l in sorted(E['lugares']) if __import__('regiao').povoado(E, l)); estado.aplica(E, 'mestre', [['pessoa', eu, 'lugar', 'poe', povo]], texto='(segredo do Mestre) da prova'); F.chega(E, eu)
        for _ in range(40):
            estado.aplica(E, 'tempo', [['relogio', 6]], texto='um dia'); F.dia(E)
        if E['lugares'][est]['bando'] > b0 + 3: ruins.append((chave, 'bando', b0, E['lugares'][est]['bando']))
        if abs(mercado.prata_do_mundo(E) - p0) > 1e-6: ruins.append((chave, 'prata', p0, mercado.prata_do_mundo(E)))
        v = estado.valida(E)
        if v: ruins.append((chave, v[:3]))
    diz('CF7 cada destino aplica, avisa uma vez, o tempo passa, o mundo segue válido e a prata não muda', not ruins and not F._mole.n, str(ruins[:4]) + (f' mole={F._mole.n}' if F._mole.n else ''))
    G._REG['vencido'] = [x for x in G._REG.get('vencido', []) if x[-1] is not _v]
    # a palavra
    E, eu, est = mundo(); estado.aplica(E, 'mestre', [['pessoa', eu, 'fama', 'soma', 10 - E['gente'][eu].get('fama', 0)]], texto='(segredo do Mestre) da prova')
    S, f = lutada(E, eu, est, como=('morto', 'caido')); S['rendido_morto'] = [['A0', 'salteador 0']]; F.depois(E, S)
    viz = E['gente'][eu]['lugar']
    diz('CF4 quebrada a palavra: sabe-se ali por uma estação, a fama paga 3 e o pedido pesa', F.quebrou(E, viz) and E['gente'][eu]['fama'] == 7 and F.conta_fala(E, eu, None) and not estado.valida(E), f"{E['gente'][eu]['fama']}")
    estado.aplica(E, 'tempo', [['relogio', 6 * 100]], texto='cem dias'); diz('CF4 e passa', not F.quebrou(E, viz))
    # o que se prometeu
    E, eu, est = mundo(); S, f = lutada(E, eu, est, como=('saiu',)); S['fala'] = F._f0({}); S['fala']['prom'] = [['A0', 'salteador 0', 'prata', 12]]
    p0 = mercado.prata_do_mundo(E); m0 = E['gente'][eu]['moedas']; ef = F.volta(E, S, f['A0'], eu); estado.aplica(E, 'luta', ef, onde=est, quem=[eu], texto='luta: prova')
    diz('CF6 o prometido sai da bolsa, entra no lugar, e a palavra fica cumprida', E['gente'][eu]['moedas'] == m0 - 12 and abs(mercado.prata_do_mundo(E) - p0) < 1e-6 and E['gente'][eu]['marca']['palavra_dada']['cumpriu'] == 1 and not estado.valida(E))
    E, eu, est = mundo(); S, f = lutada(E, eu, est, como=('saiu',)); S['fala'] = F._f0({}); S['fala']['prom'] = [['A0', 'salteador 0', 'conserto', 0]]
    estado.aplica(E, 'luta', F.volta(E, S, f['A0'], eu), onde=est, quem=[eu], texto='luta: prova')
    estado.aplica(E, 'tempo', [['relogio', 6 * 15]], texto='dias'); F.dia(E)
    diz('CF6 o conserto prometido vira recado com prazo', (E['gente'][eu]['marca'].get('promessa_oficio') or {}).get('xid') and not estado.valida(E) and not F._mole.n, str(E['gente'][eu]['marca'].get('promessa_oficio')))
    # as telas
    E, eu, est = mundo(); S, f = lutada(E, eu, est, mo='divida'); tela = ' '.join(F.depois(E, S)) + F.c_presos(E, []) + F.linha_mesa(E)
    segredo = [k for k in ('mao_fria', 'de_soldo', 'primeira', 'divida', 'SO_O_MESTRE') if k in tela]
    tela2 = F.c_pergunta(E, ['salteador', '0'])
    diz('CF8 a tela não diz a chave da índole nem do motivo', not segredo and 'mao_fria' not in tela2 and len(tela2) > 15, str(segredo) + ' ' + tela2)
    antes = json.dumps(E['mundo'], sort_keys=True); m = [sai(F.c_destino, E, a) for a in ([], ['x'], ['jura', 'ninguem'], ['solta', 'ninguem'])] + [sai(F.c_pergunta, E, [])]
    diz('CF8 comando torto recusa sem mudar nada', all(m) and antes == json.dumps(E['mundo'], sort_keys=True), str(m))


# ---------- a medida ----------
def medida(n=300):
    """quanto a fala fecha lutas de gente: o lado A fala (política de jogador razoável: a melhor com 35% ou mais, da 2a rodada em diante)"""
    liga = [True]
    @G.em('luta.decide', 42)
    def _pol(S, f, pagou):
        if not liga[0] or f['lado'] != 'A' or not S.get('ind') or f.get('controla') or F._tregua(S): return
        if S['r'] < 2 or f['pv'] < f['pvmax'] * .25 or F._fl(S, 'n').get('A', 0) >= 2: return
        m = None
        for j in ('oferta', 'largar', 'tregua', 'semear', 'insulto', 'ameaca'):
            for o in L.inimigos(S, f):
                ex = next((str(k) for k in TF.FATO if F._fato(S, f, k, o)), None) if j == 'semear' else None
                if j == 'oferta' and F.preco(S, o) > F._bolsa(S, f): continue
                c = F.conta(S, f, j, o, ex)
                if c and c['chance'] >= .35 and (not m or c['chance'] > m[0]): m = (c['chance'], j, o['nome'], ex)
        if m: return ('fala', m[1], m[2], m[3])
    era = F._sai
    def _sai(S, *a):
        antes = S['fim']; r = era(S, *a)
        if r and S['fim'] and not antes: S['fechou_na_boca'] = True
        return r
    F._sai = _sai
    def roda(na, nb, fala):
        liga[0] = fala; v = tira = fim = 0
        for i in range(n):
            L.semente(SEM * 31 + i); a = [_g(f'A{k}', nivel=8) for k in range(na)]; b = [_g(f'salteador {k}', nivel=8) for k in range(nb)]
            S = L.nova(a, b, quieto=True, var=True, inicio='perto'); indole.poe(S, {}, mo=('soldo', 'fome', 'divida')[i % 3])
            for f in S['L']:
                if f['lado'] == 'A': S.setdefault('cena_fala', {})[f['nome']] = dict(bolsa=60)
            L.corre(S); v += S['fim'] == 'A'
            fl = S.get('fala') or {}; tira += fl.get('tirou', 0) > 0; fim += S.get('acordo') in ('fala', 'tregua') or bool(S.get('fechou_na_boca'))
        return 100 * v / n, 100 * tira / n, 100 * fim / n
    for na, nb in ((1, 1), (3, 3), (2, 3)):
        s = roda(na, nb, False); c = roda(na, nb, True)
        print(f'  {na}x{nb}: vitória de A sem falar {s[0]:.0f}%, falando {c[0]:.0f}%; a fala tirou alguém em {c[1]:.0f}% (só o inimigo falando: {s[1]:.0f}%); a luta acabou numa fala em {c[2]:.0f}%', flush=True)
        diz(f'MED {na}x{nb} a fala não fecha mais de 25% das lutas', c[2] <= 25, f'{c[2]:.0f}%')
    G._REG['luta.decide'] = [x for x in G._REG['luta.decide'] if x[-1] is not _pol]; F._sai = era


# ---------- a varredura ----------
def varredura(N=250):
    """o jogo de verdade num mundo em pasta temporária: lutas abertas pelo ato.py, ordens sorteadas, gravação e relógio, os vivos decididos, e o tempo passando"""
    import estado, ato, mercado, etapa_variedade
    E, eu, est = mundo(); q(estado.grava, E); R = random.Random(SEM)
    VERBOS = ['atacar {o}', 'atacar {o}', 'atacar {o}', 'atacar {o}', 'atacar {o}', 'atacar {o}', 'atacar {o}', 'atacar {o}', 'falar {j} com {o}', 'falar {j} com {o} por {x}', 'falar aviso com {a}', 'falar sim', 'falar nao', 'falar embora', 'falar pergunta', 'falar recolher {a}', 'de chapa', 'de chapa em {o}', 'de fio',
              'amarrar {o}', 'acabar {o}', 'tomar chifre de {o}', 'atacar {o}', 'atacar {o}', 'atacar {o}', 'esperar', 'render',
              'mexer {c}', 'mexer {c}', 'mexer {c} em {o}', 'cortar ponte', 'mexer beira em {o} puxar', 'medir {o}', 'pular', 'atravessar', 'quero passar', 'quero segurar', 'quero vencer', 'quero vivo', 'trabalhar']
    excecoes = []; invalid = []; recusas = 0; cmds = 0; lutas = 0; n_luta = 0; S = None; arq = None; vistos = set(); vazou = []
    def um(fn, *a):
        nonlocal recusas
        try: return q(fn, *a)
        except SystemExit as x:
            recusas += 1; t = str(x)
            if any(k in t for k in ('Traceback', 'aplica', 'recusad', 'campo')): excecoes.append(('gravador', t[:200]))
            return None
        except Exception as x:
            import traceback; excecoes.append((type(x).__name__, str(x)[:120], traceback.format_exc().splitlines()[-3].strip())); return None
    while cmds < N and time.time() - T0 < 600:
        cmds += 1
        if cmds % 10 == 0: print(f'  ... {cmds} comandos, {lutas} lutas, {time.time() - T0:.0f}s', flush=True)
        E = estado.carrega()
        abertas = [l for l in E['turno']['lutas'] if not l['fim']]
        if abertas:
            arq = estado.arq_abre(abertas[0]['arq']); S = json.load(open(arq, encoding='utf-8')); n_luta += 1
            meu = next((f for f in S['L'] if f.get('id') == eu), None)
            if n_luta > 14: um(ato.luta_larga, E, arq, 'prova'); q(estado.grava, E); continue
            gente = [o['nome'] for o in S['L'] if o['lado'] != meu['lado']]; meus = [o['nome'] for o in S['L'] if o['lado'] == meu['lado'] and o is not meu] or [meu['nome']]
            t = R.choice(VERBOS).format(j=R.choice(list(TF.FALA)), o=R.choice(gente or ['ninguem']), a=R.choice(meus), c=R.choice([c['k'] for c in S.get('cena') or ()] or ['porta']), x=R.choice(['12 prata', '2 comida', 'conserto', 'passagem', '1', '4', 'medo', 'fome', 'Zé', '9999 prata']))
            out = um(ato.luta_roda, E, arq, [f"{meu['nome']}: {t}"])
            if out:
                um(estado.grava, E)
                vistos |= {v for v in ('TRÉGUA', 'SE RENDE', 'Ficam vivos', 'amarra', 'engole', 'de chapa', 'leva ', 'acaba com') if v in out}
                vazou += [k for k in ('mao_fria', 'de_soldo', 'olho_branco', 'conta_certa', 'couro_velho') if k in out]
        else:
            p = E['gente'][eu]
            if p['estado'] != 'vivo': E2, eu, est = mundo(); q(estado.grava, E2); continue
            acao_ = R.choice(['luta', 'luta', 'luta', 'presos', 'destino', 'pergunta', 'dia', 'bloco', 'chega', 'cena', 'cena'])
            if acao_ == 'luta':
                ef = [['pessoa', eu, 'nivel', 'soma', 40 - p['nivel']]] if p['nivel'] < 40 else []
                if (p.get('moedas') or 0) < 100: ef.append(['pessoa', eu, 'moedas', 'soma', 100])
                if p['lugar'] != est: ef.append(['pessoa', eu, 'lugar', 'poe', est])
                if ef: um(estado.aplica, E, 'mestre', ef, None, (), '(segredo do Mestre) da prova')
                lutas += 1; n_luta = 0
                C = dict(A=[dict(id=eu)], B=[dict(nome=f'salteador {i + 1}', nivel=R.choice([1, 2, 4, 30]), veste=dict(arma=['lança', 'Comum'])) for i in range(R.choice([1, 2, 3, 4]))], inicio='perto')
                c = os.path.join(estado.pasta(), 'cen.json'); json.dump(C, open(c, 'w'))
                um(ato.luta_nova, E, c, f'l{lutas}.json')
                continue
            if acao_ == 'cena':
                import cena
                povo = next(l for l in sorted(E['lugares']) if __import__('regiao').povoado(E, l)); a_ = R.choice([['lugar'], ['prepara'], ['desce'], ['paga'], ['prepara', R.choice(list(cena.TC.PREPARO))]])
                if R.random() < .7 and p['lugar'] != povo: um(estado.aplica, E, 'mestre', [['pessoa', eu, 'lugar', 'poe', povo]] + [['pessoa', eu, f'carga.{b}', 'soma', 3] for b in ('comida', 'metal:0', 'carvão')], None, (), '(segredo do Mestre) da prova'); um(estado.grava, E)
                um(cena.comando, a_)
                if a_ in (['lugar'], ['prepara']):
                    p2 = estado.carrega()['gente'][eu]
                    if json.dumps([p2.get('moedas'), p2.get('carga')]) != json.dumps([E['gente'][eu].get('moedas'), E['gente'][eu].get('carga')]): excecoes.append(('gastou só de olhar', str(a_)))
            elif acao_ == 'presos': um(indole.comando, ['presos'])
            elif acao_ == 'pergunta':
                pr = F._presos(E); um(indole.comando, ['pergunta'] + ([R.choice(pr['L'])['n']] if pr else []))
            elif acao_ == 'destino':
                pr = F._presos(E); um(indole.comando, ['destino', R.choice(list(TF.DESTINOS))] + ([R.choice([x['n'] for x in pr['L']] + ['todos'])] if pr else []))
            elif acao_ == 'dia':
                um(estado.aplica, E, 'tempo', [['relogio', 6 * R.choice([1, 1, 2, 8, 30])]], None, (), 'o tempo passa'); um(F.dia, E); um(estado.grava, E)
            elif acao_ == 'bloco':
                ef = F.bloco_ef(E, eu, 'leve', R.random() < .5)
                if ef: um(estado.aplica, E, 'variedade', ef, p['lugar'], (eu,), 'o bloco')
                um(estado.grava, E)
            else:
                povo = next(l for l in sorted(E['lugares']) if __import__('regiao').povoado(E, l))
                if F._presos(E) and F._presos(E).get('anda'):
                    um(estado.aplica, E, 'mestre', [['pessoa', eu, 'lugar', 'poe', povo]], None, (), '(segredo do Mestre) da prova'); um(F.chega, E, eu); um(estado.grava, E)
        E = estado.carrega(); v = estado.valida(E)
        if v: invalid.append(v[:3]); break
    E = estado.carrega()
    for l in [l for l in E['turno']['lutas'] if not l['fim']]: um(ato.luta_larga, E, estado.arq_abre(l['arq']), 'prova')
    for _ in range(100):
        estado.aplica(E, 'tempo', [['relogio', 6]], texto='um dia'); um(F.dia, E)
    v = estado.valida(E); oc = E['mundo'].get('oculto') or {}
    print(f'  {cmds} comandos, {lutas} lutas, {recusas} recusas, visto na tela: {sorted(vistos)}')
    diz('VAR sem exceção e sem campo recusado', not excecoes, str(excecoes[:5]))
    diz('VAR o mundo segue válido, nenhum evento da fala engolido', not invalid and not v and not F._mole.n, str((invalid or v)[:3]) + f' mole={F._mole.n}')
    diz('VAR a tela não diz a índole', not vazou, str(sorted(set(vazou))))
    diz('VAR nada fica pendurado depois de 100 dias', not [k for k in ('amarrados', 'juras', 'resgate') if oc.get(k)] and (not oc.get('presos') or oc['presos'].get('anda')), str({k: oc.get(k) for k in ('presos', 'amarrados', 'juras', 'resgate') if oc.get(k)}))


def pedagio():
    """o inimigo vende a passagem: a proposta chega à mesa; `sim` cobra e encerra; sem resposta possível, o golpe sai na 1a rodada"""
    achou = None
    for sem in range(5, 40):
        S, f = cena3({}, semente=sem); f['A0']['controla'] = True; S['fala'] = F._f0({}); S.setdefault('cena_fala', {})['A0'] = dict(bolsa=10000)
        for i in range(3):
            ac = F.decide(S, f[f'salteador {i}'], False)
            if ac and ac[1] == 'oferta': achou = (S, f, f[f'salteador {i}'], ac); break
        if achou: break
    diz('CF9 o inimigo propõe a passagem (a ordem que ele manda existe)', bool(achou) and achou[3][3] == 'passagem' and achou[3][1] in TF.FALA, str(achou and achou[3]))
    if not achou: return
    S, f, b, ac = achou; b['turnos_n'] = 1; F.acao(S, b, ac); p = S['fala'].get('pede')
    diz('CF9 a proposta chega com `falar sim`', bool(p) and p['n'] > 0 and any('falar sim' in l for l in S['paradas'] + S['log']), str((p, S['paradas'])))
    if not p: return
    antes = F._bolsa(S, f['A0']); r = F.responde(S, f['A0'], True)
    diz('CF9 aceitar cobra o preço e acaba em acordo', S['fim'] == 'impasse' and S.get('acordo') == 'fala' and F._bolsa(S, f['A0']) == antes - p['n'] and S['fala']['prom'], f'{r} {antes} {F._bolsa(S, f["A0"])}')
    # sem prata, ninguém propõe; e a luta corre com o golpe na 1a rodada
    dano = []
    for sem in range(10):
        L.semente(900 + sem); a = [_g(f'A{i}', nivel=8) for i in range(3)]; b_ = [_g(f'salteador {i}', nivel=8) for i in range(3)]
        S = L.nova(a, b_, var=True, inicio='colado'); indole.poe(S, {}, mo='soldo'); S['fala'] = F._f0({}); S['cena_fala'] = {f'A{i}': dict(bolsa=0) for i in range(3)}
        for o in S['L']: o['controla'] = o['nome'] == 'A0'
        S['L'][0]['controla'] = True; L.rodada(S)
        dano.append(any(l.strip().startswith('salteador') and 'golpeia' in l or 'FOGE' in l or 'RENDE' in l for l in S['log']) and not (S.get('fala') or {}).get('pede'))
    diz('CF9 sem prata na bolsa o bando bate já na 1a rodada', all(dano), str(dano))


def sobra_presos():
    """3 rendidos, 1 guarda: leva 1, e 2 ficam por decidir, sem voltar ao bando"""
    E, eu, est = mundo(); S, f = lutada(E, eu, est, como=('rendido', 'rendido', 'rendido')); F.depois(E, S)
    b0 = E['lugares'][est]['bando']; n0 = len(F._presos(E)['L']); m = sai(F.destino, E, eu, 'todos', 'entrega'); p = F._presos(E)
    diz('CF10 entrega sem vaga para todos: o resto fica por decidir e o bando não muda', not m and n0 == 3 and p and len(p['L']) == 3 and len(F._pendentes(p)) == 2 and E['lugares'][est]['bando'] == b0, f"{m} {p and len(p['L'])} bando {b0}->{E['lugares'][est]['bando']}")


def captura_e_fole():
    """a fama é da captura, e não de cada entrega; o fole começa onde há forja, e não na estrada"""
    E, eu, est = mundo(); povo = next(l for l in sorted(E['lugares']) if __import__('regiao').povoado(E, l) and E['lugares'][l].get('oficina') is not None)
    import estado
    põe = lambda **k: estado.aplica(E, 'mestre', [['mundo', 'oculto', 'presos', 'poe', dict(dict(dia=E['relogio']['dia'], bloco=E['relogio']['bloco'], lid=povo, estrada=None, mo='fome', cabo=None, fora=False, anda=False, L=[dict(n=f'salteador {i}', ind='de_soldo', nv=2, como='rendido') for i in range(1, 5)]), **k)]], texto='(segredo do Mestre) da prova')
    estado.aplica(E, 'mestre', [['pessoa', eu, 'lugar', 'poe', povo], ['pessoa', eu, 'carga.comida', 'soma', 3]], texto='(segredo do Mestre) da prova'); põe(); f0 = E['gente'][eu].get('fama', 0)
    t = F.c_presos(E, []); diz('CF11 a tela dos presos diz o pão antes do `solta`', 'leva pão: 1 de comida cada um' in t, t[-300:])
    for i in range(1, 5): F.destino(E, eu, f'salteador {i}', 'entrega')
    diz('CF11 quatro presos entregues um a um: a fama é uma só', not F._presos(E) and E['gente'][eu].get('fama', 0) <= f0 + 1, (f0, E['gente'][eu].get('fama', 0)))
    põe(); E['gente'][eu].setdefault('marca', {})['viagem'] = dict(com=[]); m0 = json.dumps(E['gente'][eu]['marca'], sort_keys=True); _, L_ = F.destino(E, eu, 'salteador 1', 'fole')
    na_estrada = json.dumps(E['gente'][eu]['marca'], sort_keys=True) == m0 and not F._oc(E).get(f'fole/{eu}'); E['gente'][eu]['marca'].pop('viagem'); F.chega(E, eu)
    diz('CF12 na estrada o do fole só vai junto; começa no povoado com forja', na_estrada and (F._oc(E).get(f'fole/{eu}') or {}).get('n') == 'salteador 1' and not estado.valida(E) and not F._mole.n, (na_estrada, F._oc(E).get(f'fole/{eu}'), estado.valida(E)[:2]))


# ---------- a matriz do vencido: lugar x como ficou x o que se decide x repetir ----------
LUGARES = ('povoado', 'estrada', 'ermo', 'masmorra')
COMO = ('rendidos', 'caidos', 'misto', 'fugidos', 'poupados', 'mortos', 'aliado_perdeu', 'aliado_venceu')
DECIDE = tuple(TF.DESTINOS) + ('um_a_um', 'deixa')
CAIXA = ('a', 'b', 'c', 'deixa')


def _base_save():
    import provas_indole as PI, shutil, atexit, estado
    if 'save' not in _W:
        velho = os.environ.get('MOTOR10_MUNDO'); E_, _, _W['save'] = q(PI.do_save, 30); q(estado.grava, E_)
        if velho is not None: os.environ['MOTOR10_MUNDO'] = velho
        atexit.register(shutil.rmtree, _W['save'], True)
    return _W['save']


def caso(lugar, como, nomeado, T):
    """abre a luta pelo comando de verdade do lugar numa cópia nova do save, põe cada um como ficou, e fecha pela conta do lugar. Devolve o que a tela disse e o estado"""
    import shutil, estado, ato, viagem, caca, masmorra, regiao
    d = os.path.join(T, 'w'); shutil.rmtree(d, True); shutil.copytree(_base_save(), d); os.environ['MOTOR10_MUNDO'] = d
    E = estado.carrega(); eu = estado.eu(E); hoje = E['relogio']['dia']; viz = E['gente'][eu]['lugar']
    ef = [['pessoa', eu, 'fama', 'soma', 20 - E['gente'][eu].get('fama', 0)], ['pessoa', eu, 'carga.comida', 'soma', 20]]
    if not nomeado: ef.append(['mundo', 'oculto', 'desafeto/ult', 'poe', hoje])
    else: ef.append(['mundo', 'oculto', 'desafeto/ult', 'poe', hoje - 400])
    est, viz2, outra = next((k, a, b) for k, l in sorted(E['lugares'].items()) if l.get('tipo') == 'estrada' and l.get('passa') in E['lugares'] and not l.get('fechada') for a, b in (l['ponta'][:2], l['ponta'][1::-1]) if regiao.povoado(E, a))
    if lugar != 'povoado': viz = viz2; ef.append(['pessoa', eu, 'lugar', 'poe', viz])
    ally = None
    if como.startswith('aliado'): ally = next(k for k, g in sorted(E['gente'].items()) if k != eu and g.get('estado') == 'vivo' and g.get('lugar') == viz and not g.get('jogador'))
    com = [ally] if ally else []
    if lugar == 'povoado':
        estado.aplica(E, 'mestre', ef, texto='(segredo do Mestre) da prova')
        C = dict(A=[dict(id=eu)] + [dict(id=c) for c in com], B=[dict(nome=f'Salteador {i + 1}', nivel=2, veste=dict(arma=['lança', 'Comum'])) for i in range(3)], inicio='perto', luz=True)
        c = os.path.join(d, 'c.json'); arq = os.path.join(d, 'l.json'); json.dump(C, open(c, 'w')); q(ato.luta_nova, E, c, arq)
    elif lugar == 'estrada':
        enc = dict(tipo='bando', n=3, nivel=2, taxa=5, viu='eles', escuro=False)
        v = dict(estrada=est, sai=viz, para=outra, feitos=1, longe=3, com=com, fase='encontro', desde=estado.agora(E), encontro=enc)
        ef += [['pessoa', eu, 'marca.viagem', 'poe', v], ['lugar', est, 'bando', 'soma', 8 - (E['lugares'][est].get('bando') or 0)], ['estoque', est, 'prata', 'soma', 80 - int(E['lugares'][est].get('estoque', {}).get('prata', 0))]] + [['pessoa', c, 'marca.viagem', 'poe', dict(de=eu)] for c in com]
        estado.aplica(E, 'mestre', ef, texto='(segredo do Mestre) da prova'); q(viagem.atacar, E, eu); arq = estado.arq_abre(viagem.minha(E, eu)['luta'])
    else:
        C = dict(A=[dict(id=eu)] + [dict(id=c) for c in com], B=[__import__('criaturas').no_cenario(b) for b in __import__('bichos').bando('goblin', random.Random(3), n=3)], inicio='perto', luz=True)
        c = os.path.join(d, 'c.json'); arq = os.path.join(d, 'l.json'); json.dump(C, open(c, 'w'))
        if lugar == 'ermo':
            onde = E['lugares'][est]['passa']
            ef.append(['lugar', onde, 'bichos.goblin', 'soma', 8 - (E['lugares'][onde].get('bichos') or {}).get('goblin', 0)])
        else:
            mid, onde = next((k, x) for k, l in sorted(E['lugares'].items()) if l.get('tipo') == 'masmorra' for x in sorted(E['lugares']) if E['lugares'][x].get('masmorra') == k or x.startswith(k + '_'))
            ef.append(['lugar', onde, 'bichos.goblin', 'soma', 8 - (E['lugares'][onde].get('bichos') or {}).get('goblin', 0)])
        estado.aplica(E, 'mestre', ef, texto='(segredo do Mestre) da prova'); q(ato.luta_nova, E, c, arq)
        reg = dict(fase='luta', luta=estado.arq_guarda(arq), com=com, lutas=1)
        if lugar == 'ermo': reg.update(quer='caça', ermo=onde, sai=viz, encontro=dict(especie='goblin', n=3, viu='eles'), feridos=[], blocos=1, ida=1, restam=5, casa=viz)
        else: reg.update(masmorra=mid, sala=onde, encontro=dict(sala=onde, viu='eles'), visto=[onde], tochas=2, caminho=[onde], ordem=[eu], lutas=1, blocos=1, casa=viz)
        estado.aplica(E, 'mestre', [['pessoa', eu, 'marca.' + ('caca' if lugar == 'ermo' else 'masmorra'), 'poe', reg]], texto='(segredo do Mestre) da prova')
    S = json.load(open(arq, encoding='utf-8')); B = [f for f in S['L'] if f['lado'] == 'B']; nm = [f['nome'] for f in B]
    st = dict(rendidos=['rendido'] * 3, caidos=['caido'] * 3, misto=['rendido', 'caido', 'fugiu'], fugidos=['fugiu'] * 3, poupados=['saiu', 'saiu', 'rendido'], mortos=['morto'] * 3,
              aliado_perdeu=['pe'] * 3, aliado_venceu=['rendido', 'rendido', 'morto'])[como]
    for f, e in zip(B, st):
        f['estado'] = e
        if e in ('caido', 'rendido'): f['pv'] = 0 if e == 'caido' else 1; f['morte'] = [1, 0]
        if e == 'saiu': f['quite'] = True
        if e == 'morto': f['pv'] = 0
    for f in S['L']:
        if ally and f.get('id') == ally: f['estado'] = 'rendido'
        if f.get('id') == eu and como == 'aliado_perdeu': f['estado'] = 'caido'
    S['fim'] = 'B' if como == 'aliado_perdeu' else 'A'
    json.dump(S, open(arq, 'w', encoding='utf-8'), ensure_ascii=False)
    b0 = E['lugares'][est].get('bando') or 0 if lugar == 'estrada' else None
    if lugar == 'povoado': tela = q(ato.luta_fecha, E, S, arq)
    else:
        era = ato.luta_fecha; ditas = []
        def fecha(*a, **k): t = era(*a, **k); ditas.append(t); return t
        ato.luta_fecha = fecha
        try: r = q({'estrada': viagem.acerta, 'ermo': caca.acerta, 'masmorra': masmorra.acerta}[lugar], E, eu)
        finally: ato.luta_fecha = era
        tela = '\n'.join(ditas) + '\n' + (r if isinstance(r, str) else json.dumps(r, ensure_ascii=False, default=str))
    estado.grava(E)
    return dict(tela=tela, eu=eu, est=est if lugar == 'estrada' else None, b0=b0, st=st, nm=nm, d=d, ally=ally, fim=S['fim'])


def matriz(curta=False):
    import estado, caixa, mercado, shutil
    velho = os.environ.get('MOTOR10_MUNDO'); T = tempfile.mkdtemp(prefix='prova_matriz_'); ruins = []; ncasos = 0; viram = set(); t0 = time.time()
    mole0 = F._mole.n + cena._mole.n
    import leitura; lig = leitura.LIGADA; leitura.LIGADA = False      # a conta das ordens da tela não é o que se mede aqui, e é o que custa tempo
    SO = [x for x in ARGS if x in LUGARES]
    def um(fn, *a):
        try: return q(fn, *a), None
        except SystemExit as x:
            if any(k in str(x) for k in ('Traceback', 'evento "', 'recusad', 'campo')): raise AssertionError('gravador: ' + str(x)[:200])
            return None, str(x)
    def roda(lugar, como, nomeado, dec, cx, ordem):
        nonlocal ncasos
        if SO and lugar not in SO: return
        ncasos += 1
        if ncasos % 50 == 0 and os.environ.get('MATRIZ_LOG'): print(f'  ... {ncasos} casos, {len({r[0] for r in ruins})} ruins, {time.time() - t0:.0f}s', flush=True)
        nome = f'{lugar}/{como}/{"nome" if nomeado else "sem"}/{dec}/{cx}/{ordem}'
        def mal(*a): ruins.append((nome,) + a)
        try:
            c = caso(lugar, como, nomeado, T); eu = c['eu']; E = estado.carrega(); p0 = mercado.prata_do_mundo(E); fama0 = E['gente'][eu].get('fama', 0)
            telas = [c['tela']]
            pr = F._presos(E); presos = [x['n'] for x in pr['L']] if pr else []
            pid = next((k for k, x in caixa.abertos(E) if (E['gente'].get(x['de']) or {}).get('marca', {}).get('desafeto')), None)
            d = E['mundo']['caixa'][pid]['de'] if pid else None
            vivos = [n for n, e in zip(c['nm'], c['st']) if e in ('rendido', 'caido')] if c['fim'] == 'A' else []
            dono = []
            if d and f'(era ' in c['tela']: dono = [c['tela'].split('(era ', 1)[1].split(')')[0]]
            if sorted(presos + [x for x in dono if x in vivos]) != sorted(vivos): mal('um destino por pessoa', vivos, presos, dono)
            if c['ally'] and any(x not in c['nm'] for x in presos): mal('aliado entre os presos', presos)
            if d and len(presos) != len(vivos) - 1: mal('o de nome também está entre os presos', d, presos, vivos)
            if lugar == 'povoado' and nomeado and vivos and 'fugiu' not in c['st'] and not d: mal('ninguém ganhou nome', vivos)
            if d: viram.add('nome')
            if presos: viram.add('presos')
            def dest():
                if not presos: return
                if dec == 'deixa': return
                if dec == 'troca':
                    estado.aplica(E0(), 'mestre', [F._o('presos', dict(F._presos(E0()), cabo=presos[0]))], texto='(segredo do Mestre) da prova'); estado.grava(_E[0])
                ordens = [['destino', 'mata', n] for n in presos] if dec == 'um_a_um' else [['destino', dec, 'todos']]
                for o in ordens + ordens:
                    out, x = um(indole.comando, o); telas.append(out or x)
                if dec in ('entrega', 'fole'):
                    e2 = estado.carrega()
                    povo = next(k for k in sorted(e2['lugares']) if __import__('regiao').povoado(e2, k) and e2['lugares'][k].get('oficina') is not None)
                    meus = [eu] + ([c['ally']] if c['ally'] else [])
                    estado.aplica(e2, 'mestre', [['pessoa', g, 'lugar', 'poe', povo] for g in meus] + [['pessoa', g, 'marca.' + k, 'poe', None] for g in meus for k in ('viagem', 'caca', 'masmorra') if (e2['gente'][g].get('marca') or {}).get(k)], texto='(segredo do Mestre) da prova')
                    telas.append('\n'.join(q(F.chega, e2, eu) + q(F.chega, e2, eu))); estado.grava(e2)
            _E = [None]
            def E0():
                if _E[0] is None: _E[0] = estado.carrega()
                return _E[0]
            def caixa_():
                if not pid or cx == 'deixa': return
                for _ in range(2):
                    e2 = estado.carrega(); out, x = um(caixa.responde, e2, pid, cx); telas.append(out or x)
                    if out: estado.grava(e2)
            if pid and cx != 'deixa' and cx not in E['mundo']['caixa'][pid]['opcoes']: return
            textos = []
            def olha():
                if pid: textos.append(dict(estado.carrega()['mundo']['caixa'][pid]['opcoes']))
            if ordem == 'caixa_antes': olha(); caixa_(); dest()
            else: dest(); olha(); caixa_()
            for _ in range(10):
                e2 = estado.carrega(); estado.aplica(e2, 'tempo', [['relogio', 6]], texto='um dia'); q(F.dia, e2); q(caixa.virada, e2); estado.grava(e2)
            E = estado.carrega(); tudo = '\n'.join(str(t) for t in telas)
            if estado.valida(E): mal('mundo inválido', estado.valida(E)[:2])
            if abs(mercado.prata_do_mundo(E) - p0) > 1e-6: mal('prata do mundo', p0, mercado.prata_do_mundo(E))
            # a fama: a de entregar é uma (1), a de matar é o maior preço, uma vez (3 rendido, 1 caído); a da vitória não entra (já está em fama0)
            dif = E['gente'][eu].get('fama', 0) - fama0
            if not -3 <= dif <= 1: mal('fama contada mais de uma vez', dif, tudo[-500:])
            if pid:
                x = E['mundo']['caixa'][pid]; dp = E['gente'][d]
                if x['fim'] is None and cx != 'deixa': mal('pedido aberto depois de respondido')
                if 'se rendeu' in x['pede'] and x['fim'] is not None and F._matou(x, x['fim']) and dif > -3 + (1 if 'entrega' in dec else 0): mal('matar quem se rendeu saiu barato', dif)
                if dp.get('estado') == 'vivo' and __import__('re').search(__import__('re').escape(dp['nome']) + r' (morre|morreu)', tudo): mal('vivo dito morto', dp['nome'])
            if (F._presos(E) or {}).get('L') and dec not in ('deixa', 'entrega', 'fole', 'jura', 'troca'): mal('sobrou preso', [y['n'] for y in F._presos(E)['L']])
            # cada frase: quem vive não é dito morto
            idos = sum(e == 'morto' for e in c['st']); import re
            for k_ in re.findall(r'(\d+|um) (?:salteador(?:es)?|goblins?) morre', c['tela'], re.I):
                if (1 if k_ == 'um' else int(k_)) > idos: mal('a conta diz mortos os vivos', k_, idos)
            if vivos and re.search(r'salteadores mortos|(?:Goblins?) (?:morreu|morreram)', c['tela']): mal('vivos ditos mortos', re.findall(r'[^\n]*(?:mortos|morre)[^\n]*', c['tela'])[:2])
            if c['est']:
                fugiu_com_nome = int(not d and '(era ' in c['tela']); maos = min(len(presos), 1 + bool(c['ally']))      # o que fugiu e ganhou nome sai do bando; leva-se um por mão
                b1 = E['lugares'][c['est']].get('bando') or 0; fora = idos + len(vivos) + fugiu_com_nome; volta = c['b0'] - b1
                if not idos <= volta <= fora + sum(e == 'saiu' for e in c['st']): mal('a conta do bando', c['b0'], b1, idos, len(vivos))
                if dec in ('mata', 'um_a_um') and b1 != c['b0'] - fora: mal('quem morreu voltou ao bando', c['b0'], b1, fora)
                if dec == 'entrega' and presos and b1 != c['b0'] - idos - fugiu_com_nome - maos: mal('só o entregue fica fora do bando', c['b0'], b1, idos, fugiu_com_nome, maos)
                if dec == 'deixa' and vivos and b1 != c['b0'] - idos - fugiu_com_nome: mal('sem resposta, os presos voltam ao bando', c['b0'], b1, idos, fugiu_com_nome)
        except (Exception, SystemExit) as x:
            import traceback; mal(type(x).__name__, str(x)[:200], traceback.format_exc().splitlines()[-3].strip())
    try:
        for lugar in LUGARES:
            for como in COMO:
                tem_vivo = como in ('rendidos', 'caidos', 'misto', 'poupados', 'aliado_venceu')
                for nomeado in (False, True):
                    if not tem_vivo and curta: continue
                    decs = DECIDE if tem_vivo else ('mata',)
                    if lugar != 'povoado': decs = tuple(x for x in decs if x in ('solta', 'entrega', 'mata', 'deixa', 'amarra', 'um_a_um')) if tem_vivo else ('mata',)
                    if curta:
                        if como not in ('rendidos', 'caidos') or lugar not in ('povoado', 'estrada'): continue
                        decs = ('mata', 'entrega')
                    for dec in decs:
                        if lugar == 'povoado' and nomeado and tem_vivo:
                            for cx in CAIXA:
                                if curta and cx not in ('b', 'c'): continue
                                for ordem in (('caixa_antes', 'caixa_depois') if dec in ('mata', 'um_a_um', 'entrega', 'deixa') else ('caixa_depois',)): roda(lugar, como, nomeado, dec, cx, ordem)
                        else: roda(lugar, como, nomeado, dec, 'deixa', 'caixa_depois')
    finally:
        shutil.rmtree(T, True); leitura.LIGADA = lig
        if velho is None: os.environ.pop('MOTOR10_MUNDO', None)
        else: os.environ['MOTOR10_MUNDO'] = velho
    nomes_ = sorted({r[0] for r in ruins})
    if ruins and os.environ.get('MATRIZ_LOG'): json.dump(ruins, open(os.environ['MATRIZ_LOG'], 'w'), ensure_ascii=False, default=str, indent=0)
    diz(f'MZ a matriz do vencido ({ncasos} casos, cópia do save): um destino por pessoa, fama e prata uma vez, o bando certo, quem vive não é dito morto', not ruins and F._mole.n + cena._mole.n == mole0 and viram >= ({'nome', 'presos'} if not SO or 'povoado' in SO else {'presos'}), f'{len(nomes_)} casos ruins; {ruins[:3]} mole={F._mole.n + cena._mole.n - mole0} {viram} {time.time() - t0:.0f}s' if ruins else f'{time.time() - t0:.0f}s')


# ---------- de onde vem a pessoa x duas portas, em cada ordem, e 30 dias depois ----------
ORIGENS = ('nome_da_luta', 'volta', 'desafeto_na_cena', 'guardado', 'companheiro', 'gente')
PORTAS = ('cx_a', 'cx_b', 'cx_c', 'prende', 'prende_solta', 'prende_casa', 'ind_mata', 'ind_solta', 'pr_mata', 'pr_entrega', 'nada')


def origem(qual, como, outros, T):
    """a pessoa `k` nasce do jogo (a luta de verdade, aberta e fechada pelo comando do lugar) e cai na mão dele. Devolve (a pasta pronta, k, a tela)"""
    import shutil, estado, ato, viagem, desafeto, quedas, regiao
    chave = os.path.join(T, f'o_{qual}_{como}_{outros}'); d = os.path.join(T, 'w')
    def rota(E): return next((k, a, b) for k, l in sorted(E['lugares'].items()) if l.get('tipo') == 'estrada' and not l.get('fechada') for a, b in (l['ponta'][:2], l['ponta'][1::-1]) if regiao.povoado(E, a))
    def fecha(E, arq, k, fn):
        S = json.load(open(arq, encoding='utf-8'))
        for f in S['L']:
            if f['lado'] != 'B': continue
            e = como if k and f.get('id') == k or k is None and f['nome'] == 'Salteador 1' else outros
            f['estado'] = e; f['pv'] = {'morto': 0, 'caido': 0}.get(e, 1); f['morte'] = [1, 0] if e == 'caido' else f.get('morte') or [0, 0]
            if k is None and f['nome'] == 'Salteador 1': f['nivel'] += 1      # o mais forte é quem ganha nome
        S['fim'] = 'A'; json.dump(S, open(arq, 'w', encoding='utf-8'), ensure_ascii=False); t = q(fn, E, S, arq); estado.grava(E); return t
    def cena_(E, k):
        C = dict(A=[dict(id=E_u)], B=([dict(id=k)] if k else [dict(nome='Salteador 1', nivel=3, veste=dict(arma=['lança', 'Comum']))]) + [dict(nome=f'Salteador {i + 2}', nivel=2, veste=dict(arma=['lança', 'Comum'])) for i in range(2)], inicio='perto', luz=True)
        c = os.path.join(d, 'c2.json'); arq = os.path.join(d, 'l2.json'); json.dump(C, open(c, 'w')); q(ato.luta_nova, E, c, arq); return fecha(E, arq, k, ato.luta_fecha)
    if qual in ('volta', 'desafeto_na_cena'):      # quem fugiu numa luta, ganhou nome, e volta
        caso('povoado', 'fugidos', True, T); E = estado.carrega(); E_u = estado.eu(E); k = max((x for x in desafeto.todos(E)), key=lambda x: E['gente'][x]['marca']['desafeto']['dia'])
    else: caso('povoado', 'mortos', False, T); E = estado.carrega(); E_u = estado.eu(E); k = None
    if qual == 'nome_da_luta': estado.aplica(E, 'mestre', [['mundo', 'oculto', 'desafeto/ult', 'poe', -400]], texto='(segredo do Mestre) da prova')
    if qual in ('guardado', 'companheiro', 'gente'):
        k = next(x for x, g in sorted(E['gente'].items()) if x != E_u and g.get('estado') == 'vivo' and g.get('lugar') == E['gente'][E_u]['lugar'] and g.get('papel') not in ('criança', 'senhor') and not (g.get('lacos') or {}).get(E_u))
        if qual == 'companheiro': estado.aplica(E, 'mestre', [['pessoa', k, f'lacos.{E_u}', 'poe', 'jurado'], ['pessoa', E_u, f'lacos.{k}', 'poe', 'jurado']], texto='(segredo do Mestre) da prova')
        if qual == 'guardado': o_ = outros; outros = 'morto'; cena_(E, k); outros = o_; q(quedas.leva_preso, E, E_u, k)
    if qual == 'volta':
        m = E['gente'][k]['marca']['desafeto']; est, a, b = rota(E)
        estado.aplica(E, 'mestre', [['pessoa', k, 'marca.desafeto', 'poe', dict(m, volta=E['relogio']['dia'])], ['pessoa', E_u, 'lugar', 'poe', a], ['lugar', est, 'bando', 'soma', max(0, 8 - (E['lugares'][est].get('bando') or 0))]], texto='(segredo do Mestre) da prova'); q(desafeto.virada, E)
        v = dict(estrada=est, sai=a, para=b, feitos=1, longe=3, com=[], fase='encontro', desde=estado.agora(E)); v['encontro'] = dict(q(desafeto._encontro, E, E_u, v, k), n=3, nivel=2, conta=[est, 'bando'])
        estado.aplica(E, 'mestre', [['pessoa', E_u, 'marca.viagem', 'poe', v]], texto='(segredo do Mestre) da prova'); q(viagem.atacar, E, E_u)
        ditas = []; era = ato.luta_fecha
        def grampo(*x, **y): r = era(*x, **y); ditas.append(r); return r
        ato.luta_fecha = grampo
        try: tela = fecha(E, estado.arq_abre(viagem.minha(E, E_u)['luta']), k, lambda E, S, arq: viagem.acerta(E, E_u))
        finally: ato.luta_fecha = era
        tela = '\n'.join(ditas) + '\n' + tela
    else: tela = cena_(E, k)
    if qual == 'nome_da_luta': k = next(x['de'] for _, x in __import__('caixa').abertos(E) if str(x['de']).startswith('desafeto_'))
    shutil.copytree(d, chave); return chave, k, tela


def duas_portas(curta=False):
    import re, shutil, estado, caixa, desafeto, quedas, tramas, mercado, leitura, regiao
    velho = os.environ.get('MOTOR10_MUNDO'); T = tempfile.mkdtemp(prefix='prova_portas_'); ruins = []; n = 0; t0 = time.time(); mole0 = F._mole.n + cena._mole.n; lig = leitura.LIGADA; leitura.LIGADA = False; fez = {}; outros_ = []
    SO = [x for x in ARGS if x in ORIGENS]; crimes = []; era = F._crime
    def crime_(*a): r = era(*a); crimes.append(1); return r
    F._crime = crime_
    def abre(w): os.environ['MOTOR10_MUNDO'] = w; return estado.carrega()
    def um(fn, *a):
        try: r = q(fn, *a)
        except SystemExit as x:
            if any(z in str(x) for z in ('Traceback', 'evento "', 'recusad', 'campo')): raise AssertionError('gravador: ' + str(x)[:200])
            return None, str(x)
        return r if isinstance(r, str) else '\n'.join(r[1]) if isinstance(r, tuple) else str(r), None
    def porta(w, k, qual):
        """um comando do jogador, com a leitura e a gravação dele. Devolve os destinos de `k` que foram aceitos"""
        E = abre(w); eu = estado.eu(E); feitos = []; xid = next((i for i, x in caixa.abertos(E) if x['de'] == k), None) or next((i for i, x in sorted((E['mundo'].get('caixa') or {}).items()) if x['de'] == k), None); ditas = []
        def vai(fn, *a, conta=None):
            out, x = um(fn, *a); ditas.append(out or x)
            if out is not None:
                estado.grava(E); feitos.append(conta) if conta else None
            return out
        if qual[:3] == 'cx_':
            l = qual[3]; x = (E['mundo']['caixa'].get(xid) or {}) if xid else {}
            if xid and l == 'c' and 'c' not in x['opcoes']: l = 'b'
            if xid: vai(caixa.responde, E, xid, l, conta='solta' if l == 'a' else 'mata' if F._matou(x, l) else 'guarda')
        elif qual.startswith('prende'):
            if vai(quedas.leva_preso, E, eu, k, conta='prende') and '_' in qual: E = abre(w); vai(quedas._c_entrega, E, eu, [k, qual[7:]], conta='livre')
        elif qual.startswith('ind_'): vai(F.destino, E, eu, k, qual[4:], conta=qual[4:])
        elif qual.startswith('pr_') and F._presos(E):
            if vai(F.destino, E, eu, 'todos', qual[3:]) is not None: outros_.append(qual)
            if qual == 'pr_entrega':
                E = abre(w); povo = next(z for z in sorted(E['lugares']) if regiao.povoado(E, z)); estado.aplica(E, 'mestre', [['pessoa', eu, 'lugar', 'poe', povo], ['pessoa', eu, 'marca.viagem', 'poe', None]], texto='(segredo do Mestre) da prova'); q(F.chega, E, eu); estado.grava(E)
        return feitos, '\n'.join(str(z) for z in ditas)
    try:
        for qual in ORIGENS:
            if SO and qual not in SO: continue
            for como, outros in ((('rendido', 'rendido'),) if curta else (('rendido', 'rendido'), ('rendido', 'morto'), ('caido', 'rendido'), ('caido', 'caido'))):
                base, k, tela = origem(qual, como, outros, T)
                E = abre(base); eu = estado.eu(E); st = F.destino_de(E, k); quer = dict(nome_da_luta='caixa', volta='caixa', guardado='preso').get(qual, 'mao'); nome0 = f'{qual}/{como}/{outros}'
                if st != quer: ruins.append((nome0, 'a fonte única', st, quer, tela[-400:]))
                if quer == 'caixa' and ('se rendeu' in next(x['pede'] for _, x in caixa.abertos(E) if x['de'] == k)) != (como == 'rendido'): ruins.append((nome0, 'a caixa diz como ele caiu'))
                if qual == 'volta' and (outros == 'morto' and 'vivo no campo' in tela or outros != 'morto' and '2 salteadores ficaram vivos' not in tela): ruins.append((nome0, 'quem tem nome entrou na conta do bando', re.findall(r'.*bando da estrada.*', tela)))
                pares = [(a, b) for a in PORTAS for b in PORTAS if a != b and a != 'nada']
                if curta: pares = [p for p in pares if p in {('prende_solta', 'cx_b'), ('prende', 'nada'), ('cx_b', 'prende_solta'), ('pr_entrega', 'cx_b'), ('pr_mata', 'cx_c'), ('ind_mata', 'pr_mata')}]
                if quer != 'caixa': pares = [p for p in pares if not any(z.startswith('cx') for z in p)]
                for a, b in pares:
                    n += 1; nome = f'{nome0}/{a}+{b}'; w = os.path.join(T, 'x'); shutil.rmtree(w, True); shutil.copytree(base, w)
                    def mal(*z): ruins.append((nome,) + z)
                    try:
                        E = abre(w); f0 = E['gente'][eu].get('fama', 0); p0 = mercado.prata_do_mundo(E); crimes.clear(); outros_.clear(); d1, t1 = porta(w, k, a); d2, t2 = porta(w, k, b); tudo = d1 + d2; cheio_ = F.pedido_de(abre(w), k)[0]
                        for z in tudo: fez[z] = fez.get(z, 0) + 1
                        if len([z for z in tudo if z != 'livre']) > 1 or 'livre' in tudo and tudo[0] != 'prende': mal('dois destinos', tudo, t1[-200:], t2[-200:])
                        abrem = dict(caixa=('cx_',) + (('prende',) if qual == 'volta' else ()), mao=('ind', 'prende')).get(quer, ('-',))
                        if not tudo and (a.startswith(abrem) or b.startswith(abrem)): mal('nenhuma porta valeu', t1[-200:], t2[-200:])
                        if tudo and cheio_: mal('decidido, e o pedido segue aberto')
                        for dia_ in range(30):
                            E = abre(w) if dia_ % 10 == 0 else E; estado.aplica(E, 'tempo', [['relogio', 6]], texto='um dia')
                            for fn in (caixa.virada, desafeto.virada, quedas.virada, F.dia): q(fn, E)
                            if dia_ % 10 == 9: estado.grava(E)
                        E = abre(w); g = E['gente'][k]; df = E['gente'][eu].get('fama', 0) - f0; m = (g.get('marca') or {}).get('desafeto') or {}
                        if estado.valida(E): mal('mundo inválido', estado.valida(E)[:2])
                        if abs(mercado.prata_do_mundo(E) - p0) > 1e-6: mal('prata do mundo', p0, mercado.prata_do_mundo(E))
                        mortos_ = ([como] if 'mata' in tudo else []) + ([outros] if 'pr_mata' in outros_ else []); deve = -(3 if 'rendido' in mortos_ else 1 if mortos_ else 0) + int('guarda' in tudo or not tudo and quer == 'caixa' or 'pr_entrega' in outros_)
                        if df != deve: mal('a fama é uma por luta, e a dita', df, deve, tudo, outros_)
                        if len(crimes) > 1: mal('a lei cobrou duas vezes', len(crimes))
                        if 'mata' in tudo and g['estado'] != 'morto' or tudo and not {'mata', 'guarda'} & set(tudo) and g['estado'] != 'vivo': mal('o destino dado não se cumpriu', tudo, g['estado'])
                        if g['estado'] == 'vivo' and (g.get('marca') or {}).get('cativo'): mal('30 dias, e ainda preso', g['marca']['cativo'])
                        if g['estado'] == 'vivo' and m.get('fim') == desafeto.NA_MAO or F.pedido_de(E, k)[0]: mal('ficou no limbo', m)
                    except (Exception, SystemExit) as x:
                        import traceback; mal(type(x).__name__, str(x)[:200], traceback.format_exc().splitlines()[-3].strip())
    finally:
        F._crime = era; shutil.rmtree(T, True); leitura.LIGADA = lig
        if velho is None: os.environ.pop('MOTOR10_MUNDO', None)
        else: os.environ['MOTOR10_MUNDO'] = velho
    if ruins and os.environ.get('MATRIZ_LOG'): json.dump(ruins, open(os.environ['MATRIZ_LOG'] + '.portas', 'w'), ensure_ascii=False, default=str, indent=0)
    diz(f'MP de onde vem a pessoa x duas portas em cada ordem ({n} casos, 30 dias depois): um corpo, um destino, uma fama', not ruins and F._mole.n + cena._mole.n == mole0 and (SO or ({'guarda', 'mata', 'prende', 'livre'} | (set() if curta else {'solta'})) <= set(fez)), f'{len({r[0] for r in ruins})} casos ruins; {ruins[:4]} mole={F._mole.n + cena._mole.n - mole0} {fez} {time.time() - t0:.0f}s')


def lei_no_lugar():
    """ML: com TODAS as áreas entradas, matar quem se rendeu na estrada, no ermo, na sala e no povoado: a lei que a tela disse antes é a que cobra, e a palavra quebrada se sabe nos povoados da região"""
    import provas_indole as PI, shutil, estado, etapa_variedade, regiao
    velho = os.environ.get('MOTOR10_MUNDO'); ruins = []; n = 0; leis = set(); pastas = []
    try:
        E, eu, P = q(PI.do_save, 30, TODAS); q(estado.grava, E); pastas.append(P)
        if not estado.da_etapa('reinos_leis'): ruins.append('a área dos reinos não entrou')
        L_ = E['lugares']; lug = {}
        for t in ('estrada', 'ermo', 'sala'): lug[t] = [k for k in sorted(L_) if L_[k].get('tipo') == t][:3]
        gente_em = lambda E, z: any(g.get('lugar') == z and k != eu and g.get('estado') == 'vivo' for k, g in E['gente'].items())
        pov = [k for k in sorted(L_) if regiao.povoado(E, k)]; lug['povoado'] = [k for k in pov if gente_em(E, k)][:2] + [k for k in pov if not gente_em(E, k)][:1]
        for tipo, ks in lug.items():
            for lid in ks:
                for porta in ('preso', 'id', 'caixa'):
                    n += 1; d = tempfile.mkdtemp(prefix='prova_lei_'); pastas.append(d); shutil.rmtree(d); shutil.copytree(P, d); os.environ['MOTOR10_MUNDO'] = d; E = estado.carrega(); hoje = E['relogio']['dia']; nome = f'{tipo}/{lid}/{porta}'
                    k = next(z for z in sorted(E['gente']) if z != eu and E['gente'][z]['estado'] == 'vivo' and not E['gente'][z].get('jogador') and not regiao.povoado(E, E['gente'][z]['lugar'])) if any(not regiao.povoado(E, g['lugar']) and g['estado'] == 'vivo' and z != eu for z, g in E['gente'].items()) else next(z for z in sorted(E['gente'], reverse=True) if z != eu and E['gente'][z]['estado'] == 'vivo')
                    ef = [['pessoa', eu, 'fama', 'soma', 20 - E['gente'][eu].get('fama', 0)]]
                    if porta == 'preso': ef.append(F._o('presos', dict(L=[dict(n='Salteador 1', como='rendido', nv=2, ind='calculista', m=0)], mo='fome', lid=lid, dia=hoje, est=None, n=1)))
                    else: ef += [['pessoa', k, 'lugar', 'poe', lid], F._o('tramas/rendidos', dict(dia=hoje, onde=lid, pids=[k], caidos=[]))]
                    estado.aplica(E, 'mestre', ef, texto='(segredo do Mestre) da prova')
                    dita = F._lei_ve(E, eu, lid); deve = tipo == 'povoado' and any(g.get('lugar') == lid and z not in (eu, k if porta != 'preso' else '') and g['estado'] == 'vivo' for z, g in E['gente'].items())
                    if dita != deve: ruins.append((nome, 'a lei dita', dita, deve))
                    try:
                        if porta == 'preso':
                            tela = q(F.c_presos, E, []); dita = F.LEI_DITA in tela; r = q(F.destino, E, eu, 'todos', 'mata')
                        elif porta == 'id': r = q(F.destino, E, eu, k, 'mata')
                        else:
                            ef, txt = F.mata_rendido(E, eu, lid); dita = F.LEI_DITA in txt; r = F._crime(E, eu, lid); estado.aplica(E, 'mestre', ef, texto='(segredo do Mestre) da prova')
                    except SystemExit as x: ruins.append((nome, 'recusou', str(x)[:160])); continue
                    m = E['gente'][eu].get('marca') or {}; cobrou = 'LEI' in str(r) or bool(m.get('detido')) or bool(m.get('cativo'))
                    if cobrou != bool(dita): ruins.append((nome, 'lei dita x cobrada', dita, cobrou, str(r)[:200]))
                    if cobrou: leis.add(tipo)
                    casa = F._povoado_perto(E, lid)
                    if not regiao.povoado(E, casa): ruins.append((nome, 'sem povoado que responda', casa))
                    if not (F.quebrou(E, lid) and F.quebrou(E, casa)): ruins.append((nome, 'a palavra quebrada não se sabe ali', casa))
                    if 'degrau' not in nome and estado.valida(E): ruins.append((nome, 'mundo inválido', estado.valida(E)[:2]))
        import ato
        for grau in (0, 1, 2, 3):      # a luta aberta em povoado: a tela diz a lei em qualquer degrau, e o fim a cobra
            n += 1; d = tempfile.mkdtemp(prefix='prova_lei_'); pastas.append(d); shutil.rmtree(d); shutil.copytree(P, d); os.environ['MOTOR10_MUNDO'] = d; E = estado.carrega(); lid = lug['povoado'][0]
            estado.aplica(E, 'mestre', [['pessoa', eu, 'lugar', 'poe', lid], ['pessoa', eu, 'fama', 'soma', 20 - E['gente'][eu].get('fama', 0)], F._o('cena/degrau', grau)], texto='(segredo do Mestre) da prova')
            C = dict(A=[dict(id=eu)], B=[dict(nome=f'Salteador {i + 1}', nivel=2, veste=dict(arma=['lança', 'Comum'])) for i in range(3)], inicio='perto', luz=True); c = os.path.join(d, 'c.json'); arq = os.path.join(d, 'l.json'); json.dump(C, open(c, 'w')); q(ato.luta_nova, E, c, arq)
            S = json.load(open(arq, encoding='utf-8')); S['degrau'] = grau; B = [f for f in S['L'] if f['lado'] == 'B']; eu_ = next(f for f in S['L'] if f.get('id') == eu)
            for f in B: f['estado'] = 'rendido'; f['pv'] = 1; f['morte'] = [1, 0]
            if not S.get('lei_rendido'): ruins.append((f'luta/degrau {grau}', 'a lei não foi dita na luta'))
            B[0]['estado'] = 'morto'; B[0]['pv'] = 0; S['rendido_morto'] = [[eu_['nome'], B[0]['nome']]]; S['quebrou_palavra'] = [[eu_['nome'], B[0]['nome'], 'rendido']]; S['fim'] = 'A'; tela = q(ato.luta_fecha, E, S, arq) or ''
            if 'A LEI' not in tela: ruins.append((f'luta/degrau {grau}', 'a lei dita não cobrou', tela[-300:]))
            import caixa
            for xid, x in caixa.abertos(E):
                if 'se rendeu' not in x['pede']: continue
                l = next(z for z in x['opcoes'] if F._matou(x, z)); diz_ = next((z for z in tela.split('\n') if xid + ':' in z), '')
                if x['opcoes'][l] not in diz_ or 'custa' in x['opcoes'][l] or F.LEI_DITA in diz_: ruins.append((f'luta/degrau {grau}', 'a caixa diz outro preço', diz_[-260:], x['opcoes'][l]))
    finally:
        for z in pastas: shutil.rmtree(z, True)
        if velho is None: os.environ.pop('MOTOR10_MUNDO', None)
        else: os.environ['MOTOR10_MUNDO'] = velho
    diz(f'ML com todas as áreas: a lei dita antes é a cobrada depois ({n} casos; cobrou em: {", ".join(sorted(leis))})', not ruins and leis == {'povoado'}, f'{len(ruins)} ruins; {ruins[:5]}')


TODAS = ('materiais', 'reacoes', 'feras', 'forja_alta', 'armas_var', 'vestes', 'elementos', 'reinos', 'alma', 'terras', 'tramas', 'oficina_viva', 'ativas', 'passivas', 'cena', 'indole')
TODAS = tuple(m for m in TODAS if os.path.exists(os.path.join(os.path.dirname(os.path.abspath(__file__)), m + '.py')))      # as que esta cópia já tem


if __name__ == '__main__':
    if 'medida' in ARGS: medida(int(ARGS[-1]) if ARGS[-1].isdigit() else 300)
    elif 'matriz' in ARGS:
        if not any(x in ORIGENS for x in ARGS): matriz()
        if not any(x in LUGARES for x in ARGS): duas_portas()
    elif 'lei' in ARGS: lei_no_lugar()
    elif 'varredura' in ARGS: varredura(int(ARGS[-1]) if ARGS[-1].isdigit() else 250)
    else:
        nomes(); igual(); contas(); jeitos(); tregua(); vivos_na_luta(); vivos_no_mundo(); pedagio(); sobra_presos(); captura_e_fole(); varredura(40); lei_no_lugar(); matriz(curta=True); duas_portas(curta=True)
    print(f'{len(FALHAS)} falha(s) · {time.time() - T0:.0f}s')
    sys.exit(1 if FALHAS else 0)
