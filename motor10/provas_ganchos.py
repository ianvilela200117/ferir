#!/usr/bin/env python3
"""provas_ganchos.py — A ETAPA DA VARIEDADE: A PROVA DO QUADRO DOS GANCHOS (ganchos.py; projeto/etapa_variedade/CONTRATO.md, seção 5).      (variedade)

As metas, escritas ANTES de rodar:
  GA1 O MUNDO VELHO É O DE ANTES: sem o marco e sem S['var'], as lutas e a vida do mundo dão o mesmo resumo que o motor de antes da etapa (o GABARITO abaixo, tirado daquele motor), dado por dado.
  GA2 PONTO VAZIO NÃO PESA: com S['var'] nas lutas e com o marco no mundo, mas ninguém pendurado, sai o mesmo resumo e o mesmo texto.
  GA3 O PONTO FALA: com alguém pendurado, cada ponto conferido aqui chama quem deve, com o que deve, em todas as portas dele, e muda só o que diz.
  GA4 E CALA: o mesmo gancho, no mundo sem o marco (ou na luta sem S['var']), não é chamado e nada muda.

Nada é gravado no save: tudo corre num mundo gerado, em memória, com a pasta do mundo trocada por uma temporária.

Uso: python3 provas_ganchos.py                     a prova (menos de 1 minuto)
     python3 provas_ganchos.py pontos              só GA3 e GA4
     python3 provas_ganchos.py gabarito [RAIZ]     o resumo do motor que está em RAIZ (para refazer o GABARITO quando uma regra velha muda DE PROPÓSITO, numa cópia ainda sem a etapa)"""
import collections, contextlib, copy, hashlib, io, json, os, random, re, secrets, sys, tempfile, time

ARG = sys.argv[1:] if __name__ == '__main__' else []
RAIZ = os.path.abspath(ARG[1]) if ARG[:1] == ['gabarito'] and ARG[1:] else os.path.dirname(os.path.abspath(__file__))
sys.dont_write_bytecode = True; sys.path.insert(0, RAIZ); os.chdir(RAIZ)
_TMP = tempfile.TemporaryDirectory(prefix='provas_ganchos_'); os.environ['MOTOR10_MUNDO'] = _TMP.name
_R = random.Random(7)
secrets.randbelow = lambda n: _R.randrange(n); secrets.choice = lambda x: _R.choice(x)      # o dado do mundo, repetível só aqui

import estado, ato, gera, cria, luta, bichos, viagem, regiao, masmorra, oficio, mercado, itens, peso
import tabelas as T, tabelas_criaturas as TC, tabelas_habilidades as H, tabelas_mundo as M, criaturas
import provas_unicas_luta as PU
from pessoas import padrao, veste

GABARITO = {      # `python3 provas_ganchos.py gabarito RAIZ`, com RAIZ = a cópia de antes da etapa
    'lutas': '7066c5193507e142',
    'vida estrada 0': ['bc7390dd10a65edf', '20dca0628cad9f3a'],
    'vida estrada 1': ['aced8f64d0f98ec0', 'adb2f17fe6c3ab71'],
    'vida estrada 2': ['2a1b7609fc0dad2b', '56487660fcce836e'],
    'vida estrada 3': ['486aa5fbba3c20da', '7b0e35682a63dfb6'],
    'vida estrada 4': ['02126f1ee23a04b1', '1ec7c4a240186f21'],
    'vida masmorra 0': ['aaad3d0a6b2782a1', '7f9f500a74471f81'],
    'vida masmorra 1': ['b137ba8e47540cd0', '2a0293834ec95e36'],
    'vida masmorra 2': ['b3d0b1c1e8c6afed', 'a816bc4e30228381'],
    'vida oficina': ['83dd9d16293088fc', '00d6c8a1bc54a886'],
    'vida dias': ['656c077e8427ccec', 'a993fdebca1c2734'],
}
RES = {}


def diz(nome, ok, mais=''):
    RES[nome] = bool(ok); print(('ok     ' if ok else 'FALHA  ') + nome + (f'   {mais}' if mais != '' and not ok else ''))


def q(fn, *a, **k):
    with contextlib.redirect_stdout(io.StringIO()):
        try: return fn(*a, **k)
        except SystemExit as e: return 'SAIU ' + str(e)


def resumo(x): return hashlib.sha1(re.sub(r'0x[0-9a-f]+', '', json.dumps(x, sort_keys=True, ensure_ascii=False, default=str)).replace(_TMP.name, '').encode()).hexdigest()[:16]


# ---------- GA1 e GA2: a luta ----------
def P(nm, fam='espada', nv=50, **kw): return veste(padrao(nm, nv, molde='arqueiro' if fam in ('arco', 'besta') else 'guerreiro', **kw), arma=(fam, 2), armadura=('malha', 2), escudo=2 if T.FAMILIAS[fam]['maos'] == 1 else None)


