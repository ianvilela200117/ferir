#!/usr/bin/env python3
"""provas_catalogo.py — MOTOR 10: AS PROVAS DO CATÁLOGO (a equipe do Dia 310: nenhuma habilidade muda).

CT1 O FARO DE TRILHA: soma nas duas contas do rastro (o que a mesa lê e o dado são o mesmo número), enxerga no escuro sem passar do que o escuro tira, e a marca vem.
CT2 O PASSO MANSO: soma no andar escondido e no escutar; a falha por pouco não o entrega (na sala, com o dragão, na rua); do Mestre, quem não esperava ninguém perde o primeiro turno.
CT3 A MARCHA LONGA: o dia de caminho cansa menos em quem a tem e em quantos o grau deixa, uma conta por dia, nunca abaixo de zero.
CT4 A PICADA: a estrada comprida e o ermo longe encurtam pelo que a mesa disse antes; pede corte, cansa, fica aberta do Perito; não soma com o Pé de Estrada.
HB17 NENHUMA MUDA: cada chave do catálogo tem quem a leia (LEITOR) e, na cena mínima, com e sem ela, o número muda.
HB18 NENHUM GRAU MUDO: cada habilidade, em cada degrau, muda um número, e a tela da subida o diz.
Uso: python3 provas_catalogo.py [N] [so=CT1,HB17,...]
"""
import copy, inspect, os, sys, importlib
import tabelas as T, tabelas_mundo as M, tabelas_habilidades as H, tabelas_catalogo as C
import estado, habilidade as HB, catalogo as CT, luta, teste
import provas_bancada as PB
from provas_bancada import quieto, recusa, prata, descansa


def _fim(nome, R): mau = [k for k, v in R.items() if not v]; return (nome, f"{len(R)} conferidas" + (': ERRADO: ' + ' · '.join(mau[:8]) if mau else ''), not mau)
def poe(E, pid, k, g, origem=None):
    """a pessoa com a habilidade k no grau g (a prova não mede como se chega lá)"""
    E['gente'][pid].setdefault('habilidades', {})[k] = dict(grau=g, marcas=0, origem=origem or ('legado' if g == H.GM else 'mestre'), desde=1, dia_grau=0, feitos=[dict(dia=1, como='a prova')] * max(0, g - 3), usada=None); return E


def mundo(hab=None, lugar=None):
    """o mundo da prova, com a pessoa inteira e as habilidades pedidas ({chave: grau})"""
    E, pid = PB.mundo(); descansa(E, pid)
    for k, g in (hab or {}).items(): poe(E, pid, k, g)
    if lugar: E['gente'][pid]['lugar'] = lugar
    return E, pid


def outro(E, pid, n=1):
    """n pessoas vivas do lugar, que podem andar com ela"""
    lid = E['gente'][pid]['lugar']; qs = [q for q, x in E['gente'].items() if q != pid and x['estado'] == 'vivo' and x['lugar'] == lid and x.get('idade', 30) > 15]
    if len(qs) < n:
        for q, x in E['gente'].items():
            if len(qs) >= n: break
            if q != pid and q not in qs and x['estado'] == 'vivo' and x.get('idade', 30) > 15: x['lugar'] = lid; qs.append(q)
    for q in qs[:n]: E['gente'][q]['corpo'] = dict(fome=0, sono=0, cansaco=0); E['gente'][q]['habilidades'] = {}
    return qs[:n]


def marcas(E, pid, k): return E['gente'][pid]['habilidades'][k]['marcas']


# ============================================================ NO CAMINHO ============================================================
def ermo_de(E, blocos):
    """(um ermo a tantos blocos, o povoado de onde se vai a ele)"""
    for k, l in E['lugares'].items():
        if l.get('tipo') == 'ermo' and l.get('longe') == blocos:
            v = next((v for v in l['vizinhos'] if (E['lugares'][v].get('pop') or 0) > 0), None)
            if v: return k, v
    sys.exit(f'o mundo da prova não tem ermo a {blocos} blocos')


