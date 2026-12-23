#!/usr/bin/env python3
# MOTOR 10 — O VEIO DA ÚNICA (a equipe; projeto/etapa_310/DESENHO_EQUIPE.md, seção 6). "Cada classe também deve ter habilidades especiais, habilidades únicas" (o pedido do jogador)
"""A sua única não é igual à do outro. A habilidade única vem com a classe, e quem tem a mesma classe tem a mesma habilidade; o VEIO é como ela mora em VOCÊ:
  FUNDO   os números do degrau de cima (na Plena, um quarto a mais no efeito), pelo dobro do preço; na luta, quem a usou fica exposto; fora dela, cansa
  LARGO   um uso a mais, com os números do degrau dele; a vez a mais custa o dobro e 1 de cansaço
  LEVE    metade do preço e sem gastar ação, com os números do degrau de baixo (na Recebida, três quartos do efeito)
Quem não escolhe tem a de todo mundo (o COMUM), e nada muda para ele. Escolhe-se ao nascer (a sexta pergunta da criação) e troca-se uma vez, ao chegar a Firmada.

Como entra no motor: nenhuma única foi reescrita. Todo número de única passa por três portas (unica.de, unica.luta_n e o unica_oficio._num, que lê o que a obra guardou), e é nelas que o veio troca o número,
ANTES de alguém o ler: a regra, o preço, o limite, o texto da ordem e o juízo do robô leem o mesmo dicionário, e por isso o que a mesa diz é o que a luta faz.

Quem tem veio: a pessoa com a marca `veio_unica` (só o personagem do jogador a ganha), e SÓ a única dela: a primeira que se usa, da classe principal. As passivas não têm veio.
O save que já nasceu não tem a marca: tudo sai como sempre."""
import math, re, sys
import tabelas_veio as V, tabelas_unicas as U, tabelas_classes as TC

MARCA = 'veio_unica'                                         # em marca: {'v': o veio, 'trocou': o degrau em que trocou}. (`marca.veio` já era do Olho do Veio, a única de uma Lendária)


# ================================================================ OS NÚMEROS ================================================================
def _sem(k): return str(k).split('+')[0]                       # a chave sem o remate do trio
def _base(o, g, lado): return U.numeros_luta(o, g) if lado == 'luta' else ((o.get('numeros') or {}).get(U.GRAUS[g])) or {}
def _lado(o, lado): return 'luta' if U.da_luta(o) and not o.get('luta_numeros') else lado      # a que é toda da luta tem um lado só (as cinco que também se fazem fora têm os dois, e cada um é um)
def _num(v): return isinstance(v, (int, float)) and not isinstance(v, bool)


def _inteiro(v, x):
    """v × x no inteiro mais perto; o meio vai para o lado da mudança (2 vira 3 no FUNDO, 1 no LEVE), e o que existe nunca some"""
    q = abs(v) * x; q = max(1, math.floor(q + 0.5) if x > 1 else math.ceil(q - 0.5)); return -q if v < 0 else q


