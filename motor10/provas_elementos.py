#!/usr/bin/env python3
"""provas_elementos.py: A ETAPA DA VARIEDADE, ÁREA 7: A PROVA DA CONTA DO ELEMENTO, DO CHÃO, DO CÉU, DOS LUGARES QUE PUXAM, DA PORTA E DA ENTRADA (elementos.py; o desenho 07_magia.md, 17).      (variedade)
O corte, os feitiços novos, o resto e as obras têm a prova deles: provas_elementos_var.py.

As metas, escritas ANTES de rodar:
  EL1 A IGUALDADE: sem S['var'] a luta de magia sai igual, dado por dado, com o módulo ou sem ele; com S['var'] e sem chão nem céu, a conta não muda feitiço nenhum que ninguém ajuda.
  EL2 A CONTA: chão, céu, roupa, combinação e fera, juntos, nunca passam de 1,5 nem descem de 0,5; o come-magia segue zero; o feitiço de pão não muda.
  EL3 CADA CHÃO (11), CADA CÉU (7), CADA ROUPA (3 e a malha) faz o que a tabela diz, tem a resposta que diz, e o cenário nunca tira mais de 20% de um corpo por vez (8% do chefe).
  EL4 O LUGAR: puxa vence o habitat que engole; o que cada um estraga; surdo e fechado, na luta e fora dela.
  EL5 ONDE: o mesmo mago, chão que puxa contra chão que engole: 6 a 14 pontos. O que é mal lançado (o gás com os seus por perto) o robô lança em menos de 5% das vezes.
  EL6 A FREQUÊNCIA: 400 lutas de quem lança, com a gente do mundo; contam as em que alguém lançou: o chão ou o céu fala em 25% a 40% delas, e nenhuma coisa que eles fazem responde por mais de um quarto.
  EL7 A TELA: nada nomeia essência que ninguém da mesa tem; sem página é "?"; a primeira vez diz a regra e abre a página; a luta salva e reaberta segue igual; S['el'] até 1 KB.
  EL8 O MUNDO: 364 dias, 10 mundos: um lugar acorda de 0 a 3 vezes por ano sem o jogador; estado válido; nenhuma prata nasce; a virada até 8 ms.
  EL9 A PORTA: o peso, o lastro, o contrapeso, a semana, a marca; nada nasce nem some; as recusas não gastam.
  EL10 A ENTRADA: a ficha do jogador não muda; os três recados pela fila; o segredo não sai em tela nem em evento que o jogador lê.
  EL11 COMO O JOGADOR: centenas de comandos de verdade num mundo em pasta temporária, gravando e com o relógio andando: nenhuma exceção, estado válido.
Uso: python3 provas_elementos.py [el1 .. el11]      sem nada: tudo (até 60 s)"""
import copy, io, json, os, random, sys, tempfile, time
from contextlib import redirect_stdout

RAIZ = os.path.dirname(os.path.abspath(__file__)); sys.dont_write_bytecode = True; sys.path.insert(0, RAIZ); os.chdir(RAIZ)
_TMP = tempfile.TemporaryDirectory(prefix='provas_elementos_'); os.environ['MOTOR10_MUNDO'] = _TMP.name
import secrets
_R = random.Random(707); secrets.randbelow = lambda n: _R.randrange(n); secrets.choice = lambda s: s[_R.randrange(len(s))]

import ganchos as G, luta as L, magia as MG, bichos, tabelas as T, tabelas_magia as TM, tabelas_mundo as M
from pessoas import padrao, veste
G.carrega()
import elementos as X, tabelas_elementos as TL

RES = {}


def diz(nome, ok, mais=''): RES[nome] = bool(ok); print(('ok     ' if ok else 'FALHA  ') + nome + (f'   {mais}' if mais != '' else ''), flush=True)
def g(nm, fam='espada', mat='malha', nv=50, c=2, **k): return veste(padrao(nm, nv, **k), arma=(fam, c), armadura=(mat, c) if mat and mat != 'pano' else None, escudo=c if T.FAMILIAS[fam]['maos'] == 1 else None)
def mago(nm, fs, trad='arcano', nv=50, c=2, mat=None, molde='mago'):
    return veste(padrao(nm, nv, molde=molde, maestria={'cajado': 2, trad: T.maestria_tipica(nv)}, feiticos=list(fs), tradicao=trad), armadura=(mat, c) if mat else None, foco=('cajado', c), amuleto=c)


def cena(a=None, b=None, sem=3, inicio='colado', var=True, tempo=(), **el):
    L.semente(sem); S = L.nova(a or [mago('Ana', ['lança-de-fogo'])], b or [g('Gil')], quieto=False, var=var, inicio=inicio, tempo=list(tempo)); S['r'] = 1; S['comecou'] = True
    if el and var: X.arma(S, **el)
    return S
def nm(S, *n): return [L.por_nome(S, x) for x in n]
def solta(S, quem, k, alvo=None, vezes=1):
    """o feitiço sai com a mão certa (o dado de quem lança é o maior): o que se prova é o depois"""
    f = L.por_nome(S, quem); f['mana'] = f['mana_max'] = 99
    j = MG.jogada; MG.jogada = lambda *a, **q: dict(j(*a, **q), total=999, crit=False, falha=False)
    try:
        for _ in range(vezes): MG.resolve(S, f, k, alvo); G.avisa('luta.lancou', S, f, k, L.por_nome(S, alvo) if alvo else None)
    finally: MG.jogada = j
def fecha(S, n=1):
    for _ in range(n): G.avisa('luta.fecha_rodada', S); S['r'] += 1
def disse(S, t): return any(t in x for x in S['log'])
def conta(S, k, a, e, d=1000): S.pop('_cx', None); return G.passa('luta.feitico', d, S, a, e, k, MG.ess_de(k))


# ---------- EL1 e EL2 ----------
def el1():
    lutas = [([mago('Ana', ['lança-de-fogo', 'raio', 'seta']), g('Rui')], [g('Gil'), mago('Leo', ['estilhaço', 'medo'])]), ([mago('Ana', ['cura', 'castigo'], 'fé', molde='clérigo')], [bichos.bicho('lobo'), bichos.bicho('lobo', nome='outro lobo')])]
    ok = True; mexe = 0
    for a, b in lutas:
        for sd in range(30):
            r = []
            for q in (0, 1):
                L.semente(sd); S = L.nova(copy.deepcopy(a), copy.deepcopy(b), quieto=False, inicio='longe' if sd % 2 else 'perto', tempo=['chuva'] if sd % 3 == 0 else [])
                if q: S['el'] = dict(chao='brejo', aberto=True)      # sem S['var'], nem o que está escrito se lê
                L.corre(S); S.pop('el', None); r.append(json.dumps([S['log'], S['fim'], [(f['nome'], f['pv'], f.get('mana')) for f in S['L']]], ensure_ascii=False))
            ok &= r[0] == r[1] and 'el' not in json.loads(r[0]); mexe += 1
    diz('EL1 sem a marca da etapa a luta sai igual, dado por dado', ok, f'{mexe} lutas')
    S = cena(a=[mago('Ana', ['lança-de-fogo', 'seta'])]); a, e = nm(S, 'Ana', 'Gil'); diz('EL1 sem chão nem céu, a conta não muda nada', conta(S, 'lança-de-fogo', a, e) == 1000 and conta(S, 'seta', a, e) == 1000)


