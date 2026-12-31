#!/usr/bin/env python3
"""arvore.py — A ETAPA DOS RAMOS: A BUILD (REGRAS 37; os números: tabelas_arvore.py; as respostas do turno 42: 1c · 2a · 3b · 4a).

  python3 arvore.py ver [CAMINHO] [quem=ID]     as árvores (sem CAMINHO: o resumo de todas e os pontos; com CAMINHO: a árvore inteira, nó a nó)
  python3 arvore.py pontos [quem=ID]            os pontos: os livres (do nível) e os de cada árvore (da mão), gastos e por gastar; as vagas
  python3 arvore.py poe CHAVE [quem=ID]         compra o nó (confere tudo antes; a forquilha é para a vida: nada se desfaz)
  python3 arvore.py poe CHAVE mesmo             o nó que não serve com a arma de hoje pede esta confirmação (a árvore diz, antes, por que não serve)
  python3 arvore.py cruzamentos [quem=ID]       os cruzamentos e o que cada um pede

Os PONTOS (1c): até o nível 150, 1 ponto livre a cada 2 níveis; até o 300, 1 por nível; daí em diante, 2 (tabelas_arvore.FAIXAS); cada ponto de maestria num caminho dá 1 ponto só para a árvore dele. O nó gasta primeiro os da árvore, depois os livres;
o cruzamento gasta os livres. As VAGAS (3b): 4, e mais 1 a cada 25 níveis (15 do 150 ao 300, 10 depois); a habilidade que o nó dá ocupa vaga, o nó de número (o 'mod') não. REFAZER (4a): nunca."""
import sys
import tabelas as T
import tabelas_arvore as A
import tabelas_talento as TT
import tabelas_habilidades as TH


# ---------- o índice dos nós ----------
def _indice():
    I = {}
    for arv, a in A.ARVORES.items():
        for ri, r in enumerate(a['ramos']):
            for d, ns in r['nos'].items():
                for n in ns:
                    I[n['chave']] = dict(n, arvore=arv, ramo=ri, degrau=d, irmao=[x['chave'] for x in ns if x is not n], tipo='no')
            for d, n in (r.get('artes') or {}).items():      # (a etapa 310) a Arte do degrau: um nó a mais, sem forquilha
                I[n['chave']] = dict(n, arvore=arv, ramo=ri, degrau=d, irmao=[], tipo='no')
        s = a['selo']; I[s['chave']] = dict(s, arvore=arv, ramo=None, degrau='selo', irmao=[], tipo='selo')
    for c in A.CRUZAMENTOS:
        I[c['chave']] = dict(c, arvore=None, ramo=None, degrau='cruz', irmao=[], tipo='cruz')
    return I


NOS = _indice()
OFICIOS_SOMA = ('forja', 'couro', 'alquimia', 'encanto')


def familias(arv): return tuple(TT.MAOS.get(arv, ()))


def mao(p, arv):
    """a maestria no caminho (0 a 8): na árvore de arma, a maior mão entre as famílias dela"""
    m = p.get('maestria')
    if not isinstance(m, dict): return int(m or 0) if arv in TT.MAOS else 0
    if arv in TT.MAOS: return max([int(m.get(f, 0) or 0) for f in TT.MAOS[arv]] + [0])
    return int(m.get(arv, 0) or 0)


def tem(p): return [k for k in (p.get('arvore') or []) if k in NOS]


def nascenca(p):
    """(a etapa 310, a parte 7) os nós que a pessoa trouxe do berço (marca.nascenca.nos): contam no ramo como qualquer outro, e não gastam ponto"""
    m = p.get('marca'); n = m.get('nascenca') if isinstance(m, dict) else None
    return tuple(n.get('nos') or ()) if isinstance(n, dict) else ()


def custo(k):
    n = NOS[k]; return A.CUSTO[n['degrau']]


PROPRIA = False      # (variedade) o mundo aberto já recebeu a etapa? (o ponto `vagas` só recebe a pessoa, e sozinho não sabe calar)
def registra(E):      # (variedade)
    """(variedade) chamada por estado.carrega e pelo evento que põe o marco: a conta das vagas passa a saber em que mundo está"""
    global PROPRIA; PROPRIA = __import__('ganchos').vale(E)      # (variedade)


def _TP(): import tabelas_passivas; return tabelas_passivas      # (variedade)
def eh_passiva(k): import tabelas_habilidades as H; return H.HABILIDADES.get(k, {}).get('tipo') == 'passiva'      # (variedade)


def _conta(p):      # (variedade) (golpes, o que vale sempre): sem o marco, a conta de sempre e nenhuma passiva
    hb = p.get('habilidades') if isinstance(p.get('habilidades'), dict) else {}; g = n = 0
    for k, r in hb.items():
        if isinstance(r, dict) and (r.get('classe') or PROPRIA and r.get('fora')): continue
        if PROPRIA and eh_passiva(k): n += 1
        else: g += 1
    return g, n + (_TP().ocupam(p) if PROPRIA else 0)


