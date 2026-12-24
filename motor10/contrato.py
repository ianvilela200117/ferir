#!/usr/bin/env python3
"""contrato.py — MOTOR 10, A ETAPA DO DIA 310: O COLETOR E A ESCOLTA A SOLDO (o pedido do jogador: dois personagens morreram no ermo atrás de matéria Rara, sozinhos).
A matéria Rara tem três caminhos: a feira rara das cidades (mercado.py rara: só prata), a mão própria (Treinado em coleta: tempo) e a gente que se paga para ir junto (prata e risco repartido).

  QUEM SE CONTRATA: quem mora no lugar e tem mão de coleta, de caça ou de arma. A MESA diz quem é, o que sabe e quanto pede ("Quem se contrata aqui").
    Não vai a soldo: quem manda (o senhor, o capitão), o aventureiro que corre a corrida dele, quem está ferido, quem já tem contrato com outro.
  A DIÁRIA: o salário oficial do grau da mão dele (Iniciante: o do aprendiz; Treinado: o do oficial; Mestre: o do mestre), vezes a jornada, vezes o risco do ermo
    vizinho dali (a borda 2, o interior 3, o coração 4). Paga-se adiantado, por 1 a 7 dias: a prata sai de quem paga e entra em quem vai. A prata do mundo fecha.
  ACEITA OU NÃO, PELA OPINIÃO: quem confia em você cobra um quinto a menos; quem desconfia pede o dobro; quem odeia não vai. Não é para sempre: a opinião anda (um presente, um favor),
    e A FALA baixa a diária um passo: `jeito=manso|firme|duro` pede um preço melhor (o teste de fala, em dois passos: `conta` mostra a chance; sem `conta`, rola). O "não" vale no dia,
    e quem se ofende não se contrata até amanhã.
  ESTRANHO NÃO VAI DE GRAÇA: no mundo novo, quem o personagem leva ao ermo ou à masmorra (com=) ou vai a soldo, ou é dos seus: a família, o companheiro, o da mesma guilda, quem faria
    tudo por ele. Na estrada (viagem.py) segue como era.
  O CONTRATADO LUTA JUNTO e tem parte no despojo do que ajudou a matar (como todo mundo que luta até o fim). O COLETOR TIRA PARA VOCÊ: `caca.py coletar BEM ERMO tira=ID`: a trava da mão,
    o atributo, o dado e o treino são dele; a carga é de quem paga.
  O CONTRATO ACABA NA HORA MARCADA (ou com a morte de quem pagou): a saída que não cabe no tempo que falta é recusada antes (renova-se com outro `contrata`). Quem está longe de casa quando acaba volta pela estrada.
    Quem morre a seu serviço fica onde caiu, e a família dele lembra quem o levou.

Uso (o personagem do jogador, ou quem=ID):
  python3 contrato.py ver                                       quem se contrata aqui, o que sabe e quanto pede; quem está a seu soldo
  python3 contrato.py contrata ID [dias=N]                      paga a diária e contrata (é o mesmo que `caca.py contrata ID dias=N`)
  python3 contrato.py contrata ID [dias=N] jeito=firme [conta]  pede um preço melhor (a fala): com `conta`, mostra a chance; sem ela, rola o que foi mostrado, e contrata se ganhou
  python3 contrato.py favor ID [dias=N] "por quê"               SÓ O MESTRE: a cena decidiu que ele vai sem soldo (o contrato fica escrito, de graça)
"""
import math, sys
import tabelas as T
import tabelas_mundo as M
import tabelas_mercado as C
import tabelas_caca as K
import estado

FEM = ['Comum', 'Incomum', 'Rara', 'Épica']


# ---------- ler ----------
def mundo_novo(E): return bool((E.get('mundo') or {}).get('meta'))
def _mao(p, of): m = p.get('maestria'); return m.get(of, 0) if isinstance(m, dict) else 0
def _arma(p):
    """(a arma em que a pessoa tem mais mão, o grau), ou (None, 0)"""
    m = p.get('maestria') if isinstance(p.get('maestria'), dict) else {}
    a = max((k for k in m if k not in M.OFICIOS), key=lambda k: (m[k], k), default=None)
    return (a, m[a]) if a else (None, 0)


def mao(p): return max(_mao(p, 'coleta'), _mao(p, 'caça'), _arma(p)[1])         # a mão que se paga: a melhor entre a coleta, a caça e a arma
def tira_ate(p): return max(c for c in range(M.MATERIA_ATE + 1) if K.coleta_mao(c) <= _mao(p, 'coleta'))      # a categoria mais alta que a mão dele tira


def sabe(p):
    """o que ele sabe, numa frase: a coleta (e até onde tira), a caça, a arma"""
    out = [f"coleta {T.MAESTRIAS.get(_mao(p, 'coleta'), _mao(p, 'coleta'))} (tira até a {FEM[tira_ate(p)]})"] if _mao(p, 'coleta') >= 2 else []
    if _mao(p, 'caça') >= 2: out.append(f"caça {T.MAESTRIAS.get(_mao(p, 'caça'), _mao(p, 'caça'))}")
    a, g = _arma(p)
    return ', '.join(out + ([f"{a} {T.MAESTRIAS.get(g, g)}"] if g >= 2 else []))