def el2():
    r = []; piores = [9, 0]; gelo = {}
    S = cena(a=[mago('Ana', ['lança-de-fogo', 'raio', 'estilhaço', 'rajada', 'seta', 'castigo'])])
    for ch in TL.CHAO:
        for ceu in (['sol'], ['inverno'], ['lua'], []):
            for tempo in ([], ['chuva'], ['vento'], ['neblina'], ['escuro']):
                for mat in ('placa', 'malha', 'couro', 'pano'):
                    for cx in ([1, 1], [1.3, 1], [1.3, 0.5], [1, 0.35], [1.35 * 1.3, 1]):
                        for k in ('lança-de-fogo', 'raio', 'estilhaço', 'castigo'):
                            S['el'] = {}; S['tempo'] = list(tempo); X.arma(S, chao=ch, ceu=ceu); a, e = nm(S, 'Ana', 'Gil'); e['partes']['tronco']['material'] = mat; e['bicho'] = False; S['_cx'] = list(cx)
                            x = X._conta(1000 * cx[0] * cx[1], S, a, e, k, MG.ess_de(k)) / 1000; piores = [min(piores[0], x), max(piores[1], x)]
    diz('EL2 tudo junto fica entre 0,5 e 1,5', piores[0] >= 0.4999 and piores[1] <= 1.5001, [round(x, 3) for x in piores])
    S['_cx'] = [1, 0]; diz('EL2 o come-magia segue zero', X._conta(0, S, a, e, 'raio', 'raio') == 0)
    S['el'] = {}; X.arma(S, chao='rio', ceu=['sol']); diz('EL2 o feitiço de pão não muda', conta(S, 'seta', a, e) == 1000 and X.ess('seta') is None and X.ess('juízo') is None)
    falta = [k for k in T.FEITICOS if k not in TL.SEM and not X.ess(k) and not k.startswith('_') and T.FEITICOS[k].get('grau', 0) and not T.FEITICOS[k].get('base')]; diz('EL2 todo feitiço de grau tem essência, menos os de pão', not falta, falta)
    # a combinação e a fera entram na mesma conta, na luta de verdade
    S = cena(tempo=['chuva'], a=[mago('Ana', ['raio'])], b=[g('Gil', mat='placa')], chao='campo'); a, e = nm(S, 'Ana', 'Gil'); sp = MG.ficha('raio'); vz = MG._combina(S, e, sp)[0]; x = G.passa('luta.feitico', 1000 * vz, S, a, e, 'raio', 'raio'); diz('EL2 a combinação e a placa param em 1,5', abs(x - min(1.5, 1.15 * vz) * 1000) < 1 and '_cx' not in S, x)
    b = bichos.bicho('javali'); S = cena(b=[b], chao='rio'); a, e = S['L'][0], S['L'][1]; r = [conta(S, k, a, e) for k in ('lança-de-fogo', 'raio', 'estilhaço')]; diz('EL2 com a fera, dentro do teto', all(499 <= x <= 1501 for x in r), [round(x) for x in r])


