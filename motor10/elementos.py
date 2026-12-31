#!/usr/bin/env python3
"""elementos.py: A ETAPA DA VARIEDADE, ÁREA 7: A MAGIA CONTRA QUEM E ONDE (a conta do elemento, o chão, o céu, os lugares que puxam, a porta que é balança, como se descobre).      (variedade)
Os números e as frases: tabelas_elementos.py. Cortar a palavra, os feitiços novos, o resto, as obras e o segundo uso do truque: elementos_var.py (este módulo o importa e lhe passa a vez). A regra: projeto/etapa_variedade/regras/07_elementos.md.

O QUE OS OUTROS CHAMAM: ess(k) a essência do feitiço · esses(k) as duas · puxa(E, lid) o que o lugar puxa · marca(E, lid, ess, grau, dia, quem) os efeitos de magia forte largada ali · pegou(S, f, e, k) o feitiço que pega sem ferir também toca
  surdo(S, x, palavra) a casa onde a magia dorme · fechado(S, casa) ou fechado(E, lid) onde ninguém salta · balanca(E, de, para, peso) a conta da porta · acende(S, casa, rodadas) a casa que arde · bebe(S, k) o chão levou o que sobrou
O QUE A LUTA GUARDA (S['el'], até 1 KB, que se salva): chao, lugar, ceu, vento ('A' ou 'B': para que lado sopra), sol (o lado com o sol na cara), sabe (as páginas de quem joga), viu (as que a luta abriu), acesa {casa: última rodada},
  surda [[casa, casas, última rodada, só a palavra]] (a hora surda, e o vazio e o silêncio de outras áreas), raiz [[casa, casas, última rodada]] (casa fechada a salto), e as contas de cada chão. O resto é do elementos_var.
O QUE O MUNDO GUARDA: mundo.oculto 'elementos/LID' {n, acordado, fam}, 'elementos/porta/LID' {dono, lastro, dia}, 'elementos/casa' a conta do telhado, 'elementos/raiz/LID' e 'elementos/estaca/LID' (casa fechada, do elementos_var).
Comandos (só no mundo com o marco da etapa):
  python3 elementos.py                              o que se sabe do chão, do céu e do que se carrega, e o que se pode fazer agora
  python3 elementos.py prova LUGAR [com=FEITIÇO]    soltar um pouco de magia ali e olhar (1 bloco; 1 de Mana, ou uma pedra de feitiço): puxa, engole, ou nada. LUGAR: este, ou um ermo ao lado
  python3 elementos.py pergunta PESSOA              o que quem vive daquele chão sabe dele (de graça para quem gosta de você; senão, prata)
  python3 elementos.py forra [ITEM]                 couro cru por dentro da placa (1 couro, 1 bloco): 28 dias sem o raio saltar dela
  python3 elementos.py porta                        as marcas que você conhece, e o que pesa em cada uma
  python3 elementos.py porta risca | apaga          riscar uma marca aqui (1 bloco), ou apagar a que estiver aqui
  python3 elementos.py porta lastro N | faz N       pousar N pedras de lastro na marca daqui · fazer N pedras (3 de metal comum cada, numa oficina)
  python3 elementos.py porta chama LUGAR peso=N [com=ID,ID]      o porteiro da capital abre para uma marca sua: diga o peso certo (40 de prata por pessoa)
  python3 elementos.py porta tira N                 levar as pedras de lastro que estiverem na marca daqui
  python3 elementos.py abre                         abrir a fogo a estrada que o mato fechou (1 bloco; 3 de Mana num feitiço de fogo, ou 2 tochas)
  python3 elementos.py paga                         a conta de quem perdeu a casa para o fogo da sua luta
  (a porta da torre: `magia_mundo.py lancar porta-da-torre para=LUGAR com=ID,ID`)
"""
import importlib, math, sys
import ganchos as G
import tabelas as T
import tabelas_mundo as M
import tabelas_elementos as TL

_MODS = {}


def _mod(nome):
    """outro módulo da etapa, ou None se ainda não existe"""
    if nome not in _MODS:
        try: _MODS[nome] = importlib.import_module(nome)
        except ModuleNotFoundError as x:
            if x.name != nome: raise
            _MODS[nome] = None
    return _MODS[nome]


def _var(): return _mod('elementos_var')
def _dele(nome, *a, senao=None): f = getattr(_var(), nome, None); return f(*a) if f else senao
def _L(): import luta; return luta
def _s(n): return '' if n == 1 else 's'


# ==================== A ESSÊNCIA DE CADA FEITIÇO ====================
def _base(k): return k.partition('~')[0] if isinstance(k, str) else ''


def _novos(): t = _mod('tabelas_elementos_var'); return getattr(t, 'NOVOS_EL', {}) if t else {}


def ess(k, f=None):
    """a essência que decide (a primeira), ou None: o feitiço de pão, e o texto que não é feitiço"""
    import magia
    b = magia._b(k) if isinstance(k, str) else ''; e = (T.FEITICOS.get(k) or {}).get('elem') or magia.TM.FEITICOS.get(k, {}).get('elem')
    if e: return e
    if b in TL.SEM: return None
    return TL.FEITICO_ESS.get(b) or (_novos().get(b) or {}).get('ess')


def esses(k):
    """as duas, para o foco que lê as duas (área 6): a que decide na frente"""
    import magia
    b = magia._b(k) if isinstance(k, str) else ''; e = ess(k)
    if b in TL.SEM: return (e,) if e else ()
    return tuple(dict.fromkeys(([e] if e else []) + [x for x, L in TL.ESS_FEITICOS.items() if b in L]))


def grau(k): return (T.FEITICOS.get(k) or {}).get('grau', 0)


# ==================== O LUGAR, FORA DA LUTA ====================
def _oc(E): return (E.get('mundo') or {}).get('oculto') or {}
def _dia(E): return E['relogio']['dia']
def _sm():
    try: import tabelas_segredo; return tabelas_segredo.ELEMENTOS or {}
    except (ModuleNotFoundError, AttributeError): return {}


def _livro(E, lid): return _oc(E).get(f'elementos/{lid}') or {}


def _nodoas(E, lid):
    d = _dia(E); return [f for f, v in (_livro(E, lid).get('fam') or {}).items() if isinstance(v, (list, tuple)) and len(v) > 2 and v[2] is not None and d - v[2] < TL.NODOA_DIAS]


def puxa(E, lid):
    """as essências que o lugar puxa: uma, as da nódoa, ou nenhuma"""
    if not G.vale(E) or lid not in E['lugares']: return ()
    r = (E['lugares'][lid].get('regra') or {}) if isinstance(E['lugares'][lid].get('regra'), dict) else {}
    if r.get('essencia'): return (r['essencia'],)
    x = (_sm().get('ONDE_PUXA') or {}).get(lid)
    if x: return (x,)
    n = _nodoas(E, lid)
    if n:
        import tabelas_essencias as TE; return tuple(dict.fromkeys(e for f in n for e in TE.FAMILIAS.get(f, ())))
    return ()


def acordado(E, lid):
    a = _livro(E, lid).get('acordado'); return a is not None and 0 <= _dia(E) - a < TL.ACORDA_DIAS


def _faz(E, lid, k):
    """o que o lugar acordado faz agora (o segredo diz qual faz o quê)"""
    return ((_sm().get('FAZ') or {}).get(lid) or {}).get(k) if acordado(E, lid) else None


def chao_de(E, lid, C=None, agua=False):
    """o chão deste lugar: o que o cenário disser ("chao"), a masmorra, o ermo, o povoado; na estrada, o ermo que ela atravessa"""
    C = C or {}
    if C.get('chao') in TL.CHAO: return C['chao']
    m = C.get('masmorra') if isinstance(C.get('masmorra'), str) else None; l = E['lugares'].get(m or lid) or {}
    if l.get('tipo') == 'masmorra': return TL.DE_MOLDE.get(l.get('molde'))
    if agua: return 'rio'
    if l.get('tipo') == 'estrada': l = E['lugares'].get(l.get('passa')) or {}
    if l.get('tipo') == 'ermo':
        h = l.get('habitat')
        return 'neve' if h == 'serra' and _estacao(E) == 'inverno' else h if h in TL.CHAO else None
    return 'povoado' if l.get('tipo') in M.POVOADOS else None


def _estacao(E): import estado; return estado.estacao(E)
def _onde_da_luta(E, C):
    import estado
    for k in ('onde', 'ermo'):
        if isinstance(C.get(k), str) and C[k] in E['lugares']: return C[k]
    p = next((x['id'] for x in (C.get('A') or []) + (C.get('B') or []) if isinstance(x, dict) and x.get('id') in E['gente']), None) or estado.eu(E)
    return estado.onde(E, p) if p in E['gente'] else None


def fechado(S, casa=None):
    """a casa (ou o lugar) fechada a quem salta: a raiz e as quatro estacas. Com o mundo na mão (tem 'mundo'), `casa` é o lugar"""
    if 'mundo' in S and 'gente' in S:
        if casa is None or not G.vale(S): return False
        o = _oc(S); v = o.get(f'elementos/raiz/{casa}'); a = v.get('ate') if isinstance(v, dict) else v
        return bool(o.get(f'elementos/estaca/{casa}')) or bool(casa in S['lugares'] and _faz(S, casa, 'surda')) or isinstance(a, (int, float)) and not isinstance(a, bool) and a >= _dia(S)
    e = S.get('el') or {}
    if casa is None: return False
    return bool(e.get('estaca')) or any(abs(casa - x[0]) <= x[1] and x[2] >= S.get('r', 0) for x in e.get('raiz') or ())


def surdo(S, x, palavra=False):
    """nesta casa a magia dorme: a hora surda, o vazio e o silêncio de um foco (este só cala a palavra), o decreto do aço, a terra calada, o lugar que dorme os encantos"""
    if not S.get('var'): return False
    e = S.get('el') or {}
    if e.get('dorme') or S.get('terra') == 'calada': return True
    if any(abs(x - z[0]) <= z[1] and z[2] >= S.get('r', 0) and (palavra or not z[3]) for z in e.get('surda') or ()): return True
    r = _mod('reacoes'); d = getattr(r, 'decreto', None); return bool(d and d(S) == 'so_aco')


# ==================== A LUTA: O QUE HÁ À VOLTA ====================
def _el(S): return S.setdefault('el', {})
def _chuva(S): return 'chuva' in S['tempo']


def _ceus(S):
    """os céus que valem agora, na ordem que decide"""
    e = S.get('el') or {}
    if not e.get('aberto'): return []
    fixo = e.get('ceu') or (); t = S['tempo']; escuro = 'escuro' in t; out = []
    for k in TL.CEU:
        if k in ('chuva', 'vento', 'neblina'): ok = k in t
        elif k == 'sol': ok = 'sol' in fixo and not escuro and not any(x in t for x in ('chuva', 'neblina'))
        elif k == 'noite': ok = escuro
        elif k == 'lua': ok = 'lua' in fixo and escuro and not any(x in t for x in ('chuva', 'neblina'))
        else: ok = k in fixo
        if ok: out.append(k)
    return out


def _engolido(S):
    """as essências que o chão desta luta já engole por causa do que houve nela (o gás que queimou)"""
    return ('fogo',) if (S.get('el') or {}).get('gas') == 'foi' else ()


def _chao_faz(S, a, k, el):
    """(1, -1 ou 0; quem o diz) o chão com esta essência: o lugar que puxa vence o habitat, e o que engole"""
    e = S.get('el') or {}; c = TL.CHAO.get(e.get('chao')) or {}; lug = e.get('lugar') or (); v = (a.get('el_sot') or {}).get(k)
    import tabelas_essencias as TE
    if v and lug: return (1, 'o lugar') if v in lug else (-1, 'o lugar') if TE.OPOSTA.get(v) in lug else (0, '')
    if el in lug: return 1, 'o lugar'
    if any(el in (TL.PUXA.get(x) or {}).get('engole', ()) for x in lug): return -1, 'o lugar'
    if el in _engolido(S): return -1, c.get('nome', 'o chão')
    if el in c.get('puxa', ()): return 1, c['nome']
    if el in c.get('engole', ()): return -1, c['nome']
    return 0, ''


def _ceu_faz(S, el):
    for k in _ceus(S):
        if el in TL.CEU[k]['puxa']: return 1, k
        if el in TL.CEU[k]['engole']: return -1, k
    return 0, ''


def _tronco(S, e):
    """de que o tronco se veste (a placa, a malha, o couro, o pano), ou None: bicho não se veste, e peça quebrada não conta"""
    if e.get('bicho'): return None
    t = (e.get('partes') or {}).get('tronco'); L = _L()
    if not t: return 'pano'
    try: ok = L.inteiro(S, t['item'])
    except (KeyError, TypeError): ok = True
    return t.get('material') if ok and t.get('material') in TL.ROUPA else None if ok else 'pano'


def fator(S, a, e, k, el):
    """(o que ajuda, o que atrapalha, [o que dizer]) deste feitiço de `a` em `e`, só do que é daqui: o chão, o céu e a roupa. Pergunta: não muda nada"""
    A = B = 1.0; diz = []; ES = S.get('el') or {}
    if not el or not isinstance(k, str) or _base(k) in TL.SEM and not el: return A, B, diz
    v, q = _chao_faz(S, a, k, el)
    if v > 0: A *= TL.PUXA_FORTE if ES.get('forte') and el in (ES.get('lugar') or ()) else TL.PUXA_V; diz.append(('chao', el, q, 'puxa'))
    elif v < 0: B *= TL.ENGOLE_V; diz.append(('chao', el, q, 'engole'))
    v, q = _ceu_faz(S, el)
    if v > 0: A *= TL.PUXA_V; diz.append((q, el, TL.CEU[q]['nome'], 'puxa'))
    elif v < 0: B *= TL.ENGOLE_V; diz.append((q, el, TL.CEU[q]['nome'], 'engole'))
    m = _tronco(S, e) if e is not None else None
    if m and TL.ROUPA[m]['puxa'] == el: A *= TL.PUXA_V; diz.append(('roupa', el, f"{'a' if m in ('placa', 'malha') else 'o'} {m} de {e['nome']}", 'puxa'))
    if el == 'fogo' and e is not None and ES.get('chao') == 'oficina' and e.get('el_dono') and a['lado'] != e['lado'] and e.get('el_forja_r') != S['r'] and not ES.get('forja_fria'): B *= 0.5; diz.append(('forja', el, 'a forja', 'segura'))
    return A, B, diz


@G.em('luta.feitico', 10)
def _abre_conta(dano, S, a, e, k, el): S.setdefault('_cx', [1, 1])


@G.em('luta.feitico', 95)
def _conta(dano, S, a, e, k, el):
    """A CONTA, um dono só: dano × min(1,5; tudo o que ajuda) × max(0,5; tudo o que atrapalha). O que a combinação e a fera já puseram está em S['_cx'] e sai antes de entrar de novo"""
    A, B = S.pop('_cx', None) or (1, 1); ES = S.get('el') or {}
    if ES.get('_d'): return dano
    if B <= 0 or dano <= 0: return 0
    if surdo(S, e['x']) and grau(k): _uma(S, 'surdo', f"    o feitiço morre no ar antes de chegar a {e['nome']}"); return 0
    x, y, diz = fator(S, a, e, k, el)
    if x == y == 1 and A <= TL.TETO and B >= TL.PISO: return dano
    r = dano * min(TL.TETO, A * x) * max(TL.PISO, B * y) / (A * B)
    for q in diz: _conta_diz(S, a, e, q)
    return r


