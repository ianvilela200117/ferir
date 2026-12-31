#!/usr/bin/env python3
"""duelo.py — MOTOR 10, O DUELO A PRIMEIRO SANGUE. Dois se medem na praça, diante de quem quiser ver: acaba quando um chega à metade do PV, cai ou baixa a arma, e ninguém morre. O que se perde é a aposta, o nome e uma ferida de verdade.

POR QUE EXISTE: sem ele, quem quer mostrar a técnica nova tem de matar alguém. O duelo é a luta curta, com nome do outro lado e preço dito antes: dá marca às técnicas, experiência e fama como uma luta pequena, e nunca o
feito grande (a dureza para em 2; na missão da classe, em 3). Quem assiste aprende o jeito de quem venceu, e 1 em cada 10 não segura a mão quando o sangue esquenta: a fama dele avisa antes, e a luta para e pergunta.

  O DESAFIO CHEGA pela caixa (`caixa.py`): alguém com MOTIVO (a rixa, a mesma classe, a inveja da fama: `motivo`), do lugar ou de até duas estradas de distância, de força parecida (a chance é MEDIDA em duelos de ensaio, com dado à parte): a) aceito · b) aceito e aposto a arma contra a técnica dele · c) recuso
  python3 ato.py duelo                              quem aceita um duelo aqui: a arma, o que dizem dele, a sua chance; e o duelo já marcado
  python3 ato.py duelo NOME                         abre o duelo marcado com ele; ou, uma vez a cada 28 dias em cada lugar, VOCÊ desafia (sem aposta: só pela fama)
  python3 ato.py duelo NOME aposta=40               ... por 40 de prata de cada lado
  python3 ato.py duelo NOME aposta=ITEM             ... a sua peça contra uma dele que valha perto disso (ou contra o que ela vale, em prata)
  python3 ato.py duelo NOME aposta=tecnica          ... a arma (ou o foco) que você tem na mão contra o jeito da técnica dele (vencida, o `habilidade.py copia` abre sem ter de vê-la três vezes)
  python3 ato.py duelo NOME [aposta=...] chance     só a conta: a chance, a aposta, o que ele acha; nada acontece
  Depois a luta corre como toda luta (`ato.py luta roda ARQ "Nome: ordem"`). Se ele não segura a mão, ela para: `Nome: parar` ou `Nome: seguir`.
  python3 duelo.py entrada                          SÓ O MESTRE: põe a frente num save que já passou pela entrada da etapa

A LUTA NÃO MUDA PARA QUEM NÃO DUELA: os ganchos do luta.py só acordam com S['duelo']. O estado fica em duas marcas do personagem: marca.duelo = {prox, seguidas, quem (os últimos que desafiaram), lugares {LUGAR: o dia em que ele pode desafiar de novo ali},
conta {venceu, perdeu, empate}, fim [os três últimos, numa linha]}, e marca.duelo_marcado = {com, lugar, ate, aposta} (só a letra da caixa a põe: por isso é outra marca). Quem veio de fora traz marca.duelo_casa = {casa, volta}."""
import copy, json, os, sys, zlib
import tabelas as T
import tabelas_mundo as M
import tabelas_duelo as X
import estado

MARCO = 'entrada/duelo'


def vale(E): return ((E.get('mundo') or {}).get('oculto') or {}).get(MARCO) is not None      # sem o marco, o desafio não chega e ninguém volta: o save de antes segue como era
def _dia(E): return E['relogio']['dia']
def _vivo(E, k): p = E['gente'].get(k) if isinstance(k, str) else None; return p if isinstance(p, dict) and p.get('estado') == 'vivo' else None
def _m(E, pid): x = (E['gente'][pid].get('marca') or {}).get('duelo'); return x if isinstance(x, dict) else {}
def _poe(pid, m): return ['pessoa', pid, 'marca.duelo', 'poe', m]
def _aberto(E, pid): x = (E['gente'][pid].get('marca') or {}).get('duelo_marcado'); return x if isinstance(x, dict) else None
def _marca(pid, a): return ['pessoa', pid, 'marca.duelo_marcado', 'poe', a]
def _nome(E, k): return E['gente'][k]['nome'] if k in E['gente'] else str(k)
def _L(): return sys.modules.get('luta') or __import__('luta')


# ==================== NA LUTA (os ganchos de uma linha do luta.py; tudo só com S['duelo']) ====================
def marca(S, a, b, solto=(), **mais):
    """faz desta luta um duelo entre a (do lado A) e b (do lado B). `solto`: os nomes de quem não segura a mão. A dureza para em DUREZA_MAX: dá marca às técnicas, nunca o feito grande"""
    d0 = dict(S.get('dureza') or {}); S['duelo'] = dict(A=a, B=b, fase='regra', solto=list(solto), resposta=None, perdeu=None, como=None, dureza0=d0, **mais)
    if d0: S['dureza'] = {k: min(X.DUREZA_ELO if mais.get('elo') else X.DUREZA_MAX, v) for k, v in d0.items()}
    if mais.get('piso'): S['duelo']['pv0'] = {f['nome']: f['pv'] for f in _par(S)}      # (com partido) de quanto PV cada um parte
    return S


def _par(S): L = _L(); d = S['duelo']; return L.por_nome(S, d['A']), L.por_nome(S, d['B'])
def _piso(S, f): return ((S['duelo'].get('piso') or {}).get(f['nome'])) or X.FIM_PV      # o partido (a missão da classe): quem dá partido para antes da metade
def _limite(S, f):
    x = _piso(S, f); return int(f['pvmax'] * X.FIM_PV) if x == X.FIM_PV else int(((S['duelo'].get('pv0') or {}).get(f['nome']) or f['pvmax']) - (1 - x) * f['pvmax'])      # (com partido, conta o que ele perde desde o começo da luta)
def _fora(S, f): return f['estado'] != 'pe' or f['pv'] <= _limite(S, f)
def _o_outro(S, f): a, b = _par(S); return b if f is a else a


def cai(S, e):
    """(luta._cai) quem cai num duelo fica caído e firme: ninguém bate em quem caiu, e nenhum golpe mata"""
    d = S['duelo']; L = _L()
    if d['fase'] == 'serio' or e['nome'] not in (d['A'], d['B']): return False
    if e.get('vidros'): L._parte_vidro(S, e)
    e['estado'] = 'caido'; e['pv'] = min(e['pv'], 0); e['morte'] = [3, 0]
    if S.get('magia') and e.get('canaliza'): L.magia.perde(S, e, 'sem teste')
    L.diz(S, f"    ▼ {e['nome']} CAI" + (', com o duelo já acabado: acodem na hora' if d['fase'] == 'fim' else ', e o duelo acaba: ninguém bate em quem caiu')); L._para(S, e, f"{e['nome']} caiu"); L._fim(S)
    return True


def desiste(S, f, conta):
    """(luta._moral) a coragem quebrou: num duelo não se foge pelas costas. Ele baixa a arma, e perdeu"""
    d = S['duelo']; L = _L()
    if d['fase'] != 'regra' or f['nome'] not in (d['A'], d['B']): return False
    f['estado'] = 'rendido'; L.diz(S, f"    {f['nome']} BAIXA A ARMA ({conta})"); L._fim(S)
    return True


def _acaba(S, v, p, como):
    """o fim pela regra: v venceu p (v None: ninguém). Quem baixou a arma volta a estar de pé: não é preso de ninguém"""
    d = S['duelo']; L = _L(); S['fim'] = v['lado'] if v else 'empate'; d.update(venceu=v['nome'] if v else None, perdeu=p['nome'] if p else None, como=como, fase='fim' if d['fase'] != 'ultimo' else 'ultimo')
    S['paradas'] = [x for x in S['paradas'] if 'a meio caminho' not in x]      # (a equipe, leitura) quem já perdeu não está a meio caminho
    for f in _par(S):
        if f['estado'] in ('rendido', 'saiu', 'fugiu'): f['estado'] = 'pe'
    L.diz(S, f"  ✦ O DUELO ACABA: {_porque(S)}. {'Venceu ' + v['nome'] if v else 'Ninguém venceu'}.")
    if S.get('unicas'): L.unica_luta.fim_luta(S)
    return True


def _porque(S):
    """por que acabou, numa frase curta (a mesma no registro, no fim e na notícia)"""
    d = S['duelo']; f = _L().por_nome(S, d.get('perdeu') or '')
    if not f: return 'os dois chegaram à metade no mesmo instante'
    return {'metade': f"{f['nome']} chegou à metade do PV" if _piso(S, f) == X.FIM_PV else f"{f['nome']} perdeu {diz_piso(_piso(S, f))} do PV", 'caiu': f"{f['nome']} caiu", 'rendido': f"{f['nome']} baixou a arma", 'saiu': f"{f['nome']} deixou a praça", 'fugiu': f"{f['nome']} deixou a praça"}[d['como']]


