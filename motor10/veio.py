#!/usr/bin/env python3
# MOTOR 10 — O VEIO DA ÚNICA (a equipe; projeto/etapa_310/DESENHO_EQUIPE.md, seção 6). "Cada classe também deve ter habilidades especiais, habilidades únicas" (o pedido do jogador)
"""A sua única não é igual à do outro. A habilidade única vem com a classe, e quem tem a mesma classe tem a mesma habilidade; o VEIO é como ela mora em VOCÊ:
  FUNDO   os números do degrau de cima (na Plena, um quarto a mais no efeito), pelo dobro do preço. Fora da luta, cansa 1. Na luta, onde o preço pesa mais, ainda um quarto a mais por cima disso (na Plena, metade a mais),
          e quem a usou fica exposto quando o turno dele acaba, até o fim da rodada
  LARGO   um uso a mais, com os números do degrau dele; a vez a mais custa o dobro e 1 de cansaço
  LEVE    metade do preço e sem gastar ação, com os números do degrau de baixo (na Recebida, três quartos do efeito)
Quem não escolhe tem a de todo mundo (o COMUM), e nada muda para ele. Escolhe-se ao nascer (a sexta pergunta da criação) e troca-se uma vez, ao chegar a Firmada.

Como entra no motor: nenhuma única foi reescrita. Todo número de única passa por três portas (unica.de, unica.luta_n e o unica_oficio._num, que lê o que a obra guardou), e é nelas que o veio troca o número,
ANTES de alguém o ler: a regra, o preço, o limite, o texto da ordem e o juízo do robô leem o mesmo dicionário, e por isso o que a mesa diz é o que a luta faz.

Quem tem veio: a pessoa com a marca `veio_unica` (só o personagem do jogador a ganha), e SÓ a única dela: a primeira que se usa, da classe principal. As passivas não têm veio.
O save que já nasceu não tem a marca: tudo sai como sempre."""
import math, re, sys
import tabelas_veio as V, tabelas_unicas as U, tabelas_classes as TC

MARCA = 'veio_unica'                                         # em marca: {'v': o veio; 'classe': a classe em que a troca já se abriu; 'abriu': o dia, só enquanto ela está aberta}. (`marca.veio` já era do Olho do Veio, a única de uma Lendária)


# ================================================================ OS NÚMEROS ================================================================
def _sem(k): return str(k).split('+')[0]                       # a chave sem o remate do trio
def _base(o, g, lado): return U.numeros_luta(o, g) if lado == 'luta' else ((o.get('numeros') or {}).get(U.GRAUS[g])) or {}
def _lado(o, lado): return 'luta' if U.da_luta(o) and not o.get('luta_numeros') else lado      # a que é toda da luta tem um lado só (as cinco que também se fazem fora têm os dois, e cada um é um)
def _num(v): return isinstance(v, (int, float)) and not isinstance(v, bool)


def _inteiro(v, x):
    """v × x no inteiro mais perto; o meio vai para o lado da mudança (2 vira 3 no FUNDO, 1 no LEVE), e o que existe nunca some"""
    q = abs(v) * x; q = max(1, math.floor(q + 0.5) if x > 1 else math.ceil(q - 0.5)); return -q if v < 0 else q


def _conta(w): return round(w, 2 if abs(w) >= 0.1 else 3)       # a fração sai em por cento inteiro (a miúda, em meio por cento): o número que a mesa diz é o que a luta usa


def _quarto(k, v, x):
    """um número de efeito, x vezes mais forte (1,25: um quarto a mais) ou mais fraco (0,75): a conta de cada grupo está nas tabelas; o que anda por passos anda um passo, seja o x qual for"""
    fundo = x > 1
    if k in V.DENTRO and isinstance(v, dict): return {a: _um_quarto(b, x) if isinstance(b, dict) else _quarto(a, b, x) for a, b in v.items()}
    if k in V.FILETES and isinstance(v, (list, tuple)): return [_conta(v[0] * x)] + list(v[1:])
    if k in V.DADO and isinstance(v, str):
        a, _, b = v.partition('d'); i = V.DADOS.index(int(b)) + (1 if fundo else -1); return f'{a}d{V.DADOS[max(0, min(len(V.DADOS) - 1, i))]}'
    if not _num(v) or v == 0 or abs(v) == V.SEM_FIM: return v
    teto = V.TETO.get(k)
    if k in V.PASSOS: return _conta(v + V.PASSOS[k] * (1 if fundo else -1)) if isinstance(v, float) or isinstance(V.PASSOS[k], float) else v + V.PASSOS[k] * (1 if fundo else -1)
    if k in V.MENOS_E_MELHOR: y = 1 / x; return _inteiro(v, y) if isinstance(v, int) and v > 1 else v if v == 1 and not fundo else _conta(min(1, v * y))
    if k in V.SOBRE_UM: w = 1 + (v - 1) * x if v > 1 else v * x
    elif k in V.VEZES and v > 0 or k in V.DO_OUTRO and v < 0 or k in V.DOS_DOIS: w = _inteiro(v, x) if isinstance(v, int) else v * x
    else: return v                                          # o castigo dele mesmo (o acerto a menos), o sim ou não, o texto
    if teto and fundo and abs(w) > teto: w = max(abs(v), teto) * (1 if v > 0 else -1)
    return _conta(w) if isinstance(w, float) else w


def _um_quarto(n, x, s=None): return {k: v if _do_preco(n, k) or x > 1 and (s, k) in V.SEM_CRESCER else _quarto(k, v, 1 / x if (s, k) in V.AO_CONTRARIO else x) for k, v in n.items()}      # s: a habilidade (em algumas o mesmo número aponta para o outro lado)