def cenas():
    """uma luta de cada coisa que o motor sabe fazer: (nome, quem monta, a semente)"""
    for i, k in enumerate(PU.mediveis('luta')): yield f'unica {k}', lambda k=k, i=i: PU.monta(PU.cena(k), k, i % 3, controla=False)[0], 100 + i
    for i, k in enumerate(list(H.HABILIDADES) + [x for x in H.ARTES if x not in H.HABILIDADES]):
        h = H.ARTES.get(k) or H.HABILIDADES[k]; fam = next((x for x in (h.get('armas') or ()) if x in T.FAMILIAS and x != 'cajado'), 'espada')
        def m(k=k, h=h, fam=fam, i=i):
            a = P('Eu', fam, habilidades={k: 4}) if not h.get('mana') else veste(padrao('Eu', 50, habilidades={k: 4}), foco=('cajado', 2), armadura=('couro', 2))
            return luta.nova([a, P('Meu')], [P('Ele', 'martelo'), P('Dele', 'lança')], inicio=('perto', 'longe')[i % 2])
        yield f'hab {k}', m, 900 + i
    for i, k in enumerate(T.FEITICOS):
        def m(k=k, i=i):
            L = [veste(padrao(n, 120, molde='mago', maestria={x: 6 for x in ('arcano', 'fé', 'verde', 'pacto', 'cajado')}, feiticos=[k, 'cura', 'seta'], tradicao=('arcano', 'fé', 'verde', 'pacto')[i % 4]), armadura=('couro', 3), foco=('cajado', 3)) for n in ('Mago', 'Bruxo')]
            return luta.nova([L[0], P('Meu')], [L[1], P('Dele', 'lança')], inicio='longe')
        yield f'feitiço {k}', m, 2000 + i
    for i, e in enumerate(TC.ESPECIES): yield f'bicho {e}', lambda e=e: luta.nova([P('Eu'), P('Meu', 'lança'), P('Seu', 'arco')], [bichos.bicho(e, e + ' 1'), bichos.bicho(e, e + ' 2')]), 3000 + i
    for i, e in enumerate(TC.CHEFES): yield f'chefe {e}', lambda e=e: luta.nova([P(f'H{j}', a) for j, a in enumerate(('espada', 'lança', 'martelo', 'arco'))], criaturas.chefe(e), inicio='longe'), 4000 + i


def lutas(var=False):
    out = {}
    for nome, monta, s in cenas():
        try:
            S = monta(); S.update({'var': True} if var else {}); luta.semente(s); random.seed(s); q(luta.corre, S); out[nome] = resumo([{k: v for k, v in S.items() if k != 'var'}, repr(luta.D.r.getstate())])
        except Exception as x: out[nome] = f'{type(x).__name__} {x}'[:80]
    return out


# ---------- GA1 e GA2: a vida do mundo ----------
_E0 = {}
def mundo(marco=False, s=1, evento=True):
    if s not in _E0: _E0[s] = q(gera.mundo, s)[0]; q(cria.nasce, _E0[s], 'humano', 2, 'fio', 'Prova'); q(peso.entrada, _E0[s])
    E = copy.deepcopy(_E0[s])
    if marco and not evento: E['mundo'].setdefault('oculto', {})['entrada/variedade'] = 1; estado.da_etapa_registra(E)      # à mão: o evento do marco mudaria só o número dos outros
    elif marco: estado.aplica(E, 'entrada', [['mundo', 'oculto', 'entrada/variedade', 'poe', 1]], texto='a etapa, na prova')
    elif hasattr(estado, 'da_etapa_registra'): estado.da_etapa_registra(E)
    return E, estado.eu(E)
def descansa(E, pid): p = E['gente'][pid]; p['corpo'] = dict(fome=0, sono=0, cansaco=0); p['pv'] = estado.pv_max(p); p['feridas'] = []
def poe(E, tipo, cat, **k): estado.aplica(E, 'gera', [['item', 'nasce', itens.item(tipo, cat, **k)]], texto='a peça da prova'); return f"i{E['itens']['seq']:04d}"
def vilas(E): return [l for l in sorted(E['lugares']) if E['lugares'][l].get('pop') and regiao.estradas(E, l)]


def vida(marco=False):
    """estrada com luta, masmorra, oficina, loja e dias: {trecho: (o mundo, o que a mesa leu)}"""
    global _R
    R = {}; X = []; E0, pid = mundo(marco, evento=False); g = lambda fn, *a, **k: (X.append([fn.__name__, q(fn, *a, **k)]), X[-1][1])[1]
    def fecha(nome, E): d = json.loads(json.dumps(E, default=str)); (d['mundo'].get('oculto') or {}).pop('entrada/variedade', None); d.pop('versao', None); R[nome] = (resumo(d), resumo(X)); X.clear()
    for i, lid in enumerate(vilas(E0)[:5]):
        _R = random.Random(70 + i); E = copy.deepcopy(E0); p = E['gente'][pid]; p['lugar'] = lid; p['atributos'].update({k: 60 for k in p['atributos']}); p['moedas'] = 200
        for e, _ in regiao.estradas(E, lid): E['lugares'][e].update(perigo=1 + i % 4, bando=40)
        g(viagem.ir, E, pid, regiao.estradas(E, lid)[0][1])
        for passo in range(40):
            p = E['gente'][pid]; v = (p.get('marca') or {}).get('viagem')
            if p['estado'] != 'vivo' or not isinstance(v, dict): break
            g(viagem.atacar if i % 3 else viagem.fugir, E, pid) if v['fase'] == 'encontro' else g(viagem.luta, E, pid, []) if v['fase'] == 'luta' else g(viagem.acampa, E, pid, 8) if passo % 4 == 2 else g(viagem.segue, E, pid)
        fecha(f'estrada {i}', E)
    for i, m in enumerate([k for k, l in sorted(E0['lugares'].items()) if l.get('tipo') == 'masmorra'][:3]):
        _R = random.Random(80 + i); E = copy.deepcopy(E0); p = E['gente'][pid]; p['atributos'].update({k: 85 for k in p['atributos']}); de = next((l for l in vilas(E) if m in str(masmorra.masmorras(E, l))), None)
        if not de: continue
        p['lugar'] = de; p.setdefault('carga', {})['tocha'] = 10; g(masmorra.descer, E, pid, m)
        for passo in range(20):
            d = estado.descida(E, pid)
            if E['gente'][pid]['estado'] != 'vivo' or not d: break
            if d['fase'] == 'luta': g(masmorra.luta_roda, E, pid, [])
            elif d['fase'] == 'encontro': g(masmorra.atacar, E, pid)
            else: g(masmorra.ir, E, pid, random.Random(passo).choice(sorted(masmorra._viz(E, d['sala']))))
        fecha(f'masmorra {i}', E)
    _R = random.Random(90); E = copy.deepcopy(E0); lid = _oficina(E, pid)
    for c in (0, 0, 1, 1):
        r = g(oficio.forjar, E, pid, oficio.molde('arma', c, familia='espada'), blocos=1)
        for _ in range(20):
            descansa(E, pid)
            if isinstance(r, dict) and r.get('obra') in E['itens']['obras']: g(oficio.continua, E, pid, r['obra'])
    for i in [k for k, it in E['itens']['itens'].items() if it.get('dono') == pid][:6]: descansa(E, pid); estado.aplica(E, 'mestre', [['item', i, 'dur', 'soma', -2]], texto='gasta'); g(oficio.consertar, E, pid, i); g(mercado.vender_peca, E, pid, i)
    g(mercado.ver, E, pid); fecha('oficina', E)
    for d in range(20): estado.aplica(E, 'tempo', [['relogio', 6]], texto='um dia'); g(ato._mundo_vira, E)
    fecha('dias', E); return R