def perigo(E, lid):
    """o perigo do pior ermo vizinho deste lugar (0: não há ermo): é o risco que a gente dali põe na diária"""
    import caca
    return max([E['lugares'][e].get('perigo') or 1 for e in caca.ermos(E, lid)] + [0])


def diaria(E, k):
    """a diária cheia de alguém, antes da opinião: o salário por bloco (o maior entre o da mão e o do grau de ofício), vezes a jornada, vezes o risco do ermo de onde ele mora"""
    p = E['gente'][k]; sal = max(M.SALARIO[C.CONTRATO_GRAU.get(mao(p), 'diarista')], M.SALARIO.get(p.get('grau_oficio'), 0)); c = contrato(E, k) or {}
    return sal * M.JORNADA * C.CONTRATO_RISCO[perigo(E, c['casa'] if c.get('casa') in E['lugares'] else p['lugar'])]


def contrato(E, k):
    """o contrato escrito na pessoa (marca.contrato: de, desde, ate, paga, casa), vivo ou vencido, ou None"""
    c = ((E['gente'].get(k) or {}).get('marca') or {}).get('contrato')
    return c if isinstance(c, dict) and c.get('de') in E['gente'] and isinstance(c.get('ate'), int) else None


def vivo(E, k, de=None):
    """o contrato que vale agora (com `de`, se é com esta pessoa), ou None (morto quem pagou, ele está livre)"""
    c = contrato(E, k)
    return c if c and estado.agora(E) < c['ate'] and de in (None, c['de']) and E['gente'][k]['estado'] == 'vivo' == E['gente'][c['de']]['estado'] else None


def de_graca(E, eu, k):
    """por que esta pessoa vai com você sem soldo (é da família, é companheiro, é da mesma guilda, faria tudo por você), ou '' se é estranho"""
    import gente, tabelas_lacos as TL
    p, q = E['gente'][eu], E['gente'][k]
    if (p.get('lacos') or {}).get(k) in TL.FAMILIA + ('cônjuge',) or (q.get('lacos') or {}).get(eu) in TL.FAMILIA + ('cônjuge',): return 'é da sua família'
    if (p.get('lacos') or {}).get(k) in TL.COMPANHEIRO: return 'anda com você'
    if p.get('guilda') and p.get('guilda') == q.get('guilda'): return 'é da sua guilda'
    return 'faria tudo por você' if gente.opiniao(E, k, eu)[0] >= C.CONTRATO_GRACA else ''


def _nao_serve(E, eu, k):
    """por que esta pessoa não se contrata por ninguém (o ofício, a corrida dele, a mão que não tem), ou '' (o ferimento e a opinião são à parte)"""
    q = E['gente'][k]
    if q.get('rival'): return f"{q['nome']} corre a própria corrida: aventureiro não vai a soldo de outro"
    if q.get('papel') in C.CONTRATO_NAO: return f"{q['nome']} não larga o que faz por diária de ermo"
    if mao(q) < 2: return f"{q['nome']} não tem mão de coleta, de caça nem de arma: não é coletor nem escolta"
    c = vivo(E, k)
    return f"{q['nome']} já tem contrato com {E['gente'][c['de']]['nome']}, até o {_quando(c['ate'])}" if c and c['de'] != eu else ''


def _passo(E, eu, k):
    """(o degrau da opinião na escada da diária, ou None se ele odeia você ou é seu inimigo; a opinião)"""
    import gente
    v = gente.opiniao(E, k, eu)[0]; i = next(i for i, (lim, _) in enumerate(C.CONTRATO_OPINIAO) if v <= lim)
    return (i if C.CONTRATO_OPINIAO[i][1] is not None and gente.degrau(E, k, eu)[0] != 'inimigo' else None), v      # (o jogador de guerra) o rancor também conta: o inimigo da escolha da classe ia a soldo de quem o venceu


def _porque_nao(E, eu, k):
    """por que esta pessoa não vai hoje, com os olhos da tela: o ódio, o rancor, a ferida (já contado o descanso em casa que o caderno ainda não acertou: corpo.casa só olha). '' se vai"""
    import gente, corpo
    q = E['gente'][k]; inteiro = estado.pv_max(q) * M.INTEIRO_PV
    if pede(E, eu, k) is None: return 'é seu inimigo' if gente.degrau(E, k, eu)[0] == 'inimigo' else 'odeia você'
    ef = corpo.casa(E, k) if q['feridas'] or q['pv'] < inteiro else []; pv = q['pv'] + sum(x[4] for x in ef if x[:1] == ['pessoa'] and x[2:4] == ['pv', 'soma']); sara = sum(x[:1] == ['ferida'] and x[2] == 'sara' for x in ef)
    return ('ferida' if gente._dela(q) else 'ferido') + ', hoje não' if pv < inteiro or len(q['feridas']) > sara else ''


