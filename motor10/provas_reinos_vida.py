#!/usr/bin/env python3
"""provas_reinos_vida.py — A ETAPA DA VARIEDADE: A PROVA DA VIDA DOS REINOS (reinos_vida.py; o desenho: 12_reinos.md, §13, §14, §15, §19 e §22).      (variedade)

As metas, escritas ANTES de rodar:
  VI1 A PONTE: chegar à vila da borda abre a ponte na hora, em 2 sementes; a cidade abre na virada seguinte (no Batente, sem mão de forja, um dia depois); a gente nasce viva, com a ficha sã; `prata_total` e `valida` certos a cada passo.
  VI2 O TETO: nunca mais de 2 pontes e 2 cidades acesas; quem dorme e acorda volta com o mesmo povo, a mesma produção e a mesma prata; 56 dias longe adormecem; a estrada de quem dorme não aparece aberta para quem está longe.
  VI3 PASSAR: a chance dita é a rolada, a ±3 pontos em 4000; o preço sai na tela antes; mostrar devolve tudo na saída; pagar move a prata; a `corda` não se paga; a prata nunca muda.
  VI4 OS PAPÉIS: cada um entra, cobra e acaba como a tabela diz; os dois juramentos; a detenção prende e solta; a fuga dita é a rolada; o prêmio traz alguém em 15 a 35 em 100 das luas.
  VI5 A TERRA: as três tenências tiram do lugar o que dão; a fome para a courela; o selo caído se perde em 28 dias, e o resgate o salva; duas faltas perdem; a causa pesa −3 e +2 em gente viva do lugar.
  VI6 O QUE FICA: papéis iguais depois de gravar e carregar; a terra e o que ficou guardado passam ao herdeiro.
  VI7 O "?": com o caderno vazio, nenhuma tela minha diz nome de reino, ponte ou cidade; nenhum segredo na tela do jogador.
  VI8 O MUNDO VELHO: sem o marco, os dias andam iguais byte a byte; com ele, as estradas de fora não contam para o mapa nem para o Pé de Estrada; a capital é a mesma.
  VI9 OS DOIS ANOS com 2 pontes e 2 cidades acesas (28 dias inteiros do mundo seguidos, e depois um a cada 28; nos outros, notícia e reinos): `prata_total` igual, nenhum cofre seca, a parte da vida até 0,03 s por dia, e o mercado das quatro até 8 KB por dia.

Nada é gravado no save: mundo gerado, em memória, com a pasta trocada por uma temporária.
Uso: python3 provas_reinos_vida.py [VI1 VI4 ...]      (sem nome nenhum, só as curtas, e a VI1 e o prêmio da VI4 numa semente só; `longas`: as que esperam provas_reinos_longas.py; `tudo`: todas)"""
import contextlib, copy, hashlib, io, json, os, pickle, random, secrets, sys, tempfile, time

RAIZ = os.path.dirname(os.path.abspath(__file__)); sys.dont_write_bytecode = True; sys.path.insert(0, RAIZ); os.chdir(RAIZ)
_TMP = tempfile.TemporaryDirectory(prefix='provas_reinos_vida_'); os.environ['MOTOR10_MUNDO'] = _TMP.name
_R = random.Random(412); secrets.randbelow = lambda n: _R.randrange(n); secrets.choice = lambda x: _R.choice(x)      # o dado do mundo, repetível só aqui

import estado, ato, gera, cria, peso, itens, noticias, caixa, mercado, viagem, ganchos as G, etapa_variedade as V, tabelas_mundo as M, tabelas_segredo as TS
import reinos as R, reinos_vida as VI, tabelas_reinos as TR, tabelas_reinos_vida as TV
G.carrega()
RES = {}
def clona(x): return pickle.loads(pickle.dumps(x, 5))      # a cópia de um mundo, três vezes mais depressa que copy.deepcopy, e igual
def diz(nome, ok, mais=''): RES[nome] = bool(ok); print(('ok     ' if ok else 'FALHA  ') + nome + (f'   {mais}' if mais != '' else ''), flush=True)
def q(fn, *a, **k):
    with contextlib.redirect_stdout(io.StringIO()):
        try: return fn(*a, **k)
        except SystemExit as e: return 'SAIU ' + str(e)
def h(x): return hashlib.sha1(json.dumps(x, sort_keys=True, ensure_ascii=False, default=str).encode()).hexdigest()
def m(E, k): return VI._m(E, estado.eu(E), k)
def nota(E): return ' '.join(E['turno'].get('notas') or [])


_E0 = {}
def mundo(s=5, entra=True):
    if s not in _E0: _E0[s] = gera.mundo(s)[0]; q(cria.nasce, _E0[s], 'humano', 2, 'fio', 'Prova'); q(peso.entrada, _E0[s])
    if entra and (s, 'entra') not in _E0: E = clona(_E0[s]); V.entra(E, frentes=('reinos',)); _E0[s, 'entra'] = pickle.dumps(E, 5)      # a entrada, uma vez por semente
    E = pickle.loads(_E0[s, 'entra']) if entra else clona(_E0[s]); estado.da_etapa_registra(E)
    return E, estado.eu(E)
def dia(E, n=1, vida=True):
    """n dias: só a notícia e os reinos (ou só a vida)"""
    for _ in range(n):
        estado.aplica(E, 'tempo', [['relogio', M.BLOCOS_DIA]], texto='um dia')
        VI.virada(E) if vida else (noticias.virada(E), R.virada(E))