def fim(S):
    """(luta._fim) True: quem diz o fim é a regra do duelo. Quem não segura a mão, de pé diante do outro de pé, não acaba: a luta para e pergunta"""
    d = S['duelo']; L = _L()
    if d['fase'] in ('serio', 'fim'): return False
    if d['fase'] == 'ultimo': return True
    a, b = _par(S)
    if d['fase'] == 'pergunta':                             # o sangue que corre enquanto a luta espera a resposta pode derrubar um: aí não há mais o que perguntar
        if a['estado'] == 'pe' and b['estado'] == 'pe': return True
        p = L.por_nome(S, d['perdeu']); return _acaba(S, _o_outro(S, p), p, d['como'])
    fa, fb = _fora(S, a), _fora(S, b)
    if not fa and not fb: return True
    if fa and fb:
        qa, qb = (x['pv'] / x['pvmax'] if x['estado'] == 'pe' else min(0, x['pv']) / x['pvmax'] - 1 for x in (a, b))
        if qa == qb: return _acaba(S, None, None, None)
        p = a if qa < qb else b
    else: p = a if fa else b
    v = _o_outro(S, p); como = {'pe': 'metade', 'caido': 'caiu'}.get(p['estado'], p['estado']); s = next((x for x in (v, p) if x['nome'] in d['solto']), None)
    if s and v['estado'] == 'pe' and p['estado'] == 'pe':
        d.update(fase='pergunta', perdeu=p['nome'], como=como, passou=s['nome']); L.diz(S, f"  {_porque(S)}, e {'' if s is p else s['nome'] + ' '}NÃO PARA: não segura a mão"); L._para(S, _o_outro(S, s), pergunta(S))
        return True
    return _acaba(S, v, p, como)


def a_meio(S, f):
    """(luta.passo) a parada que a luta de sempre faz na metade e num quarto do PV, o duelo faz a meio caminho de perdê-lo: ele acaba antes daquelas duas. Só para: não rola"""
    lim = _limite(S, f); meio = (f['pvmax'] + lim) / 2
    if S['duelo']['fase'] == 'regra' and f['pv_visto'] >= meio > f['pv'] > lim: _L()._para(S, f, f"{f['nome']} está a meio caminho de perder o duelo (PV {f['pv']}; perde com {lim})")


def _quem_segue(S): d = S['duelo']; return next(x for x in _par(S) if x['nome'] in d['solto'])


def pergunta(S):
    """a pergunta do duelo parado, com as duas respostas e o que cada uma faz"""
    s = _quem_segue(S); o = _o_outro(S, s); venceu = S['duelo']['perdeu'] == s['nome']
    return (f"{s['nome']} não segura a mão. {'Você já venceu pela regra' if venceu else 'Pela regra você já perdeu'}, e o próximo golpe já vem: `{o['nome']}: parar` (você baixa a arma: leva um último golpe, que fere mas não mata; seguram {s['nome']}, e vale a regra) · "
            f"`{o['nome']}: seguir` (daqui em diante é luta de verdade: pode morrer gente, e a aposta é de quem ficar de pé)")


def ordem(S, f, pal):
    """(luta.ordem) True se a ordem era a resposta do duelo. Parado, ele só aceita as duas; correndo, não aceita nenhuma delas"""
    d = S['duelo']; p = pal[0].lower()
    if d['fase'] != 'pergunta':
        if p in ('parar', 'seguir'): sys.exit(f"`{p}` só responde a um duelo parado, e este corre. Para largar o duelo: `{f['nome']}: render`. Nada rolou.")
        return False
    if p not in ('parar', 'seguir') or len(pal) > 1: sys.exit(f"o duelo está parado: {pergunta(S)}. Nada rolou.")
    d['resposta'] = p; return True


def responde(S):
    """(luta.passo) True: este passo foi do duelo parado. Sem resposta, a pergunta volta à mesa e ninguém age; fora da mesa (o ensaio, a prova), quem não responde baixa a arma"""
    d = S['duelo']; L = _L()
    if d['fase'] != 'pergunta' or S['fim']: return False
    s = _quem_segue(S); o = _o_outro(S, s); r = d.get('resposta'); q = pergunta(S)
    if r is None and o.get('controla') and q not in S['paradas']: L._para(S, o, q); return True
    if r == 'seguir':
        d.update(fase='serio', perdeu=None, como=None); import habilidade
        if d['dureza0']: S['dureza'] = {k: max(v, S['dureza'].get(k, 0)) for k, v in habilidade.dureza_luta(S).items()}      # (o jogador de guerra) a dureza é a da luta que sobra: a do começo dava o feito grande a quem já tinha vencido pela regra, sem risco, e só então seguia
        L.diz(S, f"  {o['nome']} não baixa a arma: O DUELO ACABOU, e daqui em diante é luta de verdade")
        return False
    p = L.por_nome(S, d['perdeu']); v = _o_outro(S, p); como = d['como']; d['fase'] = 'ultimo'; w = L.arma_de(S, s)
    L.diz(S, f"  {o['nome']} baixa a arma, e {s['nome']} ainda bate:")
    if s['estado'] == 'pe' and not s['sem_arma'] and (w['distancia'] or L.dist(s, o) <= max(1, w['alcance'])): L.golpe(S, s, o, w, livre='o golpe depois da hora')
    else: L.diz(S, f"  {s['nome']} não alcança {o['nome']}: seguram {s['nome']} a tempo")
    d['fase'] = 'pergunta'; S['fila'] = []; return _acaba(S, v, p, como)


def diz_piso(x): return 'a metade' if x == X.FIM_PV else f'{round(100 * (1 - x))}%'      # quanto do PV se perde até a luta acabar


def quadro(S):
    """(luta.situacao) a linha do duelo no quadro"""
    d = S['duelo']; a, b = _par(S)
    if d['fase'] == 'serio': return 'ERA UM DUELO: agora é luta de verdade. Pode morrer gente, e a aposta é de quem ficar de pé.'
    if d['fase'] == 'pergunta': return f"DUELO PARADO: {_porque(S)}, e {'' if _quem_segue(S)['nome'] == d['perdeu'] else _quem_segue(S)['nome'] + ' '}não segura a mão."
    if d.get('piso'): return f"DUELO a primeiro sangue, com partido: acaba quando {a['nome']} perde {diz_piso(_piso(S, a))} do PV (até {_limite(S, a)}), ou {b['nome']} perde {diz_piso(_piso(S, b))} (até {_limite(S, b)}), ou um dos dois cai, baixa a arma ou deixa a praça (quem sai perde). Ninguém morre."
    return f"DUELO a primeiro sangue: acaba quando um dos dois chega à metade do PV ({a['nome']} {_limite(S, a)}, {b['nome']} {_limite(S, b)}), cai, baixa a arma ou deixa a praça (quem sai perde). Ninguém morre."


def agora(S):
    """(agora.linhas) as ordens do duelo parado, no lugar das de sempre; None se ele corre"""
    if S['duelo']['fase'] != 'pergunta' or S.get('fim'): return None
    o = _o_outro(S, _quem_segue(S))
    return [f"ORDENS DE AGORA, {o['nome']}: só estas duas", f"  `{o['nome']}: parar` baixa a arma: um último golpe, que fere mas não mata, e vale a regra", f"  `{o['nome']}: seguir` luta de verdade, até o fim"] if o.get('controla') else None


def resultado(S):
    """(luta.resultado_diz) o fim do duelo pela regra, numa linha; None na luta que deixou de ser duelo (vale a frase de sempre)"""
    d = S['duelo']
    if d['fase'] == 'serio' or not S['fim']: return None
    L = _L(); R = L.resultado(S); n = R['rodadas']; rod = f"{n} rodada{'s' if n != 1 else ''}"
    if d.get('venceu'): t = f"duelo a primeiro sangue: {d['venceu']} vence {d['perdeu']} em {rod} ({_porque(S)})"
    else: t = f"duelo a primeiro sangue: ninguém vence, em {rod}" + (f" ({_porque(S)})" if S['fim'] == 'empate' and d['fase'] == 'fim' else ' (os dois se cansaram de se medir)')
    if R['feridas']: t += ' · feridas: ' + '; '.join(f"{q} ({' e '.join(p + (', grave' if g else '') for p, g in fs)})" for q, fs in R['feridas'].items())
    if R['quebradas']: t += ' · peças quebradas: ' + ', '.join(R['quebradas'])
    return t


def pela_regra(S): return bool(S.get('duelo')) and S['duelo']['fase'] != 'serio'      # (habilidade._vistas, classe.da_luta) o duelo que acabou como duelo: não abre a cópia de graça, nem fecha classe por prova perdida


# ==================== O ENSAIO (a chance medida, com dado à parte) ====================
def ensaia(A, B, n=X.ENSAIOS, semente=0, piso=None, poe=None):
    """a chance de A (um lutador, estado.lutador) vencer B num duelo, em n duelos corridos de verdade numa cópia, os dois no automático. O dado da luta não anda: o do ensaio é outro, com a semente dita.
    `poe`: o que se põe em cada luta recém-nascida (o céu de agora, no duelo que se abre hoje)"""
    L = _L(); D0 = L.D; v = 0.0
    try:
        L.semente(semente)
        for _ in range(n):
            S = L.nova([copy.deepcopy(A)], [copy.deepcopy(B)], inicio=X.DISTANCIA, quieto=True); marca(S, S['L'][0]['nome'], S['L'][1]['nome'], **({'piso': {S['L'][i]['nome']: x for i, x in enumerate(piso)}} if piso else {})); poe and poe(S); L.corre(S); v += 1 if S['fim'] == 'A' else 0 if S['fim'] == 'B' else 0.5
    finally: L.D = D0
    return v / n


