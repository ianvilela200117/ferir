#!/usr/bin/env python3
"""provas_estados_var.py: A ETAPA DA VARIEDADE, ÁREA 2: A PROVA DOS ESTADOS, DAS REAÇÕES E DO `soltar` (estados_var.py; o desenho 02_efeitos.md, seções 5, 9 e 13).      (variedade)

As metas, escritas ANTES de rodar:
  EV1 CADA ESTADO: posto, lido, vencido no turno certo, tirado por cada coisa do `sai` dele, e o troco dele medido no código. As leis: 3 turnos, 3 por corpo, uma vez por rodada, o corpo aprende,
      sem vida e imaterial.
  EV2 O GELO DEVOLVE: o sangue e o veneno do gelado voltam inteiros quando ele sai, e quando a luta acaba no meio (a conta do veneno no fim é a mesma).
  EV3 CADA REAÇÃO acontece com o que a arma, gasta o que diz, tem o troco, uma por alvo por rodada, duas por luta, o teto de 20% (8% no chefe), aliado e inimigo na mesma conta, e não rola dado.
  EV4 QUEM NÃO TEM VOZ (pelo dado, ou pela ordem `render` de quem o jogador comanda): não se rende, larga a arma, a luta segue e acaba; bateram nele, luta até o fim; a voz voltou, rende-se. Nenhuma luta fica sem fim.
  EV5 OS FREIOS: ninguém preso, cego, calado ou confuso mais de 3 dos primeiros 8 turnos (chefe: 1), por mais que se tente; nenhum laço de `_fere` a `toca`.
  EV6 O QUE NÃO MUDA: a luta sem S['var'] não chama nada daqui; com S['var'] e sem estado nem toque, sai igual, dado por dado. A luta salva e reaberta no meio dos estados segue igual.
  EV7 A TELA: o estado se vê, o que ele arma é "?" até se ver acontecer ou haver a página; uma página por luta, sem número; a ordem `soltar` e as recusas; a pergunta não muda nada.
  EV8 A FORÇA, 2 contra 2, com quem bate forte e um companheiro que arma: o trinco do granizo (2 de Mana) entre +2 e +10 contra a mesma luta sem o gelo, com o mesmo dado nos dois lados, e +2 ou mais contra o melhor feitiço que o lançador tinha no lugar (o espinho); com um dos seus
      molhado e colado, o salto só tira dos seus; quem lança escolhe o gelo pelo martelo dos seus, e quem leva fogo não o gasta no molhado; cada reação tem a sua cena, e armá-la paga a ação que custou.
      Uma a uma, de +2 a +10: `mede`.
  EV10 QUEM O JOGADOR COMANDA ARMA COMO OS OUTROS: o mesmo corpo leva o mesmo, comandado ou não; a ordem faz o que o robô faz, com o mesmo gasto; o que não dá se diz, e nada se gasta; a tela oferece só quando há quem aproveite; a segunda metade (o gelo, a tocha, o corpo) só sai junto quando a linha o disse;
      e o lado comandado, mandado pelo que a tela oferece, faz as reações.
  EV9 A FREQUÊNCIA, com a gente que o mundo gera e o que ela leva para armar: reação em 25% a 50% das lutas com magia, fogo ou chuva, e em cada uma dessas fatias por si; abaixo de 10% nas outras; nenhuma reação toma o lugar das outras
      (até metade das que houve num lugar, e as duas primeiras até 85%); a mesma turma não leva sempre a mesma coisa; e preparar não tira pontos (a mesma luta do mundo com e sem o que se levou). Com mais lutas, e com as turmas fixas a lutar: `mede`.

Uso: python3 provas_estados_var.py          tudo (cerca de 1 minuto de processador)
     python3 provas_estados_var.py regras   sem as medidas de força (segundos)
     python3 provas_estados_var.py mede [N] a força das dezenove reações, uma a uma (N lutas pareadas em cada), a frequência, as turmas fixas e o que vale preparar (muitos minutos)"""
import copy, functools, hashlib, json, os, random, sys, tempfile, time

RAIZ = os.path.dirname(os.path.abspath(__file__)); sys.dont_write_bytecode = True; sys.path.insert(0, RAIZ); os.chdir(RAIZ)
_TMP = tempfile.TemporaryDirectory(prefix='provas_estados_var_'); os.environ['MOTOR10_MUNDO'] = _TMP.name

import ganchos as G, luta as L, magia as M, bichos, unica_luta
import tabelas as T, tabelas_magia as TM, tabelas_efeitos as TE
from pessoas import padrao, veste
G.carrega()
import estados_var as X, tabelas_estados_var as TX
import importlib.util; sys.modules.update({k: None for k in ('tabelas_materiais', 'materiais_defeito') if k not in sys.modules and importlib.util.find_spec(k) is None})      # o módulo de outra área que ainda não chegou: o mesmo ModuleNotFoundError, sem procurar no disco a cada golpe (era 1/10 do tempo daqui)

RES = {}; FALTA = []


def diz(nome, ok, mais=''): RES[nome] = bool(ok); print(('ok     ' if ok else 'FALHA  ') + nome + (f'   {mais}' if mais != '' else ''), flush=True)


def g(nm, fam='espada', mat='malha', nv=50, c=2, **k): return veste(padrao(nm, nv, **k), arma=(fam, c), armadura=(mat, c), escudo=c if T.FAMILIAS[fam]['maos'] == 1 else None)
def druida(nm, sabe, nv=50, c=2, trad='verde', molde='druida'): return veste(padrao(nm, nv, molde=molde, maestria={'maça': 2, trad: T.maestria_tipica(nv)}, feiticos=list(sabe), tradicao=trad), armadura=('couro', c), foco=('cajado', c), amuleto=c)


def abre(a=None, b=None, sem=3, var=True, **k):
    L.semente(sem); k.setdefault('inicio', 'colado'); S = L.nova(a or [g('Ana'), g('Rui')], b or [g('Gil'), g('Leo')], quieto=False, var=var, **k)
    S['r'] = 1; S['comecou'] = True; return S


def nm(S, *n): return [L.por_nome(S, x) for x in n]
def gira(S, f): S['r'] += 1; f['reac'] = f['reacoes']; f['turnos_n'] += 1; X._turno(S, f)      # o começo de um turno dele, só com o que é daqui


# ---------- EV1 ----------
def ev1():
    R = {}
    for k, e in TX.ESTADOS.items():                          # posto, lido, vencido
        S = abre(); a, f = nm(S, 'Gil', 'Ana'); n = e['dura']; ok = X.poe(S, f, k, n, a['nome']) and X.esta(S, f, k); vivo = 0
        for _ in range(n): gira(S, f); vivo += X.esta(S, f, k)
        gira(S, f); R[f'{k}: vale {n} turno(s) e vence'] = ok and vivo == n and not X.esta(S, f, k) and not f.get('rx')
    como = {'soltar': None, 'levar dano': 'golpe', 'soltar de um aliado': 'aliado', 'fogo se é raiz ou teia': 'fogo', 'fogo se é raiz': 'fogo', 'derrubar alguém': 'cai', 'beber ou comer (1 ação)': 'bebe', 'quem o ancorou cair': 'cai o outro'}
    for k, e in TX.ESTADOS.items():                          # tirado por cada coisa do `sai`
        for s in e['sai']:
            S = abre(); a, f, o = nm(S, 'Gil', 'Ana', 'Rui'); X.poe(S, f, k, e['dura'], a['nome'] + (':raiz' if 'raiz' in s else '')); q = como.get(s, s)
            if s == 'soltar': X._acao(S, f, ('rx_soltar', 'Ana', False))
            elif q == 'aliado': X._acao(S, o, ('rx_soltar', 'Ana', False))
            elif q == 'golpe': X._golpeou(S, a, f, L.arma_de(S, a), 5, 'tronco')
            elif q == 'cai': b = nm(S, 'Leo')[0]; b['agressor'] = 'Ana'; b['estado'] = 'caido'; f['fol'] = 1; X._caiu(S, b); R['faminto: derrubou alguém, o fôlego enche'] = f['fol'] == f['folmax']
            elif q == 'bebe': f['doses'] = f.get('doses', 0) + 1
            elif q == 'cai o outro': a['estado'] = 'caido'; X._caiu(S, a)
            else: X.toca(S, a, f, q, 0)
            R[f'{k}: sai com {s}'] = not X.esta(S, f, k)
    # o troco e o que faz, medidos
    S = abre(); a, f, b = nm(S, 'Gil', 'Ana', 'Leo'); L._filete(S, f, 5, 3, 'fogo'); X.poe(S, f, 'encharcado', 3, 'Gil'); R['encharcado: o filete de fogo apaga'] = not f['filetes']
    arco = dict(distancia=True, alcance=8, efeitos={}); perto = L.arma_de(S, f); R['encharcado: a corda molhada tira 2'] = X._fixo(S, f, 'acerto', arco, a) == -2 and X._fixo(S, f, 'acerto', perto, a) == 0
    S = abre(); a, f = nm(S, 'Gil', 'Ana'); f['reac'] = 1; X.poe(S, f, 'gelado', 1, 'Gil'); x0 = f['x']; R['gelado: sem reação, não dá golpe livre'] = f['reac'] == 0 and L._golpe_livre(S, a, 'x', quem=[f]) is None; gira(S, f); R['gelado: nem no turno seguinte'] = f['reac'] == 0
    S = abre(); a, f = nm(S, 'Gil', 'Ana'); R['preso: antes, cai e anda'] = L._derruba(S, a, f) and not L._nao_anda(S, f); X.poe(S, f, 'preso', 2, 'Gil:teia'); R['preso: não anda, e nada o derruba'] = L._nao_anda(S, f) and not L._derruba(S, a, f) and L._livre(S, f, f['x'] - L.frente(f), False) == ''
    R['preso: não foge'] = 'não foge' in (G.primeiro('luta.recusa', S, f, ('fugir',)) or '')
    S = abre(); a, f = nm(S, 'Gil', 'Ana'); R['lento: antes, 2 casas'] = L._passo(S, f) == T.PASSO; X.poe(S, f, 'lento', 2, 'Gil'); n0 = len(S['log']); L._anda(S, f, -L.frente(f), recuo=True); R['lento: 1 casa, e sai sem golpe livre'] = L._passo(S, f) == 1 and not any('no recuo' in x for x in S['log'][n0:])
    S = abre(tempo=['escuro', 'neblina']); a, f = nm(S, 'Gil', 'Ana'); X.poe(S, f, 'marcado', 3, 'Gil'); R['marcado: o escuro e a neblina não pesam em quem o ataca'] = X._fixo(S, a, 'acerto', perto, f) == 4 and X._fixo(S, a, 'acerto', arco, f) == 12; R['marcado: nem no golpe dele'] = X._fixo(S, f, 'acerto', perto, a) == 4
    S = abre(lugar=dict(cobertura='A')); a, f = nm(S, 'Gil', 'Ana'); X.poe(S, f, 'marcado', 3, 'Gil'); R['marcado: a cobertura também não'] = X._fixo(S, a, 'acerto', arco, f) == 4
    for k in ('calado', 'cego', 'confuso'):
        S = abre(); f = nm(S, 'Ana')[0]; f['medo_fontes'] = {'x': 60}; X.poe(S, f, k, 1, 'Gil'); X._fecha(S); R[f'{k}: o medo de peça não o pega'] = f['medo_fontes'] == {}
    S = abre([druida('Ana', ('seta',)), g('Rui')]); f = nm(S, 'Ana')[0]; X.poe(S, f, 'calado', 2, 'Gil'); m0 = f['mana']; M.lanca(S, f, 'seta', 'Gil', None); R['calado: não lança, e a Mana fica'] = f['mana'] == m0 and 'sem voz' in S['log'][-1]
    R['calado: não dá brado nem anima'] = bool(X._recusa(S, f, ('hab', 'brado', None)) and X._recusa(S, f, ('animar',)))
    S = abre(); a, f = nm(S, 'Gil', 'Ana'); X.poe(S, f, 'cego', 1, 'Gil'); R['cego: −4 no golpe, −8 no tiro'] = (X._fixo(S, f, 'acerto', perto, a), X._fixo(S, f, 'acerto', arco, a)) == (-4, -8); f.setdefault('est', {})['cego'] = 2; R['cego: não soma com o da magia'] = X._fixo(S, f, 'acerto', perto, a) == 0
    S = abre(); a, f = nm(S, 'Gil', 'Ana'); f['tracos'] = ['voa']; X.poe(S, f, 'pesado', 2, 'Gil'); fol = f['fol']; R['pesado: desce, não salta, +15% de perto'] = f['tracos'] == [] and bool(X.pode_saltar(S, f)) and X._pilha(S, f, a, perto) == TX.PESADO_MAIS and X._pilha(S, f, a, arco) == 0 and not L._derruba(S, a, f)
    X._errou(S, f, a, perto); X._golpeou(S, f, a, perto, 3, 'tronco'); R['pesado: cada golpe custa 1 de fôlego a mais'] = f['fol'] == fol - 2; gira(S, f); gira(S, f); gira(S, f); R['pesado: volta a voar'] = 'voa' in f['tracos']
    S = abre(); a, f, o = nm(S, 'Gil', 'Ana', 'Rui'); f['x'] = o['x']; a['x'] = nm(S, 'Leo')[0]['x'] = f['x'] + 3; X.poe(S, f, 'confuso', 1, 'Gil'); f['fol'] = 5; pv = o['pv']; gira(S, f); R['confuso: perde 1 ação e fere o mais perto, amigo ou não'] = f['atordoado'] == 1 and o['pv'] < pv; R['confuso: "?" na tela'] = '?' in X._ato(S, f, ('golpe', a))[0]
    S = abre(); a, f = nm(S, 'Gil', 'Ana'); X.poe(S, f, 'faminto', 3, 'Gil'); f['fol'], a['fol'] = 3, 2; gira(S, f); R['faminto: o fôlego vai para quem o pôs'] = (f['fol'], a['fol']) == (2, 3); a['x'] += 9; gira(S, f); R['faminto: a mais de 3 casas, não'] = f['fol'] == 2
    S = abre(); a, f = nm(S, 'Gil', 'Ana'); X.poe(S, f, 'enraizado', 3, 'Ana'); R['fincado: não anda, não cai, não passam por ele'] = L._nao_anda(S, f) and not L._derruba(S, a, f) and X._barra(S, a, f['x']); R['fincado: +25% do feitiço de área'] = X._feitico(100, S, a, f, 'bola-de-fogo', 'fogo') == 125 and X._feitico(100, S, a, f, 'seta', None) is None
    S = abre(); a, f = nm(S, 'Gil', 'Ana'); X.poe(S, f, 'ancorado', 2, 'Gil:arpeu', 2); lado = 1 if a['x'] >= f['x'] else -1; R['ancorado: não salta nem se afasta; a outra ponta também não'] = bool(X.pode_saltar(S, f) and X.pode_saltar(S, a)) and X._barra(S, f, a['x'] - lado * 3) and not X._barra(S, f, a['x'] - lado * 2) and X._barra(S, a, f['x'] + lado * 3)
    S = abre(); a, f = nm(S, 'Gil', 'Ana'); X.poe(S, f, 'ancorado', 2, 'Gil', 99); R['ancorado de uma ponta só: quem ancorou fica livre'] = X.pode_saltar(S, a) is None and bool(X.pode_saltar(S, f)) and not X._barra(S, f, a['x'] + 9)
    # as leis
    S = abre(); f = nm(S, 'Ana')[0]; [X.poe(S, f, k, 9, 'Gil') for k in ('encharcado', 'marcado', 'lento', 'pesado')]; R['lei: três por corpo, o quarto tira o mais velho; três turnos'] = list(f['rx']) == ['marcado', 'lento', 'pesado'] and all(q[0] == f['turnos_n'] + 3 for q in f['rx'].values())
    S = abre(); f = nm(S, 'Ana')[0]; X.poe(S, f, 'lento', 1, 'Gil'); R['lei: uma vez por rodada'] = not X.poe(S, f, 'lento', 3, 'Leo')
    S = abre(); f = nm(S, 'Ana')[0]; d = []
    for _ in range(3): X.poe(S, f, 'preso', 2, 'Gil'); d.append((f.get('rx') or {}).get('preso', [f['turnos_n']])[0] - f['turnos_n']); X.tira(S, f, 'preso'); S['r'] += 1
    R['lei: o corpo aprende (2, 1, 0)'] = d == [2, 1, 0]
    S = abre(); f = nm(S, 'Ana')[0]; X.poe(S, f, 'preso', 2, 'Gil'); L._filete(S, f, 3, 3, 'Sangria'); f['veneno'] = [3, 3]; f['exposto'] = 5; X.poe(S, f, 'enraizado', 3, 'Ana'); X.tira(S, f, 'ruim'); R['Nada Gruda (ruim): cai o que é mau, fica o que é bom, e não ensina'] = list(f['rx']) == ['enraizado'] and not f['filetes'] and not f['veneno'] and f['exposto'] < S['r'] and not f.get('rx_calejo')
    X.tira(S, f, 'tudo'); R['Nada Gruda (tudo): o bom também'] = not f.get('rx')
    S = abre(b=[bichos.bicho('lobo', nome='Gil', tracos=['sem vida', 'imaterial'])]); f = nm(S, 'Gil')[0]; R['lei: sem vida e imaterial'] = [k for k in ('faminto', 'confuso', 'preso', 'gelado', 'encharcado', 'pesado') if X.poe(S, f, k, 2, 'Ana') or X.esta(S, f, k)] == [] and X.poe(S, f, 'lento', 2, 'Ana')
    ruins = [k for k, v in R.items() if not v]; diz('EV1 os doze estados: prazo, saída, troco e leis', not ruins, f'{len(R)} conferências' if not ruins else ruins)