def descansa(E, pid): p = E['gente'][pid]; p['corpo'] = dict(fome=0, sono=0, cansaco=0); p['pv'] = estado.pv_max(p)
def chega(E, pid, lid):
    """põe lá, e deixa a chegada correr"""
    E['gente'][pid]['lugar'] = lid; descansa(E, pid); return '\n'.join(q(G.junta, 'viagem.chega', E, pid) or [])
def cmd(E, *a): r = q(R.comando, E, estado.eu(E), list(a)); return r[0] if isinstance(r, tuple) else r
def da(E, pid, n): estado.aplica(E, 'mestre', [['pessoa', pid, 'moedas', 'soma', n]], texto='prata da prova')
def poe(E, pid, k, v): estado.aplica(E, 'mestre', [['pessoa', pid, 'marca.' + k, 'poe', v]], texto='a marca da prova')
def peca(E, pid, tipo='arma', cat=1, **k):
    it = itens.item(tipo, cat, **({'familia': 'espada'} if tipo == 'arma' else {'oficio': k.pop('oficio')} if 'oficio' in k else {})); it.update(dono=pid, **k)
    estado.aplica(E, 'mestre', [['item', 'nasce', it]], texto='a peça da prova'); return max(E['itens']['itens'], key=lambda i: int(i[1:]) if i[1:].isdigit() else -1)
class Conta:
    """a prata total não muda, e o mundo continua são"""
    def __init__(self, E): self.E = E; self.p = R.prata_total(E); self.ruim = []
    def __call__(self, onde=''):
        z = R.prata_total(self.E)
        if abs(z - self.p) > 1e-6: self.ruim.append((onde, z - self.p)); self.p = z
        e = estado.valida(self.E)
        if e: self.ruim.append((onde, e[:2]))
    def zera(self): self.p = R.prata_total(self.E)


SEM = (5, 8)                                                # as sementes da VI1 e do prêmio da VI4: as duas pelo nome e nas longas; na prova curta, a primeira (as luas são as mesmas 180)
def vi1():
    ruim = []; n = 0
    for s in SEM:
        E, pid = mundo(s); da(E, pid, 300); c = Conta(E)
        bs = [VI.borda(E, r) for r in R.IDS]
        if len(set(bs)) != 4: ruim.append((s, 'bordas repetidas', bs))
        for r in R.IDS:
            p = R.ponte(r); chega(E, pid, VI.borda(E, r)); c((s, r, 'borda'))
            if not VI._acesa(E, p): ruim.append((s, p, 'não abriu')); continue
            t = chega(E, pid, p); cid = TR.PRIMEIRA[r]
            if TV.PONTES[p]['passa'].split(':')[0] not in t: ruim.append((s, p, 'sem dizer como se passa'))
            dia(E); n1 = VI._acesa(E, cid); dia(E); n2 = VI._acesa(E, cid); c((s, r, 'cidade'))
            if n1 != (r != 'r_grundar') or not n2: ruim.append((s, cid, n1, n2))
            g = [k for k in E['gente'] if E['gente'][k]['lugar'] == cid]; n += len(g)
            if len(g) < 5 or any((E['gente'][k].get('marca') or {}).get('de_reino') != r for k in g): ruim.append((s, cid, 'a gente', len(g)))
        ruim += c.ruim
    diz(f'VI1 a ponte abre na chegada, a cidade na virada, em {len(SEM)} de 2 sementes', not ruim, ruim[:3] or f'{n} pessoas nasceram nas cidades')
    E, pid = mundo(); r = 'r_mares'; chega(E, pid, VI.borda(E, r)); chega(E, pid, 'barra'); dia(E); e = 'estrada_barra_foz_da_penha'
    x = []
    for b in range(6): E['relogio']['bloco'] = b; x.append(VI._recusa(E, pid, e, 'foz_da_penha') is None)
    diz('VI1 a Barra só passa na maré baixa', x == [b in TV.MARE_BAIXA for b in range(6)], x)
    E['relogio']['bloco'] = 1; descansa(E, pid); t = q(viagem.ir, E, pid, 'Foz da Penha'); diz('VI1 a viagem de verdade sai para a cidade', not str(t).startswith('SAIU'), str(t)[:120])