def _quarto(k, v, fundo):
    """um número de efeito, um quarto mais forte (fundo) ou mais fraco: a conta de cada grupo está nas tabelas"""
    if k in V.DENTRO and isinstance(v, dict): return {a: _um_quarto(b, fundo) if isinstance(b, dict) else _quarto(a, b, fundo) for a, b in v.items()}
    if k in V.FILETES and isinstance(v, (list, tuple)): return [round(v[0] * (V.MAIS_FUNDO if fundo else V.MENOS_LEVE), 3)] + list(v[1:])
    if k in V.DADO and isinstance(v, str):
        a, _, b = v.partition('d'); i = V.DADOS.index(int(b)) + (1 if fundo else -1); return f'{a}d{V.DADOS[max(0, min(len(V.DADOS) - 1, i))]}'
    if not _num(v) or v == 0 or abs(v) == V.SEM_FIM: return v
    x = V.MAIS_FUNDO if fundo else V.MENOS_LEVE; teto = V.TETO.get(k)
    if k in V.PASSOS: return round(v + V.PASSOS[k] * (1 if fundo else -1), 3)
    if k in V.MENOS_E_MELHOR: y = 1 / x; return _inteiro(v, y) if isinstance(v, int) and v > 1 else v if v == 1 and not fundo else round(min(1, v * y), 3)
    if k in V.SOBRE_UM: w = 1 + (v - 1) * x if v > 1 else v * x
    elif k in V.VEZES and v > 0 or k in V.DO_OUTRO: w = _inteiro(v, x) if isinstance(v, int) else v * x
    else: return v                                          # o castigo dele mesmo (o acerto a menos), o sim ou não, o texto
    if teto and fundo and abs(w) > teto: w = max(abs(v), teto) * (1 if v > 0 else -1)
    return round(w, 3) if isinstance(w, float) else w


def _um_quarto(n, fundo): return {k: v if _do_preco(n, k) else _quarto(k, v, fundo) for k, v in n.items()}


def _do_preco(n, k):
    """a chave k, nestes números, é do preço ou da janela (e não do efeito)? O cansaço que SAI, o fio que VOLTA são efeito; os golpes guardados, as peças e as pedras são janela quando são o próprio limite"""
    if k in ('cansaco', 'durabilidade'): return (n[k] or 0) > 0 if k == 'cansaco' else (n[k] or 0) < 0
    if k in U.VIVOS and k not in V.JANELA: return not n.get('por') and k == next((x for x in U.VIVOS if n.get(x)), None)
    return k in V.PONTOS or k == V.MATERIA or k in V.DO_DEGRAU or k in V.JANELA


def _efeito(n): return {k: v for k, v in n.items() if not _do_preco(n, k)}
def _castigo(k, v): return _num(v) and v < 0 and k in V.VEZES      # o que ela tira dele mesmo


def _cresce(a, b):
    """de a para b muda alguma coisa do EFEITO (e não só o castigo dele)?"""
    a, b = _efeito(a), _efeito(b); return any(a.get(k) != b.get(k) for k in set(a) | set(b) if not (_castigo(k, a.get(k)) or _castigo(k, b.get(k))))


def _troca_efeito(n, m):
    """o preço e a janela de n com o efeito de m (o do degrau vizinho): na ordem de n, e o que só m tem no fim"""
    e = _efeito(m); out = {}
    for k, v in n.items():
        if _do_preco(n, k): out[k] = v
        elif k in e: out[k] = e[k]
    return dict(out, **{k: v for k, v in e.items() if k not in out})


def _pontos(n, f):
    """o preço em pontos pela conta f, e a matéria"""
    for k in V.PONTOS:
        if n.get(k) and _do_preco(n, k): n[k] = f(k, n[k])
    if n.get(V.MATERIA): n[V.MATERIA] = {b: f(V.MATERIA, q) for b, q in n[V.MATERIA].items()}
    return n


def _dobro(k, v):
    if isinstance(v, float): return round(v * V.PRECO_FUNDO, 4)
    return v * V.PRECO_FUNDO


def _metade(k, v):
    """metade, com o quebrado a favor dele; a matéria de uma unidade não se parte"""
    if isinstance(v, float): return round(v * V.PRECO_LEVE, 4)
    q = math.floor(abs(v) * V.PRECO_LEVE); q = max(1, q) if k == V.MATERIA else q; return -q if v < 0 else q


def _tem_pontos(n): return bool(n.get(V.MATERIA)) or any(n.get(k) and _do_preco(n, k) for k in V.PONTOS)