# ---------- EV2 ----------
def ev2():
    R = {}
    def ferido():
        S = abre(); f = nm(S, 'Gil')[0]; f['sangra'] = [7, 4]; L._filete(S, f, 5, 3, 'Sangria', sem_atar=True); f['veneno'] = [6, 4]; return S, f
    S, f = ferido(); X.poe(S, f, 'gelado', 1, 'Ana'); pv = f['pv']; L._fecha_rodada(S); R['parado: não tira PV nem gasta prazo'] = f['pv'] == pv
    f['turnos_n'] += 1; X._turno(S, f); L._filete(S, f, 4, 2, 'Sangria'); X._golpeou(S, nm(S, 'Ana')[0], f, L.arma_de(S, f), 1, 'tronco'); R['o que abre no gelo também para'] = not f['filetes']
    f['turnos_n'] += 1; X._turno(S, f); R['volta inteiro'] = f['sangra'] == [7, 4] and f['veneno'] == [6, 4] and [x[:2] for x in f['filetes']] == [[5, 3], [4, 2]] and f['filetes'][0][3] and 'rx_guarda' not in f
    for gelo in (False, True):                               # a luta acaba com ele no gelo: o motor cobra o mesmo veneno
        S, f = ferido(); X.poe(S, f, 'gelado', 1, 'Ana') if gelo else None; S['fim'] = 'B'; pv = f['pv']; L._fecha_luta(S); R[f'a luta acabou no meio ({"no gelo" if gelo else "sem gelo"}): o veneno que sobra é cobrado'] = pv - f['pv'] == 24 and not f['veneno']
    def dito(limpo):
        S, f = ferido(); f.update(filetes=[], sangra=None, veneno=None) if limpo else None; n = len(S['log']); X.poe(S, f, 'gelado', 1, 'Ana'); X._sai(S, f, 'gelado'); return ' '.join(S['log'][n:])
    R['a mesa só fala do sangue e do veneno de quem os tem'] = ('correr' not in dito(True), 'param de correr' in dito(False), 'voltam a correr' in dito(False)) == (True,) * 3
    S, f = ferido(); X.poe(S, f, 'gelado', 1, 'Ana'); X.toca(S, nm(S, 'Ana')[0], f, 'impacto', 5, L.arma_de(S, nm(S, 'Ana')[0]), 'tronco'); R['o trinco devolve o sangue'] = f['sangra'] == [7, 4] and f['veneno'] == [6, 4]
    f['veneno'] = [6, 4]; X.poe(S, f, 'gelado', 1, 'Ana') or f.pop('rx_p'); X.poe(S, f, 'gelado', 1, 'Ana'); R['o antídoto não se gasta no veneno parado'] = 'antídoto espera' in (X._recusa(S, f, ('bebe', 'antídoto', None, {})) or '')
    ruins = [k for k, v in R.items() if not v]; diz('EV2 o gelo devolve o sangue e o veneno inteiros', not ruins, ruins or f'{len(R)} conferências')


