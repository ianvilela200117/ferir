#!/usr/bin/env python3
"""provas_reinos_leis.py — A ETAPA DA VARIEDADE: A PROVA DAS LEIS DOS REINOS (reinos_leis.py; o desenho: 12_reinos.md, §6 a §9 e §22).      (variedade)

As metas, escritas ANTES de rodar:
  LE1 AS TABELAS: toda lei tem crime, pena e saída; toda escolha tem defeito, resposta e quem mais quer; `confere()` sem queixa.
  LE2 A CORDA: em 1000 entradas com vazio na carga, nenhuma pena antes do aviso; as três saídas sempre na mesa; quem cala foge, e ninguém é enforcado.
  LE3 A PORTA: num ano, barra exatamente 91 dias, nos dois sentidos; a portinhola só nos múltiplos de 14.
  LE4 A LEI DA VEZ: em 200 mundos, nunca a mesma duas vezes seguidas, as seis em 2 anos, e a Mesa que vota manda na maré seguinte.
  LE5 AS LETRAS: em 5000, volta de 40 a 160 dias; "quem o odeia" de 12 a 18 em 100; nenhuma para morto nem para o próprio.
  LE6 OS PREGOS: em 1000 anos com 20 na rua, nunca se cobra o que não está na rua, nunca duas cobranças juntas, e a soma só desce pelo que se pagou.
  LE7 O TOQUE: a chance dita é a rolada, a ±3 pontos em 2000 por linha.
  LE8 AS MOEDAS: nenhum giro no mesmo dia (comprar moeda, comprar bem, vender, trocar, prensar, papel dentro e fora) dá lucro.
  LE9 A PRATA: dois anos com nó, prego, letra, tom, claro e papel: `prata_total` igual, nenhum cofre cai a menos da metade, `valida` limpo; a virada das leis até 0,01 s por dia.
  LE10 A HERANÇA: o herdeiro recebe a mesma soma de nós, claros, papéis, pregos e furadas, e as letras passam a ser dele.
  LE11 A LUTA: as leis não mexem em golpe nenhum: `luta.duelos(..., var=True)` igual, luta por luta, com e sem este módulo; e o que se quebrou nela vira lei quebrada.
  LE12 SEM O MARCO, nada: os pontos calam, e os dias andam iguais.
  LE13 A FEIRA: o caixote vale, em média, menos do que custa; olhar não muda o volume.
  LE14 AS VIAS: selo, balcão de Grundar, nó e calote (os cinco penhores), letra (honra, recompra, prazo, recusa), dízimo, cura, guia e caução, rol, sino, barco, refúgio.
  LE15 A TELA: o "?" de quem não sabe; nenhum segredo; a linha da mesa até 120 bytes.

Nada é gravado no save: mundo gerado, em memória, com a pasta trocada por uma temporária.
Uso: python3 provas_reinos_leis.py [LE1 LE5 ...]      (sem nome nenhum, só as curtas; `longas`: as que esperam provas_reinos_longas.py; `tudo`: todas)"""
import contextlib, copy, hashlib, io, json, math, os, pickle, random, secrets, sys, tempfile, time
RAIZ = os.path.dirname(os.path.abspath(__file__)); sys.dont_write_bytecode = True; sys.path.insert(0, RAIZ); os.chdir(RAIZ)
_TMP = tempfile.TemporaryDirectory(prefix='provas_reinos_leis_'); os.environ['MOTOR10_MUNDO'] = _TMP.name
_R = random.Random(733); secrets.randbelow = lambda n: _R.randrange(n); secrets.choice = lambda x: _R.choice(x)      # o dado do mundo, repetível só aqui

import estado, gera, cria, peso, itens, noticias, caixa, mercado, luta, ganchos as G, etapa_variedade as V, tabelas as T, tabelas_mundo as M, tabelas_segredo as TS
import reinos as R, reinos_leis as L, reinos_vida as VI, tabelas_reinos as TR, tabelas_reinos_leis as TL
G.carrega(); estado.grava = lambda E: None                  # nada vai ao disco, nem o aviso do marco
ORV, QUI, GRU, MAR = R.IDS; RES = {}
def clona(x): return pickle.loads(pickle.dumps(x, 5))      # a cópia de um mundo, três vezes mais depressa que copy.deepcopy, e igual
def diz(nome, ok, mais=''): RES[nome] = bool(ok); print(('ok     ' if ok else 'FALHA  ') + nome + (f'   {mais}' if mais != '' else ''), flush=True)
def q(fn, *a, **k):
    with contextlib.redirect_stdout(io.StringIO()):
        try: return fn(*a, **k)
        except SystemExit as e: return 'SAIU ' + str(e)
def h(x): return hashlib.sha1(json.dumps(x, sort_keys=True, ensure_ascii=False, default=str).encode()).hexdigest()
def m(E, k=None): x = E['gente'][estado.eu(E)]['marca']; return x.get(k) if k else x

_E0 = {}
def mundo(s=5, fora=True, forja=4):
    """o mundo com personagem ferreiro e a etapa ligada; `fora`: as quatro pontes e as cidades da prova acesas"""
    if (s, fora) not in _E0:
        E = gera.mundo(s)[0]; q(cria.nasce, E, 'humano', 2, 'fio', 'Prova'); q(peso.entrada, E); pid = estado.eu(E); V.entra(E, frentes=('reinos',))
        estado.aplica(E, 'mestre', [['pessoa', pid, 'moedas', 'soma', 2000], ['pessoa', pid, 'carga.metal:0', 'soma', 20], ['pessoa', pid, 'carga.sal', 'soma', 48]], texto='a prova'); p = E['gente'][pid]; p['maestria']['forja'] = forja; p['treino']['forja'] = 10 ** 4
        if fora:
            for r in R.IDS: q(VI.abre_ponte, E, r)
            for c in ('dois_fiadores', 'porta_da_neve', 'bigorna_velha', 'altafonte', 'foz_da_penha', 'sal_branco', 'lanterna', 'barra_grande'): q(VI.acorda, E, c)
        _E0[s, fora] = pickle.dumps(E, 5)
    E = pickle.loads(_E0[s, fora]); return E, estado.eu(E)
def ag(E, d, b=0): E['relogio']['dia'] = d; E['relogio']['bloco'] = b
def la(E, lid):
    """ele está lá; a cidade ou a ponte que dormia acorda antes (só duas de cada ficam acesas)"""
    if lid in E['lugares'] and not VI._acesa(E, lid):
        if R.cidade(lid): q(VI.acorda, E, lid)
        elif lid in [R.ponte(r) for r in R.IDS]: q(VI.abre_ponte, E, E['lugares'][lid]['reino'])
    p = E['gente'][estado.eu(E)]; p['lugar'] = lid; p['corpo'] = dict(fome=0, sono=0, cansaco=0); return p
def chega(E, lid): la(E, lid); return '\n'.join(q(G.junta, 'viagem.chega', E, estado.eu(E)) or [])
def cmd(E, *a): r = q(R.comando, E, estado.eu(E), [str(x) for x in a]); return r[0] if isinstance(r, tuple) else r
def poe(E, k, v): estado.aplica(E, 'mestre', [['pessoa', estado.eu(E), 'marca.' + k, 'poe', v]], texto='a prova')
def peca(E, tipo='arma', cat=1, dono='eu', **k):
    it = itens.item(tipo, cat, **({'familia': 'espada'} if tipo == 'arma' else {})); pid = estado.eu(E); it.update(dono=pid if dono == 'eu' else dono, feito_por=pid); it.update(k)
    estado.aplica(E, 'mestre', [['item', 'nasce', it]], texto='a peça da prova'); return max(E['itens']['itens'], key=lambda i: int(i[1:]) if i[1:].isdigit() else -1)