def _uma(S, k, txt):
    """uma frase, uma vez por luta"""
    e = _el(S); d = e.setdefault('dito', [])
    if k not in d: d.append(k); _L().diz(S, txt)


def _abre(S, k):
    """a luta mostrou a regra: a página se escreve no fim, seja de quem for o feitiço"""
    e = _el(S)
    if k and k not in e.setdefault('viu', []) and k not in (e.get('sabe') or ()): e['viu'].append(k)


def pagina_chao(el, chao): return f'ess/{el}@{chao}'


def _conta_diz(S, a, e, q):
    """a linha da conta: uma por essência e por causa em cada luta; na primeira vez da vida, com a regra"""
    onde, el, nome, v = q; ES = _el(S); ES['agiu'] = True
    if onde == 'forja':
        e['el_forja_r'] = S['r']; ES['guardou'] = True; _uma(S, 'forja', f"    a forja conhece {e['nome']}: metade do fogo não chega (uma vez por rodada; água na forja a cala)"); _abre(S, pagina_chao('fogo', 'oficina')); return
    n = str(TL.PUXA_V if v == 'puxa' else TL.ENGOLE_V).replace('.', ',')
    if onde == 'chao' and nome == 'o lugar' and ES.get('forte') and v == 'puxa': n = str(TL.PUXA_FORTE).replace('.', ',')
    _uma(S, f'{onde}/{el}/{v}', f"    {nome} {v} {TL.O_ESS.get(el, el)}: o dano vai a {n} do que seria")
    if onde == 'roupa': return
    if onde == 'chao': _abre(S, pagina_chao(el, ES['chao']) if nome != 'o lugar' else ES.get('lid') and f"lugar/{ES['lid']}@puxa")
    else: _abre(S, f'ess/{el}@{onde}')


# ==================== O QUE O CHÃO FAZ DEPOIS (o jeito de cada um) ====================
def _cena(S, a, e, d, txt, queima=False):
    """o que o cenário tira de um corpo: uma vez por rodada, e nunca mais de 20% do PV (8%, se é chefe)"""
    if e['estado'] != 'pe' or e.get('el_cena') == S['r']: return 0
    e['el_cena'] = S['r']; L = _L(); teto = TL.CENA_TETO_CHEFE if L._chefe(e) or e.get('ocupa', 1) >= 3 else TL.CENA_TETO
    import unica_luta
    ES = _el(S); ES['_d'] = True; ES['ferido'] = ES.get('ferido', 0) + 1
    try: return unica_luta._fere(S, a, e, max(1, min(int(d), int(e['pvmax'] * teto))), txt, queima)
    finally: ES.pop('_d', None)


def acende(S, casa, rod):
    """a casa arde até o fim da rodada r + rod − 1: quem entra ou acaba a rodada nela pega fogo (4% do PV por 2 rodadas)"""
    if not S.get('var') or _chuva(S) and rod > 1: rod = 1
    a = _el(S).setdefault('acesa', {}); k = str(int(casa)); a[k] = max(a.get(k, 0), S['r'] + rod - 1); _L().diz(S, f'    a casa {casa} arde')


def _queima(S, f):
    if f['estado'] != 'pe' or f.get('el_fogo') == S['r'] or _tem(f, 'ardente'): return
    f['el_fogo'] = S['r']; L = _L(); fr, n = TL.FILETE; L._filete(S, f, max(1, int(f['pvmax'] * fr)), n, 'fogo', soma=False); L.diz(S, f"    {f['nome']} está na casa que arde: {max(1, int(f['pvmax'] * fr))} por rodada, por {n} rodadas")
    r = _mod('reacoes'); t = getattr(r, 'toca', None) or getattr(_mod('estados_var'), 'toca', None)
    if t: t(S, f, f, 'fogo')


def _tem(e, t): return t in (e.get('tracos') or ())
def _apaga(S, x=None, raio=99):
    """a água chega: as casas que ardem até `raio` de x se apagam, e com elas o fogo no telhado e a conta da mata"""
    e = _el(S); a = e.get('acesa') or {}; foi = [k for k in a if a[k] >= S['r'] and (x is None or abs(int(k) - x) <= raio)]
    for k in foi: a.pop(k)
    if e.get('fogos'): e['fogos'] = 0; foi.append('mata')
    if (e.get('telhado') or [0])[0] and e['telhado'][1] != 'apagou': e['telhado'][1] = 'apagou'; foi.append('casa')
    if foi: _L().diz(S, '    a água apaga o que ardia')
    if e.get('chao') == 'oficina' and not e.get('forja_fria'): e['forja_fria'] = True; _uma(S, 'fria', '    a forja se apaga: já não conhece ninguém')


@G.em('luta.feiticou', 60)
def _feiticou(S, a, e, dano, k, el):
    ES = _el(S)
    if ES.get('_d') or not grau(k) and k != 'frasco-fogo': return
    _roupa(S, a, e, dano, k, el); ch = ES.get('chao'); g = grau(k); c = TL.CHAO.get(ch)
    marca = f"{a['nome']}|{k}|{S['r']}"
    if not c or ES.get('ja') == marca: return
    if ch == 'brejo' and el == 'fogo' and g >= c['grau'] and ES.get('gas', 'ha') == 'ha' and not _chuva(S):
        ES['gas'] = 'foi'; ES['ja'] = marca; ES['agiu'] = True; _abre(S, 'ess/fogo@brejo'); L = _L()
        L.diz(S, "  O GÁS DO BREJO PEGA: tudo o que está a 1 casa dali queima junto (40% do dano, uma vez; daí em diante, este chão engole o fogo)")
        for o in [o for o in L.de_pe(S) if o is not e and abs(o['x'] - e['x']) <= 1]: _cena(S, a, o, dano * c['parte'], 'o gás do brejo', True)
    elif ch == 'floresta' and el == 'fogo' and g >= c['grau'] and not _chuva(S):
        ES['ja'] = marca; ES['agiu'] = True; ES['fogos'] = ES.get('fogos', 0) + 1; _abre(S, 'ess/fogo@floresta'); acende(S, e['x'], c['rodadas'])
        _uma(S, f"mata{ES['fogos']}", '    a folhada pega: ' + ('outro fogo desses sem água, e a mata inteira vai arder' if ES['fogos'] < c['conta'] else 'a MATA pega, e vai arder depois da luta (água de feitiço ainda a salva)'))
    elif ch == 'povoado' and el == 'fogo' and g >= c['grau'] and not ES.get('telhado') and not _chuva(S):
        ES['ja'] = marca
        if _L().D.d(c['chance']) == 1: ES['agiu'] = True; ES['telhado'] = [S['r'], 'arde', a['nome']]; _abre(S, 'ess/fogo@povoado'); _L().diz(S, f"  O TELHADO PEGA: a casa mais perto arde. Sem chuva nem feitiço de água em {_dura_telhado(ES)} rodada{_s(_dura_telhado(ES))}, ela se perde, e o dono traz a conta")
    elif ch == 'neve' and el == 'fogo': ES['ja'] = marca; ES['agiu'] = True; _abre(S, 'ess/fogo@neve'); ES['gela'] = [e['x'], S['r'] + 1]; _uma(S, 'neve', '    a neve derrete na casa dele, e na rodada que vem ela gela: quem ficar, fica preso'); _molha(S, e['x'], a)
    else: _forte(S, a, e['x'], k, el, g, dano, marca)


def _dura_telhado(ES): return max(1, TL.CHAO['povoado']['rodadas'] - (ES.get('vizinhos') or 0))


def _molha(S, x, a):
    v = _mod('estados_var'); p = getattr(v, 'poe', None)
    for o in _L().de_pe(S):
        if o['x'] == x and p: p(S, o, 'encharcado', 1, a['nome'])


def _forte(S, a, x, k, el, g, dano, marca):
    """os jeitos que o feitiço que não fere também acorda: a pedra, o eco, o que está embaixo"""
    ES = _el(S); ch = ES.get('chao'); c = TL.CHAO.get(ch) or {}; L = _L()
    if ES.get('ja') == marca or el is None or x is None: return
    if ch == 'serra' and el in c['de'] and g >= c['grau']:
        ES['ja'] = marca; ES['agiu'] = True; _abre(S, f'ess/{el}@serra'); L.diz(S, f'  A PEDRA SOLTA VEM na casa {x}: quem já agiu nesta rodada não sai a tempo'); _peso(S, a, x, *c['peso'])
    elif ch == 'caverna' and el == 'som' and g >= c['grau']: ES['ja'] = marca; ES['agiu'] = True; _abre(S, 'ess/som@caverna'); ES['eco'] = [x, S['r'] + 1, int(dano * c['eco']), a['nome'], k]; _uma(S, 'eco', f'    a gruta guarda o som: ele volta na rodada que vem, na casa {x}, em quem estiver lá')
    elif ch == 'ruína' and el in c['de'] and g >= c['grau'] and not ES.get('morto') and not ES.get('quieta'):
        ES['morto'] = True; ES['ja'] = marca; ES['agiu'] = True; _abre(S, f'ess/{el}@ruína'); _levanta(S, a, c['morto'])


def _peso(S, a, x, mult, fr):
    """o que pesa e cai: quem já agiu na rodada apanha e vai ao chão; os outros saem da casa"""
    L = _L(); fila = S.get('fila') or []
    for o in [o for o in L.de_pe(S) if o['x'] == x]:
        if o['nome'] in fila and not L._nao_anda(S, o):
            nx = next((y for y in (x - L.frente(o), x + L.frente(o)) if L._livre(S, o, y, False) == 'sim'), None)
            if nx is not None: o['x'] = nx; L.diz(S, f"    {o['nome']} sai a tempo para a casa {nx}"); L._pisou(S, o, x, ''); continue
        _cena(S, a, o, o['pvmax'] * fr * mult, 'a pedra')
        if o['estado'] == 'pe' and not o['chao'] and not _tem(o, 'voa') and L._derruba(S, a, o): o['chao'] = True; L.diz(S, f"    {o['nome']} vai ao chão")


def _levanta(S, a, esp):
    """um morto daquele chão se ergue contra quem lançou"""
    L = _L(); import bichos; from pessoas import ficha
    try: f = ficha(bichos.bicho(esp, nome='o que estava embaixo'))
    except SystemExit: return
    f['el_veio'] = esp; lado = L.outro(a['lado']); x = a['x'] + L.frente(a); L._entra(S, f, lado, x); L.diz(S, f"  A TERRA DA RUÍNA SE ABRE: um morto se levanta na casa {x}, contra {a['nome']} (sal ou luz antes, na mesma luta, o teriam deixado quieto)")


def _roupa(S, a, e, dano, k, el):
    m = _tronco(S, e)
    if not m or e['estado'] != 'pe' and el != 'raio': return
    L = _L()
    if m == 'placa' and el == 'fogo': e['fol'] = max(0, e['fol'] - TL.ROUPA['placa']['cozinha']); _uma(S, 'cozinha', f"    a chapa de {e['nome']} cozinha: menos 1 de fôlego a cada fogo de feitiço")
    if m == 'pano' and el == 'fogo' and not e.get('el_ardeu') and not _molhado(S, e):
        e['el_ardeu'] = True; fr, n = TL.FILETE; L._filete(S, e, max(1, int(e['pvmax'] * fr)), n, 'fogo', soma=False); L.diz(S, f"    o pano de {e['nome']} pega: {max(1, int(e['pvmax'] * fr))} por rodada, por {n} rodadas")
    if m == 'placa' and el == 'raio' and k != 'trovoada' and not e.get('el_forro') and S.get('rx_foi') != [e['nome'], 'raio'] and a.get('el_salto') != [S['r'], a.get('turnos_n', 0)]:
        al = [o for o in L.de_pe(S) if o is not e and o is not a and abs(o['x'] - e['x']) <= 1 and _tronco(S, o) in ('placa', 'malha')]
        if al:
            a['el_salto'] = [S['r'], a.get('turnos_n', 0)]; o = min(al, key=lambda o: (abs(o['x'] - e['x']), o['lado'] == a['lado'], o['nome'])); _uma(S, 'salto', '    o raio corre pela chapa e procura outra (couro cru por dentro a cala)'); _cena(S, a, o, dano * 0.5, f"o raio salta da placa de {e['nome']}")


def _molhado(S, e): v = _mod('estados_var'); return v.esta(S, e, 'encharcado') if v else _chuva(S)


@G.em('luta.lancou', 60)
def _lancou(S, f, k, alvo):
    """a palavra saiu: o que o chão guarda dela, mesmo que ninguém tenha sangrado"""
    ES = _el(S); el = ess(k); g = grau(k); ch = ES.get('chao'); L = _L(); x = alvo['x'] if alvo else None
    if not el: return
    import magia
    if (magia.TM.FEITICOS.get(k) or {}).get('tipo') == 'campo': sustenta(S, k)
    if ch == 'caverna' and el == 'fogo':
        ES['fogos'] = ES.get('fogos', 0) + 1
        if ES['fogos'] >= TL.CHAO['caverna']['conta'] and not ES.get('abafa'): ES['abafa'] = True; ES['agiu'] = True; _abre(S, 'ess/fogo@caverna'); L.diz(S, '  FALTA O AR: a chama se deita. Todos perdem 1 de fôlego por rodada, até alguém chamar o vento')
    if el == 'vento' and ES.pop('abafa', None): ES['fogos'] = 0; L.diz(S, '    o vento devolve o ar à gruta')
    if el == 'vento' and ch == 'brejo' and ES.get('gas', 'ha') == 'ha' and g >= 2: ES['gas'] = 'levou'; _uma(S, 'levou', '    o vento leva o cheiro ruim do brejo')
    if el == 'água': _apaga(S, x, 2)
    if el in ('sal', 'luz') and ch == 'ruína' and not ES.get('morto') and not ES.get('quieta'): ES['quieta'] = True; _uma(S, 'quieta', '    o chão da ruína se aquieta')
    if ch == 'santuário' and T.FEITICOS.get(k, {}).get('de') == 'pacto' and g >= 2:
        import tabelas_magia_mundo as W
        if f.get('tradicao') == 'pacto' and g in W.DIVIDA_GRAU: f['divida'] = f.get('divida', 0) + W.DIVIDA_GRAU[g]
        ES['agiu'] = True; ES.setdefault('pacto', []).append(f['nome']) if f['nome'] not in (ES.get('pacto') or []) else None; _abre(S, f'ess/{el}@santuário'); _uma(S, f"pacto/{f['nome']}", f"    a casa ouve: a dívida de {f['nome']} sobe em dobro, e o sacerdote saberá")
    if x is not None and 'inverno' in _ceus(S) and el == 'água': ES['gelo'] = [x, S['r'] + 1]; _abre(S, 'ess/água@inverno'); _uma(S, 'gelo', f'    a água vira gelo na casa {x}: quem andar para lá na rodada que vem testa Agilidade contra {TL.GELO_CONTRA}, ou cai')
    if 'noite' in _ceus(S) and el in ('fogo', 'luz') or 'neblina' in _ceus(S) and alvo is not None and alvo is not f:
        f['el_visto'] = S['r'] + 1
        if any(L.arma_de(S, o).get('distancia') for o in L.inimigos(S, f)): _uma(S, 'visto', f"    a luz mostra {f['nome']}: até o fim da rodada que vem, o tiro o acha melhor"); _abre(S, f"ess/{el}@{'noite' if 'noite' in _ceus(S) and el in ('fogo', 'luz') else 'neblina'}")
    if x is not None and not T.FEITICOS.get(k, {}).get('dado'): _forte(S, f, x, k, el, g, 0, f"{f['nome']}|{k}|{S['r']}")
    if ES.get('lugar') and el in ES['lugar'] and g >= TL.BEBE_GRAU: ES.setdefault('bebe', []).append([f['nome'], el, g]); _uma(S, 'bebe', '    e o que sobrou do feitiço some no chão, como água em terra seca'); ES['agiu'] = True