# ---------- EV3 ----------
def ev3():
    R = {}; rolou = [0]; era = L.D.__class__.d
    def caso(k, prepara, ess, confere, dano=20, arma=None, parte='tronco', tempo=None, **kw):
        S = abre(tempo=tempo, **kw); a, f = nm(S, 'Ana', 'Gil'); f2 = nm(S, 'Leo')[0] if len(S['L']) > 3 else None; prepara(S, a, f); w = L.arma_de(S, a) if arma else None; est = random.getstate(); d0 = L.D.r.getstate()
        achou = X.pronta(S, a, f, ess, dano, parte); r = X.toca(S, a, f, ess, dano, w, parte)
        R[f'{k}: acontece'] = achou == r == k; R[f'{k}: o que faz e o que gasta'] = bool(confere(S, a, f)); R[f'{k}: não rola dado'] = L.D.r.getstate() == d0
        R[f'{k}: uma por alvo por rodada'] = X.pronta(S, a, f, ess, dano, parte) is None; return S, a, f
    P = lambda k, n=2, de='Ana': lambda S, a, f: X.poe(S, f, k, n, de)
    pv = lambda S, n: nm(S, n)[0]['pv']; cheio = lambda S, n: nm(S, n)[0]['pvmax']
    S, a, f = caso('chamariz', lambda S, a, f: X.poe(S, nm(S, 'Leo')[0], 'marcado', 3, 'Ana'), 'raio', lambda S, a, f: pv(S, 'Leo') == cheio(S, 'Leo') - 30 and not X.esta(S, nm(S, 'Leo')[0], 'marcado'))
    S, a, f = caso('salta', P('encharcado'), 'raio', lambda S, a, f: cheio(S, 'Leo') - pv(S, 'Leo') == 10 and not X.esta(S, f, 'encharcado'))
    R['salta: pega os seus na mesma conta; você, só molhado'] = cheio(S, 'Rui') - pv(S, 'Rui') == 10 and cheio(S, 'Ana') == pv(S, 'Ana')
    S = abre(); a, f = nm(S, 'Ana', 'Gil'); X.poe(S, f, 'encharcado', 3, 'Ana'); [o.update(ess=dict(veste=[['terra', 2]])) for o in S['L'] if o is not f]; R['salta: a terra engole o salto'] = X.toca(S, a, f, 'raio', 20) is None and all(o['pv'] == o['pvmax'] for o in S['L'])
    caso('prende', P('encharcado'), 'gelo', lambda S, a, f: X._rx(S, f, 'preso') and not X.esta(S, f, 'encharcado') and f['exposto'] == S['r'] + 1, arma=1)
    S, a, f = caso('trinca', P('gelado'), 'impacto', lambda S, a, f: not X.esta(S, f, 'gelado') and f['rx_racha'] == {'tronco': S['r'] + 1}, arma=1)
    w = L.arma_de(S, a); pc = f['partes']['tronco']; R['trinca: protege a metade até o fim da rodada seguinte'] = X._racha_vale(9, S, a, f, w, pc) == 4.5 and X._racha_vale(9, S, a, f, w, f['partes'].get('cabeça')) is None; S['r'] += 1; R['trinca: na rodada seguinte ainda'] = X._racha_vale(9, S, a, f, w, pc) == 4.5; X._fecha(S); S['r'] += 1; R['trinca: depois, não'] = X._racha_vale(9, S, a, f, w, pc) is None
    dur = S['itens'][w['item']]['dur']; R['trinca: a arma perde 2'] = dur[1] - dur[0] == TX.TRINCA_DUR
    S = abre(); a, f = nm(S, 'Ana', 'Gil'); X.poe(S, f, 'gelado', 1, 'Ana'); nua = next(p for p in T.ONDE.values() if p not in f['partes']) if any(p not in f['partes'] for p in T.ONDE.values()) else None
    if nua: X.toca(S, a, f, 'impacto', 5, L.arma_de(S, a), nua); R['trinca: na parte nua, exposto na rodada'] = f['exposto'] == S['r'] and not f.get('rx_racha')
    caso('derrete', lambda S, a, f: (X.poe(S, f, 'gelado', 1, 'Ana'), L._filete(S, f, 5, 3, 'fogo')), 'fogo', lambda S, a, f: X.esta(S, f, 'encharcado') and not X.esta(S, f, 'gelado') and not f['filetes'] and f['rx_racha'] == {'tronco': S['r'] + 1})
    S, a, f = caso('nevoa', lambda S, a, f: (X.poe(S, f, 'encharcado', 3, 'Ana'), L._filete(S, f, 5, 3, 'fogo')), 'fogo', lambda S, a, f: S['rx_nevoa'][:3] == [f['x'], 1, S['r'] + 1] and not f['filetes'] and not X.esta(S, f, 'encharcado'))
    arco = dict(distancia=True, alcance=8, efeitos={}); R['nevoa: −8 no tiro, ninguém marcado, sai sem golpe livre'] = X._fixo(S, a, 'acerto', arco, f) == -8 and not X.poe(S, f, 'marcado', 3, 'Ana') and X.sai_livre(S, f); X.nevoa(S, f['x'], 1, 2, fecha=True); R['nevoa que fecha: o tiro e o feitiço não passam'] = X._dano(9, S, a, f, arco) == 0 and bool(X._vai_lancar(S, a, 'seta', f))
    S = abre(tempo=['chuva']); a, f = nm(S, 'Ana', 'Gil'); L._filete(S, f, 5, 3, 'fogo'); R['nevoa: com chuva, o fogo só morre'] = X.toca(S, a, f, 'fogo', 20) is None and not f['filetes'] and not S.get('rx_nevoa')
    def ven(S, a, f): f['veneno'] = [10, 4]
    S, a, f = caso('estoura', ven, 'fogo', lambda S, a, f: f['veneno'] is None and f['pvmax'] - f['pv'] == 30)
    R['estoura: a fumaça cega os colados, dos dois lados'] = X.esta(S, a, 'cego') and X.esta(S, nm(S, 'Leo')[0], 'cego')
    S = abre(); a, f = nm(S, 'Ana', 'Gil'); f['veneno'] = [500, 4]; X.toca(S, a, f, 'fogo', 20); q = f['pvmax'] - f['pv']; S = abre(); a, f = nm(S, 'Ana', 'Gil'); f['moral'] = 'firme'; f['veneno'] = [500, 4]; X.toca(S, a, f, 'fogo', 20); R['o teto: 20%, e 8% no chefe'] = q == int(f['pvmax'] * .2) and f['pvmax'] - f['pv'] == int(f['pvmax'] * .08)
    S, a, f = caso('pega', lambda S, a, f: f.setdefault('est', {}).update(untado=2), 'fogo', lambda S, a, f: f['filetes'][0][:2] == [int(f['pvmax'] * TX.AZEITE[0]), 3] and not f['est'].get('untado'))
    R['pega: respinga em quem está encostado, dos dois lados, e não em quem está molhado'] = nm(S, 'Leo')[0]['filetes'][0][1] == nm(S, 'Rui')[0]['filetes'][0][1] == 1
    S = abre(); a, f = nm(S, 'Ana', 'Gil'); f.setdefault('est', {})['untado'] = 2; X.poe(S, f, 'encharcado', 3, 'Ana'); R['pega: molhado, o azeite não pega'] = X.pronta(S, a, f, 'fogo') != 'pega'
    caso('queima_raiz', P('preso', 2, 'Ana:teia'), 'fogo', lambda S, a, f: not X.esta(S, f, 'preso') and f['filetes'][0][:2] == [int(f['pvmax'] * .07), 2])
    S = abre(); a, f = nm(S, 'Ana', 'Gil'); X.poe(S, f, 'preso', 2, 'Ana:ferro'); R['queima_raiz: o ferro não arde'] = X.toca(S, a, f, 'fogo', 5) is None and X.esta(S, f, 'preso')
    caso('espalha', lambda S, a, f: L._filete(S, f, 8, 3, 'fogo'), 'vento', lambda S, a, f: nm(S, 'Leo')[0]['filetes'][0][:2] == [4, 3] and f['filetes'])
    caso('espalha', lambda S, a, f: L._filete(S, f, 8, 1, 'fogo'), 'vento', lambda S, a, f: not f['filetes'])
    caso('revela', lambda S, a, f: f.update(uni_some='Leo'), 'luz', lambda S, a, f: not f.get('uni_some') and X.esta(S, f, 'marcado') and f['exposto'] == S['r'] + 1)
    S, a, f = caso('limpa', ven, 'sal', lambda S, a, f: not f['veneno']); R['limpa: a cura rende metade por 2 turnos'] = X._cura(10, S, f, f, 'magia', 'cura') == 5; f['turnos_n'] += 3; R['limpa: depois, inteira'] = X._cura(10, S, f, f, 'magia', 'cura') is None
    S, a, f = caso('estilhaca', lambda S, a, f: None, 'som', lambda S, a, f: S.get('rx_barulho') == 1 and S['itens'][f['escudo']['item']]['dur'][1] - S['itens'][f['escudo']['item']]['dur'][0] == TX.SOM_DUR)
    caso('nao_sai', P('ancorado', 2), 'passagem', lambda S, a, f: not X._rx(S, f, 'ancorado') and X.esta(S, f, 'preso') and f['exposto'] == S['r'] + 1, dano=0)
    caso('afunda', P('encharcado'), 'peso', lambda S, a, f: f['chao'] and not X.esta(S, f, 'encharcado')); caso('afunda', lambda S, a, f: None, 'peso', lambda S, a, f: not f['chao'] and X.esta(S, f, 'preso'), tempo=['água'])
    S = abre(b=[g('Gil', mat='placa'), g('Leo')]); a, f = nm(S, 'Ana', 'Gil'); X.toca(S, a, f, 'som', 10, L.arma_de(S, a), 'tronco'); R['estilhaca: a parte de placa racha até o fim da rodada'] = f['rx_racha'] == {'tronco': S['r']}
    S = abre(b=[g('Gil', mat='placa'), g('Leo')]); a, f = nm(S, 'Ana', 'Gil'); X.poe(S, f, 'gelado', 1, 'Ana'); X.toca(S, a, f, 'impacto', 10, L.arma_de(S, a), 'tronco'); R['trinca: na placa, o ferro gelado entra na carne'] = f['rx_racha'] == {'tronco': S['r']} and f['pvmax'] - f['pv'] == int(f['pvmax'] * TX.TRINCA_FERE)
    S = abre(tempo=['lama']); a, f = nm(S, 'Ana', 'Gil'); f['chao'] = True; f['veneno'] = [5, 3]; R['caído na lama, o fogo de arma não o acha'] = X.toca(S, a, f, 'fogo', 9, L.arma_de(S, a), 'tronco') is None and f['veneno']
    caso('desnorteia', P('cego', 1), 'som', lambda S, a, f: X.esta(S, f, 'confuso') and not X.esta(S, f, 'cego'), b=[g('Gil', 'arco', 'couro')])
    caso('cobra', ven, 'tempo', lambda S, a, f: f['veneno'] is None and f['pvmax'] - f['pv'] == 26)
    S = abre(); f = nm(S, 'Gil')[0]; f['veneno'] = [3, 3]; f['sangra'] = [2, 5]; X._fecha(S); R['lava: o veneno perde 1 rodada a mais'] = f['veneno'] == [3, 2] and S['rx_vistas'] == {'lava': 1}
    S = abre(); a, f = nm(S, 'Ana', 'Rui'); a['arma']['efeitos'] = dict(brasa=True); L._filete(S, f, 5, 5, 'Sangria', sem_atar=True); f['sangra'] = [4, 5]; X._acao(S, a, ('rx_soltar', 'Rui', True)); R['cauteriza: fecha tudo, custa 6% e o deixa sem reação'] = not f['filetes'] and not f['sangra'] and f['pvmax'] - f['pv'] == int(f['pvmax'] * .06) and f['reac'] == 0 and 'cauteriza' in S['rx_vistas']
    S = abre(); a, f = nm(S, 'Ana', 'Gil'); n = 0
    for _ in range(4): f['veneno'] = [2, 2]; n += X.toca(S, a, f, 'fogo', 5) == 'estoura'; S['r'] += 1
    R['a mesma, duas vezes por luta'] = n == TX.RX_LUTA
    # pelo golpe e pelo feitiço de verdade
    S = abre(a=[g('Ana', 'malho'), druida('Rui', ('granizo',))]); a, d, f = nm(S, 'Ana', 'Rui', 'Gil'); d['x'] = f['x'] - 4 * (1 if a['x'] <= f['x'] else -1); n = 0
    while not X.esta(S, f, 'gelado') and n < 60 and f['pv'] > 60: n += 1; d['mana'] = d['mana_max']; M.lanca(S, d, 'granizo', 'Gil', None)
    R['o granizo que fere põe o gelado'] = bool(X.esta(S, f, 'gelado')); n = 0; f['pv'] = f['pvmax']
    while f.get('rx') and n < 60: n += 1; L.golpe(S, a, f, L.arma_de(S, a))
    R['e o malho trinca'] = S['rx_vistas'].get('trinca') == 1 and S['rx_foi'] == ['Gil', 'impacto']
    f['pv'] = f['pvmax']; L.golpe(S, a, f, L.arma_de(S, a)); R['rx_foi se apaga no golpe seguinte'] = 'rx_foi' not in S or S['log'][-1].count('erra') > 0 or 'aparado' in S['log'][-1]
    fez = {k.split(':')[0] for k in R}; falta = [k for k in TX.REACOES if k not in fez]
    ruins = [k for k, v in R.items() if not v]; diz('EV3 as dezenove reações', not ruins and not falta, ruins or falta or f'{len(R)} conferências')