def pede(E, eu, k, passo=0.0):
    """quanto ele pede por dia a VOCÊ (inteiro), com `passo` ganho na fala (1: o degrau de cima da escada; 0,5: a meio caminho dele); None se não vai"""
    i, _ = _passo(E, eu, k)
    if i is None: return None
    f = C.CONTRATO_OPINIAO; a = f[i][1]; b = f[min(i + 1, len(f) - 1)][1]
    return max(1, math.ceil(round(diaria(E, k) * (a + (b - a) * passo), 6)))


def _quando(ate): return f"Dia {ate // M.BLOCOS_DIA + 1}, {M.BLOCOS[ate % M.BLOCOS_DIA]}"
def _dias(n): return estado.tantos(n, 'dia', 'dias')


# ---------- contratar ----------
def _confere(E, eu, k, dias, o_que='contratar'):
    """as recusas comuns do contrato, antes de qualquer prata ou dado: (quem paga, quem vai, os dias)"""
    import caca
    p = estado.presente(E, eu, o_que); q = E['gente'].get(k) or sys.exit(estado.falta_pessoa(k))
    if k == eu: sys.exit('ninguém se contrata a si mesmo')
    if q['estado'] != 'vivo': sys.exit(f"{q['nome']} {estado.morte_diz(E, q)}")
    if q['lugar'] != p['lugar'] or estado.fora(E, k): sys.exit(f"{q['nome']} não está aqui: contrata-se cara a cara")
    try: n = int(dias)
    except (TypeError, ValueError): n = 0
    if not 1 <= n <= C.CONTRATO_DIAS: sys.exit(f'contrata-se por 1 a {C.CONTRATO_DIAS} dias de cada vez (veio "{dias}")')
    ns = _nao_serve(E, eu, k)
    if ns: sys.exit(ns)
    estado.em_cena(E, k); q = E['gente'][k]
    if q['feridas'] or q['pv'] < estado.pv_max(q) * M.INTEIRO_PV: sys.exit(f"ferido, ninguém vai a soldo para o ermo. {caca.nao_inteiro(E, k)}")      # (o cansaço, não: esse passa em casa, e a mesa avisa na saída)
    return p, q, n


def _assina(E, eu, k, n, preco, tipo='servico', porque=''):
    """o contrato num evento só: a prata muda de bolso e o prazo fica escrito em quem vai (renovar soma os dias ao que falta)"""
    p, q = E['gente'][eu], E['gente'][k]; agora = estado.agora(E); v = vivo(E, k, eu); velho = contrato(E, k) or {}
    c = dict(de=eu, desde=v['desde'] if v else E['relogio']['dia'], ate=(v['ate'] if v else agora) + n * M.BLOCOS_DIA, paga=(v['paga'] if v else 0) + preco, casa=velho.get('casa') or q['lugar'])
    ef = ([['pessoa', eu, 'moedas', 'soma', -preco], ['pessoa', k, 'moedas', 'soma', preco]] if preco else []) + [['pessoa', k, 'marca.contrato', 'poe', c]]
    txt = f"{p['nome']} {'renova o contrato de' if v else 'contrata'} {q['nome']} por {_dias(n)} ({preco} de prata)" if preco else f"{q['nome']} vai com {p['nome']} sem soldo por {_dias(n)}: {porque}"
    estado.aplica(E, tipo, ef, onde=p['lugar'], quem=[eu, k], texto=txt)
    t = f"{txt}, até o {_quando(c['ate'])}. Sabe: {sabe(q)}. Leva-se com `com={k}`"
    return t + (f"; e tira por você com `tira={k}` (`caca.py coletar BEM ERMO tira={k}`)." if _mao(q, 'coleta') >= 2 else '.')


def _sem_prata(p, q, preco, n):
    if p['moedas'] < preco: sys.exit(f"{q['nome']} pede {preco} de prata por {_dias(n)}, adiantado, e {p['nome']} tem {p['moedas']}")