def bebe(S, k):
    """o chão desta luta leva o que sobra deste feitiço (não deixa resto em ninguém)"""
    ES = S.get('el') or {}; return bool(ES.get('lugar')) and ess(k) in ES['lugar'] and grau(k) >= TL.BEBE_GRAU


# ---------- o que o feitiço que pega sem ferir também toca; e o que o céu e o lugar mudam nele ----------
def dura(S, k, sp):
    """a ficha do feitiço NESTE chão e NESTE céu: puxado, dura 1 a mais; engolido, 1 a menos (nunca abaixo de 1); e o alcance que a chuva e a neblina deixam. O campo não tem prazo: `sustenta`"""
    el = ess(k); n = alcance(S, k); m = {}
    if isinstance(sp.get('alc'), int) and sp['alc'] > n: m['alc'] = n
    if el and isinstance(sp.get('dur'), int) and 0 < sp['dur'] < 90 and sp.get('tipo') != 'campo':
        v, q = _chao_faz(S, {}, k, el); onde = 'chao' if v else ''
        if not v: v, onde = _ceu_faz(S, el); q = TL.CEU[onde]['nome'] if v else ''
        if v and max(1, sp['dur'] + v) != sp['dur']:
            m['dur'] = max(1, sp['dur'] + v); ES = _el(S); ES['agiu'] = True; _uma(S, f"{onde}/{el}/{'puxa' if v > 0 else 'engole'}", f"    {q} {'puxa' if v > 0 else 'engole'} {TL.O_ESS.get(el, el)}: o que ela põe dura 1 {'a mais' if v > 0 else 'a menos'}")
            _abre(S, f'ess/{el}@{onde}' if onde != 'chao' else pagina_chao(el, ES['chao']) if q != 'o lugar' else ES.get('lid') and f"lugar/{ES['lid']}@puxa")
    return dict(sp, **m) if m else sp


def sustenta(S, k):
    """o feitiço de campo não tem prazo: quem o sustenta paga 1 de Mana por rodada. Onde a essência dele é puxada, o chão o sustenta (nada); onde é engolida, 2"""
    import magia
    el = ess(k); v, q = _chao_faz(S, {}, k, el) if el else (0, ''); onde = 'chao' if v else ''
    if not v and el: v, onde = _ceu_faz(S, el); q = TL.CEU[onde]['nome'] if v else ''
    if not v: return magia.TM.SUSTENTA
    ES = _el(S); ES['agiu'] = True; _uma(S, f'sustenta/{el}', f"    {q} {'puxa' if v > 0 else 'engole'} {TL.O_ESS.get(el, el)}: " + ('o chão sustenta o feitiço, sem Mana por rodada' if v > 0 else 'sustentar o feitiço custa 2 de Mana por rodada'))
    _abre(S, f'ess/{el}@{onde}' if onde != 'chao' else pagina_chao(el, ES['chao']) if q != 'o lugar' else ES.get('lid') and f"lugar/{ES['lid']}@puxa")
    return 0 if v > 0 else magia.TM.SUSTENTA + 1


def alcance(S, k=None):
    """até quantas casas o feitiço chega neste céu"""
    if not S.get('var'): return 99
    n = 99; el = ess(k) if k else None
    for c in _ceus(S):
        a = TL.CEU[c].get('alcance')
        if a and (a[0] is None or a[0] == el): n = min(n, a[1])
    return n


def pegou(S, f, e, k, sp=None):
    """o feitiço pegou em `e` sem o ferir: a essência dele toca, como a do que fere (a reação e a quebra da fera), no nível do grau. Devolve a ficha dele, com o que o céu e o lugar mudam, ou None"""
    if not S.get('var'): return None
    el = ess(k); g = grau(k); sp0 = sp; ES = S.get('el') or {}
    if el and e['estado'] == 'pe':
        fr = _mod('feras')
        if fr and e.get('fera') and hasattr(fr, 'toca'): fr.toca(S, f, e, el, TL.NIVEL.get(g, 1))
        import magia; ja = (magia.TM.FEITICOS.get(k) or {}).get('elem') or getattr(_mod('tabelas_estados_var'), 'FEITICO_TOCA', {}).get(magia._b(k)); v = _mod('estados_var')
        if v and not ja: v.toca(S, f, e, el)      # o que já tem elemento, o luta.lancou toca
    if sp is None: return None
    q = sp.get('poe')
    if q == 'cego' and ('sol' in _ceus(S) and ES.get('sol') == e['lado'] or 'noite' in _ceus(S) and el in ('luz', 'fogo') and _tem(e, 'noturno')): sp = dict(sp, dur=sp['dur'] + 1); _uma(S, 'cego', f"    {'o sol está na cara dele' if 'sol' in _ceus(S) else 'quem vê no escuro sofre mais com a luz'}: 1 turno a mais"); _abre(S, f"ess/luz@{'sol' if 'sol' in _ceus(S) else 'noite'}")
    if q == 'mudo' and 'som' in (ES.get('lugar') or ()): sp = dict(sp, dur=max(1, sp['dur'] - 1))
    if sp.get('tipo') == 'empurra' and ES.get('chao') == 'rio': sp = dict(sp, casas=sp['casas'] + (1 if sp['casas'] > 0 else -1)); _uma(S, 'rio', '    a corrente ajuda: 1 casa a mais'); _abre(S, f"ess/{el or 'água'}@rio")
    return sp if sp is not sp0 else None


def desvia(S, f, e, k):
    """no descampado o raio forte vai em quem está mais alto, seja quem for o pedido"""
    ES = S.get('el') or {}
    if ES.get('chao') != 'campo' or not ES.get('aberto') or ess(k) != 'raio' or grau(k) < TL.CHAO['campo']['grau']: return e
    L = _L(); alto = lambda o: 2 if _tem(o, 'voa') else 1 if S['lugar'].get('alto') == o['lado'] else 0
    o = max([o for o in L.de_pe(S) if o is not f and L.dist(f, o) <= max(L.dist(f, e), 8)] or [e], key=lambda o: (alto(o), o is e, -L.dist(f, o), o['nome']))
    if alto(o) <= alto(e) or o is e: return e
    ES['agiu'] = True; _abre(S, 'ess/raio@campo'); L.diz(S, f"    no descampado o raio escolhe o mais alto: {o['nome']}"); return o


def outro(S, f, e, k):
    """a lua cheia: o feitiço de mente que não pegou procura o corpo mais perto do alvo, de qualquer lado"""
    ES = S.get('el') or {}
    if ess(k) != 'mente' or 'lua' not in _ceus(S) or ES.get('_lua'): return None
    L = _L(); al = [o for o in L.de_pe(S) if o is not e and o is not f and abs(o['x'] - e['x']) <= 4]
    if not al: return None
    o = min(al, key=lambda o: (abs(o['x'] - e['x']), o['nome'])); ES['agiu'] = True; _abre(S, 'ess/mente@lua'); L.diz(S, f"    a lua cheia não deixa a palavra morrer: ela procura {o['nome']}"); return o


def solta_outro(S, f, e, k, **kw):
    """(magia.resolve) a segunda vez, uma só; True se houve"""
    o = outro(S, f, e, k)
    if o is None: return False
    import magia
    ES = _el(S); ES['_lua'] = True; era = S.get('_vivo'); S['_vivo'] = era or 0.001
    try: magia.resolve(S, f, k, o['nome'], None, **kw)
    finally:
        ES.pop('_lua', None)
        if era is None: S.pop('_vivo', None)
        else: S['_vivo'] = era
    return True


# ---------- a rodada, o passo, o tiro ----------
@G.em('luta.vai_lancar', 5)
def _vai_lancar(S, f, k, alvo):
    if surdo(S, f['x'], True): return f"{f['nome']} abre a boca, e a palavra não sai: aqui a magia dorme"


@G.em('luta.fixo', 60)
def _fixo(S, f, qual, w, alvo):
    if qual == 'acerto' and w and w.get('distancia') and alvo is not None and alvo.get('el_visto', -1) >= S['r'] and any(x in S['tempo'] for x in ('escuro', 'neblina')): return TL.VISTO
    return 0


@G.em('luta.pisou', 60)
def _pisou(S, f, de):
    ES = S.get('el')
    if not ES: return False
    if (ES.get('acesa') or {}).get(str(f['x']), -1) >= S['r']: _queima(S, f)
    if 'espinho' in (ES.get('lugar') or ()) and S.get('anda') == f['nome'] and abs(f['x'] - de) > 1: L = _L(); q = max(1, int(f['pvmax'] * TL.PUXA['espinho']['espinho'])); f['pv'] = max(1, f['pv'] - q); L.diz(S, f"    {f['nome']} sai do salto com espinho na carne ({q})")
    g = ES.get('gelo')
    if g and g[1] == S['r'] and g[0] == f['x'] and not f['chao'] and not _tem(f, 'voa') and f.get('el_gelo') != S['r']:
        L = _L(); f['el_gelo'] = S['r']; r = L.D.d(20) + f.get('agil_b', 0)
        if r < TL.GELO_CONTRA: f['chao'] = True; L.diz(S, f"    {f['nome']} pisa no gelo ({L._n(r)} contra {TL.GELO_CONTRA}) e vai ao chão"); return True
        L.diz(S, f"    {f['nome']} pisa no gelo ({L._n(r)} contra {TL.GELO_CONTRA}) e se aguenta")
    return False


@G.em('luta.cura', 60)
def _cura(g, S, e, de, tipo, k):
    if tipo != 'magia' or g <= 0: return g
    if surdo(S, e['x']): _uma(S, 'surdo', '    a cura morre no ar'); return 0
    if 'sangue' in ((S.get('el') or {}).get('lugar') or ()):
        e['sangra'] = None; e['filetes'] = [x for x in e.get('filetes') or [] if x[2] == 'fogo']; _uma(S, 'sangue', '    neste chão a cura de feitiço estanca, e não fecha ferida'); return 0
    return g


def _rx_ajusta(S, f):
    """o couro seca devagar, o pano depressa; onde o som puxa ninguém fica calado tanto tempo; onde o vento puxa o peso não pega"""
    r = f.get('rx') or {}; vi = f.get('el_rx') or {}; novo = {}
    for k, q in list(r.items()):
        if not isinstance(q, list) or not q: continue
        if vi.get(k) != q[0]:
            m = _tronco(S, f); lug = (S.get('el') or {}).get('lugar') or (); tn = f.get('turnos_n', 0)
            if k == 'encharcado' and m == 'couro': q[0] += TL.ROUPA['couro']['molha']
            elif k == 'encharcado' and m == 'pano': q[0] = min(q[0], tn + TL.ROUPA['pano']['seca'])
            elif k == 'calado' and 'som' in lug: q[0] -= 1
            elif k == 'pesado' and 'vento' in lug: q[0] = tn - 1
        novo[k] = q[0]
    if novo or vi: f['el_rx'] = novo


@G.em('luta.fecha_rodada', 60)
def _fecha_rodada(S):
    ES = S.get('el')
    if ES is None: return
    L = _L(); r = S['r']; ch = ES.get('chao'); chuva = _chuva(S); vento = 'vento' in S['tempo'] and ES.get('aberto')
    for f in S['L']:
        if f.get('rx') or f.get('el_rx'): _rx_ajusta(S, f)
    a = ES.get('acesa') or {}
    for f in L.de_pe(S):
        if a.get(str(f['x']), -1) >= r: _queima(S, f)
    if a:
        dx = (-1 if ES.get('vento') == 'A' else 1) if vento and ES.get('vento') else 0
        a = {str(int(k) + dx): v for k, v in a.items() if v > r and not chuva}
        if dx and a: L.diz(S, f"  o vento leva o fogo para a casa {', '.join(sorted(a, key=int))}")
        ES['acesa'] = a
        if not a: ES.pop('acesa')
    if vento and ES.get('vento') and S.get('rx_nevoa'): S['rx_nevoa'][0] += -1 if ES['vento'] == 'A' else 1
    if ch == 'brejo' and ES.get('gas', 'ha') == 'ha':
        ES['brisa'] = ES.get('brisa', 0) + 1 if vento else 0
        if chuva or ES['brisa'] >= 2: ES['gas'] = 'levou'
    if ES.get('abafa'):
        for f in L.de_pe(S):
            if not _tem(f, 'sem vida'): f['fol'] = max(0, f['fol'] - 1)
    e = ES.get('eco')
    if e and r >= e[1]:
        ES.pop('eco'); al = [o for o in L.de_pe(S) if o['x'] == e[0]]; q = L.por_nome(S, e[3])
        L.diz(S, f"  O ECO VOLTA na casa {e[0]}" + ('' if al else ', e não há ninguém'))
        for o in al:
            if e[2] > 0 and q: _cena(S, q, o, e[2], 'o eco')
            else: L._moral(S, o, 'medo')
    g = ES.get('gela')
    if g and r >= g[1]:
        ES.pop('gela'); v = _mod('estados_var')
        for o in [o for o in L.de_pe(S) if o['x'] == g[0]]:
            if v: v.poe(S, o, 'preso', 1, 'gelo')
    c = ES.get('telhado')
    if c and c[1] == 'arde' and chuva: c[1] = 'apagou'; L.diz(S, '  a chuva apaga o telhado')
    if c and c[1] == 'arde' and r - c[0] + 1 >= _dura_telhado(ES): c[1] = 'perdida'; L.diz(S, '  a casa que ardia se perde: o dono vai trazer a conta')
    if ch == 'santuário' or ES.get('segura'):
        for f in S['L']:
            if f['estado'] == 'caido' and max(f['morte']) < 3: f['morte'][0] = 3; f['sangra'] = None; L.diz(S, f"  {f['nome']} não morre de sangrar neste chão")
    if (ES.get('gelo') or [0, 0])[1] <= r and ES.get('gelo'): ES.pop('gelo')


# ---------- o robô ----------
def _sabe_chao(S, f):
    """quem não é comandado só conta com o chão se é dali, se é mago de grau 2 ou mais, ou depois que o chão já agiu nesta luta"""
    return bool(f.get('el_daqui') or (S.get('el') or {}).get('agiu') or any(grau(k) >= 2 for k in f.get('feiticos') or ()))


def fila(S, f, e, lista):
    """(magia.escolhe) a ordem dos feitiços que ferem, para quem sabe ler o chão: o engolido vale um grau a menos, o puxado meio a mais; e nunca acende o gás com um dos seus por perto"""
    L = list(enumerate(lista)); ES = S.get('el')
    if not ES or not _sabe_chao(S, f): return L
    tem = set(f.get('feiticos') or ()); LU = _L(); val = {}
    perto = any(o['x'] and abs(o['x'] - e['x']) <= 1 for o in LU.de_pe(S, f['lado'])); gas = ES.get('chao') == 'brejo' and ES.get('gas', 'ha') == 'ha' and not _chuva(S)
    for i, k in L:
        if k not in tem: continue
        el = ess(k); A, B, _ = fator(S, f, e, k, el); q = A * B
        val[k] = grau(k) + (0.5 if q > 1.05 else -1.25 if q < 0.95 else 0) - (9 if gas and perto and el == 'fogo' and grau(k) >= 2 else 0)
    if all(v == grau(k) for k, v in val.items()): return L
    return sorted(L, key=lambda x: -val.get(x[1], 0))