def vagas(p, passiva=False):      # (variedade) · (turno 49) as faixas: os níveis altos dão mais
    if passiva: return _TP().vagas_passivas(p.get('nivel') or 1) + __import__('ganchos').soma('vagas', p, True) if PROPRIA else 0
    return A.vagas_do_nivel(p.get('nivel')) + (__import__('ganchos').soma('vagas', p, False) if PROPRIA else 0)


def habs_ocupam(p, passiva=False):      # (variedade) a passiva que não cabe na vaga própria ocupa vaga de golpe
    g, n = _conta(p); v = vagas(p, True); return min(n, v) if passiva else g + max(0, n - v)


def cabe(p, novas):      # (variedade) novas: chaves do catálogo, ou 'regra' e 'renda', uma por uma. None: cabe; senão o porquê
    g, n = _conta(p); a = sum(1 for k in novas if PROPRIA and (k in ('regra', 'renda') or eh_passiva(k))); g += len(novas) - a; n += a
    if g + max(0, n - vagas(p, True)) <= vagas(p): return None
    return f"{p.get('nome', 'a pessoa')} já guarda {habs_ocupam(p)} (cabem {vagas(p)})"


def pontos(p, sem=None):
    """{'livres': (dados, gastos), 'arvores': {arv: (da mão, gastos)}}; `sem`: um nó a tirar da conta (não usado: nada se desfaz)"""
    gasto = {}; cruz = 0; de_graca = nascenca(p)
    for k in tem(p):
        if k == sem or k in de_graca: continue              # (a etapa 310) o nó de nascença (a build) não gasta ponto
        n = NOS[k]
        if n['tipo'] == 'cruz': cruz += custo(k)
        else: gasto[n['arvore']] = gasto.get(n['arvore'], 0) + custo(k)
    arv = {a: (mao(p, a) * A.PONTO_MAO, gasto.get(a, 0)) for a in A.ARVORES}
    livres_gastos = cruz + sum(max(0, g - m) for m, g in arv.values())
    return dict(livres=(A.livres_do_nivel(p.get('nivel')), livres_gastos), arvores=arv)


def disponivel(p, arv=None):
    P = pontos(p); lv = P['livres'][0] - P['livres'][1]
    if arv is None: return lv
    m, g = P['arvores'][arv]; return max(0, m - g) + lv


def degrau_no_ramo(p, arv, ri):
    """o degrau mais alto que a pessoa tem no ramo (a Arte não conta: é escolha, não troca; o ramo sobe pelos nós de sempre)"""
    return max([NOS[k]['degrau'] for k in tem(p) if NOS[k]['arvore'] == arv and NOS[k]['ramo'] == ri and not NOS[k].get('arte')] + [0])


def degrau_na_arvore(p, arv):
    return max([NOS[k]['degrau'] for k in tem(p) if NOS[k]['arvore'] == arv and isinstance(NOS[k]['degrau'], int) and not NOS[k].get('arte')] + [0])


def recusa(p, k):
    """por que o nó não pode ser comprado (None: pode). Tudo conferido antes de gravar."""
    if k not in NOS: return f'não há o nó "{k}" (veja `arvore.py ver CAMINHO`)'
    n = NOS[k]; t = tem(p)
    if p.get('estado') != 'vivo': return f"{p['nome']} não está vivo"
    if k in t: return f"{p['nome']} já tem {n['nome']}"
    if n['tipo'] == 'no':
        arv, d = n['arvore'], n['degrau']
        fechado = [x for x in n['irmao'] if x in t]
        if fechado: return f"a forquilha já foi escolhida: {NOS[fechado[0]]['nome']} (a escolha é para a vida)"
        if d > 1 and degrau_no_ramo(p, arv, n['ramo']) < d - 1: return f"{n['nome']} pede o degrau {d - 1} do ramo {A.ARVORES[arv]['ramos'][n['ramo']]['nome']} antes"
        if mao(p, arv) < A.MAO_PEDE[d]: return f"{n['nome']} (degrau {d}) pede a mão {T.MAESTRIAS.get(A.MAO_PEDE[d], A.MAO_PEDE[d])} em {A.ARVORES[arv]['nome']} (tem {mao(p, arv)})"
        if k not in nascenca(p) and disponivel(p, arv) < custo(k): return f"faltam pontos: {n['nome']} custa {custo(k)}, há {disponivel(p, arv)} para {A.ARVORES[arv]['nome']}"
    elif n['tipo'] == 'selo':
        arv = n['arvore']; cheios = sum(1 for ri in range(3) if degrau_no_ramo(p, arv, ri) >= 4)
        if cheios < 2: return f"o selo {n['nome']} pede o degrau IV em dois ramos de {A.ARVORES[arv]['nome']} (tem {cheios})"
        if disponivel(p, arv) < custo(k): return f"faltam pontos: o selo custa {custo(k)}, há {disponivel(p, arv)}"
    else:
        for arv in n['arvores']:
            if degrau_na_arvore(p, arv) < 2: return f"o cruzamento {n['nome']} pede o degrau II em {A.ARVORES[arv]['nome']}"
        if disponivel(p) < custo(k): return f"faltam pontos livres: o cruzamento custa {custo(k)}, há {disponivel(p)}"
    hs = [e[1] for e in n['ef'] if e[0] == 'hab']
    hs = [h for h in hs if h not in __import__('evolui').so_caminho(p)]      # (a equipe, evolui) o nó da técnica que já virou trança é só caminho: ela não volta, e não pede vaga
    hb = p.get('habilidades') if isinstance(p.get('habilidades'), dict) else {}
    novas = [h for h in hs if h not in hb]
    if novas and habs_ocupam(p) + len(novas) > vagas(p):
        return f"{p['nome']} não tem vaga: {habs_ocupam(p)} de {vagas(p)} ({A.faixa_diz(p.get('nivel'))}; ou esquecer uma habilidade que não seja da árvore)"
    return None