def vi2():
    E, pid = mundo(); da(E, pid, 500); c = Conta(E); mx = [0, 0]; antes = {}; ruim = []
    for volta in range(2):
        for r in R.IDS:
            chega(E, pid, VI.borda(E, r)); chega(E, pid, R.ponte(r)); dia(E, 2); cid = TR.PRIMEIRA[r]
            E['relogio']['bloco'] = 1
            if not VI._acesa(E, cid): VI._recusa(E, pid, 'x', cid)
            chega(E, pid, cid); c((volta, cid))
            mx = [max(mx[0], len(VI.acesas(E, 'ponte'))), max(mx[1], len(VI.acesas(E, 'cidade')))]
            for k in E['lugares']:
                if VI._tipo_de(k) and not VI._acesa(E, k) and E['lugares'][k].get('produz'): ruim.append((k, 'dorme e produz'))
    for k in VI.acesas(E, 'cidade') + VI.acesas(E, 'ponte'):      # o ato de dormir e o de acordar, um depois do outro (a chegada cobra o dízimo e a saída: não entra aqui)
        l = E['lugares'][k]; a = h([l['pop'], l['produz'], l['estoque'], VI._aqui(E, k)]); g = E['gente'][pid]['lugar']; E['gente'][pid]['lugar'] = 'castro_branco'; VI.dorme(E, k); no_meio = E['lugares'][k]['pop']; VI._volta(E, k); l = E['lugares'][k]; E['gente'][pid]['lugar'] = g; c(k)
        if no_meio or h([l['pop'], l['produz'], l['estoque'], VI._aqui(E, k)]) != a: ruim.append((k, no_meio))
    diz('VI2 nunca mais de duas pontes e duas cidades', mx == [2, 2], mx); diz('VI2 quem dorme volta igual', not ruim and not c.ruim, (ruim + c.ruim)[:3])
    longe = max((k for k, l in E['lugares'].items() if l.get('tipo') == 'vila' and not l.get('fora')), key=lambda k: min(__import__('regiao').saltos(E, k, False).get(x, 99) for x in VI.acesas(E, 'cidade')))
    chega(E, pid, longe); dia(E, 70); perto = [k for k in VI.acesas(E, 'ponte') + VI.acesas(E, 'cidade') if __import__('regiao').saltos(E, longe, False).get(k, 99) > TV.DORME['longe']]
    ab = [e for e, l in E['lugares'].items() if l.get('fora') and l.get('ponta') and not l.get('fechada') and any(VI._tipo_de(k) and not VI._acesa(E, k) for k in l['ponta']) and longe not in l['ponta']]
    diz('VI2 56 dias longe: dormem, e a estrada fecha por ora', not perto and not ab, (perto, ab)); c(); diz('VI2 a prata fecha, dormindo', not c.ruim, c.ruim[:2])
    fora0 = {r: R.cofre(E, r) for r in R.IDS}; diz('VI2 dormindo tudo, o cofre tem de volta o que era dele', all(v > 1500 for v in fora0.values()), fora0)

    # a matéria própria: com a lista da área 1, se ela está aqui; sem ela, com uma de mentira, só para o repor correr
    import types
    era = sys.modules.get('tabelas_materiais')      # a conta da loja, com uma Incomum e uma Rara de mentira: as duas de verdade deste reino são Épica e Única, que só se trocam
    x = types.ModuleType('tabelas_materiais'); x.MATERIAL = {'flor-da-geada': dict(cat=1), 'cobre-irmão': dict(cat=2)}; sys.modules['tabelas_materiais'] = x
    try:
        E, pid = mundo(); chega(E, pid, VI.borda(E, 'r_orvalia')); chega(E, pid, 'portela'); dia(E); l = lambda: {k: E['lugares']['vau_do_eco']['estoque'].get(R.chave_bem(k), 0) for k in TV.PROPRIA['r_orvalia']}; a = l(); VI._repoe(E, 'vau_do_eco'); b = l(); estado.aplica(E, 'mestre', [['estoque', 'vau_do_eco', R.chave_bem('flor-da-geada'), 'soma', -2]], texto='x'); VI._repoe(E, 'vau_do_eco')
        diz('VI2 a loja repõe até 3 da Incomum e 1 da Rara, e não junta', a == b == l() == {'flor-da-geada': 3, 'cobre-irmão': 1}, l())
    finally:
        sys.modules.pop('tabelas_materiais', None); era and sys.modules.update(tabelas_materiais=era)


def _na_portela(s=5):
    E, pid = mundo(s); da(E, pid, 800); chega(E, pid, VI.borda(E, 'r_orvalia')); chega(E, pid, 'portela'); dia(E); return E, pid
def vi3():
    E, pid = _na_portela(); i = peca(E, pid, 'arma', 1, segunda='silêncio'); c = Conta(E); t = cmd(E, 'passa'); ch = VI.chance_esconder(E, pid, 'portela', 1, [i])
    diz('VI3 o preço e a chance na tela, antes', f'{ch} em 100' in t and 'fica guardado' in t, t.replace('\n', ' ')[:170])
    import teste
    n = sum(teste.rola_cem(E, 'x', ch / 100, quem=pid)['passou'] for _ in range(4000)) / 40; diz('VI3 a chance dita é a rolada', abs(n - ch) <= 3, f'{ch} dito, {n:.1f} rolado')
    t = cmd(E, 'passa', 'mostra'); com = E['itens']['itens'][i]['dono']; c('mostra'); t2 = chega(E, pid, VI.borda(E, 'r_orvalia')); c('volta')
    diz('VI3 mostrar guarda, e a saída devolve', com != pid and E['itens']['itens'][i]['dono'] == pid and 'Devolveram' in t2 and not m(E, 'retido'), t2[-90:])
    r = []
    for k in range(24):                                      # esconder: passa ou é pego; nada fica no meio
        E, pid = _na_portela() if k == 0 else (clona(E1[0]), E1[1])
        if k == 0: peca(E, pid, 'arma', 1, segunda='silêncio'); E1 = (clona(E), pid)
        c = Conta(E); t = cmd(E, 'passa', 'esconde'); c(); r.append(('Ninguém viu' in t, 'Acharam' in t, bool(c.ruim)))
    diz('VI3 esconder: ou passa, ou acham, e a prata fecha', all(a != b and not x for a, b, x in r) and 2 < sum(a for a, _, _ in r) < 20, sum(a for a, _, _ in r))
    E, pid = E1; E = clona(E); v = peca(E, pid, 'arma', 2, segunda='vazio'); diz('VI3 a corda não se paga em lugar nenhum', cmd(E, 'passa', 'paga').startswith('SAIU'), cmd(E, 'passa', 'paga')[:90])
    E, pid = mundo(); da(E, pid, 900); chega(E, pid, VI.borda(E, 'r_mares')); chega(E, pid, 'barra'); peca(E, pid, 'arma', 1, segunda='silêncio'); c = Conta(E); a = E['gente'][pid]['moedas']; t = cmd(E, 'passa'); u = cmd(E, 'passa', 'paga'); c(); k = VI._manda(E, 'barra')
    diz('VI3 na Barra paga-se, e quem recebeu lembra', E['gente'][pid]['moedas'] < a and not c.ruim and any('não ver' in str(x.get('o_que')) for x in E['gente'][k].get('memoria') or []), u[:110])


