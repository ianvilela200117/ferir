#!/usr/bin/env python3
"""provas_reinos_mesa.py — A ETAPA DA VARIEDADE: A PROVA DA MESA DOS CINCO (reinos_mesa.py; o desenho: 12_reinos.md, §10 a §12 e §22).      (variedade)

As metas, escritas ANTES de rodar:
  ME1 OS REGISTROS: 10 pares, 8 motivos, 12 lances, 12 linhas da semana, 24 essências na guerra (em texto e em conta); nenhuma frase da segunda camada no que se pode ler.
  ME2 OS ANOS (8 sementes, 2 anos, sem o jogador agir): 10 a 20 lances vencidos por ano, na média; no máximo 1 em curso em Belogar e 2 ao todo; no máximo 1 guerra de fora com Belogar e 2 no mundo; guerra com Belogar em 10 a 35 em 100
      dos anos; nenhuma antes de 90 dias; `prata_total` igual; nenhum cofre abaixo de 1000; um evento e uma notícia da mesa por semana; até 0,6 KB por semana sem guerra (o desenho pedia 0,5); `mesa` até 200 bytes.
  ME3 OS LANCES: os 12 caem e os 12 morrem, com o mundo são e a prata igual; os 8 motivos se acendem; apagar um dos dois pés derruba 100 em 100 dos ultimatos e acaba a guerra; o ultimato que ele não ouviu espera 14 dias, uma vez.
  ME4 A MÃO DELE: fala, da, conta, apaga, acende, olha e prova: cada um uma vez por lance, só no lance que ele conhece; a recusa não muda nada; a peça passa de mão, e nenhuma prata nasce.
  ME5 A GUERRA NO PAPEL: 400 guerras com 0, 1, 2 e 3 pontos na defesa, nas três bordas: a mediana de semanas até o sexto passo sobe a cada ponto, e com 3 ainda cai alguma.
  ME6 AS ESSÊNCIAS: cada uma das 24, sozinha, num lado ou no outro, muda a força, o passo, ou outra coisa do mundo; nenhuma leva o ajuste de um lado a mais de 5; a oposta do outro lado cala as duas.
  ME7 A GUERRA DE VERDADE: a arma entregue paga 60% até metade do caixa, conta, é tomada e troca de lado; as marcas comparadas; o duelo; cobrir as Marés; o cofre seco de Quitânia; a Mítica; o portão com três leis; a bandeira que muda e volta; tudo
      com a prata igual e o mundo são.
  ME8 A COROA: os dois selos; a regência com três de quatro; o desfecho da guerra das casas dá a cadeira; o papel do selo vencido se resgata.
  ME9 O PREÇO E O "?": fecho 1,4 na matéria própria, guerra 1,25 no metal perto da frente, Grundar 1,5; com o caderno vazio, tela nenhuma diz nome de reino de fora.
  ME10 0 PONTO DE FORÇA NA LUTA: o mesmo duelo com a etapa e sem ela, dado por dado igual (luta.duelos, var=True).

Nada é gravado no save: mundo gerado, em memória, com a pasta trocada por uma temporária.
Uso: python3 provas_reinos_mesa.py [ME1 ME4 ...]      (sem nome nenhum, só as curtas; `longas`: as que esperam provas_reinos_longas.py; `tudo`: todas)
     python3 provas_reinos_mesa.py ME2 inteiro            20 sementes (uns minutos: em segundo plano)"""
import collections, contextlib, copy, io, json, os, pickle, random, secrets, statistics, sys, tempfile, time

RAIZ = os.path.dirname(os.path.abspath(__file__)); sys.dont_write_bytecode = True; sys.path.insert(0, RAIZ); os.chdir(RAIZ)
_TMP = tempfile.TemporaryDirectory(prefix='provas_reinos_mesa_'); os.environ['MOTOR10_MUNDO'] = _TMP.name
_R = random.Random(1210); secrets.randbelow = lambda n: _R.randrange(n); secrets.choice = lambda x: _R.choice(x)      # o dado do mundo, repetível só aqui

import estado, ato, gera, cria, peso, luta, fala, mercado, itens, noticias, caixa, frentes, essencias, ganchos as G, etapa_variedade as V, tabelas as TB, tabelas_mundo as M, tabelas_regiao as TG, tabelas_segredo as TS
import reinos as R, reinos_mesa as ME, tabelas_reinos_mesa as T
G.carrega()
RES = {}; RUIM = []
def clona(x): return pickle.loads(pickle.dumps(x, 5))      # a cópia de um mundo, três vezes mais depressa que copy.deepcopy, e igual
def diz(nome, ok, mais=''): RES[nome] = bool(ok); print(('ok     ' if ok else 'FALHA  ') + nome + (f'   {mais}' if mais != '' else ''), flush=True)
def q(fn, *a, **k):
    with contextlib.redirect_stdout(io.StringIO()):
        try: return fn(*a, **k)
        except SystemExit as e: return 'SAIU ' + str(e)
def foto(E): return json.dumps({k: v for k, v in E.items() if k not in ('turno', '_uso')}, sort_keys=True, ensure_ascii=False, default=str)


_E0 = {}
def mundo(s=5, entra=True, sabe=True):
    if s not in _E0: _E0[s] = gera.mundo(s)[0]; q(cria.nasce, _E0[s], 'humano', 2, 'fio', 'Prova'); q(peso.entrada, _E0[s])
    if (s, entra, sabe) in _E0: E = pickle.loads(_E0[s, entra, sabe]); return E, estado.eu(E)
    E = clona(_E0[s]); pid = estado.eu(E)
    if entra: V.entra(E, frentes=('reinos',))
    else: estado.da_etapa_registra(E)
    if entra and sabe:
        for r in R.IDS: estado.aplica(E, 'reino', R.aprende(E, pid, r) + [['mundo', 'fora', r, 'sabido', 'junta', 'sinal']], quem=[pid], texto='x')
    _E0[s, entra, sabe] = pickle.dumps(E); return E, pid
def noite(E):
    """a noite das frentes da guerra (a da borda, a das casas), da notícia e da mesa: o bastante para a semana"""
    a, pe = frentes.ativas, peso.espalha; frentes.ativas = lambda E: {k: f for k, f in a(E).items() if f['molde'] in ('fronteira', 'guerra', 'trono')}; peso.espalha = lambda E: None
    try: noticias.virada(E); frentes.virada(E)
    finally: frentes.ativas, peso.espalha = a, pe
def dia(E, n=1, sinais=False):
    for _ in range(n):
        estado.aplica(E, 'tempo', [['relogio', M.BLOCOS_DIA]], texto='um dia'); noite(E)
        if sinais: R._semana(E); R._paginas(E)
        ME.virada(E)
def descansa(E, pid): p = E['gente'][pid]; p['corpo'] = dict(fome=0, sono=0, cansaco=0); p['pv'] = estado.pv_max(p)
def vai(E, pid, lid): E['gente'][pid]['lugar'] = lid; descansa(E, pid)
def da(E, pid, n): estado.aplica(E, 'mestre', [['pessoa', pid, 'moedas', 'soma', n]], texto='prata da prova')
def peca(E, dono, cat=2, tipo='arma', feito=None, **k):
    it = itens.item(tipo, cat, **({'familia': 'espada'} if tipo == 'arma' else {}), dono=dono); it.update(feito_por=feito or dono, **k)
    estado.aplica(E, 'mestre', [['item', 'nasce', it]], texto='a peça da prova'); return f"i{E['itens']['seq']:04d}"
