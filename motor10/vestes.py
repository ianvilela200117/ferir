#!/usr/bin/env python3
"""vestes.py — A ETAPA DA VARIEDADE, área 6: OS EQUIPAMENTOS, o módulo principal (as tabelas: tabelas_vestes.py; a regra: projeto/etapa_variedade/regras/06_equipamentos.md).

Aqui: a conta do corpo (refaz, nivel), o gasto e o defeito da essência, a veste (3.1) nos três níveis, o dia, a volta, a tela e os comandos. O foco, a ferramenta e os passos moram em vestes_foco;
o coro, os cortes, os conjuntos e o que a roupa diz, em vestes_coro: os dois são importados e chamados por aqui.

PARA AS OUTRAS ÁREAS: `vestes.refaz(S, f)` é a porta única (escreve f['ess']); `vestes.nivel(S, f, uso, ess, alvo)` é a única leitura da força de uma essência.

  python3 vestes.py veste [quem=ID]            o que ele veste, o que cada peça faz (o que se sabe), o que cobra
  python3 vestes.py fala IID baixo|alto        a peça fala um nível abaixo (ou volta), sem gastar bloco
  python3 vestes.py amanhece IID               a luta que está no fim não aconteceu (uma vez na vida da peça)
  python3 vestes.py atravessa [sim] [quem=ID]  sai da cela ou do cativeiro (a cada 28 dias); sem `sim`, diz o que fica para trás
  (os de vestes_foco e vestes_coro: coro escuta corta aprende cobre brasao caminho lavra entrega come guarda marca abre)"""
import copy, importlib, json, math, sys
import ganchos as G
import tabelas as T, tabelas_mundo as M, tabelas_essencias as TE, tabelas_materiais as TM, tabelas_vestes as TV, tabelas_vestes_foco as TF
import essencias as ES


def _irma(n):
    """o módulo irmão da área; enquanto não existe, None (importação protegida)"""
    try: return importlib.import_module(n)
    except ModuleNotFoundError as e:
        if e.name != n: raise
        return None


FOCO = _irma('vestes_foco'); CORO = _irma('vestes_coro')
for _nome, _uso, _campo in (('tabelas_vestes_foco', 'foco', 'VEZ_FOCO'), ('tabelas_vestes_coro', 'coro', 'VEZ_CORO')):
    _X = _irma(_nome)
    if _X is not None:
        _v = getattr(_X, _campo, None)
        if _v is None: _v = (getattr(_X, 'VEZ', None) or {}).get(_uso)
        if _v: TV.VEZ[_uso] = dict(_v)
VESTE_FALA = TV.VESTE_FALA


def _L(): import luta; return luta
def _M(): import materiais; return materiais
def _X(): import materiais_defeito; return materiais_defeito
def _R(): import reacoes; return reacoes


def mod(nome):
    """o módulo de outra área, se já existe; senão None"""
    import estado; return estado.da_etapa(nome) or _irma(nome)


# ====================================================================================================== O CENTRO: a conta do corpo
def _quebradas(S, f):
    return sorted(k for k in _chaves(f) if k in S['itens'] and (S['itens'][k].get('dur') or [1])[0] <= 0)


def _chaves(f):
    ks = [w.get('item') for w in (f.get('arma'), f.get('arma2')) if w]
    ks += [x.get('item') for x in f.get('fontes') or []] + [(f.get('escudo') or {}).get('item'), f.get('foco'), f.get('amuleto')]
    return list(dict.fromkeys(k for k in ks if isinstance(k, str)))


def refaz(S, f):
    """escreve f['ess'] (essencias.poe_na_ficha) com o que o corpo usa, inteiro, sintonizado e descoberto. Idempotente"""
    if not S.get('var') or f.get('bicho'): return
    import luta as L_
    A = _M()
    ws = [(w['item'], w) for w in (f.get('arma'), f.get('arma2')) if w and w.get('item') in S['itens'] and not w.get('fera_nua')]; calada = (f.get('av') or {}).get('calada') or ()
    if not f.get('ess') and any(w.get('ess') for _, w in ws): f['ess'] = {}; return      # quem pôs w['ess'] à mão: respeita
    esc = set((f.get('vs_capa') or {}).get('esconde') or ()); L = []
    for k in _chaves(f):
        if k not in S['itens']: continue
        it = S['itens'][k]
        if (it.get('dur') or [1])[0] <= 0 or it.get('id') and it.get('id') in esc: continue
        if it.get('nome') in (f.get('dormem') or ()) and (it.get('cat', 0) >= T.SINTONIA_DESDE or it.get('encantos')): continue
        v = A.vista(None, it, f); L.append((k, dict(v, gasto=True) if k in calada else v))
    c = f.get('vs_corpo') or {}; c = dict(c, gole=[*(c.get('gole') or []), *(tuple(x) for x in f['fa_gole'])]) if f.get('fa_gole') else c      # o gole de essência (forja_outros) é voz do corpo
    cara = 1 if S['r'] and S['r'] % 2 == 0 else 0
    q = _quebradas(S, f)
    if 'vs_q' in f or q: f['vs_q'] = q
    cu = custas([it for _, it in L], coro_de(S, f, c))
    if cu or 'vs_custa' in f: f['vs_custa'] = cu
    if not f.get('ess') and not c.get('gole') and not c.get('voz') and not any(ES.da_peca(v) for _, v in L): f['ess'] = {}; return
    ES.poe_na_ficha(f, L, [(k, w) for k, w in ws if any(k == x for x, _ in L)], c, cara)
    for k, w in ws:                                        # a arma quebrada ou coberta saiu da lista: não toca mais nada
        if not any(k == x for x, _ in L): w['ess'] = []; w['ess_fala'] = None
    if f.get('av') is not None: f['av']['conta_de'] = L_.arma_de(S, f).get('item')      # (armas_var) de que arma é esta conta: ao trocar, refaz-se


def coro_de(S, f, c=None):
    """(a essência, o nível) do coro do corpo, lido do f['ess'] que já está escrito; () sem coro"""
    x = (f.get('ess') or {}).get('coro') or []
    return tuple(x[0]) if x else ()


def _ess(S, f):
    """para perguntas: nunca escreve na ficha da luta"""
    if 'ess' in f: return f['ess'] or {}
    if f.get('bicho') or not S.get('var'): return {}
    g = dict(f, **{q: dict(f[q]) for q in ('arma', 'arma2') if f.get(q)}); refaz(S, g); return g.get('ess') or {}


def _tem_uso(S, f, uso): return bool(_ess(S, f).get(uso))


def peca(S, f, uso, ess):
    """a chave em S['itens'] da peça que fala por esta essência (a de maior nível; no empate, a mais inteira), 'gole' ou None"""
    d = _ess(S, f); ks = (d.get('de') or {}).get(f'{uso}/{ess}') or []
    vivas = [k for k in ks if k == 'gole' or (S['itens'].get(k, {}).get('dur') or [1])[0] > 0]
    if not vivas: return None
    nv = lambda k: max((n for e, n, _ in ES.da_peca(S['itens'].get(k) or {}) if e == ess), default=0) if k != 'gole' else 0
    return max(vivas, key=lambda k: (nv(k), 0 if k == 'gole' else (S['itens'][k].get('dur') or [1])[0]))


def meia(S, f, uso, ess):
    """1 ou .5 (a alma do casamento que não fala sempre): multiplica os NÚMEROS da regra"""
    k = peca(S, f, uso, ess)
    if k is None or k == 'gole': return 1
    return _M().peso_da_voz(S['itens'][k], ess, S['r'] or 1) or 1


def gastou(S, f, uso, ess, n):
    d = TV.VEZ.get(uso, {}).get((ess, n))
    if d is None: return False
    ch = f'{uso}/{ess}/{n}'
    if (f.get('vs_uso') or {}).get(ch, 0) >= 1: return True
    return d != 'L' and ch in (f.get('vs_rec') or ())


def nivel(S, f, uso, ess, alvo=None, resposta=True):
    """0..3: a força com que a essência age agora. A única leitura. Não escreve nada"""
    d = _ess(S, f); n = dict((x[0], x[1]) for x in d.get(uso) or ()).get(ess, 0)
    if not n: return 0
    k = ((d.get('de') or {}).get(f'{uso}/{ess}') or [None])[0]
    if k is None: return 0
    if k != 'gole':
        it = S['itens'].get(k, {})
        if (it.get('dur') or [1])[0] <= 0 or _M().peso_da_voz(it, ess, S['r'] or 1) == 0: return 0
    el = mod('elementos')
    if el is not None and getattr(el, 'surdo', None) and el.surdo(S, f.get('x')): return 0
    if ess == 'água' and uso == 'veste' and 'calor' in (S.get('tempo') or ()): return 0                  # o defeito: na seca, cala
    if ess == 'sombra' and uso == 'veste' and f.get('vs_meio') and 'escuro' not in (S.get('tempo') or ()): return 0
    if ess == 'vida' and uso == 'veste' and S.get('masmorra'): return 0                                  # sem sol, a peça de vida adoece
    if resposta and getattr(_R(), 'calada', None) and _R().calada(S, f, ess, uso, alvo): return 0
    while n > 0 and gastou(S, f, uso, ess, n): n -= 1
    if ess in (f.get('vs_baixo') or ()) and n > 1:                 # falar baixo: um nível abaixo do que falaria
        n -= 1
        while n > 0 and gastou(S, f, uso, ess, n): n -= 1
    return n


def _v(S, f, ess, alvo=None, resposta=True): return nivel(S, f, 'veste', ess, alvo, resposta)


# ---------- o que se diz ----------
def texto_uso(ess, uso, n):
    """o que o código FAZ com a essência neste uso e nível (o que a tela, o estudo e o caderno dizem); '' onde não há regra (arma e coleta: as áreas delas)"""
    if uso == 'veste': return TV.VESTE[ess][n]
    f = getattr(FOCO, 'texto' if uso == 'foco' else 'texto_tool', None) if uso in ('foco', 'ferramenta') else None
    if not f: return None
    while n > 0 and not f(ess, n): n -= 1      # no nível sem linha fala o de baixo
    return f(ess, n) if n else ''


def vestida(ess): return f"{TE.E[ess]['nome']} vestid{'o' if TE.E[ess]['nome'].startswith('o ') else 'a'}"      # o gelo vestido, a terra vestida


def _na_pagina(f, uso, ess, n):
    """o caderno dele já trazia esta voz antes da luta"""
    return any(e == ess and x >= n for e, x in f.get('vs_sabe') or ()) if uso == 'veste' else any(x.partition('/')[0] == ess and int(x.partition('/')[2]) >= n for x in f.get('vs_sabe_foco') or ()) if uso == 'foco' else False


def voz_diz(S, f, uso, ess, n):
    """a frase inteira na primeira vez que age, a quem ainda não a tem no caderno (abre a página na volta); no resto, a curta"""
    onde = 'o foco' if uso == 'foco' else 'a roupa'
    vistos = f.get('vs_viu') or []
    if not any(x[0] == uso and x[1] == ess and x[2] == n for x in vistos):
        f.setdefault('vs_viu', []).append([uso, ess, n])
        texto = texto_uso(ess, uso, n) if uso in ('veste', 'foco') and not _na_pagina(f, uso, ess, n) else None
        if texto: _L().diz(S, f"    ✦ {onde} de {f['nome']} responde ({TE.E[ess]['nome']}): {TF.na_luta(texto)}"); return
    _L().diz(S, f"    ✦ {TE.E[ess]['nome']} n{onde} de {f['nome']}")


def custas(pecas, coro=()):
    """quem cobra o `custa`, e quanto: {essência: 0.5|1|2} (parte de chefe e núcleo; a matéria de nome cobra o defeito dela em materiais_defeito; o coro põe o 2, que só o coro executa)"""
    A = _M(); out = {}; meu = coro[0] if coro else None
    L = [it for it in pecas if meu and any(x[0] == meu for x in ES.da_peca(it))]
    for it in pecas:
        if ES.uso_da_peca(it) != 'veste': continue      # o foco cobra o seu (vestes_foco.custa) e a arma o dela (a área da arma): nunca duas vezes a mesma peça
        m = TM.MATERIAL.get(it.get('materia_de')) if not it.get('gasto') else None
        if m and m.get('de') == 'chefe' and not it.get('dada'): out[m['essencia']] = max(out.get(m['essencia'], 0), A.dose(it))
        x = ES._nucleo(it) if not it.get('gasto') and (it.get('nucleo_de') or it.get('nucleo_essencia')) else None
        if x: out[x] = max(out.get(x, 0), 1)
    if meu:
        if L and all(it.get('dada') for it in L): out.pop(meu, None)
        elif L and all((it.get('trato') or {}).get('d', 1) <= .5 for it in L if not it.get('dada')): out[meu] = 1
        else: out[meu] = 2
    return {e: q for e, q in out.items() if q}


def quem_leva(S, f, ess):
    """a chave da peça que cobra o `custa` desta essência"""
    for k in _chaves(f):
        it = S['itens'].get(k) or {}
        if ess in custas([it]): return k
    return peca(S, f, 'veste', ess)


def custa(S, f, ess):
    """a dose do `custa` que f paga por `ess` na luta (0 sem nada; 2 é do coro)"""
    q = (f.get('vs_custa') or {}).get(ess, 0)
    return 0 if q == 2 else q


def custa_na_luta(S, f, ess, o_que=None, quanto=1, dito=False):
    """o defeito agiu: diz-se uma vez por luta o que ele é, e o número toda vez"""
    X = _X(); k = quem_leva(S, f, ess)
    n = (S['itens'].get(k) or {}).get('materia_de')
    if n in X.MAT: return X.sofreu(S, f, n, o_que, quanto, k, dito)
    if ess not in (f.get('vs_sofreu') or ()):
        f.setdefault('vs_sofreu', []).append(ess); _L().diz(S, f"    a peça de {f['nome']} cobra: {TV.VESTE[ess]['custa']}")
    if o_que: X.tirou(S, f, k, o_que, quanto, dito)


def sofrida_ef(E, pid, ess):
    """quem pagou o `custa` sabe o nome e o preço: a página (só a do jogador se lê)"""
    if not E['gente'][pid].get('jogador') or ((E['gente'][pid].get('marca') or {}).get('caderno') or {}).get(f'ess/{ess}@custa'): return []
    return [['pessoa', pid, f'marca.caderno.ess/{ess}@custa', 'poe', dict(d=E['relogio']['dia'], t=f"{vestida(ess)} cobra sempre: {TV.VESTE[ess]['custa']}")]]


def custa_no_dia(E, pid, ess, o_que, quanto=1):
    """anota na conta do mundo o que o `custa` levou (a frase é a da conta); quem chama aplica o efeito"""
    for it, v in _pecas_de(E, pid):
        if ess in custas([v]): return _X().cobrou(E, dict(it, dono=pid), o_que, quanto)


# ---------- o gasto [g] ----------
def cobra_g(uso, ess, n):
    """esta voz racha a peça? A tabela é a única fonte: dela saem a cobrança, as falas que a tela conta e (na prova) o que o texto diz"""
    return (ess, n) in (TV.GASTA if uso == 'veste' else FOCO.TF.GASTA_FOCO if uso == 'foco' and FOCO is not None else ())


def gasta(S, f, uso, ess, n, g=True):
    """marca o uso (se a regra tem prazo) e cobra o [g] da peça que falou, se a tabela o manda. g=False: desta vez não (o fogo 3 depois da terceira, o correr que se perdeu)"""
    L = _L(); k = peca(S, f, uso, ess); ch = f'{uso}/{ess}/{n}'
    if (ess, n) in TV.VEZ.get(uso, {}) or uso == 'veste' and (ess, n) in TV.VEZES:
        u = f.setdefault('vs_uso', {}); u[ch] = u.get(ch, 0) + 1
    it = S['itens'].get(k)
    if it is None: return
    if TV.VEZ.get(uso, {}).get((ess, n)) not in (None, 'L') and it.get('id'): f.setdefault('vs_iid', []).append([it['id'], ch])
    X = _X(); X.usou(S, f, ess); ess == 'sorte' and X.sorte_agiu(S, f)
    if not g or not cobra_g(uso, ess, n): return
    if any(x.get('chave') == 'nao_quebra' for x in it.get('efeitos') or []):
        q = max(1, n - 1); f['fol'] = max(0, f['fol'] - q); L.diz(S, f"    a peça não quebra: {f['nome']} paga {q} de fôlego"); return
    fr = TV.GOL.get(n, .06) / (2 if it.get('tipo') == 'armadura' else 1)
    era = it['dur'][0]; L._gasta_armadura(S, f, it['nome'], k, max(1, math.ceil(it['dur'][1] * fr)))
    X.tirou(S, f, k, 'dur', era - it['dur'][0])


def G_(S, f, alvo):
    """o dano do último golpe de f que feriu nesta luta; antes dele, 8% do PV máximo do alvo"""
    return f.get('vs_g') or max(1, int(.08 * alvo['pvmax']))


def chance_2d20(bon, alvo):
    """a fração das vezes em que 2d20 + bon >= alvo"""
    return sum(1 for a in range(1, 21) for b in range(1, 21) if a + b + bon >= alvo) / 400