# ==================== QUEM DUELA, E O QUE SE PÕE NA MESA ====================
def solto(E, k): return estado.sorte_fixa(E, f'duelo|mao|{k}').random() < X.MAO_SOLTA      # a mão é da pessoa: a mesma, em qualquer dia. A fama dela avisa antes
def diz_mao(E, k): return X.DIZ_SOLTA if solto(E, k) else X.DIZ_LIMPO


def _campo_duelo(E, p):
    """a classe dele se mede no duelo? (a ficha da classe: campo 'duelo')"""
    import classe
    c = p.get('classe'); f = classe.ficha_de(E, c['chave']) if isinstance(c, dict) and c.get('chave') else None
    return bool(f) and f.get('campo') == 'duelo'


def duela(E, k):
    """vive de arma ou de feitiço de luta, é adulto e tem com que lutar: desafia, e pode ser desafiado"""
    p = _vivo(E, k)
    if not p or p.get('jogador') or (p.get('idade') or 30) < X.IDADE_MIN or p.get('nivel', 0) < X.NIVEL_MIN or p.get('papel') in ('criança', 'aprendiz'): return False
    if ((p.get('marca') or {}).get('desafeto') or {}).get('fim', 0) is None: return False      # quem lhe quer mal não joga pela regra (desafeto.py)
    return bool(estado.pecas(E, k)['arma'] or p.get('feiticos')) and (p.get('papel') in X.PAPEIS or _campo_duelo(E, p))


def _do_personagem(E, pid, k): import gente; return gente._familia(E, pid, k)      # o parente não chama para duelo (mas aceita, se é chamado)
def _em_casa(E, k): import rivais; pl = rivais.plano(E['gente'][k]); return not estado.fora(E, k) and (not pl or pl.get('o_que') in ('descansa', 'caca', 'desafio'))
def _descansado(E, k, inteiro=False):
    """o lutador k como está, ou (`inteiro`) descansado: o PV, a Mana e o fôlego cheios, sem ferida, sem a pena do corpo e sem o que o dia já gastou"""
    p = E['gente'][k]; return estado.lutador(E, k, **(dict(pv=estado.pv_max(p), feridas=[], pena=0, fol_menos=0, mana=estado.mana_max(p), trunfos_gastos=0, hab_dia=[]) if inteiro else {}))


def _com_o_melhor(E, pid):
    """o mundo com o personagem a usar o melhor que ele guarda (a arma, o escudo, o foco, o amuleto e a armadura de categoria maior que a que está em uso, ou o que falta), ou None se não guarda nada melhor.
    Quem mede forças com ele sabe o que ele tem em casa: esconder a espada boa no dia do pedido não rende partido nem adversário mais fraco"""
    I = E['itens']['itens']; eq = estado.pecas(E, pid); novo = {}; serve = estado.modulos('pode_vestir'); USO = dict(arma='arma', escudo='escudo', foco='foco', amuleto='pescoco', armadura='veste')
    veste = [x for x in eq['veste']]
    for it in sorted((x for x in I.values() if x.get('dono') == pid and not x.get('uso') and x.get('tipo') in USO and x['dur'][0] > 0), key=lambda x: (-x['cat'], x['id'])):
        u = USO[it['tipo']]
        if u != 'veste': saem = [novo[u] if u in novo else eq[u]] if (novo.get(u) or eq[u]) else []
        else: saem = [x for x in veste if set(x.get('cobre') or []) & set(it.get('cobre') or [])]
        if any(x['cat'] >= it['cat'] or estado._presa(E, x) for x in saem) or any(m.pode_vestir(E, pid, it['id']) for m in serve): continue
        if u == 'veste': veste = [x for x in veste if x not in saem] + [it]
        else: novo[u] = it
    muda = {x['id']: dict(x, uso=None) for x in eq['veste'] if x not in veste}; muda.update({x['id']: dict(x, uso='veste') for x in veste if not x.get('uso')})
    for u, it in novo.items(): muda.update({eq[u]['id']: dict(eq[u], uso=None)} if eq[u] else {}); muda[it['id']] = dict(it, uso=u)
    return dict(E, itens=dict(E['itens'], itens=dict(I, **muda))) if muda else None


def diz_melhor(E, pid): return ', com o melhor que você guarda em uso' if _com_o_melhor(E, pid) else ''


def chance(E, pid, k, inteiro=False, n=None, piso=None):
    """a chance do personagem num duelo com k, medida (os dois no automático). `inteiro`: os dois descansados (o duelo que ainda vai acontecer, num dia de céu que ninguém sabe). Sem ele, é o duelo
    que se abre agora: com a ferida, o fôlego, as peças e o céu de agora. A mesma pessoa no mesmo bloco dá o mesmo número"""
    s = zlib.crc32(f"{E['relogio']['semente']}|{_dia(E)}|{pid}|{k}".encode()); mede = lambda W: ensaia(_descansado(W, pid, inteiro), _descansado(E, k, inteiro), n or X.ENSAIOS, s, piso, None if inteiro else lambda S: _ceu(E, S, pid))
    c = mede(E); W = _com_o_melhor(E, pid) if inteiro else None      # (o duelo de outro dia: ele pode vir com o melhor que guarda, e é com isso que se conta)
    return max(c, mede(W)) if W else c


def diz_chance(c): return f"{round(100 * c)}%"
def _ceu(E, S, pid): import ceu; ceu.no_ensaio(E, S, pid)      # a chuva que tira a mira, a neblina, a lama: a chance que se diz é a da luta que vem (o duelo e a volta do inimigo)


def _arma_na_mao(E, pid): return estado.pecas(E, pid)['arma']
def _penhor(E, pid): p = estado.pecas(E, pid); return p['arma'] or p['foco']      # o que ele põe contra a técnica do outro: a arma da mão, ou o foco de quem só tem o foco nela (o mago de cajado ouvia que estava "sem arma", e a carta nunca lhe oferecia a letra)


def tecnica_de(E, pid, k):
    """a técnica de k que o personagem pode ganhar numa aposta: de batalhar, que se copia, que ele não tem, com tentativa e vaga por gastar; a de melhor chance de colher. None se não há"""
    import habilidade as HB, tabelas_habilidades as H
    p, q = E['gente'][pid], E['gente'][k]; meu = p.get('habilidades') or {}; m = p.get('marca') or {}
    if HB.vagas_livres(p) < 1 and HB.vagas_livres(p, 'golpe_quebra') < 1: return None      # (variedade)
    ks = [h for h, r in (q.get('habilidades') or {}).items() if h in H.HABILIDADES and H.HABILIDADES[h]['campo'] == 'batalhar' and not H.apelao(h) and not (isinstance(r, dict) and r.get('classe')) and h not in meu
          and h not in (m.get('vencidas') or []) and HB.vagas_livres(p, h) >= 1 and (p.get('copias') or {}).get(h, 0) < H.COPIA['tentativas'] and HB.chance_copia(p, h) > 0]
    ks = __import__('evolui').colhe(p, ks)                  # (a equipe, evolui) a que já virou trança na mão dele não se aprende de novo: não se aposta
    return max(ks, key=lambda h: (HB.chance_copia(p, h), h), default=None)


def _valor(it): import mercado; return mercado.preco_peca(it)
def _teto(c): return X.APOSTA_TETO * _justo(c)      # a fração da bolsa que ele põe na mesa: quanto mais certo de perder, menos (a aposta alta contra o mais fraco não existe)


def _justo(c): return min(1.0, (1 - c) / max(0.01, c))      # o que ele põe contra cada 1 seu, para a aposta ser justa: quanto mais certo de perder, menos


def _contra(E, k, it, c=0.5):
    """o que k põe contra a peça do personagem, com a chance `c` dele: uma peça que valha perto dela (a que não está em uso primeiro; nunca a arma da mão), ou o que ela vale, em prata. None se não tem, ou se está certo demais de perder"""
    q = E['gente'][k]; v = _valor(it); alvo = v * _justo(c); lo, hi = v * X.PECA_RAZAO[0], alvo * X.PECA_RAZAO[1]
    if alvo < lo: return None
    ps = [x for x in E['itens']['itens'].values() if x.get('dono') == k and x.get('tipo') in X.PECAS and abs(x['cat'] - it['cat']) <= X.PECA_PERTO and lo <= _valor(x) <= hi and x.get('uso') not in ('arma', 'foco') and x['dur'][0] > 0 and not estado._presa(E, x)]
    if ps: x = min(ps, key=lambda x: (bool(x.get('uso')), abs(_valor(x) - alvo), x['id'])); return dict(contra=x['id'])
    n = int(alvo); return dict(n=n) if 0 < n <= (q.get('moedas') or 0) * X.APOSTA_TETO else None


