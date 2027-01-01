#!/usr/bin/env python3
"""elementos_var.py: MOTOR 10, A ETAPA DA VARIEDADE, ÁREA 7, parte 2: CORTAR A PALAVRA, OS 27 FEITIÇOS, O RESTO DA MAGIA FORTE, O QUE SE FORJA CONTRA MAGIA, O SEGUNDO USO DO TRUQUE.
O desenho: projeto/etapa_variedade/areas/07_magia.md (§6 a §9, §11). As regras escritas: projeto/etapa_variedade/regras/07_magia_var.md. Os números: tabelas_elementos_var.py.
O principal da área é o elementos.py: ele importa este módulo, chama o `registra` daqui e manda para cá os comandos `resto`, `bate`, `fecha`, `rastro`, `outro`, `peca`.

NA LUTA (só com S['var']; tudo em JSON):
  S['el']: vento 'A'|'B' (para que lado sopra) e `redea` [quem, até, tiros que o vento já levou] · surda [[x, casas, última rodada, só_palavra]] · dobra [a, b, até] · raiz [[x, casas, até]] · parede [[x, golpes]] · risco [[x, até, quem, cat, vezes, fm]] (um só)
           sopro [x, até, quem, cat] · trov [quem, até, cat, vezes, fm, raios que já caíram] · voz 'A'|'B'|'AB' (o lado que já falou por dentro de alguém) · leu (os rostos já se leram) · finco [x, quem] · prato [quem, até] · resto {nome: {essência: n}} · casa [ids] · viu [páginas] · respondeu [feitiços a que o jogador respondeu certo]
           meio {quem: o feitiço dele que o prego do outro lado estragou: sai pela metade}
  no lutador: el_olha [alvo, até o turno N, 'tudo'|'', PV de então] · el_tent (cortes já tentados contra ele) · el_corte_r · el_viu [feitiços que mostrou] · el_aposta [pct, turno, quem] · el_reza [salvos], el_reza1 (a reza que só segura uma queda) · el_carr [quem, até]
           el_deve (a hora que ele tomou) · el_escudo (o escudo que largou) · el_costas [de quem, até] · el_ferr (1, ou meio) · el_sino (até) · el_mot (por que luta) · el_sin (alguém leu o sinal) · el_imune (o líder já sabe) · el_ouviu [quem lhe falou por dentro, mudou de lado?] · el_agua (a enxurrada já o pegou) · el_vento (o turno em que já venceu o vento) · el_sombra (já lhe saíram pelas costas) · el_salgou (o turno em que já pagou o sal) · el_chumbo (até que rodada o amigo leva o peso) · el_baque (um golpe pesado já lhe abriu a guarda) · el_pregos, el_cheios
As ordens daqui: cortar, espreitar, prego, largar ferro, largar escudo, fincar arma, apagar risco, arrancar carrapicho, derrubar parede, contornar parede, queimar raiz, pano na cara, beber veneno, parar de rezar.
Fora da luta: magia_cena chama FAZ_F (os feitiços de fora) e outro(E, pid, truque, alvo, op)."""
import math, re, sys, zlib
import ganchos as G, tabelas as T, tabelas_essencias as TS, tabelas_elementos_var as V

O = 45                      # a ordem destes ganchos: antes dos da 2, 3 e 6
N = V.NOVOS_EL
ACAO = 'el'                 # as tuplas de ação daqui: ('el', verbo, alvo)


def _L(): import luta; return luta
def _M(): import magia; return magia
def _TM(): import tabelas_magia; return tabelas_magia
def _H(): import habilidade; return habilidade
def _R(): import reacoes; return reacoes
def _E():
    """o módulo principal da área (None enquanto ele não existe)"""
    try: import elementos
    except ModuleNotFoundError as e:
        if e.name != 'elementos': raise
        return None
    return elementos


def _el(S): return S.setdefault('el', {})
def _olha(S, k): return (S.get('el') or {}).get(k)
def _g(e, t): return _M()._gen(e, t)
def _s(n): return '' if n == 1 else 's'
def _outro(l): return 'B' if l == 'A' else 'A'
def _vivos(S): return [f for f in S['L'] if f['estado'] == 'pe']
def _vale(q, S): return q is not None and q >= S['r']


def ess(k):
    """a essência que decide o feitiço k (a dos novos; a dos de sempre, na tabela da outra parte), ou None"""
    if k in N: return N[k]['ess']
    try: import tabelas_elementos as TL
    except ModuleNotFoundError: return None
    return TL.FEITICO_ESS.get(T.FEITICOS.get(k, {}).get('base') or k)


# ---------- entrar e sair das tabelas do motor ----------
ROLA_CENA = {'carrapicho': 'Se falhar, a pessoa sente o espinho, e guarda (opinião −3).', 'ferida-trocada': 'Rola só contra quem perde com a troca e não quer: se falhar, ele sente (opinião −5).'}      # os de cena que rolam, e o que custa falhar


def registra(E):
    """no mundo com o marco (e no banco), os 27 entram nas tabelas do motor; no outro, saem. Pode rodar quantas vezes quiser"""
    import tabelas_magia as TM, agora, magia_cena
    liga = G.vale(E)
    for k, d in N.items():
        F, Lu = 'F' in d['onde'], 'L' in d['onde']
        if liga:
            T.FEITICOS[k] = dict(de=d['trad'], grau=d['grau'], mana=d['mana'], fora=F and not Lu, nome=d['nome'].lower(), var=True)
            TM.FEITICOS[k] = dict(tipo='var' if Lu else 'rito', alc=d['alc'], dur=d['dur'], **({'sem_livre': True} if k == 'sombra-a-sombra' or k in V.SOLTAS else {}), **({'acoes': V.ACOES[k]} if k in V.ACOES else {}), **({'longo': 0} if d['grau'] == 3 or k in V.NA_HORA else {}))
            agora.FEITICO_FAZ[k] = V.FAZ[k]
            if k in ROLA_CENA: magia_cena.ROLA[k] = ROLA_CENA[k]
            if F: magia_cena.FAZ[k] = _cena; TM.TF.CENA[k] = dict(var=True); TM.TF.FAZ_CENA[k] = V.FAZ[k]
        else:
            T.FEITICOS.pop(k, None) if T.FEITICOS.get(k, {}).get('var') else None
            TM.FEITICOS.pop(k, None) if TM.FEITICOS.get(k, {}).get('tipo') in ('var', 'rito') else None
            agora.FEITICO_FAZ.pop(k, None); magia_cena.FAZ.pop(k, None); magia_cena.ROLA.pop(k, None); TM.TF.CENA.pop(k, None); TM.TF.FAZ_CENA.pop(k, None)


# ---------- as contas da luta ----------
def surdo(S, x, palavra=False):
    m = _E()
    if m and hasattr(m, 'surdo'): return bool(m.surdo(S, x, palavra))
    return any(abs(z[0] - x) <= z[1] and z[2] >= S['r'] and (palavra or not z[3]) for z in _olha(S, 'surda') or ())


def preso_na_raiz(S, x): return any(abs(z[0] - x) <= z[1] and z[2] >= S['r'] for z in _olha(S, 'raiz') or ())      # elementos.fechado(S, casa) lê a mesma lista


def pode_ir(S, f, casa):
    """o porquê de f não saltar para a casa (None: pode). A casa de onde sai e a de chegada"""
    m = _E()
    if m is None and (preso_na_raiz(S, f['x']) or preso_na_raiz(S, casa)): return 'a raiz prende: ali ninguém salta'
    return _R().pode_saltar(S, f, casa)


def _ceu_aberto(S):
    c = _olha(S, 'chao'); c = c.get('k') if isinstance(c, dict) else c
    return not S.get('masmorra') and not S['lugar'].get('teto') and c not in ('caverna', 'oficina', 'santuário')


def _escuro(S): return 'escuro' in S['tempo']
def _com_luz(S, e): return 'tocha' in (e.get('rx_leva') or ()) or bool((e.get('est') or {}).get('acesa'))
def _agua(S):
    c = _olha(S, 'chao'); c = c.get('k') if isinstance(c, dict) else c
    return any(x in S['tempo'] for x in ('chuva', 'água', 'neve')) or c in ('brejo', 'rio', 'neve')


def _muro(S, a, b):
    """a casa da parede que está entre as duas casas, ou None"""
    lo, hi = min(a, b), max(a, b)
    return next((p[0] for p in _olha(S, 'parede') or () if lo < p[0] < hi), None)


def deste_lado(S, f, ini):
    """os inimigos a que a palavra de f chega sem bater na parede; todos, se a parede os esconde todos"""
    return [e for e in ini if _muro(S, f['x'], e['x']) is None] or ini
def _ve(S, f, e): return _muro(S, f['x'], e['x']) is None and not (f.get('est') or {}).get('cego')


def _sai_do_ferro(S, e):
    """o que há de duro em e: (placa?, escudo, carapaça ou osso)"""
    mat = {p.get('material') for p in e['partes'].values()}
    return 'placa' in mat or bool(e.get('escudo') and _L().inteiro(S, e['escudo']['item'])) or any(t in (e.get('tracos') or ()) for t in ('couraça', 'casco', 'carapaça')) or (_M().sem_vida(e) and 'esquel' in T.chave_nome(e['nome']))


def metal(S, e):
    """quanto ferro e leva agora (a trovoada): placa 3, malha 2; malho ou maça de duas mãos 2, outra arma de metal 1; escudo de ferro 1"""
    if e.get('bicho'): return 0
    M = V.METAL; L = _L(); n = max([M.get(p.get('material'), 0) for p in e['partes'].values()] + [0]); w = e['arma'] if not e['sem_arma'] else None
    if w and not w['distancia']:
        it = S['itens'].get(w['item']) or {}; fam = it.get('familia') or ''
        if fam and fam != 'punho' and it.get('nome') != 'as mãos' and not e.get('foco'): n += M['malho'] if w.get('golpe') == 'impacto' and T.FAMILIAS.get(fam, {}).get('maos') == 2 else M['arma']
    if e.get('escudo') and L.inteiro(S, e['escudo']['item']) and (S['itens'].get(e['escudo']['item']) or {}).get('material') not in ('madeira', 'couro', 'osso'): n += M['escudo']
    return n


def _maos(f, trad): return f.get('maestria', 0) if f.get('bicho') else (f.get('m_trad') or {}).get(trad, 0)
def _pag(S, k):
    v = _el(S).setdefault('viu', [])
    if k not in v: v.append(k)


# ---------- CORTAR A PALAVRA (§6) ----------
def chave(f, k):
    """a chave que f tem para cortar k: (o feitiço dele, é o mesmo?), ou None. Truque não abre nada; seta, juízo e espinho só os corta quem os sabe"""
    b = lambda x: T.FEITICOS.get(x, {}).get('base') or x
    meus = [x for x in f.get('feiticos') or () if x not in T.TRUQUES and T.FEITICOS.get(x, {}).get('grau', 0) >= 1]
    y = next((x for x in meus if b(x) == b(k)), None)
    if y: return y, True
    if b(k) in V.SO_ELE: return None
    e = ess(k); op = TS.OPOSTA.get(e) if e else None
    y = max((x for x in meus if op and b(x) not in V.SO_ELE and ess(x) == op), key=lambda x: _maos(f, _M().trad_de(f, x)), default=None)
    return (y, False) if y else None


def conta_corte(S, f, a, k, tudo=False):
    """(o que soma no dado, contra quanto, a Mana)"""
    C = V.CORTE; M = _M(); g = T.FEITICOS[k]['grau']
    ch = (None, False) if tudo else chave(f, k)
    if ch is None: return None
    tr = 'arcano' if tudo else M.trad_de(f, ch[0]); dc = max(-1, min(1, M.foco(S, f, tr)[0] - M.foco(S, a, M.trad_de(a, k))[0]))
    return f['vontade_b'] + _maos(f, tr) + (C['sabe'] if ch[1] or tudo else 0) + C['foco'] * dc, C['base'] + C['grau'] * g + _maos(a, M.trad_de(a, k)) + C['tentou'] * a.get('el_tent', 0), 0 if tudo else g + 1


def chance_corte(S, f, a, k, tudo=False):
    c = conta_corte(S, f, a, k, tudo); return T.chance_teste(c[1] - c[0]) if c else 0


def _nao_corta(S, f, a, k, tudo=False):
    """o porquê de f não cortar k de a agora, ou None"""
    c = conta_corte(S, f, a, k, tudo)
    if c is None: return 'você não conhece essa palavra'
    if f.get('mana', 0) < c[2]: return f"falta Mana: cortar custa {c[2]}, e {f['nome']} tem {f.get('mana', 0)}"
    if f.get('el_corte_r') == S['r'] and not tudo: return 'só um corte por rodada'
    if _L().dist(f, a) > V.CORTE['casas']: return f"{a['nome']} está longe: a palavra se corta até {V.CORTE['casas']} casas"
    if not _ve(S, f, a): return f"{f['nome']} não vê a boca de {a['nome']}"
    if surdo(S, f['x'], True): return 'aqui a voz não pega em nada'
    if (f.get('est') or {}).get('mudo') or _R().esta(S, f, 'calado'): return f"{f['nome']} está sem voz"
    return None


def na_boca(S, f, k):
    """(magia.dito) o que a mesa diz no lugar do nome de k, que f tem na boca e ninguém deste lado sabe nem viu; None: pode dizer o nome"""
    return 'uma palavra que você não conhece' if k in N and f['lado'] != 'A' and not _fala_luta(S, k) else None


def _ess_corte(f, k, tudo=False): return ess(chave(f, k)[0]) if not tudo and chave(f, k) else 'vazio'
def _corta(S, f, a, k, tudo=False):
    """o dado do corte: True se o feitiço não sai"""
    L, M = _L(), _M(); bon, contra, q = conta_corte(S, f, a, k, tudo); f['mana'] = max(0, f.get('mana', 0) - q); f['el_corte_r'] = S['r']
    t = sum(L.d20x()) + sum(L.d20x()) + bon; a['el_tent'] = a.get('el_tent', 0) + 1; M.conta(S, 'el_cortes'); _pag(S, 'corte')
    deu = t >= contra; L.diz(S, f"  {f['nome']} corta a palavra de {a['nome']} ({M.dito(S, a, k)}): {L._n(t)} contra {contra}, " + ('CORTOU' if deu else 'não alcança') + (f" ({q} de Mana)" if q else ''))
    if deu: M.conta(S, 'el_cortou'); T.FEITICOS[k]['grau'] >= 3 and _soma_resto(S, f, _ess_corte(f, k, tudo), V.RESTO['corte'])
    elif not tudo and t <= contra - V.CORTE['engasga'] and _R().poe(S, f, 'calado', 1, a['nome']): L.diz(S, f"    a palavra dele volta, e {f['nome']} engasga")
    return deu


def _prende_chefe(S, a):
    """contra chefe, o segundo corte que dá certo só atrasa um turno"""
    if not _L()._chefe(a): return False
    a['el_cort'] = a.get('el_cort', 0) + 1
    return a['el_cort'] > 1


def _olhando(S, f):
    """quem f espreita agora, ou None (o olho baixou: venceu, ou ele apanhou)"""
    q = f.get('el_olha')
    if not q: return None
    if f['estado'] != 'pe' or f.get('turnos_n', 0) > q[1] or q[3] - f['pv'] >= f['pvmax'] * V.CORTE['fere']: f.pop('el_olha', None); return None
    return q


@G.em('luta.vai_lancar', O)
def _vai_lancar(S, f, k, alvo):
    """a espreita e o prego do outro lado, na ordem da iniciativa, um por feitiço; e o que a própria espreita da contra-palavra cala"""
    L, M = _L(), _M(); q = _olhando(S, f); _sem_meio(S, f)
    if q and q[2] == 'tudo' and k != 'contra-palavra' and T.FEITICOS.get(k, {}).get('grau', 0) >= 2: f.pop('el_olha'); L.diz(S, f"  {f['nome']} fala alto, e perde a palavra contrária que guardava")
    if surdo(S, f['x'], True) and _E() is None: return 'a palavra não pega em nada aqui'
    if f.get('el_reza') is not None: return 'está rezando'
    if T.FEITICOS.get(k, {}).get('grau', 0) < 1: return None
    for o in sorted(L.inimigos(S, f), key=lambda o: (-o.get('ini', 0), o['nome'])):
        q = _olhando(S, o)
        if q and q[0] == f['nome']:
            if q[2] == 'prego':
                if L.dist(o, f) > V.PREGO['casas'] or not _ve(S, o, f): continue
                o.pop('el_olha'); g = T.FEITICOS[k]['grau']; M.conta(S, 'el_pregos')
                if g > V.PREGO['ate']: _el(S).setdefault('meio', {})[f['nome']] = k; L.diz(S, f"  o prego de {o['nome']} estala na mão: a palavra era grande demais, e sai pela metade"); o['el_pregos'] = o['el_pregos'][1:]; return None
                iid = o['el_pregos'].pop(0); o.setdefault('el_cheios', []).append([iid, ess(k) or 'vazio']); L.diz(S, f"  o prego de {o['nome']} bebe a palavra, e escurece")
                return f"o ferro na mão de {o['nome']} a bebeu"
            if _nao_corta(S, o, f, k, q[2] == 'tudo'): continue
            if q[2] != 'tudo': o.pop('el_olha')
            if _corta(S, o, f, k, q[2] == 'tudo'):
                if q[2] == 'tudo': _volta_na_boca(S, o, f, k)
                _prende_chefe(S, f); return f"{o['nome']} cortou a palavra"
            return None
    return None


def _volta_na_boca(S, o, f, k):
    L = _L(); q = min(f['pv'] - 1, max(1, int(f['pvmax'] * min(V.VOLTA['teto'], V.VOLTA['grau'] * T.FEITICOS[k]['grau']) * (V.VOLTA['chefe'] if L._chefe(f) else 1))))
    if q > 0: f['pv'] -= q; S['dano_r'] += q / f['pvmax']; L.diz(S, f"    a palavra volta na boca de {f['nome']} (−{q}: {f['pv']}/{f['pvmax']})")


# ---------- O PREGO QUE ESTALOU: o feitiço de grau 4 e 5 sai pela metade ----------
def _pela_metade(S, f, k): return bool(f) and (_olha(S, 'meio') or {}).get(f['nome']) == k
def _sem_meio(S, f):
    """a marca vale para um feitiço só, também o que se canaliza: sai com ele, ou com o próximo que esta boca disser"""
    m = _olha(S, 'meio')
    if m and m.pop(f['nome'], None) is not None and not m: _el(S).pop('meio')