# ---------- a luta que abre ----------
def arma(S, chao=None, lugar=(), aberto=True, ceu=(), vento=None, sol=None, forte=False, lid=None, **mais):
    """põe na luta o que há à volta: o que o mundo diz (_cenario), ou o que o Mestre e a prova quiserem"""
    e = _el(S); e.update({k: v for k, v in dict(chao=chao, lugar=list(lugar), aberto=bool(aberto), ceu=list(ceu), vento=vento, sol=sol, forte=forte, lid=lid, **mais).items() if v})
    for f in S['L']:
        vs = {}
        for k in f.get('feiticos') or ():
            el = ess(k); b = _base(k)
            if el == 'fogo' and 'água' in lugar and grau(k): vs[k] = -1
            if chao == 'rio' and b in ('enxurrada', 'aguaceiro'): vs[k] = vs.get(k, 0) + 1
        if vs: f['vs_mana'] = {k: (f.get('vs_mana') or {}).get(k, 0) + vs.get(k, 0) for k in list(f.get('vs_mana') or {}) + [k for k in vs if k not in (f.get('vs_mana') or {})]}
    return e


@G.em('luta.cenario', 20)
def _cenario(E, S, C):
    import estado, ceu as CE, fila as FI
    lid = _onde_da_luta(E, C)
    if lid is None: return
    tempo = S['tempo']; dentro = isinstance(C.get('masmorra'), str) or bool(C.get('teto')); chao = chao_de(E, lid, C, 'água' in tempo); aberto = not dentro and chao not in ('caverna', 'oficina', 'santuário') and CE.aberto(E, lid); l = E['lugares'][lid]
    bloco = E['relogio'].get('bloco', 2); fixo = [k for k, ok in (('sol', bloco in (2, 3)), ('inverno', _estacao(E) == 'inverno'), ('lua', FI.lua(E) == 'cheia')) if ok] if aberto else []
    x = '' if dentro else lid; onde = puxa(E, x) if x else ()
    if l.get('tipo') == 'estrada': onde = puxa(E, l.get('passa')) if l.get('passa') in E['lugares'] else ()
    vento = 'AB'[estado.sorte_fixa(E, f'elementos|vento|{lid}|{_dia(E)}').randrange(2)] if aberto else None
    daqui = [f for f in S['L'] if f['lado'] == 'B' and (f.get('bicho') or (E['gente'].get(f.get('id')) or {}).get('lugar') == lid)]
    sol = 'A' if daqui else 'AB'[estado.sorte_fixa(E, f'elementos|sol|{lid}|{_dia(E)}').randrange(2)]
    arma(S, chao, onde, aberto, fixo, vento, sol if 'sol' in fixo else None, bool(set(onde)) and lid in (_sm().get('FORTE') or ()), x or None)
    ES = _el(S)
    for f in daqui: f['el_daqui'] = True
    for f in S['L']:
        p = E['gente'].get(f.get('id'))
        if not p: continue
        m = p.get('marca') or {}
        if isinstance(m.get('el_sotaque'), dict): f['el_sot'] = dict(m['el_sotaque'])
        if (m.get('el_forro') or -1) >= _dia(E): f['el_forro'] = True
        if chao == 'oficina' and p.get('lugar') == lid and _obras(E, f['id']) >= TL.CHAO['oficina']['obras']: f['el_dono'] = True
    pag = [k for f in S['L'] if f.get('controla') and E['gente'].get(f.get('id')) for k in (((E['gente'][f['id']].get('marca') or {}).get('caderno')) or {}) if k.startswith('ess/') and '@' in k or k == f'lugar/{lid}@puxa']
    ES['sabe'] = sorted({k for k in pag if k.partition('@')[2] in (chao, 'puxa') + tuple(TL.CEU)})
    if chao == 'povoado':
        eu = estado.eu(E); import gente as GE; v = sum(1 for k, q in E['gente'].items() if q.get('lugar') == lid and q.get('estado') == 'vivo' and not q.get('jogador') and GE.opiniao(E, k, eu)[0] >= 3); ES['vizinhos'] = min(3, v)
    if _faz(E, lid, 'surda'): ES['dorme'] = True
    if _faz(E, lid, 'segura'): ES['segura'] = True
    if fechado(E, lid): ES['estaca'] = True


def _obras(E, pid): return sum(1 for it in E['itens']['itens'].values() if it.get('feito_por') == pid)


# ---------- a tela ----------
def _olho(f):
    a = f.get('atributos') or {}; return max(a.get('Percepção', 0), a.get('Sabedoria', 0)) >= TL.OLHO


def _nossas(S):
    """as essências que quem joga tem na mão nesta luta"""
    return list(dict.fromkeys(e for f in S['L'] if f.get('controla') and f['estado'] == 'pe' for k in f.get('feiticos') or () for e in (ess(k),) if e))


@G.em('luta.lugar', 60)
def _lugar(S):
    ES = S.get('el')
    if not ES: return []
    out = []; c = TL.CHAO.get(ES.get('chao')) or {}; mim = _nossas(S); sabe = set(ES.get('sabe') or ()) | set(ES.get('viu') or ()); a = [k for k, v in (ES.get('acesa') or {}).items() if v >= S['r']]
    if 'vento' in S['tempo'] and ES.get('vento') and (mim or a or S.get('rx_nevoa')): out.append('vento: para ' + ('nós' if ES['vento'] == 'A' else 'eles'))
    if a: out.append('arde a casa ' + ', '.join(sorted(a, key=int)))
    dela = c.get('de') if isinstance(c.get('de'), tuple) else (c.get('de'),); q = [e for e in mim if e in c.get('puxa', ()) or e in c.get('engole', ()) or e in dela or e in _engolido(S)]
    olha = any(_olho(f) for f in S['L'] if f.get('controla')); L = []; cego = []
    for e in q[:3]:
        if pagina_chao(e, ES.get('chao')) in sabe:
            v = 'puxado' if e in c.get('puxa', ()) else 'engolido' if e in c.get('engole', ()) or e in _engolido(S) else ''; j = c['jeito'] if e in dela and not (ES.get('gas', 'ha') != 'ha' and ES['chao'] == 'brejo') else ''; t = ', '.join(x for x in (v, j) if x)
            if t: L.append(f'{e}: {t}')
        elif olha: cego.append(e)
    if L: out.append(f"{c['nome']} ({'; '.join(L)})")
    if cego: out.append(f"{c['sinal']} ({', '.join(cego)} aqui: ?)")
    lg = ES.get('lugar') or []
    if lg and mim:
        if f"lugar/{ES.get('lid')}@puxa" in sabe: out.append(f"este lugar puxa {TL.O_ESS.get(lg[0], lg[0])}" if len(lg) == 1 else 'este chão está doente de magia')
        elif olha and lg[0] in TL.PUXA and len(lg) == 1: out.append(TL.PUXA[lg[0]]['sinal'])
    for k in _ceus(S):
        d = TL.CEU[k]; e = next((e for e in mim if e in d['puxa'] + d['engole']), None)
        if e and f'ess/{e}@{k}' in sabe: out.append(f"{d['nome']} {'puxa' if e in d['puxa'] else 'engole'} {TL.O_ESS.get(e, e)}")
    if ES.get('dorme'): out.append('a magia dorme aqui')
    return out


def texto_pagina(k):
    """o que a página diz: a regra inteira, e a resposta"""
    a, _, b = k.partition('@'); el = a.partition('/')[2]; d = TL.CHAO.get(b) or TL.CEU.get(b)
    if not d: return ''
    v = 'puxa' if el in d.get('puxa', ()) else 'engole' if el in d.get('engole', ()) else None; dela = d.get('de') if isinstance(d.get('de'), tuple) else (d.get('de'),); T_ = [f"{d['nome']} {v} {TL.O_ESS.get(el, el)}. Feitiço de {el} ali fere {'15% a mais' if v == 'puxa' else '30% a menos'}"] if v else []
    if not v or el in dela or b in TL.CEU: T_ += [(f"{d['jeito']}: " if d.get('jeito') else '') + d['regra']] + ([f"Como se responde: {d['resposta']}"] if d.get('resposta') else [])
    return '. '.join(_cap(x) for x in T_)


@G.em('luta.volta', 60)
def _volta(E, S, f, pid, ja):
    ES = S.get('el') or {}; p = E['gente'].get(pid) or {}; ef = []
    if not p.get('jogador'): return ef
    import caderno
    for k in ES.get('viu') or ():
        t = texto_pagina(k) if k.startswith('ess/') else _pagina_puxa(E, k[6:].partition('@')[0])
        if t and not any(x[0] == 'pessoa' and x[2] == f'marca.caderno.{k}' for x in list(ja) + ef): ef += caderno.aprende(E, pid, k, t)
    return ef


def _pagina_puxa(E, lid):
    if lid not in E['lugares']: return ''
    x = puxa(E, lid); d = TL.PUXA.get(x[0]) if len(x) == 1 else None
    if not d: return f"{E['lugares'][lid]['nome']}: o chão puxa {', '.join(TL.O_ESS.get(e, e) for e in x)}" if x else ''
    n = _novos().get(d['ensina']) or T.FEITICOS.get(d['ensina']) or {}
    return f"{E['lugares'][lid]['nome']} puxa {TL.O_ESS[x[0]]}: feitiço de {x[0]} ali fere 15% a mais, e o forte (grau 3 ou mais) não deixa nada no corpo de ninguém. O que estraga: {d['contra']}. Quem estudar ali, metade das horas à noite, aprende {n.get('nome', d['ensina'])} sem mestre (`magia_mundo.py estudar {d['ensina']} lugar`)"


def salga(E, pid, lid, sai, minimo=0):
    """(a categoria que sai, os efeitos, o que dizer) da poção e da pedra de feitiço terminadas num chão de sal: uma categoria abaixo. Quem faz descobre fazendo"""
    if not G.vale(E) or sai is None or sai <= minimo or puxa(E, lid) != ('sal',): return sai, [], ''
    import caderno
    return sai - 1, caderno.aprende(E, pid, f'lugar/{lid}@puxa', _pagina_puxa(E, lid)) if _p(E, pid).get('jogador') else [], f". O sal {__import__('estado').de(E, lid)} comeu uma categoria do que se fez"


# ==================== O LUGAR QUE BEBE, E ACORDA ====================
def _eu(E): import estado; return estado.eu(E)
def _p(E, pid): return E['gente'].get(pid) or {}
def _marca(E, pid, k, senao=None): return ((_p(E, pid).get('marca') or {}).get(k)) or senao
def _poe(k, v): return ['mundo', 'oculto', k, 'poe', v]
def _nome(E, lid): return E['lugares'][lid]['nome'] if lid in E['lugares'] else '?'
def _cap(t): return t[:1].upper() + t[1:]


def _ap(E, ef, texto, lid=None, quem=(), tipo='variedade'):
    import estado
    return estado.aplica(E, tipo, ef, onde=lid, quem=list(quem), texto=texto) if ef else None


def _natural(E, lid):
    """o que o lugar puxa por natureza (fora a nódoa)"""
    x = puxa(E, lid); return x if len(x) == 1 else ()      # a nódoa puxa quatro


def _recentes(L, dia, janela): return [d for d in L or () if 0 <= dia - d < janela]


def _fundo_ef(E, n, dele):
    """o que o chão leva, somado (o segredo diz de quanto em quanto conta)"""
    F = _sm().get('FUNDO')
    if not F or n <= 0: return []
    o = dict(_oc(E).get('elementos/fundo') or dict(n=0, dele=0, dias=[])); d = _dia(E); antes = o['n'] // F['cada']; o['n'] += n; o['dele'] += n if dele else 0; ef = []; dias = _recentes(o.get('dias'), d, 364)
    if o['n'] // F['cada'] > antes:
        nu = _mod('nucleos')
        if nu and len(dias) < F['ano']: ef = nu.desperta_ef(E, ('' if o['dele'] else 'mundo/') + f"resto/{o['n'] // F['cada']}", F['vale']); dias.append(d)
        o['dele'] = 0
    return ef + [_poe('elementos/fundo', dict(o, dias=dias))]


def marca(E, lid, ess, grau=3, dia=None, quem=None, n=1):
    """os efeitos de magia forte largada neste chão. No lugar que puxa a essência, ela alimenta: na terceira vez em 28 dias ele acorda. Nos outros, o que se larga soma por família, e três abrem uma nódoa por 28 dias.
    n: quantos restos. Uma chamada por lugar em cada evento (ela lê o livro como está)"""
    if not G.vale(E) or lid not in E['lugares'] or grau < TL.BEBE_GRAU: return []
    dia = _dia(E) if dia is None else dia; eu = _eu(E); dele = bool(quem) and quem == eu; L = _livro(E, lid); K = f'elementos/{lid}'
    if ess in _natural(E, lid):
        if acordado(E, lid): return _fundo_ef(E, n, dele)
        dias = _recentes(L.get('n'), dia, TL.JANELA) + [dia]; meus = _recentes(L.get('dele'), dia, TL.JANELA) + ([dia] if dele else [])
        if len(dias) < TL.VEZES: return [_poe(K, dict(L, n=dias, dele=meus))] + _fundo_ef(E, n, dele)
        return _acorda_ef(E, lid, dia, bool(meus), dict(L, n=[], dele=[], acordado=dia)) + _fundo_ef(E, n, dele)
    f = __import__('tabelas_essencias').DA_FAMILIA.get(ess); fam = dict(L.get('fam') or {}); v = list(fam.get(f) or (0, dia, None)); quer = getattr(_mod('tabelas_elementos_var'), 'RESTO', {}).get('nodoa', 3)
    if not f: return []
    if v[2] is not None and dia - v[2] >= TL.NODOA_DIAS or v[2] is None and dia - v[1] >= TL.JANELA: v = [0, dia, None]
    v[0] += n
    if v[2] is None and v[0] >= quer: v[2] = dia
    fam[f] = v; return [_poe(K, dict(L, fam=fam))] + _fundo_ef(E, n, dele)


def _acordes(E, dia):
    """os lugares que acordaram no último ano: [(de quem, o que contou)]"""
    return [(k.startswith('mundo/'), v) for k, v in (_oc(E).get('despertar/feitos') or {}).items() if k.replace('mundo/', '', 1).startswith('acordar/') and isinstance(v, (int, float)) and dia - int(k.rpartition('/')[2]) < 364]


def _acorda_ef(E, lid, dia, dele, livro):
    """o lugar acorda por 7 dias: a notícia do que se vê, o que ele faz, e a conta de quem só o Mestre sabe"""
    import noticias, regiao
    S = _sm(); nu = _mod('nucleos'); ano = sum(v for _, v in _acordes(E, dia))
    q = min((S.get('MAIS_NO_CONTADOR') or {}).get(lid, 1), S.get('ACORDA_ANO', 4) - ano); faz = (S.get('FAZ') or {}).get(lid) or {}; l = E['lugares'][lid]; ef = []
    if nu and q > 0: ef += nu.desperta_ef(E, ('' if dele else 'mundo/') + f'acordar/{lid}/{dia}', q)
    if faz.get('fecha'):
        vias = [e for e, _ in regiao.estradas(E, lid) if not E['lugares'][e].get('fechada')]; livro = dict(livro, fecha=vias)
        ef += [['lugar', e, 'fechada', 'poe', dict(por=S.get('FECHA_DIZ') or 'o mato', dia=dia)] for e in vias]
    if faz.get('brota') and l.get('coleta_teto'): ef.append(['lugar', lid, 'coleta', 'poe', {b: max(v, (l.get('coleta') or {}).get(b, 0)) for b, v in l['coleta_teto'].items()}])
    if faz.get('boca') and l.get('coleta_teto'):
        import estado, tabelas_mundo as M_
        cabe = [b for b, t in l['coleta_teto'].items() if (l.get('coleta') or {}).get(b, 0) < t]      # o que o lugar ainda guarda: o cheio não recebe mais
        if cabe and estado.sorte_fixa(E, f'elementos|boca|{lid}|{dia}').random() < .5: b = max(cabe, key=lambda b: M_.le_materia(b)[1] or 0); ef.append(['lugar', lid, 'coleta', 'poe', dict(l.get('coleta') or {}, **{b: (l.get('coleta') or {}).get(b, 0) + 1})])
        else: livro = dict(livro, solto=True)
    return [_poe(f'elementos/{lid}', livro)] + ef + noticias.nova(E, lid, (S.get('SINAL_ACORDA') or {}).get(lid) or f"{l['nome']} não está como sempre foi, e quem mora perto repara", peso=2, tags=('magia',))


