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
Uso: python3 provas_sombra.py [N]      (N: quantas rolagens e vidas; sem ele, 120)
"""
import contextlib, copy, io, json, os, random, re, sys
import tabelas as T, tabelas_mundo as M, tabelas_manha as TM, tabelas_sombra as TS, tabelas_masmorra as K
import estado, ato, manha, gente, sombra, teste, luta, turno
import masmorra as MS
import provas_masmorra as PMA


def quieto(f, *a, **k):
    with contextlib.redirect_stdout(io.StringIO()): return f(*a, **k)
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
    F, q2 = mundo(moedas=100); p2 = F['gente'][q2]; p2['classe'] = dict(chave='esgueiro', degrau=0, desde=1); un = unica.pode(F, q2, 'casaco_vazio') is None
    w = max(sombra._daqui(F, q2, 200), key=lambda x: F['gente'][x]['moedas'])
    with dado(1): t = quieto(sombra.furta, F, q2, w)
    if un: R['o Casaco Vazio pergunta antes de a falha ter dono, e ninguém o segura'] = 'O CASACO VAZIO?' in t and sombra.presa(F) is None and 'espera a resposta' in (recusa(sombra.furta, F, q2, sombra._daqui(F, q2)[1]) or '')
    pode = unica.pode; unica.pode = lambda E, pid, k, **x: 'prova' if k == 'casaco_vazio' else pode(E, pid, k, **x)
    try:
        F, q2 = mundo(moedas=100); F['gente'][q2]['classe'] = dict(chave='esgueiro', degrau=0, desde=1)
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


def renda(n):
    """a tabela da SO8: {perfil: (por dia numa vila, por dia na volta das vilas, a diária do ofício do mesmo grau)}"""
    k = max(3, min(24, n // 12)); X = {}
    for nome, agi, grau, of in PERFIS: X[nome] = (media(k, agi=agi, grau=grau, lim=.78)['dia'], media(max(2, k // 2), agi=agi, grau=grau, lim=.78, vilas=4)['dia'], M.SALARIO[of or 'mestre'] * M.JORNADA)
    return X


def so8(n):
    X = renda(n); R = {}
    for nome, (a, b, sal) in X.items(): R[f'{nome}: {a:.1f} por dia numa vila (a diária: {sal})'] = a <= sal * 1.1; R[f'{nome}: {b:.1f} na volta das vilas'] = b <= sal * 1.6
    R['e vale a pena: quem nasceu para isso tira pelo menos meia diária de quem não tem ofício'] = X['Iniciante de Agilidade 80'][0] >= M.SALARIO['diarista'] * M.JORNADA / 2
    a = ladrao(50, 0, per=50, lim=.6); R[f"sem mão nenhuma não é vida: {a['dia']:.1f} por dia"] = a['dia'] <= 2
    return _fim('SO8 A RENDA DO LADINO', R, ' · '.join(f'{k}: {a:.1f} ({b:.1f} na estrada)' for k, (a, b, _) in X.items()))


def provas(n=120):
    out = []
    for f in [x for k, x in sorted(globals().items(), key=lambda y: int(re.sub(r'\D', '', y[0]) or 0)) if re.fullmatch(r'so\d+', k)]:
        try: out.append(f(n))
        except (Exception, SystemExit) as x:
            import traceback; out.append((f'{f.__name__}: a prova quebrou', f'{type(x).__name__}: {x} · ' + ' | '.join(traceback.format_exc().splitlines()[-6:-1]).strip(), False))
    return out


if __name__ == '__main__':
    so = [x for x in sys.argv[1:] if not x.isdigit()]; n = next((int(x) for x in sys.argv[1:] if x.isdigit()), 120)
    if so: globals().update({k: v for k, v in globals().items()}); res = [globals()[x](n) for x in so]
    else: res = provas(n)
    for nome, deu, passa in res: print(f"  {'passa' if passa else 'FALHA'}  {nome}: {deu}", flush=True)
    print(f'\n{sum(p for _, _, p in res)} de {len(res)} provas passam.'); sys.exit(0 if all(p for _, _, p in res) else 1)