def confere_aposta(E, pid, k, ap):
    """'' se a aposta ainda cabe (cada um tem o que pôs), ou a frase do que falta"""
    p, q = E['gente'][pid], E['gente'][k]; I = E['itens']['itens']; it = I.get(ap.get('item') or '')
    if ap['t'] == 'prata':
        if (p.get('moedas') or 0) < ap['n']: return f"a aposta é de {ap['n']} de prata, e você tem {p.get('moedas') or 0}"
        if (q.get('moedas') or 0) < ap['n']: return f"{q['nome']} não tem mais os {ap['n']} de prata da aposta"
    if ap['t'] in ('peca', 'tecnica') and (not it or it.get('dono') != pid): return 'a peça que você apostou não está mais com você'
    if ap['t'] == 'peca' and ap.get('contra') and (I.get(ap['contra']) or {}).get('dono') != k: return f"a peça que {q['nome']} apostou não está mais com {_dele(E, k)}"
    if ap['t'] == 'peca' and ap.get('n') and (q.get('moedas') or 0) < ap['n']: return f"{q['nome']} não tem mais os {ap['n']} de prata que pôs contra a sua peça"
    if ap['t'] == 'tecnica' and ap['k'] in (p.get('habilidades') or {}): return 'você já sabe a técnica que estava na aposta'
    return ''


def diz_aposta(E, pid, k, ap):
    import habilidade as HB
    I = E['itens']['itens']; nm = lambda i: I[i]['nome'] if i in I else 'a peça'
    if ap['t'] == 'prata': return f"{ap['n']} de prata de cada lado"
    if ap['t'] == 'peca': return f"{nm(ap['item'])} contra " + (nm(ap['contra']) if ap.get('contra') else f"{ap['n']} de prata")
    if ap['t'] == 'tecnica': return f"{nm(ap['item'])} contra {HB.nome(ap['k'])} de {_nome(E, k)}, a técnica: vencendo, dá para copiá-la"      # (a equipe, o jogador de ofício) "contra o jeito da Areia nos Olhos" não dizia o que se ganhava
    return 'só pela fama'


def _prata_justa(E, pid, k):
    """a aposta que o desafiante propõe: uma fração da bolsa mais curta dos dois, de 5 em 5; 0 é só pela fama"""
    n = int(min(E['gente'][x].get('moedas') or 0 for x in (pid, k)) * X.APOSTA_PARTE / 5 + 0.5) * 5
    return min(X.APOSTA[1], n) if n >= X.APOSTA[0] else 0


# ==================== O DESAFIO QUE CHEGA ====================
def motivo(E, pid, k, saltos=0):
    """(o jogador, Dia 360: "porque esse povo fica propondo duelo do nada?") por que k desafiaria o personagem, numa frase, ou None: sem motivo, ninguém desafia. Na ordem: a rixa, a mesma classe, a inveja da fama"""
    import gente
    p, q = E['gente'][pid], E['gente'][k]; v, _ = gente.opiniao(E, k, pid); c = lambda x: {(x.get(y) or {}).get('chave') for y in ('classe', 'classe2') if isinstance(x.get(y), dict)} - {None}
    if v <= X.RIXA: return f"por rixa: {next((m['o_que'] for m in sorted((m for m in q.get('memoria') or [] if m.get('de') == pid and m['peso'] < 0), key=lambda m: (m['peso'], -m['dia']))), 'quer mal a você')}"
    if v < X.AMIGO and c(p) & c(q): return 'por rivalidade: a classe é a mesma, e quer saber quem é o melhor'
    f = p.get('fama') or 0
    if v < X.AMIGO and q.get('rival') and saltos <= X.INVEJA_LONGE and f >= X.INVEJA_FAMA and f > (q.get('fama') or 0): return 'por inveja: vive do nome que faz, e o seu corre mais que o dele'.replace('dele', 'dela' if gente._dela(q) else 'dele')
    return None


def _candidatos(E, pid):
    """quem pode vir desafiar: os que vivem de arma no lugar, e os que andam (o rival, o caçador, o ladino) até LONGE estradas, em casa, sem plano e COM MOTIVO; [(saltos, id)]"""
    import regiao
    lid = E['gente'][pid]['lugar']; sal = regiao.saltos(E, lid); ja = _m(E, pid).get('quem') or []; out = []
    for k in sorted(E['gente']):
        q = E['gente'][k]
        if k == pid or k in ja or not isinstance(q, dict) or q.get('estado') != 'vivo' or (q.get('marca') or {}).get('duelo_casa') or sal.get(q.get('lugar'), 99) > X.LONGE or not duela(E, k) or not _em_casa(E, k) or _do_personagem(E, pid, k): continue
        s = sal[q['lugar']]
        if s and (q.get('papel') not in X.ANDAM or (q.get('marca') or {}).get('contrato')): continue
        if _m(E, pid).get('seguidas', 0) < X.SEGUIDAS and not motivo(E, pid, k, s): continue      # (três vitórias seguidas já são motivo para o mais forte vir)
        out.append((s, k))
    return out


def _nome_corre(E, pid):
    """a classe dele tem o fardo do nome que anda? (tabelas_classes.FARDOS: todo novato quer medir-se com ele) Então o desafio chega no dobro do passo"""
    import classe, tabelas_classes as TC
    for c in ('classe', 'classe2'):
        x = E['gente'][pid].get(c); f = classe.ficha_de(E, x['chave']) if isinstance(x, dict) and x.get('chave') else None
        if f and f.get('fardo') == TC.FARDOS[5]: return True
    return False


def chega(E, pid, com=None):
    """um desafio chega à caixa. `com`: quem (para a prova). Devolve o id do pedido, ou None (ninguém de força parecida por perto)"""
    import caixa, gente
    p = E['gente'][pid]; m = _m(E, pid); hoje = _dia(E); lid = p['lugar']; r = estado.sorte(E, f'duelo|quem|{pid}'); forte = m.get('seguidas', 0) >= X.SEGUIDAS; faixa = X.BANDA_FORTE if forte else X.BANDA
    if com: achados = [(chance(E, pid, com, True, n=X.ENSAIOS_DITOS), com)]
    else:
        cs = _candidatos(E, pid); r.shuffle(cs); cs.sort(key=lambda sk: sk[0] > 0); achados = []      # (quem é do lugar primeiro; entre os iguais, o acaso do mundo)
        for _, k in cs[:X.OLHA]:
            if not faixa[0] - X.ELO_FOLGA <= chance(E, pid, k, True) <= faixa[1] + X.ELO_FOLGA: continue
            c = chance(E, pid, k, True, n=X.ENSAIOS_DITOS)      # (o ensaio curto erra uns 8 pontos, e trazia gente fora da faixa: quem decide é o comprido, que é o número dito)
            if faixa[0] <= c <= faixa[1]: achados.append((c, k))
            if len(achados) >= X.ESCOLHE: break
    if not achados: return None
    c, k = r.choice(achados); q = E['gente'][k]; mot = None if forte else motivo(E, pid, k, __import__('regiao').saltos(E, lid).get(q['lugar'], 99)); n = _prata_justa(E, pid, k); tec = tecnica_de(E, pid, k); arma = _penhor(E, pid); ate = hoje + X.RESPOSTA + X.ESPERA; seg = 0 if forte else m.get('seguidas', 0)
    base = dict(m, prox=hoje + (X.CADA if _nome_corre(E, pid) else X.DESCANSO), quem=((m.get('quem') or []) + [k])[-X.NAO_REPETE:], seguidas=seg)
    ab = dict(com=k, de='ele', lugar=lid, ate=ate); prata = dict(t='prata', n=n) if n else dict(t='nada')
    op = {'a': f"aceito, {'por ' + str(n) + ' de prata de cada lado' if n else 'só pela fama'}"}; ef = {'a': [_marca(pid, dict(ab, aposta=prata))]}
    if tec and arma and not estado._presa(E, arma):
        ap = dict(t='tecnica', item=arma['id'], k=tec); op['b'] = f"aceito, e aposto {diz_aposta(E, pid, k, ap)}"; ef['b'] = [_marca(pid, dict(ab, aposta=ap))]
    volta = lambda d: [['pessoa', k, 'marca.duelo_casa', 'poe', dict(casa=q['lugar'], volta=d)]] if q['lugar'] != lid else []
    nao = 'c' if 'b' in op else 'b'; op[nao] = f"recuso ({'custa 1 de fama, foi diante de todos, e ' if (p.get('fama') or 0) >= 1 else ''}{_dele(E, k)} lembra)"; ef[nao] = ([['pessoa', pid, 'fama', 'soma', X.FAMA_RECUSA]] if (p.get('fama') or 0) >= 1 else []) + gente.lembra(E, k, pid, 'recusou o duelo diante de todos', X.OPINIAO['recusou']) + volta(hoje + 1)
    mais = [_poe(pid, base)] + volta(ate + 1) + ([['pessoa', k, 'lugar', 'poe', lid]] if q['lugar'] != lid else []) + ([['pessoa', k, 'marca.plano', 'poe', dict(o_que='desafio', ate=ate + 1)]] if q.get('rival') else [])
    w = _arma_na_mao(E, k); traz = f"traz {w['nome']}" if w else 'luta de feitiço'
    ferido = bool(p.get('feridas')) or (p.get('pv') or 0) < 0.9 * estado.pv_max(p); como = f" com os dois inteiros, e {diz_chance(chance(E, pid, k, n=X.ENSAIOS_DITOS))} com o corpo como estava no Dia {hoje}" if ferido else ''      # (a junção) a conta do convite é a dos dois descansados: quem está ferido lê também a de hoje. (o jogador de ofício) com o dia: a carta fica dez dias aberta, e "como você está hoje" envelhecia
    return caixa.nova(E, k, f"um duelo a primeiro sangue {estado.em(E, lid)}, diante de todos: acaba na metade do PV, e ninguém morre", hoje + X.RESPOSTA, op, ef, nao, mais=mais,
                      motivo=f"nível {q['nivel']}, {traz}; {'veio ' + mot + '; ' if mot else ''}{diz_mao(E, k)}; a sua chance, medida{diz_melhor(E, pid)}: {diz_chance(c)}{como}" + ('; veio porque você venceu os três últimos' if forte else ''))