def _dorme(E, lid, L, d):
    """os dias do lugar acordado: o que tem prazo, e o fim"""
    import noticias, regiao, estado
    a = L['acordado']; faz = (_sm().get('FAZ') or {}).get(lid) or {}; ef = []; n = dict(L)
    if L.get('fecha') and d - a >= (faz.get('fecha') or 3): ef += [['lugar', e, 'fechada', 'poe', None] for e in L['fecha'] if ((E['lugares'].get(e) or {}).get('fechada') or {}).get('por') == _sm().get('FECHA_DIZ')]; n.pop('fecha')
    if d - a == 3 and (faz.get('bicho') or L.get('solto')):
        v = next((x for x in E['lugares'][lid].get('vizinhos') or () if regiao.povoado(E, x)), None)
        if v:
            q = min(20, int((E['lugares'][v]['estoque'].get('comida') or 0) * .1) - int((E['lugares'][v].get('do_morto') or {}).get('comida') or 0)); q = max(0, q)
            ef += ([['estoque', v, 'comida', 'soma', -q]] if q else []) + noticias.nova(E, v, f"{(_sm().get('BICHO_DIZ') or {}).get(faz.get('bicho') or 'solto', 'desceu bicho')} {estado.em(E, v)} de noite, com fome" + (f': levaram {q} de comida' if q else ''), peso=2, tags=('fera',), ja=ef)
    if d - a >= TL.ACORDA_DIAS: n['acordado'] = None; n.pop('solto', None)
    return ef + ([_poe(f'elementos/{lid}', n)] if n != L else [])


def cala(E, lid):
    """fora da luta: o porquê de nenhum feitiço sair aqui hoje, ou None"""
    return 'a palavra não pega: aqui, por estes dias, a magia dorme. A Mana fica' if G.vale(E) and lid in E['lugares'] and _faz(E, lid, 'surda') else None


def fora_ef(E, pid, f):
    """(magia_cena._custo) o que o feitiço forte lançado fora da luta deixa no chão, e o que é da outra parte"""
    if not G.vale(E): return []
    import estado
    lid = estado.onde(E, pid); el = ess(f); g = grau(f); ef = _dele('fora_ef', E, pid, f, senao=[]) or []
    return ef + (marca(E, lid, el, g, quem=pid, n=getattr(_mod('tabelas_elementos_var'), 'RESTO', {}).get('grau', {}).get(g, 1)) if el and g >= TL.BEBE_GRAU and lid in E['lugares'] and el in _natural(E, lid) else [])


# ---------- estudar no lugar ----------
def ensina(E, lid, f, pid=None):
    """o lugar (este, ou o ermo ao lado) que ensina o feitiço f, ou None. A quem joga, só o lugar que ele já sabe que puxa: a recusa não conta qual é"""
    return next((x for x in [lid] + list((E['lugares'].get(lid) or {}).get('vizinhos') or ()) if x in E['lugares'] and (x == lid or E['lugares'][x].get('tipo') == 'ermo') and (not _p(E, pid).get('jogador') or _sabe(E, pid, _k_puxa(x))) and any((TL.PUXA.get(e) or {}).get('ensina') == f for e in _natural(E, x))), None)


def estudo_lugar(quer): return math.ceil(quer * TL.ESTUDO_LUGAR)
def _noite(E): return E['relogio']['bloco'] in M.ESCUROS
def _noites(E, pid, f): return int((_marca(E, pid, 'el_noite', {}) or {}).get(f, 0))


def so_de_noite(E, pid, f, ja, quer):
    """o lugar ensina metade à noite: o porquê de parar agora, ou None"""
    n = _noites(E, pid, f); metade = quer // 2
    return None if _noite(E) or ja - n < quer - metade else f'o que falta o lugar só ensina no escuro: {metade - n} bloco{_s(metade - n)} de noite (os blocos {" e ".join(str(b) for b in sorted(M.ESCUROS))} do dia)'


def noite_ef(E, pid, f): return [['pessoa', pid, 'marca.el_noite', 'poe', dict(_marca(E, pid, 'el_noite', {}) or {}, **{f: _noites(E, pid, f) + 1})]] if _noite(E) else []


def sotaque_ef(E, pid, f):
    x = ensina(E, _p(E, pid)['lugar'], f); el = next((e for e in _natural(E, x) if (TL.PUXA.get(e) or {}).get('ensina') == f), None) if x else None
    n = dict(_marca(E, pid, 'el_noite', {}) or {}); n.pop(f, None); import caderno
    return ([['pessoa', pid, 'marca.el_sotaque', 'poe', dict(_marca(E, pid, 'el_sotaque', {}) or {}, **{f: el})]] if el else []) + [['pessoa', pid, 'marca.el_noite', 'poe', n or None]] + (caderno.aprende(E, pid, f'lugar/{x}@puxa', _pagina_puxa(E, x)) if x else [])


# ---------- depois da luta ----------
@G.em('luta.depois', 60)
def _depois(E, S):
    """o que o chão guarda da luta: o livro do lugar, a mata que pega, o telhado, a casa que ouviu, a forja que segurou o fogo"""
    ES = S.get('el') or {}
    if not ES or S.get('el_fim') or not G.vale(E): return []
    S['el_fim'] = True; import estado, noticias
    lid = ES.get('lid'); eu = _eu(E); L = []; dono = {f['nome']: f.get('id') for f in S['L']}; lado = {f['nome']: f['lado'] for f in S['L']}
    if lid not in E['lugares']: lid = next((estado.onde(E, f['id']) for f in S['L'] if f.get('id') in E['gente']), None)
    if lid not in E['lugares']: return []
    if ES.get('bebe') and ES.get('lid') == lid:
        nm, el, g = max(ES['bebe'], key=lambda x: (x[2], dono.get(x[0]) == eu)); quem = eu if any(dono.get(x[0]) == eu for x in ES['bebe']) else dono.get(nm); n = getattr(_mod('tabelas_elementos_var'), 'RESTO', {}).get('grau', {}); era = len(_recentes(_livro(E, lid).get('n'), _dia(E), TL.JANELA))
        _ap(E, marca(E, lid, el, g, quem=quem, n=sum(n.get(x[2], 1) for x in ES['bebe'])), '(segredo do Mestre) o chão bebeu', lid, [q for q in (quem,) if q])
        if acordado(E, lid): L.append(f"{_cap(_nome(E, lid))} estremece, e não é tremor de terra: alguma coisa ali acordou.")
        elif era == TL.VEZES - 2: L.append(f"O chão {estado.de(E, lid)} demorou a ficar quieto. Mais uma vez destas, tão cedo, e ele responde.")
        if quem == eu and era >= 1: L += _vizinho(E, lid)
    c = TL.CHAO.get(ES.get('chao')) or {}; l = E['lugares'][lid]; e_ = E['lugares'].get(l.get('passa')) if l.get('tipo') == 'estrada' else l; er = l.get('passa') if l.get('tipo') == 'estrada' else lid
    if ES.get('chao') == 'floresta' and ES.get('fogos', 0) >= TL.CHAO['floresta']['conta'] and (e_ or {}).get('tipo') == 'ermo':
        co = {b: (0 if M.le_materia(b)[0] in ('madeira', 'erva') else v) for b, v in (e_.get('coleta') or {}).items()}
        bi = {b: max(1, int(v / 2)) if v >= 1 else v for b, v in (e_.get('bichos') or {}).items()}
        _ap(E, [['lugar', er, 'coleta', 'poe', co]] + ([['lugar', er, 'bichos', 'poe', bi]] if bi else []) + noticias.nova(E, er, f"queimou {e_['nome']}: não há madeira nem erva que se tire, e a caça fugiu", peso=2, tags=('fogo',)), f"a mata pega fogo depois da luta: {e_['nome']} queima", er); L.append(f"A mata pegou de vez: {_nome(E, er)} queima atrás de vocês. Madeira e erva, a zero.")
    t = ES.get('telhado')
    if t and t[1] == 'arde' and S['r'] - t[0] + 1 >= _dura_telhado(ES): t[1] = 'perdida'
    if t and t[1] == 'perdida': L += _telhado(E, lid, dono.get(t[2]), lado.get(t[2]) == 'A', t[2])
    elif t and t[1] == 'arde': L.append('A casa que pegava fogo foi apagada a balde, com todo mundo olhando.')
    if ES.get('pacto'):
        sa = [k for k, p in E['gente'].items() if p.get('papel') == 'sacerdote' and p.get('lugar') == lid and p.get('estado') == 'vivo']; import gente
        ef = [x for k in sa for nm in ES['pacto'] if dono.get(nm) in E['gente'] for x in gente.lembra(E, k, dono[nm], 'chamou o pacto dentro da casa', -2)]
        if _ap(E, ef, 'a casa ouviu, e contou ao sacerdote', lid): L.append('O sacerdote soube, antes que alguém lhe dissesse, quem chamou o pacto ali dentro.')
    if ES.get('guardou'):
        ob = [i for i, o in (E['itens'].get('obras') or {}).items() if o.get('lugar') == lid and _p(E, o.get('quem')).get('jogador') and not o.get('el_fogo')]
        if _ap(E, [['obra', i, 'el_fogo', 'poe', 1] for i in ob], 'a forja guardou metade do fogo', lid): L.append('A forja não devolveu o fogo que segurou: a obra aberta ali ficou com fome dele.')
    return L


def _vizinho(E, lid):
    """quem mora ao lado não quer mago ali: na segunda vez em 28 dias alguém vem perguntar"""
    import estado, gente
    v = noticias_origem(E, lid); eu = _eu(E); q = [k for k, p in E['gente'].items() if p.get('lugar') == v and p.get('estado') == 'vivo' and not p.get('jogador') and p.get('papel') in ('ancião', 'lavrador', 'caçador', 'senhor', 'guarda', 'sacerdote', 'taverneiro')]
    if not q or v is None: return []
    k = estado.sorte_fixa(E, f'elementos|vizinho|{lid}|{_dia(E)}').choice(sorted(q)); _ap(E, gente.lembra(E, k, eu, f'anda largando magia forte {estado.em(E, lid)}', -1), 'quem mora ao lado repara', lid, [k])
    return [f"{_p(E, k)['nome']}, {estado.de(E, v)}, viu a luz de longe, e veio perguntar o que se fez ali."]


def noticias_origem(E, lid): import noticias; return noticias.origem(E, lid)


def _telhado(E, lid, quem, nosso, nome):
    """a casa queimou: o dono traz a conta a quem lançou (ou a quem comandava quem lançou)"""
    import estado, noticias, gente
    v = TL.CHAO['povoado']['conserto']; q = sorted(k for k, p in E['gente'].items() if p.get('lugar') == lid and p.get('estado') == 'vivo' and not p.get('jogador') and p.get('papel') not in ('criança', None) and k != quem and k not in (_p(E, _eu(E)).get('lacos') or {}))
    k = estado.sorte_fixa(E, f'elementos|telhado|{lid}|{_dia(E)}').choice(q) if q else None; dele = f"a casa {'de ' + _p(E, k)['nome'] if k else 'de alguém'}"; ef = noticias.nova(E, lid, f'queimou {dele} no meio de uma luta', peso=2, tags=('fogo',))
    if nosso and k: ef += [_poe('elementos/casa', list(_oc(E).get('elementos/casa') or []) + [dict(de=k, valor=v, dia=_dia(E), lid=lid)])] + gente.lembra(E, k, _eu(E), 'queimou a minha casa numa luta', -3)
    elif k and quem in E['gente']: ef += gente.lembra(E, k, quem, 'queimou a minha casa numa luta', -3)
    _ap(E, ef, f'{dele} queima na luta', lid, [x for x in (k,) if x])
    return [f"Queimou {dele}. " + (f"{_p(E, k)['nome']} traz a conta: {v} de prata (`elementos.py paga`)." if nosso and k else 'A conta é de quem lançou.')]


@G.em('obra.pesos', 62)
def _pesos(pesos, E, o, it):
    if not (o or {}).get('el_fogo'): return None
    mv = _mod('marcas_var')
    return {k: min(5.0, v * 2) if mv and mv.essencia_do_efeito(k) == 'fogo' else v for k, v in pesos.items()}


# ==================== A PORTA É UMA BALANÇA ====================
def marca_de(E, lid): v = _oc(E).get(f'elementos/porta/{lid}'); return v if isinstance(v, dict) else None
def marcas(E, pid):
    """os lugares onde esta pessoa tem marca, a da torre primeiro"""
    t = _marca(E, pid, 'porta_da_torre'); L = [t] if t in E['lugares'] else []
    return L + sorted(k.rpartition('/')[2] for k, v in _oc(E).items() if k.startswith('elementos/porta/') and isinstance(v, dict) and v.get('dono') == pid and k.rpartition('/')[2] in E['lugares'] and k.rpartition('/')[2] not in L)


def _cabe_marcas(E, pid): return TL.MARCAS_BASE + (_p(E, pid).get('maestria') or {}).get('arcano', 0)
def _carga(E, pid): return {b: q for b, q in (_p(E, pid).get('carga') or {}).items() if q > 0}
def _pesa_carga(c): return sum((TL.LASTRO_CARGA if b == 'pedra de lastro' else 1) * q for b, q in c.items())
def peso(E, vao): return sum(TL.PESO['pessoa'] + _pesa_carga(_carga(E, q)) for q in vao)


def balanca(E, de, para, peso):
    """a conta da porta de um lugar a outro: dict(pq o porquê de não abrir, ou None; efs os efeitos do que se troca; diz o que fica; falta o peso que ninguém pagou). Só pergunta: quem chama aplica"""
    if not G.vale(E) or de not in E['lugares'] or para not in E['lugares']: return dict(pq='não há porta para lá', efs=[], diz='', falta=0)
    for x in (de, para):
        if fechado(E, x): return dict(pq=f"a porta não abre: o chão {'daqui' if x == de else 'de lá'} está preso, e ninguém salta {'dali' if x == para else 'dele'}", efs=[], diz='', falta=0)
    import estado
    m = marca_de(E, para) or {}; tem = int(m.get('lastro') or 0); n = min(tem, math.ceil(peso / TL.LASTRO)); falta = max(0, peso - n * TL.LASTRO); efs = []; veio = []
    if n: efs += [_poe(f'elementos/porta/{para}', dict(m, lastro=tem - n)), ['estoque', de, 'pedra de lastro', 'soma', n]]; veio.append(f'{n} pedra{_s(n)} de lastro')
    l = E['lugares'][para]; dm = l.get('do_morto') or {}; ha = {b: int(q - (dm.get(b) or 0)) for b, q in (l.get('estoque') or {}).items() if b not in ('prata', 'pedra de lastro') and isinstance(q, (int, float)) and q - (dm.get(b) or 0) >= 1}
    for b in sorted(ha, key=lambda b: (b != 'comida', -ha[b], b)):
        if falta <= 0: break
        q = min(ha[b], int(falta)); efs += [['estoque', para, b, 'soma', -q], ['estoque', de, b, 'soma', q]]; falta -= q; veio.append(f'{q} de {estado.nome_bem(b)}')
    return dict(pq=None, efs=efs, falta=int(falta), lastro=n, diz=(f"No lugar de quem saiu fica o peso certo: {', '.join(veio)}" if veio else 'No lugar de quem saiu não fica nada que se veja') + (f'; e do que falta, {int(falta)} de peso, ninguém sabe dizer: ?' if falta > 0 else '') + '.')