def ao_meio(S, f, k, sp):
    """(magia.resolve) a ficha do feitiço pela metade: o prazo, o PV que devolve a quem está de pé, os bichos que chama. O dano sai na conta (luta.feitico) e a cura também (luta.cura); a hora parada para só a
    metade mais perto, sem o turno a mais; quem volta do chão volta com metade do PV, e o velho do ermo vem com metade do dele"""
    if not _pela_metade(S, f, k): return sp
    q = dict(sp, meio=True)
    if isinstance(sp.get('dur'), int) and 0 < sp['dur'] < 90: q['dur'] = max(1, sp['dur'] // 2)
    if sp.get('de_pe'): q['de_pe'] = sp['de_pe'] / 2
    if sp.get('bichos'): q['bichos'] = max(1, sp['bichos'] // 2)
    if sp.get('mais'): q['mais'] = 0
    return q


def metade(S, f, xs):
    """a metade (para cima) destes corpos que está mais perto de f"""
    xs = sorted([x for x in xs if x is not f and x['estado'] in ('pe', 'caido')], key=lambda x: (_L().dist(f, x), x['nome'])); return xs[:(len(xs) + 1) // 2]


@G.em('luta.feitico', 96)
def _meio_dano(dano, S, a, e, k, el): return dano / 2 if _olha(S, 'meio') and _pela_metade(S, a, k) else dano


@G.em('luta.lancou', O)
def _lancou(S, f, k, alvo):
    _sem_meio(S, f); v = f.setdefault('el_viu', [])
    if k not in v: v.append(k)
    if k in V.SOLTAS and f.get('el_palavra') != f.get('turnos_n'): f['el_palavra'] = f.get('turnos_n'); f['_uni_mais'] = f.get('_uni_mais', 0) + 1      # é uma palavra só: a ação volta, uma vez por turno
    q = S.pop('_lanca', None); g = T.FEITICOS.get(k, {}).get('grau', 0)
    t = (_TM().FEITICOS.get(k) or {}).get('tipo')
    if t in ('escudo', 'bencao', 'guarda', 'seiva'):
        d = f.setdefault('el_dei', []); e = _TM().FEITICOS[k].get('poe') or dict(escudo='guardado', bencao='benzido', guarda='guarda', seiva='seiva')[t]
        if e not in d: d.append(e)
    m = _E()
    if q and q.get('fonte') is None and (n := _resto_de(S, f, k, bool(q.get('forcado')))): _soma_resto(S, f, ess(k), n)


def _soma_resto(S, f, e, n):
    if not e or not f.get('id'): return
    r = _el(S).setdefault('resto', {}).setdefault(f['nome'], {}); r[e] = r.get(e, 0) + n


# ---------- as ordens ----------
def _acha(S, nm, gente=None): return _L()._quem_e(gente if gente is not None else [x for x in S['L'] if x['estado'] == 'pe'], nm) if nm else None


def _poe_ordem(S, f, ac, txt, sempre=False):
    S['ordens'][f['nome']] = dict(acao='var', ac=list(ac), diz=txt, **({'sempre': True} if sempre else {})); return ''


@G.em('luta.ordem', O)
def _ordem(S, f, txt):
    L, M = _L(), _M(); p = txt.split()
    if not p: return None
    c = T.chave_nome(p[0]); r = ' '.join(p[1:]); rc = T.chave_nome(r)
    if c == 'lancar': return _ordem_lancar(S, f, p[1:])
    if c in ('cortar', 'corta', 'espreitar', 'espreita', 'prego'):
        nm = re.sub(r'^em ', '', r); a = _acha(S, nm, L.inimigos(S, f))
        if a is None:
            if c.startswith('corta'): return None                 # `cortar corda` é de outro módulo
            if c == 'prego' and not f.get('el_pregos') and not f.get('el_cheios'): return None
            sys.exit(f"{c} quem? Do outro lado, de pé: {', '.join(x['nome'] for x in L.inimigos(S, f)) or 'ninguém'}")
        if c == 'prego':
            if (pq := _nao_prega(S, f, a)): sys.exit(pq)
            return _poe_ordem(S, f, (ACAO, 'prego', a['nome']), f"prego em {a['nome']}")
        if c.startswith('corta'):
            if not a.get('canaliza'): sys.exit(f"{a['nome']} não está com palavra nenhuma na boca: `espreitar {a['nome']}` espera a próxima")
            if (pq := _nao_corta(S, f, a, a['canaliza']['nome'])): sys.exit(pq + '. Nada se gasta')
            return _poe_ordem(S, f, (ACAO, 'corta', a['nome']), f"cortar {a['nome']}")
        if not any(T.FEITICOS.get(x, {}).get('grau', 0) >= 1 and x not in T.TRUQUES for x in f.get('feiticos') or ()): sys.exit(f"{f['nome']} não tem palavra com que cortar a de ninguém")
        if f.get('mana', 0) < 2: sys.exit(f"{f['nome']} não tem Mana para cortar nada ({f.get('mana', 0)})")
        if L.dist(f, a) > V.CORTE['casas'] or not _ve(S, f, a): sys.exit(f"{f['nome']} não vê a boca de {a['nome']} daqui")
        return _poe_ordem(S, f, (ACAO, 'olha', a['nome']), f"espreitar {a['nome']}")
    v = next((v for v, (pal, _, _) in VERBOS.items() if T.chave_nome(txt) == T.chave_nome(pal) or v == 'pano' and rc.startswith('na cara') or v == 'raiz' and c == 'queimar' and rc.startswith('raiz')), None)
    if v is None: return None
    pq = VERBOS[v][1](S, f)
    if pq is None: return None if v in ('largar', 'escudo', 'fincar', 'veneno') else sys.exit(f"não há por que {VERBOS[v][0]} agora")
    if pq: sys.exit(pq)
    if v == 'levanta': S['ordens'].pop(f['nome'], None); _acaba_reza(S, f, 'levanta-se'); return f"{f['nome']} se levanta."
    return _poe_ordem(S, f, (ACAO, v, None), VERBOS[v][0])


def _nao_prega(S, f, a):
    """o porquê de o prego não ir em a agora, ou None. O vazio espreita; o cheio se atira"""
    L = _L()
    if not f.get('el_pregos') and not f.get('el_cheios'): return f"{f['nome']} não leva prego cego"
    if f.get('el_pregou'): return 'a mão ainda formiga: um prego por pessoa, por luta'
    if L.dist(f, a) > V.PREGO['casas'] or not _ve(S, f, a): return f"{a['nome']} está longe do prego (até {V.PREGO['casas']} casas, à vista)"
    return None


def _ordem_lancar(S, f, pal):
    """`lancar FEITIÇO ...` dos 27 novos: a cauda que o motor não lê. None: não é daqui"""
    L, M = _L(), _M(); k, n = T.acha_feitico(pal, f.get('feiticos') or ())
    if k not in N or k not in (f.get('feiticos') or ()): return None
    r = pal[n:]; fl = {}
    while r and T.chave_nome(r[-1]) in ('sempre', 'osso', 'vai'): fl[T.chave_nome(r.pop())] = True
    if r and T.chave_nome(r[-1]) in ('dominio', 'cheio', 'cheia'): sys.exit(f'{M.nome(k)} não tem outro jeito: `lancar {k} {V.COMO.get(k, "")}`'.rstrip() + '`')
    if 'L' not in N[k]['onde']: sys.exit(f'{M.nome(k)} faz-se fora da luta. Nada se gasta')
    como = f'`lancar {k} {V.COMO[k]}`'.replace(' `', '`'); t = ' '.join(r); o = dict(acao='lancar', feitico=k, alvo=None, casa=None, sempre='sempre' in fl, osso='osso' in fl, campo=None, dominio=False)
    casas = [int(x) for x in re.findall(r'casa (-?\d+)', t)]; em = re.search(r'^em (.+?)(?: (acerta|erra)| com (.+)| dizendo (.+))?$', t) if t else None; tipo = V.ALVO[k]
    if t and not casas and not em: em = re.search(r'^(.+?)(?: (acerta|erra)| com (.+)| dizendo (.+))?$', t)
    a = _acha(S, em[1]) if em else None
    if em and a is None: sys.exit(f"em quem? Na luta: {', '.join(x['nome'] for x in _vivos(S))}. Assim: {como}")
    if tipo == 'nada' and t: sys.exit(f'{M.nome(k)} não vai em ninguém: {como}')
    if k == 'dobra':
        if len(casas) != 2: sys.exit(f'a dobra pede as duas casas: {como}')
        o['campo'] = casas
    elif tipo == 'casa':
        if len(casas) > 1 or not casas and a is None: sys.exit(f'{M.nome(k)} pede a casa: {como}')
        o['casa'] = casas[0] if casas else a['x']
    elif tipo != 'nada':
        if a is None: sys.exit(f'{M.nome(k)} pede o nome: {como}')
        o['alvo'] = a['nome']
    if k == 'aposta': o['campo'] = [em[2] or ('acerta' if a['lado'] == f['lado'] else 'erra')]
    if k == 'ferida-trocada':
        b = _acha(S, em[3]) if em[3] else f
        if b is None: sys.exit(f"com quem? {como}")
        o['campo'] = [b['nome']]
    if k == 'voz-de-dentro':
        m = next((x for x, d in V.MOTIVO.items() if em[4] and T.chave_nome(em[4]) in (T.chave_nome(x), T.chave_nome(d[0]))), None)
        if m is None: sys.exit(f"por que ele luta? {', '.join(V.MOTIVO)}. Assim: {como}")      # (a tela corta em 60 letras: os seis cabem)
        o['campo'] = [m]
    confere(S, f, k, o, True)
    if f['mana'] < M.custo_ja(S, f, k) and not o['osso']: sys.exit(f"{f['nome']} não tem Mana para {M.nome(k)} ({f['mana']} de {M.custo_ja(S, f, k)}): lançar no osso custa PV{osso_diz(k)} (a ordem: lancar {t and k + ' ' + t or k} osso)")
    if k in V.PERGUNTA and 'vai' not in fl: sys.exit(_pergunta(S, f, k, a, ' '.join(['lancar', *pal])))
    if o['campo']: o['diz'] = ' '.join(['lancar', k] + [x for x in ([f'casa {c}' for c in o['campo']] if k == 'dobra' else [f"em {o['alvo']}", {'aposta': '', 'ferida-trocada': 'com ', 'voz-de-dentro': 'dizendo '}[k] + o['campo'][0]])] + [x for x in ('osso', 'sempre') if x in fl])      # como se escreveu: a tela que diz o que segue lê daqui
    if k in V.PERGUNTA: o['diz'] = _L()._escrita(o) + ' vai'      # (variedade) copiada da tela, a ordem já leva o `vai`
    S['ordens'][f['nome']] = o; return ''


def _pergunta(S, f, k, a, dita):
    """o feitiço que gasta para sempre o que é dos seus: a luta diz o quê, pelo nome, e pergunta. Nada rolou"""
    meus = [o for o in S['L'] if o['lado'] == f['lado'] and o['estado'] in ('pe', 'caido')]
    leva = lambda o: _carga_diz({b: n - (o.get('gastou') or {}).get(b, 0) for b, n in (o.get('el_leva') or {}).items()})      # o que levava, menos o que já gastou nesta luta
    segue = next((''.join(' e depois ' + x.strip() for x in xs[i + 1:]) for l in _L().LINHA for xs in (l.partition(':')[2].split(' e depois '),) for i, x in enumerate(xs) if x.split() == dita.split()), '')      # a linha inteira volta, como se escreveu
    if k == 'volta-para-casa': q = 'fica no campo, para sempre, tudo o que há na carga dos seus' + (': ' + '; '.join(f"{o['nome']}, {leva(o)}" for o in meus if leva(o)) if any(leva(o) for o in meus) else ' (hoje, nada)') + '. As peças vêm; a luta acaba em fuga'
    else:
        ps = [(o['nome'], [x['nome'] for x in _do_ferro(S, o)]) for o in _vivos(S) if o['lado'] == f['lado'] and abs(o['x'] - a['x']) <= V.FERRUGEM['casas']]; ps = [f"{n}: {', '.join(xs)}" for n, xs in ps if xs]
        q = f"apodrece o que está a até {V.FERRUGEM['casas']} casa de {a['nome']} quando ela sair, também o que é dos seus: cada peça perde metade da durabilidade para sempre (da Rara para cima, um quarto). " + (f"Dos seus, ali agora: {'; '.join(ps)}" if ps else 'Dos seus, agora, não há ninguém ali')
    return f"{_M().nome(k)}: {q}. A luta para e pergunta: (a) faço: `{f['nome']}: {dita} vai{segue}` · (b) dê outra ordem. Nada rolou, e nada se gastou."


def _do_ferro(S, o):
    """as peças de o que a ferrugem come depois da luta"""
    ks = [q.get('item') for q in o['partes'].values()] + [(o.get('escudo') or {}).get('item'), o['arma'].get('item')]
    return [S['itens'][x] for x in dict.fromkeys(ks) if x in S['itens'] and S['itens'][x].get('id') and S['itens'][x].get('material') not in V.NAO_ENFERRUJA]


def confere(S, f, k, o, daqui=False):
    """(magia._confere_feitico) a ordem de um dos 27, antes de qualquer dado. O que leva mais do que um nome ou uma casa volta pelo luta.ordem daqui"""
    if not daqui and k in ('dobra', 'aposta', 'ferida-trocada', 'voz-de-dentro'): sys.exit(f'assim: `lancar {k} {V.COMO[k]}`')
    if not daqui and V.ALVO[k] == 'casa' and o.get('casa') is None and o.get('alvo'): sys.exit(f'assim: `lancar {k} {V.COMO[k]}`')
    if 'L' not in N[k]['onde']: sys.exit(f'{_M().nome(k)} faz-se fora da luta. Nada se gasta')
    if V.ALVO[k] == 'nada': o.pop('alvo', None); o.pop('casa', None)
    if V.ALVO[k] not in ('nada', 'casa') and not o.get('alvo'): sys.exit(f'{_M().nome(k)} pede o nome: `lancar {k} {V.COMO[k]}`')
    a = _L().por_nome(S, o['alvo']) if o.get('alvo') else None
    if (pq := atoa(S, f, k, a, o.get('campo'), o.get('casa'))): sys.exit(f'{_M().nome(k)}: {pq}. Nada se gasta')
    if not daqui and k in V.PERGUNTA: sys.exit(_pergunta(S, f, k, a, f'lancar {k}' + (f' em {a["nome"]}' if a else '')))      # a ordem lida pelo motor, que não conhece o `vai`


# ---------- o que não faria nada (a mesa não oferece, a ordem se recusa antes de gastar) ----------
def _sangra(e): return bool(e.get('sangra') or e.get('filetes') or len(e['feridas']) > e.get('feridas_antes', 0)) and not _M().sem_vida(e)


def atoa(S, f, k, a=None, campo=None, casa=None):
    """o porquê de k não fazer nada agora ('' se faria), só pelo que se vê"""
    L, M, R = _L(), _M(), _R(); d = N[k]; al = V.ALVO[k]; ini = L.inimigos(S, f)
    if surdo(S, f['x'], True): return 'aqui a palavra não pega em nada'
    if al == 'inimigo' and a is not None and a['lado'] == f['lado']: return f"{a['nome']} é do seu lado"
    if al == 'amigo' and a is not None and a['lado'] != f['lado']: return f"{a['nome']} é do outro lado"
    if casa is not None and _muro(S, f['x'], casa) is not None: return 'a parede está no caminho'
    if k == 'chama-mão':
        x = a or f
        if x['lado'] == f['lado']: return '' if x['sem_arma'] and not x.get('atv_fora') or x.get('el_larga') else f"{x['nome']} está com a arma na mão"
        return '' if _frasco(x) else f"não há frasco à vista no cinto de {x['nome']}"
    if k == 'mão-de-chumbo' and a: return f"{a['nome']} já pesa" if R.esta(S, a, 'pesado') else ''
    if k == 'contra-palavra':
        q = f.get('el_olha')
        return f"{f['nome']} já tem a palavra contrária na língua" if q and q[2] == 'tudo' and f.get('turnos_n', 0) < q[1] else '' if a is None or _lanca_se_ve(a) else f"não se vê magia nenhuma em {a['nome']}"
    if k == 'rédea-do-vento': return 'aqui dentro não há vento' if not _ceu_aberto(S) else 'o vento só se deixa puxar uma vez por luta de cada lado, e já se deixou' if f['lado'] in (_olha(S, 'puxou') or '') else 'o vento já sopra para o lado deles' if _olha(S, 'vento') == _outro(f['lado']) else ''
    if k == 'hora-emprestada':
        if a is f: return 'a hora não se toma de si mesmo'
        return f"{a['nome']} já tomou uma hora nesta luta" if a and 'el_hora' in a else f"{a['nome']} não age agora" if a and (a['chao'] or a.get('perde_turno') or a.get('dorme') or a.get('canaliza')) else ''
    if k == 'dobra' and campo:
        x, y = campo
        if x == y or _olha(S, 'dobra') and _vale(_olha(S, 'dobra')[2], S) and {x, y} == set(_olha(S, 'dobra')[:2]): return 'as duas casas são a mesma'
        if abs(x - y) > d['alc'] or max(abs(x - f['x']), abs(y - f['x'])) > d['alc']: return f"as casas têm de estar à vista, até {d['alc']} uma da outra"
        return 'a parede está no caminho' if _muro(S, f['x'], x) is not None or _muro(S, f['x'], y) is not None else 'a raiz prende uma das casas' if preso_na_raiz(S, x) or preso_na_raiz(S, y) else ''
    if k == 'trovoada': return 'é preciso céu por cima' if not _ceu_aberto(S) else 'já troveja' if _olha(S, 'trov') and _vale(_olha(S, 'trov')[1], S) else 'ninguém aqui leva ferro' if not any(metal(S, x) for x in _vivos(S)) else ''
    if k == 'hora-surda' and _olha(S, 'calou'): return 'a hora só fica surda uma vez por luta, e já ficou'
    if k == 'hora-surda': return '' if any(_lanca_se_ve(x) for x in ini) or S.get('campo') or any(x.get('est') for x in _vivos(S)) else 'não se vê magia nenhuma do outro lado'
    if k == 'risco-de-sal':
        if 'el_sal' in f and f['el_sal'] <= 0: return 'falta 1 de sal na carga'
        return 'ali já há sal' if casa is not None and casa in _riscos(S) else '' if any(_morto(S, x) for x in _vivos(S)) else 'não há morto nem coisa sem corpo aqui'
    if k == 'sino-de-guerra': return '' if any(L.dist(f, x) <= d['alc'] and (_sai_do_ferro(S, x) and not _vale(x.get('el_sino'), S) or x.get('canaliza')) for x in ini) or any(x['abalado'] or R.esta(S, x, 'confuso') for x in L.de_pe(S, f['lado'])) else 'nada duro por trincar a até 3 casas, e ninguém dos seus com medo'
    if k == 'enquanto-eu-rezar': return '' if any(x is not f for x in L.de_pe(S, f['lado'])) else 'não há por quem rezar'
    if k == 'volta-para-casa':
        if f.get('el_voto') == 'espera': return 'uma vez por estação, e foi há pouco'
        if f.get('el_voto') == 'longe': return 'o santuário do voto está a mais de 10 dias'
        if S.get('mundo') and not f.get('el_voto'): return 'não há voto que chame de volta'
        return ''
    if k == 'enxurrada': return 'sem água por perto custa 2 de Mana a mais, e ela falta' if not _agua(S) and f.get('mana', 0) < d['mana'] + 2 else ''
    if k == 'carrapicho' and a: return f"{a['nome']} já tem um" if a.get('el_carr') and _vale(a['el_carr'][1], S) else f"{a['nome']} não tem corpo onde grude" if M.tem(a, 'imaterial') else ''
    if k == 'raiz-mestra' and casa is not None: return 'ali já há raiz' if preso_na_raiz(S, casa) else ''
    if k == 'parede-de-terra' and casa is not None: return 'a casa tem de estar vazia' if any(x['x'] == casa for x in S['L'] if x['estado'] in ('pe', 'caido')) else 'já há parede ali' if any(p[0] == casa for p in _olha(S, 'parede') or ()) else ''
    if k == 'sopro-do-cogumelo' and casa is not None: s = _olha(S, 'sopro'); return 'a nuvem já está ali' if s and _vale(s[1], S) and s[0] == casa else ''
    if k == 'ferrugem' and a:
        q = [x for x in _vivos(S) if abs(x['x'] - a['x']) <= V.FERRUGEM['casas'] and _enferruja(S, x)]
        return 'não há ferro nem couro ali' if not q else '' if any(not x.get('el_ferr') for x in q) else 'o ferro e o couro dali já apodreceram'
    if k == 'aposta' and a: return f"já há aposta em {a['nome']}" if a.get('el_aposta') else 'do amigo se diz que acerta; do inimigo, que erra' if campo and (campo[0] == 'acerta') != (a['lado'] == f['lado']) else ''
    if k == 'sombra-a-sombra':
        if not _escuro(S): return 'só no escuro'
        if a is None: return ''
        if _com_luz(S, f) or _com_luz(S, a): return 'há luz no caminho'
        x = _costas(S, f, a); return f"não há lugar às costas de {a['nome']}" if x is None else pode_ir(S, f, x) or ''
    if k == 'ferida-trocada' and a:
        b = L.por_nome(S, campo[0]) if campo else f
        if a is b: return 'é preciso dois corpos'
        n = next((x for x in (a, b) if not _sangra(x)), None)
        return f"{n['nome']} não sangra" if n else f"{b['nome']} está longe" if L.dist(f, b) > d['alc'] else ''
    if k == 'prato-alheio': return 'já come por todos' if _olha(S, 'prato') and _olha(S, 'prato')[0] == f['nome'] and _vale(_olha(S, 'prato')[1], S) else ''
    if k == 'voz-de-dentro' and f['lado'] in (_olha(S, 'voz') or ''): return 'a voz só fala uma vez por luta, e já falou'
    if k == 'voz-de-dentro' and a: return f"{a['nome']} não entende" if a.get('bicho') or M.sem_vida(a) else ''
    return ''


def _morto(S, e): return _M().sem_vida(e) or _M().tem(e, 'imaterial') or any(c.get('nome') == e['nome'] for c in S.get('chamados') or ())
def _frasco(e): return next((b for b, q in sorted((e.get('carga') or {}).items()) if q > 0 and b.partition(':')[0] in ('cura', 'mana', 'fúria', 'guarda', 'antídoto', 'fôlego')), None)
def _enferruja(S, e): return not e.get('bicho') and not _M().sem_vida(e) and any(p.get('material') in ('placa', 'malha', 'couro') for p in e['partes'].values()) or metal(S, e) > 0


def _costas(S, f, e):
    dx = 1 if e['x'] >= f['x'] else -1
    return next((x for x in (e['x'] + dx, e['x'] - dx) if x != f['x'] and _L()._livre(S, f, x, False) == 'sim'), None)


# ---------- OS 27, NA LUTA (§7) ----------
def solta(S, f, k, alvo=None, casa=None, campo=None, bon=0, c=0, vezes=1, fm=1, forcado=False):
    """(magia.resolve) o feitiço novo sai. bon: a Conjuração; c: a categoria do foco"""
    L, M = _L(), _M(); X = dict(bon=bon, c=c, vezes=vezes, fm=fm, forcado=forcado); a = L.por_nome(S, alvo) if alvo else None
    if V.ALVO[k] in ('inimigo', 'amigo', 'qualquer') and (a is None or a['estado'] != 'pe' or L.dist(f, a) > max(1, N[k]['alc'])): L.diz(S, f"  {f['nome']} lança {M.dito(S, f, k)}, mas não há em quem"); return
    if k not in ROLA_LANCE and forcado and M.retro(S, f, k, M.jogada(0, True, L._jura(f) == 'mao_certa'), c, vezes, fm, True): return
    if (pq := atoa(S, f, k, a, campo, casa)): L.diz(S, f"  {f['nome']} lança {M.dito(S, f, k)}, e nada acontece" + ('' if na_boca(S, f, k) else f': {pq}')); return      # o porquê diria qual era
    X['meio'] = _pela_metade(S, f, k); M.conta(S, k + '_lances'); n = (S.get('conta') or {}).get('retrochoque', 0); SOLTA[k](S, f, a, casa, campo, X)
    if (S.get('conta') or {}).get('retrochoque', 0) == n: _pag(S, 'fei-' + k)      # a palavra que estourou na boca, a que não achou ninguém e a que não fez nada não se deixam ver: a página fica fechada


def _prazo(k, X):
    """por quantas rodadas o feitiço vale: metade, se o prego do outro lado estalou"""
    n = V.TROVOADA['rodadas'] if k == 'trovoada' else N[k]['dur']; return max(1, n // 2) if X.get('meio') else n


def _lance(S, f, k, e, X, contra=None, texto='não pega'):
    """o lance contra a Firmeza (ou contra `contra`): True se pega. O retrochoque e o calejo, como em todo feitiço"""
    L, M = _L(), _M(); fz = M.firmeza(S, e, k) if contra is None else contra; j = M.jogada(X['bon'] + M._d4_lance(f, k), X['forcado'], L._jura(f) == 'mao_certa')
    if M.retro(S, f, k, j, X['c'], X['vezes'], X['fm'], X['forcado']): return False
    if j['total'] < fz and not j['crit']: L.diz(S, f"  {f['nome']} lança {M._que(k)} em {e['nome']}: {L._n(j['total'])} contra {L._n(fz)}, {texto}"); return False
    if contra is None:
        e['calejo'] = e.get('calejo', 0) + 1; fam = V.FAMILIA_CONTROLE.get(k)
        if fam and isinstance(e.get('calejo_m'), dict) and fam in e['calejo_m']: e['calejo_m'][fam] += 1
    L.diz(S, f"  {f['nome']} lança {M._que(k)} em {e['nome']}: {L._n(j['total'])} contra {L._n(fz)}, PEGA"); return True


def _s_chama(S, f, a, casa, campo, X):
    L = _L(); M = _M()
    if a['lado'] == f['lado']:
        a['sem_arma'] = False; a.pop('atv_fora', None); a.pop('el_larga', None); _tira_finco(S, a); L.diz(S, f"  a arma {'dele' if a is f else 'de ' + a['nome']} salta do chão para a mão")
        w = a['arma']; b = T.bonus_luta((f.get('atributos') or {}).get('Destreza', 50))
        if w.get('golpe') in ('corte', 'ponta') and a is f and (t := sum(L.d20x()) + sum(L.d20x()) + b) < V.CHAMA['contra']:
            q = max(1, int(f['pvmax'] * V.CHAMA['fere'])); f['pv'] = max(1, f['pv'] - q); L.diz(S, f"    a lâmina vem como está, e corta a palma ({L._n(t)} contra {V.CHAMA['contra']}; −{q})")
        return
    if not _lance(S, f, 'chama-mão', a, X, contra=22 + a.get('agil_b', 0), texto=f"a mão de {a['nome']} chega antes"): return
    b = _frasco(a); a['carga'][b] -= 1; g = a.setdefault('gastou', {}); g[b] = g.get(b, 0) + 1
    if a['carga'][b] <= 0: a['carga'].pop(b)
    cg = f.setdefault('carga', {}); cg[b] = cg.get(b, 0) + 1; g = f.setdefault('gastou', {}); g[b] = g.get(b, 0) - 1
    n, _, q = b.partition(':'); L.diz(S, f"    o frasco ({M.nome_pocao(n, int(q)) if q.isdigit() else n}) sai do cinto de {a['nome']} e vem à mão")


def _s_chumbo(S, f, a, casa, campo, X):
    L = _L()
    if a['lado'] == f['lado']: a['el_chumbo'] = S['r'] + N['mão-de-chumbo']['dur'] - 1; L.diz(S, f"  {f['nome']} põe a mão de chumbo em {'si' if a is f else a['nome']}")
    elif not _lance(S, f, 'mão-de-chumbo', a, X): return
    if not _R().poe(S, a, 'pesado', N['mão-de-chumbo']['dur'], f['nome']): L.diz(S, f"    e {a['nome']} não pesa mais do que já pesava")


def _s_contra(S, f, a, casa, campo, X):
    f['el_olha'] = [a['nome'], f.get('turnos_n', 0) + 1, 'tudo', f['pv']]; _L().diz(S, f"  {f['nome']} não tira os olhos da boca de {a['nome']}, com a palavra contrária na língua")
    os_ = [o for o in _L().de_pe(S, f['lado']) if o is not f]; cai = [q for q in f.pop('el_dei', []) if any((o.get('est') or {}).get(q) for o in os_)]
    for o in os_:
        for q in cai: (o.get('est') or {}).pop(q, None)
    if cai: _L().diz(S, f"    o que {f['nome']} tinha posto nos seus se desfaz")


def _s_vento(S, f, a, casa, campo, X):
    L = _L(); e = _el(S); dono = L.por_nome(S, (e.get('redea') or [''])[0])
    if dono and dono['estado'] == 'pe' and dono['lado'] != f['lado'] and _vale(e['redea'][1], S):
        M = _M(); meu, seu = sum(L.d20x()) + sum(L.d20x()) + X['bon'], sum(L.d20x()) + sum(L.d20x()) + M.conj(S, dono, 'rédea-do-vento', None)[0]
        L.diz(S, f"  {f['nome']} e {dono['nome']} puxam a mesma rédea: {L._n(meu)} contra {L._n(seu)}")
        if meu < seu: L.diz(S, f"    o vento fica com {dono['nome']}"); return
    e['puxou'] = e.get('puxou', '') + f['lado']; e['vento_era'] = e.get('vento') if 'redea' not in e else e.get('vento_era'); e['vento'] = _outro(f['lado']); e['redea'] = [f['nome'], S['r'] + N['rédea-do-vento']['dur'] - 1, 0]; _alcances(S)
    L.diz(S, f"  {f['nome']} vira o vento: sopra contra {_quem_lado(S, _outro(f['lado']))}, e apaga o que é lume pequeno")
    for o in _vivos(S):
        if 'tocha' in (o.get('rx_leva') or ()): o['rx_leva'] = [x for x in o['rx_leva'] if x != 'tocha']


def _quem_lado(S, l): return 'o lado deles' if l == 'B' else 'o seu lado'


def _alcances(S):
    """o arco com o vento: 2 casas a mais a favor, 2 a menos contra. O que se mexeu fica anotado na arma, e volta quando o vento larga"""
    v = _olha(S, 'vento') if _olha(S, 'redea') else None
    for f in S['L']:
        for w in (f.get('arma'), f.get('arma2')):
            if not w or not w.get('distancia'): continue
            q = 0 if v is None else V.VENTO['alcance'] if v != f['lado'] else -V.VENTO['alcance']; w['alcance'] += q - w.get('el_v', 0)
            w['el_v'] = q
            if not q: w.pop('el_v')


def _s_hora(S, f, a, casa, campo, X):
    L = _L(); a['el_hora'] = S['r']; L.diz(S, f"  {f['nome']} toma emprestada a próxima hora de {a['nome']}, e a dá agora"); d = S.get('anda'); gv = S.get('gv')
    L._turno(S, a); S.update(anda=d) if d is not None else S.pop('anda', None); S.update(gv=gv) if gv is not None else None
    a['reac'] = 0; a['el_deve'] = True      # depois do turno emprestado: antes, era ele que se cobrava


def _s_dobra(S, f, a, casa, campo, X):
    _el(S)['dobra'] = [campo[0], campo[1], S['r'] + N['dobra']['dur'] - 1]; _L().diz(S, f"  {f['nome']} dobra o chão: a casa {campo[0]} e a casa {campo[1]} são a mesma, para todos")


def _s_trov(S, f, a, casa, campo, X):
    _el(S)['trov'] = [f['nome'], S['r'] + _prazo('trovoada', X) - 1, X['c'], X['vezes'], X['fm'], 0]; _L().diz(S, f"  {f['nome']} chama a trovoada: o ar cheira a ferro, e o raio vai procurar metal")


def _s_surda(S, f, a, casa, campo, X):
    L, M = _L(), _M(); _el(S)['calou'] = True; _el(S).setdefault('surda', []).append([f['x'], 99, S['r'] + _prazo('hora-surda', X) - 1, False]); n = _prazo('hora-surda', X); L.diz(S, f"  {f['nome']} cala a hora: por {n} rodada{_s(n)} não há magia aqui, de lado nenhum")
    f['var_deve'] = f.get('var_deve', 0) + T.ACOES; L.diz(S, f"    e a boca de {f['nome']} fica seca: no turno que vem não faz nada")
    for o in S['L']:
        if o['estado'] not in ('pe', 'caido'): continue
        if o.get('canaliza'): M.perde(S, o, 'a hora ficou surda')
        o.pop('el_olha', None)
        if o.get('est'): o['el_est'] = o['est']; o['est'] = {}
        q = o.pop('el_curado', 0) // 2
        if q and o['estado'] == 'pe' and o['pv'] > 1: q = min(q, o['pv'] - 1); o['pv'] -= q; L.diz(S, f"    o que a magia fechou em {o['nome']} reabre pela metade (−{q})")
    for x in list(S.get('campo') or {}): M.acaba_campo(S, x)


def _s_risco(S, f, a, casa, campo, X):
    L = _L(); era = _riscos(S); _el(S)['risco'] = [[casa, S['r'] + N['risco-de-sal']['dur'] - 1, f['nome'], X['c']]]
    L.diz(S, f"  {f['nome']} risca a casa {casa} de sal: morto e coisa sem corpo pagam para cruzá-la" + (f" (o risco da casa {era[0]} se desfaz)" if era else ''))
    if 'el_sal' in f: f['el_sal'] -= 1; g = f.setdefault('gastou', {}); g['sal'] = g.get('sal', 0) + 1
    for o in [o for o in _vivos(S) if o['x'] == casa and _morto(S, o)]:
        _salga(S, o, _el(S)['risco'][0], True)
        if o['estado'] == 'pe': _H()._desliza(S, o, 1 if o['x'] >= f['x'] and o['x'] != f['x'] else -_L().frente(o), 1)


def _salga(S, o, z, toca=False):
    """o morto paga o sal da casa z: o toque (se pisou nela) e a queimadura, uma vez por turno dele"""
    L, M = _L(), _M(); por = L.por_nome(S, z[2]) or o; n = o.get('turnos_n', 0)
    if o.get('el_salgou') == n and not toca: return
    o['el_salgou'] = n
    if toca: _R().toca(S, por, o, 'sal')
    if o['estado'] == 'pe': L.diz(S, f"    o sal da casa {z[0]} queima {o['nome']}"); M.fere(S, por, o, max(1, int(o['pvmax'] * V.SAL['pisa' if toca else 'bate'] * (V.SAL['chefe'] if L._chefe(o) else 1))), False, 'risco-de-sal', z[3])


def _s_sino(S, f, a, casa, campo, X):
    L, M = _L(), _M(); d = V.SINO; L.diz(S, f"  {f['nome']} bate o sino que não está ali: o que é duro trinca"); _el(S)['barulho'] = 2
    for o in _vivos(S):
        if L.dist(f, o) > d['casas']: continue
        if o.get('canaliza') and o is not f: M.perde(S, o, 'o sino na boca')
        if _sai_do_ferro(S, o): o['el_sino'] = S['r'] + d['rodadas'] - 1; L.diz(S, f"    {o['nome']} trinca: protege um terço a menos")
        if o['lado'] == f['lado']:
            _R().tira(S, o, 'confuso')
            if o['abalado'] or o.get('acuado'): o['abalado'] = False; o['acuado'] = False; L.diz(S, f"    o medo larga {o['nome']}")


def _s_reza(S, f, a, casa, campo, X):
    f['el_reza'] = 0; L = _L(); L.diz(S, f"  {f['nome']} ajoelha e reza: enquanto rezar, nenhum dos seus a até {V.REZA['casas']} casas cai" + (', mas a voz falha: segura uma queda só' if X.get('meio') else '')); f.pop('el_reza1', None)
    if X.get('meio'): f['el_reza1'] = True
    if f.get('controla'): _ordem_reza(S, f)


def _ordem_reza(S, f):
    o = S['ordens'].get(f['nome']); S['ordens'][f['nome']] = dict(acao='var', ac=[ACAO, 'reza', None], diz='rezar', antes=o if not (isinstance(o, dict) and o.get('acao') in ('var', 'lancar')) else o.get('antes'))


def _acaba_reza(S, f, porque):
    if f.pop('el_reza', None) is None: return
    _L().diz(S, f"  {f['nome']} não reza mais: {porque}"); o = S['ordens'].get(f['nome'])
    if isinstance(o, dict) and o.get('ac', [None, None])[:2] == [ACAO, 'reza']: S['ordens'][f['nome']] = o['antes'] if o.get('antes') else S['ordens'].pop(f['nome']) and None
    if S['ordens'].get(f['nome'], 0) is None: S['ordens'].pop(f['nome'])


def _s_casa(S, f, a, casa, campo, X):
    L = _L(); R = _R(); vai = [o for o in S['L'] if o['lado'] == f['lado'] and o['estado'] in ('pe', 'caido')]; fica = [o for o in vai if o['estado'] == 'pe' and R.pode_saltar(S, o)]; vai = [o for o in vai if o not in fica]; vai = [f] + metade(S, f, vai)[:(len(vai) + 1) // 2 - 1] if X.get('meio') and f in vai else vai
    if f in fica: L.diz(S, f"  {f['nome']} diz a palavra, e o chão não o larga"); return
    for o in vai: o['estado'] = 'fugiu'; o['fugiu'] = True; S['ordens'].pop(o['nome'], None)
    _el(S)['casa'] = [o['nome'] for o in vai]; _el(S)['casa_por'] = f['nome']; L.diz(S, f"  {f['nome']} diz o nome da casa do voto, e o campo fica sem {', '.join(o['nome'] for o in vai)}"); fica = [o for o in S['L'] if o['lado'] == f['lado'] and o['estado'] in ('pe', 'caido')]; fica and L.diz(S, f"    fica para trás: {', '.join(o['nome'] for o in fica)}"); L._fim(S)


def _s_enxurrada(S, f, a, casa, campo, X):
    L, M, H, R = _L(), _M(), _H(), _R(); dx = 1 if a['x'] >= f['x'] else -1; k = 'enxurrada'
    if not _agua(S): f['mana'] = max(0, f['mana'] - 2); L.diz(S, f"    não há água perto: puxá-la de longe custa 2 de Mana a mais")
    L.diz(S, f"  {f['nome']} solta a enxurrada pelas casas {f['x'] + dx} a {f['x'] + dx * N[k]['alc']}"); linha = lambda x: 0 < (x - f['x']) * dx <= N[k]['alc']
    ps = [p for p in _olha(S, 'parede') or () if linha(p[0])]; fim = min([(p[0] - f['x']) * dx for p in ps] or [99])
    for p in ps[:1]: _bate_parede(S, p[0], V.PAREDE['golpes'] // 2)
    e = _el(S); ac = e.get('acesa')
    if isinstance(ac, list): e['acesa'] = [z for z in ac if not linha(z[0] if isinstance(z, list) else z)]
    elif isinstance(ac, dict): e['acesa'] = {z: v for z, v in ac.items() if not linha(int(z))}
    for o in sorted([o for o in _vivos(S) if o is not f and linha(o['x']) and (o['x'] - f['x']) * dx < fim], key=lambda o: -(o['x'] - f['x']) * dx):
        if f['estado'] != 'pe' or f['chao']: return
        j = M.jogada(X['bon'] + M._d4_lance(f, k), X['forcado'], L._jura(f) == 'mao_certa'); df = M.defesa(S, f, o, True)
        if M.retro(S, f, k, j, X['c'], X['vezes'], X['fm'], X['forcado']): return
        if j['total'] < df and not j['crit']: L.diz(S, f"    {o['nome']} se agarra ({L._n(j['total'])} contra {L._n(df)})"); continue
        L.diz(S, f"    a água leva {o['nome']} ({L._n(j['total'])} contra {L._n(df)})")
        if not o.get('el_agua'): M.fere(S, f, o, M._dano(S, f, o, '1d6', X['c'], X['vezes'], X['fm'], j['crit']), j['crit'], k, X['c'])
        if o['estado'] != 'pe': continue
        R.poe(S, o, 'encharcado', 3, f['nome']); R.tira(S, o, 'fogo'); o['filetes'] = [x for x in o['filetes'] if x[2] != 'fogo']
        if o.get('el_agua'): L.diz(S, f"    {o['nome']} já sabe como a água vem: só se molha"); continue      # ferido e arrastado uma vez por luta: de novo e de novo, ninguém de ferro chegava
        o['el_agua'] = True
        if H._move(S, f, o) and not (S['ordens'].get(o['nome']) or {}).get('acao') == 'segurar':
            q = H._desliza(S, o, dx, 2)
            if q: L.diz(S, f"    {o['nome']} é {_g(o, 'arrastado')} {q} casa{_s(q)}")
            H._bateu(S, f, o, dx, 2, q)


def _s_carrapicho(S, f, a, casa, campo, X):
    if not _lance(S, f, 'carrapicho', a, X): return
    d = N['carrapicho']['dur']; _R().poe(S, a, 'ancorado', d, f['nome'], casas=99); a['el_carr'] = [f['nome'], S['r'] + d - 1]; _L().diz(S, f"    o carrapicho gruda em {a['nome']}: cada casa que andar por querer fere")


def _s_raiz(S, f, a, casa, campo, X):
    _el(S).setdefault('raiz', []).append([casa, V.RAIZ['casas'], S['r'] + N['raiz-mestra']['dur'] - 1]); _L().diz(S, f"  {f['nome']} prende o chão: da casa {casa - V.RAIZ['casas']} à {casa + V.RAIZ['casas']} ninguém salta nem some")
    for o in _vivos(S):
        if o is not f and o['lado'] != f['lado'] and abs(o['x'] - casa) <= V.RAIZ['casas']: _R().poe(S, o, 'preso', V.RAIZ['prende'], f['nome'])


def _s_parede(S, f, a, casa, campo, X):
    _el(S).setdefault('parede', []).append([casa, V.PAREDE['golpes'], f['lado'], S['r']]); _L().diz(S, f"  o chão se levanta na casa {casa}: nem passo, nem tiro, nem palavra mirada a atravessam")


def _bate_parede(S, x, n):
    e = _el(S); p = next((p for p in e.get('parede') or () if p[0] == x), None)
    if not p: return
    p[1] -= n
    if p[1] <= 0: e['parede'].remove(p); _L().diz(S, f"    a parede da casa {x} vem abaixo")
    else: _L().diz(S, f"    a parede da casa {x} aguenta mais {p[1]}")


def _s_sopro(S, f, a, casa, campo, X):
    _el(S)['sopro'] = [casa, S['r'] + V.SOPRO['rodadas'], f['nome'], X['c']]; _L().diz(S, f"  uma nuvem parda se abre na casa {casa} e nas coladas")


def _s_ferrugem(S, f, a, casa, campo, X):
    L = _L(); q = [o for o in _vivos(S) if abs(o['x'] - a['x']) <= V.FERRUGEM['casas'] and _enferruja(S, o)]; L.diz(S, f"  {f['nome']} chama a ferrugem: {', '.join(o['nome'] for o in q)}")
    for o in q: o['el_ferr'] = max(o.get('el_ferr') or 0, 0.5 if X.get('meio') else 1); _pag_ferr(S, o)


def _pag_ferr(S, o): _L()._para(S, o, f"o ferro e o couro de {o['nome']} apodrecem: valem {'um terço' if o['el_ferr'] >= 1 else 'um sexto'} a menos até o fim da luta, e as peças saem dela roídas", so_controlado=True)
def _podre(f, v):
    """a parte `v` que a ferrugem deixa, no tanto em que ela pegou nele (1, inteira; meia, se o prego do outro lado estalou)"""
    return 1 - (1 - v) * (f.get('el_ferr') or 0)


def _s_aposta(S, f, a, casa, campo, X):
    n = f.get('el_apostas', 0); f['el_apostas'] = n + 1; p = V.APOSTA['certo'] / (2 if n else 1); a['el_aposta'] = [p, a.get('turnos_n', 0) + 1, f['nome']]
    _L().diz(S, f"  {f['nome']} aposta em voz alta: {a['nome']} {'acerta' if a['lado'] == f['lado'] else 'erra'} o próximo golpe" + (' (a segunda aposta paga metade)' if n else ''))


def _s_sombra(S, f, a, casa, campo, X):
    L = _L(); x = _costas(S, f, a); de = f['x']; f['x'] = x; saltou(S, f); espera = a.get('el_sombra'); a['el_sombra'] = True; f['el_costas'] = None if espera else [a['nome'], S['r'] + 1]; f['aberto'] = max(f['aberto'], S['r'] + V.SOMBRA['aberto'] - 1); L.diz(S, f"  {f['nome']} entra na sombra e sai às costas de {a['nome']} (casa {x}), de guarda aberta" + ("; mas ele já esperava por isso" if espera else '')); L._pisou(S, f, de, '')
    ao_pe = [o for o in L.inimigos(S, f) if o is not a and L.dist(o, f) <= 1]
    if ao_pe and f['estado'] == 'pe': L._golpe_livre(S, f, 'golpe livre: viu a sombra abrir', quem=ao_pe)      # as costas são de um só: quem está ao pé dele vê quem chega


def _s_troca(S, f, a, casa, campo, X):
    L = _L(); b = L.por_nome(S, campo[0]) if campo else f
    for o in (a, b):
        if o['lado'] != f['lado'] and not _lance(S, f, 'ferida-trocada', o, X): return
    if any(L._chefe(o) for o in (a, b)): a['filetes'], b['filetes'] = b['filetes'], a['filetes']
    else:
        ia, ib = a.get('feridas_antes', 0), b.get('feridas_antes', 0); na, nb = a['feridas'][ia:], b['feridas'][ib:]
        a['feridas'][ia:], b['feridas'][ib:] = nb, na; a['filetes'], b['filetes'] = b['filetes'], a['filetes']; a['sangra'], b['sangra'] = b['sangra'], a['sangra']
        for o in (a, b): o['preso'] = any(p == 'pernas' and g for p, g in o['feridas'])
    L.diz(S, f"  {a['nome']} e {b['nome']} trocam de sangue: as feridas de um passam ao outro")


def _s_prato(S, f, a, casa, campo, X):
    _el(S)['prato'] = [f['nome'], S['r'] + N['prato-alheio']['dur'] - 1]; f['el_fome'] = True; _L().diz(S, f"  {f['nome']} abre a boca, e o prato de todos passa a ser o dele: o que curar alguém a até {N['prato-alheio']['alc']} casas, cura a ele")


def motivo(e):
    """por que e luta: o que a cena, a índole ou a alma lhe deram; senão, um dos seis, pelo nome (sempre o mesmo)"""
    return e.get('el_mot') or sorted(V.MOTIVO)[zlib.crc32(e['nome'].encode()) % len(V.MOTIVO)]


def _so_hesita(S, f, a):
    """a voz para a mão de a, mas não o vira: o chefe, o líder, quem você joga, quem está sozinho; e quem é mais do que quem fala, no nível ou na categoria do ferro que leva"""
    L = _L(); tr = a['partes'].get('tronco'); c = f.get('foco_cat') or f.get('cat_corpo') or 0
    return bool(L._chefe(a) or a.get('el_eu') or a.get('lider') or len(L.de_pe(S, a['lado'])) < 2 or a.get('nivel', 0) > f.get('nivel', 0) or max(L.arma_de(S, a).get('cat') or 0, tr['cat'] if tr else 0) > c)


def _s_voz(S, f, a, casa, campo, X):
    """uma por luta, de cada lado. Quem ouve tem defesa: a Firmeza, com desconto porque o motivo é o certo"""
    L, M, R = _L(), _M(), _R(); m = (campo or ['?'])[0]; L.diz(S, f"  {f['nome']} fala por dentro de {a['nome']}: \"você luta por {V.MOTIVO[m][0]}\""); _el(S)['voz'] = (_olha(S, 'voz') or '') + f['lado']
    if a.get('surdo') or R.esta(S, a, 'surdo'): L.diz(S, f"    {a['nome']} não ouve nada"); return
    if a.get('el_imune'): L.diz(S, f"    \"ele já me disse\": em {a['nome']} a voz não acha onde pegar"); return
    if m != motivo(a): L.diz(S, '    e não era por isso: a voz volta'); R.poe(S, f, 'confuso', 2, a['nome']); return
    if not _lance(S, f, 'voz-de-dentro', a, X, contra=M.firmeza(S, a, 'voz-de-dentro') - V.VOZ['certo'], texto='é por isso, mas não cede'): return
    vira = not X.get('meio') and not _so_hesita(S, f, a); a['el_ouviu'] = [f['nome'], vira]; M.conta(S, 'el_voz')
    if not vira: a['atordoado'] = max(a['atordoado'], 9); a['reac'] = 0; L.diz(S, f"    {a['nome']} hesita: o próximo turno não vem"); return
    a['el_era'] = [a['lado'], a['turnos_n'] + V.VOZ['turnos'], bool(a.get('controla'))]; a['lado'] = f['lado']; a['controla'] = False; a['agressor'] = None; a['cacado'] = None; a['guarda'] = None; S['ordens'].pop(a['nome'], None)
    L.diz(S, f"    {a['nome']} baixa a arma, olha para trás, e muda de lado"); L._para(S, a, f"{a['nome']} mudou de lado"); L._fim(S)


SOLTA = {'chama-mão': _s_chama, 'mão-de-chumbo': _s_chumbo, 'contra-palavra': _s_contra, 'rédea-do-vento': _s_vento, 'hora-emprestada': _s_hora, 'dobra': _s_dobra, 'trovoada': _s_trov, 'hora-surda': _s_surda, 'risco-de-sal': _s_risco,
         'sino-de-guerra': _s_sino, 'enquanto-eu-rezar': _s_reza, 'volta-para-casa': _s_casa, 'enxurrada': _s_enxurrada, 'carrapicho': _s_carrapicho, 'raiz-mestra': _s_raiz, 'parede-de-terra': _s_parede, 'sopro-do-cogumelo': _s_sopro,
         'ferrugem': _s_ferrugem, 'aposta': _s_aposta, 'sombra-a-sombra': _s_sombra, 'ferida-trocada': _s_troca, 'prato-alheio': _s_prato, 'voz-de-dentro': _s_voz}
ROLA_LANCE = ('enxurrada', 'carrapicho')      # estes têm o lance deles; os outros, no forçado, rolam só o retrochoque


# ---------- os outros verbos (as respostas): o que se escreve · o porquê de não dar (None: não é caso) · quanto custa ----------
def _tira_finco(S, f):
    if (_olha(S, 'finco') or [0, ''])[1] == f['nome']: _el(S).pop('finco')


def _p_larga(S, f): return None if not _olha(S, 'trov') and 'trovoada' not in _vistos(S) or f['sem_arma'] else '' if metal(S, f) and not f['arma']['distancia'] else 'a arma dele não chama raio'
def _p_escudo(S, f): return None if not _olha(S, 'trov') and 'trovoada' not in _vistos(S) or not f.get('escudo') else '' if metal(S, f) > metal(S, dict(f, escudo=None)) else 'o escudo dele não chama raio'
def _p_finca(S, f): return None if not _olha(S, 'trov') or f['sem_arma'] else '' if (S['itens'].get(f['arma']['item']) or {}).get('familia') and (f['arma'].get('haste') or f['arma'].get('golpe') == 'impacto') and metal(S, f) else 'só lança ou malho de ferro se finca'
def _p_risco(S, f): return None if not _riscos(S) else 'morto não apaga sal' if _morto(S, f) else '' if any(abs(x - f['x']) <= 1 for x in _riscos(S)) else 'o risco está longe'
def _p_carr(S, f): return '' if any(_carrega(S, o) for o in [f] + [o for o in _L().de_pe(S, f['lado']) if _L().dist(o, f) <= 1]) else None
def _p_parede(S, f): return None if not _olha(S, 'parede') else '' if any(abs(p[0] - f['x']) <= 1 for p in _olha(S, 'parede')) else 'a parede está longe do braço'
def _p_volta(S, f):
    if not _olha(S, 'parede'): return None
    if S.get('masmorra') or S['lugar'].get('largura'): return 'aqui não há por onde dar a volta: é derrubar'
    x = _atras(S, f); return 'a parede está longe' if x is None else '' if _L()._livre(S, f, x, False) == 'sim' else 'há gente do outro lado, em cima da passagem'
def _p_raiz(S, f): return None if not _olha(S, 'raiz') else 'falta fogo na mão' if 'tocha' not in (f.get('rx_leva') or ()) else '' if preso_na_raiz(S, f['x']) else 'é preciso estar em cima da raiz'
def _p_pano(S, f): return None if not _olha(S, 'sopro') else 'já está de pano na cara' if f.get('el_pano') else ''
def _p_veneno(S, f): return None if not _comendo(S, f) or not _dose(f) else ''
def _p_levanta(S, f): return None if f.get('el_reza') is None else ''
def _vistos(S): return [x[4:] for x in _olha(S, 'viu') or () if x.startswith('fei-')]
def _riscos(S): return [z[0] for z in _olha(S, 'risco') or () if z[1] >= S['r']]
def _carrega(S, o): return bool(o.get('el_carr') and _vale(o['el_carr'][1], S))
def _dose(f): return next((b for b, q in sorted((f.get('carga') or {}).items()) if q > 0 and b.partition(':')[0] == 'veneno'), None)
def _comendo(S, f):
    """quem come o prato de f agora, ou None"""
    p = _olha(S, 'prato'); q = _L().por_nome(S, p[0]) if p and _vale(p[1], S) else None
    return q if q and q['estado'] == 'pe' and q is not f and _L().dist(q, f) <= N['prato-alheio']['alc'] else None
def _atras(S, f):
    p = next((p for p in _olha(S, 'parede') or () if abs(p[0] - f['x']) == 1), None)
    return None if p is None else 2 * p[0] - f['x']


VERBOS = {'largar': ('largar ferro', _p_larga, 'o raio procura outro; você fica sem a arma até a trovoada acabar'), 'escudo': ('largar escudo', _p_escudo, 'um metal a menos em você; a Defesa que ele dava vai junto'), 'fincar': ('fincar arma', _p_finca, 'o raio cai nela, e não em você, que fica sem a arma até a trovoada acabar'), 'risco': ('apagar risco', _p_risco, 'os mortos voltam a passar'),
          'carr': ('arrancar carrapicho', _p_carr, 'sai, e leva 4% do PV'), 'parede': ('derrubar parede', _p_parede, 'um golpe nela; de impacto, vale dois'), 'volta': ('contornar parede', _p_volta, 'sai do outro lado'),
          'raiz': ('queimar raiz', _p_raiz, 'o chão solta'), 'pano': ('pano na cara', _p_pano, 'a próxima dose fica no pano'), 'veneno': ('beber veneno', _p_veneno, 'quem come o seu prato come isto também: gasta uma dose, e o veneno corre nos dois'),
          'levanta': ('parar de rezar', _p_levanta, 'levanta-se, sem gastar ação'), 'reza': ('rezar', lambda S, f: None if f.get('el_reza') is None else '', 'segue de joelhos')}


def caducou(S, f, ac):
    """(luta._decide) o que mudou entre a ordem e a vez: a espreita, o corte e o prego de quem já não está de pé não gastam a ação; vale a ordem de baixo"""
    if ac[0] != ACAO or ac[1] not in ('corta', 'olha', 'prego'): return False
    L = _L(); a = L.por_nome(S, ac[2])
    if a is not None and a['estado'] == 'pe' and a['lado'] != f['lado']: return False
    L._para(S, f, f"{ac[2]} já não está de pé: {f['nome']} não tem mais a quem olhar", so_controlado=True); return True


@G.em('luta.acao', O)
def _acao(S, f, ac):
    if ac[0] != ACAO: return False
    L, M, R = _L(), _M(), _R(); v = ac[1]; a = L.por_nome(S, ac[2]) if len(ac) > 2 and ac[2] else None
    if v in ('corta', 'olha', 'prego'):
        if a is None or a['estado'] != 'pe': L.diz(S, f"  {f['nome']} procura a boca de quem já não está de pé"); return True
        if v == 'olha':
            f['el_olha'] = [a['nome'], f.get('turnos_n', 0), '', f['pv']]; f['el_olhou'] = S['r']; M.conta(S, 'el_espreitas'); L.diz(S, f"  {f['nome']} não tira os olhos da boca de {a['nome']}"); a.get('controla') and L._para(S, a, f"{f['nome']} não tira os olhos da boca de {a['nome']}", so_controlado=True)
        elif v == 'prego':
            if (pq := _nao_prega(S, f, a)): L.diz(S, f"  {f['nome']} guarda o prego: {pq}"); return True
            f['el_pregou'] = True
            if f.get('el_pregos'): f['el_olha'] = [a['nome'], f.get('turnos_n', 0), 'prego', f['pv']]; L.diz(S, f"  {f['nome']} ergue um prego escuro, e olha a boca de {a['nome']}")
            else:
                iid, e = f['el_cheios'].pop(0); f.setdefault('el_gastos', []).append(iid); L.diz(S, f"  {f['nome']} atira o prego em {a['nome']}: o que ele bebeu sai de uma vez"); R.toca(S, f, a, e) or _solto(S, f, a, e)
        elif not a.get('canaliza'): L.diz(S, f"  {a['nome']} já não tem palavra na boca: {f['nome']} fica olhando")
        else:
            k = a['canaliza']['nome']
            if (pq := _nao_corta(S, f, a, k)): L.diz(S, f"  {f['nome']} não corta: {pq}"); return True
            if _corta(S, f, a, k):
                if _prende_chefe(S, a): a['canaliza']['r'] += 1; L.diz(S, f"    {a['nome']} engole a palavra, e recomeça: sai um turno depois")
                else: M.perde(S, a, f"{f['nome']} cortou")
        return True
    if v == 'reza':
        if f.get('el_reza') is not None: L.diz(S, f"  {f['nome']} segue de joelhos"); f.get('controla') and _ordem_reza(S, f)
        return True
    if v == 'levanta': _acaba_reza(S, f, 'levanta-se'); return True
    if VERBOS[v][1](S, f) != '': L.diz(S, f"  {f['nome']} não tem mais por que {VERBOS[v][0]}"); return True
    if f.get('controla') and (q := RESPONDE.get(v)) and q not in (_olha(S, 'respondeu') or ()): _el(S).setdefault('respondeu', []).append(q)
    if v == 'largar': f['sem_arma'] = True; f['atv_fora'] = True; f['el_larga'] = True; L.diz(S, f"  {f['nome']} larga o ferro aos pés")
    elif v == 'escudo': f['el_escudo'] = f['escudo']; f['escudo'] = None; L.diz(S, f"  {f['nome']} larga o escudo aos pés")
    elif v == 'fincar': f['sem_arma'] = True; f['atv_fora'] = True; f['el_larga'] = True; _el(S)['finco'] = [f['x'], f['nome']]; L.diz(S, f"  {f['nome']} finca a arma no chão da casa {f['x']}, e sai de perto dela")
    elif v == 'risco': x = next(x for x in _riscos(S) if abs(x - f['x']) <= 1); _el(S)['risco'] = [r for r in _el(S)['risco'] if r[0] != x]; L.diz(S, f"  {f['nome']} pisa o sal da casa {x} e o espalha")
    elif v == 'carr': o = next(o for o in [f] + [o for o in L.de_pe(S, f['lado']) if L.dist(o, f) <= 1] if _carrega(S, o)); _tira_carr(S, o, V.CARRAPICHO['arranca'], f"  {f['nome']} arranca o carrapicho" + ('' if o is f else f" de {o['nome']}"))
    elif v == 'parede': x = min((p[0] for p in _olha(S, 'parede')), key=lambda x: abs(x - f['x'])); w = L.arma_de(S, f); L.diz(S, f"  {f['nome']} bate na parede"); _bate_parede(S, x, V.PAREDE['impacto'] if w.get('golpe') == 'impacto' else 1)
    elif v == 'volta': de = f['x']; f['x'] = _atras(S, f); L.diz(S, f"  {f['nome']} contorna a parede (casa {f['x']})"); L._pisou(S, f, de, f['nome'])
    elif v == 'raiz': _el(S)['raiz'] = [z for z in _el(S)['raiz'] if not abs(z[0] - f['x']) <= z[1]]; L.diz(S, f"  {f['nome']} põe fogo na raiz: o chão solta")
    elif v == 'pano': f['el_pano'] = True; L.diz(S, f"  {f['nome']} amarra um pano molhado na cara")
    elif v == 'veneno':
        b = _dose(f); f['carga'][b] -= 1; g = f.setdefault('gastou', {}); g[b] = g.get(b, 0) + 1; q = _comendo(S, f); c = int(b.partition(':')[2]) if b.partition(':')[2].isdigit() else 0
        L.diz(S, f"  {f['nome']} bebe veneno, olhando para {q['nome']}")
        for o in (q, f): o['veneno'] = [max(1, int(o['pvmax'] * V.PRATO['veneno'])), 3]; o['veneno_cat'] = max(o.get('veneno_cat', 0), c)
        L.diz(S, f"    {q['nome']} come o prato inteiro, e o que havia nele"); _el(S).pop('prato', None)
    return True


def _solto(S, f, a, e):
    """o prego cheio que não achou reação: o toque seco da essência"""
    q = max(1, int(a['pvmax'] * V.PREGO['seco'])); a['pv'] -= q; a['agressor'] = f['nome']; _L().diz(S, f"    {q} em {a['nome']} ({max(a['pv'], 0)}/{a['pvmax']})")
    if a['pv'] <= 0: _L()._cai(S, a, q)


def _tira_carr(S, o, frac, txt):
    L = _L(); o.pop('el_carr', None); q = max(1, int(o['pvmax'] * frac)) if frac else 0; _L().diz(S, txt + (f' (−{q})' if q else '')); _R().tira(S, o, 'ancorado'); o['pv'] -= q
    if o['pv'] <= 0: L._cai(S, o, q)


# ---------- o turno e a rodada ----------
@G.em('luta.turno', O)
def _turno(S, f):
    L, M, R = _L(), _M(), _R(); _olhando(S, f)
    if f.get('el_cheio') == 'brejo' and f['veneno'] and f['veneno'][1] > 1: f['veneno'] = [f['veneno'][0], 1]
    if f.get('el_corte_r') is not None and f['el_corte_r'] < S['r']: f.pop('el_corte_r')
    q = f.get('el_aposta')
    if q and f['turnos_n'] > q[1]: f.pop('el_aposta'); L.diz(S, f"  {f['nome']} não bateu: a aposta de {q[2]} morre")
    if f.pop('el_deve', None): f['perde_turno'] = True; f['reac'] = 0; L.diz(S, f"  a hora que {f['nome']} tomou emprestada se cobra agora")
    if f.get('el_reza') is not None:
        o = S['ordens'].get(f['nome'])
        if f.get('controla') and not (isinstance(o, dict) and list(o.get('ac') or ())[:2] == [ACAO, 'reza']): _acaba_reza(S, f, 'a ordem é outra')
        elif f['mana'] < V.REZA['mana']: _acaba_reza(S, f, 'falta Mana')
        elif f['chao'] or f['atordoado'] or f.get('perde_turno'): _acaba_reza(S, f, 'não se aguenta de joelhos')
        else: f['mana'] -= V.REZA['mana']
    s = _olha(S, 'sopro')
    if s and s[1] >= S['r'] and abs(f['x'] - s[0]) <= V.SOPRO['casas'] and not M.sem_vida(f):
        if f.pop('el_pano', None): L.diz(S, f"  o pano na cara de {f['nome']} segura a nuvem"); return
        n = f['el_dose'] = f.get('el_dose', 0) + 1; por = L.por_nome(S, s[2])
        if n == 1: v = f['veneno'] or [0, 0]; f['veneno'] = [max(v[0], max(1, int(f['pvmax'] * V.SOPRO['veneno']))), max(v[1], 3)]; f['veneno_cat'] = max(f.get('veneno_cat', 0), s[3]); L.diz(S, f"  {f['nome']} respira a nuvem: a garganta fecha ({_g(f, 'envenenado')})")
        elif n == 2: R.poe(S, f, 'lento', 2, s[2]); L.diz(S, f"  {f['nome']} respira a nuvem outra vez: as pernas pesam")
        elif M.tira_turno(S, f, 'respira a nuvem pela terceira vez, e dorme em pé', expoe=False): f['dorme'] = True


def _vento_dx(S): v = _olha(S, 'vento'); return 0 if v not in ('A', 'B') or not _ceu_aberto(S) else 1 if v == 'B' else -1


@G.em('luta.fecha_rodada', O)
def _fecha(S):
    L, M = _L(), _M(); e = S.get('el')
    if not e: return
    r = S['r']; t = e.get('trov')
    if t and not S['fim'] and t[1] >= r: _raio(S, t)
    if t and t[1] <= r:
        e.pop('trov')
        for f in S['L']:
            if f.pop('el_larga', None): f.pop('atv_fora', None)
            _pega_escudo(f)
        e.pop('finco', None)
    s = e.get('sopro')
    if s:
        s[0] += _vento_dx(S)
        if s[1] <= r or 'chuva' in S['tempo']: e.pop('sopro'); L.diz(S, '  a nuvem parda assenta')
    for k, i in (('dobra', 2), ('prato', 1)):
        if e.get(k) and e[k][i] <= r: e.pop(k); L.diz(S, {'dobra': '  a dobra do chão se desfaz', 'prato': '  cada um volta a comer do seu prato'}[k])
    if e.get('redea') and e['redea'][1] <= r: e.pop('redea'); e['vento'] = e.pop('vento_era', None); _alcances(S); L.diz(S, '  o vento larga a rédea')
    for k in ('raiz', 'risco', 'surda'):
        if e.get(k): e[k] = [z for z in e[k] if z[{'raiz': 2, 'risco': 1, 'surda': 2}[k]] > r] or e.pop(k) and None
        if k in e and not e[k]: e.pop(k)
    if 'surda' not in e:
        for f in S['L']:
            if 'el_est' in f: f['est'] = {**f.pop('el_est'), **(f.get('est') or {})}
    for f in S['L']:
        if f.get('el_carr') and f['el_carr'][1] <= r: f.pop('el_carr')
        if f.get('el_chumbo') is not None and f['el_chumbo'] <= r: f.pop('el_chumbo'); f['fol'] -= V.CHUMBO_COBRA; f['estado'] == 'pe' and L.diz(S, f"  o chumbo larga {f['nome']}, e leva {V.CHUMBO_COBRA} de fôlego")
        q = f.get('el_era')
        if q and q[1] <= f['turnos_n'] and f['estado'] == 'pe' and not S['fim']:
            f.pop('el_era')
            f['lado'] = q[0]; f['controla'] = q[2]; L.diz(S, f"  {f['nome']} acorda do que ouviu, e volta para os seus")
            L._fim(S)


def _raio(S, t):
    """um raio por rodada, num corpo só. O primeiro é o grande, e tira 1 ação; os outros são menores, e não tiram, caiam em quem caírem (e o que cai longe, ou na arma fincada, também se gastou): o que a trovoada tira ao todo
    não cresce com os corpos que há"""
    L, M = _L(), _M(); ps = [(metal(S, f), f) for f in _vivos(S)]; m = max([q for q, _ in ps] + [0]); fi = _olha(S, 'finco'); por = L.por_nome(S, t[0]); n = t[5]; t[5] += 1; e = None
    alto = lambda f: (L._no_ar(S, f) or S['lugar'].get('alto') == f['lado'], f['pvmax'], f['nome'])
    if fi and V.METAL['fincado'] >= m: e = max((f for _, f in ps if f['x'] == fi[0]), key=lambda f: (metal(S, f), alto(f)), default=None); L.diz(S, f"  o raio cai na arma fincada, na casa {fi[0]}" + (f", e passa a {e['nome']}" if e else ''))
    elif m <= 0: L.diz(S, '  o raio não acha ferro, e cai longe')
    else: e = max((f for q, f in ps if q == m), key=alto); L.diz(S, f"  o raio procura ferro, e acha {e['nome']} ({m} de metal)")
    if e is None: return
    M.conta(S, 'el_raios'); era = S.get('rx_dentro'); S['rx_dentro'] = True      # este raio desce pelo ferro ao chão: não salta pela água, nem pela luz, nem pela chapa. Com a reação, na chuva, três corpos levavam mais do dobro de um
    try: M.fere(S, por, e, M._dano(S, por, e, V.TROVOADA['depois' if n else 'dado'], t[2], t[3], t[4], False), False, 'trovoada', t[2])
    finally: S.pop('rx_dentro') if era is None else S.update(rx_dentro=era)
    if e['estado'] == 'pe' and not n: e['atordoado'] = max(e['atordoado'], 1); L.diz(S, f"    {e['nome']} fica {_g(e, 'tonto')} (perde 1 ação)")
    L._fim(S)


# ---------- o chão ----------
def _pega_escudo(f):
    q = f.pop('el_escudo', None)
    if q and not f.get('escudo'): f['escudo'] = q


@G.em('luta.acaba', O)
def _acaba(S): _de_volta(S)


def _de_volta(S):
    """a luta fechou: quem largou o escudo o apanha do chão; e quem estava do lado trocado volta a ser de quem era, e vai embora"""
    for f in S['L']:
        _pega_escudo(f)
        q = f.pop('el_era', None)
        if q: f['lado'] = q[0]; f['controla'] = q[2]; f.update(estado='fugiu', fugiu=True) if f['estado'] == 'pe' and q[0] != S.get('fim') else None


@G.em('luta.barra', O)
def _barra(S, f, nx):
    e = S.get('el')
    if not e: return False
    return any(p[0] == nx for p in e.get('parede') or ())


@G.em('luta.passo', O)
def _passo(p, S, f):
    if f.get('el_cheio') == 'fundo' and p > 1: p -= 1
    if not S.get('el'): return p
    if _olha(S, 'atola'): p = min(p, 1)
    if _olha(S, 'raiz') and preso_na_raiz(S, f['x']): p = min(p, 1)
    if _olha(S, 'redea') and _olha(S, 'vento') == f['lado'] and p > 1 and f.get('el_vento') != f['turnos_n']: p -= 1      # contra o vento: o primeiro passo do turno; quem já o venceu, anda
    return p


@G.em('luta.pisou', O)
def _pisou(S, f, de):
    if _olha(S, 'redea') and S.get('anda') == f['nome']: f['el_vento'] = f['turnos_n']
    if f.get('el_carr') and _carrega(S, f) and S.get('anda') == f['nome'] and f['estado'] == 'pe':
        q = max(1, int(f['pvmax'] * V.CARRAPICHO['passo'])); f['pv'] -= q; _M().conta(S, 'el_carrapicho', q)
        if f['pv'] <= 0: _L().diz(S, f"    o carrapicho abre a perna de {f['nome']}"); _L()._cai(S, f, q); return True
    if _olha(S, 'risco') and f['x'] in _riscos(S) and _morto(S, f): _salga(S, f, _el(S)['risco'][0], True); return True      # quem cruza paga, e o passo acaba ali
    d = _olha(S, 'dobra')
    if d and d[2] >= S['r'] and f['x'] in d[:2] and f.get('el_dob') != S['r'] and f['estado'] == 'pe':
        x = d[1] if f['x'] == d[0] else d[0]
        if pode_ir(S, f, x) is None and _L()._livre(S, f, x, False) == 'sim': f['el_dob'] = S['r']; de_ = f['x']; f['x'] = x; _L().diz(S, f"    {f['nome']} entra na casa {de_} e sai na {x}"); return True
    return False


@G.em('luta.recusa', O)
def _recusa(S, f, ac):
    """parede, hora surda, joelhos: o que a ação não atravessa. Pergunta: não muda nada"""
    e = S.get('el')
    if f.get('el_reza') is not None and ac[0] in ('golpe', 'anda', 'lanca', 'bebe', 'atira', 'hab', 'fugir') and not f.get('controla'): return f"{f['nome']} está de joelhos"
    if not e: return None
    if ac[0] == 'bebe' and surdo(S, f['x']): return 'a poção não faz nada nesta hora: a magia dela dorme'
    a = ac[1] if ac[0] == 'golpe' and isinstance(ac[1], dict) else _L().por_nome(S, ac[2]) if ac[0] == 'lanca' and ac[2] else None
    x = a['x'] if a else ac[3] if ac[0] == 'lanca' and ac[3] is not None else None
    if x is None: return None
    if e.get('parede') and _muro(S, f['x'], x) is not None: return f"{f['nome']} não alcança: a parede está no meio"
    return None


# ---------- a conta do golpe ----------
def _contra_vento(S, f, w):
    """o tiro de f sai contra a rédea, e ela ainda leva flecha? São os primeiros VENTO['tiros'] tiros ao todo, seja de quem for: um arco ou cinco, o que o vento tira é o mesmo; depois todos já corrigem a mira"""
    q = _olha(S, 'redea'); return bool(q and w and w.get('distancia') and _olha(S, 'vento') == f['lado'] and q[2] < V.VENTO['tiros'])


def _atirou(S, a, w):
    if not _contra_vento(S, a, w): return
    q = _el(S)['redea']; q[2] += 1
    if q[2] >= V.VENTO['tiros']: _L().diz(S, '    os arcos já conhecem o vento: daqui em diante corrigem a mira')


def _de_chumbo(S, f): return f.get('el_chumbo') is not None and f['el_chumbo'] >= S['r'] and bool(_R().esta(S, f, 'pesado'))      # o amigo que aceitou o peso; o vento que o solta leva também o golpe


@G.em('luta.fixo', O)
def _fixo(S, f, qual, w, alvo):
    v = 0
    if qual == 'acerto' and _contra_vento(S, f, w): v += V.VENTO['tiro']
    if qual == 'defesa':
        if f.get('el_reza') is not None: v += V.REZA['defesa']
        if f.get('el_ferr') and f.get('escudo') and _L().inteiro(S, f['escudo']['item']): v -= f['escudo']['bonus'] * (1 - _podre(f, V.FERRUGEM['protecao']))
    return v


@G.em('luta.pilha', O)
def _pilha(S, a, e, w):
    q = a.get('el_aposta'); v = q[0] if q else 0; perto = not w.get('distancia') and not w.get('area')
    if perto and _de_chumbo(S, a): v += V.CHUMBO
    if a.get('el_hora') == S['r'] and not (w and w.get('distancia')): v += V.HORA      # a flecha, uma vez solta, já não é da hora de quem a soltou
    return v


@G.em('luta.protecao', O)
def _protecao(p, S, a, e, w, pc):
    if e.get('el_ferr'): p *= _podre(e, V.FERRUGEM['protecao'])
    if e.get('el_sino') is not None and e['el_sino'] >= S['r'] and (pc is None or pc.get('material') == 'placa' or not e['partes']): p *= 1 - V.SINO['corta']
    return p


@G.em('luta.dano', O)
def _dano(d, S, a, e, w): return d * _podre(a, V.FERRUGEM['arma']) if a.get('el_ferr') and w and not (S['itens'].get(w.get('item')) or {}).get('nome') == 'as mãos' else d


@G.em('luta.dado', O)
def _dado(j, S, a, e, w, df, bon):
    q = a.get('el_costas')
    if not q or q[0] != e['nome'] or q[1] < S['r'] or w.get('distancia'): return j
    return dict(j, total=j['total'] + max(0, _L().guarda_de(S, e)[0]) * V.SOMBRA['apara'])


def _apostou(S, a, acertou):
    q = a.pop('el_aposta', None)
    if not q: return
    L = _L(); por = L.por_nome(S, q[2]); amigo = por is None or por['lado'] == a['lado']
    if acertou: L.diz(S, f"    a aposta de {q[2]} " + ('se paga' if amigo else 'se vira contra ele') + f": +{q[0]:.0%}"); return
    a['aberto'] = max(a['aberto'], S['r'] + 1); L.diz(S, f"    a aposta de {q[2]} " + ('se perde' if amigo else 'se paga') + f": {a['nome']} fica {_g(a, 'aberto')}")


@G.em('luta.golpeou', O)
def _golpeou(S, a, e, w, dano, parte): a.pop('el_costas', None); _atirou(S, a, w); _peso_bom(S, a, w, e); _apostou(S, a, True); _abala(S, e, dano, a); _bateu_no_sal(S, a, e, w)


@G.em('luta.errou', O)
def _errou(S, a, e, w): a.pop('el_costas', None); _atirou(S, a, w); _peso_bom(S, a, w); _apostou(S, a, False); _bateu_no_sal(S, a, e, w)


def _peso_bom(S, a, w, e=None):
    """o peso que ele aceitou desce com a arma: o golpe não lhe custa o fôlego que custa ao inimigo pesado (cobra-se quando o peso larga: _fecha), e o primeiro que acerta em cada um lhe abre a guarda"""
    if not _de_chumbo(S, a) or w.get('area'): return
    a['fol'] += 1
    if e is not None and not w.get('distancia') and e['estado'] == 'pe' and not e.get('el_baque'): e['el_baque'] = True; e['aberto'] = max(e['aberto'], S['r'] + 1); _L().diz(S, f"    o peso do golpe abre a guarda de {e['nome']}")


def _bateu_no_sal(S, a, e, w):
    """o morto que bate por cima do risco (ou em quem está em cima dele) paga também"""
    if _olha(S, 'risco') and not w.get('distancia') and a['estado'] == 'pe' and any(min(a['x'], e['x']) <= z <= max(a['x'], e['x']) and z != a['x'] for z in _riscos(S)) and _morto(S, a): _salga(S, a, _el(S)['risco'][0])


@G.em('luta.feiticou', O)
def _feiticou(S, a, e, dano, k, elem):
    _abala(S, e, dano, a)
    if elem != 'fogo' and ess(k) != 'fogo': return
    if e.get('el_carr'): _tira_carr(S, e, 0, f"    o fogo come o carrapicho de {e['nome']}")
    s = _olha(S, 'sopro')
    if s and abs(e['x'] - s[0]) <= V.SOPRO['casas']:
        L, M = _L(), _M(); _el(S).pop('sopro'); L.diz(S, '    a nuvem parda pega fogo de uma vez')
        for o in [o for o in _vivos(S) if abs(o['x'] - s[0]) <= V.SOPRO['casas']]: M.fere(S, a, o, max(1, int(o['pvmax'] * V.SOPRO['estoura'])), False, 'sopro-do-cogumelo', s[3])


def _abala(S, e, dano, a=None):
    """quem reza e apanha testa a concentração; quem espreita e apanha baixa os olhos"""
    if dano <= 0: return
    q = _olhando(S, e) if e.get('el_olha') else None
    if e.get('el_reza') is None or e['estado'] != 'pe' or e is a: return
    L = _L(); t = sum(L.d20x()) + sum(L.d20x()) + L.d4_de(e, 'Vontade') + e['vontade_b'] + _maos(e, 'fé')
    if t < V.REZA['contra']: _acaba_reza(S, e, f"o golpe o tirou da reza ({L._n(t)} contra {V.REZA['contra']})")
    else: L.diz(S, f"    {e['nome']} segue rezando ({L._n(t)} contra {V.REZA['contra']})")


def nao_mata(S, e):
    """(luta._cai) quem a derruba é um dos seus, virado pela voz: a mão dele para antes do fim, e quem cai fica caído e firme"""
    a = _L().por_nome(S, e.get('agressor')) if e.get('agressor') else None; q = a and a is not e and a.get('el_era')
    return bool(q and q[0] == (e.get('el_era') or [e['lado']])[0])


@G.em('luta.cai', O)
def _cai(S, e, dano):
    """o golpe que derrubaria um dos seus, com alguém rezando perto: 1 de PV, e quem reza paga"""
    L = _L()
    for o in L.de_pe(S, e['lado']):
        if o is e or o.get('el_reza') is None or L.dist(o, e) > V.REZA['casas']: continue
        o['el_reza'] += 1; q = max(1, int(o['pvmax'] * V.REZA['custo'])); _M().conta(S, 'el_salvos'); L.diz(S, f"    {e['nome']} devia cair, e não cai: {o['nome']} geme de joelhos (−{q})")
        e['pv'] = 1; o['pv'] -= q
        if o['el_reza'] == V.REZA['graves']: o['feridas'].append(['tronco', True]); L.diz(S, f"    e o corpo de {o['nome']} cobra: abre-se nele uma ferida grave")
        if o['pv'] <= 0: _acaba_reza(S, o, 'o corpo não aguenta'); L._cai(S, o, q)
        elif o.pop('el_reza1', None): _acaba_reza(S, o, 'a palavra só dava para uma queda')
        return True
    return False


@G.em('luta.cura', O)
def _cura(g, S, e, de, tipo, k):
    if g <= 0: return g
    if tipo in ('magia', 'poção') and surdo(S, e['x']): return 0
    if tipo == 'magia' and _olha(S, 'meio') and _pela_metade(S, de, k) and _TM().FEITICOS.get(k, {}).get('tipo') == 'cura': g = g / 2
    if tipo == 'magia' and e['x'] in _riscos(S): g = g // 2
    p = _olha(S, 'prato'); q = _L().por_nome(S, p[0]) if p and _vale(p[1], S) else None
    if q and q is not e and q['estado'] == 'pe' and _L().dist(q, e) <= N['prato-alheio']['alc']:
        import tabelas as T_; teto = max(0, int(q['pvmax'] * T_.CURA_TETO) - q.get('curado', 0)); n = max(0, min(int(g), q['pvmax'] - q['pv'], teto)); q['pv'] += n; q['curado'] = q.get('curado', 0) + n; _M().conta(S, 'el_prato', n)
        _L().diz(S, f"    o que era de {e['nome']} vai para {q['nome']} (+{n}: {q['pv']}/{q['pvmax']})"); return 0
    if tipo in ('magia', 'poção'): e['el_curado'] = e.get('el_curado', 0) + int(g)
    return g


# ---------- QUEM NÃO TEM ORDEM: a gente do mundo usa as mesmas coisas ----------
def _colado(S, f): return any(_L().dist(f, e) <= 1 for e in _L().inimigos(S, f))
def _grosso(S, f): return (f['pv'] / f['pvmax']) * f['pvmax'] * (1 + T.RD[_L().arma_de(S, f)['cat']] / 20 if hasattr(T, 'RD') else 1)
def _chance_firmeza(S, f, k, e): return T.chance_teste(math.ceil(_M().firmeza(S, e, k) - _M().conj(S, f, k, None)[0]))


@G.em('luta.decide', O)
def _decide(S, f, pagou):
    L, M, R = _L(), _M(), _R(); e = S.get('el') or {}
    if f['estado'] != 'pe' or f['fol'] <= 0 or f['chao']: return None
    if f.get('el_reza') is not None: return (ACAO, 'reza', None)
    ini = L.inimigos(S, f)
    if not ini: return None
    if f.get('bicho') and not f.get('feiticos'): return _contra_parede(S, f, ini)
    if (q := _resposta(S, f, ini, e)): return q
    if f.get('_a_mais'): return None
    if (f.get('feiticos') and surdo(S, f['x'], True)):                  # a hora surda: o mago larga a palavra e recua
        if not f.get('foco'): return None
        d = min(L.dist(f, x) for x in ini); al = L.alvos(S, f, L.arma_de(S, f)); tras = -L.frente(f)
        if al: return ('golpe', min(al, key=lambda x: x[0]['pv'] / x[0]['pvmax'])[0])
        return ('anda', tras, True, None) if d <= 3 and not L._nao_anda(S, f) and L._livre(S, f, f['x'] + tras, False) else ('espera',)
    if (q := _rob_prego(S, f, ini)): return q
    if (q := f.get('el_costas')) and q[1] >= S['r']:                    # saiu da sombra: o golpe, e não outra palavra
        x = next((x[0] for x in L.alvos(S, f, L.arma_de(S, f)) if x[0]['nome'] == q[0]), None)
        if x: return ('golpe', x)
    if not f.get('feiticos') or R.esta(S, f, 'calado') or M.ve(f, 'mudo'): return None
    return _rob_luz(S, f, ini) or _rob_corte(S, f, ini) or _rob(S, f, ini)


def _rob_luz(S, f, ini):
    """alguém saiu de uma sombra e não foi dos seus: quem sabe `luz` a acende, e a sombra acaba para todos"""
    M = _M(); k = 'luz'
    if k not in f['feiticos'] or not _escuro(S) or not any('sombra-a-sombra' in (x.get('el_viu') or ()) for x in ini) or M._ac(k) > f.get('_restam', 0) or f.get('mana', 0) < M.custo_ja(S, f, k) or _colado(S, f) or any('sombra-a-sombra' in (x.get('feiticos') or ()) for x in _meus(S, f)): return None
    return ('lanca', k, None, None, {})


def _contra_parede(S, f, ini):
    """a parede entre ele e todos os outros: chega a ela, dá a volta ou a derruba"""
    L = _L(); ps = _olha(S, 'parede')
    if not ps or f.get('sopro') or L._nao_anda(S, f): return None
    perto = min(ini, key=lambda x: L.dist(f, x)); m = _muro(S, f['x'], perto['x'])
    if m is None: return None
    if (q := _espera_atras(S, f, m, ini)): return q
    if abs(m - f['x']) > 1: dx = 1 if m > f['x'] else -1; return ('anda', dx, False, None) if L._livre(S, f, f['x'] + dx, True) else ('espera',)
    return (ACAO, 'volta', None) if _p_volta(S, f) == '' else (ACAO, 'parede', None)


def _espera_atras(S, f, m, ini):
    """a parede é dos seus, e os arcos estão do outro lado: quem luta de perto espera ali, por umas rodadas, que eles venham dar a volta"""
    p = next((p for p in _olha(S, 'parede') or () if p[0] == m), None)
    if not p or p[2:3] != [f['lado']] or S['r'] > p[3] + V.ROB['atras'] or _tiro(S, f) or len(deste_lado(S, f, ini)) < len(ini) or not any(_tiro(S, x) for x in ini): return None
    return ('folego',) if f['fol'] < f['folmax'] else ('espera',)


def _resposta(S, f, ini, e):
    """a resposta de quem não tem ordem ao que os feitiços novos põem no campo: uma por turno, e só quando pesa"""
    if not e: return None
    if (q := _contra_parede(S, f, ini)): return q
    if e.get('trov') and f['lado'] != (_L().por_nome(S, e['trov'][0]) or f)['lado'] and metal(S, f) and not f['sem_arma'] and not _colado(S, f):
        m = metal(S, f)
        if m == max(metal(S, x) for x in _vivos(S)) and _p_finca(S, f) == '' and not e.get('finco') and (f.get('arma2') or f['pv'] < f['pvmax'] * V.ROB['finca']):      # quem não tem outra arma não luta de mãos vazias por medo de um raio: só quando o próximo o mata
            return (ACAO, 'fincar', None)
    if e.get('sopro') and not f.get('el_pano') and abs(f['x'] - e['sopro'][0]) <= V.SOPRO['casas'] and f.get('el_dose', 0) == 2: return (ACAO, 'pano', None)
    if _riscos(S) and not _morto(S, f) and not _colado(S, f) and any(_morto(S, x) for x in _L().de_pe(S, f['lado'])) and _p_risco(S, f) == '' and not _M().tem_magia(f): return (ACAO, 'risco', None)
    if e.get('prato') and _dose(f) and _comendo(S, f) and _comendo(S, f)['lado'] != f['lado'] and f['pv'] > f['pvmax'] * 0.5: return (ACAO, 'veneno', None)
    return None


def _rob_prego(S, f, ini):
    if not f.get('el_pregos') and not f.get('el_cheios') or f.get('el_pregou') or _colado(S, f): return None
    c = [x for x in ini if x.get('el_viu') and _nao_prega(S, f, x) is None and not _surdo_a(x)]
    return (ACAO, 'prego', max(c, key=lambda x: len(x['el_viu']))['nome']) if c else None


def _surdo_a(x): return bool((x.get('est') or {}).get('mudo'))


def _rob_corte(S, f, ini):
    """mago, curandeiro e bruxa olham quem já mostrou o feitiço que eles conhecem: se têm a Mana, ninguém colado, e a conta presta. Quem corta tudo o tempo todo não faz mais nada: uma espreita a cada três rodadas"""
    L = _L()
    for a in sorted(ini, key=lambda a: L.dist(f, a)):
        if not a.get('canaliza') or not a.get('canaliza', {}).get('r'): continue
        k = a['canaliza']['nome']
        if _nao_corta(S, f, a, k) is None and chance_corte(S, f, a, k) >= V.ROB['corta'] and not any(_corta_ja(S, o, a) for o in L.de_pe(S, f['lado']) if o is not f): return (ACAO, 'corta', a['nome'])
    if f.get('_restam', 0) > 1: return None                  # olhar custa a ação mais barata do turno: antes, o feitiço bom
    if _colado(S, f) or f.get('el_olhou', -9) > S['r'] - V.ROB['folga'] or _olhando(S, f) or any(_olhando(S, o) for o in L.de_pe(S, f['lado'])): return None
    for a in sorted(ini, key=lambda a: L.dist(f, a)):
        if _surdo_a(a) or a.get('canaliza') or a.get('mana', 0) < 2: continue
        ks = [k for k in a.get('el_viu') or () if T.FEITICOS.get(k, {}).get('grau', 0) >= V.ROB['grau'] or (_TM().FEITICOS.get(k) or {}).get('tipo') == 'cura' and any(x['pv'] < x['pvmax'] * 0.6 for x in L.de_pe(S, a['lado']))]
        if any(_nao_corta(S, f, a, k) is None and chance_corte(S, f, a, k) >= V.ROB['olha'] for k in ks): return (ACAO, 'olha', a['nome'])
    return None


def _corta_ja(S, o, a): q = _olhando(S, o); return bool(q and q[0] == a['nome'])


def _rob(S, f, ini):
    """os 27 na mão de quem não tem ordem: o primeiro que serve à cena. Cada um uma vez a cada tantas rodadas"""
    M, TM = _M(), _TM(); usou = f.get('el_rob') or {}
    for k in ORDEM_ROB:
        if k in V.PERGUNTA and any(x.get('controla') for x in S['L'] if x['lado'] == f['lado']): continue      # o que gasta para sempre o que é dos seus, só por ordem de quem joga
        if k not in (f.get('feiticos') or ()) or usou.get(k, -99) > S['r'] - V.ROB['de_novo'].get(k, V.ROB['de_novo']['*']): continue
        g = T.FEITICOS[k]['grau']
        if M._ac(k) > f.get('_restam', 0) or f.get('mana', 0) < M.custo_ja(S, f, k) or M.falta_mao(f, k, None) or _colado(S, f) and k not in COLADO_VALE: continue
        r = ROB[k](S, f, ini)
        if not r: continue
        alvo, casa, campo = r; a = _L().por_nome(S, alvo) if alvo else None
        if a and _L().dist(f, a) > max(1, N[k]['alc']) or casa is not None and abs(casa - f['x']) > N[k]['alc'] or atoa(S, f, k, a, campo, casa): continue
        f['el_rob'] = {**usou, k: S['r']}; return ('lanca', k, alvo, casa, dict(campo=campo))
    return None


def _meus(S, f, eu=True): return [x for x in _L().de_pe(S, f['lado']) if eu or x is not f]
def _tiro(S, x): return bool(_L().arma_de(S, x)['distancia'])


def _r_chama(S, f, ini):
    """a arma do seu, no chão com o inimigo em cima; senão, o frasco de quem já sangra e ainda pode beber"""
    a = next((x for x in _meus(S, f) if x['sem_arma'] and not x.get('el_larga') and _perto(S, x, ini) <= 2), None) or next((x for x in ini if _frasco(x) and _frasco(x).startswith('cura') and x['pv'] < x['pvmax'] * 0.6 and _L().dist(f, x) <= 6), None)
    return (a['nome'], None, None) if a else None
def _perto(S, x, ini): return min(_L().dist(x, e) for e in ini)
def _r_chumbo(S, f, ini):
    """o amigo de perto que ainda vai agir nesta rodada e alcança alguém; senão, quem voa sozinho (medido, contra o que voa o golpe pesado de um amigo paga mais do que o descer)"""
    L = _L(); R = _R(); a = next((x for x in _meus(S, f, False) if not _tiro(S, x) and not x.get('foco') and x['nome'] in S['fila'] and x['fol'] >= x['folmax'] * 0.4 and L.dist(f, x) <= 6 and _perto(S, x, ini) <= L._passo(S, x) + 1 and not R.esta(S, x, 'pesado')), None)
    a = a or next((x for x in ini if L._no_ar(S, x) and len(ini) == 1 and L.dist(f, x) <= 6 and _chance_firmeza(S, f, 'mão-de-chumbo', x) >= 0.5), None)
    return (a['nome'], None, None) if a else None
def _r_contra(S, f, ini):
    a = next((x for x in ini if x.get('canaliza') is None and x.get('mana', 0) >= 4 and any(T.FEITICOS.get(k, {}).get('grau', 0) >= 2 for k in x.get('el_viu') or ()) and _L().dist(f, x) <= 8), None)
    return (a['nome'], None, None) if a and not _colado(S, f) and chance_corte(S, f, a, 'bola-de-fogo', True) >= 0.5 else None
def _r_vento(S, f, ini):
    e = S.get('el') or {}; tiros = sum(_tiro(S, x) for x in ini); meus = sum(_tiro(S, x) for x in _meus(S, f))
    return (None, None, None) if tiros > meus or tiros >= 2 and tiros == meus or e.get('sopro') and e.get('vento') == f['lado'] else None
def _r_hora(S, f, ini):
    L = _L(); c = [x for x in _meus(S, f, False) if x['nome'] not in S['fila'] and L.dist(f, x) <= 4 and not _tiro(S, x)      # só a quem já agiu: a quem ainda vai agir, a hora emprestada é a dele mesmo
          and not x.get('foco') and _colado(S, x) and x['fol'] > x['folmax'] * 0.5]
    if not c: return None
    a = max(c, key=lambda x: (x['pvmax'], x['nome'])); al = [e for e, _ in L.alvos(S, a, L.arma_de(S, a))]
    return (a['nome'], None, None) if al and min(e['pv'] / e['pvmax'] for e in al) <= V.ROB['hora'] and f['pv'] > 0 else None
def _r_dobra(S, f, ini):
    """de junto do mais forte dos seus que ainda não se bate até junto do arco ou do mago deles. Nunca ao lado de quem lança: é porta para os dois lados"""
    L = _L(); tras = [x for x in ini if (_tiro(S, x) or x.get('foco')) and not any(L.dist(x, o) <= 1 for o in _meus(S, f))]; frente = [x for x in _meus(S, f, False) if not _tiro(S, x) and not x.get('foco') and not _colado(S, x)]
    oc = {x['x'] for x in _vivos(S)}; alc = N['dobra']['alc']
    for t in sorted(tras, key=lambda x: (x['pv'], x['nome'])):
        for a in sorted(frente, key=lambda x: (-x['pvmax'], x['nome'])):
            dx = 1 if t['x'] > a['x'] else -1; p = a['x'] + dx
            for q in (t['x'] - dx, t['x'] + dx):
                if p not in oc and q not in oc and 4 <= abs(p - q) <= alc and abs(p - f['x']) > 1 and abs(q - f['x']) <= alc: return None, None, [p, q]
    return None
def _r_trov(S, f, ini):
    """o turno que ela gasta só se paga com o de ferro ainda a caminho, e com os seus batendo de longe: com um dos seus indo ao encontro dele, medido, não paga; sozinho, só do nível 30 para cima"""
    L = _L(); v = max([metal(S, x) for x in _meus(S, f)] or [0]) + 2; q = [x for x in ini if metal(S, x) >= v]; return (None, None, None) if q and (f['nivel'] >= 30 or len(_meus(S, f)) > 1) and all(L.dist(f, x) > 3 for x in ini) and all(_tiro(S, x) or x.get('foco') for x in S['L'] if x['lado'] == f['lado'] and x is not f) else None      # o que já caiu também conta: sem ele na frente, o turno vale mais noutra coisa
def _r_surda(S, f, ini):
    mana = lambda xs: sum(x.get('mana') or 0 for x in xs); ferro = lambda xs: sum(x['pv'] / x['pvmax'] for x in xs if not x.get('foco') and not x.get('feiticos')); reza = lambda xs: sum(1 for x in xs if x.get('feiticos') and (x.get('mana') or 0) >= 4)
    return (None, None, None) if mana(ini) > 1.3 * mana(_meus(S, f, False)) + 6 and ferro(_meus(S, f)) > ferro(ini) and reza(ini) >= reza(_meus(S, f)) + 2 else None      # dois que lançam a mais do outro lado: por um só, calar também a própria boca não paga
def _r_risco(S, f, ini):
    L = _L(); m = [x for x in ini if _morto(S, x)]; h = [x for x in _meus(S, f) if x['pv'] < x['pvmax'] * 0.7]
    if not m: return None
    p = min(m, key=lambda x: L.dist(f, x))
    if L.dist(f, p) == 2 and p['x'] not in _riscos(S): return (None, p['x'], None)      # debaixo dos pés dele: o sal queima e o empurra
    if not h: return None
    dx = 1 if p['x'] > f['x'] else -1; c = next((f['x'] + dx * i for i in (1, 2) if not any(x['x'] == f['x'] + dx * i for x in _vivos(S))), None)
    return (None, c if c is not None else p['x'], None) if L.dist(f, p) <= 3 and (c is not None or L.dist(f, p) <= 2) else None
def _r_sino(S, f, ini):
    L = _L(); d = V.SINO['casas']; duro = [x for x in ini if L.dist(f, x) <= d and _sai_do_ferro(S, x)]; meu = [x for x in _meus(S, f, False) if L.dist(f, x) <= d and _sai_do_ferro(S, x)]
    return (None, None, None) if len(duro) >= 2 and len(meu) < len(duro) or any(x.get('canaliza') and L.dist(f, x) <= d for x in ini) and not meu else None
def _r_reza(S, f, ini):
    """os dele já sangram, ou são menos do que os do outro lado (a reza leva um turno a sair: esperar a ferida é tarde)"""
    L = _L(); ps = [x for x in _meus(S, f, False) if L.dist(f, x) <= V.REZA['casas']]
    return (None, None, None) if ps and (len(ps) > 1 and len(ini) > len(ps) or any(x['pv'] < x['pvmax'] * V.ROB['reza'] for x in ps)) and not any(L.dist(f, x) <= 1 for x in ini) and f['pv'] > f['pvmax'] * 0.4 else None
def _r_casa(S, f, ini):
    meus = [x for x in S['L'] if x['lado'] == f['lado']]; ch = [x for x in meus if x['estado'] in ('caido', 'morto')]
    return (None, None, None) if len(meus) > 1 and len(ch) * 2 >= len(meus) and len(ini) > len(meus) - len(ch) else None
def _r_enxurrada(S, f, ini):
    L = _L(); dx = L.frente(f); d = lambda s: [x for x in _vivos(S) if 0 < (x['x'] - f['x']) * s <= 5 and x is not f]; best = None
    for s in (dx, -dx):
        q = d(s); n = sum(-1.5 if x['lado'] == f['lado'] else not x.get('el_agua') for x in q); arde = any(x['lado'] == f['lado'] and any(y[2] == 'fogo' for y in x['filetes']) for x in q)
        if q and (n >= 2 or arde and n > -2 or n >= 1 and any(o.get('feiticos') and any(ess(k) == 'raio' for k in o['feiticos']) for o in _meus(S, f))) and (best is None or n > best[0]): best = (n, q)
    if not best or not _agua(S) and f.get('mana', 0) < 7: return None
    a = next((x for x in best[1] if x['lado'] != f['lado']), None); return (a['nome'], None, None) if a else None
def _r_carr(S, f, ini):
    """quem salta, ou está para fugir. Em quem só vem andando não paga: a Mana faltava às setas, e a grade achou até −11"""
    L = _L(); c = [x for x in ini if not x.get('el_carr') and L.dist(f, x) <= 6 and (x.get('el_saltou') or x['pv'] < x['pvmax'] * 0.4 and x.get('moral') != 'firme') and _chance_firmeza(S, f, 'carrapicho', x) >= 0.5]
    return (min(c, key=lambda x: x['pv'])['nome'], None, None) if c else None
def _r_raiz(S, f, ini):
    """um deles já saltou para cima dos seus: prende o chão de quem lança, e o próximo não vem. (Prender quem salta para fugir não paga: o salto lhe custava mais do que valia)"""
    return (None, f['x'], None) if any(x.get('el_saltou') and not (x.get('foco') or _tiro(S, x)) for x in ini) and not preso_na_raiz(S, f['x']) else None
def _r_parede(S, f, ini):
    """contra os arcos, enquanto ninguém dos dois lados se tocou: a parede tapa a mira, e para atirar eles têm de vir dar a volta, onde o ferro dos seus espera. Entre quem já se bate ela não ajuda ninguém"""
    L = _L(); meus = _meus(S, f); dx = L.frente(f); d = lambda o: (o['x'] - f['x']) * dx; tiros = sum(_tiro(S, x) for x in ini); ferro = [x for x in meus if not _tiro(S, x) and not x.get('foco')]
    if _olha(S, 'parede') or not ferro or tiros * 2 < len(ini) or any(_tiro(S, x) for x in meus): return None
    i = max(d(o) for o in meus) + 1
    return (None, f['x'] + dx * i, None) if 0 < i <= N['parede-de-terra']['alc'] and all(d(o) > i + 1 for o in ini) else None
def _r_sopro(S, f, ini):
    """dois ou mais do outro lado juntos, e ninguém dos seus que tenha de entrar na nuvem para bater"""
    L = _L(); d = V.SOPRO['casas']; v = _vento_dx(S); melhor = None
    if any(not _tiro(S, o) and not o.get('foco') for o in _meus(S, f)): return None
    for x in {o['x'] for o in ini}:
        q = [o for o in ini if abs(o['x'] - x) <= d and not _M().sem_vida(o)]; m = [o for o in _meus(S, f) if abs(o['x'] - x) <= d or v and 0 <= (o['x'] - x) * v <= 4]
        if len(q) >= 2 and not m and (melhor is None or len(q) > melhor[0]): melhor = (len(q), x)
    return (None, melhor[1], None) if melhor else None
def _r_ferrugem(S, f, ini):
    d = V.FERRUGEM['casas']; me = sum(1 for o in ini if not o.get('el_ferr') and metal(S, o) >= 2)
    if me < 2: return None
    a = max(ini, key=lambda x: sum(1 for o in ini if abs(o['x'] - x['x']) <= d and metal(S, o) >= 2) - 1.5 * sum(1 for o in _meus(S, f) if abs(o['x'] - x['x']) <= d and _enferruja(S, o)))
    n, m = sum(1 for o in ini if abs(o['x'] - a['x']) <= d and metal(S, o) >= 2), sum(1 for o in _meus(S, f) if abs(o['x'] - a['x']) <= d and _enferruja(S, o))
    return (a['nome'], None, None) if n >= 2 and m <= n - 2 else None      # dois de ferro a mais do que os seus: com um só a mais, medido, não paga
def _r_aposta(S, f, ini):
    L = _L(); best = None
    if f.get('el_apostas'): return None                      # a segunda paga metade
    for a in _vivos(S):
        if a is f or a.get('el_aposta') or L.dist(f, a) > 6 or a['chao'] or a['fol'] <= 0: continue
        w = L.arma_de(S, a)
        if w['distancia'] and a['recarga']: continue
        al = [e for e, _ in L.alvos(S, a, w)]
        if not al: continue
        e = min(al, key=lambda x: x['pv'] / x['pvmax']); ch = L.chance(L.defesa_de(S, e) - w['acerto']); amigo = a['lado'] == f['lado']; q = ch if amigo else 1 - ch - 0.2      # o golpe dobrado contra os seus custa mais do que vale a guarda aberta dele
        if q >= V.ROB['aposta'] and (best is None or q > best[0]): best = (q, a['nome'], ['acerta' if amigo else 'erra'])
    return (best[1], None, best[2]) if best else None
def _r_sombra(S, f, ini):
    L = _L()
    if not _escuro(S) or f.get('maestria', 0) < 4 or _tiro(S, f): return None      # às costas de alguém, só quem bate com ferro
    c = [x for x in ini if L.dist(f, x) >= 3 and (x.get('foco') or _tiro(S, x)) and not x.get('el_sombra') and not atoa(S, f, 'sombra-a-sombra', x)]; return (min(c, key=lambda x: x['pv'])['nome'], None, None) if c else None
def _r_troca(S, f, ini):
    p = lambda x: 3 * sum(g for _, g in x['feridas'][x.get('feridas_antes', 0):]) + len(x['filetes']) + (2 if x.get('sangra') else 0)
    m = [x for x in _meus(S, f) if _sangra(x) and _L().dist(f, x) <= 4]; d = [x for x in ini if _sangra(x) and _L().dist(f, x) <= 4]
    if not m or not d: return None
    a, b = max(m, key=p), min(d, key=p); return (a['nome'], None, [b['nome']]) if p(a) >= p(b) + 2 and _chance_firmeza(S, f, 'ferida-trocada', b) >= 0.4 else None
def _r_prato(S, f, ini):
    cura = lambda x: x.get('mana', 0) >= 3 and any((_TM().FEITICOS.get(k) or {}).get('tipo') == 'cura' for k in x.get('el_viu') or ()); L = _L()
    return (None, None, None) if any(cura(x) for x in ini) and any(x['pv'] < x['pvmax'] * 0.6 and x.get('curado', 0) < x['pvmax'] * 0.3 and L.dist(f, x) <= 4 for x in ini) else None
def _chance_voz(S, f, x): M = _M(); k = 'voz-de-dentro'; return T.chance_teste(math.ceil(M.firmeza(S, x, k) - V.VOZ['certo'] - M.conj(S, f, k, None)[0]))      # com o motivo certo
def _r_voz(S, f, ini):
    """a única da luta: em quem a chance é boa, e antes em quem vira do que em quem só hesita"""
    k = 'voz-de-dentro'; best = None
    for x in ini:
        if not x.get('el_lido') or x.get('el_imune') or _L().dist(f, x) > N[k]['alc'] or atoa(S, f, k, x): continue
        ch = _chance_voz(S, f, x); v = ch * (1 if _so_hesita(S, f, x) else 2)
        if ch >= V.ROB['voz'] and (best is None or v > best[0]): best = (v, x)
    return (best[1]['nome'], None, [motivo(best[1])]) if best else None


ROB = {'chama-mão': _r_chama, 'mão-de-chumbo': _r_chumbo, 'contra-palavra': _r_contra, 'rédea-do-vento': _r_vento, 'hora-emprestada': _r_hora, 'dobra': _r_dobra, 'trovoada': _r_trov, 'hora-surda': _r_surda, 'risco-de-sal': _r_risco,
       'sino-de-guerra': _r_sino, 'enquanto-eu-rezar': _r_reza, 'volta-para-casa': _r_casa, 'enxurrada': _r_enxurrada, 'carrapicho': _r_carr, 'raiz-mestra': _r_raiz, 'parede-de-terra': _r_parede, 'sopro-do-cogumelo': _r_sopro,
       'ferrugem': _r_ferrugem, 'aposta': _r_aposta, 'sombra-a-sombra': _r_sombra, 'ferida-trocada': _r_troca, 'prato-alheio': _r_prato, 'voz-de-dentro': _r_voz}
COLADO_VALE = ('volta-para-casa', 'sombra-a-sombra', 'chama-mão', *V.SOLTAS)      # os que quem não tem ordem lança mesmo com o inimigo colado
ORDEM_ROB = ('volta-para-casa', 'enquanto-eu-rezar', 'voz-de-dentro', 'chama-mão', 'trovoada', 'ferrugem', 'hora-surda', 'risco-de-sal', 'sino-de-guerra', 'prato-alheio', 'ferida-trocada', 'hora-emprestada', 'rédea-do-vento', 'sopro-do-cogumelo',
             'parede-de-terra', 'enxurrada', 'dobra', 'contra-palavra', 'mão-de-chumbo', 'carrapicho', 'raiz-mestra', 'aposta', 'sombra-a-sombra')
assert set(ORDEM_ROB) == set(ROB) == set(SOLTA)


def em_quem(S, f, k, al):
    """(agora._em_quem) a cauda da ordem que a mesa escreve para k, e em quem: (pessoa, ' em NOME'), ou None se agora ele não faria nada. A mesma leitura de quem não tem ordem; se ela cala, o primeiro alvo em que serve"""
    L = _L(); ini = sorted(L.inimigos(S, f), key=lambda e: (L.dist(f, e), e['nome'])); tipo = V.ALVO[k]; alc = max(1, N[k]['alc']) if N[k]['alc'] else 99
    if 'L' not in N[k]['onde'] or not ini: return None
    vai = ' vai' if k in V.PERGUNTA else ''      # a linha da mesa já diz a perda ao lado
    if tipo == 'nada': return None if atoa(S, f, k) else (al or f, vai)
    if k == 'dobra' and _olha(S, 'dobra') and _vale(_olha(S, 'dobra')[2], S): return None      # já há uma aberta: mudá-la de lugar é ordem de quem quer
    r = ROB[k](S if k == 'hora-emprestada' else _por_agir(S), f, ini)      # a hora emprestada quer quem já agiu
    if r:
        a = L.por_nome(S, r[0]) if r[0] else None
        if a and L.dist(f, a) > alc or r[1] is not None and abs(r[1] - f['x']) > alc or atoa(S, f, k, a, r[2], r[1]): r = None
    if not r:
        meus = sorted(_meus(S, f, False), key=lambda x: (L.dist(f, x), x['nome'])); t = {'inimigo': ini, 'amigo': meus, 'qualquer': ini + meus + [f]}.get(tipo)
        if k == 'chama-mão': t = [x for x in [f] + meus if x['sem_arma']] + ini
        if k == 'ferida-trocada':
            r = next(((a['nome'], None, [b['nome']]) for a in [f] + meus for b in ini if L.dist(f, a) <= alc and not atoa(S, f, k, a, [b['nome']])), None)
        elif k == 'dobra':
            c = [x for x in _livres(S, f, alc)]; r = next(((None, None, [x, y]) for x in c if abs(x - f['x']) == 2 for y in reversed(c) if abs(x - y) >= 4 and not atoa(S, f, k, None, [x, y])), None)
        elif k == 'raiz-mestra': r = next(((None, e['x'], None) for e in ini if L.dist(f, e) <= alc and not atoa(S, f, k, None, None, e['x'])), None)
        elif k == 'sopro-do-cogumelo': r = next(((None, e['x'], None) for e in ini if L.dist(f, e) <= alc and not _M().sem_vida(e) and not atoa(S, f, k, None, None, e['x'])), None)
        elif tipo == 'casa': dx = 1 if ini[0]['x'] >= f['x'] else -1; r = next(((None, c, None) for c in sorted(_livres(S, f, alc), key=lambda c: ((c - f['x']) * dx < 0, abs(c - f['x']))) if not atoa(S, f, k, None, None, c)), None)
        else:
            a = next((x for x in t if L.dist(f, x) <= alc and not atoa(S, f, k, x) and not (k == 'sombra-a-sombra' and x.get('el_sombra')) and not (k == 'enxurrada' and x.get('el_agua'))), None)
            if a is None: return None
            r = (a['nome'], None, ['acerta' if a['lado'] == f['lado'] else 'erra'] if k == 'aposta' else [motivo(a) if a.get('el_lido') else 'MOTIVO'] if k == 'voz-de-dentro' else None)
    if not r: return None
    a = L.por_nome(S, r[0]) if r[0] else al or f
    if k == 'dobra': return a, f' casa {r[2][0]} casa {r[2][1]}'
    if tipo == 'casa': return a, f' casa {r[1]}'
    return a, f" em {r[0]}" + (f' {r[2][0]}' if k == 'aposta' else f' com {r[2][0]}' if k == 'ferida-trocada' else f' dizendo {r[2][0]}' if k == 'voz-de-dentro' else '') + vai


def _por_agir(S): return S if S['fila'] else dict(S, fila=[x['nome'] for x in S['L']])      # entre as rodadas, todos ainda vão agir
def ressalva(S, f, k):
    """o aviso na linha da mesa (na frente: o fim da frase a mesa corta), quando o feitiço serve mas quem sabe usá-lo não o lançaria agora: o que ele quer para pagar o turno"""
    t = V.RESSALVA.get(k); L = _L()
    if k == 'voz-de-dentro':
        q = em_quem(S, f, k, None); x = q and q[0]
        if not x: return ''
        xs = [x] + [y for y in sorted(L.inimigos(S, f), key=lambda y: (L.dist(f, y), y['nome'])) if y is not x and L.dist(f, y) <= N[k]['alc'] and not atoa(S, f, k, y)][:2]; cego = [y['nome'] for y in xs if not (y.get('el_sin') or y.get('el_lido'))]
        return 'dito o motivo certo, ' + ', '.join(f"{_chance_voz(S, f, y):.0%} de {y['nome']} ceder" for y in xs) + (f"; e o rosto de {' e de '.join(cego)} não diz qual: é às cegas" if cego else '') + '; '
    if not t or ROB[k](_por_agir(S), f, sorted(L.inimigos(S, f), key=lambda e: (L.dist(f, e), e['nome']))): return ''
    return f'agora não paga: {t}; '


def _resto_de(S, f, k, forcado=None):
    """quanto de resto este feitiço deixa no corpo de quem o lança nesta luta: a conta do lance (_lancou), que também é a da tela. `forcado`: None, o que a mão dele manda agora"""
    m = _E(); g = T.FEITICOS.get(k, {}).get('grau', 0)
    if not f.get('id') or g not in V.RESTO['grau'] or not ess(k) or m and hasattr(m, 'bebe') and m.bebe(S, k): return 0
    return V.RESTO['grau'][g] + (V.RESTO['forcado'] if (_M().falta_mao(f, k) > 0 if forcado is None else forcado) else 0)
def _divida_de(p, k):
    import tabelas_magia_mundo as W; x = T.FEITICOS.get(k) or {}; return W.DIVIDA_GRAU.get(x.get('grau', 0), 0) if x.get('de') == 'pacto' and p.get('tradicao') == 'pacto' else 0
def osso_diz(k): return f", e deixa {V.RESTO['grau'][T.FEITICOS[k]['grau']] + V.RESTO['forcado']} de resto no corpo" if (T.FEITICOS.get(k) or {}).get('grau') in V.RESTO['grau'] and ess(k) else ''
def _passa_diz(a, cb): return f', e passa da conta ({sum(a.values())}, e aguenta {cb}): à meia-noite, {V.TRANSBORDA[familia(_maior(a))]}' if sum(a.values()) > cb else ''
def _resto_diz(S, f, e, n):
    """o resto que entra, ao lado da ordem: com o que já há no corpo, o que esta luta já pôs e a nódoa do chão. Passando da conta, o que a meia-noite leva"""
    if not n or 'el_corpo' not in f: return f'{n} de resto no corpo' if n else ''
    r0, cb, nod = f['el_corpo']; da = dict((_olha(S, 'resto') or {}).get(f['nome']) or {}); n += familia(e) in nod and e not in da; a = dict(r0)
    for x, q in da.items(): a = _junta(a, {x: q + (familia(x) in nod)})[0]
    a, come = _junta(a, {e: n})
    return f'{n} de resto no corpo' + (f"; o contrário se come, {V.RESTO['come'] * come:.0%} do PV" if come else '') + _passa_diz(a, cb)
def perde(S, f, k):
    """(agora._magia) o que o feitiço tira de quem lança e dos seus, e que não volta quando ele acaba: vai ao lado da ordem, em toda linha da tela"""
    if not S.get('var'): return ''
    r = _resto_diz(S, f, ess(k), _resto_de(S, f, k)); d = _divida_de(f, k)
    return '; '.join(x for x in (V.PERDE.get(k), k == 'chama-mão' and f['sem_arma'] and f"{V.CHAMA['fere']:.0%} do PV, se a lâmina cortar a palma", k == 'enxurrada' and not _agua(S) and 'mais 2 de Mana, sem água por perto', k == 'parede-de-terra' and _olha(S, 'estrada') and f"esta estrada, fechada {V.PAREDE['dias']} dias",
                                 k == 'sino-de-guerra' and isinstance(S.get('masmorra'), str) and 'o segredo: a masmorra inteira ouve', r, d and f'{d} de dívida') if x)


def lembra(k): return f' (sobrou turno: `lancar {k} ... e depois ORDEM` o usa inteiro)' if k in V.ACOES else ''


def cauda(S, f, k=None):
    """' e depois ORDEM', na linha do que gasta 1 ação (o feitiço curto, a palavra solta, que a devolve; sem `k`, a espreita, o corte, o prego e as respostas) de quem não tem ordem que fique: sem outra ordem, o resto do turno se perdia.
    Quem luta de longe lança; quem luta de longe e não tem com que, segura; os outros atacam"""
    if k is not None and k not in V.ACOES: return ''
    L, M = _L(), _M(); fica = next((o for o in L._fila(S, f) if not L.de_uma_vez(o)), None)
    if fica and fica.get('acao') != 'segurar': return ''
    if not M.de_longe(S, f): return ' e depois segurar' if f.get('foco') and _mao_vazia(S, f) else ' e depois atacar'
    k2 = next((x for x in sorted(f.get('feiticos') or (), key=lambda x: T.FEITICOS[x]['grau']) if (M.TM.FEITICOS.get(x) or {}).get('tipo') == 'dano' and 'dado_outro' not in M.TM.FEITICOS[x] and f.get('mana', 0) >= (M.custo_ja(S, f, k) if k else 0) + M.custo_ja(S, f, x)), None)
    return f' e depois lancar {k2} sempre' if k2 else ' e depois segurar'


def _mao_vazia(S, f):
    """a arma da mão é o foco (o cajado, a varinha): quem não tem feitiço que fira não vai bater com ele"""
    i = (f.get('arma') or {}).get('item'); return i is None or i == f['foco'] or (S['itens'].get(i) or {}).get('familia') == 'punho'


def _livres(S, f, alc):
    ate = max([x['x'] for x in S['L']] + [f['x']]) + 3; de = min([x['x'] for x in S['L']] + [f['x']]) - 3; oc = {x['x'] for x in S['L'] if x['estado'] in ('pe', 'caido')}
    return [c for c in range(max(de, f['x'] - alc), min(ate, f['x'] + alc) + 1) if c not in oc and not (c < 0 and S.get('masmorra'))]


def saltou(S, f):
    """(quem salta avisa: o passo curto, a sombra, o golpe que troca de lugar) quem se viu saltar atrai a raiz e o carrapicho"""
    f['el_saltou'] = True


# ---------- a luta que abre, e o que se vê dela ----------
def _mot_de(E, pid):
    """por que esta pessoa luta: o que a alma dela quer, teme ou deve, dito num dos seis; None se nada se sabe"""
    d = ((E['gente'][pid].get('marca') or {}).get('alma') or {})
    if not isinstance(d, dict): return None
    try: import lacos_var; al = lacos_var.alavanca(E, pid)
    except Exception: return None      # sem alma posta, não há alavanca
    for parte, k, _ in al:
        m = {'deve': 'prata', 'esconde': 'medo', 'teme': 'medo'}.get(parte) or next((m for m, ks in V.MOTIVO_DE.items() if str(k) in ks), 'casa')
        return m
    return None


@G.em('luta.cenario', O)
def _cenario(E, S, C):
    import estado; eu = estado.eu(E); L_ = E['itens']['itens']; hoje = E['relogio']['dia']
    fala = any('voz-de-dentro' in (f.get('feiticos') or ()) for f in S['L'])
    for f in S['L']:
        pid = f.get('id'); p = E['gente'].get(pid)
        if not p: continue
        fs = f.get('feiticos') or (); m = p.get('marca') or {}
        if pid == eu: f['el_eu'] = True
        if 'risco-de-sal' in fs: f['el_sal'] = int((p.get('carga') or {}).get('sal', 0))
        if 'volta-para-casa' in fs:
            s = (p.get('voto') or {}).get('santuario'); d = _caminho_blocos(E, estado.onde(E, pid), s) if s else None
            f['el_voto'] = None if not s else 'espera' if (m.get('el_casa') or -999) > hoje - V.FORA_LUTA['casa_espera'] else 'longe' if d is None or d > V.FORA_LUTA['nus'] else s
        if fala:
            k = _mot_de(E, pid)
            if k: f['el_mot'] = k
            if eu and pid != eu and _conhece(E, eu, pid): f['el_imune'] = True
        ps = _pecas(E, pid, 'prego-cego')
        if ps: f['el_pregos'] = [i for i in ps if not _pc(E, i).get('cheio')]; f['el_cheios'] = [[i, _pc(E, i)['cheio']] for i in ps if _pc(E, i).get('cheio')]
        _corpo_luta(E, S, f, p)
    if any('volta-para-casa' in (f.get('feiticos') or ()) and f['lado'] == 'A' for f in S['L']):
        for f in S['L']:
            if f['lado'] == 'A' and f.get('id') in E['gente'] and (t := {b: n for b, n in (E['gente'][f['id']].get('carga') or {}).items() if n > 0}): f['el_leva'] = t
    if (E['lugares'].get(estado.onde(E, eu) if eu in E['gente'] else None) or {}).get('tipo') == 'estrada' and any('parede-de-terra' in (f.get('feiticos') or ()) for f in S['L']): _el(S)['estrada'] = True
    if fala: _le_rostos(S)      # antes da primeira parada: quem escolhe o motivo já viu o rosto


def _carga_diz(c): return ', '.join(f'{q:g} de {_S().nome_bem(b)}' for b, q in sorted(c.items()) if q > 0)


def _conhece(E, eu, pid):
    try: import alma; return bool(alma.sabe_parte(E, eu, pid, 'esconde') or alma.sabe_parte(E, eu, pid, 'quer'))
    except (ImportError, KeyError, TypeError): return False


def _caminho_blocos(E, de, para):
    import regiao
    if de == para: return 0
    c = regiao.caminho(E, de, para) if de in E['lugares'] and para in E['lugares'] else None
    return sum(E['lugares'][e]['longe'] for e, _ in c) if c else None


@G.em('luta.abre', O)
def _abre(S):
    if not _olha(S, 'leu'): _le_rostos(S)      # a luta do banco, que não passa pelo cenário


def _le_rostos(S):
    """o sinal de por que cada um luta: quem fala por dentro o lê na cara do outro, se tem olho para isso. Um dado por luta, na abertura"""
    L = _L()
    for l in 'AB':
        olho = max([f['percep_b'] + _maos(f, 'pacto') for f in L.de_pe(S, l) if 'voz-de-dentro' in (f.get('feiticos') or ())] + [-99])
        if olho == -99: continue
        _el(S)['leu'] = True
        for e in L.de_pe(S, _outro(l)):
            if e.get('bicho') or _M().sem_vida(e): continue
            if sum(L.d20x()) + sum(L.d20x()) + olho >= V.VOZ['le']: e['el_sin' if l == 'A' else 'el_lido'] = True


def _fala_luta(S, k):
    """a mesa pode dizer o nome k? (alguém do lado de quem joga o sabe, ou a luta já o mostrou)"""
    return 'fei-' + k in (_olha(S, 'viu') or ()) or any(k in (f.get('feiticos') or ()) for f in S['L'] if f['lado'] == 'A')


@G.em('luta.linha', O)
def _linha(S, f):
    out = []; q = f.get('el_olha')
    if q and f['estado'] == 'pe' and f.get('turnos_n', 0) <= q[1]: out.append(f"não tira os olhos da boca de {q[0]}")
    if f.get('el_reza') is not None: out.append('de joelhos, rezando')
    if _carrega(S, f): out.append('com um carrapicho grudado')
    if f.get('el_ferr'): out.append('o ferro e o couro podres')
    if f.get('el_sino') is not None and f['el_sino'] >= S['r']: out.append('trincado')
    if f.get('el_deve'): out.append('deve a próxima hora')
    if f.get('el_aposta'): out.append(f"há aposta no próximo golpe {_g(f, 'dele')}")
    if f.get('el_pano'): out.append('pano na cara')
    if f.get('el_sin') and f['lado'] == 'B' and not f.get('el_ouviu'): out.append(V.MOTIVO[motivo(f)][1])
    if f.get('controla') and (f.get('el_pregos') or f.get('el_cheios')): out.append(f"prego cego: {len(f.get('el_pregos') or ())} vazio{_s(len(f.get('el_pregos') or ()))}, {len(f.get('el_cheios') or ())} cheio{_s(len(f.get('el_cheios') or ()))}")
    return out


@G.em('luta.lugar', O)
def _lugar(S):
    e = S.get('el') or {}; out = []; r = lambda ate: f"{ate - S['r'] + 1} rodada{_s(ate - S['r'] + 1)}"
    out += [f"parede de terra na casa {p[0]} (aguenta {p[1]})" for p in e.get('parede') or ()] + [f"risco de sal na casa {x}" for x in _riscos(S)]
    out += [f"raiz da casa {z[0] - z[1]} à {z[0] + z[1]} ({r(z[2])}): ninguém salta" for z in e.get('raiz') or () if z[2] >= S['r']]
    if e.get('dobra') and e['dobra'][2] >= S['r']: out.append(f"dobra: a casa {e['dobra'][0]} e a casa {e['dobra'][1]} são a mesma ({r(e['dobra'][2])})")
    if e.get('sopro') and e['sopro'][1] >= S['r']: out.append(f"nuvem parda da casa {e['sopro'][0] - V.SOPRO['casas']} à {e['sopro'][0] + V.SOPRO['casas']}")
    if e.get('trov') and e['trov'][1] >= S['r']: ps = [(metal(S, f), f['pvmax'], f['nome']) for f in _vivos(S)]; m = max(ps); out.append(f"trovoada ({r(e['trov'][1])}): " + (f"há arma fincada na casa {e['finco'][0]}" if e.get('finco') else f"quem leva mais ferro agora é {m[2]}" if m[0] else 'ninguém leva ferro'))
    if any(z[1] >= 99 and z[2] >= S['r'] for z in e.get('surda') or ()): out.append(f"hora surda ({r(max(z[2] for z in e['surda'] if z[1] >= 99))}): magia nenhuma, de lado nenhum")
    if e.get('redea') and e['redea'][1] >= S['r']: out.append(f"o vento sopra contra {_quem_lado(S, e['vento'])}, seguro por {e['redea'][0]} ({r(e['redea'][1])})")
    if e.get('prato') and _vale(e['prato'][1], S): out.append(f"o que curar alguém perto de {e['prato'][0]} cura a ele")
    return out


@G.em('luta.opcoes', O)
def _opcoes(S, f):
    """cortar, espreitar, prego e as respostas: só o que presta agora, ou o que falta por pouco (com o porquê)"""
    L = _L(); out = []; ln = lambda k, nome, ordem, faz, preco='1 ação', pode=True, porque='': out.append(dict(k='el_' + k, nome=nome, ordem=ordem if pode else '', faz=faz if pode else '', preco=preco if pode else '', pode=pode, porque=porque))
    if f['estado'] != 'pe' or f['chao']: return out
    ini = sorted(L.inimigos(S, f), key=lambda e: (L.dist(f, e), e['nome']))
    dep = cauda(S, f)
    for a in [e for e in ini if e.get('canaliza')]:
        k = a['canaliza']['nome']; pq = _nao_corta(S, f, a, k)
        if pq and (chave(f, k) is None and not _palavras(f)): continue
        if pq: ln('corta', f"Cortar a palavra de {a['nome']}", '', '', pode=False, porque=pq)
        else: ln('corta', f"Cortar a palavra de {a['nome']}", f"cortar {a['nome']}{dep}", f"o feitiço dele não sai ({chance_corte(S, f, a, k):.0%}); quem erra feio engasga", f"1 ação e {T.FEITICOS[k]['grau'] + 1} de Mana"); out[-1].update(perde=_resto_diz(S, f, _ess_corte(f, k), V.RESTO['corte']) + ', se cortar' if T.FEITICOS[k]['grau'] >= 3 and f.get('id') else '')
    if _palavras(f) and f.get('mana', 0) >= 2:
        for a in [e for e in ini if not e.get('canaliza') and _lanca_se_ve(e) and L.dist(f, e) <= V.CORTE['casas'] and _ve(S, f, e)][:2]:
            ks = [k for k in a.get('el_viu') or () if T.FEITICOS.get(k, {}).get('grau', 0) >= 1 and _nao_corta(S, f, a, k) is None]
            ln('olha', f"Espreitar {a['nome']}", f"espreitar {a['nome']}{dep}", 'se ele lançar até o seu próximo turno, e você tiver a palavra certa, ela se corta' + (f" ({_M().dito(S, a, ks[0])}: {chance_corte(S, f, a, ks[0]):.0%})" if ks else ''), '1 ação; e a Mana, se cortar')
    if f.get('el_pregos') or f.get('el_cheios'):
        a = next((e for e in ini if (_lanca_se_ve(e) if f.get('el_pregos') else True) and _nao_prega(S, f, e) is None), None)
        if a: ln('prego', f"Prego cego em {a['nome']}", f"prego em {a['nome']}{dep}", 'o primeiro feitiço dele, até grau 3, entra no ferro' if f.get('el_pregos') else 'solta de uma vez o que ele bebeu', '1 ação, um por luta'); out[-1].update(perde='o prego, se a palavra for de grau 4' if f.get('el_pregos') else 'o prego') if a else None
        elif ini: ln('prego', 'Prego cego', '', '', pode=False, porque=_nao_prega(S, f, ini[0]) or 'ninguém aqui lança')
    for v, (pal, pode, faz) in VERBOS.items():
        if v == 'reza': continue
        q = pode(S, f)
        if q is None: continue
        if v in ('largar', 'escudo', 'fincar', 'pano', 'risco', 'veneno') and not _vale_a_pena(S, f, v): continue
        ln(v, pal.capitalize(), pal + (dep if v not in ('levanta', 'largar', 'fincar') else ''), faz, 'nada' if v == 'levanta' else '1 ação', q == '', q)
    k = 'voz-de-dentro'      # a ordem dela leva uma palavra que só o jogador escolhe: uma linha só dela (`fixa`: a leitura não a corta), com a forma, os seis motivos, a chance e o que custa
    if k in (f.get('feiticos') or ()) and f.get('mana', 0) >= _M().custo_ja(S, f, k) and (z := em_quem(S, f, k, None)) and z[1].endswith('MOTIVO'):
        out.append(dict(k='el_voz', nome='', ordem='', faz=f"`lancar {k}{z[1]}` (MOTIVO é um destes: {', '.join(V.MOTIVO)}) · {ressalva(S, f, k)[:-2]}; errado, a confusão é sua · custa {_M().custo_ja(S, f, k)} de Mana" + ('; ' + y if (y := perde(S, f, k)) else ''), preco='', pode=True, porque='', pronta=True, fixa=True))
    return out


def _palavras(f): return any(T.FEITICOS.get(x, {}).get('grau', 0) >= 1 and x not in T.TRUQUES for x in f.get('feiticos') or ())
def _lanca_se_ve(e): return bool(e.get('foco') or e.get('el_viu') or _M().magia_a_vista(e) or e.get('feiticos') and e.get('mana_max'))      # a Mana escrita no quadro (o mesmo que o magia.linha e a leitura olham): há feitiço, vê-se; qual, não
def _vale_a_pena(S, f, v):
    if v in ('largar', 'escudo', 'fincar'): return bool(_olha(S, 'trov')) and metal(S, f) >= max(metal(S, x) for x in _vivos(S)) - 1
    if v == 'pano': return abs(f['x'] - _olha(S, 'sopro')[0]) <= V.SOPRO['casas'] + 1
    if v == 'risco': return any(_morto(S, x) for x in _L().de_pe(S, f['lado']))
    q = _comendo(S, f); return v != 'veneno' or bool(q and q['lado'] != f['lado'])


@G.em('luta.ato', O)
def _ato(S, f, ac):
    if ac[0] != ACAO: return None
    return dict(corta=('corta a palavra de {a}', 'cortam a palavra de {a}'), olha=('não tira os olhos da boca de {a}', 'não tiram os olhos da boca de {a}'), prego=('ergue um prego escuro contra {a}', 'erguem um prego escuro contra {a}'),
                reza=('reza, de joelhos', 'rezam, de joelhos')).get(ac[1], (VERBOS[ac[1]][0].replace('largar', 'larga o').replace('fincar', 'finca a').replace('apagar', 'apaga o').replace('arrancar', 'arranca o').replace('derrubar', 'derruba a').replace('contornar', 'contorna a')
                .replace('queimar', 'queima a').replace('beber', 'bebe').replace('pano na', 'amarra pano na'),) * 2)


# ---------- depois da luta ----------
RESPONDE = {'largar': 'trovoada', 'escudo': 'trovoada', 'fincar': 'trovoada', 'risco': 'risco-de-sal', 'carr': 'carrapicho', 'parede': 'parede-de-terra', 'volta': 'parede-de-terra', 'raiz': 'raiz-mestra', 'pano': 'sopro-do-cogumelo', 'veneno': 'prato-alheio'}      # o verbo que responde a cada um: usá-lo abre a resposta na página


def _abre_pagina(E, pid, k, resposta=False, sabe=None):
    """os efeitos que escrevem a página k, ou que a completam: o feitiço visto em outra mão deixa o nome e o efeito; o que ele estraga e como se responde, só a quem o sabe (a resposta, também a quem respondeu certo)"""
    import caderno
    p = E['gente'][pid]; x = k[4:]; ja = (_m(p).get('caderno') or {}).get('comb/' + k); t = pagina(k, x in N and x in (p.get('feiticos') or ()) if sabe is None else sabe, resposta)
    if ja is None: return caderno.aprende(E, pid, 'comb/' + k, t)
    era = ja.get('t', '') if isinstance(ja, dict) else ''; return [['pessoa', pid, f'marca.caderno.comb/{k}', 'poe', dict(ja, t=t)]] if x in N and era.count(': ?.') > t.count(': ?.') else []


def pagina(k, sabe=True, resposta=False):
    """a página do que se viu na luta ('corte', 'resto', 'fei-FEITIÇO'); do feitiço que ele não sabe, o defeito e a resposta ficam em '?'"""
    if k in V.PAGINA: return V.PAGINA[k]
    d = N[k[4:]]; lim = lambda t: t.replace('**', '').rstrip('.'); return f"{d['nome']}: {lim(d['regra'])}. " + (f"Custa {_pagina_custa(k[4:])}. " if sabe else '') + f"O que estraga: {lim(d['defeito']) if sabe else '?'}. O que responde: {lim(d['resposta']) if sabe or resposta else '?'}."


def _pagina_custa(k):
    import tabelas_magia_mundo as W; d = N[k]; g = d['grau']; r = V.RESTO['grau'].get(g); v = d['trad'] == 'pacto' and W.DIVIDA_GRAU.get(g)
    return f"{d['mana']} de Mana" + (f', e deixa {r} de resto no corpo de quem o lança ({r + V.RESTO["forcado"]} com mão menor que {_TM().MAO[g]}, ou no osso)' if r else '') + (f'; e {v} de dívida' if v else '')


def paginas_de(E, pid, f, sabe=None):
    """os efeitos que abrem no caderno de pid o que o feitiço f pede que se saiba antes de o lançar: a página inteira dele, se é um dos novos, e a do resto, se é forte"""
    if f not in T.FEITICOS: return []
    import caderno
    return (_abre_pagina(E, pid, 'fei-' + f, sabe=sabe) if f in N else []) + (caderno.aprende(E, pid, 'comb/resto', pagina('resto')) if T.FEITICOS[f]['grau'] in V.RESTO['grau'] and ess(f) else [])


def aprendeu(E, pid, f):
    """(magia_mundo.estudar e aprende, reinos_cidades) quem joga, ou quem anda com ele, acaba de aprender f: a página se abre na hora, e o que ela diz vai junto do APRENDEU"""
    if not G.vale(E) or f not in T.FEITICOS or pid not in E['gente']: return ''
    eu = pid if _p(E, pid).get('jogador') else _S().eu(E)
    if eu not in E['gente'] or eu != pid and pid not in _seus(E, eu): return ''
    ef = paginas_de(E, eu, f, True); _ap(E, ef, f"{_nm(E, eu)} escreve no caderno o que {_M().nome(f)} faz e cobra", onde=_p(E, eu).get('lugar'), quem=[eu])
    return ''.join('\nNo caderno: ' + x[4]['t'] for x in ef)

def _somado(ja, i): return sum(e[4] for e in ja if e[:4] == ['item', i, 'dur', 'soma'])


@G.em('luta.volta', O)
def _volta(E, S, f, pid, ja):
    _de_volta(S)
    p = E['gente'][pid]; ef = []; L_ = E['itens']['itens']
    if f.get('controla') or p.get('jogador'):
        for k in _olha(S, 'viu') or ():
            if k in V.PAGINA or k[4:] in N: ef += _abre_pagina(E, pid, k, k[4:] in (_olha(S, 'respondeu') or ()))
    for i in f.get('el_gastos') or (): L_.get(i, {}).get('dono') == pid and ef.append(['item', i, 'some'])
    for i, e in f.get('el_cheios') or (): i in L_ and _pc(E, i).get('cheio') != e and ef.append(_poe_pc(E, i, cheio=e))
    quebrou = [i for i in _pecas(E, pid, 'prego-cego') if not _pc(E, i).get('cheio')] if 'el_pregos' in f else []
    postos = set(f.get('el_pregos') or ()) | {i for i, _ in f.get('el_cheios') or ()} | set(f.get('el_gastos') or ())
    if f.get('el_pregou'): ef += [['item', i, 'some'] for i in quebrou if i not in postos]
    conta = f['el_perdeu'] = []; some = [x for x in ef if x[0] == 'item' and x[-1] == 'some']; some and conta.append(f"gastou {len(some)} prego{_s(len(some))} cego{_s(len(some))}")
    if f['estado'] == 'morto': return ef
    if 'el_sal' in f and (n := (f.get('gastou') or {}).get('sal', 0)) > 0: conta.append(f'gastou {n} de sal')
    if f.get('el_deve'): conta.append(f"a hora emprestada se paga: cansaço +{V.FORA_LUTA['hora_cansaco']}")
    if f.get('el_fome'): conta.append(f"o prato alheio se paga: fome +{V.FORA_LUTA['prato_fome']}")
    if (n := f.get('divida', 0)) > 0 and S.get('var'): conta.append(f'dívida +{n}')
    if f.get('el_deve'): ef.append(['pessoa', pid, 'cansaco', 'soma', V.FORA_LUTA['hora_cansaco']])
    if f.get('el_fome'): ef.append(['pessoa', pid, 'fome', 'soma', V.FORA_LUTA['prato_fome']])
    if _olha(S, 'casa_por') == f['nome']: ef.append(['pessoa', pid, 'marca.el_casa', 'poe', E['relogio']['dia']])
    if f.get('el_ferr'):
        its = {S['itens'][x]['id'] for x in [q.get('item') for q in f['partes'].values()] + [(f.get('escudo') or {}).get('item'), f['arma'].get('item')] if x in S['itens'] and S['itens'][x].get('id')}
        for i in sorted(its):
            x = L_.get(i)
            if not x or not x.get('dur') or (x.get('material') in V.NAO_ENFERRUJA): continue
            n = x['dur'][0] + _somado(ja, i); q = int(n * V.FERRUGEM['comum' if x.get('cat', 0) < 2 else 'rara'] * f['el_ferr'])
            if q > 0 and n - q >= 1: ef.append(['item', i, 'dur', 'soma', -q]); conta.append(f"a ferrugem comeu {q} de {x['nome']} (ficou em {n - q} de {x['dur'][1]})")
    if f.get('el_ouviu') and (de := next((o.get('id') for o in S['L'] if o['nome'] == f['el_ouviu'][0]), None)) in E['gente'] and not p.get('jogador'): ef.append(['pessoa', pid, 'memoria', 'junta', dict(dia=E['relogio']['dia'], de=de, o_que='falou por dentro de mim, e eu ' + ('mudei de lado' if f['el_ouviu'][1] else 'parei a mão'), peso=V.VOZ['peso'])])
    r = (_olha(S, 'resto') or {}).get(f['nome'])
    if r:
        a = _resto_luta(E, pid, r, S, ef); fica = next((x[4] for x in a if x[2] == 'marca.resto'), None) or {}; pv = -sum(x[4] for x in a if x[2] == 'pv'); ef += a; cg = dict(p.get('carga') or {})      # o que lhe sobra na carga, depois do que a luta gastou
        for x in ja: x[:2] == ['pessoa', pid] and str(x[2]).startswith('carga.') and x[3] == 'soma' and cg.update({x[2][6:]: cg.get(x[2][6:], 0) + x[4]})
        if f['nome'] in (_olha(S, 'casa') or ()): cg = {}
        conta.append(f"{sum(r.values())} de resto da magia forte no corpo (carrega {sum(fica.values())}, e aguenta {cabe(p)})" + (f'; o contrário se comeu, e levou {pv} de PV' if pv else '') + _aviso(dict(E, gente={**E['gente'], pid: dict(p, carga=cg)}), pid, fica, True))
    elif resto(p) and any((T.FEITICOS.get(k) or {}).get('grau', 0) >= 2 for k in f.get('el_viu') or ()): ef.append(['pessoa', pid, 'marca.resto_dia', 'poe', E['relogio']['dia']])      # lançou forte: o prazo recomeça
    return ef


@G.em('luta.depois', O)
def _depois(E, S):
    import estado; out = []; e = S.get('el') or {}; onde = _onde(E, S); hoje = E['relogio']['dia']
    if S.get('el_foi'): return []
    S['el_foi'] = True; out += [f"{f['nome']}: {'; '.join(f['el_perdeu'])}." for f in S['L'] if f['lado'] == 'A' and f.get('el_perdeu')]
    if e.pop('barulho', 0) and isinstance(S.get('masmorra'), str) and S['masmorra'] in E['lugares']:
        import masmorra; ef = masmorra._alarme_ef(E, S['masmorra'], 2)
        if ef: estado.aplica(E, 'variedade', ef, onde=S['masmorra'], texto='o sino correu pelos corredores'); out.append('O sino correu pelos corredores: lá dentro todos ouviram.')
    if e.get('casa'):
        por = next((o for o in S['L'] if o['nome'] == e.get('casa_por')), None); s = (por or {}).get('el_voto')
        if s in E['lugares']:
            ef = []; foi = []; ficou = []
            for nm in e['casa']:
                f = next(o for o in S['L'] if o['nome'] == nm); p = E['gente'].get(f.get('id'))
                if not p or p['estado'] != 'vivo': continue
                foi.append(f['id']); ef += [['pessoa', f['id'], 'marca.' + k, 'poe', None] for k in ('caca', 'masmorra', 'viagem') if (p.get('marca') or {}).get(k)]
                if (t := _carga_diz(p.get('carga') or {})): ficou.append(f"{p['nome']}, {t}")
                ef += [['pessoa', f['id'], 'carga.' + b, 'soma', -q] for b, q in (p.get('carga') or {}).items() if q > 0] + ([['pessoa', f['id'], 'lugar', 'poe', s]] if p.get('lugar') != s else [])
            if ef: estado.aplica(E, 'variedade', ef, onde=s, quem=foi, texto=f"{e['casa_por']} disse o nome da casa do voto: {len(foi)} acordaram {estado.em(E, s)}")      # (sem carga, e já lá: nada muda, e nada se escreve)
            if foi: out.append(f"Todos os seus acordam {estado.em(E, s)}. Ficou no campo, para sempre: {'; '.join(ficou) or 'nada, que a carga estava vazia'}.")
    for f in S['L']:
        if f['estado'] == 'fugiu' and f['lado'] == 'B' and _carrega(S, f):
            o = next((o for o in S['L'] if o['nome'] == f['el_carr'][0]), {}); q = E['gente'].get(f.get('id')) or {}
            para = q.get('lugar') or S.get('covil') or _toca(E, onde)
            if para not in E['lugares']: continue
            estado.aplica(E, 'variedade', [['mundo', 'oculto', 'elementos/grudado', 'poe', dict(quem=f['nome'], id=f.get('id'), lugar=para, ate=hoje + V.CARRAPICHO['dias'], de=o.get('id'))]], onde=onde, texto='um carrapicho foi embora com quem fugiu')
            out.append(f"{f['nome']} fugiu com o carrapicho: por {V.CARRAPICHO['dias']} dias o rastro não falha (`elementos.py rastro`)."); break
    ps = e.get('parede') or []
    l = E['lugares'].get(onde) or {}
    if ps and l.get('tipo') == 'estrada' and not l.get('fechada'):
        estado.aplica(E, 'variedade', [['lugar', onde, 'fechada', 'poe', dict(por='a parede de terra', dia=hoje)], ['mundo', 'oculto', f'elementos/muro/{onde}', 'poe', hoje + V.PAREDE['dias']]], onde=onde, texto='a parede de terra ficou de pé na estrada'); out.append(f"A parede ficou de pé: a estrada está fechada por {V.PAREDE['dias']} dias, ou até alguém cavar.")
    return out


def _onde(E, S):
    import estado
    for f in S['L']:
        if f.get('id') in E['gente'] and f['lado'] == 'A': return estado.onde(E, f['id'])
    return None


def _toca(E, lid):
    """para onde corre quem não tem casa sabida: o ermo mais perto"""
    import regiao
    if (E['lugares'].get(lid) or {}).get('tipo') == 'ermo': return lid
    v = [o for _, o in regiao.estradas(E, lid) if o in E['lugares']] if lid in E['lugares'] else []
    return next((o for o in v if E['lugares'][o].get('tipo') == 'ermo'), v[0] if v else lid)


# ==================== O MUNDO ====================
def _S():
    import estado; return estado
def _oc(E): return (E.get('mundo') or {}).get('oculto') or {}
def _dia(E): return E['relogio']['dia']
def _p(E, pid): return E['gente'][pid]
def _m(p): return p.get('marca') or {}
def _nm(E, pid): return (E['gente'].get(pid) or {}).get('nome', 'alguém')
def _poe(k, v): return ['mundo', 'oculto', k, 'poe', v]
def _pc(E, iid): return _oc(E).get('elementos/peca/' + iid) or {}
def _poe_pc(E, iid, **m): d = {k: v for k, v in {**_pc(E, iid), **m}.items() if v is not None and v != {}}; return _poe('elementos/peca/' + iid, d or None)
def _pecas(E, pid, k): return sorted(i for i, x in E['itens']['itens'].items() if x.get('el') == k and x.get('dono') == pid)
def _ap(E, ef, txt, onde=None, quem=(), tipo='variedade'): ef and _S().aplica(E, tipo, ef, onde=onde, quem=list(quem), texto=txt)
def _mao_mag(p): m = p.get('maestria') or {}; return max([m.get(t, 0) for t in T.TRADICOES] + [0])
def cabe(p): return V.RESTO['corpo'] + _mao_mag(p) // 2
def resto(p): r = _m(p).get('resto'); return {k: n for k, n in r.items() if n > 0} if isinstance(r, dict) else {}
def familia(e): return TS.DA_FAMILIA.get(e)
def _maior(r): return max(sorted(r), key=lambda e: r[e]) if r else None
def cheio(p):
    """a família de que está cheio (a conta exata do corpo), ou None"""
    r = resto(p); return familia(_maior(r)) if r and sum(r.values()) >= cabe(p) else None


def _junta(a, r):
    """(o que fica, quanto se comeu) de pôr r em a: as opostas se comem"""
    a = dict(a); come = 0
    for e, n in r.items():
        o = TS.OPOSTA.get(e); q = min(n, a.get(o, 0)) if o else 0
        if q: a[o] -= q; n -= q; come += q
        if n: a[e] = a.get(e, 0) + n
    return {e: n for e, n in a.items() if n > 0}, come


def _ess_diz(e):
    return e


def poe_resto(E, pid, r, com=None):
    """os efeitos de pôr `r` ({essência: n}) no corpo de pid: as opostas se comem (custa PV), e o que passa da conta espera a noite. `com`: de que resto partir (o de agora, na falta)"""
    p = _p(E, pid); ef = []; a, come = _junta(resto(p) if com is None else com, r)
    if come:
        q = min(max(0, p['pv'] - 1), int(_S().pv_max(p) * V.RESTO['come'] * come))
        if q: ef.append(['pessoa', pid, 'pv', 'soma', -q])
    ef.append(['pessoa', pid, 'marca.resto', 'poe', a or None])
    if _m(p).get('resto_dia') is None or r: ef.append(['pessoa', pid, 'marca.resto_dia', 'poe', _dia(E) if a else None])
    return ef


def _tira(r, n):
    """(o que sai, o que fica) de tirar n restos, o maior primeiro"""
    r = dict(r); s = {}
    for _ in range(n):
        e = _maior(r)
        if e is None: break
        s[e] = s.get(e, 0) + 1; r[e] -= 1; r = {k: v for k, v in r.items() if v}
    return s, r


def larga(E, lid, r, quem=None):
    """(os efeitos, as famílias que abriram nódoa) de resto largado no chão de lid: o livro do lugar é do elementos.marca; aqui só se junta uma essência depois da outra"""
    m = _E(); X = dict(E, mundo=dict(E['mundo'], oculto=dict(_oc(E)))); era = nodoas(E, lid); out = {}
    for e, n in sorted(r.items()):
        for x in m.marca(X, lid, e, 3, _dia(E), quem, n) or []:
            if x[:2] == ['mundo', 'oculto'] and x[3] == 'poe': X['mundo']['oculto'][x[2]] = x[4]; out[x[2]] = x
            else: out[repr(x)] = x
    return list(out.values()), [f for f in nodoas(X, lid) if f not in era]


@G.em('obra.fechou', O)
def _gravou(E, pid, iid, o):
    """gravar feitiço de grau 2 ou mais numa peça também deixa resto na mão de quem grava (o que se perdeu não deixou nada)"""
    e = ess(o.get('feitico')) if iid and o.get('tipo') == 'gravar' and o.get('grau', 0) >= 2 else None
    if not e or e in _natural(E, _S().onde(E, pid)): return []
    _ap(E, poe_resto(E, pid, {e: V.RESTO['gravou']}), 'a gravação fica um pouco na mão de quem gravou', onde=_S().onde(E, pid), quem=[pid]); return [f"Um pouco do que foi para a peça ficou na mão que gravou: {V.RESTO['gravou']} de resto no corpo (carrega {sum(resto(_p(E, pid)).values())}, e aguenta {cabe(_p(E, pid))})" + _aviso(E, pid) + '.'] if _p(E, pid).get('jogador') else []
def grava_diz(E, pid, f, grau):
    """(encanto.gravar, no `conta`; a tela da obra) o que a gravação deixa em quem grava, dito antes"""
    e = ess(f)
    if not G.vale(E) or grau < 2 or not e or e in _natural(E, _S().onde(E, pid)): return ''
    a = _junta(resto(_p(E, pid)), {e: V.RESTO['gravou']})[0]; return f" Acabada, deixa {V.RESTO['gravou']} de resto no corpo de quem grava (fica com {sum(a.values())}, e aguenta {cabe(_p(E, pid))})" + _aviso(E, pid, a) + '.'
@G.em('obra.mostra', O)
def _obra_diz(E, pid, o): return [t.strip()] if o.get('tipo') == 'gravar' and not o.get('fim') and (t := grava_diz(E, pid, o.get('feitico'), o.get('grau', 0))) else []


_FICOU = []      # [quem, quanto]: o resto do feitiço que se lança agora fora da luta, para a frase do fim dele
def ficou_diz(E, pid, f=None):
    """(magia_cena._fim) o que o feitiço deixou em quem o lançou: a dívida, e o resto do forte"""
    if not G.vale(E): return ''
    p = _p(E, pid); d = _divida_de(p, f); t = f" {p['nome']} fica a dever mais {d} ao pacto ({p.get('divida') or 0} de dívida)." if d else ''
    if not _FICOU: return t
    q, n, pv = _FICOU; _FICOU.clear(); return t + (f" A magia forte deixou {n} de resto no corpo de {p['nome']} (carrega {sum(resto(p).values())}, e aguenta {cabe(p)})" + (f'; o contrário se comeu, e levou {pv} de PV' if pv else '') + _aviso(E, pid) + '.' if q == pid else '')


def custa_fora(E, pid, f, alvo=None):
    """(magia_mundo.lancar, magia_cena) o que o feitiço cobra fora da luta além da Mana, dito antes: '; custa também ...', ou ''"""
    if not G.vale(E): return ''
    p = _p(E, pid); lid = _S().onde(E, pid); e = ess(f); n = V.RESTO['grau'].get((T.FEITICOS.get(f) or {}).get('grau', 0)); d = _divida_de(p, f)
    x = [V.PERDE_FORA.get(f), f == 'raiz-mestra' and (f"{V.RAIZ['conserto']} de prata a {_nm(E, q)}, pelo piso que ela levanta" if (q := _dono_piso(E, pid, lid)) else 'o piso daqui, que se levanta (não há dono a quem pagar o conserto)'), n and e and e not in _natural(E, lid) and _entra_diz(E, pid, e, n + (familia(e) in nodoas(E, lid))), d and f'{d} de dívida']
    x = [y for y in x if y]; return '; custa também: ' + '; '.join(x) if x else ''


def _entra_diz(E, pid, e, n):
    """n de resto que vai entrar no corpo, fora da luta: o que se come, e se passa da conta"""
    a, come = _junta(resto(_p(E, pid)), {e: n}); return f'{n} de resto no corpo' + (f"; o contrário se come, {V.RESTO['come'] * come:.0%} do PV" if come else '') + _passa_diz(a, cabe(_p(E, pid)))


def _dono_piso(E, pid, lid): return next((q for q, x in sorted(E['gente'].items()) if q != pid and x.get('estado') == 'vivo' and x.get('lugar') == lid and x.get('papel') in ('senhor', 'taverneiro', 'ferreiro')), None)


def fora_ef(E, pid, f):
    """(elementos.fora_ef) o que o feitiço forte lançado fora da luta deixa no corpo de quem o lançou. A luz da casa, a cura e o que é de grau 1 e 2, nada"""
    import caderno
    n = V.RESTO['grau'].get((T.FEITICOS.get(f) or {}).get('grau', 0)); e = ess(f); lid = _S().onde(E, pid)
    if not n or not e or e in _natural(E, lid): return []
    n += familia(e) in nodoas(E, lid); ef = poe_resto(E, pid, {e: n}); _FICOU[:] = [pid, n, -sum(x[4] for x in ef if x[2] == 'pv')]
    return ef + (caderno.aprende(E, pid, 'comb/resto', pagina('resto')) if _p(E, pid).get('jogador') else [])


def _natural(E, lid): m = _E(); return m._natural(E, lid) if m and lid in E['lugares'] and hasattr(m, '_natural') else ()


def _resto_luta(E, pid, r, S, ja):
    """(luta.volta) o que a luta deixou no corpo; a nódoa daquela família aumenta a conta"""
    import caderno; lid = _S().onde(E, pid); p = _p(E, pid); r = dict(r); m = _E(); nod = nodoas(E, lid)
    for e in list(r):
        if familia(e) in nod: r[e] += 1
    ef = poe_resto(E, pid, r); pv = p['pv'] + sum(x[4] for x in ja if x[:4] == ['pessoa', pid, 'pv', 'soma']); ef = [x if x[2] != 'pv' else ['pessoa', pid, 'pv', 'soma', -min(-x[4], max(0, pv - 1))] for x in ef]
    if p.get('jogador'): ef += [['pessoa', pid, 'marca.resto_novo', 'poe', dict(b=_S().agora(E), r=r)]] + caderno.aprende(E, pid, 'comb/resto', pagina('resto'))
    return [x for x in ef if x[2] != 'pv' or x[4]]


def nodoas(E, lid):
    """as famílias com nódoa aberta agora em lid"""
    return [f for f, v in ((_oc(E).get(f'elementos/{lid}') or {}).get('fam') or {}).items() if len(v) > 2 and v[2] is not None and 0 <= _dia(E) - v[2] < V.RESTO['janela']]


def _corpo_luta(E, S, f, p):
    c = cheio(p); f['el_corpo'] = [resto(p), cabe(p), nodoas(E, _S().onde(E, f['id']))]
    if c: f['el_cheio'] = c
    if 'fundo' in nodoas(E, _S().onde(E, f['id'])) and f['lado'] == 'A' and not isinstance(S.get('masmorra'), str): _el(S)['atola'] = True


@G.em('luta.fixo', O + 1)
def _fixo_cheio(S, f, qual, w, alvo):
    if qual != 'defesa': return 0
    return {'véu': 3 if S.get('r', 0) <= 1 else 0, 'fado': 1}.get(f.get('el_cheio'), 0)


@G.em('luta.alvo', O)
def _alvo(S, f, limpos):
    if S['r'] > 1 or not _L().arma_de(S, f)['distancia']: return None
    return next((x for x in limpos if x[0].get('el_cheio') == 'céu'), None)


@G.em('fala.conta', O)
def _fala(E, pid, ouvinte, degrau, jeito):
    if not G.vale(E): return []
    c = cheio(_p(E, pid)); n = {'brejo': -2, 'véu': -3}.get(c); return [(n, 'o resto que você carrega: ' + V.RESTO_CORPO[c][0])] if n else []


@G.em('bloco', O)
def _bloco(E, pid, esforco, dorme):
    if not G.vale(E) or not dorme: return []
    c = cheio(_p(E, pid)); return [['pessoa', pid, 'sono', 'soma', 1]] if c == 'fado' and _p(E, pid)['corpo'].get('sono', 0) >= 1 else [['ferida', pid, 'repousa', 0.25]] if c == 'brasa' and _p(E, pid).get('feridas') else []


@G.em('ceu.tempo', O)
def _temporal(q, E, z, t):
    if not G.vale(E): return q
    v = _oc(E).get('elementos/temporal'); return dict(q, tempo='chuva') if isinstance(q, dict) and v and v['z'] == z and v['de'] <= t < v['ate'] and 'tempo' in q else 'chuva' if isinstance(q, str) and v and v['z'] == z and v['de'] <= t < v['ate'] else q


@G.em('venda.recusa', O)
def _nao_vende(E, pid, iid, a_quem):
    if not G.vale(E): return None
    if f'elementos/remendo/{iid}' in _oc(E): return f"{E['itens']['itens'][iid]['nome']} só está inteira até a meia-noite: a sua mão não a deixa passar adiante"
    return 'isto está chumbado na pedra' if _pc(E, iid).get('posta') else None


def abre_as_que_sabe(E, eu):
    """os efeitos que abrem as páginas de tudo o que quem joga já sabe (uma vez cada)"""
    out = {}
    for f in E['gente'][eu].get('feiticos') or ():
        for x in paginas_de(E, eu, f): out.setdefault(x[2], x)
    return list(out.values())


# ---------- a virada do dia ----------
def virada(E):
    if not G.vale(E): return
    estado = _S(); hoje = _dia(E); oc = _oc(E); ef = []; diz = []; eu = estado.eu(E); no = lambda x: E['lugares'].get(x, {}).get('nome', x)      # diz: (de quem era, o que acabou), dito no comando em que acaba
    for k, v in list(oc.items()):
        if k.startswith('elementos/raiz/') and isinstance(v, dict) and v.get('ate', 0) < hoje: ef.append(_poe(k, None)); diz.append((v.get('de'), f'A raiz que prendia {no(k[15:])} secou: ali já se salta, e porta de mago abre'))
        elif k.startswith('elementos/muro/') and v <= hoje:
            e = k[15:]; ef.append(_poe(k, None))
            if ((E['lugares'].get(e) or {}).get('fechada') or {}).get('por') in ('a parede de terra', 'a terra que cedeu'): ef.append(['lugar', e, 'fechada', 'poe', None]); eu in E['gente'] and _S().onde(E, eu) in (E['lugares'][e].get('ponta') or ()) and diz.append((eu, f'A estrada fechada ({no(e)}) abriu de novo'))
        elif k.startswith('elementos/remendo/') and v < hoje:
            i = k[18:]; ef.append(_poe(k, None))
            if i in E['itens']['itens']: x = E['itens']['itens'][i]; ef.append(['item', i, 'some']); diz.append((x.get('dono'), f"{x['nome']}, que a sua mão juntou, se desfez à meia-noite: acabou para sempre"))
        elif k.startswith('elementos/peca/') and k[15:] not in E['itens']['itens']: ef.append(_poe(k, None))
        elif k.startswith('elementos/peca/') and v.get('posta') and not _de_pe(E, k[15:], v.get('de')): ef.append(_poe_pc(E, k[15:], posta=None, de=None)); E['itens']['itens'][k[15:]].get('el') == 'soleira-gêmea' and diz.append((v.get('de'), f"{E['itens']['itens'][k[15:]]['nome']}, em {no(v['posta'])}, soltou-se da pedra: já não é sua"))      # mudou de mão, ou quem a pôs morreu: solta-se da pedra
        elif k.startswith('elementos/estaca/') and not all(_de_pe(E, i, v.get('de')) for i in v.get('ids') or ()): ef.append(_poe(k, None)); diz.append((v.get('de'), f'As estacas de {no(k[17:])} caíram: uma se perdeu, ou mudou de mão'))      # falta uma das quatro: caem todas, e a casa abre
        elif k == 'elementos/grudado' and v.get('ate', 0) < hoje: ef.append(_poe(k, None)); diz.append((v.get('de'), f"O carrapicho em {v['quem']} caiu: o rastro acabou"))
        elif k == 'elementos/temporal' and v['ate'] < estado.agora(E): ef.append(_poe(k, None))
    _ap(E, ef, '(segredo do Mestre) o que venceu no chão')
    for q, t in diz: _conta_no_ato(E, q, t + '.')
    if eu in E['gente'] and _m(E['gente'][eu]).get('el_forro') == hoje - 1: _conta_no_ato(E, eu, 'O forro de couro cru da placa acabou: o raio volta a saltar dela.')
    for pid, p in sorted(E['gente'].items()):
        if p.get('estado') != 'vivo': continue
        m = _m(p)
        if m.get('resto') or m.get('el_quente'): _corpo_vira(E, pid, p)
        if (p.get('carga') or {}).get('sal preto'): _sal_preto(E, pid, p)
        elif m.get('el_preto'): _ap(E, [['pessoa', pid, 'marca.el_preto', 'poe', None]], '(segredo do Mestre) o sal preto já não está com ele', quem=[pid])
    for pid in {x.get('dono') for x in E['itens']['itens'].values() if x.get('el') == 'prego-cego' and _pc(E, x['id']).get('cheio')}:
        if pid in E['gente'] and E['gente'][pid]['estado'] == 'vivo' and len(c := [i for i in _pecas(E, pid, 'prego-cego') if _pc(E, i).get('cheio')]) >= 2:
            _ap(E, poe_resto(E, pid, {_pc(E, c[0])['cheio']: 1}), 'dois pregos cheios na mesma bolsa vazam', quem=[pid]); p = E['gente'][pid]
            _conta_no_ato(E, pid, f"Os pregos cheios na bolsa de {p['nome']} vazaram: mais 1 de resto no corpo (carrega {sum(resto(p).values())}, e aguenta {cabe(p)}){_aviso(E, pid)}. Vazam 1 por dia enquanto houver dois.", sum(resto(p).values()) > cabe(p))
    # aprendeu por um caminho que não passa pelo `aprendeu`: a página se abre, ou se completa, e a mesa o diz
    if eu in E['gente'] and E['gente'][eu].get('estado') == 'vivo' and (ef := abre_as_que_sabe(E, eu)): _ap(E, ef + _recado(E, 'No caderno há página nova sobre a magia que você sabe: `caderno.py ver`.'), 'a página se completa', quem=[eu])
    _papeis(E)
    if hoje % 7 == 0: _semana(E)


def _de_pe(E, i, de): return (E['itens']['itens'].get(i) or {}).get('dono') == de and (E['gente'].get(de) or {}).get('estado') == 'vivo'      # a obra chumbada vale enquanto é de quem a pôs, e ele vive


def _na_estrada(p): return any(_m(p).get(k) for k in ('caca', 'masmorra', 'viagem'))


def _corpo_vira(E, pid, p):
    hoje = _dia(E); r = resto(p); m = _m(p); ef = []
    if sum(r.values()) > cabe(p): _transborda(E, pid, p, r); return
    c = cheio(p)
    if c == 'brasa': ef.append(['pessoa', pid, 'fome', 'soma', 1]); _conta_no_ato(E, pid, f"{p['nome']} come por dois, cheio do resto da brasa: fome +{{n}}.", n=1)
    if c == 'brejo' and (p.get('carga') or {}).get('comida', 0) >= 1: ef.append(['pessoa', pid, 'carga.comida', 'soma', -1]); _conta_no_ato(E, pid, f"Estragou na carga de {p['nome']}, cheio do resto do brejo: {{n}} de comida.", n=1)
    if r and p.get('jogador') and hoje - (m.get('resto_dia') or 0) >= V.RESTO['dias']:      # a gente do mundo tem a semana dela (_semana)
        _, fica = _tira(r, 1); ef += [['pessoa', pid, 'marca.resto', 'poe', fica or None], ['pessoa', pid, 'marca.resto_dia', 'poe', hoje if fica else None]]
    q = m.get('el_quente')      # a moeda que ele deu, e a pessoa que um dia descobre
    if q and E['gente'].get(q['para'], {}).get('estado') == 'vivo' and _S().sorte_fixa(E, f"elementos|quente|{pid}|{hoje}").random() < 0.03:
        ef.append(['pessoa', pid, 'marca.el_quente', 'poe', None]); ef.append(['pessoa', q['para'], 'memoria', 'junta', dict(dia=hoje, de=pid, o_que='me deu uma moeda quente, e eu carreguei o que era dele', peso=-5)])
        _ap(E, ef, f"{_nm(E, q['para'])} descobre de quem era o peso que carregava", onde=p.get('lugar'), quem=[pid, q['para']])
        if p.get('jogador'):
            L = [f"{_nm(E, q['para'])} descobriu de quem era o peso na moeda quente: gosta menos de você (−5), e fala em peçonha."]
            try: import reinos; L += reinos.crime(E, pid, 'veneno', viu=[q['para']]) or []
            except SystemExit: pass
            _conta_no_ato(E, pid, ' '.join(L), True)
        return
    if q and (hoje - q['dia'] > 91 or (E['gente'].get(q['para']) or {}).get('estado') != 'vivo' or not resto(E['gente'][q['para']])): ef.append(['pessoa', pid, 'marca.el_quente', 'poe', None])
    _ap(E, ef, '(segredo do Mestre) o resto no corpo', quem=[pid])


def _segura(E, pid):
    """o corpo não sai de onde está, nem com o véu: está na estrada, numa saída, preso, ou sumido"""
    p = _p(E, pid); return _na_estrada(p) or bool(_S().preso_ou_sumido(E, pid)) or pid == _S().eu(E) and bool(__import__('sombra').tranca(E))


def _noite(E, pid, r=None):
    """o que a meia-noite faz com quem carrega r (None: o que carrega agora): None se cabe; senão dict(fam, antes: o que está em jogo, com nome, e tu se é quem joga; ef; depois: o que se foi; txt: o evento).
    É a mesma conta para a tela de antes e para a hora em que cai"""
    estado = _S(); p = _p(E, pid); r = resto(p) if r is None else r; hoje = _dia(E)
    if sum(r.values()) <= cabe(p): return None
    fam = familia(_maior(r)); lid = estado.onde(E, pid); eu = p.get('jogador'); n_ = p['nome']; te = 'você' if eu else n_
    if not eu and hoje - (_oc(E).get('elementos/passou') or -999) < V.RESTO['desvio']:      # uma por 91 dias entre a gente do mundo: fora disso, larga antes no chão
        sai, fica = _tira(r, sum(r.values()) - cabe(p) + 1); return dict(fam=None, antes='larga no chão daqui o que passou', ef=larga(E, lid, sai, pid)[0] + [['pessoa', pid, 'marca.resto', 'poe', fica or None]], depois=f'{n_} largou no chão, antes da noite, {sum(sai.values())} de resto', txt='(segredo do Mestre) largou no chão antes da noite')
    fica = {e: n for e, n in r.items() if familia(e) != fam}; ef = [['pessoa', pid, 'marca.resto', 'poe', fica or None], ['pessoa', pid, 'marca.resto_dia', 'poe', hoje if fica else None]] + ([] if eu else [_poe('elementos/passou', hoje)])
    dentro = [q for q, x in sorted(E['gente'].items()) if x.get('estado') == 'vivo' and q != pid and x.get('casa') and x.get('casa') == p.get('casa') and x.get('lugar') == p.get('lugar')][:6]
    todos = estado_e([te] + [_nm(E, q) if q != estado.eu(E) else 'você' for q in dentro])
    if fam == 'céu':
        import ceu; ef.append(_poe('elementos/temporal', dict(z=ceu.terra(E, lid), de=estado.agora(E), ate=estado.agora(E) + 3 * _BD()))); a = 'três dias de temporal sobre a terra onde ' + ('você estiver' if eu else 'estiver'); d = 'três dias de temporal sobre esta terra'
    elif fam == 'fundo':
        import regiao; es = [e for e, _ in regiao.estradas(E, lid) if not E['lugares'][e].get('fechada')] if lid in E['lugares'] else []
        if len(es) >= 2: ef += [['lugar', es[0], 'fechada', 'poe', dict(por='a terra que cedeu', dia=hoje)], _poe(f'elementos/muro/{es[0]}', hoje + 3)]; q = E['lugares'][es[0]].get('nome', es[0]); a = f'a estrada mais perto cede ({q}), e fica 3 dias fechada; em viagem, o chão cede debaixo de {te}: cansaço +3'; d = f'a estrada cedeu ({q}): 3 dias fechada'
        else: ef.append(['pessoa', pid, 'cansaco', 'soma', 3]); a = f'o chão cede debaixo de {te}: cansaço +3'; d = f'o chão cedeu debaixo de {te}: cansaço +3'
    elif fam == 'brasa':
        L = []
        for q in [pid] + dentro:
            n = min(max(0, E['gente'][q]['pv'] - 1), int(estado.pv_max(E['gente'][q]) * 0.1))
            if n: ef.append(['pessoa', q, 'pv', 'soma', -n]); L.append(f"{'você' if q == estado.eu(E) else _nm(E, q)}, −{n} de PV")
        a = f"fogo onde {te} estiver: {todos} perde{'m' if dentro else ''} 10% do PV"; d = f"fogo onde {'você estava' if eu else n_ + ' estava'}: " + ('; '.join(L) or 'ninguém se feriu mais')
    elif fam == 'brejo': ef += [['pessoa', q, 'cansaco', 'soma', 3] for q in [pid] + dentro]; a = f"adoece{'m' if dentro else ''} {todos}: cansaço +3"; d = f"adoece{'ram' if dentro else 'u'} {todos}: cansaço +3"
    elif fam == 'véu':
        import regiao; ps = [] if lid not in E['lugares'] or _segura(E, pid) else [o for _, o in regiao.estradas(E, lid) if regiao.povoado(E, o)]; cg = {b: n for b, n in (p.get('carga') or {}).items() if n > 0}
        ef += [['pessoa', pid, 'carga.' + b, 'soma', -n] for b, n in cg.items()] + ([['pessoa', pid, 'marca.el_preto', 'poe', None]] if _m(p).get('el_preto') else []) + ([['pessoa', pid, 'lugar', 'poe', ps[0]]] if ps else [])
        c = _carga_diz(cg); a = (f'a carga toda se perde ({c})' if c else 'a carga toda se perderia (agora, nada)') + f", e {te} acorda " + ('noutro povoado' if ps else 'no mesmo lugar'); d = f'{te} sumiu por umas horas, e ' + (f'está agora {estado.em(E, ps[0])}' if ps else 'voltou ao mesmo lugar') + (f'. Da carga perdeu-se tudo: {c}' if c else ', sem carga que perder')
    else:
        cd = _m(p).get('caderno') or {}; volta = {'comb/resto'} | {'comb/fei-' + f for f in p.get('feiticos') or ()}; ks = [k for k in sorted(cd) if cd[k] and k not in volta]; a = 'a página mais nova do caderno se apaga' if ks else 'uma noite sem sonho, e mais nada'; d = 'uma página do caderno se apagou, e não se sabe qual era' if ks else 'nada que se note'
        if ks: import caderno; ef += caderno.esquece(E, pid, max(ks, key=lambda k: (cd[k].get('d') or 0) if isinstance(cd[k], dict) else 0))      # (a que o feitiço sabido reescreve sozinho não conta: voltava no mesmo dia)
    return dict(fam=fam, antes=a, ef=ef, depois=d, txt=f"o que {n_} carregava no corpo passou da conta: {d}")


def estado_e(xs): return xs[0] if len(xs) == 1 else ', '.join(xs[:-1]) + ' e ' + xs[-1]


def _aviso(E, pid, r=None, novo=False):
    """o fim da frase que diz quanto carrega: nada, se cabe com folga; o que o cheio cobra; ou o que a meia-noite leva, e como o evitar. `novo`: acabou uma luta, e o de agora ainda cai no chão"""
    p = _p(E, pid); r = resto(p) if r is None else r; t = sum(r.values())
    if t < cabe(p): return ''
    if t == cabe(p): return f": CHEIO, {V.RESTO_CORPO[familia(_maior(r))][2]}"
    q = _noite(E, pid, r); eu = p.get('jogador'); nv = _m(p).get('resto_novo'); lid = _S().onde(E, pid)
    if q['fam'] is None: return f": passou da conta, e à meia-noite {q['antes']}"
    como = [eu and (novo or nv and _S().agora(E) - nv.get('b', -99) <= 1) and lid in E['lugares'] and '`elementos.py resto chao`, já', eu and any(sum((_pc(E, i).get('resto') or {}).values()) < V.RESTO['vaso'] for i in _pecas(E, pid, 'vaso-de-resto')) and '`elementos.py resto ferro`',
            eu and (p.get('maestria') or {}).get('forja', 0) >= V.RESTO['bate_mao'] and '`elementos.py bate eu`, numa forja']; como = [x for x in como if x] + ['a mão limpa de quem a saiba', *([] if eu else ['a bigorna'])]
    return f": PASSOU DA CONTA. À meia-noite, dormindo ou não: {q['antes']}. Antes disso, tira-se: {'; '.join(como)}" + ('. O que você vender ou der antes não se perde' if q['fam'] == 'véu' and eu and _carga_diz(p.get('carga') or {}) else '')


def _transborda(E, pid, p, r):
    """passou da conta: a noite em que acontece. O resto daquela família sai do corpo; quem joga ouve no ato o que se foi, também quando o corpo é de quem anda ou mora com ele"""
    q = _noite(E, pid, r); eu = _S().eu(E); toca = any(x[:2] == ['pessoa', eu] for x in q['ef']); lid = _S().onde(E, pid); perto = pid in _seus(E, eu) if eu in E['gente'] else False
    _ap(E, q['ef'], q['txt'], onde=lid, quem=[pid])
    if toca or perto: _conta_no_ato(E, eu, 'À meia-noite, ' + ('o que você carregava' if pid == eu else f"o que {p['nome']} carregava") + f" no corpo passou da conta: {q['depois']}." if q['fam'] else q['depois'] + '.', bool(q['fam']) and q['depois'] != 'nada que se note')


def _recado(E, t):
    """o efeito que deixa t na mesa de hoje e de amanhã; os do mesmo dia se somam"""
    r = _oc(E).get('elementos/recado'); r = r[1] + ' ' if r and r[0] == _dia(E) and t not in r[1] else ''; return [_poe('elementos/recado', [_dia(E), r + t])]


_FIM = []      # os mundos com coisa dita e ainda não lida: o comando que não tem última linha conta-a ao sair
def _conta_no_ato(E, pid, t, para=False, n=None):
    """o que acabou, caiu ou se perdeu na virada do dia, se é de quem joga ou de quem anda com ele: sai na última linha do comando em que caiu (catalogo.disse) e fica na mesa. `para`: o ato para aqui.
    Com `n`, a mesma linha soma os dias em vez de se repetir (o {n} da frase)"""
    eu = _S().eu(E)
    if eu not in E['gente'] or pid != eu and pid not in _seus(E, eu): return
    L = E.setdefault('_disse', [])
    if n is None: L.append(t); _ap(E, _recado(E, t), '(segredo do Mestre) recado'); para and E.update(_el_para=True)
    else:
        c = E.setdefault('_el_soma', {}); v = t.format(n=c.get(t, 0))
        if v in L: L.remove(v)
        else: c[t] = 0      # a de um comando que já falou
        c[t] += n; L.append(t.format(n=c[t]))
    if not any(x is E for x in _FIM):
        if not _FIM and not sys.argv[0].rpartition('/')[2].startswith('prova'): import atexit; atexit.register(_ao_sair)      # (a prova que anda muitos mundos não é comando de ninguém)
        _FIM[:] = [E]


def _ao_sair():
    for E in _FIM:
        if not E.get('_novos') and E.get('_disse'): print('\n'.join(E.pop('_disse')))      # (_novos vazio: gravou-se; o que não se gravou não aconteceu)


def virou(E): return 'a meia-noite cobrou' if E.pop('_el_para', None) else None      # (ato.passa) o porquê de o ato parar no dia que vira


def _BD(): import tabelas_mundo as MU; return MU.BLOCOS_DIA


def _sal_preto(E, pid, p):
    hoje = _dia(E); d = _m(p).get('el_preto') or {}; n = p['carga']['sal preto']
    if not d: _ap(E, [['pessoa', pid, 'marca.el_preto', 'poe', dict(d=hoje, r={})]], '(segredo do Mestre) sal preto na carga'); return
    if hoje - d['d'] < V.RESTO['preto']: return
    r = d.get('r') or {'sal': n}; ef = poe_resto(E, pid, r); pv = -sum(x[4] for x in ef if x[2] == 'pv'); _ap(E, ef + [['pessoa', pid, 'carga.sal preto', 'soma', -n], ['pessoa', pid, 'marca.el_preto', 'poe', None]], f"o sal preto esquecido na carga volta para {p['nome']}", quem=[pid]); p = _p(E, pid)
    _conta_no_ato(E, pid, f"O sal preto esquecido na carga de {p['nome']} amanheceu branco e se desfez ({n:g}): voltaram {sum(r.values())} de resto para o corpo (carrega {sum(resto(p).values())}, e aguenta {cabe(p)})" + (f'; o contrário se comeu, e levou {pv} de PV' if pv else '') + _aviso(E, pid) + '.', True)


def _fortes(E):
    """quem no mundo lança o que deixa resto, fora do jogador"""
    return [q for q, x in sorted(E['gente'].items()) if x.get('estado') == 'vivo' and not x.get('jogador') and any((T.FEITICOS.get(k) or {}).get('grau', 0) >= 3 for k in x.get('feiticos') or ())]


def _semana(E):
    """a semana de quem lança forte no mundo: o corpo enche ou esvazia; cheio, procura saída (o vaso, o chão da aldeia, ou a bigorna de quem a tem)"""
    estado = _S(); hoje = _dia(E); s = hoje // 7; eu = estado.eu(E); cena = _oc(E).get('elementos/cena') or {}
    if cena and not cena.get('fim') and hoje - cena['dia'] >= 7:
        p = E['gente'].get(cena['quem']) or {}; ef = [_poe('elementos/cena', dict(cena, fim=hoje))]
        if p.get('estado') == 'vivo' and resto(p) and p.get('lugar') in E['lugares']: ef = larga(E, p['lugar'], resto(p), cena['quem'])[0] + [['pessoa', cena['quem'], 'marca.resto', 'poe', None]] + ef
        _ap(E, ef, '(segredo do Mestre) ninguém o ajudou: largou no chão da aldeia'); cena = _oc(E).get('elementos/cena') or {}
    for q in _fortes(E):
        if cena.get('quem') == q and not cena.get('fim'): continue
        p = _p(E, q); rs = estado.sorte_fixa(E, f'elementos|resto|{q}|{s}'); r = resto(p); ks = [k for k in p['feiticos'] if (T.FEITICOS.get(k) or {}).get('grau', 0) >= 3 and ess(k)]
        if rs.random() < 2 / 3 and ks: ef = poe_resto(E, q, {ess(ks[rs.randrange(len(ks))]): 1})
        elif r: ef = [['pessoa', q, 'marca.resto', 'poe', _tira(r, 1)[1] or None]]
        else: continue
        _ap(E, ef, '(segredo do Mestre) o resto na gente do mundo')
        p = _p(E, q); r = resto(p)
        if not r or sum(r.values()) < cabe(p) or p.get('lugar') not in E['lugares']: continue
        dado = rs.random()
        if eu and p['lugar'] == _p(E, eu).get('lugar') and hoje - (cena.get('dia') or -999) >= V.RESTO['cena'] and (_p(E, eu).get('maestria') or {}).get('forja', 0) >= V.RESTO['bate_mao']:
            cena = dict(quem=q, dia=hoje); _ap(E, [_poe('elementos/cena', cena)], '(segredo do Mestre) alguém cheio procura a bigorna')
        elif dado < V.RESTO['chao']: _ap(E, larga(E, p['lugar'], r, q)[0] + [['pessoa', q, 'marca.resto', 'poe', None]], '(segredo do Mestre) largou no chão da aldeia')
        elif dado < 0.75: _ap(E, [['pessoa', q, 'marca.resto', 'poe', None]], '(segredo do Mestre) deixou num vaso')


# ---------- os feitiços de fora da luta (magia_cena.FAZ) ----------
def serve(E, pid, p, f):
    """(magia_cena._serve) a frase curta de quando o feitiço serve aqui e agora, ou None"""
    lid = p.get('lugar'); l = E['lugares'].get(lid) or {}; fora = _na_estrada(p)
    if f == 'mão-limpa': return 'alvo=QUEM' if any(resto(x) for x in E['gente'].values() if x.get('lugar') == lid and x.get('estado') == 'vivo' and (x is p or cheio(x))) and (p.get('carga') or {}).get('sal', 0) >= 1 else None
    if f == 'moeda-quente': return 'alvo=QUEM' if resto(p) else None
    if f == 'raiz-mestra': return 'prende este lugar por 7 dias' if not fora and not _oc(E).get(f'elementos/raiz/{lid}') and l.get('pop') else None
    if f == 'parede-de-terra': return 'alvo=ESTRADA' if not fora and l.get('pop') else None
    if f == 'caminho-de-raiz': return 'alvo=ERMO, ao entardecer' if _saida_mata(E, pid) else None
    if f == 'carrapicho': return 'alvo=QUEM, para saber aonde vai'
    if f == 'ferida-trocada': return 'alvo=QUEM' + (' com=QUEM' if not p.get('feridas') else '') if any(x.get('feridas') for q, x in E['gente'].items() if q != pid and x.get('lugar') == lid and x.get('estado') == 'vivo') else None
    return None


def _saida_mata(E, pid):
    """o ermo com mata onde pid está agora (a saída, a caça), ou None"""
    lid = _S().onde(E, pid); l = E['lugares'].get(lid) or {}; return lid if l.get('tipo') == 'ermo' and l.get('habitat') in V.MATA else None


def _cena(E, pid, p, f, alvo, op):
    estado = _S(); estado.sem_luta(E); return dict(zip(('mão-limpa', 'moeda-quente', 'raiz-mestra', 'parede-de-terra', 'caminho-de-raiz', 'carrapicho', 'ferida-trocada'), (_f_limpa, _f_moeda, _f_raiz, _f_parede, _f_caminho, _f_carrapicho, _f_ferida)))[f](E, pid, p, f, alvo, op)


def _MC(): import magia_cena; return magia_cena
def _MM(): import magia_mundo; return magia_mundo


def _f_limpa(E, pid, p, f, alvo, op):
    q = _MM()._junto(E, pid, alvo); b = _p(E, q); hoje = _dia(E); lid = _S().onde(E, pid)
    if (p.get('carga') or {}).get('sal', 0) < 1: sys.exit('falta 1 de sal na carga. Nada se gasta')
    if not resto(b): sys.exit(f"não há resto em {b['nome']} que se tire. Nada se gasta" if q == pid else f"{b['nome']} estende a mão, e não há nada nela. Nada se gasta")
    if _m(b).get('el_limpa') == hoje: sys.exit(f"{b['nome']} já teve a mão lavada hoje: uma vez por dia")
    sai, fica = _tira(resto(b), 1); d = (p.get('carga') or {}).get('sal preto') and _m(p).get('el_preto') or {}; d0 = d.get('d', hoje); r = dict(d.get('r') or {}); e = next(iter(sai)); r[e] = r.get(e, 0) + 1
    ef = _MC()._custo(E, p, pid, f) + [['pessoa', pid, 'carga.sal', 'soma', -1], ['pessoa', pid, 'carga.sal preto', 'soma', 1], ['pessoa', pid, 'marca.el_preto', 'poe', dict(d=d0, r=r)], ['pessoa', q, 'marca.resto', 'poe', fica or None], ['pessoa', q, 'marca.el_limpa', 'poe', hoje]]
    _ap(E, ef, f"{p['nome']} lava a mão de {b['nome']} com sal, e o sal fica preto", onde=lid, quem=[pid, q], tipo='lancar')
    return _MC()._fim(E, pid, f, f"O sal passa pela palma de {b['nome']} e fica preto: um resto a menos. O sal preto se enterra longe de poço e horta (`elementos.py resto enterra`), ou se bate na bigorna; no Dia {d0 + V.RESTO['preto']}, ainda na carga, volta inteiro para o corpo de quem o leva.")


def _f_moeda(E, pid, p, f, alvo, op):
    import gente
    r = resto(p); q = _MM()._junto(E, pid, alvo or sys.exit('a moeda quente é para alguém: `alvo=QUEM`')); b = _p(E, q)
    if not r: sys.exit(f"{p['nome']} não carrega resto nenhum. Nada se gasta")
    if q == pid: sys.exit('dada a si mesmo, a moeda volta. Nada se gasta')
    if (b.get('idade') or 30) < 14: sys.exit('criança não conta: voltaria para você em dobro. Nada se gasta')
    if b.get('jogador'): sys.exit('de você para você, não vale')
    n = max(1, min(3, int(op['n']))) if str(op.get('n') or '').isdigit() else min(3, sum(r.values())); o = gente.opiniao(E, q, pid)[0]
    if _m(p).get('el_quente'): sys.exit(f"há uma moeda sua na mão de {_nm(E, _m(p)['el_quente']['para'])}: uma por vez")
    if o < 2: sys.exit(f"{b['nome']} não aceita nada da sua mão assim, de graça: pergunta o que você quer. Nada se gasta")
    sai, fica = _tira(r, n); lid = _S().onde(E, pid)
    _ap(E, _MC()._custo(E, p, pid, f) + [['pessoa', pid, 'marca.resto', 'poe', fica or None], ['pessoa', pid, 'marca.el_quente', 'poe', dict(para=q, dia=_dia(E))]] + poe_resto(E, q, sai), f"{p['nome']} dá uma coisa pequena a {b['nome']}, e {b['nome']} aceita", onde=lid, quem=[pid, q], tipo='lancar')
    return _MC()._fim(E, pid, f, f"{b['nome']} fecha a mão na moeda, e estranha: está quente. {n} do que você carregava foi junto. Você vai sonhar com {b['nome']} até isso sair dali; e se um dia souber, não esquece.")


def _f_raiz(E, pid, p, f, alvo, op):
    p = _S().presente(E, pid, 'prender a casa'); lid = p['lugar']; k = f'elementos/raiz/{lid}'
    if _oc(E).get(k): sys.exit('já há raiz aqui. Nada se gasta')
    dono = _dono_piso(E, pid, lid)
    if dono and p['moedas'] < V.RAIZ['conserto']: sys.exit(f"a raiz levanta o piso, e o conserto custa {V.RAIZ['conserto']} de prata: {p['nome']} tem {p['moedas']}. Nada se gasta")
    ef = _MC()._custo(E, p, pid, f) + [_poe(k, dict(ate=_dia(E) + V.RAIZ['dias'], de=pid))] + ([['pessoa', pid, 'moedas', 'soma', -V.RAIZ['conserto']], ['pessoa', dono, 'moedas', 'soma', V.RAIZ['conserto']]] if dono else [])
    _ap(E, ef, f"{p['nome']} prende {E['lugares'][lid]['nome']} pela raiz", onde=lid, quem=[pid], tipo='lancar')
    return _MC()._fim(E, pid, f, f"A raiz corre por baixo do chão e levanta o piso: por {V.RAIZ['dias']} dias ninguém salta para cá nem daqui, e porta de mago não abre." + (f" O conserto, {V.RAIZ['conserto']} de prata, vai para {_nm(E, dono)}." if dono else ''))


def _f_parede(E, pid, p, f, alvo, op):
    import regiao
    p = _S().presente(E, pid, 'fechar a estrada'); lid = p['lugar']; es = {e: o for e, o in regiao.estradas(E, lid)}; e = alvo if alvo in es else next((e for e, o in es.items() if o == alvo), None)
    if e is None: sys.exit(('que estrada? ' + ', '.join(f"{o} ({E['lugares'][o]['nome']})" for o in es.values()) if es else 'daqui não sai estrada nenhuma') + '. Nada se gasta')
    if E['lugares'][e].get('fechada'): sys.exit('esta estrada já está fechada. Nada se gasta')
    _ap(E, _MC()._custo(E, p, pid, f) + [['lugar', e, 'fechada', 'poe', dict(por='a parede de terra', dia=_dia(E))], _poe(f'elementos/muro/{e}', _dia(E) + V.PAREDE['dias'])], f"{p['nome']} levanta o chão na estrada para {E['lugares'][es[e]]['nome']}", onde=lid, quem=[pid], tipo='lancar')
    return _MC()._fim(E, pid, f, f"O chão se levanta na estrada para {E['lugares'][es[e]]['nome']}: fechada por {V.PAREDE['dias']} dias, ou até alguém cavar (`elementos.py resto cava {es[e]}`: {V.PAREDE['cava']} blocos pesados).")


def _f_caminho(E, pid, p, f, alvo, op):
    import regiao, tabelas_mundo as MU
    estado = _S(); de = _saida_mata(E, pid) or sys.exit('é preciso estar num ermo com mata (numa saída). Nada se gasta'); v = _viz2(E, de)
    if alvo not in v: sys.exit('para onde? ' + (', '.join(f"{o} ({E['lugares'][o]['nome']})" for o in v) or 'não há outro ermo com mata a até 2 estradas') + '. Nada se gasta')
    if E['relogio']['bloco'] != MU.BLOCOS.index('entardecer'): sys.exit('o tronco só se abre ao entardecer. Nada se gasta')
    if not isinstance(_m(p).get('caca'), dict) or _m(p)['caca'].get('de'): sys.exit('é preciso comandar uma saída ao ermo. Nada se gasta')
    if _m(p)['caca'].get('fase') not in (None, 'anda', 'no_ermo', 'ermo') and _m(p)['caca'].get('encontro'): sys.exit('há bicho na frente: antes, resolva isso. Nada se gasta')
    vao = [pid] + [c for c in (op.get('com') or '').split(',') if c and c != pid]; junto = _m(p)['caca'].get('com') or []; vao += [c for c in junto if c not in vao]
    if len(vao) > 6: sys.exit('no tronco cabem 6. Nada se gasta')
    for c in vao[1:]: _MM()._junto(E, pid, c)
    m = next((_nm(E, c) for c in vao if any(x.get('dono') == c and x.get('familia') == 'machado' for x in E['itens']['itens'].values())), None)
    if m: sys.exit(f"{m} leva machado: a mata não abre para machado. Nada se gasta")
    for o in (de, alvo):
        q = _fartura(E, o)
        if q < 0.3: sys.exit(f"{estado.em(E, o)} a mata está rala demais: o tronco não abre. Nada se gasta")
    return _anda_raiz(E, pid, p, f, de, alvo, vao)


def _fartura(E, lid): l = E['lugares'][lid]; t = l.get('coleta_teto') or {}; h = l.get('coleta') or {}; return sum(h.get(b, 0) for b in t) / max(1, sum(t.values()))
def _viz2(E, de):
    """os ermos com mata a até 2 passos do ermo `de` (pelos povoados que os têm por vizinhos)"""
    V1 = set(E['lugares'][de].get('vizinhos') or []); out = []
    for k, l in sorted(E['lugares'].items()):
        if k != de and l.get('tipo') == 'ermo' and l.get('habitat') in V.MATA and (V1 & set(l.get('vizinhos') or []) or any(b in (l.get('vizinhos') or []) for a in V1 if a in E['lugares'] for _, b in _estr(E, a))): out.append(k)
    return out
def _estr(E, a): import regiao; return regiao.estradas(E, a)


def _anda_raiz(E, pid, p, f, de, para, vao):
    import ato, tabelas_mundo as MU
    estado = _S(); C = dict(_m(p)['caca'], ermo=para); vz = [x for x in E['lugares'][para].get('vizinhos') or [] if E['lugares'].get(x, {}).get('pop')]; casa = p['lugar'] if p['lugar'] in vz or not vz else vz[0]; C['casa'] = casa; tt = E['lugares'][para].get('coleta_teto') or {}
    if C.get('quer') != 'caça' and C.get('alvo') not in tt: C['alvo'] = min(tt, default=C.get('alvo'))
    if C.get('quer') == 'caça' and C.get('alvo') not in (E['lugares'][para].get('bichos') or {}): C['alvo'] = None
    ef = _MC()._custo(E, p, pid, f) + [['pessoa', pid, 'marca.caca', 'poe', C]] + [['pessoa', c, 'marca.caca', 'poe', dict(de=pid, ermo=para)] for c in vao[1:]] + [['pessoa', c, 'lugar', 'poe', casa] for c in vao if _p(E, c)['lugar'] != casa]
    for o in (de, para): ef += [['lugar', o, f'coleta.{b}', 'soma', -min(h, max(1, round(t * 0.05)))] for b, t in (E['lugares'][o].get('coleta_teto') or {}).items() if (h := (E['lugares'][o].get('coleta') or {}).get(b, 0)) > 0]
    _ap(E, ef, f"{p['nome']} e os seus entram num tronco {estado.em(E, de)} e saem {estado.em(E, para)}", onde=para, quem=vao, tipo='lancar')
    ato.passa(E, pid, 3, 'esperar', 'leve', None, 'a noite dentro do tronco', com=vao[1:], para=False)
    return _MC()._fim(E, pid, f, f"Um tronco se abre ao entardecer. Lá dentro ninguém dorme, e ninguém fala. Na alvorada ele se abre {estado.em(E, para)}, e a mata dos dois lados está mais rala.")


def _contra(E, q): import maldicao; return T.cd(math.ceil(maldicao.firmeza(E, q) + T.passivo(_p(E, q)['atributos']['Vontade']) / 2))


def _f_carrapicho(E, pid, p, f, alvo, op):
    import teste
    q = _MM()._junto(E, pid, alvo or sys.exit('o carrapicho é para alguém: `alvo=QUEM`')); b = _p(E, q)
    if q == pid: sys.exit('em si mesmo, não serve. Nada se gasta')
    r = _MC()._rola(E, pid, f, f"prender um carrapicho em {b['nome']}", _contra(E, q)); ok = r['passou']
    ef = _MC()._custo(E, p, pid, f) + ([_poe('elementos/grudado', dict(quem=b['nome'], id=q, lugar=b['lugar'], ate=_dia(E) + V.CARRAPICHO['dias'], de=pid))] if ok else [['pessoa', q, 'memoria', 'junta', dict(dia=_dia(E), de=pid, o_que='quis me pôr um espinho na roupa', peso=-3)]])
    _ap(E, ef, f"{p['nome']} lança o carrapicho em {b['nome']}", onde=_S().onde(E, pid), quem=[pid, q], tipo='lancar')
    return _MC()._fim(E, pid, f, teste.diz(E, r) + '\n' + (f"O carrapicho fica na barra da roupa de {b['nome']}, e não se sente: por {V.CARRAPICHO['dias']} dias, `elementos.py rastro` diz onde ele está." if ok else f"{b['nome']} sente o espinho, arranca, e olha para você."))


def _f_ferida(E, pid, p, f, alvo, op):
    import teste
    a = _MM()._junto(E, pid, alvo or sys.exit('troca-se entre dois: `alvo=QUEM com=QUEM` (sem `com=`, com você)')); b = _MM()._junto(E, pid, op.get('com') or pid)
    if a == b: sys.exit('é preciso dois corpos. Nada se gasta')
    A, B = _p(E, a), _p(E, b)
    if not A.get('feridas') and not B.get('feridas'): sys.exit('nenhum dos dois tem ferida aberta. Nada se gasta')
    n = next((x['nome'] for x in (A, B) if not x.get('feridas')), None)
    if n: sys.exit(f"{n} não sangra: os dois têm de sangrar. Nada se gasta")
    import gente
    ruim = lambda x: sum(3 if y['grave'] else 1 for y in x['feridas']); quem = next((q for q, x, y in ((a, A, B), (b, B, A)) if q != pid and ruim(y) > ruim(x) and gente.opiniao(E, q, pid)[0] < 15), None); r = None
    if quem: r = _MC()._rola(E, pid, f, f"trocar a ferida de {_nm(E, quem)}", _contra(E, quem))
    ef = _MC()._custo(E, p, pid, f)
    if r and not r['passou']: ef.append(['pessoa', quem, 'memoria', 'junta', dict(dia=_dia(E), de=pid, o_que='quis me dar a ferida de outro', peso=-4)])
    else:
        for x, y in ((a, B), (b, A)): ef += [['ferida', x, 'sara', 0]] * len(_p(E, x)['feridas']) + [['ferida', x, 'abre', z['parte'], bool(z['grave'])] for z in y['feridas']]
        if quem: ef.append(['pessoa', quem, 'memoria', 'junta', dict(dia=_dia(E), de=pid, o_que='me deu a ferida de outro', peso=-5)])
    _ap(E, ef, f"{p['nome']} troca o sangue de {A['nome']} e {B['nome']}" + ('' if not r or r['passou'] else ', e não pega'), onde=_S().onde(E, pid), quem=[pid, a, b], tipo='lancar')
    return _MC()._fim(E, pid, f, (teste.diz(E, r) + '\n' if r else '') + (f"As feridas de {A['nome']} são agora de {B['nome']}, e as de {B['nome']}, de {A['nome']}." if not r or r['passou'] else f"{_nm(E, quem)} sente a carne puxar, e resiste."))


# ---------- o segundo uso do truque (§11) ----------
def outro(E, pid, f, alvo=None, op=None):
    """(magia_mundo.lancar, com `outro`) o segundo uso de um truque. None se este truque não o tem"""
    if not G.vale(E) or f not in T.TRUQUES: return None
    import caderno
    p = _p(E, pid)
    if f not in (p.get('feiticos') or []): sys.exit(f"{p['nome']} não sabe {_M().nome(f)}")
    if f not in V.TRUQUE_OUTRO or not caderno.sabe(p, 'hab/' + f): sys.exit(f"{_M().nome(f)}: segundo uso, ? (quem o faz {V.TRUQUE_TOTAL} vezes acaba por ver o que mais ele faz, se fizer)")
    q, faz, custa, _ = V.TRUQUE_OUTRO[f]; hoje = _dia(E); estado = _S(); estado.sem_luta(E); u = dict(_m(p).get('el_outro') or {})
    if u.get(f) == hoje: sys.exit('o segundo uso é um por dia. Nada se gasta')
    if estado.mana(p) < q: sys.exit(f"custa {q} de Mana; {p['nome']} tem {estado.mana(p)}. Nada se gasta")
    ef = [['pessoa', pid, 'mana', 'soma', -q], ['pessoa', pid, 'marca.el_outro', 'poe', dict(u, **{f: hoje})]]; lid = estado.onde(E, pid)
    if f == 'achar':
        d = alvo and _MM()._junto(E, pid, alvo) or sys.exit('na casa de quem? `lancar achar outro alvo=QUEM` (quem está aqui). Nada se gasta'); casa = _p(E, d).get('casa')
        n = [(i, x['dono']) for i, x in sorted(E['itens']['itens'].items()) if x.get('feito_por') == pid and (y := E['gente'].get(x.get('dono'))) and y.get('estado') == 'vivo' and y.get('lugar') == lid and (x['dono'] == d or casa and y.get('casa') == casa) and x['dono'] != pid]
        for o in sorted({o for _, o in n}): ef.append(['pessoa', o, 'memoria', 'junta', dict(dia=hoje, de=pid, o_que='a peça que você fez esquentou na minha mão', peso=1)])
        _ap(E, ef, f"{p['nome']} para na porta de {_nm(E, d)} e procura a própria obra", onde=lid, quem=[pid], tipo='lancar')
        return (f"A palma puxa {len(n)} vez{'es' if len(n) > 1 else ''}: há ali {len(n)} peça{_s(len(n))} que sai{'u' if len(n) == 1 else 'ram'} da sua mão. Quem a tem a sentiu esquentar." if n else 'A palma não puxa: nada ali saiu da sua mão.') + f" ({q} de Mana)"
    it = E['itens']['itens'].get(alvo) or sys.exit('que peça? `lancar remendar outro alvo=ITEM`. Nada se gasta')
    if it.get('dono') is None or _S().onde(E, it['dono']) != lid: sys.exit(f"{it['nome']} não está aqui, na mão de ninguém. Nada se gasta")
    if it['dono'] != pid and not (p.get('jogador') and it['dono'] in _seus(E, pid)): sys.exit(f"{it['nome']} é de {_nm(E, it['dono'])}. Nada se gasta")
    if it['tipo'] in ('nucleo', 'elixir', 'escrito', 'chave') or not it.get('dur') or it['dur'][0] > 0: sys.exit(f"{it['nome']} não quebrou: isto é só para a peça que quebrou. Nada se gasta")
    if not (op or {}).get('vai'): return f"PERGUNTA, antes de gastar: {it['nome']} volta à mão até a meia-noite, com durabilidade 1; depois MORRE, e forja nenhuma a refaz. Para fazer: `lancar remendar outro alvo={alvo} vai`"
    _ap(E, ef + [['item', alvo, 'dur', 'soma', 1], _poe(f'elementos/remendo/{alvo}', hoje)], f"{p['nome']} junta {it['nome']} com a mão, até a meia-noite", onde=lid, quem=[pid], tipo='lancar')
    return f"{it['nome']} está inteira na mão: um golpe basta para quebrar, e à meia-noite acaba para sempre. ({q} de Mana)"


def _seus(E, pid): return {k for k, x in E['gente'].items() if x.get('estado') == 'vivo' and x.get('lugar') == _p(E, pid)['lugar'] and pid in (x.get('lacos') or {})} | set((_m(_p(E, pid)).get('caca') or {}).get('com') or [])


def usou_truque(E, pid, f):
    """(magia_mundo.lancar, depois do truque) quem o faz vezes bastantes vê o segundo uso: a linha, ou ''"""
    if not G.vale(E) or f not in V.TRUQUE_OUTRO or pid not in E['gente']: return ''
    import caderno; p = _p(E, pid); n = dict(_m(p).get('el_vezes') or {})
    if caderno.sabe(p, 'hab/' + f): return ''
    n[f] = n.get(f, 0) + 1
    if n[f] < V.TRUQUE_TOTAL: _ap(E, [['pessoa', pid, 'marca.el_vezes', 'poe', n]], '(segredo do Mestre) a conta do truque', quem=[pid]); return ''
    n.pop(f); q, faz, custa, r = V.TRUQUE_OUTRO[f]; t = f"{_M().nome(f)}, o segundo uso ({q} de Mana, `lancar {f} outro`): {faz}. O que estraga: {custa}. O que responde: {r}."
    _ap(E, caderno.aprende(E, pid, 'hab/' + f, t) + [['pessoa', pid, 'marca.el_vezes', 'poe', n or None]], f"{p['nome']} vê o que mais o truque faz", quem=[pid]); return '\n' + (t if p.get('jogador') else '')


# ---------- as obras contra magia (§9): a ficha; a obra é da área 4 ----------
def peca(k, dono, **mais):
    """o registro de uma obra daqui, pronto para ['item', 'nasce', registro] (quem a faz é a área 4). O que ela guarda mora em mundo.oculto 'elementos/peca/ID'"""
    d = V.FORJA_EL[k]; return dict(dict(tipo='outro', cat=d['cat'], nome=d['nome'], dur=[4, 4], efeitos=[], historia=[], dono=dono, uso=None, onde=None, el=k), **mais)


@G.em('peca.mostra', O)
def _mostra(E, it, pid):
    if not G.vale(E): return []
    out = []; k = it.get('el'); d = V.FORJA_EL.get(k); i = it.get('id'); x = _pc(E, i) if i else {}
    if f'elementos/remendo/{i}' in _oc(E): out.append('Só está inteira até a meia-noite: depois acaba, e forja nenhuma a refaz.')
    if not d: return out
    out += [d['regra'][0].upper() + d['regra'][1:] + '.', 'O que estraga: ' + d['defeito'] + '.', 'O que responde: ' + d['resposta'] + '.']
    if k == 'prego-cego': out.append('Está escuro e morno: bebeu alguma coisa.' if x.get('cheio') else 'Está vazio.')
    if k == 'vaso-de-resto': n = sum((x.get('resto') or {}).values()); out.append(f"Guarda {n} de {V.RESTO['vaso']}." if n else 'Está vazio.')
    if x.get('posta'): out.append(f"Está em {E['lugares'][x['posta']]['nome']}.")
    return out


def _c_peca(E, pid, a, op):
    """peca [ITEM [crava|arranca|passa]]"""
    p = _p(E, pid); L_ = E['itens']['itens']; tem = [i for i, x in sorted(L_.items()) if x.get('el') in V.FORJA_EL and x.get('dono') == pid]
    if not a: return 'As obras contra magia que você leva: ' + ('; '.join(f"{i} {L_[i]['nome']}" for i in tem) or 'nenhuma') + '.'
    i = a[0]; it = L_.get(i); v = a[1] if len(a) > 1 else None
    if it is None or it.get('dono') != pid or it.get('el') not in V.FORJA_EL: sys.exit(f"não há obra dessas com você: \"{i}\". Nada mudou")
    if v is None: return '\n'.join([it['nome'] + '.'] + _mostra(E, it, pid) + ({'estaca': ['`elementos.py peca ' + i + ' crava|arranca`'], 'soleira-gêmea': ['`elementos.py peca ' + i + ' crava|passa|arranca`']}.get(it['el'], [])))
    if it['el'] not in ('estaca', 'soleira-gêmea') or v not in ('crava', 'arranca', 'passa') or v == 'passa' and it['el'] == 'estaca': sys.exit(f"{it['nome']} não se {v}: `elementos.py peca {i}`. Nada mudou")
    import ato
    p = _S().presente(E, pid, 'mexer nisto'); lid = p['lugar']; est = it['el'] == 'estaca'; k = f'elementos/estaca/{lid}'
    if v == 'crava':
        c = [j for j in tem if L_[j]['el'] == it['el'] and not _pc(E, j).get('posta')]
        if _pc(E, i).get('posta'): sys.exit(f"{it['nome']} já está posta em {E['lugares'][_pc(E, i)['posta']]['nome']}. Nada mudou")
        if est and len(c) < 4: sys.exit(f"são 4, uma por canto; com você há {len(c)}. Nada mudou")
        if est and _oc(E).get(k): sys.exit('esta casa já tem as quatro. Nada mudou')
        n, pq = ato.passa(E, pid, 1, 'trabalhar', 'leve', None, f"crava {it['nome']}", para=False)
        if not n or E['gente'][pid]['estado'] != 'vivo': return f'Nada feito: {pq}.'
        us = c[:4] if est else [i]; _ap(E, [_poe_pc(E, j, posta=lid, de=pid) for j in us] + ([_poe(k, dict(de=pid, ids=us))] if est else []), f"{p['nome']} crava {it['nome']} em {E['lugares'][lid]['nome']}", onde=lid, quem=[pid])
        return 'As quatro entram no chão, uma por canto, e a casa fica surda por dentro: ninguém salta para cá, nem daqui, nem você.' if est else 'A pedra assenta na porta. ' + ('Do outro lado há outra igual: quem pisar numa sai na outra.' if _gemea(E, i) else 'Falta a irmã dela, noutra porta.')
    if not _pc(E, i).get('posta'): sys.exit(f"{it['nome']} não está posta em lugar nenhum. Nada mudou")
    if _pc(E, i)['posta'] != lid: sys.exit(f"{it['nome']} está em {E['lugares'][_pc(E, i)['posta']]['nome']}, e você não. Nada mudou")
    if v == 'arranca':
        n, pq = ato.passa(E, pid, 1, 'trabalhar', 'leve', None, f"arranca {it['nome']}", para=False)
        if not n or E['gente'][pid]['estado'] != 'vivo': return f'Nada feito: {pq}.'
        us = (_oc(E).get(k) or {}).get('ids') or [i] if est else [i]
        _ap(E, [_poe_pc(E, j, posta=None, de=None) for j in us if j in L_] + ([_poe(k, None)] if est else []), f"{p['nome']} arranca {it['nome']}", onde=lid, quem=[pid]); return 'Arrancada uma, as quatro caem: a casa volta a ouvir.' if est else 'A pedra sai da porta, e a passagem morre.'
    g = _gemea(E, i) or sys.exit('a outra não está posta: não há para onde. Nada mudou'); para = _pc(E, g)['posta']; m = _E()
    if _pc(E, i).get('uso') == _dia(E) or _pc(E, g).get('uso') == _dia(E): sys.exit('uma vez por dia. Nada mudou')
    if m and any(m.fechado(E, x) for x in (lid, para)): sys.exit('a pedra está fria: um dos dois lados está fechado. Nada mudou')
    if _na_estrada(p): sys.exit('no meio de uma saída, não. Nada mudou')
    if any(q > 0 for q in (p.get('carga') or {}).values()): sys.exit('com carga ela não deixa: guarde-a antes. Nada mudou')
    _ap(E, [['pessoa', pid, 'lugar', 'poe', para], _poe_pc(E, i, uso=_dia(E)), _poe_pc(E, g, uso=_dia(E))], f"{p['nome']} pisa numa soleira e sai noutra", onde=para, quem=[pid], tipo='viagem')
    return f"Um passo, e você está {_S().em(E, para)}."


def _gemea(E, i):
    x = E['itens']['itens'][i]; o = _pc(E, i).get('posta'); return next((j for j, y in sorted(E['itens']['itens'].items()) if j != i and y.get('el') == 'soleira-gêmea' and y.get('dono') == x.get('dono') and _pc(E, j).get('posta') not in (None, o)), None)


# ---------- os comandos do resto (§8) ----------
def _c_resto(E, pid, a, op):
    """resto · resto corpo|chao|ferro [com=ITEM] [vai] · resto enterra · resto cava LUGAR"""
    estado = _S(); p = _p(E, pid); r = resto(p); q = a[0] if a else None; lid = estado.onde(E, pid); hoje = _dia(E)
    if q is None: return '\n'.join(voce(E, tudo=True) or ['Você não carrega resto nenhum.'])
    if q == 'enterra':
        n = (p.get('carga') or {}).get('sal preto', 0)
        if not n: sys.exit('não há sal preto na carga. Nada mudou')
        longe = (E['lugares'].get(lid) or {}).get('tipo') == 'ermo'; ef = [['pessoa', pid, 'carga.sal preto', 'soma', -n], ['pessoa', pid, 'marca.el_preto', 'poe', None]]; abriu = []
        if not longe: x, abriu = larga(E, lid, (_m(p).get('el_preto') or {}).get('r') or {'sal': n}, pid); ef += x
        _ap(E, ef, f"{p['nome']} enterra {n} de sal preto", onde=lid, quem=[pid]); return f"O sal preto vai para debaixo da terra ({n})." + ('' if longe else ' Perto de poço e de horta: o que estava nele fica aqui.') + _abriu(E, lid, abriu)
    if q == 'cava':
        import ato, regiao
        p = estado.presente(E, pid, 'cavar'); es = {o: e for e, o in regiao.estradas(E, p['lugar'])}; e = es.get(a[1]) if len(a) > 1 else next((e for e in es.values() if (E['lugares'][e].get('fechada') or {}).get('por') == 'a parede de terra'), None)
        if e is None or (E['lugares'][e].get('fechada') or {}).get('por') != 'a parede de terra': sys.exit('não há parede de terra nessa estrada. Nada mudou')
        f, pq = ato.passa(E, pid, V.PAREDE['cava'], 'trabalhar', 'pesado', None, 'cava a parede de terra')
        if f < V.PAREDE['cava']: return f"Você cava {f} bloco{_s(f)}, e para: {pq}. A parede continua de pé."
        _ap(E, [['lugar', e, 'fechada', 'poe', None], _poe(f'elementos/muro/{e}', None)], f"{p['nome']} abre a estrada", onde=p['lugar'], quem=[pid]); return 'A parede vem abaixo: a estrada está aberta.'
    if q not in ('corpo', 'chao', 'chão', 'ferro'): sys.exit('`elementos.py resto` · `resto corpo|chao|ferro [com=ITEM]` · `resto enterra` · `resto cava LUGAR`. Nada mudou')
    if not r: sys.exit('você não carrega resto nenhum. Nada mudou')
    if q == 'corpo': return 'Fica com você.\n' + '\n'.join(voce(E, tudo=True))
    nv = _m(p).get('resto_novo') or {}; novo = {e: min(n, r.get(e, 0)) for e, n in (nv.get('r') or {}).items() if r.get(e)} if estado.agora(E) - nv.get('b', -99) <= 1 else {}
    if q == 'ferro':
        i = op.get('com') or next((j for j in _pecas(E, pid, 'vaso-de-resto')), None); it = E['itens']['itens'].get(i) if i else None
        if not it or it.get('dono') != pid or it.get('el') != 'vaso-de-resto': sys.exit('é preciso um vaso de resto. Nada mudou')
        x = dict(_pc(E, i).get('resto') or {}); cb = V.RESTO['vaso'] - sum(x.values())
        if cb <= 0: sys.exit('o vaso está cheio: leve-o à bigorna. Nada mudou')
        sai, fica = _tira(r, min(cb, sum(r.values()))); op_ = next((e for e in sai if TS.OPOSTA.get(e) in {**x, **sai}), None); ef = [['pessoa', pid, 'marca.resto', 'poe', fica or None], ['pessoa', pid, 'marca.resto_novo', 'poe', None]]
        if op_ and 'vai' not in a: return f"PERGUNTA, antes de mudar nada: o que você carrega é o contrário do que está no vaso, ou de si mesmo ({', '.join(sorted({**x, **sai}))}). Posto junto, o vaso racha e se perde, e tudo cai neste chão. Para fazer: `resto ferro com={i} vai`"
        if op_:
            y, abriu = larga(E, lid, {e: x.get(e, 0) + sai.get(e, 0) for e in {**x, **sai}}, pid); _ap(E, ef + y + [['item', i, 'some'], _poe('elementos/peca/' + i, None)], 'o vaso racha', onde=lid, quem=[pid]); return 'O que você põe é o contrário do que já estava lá: o vaso racha de cima a baixo, e cai tudo no chão.' + _abriu(E, lid, abriu)
        for e, n in sai.items(): x[e] = x.get(e, 0) + n
        _ap(E, ef + [_poe_pc(E, i, resto=x)], f"{p['nome']} põe a mão no vaso", onde=lid, quem=[pid]); return f"O vaso esfria a mão. Guarda agora {sum(x.values())} de {V.RESTO['vaso']}."
    if not novo: sys.exit('o que já assentou no corpo não cai no chão: só o da luta de há pouco (até 1 bloco). Para o resto, o vaso, o sal ou a bigorna. Nada mudou')
    if lid not in E['lugares']: sys.exit('aqui não há chão que o leve. Nada mudou')
    fica = {e: n - novo.get(e, 0) for e, n in r.items() if n > novo.get(e, 0)}; ef, abriu = larga(E, lid, novo, pid)
    _ap(E, [['pessoa', pid, 'marca.resto', 'poe', fica or None], ['pessoa', pid, 'marca.resto_novo', 'poe', None]] + ef, f"{p['nome']} encosta a mão no chão", onde=lid, quem=[pid])
    return f"Você encosta a palma no chão, e {sum(novo.values())} do que sobrou vai embora por ela." + _abriu(E, lid, abriu)


def _abriu(E, lid, fs): return ''.join(f" O chão não aguenta mais disso: {V.NODOA[f][0]}." for f in fs)


def _forja(E, pid):
    """(mão, o porquê de não bater aqui)"""
    import oficio
    p = _p(E, pid); lid = p['lugar']; m = oficio.mao(p, 'forja'); return m, 'bater resto pede mão de forja de Aprendiz para cima' if m < V.RESTO['bate_mao'] else 'aqui não há bigorna' if _S().fora(E, pid) or oficio.banca(E, lid, 'forja') is None else None


def _ch_bate(E, p, m, contra):
    """a chance do malho, com o corpo de agora: a conta do teste.rola, sem rolar"""
    import corpo; v = p['atributos']['Vontade']; return T.chance_teste(math.ceil(contra - T.bonus(v) - 2 * m - corpo.pena(p, _S().agora(E))), n=(T.dados_atr(v), T.meio_dado(v)))


def _paga_bate(E, p, b, n):
    """(a conta dos últimos 28 dias, até quanto b paga a p por n de resto batido)"""
    gb = _m(p).get('el_bateu') or {}; gb = gb if _dia(E) - gb.get('dia', -999) < V.RESTO['janela'] else dict(dia=_dia(E), n=0)
    return gb, max(0, min(V.RESTO['prata'] * n, b['moedas'], V.RESTO['prata_janela'] - gb['n']))


def _c_bate(E, pid, a, op):
    """bate PESSOA|vaso|sal [conta|vai]: diz a conta, e só o `vai` desce o malho"""
    import ato, teste, caderno, gente
    p = _S().presente(E, pid, 'bater na bigorna'); m, pq = _forja(E, pid); vai = 'vai' in a and 'conta' not in a; a = [x for x in a if x not in ('conta', 'vai')]; lid = p['lugar']; hoje = _dia(E)
    if not a: sys.exit('bater o quê? `elementos.py bate PESSOA|vaso|sal` (eu: o seu). Nada mudou')
    if pq: sys.exit(pq + '. Nada mudou')
    q = None; i = None; sal = 0
    if a[0] == 'vaso':
        i = op.get('com') or next((j for j in _pecas(E, pid, 'vaso-de-resto') if _pc(E, j).get('resto')), None); r = dict(_pc(E, i).get('resto') or {}) if i in E['itens']['itens'] and E['itens']['itens'][i].get('dono') == pid else {}
        if not r: sys.exit('não há vaso cheio com você. Nada mudou')
    elif a[0] == 'sal':
        sal = (p.get('carga') or {}).get('sal preto', 0); r = dict((_m(p).get('el_preto') or {}).get('r') or ({'sal': sal} if sal else {}))
        if not sal: sys.exit('não há sal preto na carga. Nada mudou')
    else:
        q = _MM()._junto(E, pid, a[0]); b = _p(E, q); r = resto(b)
        if not r: sys.exit(f"{b['nome']} põe a mão na bigorna, e não há o que bater. Nada mudou" if q != pid else 'você não carrega resto nenhum. Nada mudou')
        if q != pid and gente.opiniao(E, q, pid)[0] <= -3: sys.exit(f"{b['nome']} não põe a mão debaixo do seu malho. Nada mudou")
    bt, fica = _tira(r, V.RESTO['bate_max']); n = sum(bt.values()); contra = V.RESTO['bate_base'] + V.RESTO['bate_por'] * n; preco = 0
    if q and q != pid:                                          # a aldeia paga pouco por isto: até 24 de prata em 28 dias, da bolsa de quem se livra
        gb, ate = _paga_bate(E, p, b, n)
        preco = ate if op.get('paga') is None else int(op['paga']) if str(op['paga']).isdigit() and int(op['paga']) <= ate else sys.exit(f"o preço é até {ate}: `paga=N`. Nada mudou")
    ch = _ch_bate(E, p, m, contra)
    if not vai: return f"Bater {n} de resto: 1 bloco pesado, Vontade contra {contra}, com +{2 * m} da mão de forja: {ch:.0%}, com o corpo de agora. Se falhar, metade morre e metade entra em você." + (f" {b['nome']} paga {preco} de prata." if preco else '') + f" Nada rolou. Para fazer: `elementos.py bate {' '.join([a[0]] + [f'{k}={v}' for k, v in op.items() if k in ('com', 'paga')])} vai`"
    f, pq = ato.passa(E, pid, 1, 'trabalhar', 'pesado', None, 'o malho desce ao lado dos dedos' if q else 'bate o resto na bigorna')
    if not f: sys.exit(f'não deu para começar: {pq}')
    if q and resto(_p(E, q)) != r: return 'O bloco passou, e já não há o que bater.'
    if sal and (_p(E, pid).get('carga') or {}).get('sal preto', 0) < sal: return 'O bloco passou, e o sal já se desfez: voltou para o corpo de quem o levava. Não há o que bater.'      # (variedade) a meia-noite veio no meio do bloco
    d = teste.rola(E, 'bater o resto na bigorna', 'Vontade', contra, mais=2 * m, quem=pid, rotulo=None); ok = d['passou']; ef = []
    if q: ef += [['pessoa', q, 'marca.resto', 'poe', fica or None]] + ([['pessoa', q, 'moedas', 'soma', -preco], ['pessoa', pid, 'moedas', 'soma', preco], ['pessoa', pid, 'marca.el_bateu', 'poe', dict(gb, n=gb['n'] + preco)]] if preco else []) + ([['pessoa', q, 'memoria', 'junta', dict(dia=hoje, de=pid, o_que='tirou o peso da minha mão na bigorna', peso=5 if ok else 2)]] if q != pid else [])
    elif i: ef.append(_poe_pc(E, i, resto=fica or None))
    else: ef += [['pessoa', pid, 'carga.sal preto', 'soma', -sal], ['pessoa', pid, 'marca.el_preto', 'poe', None]]
    if not ok: e_ = _tira(bt, (n + 1) // 2)[0]; ef = [x for x in ef if not (q == pid and x[2] == 'marca.resto')] + [x for x in poe_resto(E, pid, e_, com=fica if q == pid else None)]
    cx = _oc(E).get('elementos/cena') or {}
    if q and cx.get('quem') == q and not cx.get('fim'): ef.append(_poe('elementos/cena', dict(cx, fim=hoje)))
    es = sorted(bt)
    if ok:
        for e in es:
            if p.get('jogador') and f'ess/{e}' in (_pags_ess() or ()) and not caderno.sabe(p, f'ess/{e}'): ef += caderno.aprende(E, pid, f'ess/{e}', _pags_ess()[f'ess/{e}'])
    _ap(E, ef, f"{p['nome']} bate resto na bigorna: " + ('morre em faísca' if ok else 'metade entra nele'), onde=lid, quem=[pid] + ([q] if q and q != pid else []))
    return teste.diz(E, d) + '\n' + (f"O resto morre em faísca, e a faísca tem a cor do que ele era: {', '.join(es)}." if ok else 'O malho escorrega: metade morre, metade sobe pelo cabo e entra em você.') + (_aviso(E, pid) and f" Você carrega {sum(resto(_p(E, pid)).values())}, e aguenta {cabe(p)}{_aviso(E, pid)}." if not ok else '') + (f" {b['nome']} paga {preco} de prata." if preco else '')


def _pags_ess():
    """as páginas de essência que a área 0 escreve, se as escreve: {página: texto}"""
    f = getattr(_E(), 'pagina_ess', None); return f() if f else {}


def _c_fecha(E, pid, a, op):
    """fecha [vai]: fechar a nódoa daqui antes do tempo; diz o que custa, e só o `vai` o gasta"""
    import ato, gente; vai = 'vai' in a; a = [x for x in a if x != 'vai']
    p = _S().presente(E, pid, 'fechar a nódoa'); lid = p['lugar']; ns = nodoas(E, lid); hoje = _dia(E)
    if a and a[0] in E['lugares'] and a[0] != lid: sys.exit('é preciso estar lá. Nada mudou')
    if not ns: sys.exit('o chão daqui está quieto. Nada mudou')
    f = ns[0]; sinal, como, bens, bl = V.NODOA[f]; ef = []; cg = p.get('carga') or {}
    for b, n in bens.items():
        ks = [k for k in sorted(cg) if k.partition(':')[0] == b and cg[k] > 0]; tem = sum(cg[k] for k in ks)
        if tem < n: sys.exit(f"{sinal}. Fecha-se assim: {como}. Você leva {tem} de {b}. Nada mudou")
        for k in ks: q = min(n, cg[k]); n -= q; q and ef.append(['pessoa', pid, 'carga.' + k, 'soma', -q])
    v = str(op.get('verdade') or '').strip()
    if f == 'fado':
        if len(v) < 12: sys.exit(f"{sinal}. Fecha-se assim: {como}. Nada mudou")
        q = next((q for q, x in sorted(E['gente'].items(), key=lambda t: -gente.opiniao(E, t[0], pid)[0]) if q != pid and x.get('estado') == 'vivo' and x.get('lugar') == lid), None) or sys.exit('não há quem ouça. Nada mudou'); ef.append(['pessoa', q, 'memoria', 'junta', dict(dia=hoje, de=pid, o_que='disse em voz alta: ' + v[:60], peso=-2)])
    if not vai: return f"PERGUNTA, antes de gastar: {sinal}. Fecha-se assim: {como}. Leva {bl} bloco{_s(bl)} pesado{_s(bl)}" + (' e ' + ', '.join(f'{n} de {b}' for b, n in bens.items()) + ' da sua carga' if bens else '') + (f"; quem ouve é {_nm(E, q)}, que guarda o que você disser, e gosta um pouco menos de você" if f == 'fado' else '') + '. Para fazer: `elementos.py fecha' + (' verdade="..."' if f == 'fado' else '') + ' vai`'
    k, pq = ato.passa(E, pid, bl, 'trabalhar', 'pesado', None, 'fecha o chão')
    if k < bl: return f"Você para no meio ({pq}): o chão continua como estava."
    cg = _p(E, pid).get('carga') or {}      # (variedade) a meia-noite do meio do trabalho pode ter levado o que o fecho gasta
    if any(cg.get(x[2][6:], 0) < -x[4] for x in ef if x[0] == 'pessoa' and x[2].startswith('carga.')): return 'O trabalho passou da meia-noite, e o que ele pedia da sua carga já não está com você: o chão continua como estava.'      # (variedade)
    b = dict(_oc(E).get(f'elementos/{lid}') or {}); fam = {x: y for x, y in (b.get('fam') or {}).items() if x != f}; b['fam'] = fam
    if not fam: b.pop('fam')
    _ap(E, ef + [_poe(f'elementos/{lid}', b or None)], f"{p['nome']} fecha a nódoa", onde=lid, quem=[pid]); return f"O chão se fecha: {como}. O sinal some."


def _c_rastro(E, pid, a, op):
    """rastro: aonde foi quem levou o carrapicho"""
    import viagem
    g = _oc(E).get('elementos/grudado'); p = _p(E, pid)
    if not g or g['ate'] < _dia(E) or g.get('de') not in (None, pid) and g['de'] not in _seus(E, pid) and _p(E, g['de']).get('lugar') != p.get('lugar') if g and g.get('de') in E['gente'] else not g or g['ate'] < _dia(E): sys.exit('não há nada seu grudado em ninguém. Nada mudou')
    lid = (E['gente'].get(g.get('id')) or {}).get('lugar') or g['lugar']; aqui = _S().onde(E, pid)
    if lid not in E['lugares']: sys.exit('o fio se perdeu. Nada mudou')
    r = '' if lid == aqui else viagem.rota(E, p['lugar'], lid); return f"O espinho puxa: {g['quem']} está {_S().em(E, lid)}" + (', aqui mesmo' if lid == aqui else f'. {r}' if r else '') + f". Vale até o Dia {g['ate']}."


def _c_outro(E, pid, a, op):
    """outro TRUQUE ALVO [vai]: o segundo uso de um truque (o mesmo que `lancar TRUQUE outro alvo=ALVO`)"""
    a = list(a); vai = 'vai' in a; a = [x for x in a if x != 'vai']; f, n = T.acha_feitico(a, _p(E, pid).get('feiticos') or ()) if a else (None, 0)
    if f and f not in T.TRUQUES: sys.exit(f'{_M().nome(f)} não tem segundo uso. Nada mudou')
    if not f: sys.exit('que truque? `elementos.py outro TRUQUE ALVO`. Nada mudou')
    return outro(E, pid, f, a[n] if len(a) > n else None, dict(outro=True, vai=vai)) or sys.exit(f'{_M().nome(f)} não tem segundo uso. Nada mudou')


COMANDOS = {'resto': _c_resto, 'bate': _c_bate, 'fecha': _c_fecha, 'rastro': _c_rastro, 'peca': _c_peca, 'outro': _c_outro}


def comando(E, pid, a, op=None):
    """(elementos.comando) `resto`, `bate`, `fecha`, `rastro`, `peca`: o texto; None se o verbo não é daqui"""
    if not a or a[0] not in COMANDOS: return None
    if not G.vale(E): sys.exit('este mundo ainda não recebeu a etapa da variedade. Nada mudou.')
    if not pid or E['gente'].get(pid, {}).get('estado') != 'vivo': sys.exit('não há personagem vivo. Nada mudou.')
    _S().sem_luta(E); return COMANDOS[a[0]](E, pid, list(a[1:]), op or {})


# ---------- as telas ----------
def _em_voce(t):      # (variedade) o sinal do resto, dito a quem o carrega (a tabela fala de fora)
    for a, b in (('quando ele senta', 'quando você senta'), ('na mão dele', 'na sua mão'), ('o prato dele', 'o seu prato'), ('responde antes', 'você responde antes')): t = t.replace(a, b)
    return t[0].upper() + t[1:]


def voce(E, tudo=False):
    """o corpo: quanto carrega, de quantos cabem, o sinal; e o que fazer com isso"""
    if not G.vale(E): return []
    eu = _S().eu(E); p = E['gente'].get(eu)
    if not p: return []
    r = resto(p); L = []
    if r:
        n, t = sum(r.values()), cabe(p); f = familia(_maior(r)); d = V.RESTO_CORPO[f]
        L.append(f"Resto no corpo: {n} de {t} ({', '.join(f'{q} de {_ess_diz(e)}' for e, q in sorted(r.items()))}). {_em_voce(d[0])}." if n <= t else f"Resto no corpo: {n} de {t} ({', '.join(f'{q} de {_ess_diz(e)}' for e, q in sorted(r.items()))}). {_aviso(E, eu)[2:]}. {_em_voce(d[0])}.")
        if n == t: L[-1] += f" CHEIO: {d[1]}; mas {d[2]}."      # (variedade) a quem já passou, o aviso de cima basta
        if n >= t and f == 'céu':
            import ceu; lid = _S().onde(E, eu); q = ceu.nome(E, lid, _S().agora(E) + _BD()) if ceu.vale(E) else None
            if q: L.append(f"O céu de amanhã a esta hora: {q}.")
        if (nv := _m(p).get('resto_novo')) and _S().agora(E) - nv.get('b', -99) <= 1: L.append('O da última luta ainda não assentou: `elementos.py resto chao` o larga aqui (o chão guarda).')
        elif tudo: L.append('Sai 1 a cada 7 dias sem lançar nada de grau 2 ou mais.' + (' Na bigorna: `elementos.py bate eu`.' if (p.get('maestria') or {}).get('forja', 0) >= V.RESTO['bate_mao'] else ''))
    d = _m(p).get('el_preto')
    if (p.get('carga') or {}).get('sal preto') and d: L.append(f"Sal preto na carga ({p['carga']['sal preto']}): enterre (`elementos.py resto enterra`) ou bata até o fim do Dia {d['d'] + V.RESTO['preto'] - 1}. No Dia {d['d'] + V.RESTO['preto']} ele se desfaz, e volta para o corpo o que está nele ({sum((d.get('r') or {'sal': p['carga']['sal preto']}).values())} de resto).")
    if len(c := [i for i in _pecas(E, eu, 'prego-cego') if _pc(E, i).get('cheio')]) >= 2: L.append(f'{len(c)} pregos cheios na mesma bolsa: vazam 1 de resto por dia no seu corpo, até sobrar um só.')
    for q in sorted(_seus(E, eu)):      # quem anda com ele e passou da conta também pode queimar a casa dos dois
        if q != eu and (a := _aviso(E, q)) and sum(resto(_p(E, q)).values()) > cabe(_p(E, q)): L.append(f"{_nm(E, q)} carrega {sum(resto(_p(E, q)).values())} de resto, e aguenta {cabe(_p(E, q))}{a}.")
    return L


def mesa(E):
    if not G.vale(E): return []
    eu = _S().eu(E); p = E['gente'].get(eu)
    if not p: return []
    L = []; r = _oc(E).get('elementos/recado'); c = _oc(E).get('elementos/cena') or {}; lid = _S().onde(E, eu)
    if r and _dia(E) - r[0] <= 1: L.append(r[1] if len(r[1]) <= 170 else r[1][:167] + '...')
    if c and not c.get('fim') and _dia(E) - c['dia'] < 7 and (q := E['gente'].get(c['quem'])) and q.get('estado') == 'vivo' and q.get('lugar') == p.get('lugar') and resto(q):
        n = min(sum(resto(q).values()), V.RESTO['bate_max']); L.append(f"{q['nome']} espera à porta da oficina com a mão estendida: {V.RESTO_CORPO[familia(_maior(resto(q)))][0]}. Bater isso na bigorna: `elementos.py bate {c['quem']} conta` ({n}; até {_paga_bate(E, p, q, n)[1]} de prata), até o Dia {c['dia'] + 6}.")
    for f in nodoas(E, lid) if lid in E['lugares'] else []: L.append(f"O chão daqui: {V.NODOA[f][0]}. Magia dessa família ali vai mais forte, e deixa mais resto. Fecha-se: {V.NODOA[f][1]} (`elementos.py fecha`).")
    return L[:3]


def so_mestre(E):
    if not G.vale(E): return []
    oc = _oc(E); L = []; f = oc.get('elementos/fundo')
    if f: L.append(f"resto largado no chão: {f['n']} (dele, na dezena: {f.get('dele', 0)})")
    ch = [f"{p['nome']} ({sum(resto(p).values())} de {cabe(p)})" for p in E['gente'].values() if p.get('estado') == 'vivo' and not p.get('jogador') and cheio(p)]
    if ch: L.append('cheios de resto: ' + '; '.join(ch[:5]))
    ns = [f"{E['lugares'][k[10:]]['nome']} ({', '.join(nodoas(E, k[10:]))})" for k in oc if k.startswith('elementos/') and k[10:] in E['lugares'] and nodoas(E, k[10:])]
    if ns: L.append('nódoas abertas: ' + '; '.join(ns[:5]))
    return L


def ver(E, pid):
    """(elementos.ver) o que há desta parte aqui e agora"""
    L = voce(E, tudo=True); ns = nodoas(E, _S().onde(E, pid)); L += [f"O chão daqui: {V.NODOA[f][0]} (`elementos.py fecha`)." for f in ns]; t = _pecas_dele(E, pid)
    return L + ([f"Obras contra magia com você: {', '.join(E['itens']['itens'][i]['nome'] for i in t)} (`elementos.py peca`)."] if t else []) + (['`elementos.py rastro`: o carrapicho ainda puxa.'] if _oc(E).get('elementos/grudado') and _oc(E)['elementos/grudado'].get('de') == pid else [])


def _pecas_dele(E, pid): return [i for i, x in sorted(E['itens']['itens'].items()) if x.get('el') in V.FORJA_EL and x.get('dono') == pid]
def prata_nova(E): return 0      # daqui não nasce prata: a bigorna, a raiz e o serviço só a mudam de mão
def retomar(E):
    if not G.vale(E): return []
    p = E['gente'].get(_S().eu(E)) or {}; r = resto(p) if p else {}
    return [f"Resto no corpo: {sum(r.values())} de {cabe(p)}" + (', CHEIO' if sum(r.values()) == cabe(p) else _aviso(E, _S().eu(E)) if sum(r.values()) > cabe(p) else '') + '.'] if r and sum(r.values()) >= cabe(p) - 1 else []


# ---------- quem sabe os novos, quando a etapa entra (o segredo: tabelas_segredo.ELEMENTOS['QUEM_SABE']) ----------
def _quem_sabe(): import tabelas_segredo; return {k: v for k, v in (getattr(tabelas_segredo, 'ELEMENTOS', {}) or {}).get('QUEM_SABE', {}).items() if k in N}


def _herda(E, k, quer):
    """quem sabe k: a pessoa anotada; morta ou desconhecida, a de mais mão da mesma tradição; None se não há ninguém"""
    p = E['gente'].get(quer)
    if p and p.get('estado') == 'vivo' and not p.get('jogador'): return quer
    t = N[k]['trad']; c = [q for q, x in E['gente'].items() if x.get('estado') == 'vivo' and not x.get('jogador') and x.get('tradicao') == t and k not in (x.get('feiticos') or ())]
    return max(sorted(c), key=lambda q: ((E['gente'][q].get('maestria') or {}).get(t, 0), -len(E['gente'][q].get('feiticos') or ()))) if c else None


def _velho(E):
    import json
    v = [q for q, x in sorted(E['gente'].items()) if x.get('estado') == 'vivo' and not x.get('jogador')]; c = [q for q in v if 'os_velhos' in json.dumps(_m(E['gente'][q]).get('alma') or '', ensure_ascii=False)]
    return max(c or v, key=lambda q: E['gente'][q].get('idade') or 0) if v else None


def _fundo_de(E, lid, k):
    """a sala funda da masmorra lid; sem ela no mapa, a de outra qualquer, sempre a mesma"""
    import magia5
    S_ = magia5._salas(E); ls = sorted(S_); m = lid if lid in S_ else ls[_S().sorte_fixa(E, 'elementos|fundo|' + k).randrange(len(ls))] if ls else None
    return magia5._fundo(E, S_[m]) if m else None


def efeitos_entrada(E):
    """[(tipo, efeitos, texto, lugar)]: os de grau 1 e 2 em gente viva da tradição; os de cima ficam anotados e só viram papel quando alguém chega perto; 0 a 2 de resto em quem lança forte. A ficha de quem joga não muda"""
    registra(E); out = []; livro = {}; dia = _dia(E); ganha = {}
    for k, (como, x) in _quem_sabe().items():
        if como == 'gente' or como == 'laço' or como == 'segredo':
            q = _velho(E) if como == 'segredo' else _herda(E, k, x)
            if q: ganha.setdefault(q, []).append(k)
            else: livro[k] = _fundo_de(E, None, k)
        elif como in ('escrito', 'livro'):
            l = E['lugares'].get(x) or {}; livro[k] = x if l and l.get('tipo') != 'masmorra' else _fundo_de(E, x, k)
        elif como == 'lugar' and x not in E['lugares']: livro[k] = _fundo_de(E, None, k)      # neste mundo não há o chão que o ensina: resta o papel
        elif como == 'fora': import tabelas_reinos as TR; b = (TR.FORA.get(x) or {}).get('borda'); livro[k] = b if b in E['lugares'] else _fundo_de(E, None, k)      # o que é de outro reino: o papel está na terra da borda, por onde a gente de lá entra
    for q, ks in sorted(ganha.items()): out.append(('mestre', [['pessoa', q, 'feitico', 'aprende', k] for k in ks if k not in (_p(E, q).get('feiticos') or ())], f"(segredo do Mestre) {_nm(E, q)} já sabia {' e '.join(_M().nome(k) for k in ks)}, e não dizia", None))
    livro = {k: v for k, v in livro.items() if v}
    if livro: out.append(('variedade', [_poe('elementos/livro', livro)], '(segredo do Mestre) papéis que ninguém achou', None))
    ef = []
    for q in _fortes(E):
        n = _S().sorte_fixa(E, f'elementos|resto|{q}|entrada').randrange(3); ks = [k for k in _p(E, q)['feiticos'] if (T.FEITICOS.get(k) or {}).get('grau', 0) >= 3 and ess(k)]
        if n and ks: ef += [['pessoa', q, 'marca.resto', 'poe', {ess(ks[0]): n}], ['pessoa', q, 'marca.resto_dia', 'poe', dia]]
    if ef: out.append(('variedade', ef, '(segredo do Mestre) o que a magia forte já deixou nos corpos', None))
    return out


def _papeis(E):
    """(a virada) o papel anotado nasce quando quem joga chega perto do lugar dele"""
    L = _oc(E).get('elementos/livro')
    if not L: return
    import itens, tabelas_feiticos as TF
    eu = _S().eu(E); l = _S().onde(E, eu) if eu else None; perto = {l} | set((E['lugares'].get(l) or {}).get('vizinhos') or ()); fica = dict(L); ef = []
    for k, x in sorted(L.items()):
        lug = E['lugares'].get(x) or {}
        if x not in E['lugares']: fica.pop(k); continue
        if x in perto or lug.get('masmorra') in perto: fica.pop(k); ef.append(['item', 'nasce', itens.item('escrito', itens.cat_escrito([k]), TF.NOME_ACHADO[N[k]['trad']][0], onde=x, feiticos=[k])])
    if len(fica) != len(L): _ap(E, ef + [_poe('elementos/livro', fica or None)], '(segredo do Mestre) um papel no fundo de um lugar')


def nao_ensina(E, mid, pid, f):
    """(magia_mundo._fonte) o porquê de quem sabe um dos novos não o ensinar a pid agora, ou None"""
    if f not in N or not G.vale(E): return None
    import gente
    q = _quem_sabe().get(f) or ('', ''); o = gente.afeto(E, mid, pid)[0] if q[0] == 'laço' else gente.opiniao(E, mid, pid)[0]; quer = 40 if q[0] == 'laço' else 10 if q[0] == 'segredo' else None
    return f"{_nm(E, mid)} ouve o nome, e muda de assunto: ainda não é para você" if quer is not None and o < quer else None


def calado(E, pid, f):
    """o nome deste feitiço ainda não chegou ao ouvido de pid? Para ele, é palavra que não existe: a recusa é a do nome errado"""
    if f not in N or not G.vale(E): return False
    import caderno; p = E['gente'].get(pid) or {}; aqui = p.get('lugar')
    if f in (p.get('feiticos') or ()) or caderno.sabe(p, 'comb/fei-' + f): return False
    if any(f in (x.get('feiticos') or ()) and x.get('lugar') == aqui and x.get('estado') == 'vivo' and nao_ensina(E, k, pid, f) is None for k, x in E['gente'].items() if k != pid): return False
    return not any(f in (it.get('feiticos') or ()) and (it.get('dono') == pid or it.get('onde') == aqui) for it in E['itens']['itens'].values())


def paginas(E): return len(N) + len(V.PAGINA)


import caderno as _caderno      # no fim: o caderno só pede o quadro
_caderno.soma_total('comb', paginas)
_caderno.soma_total('hab', lambda E: len(V.TRUQUE_OUTRO))


def main(a):
    import estado, ato, sombra
    E = estado.carrega(); G.carrega(); op = {x.split('=', 1)[0]: x.split('=', 1)[1] for x in a if re.match(r'^[a-z_]+=', x)}; pos = [x for x in a if not re.match(r'^[a-z_]+=', x)]
    pid = op.pop('quem', None) or estado.eu(E); out = comando(E, pid, sombra.palavras('elementos', pos, op) if pos else pos, op)
    if out is None: sys.exit('os daqui: ' + ', '.join(COMANDOS))
    estado.grava(E); print(out); u = ato.ultima_linha(E, estado.eu(E)); u and print(u)


if __name__ == '__main__': __import__('elementos_var').main(sys.argv[1:])