# ---------- EV4 ----------
def ev4():
    R = {}
    S = abre(); a, f = nm(S, 'Ana', 'Gil'); X.poe(S, f, 'calado', 2, 'Ana'); f['pv'] = int(f['pvmax'] * .1); f['abalado'] = True; L._moral(S, f, 'medo', cd=99); R['quem se renderia fica, de mãos abertas'] = f['estado'] == 'pe' and f.get('rx_maos') and f['sem_arma'] and any('abre as mãos' in x for x in S['log']); R['e só espera'] = X._decide(S, f, False) == ('espera',)
    T0 = copy.deepcopy(S); fe = nm(T0, 'Gil')[0]; [gira(T0, fe) for _ in range(3)]; R['a voz volta: rende-se'] = fe['estado'] == 'rendido'
    X._golpeou(S, a, f, L.arma_de(S, a), 1, 'tronco'); L._moral(S, f, 'medo', cd=99); R['bateram: apanha a arma e vai até o fim'] = f['estado'] == 'pe' and not f['sem_arma'] and not f.get('rx_maos')
    S = abre(); f = nm(S, 'Gil')[0]; f['pv'] = 5; f['abalado'] = True; L._moral(S, f, 'medo', cd=99); R['com voz, rende-se como sempre'] = f['estado'] == 'rendido'
    # quem o jogador comanda, pela ordem `render`: a mesma regra
    def manda(voz=2): S = abre([g('Ana', controla=True), g('Rui')]); f, b = nm(S, 'Ana', 'Gil'); X.poe(S, f, 'calado', voz, 'Gil') if voz else None; i = len(S['log']); L.ordem(S, 'Ana: render'); return S, f, b, ' '.join(S['log'][i:])
    S, f, b, dito = manda(); R['a ordem sem voz: diz o que vai acontecer'] = 'espera' in dito and 'voz voltar' in dito
    L._rendem(S); R['a ordem sem voz: não se rende, larga a arma e abre as mãos'] = f['estado'] == 'pe' and f.get('rx_maos') and f['sem_arma'] and L._decide(S, f, False) == ('espera',) and not X._recusa(S, f, ('espera',)); n = len(S['log']); L._rendem(S); R['e a luta segue sem repetir a frase'] = len(S['log']) == n and not S['fim']
    T0 = copy.deepcopy(S); fe = nm(T0, 'Ana')[0]; [gira(T0, fe) for _ in range(3)]; R['a ordem sem voz: a voz volta, rende-se'] = fe['estado'] == 'rendido' and any('a voz voltou' in x for x in T0['log'])
    T1 = copy.deepcopy(S); fe, be = nm(T1, 'Ana', 'Gil'); X._golpeou(T1, be, fe, L.arma_de(T1, be), 1, 'tronco'); L._rendem(T1); R['a ordem sem voz: bateram nele, apanha a arma, e a luta pergunta'] = fe['estado'] == 'pe' and not fe['sem_arma'] and not fe.get('rx_maos') and any('bateram' in x for x in T1['paradas'])
    L.ordem(T1, 'Ana: render'); L._rendem(T1); R['e pode mandar outra vez'] = bool(fe.get('rx_maos'))
    T2 = copy.deepcopy(S); fe, be, le = nm(T2, 'Ana', 'Gil', 'Leo'); L.ordem(T2, 'Ana: atacar'); antes = json.dumps(T2, sort_keys=True, default=str); q = L.situacao(T2); [G.junta('luta.opcoes', T2, x) for x in T2['L']]; r = X._recusa(T2, fe, ('golpe',))
    R['a pergunta da tela não fecha as mãos, nem escreve no registro'] = json.dumps(T2, sort_keys=True, default=str) == antes and bool(fe.get('rx_maos')); R['e com a ordem nova a tela já não a mostra entregue'] = 'de mãos abertas' not in q and not r and not X._entregues(T2, be)
    gira(T2, fe); R['a ordem nova fecha as mãos no turno dela, e o registro diz'] = not fe.get('rx_maos') and any('fecha as mãos' in x for x in T2['log'])
    T2 = copy.deepcopy(S); fe = nm(T2, 'Ana')[0]; T2['ordens'].pop('Ana'); antes = json.dumps(T2, sort_keys=True, default=str); L.situacao(T2); ig = json.dumps(T2, sort_keys=True, default=str) == antes; gira(T2, fe); R['a ordem guardada por um decreto: a tela não muda nada, e ele continua entregue'] = ig and bool(fe.get('rx_maos')) and bool(X._recusa(T2, fe, ('golpe',)))
    # quem abriu as mãos: a gente poupa, a fera não; quem as fechou uma vez, ninguém poupa mais
    T3 = copy.deepcopy(S); fe, ru, be = nm(T3, 'Ana', 'Rui', 'Gil'); be['x'] = fe['x'] + L.frente(fe); fe['pv'] = 1; ru['pv'] = ru['pvmax']; ac = L._decide(T3, be, False); R['a gente vai noutro'] = ac[0] != 'golpe' or ac[1] is not fe and (ac[1] or {}).get('nome') != 'Ana'; R['e ninguém fica marcado de rendido'] = fe['estado'] == 'pe'
    ru['estado'] = 'caido'; R['só ele de pé: esperam a voz'] = L._decide(T3, be, False) == ('espera',); fe['rx_traiu'] = True; R['quem abriu e fechou, já não poupam'] = L._decide(T3, be, False) != ('espera',)
    T4 = abre([g('Ana', controla=True)], [bichos.bicho('lobo', nome='Gil')]); fe, be = nm(T4, 'Ana', 'Gil'); fe['rx_maos'] = True; R['a fera não sabe o que é'] = X._entregues(T4, be) == []
    # (o problema medido: 7% chegavam a render-se) 1 em 3 do PV, sem voz por 2 turnos, dois contra dois: agora chegam quase todos
    n = rende = 0
    for s in range(60):
        L.semente(5000 + s); T5 = L.nova([g('a1'), g('a2')], [g('b1', nv=50), g('b2', nv=50)], quieto=True, var=True, inicio='colado'); fe = nm(T5, 'a1')[0]; X.poe(T5, fe, 'calado', 2, 'b1'); fe['pv'] = fe['pvmax'] // 3; L.ordem(T5, 'a1: render'); L.corre(T5); n += (T5.get('conta') or {}).get('rx_maos', 0) > 0; rende += fe['estado'] == 'rendido'
    R[f'de {n} que abriram as mãos, {rende} chegaram a render-se (ao menos 80%)'] = n >= 50 and rende >= .8 * n
    S, f, b, dito = manda(0); L._rendem(S); R['com voz, a ordem vale na hora, como sempre'] = f['estado'] == 'rendido' and not dito
    fins = []
    for s in range(12):                                      # inteira, salva e reaberta a cada turno
        L.semente(70 + s); S = L.nova([g('Ana', controla=True), g('Rui')], [g('Gil'), g('Leo')], quieto=True, var=True, inicio='colado'); X.poe(S, nm(S, 'Ana')[0], 'calado', 2, 'Gil'); L.ordem(S, 'Ana: render'); T0 = json.loads(json.dumps(S)); L.D.r.seed(s); L.corre(S); L.D.r.seed(s)
        while not T0['fim'] and T0['r'] < T.MAX_RODADAS: L.passo(T0); T0 = json.loads(json.dumps(T0))
        L.corre(T0); fins.append((S['fim'] in ('A', 'B'), _resumo(S) == _resumo(T0)))
    R['12 lutas com a ordem sem voz: acabam, e reabertas dão igual'] = all(a and b for a, b in fins)
    sem = 0; maos = rend = 0                                 # lutas inteiras, todo mundo a calar todo mundo: nenhuma sem fim
    @G.em('luta.rodada', 1)
    def _cala(S): [X.poe(S, f, 'calado', 3, '') for f in L.de_pe(S) if S.get('prova_cala')]
    for s in range(60):
        L.semente(900 + s); S = L.nova([g('a1', nv=30), g('a2', nv=30)], [g('b1', nv=30), g('b2', nv=30)], quieto=True, var=True); S['prova_cala'] = 1; L.corre(S); sem += S['fim'] in (None, 'empate') or S['r'] >= T.MAX_RODADAS; maos += (S.get('conta') or {}).get('rx_maos', 0); rend += sum(f['estado'] == 'rendido' for f in S['L'])
    G._REG['luta.rodada'] = [x for x in G._REG['luta.rodada'] if x[1] is not _cala]
    R['60 lutas com todos calados: todas acabam'] = sem == 0; R['e houve quem abrisse as mãos'] = maos > 0
    ruins = [k for k, v in R.items() if not v]; diz('EV4 quem não tem voz para se render', not ruins, ruins or f'{maos} de mãos abertas, {rend} rendidos em 60 lutas')


# ---------- EV5 ----------
def ev5():
    pior = {}; R = {}
    for chefe in (False, True):
        for k in TX.CALEJA:
            S = abre(); f = nm(S, 'Gil')[0]; f['moral'] = 'firme' if chefe else 'comum'; n = 0
            for _ in range(8): S['r'] += 1; X.poe(S, f, k, 3, 'Ana'); f['turnos_n'] += 1; n += bool(X._rx(S, f, k)); X._turno(S, f)
            pior[k, chefe] = n; R[f'{k}{" (chefe)" if chefe else ""}'] = n <= (TX.PRENDE_CHEFE if chefe else TX.PRENDE_MAX)
    # o laço: todo mundo com toque de raio, encharcado, colado: cada toque para nele mesmo
    S = abre(tempo=['chuva']); a, f = nm(S, 'Ana', 'Gil'); cont = [0]; era = X.toca
    X.toca(S, a, f, 'raio', 50); R['uma reação não puxa outra'] = S['conta']['rx_reacoes'] == 1 and 'rx_dentro' not in S
    ruins = [k for k, v in R.items() if not v]; diz('EV5 os freios', not ruins, ruins or 'turnos em 8: ' + ', '.join(f'{k} {v}' for (k, c), v in pior.items() if not c) + '; no chefe: ' + ', '.join(f'{k} {v}' for (k, c), v in pior.items() if c))


# ---------- EV6 ----------
def _resumo(S): return hashlib.sha1(json.dumps([S['log'], S['r'], S['fim'], [(f['nome'], f['pv'], f['x'], f['estado'], f['fol']) for f in S['L']]], ensure_ascii=False, default=str).encode()).hexdigest()


def ev6():
    R = {}; chamou = []
    lados = [lambda: ([g('a1'), g('a2', 'lança')], [g('b1', 'machado'), g('b2', 'arco')]), lambda: ([g('a1', 'malho'), druida('a2', ('seta', 'prender'), trad='arcano', molde='mago')], [g('b1'), bichos.bicho('lobo', nome='b2')]), lambda: ([g('a1', nv=90, c=3)], [bichos.bicho('urso', nome='b1')])]
    dif = 0
    import armas_var; era_j = armas_var.jeito; armas_var.jeito = lambda *a, **k: None      # o JEITO da arma (área 5) vale só com S['var'] e muda o dado por si: fica de fora, que aqui se mede o que é dos estados
    for i, la in enumerate(lados):
        for s in range(25):
            r = []
            for v in (False, True): L.semente(1000 * i + s); a, b = la(); S = L.nova(a, b, var=v); L.corre(S); r.append(_resumo(S)); chamou += [k for k in S if k.startswith('rx_')] + [k for f in S['L'] for k in f if k.startswith('rx')]
            dif += r[0] != r[1]
    armas_var.jeito = era_j
    R[f'sem estado nem toque, igual dado por dado ({len(lados) * 25} lutas)'] = dif == 0 and not chamou
    S = abre(var=False, tempo=['chuva']); a, f = nm(S, 'Ana', 'Gil'); antes = json.dumps(S, sort_keys=True, default=str); q = (X.poe(S, f, 'preso', 2, 'Ana'), X.esta(S, f, 'encharcado'), X.tira(S, f, 'tudo'), X.toca(S, a, f, 'raio', 9), X.racha(S, f, None), X.nevoa(S, 0, 1, 2), X.pode_saltar(S, f), X.calada(S, f, 'fogo', 'arma', a), X.fim(S))
    R["sem S['var'], nada pega nem escreve"] = not any(q) and json.dumps(S, sort_keys=True, default=str) == antes
    # salva e reabre no meio dos estados
    bom = 0; N = 12; viu = {}
    for s in range(N):
        def nasce():
            L.semente(s); S = L.nova([g('a1', 'malho'), druida('a2', ('granizo', 'espinho'))], [g('b1'), g('b2')], quieto=False, var=True, tempo=['chuva'] if s % 3 == 0 else None); S['L'][0]['arma']['ess'] = [['raio', 2]]; S['L'][2]['arma']['ess'] = [['som', 2]]; S['L'][2]['veneno'] = [2, 6]
            L.passo(S)
            for f, k in zip(S['L'], ('preso', 'confuso', 'gelado', 'calado')): X.poe(S, f, k, 2, 'b1' if f['lado'] == 'A' else 'a1')
            X.nevoa(S, 0, 1, 3); X.racha(S, S['L'][3], 'tronco', 3); return S
        S = nasce(); L.D.r.seed(77 + s); L.corre(S); um = _resumo(S); viu.update(S.get('rx_vistas') or {})
        S = json.loads(json.dumps(nasce(), ensure_ascii=False)); L.D.r.seed(77 + s); n = 0
        while not S['fim'] and S['r'] < T.MAX_RODADAS: L.passo(S); S = json.loads(json.dumps(S, ensure_ascii=False))
        L.corre(S); bom += um == _resumo(S)
    R['salva e reabre a cada turno: segue igual'] = bom == N
    ruins = [k for k, v in R.items() if not v]; diz('EV6 o que não muda, e a luta salva no meio', not ruins, ruins or f'{len(lados) * 25} lutas iguais; {N} reabertas iguais, com {", ".join(sorted(viu))}')
    if ruins: print('   ', dif, bom, sorted(set(chamou)))