def _semana_carga(E, pid):
    c = _marca(E, pid, 'el_carga'); return int(c.get('n') or 0) if isinstance(c, dict) and _dia(E) - c.get('dia', -99) < 7 else 0


def _atravessa(E, pid, vao, para, custo, texto, ganha=''):
    """a porta abre: a balança, a carga da semana, a lei da terra. Devolve as linhas"""
    import estado
    de = _p(E, pid)['lugar']; cg = sum(sum(_carga(E, q).values()) for q in vao); m = marca_de(E, para) or {}; p_ = peso(E, vao); b = balanca(E, de, para, p_)
    if b['pq']: sys.exit(b['pq'] + '. Nada mudou.')
    if cg and not m.get('lastro'): sys.exit(f"a carga só passa com lastro pousado na marca de lá ({_nome(E, para)} não tem): venda, dê ou guarde antes, ou leve lastro. Nada mudou.")
    ja = _semana_carga(E, pid)
    if cg and ja + cg > TL.CARGA_SEMANA: sys.exit(f"pela porta passam {TL.CARGA_SEMANA} unidades de carga por semana ({ja} já passaram): vocês levam {cg}. Nada mudou.")
    prim = not _oc(E).get('elementos/aberta'); volta = _volta_balanca(E, de, para, b); ef = custo + [['pessoa', q, 'lugar', 'poe', para] for q in vao] + b['efs'] + [_poe('elementos/aberta', int(_oc(E).get('elementos/aberta') or 0) + 1)]
    if cg: ef.append(['pessoa', pid, 'marca.el_carga', 'poe', dict(dia=_marca(E, pid, 'el_carga')['dia'] if ja else _dia(E), n=ja + cg)])
    if volta: ef += volta[0]
    elif not prim: ef += _na_balanca(E, de, para, b, vao)
    import caderno; ef += caderno.aprende(E, pid, 'comb/porta', f"A porta é uma balança: o que passa pede o mesmo peso do outro lado. Pessoa pesa {TL.PESO['pessoa']}, carga 1 por unidade. A pedra de lastro pousada na marca (`elementos.py porta lastro N`) pesa {TL.LASTRO}, e com ela a carga passa, até {TL.CARGA_SEMANA} unidades por semana; sem ela, a porta leva o que achar lá, comida primeiro") if _p(E, pid).get('jogador') else []
    viu = [k for k, x in E['gente'].items() if x.get('lugar') == de and x.get('estado') == 'vivo' and k not in vao][:3]
    _ap(E, ef, texto, de, vao, 'viagem'); L = [b['diz']] + ([volta[1]] if volta else [])
    rl = _mod('reinos_leis')
    if rl: L += rl.crime(E, pid, 'salto', viu=viu, lid=de) or []
    return L


def porta_torre(E, pid, p, f, op):
    """(magia_cena._porta) a porta da torre no mundo com a etapa: para=LUGAR escolhe a marca; a balança cobra o peso"""
    import magia_cena as MC, magia_mundo as MM, estado
    lid = p['lugar']; tem = marcas(E, pid); para = op.get('para') or _marca(E, pid, 'porta_da_torre') or (tem[0] if tem else None)
    if not tem: sys.exit('não há marca: primeiro `lancar porta-da-torre alvo=marcar`, no lugar aonde se quer voltar (ou `elementos.py porta risca`, lá)')
    if para not in tem: sys.exit(f"você não tem marca em \"{E['lugares'][para]['nome'] if para in E['lugares'] else para}\": as suas ficam em {', '.join(f'{_nome(E, x)} ({x})' for x in tem)}. Nada mudou.")
    if para == lid: sys.exit('a porta abre para cá mesmo: você já está na marca')
    vao = list(dict.fromkeys([pid] + [c for c in (op.get('com') or '').split(',') if c])); N = MC.N[f]
    if len(vao) > N['levas']: sys.exit(f"pela porta passam {N['levas']}, contando quem a abre")
    for c in vao[1:]: MM._junto(E, pid, c)
    cena = MC._semana(E, p, f, 'porta'); nm = MC.estado_e([_p(E, c)['nome'] for c in vao])
    L = _atravessa(E, pid, vao, para, MC._custo(E, p, pid, f) + [['pessoa', pid, 'marca.magia_semana', 'poe', cena]], f"{p['nome']} abre uma porta {estado.de(E, lid)} para {_nome(E, para)}")
    return MC._fim(E, pid, f, f"A porta abre no ar, e do outro lado está {_nome(E, para)}: {nm} {'passa' if len(vao) == 1 else 'passam'}, sem estrada e sem encontro. A porta fecha: outra, só daqui a 7 dias. " + '\n'.join(L))


def _na_balanca(E, de, para, b, vao):
    """(tabelas_segredo.ELEMENTOS['BALANCA'])"""
    import estado, alma
    B = _sm().get('BALANCA')
    if not B or b['lastro'] or b['falta'] + sum(-x[4] for x in b['efs'] if x[0] == 'estoque' and x[1] == para) < B['peso']: return []
    L = list(_oc(E).get('balanca') or []); d = _dia(E)
    if any(d - x['dia'] < B['cada'] for x in L) or estado.sorte(E, f'elementos|porta|{para}').randrange(B['em']): return []
    eu = _eu(E); casa = {eu} | set(_p(E, eu).get('lacos') or {}) | set(vao) | {k for k, x in E['gente'].items() if _p(E, eu).get('casa') and x.get('casa') == _p(E, eu).get('casa')}
    import regiao
    via = next((e for e, _ in regiao.estradas(E, para)), None); q = sorted(k for k, x in E['gente'].items() if x.get('lugar') == para and x.get('estado') == 'vivo' and not x.get('jogador') and k not in casa and not alma.crianca(x) and not estado.fora(E, k) and not (set(x.get('marca') or {}) & {'viagem', 'contrato', 'soldo', 'porta', 'some', 'cativo'}))
    if not q or not via: return []
    k = estado.sorte_fixa(E, f'elementos|gente|{para}|{d}').choice(q)
    return [_poe('balanca', L + [dict(pid=k, dia=d, porta_de=de, lid=para)]), ['pessoa', k, 'marca.some', 'poe', dict(onde=via, ate=None)]]


def _volta_balanca(E, de, para, b):
    """(tabelas_segredo.ELEMENTOS['BALANCA']): (efeitos, o que se vê), ou None"""
    B = _sm().get('BALANCA') or {}; L = list(_oc(E).get('balanca') or [])
    x = next((x for x in L if x.get('lid') == de and x.get('porta_de') == para and _dia(E) - x['dia'] <= B.get('volta', 91) and _p(E, x['pid']).get('estado') == 'vivo'), None)
    if not x or b.get('lastro', 0) * TL.LASTRO < TL.PESO['pessoa']: return None
    return [_poe('balanca', [y for y in L if y is not x]), ['pessoa', x['pid'], 'marca.some', 'poe', None]], (_sm().get('BALANCA_DIZ') or '{n}').format(n=_p(E, x['pid'])['nome'])


def _porteiro(E): v = _oc(E).get('elementos/porteiro'); return v if isinstance(v, dict) and v.get('lid') in E['lugares'] else None


def c_porta(E, pid, a, op):
    import estado, ato, caderno
    q = a[0] if a else None
    if q is None: return _porta_ver(E, pid)
    if q not in ('risca', 'apaga', 'lastro', 'faz', 'tira', 'chama'): sys.exit(f'não entendi "{q}": `elementos.py porta` [risca | apaga | lastro N | tira N | faz N | chama LUGAR peso=N]. Nada mudou.')
    p = estado.presente(E, pid, 'mexer na marca aqui'); lid = p['lugar']; m = marca_de(E, lid); K = f'elementos/porta/{lid}'; x = a[1] if len(a) > 1 else None
    if q == 'risca':
        if m: sys.exit(f"já há uma marca aqui, {'sua' if m.get('dono') == pid else 'de outra mão'}. Nada mudou.")
        tem = marcas(E, pid)
        if lid not in tem and len(tem) >= _cabe_marcas(E, pid): sys.exit(f"você guarda na cabeça {_cabe_marcas(E, pid)} marcas (2, e mais a mão do arcano), e já tem {len(tem)}: apague uma antes. Nada mudou.")
        n, pq = ato.passa(E, pid, 1, 'variedade', texto=f"{p['nome']} risca uma marca no chão {estado.de(E, lid)}", mais=lambda i: [_poe(K, dict(dono=pid, lastro=0, dia=_dia(E)))])
        return f"A marca fica {estado.em(E, lid)}, à vista de quem passar: sai com água e escova. Quem abre porta (a da torre, ou um porteiro) pode abri-la para cá. O que passar vai pedir o mesmo peso daqui." if n else f'Nada feito: {pq}'
    if q == 'apaga':
        if not m: sys.exit('não há marca aqui para apagar. Nada mudou.')
        n, pq = ato.passa(E, pid, 1, 'variedade', texto=f"{p['nome']} apaga a marca {estado.de(E, lid)}", mais=lambda i: [_poe(K, None)] + ([['pessoa', pid, 'carga.pedra de lastro', 'soma', int(m['lastro'])]] if m.get('lastro') else []))
        return 'A marca sai com água e escova' + (f", e o lastro que havia nela ({m['lastro']}) fica com você" if m.get('lastro') else '') + '.' if n else f'Nada feito: {pq}'
    if q == 'chama': return _chama(E, pid, p, x, op)
    n = estado.numero_dito(x if x is not None else '', f'`porta {q} N`: quantas pedras', 1, 99); tem = int(_carga(E, pid).get('pedra de lastro', 0))
    if q == 'lastro':
        if not m: sys.exit('não há marca aqui: `elementos.py porta risca` primeiro. Nada mudou.')
        if n > tem: sys.exit(f"você leva {tem} pedra{_s(tem)} de lastro (fazem-se numa oficina: `elementos.py porta faz N`). Nada mudou.")
        if (m.get('lastro') or 0) + n > TL.LASTRO_ATE: sys.exit(f"cabem {TL.LASTRO_ATE} numa marca, e há {m.get('lastro') or 0}. Nada mudou.")
        _ap(E, [['pessoa', pid, 'carga.pedra de lastro', 'soma', -n], _poe(K, dict(m, lastro=(m.get('lastro') or 0) + n))], f"{p['nome']} pousa lastro na marca", lid, [pid]); t = (m.get('lastro') or 0) + n
        return f"{n} pousada{_s(n)}: a marca {estado.de(E, lid)} segura {t * TL.LASTRO} de peso (uma pessoa pesa {TL.PESO['pessoa']}). Quem passar por aqui e quiser levar o lastro, leva."
    if q == 'tira':
        if not m or not m.get('lastro'): sys.exit('não há lastro pousado aqui. Nada mudou.')
        n = min(n, int(m['lastro'])); _ap(E, [['pessoa', pid, 'carga.pedra de lastro', 'soma', n], _poe(K, dict(m, lastro=m['lastro'] - n))], f"{p['nome']} tira o lastro da marca", lid, [pid]); return f"Você leva {n} pedra{_s(n)}. A marca fica com {m['lastro'] - n}."
    l = E['lugares'][lid]; mat = [b for b in TL.LASTRO_MATERIAS if estado.bem_conhecido(b)]; ha = {b: int(_carga(E, pid).get(b, 0)) for b in mat}; quer = n * TL.LASTRO_DE
    if l.get('oficina') is None and not l.get('bancas'): sys.exit(f"pedra de lastro faz-se numa oficina, e não há {estado.em(E, lid)}. Nada mudou.")
    if n > 4: sys.exit('fazem-se até 4 por bloco. Nada mudou.')
    if sum(ha.values()) < quer: sys.exit(f"cada pedra leva {TL.LASTRO_DE} de {' ou de '.join(estado.nome_bem(b) for b in mat)}: {n} pede{'m' if n > 1 else ''} {quer}, e você leva {sum(ha.values())}. Nada mudou.")
    ef = []; r = quer
    for b in mat:
        g = min(ha[b], r); r -= g; ef += [['pessoa', pid, f'carga.{b}', 'soma', -g]] if g else []
    k, pq = ato.passa(E, pid, 1, 'variedade', texto=f"{p['nome']} faz {n} pedra{_s(n)} de lastro", mais=lambda i: ef + [['pessoa', pid, 'carga.pedra de lastro', 'soma', n]])
    return f"{n} pedra{_s(n)} de lastro, com o peso batido na face. Cada uma pesa {TL.LASTRO} na marca, e {TL.LASTRO_CARGA} nas suas costas." if k else f'Nada feito: {pq}'


def _porta_ver(E, pid):
    import caderno
    L = []; sabe = caderno.sabe(_p(E, pid), 'comb/porta'); lid = _p(E, pid).get('lugar')
    for x in marcas(E, pid): m = marca_de(E, x) or {}; n = int(m.get('lastro') or 0); L.append(f"  {_nome(E, x)} ({x}): " + (f"{n} pedra{_s(n)} de lastro, {n * TL.LASTRO} de peso" if n else 'sem lastro' + (', leva o contrapeso do que achar lá' if sabe else ', e o que isso custa: ?')))
    m = marca_de(E, lid)
    if m and m.get('dono') != pid: L.append(f"  aqui há uma marca de outra mão ({int(m.get('lastro') or 0)} de lastro)")
    P_ = _porteiro(E); t = [f"As suas marcas ({len(marcas(E, pid))} de {_cabe_marcas(E, pid)}):"] + L if L else ['Você não tem marca de porta em lugar nenhum.']
    if P_: t.append(f"O porteiro abre em {_nome(E, P_['lid'])}: {TL.PORTEIRO_PRATA} de prata por pessoa, a quem souber dizer o peso.")
    return '\n'.join(t + ['Aqui: `elementos.py porta risca` (1 bloco), `apaga`, `lastro N`, `tira N`, `faz N` (numa oficina)' + ('; `porta chama LUGAR peso=N` (com o porteiro).' if P_ else '.')])