def cmd(E, *a): r = q(R.comando, E, estado.eu(E), [str(x) for x in a]); return r[0] if isinstance(r, tuple) else r
def poe(E, a, b, **k): estado.aplica(E, 'reino', [['mundo', 'oculto', 'reinos/pares.' + ME.chave(a, b), 'poe', dict(ME.par(E, a, b), **k)]], texto='o par da prova')
def lanca(E, k, a, b, alvo=None, sabe=True):
    estado.aplica(E, 'reino', ME.abre_lance(E, k, a, b, alvo), texto='o lance da prova'); L = ME.lances(E)[-1]
    if sabe: L['sab'] = [estado.eu(E)]
    return L
@contextlib.contextmanager
def certo(sim=True):
    """o dado do lance cai sempre do mesmo lado"""
    c = T.ABRE['contra']; T.ABRE['contra'] = -99 if sim else 99
    try: yield
    finally: T.ABRE['contra'] = c
@contextlib.contextmanager
def ganha(sim=True):
    f = fala.pede; fala.pede = lambda *a, **k: (dict(ganhou=sim), 'ele ouve')
    try: yield
    finally: fala.pede = f
class Conta:
    def __init__(self, E): self.E = E; self.p = R.prata_total(E); self.ruim = []
    def __call__(self, onde=''):
        z = R.prata_total(self.E)
        if abs(z - self.p) > 1e-6: self.ruim.append((onde, round(z - self.p, 2))); self.p = z
        e = estado.valida(self.E)
        if e: self.ruim.append((onde, e[:2]))
    def zera(self): self.p = R.prata_total(self.E)
def guerra(E, r='r_quitania', mot=('letra', 'teto')):
    """a guerra com Belogar, começada pelo ultimato"""
    poe(E, r, 'r_hoje', h=-4, mot={m: E['relogio']['dia'] for m in mot}); lanca(E, 'ultimato', r, 'r_hoje'); L = ME.lances(E)[-1]; F = ME.Folha(E); c = ME.conselho; ME.conselho = lambda *a: False
    try:
        with certo(): ME._cai(E, F, L); F.aplica('a guerra da prova')
    finally: ME.conselho = c
    return next(W for W in ME.guerras(E) if W['par'] and r in W['par'])


# ---------- ME1 ----------
def me1():
    c = (len(T.PARES), len(T.MOTIVOS), len(T.LANCES), len(T.MOVES), len(T.ESS_GUERRA), len(T.ESS_CONTA)); diz('ME1 10 pares, 8 motivos, 12 lances, 12 linhas da semana, 24 essências', c == (10, 8, 12, 12, 24, 24), c)
    import tabelas_essencias as TE
    diz('ME1 as 24 são as do mundo', set(T.ESS_CONTA) == set(T.ESS_GUERRA) == set(TE.E))
    pub = (open(os.path.join(RAIZ, 'tabelas_reinos_mesa.py'), encoding='utf-8').read() + open(os.path.join(RAIZ, 'reinos_mesa.py'), encoding='utf-8').read()).lower(); fr = [str(x).lower() for v in TS.REINOS['CAMADA'].values() for x in v]
    diz('ME1 nenhuma frase da segunda camada no que se pode ler', not [f for f in fr if f in pub] and set(TS.REINOS['CAMADA']) == set(T.LANCES) == set(TS.REINOS['CAMADA_EF']), len(fr))


# ---------- ME2 ----------
def me2(n=8):
    anos = []; ruim = []; kb = []; t = 0; dias = 0; abre = collections.Counter(); mots = set(); maior = 0; cofre = 9999; guerras = 0
    for i in range(n):
        E, pid = mundo((5, 8)[i % 2], sabe=False); E['relogio']['semente'] = 4000 + i; p0 = R.prata_total(E); d0 = E['relogio']['dia']; vistos = set()
        apl = estado.aplica; soma = [0, 0]
        def conta(E_, tipo, ef, *a, **k):
            if conta.liga: soma[0] += 1; soma[1] += len(json.dumps([tipo, ef, a, k], ensure_ascii=False, default=str).encode())
            return apl(E_, tipo, ef, *a, **k)
        conta.liga = False; estado.aplica = conta
        try:
            for ano in range(2):
                nf = 0; gb = False
                for _ in range(364):
                    apl(E, 'tempo', [['relogio', M.BLOCOS_DIA]], texto='um dia'); noite(E); R._semana(E); R._paginas(E); a = {L['n'] for L in ME.lances(E)}; g0 = {k for k, p in ME.pares(E).items() if p.get('guerra')}; soma[:] = [0, 0]; conta.liga = True; t0 = time.process_time(); ME.virada(E); t += time.process_time() - t0; conta.liga = False; dias += 1
                    L = ME.lances(E); nf += len(a - {x['n'] for x in L}); g = {k for k, p in ME.pares(E).items() if p.get('guerra')}
                    for x in L:
                        if x['n'] not in vistos: vistos.add(x['n']); abre[x['k']] += 1
                    if len(L) > T.ABRE['curso'] or sum(ME._toca(x) for x in L) > 1 + any(x['k'] == 'emprestimo' for x in L): ruim.append(('lances', [(x['k'], x['a'], x['b']) for x in L]))
                    if len(g) > T.GUERRA['mundo'] or sum('r_hoje' in k for k in g) > 1: ruim.append(('guerras', g))
                    if E['relogio']['dia'] - d0 < T.GUERRA['entrada'] and any('r_hoje' in k for k in g): ruim.append('guerra cedo')
                    gb |= any('r_hoje' in k for k in g - g0); guerras += len(g - g0); mots |= {m for p in ME.pares(E).values() for m in p.get('mot') or {}}; cofre = min([cofre] + [R.cofre(E, r) for r in R.IDS])
                    if E['relogio']['dia'] % 7 == T.SEMANA and not ME.guerras(E) and not g0: kb.append(soma[1]); ruim += [('eventos', soma[0])] if soma[0] > 1 else []
                    maior = max(maior, sum(len(x.encode()) + 1 for x in ME.mesa(E)))
                anos.append((nf, gb))
            if abs(R.prata_total(E) - p0) > 1e-6: ruim.append(('prata', i, R.prata_total(E) - p0))
            e = estado.valida(E); ruim += [('valida', e[:2])] if e else []
        finally: estado.aplica = apl
    m = statistics.mean(a for a, _ in anos); gb = 100 * sum(b for _, b in anos) / len(anos)
    diz('ME2 a prata é igual, o mundo são, e os tetos de lance e de guerra seguram', not ruim, ruim[:3] or f'{len(anos)} anos, {guerras} guerras')
    diz('ME2 10 a 20 lances vencidos por ano', 10 <= m <= 20, f'média {m:.1f} (de {min(a for a, _ in anos)} a {max(a for a, _ in anos)})')
    diz('ME2 guerra com Belogar em 10 a 35 em 100 dos anos', 10 <= gb <= 35, f'{gb:.0f} em 100, em {len(anos)} anos')
    diz('ME2 nenhum cofre abaixo de 1000', cofre >= 1000, cofre); diz('ME2 sem guerra, a semana custa até 0,6 KB na média', statistics.mean(kb) <= 600, f'média {statistics.mean(kb):.0f} bytes, mediana {statistics.median(kb):.0f}'); diz('ME2 até 0,03 s por dia, e a mesa até 200 bytes', t / dias <= .03 and maior <= 200, f'{1000 * t / dias:.1f} ms, {maior} bytes')
    if n >= 20: diz('ME2 os 12 lances e os 8 motivos aparecem', set(abre) == set(T.LANCES) and mots == set(T.MOTIVOS), (dict(abre), sorted(set(T.MOTIVOS) - mots)))
    else: print('       abriram:', dict(abre), '· motivos:', sorted(mots))