def _do_preco(n, k):
    """a chave k, nestes números, é do preço ou da janela (e não do efeito)? O cansaço que SAI, o fio que VOLTA são efeito; os golpes guardados, as peças e as pedras são janela quando são o próprio limite"""
    if k in ('cansaco', 'durabilidade'): return (n[k] or 0) >= 0 if k == 'cansaco' else (n[k] or 0) <= 0      # (o zero é o preço que o LEVE apagou, e não um efeito)
    if k in U.VIVOS and k not in V.JANELA: return not n.get('por') and k == next((x for x in U.VIVOS if n.get(x)), None)
    return k in V.PONTOS or k == V.MATERIA or k in V.DO_DEGRAU or k in V.JANELA


def _efeito(n): return {k: v for k, v in n.items() if not _do_preco(n, k)}
def _castigo(k, v): return _num(v) and (v < 0 and k in V.VEZES or v > 0 and k in V.DO_OUTRO)      # o que ela tira dele mesmo, ou dá ao outro


def _cresce(a, b):
    """de a para b muda alguma coisa do EFEITO (e não só o castigo dele)?"""
    a, b = _efeito(a), _efeito(b); return any(a.get(k) != b.get(k) for k in set(a) | set(b) if not (_castigo(k, a.get(k)) or _castigo(k, b.get(k))))


def _perde(a, b):
    """o efeito a é menor que o b em alguma coisa (o castigo que mudou só conta se piorou: a guarda aberta pela metade é preço, e não perda)?"""
    a, b = _efeito(a), _efeito(b); return any(a.get(k) != b.get(k) and not (_castigo(k, b.get(k)) and (a.get(k) or 0) > b[k]) for k in set(a) | set(b))


def _troca_efeito(n, m):
    """o preço e a janela de n com o efeito de m (o do degrau vizinho): na ordem de n, e o que só m tem no fim. O que em n não se contava, e em m se conta por vezes, traz a conta de m"""
    e = _efeito(m); out = {}
    if m.get('usos') and not n.get('usos'): e = dict(e, **{k: m[k] for k in ('usos', 'por') if k in m})
    for k, v in n.items():
        if _do_preco(n, k): out[k] = v
        elif k in e: out[k] = e[k]
    return dict(out, **{k: v for k, v in e.items() if k not in out})


def _nas_opcoes(n, f):
    """o preço que mora DENTRO de uma escolha (o Bebe do Meu, sozinho: 8% do PV): f(a cópia da escolha), com a mesma conta do preço de fora. Escolha sem preço próprio fica como está"""
    ops = n.get('opcoes')
    if isinstance(ops, dict) and any(isinstance(e, dict) and (e.get('pv') or 0) < 0 for e in ops.values()): n['opcoes'] = {q: f(dict(e)) if isinstance(e, dict) and (e.get('pv') or 0) < 0 else e for q, e in ops.items()}
    return n


def _pontos(n, f):
    """o preço em pontos pela conta f, e a matéria (a que fica em nada sai da conta)"""
    _nas_opcoes(n, lambda e: dict(e, pv=f('pv', e['pv'])))
    for k in V.PONTOS:
        if n.get(k) and _do_preco(n, k): n[k] = f(k, n[k])
    if n.get(V.MATERIA): n[V.MATERIA] = {b: q for b, q in ((b, f(V.MATERIA, q)) for b, q in n[V.MATERIA].items()) if q}
    return n


def _dobro(k, v):
    if isinstance(v, float): return round(v * V.PRECO_FUNDO, 4)
    return v * V.PRECO_FUNDO


def _metade(k, v):
    """metade, com o quebrado a favor dele; a matéria de uma unidade não se parte"""
    if isinstance(v, float): return round(v * V.PRECO_LEVE, 4)
    q = math.floor(abs(v) * V.PRECO_LEVE); q = max(1, q) if k == V.MATERIA else q; return -q if v < 0 else q


def _tem_pontos(n): return bool(n.get(V.MATERIA)) or any(n.get(k) and _do_preco(n, k) for k in V.PONTOS)


def _ate_tres(n, k):
    """o que se põe no inimigo não passa de 3 turnos, no FUNDO como em tudo"""
    return {c: _ate_tres(v, k) if isinstance(v, dict) else min(v, V.ATE_NELE) if _num(v) and (c in V.SEMPRE_NELE or c == 'turnos' and k in V.TURNOS_NELE) else v for c, v in n.items()}


def _mais_fundo(o, g, lado):
    """o efeito da FUNDA, com o preço ainda do degrau dele: o do degrau de cima; na luta, e mais um quarto; onde não há degrau de cima (ou ele não muda nada), o número dele um quarto maior (na luta, metade)"""
    s = _sem(o['chave']); n = _base(o, g, lado); m = {k: v for k, v in _base(o, g + 1, lado).items() if (s, k) not in V.SEM_TRAZER} if g < 2 else {}; sobe = bool(m) and _cresce(n, m)
    x = (V.FUNDO_DELA[s][g] if s in V.FUNDO_DELA else V.FUNDO_LUTA[0 if sobe else 1]) if lado == 'luta' else 1 if sobe else V.MAIS_FUNDO; n = _troca_efeito(n, m) if sobe else dict(n)
    return _ate_tres(_um_quarto(n, x, s) if x != 1 else n, s)


def _fundo(o, g, lado):
    n = _mais_fundo(o, g, lado); tinha = _tem_pontos(n); _pontos(n, _dobro)
    if lado == 'luta':
        if not expoe(o['chave']): n['defesa'] = _dobro('defesa', _base(o, g, lado)['defesa'])
        elif not tinha: n['folego_custa'] = V.PRECO_MINIMO
    elif not (n.get('cansaco') or 0) > 0: n['cansaco'] = (n.get('cansaco') or 0) + V.CANSA_FUNDO
    return n