def firmeza_x(S, f, k, alvo):
    """True se PEGA: 2d20 + 2 + 4 × categoria da peça contra a Firmeza do alvo (a chance se diz antes do dado). k = a chave da peça em S['itens'] (no foco, vestes_foco._chave_foco): outra coisa é erro de quem chama"""
    import magia
    L = _L(); it = S['itens'][k]; bon = 2 + 4 * int(it.get('cat', 0)); d = magia.firmeza(S, alvo)
    L.diz(S, f"    pega em {round(100 * chance_2d20(bon, d))}% (2d20 {bon:+d} contra a Firmeza {d} de {alvo['nome']})")
    a, b = L.D.d(20), L.D.d(20); ok = a + b + bon >= d
    L.diz(S, f"    [{a} e {b}] {a + b + bon}: {'pega' if ok else 'não pega'}"); return ok


def fere(S, de, e, q, porque):
    """dano que não é golpe: teto de chefe (8% do PV por rodada), diz o número, derruba"""
    L = _L(); q = int(q)
    if q <= 0 or e['estado'] != 'pe': return 0
    if L._chefe(e):
        c = e.get('vs_ch') or [0, 0]; c = c if c[0] == S['r'] else [S['r'], 0]
        q = min(q, max(0, int(.08 * e['pvmax']) - c[1])); e['vs_ch'] = [S['r'], c[1] + q]
        if q <= 0: return 0
    e['pv'] -= q; S['dano_r'] += q / e['pvmax']; e['agressor'] = de['nome'] if de else e.get('agressor')
    L.diz(S, f"    {porque}: {q} em {e['nome']} ({max(e['pv'], 0)}/{e['pvmax']})")
    if e['pv'] <= 0: L._cai(S, e, 0)
    return q


def no_outro(S, e, q, porque):
    """o que o corte jogou em outro corpo entra quando o golpe fecha (luta.golpeou)"""
    if q > 0: S.setdefault('vs_cai', []).append([e['nome'], int(q), porque])


def _salto(S, f, nx):
    return _R().pode_saltar(S, f, nx) if getattr(_R(), 'pode_saltar', None) else None


# ====================================================================================================== FORA DA LUTA: o corpo
def _pecas_de(E, pid):
    """[(o item do Livro, a vista dele)] das peças em uso, inteiras e descobertas"""
    import estado
    eq = estado.pecas(E, pid); its = [x for x in [eq['arma'], eq['arma2'], eq['escudo'], eq['foco'], eq['pescoco'], *eq['veste']] if x]
    cob = set()
    if CORO is not None and getattr(CORO, 'coberta', None): cob = CORO.coberta(E, pid)
    A = _M()
    return [(it, A.vista(E, it)) for it in its if (it.get('dur') or [1])[0] > 0 and it.get('id') not in cob]


def _tem_essencia(E, pid):
    return any(isinstance(x, dict) and x.get('dono') == pid and x.get('uso') and (x.get('materia_de') or x.get('liga_de') or x.get('nucleo_de') or x.get('nucleo_essencia') or x.get('liga') or x.get('segunda') or x.get('id') and (E['mundo'].get('oculto') or {}).get(f"peca/{x['id']}"))
               for x in E['itens']['itens'].values())


def corpo(E, pid):
    """como f['ess'], fora da luta (a ferramenta fica fora)"""
    f = {}
    if not _tem_essencia(E, pid): return f
    cara = 1 if E['relogio']['bloco'] in M.ESCUROS else 0
    passivas = mod('passivas'); voz = passivas.do_corpo(E['gente'][pid]) if passivas is not None and getattr(passivas, 'do_corpo', None) else None
    ES.poe_na_ficha(f, [(it['id'], v) for it, v in _pecas_de(E, pid)], (), dict(voz=voz) if voz else {}, cara)
    return f['ess']


def na_pele(E, pid, ess, partes=None):
    """o nível VESTIDO (armadura, elmo, escudo, amuleto): para passos e para o dia; partes: só as peças que cobrem estas"""
    if not _tem_essencia(E, pid): return 0
    if not partes: return dict((x[0], x[1]) for x in corpo(E, pid).get('veste') or ()).get(ess, 0)
    n = 0
    for it, v in _pecas_de(E, pid):
        if ES.uso_da_peca(v) == 'veste' and set(it.get('cobre') or ()) & set(partes): n = max(n, max((q for e, q, _ in ES.da_peca(v) if e == ess), default=0))
    return n


def passa(E, pids, k):
    """o que o grupo atravessa (delega à parte do foco)"""
    return FOCO.passa(E, pids, k) if FOCO is not None and getattr(FOCO, 'passa', None) else None


def _pagina(E, pid, ess, uso): return ((E['gente'][pid].get('marca') or {}).get('caderno') or {}).get(f'ess/{ess}@{uso}')
def sabe(E, pid, ess, uso, n):
    x = _pagina(E, pid, ess, uso); return bool(x) and x.get('n', 0) >= n


def ensina_ef(E, pid, ess, uso, n):
    """os efeitos que escrevem a página do nível visto (só o jogador lê caderno)"""
    if not E['gente'][pid].get('jogador') or sabe(E, pid, ess, uso, n): return []
    texto = texto_uso(ess, uso, n)
    if texto is None: texto = TE.E[ess].get(uso, ('', '', ''))[n - 1] if uso in TE.USOS else ''
    nm = vestida(ess) if uso == 'veste' else TE.E[ess]['nome'] + ' ' + {'foco': 'no foco', 'ferramenta': 'na bancada', 'coro': 'em coro'}.get(uso, uso)
    return [['pessoa', pid, f'marca.caderno.ess/{ess}@{uso}', 'poe', dict(d=E['relogio']['dia'], n=n, t=f"{nm}: {texto}")]]


def _usos_da_peca(E, iid): return dict((_M().da_peca(E, iid) or {}).get('usou') or {})


def usado(E, iid, chave, dias):
    """este uso (uso/essência/nível) ainda não voltou? dias: número, 'V' (a vida da peça)"""
    d = _usos_da_peca(E, iid).get(chave)
    if d is None: return False
    return True if dias == 'V' else E['relogio']['dia'] - d < dias


def usa_ef(E, iid, chave, ja=()):
    """o efeito que grava o uso na peça (o campo `usou` inteiro, juntando o que o evento já leva)"""
    u = _usos_da_peca(E, iid)
    for x in ja:
        if x[:3] == ['mundo', 'oculto', f'peca/{iid}.usou']: u = dict(x[4])
    u[chave] = E['relogio']['dia']
    return [['mundo', 'oculto', f'peca/{iid}.usou', 'poe', u]]


# ====================================================================================================== DO MUNDO PARA A LUTA
@G.em('ficha.gente', 70)
def _ficha(E, p, F):
    pid = F.get('id')
    if not pid or pid not in E['gente']: return
    mk = p.get('marca') or {}
    if mk.get('vs_salvo') == E['relogio']['dia']: F['salvo_dia'] = True; F['vs_dia'] = True
    if not _tem_essencia(E, pid): return
    passivas = mod('passivas'); voz = passivas.do_corpo(p) if passivas is not None and getattr(passivas, 'do_corpo', None) else None
    if voz: F['vs_corpo'] = dict(voz=list(voz), gole=[])
    rec = []
    for it, v in _pecas_de(E, pid):
        for ch in _usos_da_peca(E, it['id']):
            uso, ess, n = ch.rsplit('/', 2)
            d = TV.VEZ.get(uso, {}).get((ess, int(n)))
            if d is not None and d != 'L' and usado(E, it['id'], ch, d): rec.append(ch)
    if rec: F['vs_rec'] = rec
    b = E['relogio']['bloco']
    if b in M.ESCUROS: F['vs_noite'] = True
    if b == 3: F['vs_meio'] = True


# ---------- a abertura e a rodada ----------
def _com_ess(S): return [f for f in S['L'] if (f.get('ess') or {}).get('veste') or f.get('vs_custa')]


@G.em('luta.abre', 30)
def _abre(S):
    L = _L()
    for f in S['L']:
        if not f.get('bicho'): refaz(S, f)
    for f in _com_ess(S):
        f['vs_x'] = f['x']; tempo = S.get('tempo') or ()
        for q, porque in (('água', 'com este calor' if 'calor' in tempo else ''), ('vida', 'sem sol' if S.get('masmorra') else '')):
            if porque and f.get('controla') and any(x == q for x, _ in _ess(S, f).get('veste') or ()): L.diz(S, f"    a roupa de {f['nome']} está calada {porque}: um dos sinais dela não responde aqui")
        if custa(S, f, 'gelo'):
            q = 2 if 'calor' in tempo else 1; q = min(q, max(0, f['fol'])); f['fol'] -= q
            custa_na_luta(S, f, 'gelo', f'=tirou {q} de fôlego dele', q, True); L.diz(S, f"    {f['nome']} começa com {q} de fôlego a menos")
        if custa(S, f, 'vazio') and f.get('amuleto_cat'):
            f['amuleto_cat'] = f['amuleto_cat'] - 1; custa_na_luta(S, f, 'vazio', '=rendeu o amuleto uma categoria abaixo', 1, True); L.diz(S, f"    o amuleto de {f['nome']} rende uma categoria a menos")
        if custa(S, f, 'som') and S.get('surpresa') and S['surpresa'] != f['lado']:
            S['surpresa'] = None; custa_na_luta(S, f, 'som', '=soou e tirou a surpresa', 1, True); L.diz(S, f"    a roupa de {f['nome']} soa: ninguém é surpreendido")
        if _v(S, f, 'luz') == 3 and S.get('surpresa') == f['lado']:
            f['sono_viu'] = True; voz_diz(S, f, 'veste', 'luz', 3)
    if FOCO is not None and hasattr(FOCO, 'abre'): FOCO.abre(S)
    if CORO is not None and hasattr(CORO, 'abre'): CORO.abre(S)
    _devolve_grito(S)


def _devolve_grito(S):
    """som 3: quem apavora ao começar a luta ouve o próprio grito de volta"""
    L = _L()
    for f in _com_ess(S):
        if f['estado'] != 'pe' or _v(S, f, 'som') != 3: continue
        ap = [o for o in L.inimigos(S, f) if L.tem(o, 'apavora')]
        if not ap: continue
        voz_diz(S, f, 'veste', 'som', 3); gasta(S, f, 'veste', 'som', 3)
        for o in ap: L._moral(S, o, 'pavor', cd_pavor=o.get('pavor') or __import__('tabelas_bichos').PAVOR)


@G.em('luta.rodada', 30)
def _rodada(S):
    L = _L(); tempo = S.get('tempo') or ()
    for f in S['L']:
        if 'vs_ini' in f: f['ini_mod'] -= f.pop('vs_ini')
    for f in _com_ess(S):
        if f['estado'] == 'pe' and S['r'] == 1 and _v(S, f, 'raio') == 1 and S.get('surpresa') != f['lado']:
            f['vs_ini'] = 100; f['ini_mod'] += 100; voz_diz(S, f, 'veste', 'raio', 1)
        elif f.pop('vs_lento', False): f['vs_ini'] = -100; f['ini_mod'] -= 100; L.diz(S, f"  {f['nome']} é o último nesta rodada (o relampejo)")
        if f['estado'] == 'pe' and custa(S, f, 'raio') and 'chuva' in tempo and 'vento' in tempo:
            if L.D.d(10) == 1:
                q = int(TV.NUM['tempestade'] * f['pvmax'] * custa(S, f, 'raio'))
                custa_na_luta(S, f, 'raio', 'pv', q, True); fere(S, None, f, q, f"o raio do temporal procura {f['nome']}")
        if f['estado'] == 'caido' and _v(S, f, 'vida', resposta=False) == 3 and max(f.get('morte') or [0, 0]) < 3 and not f.get('vs_pisado') and not _ja_salvo(f):
            voz_diz(S, f, 'veste', 'vida', 3); gasta(S, f, 'veste', 'vida', 3)
            f['estado'] = 'pe'; f['morte'] = [0, 0]; f['pv'] = max(1, int(TV.NUM['vida_levanta'] * f['pvmax'] * meia(S, f, 'veste', 'vida'))); f['fx_usos']['imortal'] = 1; f['vs_salvou'] = 'vida'
            L.diz(S, f"    ✦ {f['nome']} levanta do chão com {f['pv']} de PV")


def _ja_salvo(e): return bool((e.get('fx_usos') or {}).get('imortal') or e.get('ferro_usou') or e.get('vs_dia') or e.get('salvo_dia') or (e.get('dons') or {}).get('salvo_dia'))


@G.em('luta.turno', 55)
def _turno(S, f):
    L = _L()
    if 'ess' not in f and not f.get('bicho'): refaz(S, f)
    quem = _com_ess(S)
    if not quem and not f.get('vs_podre') and not f.get('vs_tarde') and not f.get('vs_volta'): return _turno_irmas(S, f)
    if (f.get('vs_custa') is not None) and any(isinstance((S['itens'].get(k) or {}).get('liga'), str) and S['itens'][k]['liga'] == 'casa-oposta' for k in _chaves(f)): refaz(S, f)
    f.pop('vs_pisado', None)
    _tarde(S, f)
    if f['estado'] != 'pe': return
    if f.get('vs_podre'):
        q = min(1, max(0, f['fol'])); f['fol'] -= q; L.diz(S, f"  {f['nome']} está doente" + (f": perde {q} de fôlego (−2 em tudo)" if q else ' (−2 em tudo)'))
    for o in quem:
        if o is not f and o['lado'] != f['lado'] and o['estado'] == 'pe' and L.dist(o, f) <= 1 and _v(S, o, 'peso') == 3 and f['fol'] > 0:
            f['fol'] -= 1; voz_diz(S, o, 'veste', 'peso', 3); L.diz(S, f"    {f['nome']} luta cansado: −1 de fôlego")
    if f.get('agarrado'):                                   # peso 2: quem agarra ou monta paga por turno
        a = L.por_nome(S, f['agarrado'])
        if a and a['estado'] == 'pe' and f in quem and _v(S, f, 'peso', a) == 2:
            voz_diz(S, f, 'veste', 'peso', 2); fere(S, f, a, TV.NUM['peso_segura'] * G_(S, f, a) * meia(S, f, 'veste', 'peso'), f"o peso de {f['nome']} esmaga quem o segura")
    if f in quem:
        f['vs_parado'] = f['x'] == f.get('vs_x'); f['vs_x'] = f['x']
        f['vs_oculto'] = bool(f['vs_parado'] and not f.pop('vs_bateu', False)) and _escuro(S, f) and _v(S, f, 'sombra', resposta=False) == 3
        if f.pop('vs_corre', False): gasta(S, f, 'veste', 'água', 3, g=False); L.diz(S, f"  ninguém bateu em {f['nome']}: a água volta ao lugar (o correr se perdeu)")
        f.pop('vs_le', None)
        n = _v(S, f, 'vento')
        if n == 1 or 'vs_fr0' in f:
            f.setdefault('vs_fr0', f['fol_rodada'])
            calor = sum(T.TEMPO[k].get('folego_armadura', 0) for k in S['tempo'] if k in T.TEMPO) if any(p.get('material') != 'couro' for p in f['partes'].values()) else 0
            f['fol_rodada'] = -calor if n == 1 else f['vs_fr0']
        if f.get('chao') and custa(S, f, 'peso'):
            f['atordoado'] += 1; custa_na_luta(S, f, 'peso', '=levantar custou uma ação a mais', 1, True); L.diz(S, f"    levantar com esse peso custa 2 ações a {f['nome']}")
        if _v(S, f, 'passagem') == 1 and (f.get('agarrado') or _preso_coisa(S, f)): _solta(S, f)
        if _v(S, f, 'luz') == 1:
            for o in L.inimigos(S, f):
                if o.get('uni_some') and L.dist(f, o) <= 3: o.pop('uni_some'); voz_diz(S, f, 'veste', 'luz', 1); L.diz(S, f"    {f['nome']} vê {o['nome']}")
    _turno_irmas(S, f)


def _turno_irmas(S, f):
    if FOCO is not None and hasattr(FOCO, 'turno'): FOCO.turno(S, f)
    if CORO is not None and hasattr(CORO, 'turno'): CORO.turno(S, f)


def _escuro(S, f): return 'escuro' in (S.get('tempo') or ()) or bool(f.get('vs_noite')) or bool(S.get('masmorra'))
def _preso_coisa(S, f): return bool(getattr(_R(), 'esta', None) and (_R().esta(S, f, 'preso') or _R().esta(S, f, 'enraizado')) and not f.get('vs_fincado'))


def _solta(S, f):
    L = _L(); voz_diz(S, f, 'veste', 'passagem', 1); f['agarrado'] = None
    for k in ('preso', 'enraizado'):
        if _R().esta(S, f, k): _R().tira(S, f, k, 'passa por dentro')
    f['x'] -= L.frente(f); L.diz(S, f"    {f['nome']} está solto, uma casa para trás (casa {f['x']})")


def _tarde(S, f):
    """o veneno, o fogo e o sangue que o sal e o tempo adiaram pegam agora"""
    L = _L()
    for x in list(f.get('vs_tarde') or ()):
        if f['turnos_n'] < x[0]: continue
        f['vs_tarde'].remove(x); _, que, v = x
        if que == 'veneno':
            if not any(str(k).startswith('antídoto') for k in f.get('gastou') or ()): f['veneno'] = v; L.diz(S, f"  o veneno pega agora em {f['nome']} ({v[0]} por rodada)")
        elif que == 'filete': f['filetes'].append(v); L.diz(S, f"  o {'fogo' if v[2] == 'fogo' else 'sangue'} pega agora em {f['nome']}")
        else: f['sangra'] = v; L.diz(S, f"  o sangue começa a correr em {f['nome']}")
    if f.get('vs_tarde') == []: f.pop('vs_tarde')
    d = f.get('vs_volta')
    if d and S['r'] >= d[0]:
        f.pop('vs_volta'); L.diz(S, f"  o tempo cobra o golpe voltado"); fere(S, None, f, d[1], f"o que voltou atrás cai em {f['nome']}")