def contrata(E, eu, k, dias=1, jeito=None, so_conta=False):
    """contrata um coletor ou uma escolta do lugar por `dias` dias, pela diária que ele pede a esta pessoa. Com `jeito`, o pedido de preço melhor pelo teste de fala (fala.py; dois
    passos: `so_conta` mostra a chance; sem ela, rola): ganhou bem, a diária desce um passo; ganhou por pouco, meio passo; e o contrato se assina na hora. Não ganhou, nada se assina."""
    p, q, n = _confere(E, eu, k, dias); gr = de_graca(E, eu, k)
    if gr: sys.exit(f"{q['nome']} {gr}: vai sem soldo (`com={k}`" + (f", `tira={k}`)" if _mao(q, 'coleta') >= 2 else ')'))
    dia = pede(E, eu, k); surdo = ((p.get('marca') or {}).get('surdo') or {}).get(k) == E['relogio']['dia']
    if dia is None: sys.exit(f"{q['nome']} {'guarda rancor de' if __import__('gente').degrau(E, k, eu)[0] == 'inimigo' else 'odeia'} {p['nome']}: não vai por prata nenhuma, enquanto for assim (" + (f"um presente e o tempo a mudam: `gente.py presente {k} PRATA`)" if __import__('gente')._vale(E) else 'um favor e o tempo a mudam)'))
    if surdo: sys.exit(f"{q['nome']} se ofendeu hoje com {p['nome']}: até amanhã, não há conversa")
    if jeito is None and not so_conta:
        _sem_prata(p, q, dia * n, n); return _assina(E, eu, k, n, dia * n)
    import fala
    meio, bem = pede(E, eu, k, 0.5), pede(E, eu, k, 1.0)
    if bem >= dia: sys.exit(f"{q['nome']} já pede o menor preço que faz ({dia} de prata por dia): não há o que regatear")
    if p['moedas'] < meio * n: sys.exit(f"{q['nome']} pede {dia * n} de prata por {_dias(n)}, adiantado; na fala, passar por pouco ainda sai por {meio * n}, e {p['nome']} tem {p['moedas']}: não dá para regatear o que não se pode pagar")      # (o jogador de ofício) a recusa dizia o preço regateado como se fosse o pedido
    jeito = jeito or 'firme'; chave = f'contrata|{k}|{n}|{jeito}'; como = f'contrato.py contrata {k} dias={n} jeito={jeito} conta'
    if so_conta:
        fala._presentes(E, eu, k, C.CONTRATO_FALA); c = fala.conta(E, eu, k, C.CONTRATO_FALA, jeito, 'negocio')
        return fala.mostra(E, eu, chave, c, fala.diz_conta(E, c) + f"\n  hoje {q['nome']} pede {dia} por dia; passou bem, vai por {bem}; passou por pouco, por {meio}; não passou, não se fala mais em preço hoje")
    nq = len(E['turno']['perguntas'])
    R, txt = fala.pede(E, eu, k, C.CONTRATO_FALA, f"ir ao ermo por menos ({_dias(n)})", jeito, caminho='negocio', chave=chave, como=como)
    if R['faixa'] == 'preco' and len(E['turno']['perguntas']) > nq:      # o preço da vitória por pouco já está dito (o meio passo na diária): a pergunta geral do teste de fala não fica aberta
        E['turno']['perguntas'].pop(); txt = txt.rsplit('\n', 1)[0] + '\n  O preço de ter passado por pouco: ele desce só meio passo na diária.'
    if not R['ganhou']: return txt + f"\n  Nada se assina" + (f": {q['nome']} segue pedindo {dia} por dia." if R['faixa'] == 'nao' else '.')
    return txt + '\n' + _assina(E, eu, k, n, (bem if R['faixa'] == 'bem' else meio) * n)


def favor(E, eu, k, dias, porque):
    """SÓ O MESTRE: a cena decidiu que ele vai sem soldo (deve um favor, quer a mesma coisa): o contrato fica escrito, de graça, com o porquê"""
    if not (porque or '').strip(): sys.exit('diga por que ele vai sem soldo: `contrato.py favor ID dias=N "por quê"`')
    _, _, n = _confere(E, eu, k, dias); return _assina(E, eu, k, n, 0, tipo='mestre', porque=porque)


# ---------- quem vai junto (a caça, a coleta, a descida) ----------
def para_descer(E, eu):
    """quantos dias de contrato pede a descida à masmorra daqui (a ida, um dia lá embaixo e a volta), dito antes da prata: quem pagava um dia só ouvia a recusa na hora de descer"""
    import masmorra as MS
    n = sorted({math.ceil((2 * MS._longe(E, m) + M.BLOCOS_DIA) / M.BLOCOS_DIA) for m in MS.masmorras(E, E['gente'][eu]['lugar'])})
    return '' if not n else f"; para descer à masmorra daqui, {_dias(n[0])}" if len(n) == 1 else f"; para descer às masmorras daqui, de {n[0]} a {_dias(n[-1])}"


def confere(E, pid, com, blocos, tira=None, desce=False):
    """quem o personagem leva ao ermo ou à masmorra: recusa, com a frase e o preço, o estranho sem contrato (só no mundo novo: a vila de prova não tem opinião nem laço), o contrato que
    acaba antes da volta (`blocos`: a ida, o que se faz lá e a volta), e o `tira=` de quem não vai a soldo nem é dos seus. `desce`: na masmorra não há "menos blocos" para escolher"""
    p = E['gente'][pid]
    for c in com:
        q = E['gente'][c]; v = vivo(E, c, pid)
        if v and v['ate'] - estado.agora(E) < blocos and not de_graca(E, pid, c):
            sys.exit(f"o contrato de {q['nome']} acaba no {_quando(v['ate'])}, antes da volta ({estado.tantos(blocos, 'bloco', 'blocos')} fora{', contando um dia lá embaixo' if desce else ''}): renove antes (`caca.py contrata {c} dias={math.ceil((blocos - v['ate'] + estado.agora(E)) / M.BLOCOS_DIA)}`)" + ('' if desce else ' ou saia por menos blocos'))
        if v or not (p.get('jogador') and mundo_novo(E) or c == tira) or de_graca(E, pid, c): continue
        ns = _nao_serve(E, pid, c); dia = pede(E, pid, c)
        sys.exit(f"{q['nome']} não {'tira' if c == tira else 'vai'} de graça" + (f": {ns}" if ns else ', e não vai por prata nenhuma: ' + _porque_nao(E, pid, c) if dia is None else f": pede {dia} de prata por dia (`caca.py contrata {c} dias={math.ceil(blocos / M.BLOCOS_DIA)}`); se o pedido de ir sem soldo se ganhou na fala, SÓ O MESTRE: `contrato.py favor {c} dias=1 \"por quê\"`"))      # (a equipe, MAGIA) o espião, 13: a recusa diz o caminho do pedido ganho


