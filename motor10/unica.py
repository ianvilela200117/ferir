#!/usr/bin/env python3
# MOTOR 10 — AS HABILIDADES ÚNICAS: O NÚCLEO (a etapa 310, a parte 10). "Cada classe também deve ter habilidades especiais, habilidades únicas, entendeu?" (o pedido do jogador)
"""unica.py — a habilidade que só a classe dá: quem a tem, quando pode, o que custa, o que diz à mesa. Os números estão em dados/unicas (tabelas_unicas.py), por degrau.
  python3 unica.py ver [CLASSE | quem=ID]     (a classe pelo nome que a mesa mostra, ou pela chave) a única (e as outras próprias, e as passivas) de uma classe ou de alguém, com os números do degrau
  python3 unica.py lista [luta|obra|...]               o catálogo, uma linha cada
  python3 unica.py usa CHAVE [alvo=...] [quem=ID]      usa a única fora da luta (a da luta é a ordem `Nome: fazer PALAVRA`)
  python3 unica.py falta                               o que está escrito e o motor ainda não faz (a prova CL-TEXTO)

NENHUMA única entra por mestre, livro, eco, lição ou legado sem a classe: não há função que ensine. Ela vem com a classe (a Recebida já a dá), cresce com o degrau, dorme com a classe apagada.

O QUE ESTE MÓDULO DÁ (a interface fechada: projeto/etapa_310/DESENHO.md, 10.2)
  da_classe(chave, E=None) → [habilidade] · de(p, E=None) → [(habilidade, degrau, números, números da luta)] · mod(E, p, gancho, **ctx) → a soma das passivas no gancho
  pode(E, pid, chave, **ctx) → None ou o motivo · gasta(E, pid, chave, **ctx) → os efeitos do preço e do limite, para o MESMO evento do ato · solta(...) → devolve a vaga do "de cada vez"
  na luta: ficha(F, p) põe F['unicas'] · luta_n(f, chave) → os números · luta_pode(S, f, chave) · luta_gasta(S, f, chave) · da_luta(E, f) → os efeitos do fim (o que é do dia)
  diz(chave, degrau, curto) · linhas(E, pid) · linhas_classe(ficha, degrau)
QUEM FAZ (os três domínios) registra a função: `@unica.faz('convite')` (a principal), `@unica.faz('ultima_martelada', onde='luta')` (o uso pequeno na luta), `@unica.passiva('cara_briga', 'fala')`,
  `@unica.faz('remate:fé', onde='luta')`, `@unica.faz('liga:mao_dupla')`. O que não está registrado o motor não faz: `pode` recusa antes de qualquer preço, e a mesa o diz."""
import copy, math, re, sys
import tabelas_unicas as U
import tabelas_classes as TC
import ganchos as G      # (variedade)

GRAUS = U.GRAUS
DOMINIOS = ('unica_luta', 'unica_oficio', 'unica_gente')      # os módulos que fazem: carregados na primeira pergunta
FEITAS = {}                 # (chave, onde) → a função · onde: 'luta' ou 'fora'
PASSIVAS = {}               # gancho → {chave da passiva: a função(E, p, números, **ctx) → o que soma}
_carregados = [False]


def _dominios():
    if not _carregados[0]:
        _carregados[0] = True
        for m in DOMINIOS: __import__(m)


def _base(k): return str(k).split('+')[0]                    # a única do trio ('pedagio_sangue+fe') é a do par, com o remate: quem faz a do par a faz


def onde_principal(k): o = U.HABS.get(_base(k)) or {}; return 'luta' if U.da_luta(o) else 'fora'


def faz(chave, onde=None):
    """o decorador de quem faz a única (ou o remate, ou a liga). Sem `onde`: o que os módulos do ofício e da gente registram é de fora da luta (a de magia que também se usa nela tem as duas funções); no resto, o lugar principal dela"""
    def d(fn): FEITAS[(chave, onde or ('fora' if fn.__module__ in ('unica_oficio', 'unica_gente') else onde_principal(chave)))] = fn; return fn
    return d


def passiva(chave, *ganchos):
    """o decorador da passiva: a função recebe (E, p, números do degrau, **ctx) e devolve o que soma no gancho (0: não vale ali)"""
    def d(fn):
        for g in ganchos: PASSIVAS.setdefault(g, {})[chave] = fn
        return fn
    return d


def feita(k, onde=None):
    """a função que faz a habilidade (None: o motor ainda não a faz)"""
    _dominios(); return FEITAS.get((_base(k), onde or onde_principal(k)))


# ---------- QUEM TEM ----------
def _semente(E): return ((E or {}).get('relogio') or {}).get('semente')


def da_classe(chave, E=None, semente=None, reg=None):
    """as habilidades da classe (a única primeiro, depois as outras próprias e as passivas): vale para TODA chave que o catálogo pode dar. O trio e a Lendária da crônica pedem o
    mundo (E, ou a semente para o trio) ou o registro de quem a tem (reg)"""
    if reg: P, ps = TC.do_registro(dict(reg, chave=chave), semente if semente is not None else _semente(E))
    elif chave in TC.NUCLEO: P, ps = TC.NUCLEO[chave]['P'], TC.NUCLEO[chave]['ps']
    else:
        sem = semente if semente is not None else _semente(E); f = TC.gera(sem, chave, (((E or {}).get('mundo') or {}).get('cronica'))) if sem is not None else None
        P, ps = (f['P'], f['ps']) if f else TC.proprias_de(chave)
    return [o for o in (U.hab(k) for k in tuple(P) + tuple(ps)) if o]


def acesas(p): return [] if __import__('estado').sem_nome(p) else [p[c] for c in ('classe', 'classe2') if isinstance(p.get(c), dict) and not p[c].get('apagada')]      # (variedade) sem o nome, as passivas dormem


def _grau(o, q, g): return ((o.get(q) or {}).get(GRAUS[g])) or {}


def de(p, E=None):
    """[(habilidade, degrau 0–2, os números daquele degrau, os números da luta daquele degrau)] das classes acesas de alguém. Na de luta, os da luta são os dela mesma.
    E (o mundo) só faz falta ao trio de um save de antes das únicas: sem ele, esse não diz a sua"""
    out = []
    for c in acesas(p or {}):
        P, ps = TC.do_registro(c, _semente(E)); g = max(0, min(2, c.get('degrau', 0) or 0))
        for k in tuple(P) + tuple(ps):
            o = U.hab(k)
            if o and not any(o is x[0] for x in out): out.append((o, g, _grau(o, 'numeros', g), U.numeros_luta(o, g)))
    if out and (p.get('marca') or {}).get('veio_unica'): import veio; return veio.nas_dele(p, E, out)      # (a equipe, veio) a única dele com os números do veio
    return out


def tem(p, chave, E=None):
    """(habilidade, degrau, números, números da luta) se a pessoa a tem (a chave do par serve para a do trio), ou None"""
    return next((x for x in de(p, E) if x[0]['chave'] == chave or _base(x[0]['chave']) == chave), None)