# ---------- ME3 ----------
def _procura(E, r, i=0):
    k = sorted(k for k, g in E['gente'].items() if g['estado'] == 'vivo' and g['lugar'] == 'vale_do_corvo' and not g.get('jogador') and g.get('papel') in ('guarda', 'lavrador', 'taverneiro', 'aprendiz'))[i]
    estado.aplica(E, 'reino', [['pessoa', k, 'marca.procurado', 'poe', dict((E['gente'][k].get('marca') or {}).get('procurado') or {}, **{r: dict(g=2, crime='prova')})]], quem=[k], texto='x'); return k
def me3():
    casos = [('caravana', 'r_orvalia', 'r_hoje'), ('caravana', 'r_mares', 'r_orvalia'), ('casamento', 'r_orvalia', 'r_hoje'), ('casamento', 'r_quitania', 'r_hoje'), ('casamento', 'r_grundar', 'r_mares'), ('emprestimo', 'r_quitania', 'r_hoje'), ('entrega', 'r_orvalia', 'r_hoje'), ('fecho', 'r_mares', 'r_hoje'), ('espia', 'r_quitania', 'r_hoje'),
             ('aliciar', 'r_grundar', 'r_hoje'), ('aliciar', 'r_quitania', 'r_hoje', 'eu'), ('refugiados', 'r_quitania', 'r_hoje'), ('marcos', 'r_orvalia', 'r_hoje'), ('ultimato', 'r_mares', 'r_hoje'), ('ultimato', 'r_grundar', 'r_hoje'), ('ultimato', 'r_mares', 'r_quitania'), ('tregua', 'r_mares', 'r_quitania'), ('perdao', 'r_mares', 'r_hoje')]
    ruim = []; acesos = set(); muda = 0
    for c in casos:
        for sim in (True, False):
            for s in {'espia': (5, 6, 7, 8, 9), 'ultimato': (5, 8)}.get(c[0], (5,) if sim else (8,)):
                E, pid = mundo(s if s in (5, 8) else 5); E['relogio']['semente'] += s; k, a, b = c[:3]; al = pid if len(c) > 3 else None; poe(E, a, b, h=-4 if k in ('ultimato', 'tregua') else -2 if k in ('fecho', 'marcos') else 0, mot={'letra': 1, 'teto': 1} if k in ('ultimato', 'tregua') else {})
                if k == 'tregua': poe(E, a, b, guerra=dict(desde=1, a=a, b=b))
                if not al and k in ('casamento', 'aliciar', 'emprestimo'):
                    al = {'casamento': (ME._solteiro(E) or [None])[0] if 'r_hoje' in (a, b) else ME.FILHO[b], 'aliciar': (ME._ferreiros(E) or [None])[0], 'emprestimo': 'vale_do_corvo' if 'vale_do_corvo' in E['lugares'] else ME._povos(E)[0]}[k]
                    if k == 'emprestimo': E['lugares'][al]['estoque']['comida'] = 5
                    if al is None: continue
                da(E, pid, 0); cta = Conta(E); L = lanca(E, k, a, b, al); f0 = foto(E); F = ME.Folha(E)
                try:
                    with certo(sim): q(ME._cai, E, F, L); F.aplica('o lance da prova')
                except BaseException as e: ruim.append((k, sim, s, repr(e)[:200])); continue
                cta((k, sim, s)); ruim += cta.ruim; muda += foto(E) != f0; acesos |= {m for p in ME.pares(E).values() for m in p.get('mot') or {}}
                if any(x['n'] == L['n'] for x in ME.lances(E)): ruim.append((k, 'o lance ficou'))
                if len(F.no) < 1 and k != 'espia': ruim.append((k, sim, 'sem notícia'))
                bs = [x for x in F.no if '{' in x[1] or 'None' in x[1]]; ruim += [(k, bs)] if bs else []
                if k == 'emprestimo' and sim and (__import__('regiao').dias_de_comida(E, al) < 35 or not ME.empenho(E, al)): ruim.append('o pão não veio')
                if k == 'ultimato' and sim and 'r_hoje' in (a, b) and not ME.conselho(E, a) and not any(W['par'] for W in ME.guerras(E)): ruim.append((k, a, 'sem guerra'))
                dia(E, 1)
                e = estado.valida(E); ruim += [(k, sim, e[:2])] if e else []
    diz('ME3 os 12 lances caem e morrem: mundo são, prata igual, a notícia certa', not ruim, ruim[:4] or f'{muda} quedas')
    n = 0; caiu = 0
    for r in R.IDS:
        for m in ('letra', 'teto', 'sangue', 'refem', 'marco', 'olho'):
            E, pid = mundo(); o = 'materia'; poe(E, r, 'r_hoje', h=-4, mot={m: 1, o: 1}); lanca(E, 'ultimato', r, 'r_hoje'); estado.aplica(E, 'reino', ME.apaga(E, r, 'r_hoje', m, pid), texto='x'); n += 1; caiu += not ME.lances(E) and ME.humor(E, r, 'r_hoje') == -3
            E, pid = mundo(); W = guerra(E, r, (m, o)); estado.aplica(E, 'reino', ME.apaga(E, r, 'r_hoje', m, pid), texto='x'); n += 1; caiu += not any(W['par'] for W in ME.guerras(E)) and (r == 'r_grundar' or E['mundo']['frentes'][W['fid']]['fim'] == 'barrada')
    diz('ME3 apagar um pé derruba o ultimato e acaba a guerra, sempre', caiu == n, f'{caiu} de {n}')
    E, pid = mundo(); d = E['relogio']['dia']; poe(E, 'r_mares', 'r_hoje', h=-4, mot={'letra': d, 'teto': d}); L = lanca(E, 'ultimato', 'r_mares', 'r_hoje', sabe=False); L['cai'] = d; vai(E, pid, 'vale_do_corvo')
    while E['relogio']['dia'] % 7 != T.SEMANA: dia(E)
    L = ME._ls(E, L['n']); ok = L and L['esperou'] == 1 and L['cai'] == d + T.GUERRA['espera']
    dia(E, 21); diz('ME3 o ultimato que ele não ouviu espera 14 dias, uma vez só', ok and not ME._ls(E, L['n']), ok)
    falta = set(T.MOTIVOS) - acesos - {'materia', 'refem', 'sangue'}; diz('ME3 o que os lances acendem', not falta, sorted(acesos))