# ---------- EL3 ----------
def el3():
    R = {}
    S = cena(b=[g('Gil'), g('Leo')], chao='brejo'); a, e, o = nm(S, 'Ana', 'Gil', 'Leo'); p0 = a['pv'], o['pv']; solta(S, 'Ana', 'lança-de-fogo', 'Gil'); R['brejo: o gás pega os dois lados'] = a['pv'] < p0[0] and o['pv'] < p0[1] and disse(S, 'GÁS'); R['brejo: nunca mais de 20%'] = p0[0] - a['pv'] <= a['pvmax'] * .2 + 1 and p0[1] - o['pv'] <= o['pvmax'] * .2 + 1
    p1 = o['pv']; S['r'] += 1; solta(S, 'Ana', 'lança-de-fogo', 'Gil'); R['brejo: uma vez só, e o fogo passa a ser engolido'] = o['pv'] == p1 and X._chao_faz(S, a, 'lança-de-fogo', 'fogo')[0] == -1; R['brejo: a página'] = 'ess/fogo@brejo' in S['el']['viu']
    S = cena(b=[g('Gil'), g('Leo')], chao='brejo', tempo=['vento'], vento='A'); fecha(S, 2); p0 = L.por_nome(S, 'Leo')['pv']; solta(S, 'Ana', 'lança-de-fogo', 'Gil'); R['brejo, resposta: duas rodadas de vento levam o gás'] = L.por_nome(S, 'Leo')['pv'] == p0
    S = cena(b=[g('Gil'), g('Leo')], chao='brejo', tempo=['chuva']); p0 = L.por_nome(S, 'Leo')['pv']; solta(S, 'Ana', 'lança-de-fogo', 'Gil'); R['brejo, resposta: a chuva'] = L.por_nome(S, 'Leo')['pv'] == p0
    S = cena(chao='floresta', b=[g('Gil', mat='malha')]); e = nm(S, 'Gil')[0]; solta(S, 'Ana', 'lança-de-fogo', 'Gil'); x = str(e['x']); R['floresta: a casa arde 3 rodadas'] = S['el']['acesa'] == {x: 3}; e['filetes'] = []; fecha(S); R['floresta: quem acaba a rodada nela pega fogo'] = any(q[2] == 'fogo' for q in e['filetes']); solta(S, 'Ana', 'lança-de-fogo', 'Gil'); R['floresta: dois fogos, e a mata vai'] = S['el']['fogos'] == 2; solta(S, 'Ana', 'limpar', 'Gil'); R['floresta, resposta: a água desfaz'] = not S['el']['fogos'] and not S['el'].get('acesa')
    S = cena(chao='floresta', tempo=['vento'], vento='B'); e = nm(S, 'Gil')[0]; solta(S, 'Ana', 'lança-de-fogo', 'Gil'); fecha(S); R['o vento leva a casa que arde'] = list(S['el']['acesa']) == [str(e['x'] + 1)]
    S = cena(a=[mago('Ana', ['raio'])], b=[g('Gil'), bichos.bicho('grifo')], chao='campo'); e = S['L'][2]; p0 = e['pv']; solta(S, 'Ana', 'raio', 'Gil'); R['campo: o raio vai em quem voa'] = 'voa' in e['tracos'] and e['pv'] < p0 and nm(S, 'Gil')[0]['pv'] == nm(S, 'Gil')[0]['pvmax']; e['tracos'].remove('voa'); p0 = nm(S, 'Gil')[0]['pv']; solta(S, 'Ana', 'raio', 'Gil'); R['campo, resposta: descer'] = nm(S, 'Gil')[0]['pv'] < p0
    S = cena(a=[mago('Ana', ['tremor'])], b=[g('Gil'), g('Leo')], chao='serra', inicio='perto'); e, o = nm(S, 'Gil', 'Leo'); o['x'] = e['x']; S['fila'] = ['Leo']; x0 = o['x']; X._forte(S, nm(S, 'Ana')[0], e['x'], 'tremor', 'terra', 3, 5, 'x'); R['serra: quem já agiu apanha, quem não agiu sai'] = e['pv'] < e['pvmax'] and o['pv'] == o['pvmax'] and o['x'] != x0
    S = cena(chao='caverna'); a, e = nm(S, 'Ana', 'Gil'); solta(S, 'Ana', 'faísca', 'Gil', 3); f0 = e['fol'], a['fol']; fecha(S); R['caverna: no terceiro fogo falta o ar aos dois lados'] = (e['fol'], a['fol']) == (f0[0] - 1, f0[1] - 1); solta(S, 'Ana', 'rajada', 'Gil'); f0 = e['fol']; fecha(S); R['caverna, resposta: o vento devolve o ar'] = e['fol'] == f0
    S = cena(chao='caverna', a=[mago('Ana', ['palavra-verdadeira', 'afugentar'])], b=[bichos.bicho('lobo')]); solta(S, 'Ana', 'afugentar', S['L'][1]['nome']); R['caverna: o eco fica à espera'] = bool(S['el'].get('eco')); fecha(S, 2); R['caverna: e volta uma vez'] = disse(S, 'O ECO VOLTA') and not S['el'].get('eco')
    S = cena(chao='ruína', a=[mago('Ana', ['praga'], 'pacto', molde='bruxa')]); n = len(S['L']); X._forte(S, nm(S, 'Ana')[0], 1, 'praga', 'podridão', 3, 0, 'x'); R['ruína: um morto se levanta contra quem lançou'] = len(S['L']) == n + 1 and S['L'][-1]['lado'] == 'B'; X._forte(S, nm(S, 'Ana')[0], 1, 'praga', 'podridão', 3, 0, 'y'); R['ruína: uma vez por luta'] = len(S['L']) == n + 1
    S = cena(chao='ruína'); n = len(S['L']); solta(S, 'Ana', 'luz'); X._forte(S, nm(S, 'Ana')[0], 1, 'praga', 'podridão', 3, 0, 'x'); R['ruína, resposta: luz antes'] = len(S['L']) == n
    S = cena(chao='povoado'); S['el']['telhado'] = [1, 'arde', 'Ana']; fecha(S, 4); R['povoado: em 4 rodadas a casa se perde'] = S['el']['telhado'][1] == 'perdida'
    S = cena(chao='povoado', vizinhos=2); S['el']['telhado'] = [1, 'arde', 'Ana']; fecha(S, 2); R['povoado: dois vizinhos que gostam de você, duas rodadas a menos de fogo'] = S['el']['telhado'][1] == 'perdida'
    S = cena(chao='povoado'); S['el']['telhado'] = [1, 'arde', 'Ana']; solta(S, 'Ana', 'limpar', 'Gil'); fecha(S, 4); R['povoado, resposta: a água apaga'] = S['el']['telhado'][1] == 'apagou'
    S = cena(chao='oficina'); a, e = nm(S, 'Ana', 'Gil'); d0 = conta(S, 'lança-de-fogo', a, e); e['el_dono'] = True; S['r'] = 2; d1 = conta(S, 'lança-de-fogo', a, e); d2 = conta(S, 'lança-de-fogo', a, e); R['oficina: metade, uma vez por rodada'] = abs(d1 * 2 - d0) < 2 and d2 == d0; solta(S, 'Ana', 'limpar', 'Gil'); S['r'] = 3; R['oficina, resposta: apagar a forja'] = conta(S, 'lança-de-fogo', a, e) == d0
    S = cena(a=[mago('Ana', ['rajada'])], b=[g('Gil')], chao='rio', inicio='perto'); T0 = cena(a=[mago('Ana', ['rajada'])], b=[g('Gil')], inicio='perto'); [solta(q, 'Ana', 'rajada', 'Gil') for q in (S, T0)]; R['rio: 1 casa a mais'] = abs(nm(S, 'Gil')[0]['x']) - abs(nm(T0, 'Gil')[0]['x']) == 1
    S = cena(a=[mago('Ana', ['aguaceiro', 'limpar'], 'arcano')], chao='rio'); a = nm(S, 'Ana')[0]; R['rio: o aguaceiro custa 1 a menos'] = MG.custo(a, 'aguaceiro') == T.FEITICOS['aguaceiro']['mana'] - 1
    S = cena(a=[mago('Ana', ['praga', 'sangria'], 'pacto', molde='bruxa')], chao='santuário'); a = nm(S, 'Ana')[0]; a['divida'] = 0; kp = next(k for k in T.FEITICOS if T.FEITICOS[k]['de'] == 'pacto' and T.FEITICOS[k]['grau'] == 2); X._lancou(S, a, kp, None); R['santuário: a dívida em dobro'] = a['divida'] > 0; e = nm(S, 'Gil')[0]; e['estado'] = 'caido'; e['morte'] = [0, 2]; fecha(S); R['santuário: ninguém morre de sangrar'] = e['morte'][0] == 3 and e['estado'] == 'caido'
    S = cena(chao='neve', b=[g('Gil', mat='malha')]); e = nm(S, 'Gil')[0]; solta(S, 'Ana', 'faísca', 'Gil'); R['neve: o fogo derrete a casa'] = S['el'].get('gela') == [e['x'], 2] and X._molhado(S, e); fecha(S, 2); R['neve: e gela na rodada seguinte'] = bool((e.get('rx') or {}).get('preso')) and not S['el'].get('gela')
    S = cena(chao='neve'); e = nm(S, 'Gil')[0]; solta(S, 'Ana', 'faísca', 'Gil'); e['x'] += 3; fecha(S, 2); R['neve, resposta: andar'] = not (e.get('rx') or {}).get('preso')
    # o céu
    S = cena(tempo=['neblina'], aberto=True, inicio='longe'); R['neblina: até 4 casas'] = X.alcance(S, 'lança-de-fogo') == 4 and MG._ate(S, 'lança-de-fogo', 8) == 4; a, e = nm(S, 'Ana', 'Gil'); solta(S, 'Ana', 'lança-de-fogo', 'Gil'); R['neblina: longe demais, não acha em quem'] = e['pv'] == e['pvmax']; e['x'] = a['x'] + 4; solta(S, 'Ana', 'lança-de-fogo', 'Gil'); R['neblina: quem lança se mostra ao tiro'] = X._fixo(S, e, 'acerto', dict(distancia=True), a) == TL.VISTO and X._fixo(S, e, 'acerto', dict(distancia=False), a) == 0
    S = cena(tempo=['chuva'], aberto=True); R['chuva: som até 4 casas, fogo não'] = X.alcance(S, 'afugentar') == 4 and X.alcance(S, 'lança-de-fogo') == 99; X.acende(S, 1, 3); fecha(S); R['chuva: apaga a casa'] = not S['el'].get('acesa')
    S = cena(tempo=['escuro'], aberto=True); a, e = nm(S, 'Ana', 'Gil'); solta(S, 'Ana', 'lança-de-fogo', 'Gil'); R['noite: a luz mostra quem lançou'] = a.get('el_visto') == 2; e['tracos'].append('noturno'); sp = dict(tipo='poe', poe='cego', dur=2); R['noite: cega 1 a mais quem vê no escuro'] = (X.pegou(S, a, e, 'clarão', sp) or {}).get('dur') == 3
    S = cena(aberto=True, ceu=['sol'], sol='B'); a, e = nm(S, 'Ana', 'Gil'); R['sol: cega 1 a mais quem o tem na cara'] = (X.pegou(S, a, e, 'clarão', sp) or {}).get('dur') == 3 and X.pegou(S, e, a, 'clarão', sp) is None
    S = cena(aberto=True, ceu=['inverno'], a=[mago('Ana', ['névoa'])]); a, e = nm(S, 'Ana', 'Gil'); solta(S, 'Ana', 'limpar', 'Gil'); x = e['x']; S['r'] = 2; q = []
    for i in range(40): e['x'] = x; e['chao'] = False; e.pop('el_gelo', None); L.semente(i); q.append(X._pisou(S, e, x - 1))
    R['inverno: a água vira gelo, e quem pisa pode cair'] = any(q) and S['el'].get('gelo') == [x, 2]
    S = cena(tempo=['escuro'], aberto=True, ceu=['lua'], a=[mago('Ana', ['ler', 'medo'], 'pacto', molde='bruxa')], b=[g('Gil'), g('Leo')]); a, e, o = nm(S, 'Ana', 'Gil', 'Leo'); v = {'n': 0}; j = MG.jogada; MG.jogada = lambda *q, **w: (v.__setitem__('n', v['n'] + 1), dict(j(*q, **w), total=-99 if v['n'] == 1 else 999, crit=False, falha=False))[1]
    try: MG.resolve(S, a, 'medo', 'Gil')
    finally: MG.jogada = j
    R['lua: o medo que falha pega em outro'] = disse(S, 'A lua') or disse(S, 'a lua cheia') and v['n'] == 2 and '_vivo' not in S
    # a roupa
    S = cena(a=[mago('Ana', ['raio'])], b=[g('Gil', mat='placa'), g('Leo', mat='malha')], chao=None, aberto=True); e, o = nm(S, 'Gil', 'Leo'); p0 = o['pv']; solta(S, 'Ana', 'raio', 'Gil'); R['placa: o raio salta para o ferro ao lado'] = o['pv'] < p0; S['r'] = 5; e['el_forro'] = True; p0 = o['pv']; solta(S, 'Ana', 'raio', 'Gil'); R['placa, resposta: couro cru por dentro'] = o['pv'] == p0
    S = cena(b=[g('Gil', mat='placa')], aberto=True); e = nm(S, 'Gil')[0]; e['pv'] = e['pvmax'] = 99999; f0 = e['fol']; solta(S, 'Ana', 'lança-de-fogo', 'Gil'); R['placa: sob fogo, 1 de fôlego'] = e['fol'] == f0 - 1
    S = cena(b=[g('Gil', mat='pano')], aberto=True); e = nm(S, 'Gil')[0]; e['pv'] = e['pvmax'] = 99999; solta(S, 'Ana', 'lança-de-fogo', 'Gil'); R['pano: o primeiro fogo fica ardendo, mesmo sem ferida'] = any(q[2] == 'fogo' for q in e['filetes'])
    import estados_var as EV
    for m, n in (('couro', 3), ('pano', 1), ('malha', 2)): S = cena(b=[g('Gil', mat=m)], aberto=True); e = nm(S, 'Gil')[0]; EV.poe(S, e, 'encharcado', 2, 'Ana'); X._rx_ajusta(S, e); X._rx_ajusta(S, e); R[f'{m}: o molhado dura {n}'] = e['rx']['encharcado'][0] - e.get('turnos_n', 0) == n
    for k, v in R.items(): diz('EL3 ' + k, v)