# ---------- EV7 ----------
def ev7():
    import provas_reacoes, estado, caderno
    R = {}; provas_reacoes._pouca_conta()      # (a tela com um ensaio só por ordem: aqui se olha o que aparece, não o quanto rende)
    S = abre(); a, f = nm(S, 'Ana', 'Gil'); a['controla'] = True; X.poe(S, f, 'encharcado', 3, 'Ana'); q = L.situacao(S); R['o estado se vê, o que arma é "?"'] = 'encharcado, 3 turnos [?]' in q and 'raio' not in q
    X._aconteceu(S, f, 'salta', 'raio'); R['visto nesta luta, aparece'] = 'encharcado, 3 turnos [raio, ?]' in L.situacao(S); S.pop('rx_vistas'); a['rx_sabe'] = ['comb/salta', 'comb/prende', 'comb/nevoa', 'comb/afunda']; R['com as páginas, sai o "?"'] = 'encharcado, 3 turnos [raio, gelo, fogo, peso]' in L.situacao(S)
    tela = json.dumps([x for x in S['log']], ensure_ascii=False); R['a mesa não diz nome de reação que não houve'] = not any(r['nome'] in tela for r in TX.REACOES.values())
    R['nenhuma página traz número'] = not any(ch.isdigit() for k in TX.VISTO for ch in X.pagina(k))
    # a ordem
    S = abre(); a, o = nm(S, 'Ana', 'Rui'); a['controla'] = True; X.poe(S, o, 'preso', 2, 'Gil:ferro'); X.poe(S, o, 'encharcado', 3, 'Gil'); o['x'] = a['x']
    def erro(txt, f=a, S=S):
        try: L.ordem(S, txt); return ''
        except SystemExit as e: return str(e)
    R['opção na tela'] = any(x['k'] == 'rx_soltar' and x['ordem'] == 'soltar Rui' for x in G.junta('luta.opcoes', S, a)); R['a tela inteira sai'] = 'soltar Rui' in L.situacao(S)
    R['recusa: nada a soltar'] = 'não há o que soltar' in erro('Ana: soltar'); R['recusa: quem não está'] = 'soltar quem' in erro('Ana: soltar Gil'); R['recusa: sem fogo'] = 'não tem fogo' in erro('Ana: soltar Rui com fogo'); R['aceita'] = erro('Ana: soltar rui') == ''
    ac = L._decide(S, a, False); R['vira a ação'] = ac == ('rx_soltar', 'Rui', False); G.algum('luta.acao', S, a, ac); R['tira o que mais prende'] = not X.esta(S, o, 'preso') and X.esta(S, o, 'encharcado')
    S2 = abre(); o = nm(S2, 'Rui')[0]; o['controla'] = True; X.poe(S2, o, 'preso', 2, 'Gil:ferro'); R['do ferro, sozinho não'] = 'alguém ao lado' in erro('Rui: soltar', o, S2)
    # o robô: solta, poupa o seu, prefere o armado
    S = abre(b=[g('Gil'), g('Leo')]); f, o = nm(S, 'Gil', 'Leo'); X.poe(S, o, 'confuso', 1, 'Ana'); o['x'] = f['x']; R['quem não tem ordem solta o seu'] = X._decide(S, f, False) == ('rx_soltar', 'Leo', False)
    S = abre(); f, a, r = nm(S, 'Gil', 'Ana', 'Rui'); f['arma']['golpe'] = 'impacto'; r['pv'] //= 2; X.poe(S, a, 'gelado', 1, 'Gil'); R['e bate no que está armado'] = (X._alvo(S, f, [(a, 0), (r, 0)]) or [None])[0] is a
    S = abre(b=[druida('Gil', ('raio', 'seta'), trad='arcano', molde='mago'), g('Leo')], tempo=['chuva']); f, o, a = nm(S, 'Gil', 'Leo', 'Ana'); f['x'] = 4 if a['x'] <= 0 else -4; f['mana'] = 99; f['_restam'] = 2; ac = X._decide(S, f, False); livre = M.escolhe(S, f); R['não solta o raio com o seu molhado e colado'] = livre and livre[1] == 'raio' and ac and ac[1] != 'raio'
    antes = json.dumps(S, sort_keys=True, default=str); [G.junta('luta.linha', S, x) for x in S['L']]; G.junta('luta.lugar', S); [G.junta('luta.opcoes', S, x) for x in S['L']]; [X.pronta(S, a, x, e) for x in S['L'] for e in ('raio', 'fogo', 'gelo', 'som')]; [X._alvo(S, f, [(x, 0)]) for x in S['L']]; R['olhar não muda nada'] = json.dumps(S, sort_keys=True, default=str) == antes
    R['chuva: a tela diz que todos estão molhados'] = 'todos encharcados [?]' in L.situacao(S)
    # a página, num mundo de verdade
    E, pid = provas_reacoes.mundo(True, 1); S = abre(); f = nm(S, 'Ana')[0]; f['controla'] = True; S['rx_vistas'] = {'prende': 1, 'salta': 2}
    ef = G.junta('luta.volta', E, S, f, pid, []); ef = [x for x in ef if 'comb/' in str(x)]; estado.aplica(E, 'variedade', ef, texto='prova'); R['uma página, a mais forte'] = len(ef) == 1 and caderno.sabe(E['gente'][pid], 'comb/salta') and not caderno.sabe(E['gente'][pid], 'comb/prende')
    F = estado.lutador(E, pid); S2 = abre([F]); R['a página vai com ele para a luta seguinte'] = F.get('rx_sabe') == ['comb/salta'] == nm(S2, F['nome'])[0].get('rx_sabe')
    mid = next((k for k, l in E['lugares'].items() if 'alarme' in l), None) or next((k for k, l in E['lugares'].items() if l.get('tipo') == 'masmorra'), None)
    if mid: S['rx_barulho'] = 2; S['masmorra'] = mid; q = E['lugares'][mid].get('alarme', 0) or 0; X._depois(E, S); X._depois(E, S); R['o estrondo sobe o alarme em 1, uma vez'] = (E['lugares'][mid].get('alarme', 0) or 0) == q + 1
    provas_reacoes._pouca_conta()
    ruins = [k for k, v in R.items() if not v]; diz('EV7 a tela, a ordem, o robô e o caderno', not ruins, ruins or f'{len(R)} conferências')


# ---------- EV10 ----------
def _bando(com=(), sem=3, lida=None, **k):
    A = lambda m: [g('Ana', nv=50, controla=m), druida('Rui', ('raio', 'granizo', 'seta'), trad='arcano', molde='mago')]
    L.semente(sem); S = L.nova(A(bool(com)), [g('Gil', mat='placa'), g('Leo', mat='placa')], quieto=False, var=True, **dict(dict(inicio='colado'), **k)); X.leva_preparo(S, lambda f: (lida or {}).get(f['nome'], '')); S['r'] = 1; S['comecou'] = True; return S


def ev10():
    R = {}; leva = []
    for li in ({}, {'Ana': 'salteador'}, {'Ana': 'ladino'}, {'Ana': 'guarda', 'Rui': 'mago'}): leva.append([[x.get('rx_leva') for x in _bando(m, lida=li)['L']] for m in ((), (1,))])
    R['o mesmo corpo leva o mesmo, comandado ou não'] = all(a == b for a, b in leva) and any(a[0] for a, _ in leva)
    def erro(S, txt):
        try: L.ordem(S, txt); return ''
        except SystemExit as e: return str(e)
    def tem(S, *ks): a = nm(S, 'Ana')[0]; a['rx_leva'] = list(ks); return a
    def faz(S, txt): q = erro(S, txt); a = nm(S, 'Ana')[0]; ac = L._decide(S, a, False) if not q else None; ac and G.algum('luta.acao', S, a, ac); return q
    for txt, k, conf in (('jogar balde em Gil', 'balde', lambda e: X.esta(S, e, 'encharcado')), ('jogar o balde de água no Gil', 'balde', lambda e: X.esta(S, e, 'encharcado')), ('usar gelo em Gil', 'gelo', lambda e: X.esta(S, e, 'gelado')), ('jogar a bilha de azeite no Gil', 'azeite', lambda e: X._est(e, 'untado')),
                         ('atirar tocha em Gil', 'tocha', lambda e: any(x for x in e['filetes'])), ('joga', 'balde', None)):
        S = _bando((1,)); a = tem(S, k, 'corpo'); e = nm(S, 'Gil')[0]
        if conf is None: R['outra palavra não é daqui'] = X._ordem_preparo(S, a, txt) is None; continue
        q = faz(S, f'Ana: {txt}'); R[f'`{txt}`: faz, e gasta'] = not q and bool(conf(e)) and a['rx_leva'] == ['corpo']; R[f'`{txt}`: outra vez, já não tem'] = 'não tem' in erro(S, f'Ana: {txt}')
    for txt in ('pôr o corpo em Gil', 'usar o corpo no Gil'):
        S = _bando((1,)); a = tem(S, 'corpo'); e = nm(S, 'Gil')[0]; R[f'`{txt}`: no seco, recusa e diz por quê'] = 'molhado' in erro(S, f'Ana: {txt}') and a['rx_leva'] == ['corpo']; X.poe(S, e, 'encharcado', 3, ''); fol = a['fol']; R[f'`{txt}`: no molhado, vai'] = not faz(S, f'Ana: {txt}') and a['fol'] < fol
    S = _bando((1,)); a = tem(S, 'balde', 'azeite', 'gelo'); e, o = nm(S, 'Gil', 'Leo'); e['x'] = a['x'] + 6 * L.frente(a); R['longe: recusa'] = 'longe' in erro(S, 'Ana: jogar balde em Gil'); R['quem?'] = 'não há' in erro(S, 'Ana: jogar balde em Zeca'); e['x'] = a['x'] + L.frente(a); X.poe(S, e, 'encharcado', 3, '')
    R['azeite no molhado: recusa'] = 'escorre' in erro(S, 'Ana: jogar azeite em Gil'); R['já está: recusa'] = 'já está assim' in erro(S, 'Ana: jogar balde em Gil'); R['recusar não gasta nada'] = a['rx_leva'] == ['balde', 'azeite', 'gelo']
    S = _bando((1,)); a = tem(S, 'balde'); e = nm(S, 'Gil')[0]; erro(S, 'Ana: jogar balde em Gil'); ac = L._decide(S, a, False); e['estado'] = 'caido'; i = len(S['log']); G.algum('luta.acao', S, a, ac); R['ele caiu antes: a luta para, e o balde fica'] = a['rx_leva'] == ['balde'] and any('não está de pé' in str(x) for x in S.get('paradas') or [])
    # a tela: o que ele tem, e a linha só quando há quem aproveite
    S = _bando((1,)); a = tem(S, 'balde'); nm(S, 'Rui')[0]['x'] = a['x'] - 3 * L.frente(a); S['fila'] = ['Ana', 'Rui', 'Gil', 'Leo']; q = L.situacao(S); R['a tela mostra o que ele tem à mão, e de quão longe'] = 'à mão: um balde de água (até 2 casas)' in q; op = [o for o in G.junta('luta.opcoes', S, a) if o['k'] == 'rx_prepara']; R['o lançador de raio ao lado: a tela oferece o balde'] = len(op) == 1 and op[0]['ordem'].startswith('jogar balde em ') and 'raio' not in str(op) and 'Rui aproveita já: ?' in op[0]['faz']; S['rx_vistas'] = ['salta']; R['  e, vista a reação, diz qual'] = 'Rui aproveita já: O raio que salta' in str(G.junta('luta.opcoes', S, a)); S.pop('rx_vistas'); R['e a ordem oferecida é aceita'] = op and not erro(S, f"Ana: {op[0]['ordem']}")
    S = _bando((1,)); a = tem(S, 'balde'); nm(S, 'Rui')[0]['estado'] = 'caido'; op = [o for o in G.junta('luta.opcoes', S, a) if o['k'] == 'rx_prepara']; R['ninguém aproveita: a linha diz isso, e a ordem vale assim mesmo'] = len(op) == 1 and op[0]['pode'] and 'ninguém dos seus aproveita agora' in op[0]['faz'] and not erro(S, 'Ana: jogar balde em Gil')
    S = _bando((1,)); a = tem(S, 'tocha', 'azeite', 'corpo', 'balde'); a['x'] = nm(S, 'Gil')[0]['x'] - L.frente(a); nm(S, 'Rui')[0]['x'] = a['x'] - 3 * L.frente(a); S['fila'] = ['Ana', 'Rui', 'Gil', 'Leo']; op = [o for o in G.junta('luta.opcoes', S, a) if o['k'] == 'rx_prepara']; R['tudo o que ele leva aparece, e primeiro o que já tem par'] = {o['nome'] for o in op} == {'A tocha', 'A bilha de azeite', 'O balde de água'} and 'aproveita já' in op[0]['faz'] + op[1]['faz'] and all('aproveita já' not in o['faz'] for o in op[2:])
    nm(S, 'Gil')[0]['x'] = nm(S, 'Leo')[0]['x'] = a['x'] + 6 * L.frente(a); op = [o for o in G.junta('luta.opcoes', S, a) if o['k'] == 'rx_prepara']; R['longe: aparece com o porquê'] = len(op) == 3 and all(not o['pode'] and 'longe (até' in o['porque'] for o in op)
    S = _bando((1,)); a = tem(S, 'balde', 'gelo'); R['a palavra maior não é daqui (`usar água benta`)'] = all(X._ordem_preparo(S, a, t) is None for t in ('usar água benta em Gil', 'jogar água benta em Gil', 'usar gelo eterno em Gil', 'jogar pedra de gelo em Gil', 'jogar')); R['o nome inteiro é'] = all(X._ordem_preparo(S, a, t) is not None for t in ('jogar água em Gil', 'jogar o balde de água em Gil', 'usar gelo de poço em Gil', 'jogar o saco de gelo no Gil'))
    S = _bando((1,), tempo=['chuva']); a = tem(S, 'gelo'); e = nm(S, 'Gil')[0]; faz(S, 'Ana: jogar gelo em Gil'); ferro = X.esta(S, e, 'gelado'); S = abre(b=[g('Gil', mat='couro')], tempo=['chuva']); a = tem(S, 'gelo'); e = nm(S, 'Gil')[0]; faz(S, 'Ana: jogar gelo em Gil'); R['o gelo no molhado: em quem está de ferro, gela; sem ferro, segura'] = ferro and X.esta(S, e, 'preso') and 'prende' in (S.get('rx_vistas') or ())
    antes = json.dumps(S, sort_keys=True, default=str); L.situacao(S); G.junta('luta.opcoes', S, a); R['olhar não muda nada'] = json.dumps(S, sort_keys=True, default=str) == antes
    # a segunda metade tem de sair antes de ele se mexer; e quem está para derrubar bate, em vez de armar
    def arma(fila, *leva, pv=1.0, com=False):
        S = _bando((1,) if com else ()); a, m, e, o = nm(S, 'Ana', 'Rui', 'Gil', 'Leo'); a['rx_leva'] = list(leva); a['x'] = e['x'] - L.frente(a); m['x'] = a['x'] - 3 * L.frente(a); o['x'] = e['x'] + 9 * L.frente(a); e['pv'] = max(1, int(e['pvmax'] * pv)); S['fila'] = fila; return S, a, e
    antes_, depois_ = ['Rui', 'Gil', 'Leo'], ['Gil', 'Rui', 'Leo']
    R['quem não tem ordem joga o balde se o do raio age antes do molhado'] = X._prepara(*arma(antes_, 'balde')[:2]) == ('rx_prepara', 'balde', 'Gil'); R['  e não joga se ele se seca antes'] = X._prepara(*arma(depois_, 'balde')[:2]) is None; R['  nem no que um golpe derruba'] = X._prepara(*arma(antes_, 'balde', pv=.05)[:2]) is None
    fz = lambda S, a: next(x['faz'] for x in G.junta('luta.opcoes', S, a) if x['k'] == 'rx_prepara'); S, a, _ = arma(['Ana'] + antes_, 'balde', com=True); q1 = fz(S, a); S, a, _ = arma(['Ana'] + depois_, 'balde', com=True); q2 = fz(S, a); S, a, _ = arma([], 'balde', com=True); q3 = fz(S, a)
    R['a tela sabe a ordem de agir: já, ninguém, ou se agir antes'] = 'Rui aproveita já' in q1 and 'ninguém dos seus aproveita agora' in q2 and 'Rui aproveita, se agir antes de Gil' in q3
    S, a, e = arma(antes_, 'tocha', com=True); q1 = fz(S, a); X.poe(S, e, 'gelado', 1, ''); q2 = fz(S, a); R['a tocha avisa quando não há nele o que acender, e só então'] = 'só isto' in q1 and 'só isto' not in q2
    # o ferro gelado: quem não tem martelo racha com o corpo
    S, a, e = arma(antes_, 'corpo', com=True); R['no ferro seco, o corpo não faz mais'] = 'ferro gelado' in erro(S, 'Ana: pôr o corpo em Gil'); X.poe(S, e, 'gelado', 1, ''); S['rx_vistas'] = ['trinca']; q = fz(S, a); L.semente(5); n = 0
    for i in range(12): S, a, e = arma(antes_, 'corpo', com=True); X.poe(S, e, 'gelado', 1, ''); faz(S, 'Ana: pôr o corpo em Gil'); n += (e.get('rx_n') or {}).get('trinca', 0)
    R['no ferro gelado, o corpo atrás do golpe racha'] = 'racha' in q and n >= 4
    # o que a linha diz que ele emenda, no turno sai; e o que ela não diz não se gasta
    def turno(leva, mat, arma='espada', com=None):
        """o balde em Gil, em 12 lutas: (a linha, quantas vezes saiu com a segunda metade: o corpo ou o gelo, quantas vezes a coisa guardada continuou com ela)"""
        sai = fica = 0
        for s in range(12):
            L.semente(s); S = L.nova([g('Ana', arma, controla=True)] + ([com()] if com else []), [g('Gil', mat=mat)], quieto=True, var=True, inicio='colado'); a, e = nm(S, 'Ana', 'Gil'); a['ini'] = 99; a['rx_leva'] = list(leva); com and S['L'][1].update(x=a['x'] - (0 if S['L'][1]['nome'] == 'Bia' else 3 * L.frente(a)), ini=98)
            q = next(o['faz'] for o in G.junta('luta.opcoes', S, a) if o['ordem'].startswith('jogar balde')); L.ordem(S, 'Ana: jogar balde em Gil')
            while not (S.get('conta') or {}).get('rx_faz_balde') and S['r'] < 3: L.passo(S)
            c = S.get('conta') or {}; sai += bool(c.get('rx_faz_corpo') or c.get('rx_faz_gelo')); fica += leva[-1] in (a.get('rx_leva') or ())
        return q, sai, fica
    q, sai, fica = turno(['balde', 'gelo'], 'couro'); R['só ela, com balde e gelo: a linha diz `só isto`, e o gelo fica'] = 'só isto' in q and sai == 0 and fica == 12
    q, sai, fica = turno(['balde', 'gelo'], 'couro', com=lambda: g('Bia')); R['com um dos seus colado: a linha diz o gelo, e ele vai'] = 'Ana emenda com gelo de poço' in q and sai >= 11
    q, sai, fica = turno(['corpo', 'balde'], 'malha'); R['com balde e corpo: a linha diz o corpo, e ele vai'] = 'Ana emenda com o peso do corpo' in q and sai >= 11
    q, sai, fica = turno(['corpo', 'balde'], 'malha', com=lambda: druida('Rui', ('raio', 'seta'), trad='arcano', molde='mago')); R['quem aproveita é o do raio: a linha diz ele, e o corpo não lhe tira o molhado'] = 'Rui aproveita' in q and 'emenda' not in q and sai == 0
    S = abre(b=[g('Gil', mat='couro')]); S['L'] += []; L.semente(3); S = L.nova([g('Ana', controla=True), g('Bia')], [g('Gil', mat='couro')], quieto=True, var=True, inicio='colado'); a, e = nm(S, 'Ana', 'Gil'); a['rx_leva'] = ['balde', 'gelo']; S['r'] = 1; nm(S, 'Bia')[0]['x'] = a['x']
    cheio = X._emenda(S, a, 'balde', e); e['pv'] = max(1, X._golpe(S, a, e)); R['a emenda passa pelas condições de quem arma: no que um golpe derruba, só a coisa dita se gasta'] = cheio == 'gelo' and X._emenda(S, a, 'balde', e) is None
    # lutas inteiras: ela, mandada pelo que a tela oferece, contra ela sem comando nenhum
    conta = {}
    for m in (True, False):
        r = 0
        for s in range(40):
            L.semente(300 + s); S = L.nova([g('Ana', 'malho', controla=m), druida('Rui', ('raio', 'granizo', 'seta'), trad='arcano', molde='mago')], [g('Gil', mat='placa'), g('Leo', mat='placa')], quieto=True, var=True, inicio='colado'); X.leva_preparo(S, lambda f: 'guarda' if f['nome'] == 'Ana' else ''); a = nm(S, 'Ana')[0]
            while not S['fim'] and S['r'] < T.MAX_RODADAS:
                op = [o for o in G.junta('luta.opcoes', S, a) if o['k'] == 'rx_prepara' and (o['ordem'].startswith('pôr o corpo') or any(w in o['faz'] for w in (' aproveita já: ', ' aproveita, se agir antes de ', ' pegue: ', ' emenda ')))] if m and a['estado'] == 'pe' else []
                if op and (S['ordens'].get('Ana') or {}).get('acao') != 'var': L.ordem(S, f"Ana: {op[0]['ordem']}")
                L.passo(S)
            r += bool(S.get('rx_vistas'))
        conta[m] = r
    R[f'em 40 lutas, com reação: {conta[True]} com ela comandada, {conta[False]} sem comando'] = conta[True] >= max(8, .6 * conta[False])
    ruins = [k for k, v in R.items() if not v]; diz('EV10 quem o jogador comanda arma como os outros', not ruins, ruins or f'{len(R)} conferências; {conta[True]} e {conta[False]} lutas de 40 com reação, com e sem comando')