def _oficina(E, pid):
    p = E['gente'][pid]; p['lugar'] = lid = next(k for k, l in E['lugares'].items() if l.get('tipo') == 'capital'); p['maestria'].update(forja=6, couro=6); p['moedas'] = 9000; E['lugares'][lid]['estoque']['prata'] = 60000
    for m in M.MATERIAS:
        for c in range(3): p['carga'][f'{m}:{c}'] = 200
    return lid


def junta(d): return resumo(sorted(d.items()))


@contextlib.contextmanager
def ninguem():
    """(a área 12) os módulos da etapa já se penduram ao carregar: o quadro fica vazio só enquanto se mede o ponto vazio, e volta como estava"""
    import ganchos as G
    import estado; estado.modulos()
    G.carrega(); era = {k: list(v) for k, v in G._REG.items()}; mods = estado._MODS; G._REG.clear(); estado._MODS = [m for m in mods if m.__name__ not in G.MODULOS]      # nem a virada, nem a linha da mesa deles
    try: yield
    finally: G._REG.clear(); G._REG.update(era); estado._MODS = mods


def iguais():
    t = time.time(); L = lutas(); V = vida(); a = {'lutas': junta(L), **{'vida ' + k: list(v) for k, v in V.items()}}
    difs = [k for k in GABARITO if a.get(k) != GABARITO[k]]; diz(f'GA1 sem o marco: {len(L)} lutas e {len(V)} trechos do mundo, como no motor de antes', GABARITO and not difs, difs)
    with ninguem(): L2 = lutas(True); V2 = vida(True)
    d = [k for k in L if L2.get(k) != L[k]]; diz("GA2 com S['var'] e ninguém pendurado: as mesmas lutas", not d and not any('Error' in v for v in L.values()), d[:5])
    d = [k for k in V if V2.get(k) != V[k]]; diz('GA2 com o marco e ninguém pendurado: o mesmo mundo e o mesmo texto', not d, d); print(f'       ({time.time() - t:.0f} s)')


if ARG[:1] == ['gabarito']:
    print(json.dumps({'lutas': junta(lutas()), **{'vida ' + k: list(v) for k, v in vida().items()}}, ensure_ascii=False)); sys.exit()


# ---------- GA3 e GA4: os pontos ----------
import ganchos as G
import unica, unica_gente as UG, unica_oficio as UO, magia_mundo, magia, catalogo, rivais, fala, porta, caixa, nome_lamina, arvore, habilidade, novas


@contextlib.contextmanager
def pend(**fns):
    """pendura funções nos pontos (ponto com . vira __) e tira tudo no fim"""
    G.carrega(); era = {k: list(v) for k, v in G._REG.items()}
    for k, f in fns.items(): f.__module__ = 'prova'; f.__qualname__ = k; G.em(k.replace('__', '.'))(f)
    try: yield
    finally: G._REG.clear(); G._REG.update(era)


@contextlib.contextmanager
def modulo(nome, **fns):
    """um módulo da etapa que ainda não existe, só com estas funções"""
    era = sys.modules.get(nome); G.carrega(); sys.modules[nome] = type(sys)(nome); vars(sys.modules[nome]).update(fns)
    try: yield
    finally: sys.modules.pop(nome) if era is None else sys.modules.update({nome: era})


def nova(A, B, var=True, **k): S = luta.nova(A, B, var=var, **k); luta.semente(3); return S
def quem(S, n): return next(f for f in S['L'] if f['nome'] == n)