def _vai_para_casa(E):
    """quem veio de fora para um duelo volta para casa no dia marcado"""
    for k in sorted(E['gente']):
        q = E['gente'][k]; c = (q.get('marca') or {}).get('duelo_casa') if isinstance(q, dict) else None
        if not isinstance(c, dict) or q.get('estado') != 'vivo' or _dia(E) < c['volta']: continue
        ef = [['pessoa', k, 'marca.duelo_casa', 'poe', None]] + ([['pessoa', k, 'lugar', 'poe', c['casa']]] if c['casa'] in E['lugares'] and q['lugar'] != c['casa'] else []) + ([['pessoa', k, 'marca.plano', 'poe', None]] if ((q.get('marca') or {}).get('plano') or {}).get('o_que') == 'desafio' else [])
        estado.aplica(E, 'rival', ef, onde=c['casa'] if c['casa'] in E['lugares'] else None, quem=[k], texto=f"{q['nome']} volta para casa")


def _falta(E, pid, a):
    """aceitou e não apareceu: a fama e a opinião pagam; a aposta fica com cada um"""
    import gente
    p = E['gente'][pid]; f = min(-X.FAMA_FALTA, p.get('fama') or 0); q = _vivo(E, a['com']); m = _m(E, pid)
    if q: t = f"{p['nome']} aceitou o duelo com {q['nome']} e não apareceu"; ef = ([['pessoa', pid, 'fama', 'soma', -f]] if f else []) + gente.lembra(E, a['com'], pid, 'aceitou o duelo e não apareceu', X.OPINIAO['faltou'])
    else: t = f"o duelo com {_nome(E, a['com'])} acabou antes de começar"; ef = []
    estado.aplica(E, 'duelo', ef + [_marca(pid, None), _poe(pid, dict(m, fim=((m.get('fim') or []) + [f"Dia {_dia(E)}: {t}"])[-3:]))], onde=a['lugar'], quem=[pid], texto=t)


def virada(E):
    """o dia virou: quem veio de fora volta para casa, o duelo que ninguém veio lutar se paga, e o mundo olha se há quem queira medir-se com ele"""
    pid = estado.eu(E)
    if not (E.get('mundo') or {}).get('meta') or not vale(E): return
    _vai_para_casa(E)
    if not pid or not _vivo(E, pid): return
    m = _m(E, pid); hoje = _dia(E); a = _aberto(E, pid)
    if a and (hoje > a['ate'] or not _vivo(E, a['com'])):
        _falta(E, pid, a); m = _m(E, pid)
        if a.get('elo'): import caminho; caminho._nota(E, caminho.do_duelo(E, False, f"{E['gente'][pid]['nome']} não apareceu"))      # (a missão da classe) quem falta perde o elo
    if not m.get('prox'): estado.aplica(E, 'mestre', [_poe(pid, dict(m, prox=hoje + estado.sorte(E, 'duelo|primeiro').randint(*X.PRIMEIRO)))], texto='o nome dele começa a andar entre os que vivem de arma (segredo do Mestre)'); return
    if _aberto(E, pid) or hoje < m['prox'] or __import__('caminho').ocupa(E, pid) or estado.fora(E, pid) or not (E['lugares'].get(E['gente'][pid]['lugar']) or {}).get('pop'): return
    if estado.sorte(E, f'duelo|chega|{pid}').random() < X.CHANCE and chega(E, pid): return
    estado.aplica(E, 'mestre', [_poe(pid, dict(_m(E, pid), prox=hoje + X.CADA))], texto='ninguém o desafiou nesta semana')


# ==================== O COMANDO: ato.py duelo ====================
def _acha(E, pid, nome):
    """a pessoa pelo nome (ou pelo id), a do lugar primeiro; sai com a frase se não há, ou se há duas"""
    chave = estado_nome(nome); lid = estado.onde(E, pid)
    if nome in E['gente']: return nome
    ks = [k for k, q in E['gente'].items() if isinstance(q, dict) and q.get('estado') == 'vivo' and k != pid and (estado_nome(q['nome']) == chave or estado_nome(q['nome'].split()[0]) == chave)]
    aqui = [k for k in ks if E['gente'][k]['lugar'] == lid] or ks
    if not aqui and chave in (estado_nome(E['gente'][pid]['nome']), estado_nome(E['gente'][pid]['nome'].split()[0])): return pid
    if not aqui: sys.exit(f'não há ninguém vivo chamado "{nome}" que você conheça. `ato.py duelo` diz quem aceita um duelo aqui.')
    if len(aqui) > 1: sys.exit(f'há mais de um "{nome}": diga o id ({", ".join(aqui)})')
    return aqui[0]


def estado_nome(s): import unicodedata; return ''.join(c for c in unicodedata.normalize('NFD', str(s).lower()) if unicodedata.category(c) != 'Mn').strip()


def _pronto(E, k, quem='você'):
    """'' se está em condição de duelar (PV e pé), ou a frase"""
    p = E['gente'][k]; mx = estado.pv_max(p)
    if p['pv'] < mx * X.PV_MIN: return f"{quem} está com {p['pv']} de {mx} de PV: um duelo pede {round(100 * X.PV_MIN)}% ou mais ({round(mx * X.PV_MIN + 0.499)})"
    return ''


def _aposta_da_ordem(E, pid, k, txt, c):
    """a aposta que o personagem põe na mesa, conferida: devolve o registro, ou sai com a frase. Quanto mais certo de perder, menos o outro põe"""
    p, q = E['gente'][pid], E['gente'][k]; I = E['itens']['itens']; teto = _teto(c)
    if txt in (None, '', 'nada', '0', 'fama'): return dict(t='nada')
    if str(txt).isdigit():
        n = int(txt); mx = int((q.get('moedas') or 0) * teto)
        if n > (p.get('moedas') or 0): sys.exit(f"você tem {p.get('moedas') or 0} de prata: não dá para apostar {n}. Nada mudou.")
        if n > mx: sys.exit((f"{q['nome']} não põe {n} na mesa: contra você, aceita até {mx} de prata" if mx else f"{q['nome']} não tem prata que ponha na mesa contra você") + '. Nada mudou.')
        return dict(t='prata', n=n)
    if txt in ('tecnica', 'técnica'):
        a = _penhor(E, pid); h = tecnica_de(E, pid, k)
        if not a: sys.exit(f"a aposta da técnica põe a arma (ou o foco) da sua mão contra o jeito de {q['nome']}, e a sua mão está vazia. Nada mudou.")
        if estado._presa(E, a): sys.exit(f"{a['nome']} não sai da sua mão: não serve de aposta. Nada mudou.")
        if not h: import habilidade as HB; sys.exit((f"você não tem vaga para outra técnica (cabem {HB.vagas(p)} no nível {p['nivel']})" if HB.vagas_livres(p) < 1 else f"{q['nome']} não tem técnica que você possa colher") + '. Nada mudou.')
        return dict(t='tecnica', item=a['id'], k=h)
    it = I.get(txt)
    if not it or it.get('dono') != pid: sys.exit(f'"{txt}" não é prata, nem uma peça sua (o id dela: `ato.py pecas`), nem `tecnica`. Nada mudou.')
    if it.get('tipo') not in X.PECAS or it['dur'][0] <= 0 or estado._presa(E, it): sys.exit(f"{it['nome']} não serve de aposta. Nada mudou.")
    con = _contra(E, k, it, c)
    if not con: sys.exit((f"{q['nome']} não põe peça na mesa contra você: a sua chance é de {diz_chance(c)}, e {_dele(E, k)} sabe que perde. Aposte prata (aceita até {int((q.get('moedas') or 0) * teto)})" if _justo(c) < X.PECA_RAZAO[0] else
                          f"{q['nome']} não tem peça que valha perto da sua, nem os {int(_valor(it) * _justo(c))} de prata que poria contra ela") + '. Nada mudou.')
    return dict(t='peca', item=it['id'], **con)


def _dele(E, k): import gente; return 'ela' if gente._dela(E['gente'][k]) else 'ele'