def grau_do(k, hab):
    import tabelas_habilidades as H
    n = NOS[k]; d = n['degrau'] if isinstance(n['degrau'], int) else 4
    return A.GRAU_APELAO if H.apelao(hab) else A.GRAU_DO_DEGRAU[d]


def grau_na(p, k, hab):
    """(a equipe, acertos) o grau que o nó dá NESTA pessoa: o do degrau, até onde o talento dela no caminho da habilidade deixa (tranca, logo abaixo)"""
    return min(grau_do(k, hab), tranca(p, hab))


def marcas_do(k, hab):
    """(a equipe, acertos) as marcas que o nó soma a quem JÁ tem a habilidade: as do grau que ele daria (10, 30, 80, 200; o do apelão, 10). O ponto nunca se perde"""
    import tabelas_habilidades as H
    return H.MARCAS[max(1, grau_do(k, hab))]


def _grau(reg): return int((reg or {}).get('grau', 0) or 0) if isinstance(reg, dict) else int(reg or 0)


def _teto_talento(p, h):
    import talento, habilidade
    return TH.TETO_TALENTO.get(talento.grau(p, habilidade.caminho_hab(p, h))) if isinstance(p.get('maestria'), dict) else None


def teto_do_no(k, h):
    """(a equipe, catálogo) até onde o nó k leva a habilidade h de quem já a tem: um grau acima do que ele dá, e nunca além do Mestre (o Grão-Mestre é só do uso e do feito)"""
    return min(4, grau_do(k, h) + 1)


def grau_novo(p, k, h):
    """(a equipe, catálogo) o grau em que a habilidade h fica com o nó k: quem não a tem nasce no do degrau; quem já a tem SOBE UM GRAU (ou ao do degrau, se é mais), até o teto do nó e o do talento"""
    hb = p.get('habilidades') if isinstance(p.get('habilidades'), dict) else {}; g = grau_do(k, h)
    if h not in hb: return grau_na(p, k, h)
    a = _grau(hb[h]); tt = _teto_talento(p, h); t = teto_do_no(k, h) if tt is None else min(tt, teto_do_no(k, h))
    return max(a, min(t, max(g, a + 1)))


def maos_de_hoje(E, pid):
    """[(a família, "a lança")] do que a pessoa traz para bater hoje: a arma, a de reserva, o foco; sem nada, as mãos (só lê)"""
    import estado, itens
    eq = estado.pecas(E, pid); out = []
    for q in ('arma', 'arma2', 'foco'):
        it = eq.get(q); f = (it or {}).get('familia') or (it or {}).get('forma')
        if f: out.append((f, ('a ' if f in itens.FEMININAS + itens.FORMAS_FEM else 'o ') + f))
    return out or [('punho', 'as mãos')]


def nao_serve(E, pid, k):
    """(a equipe, catálogo) O NÓ QUE NÃO SERVE COM A ARMA DE HOJE: a frase que a árvore diz ao mostrar e antes de vender, ou '' (a conta é a da luta: a família que a técnica pede, a que a Riposta
    apara, e a da árvore, no nó de número)"""
    import estado
    n = NOS[k]; ms = maos_de_hoje(E, pid); fams = [f for f, _ in ms]; pede = []
    for e in n['ef']:
        if e[0] == 'hab':
            ar = TH.HABILIDADES[e[1]].get('armas')
            if e[1] == 'riposta':
                esc = estado.pecas(E, pid).get('escudo'); ok = any(f in TH.APARA or (esc and T.FAMILIAS.get(f, {}).get('maos') == 1) for f in fams); ar = tuple(TH.APARA) + ('uma arma de uma mão com escudo',)
            else: ok = ar is None or any(f in ar for f in fams)
        elif e[1] in A.GANCHOS_LUTA: ok = any(_vale(n, e[1], f, None) for f in fams); ar = [f for a in ([n['arvore']] if n['arvore'] else n['arvores']) if a in TT.MAOS for f in TT.MAOS[a]]
        else: ok = True
        if ok: return ''
        pede = [x for x in ar if x != 'punho'] or list(ar)
    return f"com a sua arma de hoje, {ms[0][1]}, este nó não serve: pede {', '.join(pede[:-1]) + ' ou ' + pede[-1] if len(pede) > 1 else pede[0]}" if pede else ''