# ---------- AS PASSIVAS: a soma por gancho ----------
# O gancho: ('soma', teto) soma todas; ('maior', teto) fica com a maior (dois bônus de preço não se somam); ('menor', None) fica com a menor que não é 0 (o custo que baixa). O teto é o da
# ferramenta já existente do lugar: quem chama soma isto DENTRO do teto dele
GANCHOS = {
    'prumo': ('soma', 2), 'conserto': ('maior', 8), 'coleta': ('soma', 3), 'rastro': ('soma', 5), 'surpresa': ('maior', 1), 'escuro_estrada': ('maior', 1),
    'pedagio': ('maior', 0.5), 'fala': ('soma', 4), 'venda': ('maior', 0.15), 'compra': ('maior', 0.15), 'escondido': ('soma', 6), 'fuga': ('soma', 6), 'achar': ('soma', 6), 'notar': ('soma', 6), 'repouso': ('soma', 2), 'ferida_leve': ('menor', None),      # (variedade) fuga: fugir do bicho e na estrada; nenhuma única a tem hoje, só o ponto `passiva`
    'filete': ('soma', 2), 'doses': ('soma', 1), 'doses_dia': ('maior', 1), 'mana_menos': ('soma', 2), 'divida_espera': ('maior', 2), 'recuo': ('soma', 1), 'recarga': ('maior', 2), 'fresta': ('maior', None), 'soltura': ('maior', 1), 'materia_volta': ('maior', 0.75),
    'le': ('maior', None), 'preco_vizinho': ('maior', None), 'encontro': ('maior', 1), 'estudo': ('maior', 1),
}


def mod(E, p, gancho, **ctx):
    """a soma das passivas de classe que valem no gancho (dentro do teto dele); 0 para quem não tem classe, sem custo"""
    if not p: return 0      # (variedade)
    x = G.soma('passiva', E, p, gancho, ctx); vs = [x] if x else []      # (variedade) as passivas de fora da classe: uma voz a mais, no mesmo teto
    if not vs and not (p.get('classe') or p.get('classe2')): return 0      # (variedade)
    _dominios(); fs = PASSIVAS.get(gancho) or {}      # (variedade)
    if not fs and not vs: return 0      # (variedade)
    vs += [v for o, g, n, _ in de(p, E) if o['chave'] in fs for v in (fs[o['chave']](E, p, n, **ctx),) if v]      # (variedade)
    if not vs: return 0
    como, teto = GANCHOS.get(gancho, ('soma', None)); v = sum(vs) if como == 'soma' else max(vs) if como == 'maior' else min(vs)
    return min(v, teto) if teto is not None else v


# ---------- O LIMITE: a conta em marca.unicas ({chave ou chave@alvo: [a janela, quantos]}) ----------
# A JANELA é o número do período em que o uso caiu: o mesmo número, a mesma janela (não voltou). O limite por ALVO (a obra, a peça, a ferida...) guarda o dia, e não volta naquele alvo.
SO_ALVO = ('obra', 'peça', 'ferida', 'carcaça', 'fechadura', 'ser', 'dono', 'masmorra', 'lugar')
SOLTAM = ('de cada vez', 'lugar', 'masmorra')                # a vaga que volta quando a coisa acaba (solta): o contrato cumprido, o fiado pago
PEDE_ALVO = SO_ALVO + ('pessoa por dia', 'descanso ali')
DESCANSO = ('descanso', 'descanso ali')
ESQUECE = {'carcaça': 28, 'ferida': 182}                     # e o alvo que o mundo já esqueceu: a marca sai do save depois de tantos dias


def _dia(E): return E['relogio']['dia']


def _fora_desde(E, pid):
    """a janela da saída, da descida ou da viagem aberta: o bloco em que começou (o save de antes guarda só o dia; a viagem dele, nada). None: está em casa"""
    import estado; import tabelas_mundo as M
    g = E['gente']; m = (g[pid].get('marca') or {})
    s = m.get('caca')
    if isinstance(s, dict) and s.get('de') in g: s = (g[s['de']].get('marca') or {}).get('caca')
    for x in (s, estado.descida(E, pid), estado.viagem(E, pid)):
        if isinstance(x, dict): return int(x['desde'] if isinstance(x.get('desde'), int) else (x.get('dia', 0) or 0) * M.BLOCOS_DIA)
    return None


def janela(E, pid, por):
    """o número da janela de agora no limite `por` (None: não há janela aberta agora)"""
    import tabelas_mundo as M
    d = _dia(E)
    if por in ('dia', 'pessoa por dia') or por in SO_ALVO or por == 'vida' or por == 'de cada vez': return d
    if por == 'noite': return d - 1 if E['relogio']['bloco'] == 0 else d      # a madrugada é da noite que começou ontem
    if por == 'semana': return (d - 1) // 7
    if por == 'estacao': return (d - 1) // M.ESTACAO
    if por in ('saida', 'viagem'): return _fora_desde(E, pid)
    return None


def _mesma(por, quando, agora): return True if por in SO_ALVO or por in ('vida', 'de cada vez') else quando == agora


def limites(n):
    """os limites de um degrau: [(por, quantos)] · 'descanso' é o de tantos dias entre um uso e outro (a_cada_dias, descanso_dias); 'descanso ali', o mesmo, em cada lugar"""
    out = []; dd = max(n.get('a_cada_dias') or 0, n.get('descanso_dias') or 0)
    if n.get('por') == 'lugar' and dd: return [('descanso ali', dd)]
    if n.get('por') and n.get('por') not in ('luta', 'rodada', 'uso'): out.append((n['por'], n.get('usos', 1)))
    elif not n.get('por') and any(n.get(k) for k in U.VIVOS): out.append(('de cada vez', next(n[k] for k in U.VIVOS if n.get(k))))
    return out + ([('descanso', dd)] if dd else [])


def _marcas(p): m = (p.get('marca') or {}).get('unicas'); return m if isinstance(m, dict) else {}
def _chave(k, por, alvo): return f'{k}@{alvo}' if alvo is not None and por in PEDE_ALVO else k


POR_DIZ = {'dia': 'hoje', 'noite': 'nesta noite', 'semana': 'nesta semana', 'estacao': 'nesta estação', 'saida': 'nesta saída', 'viagem': 'nesta viagem', 'pessoa por dia': 'com esta pessoa hoje', 'vida': 'na vida', 'de cada vez': 'ao mesmo tempo',
           'obra': 'nesta obra', 'peça': 'nesta peça', 'ferida': 'nesta ferida', 'carcaça': 'nesta carcaça', 'fechadura': 'nesta fechadura', 'ser': 'com este ser', 'dono': 'com esta pessoa', 'masmorra': 'nesta masmorra', 'lugar': 'neste lugar'}