def bem_de(ess, base=None):
    """um bem de carga com a essência, se a área das matérias está ligada"""
    try: import tabelas_materiais as TM; return next((f'{k}:{x["cat"]}' if L._ess_bem(f'{k}:{x["cat"]}') == ess else k for k, x in TM.MATERIAL.items() if x.get('essencia') == ess), None)
    except ImportError: return None
@contextlib.contextmanager
def essencia(E, **peca_):
    """(só na prova) as essências de peças dadas: iid=ess. A área das matérias ou a das peças é quem as põe no jogo"""
    import essencias; f = essencias.da_peca; essencias.da_peca = lambda it: [(peca_[it['id']], 2, 'prova')] if it.get('id') in peca_ else f(it)
    for i in peca_: E['itens']['itens'][i]['id'] = i
    try: yield
    finally: essencias.da_peca = f
class Conta:
    def __init__(self, E): self.E = E; self.p = R.prata_total(E); self.v0 = set(); self.ruim = []      # o mundo da prova nasce são: qualquer queixa conta, também a do arranjo
    def __call__(self, onde=''):
        z = R.prata_total(self.E)
        if abs(z - self.p) > 1e-6: self.ruim.append((onde, round(z - self.p, 2))); self.p = z
        e = set(estado.valida(self.E) or []) - self.v0
        if e: self.ruim.append((onde, sorted(e)[:2])); self.v0 |= e


def le1():
    ruim = TL.confere() + [(r, k) for r, X in TL.LEI.items() for k, x in X.items() if k != 'herda' and not (x['crime'] and x['pena'] and x['saida'])] + [k for k, x in TL.CONTRA.items() if len(x) != 3 or not all(x)]
    diz('LE1 as tabelas', not ruim and set(TL.LEI) == set(R.TODOS), ruim or f'{sum(map(len, TL.LEI.values()))} leis, {len(TL.VEZ)} da vez, {len(TL.CONTRA)} escolhas com defeito, resposta e quem mais quer')


def le2():
    E, pid = mundo(); i = peca(E, 'arma', 2); b = R._borda(E, ORV) if hasattr(R, '_borda') else VI.borda(E, ORV); antes = 0; semsaida = 0; n = 1000; seg = 0; rs = random.Random(1); t0 = time.time(); est = 'estrada_x'
    with essencia(E, **{i: 'vazio'}):
        for x in range(n):
            la(E, b); E['gente'][pid]['marca'].update(avisado=None, detido=None, procurado=None, caderno={}, perguntou=None); E['mundo']['caixa'] = {}
            t = L._parte(E, pid, est, 'portela'); avis = bool(t and 'repita' in t)
            antes += not avis or bool(m(E, 'detido'))
            if rs.random() < .5: continue                   # voltou atrás, ou deixou a coisa
            seg += 1; t2 = L._parte(E, pid, est, 'portela'); la(E, 'portela'); q(L.chegou, E, pid, 'portela', ORV); ab = caixa.abertos(E)
            semsaida += bool(t2) or len(ab) != 1 or len(ab[0][1]['opcoes']) != 3 or not m(E, 'detido')
        x, c = caixa.abertos(E)[0] if caixa.abertos(E) else (None, None)
        if not x: la(E, b); q(L.crime, E, pid, 'corda', iid=i, r=ORV); x, c = caixa.abertos(E)[0]
        E1 = clona(E); ag(E1, c['prazo'] + 1); q(caixa.vence, E1, x); fug = m(E1, 'procurado')[ORV]['g'] == 3 and not m(E1, 'detido') and E1['gente'][pid]['estado'] == 'vivo'
        E2 = clona(E); q(caixa.responde, E2, x, 'a'); larg = E2['itens']['itens'][i].get('dono') is None and not m(E2, 'detido') and not (m(E2, 'procurado') or {}).get(ORV)
        E4 = clona(E); q(caixa.responde, E4, x, 'b'); sem = bool(m(E4, 'detido')) and not m(E4, 'favor_deve')      # sem tom nem curas, a letra não solta ninguém: espera-se quem responda (`regente pede`)
        E3 = clona(E); la(E3, 'altafonte'); la(E3, 'portela'); E3['mundo']['caixa'] = {}; E3['gente'][pid]['marca'].update(detido=None, procurado=None, tom=dict(g=2, com='cura', dia=E3['relogio']['dia'])); q(L.crime, E3, pid, 'corda', iid=i, r=ORV); x3 = caixa.abertos(E3)[0][0]; q(caixa.responde, E3, x3, 'b'); reg = not m(E3, 'detido') and bool(m(E3, 'favor_deve'))      # com o tom de canto, um regente vivo e ao alcance responde
    diz('LE2 a corda avisa sempre antes, e tem três saídas', not antes and not semsaida and fug and larg and reg and sem, f'{n} entradas, {seg} seguiram assim mesmo; {antes} penas sem aviso, {semsaida} sem as três; calar foge {fug}, entregar {larg}, regente {reg}; {time.time() - t0:.1f} s')


def le3():
    E, pid = mundo(); P = TL.PORTA; bar = []; abre = []
    for d in range(365, 365 + 364):
        ag(E, d); x = [bool(L.porta_barra(E, pid, *y)) for y in (('porta_da_neve', 'batente'), ('batente', 'porta_da_neve'))]
        if x[0] != x[1]: bar.append(('torto', d))
        if x[0]: bar.append(d)
        if x[0]:
            y = q(L.portinhola, E, pid, []) if E['gente'][pid]['lugar'] == 'porta_da_neve' else q(lambda: (la(E, 'porta_da_neve'), L.portinhola(E, pid, []))[1])
            if 'SAIU' not in str(y): abre.append(d)
    poe(E, 'nome_pedra', dict(desde=1, parede=9999, faltas=0)); livre = [d for d in range(365, 729) if (ag(E, d) or not L.porta_barra(E, pid, 'batente', 'porta_da_neve')) and L.porta_fechada(E)]
    dentro = L.porta_barra(E, pid, 'porta_da_neve', 'bigorna_velha')
    diz('LE3 a Porta fecha 91 dias, e a portinhola abre a cada 14', len(bar) == 91 and abre and all(d % 14 == 0 for d in abre) and livre == abre and dentro is None, f'{len(bar)} dias, {len(abre)} de portinhola; a estrada de dentro não se fecha')