# ---------- ME4 ----------
def me4():
    ruim = []; E, pid = mundo(); vai(E, pid, 'vale_do_corvo'); da(E, pid, 500); c = Conta(E); noivo = ME._solteiro(E)[0]
    L = lanca(E, 'casamento', 'r_orvalia', 'r_hoje', noivo, sabe=False); r = cmd(E, 'lance', L['n']); ruim += [] if 'SAIU' in r else ['viu o lance que não ouviu']; ME._ls(E, L['n'])['sab'] = [pid]
    r = cmd(E, 'lance', L['n']); ruim += [] if 'Quem decide' in r and '?' in r else [r[:300]]
    vai(E, pid, E['gente'][noivo]['lugar']); f0 = foto(E); r = cmd(E, 'lance', L['n'], 'fala', 'favor'); ruim += [] if 'vai`' in r and foto(E) == f0 else ['a conta mexeu no mundo']
    with ganha(): r = cmd(E, 'lance', L['n'], 'fala', 'favor', 'vai')
    ruim += [] if ME._ls(E, L['n'])['peso'] == T.FALA['peso'] else [('fala', r[-200:])]; f0 = foto(E); r = cmd(E, 'lance', L['n'], 'fala', 'favor', 'vai'); ruim += [] if 'SAIU' in r and foto(E) == f0 else ['falou duas vezes']
    fraca = peca(E, pid, 1); f0 = foto(E); r = cmd(E, 'lance', L['n'], 'da', fraca, 'favor'); ruim += [] if 'SAIU' in r and foto(E) == f0 else ['deu a Incomum']
    boa = peca(E, pid, 3); r = cmd(E, 'lance', L['n'], 'da', boa, 'contra'); ruim += [] if ME._ls(E, L['n'])['peso'] == 0 and E['itens']['itens'][boa]['dono'] == noivo else [('da', r)]
    cap = next(k for c_ in ME.casas(E) for k in [ME._senhor(E, c_)] if k and ME.casas(E)[c_]['puxa'].get('r_orvalia', 0) < 0); vai(E, pid, E['gente'][cap]['lugar']); r = cmd(E, 'lance', L['n'], 'conta', cap); ruim += [] if ME._ls(E, L['n'])['peso'] == -1 and ME._oc(E, 'reinos/soube') else [('conta', r)]
    c('casamento'); dia(E, 21); ruim += [] if not ME._oc(E, 'reinos/soube') else ['o outro lado não soube']
    n0 = len(E['gente'][noivo].get('memoria') or []); diz('ME4 fala, da e conta: uma vez, só no que conhece, e a recusa não muda nada', not ruim + c.ruim, (ruim + c.ruim)[:3])
    # os motivos
    ruim = []; feitos = collections.Counter()
    for m in T.MOTIVOS:
        for v in ('apaga', 'acende'):
            E, pid = mundo(); r = 'r_quitania' if m == 'letra' else 'r_orvalia'; o = ME._beira(E, r); k = 'casamento' if m == 'leito' else 'fecho'; al = ME._solteiro(E)[0] if k == 'casamento' else None; vai(E, pid, o); da(E, pid, 900)
            poe(E, r, 'r_hoje', h=-2, mot={m: 1, 'olho' if m != 'olho' else 'marco': 1} if v == 'apaga' else {'olho' if m != 'olho' else 'marco': 1}); L = lanca(E, k, r, 'r_hoje', al); extra = []
            if m == 'materia':
                p_ = ME.proibida; ME.proibida = lambda r_, b: b == 'remédio'; estado.aplica(E, 'mestre', [['pessoa', pid, 'carga.remédio', 'soma', 3]], texto='x')
            if m == 'letra' and v == 'apaga': estado.aplica(E, 'reino', [['mundo', 'oculto', 'reinos/empenho.' + o, 'poe', dict(n=120, de='casa_mae', desde=1, vence=2)]], texto='x')
            if m == 'letra' and v == 'acende': E['gente'][pid].setdefault('marca', {})['nos'] = {'casa_mae': dict(n=50, vence=0)}
            if m == 'teto': k_ = _procura(E, r); E['gente'][k_]['lugar'] = o
            if m in ('sangue', 'olho', 'refem'): W = next((k_ for k_, g in E['gente'].items() if g['estado'] == 'vivo' and g.get('papel') in ('guarda', 'capitão') and g['lugar'] == o), None) or next(k_ for k_, g in sorted(E['gente'].items()) if g['estado'] == 'vivo' and g.get('papel') == 'guarda'); E['gente'][W]['lugar'] = o
            if m == 'sangue': arma = peca(E, next(k_ for k_, g in sorted(E['gente'].items()) if g['estado'] == 'vivo' and g.get('papel') == 'lavrador'), 1, feito=pid)
            if m in ('leito', 'refem') and v == 'apaga': extra = [peca(E, pid, 2)]
            if m == 'leito': vai(E, pid, E['gente'][ME._decide(E, L)]['lugar'] if v == 'apaga' else ME._lugar(E, L))
            c = Conta(E)
            with ganha(): x = cmd(E, 'lance', L['n'], v, m, *extra, *(['vai'] if m == 'olho' else []))
            if m == 'materia': ME.proibida = p_
            c((m, v)); ruim += c.ruim; tem = m in (ME.par(E, r, 'r_hoje').get('mot') or {}); pode = bool(T.MOTIVOS[m][3 if v == 'apaga' else 2])
            if pode and ('SAIU' in str(x) or tem != (v == 'acende')): ruim.append((m, v, str(x)[:160]))
            elif not pode and 'SAIU' not in str(x): ruim.append((m, v, 'fez o que não se faz'))
            else: feitos[v] += pode
    diz('ME4 os motivos: os oito se apagam à mão, e se acendem os que se acendem', not ruim and feitos['apaga'] == 8, ruim[:3] or dict(feitos))
    # a camada
    ruim = []
    for k in T.LANCES:
        E, pid = mundo(); poe(E, 'r_orvalia', 'r_hoje', h=-1, mot={'letra': 1, 'marco': 2}, falso=['letra'], **({'guerra': dict(desde=1, a='r_orvalia', b='r_hoje')} if k == 'tregua' else {})); _procura(E, 'r_orvalia'); al = {'casamento': ME._solteiro(E)[0], 'aliciar': ME._ferreiros(E)[0], 'emprestimo': 'vale_do_corvo'}.get(k); L = lanca(E, k, 'r_orvalia', 'r_hoje', al); L['cam'] = 1; vai(E, pid, ME._lugar(E, L)); c = Conta(E); x = 'ela'
        t = __import__('teste'); ro = t.rola; t.rola = lambda *a, **k_: dict(ro(*a, **k_), total=99)
        try: x = cmd(E, 'lance', L['n'], 'olha')
        finally: t.rola = ro
        c((k, 'olha')); L = ME._ls(E, L['n'])
        if not L or not L.get('viu'): ruim.append((k, x[:200])); continue
        x2 = cmd(E, 'lance', L['n'], 'prova'); c((k, 'prova')); ruim += c.ruim + ([(k, x2[:200])] if 'SAIU' in x2 or 'voz alta' not in x2 else [])
    diz('ME4 olhar e provar, nos 12 lances', not ruim, ruim[:3])