@G.em('luta.fecha_rodada', 55)
def _fecha(S):
    L = _L()
    for f in S['L']:
        if f.get('vs_gelo') and S['r'] >= f['vs_gelo']:
            f.pop('vs_gelo')
            if f['estado'] == 'pe' and f['pv'] <= TV.NUM['gelo_cura'] * f['pvmax']: L.diz(S, f"  o gelo que segurava {f['nome']} derrete"); L._cai(S, f, 0)
    for f in _com_ess(S):
        if f['estado'] != 'pe': continue
        if _v(S, f, 'água') == 1: _tira_fogo(S, f)
        if _v(S, f, 'vida') == 2 and (f.get('sangra') or any(x[2] != 'fogo' for x in f['filetes'])):
            f['sangra'] = None; f['filetes'] = [x for x in f['filetes'] if x[2] == 'fogo']; voz_diz(S, f, 'veste', 'vida', 2)
        if _v(S, f, 'sangue') == 1: _so_o_maior(S, f)
        v = f.get('vs_vcura')
        if v:
            teto = max(0, int(f['pvmax'] * T.CURA_TETO) - f.get('curado', 0)); g = min(v[0], f['pvmax'] - f['pv'], teto)
            if g > 0: f['pv'] += g; f['curado'] = f.get('curado', 0) + g; S['dano_r'] -= g / f['pvmax']; L.diz(S, f"  o veneno alimenta {f['nome']}: +{g} ({f['pv']}/{f['pvmax']})")
            v[1] -= 1
            if v[1] <= 0: f.pop('vs_vcura')
    if FOCO is not None and hasattr(FOCO, 'fecha'): FOCO.fecha(S)
    if CORO is not None and hasattr(CORO, 'fecha'): CORO.fecha(S)
    for f in S['L']:
        if f.get('vs_q') is not None and _quebradas(S, f) != f['vs_q']: refaz(S, f)


def _tira_fogo(S, f):
    n = len(f['filetes']); f['filetes'] = [x for x in f['filetes'] if x[2] != 'fogo']
    if len(f['filetes']) != n: _L().diz(S, f"    o fogo não abre em {f['nome']}")


def _so_o_maior(S, f):
    L = [('sangra', f['sangra'])] if f.get('sangra') else []
    L += [('filete', x) for x in f['filetes'] if x[2] != 'fogo']
    if len(L) < 2: return
    qual, x = max(L, key=lambda c: c[1][0])
    f['sangra'] = x if qual == 'sangra' else None; f['filetes'] = [y for y in f['filetes'] if y[2] == 'fogo' or qual == 'filete' and y is x]
    voz_diz(S, f, 'veste', 'sangue', 1)


# ====================================================================================================== O NÚMERO FIXO, A PROTEÇÃO, O FEITIÇO
@G.em('luta.fixo', 50)
def _fixo(S, f, qual, w, alvo):
    v = 0
    if f.get('vs_podre') and qual in ('acerto', 'defesa', 'coragem'): v -= 2
    if qual == 'acerto' and alvo is not None and (w or {}) and (alvo.get('ess') or alvo.get('vs_custa')):
        tiro = bool(w.get('distancia'))
        if tiro and not w.get('area'):
            if _v(S, alvo, 'sombra', f) == 2:
                q = TV.NUM['sombra_tiro'] if (S.get('lugar') or {}).get('cobertura') != alvo['lado'] else 0
                v -= int(q * meia(S, alvo, 'veste', 'sombra'))
            if custa(S, alvo, 'fogo') and 'escuro' in (S.get('tempo') or ()): v += 2
        if alvo.get('vs_lido') == f['nome']: v -= 2      # mente 2: quem foi lido acerta menos em quem o leu
    if qual == 'acerto' and (f.get('vs_custa') or {}) and (w or {}).get('distancia') and custa(S, f, 'passagem'): v -= 1
    if qual == 'acerto' and alvo is not None and _v(S, f, 'espinho') == 2 and _R().esta(S, alvo, 'preso'): v += 2
    if qual == 'coragem' and _v(S, f, 'som') != 2 and any(o is not f and o['lado'] == f['lado'] and o['estado'] == 'pe' and (o.get('ess') or {}).get('veste') and _L().dist(o, f) <= 1 and _v(S, o, 'som') == 2 for o in S['L']): v += 8      # som 2: quem está colado nele também
    if not (f.get('ess') or {}).get('veste') and not f.get('vs_custa'): return v
    if qual == 'coragem':
        if _v(S, f, 'som') == 2: v += 8
        elif _v(S, f, 'silêncio') == 2: v += 8
        elif _v(S, f, 'mente') == 3: v += 8
        elif _v(S, f, 'mente') == 1: v += 4
        if _v(S, f, 'sangue') == 2 and f.get('feridas'): v += 8
    elif qual == 'acerto' and _v(S, f, 'sangue') == 2:
        for parte, grave in f.get('feridas') or ():
            if parte == 'braços': v += -T.FERIDAS['braços'][1 if grave else 0]
    elif qual == 'defesa' and _v(S, f, 'som') == 1:
        n = sum(1 for _, k in f.get('golpeado') or ())
        v += T.FLANCO * max(0, min(n, T.FLANCO_MAX) - 1)
    return v


@G.em('luta.dado', 50)
def _dado(j, S, a, e, w, df, bon):
    j2 = None
    if w.get('distancia'):      # o que o luta.fixo já pôs na conta deste tiro se diz aqui, uma vez por tiro (o fixo é pergunta: a tela também a faz)
        if not w.get('area') and 'escuro' in (S.get('tempo') or ()) and (e.get('ess') or e.get('vs_custa')) and custa(S, e, 'fogo'):
            custa_na_luta(S, e, 'fogo', '=brilhou no escuro: o tiro contra ele teve 2 a mais', 1, True); _L().diz(S, f"    {e['nome']} brilha no escuro: o tiro contra ele tem +2")
        if a.get('vs_custa') and custa(S, a, 'passagem'):
            custa_na_luta(S, a, 'passagem', '=a mão errou a distância: 1 a menos no tiro', 1, True); _L().diz(S, f"    a mão de {a['nome']} erra a distância: −1 no tiro")
    if a.get('vs_devo') and j.get('crit'):
        a.pop('vs_devo'); j2 = dict(j, crit=False); _L().diz(S, f"    a sorte cobra: o crítico de {a['nome']} não é crítico")
    if not e.get('bicho') and custa(S, e, 'vento') and not w.get('distancia') and _L().guarda_de(S, e)[0] > 0 and j['total'] < df <= j['total'] + 2:
        j2 = dict(j2 or j, total=df); custa_na_luta(S, e, 'vento', '=aparar com ele valeu 2 a menos', 1, True); _L().diz(S, f"    {e['nome']} apara mal (−2)")
    return j2


@G.em('luta.protecao', 50)
def _prot(prot, S, a, e, w, pc):
    if pc is None or e.get('bicho') or _v(S, e, 'terra') != 2 or not e.get('vs_parado') or e['x'] != e.get('vs_x'): return prot
    rds = [p['rd'] for p in e['partes'].values() if _L().inteiro(S, p['item'])]
    if not rds: return prot
    hi, lo = max(rds), min(rds); k = meia(S, e, 'veste', 'terra')
    if hi == lo: m = TV.NUM['terra_par']
    elif pc['rd'] == lo: m = min(hi / lo, T.RD[min(pc['cat'] + 1, len(T.RD) - 1)] / T.RD[pc['cat']])
    else: return prot
    voz_diz(S, e, 'veste', 'terra', 2)
    return prot * (1 + (m - 1) * k)


@G.em('luta.pilha', 50)
def _pilha(S, a, e, w):
    if a.get('vs_fio') and not w.get('corpo'): return -min(TV.NUM['fome_fio_teto'], TV.NUM['fome_fio'] * a['vs_fio'])
    return 0


def _fogo_toca(S, a, e, dano):
    """o que sobra do dano de um toque de fogo (feitiço, frasco, sopro) em quem veste fogo"""
    L = _L(); n = _v(S, e, 'fogo', a)
    if n == 3:
        usos = (e.get('vs_uso') or {}).get('veste/fogo/3', 0)
        voz_diz(S, e, 'veste', 'fogo', 3); gasta(S, e, 'veste', 'fogo', 3, g=usos < 3)
        if usos >= 3: return dano // 2
        q = int(TV.NUM['fogo_folego'] * meia(S, e, 'veste', 'fogo')); e['fol'] = min(e['folmax'], e['fol'] + q); L.diz(S, f"    o fogo não fere {e['nome']}: +{q} de fôlego"); return 0
    if n == 2:
        if not e.get('vs_fogo1'): e['vs_fogo1'] = True
        else: voz_diz(S, e, 'veste', 'fogo', 2); return max(0, int(dano * (1 - .5 * meia(S, e, 'veste', 'fogo'))))
    return dano


@G.em('luta.feitico', 50)
def _feitico(dano, S, a, e, k, elemento):
    if dano <= 0 or e.get('bicho') or not _tem_uso(S, e, 'veste') and not e.get('vs_custa'): return dano
    L = _L()
    if elemento == 'raio' and custa(S, e, 'água'):
        q = int(dano * (TV.NUM['agua_raio'] - 1) * custa(S, e, 'água')); custa_na_luta(S, e, 'água', '=o raio entrou um quarto a mais', 1, True); L.diz(S, f"    o raio corre pela roupa de água de {e['nome']}: +{q}"); dano += q
    if elemento == 'fogo':
        era = dano; dano = _fogo_toca(S, a, e, dano)
        if not dano or dano != era and _v(S, e, 'fogo', a) == 3: return dano
    if _v(S, e, 'vazio', a) == 2 and a is not e:
        voz_diz(S, e, 'veste', 'vazio', 2); gasta(S, e, 'veste', 'vazio', 2)
        if e.get('mana_max'): q = min(2, e['mana_max'] - e['mana']); e['mana'] += q; L.diz(S, f"    {e['nome']} engole o feitiço: +{q} de Mana")
        else:
            kk = peca(S, e, 'veste', 'vazio'); it = S['itens'].get(kk)
            if it: q = min(2, it['dur'][1] - it['dur'][0]); it['dur'][0] += q; L.diz(S, f"    {e['nome']} engole o feitiço: +{q} de durabilidade")
        return 0
    n = _v(S, e, 'vazio', a)
    if n == 3: voz_diz(S, e, 'veste', 'vazio', 3); dano = int(dano * (1 - TV.NUM['vazio_come'] * meia(S, e, 'veste', 'vazio')))
    if n == 1: voz_diz(S, e, 'veste', 'vazio', 1); dano = int(dano * (1 - (1 - TV.NUM['vazio_fere']) * meia(S, e, 'veste', 'vazio')))
    if _v(S, e, 'vento', a) == 3 and a is not e and _L().dist(a, e) >= 2:
        voz_diz(S, e, 'veste', 'vento', 3); dano = int(dano * (1 - TV.NUM['vento_tiro'] * meia(S, e, 'veste', 'vento')))
    return dano


@G.em('luta.firmeza', 50)
def _firmeza(S, e, k, fam):
    if e.get('bicho') or not _tem_uso(S, e, 'veste'): return 0
    if _v(S, e, 'vazio') == 1: return TV.NUM['vazio_firme']
    if _v(S, e, 'vazio') == 3 or _v(S, e, 'mente') == 3 or _v(S, e, 'silêncio') == 2: return 8
    if _v(S, e, 'mente') == 1: return 4
    return 0


def _tipo(k):
    import tabelas_magia as TG
    return (TG.FEITICOS.get(k) or {}).get('tipo'), (T.FEITICOS.get(k) or {}).get('grau', 0)


@G.em('luta.vai_lancar', 40)
def _vai(S, f, k, alvo):
    e = alvo
    if e is None or e.get('bicho') or e is f or not _tem_uso(S, e, 'veste'): return None
    import magia
    t, grau = _tipo(k); L = _L()
    def paga(texto):
        q = magia.custo(f, k); f['mana'] = max(0, f['mana'] - q); return texto + f' (a Mana dele se foi: {q})'
    if t in ('dano', 'poe', 'medo') and grau >= 2 and e['lado'] != f['lado'] and _v(S, e, 'silêncio', f) == 3:
        voz_diz(S, e, 'veste', 'silêncio', 3); gasta(S, e, 'veste', 'silêncio', 3); return paga('o feitiço não acontece')
    if (t == 'medo' or k in MALDICOES) and 'sem vida' in (f.get('tracos') or ()) and e['lado'] != f['lado'] and _v(S, e, 'sal', f) == 3:
        voz_diz(S, e, 'veste', 'sal', 3); return paga('o sal não deixa pegar o que um morto lança')
    if t == 'medo' and _v(S, e, 'som', f) == 3 and e['lado'] != f['lado']:
        voz_diz(S, e, 'veste', 'som', 3); gasta(S, e, 'veste', 'som', 3); L._moral(S, f, 'pavor', cd_pavor=magia.firmeza(S, e)); return paga('o grito volta para ele')
    if t in ('bencao', 'amparo', 'escudo') and e['lado'] == f['lado']:
        if _v(S, e, 'silêncio') == 2: voz_diz(S, e, 'veste', 'silêncio', 2); return 'a roupa dele não deixa a palavra chegar'
        if _v(S, e, 'vazio') == 3: voz_diz(S, e, 'veste', 'vazio', 3); return 'a roupa dele não deixa a magia boa chegar'
    return None


@G.em('luta.feitico_ordem', 40)
def _roupa_do_amigo(S, f, k, alvo):
    """a bênção no amigo cuja roupa não a deixa chegar: diz-se na ordem, e não no turno (do inimigo a tela não conta nada)"""
    e = alvo
    if e is None or e is f or e['lado'] != f['lado'] or e.get('bicho') or not _tem_uso(S, e, 'veste') or _tipo(k)[0] not in ('bencao', 'amparo', 'escudo'): return None
    return f"a roupa de {e['nome']} não a deixa chegar" if _v(S, e, 'silêncio') == 2 or _v(S, e, 'vazio') == 3 else None


MALDICOES = ('mau-olhado', 'mordaça', 'nó')


@G.em('luta.feitico_alvo', 50)
def _escorre(e, S, f, k):
    """sal 2: a maldição que pegaria escorre para quem estiver mais perto, a até 3 casas, amigo ou não"""
    if k not in MALDICOES or e.get('bicho') or not _tem_uso(S, e, 'veste') or _v(S, e, 'sal', f) != 2: return e
    L = _L(); viz = sorted((o for o in S['L'] if o is not e and o['estado'] == 'pe' and L.dist(o, e) <= 3), key=lambda o: (L.dist(o, e), o['nome']))
    if not viz: return e
    voz_diz(S, e, 'veste', 'sal', 2); gasta(S, e, 'veste', 'sal', 2); L.diz(S, f"    a maldição escorre de {e['nome']} e vai em {viz[0]['nome']}")
    return viz[0]


@G.em('luta.cura', 50)
def _cura(g, S, e, de, tipo, k):
    if e.get('bicho') or not _tem_uso(S, e, 'veste') and not e.get('vs_custa') and not (de or {}).get('vs_custa'): return g
    L = _L()
    if custa(S, e, 'sal'):
        q = int(g * (1 - TV.NUM['sal_cura']) * custa(S, e, 'sal')); custa_na_luta(S, e, 'sal', 'cura', q); g -= q
    n = _v(S, e, 'vazio')
    if n == 3:
        g = 0 if tipo == 'magia' else g // 2; voz_diz(S, e, 'veste', 'vazio', 3)
    elif n == 1 and tipo == 'poção': g = int(g * TV.NUM['vazio_fere'])
    if tipo == 'poção' and _v(S, e, 'elo') == 1: voz_diz(S, e, 'veste', 'elo', 1); g = int(g * (1 + (TV.NUM['elo_pocao'] - 1) * meia(S, e, 'veste', 'elo')))
    if de is not None and de is not e and custa(S, e, 'espinho') and L.dist(de, e) <= 1 and de['pv'] > 1:
        de['pv'] -= 1; custa_na_luta(S, e, 'espinho', '=espetou quem o curava', 1, True); L.diz(S, f"    o espinho de {e['nome']} pica {de['nome']}: 1 de PV")
    return g


@G.em('luta.passo', 50)
def _passo(passo, S, f):
    if not f or f.get('bicho'): return passo
    n = _v(S, f, 'vento') if (f.get('ess') or {}).get('veste') else 0
    if n == 2: passo = max(passo, 3)
    if S.get('r') == 1 and 'lama' in (S.get('tempo') or ()) and _v(S, f, 'terra') == 1: passo = max(passo, T.PASSO)
    if passo > 1 and custa(S, f, 'terra'):      # em todo passo, avance ou recue; diz-se só quando ele anda de verdade (a tela também pergunta), uma vez por casa de onde sai
        passo -= 1
        if S.get('anda') == f['nome'] and f.get('vs_pesou') != [f['turnos_n'], f['x']]:
            f['vs_pesou'] = [f['turnos_n'], f['x']]; custa_na_luta(S, f, 'terra', '=pesou: andou 1 casa a menos', 1, True); _L().diz(S, f"    a roupa de {f['nome']} pesa: anda 1 casa a menos")
    if _L()._ordem_de(S, f) in ('recuar', 'fugir'):
        if any(o['lado'] != f['lado'] and o['estado'] == 'pe' and _L().dist(o, f) <= 1 and _v(S, o, 'peso') == 3 for o in S['L']): passo = max(1, passo - 1)
    if any(o['lado'] != f['lado'] and o['estado'] == 'pe' and _L().dist(o, f) <= 1 and _v(S, o, 'espinho') == 3 for o in S['L']): passo = max(1, passo - 1)
    return passo