def vi4():
    E, pid = mundo(); da(E, pid, 900); r = 'r_quitania'; chega(E, pid, VI.borda(E, r)); chega(E, pid, 'fiado'); a = cmd(E, 'jura', 'quitania'); no = dict(n1=dict(de='casa_mae', valor=150, juro=.1, vence=9999, penhor=None, tipo='x'))
    poe(E, pid, 'nos', no); b = cmd(E, 'jura', 'quitania'); c = Conta(E); dia(E, 65); d = cmd(E, 'jura', 'quitania', 'prata'); c(); ok1 = 'SAIU' in a and VI.cidadao(E, pid, r) and d.startswith('Dever pago') and not c.ruim
    diz('VI4 Quitânia: deve 100, é; paga o dever em prata', ok1, d); E2 = clona(E); dia(E, 215); diz('VI4 dois deveres faltados: deixa de ser', not VI.cidadao(E, pid, r)); poe(E2, pid, 'nos', None); dia(E2); diz('VI4 quitou-se: deixa de ser de Quitânia', not VI.cidadao(E2, pid, r))
    # os dois juramentos
    E, pid = mundo(); poe(E, pid, 'nos', no); poe(E, pid, 'cidadania', {r: dict(desde=0, como='x', deve=None, faltas=0)}); par = R.estado_par; R.estado_par = lambda E, a, b: 'fecho' if {a, b} == {'r_hoje', r} else 'trato'
    try: dia(E); x = m(E, 'escolhe'); dia(E, 16); diz('VI4 os dois juramentos: 14 dias, e quem não escolhe perde os dois', bool(x) and not VI.cidadao(E, pid, r) and not VI.cidadao(E, pid, 'r_hoje') and not m(E, 'escolhe'), m(E, 'cidadania'))
    finally: R.estado_par = par
    # detido
    E, pid = mundo(); lid = E['gente'][pid]['lugar']; estado.aplica(E, 'reino', VI.procura(E, pid, 'r_hoje', 2, 'rendido') + VI.prende(E, pid, 'r_hoje', 2, 'rendido'), texto='x'); viz = __import__('regiao').estradas(E, lid)[0][1]; t = q(viagem.ir, E, pid, E['lugares'][viz]['nome']); da(E, pid, 0)
    d0 = E['relogio']['dia']; dt = VI.detido_diz(E, pid); fora_ = cmd(E, 'solta', 'foge'); q(__import__('tramas').comando, E, ['cela', 'cumpre']); n = E['relogio']['dia'] - d0      # a cela dos graus 2 e 3 é da área 15: a pena se cumpre por `tramas.py cela cumpre`
    diz('VI4 o detido não parte, e sai limpo no dia da pena', 'na cela' in str(t) and '`tramas.py cela`' in dt and 'reinos.py solta' not in dt and str(fora_).startswith('SAIU') and not VI._guardado(E, pid) and n == __import__('tabelas_quedas').CELA_DIAS[2] and VI.grau(E, pid, 'r_hoje') == 0, (n, dt, str(t)[:80]))
    E, pid = mundo(); estado.aplica(E, 'reino', VI.prende(E, pid, 'r_hoje', 1, 'x'), texto='x'); t = q(viagem.ir, E, pid, E['lugares'][viz]['nome']); n = 0; dt = VI.detido_diz(E, pid)
    while VI._detido(E, pid) and n < 40: dia(E); n += 1
    diz('VI4 o grau 1 fica nesta parte: não parte, a linha aponta `reinos.py solta`, e sai no dia', 'detido' in str(t) and '`reinos.py solta`' in dt and n == 3, (n, dt, str(t)[:80]))
    E, pid = mundo(); estado.aplica(E, 'reino', VI.prende(E, pid, 'r_hoje', 1, 'x'), texto='x'); f = [0, 0]; E0 = clona(E); cd, mais = VI.fuga_conta(E, pid); dito = f'contra {cd}' in cmd(E, 'solta', 'foge')
    for _ in range(300): estado.aplica(E, 'reino', [VI._poe(pid, 'detido', m(E0, 'detido'))], texto='x'); cmd(E, 'solta', 'foge', 'ja'); f[0 if not VI._detido(E, pid) else 1] += 1
    diz('VI4 a fuga: a dureza dita antes, e nem certa nem impossível', dito and 5 <= f[0] / 3 <= 70, f'{f[0] / 3:.0f} em 100 contra {cd}')
    # procurado: a multa da visita, o ano limpo
    E, pid = mundo(); da(E, pid, 100); estado.aplica(E, 'reino', VI.procura(E, pid, 'r_orvalia', 2, 'x'), texto='x'); chega(E, pid, VI.borda(E, 'r_orvalia')); a = E['gente'][pid]['moedas']; c = Conta(E); chega(E, pid, 'portela'); b = E['gente'][pid]['moedas']; chega(E, pid, 'portela'); z = E['gente'][pid]['moedas']; c()
    dia(E, 2); t = VI._recusa(E, pid, 'x', 'vau_do_eco'); diz('VI4 procurado: 30 por visita, e o cartaz não passa às claras', a - b == 30 and z == b and 'cartaz' in str(t) and not c.ruim, str(t)[:90]); chega(E, pid, VI.borda(E, 'r_orvalia')); dia(E, 364); g1 = VI.grau(E, pid, 'r_orvalia'); dia(E, 365); diz('VI4 um ano limpo tira um grau', (g1, VI.grau(E, pid, 'r_orvalia')) == (1, 0), g1)
    # o prêmio
    n = v = 0; tipos = set(); ruim = []
    for volta, s in enumerate((SEM * 2)[:2]):                # dois trechos de 90 luas: em duas sementes, ou na mesma, um depois do outro
        E, pid = mundo(s); da(E, pid, 5000); E['relogio']['dia'] += 0 if len(SEM) > 1 else volta * 90 * 28; estado.aplica(E, 'reino', VI.procura(E, pid, 'r_quitania', 3, 'x'), texto='x'); L = VI._cacadores(E, E['gente'][pid]['lugar'], (pid,)); c = Conta(E)
        for lua in range(90):
            E['relogio']['dia'] += 28; n += 1; ab = len(caixa.abertos(E)); VI._caca(E, pid)
            if len(caixa.abertos(E)) > ab: v += 1; k = caixa.abertos(E)[-1][0]; q(caixa.responde, E, k, 'a'); c((s, lua))
            estado.aplica(E, 'reino', [VI._poe(pid, 'cacador', None), VI._poe(pid, 'cacado', None)], texto='x')
        ruim += c.ruim
    diz('VI4 o prêmio traz alguém em 15 a 35 em 100 das luas', 15 <= 100 * v / n <= 35 and not ruim, f'{100 * v / n:.0f} em 100; {ruim[:1]}')
    E, pid = mundo(); c = Conta(E); estado.aplica(E, 'reino', VI.procura(E, pid, 'r_quitania', 3, 'x'), texto='x'); f0 = R.cofre(E, 'r_quitania')
    for _ in range(80):
        E['relogio']['dia'] += 28; VI._caca(E, pid)
        if m(E, 'cacador'): break
    for k, _x in caixa.abertos(E): q(caixa.responde, E, k, 'c')
    dia(E); diz('VI4 foi com ele: o prêmio sai do cofre, e ele fica detido e limpo', bool(VI._guardado(E, pid)) and '`tramas.py cela`' in VI.detido_diz(E, pid) and R.cofre(E, 'r_quitania') < f0 and VI.grau(E, pid, 'r_quitania') == 0, (f0, R.cofre(E, 'r_quitania'))); c(); diz('VI4 a prata do prêmio fecha', not c.ruim, c.ruim[:2])

    # o serviço que limpa, a acusação que se contesta, o fiador que paga
    E, pid = mundo(); da(E, pid, 300); k = next(x for x, p in E['gente'].items() if p.get('papel') == 'senhor' and p.get('estado') == 'vivo'); lid = E['gente'][k]['lugar']; E['gente'][pid]['lugar'] = lid; estado.aplica(E, 'reino', VI.procura(E, pid, 'r_hoje', 2, 'x'), texto='x'); L = []
    for _ in range(12):
        descansa(E, pid); L.append(cmd(E, 'jura', 'belogar', 'limpa'))
        if VI.grau(E, pid, 'r_hoje') < 2: break
        estado.aplica(E, 'tempo', [['relogio', 6 - E['relogio']['bloco']]], texto='x')
    diz('VI4 três dias de serviço baixam um grau, e o segundo espera 90 dias', VI.grau(E, pid, 'r_hoje') == 1 and len(L) == 3 and 'só do Dia' in str(cmd(E, 'jura', 'belogar', 'limpa')), (len(L), str(L[-1])[:110]))
    n = [0, 0]; ruim = []; E0 = clona(E)
    for i in range(20):
        E = clona(E0); descansa(E, pid); estado.aplica(E, 'reino', VI.acusa(E, pid, 'r_hoje', 2, 'x'), texto='x'); c = Conta(E); a = cmd(E, 'jura', 'belogar', 'contesta'); g0 = VI.grau(E, pid, 'r_hoje'); b = cmd(E, 'jura', 'belogar', 'contesta'); g = VI.grau(E, pid, 'r_hoje'); c()
        if m(E, 'acusado') or c.ruim or 'Para rolar' not in str(a) or g0 != 1 or g not in (1, 2): ruim.append((str(a)[:80], str(b)[-120:], g, c.ruim))
        n[g == 2] += 1
    diz('VI4 a acusação se contesta na fala: a conta antes, o dado depois, e fica resolvida', not ruim and sum(n) == 20, (n, ruim[:1]))
    E, pid = mundo(); lid = E['gente'][pid]['lugar']; k = VI._aqui(E, lid)[0]; estado.aplica(E, 'reino', VI.prende(E, pid, 'r_hoje', 1, 'x'), texto='x'); a = cmd(E, 'solta', f'fiador={k}'); import gente
    for _ in range(3): estado.aplica(E, 'mestre', gente.lembra(E, k, pid, f'ajuda {_}', 3), texto='x')
    b = cmd(E, 'solta', f'fiador={k}'); v0 = gente.opiniao(E, k, pid)[0]; estado.aplica(E, 'reino', VI.cobra_fiador(E, pid, 'r_hoje'), texto='x'); diz('VI4 o fiador: precisa conhecê-lo, solta, e paga pelo erro novo', str(a).startswith('SAIU') and 'responde por ele' in str(b) and not VI._detido(E, pid) and gente.opiniao(E, k, pid)[0] < v0 and not m(E, 'fiador'), (str(a)[:90], str(b)[:60]))
    # o duelo com quem veio buscar: venceu, ele vai embora; perdeu, vai com ele
    r = []
    for res in ('venceu', 'perdeu'):
        E, pid = mundo(); E['relogio']['dia'] += 1; estado.aplica(E, 'reino', VI.procura(E, pid, 'r_quitania', 3, 'x'), texto='x')
        for _ in range(80):
            E['relogio']['dia'] += 28; VI._caca(E, pid)
            if m(E, 'cacador'): break
        for i, _x in caixa.abertos(E): q(caixa.responde, E, i, 'b')
        mk = bool(m(E, 'duelo_marcado')); estado.aplica(E, 'reino', [VI._poe(pid, 'duelo_marcado', None), VI._poe(pid, 'duelo', dict(m(E, 'duelo') or {}, conta={res: 1}))], texto='x'); dia(E); r.append((mk, bool(VI._guardado(E, pid)), VI.grau(E, pid, 'r_quitania')))
    diz('VI4 o duelo decide: venceu, segue procurado e solto; perdeu, vai preso e limpo', r == [(True, False, 3), (True, True, 0)], r)