def _chama(E, pid, p, para, op):
    import estado, magia_mundo as MM
    lid = p['lugar']; P_ = _porteiro(E); tem = marcas(E, pid)
    if not P_ or P_['lid'] != lid: sys.exit('não há porteiro aqui que abra para você. Nada mudou.')
    if para not in E['lugares'] or para not in tem: sys.exit(f"diga para que marca sua: {', '.join(f'{_nome(E, x)} ({x})' for x in tem) or 'você não tem nenhuma (`elementos.py porta risca`, lá)'}. Nada mudou.")
    if para == lid: sys.exit('a marca é aqui mesmo. Nada mudou.')
    vao = list(dict.fromkeys([pid] + [c for c in (op.get('com') or '').split(',') if c]))
    if len(vao) > 3: sys.exit('o porteiro passa três de cada vez. Nada mudou.')
    for c in vao[1:]: MM._junto(E, pid, c)
    if 'peso' not in op: sys.exit(f"o porteiro não toca na porta antes de ouvir o peso: `elementos.py porta chama {para} peso=N`. Nada mudou.")
    certo = peso(E, vao); n = estado.numero_dito(op['peso'], 'o peso', 0)
    if n != certo: sys.exit(f"O porteiro põe {'você' if len(vao) == 1 else 'vocês'} na pedra, lê, e fecha o livro: não é esse o peso. \"Quem não sabe quanto pesa não sabe o que falta depois.\" Nada mudou.")
    pr = TL.PORTEIRO_PRATA * len(vao)
    if p['moedas'] < pr: sys.exit(f"são {pr} de prata ({TL.PORTEIRO_PRATA} por pessoa), e você tem {p['moedas']}. Nada mudou.")
    L = _atravessa(E, pid, vao, para, [['pessoa', pid, 'moedas', 'soma', -pr], ['estoque', lid, 'prata', 'soma', pr]], f"o porteiro abre {estado.de(E, lid)} para {_nome(E, para)}")
    return f"O porteiro abre, e do outro lado está {_nome(E, para)} (pagou {pr} de prata). " + '\n'.join(L)


# ==================== COMO SE DESCOBRE ====================
def _olha(E, pid): a = _p(E, pid).get('atributos') or {}; return max(a.get('Percepção', 0), a.get('Sabedoria', 0)) >= TL.OLHO
def _sabe(E, pid, k): import caderno; return caderno.sabe(_p(E, pid), k)
def _k_puxa(lid): return f'lugar/{lid}@puxa'


def _sinal(E, pid, lid):
    """o que se nota ao chegar num lugar que puxa: uma vez por lugar, a quem tem olho, e mais nada"""
    x = _natural(E, lid)
    if not x or not _p(E, pid).get('jogador') or not _olha(E, pid) or _sabe(E, pid, _k_puxa(lid)) or x[0] not in TL.PUXA: return []
    ja = list(_marca(E, pid, 'el_sinais') or [])
    if lid in ja: return []
    _ap(E, [['pessoa', pid, 'marca.el_sinais', 'poe', ja + [lid]]], f"{_p(E, pid)['nome']} repara em alguma coisa", lid, [pid])
    return [f"Uma coisa a notar: {TL.PUXA[x[0]]['sinal']}. O que é: ? (`elementos.py prova {lid}`: 1 bloco, e um pouco de magia)"]


@G.em('ermo.entra', 60)
def _entra(E, pid, lid): return _sinal(E, pid, lid) + _desperto(E, lid)
@G.em('viagem.chega', 60)
def _chega(E, pid): lid = _p(E, pid)['lugar']; return _sinal(E, pid, lid) + _desperto(E, lid)


def _desperto(E, lid):
    if not acordado(E, lid): return []
    return [_cap((_sm().get('SINAL_ACORDA') or {}).get(lid) or 'este lugar não está como sempre foi') + '.']


@G.em('viagem.encontro', 60)
def _encontro(enc, E, pid, v):
    """o lugar que esconde a vila: bando nenhum a acha enquanto dura"""
    if (enc or {}).get('tipo') not in ('bando', 'bandidos', 'tropa', 'cobrador'): return None
    for lid, f in (_sm().get('FAZ') or {}).items():
        if f.get('some') in ((E['lugares'].get(v.get('estrada')) or {}).get('ponta') or ()) and acordado(E, lid): return False
    return None


@G.em('fala.conta', 60)
def _fala_conta(E, pid, ouvinte, degrau, jeito):
    """a conta do telhado que não se paga pesa na boca do dono, além da memória"""
    if not ouvinte or not _p(E, pid).get('jogador'): return []
    return [(-2, 'a casa que você queimou, e não pagou')] if any(x.get('de') == ouvinte for x in _oc(E).get('elementos/casa') or ()) else []


def _aqui_ou_ao_lado(E, pid, x):
    import estado
    lid = estado.onde(E, pid)
    if x in (None, 'aqui', lid): return lid
    if x in E['lugares'] and E['lugares'][x].get('tipo') == 'ermo' and x in (E['lugares'].get(_p(E, pid)['lugar']) or {}).get('vizinhos', []) and lid == _p(E, pid)['lugar']: return x
    sys.exit(f'"{x}" não fica ao alcance da mão: prova-se aqui, ou num ermo ao lado ({", ".join(v for v in (E["lugares"].get(_p(E, pid)["lugar"]) or {}).get("vizinhos") or () if (E["lugares"].get(v) or {}).get("tipo") == "ermo") or "não há nenhum"}). Nada mudou.')


def c_prova(E, pid, a, op):
    """soltar um pouco de magia num chão e olhar: puxa, engole, ou nada"""
    import estado, ato, caderno, magia_mundo as MM
    estado.sem_luta(E); p = _p(E, pid); x = _aqui_ou_ao_lado(E, pid, a[0] if a else None); com = op.get('com'); sabe = [f for f in p.get('feiticos') or () if ess(f)]; pedras = [b for b, q in _carga(E, pid).items() if M.le_materia(b)[0] in M.PEDRAS]
    if (nao := cala(E, x)): sys.exit(_cap(nao) + '.')
    if com:
        k = next((f for f in sabe if com == f or com.replace(' ', '-') == f or com == MM._nf(f)), None); bem = next((b for b in pedras if com in (b, M.le_materia(b)[0])), None) if not k else None
        if not k and not bem: sys.exit(f'"{com}" não é feitiço que você saiba, nem pedra de feitiço que leve, com essência que o chão sinta. Nada mudou.')
    else: k = next(iter(sorted(sabe, key=lambda f: (grau(f), f))), None); bem = None
    if not com and not k and pedras: sys.exit(f"você não sabe feitiço que o chão sinta: prova-se com uma pedra de feitiço, que se gasta. Diga qual: `elementos.py prova {x} com=\"{pedras[0]}\"`. Nada mudou.")
    if not k and not bem: sys.exit('prova-se um chão com um feitiço que se sabe, ou com uma pedra de feitiço, e você não tem nenhum dos dois. Quem vive daquele chão conta o que sabe: `elementos.py pergunta PESSOA`. Nada mudou.')
    f = k or M.PEDRAS[M.le_materia(bem)[0]]; el = ess(f)
    if not el: sys.exit(f'{_cap(MM._nf(f))} é feitiço de pão: chão nenhum o sente. Diga outro: com=FEITIÇO. Nada mudou.')
    if k and estado.mana(p) < 1: sys.exit('a prova custa 1 de Mana, e você está sem nenhuma. Nada mudou.')
    n, pq = ato.passa(E, pid, 1, 'variedade', texto=f"{p['nome']} solta um pouco de magia {estado.em(E, x)}, e olha", mais=lambda i: [['pessoa', pid, 'mana', 'soma', -1]] if k else [['pessoa', pid, f'carga.{bem}', 'soma', -1]])
    if not n: return f'Nada feito: {pq}'
    v, q, pg = _prova(E, x, el); txt = f"{_cap(TL.O_ESS.get(el, el))}, {estado.em(E, x)}: {'PUXA. O fio de magia engrossa na mão' if v > 0 else 'ENGOLE. O fio de magia some antes de sair' if v < 0 else 'nada. O chão não liga'}."
    if v and pg and not caderno.sabe(_p(E, pid), pg): _ap(E, caderno.aprende(E, pid, pg, _pagina_puxa(E, x) if pg.startswith('lugar/') else texto_pagina(pg)), f"{p['nome']} descobre o que este chão faz", x, [pid]); txt += '\nNo caderno: ' + caderno_texto(E, pid, pg)
    elif not v and (y := _natural(E, x)) and not _sabe(E, pid, _k_puxa(x)) and _olha(E, pid): txt += ' Mas liga a outra coisa, e não é a esta: ?'
    return txt + (f"\nMana: {MM.diz_mana(_p(E, pid))}." if k else '')


def caderno_texto(E, pid, pg): return (((_p(E, pid).get('marca') or {}).get('caderno') or {}).get(pg) or {}).get('t') or '?'


def _prova(E, lid, el):
    """(1, -1 ou 0; quem o diz; a página) o chão deste lugar com esta essência, fora da luta"""
    x = puxa(E, lid)
    if el in x: return 1, 'o lugar', _k_puxa(lid)
    if any(el in (TL.PUXA.get(y) or {}).get('engole', ()) for y in x): return -1, 'o lugar', _k_puxa(lid)
    ch = chao_de(E, lid); c = TL.CHAO.get(ch) or {}
    return (1, c['nome'], pagina_chao(el, ch)) if el in c.get('puxa', ()) else (-1, c['nome'], pagina_chao(el, ch)) if el in c.get('engole', ()) else (0, '', None)


def c_pergunta(E, pid, a, op):
    """quem vive do chão sabe dele: de graça a quem lhe quer bem, por prata aos outros; e quem mora ao lado do lugar que puxa conta dele a amigo"""
    import estado, caderno, gente, regiao
    if not a: sys.exit('perguntar a quem? `elementos.py pergunta PESSOA`. Nada mudou.')
    estado.sem_luta(E); q = a[0]; x = E['gente'].get(q) or sys.exit(estado.falta_pessoa(q)); p = _p(E, pid)
    if q == pid: sys.exit('a pergunta é a outra pessoa. Nada mudou.')
    if x.get('estado') != 'vivo' or estado.onde(E, q) != estado.onde(E, pid): sys.exit(f"{x['nome']} não está aqui para responder. Nada mudou.")
    op_ = gente.opiniao(E, q, pid)[0]; perto = op_ >= TL.CONTA_OPINIAO or q in (p.get('lacos') or {}) or gente.afeto(E, q, pid)[0] >= 20
    novas = [k for k in ('ess/' + s for s in TL.CONTA.get(x.get('papel'), ())) if not _sabe(E, pid, k) and texto_pagina(k)]
    viz = [v for v in [x.get('lugar')] + list((E['lugares'].get(x.get('lugar')) or {}).get('vizinhos') or ()) if v in E['lugares'] and _natural(E, v) and not _sabe(E, pid, _k_puxa(v))]
    if perto and viz and x.get('papel') not in ('criança', None): k = _k_puxa(viz[0]); t = _pagina_puxa(E, viz[0]); preco = 0
    elif novas: k = novas[0]; t = texto_pagina(k); preco = 0 if perto else TL.CONTA_PRATA
    else: return f"{x['nome']} pensa, e não tem mais nada para contar de chão nem de céu" + ('.' if perto or not viz else ' a quem mal conhece.')
    if p['moedas'] < preco: sys.exit(f"{x['nome']} conta por {preco} de prata (de graça, só a quem lhe quer bem), e você tem {p['moedas']}. Nada mudou.")
    if preco and 'vai' not in a: return f"{x['nome']} sabe alguma coisa do chão ou do céu, e conta por {preco} de prata. Para pagar e ouvir: `elementos.py pergunta {q} vai`"
    _ap(E, caderno.aprende(E, pid, k, t) + ([['pessoa', pid, 'moedas', 'soma', -preco], ['pessoa', q, 'moedas', 'soma', preco]] if preco else []), f"{x['nome']} conta o que sabe do chão a {p['nome']}", estado.onde(E, pid), [pid, q])
    return f"{x['nome']} conta" + (f' (por {preco} de prata)' if preco else '') + f': {t}.'


def _peito(it): return it.get('uso') == 'veste' and 'tronco' in (it.get('cobre') or ())


def c_forra(E, pid, a, op):
    """couro cru por dentro da placa: o raio não salta dela"""
    import estado, ato
    p = estado.presente(E, pid, 'forrar a armadura aqui'); its = [it for it in E['itens']['itens'].values() if it.get('dono') == pid and _peito(it)]; it = E['itens']['itens'].get(a[0]) if a else next(iter(its), None)
    if a and (not it or it.get('dono') != pid): sys.exit(f'"{a[0]}" não é peça sua. Nada mudou.')
    if not it or it.get('material') != 'placa' or not _peito(it): sys.exit('o forro é do peito de placa em uso, e ' + (f"{it['nome']} não é um" if it else 'você não veste nenhum') + '. Nada mudou.')
    if (_marca(E, pid, 'el_forro') or -1) >= _dia(E) + TL.FORRO_DIAS: sys.exit(f"{it['nome']} foi forrada hoje. Nada mudou.")
    b = next((f'couro:{c}' for c in range(M.MATERIA_ATE + 1) if _carga(E, pid).get(f'couro:{c}')), None)
    if not b: sys.exit('o forro pede 1 de couro na carga. Nada mudou.')
    n, pq = ato.passa(E, pid, 1, 'variedade', texto=f"{p['nome']} forra {it['nome']} de couro cru", mais=lambda i: [['pessoa', pid, f'carga.{b}', 'soma', -1], ['pessoa', pid, 'marca.el_forro', 'poe', _dia(E) + TL.FORRO_DIAS]])
    return f"{it['nome']} fica forrada de couro cru até o Dia {_marca(E, pid, 'el_forro')}: o raio que a acertar não salta dela para ninguém." if n else f'Nada feito: {pq}'


def c_paga(E, pid, a, op):
    import estado, gente
    L = [x for x in _oc(E).get('elementos/casa') or () if _p(E, x.get('de')).get('estado') == 'vivo']; p = _p(E, pid)
    if not L: sys.exit('ninguém lhe traz conta de casa queimada. Nada mudou.')
    x = next((y for y in L if _p(E, y['de'])['lugar'] == p['lugar']), None)
    if not x: sys.exit(f"{_p(E, L[0]['de'])['nome']} espera {L[0]['valor']} de prata {estado.em(E, _p(E, L[0]['de'])['lugar'])}: paga-se em mão, lá. Nada mudou.")
    if p['moedas'] < x['valor']: sys.exit(f"o conserto da casa são {x['valor']} de prata, e você tem {p['moedas']}. Nada mudou.")
    estado.presente(E, pid, 'pagar a casa'); _ap(E, [['pessoa', pid, 'moedas', 'soma', -x['valor']], ['pessoa', x['de'], 'moedas', 'soma', x['valor']], _poe('elementos/casa', [y for y in L if y is not x] or None)] + gente.lembra(E, x['de'], pid, 'pagou a minha casa sem eu pedir duas vezes', 3), f"{p['nome']} paga a casa de {_p(E, x['de'])['nome']}", p['lugar'], [pid, x['de']])
    return f"{_p(E, x['de'])['nome']} conta as {x['valor']} moedas duas vezes, e aperta a sua mão."


def _roseira(E, pid):
    """os lugares de onde este fecho se abre com fogo: [(lugar que fechou, estradas)] que tocam onde a pessoa está"""
    lid = _p(E, pid).get('lugar'); return [(x, L['fecha']) for x in (_sm().get('FAZ') or {}) for L in (_livro(E, x),) if L.get('fecha') and (x == lid or any(lid in (E['lugares'].get(e) or {}).get('ponta', ()) for e in L['fecha']))]