def efeitos_poe(E, pid, k):
    """os efeitos do evento que compra o nó: o nó, e cada habilidade que ele dá (origem 'arvore', no grau do degrau; a que já existe sobe um grau, até o teto do nó, e dali em diante ganha as marcas dele)"""
    p = E['gente'][pid]; n = NOS[k]; ef = [['pessoa', pid, 'arvore', 'poe', k]]
    hb = p.get('habilidades') if isinstance(p.get('habilidades'), dict) else {}
    for e in n['ef']:
        if e[0] == 'hab' and e[1] in __import__('evolui').so_caminho(p): continue      # (a equipe, evolui) o nó da que virou trança é só caminho
        if e[0] != 'hab': continue
        g = grau_do(k, e[1])
        if e[1] not in hb: ef.append(['pessoa', pid, 'habilidade', 'aprende', dict(chave=e[1], origem='arvore', grau=g)])
        elif grau_novo(p, k, e[1]) > _grau(hb[e[1]]): ef.append(['pessoa', pid, 'habilidade', 'aprende', dict(chave=e[1], origem='arvore', grau=grau_novo(p, k, e[1]))])      # (a equipe, catálogo) a que já existe sobe um grau, até o teto do nó
        else: ef.append(['pessoa', pid, 'habilidade', 'aprende', dict(chave=e[1], origem='arvore', grau=_grau(hb[e[1]]), marcas=marcas_do(k, e[1]))])      # (a equipe, acertos) no teto do nó, as marcas dele somam às dela: o ponto nunca se perde
    return ef


def tranca(p, hab):
    """(a equipe, acertos) até que grau o talento desta pessoa, no caminho da habilidade, deixa a habilidade ir (o Negado, o Adepto; o Lerdo, o Mestre; os outros, o topo)"""
    import tabelas_habilidades as H, habilidade, talento
    return H.TETO_TALENTO.get(talento.grau(p, habilidade.caminho_hab(p, hab)), H.GM) if isinstance(p.get('maestria'), dict) else H.GM


def trancadas(p, ks):
    """(a equipe, acertos) a frase das habilidades destes nós que o talento da pessoa segura abaixo do grau do nó, ou '' (só quem tem o talento trancado a lê)"""
    import tabelas_habilidades as H
    if not p: return ''
    L = [(H.HABILIDADES[e[1]]['nome'], tranca(p, e[1]), grau_do(k, e[1])) for k in ks for e in NOS[k]['ef'] if e[0] == 'hab' and k not in tem(p) and e[1] not in (p.get('habilidades') or {}) and tranca(p, e[1]) < grau_do(k, e[1])]
    return f"o talento de {p['nome']} tranca: " + '; '.join(f"{n} nasce{'m' if n.split()[0].lower() in ('os', 'as') else ''} {H.GRAUS[t]}, e não {H.GRAUS[g]}" for n, t, g in L) if L else ''


def talento_visto(p, hab):
    """(a equipe, acertos) o talento desta pessoa no caminho da habilidade já apareceu à mesa? Antes disso só o Mestre sabe (10.6), e a tela não diz o que ele segura"""
    import habilidade, talento
    return talento.aparece(p, talento.caminho_de(habilidade.caminho_hab(p, hab)))


def tranca_diz(p, ks):
    """(a equipe, acertos) o que `trancadas` diz, dividido: o talento que já apareceu vai à mesa; o que ainda não apareceu é só do Mestre (10.6: "antes disso, só o Mestre sabe"), e a linha o diz (a árvore contava à mesa o talento escondido)"""
    if not p: return ''
    viu = {k: all(talento_visto(p, e[1]) for e in NOS[k]['ef'] if e[0] == 'hab') for k in ks}; a, b = (trancadas(p, [k for k in ks if viu[k] is v]) for v in (True, False))
    return '\n  '.join(x for x in (a, b and f'SÓ O MESTRE (este talento ainda não apareceu): {b}') if x)


