"""provas_vestes_coro.py — área 6, parte 3: o coro e os 24 coros, os cortes, os conjuntos e o que a roupa diz. `python3 provas_vestes_coro.py`
Nada grava no save: os mundos de teste são de memória ou de uma pasta temporária (MOTOR10_MUNDO)."""
import contextlib, copy, io, json, os, random, re, sys, tempfile, time, traceback
_TMP = tempfile.TemporaryDirectory(prefix='provas_vc_'); os.environ['MOTOR10_MUNDO'] = _TMP.name
sys.dont_write_bytecode = True
import luta, estado, gera, itens, etapa_variedade, ganchos as G, essencias as ES, materiais as A, tabelas_materiais as TM
import vestes, vestes_coro as C, tabelas_vestes_coro as TC
from pessoas import padrao, veste

T0 = time.time(); FALHAS = []


def ok(cond, nome):
    if not cond: FALHAS.append(nome); print('  FALHOU', nome)


def calado(fn, *a, **k):
    with contextlib.redirect_stdout(io.StringIO()): return fn(*a, **k)


MATE = {}
for k, m in TM.MATERIAL.items():
    if m['de'] != 'chefe' and m['cat'] <= 5: MATE.setdefault(m['essencia'], []).append((m['cat'], k))
for e in MATE: MATE[e].sort(key=lambda x: (abs(x[0] - 2), x[1]))
ARMA = ['martelo']
LONGA = 'longa' in sys.argv[1:]      # a varredura que passa de todo prazo (84 dias): mais de 2 minutos, em segundo plano


def P(nome, e=None, nv=13, quer=('a0', 'a1', 'esc'), **mais):
    p = veste(padrao(nome, nv), arma=(ARMA[0], 2), armadura=('malha', 2), escudo=2)
    if e:
        q = p['equip']; alvo = dict(a0=q['armaduras'][0], a1=q['armaduras'][1], esc=q['escudo'])
        for o in quer: alvo[o].update(materia_de=MATE[e][0][1], trato=dict(l='a', d=1))
    p.update(mais); return p


def cena(e, semente=7, n=1):
    luta.D = luta.Dados(semente)
    A_ = [dict(P('A', e), controla=True, carga={'sal': 3, 'comida': 3})] + ([P('C')] if n > 1 else [])
    S = luta.nova(A_, [P('B')] + ([P('D')] if n > 1 else []), quieto=True, var=True); return S, S['L'][0]


# ---------- 1. a forma ----------
def forma():
    print('1. a forma')
    ok(set(TC.COROS) == set(TC.AVISO) == set(ES.T.E), 'as 24 essências têm coro e aviso')
    for e, x in TC.COROS.items():
        ok(all(x.get(k) for k in ('nome', 'regra', 'dobro', 'resposta')), f'coro {e} inteiro')
        ok(all(h in G.PONTOS for h in x['g']), f'coro {e}: ponto que existe {x["g"]}')
    ok(len(TC.CONJUNTOS_GENTE) == 7, 'sete conjuntos')
    outros = set(__import__('tabelas_vestes').VERBOS) | set(getattr(vestes.FOCO, 'VERBOS', None) or {})
    ok(not set(TC.VERBOS) & outros, f'verbos sem repetição: {set(TC.VERBOS) & outros}')
    ok(vestes.CORO is C, 'a parte 1 chama esta')
    feitos = [e for e in TC.COROS if e in MATE]
    ok(len(feitos) == 24, f'há matéria para os 24 ({len(feitos)})')