def _fundo(o, g, lado):
    n = _base(o, g, lado); m = _base(o, g + 1, lado) if g < 2 else {}
    n = _troca_efeito(n, m) if m and _cresce(n, m) else _um_quarto(n, True)
    tinha = _tem_pontos(n); _pontos(n, _dobro)
    if lado == 'luta':
        if not tinha: n['folego_custa'] = V.PRECO_MINIMO
    elif not (n.get('cansaco') or 0) > 0: n['cansaco'] = (n.get('cansaco') or 0) + V.CANSA_FUNDO
    return n


def _leve(o, g, lado):
    n = _base(o, g, lado); m = _base(o, g - 1, lado) if g > 0 else {}
    n = _troca_efeito(n, m) if m and _cresce(m, n) else _um_quarto(n, False)
    _pontos(n, _metade)
    if n.get('acao'): n['acao'] = 0
    for (k, c), v in V.MINIMO.items():
        if k == _sem(o['chave']) and c in n: n[c] = max(n[c], v)
    return n


def _largo(o, g, lado, extra):
    n = dict(_base(o, g, lado)); n['usos'] = n['usos'] + V.USO_LARGO; j = V.JUNTO.get(_sem(o['chave'])) if lado != 'luta' else None
    if j: n[j] = n[j] + V.USO_LARGO
    if extra: _pontos(n, _dobro); n['cansaco'] = (n.get('cansaco') or 0) + V.CANSA_LARGO
    return n


_FEITOS = {}
def numeros(o, g, v, lado='numeros', extra=False):
    """os números da habilidade o, no degrau g (0 a 2), no veio v. lado: 'numeros' (fora da luta) ou 'luta'. extra: a vez a mais do LARGO. Onde o veio não serve, os de sempre.
    É cópia, guardada: quem a recebe a lê (e quem muda copia, como já fazia com a tabela)"""
    lado = _lado(o, lado); k = (o['chave'], g, v, lado, bool(extra and v == 'largo')); n = _FEITOS.get(k)
    if n is None: n = _FEITOS[k] = (_base(o, g, lado) if not serve(o, g, v, lado) else _fundo(o, g, lado) if v == 'fundo' else _leve(o, g, lado) if v == 'leve' else _largo(o, g, lado, extra))
    return n


# ---------- ONDE CADA VEIO SERVE ----------
_SERVE = {}
def serve(o, g, v, lado):
    """o veio v muda alguma coisa nesta habilidade, neste degrau e neste lado? Onde não muda, ela é a de todo mundo (sem preço nenhum), e a tela diz"""
    if v not in V.VEIOS or o.get('quando') == 'passiva': return False
    lado = _lado(o, lado); k = (o['chave'], g, v, lado)
    if k not in _SERVE: _SERVE[k] = _serve(o, g, v, lado)
    return _SERVE[k]


def _serve(o, g, v, lado):
    n = _base(o, g, lado); k = _sem(o['chave'])
    if not n or (k, v) in V.SEM_VEIO: return False
    if v == 'fundo': return g < 2 and _cresce(n, _base(o, g + 1, lado)) or _um_quarto(n, True) != n
    if v == 'leve': m = _leve(o, g, lado); return _efeito(m) != _efeito(n) and (bool(n.get('acao')) or _pontos(dict(n), _metade) != n)      # sem perder nada do efeito seria só o desconto, e ninguém escolheria outra
    por = n.get('por')                                       # o LARGO pede a conta por vezes, numa janela que volta sozinha
    if not (n.get('usos') or 0) or n.get('a_cada_dias') or n.get('descanso_dias'): return False
    return por in (None, 'luta', 'dia') if lado == 'luta' else k not in V.SO_UMA and por in ('dia', 'noite', 'semana', 'estacao', 'saida', 'viagem', 'pessoa por dia')


# ================================================================ NA LUTA ================================================================
def luta(f, chave, o, u):
    """(o unica.luta_n) os números da única com veio, agora: na LARGA, a vez que passa dos usos do degrau é a que custa em dobro"""
    if u['v'] != 'largo': return numeros(o, u['g'], u['v'], 'luta')
    foi = ((f.get('unica_usos') or {}).get(chave) or [0])[0] + (f.get('unicas_dia') or {}).get(chave, 0); return numeros(o, u['g'], 'largo', 'luta', foi >= (_base(o, u['g'], 'luta').get('usos') or 0))