def engole(p, ks):
    """(a equipe, acertos) os nós destes que o TETO do gancho (tabelas_arvore.TETO) engole nesta pessoa, no todo ou em parte: [(o nó, morto?, a frase)]. O nó é para a vida, e a tela prometia a quem já estava no teto
    um número que a conta não dá. `morto`: nada do que ele dá entra (e ele não dá habilidade)"""
    out = []
    for k in [k for k in ks if p and k not in tem(p) and not any(x in tem(p) for x in NOS[k].get('irmao') or ())]:
        n = NOS[k]; arvs = [n['arvore']] if n['arvore'] else list(n.get('arvores') or ()); q = dict(p, arvore=tem(p) + [k]); L = []; entra = any(e[0] == 'hab' for e in n['ef'])
        for e in [e for e in n['ef'] if e[0] == 'mod']:
            g = e[1]; ctx = [(TT.MAOS[a][0], a) if a in TT.MAOS else (None, a) for a in arvs]; soma = max(mod(q, g, f, a) - mod(p, g, f, a) for f, a in ctx); entra = entra or soma > 1e-9; T_ = A.TETO.get(g)
            v = lambda x: (f'{x * 100:g}%' if isinstance(T_, float) else f'{x:g}').replace('.', ',')
            if soma < e[2] - 1e-9: L.append(f"o máximo da build em {A.GANCHO_DIZ[g]} é +{v(T_)}, e ele " + (f'só soma +{v(round(soma, 4))}' if soma > 1e-9 else 'não soma mais nada'))
        if L: out.append((k, not entra, f"{n['nome']}: " + '; '.join(L)))
    return out


# ---------- o que os nós somam (os ganchos) ----------
def _vale(n, gancho, familia, oficio):
    """o nó vale aqui? (o de arma, só com a arma da família; o 'soma' e o 'prumo', só no ofício dele)"""
    arvs = [n['arvore']] if n['arvore'] else list(n.get('arvores') or ())
    if gancho in ('soma', 'prumo'):
        ofs = [a for a in arvs if a in OFICIOS_SOMA]
        return bool(ofs) and oficio in ofs
    if gancho in A.GANCHOS_LUTA and gancho not in A.GANCHOS_DO_CORPO:      # (a equipe, acertos) o PV é do corpo: vale com qualquer arma (o estado conta o PV máximo sem ver a arma)
        maos = [a for a in arvs if a in TT.MAOS]
        if maos: return familia is not None and any(familia in TT.MAOS[a] for a in maos)
    return True


def mod(p, gancho, familia=None, oficio=None):
    """a soma do gancho pelos nós da pessoa (no teto do gancho); 0 para quem não tem árvore"""
    if not p or not p.get('arvore'): return 0
    s = 0
    for k in tem(p):
        n = NOS[k]
        for e in n['ef']:
            if e[0] == 'mod' and e[1] == gancho and _vale(n, gancho, familia, oficio): s += e[2]
    t = A.TETO.get(gancho)
    return min(s, t) if t is not None else s


def prumo(p, oficio, prumo_antes, teto=5):
    """(o nó nunca morto) o prumo dos nós soma ao de antes; o que passa do teto vira CHEIO: devolve (prumo, cheios a mais)"""
    m = mod(p, 'prumo', oficio=oficio)
    if not m: return prumo_antes, 0
    tot = prumo_antes + m
    return min(teto, tot), max(0, tot - teto)


def pv_frac(p): return mod(p, 'pv')


DA_MAO = ('defesa', 'folego', 'ini', 'coragem', 'firmeza')      # os ganhos de luta dos nós de arma que não moram na própria arma (o acerto e o dano moram nela): valem com a arma da família na mão


def ficha(F, p):
    """a luta: o acerto e o dano por arma (da família da árvore), a Defesa, o PV, o fôlego, a iniciativa, a coragem, a Firmeza, a Mana e a Conjuração"""
    if not p.get('arvore'): return
    fam = lambda w: (((w or {}).get('item') or {}).get('familia'))
    for w in (F.get('arma'), F.get('arma2')):
        if not w: continue
        f = fam(w); w['acerto'] = w['acerto'] + mod(p, 'acerto', f)
        dn = mod(p, 'dano', f)
        if dn: w['mult'] = w['mult'] * (1 + dn)
    f0 = fam(F.get('arma'))
    F['def_fixa'] = F['def_fixa'] + mod(p, 'defesa', f0)
    pv = mod(p, 'pv')
    if pv:
        F['pvmax'] = int(F['pvmax'] * (1 + pv)); F['pv'] = min(p.get('pv', F['pvmax']), F['pvmax'])
    fo = mod(p, 'folego', f0)      # (a equipe, acertos) daqui para baixo, com a arma da mão: sem ela, o fôlego, a iniciativa, a coragem e a Firmeza das árvores de arma nunca valiam
    if fo: F['folmax'] += fo; F['fol'] = F['folmax']
    F['ini_mod'] = F.get('ini_mod', 0) + mod(p, 'ini', f0)
    cr = mod(p, 'coragem', f0)
    if cr: F['coragem'] = (F.get('coragem') or 0) + cr
    fz = mod(p, 'firmeza', f0)
    if fz: F['firmeza'] = F['firmeza'] + fz; F['firmeza0'] = F['firmeza0'] + fz
    mn = mod(p, 'mana') if p.get('mana_max') is None else 0      # (a equipe, acertos) quem vem do mundo já traz a Mana dos nós na máxima (estado.mana_max): só a pessoa gerada a soma aqui
    if mn and F.get('mana_max'):
        F['mana_max'] += mn
        if p.get('mana') is None: F['mana'] = F['mana_max']
    cj = mod(p, 'conjura')
    if cj: F['arv_conj'] = cj
    ws = [w for w in (F.get('arma'), F.get('arma2'), F.get('punho')) if w]; vs = [[mod(p, g, fam(w)) for g in DA_MAO] for w in ws]
    if ws and any(v != vs[0] for v in vs):                # OS GANHOS DA MÃO SEGUEM A ARMA: a ficha soma os da arma do começo (acima); cada arma leva os dela, e a luta acerta a diferença quando a da mão é outra (luta.da_mao)
        for w, v in zip(ws, vs): w['da_mao'] = v
        F['da_mao'] = list(vs[0]); F['da_mao_fol'] = vs[0][DA_MAO.index('folego')]