def le4():
    ruim = []; E = dict(relogio=dict(dia=0), mundo=dict(oculto={}), semente=0); E0, _ = mundo(); E = {k: v for k, v in E0.items()}
    f0 = estado.sorte_fixa
    try:
        for s in range(200):
            estado.sorte_fixa = lambda E, k, s=s: random.Random(f'{s}|{k}'); W = [L._vez_de(E, n) for n in range(60)]
            if any(a == b for a, b in zip(W, W[1:])): ruim.append((s, 'seguidas'))
            if any(len(set(W[i:i + 26])) != 6 for i in range(34)): ruim.append((s, 'faltou'))
    finally: estado.sorte_fixa = f0
    E1, pid = mundo(); ag(E1, 28 * 4 + 22); duas = L.vez_proximas(E1); E1['mundo']['oculto']['reinos/vez_quer'] = [5, duas[1][0]]; votou = L.da_vez(E1, 5) == duas[1][0] and L.da_vez(E1, 6) != duas[1][0] and L.da_vez(E1, 4) != L.da_vez(E1, 5)
    preco = {k: None for k in TL.VEZ}
    for n in range(13):
        ag(E1, 28 * n + 3); k = L.da_vez(E1); preco[k] = (L.fatores(E1, 'barra', 'metal:0'), L.fatores(E1, 'barra', 'comida'), L.fatores(E1, 'fiado', 'metal:0'))
    diz('LE4 a lei da vez', not ruim and votou and preco['ferro'][0] == [1.3] and preco['luto'][1] == [.7] and not preco['ferro'][2], ruim[:3] or f'200 mundos, 60 marés; a Mesa vota entre {[k for k, _ in duas]}')


def le5():
    E, pid = mundo(); from collections import Counter
    for k, g in list(E['gente'].items())[:3]:
        if k != pid and g['estado'] == 'vivo': g.setdefault('memoria', []).append(dict(de=pid, peso=-3, dia=1, o_que='a prova'))
    morto = next(k for k, g in E['gente'].items() if k != pid and g['estado'] == 'vivo'); E['gente'][morto]['estado'] = 'morto'; vol = []; C = Counter(); mau = 0; t0 = time.time(); f = L._forma('espada')
    for n in range(5000):
        E['mundo']['oculto']['reinos/letra_n'] = n; i, ef = L._letra_nova(E, pid, 'dois_fiadores', f, 2, 1080, 648); l = ef[1][4]; vol.append(l['volta'] - l['dia']); C[l['tipo']] += 1; k = l['portador']; mau += k == pid or k is not None and E['gente'][k]['estado'] != 'vivo'
    od = 100 * C['quem_o_odeia'] / 5000
    diz('LE5 as letras', min(vol) >= 40 and max(vol) <= 160 and 12 <= od <= 18 and not mau, f'volta {min(vol)} a {max(vol)}; quem o odeia {od:.1f}%; {dict(C)}; {mau} para morto ou para ele; {time.time() - t0:.1f} s')


def le6():
    E, pid = mundo(); ruim = []; cob = foi = 0; anos = 1000; t0 = time.time(); la(E, 'batente'); p = E['gente'][pid]; ap = estado.aplica; nova_ = R.nova
    def leve(E, tipo, ef, onde=None, quem=None, texto=''):      # a virada do prego só mexe em marca do personagem: aqui a marca se escreve à mão, para caber mil anos
        for e in ef:
            if e[0] == 'pessoa' and e[2].startswith('marca.'): E['gente'][e[1]]['marca'][e[2][6:]] = e[4]
        return 1
    estado.aplica = leve; R.nova = lambda *a, **k: []
    try:
        for a in range(anos):
            p['marca']['pregos'] = dict(rua={'batente': [12, 1], 'porta_da_neve': [8, 1]}, tenho={}, chama=None, falso=False); tot = 20
            for d in range(7, 365, 7):
                E['relogio']['dia'] = d; E['relogio']['semente'] = a; x0 = p['marca']['pregos']; q(L._pregos_virada, E, pid); x = p['marca']['pregos']; n = L._na_rua(x)
                if n != tot: ruim.append((a, d, 'a soma', n, tot))
                if x['chama'] and x['chama']['n'] > x['rua'].get(x['chama']['de'], [0])[0]: ruim.append((a, d, 'cobrou o que não há'))
                if x0['chama'] and x['chama'] != x0['chama']: ruim.append((a, d, 'duas cobranças'))
                foi += QUI in x['rua'] and QUI not in x0['rua']
                if x['chama']:                              # paga na semana seguinte
                    cob += 1; c = x['chama']; rua = dict(x['rua']); rua[c['de']] = [rua[c['de']][0] - c['n'], rua[c['de']][1]]; tot -= c['n']; p['marca']['pregos'] = dict(x, rua={k: v for k, v in rua.items() if v[0] > 0}, chama=None)
            if tot < 0: ruim.append((a, 'negativo'))
    finally: estado.aplica = ap; R.nova = nova_
    E, pid = mundo(); la(E, 'batente'); a = cmd(E, 'prego', 'bate', 20); b = cmd(E, 'prego', 'bate', 1); c = Conta(E); t = cmd(E, 'compra', 'comida', 5, 'com=prego'); c('com prego'); x = m(E, 'pregos'); n = L._na_rua(x)
    ch = dict(de='batente', n=n, ate=60); poe(E, 'pregos', dict(x, chama=ch)); t2 = cmd(E, 'prego', 'paga'); c('paga'); pago = not (m(E, 'pregos')['rua'])
    poe(E, 'pregos', dict(m(E, 'pregos'), rua={'batente': [3, 1]}, chama=dict(de='batente', n=3, ate=2))); ag(E, 7); L._pregos_virada(E, pid); fal = m(E, 'pregos')['falso'] and 'falsa' in cmd(E, 'prego', 'bate', 1); la(E, 'batente'); t3 = cmd(E, 'prego', 'paga'); la(E, 'batente'); t4 = '' if not m(E, 'pregos')['falso'] else cmd(E, 'prego', 'paga'); c('falso'); limpo = not m(E, 'pregos')['falso']
    diz('LE6 os pregos', not ruim and 'SAIU' in b and 'SAIU' not in a and n > 0 and pago and fal and limpo and not c.ruim, ruim[:3] or c.ruim or f'{anos} anos: {cob / anos:.1f} cobranças por ano, {foi} montes foram a Quitânia ({100 * foi / anos:.0f} em 100); {n} pregos por 5 de comida, pagos no malho; mão falsa limpa em dobro; {time.time() - t0:.1f} s')


def le7():
    E, pid = mundo(); la(E, 'bigorna_velha'); out = []; t0 = time.time(); i = peca(E, 'arma', 1); nova_ = R.nova; R.nova = lambda *a, **k: []; ap = estado.aplica; estado.aplica = lambda *a, **k: 1; rs = random.Random(9)
    try:
        for cat in (1, 2, 3, 5):
            it = E['itens']['itens'][i]; it['cat'] = cat; E['mundo']['oculto'].pop(f'peca/{i}', None); ch = L.toque_chance(E, pid, it); ok = 0; n = 2000
            for x in range(n): E['relogio']['semente'] = cat * 10000 + x; ok += L._bate_toque(E, pid, i)[0]
            out.append((cat, ch, round(100 * ok / n, 1)))
    finally: R.nova = nova_; estado.aplica = ap
    E, pid = mundo(); la(E, 'porta_da_neve'); i = peca(E, 'arma', 1); v = cmd(E, 'toque', i, 'ver'); c = Conta(E); t = cmd(E, 'toque', i); c('toque'); t2 = cmd(E, 'toque', i); j = peca(E, 'arma', 2); E['itens']['itens'][j]['dur'][0] -= 1; t3 = cmd(E, 'toque', j)
    alvo = [[1, 76], [2, 68], [3, 60]]; diz('LE7 o Toque dito é o rolado', all(abs(a - b) <= 3 for _, a, b in out) and [[a, b] for a, b, _ in out[:3]] == alvo and 'em 100' in v and 'SAIU' not in t and 'SAIU' in t2 and 'SAIU' in t3 and not c.ruim, c.ruim or f'(categoria, dito, saiu) {out}; {time.time() - t0:.1f} s')