# ---------- a força de cada reação: a mesma luta, o mesmo dado, com quem a arme e sem quem a arme ----------
# Quem bate forte (a1, com o toque da reação na arma) e um companheiro fraco (a2), que gasta 1 ação para armar cada vez. Na outra luta ninguém arma, e a2 bate: a ação gasta está na conta.
# (o toque de a1, o que a2 faz com a ação, quem são os outros, como é a luta, em quem: um inimigo ou 'a1'). None no lugar da ação: o estado vem sozinho, e a outra luta é a mesma sem a reação
def _veneno(S, f, e): e['veneno'] = [max(1, int(e['pvmax'] * .03)), 3]
def _arde(S, f, e): L._filete(S, e, max(1, int(e['pvmax'] * .05)), 3, 'fogo')
def _sangra(S, f, e): L._filete(S, e, max(1, int(e['pvmax'] * .05)), 4, 'ferida')
def _soltar(S, f, e): f['arma']['efeitos'] = dict(f['arma'].get('efeitos') or {}, brasa=True); X._acao(S, f, ['rx_soltar', e['nome'], True])
_E = lambda k, n=2, modo='': lambda S, f, e: X.poe(S, e, k, n, f['nome'] + modo)
_T = lambda ess: lambda S, f, e: X.toca(S, f, e, ess)
_P2 = lambda mat='malha', fam='espada', **k: lambda: [g(x, fam, mat, **dict(OUTROS, **k)) for x in ('b1', 'b2')]
FORTE = dict(nv=75, c=2); FRACO = (('lança', 'malha'), dict(nv=40, c=1)); OUTROS = dict(nv=35, c=2)
CENAS_RX = {
 'chamariz': ('raio', _E('marcado', 3), _P2(), dict(roupa='couro')), 'salta': ('raio', _E('encharcado', 3), _P2(), dict(roupa='couro')), 'prende': ('gelo', _E('encharcado', 3), _P2(), {}), 'trinca': ('impacto', _E('gelado', 1), _P2('placa'), {}),
 'derrete': ('raio+fogo', _E('gelado', 1), _P2(), dict(roupa='couro')), 'nevoa': ('fogo', _E('encharcado', 3), lambda: [g('b1', nv=50), g('b2', 'arco', 'couro', nv=50)], {}), 'pega': ('fogo', lambda S, f, e: e.setdefault('est', {}).update(untado=2), _P2(), {}), 'estoura': ('fogo', _veneno, _P2(), {}),
 'queima_raiz': ('fogo', _E('preso', 2, ':raiz'), _P2(), {}), 'espalha': ('vento', _arde, _P2(), {}), 'estilhaca': ('som', None, _P2('placa'), {}), 'afunda': ('peso', _E('encharcado', 3), _P2(), {}),
 'desnorteia': ('som', _E('cego', 2), _P2(), {}), 'cobra': ('tempo', _sangra, _P2(), {}), 'nao_sai': ('passagem', _E('ancorado', 2), _P2(), {}),
 'lava': (None, None, _P2(), {}, 'a1'), 'limpa': (None, _T('sal'), _P2(), {}, 'a1'), 'cauteriza': (None, _soltar, _P2(), {}, 'a1'), 'revela': ('luz', None, _P2(), {}),      # quem está ao lado da própria sombra (a Sombra de Pé), e a luz na arma: ninguém gasta ação para armar, quem se escondeu foi o outro
}
_PV = dict(arma=None, por=None)


def _um_rx(k, i, arma, vale=True):
    c = CENAS_RX[k]; toque, faz, B, kw = c[:4]; kw = dict(kw); cat = kw.pop('c', FORTE['c']); roupa = kw.pop('roupa', None); serve = X._SERVE.get(k); L.semente(9000 + 5000 * list(CENAS_RX).index(k) + i)
    S = L.nova([g('a1', 'maça' if toque == 'impacto' else 'espada', **dict(FORTE, c=cat)), g('a2', FRACO[0][0], roupa or FRACO[0][1], **FRACO[1])], B(), quieto=True, var=True, **{'inicio': 'colado', **kw}); a1, b1 = nm(S, 'a1', 'b1')
    if toque == 'impacto': a1['arma']['golpe'] = 'impacto'
    elif toque: a1['arma']['ess'] = [[t, 2 - j] for j, t in enumerate(toque.split('+'))]
    if k in ('lava', 'limpa'): a1['veneno'] = [max(1, int(a1['pvmax'] * (.08 if k == 'lava' else .045))), 5]
    if k in ('lava', 'cauteriza'): L._filete(S, a1, max(1, int(a1['pvmax'] * (.06 if k == 'cauteriza' else .02))), 5, 'ferida')
    if k == 'revela': b1.setdefault('fxv', {})['sombra'] = 3
    if k == 'lava' and not vale: a1['rx_n'] = dict(lava=99)
    if serve and not vale: X._SERVE[k] = lambda *a: False
    _PV.update(arma=faz if arma else None, por=k)
    try: L.corre(S)
    finally: X._SERVE.update({k: serve} if serve else {}); _PV.update(arma=None, por=None)
    return 1 if S['fim'] == 'A' else 0 if S['fim'] == 'B' else .5, (S.get('conta') or {}).get('rx_' + k, 0)