# ---------- ME5 ----------
def me5():
    E, _ = mundo(); FR = TG.FRENTE_ROLA; rs = random.Random(5); linhas = []; ok = True
    for r in T.FORCA:
        b = ME._borda(E, r); l = E['lugares'][b]; med = []; caem = 0
        for p in range(4):
            S = []
            for _ in range(400):
                k = 0; parada = 0; s = 0
                while k < 6 and s < 400:
                    s += 1; t = rs.randint(1, 10) + rs.randint(1, 10) + T.FORCA[r] - p + max(0, parada + 1 - (FR['parada'] - 1)); contra = FR['contra'] + (l.get('resiste') or 0) + (l.get('guarda') or 0) // FR['resiste_guarda'] - (FR['comeco'] if k < 2 else 0); parada += 1
                    if t >= contra: k += 1; parada = 0
                S.append(s)
            med.append(statistics.median(S)); caem = sum(x < 26 for x in S)
        ok &= med == sorted(med) and len(set(med)) == 4 and caem > 0; linhas.append(f"{E['lugares'][b]['nome']}: {[int(x) for x in med]}, com 3 cai antes de meio ano em {caem} de 400")
    diz('ME5 as semanas até o sexto passo sobem a cada ponto, e com 3 ainda cai alguma', ok, ' · '.join(linhas)); s = lambda *c: ME.em_pontos(ME.soma_armas([(x, 1) for x in c]))
    diz('ME5 a soma: seis Comuns ou uma Épica 1 ponto; teto 3', (s(0, 0, 0), s(*[0] * 6), s(1, 1, 1, 1), s(2), s(3), s(5), s(5, 3), s(5, 5, 5, 5)) == (0, 1, 1, 0, 1, 1, 2, 3), (s(0, 0, 0), s(*[0] * 6), s(1, 1, 1, 1), s(2), s(3), s(5), s(5, 3), s(5, 5, 5, 5)))


# ---------- ME6 ----------
def _com_essencia(E, W, lado, e, cat=3):
    q_ = ME._campeao(E, W, lado); i = peca(E, q_, cat); A = clona((ME._oc(E, 'reinos/armas') or {}).get(W['fr']) or {'def': {}, 'atq': {}}); A[lado][i] = [cat, E['relogio']['dia']]
    estado.aplica(E, 'reino', [['mundo', 'oculto', f"reinos/armas.{W['fr']}", 'poe', dict(A, mexeu=A.get('mexeu', 0))]], texto='x'); return i
def me6():
    ruim = []; muda = 0; dp = essencias.da_peca; efeito = {}; campos = ('forca', 'passo')
    try:
        for e in T.ESS_CONTA:
            for lado in ('def', 'atq'):
                if (e, lado) in (('espinho', 'atq'), ('vazio', 'atq')): continue      # o espinho segura quem está dentro; o vazio cala Orvália, e não serve a ela
                fez = False
                for perdeu in (True, False):
                    E, pid = mundo(); W = guerra(E, 'r_orvalia' if e == 'vazio' else 'r_quitania'); fid = W['fid']; f = E['mundo']['frentes'][fid]; o = f['onde']; vai(E, pid, o)
                    if ME._campeao(E, W, 'def') is None: E['gente'][next(k for k, g in sorted(E['gente'].items()) if g['estado'] == 'vivo' and g.get('papel') == 'capitão' and not (g.get('marca') or {}).get('de_reino'))]['lugar'] = o
                    q_ = {l: ME._campeao(E, W, l) for l in ('def', 'atq')}
                    if e in ('sangue',): E['mundo']['oculto']['reinos/pares'][W['par']]['guerra']['perd'] = {lado: 2}
                    if e == 'elo':
                        x = 'r_hoje' if lado == 'def' else W['a']; al = 'r_grundar'; poe(E, x, al, h=4, mot={}); poe(E, al, 'r_mares', mot={'letra': 1})
                    if e == 'água': import regiao; s_ = next(x for x, _ in regiao.estradas(E, o)); estado.aplica(E, 'reino', [['lugar', s_, 'fechada', 'poe', dict(por=f['nome'], dia=1)]], texto='x')
                    f['passo'] = 5 if e in ('espinho', 'terra') else 2; E['mundo']['oculto']['reinos/pares'][W['par']]['guerra']['p'] = f['passo']
                    if e in ('peso', 'tempo'): W = ME._guerra(E, W['fr']); _com_essencia(E, W, 'atq' if lado == 'def' else 'def', 'x', 2)
                    if e == 'peso': pass
                    W = ME._guerra(E, W['fr']); i = _com_essencia(E, W, lado, e); essencias.da_peca = lambda it, _i=i, _e=e: [(_e, 1, 'núcleo')] if it.get('id') == _i else []
                    if E['itens']['itens'][i].get('dono') not in q_.values(): ruim.append((e, 'sem capitão')); break
                    p0 = R.prata_total(E); n0, X, mud = ME._ajuste(E, ME._guerra(E, W['fr']), E['relogio']['dia'], False); n1, X, mud = ME._ajuste(E, ME._guerra(E, W['fr']), E['relogio']['dia'], True)
                    if not X[lado]: ruim.append((e, lado, 'não fala')); break
                    if n1 != -99 and abs(n1) > T.TETO_ESS: ruim.append((e, lado, n1))
                    fez |= n1 != n0; g = E['mundo']['oculto']['reinos/pares'][W['par']]['guerra']; g['fala'] = {lado: list(X[lado][:2])}; f['desde'] = E['relogio']['dia'] - 7; f['passo'] += 1 if perdeu and f['passo'] < 5 else 0; a = clona(E)
                    ME._dia_da_guerra(E, clona(ME._guerra(E, W['fr']))); err = estado.valida(E)
                    if err or abs(R.prata_total(E) - p0) > 1e-6: ruim.append((e, lado, err[:2] if err else R.prata_total(E) - p0))
                    fez |= any(json.dumps(E[x], sort_keys=True, default=str) != json.dumps(a[x], sort_keys=True, default=str) for x in ('lugares', 'gente')) or ME.motivos(E, *W['par'].split('|')) != ME.motivos(a, *W['par'].split('|')) or bool((ME.par(E, *W['par'].split('|')).get('guerra') or {}).get('res'))
                    P = 'ess/%s@guerra' % e
                    if not __import__('caderno').sabe(E['gente'][pid], P): ruim.append((e, 'o caderno não escreveu'))
                    for _ in range(8): dia(E)
                    err = estado.valida(E); ruim += [(e, lado, 'depois', err[:2])] if err else []
                muda += fez; efeito[e, lado] = fez
        essencias.da_peca = dp; E, pid = mundo(); W = guerra(E); o = W['f']['onde']; i = _com_essencia(E, W, 'def', 'fogo'); j = _com_essencia(E, W, 'atq', 'gelo'); op = essencias.oposta('fogo'); essencias.da_peca = lambda it: [('fogo' if it.get('id') == i else op, 1, 'núcleo')] if it.get('id') in (i, j) else []
        E['mundo']['frentes'][W['fid']]['passo'] = 2; W = ME._guerra(E, W['fr']); X, mud, N = ME._ess_da_semana(E, W, o, random.Random(1)); cala = mud and N == {'def': 0, 'atq': 0}
    finally: essencias.da_peca = dp
    nada = [k for k, v in efeito.items() if not v]; diz('ME6 cada essência muda a força, o passo ou o mundo, e nenhuma passa de 5', not ruim and not nada, ruim[:4] or nada or f'{muda} casos'); diz('ME6 a oposta do outro lado cala as duas', cala, op)