def le8():
    """cada giro: a prata da bolsa antes e depois, com a bolsa de um comprador qualquer; o que sobra na carga vende-se na mesma loja"""
    pior = {}; t0 = time.time()
    def bolsa(E): return E['gente'][estado.eu(E)]['moedas']
    def vende(E, b): n = E['gente'][estado.eu(E)]['carga'].get(b, 0) - base.get(b, 0); return q(mercado.vender, E, estado.eu(E), b, n) if n > 0 else None
    def giro(nome, E, *passos):
        b0 = bolsa(E); r = [f(E) for f in passos]; dv = bolsa(E) - b0
        if nome not in pior or dv > pior[nome][0]: pior[nome] = (dv, [str(x)[:60] for x in r if x])
    E0, pid = mundo(); base = dict(E0['gente'][pid]['carga'])
    for carisma in (8, 20):
        for cred in (.60, .90, 1.10):
            for bem in ('comida', 'sal', 'metal:0', 'carvão', 'pano'):
                for n in (3, 10):
                    for lid, moeda in (('portela', 'claro'), ('fiado', 'papel'), ('batente', 'prego'), ('barra', 'furada'), ('sal_branco', 'furada')):
                        E = copy.copy(E0); E = clona(E0) if (cred, moeda) in ((.60, 'papel'), (.90, 'papel'), (1.10, 'papel'), (.90, 'claro'), (.90, 'prego'), (.90, 'furada')) and bem in ('comida', 'metal:0', 'sal') else None
                        if E is None: continue
                        at = E['gente'][pid]['atributos']; at.update({k: carisma for k in at}); E['mundo'].setdefault('fora', {}).setdefault(QUI, {})['credito'] = {k: cred for k in TL.CREDITO}; la(E, lid); ag(E, 29)
                        c = max(1, math.ceil(mercado.custa(E, lid, bem, n, pid) / 9) + 1) if mercado.preco(E, lid, bem) else None
                        if not c: continue
                        if moeda == 'prego': cmd(E, 'prego', 'bate', 20); giro(f'{lid}: bem com prego, vende, resgata', E, lambda E: cmd(E, 'compra', bem, n, 'com=prego'), lambda E: vende(E, bem), lambda E: cmd(E, 'prego', 'resgata') if m(E, 'pregos')['rua'] else None); continue
                        sobra = lambda E, mo=moeda: cmd(E, 'troca', mo, {'claro': lambda: sum(x[0] for x in m(E, 'claros') or []), 'papel': lambda: sum(x[0] for x in (m(E, 'papeis') or {}).values()), 'furada': lambda: m(E, 'furadas') or 0}[mo]())
                        giro(f'{lid}: {moeda}, bem, vende, troca o resto', E, lambda E: cmd(E, 'compra', moeda, c), lambda E: cmd(E, 'compra', bem, n, f'com={moeda}'), lambda E: vende(E, bem), lambda E: sobra(E))
        E = clona(E0); la(E, 'fiado'); giro('papel comprado e trocado no dia', E, lambda E: cmd(E, 'compra', 'papel', 20), lambda E: cmd(E, 'troca', 'papel', 20))
        E = clona(E0); la(E, 'fiado'); giro('papel vendido fora', E, lambda E: cmd(E, 'compra', 'papel', 20), lambda E: la(E, 'portela') and None, lambda E: cmd(E, 'troca', 'papel', 20))
        for maré in range(6):
            E = clona(E0); la(E, 'sal_branco'); ag(E, 28 * maré + 2); at = E['gente'][pid]['atributos']; at.update({k: carisma for k in at}); giro('sal comprado, prensado, trocado', E, lambda E: q(mercado.comprar, E, pid, 'sal', 40), lambda E: cmd(E, 'prensar', 10), lambda E: cmd(E, 'troca', 'furada', 10))
            E = clona(E0); la(E, 'sal_branco'); ag(E, 28 * maré + 2); giro('furada comprada, quebrada, o sal vendido', E, lambda E: cmd(E, 'compra', 'furada', 10), lambda E: cmd(E, 'quebrar', 10), lambda E: vende(E, 'sal'))
    ruim = {k: v for k, v in pior.items() if v[0] > 0}
    diz('LE8 nenhum giro de moeda dá lucro', not ruim and len(pior) >= 9, ruim or 'o melhor de cada giro: ' + ' · '.join(f'{k} {v[0]}' for k, v in pior.items()) + f'; {time.time() - t0:.1f} s')
    if '-v' in sys.argv: print(pior)


