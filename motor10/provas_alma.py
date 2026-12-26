#!/usr/bin/env python3
"""provas_alma.py — A ETAPA DA VARIEDADE, área 14, parte 1: A ALMA (alma.py, tabelas_alma.py).      (variedade)

As metas, escritas ANTES de rodar:
  A1 AS LISTAS: 36 desejos, 24 medos, 20 limites, 40 segredos, 24 falas, 12 dívidas, 10 novelos; todo alvo de `vira`, `choca`, POR CAUSA, FIXAS e NOVELOS existe; toda linha tem dono possível.
  A2 NÃO REPETIR, os vivos do save em 20 sementes: no mesmo lugar ninguém passa de 2; até 8 desejos repetidos na capital, 3 em cidade e 1 fora; o trio (desejo, medo, fala) é único no mundo;
     um novelo ou mais em todo lugar com 5 vivos; batizar de novo dá o mesmo; quem nasce não muda os outros.
  A3 A LEI DOS VINTE: nenhuma linha de amor com menor de 20, de lado nenhum, nem num casamento de papel; criança só com linha de criança. Também quando a pessoa troca de desejo.
  A4 A FORÇA: o medo de um lutador, com o gatilho na cena, até −3 pontos de vitória, sozinho, em dois e em três, com líder e sem; com o líder ao lado, o número é 0; o medo vencido soma, e nada aqui passa do teto dos números fixos.
  A5 A CONTA: a mostrada é a rolada, com promessa, aperto, segredo, apresentação e farpa; a soma da área fica entre −6 e +6.
  A6 DO COMEÇO AO FIM: a promessa (cumprida e faltada), as três pistas, o palpite errado, o segredo calado, o contado, o usado duas vezes, o papel comprado (cobra, usa, rasga, o terceiro), as oito pagas.
  A7 O SEGREDO QUE SAI: os 40, um por um: o mundo fica válido, a prata não muda, e sai uma vez só. O DESEJO QUE O MUNDO CUMPRE: o mesmo.
  A8 UM ANO SEM O JOGADOR AGIR, a alma, os laços e as bocas juntos: 0 a 1 traição (com dois sinais vistos ou mais), 4 a 8 trocos, 4 a 6 vazamentos em CADA ano, até 26 pedidos, prata constante, mundo válido.
  A9 CALA sem o marco; o erro de uso sai limpo e nada muda; MESA até 250 bytes; a alma, 0 byte no "só o Mestre"; nenhum segredo na tela do jogador antes da hora; `entre` até 8 linhas.
  A10 O PESO: a virada da área custa até 0,02 s por dia. A entrada: sem prata, sem gente nova, a ficha do personagem intacta.
  A11 A MORTE E A HERANÇA: o segredo passa a quem o guardava; a dívida, ao parente; os papéis e as promessas, ao herdeiro. Dois pedidos de confiança abertos nunca dizem a mesma coisa.
  A12 O SEGREDO DE FRENTE: sem pista não se pergunta, e o não fecha a pergunta por 28 dias; perguntando a todos do lugar por 10 dias, um quarto dos segredos, no máximo, também na cópia do save, com o personagem dela (a boca de outro e a pergunta de frente gastam 1 bloco cada); calar tudo rende três pagas em 28 dias.
     A CHANCE NA TELA: a da boca do outro (de a pergunta chegar ao dono) e a do olhar, sem gastar o bloco nem dizer o peso do que a pessoa guarda; a mostrada é a que rola. A TELA NO FEMININO: nenhum "ele" para mulher.

Nada é gravado no save. Uso: python3 provas_alma.py [A1 A4 ...] [cheia] (até 60 s de processador; `cheia`: as lutas da A4 e os anos da A8 no tamanho inteiro, pouco mais de 60 s)"""
import collections, contextlib, copy, glob, io, json, os, random, secrets, shutil, statistics, sys, tempfile, time

RAIZ = os.path.dirname(os.path.abspath(__file__)); sys.dont_write_bytecode = True; sys.path.insert(0, RAIZ); os.chdir(RAIZ)
_TMP = tempfile.TemporaryDirectory(prefix='provas_alma_'); os.environ['MOTOR10_MUNDO'] = _TMP.name
_R = random.Random(14); secrets.randbelow = lambda n: _R.randrange(n); secrets.choice = lambda x: _R.choice(x)
for _f in ('gente', 'itens', 'lugares', 'mundo', 'relogio', 'turno'):      # uma cópia do save, só para o batismo dos que já existem
    if os.path.exists(os.path.join(RAIZ, 'mundo', _f + '.json')): shutil.copy(os.path.join(RAIZ, 'mundo', _f + '.json'), _TMP.name)
import estado, gera, cria, peso, gente, caixa, mercado, luta, fala, itens, etapa_variedade, caderno, alma, tabelas_alma as T, lacos_var as L, tabelas_mundo as M, ganchos as G
from pessoas import padrao, veste

ERROS = []; T0 = time.time(); CHEIA = 'cheia' in sys.argv
def meta(n, ok, txt): print(('ok   ' if ok else 'FALHA'), n, txt, flush=True); ERROS.append(n) if not ok else None
def q(fn, *a, **k):
    with contextlib.redirect_stdout(io.StringIO()): return fn(*a, **k)
def sai(fn, *a):
    try: q(fn, *a); return None
    except SystemExit as x: return str(x)
def foto(E): return json.dumps({k: v for k, v in E.items() if k[0] != '_'}, sort_keys=True, default=str)
def maus(d): return [k for k, v in d.items() if not v]

SAVE = q(estado.carrega) if os.path.exists(os.path.join(_TMP.name, 'gente.json')) else None
_E = q(gera.mundo, 1)[0]; q(cria.nasce, _E, 'humano', 2, 'fio', 'Prova'); q(peso.entrada, _E); EU = estado.eu(_E)
_M = copy.deepcopy(_E); q(etapa_variedade.entra, _M, frentes=('alma',))


def mundo(marco=True): E = copy.deepcopy(_M if marco else _E); estado.da_etapa_registra(E); return E
def ap(E, *ef): estado.aplica(E, 'mestre', list(ef), texto='(segredo do Mestre) da prova')
def dia(E, n=1):
    for _ in range(n): estado.aplica(E, 'tempo', [['relogio', 6]], texto='um dia'); q(caixa.virada, E); q(alma.virada, E)
def pula(E, n): estado.aplica(E, 'tempo', [['relogio', 6 * n]], texto='dias')
def gentes(E, lid=None): lid = lid or E['gente'][EU]['lugar']; return [k for k in sorted(alma._aqui(E, lid)) if not alma.crianca(E['gente'][k])]
def poe(E, k, **a):
    x = copy.deepcopy(alma._a(E['gente'][k])); x.pop('b', None); x.pop('e', None); x.pop('t', None); x.update(a); ap(E, ['pessoa', k, 'marca.alma', 'poe', alma._com_base(E, k, x)])
def cmd(E, *a): return q(alma.comando, E, list(a))
def pagina(E, k, *ps):
    for p in ps: ap(E, *alma._pagina(E, EU, k, p))
def prata(E, k, n): ap(E, ['pessoa', k, 'moedas', 'soma', n - (E['gente'][k].get('moedas') or 0)])
def certo(E, pd, bem=True):
    """o mesmo pedido, com o dado que se quer"""
    velho = secrets.randbelow; secrets.randbelow = lambda n: n - 1 if n < 20 or not bem else min(n - 1, 17)
    if not bem: secrets.randbelow = lambda n: 1 if n > 2 else 0
    try: return q(pd)
    finally: secrets.randbelow = velho