def forca_rx(k, n, so_reacao=False):
    """(pontos, o erro, quantas por luta, a vitória sem ela) da reação k: com quem a arme contra sem ninguém que a arme. so_reacao: contra a mesma luta com o estado posto e a reação desligada"""
    so = so_reacao or CENAS_RX[k][1] is None; d = []; v = base = 0
    for i in range(n): a, q = _um_rx(k, i, True); b, _ = _um_rx(k, i, so, not so); d.append(a - b); v += q; base += b
    m = sum(d) / n; return 100 * m, 100 * (sum((x - m) ** 2 for x in d) / n / n) ** .5, v / n, 100 * base / n


@G.em('luta.decide', 1)
def _decide_prova(S, f, pagou):
    k = _PV['por']
    if not _PV['arma'] or f['nome'] != 'a2' or f['chao']: return None
    a = L.por_nome(S, 'a1')
    if not a or a['estado'] != 'pe': return None
    if len(CENAS_RX[k]) > 4: al = [a] if L.dist(a, f) <= 1 and (X._SERVE[k](S, f, a, 0, None) if k in X._SERVE else X._sangue(a)) and (a.get('rx_n') or {}).get(k, 0) < TX.RX_LUTA and a.get('rx_r') != S['r'] else []
    elif k == 'chamariz': al = [] if a['chao'] or len(L.inimigos(S, f)) < 2 or any(X.esta(S, e, 'marcado') for e in L.inimigos(S, f)) else L.inimigos(S, f)
    else: al = [] if a['chao'] else [e for e in L.inimigos(S, f) if L.dist(e, f) <= 2 and L.dist(e, a) <= 1 and (e.get('rx_n') or {}).get(k, 0) < TX.RX_LUTA and not X._SERVE[k](S, a, e, 10, 'tronco') and e.get('pv_t') != S['r'] and e['pv'] > e['pvmax'] * .15]
    return ('prova_arma', min(al, key=lambda e: (e['pv'], e['nome']))['nome']) if al else None


@G.em('luta.acao', 1)
def _acao_prova(S, f, ac):
    if ac[0] != 'prova_arma': return False
    e = L.por_nome(S, ac[1]); e['pv_t'] = S['r']; _PV['arma'](S, f, e); return True


# ---------- EV8 e EV9 ----------
def _corre(a, b, n, sem, antes=None, **k):
    L.semente(sem); v = 0; C = {}
    for _ in range(n):
        S = L.nova(a(), b(), quieto=True, var=True, **k)
        if antes: antes(S)
        L.corre(S); v += 1 if S['fim'] == 'A' else 0 if S['fim'] == 'B' else .5
        for x, y in (S.get('conta') or {}).items(): C[x] = C.get(x, 0) + y
    return 100 * v / n, C


def _par(A, B, n, sem, liga, **k):
    """a mesma luta com o mesmo dado, com e sem: liga(True/False) antes de cada uma. (pontos, o erro, a contagem do lado com)"""
    d = []; C = {}
    for i in range(n):
        r = []
        for com in (True, False):
            liga(com); L.semente(sem + i); S = L.nova(A(), B(), quieto=True, var=True, **k); L.corre(S); r.append(1 if S['fim'] == 'A' else 0 if S['fim'] == 'B' else .5)
            if com:
                for x, y in (S.get('conta') or {}).items(): C[x] = C.get(x, 0) + y
        d.append(r[0] - r[1])
    liga(True); m = sum(d) / n; return 100 * m, 100 * (sum((x - m) ** 2 for x in d) / n / n) ** .5, C


def _espinho(n, sem):
    """quem sabe o granizo e o espinho e gela para o malho dos seus, contra o mesmo lançador que não olha o malho: (pontos, erro, a contagem)"""
    era = X._gela; A = lambda: [g('a1', 'malho'), druida('a2', ('granizo', 'espinho'))]; B = lambda: [g('b1', mat='placa'), g('b2', mat='placa')]
    def liga(com): X._gela = era if com else lambda S, f: None
    return _par(A, B, n, sem, liga)


def ev8(n=560):
    era = X.poe; A = lambda: [g('a1', 'malho'), druida('a2', ('granizo',))]; B = lambda: [g('b1', mat='placa'), g('b2', mat='placa')]
    def liga(com): X.poe = era if com else lambda *a, **k: False
    d, erro, C = _par(A, B, n, 21000, liga)
    diz('EV8a o granizo e o malho contra a placa: o gelo que trinca, com o mesmo dado nos dois lados (de +2 a +10)', 2 <= d <= 10, f'{d:+.1f} pontos (erro {erro:.1f}); {C.get("rx_trinca", 0) / n:.2f} trinco por luta')
    d, erro, C = _espinho(n, 81000); diz('EV8e a conta de quem joga: o lançador que sabe os dois, e gela para o malho, contra ele mesmo só de espinho, o melhor feitiço que tem (de +2 a +10)', 2 <= d <= 10, f'{d:+.1f} pontos (erro {erro:.1f}); {C.get("rx_trinca", 0) / n:.2f} trinco por luta')
    # o raio com os seus molhados e colados: o alvo leva o mesmo raio, e o salto só fere os seus
    S = abre(); x, f, o, longe = nm(S, 'Ana', 'Gil', 'Rui', 'Leo'); x['x'] = o['x'] = f['x']; longe['x'] = f['x'] + 6; [X.poe(S, y, 'encharcado', 3, '') for y in (x, o, f)]; X.toca(S, x, f, 'raio', 40)
    perde = [y['pvmax'] - y['pv'] for y in (x, o, longe, f)]; diz('EV8b o raio no molhado com os seus molhados e colados: o salto só tira dos seus, e mais deles que do inimigo', perde == [20, 20, 0, 30], f'você {perde[0]}, o companheiro {perde[1]}, os inimigos {perde[2] + perde[3]}')
    # quem lança escolhe o gelo pelo martelo dos seus
    def quer(arma='malho', mat='placa', perto=True, gelado=False, mana=None):
        S = L.nova([g('a1', arma), druida('a2', ('granizo', 'espinho'))], [g('b1', mat=mat), g('b2', mat=mat)], quieto=True, var=True, inicio='colado' if perto else 'longe'); a, b = nm(S, 'a2', 'b1'); S['r'] = 1; a['_restam'] = 2
        if gelado: X.poe(S, b, 'gelado', 1, 'a2')
        if mana is not None: a['mana'] = mana
        q = X._gela(S, a); return q[1] if q else None
    R = dict(martelo=quer() == 'granizo', espada=quer('espada') is None, couro=quer(mat='couro') is None, longe=quer(perto=False) is None, ja_ha_um_gelado=quer(gelado=True) is None, sem_mana=quer(mana=0) is None)
    S = L.nova([g('a1', 'malho'), druida('a2', ('granizo', 'espinho'))], [g('b1', mat='placa'), g('b2', mat='placa')], quieto=True, var=True, inicio='colado'); a = nm(S, 'a2')[0]; S['r'] = 1; a['_restam'] = 2; R['um por rodada'] = bool(X._gela(S, a)) and X._gela(S, a) is None
    S = abre([g('Ana', 'arco', 'couro'), g('Rui')]); a, f, o = nm(S, 'Rui', 'Gil', 'Leo'); a['arma']['ess'] = [['fogo', 1]]; X.poe(S, f, 'encharcado', 3, 'Ana'); q = X._alvo(S, a, [(f, 0), (o, 0)]); R['o fogo não vai no molhado quando a névoa cega os seus'] = q is not None and q[0] is o
    # o lançador que tem o elemento da reação procura quem já está armado para ele; e na chuva só se derruba quem ainda está inteiro e tem outro dos seus colado
    S = L.nova([g('a1'), druida('a2', ('granizo', 'espinho'))], [g('b1'), g('b2')], quieto=True, var=True, inicio='colado'); a, b, o = nm(S, 'a2', 'b1', 'b2'); S['r'] = 1; a['_restam'] = 2; R['ninguém armado: não procura'] = X._encaixa(S, a) is None
    X.poe(S, o, 'encharcado', 3, 'a1'); q = X._encaixa(S, a); R['o gelo procura o molhado'] = bool(q) and q[1:3] == ('granizo', 'b2'); R['uma vez por rodada'] = X._encaixa(S, a) is None
    S['r'] = 2; a['mana'] = 0; R['sem Mana não procura'] = X._encaixa(S, a) is None
    S = abre(tempo=['chuva']); a, m, e = nm(S, 'Ana', 'Rui', 'Gil'); R['na chuva, quem não tem esse jeito não vai'] = not X._vale_na_chuva(S, a, e); a['rx_corpo_ja'] = True; R['na chuva, com um dos seus colado'] = X._vale_na_chuva(S, a, e); e['pv'] = e['pvmax'] // 3; R['na chuva, o já ferido não vale'] = not X._vale_na_chuva(S, a, e); e['pv'] = e['pvmax']; m['x'] = e['x'] + 5; R['na chuva, sozinho não vale'] = not X._vale_na_chuva(S, a, e)
    ruins = [k for k, v in R.items() if not v]; diz('EV8c quem escolhe: o gelo pelo martelo dos seus, o fogo longe do molhado, o elemento em quem está armado', not ruins, ruins or f'{len(R)} conferências')


def ev8d(n=20):
    """cada uma das dezenove, armada por um companheiro que gasta a ação: acontece na luta, e a média delas vale a ação. (uma a uma, com o erro pequeno: `mede`)"""
    # raras: o mesmo limite (.25); a que sai rara em 24 lutas é contada de novo em 200, que 24 é pouca conta
    F = {k: forca_rx(k, n) for k in CENAS_RX}; falta = [k for k in X.REACOES if k not in CENAS_RX]; raras = [k for k, v in F.items() if v[2] < .25 and forca_rx(k, 200)[2] < .25]; m = sum(v[0] for v in F.values()) / len(F)
    diz('EV8d as dezenove reações têm cena, acontecem nela, e a média paga a ação de armar (de 0 a +12; o erro da média é de uns 3)', not falta and not raras and 0 <= m <= 12, f'média {m:+.1f}; ' + (f'sem cena {falta}, raras {raras}' if falta or raras else f'de {min(v[2] for v in F.values()):.1f} a {max(v[2] for v in F.values()):.1f} por luta'))


def mede(n):
    """a força de cada reação, uma a uma: de +2 a +10 contando a ação gasta (folga de 1, e mais o erro da conta: a mesma do provas_reacoes)"""
    ruim = []
    for k in CENAS_RX:
        p, e, v, b = forca_rx(k, n); ok = 2 - 1 - e <= p <= 10 + 1 + e; ruim += [] if ok else [k]
        print(f"{'ok  ' if ok else 'FORA'}  {X.REACOES[k]['nome']:<24}{p:+5.1f} (erro {e:.1f}; sem ela {b:.0f}%)  {v:.2f} por luta", flush=True)
    series = [_espinho(n, x) for x in (7000, 30000, 81000, 140000)]; d = sum(x[0] for x in series) / 4; e = sum(x[1] ** 2 for x in series) ** .5 / 4; ok = 2 <= d <= 10; ruim += [] if ok else ['espinho']
    print(f"{'ok  ' if ok else 'FORA'}  quem gela para o malho, contra quem só lança o espinho: {d:+.1f} (erro {e:.1f}), em quatro séries: {', '.join(f'{x[0]:+.1f}' for x in series)}")
    c, Q = _do_mundo(4800); v = {x for k in c if k != 'seca' for x in Q.get(k, {})}; f = {k: 100 * a / b for k, (a, b) in c.items()}; fg = lambda k: (f[k] * (100 - f[k]) / c[k][1]) ** .5; ok = len(v) >= 8 and all(25 - fg(k) <= y <= 50 + fg(k) if k not in ('seca', 'corredor', 'noite') else y < (10 if k == 'seca' else 50) for k, y in f.items()); ruim += [] if ok else ['frequência']
    print(f"{'ok  ' if ok else 'FORA'}  a frequência, em 4800 lutas: {', '.join(f'{k} {f[k]:.0f}%' for k in sorted(f))}; {len(v)} reações diferentes (oito ou mais)");
    acima, tx, _ = _toma(Q, 150); ruim += acima; print(f"{'FORA' if acima else 'ok  '}  quem toma o lugar: {tx}")
    V_ = _turmas(400, True); ruins = [(q, C) for q, C in V_ if (tt := sum(C.values())) >= 100 and max(C.values()) / tt > .5 + 1.5 * (.25 / tt) ** .5]; ruim += ['turma fixa'] * bool(ruins); print(f"{'FORA' if ruins else 'ok  '}  dez turmas fixas, em 400 lutas cada uma, uma reação passa de metade (nas que tiveram 100 reações ou mais; folga de um erro e meio): {ruins or 'em nenhuma'}; {[f'{100 * max(C.values()) / sum(C.values()):.0f}% de {sum(C.values())}' for _, C in V_]}")
    p, e, k = _vale_preparar(6000); ruim += ['preparar'] * (p + 1.5 * e < 0); print(f"{'ok  ' if p + 1.5 * e >= 0 else 'FORA'}  preparar, em {k} pares do mundo: {p:+.1f} (erro {e:.1f})"); return ruim