def deve(S, f):
    """(o unica.luta_gasta) a FUNDA se pagou: a guarda dele abre quando o turno de agora acabar (e não no golpe que ela mesma responde: a Meia-Volta funda não dá mais dano a quem ele está desviando)"""
    if not f.get('veio_deve'): f['veio_deve'] = S['r']; S['veio_deve'] = True


def cobra(S):
    """(o unica_luta.comeco e o fim_rodada) quem usou a FUNDA fica exposto: até o fim da rodada seguinte à do uso"""
    import luta as L
    S['veio_deve'] = False
    for f in S['L']:
        r = f.pop('veio_deve', None)
        if r is None or f['estado'] != 'pe' or S['fim']: continue
        q = V.EXPOE - (S['r'] - r)
        if q > 0: L._prazo(S, f, 'exposto', q); L.diz(S, f"  {f['nome']} foi fundo e ficou exposto (+50% no dano que leva), até o fim da rodada {f['exposto']}") if f['exposto'] >= S['r'] else None


def na_ficha(us, p):
    """(o unica.ficha) us = {chave: a única na ficha da luta}: a dele leva o veio, onde o veio serve na luta neste degrau"""
    k, v = dele(p)
    if k in us and v and serve(U.hab(k), us[k]['g'], v, 'luta'): us[k]['v'] = v


# ================================================================ DE QUEM É ================================================================
def marca(p): m = ((p or {}).get('marca') or {}).get(MARCA); return m if isinstance(m, dict) else None
def do_corpo(p): v = (marca(p) or {}).get('v'); return v if v in V.VEIOS else None      # o veio da pessoa (None: o de todo mundo, ou sem marca)


def a_unica(p, E=None):
    """a chave da habilidade que leva o veio: a primeira que se usa, da classe principal (a que a classe tem de só dela). None: sem classe, ou a classe só tem passivas"""
    import unica
    c = (p or {}).get('classe')
    if not isinstance(c, dict) or c.get('apagada'): return None
    P, ps = TC.do_registro(c, unica._semente(E)); return next((k for k in tuple(P) + tuple(ps) if (U.hab(k) or {}).get('quando') in ('ativa', 'reação')), None)


def dele(p, E=None):
    """(a chave, o veio) da única desta pessoa, ou (None, None) para quem não tem veio"""
    v = do_corpo(p); return (a_unica(p, E), v) if v else (None, None)


# ================================================================ FORA DA LUTA ================================================================
def nas_dele(p, E, out):
    """(o unica.de) as habilidades de quem tem a marca: a que leva o veio sai com os números dele (os de fora e os da luta). O LARGO, já com o preço da vez que vem agora, onde a conta não é por pessoa"""
    k, v = dele(p, E)
    return out if not v else [(o, g, numeros(o, g, v, 'numeros', v == 'largo' and _a_mais(E, p, o, g)), numeros(o, g, v, 'luta')) if o['chave'] == k else (o, g, n, nl) for o, g, n, nl in out]


def _a_mais(E, p, o, g, alvo=None, quantos=1):
    """no LARGO: o uso que vem agora (ou estes tantos de uma vez) passa dos do degrau, nesta janela? É a vez a mais"""
    import unica
    n = _base(o, g, 'numeros'); por = n.get('por')
    if E is None or not serve(o, g, 'largo', 'numeros') or _lado(o, 'numeros') == 'luta' or (por in unica.PEDE_ALVO and alvo is None): return False
    m = unica._marcas(p).get(unica._chave(o['chave'], por, alvo)); foi = 0
    if m: pid = next((q for q, z in E['gente'].items() if z is p), None) if por in ('saida', 'viagem') else None; foi = m[1] if unica._mesma(por, m[0], unica.janela(E, pid, por)) else 0
    return foi + quantos > n['usos']