def _marcado(E, pid, k):
    """o duelo já combinado com k, valendo hoje: o que chegou pela caixa (marca.duelo_marcado), ou o da única do Desafio (marca.u_duelo). None se não há"""
    a = _aberto(E, pid)
    if a and a['com'] == k: return a
    u = (E['gente'][pid].get('marca') or {}).get('u_duelo')
    if isinstance(u, dict) and u.get('com') == k and u.get('ate_dia', 0) >= _dia(E): return dict(com=k, de='unica', lugar=E['gente'][k]['lugar'], ate=u['ate_dia'], aposta=dict(t='nada'))
    return None


def abre(E, pid, k, a, c=None):
    """abre a luta do duelo `a` {com, de, lugar, aposta}: um contra um, a três casas, de dia ou à luz. Devolve o texto do comando"""
    import ato, luta
    q = E['gente'][k]; p = E['gente'][pid]; ap = a['aposta']; solta = solto(E, k); piso = a.get('piso'); c = chance(E, pid, k, n=X.ENSAIOS_DITOS, piso=piso) if c is None else c
    arq = f"duelo_{k}_d{_dia(E)}b{E['relogio']['bloco']}.json"; d = os.path.join(estado.pasta(), 'lutas'); os.makedirs(d, exist_ok=True); cena = os.path.join(d, arq.replace('.json', '_cena.json'))
    json.dump(dict(inicio=X.DISTANCIA, lugar={}, surpresa=None, tempo=[], luz=True, A=[dict(id=pid, controla=True)], B=[dict(id=k)]), open(cena, 'w', encoding='utf-8'), ensure_ascii=False)
    ato.luta_nova(E, cena, arq); alvo = ato.arq_da_luta_nova(arq); S = json.load(open(alvo, encoding='utf-8'))
    marca(S, p['nome'], q['nome'], solto=[q['nome']] if solta else [], ids=[pid, k], aposta=ap, de=a['de'], **({'elo': a['elo']} if a.get('elo') else {}), **({'piso': {p['nome']: piso[0], q['nome']: piso[1]}} if piso else {})); luta.salva(S, alvo)
    cab = (f"O DUELO: {p['nome']} e {q['nome']}, a primeiro sangue, {estado.em(E, a['lugar'])}, diante de quem quiser ver.\n" + (f"É o {a['elo']}º elo do caminho da classe: quem vence leva o nome.\n" if a.get('elo') else f"A aposta: {diz_aposta(E, pid, k, ap)}.\n") + f"De {q['nome']}, {diz_mao(E, k)}.\n"
            f"A sua chance: {diz_chance(c)} (medida em {X.ENSAIOS_DITOS} duelos de ensaio, com o céu de agora e os dois no automático: as suas ordens podem fazer melhor, ou pior).\n\n")
    q_ = luta.situacao(dict(S, cabecalho=len(cab.encode())))      # (a equipe, leitura) a tela do celular conta o que já se escreveu em cima
    import re; o = re.search(r'\nORDENS DE AGORA[^\n]*\n  `([^`]+)`', q_); o = o.group(1) if o else f"atacar {q['nome']}"      # (a primeira ordem da lista: ao mago dizia `atacar`, que era a pior delas)
    return cab + q_ + f"\n\nSiga com `python3 ato.py luta roda {arq} \"{p['nome']}: {o}\"`, ou outra ordem da lista."


def desafia(E, pid, nome, aposta=None, so_conta=False):
    """`ato.py duelo NOME [aposta=...] [chance]`: abre o duelo marcado, ou desafia"""
    p = estado.presente(E, pid, 'duelar'); k = _acha(E, pid, nome); q = E['gente'][k]
    if k == pid: sys.exit('ninguém duela consigo mesmo. `ato.py duelo` diz quem aceita um duelo aqui. Nada mudou.')
    if q['estado'] != 'vivo': sys.exit(f"{q['nome']} não duela: {estado.morte_diz(E, q)}")
    a = _marcado(E, pid, k); lid = p['lugar']
    if q['lugar'] != lid or estado.fora(E, k): sys.exit(f"{q['nome']} não está {estado.em(E, lid)}" + (f": o duelo marcado é {estado.em(E, a['lugar'])}, até o Dia {a['ate']}" if a and a['lugar'] != lid else ': vá ao lugar de quem você quer desafiar') + '. Nada mudou.')
    estado.em_cena(E, k)
    if a and aposta is not None: sys.exit(f"a aposta deste duelo já está combinada: {diz_aposta(E, pid, k, a['aposta'])}. Nada mudou.")
    por = _pronto(E, pid) or _pronto(E, k, q['nome'])
    if por: sys.exit(por + ('' if not a else f". O duelo espera até o Dia {a['ate']}") + '. Nada mudou.')
    if a:
        if a['aposta']['t'] == 'tecnica' and a['aposta']['k'] in (p.get('habilidades') or {}): a = dict(a, aposta=dict(t='nada'))      # (já sabe a técnica: a arma também sai da mesa, e o duelo é só pela fama)
        falta = confere_aposta(E, pid, k, a['aposta'])
        if falta and a['aposta']['t'] == 'prata' and (q.get('moedas') or 0) < a['aposta']['n'] <= (p.get('moedas') or 0): a = dict(a, aposta=dict(t='prata', n=q['moedas']) if q.get('moedas') else dict(t='nada')); falta = ''      # (a bolsa dele encolheu desde o desafio: vale o que há nela)
        if falta: sys.exit(falta + f". Sem a aposta não há duelo (ele espera até o Dia {a['ate']}). Nada mudou.")
        if so_conta: return f"O duelo marcado com {q['nome']}: {diz_aposta(E, pid, k, a['aposta'])}; {diz_mao(E, k)}. A sua chance: {diz_chance(chance(E, pid, k, n=X.ENSAIOS_DITOS, piso=a.get('piso')))}. Abra com `ato.py duelo {q['nome']}`."
        return abre(E, pid, k, a)
    import caixa
    if any(x['de'] == k and 'duelo' in x['pede'] for _, x in caixa.abertos(E)): sys.exit(f"{q['nome']} já chamou você, e espera a resposta: `caixa.py ver`. Nada mudou.")      # (desafiado à parte, ele ia embora no dia seguinte, e a carta aceita depois virava falta)
    if not duela(E, k): sys.exit(f"{q['nome']} não vive de arma nem de feitiço de luta: não há honra nisso. Nada mudou.")
    if not _em_casa(E, k): sys.exit(f"{q['nome']} está de saída e não aceita duelo hoje. Nada mudou.")
    m = _m(E, pid); livre = (m.get('lugares') or {}).get(lid, 0)
    if _dia(E) < livre and not so_conta: sys.exit(f"você já desafiou alguém {estado.em(E, lid)}: aqui, outro desafio seu só no Dia {livre}. Nada mudou.")
    c = chance(E, pid, k, n=X.ENSAIOS_DITOS); b = chance(E, pid, k); fora = not X.ACEITA[0] <= b <= X.ACEITA[1]      # (o jogador de guerra) b, a conta curta, é a da lista: quem ela diz que aceita, aceita, e põe na mesa o que ela disse (recusava, ou punha menos)
    if c < X.ACEITA[0] and fora: sys.exit(f"{q['nome']} olha para você e não aceita: a sua chance é de {diz_chance(c)}, e {_dele(E, k)} não ganha nome batendo em quem não está à altura. Nada mudou.")
    if c > X.ACEITA[1] and fora: sys.exit(f"{q['nome']} não aceita: a sua chance é de {diz_chance(c)}, e {_dele(E, k)} sabe que perde. Nada mudou.")
    ap = _aposta_da_ordem(E, pid, k, aposta, min(b, c))
    if so_conta: return f"{q['nome']} aceita: {diz_aposta(E, pid, k, ap)}; {diz_mao(E, k)}. A sua chance: {diz_chance(c)}. Para valer: `ato.py duelo {q['nome']}" + (f" aposta={aposta}" if aposta else '') + '`.' + (f" (aqui, outro desafio seu só no Dia {livre})" if _dia(E) < livre else '')
    estado.aplica(E, 'duelo', [_poe(pid, dict(m, lugares=dict({x: y for x, y in (m.get('lugares') or {}).items() if y > _dia(E)}, **{lid: _dia(E) + X.MES})))], onde=lid, quem=[pid, k], texto=f"{p['nome']} desafia {q['nome']} para um duelo a primeiro sangue: {diz_aposta(E, pid, k, ap)}")
    return abre(E, pid, k, dict(com=k, de='eu', lugar=lid, aposta=ap), c)


