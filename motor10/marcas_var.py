#!/usr/bin/env python3
"""marcas_var.py — MOTOR 10, A ETAPA DA VARIEDADE, área 2, parte 3: A MARCA DE CADA CATEGORIA e O SORTEIO QUE A MATÉRIA PUXA (o desenho: projeto/etapa_variedade/areas/02_efeitos.md, §3, §4, §9, §12;
os dicts: tabelas_marcas_var.py; o segredo: tabelas_segredo.EFEITOS). Quem o importa e lhe passa a palavra é o reacoes.py.

  a Rara LEMBRA        peca/IID.lembra = {k, com, dia}; .lembra_novo = {k, com, dia, diz} (a pergunta aberta)
  a Única TEM NOME     oculto['singular/K'] = IID (ou 'fora': há, e ainda não apareceu); peca/IID.sing = K; .nome = {n, quem, dia}; .calada; .visto; oculto['solto/K'] = dia
  a Lendária DITA      peca/IID.dec = K; .dorme = dia até quando dorme
  a Mítica AGE         oculto['presenca/K'] = {iid, quem, lugar, desde, ate, ...}
  os usos              peca/IID.u_COISA = dia (chave própria: o `usou` da peça é dos efeitos, e dois no mesmo evento não se apagam)
  na luta              f['mv'] (o que a pessoa leva, posto no ficha.gente) e S['mv'] (o decreto que vale: dec = {k, cat, de, iid, ate, nome}; dorme; feitos)

O que `reacoes` e as outras áreas chamam: decreto(S) → a chave que vale agora, ou None · vive(S, e) → o decreto o deixa cair vivo · so_aco(S) · pesos_de(chaves, essencias, gosto, par) ·
presenca(E, lid) → {K: registro} · quebra_jura(E, pid) · na_sala(E, lid) → o decreto dito ali neste bloco · cli(E, a) → True se o verbo era daqui · virada, mesa, voce, so_mestre, efeitos_entrada

Comandos (python3 reacoes.py ...): lembra IID sim|nao · nome IID "NOME" · raspa IID · decreta IID · presenca IID [PEDIDO...] · quebrou PID · poupa IID PID · abre IID [ALVO] · reparte IID ·
  escuta IID ["a frase"] · segura IID PID · aponta IID · enterra IID PID · devolve IID · marcas (SÓ O MESTRE: todas)"""
import copy, sys
import estado
import ganchos as G
import essencias as ES
import tabelas_marcas_var as X
from tabelas_segredo import EFEITOS as SEG

PECAS = ('arma', 'armadura', 'escudo', 'foco', 'amuleto')
VERBOS = ('lembra', 'nome', 'raspa', 'decreta', 'presenca', 'quebrou', 'poupa', 'abre', 'reparte', 'escuta', 'segura', 'aponta', 'enterra', 'devolve', 'marcas')


# ==================== O REGISTRO ====================
def _oc(E): return (E.get('mundo') or {}).get('oculto') or {}
def _dia(E): return E['relogio']['dia']
def _r(E, iid): x = _oc(E).get(f'peca/{iid}'); return x if isinstance(x, dict) else {}
def _it(E, iid): return E['itens']['itens'].get(iid)
def _p(E, iid, k, v): return ['mundo', 'oculto', f'peca/{iid}.{k}', 'poe', v]
def _m(k, v): return ['mundo', 'oculto', k, 'poe', v]
def _nm(E, pid): return (E['gente'].get(pid) or {}).get('nome') or 'alguém'
def _vivo(E, pid): return (E['gente'].get(pid) or {}).get('estado') == 'vivo'
def _pode(E, iid, k, cada): u = _r(E, iid).get('u_' + k); return u is None or _dia(E) - u >= cada
def _falta(E, iid, k, cada): return cada - (_dia(E) - (_r(E, iid).get('u_' + k) or 0))
def _lenda(it): return any(str((x or {}).get('chave')).startswith('lenda_') for x in it.get('efeitos') or [] if isinstance(x, dict))
def dorme(E, iid): return (_r(E, iid).get('dorme') or -1) > _dia(E)
def _inteira(it): return bool(it) and it['dur'][0] > 0
def _usa(E, pid): P = estado.pecas(E, pid); return [x for x in (P['arma'], P['arma2'], P['escudo'], *P['veste'], P['foco'], P['pescoco']) if x]
def _lid(E, pid): return estado.onde(E, pid)


def _tem(E, pid, k, uso=True):
    """a Única com o poder k que a pessoa tem consigo, com nome, inteira e acordada: o item, ou None. uso=False: basta ser dela"""
    iid = _oc(E).get(f'singular/{k}'); it = _it(E, iid) if isinstance(iid, str) else None
    return it if it and it.get('dono') == pid and _r(E, iid).get('nome') and _inteira(it) and not dorme(E, iid) and (not uso or it.get('uso')) else None


def _com_lembra(E, pid, k):
    """a peça em uso desta pessoa que lembra k: (item, registro), ou (None, {})"""
    for it in _usa(E, pid):
        L = _r(E, it['id']).get('lembra') or {}
        if L.get('k') == k and _inteira(it) and not dorme(E, it['id']): return it, L
    return None, {}


def _desperta(E, feito, qual):
    """o contador do mundo, se a área que o guarda já existe"""
    n = (SEG.get('conta') or {}).get(qual)
    try: import nucleos
    except ModuleNotFoundError as e:
        if e.name != 'nucleos': raise
        return []
    f = getattr(nucleos, 'desperta_ef', None); return list(f(E, feito, n) or []) if f and n else []


def _noticia(E, lid, texto, peso=1, ja=()):
    import noticias; return noticias.nova(E, lid, texto, peso, ('marca',), ja=ja) if lid in E['lugares'] else []


def _aplica(E, tipo, ef, lid, quem, texto): estado.aplica(E, tipo, ef, onde=lid if lid in E['lugares'] else None, quem=[q for q in quem if q in E['gente']], texto=texto)


# ==================== O SORTEIO QUE A MATÉRIA PUXA (§4) ====================
def _novos(qual='NOVOS'):
    try: import tabelas_efeitos_var as V
    except ModuleNotFoundError as e:
        if e.name != 'tabelas_efeitos_var': raise
        return {}
    return getattr(V, qual, {})


def essencia_do_efeito(k): return X.ESSENCIA_DO_EFEITO[k] if k in X.ESSENCIA_DO_EFEITO else (_novos().get(k) or _novos('FERRAMENTA_LADO').get(k) or {}).get('ess')


def pesos_de(da, fontes, gosto=(), par=()):
    """o peso de cada chave num sorteio. da: {chave: essência ou None}; fontes: [{essência: ...}] (cada origem multiplica: a matéria, o núcleo); gosto: as chaves do jeito do ferreiro (×2); par: ×2.
    Fica entre 0,3 e 5, e nenhuma passa de 35% da chance (com 3 ou menos na lista, da parte igual). Sem fonte, gosto nem par: None (o dado de sempre)"""
    w = {k: 1.0 for k in da}
    for F in fontes:
        for e in F:
            for k, v in ES.puxa(e, da).items(): w[k] *= v
    for k in w: w[k] *= (X.GOSTO if k in gosto else 1.0) * (X.PAR_SABIDO if k in par else 1.0)
    if not w or all(v == 1.0 for v in w.values()): return None
    w = {k: max(X.PESO_MIN, min(X.PESO_MAX, v)) for k, v in w.items()}; lim = max(X.PARTE_MAX, 1 / len(w)); preso = set()
    while True:                                             # quem passa desce até o limite; o que os outros têm não muda
        solto = sum(v for k, v in w.items() if k not in preso); novo = [k for k in w if k not in preso and w[k] > lim * sum(w.values()) + 1e-9]
        if not novo: return w
        preso |= set(novo); solto = sum(v for k, v in w.items() if k not in preso); n = len(preso)
        if n * lim >= 1 - 1e-9 or solto <= 0: return {k: 1.0 for k in w}
        for k in preso: w[k] = solto * lim / (1 - n * lim)


def _fontes(it):
    """as essências da peça, por origem: a matéria (e a liga), e o núcleo. Duas origens iguais se multiplicam (por isso não vai a lista junta)"""
    sem = {k: v for k, v in it.items() if k not in ('nucleo_de', 'nucleo_essencia', 'nucleo_cat')}; so = {k: v for k, v in it.items() if k not in ('materia_de', 'liga', 'liga_de', 'segunda')}
    return [F for F in ({e: 1 for e, _, _ in ES.da_peca(sem)}, {e: 1 for e, _, _ in ES.da_peca(so)}) if F]


def _gosto(E, quem, it):
    """o gosto do ferreiro do mundo (quem é do jogador não tem gosto escondido)"""
    p = E['gente'].get(quem) if quem else None
    if not p or p.get('jogador') or it.get('tipo') not in PECAS: return ()
    import oficio, tabelas_efeitos as TE; jt = oficio.jeito(E, quem); return tuple(TE.JEITO_LUTA.get(jt) or ()) + X.JEITO_NOVOS.get(jt, ())


def _par(E, quem, o, it):
    """o ferreiro do mundo que sabe uma combinação e faz a segunda peça do mesmo dono puxa o que falta do par"""
    p = E['gente'].get(quem) if quem else None
    if not p or p.get('jogador'): return ()
    try: import tabelas_efeitos_var as V
    except ModuleNotFoundError as e:
        if e.name != 'tabelas_efeitos_var': raise
        return ()
    dono = (o or {}).get('para') or it.get('dono') or quem; tem = {x.get('chave') for q in E['itens']['itens'].values() if q.get('dono') == dono and q.get('id') != it.get('id') for x in q.get('efeitos') or [] if isinstance(x, dict)}; out = set()
    import caderno
    for k, c in V.COMB.items():
        pais = tuple(x.rstrip('!') for x in c['pais'])
        if len(pais) == 2 and caderno.sabe(p, f'comb/{k}'): out |= {pais[1 - i] for i in (0, 1) if pais[i] in tem}
    return tuple(out)


@G.em('obra.pesos', ordem=60)
def _pesos(pesos, E, o, it):
    quem = (o or {}).get('quem') or it.get('feito_por'); w = pesos_de({k: essencia_do_efeito(k) for k in pesos}, _fontes(it), _gosto(E, quem, it), _par(E, quem, o, it))
    return None if w is None else {k: pesos[k] * w[k] for k in pesos}


def chance(it, e, n, cabem, fontes, r, vezes=300):
    """a chance de sair ao menos um efeito da essência e em n sorteios sem repetir (conta por ensaio, com dado à parte: `r`)"""
    da = {k: essencia_do_efeito(k) for k in cabem}; foi = 0
    if e not in da.values(): return 0.0
    for _ in range(vezes):
        L = dict(da)
        for _ in range(min(n, len(da))):
            w = pesos_de(L, fontes) or {k: 1.0 for k in L}; k = r.choices(list(w), list(w.values()))[0]
            if L.pop(k) == e: foi += 1; break
    return foi / vezes


def _da_obra(E, o):
    """a peça que esta obra faria, só para a conta do que puxa: (o item de faz de conta, {essência: de onde}). Lê a matéria de nome posta na obra, e o núcleo escolhido"""
    import oficio
    it = dict({k: v for k, v in (o.get('peca') or {}).items() if k in ('tipo', 'familia', 'material', 'forma', 'oficio')}, cat=o.get('cat') or 0, efeitos=[], efeitos_livres=1); de = {}
    for b in o.get('materia') or {}:
        m = ES._material(str(b).partition(':')[0]) or ES._material(b)
        if m and m['essencia'] not in de.values(): it.setdefault('materia_de', b if ES._material(b) else str(b).partition(':')[0]); de[m['essencia']] = 'matéria'; break
    nu = _it(E, o.get('nucleo')) if o.get('nucleo') else None
    if nu:
        it.update(nucleo_de=nu.get('de'), nucleo_cat=nu.get('cat'), **({'nucleo_essencia': nu['nucleo_essencia']} if nu.get('nucleo_essencia') else {}))
        for e, _, w in ES.da_peca({k: v for k, v in it.items() if k != 'materia_de'}): de.setdefault(e, w)
    return it, de, (oficio.efeitos_que_cabem(it) if it.get('tipo') in PECAS + ('ferramenta',) else [])


@G.em('obra.mostra', ordem=60)
def _mostra_obra(E, pid, o):
    if o.get('tipo') != 'forjar' or not (o.get('cat') or 0) > 0: return []
    import caderno, tabelas_oficio as O
    it, de, cabem = _da_obra(E, o)
    if not de or not cabem: return []
    n = max(1, min(it['cat'], len(cabem))); fs = _fontes(it); da = {k: essencia_do_efeito(k) for k in cabem}
    if pesos_de(da, fs) is None: return ['a matéria se cala no sorteio: nada do que cabe nesta peça é da natureza dela']
    p = E['gente'][pid]; L = []
    for e in de:
        if not caderno.sabe(p, f'ess/{e}'): L.append('o ferro parece querer alguma coisa: ?'); continue
        c = chance(it, e, n, cabem, fs, estado.sorte_fixa(E, f"puxa|{pid}|{e}|{it['cat']}|{it.get('tipo')}"))
        L.append(f"puxa para {ES.nome(e)}: perto de 1 em {max(1, round(1 / c))} de sair um efeito dela" if c > 0 else f"puxa para {ES.nome(e)}, mas nada dela cabe aqui: só os vizinhos ficam mais perto")
    return list(dict.fromkeys(L))


# ==================== A OBRA QUE FECHA: o nome, o decreto, a mão da ferramenta ====================
def _livres(E):
    """os poderes de nome sem dono (os soltos há menos de 28 dias ainda não pousaram)"""
    oc = _oc(E); return [k for k in X.SINGULARES if oc.get(f'singular/{k}') is None and (oc.get(f'solto/{k}') is None or _dia(E) - oc[f'solto/{k}'] >= X.SOLTO)]


def _tira(E, chave, tab, ks, it):
    """um poder da lista, puxado pela essência da peça (sorte fixa: a mesma peça, o mesmo poder)"""
    w = pesos_de({k: tab[k]['ess'] for k in ks}, _fontes(it)); return estado.sorte_fixa(E, chave).choices(ks, [w[k] for k in ks] if w else None)[0]


def nasce_ef(E, iid, it, entrada=False):
    """a Única ganha o poder dela (ou nasce calada); a Lendária sem lenda, o decreto: os efeitos (nada, se já tem ou não é peça disto)"""
    r = _r(E, iid)
    if it.get('tipo') not in PECAS: return []
    if it['cat'] == 4 and not r.get('sing') and not r.get('calada'):
        ks = _livres(E)
        if not ks: return [_p(E, iid, 'calada', True)]
        k = _tira(E, f'singular|{iid}', X.SINGULARES, ks, it); return [_m(f'singular/{k}', iid), _m(f'solto/{k}', None), _p(E, iid, 'sing', k)] + ([] if entrada else _desperta(E, f'nasce/{iid}', 'nasce'))
    if it['cat'] == 5 and not r.get('dec') and not _lenda(it) and iid not in (SEG.get('sem_decreto') or ()): return [_p(E, iid, 'dec', _tira(E, f'decreto|{iid}', X.DECRETOS, list(X.DECRETOS), it))]
    return []