def le9():
    E, pid = mundo(); c = Conta(E); custo = 0; pior = 0; t0 = time.time(); n = 728; mn = {r: R.cofre(E, r) for r in R.IDS}; i = peca(E, 'arma', 2); c.p = R.prata_total(E); ev = 0; c0 = dict(mn)
    E['gente'][pid]['feiticos'] = [k for k in ('cura', 'acender') if k in T.FEITICOS]
    la(E, 'dois_fiadores'); [E['mundo']['oculto'].update({f'reinos/saiu': dict(dia=1, n=7)}), [E['mundo']['fora'].setdefault(r, {}).update(sabido=['sinal']) for r in R.IDS]]
    T_ = [cmd(E, 'no', 'pede', 300, f'penhor=peca:{i}', 'assina'), cmd(E, 'no', 'pede', 100, 'penhor=palavra', 'assina'), cmd(E, 'letra', 'escreve', 'espada', 'Incomum', 'assina'), cmd(E, 'compra', 'papel', 30)]; la(E, 'batente'); T_ += [cmd(E, 'prego', 'bate', 20), cmd(E, 'compra', 'comida', 20, 'com=prego')]; la(E, 'altafonte'); E['gente'][pid]['mana'] = estado.mana_max(E['gente'][pid]); T_ += [cmd(E, 'tom', 'cura')]; la(E, 'portela'); T_ += [cmd(E, 'compra', 'claro', 20)]; c('o começo')
    rota = ['dois_fiadores', 'altafonte', 'batente', 'foz_da_penha', E['gente'][pid]['lugar'], VI.borda(E, QUI)]; notas = 0
    for d in range(n):
        estado.aplica(E, 'tempo', [['relogio', M.BLOCOS_DIA]], texto='um dia'); p = E['gente'][pid]; p['corpo'] = dict(fome=0, sono=0, cansaco=0); p['mana'] = estado.mana_max(p); p['pv'] = estado.pv_max(p)
        if d % 40 == 39: E['gente'][pid]['marca'].pop('detido', None); chega(E, rota[d // 40 % len(rota)])
        noticias.virada(E) if d % 7 == 0 else None; q(caixa.virada, E); e0 = E['relogio']['eventos']; a = time.perf_counter(); L.virada(E); a = time.perf_counter() - a; custo += a; pior = max(pior, a); ev += E['relogio']['eventos'] - e0
        notas += len(E['turno'].get('notas') or []); E['turno']['notas'] = []
        for r in R.IDS: mn[r] = min(mn[r], R.cofre(E, r))
        if d % 7 == 0: c(('dia', d))
    diz('LE9 dois anos: a prata certa, os cofres de pé, a virada barata', not c.ruim and all(mn[r] >= c0[r] / 2 for r in mn) and custo / n <= .01 and not any('SAIU' in str(x) for x in T_), c.ruim[:3] or [str(x)[:90] for x in T_ if 'SAIU' in str(x)] or f'cofre no começo {c0}, o mais baixo {mn}; {1000 * custo / n:.2f} ms por dia (o pior, {1000 * pior:.0f}); {ev} eventos e {notas} linhas em {n} dias; deve {L.deve(E, pid)}; {time.time() - t0:.1f} s')


def le10():
    E, pid = mundo(); h_ = next(k for k, g in E['gente'].items() if k != pid and g['estado'] == 'vivo' and g.get('papel') != 'criança'); d = estado.aplica
    poe(E, 'nos', dict(n1=dict(de='casa_mae', valor=100, juros=10, juro=.1, vence=90, desde=1, penhor='braco', tipo='letra'))); poe(E, 'claros', [[7, 1], [3, 2]]); poe(E, 'papeis', dict(trigal=[20, 1])); poe(E, 'furadas', 9); poe(E, 'pregos', dict(rua={'batente': [6, 1]}, tenho={pid: 2}, chama=None, falso=False))
    d(E, 'mestre', [['pessoa', h_, 'marca.nos', 'poe', dict(n1=dict(de='trigal', valor=40, juro=.1, vence=50, desde=1, penhor=None, tipo='letra'))], ['pessoa', h_, 'marca.furadas', 'poe', 1], ['mundo', 'oculto', 'letra/l1', 'poe', dict(de=pid, forma=L._forma('espada'), cat=1, q=100, tabela=180, dia=1, volta=60, portador=None, tipo='soldado', fase='corre')]], texto='a prova')
    ef = L._heranca(E, pid, h_); d(E, 'heranca', ef, texto='a prova'); x = E['gente'][h_]['marca']; ok = L.deve(E, h_) == 150 and L.deve(E, pid) == 0 and sum(n for n, _ in x['claros']) == 10 and x['papeis']['trigal'][0] == 20 and x['furadas'] == 10 and L._na_rua(x['pregos']) == 6 and x['pregos']['tenho'] == {h_: 2} and L.letras(E, h_)
    diz('LE10 o herdeiro recebe a mesma soma', ok, f"deve {L.deve(E, h_)} (110 dele + 40 seus), {sum(n for n, _ in x['claros'])} claros, {x['furadas']} furadas, {L._na_rua(x['pregos'])} pregos na rua, {len(L.letras(E, h_))} letra")


def _homem(nome, lado, **k): return dict(dict(nome=nome, nivel=8, atributos=dict(zip(('Força', 'Agilidade', 'Vigor', 'Inteligência', 'Vontade', 'Astúcia'), (14, 13, 14, 10, 11, 10))), arma=itens.item('arma', 1, familia='espada')), **k)
def le11():
    import provas_criaturas as PC, criaturas as CR
    def corre(sem):
        guarda = {k: list(v) for k, v in G._REG.items()}
        if sem: [G._REG.__setitem__(k, [x for x in v if x[1].__module__ != 'reinos_leis']) for k, v in guarda.items()]
        out = []; D0 = luta.D
        try:
            for s in range(3):
                random.seed(s); luta.D = type(D0)(random.Random(s)) if hasattr(D0, '__class__') and D0.__class__.__name__ == 'Dado' else D0
                try: luta.D.semente(s)
                except AttributeError: pass
                _R.seed(s); a = []; f0 = luta.corre
                def olha(S, *z, **y): r = f0(S, *z, **y); a.append((S['fim'], S['r'], [round(x['pv'], 3) for x in S['L']])); return r
                luta.corre = olha
                try: v = luta.duelos(lambda: [PC.homem(1, 0), PC.homem(1, 1)], lambda: CR.bando('orc', n=2), n=60, var=True)
                finally: luta.corre = f0
                out.append((v, h(a)))
        finally: G._REG.clear(); G._REG.update(guarda); luta.D = D0
        return out
    a, b = corre(False), corre(True); igual = a == b
    E, pid = mundo(); la(E, 'dois_fiadores'); al = next(k for k in L._gente(E, 'dois_fiadores', (pid,)) if L.nos_de(E, k) and L.nos_de(E, k)['valor']); S = dict(L=[dict(nome='Prova', id=pid, lado='A', estado='vivo'), dict(nome=E['gente'][al]['nome'], id=al, lado='B', estado='morto', agressor='Prova', arma={})], fim='A')
    L._na_luta(E, S, {}); li = L._linha(S, S['L'][1]); val = L.nos_de(E, al); poe(E, 'avisado', {QUI: ['sangue']}); t = L._luta_fechou(E, S); nos = L.deve(E, pid) == val['valor'] + 40 * val['filhos']
    la(E, 'altafonte'); S = dict(L=[dict(nome='Prova', id=pid, lado='A', estado='vivo'), dict(nome='Bandido', lado='B', estado='caido')], fim='A'); L._na_luta(E, S, {}); L._lancou(S, S['L'][0], 'hora-surda', None); L._lancou(S, S['L'][0], 'acender', None); t2 = L._luta_fechou(E, S)
    la(E, 'barra'); S = dict(L=S['L'], fim='A'); L._na_luta(E, S, {}); L._lancou(S, S['L'][0], 'acender', None); t3 = L._luta_fechou(E, S)
    diz('LE11 a luta é a mesma com e sem as leis', igual and nos and 'cala a magia' in ' '.join(t2) and t3 and 'nós' in li[0], f'duelos (vitória de A em 100, rodadas), var=True, 3 x 60: {[x[0] for x in a]} e {[x[0] for x in b]}; {li[0]} herdado inteiro' if igual else (a, b))


def le12():
    E = gera.mundo(9)[0]; q(cria.nasce, E, 'humano', 2, 'fio', 'Prova'); pid = estado.eu(E); h0 = h(E); vivo = [k for k, g in E['gente'].items() if k != pid and g['estado'] == 'vivo'][0]; i = next(k for k, it in E['itens']['itens'].items() if it.get('dono')); it = E['itens']['itens'][i]
    x = [L._na_fala(E, pid, vivo, 'medio', 'manso'), L._depois_da_fala(E, pid, vivo, True, 'duro'), L._parte(E, pid, 'x', vivo), L._luta_fechou(E, dict(L=[], fim='A')), L._recusa_venda(E, pid, i, E['gente'][pid]['lugar']), L._valor(100, E, E['gente'][pid]['lugar'], it), L._vendida(E, pid, i, E['gente'][pid]['lugar']), L._mostra(E, it, pid), L._recusa_obra(E, pid, dict(tipo='forjar', cat=3, lugar='x', nucleo='n')), L._obra_fechou(E, pid, i, dict(tipo='forjar', lugar='x')),
         L._bando_olha(dict(tipo='bando', n=3), E, pid, {}), L._bloco(E, pid, 'pesado', True), L._heranca(E, pid, vivo), L._ver_gente(E, vivo), L.crime(E, pid, 'corda', r=ORV), L._ajuda({}, E, pid, {}), L._aviso_da_porta(E, pid, {})]; L.virada(E)
    diz('LE12 sem o marco, nada', not any(x) and h(E) == h0, [n for n, y in enumerate(x) if y] or f'{len(x)} portas caladas, e o mundo igual')


def le13():
    E, pid = mundo(); poe(E, 'x', None); val = {'saquinho': 0, 'caixote': 0}; n = 1500; from collections import Counter; C = Counter(); mudou = 0
    for i, it in list(E['itens']['itens'].items()):
        if it.get('dono') and it['cat'] == 2 and it['dono'] != pid and len(L._sem_dono(E, 2)) < 6: it['dono'] = None; it['onde'] = 'dois_fiadores' if False else next(k for k, l in E['lugares'].items() if l.get('tipo') == 'vila')
    for d in range(n):
        E['relogio']['dia'] = 28 * (d + 1)
        for k in val:
            v = L.volume(E, pid, k); mudou += d < 50 and v != L.volume(E, pid, k); C[k, v['t']] += 1
            if v['t'] == 'bem': b, c = v['bem'].split(':'); val[k] += v['n'] * (mercado._base(v['bem']) if b == 'metal' else mercado._base(f'metal:{min(2, int(c))}') * (6 if int(c) > 2 else 1) * 1.5)
            elif v['t'] == 'peca' and not v.get('dono'): val[k] += mercado.valor(E['itens']['itens'][v['iid']]) * .5      # o que a loja paga pela peça usada
    med = {k: round(x / n, 1) for k, x in val.items()}; pede = {k: TL.FEIRA[k] * 10 for k in val}
    E, pid = mundo(); ag(E, 28 * 3, 4); la(E, 'lanterna'); poe(E, 'furadas', 60); c = Conta(E); T_ = [cmd(E, 'feira'), cmd(E, 'feira', 'saquinho', 'pesar'), cmd(E, 'feira', 'saquinho', 'cheirar'), cmd(E, 'feira', 'leva', 'saquinho'), cmd(E, 'feira', 'leva', 'saquinho')]; i = peca(E, 'arma', 0, dur=[10, 10]); c.p = R.prata_total(E); E['lugares']['lanterna']['estoque']['sal'] = 900; T_ += [cmd(E, 'feira', 'vende', i), cmd(E, 'feira', 'vende', i, 'vende')]; c('a feira'); ok = 'SAIU' in T_[2] and 'SAIU' in T_[4] and not any('SAIU' in T_[k] for k in (0, 1, 3, 5, 6)); ag(E, 28 * 3 + 1, 4); fech = 'Feira' in cmd(E, 'feira')
    diz('LE13 a Feira: em média, perde quem compra', all(med[k] < pede[k] for k in val) and not mudou and ok and fech and not c.ruim, c.ruim or f'vale em média {med}, custa {pede} (em prata); {dict(sum((Counter({x[1]: v}) for x, v in C.items() if x[0] == "caixote"), Counter()))}' if ok else [t[:80] for t in T_])


def le14():
    ruim = []; feito = []; E0, pid = mundo(); novo = lambda: clona(E0)
    def ve(nome, ok, mais=''):
        feito.append(nome)
        if not ok: ruim.append((nome, str(mais)[:260]))
    # o selo
    for via in ('pago', 'fora'):
        E = novo(); la(E, 'altafonte'); i = peca(E, 'arma', 1); c = Conta(E); a = q(mercado.vender_peca, E, pid, i); t = cmd(E, 'selo', i); s = cmd(E, 'selo', i, via); b0 = E['gente'][pid]['moedas']; v = q(mercado.vender_peca, E, pid, i); ve('selo ' + via, 'SAIU' in str(a) and 'três vias' in t and 'SAIU' not in str(v), (a, t, s, v)); c('selo ' + via); ruim += c.ruim
    E = novo(); la(E, 'altafonte'); i = peca(E, 'arma', 1); ve('selo próprio pede tom', 'SAIU' in cmd(E, 'selo', i, 'proprio'))
    # o balcão de Grundar
    E = novo(); la(E, 'bigorna_velha'); i = peca(E, 'arma', 1); E['itens']['itens'][i]['dur'][0] = 1; c = Conta(E); a = q(mercado.vender_peca, E, pid, i); cmd(E, 'disse', i, 'diz'); v = q(mercado.vender_peca, E, pid, i); ve('a peça gasta', 'metade' in str(a) and 'SAIU' not in str(v), (a, v)); c('gasta')
    i = peca(E, 'arma', 1, feito_por=None); a = q(mercado.vender_peca, E, pid, i); cmd(E, 'disse', i, 'insiste'); v = q(mercado.vender_peca, E, pid, i); ve('sem autor', 'assina' in str(a) and 'sem_nome' in (m(E, 'avisado') or {}).get(GRU, []), (a, v)); c('sem autor')
    ve('núcleo em Grundar', L._recusa_obra(E, pid, dict(tipo='forjar', lugar='bigorna_velha', cat=2, nucleo='x')) and not L._recusa_obra(E, pid, dict(tipo='forjar', lugar='bigorna_velha', cat=2))); ve('a vez da forja mestra', 'vez' in str(L._recusa_obra(E, pid, dict(tipo='forjar', lugar='bigorna_velha', cat=3, pede=9)))); ruim += c.ruim
    # o nó, por penhor
    for ph in ('peca', 'marca', 'braco', 'palavra', 'oficina'):
        E = novo(); la(E, 'dois_fiadores'); i = peca(E, 'arma', 2); poe(E, 'oficina_propria', 'dois_fiadores'); c = Conta(E); P = f'peca:{i}' if ph == 'peca' else ph; t = cmd(E, 'no', 'pede', 60, 'penhor=' + P, 'assina'); ve('nó ' + ph, 'Assinado' in t and L.deve(E, pid) == 60, t); la(E, VI.borda(E, QUI)); d0 = E['relogio']['dia']; vend = q(mercado.vender_peca, E, pid, i) if ph == 'peca' else 'SAIU'
        n = m(E, 'nos')['n1']; ve('empenhada não se vende', 'SAIU' in str(vend), vend); poe(E, 'nos', dict(n1=dict(n, desde=d0 - 111, vence=d0 - 27))); ag(E, d0 + 2); L._nos_virada(E, pid); x = m(E); c('calote ' + ph)
        ve('calote ' + ph, dict(peca=lambda: E['itens']['itens'][i].get('dono') is None and not x.get('nos'), marca=lambda: L.veto(E, pid, QUI, 'marca') and x['nos']['n1']['valor'] == 60 + math.ceil(60 * TL.NO['custas']) - math.ceil(60 * TL.NO['selo']) and not x['nos']['n1'].get('penhor'), braco=lambda: x['nos']['n1']['braco'], palavra=lambda: x['palavra'], oficina=lambda: x['nos']['n1']['casa'])[ph](), x.get('nos'))
        if ph == 'oficina': ag(E, 7 * (E['relogio']['dia'] // 7 + 1)); s0 = L.deve(E, pid); L._nos_virada(E, pid); ve('a semana da oficina', L.deve(E, pid) == s0 - 15); c('oficina')
        if ph == 'palavra': la(E, 'dois_fiadores'); ve('a palavra cumprida', 'Cumprida' in cmd(E, 'palavra', i) and not m(E, 'palavra'))
        if ph == 'braco': la(E, 'dois_fiadores'); s0 = L.deve(E, pid); t = cmd(E, 'no', 'trabalha', 'n1', 3); ve('o braço', L.deve(E, pid) < s0, t); c('braço')
        ruim += c.ruim
    E = novo(); la(E, 'fiado'); c = Conta(E); t = [cmd(E, 'no', 'pede', 101, 'penhor=marca'), cmd(E, 'no', 'pede', 100, 'penhor=marca', 'assina'), cmd(E, 'no', 'paga', 'n1', 40), cmd(E, 'no', 'adia', 'n1'), cmd(E, 'no', 'adia', 'n1'), cmd(E, 'no', 'paga', 'n1')]; c('paga'); ve('o nó se paga', 'SAIU' in t[0] and 'SAIU' in t[4] and not any('SAIU' in t[k] for k in (1, 2, 3, 5)) and not m(E, 'nos'), t); ruim += c.ruim
    # o refúgio
    E = novo(); la(E, 'foz_da_penha'); poe(E, 'nos', dict(n1=dict(de='trigal', valor=50, juro=.1, desde=1, vence=2, penhor='marca', tipo='letra'))); ag(E, 90); L._nos_virada(E, pid); a = 'n1' in (m(E, 'nos') or {}); la(E, 'fiado'); L._nos_virada(E, pid); ve('nas Marés ninguém cobra, e do lado de cá sim', a and m(E, 'nos')['n1'].get('calote') and L.veto(E, pid, QUI, 'marca'))
    # a letra
    for fim in ('honra', 'recompra', 'recusa', 'silêncio'):
        E = novo(); la(E, 'dois_fiadores'); c = Conta(E); t = cmd(E, 'letra', 'escreve', 'espada', 'Incomum', 'assina'); ve('letra escrita', 'Assinada' in t and 'SAIU' in cmd(E, 'letra', 'escreve', 'espada', 'Incomum', 'assina'), t); i, l = L.letras(E, pid)[0]; ag(E, l['volta'] + 1); L._letras_virada(E); l = L._oc(E, f'letra/{i}'); ve('a letra bate à porta', l['fase'] == 'volta' and len(caixa.abertos(E)) >= 1, l); x = peca(E, 'arma', 1)
        if fim == 'honra': t = cmd(E, 'letra', 'honra', x); ve(fim, 'Honrada' in t and m(E, 'letras')['honradas'] == 1 and L._oc(E, 'fora/r_quitania/selo')['conta'] == 1, t)
        elif fim == 'recompra': t = cmd(E, 'letra', 'recompra'); ve(fim, 'Recomprada' in t, t)
        elif fim == 'recusa': t = cmd(E, 'letra', 'recusa'); ve(fim, m(E, 'letras')['nunca'], t)
        else: ag(E, l['ate'] + 1); L._letras_virada(E); ve(fim, m(E, 'letras')['nunca'])
        ve('a letra acaba', not L.letras(E, pid)); c('letra ' + fim); ruim += c.ruim
    # o tom, o dízimo, a cura
    E = novo(); p = E['gente'][pid]; cu = next((k for k in T.FEITICOS if L._e_cura(k)), None); p['feiticos'] = [cu]; la(E, 'portela'); p['mana'] = estado.mana_max(p); c = Conta(E); t = cmd(E, 'tom', cu); ve('o tom', 'pega' in t or 'Mana' in t, t); b = E['gente'][pid]['moedas']; E['gente'][pid]['mana'] = estado.mana_max(E['gente'][pid]); t = chega(E, 'altafonte'); ve('o dízimo', 'dízimo' in t, t); c('dízimo'); v = 0
    for d in range(2, 80):
        ag(E, d); E['gente'][pid]['mana'] = estado.mana_max(E['gente'][pid]); L._pede_cura(E, pid)
        for x, y in caixa.abertos(E): v += y.get('motivo') == 'a mão aberta'; q(caixa.responde, E, x, 'a')
    dei = m(E, 'curas') or {}; ve('sete curas isentam', v >= 7 and L._isento(E, pid) and 15 <= v <= 40, (v, dei)); c('curas'); pc = v
    cu_ = {'neguei': [80, 81]}; poe(E, 'curas', cu_); la(E, VI.borda(E, ORV)); poe(E, 'guias', None); L.virada(E); ve('duas recusas contam', 'mao_aberta' in (m(E, 'avisado') or {}).get(ORV, []), m(E, 'avisado')); ruim += c.ruim
    # a guia, a caução
    E = novo(); i = peca(E, 'arma', 1); j = peca(E, 'escudo', 1)
    with essencia(E, **{i: 'passagem', j: 'silêncio'}):
        la(E, 'fiado'); c = Conta(E); t = q(L.chegou, E, pid, 'fiado', QUI); g = cmd(E, 'passa', 'guia', 'tudo'); ca = m(E, 'caucao'); b = E['gente'][pid]['moedas']; ve('a caução', ca == 200 and 'caução' in ' '.join(t), (t, g, ca)); la(E, VI.borda(E, QUI)); q(L.chegou, E, pid, E['gente'][pid]['lugar'], R.HOJE); ve('a caução volta', E['gente'][pid]['moedas'] == b + 200 and not m(E, 'caucao')); c('caução')
        la(E, 'portela'); t = q(L.chegou, E, pid, 'portela', ORV); ve('a revista pergunta antes', 'guia' in ' '.join(t) and not (m(E, 'avisado') or {}).get(ORV), t); q(L.chegou, E, pid, 'altafonte', ORV); la(E, 'altafonte'); t = q(L.chegou, E, pid, 'altafonte', ORV); ve('sem guia, o portão', 'guia' in (m(E, 'avisado') or {}).get(ORV, []), (t, m(E, 'avisado'))); c('guia'); ruim += c.ruim
    # o rol
    E = novo(); cap = L._capital(E); la(E, cap); i = peca(E, 'arma', 3); L._obra_fechou(E, pid, i, dict(tipo='forjar', lugar=cap, cat=3, pede=9)); a = i in (m(E, 'rol') or {}); c = Conta(E); poe(E, 'avisado', {R.HOJE: ['rol']}); ag(E, E['relogio']['dia'] + 29); L.virada(E); tom_ = E['itens']['itens'][i].get('dono') is None; t = cmd(E, 'rol', i); ve('o rol', a and tom_ and E['itens']['itens'][i]['dono'] == pid, t); c('rol'); ruim += c.ruim
    # o sino, o barco
    E = novo(); l = L._porto_do_sino(E); la(E, l); E['lugares'][l]['oficina'] = 2; estado.aplica(E, 'mestre', [['pessoa', pid, 'carga.metal:1', 'soma', 4]], texto='x'); c = Conta(E); E['lugares'][l]['estoque']['sal'] = 90; t = []
    for _ in range(4): la(E, l); t.append(cmd(E, 'sino', 'refaz'))
    ve('o sino', any('toca' in x for x in t) and m(E, 'furadas') == 20, t); c('sino'); ruim += c.ruim
    E = novo(); import ceu; f0 = ceu.nome; ceu.nome = lambda *a, **k: 'limpo'
    try:
        d = next(d for d in range(28, 400, 28) if L.da_vez(E, d // 28) not in ('luto', 'sal', 'ferro')); ag(E, d + 3, 1); la(E, 'foz_da_penha'); poe(E, 'furadas', 5); c = Conta(E); t = cmd(E, 'barco', 'barra_grande'); ve('o barco', E['gente'][pid]['lugar'] == 'barra_grande' and m(E, 'furadas') == 3, t); c('barco'); la(E, 'barra_grande'); E['relogio']['bloco'] = 2; ve('fora da hora não sai', 'SAIU' in cmd(E, 'barco', 'sal_branco')); ruim += c.ruim
        E['relogio']['bloco'] = 0; v0 = m(E, 'furadas'); E['mundo']['oculto']['x'] = 1; ceu.nome = lambda *a, **k: 'chuva'; fo = estado.fora; ab = ceu.aberto; estado.fora = lambda *a: True; ceu.aberto = lambda *a, **k: True; ef = L._bloco(E, pid, 'leve', False); estado.fora = fo; ceu.aberto = ab; ve('a chuva come a furada', any(e[2] == 'marca.furadas' and e[4] == v0 - 1 for e in ef), ef)
    finally: ceu.nome = f0
    # a maré do ferro e a do perdão
    d = next(d for d in range(28, 400, 28) if L.da_vez(E0, d // 28) == 'ferro'); E = novo(); ag(E, d + 3, 1); la(E, 'barra'); q(L.chegou, E, pid, 'barra', MAR); estado.aplica(E, 'mestre', [['pessoa', pid, 'carga.metal:0', 'soma', 5]], texto='x'); t = L._parte(E, pid, 'x', VI.borda(E, MAR)); t2 = cmd(E, 'vez', 'larga'); ve('o ferro que entra não sai', t and 'ferro' in t and not L._parte(E, pid, 'x', VI.borda(E, MAR)), (t, t2))
    d = next(d for d in range(28, 400, 28) if L.da_vez(E0, d // 28) == 'perdao'); E = novo(); la(E, 'barra'); poe(E, 'veto', {MAR: {'barco': None}}); t = []
    for k in range(7): ag(E, d + 1 + k); la(E, 'barra'); t.append(cmd(E, 'vez', 'rema'))
    ve('sete dias de remo limpam', not L.veto(E, pid, MAR, 'barco') and 'limpo' in t[-1], t)
    # o nome na pedra
    E = novo(); la(E, 'bigorna_velha'); poe(E, 'toques', [['a', 1, 1], ['b', 2, 2], ['c', 1, 3]]); t = cmd(E, 'pedra'); ve('a pedra pede quem fale', 'chance' in t or 'mestre' in t, t); poe(E, 'nome_pedra', dict(desde=1, parede=5, faltas=1)); poe(E, 'cidadania', {GRU: dict(desde=1, deve=None, faltas=0)}); ag(E, 6); L.virada(E); ve('raspado', L.raspado(E, pid) and not m(E, 'nome_pedra') and not (m(E, 'cidadania') or {}).get(GRU))
    # o encontro na estrada do leste
    E = novo(); poe(E, 'nos', dict(n1=dict(de='trigal', valor=200, juro=.1, desde=1, vence=90, penhor='marca', tipo='letra'))); est = next(k for k, l in E['lugares'].items() if l.get('tipo') == 'estrada'); z = 0
    for k in range(600): z += L._bando_olha(dict(tipo='bando', n=3), E, pid, dict(estrada=est, para='dois_fiadores', feitos=k)) is False
    ve('metade dos bandos o deixa passar', .44 <= z / 600 <= .56, z / 600)
    # toda lei, pela mão do Mestre, duas vezes: o aviso (menos as duas ditas no marco), e a pena inteira
    W = {ORV: 'altafonte', QUI: 'dois_fiadores', GRU: 'bigorna_velha', MAR: 'foz_da_penha', R.HOJE: cap}
    for r, X in TL.LEI.items():
        for k, x in X.items():
            if k in ('herda', 'bolsa'): continue            # uma não é crime; a outra é do `manha.py`, que já a cobra
            E = novo(); la(E, W[r]); peca(E, 'arma', 3); poe(E, 'furadas', 40); poe(E, 'pregos', dict(rua={'batente': [3, 1]}, tenho={}, chama=None, falso=False)); c = Conta(E); a = str(cmd(E, 'crime', k))
            if 'viu' in ((E['gente'][estado.eu(E)]['marca'] or {}).get('detido') or {}):      # a cela dos graus 2 e 3 é da área 15: a linha aponta para lá, a tranca segura o resto, e a pena se cumpre por `tramas.py cela cumpre`
                ve('a linha da cela ' + k, '`tramas.py cela`' in a and 'reinos.py solta' not in a and 'SAIU' in str(cmd(E, 'crime', k)), a); q(__import__('tramas').comando, E, ['cela', 'cumpre']); ve('cumpriu ' + k, not (E['gente'][estado.eu(E)]['marca'] or {}).get('detido'), k)
            la(E, W[r]); b = str(cmd(E, 'crime', k)); c(k)
            ve('a lei ' + k, 'A LEI' in a and 'A LEI' in b and ('aviso' in a) == (k not in ('corda', 'calar_sino')) and 'aviso' not in b and not c.ruim, (a, b, c.ruim))
    diz('LE14 as vias, uma a uma', not ruim, ruim[:4] or f'{len(feito)} conferências; {pc} pedidos de cura em 78 dias de cidade')


def le15():
    E, pid = mundo(); E['gente'][pid]['marca']['caderno'] = {}; la(E, VI.borda(E, ORV)); nomes = [TR.FORA[r]['nome'] for r in R.IDS]; T_ = [cmd(E, c) for c in ('feira', 'vez', 'rol', 'audiencia', 'palavra', 'pano')] + L.voce(E) + L.mesa(E) + L.retomar(E); vaz = [n for n in nomes if any(n in t for t in T_)]
    seg = [TS.REINOS['SELO_FALA'], 'despertar', 'Credor']; txt = open(os.path.join(RAIZ, 'reinos_leis.py'), encoding='utf-8').read() + open(os.path.join(RAIZ, 'tabelas_reinos_leis.py'), encoding='utf-8').read(); vaza = [s for s in seg[:1] + ['afoga', 'Primeiro Credor'] if s in txt]
    trav = [f for f in ('reinos_leis.py', 'tabelas_reinos_leis.py') if '\u2014' in open(os.path.join(RAIZ, f), encoding='utf-8').read().split('"""', 2)[2]]
    poe(E, 'nos', dict(n1=dict(de='trigal', valor=240, juro=.1, desde=1, vence=510, penhor='marca', tipo='letra'))); poe(E, 'claros', [[8, 1]]); poe(E, 'furadas', 12); x = L.mesa(E); n = len(x[0].encode()); lon = x[0]
    diz('LE15 a tela', not vaz and not vaza and n <= 120 and len(R.mesa(E)) >= 1 and not trav, vaz or vaza or f'{n} bytes: {lon}')


TUDO = {f'LE{i}': globals()[f'le{i}'] for i in range(1, 16)}
LONGAS = ('LE2', 'LE6', 'LE9')      # as 1000 entradas, os 1000 anos e os dois anos
if __name__ == '__main__':
    t0 = time.time(); P_ = [a.upper() for a in sys.argv[1:]]; quais = list(TUDO) if 'TUDO' in P_ else list(LONGAS) if 'LONGAS' in P_ else [a for a in P_ if a in TUDO] or [a for a in TUDO if a not in LONGAS]
    for k in quais:
        try: TUDO[k]()
        except Exception as e:
            import traceback; diz(k + ' QUEBROU', False, traceback.format_exc()[-900:])
    print(f'{sum(RES.values())} de {len(RES)} em {time.time() - t0:.0f} s'); sys.exit(0 if all(RES.values()) else 1)
