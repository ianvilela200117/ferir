#!/usr/bin/env python3
"""evolui.py: MOTOR 10, A TÉCNICA QUE É SÓ DELE (a equipe do Dia 310, a frente EVOLUI: o contrato, seção 10; a regra: projeto/etapa_310/regra_evolui.md). Os números moram no tabelas_evolui.py.

  O PENDOR   A técnica que se manda fazer chega ao Adepto e pergunta que jeito ela ganha, a ou b, para a vida toda: o Corte de Brasa FUNDO (o fogo vale metade a mais) ou SEGUIDO (se fere, devolve 1 de fôlego). O
             par sai da LINHA da técnica (`par`), nunca de uma lista de nomes. A pergunta abre sozinha no caderno do turno (`no_caderno`), o jogador responde pela letra, e o `cumpre` a aplica. O jeito mora
             em habilidades[CHAVE]['pendor']. Volta atrás: uma na vida, com um mestre que tenha a técnica no Mestre (`volta`). A gente do mundo com nome tem o dela pela semente (`da_gente`), sem pergunta e
             sem gravar nada. As que não são de luta e têm dois números a crescer (V.VIDA: a Paciência, a Ameaça Surda...) perguntam também: ali o jeito viaja dentro do grau da pessoa (`Grau`).

  A TRANÇA   Duas técnicas do Adepto, usadas as duas em três lutas ganhas e duras, viram uma, com o nome que o jogador puser: a linha dela nasce das linhas das duas (`_junta`), e ela entra no catálogo como a Arte que
             é (`poe`, `registra`). As duas somem para sempre; sobra uma vaga. Quem a leva três vezes numa luta e sai vivo pega o jeito dela: o segredo tem de ser guardado.

COMO ENTRA. Por cima: o habilidade.py, no fim dele, embrulha umas poucas funções com o `gancho` daqui. Quem não tem jeito (sem f['evolui']) passa direto pela função de sempre: a mesma luta, dado por dado. Sem o marco
da entrada no mundo (`vale`), nada se pergunta e ninguém do mundo tem jeito.

  python3 evolui.py ver                       os jeitos do personagem e os que ainda faltam escolher
  python3 evolui.py cumpre [nome="..."]       cumpre o que o jogador respondeu no caderno (depois do `turno.py responde "4b"` ou do `turno.py livre 4 "o nome"`); nome=: outro nome para a trança, ou nao
  python3 evolui.py pendor CHAVE a|b          grava o jeito sem a pergunta (o jogador o disse de viva voz)
  python3 evolui.py volta CHAVE com=PID [blocos=N]    desfaz o jeito com um mestre da técnica: 10 blocos de treino juntos, uma vez na vida; no fim, a pergunta abre de novo
  python3 evolui.py tranca CHAVE CHAVE        abre de novo a pergunta da trança (as três lutas ganhas continuam a valer)
  python3 evolui.py treina [blocos=N]         o treino da trança: 10 blocos; no último, ela nasce
  python3 evolui.py larga                     desiste da trança que está em treino (os blocos feitos se perdem; as duas seguem como são)
  python3 evolui.py nome "..."                troca o nome da trança que está em treino (a que já nasceu tem o dela para sempre)
  python3 evolui.py entrada                   a entrada desta frente num save que ainda não a tem (o mundo novo já nasce com ela; num save em que a etapa 310 já entrou, roda-se este comando uma vez)
"""
import sys, re, math, functools, contextlib
if __name__ == '__main__': sys.modules.setdefault('evolui', sys.modules[__name__])      # rodando como comando: o habilidade.py fala com ESTE módulo (e não com uma segunda cópia dele)
import tabelas_habilidades as H
import tabelas_evolui as V

MARCO = 'entrada/evolui'


def vale(E): return ((E.get('mundo') or {}).get('oculto') or {}).get(MARCO) is not None
def _HB(): import habilidade; return habilidade
def _L(): import luta; return luta


# ---------- o par de cada técnica, e como ele se diz ----------
def par(k):
    """os dois jeitos (a, b) que a técnica k pode ganhar, lidos da linha dela; () para a que não ganha nenhum: a passiva, a reação, a postura, a acesa, o gesto, e a que ninguém faz ainda"""
    h = H.ARTES.get(k)
    if k in V.VIDA: return tuple(V.VIDA[k]) if hasattr(H, 'TC') and all(c in H.HABILIDADES[k]['g'] for x in V.VIDA[k].values() for c in x) else ()      # (a de fala, de casa, de oficina: o número que o jeito muda é do catálogo novo)
    if not h: return V.PAR.get(k, ()) if k in H.HABILIDADES else ()
    gd = h['g']
    if h.get('gesto') or h.get('tranca'): return ()
    if h['porte'] == 'grande': return ('cheio', 'poupado') if h.get('mana', 0) > V.POUPADO else ('cheio', 'seguido') if 'dado' in gd else ('cheio', 'fechado')
    if h['alvo'] == 'si': return ('seguido', 'fechado') if gd.get('ponta') else ('fundo', 'seguido') if 'defesa' in gd else ()
    if any(c in gd for c in V.FUNDO_CAMPOS): return ('fundo', 'seguido') if h.get('folego', 1) > 0 else ('fundo', 'fechado')      # (a que não cobra fôlego não tem fôlego a devolver)
    return ('seguido', 'fechado')


def _fem(k): return _HB().nome(k).split(' ', 1)[0] in ('a', 'as')
def _ele(k): return 'ela' if _fem(k) else 'ele'


def flex(k, j):
    """o jeito com o gênero da técnica: a Estocada Longa, seguida"""
    m, f = V.JEITO[j]; return f if _fem(k) else m


def inteiro(k, j=None):
    """o nome inteiro: "o Corte de Brasa, fundo" (sem jeito, o nome de sempre)"""
    n = _HB().nome(k); return f"{n}, {flex(k, j)}" if j and not n.endswith(f', {flex(k, j)}') else n      # (enquanto ela sai, o nome já é o inteiro: o registro dizia "a Ombrada, seguida, seguida")


def _caso(k):
    """o caso da técnica nas frases: a que dá Defesa, a da ponta em riste, a grande sem dado; ou a própria chave"""
    h = H.ARTES.get(k)
    if not h: return k
    return 'ponta' if h['alvo'] == 'si' and h['g'].get('ponta') else 'defesa' if h['alvo'] == 'si' and 'defesa' in h['g'] else 'sem dado' if h['porte'] == 'grande' and 'dado' not in h['g'] else k


def frase(k, j):
    """o que o jeito j faz na técnica k, numa frase de leigo (só o que a luta cumpre: a prova EV1)"""
    t = V.FRASE_DE.get((k, j)) or V.FRASE_DE.get((_caso(k), j)) or V.FRASE[j]; ele = _ele(k)
    if '{deixa}' in t:
        gd = (H.ARTES.get(k) or H.HABILIDADES[k])['g']; d = list(dict.fromkeys(V.DEIXA[c] for c in V.FUNDO_CAMPOS if c in gd)); t = t.replace('{deixa}', ' e '.join(d) + (' valem' if len(d) > 1 else ' vale'))
    return t.replace('{dele}', 'dela' if ele == 'ela' else 'dele').replace('{ele}', ele)


def jeito(f, k): return (f.get('pendor') or {}).get(k)          # o jeito desta técnica neste lutador (a ficha da luta), ou None


# ---------- AS QUE NÃO SÃO DE LUTA (a de fala, a de casa, a de oficina): o jeito viaja dentro do grau ----------
class Grau(int):
    """o grau de quem deu jeito a uma destas: o número de sempre em toda conta, e o H.num (que não conhece a pessoa) lê nele qual número o jeito muda. Assim, quem lê o número da técnica, onde quer que o leia, já lê o dele"""
    jeito = None


def com_jeito(f0, qual):
    """embrulha a função que lê o grau de uma pessoa (habilidade.grau_de, fala._hab; qual(*args): o registro da técnica): o grau de quem deu jeito a uma técnica de V.VIDA sai com o jeito dentro; o dos outros é o de sempre"""
    dela = {j for x in V.VIDA.values() for j in x}
    @functools.wraps(f0)
    def lido(*a, **k):
        g = f0(*a, **k); r = qual(*a, **k); j = r.get('pendor') if isinstance(r, dict) else None
        if j in dela and g is not None: g = Grau(g); g.jeito = j
        return g
    return lido


def _num(f0):
    """embrulha o H.num: o número do grau, com o que o jeito que vem nele muda"""
    @functools.wraps(f0)
    def num(k, campo, g):
        v = f0(k, campo, g)
        if type(g) is not Grau: return v
        x = V.VIDA.get(k, {}).get(g.jeito, {}).get(campo); return v if not x else v + x[1] if x[0] == '+' else math.ceil(v * x[1])
    return num


H.num = _num(H.num)


# ---------- OS GANCHOS (habilidade.py, o bloco do fim) ----------
def gancho(ponto, f0, quem):
    """embrulha a função `ponto` do habilidade.py: quem não tem jeito nem trança (sem a bandeira f['evolui'], no argumento de índice `quem`) passa direto pela de sempre"""
    meu = NA[ponto]
    if quem is None:
        @functools.wraps(f0)
        def sempre(*a, **k): return meu(f0, *a, **k)
        return sempre
    @functools.wraps(f0)
    def so_dele(*a, **k): return meu(f0, *a, **k) if a[quem].get('evolui') else f0(*a, **k)
    return so_dele


@contextlib.contextmanager
def _com_g(k, novo):
    """a linha da técnica k com outros números, só enquanto dura a conta dela"""
    h = H.ARTES.get(k) or H.HABILIDADES[k]; g0 = h['g']; h['g'] = novo
    try: yield
    finally: h['g'] = g0


def mais(v, vezes):
    """o número que o FUNDO engorda: do par, só o primeiro (as rodadas são as mesmas); o inteiro arredonda para o lado que vale mais (11 de carga viram 17; −3 viram −5)"""
    if isinstance(v, (tuple, list)): return (mais(v[0], vezes),) + tuple(v[1:])
    if isinstance(v, bool) or v is None: return v
    if isinstance(v, int): return int(math.copysign(math.ceil(abs(v) * vezes - 1e-9), v))
    return v * vezes


_GF = {}      # {técnica: (a tabela de hoje, a tabela funda)}: feita uma vez, refeita se a linha da técnica trocar de tabela


def _g_fundo(k):
    g0 = (H.ARTES.get(k) or H.HABILIDADES[k])['g']; x = _GF.get(k)
    if not x or x[0] is not g0:
        x = _GF[k] = (g0, {c: tuple(mais(y, V.FUNDO) for y in v) if c in V.FUNDO_CAMPOS else tuple(min(8, y + V.FUNDO_DEFESA) for y in v) if c == 'defesa' and _caso(k) == 'defesa' else v for c, v in g0.items()})
    return x[1]


def g_dele(k, j):
    """a tabela de números da técnica k como ela é na mão de quem lhe deu o jeito j (os outros números são os de sempre): é por ela que a mesa diz o que o grau novo mudou"""
    g = _g_fundo(k) if j == 'fundo' and k != 'estanca' else (H.ARTES.get(k) or H.HABILIDADES[k])['g']; mexe = dict(V.VIDA.get(k, {}).get(j, {}), **{c: x for (q, y, c), x in V.NUMERO.items() if (q, y) == (k, j)})
    if j == 'cheio' and k in H.ARTES: mexe['acerto'] = ('+', V.CHEIO[0])
    if j == 'fundo' and k == 'estanca': mexe['cura'] = ('x', V.ESTANCA_FUNDO)
    um = lambda v, x: v + x[1] if x[0] == '+' else max(1, v - x[1]) if x[0] == '-' else math.ceil(v * x[1]) if isinstance(v, int) else v * x[1]
    return {c: tuple(um(v, mexe[c]) for v in vs) if c in mexe else vs for c, vs in g.items()}


@contextlib.contextmanager
def _na_mao_de(p):
    """as técnicas com jeito com os números que elas têm na mão desta pessoa, só enquanto a mesa diz o grau que subiu; devolve {técnica: jeito}"""
    js = {k: r['pendor'] for k, r in (p.get('habilidades') or {}).items() if isinstance(r, dict) and r.get('pendor') and r['pendor'] in par(k)}; era = [(h, h['g']) for k in js for h in (H.HABILIDADES[k], H.ARTES.get(k)) if h]
    for k, novo in [(k, g_dele(k, j)) for k, j in js.items()]:
        for h in (H.HABILIDADES[k], H.ARTES.get(k)):
            if h: h['g'] = novo
    try: yield js
    finally:
        for h, g in era: h['g'] = g


def _devolve(S, f, k):
    """SEGUIDO: o fôlego volta (uma vez por turno dele, por técnica)"""
    if f['estado'] != 'pe' or f.get('pd_seg') == [f['turnos_n'], k]: return
    f['pd_seg'] = [f['turnos_n'], k]; tinha = f['fol']; f['fol'] = min(f['folmax'], f['fol'] + V.SEGUIDO)
    if f['fol'] > tinha: _HB()._conta(S, 'seguido'); _L().diz(S, f"    {inteiro(k, 'seguido')}: 1 de fôlego volta a {f['nome']}")


def _fecha(S, f):
    """FECHADO: a Defesa a mais até o começo do próximo turno dele"""
    if f['estado'] == 'pe': f['fechou'] = V.FECHADO; f['evolui'] = True; _HB()._conta(S, 'fechado')


def _n(f0, f, k, campo):
    v = f0(f, k, campo); x = V.NUMERO.get((k, jeito(f, k), campo))
    return v if not x else v + x[1] if x[0] == '+' else v * x[1] if x[0] == 'x' else max(1, v - x[1])


def _comeco(f0, S, f):
    f.pop('fechou', None); f.pop('pele_k', None); pele = f.pop('pele_pv', None); r = f0(S, f)
    if pele and f['estado'] == 'pe' and f['pv'] >= pele[1]: _devolve(S, f, pele[0])      # a Pele de Ferro, seguida: chegou ao turno sem perder vida
    return r


def _golpe_antes(f0, S, a, e, w, livre, extra):
    hg = f0(S, a, e, w, livre, extra)
    k = a['_arte']['k'] if a.get('_arte') else hg.get('decl') or ('varrida' if livre == 'a varrida' else None); j = jeito(a, k) if k else None
    if j: hg['pd'] = k                                      # a técnica com jeito que este golpe leva (o `acertou` a lê)
    if j == 'fechado': _fecha(S, a)                         # (a mira fecha quando se mira, não quando se atira: `_faz`)
    return hg


def _defesa_mais(f0, S, e): return f0(S, e) + max(0, (e.get('fechou') or 0) - (e.get('pele_f') or 0))      # (com a Pele de Ferro ou a guarda, vale a maior)