def _no_limite(E, pid, o, n, alvo):
    """o motivo do limite cheio (None: há uso)"""
    ms = _marcas(E['gente'][pid]); k = o['chave']
    for por, q in limites(n):
        if (por in PEDE_ALVO) and alvo is None: return f'{o["nome"]}: diga em quem ou em quê (o limite é por {n.get("por")})'
        m = ms.get(_chave(k, por, alvo))
        if por in DESCANSO:
            if m and _dia(E) - m[0] < q: return f'{o["nome"]}: uma vez a cada {q} dias; volta no Dia {m[0] + q}'
            continue
        j = janela(E, pid, por)
        if j is None: return f'{o["nome"]} é de quem está fora (numa saída, numa descida ou na estrada)'
        if m and _mesma(por, m[0], j) and m[1] >= q: return f'{o["nome"]}: já {"foi" if q == 1 else "foram"} {q} {POR_DIZ[por]}'
        if not q: return f'{o["nome"]}: só num degrau mais alto da classe'
    return None


# ---------- O PREÇO de fora da luta ----------
PAGOS = ('cansaco', 'sono', 'fome', 'mana_custa', 'prata', 'pv', 'divida', 'materia_custa', 'durabilidade')      # os que o `gasta` cobra; o resto (os blocos, a opinião, os anos, o atributo) é do ato, que tem a mão nisso
MATERIA_SERVE = {'carne': ('comida',), 'dose': ('poções',), 'poção': ('poções',), 'matéria': ('matérias',)}      # o nome solto no catálogo → o que na carga serve


def acha_materia(p, nome, quer=1, escolha=None):
    """o bem da carga que paga `nome` (a erva: a mais barata que há; `escolha`: a que o jogador disse). None: não tem"""
    import tabelas_mundo as M
    c = p.get('carga') or {}
    if escolha: return escolha if c.get(escolha, 0) >= quer else None
    if c.get(nome, 0) >= quer: return nome
    serve = MATERIA_SERVE.get(nome)
    def bom(b):
        n, cat = M.le_materia(b)
        if serve is None: return cat is not None and n == nome
        return (serve[0] == 'poções' and cat is not None and n in M.POCOES) or (serve[0] == 'matérias' and cat is not None and n in M.MATERIAS) or b in serve
    return min((b for b, q in c.items() if q >= quer and bom(b)), key=lambda b: (M.le_materia(b)[1] or 0, b), default=None)


def preco(E, pid, n, **ctx):
    """(o que falta para pagar ou None, os efeitos do preço). ctx: item= a peça que perde durabilidade; materia= {nome: bem da carga}; para= quem recebe a prata (sem ele, o lugar);
    sem= (chaves que o ato paga por conta dele)"""
    import estado
    p = E['gente'][pid]; ef = []; sem = tuple(ctx.get('sem') or ()); pontos, cada = ctx.get('sangue') or (0, 0); deve = 0
    for k in PAGOS:
        v = n.get(k)
        if not v or k in sem: continue
        if k in ('cansaco', 'sono', 'fome', 'divida'): ef.append(['pessoa', pid, k, 'soma', v])
        elif k == 'mana_custa':
            if 0 < v - int(estado.mana(p)) <= pontos: q = v - int(estado.mana(p)); pontos -= q; deve += q; v -= q      # (o remate do pacto) o que falta sai do sangue
            if estado.mana(p) < v: return f'pede {v} de Mana, e {p["nome"]} tem {estado.mana(p)}', []
            if v: ef.append(['pessoa', pid, 'mana', 'soma', -v])
        elif k == 'prata' and v < 0:
            if p['moedas'] < -v: return f'pede {-v} de prata, e {p["nome"]} tem {p["moedas"]}', []
            ef.append(['pessoa', pid, 'moedas', 'soma', v])
            ef.append(['pessoa', ctx['para'], 'moedas', 'soma', -v] if ctx.get('para') else ['estoque', p['lugar'], 'prata', 'soma', -v])      # a prata não some do mundo
        elif k == 'pv' and v < 0:
            q = max(1, math.ceil(-v * estado.pv_max(p)))
            if p['pv'] - q < 1: return f'pede {q} de PV, e o preço não pode matar ({p["nome"]} tem {p["pv"]})', []
            ef.append(['pessoa', pid, 'pv', 'soma', -q])
        elif k == 'materia_custa':
            for m, q in v.items():
                b = acha_materia(p, m, q, (ctx.get('materia') or {}).get(m))
                if not b and q <= pontos and isinstance(q, int): pontos -= q; deve += q; continue
                if not b: return f'pede {q} de {m} na carga', []
                ef.append(['pessoa', pid, 'carga.' + b, 'soma', -q])
        elif k == 'durabilidade' and v < 0 and ctx.get('item'):
            it = E['itens']['itens'].get(ctx['item'])
            if not it or it['dur'][0] < -v: return f'a peça que paga ({(it or {}).get("nome") or ctx["item"]}) não aguenta perder {-v} de durabilidade', []
            ef.append(['item', ctx['item'], 'dur', 'soma', v])
    if deve:
        q = max(1, math.ceil(deve * cada * estado.pv_max(p)))
        if p['pv'] + sum(x[4] for x in ef if x[:4] == ['pessoa', pid, 'pv', 'soma']) - q < 1: return f'pede {q} de PV pelo que falta, e o preço não pode matar ({p["nome"]} tem {p["pv"]})', []
        ef.append(['pessoa', pid, 'pv', 'soma', -q])
    return None, ef


def _numeros_de(E, pid, chave, ctx):
    """(habilidade, degrau, os números que valem neste uso) ou o motivo de não ser dele. onde='luta': os do uso pequeno na luta"""
    p = E['gente'].get(pid)
    if not p: import estado; return estado.falta_pessoa(pid).removesuffix(' Nada mudou.')
    if not U.hab(_base(chave)): return f'não há a habilidade "{chave}"'
    x = tem(p, chave, E)
    if not x:
        o = U.hab(_base(chave)); dorme = any(isinstance(p.get(c), dict) and p[c].get('apagada') and _base(chave) in [_base(k) for k in sum(TC.do_registro(p[c], _semente(E)), ())] for c in ('classe', 'classe2'))
        return f'{o["nome"]} dorme: a classe de {p["nome"]} está apagada' if dorme else f'{p["nome"]} não tem {o["nome"]}: ela só vem com a classe'
    if (p.get('marca') or {}).get('veio_unica'): import veio; x = veio.neste_uso(E, pid, x, ctx)      # (a equipe, veio) no LARGO, a vez a mais (com esta pessoa, tantas de uma vez) custa em dobro
    return x[0], x[1], x[3] if ctx.get('onde') == 'luta' else x[2]


def _sangue(o, g, ctx):
    """(o remate do pacto, no trio) o que faltar do preço sai do PV: o ctx do `preco` com sangue=(pontos, a fração por ponto)"""
    if not o.get('remate') or ctx.get('onde') == 'luta': return ctx
    import unica_gente; s = unica_gente.sangue(o, g); return dict(ctx, sangue=s) if s else ctx