def _menor(o, g, lado):
    """o preço e a janela do degrau dele com o efeito do degrau de baixo (na Recebida, e onde o de baixo é igual, três quartos)"""
    b = _base(o, g, lado); m = _base(o, g - 1, lado) if g > 0 else {}; return _troca_efeito(b, m) if m and _cresce(m, b) else _um_quarto(b, V.MENOS_LEVE, _sem(o['chave']))


def _leve(o, g, lado):
    b = _base(o, g, lado); s = _sem(o['chave']); n = _meio_preco(o, _menor(o, g, lado), b)
    for (k, c), v in V.MINIMO.items():
        if k == s and c in n: n[c] = max(n[c], v)
    if s in V.LEVE_PERDE and V.LEVE_PERDE[s][0] in b and not _perde(n, b): c, q = V.LEVE_PERDE[s]; n[c] = (n.get(c) or 0) + q
    return n


def _meio_preco(o, n, b):
    """o preço do LEVE: metade, sem ação; a folha do caminho não se conta, e a guarda aberta abre pela metade"""
    n = _pontos(dict(n), _metade); s = _sem(o['chave'])
    if n.get('acao'): n['acao'] = 0
    if s in V.SOBRA and n.get(V.MATERIA): n[V.MATERIA] = {m: q for m, q in n[V.MATERIA].items() if b[V.MATERIA][m] > 1}
    if s in V.GUARDA_ABERTA and (b.get('defesa') or 0) < 0: n['defesa'] = _metade('defesa', b['defesa'])
    return n


def _largo(o, g, lado, extra):
    s = _sem(o['chave']); n = dict(_menor(o, g, lado) if extra and lado == 'luta' and s in V.SEGUNDA_MENOR else _base(o, g, lado)); n['usos'] = n['usos'] + V.USO_LARGO; j = V.JUNTO.get(s) if lado != 'luta' else None
    if j: n[j] = n[j] + V.USO_LARGO
    if extra and lado == 'luta': n = {k: x for k, x in n.items() if k not in V.SEGUNDA_SEM.get(s, ())}
    if extra: _nas_opcoes(_pontos(n, _dobro), lambda e: dict(e, cansaco=V.CANSA_LARGO)); n['cansaco'] = (n.get('cansaco') or 0) + V.CANSA_LARGO
    if extra and lado == 'luta' and s in V.GUARDA_ABERTA and (n.get('defesa') or 0) < 0: n['defesa'] = _dobro('defesa', n['defesa'])      # o preço destas é a guarda aberta: em dobro, como o resto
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
    if not n or (k, v) in V.SEM_VEIO or lado == 'luta' and k in V.SEM_PAGAR: return False
    if v == 'fundo': return _cresce(n, _mais_fundo(o, g, lado))
    if v == 'leve': m = _leve(o, g, lado); return _perde(m, n) and _meio_preco(o, n, n) != n      # sem perder nada do efeito seria só o desconto, e ninguém escolheria outra
    por = n.get('por')                                       # o LARGO pede a conta por vezes, numa janela que volta sozinha
    if not (n.get('usos') or 0) or n.get('a_cada_dias') or n.get('descanso_dias'): return False
    return k not in V.SO_UMA_NA_LUTA and por in (None, 'luta', 'dia') if lado == 'luta' else k not in V.SO_UMA and k not in V.DO_MATO and por in ('dia', 'noite', 'semana', 'estacao', 'saida', 'viagem', 'pessoa por dia')


def _porque(o, g, v, lado):
    """a chave do motivo (V.PORQUE) por que o veio v não serve aqui: o mesmo caminho do _serve, e só o que vale"""
    n = _base(o, g, lado); k = _sem(o['chave'])
    if not n: return 'nada'
    if lado == 'luta' and k in V.SEM_PAGAR: return 'sozinha'
    if (k, v) in V.SEM_VEIO: return 'graca'
    if v == 'fundo': return 'teto' if any(s == k and c in n for s, c in V.SEM_CRESCER) else 'cresce'
    if v == 'leve': return 'preco' if _meio_preco(o, n, n) == n else 'perder'
    return 'segunda' if k in (V.SO_UMA_NA_LUTA if lado == 'luta' else V.SO_UMA) else 'mato' if lado != 'luta' and k in V.DO_MATO else 'conta'


def porque(k, v, g):
    """por que o veio v não muda nada na habilidade k, neste degrau: um motivo só, ou um para cada lado dela"""
    o = U.hab(k); ls = _lados(o); ps = [V.PORQUE[_porque(o, g, v, q)] for q in ls]
    return ps[0] if len(set(ps)) == 1 else '; '.join(f'{_onde(o, q)}, {p}' for q, p in zip(ls, ps))


# ================================================================ NA LUTA ================================================================
def luta(f, chave, o, u):
    """(o unica.luta_n) os números da única com veio, agora: na LARGA, a vez que passa dos usos do degrau é a que custa em dobro"""
    if u['v'] != 'largo': return numeros(o, u['g'], u['v'], 'luta')
    foi = ((f.get('unica_usos') or {}).get(chave) or [0])[0] + (f.get('unicas_dia') or {}).get(chave, 0); return numeros(o, u['g'], 'largo', 'luta', foi >= (_base(o, u['g'], 'luta').get('usos') or 0))


def vezes_da_mana(f, chave):
    """(a Palavra Engolida) por quanto o veio multiplica a Mana que não está na tabela, a do feitiço do outro: o FUNDO e a vez a mais do LARGO, em dobro; o LEVE, metade; o resto, 1"""
    u = f['unicas'][chave]; v = u.get('v'); o = U.hab(chave)
    if not v or not serve(o, u['g'], v, 'luta'): return 1
    return {'fundo': V.PRECO_FUNDO, 'leve': V.PRECO_LEVE}.get(v) or (V.PRECO_FUNDO if luta(f, chave, o, u) == numeros(o, u['g'], 'largo', 'luta', True) else 1)