def _acertou(f0, S, a, e, w, j, dano, *x):
    k = (a.get('_hg') or {}).get('pd'); jt = jeito(a, k) if k else None
    if jt == 'fundo' and k not in H.ARTES:                  # o Corte Fundo, a Rasteira (a Arte engorda no `_arte_efeitos`)
        with _com_g(k, _g_fundo(k)): r = f0(S, a, e, w, j, dano, *x)
    else: r = f0(S, a, e, w, j, dano, *x)
    if jt == 'seguido' and dano > 0: _devolve(S, a, k)
    return r


def _tira_turno(a, e, k, gr):
    """a trança com o Tranco dentro tira o turno deste inimigo agora? (tantas vezes por luta quantas ele tirava; nunca da cabeça firme, nem de quem já o perdeu)"""
    us = _HB()._an(k, 'tranco', gr, 0) if (H.ARTES.get(k) or {}).get('tranca') else 0
    return bool(us) and a['usos'].get(k, 0) < us and e['firme_cabeca'] <= 0 and not e['perde_turno'] and _L()._pode_perder(e)


def _sem(k, c): return {x: v for x, v in H.ARTES[k]['g'].items() if x != c}


def _arte_efeitos(f0, S, a, e, w, x, *y):
    k = x['k']
    if jeito(a, k) == 'fundo':
        with _com_g(k, _g_fundo(k)): return f0(S, a, e, w, x, *y)
    h = H.ARTES[k]
    with _com_g(k, _sem(k, 'afasta') if h['g'].get('afasta') and _tira_turno(a, e, k, x['gr']) else h['g']): r = f0(S, a, e, w, x, *y)      # (com a que empurra: quem perde o turno cai ali mesmo, e o empurrão fica para quando o Tranco já não pega)
    if h.get('tranca') and e['estado'] == 'pe':
        if _tira_turno(a, e, k, x['gr']): a['usos'][k] = a['usos'].get(k, 0) + 1; _HB()._tranco(S, a, e, x['gr'])
        if e.get('id'): e.setdefault('tr_levou', {})[k] = (e.get('tr_levou') or {}).get(k, 0) + 1      # quem a leva três vezes e sai vivo pega o jeito dela (`volta`)
    return r


def _arte_custo(f0, S, f, k, w):
    fo, mn = f0(S, f, k, w); return (fo, max(1, mn - V.POUPADO)) if mn and jeito(f, k) == 'poupado' else (fo, mn)


def _arte_lance(f0, S, a, e, w, k, gr):
    jt = jeito(a, k)
    if jt == 'cheio':                                       # o acerto e o dano a mais moram na arma só enquanto dura o lance (o dois 1 pode quebrá-la no meio: o acerto se desfaz pela diferença)
        fm = w['fmult']; w['acerto'] += V.CHEIO[0]; w['fmult'] = fm * (1 + V.CHEIO[1])
        try: return f0(S, a, e, w, k, gr)
        finally: w['acerto'] -= V.CHEIO[0]; w['fmult'] = fm
    pv = e['pv']; r = f0(S, a, e, w, k, gr)
    if jt == 'seguido' and e['pv'] < pv: _devolve(S, a, k)
    return r


def _arte_faz(f0, S, f, k, alvo=None, casa=None):
    j = jeito(f, k)
    if H.ARTES[k].get('tranca'): return _tranca_faz(f0, S, f, k, alvo, casa)
    if not j: return f0(S, f, k, alvo, casa)
    HB = _HB(); h = H.ARTES[k]; velho = HB.NOMES[k]; pele = h['alvo'] == 'si' and _caso(k) == 'defesa'; HB.NOMES[k] = inteiro(k, j)      # o registro da luta diz o nome inteiro
    try:
        if pele and j == 'fundo':
            with _com_g(k, _g_fundo(k)): r = f0(S, f, k, alvo, casa)
        else: r = f0(S, f, k, alvo, casa)
    finally: HB.NOMES[k] = velho
    if pele and j == 'seguido': f['pele_pv'] = [k, f['pv']]
    if j == 'fechado' and (h['alvo'] == 'si' or h['porte'] == 'grande'): _fecha(S, f)      # (a que golpeia fecha no próprio golpe)
    return r


def _tranca_faz(f0, S, f, k, alvo, casa):
    """o que a linha da trança leva de uma técnica e o executor da outra não faria: a Defesa num golpe, o recuo num lance de Mana"""
    HB = _HB(); h = H.ARTES[k]; gr = HB.g(f, k); d = HB._an(k, 'defesa', gr, 0); L = _L()
    if d: f['pele_f'] = max(f.get('pele_f') or 0, d); f['pele_k'] = k
    r = f0(S, f, k, alvo, casa)
    if d and f['estado'] == 'pe': L.diz(S, f"    {f['nome']} fica com +{f['pele_f']} na Defesa até o próximo turno")
    if h['porte'] == 'grande' and h['g'].get('recua') and f['estado'] == 'pe' and not S['fim'] and not L._nao_anda(S, f):
        q = HB._desliza(S, f, -L.frente(f), HB._an(k, 'recua', gr), f['nome'])      # (variedade)
        if q: L.diz(S, f"    {f['nome']} recua {q} casa{'s' if q > 1 else ''} sem dar abertura")
    return r


def _arte_pode(f0, S, f, k, *a, **kw):
    if not H.ARTES[k].get('tranca'): return f0(S, f, k, *a, **kw)
    HB = _HB(); w = HB._arte_arma(S, f, k)
    if HB.arma_ok(S, f, k, w): return f0(S, f, k, *a, **kw)
    ar = H.HABILIDADES[k]['armas'] or ()                    # a arma da trança é a que serve às duas (e não a de uma árvore)
    if f['arma']['distancia'] and not f['sem_arma'] and HB._familia(S, f['arma']) in ar: return 'espera', 'inimigo colado: com a arma de perto na mão, não atira'
    return 'nao', f"{HB.nome(k)} pede {'as mãos nuas' if ar == ('punho',) else ' ou '.join(ar) + ' na mão'}"


def _faz(f0, S, f, ac):
    k = ac[1]; j = jeito(f, k) if k not in H.ARTES else None; r = f0(S, f, ac)
    if j == 'seguido' and k == 'ferro_brasa': _devolve(S, f, k)
    if j == 'fechado':
        _fecha(S, f); o = _L().por_nome(S, ac[2]) if k == 'sopro_volta' and len(ac) > 2 and ac[2] else None
        if o: _fecha(S, o)
    return r


def _ata(f0, S, f, nome_alvo=None):
    j = jeito(f, 'estanca')
    if j != 'fundo': r = f0(S, f, nome_alvo)
    else:                                                   # a vida que a atadura devolve, metade a mais (a base e a parte da pilha)
        c0, l0 = H.ESTANCA_CURA, H.ESTANCA_LEVANTA; g = H.HABILIDADES['estanca']['g']; H.ESTANCA_CURA = tuple(x * V.ESTANCA_FUNDO for x in c0); H.ESTANCA_LEVANTA = l0 * V.ESTANCA_FUNDO      # (e a de quem o Grão-Mestre levanta do chão)
        try:
            with _com_g('estanca', dict(g, cura=tuple(x * V.ESTANCA_FUNDO for x in g['cura'])) if 'cura' in g else g): r = f0(S, f, nome_alvo)
        finally: H.ESTANCA_CURA, H.ESTANCA_LEVANTA = c0, l0
    if j == 'seguido': _devolve(S, f, 'estanca')
    return r


def _sem_o_jeito(f, resto):
    """o jeito escrito depois do nome curto da técnica (o apelido, ou um pedaço do nome) também sai da ordem: `fazer tranco, fechado em guarda 1`, `fazer brasa fundo sempre`"""
    pal = resto.split(); pd = f.get('pendor') or {}; so = lambda x: _liso(x.strip(','))
    if len(pal) < 3 or pal[0].lower() != 'fazer' or not pd: return resto
    for i in range(2, len(pal)):
        if so(pal[i]) == 'em': break                        # dali em diante é o alvo
        ks = [k for k, j in pd.items() if so(pal[i]) in map(_liso, V.JEITO[j])]; dito = ' '.join(so(x) for x in pal[1:i]); k = H.chave(dito) if ks else None
        cs = [k] if k in ks else [q for q in ks if k is None and all(x in _liso(_HB().nome(q)).split() for x in dito.split())]
        if len(cs) == 1: return ' '.join(pal[:i - 1] + [pal[i - 1].rstrip(',')] + pal[i + 1:])
    return resto


def _ordem(f0, S, f, resto):
    """o nome inteiro também é entendido: `fazer corte de brasa, fundo em guarda 1` é `fazer corte de brasa em guarda 1`; e o "no" de dentro do nome que o jogador deu é do nome, e não o alvo (`fazer corte no escuro em
    guarda 1`: quem escreve `no guarda 1` tem o "no" lido como "em" antes de a ordem chegar aqui)"""
    pal = resto.split(); cru = lambda ws: ['em' if w in V.NOME_LIGA else w for w in map(_liso, ws) if w not in ('o', 'a', 'os', 'as')]
    for n in sorted([H.HABILIDADES[k]['ordem'].split() for k in f.get('hab') or {} if (H.ARTES.get(k) or {}).get('tranca')] if pal and pal[0].lower() == 'fazer' else (), key=lambda n: -len(n)):
        i = next((i for i in range(len(pal), 1, -1) if cru(pal[1:i]) == cru(n)), None)
        if i: return f0(S, f, ' '.join(pal[:1] + n + pal[i:]))      # (o nome da trança vem antes: no Corte Seguido, o "seguido" é do nome, e não o jeito de outra)
    for k in f.get('pendor') or {}:
        n = _HB().nome(k).split(' ', 1)[-1]; resto = re.sub(rf"\b({re.escape(n)}),?\s+(?:{'|'.join(V.JEITO[f['pendor'][k]])})\b", r'\1', resto, flags=re.I)
    return f0(S, f, _sem_o_jeito(f, resto))


def _linha(f0, S, f):
    t = f0(S, f); t = t.replace('com a Pele de Ferro (', f"com {_HB().nome(f['pele_k'])} (") if f.get('pele_k') else t
    return t + (f" · fechado (+{f['fechou']} na Defesa até o próximo turno)" if f.get('fechou') and f['estado'] == 'pe' else '')


def _linha_hab(f0, E, p, pid, k, reg, fl=None):
    t = f0(E, p, pid, k, reg, fl); j = reg.get('pendor') if isinstance(reg, dict) else None
    if (H.ARTES.get(k) or {}).get('tranca') and any(x['chave'] == k for x in p.get('trancas') or []): t = f"TÉCNICA {'SUA' if p.get('jogador') else 'SÓ DESTA PESSOA'}: " + t
    if j in par(k): t = t.replace(f"**{_HB().Nome(k)}**", f"**{_HB().Nome(k)}, {flex(k, j)}**", 1)
    if j == 'poupado': t = re.sub(r'(\d+) de Mana', lambda m: f"{max(1, int(m.group(1)) - V.POUPADO)} de Mana", t, count=1)      # (o preço que a mesa diz é o que ele paga)
    return t


def _sobe(f0, E, pid, k=None):
    """o grau que sobe: com o nome inteiro, e com os números que a técnica tem na mão dele (o catálogo novo diz o que o grau mudou); depois, as perguntas que o Adepto abriu"""
    HB = _HB(); L = []
    with _na_mao_de(E['gente'].get(pid) or {}) as js:
        for x in f0(E, pid, k):
            for q, j in js.items():
                n, m = HB.Nome(q), flex(q, j)
                if x.startswith(f'★ {n.upper()} SOBE'): x = x.replace(f'★ {n.upper()} SOBE', f'★ {n.upper()}, {m.upper()}, SOBE', 1); break
                if x.startswith(f'{n}: '): x = f'{n}, {m}: ' + x[len(n) + 2:]; break
            L.append(x)
    return L + no_caderno(E, pid) + _pega_o_jeito(E, pid)


def _volta(f0, E, S, f, pid, ja=()): return f0(E, S, f, pid, ja) + _conta_par(E, S, f, pid) + _levou(E, S, f, pid)


def _ver(f0, k=None):
    if k and not H.chave(k):                                # a trança mora no save, e o `ver` não o abre
        try: import estado; estado.carrega()
        except (SystemExit, OSError, ValueError, KeyError): pass
    c = H.chave(k) if k else None; t = f0(k); ps = par(c) if c else ()
    return t + (f"\n  no {H.GRAUS[V.GRAU]} ela ganha um jeito, para a vida toda: " + ' · '.join(f"{l}) {flex(c, j)}: {frase(c, j)}" for l, j in zip('ab', ps)) if ps else '')


def _ver_arte(f0, k):
    L_ = f0(k); h = H.ARTES[k]
    if h.get('tranca'):
        i = L_[0].index(' · alvo: '); L_[0] = f"  a TRANÇA {_HB().de(h['de'][0])} com {_HB().nome(h['de'][1])} ({'paga Mana, como a grande' if h['porte'] == 'grande' else 'um golpe'})" + L_[0][i:]
        if h['g'].get('tranco'): L_.append('  tira o turno do inimigo, vezes por luta: ' + ' · '.join(f"{H.CURTO[i]} {x}" for i, x in enumerate(h['g']['tranco'])))
    return L_


def _robo_quer(f0, S, f, k, inim, pagou):
    """o robô (a gente do mundo que copiou a trança) solta a que prende de perto como solta um golpe: a regra da raiz, que prende de longe quem ainda vem, nunca a deixaria sair"""
    h = H.ARTES[k]; HB = _HB()
    if not (h.get('tranca') and h['porte'] == 'pequena'): return f0(S, f, k, inim, pagou)
    fora = ['prende'] + (['afasta'] if f['usos'].get(k, 0) < HB._an(k, 'tranco', HB.g(f, k), 0) or HB._arte_arma(S, f, k)['distancia'] else [])      # (e a que empurra, enquanto o Tranco dela pega, também sai como um golpe; o tiro que joga para trás é um tiro)
    with _com_g(k, {c: v for c, v in h['g'].items() if c not in fora}): return f0(S, f, k, inim, pagou)


NA = dict(n=_n, comeco=_comeco, golpe_antes=_golpe_antes, defesa_mais=_defesa_mais, acertou=_acertou, _arte_efeitos=_arte_efeitos, _arte_custo=_arte_custo, _arte_lance=_arte_lance, arte_faz=_arte_faz, faz=_faz, ata=_ata,
          ordem=_ordem, linha=_linha, _linha_hab=_linha_hab, sobe=_sobe, ver=_ver, arte_pode=_arte_pode, volta=_volta, _ver_arte=_ver_arte, _robo_quer=_robo_quer)


# ---------- a ficha da luta ----------
def da_gente(E, pid, k):
    """o jeito que a gente do mundo com nome deu à técnica dela: pela semente, sempre o mesmo, sem gravar nada"""
    import estado
    ps = par(k); return estado.sorte_fixa(E, f'pendor|{pid}|{k}').choice(ps) if ps else None