def ct1(n):
    import caca, tabelas_caca as K
    R = {}
    for g in range(6):
        E, pid = mundo({'faro_trilha': g}); p = E['gente'][pid]; E0, _ = mundo(); p0 = E0['gente'][pid]
        R[f'a conta da mesa, {H.CURTO[g]}'] = caca._soma(E, p, 'rastro') - caca._soma(E0, p0, 'rastro') == H.num('faro_trilha', 'mais', g)
        R[f'no escuro, {H.CURTO[g]}'] = CT.faro(E, p, True) - CT.faro(E, p) == min(H.num('faro_trilha', 'noite', g), -K.RASTRO_ESCURO)
    er, casa = ermo_de(mundo()[0], 1); E, pid = mundo({'faro_trilha': 3}, casa); vis = caca._soma(E, E['gente'][pid], 'rastro'); r0 = None
    for i in range(30):                                     # o dado da procura leva a mesma soma que a mesa leu, e diz o nome
        F = copy.deepcopy(E); quieto(caca.sair, F, pid, er, None, 1); r0 = next((r for r in F['turno']['dados'] if 'rastrear' in r['o_que']), None)
        if r0: break
    R['o dado leva a conta da mesa'] = bool(r0) and r0['mais'] + r0['pena'] == vis; R['o dado diz o nome'] = bool(r0) and '(com o Faro de Trilha +2)' in teste.diz(F, r0)
    R['a marca vem'] = marcas(F, pid, 'faro_trilha') > 0 or H.dureza(1 - CT.chance_do(F, r0)) == 1
    # o rastro de sangue leva também
    E, pid = mundo({'faro_trilha': 5}, casa); quieto(caca.sair, E, pid, er, None, 3); s = caca.saida(E['gente'][pid]); esp = next(e for e in caca.bichos_de(E, er) if not caca._E(e)['chefe'])
    if s:
        s = dict(s, fase='procura', encontro=None, sangue=dict(especie=esp, feridos=[dict(pv=9, feridas=[])], escuro=False, vezes=0, quando=estado.agora(E))); caca._marca(E, pid, s, 'a prova'); k0 = len(E['turno']['dados']); quieto(caca.sangue, E, pid)
        r1 = next(r for r in E['turno']['dados'][k0:] if 'sangue' in r['o_que']); R['o sangue também'] = any(x[1] == 4 for x in r1.get('unica') or [])
    R['o estado fica inteiro'] = not estado.valida(E)
    return _fim('CT1 O FARO DE TRILHA', R)


def _na_masmorra(E, pid):
    import masmorra
    mid = next(k for k, l in E['lugares'].items() if l.get('tipo') == 'masmorra' and l.get('longe') == 1); E['gente'][pid]['lugar'] = E['lugares'][mid]['vizinhos'][0]; quieto(masmorra.descer, E, pid, mid)
    return mid, E['gente'][pid]['marca']['masmorra'], [k for k, l in E['lugares'].items() if l.get('masmorra') == mid and masmorra.ocupada(E, k) and not l.get('dragao')]