def pode(E, pid, chave, **ctx):
    """o motivo de não poder usar AGORA (em português), ou None. Antes de qualquer dado e de qualquer preço. ctx: alvo= (a obra, a peça, a ferida, a pessoa: o limite por alvo),
    e os do `preco`"""
    x = _numeros_de(E, pid, chave, ctx)
    if isinstance(x, str): return x
    o, g, n = x
    if not feita(o['chave'], ctx.get('onde')): return f'{o["nome"]}: o motor ainda não a faz'
    if (E['gente'][pid].get('marca') or {}).get('u_sem'): import unica_gente; m = unica_gente.sem_dom(E, E['gente'][pid], o['chave'])      # a que ele perdeu por quebrar o trato dela
    else: m = None
    if m: return f"{o['nome']}: {m}"
    return _no_limite(E, pid, o, n, ctx.get('alvo')) or (lambda m: m and f'{o["nome"]} {m}')(preco(E, pid, n, **_sangue(o, g, ctx))[0])


def gasta(E, pid, chave, **ctx):
    """os efeitos do preço e do limite, para o MESMO evento do ato (sem o preço pago, o ato não acontece; sem o ato, nada se paga). Quem chama já perguntou ao `pode`"""
    x = _numeros_de(E, pid, chave, ctx)
    if isinstance(x, str): sys.exit(x)
    o, g, n = x; m, ef = preco(E, pid, n, **_sangue(o, g, ctx))
    if m: sys.exit(f'{o["nome"]} {m}')
    c = conta(E, pid, o, n, ctx.get('alvo'), ctx.get('quantos', 1))
    return ef + ([['pessoa', pid, 'marca.unicas', 'soma', c]] if c else [])


def usa(E, pid, chave, **x):
    """(o comando) usa a única fora da luta: confere tudo antes, e chama quem a faz: `_f(E, pid, k, n, **x)` → o texto à mesa. Quem faz aplica UM evento, com o `gasta` dentro"""
    m = pode(E, pid, chave, **x)
    if m: sys.exit(m + (f' (`unica.py usa {chave.split("_")[0]} alvo=NOME`)' if 'diga em quem' in m else '') + '. Nada mudou.')
    o, g, n = _numeros_de(E, pid, chave, {}); f = feita(chave, 'fora')
    if f is None: sys.exit(f"{o['nome']} não se usa por aqui: a ordem é {o['ordem']}. Nada mudou.")      # (o jogador de magia) a que só vale na luta, ou no comando de outro ofício, quebrava
    if not o.get('remate'): return f(E, pid, o['chave'], n, **x)
    import unica_gente; a = unica_gente.antes(E, pid, chave); return unica_gente.remate(E, pid, o, f(E, pid, o['chave'], n, **x), a, x)      # a do trio que pegou: o remate do terceiro caminho


def conta(E, pid, o, n, alvo=None, quantos=1):
    """{a marca: [janela, quantos]} do uso (o valor do verbo marca.unicas soma)"""
    c = {}
    for por, q in limites(n):
        j = _dia(E) if por in DESCANSO else janela(E, pid, por)
        if j is None or (alvo is None and por in PEDE_ALVO): sys.exit(_no_limite(E, pid, o, n, alvo))
        c[_chave(o['chave'], por, alvo)] = [j, quantos]
    return c


def solta(E, pid, chave, alvo=None):
    """a coisa acabou (o contrato cumprido, a runa que pegou, o fiado pago): a vaga do "de cada vez" volta. Os efeitos (vazio: não havia)"""
    x = _numeros_de(E, pid, chave, {})
    if isinstance(x, str): return []
    k = next((k for c in (x[0]['chave'], chave) for k in (f'{c}@{alvo}', c) if k in _marcas(E['gente'][pid])), None)      # (a do trio conta com o remate no nome, e quem a faz a chama pela do par)
    return [['pessoa', pid, 'marca.unicas', 'soma', {k: [_dia(E), -1]}]] if k else []


# ---------- O GRAVADOR (estado.py) ----------
def _marca_erro(E, k, v):
    b, _, alvo = str(k).partition('@'); o = U.hab(b)
    if not o: return f'não há a habilidade "{b}"'
    if not (isinstance(v, (list, tuple)) and len(v) == 2 and all(isinstance(x, int) and not isinstance(x, bool) for x in v)): return f'a conta de {b} é [a janela, quantos]'
    import tabelas_mundo as M
    if v[0] < 0 or v[0] > _dia(E) * M.BLOCOS_DIA + M.BLOCOS_DIA: return f'a janela de {b} está fora do tempo: {v[0]}'
    return None


def grava(E, pid, op, val):
    """o verbo ['pessoa', id, 'marca.unicas', 'soma', {marca: [janela, quantos]}]: soma o uso na janela de agora, ou abre outra; recusa o que não fecha (a habilidade que a pessoa não
    tem, a janela que não é a de agora, a conta acima do limite do degrau, o uso que "volta"). O 'poe' é só do Mestre (e do None). Devolve o erro, ou None"""
    p = E['gente'][pid]; ms = dict(_marcas(p))
    if op == 'poe':
        if val is not None:
            if not isinstance(val, dict): return 'as marcas das únicas são {chave: [janela, quantos]}'
            for k, v in val.items():
                e = _marca_erro(E, k, v)
                if e: return e
        p.setdefault('marca', {})['unicas'] = {k: list(v) for k, v in (val or {}).items()}; return None
    if op != 'soma' or not isinstance(val, dict) or not val: return 'a conta das únicas entra por ["soma", {chave: [janela, quantos]}]'
    for k, v in val.items():
        e = _marca_erro(E, k, v)
        if e: return e
        b, _, alvo = k.partition('@'); x = tem(p, b, E)
        if not x or x[0]['chave'] != b: return f'{p["nome"]} não tem {U.hab(b)["nome"]}: a única só vem com a classe'
        ls = [(por, q) for por, q in limites(x[2]) if _chave(b, por, alvo or None) == k]
        if not ls: return f'{x[0]["nome"]} não tem limite que se conte assim ("{k}")'
        por, q = ls[0]; ant = ms.get(k); agora = _dia(E) if por in DESCANSO else janela(E, pid, por)
        if v[1] < 0:
            if por not in SOLTAM or not ant or ant[1] + v[1] < 0: return f'{x[0]["nome"]}: o uso gasto não volta'
            ms[k] = [ant[0], ant[1] + v[1]]
            if not ms[k][1]: ms.pop(k)
            continue
        if v[0] != agora: return f'{x[0]["nome"]}: a janela é {agora}, não {v[0]}'
        if por in DESCANSO:
            if ant and agora - ant[0] < q: return f'{x[0]["nome"]}: uma vez a cada {q} dias (a última, no Dia {ant[0]})'
            ms[k] = [agora, 1]; continue
        n = (ant[1] if ant and _mesma(por, ant[0], agora) else 0) + v[1]
        if n > q: return f'{x[0]["nome"]}: {n} usos onde cabem {q} ({POR_DIZ[por]})'
        ms[k] = [ant[0] if ant and por in SO_ALVO else v[0], n]
    p.setdefault('marca', {})['unicas'] = {k: v for k, v in ms.items() if not _morta(E, k, v)}
    return None


