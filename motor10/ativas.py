#!/usr/bin/env python3
"""ativas.py — MOTOR 10, A ETAPA DA VARIEDADE, área 8: AS HABILIDADES ATIVAS. O módulo principal: o registro, o gesto de fora, LUTAR, as portas, criar a sua, a entrada e a tela.
Forjar, coletar, viajar e falar moram em ativas_mundo.py, que este chama. O desenho: projeto/etapa_variedade/areas/08_ativas.md.

  python3 ativas.py                         o que ele sabe, o que leva, o que viu
  python3 ativas.py ver NOME
  python3 ativas.py usa NOME [ALVO ...] [vai]
  python3 ativas.py leva A,B,C              (vale quando dormir numa cama)
  python3 ativas.py aprende NOME de=PESSOA [pago=1]
  python3 ativas.py aceita NOME · recusa NOME
  python3 ativas.py faisca MOMENTO VERBO "o gesto"
  python3 ativas.py fecha "Nome" paga=A,B resposta=R [cobra=DEIXA]
  python3 ativas.py solta DEIXA|balde · balde água|óleo · corda
  python3 ativas.py abre [vai]              no ermo: a boca que alguém tapou
"""
import sys, copy, importlib
import ganchos as G
import tabelas as T
import tabelas_habilidades as H
import tabelas_ativas as A

_MODS = {}
NAO_SABE = 'isso não se sabe fazer. Nada mudou.'
SEM_DIA = ()
DEIXA_MAX = 3; CHAO_MAX = 40
_CAIU = []      # as deixas que a última empurrou para fora, para dizer


def _mod(nome):
    """outro módulo da etapa, ou None se ainda não existe"""
    if nome not in _MODS:
        try: _MODS[nome] = importlib.import_module(nome)
        except ModuleNotFoundError as x:
            if x.name != nome: raise
            _MODS[nome] = None
    return _MODS[nome]


def _AM(): return _mod('ativas_mundo')
def _TM(): return _mod('tabelas_ativas_mundo')
def _L(): import luta; return luta
def _HB(): import habilidade; return habilidade
def _E_(): import estado; return estado
def _EV(): import estados_var; return estados_var
def _EF(): import efeitos_var; return efeitos_var
def _RE(): import reacoes; return reacoes
def _A5(): import armas_var; return armas_var
def _dia(E): return E['relogio']['dia']