def c_abre(E, pid, a, op):
    """fogo de feitiço abre a estrada que o mato fechou"""
    import estado, ato, noticias
    p = estado.presente(E, pid, 'abrir a estrada aqui'); R_ = _roseira(E, pid)
    if not R_: sys.exit('não há mato fechando a estrada daqui. Nada mudou.')
    k = next((f for f in sorted(p.get('feiticos') or (), key=grau) if ess(f) == 'fogo'), None); toc = (p.get('carga') or {}).get('tocha', 0) >= 2
    if not k and not toc: sys.exit('ferro não a corta tão depressa quanto ela cresce. Só o fogo a abre: um feitiço de fogo, ou 2 tochas. Nada mudou.')
    if k and estado.mana(p) < 3: k = None if toc else sys.exit('abrir a estrada a fogo custa 3 de Mana. Nada mudou.')
    x, es = R_[0]; n, pq = ato.passa(E, pid, 1, 'variedade', texto=f"{p['nome']} abre a estrada a fogo", mais=lambda i: ([['pessoa', pid, 'mana', 'soma', -3]] if k else [['pessoa', pid, 'carga.tocha', 'soma', -2]]) + [['lugar', e, 'fechada', 'poe', None] for e in es if (E['lugares'].get(e) or {}).get('fechada')] + [_poe(f'elementos/{x}', {a_: v for a_, v in _livro(E, x).items() if a_ != 'fecha'})])
    if not n: return f'Nada feito: {pq}'
    _ap(E, noticias.nova(E, x, f"{p['nome']} abriu a fogo a estrada {estado.de(E, x)}", quem=pid), 'a estrada abre', x, [pid]); return 'O fogo corre pelo mato fechado, e do outro lado há estrada. O que ardeu não floresce por um ano.'


def ver(E, pid):
    """o que se sabe do chão, do céu e do que se carrega, e o que se pode fazer agora"""
    import estado, caderno
    p = _p(E, pid); lid = estado.onde(E, pid); L = [f"{_nome(E, lid)}:"] if lid in E['lugares'] else []; ch = chao_de(E, lid); c = TL.CHAO.get(ch) or {}; mim = list(dict.fromkeys(e for f in p.get('feiticos') or () for e in (ess(f),) if e)); pg = sorted(k for k in ((p.get('marca') or {}).get('caderno') or {}) if k.startswith('ess/') and k.partition('@')[2] == ch)
    for k in pg: L.append('  ' + caderno_texto(E, pid, k))
    if c and not pg: L.append(f"  {_cap(c['sinal'])}. O que este chão faz com a magia: ?" if _olha(E, pid) else '  O que este chão faz com a magia: ?')
    if _natural(E, lid): L.append('  ' + (caderno_texto(E, pid, _k_puxa(lid)) if _sabe(E, pid, _k_puxa(lid)) else (_cap(TL.PUXA[_natural(E, lid)[0]]['sinal']) + '. O que é: ?') if _olha(E, pid) and _natural(E, lid)[0] in TL.PUXA else 'Há aqui qualquer coisa fora do lugar.'))
    L += ['  ' + x for x in _desperto(E, lid)] + _meu(E)
    F = [f'provar este chão (`prova`: 1 bloco, e {"1 de Mana" if mim else "uma pedra de feitiço, `com=PEDRA`"})' if mim or any(M.le_materia(b)[0] in M.PEDRAS for b in _carga(E, pid)) else None]
    quem = [k for k, x in E['gente'].items() if k != pid and x.get('estado') == 'vivo' and x.get('papel') in TL.CONTA and x.get('lugar') == lid and any(not _sabe(E, pid, 'ess/' + s) for s in TL.CONTA[x['papel']])][:3]
    F.append('perguntar a ' + ', '.join(f"{_p(E, k)['nome']} (`pergunta {k}`)" for k in quem) if quem else None); F.append('abrir a fogo a estrada (`abre`: 1 bloco, e 3 de Mana ou 2 tochas)' if _roseira(E, pid) else None); F.append(f"pagar a casa (`paga`: {_oc(E)['elementos/casa'][0]['valor']} de prata)" if _oc(E).get('elementos/casa') else None)
    if any(it.get('dono') == pid and _peito(it) and it.get('material') == 'placa' for it in E['itens']['itens'].values()) and (_marca(E, pid, 'el_forro') or -1) < _dia(E): F.append('forrar a placa (`forra`: 1 bloco, e 1 de couro)' if any(b.startswith('couro:') for b in _carga(E, pid)) else None)
    F.append('as marcas de porta (`porta`)')
    return '\n'.join(L + ['Dá para: ' + ' · '.join(x for x in F if x) + '.'] + (_dele('ver', E, pid, senao=[]) or []))


# ==================== O DIA A DIA ====================
def _lugares_que_puxam(E): return [x for x in (_sm().get('ONDE_PUXA') or {}) if x in E['lugares']]


def virada(E):
    if not G.vale(E): return
    import estado, fila, noticias
    d = _dia(E); S7 = _lugares_que_puxam(E)
    for k, L in [(k[10:], v) for k, v in _oc(E).items() if k.startswith('elementos/') and isinstance(v, dict) and (v.get('acordado') is not None or v.get('fam')) and k[10:] in E['lugares']]:
        if L.get('acordado') is not None: _ap(E, _dorme(E, k, L, d), '(segredo do Mestre) o lugar desperto anda', k); L = _livro(E, k)
        velho = {f: v for f, v in (L.get('fam') or {}).items() if (d - v[2] < TL.NODOA_DIAS if v[2] is not None else d - v[1] < TL.JANELA)}
        if velho != (L.get('fam') or {}): _ap(E, [_poe(f'elementos/{k}', dict(L, fam=velho))], '(segredo do Mestre) o chão esquece o que lhe largaram', k)
    if d % 7 == 3:                                          # quem lança por aí, sem o jogador: um em dez, por lugar e por semana; o mundo sozinho não passa de três lugares acordados num ano
        for x in S7:
            a = _acordes(E, d)
            if sum(m for m, _ in a) < TL.MUNDO_ANO and sum(v for _, v in a) < _sm().get('ACORDA_ANO', 4) and estado.sorte_fixa(E, f'elementos|bebe|{x}|{d // 7}').random() < TL.MUNDO_LANCA: _ap(E, marca(E, x, puxa(E, x)[0], 3), '(segredo do Mestre) alguém largou magia forte onde o chão a bebe', x)
        _porteiro_anda(E, d)
    ent = _oc(E).get('entrada/elementos', _oc(E).get(G.MARCO)) or 0; foi = _oc(E).get('chegou/elementos') or []; eu = _eu(E)
    for k, mi, dias, pg, onde, txt in TL.CHEGA:
        if k in foi or d < ent + dias: continue
        if pg and _sabe(E, eu, pg): _ap(E, [_poe('chegou/elementos', foi + [k])], '(segredo do Mestre) isto ele já sabe'); break
        lid = next((x for x in E['lugares'] if E['lugares'][x].get('habitat') == onde), None) if onde in TL.CHAO else next((x for x in S7 if puxa(E, x) == (onde,)), None)
        if lid is None: continue
        if not fila.vez(E, 'elementos', mi): ef = fila.espera_ef(E, 'elementos', mi); _ap(E, ef, '(segredo do Mestre) uma novidade espera a vez'); break
        _ap(E, noticias.nova(E, lid, txt, tags=('magia',)) + [_poe('chegou/elementos', foi + [k]), fila_ef(fila.marca_ef(E, 'elementos', k, mi))], 'uma notícia de chão', lid); break
    _porteiro_vem(E, d, ent)
    _dele('virada', E)


def fila_ef(x): return x if isinstance(x[0], str) else x[0]


def _capital(E):
    import regiao
    return G.passa('capital', next((k for k, l in E['lugares'].items() if l.get('tipo') == 'capital'), None), E)


def _porteiro_vem(E, d, ent):
    """o porteiro da capital: por carta, muito depois da entrada, ou depois do primeiro lastro pousado"""
    if _oc(E).get('elementos/porteiro') or d % 7 != 5: return
    import fila, noticias
    eu = _eu(E); cap = _capital(E)
    if cap not in E['lugares'] or not (d >= ent + TL.PORTEIRO_DIAS or any((marca_de(E, x) or {}).get('lastro') for x in marcas(E, eu))) or not fila.vez(E, 'elementos', True): return
    _ap(E, noticias.nova(E, cap, f"em {_nome(E, cap)} há quem abra porta de um lugar a outro por {TL.PORTEIRO_PRATA} de prata, e só a quem sabe dizer quanto pesa", tags=('magia',)) + [_poe('elementos/porteiro', dict(lid=cap, dia=d)), fila_ef(fila.marca_ef(E, 'elementos', 'porteiro', True))], 'chega a notícia do porteiro', cap)


def _porteiro_anda(E, d):
    """a porta do porteiro também serve à praça: a cada semana ele troca, peso por peso, o que mais há na capital pelo que mais há noutra vila"""
    P_ = _porteiro(E)
    if not P_: return
    import estado, regiao
    a = P_['lid']; L = sorted(x for x in regiao.povoados(E) if x != a and not fechado(E, x)); r = estado.sorte_fixa(E, f'elementos|praca|{d}')
    if not L or fechado(E, a): return
    b = r.choice(L); maior = lambda x: max(((q - ((E['lugares'][x].get('do_morto') or {}).get(k) or 0), k) for k, q in (E['lugares'][x].get('estoque') or {}).items() if k not in ('prata', 'comida', 'pedra de lastro') and isinstance(q, (int, float))), default=(0, None))
    (qa, ka), (qb, kb) = maior(a), maior(b); n = min(TL.CARGA_SEMANA, int(qa) // 4, int(qb) // 4)
    if ka and kb and ka != kb and n > 0: _ap(E, [['estoque', a, ka, 'soma', -n], ['estoque', b, ka, 'soma', n], ['estoque', b, kb, 'soma', -n], ['estoque', a, kb, 'soma', n]], 'a porta do porteiro serve à praça', a)


def _corta(L, n=250):
    out = []; t = 0
    for x in L:
        b = len(x.encode()) + 1
        if t + b <= n: out.append(x); t += b
    return out


def mesa(E):
    if not G.vale(E): return []
    import estado
    eu = _eu(E); L = [f"{_p(E, x['de'])['nome']} espera {x['valor']} de prata pela casa que queimou (`elementos.py paga`)" for x in (_oc(E).get('elementos/casa') or ())[:1] if _p(E, x.get('de')).get('estado') == 'vivo']
    if eu in E['gente']: L += (_dele('mesa', E, senao=[]) or []) + [f"{_nome(E, x)} está desperto até o Dia {_livro(E, x)['acordado'] + TL.ACORDA_DIAS - 1}" for x in _lugares_que_puxam(E) if acordado(E, x) and _sabe(E, eu, _k_puxa(x))][:1]
    return _corta(L)


def voce(E): return _meu(E) + (_dele('voce', E, senao=[]) or []) if G.vale(E) else []


def _meu(E):
    """desta parte: o forro e as marcas de porta"""
    if not G.vale(E): return []
    eu = _eu(E); L = []
    if eu not in E['gente']: return []
    if (_marca(E, eu, 'el_forro') or -1) >= _dia(E): L.append(f"A placa está forrada de couro cru até o Dia {_marca(E, eu, 'el_forro')}: o raio não salta dela")
    m = [x for x in marcas(E, eu) if marca_de(E, x)]
    if m: L.append('Marcas de porta: ' + ', '.join(f"{_nome(E, x)} ({int(marca_de(E, x).get('lastro') or 0)} de lastro)" for x in m[:4]) + ' (`elementos.py porta`)')
    return L


def so_mestre(E):
    if not G.vale(E): return []
    d = _dia(E); L = []; S = _sm()
    for x in _lugares_que_puxam(E):
        b = _livro(E, x); n = len(_recentes(b.get('n'), d, TL.JANELA))
        if acordado(E, x): L.append(f"ACORDADO {_nome(E, x)} (até o Dia {b['acordado'] + TL.ACORDA_DIAS - 1}): {(S.get('ACORDA') or {}).get(x, '')}")
        elif n >= TL.VEZES - 1: L.append(f"{_nome(E, x)} tem {n} na conta: a próxima magia forte de {puxa(E, x)[0]} o acorda")
    q = _oc(E).get('balanca') or []
    if q: L.append('na balança: ' + '; '.join(f"{_p(E, x['pid']).get('nome')} ({_nome(E, x['lid'])}, Dia {x['dia']}; volta pela porta contrária, com lastro, até o Dia {x['dia'] + (S.get('BALANCA') or {}).get('volta', 91)})" for x in q[-2:]))
    return L + (_dele('so_mestre', E, senao=[]) or [])


def retomar(E):
    if not G.vale(E): return []
    return _corta(mesa(E)[:1]) + (_dele('retomar', E, senao=[]) or [])


# ==================== ENTRAR NO MUNDO ====================
def paginas(E):
    """quantas páginas de elemento há para abrir (o caderno diz quantas faltam): uma por essência"""
    return len({e for d in list(TL.CHAO.values()) + list(TL.CEU.values()) for e in tuple(d.get('puxa', ())) + tuple(d.get('engole', ()))})


def registra(E):
    """no mundo com o marco (e no banco), os feitiços novos existem, e a lei e o foco sabem a essência deles; no outro, saem"""
    import caderno
    for k, d in _novos().items():
        if G.vale(E): TL.FEITICO_ESS[k] = d['ess']
        else: TL.FEITICO_ESS.pop(k, None)
    caderno.soma_total('ess', paginas); _dele('registra', E)


def efeitos_entrada(E):
    """[(tipo, efeitos, texto, lugar)]: os livros dos lugares, dormindo, e o que é da outra parte. A ficha de quem joga não muda"""
    registra(E); S7 = [x for x in _lugares_que_puxam(E) if not _livro(E, x)]
    return ([('variedade', [_poe(f'elementos/{x}', dict(n=[], acordado=None, fam={})) for x in S7], '(segredo do Mestre) o chão do mundo começa a contar', None)] if S7 else []) + (_dele('efeitos_entrada', E, senao=[]) or [])


def prata_nova(E): return _dele('prata_nova', E, senao=0) or 0


VERBOS = dict(prova=c_prova, pergunta=c_pergunta, forra=c_forra, porta=c_porta, paga=c_paga, abre=c_abre)


def main(a=None):
    a = list(sys.argv[1:] if a is None else a)
    if a[:1] in (['ajuda'], ['-h'], ['--help']): print(__doc__); return
    import estado
    E = estado.carrega(); G.carrega()
    if not G.vale(E): sys.exit('este mundo ainda não recebeu a etapa da variedade')
    G.registra(E); op = dict(x.split('=', 1) for x in a if '=' in x and x.split('=', 1)[0].isidentifier()); a = [x for x in a if not ('=' in x and x.split('=', 1)[0].isidentifier())]; pid = op.pop('quem', None) or estado.eu(E)
    if pid not in E['gente']: sys.exit(estado.falta_pessoa(pid))
    if a: a = __import__('sombra').palavras('elementos', a, op)
    if not a or a[0] == 'ver': print(ver(E, pid)); return
    dela = getattr(_var(), 'COMANDOS', {})
    if a[0] not in VERBOS and a[0] not in dela: sys.exit(f'comando desconhecido: "{a[0]}" (há: {", ".join(["ver", *VERBOS, *dela])}; `python3 elementos.py ajuda`)')
    t = G.primeiro('ato.tranca', E)
    if t: sys.exit(t)
    estado.sem_luta(E)
    r = VERBOS[a[0]](E, pid, a[1:], op) if a[0] in VERBOS else _dele('comando', E, pid, a, op)
    estado.grava(E); print(r); import ato; u = ato.ultima_linha(E, estado.eu(E))
    if u: print(u)


if __name__ != '__main__': _var()      # a outra parte pendura-se junto com esta, e não na primeira vez que alguém a chama
if __name__ == '__main__': __import__('elementos').main()