def pede(E, k, deg='pequeno', jeito='manso', bem=True): q(fala.conta_pedido, E, EU, k, deg, jeito); return certo(E, lambda: fala.pede(E, EU, k, deg, 'que ajude', jeito), bem)


def a1():
    D, S = T.DESEJOS, alma.segredos(); n = [len(x) for x in (D, T.MEDOS, T.LIMITES, S, T.FALAS, T.DIVIDAS, T.NOVELOS)]; ok = {'as contas': n == [36, 24, 20, 40, 24, 12, 10]}
    ok['vira'] = all(r['vira'] in D or r['vira'] in ('-', '') for r in D.values()); ok['choca'] = all(x in D for r in D.values() for x in r['choca']); ok['causa'] = all(k in S and all(x in T.MEDOS or x in T.LIMITES for x in v) for k, v in T.CAUSA.items())
    onde = dict(q=D, m=T.MEDOS, n=T.LIMITES, s=S, d=T.DIVIDAS, f=T.FALAS); ok['novelos'] = all(k in onde[p] for r in T.NOVELOS.values() for x in 'ABC' for p, (k, _) in r[x].items())
    F = {**alma._sm()['FIXAS'], **alma._sm()['FIXAS_FORA']}; ok['fixas'] = all(r[p].split(':')[0] in onde[p] for r in F.values() for p in onde if r.get(p)); ok['história e ganância'] = all(any(x in o for o in onde.values()) for v in [*T.HISTORIA.values(), *T.GANANCIA.values(), T.DE_AMOR] for x in v)
    ok['paga'] = all(r['paga'] in alma.PAGA_DIZ for r in D.values()); ok['cumpre'] = all(r['cumpre'].split(':')[0] in ('prata', 'peca', 'junta', 'sai', 'some', 'grau', 'fama', 'laco', 'barra', 'deixa', 'sabe', 'divida', 'bem', 'calado', 'quieto', 'cena') for r in D.values())
    ok['dono possível'] = all(set(l) & set('AGOMTFNSC*') for o in onde.values() for r in o.values() for l in r['quem'].split(';')[0].split()); ok['campos cheios'] = all(all(v not in (None, '') for v in r.values()) for o in onde.values() for r in o.values())
    meta('A1', all(ok.values()), f'as listas somam {n}; o que faltou: {maus(ok)}')


def _amor(E, A):
    """as linhas de amor com alguém abaixo de 20, ou dentro de um casamento de papel, ou com alvo sem os vinte"""
    g = E['gente']; pp = alma._de_papel(E); mau = []
    for k, a in A.items():
        for parte in ('q', 's'):
            x = a.get(parte) or [None]
            if x[0] in T.DE_AMOR and (alma._i(g[k]) < 20 or not isinstance(g[k].get('idade', 30), int) or k in pp or (x[1:2] and x[1] in g and alma._i(g[x[1]]) < 20)): mau.append((k, x))
    return mau


def a2_a3():
    E = SAVE or copy.deepcopy(_E); g = E['gente']; pior = collections.Counter(); rep = collections.Counter(); amor = []; igual = trio = nov = cr = True; tempo = []; sem0 = E['relogio']['semente']; quantos = 0; S = alma.segredos()
    for sem in [sem0] + list(range(100, 119)):
        E['relogio']['semente'] = sem; t = time.process_time(); A = alma.batiza(E); tempo.append(time.process_time() - t); quantos = len(A); amor += _amor(E, A)
        if sem in (sem0, 100, 101): igual &= A == alma.batiza(E)
        tr = collections.Counter((a['q'][0], a['m'][0], a['f']) for a in A.values()); trio &= max(tr.values()) == 1
        for lid in {g[k]['lugar'] for k in A}:
            ks = [k for k in A if g[k]['lugar'] == lid]
            for p in 'qs':
                c = collections.Counter(A[k][p][0] for k in ks if A[k].get(p) and A[k][p][0] != '_seu'); pior[p] = max(pior[p], max(c.values(), default=0))
                if p == 'q': tp = 'capital' if len(ks) >= 30 else 'cidade' if len(ks) >= 15 else 'fora'; rep[tp] = max(rep[tp], sum(1 for v in c.values() if v > 1))
            if len(ks) >= 5: nov &= any(A[k].get('nv') for k in ks)
        fx = alma._sm()['FIXAS'] if alma._do_save(E) else {}
        cr &= all('C' in D[a[p][0] if isinstance(a[p], list) else a[p]]['quem'].split(';')[0] for k, a in A.items() if alma.crianca(g[k]) and k not in fx for p, D in (('q', T.DESEJOS), ('s', S), ('m', T.MEDOS), ('n', T.LIMITES), ('f', T.FALAS), ('d', T.DIVIDAS)) if a.get(p) and not a.get('nv') and (a[p][0] if isinstance(a[p], list) else a[p]) != '_seu')
    E['relogio']['semente'] = sem0; F = mundo(); velhas = {k: alma._a(p) for k, p in F['gente'].items() if alma._a(p)}; lid = F['gente'][EU]['lugar']; m = next(k for k in gentes(F)); novo = dict(copy.deepcopy(F['gente'][m]), nome='Novato'); novo['marca'] = {}; novo['lacos'] = {}; novo['memoria'] = []; F['gente']['novato_da_prova'] = novo
    N = alma.batiza(F); nasce = all(N.get(k, a) == a for k, a in velhas.items() if k in N) and bool(N.get('novato_da_prova'))
    meta('A2', pior['q'] <= 2 and pior['s'] <= 2 and rep['capital'] <= 8 and rep['cidade'] <= 3 and rep['fora'] <= 1 and trio and nov and igual and nasce, f'{quantos} vivos, 20 sementes: o pior no lugar {dict(pior)}, desejos repetidos {dict(rep)}, trio único {trio}, novelo onde cabe {nov}, de novo igual {igual}, o novato não muda ninguém {nasce} ({statistics.median(tempo):.2f} s por batismo)')
    ok = {'batismo': not amor, 'criança': cr}; F = mundo(); mau = []
    for k in list(alma.gente_viva(F)):
        for d in ('amor_mudo', 'livre', 'casa_cheia'):
            x = alma.desejo_ef(F, k, d)
            if x: mau += _amor(F, {k: x[-1][4]})
    ok['a troca de desejo'] = not mau; meta('A3', all(ok.values()), f'linhas de amor com menor de 20 em 20 sementes: {len(amor)}; na troca de desejo: {len(mau)}; criança só com linha de criança: {cr}')


def _G(nome, teme=None, lider=False, **m):
    p = veste(padrao(nome, 50), arma=('espada', 2), armadura=('malha', 2), escudo=2); p.update(m)
    if teme: p['teme'] = [teme, None]
    if lider: p['lider'] = True
    p['da_var'] = [x for x in ('teme', 'venceu', 'para_tras') if x in p]; return p