def ct2(n):
    import manha, masmorra, unica_gente
    R = {}
    for t_, contra in (('escondido', 34), ('escutar', 30)):
        base = manha.chance(*mundo(), t_, contra=contra)[0]; ant = base
        for g in range(6):
            E, pid = mundo({'passo_manso': g}); ch = manha.chance(E, pid, t_, contra=contra)[0]; r = quieto(manha.testa, E, pid, t_, contra=contra)
            R[f'{t_} {H.CURTO[g]}: a mesa'] = ch >= ant and ch > base; ant = ch; R[f'{t_} {H.CURTO[g]}: o dado é o da mesa'] = abs(CT.chance_do(E, r) - ch) < 1e-9; R[f'{t_} {H.CURTO[g]}: o nome'] = f"o Passo Manso +{H.num('passo_manso', 'mais', g)}" in teste.diz(E, r)
    E, pid = mundo({'passo_manso': 3}); R['não soma no que não é calado'] = manha.chance(E, pid, 'desarmar', cat=0)[0] == manha.chance(*mundo(), 'desarmar', cat=0)[0]
    fake = lambda m: dict(quem=pid, teste='escondido', passou=m >= 0, margem=m)
    R['a falha por pouco'] = CT.por_pouco(E, fake(-2)) and not CT.por_pouco(E, fake(-3)) and not CT.por_pouco(E, fake(1)); R['sem ela, falhou é falhou'] = not CT.por_pouco(mundo()[0], fake(-1))
    # a sala que não esperava ninguém
    def sala(g, at):
        E, pid = mundo({'passo_manso': g} if g is not None else None); mid, d, salas = _na_masmorra(E, pid); s = salas[0]; E['lugares'][s]['atento'] = at; E['lugares'][mid]['alarme'] = 0; L = []
        return E, pid, quieto(masmorra._ve_quem, E, pid, s, L), L
    _, _, e4, L4 = sala(4, 0); _, _, e3, _ = sala(3, 0); _, _, e0, _ = sala(None, 0); R['do Mestre, a sala perde o primeiro turno'] = e4['surpresa'] == 'B' and any('o Passo Manso' in x for x in L4) and e3['surpresa'] is None and e0['surpresa'] is None
    R['a sala em alerta, não'] = all(sala(4, 1)[2]['surpresa'] != 'B' for _ in range(3))
    E, pid, e4, _ = sala(4, 0); E['gente'][pid]['marca']['masmorra'].update(fase='encontro', encontro=e4); R['a mesa diz'] = 'NÃO OUVIRAM' in '\n'.join(masmorra.le_encontro(E, pid))
    E, pid = mundo({'passo_manso': 4}); L = []; R['o bicho do acaso é dele'] = CT.calado(E, pid, dict(viu='bicho', especie='lobo', n=1), L)['viu'] == 'caçador' and CT.calado(E, pid, dict(viu='eles', tipo='bicho'), L)['viu'] == 'nós' and CT.calado(E, pid, dict(viu='eles', tipo='bando'), L)['viu'] == 'eles' and len(L) == 2
    R['a falha por pouco não dá surpresa a eles'] = CT.calado_ali(E, pid, 'eles', 'A', 1, fake(-2), L) is None and CT.calado_ali(E, pid, 'eles', 'A', 1, fake(-9), L) == 'A'
    # na rua: a falha é escrita, e a que foi por pouco não tem dono
    ts = []
    for i in range(60):
        E, pid = mundo({'passo_manso': 3}); ts.append((quieto(unica_gente.escondido, E, pid), E['turno']['dados'][-1]))
    R['na rua, a falha por pouco'] = all(('pisa em falso' in t) == (-2 <= r['total'] - r['contra'] < 0) for t, r in ts) and any('pisa em falso' in t for t, r in ts)
    return _fim('CT2 O PASSO MANSO', R)


def ct3(n):
    import ato, viagem, regiao
    R = {}
    for g in (None, 0, 1, 3, 5):
        E, pid = mundo({'marcha_longa': g} if g is not None else None); qs = outro(E, pid, 3); casa = E['gente'][pid]['lugar']; d0 = E['relogio']['dia']; CT.disse(E)
        quieto(ato.passa, E, pid, 3, 'viagem', esforco='leve', com=qs, uso='estrada'); c = [E['gente'][q]['corpo']['cansaco'] for q in [pid] + qs]; L = CT.disse(E)
        n_ = H.num('marcha_longa', 'cansaco', g) if g is not None else 0; qt = H.num('marcha_longa', 'quantos', g) if g is not None else 0
        R[f"{H.CURTO[g] if g is not None else 'sem'}: três blocos no dia, cansaço {c}"] = c == [3 - n_ if i == 0 and g is not None or 0 < i <= qt else 3 for i in range(4)] and (bool(L) == (g is not None)) and (g is None or f'−{n_} de cansaço' in L[0])
    E, pid = mundo({'marcha_longa': 5}); quieto(ato.passa, E, pid, 1, 'viagem', esforco='leve', uso='estrada'); R['nunca abaixo de zero'] = E['gente'][pid]['corpo']['cansaco'] == 0 and not estado.valida(E)
    m0 = marcas(E, pid, 'marcha_longa'); quieto(ato.passa, E, pid, 1, 'viagem', esforco='leve', uso='estrada'); R['a marca é uma por dia'] = marcas(E, pid, 'marcha_longa') - m0 <= 2
    E, pid = mundo({'marcha_longa': 5}); quieto(ato.passa, E, pid, 2, 'esperar', esforco='leve'); R['só no caminho a pé'] = E['gente'][pid]['corpo']['cansaco'] == 2
    return _fim('CT3 A MARCHA LONGA', R)


