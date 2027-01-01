#!/usr/bin/env python3
"""provas_ceu.py — MOTOR 10: AS PROVAS DO CÉU DO DIA E DA MAGIA DE IMPROVISO (a equipe do Dia 310, frente CÉU).

CE1 O PLANO: três anos em cada terra: o mesmo mundo tem sempre o mesmo céu, a neblina só abre o dia, o calor só no tempo quente, a lama é o que a chuva deixou, e as terras não têm o mesmo céu.
CE2 A PROMESSA: o que a primeira linha promete é o que acontece, na conta e no relógio andado de verdade.
CE3 ONDE VALE: a céu aberto; não na masmorra, na gruta, nem com "teto"; o tempo escrito à mão manda; a luta da caça e a da estrada têm o céu do bloco em que o bicho apareceu; sem o marco, nada.
    E a MESA diz a luta que vai abrir (com o bicho à frente, e com um improviso de pé); a luta de ensaio de quem mede uma chance tem o mesmo céu.
CE4 QUEM NÃO SENTE: a luta de céu limpo e a de um mundo sem o céu são iguais, golpe por golpe.
CE5 O FREIO NA LUTA: a neblina abre depois da 2ª rodada, e nela se atira até 6 casas; a lama de perto pega da 2ª em diante; a névoa do feitiço não abre com a do céu, e nela só se atira até 3; a rajada leva a neblina.
CE6 O CÉU DE CADA TRADIÇÃO: 1 de Mana a menos, dos dois lados, nunca abaixo de 1; e o raio não perde a mira na chuva.
CE7 A MESA: os números da linha são os do motor; quem não sente não lê; e o "esperar" que ela manda muda o céu.
CE8 O FREIO DE 15 PONTOS (N lutas por casa, as mesmas sementes): nenhum céu tira mais do que isso de quem nasce, sozinho nem em par.
CE9 A ENTRADA: só o marco; a prata é a mesma, o estado é inteiro, a segunda vez recusa.
IM1 A CHANCE ESCRITA É A DO DADO (10 × N lances por casa, 4 desvios): a de dar certo e a do retrochoque; e a tabela da página é a da conta.
IM2 QUEM MEXE EM QUÊ: as quatro coisas de cada tradição, o truque só no miúdo, e quem não sabe nada lê o caminho.
IM3 AS RECUSAS vêm todas antes do dado, e nada se gasta.
IM4 O GANHO VALE UMA VEZ, em cada lugar onde entra (o teste, o pedido, o ladino, a fuga), no teto de +8, por dois blocos; e o retrochoque também.
IM5 UM ANO DE ROBÔ com três improvisos por dia: a prata e a matéria do mundo são as do robô que não faz nenhum (com N abaixo de 300, um mês).
IM6 A PRÓXIMA LUTA: a neblina, a lama, a luz e o céu limpo do grande começam a luta, uma vez.
IM7 A MESA E A PERGUNTA: a linha de quem sabe, a verdade só do Mestre, e a opção "(magia)" escolhida, que rola a chance que foi à mesa.
Uso: python3 provas_ceu.py [N]      (N: as lutas de cada casa da CE8; sem ele, 200)
"""
import contextlib, copy, io, json, os, re, shutil, subprocess, sys, tempfile
_PASTA = tempfile.mkdtemp(prefix='m10_ceu_'); os.environ['MOTOR10_MUNDO'] = _PASTA
import tabelas as T, tabelas_mundo as M, tabelas_ceu as K, tabelas_improviso as X, tabelas_habilidades as H
import estado, ceu, improviso, ato, luta, magia, mercado, oficio, teste, manha, fala, masmorra, caca, viagem
import provas_build as PB


def quieto(f, *a, **k):
    with contextlib.redirect_stdout(io.StringIO()): return f(*a, **k)
def recusa(f, *a, **k):
    try: quieto(f, *a, **k)
    except SystemExit as e: return str(e) or 'recusado'
    return None
def _fim(nome, R, mais=''): mau = [k for k, v in R.items() if not v]; return (nome, f"{len(R)} conferidas" + (': ERRADO: ' + ' · '.join(mau[:6]) if mau else '') + (f' · {mais}' if mais else ''), not mau)


_M = {}
def mundo(molde='torre', bd='a', feiticos=()):
    """um mundo novo, com o personagem do berço dito, de corpo inteiro e sem o dom escondido (a chance que a mesa lê é a do dado)"""
    import gera, cria
    if None not in _M: _M[None] = quieto(gera.mundo, 1)[0]
    if (molde, bd) not in _M:
        E = copy.deepcopy(_M[None]); i = next(i for i, b in enumerate(cria.bercos(E)) if b['molde'] == molde); quieto(cria.nasce, E, 'humano', i, 'fio', 'Prova', build=bd); p = E['gente'][estado.eu(E)]
        p['dom'] = {}; E['turno']['notas'] = []; E['turno']['dados'] = []; _M[molde, bd] = E
    E = copy.deepcopy(_M[molde, bd]); pid = estado.eu(E); p = E['gente'][pid]
    if feiticos: p['feiticos'] = list(dict.fromkeys((p.get('feiticos') or []) + list(feiticos)))
    E['relogio']['bloco'] = 2; descansa(E, pid); return E, pid
def eu(E): return E['gente'][estado.eu(E)]                  # (a pessoa que um evento mexe é outra depois dele: lê-se sempre de novo)
def descansa(E, pid): p = E['gente'][pid]; p['corpo'] = dict(fome=0, sono=0, cansaco=0); p['pv'] = estado.pv_max(p); p['mana'] = estado.mana_max(p)
def marca(E, pid, **k):
    m = E['gente'][pid].setdefault('marca', {})
    for a, v in k.items():
        if v is None: m.pop(a, None)
        else: m[a] = v
def ganho(E, pid, para, soma=6, coisa='ar'): marca(E, pid, improviso=dict(t=estado.agora(E), para=para, soma=soma, coisa=coisa, frase='o ar leva o som', de=pid))
def retrato(E): return json.dumps({k: E[k] for k in estado.ARQS if k in E}, sort_keys=True, ensure_ascii=False)


@contextlib.contextmanager
def ceu_de(f):
    """o céu que a prova quer, em toda terra: um nome, ou uma função do bloco"""
    g = ceu._em; ceu._em = (lambda E, z, t: f(t)) if callable(f) else (lambda E, z, t: f)
    try: yield
    finally: ceu._em = g


GUARDA = dict(nome='Guarda', nivel=5, veste=dict(arma=['espada', 'Comum'], armadura=['couro', 'Comum']))
def abre(E, pid, ini='longe', B=None, **mais):
    """uma luta de verdade (o ato.luta_nova) contra o guarda: devolve (o S gravado, o quadro)"""
    E['turno']['lutas'] = []; cen = os.path.join(_PASTA, 'cen.json')
    with open(cen, 'w', encoding='utf-8') as f: json.dump(dict(dict(A=[{'id': pid}], B=B or [GUARDA], inicio=ini), **mais), f, ensure_ascii=False)
    txt = quieto(ato.luta_nova, E, cen, 'prova.json'); return json.load(open(os.path.join(_PASTA, 'lutas', 'prova.json'), encoding='utf-8')), txt