# ---------- ME7 ----------
def me7():
    ruim = []; E, pid = mundo(); da(E, pid, 2000); W = guerra(E); o = W['f']['onde']; vai(E, pid, o); fr = W['fr']; cta = Conta(E); q_ = ME._campeao(E, W, 'def')
    if not q_ or E['gente'][q_]['lugar'] != o: q_ = q_ or next(k for k, g in sorted(E['gente'].items()) if g.get('papel') == 'capitão' and g['estado'] == 'vivo'); E['gente'][q_]['lugar'] = o
    cap = W['g']['cap']; E['gente'][cap]['lugar'] = o; ruim += [] if 'A GUERRA DE QUITÂNIA' in cmd(E, 'guerra') else [('tela', cmd(E, 'guerra')[:300])]
    i = peca(E, pid, 3); cx = E['lugares'][o]['estoque'].get('prata', 0); m0 = E['gente'][pid]['moedas']; v = int(mercado.valor(E['itens']['itens'][i]) * .6); f0 = foto(E); y = cmd(E, 'arma', i, 'para=belogar'); ruim += [] if foto(E) == f0 and 'A CONTA' in y and f'{v} de prata' in y and f'paga hoje {int(min(v, cx * .5))}' in y and 'de 0 a 1' in y else [('a conta antes', y)]; x = cmd(E, 'arma', i, 'para=belogar', 'vai'); pago = E['gente'][pid]['moedas'] - m0
    ruim += [] if pago == int(min(v, cx * .5)) and E['itens']['itens'][i]['dono'] == q_ and ME.pontos(E, fr) == (1, 0) else [('paga', pago, v, cx, x[:200], ME.pontos(E, fr))]; cta('arma')
    j = peca(E, pid, 3); c0 = R.cofre(E, 'r_quitania'); x = cmd(E, 'arma', j, 'para=quitânia', 'vai'); ruim += [] if ME.pontos(E, fr) == (1, 1) and R.cofre(E, 'r_quitania') < c0 else [('atq', x[:200])]; cta('arma dois')
    # cada paga: recusada quando ali não há o que dar (e nada muda), aceita quando há; nunca "o resto (0)"
    M_ = lambda: E['gente'][pid]['marca']; casa0 = E['gente'][q_].get('casa'); E['lugares'][o]['estoque'].update({'prata': 40, 'metal:0': 60}); cta.zera()
    for z, tem in (('perdao', 0), ('perdao', 1), ('voto', 0), ('voto', 1), ('voto', 2), ('materia', 0), ('materia', 1), ('graca', 1)):
        if z == 'perdao' and tem: M_()['procurado'] = {'r_hoje': dict(g=2, por='x', desde=1)}
        if z == 'voto': E['gente'][q_]['casa'] = next(iter(ME.casas(E))) if tem else None
        E['lugares'][o]['estoque']['metal:0'] = 0 if (z, tem) == ('materia', 0) else 60
        k = peca(E, pid, 1); f0 = foto(E); y = cmd(E, 'arma', k, 'para=belogar'); x = cmd(E, 'arma', k, 'para=belogar', 'paga=' + z, 'vai'); foi = E['itens']['itens'][k]['dono'] == q_
        ruim += [] if foi == (tem == 1) and ('SAIU' in x) == (tem != 1) and (foi or foto(E) == f0) and '(0)' not in x + y and (z == 'graca' or (f'`paga={z}`: não há' in y) == (tem != 1)) else [(z, tem, x[:200], y[:300])]; cta(z)
        if z == 'perdao' and tem: ruim += [] if M_()['procurado']['r_hoje']['g'] == 1 and 'o cartaz vira aviso' in x and 'grau' not in x + y else [('o perdão', dict(M_()['procurado']), x)]; M_().pop('procurado')
    if casa0: E['gente'][q_]['casa'] = casa0
    else: E['gente'][q_].pop('casa', None)
    E['lugares'][o]['estoque']['prata'] = 9000; k = peca(E, pid, 1); f0 = foto(E); x = cmd(E, 'arma', k, 'para=belogar', 'paga=materia', 'vai'); ruim += [] if 'SAIU' in x and foto(E) == f0 else [('nada faltava', x)]; E['lugares'][o]['estoque']['prata'] = 0; cta.zera()
    k = peca(E, pid, 6); f0 = foto(E); x = cmd(E, 'arma', k, 'para=belogar', 'vai'); ruim += [] if 'SAIU' in x and foto(E) == f0 else ['a Mítica entrou na conta']
    diz('ME7 a arma entregue: 60% do valor até metade do caixa, conta, e as outras pagas', not ruim + cta.ruim, (ruim + cta.ruim)[:3] or f'{pago} de {v}')
    # tomada, marcas, e o fim por dentro
    ruim = []; tom = mar = mortos = 0; N = 60
    for s in range(N):
        A = clona(E); A['relogio']['semente'] = s; f = A['mundo']['frentes'][W['fid']]; f['passo'] = 3; g = A['mundo']['oculto']['reinos/pares'][W['par']]['guerra']; g['p'] = 2; a0 = set(ME._conta(A, fr, 'def')); p0 = R.prata_total(A); n0 = sum(p['estado'] != 'vivo' for p in A['gente'].values()); q(ME._dia_da_guerra, A, clona(ME._guerra(A, fr)))
        t = [i_ for i_ in a0 if i_ not in ME._conta(A, fr, 'def') and i_ in ME._conta(A, fr, 'atq')]; tom += bool(t); mar += bool((ME._guerra(A, fr) or dict(g={}))['g'].get('marcas')); mortos += sum(p['estado'] != 'vivo' for p in A['gente'].values()) - n0; e = estado.valida(A); ruim += [e[:2]] if e else []; ruim += ['prata'] if abs(R.prata_total(A) - p0) > 1e-6 else []
    diz('ME7 a derrota: 1 em 3 perde a peça, que passa a valer para o outro; 1 em 4 compara as marcas (sem sinete, 1 em 10)', not ruim and N * .15 <= tom <= N * .55 and mar <= N * .45, ruim[:2] or f'{tom} tomadas, {mar} comparadas, {mortos} mortos em {N}')
    ruim = []; A = clona(E); cta = Conta(A); d = A['mundo']['frentes'][W['fid']]; d['passo'] = 4; x = cmd(A, 'guerra', 'duelo'); ruim += [] if 'vence em' in x else [('duelo', x[:200])]; x = cmd(A, 'guerra', 'duelo', q_, 'vai'); p = A['mundo']['frentes'][W['fid']]['passo']; ruim += [] if p in (2, 5) and 'SAIU' in cmd(A, 'guerra', 'duelo', q_, 'vai') else [('duelo', p, x[:200])]; cta('duelo')
    A = clona(E); cta2 = Conta(A); x = cmd(A, 'guerra', 'acaba', k); ruim += [] if not any(w['par'] for w in ME.guerras(A)) and A['mundo']['frentes'][W['fid']]['fim'] == 'barrada' else [('acaba', x[:200])]; cta2('acaba')
    A = clona(E); A['mundo']['frentes'][W['fid']]['passo'] = 4; ls = ME._leis_de_ca(__import__('tabelas_reinos_leis'))[:3]
    with ganha(): x = cmd(A, 'guerra', 'abre', *ls, 'vai')
    cta3 = Conta(A); ruim += [] if A['lugares'][o]['reino'] == 'r_quitania' and ME.condicoes(A, o) == ls and not any(w['par'] for w in ME.guerras(A)) else [('abre', ls, x[:200])]; dia(A, 8); cta3('abre')
    poe(A, 'r_quitania', 'r_hoje', h=1); da(A, pid, 9000); cta3.zera(); x = cmd(A, 'resgata', o); ruim += [] if A['lugares'][o]['reino'] == 'r_hoje' else [('compra', x[:200])]; cta3('compra')
    A = clona(E); cta4 = Conta(A); estado.aplica(A, 'reino', [R.cofre_ef('r_quitania', 150 - R.cofre(A, 'r_quitania')), ['estoque', o, 'prata', 'soma', R.cofre(A, 'r_quitania') - 150]], texto='x'); dia(A, 1); ruim += [] if not any(w['par'] for w in ME.guerras(A)) else ['o cofre seco não parou Quitânia']; cta4('seca')
    A, pid = mundo(); da(A, pid, 900); W2 = guerra(A, 'r_mares'); vai(A, pid, W2['f']['onde']); cta5 = Conta(A); m_ = ME._mare_grande; ME._mare_grande = lambda E: True; x = cmd(A, 'guerra', 'cobre', 300); ME._mare_grande = m_; ruim += [] if not any(w['par'] for w in ME.guerras(A)) else [('cobre', x[:200])]; cta5('cobre')
    A, pid = mundo(); W3 = guerra(A, 'r_quitania'); A['mundo']['frentes'][W3['fid']]['passo'] = 5; q(frentes.passo, A, W3['fid']); ME.virada(A); ok = A['lugares'][W3['f']['onde']]['reino'] == 'r_quitania' and not any(w['par'] for w in ME.guerras(A)); ruim += [] if ok and not estado.valida(A) else ['a bandeira não mudou']; dia(A, 30); ruim += estado.valida(A)[:2]
    A, pid = mundo(); W4 = guerra(A, 'r_grundar'); an = lambda: sum(1 for g in A['gente'].values() if (g.get('marca') or {}).get('chamado')); dia(A, 60); saiu = an(); poe(A, 'r_grundar', 'r_hoje', guerra=None); dia(A, 8); ruim += [] if an() == 0 else ['os anões não voltaram']; ruim += estado.valida(A)[:2]
    todas = ruim + cta.ruim + cta2.ruim + cta3.ruim + cta4.ruim + cta5.ruim; diz('ME7 duelo, Mítica, portão com leis, vila comprada, cofre seco, contrato coberto, bandeira que muda, a serra que chama', not todas, todas[:4] or f'{saiu} anão chamado em 60 dias')
    # a encomenda e a loja
    ruim = []; A, pid = mundo(); A['gente'][pid].setdefault('maestria', {})['forja'] = 4; W5 = guerra(A); vai(A, pid, W5['f']['onde']); A['mundo']['frentes'][W5['fid']]['passo'] = 1; q5 = ME._campeao(A, W5, 'def'); A['mundo']['oculto']['reinos/pares'][W5['par']]['guerra']['p'] = 1; n0 = len(caixa.abertos(A)); dia(A, 1); novos = caixa.abertos(A)
    ruim += [] if len(novos) > n0 else ['o capitão não pediu']; diz('ME7 o capitão pede armas pela caixa, uma vez', not ruim, ruim or str(novos[-1])[:160])
    # os ganchos: a peça vendida que o capitão leva, o duelo do próprio jogador, o capitão de fora que morre, a peça dele que mata nobre, o lance que morre com o noivo
    ruim = []; A, pid = mundo(); W6 = guerra(A); o = W6['f']['onde']; vai(A, pid, o); cta6 = Conta(A); levou = 0; q6 = ME._campeao(A, W6, 'def'); da(A, q6, 5000); cta6.zera()
    for _ in range(12): i = peca(A, pid, 1); estado.aplica(A, 'mestre', [['item', i, 'dono', 'poe', None], ['item', i, 'onde', 'poe', o]], texto='na loja'); q(G.junta, 'peca.vendida', A, pid, i, o); levou += A['itens']['itens'][i]['dono'] == q6
    cta6('loja'); ruim += [] if 1 <= levou <= 9 else [('a loja', levou)]; c6 = W6['g']['cap']; A['gente'][c6]['lugar'] = o; A['mundo']['frentes'][W6['fid']]['passo'] = 3; n1, n2 = A['gente'][pid]['nome'], A['gente'][c6]['nome']; x = q(G.junta, 'luta.depois', A, dict(duelo=dict(A=n1, B=n2, venceu=n1, perdeu=n2, ids=[pid, c6]), L=[dict(id=pid, nome=n1, lado='A', estado='pe', pv=9, pvmax=9), dict(id=c6, nome=n2, lado='B', estado='caido', pv=0, pvmax=9)]))
    ruim += [] if A['mundo']['frentes'][W6['fid']]['passo'] == 1 and any('campeões' in str(y) for y in x or []) else [('duelo dele', x)]; cta6('duelo dele'); i = peca(A, c6, 1, feito=pid); G.avisa('peca.feito', A, i, 'matou o capitão Fulano', o); ruim += [] if 'sangue' in ME.motivos(A, 'r_quitania', 'r_hoje') else ['a peça que matou capitão']; cta6('feito')
    nv = ME._solteiro(A)[0]; lanca(A, 'casamento', 'r_orvalia', 'r_hoje', nv); estado.aplica(A, 'mestre', [['pessoa', nv, 'estado', 'poe', 'morto'], ['pessoa', c6, 'estado', 'poe', 'morto']], texto='x'); ME._morreu(A, nv); ME._morreu(A, c6); ruim += [] if not ME.lances(A) else ['o casamento do morto segue']; cta6('morte'); diz('ME7 os ganchos: a loja, o duelo dele, a peça que mata capitão, o noivo morto', not ruim + cta6.ruim, (ruim + cta6.ruim)[:3] or f'{levou} de 12 levadas da loja')