def pontos():
    # 1 e 2: a corda é bem do mundo só com o marco
    for m in (0, 1):
        E, pid = mundo(m); r = q(estado.aplica, E, 'mestre', [['pessoa', pid, 'carga.corda', 'soma', 1]], texto='corda'); tem = (E['gente'][pid].get('carga') or {}).get('corda') == 1
        diz(f"a corda na carga, {'com' if m else 'sem'} o marco: {'aceita' if m else 'recusada'}", tem == bool(m) and not estado.valida(E), r); diz(f"porta.bem_de e estado.bem_do_mundo dizem o mesmo ({'com' if m else 'sem'} o marco)", (porta.bem_de(['corda'], E) == 'corda') == bool(m) == bool(estado.bem_do_mundo(E, 'corda')))
        _oficina(E, pid); r = q(fala.regateia, E, pid, 'corda'); diz(f"a corda não se regateia ({'com' if m else 'sem'} o marco): não tem preço de loja", str(r).startswith('SAIU regatear o quê?'), r)
    # a bancada de quem leva a bigorna, onde não há oficina
    for m in (1, 0):
        E, pid = mundo(m); lid = next(l for l in sorted(E['lugares']) if oficio.banca(E, l, 'forja') is None)
        with modulo('oficina_viva', carroca=lambda E, p, l: True): diz(f"a bigorna de carroça {'serve de oficina de nível 0' if m else 'não existe no mundo velho'}", oficio.banca_dele(E, pid, lid) == (0 if m else None))
    # 3: a dívida do ato de módulo não é atordoamento
    for mais in (1, T.ACOES + 1):
        A = []; GO = []; AT = []
        def acao(S, f, ac):
            if ac[0] != 'var': return False
            A.append(1); f['var_mais'] = mais; return True
        def decide(S, f, pagou): AT.append(f['atordoado']); return ('var',) if f['nome'] == 'Eu' and not A else None
        def dado(j, S, a, e, w, df, bon): GO.append(1) if a['nome'] == 'Eu' and not S['gv']['livre'] else None
        with pend(luta__acao=acao, luta__decide=decide, luta__dado=dado):
            S = nova([P('Eu')], [P('Ele')], inicio='colado'); f = quem(S, 'Eu'); f['esforcos'] = []; q(luta._turno, S, f); g1 = len(GO); deve = f.get('var_deve', 0); at = f['atordoado']; q(luta._turno, S, f); g2 = len(GO) - g1
        falta = max(0, 1 + mais - T.ACOES); diz(f'var_mais={mais}: come as deste turno e deve {falta} no próximo, sem atordoar', g1 == max(0, T.ACOES - 1 - mais) and deve == falta and at == 0 and not any(AT) and g2 == T.ACOES - falta and not f.get('var_deve') and 'var_mais' not in f, (g1, g2, deve, at, AT))
    # 5, 7, 11: a peça que troca de mão, em todas as portas
    def praca(m, cat=1):
        E, pid = mundo(m); lid = _oficina(E, pid); i = poe(E, 'arma', cat, dono=pid, familia='espada', feito_por=pid); k = next(a for a, y in sorted(E['gente'].items()) if y.get('lugar') == lid and a != pid and y['estado'] == 'vivo' and estado.serve(E['itens']['itens'][i], y)); E['gente'][k]['moedas'] = 5000; return E, pid, lid, i, k
    n = collections.defaultdict(lambda: 1, preco=0.1)      # os números da única não importam aqui
    portas = {'loja': lambda E, p, l, i, k: mercado.vender_peca(E, p, i), 'presente': lambda E, p, l, i, k: nome_lamina.da(E, p, k, i), 'leilão': lambda E, p, l, i, k: UG._leilao(E, p, 'quem_da_mais', n, peca=i),
              'medida': lambda E, p, l, i, k: UG._medida(E, p, 'medida', n, peca=i, para=k), 'sangue': lambda E, p, l, i, k: UG._em_sangue(E, p, 'sangue', n, coisa=i, com=k),
              'entrega': lambda E, p, l, i, k: (E['gente'][p]['marca'].update(u_obra=dict(L=[dict(tipo='arma', cat=1, lugar=l, de=k, prata=50, ate=999999, falha=0)])), UG.entrega(E, p, i))[1]}
    for nome, f in portas.items():
        for m in (1, 0):
            V = []
            def nega(E, p, i, a): V.append((p, i, a)); return 'a peça é da casa'
            with pend(venda__recusa=nega):
                E, pid, lid, i, k = praca(m); r = q(f, E, pid, lid, i, k)
            if m: diz(f'venda.recusa na porta: {nome}', r is not None and str(r).startswith('SAIU a peça é da casa') and E['itens']['itens'][i]['dono'] == pid and V == [(pid, i, lid if nome in ('loja', 'leilão') else k)], (r, V))
            else: diz(f'venda.recusa cala sem o marco: {nome}', not V and 'da casa' not in str(r), r)
    E, pid, lid, i, k = praca(1); it = E['itens']['itens'][i]; v0 = mercado.valor(it)
    with pend(peca__preco=lambda v, E, l, it: v * 2): diz('peca.preco: valor_em dobra, o valor de tabela não', mercado.valor_em(E, lid, it) == 2 * v0 and mercado.valor(it) == v0)
    base = mercado.parte_peca_de(E, pid, it, lid)
    with pend(passiva=lambda E, p, g, c: -0.1 if g == 'venda' else 0): diz('passiva na venda: o que tira desconta da parte, e nunca passa de zero', abs(mercado.parte_peca_de(E, pid, it, lid) - max(0, base - 0.1)) < 1e-9, (base, mercado.parte_peca_de(E, pid, it, lid)))
    # 9: o conserto das únicas e do truque
    def gasta(E, i): estado.aplica(E, 'mestre', [['item', i, 'dur', 'soma', -4]], texto='gasta')
    def remendar(E, pid, i): E['gente'][pid]['feiticos'] = ['remendar']; E['gente'][pid]['mana_gasta'] = 0; return q(magia_mundo.truque, E, pid, 'remendar', i)
    def nomes(E, pid, i): E['gente'][pid]['marca'].update(u_nomes=dict(L=[i], cada=1, q=2)); return q(UG._v_nomes, E, pid, E['gente'][pid])
    def forja(E, pid, i): ef, _ = UG._r_forja(E, pid, E['gente'][pid], dict(durabilidade=2), {}, {}); r = q(estado.aplica, E, 'habilidade', ef, texto='o remate') if ef else None; UG._consertou(E, pid, ef); return r
    for nome, f in (('remendar', remendar), ('o nome que fica', nomes), ('o remate da forja', forja)):      # (o remendo só pega na peça Comum)
        C = []
        def viu(E, p, i, n): C.append((p, i, n))
        with pend(conserto=viu):
            E, pid, lid, i, k = praca(1, 0); gasta(E, i); a = E['itens']['itens'][i]['dur'][0]; r = f(E, pid, i); d = E['itens']['itens'][i]['dur'][0] - a; diz(f'conserto avisado: {nome}', d > 0 and C == [(pid, i, d)], (r, d, C)); C.clear()
            E, pid, lid, i, k = praca(0, 0); gasta(E, i); f(E, pid, i); diz(f'conserto cala sem o marco: {nome}', not C)
        with pend(conserto=viu, obra__recusa=lambda E, p, o: 'esta não se conserta' if o['tipo'] == 'conserto' else None):
            E, pid, lid, i, k = praca(1, 0); gasta(E, i); a = E['itens']['itens'][i]['dur'][0]; r = f(E, pid, i); diz(f'obra.recusa impede: {nome}', E['itens']['itens'][i]['dur'][0] == a and not C, r)
    # 8: o núcleo do rival, e quem abateu
    def rival(m, preso):
        E, pid = mundo(m); r = next(k for k, y in sorted(E['gente'].items()) if k != pid and y['estado'] == 'vivo' and y.get('papel') == 'rival' or k != pid and y['estado'] == 'vivo'); esp = next(iter(TC.ESPECIES)); i = poe(E, 'nucleo', 3, dono=r, de=esp); E['gente'][r]['moedas'] = 5000
        s0 = E['itens']['seq']
        with pend(**({'peca__preco': lambda v, E, l, it: None} if preso else {})): q(rivais._r_forja, E, r, [r], dict(alvo=i)); ab = masmorra._abateu(E, r)
        return E['itens']['itens'].get(f'i{s0 + 1:04d}'), esp, ab, estado.valida(E), r
    x, esp, ab, mal, r = rival(1, True); diz('rival: a peça do núcleo diz de que núcleo veio, e o mundo fica inteiro', x is None or x.get('nucleo_de') == esp and x['nucleo_cat'] <= 3 and not mal, (x, mal)); diz('quem abateu, na masmorra e no dragão', ab == {'abatido': r}); diz('rival: a prova viu a peça nascer', x is not None)
    for m, pr in ((1, False), (0, True)):
        with (contextlib.nullcontext() if pr else ninguem()): x, _, ab, _, _ = rival(m, pr)
        diz(f"rival {'sem ninguém pendurado' if m else 'sem o marco'}: a peça de antes", not (x or {}).get('nucleo_de') and ab == {})
    # 10: a ordem que só o módulo conhece
    for var in (True, False):
        V = []
        def ordem(S, f, txt): V.append(txt); S['ordens'][f['nome']] = dict(acao='var', ac=['var'], diz=txt); return 'está dito'
        with pend(luta__ordem=ordem):
            for txt in ('atirar prata em Ele', 'beber da fonte', 'virote de osso', 'de chapa em Ele', 'atar Ele na corda', 'usar pedra', 'render dizendo ofício', 'segurar ponte', 'recuar para porta', 'guardar luz se eu cair', 'atacar corda', 'fugir pela janela', 'animar Ele'):
                S = nova([P('Eu')], [P('Ele')], var); V.clear(); r = q(luta.ordem, S, f'Eu: {txt}'); o = S['ordens'].get('Eu') or {}
                diz(f"luta.ordem {'ouve' if var else 'cala na luta velha'}: {txt}", (V == [txt] and o.get('acao') == 'var') if var else not V and o.get('acao') != 'var', (V, r, o))
            S = nova([P('Eu')], [P('Ele')], var); V.clear(); q(luta.ordem, S, 'Eu: atacar Ele'); diz(f'a ordem do motor segue do motor ({var})', not V, V)
    # 11: a banca, a casa e o sinal
    with modulo('ramos', em_casa=lambda E, p, l: True), modulo('oficina_viva', carroca=lambda E, p, l: False, sinal_de=lambda E, i: 'nenhum'):
        for m in (1, 0): E, pid, lid, i, k = praca(m); it = E['itens']['itens'][i]; diz(f"em casa e sinal raspado {'valem com' if m else 'calam sem'} o marco", (UO.em_casa(E, pid, lid), estado.raspada(E, it)) == (bool(m), bool(m)))
    # 12: quem está preso está lá
    for m in (1, 0):
        E, pid = mundo(m); l2 = vilas(E)[3]; k = next(a for a, y in sorted(E['gente'].items()) if a != pid and y['estado'] == 'vivo' and y['lugar'] != l2); E['gente'][k].setdefault('marca', {})['cativo'] = dict(onde=l2)
        diz(f"o cativo está {'onde o prenderam' if m else 'no lugar de antes, sem o marco'}", (estado.onde(E, k), estado.fora(E, k)) == ((l2, l2) if m else (E['gente'][k]['lugar'], None)), (estado.onde(E, k), l2)); r = q(estado.presente, E, k, 'forjar'); diz('e nada da mesa se faz de lá', not m or 'na mão de quem o prendeu' in str(r), r)
        E['gente'][k]['marca']['cativo']['onde'] = 'lugar_que_nao_ha'; diz('o lugar que não existe não conta', estado.fora(E, k) is None)
    # 13: o dado certo posto no obra.valor
    E, pid, lid, i, k = praca(1); descansa(E, pid); base = q(oficio.valor, E, pid, 1, 'forja', lid); V = []
    def certo(c, E, p, o): V.append(1); return dict(c, un_d=(('fixo', (('tecnica', 20),)),))
    if isinstance(base, dict):
        with pend(obra__valor=certo): c = q(oficio.valor, E, pid, 1, 'forja', lid)
        diz('obra.valor: o dado certo entra na chance da tela', V and c['chances'] != base['chances'] and abs(sum(c['chances'].values()) - 1) < 1e-6, (base['chances'], c['chances']))
    else: diz('obra.valor: a conta da prova abriu', False, base)
    # 14: os campos que o motor lê
    f = dict(quem(nova([veste(padrao('Mago', 80, molde='mago', maestria=dict(arcano=6), feiticos=['seta'], tradicao='arcano'), foco=('cajado', 2))], [P('Ele')]), 'Mago')); k = max(T.FEITICOS, key=lambda x: magia.custo(f, x)); c0 = magia.custo(f, k)
    diz('vs_mana: o feitiço custa menos, e nunca abaixo de 1', magia.custo(dict(f, vs_mana={k: 1}), k) == c0 - 1 and magia.custo(dict(f, vs_mana={k: 99}), k) == 1, c0)
    def na_mao(**w): S = nova([P('Eu', 'besta')], [P('Ele')], inicio='colado'); f = quem(S, 'Eu'); f['recarga'] = 0; f['arma'].update(w); return S, f, luta.arma_de(S, f)
    S, f, w = na_mao(); S2, f2, w2 = na_mao(atira_colado=True); diz('w.atira_colado: a besta carregada fica na mão, colada, e mira', not w['distancia'] and w2['distancia'] and 'Ele' in repr([[y.get('nome') for y in (x if isinstance(x, (tuple, list)) else [x]) if isinstance(y, dict)] for x in luta.alvos(S2, f2, w2)]), (w['nome'], w2['nome'])); f2['recarga'] = 1; diz('e descarregada, não', not luta.arma_de(S2, f2)['distancia'])
    S = nova([P('Eu')], [P('Ele')]); e = quem(S, 'Ele'); e['ind'] = dict(gesto='hora_certa' if 'hora_certa' in novas.N.GESTOS else next(iter(novas.N.GESTOS))); diz('ind.gesto: quem o jogador não comanda sabe só aquele gesto', set(novas.gestos_de(S, e)) <= {e['ind']['gesto']} and novas.tem_gesto(S) and not novas.gestos_de(S, quem(S, 'Eu')))
    T.FEITICOS['prova-var'] = dict(T.FEITICOS['cura'], var=True)
    try: import leva_magia; E, pid = mundo(1); diz('o feitiço var não sai órfão, nem o santuário o ensina', 'prova-var' not in leva_magia._orfaos(E) and 'santuario' not in leva_magia.fontes(E, 'prova-var') and str(q(magia_mundo._fonte, E, pid, 'prova-var', 'fé', 'santuario')).startswith('SAIU'))
    finally: T.FEITICOS.pop('prova-var')
    # 15: o encontro de quem ficou parado na estrada
    for m in (1, 0):
        E, pid = mundo(m); lid = vilas(E)[0]; e, o = regiao.estradas(E, lid)[0]; E['lugares'][e].update(perigo=5, bando=60); v = dict(estrada=e, sai=lid, para=o, feitos=1, longe=4, com=[], fase='anda', desde=estado.agora(E)); E['gente'][pid]['lugar'] = lid; V = []
        def tira(enc, E, p, v): V.append(p); return False
        def tenta(): return [q(UO._perigo, dict(copy.deepcopy(E), relogio=dict(E['relogio'], bloco=b, dia=E['relogio']['dia'] + d)), pid, 5.0) for d in range(2) for b in (0, 3)]
        E['gente'][pid]['marca']['viagem'] = v; antes = sum(bool(x) for x in tenta())
        with pend(viagem__encontro=tira): depois = sum(bool(x) for x in tenta())
        diz(f"o encontro de quem ficou parado {'passa pelo ponto, e sai' if m else 'não passa pelo ponto, sem o marco'}", antes > 0 and (V and depois == 0 if m else not V and depois == antes), (antes, depois, len(V)))
    # 16: quem muda de casa pisou
    V = []
    def pisou(S, f, de): V.append((f['nome'], de, f['x'], S.get('anda')))
    with pend(luta__pisou=pisou):
        S = nova([P('Eu')], [P('Ele')], inicio='colado'); f, e = quem(S, 'Eu'), quem(S, 'Ele'); f['usos'] = {}; x0 = f['x']; q(catalogo.rompe, S, f, e); diz('Romper avisa que pisou, por si', f['x'] != x0 and V and V[0] == ('Eu', x0, f['x'], 'Eu'), V)
    S = nova([P('Eu')], [P('Ele')], inicio='colado'); f, e = quem(S, 'Eu'), quem(S, 'Ele'); livre = catalogo.passagem(S, f, e)[2]
    with pend(luta__barra=lambda S, f, nx: True): preso = catalogo.passagem(S, f, e)[2]; S['var'] = False; velha = catalogo.passagem(S, f, e)[2]
    diz('Romper pergunta a barra, e só com S.var', not livre and preso and not velha, (livre, preso, velha))
    # o golpe aberto, e a peça no mundo velho
    V = []
    with pend(luta__golpeou=lambda S, a, e, w, d, p: V.append(set(S['gv']))): S = nova([P('Eu')], [P('Ele')]); q(luta.corre, S); n = len(V); S2 = nova([P('Eu')], [P('Ele')], False); q(luta.corre, S2)
    diz("S['gv'] no golpe, e nada sobra no fim", n and V[0] >= {'crit', 'falha', 'livre', 'extra', 'aparado', 'falta', 'prot'} and len(V) == n and 'gv' not in S and 'anda' not in S)
    sem_classe(); registro(); obra()