# ---------- a mesa ----------
def _hab_diz(p, k, h):
    """(a equipe, acertos e catálogo) o que o nó dá em habilidade A ESTA PESSOA: a nova nasce no grau dele; a que ela já tem sobe um grau; no teto do nó, ganha as marcas dele (o ponto nunca se perde)"""
    G = TH.GRAUS; hb = (p or {}).get('habilidades') if isinstance((p or {}).get('habilidades'), dict) else {}
    if p and k in tem(p): return 'já tomado'
    if p and h in hb:
        import habilidade
        a, b = _grau(hb[h]), grau_novo(p, k, h); r = dict(hb[h] if isinstance(hb[h], dict) else {}, origem='arvore')      # (o nó tomado passa a habilidade para a árvore: vale o teto dela)
        if b > a: return f"você já tem: sobe do {G[a]} ao {G[b]}"
        return f"você já tem, no {G[a]}: " + ('é o mais que você alcança nela, e o nó só abre o caminho de cima' if a >= habilidade.teto_de(p, h, r) else f"ganha {marcas_do(k, h)} marcas")
    return f"nasce {G[grau_na(p, k, h) if p and talento_visto(p, h) else grau_do(k, h)]}{' (o apelão)' if TH.apelao(h) else ''}; ocupa vaga"


def _ef_diz(n, p=None):
    out = []
    for e in n['ef']:
        if e[0] == 'hab':
            out.append(f"{TH.HABILIDADES[e[1]]['nome']} ({_hab_diz(p, n['chave'], e[1])})")
        else:
            v = e[2]; s = f"+{int(v * 100)}%" if isinstance(v, float) and v < 1 else f"+{v:g}"
            if e[1] == 'tratar': out.append(f"+{'meio dia' if v == .5 else f'{v:g} dia' + 's' * (v > 1)} de repouso às feridas de quem ele trata"); continue      # (a equipe, acertos) é meio dia, e não metade dos dias: a tela dizia "+50% de dias de repouso a menos"
            out.append(f"{s} de {A.GANCHO_DIZ[e[1]]}")
    return ', '.join(out) + (f" ({n['diz']})" if n.get('diz') else '')


ROMANO = {1: 'I', 2: 'II', 3: 'III', 4: 'IV'}


def linha(p):
    """a linha da MESA: os pontos e os nós"""
    P = pontos(p); lv = P['livres'][0] - P['livres'][1]
    por = [f"{A.ARVORES[a]['nome']} {m - g}" for a, (m, g) in P['arvores'].items() if m - g > 0]
    t = tem(p); nm = [NOS[k]['nome'] for k in t]
    nm = [f"{x} (d{A.ARVORES[NOS[k]['arvore']]['nome']})" if nm.count(x) > 1 and NOS[k]['arvore'] else x for k, x in zip(t, nm)]      # (a equipe, acertos) dois nós do mesmo nome, em duas árvores, se distinguem
    return (f"BUILD: {lv} {'ponto livre' if lv == 1 else 'pontos livres'}" + (f"; da mão: {', '.join(por)}" if por else '') + (' (`arvore.py ver CAMINHO` mostra, `arvore.py poe CHAVE` compra)' if lv > 0 or por else '') + f"; vagas {habs_ocupam(p)} de {vagas(p)}"      # (a revisão da etapa do Dia 310) saía "2 ponto(s) livre(s)" na MESA
            + (f"; nós: {', '.join(nm)}" if t else '; nenhum nó'))


