#!/usr/bin/env python3
"""provas_sombra.py, MOTOR 10: AS PROVAS DA SOMBRA (a masmorra do ladino e a mão na bolsa). A regra: sombra.py; os números: tabelas_sombra.py.

SO1 A BOCA DA ESCADA: quem vai junto segura até a ordem do jogador, e ele também; `grupo: segurar` não mexe nele; `grupo: atacar` solta; ninguém troca de lugar sozinho; o aviso do `inicio=`.
SO2 A RECUSA NÃO CONTA O SEGREDO: no escuro, nenhuma recusa diz quantos são, o que são, nem o que a sala guarda.
SO3 O GESTO ESCONDIDO: a chance da mesa é a do dado; cada gesto pesa mais; o punhado; o que falha acorda a sala; contornar e voltar; o que não dá, recusa com a frase.
SO4 A CRIPTA DO LADINO SÓ: roubar a masmorra sem lutar não rende mais do que descer em grupo, e tem risco.
SO5 A MÃO NA BOLSA: a chance da mesa é a do dado; a prata sai da bolsa da vítima; de dia, uma vez por pessoa por dia; o alerta sobe, dobra no dia e some em 7.
SO6 PEGO: nada mais anda antes da escolha; a multa vai para o caixa da vila; o cepo são três dias inteiros; a vila, a guarda e a vítima lembram; a alcunha; o Casaco Vazio responde antes.
SO7 SEM PRATA: com 0 de prata, em toda hora do dia há um caminho, e de dia o honesto e o torto; a paga sai de bolsa que existe; um de cada por dia; devolver.
SO8 A RENDA DO LADINO, em 28 dias: na faixa da diária do ofício do mesmo grau (tabelas_mundo.SALARIO × a jornada).
SO9 QUEM NÃO USA NÃO SENTE: a luta sem boca não chama a sombra; o save sem as marcas não ganha linha nem erro; a vila de teste recusa com a frase.
SO10 OS TEXTOS: todo comando que os textos dizem existe, e não há travessão no texto do jogo.
SO11 O MACACO: atos ao acaso, na masmorra e na vila: cada um acontece ou recusa com uma frase; nada quebra, a prata fecha e o save fica inteiro depois de cada um.
Uso: python3 provas_sombra.py [N]      (N: quantas rolagens e vidas; sem ele, 120)
"""
import contextlib, copy, io, json, os, random, re, sys
os.environ.setdefault('MOTOR10_SEM_LEITURA', '1')      # (com a frente LEITURA no motor, cada tela ensaia a luta e custa meio segundo: o banco anda sem ela, e a SO1 a liga para olhar a tela da boca)
import tabelas as T, tabelas_mundo as M, tabelas_manha as TM, tabelas_sombra as TS, tabelas_masmorra as K
import estado, ato, manha, gente, sombra, teste, luta, magia, turno
import masmorra as MS
import provas_masmorra as PMA


def quieto(f, *a, **k):
    with contextlib.redirect_stdout(io.StringIO()): return f(*a, **k)
@contextlib.contextmanager
def lendo():
    """com a leitura da luta (a equipe, leitura) ligada, se o motor a tem"""
    try: import leitura
    except ImportError: yield False; return
    era = leitura.LIGADA; leitura.LIGADA = True
    try: yield True
    finally: leitura.LIGADA = era
def recusa(f, *a, **k):
    try: quieto(f, *a, **k)
    except SystemExit as e: return str(e) or 'recusado'
    return None
def prata(E): return PMA.prata_do_mundo(E)
def _fim(nome, R, mais=''): mau = [k for k, v in R.items() if not v]; return (nome, f"{len(R)} conferidas" + (f' · {mais}' if mais else '') + (': ERRADO: ' + ' · '.join(mau[:6]) if mau else ''), not mau)


_M = {}
def mundo(tipo='capital', agi=80, grau=2, per=68, moedas=10):
    """um mundo do gerador com um personagem de mão conhecida, numa vila do tipo pedido, às 8h (a prova não mede como se chega lá)"""
    if not _M:
        import gera, cria
        E = quieto(gera.mundo, 1)[0]; quieto(cria.nasce, E, 'humano', 2, 'manha', 'Prova'); _M['E'] = E
    E = copy.deepcopy(_M['E']); pid = estado.eu(E); p = E['gente'][pid]
    p['lugar'] = next(k for k, l in E['lugares'].items() if l.get('tipo') == tipo); p['atributos'].update(Agilidade=agi, Percepção=per, Astúcia=50); p['maestria'] = {'manha': grau} if grau else {}
    p.pop('talento', None); p.pop('talentos', None); p.pop('dom', None); p['moedas'] = moedas; p.pop('classe', None); p['lacos'] = {}; E['relogio']['bloco'] = 2
    return E, pid
def descansa(E, pid): E['gente'][pid]['corpo'] = dict(fome=0, sono=0, cansaco=0); E['gente'][pid]['pv'] = estado.pv_max(E['gente'][pid])


@contextlib.contextmanager
def dado(v):
    """prende o d20 do jogador (e o dado da mão) no valor v (1 a 20); None: o de verdade"""
    import secrets
    real = secrets.randbelow
    if v is not None: secrets.randbelow = lambda n: min(n - 1, v - 1) if not (n == 20 and v >= 20) else 18
    try: yield
    finally: secrets.randbelow = real


@contextlib.contextmanager
def mundo_parado():
    """o dia vira só para o corpo e o relógio (a renda de um mês não pede o mundo inteiro produzindo a cada virada)"""
    v = ato._mundo_vira; ato._mundo_vira = lambda E: None
    try: yield
    finally: ato._mundo_vira = v


@contextlib.contextmanager
def so_a_peca():
    """como o mundo_parado, mas a virada da peça largada (o Casaco Vazio) roda"""
    import unica_gente
    v = ato._mundo_vira; ato._mundo_vira = lambda E: unica_gente._v_reconhece(E, estado.eu(E), E['gente'][estado.eu(E)])
    try: yield
    finally: ato._mundo_vira = v


def ladrao(agi, grau, dias=28, per=60, tipo='capital', lim=.85, vilas=1, estrada=2, fica=2, so=None):
    """A VIDA DE QUEM VIVE DA BOLSA ALHEIA, pelo sombra.furta de verdade: de dia, a bolsa que mais rende contando o risco, enquanto a chance for de `lim` para cima; pego, paga a multa se tem
    com que, senão o cepo. `vilas` > 1: fica `fica` dias numa e anda `estrada` dias até a outra. Devolve {prata por dia, furtos, flagrantes, dias de cepo}"""
    E, pid = mundo(tipo, agi, grau, per, moedas=60); p = E['gente'][pid]; d0 = E['relogio']['dia']; C = dict(furtos=0, tenta=0, pegos=0, cepo=0); m0 = p['moedas']
    vs = [p['lugar']] + [k for k, l in E['lugares'].items() if l.get('tipo') in ('cidade', 'vila') and k != p['lugar']][:vilas - 1]; v = est = 0
    with mundo_parado():
        while E['relogio']['dia'] - d0 < dias:
            p = E['gente'][pid]; descansa(E, pid)
            if E['relogio']['bloco'] not in TS.FURTO_HORAS:
                dia = E['relogio']['dia']; quieto(ato.esperar, E, pid, 1)
                if E['relogio']['dia'] != dia and vilas > 1:
                    est += 1
                    if est >= fica: est = 0; v = (v + 1) % len(vs); [quieto(ato.esperar, E, pid, 1) or descansa(E, pid) for _ in range(6 * estrada)]; E['gente'][pid]['lugar'] = vs[v]
                continue
            hoje = {k for k, x in sombra._dic(p, 'tentou').items() if x == E['relogio']['dia']}
            def vale(k): a, b = sombra.chance_furto(E, pid, k); q = E['gente'][k]['moedas']; m = min(q, sombra._leva(E, pid, 3.5, q >= TS.FURTO_GORDA[0])); return (a * m - 3 * b * m, a, k)
            op = max((vale(k) for k in sombra._daqui(E, pid, 1) if k not in hoje), default=None)
            if not op or op[1] < lim or op[0] <= 0: quieto(ato.esperar, E, pid, 1); continue
            a0 = E['gente'][pid]['moedas']; quieto(sombra.furta, E, pid, op[2]); C['tenta'] += 1; C['furtos'] += E['gente'][pid]['moedas'] > a0
            if sombra.presa(E):
                C['pegos'] += 1
                if recusa(sombra.multa, E, pid): quieto(sombra.cepo, E, pid); C['cepo'] += 3
    n = E['relogio']['dia'] - d0; C['dia'] = (E['gente'][pid]['moedas'] - m0) / n; C['dias'] = n; return C


def media(n, **k):
    X = [ladrao(**k) for _ in range(n)]; return {q: sum(x[q] for x in X) / n for q in X[0]}


PERFIS = (('Iniciante de Agilidade 60', 60, 2, 'aprendiz'), ('Iniciante de Agilidade 80', 80, 2, 'aprendiz'), ('Treinado de Agilidade 70', 70, 4, 'oficial'), ('Treinado de Agilidade 85', 85, 4, 'oficial'),
          ('Mestre de Agilidade 75', 75, 6, 'mestre'), ('Mestre de Agilidade 90', 90, 6, 'mestre'), ('Lendário de Agilidade 95', 95, 8, None))


# ---------------------------------------------------------------- A MASMORRA: a boca da escada, o segredo, o gesto escondido ----------------------------------------------------------------
def cena(sala='cripta_3', com=('tome', 'rute'), luz=True, semente=1, escondido=True, estala=False):
    """a Cripta da Cova Velha com o corredor já limpo, e o grupo na sala com gente (sem ser visto, vindo da passagem de um só): andada pelo masmorra.py, com o dado posto no 19"""
    E = PMA.vila(semente); com = list(com); E['lugares']['cripta_2'].update(bichos={}, armadilhas=[])
    if not estala: E['lugares']['cripta_4']['armadilhas'] = []      # (o dardo do baú só na prova dele)
    with dado(19):
        quieto(MS.descer, E, 'eu', 'cripta', com=com, ordem=com + ['eu'], luz='tocha' if luz else 'nada', quem_luz='eu' if luz else None)
        quieto(MS.ir, E, 'eu', 'cripta_2'); quieto(MS.ir, E, 'eu', sala, escondido=escondido)
    E['turno']['dados'] = []; return E
def desc(E, pid='eu'): return MS.descida(E['gente'][pid])
def aberta(E, pid='eu'):
    """a luta aberta da descida (None, se acabou)"""
    d = desc(E, pid); return json.load(open(estado.arq_abre(d['luta']), encoding='utf-8')) if d and d.get('fase') == 'luta' else None
def dA(S): return max([f['x'] for f in S['L'] if f['lado'] == 'A' and f['estado'] == 'pe'] or [-99])


def boca_com(k, i, solta=False, arte=False, controla=False):
    """sete rodadas na boca da escada com a única (ou a Arte) k na mão do primeiro da fila: (os passos em que alguém nosso estava fora da boca, as vezes que ele a usou, a luta, ele)"""
    import provas_unicas_luta as PL
    luta.semente(1000 * i + 17)
    if arte: S = luta.nova([PL.pessoa('Dono', arte) | dict(habilidades={k: 5})], [PL.pessoa(f'Outro{j}', 'espada', 20, 1) for j in (1, 2, 3)], quieto=True); f = S['L'][0]
    else: c = dict(PL.cena(k)); c.pop('lugar', None); c['meus'] = c.get('meus') or ['espada', 'arco']; S, f = PL.monta(c, k, i % 3, controla=controla)
    for lado, x0, dx in (('A', 0, -1), ('B', 3, 1)):
        for j, x in enumerate(sorted((x for x in S['L'] if x['lado'] == lado), key=lambda x: x is not f)): x['x'] = x0 + dx * j
    S.update(lugar=dict(largura=1), boca=True, ordens={'grupo': 'atacar' if solta else 'segurar'}); fora = 0
    if controla: S['ordens']['Dono'] = dict(acao='segurar', alvo=None); return 0, 0, S, f
    while not S['fim'] and S['r'] < 7: luta.passo(S); fora += any(x['x'] > 0 for x in luta.de_pe(S, 'A'))
    return fora, (S.get('conta') or {}).get('arte_' + k, 0) if arte else (f.get('unica_usos') or {}).get(k, [0])[0], S, f


def recua_com(tras, i, ordem='recuar', frente='espada', mexe=None):
    """a boca com três inimigos em cima, ele na frente com a ordem dada e um amigo atrás: (a luta depois de até 8 turnos, ele, o amigo)"""
    import provas_unicas_luta as PL
    luta.semente(50 + i); S = luta.nova([PL.pessoa('Eu', frente), PL.pessoa('Amigo', tras)], [PL.pessoa(f'Outro{j}', 'espada', 60) for j in (1, 2, 3)], lugar=dict(largura=1), quieto=False); eu, am = S['L'][:2]
    for f in S['L']: f['x'] = {'Eu': 0, 'Amigo': -1, 'Outro1': 1, 'Outro2': 2, 'Outro3': 3}[f['nome']]
    eu['controla'] = ordem != 'grupo'; S.update(boca=True, ordens={'grupo': 'segurar', **({'Eu': dict(acao=ordem, alvo=None)} if eu['controla'] else {})})
    if mexe: am.update(mexe)
    for _ in range(8):
        if S['fim'] or eu['estado'] != 'pe' or ordem == 'recuar' and eu['x'] < 0: break
        luta.passo(S)
    return S, eu, am