def ct4(n):
    import caca, viagem, regiao, masmorra
    R = {}
    E, pid = mundo(); lid = E['gente'][pid]['lugar']; ests = sorted(((E['lugares'][e]['longe'], e, o) for e, o in regiao.estradas(E, lid)), reverse=True); lg, est, dest = ests[0]
    for g in range(6):
        E, pid = mundo({'picada': g}); x = CT.picada(E, pid, est, lg); R[f'a estrada de {lg}, {H.CURTO[g]}'] = (isinstance(x, dict) and x['ida'] == lg - 1) == (lg >= H.num('picada', 'mata', g))
    E, pid = mundo({'picada': 3}); mesa = '\n'.join(regiao.mesa(E)); t = quieto(viagem.ir, E, pid, dest); R['a mesa diz antes'] = f'{lg} blocos, {lg - 1} abrindo a picada' in mesa; R['o caminho encurta'] = f'{lg - 1} blocos, e não {lg}' in t
    dia = 1; R['fica aberta do Perito'] = E['gente'][pid]['marca']['picadas'] == {est: dia + 7} and not estado.valida(E)
    quieto(viagem.larga, E, pid, 'a prova') if isinstance(E['gente'][pid]['marca'].get('viagem'), dict) else None
    E['gente'][pid]['lugar'] = lid; descansa(E, pid); x = CT.picada(E, pid, est, lg); R['por ela, sem cansaço'] = x['aberta'] == 8 and x['cansa'] == 0
    E, pid = mundo({'picada': 3})
    for it in E['itens']['itens'].values():
        if it.get('dono') == pid and it.get('familia') in C.CORTA: it['familia'] = 'maça'
    x = CT.picada(E, pid, est, lg); R['sem corte, diz o que falta'] = isinstance(x, str) and 'peça de corte' in x
    er, casa = ermo_de(E, 2)
    for g in (None, 1, 2):
        E, pid = mundo({'picada': g} if g is not None else None, casa); reg = {}; ef = []; L = []; ida = CT.abre_picada(E, pid, er, 2, [], reg, ef, L); R[f"o ermo a 2, {H.CURTO[g] if g is not None else 'sem'}"] = (ida, reg.get('picada', 0), len(ef)) == {None: (2, 0, 0), 1: (2, 1, 1), 2: (1, 1, 1)}[g]
    E, pid = mundo({'picada': 2}, casa); t0 = estado.agora(E); R_ = quieto(caca.sair, E, pid, er, None, 1)
    if R_['fase'] == 'fim': R['a saída inteira leva menos'] = estado.agora(E) - t0 == 3
    er1, casa1 = ermo_de(E, 1); E, pid = mundo({'picada': 5}, casa1); R['o ermo a 1 não encurta'] = CT.picada(E, pid, er1, 1) is None
    # o Pé de Estrada vale o maior
    E, pid = mundo({'picada': 3}); E['gente'][pid]['dons_feitos'] = {}; import dons; velho = dons.feitos; dons.feitos = lambda p: ['pe_estrada'] if p.get('jogador') else velho(p)
    try: t = quieto(viagem.ir, E, pid, dest)
    finally: dons.feitos = velho
    R['não soma com o Pé de Estrada'] = 'PICADA' not in t
    return _fim('CT4 A PICADA', R)


# ============================================================ HB17 e HB18 ============================================================
def hb18(n):
    """nenhum grau mudo: em cada degrau do catálogo (fora os gestos, que não têm grau), um número diferente, e a frase da subida diz qual"""
    mudos = []; calados = []; tot = 0
    for k, h in H.HABILIDADES.items():
        if h.get('gesto'): continue
        for g in range(1, 6):
            tot += 1
            if C.mudo(h['g'], g): mudos.append(f'{k} {H.CURTO[g]}')
            elif not HB._abre(k, g): calados.append(f'{k} {H.CURTO[g]}')
    return ('HB18 NENHUM GRAU MUDO', f"{tot} degraus: mudos {mudos[:8] or 'nenhum'} · que a tela não diz {calados[:8] or 'nenhum'}", not mudos and not calados)


PROVAS = dict(CT1=ct1, CT2=ct2, CT3=ct3, CT4=ct4, HB18=hb18)


def provas(n, so=None):
    ok = tot = 0
    for nome, f in PROVAS.items():
        if so and nome not in so: continue
        tot += 1
        try: t, deu, passa = f(n)
        except SystemExit as e: t, deu, passa = nome, f'saiu: {e}', False
        except Exception as e:
            import traceback; t, deu, passa = nome, f'quebrou: {type(e).__name__}: {e} ({traceback.extract_tb(e.__traceback__)[-1].lineno})', False
        print(f"  {'passa' if passa else 'FALHA'}  {t}: {deu}", flush=True); ok += passa
    print(f"\n{ok} de {tot} provas passam."); return ok == tot


if __name__ == '__main__':
    a = sys.argv[1:]; so = next((x[3:].split(',') for x in a if x.startswith('so=')), None); n = next((int(x) for x in a if x.isdigit()), 200)
    sys.exit(0 if provas(n, so) else 1)