# ---------- ME8 ----------
def _partida(E):
    """como no save: uma casa senta na cadeira, e a outra tem o papel da capital"""
    r = E['mundo']['reinos']['r_hoje']['casa']; x = next(c for c in T.CASAS_PUXAM if c != r and c in E['mundo']['casas']); estado.aplica(E, 'mestre', [['lugar', ME._capital(E), 'casa', 'poe', x]], texto='a coroa partida da prova')
def me8():
    ruim = []; E, pid = mundo(); _partida(E); st, cs = R.coroa(E); cap = ME._capital(E); cta = Conta(E)
    if st != 'partida': ruim.append(('a coroa', st, cs))
    S = [ME._senhor(E, c) for c in ME.casas(E)]; ruim += [] if len([s for s in S if s]) == 4 else [('senhores', S)]; h0 = [ME.humor(E, 'r_hoje', r) for r in R.IDS]; x = cmd(E, 'coroa'); ruim += [] if 'DOIS SELOS' in x else [x[:200]]
    with ganha():
        for s in S[:3]: vai(E, pid, E['gente'][s]['lugar']); x = cmd(E, 'coroa', 'fala', s, 'vai')
    ruim += [] if R.coroa(E)[0] == 'regencia' and [ME.humor(E, 'r_hoje', r) for r in R.IDS] == [h + 1 for h in h0] and not any(f['molde'] in ('trono', 'guerra') and not f['fim'] and f['dono'].startswith('casa:') for f in E['mundo']['frentes'].values()) else [('regência', x[-200:])]
    dia(E, 366); ruim += [] if R.coroa(E)[0] == 'una' else [('depois do ano', R.coroa(E))]; cta('regência'); diz('ME8 dois selos, a regência com três de quatro, e um selo só no fim do ano', not ruim + cta.ruim, (ruim + cta.ruim)[:3])
    ruim = []
    for fim in ('desfecho', 'barrada'):
        E, pid = mundo(); _partida(E); st, cs = R.coroa(E); fid = frentes.nasce(E, 'guerra', 'casa:' + cs[1], ME._capital(E)); da(E, pid, 500); E['gente'][pid].setdefault('marca', {})['cidadania'] = {'r_hoje': dict(desde=1, como='x', selo=cs[0] if fim == 'desfecho' else cs[1], deve=None, faltas=0)}
        if fim == 'desfecho': E['mundo']['frentes'][fid]['passo'] = 5; q(frentes.passo, E, fid)
        else: frentes.barra(E, fid, 'x')
        ME.virada(E); quer = cs[1] if fim == 'desfecho' else cs[0]; ruim += [] if R.coroa(E) == ('una', [quer]) and ME.selo_ate(E, cs[0] if fim == 'desfecho' else cs[1]) == E['relogio']['dia'] + 28 else [(fim, R.coroa(E))]
        s = ME._senhor(E, quer); vai(E, pid, E['gente'][s]['lugar']); c = Conta(E); x = cmd(E, 'resgata'); ruim += [] if E['gente'][pid]['marca']['cidadania']['r_hoje']['selo'] == quer else [(fim, x[:200])]; c('resgata'); ruim += c.ruim
    diz('ME8 a guerra das casas dá a cadeira a quem a vence, ou a quem segura; o papel do outro selo se resgata', not ruim, ruim[:3])