def leva(E, pid, p, d, visivel=False):
    """(estado.lutador) o jeito de cada técnica vai à luta com a pessoa: o do personagem, o que ele escolheu; o da gente do mundo, o da semente (na ficha que vai à mesa, só o que se sabe)"""
    if not vale(E): return
    pd = {}
    for k, r in (p.get('habilidades') or {}).items():
        if not isinstance(r, dict) or k in V.VIDA or _HB().grau_de(r) < V.GRAU: continue
        j = r.get('pendor') or (da_gente(E, pid, k) if not p.get('jogador') and not visivel else None)
        if j: pd[k] = j
    if pd: d['pendor'] = pd


def ficha(F, p, hb):
    """(pessoas.ficha) F['pendor'] {técnica: jeito} e a bandeira F['evolui'], só de quem tem jeito em técnica que está acesa e no Adepto; os outros levam a ficha de sempre"""
    pd = {k: j for k, j in (p.get('pendor') or {}).items() if hb.get(k, -1) >= V.GRAU and j in par(k)} if isinstance(p.get('pendor'), dict) else {}
    if pd: F['pendor'] = pd; F['evolui'] = True
    if any((H.ARTES.get(k) or {}).get('tranca') for k in hb): F['evolui'] = True


def _curto(k, j):
    """o jeito em poucas palavras, para a linha das ORDENS DE AGORA, que é cortada no tamanho do celular (a frase inteira ficava em "depois dele...")"""
    return V.CURTA[j] if j in V.CURTA and (k, j) not in V.FRASE_DE and (_caso(k), j) not in V.FRASE_DE else frase(k, j)


def nas_ordens(S, f, out):
    """(agora.opcoes) as ORDENS DE AGORA com o nome inteiro e com o que o jeito faz"""
    for o in out:
        if (H.ARTES.get(o.get('k')) or {}).get('tranca'): o['faz'] = faz_diz(o['k'], _HB().g(f, o['k']))
        j = jeito(f, o.get('k'))
        if j and not o['nome'].endswith(flex(o['k'], j)): o['nome'] += ', ' + flex(o['k'], j); o['faz'] = o.get('faz') or '' if j == 'poupado' else (o['faz'] + '; ' if o.get('faz') else '') + _curto(o['k'], j)      # (a poupada: o preço da linha já é o dela)


# ---------- o registro (estado.py): o que se grava, e o que os invariantes conferem ----------
def reg_erro(k, r):
    """o jeito escrito no registro da técnica cabe nela? (None: cabe)"""
    j = r.get('pendor')
    if j is None: return None
    ps = par(k)
    if not ps: return f'{k}: esta técnica não ganha jeito'
    if j not in ps: return f'{k}: o jeito é {ps[0]} ou {ps[1]} (veio "{j}")'
    return None if r.get('grau', 0) >= V.GRAU else f'{k}: o jeito vem no {H.GRAUS[V.GRAU]}'


def verbo_pendor(E, p, k, r, val, ef, tipo):
    """['pessoa', id, 'hab.CHAVE', 'pendor', JEITO]: grava, uma vez, para a vida toda. Com None: desfaz, só no evento em que a volta com o mestre se cumpre (marca.pendor_volta de hoje), ou na mão do Mestre"""
    import estado
    n = H.HABILIDADES[k]['nome']
    if val is None:
        v = (p.get('marca') or {}).get('pendor_volta')
        if not r.get('pendor'): return estado._erro(ef, f'{n} não tem jeito a desfazer')
        if tipo != 'mestre' and not (isinstance(v, dict) and v.get('chave') == k and v.get('dia') == E['relogio']['dia']): return estado._erro(ef, f'o jeito {_HB().de(k)} é para a vida toda (a volta atrás é uma só, com um mestre: `evolui.py volta`)')
        r.pop('pendor'); return None
    if r.get('pendor'): return estado._erro(ef, f"{n} já tem o jeito dela ({r['pendor']}): é para a vida toda")
    e = reg_erro(k, dict(r, pendor=val))
    if e: return estado._erro(ef, e)
    r['pendor'] = val


# ---------- o caderno do turno: a pergunta abre sozinha, e a resposta se cumpre com um comando ----------
def faltam(p):
    """as técnicas do personagem que chegaram ao Adepto e ainda não têm jeito, na ordem em que ele as aprendeu (a que já está em treino de trança não pergunta: ela vai sumir)"""
    vai = ((p.get('marca') or {}).get('tranca') or {}).get('de') or ()
    return [k for k, r in (p.get('habilidades') or {}).items() if isinstance(r, dict) and _HB().grau_de(r) >= V.GRAU and not r.get('pendor') and par(k) and k not in vai]


def _do_jogador(E, pid):
    p = E['gente'].get(pid); return p if isinstance(p, dict) and p.get('jogador') and p.get('estado') == 'vivo' and isinstance(E.get('turno'), dict) else None


def _abertas(E, tipo=None): return [q for q in E['turno'].get('perguntas') or [] if isinstance(q.get('evolui'), dict) and (tipo is None or q['evolui'].get('tipo') == tipo)]
def _por_cumprir(E): return [r for r in E['turno'].get('respondidas') or [] if isinstance(r.get('evolui'), dict) and not r['evolui'].get('feito')]


def _pergunta(E, texto, opcoes, marca):
    """abre a pergunta no caderno, com a marca que diz ao `cumpre` o que fazer com a resposta"""
    import turno
    t = turno.pergunta(E, texto, opcoes); E['turno']['perguntas'][-1]['evolui'] = marca
    return t.rstrip('.')


def no_caderno(E, pid):
    """a pergunta de cada técnica que chegou ao Adepto sem jeito (até V.ABERTAS de cada vez): chamado quando um grau sobe e quando o turno fecha. Devolve as linhas da mesa"""
    p = _do_jogador(E, pid)
    if not p or not vale(E): return []
    ja = {q['evolui'].get('k') for q in _abertas(E, 'pendor') + _por_cumprir(E)}; out = []; HB = _HB()
    for k in faltam(p):
        if k in ja: continue
        if len(_abertas(E, 'pendor')) >= V.ABERTAS: break
        a, b = par(k); n = _pergunta(E, f"{HB.Nome(k)} quer um jeito, e é para a vida toda:", [f"a={flex(k, a).upper()}: {frase(k, a)}", f"b={flex(k, b).upper()}: {frase(k, b)}"], dict(tipo='pendor', pid=pid, k=k, a=a, b=b))
        out.append(f"{HB.Nome(k)} está no {H.GRAUS[HB.grau_de(p['habilidades'][k])]} e quer um jeito: {n}")
    return out + _oferece(E, pid)


def _limpa(E, pid):
    """as perguntas daqui que já não valem saem do caderno: quem morreu, a técnica esquecida ou que virou trança, o jeito dado de viva voz"""
    p = _do_jogador(E, pid) if pid else None; f = set(faltam(p)) if p and vale(E) else set()
    fica = lambda m: p and m.get('pid') == pid and (m.get('k') in f if m.get('tipo') == 'pendor' else recusa_tranca(p, *m['de']) is None)
    E['turno']['perguntas'] = [q for q in E['turno']['perguntas'] if not isinstance(q.get('evolui'), dict) or fica(q['evolui'])]
    return p


def larga_a_que_foi(E, pid):
    """(habilidade.esquece e o fecho do turno) o treino da trança acaba quando uma das duas já não está na mão: a MESA o mandava treinar até o comando dizer que não"""
    import estado
    p = _do_jogador(E, pid); t = ((p or {}).get('marca') or {}).get('tranca'); foi = [k for k in t['de'] if k not in (p.get('habilidades') or {})] if isinstance(t, dict) else []
    if not foi: return ''
    estado.aplica(E, 'habilidade', [['pessoa', pid, 'marca.tranca', 'poe', None]], onde=p['lugar'], quem=[pid], texto=f"{p['nome']} larga a trança em treino, {t['nome']}: não tem mais {_HB().nome(foi[0])}")
    return f" {t['nome'][:1].upper()}{t['nome'][1:]} não se trança mais sem {_ele(foi[0])}: o treino da trança se perdeu."


def no_fecho(E):
    """(turno.fecha) as perguntas daqui que já não valem saem, e as que faltam entram: a técnica que subiu pela árvore, pela classe ou pela mão do Mestre"""
    import estado
    pid = estado.eu(E)
    if pid and vale(E): larga_a_que_foi(E, pid)
    return no_caderno(E, pid) if _limpa(E, pid) else []


def _vez(blocos, falta):
    """quantos blocos agora: os que o comando disse, 2 se não disse, e nunca mais do que faltam"""
    if blocos is not None and not (str(blocos).isdigit() and int(blocos)): sys.exit(f'blocos=N: um número de blocos, de 1 para cima (veio "{blocos}")')
    return max(1, min(int(blocos) if blocos else 2, falta))


def manda(E):
    """(turno.responde e turno.livre) a linha que lembra o Mestre de cumprir"""
    return ['Para cumprir a escolha da técnica: `python3 evolui.py cumpre`.'] if isinstance(E.get('turno'), dict) and _por_cumprir(E) else []


def recusa_fecha(E):
    """(turno.fecha, o gancho dos módulos) o turno não fecha com a escolha respondida e por cumprir"""
    return [f"falta cumprir a escolha da técnica ({r['texto'].split(' andam ')[0] if r['evolui'].get('tipo') == 'tranca' else r['texto'].split(' quer um jeito')[0]}: {r['opcao']}): `python3 evolui.py cumpre`" for r in _por_cumprir(E)]


def _adia(x): return bool(re.fullmatch(V.DEPOIS, _liso(str(x)).strip(' .!')))


def _qual(k, x):
    """o jeito dito: a letra, ou o nome dele no masculino ou no feminino, ou None"""
    ps = par(k); x = (x or '').strip().lower().rstrip('.)')
    if x in ('a', 'b') and ps: return ps['ab'.index(x)]
    if any(y in V.NEGA for y in re.findall(r'\w+', _liso(x))): return None      # "não quero o fundo", "menos o seguido": quem decide é o Mestre, que leu a frase
    c = [j for j in ps if x == j or re.search(rf"\b(?:{'|'.join(map(re.escape, V.JEITO[j]))})\b", x)]
    return c[0] if len(c) == 1 else None


def escolhe(E, pid, k, x):
    """grava o jeito da técnica (x: a, b ou o nome dele). Uma vez, para a vida toda"""
    import estado
    p = E['gente'][pid]; HB = _HB(); k = H.chave(k) or sys.exit(f'técnica desconhecida: "{k}"'); reg = (p.get('habilidades') or {}).get(k)
    if not vale(E): sys.exit('o jeito das técnicas ainda não entrou neste mundo: `python3 evolui.py entrada`')      # (sem o marco a luta não o leria: não se grava o que não vale)
    if not isinstance(reg, dict): sys.exit(f"{p['nome']} não tem {HB.nome(k)}")
    ps = par(k) or sys.exit(f"{HB.Nome(k)} não ganha jeito (só as que se mandam fazer)")
    if HB.grau_de(reg) < V.GRAU: sys.exit(f"{HB.Nome(k)} ainda não chegou ao {H.GRAUS[V.GRAU]}: é lá que {_ele(k)} ganha o jeito")
    if reg.get('pendor'): sys.exit(f"{inteiro(k, reg['pendor'])}: já tem jeito, e é para a vida toda (a volta atrás é uma só, com um mestre: `python3 evolui.py volta {k} com=PID`)")
    j = _qual(k, x) or sys.exit(f"o jeito {HB.de(k)} é a) {flex(k, ps[0])} ou b) {flex(k, ps[1])} (veio \"{x}\")")
    estado.aplica(E, 'habilidade', [['pessoa', pid, f'hab.{k}', 'pendor', j]], onde=p['lugar'], quem=[pid], texto=f"{p['nome']}: {inteiro(k, j)}, para a vida toda")
    E['turno']['perguntas'] = [q for q in E['turno']['perguntas'] if not (isinstance(q.get('evolui'), dict) and q['evolui'].get('tipo') == 'pendor' and q['evolui'].get('k') == k)]
    nm = HB.nome(k).split(' ', 1)[-1].lower()
    return f"★ {(HB.Nome(k) + ', ' + flex(k, j)).upper()}: {frase(k, j)}. É para a vida toda." + ('' if k == 'estanca' or k in V.VIDA else f" Na luta: `fazer {H.HABILIDADES[k].get('ordem') or nm}`.")


def _some(ks, p):
    """a linha da escolha que já não tem o que cumprir"""
    t = ' e '.join(_HB().nome(k) for k in ks); return f"{t[:1].upper()}{t[1:]}: já não há o que escolher ({'saiu da mão dele, ou já tem o jeito dela' if p else 'quem ia escolher morreu'}). Nada mudou."


def cumpre(E, nome=None):
    """cumpre as respostas do caderno que são daqui, na ordem em que vieram (nome: o da trança, quando o que ele escreveu não serve)"""
    rs = _por_cumprir(E)
    if not rs: sys.exit('não há escolha de técnica respondida por cumprir (o jogador responde a pergunta do caderno: `turno.py responde "4b"`)')
    out = []
    for r in rs:
        m = r['evolui']; x = m.get(r['cod']) if r['cod'] != 'livre' else r['opcao']; p = _do_jogador(E, m['pid']); ks = [m['k']] if m['tipo'] == 'pendor' else m['de']
        if not p or (m['k'] not in faltam(p) if m['tipo'] == 'pendor' else any(k not in (p.get('habilidades') or {}) for k in ks)):      # entre a resposta e o comando ela se foi (esquecida, já com jeito, ele morreu): não prende o turno
            out.append(_some(ks, p)); m['feito'] = True; continue
        if m['tipo'] == 'pendor':
            if _qual(m['k'], x) is None and _adia(nome or x) and not any(_qual(m['k'], y) for y in re.findall(r'\w{2,}', _liso(nome or x))):      # "ainda não", "depois": a escolha é para a vida toda, e ninguém é obrigado a fazê-la hoje
                m['feito'] = True; out.append(f"{_HB().Nome(m['k'])} fica por ora sem jeito: a escolha espera por ele."); continue
            if _qual(m['k'], x) is None: sys.exit(f"não entendi o jeito que o jogador quer {_HB().em(m['k'])} (\"{r['opcao']}\"): diga qual com `python3 evolui.py pendor {m['k']} a` (ou b), que a resposta fica cumprida; ou `python3 evolui.py cumpre nome=nao`, para decidir depois")
            out.append(escolhe(E, m['pid'], m['k'], x))
        else: out.append(_cumpre_tranca(E, r, nome))
        m['feito'] = True
    return '\n'.join(out + (no_caderno(E, rs[0]['evolui']['pid'])))


# ---------- a volta atrás: uma na vida, com um mestre da técnica ----------
@contextlib.contextmanager
def _que_se_ensina(k):
    """a conta do ensino (a estima, ou a prata) também para a técnica que só a classe dá (o Golpe de Voto, o Benzimento): desfazer o jeito não é ensiná-la, e o mestre dela pode"""
    h = H.HABILIDADES[k]; o0 = h['origens']; h['origens'] = tuple(o0) + (() if 'Me' in o0 else ('Me',))
    try: yield
    finally: h['origens'] = o0