# ====================================================================== O QUE AS DUAS PARTES USAM
def leva(p):
    """quantas prontas na vaga "o que levo" """
    return min(7, 3 + min(p.get('nivel', 1), 100) // 25)


def minha(p):
    """cópia funda de marca.ativas (nunca o objeto do mundo)"""
    return copy.deepcopy((p.get('marca') or {}).get('ativas') or {})


def limpa(a): return {k: v for k, v in a.items() if not (isinstance(v, (list, dict)) and not v) and v is not None}


def grava_ef(pid, a):
    a = limpa(a); return [['pessoa', pid, 'marca.ativas', 'poe', a or None]]


def grau(E, p, k):
    """o grau dele nesta habilidade, ou None se não a tem; a gente sem registro tem o que o mundo lhe dá (da_gente)"""
    reg = (p.get('habilidades') or {}).get(k)
    if reg is not None: return _HB().grau_de(reg)
    if p.get('jogador') or not E: return None
    pid = p.get('id') or next((i for i, q in E.get('gente', {}).items() if q is p), None)
    return da_gente(E, pid).get(k) if pid else None


def fora(k): return bool((H.HABILIDADES.get(k) or {}).get('fora'))


def pronta(p, k):
    """sabida e à mão: a de golpe sempre; a de fora, se está entre as prontas"""
    return not fora(k) or k in (((p.get('marca') or {}).get('ativas') or {}).get('pronta') or [])


def num(k, campo, g): return H.num(k, campo, g)


def tem_deixa(E, a, t, onde=None, alvo=None):
    """a deixa `t` na cabeça (a vencida não conta; `ate` em blocos)"""
    ag = _E_().agora(E)
    return next((d for d in a.get('deixa') or [] if d['t'] == t and d['ate'] >= ag and (onde is None or d.get('onde') == onde) and (alvo is None or d.get('alvo') == alvo)), None)


def poe_deixa(E, a, t, onde, alvo, ate):
    ag = _E_().agora(E)
    L = [d for d in a.get('deixa') or [] if d['ate'] >= ag and (d['t'], d.get('onde'), d.get('alvo')) != (t, onde, alvo)]
    L.append(dict(t=t, onde=onde, alvo=alvo, ate=ate)); a['deixa'] = L[-DEIXA_MAX:]
    _CAIU.extend(d['t'] for d in L[:-DEIXA_MAX])


def gasta_deixa(a, d):
    a['deixa'] = [x for x in a.get('deixa') or [] if x != d]


def _chao(E): return ((E.get('mundo') or {}).get('oculto') or {}).get('ativas/chao') or {}


def no_chao(E, lid, t, alvo=None):
    """(chave, dict) do que está no chão deste lugar, ou None (`ate` do chão é em DIAS; o da deixa na cabeça, em blocos)"""
    hoje = _dia(E)
    for k, d in sorted(_chao(E).items()):
        ps = k.split('@', 2)
        if ps[0] == lid and d.get('t') == t and d.get('ate', 0) >= hoje and (alvo is None or (len(ps) > 2 and ps[2] == str(alvo))): return k, d
    return None


def chao_ef(E, muda, ja=()):
    """regrava o dict inteiro do chão: muda = {chave: dict|None}; ja = o dos efeitos deste mesmo evento, para compor"""
    base = next((x[4] for x in reversed(list(ja)) if x[:3] == ['mundo', 'oculto', 'ativas/chao']), None)
    d = dict(_chao(E) if base is None else base); hoje = _dia(E)
    d = {k: v for k, v in d.items() if v.get('ate', 0) >= hoje}
    for k, v in muda.items():
        if v is None: d.pop(k, None)
        else: d[k] = v
    eu = _E_().eu(E)
    while len(d) > CHAO_MAX: d.pop(min(d, key=lambda k: (d[k].get('de') == eu, d[k].get('ate', 0), k)))      # não cabendo, sai o do mundo antes do que é do jogador
    return [['mundo', 'oculto', 'ativas/chao', 'poe', d]]


def _nome_hab(k): return H.HABILIDADES[k]['nome'] if k in H.HABILIDADES else k


def viu(E, pid, k, o='faz'):
    """a página hab/K: cumulativa. o = 'se_ve' | 'faz' | 'defeito' | 'resposta'; [] se já sabia"""
    p = E['gente'].get(pid)
    if not p or not p.get('jogador') or k not in H.HABILIDADES: return []
    pg = ((p.get('marca') or {}).get('caderno') or {}).get(f'hab/{k}') or {}
    tem = set(pg.get('o') or ())
    quer = {'se_ve'} | {o} if o != 'se_ve' else {'se_ve'}
    if o in ('defeito', 'resposta'): quer.add('faz')
    if quer <= tem: return []
    tem |= quer; h = H.HABILIDADES[k]; info = _info(E, k)
    if 'faz' in tem:
        t = f"{h['nome']}: {info.get('faz_tela') or info.get('faz', '')}"
        if 'defeito' in tem: t += f" Cobra: {info.get('defeito', '?')}."
        if 'resposta' in tem: t += f" Responde-se: {info.get('resposta', '?')}."
    else: t = f"{info.get('se_ve', '?')}: ?"
    return [['pessoa', pid, f'marca.caderno.hab/{k}', 'poe', dict(d=_dia(E), t=t, o=sorted(tem))]]


def sofreu(E, pid, k, a, de=None):
    """alguém fez isto com ele, e ele percebeu: uma vez por dia por habilidade"""
    s = a.setdefault('sofreu', {}); r = s.get(k) or [0, 0, None]
    if r[1] != _dia(E): s[k] = [r[0] + 1, _dia(E), de or r[2]]


def essencia_em_uso(E, p, ess):
    """o nome da peça em uso com a essência OPOSTA à do gesto, ou None"""
    import essencias, tabelas_essencias as TS
    op = TS.OPOSTA.get(ess)
    pid = p.get('id') or next((i for i, q in E['gente'].items() if q is p), None)
    if not op or not pid: return None
    usa_ = _E_().pecas(E, pid)
    for it in [usa_['arma'], usa_['arma2'], usa_['escudo'], usa_['foco'], usa_['pescoco']] + usa_['veste']:
        if it and any(e == op for e, _, _ in essencias.da_peca(it)): return it.get('nome', 'uma peça')
    return None


# ====================================================================== O REGISTRO NO CATÁLOGO
def _portas(porta):
    o = []
    if 'mestre' in porta: o.append('Me')
    if any(x in porta for x in ('feito', 'sofrer', 'quase')): o.append('E')
    if 'heranca' in porta: o.append('Lg')
    if 'livro' in porta: o.append('Lv')
    return tuple(o) or ('Me',)


_CAMPOS = dict(FORJAR='trabalhar', COLETAR='trabalhar', VIAJAR='mover', FALAR='convencer')


def tabela():
    """{chave: (grupo, a linha)} das 40 (as 28 de fora só quando a tabela da parte 2 está aí)"""
    out = {k: ('LUTAR', v) for k, v in A.LUTAR.items()}
    TM = _TM()
    for grupo in _CAMPOS:
        for k, v in (getattr(TM, grupo, None) or {}).items(): out[k] = (grupo, v)
    return out


def _criadas(E):
    return {d['chave']: d for p in ((E or {}).get('gente') or {}).values() if isinstance(p, dict)
            for d in (((p.get('marca') or {}).get('ativas') or {}).get('criadas') or ())}


def _linha(k, grupo, v):
    g = v.get('g'); g = dict(g) if isinstance(g, dict) else dict(g=tuple(g or (0,) * 6))
    if grupo == 'criada':
        campo = A.CAMPO_VERBO[v['momento']]; cam = A.CAM_VERBO[v['momento']]; origens = ('Cr', 'Me'); fora_ = True; ritmo = 'dia'; custo = 'o que se combinou'; teto = 'normal'
    else:
        campo = 'batalhar' if grupo == 'LUTAR' else _CAMPOS[grupo]; cam = v.get('cam') or ('forja' if grupo == 'FORJAR' else 'manha'); origens = _portas(v.get('porta') or {})
        na_luta = grupo == 'LUTAR' or bool(v.get('ordem'))
        fora_ = v.get('fora', not na_luta); ritmo = ('luta' if v.get('vezes') else 'mao') if na_luta else 'dia'; teto = v.get('teto', 'normal')
        custo = f"{v.get('acoes', 1)} ação, {v.get('folego', 0)} de fôlego" if grupo == 'LUTAR' else str(v.get('custa') or f"{v.get('blocos', 1)} bloco")
    return dict(nome=v['nome'], campo=campo, tipo='ativa', ritmo=ritmo, custo=custo, caminho=cam, teto=teto, origens=origens, armas=v.get('armas'), ordem=v.get('ordem'),
                g=g, medido=None, mede='m', cena=v.get('uso') or v.get('cena') or 'uma cena', faz=_tela(k)[0] if grupo != 'criada' else v.get('faz', ''), atv=True, fora=bool(fora_))


_MEUS_NOMES = set()      # os números que esta etapa ensinou ao catálogo a dizer


def registra(E):
    """(o quadro) as ativas entram no catálogo do mundo com a etapa; sem ela, saem; as criadas de outro mundo saem"""
    HB = _HB()
    quer = {}
    if G.vale(E):
        quer = {k: _linha(k, gr, v) for k, (gr, v) in tabela().items()}
        quer.update({k: _linha(k, 'criada', d) for k, d in _criadas(E).items()})
    for k in [k for k, h in H.HABILIDADES.items() if h.get('atv') and k not in quer]:
        H.HABILIDADES.pop(k); HB.NOMES.pop(k, None)
        for n in [n for n, x in H.APELIDOS.items() if x == k]: H.APELIDOS.pop(n)
    for c in _MEUS_NOMES: H.TC.DIZ.pop(c, None)      # o nome dos números volta com as habilidades: o mundo velho não os conhece
    _MEUS_NOMES.clear()
    for k, h in quer.items():
        H.HABILIDADES[k] = h; HB.NOMES[k] = h['nome']; nome = h['nome']
        curto = nome.split(' ', 1)[1] if nome.split(' ', 1)[0].lower() in ('o', 'a', 'os', 'as') else nome
        H.APELIDOS[H._liso(curto)] = k
        if hasattr(getattr(H, 'TC', None), 'DIZ'):
            for c in h['g']:
                if c not in H.TC.DIZ: H.TC.DIZ[c] = A.CAMPO_DIZ.get(c, (c, 'n')); _MEUS_NOMES.add(c)


def _info(E, k):
    """a linha do desenho (faz, defeito, resposta, se_ve, porta...) da habilidade ou da criada"""
    v = tabela().get(k)
    if v:
        t = _tela(k)
        return dict(v[1], faz=t[0], faz_tela=t[0], defeito=t[1], resposta=t[2])
    d = _criadas(E).get(k)
    return dict(d, faz=faz_criada(d), defeito=d.get('erro_diz') or '?', resposta=A.RESPOSTA.get(d.get('resposta'), '?'), se_ve=d.get('gesto', '?')) if d else {}


def _tela(k):
    """(o que faz, o que cobra, o que responde): o texto que o jogador lê, nunca o do desenho"""
    TM = _TM()
    return A.TELA.get(k) or (getattr(TM, 'TELA', None) or {}).get(k) or ('?', '?', '?')


def no_grau(k, g):
    """o número do grau dele, dito em português, ou ''"""
    TM = _TM(); f = A.NUM.get(k) or (getattr(TM, 'NUM', None) or {}).get(k); v = tabela().get(k)
    return f(max(0, min(5, g)), v[1]['g']) if f and v else ''


def _k(E, palavra):
    """a chave pelo nome, apelido ou chave (só as da área)"""
    if not palavra: return None
    k = H.chave(palavra)
    return k if k and (H.HABILIDADES.get(k) or {}).get('atv') else None


# ====================================================================== O GESTO (fora da luta)
def _chance(E, pid, at, contra, mais):
    import corpo
    p = E['gente'][pid]; a = p['atributos'][at]
    return T.chance_teste(contra - mais - T.bonus(a) - corpo.pena(p, _E_().agora(E)), a)


def _gestos():
    out = {}
    am = _AM(); out.update(getattr(am, 'GESTOS', None) or {})
    for k, d in _CRIADAS_AGORA.items(): out[k] = (_conta_criada(k), _faz_criada(k))
    return out


_CRIADAS_AGORA = {}


def gasta_blocos(E, pid, n, esforco, texto, uso='servico'):
    """anda n blocos do jeito que o lugar pede: saída ao ermo (coleta), estrada ou povoado. (ok, linhas)"""
    import ato
    estado = _E_(); p = E['gente'][pid]
    if n <= 0: return True, []
    s = None
    try:
        import caca; s = caca.saida(p)
    except ModuleNotFoundError: caca = None
    if s:
        if s.get('fase') != 'procura' or s.get('restam', 0) < n: return False, [f"A saída ao ermo não tem {n} bloco(s) para isso. Nada mudou."]
        feitos, porque = ato.passa(E, pid, n, 'coletar', esforco=esforco, com=tuple(s.get('com') or ()), uso='coleta', texto=texto)
        s2 = caca.saida(E['gente'][pid])
        if s2: caca._marca(E, pid, dict(s2, restam=max(0, s2.get('restam', 0) - feitos)), texto, tipo='coletar')
    else:
        v = (p.get('marca') or {}).get('viagem')
        if not (isinstance(v, dict) and v.get('fase') == 'anda'):
            if estado.fora(E, pid): return False, ['No ermo sem saída aberta não se faz nada: é lá que se faz, com `caca.py sair`. Nada mudou.']
        feitos, porque = ato.passa(E, pid, n, 'servico', esforco=esforco, texto=texto)
    if feitos < n or E['gente'][pid]['estado'] != 'vivo' or estado.luta_aberta(E):
        return False, [f'{texto}: parou antes ({porque or "algo o interrompeu"}).']
    return True, []


def tela(E, pid, k, c):
    """a conta, o custo e o risco, sem dado"""
    h = H.HABILIDADES[k]; L = [f"{h['nome'][:1].upper() + h['nome'][1:]}" + (f": {c['titulo']}" if c.get('titulo') else '')]
    L += list(c.get('linhas') or ())
    g = [f"{-x[4]} de {_E_().nome_bem(x[2][6:], E['gente'][pid])}" for x in c.get('gasta') or () if x[:2] == ['pessoa', pid] and x[2].startswith('carga.')]
    if g: L.append('  gasta, passe ou não: ' + ', '.join(g))
    ds = {x['t']: 1 for q in ('deixa', 'rumo', 'isca', 'boato') if isinstance(x := c.get(q), dict)}
    if c.get('isca'): ds.pop('boato', None)
    if ds: L.append('  gasta também o que se guardava na cabeça: ' + ', '.join(ds))
    if c.get('atr'):
        ch = _chance(E, pid, c['atr'], c['contra'], c.get('mais', 0))
        parc = ''.join(f" · {n} {v:+d}" for n, v in c.get('parcelas') or () if v)
        L.append(f"  {c['atr']} contra {c['contra']}" + (f" (com {c['mais']:+d})" if c.get('mais') else '') + parc + f": {round(100 * ch)}%")
    ag = _E_().agora(E); v = [d for d in minha(E['gente'][pid]).get('deixa') or [] if d['ate'] >= ag]
    if len(v) >= DEIXA_MAX: L.append(f"  já há {DEIXA_MAX} coisas na cabeça ({', '.join(d['t'] for d in v)}): uma nova empurra a mais antiga")
    b = c.get('blocos', 0)
    L.append(f"  custa {b} bloco(s)" if b else '  não gasta bloco')
    L.append("  para fazer: o mesmo comando com `vai` no fim")
    return '\n'.join(L)


def usa(E, pid, k, ws=(), op=None, vai=False):
    """o gesto de fora: sem `vai` mostra a conta; com `vai`, paga e rola uma vez"""
    import teste, catalogo as CT
    estado = _E_(); op = op or {}
    p = E['gente'][pid]
    if p['estado'] != 'vivo': sys.exit(f"{p['nome']} não age. Nada mudou.")
    estado.sem_luta(E)
    _CRIADAS_AGORA.clear(); _CRIADAS_AGORA.update(_criadas(E))
    reg = (p.get('habilidades') or {}).get(k)
    if reg is None or k not in H.HABILIDADES: sys.exit(NAO_SABE)
    h = H.HABILIDADES[k]; g = _HB().grau_de(reg); a = minha(p)
    if not h['fora']: sys.exit(f"isso se faz na luta, pela ordem (`chamar {h.get('ordem') or ''}`). Nada mudou.")
    if not pronta(p, k): sys.exit(f"{h['nome']} está guardada: troca-se ao dormir numa cama (`ativas.py leva ...`). Nada mudou.")
    info = _info(E, k)
    if (a.get('dia') or {}).get(k) == _dia(E) and not info.get('sem_dia'): sys.exit(f"{h['nome']}: uma vez por dia, e hoje já foi. Nada mudou.")
    cf = _gestos().get(k)
    if not cf: sys.exit('isso ainda não se faz por este comando. Nada mudou.')
    conta, faz = cf
    c = conta(E, pid, g, list(ws), op, a)
    if c.get('nao'): sys.exit(c['nao'][:1].upper() + c['nao'][1:].rstrip('.') + '. Nada mudou.')
    c.setdefault('contra', 0); c.setdefault('mais', 0); c.setdefault('parcelas', [])
    if c.get('atr'):
        x = essencia_em_uso(E, p, info.get('ess'))
        if x: c['contra'] += 4; c['parcelas'] = list(c['parcelas']) + [(f'{x} puxa para o outro lado', -4)]
    if not vai: return tela(E, pid, k, c)
    ok, L = gasta_blocos(E, pid, c.get('blocos', 0), c.get('esforco', 'leve'), c.get('uso_texto') or f"{p['nome']} se ocupa", c.get('uso', 'servico'))
    if not ok: return '\n'.join(L)
    r = None; chance = None; feia = False
    if c.get('atr'):
        chance = _chance(E, pid, c['atr'], c['contra'], c['mais'])
        r = teste.rola(E, h['nome'], c['atr'], c['contra'], mais=c['mais'], quem=pid, oculto=k in ('le_agua', 'diz_errado', 'segue_cava'))
        feia = not r['passou'] and (r['contra'] - r['total'] >= 10 or sum(d[0] == 1 for d in r['dados'][:2]) == 2)
    a = minha(E['gente'][pid]); a['dia'] = {x: d for x, d in (a.get('dia') or {}).items() if _dia(E) - d <= 91}; a['dia'][k] = _dia(E)
    _CAIU.clear(); ef, linhas = faz(E, pid, g, c, r, feia, a)
    if _CAIU: linhas = list(linhas) + [f"Cabem {DEIXA_MAX} coisas guardadas na cabeça: perde-se a mais antiga ({', '.join(_CAIU)})."]
    oculto = bool(r and r.get('oculto'))
    pg = viu(E, pid, k, 'defeito' if feia and not oculto else 'faz') if (not r or r['passou'] or (feia and not oculto) or oculto) else []
    estado.aplica(E, 'habilidade', list(c.get('gasta') or ()) + list(ef) + grava_ef(pid, a) + pg, onde=estado.onde(E, pid), quem=[pid] + [q for q in c.get('quem') or () if q in E['gente']],
                  texto=c.get('texto') or f"{p['nome']}: {h['nome']}")
    if r and E['gente'][pid]['estado'] == 'vivo': CT.usou(E, pid, k, chance, r['passou'] or oculto, c.get('como') or 'fez o gesto', onde=estado.onde(E, pid))
    cab = []
    if oculto: cab = [teste.diz(E, r)]      # sem número: o total ao lado do que se pedia dizia se passou
    elif r: cab = [f"{h['nome'][:1].upper() + h['nome'][1:]}: {r['total']} contra {r['contra']}" + (', passou' if r['passou'] else ', falhou feio' if feia else ', falhou')]
    return '\n'.join(cab + list(linhas))


# ---------- levar, aprender, a porta ----------
def c_leva(E, pid, nomes):
    p = E['gente'][pid]; hb = p.get('habilidades') or {}; ks = []
    for n in [x.strip() for x in ' '.join(nomes).split(',') if x.strip()]:
        k = _k(E, n)
        if not k or k not in hb: sys.exit(NAO_SABE)
        if not fora(k): sys.exit(f"{_nome_hab(k)} é de golpe: vale sempre, não se leva. Nada mudou.")
        if k not in ks: ks.append(k)
    if len(ks) > leva(p): sys.exit(f"cabem {leva(p)} no que se leva, não {len(ks)}. Nada mudou.")
    a = minha(p); a['quer'] = ks
    _E_().aplica(E, 'habilidade', grava_ef(pid, a), onde=_E_().onde(E, pid), quem=[pid], texto=f"{p['nome']} separa o que vai levar")
    return 'Separado: ' + (', '.join(_nome_hab(k) for k in ks) or 'nada') + '. Vale quando dormir numa cama.'


def _vaga_pronta(a, p, k):
    pr = list(a.get('pronta') or [])
    if fora(k) and k not in pr and len(pr) < leva(p): pr.append(k)
    a['pronta'] = pr


def ganha(E, pid, k, origem, texto, ja=()):
    """a habilidade entra na ficha (de fora: pronta se há vaga). Grava um evento. Devolve a linha"""
    estado = _E_(); p = E['gente'][pid]
    a = minha(p); _vaga_pronta(a, p, k); a.pop('oferta', None)
    (a.get('estudos') or {}).pop(k, None)
    estado.aplica(E, 'habilidade', list(ja) + [['pessoa', pid, 'habilidade', 'aprende', dict(chave=k, origem=origem)]] + grava_ef(pid, a) + viu(E, pid, k, 'faz'),
                  onde=estado.onde(E, pid), quem=[pid], texto=f"{p['nome']} aprende {_nome_hab(k)}")
    nova = not fora(k) or k in a['pronta']
    return f"{texto}: {p['nome']} aprende {_nome_hab(k)}" + ('.' if nova else ' (guardada: não há vaga no que se leva).')


def _sem_vaga(p, k):
    import arvore
    return not fora(k) and arvore.habs_ocupam(p) >= arvore.vagas(p)


def _portas_fechadas(E, p, pid, mestre, k):
    """o que fecha a porta por ato (desenho 7). Devolve a frase ou None"""
    a = minha(p)
    n = (p.get('marca') or {}).get('arrancou') or 0      # o motor só conta QUANTAS vezes; o dia, a área anota na virada (`arr_n`, `arr_dia`)
    if k in ('tira_vivo', 'le_agua', 'paga_mato') and n and (n > a.get('arr_n', 0) or _dia(E) - a.get('arr_dia', _dia(E)) < 91):
        return 'com o que se arrancou há pouco, gente do mato não lhe ensina isso'
    par = A.LUTAR.get(k, {}).get('par') or (tabela().get(k, (0, {}))[1]).get('par')
    pares = (par,) if isinstance(par, str) else tuple(par or ())
    if '*quebrou' in ((a.get('dito') or {}).get(mestre) or ()): return 'soube da peça sua que se quebrou para ler, e não ensina mais nada a quem fez isso'
    if any((a.get('ensinou') or {}).get(x) == mestre for x in pares): return 'quem ensina uma coisa não ensina a outra: ou não sabe, ou não diz'
    return None


def _ensino_conta(E, pid, mestre, k):
    """a regra de hoje (habilidade.ensino_conta); o mestre do mundo não tem registro: ela lê um provisório, tirado em seguida"""
    o = E['gente'][mestre]; hb = o.get('habilidades')
    if (hb or {}).get(k) is not None: return _HB().ensino_conta(E, pid, mestre, k)
    o['habilidades'] = dict(hb or {}, **{k: dict(grau=grau(E, o, k), marcas=0, origem='licao')})
    try: return _HB().ensino_conta(E, pid, mestre, k)
    finally:
        if hb is None: o.pop('habilidades')
        else: o['habilidades'] = hb


def c_aprende(E, pid, palavra, mestre, pago=False):
    """de um mestre: de golpe pela regra de hoje (estima ou salário, o preço dito antes); de fora cobra coisa, e não prata (o Mestre confirma com pago=1). Blocos juntos, que param e retomam; o estudo de cada uma fica guardado"""
    import ato
    estado = _E_(); p = estado.presente(E, pid, 'aprender'); k = _k(E, palavra)
    o = E['gente'].get(mestre or '')
    if not k or not o or mestre == pid or o['estado'] != 'vivo' or estado.onde(E, mestre) != estado.onde(E, pid): sys.exit(NAO_SABE)
    if k in (p.get('habilidades') or {}): sys.exit('isso já se tem. Nada mudou.')
    if grau(E, o, k) is None: sys.exit(NAO_SABE)
    x = _portas_fechadas(E, p, pid, mestre, k)
    if x: sys.exit(x[:1].upper() + x[1:] + '. Nada mudou.')
    if _sem_vaga(p, k): sys.exit(f"{p['nome']} já tem as vagas de golpe cheias: a nova pede esquecer uma. Nada mudou.")
    a = minha(p); feito = (a.get('estudos') or {}).get(k, 0)
    preco = 0
    if fora(k):
        blocos = 6
        if not pago: return f"{o['nome']} não cobra prata: cobra uma coisa (um veio, uma peça, uma verdade, três dias de serviço). O Mestre diz qual; paga, o mesmo comando com `pago=1`. São {blocos} blocos juntos."
    else:
        nao, preco, blocos = _ensino_conta(E, pid, mestre, k)
        if nao: sys.exit(nao)
        if preco and not pago: return f"{o['nome']} ensina {_nome_hab(k)} por {preco} de prata por bloco, {max(1, blocos - feito)} bloco(s): {preco * max(1, blocos - feito)} de prata ao todo, paga dois blocos por vez. Para começar, o mesmo comando com `pago=1`."
    falta = max(1, blocos - feito); q = min(falta, 2)
    if preco and p.get('moedas', 0) < preco * q: sys.exit(f"a lição custa {preco} de prata por bloco. Nada mudou.")
    feitos, porque = ato.passa(E, pid, q, 'habilidade', esforco='pesado', com=(mestre,), uso='estudo', texto=f"{p['nome']} treina com {o['nome']}")
    p = E['gente'][pid]; a = minha(p)
    pg = [['pessoa', pid, 'moedas', 'soma', -preco * feitos], ['pessoa', mestre, 'moedas', 'soma', preco * feitos]] if preco and feitos else []
    a.setdefault('ensinou', {})[k] = mestre
    if feito + feitos >= blocos:
        estado.aplica(E, 'habilidade', pg + grava_ef(pid, a), onde=estado.onde(E, pid), quem=[pid, mestre], texto=f"{o['nome']} dá a última lição") if pg or a != minha(p) else None
        return ganha(E, pid, k, f'mestre:{mestre}', f"depois de {blocos} blocos com {o['nome']}")
    a.setdefault('estudos', {})[k] = feito + feitos
    estado.aplica(E, 'habilidade', pg + grava_ef(pid, a), onde=estado.onde(E, pid), quem=[pid, mestre], texto=f"{p['nome']} estuda com {o['nome']}")
    return f"Treino: {feito + feitos} de {blocos} blocos com {o['nome']}." + (f' Parou: {porque}.' if porque else ' O mesmo comando retoma.')


def c_sozinho(E, pid, palavra):
    """a que ele sofreu duas vezes: 6 blocos sozinho"""
    estado = _E_(); p = estado.presente(E, pid, 'treinar'); k = _k(E, palavra); a = minha(p)
    r = (a.get('sofreu') or {}).get(k) if k else None
    if not r or r[0] < 2 or k in (p.get('habilidades') or {}): sys.exit(NAO_SABE)
    if _sem_vaga(p, k): sys.exit('as vagas de golpe estão cheias. Nada mudou.')
    import ato
    feito = (a.get('estudos') or {}).get(k, 0)
    feitos, porque = ato.passa(E, pid, min(2, max(1, 6 - feito)), 'habilidade', esforco='pesado', uso='estudo', texto=f"{p['nome']} repete o que lhe fizeram")
    if feito + feitos >= 6: return ganha(E, pid, k, 'estalo', 'de tanto repetir o que lhe fizeram')
    a = minha(E['gente'][pid]); a.setdefault('estudos', {})[k] = feito + feitos
    estado.aplica(E, 'habilidade', grava_ef(pid, a), onde=estado.onde(E, pid), quem=[pid], texto=f"{p['nome']} treina sozinho")
    return f'Treino: {feito + feitos} de 6 blocos.' + (f' Parou: {porque}.' if porque else '')


def oferta_ef(E, pid, k, a):
    """a porta se abriu: pergunta UMA vez; o 'não' adormece 91 dias"""
    p = E['gente'][pid]
    if k in (p.get('habilidades') or {}) or a.get('oferta') or k not in H.HABILIDADES: return False
    if (a.get('nao') or {}).get(k, -999) > _dia(E) - 91: return False
    a['oferta'] = dict(k=k, dia=_dia(E)); return True


def c_aceita(E, pid, palavra, sim):
    estado = _E_(); p = estado.presente(E, pid, 'responder'); a = minha(p); of = a.get('oferta')
    k = _k(E, palavra) if palavra else (of or {}).get('k')
    if not of or of['k'] != k: sys.exit('não há nada esperando essa resposta. Nada mudou.')
    if sim:
        if _sem_vaga(p, k): sys.exit('as vagas de golpe estão cheias: a nova pede esquecer uma. Nada mudou.')
        return ganha(E, pid, k, a['oferta'].get('origem', 'estalo'), 'ficou')
    a.pop('oferta'); a.setdefault('nao', {})[k] = _dia(E)
    estado.aplica(E, 'habilidade', grava_ef(pid, a), onde=estado.onde(E, pid), quem=[pid], texto=f"{p['nome']} deixa passar")
    return 'Deixou passar. Não se oferece de novo tão cedo.'


# ====================================================================== AS PORTAS DO MUNDO
_PAPEL = dict(bardo='FALAR', escriba='FALAR', druida='COLETAR')
_CAMS = ('forja', 'coleta', 'caça', 'comércio', 'manha', 'cura')


_DONOS = [None, {}]


def _pares(k):
    x = tabela().get(k, (0, {}))[1].get('par'); return {x} if isinstance(x, str) else set(x or ())


def _por_oficio(E):
    """{pid: [chaves]} das que o ofício ensina e nenhum vivo da lista fixa tem. Pura; guardada até alguém morrer ou nascer"""
    import tabelas_segredo as SEG
    seg = getattr(SEG, 'ATIVAS', {}); fixas = seg.get('fixas') or {}; g = E.get('gente') or {}
    vivos = [q for q, p in g.items() if p.get('estado') == 'vivo' and not p.get('jogador')]
    ch = (id(g), len(vivos), sum(len(q) for q in vivos))
    if _DONOS[0] != ch:
        out = {}; tem = {k for q, L in fixas.items() if q in vivos for k, _ in L}; nq = set(seg.get('nao_quebram') or ())
        for k, papeis in sorted((seg.get('mestres') or {}).items()):
            if k in tem: continue
            pares = _pares(k)
            cand = []; todos = [q for q in vivos if g[q].get('papel') in papeis and not (q in nq and k in seg.get('de_quebrar', ()))]
            livres = [q for q in todos if not pares & (set(out.get(q, ())) | {x for x, _ in fixas.get(q) or ()})]      # quem ensina uma metade não ensina a outra
            for papel in papeis:      # o primeiro papel que tiver gente viva; nele, os da lista fixa só entram quando não há outro
                do = [q for q in livres if g[q].get('papel') == papel]; cand = [q for q in do if q not in fixas] or do
                if cand: break
            cand = cand or todos
            if cand: out.setdefault(min(sorted(cand), key=lambda q: (len(out.get(q, ())), _E_().sorte_fixa(E, f'ativas|mestre|{k}|{q}').random())), []).append(k)
        _DONOS[0], _DONOS[1] = ch, out
    return _DONOS[1]


def da_gente(E, pid):
    """{chave: grau} do que esta pessoa do mundo sabe sem registro. Pura: a mesma pessoa, a mesma resposta; nada gravado"""
    if not E or not G.vale(E): return {}
    p = (E.get('gente') or {}).get(pid)
    if not p or p.get('jogador') or p.get('estado') == 'morto': return {}
    import talento, tabelas_segredo as SEG
    E_ = _E_(); tb = tabela(); out = {}
    fixas = getattr(SEG, 'ATIVAS', {}).get('fixas') or {}
    meus = fixas.get(pid)
    if meus is None:
        usados = set()
        for cam in _CAMS:
            mao = talento.mao_no(p, cam)
            if mao < 4: continue
            r = E_.sorte_fixa(E, f'ativas|gente|{pid}|{cam}')
            ks = sorted(k for k, (gr, v) in tb.items() if v.get('cam') == cam and gr != 'LUTAR')
            r.shuffle(ks); quantas = 2 if mao >= 6 else 1
            for k in ks:
                par = tb[k][1].get('par'); par = (par,) if isinstance(par, str) else tuple(par or ())
                if quantas and k not in out and not usados & ({k} | set(par)): out[k] = max(0, min(4, mao // 2 - 1)); usados |= {k}; quantas -= 1
        if not out and p.get('papel') in _PAPEL:
            ks = sorted(k for k, (gr, v) in tb.items() if gr == _PAPEL[p['papel']])
            if ks: out[E_.sorte_fixa(E, f'ativas|papel|{pid}').choice(ks)] = 1
    else: out = {k: gr for k, gr in meus if k in tb}
    of = _por_oficio(E).get(pid, ())
    for k in of:
        if meus is None:
            for x in _pares(k) - set(of): out.pop(x, None)
        out.setdefault(k, 2)
    return out


def quem_ensina(E, k):
    return [q for q, p in E['gente'].items() if not p.get('jogador') and p.get('estado') == 'vivo' and (k in (p.get('habilidades') or {}) or k in da_gente(E, q))]


def heranca_de(E, morto, herdeiro):
    """quem conviveu com o morto recebe a oferta de UMA dele: a de grau mais alto"""
    if morto not in E['gente'] or herdeiro not in E['gente']: return []
    p = E['gente'][morto]
    tem = {k: _HB().grau_de(r) for k, r in (p.get('habilidades') or {}).items() if (H.HABILIDADES.get(k) or {}).get('atv')} or da_gente(E, morto)
    h = E['gente'][herdeiro]
    conviveu = any((m or {}).get('de') == morto or (m or {}).get('quem') == morto for m in h.get('memoria') or ()) or any((m or {}).get('de') == herdeiro for m in p.get('memoria') or ())
    tem = {k: g for k, g in tem.items() if 'Lg' in H.HABILIDADES.get(k, {}).get('origens', ()) and k not in (h.get('habilidades') or {})}
    if not tem or not conviveu: return []      # o ponto corre ANTES de o motor marcar o herdeiro como `jogador`
    k = max(sorted(tem), key=lambda x: tem[x]); a = minha(h)
    if not oferta_ef(E, herdeiro, k, a): return []
    a['oferta']['origem'] = f'legado:{morto}'
    return grava_ef(herdeiro, a)


# ====================================================================== CRIAR A SUA
MEDIDA = (1, 1, 2, 2, 3, 3)


def limite_criadas(p): return min(4, 1 + max(0, p.get('nivel', 1)) // 25)


def faz_criada(d):
    v = A.VERBO.get(d.get('verbo'))
    return f"{d.get('gesto', '')}: {v[1]} (mais: {v[2]}; {v[3]})" if v else '?'


def paga_soma(paga): return sum(A.PAGA.get(x, 0) for x in paga)


def custo_medida(paga, m):
    """os primeiros da lista até chegar ao preço da medida usada"""
    s = 0; out = []
    for x in paga:
        if s >= A.PRECO[m]: break
        out.append(x); s += A.PAGA[x]
    return out


def criada_nao(E, p, d):
    """por que esta combinação não se fecha, ou None. Pura"""
    v = d.get('verbo'); m = d.get('momento'); paga = d.get('paga') or []
    if v not in A.VERBO or m not in A.VERBO[v][0].split(): return 'esse jeito não cabe nesse momento'
    if not paga or len(paga) > 5 or any(x not in A.PAGA for x in paga): return f"paga= é uma lista de até 5 entre {', '.join(A.PAGA)}"
    if paga_soma(paga) < A.PRECO[3]: return f'o preço é pouco: as partes têm de somar {A.PRECO[3]} ou mais'
    if v == 'apressa' and 'bloco' in paga: return 'quem apressa não paga com tempo'
    if d.get('resposta') not in A.RESPOSTA: return f"resposta= é uma de: {', '.join(A.RESPOSTA)}"
    if 'deixa' in paga and d.get('cobra') not in A.DEIXAS_CRIAR: return f"quem paga com deixa diz qual: cobra= ({', '.join(A.DEIXAS_CRIAR)})"
    return None


def c_faisca(E, pid, ws):
    estado = _E_(); p = estado.presente(E, pid, 'tentar um jeito novo'); a = minha(p)
    if len(ws) < 3 or ws[0] not in A.CAMPO_VERBO or ws[1] not in A.VERBO or ws[0] not in A.VERBO[ws[1]][0].split():
        jeitos = '; '.join(f"{m}: {', '.join(v for v, x in A.VERBO.items() if m in x[0].split())}" for m in A.CAMPO_VERBO)
        sys.exit(f'uso: faisca MOMENTO VERBO "o gesto" ({jeitos}). Nada mudou.')
    m, v = ws[0], ws[1]; gesto = ' '.join(ws[2:]).strip().strip('"')
    if len(a.get('criadas') or ()) >= limite_criadas(p): sys.exit('já não cabem mais jeitos na cabeça. Nada mudou.')
    fa = a.get('faisca')
    if fa and _dia(E) - fa.get('desde', _dia(E)) <= 60 and (fa['m'], fa['v']) != (m, v): sys.exit(f"há um jeito pela metade ({fa['m']} {fa['v']}): um de cada vez; parado, se esquece no Dia {fa.get('desde', _dia(E)) + 61}. Nada mudou.")
    if not fa or (fa['m'], fa['v']) != (m, v) or _dia(E) - fa.get('desde', 0) > 60: fa = dict(m=m, v=v, gesto=gesto, feitas=[], erro=None, desde=_dia(E))
    fa['armada'] = True; a['faisca'] = fa
    estado.aplica(E, 'habilidade', grava_ef(pid, a), onde=estado.onde(E, pid), quem=[pid], texto=f"{p['nome']} vai tentar de um jeito que ninguém faz")
    return f"Armado: o próximo teste de {m} é do jeito novo, mais difícil (contra +3). Feitas: {len(fa['feitas'])} de 3, em 3 dias e 2 lugares. Parado 60 dias, o jeito se esquece."


def faisca_de(p, momento):
    fa = (((p or {}).get('marca') or {}).get('ativas') or {}).get('faisca')
    return fa if fa and fa.get('armada') and fa.get('m') == momento else None


def faisca_ef(E, pid, momento, passou, falta=4):
    """o resultado do teste armado: soma a faísca, ou a primeira falha escreve o defeito. Devolve efeitos (e desarma)"""
    p = E['gente'].get(pid)
    if not faisca_de(p, momento): return []
    a = minha(p); fa = a['faisca']; fa['armada'] = False; fa['desde'] = _dia(E)
    if passou:
        lid = _E_().onde(E, pid)
        if not any(d == _dia(E) for d, _ in fa['feitas']): fa['feitas'] = (fa['feitas'] + [[_dia(E), lid]])[-5:]
    elif fa.get('erro') is None: fa['erro'] = 4 if falta <= 4 else 9 if falta <= 9 else 99
    return grava_ef(pid, a)


def pode_fechar(fa):
    f = (fa or {}).get('feitas') or []
    return len(f) >= 3 and len({l for _, l in f}) >= (1 if fa.get('m') == 'forjar' else 2)


def c_fecha(E, pid, nome, paga, resposta, cobra=None):
    estado = _E_(); p = estado.presente(E, pid, 'dar nome ao jeito'); a = minha(p); fa = a.get('faisca')
    if not pode_fechar(fa): sys.exit('ainda não há o que fechar: três vezes, em três dias, em dois lugares (na bancada, três obras). Nada mudou.')
    nome = (nome or '').strip().strip('"')
    if len(nome) < 3 or len(nome) > 40 or any(c in nome for c in '.:@/'): sys.exit('o nome tem de 3 a 40 letras, sem ponto, dois-pontos, arroba ou barra. Nada mudou.')
    if H.chave(nome) or any(H._liso(d['nome']) == H._liso(nome) for d in _criadas(E).values()): sys.exit('esse nome já é de outra coisa. Nada mudou.')
    d = dict(verbo=fa['v'], momento=fa['m'], gesto=fa['gesto'], paga=list(paga), resposta=resposta, cobra=cobra)
    nao = criada_nao(E, p, d)
    if nao: sys.exit(nao[:1].upper() + nao[1:] + '. Nada mudou.')
    import ato
    feito = fa.get('ensaio', 0)
    if estado.fora(E, pid): sys.exit('o ensaio se faz no povoado. Nada mudou.')
    feitos, porque = ato.passa(E, pid, min(4, 10 - feito), 'servico', esforco='leve', uso='estudo', texto=f"{p['nome']} ensaia o jeito novo")
    p = E['gente'][pid]; a = minha(p)
    if feito + feitos < 10:
        a['faisca']['ensaio'] = feito + feitos
        estado.aplica(E, 'habilidade', grava_ef(pid, a), onde=estado.onde(E, pid), quem=[pid], texto=f"{p['nome']} repete o gesto")
        return f'Ensaio: {feito + feitos} de 10 blocos. O mesmo comando continua.' + (f' Parou: {porque}.' if porque else '')
    n = 1 + len(a.get('criadas') or ()); ch = f'jeito_{pid}_{n}'
    d.update(chave=ch, nome=nome, erro=fa.get('erro'), erro_diz=A.ERRO[fa['m']][fa['erro']] if fa.get('erro') else None)
    a.setdefault('criadas', []).append(d); a.pop('faisca', None)
    estado.aplica(E, 'habilidade', grava_ef(pid, a), onde=estado.onde(E, pid), quem=[pid], texto=f"{p['nome']} dá nome ao jeito: {nome}")
    registra(E)
    return ganha(E, pid, ch, 'criada', 'o jeito tem dono') + (f" O que cobra: {d['erro_diz']}." if d['erro_diz'] else ' Ninguém sabe ainda o que ela cobra: ?')


def _conta_criada(k):
    def conta(E, pid, g, ws, op, a):
        d = _criadas(E)[k]; p = E['gente'][pid]; m = MEDIDA[g]; mom = d['momento']
        if m == 3 and (a.get('tres') or -99) > _dia(E) - 7: m = 2
        custo = custo_medida(d['paga'], m); gasta = []; linhas = [f"  {faz_criada(d)}"]; blocos = custo.count('bloco'); nao = None
        if custo.count('materia'):
            q = 3 * custo.count('materia')
            if (p.get('carga') or {}).get('comida', 0) < q: nao = f'faltam {q} de comida na carga'
            else: gasta.append(['pessoa', pid, 'carga.comida', 'soma', -q]); linhas.append(f'  gasta {q} de comida')
        if 'deixa' in custo and not tem_deixa(E, a, d.get('cobra')): nao = nao or f"pede a deixa {d.get('cobra')}, que falta"
        if 'ferida' in custo: linhas.append('  deixa uma ferida leve nos braços')
        if 'nome' in custo: linhas.append('  o seu nome sai na boca do povo')
        if 'peca' in custo:
            it = _E_().pecas(E, pid)['arma']
            if not it or it.get('dur', [0])[0] < 2: nao = nao or 'pede uma arma inteira na mão para gastar'
            else: gasta.append(['item', it['id'], 'dur', 'soma', -custo.count('peca')]); linhas.append(f"  gasta {it['nome']}")
        if d['resposta'] == 'clima':
            import ceu
            if ceu.nome(E, _E_().onde(E, pid)) in ('chuva', 'vento', 'neblina'): nao = 'com este tempo não sai'
        alvo = next((x for x in ws if x in E['gente']), None)
        if d['resposta'] == 'rancor' and alvo:
            import gente
            if gente.opiniao(E, alvo, pid)[0] <= -2: nao = f"{E['gente'][alvo]['nome']} lhe quer mal demais para cair nisso"
        v = d['verbo']; extra = {}
        if v == 'apressa':
            import oficio
            minimo = (4, 3, 2)[m - 1]
            oid = next((i for i, o in oficio.obras_de(E, pid).items() if o.get('pede', 0) >= minimo and o.get('pede', 0) - o.get('blocos', 0) >= 2), None)
            if not oid: nao = nao or f'pede uma obra aberta de {minimo} blocos ou mais, com 2 ainda por fazer'
            else: extra['obra'] = oid
        if v == 'mostra':
            bem = next((b for b in (p.get('carga') or {}) if b.split(':')[0] in ws), None) or next((w for w in ws if w), None)
            mat = None
            try:
                import tabelas_materiais as TMat
                mat = bem.split(':')[0] if bem and bem.split(':')[0] in TMat.MATERIAL and any(b.split(':')[0] == bem.split(':')[0] for b in (p.get('carga') or {})) else None
            except ModuleNotFoundError: pass
            import caderno
            if not mat or TMat.MATERIAL[mat]['cat'] > m or caderno.sabe(p, f'mat/{mat}'): nao = nao or 'aponte uma matéria que está na carga, ainda sem página, e que o jeito alcance'
            else: extra['mat'] = mat
        atr = A.ATR[mom]; import talento
        mais = talento.mao_no(p, A.CAM_VERBO[mom])
        contra = {1: 27, 2: 31, 3: 37}[m]
        costume = ((_vista(E).get(k) or {}).get('costume') or ())
        lug = E['lugares'].get(_E_().onde(E, pid)) or {}
        parc = []
        if lug.get('reino') in costume: contra += 4; parc.append(('aqui já conhecem o jeito', -4))
        elif (_vista(E).get(k) or {}).get('n', 0) < 5: contra -= 2; parc.append(('ninguém o conhece', 2))
        return dict(nao=nao, atr=atr, contra=contra, mais=mais, blocos=blocos, gasta=gasta, linhas=linhas, parcelas=parc, medida=m, custo=custo, **extra)
    return conta


def _faz_criada(k):
    def faz(E, pid, g, c, r, feia, a):
        d = _criadas(E)[k]; v = d['verbo']; m = c['medida']; ef = []; L = []; p = E['gente'][pid]
        if m == 3: a['tres'] = _dia(E)
        if 'deixa' in c['custo']:
            x = tem_deixa(E, a, d.get('cobra'))
            if x: gasta_deixa(a, x)
        if 'ferida' in c['custo']: ef.append(['ferida', pid, 'abre', 'braços', False])
        if 'nome' in c['custo']:
            import noticias
            ef += noticias.nova(E, _E_().onde(E, pid), f"{p['nome']} anda fazendo coisas de um jeito esquisito", peso=1, tags=('jeito',), quem=pid)
        if r['passou']:
            if v == 'mostra':
                import caderno
                ef += caderno.aprende(E, pid, f"mat/{c['mat']}", f"{c['mat']}: olhada de perto, do jeito novo"); L.append(f"Uma página nova no caderno: {c['mat']}.")
            elif v == 'apressa':
                ef.append(['obra', c['obra'], 'pede', 'soma', -1]); L.append('A obra vai sair com um bloco a menos.')
            else:
                a['arma'] = dict(verbo=v, medida=m, ate=_E_().agora(E) + (1 if v == 'antecede' or m == 1 else 4 * m))
                L.append('Pronto: vale para o próximo encontro na estrada.')
            vs = _vista(E); x = dict(vs.get(k) or {})
            if any(q != pid and w.get('estado') == 'vivo' and _E_().onde(E, q) == _E_().onde(E, pid) for q, w in E['gente'].items()):
                x['n'] = x.get('n', 0) + 1; vs = dict(vs); vs[k] = x; ef.append(['mundo', 'oculto', 'ativas/vista', 'poe', vs])
        else:
            L.append('Não saiu.')
            x = next((y for y in a.get('criadas') or () if y['chave'] == k), None)
            erro = d.get('erro')
            if erro is None:      # a primeira falha escreve o que ela cobra
                falta = r['contra'] - r['total']; erro = 4 if falta <= 4 else 9 if falta <= 9 else 99
                if x is not None: x['erro'] = erro; x['erro_diz'] = A.ERRO[d['momento']][erro]
            ef.append(['pessoa', pid, 'cansaco', 'soma', {4: 1, 9: 2, 99: 3}[erro]]); L.append('Deixou o corpo pesado.')
        return ef, L
    return faz


def _vista(E): return ((E.get('mundo') or {}).get('oculto') or {}).get('ativas/vista') or {}


def p_viagem_encontro_criada(enc, E, pid, v):
    """os verbos `desvia` e `antecede` armados"""
    p = E['gente'].get(pid); ar = (((p or {}).get('marca') or {}).get('ativas') or {}).get('arma')
    if not enc or not ar or ar.get('ate', 0) < _E_().agora(E): return enc
    a = minha(p)
    if ar['verbo'] == 'desvia':
        q = 3 if ar['medida'] < 3 else 0
        if q and (p.get('carga') or {}).get('comida', 0) < q: return enc
        a.pop('arma')
        ef = ([['pessoa', pid, 'carga.comida', 'soma', -q]] if q else []) + grava_ef(pid, a)
        _E_().aplica(E, 'habilidade', ef, onde=_E_().onde(E, pid), quem=[pid], texto=f"{p['nome']} passa ao largo" + (f', deixando {q} de comida' if q else ''))
        return False
    if ar['verbo'] == 'antecede' and isinstance(enc, dict) and enc.get('viu') in ('eles', 'nós', 'os dois'):
        a.pop('arma'); _E_().aplica(E, 'habilidade', grava_ef(pid, a), onde=_E_().onde(E, pid), quem=[pid], texto=f"{p['nome']} levanta os olhos antes da hora")
        novo = {'eles': 'os dois', 'os dois': 'nós', 'nós': 'nós'}[enc['viu']]
        return dict(enc, viu=novo if ar['medida'] < 3 or enc['viu'] == 'eles' else 'nós')
    return enc


# ====================================================================== LUTAR
def a0(f): return f.get('atv') or {}
def atv(f): return f.setdefault('atv', {})
def s0(S): return S.get('atv') or {}
def atvS(S): return S.setdefault('atv', {})


def tem_golpe(f, k):
    """o grau dele nesta, na luta, ou None (quem não a tem por registro a tem por `atv_tem`)"""
    r = (f.get('hab') or {}).get(k)
    if r is None: r = (f.get('atv_tem') or {}).get(k)
    return None if r is None else _HB().grau_de(r)


def _n(k, campo, g): return A.LUTAR[k]['g'][campo][max(0, min(5, g))]
def _usos(f, k): return (a0(f).get('usos') or {}).get(k, 0)
def _sobra(f, k): v = A.LUTAR[k].get('vezes'); return v is None or _usos(f, k) < v


def _paga(S, f, k):
    u = atv(f).setdefault('usos', {}); u[k] = u.get(k, 0) + 1
    f['fol'] -= A.LUTAR[k]['folego']
    if (f.get('hab') or {}).get(k) is not None: _HB()._usa(f, k)
    atvS(S).setdefault('visto', {})[k] = 1


def _pe(f): return f['estado'] == 'pe'
def _colado(a, b): return _L().dist(a, b) <= 1
def _quem(S, n): return _L().por_nome(S, n) if n else None
def _chefe(e): return _L()._chefe(e)
def _G(a, e): return _A5().G_(a, e)
def _aliados(S, f): return [o for o in _L().de_pe(S, f['lado']) if o is not f]
def _calado(S, f): return _EV().esta(S, f, 'calado')
def do_livro(S, k):
    """o id do Livro da peça que a luta conhece pela chave dela (`p1`...); a peça sem Livro fica com a própria chave"""
    return ((S.get('itens') or {}).get(k) or {}).get('id') or k if isinstance(k, str) else None
def _arma_nome(S, f): return _L().arma_de(S, f).get('item')


def _impacto(S, f):
    w = _L().arma_de(S, f); return _HB()._familia(S, w) in A.IMPACTO


def _corta_ponta(S, f):
    w = _L().arma_de(S, f); fam = _HB()._familia(S, w)
    return isinstance(w.get('item'), str) and w['item'] in S['itens'] and not w.get('distancia') and fam not in A.IMPACTO and fam not in ('punho', None) and w.get('golpe') != 'impacto' and 'mãos' not in w.get('nome', '')


def _quente(S, e): return S['r'] - a0(e).get('quente', -9) <= 2


# ---------- a conta ----------
def _conta(S, lado): return (s0(S).get('conta') or {}).get(lado)
def _tres(S, lado): return (s0(S).get('tres') or {}).get(lado)


def _pode_abrir(S, f): return len(_L().de_pe(S, f['lado'])) >= 3 and not _conta(S, f['lado']) and _sobra(f, 'conta_tres') and not _calado(S, f)


def _guardam(S, c):
    """quem, do outro lado, se guarda: sorteado uma vez, no DOIS"""
    L = _L(); out = []
    for e in L.de_pe(S, L.outro(c['lado'])):
        if e.get('controla') or (e['lado'] == 'A') or e.get('bicho') or e.get('fera_nova') or e.get('acesa') == 'sanha' or L.tem(e, 'sem vida'): continue
        if any(x in (e.get('indole') or {}) or e.get('indole') == x for x in ('couro_velho', 'cao', 'conta_certa')) if isinstance(e.get('indole'), (dict, str)) else False: out.append(e['nome'])
        elif L.D.d(10) <= 6: out.append(e['nome'])
    return out


def _conta_faz(S, f, g):
    L = _L(); c = _conta(S, f['lado'])
    if c is None:
        if not _pode_abrir(S, f): return False
        _paga(S, f, 'conta_tres')
        c = atvS(S).setdefault('conta', {})[f['lado']] = dict(de=f['nome'], lado=f['lado'], n=1, r=S['r'], g=g, dois=None, guarda=[])
        if f.get('controla'):       # enquanto conta, luta como quem ataca; depois volta a ordem que tinha (prender quem conta na casa custava a luta contra quem não se guarda)
            c['era'] = S['ordens'].get(f['nome']); S['ordens'][f['nome']] = dict(acao='atacar', alvo=None, modo='normal', atv=1)
        L.diz(S, f"  {f['nome']} bate o pé: um"); L._conta(S, 'atv_um'); return True
    if c['de'] != f['nome'] or c['r'] >= S['r']: return False
    c['n'] += 1; c['r'] = S['r']
    if c['n'] == 2:
        c['guarda'] = _guardam(S, c); L.diz(S, f"  {f['nome']} bate o pé: dois"); L._conta(S, 'atv_dois')
        if c['lado'] != 'A':
            x = next((o for o in L.de_pe(S, 'A') if o.get('controla')), None)
            if x: L._para(S, x, f"{f['nome']} bate o pé: dois")
        else:      # a conta dos seus só para a luta para quem sabe sair no dois: é a única hora de o fazer
            x = next((o for o in L.de_pe(S, 'A') if o.get('controla') and tem_golpe(o, 'bate_dois') is not None and _sobra(o, 'bate_dois')), None)
            if x: L._para(S, x, f"{f['nome']} bate o pé: dois", so_controlado=True)
    else:
        L.diz(S, f"  {f['nome']} bate o pé: TRÊS"); L._conta(S, 'atv_tres')
        atvS(S).setdefault('tres', {})[c['lado']] = dict(lado=c['lado'], de=f['nome'], t=f['turnos_n'], g=c['g'], meia=len(_aliados(S, f)) < 2, gastou=[], guarda=c['guarda'])
        atvS(S)['conta'].pop(c['lado']); _devolve_ordem(S, c)
    return True


def _perde_conta(S, c, porque):
    L = _L(); L.diz(S, f"  a conta de {c['de']} se perde ({porque})"); L._conta(S, 'atv_perdeu')
    (atvS(S).get('conta') or {}).pop(c['lado'], None); _devolve_ordem(S, c)
    x = _quem(S, c['dois']['de']) if c.get('dois') else None
    if x:       # quem ia bater no dois não bateu: a vez e o fôlego voltam
        atv(x)['usos']['bate_dois'] = max(0, _usos(x, 'bate_dois') - 1); x['fol'] = min(x['folmax'], x['fol'] + A.LUTAR['bate_dois']['folego'])


def _devolve_ordem(S, c):
    o = S['ordens'].get(c['de'])
    if not (isinstance(o, dict) and o.get('atv')): return
    if c.get('era'): S['ordens'][c['de']] = c['era']
    else: S['ordens'].pop(c['de'])


def _contas(S): return list((s0(S).get('conta') or {}).values())


def _vale_tres(S, a):
    """o bônus do três deste atacante, ou None"""
    t = _tres(S, a['lado'])
    if not t or f"{a['nome']}|{S['r']}" in t['gastou']: return None      # um golpe de cada um por rodada, enquanto o três dura
    d = _quem(S, t['de'])
    if d is None or _L().dist(a, d) > 5: return None
    return t


def _meio(v, meia): return max(1, v // 2) if meia else v


def _bate_dois(S, c):
    """o DOIS dito: a conta acaba, e quem estava combinado bate antes de qualquer outro agir"""
    L = _L(); d = c['dois']; atvS(S)['conta'].pop(c['lado'], None); _devolve_ordem(S, c)
    autor = _quem(S, d['de']); alvo = _quem(S, d['alvo'])
    if not autor or not _pe(autor): return
    com = [x for x in (_quem(S, n) for n in d['com']) if x and _pe(x)]
    g = d['g']; L.diz(S, f"  no dois, {autor['nome']} corta a conta" + (f": {' e '.join(x['nome'] for x in com)} {'saem' if len(com) > 1 else 'sai'} na frente" if com else ', e não há avisado que saia na frente')); L._conta(S, 'atv_bate_dois')
    era = alvo['aberto'] if alvo else 0
    if alvo and _pe(alvo): alvo['aberto'] = S['r']
    for x in com:      # quem corta a conta abre o alvo e não bate: o golpe de graça dele, mesmo com metade do dano, passava do que o desenho dá
        if not _pe(x) or S['fim']: continue
        w = L.arma_de(S, x); ab = [t_[0] for t_ in L.alvos(S, x, w)]
        e = alvo if alvo in ab else (ab[0] if ab else None)
        if e is None: continue
        atv(x)['no_dois'] = g; x['var_deve'] = x.get('var_deve', 0) + 1      # sai na frente: a ação é uma das dele, adiantada
        try: _A5().bate(S, x, e, w, livre='o dois', paga=True)
        finally: atv(x).pop('no_dois', None)
    if com and alvo: alvo['aberto'] = max(era, alvo['aberto'] if alvo['aberto'] > S['r'] else 0)      # abriu a guarda para os que saíram na frente; sem avisado nenhum, é que fica aberto a rodada toda


# ---------- as ordens ----------
def _ordem_var(S, f, k, alvo, extra, diz):
    antes = S['ordens'].get(f['nome'])      # a ordem que valia antes volta depois desta
    if antes and antes.get('acao') == 'var': antes = antes.get('antes')
    S['ordens'][f['nome']] = dict(acao='var', ac=['atv', k, alvo, extra], diz=diz, antes=antes)


def _sem(t):
    import magia; return magia._sem_acento(t.lower())


_PAL = dict(conta='conta_tres', dois='bate_dois', canta='canta_golpe', disse='eu_disse', corda='corda_dois', recolhe='recolhe_corda', balde='balde_tempera', choque='choque_tempera',
            crava='deixa_ferro', arranca='arranca_ferro', mal='toma_mal', cobranca='cobra_junto', rebite='sei_onde')
_QUAIS = ('bate', 'anda', 'guarda', 'lanca')
_MALES = ('fogo', 'sangue', 'veneno', 'encharcado', 'gelado', 'lento', 'preso', 'cego', 'calado', 'marcado', 'pesado', 'confuso', 'faminto', 'enraizado')


def _alvo(S, f, nome, lado):
    """o lutador de pé daquele lado com este nome (sem artigo), ou sai dizendo só os que se veem"""
    L = _L(); vivos = L.de_pe(S, lado)
    e = next((x for x in vivos if _sem(x['nome']) == _sem(nome or '')), None) or next((x for x in vivos if nome and _sem(x['nome']).startswith(_sem(nome))), None)
    if e is None: sys.exit(f"não há esse de pé ali. De pé: {', '.join(x['nome'] for x in vivos) or 'ninguém'}. Nada mudou.")
    return e


def _falta(S, f, k, e):
    """por que não sai AGORA (frase curta), ou None"""
    if k == 'sei_onde':
        if not _sobra_rebite(f): return 'outra luta'
        return 'fôlego' if f['fol'] < 2 else None
    if not _sobra(f, k): return 'outra luta'
    if f['fol'] < A.LUTAR[k]['folego']: return 'fôlego'
    if k == 'conta_tres': return None if _conta(S, f['lado']) and _conta(S, f['lado'])['de'] == f['nome'] else None if _pode_abrir(S, f) else 'três de pé do seu lado, e nenhuma conta aberta'
    if k == 'bate_dois': return None if any(c['n'] == 2 for c in _contas(S)) else 'uma conta no dois'
    if k == 'choque_tempera':
        if not _impacto(S, f): return 'arma de pancada'
        if e is not None and not _estala(e): return 'metal, casca ou carapaça no alvo (couro e pano não estalam)'
        if e is not None and not _quente(S, e): return 'o alvo estar quente'
        if e is not None and not _EV().esta(S, e, 'encharcado') and not (f.get('atv_balde') == 'água' and tem_golpe(f, 'balde_tempera') is not None and _sobra(f, 'balde_tempera')): return 'o alvo estar encharcado'
    if k == 'balde_tempera' and not f.get('atv_balde'): return 'um balde cheio'
    if k == 'deixa_ferro' and not _corta_ponta(S, f): return 'uma arma de corte ou ponta'
    if k == 'deixa_ferro' and e is not None and e.get('ferro'): return 'um corpo sem ferro: ali já há um, e o segundo não fica'
    if k == 'arranca_ferro' and e is not None and not _ferro_de(e): return 'um ferro no corpo dele'
    if k == 'corda_dois' and f.get('atv_corda') == 0: return 'uma corda na carga'
    if k == 'recolhe_corda' and not _par_corda(S, f): return 'uma corda presa em você'
    return None


def _ferro_de(e):
    fe = e.get('ferro')
    if fe and fe.get('area') == 'ativas': return dict(de=fe['de'], iid=fe['iid'])
    s = a0(e).get('seta')
    return dict(de=s, iid=None, meia=True) if s else None


def p_luta_ordem(S, f, txt):
    L = _L(); t = _sem(txt).split()
    while t and t[-1] in ('quebra', 'defensiva', 'agressiva', 'firme', 'sempre'): t.pop()
    if t == ['livrar'] and (f.get('ferro') or {}).get('area') == 'ativas':
        _ordem_var(S, f, 'livrar', None, None, 'livrar'); return ''
    if len(t) < 2 or t[0] != 'chamar': return None
    pal = t[1]; resto = t[2:]; nome = None
    if 'em' in resto: i = resto.index('em'); nome = ' '.join(resto[i + 1:]); resto = resto[:i]
    if pal == 'corta':
        if not s0(S).get('corda'): sys.exit('não há corda nenhuma esticada. Nada mudou.')
        _ordem_var(S, f, 'corta', nome, None, 'chamar corta'); return ''
    if pal == 'avisa':
        if tem_golpe(f, 'bate_dois') is None: return None
        if S['r'] > 1: sys.exit('o aviso é na primeira rodada. Nada mudou.')
        e = _alvo(S, f, nome, f['lado']); v = atvS(S).setdefault('avisados', {}).setdefault(f['nome'], [])
        if e is f: sys.exit('avisar a si mesmo não serve. Nada mudou.')
        if e['nome'] not in v: atvS(S)['avisados'][f['nome']] = (v + [e['nome']])[-2:]
        return f"{e['nome']} está avisado: no dois, vai junto"
    k = _PAL.get(pal)
    if not k: return None
    g = tem_golpe(f, k)
    if g is None: return None
    inim = L.outro(f['lado']); e = None; extra = None
    if k == 'canta_golpe':
        extra = resto[0] if resto else None
        if extra not in _QUAIS: sys.exit('canta bate, anda, guarda ou lança (chamar canta bate em NOME). Nada mudou.')
        e = _alvo(S, f, nome, inim)
    elif k == 'toma_mal':
        extra = resto[0] if resto else None
        if extra not in _MALES: sys.exit('diga o mal: chamar mal fogo|sangue|veneno|... em NOME. Nada mudou.')
        e = _alvo(S, f, nome, f['lado'])
        if e is f: sys.exit('o mal que se toma é o de um aliado, não o seu. Nada mudou.')
    elif k == 'corda_dois': e = _alvo(S, f, nome, f['lado'])
    elif k == 'arranca_ferro':
        lado = f['lado'] if nome and any(_sem(x['nome']) == _sem(nome) for x in L.de_pe(S, f['lado'])) else inim
        e = _alvo(S, f, nome, lado)
    elif k in ('choque_tempera', 'deixa_ferro', 'cobra_junto', 'sei_onde', 'balde_tempera', 'bate_dois'):
        lado = f['lado'] if k == 'balde_tempera' and nome and any(_sem(x['nome']) == _sem(nome) for x in L.de_pe(S, f['lado'])) else inim
        e = _alvo(S, f, nome, lado)
    x = _falta(S, f, k, e)
    if x: sys.exit(f"{A.LUTAR[k]['nome'] if k in A.LUTAR else 'isso'}: falta {x}. Nada mudou." if k != 'sei_onde' else f'falta {x}. Nada mudou.')
    if k == 'sei_onde':
        if not _sobra_rebite(f): sys.exit('já foi nesta luta. Nada mudou.')
        if not _peca_lida(S, f, e): sys.exit('não há no alvo peça de mão que você conheça. Nada mudou.')
    if k == 'bate_dois':
        c = next((c for c in _contas(S) if c['n'] == 2 and c['lado'] != f['lado']), None) or next(c for c in _contas(S) if c['n'] == 2)
        _paga(S, f, k); c['dois'] = dict(de=f['nome'], alvo=e['nome'], g=g, com=list((s0(S).get('avisados') or {}).get(f['nome'], [])))
        return 'no dois: a conta acaba ali'
    if k == 'corda_dois':      # amarra-se sem gastar a ação: quem a ata já perde o passo solto
        if not _colado(f, e): sys.exit(f"{e['nome']} não está ao seu lado. Nada mudou.")
        if _par_corda(S, f) or _par_corda(S, e): sys.exit('um deles já está preso numa corda. Nada mudou.')
        _corda(S, f, e, g, None); return 'amarrados'
    if k == 'recolhe_corda':      # puxa na hora em que a luta parou, sem gastar a ação
        o = _par_corda(S, f)[0]
        if _colado(f, o): sys.exit(f"{o['nome']} já está ao seu lado. Nada mudou.")
        n = _usos(f, k); _recolhe(S, f, None, g, None)
        if _usos(f, k) == n: sys.exit(f"{o['nome']} não há quem arraste. Nada mudou.")
        return 'recolhida'
    if k == 'eu_disse':
        atv(f)['disse'] = g; return 'fica de olho no que cantou'
    _ordem_var(S, f, k, e['nome'] if e else None, extra, ' '.join(['chamar', pal] + ([extra] if extra else []) + (['em', e['nome']] if e else [])))
    return ''


def _sobra_rebite(f): return _usos(f, 'sei_onde') < 1


def _paga_rebite(S, f):
    u = atv(f).setdefault('usos', {}); u['sei_onde'] = u.get('sei_onde', 0) + 1; f['fol'] -= 2
    if (f.get('hab') or {}).get('sei_onde') is not None: _HB()._usa(f, 'sei_onde')


def _peca_lida(S, f, e):
    """(parte, iid, tipo) de uma peça dele feita por uma mão que você abriu, ainda inteira de martelada"""
    maos = set(f.get('atv_maos') or ())
    cands = [(p, pc.get('item'), 'armadura') for p, pc in (e.get('partes') or {}).items()]
    if e.get('escudo'): cands.append((None, e['escudo'].get('item'), 'escudo'))
    cands.append((None, e['arma'].get('item'), 'arma'))
    for parte, iid, tipo in cands:
        it = S['itens'].get(iid) if isinstance(iid, str) else None
        if it and it.get('feito_por') in maos and iid not in (S.get('martelada') or {}) and iid not in (s0(S).get('onde') or {}) and it.get('dur', [1])[0] > 0: return parte, iid, tipo
    return None


# ---------- a ação ----------
def _volta(S, f, txt): return _A5()._volta_acao(S, f, txt)


def p_luta_acao(S, f, ac):
    if not ac or ac[0] != 'atv': return False
    k = ac[1]; alvo = _quem(S, ac[2]) if len(ac) > 2 else None; extra = ac[3] if len(ac) > 3 else None
    if k == 'livrar': _livrar(S, f); return True
    if k == 'corta': _corta(S, f, alvo); return True
    g = tem_golpe(f, k)
    if g is None: return _volta(S, f, f"{f['nome']} não faz isso")
    if k == 'conta_tres':
        if _conta_faz(S, f, g): return True
        return _volta(S, f, f"{f['nome']} não conta agora")
    if k not in ('sei_onde',):
        x = _falta(S, f, k, alvo)
        if x: return _volta(S, f, f"{f['nome']} não pode agora (falta {x})")
    if alvo is None and k not in ('recolhe_corda',): return _volta(S, f, f"{f['nome']} não acha o alvo")
    if alvo is not None and not _pe(alvo): return _volta(S, f, f"{alvo['nome']} já caiu")
    fn = dict(canta_golpe=_canta, corda_dois=_corda, recolhe_corda=_recolhe, balde_tempera=_balde, choque_tempera=_choque, deixa_ferro=_crava, arranca_ferro=_arranca,
              toma_mal=_toma, cobra_junto=_cobra, sei_onde=_rebite)[k]
    return fn(S, f, alvo, g, extra)


def _alcanca(S, f, e):
    return any(t_[0] is e for t_ in _L().alvos(S, f, _L().arma_de(S, f)))


def _canta(S, f, e, g, qual):
    L = _L()
    iguais = [o for o in L.de_pe(S, e['lado']) if (o.get('bicho') and o.get('bicho') == e.get('bicho')) or (e.get('molde') and o.get('molde') == e.get('molde'))]
    if len(iguais) >= 5: return _volta(S, f, 'contra tantos iguais não há o que ler')
    _paga(S, f, 'canta_golpe')
    atv(e)['cantado'] = dict(por=f['nome'], qual=qual, t=e['turnos_n'] + 1, fez=[], g=g, item=_arma_nome(S, e))
    L.diz(S, f"  {f['nome']} canta o golpe de {e['nome']}: {dict(bate='vai bater', anda='vai andar', guarda='vai guardar', lanca='vai lançar')[qual]}"); L._conta(S, 'atv_canta'); return True


def _julga(S, e, acertou):
    c = atv(e).pop('cantado', None)
    if not c: return
    L = _L(); f = _quem(S, c['por'])
    if not f: return
    if acertou and not (_EV().esta(S, e, 'confuso') or e.get('acesa') == 'sanha'):
        r = atv(f).setdefault('leu', {}); n = 1 if c['qual'] == 'bate' else 2
        tem_ = (r.get(e['nome']) or [0])[0]
        r[e['nome']] = [min(max(n, _n('canta_golpe', 'guarda', c['g'])), tem_ + n), c['item'], c['qual']]
        L.diz(S, f"    {f['nome']} leu {e['nome']}"); L._conta(S, 'atv_leu')
    else:
        atv(e)['mal_lido'] = f['nome']; L.diz(S, f"    {e['nome']} percebe que {f['nome']} olhava o lado errado"); L._conta(S, 'atv_errou_leitura')


def _aconteceu(S, e, tipo):
    c = a0(e).get('cantado')
    if not c or e['turnos_n'] != c['t'] or (s0(S).get('vez') != e['nome']): return
    if c['qual'] == tipo: _julga(S, e, True)
    else: c['fez'].append(tipo)


def _fecha_cantos(S):
    for e in list(S['L']):
        c = a0(e).get('cantado')
        if c and e['turnos_n'] >= c['t'] and s0(S).get('vez') != e['nome']: _julga(S, e, c['qual'] == 'guarda' and not c['fez'])
        elif c and not _pe(e): atv(e).pop('cantado')


def _leitura(S, f, e):
    r = (a0(f).get('leu') or {}).get(e['nome'])
    return r if r and r[0] > 0 and r[1] == _arma_nome(S, e) else None


def _diz_vale(S, f, e, qual):
    """f armou o Eu Disse e e está fazendo o que f cantou. Pura"""
    g = a0(f).get('disse'); r = _leitura(S, f, e) if g is not None else None
    return g if r and r[2] == qual and f.get('reac', 0) > 0 and f.get('fol', 0) >= A.LUTAR['eu_disse']['folego'] and _pe(f) else None


def _gasta_disse(S, f, e):
    r = atv(f)['leu'][e['nome']]; r[0] -= 1; f['reac'] -= 1
    if (f.get('hab') or {}).get('eu_disse') is not None: _HB()._usa(f, 'eu_disse')
    f['fol'] -= A.LUTAR['eu_disse']['folego']; _L().diz(S, f"    {f['nome']}: eu disse"); _L()._conta(S, 'atv_disse')


# ---------- a corda ----------
def _cordas(S): return s0(S).get('corda') or []
def _par_corda(S, f):
    for a, b, g in _cordas(S):
        if f['nome'] in (a, b):
            o = _quem(S, b if a == f['nome'] else a)
            if o and o['estado'] in ('pe', 'caido'): return o, g
    return None


def _corda(S, f, e, g, extra):
    if not _colado(f, e): return _volta(S, f, f"{e['nome']} não está colado")
    if _par_corda(S, f) or _par_corda(S, e): return _volta(S, f, 'um deles já está preso numa corda')
    _paga(S, f, 'corda_dois'); atvS(S).setdefault('corda', []).append([f['nome'], e['nome'], _n('corda_dois', 'casas', g)])
    _L().diz(S, f"  {f['nome']} amarra uma corda a {e['nome']}: os dois andam no mesmo passo"); return True


def _solta_corda(S, nome, porque, cortada=False):
    for x in [c for c in _cordas(S) if nome in c[:2]]:
        atvS(S)['corda'].remove(x); _L().diz(S, f"  a corda entre {x[0]} e {x[1]} {porque}")
        if cortada: atvS(S).setdefault('cortada', []).append(x[0])


def _corta(S, f, alvo):
    L = _L()
    for a, b, g in list(_cordas(S)):
        x, y = _quem(S, a), _quem(S, b)
        if not x or not y: continue
        lo, hi = sorted((x['x'], y['x']))
        if not lo - 1 <= f['x'] <= hi + 1: continue
        if L.D.d(20) + f['atributos'].get('Agilidade', 50) // 10 >= 12: _solta_corda(S, a, 'é cortada', True)
        else: L.diz(S, f"  {f['nome']} passa a lâmina na corda e não a corta")
        return True
    return _volta(S, f, 'a corda não está ao alcance')


def _recolhe(S, f, alvo, g, extra):
    L = _L(); par = _par_corda(S, f)
    if not par: return _volta(S, f, 'não há corda presa em você')
    o, _ = par; de = o['x']
    if _colado(f, o): return _volta(S, f, f"{o['nome']} já está ao seu lado")
    if L.tem(o, 'ancorado') or _EV().esta(S, o, 'ancorado') or _EV().esta(S, o, 'enraizado'): return _volta(S, f, f"{o['nome']} não há quem arraste")
    _paga(S, f, 'recolhe_corda'); lado = 1 if o['x'] > f['x'] else -1
    pesado = any(pc.get('material') == 'placa' for pc in f.get('partes', {}).values()) and f['atributos'].get('Força', 0) < 24
    o['x'] = f['x'] + lado * (1 if not pesado else max(1, abs(de - f['x']) // 2))
    L.diz(S, f"  {f['nome']} recolhe a corda: {o['nome']} volta")
    dano = _n('recolhe_corda', 'dano', g)
    lo, hi = sorted((de, o['x']))
    for x in [y for y in L.de_pe(S) if y is not f and y is not o and lo <= y['x'] <= hi and y['lado'] != f['lado']]:
        if L.D.d(20) + T.bonus_luta(x['atributos'].get('Agilidade', 50)) >= L.D.d(20) + T.bonus_luta(f['atributos'].get('Força', 50)): continue
        x['chao'] = True; _EF().solta(S, f, x, int(_G(f, x) * dano / 100), f"a corda varre {x['nome']}")
    L._pisou(S, o, de, '')
    return True


# ---------- a têmpera ----------
def _balde(S, f, e, g, extra):
    L = _L()
    if L.dist(f, e) > 2: return _volta(S, f, f"{e['nome']} está longe para o balde")
    if f['atv_balde'] == 'água' and L.tem(e, 'imaterial'): return _volta(S, f, f"a água passaria por {e['nome']} sem molhar")
    q = f['atv_balde']; _paga(S, f, 'balde_tempera'); f['atv_balde'] = None; atvS(S).setdefault('balde', []).append(f['nome'])
    if q == 'óleo':
        atv(e)['oleo'] = 1; L.diz(S, f"  {f['nome']} joga óleo em {e['nome']}"); return True
    if _EV()._fogo(e): atv(e)['quente'] = S['r']
    _RE().tira(S, e, 'fogo'); L.diz(S, f"  {f['nome']} joga o balde em {e['nome']}")
    if _RE().poe(S, e, 'encharcado', _n('balde_tempera', 'rodadas', g), f['nome']) and _quente(S, e):      # a hora do Choque passa depressa (o próximo fogo seca a água): a luta para e pergunta
        m = next((x for x in [f] + L.de_pe(S, f['lado']) if x.get('controla') and _sobra(x, 'choque_tempera')), None)
        if m: L._para(S, m, f"{e['nome']} está quente e molhado", so_controlado=True)
    return True


def _devolve(S, f, k):
    """o golpe que não entrou não gasta a vez da luta (o fôlego e a ação, sim); a ordem dada continua valendo na ação seguinte"""
    gp = atv(f).pop('golpe', None) or {}
    if gp.get('entrou'): return
    atv(f)['usos'][k] -= 1; pal = next(p for p, x in _PAL.items() if x == k); e = _quem(S, gp.get('em'))
    if f.get('controla') and _pe(f) and e and _pe(e) and (S['ordens'].get(f['nome']) or {}).get('acao') != 'var' and f['fol'] >= (A.LUTAR.get(k) or {'folego': 2})['folego']: _ordem_var(S, f, k, e['nome'], None, f"chamar {pal} em {e['nome']}")


def _estala(e, parte=None):
    """a parte (ou, sem parte, alguma dele) é de metal, casca ou carapaça"""
    ps = e.get('partes') or {}
    if not any((x or {}).get('material') for x in ps.values()): return bool(e.get('bicho') or e.get('fera_nova'))
    return any((x or {}).get('material') in ('malha', 'placa') for k, x in ps.items() if parte is None or k == parte)


def _choque(S, f, e, g, extra):
    L = _L()
    if not _alcanca(S, f, e): return _volta(S, f, f"{e['nome']} está fora do alcance")
    if not _EV().esta(S, e, 'encharcado'):      # tem as duas metades e o balde cheio: molha e bate na mesma ação
        ok = _balde(S, f, e, tem_golpe(f, 'balde_tempera') or 0, None)
        if not ok or not _EV().esta(S, e, 'encharcado'): return ok
    _paga(S, f, 'choque_tempera'); f['var_mais'] = A.LUTAR['choque_tempera']['acoes'] - 1
    agua = (e.get('rx') or {}).get('encharcado'); _EV()._sai(S, e, 'encharcado', diz=False)      # sai antes do golpe, para nenhuma reação a gastar primeiro
    atv(f)['golpe'] = dict(k='choque', em=e['nome'], g=g)
    _A5().bate(S, f, e, L.arma_de(S, f), livre='o choque', paga=False); _devolve(S, f, 'choque_tempera')
    if agua and not atv(f)['usos']['choque_tempera'] and _pe(e): e.setdefault('rx', {})['encharcado'] = agua      # errou: a água continua lá
    return True


def _crava(S, f, e, g, extra):
    L = _L()
    if not _alcanca(S, f, e): return _volta(S, f, f"{e['nome']} está fora do alcance")
    _paga(S, f, 'deixa_ferro'); atv(f)['golpe'] = dict(k='crava', em=e['nome'], g=g)
    _A5().bate(S, f, e, L.arma_de(S, f), livre='o ferro', paga=False); gp = atv(f).pop('golpe', None)
    if (e.get('ferro') or {}).get('de') != f['nome'] and not f.get('atv_fora'):      # o ferro não ficou: a vez da luta não se gasta (o fôlego, sim)
        atv(f)['golpe'] = {k: v for k, v in (gp or {}).items() if k != 'entrou'}; _devolve(S, f, 'deixa_ferro')
    elif f.get('controla') and not f.get('arma2') and _pe(e) and _colado(f, e) and tem_golpe(f, 'arranca_ferro') is not None and f['fol'] >= A.LUTAR['arranca_ferro']['folego'] and (S['ordens'].get(f['nome']) or {}).get('acao') != 'var':
        _ordem_var(S, f, 'arranca_ferro', e['nome'], None, f"chamar arranca em {e['nome']}")      # sem outra arma, o resto do turno seria de mão vazia: arranca na ação seguinte
    return True


def _arranca(S, f, e, g, extra):
    L = _L(); fe = _ferro_de(e)
    if not fe: return _volta(S, f, f"não há ferro em {e['nome']}")
    if not _colado(f, e): return _volta(S, f, f"{e['nome']} não está colado")
    _paga(S, f, 'arranca_ferro')
    dono = _quem(S, fe['de']) or f; aliado = e['lado'] == f['lado']
    L.diz(S, f"  {f['nome']} arranca o ferro de {e['nome']}")
    _tira_ferro(S, e, fe, f)
    if not aliado:
        d = int(_G(dono, e) * _n('arranca_ferro', 'dano', g) / 100)
        _EF().solta(S, f, e, d // 2 if fe.get('meia') else d, 'o ferro sai rasgando')
    if _pe(e): L._filete(S, e, max(1, int(_G(dono, e) / 5)), 2, f['nome'])
    return True


def _tira_ferro(S, e, fe, quem):
    """o ferro sai do corpo e fica com quem o tirou"""
    if not fe.get('iid'): atv(e).pop('seta', None); return
    e.pop('ferro', None); _RE().tira(S, e, 'lento'); _RE().tira(S, e, 'pesado')
    dono = _quem(S, fe['de'])
    if quem is dono: dono['sem_arma'] = False; dono.pop('atv_fora', None); atvS(S).get('fica', {}).pop(fe['iid'], None)
    else: atvS(S).setdefault('fica', {})[fe['iid']] = quem['nome']


def _livrar(S, f):
    L = _L(); fe = _ferro_de(f)
    if not fe or not fe.get('iid'): return _volta(S, f, f"{f['nome']} não tem ferro no corpo")
    dono = _quem(S, fe['de'])
    L.diz(S, f"  {f['nome']} puxa o ferro do próprio corpo")
    _tira_ferro(S, f, fe, f)
    _EF().solta(S, dono or f, f, int(_G(dono or f, f) * .15), 'o ferro sai rasgando')


def _toma(S, f, e, g, estado):
    L = _L()
    if not _colado(f, e): return _volta(S, f, f"{e['nome']} não está colado")
    leva_ = _move_mal(S, e, f, estado)
    if not leva_: return _volta(S, f, f"{e['nome']} não tem esse mal, ou o mal não passa")
    _paga(S, f, 'toma_mal'); atv(f)['mal'] = [estado, g]
    L.diz(S, f"  {f['nome']} põe a mão na ferida de {e['nome']}: o mal muda de corpo"); return True


def _move_mal(S, de, para, mal):
    """tira o mal de um e põe no outro, com o prazo que falta. False se não há ou não pega"""
    EV = _EV(); RE = _RE()
    if mal == 'fogo':
        fs = [x for x in de.get('filetes') or () if x[2] == 'fogo']
        if not fs: return False
        for x in fs: de['filetes'].remove(x); para.setdefault('filetes', []).append(x)
        if de.pop('queimando', None): para['queimando'] = True
        return True
    if mal == 'sangue':
        if not de.get('sangra'): return False
        para['sangra'] = EV._junta(para.get('sangra'), de['sangra']); de['sangra'] = None; return True
    if mal == 'veneno':
        if not de.get('veneno'): return False
        para['veneno'] = EV._junta(para.get('veneno'), de['veneno']); para['veneno_cat'] = max(para.get('veneno_cat', 0), de.get('veneno_cat', 0)); de['veneno'] = None; return True
    q = (de.get('rx') or {}).get(mal)
    if not q: return False
    falta = q[0] - de.get('turnos_n', 0)
    if falta <= 0: return False
    RE.tira(S, de, mal)
    if not RE.poe(S, para, mal, falta, de['nome']): RE.poe(S, de, mal, falta, para['nome']); return False
    return True


def _tem_mal(S, e):
    return [m for m in _MALES if (m == 'fogo' and _EV()._fogo(e)) or (m == 'sangue' and e.get('sangra')) or (m == 'veneno' and e.get('veneno')) or (m not in ('fogo', 'sangue', 'veneno') and (e.get('rx') or {}).get(m) and _EV().esta(S, e, m))]


def _estados_de(S, e):
    out = _tem_mal(S, e)
    if (e.get('ferro') or {}).get('area') == 'ativas': out = [x for x in out if x not in ('lento', 'pesado')]
    return out


def _cobra(S, f, e, g, extra):
    L = _L()
    if not _alcanca(S, f, e): return _volta(S, f, f"{e['nome']} está fora do alcance")
    _paga(S, f, 'cobra_junto'); f['var_mais'] = A.LUTAR['cobra_junto']['acoes'] - 1
    atv(f)['golpe'] = dict(k='cobra', em=e['nome'], g=g, tinha=_estados_de(S, e), G=int(_G(f, e)))
    _A5().bate(S, f, e, L.arma_de(S, f), livre='a cobrança', paga=False); _devolve(S, f, 'cobra_junto'); return True


def _rebite(S, f, e, g, extra):
    L = _L(); x = _peca_lida(S, f, e)
    if not x or not _sobra_rebite(f): return _volta(S, f, 'não há no alvo peça que você conheça')
    if not _alcanca(S, f, e): return _volta(S, f, f"{e['nome']} está fora do alcance")
    parte, iid, tipo = x; _paga_rebite(S, f)
    atv(f)['golpe'] = dict(k='rebite', em=e['nome'], g=g, iid=iid, parte=parte, tipo=tipo)
    L.diz(S, f"  {f['nome']} não bate na peça: bate num rebite")
    _A5().bate(S, f, e, L.arma_de(S, f), livre='o rebite', paga=False); _devolve(S, f, 'sei_onde'); return True


def _racha_peca(S, e, parte, iid, rodadas):
    """racha a PEÇA: todas as partes que ela veste, e não só a que o golpe tocou"""
    ps = [k for k, x in (e.get('partes') or {}).items() if isinstance(iid, str) and (x or {}).get('item') == iid]
    for k in ps or [parte]: _EV().racha(S, e, k, rodadas)


def _martela(S, f, e, gp):
    """o rebite acertou"""
    iid = gp['iid']; it = S['itens'].get(iid)
    if gp['tipo'] == 'armadura': S.setdefault('martelada', {})[iid] = ['onde', 2, -1]; _racha_peca(S, e, gp['parte'], iid, 2)
    else:
        atvS(S).setdefault('onde', {})[iid] = S['r']
        if gp['tipo'] == 'escudo' and e.get('escudo'): e['escudo']['bonus'] = e['escudo'].get('bonus', 0) // 2
        if gp['tipo'] == 'arma':
            escada = {'1d12': '1d10', '1d10': '1d8', '1d8': '1d6', '1d6': '1d4', '2d6': '1d10'}
            e['arma']['dado'] = escada.get(e['arma'].get('dado'), e['arma'].get('dado'))
    if it and it.get('dur'): it['dur'][0] = max(0, it['dur'][0] - max(1, it['dur'][1] // 4))
    _L().diz(S, f"    a peça de {e['nome']} cede")


# ---------- os pontos da conta ----------
def p_luta_fixo(S, f, qual, w, alvo):
    if not S.get('atv') and not f.get('atv'): return 0
    v = 0; x = a0(f)
    if qual == 'acerto':
        t = _vale_tres(S, f)
        if t: v += _meio(_n('conta_tres', 'acerto', t['g']), t['meia'])
        if x.get('no_dois') is not None: v += _n('bate_dois', 'acerto', x['no_dois'])
        gp = x.get('golpe') or {}
        if gp.get('k') == 'rebite': v += _n_so('sei_onde', 'acerto', gp['g'])
        if alvo is not None and x.get('mal_lido') == alvo['nome']: v += 3
    if qual in ('acerto', 'defesa') and _guarda_se(S, f): v += 2 if qual == 'defesa' else -2
    if qual == 'defesa' and alvo is not None and a0(alvo).get('disse') is not None and (_leitura(S, alvo, f) or [0, 0, ''])[2] == 'guarda': v -= 2
    return v


def _n_so(k, campo, g):
    return (tabela().get(k, (0, {}))[1].get('g') or {}).get(campo, (0,) * 6)[max(0, min(5, g))] if k in tabela() else (0, 1, 2, 2, 3, 4)[g]


def _guarda_se(S, f):
    for lado in ('A', 'B'):
        if lado == f['lado']: continue
        c = _conta(S, lado); t = _tres(S, lado)
        if c and c['n'] >= 2 and f['nome'] in c['guarda']: return True
        if t and f['nome'] in t.get('guarda', ()): return True
    return False


def p_luta_pilha(S, a, e, w):
    if not S.get('atv') and not a.get('atv'): return 0
    v = 0; x = a0(a)
    t = _vale_tres(S, a)
    if t: v += _meio(_n('conta_tres', 'dano', t['g']), t['meia']) / 100
    if x.get('no_dois') is not None: v += _n('bate_dois', 'dano', x['no_dois']) / 100
    gp = x.get('golpe') or {}
    if gp.get('k') == 'crava': v += _n('deixa_ferro', 'dano', gp['g']) / 100
    return v


def p_luta_dado(j, S, a, e, w, df, bon):
    if S.get('atv') and (_vale_tres(S, a) or a0(a).get('no_dois') is not None): e['reac'] = 0
    return j


def p_luta_dano(dano, S, a, e, w):
    if not S.get('atv') and not a.get('atv') and not e.get('atv'): return dano
    if (a0(a).get('golpe') or {}).get('k') == 'rebite': dano = dano * .5
    g = _diz_vale(S, e, a, 'lanca' if w.get('distancia') else 'bate') if a0(e).get('disse') is not None else None
    if g is not None: dano = dano * (100 - _n('eu_disse', 'corta', g)) / 100
    return dano


def p_luta_feitico(dano, S, a, e, k, el):
    if not a or not e.get('atv') or a0(e).get('disse') is None: return dano
    g = _diz_vale(S, e, a, 'lanca')
    return dano * (100 - _n('eu_disse', 'corta', g)) / 100 if g is not None else dano


def _espera_fogo(S, x, e):
    """quem é comandado tem o que fazer com o fogo que pegou neste inimigo: o choque (com o balde cheio de água) ou a têmpera da peça crua que traz"""
    if x['lado'] == e['lado'] or not _pe(x) or not x.get('controla'): return False
    if x.get('atv_crua') and x.get('atv_bebe_g') is not None and not a0(x).get('bebeu'): return True
    return x.get('atv_balde') == 'água' and tem_golpe(x, 'choque_tempera') is not None and _sobra(x, 'choque_tempera') and _impacto(S, x) and _estala(e)


def _fogo_marca(S, e):
    if not _quente(S, e):      # a janela é curta: a luta para e pergunta, ou ela passava sem ele ver
        m = next((x for x in S['L'] if _espera_fogo(S, x, e)), None)
        if m: _L()._para(S, m, f"{e['nome']} está quente", so_controlado=True)
    atv(e)['quente'] = S['r']
    if a0(e).get('oleo'):
        atv(e).pop('oleo')
        for x in e.get('filetes') or ():
            if x[2] == 'fogo': x[1] += 1


def p_luta_feiticou(S, a, e, dano, k, el):
    if not S.get('atv') and not (S.get('atv') is None and _alguem(S)): return
    if el == 'fogo': _fogo_marca(S, e)
    if el == 'raio':
        par = _par_corda(S, e)
        if par and not atvS(S).get('raio_c') and _pe(par[0]):
            atvS(S)['raio_c'] = 1
            try: _EF().solta(S, a, par[0], max(1, int(dano) // 2), 'o raio corre pela corda')
            finally: atvS(S).pop('raio_c', None)
    if el == 'fogo':
        if _par_corda(S, e): _solta_corda(S, e['nome'], 'queima e rebenta', True)


def _alguem(S):
    return any(f.get('atv_tem') or any(k in (f.get('hab') or {}) for k in A.LUTAR) or (f.get('hab') or {}).get('sei_onde') is not None for f in S['L'])


def p_luta_golpeou(S, a, e, w, dano, parte):
    if not S.get('atv') and not a.get('atv') and not e.get('atv'): return
    L = _L(); gv = S.get('gv') or {}; x = a0(a); gp = x.get('golpe') or {}; livre = gv.get('livre') or ''
    t = _vale_tres(S, a)
    if t: t['gastou'].append(f"{a['nome']}|{S['r']}")
    if a0(a).get('mal_lido') == e['nome']: atv(a).pop('mal_lido')
    if not livre: _aconteceu(S, a, 'lanca' if w.get('distancia') else 'bate')
    g = _diz_vale(S, e, a, 'lanca' if w.get('distancia') else 'bate') if a0(e).get('disse') is not None else None
    if g is not None:
        _gasta_disse(S, e, a)
        if _pe(a): _EF().solta(S, e, a, int(_G(e, a) * _n('eu_disse', 'volta', g) / 100), 'eu disse')
    if S.get('atv') is not None and _EV()._fogo(e): _fogo_marca(S, e)
    if w.get('distancia') and dano >= .1 * e['pvmax']: atv(e)['seta'] = a['nome']
    k = gp.get('k')
    if gp: gp['entrou'] = 1
    if k == 'choque' and not _estala(e, parte):
        gp.pop('entrou'); L.diz(S, f"    ali {e['nome']} não tem o que estale: couro e pano não racham")
    elif k == 'choque':
        iid = (e['partes'].get(parte) or {}).get('item') if parte in e.get('partes', {}) else None
        _racha_peca(S, e, parte, iid, 3); it = S['itens'].get(iid) if isinstance(iid, str) else None
        if it and it.get('dur'): it['dur'][0] = max(0, it['dur'][0] - max(1, it['dur'][1] * _n('choque_tempera', 'dur', gp['g']) // 100))
        L.diz(S, f"    a peça estala em {e['nome']}: o ferro quente esfriou de uma vez")
        if _pe(e): _EF().solta(S, a, e, int(_n('choque_tempera', 'dano', gp['g']) * _G(a, e) / 100), 'a peça que estala')      # por soltura, em G: na pilha dos golpes o teto de +100% comia o que a tela promete
    elif k == 'crava' and dano > 0 and _pe(e) and not e.get('ferro') and _corta_ponta(S, a):
        e['ferro'] = dict(de=a['nome'], iid=w['item'], area='ativas', t=e['turnos_n']); a['sem_arma'] = True; a['atv_fora'] = True
        L.diz(S, f"    a arma de {a['nome']} fica em {e['nome']}")
        L._para(S, a, f"a arma de {a['nome']} ficou em {e['nome']}", so_controlado=True)      # a hora de arrancar, ou de sacar a segunda: sem a parada, ele seguia de mão vazia sem ser perguntado
        _RE().poe(S, e, 'lento', 2, a['nome']); _RE().poe(S, e, 'pesado', _n('deixa_ferro', 'rodadas', gp['g']), a['nome'])
        L._filete(S, e, max(1, int(_G(a, e) * _n('deixa_ferro', 'sangra', gp['g']) / 100)), 3, a['nome'])      # o ferro que fica também sangra: sem isto, largar a arma piorava quem usava
    elif k == 'cobra' and _pe(e):
        n = min(3, len(gp['tinha']))
        if n:
            q = n / 3 if _chefe(e) else n
            _RE().tira(S, e, 'ruim')
            _EF().solta(S, a, e, int(q * _n('cobra_junto', 'cada', gp['g']) * gp['G'] / 100), f"{a['nome']} cobra tudo de uma vez")
    elif k == 'rebite': _martela(S, a, e, gp)
    m = x.get('mal')
    if m and dano > 0 and _pe(e) and e['lado'] != a['lado']:
        atv(a).pop('mal'); mal, g_ = m
        if L.D.d(20) + T.bonus_luta(a['atributos'].get('Vigor', 50)) + _n('toma_mal', 'teste', g_) >= L.D.d(20) + T.bonus_luta(e['atributos'].get('Vigor', 50)) and _move_mal(S, a, e, mal):
            L.diz(S, f"    o mal passa de {a['nome']} para {e['nome']}")
        else:
            if mal == 'fogo':      # (variedade) o sangue, o fogo e o veneno também duram uma rodada a mais, como a tela promete
                q = [x for x in a.get('filetes') or () if x[2] == 'fogo']
                for x in q: x[1] += 1
            else:
                q = a.get(dict(sangue='sangra', veneno='veneno').get(mal)) if mal in ('sangue', 'veneno') else (a.get('rx') or {}).get(mal)      # (variedade)
                if q: q[mal in ('sangue', 'veneno')] += 1      # (variedade) [quanto, rodadas]; no rx o prazo vem primeiro
            if q: L.diz(S, f"    {e['nome']} aguenta: o mal fica em {a['nome']}, uma rodada a mais")      # (variedade)


def p_luta_errou(S, a, e, w):
    if not S.get('atv') and not a.get('atv'): return
    gv = S.get('gv') or {}
    t = _vale_tres(S, a)
    if t: t['gastou'].append(f"{a['nome']}|{S['r']}")
    if a0(a).get('mal_lido') == e['nome']: atv(a).pop('mal_lido')
    if not gv.get('livre'): _aconteceu(S, a, 'lanca' if w.get('distancia') else 'bate')


def p_luta_lancou(S, f, k, alvo):
    if f.get('atv'): _aconteceu(S, f, 'lanca')


def p_luta_pisou(S, f, de):
    if not S.get('atv'): return False
    L = _L(); proprio = S.get('anda') == f['nome']
    para = False
    if proprio:
        _aconteceu(S, f, 'anda')
        for o in L.de_pe(S):
            if o is not f and o['lado'] != f['lado'] and a0(o).get('disse') is not None and L.dist(o, f) <= 1 and _diz_vale(S, o, f, 'anda') is not None:
                _gasta_disse(S, o, f); para = True
    par = _par_corda(S, f)
    if par:
        o, g = par
        if abs(f['x'] - o['x']) > g:
            passo = 1 if f['x'] > o['x'] else -1
            if o['estado'] == 'pe' and _HB()._move(S, f, o): _HB()._desliza(S, o, passo, 1)
            if abs(f['x'] - o['x']) > g: para = True
    for a, b, g in _cordas(S):
        x, y = _quem(S, a), _quem(S, b)
        if not x or not y or x['lado'] == f['lado'] or not (_pe(x) and _pe(y)): continue
        lo, hi = sorted((x['x'], y['x']))
        if lo < f['x'] < hi and not lo < de < hi and atv(f).get('corda_r') != S['r']:
            atv(f)['corda_r'] = S['r']; L.diz(S, f"  {f['nome']} tropeça na corda"); para = True
    return para


def p_luta_caiu(S, e):
    if not S.get('atv'): return
    for c in _contas(S):
        if c['de'] == e['nome']: _perde_conta(S, c, 'caiu')
    if e['estado'] == 'morto': _solta_corda(S, e['nome'], 'fica solta')
    if a0(e).get('cantado'): atv(e).pop('cantado')


def p_luta_abre(S):
    """no máximo duas por bando com o que o mundo lhes deu (as dele não contam)"""
    for lado in ('A', 'B'):
        q = sorted((f for f in S['L'] if f['lado'] == lado and f.get('atv_quem')), key=lambda f: f['nome'])
        for f in q[2:]:
            for k in f.pop('atv_quem'): f.get('atv_tem', {}).pop(k, None)


def p_luta_turno(S, f):
    if not S.get('atv') and not f.get('atv_tem') and not f.get('ferro') and not any(k in A.LUTAR for k in f.get('hab') or ()): return
    L = _L(); s = atvS(S)
    s['vez'] = f['nome']
    for x in L.de_pe(S):
        if not x.get('controla') and tem_golpe(x, 'bate_dois') is not None and _sobra(x, 'bate_dois') and x['fol'] >= A.LUTAR['bate_dois']['folego']:
            c = next((c for c in _contas(S) if c['n'] == 2 and c['lado'] != x['lado'] and not c['dois']), None)
            if c:
                alvo = next((e for e in c['guarda'] if _quem(S, e)), None) or (L.inimigos(S, x) or [None])[0]
                alvo = alvo if isinstance(alvo, str) else alvo and alvo['nome']
                if alvo:
                    _paga(S, x, 'bate_dois'); c['dois'] = dict(de=x['nome'], alvo=alvo, g=tem_golpe(x, 'bate_dois'), com=list((s.get('avisados') or {}).get(x['nome'], [])))
    for c in _contas(S):
        if c.get('dois'): _bate_dois(S, c)
    if S['fim'] or not _pe(f): return
    for c in _contas(S):
        d = _quem(S, c['de'])
        if d and _calado(S, d): _perde_conta(S, c, 'calado')
    for lado in ('A', 'B'):
        t = _tres(S, lado)
        if t and t['de'] == f['nome'] and f['turnos_n'] > t['t'] + 1: s['tres'].pop(lado)      # vale nesta rodada e na seguinte
    _fecha_cantos(S)
    if (f.get('ferro') or {}).get('area') == 'ativas': _RE().poe(S, f, 'lento', 2, f['ferro']['de'])
    if not f.get('controla') and a0(f).get('disse') is None and tem_golpe(f, 'eu_disse') is not None: atv(f)['disse'] = tem_golpe(f, 'eu_disse')
    c = _conta(S, f['lado'])
    if c and c['de'] == f['nome'] and c['r'] == S['r'] - 1 and _pe(f) and not _calado(S, f):
        _conta_faz(S, f, c['g'])      # o dois e o três saem de boca, sem gastar a ação: só o um a custa (cobrando as três, quem contava perdia a luta contra quem não se guarda)


def p_luta_fecha_rodada(S):
    if not S.get('atv'): return
    for c in _contas(S):
        if c['r'] < S['r']: _perde_conta(S, c, 'não saiu o número')
    _fecha_cantos(S)
    for f in S['L']:
        if _pe(f) and _EV()._fogo(f):
            atv(f)['quente'] = S['r']
            if _par_corda(S, f): _solta_corda(S, f['nome'], 'queima e rebenta', True)


# ---------- o robô ----------
_PARES_ROBO = dict(conta_tres=('bate_dois',), balde_tempera=('choque_tempera',), deixa_ferro=('arranca_ferro',))


def _ac(k, e=None, extra=None): return ('atv', k, e['nome'] if e else None, extra)


def p_luta_decide(S, f, pagou):
    """quem não tem ordem: cobra o que há no campo, senão prepara se há quem cobre, senão None. Sem dado"""
    if f.get('chao') or f.get('acuado') or not _pe(f): return None
    if (f.get('ferro') or {}).get('area') == 'ativas' and f['pv'] > f['pvmax'] * .25 and f['turnos_n'] >= f['ferro'].get('t', -9) + 2: return ('atv', 'livrar', None, None)
    tem = f.get('atv_tem') or {}; reg = f.get('hab') or {}
    if not tem and not any(k in A.LUTAR or k == 'sei_onde' for k in reg): return None
    L = _L(); inim = L.inimigos(S, f); ali = _aliados(S, f)
    def sabe(k): return tem_golpe(f, k) is not None
    def pode(k, e=None): return sabe(k) and not _falta(S, f, k, e)
    c = _conta(S, f['lado'])
    if c and c['de'] == f['nome']:
        if c['r'] == S['r'] - 1: return _ac('conta_tres')
        return None if any(_colado(f, e) for e in inim) else ('espera',)
    for e in inim:
        if pode('arranca_ferro', e) and _colado(f, e): return _ac('arranca_ferro', e)
        if pode('choque_tempera', e) and _alcanca(S, f, e): return _ac('choque_tempera', e)
        if pode('cobra_junto', e) and len(_estados_de(S, e)) >= 2 and _alcanca(S, f, e): return _ac('cobra_junto', e)
        if pode('sei_onde', e) and _alcanca(S, f, e) and _peca_lida(S, f, e): return _ac('sei_onde', e)
    if pode('recolhe_corda'):
        o, _ = _par_corda(S, f)
        if not _colado(f, o) and (o['estado'] == 'caido' or o['pv'] < o['pvmax'] * .35): return _ac('recolhe_corda')
    for o in ali:
        if pode('arranca_ferro', o) and _colado(f, o): return _ac('arranca_ferro', o)
        m = _tem_mal(S, o) if sabe('toma_mal') and pode('toma_mal') and _colado(f, o) else []
        if m: return _ac('toma_mal', o, m[0])
    def cobrador(k): return any(tem_golpe(o, x) is not None for o in [f] + ali for x in _PARES_ROBO.get(k, ()))
    if pode('conta_tres') and (cobrador('conta_tres') or f.get('atv_quem')) and len(inim) >= 1: return _ac('conta_tres')
    if pode('balde_tempera') and cobrador('balde_tempera'):
        e = next((e for e in inim if _quente(S, e) and L.dist(f, e) <= 2), None)
        if e: return _ac('balde_tempera', e)
    if pode('deixa_ferro') and (f.get('arma2') or sabe('arranca_ferro')):      # de mão vazia e sem saber arrancar, não larga a arma
        e = next((e for e in inim if not e.get('ferro') and _alcanca(S, f, e)), None)
        if e: return _ac('deixa_ferro', e)
    if pode('corda_dois') and S['r'] == 1:
        o = next((o for o in ali if _colado(f, o) and not _par_corda(S, o)), None)
        if o and not _par_corda(S, f): return _ac('corda_dois', o)
    if pode('canta_golpe') and inim and not any(a0(e).get('cantado') for e in inim) and (a0(f).get('leu') or {}) == {} and (sabe('eu_disse') or f.get('atv_quem')):
        return _ac('canta_golpe', inim[0], 'bate')
    return None


# ---------- a tela da luta ----------
_GESTO = dict(conta_tres='bate o pé no chão', canta_golpe='olha o pé de alguém, não a arma', corda_dois='puxa uma corda do cinto', balde_tempera='apanha um balde',
              choque_tempera='levanta a arma com as duas mãos, de olho na peça', deixa_ferro='mira para deixar o ferro', arranca_ferro='estende a mão para o cabo cravado',
              toma_mal='põe a mão na ferida de um dos seus', cobra_junto='espera, e toma o golpe inteiro nos ombros', recolhe_corda='enrola a corda no punho', sei_onde='mira num rebite',
              livrar='agarra o ferro no próprio corpo', corta='procura a corda')


def p_luta_ato(S, f, ac):
    if not ac or ac[0] != 'atv': return None
    t = _GESTO.get(ac[1])
    return (t, t) if t else None


def p_luta_linha(S, f):
    if not S.get('atv'): return []
    out = []; n = f['nome']
    c = _conta(S, f['lado'])
    if c and c['de'] == n: out.append(f"conta: {dict([(1, 'um'), (2, 'dois')]).get(c['n'], c['n'])}")
    if (f.get('ferro') or {}).get('area') == 'ativas': out.append('um ferro cravado')
    if _par_corda(S, f): out.append(f"amarrado a {_par_corda(S, f)[0]['nome']}")
    if a0(f).get('mal'): out.append('leva o mal de outro')
    if a0(f).get('oleo'): out.append('coberto de óleo')
    if f.get('controla') and a0(f).get('leu'):
        q = [f"{e} {v[0]}" for e, v in a0(f)['leu'].items() if v[0] > 0]
        if q: out.append('leu: ' + ', '.join(q))
    return out


def _longe(S, f, k, e):
    """(variedade) o que a ordem precisa de distância para sair AGORA; a frase curta, ou None"""
    if k == 'recolhe_corda':
        par = _par_corda(S, f); o = par and par[0]
        if o and _colado(f, o): return 'o outro separado de você'
        if o and (_L().tem(o, 'ancorado') or _EV().esta(S, o, 'ancorado') or _EV().esta(S, o, 'enraizado')): return 'quem se possa arrastar'
    if e is None: return None
    if k in ('choque_tempera', 'deixa_ferro', 'cobra_junto', 'sei_onde') and not _alcanca(S, f, e): return 'o alvo ao alcance'
    if k == 'arranca_ferro' and not _colado(f, e): return 'o alvo colado'
    if k == 'balde_tempera' and _L().dist(f, e) > 2: return 'o alvo a até 2 casas'
    return None


def p_luta_opcoes(S, f):
    """até duas que saem agora, e uma a que falta metade"""
    L = _L(); out = []; falta = []
    ks = [k for k in list(A.LUTAR) + ['sei_onde'] if tem_golpe(f, k) is not None]
    if not ks: return []
    inim = L.inimigos(S, f); ali = _aliados(S, f)
    alvo_de = dict(toma_mal=next((o for o in ali if _colado(f, o) and _tem_mal(S, o)), None), corda_dois=next((o for o in ali if _colado(f, o)), None))
    for k in ks:
        nome = A.LUTAR[k]['nome'] if k in A.LUTAR else 'Eu Sei Onde Quebra'
        if k in ('eu_disse', 'recolhe_corda'): e = None
        elif k in alvo_de: e = alvo_de[k]
        else: e = next((x for x in inim if not _falta(S, f, k, x) and not _longe(S, f, k, x) and (k != 'sei_onde' or _peca_lida(S, f, x))), inim[0] if inim else None)
        x = _falta(S, f, k, e) if k != 'sei_onde' else (None if e is not None and _sobra_rebite(f) and _peca_lida(S, f, e) else 'uma peça de mão que você leu')
        if k == 'eu_disse':
            e = next((o for o in inim if _leitura(S, f, o)), None); x = None if e else 'uma leitura (cantar antes)'
        if k in ('toma_mal', 'corda_dois') and e is None: x = x or 'um aliado colado'
        x = x or _longe(S, f, k, e)      # (variedade)
        pal = next(p for p, kk in _PAL.items() if kk == k)
        ordem = f"chamar {pal}" + (' bate' if k == 'canta_golpe' else f" {_tem_mal(S, e)[0]}" if k == 'toma_mal' and e and not x else '') + (f" em {e['nome']}" if e and k != 'eu_disse' else '')
        faz = A.LUTAR[k]['curto'] if k in A.LUTAR and 'curto' in A.LUTAR[k] else A.CURTO.get(k, '')
        (falta if x else out).append(dict(k=k, nome=nome, ordem=ordem, faz=faz, preco=f"{A.LUTAR.get(k, {}).get('folego', 2)} de fôlego", pode=not x, porque=f'falta: {x}' if x else ''))
    return out[:2] + falta[:1]


def p_luta_esconde(S, o):
    s = S.get('atv')
    if not s: return
    a = atv(o) if o.get('atv') else None
    if a:
        for k in ('cantado', 'disse', 'leu', 'golpe'): a.pop(k, None)
    for k in ('dois', ):
        for c in (s.get('conta') or {}).values():
            if c.get('dois') and c['dois'].get('de') == o['nome']: c['dois'] = None
    (s.get('avisados') or {}).pop(o['nome'], None)
    o.pop('atv_tem', None)


# ---------- entra na luta, sai da luta ----------
def p_ficha_gente(E, p, F):
    """F['atv_tem'] do que o mundo dá a quem não é o jogador; o balde, a corda e as mãos lidas de quem os tem"""
    if not G.vale(E): return
    a = (p.get('marca') or {}).get('ativas') or {}
    if a.get('balde'): F['atv_balde'] = a['balde']
    if tem_alguma(p):
        F['atv_corda'] = (p.get('carga') or {}).get('corda', 0)
        velhas = {q for q, ate in ((a.get('paginas') or {}).get('mao') or {}).items() if ate < _dia(E)}      # quem soube que foi lido mudou o jeito
        maos = [k.partition('@')[2] for k in ((p.get('marca') or {}).get('caderno') or {}) if k.startswith('hab/mao@') and k.partition('@')[2] not in velhas]
        if maos: F['atv_maos'] = sorted(maos)
    if p.get('jogador'): return
    E_ = _E_(); tem = {}
    pid = p.get('id') or next((i for i, q in (E.get('gente') or {}).items() if q is p), None)
    if pid: tem.update({k: g for k, g in da_gente(E, pid).items() if k in A.LUTAR or k == 'sei_onde'})
    papel = p.get('bicho') or p.get('especie') or p.get('papel') or p.get('molde') or ''
    q = next((v for k, v in A.QUEM.items() if papel and papel.split('_')[0] in k.split('|')), None)
    dados = []
    if q:
        ks, chance, gr = q
        r = E_.sorte_fixa(E, f"ativa|{_dia(E)}|{p.get('lugar')}|{F.get('nome', p.get('nome'))}")
        if r.random() < chance:
            k = r.choice(list(ks))
            if k not in tem:
                nv = p.get('nivel', 1); mao = max([0] + [int(v) for v in (p.get('maestria') or {}).values() if isinstance(v, int)])
                tem[k] = max(0, min(4, nv // 15 if gr == 'min(4, nível // 15)' else mao // 2 if gr == 'mão // 2' else int(gr))); dados.append(k)
    if tem: F['atv_tem'] = tem
    if dados: F['atv_quem'] = dados


def tem_alguma(p):
    return any(k in A.LUTAR or k == 'sei_onde' for k in p.get('habilidades') or ())


def p_ficha_peca(it, w):
    if it.get('feito_por'): w['feito_por'] = it['feito_por']


def p_luta_volta(E, S, f, pid, ja):
    """a corda cortada, o balde gasto, a arma que foi embora num corpo, a peça martelada"""
    if not S.get('atv') or pid not in E['gente']: return []
    s = S['atv']; p = E['gente'][pid]; ef = []
    if f['nome'] in s.get('cortada', ()) and (p.get('carga') or {}).get('corda', 0) > 0: ef.append(['pessoa', pid, 'carga.corda', 'soma', -1])
    if f['nome'] in s.get('balde', ()) and ((p.get('marca') or {}).get('ativas') or {}).get('balde'):
        a = minha(p); a.pop('balde'); ef += grava_ef(pid, a)
    ja_item = {x[1] for x in list(ja) + ef if x[0] == 'item' and x[2] == 'dono'}
    presos = {do_livro(S, x['ferro']['iid']): x for x in S['L'] if (x.get('ferro') or {}).get('area') == 'ativas' and x['ferro']['de'] == f['nome']}
    for iid, o in presos.items():
        if iid in ja_item or iid not in E['itens']['itens'] or E['itens']['itens'][iid].get('dono') != pid: continue
        if not _foi_com(S, f, o): continue
        ef += _leva_embora(E, iid, pid, o)
    for k, quem in (s.get('fica') or {}).items():
        o = _quem(S, quem); iid = do_livro(S, k)
        if not o or iid in presos or iid in ja_item or o['lado'] == f['lado'] or (E['itens']['itens'].get(iid) or {}).get('dono') != pid or not _foi_com(S, f, o): continue
        ef += _leva_embora(E, iid, pid, o)
    return ef


def _foi_com(S, f, o):
    """o inimigo foi embora com o que tinha nele: fugiu, saiu, ou ficou de pé sem perder a luta"""
    return o['estado'] in ('fugiu', 'saiu') or o['estado'] == 'pe' and S.get('fim') != f['lado']


def _leva_embora(E, iid, pid, o):
    estado = _E_(); oid = o.get('id')
    if oid in E['gente']: ef = [['item', iid, 'dono', 'poe', oid]]
    else: ef = [['item', iid, 'dono', 'poe', None], ['item', iid, 'onde', 'poe', estado.onde(E, pid)]]
    import materiais
    return ef + [materiais.pe(iid, 'levou', dict(de=o['nome'], onde=estado.onde(E, pid), dia=_dia(E)))]


def p_luta_depois(E, S):
    """a luta acabou: o que ele sofreu, o que viu, as marteladas"""
    if not S.get('var') or not G.vale(E): return []
    s = S.get('atv') or {}; estado = _E_(); eu = estado.eu(E); p = E['gente'].get(eu) if eu else None
    if not p or p['estado'] != 'vivo': return []
    meu = next((f for f in S['L'] if f.get('id') == eu), None)
    if not meu: return []
    a = minha(p); ef = []; L = []
    for k in sorted(s.get('visto') or ()):
        ef += viu(E, eu, k, 'faz')
        usou_outro = any(k in (f.get('atv') or {}).get('usos', {}) for f in S['L'] if f['lado'] != meu['lado'])
        if usou_outro and k not in (p.get('habilidades') or {}):
            antes = (a.get('sofreu') or {}).get(k, [0])[0]; sofreu(E, eu, k, a)
            if a['sofreu'][k][0] == 2 and antes < 2: L.append(f"Duas vezes lhe fizeram a mesma coisa: o jeito fica claro. Treina-se sozinho (`ativas.py aprende {_nome_hab(k)}`).")
    for k, v in tabela().items():
        if (v[1].get('porta') or {}).get('quase') and meu.get('pv') == 1 and meu['estado'] == 'pe':
            if oferta_ef(E, eu, k, a): L.append('Saiu por um fio, e alguma coisa ficou. Fica com isto? (`ativas.py aceita` ou `ativas.py recusa`)'); break
    if meu['estado'] == 'pe':       # as duas que só o feito abre
        caidos = any(f['lado'] == meu['lado'] and f is not meu and f['estado'] == 'caido' for f in S['L'])
        w = meu.get('arma') or {}; it = E['itens']['itens'].get(do_livro(S, w.get('item'))) or {}
        bicho = any(f['lado'] != meu['lado'] and f.get('bicho') and f['estado'] == 'morto' and (E.get('gente') is not None) for f in S['L'])
        for k, fez in (('recolhe_corda', caidos and 'corda_dois' in (p.get('habilidades') or {})), ('tempera_luta', bicho and it.get('feito_por') == eu)):
            if fez and oferta_ef(E, eu, k, a): L.append(f'Do que se acabou de fazer ficou um jeito. Fica com isto? (`ativas.py aceita` ou `ativas.py recusa`)'); break
    g = grava_ef(eu, a)
    if a != minha(p): ef += g
    if ef: estado.aplica(E, 'habilidade', ef, onde=estado.onde(E, eu), quem=[eu], texto=f"{p['nome']} guarda o que viu na luta")
    return L


def p_vagas(p, passiva):
    """o calço: enquanto a conta da árvore não pular o registro `fora`, a vaga dele é devolvida aqui"""
    import arvore
    if passiva or arvore.habs_ocupam({'habilidades': {'x': {'fora': True}}}) == 0: return 0
    return sum(1 for r in (p.get('habilidades') or {}).values() if isinstance(r, dict) and r.get('fora') and not r.get('classe'))


def p_bloco(E, pid, esforco, dorme):
    """dormiu numa cama: troca o que leva"""
    if dorme != 'cama': return []
    p = E['gente'].get(pid); a = (p.get('marca') or {}).get('ativas') or {} if p else {}
    if 'quer' not in a: return []
    a = minha(p); q = [k for k in a.pop('quer') if k in (p.get('habilidades') or {})][:leva(p)]
    a['pronta'] = q
    return grava_ef(pid, a)


def p_heranca(E, morto, herdeiro):
    h = herdeiro if isinstance(herdeiro, str) else None; m = morto if isinstance(morto, str) else None
    return heranca_de(E, m, h) if h and m else []


def p_viagem_encontro(enc, E, pid, v):
    return p_viagem_encontro_criada(enc, E, pid, v)


def p_coleta_chance(E, p, lid, bem): return -3 if faisca_de(p, 'coletar') else 0
def p_coleta_rendeu(E, p, lid, bem, n, para):
    pid = next((i for i, q in E['gente'].items() if q is p), None) or p.get('id')
    return faisca_ef(E, pid, 'coletar', True) if pid else []


def p_coleta_depois(E, pid, lid):
    ef = faisca_ef(E, pid, 'coletar', False)
    if ef: _E_().aplica(E, 'habilidade', ef, onde=lid, quem=[pid], texto=f"{E['gente'][pid]['nome']} aprende com o erro")
    return []


def p_fala_conta(E, pid, ouvinte, degrau, jeito):
    return [(-3, 'do jeito novo')] if faisca_de(E['gente'].get(pid), 'falar') else []


def p_fala_depois(E, pid, ouvinte, ok, jeito):
    ef = faisca_ef(E, pid, 'falar', ok)
    if ef: _E_().aplica(E, 'habilidade', ef, onde=_E_().onde(E, pid), quem=[pid], texto=f"{E['gente'][pid]['nome']} tenta do jeito novo")
    return []


def p_obra_valor(c, E, pid, o):
    if faisca_de(E['gente'].get(pid), 'forjar'):
        import oficio; oficio.na_parte(c, 'tecnica', 'do jeito novo', -3)
    return c


def p_obra_fechou(E, pid, iid, o):
    ef = faisca_ef(E, pid, 'forjar', (o or {}).get('fim') == 'acertou', {'abaixo': 4, 'perdeu': 9, 'maldita': 99}.get((o or {}).get('fim'), 4))
    if ef: _E_().aplica(E, 'habilidade', ef, onde=_E_().onde(E, pid), quem=[pid], texto=f"{E['gente'][pid]['nome']} leva o que aprendeu da obra")
    return []


def p_teste_rolou(r, E):
    """rastro, fuga e andar escondido consomem a faísca de viajar: o contra +3 entra como -3 no total"""
    pid = r.get('quem'); o = str(r.get('o_que', '')).lower()
    if not pid or not faisca_de(E['gente'].get(pid), 'viajar') or not any(x in o for x in ('rastr', 'fug', 'escond')): return r
    r = dict(r, mais=r['mais'] - 3, total=r['total'] - 3); r['passou'] = r['total'] >= r['contra']
    ef = faisca_ef(E, pid, 'viajar', r['passou'], r['contra'] - r['total'])
    if ef: _E_().aplica(E, 'habilidade', ef, onde=_E_().onde(E, pid), quem=[pid], texto=f"{E['gente'][pid]['nome']} tenta do jeito novo")
    return r


# ====================================================================== O QUADRO: um só ponto para as duas partes
_PONTOS = dict(**{p: 50 for p in ('luta.opcoes', 'luta.acao', 'luta.linha', 'luta.ato', 'luta.esconde', 'vagas', 'heranca', 'morte', 'manha.mais', 'teste.rolou', 'passiva', 'bloco', 'noticia.diz')},
               **{p: 45 for p in ('luta.turno', 'luta.fecha_rodada', 'luta.golpeou', 'luta.errou', 'luta.pisou', 'luta.lancou', 'luta.feiticou', 'luta.caiu', 'luta.fixo', 'luta.pilha',
                                  'luta.dano', 'luta.feitico', 'luta.protecao', 'luta.volta', 'luta.depois', 'luta.dado')},
               **{p: 60 for p in ('ficha.gente', 'ficha.peca', 'viagem.encontro', 'viagem.bloco', 'viagem.chega', 'coleta.chance', 'coleta.recusa', 'coleta.rendeu', 'coleta.depois', 'ermo.entra', 'ermo.certo',
                                  'ermo.encontro', 'ermo.acaso')},
               **{p: 58 for p in ('obra.recusa', 'obra.valor', 'obra.nasce', 'obra.pesos', 'obra.fechou', 'obra.mostra', 'obra.abre', 'obra.ate', 'obra.bloco', 'peca.mostra')},
               **{'luta.ordem': 29, 'luta.decide': 30, 'luta.abre': 50, 'fala.conta': 65, 'fala.depois': 65, 'fala.recusa': 65})


def _os_dois(ponto):
    nome = 'p_' + ponto.replace('.', '_'); eu = sys.modules[__name__]; am = _AM()
    ms = (am, eu) if ponto == 'viagem.encontro' else (eu, am)
    return [fn for m in ms if m for fn in (getattr(m, nome, None),) if fn]


def _liga(ponto, ordem):
    jeito = G.PONTOS[ponto][0]
    def junta(*a):
        fs = _os_dois(ponto)
        if jeito == 'avisa':
            for fn in fs: fn(*a)
        elif jeito == 'junta':
            out = []
            for fn in fs: out += fn(*a) or []
            return out
        elif jeito == 'soma':
            return sum(fn(*a) or 0 for fn in fs)
        elif jeito == 'primeiro':
            for fn in fs:
                r = fn(*a)
                if r is not None: return r
            return None
        elif jeito == 'algum':
            return any(fn(*a) for fn in fs)
        else:
            v = a[0]
            for fn in fs:
                r = fn(v, *a[1:])
                if r is not None: v = r
                if ponto == 'viagem.encontro' and not v: break
            return v
    junta.__name__ = junta.__qualname__ = 'junta_' + ponto.replace('.', '_')
    G.em(ponto, ordem)(junta)


for _p, _o in _PONTOS.items():
    if _p in G.PONTOS: _liga(_p, _o)


# ====================================================================== O MÓDULO: a virada, a mesa, o que ele vê
def efeitos_entrada(E):
    """a etapa entra: o marco da área. Nada na ficha de ninguém"""
    return [('entrada', [['mundo', 'oculto', 'entrada/ativas', 'poe', _dia(E)]], '(segredo do Mestre) a etapa põe as ativas', None)]


def virada(E):
    if not G.vale(E): return []
    am = _AM()
    if am and hasattr(am, 'vira'): _recado(E, am.vira(E))
    _vira_copia(E)
    _sinais(E)
    return []


RECADO_MAX = 20


def _recados(E):
    """os que ainda valem: de até dois dias, ou nascidos neste turno ou no anterior"""
    n = (E.get('turno') or {}).get('n', 0)
    return [x for x in ((E.get('mundo') or {}).get('oculto') or {}).get('ativas/recado') or [] if _dia(E) - x[0] <= 2 or len(x) > 2 and x[2] >= n - 1]


def _recado(E, L):
    """o que o dia trouxe ao personagem (a brasa que morreu, a crua que cansou, a resposta que chegou): fica na MESA por dois dias, e nunca some antes de
    a MESA do turno seguinte a ter mostrado (numa viagem de dez dias, a do segundo dia se perdia calada)"""
    if not L: return
    novo = _recados(E); ja = {x[1] for x in novo}; n = (E.get('turno') or {}).get('n', 0)
    novo = novo + [[_dia(E), t, n] for t in dict.fromkeys(L) if t not in ja]
    _E_().aplica(E, 'habilidade', [['mundo', 'oculto', 'ativas/recado', 'poe', novo[-RECADO_MAX:]]], texto='o que o dia trouxe')


def _vira_copia(E):
    """no primeiro dia do mês: quem vê demais copia, e o reino aprende"""
    if _dia(E) % 28 != 1: return
    vs = _vista(E)
    if not vs: return
    novo = copy.deepcopy(vs); ef = []; defs = _criadas(E)
    for k, x in novo.items():
        d = defs.get(k)
        if not d: continue
        if x.get('n', 0) >= 5 and not x.get('copia'):
            import talento
            cs = sorted(q for q, p in E['gente'].items() if not p.get('jogador') and p.get('estado') == 'vivo' and talento.mao_no(p, A.CAM_VERBO[d['momento']]) >= 2 and k not in (p.get('habilidades') or {}))
            if cs:
                q = _E_().sorte_fixa(E, f'ativas|copia|{k}').choice(cs); x['copia'] = q
        if x.get('n', 0) >= 12 and not x.get('costume'):
            dono = k.split('_')[1] if k.startswith('jeito_') else None
            r = (E['lugares'].get((E['gente'].get(dono) or {}).get('lugar')) or {}).get('reino')
            if r: x['costume'] = [r]
    if novo != vs: ef = [['mundo', 'oculto', 'ativas/vista', 'poe', novo]]
    if ef: _E_().aplica(E, 'habilidade', ef, onde=None, texto='(segredo do Mestre) o jeito corre')


def _sinais(E):
    """um sinal por vez, pela fila do mundo: a primeira notícia de que há quem faça diferente"""
    import tabelas_segredo as SEG
    lista = (getattr(SEG, 'ATIVAS', {}) or {}).get('entrada') or ()
    oc = (E.get('mundo') or {}).get('oculto') or {}
    base = oc.get('entrada/ativas')
    if base is None or not lista: return
    feitos = set(oc.get('ativas/sinais') or ())
    prox = next((x for x in lista if x[0] not in feitos), None)
    if not prox or _dia(E) - base < prox[1]: return
    import fila, noticias
    if not fila.vez(E, 'ativas', miuda=True):
        ef = fila.espera_ef(E, 'ativas', miuda=True)
        if ef: _E_().aplica(E, 'habilidade', ef, texto='(segredo do Mestre) o sinal espera a vez')
        return
    eu = _E_().eu(E)
    if not eu: return
    lid = _E_().onde(E, eu)
    ef = noticias.nova(E, lid, prox[2], peso=1, tags=('jeito',)) + [['mundo', 'oculto', 'ativas/sinais', 'poe', sorted(feitos | {prox[0]})]] + fila.marca_ef(E, 'ativas', prox[0], miuda=True)
    _E_().aplica(E, 'habilidade', ef, onde=lid, texto=prox[2])


def mesa(E):
    """uma linha, só se há algo armado; até 200 bytes"""
    if not G.vale(E): return []
    eu = _E_().eu(E); p = E['gente'].get(eu) if eu else None
    if not p: return []
    a = (p.get('marca') or {}).get('ativas') or {}; q = []
    ag = _E_().agora(E)
    for d in a.get('deixa') or []:
        if d['ate'] >= ag: q.append(f"{d['t']}" + (f" em {E['lugares'][d['onde']]['nome']}" if d.get('onde') in E['lugares'] else ''))
    if a.get('faisca'): q.append(f"um jeito novo: {len(a['faisca']['feitas'])} de 3")
    if a.get('brasa'): q.append('brasa na panela')
    if a.get('balde'): q.append(f"balde de {a['balde']}")
    if a.get('oferta'): q.append(f"fica com {_nome_hab(a['oferta']['k'])}? (`ativas.py aceita`)")
    am = _AM()
    mais = [x[1] for x in _recados(E)]
    mais += list(am.mesa_(E)) if am and hasattr(am, 'mesa_') else []
    l = ('Armado: ' + ' · '.join(q))[:200] if q else ''
    return ([l] if l else []) + mais


def voce(E):
    if not G.vale(E): return []
    eu = _E_().eu(E); p = E['gente'].get(eu) if eu else None
    if not p: return []
    out = []
    hb = [k for k in (p.get('habilidades') or {}) if (H.HABILIDADES.get(k) or {}).get('fora')]
    if hb: out.append(f"O que leva: {', '.join(_nome_hab(k) for k in hb if pronta(p, k)) or 'nada'} ({sum(1 for k in hb if pronta(p, k))} de {leva(p)})")
    am = _AM()
    return out + (list(am.voce_(E, p)) if am and hasattr(am, 'voce_') else [])


def so_mestre(E):
    if not G.vale(E): return []
    eu = _E_().eu(E); here = _E_().onde(E, eu) if eu else None; out = []
    for q, p in E['gente'].items():
        if p.get('jogador') or p.get('estado') != 'vivo' or _E_().onde(E, q) != here: continue
        d = da_gente(E, q)
        if d: out.append(f"{p['nome']} sabe: {', '.join(_nome_hab(k) for k in sorted(d) if k in H.HABILIDADES)}")
    return out[:6]


def retomar(E):
    if not G.vale(E): return []
    eu = _E_().eu(E); p = E['gente'].get(eu) if eu else None
    a = (p.get('marca') or {}).get('ativas') or {} if p else {}
    return ['Há uma oferta de jeito novo sem resposta.'] if a.get('oferta') else []


# ====================================================================== A TELA
def c_ver(E, pid, palavra=None):
    p = E['gente'][pid]; hb = p.get('habilidades') or {}; import arvore
    cad = (p.get('marca') or {}).get('caderno') or {}
    if palavra:
        k = _k(E, palavra)
        if not k or (k not in hb and f'hab/{k}' not in cad): sys.exit(NAO_SABE)
        pg = cad.get(f'hab/{k}') or {}; info = _info(E, k); tem = set(pg.get('o') or ())
        if k in hb:
            L = [f"{_nome_hab(k)[:1].upper() + _nome_hab(k)[1:]} · {H.GRAUS[_HB().grau_de(hb[k])]}" + ('' if pronta(p, k) else ' · guardada')]
            L.append(f"  {info.get('faz_tela') or info.get('faz', '?')}")
            if (x := no_grau(k, _HB().grau_de(hb[k]))): L.append(f'  No seu grau: {x}.')
            L.append(f"  Cobra: {info.get('defeito', '?') if 'defeito' in tem or k.startswith('jeito_') else '?'}")
            L.append(f"  Responde-se: {info.get('resposta', '?') if 'resposta' in tem else '?'}")
            x = next((a for a, b in _PAL.items() if b == k), None) or dict(tempera_luta='têmpera em NOME', leva_brasa='panela em NOME').get(k)
            if x: L.append(f"  Na luta: `chamar {x}`")
            return '\n'.join(L)
        return pg.get('t', '?')
    mine = [k for k in hb if (H.HABILIDADES.get(k) or {}).get('atv')]
    golpes = [k for k in hb if not (H.HABILIDADES.get(k) or {}).get('fora') and not (hb[k] or {}).get('classe')]
    fora_ = [k for k in mine if fora(k)]
    L = [f"GOLPES {len(golpes)} de {arvore.vagas(p) - p_vagas(p, False)} · O QUE LEVO {sum(1 for k in fora_ if pronta(p, k))} de {leva(p)}"]
    for k in mine:
        L.append(f"  {_nome_hab(k)} ({H.GRAUS[_HB().grau_de(hb[k])]})" + ('' if pronta(p, k) else ' · guardada'))
    vistas = [k.partition('/')[2] for k in cad if k.startswith('hab/') and '@' not in k and k.partition('/')[2] not in hb]
    L += [f"  {cad['hab/' + k].get('t', '?').split(':')[0]}: ?" for k in vistas]
    a = (p.get('marca') or {}).get('ativas') or {}
    if a.get('oferta'): L.append(f"Fica com {_nome_hab(a['oferta']['k'])}? (`ativas.py aceita` ou `ativas.py recusa`)")
    for k, r in (a.get('sofreu') or {}).items():
        if r[0] >= 2 and k not in hb and k in H.HABILIDADES: L.append(f"Treina-se sozinho: {_nome_hab(k)} (`ativas.py aprende {_nome_hab(k)}`)")
    if len(L) == 1: L.append('  ainda nenhuma')
    return '\n'.join(L)


def c_balde(E, pid, q):
    estado = _E_(); p = estado.presente(E, pid, 'encher o balde')
    if tem_golpe_p(p, 'balde_tempera') is None: sys.exit(NAO_SABE)
    if q not in ('água', 'agua', 'óleo', 'oleo'): sys.exit('uso: balde água|óleo. Nada mudou.')
    q = 'água' if q.startswith(('á', 'a')) else 'óleo'
    if x := minha(p).get('balde'): sys.exit(f'o balde já está cheio de {x}' + ('' if x == q else ': esvazie-o antes (`ativas.py solta balde`)') + '. Nada mudou.')
    if q == 'água':
        import regiao      # (variedade)
        if not regiao.povoado(E, estado.onde(E, pid)): sys.exit('não há aqui poço nem forja onde encher o balde: a água se leva do povoado. Nada mudou.')      # (variedade)
    ef = []
    if q == 'óleo':
        if (p.get('carga') or {}).get('tocha', 0) < 1: sys.exit('o óleo pede 1 tocha na carga. Nada mudou.')
        ef.append(['pessoa', pid, 'carga.tocha', 'soma', -1])
    a = minha(p); a['balde'] = q
    estado.aplica(E, 'habilidade', ef + grava_ef(pid, a), onde=estado.onde(E, pid), quem=[pid], texto=f"{p['nome']} enche um balde de {q}")
    return f'O balde está cheio de {q}.'


def tem_golpe_p(p, k): return (p.get('habilidades') or {}).get(k)


def c_corda(E, pid):
    import ato
    estado = _E_(); p = estado.presente(E, pid, 'fazer a corda'); c = p.get('carga') or {}
    if tem_golpe_p(p, 'corda_dois') is None and tem_golpe_p(p, 'recolhe_corda') is None: sys.exit(NAO_SABE)
    if c.get('pano', 0) < 1 or c.get('couro:0', 0) < 1: sys.exit('a corda pede 1 pano e 1 couro comum. Nada mudou.')
    feitos, porque = ato.passa(E, pid, 1, 'servico', esforco='leve', texto=f"{p['nome']} trança uma corda")
    if feitos < 1: return f'Parou antes: {porque}.'
    estado.aplica(E, 'habilidade', [['pessoa', pid, 'carga.pano', 'soma', -1], ['pessoa', pid, 'carga.couro:0', 'soma', -1], ['pessoa', pid, 'carga.corda', 'soma', 1]], onde=estado.onde(E, pid), quem=[pid], texto=f"{p['nome']} tem uma corda")
    return 'Uma corda na carga.'


def c_solta(E, pid, t):
    estado = _E_(); p = estado.presente(E, pid, 'largar'); a = minha(p)
    if _sem(t or '') == 'balde' and a.get('balde'):
        x = a.pop('balde'); estado.aplica(E, 'habilidade', grava_ef(pid, a), onde=estado.onde(E, pid), quem=[pid], texto=f"{p['nome']} esvazia o balde")
        return f'O balde de {x} está vazio.'
    q = [d for d in a.get('deixa') or [] if _sem(d['t']) == _sem(t or '')]
    if not q: sys.exit('não há essa deixa. Nada mudou.')
    a['deixa'] = [d for d in a['deixa'] if d not in q]
    estado.aplica(E, 'habilidade', grava_ef(pid, a), onde=estado.onde(E, pid), quem=[pid], texto=f"{p['nome']} deixa para lá")
    return 'Largado.'


CMDS = ('ver', 'usa', 'leva', 'aprende', 'aceita', 'recusa', 'faisca', 'fecha', 'solta', 'balde', 'corda', 'abre')


def main(a=None):
    a = sys.argv[1:] if a is None else list(a)
    if a and a[0] not in CMDS and '=' not in a[0]: sys.exit('comando desconhecido. Veja `ativas.py`, `ativas.py ver`, `ativas.py usa`.')
    op = dict(x.split('=', 1) for x in a if '=' in x); pos = [x for x in a if '=' not in x]
    import sombra
    pos = sombra.palavras('ativas', pos, op) if pos else pos
    estado = _E_(); E = estado.carrega(); G.carrega()
    if not G.vale(E): sys.exit('nada disso aqui ainda. Nada mudou.')
    pid = op.get('quem') or estado.eu(E)
    if pid not in E['gente'] or not E['gente'][pid].get('jogador'): sys.exit('só se manda em quem é seu. Nada mudou.')
    registra(E)
    c = pos[0] if pos else 'ver'; r = pos[1:]
    if c == 'ver': print(c_ver(E, pid, ' '.join(r) or None)); return
    x = G.primeiro('ato.tranca', E)
    if x: sys.exit(x)
    estado.sem_luta(E)
    if c == 'usa':
        vai = bool(r) and r[-1] == 'vai'; r = r[:-1] if vai else r
        k, resto = _acha(E, r)
        if not k: sys.exit(NAO_SABE)
        out = usa(E, pid, k, resto, {x: y for x, y in op.items() if x != 'quem'}, vai)
        if not vai: print(out); return
    elif c == 'leva': out = c_leva(E, pid, r)
    elif c == 'aprende':
        nome = ' '.join(r)
        out = c_aprende(E, pid, nome, op['de'], op.get('pago') == '1') if op.get('de') else c_sozinho(E, pid, nome)
    elif c in ('aceita', 'recusa'): out = c_aceita(E, pid, ' '.join(r), c == 'aceita')
    elif c == 'faisca': out = c_faisca(E, pid, r)
    elif c == 'fecha':
        out = c_fecha(E, pid, ' '.join(r), [x for x in (op.get('paga') or '').split(',') if x], op.get('resposta'), op.get('cobra'))
    elif c == 'solta': out = c_solta(E, pid, ' '.join(r))
    elif c == 'abre':
        vai = r[-1:] == ['vai']; out = _AM().c_abre(E, pid, vai)
        if not vai: print(out); return
    elif c == 'balde': out = c_balde(E, pid, ' '.join(r))
    else: out = c_corda(E, pid)
    estado.grava(E); print(out)


def _acha(E, ws):
    """as primeiras palavras que dão o nome de uma habilidade; o resto é o alvo"""
    for i in range(len(ws), 0, -1):
        k = _k(E, ' '.join(ws[:i]))
        if k: return k, ws[i:]
    return None, ws


if __name__ == '__main__':
    __import__('ativas').main()
