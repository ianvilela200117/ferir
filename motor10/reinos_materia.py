"""reinos_materia.py — MOTOR 10, A ETAPA DA VARIEDADE: AS DUAS MATÉRIAS QUE SÓ HÁ LÁ FORA (área 12, §15 do desenho): o linho-de-jura, de Quitânia, e a barba-do-fundo, de Grundar. Parte de
reinos.py, que o importa e chama; não entra em MODULOS. A forma é a da área 1 (tabelas_materiais.py): sem ela nesta cópia, nada daqui existe, e o jogo é o mesmo.

De onde vêm: da loja da cidade acordada (reinos_vida, `_repoe`: até 3 da barba e 1 do linho por semana); nenhuma tem veio em Belogar. Para que servem na mão: a Jura de linho (Juramento) gasta um
fio, e a sopa de três dias (Candeia) aceita a barba em vez da prata. O QUE COBRAM, numa peça: o linho, o primeiro golpe certo de cada luta custa 2% do PV máximo de quem bate; a barba, a cada 28
dias em uso, a mágoa mais velha de quem a usa sobe 1. O que cala cada uma mora no `cuida` da área 1."""
import ganchos as G
import reinos as R

LINHO, BARBA = 'linho-de-jura', 'barba-do-fundo'
PV, DIAS = .02, 28                                         # o que o linho bebe; de quanto em quanto a barba lembra


def entra():
    """as duas fichas na tabela da área 1 (e o cuidado delas), uma vez; False se ela não está nesta cópia"""
    try: import tabelas_materiais as TM; _p, _t, MAT = TM._p, TM._t, TM.MATERIAL
    except ModuleNotFoundError as e:
        if e.name != 'tabelas_materiais': raise
        return False
    except AttributeError: return False                    # uma tabela de mentira, de prova
    if LINHO not in MAT:
        _p(LINHO, 'linho de jura', 'erva', 2, 'sangue', 'linho pardo', 'escurece no dia em que alguém promete perto dele', 'pede uma gota: o primeiro golpe que você acerta em cada luta lhe custa 2% do PV máximo', ('luta.golpeou',),
           'lavar em água corrente: cala o defeito e a essência até o dia seguinte', _t('mão', 'importa quem fia', ('fiado com quem vai usar', dict(pede=dict(com='dono'), da=dict(soma=4))), ('fiado por mão alheia: depressa', dict(custa=dict(blocos=-.2), da=dict(defeito=2)))),
           ('campo de Quitânia',), 'escrivã, cobrador, noiva com medo', ('escriba', 'sacerdote'), 1.2, 'Amarra acordo como quem amarra saco.', lei={'r_quitania': 'taxado'},
           tira=dict(teto=4, volta=30, preparo=('não prometer nada no dia', 'luva', 'foice sem ferrugem'), perigo='corta a mão: ferida leve'), na_mao='é o que a Jura de linho gasta, em Juramento')
    if BARBA not in MAT:
        _p(BARBA, 'barba do fundo', 'erva', 1, 'mente', 'musgo pálido', 'vira-se para quem fala', 'lembra o que você não quer: a cada 28 dias em uso, a sua mágoa mais velha sobe 1', ('virada',),
           'um bloco ao sol: cala o defeito e a essência até a noite', _t('escuro', 'a luz a mata', ('sem lume nenhum', dict(pede=dict(escuro=1), da=dict(soma=3))), ('ao clarão da forja', dict(da=dict(defeito=2)))),
           ('caverna de Grundar',), 'quem interroga preso; taverneiro de mina', ('curandeiro', 'bruxa'), 1.1, 'A horta escuta.', lei={'r_grundar': 'taxado'},
           tira=dict(teto=5, volta=20, preparo=('vir sem lume', 'vir calado', 'saco de couro'), perigo='você diz em voz alta o que calava, e quem está perto ouve'), na_mao='é o que faz a sopa de três dias, em Candeia')
    MAT[LINHO]['dono'], MAT[BARBA]['dono'] = 'r_quitania', 'r_grundar'
    C = getattr(_defeito(), 'CUIDA', None)
    if isinstance(C, dict): C.setdefault(LINHO, ('lava a peça em água corrente', {}, 1, True)); C.setdefault(BARBA, ('deixa a peça um bloco ao sol', {}, 1, True))
    return True
def _defeito():
    try: import materiais_defeito as X; return X
    except ModuleNotFoundError as e:
        if e.name != 'materiais_defeito': raise


@G.em('luta.golpeou', ordem=60)
def _golpeou(S, a, e, w, dano, parte):
    """o linho bebe uma vez por luta, no primeiro golpe certo, e nunca derruba"""
    X = _defeito()
    if not X or a.get('linho_bebeu') or not X._itens(S, a): return
    d = X.dose_de(S, a, LINHO)
    if not d: return
    import luta
    a['linho_bebeu'] = True; n = min(a['pv'] - 1, max(1, round(PV * d * a['pvmax'])))
    if n > 0: a['pv'] -= n; luta.diz(S, f"    o linho de {a['nome']} pede a gota dele: {n} de PV"); X.sofreu(S, a, LINHO, 'pv', n, dito=True)      # entra na conta que a tela do ato e a MESA dizem


def virada(E):
    """a barba lembra: a cada 28 dias seguidos com a peça em uso, a mágoa mais velha de quem a usa sobe 1 (o jogador não guarda mágoa na ficha: a peça diz o que ouviu, e é do Mestre narrar)"""
    import estado
    try: import materiais as A
    except ModuleNotFoundError as e:
        if e.name != 'materiais': raise
        return []
    d = E['relogio']['dia']; O = R._oc(E, 'reinos/barba') or {}; usa = {i: it for i, it in E['itens']['itens'].items() if it.get('materia_de') == BARBA and it.get('uso') and it.get('dono') in E['gente'] and A.cobra(it) and A.dose(it) and not A.da_peca(E, i).get('calma')}
    if not usa and not O: return []
    novo = {i: O[i] if (O.get(i) or [None])[0] == it['dono'] else [it['dono'], d] for i, it in usa.items()}; ef = []; L = []
    for i, (q, d0) in list(novo.items()):
        if d - d0 < DIAS: continue
        novo[i] = [q, d]; g = E['gente'][q]; M = [(m.get('dia', 0), k) for k, m in enumerate(g.get('memoria') or []) if (m.get('peso') or 0) < 0]
        if g.get('jogador'): L.append(f"{usa[i]['nome']} murmura, no escuro, a mágoa mais velha dele. Não o deixa esquecer.")
        elif M: import gente; m = g['memoria'][min(M)[1]]; ef += gente.lembra(E, q, m.get('de'), 'a peça lembrou o que ele queria esquecer', -1)
    if novo != O or ef: estado.aplica(E, 'reino', [['mundo', 'oculto', 'reinos/barba', 'poe', novo or None]] + ef, texto='(segredo do Mestre) a barba-do-fundo conta os dias')
    if L: E['turno'].setdefault('notas', []).extend(L)
    return L


entra()