def _morta(E, k, v):
    """a marca que já não diz nada (a janela passou, a obra fechou): sai do save sozinha"""
    import tabelas_mundo as M
    b, _, alvo = k.partition('@'); o = U.hab(b); d = _dia(E); vive = False
    for n in U.graus(o):
        for por, q in limites(n):
            if _chave(b, por, alvo or None) != k: continue
            if por in DESCANSO: vive = vive or d - v[0] < q
            elif por == 'obra': vive = vive or alvo in ((E['itens'].get('obras') or {}))
            elif por in ESQUECE: vive = vive or d - v[0] < ESQUECE[por]
            elif por in SO_ALVO or por in ('vida', 'de cada vez', 'saida', 'viagem'): vive = True      # (a da saída troca na próxima)
            else: vive = vive or v[0] >= {'semana': (d - 1) // 7, 'estacao': (d - 1) // M.ESTACAO, 'noite': d - 1}.get(por, d)
    return not vive


def valida(E, pid, p):
    """os invariantes de marca.unicas (estado.valida): a lista dos problemas. A classe que se foi pode deixar a marca: ela não faz mal, e ninguém a usa"""
    ms = (p.get('marca') or {}).get('unicas')
    if ms is None: return []
    if not isinstance(ms, dict): return [f'marca.unicas não é um dicionário']
    return [f'marca.unicas: {e}' for e in (_marca_erro(E, k, v) or (v[1] < 1 and f'a conta de {k} é de 1 para cima') for k, v in ms.items()) if e]


# ---------- A LUTA: a ficha e a conta (quem faz é o unica_luta.py) ----------
def ficha(F, p):
    """(o gancho do pessoas.ficha) F['unicas'] = {chave: {g: o degrau, gat: [gatilhos], pal: [palavras da ordem], q: quando}}: as que têm número na luta. Quem não tem classe: nada.
    A passiva que é só número já está em F['classe'] (classe.ficha)"""
    import unica_luta
    out = {}
    for o, g, n, nl in de(p):
        if not nl or o['chave'] in TC.PASSIVA_LUTA and o['chave'] != 'ps_haste_distancia': continue
        gat = list(o.get('gatilho_id') or []) if U.da_luta(o) else []; gat += [x for x in o.get('gatilho_luta') or [] if x not in gat]
        out[o['chave']] = dict(g=g, gat=gat, pal=list(U.palavras(o)), q=o['quando'])
        if '+' in str(o.get('classe')): q = unica_luta.piso(p, o['chave']); out[o['chave']].update(piso=q) if q else None      # (a liga da Mão Dupla)
    if out:
        for c in acesas(p):                                 # o feito torto (as Secretas): a única dele puxa o sabor do caminho de quem o fez
            P, ps = TC.do_registro(c, None)
            if any(str(k).startswith('sabor_') for k in ps): [out[k].update(torto=1) for k in P if k in out]
        if (p.get('marca') or {}).get('veio_unica'): import veio; veio.na_ficha(out, p)      # (a equipe, veio) o veio da única dele vai à luta: out[chave]['v']
        F['unicas'] = out
        if not F.get('mana_max') and any((U.numeros_luta(U.hab(k), u['g']) or {}).get('mana_custa') for k, u in out.items()):      # a Mana do corpo (a que o estado.lutador já lê de toda pessoa do mundo): a gente gerada sem feitiço vinha com 0, e a Chama de Voto nunca se pagava
            import tabelas as T; at = F.get('atributos') or {}; F['mana_max'] = F['mana'] = T.mana_max(at.get('Afinidade', 50), at.get('Vontade', 50), 0)
        if p.get('unicas_dia'): F['unicas_dia'] = dict(p['unicas_dia'])
        if p.get('unicas_traz'): F.update(copy.deepcopy(p['unicas_traz']))      # (o unica_luta.traz) o que ela leva do mundo à luta: a carga, a prata, a palavra guardada, as gotas, os troféus


def do_dia(E, pid):
    """(o estado.lutador) os usos de luta que o dia, a semana ou a saída já comeram: {chave: quantos}: a luta conta a partir deles"""
    p = E['gente'][pid]; out = {}; ms = _marcas(p)
    if not ms: return out
    for o, g, n, nl in de(p, E):
        if o['dominio'] != 'luta': continue
        for por, q in limites(n):
            m = ms.get(_chave(o['chave'], por, None)); j = _dia(E) if por in DESCANSO else janela(E, pid, por)
            if m and j is not None and (_dia(E) - m[0] < q if por in DESCANSO else _mesma(por, m[0], j)): out[o['chave']] = q if por in DESCANSO else m[1]
    return out


def luta_n(f, chave):
    """os números da habilidade na luta, no degrau de quem a tem (do trio: os do par, um degrau acima)"""
    u = f['unicas'][chave]; o = U.hab(chave)
    if u.get('v'): import veio; return veio.luta(f, chave, o, u)      # (a equipe, veio) os números do veio dele (e o preço da vez a mais, no LARGO)
    return U.numeros_luta(o, u['g'])


def luta_pode(S, f, chave, n=None, alvo=None):
    """o motivo de não poder agora, na luta (None: pode): o uso, a rodada, o fôlego, a Mana, a reação, o PV do preço, o PV do alvo (o dict do lutador, se há)"""
    if chave not in (f.get('unicas') or {}): return f"{f['nome']} não tem essa habilidade"
    o = U.hab(chave); n = n or luta_n(f, chave); us = (f.get('unica_usos') or {}).get(chave) or [0, 0, 0]
    if not feita(chave, 'luta'): return f"{o['nome']}: o motor ainda não a faz na luta"
    por = n.get('por') or 'luta'; q = n.get('usos'); ja = (f.get('unicas_dia') or {}).get(chave, 0)
    if q is not None and por == 'rodada' and us[2] == S['r'] and us[1] >= q: return f"{o['nome']}: já {'foi' if q == 1 else 'foram'} {q} nesta rodada"
    if q is not None and por != 'rodada' and us[0] + ja >= q: return f"{o['nome']}: já {'foi' if q == 1 else 'foram'} {q} {'nesta luta' if por == 'luta' or not ja else POR_DIZ.get(por, por)}"
    if n.get('uma_por_rodada') and us[2] == S['r'] and us[1] >= 1: return f"{o['nome']}: uma por rodada"
    if n.get('pv_abaixo_eu') and f['pv'] > n['pv_abaixo_eu'] * f['pvmax']: return f"{o['nome']}: só com {round(100 * n['pv_abaixo_eu'])}% do PV ou menos"
    if n.get('pv_abaixo') and alvo and alvo['estado'] == 'pe' and alvo['pv'] > n['pv_abaixo'] * alvo['pvmax']: return f"{o['nome']}: só em quem está com {round(100 * n['pv_abaixo'])}% do PV ou menos ({alvo['nome']} tem {round(100 * alvo['pv'] / alvo['pvmax'])}%)"
    if (n.get('folego_custa') or 0) > max(0, f['fol']): return f"{o['nome']} pede {n['folego_custa']} de fôlego ({f['nome']} tem {max(0, f['fol'])})"
    if (n.get('mana_custa') or 0) > (f.get('mana') or 0): return f"{o['nome']} pede {n['mana_custa']} de Mana ({f['nome']} tem {f.get('mana') or 0})"
    if n.get('reacao') and f['reac'] <= 0: return f"{o['nome']} pede a reação, e ela já foi"
    if (n.get('pv') or 0) < 0 and f['pv'] - _pv_do_preco(f, n) < 1: return f"{o['nome']}: o preço em PV não pode derrubá-lo"
    return None


def _pv_do_preco(f, n): return max(1, math.ceil(-n['pv'] * f['pvmax']))


def luta_gasta(S, f, chave, n=None, sem=()):
    """paga o preço da luta e conta o uso (a ação é do turno: quem chama a gasta). O PV do preço não volta na luta (f['pv_preco'] diz quanto foi). Quem chama já perguntou ao luta_pode"""
    n = n or luta_n(f, chave); us = list((f.get('unica_usos') or {}).get(chave) or [0, 0, 0])
    f.setdefault('unica_usos', {})[chave] = [us[0] + 1, (us[1] if us[2] == S['r'] else 0) + 1, S['r']]
    if n.get('folego_custa') and 'folego_custa' not in sem: f['fol'] -= n['folego_custa']
    if n.get('mana_custa') and 'mana_custa' not in sem: f['mana'] -= n['mana_custa']
    if n.get('reacao') and 'reacao' not in sem: f['reac'] -= 1
    if (n.get('pv') or 0) < 0 and 'pv' not in sem: q = _pv_do_preco(f, n); f['pv'] -= q; f['pv_preco'] = f.get('pv_preco', 0) + q
    if (n.get('cansaco') or 0) > 0 and 'cansaco' not in sem: f['cansa_mais'] = f.get('cansa_mais', 0) + n['cansaco']      # (o fecho da luta cobra: habilidade.volta)
    if n.get('divida') and 'divida' not in sem: f['divida'] = f.get('divida', 0) + n['divida']                              # (e o ato.luta_fecha soma a dívida)
    if ((f.get('unicas') or {}).get(chave) or {}).get('v') == 'fundo': import veio; veio.deve(S, f, chave)      # (a equipe, veio) quem usou a FUNDA fica exposto quando este turno acabar


def da_luta(E, f):
    """(o gancho do ato.luta_fecha) os usos de luta cujo limite é do dia, da semana ou da saída voltam ao estado: os efeitos"""
    pid = f.get('id'); p = E['gente'].get(pid)
    if not p or not f.get('unica_usos'): return []
    c = {}
    for k, us in f['unica_usos'].items():
        x = tem(p, k, E)
        if not x or x[0]['dominio'] != 'luta' or not limites(x[2]): continue
        for por, q in limites(x[2]):
            j = _dia(E) if por in DESCANSO else janela(E, pid, por); m = _marcas(p).get(k)
            if j is None or por in PEDE_ALVO: continue
            livre = q - (m[1] if m and _mesma(por, m[0], j) else 0) if por not in DESCANSO else 1
            if min(us[0], livre) > 0: c[k] = [j, min(us[0], livre)]
    return [['pessoa', pid, 'marca.unicas', 'soma', c]] if c else []


# ---------- O QUE A MESA LÊ ----------
ROTULO = {      # o número dito curto (o resto se diz pelo vocabulário do catálogo)
    'acerto': 'acerto', 'acerto1': 'acerto no primeiro golpe', 'defesa': 'Defesa', 'dano': 'dano', 'coragem': 'coragem', 'resist': 'resistência', 'casas': 'até tantas casas', 'alvos': 'alvos', 'turnos': 'turnos', 'acao': 'ações',
    'folego_custa': 'fôlego', 'mana_custa': 'Mana', 'reacao': 'a reação', 'cansaco': 'cansaço', 'sono': 'sono', 'fome': 'fome', 'blocos': 'blocos', 'pv': 'do PV (preço)', 'prumo': 'prumo', 'dias': 'dias', 'golpe_livre': 'golpe livre', 'sangra': 'sangra',
    'cura_pct': 'do PV de volta', 'repouso_dias': 'dias de repouso', 'rastro': 'rastro', 'soma': 'no teste', 'preco': 'na parte que a loja paga', 'opiniao': 'opinião', 'exposto': 'exposto', 'atordoa': 'carga de cabeça', 'derruba': 'carga de pernas',
    'prende': 'preso', 'cd': 'o teste do outro', 'durabilidade': 'durabilidade', 'divida': 'dívida', 'materia_custa': 'da carga', 'protecao': 'proteção', 'ignora_protecao': 'da proteção ignorada', 'remate_solto': 'remate solto', 'le': 'lê', 'familia': 'contra', 'teste': 'testa'}
CALA = ('usos', 'por', 'a_cada_dias', 'descanso_dias', 'conta')      # o limite se diz à parte
PCT = ('cura_pct', 'preco', 'pv', 'pv_pct_fim', 'pv_abaixo', 'pv_abaixo_eu', 'pv_se_cai', 'pv_teto', 'ignora_protecao', 'pedagio', 'encontro', 'protecao', 'protecao_alvo')


def _pc(v, sinal=''): return f'{round(100 * v, 1):{sinal}g}'.replace('.', ',')      # (a equipe, veio) a fração em por cento: 0,15 é 15 (como sempre), e a metade de um preço de 5% é 2,5, e não 2


def _v(k, v):
    if isinstance(v, bool): return 'sim' if v else 'não'
    if isinstance(v, dict): return ', '.join(f'{q} de {b}' for b, q in v.items())
    if isinstance(v, (list, tuple)) and len(v) == 2 and isinstance(v[0], float) and isinstance(v[1], int): return f"{_pc(v[0])}% por {v[1]} rodada{'s' if v[1] > 1 else ''}"      # (um filete: [fração, rodadas])
    if isinstance(v, (list, tuple)): return ', '.join(str(x) for x in v)
    if k in PCT and isinstance(v, float): return f'{_pc(v, "+")}%' if v < 0 or k in ('preco', 'protecao') else f'{_pc(v)}%'
    if k == 'dano' and isinstance(v, (int, float)): return f'{_pc(v - 1, "+")}%'
    if isinstance(v, float): return f'{v:g}'.replace('.', ',')
    if isinstance(v, int) and k in ('acerto', 'acerto1', 'defesa', 'coragem', 'resist', 'soma', 'rastro', 'prumo', 'opiniao'): return f'{v:+d}'
    return str(v)


_SN = []
def _sim_ou_nao():
    """os números que são só sim ou não (no catálogo inteiro, nunca passam de 1): a mesa os diz sem o '1'"""
    if not _SN:
        mx = {}
        for o in U.HABS.values():
            for q in ('numeros', 'luta_numeros'):
                for d in (o.get(q) or {}).values():
                    for k, v in d.items(): mx[k] = max(mx.get(k, 0), abs(v) if isinstance(v, int) else 9)
        _SN.append({k for k, v in mx.items() if v <= 1 and not re.search(r'quant|unidades|blocos|dias|vezes', U.vocabulario().get(k, ''))})
    return _SN[0]


def numeros_dizem(n):
    """os números de um degrau em português: 'acerto +2 · Defesa −1 · turnos 2'"""
    voc = U.vocabulario(); out = []
    for k, v in n.items():
        if k == 'quem_bate': out.append(f'em quem o golpeia de perto: {numeros_dizem(v)}'); continue
        if v == 99 and k in ('turnos', 'casas'): out.append('até o fim da luta' if k == 'turnos' else 'a qualquer distância'); continue
        if k == 'opcoes': out.append('; '.join(f"{'um nome' if nome.isupper() else nome}: {numeros_dizem(e)}" for nome, e in v.items())); continue      # (a escolha da ordem: brasa, pedra ou luz)
        if v == 0 and '× isto' in voc.get(k, ''): out.append(voc[k].replace(' × isto', ': nenhuma')); continue      # (o que se multiplica por zero some: a pena do escuro)
        if k in CALA or v in (0, None, [], '') or v == {} or k == 'dano' and v == 1: continue
        t = ROTULO.get(k); d = voc.get(k, k)
        if t: out.append(f'{t} {_v(k, v)}'); continue
        t = re.split(r' \(|: |\. |; ', d)[0]                # a legenda do vocabulário, até o primeiro parêntese
        if isinstance(v, (int, float)) and v < 0 and 'a menos' in t: v = -v
        if isinstance(v, float) and abs(v) <= 1 and (d.startswith(('fração', 'a fração', 'até que fração', 'chance', 'que fração', 'o pedágio', 'a chance', 'dano a mais')) or k == 'dano_teto'): out.append(f'{t}: {_pc(v)}%'); continue
        out.append(t if v == 1 and k in _sim_ou_nao() else f'{t}: {_v(k, v)}')
    return ' · '.join(out).replace('-', '−')


def limite_diz(n):
    ls = limites(n); out = []
    if n.get('por') in ('luta', 'rodada'): out.append(f"{n.get('usos', 1)} por {n['por']}")
    for por, q in ls: out.append(f'a cada {q} dias' if por in DESCANSO else f"{q} {'por' if por not in ('de cada vez', 'vida', 'pessoa por dia') else ''} {dict(saida='saída', estacao='estação', vida='vez na vida', **{'pessoa por dia': 'por pessoa por dia'}).get(por, por)}".replace('  ', ' '))
    return ', '.join(out)


def _ordem_curta(o):
    s = (o.get('ordem') or '').split(';')[0].split(' (')[0].strip()
    return f'`{s}`' if s.startswith(('fazer ', 'oficio.py', 'cura.py', 'caca.py', 'encanto.py', 'alquimia.py', 'fala.py', 'viagem.py', 'magia_mundo.py', 'mercado.py', 'manha.py', 'classe.py', 'masmorra.py', 'estudo.py', 'comercio.py', 'dormir', 'ato.py')) else s


def veio_de(E, p):
    """(a equipe, veio) {a chave da única dele: o veio}, para os textos; None para quem não tem veio"""
    if (p.get('marca') or {}).get('veio_unica'): import veio; return veio.do(E, p)


def _nao_faz(o):
    _dominios()      # (os domínios enchem o PASSIVAS: sem eles, a primeira passiva da tela saía como não feita)
    return '' if o['quando'] == 'passiva' and (o['chave'] in TC.PASSIVA_LUTA or any(o['chave'] in g for g in PASSIVAS.values())) or feita(o['chave']) else ' [o motor ainda não faz]'


def diz(chave, degrau=None, curto=False, v=None):
    """o texto da mesa. curto: o nome, a ordem e o limite numa linha; inteiro: também o preço, o que faz e os números do degrau (sem degrau: os três)"""
    o = U.hab(chave)
    if not o: return f'não há a habilidade "{chave}"'
    if v and chave in v: import veio; return veio.diz(o, max(0, min(2, degrau or 0)), v[chave], curto)      # (a equipe, veio) v = {a chave da única dele: o veio}: os números e o preço são os dele
    g = 0 if degrau is None else max(0, min(2, degrau)); n = _grau(o, 'numeros', g); nf = _nao_faz(o)
    if o['quando'] == 'passiva': return f"{o['nome']}{nf}" + ('' if curto else f": {o['faz']}" + (f" Agora: {numeros_dizem(n)}." if degrau is not None and numeros_dizem(n) else ''))
    lim = limite_diz(n) or o['limite']
    if curto: return f"{o['nome']} ({_ordem_curta(o)}; {lim}){nf}"
    L = [f"{o['nome'].upper()}{nf}: {o['faz']}", f"  a ordem: {o['ordem']}" + (f" · dispara quando {o['gatilho']}" if o.get('gatilho') else ''), f"  o preço: {o['preco']} · o limite: {o['limite']}"]
    for i in ([g] if degrau is not None else (0, 1, 2)): L.append(f"  {'agora' if degrau is not None else 'na ' + TC.DEGRAUS[i]}: {limite_diz(_grau(o, 'numeros', i)) or 'sem conta'} · {numeros_dizem(_grau(o, 'numeros', i))}" + (f" · o remate de {o['remate']['caminho']}: {numeros_dizem(o['remate']['numeros'][GRAUS[i]])}" if o.get('remate') else ''))
    if o.get('luta_extra'): L.append(f"  na luta: {o['luta_extra']}")
    return '\n'.join(L)


def linhas_classe(habs, degrau=None, curto=False, v=None):
    """as linhas de uma lista de habilidades (da_classe): as que se usam, uma cada; as passivas, numa linha só"""
    at = [o for o in habs if o['quando'] != 'passiva']; ps = [o for o in habs if o['quando'] == 'passiva']
    return [diz(o['chave'], degrau, curto, v) for o in at] + (['sempre: ' + (' · ' if curto else '; ').join(diz(o['chave'], degrau, curto).rstrip('.') for o in ps) + ('' if curto else '.')] if ps else [])


def linhas(E, pid, so=None):
    """as linhas CURTAS da ficha e da MESA: a única (o nome, a ordem, o limite) e o que está gasto agora. so: só estas chaves (as de uma das duas classes)"""
    p = E['gente'][pid]; L = []; v = veio_de(E, p)
    for o, g, n, nl in de(p, E):
        if o['quando'] == 'passiva' or so is not None and o['chave'] not in so: continue
        m = _no_limite(E, pid, o, n, None) if not any(por in PEDE_ALVO or por in ('saida', 'viagem') for por, _ in limites(n)) else None
        L.append(diz(o['chave'], g, curto=True, v=v) + (f" — gasta: {m.split(': ', 1)[-1]}" if m else '') + __import__('catalogo').quando_volta(E, pid, o, n))      # (a equipe, catálogo) onde está pronta, e em quantos dias volta
    return L


def a_vista(p, E=None, nome=False):
    """o que se vê de fora em quem tem classe (a apresentação de quem se conhece): o nome da única e o que ela faz, sem número. nome: só o nome"""
    o = next((x[0] for x in de(p, E) if x[0]['quando'] != 'passiva'), None)
    return '' if not o else o['nome'] if nome else f"{o['nome']}: {o['faz'].split('. ')[0].rstrip('.')}."


def falta():
    """[(chave, nome, domínio, onde, o que falta)]: o que está escrito e ninguém faz ainda"""
    _dominios(); out = []; ps = {k for g in PASSIVAS.values() for k in g}
    for k, o in U.HABS.items():
        if o['quando'] == 'passiva':
            if k not in ps and k not in TC.PASSIVA_LUTA and not feita(k): out.append((k, o['nome'], o['dominio'], 'passiva', 'a passiva sem código'))
            continue
        if not feita(k): out.append((k, o['nome'], o['dominio'], onde_principal(k), 'sem código'))
        if o.get('luta_numeros') and o['dominio'] != 'luta' and not feita(k, 'luta'): out.append((k, o['nome'], 'luta', 'luta', 'o uso pequeno na luta sem código'))
    return out


def T_nome(s): import tabelas as T; return T.chave_nome(str(s))


def _pelo_nome(dito):
    """(o `ver`) a chave da classe, ou da habilidade, pelo NOME que a mesa mostra ("o Conjurador", "conjurador", "a Palavra na Boca"): o guia manda `unica.py ver CLASSE`, e só a chave servia. (a chave ou None, o nome parecido)"""
    import classe, difflib, estado, tabelas as T
    q = lambda s: ' '.join(x for i, x in enumerate(T.chave_nome(s).split()) if i or x not in ('o', 'a', 'os', 'as')); nomes = {q(f['nome']): k for k, f in classe.catalogo(estado.carrega()).items()}; habs = {q(o['nome']): k for k, o in U.HABS.items()}
    k = nomes.get(q(dito)) or habs.get(q(dito)); m = [] if k else difflib.get_close_matches(q(dito), list(nomes) + list(habs), 1, 0.7); return k, m[0] if m else ''


def main():
    a = sys.argv[1:]; c = a[0] if a else 'ver'
    if c == 'lista':
        for k, o in U.HABS.items():
            if len(a) < 2 or o['dominio'] == a[1]: print(f"{k} · {o['raridade']} · {o['nome_classe'] if o.get('nome_classe') else o['classe']}: {diz(k, None, True)}")
        return
    if c == 'falta':
        F = falta(); print(f'{len(F)} por fazer'); print('\n'.join(f'  {k} ({n}) · {d} · {q}' for k, n, d, _, q in F)); return
    if c == 'usa':
        import estado
        x = dict(y.split('=', 1) for y in a[2:] if '=' in y); E = estado.carrega(); pid = x.pop('quem', None) or estado.eu(E)
        if len(a) < 2: sys.exit('usa qual? `python3 unica.py ver` diz as suas')
        aqui = {T_nome(E['gente'][k]['nome']): k for k in sorted(E['gente'], reverse=True) if E['gente'][k]['estado'] == 'vivo' and E['gente'][k]['lugar'] == E['gente'][pid]['lugar']} if pid in E['gente'] else {}
        soltos = [y for y in a[2:] if '=' not in y]             # (o jogador de magia) em quem, pelo nome da tela: `usa emplastro brug`, `usa emplastro em Brug`, `alvo=Brug`
        if soltos and 'alvo' not in x and T_nome(soltos[-1]) in aqui: x['alvo'] = aqui[T_nome(soltos[-1])]; a = a[:2] + [y for y in a[2:] if y != soltos[-1] and y != 'em']
        elif x.get('alvo') and x['alvo'] not in E['gente'] and T_nome(x['alvo']) in aqui: x['alvo'] = aqui[T_nome(x['alvo'])]
        if not U.hab(_base(a[1])):                              # (o jogador de magia) o nome da tela, ou a palavra da ordem, das que ele tem
            dito = ' '.join(y for y in a[1:] if '=' not in y); minhas = [o['chave'] for o, *_ in de(E['gente'][pid], E) if o['quando'] != 'passiva']; k = _pelo_nome(dito)[0]
            a[1] = k if k and U.hab(k) else next((q for q in minhas if q.split('_')[0] == dito), None) or sys.exit(f'não há a habilidade "{dito}"' + (f' (as suas: {", ".join(U.hab(_base(q))["nome"] for q in minhas)})' if minhas else ''))
        t = usa(E, pid, a[1], **x); estado.grava(E); print(t); return
    if c != 'ver': sys.exit(__doc__)
    if len(a) > 1 and not a[1].startswith('quem='):
        if not TC.existe(a[1]) and not U.hab(a[1]):
            dito = ' '.join(y for y in a[1:] if '=' not in y); k, perto = _pelo_nome(dito); a[1] = k or sys.exit(f'não há a classe nem a habilidade "{dito}"' + (f' (quis dizer: {perto}?)' if perto else ''))
        sem = next((int(y[8:]) for y in a[2:] if y.startswith('semente=') and y[8:].isdigit()), None); hs = da_classe(a[1], semente=sem)      # (o trio e a da crônica saem da semente do mundo)
        if a[1] in U.HABS or '+' in a[1] and U.hab(a[1]): print(diz(a[1])); return
        print('\n'.join(linhas_classe(hs))); return
    import estado
    E = estado.carrega(); pid = a[1][5:] if len(a) > 1 else estado.eu(E)
    if pid not in E['gente']: sys.exit(estado.falta_pessoa(pid))
    xs = de(E['gente'][pid], E)
    if not xs: print(f"{E['gente'][pid]['nome']} não tem classe acesa: nenhuma única"); return
    print('\n'.join(linhas_classe([x[0] for x in xs], xs[0][1], v=veio_de(E, E['gente'][pid]))))


if __name__ == '__main__':
    sys.modules.setdefault('unica', sys.modules['__main__'])      # (os domínios importam `unica`: o mesmo módulo, o mesmo registro)
    main()