def _senhor(E, pid, qual):
    k = next(x for x, p in E['gente'].items() if p.get('papel') == 'senhor' and p.get('estado') == 'vivo'); lid = E['gente'][k]['lugar']; casa = E['gente'][k].get('casa'); estado.aplica(E, 'reino', VI.da_terra(E, pid, lid, casa, 'armou os homens da casa'), texto='x'); t = cmd(E, 'terra', qual, lid); chega(E, pid, lid); return lid, casa, t
def vi5():
    tr = {}
    for qual in TV.TENENCIA:
        E, pid = mundo(); peca(E, pid, 'ferramenta', 1, oficio='forja', forma='picareta'); lid, casa, t = _senhor(E, pid, qual); c = Conta(E); a = dict(E['lugares'][lid]['estoque']); mo = E['gente'][pid]['moedas']; dia(E, 28); b = E['lugares'][lid]['estoque']; g = m(E, 'senhorio')['guarda']
        sai = {k: a[k] - b.get(k, 0) for k in a if abs(a[k] - b.get(k, 0)) > 1e-9}; tr[qual] = (sai, g, E['gente'][pid]['moedas'] - mo); c()
        if c.ruim: tr[qual] += tuple(c.ruim)
    ok = all(len(x) == 3 for x in tr.values()) and tr['courela'][0].get('comida') == tr['courela'][1].get('comida', -1) and sum(tr['pedreira'][1].values()) == sum(tr['pedreira'][0].values()) > 0 and tr['portagem'][0].get('prata') == tr['portagem'][2] > 0
    diz('VI5 a terra tira do lugar o que dá', ok, tr)
    E, pid = mundo(); lid, casa, _ = _senhor(E, pid, 'courela'); estado.aplica(E, 'mestre', [['estoque', lid, 'comida', 'soma', 5 - E['lugares'][lid]['estoque']['comida']]], texto='a fome da prova'); dia(E, 8); x = E['lugares'][lid]['estoque']['comida']; g = m(E, 'senhorio'); cu = any('fome' in str(y) for k in VI._aqui(E, lid) for y in E['gente'][k].get('memoria') or []); cmd(E, 'terra', 'cobra'); dia(E, 7)
    diz('VI5 a fome para a courela, põe a culpa, e quem manda cobrar cobra', x == 5 and cu and E['lugares'][lid]['estoque']['comida'] < 5, (x, g.get('culpa')))
    # o selo cai e o resgate
    co = R.coroa; R.coroa = lambda E: ('una', ['c_outra'])
    try:
        E, pid = mundo(); lid, casa, _ = _senhor(E, pid, 'courela'); dia(E, 2); E2 = clona(E); caiu = m(E, 'senhorio').get('caiu'); dia(E, 26); vivo = bool(m(E, 'senhorio')); dia(E, 3); estado.aplica(E2, 'reino', VI.resgata_terra(E2, pid, 'c_outra'), texto='x'); dia(E2, 40)
        diz('VI5 o selo caído se perde em 28 dias, e o resgate salva', caiu and vivo and not m(E, 'senhorio') and bool(m(E2, 'senhorio')), (caiu, vivo, E['relogio']['dia']))
    finally: R.coroa = co
    E, pid = mundo(); lid, casa, _ = _senhor(E, pid, 'courela'); dia(E, 95); f = m(E, 'senhorio')['faltas']; dia(E, 91); diz('VI5 duas faltas, e a terra volta', f == 1 and not m(E, 'senhorio'))
    E, pid = mundo(); da(E, pid, 500); lid, casa, _ = _senhor(E, pid, 'courela'); dia(E, 65); i = peca(E, pid, 'arma', 1, feito_por=pid); g = E['lugares'][lid]['guarda']; t = cmd(E, 'terra', 'homem', i); diz('VI5 o homem armado por ele conta, e a guarda sobe', E['lugares'][lid]['guarda'] == g + 1 and E['itens']['itens'][i]['dono'] != pid and m(E, 'senhorio')['deve'] > E['relogio']['dia'] + 60, t[:90])
    ok = []; 
    for letra in 'abc':
        E2 = clona(E); L = [x for x in caixa.abertos(E2) if 'julgue' in x[1]['pede']]; k, x = L[-1]; c = Conta(E2); antes = {p: len(E2['gente'][p].get('memoria') or []) for p in E2['gente']}; q(caixa.responde, E2, k, letra); c(); pes = sorted(z.get('peso') for p in antes for z in (E2['gente'][p].get('memoria') or [])[antes[p]:]); ok.append((pes, bool(c.ruim)))
    diz('VI5 a causa: −3 e +2, ou a do bolso', ok[0][0] == ok[1][0] == [-3, 2] and ok[2][0] == [1, 1] and not any(b for _, b in ok), ok)
    E, pid = mundo(); lid, casa, _ = _senhor(E, pid, 'courela'); poe(E, pid, 'senhorio', None); n = len([1 for k in E['gente'] for y in E['gente'][k].get('memoria') or [] if 'causa' in str(y)]); dia(E, 60); diz('VI5 o senhor do mundo também julga', len([1 for k in E['gente'] for y in E['gente'][k].get('memoria') or [] if 'causa' in str(y)]) > n)

    # as duas outras portas da terra: a dívida do lugar, e as armas na mão da casa
    E, pid = mundo(); da(E, pid, 3000); k = next(x for x, p in E['gente'].items() if p.get('papel') == 'senhor' and p.get('estado') == 'vivo' and p.get('casa')); lid = E['gente'][k]['lugar']; casa = E['gente'][k]['casa']; chega(E, pid, lid)
    estado.aplica(E, 'mestre', [['mundo', 'oculto', 'reinos/empenho', 'poe', {lid: dict(n=300, de='casa_mae', desde=1, vence=85)}]], texto='o empenho da prova'); c = Conta(E); f0 = R.cofre(E, 'r_quitania'); a = cmd(E, 'terra'); b = cmd(E, 'terra', 'compra'); c(); e = cmd(E, 'terra', 'courela'); diz('VI5 comprar a dívida do lugar dá terra, e a prata vai a Quitânia', '300 de prata' in a and R.cofre(E, 'r_quitania') == f0 + 300 and bool(m(E, 'senhorio')) and not c.ruim, b[:90])
    r = {}
    for n in (4, 5):                                         # quatro Épicas somam 8 (dois pontos); cinco, 10 (três: a régua de tabelas_reinos_mesa.DEGRAU)
        E, pid = mundo(); its = [peca(E, pid, 'arma', 3, feito_por=pid) for _ in range(n)]; estado.aplica(E, 'mestre', [['item', i, 'dono', 'poe', k] for i in its] + [['mundo', 'oculto', 'reinos/armas', 'poe', {'f_prova': {'def': {i: [3, 1] for i in its}, 'atq': {}}}]], texto='as armas da prova')
        dia(E, 7); r[n] = m(E, 'direito_terra'); dia(E, 28); r[n, 'vezes'] = len(R._oc(E, 'reinos/terra_dada') or [])
    diz('VI5 três pontos de arma dele na mão da casa dão terra, uma vez por guerra; dois não', not r[4] and bool(r[5]) and r[5][0]['selo'] == casa and r[5, 'vezes'] == 1, r)