def sem_classe():
    """a passiva de quem não tem classe, as curas das duas únicas da gente, a fuga, e o que só o mundo com o marco aceita"""
    um = lambda E, p, g, c: 1 if g in ('rastro', 'surpresa') else 0
    for m in (1, 0):
        E, pid = mundo(m); p = E['gente'][pid]; p.pop('classe', None); p.pop('classe2', None); le = lambda: (UO.rastro(E, p), bool(UO.rastro_diz(E, p)), UO.surpresa(E, pid, 'A')); base = le()
        with pend(passiva=um): com = le()
        diz(f"passiva sem classe: rastro e surpresa {'perguntam' if m else 'calam sem o marco'}", base == (0, False, 'A') and com == ((1, True, None) if m else base), (base, com))
    # a fuga: a conta da mesa e o dado leem o mesmo, na estrada e do bicho; o teto só segura o que soma
    import caca
    for m in (1, 0):
        E, pid = mundo(m); p = E['gente'][pid]; lid = vilas(E)[0]; e, o = regiao.estradas(E, lid)[0]; p['lugar'] = lid; esp = next(iter(TC.ESPECIES)); T_ = {}
        p['marca']['viagem'] = dict(estrada=e, sai=lid, para=o, feitos=1, longe=4, com=[], fase='encontro', desde=estado.agora(E), encontro=dict(tipo='bicho', especie=esp, n=1, viu='eles'))
        def foge(v):
            global _R
            with pend(passiva=lambda E, p, g, c: v if g == 'fuga' else 0):
                conta = (caca._soma(E, p, 'fuga'), viagem._fuga_soma(E, pid)); X = copy.deepcopy(E); _R = random.Random(5); r = str(q(viagem.fugir, X, pid)); Y = copy.deepcopy(E); y = Y['gente'][pid]; y['marca'].pop('viagem'); ermo = next(k for k, l in sorted(Y['lugares'].items()) if l.get('tipo') == 'ermo')
                y['marca']['caca'] = dict(ermo=ermo, quer='caça', alvo=esp, com=[], fase='encontro', lutas=0, restam=1, casa=lid, desde=estado.agora(Y), encontro=dict(especie=esp, n=1, viu='bicho', persegue=True, investe=False)); _R = random.Random(5); n0 = len(Y['turno']['dados']); rb = str(q(caca.fugir, Y, pid))
            d = [x['mais'] for x in Y['turno']['dados'][n0:] if 'fugir' in x['o_que']]; x = re.search(r'Agilidade (-?\d+) contra', r); return conta, x and int(x[1]), d[:1], (r[:80], rb[:80])
        A, B, C = foge(0), foge(-6), foge(99); dif = lambda Z: (Z[0][0] - A[0][0], Z[0][1] - A[0][1], Z[1] - A[1], Z[2][0] - A[2][0]) if A[1] is not None and Z[1] is not None and A[2] and Z[2] else None
        diz(f"passiva na fuga, {'com' if m else 'sem'} o marco: a conta e os dois dados", (dif(B), dif(C)) == (((-6,) * 4, (6,) * 4) if m else ((0,) * 4, (0,) * 4)), (A, B, C))
    # as duas curas que faltavam: cortada a zero, só levanta com 1
    for k, usa in (('linha_tripa', UG._tripa_luta), ('bebe_do_meu', UG._bebe_na_luta)):
        for var in (True, False):
            for caido in (False, True):
                V = []
                def corta(g, S, e, de, tipo, k): V.append((g, de['nome'], tipo, k)); return 0
                S = nova([P('Eu'), P('Meu')], [P('Ele')], var); f, g = quem(S, 'Eu'), quem(S, 'Meu'); g['x'] = f['x']; g['pv'] = 0 if caido else 10; g['estado'] = 'caido' if caido else 'pe'; f['unicas'] = {k: 2}; f['uni_fresco'] = [f['turnos_n'], 90]; pv0 = f['pv']; o = unica.U.hab(k); n = dict(unica._grau(o, 'numeros', 2), **unica.U.numeros_luta(o, 2))
                with pend(luta__cura=corta), so_pode(): q(usa, S, f, k, n, 'ordem', alvo=g)
                diz(f"luta.cura {'corta' if var else 'cala na luta velha'}: {k}{', num caído' if caido else ''}", (len(V) == 1 and V[0][1:] == ('Eu', 'única', k) and g['pv'] == (1 if caido else 10) if var else not V and g['pv'] > 10) and g['estado'] == 'pe' and (k != 'bebe_do_meu' or f['pv'] < pv0), (V, g['pv'], g['estado'], S['log'][-2:]))
    # a origem `criada`, o feitiço da etapa nos sorteios velhos, a peça sem cuidado, a outra boca
    for m in (1, 0):
        E, pid = mundo(m); k = next(iter(H.HABILIDADES)); r = q(estado.aplica, E, 'mestre', [['pessoa', pid, 'habilidade', 'aprende', dict(chave=k, origem='criada')]], texto='criada'); r2 = estado._hab_reg_erro(E['gente'][pid], k, dict(grau=0, origem='criada'), E)
        diz(f"a origem criada {'existe' if m else 'não existe'} {'com' if m else 'sem'} o marco", ('a origem é uma de' in str(r), 'a origem é uma de' in str(r2)) == (not m, not m), (r, r2))
        mid = next(k for k, l in sorted(E['lugares'].items()) if l.get('tipo') == 'masmorra'); d = dict(masmorra=mid, sala='s')
        with modulo('terras', boca=lambda E, mid, k=None: 'sala_' + k): diz(f"a boca da descida {'com' if m else 'sem'} o marco", (estado.boca(E, d), estado.boca(E, dict(d, boca='b'))) == (E['lugares'][mid].get('entrada'), 'sala_b' if m else E['lugares'][mid].get('entrada')))
    import mare, leva_magia, essencias; T.FEITICOS['prova-var'] = dict(T.FEITICOS['seta'], de='arcano', grau=1, var=True)
    try:
        E, pid = mundo(1); p = E['gente'][pid]; p['tradicao'] = 'arcano'; p['feiticos'] = []; p['marca']['licao'] = dict(truque=1, feitico=1); E['mundo']['oculto'].pop(leva_magia.MARCO, None)
        listas = [mare.lista(E, f'x{i}', 'arcano', 6) for i in range(150)]; lic = leva_magia.licao_falta(E, pid)['feitico']; noite = q(leva_magia.efeitos_entrada, E)
        diz('o feitiço var não cai na lista de quem nasce, na lição do berço nem na Noite da Maré', 'seta' in sum(listas, []) and 'seta' in lic and isinstance(noite, list) and noite and 'prova-var' not in str((listas, lic, noite)), (lic, str(noite)[:80]))
    finally: T.FEITICOS.pop('prova-var')
    it = dict(cat=3, liga='x', liga_de=[next(iter(essencias.T.E))]); diz('a peça sem cuidado desce um nível', essencias.da_peca(it)[0][1] - 1 == essencias.da_peca(dict(it, sem_cuidado=True))[0][1], essencias.da_peca(it))