# ---------- a virada: o contrato que acaba ----------
def _volta_dias(E, a, b):
    """os dias de estrada de a até b, pelo caminho mais curto das estradas abertas (sem caminho: uma semana)"""
    import regiao
    try: cam = regiao.caminho(E, a, b)
    except (KeyError, TypeError): cam = None
    return max(1, math.ceil(sum(E['lugares'][e]['longe'] for e, _ in cam) / M.BLOCOS_DIA)) if cam else M.SEMANA


def virada(E):
    """o contrato vencido sai da pessoa (nunca no meio do mato: só depois da volta); quem ficou longe de casa volta pela estrada, e chega no dia que o caminho pede; e quem morreu a soldo
    deixa a memória na família dele"""
    import gente
    hoje = E['relogio']['dia']
    for k in list(E['gente']):
        c = contrato(E, k); q = E['gente'][k]
        if not c: continue
        if q['estado'] != 'vivo':                           # morreu a soldo: a família lembra quem o levou (uma vez)
            ef = [['pessoa', k, 'marca.contrato', 'poe', None]]; de = E['gente'][c['de']]
            if (q.get('morte') or {}).get('dia', 0) <= c['ate'] // M.BLOCOS_DIA + 2 and not c.get('volta'):
                for x in gente.parentes(E, k) if de['estado'] == 'vivo' else []:
                    if x != c['de'] and not E['gente'][x].get('jogador'): ef += gente.lembra(E, x, c['de'], f"levou {q['nome']} a soldo e não o trouxe de volta", C.CONTRATO_LUTO)
            estado.aplica(E, 'servico', ef, onde=(q.get('morte') or {}).get('onde') or q['lugar'], quem=[k], texto=f"o contrato de {q['nome']} acaba com a morte: quem ficou em casa lembra quem o levou" if len(ef) > 1 else f"o contrato de {q['nome']} acaba com a morte")
            continue
        if vivo(E, k) or estado.fora(E, k): continue
        casa = c.get('casa')
        if casa not in E['lugares'] or casa == q['lugar']: estado.aplica(E, 'servico', [['pessoa', k, 'marca.contrato', 'poe', None]], onde=q['lugar'], quem=[k], texto=f"{q['nome']} cumpriu o contrato")
        elif not c.get('volta'):
            d = _volta_dias(E, q['lugar'], casa); estado.aplica(E, 'servico', [['pessoa', k, 'marca.contrato', 'poe', dict(c, volta=hoje + d)]], onde=q['lugar'], quem=[k],
                                                                texto=f"{q['nome']} cumpriu o contrato e volta para casa ({E['lugares'][casa]['nome']}, {_dias(d)} de estrada)")
        elif hoje >= c['volta']: estado.aplica(E, 'servico', [['pessoa', k, 'lugar', 'poe', casa], ['pessoa', k, 'marca.contrato', 'poe', None]], onde=casa, quem=[k], texto=f"{q['nome']} chega em casa, {estado.em(E, casa)}")


# ---------- a mesa ----------
def _a_soldo(E, eu): return [k for k in E['gente'] if vivo(E, k, eu)]
def _linha(E, eu, k):
    q = E['gente'][k]; dia = pede(E, eu, k); i, v = _passo(E, eu, k); nao = _porque_nao(E, eu, k)
    preco = f'não vai: {nao}' if dia is None else f"{dia} por dia" + (f' ({nao})' if nao else '') + (' (desconfia de você: pede o dobro)' if C.CONTRATO_OPINIAO[i][1] > 1 else ' (confia em você: cobra menos)' if C.CONTRATO_OPINIAO[i][1] < 1 else '')
    rr = _raras_de(E, k)
    return f"- {q['nome']} [`{k}`], nível {q['nivel']}: {sabe(q)} · {preco}" + (f' · {rr}' if rr else '')      # (o jogador de ofício) a chance de quem tira vai à mesa antes da prata


def lista(E, eu):
    """quem se contrata no lugar onde a pessoa está, os coletores de mão mais alta antes, depois a escolta pela mão e pelo nível; quem hoje não vai (a ferida, o rancor) fica no fim da lista"""
    lid = E['gente'][eu]['lugar']
    ks = [k for k, q in E['gente'].items() if k != eu and q['estado'] == 'vivo' and q['lugar'] == lid and not q.get('jogador') and not estado.fora(E, k) and not vivo(E, k) and not _nao_serve(E, eu, k) and not de_graca(E, eu, k)]
    return sorted(ks, key=lambda k: (bool(_porque_nao(E, eu, k)), -(_mao(E['gente'][k], 'coleta') >= C.COLETOR_MAO), -mao(E['gente'][k]), -E['gente'][k]['nivel'], k))