# ---------- 2. quem canta, quem cala ----------
def quem():
    print('2. o coro nasce com três, cai com duas, a oposta baixa, a resposta cala')
    S, f = cena('terra'); vestes.refaz(S, f)
    ok(C.coro(S, f) == ('terra', 1), f'três peças cantam ({C.coro(S, f)})')
    luta.D = luta.Dados(1); S2 = luta.nova([P('A', 'terra', quer=('a0', 'a1'))], [P('B')], quieto=True, var=True)
    ok(C.coro(S2, S2['L'][0]) is None, 'com duas não há coro')
    for e in TC.COROS:
        S, f = cena(e); vestes.refaz(S, f); ja = C.coro(S, f)
        ok(e == 'sombra' and ja is None or ja == (e, 1), f'{e}: canta ({ja})')
    S, f = cena('fogo'); vestes.refaz(S, f); S['tempo'] = ['chuva']; ok(C.coro(S, f) is None, 'a chuva cala o fogo')
    S, f = cena('sombra'); vestes.refaz(S, f); S['tempo'] = ['escuro']; ok(C.coro(S, f) == ('sombra', 1), 'a sombra canta no escuro')
    S, f = cena('terra'); vestes.refaz(S, f); antes = json.dumps([S['L'], S.get('vs_casa')], default=str, sort_keys=True)
    C.coro(S, f); C.opcoes(S, f); C.linhas_luta(S, f); vestes._opcoes(S, f); G.primeiro('luta.recusa', S, f, ('fugir',))
    ok(json.dumps([S['L'], S.get('vs_casa')], default=str, sort_keys=True) == antes, 'perguntar não escreve nada')
    ok(G.primeiro('luta.recusa', S, f, ('fugir',)), 'o Marco não foge')


# ---------- 3. cada um dos 24 numa luta de verdade, com as ordens ----------
def lutas():
    print('3. os 24 em luta: sem exceção, salvar e abrir no meio')
    agiu = set()
    for i, e in enumerate(sorted(TC.COROS)):
        for semente in (3, 11):
            try:
                S, f = cena(e, semente + i, n=2)
                if e == 'sombra': S['tempo'] = list(S.get('tempo') or []) + ['escuro']
                if e == 'água': S['tempo'] = list(S.get('tempo') or []) + ['chuva']
                for volta in range(6):
                    if S.get('fim'): break
                    if TC.COROS[e]['v'] and C.coro(S, f) and f['estado'] == 'pe' and not C._nega(S, f, [])[0]:
                        agiu.add(e); C.faz(S, f, 'coro', [])
                    antes = (json.dumps(f.get('vs_coro'), sort_keys=True), json.dumps(S.get('vs_casa')), json.dumps(S.get('vs_chao')))
                    S2 = json.loads(json.dumps(S, ensure_ascii=False)); g = S2['L'][0]
                    ok((json.dumps(g.get('vs_coro'), sort_keys=True), json.dumps(S2.get('vs_casa')), json.dumps(S2.get('vs_chao'))) == antes, f'{e}: salvar e abrir mantém o coro')
                    luta.corre(S, rodadas=1) if 'rodadas' in luta.corre.__code__.co_varnames else luta.corre(S)
            except Exception:
                ok(False, f'{e}: exceção\n{traceback.format_exc()}')
    print('   ordens que saíram:', ' '.join(sorted(agiu)))