# ---------- O CÉU ----------
def ce1():
    E, pid = mundo(); R = {}; zs = ceu.terras(E); n = 3 * M.ANO * M.BLOCOS_DIA; L = {z: [ceu._em(E, z, t) for t in range(n)] for z in zs}; bl = lambda t: t % M.BLOCOS_DIA; est = lambda t: M.ESTACOES[(t // M.BLOCOS_DIA % M.ANO) // M.ESTACAO]
    F = copy.deepcopy(E); F['relogio'].update(dia=77, bloco=5); R['o mesmo céu, visto de outro dia'] = all(ceu._em(F, z, t) == L[z][t] for z in zs for t in range(0, n, 41))
    F['relogio']['semente'] = E['relogio']['semente'] + 1; R['outra semente, outro céu'] = sum(ceu._em(F, zs[0], t) != L[zs[0]][t] for t in range(0, n, 11)) > n / 11 / 5
    R['a neblina só cai na alvorada e na manhã'] = all(bl(t) in (1, 2) for z in zs for t in range(n) if L[z][t] == 'neblina')
    R['o calor só com sol, na primavera e no verão'] = all(bl(t) in (2, 3, 4) and est(t) in ('primavera', 'verão') for z in zs for t in range(n) if L[z][t] == 'calor')
    R['a lama vem da chuva, e a chuva deixa lama'] = all('chuva' in L[z][max(0, t - K.LAMA):t] for z in zs for t in range(n) if L[z][t] == 'lama') and all(L[z][t + 1] != 'limpo' for z in zs for t in range(n - 1) if L[z][t] == 'chuva')
    tot = {q: 100 * sum(L[z].count(q) for z in zs) / n / len(zs) for q in K.ESTADOS}; R['o limpo é de 55% a 70% dos blocos'] = 55 <= tot['limpo'] <= 70; R['nenhum outro passa de 20% nem some'] = all(1 <= tot[q] <= 20 for q in K.ESTADOS if q != 'limpo')
    dif = min(sum(a != b for a, b in zip(L[x], L[y])) / n for x in zs for y in zs if x < y); R['três terras, três céus'] = len(zs) == 3 and dif > .25; R['todo lugar tem uma terra'] = all(ceu.terra(E, k) in zs for k in E['lugares'])
    return _fim('CE1 O PLANO', R, ', '.join(f"{q} {v:.1f}%".replace('.', ',') for q, v in tot.items()) + f"; duas terras diferem em {100 * dif:.0f}% dos blocos")


def ce2():
    E, pid = mundo(); R = {}; lid = estado.onde(E, pid); z = ceu.terra(E, lid, pid); mau = []; n = 0; diz = set()
    for t in range(0, 90 * M.BLOCOS_DIA):
        q = ceu._em(E, z, t); m = ceu.muda(E, lid, t, pid); txt = ceu.curto(E, pid, t); n += 1; diz.add(q)
        if m:
            k, x = m; ok = all(ceu._em(E, z, t + j) == q for j in range(k)) and ceu._em(E, z, t + k) == x and K.QUANDO[(t + k) % 6] in txt and (f' {K.VEM[x]} ' in txt if x in K.VEM else 'e deixa lama' in txt if x == 'lama' else f' {K.PARA[q]} ' in txt) and (' amanhã ' in txt) == (k >= K.AMANHA and (t % 6 + k) // 6 == 1)      # (o jogador de magia) às 12h, "para à tarde" era a tarde de amanhã
        else: ok = all(ceu._em(E, z, t + j) == q for j in range(1, K.OLHA + 1)) and (txt.endswith(K.DIZ[q]) if q == 'limpo' else 'sem mudar até amanhã' in txt)
        if not ok or not txt.startswith(f' · céu: {K.DIZ[q]}'): mau.append((t, q, m, txt))
    R[f'em {n} blocos a linha diz o que vem ({mau[:1]})'] = not mau; R['e houve de tudo'] = len(diz) >= 5; feito = 0
    for _ in range(6):                                      # e com o relógio andando de verdade
        m = ceu.muda(E, lid, pid=pid); k, x = m or (2, ceu.nome(E, lid, pid=pid)); descansa(E, pid); quieto(ato.esperar, E, pid, k); feito += ceu.nome(E, lid, pid=pid) == x
    R[f'esperou seis vezes o que a linha disse, e veio ({feito} de 6)'] = feito == 6; R['o estado inteiro'] = not estado.valida(E); return _fim('CE2 A PROMESSA', R)


def ce3():
    E, pid = mundo(); R = {}; ls = E['lugares']; p = E['gente'][pid]; por = lambda t: next((k for k, l in ls.items() if l.get('tipo') == t), None); gruta = next((k for k, l in ls.items() if l.get('habitat') == 'caverna'), None)
    with ceu_de('chuva'):
        R['chove na praça, no ermo e na estrada'] = all(ceu.nome(E, x) == 'chuva' for x in (p['lugar'], next(k for k, l in ls.items() if l.get('tipo') == 'ermo' and l.get('habitat') != 'caverna'), por('estrada')))
        R['não chove na sala, na masmorra nem na gruta'] = all(ceu.nome(E, x) == '' for x in (por('sala'), por('masmorra'), gruta) if x) and bool(por('sala'))
        S, _ = abre(E, pid); R['a luta da praça tem a chuva'] = S['tempo'] == ['chuva'] and S['ceu']['q'] == 'chuva'
        S, _ = abre(E, pid, teto=True); R['debaixo de teto, não'] = S['tempo'] == [] and not S['ceu']['q']
        S, _ = abre(E, pid, masmorra=por('masmorra')); R['na masmorra, não'] = S['tempo'] == []
        S, _ = abre(E, pid, tempo=['vento']); R['o tempo escrito à mão manda'] = S['tempo'] == ['vento']
        S, _ = abre(E, pid, tempo=['limpo']); R['e o "limpo" à mão tira a chuva'] = S['tempo'] == []
        S, _ = abre(E, pid, tempo=['neblina']); R['a neblina à mão vale a luta inteira'] = S['tempo'] == ['neblina'] and 'ate' not in S['ceu']
        E['relogio']['bloco'] = 5; S, _ = abre(E, pid); R['de noite, o escuro e a chuva'] = sorted(S['tempo']) == ['chuva', 'escuro']; E['relogio']['bloco'] = 2
        F = copy.deepcopy(E); F['mundo']['oculto'].pop(ceu.MARCO); S, _ = abre(F, pid); R['sem o marco, nada: nem na luta, nem na MESA'] = S['tempo'] == [] and not S.get('ceu') and ceu.no_alto(F) == '' and ceu.curto(F) == '' and ceu.so_mestre(F) == [] and 'falta a entrada' in ceu.ver(F)
        R['e o improviso recusa sem o marco, e cala na MESA'] = 'falta a entrada' in (recusa(improviso.comando, F, pid, [], {}) or '') and improviso.voce(F) == []
    ag = estado.agora(E)
    with ceu_de(lambda t: 'vento' if t == ag - 1 else 'limpo'):      # ventava quando o bicho apareceu; o relógio já andou
        R['agora, limpo'] = ceu.nome(E, p['lugar']) == 'limpo'
        for nm, m in (('caca', dict(fase='encontro')), ('viagem', dict(fase='encontro', estrada=por('estrada'), feitos=1, longe=2, sai=p['lugar'], para=p['lugar']))):
            marca(E, pid, **{nm: m}); tempo = []; c = ceu.na_luta(E, dict(A=[{'id': pid}], B=[], inicio='longe'), tempo); R[f'no encontro ({nm}), o céu do bloco em que apareceu'] = tempo == ['vento'] and c['q'] == 'vento' and 'O céu da luta: vento forte' in ceu.no_encontro(E, pid); marca(E, pid, **{nm: None})
    # (a conferência) com o bicho à frente, a MESA inteira fala da luta que vai abrir: a primeira linha, a linha dele, a tela do encontro e a última linha de cada comando
    enc = dict(caca=dict(fase='encontro', ermo=p['lugar'], casa=p['lugar'])); E['turno']['lutas'] = []
    for antes, agora, diz in (('vento', 'limpo', 'na luta deste encontro: vento forte'), ('limpo', 'vento', 'na luta deste encontro: limpo'), ('neblina', 'chuva', 'na luta deste encontro: neblina')):
        with ceu_de(lambda t: antes if t == ag - 1 else agora):
            marca(E, pid, **enc); x = ceu.no_alto(E); tempo = []; c = ceu.na_luta(E, dict(A=[{'id': pid}], B=[], inicio='longe'), tempo); so = '\n'.join(x.split('\n')[1:])
            R[f'{antes} no encontro e {agora} depois: a MESA diz o da luta'] = c['q'] == antes and diz in x and diz in ato.ultima_linha(E, pid) and K.DIZ[antes] in ceu.no_encontro(E, pid) and ((T.TEMPO.get(antes) or {}).get('tiro', 0) == 0) == (so == '') and 'agora' not in so and 'esperar' not in so; marca(E, pid, caca=None)
    # (a conferência) com um improviso grande de pé, a MESA diz a luta que vai abrir, e não o céu que ele tirou dela; com a luta já aberta, cala: o quadro dela tem o tempo dela
    arq, a = mundo('caça'); eu(arq)['marca'] = {}; troca = {}
    for q in ('limpo', 'neblina', 'lama', 'luz', None):
        for bl in (2, 5):
            for perto in (False, True):
                F = copy.deepcopy(arq); F['relogio']['bloco'] = bl; F['turno']['lutas'] = []; ag = estado.agora(F)
                with ceu_de(lambda t: 'chuva' if t == ag - perto else 'vento'):
                    if perto: marca(F, a, caca=dict(fase='encontro', ermo=F['gente'][a]['lugar'], casa=F['gente'][a]['lugar']))
                    if q: ganho(F, a, q, 0)
                    x = ceu.linha(F, a); y = ceu.no_encontro(F, a); z = ceu.curto(F, a); S, _ = abre(F, a, 'longe', **(dict(luz=(bl - 1) not in M.ESCUROS) if perto else {})); vale_ = next((v for v in S['tempo'] if v != 'escuro'), 'limpo')
                    diz = {'chuva': '−4 no tiro.', 'neblina': '−4 no tiro nas 2', 'lama': '1 casa por ação', 'limpo': None}[vale_]
                    troca[q, bl, perto] = (diz in x if diz else x == '') and ('além do escuro' in x) == ('escuro' in S['tempo'] and bool(diz)) and ('improvisou' in x) == (q in ('neblina', 'lama')) and ('esperar' in x) <= (q in (None, 'luz') and not perto) \
                        and (not perto or f'{K.DIZ[vale_]}' in y and f'na luta deste encontro: {K.DIZ[vale_]}' in z) and (perto or 'na luta deste' not in z) and ceu.linha(F, a) == ''
    R[f'com o improviso de pé, a MESA diz a luta que abre: {len(troca)} casos'] = all(troca.values()) and len(troca) == 20
    # (a conferência) a luta de ensaio de quem diz uma chance medida (o duelo, a volta do desafeto) tem o céu da luta de verdade, e não gasta o improviso
    igual = {}; arq, a = mundo('bruxa'); eu(arq)['marca'] = {}
    for q in ('limpo', 'neblina', 'lama', 'luz', None):
        for bl in (1, 5):
            for ini in ('perto', 'longe'):
                for hoje in ('chuva', 'neblina', 'lama', 'limpo'):
                    F = copy.deepcopy(arq); F['relogio']['bloco'] = bl; F['turno']['lutas'] = []
                    if q: ganho(F, a, q, 0)
                    with ceu_de(hoje):
                        antes = retrato(F); X_ = luta.nova([estado.lutador(F, a)], [dict(PB.da_build('guarda', 0), nome='G', id='g')], ini, tempo=['escuro'] if bl == 5 else [], quieto=True); ceu.no_ensaio(F, X_, a, ini == 'longe'); so = retrato(F) == antes
                        S, _ = abre(F, a, ini); tira = lambda c: {k: v for k, v in c.items() if k != 'fez'}; igual[q, bl, ini, hoje] = so and sorted(X_['tempo']) == sorted(S['tempo']) and tira(X_['ceu']) == tira(S['ceu']) and X_['L'][0].get('ceu_mana') == S['L'][0].get('ceu_mana')
    R[f'a luta de ensaio tem o céu da luta de verdade, em {len(igual)} casos ({[k for k, v in igual.items() if not v][:2]})'] = all(igual.values()) and len(igual) == 80
    return _fim('CE3 ONDE VALE', R)


def ce4():
    R = {}; iguais = 0; n = 0
    for molde in ('caça', 'torre', 'forja'):
        E, pid = mundo(molde); F = copy.deepcopy(E); F['mundo']['oculto'].pop(ceu.MARCO)
        with ceu_de('limpo'):
            for ini in ('longe', 'perto'):
                a, _ = abre(E, pid, ini); b, _ = abre(F, pid, ini); R[f'{molde}: o céu limpo só escreve que está limpo'] = a.pop('ceu') == dict(q='limpo', trad=None) and a == b
                for sem in range(6):
                    fim = []
                    for S in (copy.deepcopy(a), copy.deepcopy(b)): luta.semente(100 + sem); luta.corre(S); fim.append(json.dumps(S, sort_keys=True, ensure_ascii=False))
                    n += 1; iguais += fim[0] == fim[1]
    R[f'{iguais} de {n} lutas iguais, golpe por golpe'] = iguais == n; return _fim('CE4 QUEM NÃO SENTE', R)


def _rodadas(q, ini, antes=None, faz=None, rodadas=5):
    """{rodada: o tempo dela}: uma luta de dois que não morrem, com o céu `q`"""
    forte = lambda nm, m: dict(PB.da_build(m, 0), nome=nm, id=nm.lower()); a, b = forte('A', 'guarda'), forte('B', 'guarda')
    for f in (a, b): f['pv'] = f['pv_max'] = 99999
    tempo = []; c = ceu.registro(q, 2, ini == 'longe', tempo); S = luta.nova([a], [b], ini, tempo=tempo, quieto=True); ceu.abre(S, c); reg = {}; de = luta._abre_rodada
    if antes: antes(S)
    def olha(S):
        reg.setdefault(S['r'] + 1, list(S['tempo']))
        if faz: faz(S)
        if S['r'] >= rodadas: S['fim'] = 'A'
        return de(S)
    luta._abre_rodada = olha
    try: luta.semente(3); luta.corre(S)
    finally: luta._abre_rodada = de
    return reg, S


def ce5():
    R = {}; tem = lambda reg, q: [r for r in range(1, 6) if q in reg.get(r, [])]
    r, S = _rodadas('neblina', 'longe'); R['a neblina: rodadas 1 e 2'] = tem(r, 'neblina') == [1, 2]; R['o quadro de abertura diz o prazo'] = any('cobre só as 2 primeiras rodadas (e nelas a flecha não acha ninguém a mais de 6 casas)' in x for x in S['avisos'])
    r, S = _rodadas('lama', 'longe'); R['a lama, de longe: a luta toda'] = tem(r, 'lama') == [1, 2, 3, 4, 5]
    r, S = _rodadas('lama', 'perto'); R['a lama, de perto: da 2ª em diante'] = tem(r, 'lama') == [2, 3, 4, 5]; R['e o quadro o diz'] = any('lama da 2ª' in x for x in S['avisos'])
    for q in ('chuva', 'vento', 'calor'): r, S = _rodadas(q, 'perto'); R[f'{q}: a luta toda'] = tem(r, q) == [1, 2, 3, 4, 5]
    sustenta = lambda S: S.setdefault('campo', {}).update({'a|névoa': dict(poe='neblina', pos=True, ate=99, de='a')})
    S = dict(ceu=dict(q='neblina', ate=2), tempo=['neblina'], r=2, campo={}, L=[], log=[], quieto=True); sustenta(S); ceu.fecha_rodada(S); R['a névoa do feitiço fica quando a do céu abre'] = 'neblina' in S['tempo'] and S['campo']['a|névoa']['pos'] is True
    S = dict(ceu=dict(q='neblina', ate=2), tempo=['neblina'], r=1, campo={}, L=[], log=[], quieto=True); ceu.rajada(S); R['a rajada leva a neblina do céu'] = S['tempo'] == [] and 'ate' not in S['ceu']
    # (a conferência) a do céu é mais rala: a flecha acha alguém até 6 casas; a do feitiço e a que o Mestre escreveu à mão, até 3
    def ate_onde(ceu_, campo=None):
        S = luta.nova([dict(PB.da_build('caça', 0), nome='A', id='a')], [dict(PB.da_build('guarda', 0), nome='B', id='b')], 'longe', tempo=['neblina'], quieto=True); S['ceu'] = ceu_; S['campo'] = campo or {}; a, b = S['L'][:2]; w = dict(luta.arma_de(S, a)); fica = []
        for d in range(2, 9): b['x'] = a['x'] + d * luta.frente(a); fica += [d] if luta.alvos(S, a, w) else []
        return max(fica, default=0)
    c = ceu.registro('neblina', 1, True, []); perto = T.TEMPO['neblina']['sem_tiro_longe']; R['na neblina do céu se atira até 6 casas; na do feitiço e na escrita à mão, até 3'] = (ate_onde(c), ate_onde(c, {'a|névoa': dict(poe='neblina', pos=True, ate=99, de='a')}), ate_onde(dict(q='neblina', trad='pacto'))) == (K.FREIO['neblina']['casas'], perto, perto) == (6, 3, 3)
    return _fim('CE5 O FREIO NA LUTA', R)


def ce6():
    R = {}; E, pid = mundo('forja')                         # (o ferreiro: nenhuma única da classe dele mexe na Mana)
    for q, bl, tr, f, g in (('chuva', 2, 'verde', 'raízes', 'seta'), ('neblina', 1, 'pacto', 'sangria', 'raízes'), ('vento', 3, 'arcano', 'prender', 'sangria'), ('calor', 3, 'fé', 'castigo', 'prender'), ('limpo', 1, 'fé', 'castigo', 'raízes')):
        p = E['gente'][pid]; p['feiticos'] = [f, g, 'luz']; E['relogio']['bloco'] = bl
        with ceu_de(q): S, txt = abre(E, pid, B=[dict(GUARDA, feiticos=[f])])
        a, b = (next(x for x in S['L'] if x['lado'] == s) for s in 'AB'); menos = T.FEITICOS[f]['mana'] - 1; R[f'{q}: {f} custa {menos}, dos dois lados'] = magia.custo(a, f) == menos == magia.custo(b, f); R[f'{q}: {g} e a luz custam o de sempre'] = magia.custo(a, g) == T.FEITICOS[g]['mana'] and magia.custo(a, 'luz') == 1
        R[f'{q}: o quadro o diz'] = 'custam 1 de Mana a menos' in ' '.join(S['avisos'])
    p['feiticos'] = ['luz']; E['relogio']['bloco'] = 2
    with ceu_de('chuva'): S, _ = abre(E, pid, B=[dict(GUARDA, feiticos=['raízes'])])
    R['o feitiço que só o outro lado tem não vai à mesa'] = not any('Mana a menos' in x for x in S['avisos']) and next(x for x in S['L'] if x['lado'] == 'B').get('ceu_mana') == 'verde'
    import tabelas_magia as TM; a, b = S['L'][0], S['L'][1]; pena = T.TEMPO['chuva']['tiro']; tot = lambda f: magia.mira(S, a, b, False) + ceu.nao_perde(S, TM.FEITICOS[f])
    R['na chuva, a seta perde a mira e o raio não'] = tot('seta') == pena and tot('raio') == 0
    com = magia.chance_lance(S, a, 'raio', b); q_ = S['tempo'], S['ceu']; S['tempo'], S['ceu'] = [], None; seco = magia.chance_lance(S, a, 'raio', b); S['tempo'], S['ceu'] = q_
    R['a chance que a mesa diz do raio é a mesma na chuva e no seco (a junção)'] = com == seco > 0
    R['o feitiço de mira `limpa` não ganha a mira duas vezes, nem entra na linha da mesa'] = ceu.nao_perde(S, dict(TM.FEITICOS['raio'], limpa=True)) == 0
    E, pid = mundo('torre'); eu(E)['feiticos'] = ['seta']; x = ceu.para_ele(E, pid, 'chuva', 2); sp = TM.FEITICOS['seta']
    try: sp['limpa'] = True; y = ceu.para_ele(E, pid, 'chuva', 2)
    finally: sp.pop('limpa')
    R['o feitiço de mira `limpa` não ganha a mira duas vezes, nem entra na linha da mesa'] &= any('feitiço mirado' in t for t in x) and not any('feitiço mirado' in t for t in y)
    return _fim('CE6 O CÉU DE CADA TRADIÇÃO', R)


def ce7():
    R = {}; n = lambda q, k='tiro': f"−{abs(T.TEMPO[q][k])}"
    for molde, sente in (('caça', dict(chuva=n('chuva') + ' no tiro', vento=n('vento') + ' no tiro', neblina=f"{n('neblina')} no tiro nas {K.FREIO['neblina']['ate']} primeiras rodadas, e nelas a flecha não acha ninguém a mais de {K.FREIO['neblina']['casas']} casas", lama='quem anda leva 1 casa')),
                         ('torre', dict(chuva=n('chuva') + ' no feitiço mirado', vento=n('vento') + ' no feitiço mirado', neblina=n('neblina') + ' no feitiço mirado nas 2')), ('forja', {})):
        E, pid = mundo(molde, 'a' if molde != 'forja' else 'a'); eu(E)['habilidades'] = {k: v for k, v in (eu(E).get('habilidades') or {}).items() if k not in H.ARTES}      # (a junção) o berço pode nascer com uma Arte que voa: a linha dela tem a prova própria, abaixo
        forra = [k for k, it in E['itens']['itens'].items() if it.get('dono') == pid and it.get('uso') and it.get('tipo') == 'armadura']
        for q in K.ESTADOS:
            with ceu_de(q): x = ceu.no_alto(E)
            um, _, dois = x.partition('\n'); R[f'{molde}, {q}: a primeira linha'] = um.startswith(f' · céu: {K.DIZ[q]}') and len(um) < 90
            if q == 'calor': R[f'{molde}, calor: só se veste metal'] = ('armadura de metal cansa' in dois) == any(E['itens']['itens'][k].get('material') != 'couro' for k in forra)
            elif q in sente: R[f'{molde}, {q}: o que muda ({dois[:60]})'] = all(y in dois for y in ([sente[q]] if isinstance(sente[q], str) else sente[q])) and len(dois) < 330
            elif molde == 'forja' or q == 'limpo': R[f'{molde}, {q}: não sente, não lê'] = dois == ''
    E, pid = mundo('caça'); eu(E)['vicios'] = ['olho_vento']      # o olho que mede o vento: a mesa diz o número dele, que é o do dado
    for q in ('chuva', 'vento'):
        E['turno']['lutas'] = []
        with ceu_de(q): x = ceu.no_alto(E); S, _ = abre(E, pid)
        a, b = S['L'][0], S['L'][1]; v = T.TEMPO[q]['tiro'] + luta._dons_golpe(S, a, b, luta.arma_de(S, a), None, True); R[f'{q}, com o olho que mede o vento: {v} no tiro'] = v == T.TEMPO[q]['tiro'] + 1 and f"−{-v} no tiro" in x
    eu(E)['feiticos'] = ['seta']; eu(E)['tradicao'] = 'arcano'; E['turno']['lutas'] = []
    with ceu_de('chuva'): R['e o feitiço mirado dele leva o cheio'] = '−3 no tiro e −4 no feitiço mirado' in ceu.no_alto(E)
    E, pid = mundo('guarda'); eu(E)['habilidades'] = {'lamina_vento': dict(grau=1)}      # (a conferência) a Arte que voa da lâmina se mira como um tiro: a linha a diz, com o número do dado
    with ceu_de('chuva'): x = ceu.no_alto(E); S, _ = abre(E, pid)
    R['a Arte que voa também lê o seu número'] = f"−{-magia.mira(S, S['L'][0], S['L'][1], False)} na Arte que voa (a Lâmina de Vento)" in x; eu(E)['habilidades'] = {}; E['turno']['lutas'] = []
    with ceu_de('chuva'): R['e sem ela o guarda não lê nada'] = '\n' not in ceu.no_alto(E)
    E, pid = mundo('caça'); es, (sai, vai) = next((k, l['ponta']) for k, l in E['lugares'].items() if l.get('tipo') == 'estrada'); marca(E, pid, viagem=dict(fase='anda', estrada=es, feitos=2, longe=2, sai=sai, para=vai, com=[]))
    with ceu_de('chuva'): x = quieto(viagem.chega, E, pid)
    R['quem chega de viagem lê o céu de lá'] = 'chegou a' in x and '· céu: chuva' in x.split('\n')[0]
    E, pid = mundo('caça'); ag = estado.agora(E)
    with ceu_de(lambda t: 'chuva' if t < ag + 2 else 'limpo'):
        x = ceu.no_alto(E); m = re.search(r'ato\.py esperar (\d+)', x); R['a linha manda esperar'] = bool(m) and m.group(1) == '2'; quieto(ato.esperar, E, pid, 2); R['esperou, e abriu'] = ceu.nome(E, estado.onde(E, pid)) == 'limpo' and ceu.no_alto(E) == ' · céu: limpo'
    # (a conferência) o "esperar" nunca o manda para hora pior: em cada bloco de um ano do céu de verdade, o tiro (ou o feitiço) dele perde menos lá do que agora, com o escuro na conta
    pena = lambda t, z: (T.TEMPO.get(ceu._em(E, z, t)) or {}).get('tiro', 0) + (T.TEMPO['escuro']['tiro'] if t % M.BLOCOS_DIA in M.ESCUROS else 0)
    for molde in ('caça', 'torre'):
        E, pid = mundo(molde); z = ceu.terra(E, estado.onde(E, pid), pid); manda = pior = 0
        for t in range(M.ANO * M.BLOCOS_DIA):
            E['relogio'].update(dia=t // M.BLOCOS_DIA + 1, bloco=t % M.BLOCOS_DIA); m = re.search(r'Esperar (?:passar|clarear|passar e clarear): `ato\.py esperar (\d+)`', ceu.linha(E, pid))
            if m: manda += 1; pior += pena(t + int(m.group(1)), z) <= pena(t, z)
        R[f'{molde}: em um ano, {manda} esperas ditas, e {pior} para hora pior ou igual'] = manda > 100 and pior == 0
    # (a conferência) na estrada entre duas terras, a promessa de quem segue é o céu que ele acha andando, bloco a bloco
    E, pid = mundo('caça'); n = mau = dif = 0
    for k, l in E['lugares'].items():
        if l.get('tipo') != 'estrada' or ceu.terra(E, l['ponta'][0]) == ceu.terra(E, l['ponta'][1]): continue
        for t in range(0, 60 * M.BLOCOS_DIA, 5):
            E['relogio'].update(dia=t // M.BLOCOS_DIA + 1, bloco=t % M.BLOCOS_DIA); v = dict(fase='anda', estrada=k, feitos=1, longe=l.get('longe') or 2, sai=l['ponta'][0], para=l['ponta'][1], com=[]); marca(E, pid, viagem=v); q = ceu.nome(E, k, pid=pid); txt = ceu.curto(E, pid); acha = []
            for j in range(1, v['longe']): marca(E, pid, viagem=dict(v, feitos=j)); acha += [ceu.nome(E, k, t + j - 1, pid)] if j > 1 else []
            acha.append(ceu._em(E, ceu.terra(E, v['para']), t + v['longe'] - 1)); m = next(((j, x) for j, x in enumerate(acha, 1) if x != q), None); parte = txt.split('; seguindo viagem')
            marca(E, pid, viagem=v); fica = [ceu.nome(E, k, t + j, pid) for j in range(1, v['longe'])]; n += 1; dif += len(parte) > 1; mau += (len(parte) > 1) != (fica != acha) or len(parte) > 1 and parte[1] != (ceu._promessa(q, m, t) if m else ', é este até chegar')
    R[f'na estrada de duas terras: {n} blocos, {dif} em que seguir muda a promessa, {mau} ditos errado'] = n > 100 and dif > 10 and mau == 0
    # (a conferência) o bando que aparece no bloco que ele anda traz o céu que a MESA dizia antes de andar, também no bloco do meio, onde a estrada passa de uma terra à outra; e o do acampamento, o de onde ele dormia
    E, pid = mundo('caça'); g = viagem._encontro; n = 0; mau = []; viagem._encontro = lambda *a, **k: dict(tipo='bando', n=1, nivel=3, taxa=1, viu='nós')
    try:
        for k, l in [x for x in E['lugares'].items() if x[1].get('tipo') == 'estrada']:
            za, zb = (ceu.terra(E, x) for x in l['ponta']); lg = l.get('longe') or 2
            for f in range(lg if za != zb else 0):
                t = next(t for t in range(6 * (7 * f + 3), 9999) if t % M.BLOCOS_DIA < 5 and ceu._em(E, za, t) != ceu._em(E, zb, t))      # um bloco em que as duas terras têm céus diferentes
                for dorme in (False, True):
                    E['turno']['lutas'] = []; descansa(E, pid); E['relogio'].update(dia=t // M.BLOCOS_DIA + 1, bloco=t % M.BLOCOS_DIA); marca(E, pid, viagem=dict(fase='anda', estrada=k, feitos=f, longe=lg, sai=l['ponta'][0], para=l['ponta'][1], com=[], devagar=True)); q = ceu.nome(E, k, pid=pid)
                    quieto(viagem.acampa, E, pid, 1) if dorme else quieto(viagem.anda, E, pid); v = estado.viagem(E, pid); c = ceu.na_luta(E, dict(A=[{'id': pid}], B=[], inicio='longe'), []); n += 1
                    if v['fase'] != 'encontro' or v['feitos'] != f + (not dorme) or c['q'] != q or q != 'limpo' and f'O céu da luta: {K.DIZ[q]}' not in viagem.le(E, pid): mau.append((l.get('nome'), f, dorme, q, c['q']))
    finally: viagem._encontro = g
    R[f'o encontro na estrada de duas terras tem o céu que a MESA dizia antes de andar ({n} casos; errado: {mau[:2]})'] = n >= 20 and not mau
    # (a conferência) o ermo tem o céu do povoado de onde se sai para caçar, também quando o mapa o põe mais perto de outra cidade (num dos três mundos abertos, um dos seis ermos)
    E, pid = mundo('caça'); lid, er = next((v, k) for k, l in E['lugares'].items() if l.get('tipo') == 'ermo' for v in l.get('vizinhos') or [] if (E['lugares'].get(v) or {}).get('tipo') in M.POVOADOS); longe_ = E['lugares'][next(z for z in ceu.terras(E) if z != ceu.terra(E, lid))]
    E['lugares'][er].update(x=longe_['x'], y=longe_['y']); eu(E)['lugar'] = lid; R['quem sai para caçar acha no ermo o céu que a MESA dizia no povoado'] = all(ceu.nome(E, er, t, pid) == ceu.nome(E, lid, t, pid) for t in range(0, M.ANO * M.BLOCOS_DIA, 7))
    import turno; F, _ = mundo('caça')
    with ceu_de('chuva'): mesa = quieto(turno.mesa, F)
    mesa = mesa if isinstance(mesa, str) else '\n'.join(mesa); R['é a primeira linha da MESA'] = '· céu: chuva' in mesa.split('\n')[0]; R['o Mestre lê do teto'] = '"teto": true' in mesa
    return _fim('CE7 A MESA', R)


def ce8(n):
    R = {}; out = []; folga = 100 / n ** .5
    def um(molde, k, q, j):
        luta.semente(9000 + j); ini = 'perto' if j % 2 else 'longe'; tempo = []; c = ceu.registro(q, 2, ini == 'longe', tempo); lado = lambda m, s: [dict(PB.da_build(m, 0), nome=s + str(i or ''), id=s.lower() + str(i or '')) for i in range(k)]; S = luta.nova(lado(molde, 'A'), lado('guarda', 'B'), ini, tempo=tempo, quieto=True)
        ceu.abre(S, c); luta.corre(S); return 1 if S['fim'] == 'A' else 0 if S['fim'] == 'B' else .5
    for molde, k in (('caça', 1), ('torre', 1), ('caça', 2), ('torre', 2)):      # (a conferência) e o par contra o par: dois que atiram dobram o que o céu lhes tira (a neblina de 3 casas tirava 21 do par de arqueiros, em 1.600 lutas)
        base = None; nm = molde if k == 1 else f'o par ({molde})'
        for q in ('limpo', 'chuva', 'vento', 'neblina', 'lama'):
            v = 100 * sum(um(molde, k, q, j) for j in range(n)) / n
            if base is None: base = v; out.append(f"{nm}: limpo {v:.0f}%"); continue
            if abs(v - base) > 15 + folga and n < 800:      # (variedade) o teto é o mesmo (15 pontos); com n lutas a folga de 100/√n deixava uma célula estourar por sorte do dado: ela, e o limpo ao lado, se medem de novo em 800, com a folga de 800 (mais apertada)
                l = 'limpo'; big = 800; v = 100 * sum(um(molde, k, q, j) for j in range(big)) / big; b2 = 100 * sum(um(molde, k, l, j) for j in range(big)) / big
                out.append(f'{q} {v - b2:+.0f} (800)'); R[f'{nm}, {q} {v - b2:+.1f} em 800'] = abs(v - b2) <= 15 + 100 / big ** .5; continue
            out.append(f'{q} {v - base:+.0f}'); R[f'{nm}, {q} {v - base:+.1f}'] = -15 - folga <= v - base <= 15 + folga
    nome, deu, ok = _fim('CE8 O FREIO DE 15 PONTOS', R); return nome, deu + ' · ' + ' · '.join(out) + f' (folga da medida: {folga:.0f})', ok


def ce9():
    E, pid = mundo(); E['mundo']['oculto'].pop(ceu.MARCO); a = mercado.prata_do_mundo(E); b = oficio.materia_do_mundo(E); R = {}; F = json.loads(retrato(E)); txt = quieto(ceu.entrada, E)
    R['a prata e a matéria são as mesmas'] = mercado.prata_do_mundo(E) == a and oficio.materia_do_mundo(E) == b and str(a) in txt; R['só o marco entrou'] = (E['mundo']['oculto'].pop(ceu.MARCO) == E['relogio']['dia']) and json.loads(retrato(E))['gente'] == F['gente'] and json.loads(retrato(E))['lugares'] == F['lugares']
    quieto(ceu.entrada, E); R['a segunda vez recusa'] = 'não roda duas vezes' in (recusa(ceu.entrada, E) or ''); R['o estado inteiro'] = not estado.valida(E); import etapa310; R['está na lista da etapa'] = 'ceu' in etapa310.FRENTES and 'ceu' in M.MODULOS and 'improviso' in M.MODULOS
    return _fim('CE9 A ENTRADA', R)


# ---------- O IMPROVISO ----------
def _pct(t): m = re.search(r'a chance: (\d+)%', t); return int(m.group(1)) if m else None


def im1(n):
    R = {}; out = []; N = 10 * n
    import magia_mundo as MM, provas_masmorra
    casos = [('o guarda e o truque', 'guarda', ['acender'], ['fogo', 'miúdo', 'acende'], {}, 0, 44), ('a bruxa, miúdo', 'bruxa', [], ['sombra', 'miúdo', 'puxa a sombra'], {}, 0, 74), ('o mago, médio', 'torre', [], ['ar', 'médio', 'sopra'], {}, 0, 78),
             ('o mago cansado e com o retrochoque, grande', 'torre', [], ['ar', 'grande', 'sopra'], {}, 1, None), ('o noviço, o que se esconde', 'templo', [], ['palavra', 'grande', 'pergunta'], {'contra': None}, 0, 42)]
    for nome, molde, fs, pos, op, mal, pagina in casos:
        E, pid = mundo(molde, 'b' if molde == 'templo' else 'a', fs); p = E['gente'][pid]
        if mal: p['corpo'].update(sono=9, cansaco=9); marca(E, pid, retrochoque=estado.agora(E))
        if 'contra' in op: op = {'contra': next(k for k, q in E['gente'].items() if k != pid and q.get('lugar') == p['lugar'] and q['estado'] == 'vivo')}
        luta.semente(41); txt = improviso.comando(E, pid, pos, op); s = improviso._pedido(E, pid, pos, op); c = s['conta']; ok = feio = 0; dur = {k: list(it['dur']) for k, it in E['itens']['itens'].items() if it.get('dono') == pid and it.get('dur')}
        for _ in range(N):
            descansa(E, pid)
            if mal: eu(E)['corpo'].update(sono=9, cansaco=9)
            marca(E, pid, improvisou=None, improviso=None, retrochoque=estado.agora(E) if mal else None); E['turno']['dados'] = []; E['turno']['notas'] = []; E['_novos'] = []
            for k, d in dur.items(): E['itens']['itens'][k]['dur'] = list(d)
            r = improviso._rola(E, s); ok += 'DEU CERTO' in r; feio += 'VOLTOU CONTRA' in r
        dp = lambda q: 4 * (max(q * (1 - q), 1e-4) / N) ** .5; R[f"{nome}: escrita {_pct(txt)}%, rolada {100 * ok / N:.1f}%"] = _pct(txt) == round(100 * c['chance']) and abs(ok / N - c['chance']) <= dp(c['chance'])
        fd = re.search(r'muito mal \((\d+)%\)', txt); R[f"{nome}: o retrochoque, escrito {fd and fd.group(1)}%, rolado {100 * feio / N:.1f}%"] = bool(fd) and abs(int(fd.group(1)) - 100 * c['feio']) <= 1 and abs(feio / N - c['feio']) <= dp(c['feio']); out.append(f"{nome} {_pct(txt)}%")
        if pagina: R[f'{nome}: a página diz perto de {pagina}%'] = abs(_pct(txt) - pagina) <= 6      # (cada berço nasce com uns pontos a mais ou a menos: a Inteligência e a Sabedoria são do dado)
    # a tabela da página (e a da regra escrita) é a da conta, com os atributos do berço no mundo de hoje: o da tradição, e o que soma na Conjuração (a Inteligência do arcano, a Sabedoria do verde e da fé)
    pag = X.__doc__; reg = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'projeto', 'etapa_310', 'regra_ceu.md'), encoding='utf-8').read(); nums = lambda txt, nome: [int(x) for x in re.findall(r'(\d+)%', next((l for l in txt.split('\n') if nome in l and '%' in l), ''))]
    for nome, molde, bd, t, ats in (('o guarda ', 'guarda', 'a', 'arcano', dict(Afinidade=35, Inteligência=49)), ('o ferreiro ', 'forja', 'a', 'arcano', dict(Afinidade=60, Inteligência=59)), ('a bruxa ', 'bruxa', 'a', 'pacto', dict(Afinidade=55)), ('o druida ', 'druida', 'a', 'verde', dict(Percepção=60, Sabedoria=55)),
                                    ('o mago da Torre ', 'torre', 'a', 'arcano', dict(Afinidade=70, Inteligência=59)), ('o noviço ', 'templo', 'b', 'fé', dict(Vontade=75, Sabedoria=55))):
        E, pid = mundo(molde, bd); eu(E)['atributos'].update(ats); so = nome.startswith(('o guarda', 'o ferreiro')); quer = [round(100 * improviso.conta(E, pid, t, c)['chance']) for c in ([X.TRUQUE_CONTRA] if so else [X.TRUQUE_CONTRA, *(x['contra'] for x in X.TAMANHOS.values()), X.VONTADE])]
        R[f'{nome.strip()}: {quer}, na página {nums(pag, nome)} e na regra {nums(reg, "| " + nome)}'] = nums(pag, nome) == quer == nums(reg, '| ' + nome)
    return _fim('IM1 A CHANCE ESCRITA É A DO DADO', R, ', '.join(out) + f'; {N} lances por casa')


def im2():
    R = {}
    for molde, bd, tr in (('torre', 'a', 'arcano'), ('druida', 'a', 'verde'), ('templo', 'b', 'fé'), ('bruxa', 'a', 'pacto')):
        E, pid = mundo(molde, bd); cs = improviso.coisas(E, E['gente'][pid]); R[f'{molde}: as quatro de {tr}'] = {c for c, v in cs.items() if not v[2]} == set(X.COISAS[tr])
    E, pid = mundo('guarda'); p = E['gente'][pid]; p.pop('feiticos', None); x = recusa(improviso.comando, E, pid, [], {}) or ''; R['quem não sabe nada lê o caminho'] = 'não tem magia' in x and '3 blocos leves' in x and improviso.voce(E) == []
    F = copy.deepcopy(E); marca(F, pid, caca=dict(fase='anda', ermo=p['lugar'], casa=p['lugar'], com=[])); R['quem está fora, no ermo, não lê "aqui"'] = 'Aqui:' not in (recusa(improviso._pedido, F, pid, [], {}) or 'Aqui:')      # (a conferência)
    m = re.search(r'Aqui: .*?`magia_mundo\.py estudar (\S+) com=(\S+)`', x); R['e com quem, se há quem saiba ali'] = bool(m) == any(f in X.DO_TRUQUE for k, q in E['gente'].items() if k != pid and q.get('lugar') == p['lugar'] and q['estado'] == 'vivo' and not estado.fora(E, k) for f in q.get('feiticos') or [])
    if m:                                                   # e o caminho leva lá: estuda-se com quem a frase disse, até aprender, e já se improvisa
        F = copy.deepcopy(E); eu(F)['moedas'] = 60; import magia_mundo as MM
        for _ in range(8):
            if m.group(1) in (eu(F).get('feiticos') or []): break
            descansa(F, pid); recusa(MM.estudar, F, pid, m.group(1), {'com': m.group(2)}); quieto(ato.esperar, F, pid, 1)
        R[f'o caminho leva lá: aprendeu {m.group(1)} e já improvisa'] = m.group(1) in (eu(F).get('feiticos') or []) and bool(improviso.voce(F)) and 'a chance:' in quieto(improviso.comando, F, pid, [X.DO_TRUQUE[m.group(1)], 'miúdo', 'faz um pouco'], {})
    for f, c in X.DO_TRUQUE.items():
        p['feiticos'] = [f]; cs = improviso.coisas(E, p); R[f'o truque {f}: {c}, só o miúdo, contra 19'] = list(cs) == [c] and cs[c][2] and improviso.contra_de(cs, c, 'miúdo') == X.TRUQUE_CONTRA and 'só faz o miúdo' in (recusa(improviso.comando, E, pid, [c, 'médio', 'faz um pouco'], {}) or '')
    p['feiticos'] = ['acender', 'raízes']; cs = improviso.coisas(E, p); p['marca']['laco'] = None; R['o verde sem laço não mexe em nada: sobra o truque'] = list(improviso.coisas(E, p)) == ['fogo']
    F, q = mundo('torre'); g = F['gente'][q]; g['feiticos'] = ['seta']; a = improviso.contra_de(improviso.coisas(F, g), 'fogo', 'miúdo'); g['feiticos'] = ['seta', 'acender']; b = improviso.contra_de(improviso.coisas(F, g), 'fogo', 'miúdo'); R['o mago que aprende o truque nunca fica pior'] = (a, b) == (23, 19)
    R['toda coisa tem nome e uso'] = all(c in X.COISA_DIZ for v in X.COISAS.values() for c in v) and all(set(v) <= set(X.COISA_DIZ) for v in [*X.ESTORVOS.values(), *X.CAMPOS.values()]); R['toda tradição tem o que fazer nos três tamanhos'] = all(any(set(v) & set(X.COISAS[t]) for v in Y.values()) for t in X.COISAS for Y in (X.ESTORVOS, X.CAMPOS))
    return _fim('IM2 QUEM MEXE EM QUÊ', R)


def im3():
    E, pid = mundo('torre'); p = E['gente'][pid]; R = {}; outro = next(k for k, q in E['gente'].items() if k != pid and q.get('lugar') == p['lugar'] and q['estado'] == 'vivo' and not estado.fora(E, k)); longe = next(k for k, q in E['gente'].items() if q.get('lugar') != p['lugar'] and q['estado'] == 'vivo')
    casos = [(['fogo', 'miúdo', 'faz nascer uma moeda de prata'], {}, 'prata não se improvisa'), (['ferro', 'miúdo', 'chama o minério do chão'], {}, 'matéria não se improvisa'), (['ferro', 'médio', 'conserta a espada'], {}, 'peça não se improvisa'), (['fogo', 'médio', 'ajuda a forjar'], {}, 'peça não se improvisa'),
             (['ar', 'miúdo', 'traz comida da mesa'], {}, 'comida não se improvisa'), (['luz', 'médio', 'cura a ferida do braço'], {}, 'ferida e PV'), (['ar', 'miúdo', 'baixa o preço da loja'], {}, 'preço não se improvisa'), (['luz', 'médio', 'copiar o livro'], {}, 'o estudo e a cópia'),
             (['ar', 'miúdo', 'prata', 'ajuda'], {}, 'prata não se improvisa'), (['ar', 'miúdo', 'obra', 'ajuda'], {}, 'peça não se improvisa'), (['ar', 'miúdo', 'caça', 'ajuda'], {}, 'matéria não se improvisa'), (['ar', 'médio', 'venda', 'ajuda'], {}, 'preço não se improvisa'), (['ar', 'médio', 'cura', 'ajuda'], {}, 'ferida e PV'), (['ar', 'médio', 'estudo', 'ajuda'], {}, 'o estudo'),
             (['sombra', 'miúdo', 'esconde'], {}, 'não mexe em sombra'), (['pedra', 'miúdo', 'esconde'], {}, 'não há a coisa'), (['ar', 'enorme', 'sopra'], {}, 'o tamanho é'), (['ar', 'miúdo'], {}, 'diga o que'), (['ar'], {}, 'falta dizer'), (['ar', 'miúdo', 'neblina', 'sopra'], {}, 'é do grande'), (['ar', 'miúdo', 'fumaça', 'sopra'], {}, 'é do médio'),
             (['ferro', 'médio', 'frio', 'sopra'], {}, 'não faz isso'), (['fogo', 'grande', 'lama', 'sopra'], {}, 'não faz isso'), (['ar', 'grande', 'fala', 'sopra'], {}, 'o grande não soma'), (['ar', 'miúdo', 'sopra'], {'em': outro}, 'o miúdo é só de quem o faz'), (['ar', 'médio', 'sopra'], {'em': longe}, ''), (['ar', 'médio', 'fumaça', 'sopra'], {'em': outro}, 'para o teste de outra pessoa'),
             (['ar', 'médio', 'sopra'], {'contra': outro}, 'para a verdade'), (['ar', 'grande', 'pergunta'], {'contra': pid}, 'de si mesmo'), (['luz', 'grande', 'luz', 'acende'], {}, 'não está escuro'), (['rola'], {}, 'não há improviso mostrado')]
    with ceu_de('limpo'):
        casos.append((['ar', 'grande', 'limpo', 'abre o tempo'], {}, 'já está limpo')); antes = retrato(E); nd = len(E['turno']['dados'])
        for pos, op, diz in casos: x = recusa(improviso.comando, E, pid, pos, op); R[f"{' '.join(pos)}: {(x or 'ACEITOU')[:50]}"] = x is not None and diz in x and len(E['turno']['dados']) == nd
        # (a conferência) o PARA que não existe é dito, e não some; e o dito de outro jeito serve
        x = recusa(improviso.comando, E, pid, ['ar', 'miúdo', 'furto', 'leva a bolsa dele'], {}) or ''; y = recusa(improviso.comando, E, pid, ['ar', 'miúdo', 'escondido', 'fuga', 'leva o som dos passos'], {}) or ''; R['o PARA que não há: a recusa diz os que há'] = 'não sei para que é "furto"' in x and 'escondido' in x and 'não sei para que é "fuga", depois de "escondido"' in y
    para = lambda *a: improviso._pedido(E, pid, ['ar', 'miúdo', *a], {})['para']; R['o PARA dito de outro jeito'] = para('esconder', 'leva o som dos passos') == para('para', 'escondido', 'leva', 'o', 'som') == para('leva o som dos passos', 'escondido') == 'escondido' and para('fugir', 'sopra a poeira') == 'fuga' and para('sopra a poeira') == para('sopra') == 'teste'
    R['nada se gastou'] = retrato(E) == antes and 'improvisou' not in eu(E)['marca']
    limpas = ['o ferro da fechadura cede', 'a erva se levanta e esconde o rastro', 'a runa se apaga um instante', 'o vento compra tempo para fugir', 'o osso estala dentro da carne', 'o ar afia o ouvido dele', 'apaga o carvão do braseiro', 'a cama aquece']; ok = [x for x in limpas if recusa(improviso._pedido, E, pid, ['ar', 'miúdo', x], {}) is None]; R[f'o que é da cena passa ({len(ok)} de {len(limpas)})'] = ok == limpas
    R['a verdade pergunta o que quiser'] = recusa(improviso._pedido, E, pid, ['ar', 'grande', 'onde está a prata do morto'], {}) is None
    eu(E)['mana'] = 1; R['sem Mana'] = 'custa 2 de Mana' in (recusa(improviso.comando, E, pid, ['ar', 'médio', 'sopra'], {}) or ''); descansa(E, pid)
    marca(E, pid, improvisou=dict(dia=E['relogio']['dia'], n=1, t=estado.agora(E))); R['um por bloco'] = 'um por bloco' in (recusa(improviso.comando, E, pid, ['ar', 'miúdo', 'sopra'], {}) or '')
    marca(E, pid, improvisou=dict(dia=E['relogio']['dia'], n=3, t=estado.agora(E) - 1)); R['três por dia'] = 'até amanhã' in (recusa(improviso.comando, E, pid, ['ar', 'miúdo', 'sopra'], {}) or ''); marca(E, pid, improvisou=dict(dia=E['relogio']['dia'] - 1, n=3, t=estado.agora(E) - 3)); R['e amanhã, de novo'] = recusa(improviso.comando, E, pid, ['ar', 'miúdo', 'sopra'], {}) is None
    marca(E, pid, improvisou=None); marca(E, outro, improvisou=dict(dia=E['relogio']['dia'], n=3, t=0)); R['quem recebe também tem três'] = 'até amanhã' in (recusa(improviso.comando, E, pid, ['ar', 'médio', 'sopra'], {'em': outro}) or '')
    # (a conferência) onde o teto de +8 já está cheio, a recusa vem antes do dado (o pequenino já leva +8 ao andar escondido e ao fugir; o gnomo, +10 na fechadura)
    marca(E, outro, improvisou=None); eu(E)['povo'] = 'pequenino'; x = [recusa(improviso._pedido, E, pid, ['ar', 'miúdo', k, 'leva o som'], {}) or '' for k in ('escondido', 'fuga', 'escutar')]; R['no teto de +8, recusa sem gastar'] = 'já leva +8 no próximo andar escondido' in x[0] and 'não daria nada' in x[0] and 'já leva +8 na próxima fuga' in x[1] and not x[2]; eu(E).pop('povo')
    # (a conferência) a fuga do grupo é um dado só, o de quem comanda a saída: em quem vai junto, o ganho não entraria em dado nenhum, e o comando o diz antes
    es, (sai, vai) = next((k, l['ponta']) for k, l in E['lugares'].items() if l.get('tipo') == 'estrada'); er = next(k for k, l in E['lugares'].items() if l.get('tipo') == 'ermo'); x = []
    for nome_, reg in (('viagem', lambda c: dict(fase='anda', estrada=es, feitos=0, longe=2, sai=sai, para=vai, com=[c])), ('caca', lambda c: dict(fase='procura', ermo=er, casa=p['lugar'], com=[c]))):
        for manda, vai_ in ((pid, outro), (outro, pid)):
            marca(E, manda, **{nome_: reg(vai_)}); marca(E, vai_, **{nome_: dict(de=manda, ermo=er)}); x += [(recusa(improviso._pedido, E, pid, ['ar', 'médio', 'fuga', 'leva o som'], {'em': k}) or '') for k in (vai_, manda)]; marca(E, manda, **{nome_: None}); marca(E, vai_, **{nome_: None})
    R['a fuga do grupo é o dado de quem comanda: em quem vai junto, recusa'] = all('quem rola a fuga do grupo é' in y for y in x[::2]) and not any(x[1::2]) and 'sem `em=`' in x[0] and f'`em={outro}`' in x[2]
    abre(E, pid); R['com a luta aberta, não'] = recusa(improviso.comando, E, pid, ['ar', 'miúdo', 'sopra'], {}) is not None; return _fim('IM3 AS RECUSAS ANTES DO DADO', R)


def _py(*a):
    r = subprocess.run([sys.executable, '-B', *a], cwd=os.path.dirname(os.path.abspath(__file__)), env=dict(os.environ, MOTOR10_MUNDO=_PASTA), capture_output=True, text=True); return r.stdout + r.stderr


def im4():
    R = {}; E, pid = mundo('torre'); p = E['gente'][pid]; ag = estado.agora(E); tem = lambda: 'improviso' in (E['gente'][pid]['marca'] or {}) and E['gente'][pid]['marca']['improviso'] is not None
    # do pedido ao teste, pela linha de comando
    luta.semente(5); txt = improviso.comando(E, pid, ['ferro', 'médio', 'teste', 'o ferro da grade cede'], {}); R['a conta foi à mesa e nada rolou'] = 'a chance: 78%' in txt and not E['turno']['dados'] and not tem()
    for _ in range(9):
        out = improviso.comando(E, pid, ['rola'], {})
        if tem(): break
        marca(E, pid, improvisou=None, retrochoque=None); descansa(E, pid); improviso.comando(E, pid, ['ferro', 'médio', 'teste', 'o ferro da grade cede'], {})
    R['deu certo, e está de pé'] = tem() and 'DEU CERTO' in out and '+6 no próximo teste' in out; R['a Mana foi'] = estado.mana(eu(E)) == estado.mana_max(eu(E)) - 2; R['não treinou'] = not E.get('_uso'); R['um de três'] = improviso._usos(E, eu(E)) == 1
    estado.grava(E); a = _py('teste.py', 'arrancar a grade', 'Força', 'contra=30'); b = _py('teste.py', 'arrancar a grade', 'Força', 'contra=30'); c = _py('teste.py', 'x', 'Força', 'contra=30', 'oculto'); R['o próximo teste leva +6, com o nome'] = 'o ferro, de improviso, +6' in a; R['e o seguinte, não'] = 'de improviso' not in b
    # o oculto do Mestre não o gasta; o teto de +8 com o que o Mestre já deu
    ganho(E, pid, 'teste'); estado.grava(E); c = _py('teste.py', 'x', 'Força', 'contra=30', 'oculto'); d = _py('teste.py', 'x', 'Força', 'contra=30', 'mais=5'); R['o teste oculto não o gasta, e o teto é +8'] = 'de improviso' not in c and 'o ar, de improviso, +3' in d
    ganho(E, pid, 'escondido'); estado.grava(E); c = _py('teste.py', 'saltar o muro', 'Agilidade', 'contra=30'); d = _py('teste.py', 'passar escondido pelo guarda', 'Agilidade', 'contra=30'); R['o preparado para andar escondido entra no teste que o diz, e só nele'] = 'de improviso' not in c and 'o ar, de improviso, +6' in d
    ganho(E, pid, 'achar'); marca(E, pid, retrochoque=estado.agora(E)); estado.grava(E); c = _py('teste.py', 'procurar o rastro no capim', 'Percepção', 'contra=30'); d = _py('teste.py', 'procurar outra vez', 'Percepção', 'contra=30'); R['procurar, no teste do Mestre: entra e some, com o retrochoque'] = 'o ar, de improviso, +6' in c and 'o retrochoque −4' in c and 'com o' not in d; marca(E, pid, retrochoque=None)
    R['toda palavra de teste é de um que há'] = set(X.TESTE_PALAVRA) == set(X.TESTES) - {'teste'}; op = {'mais': '8'}; ganho(E, pid, 'teste'); R['no teto, não entra nem se gasta'] = improviso.no_teste(E, op) == [] and op['mais'] == '8' and tem()
    # a validade: este bloco e o seguinte
    marca(E, pid, improviso=dict(t=ag - 1, para='teste', soma=6, coisa='ar')); R['vale no bloco seguinte'] = improviso.no_teste(E, {}) != []; marca(E, pid, improviso=dict(t=ag - 2, para='teste', soma=6, coisa='ar')); R['e depois acaba'] = improviso.no_teste(E, {}) == [] and improviso.de_pe(E, eu(E)) is None
    # o pedido
    o = next(k for k, q in E['gente'].items() if k != pid and q.get('lugar') == p['lugar'] and q['estado'] == 'vivo' and not estado.fora(E, k)); marca(E, pid, improviso=None); c0 = fala.conta(E, pid, o, 'medio'); ganho(E, pid, 'fala', 4); c1 = fala.conta(E, pid, o, 'medio'); neg = fala.conta(E, pid, o, 'medio', 'firme', 'negocio')
    R['o pedido leva +4, e a mesa o lê'] = c1['soma'] == c0['soma'] + 4 and '+4 do ar, de improviso' in fala.diz_conta(E, c1); R['o preço, não'] = not any('improviso' in h for h in neg['habs']); quieto(fala.conta_pedido, E, pid, o, 'medio'); quieto(fala.pede, E, pid, o, 'medio', 'um favor'); R['pediu, gastou'] = not tem(); marca(E, pid, retrochoque=estado.agora(E)); o2 = next(k for k, q in E['gente'].items() if k not in (pid, o) and q.get('lugar') == eu(E)['lugar'] and q['estado'] == 'vivo' and not estado.fora(E, k)); c2 = fala.conta(E, pid, o2, 'medio'); quieto(fala.conta_pedido, E, pid, o2, 'medio'); quieto(fala.pede, E, pid, o2, 'medio', 'um favor')
    R['e o retrochoque, no pedido, também: uma vez'] = '−4 do retrochoque' in fala.diz_conta(E, c2) and eu(E)['marca'].get('retrochoque') is None
    # o ladino: a chance da mesa é a do dado, e a procura inteira leva o ganho
    for t, at in (('escondido', 'Agilidade'), ('escutar', 'Percepção'), ('gazua', 'Agilidade'), ('desarmar', 'Agilidade'), ('arrombar', 'Força')):
        marca(E, pid, improviso=None); x0 = manha._soma(E, pid, t); ganho(E, pid, t); x1 = manha._soma(E, pid, t); r = quieto(manha.testa, E, pid, t, contra=30); R[f'{t}: +6 na chance e no dado, uma vez'] = x1 == x0 + 6 and ('o ar, de improviso,', 6) in (r.get('unica') or []) and not tem() and manha._soma(E, pid, t) == x0
    ganho(E, pid, 'escutar'); quieto(manha.testa, E, pid, 'atencao', contra=30); quieto(manha.testa, E, pid, 'escondido', contra=30); R['outro teste não o gasta'] = tem()
    ganho(E, pid, 'achar'); quieto(manha.testa, E, pid, 'achar', contra=30, o_que='ver de passagem o que há'); R['ver de passagem não o gasta'] = tem()
    r1, r2 = (quieto(manha.testa, E, pid, 'achar', contra=30, o_que='procurar na sala') for _ in range(2)); R['a procura leva o ganho em cada coisa escondida'] = all(('o ar, de improviso,', 6) in r['unica'] for r in (r1, r2)) and tem(); ef = improviso.procurou(E, pid); R['e no fim dela ele some'] = ef == [['pessoa', pid, 'marca.improviso', 'poe', None]]
    # a procura de verdade, numa sala sem nada escondido: some do mesmo jeito (a sobra contaria que não havia nada)
    F, q = _na_masmorra(); ganho(F, q, 'achar'); sid = F['gente'][q]['marca']['masmorra']['sala']; F['lugares'][sid]['armadilhas'] = []; F['lugares'][sid]['segredos'] = []; quieto(masmorra.procurar, F, q); R['a sala sem nada também o gasta'] = improviso.de_pe(F, F['gente'][q]) is None
    F['gente'][q]['marca']['masmorra']['luz'] = dict(tipo=None, quem=None); F['lugares'][sid]['acesa'] = False; d = masmorra.descida(F['gente'][q]); a = masmorra._ve(F, q, d, q); ganho(F, q, 'escuro'); R['o estorvo do escuro: na masmorra ele enxerga'] = not a and masmorra._ve(F, q, d, q) and 'no escuro' not in (recusa(masmorra.procurar, F, q) or '')
    # a fuga, na estrada e do bicho: o número da mesa cai, e o ganho some
    marca(E, pid, improviso=None); es, (sai, vai) = next((k, l['ponta']) for k, l in E['lugares'].items() if l.get('tipo') == 'estrada'); marca(E, pid, viagem=dict(fase='encontro', estrada=es, feitos=1, longe=2, sai=sai, para=vai, com=[], encontro=dict(tipo='bando', n=2, nivel=6, taxa=9, viu='eles', escuro=False)))
    num = lambda: int(re.search(r'contra (\d+)', viagem._le(E, pid)).group(1)); n0 = num(); ganho(E, pid, 'fuga'); n1 = num(); luta.semente(8); x = quieto(viagem.fugir, E, pid); R[f'na estrada, o número cai 6 na mesa ({n0} e {n1})'] = n1 == n0 - 6; R[f'e no dado ({x[:60]})'] = f'contra {n1}' in x; R['e o ganho some'] = not tem()
    marca(E, pid, viagem=None, improviso=None); E['turno']['lutas'] = []; er = next(k for k, l in E['lugares'].items() if l.get('tipo') == 'ermo' and l.get('habitat') != 'caverna'); casa = eu(E)['lugar']; marca(E, pid, caca=dict(ermo=er, casa=casa, quer='caça', alvo=None, restam=1, com=[], dia=E['relogio']['dia'], desde=estado.agora(E), fase='encontro', luta=None, lutas=0, parou=None, sangue=None, encontro=dict(especie='lobo', n=1, viu='bicho', margem=0, persegue=True, investe=False)))
    num = lambda: int(re.search(r'contra (\d+), \d+% de escapar: se ', ' '.join(caca._le_encontro(E, pid, eu(E)['marca']['caca']['encontro'], 1))).group(1)); n0 = num(); ganho(E, pid, 'fuga', 4); n1 = num(); nd = len(E['turno']['dados'])
    try: x = quieto(caca.fugir, E, pid); x = x.get('texto', '') if isinstance(x, dict) else str(x)
    except SystemExit as e: x = str(e)
    R[f'do lobo, o número cai 4 na mesa ({n0} e {n1})'] = n1 == n0 - 4; R[f'e no dado, uma vez ({x[:70]!r})'] = f'contra {n1}' in x and not tem(); marca(E, pid, caca=None); E['turno']['lutas'] = []
    # o retrochoque: −4 no próximo teste da cena, uma vez
    marca(E, pid, viagem=None, improviso=None, retrochoque=estado.agora(E)); x0 = manha._soma(E, pid, 'escutar'); marca(E, pid, retrochoque=None); x1 = manha._soma(E, pid, 'escutar'); marca(E, pid, retrochoque=estado.agora(E)); r = quieto(manha.testa, E, pid, 'escutar', contra=30)
    R['o retrochoque: −4, uma vez'] = x0 == x1 - 4 and ('o retrochoque', -4) in r['unica'] and manha._soma(E, pid, 'escutar') == x1; marca(E, pid, retrochoque=estado.agora(E)); a = improviso.conta(E, pid, 'arcano', 27); marca(E, pid, retrochoque=None); b = improviso.conta(E, pid, 'arcano', 27); R['e pesa no improviso seguinte'] = a['retro'] == -4 and a['chance'] < b['chance']
    # (a conferência) o teto de +8 é com TUDO o que já ajuda (a árvore, o povo, a única, a sola, o pé ligeiro), o número da mesa é o do dado, e o que não entra não se gasta
    marca(E, pid, retrochoque=None, improviso=None, viagem=None); arv = eu(E).get('arvore'); eu(E)['arvore'] = [*(arv or []), 'manha_dedo', 'manha_fundo']; x0 = manha._soma(E, pid, 'gazua'); ganho(E, pid, 'gazua'); x1 = manha._soma(E, pid, 'gazua'); v = improviso.voce(E)[0]; r = quieto(manha.testa, E, pid, 'gazua', contra=30)
    R['com +5 da árvore, o +6 vale +3: na mesa, na chance e no dado'] = x1 == x0 + 3 and '+3 na próxima fechadura' in v and 'e não +6' in v and ('o ar, de improviso,', 3) in (r.get('unica') or []) and not tem(); eu(E)['arvore'] = arv
    if arv is None: eu(E).pop('arvore')
    eu(E)['povo'] = 'gnomo'; x0 = manha._soma(E, pid, 'gazua'); ganho(E, pid, 'gazua'); x1 = manha._soma(E, pid, 'gazua'); quieto(manha.testa, E, pid, 'gazua', contra=30); R['com +10 do povo, nada: nem se gasta'] = x1 == x0 and tem(); eu(E)['povo'] = 'pequenino'; ganho(E, pid, 'fuga'); R['na fuga também: quem já leva +8 não leva mais'] = improviso.na_fuga(E, pid) == 0; eu(E).pop('povo')
    g, h = manha._a_mais, caca._soma; j0 = {t: improviso._ja(E, eu(E), t) for t in ('escondido', 'fuga')}      # (a junção) a parcela que outra frente somar na conta do ladino, ou na da fuga, conta no teto sem ninguém a escrever aqui
    manha._a_mais = lambda E_, p_, t_, mais=0, pedra=False: g(E_, p_, t_, mais, pedra) + 6; caca._soma = lambda E_, p_, q_, bem=None: h(E_, p_, q_, bem) + 6
    try: R['a parcela nova de quem rola entra no teto: +2, e não +6'] = [improviso._ja(E, eu(E), t) - j0[t] for t in j0] == [6, 6] and j0 == dict(escondido=0, fuga=0) and [improviso._vale_ai(E, pid, t, 6) for t in j0] == [2, 2]
    finally: manha._a_mais, caca._soma = g, h
    import unica_gente; marca(E, pid, u_sola=dict(ate_dia=E['relogio']['dia'], n=5)); R['com a sola virada (+5), a fuga leva +3'] = unica_gente.foge(E, pid) == 8 and improviso.na_fuga(E, pid) == 3 and '+3 na próxima fuga' in improviso.voce(E)[0]; marca(E, pid, u_sola=None, improviso=None)
    cheio = dict(mais_hab=(9, 'o que ajuda')); c0 = fala.conta(E, pid, o, 'medio', **cheio); ganho(E, pid, 'fala'); c1 = fala.conta(E, pid, o, 'medio', **cheio); marca(E, pid, improviso=None, retrochoque=estado.agora(E)); c2 = fala.conta(E, pid, o, 'medio', **cheio); marca(E, pid, retrochoque=None)
    R['no pedido com o teto cheio: o improviso não entra, e o retrochoque tira os 4 inteiros'] = c1['soma'] == c0['soma'] and not any('improviso' in h for h in c1['habs']) and c2['soma'] == c0['soma'] - 4
    ganho(E, pid, 'teste'); estado.grava(E); c = _py('teste.py', 'regatear o preço do sal', 'Astúcia', 'contra=30'); d = _py('teste.py', 'tratar a ferida do guarda', 'Percepção', 'contra=30'); a = _py('teste.py', 'pular a cerca', 'Agilidade', 'contra=30'); R['no teste de preço e no de cura ele não entra, e o comando o diz'] = all('não entra neste teste' in x and '+6)' not in x for x in (c, d)) and 'o ar, de improviso, +6' in a
    for G in (E, F): R['o estado inteiro'] = R.get('o estado inteiro', True) and not [x for x in estado.valida(G) if 'viagem' not in x and 'masmorra' not in x]
    return _fim('IM4 O GANHO VALE UMA VEZ', R)


def _na_masmorra():
    """o mago dentro da primeira masmorra, com o feitiço de luz"""
    E, pid = mundo('torre', feiticos=['luz']); p = E['gente'][pid]; mid = next(k for k, l in E['lugares'].items() if l.get('tipo') == 'masmorra' and any(masmorra.masmorras(E, v) and E['lugares'][v].get('pop') for v in l.get('vizinhos') or []))
    p['lugar'] = next(v for v in E['lugares'][mid]['vizinhos'] if E['lugares'][v].get('pop')); quieto(masmorra.descer, E, pid, mid, luz='feitiço'); descansa(E, pid); d = E['gente'][pid]['marca']['masmorra']; d.update(fase='anda', encontro=None, armadilha=None); return E, pid


def im5(n):
    """dois mundos iguais, um robô que improvisa três vezes por dia e um que não"""
    dias = M.ANO if n >= 300 else 30; fim = []; feitos = certos = 0; R = {}
    E0, pid = mundo('torre'); luta.semente(12)
    pede = [(['ar', 'miúdo', 'escondido', 'leva o som'], {}), (['fogo', 'médio', 'frio', 'aquece a sala'], {}), (['ar', 'grande', 'pergunta ao vento o que passou'], {}), (['ferro', 'médio', 'o ferro cede'], {}), (['luz', 'miúdo', 'fala', 'o rosto dele se ilumina'], {}), (['ar', 'grande', 'neblina', 'o ar engrossa'], {})]
    for robo in (True, False):
        E = copy.deepcopy(E0); p = E['gente'][pid]; a = mercado.prata_do_mundo(E), oficio.materia_do_mundo(E)
        for d in range(dias):
            for b in range(3):
                descansa(E, pid)
                if robo:
                    x = quieto(improviso.comando, E, pid, *pede[(3 * d + b) % len(pede)]); x = quieto(improviso.comando, E, pid, ['rola'], {}); feitos += 1; certos += 'DEU CERTO' in x
                    if (d, b) == (1, 1): R['o quarto do dia é recusado'] = 'até amanhã' in _quarto(E, pid)      # (a primeira manhã, a madrugada e a manhã do segundo dia, e o entardecer dele)
                    for it in E['itens']['itens'].values():
                        if it.get('dono') == pid and it.get('tipo') == 'foco' and it['dur'][0] < 2: it['dur'][0] = it['dur'][1]      # (a prova conserta o foco: o que se mede é o mundo, não a varinha)
                quieto(ato.esperar, E, pid, 2)
            E['turno']['dados'] = []; E['turno']['notas'] = []
        fim.append((mercado.prata_do_mundo(E), oficio.materia_do_mundo(E))); R['o estado inteiro' + (' (o que improvisa)' if robo else '')] = not estado.valida(E)
    R[f'a prata do mundo: {fim[0][0]} e {fim[1][0]}'] = fim[0][0] == fim[1][0]; R['a matéria do mundo é a mesma'] = fim[0][1] == fim[1][1]; return _fim('IM5 UM ANO DE ROBÔ' if dias == M.ANO else 'IM5 UM MÊS DE ROBÔ (o ano inteiro com N de 300)', R, f'{dias} dias, {feitos} improvisos, {certos} deram certo')


def _quarto(E, pid):
    F = copy.deepcopy(E); F['relogio']['bloco'] = min(5, F['relogio']['bloco'] + 1); return recusa(improviso.comando, F, pid, ['ar', 'miúdo', 'sopra'], {}) or ''


def im6():
    R = {}; E, pid = mundo('druida', feiticos=['seta']); tem = lambda: improviso.de_pe(E, E['gente'][pid]) is not None
    with ceu_de('chuva'):
        ganho(E, pid, 'neblina', 0); S, t = abre(E, pid); R['a neblina, no lugar da chuva, por duas rodadas'] = S['tempo'] == ['neblina'] and S['ceu']['ate'] == 2 and not tem() and any('improvisou, e a luta começa com a neblina' in x for x in S['avisos'])
        R['a chuva segue sendo o céu do verde'] = S['ceu']['trad'] == 'verde'; S, t = abre(E, pid); R['uma vez só: a outra luta tem a chuva'] = S['tempo'] == ['chuva']
        ganho(E, pid, 'limpo', 0); S, t = abre(E, pid); R['o céu limpo tira a chuva'] = S['tempo'] == [] and not tem(); ganho(E, pid, 'lama', 0); S, t = abre(E, pid, 'perto'); R['a lama, de perto, da 2ª rodada'] = S['tempo'] == [] and S['ceu']['de'] == 2; ganho(E, pid, 'lama', 0); S, t = abre(E, pid); R['a lama, de longe, desde o começo'] = S['tempo'] == ['lama']
    E['relogio']['bloco'] = 5
    with ceu_de('limpo'):
        ganho(E, pid, 'luz', 0); S, t = abre(E, pid); R['a luz tira o escuro da noite'] = S['tempo'] == [] and not tem(); S, t = abre(E, pid); R['só dessa luta'] = S['tempo'] == ['escuro']; E['relogio']['bloco'] = 3; ganho(E, pid, 'luz', 0); S, t = abre(E, pid); R['a luz numa luta de dia não se gasta'] = S['tempo'] == [] and tem() and 'fez' not in S['ceu']; ganho(E, pid, 'limpo', 0); S, t = abre(E, pid); R['nem o céu limpo, com o céu limpo'] = tem(); marca(E, pid, improviso=None); E['relogio']['bloco'] = 5
        ganho(E, pid, 'neblina', 0); S, t = abre(E, pid, masmorra=next(k for k, l in E['lugares'].items() if l.get('tipo') == 'masmorra'), tempo=['escuro']); R['e vale na masmorra'] = sorted(S['tempo']) == ['escuro', 'neblina']
    marca(E, pid, improviso=dict(t=estado.agora(E) - 2, para='luz', soma=0, coisa='luz')); S, t = abre(E, pid, teto=True); R['o que venceu não vale'] = S['tempo'] == ['escuro']; R['o estado inteiro'] = not estado.valida(E)
    # (a conferência) com o bicho à frente, "a próxima luta" é a dele: o que já é assim no bloco em que ele apareceu se recusa sem gastar, e o que não é se deixa fazer
    E, pid = mundo('torre'); lug = E['gente'][pid]['lugar']
    for bl, antes, agora, coisa, para, diz in ((2, 'chuva', 'limpo', 'ar', 'limpo', None), (2, 'limpo', 'chuva', 'ar', 'limpo', 'já está limpo'), (1, 'limpo', 'limpo', 'luz', 'luz', None), (5, 'limpo', 'limpo', 'luz', 'luz', 'não é no escuro'), (2, 'neblina', 'limpo', 'ar', 'neblina', 'já está neblina'), (2, 'limpo', 'neblina', 'ar', 'neblina', None)):
        F = copy.deepcopy(E); F['relogio']['bloco'] = bl; ag = estado.agora(F); marca(F, pid, caca=dict(fase='encontro', ermo=lug, casa=lug))
        with ceu_de(lambda t: antes if t == ag - 1 else agora): r = recusa(improviso.comando, F, pid, [coisa, 'grande', para, 'muda o ar'], {})
        R[f'no encontro, {para}: a luta dele tem {antes}, agora {agora}, bloco {bl}'] = r is None if diz is None else diz in (r or '')
    with ceu_de('neblina'): R['e sem encontro, a neblina na neblina também se recusa'] = 'já está neblina' in (recusa(improviso.comando, E, pid, ['ar', 'grande', 'neblina', 'muda o ar'], {}) or '')
    return _fim('IM6 A PRÓXIMA LUTA', R)


def im7():
    R = {}; E, pid = mundo('torre'); p = E['gente'][pid]; v = improviso.voce(E); R['uma linha, com o que mexe e quantos hoje'] = len(v) == 1 and 'mexe em fogo, luz, ferro e ar' in v[0] and 'restam 3 de 3 hoje' in v[0] and '`magia_mundo.py improviso`' in v[0]
    ganho(E, pid, 'gazua'); R['o que está de pé, e até quando'] = '+6 na próxima fechadura' in improviso.voce(E)[0] and 'até o fim da tarde' in improviso.voce(E)[0]; marca(E, pid, improviso=None, retrochoque=estado.agora(E)); R['o retrochoque também'] = '−4 no próximo teste da cena' in improviso.voce(E)[0]; marca(E, pid, retrochoque=None)
    luta.semente(5); pos = ['ar', 'grande', 'quem passou por aqui de noite']
    for _ in range(9):
        marca(E, pid, improvisou=None, retrochoque=None); descansa(E, pid); quieto(improviso.comando, E, pid, pos, {}); x = quieto(improviso.comando, E, pid, ['rola'], {})
        if 'DEU CERTO' in x: break
    nota = [y for y in E['turno']['notas'] if 'UMA VERDADE' in y]; R['a verdade é nota só do Mestre'] = len(nota) == 1 and nota[0].startswith('(só o Mestre)') and 'quem passou por aqui de noite' in nota[0]; R['e não deixa ganho de pé'] = improviso.de_pe(E, eu(E)) is None and 'VERDADE' not in improviso.voce(E)[0]
    F, a = mundo('bruxa'); outro = next(k for k, q in F['gente'].items() if k != a and q['estado'] == 'vivo'); nm = F['gente'][outro]['nome']; x = quieto(improviso.comando, F, a, ['sangue', 'grande', 'de quem é este sangue'], {'contra': outro}).split('\n'); so = [l for l in x if '(só o Mestre)' in l]
    R['(a conferência) o nome de quem esconde só sai na linha do Mestre'] = len(so) == 1 and nm in so[0] and not any(nm in l for l in x if l not in so) and any('contra 37 (é o que alguém esconde)' in l for l in x)
    # a pergunta do turno: a opção "(magia)" que o jogador escolheu rola direto, uma vez, com a chance que ele leu
    marca(E, pid, improvisou=None, retrochoque=None); descansa(E, pid); pos = ['ar', 'médio', 'escondido', 'leva o som dos passos']; x = quieto(improviso.comando, E, pid, pos + ['rola'], {}); R['sem a escolha, o "rola" só mostra'] = 'NADA ROLOU' in x and improviso._usos(E, eu(E)) == 0; E['turno'].pop('improviso_visto'); E['turno']['respondidas'] = [dict(n=1, texto='E agora?', cod='c', opcao='(magia) leva o som dos passos')]; x = quieto(improviso.comando, E, pid, pos + ['rola'], {}); R['nem com a opção que não dizia a chance'] = 'NADA ROLOU' in x
    opc = re.search(r'para a pergunta: (.*)', x).group(1); R['a opção pronta para a pergunta'] = opc.startswith('(magia) leva o som dos passos: 2 de Mana, ') and opc.endswith('% de dar certo'); E['turno'].pop('improviso_visto'); E['turno']['respondidas'] = [dict(n=1, texto='E agora?', cod='c', opcao=opc)]
    F = copy.deepcopy(E); x = quieto(improviso.comando, E, pid, pos + ['rola'], {}); R['com a escolha, rola'] = '#' in x and improviso._usos(E, eu(E)) == 1; marca(E, pid, improvisou=None); E['turno'].pop('improviso_visto', None); x = quieto(improviso.comando, E, pid, pos + ['rola'], {}); R['a mesma escolha não vale por dois'] = 'NADA ROLOU' in x
    F['gente'][pid]['corpo'].update(sono=9, cansaco=9); x = quieto(improviso.comando, F, pid, pos + ['rola'], {}); R['se a chance caiu desde a pergunta, volta à mesa'] = 'agora é menor' in x and improviso._usos(F, F['gente'][pid]) == 0
    quieto(improviso.comando, F, pid, pos, {}); descansa(F, pid); x = quieto(improviso.comando, F, pid, ['rola'], {}); R['e se mudou depois de mostrada, também'] = 'A CONTA MUDOU' in x and improviso._usos(F, F['gente'][pid]) == 0
    # o companheiro: o que é da cena conta no dia do personagem
    o = next(k for k, q in E['gente'].items() if k != pid and q.get('lugar') == eu(E)['lugar'] and q['estado'] == 'vivo' and not estado.fora(E, k) and isinstance(q.get('atributos'), dict)); q = E['gente'][o]; q.update(tradicao='arcano', feiticos=['seta']); q['corpo'] = dict(fome=0, sono=0, cansaco=0); q['atributos']['Afinidade'] = 95
    q['mana'] = estado.mana_max(q); marca(E, pid, improvisou=None, improviso=None); marca(E, o, improvisou=None); s = improviso._pedido(E, o, ['ar', 'grande', 'pergunta o que houve'], {}); R['a verdade que o companheiro tira conta no dia do personagem'] = s['recebe'] == [o, pid]
    s = improviso._pedido(E, o, ['ar', 'miúdo', 'ajuda a si'], {}); R['o miúdo dele, não'] = s['recebe'] == [o]; s = improviso._pedido(E, o, ['ar', 'médio', 'escondido', 'leva o som dos dois'], {'em': pid}); R['o médio que ele faz no personagem, sim'] = s['recebe'] == [o, pid] and s['em'] == pid
    luta.semente(4)
    for _ in range(12):
        marca(E, pid, improvisou=None, improviso=None); marca(E, o, improvisou=None, retrochoque=None); q = E['gente'][o]; q['mana'] = estado.mana_max(q); quieto(improviso.comando, E, o, ['ar', 'médio', 'escondido', 'leva o som dos dois'], {'em': pid}); x = quieto(improviso.comando, E, o, ['rola'], {})
        if 'DEU CERTO' in x: break
    v = improviso.voce(E)[0]; R['e o ganho é do personagem, na MESA dele, contado nos dois'] = '+6 no próximo andar escondido de Prova' in v and 'restam 2 de 3 hoje' in v and improviso._usos(E, E['gente'][o]) == 1 and improviso.de_pe(E, E['gente'][o]) is None
    R['o estado inteiro'] = not estado.valida(E); return _fim('IM7 A MESA E A PERGUNTA', R)


def provas(n=200, so=()):
    out = []
    for nome, f in (('ce1', ce1), ('ce2', ce2), ('ce3', ce3), ('ce4', ce4), ('ce5', ce5), ('ce6', ce6), ('ce7', ce7), ('ce8', lambda: ce8(n)), ('ce9', ce9), ('im1', lambda: im1(n)), ('im2', im2), ('im3', im3), ('im4', im4), ('im5', lambda: im5(n)), ('im6', im6), ('im7', im7)):
        if so and nome not in so: continue
        try: r = f()
        except SystemExit as e: r = (nome.upper(), f'QUEBROU: {e}', False)
        except Exception as e: import traceback; r = (nome.upper(), f'QUEBROU: {type(e).__name__}: {e} · ' + ' · '.join(x.strip()[:160] for x in traceback.format_exc().splitlines()[-5:-1]), False)
        out.append(r); print(f"  {'passa' if r[2] else 'FALHA'}  {r[0]}: {r[1]}", flush=True)
    return out


if __name__ == '__main__':
    try:
        res = provas(int(sys.argv[1]) if len(sys.argv) > 1 and sys.argv[1].isdigit() else 200, [x.lower() for x in sys.argv[1:] if not x.isdigit()])
        print(f"\n{sum(p for _, _, p in res)} de {len(res)} provas passam.")
    finally: shutil.rmtree(_PASTA, ignore_errors=True)
    sys.exit(0 if all(p for _, _, p in res) else 1)