@G.em('luta.barra', 50)
def _barra(S, f, nx):
    for o in S['L']:
        if o is not f and o['estado'] == 'pe' and o.get('vs_fincado') and o['x'] == nx and f['x'] != nx:
            gasta(S, o, 'veste', 'terra', 3); _L().diz(S, f"    ninguém cruza a casa de {o['nome']}")
            return True
    return False


@G.em('luta.pisou', 50)
def _pisou(S, f, de):
    L = _L()
    levado = S.get('anda') != f['nome']
    if f.get('vs_fincado') and levado: f['x'] = de; L.diz(S, f"    {f['nome']} está fincado: não sai do lugar"); return True
    if levado and not f.get('bicho') and (f.get('ess') or {}).get('veste'):
        if _v(S, f, 'terra') == 1: f['x'] = de; voz_diz(S, f, 'veste', 'terra', 1); L.diz(S, f"    {f['nome']} não sai do lugar"); return True
        if custa(S, f, 'vento') and f['x'] != de:
            f['x'] += 1 if f['x'] > de else -1; custa_na_luta(S, f, 'vento', '=o empurrão o levou uma casa a mais', 1, True); L.diz(S, f"    {f['nome']} é leve: vai uma casa a mais (casa {f['x']})")
    for o in S['L']:
        if o is not f and o['estado'] == 'pe' and f['estado'] == 'pe' and (o.get('ess') or {}).get('veste') and L.dist(o, f) <= 1 and _v(S, o, 'espinho') == 3 and not levado:
            voz_diz(S, o, 'veste', 'espinho', 3); fere(S, o, f, TV.NUM['espinho_passa'] * G_(S, o, f) * meia(S, o, 'veste', 'espinho'), f"os espinhos de {o['nome']}")
    return False


@G.em('luta.agarra', 50)
def _agarra(S, a, e):
    if e.get('bicho') or not _tem_uso(S, e, 'veste'): return False
    if _v(S, e, 'água', a) == 2:
        voz_diz(S, e, 'veste', 'água', 2); e['agarrado'] = None; a['reac'] = 0; _L().diz(S, f"    {a['nome']} perde {e['nome']}: escorre"); return True
    if e.get('vs_fincado'): return True
    return False


@G.em('luta.alvo', 45)
def _alvo(S, f, limpos):
    """limpos: [(o alvo, a distância)]; devolve um deles, ou None (a escolha do motor). Uma função só (o ganchos guarda uma por nome): primeiro sai quem ninguém acha (sombra 3), depois quem o bicho
    não quer (podridão 1), e entre os que sobraram a gente que já viu a voz foge dela (o `muda` da tabela). Cada passo só tira se sobrar alguém"""
    if len(limpos) < 2 or not any(x[0].get('vs_oculto') or x[0].get('ess') or x[0].get('vs_viu') for x in limpos): return None
    L = [x for x in limpos if not x[0].get('vs_oculto')] or list(limpos)
    if len(L) < len(limpos):
        for x in limpos:
            if x[0].get('vs_oculto'): voz_diz(S, x[0], 'veste', 'sombra', 3) if ['veste', 'sombra', 3] not in (x[0].get('vs_viu') or []) else None
    if f.get('bicho'):
        fogem = [x[0] for x in L if _v(S, x[0], 'podridão') == 1]
        if fogem and len(fogem) < len(L):
            L = [x for x in L if not any(x[0] is o for o in fogem)]
            for o in fogem: voz_diz(S, o, 'veste', 'podridão', 1) if ['veste', 'podridão', 1] not in (o.get('vs_viu') or []) else None
    else: L = [x for x in L if not _foge_de(S, f, x[0])] or L
    if len(L) == len(limpos): return None
    return min(L, key=lambda x: x[0]['pv'] / x[0]['pvmax'])


def _foge_de(S, f, e):
    """quem já viu a voz agir muda o alvo: o tiro larga o vento, o braço curto larga o espinho, o fraco larga o peso"""
    v = {(x[1], x[2]) for x in e.get('vs_viu') or () if x[0] == 'veste'}
    if not v: return False
    w = _L().arma_de(S, f)
    if w.get('distancia'): return ('vento', 3) in v
    return ('espinho', 1) in v and w.get('alcance', 1) < 2 or ('peso', 1) in v and f['pvmax'] < e['pvmax'] * .6


@G.em('luta.errou', 45)
def _errou(S, a, e, w):
    if a.get('ess'): a['vs_bateu'] = True; a.pop('vs_oculto', None)
    if e.get('bicho') or not (e.get('ess') or {}).get('veste') or w.get('distancia'): return
    if _v(S, e, 'luz', a) == 2 and _escuro(S, e) and 'fenda' not in (a.get('vs_cortes') or ()): _cega(S, e, a)


def _cega(S, e, a):
    if a['nome'] in (e.get('vs_cegou') or ()): return
    e.setdefault('vs_cegou', []).append(a['nome']); voz_diz(S, e, 'veste', 'luz', 2); _R().poe(S, a, 'cego', 1, e['nome'])


# ====================================================================================================== O GOLPE: o corte (luta.dano) e o que vem depois (luta.golpeou)
def _derruba_ele(S, e, dano): return dano >= e['pv']


def _passagem2(S, a, e, w, dano):
    if _v(S, e, 'passagem', a) != 2 or w.get('area'): return False
    L = _L(); lado = e.get('vs_lado', 'trás'); passo = -L.frente(e) if lado == 'trás' else L.frente(e); casas = TV.NUM['salto_casas'] if e['pv'] >= e['pvmax'] * .25 else 1
    if _salto(S, e, e['x'] + passo * casas): return False
    voz_diz(S, e, 'veste', 'passagem', 2); gasta(S, e, 'veste', 'passagem', 2)
    e['x'] += passo * casas; e['agarrado'] = None; resto = max(0, dano - int(TV.NUM['salto_teto'] * e['pvmax']))
    L.diz(S, f"    o golpe acha o ar: {e['nome']} surge na casa {e['x']}" + (f'; a ponta ainda pega: {resto}' if resto else ''))
    if resto: no_outro(S, e, resto, f"a ponta do golpe alcança {e['nome']}")
    return True


def _agua3(S, a, e, w, dano):
    if not e.get('vs_corre'): return False
    e.pop('vs_corre'); gasta(S, e, 'veste', 'água', 3); voz_diz(S, e, 'veste', 'água', 3); _L().diz(S, f"    o golpe passa por {e['nome']} como por água"); return True


def _sorte2(S, a, e, w, dano):
    if _v(S, e, 'sorte', a) != 2 or not _derruba_ele(S, e, dano) or _ja_salvo(e): return False
    voz_diz(S, e, 'veste', 'sorte', 2); gasta(S, e, 'veste', 'sorte', 2); e['fx_usos']['imortal'] = 1; e['vs_salvou'] = 'sorte'; e['vs_devo'] = True
    resto = max(0, e['pv'] - 1); _L().diz(S, f"    o golpe que derrubaria {e['nome']} erra por um dedo: ele fica com 1 de PV")
    no_outro(S, e, resto, f"o raspão em {e['nome']}"); return True


def _sorte3(S, a, e, w, dano):
    if _v(S, e, 'sorte', a) != 3 or not _derruba_ele(S, e, dano) or _ja_salvo(e): return False
    L = _L(); viz = sorted((o for o in S['L'] if o is not e and o is not a and o['estado'] == 'pe' and L.dist(o, e) <= TV.NUM['sorte_vizinho']), key=lambda o: (L.dist(o, e), o['nome']))
    if not viz: return False
    voz_diz(S, e, 'veste', 'sorte', 3); gasta(S, e, 'veste', 'sorte', 3); e['vs_devo'] = True
    no_outro(S, viz[0], dano, f"a desgraça de {e['nome']} cai no vizinho"); return True


def _sal3(S, a, e, w, dano):
    if _v(S, e, 'sal', a) != 3 or 'sem vida' not in (a.get('tracos') or ()) or a['nome'] in (e.get('vs_hesitou') or ()): return False
    e.setdefault('vs_hesitou', []).append(a['nome']); voz_diz(S, e, 'veste', 'sal', 3); _L().diz(S, f"    {a['nome']} hesita diante do sal: o primeiro golpe não sai"); return True


def _sorte1(S, a, e, w, dano):
    if not (S.get('gv') or {}).get('crit') or _v(S, e, 'sorte', a) != 1: return 0
    voz_diz(S, e, 'veste', 'sorte', 1); gasta(S, e, 'veste', 'sorte', 1); e['vs_leve'] = True; q = int(dano * .5 * meia(S, e, 'veste', 'sorte'))
    _L().diz(S, f"    a sorte tira {q} do crítico"); return q


def _elo2(S, a, e, w, dano):
    o = _L().por_nome(S, e.get('vs_ligado') or '')
    if not o or o['estado'] != 'pe' or _L().dist(o, e) > TV.NUM['elo_casas'] or o is a: return 0
    q = dano // 2; no_outro(S, o, q, f"o elo com {e['nome']}"); return q


def _vento3(S, a, e, w, dano):
    if not w.get('distancia') or _v(S, e, 'vento', a) != 3: return 0
    voz_diz(S, e, 'veste', 'vento', 3); e['vs_leve'] = 'vento'; q = int(dano * TV.NUM['vento_tiro'] * meia(S, e, 'veste', 'vento'))
    _L().diz(S, f"    o vento tira {q} do tiro"); return q


def _fome1(S, a, e, w, dano):
    if _v(S, e, 'fome', a) != 1 or dano <= 0: return 0
    voz_diz(S, e, 'veste', 'fome', 1); gasta(S, e, 'veste', 'fome', 1); q = min(dano, int(TV.NUM['fome_come'] * e['pvmax'] * meia(S, e, 'veste', 'fome')))
    _L().diz(S, f"    a roupa come {q} do golpe"); return q