def _cats_feitas(E, pid):
    """as categorias que esta mão já fez (a conta começa do que ele já tem com o nome dele, para a primeira de verdade ser a primeira)"""
    m = _oc(E).get(f'mao/{pid}')
    if isinstance(m, list): return m
    nome = _nm(E, pid); return sorted({it['cat'] for it in E['itens']['itens'].values() if it.get('feito_por') == pid or any(f'{nome} forjou' in str(h) for h in (it.get('historia') or [])[:2])})


@G.em('obra.fechou', ordem=60)
def _fechou(E, pid, iid, o):
    L = []; p = E['gente'][pid]; it = _it(E, iid) if iid else None; lid = p['lugar']
    if o.get('tipo') == 'forjar' and it and o.get('fim') in ('acertou', 'abaixo', 'maldita'):
        ef = nasce_ef(E, iid, it)
        if ef:
            _aplica(E, 'variedade', ef, lid, [pid], f"(segredo do Mestre) a marca de {it['nome']}"); r = _r(E, iid)
            if r.get('sing'): L.append(f"{it['nome']} espera um nome: `reacoes.py nome {iid} \"O NOME\"`. O que ela faz: ?")
            elif r.get('calada'): L.append(f"{it['nome']} saiu bonita e calada: há nela um lugar vazio.")
            elif r.get('dec'): d = X.DECRETOS[r['dec']]; L.append(f"{it['nome']} traz um decreto: {d['nome']} ({d['faz']}; 1 ação, uma vez por dia, {X.DEC_RODADAS} rodadas, para os dois lados: `chamar decreto`)")
        m = it.get('materia_de') if not o.get('materia_segue') else None
        if m and ES._material(m):                           # três peças da mesma matéria escrevem a página do que ela chama
            c = dict(_oc(E).get(f'chama/{pid}') or {}); c[m] = c.get(m, 0) + 1; import caderno; e = ES._material(m)['essencia']; ef = [_m(f'chama/{pid}', c)]
            if c[m] == 3: q = caderno.aprende(E, pid, f'ess/{e}', f'{ES.nome(e)}: três peças da mesma matéria, e o fogo deu para o mesmo lado: ela puxa o sorteio'); ef += q; L += ['O caderno: a terceira peça desta matéria, e o fogo puxou para o mesmo lado. Agora ele sabe para onde ela puxa.'] if q else []
            _aplica(E, 'variedade', ef, lid, [pid], f'(segredo do Mestre) a conta da matéria')
        feitas = _cats_feitas(E, pid)
        if _oc(E).get(f'mao/{pid}') is None: feitas = [c for c in feitas if c != it['cat'] or any(x is not it and x['cat'] == it['cat'] and (x.get('feito_por') == pid or f'{_nm(E, pid)} forjou' in str((x.get('historia') or [''])[0])) for x in E['itens']['itens'].values())]
        if it['cat'] not in feitas:
            _aplica(E, 'variedade', [_m(f'mao/{pid}', sorted(set(feitas) | {it['cat']}))], lid, [pid], '(segredo do Mestre) a mão que fez a primeira')
            t = _ferramenta(E, pid, o.get('oficio'))
            if t and it['cat'] >= 2: import tabelas as T; L += _nova_lembranca(E, pid, t['id'], 'a_obra', T.CATS[it['cat']])
    if o.get('fim') == 'perdeu':
        t = _ferramenta(E, pid, o.get('oficio'), 'a_obra')
        if t and _pode(E, t['id'], 'obra', X.MES):
            v = {b: int(q) // 2 for b, q in (o.get('materia') or {}).items() if isinstance(q, (int, float)) and int(q) // 2 > 0}
            if v:
                _aplica(E, 'variedade', [['pessoa', pid, 'carga.' + b, 'soma', q] for b, q in v.items()] + [_p(E, t['id'], 'u_obra', _dia(E))], lid, [pid], f"{t['nome']} salva metade da matéria da obra perdida")
                L.append(f"{t['nome']} lembra desta mão: metade da matéria se salva ({', '.join(f'{q} de {estado.nome_bem(b)}' for b, q in v.items())}).")
    return L


def _ferramenta(E, pid, of, k=None):
    """a ferramenta em uso no ofício que pode lembrar (ou a que lembra k)"""
    import oficio
    for x in oficio.ferramentas(E, pid, of or 'forja').values():
        if x and x[1]['cat'] in X.LEMBRAM and (k is None or (_r(E, x[0]).get('lembra') or {}).get('k') == k): return x[1]


# ==================== A LEMBRANÇA ====================
def _diz_l(E, L): d = X.LEMBRANCAS[L['k']]; return f"{d['nome']} de {L.get('diz') or L.get('com')}" if L.get('com') else d['nome']


def lembra_ef(E, pid, iid, k, com, diz=None):
    """a peça viveu uma coisa: (efeitos, linha). Vazia, guarda; com outra, a do jogador pergunta e a de quem é do mundo escolhe sozinha"""
    it = _it(E, iid); r = _r(E, iid); novo = dict(k=k, com=com, dia=_dia(E), **({'diz': diz} if diz else {})); d = X.LEMBRANCAS[k]; velho = r.get('lembra')
    if not it or (velho and velho['k'] == k and velho.get('com') == com) or (r.get('lembra_novo') or {}).get('k') == k: return [], ''
    if not velho: return [_p(E, iid, 'lembra', novo)], f"{it['nome']} passou a lembrar: {_diz_l(E, novo)}. {d['faz'][0].upper() + d['faz'][1:]}; {d['cobra']}."
    if E['gente'][pid].get('jogador'): return [_p(E, iid, 'lembra_novo', novo)], f"PERGUNTA: {it['nome']} viveu outra coisa ({_diz_l(E, novo)}: {d['faz']}; {d['cobra']}). Guardar esta e esquecer {_diz_l(E, velho)}? `reacoes.py lembra {iid} sim|nao` (sem resposta em 3 dias, fica a velha)"
    return ([_p(E, iid, 'lembra', novo)] if estado.sorte_fixa(E, f'lembra|{iid}|{k}|{_dia(E)}').random() < 0.5 else []), ''


def _nova_lembranca(E, pid, iid, k, com, diz=None):
    ef, t = lembra_ef(E, pid, iid, k, com, diz)
    if ef: _aplica(E, 'variedade', ef, _lid(E, pid), [pid], f"{_it(E, iid)['nome']} guarda uma lembrança")
    return [t] if t else []


def _qual(E, pid, k, arma=None):
    """a peça em uso em que esta lembrança pega: o tipo dela primeiro, depois qualquer Rara ou Única em uso"""
    L = [x for x in _usa(E, pid) if x['cat'] in X.LEMBRAM and _inteira(x)]; t = X.LEMBRANCAS[k]['peca']
    return next((x for x in L if x['id'] == arma), None) or next((x for x in L if x['tipo'] == t), None) or (L[0] if L and k != 'o_bicho' else None)


# ==================== DO MUNDO PARA A LUTA ====================
@G.em('ficha.gente', ordem=60)
def _leva(E, p, F):
    pid = F.get('id'); mv = {}; oc = _oc(E)
    for it in _usa(E, pid):
        iid = it['id']; r = _r(E, iid)
        if not r: continue
        if (r.get('dorme') or -1) > _dia(E):                # a peça que dorme: sem efeito nenhum, na cópia que vai à luta
            q = F['equip']; [x.update(efeitos=[]) for x in [q.get('arma'), q.get('arma2'), q.get('escudo'), q.get('foco'), q.get('amuleto'), *q.get('armaduras', [])] if x and x.get('id') == iid]; continue
        if not _inteira(it): continue
        if r.get('lembra'): mv.setdefault('lembra', {})[r['lembra']['k']] = dict(iid=iid, com=r['lembra'].get('com'), nome=it['nome'])
        if r.get('dec') and r.get('u_dec') != _dia(E): mv.setdefault('dec', []).append(dict(iid=iid, k=r['dec'], cat=it['cat'], nome=it['nome']))
        if r.get('poupa') and r.get('sing') == 'poupa' and r.get('nome'): mv.setdefault('poupa', {})[iid] = r['poupa']
        if r.get('sing') in ('testemunha', 'aponta') and r.get('nome'): mv.setdefault('prova', []).append(iid)
        if r.get('sing') == 'guarda_luto' and r.get('nome') and not _festa(E, p['lugar']): mv['vela'] = iid
        if r.get('sing') == 'guarda_luto' and r.get('nome') and _festa(E, p['lugar']):
            for k in ('arma', 'arma2', 'escudo', 'foco'):
                if (F['equip'].get(k) or {}).get('id') == iid: F['equip'][k] = None; mv['nao_sai'] = it['nome']
        if r.get('sing') == 'herda' and r.get('nome') and r.get('u_herda') != _dia(E):
            h = _herda(E, iid)
            if h and h[0] not in (F.get('habilidades') or {}): F.setdefault('habilidades', {})[h[0]] = copy.deepcopy(h[1]); mv['herda'] = dict(iid=iid, k=h[0], de=h[2])
    if velado(E, pid): mv['velado'] = True
    if mv: F['mv'] = mv


def _festa(E, lid):
    """há festa hoje neste lugar? (o casamento, que a notícia do dia conta)"""
    return any(n.get('dia') == _dia(E) and n.get('onde') == lid and 'casamento' in (n.get('tags') or ()) for n in list(((E['mundo'].get('noticias')) or {}).values())[-12:])


def _herda(E, iid):
    """a melhor técnica do último dono morto da peça: (chave, registro, nome dele), ou None. A peça que veio de um morto de antes do mundo traz a dela escrita (tabelas_segredo)"""
    import tabelas_habilidades as H
    r = _r(E, iid); q = E['gente'].get(r.get('morto')) or {}; L = [(x.get('grau') or 0, k, x) for k, x in (q.get('habilidades') or {}).items() if isinstance(x, dict) and H.HABILIDADES.get(k, {}).get('campo') == 'batalhar' and H.HABILIDADES[k].get('tipo') == 'ativa']
    if L: g, k, x = max(L, key=lambda y: (y[0], y[1])); return k, dict(grau=g, marcas=0, origem=x.get('origem', 'C'), desde=_dia(E), dia_grau=None, feitos=[]), q['nome']
    k = r.get('tecnica'); return (k, dict(grau=2, marcas=0, origem='C', desde=_dia(E), dia_grau=None, feitos=[]), 'quem a levava') if k in H.HABILIDADES else None


# ==================== O DECRETO (S['mv']['dec']) ====================
def _mv(S): return S.setdefault('mv', {})
def _dec(S): d = (S.get('mv') or {}).get('dec'); return d if d and d['ate'] >= S['r'] else None
def decreto(S): return (_dec(S) or {}).get('k')
def vive(S, e): return decreto(S) == 'ninguem_morre'
def so_aco(S): return decreto(S) == 'so_aco'
def _gente(f): return not f.get('bicho')


def _acha(f, iid): return next((d for d in (f.get('mv') or {}).get('dec') or [] if d['iid'] == iid), None)


def dita(S, f, iid=None):
    """o decreto sai: True se saiu (ou se dois iguais se calaram)"""
    import luta as L
    ds = (f.get('mv') or {}).get('dec') or []; d = _acha(f, iid) if iid else ds[0] if ds else None
    if not d: return False
    f['mv']['dec'] = [x for x in ds if x is not d]; f['mv'].setdefault('ditou', []).append(d['iid']); x = X.DECRETOS[d['k']]; v = _dec(S)
    L.diz(S, f"  {f['nome']} ergue {d['nome']} e dita: {x['nome'].upper()} ({x['faz']}; {X.DEC_RODADAS} rodadas, para os dois lados)")
    if v and v['cat'] > d['cat']: L.diz(S, f"    o decreto de {v['de']} é de aço maior: este não pega"); return True
    if v:
        _acaba(S, 'outro decreto caiu em cima')
        if v['cat'] == d['cat']: L.diz(S, '    dois decretos do mesmo aço: os dois caem'); return True
    _mv(S)['dec'] = dict(k=d['k'], cat=d['cat'], de=f['nome'], iid=d['iid'], ate=S['r'] + X.DEC_RODADAS - 1, nome=x['nome']); _comeca(S, d['k'], f); L._para(S, f, f"{f['nome']} ditou {x['nome']}")
    return True


def _comeca(S, k, dono):
    """o que muda no campo na hora em que a lei cai"""
    import luta as L
    if k in ('ninguem_foge', 'pe_no_chao'):
        for o in L.de_pe(S):
            if o.get('bicho') and o['moral'] != 'firme': o['mv_moral'] = o['moral']; o['moral'] = 'firme'      # o bicho não corre: acuado, luta
    elif k == 'ninguem_morre':
        for o in S['L']:
            if o['estado'] == 'caido': _firma(o)
    elif k == 'meio_dia':
        _mv(S)['vista'] = {o['nome']: copy.deepcopy({c: o.get(c) for c in ('hab', 'unicas', 'feiticos', 'fases', 'sopro', 'carga', 'elixires', 'encantos', 'classe', 'lenda', 'dons', 'fxv') if o.get(c)}) for o in S['L']}
        for o in L.de_pe(S): o.pop('uni_some', None)
        if not S.get('quieto'):
            for o in L.de_pe(S, L.outro(dono['lado'])):
                t = _traz(o)
                if t: L.diz(S, f"    à luz do meio-dia, {o['nome']} não esconde nada: {t}")
    elif k == 'sem_ordem': _cala_ordens(S)


def _traz(o):
    """o que este lutador traz e não disse, em palavras curtas"""
    import habilidade, magia; out = []
    try: out += [habilidade.nome(k) for k in o.get('hab') or {}]
    except KeyError: pass
    out += [magia.nome(k) for k in (o.get('feiticos') or [])[:6]]
    if o.get('sopro'): out.append('o sopro')
    return ', '.join(out[:9])


def _firma(e): e['morte'] = [3, 0]; e['sangra'] = None; e['filetes'] = []; e['veneno'] = None


def _acaba(S, porque=''):
    """a lei cai: o que ela prendeu volta a ser como era"""
    import luta as L
    d = _mv(S).pop('dec', None)
    if not d: return
    for o in S['L']:
        if 'mv_moral' in o: o['moral'] = o.pop('mv_moral')
    g = _mv(S).pop('guardado', None)
    if g:
        for n, q in g['guarda'].items():
            o = L.por_nome(S, n)
            if o and not o.get('guarda'): o['guarda'] = q
        for n, q in g['ordens'].items(): S['ordens'].setdefault(n, q)
    _mv(S).pop('par', None); L.diz(S, f"  {d['nome']} acaba{f' ({porque})' if porque else ''}")


def _confere(S):
    """o dono caiu, fugiu, rendeu-se ou largou a peça: a lei cai; por vontade dele, a peça dorme"""
    import luta as L
    d = (S.get('mv') or {}).get('dec')
    if not d: return
    f = L.por_nome(S, d['de']); arma = f and (f.get('arma') or {}).get('item'); larga = f and f.get('sem_arma') and (S['itens'].get(arma) or {}).get('id') == d['iid']
    if f and f['estado'] == 'pe' and not larga: return
    if not f or f['estado'] in ('fugiu', 'rendido', 'saiu') or larga:
        _mv(S).setdefault('dorme', []).append(d['iid']); _acaba(S, f"{d['de']} {'largou a peça' if larga else 'deixou o que ditou'}: ela dorme {X.DEC_DORME} dias")
    else: _acaba(S, f"{d['de']} caiu")


# ==================== OS PONTOS DA LUTA ====================
@G.em('luta.abre', ordem=60)
def _abre(S):
    import luta as L
    for f in S['L']:
        mv = f.get('mv') or {}; b = (mv.get('lembra') or {}).get('o_bicho')
        if mv.get('nao_sai'): L.diz(S, f"  há festa hoje: {mv['nao_sai']} não sai da bainha")
        if b and any(o.get('bicho') == b['com'] for o in L.inimigos(S, f)):
            import tabelas_bichos as TB; esp = TB.ESPECIES.get(b['com']) or {}; mv['viu_bicho'] = b['com']
            L.diz(S, f"  {b['nome']} conhece o cheiro: {esp.get('nome', b['com'])}: {_diz_bicho(b['com'])}. Ela também o conhece, e vai primeiro nele")


def _diz_bicho(esp):
    """o que o bicho traz e o que o vence, do que o motor sabe dele (e a fraqueza, quando a área 3 a der)"""
    import tabelas_bichos as TB; e = TB.ESPECIES.get(esp) or {}; t = ', '.join(e.get('tracos') or []) or 'nada fora do comum'
    try: import tabelas_feras as TF; q = (getattr(TF, 'FRAQUEZA', None) or {}).get(esp); q = q if isinstance(q, str) else ''
    except ModuleNotFoundError as x:
        if x.name != 'tabelas_feras': raise
        q = ''
    return f"traz {t}" + (f"; {e['sabe']}" if e.get('sabe') else '') + (f'; teme {q}' if q else '')


@G.em('luta.turno', ordem=60)
def _turno(S, f):
    _confere(S)
    if f.get('guarda'): f['mv_re'] = f['reac']
    if decreto(S) == 'sem_ordem': _cala_ordens(S)           # a ordem dada depois de ditada a lei também espera


def _cabeca(S): return next((o['nome'] for o in S['L'] if o['lado'] == 'A' and o.get('controla')), None)


def _cala_ordens(S):
    """Cada Um Sabe de Si: as ordens (menos as de quem o jogador é, e as do dono) e as guardas saem, e ficam guardadas até a lei cair"""
    cab = _cabeca(S); d = _mv(S)['dec']['de']; g = _mv(S).setdefault('guardado', dict(ordens={}, guarda={}))
    for o in S['L']:
        if o.get('guarda'): g['guarda'][o['nome']] = o['guarda']; o['guarda'] = None
        if o['nome'] not in (cab, d) and o['nome'] in S['ordens']: g['ordens'][o['nome']] = S['ordens'].pop(o['nome'])


@G.em('luta.fecha_rodada', ordem=60)
def _fecha(S):
    import luta as L
    _confere(S); d = _dec(S)
    if d and d['k'] in ('ninguem_foge', 'pe_no_chao'):      # quem já ia longe com ordem de recuar não sai enquanto a lei vale
        for f in L.de_pe(S):
            o = S['ordens'].get(f['nome'])
            if o and o.get('acao') == 'recuar': o['acao'] = 'segurar'; L.diz(S, f"  {f['nome']} não sai da luta: {d['nome']}")
    for f in S['L']:                                        # quem o derrubou reconhece a peça: nada dele o assusta mais
        for q in L.inimigos(S, f):
            c = ((q.get('mv') or {}).get('lembra') or {}).get('a_queda')
            if c and c.get('com') in (f.get('id'), f['nome']) and f.get('medo_fontes'): f['medo_fontes'] = {k: v for k, v in f['medo_fontes'].items() if not k.endswith(q['nome'])}
    if d and S['r'] >= d['ate']: _acaba(S)


@G.em('luta.caiu', ordem=60)
def _caiu(S, e):
    import luta as L
    if decreto(S) == 'ninguem_morre' and not L.tem(e, 'sem vida'):
        if e['estado'] == 'morto': e['estado'] = 'caido'; L.diz(S, f"    ninguém morre aqui: {e['nome']} fica no chão, e respira")      # (o golpe maciço; quem consulta `vive` antes nem chega aqui)
        _firma(e)
    if e['estado'] == 'caido': e['mv_caiu'] = e.get('agressor') or True
    a = L.por_nome(S, e.get('agressor') or '')
    if a and a is not e and a['lado'] != e['lado'] and e.get('bicho') and not e.get('mv_conta'): e['mv_conta'] = 1; b = a.setdefault('mv_bichos', {}); b[e['bicho']] = b.get(e['bicho'], 0) + 1
    _confere(S)


@G.em('luta.quebra', ordem=60)
def _quebra(S, f, rende):
    import luta as L
    if decreto(S) in ('ninguem_foge', 'pe_no_chao') and not rende: L.diz(S, f"    {f['nome']} quebra, e não tem como correr ({_dec(S)['nome']}): fica ACUADO"); return 'fica'
    if not rende and _gente(f) and not f.get('id') and f['pv'] < f['pvmax'] * X.VERGONHA_PV and any('a_vergonha' in ((o.get('mv') or {}).get('lembra') or {}) for o in L.inimigos(S, f)):
        L.diz(S, f"    {f['nome']} vê a mancha no aço, e larga o dele"); return 'rende'


@G.em('luta.recusa', ordem=60)
def _recusa(S, f, ac):
    d = _dec(S)
    if not d or not ac: return None
    k, a = d['k'], ac[0]
    if a == 'fugir' and k in ('ninguem_foge', 'pe_no_chao'): return f"{d['nome']}: ninguém sai daqui até a rodada {d['ate']}"
    if k == 'so_aco' and a == 'bebe': return f"{d['nome']}: elixir nenhum faz efeito até a rodada {d['ate']}"
    if k == 'so_aco' and a == 'lanca': return f"{d['nome']}: feitiço nenhum sai até a rodada {d['ate']}"
    if k == 'pe_no_chao' and a == 'anda': return f"{d['nome']}: ninguém muda de casa até a rodada {d['ate']}"
    if k == 'sem_ordem' and (a in ('animar', 'dobrar') or a == 'hab' and len(ac) > 1 and ac[1] in X.BRADOS): return f"{d['nome']}: ninguém ouve voz de comando até a rodada {d['ate']}"


def _salta(k):
    import tabelas_magia as TM; return (TM.FEITICOS.get(k) or {}).get('tipo') == 'salto'


@G.em('luta.vai_lancar', ordem=60)
def _vai_lancar(S, f, k, alvo):
    d = _dec(S)
    if d and (d['k'] == 'so_aco' or d['k'] in ('ninguem_foge', 'pe_no_chao') and _salta(k)): return f"{d['nome']} vale até a rodada {d['ate']}"


@G.em('luta.barra', ordem=60)
def _barra(S, f, nx):
    d = _dec(S)
    if not d: return False
    if d['k'] == 'pe_no_chao': return True
    if d['k'] != 'ninguem_foge': return False
    import luta as L, tabelas as T
    ini = L.inimigos(S, f); return bool(ini) and min(abs(nx - e['x']) for e in ini) >= T.RETIRADA - 1 > min(L.dist(f, e) for e in ini) - 1


@G.em('luta.dano', ordem=60)
def _dano(dano, S, a, e, w):
    iid = (S['itens'].get(w.get('item')) or {}).get('id'); q = ((a.get('mv') or {}).get('poupa') or {}).get(iid)
    if q and q in (e.get('id'), e['nome']):
        import luta as L; a['mv'].setdefault('viu', []).append(iid) if iid not in a['mv'].get('viu', []) else None
        L.diz(S, f"    o fio para a um dedo de {e['nome']}: esta peça não o fere"); return 0
    if decreto(S) == 'um_por_um' and a['lado'] != e['lado']:
        P = _mv(S).setdefault('par', {})
        if a['nome'] not in P and e['nome'] not in P: P[a['nome']] = e['nome']; P[e['nome']] = a['nome']
        if P.get(a['nome']) != e['nome']: return int(dano * X.FORA_DO_PAR)


@G.em('luta.golpeou', ordem=60)
def _golpeou(S, a, e, w, dano, parte):
    import luta as L
    if dano > 0 and e.get('guarda') and e['reac'] < e.get('mv_re', e['reacoes']):      # gastou a reação e está colado em quem guarda: o golpe era do outro
        o = L.por_nome(S, e['guarda'])
        if o and o['estado'] == 'pe' and o.get('id') and L.dist(o, e) <= 1: e['mv_ombro'] = o['id']
    if e.get('guarda'): e['mv_re'] = e['reac']
    iid = (S['itens'].get(w.get('item')) or {}).get('id')
    if dano > 0 and iid in ((a.get('mv') or {}).get('prova') or ()): a['mv'].setdefault('sangue', {})[iid] = dict(nome=e['nome'], id=e.get('id'))
    if decreto(S) == 'quem_fere_sangra' and dano > 0 and a is not e and a['estado'] == 'pe':
        q = int(dano * X.SANGRA); q = min(q, a['pv'] - 1) if S['fim'] or not L.inimigos(S, a) else q      # o golpe que acaba a luta não derruba também quem o deu
        if q > 0:
            a['pv'] -= q; S['dano_r'] += q / a['pvmax']; L.diz(S, f"    quem fere sangra: {q} em {a['nome']} ({max(a['pv'], 0)}/{a['pvmax']})")
            if a['pv'] <= 0: L._cai(S, a, 0)


@G.em('luta.esconde', ordem=60)
def _esconde(X_, f):
    v = ((X_.get('mv') or {}).get('vista') or {}).get(f['nome'])
    if v: f.update(copy.deepcopy(v))                        # foi ditado o meio-dia: o que ele trazia, viu-se
    elif (f.get('mv') or {}).get('dec'): f['mv'] = {k: x for k, x in f['mv'].items() if k != 'dec'}


@G.em('luta.alvo', ordem=60)
def _alvo(S, f, limpos):
    if f.get('bicho'): return next((x for x in limpos if (((x[0].get('mv') or {}).get('lembra') or {}).get('o_bicho') or {}).get('com') == f['bicho']), None)
    P = _mv(S).get('par') if decreto(S) == 'um_por_um' else None
    if P is not None: return next((x for x in limpos if P.get(f['nome']) == x[0]['nome']), None) or (None if f['nome'] in P else next((x for x in limpos if x[0]['nome'] not in P), None))      # o que ainda não tem par procura quem não tem


# ---------- a ordem, a ação e o robô
def _chao(S, f):
    """pode sair pelo chão agora? O porquê de não, ou None"""
    import luta as L
    if 'a_queda' not in ((f.get('mv') or {}).get('lembra') or {}): return 'nenhuma peça dele lembra do chão'
    if f.get('mv_chao'): return 'já usou o chão nesta luta'
    if f['pv'] >= f['pvmax'] * X.QUEDA['pv']: return 'só abaixo de um quarto do PV'
    if f['chao'] or L._nao_anda(S, f): return 'não tem como andar agora'
    if not L._livre(S, f, f['x'] - L.frente(f), False): return 'não há casa atrás'


@G.em('luta.ordem', ordem=45)
def _ordem(S, f, txt):
    pal = txt.lower().split(); d = _dec(S)
    if d and d['k'] == 'sem_ordem' and f['nome'] != d['de'] and f['nome'] != _cabeca(S): sys.exit(f"{d['nome']}: {f['nome']} não ouve ordem até a rodada {d['ate']}")
    if pal[:1] != ['chamar'] or len(pal) < 2: return None
    if pal[1] == 'decreto':
        ds = (f.get('mv') or {}).get('dec') or []; quer = ' '.join(pal[2:])
        if not ds: sys.exit(f"{f['nome']} não tem decreto para ditar hoje")
        x = next((y for y in ds if quer and (quer in X.DECRETOS[y['k']]['nome'].lower() or quer in y['nome'].lower())), ds[0] if not quer else None)
        if not x: sys.exit(f"não há esse decreto. O que ele pode ditar: {', '.join(X.DECRETOS[y['k']]['nome'] for y in ds)}")
        S['ordens'][f['nome']] = dict(acao='var', ac=['decreto', x['iid']], diz='chamar decreto'); return ''
    if pal[1] in ('chão', 'chao'):
        q = _chao(S, f)
        if q: sys.exit(q)
        S['ordens'][f['nome']] = dict(acao='var', ac=['chao'], diz='chamar chão'); return ''


@G.em('luta.acao', ordem=60)
def _acao(S, f, ac):
    import luta as L
    if ac[0] == 'decreto':
        if not dita(S, f, ac[1] if len(ac) > 1 else None): L.diz(S, f"  {f['nome']} não tem o que ditar"); f['resguardo'] = True
        return True
    if ac[0] == 'chao':
        q = _chao(S, f)
        if q: L.diz(S, f"  {f['nome']} não sai pelo chão: {q}"); return True
        f['mv_chao'] = True; dx = -L.frente(f); n = 0
        for _ in range(X.QUEDA['casas']):
            if L._livre(S, f, f['x'] + dx, False) != 'sim': break
            de = f['x']; f['x'] += dx; n += 1
            if L._pisou(S, f, de, f['nome']): break
        L.diz(S, f"  {f['nome']} já conhece este chão: rola {n} casa{'s' if n != 1 else ''} para trás, e ninguém o pega na saída"); return True
    return False


def quer(S, f, k):
    """o robô ditaria isto agora? (a regra curta de quem é do mundo: só quando a lei o ajuda mais do que ao outro lado)"""
    import luta as L
    D, M = L.inimigos(S, f), L.de_pe(S, f['lado']); lan = lambda Q: any(o.get('feiticos') and (o.get('mana') or 0) > 0 for o in Q); saude = lambda Q: sum(o['pv'] for o in Q) / max(1, sum(o['pvmax'] for o in Q))
    if not D: return False
    perto = min(L.dist(f, e) for e in D); w = L.arma_de(S, f)
    return {'ninguem_foge': any(o['abalado'] for o in D) and f['pv'] > f['pvmax'] * 0.5 and saude(M) > saude(D),
            'so_aco': lan(D) and not lan(M),
            'um_por_um': len(D) > len(M) and perto <= 2,
            'ninguem_morre': any(o['estado'] == 'caido' and max(o['morte']) < 3 for o in S['L'] if o['lado'] == f['lado']) or len(M) > 1 and f['pv'] < f['pvmax'] * 0.3,
            'meio_dia': any(o.get('uni_some') for o in S['L'] if o['lado'] != f['lado']),
            'sem_ordem': sum(1 for o in D if o.get('guarda') or o.get('lider')) >= 1 and len(D) >= 3 and not any(o.get('guarda') for o in M),
            'pe_no_chao': bool(w.get('distancia')) and perto >= 3 and not any(L.arma_de(S, o).get('distancia') or o.get('feiticos') for o in D),
            'quem_fere_sangra': len(D) >= len(M) + 2 and perto <= 2 and saude(M) >= 0.5}.get(k, False)


@G.em('luta.decide', ordem=60)
def _decide(S, f, pagou):
    import luta as L
    mv = f.get('mv') or {}
    if mv.get('dec') and not _dec(S) and f['estado'] == 'pe':
        d = next((x for x in mv['dec'] if quer(S, f, x['k'])), None)
        if d: return ('decreto', d['iid'])
    if (mv.get('lembra') or {}).get('a_queda') and not f.get('mv_chao') and any(L.dist(f, e) <= 1 for e in L.inimigos(S, f)) and _chao(S, f) is None and L.arma_de(S, f).get('alcance', 1) >= 2: return ('chao',)      # só quem bate de longe ganha com a distância
    d = _dec(S)
    if d and d['k'] == 'so_aco' and f.get('feiticos') and not f.get('bicho'):      # quem lança bate, chega perto ou guarda o fôlego
        w = L.arma_de(S, f); al = L.alvos(S, f, w)
        if al and f['fol'] > 0: return ('golpe', min(al, key=lambda x: x[0]['pv'] / x[0]['pvmax'])[0])
        return ('folego',)
    if d and d['k'] == 'pe_no_chao' and not L.alvos(S, f, L.arma_de(S, f)) and not f.get('feiticos'): return ('folego',)


@G.em('luta.opcoes', ordem=60)
def _opcoes(S, f):
    out = []
    for d in (f.get('mv') or {}).get('dec') or []:
        x = X.DECRETOS[d['k']]; out.append(dict(k='decreto', nome=x['nome'], ordem='chamar decreto' + (f" {x['nome'].lower()}" if len(f['mv']['dec']) > 1 else ''), faz=f"{x['faz']}; {X.DEC_RODADAS} rodadas, para os dois lados", preco='1 ação, uma vez por dia; fugir dela a faz dormir 28 dias', pode=True, porque=''))
    if 'a_queda' in ((f.get('mv') or {}).get('lembra') or {}) and not f.get('mv_chao') and f['pv'] < f['pvmax'] * X.QUEDA['pv']:
        q = _chao(S, f); out.append(dict(k='chao', nome='o chão que ele conhece', ordem='chamar chão', faz=f"recua até {X.QUEDA['casas']} casas sem golpe livre", preco='1 ação, uma vez por luta', pode=q is None, porque=q or ''))
    return out


@G.em('luta.lugar', ordem=60)
def _lugar(S): d = _dec(S); return [f"DECRETO: {d['nome']}, de {d['de']}, até a rodada {d['ate']}"] if d else []


@G.em('luta.linha', ordem=60)
def _linha(S, f): p = (_mv(S).get('par') or {}).get(f['nome']) if decreto(S) == 'um_por_um' else None; return [f'par: {p}'] if p else []


@G.em('luta.ato', ordem=60)
def _ato(S, f, ac): return ('vai ditar uma lei', 'vão ditar uma lei') if ac[0] == 'decreto' else ('vai rolar para trás', 'vão rolar para trás') if ac[0] == 'chao' else None


# ==================== DA LUTA PARA O MUNDO ====================
@G.em('luta.volta', ordem=60)
def _volta(E, S, f, pid, ja):
    ef = []; mv = f.get('mv') or {}; hoje = _dia(E); L = f.setdefault('mv_diz', []); lid = E['gente'][pid].get('lugar'); vivo = f['estado'] != 'morto'
    if E['gente'][pid]['estado'] != 'vivo': return []
    for iid in mv.get('ditou') or []: ef.append(_p(E, iid, 'u_dec', hoje))
    for iid in (S.get('mv') or {}).get('dorme') or []:
        if iid in (mv.get('ditou') or []) and iid in E['itens']['itens']: ef.append(_p(E, iid, 'dorme', hoje + X.DEC_DORME)); L.append(f"{_it(E, iid)['nome']} dorme até o Dia {hoje + X.DEC_DORME}: ele largou o que ditou.")
    for iid, q in (mv.get('sangue') or {}).items():
        ef.append(_p(E, iid, 'provou', dict(q, dia=hoje, onde=lid)))
        if not _r(E, iid).get('visto'): ef.append(_p(E, iid, 'visto', True)); L.append(_revela_txt(E, iid))
    for iid in mv.get('viu') or []:
        if not _r(E, iid).get('visto'): ef.append(_p(E, iid, 'visto', True)); L.append(_revela_txt(E, iid))
    h = mv.get('herda')
    if h and (f.get('hab_usos') or {}).get(h['k']):
        ef += [_p(E, h['iid'], 'u_herda', hoje), ['pessoa', pid, 'cansaco', 'soma', 1]]; L.append(f"Hoje ele sonha com {h['de']}: acorda mais cansado (+1).")
        if not _r(E, h['iid']).get('visto'): ef.append(_p(E, h['iid'], 'visto', True)); L.append(_revela_txt(E, h['iid']))
    if not vivo: return ef
    if mv.get('viu_bicho'):
        import caderno, tabelas_bichos as TB; esp = mv['viu_bicho']; ef += caderno.aprende(E, pid, f'esp/{esp}', f"{(TB.ESPECIES.get(esp) or {}).get('nome', esp)}: {_diz_bicho(esp)}")
    novos = []; arma = (S['itens'].get((f.get('arma') or {}).get('item')) or {}).get('id')
    for esp, n in (f.get('mv_bichos') or {}).items():
        w = _qual(E, pid, 'o_bicho', arma)
        if w:
            t = dict(_r(E, w['id']).get('bichos') or {}); t[esp] = t.get(esp, 0) + n; ef.append(_p(E, w['id'], 'bichos', t))
            if t[esp] >= X.BICHOS_LEMBRA > t[esp] - n: import tabelas_bichos as TB; novos.append((w, 'o_bicho', esp, (TB.ESPECIES.get(esp) or {}).get('nome')))
    if S.get('rendido_morto') and _meu(S, f) or f['estado'] in ('saiu', 'fugiu') and any(o is not f and o['lado'] == f['lado'] and o['estado'] in ('caido', 'morto') for o in S['L']): novos.append((_qual(E, pid, 'a_vergonha', arma), 'a_vergonha', None, None))
    if f.get('mv_caiu'): q = f['mv_caiu']; a = next((o for o in S['L'] if o['nome'] == q), {}); novos.append((_qual(E, pid, 'a_queda'), 'a_queda', a.get('id') or a.get('nome'), a.get('nome')))
    if f.get('mv_ombro') and f['mv_ombro'] in E['gente'] and f['mv_ombro'] != pid: novos.append((_qual(E, pid, 'a_guarda'), 'a_guarda', f['mv_ombro'], _nm(E, f['mv_ombro'])))
    ja_ = set()
    for w, k, com, nome in novos:                           # uma coisa por peça por luta
        if not w or w['id'] in ja_: continue
        e2, t = lembra_ef(E, pid, w['id'], k, com, nome)
        if e2: ja_.add(w['id']); ef += e2; L += [t] if t else []
    return ef


def _meu(S, f):
    """foi ele quem matou o rendido? A 11 diz o nome de quem o fez, quando o sabe"""
    x = S['rendido_morto']; L = x if isinstance(x, list) else [x]; q = [y.get('por') or y.get('quem') for y in L if isinstance(y, dict)] or [y[0] for y in L if isinstance(y, list) and y]
    return f['nome'] in q or f.get('id') in q if q else f['lado'] == 'A' and bool(f.get('controla'))


@G.em('luta.depois', ordem=60)
def _depois(E, S): return [x for f in S['L'] if f.get('mv_diz') and (E['gente'].get(f.get('id')) or {}).get('jogador') for x in f['mv_diz']]


# ==================== A FALA ====================
def _parente(E, a, b): return a in (E['gente'].get(b, {}).get('lacos') or {}) or b in (E['gente'].get(a, {}).get('lacos') or {})
def _amou(E, k, morto):
    import gente; return k != morto and (_parente(E, k, morto) or gente.opiniao(E, k, morto)[0] >= X.AMA)


@G.em('fala.conta', ordem=60)
def _conta(E, pid, ouvinte, degrau, jeito):
    if ouvinte not in E['gente']: return []
    import gente; out = []
    w, L = _com_lembra(E, pid, 'a_guarda')
    if w:
        if L.get('com') == ouvinte and _pode(E, w['id'], 'guarda', X.MES): out.append((X.DEGRAU, 'o ombro que o guardou'))
        elif L.get('com') != ouvinte and gente.opiniao(E, ouvinte, L.get('com'))[0] <= -3: out.append((-X.DEGRAU, f"quem quer mal a {_nm(E, L['com'])} quer mal a ele"))
    w, L = _com_lembra(E, pid, 'a_vergonha')
    if w and E['gente'][ouvinte].get('papel') in X.HONESTOS: out.append((-X.DEGRAU, f"a mancha em {w['nome']}"))
    w = _tem(E, pid, 'poupa', uso=False)
    if w and _r(E, w['id']).get('poupa') == ouvinte and jeito == 'duro': out.append((-X.DEGRAU, 'não o teme: esta peça não o fere'))
    s = na_sala(E, _lid(E, pid))
    if s and s['k'] == 'sem_ordem' and E['gente'][ouvinte].get('papel') in ('senhor', 'nobre', 'capitão', 'mestre de guilda'): out.append((X.DEGRAU, 'ninguém fala por ele: responde sem o conselheiro'))
    return out


@G.em('fala.depois', ordem=60)
def _fala_depois(E, pid, ouvinte, ok, jeito):
    if ouvinte not in E['gente']: return []
    L = []; w, q = _com_lembra(E, pid, 'a_guarda'); lid = _lid(E, pid)
    if w and q.get('com') == ouvinte and _pode(E, w['id'], 'guarda', X.MES): _aplica(E, 'variedade', [_p(E, w['id'], 'u_guarda', _dia(E))], lid, [pid], f"{w['nome']}: o pedido que o ombro abriu")
    w, q = _com_lembra(E, pid, 'o_dono_antigo'); m = q.get('com')
    if w and m in E['gente'] and ouvinte not in (_r(E, w['id']).get('contaram') or []) and _amou(E, ouvinte, m) and _vivo(E, ouvinte):
        import gente
        r = estado.sorte_fixa(E, f"saudade|{w['id']}|{ouvinte}"); mem = sorted(E['gente'][m].get('memoria') or [], key=lambda x: (-abs(x.get('peso', 0)), x.get('dia', 0)))
        coisa = next((f"\"{x['o_que']}\", de {_nm(E, x.get('de'))}" for x in mem if x.get('de') in E['gente']), None)
        ef = [_p(E, w['id'], 'contaram', list(_r(E, w['id']).get('contaram') or []) + [ouvinte])] + gente.lembra(E, ouvinte, pid, f"traz consigo o que foi de {_nm(E, m)}", 1); pede = r.random() < 0.5 and not _r(E, w['id']).get('pede')
        if pede: ef.append(_p(E, w['id'], 'pede', dict(quem=ouvinte, ate=_dia(E) + X.PEDE_VOLTA['dias'])))
        _aplica(E, 'variedade', ef, lid, [pid, ouvinte], f"{_nm(E, ouvinte)} reconhece {w['nome']}, que foi de {_nm(E, m)}")
        L.append(f"{_nm(E, ouvinte)} reconhece {w['nome']}: foi de {_nm(E, m)}. " + (f"Conta uma coisa dele: o que ele nunca esqueceu foi {coisa}." if coisa else 'Conta uma coisa dele que só quem o amou sabia (o Mestre diz qual).') + (f" E pede a peça de volta (até o Dia {_dia(E) + X.PEDE_VOLTA['dias']}: `reacoes.py devolve {w['id']}`; negar pesa)." if pede else ''))
    return L


@G.em('fala.recusa', ordem=60)
def _fala_recusa(E, pid, ouvinte, caminho, jeito):
    if caminho != 'mentira': return None
    w = _tem(E, pid, 'pesa')
    if w:
        return f"com {w['nome']} na mão, a mentira não lhe sai da boca (guarde-a antes: `ato.py tirar {w['id']}`)" + ('' if _r(E, w['id']).get('visto') else '. ' + _revela_txt(E, w['id']))
    s = na_sala(E, _lid(E, pid))
    if s and s['k'] == 'meio_dia': return f"é meio-dia nesta sala ({_it(E, s['iid'])['nome']}): mentira dita em voz alta falha, a dele também"


# ==================== A TELA DA PEÇA, O PREÇO, A VENDA ====================
def _revela_txt(E, iid): s = X.SINGULARES[_r(E, iid)['sing']]; n = _r(E, iid).get('nome') or {}; return f"{n.get('n') or _it(E, iid)['nome']} mostrou o que é: {s['nome']}. {s['faz'][0].upper() + s['faz'][1:]}. O que cobra: {s['cobra']}."
def _revela(E, iid, mais=()):
    """a primeira vez em que ela serviria: o poder se mostra a quem a tem"""
    if _r(E, iid).get('visto') or not _r(E, iid).get('sing'): return []
    it = _it(E, iid); t = _revela_txt(E, iid); _aplica(E, 'variedade', [_p(E, iid, 'visto', True)] + list(mais), it.get('onde') or (E['gente'].get(it.get('dono')) or {}).get('lugar'), [it.get('dono')], f"{it['nome']} mostrou o que é")
    if (E['gente'].get(it.get('dono')) or {}).get('jogador'): E['turno'].setdefault('notas', []).append(t)
    return [t]


@G.em('peca.mostra', ordem=60)
def _peca(E, it, pid):
    iid = it.get('id'); r = _r(E, iid) if iid else {}; p = E['gente'].get(pid) or {}; meu = it.get('dono') == pid; L = []
    if not r and not it.get('mitica'): return L
    if not meu: return ['há nela uma coisa que só quem a leva sabe dizer: ?'] if r.get('lembra') or r.get('sing') or r.get('dec') or r.get('presenca') or it.get('mitica') else []
    if r.get('lembra'): d = X.LEMBRANCAS[r['lembra']['k']]; L.append(f"Lembra ({_diz_l(E, r['lembra'])}, Dia {r['lembra'].get('dia')}): {d['faz']}. Cobra: {d['cobra']}")
    if r.get('lembra_novo'): L.append(f"Espera a resposta: guardar {_diz_l(E, r['lembra_novo'])}? `reacoes.py lembra {iid} sim|nao`")
    if r.get('sing'):
        n = r.get('nome'); s = X.SINGULARES[r['sing']]
        if not n: L.append(f"Ela espera um nome: `reacoes.py nome {iid} \"O NOME\"` (em voz alta: quem o ouvir na praça sabe de quem ela é, e trocá-lo pede bigorna e outra pessoa)")
        elif not r.get('visto'): L.append('O que ela faz: ?')
        else:
            L.append(f"{s['nome']}: {s['faz']}. Cobra: {s['cobra']}")
            q = {'testemunha': r.get('frase') and f"Agora repete: \"{r['frase']}\"", 'poupa': r.get('poupa') and f"Não fere {_nm(E, r['poupa'])}" or f'Falta escolher quem: `reacoes.py poupa {iid} PESSOA`', 'aponta': f'`reacoes.py aponta {iid}`', 'abre': f'`reacoes.py abre {iid} [ALVO]`', 'reparte': f'`reacoes.py reparte {iid}`', 'pesa': f'`reacoes.py segura {iid} PESSOA`: posta na mão de alguém', 'guarda_luto': f'`reacoes.py enterra {iid} MORTO`'}.get(r['sing'])
            if q: L.append(q)
    elif r.get('calada'): L.append('Calada: há nela um lugar vazio')
    if r.get('dec'): d = X.DECRETOS[r['dec']]; L.append(f"Decreto: {d['nome']} (na luta, `chamar decreto`: {d['faz']}). Numa sala, uma vez a cada {X.DEC_SALA} dias (`reacoes.py decreta {iid}`): {d['sala']}")
    if dorme(E, iid): L.append(f"DORME até o Dia {r['dorme']}: sem efeito nenhum")
    ks = presencas_da(E, it)
    if ks: L.append('Presença: ' + ' · '.join(f"{X.PRESENCAS[k]['nome']}: {X.PRESENCAS[k]['faz'].format(d=X.PRESENCAS[k]['dias'])}; cobra: {X.PRESENCAS[k]['cobra']}" for k in ks) + f" (`reacoes.py presenca {iid}`, uma vez a cada {X.PRESENCA_CADA} dias; e {X.SABEM} dias depois todos os reinos sabem onde ela está)")
    return L


@G.em('peca.preco', ordem=60)
def _preco(preco, E, lid, it): return preco * X.RIVAL_PAGA if it.get('tipo') == 'ferramenta' and (_r(E, it.get('id')).get('lembra') or {}).get('k') == 'a_obra' else None


@G.em('venda.recusa', ordem=60)
def _nao_vende(E, pid, iid, a_quem):
    r = _r(E, iid)
    if r.get('sing') == 'volta' and r.get('nome'): return f"{r['nome']['n']} volta sozinha para quem lhe deu o nome, e quem compra sabe disso: ninguém paga por ela (raspe o nome antes: `reacoes.py raspa {iid}`: 1 bloco na bigorna, ela se cala, e só outra pessoa lhe dá outro nome)"


@G.em('viagem.encontro', ordem=60)
def _encontro(enc, E, pid, v):
    """quem dorme debaixo do mesmo pano que a que Hospeda não é achado por quem o procura: a gente (o bicho fareja, e acha)"""
    if not enc or not v.get('acampa') or enc.get('tipo') != 'bando': return None
    w = next((q for q in (_tem(E, k, 'hospeda', uso=False) for k in [pid] + list(v.get('com') or [])) if q), None)
    if not w: return None
    _revela(E, w['id']); E['turno'].setdefault('notas', []).append(f"De noite passou gente perto do acampamento, procurando. Passou a dez passos, e não viu ({w['nome']})."); return False


@G.em('viagem.recusa', ordem=60)
def _nao_parte(E, pid, estrada, destino):
    s = na_sala(E, E['gente'][pid]['lugar'])
    if s and s['k'] == 'ninguem_foge': return f"{X.DECRETOS['ninguem_foge']['nome']}, dito neste lugar por {_nm(E, s['quem'])}: ninguém sai antes do fim da conversa (o bloco que vem)"
    q = presenca(E, destino).get('porta')
    if q and pid != q['quem'] and not any(x.get('lugar') == destino and _parente(E, pid, k) for k, x in E['gente'].items()): return f"a Porta que Não Cai está de pé em {E['lugares'][destino]['nome']} até o Dia {q['ate']}: ninguém novo entra (quem tem gente lá dentro, entra)"


@G.em('sala.entra', ordem=60)
def _entra(E, pid, sid):
    w = _tem(E, pid, 'abre', uso=False); g = (E['lugares'].get(sid) or {}).get('guardado')
    return _revela(E, w['id']) if w and isinstance(g, dict) and not g.get('aberto') else []


@G.em('prato.recusa', ordem=60)
def _sem_gosto(E, pid, prato):
    w = _tem(E, pid, 'reparte', uso=False); return f"desde que {w['nome']} é dele, não sente gosto de nada: prato nenhum lhe faz bem (a refeição comum ainda mata a fome)" if w else None


@G.em('heranca', ordem=60)
def _heranca(E, morto, h):
    """a peça que passa do morto ao herdeiro: a Rara guarda a saudade, a que Herda guarda a mão dele"""
    ef = []
    for iid, it in E['itens']['itens'].items():
        if it.get('dono') != morto and it.get('corpo') != morto: continue
        if (_r(E, iid).get('sing')) == 'herda': ef.append(_p(E, iid, 'morto', morto))
    return ef


# ==================== A MÍTICA ====================
def mitica(E, it):
    """o registro da saga (área 4): o do item, com o que mudou depois por cima; a que já existia antes traz só a presença"""
    r = _r(E, it.get('id')); m = dict(it.get('mitica') or {}); m.update(r.get('mitica') or {}) if isinstance(r.get('mitica'), dict) else None
    if not m.get('presenca') and r.get('presenca'): m['presenca'] = r['presenca']
    return m


def presencas_da(E, it): return [k for k in mitica(E, it).get('presenca') or [] if k in X.PRESENCAS] if (it or {}).get('cat', 0) >= 6 else []


def miticas_em(E, lid): return [it for it in E['itens']['itens'].values() if it.get('cat', 0) >= 6 and it.get('tipo') in PECAS and _inteira(it) and (it.get('onde') == lid or (E['gente'].get(it.get('dono')) or {}).get('lugar') == lid)]


def _muda(E, lid, it=None):
    """duas Míticas na mesma praça se calam (a Primordial, não: nem se cala, nem a calam)"""
    return len(miticas_em(E, lid)) >= 2 and (it or {}).get('cat', 6) < 7


def presenca(E, lid):
    """as presenças que valem agora neste lugar: {chave: registro}"""
    out = {}
    for k in X.PRESENCAS:
        q = _oc(E).get(f'presenca/{k}')
        if isinstance(q, dict) and q.get('ate', 0) > _dia(E) and (q.get('lugar') == lid) and not _muda(E, lid, _it(E, q.get('iid'))): out[k] = q
    return out


def _presenca_nao(E, pid, iid, k):
    """o porquê de não poder, ou None"""
    it = _it(E, iid); p = E['gente'][pid]; lid = p['lugar']; m = mitica(E, it)
    if m.get('muda'): return f"{it['nome']} está calada: ainda não cumpriu o que se disse na forja"
    if dorme(E, iid): return f"{it['nome']} dorme até o Dia {_r(E, iid)['dorme']}"
    if (nao := G.primeiro('presenca.recusa', E, pid, iid, k)): return nao      # (variedade)
    cada = int(G.passa('presenca.cada', X.PRESENCA_CADA, E, pid, iid))      # (variedade)
    if not _pode(E, iid, 'presenca', cada): return f"ela já agiu: de novo em {_falta(E, iid, 'presenca', cada)} dias"
    if E['lugares'][lid].get('tipo') not in ('capital', 'cidade', 'vila', 'aldeia', 'posto'): return 'a presença é de um lugar com gente: esteja nele'
    if _muda(E, lid, it): return 'há outra Mítica nesta praça: uma cala a outra'
    if (_oc(E).get(f'presenca/{k}') or {}).get('ate', 0) > _dia(E): return f"{X.PRESENCAS[k]['nome']} já está de pé em algum lugar"


def _presenca_ef(E, pid, iid, k, ped=()):
    """os efeitos de pôr a presença de pé: (efeitos, texto)"""
    it = _it(E, iid); lid = E['gente'][pid]['lugar']; x = X.PRESENCAS[k]; hoje = _dia(E); m = mitica(E, it); dobro = m.get('modo') == 'inteira'; dias = X.PARTIDA_INTEIRA if dobro and x['dias'] == 28 else x['dias']
    r = dict(iid=iid, quem=pid, lugar=lid, desde=hoje, ate=hoje + dias, **({'dobro': True} if dobro else {})); ef = [_p(E, iid, 'u_presenca', hoje), _p(E, iid, 'ult_presenca', k)]; t = f"{x['nome']} em {E['lugares'][lid]['nome']}: {x['faz'].format(d=dias)}. Cobra{' em dobro' if dobro else ''}: {x['cobra']}"
    if k == 'ceu':
        import ceu; r.update(tempo=ped[0], terra=ceu.terra(E, lid)); ts = [z for z in ceu.terras(E) if z != r['terra']]; a = ceu._xy(E, r['terra']); r['vizinha'] = min(ts, key=lambda z: sum((u - v) ** 2 for u, v in zip(ceu._xy(E, z) or a, a))) if ts else None
        t += f". O céu, ali: {ped[0]}" + (f"; em {E['lugares'][r['vizinha']]['nome']}: {X.CEU[ped[0]]}" if r['vizinha'] else '')
    if k == 'selo': r['jurados'] = list(ped); t += ': juram ' + ' e '.join(_nm(E, q) for q in ped)
    if k == 'esquecida':
        import regiao; r['fechou'] = [e for e, _ in regiao.estradas(E, lid) if not E['lugares'][e].get('fechada')]; ef += [['lugar', e, 'fechada', 'poe', dict(por=x['nome'], dia=hoje)] for e in r['fechou']]
    if k == 'de_pe':
        import frentes; r['frentes'] = [f for f, q in frentes.ativas(E).items() if _meu_lado(E, pid, q)]
    return ef + [_m(f'presenca/{k}', r)] + _desperta(E, f'presenca/{iid}/{hoje}', 'presenca'), t


def _meu_lado(E, pid, f): p = E['gente'][pid]; return f.get('dono') == pid or p.get('casa') and f.get('dono') == f"casa:{p['casa']}" or p.get('guilda') and f.get('dono') == f"guilda:{p['guilda']}"


@G.em('frente.anda', ordem=60)
def _frente(E, fid, f):
    """a presença mexe na guerra: os passos a mais, ou a menos, desta frente nesta semana"""
    q = presenca(E, f.get('onde')); n = 0
    if ('porta' in q and f.get('molde') in X.ASSALTO) or 'esquecida' in q and f.get('tipo') != 'falta': n -= 1
    d = _oc(E).get('presenca/de_pe')
    if isinstance(d, dict) and d.get('ate', 0) > _dia(E) and fid in (d.get('frentes') or []) and not _muda(E, d['lugar'], _it(E, d['iid'])): n += 1
    return n


@G.em('ceu.tempo', ordem=60)
def _tempo(q, E, z, t):
    d = _oc(E).get('presenca/ceu')
    if not isinstance(d, dict) or not d['desde'] <= t // 6 + 1 < d['ate'] or _muda(E, d['lugar'], _it(E, d['iid'])): return None
    return d['tempo'] if z == d['terra'] else X.CEU[d['tempo']] if z == d.get('vizinha') else None


def quebra_jura(E, pid):
    """(a área 12, ou o Mestre) quem jurou sobre a Mítica quebrou a palavra: adoece. As linhas"""
    q = _oc(E).get('presenca/selo')
    if not isinstance(q, dict) or q.get('ate', 0) <= _dia(E) or pid not in (q.get('jurados') or []): sys.exit(f'{_nm(E, pid)} não jurou nada sobre peça nenhuma')
    import maldicao; it = _it(E, q['iid']); mo = dict(nome='a Palavra Quebrada', cat=it['cat'], tipo='míngua', condicao=dict(tipo='cumprir')); p = E['gente'][pid]
    _aplica(E, 'variedade', maldicao.poe(E, pid, mo, 'juramento', fonte=q['iid']) + _noticia(E, p['lugar'], f"{p['nome']} quebrou o que jurou, e caiu de cama no mesmo dia", 3), p['lugar'], [pid], f"{p['nome']} quebra a jura feita sobre {it['nome']}")
    return [f"{p['nome']} quebrou a jura: adoece ({mo['nome']}), e só cumprindo o que jurou se cura. Toda a terra vai saber."]


def na_sala(E, lid): s = _oc(E).get('decreto/sala'); return s if isinstance(s, dict) and s.get('lugar') == lid and s.get('bloco') == estado.agora(E) else None


# ==================== OS COMANDOS ====================
def _eu(E): return estado.eu(E) or sys.exit('não há personagem vivo')
def _na_mao(E, iid, pid=None):
    it = _it(E, iid) or sys.exit(f'não há a peça "{iid}"'); pid = pid or _eu(E)
    if it.get('dono') != pid: sys.exit(f"{it['nome']} não está com {_nm(E, pid)}")
    return it


def _com(E, iid, k):
    it = _na_mao(E, iid); r = _r(E, iid)
    if r.get('sing') != k or not r.get('nome'): sys.exit(f"{it['nome']} não faz isso" + ('' if r.get('visto') or not r.get('sing') else ' (que se saiba)'))
    if not _inteira(it) or dorme(E, iid): sys.exit(f"{it['nome']} está {'quebrada' if not _inteira(it) else 'dormindo'}: não faz nada")
    return it, r


def _livre(E): estado.sem_luta(E)
def _passa(E, pid, texto, ef): import ato; ato.passa(E, pid, 1, 'variedade', esforco='leve', texto=texto, mais=lambda i: ef if i == 0 else [])


def c_lembra(E, a):
    if len(a) != 2 or a[1] not in ('sim', 'nao', 'não'): sys.exit('uso: lembra IID sim|nao')
    it = _na_mao(E, a[0]); n = _r(E, a[0]).get('lembra_novo') or sys.exit(f"{it['nome']} não pergunta nada agora")
    ef = [_p(E, a[0], 'lembra_novo', None)] + ([_p(E, a[0], 'lembra', n)] if a[1] == 'sim' else []); _aplica(E, 'variedade', ef, _lid(E, _eu(E)), [_eu(E)], f"{it['nome']} {'guarda a nova' if a[1] == 'sim' else 'fica com a velha'} lembrança")
    d = X.LEMBRANCAS[_r(E, a[0])['lembra']['k']]; return f"{it['nome']} lembra agora: {_diz_l(E, _r(E, a[0])['lembra'])}. {d['faz'][0].upper() + d['faz'][1:]}; {d['cobra']}."


def batiza_ef(E, pid, iid, nome):
    it = _it(E, iid); return [_p(E, iid, 'nome', dict(n=nome, quem=pid, dia=_dia(E))), _p(E, iid, 'raspou', None), ['item', iid, 'nome', 'poe', nome], ['item', iid, 'historia', 'junta', f"Dia {_dia(E)}: {_nm(E, pid)} lhe deu o nome de {nome} (era {it['nome']})"]]


def c_nome(E, a):
    if len(a) != 2 or not a[1].strip(): sys.exit('uso: nome IID "O NOME"')
    pid = _eu(E); it = _na_mao(E, a[0]); r = _r(E, a[0]); nome = a[1].strip()
    if it['cat'] != 4: sys.exit(f"{it['nome']} não espera nome: só a Única espera")
    if r.get('nome'): sys.exit(f"ela já se chama {r['nome']['n']} (raspe antes: `reacoes.py raspa {a[0]}`: 1 bloco na bigorna, ela se cala, e só outra pessoa lhe dá outro nome)")
    if len(nome) > 40 or nome.isdigit(): sys.exit('o nome tem até 40 letras')
    if (r.get('raspou') or {}).get('quem') == pid: sys.exit('foi a mão dele que lhe tirou o nome: só outra pessoa pode dar outro')
    lid = _lid(E, pid); ef = batiza_ef(E, pid, a[0], nome); _aplica(E, 'variedade', ef + _noticia(E, lid, f"{E['gente'][pid]['nome']} deu nome a uma peça de aço, em voz alta: {nome}", 1, ja=ef), lid, [pid], f"{it['nome']} ganha o nome de {nome}")
    return f"Ela se chama {nome}. " + ('O que ela faz: ? (mostra-se na primeira vez em que servir)' if r.get('sing') and not r.get('visto') else 'Continua calada: há nela um lugar vazio.' if not r.get('sing') else _revela_txt(E, a[0])) + ' Quem ouvir o nome na praça sabe de quem ela é.'


def c_raspa(E, a):
    if len(a) != 1: sys.exit('uso: raspa IID')
    _livre(E); pid = _eu(E); it = _na_mao(E, a[0]); r = _r(E, a[0]); l = E['lugares'][E['gente'][pid]['lugar']]; n = (r.get('nome') or sys.exit(f"{it['nome']} não tem nome para raspar"))['n']
    if not any(q.get('papel') == 'ferreiro' and q['lugar'] == E['gente'][pid]['lugar'] and q['estado'] == 'vivo' for q in E['gente'].values()) and not (l.get('forja') or l.get('oficinas') or (E['gente'][pid].get('maestria') or {}).get('forja')): sys.exit('raspar pede uma bigorna: não há ferreiro aqui')
    _passa(E, pid, f"o nome de {n} é raspado na bigorna", [_p(E, a[0], 'nome', None), _p(E, a[0], 'raspou', dict(quem=pid, dia=_dia(E))), ['item', a[0], 'historia', 'junta', f"Dia {_dia(E)}: o nome {n} foi raspado"]])
    return f"O nome {n} sai em limalha. Ela se cala até que outra pessoa lhe dê um nome; se ninguém der em {X.SOLTO} dias, o que havia nela pode ir embora."


def c_decreta(E, a):
    if len(a) != 1: sys.exit('uso: decreta IID')
    _livre(E); pid = _eu(E); it = _na_mao(E, a[0]); r = _r(E, a[0]); k = r.get('dec') or sys.exit(f"{it['nome']} não traz decreto")
    if dorme(E, a[0]): sys.exit(f"{it['nome']} dorme até o Dia {r['dorme']}")
    if not _pode(E, a[0], 'sala', X.DEC_SALA): sys.exit(f"ela já falou numa sala: de novo em {_falta(E, a[0], 'sala', X.DEC_SALA)} dias")
    d = X.DECRETOS[k]; lid = _lid(E, pid); ef = [_p(E, a[0], 'u_sala', _dia(E)), _m('decreto/sala', dict(k=k, iid=a[0], quem=pid, lugar=lid, bloco=estado.agora(E)))]
    if k == 'ninguem_morre':                                # quem está por um fio neste lugar passa a noite
        ef += [['pessoa', q, 'pv', 'soma', 1] for q, x in E['gente'].items() if x.get('lugar') == lid and x['estado'] == 'vivo' and x['pv'] < 1]
    _aplica(E, 'variedade', ef + _noticia(E, lid, f"{E['gente'][pid]['nome']} ditou uma lei numa sala, e a sala obedeceu: {d['nome']}", 2, ja=ef), lid, [pid], f"{E['gente'][pid]['nome']} dita {d['nome']}")
    return f"{d['nome'].upper()}: {d['sala']}. Vale esta cena (o bloco de agora), para todos, ele também. De novo numa sala, só em {X.DEC_SALA} dias."


def c_presenca(E, a):
    if not a: sys.exit('uso: presenca IID [o que ela pede]')
    _livre(E); pid = _eu(E); it = _na_mao(E, a[0]); ks = presencas_da(E, it) or sys.exit(f"{it['nome']} não muda guerra nenhuma"); r = _r(E, a[0]); k = ks[0]
    if len(ks) > 1: k = next((q for q in ks if q != r.get('ult_presenca')), ks[0]) if mitica(E, it).get('modo') == 'partida' else next((q for q in ks if q in a[1:]), ks[0])
    ped = [x for x in a[1:] if x != k]; nao = _presenca_nao(E, pid, a[0], k)
    if nao: sys.exit(nao)
    if k == 'ceu' and (len(ped) != 1 or ped[0] not in X.CEU): sys.exit(f"diga o céu: `presenca {a[0]} {'|'.join(X.CEU)}`")
    if k == 'selo' and (len(ped) < 2 or any(not _vivo(E, q) or E['gente'][q]['lugar'] != E['gente'][pid]['lugar'] for q in ped)): sys.exit(f'diga quem jura, dois ou mais, todos aqui: `presenca {a[0]} PID PID`')
    if k not in ('ceu', 'selo') and ped: sys.exit(f"palavra que ela não conhece: {' '.join(ped)}")
    ef, t = _presenca_ef(E, pid, a[0], k, ped); _passa(E, pid, f"{it['nome']}: {X.PRESENCAS[k]['nome']}", ef)
    return t + f". Em {X.SABEM} dias, todos os reinos sabem onde ela está."


def c_quebrou(E, a):
    if len(a) != 1 or a[0] not in E['gente']: sys.exit('uso: quebrou PID (o Mestre: quem jurou sobre a Mítica quebrou a palavra)')
    return '\n'.join(quebra_jura(E, a[0]))


def c_poupa(E, a):
    if len(a) != 2 or not _vivo(E, a[1]): sys.exit('uso: poupa IID PESSOA (viva)')
    it, r = _com(E, a[0], 'poupa'); pid = _eu(E)
    if r.get('poupa'): sys.exit(f"a escolha já foi feita: {it['nome']} não fere {_nm(E, r['poupa'])}, e é uma na vida")
    if a[1] == pid: sys.exit('escolha outra pessoa')
    import gente; _aplica(E, 'variedade', [_p(E, a[0], 'poupa', a[1]), _p(E, a[0], 'visto', True)] + gente.lembra(E, a[1], pid, 'deu-me uma arma que não me fere', 2), _lid(E, pid), [pid, a[1]], f"{it['nome']} nunca vai ferir {_nm(E, a[1])}")
    return f"{it['nome']} não fere {_nm(E, a[1])}, em mão nenhuma, nunca. E {_nm(E, a[1])} não tem por que temê-lo: ameaça dele não pega."


def c_abre(E, a):
    if not 1 <= len(a) <= 2: sys.exit('uso: abre IID [SALA|guardado|cela|"o que é"]')
    it, r = _com(E, a[0], 'abre'); pid = _eu(E); alvo = a[1] if len(a) > 1 else 'guardado'
    if not _pode(E, a[0], 'abre', X.ABRE_CADA): sys.exit(f"ela já abriu nesta semana: de novo em {_falta(E, a[0], 'abre', X.ABRE_CADA)} dias")
    ef = [_p(E, a[0], 'u_abre', _dia(E)), _p(E, a[0], 'visto', True)]; import masmorra; d = masmorra.descida(E['gente'][pid]); lid = _lid(E, pid); o = alvo
    if d and alvo == 'guardado':
        g = E['lugares'][d['sala']].get('guardado')
        if not isinstance(g, dict) or g.get('aberto'): sys.exit('não há nada fechado nesta sala')
        ef.append(['lugar', d['sala'], 'guardado', 'poe', dict(g, aberto=True)]); o = g['nome']
    elif d:
        q = masmorra.porta(E, d['sala'], alvo) if alvo in E['lugares'] else None
        if not q or q.get('estado') in ('aberta', 'arrombada'): sys.exit(f'não há porta fechada para "{alvo}" daqui')
        ef.append(['lugar', d['masmorra'], f"portas.{masmorra._pk(d['sala'], alvo)}", 'poe', dict(q, estado='aberta')]); o = 'a porta'
    elif alvo == 'cela':
        import sombra; m = sombra._conta_da_guarda(E['gente'][pid]) or sys.exit('ninguém o prende aqui'); ef += [['pessoa', pid, 'marca.sombra_preso', 'poe', None], ['pessoa', pid, 'fama', 'soma', -1]] + _noticia(E, m['onde'], f"{E['gente'][pid]['nome']} saiu da mão da guarda, e nenhuma tranca foi quebrada", 2); o = 'a cela'
    elif alvo == 'guardado': sys.exit('abrir o quê? `abre IID "a arca do cobrador"`')
    _aplica(E, 'variedade', ef, lid, [pid], f"{it['nome']} abre {o}"); return f"{it['nome']} encosta, e {o} se abre sem barulho nem marca. De novo, só em {X.ABRE_CADA} dias."


def c_reparte(E, a):
    if len(a) != 1: sys.exit('uso: reparte IID')
    _livre(E); it, r = _com(E, a[0], 'reparte'); pid = _eu(E); lid = E['gente'][pid]['lugar']; l = E['lugares'][lid]
    if not _pode(E, a[0], 'reparte', X.REPARTE_CADA): sys.exit(f"ela já repartiu nesta semana: de novo em {_falta(E, a[0], 'reparte', X.REPARTE_CADA)} dias")
    if not l.get('pop') or 'estoque' not in l: sys.exit('não há gente aqui a quem dar de comer')
    import mercado, dons, tabelas_mercado as C; q = max(1, round(l['pop'] * C.consumo('comida'))); ef = [['estoque', lid, 'comida', 'soma', q], _p(E, a[0], 'u_reparte', _dia(E)), _p(E, a[0], 'visto', True)] + dons.fama(E, pid, 1)
    _aplica(E, 'variedade', ef + _noticia(E, lid, f"{l['nome']} comeu um dia inteiro do que {E['gente'][pid]['nome']} repartiu, e ninguém viu de onde vinha", 1, ja=ef), lid, [pid], f"{it['nome']} reparte: {q} de comida em {l['nome']}")
    return f"{it['nome']} no meio da mesa: {l['nome']} inteira come um dia ({q} de comida no celeiro). Ele não sente gosto de nada."


def c_escuta(E, a):
    it = _it(E, a[0]) if a else None
    if not it or not 1 <= len(a) <= 2: sys.exit('uso: escuta IID ["a frase"] (com a frase, é o Mestre que escreve o que se disse antes do golpe)')
    r = _r(E, a[0]); q = r.get('provou') or {}
    if r.get('sing') != 'testemunha' or not r.get('nome'): sys.exit(f"{it['nome']} não repete nada")
    if len(a) == 2: _aplica(E, 'mestre', [_p(E, a[0], 'frase', a[1].strip()), _p(E, a[0], 'visto', True)], None, [], f"{it['nome']} guarda uma frase"); return f"{it['nome']} guarda: \"{a[1].strip()}\""
    if it.get('dono') != _eu(E): sys.exit(f"{it['nome']} não está com ele")
    return f"{it['nome']}, na voz de quem falou" + (f", antes de ferir {q['nome']} (Dia {q['dia']})" if q else '') + (f": \"{r['frase']}\"" if r.get('frase') else ': o Mestre diz a frase (`escuta IID "a frase"` a guarda)' if q else ': nada ainda, ela não feriu ninguém')


def c_segura(E, a):
    """a que Pesa na mão de outro: o que ele pensa e quer, sem mentira"""
    if len(a) != 2 or not _vivo(E, a[1]): sys.exit('uso: segura IID PESSOA')
    it, r = _com(E, a[0], 'pesa'); pid = _eu(E); q = E['gente'][a[1]]; import gente
    if q['lugar'] != E['gente'][pid]['lugar'] or a[1] == pid: sys.exit(f"{q['nome']} não está aqui")
    if _dia(E) - ((r.get('seguraram') or {}).get(a[1], -X.MES)) < X.MES: sys.exit(f"{q['nome']} já a segurou neste mês, e não pega nela outra vez")
    v, pq = gente.opiniao(E, a[1], pid); aceita = v >= 0; ef = [_p(E, a[0], 'seguraram', dict(r.get('seguraram') or {}, **{a[1]: _dia(E)})), _p(E, a[0], 'visto', True)]
    if not aceita: _aplica(E, 'variedade', ef, q['lugar'], [pid, a[1]], f"{q['nome']} não põe a mão em {it['nome']}"); return f"{q['nome']} olha a peça e não põe a mão nela. É uma resposta."
    _aplica(E, 'variedade', ef, q['lugar'], [pid, a[1]], f"{q['nome']} segura {it['nome']}, e não consegue mentir"); w = q.get('querer'); w = w.get('k') if isinstance(w, dict) else w
    return f"{q['nome']} a segura, e não consegue mentir. Sobre ele: {gente.diz(v)}" + (f" ({'; '.join(pq)})" if pq else '') + (f". O que quer: {w}" if isinstance(w, str) else '') + '. A uma pergunta feita agora, responde a verdade, ou cala.'


def c_aponta(E, a):
    if len(a) != 1: sys.exit('uso: aponta IID')
    it, r = _com(E, a[0], 'aponta'); pid = _eu(E); q = r.get('provou') or {}; x = E['gente'].get(q.get('id'))
    if q and x and _dia(E) - q['dia'] < X.APONTA_DIAS: return f"{it['nome']} pende para {'cá mesmo' if x['lugar'] == E['gente'][pid]['lugar'] else 'o lado de ' + E['lugares'][x['lugar']]['nome']}: {q['nome']} {'está vivo' if x['estado'] == 'vivo' else 'está debaixo da terra'}, por ali (mais {X.APONTA_DIAS - (_dia(E) - q['dia'])} dias)."
    k = next((k for k, t in sorted((E['gente'][pid].get('lacos') or {}).items()) if t in ('pai', 'mãe', 'filho', 'filha', 'irmão', 'irmã', 'avô', 'avó', 'neto', 'neta', 'tio', 'tia', 'primo', 'prima') and _vivo(E, k)), None)
    return f"{it['nome']} não tem sangue novo, e pende para o lado de {E['lugares'][E['gente'][k]['lugar']]['nome']}: para {_nm(E, k)}, que é do sangue dele. Quem estiver olhando, vê." if k else f"{it['nome']} pende para o chão: não tem sangue de ninguém a seguir."


def velado(E, pid):
    """este morto (o id da pessoa, ou o da sala da masmorra com os mortos dela) foi velado pela que Vela? Então não se levanta nem é chamado: quem ergue morto, no mundo ou na luta, pergunta aqui"""
    return _oc(E).get(f'velado/{pid}') is not None


def nao_ergue(S, o):
    """(magia.ergue) este corpo não se levanta? O velado, nunca; e nenhum, enquanto quem tem a que Vela na mão está de pé na luta"""
    import luta as L
    if (o.get('mv') or {}).get('velado'): L.diz(S, f"    {o['nome']} não se levanta: alguém o velou"); return True
    w = next((f for f in L.de_pe(S) if (f.get('mv') or {}).get('vela')), None)
    if not w: return False
    i = w['mv']['vela']; w['mv'].setdefault('viu', []).append(i) if i not in w['mv'].get('viu', []) else None
    L.diz(S, f"    {o['nome']} não se levanta: {w['nome']} o vela"); return True


def _enterra_sala(E, iid, it, pid, d):
    """os mortos de uma sala já limpa, na masmorra: o chefe que ergue os seus não acha mais ninguém ali"""
    import masmorra; sid = d['sala']; onde = E['lugares'][sid]
    if masmorra.ocupada(E, sid): sys.exit('há quem more aqui, de pé: não se vela ninguém com eles olhando')
    if velado(E, sid): sys.exit('os mortos daqui já dormem de vez')
    if not any(sid in ((E['lugares'][s].get('chefe') or {}).get('ergue') or {}) for s in masmorra.salas(E, d['masmorra']) if isinstance(E['lugares'][s].get('chefe'), dict)): sys.exit('não há aqui morto que se levante')
    masmorra._soma_lances(E, pid, 2, mais=[_m(f'velado/{sid}', _dia(E)), _p(E, iid, 'visto', True)], texto=f"os mortos de {onde['nome']} são velados com {it['nome']}")
    return f"Os mortos de {onde['nome']} dormem de vez: não se levantam, e ninguém os chama."


def c_enterra(E, a):
    if len(a) == 1 and _eu(E):
        import masmorra; d = masmorra.descida(E['gente'][_eu(E)])
        if d: _livre(E); return _enterra_sala(E, a[0], _com(E, a[0], 'guarda_luto')[0], _eu(E), d)
    if len(a) != 2 or (E['gente'].get(a[1]) or {}).get('estado') != 'morto': sys.exit('uso: enterra IID MORTO (na masmorra, numa sala limpa: enterra IID)')
    _livre(E); it, r = _com(E, a[0], 'guarda_luto'); pid = _eu(E); m = a[1]; lid = E['gente'][pid]['lugar']; import gente
    if velado(E, m): sys.exit(f'{_nm(E, m)} já dorme de vez')
    if E['gente'][m].get('lugar') != lid: sys.exit(f"o corpo de {_nm(E, m)} não está aqui")
    if _festa(E, lid): sys.exit(f"há festa hoje: {it['nome']} não sai da bainha")
    ef = [_m(f'velado/{m}', _dia(E)), _p(E, a[0], 'visto', True)]
    for k, x in E['gente'].items():
        if x.get('lugar') == lid and x['estado'] == 'vivo' and k != pid and _parente(E, k, m): ef += gente.lembra(E, k, pid, f'velou {_nm(E, m)} como se deve', 3)
    _passa(E, pid, f"{_nm(E, m)} é enterrado com {it['nome']} na mão de quem vela", ef); return f"{_nm(E, m)} dorme de vez: não se levanta, e ninguém o chama."


def c_devolve(E, a):
    if len(a) != 1: sys.exit('uso: devolve IID')
    pid = _eu(E); it = _na_mao(E, a[0]); q = _r(E, a[0]).get('pede') or sys.exit(f"ninguém pediu {it['nome']} de volta"); k = q['quem']
    if not _vivo(E, k): sys.exit(f'{_nm(E, k)} já não pode recebê-la')
    if E['gente'][k]['lugar'] != E['gente'][pid]['lugar']: sys.exit(f"{_nm(E, k)} não está aqui")
    import gente; _aplica(E, 'variedade', ([['item', a[0], 'uso', 'poe', None]] if it.get('uso') else []) + [['item', a[0], 'dono', 'poe', k], _p(E, a[0], 'pede', None)] + gente.lembra(E, k, pid, f"devolveu-me {it['nome']}", 4), _lid(E, pid), [pid, k], f"{it['nome']} volta para {_nm(E, k)}")
    return f"{_nm(E, k)} recebe {it['nome']} com as duas mãos, e não esquece."


def c_marcas(E, a): return '\n'.join(['SÓ O MESTRE · as marcas das peças'] + (_todas(E) or ['nenhuma ainda']))


def cli(E, a):
    """o verbo é daqui? faz, imprime, e devolve True (quem grava é o reacoes)"""
    if not a or a[0] not in VERBOS: return False
    if not G.vale(E): sys.exit('este mundo ainda não recebeu a etapa da variedade')
    print(globals()['c_' + a[0]](E, a[1:])); return True


# ==================== O MUNDO QUE ANDA ====================
def _nota(E, pid, t):
    if (E['gente'].get(pid) or {}).get('jogador'): E['turno'].setdefault('notas', []).append(t)


def virada(E):
    if not G.vale(E): return
    hoje = _dia(E); its = E['itens']['itens']; oc = _oc(E); ef = []
    altas = [(i, it) for i, it in its.items() if it.get('cat', 0) >= 2 and it.get('tipo') in PECAS + ('ferramenta',)]
    for i, it in altas:
        r = _r(E, i)
        if it['cat'] in (4, 5) and not r.get('sing') and not r.get('calada') and not r.get('dec'):
            q = nasce_ef(E, i, it)
            if q: _aplica(E, 'variedade', q, None, [], '(segredo do Mestre) uma peça grande acha o que é')
            r = _r(E, i)
        if it['cat'] in X.LEMBRAM: _saudade(E, i, it, r)
        if r: _peca_vira(E, i, it, r, hoje)
    _nomes(E, hoje); _miticas(E, hoje, altas); chegada(E)


def _saudade(E, i, it, r):
    """a peça mudou de mão? De um morto para quem o conheceu, ela guarda a saudade (e a que Herda, a mão do morto)"""
    d = it.get('dono'); u = r.get('ult')
    if not d or d == u: return
    ef = [_p(E, i, 'ult', d)]; q = E['gente'].get(u) or {}
    if u and q.get('estado') == 'morto':
        if r.get('sing') == 'herda': ef.append(_p(E, i, 'morto', u))
        import gente
        if _parente(E, d, u) or gente.opiniao(E, d, u)[1] or gente.opiniao(E, u, d)[1]:
            e2, t = lembra_ef(E, d, i, 'o_dono_antigo', u, _nm(E, u)); ef += e2
            if t: _nota(E, d, t)
    if r.get('sing') == 'testemunha' and r.get('nome') and r.get('frase') and u: ef += _noticia(E, (E['gente'].get(d) or {}).get('lugar'), f"{it['nome']} repetiu, na mão nova, o que ouviu na velha: \"{r['frase']}\"", 1, ja=ef)      # repete para qualquer um que a pegue
    _aplica(E, 'variedade', ef, None, [], '(segredo do Mestre) uma peça mudou de mão')


def _peca_vira(E, i, it, r, hoje):
    d = it.get('dono'); p = E['gente'].get(d) or {}; lid = p.get('lugar'); ef = []; txt = 'o que as peças lembram e cobram'
    if r.get('lembra_novo') and hoje - r['lembra_novo']['dia'] >= 3: ef.append(_p(E, i, 'lembra_novo', None)); _nota(E, d, f"{it['nome']} ficou com a lembrança que tinha.")
    if r.get('pede') and hoje >= r['pede']['ate']:
        import gente; ef.append(_p(E, i, 'pede', None)); ef += gente.lembra(E, r['pede']['quem'], d, f"ficou com {it['nome']}, que era de quem eu amava", X.PEDE_VOLTA['peso']) if d else []
    if (r.get('lembra') or {}).get('k') == 'a_obra' and d and it.get('tipo') == 'ferramenta': ef += _busca(E, i, it, r, hoje, d)
    if r.get('sing') and not r.get('nome') and d and not p.get('jogador') and p.get('estado') == 'vivo' and (r.get('raspou') or {}).get('quem') != d: ef += [_p(E, i, 'nome', dict(n=it['nome'], quem=d, dia=hoje)), _p(E, i, 'raspou', None)]      # quem é do mundo dá o nome que ela já tem na boca do povo
    elif r.get('sing') and r.get('nome') and _inteira(it) and not dorme(E, i): ef += _sing_vira(E, i, it, r, hoje, d, p, lid)
    if ef: _aplica(E, 'variedade', ef, lid, [d] if d else [], txt)


def _busca(E, i, it, r, hoje, d):
    """a ferramenta que tem mão: o rival pergunta por ela, e, se ela continuar ali, manda buscar"""
    b = r.get('busca'); p = E['gente'][d]; rs = estado.sorte_fixa(E, f'busca|{i}|{hoje}')
    if not b: 
        if (hoje - r['lembra']['dia']) % X.MES or hoje == r['lembra']['dia']: return []
        riv = sorted(k for k, q in E['gente'].items() if q.get('papel') == it.get('oficio', 'ferreiro') or q.get('papel') == 'ferreiro' and it.get('oficio') == 'forja' if q['estado'] == 'vivo' and k != d and not q.get('jogador'))
        if not riv: return []
        k = rs.choice(riv); _nota(E, d, f"Alguém andou perguntando na praça por {it['nome']}, e quanto pesa a tranca de quem a guarda. (Vender: paga-se mais. Ou um feito novo por cima do velho.)"); return [_p(E, i, 'busca', dict(quem=k, dia=hoje + X.BUSCA['espera']))]
    if hoje < b['dia']: return []
    if not _vivo(E, b['quem']) or rs.random() >= X.BUSCA['chance'] or estado.fora(E, d): return [_p(E, i, 'busca', None)]
    _nota(E, d, f"{it['nome']} não está onde ficava: levaram-na de noite."); return [_p(E, i, 'busca', None)] + ([['item', i, 'uso', 'poe', None]] if it.get('uso') else []) + [['item', i, 'dono', 'poe', b['quem']], ['item', i, 'historia', 'junta', f'Dia {hoje}: sumiu de noite da oficina de {p["nome"]}']]


def _sing_vira(E, i, it, r, hoje, d, p, lid):
    k = r['sing']; n = r['nome']; q = E['gente'].get(n['quem']) or {}; ef = []; rs = estado.sorte_fixa(E, f'sing|{i}|{hoje}')
    if k == 'volta' and d != n['quem'] and q.get('estado') == 'vivo':
        import regiao; de = it.get('onde') or lid; de = next((x for x in [de, (E['lugares'].get(de) or {}).get('masmorra')] + list((E['lugares'].get(de) or {}).get('vizinhos') or []) if (E['lugares'].get(x) or {}).get('tipo') in ('capital', 'cidade', 'vila', 'aldeia', 'posto')), None); c = regiao.caminho(E, de, q['lugar']) if de else None
        if c is not None and sum(E['lugares'][e]['longe'] for e, _ in c) <= X.VOLTA_BLOCOS:
            ef += ([['item', i, 'uso', 'poe', None]] if it.get('uso') else []) + [['item', i, 'dono', 'poe', n['quem']], ['item', i, 'historia', 'junta', f"Dia {hoje}: ao amanhecer estava de volta com {q['nome']}"]]; _nota(E, n['quem'], f"Ao amanhecer, {it['nome']} está onde ele a guardava. Ninguém a trouxe.")
            if not r.get('visto'): ef.append(_p(E, i, 'visto', True)); _nota(E, n['quem'], _revela_txt(E, i))
            if d and _vivo(E, d): import gente; ef += gente.lembra(E, d, n['quem'], f"{it['nome']} sumiu da minha mão e voltou para a dele", -3)
        return ef
    if not d or p.get('estado') != 'vivo': return ef
    if k == 'abre' and (hoje - n['dia']) % X.MES == 0 and hoje > n['dia'] and p.get('moedas', 0) > 20 and rs.random() < X.ARCA_ABERTA['chance']:
        v = min(X.ARCA_ABERTA['teto'], int(p['moedas'] * rs.uniform(*X.ARCA_ABERTA['parte']))); g = sorted(x for x, y in E['gente'].items() if y['lugar'] == lid and y['estado'] == 'vivo' and x != d and y.get('papel') != 'criança')
        if v > 0 and g: ef += [['pessoa', d, 'moedas', 'soma', -v], ['pessoa', rs.choice(g), 'moedas', 'soma', v]]; _nota(E, d, f"A arca amanheceu aberta, e nada foi forçado: faltam {v} de prata. Nada dele fica trancado enquanto {it['nome']} está na casa.")
    if k == 'hospeda' and (hoje - n['dia']) % 7 == 0 and hoje > n['dia'] and rs.random() < X.TETO['chance'] and lid in E['lugares'] and not estado.fora(E, d):
        c = min(X.TETO['comida'], int((p.get('carga') or {}).get('comida', 0))); g = sorted(x for x, y in E['gente'].items() if y['lugar'] == lid and y['estado'] == 'vivo' and x != d and y.get('moedas', 0) < 30)
        if g: import gente; h = rs.choice(g); ef += ([['pessoa', d, 'carga.comida', 'soma', -c]] if c else []) + gente.lembra(E, h, d, 'deu-me teto quando pedi', 1); _nota(E, d, f"{_nm(E, h)} bateu à porta e pediu teto. Com {it['nome']} na casa, não se nega{f': foram {c} de comida' if c else ''}.")
    if not r.get('visto') and hoje - n['dia'] >= 14 and p.get('jogador') and (k != 'reparte' or lid in E['lugares']): ef.append(_p(E, i, 'visto', True)); _nota(E, d, f"De noite, ele sonhou com ela. {_revela_txt(E, i)}")      # o que não teve ocasião de servir se mostra em sonho
    return ef


def _nomes(E, hoje):
    """os dez poderes: a peça que se partiu, sumiu ou ficou raspada solta o dela; vinte e oito dias depois ele pousa numa calada"""
    its = E['itens']['itens']; oc = _oc(E)
    for k in X.SINGULARES:
        i = oc.get(f'singular/{k}'); s = oc.get(f'solto/{k}'); it = its.get(i) if isinstance(i, str) else None
        if i == 'fora': continue
        if i is not None:
            ra = _r(E, i).get('raspou')
            if it and _inteira(it) and not (ra and hoje - ra['dia'] >= X.SOLTO and any(_r(E, x).get('calada') and _inteira(y) for x, y in its.items() if y.get('cat') == 4)): continue
            ef = [_m(f'singular/{k}', None), _m(f'solto/{k}', hoje - (X.SOLTO if ra and it and _inteira(it) else 0))]
            if it: ef += [_p(E, i, c, None) for c in ('sing', 'nome', 'visto', 'raspou')] + [_p(E, i, 'calada', True)]
            _aplica(E, 'variedade', ef, None, [], '(segredo do Mestre) um nome ficou sem casa'); s = _oc(E).get(f'solto/{k}')
        if s is not None and hoje - s >= X.SOLTO:
            C = sorted(x for x, y in its.items() if y.get('cat') == 4 and _r(E, x).get('calada') and _inteira(y) and not (x == i))
            if C: x = estado.sorte_fixa(E, f'pousa|{k}|{s}').choice(C); _aplica(E, 'variedade', [_m(f'singular/{k}', x), _m(f'solto/{k}', None), _p(E, x, 'calada', None), _p(E, x, 'sing', k)], None, [], '(segredo do Mestre) um nome achou casa'); _nota(E, its[x].get('dono'), f"{its[x]['nome']} já não está calada: espera um nome (`reacoes.py nome {x} \"O NOME\"`).")


def _miticas(E, hoje, altas):
    """as presenças de pé cobram, acabam e se espalham; e quem é do mundo e tem uma Mítica a usa quando precisa (uma conferência a cada 28 dias)"""
    import tabelas_mercado as C
    for k, x in X.PRESENCAS.items():
        q = _oc(E).get(f'presenca/{k}')
        if not isinstance(q, dict): continue
        it = _it(E, q['iid']); lid = q['lugar']; l = E['lugares'][lid]; dono = E['gente'].get(q['quem']) or {}; ef = []; dobro = 2 if q.get('dobro') else 1
        if q.get('volta') is not None:                      # a conta do Exército de Pé: os braços que faltam por um ano
            if hoje >= q['volta']: _aplica(E, 'variedade', [['lugar', lid, 'produz.' + b, 'poe', v] for b, v in q['era'].items() if b in (l.get('produz') or {})] + [_m(f'presenca/{k}', None)], lid, [], f"{l['nome']} volta a ter os braços que tinha")
            continue
        foi = not it or it.get('dono') != q['quem'] or dono.get('estado') != 'vivo' or (dono.get('lugar') != lid and k not in ('selo', 'ceu', 'de_pe'))
        if hoje >= q['ate'] or foi:
            if k == 'esquecida': ef += [['lugar', e, 'fechada', 'poe', None] for e in q.get('fechou') or [] if ((E['lugares'].get(e) or {}).get('fechada') or {}).get('por') == x['nome']]
            if k == 'de_pe': era = {b: v for b, v in (l.get('produz') or {}).items() if isinstance(v, (int, float)) and not isinstance(v, bool)}; ef += [['lugar', lid, 'produz.' + b, 'poe', round(v * (1 - X.DE_PE['tira'] * dobro), 4)] for b, v in era.items()] + [_m(f'presenca/{k}', dict(q, ate=0, volta=hoje + X.DE_PE['dias'], era=era))]
            else: ef.append(_m(f'presenca/{k}', None))
            _aplica(E, 'variedade', ef + _noticia(E, lid, f"{x['nome']} acabou em {l['nome']}" + (': quem tinha a peça já não está lá' if foi else ''), 2, ja=ef), lid, [], f"{x['nome']} acaba em {l['nome']}"); continue
        if k == 'porta' and not _muda(E, lid, it):
            n = min(int(l['estoque'].get('comida', 0)), round((l.get('pop') or 0) * C.consumo('comida') * dobro))
            if n > 0: ef.append(['estoque', lid, 'comida', 'soma', -n])
        if hoje == q['desde'] + X.SABEM: import noticias; ef += noticias.nova(E, lid, f"{it['nome']} está em {l['nome']}, na mão de {dono['nome']}: todos os reinos já sabem", 3, ('marca', 'mitica'), ja=ef, janela=True)
        if ef: _aplica(E, 'variedade', ef, lid, [], f"{x['nome']} em {l['nome']}")
    for i, it in altas:
        if it['cat'] < 6 or (hoje + int(''.join(c for c in i if c.isdigit()) or 0)) % X.PRESENCA_CADA: continue
        d = it.get('dono'); p = E['gente'].get(d) or {}
        if p.get('jogador') or p.get('estado') != 'vivo' or p.get('lugar') not in E['lugares']: continue
        import frentes; F = frentes.ativas(E); aqui = [f for f in F.values() if f.get('onde') == p['lugar'] and f.get('molde') in X.ASSALTO and not _meu_lado(E, d, f)]
        for k in presencas_da(E, it):
            if (k in ('porta', 'esquecida') and aqui or k == 'de_pe' and any(_meu_lado(E, d, f) for f in F.values())) and _presenca_nao(E, d, i, k) is None:
                ef, t = _presenca_ef(E, d, i, k); _aplica(E, 'variedade', ef + _noticia(E, p['lugar'], f"{p['nome']} ergueu {it['nome']}: {X.PRESENCAS[k]['nome']}", 3, ja=ef), p['lugar'], [d], f"{p['nome']}: {t}"); break


# ==================== A MESA ====================
def mesa(E):
    if not G.vale(E): return []
    eu = estado.eu(E); L = []
    for i, r in ((k[5:], v) for k, v in _oc(E).items() if k.startswith('peca/') and isinstance(v, dict) and (v.get('lembra_novo') or v.get('sing') and not v.get('nome') or v.get('pede') or (v.get('dorme') or 0) > _dia(E))):
        it = _it(E, i)
        if not it or it.get('dono') != eu: continue
        if r.get('lembra_novo'): L.append(f"PERGUNTA: {it['nome']} guarda {_diz_l(E, r['lembra_novo'])} e esquece {_diz_l(E, r['lembra'])}? (`lembra {i} sim|nao`)")
        elif r.get('pede'): L.append(f"{_nm(E, r['pede']['quem'])} quer {it['nome']} de volta até o Dia {r['pede']['ate']} (`devolve {i}`)")
        elif r.get('sing') and not r.get('nome'): L.append(f"{it['nome']} espera um nome (`nome {i} \"...\"`)")
        else: L.append(f"{it['nome']} dorme até o Dia {r['dorme']}")
    lid = (E['gente'].get(eu) or {}).get('lugar') if eu else None
    L += [f"{X.PRESENCAS[k]['nome']} de pé aqui até o Dia {q['ate']}" for k, q in presenca(E, lid).items()] if lid and any(k.startswith('presenca/') for k in _oc(E)) else []
    return L[:2]


def _todas(E):
    L = []; oc = _oc(E); q = []
    for k in X.SINGULARES:
        i = oc.get(f'singular/{k}'); it = _it(E, i) if isinstance(i, str) else None
        q.append(f"{k}: " + ('fora do Livro' if i == 'fora' else f"{it['nome']} ({i})" if it else 'solto' if oc.get(f'solto/{k}') is not None else 'livre'))
    L.append('os dez nomes: ' + ' · '.join(q))
    for k, r in oc.items():
        if not k.startswith('peca/') or not isinstance(r, dict): continue
        it = _it(E, k[5:]); t = [f"lembra {r['lembra']['k']} ({r['lembra'].get('diz') or r['lembra'].get('com')})" if r.get('lembra') else '', f"decreto {r['dec']}" if r.get('dec') else '', f"presença {'+'.join(r['presenca'])}" if r.get('presenca') else '', 'calada' if r.get('calada') else '']
        if it and any(t): L.append(f"{it['nome']} ({k[5:]}, {_nm(E, it['dono']) if it.get('dono') else it.get('onde')}): " + ', '.join(x for x in t if x))
    return L


def so_mestre(E):
    """uma linha só: a lista inteira é do comando `marcas`. O segredo de quem segurou a que Pesa entra aqui, e nunca na tela"""
    if not G.vale(E): return []
    seg = lambda k: ((E['gente'][k].get('marca') or {}).get('alma') or {}).get('segredo') or __import__('reacoes')._segredo_de(E, k)
    fala = [f"{_nm(E, k)} segurou {_it(E, i[5:])['nome']} no Dia {d} e não pôde mentir: há um segredo escrito na ficha" for i, r in _oc(E).items() if i.startswith('peca/') and isinstance(r, dict) and r.get('seguraram') and _it(E, i[5:]) for k, d in r['seguraram'].items() if _dia(E) - d <= 1 and k in E['gente'] and seg(k)]
    n = sum(1 for k, r in _oc(E).items() if k.startswith('peca/') and isinstance(r, dict) and r.get('lembra')); u = sum(1 for k in X.SINGULARES if _oc(E).get(f'singular/{k}') is not None)
    q = [f"{X.PRESENCAS[k]['nome']} em {_oc(E)[f'presenca/{k}']['lugar']} até o Dia {_oc(E)[f'presenca/{k}']['ate']}" for k in X.PRESENCAS if (_oc(E).get(f'presenca/{k}') or {}).get('ate', 0) > _dia(E)]
    return [f"marcas: {n} peças lembram, {u} dos dez nomes têm casa" + (': ' + '; '.join(q) if q else '') + ' (`reacoes.py marcas`)' + (' · ' + '; '.join(fala[:2]) if fala else '')] if n or q or fala else []


# ==================== A ENTRADA (§12) ====================
def _dele(E):
    """o que é do jogador, da casa dele, da mão dele ou da história: a entrada não toca"""
    eu = estado.eu(E); p = E['gente'].get(eu) or {}; casa = {eu} | set(p.get('lacos') or {}) | {k for k, x in E['gente'].items() if p.get('casa') and x.get('casa') == p.get('casa')}
    return {i for i, it in E['itens']['itens'].items() if it.get('dono') in casa or it.get('feito_por') in casa or it.get('sinete') in casa or (p.get('nome') and any(p['nome'] in str(h) for h in it.get('historia') or [])) or it['cat'] >= 4}


def _estranhas(E, eu, dele):
    """até três peças Raras ou Épicas de gente viva com nome, na região, com vaga: [(iid, efeito, dono)]; nada, se os efeitos novos ainda não existem no motor"""
    import itens, tabelas_efeitos as TE
    out = []; donos = set(); L = []
    for i, it in E['itens']['itens'].items():
        p = E['gente'].get(it.get('dono')) or {}; ks = X.ENTRA_PECAS.get(it.get('tipo'))
        if it.get('cat') not in (2, 3) or i in dele or not ks or p.get('estado') != 'vivo' or p.get('jogador') or p.get('lugar') not in E['lugares']: continue
        fx = [x for x in it.get('efeitos') or [] if isinstance(x, dict)]; tem = {x.get('chave') for x in fx}; teto = it.get('teto_efeitos') or it['cat']
        ks = [k for k in ks if k in TE.EFEITOS and k in itens.EFEITOS and k not in tem and TE.cabe(k, it['tipo'], it['cat'], it.get('familia'), False) is None]
        if ks and len(fx) + (it.get('efeitos_livres') or 0) < teto: L.append((i, ks))
    r = estado.sorte_fixa(E, 'variedade|estranhas'); L.sort(); r.shuffle(L); L.sort(key=lambda x: E['itens']['itens'][x[0]]['tipo'] in [E['itens']['itens'][q[0]]['tipo'] for q in out])
    for i, ks in L:
        d = E['itens']['itens'][i]['dono']
        if d in donos or len(out) >= X.ENTRA_N: continue
        donos.add(d); out.append((i, r.choice(ks), d))
    return out


def efeitos_entrada(E):
    """[(tipo, efeitos, texto, lugar)]: as marcas que já existiam, as peças estranhas na mão de outros. Nada de dado, nem prata, nem a ficha de quem joga"""
    out = []; L = E['itens']['itens']; hoje = _dia(E); mesmo = lambda i, n: i in L and (n is None or L[i].get('nome') == n); ef = [_m(f'singular/{k}', 'fora') for k in SEG.get('fora') or () if _oc(E).get(f'singular/{k}') is None]
    for i, (n, k) in (SEG.get('nomes') or {}).items():
        if mesmo(i, n) and L[i]['cat'] == 4 and _oc(E).get(f'singular/{k}') is None: ef += [_m(f'singular/{k}', i), _p(E, i, 'sing', k), _p(E, i, 'nome', dict(n=n, quem=L[i].get('dono'), dia=hoje))] + [_p(E, i, c, v) for c, v in ((SEG.get('mais') or {}).get(i) or {}).items()]
    for i, (n, ks) in (SEG.get('presencas') or {}).items():
        if mesmo(i, n): ef.append(_p(E, i, 'presenca', list(ks)))
    ef += [_p(E, i, 'ult', it['dono']) for i, it in L.items() if it.get('cat') in X.LEMBRAM and it.get('dono')]
    if ef: out.append(('variedade', ef, '(segredo do Mestre) as peças grandes que já existiam acham o que são', None))
    for i, k, d in _estranhas(E, estado.eu(E), _dele(E)):
        it = L[i]; import tabelas_efeitos as TE; out.append(('variedade', [['item', i, 'efeito', 'junta', TE_reg(TE, k)], ['item', i, 'historia', 'junta', f'Dia {hoje}: ninguém soube dizer o que ela tem']], f"(segredo do Mestre) {it['nome']} tem uma coisa que ninguém sabe dizer", E['gente'][d]['lugar']))
    return out


def TE_reg(TE, k): return dict(chave=k)


def chegada(E):
    """(a virada chama) as novidades, uma por vez, pela fila: a notícia do raio no pinhal; depois, a peça estranha na mão de outro"""
    import fila
    hoje = _dia(E); m = _oc(E).get('entrada/reacoes'); foi = _oc(E).get('chegou/marcas') or []
    if m is None or hoje < m + 1 or len(foi) >= 2: return
    k = 'raio' if 'raio' not in foi else 'estranha'
    if k == 'estranha' and hoje < m + 7: return
    if not fila.vez(E, 'reacoes', miuda=True):
        q = fila.espera_ef(E, 'reacoes', True)
        if q: _aplica(E, 'variedade', q, None, [], '(segredo do Mestre) a vez na fila')
        return
    lid, t = SEG.get('raio_onde'), 'na estrada do pinhal, o raio caiu num carreteiro molhado e matou o que ia ao lado; o de couro seco, no meio, não sentiu nada'
    if k == 'estranha':
        q = next(((i, it) for i, it in E['itens']['itens'].items() if 'ninguém soube dizer o que ela tem' in ' '.join(map(str, (it.get('historia') or [])[-3:])) and _vivo(E, it.get('dono'))), None)
        lid, t = (E['gente'][q[1]['dono']]['lugar'], f"{_nm(E, q[1]['dono'])} anda com uma peça, {q[1]['nome']}, que faz uma coisa que ferreiro nenhum soube explicar") if q else (None, '')
    if lid not in E['lugares']: lid = (E['gente'].get(estado.eu(E)) or {}).get('lugar') if k == 'raio' else None
    ef = [_m('chegou/marcas', foi + [k])]
    if lid: n = _noticia(E, lid, t, 1, ja=ef); ef += n + (fila.marca_ef(E, 'reacoes', k, True) if n else [])
    _aplica(E, 'variedade', ef, lid, [], t or '(segredo do Mestre) nada a contar')


def _confere_tabelas():
    """os dicts estão certos? [erros]"""
    import tabelas_essencias as TE_
    P = [f'{n}/{k}: essência que não existe ({x["ess"]})' for n, d in (('singular', X.SINGULARES), ('decreto', X.DECRETOS), ('presença', X.PRESENCAS)) for k, x in d.items() if x['ess'] not in TE_.E]
    P += [f'{k}: essência que não existe ({e})' for k, e in X.ESSENCIA_DO_EFEITO.items() if e is not None and e not in TE_.E]
    if len(X.SINGULARES) != 10: P.append('os nomes são dez')
    return P


if __name__ == '__main__': print(__doc__)      # (os comandos entram pelo reacoes.py)