def neste_uso(E, pid, x, ctx):
    """(o unica._numeros_de) x = (a habilidade, o degrau, os números, os da luta) no uso que se vai pagar: o LARGO por pessoa e o de várias de uma vez só aqui sabem se é a vez a mais"""
    p = E['gente'][pid]; k, v = dele(p, E); o, g = x[0], x[1]
    if v != 'largo' or o['chave'] != k: return x
    return (o, g, numeros(o, g, v, 'numeros', _a_mais(E, p, o, g, ctx.get('alvo'), ctx.get('de_vez') or ctx.get('quantos', 1))), x[3])


def guarda(p, k, g, E=None):
    """o degrau que a obra, a saída e a marca guardam quando ele diz a única: com o veio dele dentro (g + 10 × o veio), para o número valer até o fim da obra, ainda que ele troque de veio"""
    import unica
    q, v = dele(p, E); return g + V.GUARDA * V.COD[v] if v and q and unica._base(q) == unica._base(k) and serve(U.hab(q), g, v, 'numeros') else g


def lido(k, g):
    """(o unica_oficio._num) os números do degrau guardado com o veio"""
    import unica
    o = U.HABS.get(unica._base(k)); v = next((a for a, c in V.COD.items() if c == g // V.GUARDA), None); return numeros(o, min(2, g % V.GUARDA), v, 'numeros') if o and v else {}


# ================================================================ O QUE A MESA LÊ ================================================================
def do(E, p):
    """{a chave da única dele: o veio}, para os textos; None para quem não tem veio (e o texto sai o de sempre)"""
    k, v = dele(p, E); return {k: v} if k and v else None


def _lados(o): return [q for q in ('numeros', 'luta') if _lado(o, q) == q and (_base(o, 0, q) or _base(o, 2, q))]      # os lados em que ela se usa: fora da luta e nela
def expoe_diz(): return 'e, acabado o turno, fica exposto (+50% no dano que leva) até o fim da rodada' + (' seguinte' if V.EXPOE > 1 else '')


def _efeito_diz(n, b, lado):
    """os números do efeito, em palavras; na luta, o que a única tira DELE MESMO (o acerto, o golpe mais fraco, a guarda aberta) já está no preço, e não se diz duas vezes"""
    import unica
    e = _efeito(n)
    if lado == 'luta':
        import unica_luta
        ja = ' '.join(unica_luta._pena(n, b)); e = {k: v for k, v in e.items() if not (_num(v) and (v < 0 and (k == 'acerto' and 'no acerto' in ja or k == 'defesa' and 'na Defesa' in ja) or k == 'dano' and v < 1 and '% do dano' in ja))}
    return unica.numeros_dizem(e)


def _preco_diz(o, n, v, lado, extra=None):
    """o preço de um uso com o veio, em palavras: o exposto da FUNDA, a vez a mais da LARGA"""
    import unica
    b = _sem(o['chave'])
    if lado == 'luta': import unica_luta; diz = lambda x: unica_luta._preco(x, b) + (f", {-x['durabilidade']} de durabilidade da peça" if (x.get('durabilidade') or 0) < 0 else '')
    else: diz = lambda x: unica.numeros_dizem({k: w for k, w in x.items() if _do_preco(x, k) and k not in V.JANELA and k not in U.VIVOS}) or 'nada'
    t = diz(n)
    if v == 'fundo' and lado == 'luta': t += ', ' + expoe_diz()
    if extra: t += f"; a vez a mais: {diz(extra)}"
    return t


def lado_diz(o, g, v, lado):
    """a linha de um lado: a conta, o efeito e o preço no veio dele"""
    import unica
    if not serve(o, g, v, lado): return f"o {NOME(v)} não muda nada neste degrau: é a de todo mundo"
    n = numeros(o, g, v, lado); lim = unica.limite_diz(n) or (f"{n['usos']} por luta" if lado == 'luta' and n.get('usos') else ''); return (f'{lim} · ' if lim else '') + _efeito_diz(n, _sem(o['chave']), lado) + ' · o preço: ' + _preco_diz(o, n, v, lado, numeros(o, g, v, lado, True) if v == 'largo' else None)


def NOME(v): return V.NOME[v]


def diz(o, g, v, curto=False):
    """(o unica.diz) o texto da única de quem tem veio. curto: a linha da ficha; inteiro: o que ela faz (o texto é o de todo mundo, com os três degraus) e, à parte, os números DELE em cada lado"""
    import unica
    ls = _lados(o)
    if curto: n = numeros(o, g, v, ls[0]); return f"{o['nome']}, no veio {NOME(v)} ({unica._ordem_curta(o)}; {unica.limite_diz(n) or o['limite']})"
    L = [f"{o['nome'].upper()}: {o['faz']}", f"  a ordem: {o['ordem']}" + (f" · dispara quando {o['gatilho']}" if o.get('gatilho') else ''), f"  a de todo mundo (os três degraus): o preço: {o['preco']} · o limite: {o['limite']}"]
    if o.get('luta_extra'): L.append(f"  na luta, a de todo mundo: {o['luta_extra']}")
    L.append(f"  A DELE NASCEU NO VEIO {NOME(v)} ({V.DIZ[v]}). Valem estes números, e não os de cima:")
    return '\n'.join(L + [f"    {'na luta' if q == 'luta' else 'agora' if len(ls) == 1 else 'fora da luta'}: {lado_diz(o, g, v, q)}" for q in ls])


_NUM = re.compile(r'\d|\b(?:metade|terços?|quartos?|décimos?|dobro|Recebida|Firmada|Plena|uma vez|duas vezes|sem gastar ação|sem ação|a ação do (?:golpe|tiro))\b')
def sem_numero(t, ate=150):
    """o que a habilidade faz, sem os pedaços que trazem número (os três degraus, o preço, a conta por luta): esses são de todo mundo, e a linha diz os dele ao lado"""
    guarda = []; t = re.sub(r'`[^`]*`', lambda m: guarda.append(m.group(0)) or chr(0xE000 + len(guarda) - 1), t); t = re.sub(r' ?\([^()]*\)', lambda m: '' if _NUM.search(m.group(0)) else m.group(0), t); out = ''
    for fr in re.split(r'(?<=[.!?]) ', t)[:2]:
        ps = re.split(r'([,;:]\s)', fr); bom = ''
        for i in range(0, len(ps), 2):
            x = ps[i].rstrip('.')
            if x.strip() and not _NUM.search(x): bom += (ps[i - 1] if bom else '') + x
            elif len(bom) > 40: break
        if len(bom) > 11 and (not out or len(out) < 40): out += ('. ' if out else '') + bom
    if len(out) > ate: i = max(out.rfind(x, 0, ate) for x in (', ', '; ', ': ')); out = out[:i if i > 40 else ate].rstrip(' ,;:')
    return re.sub('[\ue000-\uf8ff]', lambda m: guarda[ord(m.group(0)) - 0xE000], out)


def nas_ordens(f, linhas):
    """(o unica_luta.agora) as linhas das ORDENS DE AGORA: a dele perde os números de todo mundo e ganha os do veio, no que faz e no preço"""
    for a in linhas:
        u = (f.get('unicas') or {}).get(a['k']) or {}; v = u.get('v')
        if not v: continue
        o = U.hab(a['k']); n = luta(f, a['k'], o, u); a['faz'] = sem_numero(a['faz']); a['veio'] = f"{NOME(v)}: {_efeito_diz(n, _sem(a['k']), 'luta')}"; a['preco'] = _preco_diz(o, n, v, 'luta')
    return linhas