def coletor_mais_perto(E, eu):
    """o coletor Treinado que se contrata mais perto daqui, fora deste lugar: (os dias de estrada, o id), ou None (o jogador não procura às cegas: a fama de quem tira a Rara corre)"""
    import regiao
    S = regiao.saltos(E, E['gente'][eu]['lugar'])
    ks = [k for k, q in E['gente'].items() if k != eu and q['estado'] == 'vivo' and _mao(q, 'coleta') >= C.COLETOR_MAO and S.get(q['lugar'], 0) > 0 and not estado.fora(E, k) and not vivo(E, k) and not _nao_serve(E, eu, k)]
    bom = [k for k in ks if any(x and x[3] >= C.COLETOR_SERVE for x in (ida(E, k, M.materia(n, C.FEIRA_RARA_CAT)) for n in C.BASE_MATERIA))]      # (o jogador de ofício) o mais perto que de fato a tira: a mesa mandava ao que acerta 1 bloco em 10
    return min(((_volta_dias(E, E['gente'][eu]['lugar'], E['gente'][k]['lugar']), S[E['gente'][k]['lugar']], k) for k in bom or ks), default=None)


def _curta(E, eu, k):
    """a pessoa que se contrata, em meia linha (a MESA tem de caber): quem é, o que sabe, quanto pede"""
    q = E['gente'][k]; dia = pede(E, eu, k); nao = _porque_nao(E, eu, k); rr = _raras_de(E, k)
    return f"{q['nome']} [`{k}`], nível {q['nivel']}, {sabe(q)}, " + (f'não vai: {nao}' if nao else f'{dia} por dia' + (f' ({rr})' if rr else ''))


def ida(E, k, bem):
    """(o jogador de ofício) o que UM DIA a soldo deste coletor rende da matéria `bem`: (as unidades em média, o ermo, os blocos de coleta que cabem no dia, a chance por bloco), do ermo vizinho
    do lugar onde ele mora que mais rende, ou None. Nada rola"""
    import caca
    q = E['gente'][k]; m = []
    for e in caca.ermos(E, q['lugar']):
        if bem not in caca.coleta_teto(E, e): continue
        n = min(caca.K.COLETA_MAX, M.BLOCOS_DIA - 2 * caca.longe(E, e)); c, r = caca.coleta_conta(E, k, e, bem, inteiro=True)
        if n >= 1 and c > 0: m.append((r * n, e, n, c))
    return max(m, default=None)


def _raras_de(E, k, so=None):
    """a matéria Rara que este coletor alcança, em palavras ("metal Raro: 36% por bloco nos Penhascos das Águas, a 2 blocos"), ou ''"""
    import caca
    if _mao(E['gente'][k], 'coleta') < C.COLETOR_MAO: return ''
    out = [(estado.nome_bem(b), ida(E, k, b)) for b in ([so] if so else [M.materia(n, C.FEIRA_RARA_CAT) for n in C.BASE_MATERIA])]
    return ', '.join(f"{n}: {x[3]:.0%} por bloco {estado.em(E, x[1])}, a {estado.tantos(caca.longe(E, x[1]), 'bloco')}" for n, x in out if x)


def de_onde(E, eu, bem):
    """(o jogador de ofício) DE ONDE VEM a matéria Rara que falta: a feira rara mais perto, e o coletor a soldo em que cada unidade sai mais barata, com os dias e o preço. A tela da obra pedia
    a matéria sem dizer onde se acha. '' se não é Rara ou o mundo não a tem. Só o que corre de boca em boca: o lugar, a distância, a paga do coletor e o que um dia com ele rende"""
    import mercado
    if M.le_materia(bem)[1] != C.FEIRA_RARA_CAT or not mundo_novo(E): return ''
    aqui = E['gente'][eu]['lugar']; out = []; longe_ = lambda l: 0 if l == aqui else _volta_dias(E, aqui, l); onde = lambda l: 'aqui' if l == aqui else f"{estado.em(E, l)} ({_dias(longe_(l))} de estrada)"
    fs = [l for l, x in E['lugares'].items() if x.get('feira_rara')]
    if fs:
        f = min(fs, key=lambda l: (longe_(l), l)); q = int(E['lugares'][f]['estoque'].get(bem, 0))
        out.append(f"a feira rara {onde(f)}" + (f": a primeira custa {mercado.custa(E, f, bem, 1, eu)}, há {q}" if f == aqui and q else ': hoje não há' if f == aqui else f", a perto de {round(mercado.custa(E, f, bem, 1, eu) if q else mercado._base(bem) * 2, -1):.0f} de prata cada"))
    ks = [(d / x[0], longe_(E['gente'][k]['lugar']), k, d, x) for k, q in E['gente'].items() if k != eu and q['estado'] == 'vivo' and _mao(q, 'coleta') >= C.COLETOR_MAO and not estado.fora(E, k) and not vivo(E, k) and not _nao_serve(E, eu, k)
          for d, x in [(pede(E, eu, k), ida(E, k, bem))] if d is not None and x]
    if ks:
        _, _, k, d, x = min(ks); q = E['gente'][k]
        out.append(f"ou com quem tira: {q['nome']} [`{k}`], {onde(q['lugar'])}, por {d} ao dia: um dia {estado.em(E, x[1])} são {estado.tantos(x[2], 'bloco')} a {x[3]:.0%}, perto de {f'{x[0]:.1f}'.replace('.', ',')} de {estado.nome_bem(bem)}")
    return ('De onde vem o ' if M.le_materia(bem)[0] in ('metal', 'couro', 'osso') else 'De onde vem a ') + estado.nome_bem(bem) + ': ' + '; '.join(out) + '.' if out else ''