def vi6():
    E, pid = _na_portela(); i = peca(E, pid, 'arma', 1, segunda='silêncio'); cmd(E, 'passa', 'mostra'); 
    k = next(x for x, p in E['gente'].items() if p.get('papel') == 'senhor'); poe(E, pid, 'senhorio', dict(lid=E['gente'][k]['lugar'], qual='courela', selo=None, desde=0, deve=400, faltas=0, guarda={}, juizo=0, como='x')); estado.aplica(E, 'reino', VI.procura(E, pid, 'r_quitania', 3, 'x'), texto='x')
    estado.grava(E); F = estado.carrega(); a, b = (json.loads(json.dumps(x['gente'][pid]['marca'], default=str)) for x in (E, F)); diz('VI6 grava e carrega: os papéis iguais', a == b and all(x in b for x in ('senhorio', 'retido', 'procurado')))
    her = next(x for x, p in F['gente'].items() if x != pid and p.get('estado') == 'vivo' and p.get('papel') == 'aprendiz'); ef = G.junta('heranca', F, pid, her); estado.aplica(F, 'mestre', [y for y in ef if isinstance(y, list)], texto='a herança da prova')
    diz('VI6 a terra e o guardado passam ao herdeiro', bool(VI._m(F, her, 'senhorio')) and bool(VI._m(F, her, 'retido')))