def expoe(chave): return _sem(chave) not in V.GUARDA_DOBRA      # a FUNDA desta deixa exposto quem a usa? (a que já abre a guarda para chamar o golpe, não)


def deve(S, f, chave):
    """(o unica.luta_gasta) a FUNDA se pagou: a guarda dele abre quando o turno de agora acabar (e não no golpe que ela mesma responde: a Meia-Volta funda não dá mais dano a quem ele está desviando)"""
    if expoe(chave) and not f.get('veio_deve'): f['veio_deve'] = S['r']; S['veio_deve'] = True


def cobra(S, acabou=False):
    """(o unica_luta.comeco e o fim_rodada) quem usou a FUNDA fica exposto pelo que resta da rodada. acabou: a rodada já acabou, e quem foi fundo por último não tem a quem se expor"""
    import luta as L
    S['veio_deve'] = False
    for f in S['L']:
        r = f.pop('veio_deve', None)
        if r is None or f['estado'] != 'pe' or S['fim']: continue
        q = V.EXPOE - (S['r'] - r)
        if q > (1 if acabou else 0): L._prazo(S, f, 'exposto', q); L.diz(S, f"  {f['nome']} foi fundo e ficou exposto (+50% no dano que leva), até o fim da rodada {f['exposto']}") if f['exposto'] >= S['r'] else None


def na_ficha(us, p):
    """(o unica.ficha) us = {chave: a única na ficha da luta}: a dele leva o veio, onde o veio serve na luta neste degrau"""
    k, v = dele(p)
    if k in us and v and serve(U.hab(k), us[k]['g'], v, 'luta'): us[k]['v'] = v


# ================================================================ DE QUEM É ================================================================
def marca(p): m = ((p or {}).get('marca') or {}).get(MARCA); return m if isinstance(m, dict) else None
def do_corpo(p): v = (marca(p) or {}).get('v'); return v if v in V.VEIOS else None      # o veio da pessoa (None: o de todo mundo, ou sem marca)


def _primeira(P, ps): return next((k for k in tuple(P) + tuple(ps) if (U.hab(k) or {}).get('quando') in ('ativa', 'reação')), None)      # a habilidade que se usa, a primeira das que só a classe dá


def a_unica(p, E=None):
    """a chave da habilidade que leva o veio: a primeira que se usa, da classe principal (a que a classe tem de só dela). None: sem classe, ou a classe só tem passivas"""
    import unica
    c = (p or {}).get('classe'); return None if not isinstance(c, dict) or c.get('apagada') else _primeira(*TC.do_registro(c, unica._semente(E)))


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


def na_oferta(p, f):
    """(o classe.oferta_diz) {a chave da única da classe oferecida: o veio dele}: a oferta diz os números que ele vai ter, e não os de todo mundo"""
    v = do_corpo(p); k = _primeira(f['P'], f['ps']) if v else None; return {k: v} if k else None


def _lados(o): return [q for q in ('numeros', 'luta') if _lado(o, q) == q and (_base(o, 0, q) or _base(o, 2, q))]      # os lados em que ela se usa: fora da luta e nela
def expoe_diz(): return 'e, acabado o turno, fica exposto (+50% no dano que leva) até o fim da rodada' + (' seguinte' if V.EXPOE > 1 else '')


def _frase(f, v):
    """a frase f das tabelas com o número v no lugar"""
    import unica
    if f == '': return ''
    num = _num(v); virg = lambda t: t.replace('.', ',').replace('-', '−'); ps = [V.PARTES.get(x, str(x)) for x in (v if isinstance(v, (list, tuple)) else [v])]; t = ' e '.join([', '.join(ps[:-1])] + ps[-1:] if len(ps) > 1 else ps)
    for c, x in (('{+p}', f'{round(100 * v, 1):+g}' if num else t), ('{+}', f'{v:+g}' if num else t), ('{p}', unica._pc(abs(v)) if num else t), ('{n}', f'{abs(v):g}' if num else t), ('{a}', 'ação' if num and abs(v) == 1 else 'ações'), ('{s}', '' if num and abs(v) < 2 else 's'),
                 ('{c}', V.CATEGORIAS[v - 1] if isinstance(v, int) and 1 <= v <= len(V.CATEGORIAS) else str(v)), ('{t}', t)): f = f.replace(c, virg(x) if c in ('{+p}', '{+}', '{n}') else x)
    return f


def _da_escolha(q): return 'um nome' if q.isupper() else 'em si mesmo' if q == 'si' else q


def palavras(n, s):
    """os números do efeito n da habilidade s, em frases curtas; o que não tem frase nas tabelas sai pelo vocabulário do catálogo"""
    import unica
    out = []
    for k, v in n.items():
        if k == 'opcoes' and isinstance(v, dict): out.append('; '.join(f"{_da_escolha(q)}: {palavras(e, s)}" for q, e in v.items())); continue
        if k == 'quem_bate' and isinstance(v, dict): out.append(f'em quem o golpeia de perto: {palavras(v, s)}'); continue
        if k == 'cd' and n.get('teste'): out.append(('ele rola ' if (s, k) in V.AO_CONTRARIO else 'testa ') + f"{re.sub(r' ?[(](a )?dele[)]| dele$', '', n['teste'])} contra {v}"); continue
        if k == 'teste' and n.get('cd') or k == 'chance_de' and n.get('chance'): continue
        if k == 'chance' and v and n.get('chance_de'): out.append(f"{unica._pc(v)}% de chance: {n['chance_de']}"); continue
        f = V.FRASE_NELA.get((s, k), V.FRASE.get(k)) if not (k == 'reduz' and v == 1) else 'o golpe não chega'
        if v == V.SEM_FIM and k in V.FRASE_FIM: t = V.FRASE_FIM[k]
        elif v == 0 and _num(v) and k in V.FRASE_ZERO: t = V.FRASE_ZERO[k]
        elif f is None or v == V.SEM_FIM: t = unica.numeros_dizem({k: v})
        else: t = _frase(f, v).replace('lê e ', 'lê também ') if v not in (0, None, [], '', 0.0) else ''      # (a Pedra que Conta diz a mais de cada degrau: "e se há armadilha")
        if t: out.append(t)
    return ' · '.join(out)