def lista(E, pid):
    """`ato.py duelo`: o duelo marcado, e quem aceita um aqui, com a chance de cada um"""
    p = estado.presente(E, pid, 'duelar'); lid = p['lugar']; m = _m(E, pid); a = _aberto(E, pid); L = []; hoje = _dia(E)
    if a: L.append(f"O DUELO MARCADO: {_nome(E, a['com'])}, {estado.em(E, a['lugar'])}, até o Dia {a['ate']}: {diz_aposta(E, pid, a['com'], a['aposta'])} (`ato.py duelo {_nome(E, a['com'])}`)")
    eu_nao = _pronto(E, pid)
    if eu_nao: return '\n'.join(L + [f"Hoje não: {eu_nao}."] + _conta_diz(m))      # (ferido, a conta de cada um sairia com a ferida, e a lista dizia que ninguém aceitava)
    sim = []; nao = []
    for k in sorted((k for k in E['gente'] if k != pid and k != (a or {}).get('com') and E['gente'][k].get('lugar') == lid and duela(E, k) and _em_casa(E, k)), key=lambda k: E['gente'][k]['nivel']):
        estado.em_cena(E, k); q = E['gente'][k]; c = chance(E, pid, k); w = _arma_na_mao(E, k); t = f"{q['nome']}, nível {q['nivel']}, {w['nome'] if w else 'feitiço'}: a sua chance é de uns {diz_chance(c)}"      # (a equipe, feitiços) de poucos ensaios: o `duelo NOME chance` mede de perto, e o número dele pode ser outro
        if X.ACEITA[0] <= c <= X.ACEITA[1]:
            h = tecnica_de(E, pid, k); import habilidade as HB
            sim.append(f"  {t}; {diz_mao(E, k)}; {f'põe até {v} de prata' if (v := int((q.get('moedas') or 0) * _teto(c))) > 0 else 'não tem prata para apostar'}" + (f"; tem {HB.nome(h)}, que você pode colher" if h else '') + (f"; {por}" if (por := _pronto(E, k, q['nome'])) else ''))
        else: nao.append((max(X.ACEITA[0] - c, c - X.ACEITA[1]), f"{q['nome']} ({diz_chance(c)})"))
    L.append(f"QUEM ACEITA UM DUELO {estado.em(E, lid).upper()}:" if sim else f"Ninguém {'mais ' if a and a['lugar'] == lid else ''}aceita um duelo seu {estado.em(E, lid)} hoje.") ; L += sim
    if nao: L.append('  Não aceitam (longe demais da sua força, para cima ou para baixo): ' + ', '.join(t for _, t in sorted(nao)[:X.LISTA_NAO]) + (f' e mais {len(nao) - X.LISTA_NAO}' if len(nao) > X.LISTA_NAO else ''))
    lv = (m.get('lugares') or {}).get(lid, 0)
    if sim: L.append(f"  Você já desafiou alguém aqui: outro desafio seu, neste lugar, só no Dia {lv}." if lv > hoje else f"  Agora não dá: {por}. As chances acima são as de agora." if (por := _pronto(E, pid)) else '  Desafie com `ato.py duelo NOME`, e `aposta=40` (prata), `aposta=ITEM` (uma peça sua) ou `aposta=tecnica` (a arma, ou o foco, da sua mão contra o jeito dele); com `chance` no fim, só a conta, medida mais de perto.')
    return '\n'.join(L + _conta_diz(m))


def _conta_diz(m):
    c = m.get('conta') or {}
    if not c: return []
    return [f"Os seus duelos: {c.get('venceu', 0)} vencido{'s' if c.get('venceu', 0) != 1 else ''}, {c.get('perdeu', 0)} perdido{'s' if c.get('perdeu', 0) != 1 else ''}" + (f", {c['empate']} sem vencedor" if c.get('empate') else '') + '.']


def _le_ordem(a):
    """a ordem como o jogador a escreve: `NOME aposta=40`, `NOME aposta 40`, `NOME Aposta = 40`, `NOME 40 de prata`, `NOME tecnica`. (as opções, as palavras do nome)"""
    import re
    a = re.sub(r'\s*=\s*', '=', re.sub(r'(?i)\b(aposta)\s+(?=\S)(?!=)', r'\1=', ' '.join(a))).split(); op = {}; pos = []
    for x in a:
        if '=' in x: k, v = x.split('=', 1); op[k.lower()] = v.lower() if k.lower() == 'aposta' else v
        else: pos.append(x)
    while len(pos) > 1 and pos[-1].lower() in ('prata', 'de'): pos.pop()
    if len(pos) > 1 and (pos[-1].isdigit() or pos[-1].lower() in ('tecnica', 'técnica')) and 'aposta' not in op: op['aposta'] = pos.pop().lower()
    while len(pos) > 1 and pos[-1].lower() == 'por': pos.pop()
    return op, pos


def comando(a=None):
    """(o main do ato.py) `ato.py duelo ...`: faz, grava, diz, e devolve True"""
    a = sys.argv[1:] if a is None else list(a)
    if a[:1] != ['duelo']: return False
    import ato
    conta = any(x.lower() == 'chance' for x in a[1:]); op, pos = _le_ordem([x for x in a[1:] if x.lower() != 'chance'])
    ruim = [x for x in op if x not in ('aposta', 'quem')]
    if ruim: sys.exit(f'não sei o que é "{ruim[0]}=": use `ato.py duelo NOME aposta=40` (ou aposta=ITEM, ou aposta=tecnica). Nada mudou.')
    E = estado.carrega(); pid = op.get('quem') or estado.eu(E)
    if pid not in E['gente']: sys.exit(estado.falta_pessoa(pid))
    t = desafia(E, pid, ' '.join(pos), op.get('aposta'), conta) if pos else lista(E, pid)
    if not conta and pos: estado.grava(E)
    print(t); return True


# ==================== O FIM: o que o duelo paga (depois de a luta voltar ao estado) ====================
def _paga(E, ap, v, l, pid, k):
    """a aposta muda de mão: (os efeitos, a frase). Só o que ainda existe na mão de quem perdeu; se ele morreu, o que caiu com ele (a prata no chão do lugar, a peça junto do corpo)"""
    import habilidade as HB
    I = E['itens']['itens']; G = E['gente']; nm = G[v]['nome']; mt = G[l].get('morte') or {} if G[l]['estado'] != 'vivo' else None
    if G[v]['estado'] != 'vivo': return [], ''
    def peca(i):
        it = I.get(i or '')
        if not it or not (it.get('dono') == l or (mt is not None and it.get('dono') is None and it.get('corpo') == l)): return [], f"a peça apostada não está mais com {G[l]['nome']}: a aposta não se paga"
        return [['item', i, 'historia', 'junta', f"Dia {_dia(E)}: {nm} a ganhou de {G[l]['nome']} num duelo"], ['item', i, 'dono', 'poe', v]], f"{nm} leva {it['nome']}"
    if ap['t'] == 'prata' or ap['t'] == 'peca' and v == pid and ap.get('n'):
        n = min(ap['n'], G[l].get('moedas') or 0) if mt is None else min(ap['n'], mt.get('prata', 0), ((E['lugares'].get(mt.get('onde')) or {}).get('estoque') or {}).get('prata', 0))
        return ([['pessoa', l, 'moedas', 'soma', -n] if mt is None else ['estoque', mt['onde'], 'prata', 'soma', -n], ['pessoa', v, 'moedas', 'soma', n]], f"{nm} leva {n} de prata de {G[l]['nome']}") if n else ([], '')
    if ap['t'] == 'peca': return peca(ap['item'] if v == k else ap['contra'])
    if ap['t'] == 'tecnica':
        if v == k: return peca(ap['item'])
        venc = list((G[pid].get('marca') or {}).get('vencidas') or [])
        return [['pessoa', pid, 'marca.vencidas', 'poe', venc + [ap['k']]]], f"{G[k]['nome']} mostra o jeito {HB._contrai('de', ap['k'])}: `habilidade.py copia {ap['k']} de={k}` (um dia de treino, a chance {round(100 * HB.chance_copia(G[pid], ap['k']))}%, três tentativas)"
    return [], ''


def _quem_olhou(E, S, pid, k):
    """1 em 4: alguém do lugar que assistiu colhe o jeito de uma técnica que o personagem mostrou. (o evento, a frase) ou (None, '')"""
    import habilidade as HB, tabelas_habilidades as H
    f = next((x for x in S['L'] if x.get('id') == pid), None); r = estado.sorte(E, f'duelo|olho|{pid}|{k}')
    ks = [h for h, u in sorted((f.get('hab_usos') or {}).items()) if u > 0 and h in H.HABILIDADES and H.HABILIDADES[h]['campo'] == 'batalhar' and not H.apelao(h)] if f else []
    ks = __import__('evolui').colhe({}, ks)                 # (a equipe, evolui) a trança não se colhe só de olhar
    if not ks or r.random() >= X.OLHO: return None, ''
    h = r.choice(ks)
    if isinstance((E['gente'][pid].get('habilidades') or {}).get(h), dict) and E['gente'][pid]['habilidades'][h].get('classe'): return None, ''      # a assinatura de classe não se colhe
    qs = [q for q in sorted(E['gente']) if q not in (pid, k) and duela(E, q) and E['gente'][q]['lugar'] == E['gente'][pid]['lugar'] and _em_casa(E, q) and h not in (E['gente'][q].get('habilidades') or {}) and HB.vagas_livres(E['gente'][q], h) >= 1 and HB.chance_copia(E['gente'][q], h) >= H.COPIA['base']]
    if not qs: return None, ''
    q = r.choice(qs); return (q, h), f"{E['gente'][q]['nome']} assistiu, e colheu o jeito {HB._contrai('de', h)}: agora também sabe fazer"