def a4():
    ok = {}; r = {}; um = lambda *a, **m: (lambda: [_G('A1', *a, **m)]); dois = lambda **m: (lambda: [_G('A1', **m), _G('A2', **m)]); grupo = lambda med, ld=None: (lambda: [_G(f'A{i + 1}', x, i == ld) for i, x in enumerate(med)]); e_ = 'escuro'
    # à parte, 9.000 a 18.000 lutas de cada, sem parear: sozinho −1,4; dois com medo −1,8; dois com líder −2,1; só o líder −2,2; três −0,5; três com líder −1,3
    def par(f0, f1, b, n):
        """a mesma luta duas vezes, com e sem o que se mede, do MESMO dado: só se separam na hora em que a coragem decide, e o erro da amostra cai (menos de 1 ponto, em vez de 2 ou 3)"""
        d = []
        for i in range(n):
            v = []
            for f in (f0, f1): _R.seed(6000 + i); S = luta.nova(f(), [_G(f'B{j}') for j in range(b)], tempo=['escuro'], quieto=True, var=True); luta.corre(S); v.append({'A': 1, 'B': 0}.get(S['fim'], 0.5))
            d.append(100 * (v[1] - v[0]))
        return round(statistics.mean(d), 1), round(statistics.pstdev(d) / n ** 0.5, 1)
    for nome, f0, f1, b, n in (('1 contra 1', um(), um(e_), 1, 1000), ('2 contra 2', grupo([None] * 2), grupo([e_] * 2), 2, 500), ('2 contra 2, com líder', grupo([None] * 2, 0), grupo([e_] * 2, 0), 2, 500), ('2 contra 2, só o líder', grupo([None] * 2, 0), grupo([e_, None], 0), 2, 500),
                               ('3 contra 3', grupo([None] * 3), grupo([e_] * 3), 3, 300), ('vencido', um(), um(venceu=e_), 1, 800), ('não deixam', dois(), dois(para_tras=True), 2, 300)): r[nome] = par(f0, f1, b, n if CHEIA else n // 2)
    def pesa(med, ld=None):
        """o que o medo tira da coragem de cada um, com todos longe uns dos outros, e depois de o segundo cair"""
        S = luta.nova(grupo(med, ld)(), [_G('B1')], tempo=['escuro'], quieto=True, var=True); A = [f for f in S['L'] if f['lado'] == 'A']
        for i, f in enumerate(A): f['x'] += 9 * i
        v = tuple(luta._fixo(S, f, 'coragem') for f in A); A[-1]['estado'] = 'caido'; return v, luta._fixo(S, A[0], 'coragem')
    peso_ = {'um': pesa([e_, None]), 'dois': pesa([e_] * 2), 'três': pesa([e_] * 3), 'o líder': pesa([e_, None], 0), 'dois, líder': pesa([e_] * 2, 0)}; ok['o medo dividido'] = peso_ == {'um': ((-4, 0), -4), 'dois': ((-2, -2), -2), 'três': ((-1, -1, -1), -1), 'o líder': ((-2, 0), -2), 'dois, líder': ((-1, -2), -1)}
    S = luta.nova([_G('A1', 'escuro'), _G('A2', None, True)], [_G('B1')], tempo=['escuro'], quieto=True, var=True); f, ld = S['L'][0], S['L'][1]; f['x'] = ld['x']; perto = luta._fixo(S, f, 'coragem'); ld['x'] += 5; longe = luta._fixo(S, f, 'coragem'); S['tempo'] = []; sem = luta._fixo(S, f, 'coragem')
    ok['o número'] = (perto, longe, sem) == (0, T.MEDO_CORAGEM, 0); ok['medo até -3'] = all(-3 <= r[x][0] <= 1 for x in r if 'contra' in x); ok['vencido até +3'] = -1 <= r['vencido'][0] <= 3; ok['não deixam até +4'] = -1 <= r['não deixam'][0] <= 4
    gat = {}      # cada medo que vale na luta tem um gatilho que acende e apaga
    for k, x in T.MEDOS.items():
        if not x['luta']: continue
        S = luta.nova([_G('A1', k), _G('A2')], [_G('B1'), _G('B2')], quieto=True, var=True); f = S['L'][0]; e = S['L'][2]; frio = alma.medo_na_cena(S, f, k, 'lobo'); S2 = luta.nova([_G('A1', k)], [_G(f'B{i}') for i in range(4)], quieto=True, var=True, tempo=['escuro', 'chuva', 'água']); f2 = S2['L'][0]; S2['masmorra'] = True; f2['pv'] = 1; o = S2['L'][1]
        o.update(bicho='lobo', feiticos=['lanca-de-fogo'], farda=True, estado='caido', agressor='A1'); o2 = S2['L'][2]; o2.update(bicho='lobo', farda=True, feiticos=['bola-de-fogo']); o2['tracos'] = list(o2.get('tracos') or []) + ['sem vida']; S2['L'].append(dict(o2, nome='B9', x=o2['x'])); gat[k] = (frio, alma.medo_na_cena(S2, f2, k, 'lobo'))
    ok['gatilhos'] = all(not a and b for a, b in gat.values()); E = mundo(); k = gentes(E)[0]; poe(E, k, m=['escuro', None], n='para_tras'); F = estado.lutador(E, k); ok['a ficha leva'] = F.get('teme', [0])[0] == 'escuro' and F.get('para_tras') is True; ap(E, *alma._muda(E, k, m='vencido')); F = estado.lutador(E, k); ok['a ficha leva o vencido'] = F.get('venceu') == 'escuro' and not F.get('teme')
    meta('A4', all(ok.values()), f'no escuro, os pontos de vitória que cada um muda, e o erro: {r}; na coragem de cada um {peso_}; o número com o líder ao lado, longe e sem gatilho: {(perto, longe, sem)}; gatilhos que não acendem ou não apagam: {[x for x, v in gat.items() if v != (False, True)]}; o que faltou: {maus(ok)}')


def a5():
    ok = {}; vis = {}
    for t, jeito in ((None, 'manso'), ('quer', 'manso'), ('teme', 'duro'), ('teme', 'manso'), ('esconde', 'firme'), ('porta', 'manso'), ('tudo', 'firme'), ('farpa', 'firme')):
        E = mundo(); k = next(x for x in gentes(E) if alma.de(E, x)['segredo'] and not alma.de(E, x)['feito']); pagina(E, k, 'quer', 'teme', 'esconde')
        if t in ('quer', 'teme', 'esconde'): cmd(E, 'toca', k, t)
        if t in ('porta', 'tudo'): ap(E, ['mundo', 'oculto', 'alma/apresenta', 'poe', dict(de=gentes(E)[1], a=k, ate=9999)])
        if t == 'tudo': cmd(E, 'toca', k, 'esconde')
        if t == 'farpa': ap(E, *L.farpa_ef(E, k, 'palavra', 3))
        c = q(fala.conta, E, EU, k, 'medio', jeito); q(fala.conta_pedido, E, EU, k, 'medio', jeito); r = q(fala.pede, E, EU, k, 'medio', 'que ajude', jeito)[0]; x = sum(v for v, _ in alma._na_conta(E, EU, k, 'medio', jeito)) if t is None else None
        vis[f'{t} {jeito}'] = c['soma']; ok[f'{t} {jeito} igual'] = r['conta']['soma'] == c['soma'] and r['conta']['passa'] == c['passa']
    b = vis['None manso']; d = {k: v - (b if 'manso' in k else 0) for k, v in vis.items()}; E = mundo(); k = gentes(E)[0]; base = {j: q(fala.conta, E, EU, k, 'medio', j)['soma'] for j in ('manso', 'firme', 'duro')}
    ok['promete +4'] = vis['quer manso'] - b == 4; ok['aperta só no duro'] = vis['teme manso'] == b; ok['apresentação +6'] = vis['porta manso'] - b == 6; ok['teto'] = vis['tudo firme'] == vis['esconde firme']; ok['farpa pesa'] = vis['farpa firme'] < vis['esconde firme'] - 6
    meta('A5', all(ok.values()), f'a soma da conta em cada caso: {vis}; o que faltou: {maus(ok)}')


def a6():
    ok = {}
    def vivo(E, p0, nome): ok[nome + ': a prata'] = mercado.prata_do_mundo(E) == p0; v = estado.valida(E); ok[nome + ': válido'] = not v or print('    ', nome, v[:2])
    # a promessa, cumprida e faltada
    for faz in (True, False):
        E = mundo(); k = gentes(E)[0]; poe(E, k, q=['mesa', None]); prata(E, k, 0); prata(E, EU, 100); p0 = mercado.prata_do_mundo(E); pagina(E, k, 'quer'); cmd(E, 'toca', k, 'quer'); r = pede(E, k); oc = lambda: E['mundo']['oculto']; ok['a promessa nasce'] = r[0]['ganhou'] and oc().get(f'promessa/{k}', {}).get('k') == 'mesa'
        if faz: ap(E, ['pessoa', EU, 'moedas', 'soma', -60], ['pessoa', k, 'moedas', 'soma', 60]); dia(E); ok['cumprida: a paga'] = bool(oc().get(f'paga/{k}')) and not oc().get(f'promessa/{k}') and alma.de(E, k)['feito'] == 'feito'; vivo(E, p0, 'promessa')
        else: dia(E, 30); ok['faltada: a farpa'] = any(f['k'] == 'palavra' for f in L.vinc(E, k)['farpas']) and not oc().get(f'promessa/{k}')
    # as três pistas, o palpite errado, o certo
    E = mundo(); k, o = gentes(E)[:2]; poe(E, k, s=['matou', o, None]); ok['sem pistas não acusa'] = 'faltam duas' in (sai(cmd, E, 'acusa', k) or ''); alma_a = alma._pista(E, EU, k, 'voz'); ap(E, *alma_a); cmd(E, 'olha', k, 'prova', 'num baú'); t = cmd(E, 'acusa', k); nomes = [x.split(':')[0][2:] for x in t.split('\n') if x.startswith('- ')]
    ok['três nomes, o certo no meio'] = len(nomes) == 3 and 'matou' in nomes and t == cmd(E, 'acusa', k); F = copy.deepcopy(E); estado.da_etapa_registra(F); cmd(F, 'acusa', k, next(x for x in nomes if x != 'matou')); ok['o errado tranca'] = 'se fechou' in (sai(cmd, F, 'pergunta', k, 'quer', 'conta') or '') and any(m['peso'] == -3 for m in F['gente'][k]['memoria']); dia(F, 30); ok['e destranca'] = f'alma/tranca/{k}' not in F['mundo']['oculto']
    cmd(E, 'acusa', k, 'matou'); ok['o certo abre'] = alma.sabe_parte(E, EU, k, 'esconde'); E2 = copy.deepcopy(E); estado.da_etapa_registra(E2)
    # calar, contar, usar duas vezes
    cmd(E, 'cala', k); dia(E, 29); ok['calar rende'] = E['mundo']['oculto'].get(f'paga/{k}', {}).get('k') == 'segredo' and any('não contou' in m['o_que'] and m['peso'] == 4 for m in E['gente'][k]['memoria'])
    quantas = lambda: sum('não contou' in m['o_que'] for m in E['gente'][k]['memoria']); n0 = quantas(); cmd(E, 'recebe', k) if f'paga/{k}' in E['mundo']['oculto'] else None; ok['calar rende uma vez só'] = 'uma vez só' in (sai(cmd, E, 'cala', k) or '')
    dia(E, 40); ok['e não rende outra'] = quantas() == n0 == 1 and f'paga/{k}' not in E['mundo']['oculto'] and 'uma vez só' in (sai(cmd, E, 'cala', k) or ''); poe(E, k, s=['irmao', o, None]); dia(E); alma.sabe_parte(E, EU, k, 'esconde') or pagina(E, k, 'esconde'); ok['outro segredo, outro calar'] = sai(cmd, E, 'cala', k) is None; E = E2; f0 = foto(E); t = cmd(E, 'solta', k, o, 'conta'); ok['a chance de saber quem contou, na tela'] = f"{T.SOLTA_SABE[alma.de(E, k)['segredo']['peso']]:.0%}" in t and foto(E) == f0; F = copy.deepcopy(E); estado.da_etapa_registra(F); p0 = mercado.prata_do_mundo(F); cmd(F, 'solta', k, o); ok['contar solta'] = alma.de(F, k)['segredo']['solto'] and any('espalhou' in m['o_que'] or m['o_que'].startswith('soube') for x in (k, o) for m in F['gente'][x]['memoria']); vivo(F, p0, 'solta')
    for i in range(2): cmd(E, 'toca', k, 'esconde'); pede(E, k); pula(E, 1); E['turno'].pop('alma_toca', None)
    ok['duas vezes acende'] = f'alma/pavio/{k}' in E['mundo']['oculto']; dia(E, 120); s = alma.de(E, k).get('segredo') or {}; ok['e o pavio acaba'] = f'alma/pavio/{k}' not in E['mundo']['oculto']
    # o medo apertado volta
    E = mundo(); k = gentes(E)[0]; pagina(E, k, 'teme'); ap(E, ['pessoa', k, f'afeto.{EU}', 'soma', dict(a=0, r=40)]); cmd(E, 'toca', k, 'teme'); pede(E, k, 'pequeno', 'duro'); ok['o aperto fica marcado'] = f'alma/aperto/{k}' in E['mundo']['oculto']; prata(E, EU, 60); p0 = mercado.prata_do_mundo(E); dia(E, 21); x = next((i for i, r in caixa.abertos(E) if r['de'] == k), None); ok['e volta na caixa'] = bool(x) or any(r['de'] == k for r in E['mundo'].get('caixa', {}).values()); vivo(E, p0, 'aperto')
    # o papel
    for q_ in ('cobra', 'usa', 'rasga'):
        E = mundo(); ks = gentes(E); k, cr = ks[0], ks[1]; poe(E, k, d=['prata', cr, 40]); pagina(E, k, 'deve'); prata(E, EU, 100); prata(E, k, 50); p0 = mercado.prata_do_mundo(E); cmd(E, 'compra', k); ok['compra'] = E['gente'][EU]['moedas'] == 68 and alma.de(E, k)['deve']['a'] == EU
        cmd(E, 'papel', k, q_, *(['carregar pedra'] if q_ == 'usa' else [])); dia(E, 36) if q_ == 'cobra' else None; ok[q_] = alma.de(E, k)['deve'] is None and (q_ != 'cobra' or E['gente'][EU]['moedas'] == 108); vivo(E, p0, q_)
    E = mundo(); ks = gentes(E); prata(E, EU, 200); poe(E, ks[4], n='pao')
    for k in ks[:3]: poe(E, k, d=['prata', ks[3], 20]); pagina(E, k, 'deve'); cmd(E, 'compra', k)
    ok['o terceiro papel'] = any('credor' in m['o_que'] for m in E['gente'][ks[4]]['memoria'])
    # as pagas
    for pg in alma.PAGA_DIZ:
        E = mundo(); ks = gentes(E); k, o = ks[0], ks[1]; prata(E, k, 50); ap(E, ['mundo', 'oculto', f'paga/{k}', 'poe', dict(k=pg, de=EU, dia=1)]); p0 = mercado.prata_do_mundo(E); it = next(i for i, x in E['itens']['itens'].items() if x.get('dono') == EU and not x.get('uso')) if any(x.get('dono') == EU and not x.get('uso') for x in E['itens']['itens'].values()) else None
        if pg == 'cofre' and not it: it = next(i for i, x in E['itens']['itens'].items() if x.get('dono') == EU); E['itens']['itens'][it].pop('uso', None)
        op = dict(cofre=[f'peca={it}'], fiado=['n=20'], porta=[f'a={o}']).get(pg, []); t = cmd(E, 'recebe', k, *op); ok['paga ' + pg] = bool(t) and (f'paga/{k}' not in E['mundo']['oculto'] or pg in ('favor', 'mestre')); vivo(E, p0, 'paga ' + pg)
        if pg == 'cofre': cmd(E, 'recebe', k, 'volta'); ok['o cofre devolve'] = E['itens']['itens'][it]['dono'] == EU
        if pg == 'fiado': dia(E, 30); ok['o fiado volta à caixa'] = any(r['de'] == k for r in E['mundo'].get('caixa', {}).values()); vivo(E, p0, 'fiado depois')
    # o Mestre: o medo vencido, o desejo de cena, o limite cruzado, o novelo
    E = mundo(); k = gentes(E)[0]; poe(E, k, q=['fera', None], m=['escuro', None], n='matar'); cmd(E, 'cumpre', k, 'medo', 'passou a noite'); ok['medo vencido'] = alma.de(E, k)['venceu']; cmd(E, 'cumpre', k, 'viu a fera morta'); ok['cumpre cena'] = f'paga/{k}' in E['mundo']['oculto']; cmd(E, 'cruza', k, 'matar por prata'); ok['esbarrar ensina'] = alma.sabe_parte(E, EU, k, 'nunca'); cmd(E, 'cruza', k, 'matou na frente', 'visto'); q0 = alma.de(E, k)['quer']; cmd(E, 'cruza', k, 'matou', 'quebrou'); ok['quem matou muda'] = alma.de(E, k)['quer'] != q0 and not alma.de(E, k)['venceu']
    E = mundo(); lid = max((l for l in E['lugares']), key=lambda l: len(alma.novelos(E, l))); N = alma.novelos(E, lid)[0]; P = N['papeis']; ap(E, ['mundo', 'oculto', f'novelo/{lid}', 'poe', dict(k=N['k'], pids=[P[x] for x in 'ABC'], passo=0, dia=E['relogio']['dia'])]); p0 = mercado.prata_do_mundo(E); cmd(E, 'novelo', lid, 'ajuda', P['A']); passos = []
    F = copy.deepcopy(E); estado.da_etapa_registra(F); cmd(F, 'novelo', lid, 'c', 'pagou'); ok['novelo c fecha'] = f'novelo/{lid}' not in F['mundo']['oculto'] and N['k'] not in [n['k'] for n in alma.novelos(F, lid)]
    for _ in range(3): pula(E, 91); q(alma._novelo_anda, E, lid); passos.append((E['mundo']['oculto'].get(f'novelo/{lid}') or {}).get('passo'))
    ok['novelo sobe'] = passos == [1, 2, None]; vivo(E, p0, 'novelo')
    meta('A6', all(ok.values()), f'{len(ok)} casos do começo ao fim; o que faltou: {maus(ok)}')


def a6b():
    """os três nomes, só com o olhar e a prova: a mistura de famílias é a mesma quer o gesto minta, quer não; e a boca de outro dá a família certa"""
    E = mundo(); mist = {True: collections.Counter(), False: collections.Counter()}; voz = set(); pos = collections.Counter()
    for k in alma.gente_viva(E):
        s = alma.de(E, k).get('segredo')
        if not s or s['k'] not in T.SEGREDOS or k == EU: continue
        for x in [y for y, r in T.SEGREDOS.items() if (r['quem'].split(';')[0] == 'C') == alma.crianca(E['gente'][k])][:12]:
            a = alma._a(E['gente'][k]); velho = a['s']; a['s'] = [x] + list(velho[1:]); fam = alma.familia_do_sinal(E, k); L_ = alma._nomes_possiveis(E, EU, k); c = collections.Counter(T.SEGREDOS[y]['familia'] for y in L_); mente = fam != T.SEGREDOS[x]['familia']
            mist[mente][(len(L_), len(set(L_)), c[fam], x in L_)] += 1; pos[L_.index(x)] += 1; a['s'] = velho
    k = next(x for x in gentes(E) if alma.de(E, x).get('segredo')); ap(E, *alma._pista(E, EU, k, 'voz')); L_ = alma._nomes_possiveis(E, EU, k); voz = {T.SEGREDOS[y]['familia'] for y in L_}; adulto = {m: {x for x in c if x[0] == 3} for m, c in mist.items()}
    ok = {'a mesma mistura': set(mist[True]) == set(mist[False]) == {(3, 3, 2, True)}, 'houve dos dois': min(sum(c.values()) for c in mist.values()) >= 20, 'em qualquer lugar da lista': len(pos) == 3, 'a voz dá a família': voz == {alma.de(E, k)['segredo']['familia']}}
    meta('A6b', all(ok.values()), f'os nomes, com o gesto verdadeiro e o falso (quantos, diferentes, da família vista, o certo está): {dict(mist[False])} e {dict(mist[True])}; o que faltou: {maus(ok)}')


def a7():
    mau = []; nada = []; S = alma.segredos(); base = mundo(); pop = max({p['lugar'] for p in base['gente'].values() if isinstance(p, dict) and p.get('lugar') in base['lugares']}, key=lambda l: len(gentes(base, l)))
    for i, k in enumerate(S):
        E = copy.deepcopy(base); estado.da_etapa_registra(E); ks = gentes(E, pop); a, b = ks[i % len(ks)], ks[(i + 1) % len(ks)]; cr = next((x for x in alma._aqui(E, pop) if alma.crianca(E['gente'][x])), None); poe(E, a, s=[k, b, cr] if k == 'filho_fora' else [k, b]); prata(E, a, 60); p0 = mercado.prata_do_mundo(E)
        try: ef = alma.sai_ef(E, a, None); ap(E, *ef)
        except SystemExit as x: mau.append((k, str(x)[:120])); continue
        if mercado.prata_do_mundo(E) != p0 or estado.valida(E) or alma.sai_ef(E, a): mau.append((k, (estado.valida(E) or ['prata ou repete'])[0][:120]))
        if len(ef) < 2: nada.append(k)
        if 'noticia' in S[k]['sai'] and not any(f[1] == 'noticias' and (f[4].get('f') or {}).get('m') == 'segredo' for f in ef if len(f) > 4 and isinstance(f[4], dict)): mau.append((k, 'a notícia sem o fato'))
        E['mundo']['oculto'].get(f'alma/vem/{a}') and dia(E, 45)
        if estado.valida(E) or mercado.prata_do_mundo(E) != p0: mau.append((k, 'depois', (estado.valida(E) or ['prata'])[0][:120]))
    fez = []
    for i, k in enumerate(T.DESEJOS):
        E = copy.deepcopy(base); estado.da_etapa_registra(E); ks = gentes(E, pop); a = ks[i % len(ks)]; x = alma.desejo_ef(E, a, k)
        if not x or x[-1][4]['q'][0] != k: continue
        ap(E, *x) if x[-1][4] != alma._a(E['gente'][a]) else None; prata(E, a, 200); p0 = mercado.prata_do_mundo(E)
        try: ef = alma.cumpre_ef(E, a); ap(E, *ef) if ef else None
        except SystemExit as y: mau.append((k, str(y)[:120])); continue
        if ef: fez.append(k)
        if mercado.prata_do_mundo(E) != p0 or estado.valida(E): mau.append((k, (estado.valida(E) or ['prata'])[0][:120]))
    meta('A7', not mau and not nada and len(fez) >= 15, f'{len(S)} segredos saíram (sem efeito nenhum: {nada}); o mundo cumpriu sozinho {len(fez)} desejos dos {len(T.DESEJOS)} neste lugar; defeitos: {mau[:6]}')


ANOS = 5 if CHEIA else 3


def a8():
    """três anos (cinco, com `cheia`), cada um de outra semente: os vazamentos de cada ano (nunca a média), e o pior de tudo o mais"""
    R = [_ano(s) for s in (None, 101, 102, 103, 104)[:ANOS]]; vz = [x['vz'] for x in R]; tc = [x['trocos'] for x in R]; faltou = sorted({y for x in R for y in x['faltou']}); m = statistics.mean(vz)
    cont = [_vazou_por_ano(s) for s in ((7, 8) if CHEIA else (7,))]; ok_v = all(4 <= x <= 6 for x in vz) and all(4 <= x <= 6 for y in cont for x in y)
    meta('A8', not faltou and ok_v and 4 <= statistics.mean(tc) <= 8, f"{ANOS} anos: traições {[x['tr'] for x in R]}, vazamentos {vz} (média {m:.1f}), e, em três anos seguidos, em 364 dias quaisquer {cont}, trocos {tc}, pedidos dos laços {[x['pedidos'] for x in R]}, almas que mudaram {[x['andou'] for x in R]}, linhas na mesa {[x['linhas'] for x in R]}; o que faltou: {faltou}"); return [statistics.mean(x['med'] for x in R)]


def _vazou_por_ano(sem):
    """três anos seguidos do mesmo mundo, só com o que vaza: quantos saíram em cada 364 dias, começando em qualquer dia"""
    E = mundo(); E['relogio']['semente'] = sem; C = [0]
    for _ in range(3 * 364): estado.aplica(E, 'tempo', [['relogio', 6]], texto='um dia'); L._vaza(E); C.append(E['mundo']['oculto'].get('alma/vazou') or 0)
    J = [C[i + 364] - C[i] for i in range(len(C) - 364)]; return sorted(set(J))      # todos os anos que cabem nos três: do dia 1 ao 364, do 2 ao 365...


def _ano(sem):
    E = mundo(); E['relogio']['semente'] = sem or E['relogio']['semente']; Ts = gentes(E)[:3]; l = max((k for k in E['lugares'] if (E['lugares'][k].get('estoque') or {}).get('prata', 0) > 80), key=lambda k: E['lugares'][k]['estoque']['prata']); ap(E, ['estoque', l, 'prata', 'soma', -60], ['pessoa', EU, 'moedas', 'soma', 60])
    for k in Ts: x, y = gente.afeto(E, k, EU); ap(E, ['pessoa', k, f'afeto.{EU}', 'soma', dict(a=75 - x, r=-y)])
    p0 = mercado.prata_do_mundo(E); tv = pior = 0; ped = collections.Counter(); vistos = set(E['mundo'].get('caixa') or {}); lin = []; tot = []; b0 = len(json.dumps(E['mundo']['oculto'])); fav = set()
    for i in range(364):
        estado.aplica(E, 'tempo', [['relogio', 6]], texto='um dia'); q(caixa.virada, E); t = time.process_time(); q(alma.virada, E); t = time.process_time() - t; tot.append(t); (lin.extend(alma.mesa(E)), E.__setitem__('turno', dict(E.get('turno') or {}, n=((E.get('turno') or {}).get('n') or 0) + 1))) if i % 3 == 2 else None      # turnos de 3 dias
        if i % 60 == 20:                                    # o único gesto: ele pede um favor de vez em quando (é o que faz haver troco)
            for k in Ts:
                f = L._papel_favor(E, k)
                if f in ('ouvido', 'leito_calado', 'mao_na_bancada', 'carta_de_nome', 'memoria_certa', 'olho_de_rua') and not sai(L.comando, E, EU, ['favor', k] + ([f'a={Ts[0] if k != Ts[0] else Ts[1]}'] if f == 'olho_de_rua' else [])): break
            else:
                k = Ts[(i // 60) % 3]; v = L.vinc(E, k); v['favor'] = dict(ult=E['relogio']['dia'], devo='', quando=E['relogio']['dia'] + 20) if not v['favor'].get('devo') else v['favor']
        for x, r in (E['mundo'].get('caixa') or {}).items():
            if x not in vistos: vistos.add(x); ks = [f[4].get('k') for z in r['efeitos'].values() for f in z if isinstance(f, list) and len(f) > 4 and isinstance(f[4], dict) and str(f[2]).startswith('alma/letra/')]; ped[ks[0] if ks else 'outro'] += 1
    oc = E['mundo']['oculto']; tr = oc.get('alma/trai_feitas') or []; vz = oc.get('alma/vazou') or 0; med = statistics.mean(tot); nossos = sum(v for k, v in ped.items() if k != 'outro')
    ok = dict(vazou=4 <= vz <= 6, traição=len(tr) <= 1 and all(x['vistos'] >= 2 for x in tr), pedidos=nossos <= 26, prata=mercado.prata_do_mundo(E) == p0, válido=not estado.valida(E), mesa=all(len(x.encode()) <= 250 for x in lin), oculto=len(json.dumps(oc)) - b0 < 60000)
    v = estado.valida(E); v and print('    ', sem, v[:2]); return dict(tr=len(tr), vz=vz, trocos=ped['troco'], pedidos=nossos, andou=sum(1 for p in E['gente'].values() if isinstance(p, dict) and alma._a(p).get('e')), linhas=len(lin), med=med, faltou=maus(ok))


def a9():
    ok = {}; E = mundo(False); f0 = foto(E); alma.virada(E); k = gentes(E)[0]; ok['cala'] = foto(E) == f0 and alma.mesa(E) == [] and alma.de(E, k) == {} and alma.motivo(E, k) == '' and alma.novelos(E, E['gente'][k]['lugar']) == [] and not alma.paga_ef(E, k) and not alma.sabe_ef(E, k, EU) and not alma.desejo_ef(E, k, 'mesa') and not alma.sai_ef(E, k) and alma.pedido(E, k, dict(tipo='segredo')) == '' and 'etapa' in (sai(alma.comando, E, ['entre', k]) or '')
    E = mundo(); ks = gentes(E); k, o = ks[:2]; f0 = foto(E); maus_ = [['entre'], ['entre', 'ninguem'], ['pergunta', k], ['pergunta', k, 'voz'], ['pergunta', k, 'xis'], ['pergunta', k, 'quer', 'jeito=bobo'], ['olha'], ['acusa', k, 'matou'], ['toca', k, 'quer'], ['toca', k, 'teme'], ['cala', k], ['solta', k, o], ['solta', k, k], ['compra', k], ['papel', k, 'cobra'], ['papel', k, 'usa'], ['recebe', k], ['recebe', k, 'volta'], ['cumpre', k], ['cumpre', k, 'medo'], ['cruza', k], ['diz', k, 'xis'], ['novelo', 'lugar_nenhum'], ['novelo', E['gente'][k]['lugar'], 'z', 'x'], ['xis'], ['entre', EU], ['pergunta', k, 'quer', 'conta', 'torto=1'], ['bocas', 'n99999'], ['perdoa', k, 'x', 'y'], ['cena', 'x']]
    r = [(a, sai(alma.comando, E, a)) for a in maus_]; ok['erros limpos'] = all(x for _, x in r); ok['erro não muda nada'] = foto(E) == f0; ruins = [a for a, x in r if not x]
    q(alma.comando, E, ['entre', k]); t = '\n'.join(q(alma.comando, E, ['entre', x]) for x in ks[:12]); d = [alma.de(E, x) for x in ks[:12]]; ok['a tela não entrega'] = not any(x['quer_t'] in t or (x['segredo'] and x['segredo']['t'] in t) or x['teme_t'] in t for x in d); [pagina(E, k, p) for p in ('quer', 'nunca', 'deve', 'teme', 'esconde')]; ap(E, *L.farpa_ef(E, k, 'palavra', 3)); ap(E, *L.farpa_ef(E, k, 'mentira', 3)); ap(E, *L.farpa_ef(E, k, 'tomou', 3)); ok['entre até 8 linhas'] = len(q(alma.comando, E, ['entre', k]).split('\n')) <= 8 and all(p in q(alma.comando, E, ['entre', k]) for p in (alma.de(E, k)['quer_t'],))
    ap(E, *L._linha(E, 'palavra ' * 60)); m = alma.mesa(E); ok['a mesa'] = len(m) == 1 and len(m[0].encode()) <= 250; ok['só o Mestre, 0 byte'] = alma.so_mestre(E) == []; ok['gente.ver'] = 1 <= len(alma._no_ver(E, k)) <= 3
    import tabelas_palavras as TP; sb = set(TP.PALAVRAS['alma']); tds = set(alma.DO_JOGADOR) | set(L.COMANDOS) | set(alma.boca.COMANDOS); ok['as palavras'] = tds == sb
    # a alavanca com as frases de quem lê, e o choque: as três regras, cada uma na hora dela
    F = mundo(); a, b, d = gentes(F)[:3]; [poe(F, x, q=['mesa', None], m=['escuro', None]) for x in (a, b, d)]; av = {x[0]: x for x in L.alavanca(F, a)}; ok['a alavanca fala'] = all(len(x) == 3 for x in av.values()) and av['teme'][2] == alma.de(F, a)['teme_t'] != av['teme'][1] and av['quer'][2] == alma.de(F, a)['quer_t'] != av['quer'][1]
    poe(F, a, s=['matou', b, None]); t1 = L.choque(F, a, b) or ''; ap(F, *alma.sabe_ef(F, a, d)); t2 = L.choque(F, a, d) or ''; ok['é parte do segredo'] = 'há uma coisa entre' in t1 and 'sabe de' not in t1; ok['sabe do segredo'] = f"{F['gente'][d]['nome']} sabe de {F['gente'][a]['nome']}" in t2
    com_alvo = next(x for x, r in T.DESEJOS.items() if (r.get('alvo') or '-') not in ('-', '') and '{alvo' in r['t'] and x not in (T.DESEJOS['mesa'].get('choca') or ()) and 'mesa' not in (r.get('choca') or ())); F = mundo(); poe(F, a, q=[com_alvo, b]); poe(F, b, q=['mesa', None]); ok['o que quer passa por outro'] = 'passa por' in (L.choque(F, a, b) or '')
    c = q(alma.comando, E, ['cena']); ok['a cena'] = 1 <= c.count('\n') <= 6; meta('A9', all(ok.values()), f'{len(maus_)} usos errados, sem sair limpos: {ruins}; o que faltou: {maus(ok)} {sorted(tds ^ sb)}')


def a10(med):
    E = copy.deepcopy(_E); estado.da_etapa_registra(E); f = lambda E: json.dumps({k: v for k, v in E['gente'][EU].items() if k != 'marca'}, sort_keys=True, default=str); f0, p0, n0 = f(E), mercado.prata_do_mundo(E), len(E['gente']); q(etapa_variedade.entra, E, frentes=('alma',)); ok = {'ficha': f(E) == f0, 'prata': mercado.prata_do_mundo(E) == p0, 'gente': len(E['gente']) == n0, 'todos com alma': all(alma._a(E['gente'][k]) for k in alma.gente_viva(E)), 'de novo não faz nada': alma.batiza(E) == {k: alma._a(E['gente'][k]) for k in alma.gente_viva(E)} or not [1 for k in alma.gente_viva(E) if not alma._a(E['gente'][k])], 'virada': med[0] <= 0.02, 'válido': not estado.valida(E)}
    ts = []
    if SAVE: S = copy.deepcopy(SAVE); estado.da_etapa_registra(S); q(etapa_variedade.entra, S, frentes=('alma',)) if not G.vale(S) else None; ok['o save entra'] = not estado.valida(S); [(estado.aplica(S, 'tempo', [['relogio', 6]], texto='um dia'), t := time.process_time(), q(alma.virada, S), ts.append(time.process_time() - t)) for _ in range(28)]; ok['virada no save'] = statistics.mean(ts) <= 0.03; ok['o save segue válido'] = not estado.valida(S)
    meta('A10', all(ok.values()), f'a virada: {med[0]*1000:.1f} ms por dia no mundo da prova' + (f', {statistics.mean(ts)*1000:.1f} ms na cópia do save' if ts else '') + f'; o que faltou: {maus(ok)}')


def a11():
    ok = {}; E = mundo(); ks = gentes(E); k = next(x for x in ks if any(y in ks for y in gente.parentes(E, x))); h = next(y for y in sorted(gente.parentes(E, k)) if y in ks); o = next(x for x in ks if x not in (k, h)); poe(E, k, s=['irmao', o], d=['prata', o, 30]); y = copy.deepcopy(alma._a(E['gente'][h])); y.pop('d', None); ap(E, ['pessoa', h, 'marca.alma', 'poe', y]); ap(E, ['mundo', 'oculto', 'alma/papeis', 'poe', [k]], ['mundo', 'oculto', f'promessa/{k}', 'poe', dict(k='mesa', dia=1, ate=999)], ['mundo', 'oculto', f'alma/pavio/{k}', 'poe', 1], *alma._muda(E, k, d=EU))
    ps = [x for x in sorted(gente.parentes(E, k)) if x != h]; [ap(E, ['pessoa', x, 'marca.alma', 'poe', dict(alma._a(E['gente'][x]), d=['nome', o, None])]) for x in ps if alma._a(E['gente'][x]) and not alma._a(E['gente'][x]).get('d')]
    E['gente'][k]['estado'] = 'morto'; q(alma._morreu, E, k); oc = E['mundo']['oculto']; ok['o segredo passa'] = o in alma._sabem(E['gente'][k]); ok['a dívida passa'] = (alma.de(E, h)['deve'] or {}).get('a') == EU and oc.get('alma/papeis') == [h]; ok['o que corria acaba'] = f'promessa/{k}' not in oc and f'alma/pavio/{k}' not in oc
    H = o; ef = alma._herda(E, EU, H); ap(E, *ef); ok['o papel vai ao herdeiro'] = alma.de(E, h)['deve']['a'] == H
    E = mundo(); ks = gentes(E); m = {x: dict(tipo='segredo', ate=999, paga=0) for x in ks[:6]}; E['gente'][EU].setdefault('marca', {})['missoes'] = m; f = [alma.pedido(E, x, m[x]) for x in m]; ok['os pedidos diferem'] = len(set(f)) == 6 and all(f) and f == [alma.pedido(E, x, m[x]) for x in m]
    E = mundo(); c = alma._sm()['CHAMADO']; onde = next(l for l, x in E['lugares'].items() if x.get('tipo') == 'ermo'); k = gentes(E)[0]; poe(E, k, s=[alma.reservado(), None]); velho = dict(c); c['onde'] = onde; ap(E, ['mundo', 'oculto', c['conta'], 'poe', c['acima']]); alma._parte(E); a = estado.fora(E, k); ap(E, ['mundo', 'oculto', c['conta'], 'poe', c['acima'] + 1]); alma._parte(E); ok['o chamado do Mestre'] = not a and sum(1 for x in E['gente'].values() if isinstance(x, dict) and ((x.get('marca') or {}).get('some') or {}).get('alma') == 2) == 1 and not estado.valida(E); c.update(velho)
    if SAVE and alma._do_save(SAVE): S = copy.deepcopy(SAVE); G.vale(S) or S['mundo'].setdefault('oculto', {}).__setitem__(G.MARCO, 1); a, b = (alma.pedido(S, x, dict(tipo='segredo')) for x in T.PEDIDO_DE); ok['os dois do save'] = a != b and bool(a) and bool(b)
    meta('A11', all(ok.values()), f'o que faltou: {maus(ok)}')


def cerca(E, dias=10):
    """ele só faz isto: 4 blocos acordado e 2 na cama, `dias` vezes. Primeiro, de frente, a quem já tem pista; depois a boca de quem mais sabe. Devolve (segredos sabidos, segredos do lugar)"""
    import corpo, re
    eu = estado.eu(E); g = E['gente']; lid = g[eu]['lugar']; t = lambda: E['relogio']['dia'] * 6 + E['relogio']['bloco']; sab = lambda k: alma.sabe_parte(E, eu, k, 'esconde'); com = [k for k in gentes(E, lid) if alma.de(E, k).get('segredo') and not sab(k)]
    ks = alma._aqui(E, lid); ouve = {k for k in ks if g[k].get('papel') == 'taverneiro' or alma.crianca(g[k]) or alma.de(E, k)['teme'] == 'sonho'}; ks = sorted(ks, key=lambda k: k not in ouve); estado.aplica(E, 'tempo', [['relogio', 6 - E['relogio']['bloco']]], texto='amanhece')
    def faz(*a):                                            # o jeito de maior chance, com o `conta` antes
        c = {}
        for j in ('manso', 'firme'):
            with contextlib.suppress(SystemExit): c[j] = int((re.search(r'(\d+)%', cmd(E, 'pergunta', *a, f'jeito={j}', 'conta')) or [0, 100])[1])
        if c: j = max(c, key=c.get); sai(cmd, E, 'pergunta', *a, f'jeito={j}', 'conta') or sai(cmd, E, 'pergunta', *a, f'jeito={j}')
    for d in range(dias):
        fim = t() + 4
        for k in com:
            if t() < fim and alma.pistas(E, eu, k) and not sab(k): faz(k, 'esconde')
        for i, k in enumerate(ks):
            falta = [x for x in com if x != k and not alma.pistas(E, eu, x) and (k in ouve or k in alma._sabem(g[x]))]
            if t() < fim and falta: faz(k, 'voz', f'de={falta[(i + d) % len(falta)]}')
        if t() < fim: estado.aplica(E, 'tempo', [['relogio', fim - t()]], texto='o resto do dia')
        for _ in range(2): estado.aplica(E, 'dormir', corpo.bloco(E, eu, 'nada', 'cama') + [['relogio', 1]], onde=lid, quem=[eu], texto='dorme')
    return sum(map(sab, com)), len(com)


def a12():
    ok = {}; tot = []
    for sem in (3, 4): _R.seed(sem); tot.append(cerca(mundo()))
    ok['no máximo um quarto'] = all(a <= b / 4 for a, b in tot); sv = []
    if SAVE:                                                # e com o personagem do save, que é forte, na praça dele: os três cercos somados
        S = copy.deepcopy(SAVE); G.vale(S) or q(etapa_variedade.entra, S, frentes=('alma',))
        for sem in (1, 2, 3): _R.seed(sem); E = copy.deepcopy(S); estado.da_etapa_registra(E); sv.append(cerca(E))
        ok['um quarto, na cópia do save'] = sum(a for a, _ in sv) <= sum(b for _, b in sv) / 4
    E = mundo(); k = next(x for x in gentes(E) if alma.de(E, x).get('segredo')); f0 = foto(E); ok['sem pista, não'] = 'uma pista' in (sai(cmd, E, 'pergunta', k, 'esconde') or '') and foto(E) == f0; pagina(E, k, 'sinal'); t = cmd(E, 'pergunta', k, 'esconde', 'conta'); ok['o preço do não, na tela'] = f'{T.NEGA} dias' in t and '1 bloco' in t
    velho = secrets.randbelow; secrets.randbelow = lambda n: 0; b0 = E['relogio']['bloco']; t = cmd(E, 'pergunta', k, 'esconde'); secrets.randbelow = velho; ok['gasta 1 bloco'] = E['relogio']['bloco'] == b0 + 1; ok['no mesmo dia, o mesmo não'] = 'já disse que não' in (sai(cmd, E, 'pergunta', k, 'esconde', 'conta') or ''); pula(E, 1); f0 = foto(E); ok['o não fecha'] = 'não torna a ouvir' in t and 'já disse que não' in (sai(cmd, E, 'pergunta', k, 'esconde', 'conta') or '') and foto(E) == f0 and sai(cmd, E, 'pergunta', k, 'quer', 'conta') is None
    dia(E, T.NEGA - 2); ok['até o dia dito'] = 'já disse que não' in (sai(cmd, E, 'pergunta', k, 'esconde', 'conta') or ''); dia(E, 2); ok['e reabre'] = sai(cmd, E, 'pergunta', k, 'esconde', 'conta') is None and f'alma/nega/{k}' not in E['mundo']['oculto']
    E = mundo(); ks = [x for x in gentes(E) if alma.de(E, x).get('segredo') and not alma.de(E, x)['segredo']['solto']][:6]; [(pagina(E, x, 'esconde'), cmd(E, 'cala', x)) for x in ks]; n0 = sum(1 for x in ks if f'paga/{x}' in E['mundo']['oculto']); [dia(E) for _ in range(T.CALA_DIAS + 1)]
    ok['calar rende a três'] = n0 == 0 and sum(1 for x in ks if (E['mundo']['oculto'].get(f'paga/{x}') or {}).get('k') == 'segredo') == T.CALA_PAGAS and sum(any('não contou' in m['o_que'] for m in E['gente'][x]['memoria']) for x in ks) > T.CALA_PAGAS
    # a chance na tela
    E = mundo(); k, o = gentes(E)[:2]; f0 = foto(E); t = cmd(E, 'pergunta', k, 'voz', f'de={o}', 'conta'); ok['a boca do outro'] = f'{T.VOZ_AVISA:.0%}' in t and '1 bloco' in t; E = mundo(); vis = set()
    for x in gentes(E)[:12]: vis.add(cmd(E, 'olha', x, 'conta').split(':', 1)[1].split('(')[0])
    ok['o olhar não diz o peso'] = len(vis) == 1; ok['e não gasta'] = foto(E) == foto(mundo()); import teste, re; x = gentes(E)[0]; lo, hi = (int(z) / 100 for z in re.findall(r'(\d+)%', next(iter(vis)))[:2]); at = E['gente'][EU]['atributos']; qual = max(('Percepção', 'Empatia'), key=lambda a: at.get(a, 0))
    fr = [sum(teste.rola(E, 'x', qual, T.OLHA_CD + T.OLHA_PESO * w, quem=EU)['passou'] for _ in range(1500)) / 1500 for w in (3, 1)]; ok['a do olhar é a que rola'] = abs(fr[0] - lo) < .04 and abs(fr[1] - hi) < .04
    m = next(x for x in gentes(E) if E['gente'][x].get('sexo') == 'f' or alma._g(E['gente'][x], 'ele') == 'ela'); ok['Ele vira Ela'] = alma._g(E['gente'][m], 'Ele anda com você. O que ele cobra: poupá-lo.') == 'Ela anda com você. O que ela cobra: poupá-la.'
    meta('A12', all(ok.values()), f'perguntando a todos por 10 dias: {tot} segredos, e na cópia do save {sv}; o olhar: {lo:.0%} a {hi:.0%} na tela, {fr[0]:.0%} e {fr[1]:.0%} no dado; o que faltou: {maus(ok)}')


if __name__ == '__main__':
    so = set(sys.argv[1:]) - {'cheia'}; quer = lambda n: not so or n in so; med = (0, 0, 0)
    for n, f in (('A1', a1), ('A2', a2_a3), ('A4', a4), ('A5', a5), ('A6', a6), ('A6b', a6b), ('A7', a7)): quer(n) and f()
    if quer('A8') or quer('A10'): med = a8()
    for n, f in (('A9', a9), ('A10', lambda: a10(med)), ('A11', a11), ('A12', a12)): quer(n) and f()
    print(('TUDO CERTO' if not ERROS else f'FALHOU: {ERROS}') + f' ({time.time() - T0:.0f} s, {time.process_time():.0f} de processador)'); sys.exit(1 if ERROS else 0)