# ---------- EL4 ----------
def el4():
    R = {}
    S = cena(chao='ruína', lugar=['vida'], a=[mago('Ana', ['seiva', 'praga'])]); a = nm(S, 'Ana')[0]; R['o lugar que puxa vence o habitat que engole'] = X._chao_faz(S, a, 'seiva', 'vida')[0] == 1 and X._chao_faz(S, a, 'praga', 'podridão')[0] == -1
    S = cena(lugar=['som'], forte=True); a, e = nm(S, 'Ana', 'Gil'); R['a boca que devolve puxa 1,25'] = X.fator(S, a, e, 'x', 'som')[0] == 1.25
    S = cena(lugar=['água']); a = nm(S, 'Ana')[0]; R['água: o fogo custa 1 a mais'] = MG.custo(a, 'lança-de-fogo') == T.FEITICOS['lança-de-fogo']['mana'] + 1
    S = cena(lugar=['sangue'], a=[mago('Ana', ['cura'], 'fé', molde='clérigo')]); a = nm(S, 'Ana')[0]; a['pv'] = 5; a['sangra'] = [3, 3]; solta(S, 'Ana', 'cura', 'Ana'); R['sangue: a cura estanca e não fecha'] = a['pv'] == 5 and not a['sangra']
    S = cena(lugar=['espinho'], a=[mago('Ana', ['passo-curto'])]); a = nm(S, 'Ana')[0]; p0 = a['pv']; solta(S, 'Ana', 'passo-curto'); R['espinho: quem salta sai ferido'] = 0 < p0 - a['pv'] <= a['pvmax'] * .03
    import estados_var as EV
    S = cena(lugar=['vento']); e = nm(S, 'Gil')[0]; EV.poe(S, e, 'pesado', 2, 'Ana'); X._rx_ajusta(S, e); R['vento: o peso não pega'] = not EV.esta(S, e, 'pesado')
    S = cena(lugar=['som']); e = nm(S, 'Gil')[0]; EV.poe(S, e, 'calado', 2, 'Ana'); X._rx_ajusta(S, e); R['som: calado 1 a menos'] = e['rx']['calado'][0] - e.get('turnos_n', 0) == 1
    S = cena(); S['el'] = dict(surda=[[0, 1, 2, False]]); a, e = nm(S, 'Ana', 'Gil'); R['surdo: na casa, e até a rodada dita'] = X.surdo(S, 1) and not X.surdo(S, 5); solta(S, 'Ana', 'lança-de-fogo', 'Gil'); R['surdo: o feitiço morre no ar'] = e['pv'] == e['pvmax'] and bool(G.primeiro('luta.vai_lancar', S, a, 'lança-de-fogo', None)); S['r'] = 3; R['surdo: e passa'] = not X.surdo(S, 1)
    S['el'] = dict(surda=[[0, 1, 9, True]]); R['o silêncio cala a palavra, e a peça fala'] = X.surdo(S, 0, True) and not X.surdo(S, 0)
    S['el'] = dict(raiz=[[2, 2, 9]]); R['fechado: a raiz'] = X.fechado(S, 4) and not X.fechado(S, 5) and not X.fechado(S, None)
    S = cena(lugar=['vida'], a=[mago('Ana', ['cura-em-roda'], 'fé', molde='clérigo')]); R['o chão bebe o forte da essência dele'] = X.bebe(S, next(k for k in T.FEITICOS if X.ess(k) == 'vida' and X.grau(k) >= 3)) and not X.bebe(S, 'cura')
    for k, v in R.items(): diz('EL4 ' + k, v)


# ---------- EL5 e EL6 ----------
def _par(A, B, x, y, n, tempo=(), ini='perto'):
    """luta por luta, com o mesmo dado: x contra y (o que há à volta), em pontos"""
    v = []
    for i in range(n):
        r = []
        for q in (x, y): L.semente(1000 + i); S = L.nova(copy.deepcopy(A), copy.deepcopy(B), var=True, quieto=True, inicio=ini, tempo=list(tempo)); X.arma(S, **q); L.corre(S); r.append(S['fim'] == 'A')
        v.append(r[0] - r[1])
    m = sum(v) / n; return 100 * m, 100 * (sum((x - m) ** 2 for x in v) / n / n) ** .5


def el5(n=260):
    F = ['seta', 'lança-de-fogo']; Gf = ['seta', 'estilhaço']; ini = [g('Gil'), g('Leo')]
    for t, A, x, y in (('fogo: oficina contra rio', [mago('Ana', F), g('Rui')], dict(chao='oficina'), dict(chao='rio')), ('gelo: neve contra oficina', [mago('Ana', Gf), g('Rui')], dict(chao='neve'), dict(chao='oficina'))):
        p, e = _par(A, ini, x, y, n); diz(f'EL5 {t}: 6 a 14 pontos', 6 - 1.5 * e <= p <= 14 + 1.5 * e, f'{p:+.1f} (erro {e:.1f})')
    p, e = _par([mago('Ana', F + ['estilhaço']), g('Rui')], ini, dict(chao='oficina'), dict(chao='rio'), n); diz('EL5 resposta: quem leva dois elementos perde menos', p <= 14, f'{p:+.1f} (erro {e:.1f})')
    ruim = tot = 0
    for i in range(120):
        L.semente(50 + i); S = L.nova([mago('Ana', F), g('Rui')], copy.deepcopy(ini), var=True, quieto=False, inicio='perto'); X.arma(S, chao='brejo'); L.corre(S); tot += 1
        for j, x in enumerate(S['log']): ruim += 'O GÁS DO BREJO' in x and any('gás do brejo:' in y and (' em Ana' in y or ' em Rui' in y) for y in S['log'][j:j + 5]) and any('Ana lança' in y for y in S['log'][max(0, j - 4):j])
    diz('EL5 amigo: o robô acende o gás em cima dos seus em menos de 5%', ruim / tot < .05, f'{100 * ruim / tot:.0f}%')