def ordens():
    print('3b. cada ordem com a condição posta, o defeito dito com o número, e o texto de ordem')
    def monta(e):
        S, f = cena(e, 5, n=2); vestes.refaz(S, f); S['quieto'] = False; S['log'] = []; S['r'] = 1; S['gv'] = {}
        a = next(o for o in S['L'] if o['nome'] == 'C'); b = next(o for o in S['L'] if o['nome'] == 'B'); d = next(o for o in S['L'] if o['nome'] == 'D')
        f['x'], a['x'], b['x'], d['x'] = 5, 6, 8, 9; f['vs_sal'] = 2; return S, f, a, b, d
    def sai(e, prep=None, al=()):
        S, f, a, b, d = monta(e)
        if prep: prep(S, f, a, b, d)
        porque, _ = C._nega(S, f, list(al)); ok(not porque, f'{e}: a ordem sai ({porque})')
        C.faz(S, f, 'coro', list(al)); json.dumps(S, default=str); return S, f, a, b, d
    S, f, a, b, d = sai('fogo', lambda S, f, a, b, d: a['filetes'].append([4, 3, 'fogo'])); ok(not a['filetes'] and any(x[2] == 'fogo' for x in b['filetes']), 'fogo: saiu de um e entrou noutro')
    S, f, a, b, d = sai('sal'); ok(C._barra(S, dict(b, tracos=['sem vida']), 5), 'sal: o sem vida não entra'); ok(not C._barra(S, b, 5), 'sal: o vivo entra')
    S, f, a, b, d = sai('vida', lambda S, f, a, b, d: a.update(estado='caido', pv=0)); ok(a['estado'] == 'pe' and a['pv'] > 0, 'vida: o caído levanta')
    S, f, a, b, d = sai('fome', lambda S, f, a, b, d: (b.update(estado='morto'), f.update(pv=f['pvmax'] // 3))); ok(f.get('vs_comeu') and S['itens'][f['vs_comeu'][0] if f['vs_comeu'][0] in S['itens'] else b['arma']['item']]['dur'][0] == 0, 'fome: comeu')
    S, f, a, b, d = sai('passagem', lambda S, f, a, b, d: a.update(sem_arma=True)); C.desfaz(S); ok(all('vs_arma0' not in x for x in S['L']), 'passagem: a arma volta no fim')
    S, f, a, b, d = sai('tempo'); ok(S['fila'][0] == 'C', 'tempo: o amigo joga já'); C.turno(S, f); ok(f.get('perde_turno') and f['vs_coro']['deve_t'] == 1, 'tempo: a dívida cobra o turno')
    S, f, a, b, d = sai('sangue'); ok(f['pv'] < f['pvmax'] and f['vs_coro']['veia'], 'sangue: pagou')
    S, f, a, b, d = sai('vento'); ok(f['x'] != 5 and abs(f['x'] - a['x']) <= 1, f"vento: os dois andaram juntos ({f['x']}, {a['x']})")
    S, f, a, b, d = sai('luz'); ok(C.coro(S, f) and not any(c for c in [C._nega(S, f, [])[0] is None] if c), 'luz: só um dedo')
    S, f, a, b, d = sai('som', lambda S, f, a, b, d: (a.update(x=2))); ok(a['x'] > 2, 'som: o amigo andou')
    S, f, a, b, d = sai('sorte'); ok(f['vs_coro']['aposta'], 'sorte: aposta feita')
    # o texto da ordem, pela porta do motor
    S, f, a, b, d = monta('sorte'); ok(G.primeiro('luta.ordem', S, f, 'coro') == '', 'a ordem `coro`'); ok(f['vs_coro'].get('aposta'), '`coro` sem ação sai na hora')
    S, f, a, b, d = monta('tempo'); ok(G.primeiro('luta.ordem', S, f, 'coro C') == '' and S['ordens'][f['nome']]['ac'] == ['vs', 'coro', ['C']], 'a ordem `coro NOME`')
    ok(G.algum('luta.acao', S, f, ('vs', 'coro', ['C'])), 'a ação é feita')
    try: G.primeiro('luta.ordem', S, f, 'coro Fulano'); ok(False, 'nome que não há')
    except SystemExit as x: ok('Fulano' in str(x), 'recusa com o nome pedido')
    # o defeito, com o número
    S, f, a, b, d = monta('sal'); g = C._cura(20, S, f, a, 'poção', 'x'); ok(g == 10 and any('10 em vez de 20' in l for l in S['log']), 'sal: metade, dito')
    S, f, a, b, d = monta('vazio'); ok(C._cura(20, S, f, a, 'magia', 'x') == 0 and any('20' in l for l in S['log']), 'vazio: a cura some, dita')
    f['vs_coro_def'] = 1; ok(C._cura(20, S, f, a, 'magia', 'x') == 20, 'trato: o dobro não cobra')
    S, f, a, b, d = monta('elo'); a['id'], f['id'] = 'a1', 'f1'; a['vs_linha'] = 'x'; f['vs_linha'] = 'a1'; f['vs_linha_pode'] = True; pv = f['pv']
    ok(C.linha(S, a) and a['pv'] == 1 and f['pv'] < pv, 'elo: a Linha de Casa salva')
    ok(not C.linha(S, a), 'elo: nunca salva duas vezes no dia')


def comida():
    print('3c. a peça comida sai do Livro uma vez, depois da luta')
    E, pid = mundo(); G.carrega(); iid = da(E, pid, 'armadura', material='malha', cobre=['tronco'], uso=None)
    S = dict(L=[dict(vs_comeu=[iid, 'p9'])])
    L = C.depois(E, S); ok(iid not in E['itens']['itens'] and len(L) == 1, 'sumiu'); ok(C.depois(E, S) == [], 'uma vez só')


def cortes():
    print('3d. o corte escolhido na obra entra na peça; por cima não protege; o reforço não o perde')
    E, pid = mundo(); G.carrega(); lid = E['gente'][pid]['lugar']
    E['itens'].setdefault('obras', {})['o9'] = dict(quem=pid, lugar=lid, tipo='forjar', oficio='forja', peca=dict(tipo='armadura', material='couro', cobre=['pernas']), cat=2, blocos=0, pede=4, materia={})
    r = C.c_corta(E, ['o9', 'prego']); o = E['itens']['obras']['o9']; ok(o.get('corte') == 'prego' and 'uma categoria abaixo' in r, f'corta: {r}')
    it = dict(tipo='armadura', cobre=['pernas'], uso=None); C._nasce(E, pid, o, it); ok(it.get('corte') == 'prego' and it['cobre'] == ['pernas'], 'o corte nasce na peça')
    ok(any('Bota de Prego' in l for l in C._mostra(E, pid, o)), 'a obra mostra o corte')
    try: C.c_corta(E, ['o9', 'bico']); ok(False, 'a máscara não se corta numa bota')
    except SystemExit: pass
    capa = dict(tipo='armadura', cobre=['tronco'], uso=None); C._nasce(E, pid, dict(corte='legua'), capa); ok(capa['cobre'] == [] and capa['uso'] is None, 'a capa não protege')


# ---------- 4. a medida ----------
def medida():
    print('4. a força do coro (a mesma luta com e sem, 50 lutas, martelo; a tabela grande está nas regras)')
    era = C.coro
    for e in ('terra', 'podridão', 'vento', 'gelo'):
        def um():
            luta.D = luta.Dados(7); return luta.duelos(lambda: [P('A', e), P('C')], lambda: [P('B'), P('D')], 50, var=True)[0]
        a = um(); C.coro = lambda S, f, ess=None: None
        try: b = um()
        finally: C.coro = era
        print(f'   {e}: {a - b:+d} pontos'); ok(-18 <= a - b <= 20, f'{e}: a força saiu do lugar ({a - b:+d})')


# ---------- 5. o mundo ----------
def mundo(s=7):
    E = calado(gera.mundo, s)[0]; calado(etapa_variedade.entra, E, frentes=('vestes',))
    pid = sorted(k for k, p in E['gente'].items() if p.get('rival') and p['estado'] == 'vivo' and not p.get('tradicao'))[0]
    p = E['gente'][pid]; p['jogador'] = True; p.pop('rival', None); p.setdefault('maestria', {})['forja'] = 6
    for it in E['itens']['itens'].values():
        if it.get('dono') == pid: it['uso'] = None
    return E, pid


def da(E, pid, tipo, cat=2, uso='veste', nome=None, **mais):
    iid = f'pv{len(E["itens"]["itens"]) + 1}'
    it = itens.item(tipo, cat, nome or f'{tipo} {iid}', efeitos=[], **mais); it.update(id=iid, dono=pid, uso=uso); E['itens']['itens'][iid] = it; return iid


def tres(E, pid, e):
    for _, m in MATE[e]:      # há matéria que dorme fora da luta sem o trato: fica a primeira que canta
        ids = [da(E, pid, 'armadura', material='malha', cobre=[c], materia_de=m) for c in ('tronco', 'pernas', 'cabeça')]
        if e in [x for x, _ in vestes.corpo(E, pid).get('coro') or ()]: break
        limpa(E, ids)
    else: ids = []
    return ids


def limpa(E, ids):
    for i in ids: E['itens']['itens'].pop(i, None)


def mundo_():
    print('5. o mundo: coro, aviso, cortes, capa, conjuntos, a fala')
    E, pid = mundo(); G.carrega(); p = E['gente'][pid]; lid = p['lugar']
    for e in TC.COROS:
        ids = tres(E, pid, e)
        if not ids: print(f'   {e}: nenhuma matéria dele canta fora da luta sem trato (não é falha do coro)'); continue
        try:
            c = C.coro_fora(E, pid); ok(c == (e, 1), f'{e}: fora da luta ({c})')
            a = C.aviso(E, pid, ids[-1]); ok(a and TC.COROS[e]['nome'] not in a and not any(x.isdigit() for x in a) or TC.CONJ.get(C.conjunto(E, pid)), f'{e}: o aviso não diz número nem nome ({a})')
            C.dia_ef(E, pid); C.linhas_mesa(E, pid); C.tracos(E, pid); G.primeiro('comida.racao', E, pid)
            F = dict(id=pid); C._ficha(E, p, F); ok(F.get('vs_quer') == e, f'{e}: a ficha leva o coro')
        except Exception:
            ok(False, f'{e}: mundo\n{traceback.format_exc()}')
        limpa(E, ids)
    ok(C.coro_fora(E, pid) is None and not C.linhas_mesa(E, pid), 'sem peças, silêncio')
    # a capa cobre o tronco e os braços, nunca o elmo
    ids = tres(E, pid, 'terra'); capa = da(E, pid, 'armadura', cat=1, uso=None, material='couro', cobre=[], corte='legua')
    ok(C.coro_fora(E, pid), 'antes da capa há coro'); p.setdefault('marca', {})['por_cima'] = capa
    esc = C.coberta(E, pid); ok(ids[0] in esc and ids[2] not in esc, f'a capa cobre o tronco e não o elmo ({esc})')
    ok(C.coro_fora(E, pid) is None, 'coberto, o coro dorme')
    F = dict(id=pid); C._ficha(E, p, F); ok(F.get('vs_capa', {}).get('esconde'), 'a ficha leva a capa')
    ok(estado.pecas(E, pid)['veste'] and all(E['itens']['itens'][capa]['id'] != x['id'] for x in estado.pecas(E, pid)['veste']), 'a capa não protege')
    p['marca'].pop('por_cima'); limpa(E, ids + [capa])
    # os conjuntos
    q = next(k for k, x in E['gente'].items() if x['estado'] == 'vivo' and k != pid and x['lugar'] == lid) if any(x['estado'] == 'vivo' and k != pid and x['lugar'] == lid for k, x in E['gente'].items()) else next(k for k in E['gente'] if k != pid and E['gente'][k]['estado'] == 'vivo')
    base = lambda **m: [da(E, pid, 'armadura', material='couro', cobre=[c], **{k: v for k, v in m.items()}) for c in ('tronco', 'pernas', 'cabeça')]
    cid, casa = next((k, c['nome']) for k, c in E['mundo']['casas'].items() if c['tipo'] == 'nobre' and c['viva']); era = p.get('casa'); p['casa'] = None
    ids = base(brasao=casa); ok(C.conjunto(E, pid) != 'farda', 'farda: quem não é da casa não a tem'); limpa(E, ids)
    p['casa'] = cid
    ids = base(brasao='Casa Teste'); ok(C.conjunto(E, pid) != 'farda', 'farda: brasão de casa que não existe não vale'); limpa(E, ids)
    try: C.c_brasao(E, [ids[0], 'Casa', 'Teste']); ok(False, 'brasao: casa que não existe é recusada')
    except SystemExit as x: ok('não há casa' in str(x.code), 'brasao: a recusa diz o que há')
    for i_, (n_, quer) in enumerate(((casa, None), ('os Tavovira', 'O brasão dos Tavovira está em '), ('a Casa Longa', 'O brasão da Casa Longa está em '))):      # o nome da casa vem com artigo: "dos Tavovira", e não "de os Tavovira"
        k_ = base(); era_ = E['mundo']['casas'][cid]['nome']; E['mundo']['casas'][cid]['nome'] = n_
        r_ = C.c_brasao(E, [k_[i_], *n_.split()]); ok('Nada mudou' in r_ and not C._brasao(E, E['itens']['itens'][k_[i_]]), 'brasao: sem `sim` só conta'); r_ = C.c_brasao(E, [k_[i_], *n_.split(), 'sim']); E['mundo']['casas'][cid]['nome'] = era_; ok(not re.search(r'\bde (os?|as?) ', r_) and (not quer or r_.startswith(quer)), f'brasao: a contração do nome da casa ({r_[:60]})'); limpa(E, k_); [E['mundo']['oculto'].pop(o_) for o_ in list(E['mundo'].get('oculto') or {}) if o_.startswith('peca/pv') and 'brasao' in str(E['mundo']['oculto'][o_])]
    for nome, mais in (('farda', dict(brasao=casa)), ('mao', dict(feito_por=q))):
        ids = base(**mais); ok(C.conjunto(E, pid) is None and not C.tracos(E, pid), f'{nome}: o neutro (sem essência, corte nem brasão)') if nome == 'mao' else None
        if nome == 'mao': E['itens']['itens'][ids[0]]['materia_de'] = MATE['gelo'][0][1]
        ok(C.conjunto(E, pid) == nome, f'conjunto {nome} ({C.conjunto(E, pid)})')
        ok(C.aviso(E, pid, ids[0]) and '?' in C.aviso(E, pid, ids[0]), f'{nome}: avisa sem dizer'); limpa(E, ids)
    p['casa'] = era
    ids = base(materia_de=MATE['gelo'][0][1]); E['gente'][q]['estado'] = 'morto'; E['gente'][q]['morte'] = dict(vestia=ids)
    ok(C.conjunto(E, pid) == 'morto', 'as peças do morto'); E['gente'][q]['estado'] = 'vivo'; E['gente'][q].pop('morte'); limpa(E, ids)
    # o que a roupa diz: nunca passa de −3..+3 com os outros da roupa, e o total fica em −4..+4
    piores = [0, 0]
    ouvintes = [k for k, x in E['gente'].items() if x['estado'] == 'vivo' and k != pid][:80]
    rnd = random.Random(5)
    for i in range(80):
        ids = [da(E, pid, 'armadura', material=rnd.choice(['couro', 'malha', 'placa']), cobre=[c], **rnd.choice([{}, {'brasao': 'Casa Teste'}, {'feito_por': q}, {'materia_de': MATE[rnd.choice(list(MATE))][0][1]}])) for c in rnd.sample(['tronco', 'pernas', 'cabeça', 'braços'], rnd.randint(1, 4))]
        o = rnd.choice(ouvintes); R = G.junta('fala.conta', E, pid, o, 'amigo', 'pedido') if False else C._fala(E, pid, o, 'conhecido', 'pedido')
        so = sum(v for v, t in R if not any(t == x for x in ('a sombra comprida: gente honesta desconfia', 'sem voz: só gesto')) and t not in [y[2] for y in __import__('tabelas_vestes').VESTE_FALA.values()])
        piores = [min(piores[0], so), max(piores[1], so)]
        limpa(E, ids)
    ok(-3 <= piores[0] and piores[1] <= 3, f'a roupa na fala fica em −3..+3 ({piores})'); print(f'   a roupa na fala: {piores[0]:+d} a {piores[1]:+d}')


def neutro():
    print('5b. o neutro: sem peça de essência, a luta é a mesma dado por dado, com e sem os pontos desta parte')
    def luta_():
        out = []
        for s in range(12):
            luta.D = luta.Dados(100 + s); S = luta.nova([P('A'), P('C')], [P('B'), P('D')], quieto=True, var=True)
            luta.corre(S); out.append((S['fim'], S['r'], [(f['pv'], f['fol'], f['x']) for f in S['L']]))
        return out
    a = luta_(); era = {k: list(v) for k, v in G._REG.items()}
    try:
        for k in G._REG: G._REG[k] = [x for x in G._REG[k] if x[1].__module__ != 'vestes_coro']
        g = C.abre, C.turno, C.fecha; C.abre = C.turno = C.fecha = lambda *a: None
        try: b = luta_()
        finally: C.abre, C.turno, C.fecha = g
    finally: G._REG.clear(); G._REG.update(era)
    ok(a == b, 'o neutro: luta idêntica')


# ---------- 6. o mundo gravado: centenas de comandos ----------
def varre(n=None):
    n = n or (160 if LONGA else 50)
    print('6. comandos de verdade, gravando, com o tempo passando')
    import ato, caderno
    E, pid = mundo(11); G.carrega(); p = E['gente'][pid]; p.setdefault('carga', {})['comida'] = 40; p['carga']['sal'] = 5
    rnd = random.Random(3); meus = []
    for e in ('vida', 'podridão', 'fome', 'peso', 'elo', 'mente'):
        meus += tres(E, pid, e)
        for i in meus[-3:]: E['itens']['itens'][i]['uso'] = None
    meus += [da(E, pid, 'armadura', cat=1, uso=None, material='couro', cobre=[], corte=c) for c in ('legua', 'avental')]
    meus += [da(E, pid, 'armadura', uso=None, material='malha', cobre=['braços'], corte='morder')]
    erros = estado.valida(E); ok(not erros, f'mundo de teste válido {erros[:3]}')
    estado.grava(E); gente = [k for k, x in E['gente'].items() if x['estado'] == 'vivo' and k != pid]
    feitos = {}; dia0 = E['relogio']['dia']
    for i in range(n):
        if i % 10 == 0: estado.grava(E); E = estado.carrega()      # gravar e abrir o mundo inteiro, de dez em dez
        p = E['gente'][pid]
        aqui = [k for k in gente if E['gente'][k]['estado'] == 'vivo' and estado.onde(E, k) == estado.onde(E, pid)]
        nomes = [E['gente'][k]['nome'] for k in (aqui or gente[:5])]
        que = rnd.choice(['troca', 'troca', 'coro', 'coro', 'escuta', 'corta', 'cobre', 'cobre', 'aprende', 'brasao', 'olha', 'dia', 'fala', 'vestiu', 'ver'])
        try:
            if que == 'troca':
                e = rnd.choice(('vida', 'podridão', 'fome', 'peso', 'elo', 'mente', None))
                ef = []
                for k, it in E['itens']['itens'].items():
                    if it.get('dono') == pid and k in meus and not it.get('corte'):
                        m = it.get('materia_de'); quero = e and m == MATE[e][0][1]
                        it['uso'] = 'veste' if quero else None
                    elif it.get('dono') == pid and it.get('corte') == 'morder': it['uso'] = None
            elif que == 'olha': G.junta('viagem.chega', E, pid)
            elif que == 'dia':
                dorme = rnd.random() < .5
                if p['estado'] != 'vivo': continue
                p['carga']['comida'] = 40; p['sono'] = 0; p['pv'] = max(p.get('pv', 1), estado.pv_max(p))
                ato.passa(E, pid, rnd.randint(*((36, 90) if LONGA else (2, 8))), 'servico', esforco='repouso' if dorme else 'leve', dorme=dorme or None, texto='o tempo passa', mais=lambda i: [], para=False)
            elif que == 'fala': C._fala(E, pid, rnd.choice(aqui or gente), 'conhecido', rnd.choice(['pedido', 'mentira'])); G.primeiro('fala.recusa', E, pid, rnd.choice(aqui or gente), 'mentira', 'x')
            elif que == 'vestiu':
                for k in rnd.sample(meus, 3): vestes.vestiu(E, pid, k)
            elif que == 'ver': G.junta('gente.ver', E, pid); vestes.mesa(E); C.linhas_mestre(E)
            else:
                a = []
                if que == 'coro': a = rnd.choice([[], ['elo'], ['mente'], ['elo', rnd.choice(nomes)], ['mente', rnd.choice(nomes)], ['vida'], ['elo', 'Ninguém']])
                elif que == 'corta': a = rnd.choice([[], ['o1', 'prego'], ['xx', 'bico']])
                elif que == 'aprende': a = rnd.choice([[], ['bico'], ['feltro', 'servico'], ['morder', 'servico', 'sim'], ['fenda', 'sim'], ['xx']])
                elif que == 'cobre': a = rnd.choice([[], ['nada'], [rnd.choice(meus)], ['zz']])
                elif que == 'brasao': a = rnd.choice([[], [rnd.choice(meus), 'Casa', 'Teste'], ['zz', 'x']])
                r = getattr(C, 'c_' + que)(E, a); ok(isinstance(r, str) and r, f'{que} {a}: resposta vazia')
            feitos[que] = feitos.get(que, 0) + 1
        except SystemExit as x:
            ok(isinstance(x.code, str) and 'Traceback' not in x.code, f'{que}: recusa sem texto'); feitos['recusa'] = feitos.get('recusa', 0) + 1
        except Exception:
            ok(False, f'{que}:\n{traceback.format_exc()}'); break
    estado.grava(E); E = estado.carrega(); v = estado.valida(E)
    ok(not v, f'valida vazio depois: {v[:3]}')
    print(f"   {sum(feitos.values())} comandos ({feitos.get('recusa', 0)} recusas), {E['relogio']['dia'] - dia0} dias passados")


def porta():
    import provas_vestes_porta as PO
    r = PO.varre_porta('coro'); ok(not r, f'coro pela porta do jogador, nas 24 essências: toda ordem da tela é aceita ({list(r.items())[:3]})')
    v = PO.mudo_do_coro(); ok(v <= {((), C.MUDO), ((('as três respondem: ?', 'coro', True, ''),), 'aceita')}, f'sem a página, os 24 coros dizem o mesmo: ou a linha com "?" e a ordem aceita, ou nada e a recusa muda ({list(v)[:3]})')
    r, _ = PO.junto(PO.JUNTO[-2:-1]); ok(not r, f'o coro que não gasta ação leva o feitiço junto, e os dois saem no mesmo turno ({r[:3]})')
    r, n = PO.sobra(('coro',), ('fogo', 'som', 'sorte', 'sangue', 'tempo')); ok(not r and n > 15, f'a ordem do coro, da capa e da manga com qualquer coisa a mais é recusada ({n} formas: {r[:3]})')


def entrada():
    """a etapa entra em 60 mundos, com gente de todo corpo entre quem ela veste"""
    import provas_vestes_porta as PO
    sementes = range(1, 61) if LONGA else range(1, 61, 3); bad = [x for s in sementes if (x := PO.entrada(s))]
    ok(not bad, f'a entrada entra em {len(sementes)} sementes (as 60 na `longa`), com gente de todo corpo ({len(bad)}: {bad[:2]})')


def leves():      # (variedade) o remendo que veio da obra conta junto com o da peça
    ok(C._remendos({'mundo': {'oculto': {'peca/i1.x': 0, 'peca/i1': {'remendos': 1}}}}, dict(id='i1', remendos=2)) == 3, 'o reforço leva os remendos da peça velha')


if __name__ == '__main__':
    leves()
    for fn in (porta, entrada, forma, quem, lutas, ordens, comida, cortes, medida, mundo_, neutro, varre):
        t = time.process_time()
        try: fn()
        except Exception: ok(False, f'{fn.__name__}\n{traceback.format_exc()}')
        print(f'   ({fn.__name__}: {time.process_time() - t:.0f} s de processador)', flush=True)
    print(f"{'TUDO CERTO' if not FALHAS else str(len(FALHAS)) + ' FALHAS'} em {time.time() - T0:.0f} s")
    sys.exit(1 if FALHAS else 0)