def _papel_diz(q, sem=None):
    """o papel como se diz de quem o tem: a mineira, a lenhadora (tabelas_regiao.PAPEL_ELA, pelo nome: gente._dela). Saía "Inês, mineiro"."""
    import gente, tabelas_regiao as R
    pap = q.get('papel') or sem; return R.PAPEL_ELA.get(pap, pap) if gente._dela(q) else pap


def _onde_diz(E, eu, k):
    """(o jogador de guerra) o contratado que ficou noutra vila: a mesa dizia "a seu soldo" como se ele estivesse ali; e, ao lado de quem paga, com que palavra se leva"""
    a, b = E['gente'][k]['lugar'], E['gente'][eu]['lugar']; return f" · leva-se com `com={k}`" if a == b else f" · ficou {estado.em(E, a)}"


def _linhas(E, eu, teto=None):
    """as linhas do contrato: com `teto` (a MESA), uma linha só com os primeiros; sem ele (`contrato.py ver`), uma por pessoa"""
    L = [f"**A seu soldo:** {E['gente'][k]['nome']} [`{k}`] até o {_quando(vivo(E, k, eu)['ate'])} ({sabe(E['gente'][k])}){_onde_diz(E, eu, k)}" for k in _a_soldo(E, eu)]
    ks = lista(E, eu)
    if ks and teto: L.append('**Quem se contrata aqui** (`caca.py contrata ID dias=N`' + para_descer(E, eu) + (f'; todos os {len(ks)}: `contrato.py ver`' if len(ks) > teto else '') + '): ' + ' · '.join(_curta(E, eu, k) for k in ks[:teto]))
    elif ks:
        L.append('**Quem se contrata aqui** (a prata adiantada; o estranho não vai de graça ao ermo): `caca.py contrata ID dias=N`' + para_descer(E, eu) + '; por menos, com a fala: `jeito=firme conta`')
        L += [_linha(E, eu, k) for k in ks]
    if not any(_mao(E['gente'][k], 'coleta') >= C.COLETOR_MAO for k in [eu] + ks + _a_soldo(E, eu)):      # ninguém aqui tira a Rara: a mesa diz onde mora o mais perto
        m = coletor_mais_perto(E, eu)
        if m: L.append(f"Quem tira a Rara, aqui não há: o mais perto é {E['gente'][m[2]]['nome']} [`{m[2]}`], {_papel_diz(E['gente'][m[2]], 'gente da terra')}, {estado.em(E, E['gente'][m[2]]['lugar'])} ({_dias(m[0])} de estrada" + (f'; {_raras_de(E, m[2])}' if _raras_de(E, m[2]) else '') + ').')
    return L


def mesa(E):
    """as linhas do contrato para a MESA.md: quem está a seu soldo, e quem se contrata aqui, por quanto, e o que sabe (só no mundo novo)"""
    eu = estado.eu(E)
    if not eu or not mundo_novo(E) or E['gente'][eu]['estado'] != 'vivo' or estado.fora(E, eu): return []
    return _linhas(E, eu, 2 if __import__('explica').sabe(E, eu, 'servicos') else C.CONTRATO_MESA)      # (as pequenas coisas) da segunda MESA em diante, dois nomes e a conta


def retomar(E):
    """a linha do contrato para o RETOMAR.md: quem está a soldo do personagem, e até quando"""
    eu = estado.eu(E)
    ks = _a_soldo(E, eu) if eu else []
    return ['**A soldo:** ' + ' · '.join(f"{E['gente'][k]['nome']} [`{k}`], até o {_quando(vivo(E, k, eu)['ate'])}" for k in ks)] if ks else []


def ver(E, eu):
    if estado.fora(E, eu): return _linhas(E, eu)[:len(_a_soldo(E, eu))] or [f"{E['gente'][eu]['nome']} está fora: contrata-se no lugar onde mora gente"]
    return _linhas(E, eu) or [f"Ninguém {estado.em(E, E['gente'][eu]['lugar'])} se contrata para o ermo."]