def vi7():
    E, pid = mundo(); T_ = [cmd(E), cmd(E, 'jura'), cmd(E, 'terra'), cmd(E, 'passa'), cmd(E, 'solta'), cmd(E, 'jura', 'orvalia'), '\n'.join(VI.voce(E) + VI.mesa(E) + VI.retomar(E))]; nomes = [TR.FORA[r]['nome'] for r in R.IDS] + [c['nome'] for c in TR.CIDADES.values()] + [p['nome'][2:] for p in TV.PONTES.values()]
    v = [n for n in nomes for t in T_ if n in str(t)]; diz('VI7 com o caderno vazio, nenhum nome de fora', not v, v[:4])
    E, pid = _na_portela(); da(E, pid, 100); T_ = [chega(E, pid, 'portela'), cmd(E), cmd(E, 'ver', 'orvalia'), cmd(E, 'passa'), '\n'.join(VI.voce(E))] + [y for x in TV.PONTES.values() for y in (x['chega'], x['passa'], *(g[6] for g in x['gente']))]
    S = [x for s in TS.REINOS['SEGREDO_PONTE'].values() for x in [s['t'], *s['p'], s['se']]]; v = [x[:20] for x in S for t in T_ if x in str(t)]; diz('VI7 nenhum segredo de ponte na tela do jogador', not v and len(S) >= 12, len(v))
    diz('VI7 a mesa cabe', len('\n'.join(VI.mesa(E)).encode()) <= 200)