@contextlib.contextmanager
def so_pode():
    """o uso da única, sem a conta de usos (não é o que se prova aqui)"""
    a, b = unica.luta_pode, unica.luta_gasta; unica.luta_pode = lambda *a, **k: None; unica.luta_gasta = lambda *a, **k: None
    try: yield
    finally: unica.luta_pode, unica.luta_gasta = a, b


def registro():
    """registra(E): no mundo com o marco, no velho que vem depois (para tirar), e na luta do banco"""
    G._LIGADO[0] = False; V = []; pega = lambda: (list(V), V.clear())[0]
    with modulo('elementos', registra=lambda E: V.append('banco' if E is G.BANCO else G.vale(E))):
        E0, _ = mundo(0); a = pega(); mundo(1); b = pega(); luta.nova([P('Eu')], [P('Ele')], var=True); c = pega(); estado.da_etapa_registra(E0); d = pega(); estado.da_etapa_registra(E0); luta.nova([P('Eu')], [P('Ele')]); e = pega()
        luta.nova([P('Eu')], [P('Ele')], var=True); f = pega(); luta.nova([P('Eu')], [P('Ele')], var=True); g = pega(); estado.da_etapa_registra(E0); h = pega()
    diz('registra: cala no processo que só viu mundo velho; põe com o marco; tira no velho que vem depois, uma vez', (a, e) == ([], []) and b and all(x is True for x in b) and d == [False], (a, b, d, e)); diz('registra: a luta do banco põe, uma vez; com o mundo aberto, não', (c, f, g, h) == ([], ['banco'], [], [False]), (c, f, g, h))