def _efeito_diz(n, b, lado):
    """os números do efeito, em palavras; na luta, o que a única tira DELE MESMO (o acerto, o golpe mais fraco, a guarda aberta) já está no preço, e não se diz duas vezes"""
    e = _efeito(n)
    if lado == 'luta':
        import unica_luta
        ja = ' '.join(unica_luta._pena(n, b)); e = {k: v for k, v in e.items() if not (_num(v) and (v < 0 and (k == 'acerto' and 'no acerto' in ja or k == 'defesa' and 'na Defesa' in ja) or k == 'dano' and v < 1 and '% do dano' in ja))}
    return palavras(e, b)


def frase_preco(b, k, lado): return (V.FRASE_PRECO_FORA.get((b, k)) if lado != 'luta' else None) or V.FRASE_PRECO_NELA.get((b, k), V.FRASE_PRECO[k])


def _preco_diz(o, n, v, lado, extra=None, ordem=False, arma=None):
    """o preço de um uso com o veio, em palavras: o exposto da FUNDA, a vez a mais da LARGA. ordem: o da linha das ORDENS DE AGORA, que a tela do celular corta em V.CABE_PRECO letras: o exposto vai curto e cedo, para nunca ser ele o cortado"""
    b = _sem(o['chave']); ja = ('acao', 'folego_custa', 'mana_custa', 'pv', 'reacao', 'prata', 'divida', 'cansaco', 'fome') if lado == 'luta' else ()
    def diz(x):
        t = [_frase(frase_preco(b, k, lado), w) for k, w in x.items() if k in V.FRASE_PRECO and k not in ja and w and _do_preco(x, k)]
        if lado == 'luta':                                   # a que é o próprio golpe: o fôlego que se diz é o que sai, com o da arma dentro
            import unica_luta; q = unica_luta.fol_do_golpe(b, x, arma); alem = b == 'duas_na_corda'; ps = unica_luta._preco(x if q is None or not arma or alem else dict(x, folego_custa=q), b).split(', ')
            if q is not None and (alem or not arma): ps[:2] = [ps[0]] + ([ps[1] + (V.FOLEGO_ALEM if alem else V.FOLEGO_DENTRO)] if x.get('folego_custa') else [V.FOLEGO_SO] + ps[1:2])
            if b == 'palavra_engolida' and not ordem: ps = [p for p in ps if not p.endswith('de Mana')] + [V.PRECO_ENGOLIDO[V.PRECO_FUNDO if v == 'fundo' or x is extra else V.PRECO_LEVE if v == 'leve' else 1]]
            return ', '.join(ps + ([V.PRECO_DO_FEITICO[b]] if b in V.PRECO_DO_FEITICO and not ordem else []) + t)
        return ', '.join(t + ([V.PRECO_DO_FEITICO[b]] if b in V.PRECO_DO_FEITICO else []) + [f'{q} de {m} da carga' for m, q in (x.get(V.MATERIA) or {}).items()]) or 'nada'
    t = diz(n)
    if ordem:
        if v != 'fundo' or not expoe(b): return t
        ps = t.split(', '); i = 2 if len(', '.join(ps[:2] + [V.EXPOSTO_CURTO])) <= V.CABE_PRECO - 4 else 1; return ', '.join(ps[:i] + [V.EXPOSTO_CURTO] + ps[i:])
    if v == 'fundo' and lado == 'luta': t += ', ' + (expoe_diz() if expoe(b) else V.GUARDA_DOBRA_DIZ)
    if extra:
        t += f"; a vez a mais: {diz(extra)}" + ''.join(f" ({_da_escolha(q)}: {abs(100 * x['pv']):g}% do PV, {x['cansaco']} de cansaço)" for q, x in (extra.get('opcoes') or {}).items() if isinstance(x, dict) and x.get('cansaco') and (x.get('pv') or 0) < 0); e, f = _efeito(n), _efeito(extra); menos = palavras({k: x for k, x in f.items() if x != e.get(k) and k not in ('cansaco', 'opcoes') and not (k == 'defesa' and b in V.GUARDA_ABERTA)}, b); sem = palavras({k: x for k, x in e.items() if x and k != 'cansaco' and not f.get(k)}, b)
        if menos or sem: t += f", e vale menos ({' · '.join(x for x in (menos, sem and 'sem: ' + sem) if x)})"
        if (n.get('cansaco') or 0) < 0: t += f", e tira {V.CANSA_LARGO} de cansaço a menos"
    return t


def _linha(o, n, v, lado, extra=None):
    import unica
    lim = unica.limite_diz(n) or (f"{n['usos']} por luta" if lado == 'luta' and n.get('usos') else ''); return ' · '.join(x for x in (lim, _efeito_diz(n, _sem(o['chave']), lado), 'o preço: ' + _preco_diz(o, n, v, lado, extra)) if x)


def lado_diz(o, g, v, lado):
    """a linha de um lado: a conta, o efeito e o preço no veio dele"""
    if not serve(o, g, v, lado): return f"o {NOME(v)} não muda nada neste degrau ({V.PORQUE[_porque(o, g, v, lado)]}): é a de todo mundo"
    return _linha(o, numeros(o, g, v, lado), v, lado, numeros(o, g, v, lado, True) if v == 'largo' else None)