_E0 = {}
def q(f, *a, **k):
    with redirect_stdout(io.StringIO()): return f(*a, **k)
def mundo(marco=True, s=1, frentes=('elementos',)):
    import estado, gera, cria, peso, etapa_variedade as EV
    if s not in _E0: _E0[s] = q(gera.mundo, s)[0]; q(cria.nasce, _E0[s], 'humano', 2, 'fio', 'Prova'); q(peso.entrada, _E0[s])
    E = copy.deepcopy(_E0[s])
    if marco: q(EV.entra, E, frentes=frentes)
    estado.da_etapa_registra(E); return E, estado.eu(E)


_LANCA = []
@G.em('luta.lancou', 1)
def _anota(S, f, k, alvo):
    if X.ess(k) and X.grau(k): _LANCA.append(k)


def el6(n=400):
    import estado, ceu, batida
    c = {}; onde = {}; fala = 0; tot = 0; mal = []
    for s in (1, 2):
        E, pid = mundo(True, s); r = random.Random(s); vivos = [(p['nivel'], k) for k, p in E['gente'].items() if p['estado'] == 'vivo' and k != pid and p['nivel'] >= 8]; magos = sorted((n_, k) for n_, k in vivos if any(X.grau(f) for f in E['gente'][k].get('feiticos') or ())); outros = sorted(vivos); F = {}
        L_ = E['lugares']; fora = [k for k, l in L_.items() if l.get('tipo') in ('ermo', 'estrada')]; dentro = [k for k, l in L_.items() if l.get('tipo') == 'masmorra']; rua = [k for k, l in L_.items() if l.get('tipo') in M.POVOADOS]      # onde se luta: seis em dez no ermo e na estrada, duas debaixo da terra, duas na rua
        def ficha(k):
            if k not in F: F[k] = q(estado.lutador, E, k)
            return copy.deepcopy(F[k])
        for i in range(n // 2):
            nv, m = r.choice(magos); perto = [k for x, k in sorted((abs(x - nv), k) for x, k in outros if k != m)[:12]]; a = r.choice(perto); lid = r.choice(fora if (z := r.random()) < .6 else dentro if z < .8 else rua); E['relogio']['dia'] = r.randrange(1, 364); E['relogio']['bloco'] = r.randrange(6); tempo = ['escuro'] if E['relogio']['bloco'] in M.ESCUROS else []
            b = [batida._monta(d) for d in batida._salteadores(2, nv, r)] if i % 2 else [ficha(r.choice(magos)[1]), ficha(r.choice(perto))]
            C = dict(A=[dict(id=m)], B=[], onde=lid, **(dict(masmorra=lid) if lid in dentro else {}))
            for j, f in enumerate(b): f['nome'] = f'inimigo {j + 1}'
            ce = ceu.na_luta(E, dict(C, longe=True), tempo); L.semente(i); S = L.nova([ficha(m), ficha(a)], b, quieto=True, var=True, tempo=tempo); G.avisa('luta.cenario', E, S, C); _LANCA.clear(); L.corre(S)
            if not _LANCA: continue                         # luta com magia é a em que alguém lançou
            tot += 1; d = S['el'].get('viu') or []; fala += bool(S['el'].get('dito') or S['el'].get('agiu'))
            for k in {x.partition('/')[2] for x in d if '@' in x}: c[k] = c.get(k, 0) + 1; o = k.partition('@')[2]; onde[o] = onde.get(o, 0) + 1
            mal += [len(json.dumps(S['el'], ensure_ascii=False).encode())] if len(json.dumps(S['el'], ensure_ascii=False).encode()) > 1024 else []
    t = sum(c.values()) or 1; x = max(c, key=c.get); diz('EL6 o chão ou o céu fala em 25% a 40% das lutas com magia', 25 <= 100 * fala / tot <= 40, f'{100 * fala / tot:.0f}% de {tot}')
    diz('EL6 nenhuma coisa que o chão ou o céu faz responde por mais de um quarto das vezes', c[x] / t <= .25, f"{x}: {100 * c[x] / t:.0f}%; por lugar: " + ', '.join(f'{k} {v}' for k, v in sorted(onde.items(), key=lambda x: -x[1]))); diz("EL7 S['el'] cabe em 1 KB", not mal, mal[:3])


# ---------- o mundo: os sete lugares postos num mundo gerado (no de prova eles não existem pelo nome) ----------
_SEG0 = None


def sete(E):
    """{essência: lugar}: os lugares do segredo trocados por lugares deste mundo, só na memória da prova (quais são, no save, só o tabelas_segredo diz)"""
    global _SEG0
    import tabelas_segredo as TS, estado
    _SEG0 = _SEG0 or copy.deepcopy(TS.ELEMENTOS); L_ = E['lugares']; casa = E['gente'][estado.eu(E)]['lugar']; erm = [x for x, l in L_.items() if l.get('tipo') == 'ermo']; pov = [x for x, l in L_.items() if l.get('tipo') in M.POVOADOS and x != casa and l.get('tipo') != 'capital']; de = {}; por = {}
    for k, e in _SEG0['ONDE_PUXA'].items(): f = (_SEG0['FAZ'].get(k) or {}); por[e] = de[k] = (pov if f.get('fecha') or f.get('surda') else erm).pop(0)
    for f in _SEG0['FAZ'].values():
        if f.get('some'): de[f['some']] = pov.pop(0)
    muda = lambda x: {a: muda(b) for a, b in ((de.get(a, a), b) for a, b in x.items())} if isinstance(x, dict) else tuple(muda(a) for a in x) if isinstance(x, tuple) else de.get(x, x) if isinstance(x, str) else x
    S = {k: x if k == 'QUEM_SABE' else muda(x) for k, x in copy.deepcopy(_SEG0).items()}
    TS.ELEMENTOS.clear(); TS.ELEMENTOS.update(S); return por


def _volta_seg():
    import tabelas_segredo as TS
    if _SEG0: TS.ELEMENTOS.clear(); TS.ELEMENTOS.update(copy.deepcopy(_SEG0))


def sai(f, *a, **k):
    """(o que devolveu, a recusa ou None)"""
    try: return q(f, *a, **k), None
    except SystemExit as x: return None, str(x.code)


def poe(E, *ef): import estado; estado.aplica(E, 'mestre', [list(x) for x in ef], texto='a mão da prova')
def torto(E): import estado; return estado.valida(E)
def rica(E, pid, **k): p = E['gente'][pid]; p.update(moedas=900, **k); p.setdefault('carga', {}); return p


def el7():
    import estado, caderno, sombra
    # a tela: nenhuma essência que ninguém da mesa tem; sem página, "?"
    mal = []; ok = 0
    for ch in TL.CHAO:
        for tempo in ([], ['neblina'], ['vento'], ['chuva'], ['escuro']):
            for fs in (['seta'], ['lança-de-fogo'], ['estilhaço'], ['luz', 'cura']):
                S = cena([mago('Ana', fs)], tempo=tempo, chao=ch, ceu=('sol', 'inverno', 'lua'), lugar=('som',), lid='x'); S['L'][0]['controla'] = True; S['L'][0].setdefault('atributos', {})['Percepção'] = 60; t = ' '.join(X._lugar(S)); mim = X._nossas(S); ok += 1
                mal += [(ch, tempo, fs, e) for e in TL.O_ESS if e not in mim and (f' {e} aqui' in t or f'({e}' in t or f' {TL.O_ESS[e]}' in t.replace('vento: para', ''))]
                if mim and any(e in t for e in ('puxado', 'engolido', 'este lugar puxa')): mal.append((ch, 'sem página', t))
    diz('EL7 a tela nunca nomeia essência que a mesa não tem, e sem página é "?"', not mal, f'{ok} telas {mal[:2]}')
    S = cena(chao='brejo'); S['L'][0]['controla'] = True; a = ' '.join(X._lugar(S)); solta(S, 'Ana', 'lança-de-fogo', 'Gil'); b = ' '.join(X._lugar(S)); diz('EL7 a primeira vez diz a regra e abre a página, e a tela muda de "?" para o nome', 'ess/fogo@brejo' in S['el'].get('viu', ()) and ('?' in a or not a) and '?' not in b, (a, b))
    r = []
    for corte in (0, 1):
        S = cena([mago('Ana', ['lança-de-fogo', 'raio', 'névoa'])], [mago('Leo', ['bola-de-fogo', 'medo']), g('Gil')], sem=9, inicio='longe', tempo=['vento'], chao='floresta', ceu=('sol',), vento='A', sol='B'); S.pop('comecou'); n = 0
        while not S['fim'] and n < 3: L.rodada(S); n += 1
        if corte: S = json.loads(json.dumps(S))
        while not S['fim'] and n < 40: L.rodada(S); n += 1
        r.append(json.dumps([S['el'], [(f['nome'], f['pv'], f['x'], f['mana']) for f in S['L']], S['log'][-5:]], ensure_ascii=False, sort_keys=True))
    diz('EL7 a luta salva no meio e reaberta segue igual', r[0] == r[1])


def el8():
    import estado, noticias, mercado, etapa_variedade
    acorda = []; tempos = []; mal = []; bocas = set(); cheios = []; nod = []
    for s in range(10):
        E, pid = mundo(True, 1 + s % 2); de = sete(E); E['relogio']['semente'] = 100 + s; antes = mercado.prata_do_mundo(E); n = 0
        for d in range(364):
            E['relogio']['dia'] += 1; t = time.time(); q(X.virada, E); tempos.append(time.time() - t)
            for x in de.values():
                if X._livro(E, x).get('acordado') == E['relogio']['dia']: n += 1; bocas.add(x)
        acorda.append(n); mal += torto(E)[:2]; mal += [('prata', antes, mercado.prata_do_mundo(E))] if abs(antes - mercado.prata_do_mundo(E)) > 1e-6 else []; nod.append(sum(1 for k, v in X._oc(E).items() if k.startswith('elementos/') and isinstance(v, dict) and any(w[2] is not None for w in (v.get('fam') or {}).values())))
        F = [e for e, l in E['lugares'].items() if (l.get('fechada') or {}).get('por') == X._sm()['FECHA_DIZ'] and not any(X._livro(E, x).get('fecha') for x in de.values())]; mal += F
    med = sorted(tempos)[len(tempos) // 2] * 1000; diz('EL8 364 dias, 10 mundos: um lugar acorda de 0 a 3 vezes por ano sem o jogador', all(0 <= n <= 3 for n in acorda) and sum(acorda) > 0, acorda); diz('EL8 estado válido, nenhuma prata nasce, nenhuma estrada fica fechada para sempre', not mal, mal[:3]); diz('EL8 a virada fica até 8 ms', med <= 8, f'{med:.2f} ms no meio, {1000 * sum(tempos) / len(tempos):.2f} de média'); diz('EL8 no máximo duas nódoas por vez no fim do ano', max(nod) <= 2, nod)
    # cada um dos sete, acordado: o que faz e o que desfaz
    out = []
    for k in X.TL.PUXA:
        E, pid = mundo(True, 1); de = sete(E); x = de[k]; el = X.puxa(E, x)[0]; n0 = len(E['mundo'].get('noticias') or {}); passos = []
        for i in range(3):
            E['relogio']['dia'] += 1; X._ap(E, X.marca(E, x, el, 3, quem=pid if i == 1 else None), 'a prova larga'); passos.append(X.acordado(E, x))
        fez = X._sm()['FAZ'][x]; vivo = passos == [False, False, True] and len(E['mundo'].get('noticias') or {}) > n0 and (X._oc(E).get('despertar/feitos') or {}).get(f"acordar/{x}/{E['relogio']['dia']}") == (X._sm()['MAIS_NO_CONTADOR'].get(x, 1))
        if fez.get('fecha'): vivo &= any((l.get('fechada') or {}).get('por') == X._sm()['FECHA_DIZ'] for l in E['lugares'].values())
        if fez.get('surda'): vivo &= bool(X.cala(E, x)) and bool(X._faz(E, x, 'surda'))
        if fez.get('brota'): vivo &= E['lugares'][x]['coleta'] == {b: max(v, E['lugares'][x]['coleta'].get(b, 0)) for b, v in E['lugares'][x]['coleta_teto'].items()}
        for d in range(8): E['relogio']['dia'] += 1; q(X.virada, E)
        out.append((k, bool(vivo), not X.acordado(E, x) and not X.cala(E, x) and not any((l.get('fechada') or {}).get('por') == X._sm()['FECHA_DIZ'] for l in E['lugares'].values()) and not torto(E)))
    diz('EL8 os sete acordam na terceira vez, com notícia e na conta do Mestre, e dormem em 7 dias sem deixar nada preso', all(a and b for _, a, b in out), out)
    E, pid = mundo(True, 1); de = sete(E); diz('EL8 o chão de sal come uma categoria do que se termina ali, uma só, e nunca abaixo da comum', [X.salga(E, pid, de['sal'], n)[0] for n in (None, 0, 1, 2)] == [None, 0, 0, 1] and X.salga(E, pid, E['gente'][pid]['lugar'], 2)[0] == 2 and X.salga(E, pid, de['sal'], 2)[1])
    k = TL.PUXA['sal']['ensina']; n = sai(X.ensina, E, de['sal'], k, pid)[0]; sai(estado.aplica, E, 'mestre', [['pessoa', pid, f"marca.caderno.lugar/{de['sal']}@puxa", 'poe', dict(d=1, t='x')]], texto='a página'); diz('EL8 o lugar só ensina a quem já sabe o que ele puxa', n is None and X.ensina(E, de['sal'], k, pid) == de['sal'])
    # depois da luta: o livro, a mata, o telhado e a conta, a forja
    E, pid = mundo(True, 1); de = sete(E); lid = de['sangue']; p = rica(E, pid)
    def fim(**el): S = cena(); S['L'][0]['id'] = pid; S['r'] = 6; S['el'] = dict(aberto=True, **el); return q(X._depois, E, S), S
    a, _ = fim(lid=lid, bebe=[['Ana', 'sangue', 3]]); E['relogio']['dia'] += 1; b, S = fim(lid=lid, bebe=[['Ana', 'sangue', 4]]); diz('EL8 a tela avisa antes da terceira vez, e quem mora ao lado vem perguntar', any('responde' in x for x in b) and any('perguntar' in x for x in b) and X._depois(E, S) == [], b)
    f = next(k for k, l in E['lugares'].items() if l.get('habitat') == 'floresta'); a, _ = fim(lid=f, chao='floresta', fogos=2); diz('EL8 a mata que pegou fica sem madeira nem erva', a and all(v == 0 for k, v in E['lugares'][f]['coleta'].items() if k.startswith(('madeira', 'erva'))), a)
    a, _ = fim(lid=p['lugar'], chao='povoado', telhado=[1, 'arde', 'Ana']); c = X._oc(E).get('elementos/casa'); ouro = p['moedas']; k = c[0]['de'] if c else None; E['gente'][k]['lugar'] = p['lugar']; r, e = sai(X.c_paga, E, pid, [], {}); diz('EL8 a casa queimada tem dono, conta, e paga-se a ele', bool(k) and e is None and E['gente'][pid]['moedas'] == ouro - 20 and not X._oc(E).get('elementos/casa') and not torto(E), (a, e))
    _volta_seg()


def el9():
    import estado, mercado
    E, pid = mundo(True, 1); de = sete(E); p = rica(E, pid); lid = p['lugar']; para = next(k for k, l in E['lugares'].items() if l.get('tipo') in M.POVOADOS and k != lid and not X._natural(E, k)); tot = lambda: {b: sum((l.get('estoque') or {}).get(b, 0) for l in E['lugares'].values()) + sum((x.get('carga') or {}).get(b, 0) for x in E['gente'].values()) for b in ('comida', 'lenha', 'sal', 'pedra de lastro')}
    b = X.balanca(E, lid, para, 30); com = next((x for x in b['efs'] if x[0] == 'estoque'), None); a0 = tot(); X._ap(E, b['efs'], 'a prova'); diz('EL9 sem lastro, o contrapeso sai do estoque de lá, comida primeiro, e nada nasce nem some', not b['pq'] and b['falta'] + sum(x[4] for x in b['efs'] if x[1] == lid) == 30 and (not E['lugares'][para]['estoque'].get('comida') or com[2] == 'comida') and tot() == a0, b['diz'])
    p['carga'] = {'metal:0': 12}; p['lugar'] = lid; of = next((k for k, l in E['lugares'].items() if l.get('oficina') is not None and l.get('tipo') in M.POVOADOS), None); p['lugar'] = of; r1, e1 = sai(X.c_porta, E, pid, ['faz', '3'], {}); p = E['gente'][pid]; ok = p['carga'].get('pedra de lastro') == 3 and p['carga'].get('metal:0') == 3
    p['lugar'] = para; r2, e2 = sai(X.c_porta, E, pid, ['risca'], {}); r3, e3 = sai(X.c_porta, E, pid, ['lastro', '2'], {}); m = X.marca_de(E, para); diz('EL9 a pedra faz-se, a marca se risca, e o lastro pousa nela', ok and m and m['lastro'] == 2 and not (e1 or e2 or e3), (r1, e1, e2, e3))
    p = E['gente'][pid]; p['lugar'] = lid; p['carga'] = {'pano': 5}; p['feiticos'] = list(p.get('feiticos') or []) + ['porta-da-torre']; p['tradicao'] = 'arcano'; p.setdefault('maestria', {})['arcano'] = 6; p.setdefault('treino', {}); p['mana'] = 99; a0 = tot()
    import magia_mundo as MM
    pw = MM.poder; MM.poder = lambda *a, **k: None; em_ = estado.mana; estado.mana = lambda p, *a, **k: 99
    try: r, e = sai(MM.lancar, E, pid, 'porta-da-torre', None, None, dict(para=para))
    finally: MM.poder = pw; estado.mana = em_
    diz('EL9 com lastro a carga passa, e o lastro vai para quem ficou do outro lado', e is None and E['gente'][pid]['lugar'] == para and X.marca_de(E, para)['lastro'] == 1 and E['lugares'][lid]['estoque'].get('pedra de lastro') == 1 and X._semana_carga(E, pid) == 5, (r, e)); a1 = tot(); diz('EL9 e a conta do mundo fecha (o lastro da marca volta ao estoque)', all(a0[b] == a1[b] for b in ('comida', 'lenha', 'sal')) and a1['pedra de lastro'] == a0['pedra de lastro'] + 1 and not torto(E), (a0, a1))
    poe(E, ['mundo', 'oculto', f'elementos/raiz/{lid}', 'poe', dict(ate=E['relogio']['dia'] + 7)]); foto = json.dumps(E, sort_keys=True, ensure_ascii=False, default=str); diz('EL9 casa presa: a balança não abre, nem de cá nem de lá, e só perguntar não muda nada', all(X.balanca(E, x, y, 10)['pq'] for x, y in ((lid, para), (para, lid))) and foto == json.dumps(E, sort_keys=True, ensure_ascii=False, default=str))
    poe(E, ['mundo', 'oculto', f'elementos/raiz/{lid}', 'poe', None], ['mundo', 'oculto', 'elementos/porteiro', 'poe', dict(lid=lid, dia=1)]); p = E['gente'][pid]; p['lugar'] = lid; p['carga'] = {}; antes = p['moedas']; prata = mercado.prata_do_mundo(E); _, e1 = sai(X.c_porta, E, pid, ['chama', para], dict(peso='11')); _, e0 = sai(X.c_porta, E, pid, ['chama', para], {}); igual = E['gente'][pid]['moedas'] == antes; r, e2 = sai(X.c_porta, E, pid, ['chama', para], dict(peso='10'))
    diz('EL9 o porteiro só abre a quem diz o peso certo, e a prata fica na praça', bool(e1) and bool(e0) and '10' not in e1 and igual and e2 is None and E['gente'][pid]['lugar'] == para and E['gente'][pid]['moedas'] == antes - 40 and abs(prata - mercado.prata_do_mundo(E)) < 1e-6, (e1, e2))
    # o que só o Mestre sabe (tabelas_segredo.ELEMENTOS['BALANCA'])
    B = X._sm()['BALANCA']; X._sm()['BALANCA'] = dict(B, em=1); E['gente'][pid]['lugar'] = para; poe(E, ['mundo', 'oculto', f'elementos/porta/{lid}', 'poe', dict(dono=pid, lastro=0, dia=1)]); E['mundo']['oculto'].pop('elementos/aberta', None); foi = []
    for i in range(3):
        aqui = E['gente'][pid]['lugar']; la = lid if aqui == para else para; m = X.marca_de(E, la)
        if m and m.get('lastro'): poe(E, ['mundo', 'oculto', f'elementos/porta/{la}', 'poe', dict(m, lastro=0)])
        poe(E, ['estoque', la, 'comida', 'soma', 40]); X._atravessa(E, pid, [pid], la, [], 'a prova abre'); foi.append(len(X._oc(E).get('balanca') or []))
    k = (X._oc(E).get('balanca') or [{}])[0].get('pid'); some = k and estado.fora(E, k); limpo = not any(E['gente'][k]['nome'] in str(x) for x in (X.mesa(E), X.voce(E), X.retomar(E))) if k else False; mest = any(E['gente'][k]['nome'] in x for x in X.so_mestre(E)) if k else False
    x = X._oc(E)['balanca'][0]; E['gente'][pid]['lugar'] = x['lid']; poe(E, ['mundo', 'oculto', f"elementos/porta/{x['porta_de']}", 'poe', dict(dono=pid, lastro=2, dia=1)]); l = X._atravessa(E, pid, [pid], x['porta_de'], [], 'a prova volta'); diz('EL9 o que só o Mestre sabe da porta faz o que o segredo diz, e nada disso sai na tela', foi == [0, 1, 1] and bool(some) and limpo and mest and not X._oc(E)['balanca'] and not estado.fora(E, k) and not torto(E))
    _volta_seg()


def el10():
    import estado, etapa_variedade as EV, fila
    E, pid = mundo(False, 1); sete(E); a = json.dumps(E['gente'][pid], sort_keys=True, ensure_ascii=False); mudos = [X.mesa(E), X.voce(E), X.so_mestre(E), X.retomar(E), X.puxa(E, next(iter(X._sm()['ONDE_PUXA'])))]; q(X.virada, E); r = q(EV.entra, E, frentes=('elementos',)); diz('EL10 sem o marco, o módulo cala em tudo', not any(mudos)); diz('EL10 a ficha do jogador sai da entrada como entrou, e o mundo fica válido', a == json.dumps(E['gente'][pid], sort_keys=True, ensure_ascii=False) and not torto(E), len(r)); ev0 = len(E.get('_novos') or [])
    diz('EL10 os livros dos sete lugares nascem, e nenhum acordado', all(X._oc(E).get(f'elementos/{x}') == dict(n=[], acordado=None, fam={}) for x in X._sm()['ONDE_PUXA']))
    chegou = {}
    for d in range(200):
        E['relogio']['dia'] += 1; q(X.virada, E)
        for k in X._oc(E).get('chegou/elementos') or []: chegou.setdefault(k, d + 1)
        if X._porteiro(E): chegou.setdefault('porteiro', d + 1)
    diz('EL10 os recados chegam aos poucos, pela fila, um por vez', set(chegou) >= {'gas', 'eco', 'porteiro'} and chegou['gas'] >= 6 and chegou['eco'] >= 40 and chegou['porteiro'] >= 128, chegou)
    t = ' '.join(X.mesa(E) + X.voce(E) + X.retomar(E) + [n['texto'] for n in (E['mundo'].get('noticias') or {}).values()]); seg = [w for w in ('despertar', 'ONDE_PUXA', 'balanca') if w in t] + [v for v in X._sm()['ACORDA'].values() if v[:40] in t]; diz('EL10 o segredo não sai em tela nem em notícia', not seg, seg); diz('EL10 a MESA fica em 250 bytes', sum(len(x.encode()) + 1 for x in X.mesa(E)) <= 250)
    _volta_seg()


def el11(n_=220):
    """como o jogador: centenas de comandos de verdade, pela linha de comando de dentro, gravando a cada um, com o relógio andando além do prazo mais longo"""
    import estado, contextlib
    E, pid = mundo(True, 2); de = sete(E); p = rica(E, pid); p['feiticos'] = ['lança-de-fogo', 'cura', 'enxurrada', 'medo', 'porta-da-torre'] if 'enxurrada' in T.FEITICOS else ['lança-de-fogo', 'cura', 'medo', 'porta-da-torre']; p['tradicao'] = 'arcano'; p.setdefault('maestria', {})['arcano'] = 6; p['mana'] = estado.mana_max(p); p['carga'] = {'metal:0': 20, 'couro:0': 3, 'comida': 20, 'pedra de medo:0': 2}
    for k, it in list(E['itens']['itens'].items()):
        if it.get('dono') == pid and it.get('uso') == 'veste': poe(E, ['item', k, 'uso', 'poe', None])
    poe(E, ['item', 'nasce', __import__('itens').item('armadura', 2, material='placa', dono=pid)], ['item', f"i{E['itens']['seq'] + 1:04d}", 'uso', 'poe', 'veste']); q(estado.grava, E)
    r = random.Random(11); lug = list(E['lugares']); pov = [k for k in lug if E['lugares'][k].get('tipo') in M.POVOADOS]; ruim = []; cont = {}; recusa = {}; n = 0; segredo = [E['lugares'][x]['nome'] + ' puxa' for x in X._sm()['ONDE_PUXA']]
    for i in range(n_):
        E = estado.carrega(); aqui = E['gente'][pid]['lugar']; gente = [k for k, x in E['gente'].items() if x.get('lugar') == aqui and k != pid][:12] or [pid]; viz = [aqui] + (E['lugares'][aqui].get('vizinhos') or [])
        c = r.choice([[], ['ver'], ['prova'], ['prova', r.choice(viz)], ['prova', r.choice(lug)], ['prova', r.choice(viz), 'com=' + r.choice(['lança-de-fogo', 'cura', 'medo', 'seta', 'nada', 'pedra de medo:0'])], ['pergunta', r.choice(gente)], ['pergunta', 'ninguém'], ['forra'], ['porta'], ['porta', 'risca'], ['porta', 'apaga'], ['porta', 'lastro', r.choice(['1', '2', '-1', 'x'])], ['porta', 'tira', '1'], ['porta', 'faz', r.choice(['1', '2', '9'])],
                      ['porta', 'chama', r.choice(pov), f"peso={r.choice([10, 15, 30, 'x'])}"], ['porta', 'chama'], ['paga'], ['abre'], ['voa'], ['prova', 'a', 'b', 'c'], ['resto'], ['fecha'], ['rastro'], ['bate', 'eu']])
        n += 1; b = io.StringIO(); antes = E['relogio']['dia'] * 6 + E['relogio']['bloco']
        try:
            with contextlib.redirect_stdout(b): X.main(list(c))
            t = b.getvalue(); cont[c[0] if c else 'ver'] = cont.get(c[0] if c else 'ver', 0) + 1
        except SystemExit as e: t = str(e.code); recusa[c[0] if c else 'ver'] = recusa.get(c[0] if c else 'ver', 0) + 1
        except Exception as e: ruim.append((c, repr(e)[:200])); continue
        E = estado.carrega(); sabe = (E['gente'][pid].get('marca') or {}).get('caderno') or {}
        ruim += [(c, x[:80]) for x in segredo if x in t and not any(k.startswith('lugar/') for k in sabe)] + [(c, 'None na tela')] * ('None' in t)
        if i % 7 == 0:                                      # o mundo anda, e quem joga muda de lugar e refaz a bolsa
            E['gente'][pid]['lugar'] = r.choice(pov); E['gente'][pid]['pv'] = estado.pv_max(E['gente'][pid]); E['gente'][pid]['corpo'].update({k: 0 for k in E['gente'][pid]['corpo'] if isinstance(E['gente'][pid]['corpo'][k], (int, float))}); E['gente'][pid]['mana'] = estado.mana_max(E['gente'][pid]); E['gente'][pid]['moedas'] = max(300, E['gente'][pid]['moedas'])
            for _ in range(5): E['relogio']['dia'] += 1; q(X.virada, E)
            if i % 21 == 0:                                 # e às vezes há o que pagar, o que abrir e o que forrar
                de_ = next((k for k, x in E['gente'].items() if x.get('lugar') == E['gente'][pid]['lugar'] and k != pid and x['estado'] == 'vivo'), None); m = next(k for k, v in X._sm()['FAZ'].items() if v.get('fecha')); E['gente'][pid]['carga'] = {'couro:0': 3, 'metal:0': 12, 'comida': 10}
                if i % 42 == 0 and de_: poe(E, ['mundo', 'oculto', 'elementos/casa', 'poe', [dict(de=de_, valor=20, dia=E['relogio']['dia'], lid=E['gente'][pid]['lugar'])]])
                elif not X.acordado(E, m): poe(E, ['mundo', 'oculto', f'elementos/{m}', 'poe', dict(n=[E['relogio']['dia']] * 2, dele=[], acordado=None, fam={})]); X._ap(E, X.marca(E, m, X.puxa(E, m)[0], 3), 'a prova acorda'); E['gente'][pid]['lugar'] = m
            ruim += [('valida', x) for x in torto(E)[:2]]; q(estado.grava, E)
    E = estado.carrega(); diz(f'EL11 {n} comandos de verdade, gravando, por {E["relogio"]["dia"]} dias: nenhuma exceção, nada fora da ficha, nenhum segredo', not ruim and not torto(E), ruim[:3]); diz('EL11 todo comando da ajuda foi aceito alguma vez', all(cont.get(k) for k in X.VERBOS), (cont, recusa))
    _volta_seg()


if __name__ == '__main__':
    a = sys.argv[1:]; t0 = time.time(); c0 = time.process_time()
    so = [x for x in a if x.startswith('el')]
    for f in [globals()[x] for x in so] if so else (el1, el2, el3, el4, el5, el6, el7, el8, el9, el10, el11): f()
    print(f'{sum(RES.values())} de {len(RES)} · {time.process_time() - c0:.0f} s de conta, {time.time() - t0:.0f} no relógio'); sys.exit(0 if all(RES.values()) else 1)