def so1(n):
    R = {}; k = max(4, n // 15)
    with PMA.pasta():
        with lendo(): E = cena(); r = quieto(MS.atacar, E, 'eu', 'colado', True); S = aberta(E); O = S['ordens']; q = quieto(luta.situacao, S)
        R['a tela da boca é uma só, e é a da luta guardada'] = [r['texto'].count(x) for x in ('A LUTA ABRE', 'RODADA ', 'PAROU PORQUE', 'NA BOCA: ', 'Siga com `masmorra.py luta')] == [1] * 5 and q in r['texto']
        R['abre com todos segurando, o Maro também, e a tela diz as palavras'] = S.get('boca') and O['grupo'] == 'segurar' and O['Maro']['acao'] == 'segurar' and 'NA BOCA: ' in r['texto'] and '`grupo: atacar`' in r['texto'] and '`Maro: atacar`' in r['texto']
        R['o `inicio=` que a passagem não usa vira aviso'] = 'A PASSAGEM MANDA' in r['texto'] and min(f['x'] for f in S['L'] if f['lado'] == 'B') == T.INICIO['perto']
        R['sem o `inicio=`, sem aviso'] = 'A PASSAGEM MANDA' not in quieto(MS.atacar, cena(), 'eu', None, True)['texto']
        S2 = copy.deepcopy(S); luta.ordem(S2, 'Maro: atacar'); a = dict(S2['ordens']['Maro']); luta.ordem(S2, 'grupo: segurar'); R['`grupo: segurar` não mexe na ordem do jogador'] = S2['ordens']['Maro'] == a and a['acao'] == 'atacar' and S2['ordens']['grupo'] == 'segurar'
        R['a ordem dele não solta os outros'] = all(luta._ordem_de(S2, f) == 'segurar' for f in luta.de_pe(S2, 'A') if not f.get('controla'))
        luta.ordem(S2, 'grupo: atacar'); R['`grupo: atacar` solta todos'] = all(luta._ordem_de(S2, f) == 'atacar' for f in luta.de_pe(S2, 'A') if not f.get('controla')) and not sombra._seguram(S2)
        S2 = copy.deepcopy(S); next(f for f in S2['L'] if f['nome'] == 'Maro')['estado'] = 'saiu'; q = sombra.diz_boca(S2); R['quem comanda saiu da luta: a tela ainda diz quem segura e como solta'] = len(q) == 1 and '`grupo: atacar`' in q[0] and 'Maro' not in q[0] and 'em você' not in q[0]
        S2 = copy.deepcopy(S); e = luta.por_nome(S2, 'Tomé'); e.update(estado='caido', pv=0, curado=0); luta.por_nome(S2, 'Maro').update(carga={'cura:0': 1}, x=e['x']); q = magia.cura_ao_alcance(S2, e); e['curado'] = e['pvmax']; q2 = magia.cura_ao_alcance(S2, e)
        R['quem caiu com a cura do dia já gasta: a parada diz que a poção só o firma'] = 'há cura ao alcance' in q and 'só firma' not in q and q2.endswith('só firma quem caiu, não levanta)')
        m = re.search(r'`(Maro: beber cura em Tomé)`', q); R['e a parada escreve a ordem, que a luta aceita (com o jogador caído, a tela não tem ORDENS)'] = bool(m) and recusa(luta.ordem, S2, m[1]) is None
        q = '\n'.join(MS.le_encontro(cena('cripta_3', com=(), escondido=False), 'eu')); R['do morto lento a tela diz só que ele não vai atrás (o barulho o traz de outra sala)'] = 'os mortos são lentos: não vão atrás' in q and 'não saem' not in q
        # quem fica na frente na boca: se outro aguenta bem mais, a tela diz a ordem exata, e ela faz o que diz
        def pvs(**k):
            E = cena(com=('tome', 'rute')); d = json.loads(json.dumps(desc(E))); d['ordem'] = ['eu', 'tome', 'rute']; MS._marca(E, 'eu', d, 'a prova põe o Maro na frente')
            for x, v in k.items(): E['gente'][x]['pv'] = v
            return E, [x for x in MS.le_encontro(E, 'eu') if x.startswith('NA BOCA')]
        E, L1 = pvs(eu=60, tome=90, rute=80); m = re.search(r'`masmorra\.py ordem ([\w,]+)`', L1[0]) if L1 else None; quieto(MS.ordem, E, 'eu', m[1].split(',') if m else []); L2 = [x for x in MS.le_encontro(E, 'eu') if x.startswith('NA BOCA')]
        quieto(MS.atacar, E, 'eu', None, True); f0 = max((f for f in aberta(E)['L'] if f['lado'] == 'A'), key=lambda f: f['x']); R['a tela diz quem fica na frente na boca, e a ordem dela põe ali quem tem mais PV'] = len(L1) == 1 and 'MARO' in L1[0] and not L2 and f0['id'] == 'tome'
        R['com o da frente aguentando tanto quanto os outros, ou sozinho, a tela não diz nada'] = not pvs(eu=90, tome=92, rute=80)[1] and not [x for x in MS.le_encontro(cena(com=()), 'eu') if x.startswith('NA BOCA')]
        E = cena(); quieto(MS.atacar, E, 'eu'); S = aberta(E); R['sem a passagem, ninguém segura e nada muda'] = 'boca' not in S and 'grupo' not in S['ordens'] and 'NA BOCA' not in luta.situacao(S)
        # ninguém sai da boca sem ordem: as paradas todas, sem uma palavra do jogador (e o controle: soltos, saem)
        def roda(solta):                                    # (conferido a cada passo da luta, e não só nas paradas)
            passos, real, viu = 0, luta.passo, []
            def passo(S): r = real(S); viu.append(dA(S)); return r
            for i in range(k):
                E = cena(semente=1 + i); quieto(MS.atacar, E, 'eu', None, True); S = aberta(E); x0 = dA(S)
                for f in S['L']: f['x'] += 6 * (f['lado'] == 'B')      # (eles começam seis casas mais longe: quem pode ir ao encontro deles, vai)
                with open(estado.arq_abre(desc(E)['luta']), 'w', encoding='utf-8') as arq: json.dump(S, arq, ensure_ascii=False)
                luta.passo, viu[:] = passo, []
                try:
                    for v in range(12):
                        quieto(MS.luta_roda, E, 'eu', ['grupo: atacar', 'Maro: atacar'] if solta and not v else [])
                        if not aberta(E): break
                finally: luta.passo = real
                passos += max(viu, default=x0) > x0
            return passos
        a, b = roda(False), roda(True); R[f'segurando, ninguém sai da boca ({a} de {k} lutas); soltos, saem ({b} de {k})'] = a == 0 and b == k
    # quem atira de fora não limpa a cripta sem risco: o morto que parou na porta e não alcança ninguém volta para a sala, e a luta acaba (antes, ia-se à casa -7, tomava-se fôlego, e ele ficava de alvo)
    with PMA.pasta():
        tiros = []; faz = 0
        for i in range(k):
            E = cena(semente=1 + i, com=()); quieto(MS.atacar, E, 'eu', None, True); S = aberta(E)
            for f in S['L']:
                if f['lado'] == 'A': f['x'] = -7; f['arma'] = dict(f['arma'], distancia=True, alcance=12, folego=1); f['pv'] = f['pvmax'] = 900
            with open(estado.arq_abre(desc(E)['luta']), 'w', encoding='utf-8') as arq: json.dump(S, arq, ensure_ascii=False)
            for _ in range(12):
                if not aberta(E): break
                r = quieto(MS.luta_roda, E, 'eu', ['Maro: segurar'])
            tiros.append((desc(E) or {}).get('sala') == 'cripta_2' and E['lugares']['cripta_3']['bichos'].get('esqueleto', 0) >= 1 and 'voltam para a sala' in r['texto'] and estado.valida(E) == [])
        E = cena(com=()); quieto(MS.atacar, E, 'eu', None, True); S = aberta(E)
        def fecha(x, **m):
            Z = copy.deepcopy(S)
            for f in Z['L']: f.update(x=x if f['lado'] == 'A' else -4, **(m if f['lado'] == 'B' else {}))
            return sombra.volta_para_dentro(Z)
        R[f'quem atira de fora não tem o morto de alvo parado: ele volta para a sala ({sum(tiros)} de {k})'] = all(tiros) and fecha(-6) and not fecha(-5) and not fecha(-6, feiticos=['seta']) and not fecha(-6, sopro=dict(folego=1)) and not fecha(-6, tracos=[])
    # quem recua passa por trás, seja quem for que esteja atrás dele; e a ordem que não consegue sair do lugar diz por quê
    for tras in ('espada', 'arco', 'besta', 'mago:arcano'):
        X = [recua_com(tras, i) for i in range(12)]; viva = [x for x in X if x[1]['estado'] == 'pe']; R[f'com {tras} atrás, quem recebe a ordem de recuar sai da frente ({sum(x[1]["x"] < 0 for x in viva)} de {len(viva)} que viveram)'] = len(viva) >= 8 and all(x[1]['x'] < 0 for x in viva)
    X = [recua_com('arco', i, ordem='grupo', frente='arco') for i in range(12)]; R['dois que atiram, um atrás do outro, não ficam a trocar de lugar'] = not any(l.strip().startswith(('Eu troca de lugar', 'Amigo troca de lugar')) for S, _, _ in X for l in S['log'])
    for mexe, diz in ((dict(chao=True, atordoado=3), 'está no chão'), (dict(fol=0), 'está sem fôlego')):
        S, eu, am = recua_com('espada', 1); eu['x'], am['x'] = 0, -1; am.update(mexe); q = sombra.diz_boca(S); S['lugar']['largura'] = 2; q2 = sombra.diz_boca(S)
        R[f'tapado por quem {diz}: a tela diz (e na escada de dois, com lugar ao lado, não)'] = any(f'Eu não consegue recuar: Amigo, atrás, {diz} e tapa a escada' in l for l in q) and not any('não consegue recuar' in l for l in q2)
    # nem com a habilidade dele: cada única do jogo na mão de quem segura; as que mudam de casa, segurando ninguém usa, e solto, usa (o controle)
    import unica, unica_luta, tabelas_unicas as U
    todas = sorted(unica_luta.FEITIO); tira = lambda k, g: k in TS.BOCA_TIRA_DITAS or any(unica.luta_n({'unicas': {k: dict(g=g)}}, k).get(c) for c in TS.BOCA_TIRA)      # (o degrau diz se ela já anda: o Capim Alto só recua na Plena)
    andam = [(k, g) for k in todas if unica_luta.FEITIO[k][2] not in ('passiva', 'reage') for g in range(3) if tira(k, g)]
    fora = sum(boca_com(k, i)[0] for k in todas for i in range(max(1, n // 150))); R[f'cada uma das {len(todas)} únicas na mão de quem segura: {fora} passos fora da boca'] = fora == 0
    a, b = [sum(boca_com(k, g, solta)[1] for k, g in andam) for solta in (False, True)]; R[f'as {len({k for k, _ in andam})} que mudam de casa: segurando, {a} usos; soltos, {b}'] = len({k for k, _ in andam}) >= 10 and a == 0 and b >= 10
    a, b = [sum(boca_com('passo_fantasma', i, solta, arte='adaga')[1] for i in range(4)) for solta in (False, True)]; R[f'o Passo Fantasma: segurando, {a}; solto, {b}'] = a == 0 and b > 0
    _, _, S, f = boca_com('golpe_orcs', 2); S['fim'] = None; S['L'] = [x for x in S['L'] if x is f or x['lado'] == 'B']; f.update(x=0, chao=False, estado='pe'); [x.update(x=9 + j) for j, x in enumerate(S['L']) if x is not f]
    a = unica_luta._anda_livre(S, f, 1, 2); S['ordens']['grupo'] = 'atacar'; b = unica_luta._anda_livre(S, f, 1, 2); R[f'nem a que responde sozinha o leva para a frente ({a} casas; solto, {b})'] = a == 0 and b == 2
    _, _, S, f = boca_com('salto_da_vara', 1, controla=True); quieto(luta.ordem, S, f"Dono: fazer {U.palavras(U.hab('salto_da_vara'))[0]} em Outro1"); v = f['x']
    for _ in range(12):
        if f['x'] != v or S['fim']: break
        quieto(luta.passo, S)
    R['o jogador, com a ordem dele, salta de dentro da boca'] = f['x'] > 0
    # os aliados com classe, Arte, única e feitiço, os do mundo de verdade, nas passagens de verdade
    import contrato
    velho = contrato.confere; contrato.confere = lambda *a, **k: None; passos = lutas = 0
    try:
        E0, pid = mundo(moedas=200); bocas = [(sid, v) for sid, l in E0['lugares'].items() if l.get('tipo') == 'sala' and not l.get('largura') and MS.bichos_de(E0, sid) and not l.get('chefe') for v in MS._viz(E0, sid) if E0['lugares'][v].get('largura') == 1]
        gs = sorted((x for x, q in E0['gente'].items() if q.get('estado') == 'vivo' and q.get('papel') and x != pid and (q.get('classe') or q.get('artes')) and 8 <= q.get('nivel', 0) <= 45), key=lambda x: (-E0['gente'][x]['nivel'], x))
        with PMA.pasta():
            for i in range(min(k, len(bocas))):
                E = copy.deepcopy(E0); sid, ant = bocas[i]; com = gs[3 * i:3 * i + 3]; mid = E['lugares'][sid]['masmorra']; casa = next(v for v in E['lugares'][mid]['vizinhos'] if v in E['lugares']); E['lugares'][ant].update(bichos={}, chefe=None)      # (a passagem atrás do grupo está livre: com gente nela, não há boca)
                for x in [pid] + com: E['gente'][x].update(lugar=casa, corpo=dict(fome=0, sono=0, cansaco=0), pv=estado.pv_max(E['gente'][x]))
                E['gente'][pid]['carga']['tocha'] = 9; quieto(MS.descer, E, pid, mid, com=com, ordem=com + [pid], luz='tocha', quem_luz=pid)
                d = json.loads(json.dumps(desc(E, pid))); d.update(sala=sid, anterior=ant, caminho=[ant, sid], fase='anda', encontro=None, armadilha=None); MS._marca(E, pid, d, 'a prova põe o grupo ali')
                MS._encontro(E, pid, dict(sala=sid, onde=sid, n=MS.bichos_de(E, sid), chefe=None, dragao=None, viu='grupo', surpresa=None, inicio='perto', ouviu=False), [])
                quieto(MS.atacar, E, pid, None, True); S = aberta(E, pid); x0 = dA(S); lutas += 1
                for v in range(10):
                    quieto(MS.luta_roda, E, pid, []); S = aberta(E, pid)
                    if not S: break
                    passos += dA(S) > x0
    finally: contrato.confere = velho
    R[f'gente do mundo, com classe e Arte: {passos} passos fora da boca em {lutas} lutas'] = lutas >= 3 and passos == 0
    return _fim('SO1 A BOCA DA ESCADA', R)


def so2(n):
    R = {}; conta = re.compile(r'esquelet|\bossos?\b|prata|baú|\b[2-9]\b|tigela', re.I)
    with PMA.pasta():
        E = cena(luz=False); d = desc(E); R['no escuro, o grupo ouve e não vê'] = d['fase'] == 'encontro' and d['encontro']['viu'] == 'grupo' and d['encontro']['ouviu']; antes = json.dumps(E, sort_keys=True, default=str)
        atos = {'abrir guardado': (MS.abrir, 'guardado'), 'abrir a sala seguinte': (MS.abrir, 'cripta_5'), 'procurar': (MS.procurar,), 'pegar': (MS.pegar,), 'desarmar': (MS.desarmar,), 'ir adiante': (MS.ir, 'cripta_5'), 'descansar': (MS.descansar, 1), 'sair': (MS.sair,), 'escutar': (MS.escutar, 'cripta_5'), 'voltar': (MS.voltar,)}
        for k, (f, *a) in atos.items(): rz = recusa(f, E, 'eu', *a) or ''; R[f'no escuro, {k}: a recusa não conta o que há ("{rz[:60]}")'] = bool(rz) and not conta.search(rz) and json.dumps(E, sort_keys=True, default=str) == antes
        t = '\n'.join(MS.le_encontro(E, 'eu') + MS.mesa(E) + MS.ver(E, 'eu')); R['nem a tela do encontro, nem a mesa, nem o `ver` (a prata, os bichos)'] = not re.search(r'esquelet|de prata|o que pegar|\b(3|três)\b', t.replace('cripta_3', ''), re.I)
        E['lugares']['cripta_3']['vizinhos'] = ['cripta_2']; rz = (recusa(MS.procurar, E, 'eu') or '') + ' '.join(MS.ver(E, 'eu')); R['às cegas e sem outra porta, a tela não oferece o gesto que não há'] = not re.search('contornar|`abrir|`pegar|SEM SER VISTO', rz) and '`esperar`' in rz
        E = cena(luz=False)
        R['o Mestre lê quantos são'] = 'esqueleto' in ' '.join(MS.so_mestre(E))
        E = cena(luz=True); rz = recusa(MS.descansar, E, 'eu', 1) or ''; R['com luz, a recusa diz o que ele vê, e o que dá para fazer dali'] = '3 esqueletos' in rz and 'contornar SALA' in rz
        with dado(1): E = cena(luz=True, escondido=False)
        rz = recusa(MS.procurar, E, 'eu') or ''; R['visto, a recusa não oferece o gesto escondido'] = bool(rz) and 'contornar' not in rz
    return _fim('SO2 A RECUSA NÃO CONTA O SEGREDO', R)


def _espia(f, *a, **k):
    """roda o ato e devolve as contas dos testes de `escondido` que ele rolou: [(o número, o mais, quem)]"""
    X = []; real = manha.testa
    def testa(E, pid, teste, **kw):
        if teste == 'escondido': X.append((kw.get('contra'), kw.get('mais', 0), pid))
        return real(E, pid, teste, **kw)
    manha.testa = testa
    try: quieto(f, *a, **k)
    finally: manha.testa = real
    return X


def so3(n):
    R = {}; pcs = lambda t: [int(x) for x in re.findall(r'(\d+)%', next((y for y in t.split('\n') if y.startswith('SEM SER VISTO')), ''))]
    with PMA.pasta():
        # a chance da mesa é a do dado, em cada ato; e cada gesto pesa mais
        atos = {'pegar': ('cripta_3', MS.pegar, ()), 'procurar': ('cripta_3', MS.procurar, ()), 'abrir': ('cripta_4', MS.abrir, ('guardado', 'grampo')), 'contornar': ('cripta_3', MS.contornar, ('cripta_5',))}
        for k, (sala, f, a) in atos.items():
            E = cena(sala, com=()); t = '\n'.join(MS.le_encontro(E, 'eu')); q, c = sombra.chance(E, 'eu', desc(E), ['eu'])
            with dado(19): X = _espia(f, E, 'eu', *a)
            ch = manha.chance(E, X[0][2], 'escondido', contra=X[0][0], mais=X[0][1])[0]; R[f'{k}: a mesa diz {pcs(t)[:1]}, e o dado rola a mesma conta'] = pcs(t)[0] == round(100 * c) == round(100 * ch) and estado.valida(E) == []
            if k != 'contornar': R[f'{k}: passou, o grupo segue ali sem ser visto, e a sala sente um gesto'] = desc(E)['fase'] == 'encontro' and desc(E)['encontro']['viu'] == 'grupo' and sombra.mexido(E, 'eu', sala) == 1 and sombra.chance(E, 'eu', desc(E), ['eu'])[1] < c
        E = cena(com=()); c = sombra.conta(E, 'eu', desc(E), ['eu']); E['gente']['eu']['marca']['sombra_mexeu'] = {'cripta_3': [2, E['relogio']['dia']]}; c2 = sombra.conta(E, 'eu', desc(E), ['eu'])
        R['dois gestos antes: −8'] = c[1] == c2[1] and c2[2] - c[2] == 2 * TS.GESTO_MAIS; E['relogio']['dia'] += 1; R['a sala esquece um por dia'] = sombra.mexido(E, 'eu', 'cripta_3') == 1
        E['lugares']['cripta_3']['cat'] = 2; R['a sala funda, −4 por categoria'] = sombra.conta(E, 'eu', desc(E), ['eu'])[2] - c[2] == TS.GESTO_MAIS + 2 * TS.GESTO_FUNDO
        E['lugares']['cripta_3'].update(cat=0, chefe=dict(qual='guardião da cripta', vivo=True)); R['com o chefe de pé, −10'] = sombra.conta(E, 'eu', desc(E), ['eu'])[2] - c[2] == TS.GESTO_MAIS + TS.GESTO_CHEFE
        # o punhado
        E = cena(com=()); E['lugares']['cripta_3']['estoque'] = {'prata': 100, 'cura:0': 3}; m0 = prata(E); a0 = E['gente']['eu']['moedas']
        with dado(19): t = quieto(MS.pegar, E, 'eu')
        R['um punhado por gesto (40 de prata, 2 de cada bem), e a prata do mundo é a mesma'] = E['gente']['eu']['moedas'] - a0 == TS.PUNHADO_PRATA and E['lugares']['cripta_3']['estoque'].get('cura:0') == 1 and prata(E) == m0
        R['a escolha volta à mesa'] = 'ESCOLHA: ' in sombra.segue(E, 'eu', t)['texto'] and 'SEM SER VISTO' in sombra.segue(E, 'eu', t)['texto']
        E['lugares']['cripta_3']['estoque'] = {}; ids = []
        for cat in (0, 2):
            antes = set(E['itens']['itens']); estado.aplica(E, 'gera', [['item', 'nasce', dict(PMA.item('arma', cat, familia='espada'), dono=None, onde='cripta_3', historia=[])]], texto='a peça da prova'); ids += [x for x in E['itens']['itens'] if x not in antes]
        t = '\n'.join(MS.le_encontro(E, 'eu')); d = desc(E); it = E['itens']['itens'][ids[1]]; c = [round(100 * sombra.chance(E, 'eu', d, ['eu'], x)[1]) for x in (None, it)]; rz = recusa(MS.pegar, E, 'eu') or ''
        R['a peça que vale mais do que a sala: −4 por degrau, e a mesa diz a chance dela'] = sombra.conta(E, 'eu', d, ['eu'], it)[2] - sombra.conta(E, 'eu', d, ['eu'])[2] == 2 * TS.GESTO_PECA and c[1] < c[0] == pcs(t)[0] and f'`pegar {ids[1]}`' in t and f': {c[1]}%, debaixo do olho deles' in t
        R['com chances diferentes, o `pegar` pergunta qual'] = all(f'`pegar {i}`' in rz for i in ids) and 'Nada mudou' in rz
        with dado(19): X = _espia(MS.pegar, E, 'eu', ids[1])
        R['de peça, uma por gesto, e o dado rola a chance dita'] = E['itens']['itens'][ids[1]]['dono'] == 'eu' and E['itens']['itens'][ids[0]].get('dono') is None and round(100 * manha.chance(E, X[0][2], 'escondido', contra=X[0][0], mais=X[0][1])[0]) == c[1]
        # a peça debaixo do olho deles é UMA tentativa (medido no save de verdade: 40 mãos no Escudo do Rei Velho, 40 saídas sem perder um ponto de PV; quem voltasse todo dia levava a peça Única)
        E = cena(com=()); E['lugares']['cripta_3']['estoque'] = {}; ids = []
        for cat in (0, 2):
            antes = set(E['itens']['itens']); estado.aplica(E, 'gera', [['item', 'nasce', dict(PMA.item('arma', cat, familia='espada'), dono=None, onde='cripta_3', historia=[])]], texto='a peça da prova'); ids += [x for x in E['itens']['itens'] if x not in antes]
        def de_novo(): d = json.loads(json.dumps(desc(E))); d['encontro'].update(viu='grupo'); MS._marca(E, 'eu', d, 'a prova o esconde outra vez')
        antes_ = '\n'.join(MS.le_encontro(E, 'eu'))
        with dado(1): t0 = quieto(MS.pegar, E, 'eu', ids[0])['texto']; de_novo(); outra = not recusa(MS.pegar, copy.deepcopy(E), 'eu', ids[0]); t = quieto(MS.pegar, E, 'eu', ids[1])['texto']; de_novo()
        tela = '\n'.join(MS.le_encontro(E, 'eu')); nao = recusa(MS.pegar, E, 'eu', ids[1]) or ''
        with dado(19): quieto(MS.pegar, E, 'eu')
        uma = [E['itens']['itens'][i].get('dono') for i in ids]; E['lugares']['cripta_3']['bichos'] = {}; d = json.loads(json.dumps(desc(E))); d.update(fase='anda', encontro=None); MS._marca(E, 'eu', d, 'a prova esvazia a sala'); quieto(MS.pegar, E, 'eu', ids[1])
        R['a peça debaixo do olho deles é uma tentativa só: falhou, a tela e a recusa dizem que só com eles caídos; a outra segue à mão'] = 'uma tentativa só' in antes_ and 'com a mão na peça que eles vigiam (' in t and 'não tiram mais o olho' in t and 'não tiram mais o olho' not in t0 and outra and f'`pegar {ids[1]}`' not in tela and 'já viram a mão ali, só com eles caídos' in tela and 'Só com eles caídos. Nada mudou' in nao and uma == ['eu', None] and E['itens']['itens'][ids[1]]['dono'] == 'eu' and estado.valida(E) == []
        # a que falha: acorda a sala, e nada saiu do lugar
        for k, (sala, f, a) in atos.items():
            E = cena(sala, com=()); al = E['lugares']['cripta'].get('alarme', 0); b0 = dict(E['lugares'][sala].get('estoque') or {}); a0 = E['gente']['eu']['moedas']
            with dado(1): t = quieto(f, E, 'eu', *a)['texto']
            d = desc(E); R[f'{k}: falhou, eles acordam, e nada saiu do lugar'] = d['fase'] == 'encontro' and d['encontro']['viu'] == 'eles' and d['sala'] == sala and 'ELES ACORDAM' in t and E['lugares'][sala].get('atento') == 1 and E['lugares']['cripta'].get('alarme', 0) == al + TS.GESTO_ALARME and dict(E['lugares'][sala].get('estoque') or {}) == b0 and E['gente']['eu']['moedas'] == a0 and estado.valida(E) == []
        R['acordados, o gesto acabou'] = bool(recusa(MS.contornar, E, 'eu', 'cripta_5'))
        # o Passo Manso (a frente do catálogo; aqui, com o módulo dele ou com um de mentira no lugar): a falha por pouco não acorda ninguém, e nada foi feito
        import types
        try: import catalogo as CT
        except ImportError: CT = types.SimpleNamespace(falso=True); sys.modules['catalogo'] = CT
        velho = getattr(CT, 'por_pouco', None); CT.por_pouco = lambda E, r: not r['passou']
        try:
            for k, (sala, f, a) in atos.items():
                E = cena(sala, com=()); a0 = E['gente']['eu']['moedas']; l0 = desc(E).get('lances', 0); s0 = E['lugares'][sala].get('atento')
                with dado(1): t = quieto(f, E, 'eu', *a)['texto']
                d = desc(E); R[f'{k}: a falha por pouco de quem tem o Passo Manso não acorda ninguém, e nada foi feito'] = d['sala'] == sala and d['encontro']['viu'] == 'grupo' and 'pisa em falso' in t and 'SEM SER VISTO' in t and d['lances'] > l0 and sombra.mexido(E, 'eu', sala) == 1 and E['gente']['eu']['moedas'] == a0 and E['lugares'][sala].get('atento') == s0 and estado.valida(E) == []
        finally:
            if getattr(CT, 'falso', False): sys.modules.pop('catalogo', None)
            else: CT.por_pouco = velho
        R['sem o módulo dele, falhou é falhou'] = sombra.por_pouco(E, dict(passou=False, margem=-1, teste='escondido', quem='eu')) is False
        E = cena('cripta_4', com=(), estala=True)
        with dado(19): t = quieto(MS.abrir, E, 'eu', 'guardado', 'grampo')['texto']
        R['a armadilha que ninguém achou estala, e acorda a sala'] = desc(E)['encontro']['viu'] == 'eles' and 'ELES ACORDAM' in t
        E = cena(com=()); E['lugares'][desc(E)['masmorra']]['portas'][MS._pk('cripta_3', 'cripta_5')] = dict(estado='fechada', material='madeira', cat=0, fechadura=None); E['lugares']['cripta_3'].setdefault('armadilhas', []).append(dict(tipo='dardo', cat=0, onde='porta:cripta_5', achada=None, feita=None))
        with dado(19): q = next(x for x in quieto(MS.contornar, E, 'eu', 'cripta_5')['texto'].split('\n') if x.startswith('PAROU'))
        R['a armadilha na porta, com gente ali: a tela só oferece o que se faz calado, e as duas ordens valem'] = 'disparar' not in q and '`masmorra.py desarmar`' in q and '`masmorra.py contornar cripta_5`' in q and recusa(MS.disparar, copy.deepcopy(E), 'eu') is not None and recusa(MS.desarmar, copy.deepcopy(E), 'eu') is None and recusa(MS.contornar, copy.deepcopy(E), 'eu', 'cripta_5') is None
        # contornar: passa, a sala de trás segue com gente, e a volta é por ela
        E = cena()
        with dado(19): t = quieto(MS.contornar, E, 'eu', 'cripta_5')['texto']
        R['contornar: o grupo todo entra na sala seguinte'] = desc(E)['sala'] == 'cripta_5' and desc(E).get('largo') == ['cripta_3'] and 'passa ao largo' in t and MS.bichos_de(E, 'cripta_3') == {'esqueleto': 3}
        d = json.loads(json.dumps(desc(E))); d.update(fase='anda', armadilha=None); MS._marca(E, 'eu', d, 'a prova passa a armadilha'); F = copy.deepcopy(E)
        with dado(19): quieto(MS.voltar, E, 'eu')
        R['na volta, eles ainda estão lá: escondido, vê-se primeiro'] = desc(E)['sala'] == 'cripta_3' and desc(E)['encontro']['viu'] == 'grupo'
        with dado(1): quieto(MS.voltar, F, 'eu')
        R['ou não'] = desc(F)['sala'] == 'cripta_3' and desc(F)['encontro']['viu'] == 'eles'
        # a armadilha parou o grupo na entrada da sala de trás: quem recua para ela entra de novo, e vê quem mora ali
        E = cena(com=()); E['lugares']['cripta_5']['bichos'] = {'esqueleto': 1}
        with dado(19): quieto(MS.contornar, E, 'eu', 'cripta_5'); a = desc(E)['fase']; quieto(MS.voltar, E, 'eu'); b = desc(E)['sala']; quieto(MS.recuar, E, 'eu')
        R['recuar para a sala onde só a armadilha o tinha parado: quem mora ali aparece'] = a == 'armadilha' and b == 'cripta_3' and desc(E)['sala'] == 'cripta_5' and desc(E)['fase'] == 'encontro' and desc(E)['encontro']['viu'] == 'grupo'
        with dado(19): quieto(MS.recuar, E, 'eu')
        R['e dali ainda se recua por onde se veio'] = desc(E)['sala'] == 'cripta_3' and desc(E)['encontro']['viu'] == 'grupo'
        # quem vem atrás vem primeiro (o dragão acordado vem sempre), mesmo com gente na sala de trás; e, batido ele ali, quem mora na sala aparece
        def foge_para_a_contornada(com=()):
            E = cena(com=com); E['lugares']['cripta_5'].update(bichos={'ratazana': 1}, armadilhas=[])
            with dado(19): quieto(MS.contornar, E, 'eu', 'cripta_5')
            d = json.loads(json.dumps(desc(E))); d['encontro'].update(viu='eles', inicio='perto'); MS._marca(E, 'eu', d, 'a prova: a ratazana viu o grupo'); return E
        velha, indole = MS._persegue, MS.caca.K.INVESTE_FUGA; E = foge_para_a_contornada(); vieram = []
        try:
            MS._persegue = lambda E, pid, enc, para, L: vieram.append((enc['sala'], para)) or dict(fase='luta', texto='o dragão veio')
            R['quem vem atrás vem, com gente na sala de trás ou sem'] = quieto(MS.recuar, E, 'eu')['texto'] == 'o dragão veio' and vieram == [('cripta_5', 'cripta_3')]
            MS._persegue, MS.caca.K.INVESTE_FUGA = velha, 9; venceu = False
            for s in range(6):
                E = foge_para_a_contornada(('tome', 'rute')); a = quieto(MS.recuar, E, 'eu'); b = desc(E)['encontro']; quieto(MS.atacar, E, 'eu'); PMA.luta_robo(E, 'eu'); d = desc(E)
                if E['gente']['eu']['estado'] == 'vivo' and not MS.bichos_de(E, 'cripta_5'): venceu = True; break
            R['vencida ali a ratazana que veio atrás, aparecem os esqueletos que moram na sala'] = venceu and a['fase'] == 'encontro' and b['onde'] == 'cripta_3' and b['n'] == {'ratazana': 1} and d['sala'] == 'cripta_3' and d['fase'] == 'encontro' and d['encontro']['viu'] == 'eles' and d['encontro']['n'] == {'esqueleto': 3}
        finally: MS._persegue, MS.caca.K.INVESTE_FUGA = velha, indole
        # o que não dá
        E = cena('cripta_4', com=()); R['a força acorda a sala: recusa e aponta a gazua'] = 'gazua' in (recusa(MS.abrir, E, 'eu', 'guardado', 'força') or '')
        E = cena(com=()); R['contornar para trás: é recuar'] = 'recuar' in (recusa(MS.contornar, E, 'eu', 'cripta_2') or ''); R['para onde não há porta: diz as passagens'] = 'cripta_5' in (recusa(MS.contornar, E, 'eu', 'cripta_7') or '')
        E['lugares']['cripta']['portas']['cripta_3|cripta_5'] = dict(estado='trancada', material='ferro', cat=1, fechadura=1); R['a porta trancada: abrir primeiro'] = '`masmorra.py abrir cripta_5`' in (recusa(MS.contornar, E, 'eu', 'cripta_5') or '')
        E = cena(com=(), luz=False)
        with dado(19): quieto(MS.contornar, E, 'eu', 'cripta_5')
        R['às cegas, só se passa ao largo'] = desc(E)['sala'] == 'cripta_5'
        # na entrada, recuar é sair (antes, `recuar` mandava `sair`, `sair` mandava `recuar`, e só restava lutar)
        def na_escada(quem, viu='eles', vem=True, luz='tocha'):
            E = PMA.vila(); quieto(MS.descer, E, 'eu', 'cripta', com=[], luz=luz, quem_luz='eu'); s = desc(E)['sala']; E['lugares'][s]['bichos'] = dict(quem)
            quieto(MS._encontro, E, 'eu', dict(sala=s, onde=s, n=dict(quem), chefe=None, dragao=None, viu=viu, surpresa=None, inicio='perto', ouviu=False, **(dict(vem=True, chegou=dict(quem)) if vem else {})), []); return E
        for k, q, viu in (('os mortos não vêm atrás', {'esqueleto': 2}, 'eles'), ('o lobo não viu', {'lobo': 2}, 'grupo')):
            E = na_escada(q, viu); t = '\n'.join(MS.le_encontro(E, 'eu')); r = MS.recuar(E, 'eu'); R[f'na entrada, {k}: recuar é sair, e a mesa diz'] = 'sai ' in t.split('`masmorra.py recuar` (')[1][:4] and r['fase'] == 'fim' and desc(E) is None and E['lugares']['cripta_1']['bichos'] == q and estado.valida(E) == []
        E = na_escada({'lobo': 2}); r = quieto(MS.recuar, E, 'eu'); R['na entrada, o lobo vem atrás: a luta abre ali'] = r['fase'] == 'luta' and desc(E)['sala'] == 'cripta_1' and 'a luta é na entrada' in r['texto']
        E = na_escada({'esqueleto': 2}); quieto(MS.atacar, E, 'eu'); r = None
        for _ in range(40):
            if (desc(E) or {}).get('fase') != 'luta': break
            r = quieto(MS.luta_roda, E, 'eu', [f"{E['gente']['eu']['nome']}: recuar"])
        R['na entrada, quem larga a luta sai da masmorra'] = E['gente']['eu']['estado'] != 'vivo' or r['fase'] == 'fim' and desc(E) is None and 'larga o campo e sai da masmorra' in r['texto'] and E['lugares']['cripta_1']['bichos'].get('esqueleto', 0) >= 1 and estado.valida(E) == []
        E = na_escada({'esqueleto': 2}, vem=False); E['gente']['eu']['marca']['masmorra']['anterior'] = 'cripta_2'; E['lugares']['cripta_2'].update(bichos={}, armadilhas=[]); quieto(MS.recuar, E, 'eu'); R['quem volta de dentro e acha gente na escada recua para dentro'] = desc(E)['sala'] == 'cripta_2'
        # gente na escada, e o grupo calado: `descer escondido` chega sem se anunciar, e na volta `sair` passa ao largo deles (antes: a escada só se abria às claras, `sair` mandava `recuar`, e `recuar` levava para dentro: só restava lutar)
        def calado_na_escada(v, esc=True):
            E = PMA.vila(); E['lugares']['cripta_1']['bichos'] = {'esqueleto': 2}; E['lugares']['cripta_2'].update(bichos={}, armadilhas=[])
            with dado(v): quieto(MS.descer, E, 'eu', 'cripta', luz='tocha', quem_luz='eu', escondido=esc)
            return E
        E = calado_na_escada(19); viu = [desc(X)['encontro']['viu'] for X in (E, calado_na_escada(1), calado_na_escada(19, False))]; lan = desc(E)['lances']; chega = '\n'.join(MS.le_encontro(E, 'eu')); nao1 = recusa(MS.sair, E, 'eu') or ''
        with dado(19): quieto(MS.contornar, E, 'eu', 'cripta_2'); quieto(MS.voltar, E, 'eu')
        volta = '\n'.join(MS.le_encontro(E, 'eu')); ha = sombra.saida_do_encontro(E, 'eu', desc(E)); F = json.loads(json.dumps(E))
        with dado(1): quieto(MS.sair, F, 'eu')
        nao2 = recusa(MS.sair, F, 'eu') or ''
        with dado(19): r = quieto(MS.sair, E, 'eu')
        R['`descer escondido` chega à escada sem se anunciar (1 lance a mais); falhou, ou sem dizer `escondido`, eles veem'] = viu == ['grupo', 'eles', 'eles'] and lan == 1 and '`sair`' not in chega and 'recuar é o jeito de sair dali' in nao1
        R['na volta, com gente na escada, `sair` passa ao largo deles e vai embora; visto, a recusa diz os dois jeitos que restam'] = '`sair` (para fora)' in volta and '`sair`' in ha and r['fase'] == 'fim' and desc(E) is None and E['lugares']['cripta_1']['bichos'] == {'esqueleto': 2} and desc(F)['encontro']['viu'] == 'eles' and 'entre o grupo e a saída' in nao2 and '`masmorra.py ir cripta_1 escondido`' in nao2 and estado.valida(E) == [] and estado.valida(F) == []
        # a boca com gente dentro (a sala estreita que o grupo contornou): a luta abria em cima do morto parado ali, como se ele não estivesse
        E = cena(com=()); livre = '\n'.join(MS.le_encontro(E, 'eu')); E['lugares']['cripta_2']['bichos'] = {'corpo-seco': 1}; cheia = '\n'.join(MS.le_encontro(E, 'eu')); nao = recusa(MS.atacar, E, 'eu', passagem=True) or ''
        R['com gente na passagem de trás, a tela não oferece a boca, e quem a pede ouve por quê'] = '[passagem]' in livre and 'passagem' not in cheia and 'também há gente' in nao and desc(E)['fase'] == 'encontro' and sombra.boca(E, desc(E)) is None
        E['gente']['eu']['marca']['masmorra']['largo'] = ['cripta_2']; R['a tela diz para onde o `recuar` leva: para fora, para dentro, para a sala de trás, e se nela ainda há gente'] = '`masmorra.py recuar` (sai da masmorra, sem ser visto)' in chega and '`masmorra.py recuar` (volta ao corredor dos nichos, sem ser visto)' in volta and '`masmorra.py recuar` (volta ao corredor dos nichos, onde ainda há gente, sem ser visto)' in '\n'.join(MS.le_encontro(E, 'eu'))
        E = cena(com=()); com_gente = recusa(estado.presente, E, 'eu', 'duelar') or ''; d = json.loads(json.dumps(desc(E))); d.update(fase='anda', encontro=None); MS._marca(E, 'eu', d, 'a prova esvazia a sala'); sem = recusa(estado.presente, E, 'eu', 'duelar') or ''
        R['o ato da vila recusado no meio da descida só manda `sair` quando o `sair` vale'] = 'masmorra.py ver' in com_gente and 'masmorra.py sair' not in com_gente and 'masmorra.py sair' in sem
        R['quem aparece concorda em número: APARECE o corpo-seco, APARECEM 2 esqueletos'] = [MS._quem_aparece(dict(viu='eles', n=n), MS._diz_bando(n)).split(':')[0] for n in ({'corpo-seco': 1}, {'esqueleto': 2})] == ['APARECE', 'APARECEM']
        import criaturas
        R['na escada, a tela diz que ali é corredor de um, e a frase do bando diz quantos chegam de cada vez'] = 'aqui é corredor de um) · `masmorra.py' in chega and 'num corredor de um, só um chega de cada vez' in chega and 'num corredor de um, só 2 chegam de cada vez' in criaturas.ameaca('goblin', n=5)
        # quem vinha voltando por uma sala com gente, larga a luta e recua para dentro ainda sabe por onde veio (antes: a tela mandava `recuar`, o `recuar` mandava `sair`, o `sair` mandava `recuar`)
        for s in range(1, 9):
            E = cena(semente=s, com=()); E['lugares']['cripta_5'].update(bichos={}, armadilhas=[])
            with dado(19): quieto(MS.contornar, E, 'eu', 'cripta_5'); t = quieto(MS.voltar, E, 'eu')['texto']
            quieto(MS.atacar, E, 'eu')
            for _ in range(20):
                if desc(E) and desc(E).get('fase') == 'luta' and recusa(MS.luta_roda, E, 'eu', [f"{E['gente']['eu']['nome']}: fugir"]): quieto(MS.luta_roda, E, 'eu', [])      # (a fuga que falhou só se tenta de novo na rodada seguinte)
            if E['gente']['eu']['estado'] == 'vivo' and desc(E) and desc(E)['sala'] == 'cripta_5': break
        d = desc(E) or {}; R['quem foge da luta para dentro sabe por onde veio, e o `recuar` que a tela oferece vale'] = d.get('sala') == 'cripta_5' and d.get('anterior') == 'cripta_3' and d.get('caminho', [])[-2:] == ['cripta_3', 'cripta_5'] and estado.valida(E) == []
        # entre dois bandos (a sala de onde veio também tem gente): quem foge da luta corre para o lado da escada, e o `recuar` segue sendo a sala de onde veio (antes: ia de um bando ao outro sem fim)
        def cercado(d2=None):
            E = cena(com=()); E['lugares']['cripta_5'].update(bichos={'esqueleto': 1}, armadilhas=[]); d = json.loads(json.dumps(desc(E)))
            d.update(dict(sala='cripta_3', anterior='cripta_5', caminho=['cripta_1', 'cripta_2', 'cripta_3']) | (d2 or {})); d['encontro'].update(viu='eles', inicio='perto', surpresa=None); MS._marca(E, 'eu', d, 'a prova o põe entre dois bandos'); return E
        def larga_a_luta(E):
            quieto(MS.atacar, E, 'eu'); r = None
            for _ in range(20):
                if (desc(E) or {}).get('fase') != 'luta': break
                if recusa(MS.luta_roda, E, 'eu', [f"{E['gente']['eu']['nome']}: fugir"]): quieto(MS.luta_roda, E, 'eu', [])
            return r
        for s in range(8):
            E = cercado(); r = larga_a_luta(E)
            if E['gente']['eu']['estado'] == 'vivo': break
        F = cercado(); quieto(MS.recuar, F, 'eu'); R['entre dois bandos, quem foge da luta sai para o lado da escada; o `recuar` volta à sala de onde veio'] = desc(E)['sala'] == 'cripta_2' and desc(E)['fase'] == 'anda' and desc(E)['anterior'] == 'cripta_1' and desc(F)['sala'] == 'cripta_5' and desc(F)['encontro']['viu'] == 'eles' and estado.valida(E) == []
        # quem desceu pela porta que riscou (não veio de sala nenhuma): recua pelo caminho que conhece, ou sai pela porta, se por ela se sai (antes: `recuar` dizia que ali era a entrada, e só restava lutar)
        import unica_oficio
        porta_ = dict(anterior=None, caminho=['cripta_3']); E = cercado(porta_); F = cercado(porta_); sai = unica_oficio.sai_pela_porta; quieto(MS.recuar, E, 'eu')
        try: unica_oficio.sai_pela_porta = lambda E, pid, d: d['sala'] == 'cripta_3'; t2 = '\n'.join(MS.le_encontro(F, 'eu')); quieto(MS.recuar, F, 'eu')
        finally: unica_oficio.sai_pela_porta = sai
        R['quem desceu pela porta riscada recua pelo caminho que conhece, ou por ela'] = desc(E)['sala'] == 'cripta_2' and desc(F) is None and 'sai da masmorra' in t2 and estado.valida(E) == [] and estado.valida(F) == []
        R['com a tocha acesa, a volta por onde se passou ao largo é `escondido`, e não `no escuro`'] = '(2 lances, escondido)' in t and 'no escuro' not in t
        R['sem ninguém à frente, `atacar`, `esperar` e `recuar` dizem isso em palavras'] = all('não há ninguém à frente' in (recusa(f, cena_vazia, 'eu') or '') for cena_vazia in [E] for f in (MS.atacar, MS.esperar, MS.recuar)) if d.get('fase') == 'anda' else False
        # sem gente na sala, tudo como antes
        E = PMA.vila(); quieto(MS.descer, E, 'eu', 'cripta', com=[], luz='tocha', quem_luz='eu'); d = desc(E); L, ef = [], []
        R['sem gente à frente, o gesto não existe'] = sombra.gesto(E, 'eu', d, 'eu', L, ef, 'x') is None and not L and not ef and sombra.mao(E, 'eu', d) is None and sombra.fases(E, 'eu') == ('anda',) and sombra.punhado(E, 'eu', d, {'prata': 99}, [1]) == ({'prata': 99}, [1]) and sombra.gestos(E, 'eu', d) == []
    return _fim('SO3 O GESTO ESCONDIDO', R)


def _o_que(E, pid, d, lim):
    """o que o robô pega escondido: o punhado da prata e dos bens, ou a peça de mais categoria cuja chance (a que a mesa diz) é de `lim` para cima; None quando nada vale o risco"""
    if any(q >= 1 for q in estado.livre(E, d['sala']).values()): return 'tudo'
    its = [it for it in E['itens']['itens'].values() if it.get('onde') == d['sala'] and not it.get('dono') and not estado.de_morto(it) and not sombra.no_olho(E, pid, it) and sombra.chance(E, pid, d, [pid], it)[1] >= lim]
    return max(its, key=lambda it: it.get('cat') or 0)['id'] if its else None


def ronda(E, pid, mid, lim=.85, blocos=6, conta=None):
    """A RONDA DO LADINO SÓ, pelo masmorra.py de verdade: entra escondido, abre e pega o que dá enquanto a chance do gesto é de `lim` para cima, passa ao largo, e volta quando a sala pesa, quando
    alguém o vê e ele escapa, ou quando o dia lá dentro acaba. Na luta, recua sempre: ele não veio lutar"""
    C = conta if conta is not None else {}; [C.setdefault(k, 0) for k in ('gestos', 'visto', 'lutas', 'largo')]; t = (E['gente'][pid].get('carga') or {}).get('tocha', 0)
    quieto(MS.descer, E, pid, mid, com=(), ordem=[pid], luz='tocha' if t else 'nada', quem_luz=pid if t else None); fui, larga, tenta = set(), set(), {}
    tesouro = lambda s: any(q >= 1 for q in estado.livre(E, s).values()) or any(it.get('onde') == s and not it.get('dono') and not estado.de_morto(it) for it in E['itens']['itens'].values())
    livre = lambda s: [v for v in MS._viz(E, s) if v not in fui | larga and (MS.porta(E, s, v) or {}).get('estado') not in ('trancada', 'emperrada')]
    for _ in range(300):
        p = E['gente'][pid]; d = MS.descida(p)
        if not d or p['estado'] != 'vivo': break
        sid = d['sala']; fui.add(sid); gd = E['lugares'][sid].get('guardado'); fecha = isinstance(gd, dict) and not gd.get('aberto') and tenta.get(sid, 0) < 5 and (gd.get('fechadura') or 0) <= 1; como = 'gazua' if manha.gazua_de(E, pid) else 'grampo'
        try:
            if d['fase'] == 'luta': C['lutas'] += 1; quieto(MS.luta_roda, E, pid, [f"{p['nome']}: recuar"]); continue
            if d['fase'] == 'armadilha': quieto(MS.contornar, E, pid); continue
            if d['fase'] == 'encontro':
                if not sombra.escondido(d): C['visto'] += 1; larga.add(sid); quieto(MS.recuar if d.get('anterior') else MS.atacar, E, pid); continue
                c = sombra.chance(E, pid, d, [pid])[1] if not sombra.as_cegas(E, pid, d) else 0
                if c >= lim and fecha: tenta[sid] = tenta.get(sid, 0) + 1; C['gestos'] += 1; quieto(MS.abrir, E, pid, 'guardado', como); continue
                if c >= lim and tesouro(sid) and not (isinstance(gd, dict) and not gd.get('aberto')) and (o := _o_que(E, pid, d, lim)): C['gestos'] += 1; quieto(MS.pegar, E, pid, o); continue
                vs = [v for v in livre(sid) if v != d.get('anterior')]
                if c >= lim and vs: C['largo'] += 1; quieto(MS.contornar, E, pid, vs[0]); continue
                fora = [v for v in d.get('caminho') or () if v in sombra.saidas(E, d) and v != d.get('anterior')][-1:]      # voltando, com gente entre ele e a escada: passa ao largo para o lado da saída, com a chance que houver (o recuo o levava para dentro outra vez, sem fim)
                if fora: C['largo'] += 1; quieto(MS.contornar, E, pid, fora[0]); continue
                larga.add(sid); quieto(MS.recuar, E, pid); continue
            if fecha: tenta[sid] = tenta.get(sid, 0) + 1; quieto(MS.abrir, E, pid, 'guardado', como); continue
            if tesouro(sid) and not (isinstance(gd, dict) and not gd.get('aberto')) and ('p', sid) not in larga: larga.add(('p', sid)); quieto(MS.pegar, E, pid); continue
            if livre(sid) and d.get('blocos', 0) < blocos and p['pv'] >= .5 * estado.pv_max(p): quieto(MS.ir, E, pid, livre(sid)[0], escondido=True); continue
            quieto(MS.sair, E, pid)
        except SystemExit as x:
            C.setdefault('recusas', []).append(str(x)[:90]); d = MS.descida(E['gente'][pid]) or {}
            if d.get('fase') == 'anda': larga.update(MS._viz(E, sid))
            else: quieto(MS.larga, E, pid, 'a ronda da prova não achou a saída'); break
    else: C['sem_fim'] = C.get('sem_fim', 0) + 1; quieto(MS.larga, E, pid, 'a ronda da prova não acabou') if MS.descida(E['gente'][pid]) else None      # o robô que não sai lá de dentro é defeito, dele ou da masmorra: a SO4 acusa
    return C


def so4(n):
    R = {}; k = max(30, n // 8); G = dict(prata=0, dias=0, morreu=0); L = dict(prata=0, dias=0, morreu=0, visto=0, gestos=0, ruim=0)
    with PMA.pasta():
        for s in range(1, 1 + max(4, n // 30)):
            with PMA.dado_semente(1000 + s): C, _ = PMA.vida(s, 'grupo', dias=10)
            G['prata'] += C['renda']; G['dias'] += max(1, C['dias']); G['morreu'] += len(C['morreu']) > 0
        for s in range(1, 1 + k):                           # o ladino só: a mão de Iniciante, Agilidade 80, três rondas, uma por dia
            E = PMA.vila(s); p = E['gente']['eu']; p['atributos']['Agilidade'] = 80; p['maestria']['manha'] = 2; p0 = prata(E); a0 = sum(int(estado.livre(E, x).get('prata', 0)) for x in MS.salas(E, 'cripta')); d0 = estado.agora(E); C = {}
            for v in range(3):
                if E['gente']['eu']['estado'] != 'vivo': break
                E['gente']['eu']['corpo'] = dict(fome=0, sono=0, cansaco=0); E['gente']['eu']['pv'] = estado.pv_max(E['gente']['eu']); ronda(E, 'eu', 'cripta', conta=C)
                quieto(ato.esperar, E, 'eu', max(1, (2 - E['relogio']['bloco']) % 6 or 6)) if E['gente']['eu']['estado'] == 'vivo' else None
            L['morreu'] += E['gente']['eu']['estado'] != 'vivo'; L['prata'] += (a0 - sum(int(estado.livre(E, x).get('prata', 0)) for x in MS.salas(E, 'cripta'))) if E['gente']['eu']['estado'] == 'vivo' else 0
            L['dias'] += max(1, (estado.agora(E) - d0) / 6); L['visto'] += C['visto']; L['gestos'] += C['gestos']; L['sem_fim'] = L.get('sem_fim', 0) + C.get('sem_fim', 0); L['ruim'] += prata(E) != p0 or bool(estado.valida(E))
    a, b = L['prata'] / k, G['prata'] / max(4, n // 30)
    R[f'o ladino só leva {a:.0f} de prata da cripta em três rondas, e o grupo {b:.0f} em dez dias'] = 0 < a <= b
    R[f'tem risco: visto {L["visto"] / k:.1f} vezes por vida, morreu em {L["morreu"] / k:.0%}'] = L['visto'] > 0
    R['a prata fecha e o save fica inteiro'] = not L['ruim']; R['de lá se sai: nenhuma ronda fica rodando sem fim'] = not L['sem_fim']
    return _fim('SO4 A CRIPTA DO LADINO SÓ', R, f"o ladino só leva {a:.0f} de prata em três rondas ({L['gestos'] / k:.1f} gestos, visto {L['visto'] / k:.1f} vezes, morto em {L['morreu'] / k:.0%} das vidas); o grupo, {b:.0f} em dez dias")


# ---------------------------------------------------------------- A VILA: a mão na bolsa, o cepo, o dia sem prata ----------------------------------------------------------------
def so5(n):
    R = {}; E, pid = mundo(); p = E['gente'][pid]; lid = p['lugar']; A = {'da lista': [0, 0]}
    vs = sorted(sombra._daqui(E, pid, 30), key=lambda k: E['gente'][k]['moedas']); pobre, rico = vs[0], vs[-1]
    # a chance da mesa é a do dado: a mesma conta, muitas vezes, em três alturas de alerta
    for al, v in ((0, rico), (12, pobre), (21, rico)):
        F = copy.deepcopy(E); F['gente'][pid]['marca']['sombra_mao'] = {lid: [[F['relogio']['dia'] - 1, al, None, 0]]} if al else {}
        a, b = sombra.chance_furto(F, pid, v); c, mais, _, _ = sombra.conta_furto(F, pid, v); X = [quieto(manha.testa, F, pid, 'furto', contra=c, mais=mais) for _ in range(max(400, 8 * n))]
        pa, pb = sum(x['passou'] for x in X) / len(X), sum(x['falhou_feio'] for x in X) / len(X); dv = lambda q: 3.5 * (q * (1 - q) / len(X)) ** .5 + .004
        R[f'alerta {al}: leva {a:.0%} na mesa e {pa:.0%} no dado, pego {b:.0%} e {pb:.0%}'] = abs(a - pa) <= dv(a) and abs(b - pb) <= dv(b)
        E['turno']['dados'] = []
    F = copy.deepcopy(E); F['gente'][pid]['lacos'] = {rico: 'mãe'}; R['a bolsa de quem é da sua gente sai com o laço, e a dos outros, sem'] = f"{E['gente'][rico]['nome']} ({gente.laco_diz('mãe')})" in sombra._quem_diz(F, pid, rico) and '(' not in sombra._quem_diz(E, pid, rico).split(':')[1]
    # o furto que passa: a prata sai da bolsa da vítima, um bloco, o alerta, o treino
    m0 = prata(E); a0, b0, t0 = p['moedas'], E['gente'][rico]['moedas'], estado.agora(E)
    with dado(15): t = quieto(sombra.furta, E, pid, E['gente'][rico]['nome'])
    p = E['gente'][pid]; q = p['moedas'] - a0; R['a prata sai da bolsa da vítima, e o mundo tem a mesma'] = q > 0 and b0 - E['gente'][rico]['moedas'] == q and prata(E) == m0 and f'{q} de prata' in t
    R['custa um bloco, treina a mão, e o save fica inteiro'] = estado.agora(E) == t0 + 1 and p['treino'].get('manha', 0) >= 1 and estado.valida(E) == []
    R['no dia do furto o alerta é o dobro (3 e 3)'] = sombra.alerta(E, pid, lid) == TS.ALERTA + TS.ALERTA_HOJE + (TS.ALERTA_GRANDE[1] if q >= TS.ALERTA_GRANDE[0] else 0)
    R['a mesma bolsa, no mesmo dia, não'] = 'uma vez por pessoa por dia' in (recusa(sombra.furta, E, pid, rico) or '')
    R['o Mestre lê quem deu pela falta, e a mesa não'] = E['gente'][rico]['nome'] in ' '.join(sombra.so_mestre(E)) and E['gente'][rico]['nome'] not in ' '.join(sombra.mesa(E))
    F = copy.deepcopy(E); F['relogio']['dia'] += 1; R['amanhã, só o que ele soma'] = sombra.alerta(F, pid, lid) == sombra.alerta(E, pid, lid, True) == sombra.alerta(E, pid, lid) - TS.ALERTA_HOJE
    F['relogio']['dia'] += TS.ALERTA_DIAS - 1; R['em sete dias some'] = sombra.alerta(F, pid, lid) == 0 and sombra.mesa(F) == []
    outra = next(k for k, l in E['lugares'].items() if l.get('tipo') == 'cidade'); R['o alerta é daquela vila só'] = sombra.alerta(E, pid, outra) == 0
    # a bolsa magra: leva só o que há; a vazia recusa
    F, q_ = mundo(); v = sombra._daqui(F, q_)[0]; F['gente'][v]['moedas'] = 1
    with dado(16): quieto(sombra.furta, F, q_, v)
    R['de quem tem 1, sai 1, e a bolsa não fica abaixo de zero'] = F['gente'][v]['moedas'] == 0 and estado.valida(F) == []
    F['relogio']['dia'] += 1; R['a bolsa vazia recusa'] = 'vazia' in (recusa(sombra.furta, F, q_, v) or '')
    # as recusas, sem mudar nada
    F, q_ = mundo(); v = sombra._daqui(F, q_)[0]; fora_ = next(k for k, x in F['gente'].items() if x.get('lugar') != F['gente'][q_]['lugar'] and x.get('estado') == 'vivo'); antes = json.dumps(F, sort_keys=True, default=str)
    casos = {'quem não existe': (F, q_, 'ninguém'), 'quem está longe': (F, q_, fora_), 'por ordem a outro': (F, v, q_)}
    for k, (G, x, y) in casos.items(): R[f'recusa: {k}'] = bool(recusa(sombra.furta, G, x, y)) and json.dumps(F, sort_keys=True, default=str) == antes
    F['relogio']['bloco'] = 5; R['recusa: de noite'] = 'de dia' in (recusa(sombra.furta, F, q_, v) or ''); F['relogio']['bloco'] = 2
    R['a lista e o `ver` só olham'] = bool(quieto(sombra.furta, F, q_)) and bool(quieto(sombra.furta, F, q_, v, True)) and json.dumps(F, sort_keys=True, default=str) == antes
    # o que pesa: a bolsa gorda, a guarda, a desconfiança (cada um, o número da página)
    c0 = sombra.conta_furto(F, q_, v)[0]; G = copy.deepcopy(F); G['gente'][v]['memoria'] = [dict(dia=1, de=q_, o_que='prova', peso=-2)]; R['quem desconfia segura a bolsa (+4)'] = sombra.conta_furto(G, q_, v)[0] - c0 == TS.FURTO_DESCONFIA[1]
    G = copy.deepcopy(F); G['gente'][v].update(moedas=100, papel='lavrador'); c1 = sombra.conta_furto(G, q_, v)[0]; G['gente'][v]['moedas'] = 200; c2 = sombra.conta_furto(G, q_, v)[0]; G['gente'][v]['papel'] = 'guarda'; c3 = sombra.conta_furto(G, q_, v)[0]
    R['a bolsa gorda (+4) e quem vigia por ofício (+4)'] = c2 - c1 == TS.FURTO_GORDA[1] and c3 - c2 == TM.FURTO['guarda']
    return _fim('SO5 A MÃO NA BOLSA', R)


def _pego(moedas=100, **k):
    """alguém que acabou de ser pego (o dado posto no 1), na capital"""
    E, pid = mundo(moedas=moedas, **k); v = max(sombra._daqui(E, pid, 200), key=lambda x: E['gente'][x]['moedas'])
    with dado(1): t = quieto(sombra.furta, E, pid, v)
    return E, pid, v, t


def so6(n):
    R = {}; import mercado, unica, viagem
    E, pid, v, t = _pego(); p = E['gente'][pid]; lid = p['lugar']; m = sombra._m(p, 'preso'); g = [k for k in sombra._daqui(E, pid) if E['gente'][k].get('papel') in ('guarda', 'capitão') and k != v]
    peso = lambda E, k: sum(x['peso'] for x in E['gente'][k].get('memoria') or [] if x.get('de') == pid)
    R['a guarda segura, e a tela diz as duas saídas com o preço'] = isinstance(m, dict) and '`manha.py multa`' in t and '`manha.py cepo`' in t and str(m['multa']) in t and m['multa'] % 3 == 0
    R['a vítima lembra −2, a guarda −2, a praça −1'] = peso(E, v) == -2 and all(peso(E, k) == -2 for k in g) and all(peso(E, k) == -1 for k in sombra._daqui(E, pid) if k != v and k not in g and E['gente'][k].get('papel'))
    R['nada saiu da bolsa dela, e o save está inteiro'] = p['moedas'] == 100 and estado.valida(E) == []
    presos = {'esperar': (ato.esperar, 1), 'trabalhar': (ato.trabalhar, 1), 'treinar': (ato.treinar, 1, 'adaga'), 'dormir': (ato.dormir, 1), 'comprar': (mercado.comprar, 'comida', 1), 'furtar outra vez': (sombra.furta, sombra._daqui(E, pid)[0]), 'recado': (sombra.recado,), 'treinar a manha': (manha.treinar, 1)}
    presos.update({'viajar': (viagem.ir, next(k for k, l in E['lugares'].items() if l.get('tipo') == 'vila')), 'vender': (mercado.vender, 'comida', 1), 'comer': (ato.comer,)})
    for k, (f, *a) in presos.items(): b = json.dumps(E, sort_keys=True, default=str); R[f'preso não faz: {k}'] = 'a guarda segura' in (recusa(f, E, pid, *a) or '') and json.dumps(E, sort_keys=True, default=str) == b
    ms = quieto(turno.mesa, E); R['a MESA diz, numa linha só, e a praça que viu também'] = ms.count('A GUARDA SEGURA VOCÊ') == 1 and sum(sombra.PEGO in x for x in ms.split('\n') if x.startswith('- ') and 'desconfia' in x) <= 3
    # a multa
    F = copy.deepcopy(E); m0 = prata(F); c0 = F['lugares'][lid]['estoque']['prata']; t0 = estado.agora(F); quieto(sombra.multa, F, pid)
    R['a multa é o triplo, vai para o caixa da vila, e solta na hora'] = F['lugares'][lid]['estoque']['prata'] - c0 == m['multa'] and prata(F) == m0 and estado.agora(F) == t0 and not recusa(ato.esperar, F, pid, 1) and estado.valida(F) == []
    F = copy.deepcopy(E); F['gente'][pid]['marca']['sombra_multas'] = {lid: TS.MULTAS}; R['depois de duas multas, só o cepo'] = 'só o cepo' in (recusa(sombra.multa, F, pid) or '') and '`manha.py multa`' not in sombra._escolhe(F, pid)
    F = copy.deepcopy(E); F['gente'][pid]['moedas'] = 0; R['sem prata, a multa recusa e aponta o cepo'] = '`manha.py cepo`' in (recusa(sombra.multa, F, pid) or '')
    # o cepo
    F = copy.deepcopy(E); F['gente'][pid]['moedas'] = 0; t0 = estado.agora(F); m0 = prata(F); t = quieto(sombra.cepo, F, pid); q = F['gente'][pid]
    R['o cepo são três dias inteiros, vivo, sem prata nascer'] = estado.agora(F) - t0 == TM.FURTO['preso_dias'] * M.BLOCOS_DIA and q['estado'] == 'vivo' and prata(F) == m0 and estado.valida(F) == [] and not recusa(ato.esperar, F, pid, 1)
    R['a fome e o sono do cepo não matam nem descansam'] = q['corpo']['fome'] <= 6 and 1 <= q['corpo']['sono'] <= 7
    # quem chega à praça passando fome, ferido, sai vivo: a guarda dá o pão na hora; sem pão no celeiro, ele come do que leva; sem nenhum dos dois, a escolha avisa antes
    def no_cepo(celeiro, carga):
        G = copy.deepcopy(E); q = G['gente'][pid]; q['corpo'] = dict(fome=8, sono=2, cansaco=0); q['pv'] = 4; G['lugares'][lid]['estoque']['comida'] = celeiro; q.setdefault('carga', {})['comida'] = carga; G['relogio']['bloco'] = 5; diz = sombra._escolhe(G, pid)
        with mundo_parado(): t = quieto(sombra.cepo, G, pid)
        return G, G['gente'][pid], diz, t
    G, q1, diz, t1 = no_cepo(50, 0); R['quem entra no cepo quase morto e com fome sai vivo, alimentado pelo celeiro'] = q1['estado'] == 'vivo' and q1['pv'] >= 4 and G['lugares'][lid]['estoque']['comida'] < 50 and 'a pão e água' in diz and 'a pão e água' in t1 and estado.valida(G) == []
    G, q1, diz, t1 = no_cepo(0, 9); R['sem pão no celeiro, ele come do que leva'] = q1['estado'] == 'vivo' and q1['pv'] >= 4 and 0 < q1['carga']['comida'] < 9 and 'a pão e água' in diz and estado.valida(G) == []
    G, q1, diz, t1 = no_cepo(0, 0); R['sem pão nenhum, a escolha avisa antes, e a frase do fim não mente'] = 'só a água' in diz and 'pão e água' not in t1 and (q1['estado'] == 'vivo' or 'morreu no cepo' in t1)
    import dons; R['o cepo dá a alcunha de Mão-Leve, e ela anda com a notícia'] = any(a['nome'] == 'Mão-Leve' for a in dons.alcunhas(q)) and 'Mão-Leve' in t and any((x.get('alcunha') or {}).get('nome') == 'Mão-Leve' for x in F['mundo']['noticias'].values())
    R['quem viu o cepo gosta menos que quem só ouviu'] = max(peso(F, k) for k in sombra._daqui(F, pid) if F['gente'][k].get('papel')) <= -3
    # o segundo flagrante: a alcunha nasce mesmo com a multa paga
    F = copy.deepcopy(E); quieto(sombra.multa, F, pid); F['relogio']['dia'] += 1; F['relogio']['bloco'] = 2; w = next(k for k in sombra._daqui(F, pid, 50) if k != v); R['no primeiro, com a multa paga, ainda não há alcunha'] = not dons.alcunhas(F['gente'][pid])
    with dado(1): quieto(sombra.furta, F, pid, w)
    R['no segundo flagrante a alcunha nasce'] = any(a['nome'] == 'Mão-Leve' for a in dons.alcunhas(F['gente'][pid]))
    # longe da vila a tranca não vale; ao voltar, vale
    F = copy.deepcopy(E); outra = next(k for k, l in F['lugares'].items() if l.get('tipo') == 'cidade'); F['gente'][pid]['lugar'] = outra; R['longe dali ela só espera, e a mesa lembra'] = sombra.presa(F) is None and 'espera você' in ' '.join(sombra.mesa(F)) and 'só lá' in (recusa(sombra.multa, F, pid) or '')
    F['gente'][pid]['lugar'] = lid; R['ao voltar, ela segura'] = bool(sombra.presa(F))
    F = copy.deepcopy(E); R['o Mestre solta, com o porquê'] = bool(recusa(sombra.solta, F, pid, '')) and 'solta' in quieto(sombra.solta, F, pid, 'o mercador falou por ele') and sombra.presa(F) is None and estado.valida(F) == []
    # o Esgueiro: a fraqueza da classe, e o Casaco Vazio que responde antes
    import classe
    F, q2 = mundo(moedas=100); p2 = F['gente'][q2]; p2['classe'] = dict(chave='esgueiro', degrau=0, desde=1, via='oferta'); un = unica.pode(F, q2, 'casaco_vazio') is None
    w = max(sombra._daqui(F, q2, 200), key=lambda x: F['gente'][x]['moedas'])
    with dado(1): t = quieto(sombra.furta, F, q2, w)
    if un: R['o Casaco Vazio pergunta antes de a falha ter dono, e ninguém o segura'] = 'O CASACO VAZIO?' in t and sombra.presa(F) is None and 'antes da resposta' in (recusa(sombra.furta, F, q2, sombra._daqui(F, q2)[1]) or '')
    if un: b = json.dumps(F, sort_keys=True, default=str); R['com a pergunta do Casaco Vazio aberta nada mais anda (o dia virava, e a guarda o pegava calada), e a MESA o diz'] = all('nada mais anda antes da resposta' in (recusa(presos[k][0], F, q2, *presos[k][1:]) or '') for k in ('esperar', 'dormir', 'comer', 'trabalhar', 'recado', 'viajar')) and json.dumps(F, sort_keys=True, default=str) == b and 'nada mais anda antes da resposta' in ' '.join(__import__('unica_gente')._m_deve(F, q2, F['gente'][q2]))
    if un:      # a peça largada, reconhecida dias depois: a guarda vem na virada, o ato para ali (antes, ele seguia calado) e a tela diz qual peça foi; no cepo, os dias de agora pagam também essa (antes, o cepo morria no meio, para sempre)
        G = copy.deepcopy(F); p3 = G['gente'][q2]; mc = p3['marca'].pop('u_casaco'); p3['marca'].update(sombra_pego={mc['onde']: 3}, u_reconhece=dict(ate=G['relogio']['dia'] + 1, ef=mc['ef'], texto='alguém reconhece o Couro da Prova', onde=mc['onde'], peca='Couro da Prova'))
        H = copy.deepcopy(G); H['gente'][q2]['marca'].update(sombra_preso=dict(onde=mc['onde'], vitima=w, multa=9, dia=G['relogio']['dia'])); m0 = prata(H); t0 = estado.agora(H)
        with so_a_peca(): f, pq = quieto(ato.passa, G, q2, 9, 'esperar', para=True); tz = recusa(ato.esperar, G, q2, 1) or ''; t = quieto(sombra.cepo, H, q2)
        R['a peça reconhecida: a guarda vem na virada, o ato para, e a tela diz qual peça'] = f < 9 and G['relogio']['bloco'] == 0 and 'alguém reconheceu Couro da Prova' in pq and 'ESCOLHA: ' in pq and 'alguém reconheceu Couro da Prova' in tz and 'alguém reconheceu Couro da Prova' in ' '.join(sombra.mesa(G)) and G['gente'][q2]['marca']['sombra_pego'][mc['onde']] == 4 and estado.valida(G) == []
        R['reconhecida com ele no cepo: os três dias acabam, e pagam também essa'] = estado.agora(H) - t0 == 3 * M.BLOCOS_DIA and sombra.presa(H) is None and 'pagam também a mão na bolsa de' in t and prata(H) == m0 and estado.valida(H) == [] and not recusa(ato.esperar, H, q2, 1)
    if un: unica._dominios(); t = quieto(unica.usa, F, q2, 'casaco_vazio', solto=['nao']); R['`casaco nao`: a guarda segura, e a escolha vai na mesma tela'] = 'ESCOLHA: ' in t and bool(sombra.presa(F)) and estado.valida(F) == []
    pode = unica.pode; unica.pode = lambda E, pid, k, **x: 'prova' if k == 'casaco_vazio' else pode(E, pid, k, **x)
    try:
        F, q2 = mundo(moedas=100); F['gente'][q2]['classe'] = dict(chave='esgueiro', degrau=0, desde=1, via='oferta')
        with dado(1): quieto(sombra.furta, F, q2, w)
    finally: unica.pode = pode
    R['quem pega o Esgueiro lembra −3, não −2 (a fraqueza da classe)'] = sum(x['peso'] for x in F['gente'][w].get('memoria') or [] if x.get('de') == q2) == -3
    return _fim('SO6 PEGO', R)


def so7(n):
    R = {}
    for tipo in ('capital', 'vila', 'aldeia', 'posto'):
        for b in range(M.BLOCOS_DIA):
            E, pid = mundo(tipo, 60, 0, 50, moedas=0); E['relogio']['bloco'] = b; m0 = prata(E); ok = []
            for k, f in (('recado', sombra.recado), ('olheiro', sombra.olheiro), ('achado', sombra.achado)):
                F = copy.deepcopy(E); t0 = estado.agora(F)
                with dado(15): rz = recusa(f, F, pid)
                if not rz: ok.append(k); R[f'{tipo}, {b}, {k}: um bloco, paga de bolsa que existe'] = estado.agora(F) == t0 + 1 and F['gente'][pid]['moedas'] >= 1 and prata(F) == m0 and estado.valida(F) == [] and (b == 5 or 'um por dia' in (recusa(f, F, pid) or ''))
            R[f'{tipo}, bloco {b}: há caminho ({", ".join(ok)})'] = 'olheiro' in ok and 'achado' in ok and ('recado' in ok) == (b != TS.RECADO_NUNCA)
            sm = ' '.join(sombra.mesa(E)); R[f'{tipo}, bloco {b}: a mesa mostra os mesmos'] = all((f'`manha.py {k}`' in sm) == (k in ok) for k in ('recado', 'olheiro', 'achado'))
    # a jornada é uma só; a falha não paga; a guarda lembra; devolver
    E, pid = mundo(moedas=0); quieto(ato.trabalhar, E, pid, 2); R['quem já fez a jornada não recebe mais por serviço'] = 'jornada' in (recusa(sombra.recado, E, pid) or '') and 'jornada' in (recusa(sombra.olheiro, E, pid) or '')
    E, pid = mundo(moedas=0)
    with dado(1): t = quieto(sombra.olheiro, E, pid)
    gs = [k for k in sombra._daqui(E, pid) if E['gente'][k].get('papel') in ('guarda', 'capitão')]; R['o olheiro visto não recebe, a guarda lembra, e a vila fica alerta'] = E['gente'][pid]['moedas'] == 0 and all(gente.opiniao(E, k, pid)[0] == TS.OLHEIRO_PEGO for k in gs) and sombra.alerta(E, pid, E['gente'][pid]['lugar']) >= TS.ALERTA and estado.valida(E) == []
    E, pid = mundo(moedas=0); m0 = prata(E)
    with dado(15): quieto(sombra.achado, E, pid)
    a = sombra._m(E['gente'][pid], 'achado'); q0 = E['gente'][a['de']]['moedas']; quieto(sombra.devolve, E, pid)
    R['devolver: volta para o dono, ele lembra, e só uma vez'] = E['gente'][a['de']]['moedas'] == q0 + a['prata'] and gente.opiniao(E, a['de'], pid)[0] >= 1 and prata(E) == m0 and 'não há moeda' in (recusa(sombra.devolve, E, pid) or '')
    E, pid = mundo(moedas=40); R['quem tem prata não vê a linha'] = sombra.mesa(E) == []
    # a semana de quem começa sem nada, só com os três: come, dorme no chão, e não morre
    E, pid = mundo('vila', 60, 0, 50, moedas=0); p = E['gente'][pid]
    with mundo_parado():
        for _ in range(7 * M.BLOCOS_DIA):
            p = E['gente'][pid]
            if p['corpo']['fome'] >= 3 and p['moedas'] >= 1 and not recusa(ato.comer, E, pid): continue
            if E['relogio']['bloco'] in (5, 0): quieto(ato.dormir, E, pid, 1, chao=True); continue
            for f in (sombra.recado, sombra.olheiro, sombra.achado):
                if not recusa(f, E, pid): break
            else: quieto(ato.esperar, E, pid, 1)
    p = E['gente'][pid]; R[f"uma semana sem nada: vivo, com {p['moedas']} de prata na mão"] = p['estado'] == 'vivo' and p['corpo']['fome'] < 8
    return _fim('SO7 SEM PRATA', R)


TETO_VILA, TETO_ESTRADA = 1.1, 1.6      # em diárias do ofício do mesmo grau: ficando numa vila só; andando por quatro
def mede(n, teto, **k):
    """a prata por dia em n vidas. Passou do teto? Mais dez vidas antes de acusar: a média de duas passava dele por acaso uma vez em doze (o Lendário na estrada: 28,6 por dia, desvio 3,5, teto 32)"""
    X = [ladrao(**k)['dia'] for _ in range(n)]
    if sum(X) / len(X) > teto: X += [ladrao(**k)['dia'] for _ in range(10)]
    return sum(X) / len(X)


def renda(n):
    """a tabela da SO8: {perfil: (por dia numa vila, por dia na volta das vilas, a diária do ofício do mesmo grau)}"""
    k = max(3, min(24, n // 12)); X = {}
    for nome, agi, grau, of in PERFIS: sal = M.SALARIO[of or 'mestre'] * M.JORNADA; X[nome] = (mede(k, sal * TETO_VILA, agi=agi, grau=grau, lim=.78), mede(max(2, k // 2), sal * TETO_ESTRADA, agi=agi, grau=grau, lim=.78, vilas=4), sal)
    return X


def so8(n):
    X = renda(n); R = {}
    for nome, (a, b, sal) in X.items(): R[f'{nome}: {a:.1f} por dia numa vila (a diária: {sal})'] = a <= sal * TETO_VILA; R[f'{nome}: {b:.1f} na volta das vilas'] = b <= sal * TETO_ESTRADA
    R['e vale a pena: quem nasceu para isso tira pelo menos meia diária de quem não tem ofício'] = X['Iniciante de Agilidade 80'][0] >= M.SALARIO['diarista'] * M.JORNADA / 2
    a = ladrao(50, 0, per=50, lim=.6); R[f"sem mão nenhuma não é vida: {a['dia']:.1f} por dia"] = a['dia'] <= 2
    return _fim('SO8 A RENDA DO LADINO', R, ' · '.join(f'{k}: {a:.1f} ({b:.1f} na estrada)' for k, (a, b, _) in X.items()))


def so9(n):
    R = {}; velhos = {k: getattr(sombra, k) for k in ('apanha_na_boca', 'toma_o_lugar', 'diz_boca', 'na_boca')}; k = max(4, n // 15); acabou = 0
    def grita(*a, **k): raise RuntimeError('a luta sem a boca chamou a sombra')
    try:
        for x in velhos: setattr(sombra, x, grita)
        with PMA.pasta():
            for s in range(k):
                E = cena(semente=1 + s); quieto(MS.atacar, E, 'eu'); PMA.luta_robo(E, 'eu'); acabou += desc(E) is None or desc(E).get('fase') != 'luta'
    finally:
        for x, f in velhos.items(): setattr(sombra, x, f)
    R[f'{k} lutas sem a passagem: nenhum gancho da boca é chamado'] = acabou == k
    E, pid = mundo(moedas=40); junta = sombra.junta; L = gente.mesa(E)
    try: sombra.junta = lambda x: x; L0 = gente.mesa(E)
    finally: sombra.junta = junta
    falou = '- {}: desconfia de você (-2) — ouviu falar de Prova, ' + __import__('tabelas_dons').ALCUNHAS['furto'][1]
    R['a fama da praça sai numa linha só, no plural, e quem lembra de mais coisa segue na sua'] = sombra.junta([falou.format(x) for x in ('Rosa', 'Cosme', 'Hereu', 'Iria', 'Bento')] + [falou.format('Ana') + '; levou o meu recado', '- Rui: gosta de você (+1) — outra coisa']) == \
        ['- Rosa, Cosme, Hereu e mais 2: desconfiam de você (-2) — ouviram falar de Prova, ' + __import__('tabelas_dons').ALCUNHAS['furto'][1], falou.format('Ana') + '; levou o meu recado', '- Rui: gosta de você (+1) — outra coisa']
    R['quem nunca furtou não ganha linha: nem na mesa, nem no SÓ O MESTRE, nem na tranca'] = sombra.mesa(E) == [] and sombra.so_mestre(E) == [] and sombra.presa(E) is None and L == L0 and not [x for x in E['gente'][pid].get('marca') or {} if x.startswith('sombra')]
    E = PMA.vila(); antes = json.dumps(E, sort_keys=True, default=str); R['a vila de teste, onde ninguém lembra, recusa com a frase'] = all('mundo de verdade' in (recusa(f, E, 'eu', *a) or '') for f, a in ((sombra.furta, ('lino',)), (sombra.furta, ()), (sombra.recado, ()), (sombra.olheiro, ()), (sombra.achado, ()), (sombra.devolve, ()))) and sombra.mesa(E) == [] and json.dumps(E, sort_keys=True, default=str) == antes
    for i, torta in enumerate((dict(mao=7, preso=3, achado='x', fez=[], tentou=None, mexeu={'a': 1}), dict(mao={'x': [1, [2]]}, preso={'onde': 4}, achado={'dia': 1}, mexeu={'a': [1]}, multas=9, pego=2))):
        E, pid = mundo(moedas=0); E['gente'][pid].setdefault('marca', {}).update({'sombra_' + x: v for x, v in torta.items()})
        try: quieto(sombra.mesa, E); quieto(sombra.so_mestre, E); quieto(sombra.furta, E, pid); a = sombra.presa(E) is None and bool(recusa(sombra.multa, E, pid)) and bool(recusa(sombra.devolve, E, pid)) and sombra.mexido(E, pid, 'a') == 0
        except Exception as x: a = False
        R[f'a marca torta ({i + 1}) não quebra a mesa nem prende ninguém'] = a
    # entre uma morte e o próximo personagem não há "você": a mesa sai sem linha, ninguém está preso, e cada comando recusa com a frase, sem mexer no save
    E, pid = mundo(); p = E['gente'][pid]; p.pop('jogador', None); p['estado'] = 'morto'
    with PMA.pasta() as d:
        estado.grava(E); arq = lambda: {os.path.join(r, f): open(os.path.join(r, f), 'rb').read() for r, _, fs in os.walk(d) for f in fs}; antes = arq()
        diz = [recusa(sombra.comando, x.split(), {}) or '' for x in ('furtar', 'furtar Rosa', 'multa', 'cepo', 'solta porque', 'recado', 'olheiro', 'achado', 'devolve')]
        R['sem personagem vivo, nenhuma linha, e todo comando recusa com a frase'] = estado.eu(E) is None and sombra.mesa(E) == [] and sombra.so_mestre(E) == [] and sombra.presa(E) is None and all(x == 'não há personagem. Nada mudou.' for x in diz) and arq() == antes
    return _fim('SO9 QUEM NÃO USA NÃO SENTE', R)


def so10(n):
    R = {}; aqui = os.path.dirname(os.path.abspath(__file__)); le = lambda f: open(os.path.join(aqui, f), encoding='utf-8').read(); fonte = le('sombra.py') + le('tabelas_sombra.py'); import unica_gente
    vale = dict(masmorra=set(re.findall(r"'(\w+)'", re.search(r'cmds = \((.*?)\)\n', le('masmorra.py'), re.S).group(1))), manha={'ver', 'chance', 'treinar'} | set(sombra.COMANDOS) | set(unica_gente.COMANDOS['manha']))
    ditos = {(a, b) for a, b in re.findall(r'`(masmorra|manha)\.py (\w+)', fonte) if not b.isupper()}; R[f'os {len(ditos)} comandos que os textos dizem existem'] = len(ditos) > 12 and all(b in vale[a] for a, b in ditos)
    R['sem travessão no texto do jogo'] = not re.search('[\u2013\u2014]', fonte)
    R['toda palavra da tabela é um comando'] = set(TS.PALAVRAS['masmorra']) <= vale['masmorra'] and set(TS.PALAVRAS['manha']) <= vale['manha']
    # o que a linha dos gestos escreve, a linha de comando aceita
    with PMA.pasta():
        E = cena(); t = next(x for x in MS.le_encontro(E, 'eu') if x.startswith('SEM SER VISTO')); g = [x.split() for x in re.findall(r'`([^`]+)`', t)]; R['cada gesto escrito é aceito como está'] = len(g) >= 3 and all(sombra.palavras('masmorra', x, {}) == x for x in g)
    # quantos dias de contrato a descida pede se diz antes da prata, e é a conta da recusa na boca da masmorra
    import contrato
    E, pid = mundo(moedas=5000); p = E['gente'][pid]; ok = []
    for lid in sorted({q['lugar'] for q in E['gente'].values() if q['estado'] == 'vivo' and MS.masmorras(E, q['lugar'])}):
        p['lugar'] = lid; ks = contrato.lista(E, pid); ms = MS.masmorras(E, lid)
        if not ks or len(ms) != 1: continue
        k = ks[0]; m = re.search(r'para descer à masmorra daqui, (\d+) dias', contrato.para_descer(E, pid)); d = int(m[1]) if m else 0; pede = lambda F: recusa(contrato.confere, F, pid, [k], 2 * MS._longe(F, ms[0]) + M.BLOCOS_DIA, desce=True)
        F, G = copy.deepcopy(E), copy.deepcopy(E); quieto(contrato.contrata, F, pid, k, d or 1); quieto(contrato.contrata, G, pid, k, max(1, d - 1)); r = pede(G) or ''; ok.append(d > 1 and m[0] in '\n'.join(contrato.ver(E, pid)) and pede(F) is None and f'dias=1`' in r and 'menos blocos' not in r)
        ok[-1] = ok[-1] and f'dias={d}`' in (pede(copy.deepcopy(E)) or '')      # e a quem não tem contrato, os dias que a descida pede (antes, `dias=1`, e a tela seguinte recusava)
    R[f'os dias de contrato que a descida pede se dizem antes da prata ({len(ok)} vilas), e a recusa não oferece o que não há'] = len(ok) > 2 and all(ok)
    # procurar e passar não contam quantas coisas há: a mesma linha, sem número, com nada, com uma ou com três escondidas, e a passagem também
    def olha(n, f):
        E = cena(escondido=False); E['gente']['eu']['marca']['masmorra'].update(encontro=None, fase='anda'); s = E['lugares']['cripta_3']; s['bichos'] = {}; mod = next(a for k in E['lugares'] if k.startswith('cripta') for a in (PMA.vila(1)['lugares'][k].get('armadilhas') or [])); s['armadilhas'] = [dict(mod, cat=7, achada=None, feita=None, onde='chão') for _ in range(n)]
        with dado(1): return f(E)
    def anda(E): L = []; MS._de_passagem(E, 'eu', desc(E), 'cripta_3', 'chão', L); return L
    pr = [[x for x in olha(n, lambda E: quieto(MS.procurar, E, 'eu'))['texto'].splitlines() if 'olagem oculta' in x] for n in (0, 1, 3)]; pa = [olha(n, anda) for n in (0, 1, 3)]
    R[f'procurar diz uma rolagem oculta, haja nada, uma ou três coisas ({[len(x) for x in pr]}), e quem passa sem ver nada não lê linha nenhuma ({[len(x) for x in pa]})'] = pr[0] == pr[1] == pr[2] and len(pr[0]) == 1 and '#' not in pr[0][0] and pa == [[], [], []]
    # ninguém se rende ao morto que anda (era sair da cripta de graça, a qualquer hora); à gente, sim
    import bichos, provas_unicas_luta as PL
    def rende(B): S = luta.nova([PL.pessoa('Eu', 'espada') | dict(controla=True)], B, quieto=True); return recusa(luta.ordem, S, 'Eu: render')
    a, b = rende(bichos.bando('esqueleto', n=2)), rende([PL.pessoa('Outro', 'espada')])
    R['a ordem de render-se: o esqueleto não faz prisioneiro, a gente faz'] = 'ninguém se rende a quem não tem vida' in (a or '') and b is None
    # a palavra que o comando não conhece recusa; a que é quase certa vale
    nao = lambda *a, **op: 'não entendi' in (recusa(sombra.palavras, 'masmorra', list(a), op) or '')
    R['a palavra torta recusa (e `escondida` vale)'] = nao('ir', 'x', 'escondda') and nao('sair', blocos='9') and nao('procurar', '-3') and nao('atacar', 'colado') and nao('esperar', '2') and sombra.palavras('masmorra', ['ir', 'x', 'Escondida'], {}) == ['ir', 'x', 'escondido'] and sombra.palavras('masmorra', ['descer', 'cripta'], {'com': 'a', 'luz': 'tocha', 'quem': 'eu'}) == ['descer', 'cripta'] and sombra.palavras('masmorra', ['luta', 'Maro: atacar', 'x'], {}) == ['luta', 'Maro: atacar', 'x']
    return _fim('SO10 OS TEXTOS', R)


def _na_cripta(E, R):
    """um ato ao acaso para quem está na descida (nome, função, argumentos), com o que presta e com o que não presta"""
    d = desc(E); sid = d['sala']; viz = MS._viz(E, sid) or [sid]; x = R.choice(viz); q = R.choice([None, None] + MS._grupo(E, 'eu', d)); n = E['gente']['eu']['nome']
    if d['fase'] == 'luta': return 'luta', MS.luta_roda, (R.choice(([], ['grupo: segurar'], ['grupo: atacar'], [f'{n}: atacar'], [f'{n}: recuar'], ['grupo: recuar', f'{n}: recuar'], [f'{n}: segurar'])),)
    its = [i for i, it in E['itens']['itens'].items() if it.get('onde') == sid and not it.get('dono')] or ['i9']
    return R.choice([('ir', MS.ir, (x,)), ('ir escondido', MS.ir, (x, True)), ('ir escondido', MS.ir, (x, True)), ('ir escondido', MS.ir, (x, True)), ('abrir guardado', MS.abrir, ('guardado', R.choice((None, 'gazua', 'grampo', 'chave', 'força')), q)),
                     ('abrir', MS.abrir, (x, R.choice((None, 'gazua', 'grampo', 'chave', 'força')), q)), ('procurar', MS.procurar, (q,)), ('pegar', MS.pegar, (R.choice(['tudo', 'prata', 'nada disso'] + its), q)), ('pegar', MS.pegar, ()),
                     ('desarmar', MS.desarmar, (R.choice((None, 1, '2', x)), q)), ('contornar', MS.contornar, (R.choice((None, x, x, 1)),)), ('contornar', MS.contornar, (x,)), ('disparar', MS.disparar, (R.choice((None, 1, x)),)), ('escutar', MS.escutar, (x,)),
                     ('esperar', MS.esperar, ()), ('recuar', MS.recuar, ()), ('voltar', MS.voltar, ()), ('atacar', MS.atacar, (R.choice((None, 'perto', 'colado', 'longe')), R.random() < .5)), ('punhado', MS.punhado, ()), ('luz', MS.luz, (R.choice(('tocha', 'nada')),))])


def _na_vila(E, R):
    """um ato ao acaso para quem está na rua: a mão na bolsa, a escolha diante da guarda, os três caminhos de quem não tem prata, e o tempo"""
    import unica
    pid = estado.eu(E); aqui = [k for k, p in E['gente'].items() if p.get('lugar') == E['gente'][pid].get('lugar') and k != pid] or ['x']
    return R.choice([('furtar', sombra.furta, (R.choice(aqui),))] * 4 + [('furtar', sombra.furta, ()), ('furtar ver', sombra.furta, (R.choice(aqui), True)), ('furtar torto', sombra.furta, ('ninguém daqui',)), ('multa', sombra.multa, ()), ('cepo', sombra.cepo, ()),
                     ('recado', sombra.recado, ()), ('olheiro', sombra.olheiro, ()), ('achado', sombra.achado, ()), ('devolve', sombra.devolve, ()), ('solta', sombra.solta, (R.choice(('', 'correu pela feira')),)), ('esperar', ato.esperar, (1,)), ('casaco', unica.usa, ('casaco_vazio',))])


def _macaco(E, pid, sorteia, R, passos, C, ruins, para):
    """`passos` atos ao acaso; o que quebra, o que recusa calado, a prata que não fecha e o save que não fica inteiro vão para `ruins`"""
    hist = []
    for _ in range(passos):
        if para(E): return
        nome, f, a = sorteia(E, R); hist = hist[-3:] + [f"{nome} {' '.join(str(x) for x in a)}".strip()]; p0 = prata(E); k = {'larga': 'prata'} if nome == 'casaco' else {}
        try: quieto(f, E, pid, *a, **k); C['fez'] += 1
        except SystemExit as x:
            C['recusou'] += 1
            if len(str(x)) < 12: ruins.append(f'recusa sem frase em {hist}')
        except Exception as x: ruins.append(f'{type(x).__name__}: {x} em {hist}'); return
        if estado.valida(E): ruins.append(f'{estado.valida(E)[0]} em {hist}')
        if prata(E) != p0: ruins.append(f'a prata foi de {p0} a {prata(E)} em {hist}')
        try: quieto(sombra.mesa, E); quieto(sombra.so_mestre, E); quieto(gente.mesa, E); quieto(MS.ver, E, pid)
        except SystemExit: pass
        except Exception as x: ruins.append(f'a mesa quebrou: {type(x).__name__}: {x} depois de {hist}'); return


def so11(n):
    R = {}; A = dict(fez=0, recusou=0); B = dict(fez=0, recusou=0); r1, r2 = [], []; k = max(6, n // 6)
    with PMA.pasta():
        for s in range(k):                                  # a cripta: dois de cada três com a mão de um mestre da manha, sozinho; o outro, com o grupo
            G = random.Random(4000 + s); E = PMA.vila(1 + s); p = E['gente']['eu']; com = ['tome', 'rute'] if s % 3 == 2 else []
            if not com: p['atributos']['Agilidade'] = 90; p['maestria']['manha'] = 6
            quieto(MS.descer, E, 'eu', 'cripta', com=com, ordem=com + ['eu'], luz='nada' if s % 5 == 4 else 'tocha', quem_luz=None if s % 5 == 4 else 'eu')
            _macaco(E, 'eu', _na_cripta, G, 45, A, r1, lambda E: E['gente']['eu']['estado'] != 'vivo' or not desc(E))
    with mundo_parado():
        for s in range(k):                                  # a vila: a mão certa, a mão ruim, com prata e sem prata
            G = random.Random(5000 + s); E, pid = mundo(('capital', 'cidade')[s % 2], *((90, 6), (60, 2))[s % 3 == 0], moedas=(0, 10, 300)[s % 3])
            def acorda(E, pid=pid): descansa(E, pid) if E['gente'][pid]['estado'] == 'vivo' else None; return E['gente'][pid]['estado'] != 'vivo'
            _macaco(E, pid, _na_vila, G, 30, B, r2, acorda)
    R[f'na cripta, {A["fez"]} atos e {A["recusou"]} recusas com frase, e nada quebra'] = not r1 and A['fez'] > 4 * k
    R[f'na vila, {B["fez"]} atos e {B["recusou"]} recusas com frase, e nada quebra'] = not r2 and B['fez'] > 4 * k
    # quem vagueia e o ninho cheio (o macaco achou: a capela ficava com mais ratazana do que cabe, e o save saía quebrado)
    def chega(ha, esp, q, barulho=False):
        E = PMA.vila(1); E['lugares']['cripta_2'].update(bichos={}, armadilhas=[]); E['lugares']['cripta_4'].update(armadilhas=[]); E['lugares']['cripta_4']['bichos']['ratazana'] = ha; E['lugares']['cripta']['vagantes'] = {esp: q}
        quieto(MS.descer, E, 'eu', 'cripta', com=(), ordem=['eu'], luz='tocha', quem_luz='eu'); d = json.loads(json.dumps(desc(E))); d.update(sala='cripta_4', anterior='cripta_2', caminho=['cripta_1', 'cripta_2', 'cripta_4']); MS._marca(E, 'eu', d, 'a prova o põe na capela')
        if barulho: E['lugares']['cripta_2']['bichos'] = {esp: q}; r = quieto(MS._vem, E, 'eu', []); return bool(r), E['lugares']['cripta_4']['bichos'].get(esp, 0), E['lugares']['cripta_2']['bichos'].get(esp, 0), estado.valida(E)
        real = MS.rola_vaga; MS.rola_vaga = lambda *a, **k: (esp, q)
        try: r = quieto(MS._vaga, E, 'eu', [])
        finally: MS.rola_vaga = real
        return bool(r), E['lugares']['cripta_4']['bichos'].get(esp, 0), E['lugares']['cripta']['vagantes'].get(esp, 0), estado.valida(E)
    with PMA.pasta(): R['quem vagueia entra no ninho até onde cabe, o resto segue vagueando, e o save fica inteiro'] = (chega(4, 'ratazana', 3), chega(2, 'ratazana', 3), chega(4, 'esqueleto', 2)) == ((False, 4, 3, []), (True, 4, 1, []), (True, 2, 0, []))
    with PMA.pasta(): R['quem o barulho chama também: vêm os que cabem no ninho, e o resto fica na sala dele'] = (chega(0, 'ratazana', 6, True), chega(0, 'esqueleto', 6, True)) == ((True, 4, 2, []), (True, 6, 0, []))
    # a sala no lugar do número da armadilha (o macaco achou: quebrava)
    E = PMA.vila(1); E['lugares']['cripta_2'].update(bichos={}); fala = []
    with PMA.pasta(), dado(19):
        quieto(MS.descer, E, 'eu', 'cripta', com=(), ordem=['eu'], luz='tocha', quem_luz='eu')
        for x in E['lugares']['cripta_2'].get('armadilhas') or []: x['estado'] = 'achada'
        quieto(MS.ir, E, 'eu', 'cripta_2'); fala = [recusa(f, E, 'eu', 'cripta_3') or '' for f in (MS.contornar, MS.desarmar, MS.disparar)] if desc(E)['fase'] == 'armadilha' else []
    R['diante da armadilha, o nome da sala não é o número: recusa com a frase'] = len(fala) == 3 and all('Primeiro a armadilha' in x and 'Nada mudou' in x for x in fala)
    # duas armadilhas achadas: resolvida uma, a tela não oferece o `pegar` que a outra ainda recusa; e quem não leva tocha ouve quem a leva
    E = PMA.vila(1); l = E['lugares']['cripta_2']; l.update(bichos={}, estoque=dict(prata=5)); l['armadilhas'] = [dict(l['armadilhas'][0]), dict(l['armadilhas'][0])]
    with PMA.pasta(), dado(19):
        q = recusa(MS.descer, E, 'eu', 'cripta', com=['tome'], luz='tocha', quem_luz='tome') or ''; quieto(MS.descer, E, 'eu', 'cripta', com=(), ordem=['eu'], luz='tocha', quem_luz='eu'); quieto(MS.ir, E, 'eu', 'cripta_2')
        t1 = quieto(MS.disparar, E, 'eu', 1)['texto']; f1 = desc(E)['fase']; nao = recusa(MS.pegar, E, 'eu') or ''; t2 = quieto(MS.disparar, E, 'eu', 1)['texto']
    R['com uma armadilha ainda à frente, a tela diz que o grupo segue parado e não oferece o `pegar`; resolvida, oferece'] = f1 == 'armadilha' and 'masmorra.py pegar' not in t1 and 'À vista: 5 de prata' in t1 and 'segue PARADO' in t1 and 'armadilha' in nao and '`masmorra.py pegar`' in t2 and 'PARADO' not in t2
    R['quem não leva a tocha ouve quem a leva, com a palavra que o comando aceita'] = 'Tomé não leva tocha' in q and '`quem_luz=eu`' in q
    return _fim('SO11 O MACACO', R, ' · '.join((r1 + r2)[:3]))


def provas(n=120, so=()):
    out = []
    for f in [x for k, x in sorted(globals().items(), key=lambda y: int(re.sub(r'\D', '', y[0]) or 0)) if re.fullmatch(r'so\d+', k) and (not so or k in so)]:
        try: out.append(f(n))
        except (Exception, SystemExit) as x:
            import traceback; out.append((f'{f.__name__}: a prova quebrou', f'{type(x).__name__}: {x} · ' + ' | '.join(traceback.format_exc().splitlines()[-6:-1]).strip(), False))
    return out


if __name__ == '__main__':
    a = sys.argv[1:]; res = provas(next((int(x) for x in a if x.isdigit()), 120), [y for x in a if not x.isdigit() for y in x.lower().removeprefix('so=').split(',')])      # (`provas_sombra.py 120 so3 so5`: só essas)
    for nome, deu, passa in res: print(f"  {'passa' if passa else 'FALHA'}  {nome}: {deu}", flush=True)
    print(f'\n{sum(p for _, _, p in res)} de {len(res)} provas passam.'); sys.exit(0 if all(p for _, _, p in res) else 1)