@G.em('luta.dano', 45)
def _dano(dano, S, a, e, w):
    if dano <= 0 or e.get('bicho') or not _ess(S, e).get('veste'): return dano
    S['gv']['vs_antes'] = [len(e['feridas']), list(e['sangra']) if e['sangra'] else None, len(e['filetes']), bool(e.get('veneno')), e['chao'], e.get('atordoado', 0), e.get('preso', False), e['fol']]
    for zera in (_passagem2, _agua3, _sorte2, _sorte3, _sal3):
        if zera(S, a, e, w, dano): return 0
    if a.get('bicho', '') and str(a['bicho']).startswith('dragão') and w.get('golpe') == 'sopro' and _v(S, e, 'fogo', a) >= 2:
        dano = _fogo_toca(S, a, e, dano)
        if not dano: return 0
    q = 0
    for corta in (_sorte1, _elo2, _vento3, _fome1): q += corta(S, a, e, w, dano - q)
    q = min(q, dano // 2); dano -= q
    if _v(S, e, 'peso', a) == 1 and dano < TV.NUM['peso_minimo'] * e['pvmax']:
        voz_diz(S, e, 'veste', 'peso', 1); S['gv']['seco'] = 'fraco demais para contar'; return 0
    return dano


def _fecha_ferida(S, e, antes):
    """desfaz a ferida que este golpe abriu"""
    if len(e['feridas']) <= antes[0]: return False
    parte, grave = e['feridas'].pop(); e['chao'] = antes[4]; e['atordoado'] = antes[5]; e['preso'] = antes[6]
    if parte == 'tronco': e['fol'] = min(e['folmax'], antes[7])
    if e.get('sangra') and antes[1] is None: e['sangra'] = None
    return True


@G.em('luta.golpeou', 45)
def _golpeou(S, a, e, w, dano, parte):
    L = _L()
    for k, q, porque in S.pop('vs_cai', None) or ():
        o = L.por_nome(S, k)
        if o: fere(S, a, o, q, porque)
    if dano > 0 and (a.get('ess') or a.get('vs_custa')): a['vs_g'] = dano; a['vs_bateu'] = True; a.pop('vs_oculto', None)
    if e.get('vs_chao_r') is not None: e['vs_chao_r'] = S['r']
    if e['estado'] == 'caido': e['vs_pisado'] = True
    for f in (a, e):
        if f.get('vs_q') is not None and _quebradas(S, f) != f['vs_q']: refaz(S, f)
    if e.get('bicho') or e is a or not _ess(S, e).get('veste') and not e.get('vs_custa'): return
    antes = (S.get('gv') or {}).get('vs_antes'); perto = not w.get('distancia') and not w.get('area')
    nova = antes is not None and len(e['feridas']) > antes[0]
    leve = e.pop('vs_leve', None)
    if antes is not None:
        if nova and (leve == 'vento' or leve is True and dano < T.FERIDA * e['pvmax']): _fecha_ferida(S, e, antes) and L.diz(S, f"    a ferida não abre em {e['nome']}"); nova = False
        if nova and _v(S, e, 'gelo') == 1 and e['feridas'][-1][0] in [x[0] for x in e['feridas'][:-1]]:
            voz_diz(S, e, 'veste', 'gelo', 1); _fecha_ferida(S, e, antes); nova = False
        if nova and e['feridas'][-1][1] and _v(S, e, 'podridão') == 3:
            voz_diz(S, e, 'veste', 'podridão', 3); gasta(S, e, 'veste', 'podridão', 3); _fecha_ferida(S, e, antes); e['vs_fede'] = True; nova = False
        if _v(S, e, 'terra') == 1 and e['chao'] and not antes[4]: e['chao'] = False; voz_diz(S, e, 'veste', 'terra', 1); L.diz(S, f"    {e['nome']} não cai")
        if _v(S, e, 'luz') == 3 and S['r'] == 1 and e['chao'] and not antes[4] and L.tem(a, 'bote'): e['chao'] = False; voz_diz(S, e, 'veste', 'luz', 3); L.diz(S, f"    o bote não derruba {e['nome']}")
    veneno_novo = antes is not None and e.get('veneno') and not antes[3]
    if veneno_novo:
        if _v(S, e, 'fome') == 2 and not e.get('vs_comeu_veneno'): _come(S, e, 'vs_comeu_veneno'); e['veneno'] = None
        elif _v(S, e, 'veneno', a) == 1:
            if w['cat'] < (S['itens'].get(peca(S, e, 'veste', 'veneno')) or {}).get('cat', 0): e['veneno'] = None; L.diz(S, f"    o veneno não pega em {e['nome']}")
            else: e['veneno'][1] = max(1, math.ceil(e['veneno'][1] / TV.NUM['veneno_dura'])); voz_diz(S, e, 'veste', 'veneno', 1)
        elif _v(S, e, 'veneno', a) == 3: e['vs_vcura'] = e['veneno']; e['veneno'] = None; voz_diz(S, e, 'veste', 'veneno', 3)
        elif _v(S, e, 'sal', a) == 1: _adia(S, e, 'veneno', e['veneno'], 2, 'sal'); e['veneno'] = None
        elif _v(S, e, 'tempo', a) == 1: _adia(S, e, 'veneno', e['veneno'], 1, 'tempo'); e['veneno'] = None
    if antes is not None and e['estado'] == 'pe':
        fogo = [x for x in e['filetes'][antes[2]:] if x[2] == 'fogo']; sang = [x for x in e['filetes'][antes[2]:] if x[2] != 'fogo']
        if fogo and _v(S, e, 'fogo', a) in (2, 3) and e.get('vs_fogo1'): e['filetes'] = [x for x in e['filetes'] if x[2] != 'fogo']; L.diz(S, f"    o fogo não abre em {e['nome']}")
        elif fogo and _v(S, e, 'fogo', a) == 2: e['vs_fogo1'] = True
        if fogo and _v(S, e, 'água') == 1: _tira_fogo(S, e)
        novo_sangue = sang or e.get('sangra') and antes[1] is None
        if (fogo or novo_sangue) and _v(S, e, 'fome') == 2:
            if fogo and not e.get('vs_comeu_fogo'): _come(S, e, 'vs_comeu_fogo'); e['filetes'] = [x for x in e['filetes'] if x not in fogo]
            if novo_sangue and not e.get('vs_comeu_sangue'): _come(S, e, 'vs_comeu_sangue'); e['sangra'] = antes[1]; e['filetes'] = [x for x in e['filetes'] if x not in sang]
        elif (fogo or novo_sangue) and _v(S, e, 'tempo', a) == 1:
            for x in [x for x in e['filetes'][antes[2]:]]: e['filetes'].remove(x); _adia(S, e, 'filete', x, 1, 'tempo')
            if e.get('sangra') and antes[1] is None: _adia(S, e, 'sangra', e['sangra'], 1, 'tempo'); e['sangra'] = None
        if _v(S, e, 'sangue') == 1: _so_o_maior(S, e)
    if dano > 0 and e.get('agarrado') == a['nome']:
        n = _v(S, e, 'fogo', a)
        if n == 1 and a['estado'] == 'pe' and a['nome'] not in (e.get('vs_queimou') or ()):
            e.setdefault('vs_queimou', []).append(a['nome']); voz_diz(S, e, 'veste', 'fogo', 1)
            L._filete(S, a, max(1, int(TV.NUM['fogo_agarra'] * G_(S, e, a) * meia(S, e, 'veste', 'fogo'))), 2, 'fogo')
            if getattr(_R(), 'toca', None): _R().toca(S, e, a, 'fogo')
        if _v(S, e, 'espinho', a) == 2: voz_diz(S, e, 'veste', 'espinho', 2); _R().poe(S, a, 'preso', 2, e['nome'])
    if perto and a['estado'] == 'pe' and e['estado'] == 'pe':
        _de_volta(S, a, e, w, dano, nova, antes)
    if dano > 0 and e['estado'] == 'pe' and w.get('item') in S['itens'] and not w.get('corpo') and _v(S, e, 'fome', a) == 3 and a.get('vs_fio', 0) * TV.NUM['fome_fio'] < TV.NUM['fome_fio_teto']:
        a['vs_fio'] = a.get('vs_fio', 0) + 1; voz_diz(S, e, 'veste', 'fome', 3); L.diz(S, f"    a arma de {a['nome']} perde o fio: −{int(100 * min(TV.NUM['fome_fio_teto'], TV.NUM['fome_fio'] * a['vs_fio']))}% por golpe até amolar")


def _come(S, e, marca):
    e[marca] = True; voz_diz(S, e, 'veste', 'fome', 2); it = S['itens'].get(peca(S, e, 'veste', 'fome'))
    q = min(TV.NUM['fome_dur'], it['dur'][1] - it['dur'][0]) if it else 0
    if q > 0: it['dur'][0] += q
    _L().diz(S, f"    a roupa come antes de começar (+{q} de durabilidade)")


def _adia(S, e, que, v, turnos, ess):
    e.setdefault('vs_tarde', []).append([e['turnos_n'] + turnos + 1, que, list(v)]); voz_diz(S, e, 'veste', ess, 1)
    _L().diz(S, f"    o {'veneno' if que == 'veneno' else 'sangue' if que == 'sangra' or v[2] != 'fogo' else 'fogo'} só pega em {turnos} turno{'s' if turnos > 1 else ''}")


def _de_volta(S, a, e, w, dano, nova, antes):
    """quem golpeia de perto leva o que a roupa devolve"""
    L = _L()
    if dano > 0 and _v(S, e, 'gelo', a) == 2 and e.get('vs_lentou_r') != [S['r'], a['nome']]:
        e['vs_lentou_r'] = [S['r'], a['nome']]; voz_diz(S, e, 'veste', 'gelo', 2); _R().poe(S, a, 'lento', 1, e['nome'])
    if dano > 0 and _v(S, e, 'raio') == 2 and not w.get('corpo') and w.get('item') in S['itens'] and S['itens'][w['item']].get('familia') not in ('bastão', 'punho', None) and not _veste_de(S, a, 'terra') \
            and a['nome'] not in ((e.get('vs_raio') or [None, []])[1] if (e.get('vs_raio') or [None])[0] == S['r'] else []):
        r = e.get('vs_raio')
        if not r or r[0] != S['r']: r = [S['r'], []]
        r[1].append(a['nome']); e['vs_raio'] = r
        voz_diz(S, e, 'veste', 'raio', 2); fere(S, e, a, TV.NUM['raio_volta'] * dano * meia(S, e, 'veste', 'raio'), 'o choque volta pelo ferro')
        if a['estado'] == 'pe' and getattr(_R(), 'toca', None): _R().toca(S, e, a, 'raio')
    if dano > 0 and w.get('alcance', 1) < 2 and _v(S, e, 'espinho', a) == 1:
        voz_diz(S, e, 'veste', 'espinho', 1); fere(S, e, a, TV.NUM['espinho_fere'] * dano * meia(S, e, 'veste', 'espinho'), f"os espinhos de {e['nome']}")
    if antes is not None and (nova or e.get('sangra') and antes[1] is None) and _v(S, e, 'veneno', a) == 2 and a['estado'] == 'pe':
        q = max(1, int(dano * .15 * meia(S, e, 'veste', 'veneno'))); a['veneno'] = [max(q, (a.get('veneno') or [0])[0]), 2]; voz_diz(S, e, 'veste', 'veneno', 2); L.diz(S, f"    o sangue de {e['nome']} envenena {a['nome']} ({q} por rodada)")
    if dano > 0 and w.get('corpo') and _v(S, e, 'podridão', a) == 2 and not a.get('vs_podre') and 'sem vida' not in (a.get('tracos') or ()):
        a['vs_podre'] = True; voz_diz(S, e, 'veste', 'podridão', 2); L.diz(S, f"    {a['nome']} adoece: −2 em tudo e 1 de fôlego a menos por turno")
    if _v(S, e, 'luz', a) == 2 and _escuro(S, e) and 'fenda' not in (a.get('vs_cortes') or ()): _cega(S, e, a)


def _veste_de(S, a, ess): return any(x[0] == ess for x in _ess(S, a).get('veste') or ())


@G.em('luta.cai', 70)
def _cai(S, e, dano):
    L = _L()
    for o in S['L']:                                        # elo 3: o dono segura o primeiro dos seus que cairia
        if o is e or o['lado'] != e['lado'] or o['estado'] != 'pe' or not (o.get('ess') or {}).get('veste') or _ja_salvo(o) or _v(S, o, 'elo') != 3: continue
        voz_diz(S, o, 'veste', 'elo', 3); gasta(S, o, 'veste', 'elo', 3); o['fx_usos']['imortal'] = 1; o['vs_salvou'] = 'elo'; q = max(0, int((1 - e['pv']) / 2))
        L.diz(S, f"    ✦ {e['nome']} fica de pé com 1 de PV; metade do resto cai em {o['nome']}"); e['pv'] = 1; fere(S, None, o, q, 'o elo cobra'); return True
    if e.get('bicho') or not (e.get('ess') or {}).get('veste') or _ja_salvo(e): return False
    if _v(S, e, 'gelo') == 3:
        voz_diz(S, e, 'veste', 'gelo', 3); gasta(S, e, 'veste', 'gelo', 3); e['vs_gelo'] = S['r'] + 1; e['fx_usos']['imortal'] = 1; e['vs_salvou'] = 'gelo'
        L.diz(S, f"    ✦ o frio segura {e['nome']}: 1 de PV; cai no fim da rodada seguinte se não passar de {int(100 * TV.NUM['gelo_cura'])}%"); return True
    if _v(S, e, 'sangue') == 3 and (e['pv'] + dano) < e['pvmax'] * .25:
        voz_diz(S, e, 'veste', 'sangue', 3); gasta(S, e, 'veste', 'sangue', 3); e['fx_usos']['imortal'] = 1; e['vs_salvou'] = 'sangue'
        L.diz(S, f"    ✦ {e['nome']} não cai de uma vez: 1 de PV"); return True
    if _v(S, e, 'tempo') == 2 and dano:
        voz_diz(S, e, 'veste', 'tempo', 2); gasta(S, e, 'veste', 'tempo', 2); e['fx_usos']['imortal'] = 1; e['vs_salvou'] = 'tempo'
        _volta_golpe(S, e, dano); return True
    return False


def _volta_golpe(S, e, dano):
    L = _L(); era = e['pv'] + dano; e['pv'] = max(1, min(e['pvmax'], era)); q = int(dano * TV.NUM['tempo_volta'])
    e['vs_volta'] = [S['r'] + TV.NUM['tempo_depois'], q]
    if e['feridas'] and len(e['feridas']) > e.get('feridas_antes', 0): e['feridas'].pop()
    L.diz(S, f"    ✦ o golpe volta atrás: {e['nome']} com {e['pv']} de PV; {q} cai daqui a {TV.NUM['tempo_depois']} rodadas")


@G.em('luta.golpeou', 30)
def _lembra_golpe(S, a, e, w, dano, parte):
    """o último golpe que ele levou (o voltar o desfaz)"""
    if dano > 0 and not e.get('bicho') and e['estado'] == 'pe' and dict(_ess(S, e).get('veste') or ()).get('tempo', 0) >= 2: e['vs_ultimo'] = [dano, len(e['feridas'])]


# ====================================================================================================== AS ORDENS, O ROBÔ, A LINHA
def _opcao_ok(S, f, verbo):
    x = TV.VERBOS[verbo]
    if verbo == 'soltar o chão': return bool(f.get('vs_fincado'))
    if verbo == 'fincar' and f.get('vs_fincado'): return False
    if verbo == 'voltar': return _v(S, f, 'tempo') == 2 and bool(f.get('vs_ultimo'))
    if verbo == 'ler': return _v(S, f, 'mente') == 2 and not f.get('vs_lido')
    if verbo == 'ligar': return _v(S, f, 'elo') == 2 and not f.get('vs_ligado')
    if verbo == 'correr' and f.get('vs_corre'): return False
    if verbo == 'relampejo' and (not S['r'] or f.get('vs_extra_r') == S['r'] or f['fol'] < TV.NUM['raio_folego']): return False      # antes da rodada 1 não há turno: nada entra na fila
    return _v(S, f, x['ess']) == x['n']


def _tem(S, f, verbo):
    x = TV.VERBOS[verbo]; return any(e == x['ess'] and n >= x['n'] for e, n in _ess(S, f).get('veste') or ())


def _verbos():
    d = dict(TV.VERBOS)
    for m in (FOCO, CORO):
        d.update(getattr(m, 'VERBOS', None) or {} if m is not None else {})
    return d


def _acha_verbo(txt):
    for v in sorted(_verbos(), key=len, reverse=True):
        if txt == v or txt.startswith(v + ' '): return v, txt[len(v):].strip()
    return None, ''


MUDO = 'a peça não responde agora. Nada mudou.'      # a recusa única de quem não tem a página: nem condição, nem custo, nem quem serve


def _alvo_de(S, f, v):
    """os nomes com que o verbo serve AGORA ([] se ele não pede alvo), ou None se não há com quem. O inimigo mais perto primeiro. Não escreve: é a conta da tela e a da ordem sem nome"""
    x = _verbos()[v]; k = x.get('alvos', 0); L = _L()
    if not k: return []
    gente = sorted(S['L'], key=lambda o: (o['lado'] == f['lado'], L.dist(f, o), o['nome']))
    if v in TV.VERBOS:
        de = [o for o in gente if o['estado'] == 'pe' and o is not f and (v != 'ligar' or o['lado'] == f['lado'])]
        return [de[0]['nome']] if de else None
    if k == 1:
        o = next((o for o in gente if not FOCO._porque(S, f, v, [o])), None)
        return [o['nome']] if o else None
    amigos = sorted(gente, key=lambda o: o['lado'] != f['lado'])      # nos verbos de dois, o do seu lado vem primeiro (`juntos em ALIADO e INIMIGO`)
    boas = [o for o in amigos if FOCO._em(S, f, v, o) is None]
    par = next(((a, b) for a in boas for b in (gente if v != 'juntos' else [g for g in gente if g['lado'] != f['lado']]) if a is not b and not FOCO._porque(S, f, v, [a, b])), None)
    return [par[0]['nome'], par[1]['nome']] if par else None


def sobrou(x):
    """uma ordem da área com alguma coisa a mais atrás: recusa inteira, como o motor faz com `segurar X` (engolida calada, levava o feitiço escrito depois dela)"""
    sys.exit(f'sobrou "{x}": cada ordem vai sozinha, com o nome na frente (as duas cabem no mesmo comando). Nada mudou.')


def _em_nomes(nomes): return (' em ' + ' e '.join(nomes)) if nomes else ''


def nomes_ditos(S, r):
    """[(o que se escreveu, o lutador ou None)] dos nomes de uma ordem (`em A e B`, `A, B`). Primeiro os nomes inteiros de quem está na luta, do mais comprido para o mais curto, sem contar artigo nem acento ("Rui o Coxo", "guarda da ponte e
    do rio"); só o que sobra se parte por "e" e por vírgula, e aí vale o pedaço do nome, como no resto da luta"""
    L = _L(); limpa = lambda t: ' '.join(w for w in L.magia._sem_acento(t).replace('-', ' ').split() if w not in L._ARTIGOS); pal = r.replace(',', ' , ').split(); out = []; i = 0
    while i < len(pal):
        if pal[i].lower() in ('e', 'em', 'com', ','): i += 1; continue
        k = o = None
        for k in range(len(pal), i, -1):
            t = ' '.join(pal[i:k]); o = next((x for x in S['L'] if x['nome'].lower() == t.lower()), None) or next((x for x in S['L'] if limpa(t) and pal[k - 1].lower() not in L._ARTIGOS and limpa(x['nome']) == limpa(t)), None)
            if o: break
        if o is None:
            k = next((k for k in range(i, len(pal)) if pal[k].lower() in ('e', ',')), len(pal)); t = ' '.join(pal[i:k]); o = L._quem_e(S['L'], t) if limpa(t) else None
        out.append((t, o)); i = k
    return out


def _alvos(S, f, resto, n, serve=None, mudo=False):
    """os nomes ditos na ordem, conferidos. serve(o): quem o verbo aceita (o foco: o caído, o morto); sem ele, quem está de pé"""
    L = _L()
    if not n: return sobrou(resto) if resto else []
    gente = [o for o in S['L'] if serve(o)] if serve else L.de_pe(S)
    out = []; ditos = nomes_ditos(S, resto)
    if len(ditos) > n: sobrou(' e '.join(x for x, _ in ditos[n:]))
    for nome, o in ditos:
        if o not in gente: o = None
        if o is None and serve: sys.exit(f'a peça não puxa para "{nome}" agora' + (f': puxa para {", ".join(o["nome"] for o in gente)}' if gente and not mudo else '') + '. Nada mudou.')
        if o is None: sys.exit(f'não há "{nome}" de pé. De pé: {", ".join(o["nome"] for o in L.de_pe(S))}')
        out.append(o['nome'])
    if len(out) < n: sys.exit('diga em quem: `em NOME' + (' e NOME' if n > 1 else '') + '` no fim da ordem. Nada mudou.')
    return out


@G.em('luta.ordem', 35)
def _ordem(S, f, txt):
    p = txt.lower().split()
    if not p: return None
    if p[0] == 'baixar' and len(p) > 1: return _baixar(S, f, p[1], ' '.join(p[2:]))
    if p[0] in ('coro', 'larga', 'oferece') and CORO is not None:
        v, resto = _acha_verbo(' '.join(p))
        if v is None: return None
    elif p[0] in ('suspender', 'arriscar', 'poupar') and FOCO is not None and hasattr(FOCO, 'antes'): return FOCO.antes(S, f, txt)
    elif p[0] == 'chamar' and len(p) > 1:
        r = ' '.join(p[1:])
        if r.split()[0] in ('veste', 'foco'):              # chamar sem saber: o verbo de maior nível da peça
            uso = r.split()[0]; meus = _chamaveis(S, f, uso)
            if not meus: return None
            v, resto = meus[0], r[len(uso):].strip()
        else: v, resto = _acha_verbo(r)
        if v is None: return None
    else: return None
    x = _verbos()[v]; dono = TV.VERBOS if v in TV.VERBOS else None
    if dono is not None:
        if not _tem(S, f, v) or not _opcao_ok(S, f, v) and not _conhece(f, x['ess'], x['n']): return None      # a que cala e ele não conhece responde como a que não existe
        sabe_ = _conhece(f, x['ess'], x['n'])
        al = _alvos(S, f, resto, x['alvos']) if resto or not x['alvos'] else _alvo_de(S, f, v) or sys.exit(MUDO)
        if v == 'ligar' and (al[0] == f['nome'] or _L().por_nome(S, al[0])['lado'] != f['lado']): sys.exit('ligar pede um aliado' if sabe_ else MUDO)
        if not _opcao_ok(S, f, v): sys.exit(MUDO)
        if not x['acao'] or v == 'ligar' and not S['r']:
            _faz(S, f, v, al); return ''
        S['ordens'][f['nome']] = dict(acao='var', ac=['vs', v, al], diz=txt); return ''
    m = FOCO if v in (getattr(FOCO, 'VERBOS', None) or {}) else CORO
    if not _serve(S, f, v): return None
    if m is FOCO:
        if not FOCO.serve_agora(S, f, v) and not FOCO.conhece(f, x['ess'], x['n']): return None
        sabe_ = FOCO.conhece(f, x['ess'], x['n'])
        al = _alvos(S, f, resto, x.get('alvos', 0), lambda o: FOCO.aceita(S, f, v, o), not sabe_) if resto or not x.get('alvos') or v == 'guardar' else _alvo_de(S, f, v) or sys.exit(MUDO)
        if (pq := FOCO.recusa_verbo(S, f, v, al)): sys.exit(f'{pq}. Nada mudou.' if sabe_ else MUDO)      # a recusa vem antes do turno: a ação não se perde
        if v == 'guardar': S['ordens'][f['nome']] = dict(acao='var', ac=['vs', v, FOCO.guarda_padrao(S, f)], diz=txt); return ''
    else:
        if (pq := CORO.nao_serve(S, f, v)): sys.exit(f'{pq}. Nada mudou.')      # quem não tem a peça, ou a tem fora de hora, ouve não antes de o turno gastar
        al = _alvos(S, f, resto, x.get('alvos', 0))
    if not x.get('acao', 1): return '' if m.faz(S, f, v, al) else None
    S['ordens'][f['nome']] = dict(acao='var', ac=['vs', v, al], diz=txt); return ''


def _chamaveis(S, f, uso):
    """os verbos da peça que a ordem aceita AGORA, o de maior nível primeiro (a tela só oferece `chamar veste|foco` se houver)"""
    if uso == 'veste': return sorted((v for v in TV.VERBOS if _tem(S, f, v) and _opcao_ok(S, f, v) and _alvo_de(S, f, v) is not None), key=lambda v: -TV.VERBOS[v]['n'])
    if FOCO is None: return []
    return sorted((v for v in FOCO.VERBOS if _serve(S, f, v) and FOCO.serve_agora(S, f, v) and (v == 'guardar' or _alvo_de(S, f, v) is not None)), key=lambda v: (-FOCO.VERBOS[v]['n'], v == 'marcar'))      # voltar à sombra vem antes de a deixar de novo


def _puxa(S, f, uso, nome):
    """a opção do que o jogador ainda não sabe: o verbo que a ordem escolheria, sem nome nem regra, com o nome de quem a peça puxa (se pede alguém)"""
    m = _chamaveis(S, f, uso)
    if not m: return []
    al = [] if m[0] == 'guardar' else _alvo_de(S, f, m[0])
    return [dict(k=f'vs:?{uso}', nome=f"{nome} puxa para {' e '.join(al) or 'algum lado'}", ordem=f'chamar {uso}{_em_nomes(al)}', faz='?', preco='?', pode=True, porque='')]


def _serve(S, f, v):
    x = _verbos()[v]
    if v in TV.VERBOS: return _tem(S, f, v)
    uso, e = x.get('uso'), x.get('ess')
    if e is None: return True
    return any(q == e and n >= x.get('n', 1) for q, n in _ess(S, f).get(uso) or ())


def _pode_baixar(S, f):
    """as essências que `baixar` muda nesta luta: as que ele conhece, têm nível que descer (2 ou 3; o coro, qualquer um) e ainda não falam baixo"""
    d = _ess(S, f); return [e for e in dict.fromkeys(x[0] for u in ('veste', 'foco', 'coro') for x in d.get(u) or () if (x[1] > 1 or u == 'coro') and _conhece_uso(f, u, x[0], x[1])) if e not in (f.get('vs_baixo') or ())]


def _baixar(S, f, ess, resto=''):
    d = _ess(S, f)
    if not any(x[0] == ess and _conhece_uso(f, u, ess, x[1]) for u in ('veste', 'foco', 'coro') for x in d.get(u) or ()):      # a que ele não conhece responde como a que não está na peça
        if ess in TE.E: sys.exit(f"nada no que {f['nome']} leva responde a isso. Nada mudou.")
        return None
    if resto: sobrou(resto)
    if ess in (f.get('vs_baixo') or ()): sys.exit(f"{TE.E[ess]['nome']} já fala baixo em {f['nome']}. Nada mudou.")
    if ess not in _pode_baixar(S, f): sys.exit(f"{TE.E[ess]['nome']} já fala no nível mais baixo. Nada mudou.")
    f.setdefault('vs_baixo', []).append(ess)
    custo = S['r'] > 1
    if custo: f['var_deve'] = f.get('var_deve', 0) + 1
    return f"{f['nome']} fala baixo: {TE.E[ess]['nome']} um nível abaixo até o fim da luta" + (' (custa uma ação)' if custo else '')


def _faz(S, f, verbo, alvos):
    """as ordens da veste"""
    L = _L(); o = L.por_nome(S, alvos[0]) if alvos else None
    if verbo == 'relampejo':
        voz_diz(S, f, 'veste', 'raio', 3); gasta(S, f, 'veste', 'raio', 3); f['fol'] -= TV.NUM['raio_folego']; f['vs_lento'] = True; f['vs_extra_r'] = S['r']
        if not S['fila'] or S['fila'][0] != f['nome']: S['fila'].insert(0, f['nome'])
        L.diz(S, f"  {f['nome']} relampeja: joga outro turno logo a seguir (−{TV.NUM['raio_folego']} de fôlego; na próxima rodada é o último)")
    elif verbo == 'fincar':
        voz_diz(S, f, 'veste', 'terra', 3); f['vs_fincado'] = True; L.diz(S, f"  {f['nome']} finca os pés: nada o tira dali, ninguém cruza a casa (`chamar soltar o chão` solta)")
    elif verbo == 'soltar o chão': f.pop('vs_fincado', None); L.diz(S, f"  {f['nome']} solta o chão")
    elif verbo == 'correr': f['vs_corre'] = True; L.diz(S, f"  {f['nome']} amolece como água: o próximo golpe que acertaria passa por ele")
    elif verbo == 'voltar':
        dano, n = f.pop('vs_ultimo'); voz_diz(S, f, 'veste', 'tempo', 2); gasta(S, f, 'veste', 'tempo', 2)
        if len(f['feridas']) >= n and n > f.get('feridas_antes', 0): f['feridas'] = f['feridas'][:n - 1]
        f['pv'] = min(f['pvmax'], f['pv'] + dano); q = int(dano * TV.NUM['tempo_volta']); f['vs_volta'] = [S['r'] + TV.NUM['tempo_depois'], q]
        L.diz(S, f"  o golpe volta atrás: {f['nome']} com {f['pv']} de PV; {q} cai daqui a {TV.NUM['tempo_depois']} rodadas")
    elif verbo == 'sumir':
        f['vs_lado'] = 'frente' if f.get('vs_lado') == 'trás' else 'trás'; L.diz(S, f"  {f['nome']} deixa dito: se o golpe vier, ele sai para {f['vs_lado']}")
    elif verbo == 'ligar':
        if o is None or o is f or o['lado'] != f['lado']: L.diz(S, '  o elo não pega'); return
        voz_diz(S, f, 'veste', 'elo', 2); f['vs_ligado'] = o['nome']; o['vs_ligado'] = f['nome']; L.diz(S, f"  {f['nome']} liga-se a {o['nome']}: cada golpe fere metade em cada, até {TV.NUM['elo_casas']} casas")
    elif verbo == 'ler':
        voz_diz(S, f, 'veste', 'mente', 2); c, g = G.de_lado(S, o); c['var'] = True; era = L.D; L.D = L.Dados(S['r'] * 1000 + o['x'] + 7)
        try: ac = L._decide(c, g, False)
        finally: L.D = era
        f['vs_lido'] = o['nome']; diz = G.primeiro('luta.ato', c, g, ac)
        frase = diz[0] if diz else {'golpe': 'golpear', 'anda': 'andar', 'espera': 'esperar', 'folego': 'tomar fôlego', 'sopro': 'soprar', 'lanca': 'lançar', 'atira': 'atirar', 'levanta': 'levantar'}.get(ac[0], 'agir')
        L.diz(S, f"  {f['nome']} lê {o['nome']}: ele vai {frase}" + (f" ({ac[1]['nome']})" if ac[0] == 'golpe' and isinstance(ac[1], dict) else '') + '; dali em diante acerta com 2 a menos em quem o leu')


@G.em('luta.acao', 45)
def _acao(S, f, ac):
    if ac[0] != 'vs': return False
    v, al = ac[1], ac[2]
    if v in TV.VERBOS:
        if _opcao_ok(S, f, v): _faz(S, f, v, al)
        else:
            volta = bool(f.get('controla') and TV.VERBOS[v]['acao'])      # a cena mudou entre a ordem e a vez: a ação não se perde
            if volta: f['_uni_mais'] = f.get('_uni_mais', 0) + 1
            _L().diz(S, f"  a peça de {f['nome']} não responde agora: nada se gasta" + (', e a ação volta' if volta else ''))
    else:
        m = FOCO if v in (getattr(FOCO, 'VERBOS', None) or {}) else CORO
        if m is None or not m.faz(S, f, v, al): _L().diz(S, f"  a peça de {f['nome']} não responde agora")
    return True


ROBO = {'relampejo': lambda S, f: any(o['estado'] == 'pe' and abs(o['x'] - f['x']) <= 1 for o in _L().inimigos(S, f)) and f['fol'] >= TV.NUM['raio_folego'] + 2,
        'fincar': lambda S, f: (S.get('lugar') or {}).get('largura') and any(abs(o['x'] - f['x']) <= 1 for o in _L().inimigos(S, f)),
        'correr': lambda S, f: f['pv'] < f['pvmax'] * .6 and any(abs(o['x'] - f['x']) <= 1 for o in _L().inimigos(S, f)),
        'voltar': lambda S, f: (f.get('vs_ultimo') or [0])[0] >= f['pvmax'] * .3,
        'ligar': lambda S, f: False, 'ler': lambda S, f: False, 'sumir': lambda S, f: False, 'soltar o chão': lambda S, f: False}


@G.em('luta.decide', 45)
def _decide(S, f, pagou):
    if f.get('bicho') or not (f.get('ess') or {}).get('veste'): return None
    for v, x in TV.VERBOS.items():
        if ROBO[v](S, f) and _opcao_ok(S, f, v):
            if x['acao']: return ('vs', v, [])
            _faz(S, f, v, []); return None
    return None


@G.em('luta.opcoes', 45)
def _opcoes(S, f):
    d = _ess(S, f)
    if not d.get('veste'): return (FOCO.opcoes(S, f) if FOCO is not None and hasattr(FOCO, 'opcoes') else []) + (CORO.opcoes(S, f) if CORO is not None and hasattr(CORO, 'opcoes') else [])
    out = []; sabidas = [(v, x) for v, x in TV.VERBOS.items() if _tem(S, f, v) and _opcao_ok(S, f, v) and _conhece(f, x['ess'], x['n']) and _alvo_de(S, f, v) is not None]
    for v, x in sabidas:
        out.append(dict(k='vs:' + v, nome=f"chamar {v}", ordem=f"chamar {v}{_em_nomes(_alvo_de(S, f, v))}", faz=TF.na_luta(TV.VESTE[x['ess']][x['n']]), preco='1 ação' if x['acao'] else 'sem ação', pode=True, porque=''))
    m = _chamaveis(S, f, 'veste')
    if m and not _conhece(f, TV.VERBOS[m[0]]['ess'], TV.VERBOS[m[0]]['n']): out += _puxa(S, f, 'veste', 'a peça')
    for m in (FOCO, CORO):
        if m is not None and hasattr(m, 'opcoes'): out += m.opcoes(S, f)
    return out


SEM_ACAO = ('sem ação', 'sem gastar ação', '?')


@G.em('luta.opcoes_prontas', 45)
def _companhia(ops, S, f):
    """o feitiço que vai junto da ordem que não gasta ação (a tela escreve as duas, para digitar as duas): mandada sozinha, ela saía e quem luta de longe passava o turno parado. A voz que vale para o próximo feitiço (suspender, arriscar,
    poupar, repetir, dizer) leva um que lhe sirva; se nenhum serve agora, ela também não serve, e não se oferece"""
    meus = [o for o in ops if str(o.get('k', '')).startswith('vs:') and o['pode'] and o['preco'] in SEM_ACAO]
    if not meus or not S.get('magia') or not f.get('feiticos'): return ops
    import leitura, tabelas_magia as TG; L = _L(); fica = next((x for x in L._fila(S, f) if not L.de_uma_vez(x)), None) or {}; geral = leitura._com_o_que(S, f, ops)
    lanca = [(o, str(o['k']).split(' ')[0]) for o in ops if o.get('magia') and o['pode'] and str(o['ordem']).startswith('lancar ') and ' preco=' not in o['ordem']]
    def serve(k, pede):
        x = TG.FEITICOS.get(k) or {}
        return FOCO.de_fogo(k) and x.get('tipo') == 'area' and not x.get('poupa') if pede == 'fogo' else x.get('tipo') == 'dano' and (pede != 'alvo' or not x.get('area'))
    fora = []
    for o in meus:
        if not o.get('pede'):
            if geral: o.update(com=geral, junto=True)
            continue
        if fica.get('acao') == 'lancar' and serve(fica.get('feitico'), o['pede']): continue      # a ordem que fica já lança o que serve
        c = min((x for x, k in lanca if serve(k, o['pede'])), key=lambda x: ('(longe' in x['faz'], ' em ' not in x['ordem']), default=None)
        if c is None: fora.append(o); continue
        o.update(com=c['ordem'] if not fica or fica.get('acao') == 'segurar' else c['ordem'].replace(' sempre', ''), junto=True)      # com outra ordem de pé, o feitiço vai uma vez, e ela volta
    return [o for o in ops if not any(o is x for x in fora)]


def _conhece_uso(f, uso, ess, n=1):
    """a página desta essência neste uso, no nível `n` ou acima, ou o que ele já viu agir nesta luta"""
    if uso != 'coro' and any(x[0] == uso and x[1] == ess and x[2] >= n for x in f.get('vs_viu') or ()): return True
    if uso == 'veste': return _conhece(f, ess, n)
    if uso == 'foco': return FOCO is not None and FOCO.conhece(f, ess, n)
    return CORO is not None and bool(CORO._sabe_coro(f, ess))


def _conhece(f, ess, n): return any(e == ess and x >= n for e, x in (f.get('vs_sabe') or ())) or any(u == 'veste' and e == ess and x >= n for u, e, x in f.get('vs_viu') or ())


@G.em('ficha.gente', 71)
def _sabe_ficha(E, p, F):
    pid = F.get('id')
    if not pid or pid not in E['gente'] or not p.get('jogador'): return
    L = [[k.partition('/')[2].partition('@')[0], v.get('n', 1)] for k, v in ((p.get('marca') or {}).get('caderno') or {}).items() if v and k.startswith('ess/') and k.endswith('@veste')]
    if L: F['vs_sabe'] = L


@G.em('luta.linha', 45)
def _linha(S, f):
    out = []
    if f.get('vs_fincado'): out.append('fincado')
    if f.get('vs_ligado'): out.append(f"ligado a {f['vs_ligado']}")
    if f.get('vs_corre'): out.append('como água')
    if f.get('vs_gelo'): out.append('o frio o segura')
    if f.get('vs_podre'): out.append('doente')
    if f.get('vs_fio'): out.append(f"arma sem fio (−{int(100 * min(.5, TV.NUM['fome_fio'] * f['vs_fio']))}%)")
    return out


@G.em('luta.esconde', 45)
def _esconde(S, o):
    for k in ('vs_ultimo', 'vs_volta', 'vs_custa', 'vs_iid', 'vs_rec', 'vs_tarde'): o.pop(k, None)


# ====================================================================================================== O FIM: parar antes, voltar ao mundo
@G.em('luta.acaba', 50)
def _acaba(S):
    if S.get('duelo'): return False
    f = next((f for f in S['L'] if f.get('controla') and f.get('id') and f['estado'] != 'morto' and nivel(S, f, 'veste', 'tempo', resposta=False) == 3), None)
    if not f: return False
    k = peca(S, f, 'veste', 'tempo'); iid = (S['itens'].get(k) or {}).get('id')
    if not iid: return False
    voz_diz(S, f, 'veste', 'tempo', 3); S['paradas'].append(TV.AMANHECE.format(n=f['nome'], iid=iid)); return True


@G.em('luta.volta', 45)
def _volta(E, S, f, pid, ja):
    ef = []; L = []
    for iid, ch in f.get('vs_iid') or ():
        if iid in E['itens']['itens']: L = usa_ef(E, iid, ch, ja + ef); ef = [x for x in ef if x[:3] != ['mundo', 'oculto', f'peca/{iid}.usou']] + L
    p = E['gente'].get(pid) or {}
    if f.get('vs_salvou') and (p.get('marca') or {}).get('vs_salvo') != E['relogio']['dia']: ef.append(['pessoa', pid, 'marca.vs_salvo', 'poe', E['relogio']['dia']])
    if p.get('jogador'):
        for uso, e, n in f.get('vs_viu') or ():
            ef += [x for x in ensina_ef(E, pid, e, uso, n) if x not in ef and not any(y[:3] == x[:3] for y in ja)]
        for e in f.get('vs_sofreu') or ():
            ef += [x for x in sofrida_ef(E, pid, e) if not any(y[:3] == x[:3] for y in ja + ef)]
    if f.get('vs_fede') and f['estado'] != 'morto': ef.append(['pessoa', pid, 'marca.vs_fede', 'poe', E['relogio']['dia'] + TV.DIA['fede_dias']])
    if (f.get('vs_custa') or {}).get('mente') and any(o.get('agressor') == f['nome'] and o['estado'] == 'morto' and not o.get('bicho') for o in S['L']):
        ef.append(['pessoa', pid, 'marca.vs_magoa', 'poe', E['relogio']['dia']])
    if f['estado'] != 'morto' and f.get('feridas') and dict(_ess(S, f).get('veste') or ()).get('sangue') == 2 and len(f['feridas']) > 0:
        ef.append(['ferida', pid, 'repousa', -2])
    for m in (FOCO, CORO):
        if m is not None and hasattr(m, 'volta_ef'): ef += m.volta_ef(E, S, f, pid, ja + ef) or []
    X = _X()
    if not X._itens(S, f):                                  # a conta do que as peças de chefe e de essência tiraram (quem não leva matéria de nome)
        for iid, o_que, q in f.get('mat_conta') or ():
            it = E['itens']['itens'].get(iid)
            if it: X.cobrou(E, dict(it, dono=pid), f'dur.{iid}' if o_que == 'dur' else o_que, q, dito=True)
    return ef


# ====================================================================================================== O DIA
@G.em('bloco', 45)
def _bloco(E, pid, esforco, dorme):
    ef = []
    p = E['gente'][pid]; mk = p.get('marca') or {}
    if _tem_essencia(E, pid): ef += _bloco_veste(E, pid, esforco, dorme)
    if mk.get('vs_magoa') is not None and dorme:
        ef += [['pessoa', pid, 'marca.vs_magoa', 'poe', None], ['pessoa', pid, 'sono', 'soma', TV.DIA['mente_sono']]]
        _X().cobrou(E, dict(nome='a mágoa que a roupa guardou', id='magoa', dono=pid), 'sono', TV.DIA['mente_sono'])
    for m in (FOCO, CORO):
        if m is not None and hasattr(m, 'dia_ef'): ef += m.dia_ef(E, pid) or []
    return ef


def _noite(E, p, ef, pid):
    """é a primeira cobrança desta noite? marca.vs_sono = [o bloco da última cobrança, o último bloco dormido]: cobra de novo um dia inteiro depois, ou num sono novo de outro dia"""
    agora = E['relogio']['dia'] * M.BLOCOS_DIA + E['relogio']['bloco']; m = (p.get('marca') or {}).get('vs_sono')
    cobra = not m or agora - m[0] >= M.BLOCOS_DIA or agora - m[1] > 1 and m[0] // M.BLOCOS_DIA != E['relogio']['dia']
    ef.append(['pessoa', pid, 'marca.vs_sono', 'poe', [agora if cobra else m[0], agora]])
    return cobra


def _bloco_veste(E, pid, esforco, dorme):
    ef = []; p = E['gente'][pid]; hoje = E['relogio']['dia']
    pecas = _pecas_de(E, pid); cu = custas([v for _, v in pecas], (CORO.coro_fora(E, pid) or ()) if CORO is not None and hasattr(CORO, 'coro_fora') else ())
    cu = {e: q for e, q in cu.items() if q != 2}
    repouso = bool(dorme) or esforco == 'repouso'
    if repouso and na_pele(E, pid, 'vida') == 1:
        for i in range(len(p.get('feridas') or [])): ef.append(['ferida', pid, 'repousa', TV.DIA['vida_repouso'], i])
    if dorme and na_pele(E, pid, 'vida') == 1 and (p.get('corpo') or {}).get('cansaco', 0) > 0: ef.append(['pessoa', pid, 'cansaco', 'soma', -1])
    def cobra(ess, o_que, q, *efs):
        ef.extend(efs); custa_no_dia(E, pid, ess, o_que, q); ef.extend(sofrida_ef(E, pid, ess))
    comida = (p.get('carga') or {}).get('comida', 0)
    if dorme and cu and _noite(E, p, ef, pid):      # o que a regra diz "por dia" cobra uma vez por noite, não por bloco de sono
        if cu.get('fome'):
            if comida >= 1: cobra('fome', 'carga.comida', 1, ['pessoa', pid, 'carga.comida', 'soma', -1])
            else:
                it = next((it for it, v in pecas if 'fome' in custas([v]) and it['dur'][0] > 1), None)
                if it: cobra('fome', f"dur.{it['id']}", 1, ['item', it['id'], 'dur', 'soma', -1])
        if cu.get('podridão') and comida >= 1 and not cu.get('fome'): cobra('podridão', 'carga.comida', 1, ['pessoa', pid, 'carga.comida', 'soma', -1])
        if cu.get('tempo') and any(ch.startswith('veste/tempo/') and hoje - d == 1 for it, _ in pecas for ch, d in _usos_da_peca(E, it['id']).items()):
            cobra('tempo', 'cansaco', TV.DIA['tempo_cansa'], ['pessoa', pid, 'cansaco', 'soma', TV.DIA['tempo_cansa']])
        if cu.get('peso') and p.get('corpo') and esforco != 'repouso':
            cobra('peso', 'cansaco', 1, ['pessoa', pid, 'cansaco', 'soma', 1])
        if cu.get('veneno') and __import__('estado').sorte(E, f'vestes|veneno|{pid}').random() < .05:
            cobra('veneno', 'cansaco', 1, ['pessoa', pid, 'cansaco', 'soma', 1])
        if cu.get('vida') and comida < 1: cobra('vida', 'cansaco', 1, ['pessoa', pid, 'cansaco', 'soma', 1])
        if cu.get('sangue'):
            mk = p.get('marca') or {}; ult = max(mk.get('mat.luta') or 0, mk.get('luta_dia') or 0)
            if hoje - ult >= TV.DIA['sangue_dias']:
                import pessoas, estado
                pvmax = pessoas.ficha(estado.lutador(E, pid))['pvmax']; q = min(int(TV.DIA['sangue_pv'] * pvmax), p.get('pv', pvmax) - 1)
                if q > 0: cobra('sangue', 'pv', q, ['pessoa', pid, 'pv', 'soma', -q])
    return ef


# ---------- o andar escondido, o prumo, quem caça magia ----------
@G.em('manha.mais', 45)
def _manha(E, p, teste):
    if teste != 'escondido': return 0
    pid = next((k for k, q in E['gente'].items() if q is p), None) or p.get('id')
    if not pid or pid not in E['gente'] or not _tem_essencia(E, pid): return 0
    v = 0; escuro = E['relogio']['bloco'] in M.ESCUROS
    if escuro and na_pele(E, pid, 'sombra') == 1: v += 2
    if na_pele(E, pid, 'silêncio') == 1: v += 4
    cu = custas([x for _, x in _pecas_de(E, pid)], (CORO.coro_fora(E, pid) if CORO is not None else None) or ())      # o coro cobra em dobro, nunca menos: o som e a luz das três também se notam
    if cu.get('som', 0) >= .5: v -= 4
    if cu.get('luz', 0) >= .5: v -= 20
    return v


@G.em('passiva', 45)
def _passiva(E, p, gancho, ctx):
    if gancho != 'prumo' or E is None: return 0
    pid = next((k for k, q in E['gente'].items() if q is p), None)
    if not pid or not _tem_essencia(E, pid): return 0
    return -1 if custas([x for _, x in _pecas_de(E, pid)]).get('passagem') in (.5, 1) else 0


@G.em('ermo.acaso', 46)
def _acaso(x, E, pid, lid):
    if not pid or not G.vale(E) or not _tem_essencia(E, pid): return x
    return x * 1.1 if custas([v for _, v in _pecas_de(E, pid)]).get('elo') in (.5, 1) else x


# ====================================================================================================== A TELA
def conhecida(E, pid, ess, it=None):
    """o jogador sabe o NOME desta essência nesta peça? Só quem tem página dela (ess/) ou da matéria (mat/): o que sente sem saber é o sinal"""
    L = (((E['gente'].get(pid) or {}).get('marca') or {}).get('caderno') or {}) if pid else {}
    ms = [f"mat/{it.get(c)}" for c in ('materia_de', 'liga', 'segunda') if it and isinstance(it.get(c), str)]
    return any(v and (k.partition('@')[0] == f'ess/{ess}' or k.partition('@')[0] in ms) for k, v in L.items())


def _cobra_de(v):
    """as essências que cobram o `custa` nesta peça vestida ou foco (o mesmo que a luta cobra)"""
    if ES.uso_da_peca(v) == 'veste': return list(custas([v]))
    if ES.uso_da_peca(v) != 'foco' or v.get('gasto'): return []
    m = TM.MATERIAL.get(v.get('materia_de')); out = []
    if m and m.get('de') == 'chefe' and not v.get('dada') and _M().dose(v): out.append(m['essencia'])
    x = ES._nucleo(v) if v.get('nucleo_de') or v.get('nucleo_essencia') else None
    return out + [x] if x and x not in out else out


def _texto_custa(uso, ess): return TV.VESTE[ess]['custa'] if uso == 'veste' else FOCO.TF.dito(FOCO.TF.FOCO[ess]['custa']) if FOCO is not None else '?'


def _linhas_peca(E, it, pid):
    v = _M().vista(E, it); uso = ES.uso_da_peca(v); out = []
    onde = {'veste': 'vestida', 'foco': 'no foco', 'ferramenta': 'na bancada'}.get(uso)
    if not onde: return out
    for e, n, _ in ES.da_peca(v):
        sinal = TE.E[e]['sinal']
        if not (pid and conhecida(E, pid, e, v)): out.append(f"{onde}: ? (sinal: {sinal})"); continue
        sabida = sabe(E, pid, e, uso, n)
        faz = (texto_uso(e, uso, n) or 'nada') if sabida else '?'
        if sabida and uso in ('foco', 'ferramenta') and FOCO is not None and not getattr(FOCO, 'texto' if uso == 'foco' else 'texto_tool')(e, n):
            faz += f" (neste grau {'ele ainda fala como o de baixo' if uso == 'foco' else 'ela ainda trabalha como a de baixo'})" if any(getattr(FOCO, 'texto' if uso == 'foco' else 'texto_tool')(e, m) for m in range(1, n)) else ' (neste grau ainda não fala)'
        out.append(f"{vestida(e) if uso == 'veste' else TE.E[e]['nome'] + ' ' + onde}: {faz}" + ('' if sabida else f" (sinal: {sinal})"))
    return out


def _gasta_a_peca(uso, e, n):
    """o nível da voz que de fato age neste grau, se ela racha a peça; senão 0"""
    if uso == 'foco' and FOCO is not None:
        while n and n not in FOCO.TF.FOCO[e]: n -= 1
    return n if cobra_g(uso, e, n) else 0


@G.em('peca.mostra', 45)
def _mostra(E, it, pid):
    if not it.get('id'): return []
    out = _linhas_peca(E, it, pid)
    if not out: return []
    v = _M().vista(E, it)
    uso = ES.uso_da_peca(v); ns = max((_gasta_a_peca(uso, e, n) for e, n, _ in ES.da_peca(v) if pid and conhecida(E, pid, e, v) and sabe(E, pid, e, uso, n)), default=0)
    if ns and it.get('dur'):                                                    # só a voz que gasta a peça conta falas (o sussurro e o martelo não racham por falar)
        gasto = max(1, math.ceil(it['dur'][1] * TV.GOL[min(ns, 3)] / (2 if it['tipo'] == 'armadura' else 1)))
        out.append(f"aguenta mais {it['dur'][0] // gasto} falas até rachar")
    if pid and CORO is not None and hasattr(CORO, 'aviso'):
        a = CORO.aviso(E, pid, it['id'])
        if a: out.append(a)
    return out


@G.em('missao.trama', 45)
def _trama(E, reg):
    q = (reg or {}).get('de')
    import estado
    if q not in E['gente']: return []
    r = estado.sorte_fixa(E, f"vestes|pede|{reg.get('paga')}|{q}|{E['relogio']['dia']}")
    if r.random() >= 1 / 3: return []
    e = r.choice(sorted(TV.VESTE)); return [('vs_pede', e), ('vs_boca', TV.VESTE[e]['pede'])]


@G.em('missao.fim', 45)
def _missao_fim(E, mid, pid, ja):
    """o quarto a mais é de quem CUMPRE a missão vestido do que se pediu (a frase da missão: missoes.texto)"""
    m = E['mundo']['missoes'].get(mid) or {}; e = m.get('vs_pede'); q = m.get('de')
    if not e or q not in E['gente'] or pid not in E['gente']: return []
    cumpre = any(e in [x for x, _, _ in ES.da_peca(v)] and ES.uso_da_peca(v) == 'veste' for _, v in _pecas_de(E, pid))
    if not cumpre: return []
    tem = int(E['gente'][q].get('moedas') or 0) + sum(int(x[4]) for x in ja or () if x[:4] == ['pessoa', q, 'moedas', 'soma'])
    extra = min(int((m.get('paga') or 0) * .25), max(0, tem))
    if extra <= 0: return []
    if E['gente'][pid].get('jogador') and isinstance((E.get('turno') or {}).get('notas'), list): E['turno']['notas'].append(f"a missão {mid}: {E['gente'][q]['nome']} gosta do que viu na roupa e paga {extra} de prata a mais")
    return [['pessoa', q, 'moedas', 'soma', -extra], ['pessoa', pid, 'moedas', 'soma', extra]]


def vestiu(E, pid, iid):
    """(ato.vestir) a frase do coro e do conjunto; o espinho espeta quem veste"""
    if not G.vale(E): return ''
    import estado
    it = E['itens']['itens'].get(iid); out = []
    if not it: return ''
    v = _M().vista(E, it); cu = custas([v])
    if cu.get('espinho'):
        import pessoas
        pvmax = pessoas.ficha(estado.lutador(E, pid))['pvmax']; q = min(max(1, int(.02 * pvmax)), E['gente'][pid].get('pv', pvmax) - 1)
        if q > 0:
            estado.aplica(E, 'vestir', [['pessoa', pid, 'pv', 'soma', -q]], onde=estado.onde(E, pid), quem=[pid], texto=f"{it['nome']} espeta quem veste: {q} de PV")
            _X().cobrou(E, dict(it, dono=pid), 'pv', q); out.append(f"{it['nome']} espeta quem veste: −{q} de PV.")
    if CORO is not None and hasattr(CORO, 'aviso'):
        a = CORO.aviso(E, pid, iid)
        if a: out.append(a)
    return '\n'.join(out)


def pode_vestir(E, pid, iid):
    """(ato.vestir) o corte que vai por cima tem comando próprio"""
    if not G.vale(E): return None
    it = E['itens']['itens'].get(iid) or {}
    if it.get('corte') in ('legua', 'avental'): return f"{it.get('nome', 'isto')} se põe por cima: `vestes.py cobre {iid}`"
    return None


def mesa(E):
    if not G.vale(E): return []
    import estado
    eu = estado.eu(E)
    if not eu or not _tem_essencia(E, eu):
        return []
    partes = []
    d = corpo(E, eu)
    if d.get('veste'):
        nomes = [TE.E[e]['nome'] for e, _ in d['veste'] if conhecida(E, eu, e)]
        partes.append('veste: ' + ', '.join(nomes) if nomes else 'uma peça responde')
    if CORO is not None and hasattr(CORO, 'linhas_mesa'): partes += CORO.linhas_mesa(E, eu) or []
    if not partes: return []
    s = 'Roupa: ' + ' · '.join(partes)
    while len(s.encode()) > 110: s = s[:-2].rstrip(' ·,')
    return [s]


def so_mestre(E):
    if not G.vale(E) or CORO is None or not hasattr(CORO, 'linhas_mestre'): return []
    return CORO.linhas_mestre(E)


def virada(E):
    if not G.vale(E): return
    for m in (CORO, FOCO):
        if m is not None and hasattr(m, 'semana_ef') and E['relogio']['dia'] % 7 == 0:
            import estado
            ef = m.semana_ef(E)
            if ef: estado.aplica(E, 'variedade', ef, texto='(segredo do Mestre) a semana da roupa')


# ====================================================================================================== A ENTRADA
def efeitos_entrada(E):
    """[(tipo, efeitos, texto, lugar)] da entrada: três pessoas do mundo passam a ter uma peça de essência, e a moda da capital; a segunda vez não faz nada"""
    if (E['mundo'].get('oculto') or {}).get('vestes/moda') is not None: return []
    import estado, itens
    out = []; usados = set()
    tres = (('lavrador', 'armadura', 'couro-de-inverneira', dict(material='couro', cobre=['tronco'])), ('sacerdote', 'amuleto', 'ferro-sineiro', {}), ('caçador', 'amuleto', 'cobre-de-raiz', {}))
    mapa = {'sacerdote': ('sacerdote', 'clérigo', 'sineiro'), 'caçador': ('caçador',), 'lavrador': ('lavrador', 'camponês')}
    n = E['itens']['seq']
    for papel, tipo, mat, extra in tres:
        if mat not in TM.MATERIAL: continue
        cand = sorted(k for k, p in E['gente'].items() if p.get('estado') == 'vivo' and not p.get('jogador') and p.get('papel') in mapa[papel] and p.get('lugar') in E['lugares'] and p.get('lugar') not in usados
                      and p['lugar'] != _vale_do_corvo(E) and not estado.fora(E, k))
        if not cand: continue
        k = cand[estado.sorte_fixa(E, f'vestes|entrada|{papel}').randrange(len(cand))]; p = E['gente'][k]; usados.add(p['lugar'])
        cat = TM.MATERIAL[mat]['cat']
        it = itens.item(tipo, cat, f"{'casaco' if tipo == 'armadura' else 'amuleto'} de {p['nome'].split()[0]}", efeitos=[], materia_de=mat, **extra, **_talhe(p, tipo))
        livre = tipo == 'armadura' and not any(x.get('uso') == 'veste' and set(x.get('cobre') or ()) & set(it.get('cobre') or ()) for x in E['itens']['itens'].values() if x.get('dono') == k) \
            or tipo == 'amuleto' and estado.pecas(E, k)['pescoco'] is None
        it.update(dono=k); n += 1; ef = [['item', 'nasce', it]]
        if livre: ef.append(['item', f'i{n:04d}', 'uso', 'poe', 'veste' if tipo == 'armadura' else 'pescoco'])
        out.append(('gera', ef, f"(segredo do Mestre) {p['nome']} tem uma peça que responde", p.get('lugar')))
    import tabelas_segredo
    for chave, papeis, ess, cat in tabelas_segredo.VESTES.get('coros') or ():
        cand = sorted(k for k, p in E['gente'].items() if p.get('estado') == 'vivo' and not p.get('jogador') and p.get('papel') in papeis and p.get('nivel', 0) >= tabelas_segredo.VESTES['nivel'] and p.get('lugar') in E['lugares']
                      and not estado.fora(E, k) and not any(x.get('dono') == k and x.get('uso') in ('veste', 'escudo', 'pescoco') for x in E['itens']['itens'].values()))
        if not cand: continue
        k = cand[estado.sorte_fixa(E, f'vestes|coro|{chave}').randrange(len(cand))]; p = E['gente'][k]; nome = p['nome'].split()[0]; ef = []
        for tipo, uso, extra, o_que in (('armadura', 'veste', dict(material='couro', cobre=['tronco']), 'gibão'), ('armadura', 'veste', dict(material='couro', cobre=['cabeça']), 'capuz'), ('amuleto', 'pescoco', {}, 'amuleto')):
            it = itens.item(tipo, cat, f'{o_que} de {nome}', efeitos=[], liga_de=[ess], **extra, **_talhe(p, tipo)); it.update(dono=k); n += 1
            ef += [['item', 'nasce', it], ['item', f'i{n:04d}', 'uso', 'poe', uso]]
        out.append(('gera', ef, f"(segredo do Mestre) {p['nome']} herdou três peças", p.get('lugar')))
    out.append(('gera', [['mundo', 'oculto', 'vestes/moda', 'poe', E['relogio']['dia']]], '(segredo do Mestre) a capital tem a sua moda', None))
    if FOCO is not None and hasattr(FOCO, 'entrada_ef'): out += FOCO.entrada_ef(E) or []
    if CORO is not None and hasattr(CORO, 'entrada_ef'): out += CORO.entrada_ef(E) or []
    return out


def _talhe(p, tipo):
    """a armadura nasce com o talhe do corpo do dono (a de gente não entra em uso no corpo miúdo, e a entrada inteira cairia)"""
    import estado
    return dict(talhe='miúdo') if tipo == 'armadura' and estado.corpo_de(p) == 'miúdo' else {}


def _vale_do_corvo(E):
    return next((k for k, l in E['lugares'].items() if l.get('nome') == 'Vale do Corvo'), None)


# ====================================================================================================== OS COMANDOS
def _quem(E, a):
    import estado
    q = next((x[5:] for x in a if x.startswith('quem=')), None)
    return estado.pessoa_dita(E, q), [x for x in a if not x.startswith('quem=')]


def c_veste(E, a):
    import estado
    pid, _ = _quem(E, a); p = E['gente'][pid]; out = [f"A roupa de {p['nome']}:"]
    for it, v in _pecas_de(E, pid):
        if ES.uso_da_peca(v) not in ('veste', 'foco'): continue
        ls = _linhas_peca(E, it, pid)
        for l in ls: out.append(f"- {it['nome']} ({it['id']}): {l}")
    d = corpo(E, pid)
    if d.get('dormem'): out.append('dormem (são mais de três vozes): ' + ', '.join(TE.E[e]['nome'] if conhecida(E, pid, e) else TE.E[e]['sinal'] for e in d['dormem']))
    for it, v in _pecas_de(E, pid):
        for e in _cobra_de(v): out.append(f"- {it['nome']} cobra sempre ({TE.E[e]['nome']}): {_texto_custa(ES.uso_da_peca(v), e)}" if conhecida(E, pid, e, v) else f"- {it['nome']} ({it['id']}): cobra: ?")
    if CORO is not None: out += CORO.linhas_cortes(E, pid)
    if any(ES.uso_da_peca(v) == 'veste' for _, v in _pecas_de(E, pid)) and (CORO.coro_fora(E, pid) if CORO is not None else None): out.append('- ' + CORO.linhas_mesa(E, pid)[0] + ' (`vestes.py coro`)')
    sei = [(u, x) for u in ('veste', 'foco', 'coro') for x in d.get(u) or () if (x[1] > 1 or u == 'coro') and (CORO._sabe(E, pid, x[0]) if u == 'coro' else sabe(E, pid, x[0], u, x[1]))]      # só com a página do nível se conta que há nível a baixar
    ja = set((p.get('marca') or {}).get('vs_baixo') or []); baixo = [e for e in dict.fromkeys(x[0] for _, x in sei) if e in ja]
    if baixo: out.append('falando baixo: ' + ', '.join(baixo))
    desce = [e for e in dict.fromkeys(x[0] for _, x in sei) if e not in ja]
    if desce: out.append('Na luta, ' + ' ou '.join(f'`baixar {e}`' for e in desce) + ' faz a voz falar um nível abaixo até o fim dela (da rodada 2 em diante, custa uma ação); fora dela, `vestes.py fala PEÇA baixo`.')
    if len(out) == 1: out.append('nada nela responde a nada.')
    return '\n'.join(out)


def c_fala(E, a):
    import estado
    pid, a = _quem(E, a)
    if len(a) != 2 or a[1] not in ('baixo', 'alto'): sys.exit('uso: python3 vestes.py fala IID baixo|alto')
    it = E['itens']['itens'].get(a[0])
    if not it or it.get('dono') != pid: sys.exit(f'não há a peça "{a[0]}" com ele')
    v = _M().vista(E, it); uso = ES.uso_da_peca(v); tudo = ES.da_peca(v); es = [e for e, n, _ in tudo if n >= 2]
    if not tudo: sys.exit(f"{it['nome']} não responde a nada: não há o que baixar. Nada mudou.")
    sabida = all(conhecida(E, pid, e, v) and sabe(E, pid, e, uso, n) for e, n, _ in tudo)      # sem a página de cada voz no nível dela, a resposta é uma só: não conta se há nível a baixar
    if sabida and not es: sys.exit(f"{it['nome']} já fala no nível mais baixo. Nada mudou.")
    b = set((E['gente'][pid].get('marca') or {}).get('vs_baixo') or []); era = set(b)
    b = b | set(es) if a[1] == 'baixo' else b - set(es)
    if b != era: estado.aplica(E, 'servico', [['pessoa', pid, 'marca.vs_baixo', 'poe', sorted(b) or None]], onde=estado.onde(E, pid), quem=[pid], texto=f"{E['gente'][pid]['nome']} manda {it['nome']} falar {a[1]}")
    if not sabida: return f"Você pede {'menos' if a[1] == 'baixo' else 'tudo'} a {it['nome']}. Se a peça tem nível para {'descer' if a[1] == 'baixo' else 'voltar'}, ela obedece: ?"
    return f"{it['nome']} fala {'um nível abaixo' if a[1] == 'baixo' else 'como sempre'}."


@G.em('ficha.gente', 72)
def _baixo_ficha(E, p, F):
    b = (p.get('marca') or {}).get('vs_baixo')
    if b: F['vs_baixo'] = list(b)


def c_amanhece(E, a):
    import estado, ato
    pid, a = _quem(E, a)
    if len(a) != 1: sys.exit('uso: python3 vestes.py amanhece IID')
    iid = a[0]; it = E['itens']['itens'].get(iid)
    if not it or it.get('dono') != pid or not it.get('uso'): sys.exit(f'não há a peça "{iid}" em uso')
    S = None; arq = None
    for l in E['turno']['lutas']:
        if l['fim']: continue
        try: s = json.load(open(estado.arq_abre(l['arq']), encoding='utf-8'))
        except (ValueError, OSError): continue
        if s.get('fim') is None and s.get('vs_fim') and any(f.get('id') == pid for f in s['L']): S, arq = s, l['arq']; break
    nega = lambda q: sys.exit(q if sabe(E, pid, 'tempo', 'veste', 3) else 'nada no que ele veste responde a isso agora. Nada mudou.')
    if S is None: nega('não há luta parada no fim: a peça não tem o que desfazer')
    f = next(f for f in S['L'] if f.get('id') == pid)
    if f['estado'] == 'morto': nega('a peça não responde')
    if nivel(S, f, 'veste', 'tempo', resposta=False) != 3 or peca(S, f, 'veste', 'tempo') is None or (S['itens'][peca(S, f, 'veste', 'tempo')]).get('id') != iid: nega(f"{it['nome']} não responde agora")
    voltas = []
    for q, p in E['gente'].items():
        for m, x in (p.get('marca') or {}).items():
            if m in ('caca', 'masmorra', 'viagem') and isinstance(x, dict) and x.get('fase') == 'luta' and x.get('luta') == arq: voltas.append((q, m, dict(x)))
    ato.luta_larga(E, arq, 'a luta não aconteceu (o amanhecer voltou)')
    ef = [['pessoa', q, f'marca.{m}', 'poe', dict(x, fase='encontro', luta=None)] for q, m, x in voltas]
    ef += [['mundo', 'oculto', f'peca/{iid}.dorme', 'poe', 'para sempre: já devolveu um dia']] + usa_ef(E, iid, 'veste/tempo/3')
    ef += ensina_ef(E, pid, 'tempo', 'veste', 3)
    estado.aplica(E, 'servico', ef, onde=estado.onde(E, pid), quem=[pid], texto=f"{E['gente'][pid]['nome']} acorda no minuto de antes: a luta não aconteceu; {it['nome']} fica muda")
    return f"A luta não aconteceu. {it['nome']} é só metal agora. O que se viu fica na cabeça dele, e o bando continua ali, sem saber de nada."


def _preso_onde(E, pid):
    """(o tipo da prisão, o registro) de onde a parede se atravessa: 'cativo' e 'cela' (quedas.py), 'corda' (a prisão de reinos_leis, grau 2 ou 3, que não passou pela cela); (None, None) sem parede. A detenção de grau 1 não tem cela"""
    q = mod('quedas'); x = ((E['gente'][pid].get('marca') or {}).get('detido')) or {}
    if q is not None and q._cativo(E, pid): return 'cativo', q._cativo(E, pid)
    if q is not None and q._cela(E, pid): return 'cela', q._cela(E, pid)
    return ('corda', x) if isinstance(x, dict) and x.get('r') and 'viu' not in x and x.get('g', 1) >= 2 else (None, None)


def _larga_na_cela(E, pid, lid):
    """(quem manda ali, as peças que ficam): na cela, tudo o que não vai vestido no corpo; sem ninguém que mande, não há portaria (a regra da fuga, quedas._c_cela)"""
    import estado
    q = mod('quedas'); s = q._senhor(E, lid); cima = ((E['gente'][pid].get('marca') or {}).get('por_cima'))
    return s, [i for i, it in q._itens(E, pid) if not estado._presa(E, it) and it.get('tipo') != 'gazua' and i != cima and not (it.get('uso') and ES.uso_da_peca(it) == 'veste')] if s else []


def _atravessa(E, pid):
    """(o porquê de não atravessar agora ou None, a peça, o tipo da prisão, o registro dela). O comando e a tela da prisão perguntam aqui"""
    it = next((it for it, v in _pecas_de(E, pid) if ES.uso_da_peca(v) == 'veste' and any(e == 'passagem' and n == 3 for e, n, _ in ES.da_peca(v))), None)
    if not it or na_pele(E, pid, 'passagem') < 3: return 'nada no que ele veste atravessa parede', None, None, None
    if usado(E, it['id'], 'veste/passagem/3', TV.DIA['salto_dias']): return f"a peça não responde: falta voltar a força dela (a cada {TV.DIA['salto_dias']} dias)", it, None, None
    k, x = _preso_onde(E, pid)
    if not k: return 'nada o prende agora', it, None, None
    if x.get('livre'): return 'a porta já está aberta: `tramas.py cativo sai`', it, k, x
    el = mod('elementos'); t = el.fechado(E, x['onde']) if el is not None and getattr(el, 'fechado', None) else None
    return (t if isinstance(t, str) else None), it, k, x


def diz_atravessa(E, pid):
    """a linha da tela da prisão (quedas: a cela e o cativeiro): só a quem tem a página, e só quando o comando aceitaria agora"""
    if not G.vale(E) or not sabe(E, pid, 'passagem', 'veste', 3): return []
    t, it, _, _ = _atravessa(E, pid); return [] if t else [f"Pela parede, com {it['nome']}: `vestes.py atravessa` (diz antes o que fica para trás; `atravessa sim` vai)."]


def c_atravessa(E, a):
    """`atravessa [sim]`: sem o `sim`, diz o que fica para trás; com ele, sai. A saída é a da FUGA da área que prende (quedas, reinos_vida), sem o dado: o que a fuga custa, esta custa"""
    import estado
    pid, a = _quem(E, a); sim = 'sim' in a; p = E['gente'][pid]; sabe_ = sabe(E, pid, 'passagem', 'veste', 3); q = mod('quedas')
    nega = lambda t: sys.exit(t + '. Nada mudou.' if sabe_ else 'nada no que ele veste responde a isso agora. Nada mudou.')      # sem a página, uma recusa só
    if (t := estado.luta_diz(E)): sys.exit(t)
    t, it, k, x = _atravessa(E, pid)
    if t: nega(t)
    deixou = [y for y in x.get('junto') or [] if q._vivo(E, y)] if k == 'cativo' else []; s, its = _larga_na_cela(E, pid, x['onde']) if k == 'cela' else (None, []); prata = p['moedas'] if s else 0
    if not sim:
        if not sabe_: return '? A roupa puxa para a parede. Não se sabe o que faz nem o que cobra: o que não estiver no corpo pode ficar para trás. Diga `vestes.py atravessa sim` para tentar.'
        fica = ([', '.join(E['itens']['itens'][i]['nome'] for i in its)] if its else []) + ([f'{prata} de prata'] if prata else []) + ([', '.join(E['gente'][y]['nome'] for y in deixou) + ', e não esquece' + ('m' if len(deixou) > 1 else '')] if deixou else []) \
            + ([E['itens']['itens'][i]['nome'] for i in (x.get('armas') or []) + ([x['peca']] if x.get('peca') else []) if i in E['itens']['itens']] if k == 'cativo' else [])
        caca = k != 'cativo' or x['por'] == 'casa'
        return f"{p['nome']} pode atravessar a parede com {it['nome']}, sozinho, com o que veste; a peça só volta a poder em {TV.DIA['salto_dias']} dias. " + (f"Fica para trás: {'; '.join(fica)}. " if fica else '') + ('O nome dele entra na lista dos procurados. ' if caca else '') + 'Para ir: `vestes.py atravessa sim`.'
    meu = usa_ef(E, it['id'], 'veste/passagem/3') + ensina_ef(E, pid, 'passagem', 'veste', 3); como = 'atravessou a parede, com o que vestia.'; v = mod('reinos_vida')
    if k == 'cela':
        ef = [['item', i, 'dono', 'poe', s] for i in its] + q._prata(E, pid, -prata) + q._caixa_de(E, x['onde'], prata) + ([q._poe(pid, 'portaria', dict(onde=x['onde'], com=s, itens=its, prata=prata))] if its or prata else [])
        ef += v.procura(E, pid, x['r'], 2, 'fugiu da cela') if v else []
        return '\n'.join(q._solta_cela(E, pid, como + (' O resto ficou na portaria.' if its or prata else '') + ' O nome entrou na lista.', limpo=False, extra=ef + meu))
    if k == 'corda':
        estado.aplica(E, 'reino', [['pessoa', pid, 'marca.detido', 'poe', None]] + v._fecha_corda(E, x) + v.procura(E, pid, x['r'], 3 if x['g'] == 3 else 2, x.get('por') or 'fuga') + meu, onde=x['onde'], quem=[pid], texto=f"{p['nome']} {como}")
        __import__('caixa').quita(E); return f"{p['nome']} está solto, {estado.em(E, x['onde'])}: {como} O nome entrou na lista."
    ef = [e for y in deixou for e in q._farpa(E, y, 'largou')] + [['pessoa', y, 'marca.cativo', 'poe', dict(q._cativo(E, y), com=None, preco=q.Q.PRECO['minimo'], vigia=2, falhas=0, junto=None, feitos=1)] for y in deixou if q._cativo(E, y)]
    ef += [['pessoa', pid, 'marca.cativo', 'poe', dict(x, marca=False, volta=False, armas=None, junto=None)]] + (v.procura(E, pid, q.TERRA, 1, 'fugiu da mão de uma casa') if v and x['por'] == 'casa' else [])
    estado.aplica(E, 'viagem', ef + meu, onde=x['onde'], quem=[pid], texto=f"{p['nome']} passa pela parede {estado.de(E, x['onde'])}")
    return '\n'.join(q._sai(E, pid, como + (' A casa pôs o nome dele na lista.' if x['por'] == 'casa' else '')))


def comando(a):
    import estado
    meus = dict(veste=c_veste, fala=c_fala, amanhece=c_amanhece, atravessa=c_atravessa)
    outros = {}
    for m, nomes in ((FOCO, ('lavra', 'come', 'entrega', 'caminho', 'guarda', 'marca', 'abre')), (CORO, ('coro', 'escuta', 'corta', 'aprende', 'cobre', 'brasao'))):
        if m is None: continue
        for n in nomes:
            fn = getattr(m, 'c_' + n, None)
            if fn and n not in meus: outros[n] = fn
    todos = dict(meus, **outros)
    if not a or a[0] not in todos: sys.exit('uso: python3 vestes.py ' + '|'.join(sorted(todos)))
    op = dict(x.split('=', 1) for x in a if '=' in x); pos = __import__('sombra').palavras('vestes', [x for x in a if '=' not in x], op)
    E = estado.carrega(); G.carrega()
    if not G.vale(E): sys.exit('este mundo ainda não recebeu a etapa da variedade')
    r = todos[a[0]](E, pos[1:] + [f'{k}={x}' for k, x in op.items()])
    estado.grava(E)
    print(r if isinstance(r, str) else '\n'.join(r or []))


@G.na_tela
def main(a): comando(a)


if __name__ == '__main__':
    import vestes
    vestes.main(sys.argv[1:])