ONDE = ('chuva', 'estrada', 'rua', 'estrada na chuva', 'chuva', 'corredor', 'rua', 'estrada na chuva', 'chuva', 'noite', 'rua', 'estrada')      # a roda dos lugares: mais lutas onde o que se cobra é mais apertado


@functools.cache
def _gente_do_mundo(s):
    """a gente do mundo de prova s que se arma: (o mundo, [(nível, quem)] em ordem, ficha(quem))"""
    import estado, pickle, provas_reacoes as PR
    lida = ('guarda', 'aventureiro', 'capitão', 'caçador', 'mago', 'druida', 'bruxa', 'sacerdote', 'ladino', 'bardo', 'encantador', 'mercador', 'ferreiro', 'aprendiz', 'curandeiro', 'nobre', 'senhor')
    E, pid = PR.mundo(True, s); F = {}
    def ficha(k):
        if k not in F: F[k] = pickle.dumps(PR.q(estado.lutador, E, k))
        return pickle.loads(F[k])
    return E, sorted((p['nivel'], k) for k, p in E['gente'].items() if p['estado'] == 'vivo' and k != pid and p.get('papel') in lida and p['nivel'] >= 8), ficha


def _abre_ali(E, a, b, lug, semente, dia):      # (a e b vêm copiados)
    """a luta de a contra b naquele lugar, com o que cada lado leva naquele dia"""
    import reacoes
    L.semente(semente); S = L.nova(a, b, quieto=True, var=True, tempo=['chuva'] if 'chuva' in lug else ['escuro'] if lug == 'noite' else None, lugar=dict(largura=1) if lug == 'corredor' else None)
    E['relogio']['dia'] = dia; reacoes._arma_gente(E, S, None); return S


def _houve(S): return set(S.get('rx_vistas') or ()) | ({'pega'} if (S.get('conta') or {}).get('combina_untado_fogo') else set())      # o feitiço de fogo no azeite conta como o azeite que pega: é o motor que o faz, e a mesa vê o mesmo


def _do_mundo(n):
    """as lutas com a gente que o mundo gera, cada uma num dia: a estrada (dois ou três salteadores), seca ou com chuva, a chuva, a rua (com quem lance, ou sem), o corredor de um só e a noite. {onde: [com reação, lutas]}, e {onde: {a reação: em quantas lutas}}"""
    import batida; T_ = {}; Q = {}
    for s in range(1, 7):      # seis mundos: com dois, a gente daqueles dois decidia a conta. O limite é o mesmo
        E, gente, ficha = _gente_do_mundo(s); r = random.Random(s)
        for i in range(n // 6):
            j = r.randrange(len(gente) - 8); q = r.sample(gente[j:j + 8], 4); lug = ONDE[i % len(ONDE)]
            b = [batida._monta(d) for d in batida._salteadores(2 + (i % 3 == 0), q[0][0], r)] if 'estrada' in lug else [ficha(k) for _, k in q[2:]]
            S = _abre_ali(E, [ficha(k) for _, k in q[:2]], b, lug, 900 + i, 1 + i % 300); onde = lug if lug != 'rua' else 'magia' if any(X._lancador(f) for f in S['L']) else 'seca'; L.corre(S); c = T_.setdefault(onde, [0, 0]); v = _houve(S); c[0] += bool(v); c[1] += 1
            for k in v: q_ = Q.setdefault(onde, {}); q_[k] = q_.get(k, 0) + 1
    return T_, Q


def _turmas(n, luta):
    """dez turmas fixas, em n dias cada uma: [(quem são, {o quê: quantas vezes})]. Com luta, contra gente variada, na estrada e na chuva: as reações que houve. Sem luta, na chuva e contra os mesmos dois: o que levou"""
    import batida; V_ = []
    for s in (1, 2):
        E, gente, ficha = _gente_do_mundo(s); r = random.Random(s + 9)
        for t in range(5):
            j = r.randrange(4, len(gente) - 12); a = [k for _, k in r.sample(gente[j:j + 8], 2)]; outros = [k for _, k in gente[max(0, j - 10):j + 20] if k not in a]; C = {}; b = [ficha(k) for k in r.sample(outros, 2)]
            for i in range(n):
                lug = ('estrada', 'rua', 'chuva', 'estrada na chuva')[i % 4] if luta else 'chuva'
                if luta: b = [batida._monta(d) for d in batida._salteadores(2 + (i % 3 == 0), gente[j][0], r)] if 'estrada' in lug else [ficha(k) for k in r.sample(outros, 2)]
                S = _abre_ali(E, [ficha(k) for k in a], copy.deepcopy(b), lug, s * 1000 + t * 100 + i, 1 + i)
                if luta: L.corre(S); v = _houve(S)
                else: A = [f for f in S['L'] if f['lado'] == 'A']; v = [' '.join(sorted({c for f in A for c in f.get('rx_leva') or () if c != 'corpo'} | {'o corpo' for f in A if f.get('rx_corpo_ja')})) or 'nada']
                for k in v: C[k] = C.get(k, 0) + 1
            V_.append((' e '.join(E['gente'][k]['nome'] for k in a), C))
    return V_


def _vale_preparar(n):
    """a mesma luta do mundo com o que o lado A levou e sem isso (o lado B sem nada), nos seis lugares, só onde A levou alguma coisa: (pontos, erro, pares). Quem levou e não usou lutou a mesma luta"""
    import batida; d = []
    for s in (1, 2):
        E, gente, ficha = _gente_do_mundo(s); r = random.Random(s + 90); i = 0; ja = len(d)
        while len(d) - ja < n // 2:
            i += 1; j = r.randrange(len(gente) - 8); q = r.sample(gente[j:j + 8], 4); lug = ('estrada', 'chuva', 'rua', 'corredor', 'noite', 'estrada na chuva')[i % 6]; v = []
            b = [batida._monta(x) for x in batida._salteadores(2 + (i % 3 == 0), q[0][0], r)] if 'estrada' in lug else [ficha(k) for _, k in q[2:]]
            for com in (True, False):
                S = _abre_ali(E, [ficha(k) for _, k in q[:2]], copy.deepcopy(b), lug, s * 1000 + i, 1 + i % 300); A = [f for f in S['L'] if f['lado'] == 'A']; ja_ = any(f.get('rx_corpo_ja') for f in A)
                if not ja_ and not any(set(f.get('rx_leva') or ()) - {'corpo'} for f in A): break
                for f in S['L']:
                    if f['lado'] == 'B' or not com: f.pop('rx_leva', None); f.pop('rx_corpo_ja', None)
                L.semente(s * 1000 + i); L.corre(S); v.append(1 if S['fim'] == 'A' else 0 if S['fim'] == 'B' else .5)
                if com and not ja_ and not any(k.startswith('rx_faz') for k in S.get('conta') or {}): v.append(v[0]); break
            if v: d.append(v[0] - v[1])
    m = sum(d) / len(d); return 100 * m, 100 * (sum((x - m) ** 2 for x in d) / len(d) / len(d)) ** .5, len(d)


def _toma(Q, piso=100):
    """(os lugares onde uma reação passa de metade das que houve ali, ou as duas primeiras passam de 85%; o texto; os julgados). Só se julga onde houve `piso` reações ou mais; a folga é um erro da conta"""
    acima = []; tx = []; julga = []
    for k in Q:
        q = sorted(Q[k].values(), reverse=True); tt = sum(q)
        if tt < piso: continue
        y = max(Q[k], key=Q[k].get); p, p2 = q[0] / tt, sum(q[:2]) / tt; julga.append(k); tx.append(f"{k}: {X.REACOES[y]['nome']}, {100 * p:.0f}% de {tt}; as duas primeiras, {100 * p2:.0f}%")
        if p > .5 + (.25 / tt) ** .5 or p2 > .85 + (.1275 / tt) ** .5: acima.append(k)
    return acima, ' · '.join(tx), julga


def ev9(n=2700):      # eram 900: com poucas lutas o erro da conta passava da folga. O limite é o mesmo
    c, Q = _do_mundo(n); usa = [k for k in c if k in ('chuva', 'estrada', 'magia', 'estrada na chuva')]; m = 100 * sum(c[k][0] for k in usa) / sum(c[k][1] for k in usa); s = 100 * c['seca'][0] / c['seca'][1]
    diz('EV9 a frequência, com a gente do mundo: de 25% a 50% nas lutas com magia, fogo ou chuva; menos de 10% nas outras', 25 <= m <= 50 and s < 10, f'{m:.0f}% e {s:.0f}%')
    # cada fatia por si (a folga é um erro da conta dela), e nenhuma reação toma o lugar das outras
    P_ = {k: (100 * a / b, 100 * (a / b * (1 - a / b) / b) ** .5) for k, (a, b) in c.items()}; ruins = [k for k in usa if not 25 - P_[k][1] <= P_[k][0] <= 50]
    diz('EV9b cada fatia por si: a chuva, a estrada, a estrada na chuva e a magia, de 25% a 50% cada uma', not ruins and set(usa) == {'chuva', 'estrada', 'magia', 'estrada na chuva'}, ', '.join(f'{k} {P_[k][0]:.0f}% de {c[k][1]}' for k in sorted(c)))
    T_ = {}
    for k in usa:
        for x, v in Q.get(k, {}).items(): T_[x] = T_.get(x, 0) + v
    t = sum(T_.values()); x = max(T_, key=T_.get); fundo = 100 * Q['chuva'].get('afunda', 0) / c['chuva'][1]
    acima, tx, julga = _toma(Q); diz('EV9d onde houve 100 reações ou mais (a chuva e a estrada na chuva têm de estar aí), nenhuma passa de metade, nem as duas primeiras de 85%', not acima and {'chuva', 'estrada na chuva'} <= set(julga), tx)
    diz('EV9c nenhuma reação passa de metade das que houve; cinco ou mais aparecem; e O fundo, em no máximo 45% das lutas de chuva', T_[x] <= .5 * t and len(T_) >= 5 and fundo <= 45, f"{X.REACOES[x]['nome']}, {100 * T_[x] / t:.0f}% de {t}; {len(T_)} reações; O fundo, em {fundo:.0f}% da chuva")
    V_ = _turmas(40, False); ruins = [q for q, C in V_ if max(C.values()) > 32 or len(C) < 2]
    diz('EV9e dez turmas fixas, contra os mesmos dois, em 40 dias de chuva: nenhuma leva sempre a mesma coisa (a mais repetida, em 32 deles no máximo)', not ruins and len(V_) == 10, ruins or f'a mais repetida, {max(max(C.values()) for _, C in V_)} de 40; de {min(len(C) for _, C in V_)} a {max(len(C) for _, C in V_)} coisas diferentes')
    p, e, k = _vale_preparar(1500); diz('EV9f preparar não tira pontos: a mesma luta do mundo com e sem o que se levou, em 1500 pares (zero ou mais, com um erro da conta de folga)', p + e >= 0 and k >= 1500, f'{p:+.1f} pontos (erro {e:.1f}), em {k} pares')


if __name__ == '__main__':
    t = time.time(); so = sys.argv[1:] == ['regras']
    if sys.argv[1:2] == ['mede'] and (len(sys.argv) < 3 or sys.argv[2].isdigit()): sys.exit(1 if mede(int((sys.argv[2:] or [600])[0])) else 0)
    if sys.argv[1:] and not so: sys.exit('uso: python3 provas_estados_var.py [regras | mede [N]]')
    import inspect; falta = [f'{m.__name__}.{x}' for m, x in ((L, '_nao_anda'), (L, '_passo'), (L, '_derruba'), (L, '_anda'), (L, '_moral'), (L, '_fecha_luta'), (M, '_molhado')) if '_rea(' not in inspect.getsource(getattr(m, x))]
    diz('EV0 as linhas da área 2 nos arquivos grandes', not falta, falta)
    for fn in (ev1, ev2, ev3, ev4, ev5, ev6, ev7, ev10) + (() if so else (ev8, ev8d, ev9)): fn()
    ruins = [k for k, v in RES.items() if not v]; print(f"\n{len(RES) - len(ruins)} de {len(RES)} em {time.time() - t:.0f} s" + (f' · FALHAS: {ruins}' if ruins else '')); sys.exit(1 if ruins else 0)