def obra():
    """o dado que o obra.valor fixa cai mesmo; os marcos da obra; o ajuste na bigorna de carroça"""
    import caixa      # a caixa de quem não tem com que pagar: uma resposta só travava a virada do dia
    for m in (1, 0):
        E, pid = mundo(m); E['gente'][pid]['jogador'] = True; k = next(x for x, p in E['gente'].items() if x != pid and p['estado'] == 'vivo'); r = q(caixa.nova, E, k, 'a prata', E['relogio']['dia'] + 7, {'b': 'não pago'}, {'b': []}, 'b'); x = (E['mundo'].get('caixa') or {}).get(r) if isinstance(r, str) else None
        diz(f"caixa: o pedido de uma resposta só {'ganha a de calar, que vale o mesmo' if m else 'é recusado como antes, sem o marco'}", x and sorted(x['opcoes']) == ['b', 'c'] and x['efeitos']['b'] == x['efeitos']['c'] if m else x is None, (r, x))
    for m in (1, 0):
        L = []
        def certo(c, E, p, o): return dict(c, un_d=(('fixo', (('tecnica', 13),)),))
        with pend(obra__valor=certo):
            for i in range(3):
                E, pid = mundo(m); _oficina(E, pid); descansa(E, pid); r = q(oficio.forjar, E, pid, oficio.molde('arma', 0, familia='espada'))
                for _ in range(8):
                    if isinstance(r, dict) and r.get('obra') in E['itens']['obras']: descansa(E, pid); q(oficio.continua, E, pid, r['obra'])
                L += [y['dado'] for x in E['turno']['dados'] for y in x.get('partes') or [] if y['parte'] == 'tecnica']
        diz(f"obra.valor: o dado fixado {'é o que cai' if m else 'não entra no mundo velho'}", len(L) == 3 and (all(x == [13] for x in L) if m else any(x != [13] for x in L)), L)
        V = []
        with modulo('forja_alta', abre_parada=lambda E, o, b: b, ate_marco=lambda E, o, n: V.append(n) or 1, chegou=lambda E, p, oid: V.append((oid, E['itens']['obras'][oid]['blocos']))):
            E, pid = mundo(m); _oficina(E, pid); descansa(E, pid); r = q(oficio.forjar, E, pid, oficio.molde('arma', 1, familia='espada')); o = E['itens']['obras'].get(r.get('obra')) if isinstance(r, dict) else None
        diz(f"os marcos da obra {'param no bloco dito, e avisam' if m else 'calam sem o marco'}", (o and o['blocos'] == 1 and len(V) == 2 and V[1] == (r['obra'], 1)) if m else not V and (o is None or o['blocos'] > 1), (r, V))
        E, pid = mundo(m); p = E['gente'][pid]; p['maestria'].update(forja=6, couro=6); p['lugar'] = vilas(E)[0]; E['lugares'][p['lugar']].pop('oficina', None); i = poe(E, 'armadura', 0, dono=pid, material='malha')
        with modulo('oficina_viva', carroca=lambda E, p, l: True): v = '\n'.join(oficio.ver(E, pid)); r = q(oficio.ajustar, E, pid, i)
        diz(f"ajustar na bigorna de carroça {'vale' if m else 'não vale sem o marco'}", ('não tem oficina' in str(r)) != bool(m) and isinstance(r, dict) == bool(m) and ('bigorna de carroça' in v) == bool(m), r)


if __name__ == '__main__':
    if ARG[:1] != ['pontos']: iguais()
    pontos(); ruim = [k for k, v in RES.items() if not v]; print(f"{len(RES) - len(ruim)} de {len(RES)} passam" + (f'; falham: {ruim}' if ruim else '')); sys.exit(1 if ruim else 0)