def NOME(v): return V.NOME[v]
def diz_veio(v, o):
    """o que o veio v dá e cobra NESTA habilidade, numa frase: o exposto só na que o tem (o Convite paga com a guarda), o cansaço só na que se usa fora da luta"""
    if v != 'fundo': return V.DIZ[v]
    ls = [q for q in _lados(o) if any(serve(o, g, v, q) for g in range(3))]; luta_ = 'luta' in ls and ('o deixa exposto na luta' if expoe(o['chave']) else 'abre a guarda em dobro na luta, em vez de o deixar exposto'); fora = 'numeros' in ls and ('mais cansado fora dela' if luta_ and expoe(o['chave']) else 'o deixa mais cansado' + (' fora dela' if luta_ else ''))
    return V.DIZ[v] + ', e ' + ' e '.join(x for x in (luta_, fora) if x)


def _prep(q, nome):
    """'de' ou 'em' colado no artigo do nome: da Meia-Volta, no Convite, de Duas na Corda"""
    a, _, r = nome.partition(' '); return f"{'d' if q == 'de' else 'n'}{a} {r}" if a in ('o', 'a', 'os', 'as') else f'{q} {nome}'


def diz(o, g, v, curto=False):
    """(o unica.diz) o texto da única de quem tem veio. curto: a linha da ficha; inteiro: o que ela faz (o texto é o de todo mundo, com os três degraus) e, à parte, os números DELE em cada lado"""
    import unica
    ls = _lados(o)
    if not serve_a(o['chave'], v, g): return unica.diz(o['chave'], g, curto) + ('' if curto else f"\n  o veio dele é {NOME(v)}, e não muda nada nesta ({porque(o['chave'], v, g)}): ela é a de todo mundo")
    if curto: n = numeros(o, g, v, ls[0]); return f"{o['nome']}, no veio {NOME(v)} ({unica._ordem_curta(o)}; {unica.limite_diz(n) or o['limite']})"
    L = [f"{o['nome'].upper()}: {o['faz']}", f"  a ordem: {o['ordem']}" + (f" · dispara quando {o['gatilho']}" if o.get('gatilho') else ''), f"  a de todo mundo (os três degraus): o preço: {o['preco']} · o limite: {o['limite']}"]
    if o.get('luta_extra'): L.append(f"  na luta, a de todo mundo: {o['luta_extra']}")
    L.append(f"  A DELE É DO VEIO {NOME(v)} ({diz_veio(v, o)}). Valem estes números, e não os de cima:")
    return '\n'.join(L + [f"    {'na luta' if q == 'luta' else 'agora' if len(ls) == 1 else 'fora da luta'}: {lado_diz(o, g, v, q)}" for q in ls])


_NUM = re.compile(r'\d|\b(?:metade|terços?|quartos?|décimos?|dobro|Recebida|Firmada|Plena|uma vez|duas vezes|(?:dois|três|quatro) (?:turnos|rodadas|casas|dias)|sem gastar ação|sem ação|a ação do (?:golpe|tiro))\b')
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


def nas_ordens(f, linhas, S=None):
    """(o unica_luta.agora) as linhas das ORDENS DE AGORA: a dele perde os números de todo mundo e ganha os do veio, no que faz e no preço"""
    for a in linhas:
        u = (f.get('unicas') or {}).get(a['k']) or {}; v = u.get('v')
        if not v: continue
        o = U.hab(a['k']); n = luta(f, a['k'], o, u); a['faz'] = sem_numero(a['faz']); a['veio'] = f"{NOME(v)}: {_efeito_diz(n, _sem(a['k']), 'luta')}"; a['preco'] = _preco_diz(o, n, v, 'luta', ordem=True, arma=__import__('unica_luta')._troca_certa(S, f, _sem(a['k'])) if S else None)
    return linhas