def volta(E, pid, k, mestre, blocos=None):
    """O JEITO QUE SE DESFAZ (uma vez na vida): 10 blocos de treino com quem tenha a técnica no Mestre, no mesmo lugar, de graça ou pelo preço do ensino dele; no último, o jeito some e a pergunta abre de novo"""
    import estado, ato, tabelas_mundo as M
    HB = _HB(); p = estado.presente(E, pid, 'treinar com o mestre'); k = H.chave(k) or sys.exit(f'técnica desconhecida: "{k}"'); reg = (p.get('habilidades') or {}).get(k) or {}; m = p.get('marca') or {}
    if not reg.get('pendor'): sys.exit(f"{HB.Nome(k)} de {p['nome']} não tem jeito a desfazer")
    if m.get('pendor_volta'): sys.exit(f"{p['nome']} já voltou atrás uma vez na vida ({HB.nome(m['pendor_volta'].get('chave'))}): não há segunda")
    o = E['gente'].get(mestre) or sys.exit(f'não há a pessoa "{mestre}"')
    if mestre == pid: sys.exit('ninguém desfaz o próprio jeito sozinho: é com um mestre')
    if o['estado'] != 'vivo': sys.exit(f"{o['nome']} {estado.morte_diz(E, o)}")
    if estado.onde(E, mestre) != estado.onde(E, pid): sys.exit(f"{o['nome']} não está com {p['nome']}: o treino é junto, no mesmo lugar")
    if HB.grau_de((o.get('habilidades') or {}).get(k)) < V.VOLTA_MESTRE: sys.exit(f"{o['nome']} não tem {HB.nome(k)} no {H.GRAUS[V.VOLTA_MESTRE]}: só um mestre dela desfaz o jeito")
    with _que_se_ensina(k): nao, preco, _ = HB.ensino_conta(E, pid, mestre, k)
    if nao: sys.exit(nao)
    t = m.get('pendor_treino') or {}; feito = t.get('n', 0) if (t.get('chave'), t.get('mestre')) == (k, mestre) else 0; vez = _vez(blocos, V.VOLTA_BLOCOS - feito); parou = None
    if preco:
        cabe = M.JORNADA - ato.jornada(E, mestre)
        if cabe < 1: sys.exit(f"{o['nome']} já deu a jornada de hoje ({M.JORNADA} blocos pagos): treina de novo amanhã")
        pode = min(cabe, p['moedas'] // preco)
        if pode < vez: vez = pode; parou = f"a jornada de {o['nome']} acabou por hoje" if pode == cabe else 'a prata acabou'
    def a_mais(i):
        n_ = feito + i + 1; dia = E['relogio']['dia']; fim_ = n_ >= V.VOLTA_BLOCOS
        paga = [['pessoa', pid, 'moedas', 'soma', -preco], ['pessoa', mestre, 'moedas', 'soma', preco], ['pessoa', mestre, 'marca.jornada_dia', 'poe', dia], ['pessoa', mestre, 'marca.jornada', 'poe', ato.jornada(E, mestre) + 1]] if preco else []
        return paga + ([['pessoa', pid, 'marca.pendor_treino', 'poe', None], ['pessoa', pid, 'marca.pendor_volta', 'poe', dict(chave=k, dia=dia, jeito=reg['pendor'])], ['pessoa', pid, f'hab.{k}', 'pendor', None]] if fim_
                       else [['pessoa', pid, 'marca.pendor_treino', 'poe', dict(chave=k, mestre=mestre, n=n_)]])
    estado.em_cena(E, mestre)
    nb, pq = ato.passa(E, pid, vez, 'habilidade', esforco='pesado', mais=a_mais, com=(mestre,), texto=f"{o['nome']} desfaz com {p['nome']} o jeito {HB.de(k)}", uso='estudo')
    fim = feito + nb >= V.VOLTA_BLOCOS; pq = pq or (parou if not fim else None)
    return (f"{o['nome']} desfaz com {p['nome']} o jeito {HB.de(k)}: {feito + nb} de {V.VOLTA_BLOCOS} blocos de treino juntos" + (f' (pagou {preco * nb} de prata, {preco} o bloco)' if preco else '')
            + ('. O jeito se desfez: é a única volta atrás da vida dele.\n' + '\n'.join(no_caderno(E, pid)) if fim else '.') + (f' PAROU: {pq}' if pq else ''))


# ---------- A TRANÇA: a linha que nasce das duas (a pessoa guarda só `trancas=[{chave, nome, de, dia}]`; os números são sempre os das duas de hoje) ----------
def _pai(k):
    """a técnica como linha de Arte: a Arte é a dela; a declarada se traduz (V.TRADUZ); None para o resto (a passiva, a de fala, a de oficina)"""
    h = H.ARTES.get(k)
    if h or k not in V.TRADUZ or k not in H.HABILIDADES: return h
    b = H.HABILIDADES[k]; return dict(nome=b['nome'], porte='pequena', alvo='um', alc=None, folego=1, acoes=1, cena=None, g={c: tuple(b['g'][de]) for c, de in V.TRADUZ[k].items()})


def _reparte(h): return h['alvo'] in V.AREA or any(x > 1 for x in h['g'].get('golpes') or ())      # nela, o que a outra técnica põe entra mais de uma vez: em cada um dos que pega, ou em cada golpe


def _muitos(h): return h['alvo'] in ('colados', 'volta', 'linha', 'casa') or bool(h['g'].get('ponta')) or any(x > 1 for x in h['g'].get('golpes') or ())      # pega vários, ou bate mais de uma vez


def _papeis(k1, k2):
    """(a que dá o golpe, a que vai dentro dela): manda a que paga Mana; depois, a que pega vários; a que só endurece quem a faz (a Pele de Ferro) vai dentro da outra"""
    peso = lambda k: ((h := _pai(k))['porte'] == 'grande', _muitos(h), h['alvo'] != 'si', h['g'].get('dano', (0,) * 6)[H.GM]); k1, k2 = sorted((k1, k2))      # (no empate, a ordem das chaves: a trança é a mesma dos dois lados)
    return (k1, k2) if peso(k1) >= peso(k2) else (k2, k1)


def _armas(k1, k2):
    """as famílias de arma que servem às duas (None: qualquer uma)"""
    a, b = H.HABILIDADES[k1]['armas'], H.HABILIDADES[k2]['armas']; return b if a is None else a if b is None else tuple(x for x in a if x in b)


def _forte(c, x, y): return min(x, y) if c in V.MENOR_E_MAIS else max(x, y, key=lambda v: abs(v[0]) * v[1] if isinstance(v, (tuple, list)) else abs(v))      # dos dois números do mesmo campo, o que vale mais


def _alcance(a, b, armas):
    """o alcance mais longo dos dois (None: o da arma; '+1': uma casa além do dela; o número: em casas)"""
    import tabelas as T
    base = min((T.FAMILIAS[x]['alcance'] for x in armas or () if x in T.FAMILIAS), default=1); v = lambda x: base if x is None else base + int(x) if isinstance(x, str) else x
    return None if v(a) == v(b) and None in (a, b) else a if v(a) >= v(b) else b      # (no empate vale o da arma: com a lança ele é mais longo)


def _forca(x, porte, mao=None):
    """a força de uma linha num grau, em pontos de vitória: a soma dos números dela pelo peso medido de cada um (V.PESA); `x` é {campo: o número do grau}; `mao`: a mão em que um número vale mais (`_mao`)"""
    n = x.get('golpes') or 1; q = lambda c: abs((x.get(c) or (0, 0))[0]) * (x.get(c) or (0, 0))[1]; d = x.get('dado'); vs = dict(x, dano=x.get('dano', 1.0) * n - 1, dado=0, queima=q('queima'), sangra=q('sangra'), cega=q('cega'), anda=1 if x.get('anda') else 0)
    if d: vs['dado'] = n * sum(int(a) * (int(b) + 1) / 2 for a, b in re.findall(r'(\d+)d(\d+)', d))
    varias = porte == 'pequena' and n > 1
    if varias: vs.update({c: n * vs[c] for c in V.COM_DANO if c in vs})      # (a carga e o fogo entram a cada golpe)
    turno = 0
    if porte == 'pequena' and x.get('tranco'): turno = V.PESA_TRANCO[2] if x.get('afasta') else V.PESA_TRANCO[0] + V.PESA_TRANCO[1] * (x.get('cabeca') or 0)
    if porte == 'pequena' and x.get('tranco') and x.get('quebra'): turno += V.PESA_FURA[1]
    if mao == 'nua': turno += V.PESA_NUA[0] + V.PESA_NUA[1] * max(0, x.get('acerto', 0))
    if mao == 'tiro': turno += V.PESA_JOGA * (x.get('afasta') or 0) + (V.PESA_FURA[0] + V.PESA_FURA[2] * vs['anda'] if x.get('quebra') and n == 1 and not x.get('planta') else 0)
    return V.PESA_BASE[porte] + (V.PESA_VEZES if varias else 0) + (V.PESA_PONTA if porte == 'pequena' and x.get('ponta') else 0) + turno + sum(w[porte == 'grande'] * (vs.get(c) or 0) for c, w in V.PESA.items())


def _cinco(x): return math.floor(20 * x + .5) / 20      # em passos de 5%, que é como a mesa lê


def _encolhe(v, u):
    """o número do efeito com u do que era (nunca some): a fração em passos de 5%, o inteiro para cima"""
    if u == 1 or not v: return v
    if isinstance(v, (tuple, list)): return (max(.05, _cinco(v[0] * u)) if isinstance(v[0], float) else math.ceil(abs(v[0]) * u) * (1 if v[0] > 0 else -1), v[1])
    return max(.05, _cinco(v * u)) if isinstance(v, float) else math.ceil(v * u)


def _mao(porte, g, armas):
    """a mão em que a trança pequena rende mais do que a soma diz. `nua`: a de mãos nuas que enche a cabeça (sem elmo a carga vale em dobro, e cada golpe a mais que pega conta mais; com o Tranco dentro, a conta dele já o sabe).
    `tiro`: a de arco ou besta (jogar para trás quem ainda vem é mais um tiro)"""
    if porte == 'grande' or not armas: return None
    return 'nua' if armas == ('punho',) and 'cabeca' in g and 'tranco' not in g else 'tiro' if all(x in H.TIRO for x in armas) else None


def _piso(g, gb, porte):
    """o acerto que não encolhe: na que paga Mana e na que golpeia vários (também a guarda, em cada um que chega), o que já é dela; na outra, zero"""
    return tuple(min(x, y) if porte == 'grande' or gb.get('ponta') or gb.get('alvos') else min(y, 0) for x, y in zip(gb.get('acerto', (0,) * 6), g['acerto']))


def _cabe(g, gb, porte, mana=0, area=False, so_em=False, mao=None):
    """O TETO (V.TETO): do Grão-Mestre para o Iniciante, cada grau fica com o maior passo de V.TETO_PASSOS que cabe na faixa do porte; e nenhum grau fica acima do seguinte. O que a técnica que dá o golpe traz de seu não
    encolhe: só o acerto e o dano que a trança tem a mais, e o que a outra põe; se nem a metade basta, o golpe da pequena bate mais leve"""
    piso = _piso(g, gb, porte); dela = [c for c in V.CARREGA if c in g and c not in gb]; vale = lambda v: abs(v[0]) * v[1] if isinstance(v, (tuple, list)) else abs(v or 0)
    out = {c: list(v) for c, v in g.items()}; teto = [_forca({c: v[i] for c, v in gb.items()}, porte) + V.TETO_AREA[porte] for i in range(6)] if area else V.TETO['miuda' if 0 < mana <= V.MIUDA else porte]
    if so_em and porte == 'pequena': teto = [t + V.TETO_SO_EM for t in teto]
    for i in reversed(range(6)):
        x = {c: v[i] for c, v in g.items()}; mais = x['acerto'] - piso[i]
        for t, u, leve in V.TETO_PASSOS:
            y = dict(x, acerto=piso[i] + round(mais * t), **{c: _encolhe(x[c], u) for c in dela})
            if 'dano' in x: y['dano'] = x['dano'] if t == leve == 1 else _cinco((1 + (x['dano'] - 1) * t if x['dano'] > 1 else x['dano']) * leve)
            if _forca(y, porte, mao) <= teto[i] + 1e-6: break
        if i < 5:                                           # nenhum grau acima do seguinte (o acerto que já é da que dá o golpe não se mexe)
            y['acerto'] = max(piso[i], min(y['acerto'], out['acerto'][i + 1])); y.update({c: out[c][i + 1] for c in ('dano', *dela) if c in y and vale(y[c]) > vale(out[c][i + 1])})
        for c in y: out[c][i] = y[c]
    g.update({c: tuple(v) for c, v in out.items()})


def _cresce(g, piso):
    """cada grau muda um número: onde as duas somadas ficariam paradas, o acerto a mais da outra chega aos poucos (os graus de baixo ficam com 1 a menos, até o que já é da que dá o golpe); se nele não há o que tirar, é o
    golpe da pequena que cresce 5%"""
    g.update({c: list(g[c]) for c in ('acerto', 'dano') if c in g})
    for i in range(5, 0, -1):
        if any(v[i] != v[i - 1] for v in g.values()): continue
        if g['acerto'][i - 1] > piso[i - 1]: g['acerto'][:i] = [max(p, x - 1) for p, x in zip(piso, g['acerto'][:i])]
        elif 'dano' in g: g['dano'][:i] = [round(max(.5, x - .05), 2) for x in g['dano'][:i]]
    g.update({c: tuple(g[c]) for c in ('acerto', 'dano') if c in g})


def _junta(k1, k2):
    """A LINHA DA TRANÇA: o melhor acerto das duas; o melhor dano (até ×1,40); o que cada uma deixa no outro; o fôlego de uma só. Com uma que paga Mana, sai o lance dela, pelo preço dela, com o que a outra deixa.
    A que pega vários, ou bate mais de uma vez, dá os alvos, os golpes e o dano dela, e o que a outra põe se reparte (V.AREA_*). As duas somadas não passam da faixa de uma Arte do mesmo porte (`_cabe`), e cada grau
    muda um número (`_cresce`). O que a forma não cumpre fica fora da linha (e do texto)"""
    b, l = _papeis(k1, k2); hb, hl = _pai(b), _pai(l); gb, gl = hb['g'], hl['g']; grande = hb['porte'] == 'grande'; armas = _armas(b, l); z = (0,) * 6
    nao = (('quebra',) if grande else ()) + (V.COM_DANO if grande and 'dado' not in gb else ()) + (('recua', 'anda', 'defesa', 'planta') if hb['alvo'] == 'si' else ())
    g = {c: tuple(v) for c, v in gb.items() if c not in nao}; reparte = _reparte(hb)
    if reparte and (grande or hb['alvo'] not in V.AREA): gl = dict(gl, **{c: tuple((round(x * V.AREA_FOGO, 2), n) for x, n in gl[c]) for c in V.AREA_FICA if c in gl})      # metade do fogo e do sangue da outra em cada golpe
    for c in V.CARREGA:
        if c in gl and c not in nao: g[c] = tuple(_forte(c, x, y) for x, y in zip(gb[c], gl[c])) if c in gb else tuple(gl[c])
    g['acerto'] = tuple(max(x, y) for x, y in zip(gb.get('acerto', z), gl.get('acerto', z)))
    if not grande: um = (1.0,) * 6; g['dano'] = tuple(gb.get('dano', um)) if _muitos(hb) else tuple(min(V.TRANCA_DANO, max(x, y)) for x, y in zip(gb.get('dano', um), gl.get('dano', um)))
    meio = lambda x: -(-x // 2)
    if reparte or not grande and gb.get('ponta'): g['acerto'] = tuple(x + meio(y - x) for x, y in zip(gb.get('acerto', z), g['acerto']))      # o acerto a mais da outra, pela metade (também na guarda em riste, que golpeia cada um que chega)
    if hb['alvo'] in V.AREA: g.update({c: tuple(meio(x) for x in g[c]) for c in V.AREA_MEIO if c in g and c not in gb})      # na que pega vários, a corrida e a Defesa também
    if hb['alvo'] in V.AREA and not grande and any(c in g and c not in gb for c in V.AREA_PESA): g['dano'] = tuple(round(x * V.AREA_DANO, 2) for x in g['dano'])      # e a pequena que deixa mais alguma coisa em cada um bate mais leve
    if not (grande and hb['alvo'] == 'linha'): _cabe(g, gb, hb['porte'], hb.get('mana', 0) if grande else 0, area=hb['alvo'] in V.AREA, so_em=bool(hb.get('so_em') or hl.get('so_em')), mao=_mao(hb['porte'], g, armas))      # as duas somadas não passam da faixa de uma Arte do porte dela
    _cresce(g, _piso(g, gb, hb['porte']))
    h = dict(arvore='tranca', ramo=0, porte=hb['porte'], alvo=hb['alvo'], alc=hb['alc'] if grande or hb['alvo'] != 'um' else _alcance(hb['alc'], hl['alc'], armas), g=g, tranca=True, de=tuple(sorted((k1, k2))),
             acoes=hb['acoes'] if grande or hb['acoes'] == 'resto' else max(x for x in (hb['acoes'], hl['acoes']) if x != 'resto'), cena=hb.get('cena') or hl.get('cena') or 'o duelo')
    if grande: h.update({c: hb[c] for c in ('mana', 'contra', 'voa') if c in hb})
    else: h['folego'] = max(hb['folego'], hl['folego'])
    for c in ('so_em', 'escudo', 'pv', 'parte'):            # o que uma das duas pede (o estado do outro, o escudo, o sangue), a trança também pede
        if hb.get(c) or hl.get(c): h[c] = hb.get(c) or hl.get(c)
    return h


def _traz(h, k, o):
    """a técnica k deixa na trança h alguma coisa que a outra (o) sozinha não daria?"""
    a, b, g = _pai(k), _pai(o), h['g']; ga, gb = a['g'], b['g']; num = lambda x, c, falta: x.get(c, (falta,) * 6)[3]; leva = [c for c in V.CARREGA if c != 'planta' and any(ga.get(c) or ())]
    if leva and not any(c in g for c in leva): return False      # tudo o que ela deixa no inimigo se perderia (a brasa num sinal que não fere): a trança teria o nome das duas e faria uma só
    if any(c in ga and c in g and (c not in gb or any(_forte(c, x, y) != y for x, y in zip(ga[c], gb[c]))) for c in V.CARREGA if c != 'planta'): return True
    if 'dado' in ga or _muitos(a): return True              # é dela a forma do golpe
    if h['alvo'] == 'um' and h['alc'] == a['alc'] != b['alc']: return True
    return num(g, 'acerto', 0) - num(gb, 'acerto', 0) >= V.TRAZ[0] or h['porte'] == 'pequena' and not _muitos(h) and num(g, 'dano', 1.0) - num(gb, 'dano', 1.0) >= V.TRAZ[1] - 1e-9      # (na conta da trança, já com o teto)


def recusa_par(k1, k2):
    """por que estas duas técnicas não se trançam (None: trançam)"""
    HB = _HB(); N = HB.Nome
    if k1 == k2: return 'são a mesma técnica'
    for k in (k1, k2):
        h = _pai(k)
        if not h or H.apelao(k) or any(h.get(c) for c in V.UMA_VEZ) or any(c not in V.CONHECE for c in h['g']): return f'{N(k)} não se trança com nada'
    b, l = _papeis(k1, k2); hb, hl = _pai(b), _pai(l)
    if hl['porte'] == 'grande': return 'duas que pagam Mana não se trançam'
    if _armas(k1, k2) == (): return 'não há arma que sirva às duas'
    if (hb.get('escudo') or hl.get('escudo')) and _armas(k1, k2) and not any(__import__('tabelas').FAMILIAS[x]['maos'] == 1 for x in _armas(k1, k2) if x != 'punho' and x in __import__('tabelas').FAMILIAS): return 'uma pede o escudo no braço e uma arma de uma mão, e a outra não deixa'
    if _muitos(hl): return f'{N(b)} e {HB.nome(l)} não cabem no mesmo gesto'
    if hb.get('so_em') and hl.get('so_em'): return 'cada uma pede o inimigo de um jeito'
    if hl.get('so_em') and hb['alvo'] != 'um': return 'uma só pega quem está de um jeito, e a outra não escolhe um inimigo'
    h = _junta(k1, k2); g = h['g']
    if h['alvo'] not in ('um', 'si') and any(any(g.get(c) or ()) for c in V.CONTROLE): return 'derrubar, prender ou tirar o turno de muitos de uma vez não se trança'
    if 'puxa' in g and 'afasta' in g: return 'uma puxa e a outra empurra'
    if 'planta' in g and ('anda' in g or 'recua' in g): return 'uma pede o pé parado e a outra anda'
    if h['acoes'] == 0 and any(g.get('recua') or ()): return 'a que sai sem gastar ação vem antes do golpe, e o recuo da outra tiraria você de perto na hora de bater'      # (o Berro de Feira com o Passo Fantasma: medido contra quatro, 7 pontos abaixo de quem não tem nada, e 19 abaixo do Berro sozinho, em 800 lutas; e é para a vida)
    if h['porte'] == 'grande' and h['mana'] <= V.MIUDA and any(g.get('anda') or ()): return 'a corrida do tiro não cabe num gesto tão curto'      # (o Dardo a 1 de Mana, com a corrida: o arqueiro foge todo turno de graça; medido contra quem chega, 34 pontos em 1.000 lutas)
    for k, o in ((k1, k2), (k2, k1)):
        if not _traz(h, k, o): return f'{N(k)} não deixaria nada na outra'
    if h['porte'] == 'pequena' and any(g.get('prende') or ()) and any(g.get('tranco') or ()): return 'prender e tirar o turno no mesmo golpe não deixa o outro lutar'      # (medido, o Agarrão com o Tranco: 18 pontos já com o golpe mais leve)
    return 'as duas juntas não cabem na mão de ninguém' if tuple(sorted((k1, k2))) in V.NAO_TRANCA else None


def pares():
    """todos os pares que se trançam hoje (a prova EV15 mede cada um)"""
    ks = [k for k in list(H.ARTES) + list(V.TRADUZ) if not (H.ARTES.get(k) or {}).get('tranca')]
    return [(a, b) for i, a in enumerate(ks) for b in ks[i + 1:] if recusa_par(a, b) is None]


def _pct(x): return f'{round(100 * x)}%'
def _casas(n): return f"{n} casa{'s' if n > 1 else ''}"


def preco_diz(h):
    """o preço inteiro da trança. (o jogador de guerra) A pergunta, que é para a vida, calava as ações: a da Guarda de Ponta gasta o resto do turno, e muita das que pagam Mana, duas"""
    return (f"{h['mana']} de Mana" if h['porte'] == 'grande' else f"{h['folego']} de fôlego" + (' além do da arma' if h['alvo'] != 'si' else '')) + (f" e {_pct(h['pv'])} da sua vida cheia" if h.get('pv') else '') + {0: ', sem gastar ação', 1: '', 2: ' e 2 ações', 'resto': ' e o resto do turno'}[h['acoes']]


def _em_quem(so):
    """em quem a trança de `so_em` pega, em palavras: "só em quem está no chão, preso ou tonto", "só em quem o acertou por último" """
    q = [V.ESTADOS.get(x, x) for x in so]; que = [x[4:] for x in q if x.startswith('que ')]; esta = [y for x in q if not x.startswith('que ') for y in x.split(' ou ')]; ou = lambda xs: ', '.join(xs[:-1]) + ' ou ' + xs[-1] if len(xs) > 1 else xs[0]
    return 'só em quem ' + ou((['está ' + ou(esta)] if esta else []) + que)


def _e(xs): return xs[0] if len(xs) == 1 else ', '.join(xs[:-1]) + ' e ' + xs[-1] if xs else ''


def faz_diz(k, gr):
    """o que a trança faz no grau de quem a tem, numa linha de leigo, lida da linha dela (k: a chave, ou a linha). Só diz o que a luta cumpre (a prova EV8)"""
    import tabelas_build as TB, agora
    h = H.ARTES[k] if isinstance(k, str) else k; g = h['g']; gr = max(0, min(H.GM, gr)); v = lambda c, falta=0: g[c][gr] if c in g else falta; b, _ = _papeis(*h['de']); ar = _armas(*h['de'])
    dela = _pai(b)['g'] if h['porte'] == 'grande' else {}; novo = lambda c: v(c) and not (c in dela and dela[c][gr] == g[c][gr] and c in V.JA_DIZ and re.search(V.JA_DIZ[c], o))      # (o que a frase da que paga Mana já conta não se diz duas vezes)
    seco = 'um tiro' if ar and all(x in H.TIRO for x in ar) else 'um golpe'; so = False
    if h['porte'] == 'grande': o = TB.faz(b, gr) or agora.ARTE_GRANDE_FAZ.get(b) or H.ARTES[b]['faz']
    elif g.get('ponta'): o = 'até o próximo turno, cada um que chegar leva o golpe'
    elif h['alvo'] != 'um': o = f"{seco} em até {v('alvos', 1)} {'colados' if h['alvo'] == 'colados' else 'inimigos'}"
    elif v('golpes', 1) > 1: o = f"{v('golpes')} {seco.split()[1]}s na mesma ação"
    else: o = seco + ('' if h['alc'] is None else ' a uma casa além do alcance da arma,' if isinstance(h['alc'], str) else ' de perto,' if h['alc'] == 1 else f" a até {_casas(h['alc'])},"); so = True
    if novo('sangra') and h['porte'] == 'grande': o = re.sub(r', ([^,]+) e sangra por \d+ rodadas', r' e \1', o)      # (o Cipó já sangra: vale o sangue mais forte das duas, dito uma vez)
    e = []
    if novo('anda'): e.append(f"antes recua até {_casas(v('anda'))}")
    if novo('queima'): e.append(f"queima {_pct(v('queima')[0])} do dano por {v('queima')[1]} rodadas")
    if novo('sangra'): e.append(f"sangra {_pct(v('sangra')[0])} do dano por {v('sangra')[1]} rodadas")
    if novo('pernas'): e.append('desequilibra até ele cair')
    if novo('cabeca'): e.append('vai deixando tonto até perder o turno')
    if novo('tranco'): e.append(f"tira o turno dele ({v('tranco')} vez{'es' if v('tranco') > 1 else ''} por luta{'; aí ele cai onde está' if v('afasta') else ''})")
    if novo('puxa'): e.append(f"puxa {_casas(v('puxa'))}")
    if novo('afasta'): e.append(f"joga {_casas(v('afasta'))} para trás")
    if novo('prende'): e.append(f"prende por {v('prende')} turno{'s' if v('prende') > 1 else ''}")
    if novo('cega'): e.append(f"tira {abs(v('cega')[0])} do acerto dele no turno seguinte")
    if novo('quebra'): e.append('faz a armadura melhor que a arma proteger menos')
    if novo('recua'): e.append(f"depois recua {_casas(v('recua'))} sem dar abertura")
    if novo('defesa'): e.append(f"deixa você com +{v('defesa')} na Defesa até o próximo turno")
    n = (['só parado'] if v('planta') else []) + (['só com o escudo no braço'] if h.get('escudo') else []) + ([q] if h.get('so_em') and (q := _em_quem(h['so_em'])) not in o else [])
    n += [f"+{v('acerto')} no acerto"] if v('acerto') > 0 else [f"−{-v('acerto')} no acerto"] if v('acerto') < 0 else []
    d = round(100 * (v('dano', 1.0) - 1)); n += [f"{abs(d)}% a {'mais' if d > 0 else 'menos'} de dano"] if h['porte'] == 'pequena' and d else []
    return (o + (' que ' if so else '; ') + _e(e) if e else o.rstrip(',')) + (f" ({', '.join(n)})" if n else '')


# ---------- a trança no catálogo deste comando (estado.carrega a põe; o verbo que a faz nascer, também) ----------
def chave_de(k1, k2, pid): return 'tr_' + '_'.join(sorted((k1, k2))) + f'_{pid}'


def _sem_artigo(n): return n.split(' ', 1)[-1] if n.split(' ', 1)[0] in ('o', 'a', 'os', 'as') and ' ' in n else n


def poe(ch, nome, de):
    """a trança entra nas tabelas como a Arte que é: o executor, o robô, as ordens e a mesa a leem de lá. Sem `arte=True`: quem dá, sorteia ou vende técnica no mundo não a vê"""
    HB = _HB(); import tabelas_arvore, tabelas_build; o = V.TRANCA_ORIGEM
    H.ORIGEM_CURTA.setdefault(o['letra'], o['nome']); H.ORIGEM_DIZ.setdefault(o['nome'], o['diz']); H.ORIGEM_TETO.setdefault(o['nome'], o['teto']); H.ARTE_ARMAS.setdefault('tranca', ())
    h = _junta(*de); b, l = _papeis(*de); h['nome'] = nome; h['faz'] = f'{HB.nome(b)} e {HB.nome(l)} num gesto só'
    cam = next((H.HABILIDADES[k]['caminho'] for k in (b, l) if H.HABILIDADES[k]['caminho'] in H.ARTE_ARMAS), H.HABILIDADES[b]['caminho'])      # a mão que segura o grau dela: a da arma
    tira(ch); H.ARTES[ch] = h
    H.HABILIDADES[ch] = dict(nome=nome, campo='batalhar', tipo='arte', ritmo='mao', custo=H.arte_custo_diz(h), caminho=cam, teto='normal' if h['porte'] == 'pequena' else 'forte', origens=(o['letra'],), armas=_armas(*de),
                             ordem=_sem_artigo(nome).lower(), g=h['g'], medido=None, mede='m', cena=h['cena'], porte=h['porte'], faz=h['faz'], tranca=True)
    HB.NOMES[ch] = nome; H.LUTA += (ch,); H.APELIDOS[_liso(_sem_artigo(nome))] = ch
    if h['alvo'] != 'si': HB.ARTES_GOLPE += (ch,)
    if any(any(h['g'].get(c) or ()) for c in ('cabeca', 'turno', 'tranco')): HB.ARTES_CABECA += (ch,)
    if b in HB.ARTE_FAMILIA: HB.ARTE_FAMILIA[ch] = HB.ARTE_FAMILIA[b]
    if hasattr(getattr(H, 'TC', None), 'DIZ'): H.TC.DIZ.setdefault('tranco', ('vezes por luta que tira o turno', 'n'))      # (com o catálogo novo) o nome deste número na tela da subida


def tira(ch):
    HB = _HB(); H.ARTES.pop(ch, None); H.HABILIDADES.pop(ch, None); HB.NOMES.pop(ch, None); HB.ARTE_FAMILIA.pop(ch, None)
    for n in [n for n, k in H.APELIDOS.items() if k == ch]: H.APELIDOS.pop(n)
    H.LUTA = tuple(k for k in H.LUTA if k != ch); HB.ARTES_GOLPE = tuple(k for k in HB.ARTES_GOLPE if k != ch); HB.ARTES_CABECA = tuple(k for k in HB.ARTES_CABECA if k != ch)


def registra(E):
    """(estado.carrega) as tranças de quem as fez neste mundo entram no catálogo; as de outro mundo, que este comando tenha aberto antes, saem"""
    quer = {t['chave']: t for p in (E.get('gente') or {}).values() if isinstance(p, dict) and p.get('trancas') for t in p['trancas']}
    for ch in [k for k, h in H.ARTES.items() if h.get('tranca') and k not in quer]: tira(ch)
    for ch, t in quer.items():
        if (H.ARTES.get(ch) or {}).get('nome') != t['nome'] and all(_pai(k) for k in t['de']): poe(ch, t['nome'], t['de'])


# ---------- o nome da trança: o motor oferece dois, e o jogador põe o que quiser ----------
def _liso(s):
    """sem acento e minúsculo"""
    import unicodedata; return ''.join(c for c in unicodedata.normalize('NFD', str(s).lower()) if unicodedata.category(c) != 'Mn')


def _partes(k):
    """(o artigo, a cabeça, o resto) do nome da técnica: ('o', 'Corte', 'de Brasa')"""
    p = _HB().nome(k).split(' '); return (p[0], p[1], V.NOME_RESTO.get(p[2], ' '.join(p[2:])) if len(p) == 3 else ' '.join(p[2:])) if p[0] in ('o', 'a', 'os', 'as') and len(p) > 1 else ('o', p[0], ' '.join(p[1:]))


def _concorda(resto, fem):
    """o resto do nome de uma, dito na outra: "Fundo" vira "Funda" numa Estocada; "de Brasa", "que Volta" e "Fantasma" ficam"""
    if not resto or ' ' in resto or resto.lower() in V.INVARIAVEL or resto[-1] not in 'oa': return resto
    return resto[:-1] + ('a' if fem else 'o')


def _traco(k, na=None):
    """o que mais se vê nesta técnica (a chave de V.TRACO), para os nomes que o motor oferece; `na` é a linha da trança: o que se perdeu no caminho não dá nome"""
    h = _pai(k); g = h['g']; tem_ = lambda c: any(g.get(c) or ()) and (na is None or any(na.get(c) or ()))
    if tem_('ponta'): return 'ponta'
    if any(x > 1 for x in g.get('golpes') or ()): return 'golpes'
    if h['alvo'] == 'casa': return 'casa'
    if h['alvo'] != 'um' and h['alvo'] != 'si': return 'area'
    return next((c for c in V.TRACO if tem_(c)), 'longe' if h['alc'] is not None else 'certo')


def nomes(E, p, k1, k2):
    """os nomes que o motor oferece, só os que servem, o melhor primeiro: a cabeça de uma com o resto da outra ("o Passo de Brasa", "o Corte Fantasma"), e o que se vê nas duas ("a Raposa que Queima")"""
    b, l = _papeis(k1, k2); a1, c1, r1 = _partes(b); a2, c2, r2 = _partes(l); out = []
    peso = lambda r: 2 if not r or r in V.NOME_FRACO else 0 if ' ' in r or r.lower() in V.INVARIAVEL[:1] else 1      # "de Brasa" e "Fantasma" dizem mais do que "Fundo"; "de Gancho", de quem não tem resto, é o último
    if c1 == c2 and r1 and r2: seca, longa = (r1, r2) if ' ' not in r1 else (r2, r1); out.append((0, f"{a1} {c1} {seca} {longa}" if ' ' not in seca else f"{a1} {c1} {seca} e {longa}"))      # o Corte Fundo de Brasa
    else: out += [(peso(o_r), f"{a} {c} {_concorda(o_r, a in ('a', 'as')) if o_r else 'de ' + o_c}") for (a, c), (o_c, o_r) in (((a1, c1), (c2, r2)), ((a2, c2), (c1, r1)))]
    na = _junta(k1, k2)['g']; x, y = V.TRACO.get(_traco(b, na)), V.TRACO.get(_traco(l, na)); tr = [f'{x[0]} {y[1]}', f'{y[0]} {x[1]}'] if x and y and x != y else []
    out = [t for _, t in sorted(((w, t) for w, t in out if w < 2 and t not in V.NOME_FEIO), key=lambda z: z[0])], [t for w, t in out if w == 2 and t not in V.NOME_FEIO]
    todos = out[0][:1] + tr[:1] + out[0][1:] + tr[1:] + out[1] + [f'o Golpe de {c}' for c in (c1, c2)] + [f'a Trança de {c}' for c in (c1, c2)]
    return [n for n in dict.fromkeys(todos) if nome_ruim(E, n) is None]


def _um_so(x):
    """a palavra no singular (flores: flor; luzes: luz; canções: canção; punhais: punhal), só para saber o artigo; e se ela estava no plural"""
    if len(x) < 3 or not x.endswith('s') or _liso(x) in V.NOME_SINGULAR_S or x.endswith('ês'): return x, False
    if x in V.NOME_UM: return V.NOME_UM[x], True
    for fim, um in (('ões', 'ão'), ('ães', 'ão'), ('ãos', 'ão'), ('ais', 'al'), ('éis', 'el'), ('óis', 'ol'), ('uis', 'ul'), ('ens', 'em'), ('ins', 'im'), ('uns', 'um'), ('ons', 'om'), ('res', 'r'), ('zes', 'z')):
        if x.endswith(fim) and not (fim == 'res' and _liso(x[:-1]) in V.NOME_ELA): return x[:-len(fim)] + um, True
    return x[:-1], True


def _artigo(ps):
    """o artigo que falta, deduzido das primeiras palavras: "a Ventania", "o Trovão", "as Garras do Lobo", "os Mil Cortes", "o Quebra-Ossos" (o jogador sempre pode dizê-lo ele mesmo)"""
    x = ps[0].lower(); conta = _liso(x) in V.NOME_CONTA
    if conta and V.NOME_CONTA[_liso(x)]: return V.NOME_CONTA[_liso(x)]
    if conta and len(ps) > 1: x = ps[1].lower()
    if '-' in x and _liso(x.split('-')[0]) in V.NOME_VERBO: return 'o'
    x, muitos = _um_so(x.split('-')[0]); r = _liso(x)
    ela = r in V.NOME_ELA or r not in V.NOME_ELE and (r.endswith(V.NOME_ELA_FIM) or x.endswith(V.NOME_ELA_FIM_TIL)); return ('a' if ela else 'o') + ('s' if muitos or conta else '')


def arruma_nome(txt):
    """o nome como ele se guarda: sem aspas nem ponto, com o artigo (o que falta se deduz da primeira palavra) e as maiúsculas de nome de técnica"""
    n = re.sub(r'\s+', ' ', re.sub(r'["“”«»`.!]', ' ', re.sub(r'[’‘´]', "'", str(txt)))).strip().strip("'")      # (o apóstrofo do teclado do celular é outro)
    n = re.sub(r'^(?:o nome (?:é|e|dela é)|com o nome|que se chame|quero que se chame|chama-se|chamar|nome(?=\s*:)|pode ser|quero|vai ser|trançar|trancar)(?:\s*:\s*|\s+|$)', '', n, flags=re.I).strip()
    n = re.sub(r'^chama (?=[A-ZÀ-Þ])', '', n)               # "chama Noite sem Lua" dá o nome; a Chama Viva e "chama viva" são o nome
    if not n: return n
    ps = n.split(' ')
    if ps[0].lower() not in ('o', 'a', 'os', 'as') or len(ps) == 1: ps = [_artigo(ps)] + ps
    return ps[0].lower() + ' ' + ' '.join(x.lower() if x.lower() in ('de', 'da', 'do', 'das', 'dos', 'e', 'que', 'com', 'sem', 'por', 'para', 'a', 'o', 'as', 'os', 'à', 'às', 'pelo', 'pela', 'um', 'uma') + V.NOME_LIGA and 0 < i < len(ps) - 2 else x[:2].lower() + x[2:3].upper() + x[3:] if re.match(r"[dD]'.", x) else x[:1].upper() + (x[1:].lower() if len(x) > 1 and x.isupper() else x[1:]) for i, x in enumerate(ps[1:]))


def nome_ruim(E, nome, menos=None):
    """por que este nome não serve a uma técnica (None: serve): ele vira ordem na luta (`fazer NOME em ALVO`), e nada pode se confundir com ele. `menos`: a chave da própria trança (que já pode estar no catálogo deste comando)"""
    import tabelas_unicas as U, tabelas as T
    s = _sem_artigo(nome); ps = _liso(s).split()
    if all(x in V.SIM + ('o', 'a', 'os', 'as', 'um', 'uma') for x in ps): return 'falta o nome que ela leva'
    if not re.fullmatch(r"[A-Za-zÀ-ÖØ-öø-ÿ' -]+", s): return 'o nome é só de letras'
    if not V.NOME_LETRAS[0] <= sum(c.isalpha() for c in s) <= len(s) <= V.NOME_LETRAS[1] or len(ps) > V.NOME_PALAVRAS: return f'o nome tem de {V.NOME_LETRAS[0]} a {V.NOME_LETRAS[1]} letras, e até {V.NOME_PALAVRAS} palavras'
    ruim = next((x for x in ps if x in V.NOME_NAO), None)
    ruim = ruim or next((f'sem {y}' for x, y in zip(ps, ps[1:]) if x == 'sem' and y in V.NOME_SEM), None)
    if ruim: return f'"{ruim}" já é das ordens da luta'
    if any(_liso(_sem_artigo(h['nome'])) == _liso(s) or _liso(k) == _liso(s) for k, h in H.HABILIDADES.items() if k != menos) or _liso(s) in {_liso(a) for a, k in H.APELIDOS.items() if k != menos}: return f'já há uma técnica com o nome {s}'
    dona = next((k for k in H.HABILIDADES if k != menos for j in par(k) if _liso(s) == _liso(f'{_sem_artigo(H.HABILIDADES[k]["nome"])} {flex(k, j)}')), None)
    if dona: return f"{s} já é o nome inteiro {_HB().de(dona)}"
    if _liso(s) in {_liso(x) for x in T.FEITICOS} | {_liso(x).replace('-', ' ') for x in T.FEITICOS}: return f'{s} já é um feitiço'
    if ps[0] in {w for k in U.HABS for w in U.palavras(U.hab(k))}: return f'a ordem "fazer {ps[0]}" já é de uma habilidade de classe: comece o nome por outra palavra'
    if any(_liso(_sem_artigo(t['nome'])) == _liso(s) for p in (E.get('gente') or {}).values() if isinstance(p, dict) for t in p.get('trancas') or [] if t.get('chave') != menos): return f'já há uma técnica com o nome {s}'
    return None


# ---------- quem pode, e o que se grava ----------
def cabem(p): nv = p.get('nivel') or 1; return next(n for lim, n in V.TRANCA_CABEM if nv >= lim)      # quantas tranças a pessoa faz na vida, pelo nível
def gastas(p): return {k for t in (p.get('trancas') or []) if isinstance(t, dict) for k in t.get('de') or ()} if isinstance(p, dict) else set()      # as técnicas que viraram trança: somem para sempre


def so_caminho(p):
    """{técnica: a trança}: as que viraram trança e a pessoa não tem mais (a assinatura que a classe deu depois fica): o nó de sempre que as dá abre o degrau de cima, e mais nada; o de Arte, nem isso"""
    hb = p.get('habilidades') if isinstance(p, dict) and isinstance(p.get('habilidades'), dict) else {}; return {k: t['nome'] for t in (p or {}).get('trancas') or [] for k in t['de'] if k not in hb}


_NO = {}      # as que viraram trança de quem a árvore está mostrando agora (o arvore._ef_diz não recebe a pessoa)


def na_arvore(ponto, f0):
    """embrulha o arvore.py: quem não trançou nada vê a árvore de sempre; quem trançou lê, no nó da técnica que se foi, que ele é só caminho"""
    NOS = f0.__globals__['NOS']
    def troca(t, n):
        for h, nm in _NO.items():
            if any(e[0] == 'hab' and e[1] == h for e in n['ef']): t = re.sub(r'(?:, nasce [^()]*(?: \(o apelão\))? \(ocupa vaga\))|(?: \(nasce [^()]*; ocupa vaga\))', f' (já virou {nm}, e não volta' + (')' if n.get('arte') else ': o nó é só caminho)'), t, count=1)
        return t
    if ponto == '_ef_diz': return functools.wraps(f0)(lambda n, *a, **k: troca(f0(n, *a, **k), n) if _NO else f0(n, *a, **k))
    @functools.wraps(f0)
    def com_a_pessoa(p, *a, **k):
        _NO.clear(); _NO.update(so_caminho(p)); r = f0(p, *a, **k)
        if not _NO: return r
        if ponto == 'recusa':                               # o nó de Arte não abre degrau nenhum: sem a técnica, não daria nada (e isso se diz antes do degrau que falta, para ninguém gastar ponto no caminho)
            n = NOS.get(a[0]) or {}; h = next((e[1] for e in n.get('ef') or () if e[0] == 'hab' and e[1] in _NO), None); return f"{H.HABILIDADES[h]['nome']} já virou {_NO[h]}, e não volta: este nó não daria mais nada" if h and n.get('arte') else r
        return '\n'.join(next((troca(l, n) for n in NOS.values() if f"[{n['chave']}, " in l and 'já virou' not in l), l) for l in r.split('\n'))
    return com_a_pessoa


def recusa_aprende(p, k):
    """(estado e habilidade) a técnica que virou trança não se aprende de novo; a que é a assinatura da classe a classe ainda dá (quem chama a deixa passar)"""
    t = next((t for t in p.get('trancas') or [] if k in (t.get('de') or ())), None)
    return f"{H.HABILIDADES[k]['nome']} já virou {t['nome']} na mão de {p['nome']}: a técnica que se trança não se aprende de novo" if t else None


def barra(p, k):
    e = recusa_aprende(p, k)
    if e: sys.exit(e)


def colhe(p, ks):
    """(o Eco de Golpe, a aposta e o olho de quem assiste a um duelo: catalogo.py, duelo.py) destas técnicas, as que esta pessoa pode colher de vista: a que já virou trança na mão dela não volta, e a trança dos outros só
    se pega levando-a três vezes (`_levou`) ou pela cópia de sempre. Devolve o mesmo tipo que recebeu: a lista, ou o {técnica: conta}"""
    fora = gastas(p); serve = [k for k in ks if k not in fora and not (H.ARTES.get(k) or {}).get('tranca')]; return {k: ks[k] for k in serve} if isinstance(ks, dict) else serve


def some_de_vez(p, k):
    """(habilidade.esquece) o aviso antes de esquecer a trança: nem ela nem as duas que ela gastou voltam"""
    ns = [_HB().nome(x) for t in p.get('trancas') or () if t.get('chave') == k for x in t['de']]
    return f"{_HB().Nome(k)} é trança: esquecida, some para sempre" + (f", e {' e '.join(ns)} também não voltam" if ns else '') + ". Nada mudou. Se é isso mesmo: `python3 habilidade.py esquece \"" + _sem_artigo(_HB().nome(k)) + "\" mesmo`"


def nao_se_ensina(p, k):
    """(ensino.pedido, antes do dado) por que pedir a alguém que ensine esta técnica seria pedir à toa (None: vale): ela já virou trança na mão dele, ou é das que ninguém ensina"""
    return recusa_aprende(p, k) or (f"{_HB().Nome(k)} não se ensina (vem {', '.join(H.ORIGEM_DIZ[x] for x in H.letras_origem(k))})" if 'Me' not in H.HABILIDADES[k]['origens'] else None)


def recusa_tranca(p, k1, k2):
    """por que esta pessoa não trança estas duas agora (None: trança). O número de lutas ganhas é da pergunta, não daqui"""
    HB = _HB(); hb = p.get('habilidades') or {}
    for k in (k1, k2):
        r = hb.get(k)
        if not isinstance(r, dict): return f"{p['nome']} não tem {HB.nome(k)}"
        if r.get('classe'): return f"{HB.Nome(k)} é a assinatura da classe: não se trança"
        if HB.grau_de(r) < V.TRANCA_GRAU: return f"{HB.Nome(k)} ainda não chegou ao {H.GRAUS[V.TRANCA_GRAU]}"
    n = len(p.get('trancas') or []); return recusa_par(k1, k2) or (f"{p['nome']} já fez {n} (uma até o nível 29, duas até o 59, três depois)" if n >= cabem(p) else None)      # (o par que nunca se trança diz isso antes da conta, que muda com o nível)


def verbo_tranca(E, pid, p, op, val, ef, tipo):
    """['pessoa', id, 'tranca', 'faz', {nome, de: [K1, K2]}]: num golpe só, as duas saem e a trança entra, no menor grau das duas. É para sempre"""
    import estado
    if tipo not in estado.HAB_SOBE_EVENTOS: return estado._erro(ef, 'a trança só nasce em evento ' + ', '.join(estado.HAB_SOBE_EVENTOS))
    if op != 'faz' or not isinstance(val, dict) or not isinstance(val.get('nome'), str) or not isinstance(val.get('de'), (list, tuple)) or len(val['de']) != 2: return estado._erro(ef, "use ['pessoa', id, 'tranca', 'faz', {nome, de: [CHAVE, CHAVE]}]")
    if p.get('estado') == 'morto': return estado._erro(ef, f"{p['nome']} morreu: não aprende nem sobe")
    k1, k2 = sorted(val['de']); ch = chave_de(k1, k2, pid); e = next((f'habilidade desconhecida: "{k}"' for k in (k1, k2) if k not in H.HABILIDADES), None) or recusa_tranca(p, k1, k2) or nome_ruim(E, val['nome'], menos=ch)
    if e: return estado._erro(ef, e)
    HB = _HB(); hb = p['habilidades']; a, b = sorted((hb[k1], hb[k2]), key=lambda r: (HB.grau_de(r), r.get('marcas', 0))); g = HB.grau_de(a)
    fs = sorted({(x.get('dia', 0), x.get('como', '')) for r in (a, b) for x in r.get('feitos') or []})[:2]
    while g >= 4 and len(fs) < g - 3: g -= 1                 # (o Mestre que veio pela árvore não tem o feito: a trança espera por ele no Perito)
    for k in (k1, k2): hb.pop(k)
    dia = E['relogio']['dia']; p.setdefault('trancas', []).append(dict(chave=ch, nome=val['nome'], de=[k1, k2], dia=dia)); poe(ch, val['nome'], [k1, k2])
    hb[ch] = dict(grau=g, marcas=max(H.MARCAS[g], a.get('marcas', 0)), origem=V.TRANCA_ORIGEM['nome'], desde=dia, dia_grau=None, feitos=[dict(dia=d, como=c) for d, c in fs])
    e = estado._hab_reg_erro(p, ch, hb[ch])
    if e: return estado._erro(ef, e)


def erros(p):
    """(estado.valida) o que não pode estar escrito nas tranças de uma pessoa"""
    ts = p.get('trancas'); hb = p.get('habilidades') or {}
    if ts is None: return []
    if not isinstance(ts, list) or any(not isinstance(t, dict) or not isinstance(t.get('nome'), str) or not isinstance(t.get('chave'), str) or not isinstance(t.get('de'), list) or len(t['de']) != 2 or not isinstance(t.get('dia'), int) for t in ts): return ['as tranças são uma lista de {chave, nome, de: [duas técnicas], dia}']
    P = [f"a trança {t['nome']} vem de técnica que não existe: {k}" for t in ts for k in t['de'] if k not in H.HABILIDADES] + [f"{t['nome']} não está no catálogo (evolui.registra)" for t in ts if t['chave'] not in H.HABILIDADES]
    if len(ts) > max(n for _, n in V.TRANCA_CABEM): P.append(f'{len(ts)} tranças: ninguém faz mais de {max(n for _, n in V.TRANCA_CABEM)}')
    P += [f"{k} virou {t['nome']} e ainda está na mão" for t in ts for k in t['de'] if k in hb and not (isinstance(hb[k], dict) and hb[k].get('classe'))]
    return P


# ---------- as duas andam se procurando: o contador, a pergunta, o treino ----------
def _conta_par(E, S, f, pid):
    """(habilidade.volta) a luta ganha, dura, em que duas técnicas que se trançam saíram as duas: conta para o par. Só no personagem"""
    p = E['gente'][pid]; hb = p.get('habilidades') or {}
    if not p.get('jogador') or not vale(E) or f['estado'] == 'morto' or S.get('fim') != f['lado'] or (S.get('dureza') or {}).get(f['lado'], 0) < V.TRANCA_DUREZA: return []
    us = [k for k, n in sorted((f.get('hab_usos') or {}).items()) if n > 0 and isinstance(hb.get(k), dict) and not hb[k].get('classe') and _pai(k)]; ps = dict((p.get('marca') or {}).get('pares') or {})
    novos = [f'{a}+{b}' for i, a in enumerate(us) for b in us[i + 1:] if recusa_par(a, b) is None]
    for x in novos: ps[x] = ps.get(x, 0) + 1
    if novos and max(ps[x] for x in novos) <= V.TRANCA_LUTAS and len(p.get('trancas') or []) < cabem(p):      # a mesa diz qual par mais andou junto (uma linha por luta, e só até a pergunta abrir)
        x = max(novos, key=lambda y: ps[y]); a, b = x.split('+'); S.setdefault('hab_mesa', []).append((pid, f"{_HB().Nome(a)} e {_HB().nome(b)} andaram junt{'as' if _os2(a, b) == 'as duas' else 'os'} ({ps[x]} de {V.TRANCA_LUTAS} lutas ganhas para se trançarem)"))
    return [['pessoa', pid, 'marca.pares', 'poe', ps]] if novos else []


def _pares_de(p):
    """[(lutas, k1, k2)] dos pares contados que ele ainda tem na mão, os que mais andaram juntos primeiro"""
    hb = p.get('habilidades') or {}; ps = (p.get('marca') or {}).get('pares') or {}
    return sorted(((n, *x.split('+')) for x, n in ps.items() if all(k in hb for k in x.split('+'))), key=lambda t: (-t[0], t[1:]))


def _os2(k1, k2): return 'as duas' if _fem(k1) and _fem(k2) else 'os dois'


def _na_besta(p, h):
    """a trança que na besta soma a metade diz isso a quem usa a besta, já na pergunta, que é para a vida (na luta, a linha dela o diz: agora.py)"""
    N = _HB().novas; ar = _armas(*h['de']); return f" ({N.N.NA_BESTA})" if ((p.get('maestria') or {}).get('besta') or 0) > 0 and h['porte'] == 'pequena' and ar != ('besta',) and (ar is None or 'besta' in ar) and any(x in N.N.MEIA_NA_BESTA for x in h['de']) else ''


def _pergunta_tranca(E, pid, k1, k2, lutas):
    """abre a pergunta da trança: o que ela faz, o preço, e o nome (dois do motor, ou o dele)"""
    HB = _HB(); p = E['gente'][pid]; h = _junta(k1, k2); g = min(HB.grau_de(p['habilidades'][k]) for k in (k1, k2)); ns = nomes(E, p, k1, k2)[:2]; dois = _os2(k1, k2); f = faz_diz(h, g)
    txt = (f"{HB.Nome(k1)} e {HB.nome(k2)} andam se procurando na sua mão ({lutas} lutas ganhas com {dois}). Trançar {dois} numa técnica só, que ninguém mais tem? {f[:1].upper()}{f[1:]}{_na_besta(p, h)}; {preco_diz(h)}, uma vez por turno. "
           f"Pede {V.TRANCA_BLOCOS} blocos de treino, e é para a vida: {dois} somem{', com o jeito que têm' if any(p['habilidades'][k].get('pendor') for k in (k1, k2)) else ''}, e sobra uma vaga. Que nome ela leva? Um destes, ou o que você escrever")
    return _pergunta(E, txt, [f"{l}=TRANÇAR: {n}" for l, n in zip('ab', ns)] + [f"{'abc'[len(ns)]}=ainda não"], dict(tipo='tranca', pid=pid, de=[k1, k2], **dict(zip('ab', ns)), nao='abc'[len(ns)]))


def _oferece(E, pid):
    """a pergunta da trança, se há um par maduro (três lutas ganhas, as duas no Adepto), uma de cada vez"""
    p = E['gente'][pid]; m = p.get('marca') or {}
    if m.get('tranca') or _abertas(E, 'tranca') or len(_abertas(E)) >= V.ABERTAS or any(r['evolui'].get('tipo') == 'tranca' for r in _por_cumprir(E)): return []
    for n, k1, k2 in _pares_de(p):
        if n >= V.TRANCA_LUTAS and n >= (m.get('pares_nao') or {}).get(f'{k1}+{k2}', -99) + V.TRANCA_DE_NOVO and recusa_tranca(p, k1, k2) is None: return [f"{_HB().Nome(k1)} e {_HB().nome(k2)} andam se procurando: {_pergunta_tranca(E, pid, k1, k2, n)}"]
    return []


def pede_tranca(E, pid, k1, k2):
    """o Mestre abre a pergunta quando o jogador a pede (depois de um "ainda não", ou fora da ordem); as três lutas continuam a valer"""
    HB = _HB(); p = E['gente'][pid]; k1, k2 = sorted(H.chave(k) or sys.exit(f'técnica desconhecida: "{k}"') for k in (k1, k2)); n = ((p.get('marca') or {}).get('pares') or {}).get(f'{k1}+{k2}', 0)
    e = recusa_tranca(p, k1, k2)
    if e: sys.exit(e)
    if n < V.TRANCA_LUTAS: sys.exit(f"{HB.Nome(k1)} e {HB.nome(k2)}: {n} de {V.TRANCA_LUTAS} lutas ganhas com {_os2(k1, k2)} (de dureza {V.TRANCA_DUREZA} ou mais)")
    if (p.get('marca') or {}).get('tranca'): sys.exit('já há uma trança em treino')
    E['turno']['perguntas'] = [q for q in E['turno']['perguntas'] if not (isinstance(q.get('evolui'), dict) and q['evolui'].get('tipo') == 'tranca')]
    return f"{HB.Nome(k1)} e {HB.nome(k2)}: {_pergunta_tranca(E, pid, k1, k2, n)}"


def _cumpre_tranca(E, r, nome=None):
    """a resposta da trança: o nome (o a, o b, ou o que ele escreveu) abre o treino; "ainda não" guarda a pergunta para mais tarde"""
    import estado
    m = r['evolui']; pid = m['pid']; p = E['gente'][pid]; HB = _HB(); k1, k2 = m['de']; x = nome or (r['opcao'] if r['cod'] == 'livre' else m.get(r['cod']) if r['cod'] != m['nao'] else None)
    if r['cod'] == 'livre' and not nome and str(x).strip().lower().rstrip(').') in ('a', 'b', 'c'): y = str(x).strip().lower().rstrip(').'); x = None if y == m['nao'] else m.get(y)
    if x is None or _adia(x):
        n = ((p.get('marca') or {}).get('pares') or {}).get(f'{k1}+{k2}', 0); ja = dict((p.get('marca') or {}).get('pares_nao') or {}, **{f'{k1}+{k2}': n})
        estado.aplica(E, 'habilidade', [['pessoa', pid, 'marca.pares_nao', 'poe', ja]], onde=p['lugar'], quem=[pid], texto=f"{p['nome']} ainda não trança {HB.nome(k1)} com {HB.nome(k2)}")
        return f"{HB.Nome(k1)} e {HB.nome(k2)} seguem cada um{'a' if _os2(k1, k2) == 'as duas' else ''} por si (a pergunta volta depois de mais {V.TRANCA_DE_NOVO} lutas ganhas com {_os2(k1, k2)}, ou quando ele quiser: `python3 evolui.py tranca {k1} {k2}`)."
    nm = arruma_nome(x); e = nome_ruim(E, nm) or recusa_tranca(p, k1, k2)
    if e: sys.exit(f'{e}. Nada foi gravado: `python3 evolui.py cumpre nome="OUTRO NOME"` (ou `nome=nao`, para ainda não)')
    estado.aplica(E, 'habilidade', [['pessoa', pid, 'marca.tranca', 'poe', dict(de=[k1, k2], nome=nm, n=0)]], onde=p['lugar'], quem=[pid], texto=f"{p['nome']} começa a trançar {HB.nome(k1)} com {HB.nome(k2)}: {nm}")
    return f"A TRANÇA COMEÇA: {nm}, {HB.de(k1)} com {HB.nome(k2)}. Faltam {V.TRANCA_BLOCOS} blocos de treino (`python3 evolui.py treina`); até lá, {_os2(k1, k2)} seguem como são, e o nome ainda se troca (`python3 evolui.py nome \"...\"`)."


def troca_nome(E, pid, txt):
    """o nome da trança em treino se troca até ela nascer (e nunca mais)"""
    import estado
    p = E['gente'][pid]; t = (p.get('marca') or {}).get('tranca')
    if not isinstance(t, dict): sys.exit(f"{p['nome']} não tem trança em treino: o nome da que já nasceu é para sempre")
    nm = arruma_nome(txt); e = nome_ruim(E, nm)
    if e: sys.exit(f'{e}. O nome segue o de antes: {t["nome"]}')
    estado.aplica(E, 'habilidade', [['pessoa', pid, 'marca.tranca', 'poe', dict(t, nome=nm)]], onde=p['lugar'], quem=[pid], texto=f"{p['nome']} troca o nome da trança: {t['nome']} vira {nm}"); return f"O nome da trança é {nm} (era {t['nome']})."


def larga(E, pid):
    """a trança que ainda está em treino se larga: os blocos feitos se perdem, as duas seguem como são, e a pergunta volta como a de quem disse "ainda não"."""
    import estado
    p = E['gente'][pid]; t = (p.get('marca') or {}).get('tranca'); HB = _HB()
    if not isinstance(t, dict): sys.exit(f"{p['nome']} não tem trança em treino (a que já nasceu é para sempre)")
    ks = '+'.join(sorted(t['de'])); m = p['marca']; ja = dict(m.get('pares_nao') or {}, **{ks: (m.get('pares') or {}).get(ks, 0)})
    estado.aplica(E, 'habilidade', [['pessoa', pid, 'marca.tranca', 'poe', None], ['pessoa', pid, 'marca.pares_nao', 'poe', ja]], onde=p['lugar'], quem=[pid], texto=f"{p['nome']} larga a trança em treino: {t['nome']}")
    return f"{t['nome'][:1].upper() + t['nome'][1:]} fica pelo caminho: o treino feito se perde ({t.get('n', 0)} de {V.TRANCA_BLOCOS} blocos), e {HB.nome(t['de'][0])} e {HB.nome(t['de'][1])} seguem como são."


def treina(E, pid, blocos=None):
    """O TREINO QUE FECHA A TRANÇA: 10 blocos dele com ele mesmo, onde estiver; no último, as duas somem e ela nasce"""
    import estado, ato
    HB = _HB(); p = estado.presente(E, pid, 'treinar a trança'); t = (p.get('marca') or {}).get('tranca')
    if not isinstance(t, dict): sys.exit(f"{p['nome']} não tem trança em treino (a pergunta abre sozinha: três lutas ganhas com duas técnicas que se trançam, as duas no {H.GRAUS[V.TRANCA_GRAU]})")
    k1, k2 = t['de']; ch = chave_de(k1, k2, pid); e = recusa_tranca(p, k1, k2) or nome_ruim(E, t['nome'], menos=ch)
    if e:
        estado.aplica(E, 'habilidade', [['pessoa', pid, 'marca.tranca', 'poe', None]], onde=p['lugar'], quem=[pid], texto=f"{p['nome']} larga a trança: {e}")
        return f"A TRANÇA NÃO FECHA MAIS: {e}. O treino dela se perdeu."
    feito = t.get('n', 0); vez = _vez(blocos, V.TRANCA_BLOCOS - feito); g = min(HB.grau_de(p['habilidades'][k]) for k in (k1, k2)); velhos = (HB.nome(k1), HB.nome(k2))
    def a_mais(i):
        n_ = feito + i + 1
        return [['pessoa', pid, 'marca.tranca', 'poe', None], ['pessoa', pid, 'tranca', 'faz', dict(nome=t['nome'], de=[k1, k2])]] if n_ >= V.TRANCA_BLOCOS else [['pessoa', pid, 'marca.tranca', 'poe', dict(t, n=n_)]]
    nb, pq = ato.passa(E, pid, vez, 'habilidade', esforco='pesado', mais=a_mais, texto=f"{p['nome']} treina {t['nome']}", uso='estudo')
    fim = feito + nb >= V.TRANCA_BLOCOS
    if not fim: return f"{t['nome'][:1].upper()}{t['nome'][1:]}: {feito + nb} de {V.TRANCA_BLOCOS} blocos de treino." + (f' PAROU: {pq}' if pq else '')
    _limpa(E, pid)
    return (f"★ NASCE UMA TÉCNICA SUA: {t['nome'].upper()} ({H.GRAUS[HB.grau_de(E['gente'][pid]['habilidades'][ch])]}): {faz_diz(ch, g)}. {velhos[0][:1].upper()}{velhos[0][1:]} e {velhos[1]} se foram para sempre; sobra uma vaga. "
            f"Na luta: `fazer {H.HABILIDADES[ch]['ordem']}`. Guarde o segredo: quem a levar {V.TRANCA_COPIA} vezes numa luta e sair vivo pega o jeito dela." + (f' PAROU: {pq}' if pq else ''))


# ---------- a cópia: o segredo tem de ser guardado ----------
def _levou(E, S, f, pid):
    """(habilidade.volta) a pessoa com nome que levou a trança três vezes nesta luta e saiu viva: fica marcada (o `sobe`, depois de a luta fechar, vê se ela pega o jeito)"""
    p = E['gente'][pid]
    if p.get('jogador') or f['estado'] == 'morto': return []
    ks = [k for k, n in (f.get('tr_levou') or {}).items() if n >= V.TRANCA_COPIA and k not in (p.get('habilidades') or {}) and (H.ARTES.get(k) or {}).get('tranca')]
    return [['pessoa', pid, 'marca.tranca_vista', 'poe', ks[0]]] if ks else []


def _pega_o_jeito(E, pid):
    """(habilidade.sobe, depois da luta) quem levou a trança três vezes a pega, no Iniciante, da cópia (sem o jeito, e até o Mestre), se tem a arma dela e uma vaga. É do Mestre: o jogador só descobre quando a levar"""
    import estado
    p = E['gente'].get(pid) or {}; k = (p.get('marca') or {}).get('tranca_vista') if isinstance(p.get('marca'), dict) else None
    if not k or p.get('estado') != 'vivo': return []
    HB = _HB(); ar = (H.HABILIDADES.get(k) or {}).get('armas'); ma = p.get('maestria') if isinstance(p.get('maestria'), dict) else {}
    pega = k in H.ARTES and k not in (p.get('habilidades') or {}) and HB.vagas_livres(p, k) >= 1 and (ar is None or any((ma.get(x) or 0) > 0 for x in ar))
    ef = [['pessoa', pid, 'marca.tranca_vista', 'poe', None]] + ([['pessoa', pid, 'habilidade', 'aprende', dict(chave=k, origem='copia')]] if pega else [])
    estado.aplica(E, 'habilidade', ef, onde=p['lugar'], quem=[pid], texto=f"(só o Mestre) {p['nome']} " + ('pegou o jeito' if pega else 'não pegou o jeito') + f' {HB.de(k)}')
    return [f"(só o Mestre) levou {HB.nome(k)} {V.TRANCA_COPIA} vezes ou mais e pegou o jeito: agora a faz, no {H.GRAUS[0]}"] if pega else []


# ---------- a mesa ----------
def voce(E):
    """(a MESA, em "Você") no máximo uma linha, e só quando há treino daqui pela metade"""
    import estado
    pid = estado.eu(E); p = E['gente'].get(pid) if pid else None; m = (p or {}).get('marca') or {}
    t = m.get('pendor_treino'); q = m.get('tranca'); L = []
    if isinstance(q, dict): L.append(f"A TRANÇA, {q['nome']}: {q.get('n', 0)} de {V.TRANCA_BLOCOS} blocos de treino (`python3 evolui.py treina`)")
    if isinstance(t, dict) and (E['gente'].get(t.get('mestre')) or {}).get('estado') == 'vivo' and ((p.get('habilidades') or {}).get(t.get('chave')) or {}).get('pendor'): L.append(f"o jeito {_HB().de(t['chave'])} se desfaz com {E['gente'][t['mestre']]['nome']}: {t['n']} de {V.VOLTA_BLOCOS} blocos (`python3 evolui.py volta {t['chave']} com={t['mestre']}`)")
    return [' · '.join(L)[:1].upper() + ' · '.join(L)[1:]] if L else []


def ver(E, pid):
    p = E['gente'][pid]; HB = _HB(); hb = p.get('habilidades') or {}; com = [k for k, r in hb.items() if isinstance(r, dict) and r.get('pendor')]; L = []; vai = ((p.get('marca') or {}).get('tranca') or {}).get('de') or ()      # (as duas que estão em treino de trança não perguntam nem se trançam com outra: vão sumir)
    L += [f"{HB.Nome(k)}, {flex(k, hb[k]['pendor'])} ({H.GRAUS[HB.grau_de(hb[k])]}): {frase(k, hb[k]['pendor'])}" for k in com]
    for k in hb:
        if k in com or not par(k) or k in vai: continue
        a, b = par(k); quando = 'pergunta agora' if HB.grau_de(hb[k]) >= V.GRAU else f"no {H.GRAUS[V.GRAU]} pergunta"
        L.append(f"{HB.Nome(k)} ({H.GRAUS[HB.grau_de(hb[k])]}), {quando}: a) {flex(k, a)}: {frase(k, a)} · b) {flex(k, b)}: {frase(k, b)}")
    m = p.get('marca') or {}; q = m.get('tranca')
    if m.get('pendor_volta'): L.append('a volta atrás da vida já se gastou')
    L += [f"★ {_HB().Nome(t['chave'])}, a trança {HB.de(t['de'][0])} com {HB.nome(t['de'][1])} (Dia {t['dia']}): {faz_diz(t['chave'], HB.grau_de(hb[t['chave']]))}{_na_besta(p, H.ARTES[t['chave']])}" + f"; {preco_diz(H.ARTES[t['chave']])}" for t in p.get('trancas') or [] if t['chave'] in hb]
    if isinstance(q, dict): L.append(f"em treino: {q['nome']}, {q.get('n', 0)} de {V.TRANCA_BLOCOS} blocos (`python3 evolui.py treina`)")
    L += [f"andam junt{'as' if _os2(a, b) == 'as duas' else 'os'}: {HB.nome(a)} com {HB.nome(b)}, {n} luta{'s' if n > 1 else ''} ganha{'s' if n > 1 else ''}" + (' (uma trança de cada vez)' if n >= V.TRANCA_LUTAS and vai else f": `python3 evolui.py tranca {a} {b}`" if n >= V.TRANCA_LUTAS and not recusa_tranca(p, a, b) else f" (a trança pede {V.TRANCA_LUTAS}, e {_os2(a, b)} no {H.GRAUS[V.TRANCA_GRAU]})") for n, a, b in [x for x in _pares_de(p) if not {x[1], x[2]} & set(vai)][:3]]
    return '\n'.join(L) or f"{p['nome']} não tem técnica que ganhe jeito nem que se trance (só as que se mandam fazer)."


# ---------- A ENTRADA no save que já existe ----------
def efeitos_entrada(E):
    """[(tipo, efeitos, texto, lugar)] da entrada: só o marco (a regra vale pelo código; a gente do mundo tem o jeito dela pela semente). Recusa rodar duas vezes"""
    if vale(E): sys.exit('o jeito e a trança das técnicas já entraram neste save: não roda duas vezes')
    return [('entrada', [['mundo', 'oculto', MARCO, 'poe', E['relogio']['dia']]], 'a técnica que é só dele: o jeito que ela ganha no Adepto, e a trança de duas numa, passam a valer', None)]


def entrada(E):
    import estado, mercado
    antes = mercado.prata_do_mundo(E)
    for tipo, ef, txt, lid in efeitos_entrada(E): estado.aplica(E, tipo, ef, onde=lid, texto=txt)
    P = estado.valida(E)
    if P: sys.exit('A ENTRADA NÃO FOI GRAVADA, o estado ficou torto:\n  ' + '\n  '.join(P[:8]))
    if mercado.prata_do_mundo(E) != antes: sys.exit('A ENTRADA NÃO FOI GRAVADA: a prata do mundo mudou')
    return f"o jeito e a trança das técnicas entraram (Dia {E['relogio']['dia']}); a prata do mundo é a mesma."


if __name__ == '__main__':
    import signal; hasattr(signal, 'SIGPIPE') and signal.signal(signal.SIGPIPE, signal.SIG_DFL)      # a saída cortada (`| head`) acaba o comando calada, sem erro de programa: tudo já foi gravado antes de falar
    a = sys.argv[1:]
    if not a or a[0] not in ('ver', 'cumpre', 'pendor', 'volta', 'tranca', 'treina', 'larga', 'nome', 'entrada'): print(__doc__); sys.exit()
    import estado, ato
    op = dict(x.split('=', 1) for x in a if '=' in x); pos = __import__('sombra').palavras('evolui', [x for x in a if '=' not in x], op); E_ = estado.carrega()      # (o que sobra) a palavra e a opção que o comando não conhece recusam aqui: tabelas_palavras.py
    if pos[0] == 'entrada': t_ = entrada(E_); estado.grava(E_); print(t_); sys.exit()
    pid_ = op.get('quem') or estado.eu(E_)
    if pid_ not in E_['gente']: sys.exit('não há personagem vivo' if not pid_ else f'não há a pessoa "{pid_}"')
    if not vale(E_): sys.exit('o jeito e a trança das técnicas ainda não entraram neste save: `python3 evolui.py entrada`')
    if pos[0] == 'ver': print(ver(E_, pid_)); sys.exit()
    if pos[0] == 'cumpre' and len(pos) == 1: t_ = cumpre(E_, op.get('nome'))
    elif pos[0] == 'treina' and len(pos) == 1: t_ = treina(E_, pid_, op.get('blocos'))
    elif pos[0] == 'larga' and len(pos) == 1: t_ = larga(E_, pid_)
    elif pos[0] == 'tranca' and len(pos) == 3: t_ = pede_tranca(E_, pid_, pos[1], pos[2])
    elif pos[0] == 'nome' and len(pos) >= 2: t_ = troca_nome(E_, pid_, ' '.join(pos[1:]))
    elif pos[0] == 'pendor' and len(pos) >= 3:
        t_ = escolhe(E_, pid_, ' '.join(pos[1:-1]), pos[-1]); k_ = H.chave(' '.join(pos[1:-1]))
        for r_ in _por_cumprir(E_):
            if r_['evolui'].get('tipo') == 'pendor' and r_['evolui'].get('k') == k_: r_['evolui']['feito'] = True
    elif pos[0] == 'volta' and len(pos) >= 2 and op.get('com'): t_ = volta(E_, pid_, ' '.join(pos[1:]), op['com'], op.get('blocos'))
    else: print(__doc__); sys.exit()
    estado.grava(E_); print(t_); print(ato.ultima_linha(E_, pid_))