def ver_arvore(p, arv, serve=lambda k: ''):
    a = A.ARVORES[arv]; t = set(tem(p)) if p else set(); L = [f"== {a['nome'].upper()} ==" + (f" (a sua mão: {mao(p, arv)}; pontos para ela: {disponivel(p, arv)})" if p else '')]
    fora = {n['chave']: s for r in a['ramos'] for n in [x for ns in r['nos'].values() for x in ns] + list((r.get('artes') or {}).values()) + [a['selo']] + [c for c in A.CRUZAMENTOS if arv in c['arvores']] if n['chave'] not in t for s in [serve(n['chave'])] if s}      # (a equipe, catálogo) o que não serve com a arma de hoje: a razão que se repete vai uma vez, no alto, e o nó leva só a marca
    muitas = [s for s in dict.fromkeys(fora.values()) if list(fora.values()).count(s) >= 3]; marca_ = lambda k, fim='': fim if k not in fora else ' ' + '*' * (muitas.index(fora[k]) + 1) + fim if fora[k] in muitas else fim + f"\n          ({fora[k]})"
    L += [f"  {'*' * (i + 1)} {s.replace('este nó não serve', 'os nós com esta marca não servem').replace('pede', 'pedem')}" for i, s in enumerate(muitas)]
    da = {k for k, n in NOS.items() if (n['arvore'] == arv or arv in (n.get('arvores') or ())) and k not in t and recusa(p, k) is None} if p else set()      # (o jogador de guerra) o que se compra agora: o quadradinho vazio era o mesmo no nó à mão e no que ainda pede o degrau de baixo, a vaga ou a mão
    if p: L.append(f"  ■ é seu · ▸ {'compra-se agora' if da else 'compra-se agora (nenhum)'} · □ ainda não: `arvore.py poe CHAVE` diz o que falta, sem gastar nada")
    for ri, r in enumerate(a['ramos']):
        L.append(f"  ramo {ri + 1}: {r['nome']}")
        for d, ns in r['nos'].items():
            for j, n in enumerate(ns):
                marca = '■' if n['chave'] in t else ('✗' if any(x['chave'] in t for x in ns if x is not n) else '▸' if n['chave'] in da else '□')
                fq = (' ou' if j == 0 and len(ns) > 1 else '') if len(ns) > 1 else ''
                L.append(f"    {marca} {ROMANO[d]:>3} {n['nome']} [{n['chave']}, {A.CUSTO[d]} pt, mão {T.MAESTRIAS.get(A.MAO_PEDE[d], A.MAO_PEDE[d])}]: {_ef_diz(n, p)}" + marca_(n['chave'], fq))
            if d in (r.get('artes') or {}):                  # (a etapa 310) a Arte do degrau: a mais, sem forquilha
                n = r['artes'][d]; h = TH.ARTES[n['ef'][0][1]]
                L.append(f"    {'■' if n['chave'] in t else '▸' if n['chave'] in da else '□'} {ROMANO[d]:>3} ARTE {n['nome']} [{n['chave']}, {A.CUSTO[d]} pt, mão {T.MAESTRIAS.get(A.MAO_PEDE[d], A.MAO_PEDE[d])}; paga {TH.arte_custo_diz(h)}]: {h['faz']} ({_hab_diz(p, n['chave'], n['ef'][0][1])})" + marca_(n['chave']))
    s = a['selo']; L.append(f"  {'■' if s['chave'] in t else '▸' if s['chave'] in da else '□'} SELO {s['nome']} [{s['chave']}, {A.CUSTO['selo']} pt; o IV em dois ramos]: {_ef_diz(s, p)}" + marca_(s['chave']))
    cz = [c for c in A.CRUZAMENTOS if arv in c['arvores']]
    m_ = lambda k: '■ ' if k in t else '▸ ' if k in da else '□ '      # (o conferente do catálogo) o cruzamento também diz se já é seu, se se compra agora, o que dá a esta pessoa e se serve com a arma de hoje
    if cz: L.append('  cruzamentos: ' + ' · '.join(f"{m_(c['chave']) if p else ''}{c['nome']} [{c['chave']}] (com {A.ARVORES[[x for x in c['arvores'] if x != arv][0]]['nome']}): {_ef_diz(c, p)}" + ('' if (s := fora.get(c['chave'])) is None else ' ' + '*' * (muitas.index(s) + 1) if s in muitas else f' ({s})') for c in cz))
    tr = tranca_diz(p, [k for k, n in NOS.items() if n['arvore'] == arv])      # (a equipe, acertos) o talento que tranca
    if tr: L.append('  ' + tr)
    L += [f'  no teto: {x[2]}' for x in engole(p, [k for k, n in NOS.items() if n['arvore'] == arv or arv in (n.get('arvores') or ())])]      # (a equipe, acertos) e o teto da build, que engole o número do nó
    return '\n'.join(L)


def _quem(E, args):
    import estado
    q = next((a.split('=', 1)[1] for a in args if a.startswith('quem=')), None) or estado.eu(E)
    if q is not None: estado.pessoa_dita(E, q)      # (a equipe, acertos) a pessoa que não existe: uma frase
    return q, E['gente'].get(q)