def na_tela(o, n):
    """(o leitura._linha) o que a ordem dele faz, em cerca de n letras: os números do veio primeiro, por inteiro, tantos quantos couberem, e o que sobra para o que ela faz. (A linha era cortada pelo fim, e o fim era o veio: a tela do
    celular dizia "FUNDO...", sem número nenhum)"""
    import leitura
    ps = o['veio'].split(' · '); t = ps[0]; resto = o['faz'].replace(o['veio'], '').strip(' ·'); teto = max(n * 2 // 3, V.CABE_VEIO)
    for i, p in enumerate(ps[1:], 1):
        if len(t) + len(p) + 3 > teto: t += '...'; break
        t += ' · ' + p
    t = t if len(t) <= n + 30 else leitura._corta(t, n + 30); d = leitura._corta(resto, max(V.CABE_FAZ, n - len(t))) if resto else ''
    return ' · '.join(x for x in (t, d) if x)


# ================================================================ A ESCOLHA: ao nascer, e uma vez ao chegar a Firmada ================================================================
def valida(E, pid, p):
    """(o estado.valida) os problemas de marca.veio_unica: {'v': o veio, 'classe': a classe em que a troca já se abriu, 'abriu': o dia em que se abriu (só enquanto está aberta)}"""
    m = (p.get('marca') or {}).get(MARCA)
    if m is None: return []
    if not isinstance(m, dict) or m.get('v') not in V.VEIOS + (V.COMUM,) or set(m) - {'v', 'classe', 'abriu'} or 'classe' in m and not isinstance(m['classe'], str) or 'abriu' in m and 'classe' not in m:
        return [f'marca.{MARCA} é {{v: fundo, largo, leve ou comum}}, com a classe em que a troca se abriu (classe) e o dia, enquanto ela está aberta (abriu)']
    d = m.get('abriu'); return [f'marca.{MARCA}: a troca do veio abriu num dia que não houve ({d})'] if d is not None and (not isinstance(d, int) or isinstance(d, bool) or not 1 <= d <= E['relogio']['dia']) else []


def le(t):
    """o veio que se disse, por nome ou pela letra da pergunta ("fundo", "a", "como todo mundo"): a chave; None se não é nenhum"""
    t = str(t or '').strip().lower(); return t if t in V.VEIOS + (V.COMUM,) else V.LETRA[t] if t in V.LETRA else V.COMUM if t in ('todo mundo', 'como todo mundo', 'nenhum', 'normal') else None


def pergunta():
    """(o cria.perguntas) a sexta pergunta da criação, igual para todos: (o texto, as opções). A build cuja única não tem um dos veios vai escrita na opção"""
    ops = []
    for l, v in V.LETRA.items(): sem = _builds_sem(v); ops.append(f"{l}={NOME(v)}: {V.NASCE[v]}" + (f" · não muda nada em: {', '.join(sem)}" if sem else ''))
    return 'Em que veio nasce a sua única? (a habilidade que só a sua classe tem; à escolha: sem resposta, ela nasce como a de todo mundo)', ops


def _builds_sem(v):
    import tabelas_build as TB
    return [b['nome'] for bs in TB.BUILDS.values() for b in bs if v in V.VEIOS and not serve_a(a_unica(dict(classe=dict(chave=b['classe']))), v)]


def serve_a(k, v, g=0): return v in V.VEIOS and any(serve(U.hab(k), g, v, q) for q in _lados(U.hab(k)))      # o veio muda alguma coisa na habilidade k, neste degrau, em algum dos lados dela


def ao_nascer(classe, v):
    """(o cria.nasce) o veio pedido por quem nasce com esta classe: (a marca, o aviso ou ''). O que não serve à única dela não se cobra nem se finge: ele nasce como todo mundo, e a escolha continua dele"""
    import unica
    k = a_unica(dict(classe=dict(chave=classe))); v = le(v) if v else None
    if v in V.VEIOS and not serve_a(k, v): return {'v': V.COMUM}, f"o {NOME(v)} não muda nada {_prep('em', U.hab(k)['nome'])} enquanto a classe está na Recebida ({porque(k, v, 0)}): ela nasce como a de todo mundo, e a escolha do veio fica para quando a classe chegar a Firmada."
    return {'v': v or V.COMUM}, ''


def nasceu_diz(E, pid):
    """a linha do nascimento: o veio em que a única nasceu, com os números dele"""
    p = E['gente'][pid]; k = a_unica(p, E); v = do_corpo(p)
    if not k or not marca(p): return []
    o = U.hab(k)
    if not v: return [f"O veio da única: {o['nome']} nasceu como a de todo mundo. Quando a classe chegar a Firmada, o veio se escolhe, uma vez."]
    return [f"O veio da única: {o['nome']} nasceu {NOME(v)}: {diz_veio(v, o)}."] + [f"  {_onde(o, q)}: {lado_diz(o, _grau_de(p), v, q)}" for q in _lados(o)] + ["  Quando a classe chegar a Firmada, o veio se troca, uma vez."]


def _onde(o, q): return 'na luta' if q == 'luta' else 'fora da luta' if len(_lados(o)) > 1 else 'agora'
def _grau_de(p): return max(0, min(2, (p.get('classe') or {}).get('degrau') or 0))


def firmou(E, pid, ef, L):
    """(o classe._degrau_ef) a classe principal fica Firmada: quem nasceu com a escolha do veio pode trocá-lo, uma vez"""
    p = E['gente'][pid]; m = marca(p); k = a_unica(p, E); c = p['classe']['chave']
    if m and k and (m.get('classe') != c or 'abriu' in m): ef.append(['pessoa', pid, f'marca.{MARCA}', 'poe', dict(m, classe=c, abriu=E['relogio']['dia'])]); L.append(f"o veio {_prep('de', U.hab(k)['nome'])} pode mudar, uma vez (hoje: {NOME(m['v'])}): `python3 veio.py ver` mostra os números, e `python3 veio.py troca` muda ou guarda")


def aberta(p): m = marca(p) or {}; return 'abriu' in m and m.get('classe') == (p.get('classe') or {}).get('chave')      # (quem largou a classe com a troca aberta espera a nova firmar)


def _outros(p, E):
    """os veios que ele pode tomar agora: os que servem à única dele neste degrau, e o de todo mundo"""
    k = a_unica(p, E); return [v for v in V.VEIOS + (V.COMUM,) if v != marca(p)['v'] and (v == V.COMUM or serve_a(k, v, _grau_de(p)))] if k else []


def voce(E):
    """(estado.modulos) a linha do "Você": só enquanto a troca está aberta"""
    import estado
    pid = estado.eu(E); p = E['gente'].get(pid) if pid else None
    if not p or p.get('estado', 'vivo') != 'vivo' or not aberta(p) or not a_unica(p, E): return []
    return [f"O VEIO DA ÚNICA PODE MUDAR, uma vez (a classe firmou): {U.hab(a_unica(p, E))['nome']} hoje é {NOME(marca(p)['v'])}. `python3 veio.py ver` mostra os números de cada um; `python3 veio.py troca {'|'.join(_outros(p, E))}` muda, `python3 veio.py troca fica` guarda este."]


def troca(E, pid, qual):
    """a troca, uma vez: muda o veio (ou guarda o de hoje) e fecha a escolha. Nada se paga, nada se rola"""
    import estado
    p = E['gente'][pid]; m = marca(p); k = a_unica(p, E)
    if not m: sys.exit(f"{p['nome']} nasceu antes de haver veio: a única dele é a de todo mundo. Nada mudou.")
    if not k: sys.exit(f"{p['nome']} não tem classe acesa com habilidade que se use: não há veio a trocar. Nada mudou.")
    if p.get('estado', 'vivo') != 'vivo': sys.exit(f"{p['nome']} já não vive: não há veio a trocar. Nada mudou.")
    if not aberta(p): sys.exit(f"o veio só se troca uma vez, quando a classe chega a Firmada (hoje: {NOME(m['v'])}). Nada mudou.")
    if estado.luta_aberta(E): sys.exit('no meio de uma luta não se troca o veio: feche a luta primeiro. Nada mudou.')
    v = m['v'] if str(qual or '').strip().lower() == 'fica' else le(qual); o = U.hab(k); g = _grau_de(p)
    if not v: sys.exit(f"diga o veio: `python3 veio.py troca {'|'.join(_outros(p, E))}`, ou `python3 veio.py troca fica` para guardar o de hoje ({NOME(m['v'])}). Nada mudou.")
    if v in V.VEIOS and v != m['v'] and not serve_a(k, v, g): sys.exit(f"o {NOME(v)} não muda nada {_prep('em', o['nome'])} ({porque(k, v, g)}). Nada mudou.")
    estado.aplica(E, 'classe', [['pessoa', pid, f'marca.{MARCA}', 'poe', {'v': v, 'classe': m['classe']}]], onde=estado.onde(E, pid), quem=[pid], texto=f"{p['nome']} guarda o veio da única: {NOME(v)}" if v == m['v'] else f"o veio {_prep('de', o['nome'])} muda: {NOME(m['v'])} → {NOME(v)}")
    return '\n'.join([f"{o['nome']} fica {NOME(v)}, e o veio não muda mais nesta classe." if v == m['v'] else f"{o['nome']} era {NOME(m['v'])} e agora é {NOME(v)}, e o veio não muda mais nesta classe."] + mostra(o, g, v, so=v))


def mostra(o, g, dele_, so=None):
    """os quatro jeitos da mesma habilidade, com os números deste degrau (so: um só)"""
    L = []
    for v in (V.COMUM,) + V.VEIOS:
        if so and v != so: continue
        eu = ' (o dele)' if v == dele_ and not so else ''
        if v != V.COMUM and not serve_a(o['chave'], v, g): L.append(f"  {NOME(v)}{eu}: não muda nada nesta, neste degrau ({porque(o['chave'], v, g)})."); continue
        L.append(f"  {NOME(v)}{eu}: {diz_veio(v, o)}.")
        for q in _lados(o):
            if v == V.COMUM: n = _base(o, g, q); L.append(f"    {_onde(o, q)}: {_linha(o, n, v, q)}")
            else: L.append(f"    {_onde(o, q)}: {lado_diz(o, g, v, q)}")
    return L


def de_quem(E, t):
    """a habilidade que se quer ver: a chave dela, ou o nome como a tela o escreve (com o artigo ou sem ele), a da classe (a chave ou o nome), ou o nome da build de um berço"""
    if U.hab(t): return U.hab(t)
    import tabelas_build as TB
    liso = lambda x: re.sub(r'^(?:os?|as?) ', '', U.sem_acento(str(x)).lower().replace('-', ' ').strip()); h = next((o for o in U.HABS.values() if liso(o['nome']) == liso(t)), None)
    if h: return h
    t = next((o['classe'] for o in U.HABS.values() if o.get('nome_classe') and liso(o['nome_classe']) == liso(t)), t); b = next((b for bs in TB.BUILDS.values() for b in bs if liso(b['nome']) == liso(t)), None); c = b['classe'] if b else t
    k = a_unica(dict(classe=dict(chave=c)), E) if TC.existe(c) else None; return U.hab(k) if k else None


def main():
    import estado
    a = sys.argv[1:]; c = a[0] if a else 'ver'; x = dict(y.split('=', 1) for y in a[1:] if '=' in y); pos = [y for y in a[1:] if '=' not in y]
    if c not in ('ver', 'troca'): sys.exit(__doc__ + '\n\n  python3 veio.py ver [HABILIDADE|CLASSE|"BUILD"] [degrau=0|1|2]\n  python3 veio.py troca fundo|largo|leve|comum|fica')
    E = estado.carrega(); pid = x.get('quem') or estado.eu(E); p = E['gente'].get(pid) if pid else None
    if c == 'troca':
        if not p: sys.exit('o personagem ainda não nasceu: o veio se diz na sexta pergunta da criação')
        t = troca(E, pid, pos[0] if pos else ''); estado.grava(E); print(t); return
    if pos:
        o = de_quem(E, ' '.join(pos)) or sys.exit(f'não há a habilidade, a classe nem a build "{" ".join(pos)}"')
        if o['quando'] == 'passiva': sys.exit(f"{o['nome']} vale sempre e não se paga: não tem veio")
        g = int(x['degrau']) if x.get('degrau') in ('0', '1', '2') else 0; print('\n'.join([f"{o['nome'].upper()} ({TC.DEGRAUS[g]}): {sem_numero(o['faz'])}."] + mostra(o, g, None))); return
    k = a_unica(p, E) if p else None
    if not k: sys.exit('sem classe acesa não há veio: `python3 veio.py ver HABILIDADE` (ou a classe, ou o nome da build) mostra os quatro jeitos de qualquer uma')
    m = marca(p); o = U.hab(k); g = _grau_de(p)
    print('\n'.join([f"{o['nome'].upper()} ({TC.DEGRAUS[g]}), a única de {p['nome']}: " + ('nasceu antes de haver veio, e é a de todo mundo' if not m else (f"no veio {NOME(m['v'])}" if m['v'] in V.VEIOS else 'como a de todo mundo') + (' · A TROCA ESTÁ ABERTA, uma vez: `python3 veio.py troca`' if aberta(p) else ''))] + mostra(o, g, (m or {}).get('v') or V.COMUM)))


if __name__ == '__main__':
    import signal; hasattr(signal, 'SIGPIPE') and signal.signal(signal.SIGPIPE, signal.SIG_DFL)
    sys.modules.setdefault('veio', sys.modules['__main__'])
    main()