# ---------- ME9 ----------
def me9():
    import tabelas_reinos_vida as TV
    E, pid = mundo(); ruim = []; poe(E, 'r_orvalia', 'r_hoje', h=-3); b = TV.PROPRIA['r_orvalia'][0]; f = ME.fatores(E, 'vale_do_corvo', b); ruim += [] if f == [T.FECHO_PRECO] and not ME.fatores(E, 'vale_do_corvo', 'comida') else [('fecho', f)]
    E, pid = mundo(); W = guerra(E); f = ME.fatores(E, W['f']['onde'], 'metal:0'); ruim += [] if f == [T.GUERRA_METAL] and not ME.fatores(E, W['f']['onde'], 'comida') else [('guerra', f)]
    E, pid = mundo(); guerra(E, 'r_grundar'); f = ME.fatores(E, 'vale_do_corvo', 'metal:1'); ruim += [] if f == [T.GRUNDAR_METAL] else [('grundar', f)]
    E, pid = mundo(); F = ME.Folha(E); ME._faz_move(E, F, 'm_greve', {}); F.aplica('x'); f = ME.fatores(E, R.borda('r_mares'), 'sal'); ruim += [] if f == [1.8] and not ME.fatores(E, 'vale_do_corvo', 'sal') else [('sal', f)]; dia(E, 21); ruim += [] if not ME.fatores(E, R.borda('r_mares'), 'sal') else ['o sal não baixou']
    diz('ME9 os preços: fecho, guerra, Grundar, a semana, e a volta', not ruim, ruim[:3])
    E, pid = mundo(sabe=False); vai(E, pid, 'vale_do_corvo'); [estado.aplica(E, 'reino', [['mundo', 'fora', r, 'sabido', 'junta', 'sinal']], texto='x') for r in R.IDS]; guerra(E); guerra(E, 'r_grundar'); lanca(E, 'fecho', 'r_mares', 'r_quitania'); telas = '\n'.join([cmd(E, 'pares'), cmd(E, 'lance'), cmd(E, 'lance', ME.lances(E)[-1]['n']), cmd(E, 'guerra'), cmd(E, 'coroa'), *ME.mesa(E), *ME.retomar(E)])
    L = [n for n in ('Orvália', 'Quitânia', 'Grundar', 'Marés', 'Mealha', 'Batente') if n in telas]; diz('ME9 com o caderno vazio, tela nenhuma diz nome de reino de fora', not L, L)


# ---------- ME10 ----------
def me10():
    A, _ = mundo(); B, _ = mundo(); guerra(B); R_ = []; x = y = next(k for k, g in sorted(A['gente'].items()) if g['estado'] == 'vivo' and g.get('papel') == 'capitão')
    for E in (A, B): luta.semente(4); R_.append(luta.duelos(lambda: [estado.lutador(E, x)], lambda: [estado.lutador(E, y, nome='o outro')], n=300, inicio='perto', var=True))
    luta.D = luta.Dados(); diz('ME10 0 ponto de força na luta: 300 duelos iguais, com a guerra em curso e sem ela', R_[0] == R_[1], R_)


LONGAS = ('ME2', 'ME3', 'ME6')      # os anos sem jogador, os doze lances nos dez pares, as 24 essências nos dois lados
if __name__ == '__main__':
    t0 = time.time(); A_ = [x.upper() for x in sys.argv[1:]]; P = [x for x in A_ if x.startswith('ME')] or ([] if 'TUDO' in A_ else list(LONGAS) if 'LONGAS' in A_ else [f'ME{i}' for i in range(1, 11) if f'ME{i}' not in LONGAS]); todos = [me1, me2, me3, me4, me5, me6, me7, me8, me9, me10]
    for f in todos:
        if P and f.__name__.upper() not in [x.upper() for x in P]: continue
        t = time.process_time(); f(*([20] if f is me2 and 'inteiro' in sys.argv else [])); print(f'       ({f.__name__.upper()}: {time.process_time() - t:.1f} s de processador)', flush=True)
    n = sum(RES.values()); print(f"\n{n} de {len(RES)} em {time.process_time():.0f} s de processador ({time.time() - t0:.0f} no relógio)"); sys.exit(0 if n == len(RES) else 1)