for _f in ('recusa', '_ef_diz', 'ver_arvore'): globals()[_f] = __import__('evolui').na_arvore(_f, globals()[_f])      # (a equipe, evolui) o nó da técnica que virou trança diz que é só caminho


if __name__ == '__main__':
    import estado
    a = sys.argv[1:]
    if not a or a[0] not in ('ver', 'pontos', 'poe', 'cruzamentos'): print(__doc__); sys.exit()
    a = __import__('sombra').palavras('arvore', [x for x in a if not x.startswith('quem=')], {}) + [x for x in a if x.startswith('quem=')]      # (o que sobra) a palavra e a opção que o comando não conhece recusam aqui: tabelas_palavras.py
    E = estado.carrega(); pid, p = _quem(E, a[1:]); resto = [x for x in a[1:] if not x.startswith('quem=')]
    if a[0] == 'ver':
        if resto:
            arv = next((x for x, y in A.ARVORES.items() if TH._liso(' '.join(resto)) in (TH._liso(x), TH._liso(y['nome']), TH._liso(y['nome'].split(' ', 1)[-1]))), resto[0])      # (o conferente do catálogo) "caca", "a forja": o nome sem acento, ou com o artigo
            if arv not in A.ARVORES: sys.exit(f'árvore desconhecida: "{arv}" (as 17: {", ".join(A.ARVORES)})')
            print(ver_arvore(p, arv, (lambda k: nao_serve(E, pid, k)) if p else (lambda k: '')))
        else:
            if p: print(linha(p))
            for arv, x in A.ARVORES.items(): print(f"  {arv}: {x['nome']} — " + ' · '.join(r['nome'] for r in x['ramos']) + (f" (mão {mao(p, arv)})" if p else ''))
    elif a[0] == 'pontos':
        if not p: sys.exit('não há personagem')
        P = pontos(p); print(linha(p)); print(f"  livres: {P['livres'][0]} do nível, {P['livres'][1]} gastos")
        for arv, (m, g) in P['arvores'].items():
            if m or g: print(f"  {A.ARVORES[arv]['nome']}: {m} da mão, {g} gastos")
    elif a[0] == 'cruzamentos':
        for c in A.CRUZAMENTOS: print(f"  {c['nome']} [{c['chave']}]: {' + '.join(A.ARVORES[x]['nome'] for x in c['arvores'])} (o degrau II nas duas; {A.CUSTO['cruz']} pt livres): {_ef_diz(c)}")
    elif a[0] == 'poe':
        no_teto = next((x for x in engole(p, resto[:1]) if x[1]), None) if resto and resto[0] in NOS and not recusa(p, resto[0]) else None
        if no_teto and 'mesmo' not in resto[1:]: sys.exit(f'{no_teto[2]}. O nó é para a vida: se quer assim mesmo (ele abre o caminho de cima), `arvore.py poe {resto[0]} mesmo`. Nada foi gravado.')      # (a equipe, acertos)
        if resto and resto[0] in NOS and tranca_diz(p, [resto[0]]): print(tranca_diz(p, [resto[0]]) + '.')      # (a equipe, acertos) antes do ponto
        if not resto: sys.exit('qual nó? `arvore.py poe CHAVE`')
        if not p: sys.exit('não há personagem')
        pid = estado.pessoa_dita(E, pid); k = resto[0]; r = recusa(p, k)
        if r: sys.exit(f'recusado: {r}. Nada foi gravado.')
        ns = nao_serve(E, pid, k)      # (a equipe, catálogo) a escolha é para a vida: o que não serve hoje se diz ANTES, e a compra pede a confirmação
        if ns and 'mesmo' not in resto[1:]: sys.exit(f"{NOS[k]['nome']}: {ns}. A escolha é para a vida: se quer assim mesmo (vai trocar de arma), `arvore.py poe {k} mesmo`. Nada foi gravado.")
        import habilidade; diz = _ef_diz(NOS[k], p); velhas = [e[1] for e in NOS[k]['ef'] if e[0] == 'hab' and e[1] in (p.get('habilidades') or {})]      # (a equipe, acertos) a fala é a de antes da compra; a que ele já tinha pode subir de grau agora
        estado.aplica(E, 'arvore', efeitos_poe(E, pid, k), onde=p.get('lugar'), quem=[pid], texto=f"{p['nome']} toma {NOS[k]['nome']}"); subiu = [l for h in velhas for l in habilidade.sobe(E, pid, h)]; estado.grava(E)
        E = estado.carrega(); p = E['gente'][pid]
        print(f"{p['nome']} toma {NOS[k]['nome']}: {diz}." + (f" ({ns}.)" if ns else ''))
        for h in velhas: print(f"  {habilidade.Nome(h)}: {habilidade.grau_diz(habilidade.grau_de(p['habilidades'][h]))}, {habilidade.falta_para(E, pid, h) or 'pode subir'}.")
        for l in subiu: print('  ' + l)
        print(linha(p))