def fecha(E, S):
    """(ato.luta_fecha, a última coisa) o que o duelo deixa: a aposta, a fama, a experiência de quem venceu quem ficou de pé, a notícia, o que o outro lembra, quem olhou e aprendeu. As linhas da mesa"""
    import gente, noticias, nivel as NV, dons
    d = S['duelo']
    if not d.get('ids') or any(x not in E['gente'] for x in d['ids']): return []
    pid, k = d['ids']; G = E['gente']; fa, fb = _par(S); serio = d['fase'] == 'serio'; hoje = _dia(E); lid = G[pid]['lugar']; L = []; ef = []
    v = pid if S['fim'] == fa['lado'] else k if S['fim'] == fb['lado'] else None; l = (k if v == pid else pid) if v else None; ap = d.get('aposta') or dict(t='nada'); m = _m(E, pid)
    nv, nl = (G[v]['nome'], G[l]['nome']) if v else (None, None); mortos = [G[x]['nome'] for x in (pid, k) if G[x]['estado'] != 'vivo']; frouxo = bool(d.get('passou')); correu = l == pid and d.get('como') in ('rendido', 'saiu', 'fugiu') and not any(f.get('feriram') for f in (fa, fb))      # (aceitar e largar sem um golpe era a recusa de graça)
    if v:
        x, t = _paga(E, ap, v, l, pid, k); ef += x; L += [t] if t else []
        if G[v]['estado'] == 'vivo' and nl not in mortos and (y := dons.fama(E, v, X.FAMA_VENCE)): ef += y; L.append(f"{nv}: +{X.FAMA_VENCE} de fama")      # (quem jurou o Nome Calado nunca tem fama)
        if correu: ef += [['pessoa', pid, 'fama', 'soma', X.FAMA_RECUSA]] if (G[pid].get('fama') or 0) >= 1 else []; L.append(f"{nl} largou antes do primeiro sangue: vale como recusa" + (f" ({X.FAMA_RECUSA} de fama)".replace('-', '−') if (G[pid].get('fama') or 0) >= 1 else ''))
        if v == pid and nl in mortos:                       # quem mata num duelo não ganha nome com isso: ganha a casa do morto contra ele
            de = [x for x in sorted(G) if x not in (pid, k) and G[x].get('estado') == 'vivo' and not G[x].get('jogador') and gente._familia(E, k, x)]
            for x in de: ef += gente.lembra(E, x, pid, f'matou {nl} num duelo', X.OPINIAO['matou'])
            L.append(f"a morte não dá fama a ninguém" + (f"; a casa de {nl} não esquece ({', '.join(G[x]['nome'] for x in de[:3])}" + (' e outros' if len(de) > 3 else '') + ')' if de else ''))
        fv, fl = (fa, fb) if v == pid else (fb, fa)
        if fl['estado'] == 'pe' and fv['nome'] in (fl.get('feriram') or []) and G[v]['estado'] == 'vivo':      # quem perdeu ficou de pé (parou na metade): a luta não o contou por vencido, e a experiência sai aqui, a mesma
            xp = NV.feito(E, v, [NV.nivel_vencido(fl, fv)], dons._caminho_luta(S, fv), 'o duelo')
            if xp and v == pid: L.append(NV.diz_subida(E, pid, xp))
            elif v == pid: L += [y for y in [NV.sem_xp(E, G[pid], [NV.nivel_vencido(fl, fv)])] if y]
            ef += xp
        elif v == pid and nl not in mortos and fv['nome'] not in (fl.get('feriram') or []): L.append('sem experiência: não foi você quem o feriu')
    elif ap['t'] != 'nada': L.append('ninguém venceu: a aposta volta a cada um')
    if frouxo and (G[k].get('fama') or 0) + (X.FAMA_VENCE if v == k else 0) >= 1: ef.append(['pessoa', k, 'fama', 'soma', -min(-X.MAO_SOLTA_FAMA, (G[k].get('fama') or 0) + (X.FAMA_VENCE if v == k else 0))]); L += [f"{G[k]['nome']} não parou na metade: a fama paga"] * (G[k]['estado'] == 'vivo')
    ef += gente.lembra(E, k, pid, 'aceitou o duelo e largou antes do primeiro golpe', X.OPINIAO['recusou']) if correu else gente.lembra(E, k, pid, 'mediu-se comigo de frente, e venceu' if v == pid else 'mediu-se comigo de frente, e perdeu de pé' if v == k else 'mediu-se comigo de frente', X.OPINIAO['venceu' if v == pid else 'perdeu']) if G[k]['estado'] == 'vivo' else []
    txt = (f"{nv} matou {mortos[0]} num duelo que passou da regra" if mortos and v and nl in mortos else f"{nv} venceu {nl} em duelo" + ('' if serio else ' a primeiro sangue') if v else f"{G[pid]['nome']} e {G[k]['nome']} mediram-se em duelo, e ninguém venceu")
    ef += noticias.nova(E, lid, txt, 1, ('duelo',), ja=ef, quem=v or pid)
    if G[pid]['estado'] == 'vivo':
        c = dict(m.get('conta') or {}); c['venceu' if v == pid else 'perdeu' if v == k else 'empate'] = c.get('venceu' if v == pid else 'perdeu' if v == k else 'empate', 0) + 1
        n = dict(m, conta=c, prox=max(m.get('prox') or 0, hoje + X.CADA), seguidas=(m.get('seguidas') or 0) + 1 if v == pid else 0 if v == k else m.get('seguidas') or 0, fim=((m.get('fim') or []) + [f"Dia {hoje}: {txt}"])[-3:]); ef.append(_poe(pid, n))
        if (_aberto(E, pid) or {}).get('com') == k: ef.append(_marca(pid, None))
    if isinstance((G[k].get('marca') or {}).get('duelo_casa'), dict) and G[k]['estado'] == 'vivo' and not __import__('caminho').conta_com(E, pid, k): ef.append(['pessoa', k, 'marca.duelo_casa', 'poe', dict(G[k]['marca']['duelo_casa'], volta=hoje + 1)])      # (quem veio de longe para a prova da classe fica até ela: ia embora no dia seguinte a um duelo qualquer, e o elo se perdia)
    estado.aplica(E, 'duelo', ef, onde=lid, quem=[x for x in (pid, k) if G[x]['estado'] == 'vivo'], texto=txt)
    olho, t = _quem_olhou(E, S, pid, k)
    if olho: estado.aplica(E, 'habilidade', [['pessoa', olho[0], 'habilidade', 'aprende', dict(chave=olho[1], origem='copia')]], onde=lid, quem=[olho[0]], texto=t); L.append(t)
    if d.get('elo'): L += __import__('caminho').do_duelo(E, None if not v else v == pid)      # (a missão da classe) o elo se decide aqui
    return ['O DUELO: ' + txt] + ['  ' + x for x in L if x]


# ==================== A MESA ====================
def mesa(E):
    pid = estado.eu(E)
    if not pid or not _vivo(E, pid) or not vale(E): return []
    a = _aberto(E, pid)
    if not a or not _vivo(E, a['com']): return []
    return [f"**O duelo marcado** com {_nome(E, a['com'])}, a primeiro sangue, {estado.em(E, a['lugar'])}: até o Dia {a['ate']} ({diz_aposta(E, pid, a['com'], a['aposta'])}) (`ato.py duelo {_nome(E, a['com'])}`)"]


def so_mestre(E):
    pid = estado.eu(E)
    if not pid or not _vivo(E, pid) or not vale(E): return []
    m = _m(E, pid); s = [_nome(E, k) for k in sorted(E['gente']) if E['gente'][k].get('lugar') == E['gente'][pid]['lugar'] and k != pid and duela(E, k) and solto(E, k)]
    return ([f"duelo: o mundo volta a olhar no Dia {m['prox']}" + (f"; {m['seguidas']} vitória{'s seguidas' if m['seguidas'] > 1 else ''}" + (' (o próximo que vier é mais forte)' if m['seguidas'] >= X.SEGUIDAS else '') if m.get('seguidas') else '')] if m.get('prox') else []) + ([f"não seguram a mão num duelo, aqui: {', '.join(s)}"] if s else [])


# ==================== A ENTRADA NO SAVE QUE JÁ EXISTE ====================
def efeitos_entrada(E):
    """[(tipo, efeitos, texto, lugar)]: o marco. O desafio, quem volta e a missão da classe só andam com ele; nada nasce aqui"""
    if vale(E): sys.exit('o duelo já entrou neste save: não roda duas vezes')
    return [('entrada', [['mundo', 'oculto', MARCO, 'poe', _dia(E)]], 'o duelo a primeiro sangue, o inimigo que volta e a missão da classe passam a valer', None)]


if __name__ == '__main__':
    if sys.argv[1:] == ['entrada']:
        E_ = estado.carrega()
        for t_, ef_, tx_, l_ in efeitos_entrada(E_): estado.aplica(E_, t_, ef_, onde=l_, texto=tx_)
        P_ = estado.valida(E_)
        if P_: sys.exit('A ENTRADA NÃO FOI GRAVADA, o estado ficou torto:\n  ' + '\n  '.join(P_[:8]))
        estado.grava(E_); print(f"o duelo, o inimigo que volta e a missão da classe entraram (Dia {_dia(E_)}).")
    else: print(__doc__)