def vi8():
    A, _ = mundo(entra=False); B = clona(A); v = VI.virada
    for E, f in ((A, v), (B, lambda E: None)):
        VI.virada = f
        for _ in range(6): estado.aplica(E, 'tempo', [['relogio', M.BLOCOS_DIA]], texto='um dia'); q(ato._mundo_vira, E)
    VI.virada = v; diz('VI8 sem o marco, igual byte a byte', h({k: A[k] for k in ('gente', 'lugares', 'mundo', 'itens')}) == h({k: B[k] for k in ('gente', 'lugares', 'mundo', 'itens')}))
    E, pid = mundo(); cap = G.passa('capital', None, E); n = len([1 for l in G.passa('mapa.lugares', E['lugares'], E).values() if l.get('tipo') == 'estrada']); chega(E, pid, VI.borda(E, 'r_orvalia')); chega(E, pid, 'portela'); dia(E)
    L = G.passa('mapa.lugares', E['lugares'], E); diz('VI8 as terras de fora não entram no mapa nem no Pé de Estrada', len([1 for l in L.values() if l.get('tipo') == 'estrada']) == n and 'portela' not in L and G.passa('capital', None, E) == cap, len(E['lugares']) - len(L))


def vi9():
    E, pid = mundo(); da(E, pid, 2000); chega(E, pid, VI.borda(E, 'r_orvalia')); chega(E, pid, 'portela'); dia(E, 2); VI.abre_ponte(E, 'r_grundar'); VI.acorda(E, 'porta_da_neve'); _senhor(E, pid, 'courela'); acesos = VI.acesas(E, 'ponte') + VI.acesas(E, 'cidade'); chega(E, pid, 'vau_do_eco')
    estado.aplica(E, 'reino', VI.procura(E, pid, 'r_quitania', 3, 'x'), texto='x'); c = Conta(E); mn = {r: R.cofre(E, r) for r in R.IDS}; T_ = B_ = Q_ = 0; ap = estado.aplica; dono = [None]; D = 728; n4 = []
    def conta(E, tipo, ef=(), *a, **k):
        nonlocal B_, Q_
        n0 = len(E['_novos']); r = ap(E, tipo, ef, *a, **k)
        for ev in E['_novos'][n0:]:                          # a linha que vai para o eventos.jsonl, byte a byte (estado.grava)
            t = len(json.dumps(ev, ensure_ascii=False).encode()) + 1
            if dono[0] == 'vida': B_ += t
            elif d < 28 and (k.get('onde') in acesos or a and a[0] in acesos or any(x[0] == 'estoque' and x[1] in acesos for x in ev.get('ef') or ev.get('efeitos') or [])): Q_ += t      # o mercado mede-se em 28 dias inteiros SEGUIDOS (só os múltiplos de 14 pesavam a semana sete vezes)
        return r
    vv = VI.virada
    def vida(E):
        nonlocal T_
        t = time.time(); dono[0] = 'vida'
        try: return vv(E)
        finally: dono[0] = None; T_ += time.time() - t
    VI.virada = vida; estado.aplica = conta; inteiros = 0; dorme = VI.dorme; VI.dorme = lambda *a, **k: []      # as quatro ficam acesas os dois anos: o teto cheio é o pior dia
    try:
        for d in range(D):
            descansa(E, pid); ap(E, 'tempo', [['relogio', M.BLOCOS_DIA]], texto='um dia')
            if d < 28 or d % 28 == 0: q(ato._mundo_vira, E); inteiros += d < 28
            else: q(noticias.virada, E); q(R.virada, E)
            if d % 14 in (0, 1): c(d)
            for r in R.IDS: mn[r] = min(mn[r], R.cofre(E, r))
            n4.append(len(VI.acesas(E, 'ponte')) + len(VI.acesas(E, 'cidade')))
    finally: VI.virada = vv; estado.aplica = ap; VI.dorme = dorme
    diz('VI9 dois anos: a prata total é a mesma', not c.ruim, c.ruim[:3] or f'{c.p:.0f}'); diz('VI9 nenhum cofre seca', min(mn.values()) > 0, {r: (round(mn[r]), round(R.cofre(E, r))) for r in R.IDS})
    diz('VI9 a vida até 0,03 s por dia; com o mercado das quatro, até 8 KB', T_ / D <= .03 and B_ / D + Q_ / inteiros <= 8000 and min(n4) == 4, f'{1000 * T_ / D:.1f} ms; {B_ / D:.0f} bytes da vida e {Q_ / inteiros:.0f} do mercado por dia; acesas {min(n4)} a {max(n4)}')


LONGAS = ('VI1', 'VI4', 'VI9')      # as duas sementes, e os dois anos
if __name__ == '__main__':
    pede = [x.upper() for x in sys.argv[1:]]; pede = list(LONGAS) if pede == ['LONGAS'] else pede; t = time.time(); SEM = SEM if pede else SEM[:1]
    for n, f in (('VI1', vi1), ('VI2', vi2), ('VI3', vi3), ('VI4', vi4), ('VI5', vi5), ('VI6', vi6), ('VI7', vi7), ('VI8', vi8), ('VI9', vi9)):
        if (n in pede or 'TUDO' in pede) if pede else n != 'VI9':
            t1 = time.time()
            try: f()
            except (Exception, SystemExit) as e: import traceback; diz(f'{n} parou', False, ''.join(traceback.format_exception(e)[-3:])[-600:])
            print(f'       ({n}: {time.time() - t1:.1f} s)', flush=True)
    print(f"{sum(RES.values())} de {len(RES)} certas em {time.time() - t:.0f} s" + ('' if all(RES.values()) else ' · FALHARAM: ' + '; '.join(k for k, v in RES.items() if not v))); sys.exit(0 if all(RES.values()) else 1)