# ---------- os coletores Treinados do mundo, e a entrada no save ----------
def _perto(E, lid, bem):
    """(quantas estradas, quantos blocos de ida) deste lugar até o ermo mais perto que dá esta matéria, ou None se o mundo não a tem"""
    import caca, regiao
    S = regiao.saltos(E, lid); alvo = [(S[v], caca.longe(E, e)) for e, l in E['lugares'].items() if bem in caca.coleta_teto(E, e) for v in l.get('vizinhos') or [] if v in S]
    return min(alvo) if alvo else None


def efeitos_coletores(E):
    """OS COLETORES TREINADOS (sem aplicar nada): [(os efeitos, o texto)]. Dos que já vivem no mundo, os que moram mais perto da matéria Rara do ofício deles passam a ter mão de Treinado
    (tabelas_mercado.COLETORES: 2 mineiros, 1 lenhador, 1 ervateiro). Quem já é Treinado conta. Sem ninguém do papel, serve quem tem mão de coleta e mora perto."""
    import talento
    out = []; ja = set()
    for papel, nome, quantos in C.COLETORES:
        bem = M.materia(nome, C.FEIRA_RARA_CAT); at = K.COLETA[nome]['atributo']; ops = []
        for k, q in E['gente'].items():
            if q['estado'] != 'vivo' or q.get('jogador') or q.get('rival') or k in ja or q.get('papel') in C.CONTRATO_NAO or _mao(q, 'coleta') < 2 or talento.teto(q, 'coleta') < C.COLETOR_MAO: continue
            d = _perto(E, q['lugar'], bem)
            if d: ops.append((_mao(q, 'coleta') < C.COLETOR_MAO, q.get('papel') != papel, d, -q['atributos'][at], k))      # quem já é Treinado vem primeiro: ele conta, e a segunda entrada não acha o que fazer
        for *_, k in sorted(ops)[:quantos]:
            q = E['gente'][k]; ja.add(k)
            if _mao(q, 'coleta') >= C.COLETOR_MAO: continue
            bl = talento.pede(q, 'coleta', K.COLETA_BLOCOS, C.COLETOR_MAO) or K.COLETA_BLOCOS[C.COLETOR_MAO]
            out.append(([['pessoa', k, 'maestria.coleta', 'poe', C.COLETOR_MAO], ['pessoa', k, 'treino.coleta', 'poe', max(bl, (q.get('treino') or {}).get('coleta', 0))]],
                        f"{q['nome']}, {_papel_diz(q)} {estado.de(E, q['lugar'])}, tem mão de Treinado em coleta: tira a matéria Rara"))
    return out


def efeitos_entrada_materia(E):
    """A ENTRADA DA MATÉRIA NO SAVE (a etapa do Dia 310), sem aplicar nada: a lista [(o tipo do evento, os efeitos, o texto)] que o `etapa310.py entrada` aplica, na ordem. Põe a feira rara
    na capital e nas cidades, e a mão de Treinado em dois mineiros, um lenhador e um ervateiro que já vivem no mundo. A prata não mexe, ninguém nasce. Rodar de novo devolve lista vazia
    (o que já entrou não entra outra vez); a recusa da segunda entrada é de quem chama (o marco `entrada/310`)."""
    import mercado
    out = []
    for lid in E['lugares']:
        ef = mercado.efeitos_rara(E, lid)
        if ef: out.append(('mestre', ef, mercado.rara_diz(E, lid, ef)))
    return out + [('mestre', ef, txt) for ef, txt in efeitos_coletores(E)]


# ---------- a linha de comando ----------
def comando(E, eu, pos, op):
    """`contrata ID` e `favor ID` (de contrato.py e de caca.py): devolve o texto"""
    if len(pos) < 2: sys.exit(f'diga quem: `{pos[0]} ID dias=1` (`contrato.py ver` diz quem se contrata aqui, e por quanto)')
    if pos[0] == 'favor': return favor(E, eu, pos[1], op.get('dias', 1), ' '.join(pos[2:]))
    return contrata(E, eu, pos[1], op.get('dias', 1), op.get('jeito'), 'conta' in pos[2:])


def main(a=None):
    a = sys.argv[1:] if a is None else list(a)
    op = dict(x.split('=', 1) for x in a if '=' in x and ' ' not in x.split('=', 1)[0]); pos = [x for x in a if not ('=' in x and ' ' not in x.split('=', 1)[0])]
    if not pos or pos[0] not in ('ver', 'contrata', 'favor'): print(__doc__); return
    pos = __import__('sombra').palavras('contrato', pos, op)      # (o que sobra) a palavra e a opção que o comando não conhece recusam aqui: tabelas_palavras.py
    E = estado.carrega(); eu = op.get('quem') or estado.eu(E)
    if eu not in E['gente']: sys.exit(estado.falta_pessoa(eu))
    if pos[0] == 'ver': print('\n'.join(ver(E, eu))); return
    out = comando(E, eu, pos, op); estado.grava(E); print(out)


if __name__ == '__main__':
    import signal; hasattr(signal, 'SIGPIPE') and signal.signal(signal.SIGPIPE, signal.SIG_DFL)
    main()
