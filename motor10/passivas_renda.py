#!/usr/bin/env python3
"""passivas_renda.py — MOTOR 10, A ETAPA DA VARIEDADE, área 9 (parte 2): os 10 combinados, o que rende sozinho. A tabela: tabelas_passivas_renda.py.
Não é módulo de MODULOS: passivas.py o importa e chama (virada, bloco, chega, obra, ver, comandos). Aqui só se pendura `peca.revendida`.
Registro: marca.renda = {portas {PORTA: K}, virou [PORTA], seco {PORTA: dia}, acabou {K: dia}, teto [semana, n], ult (última quebra), K: {com, onde, mao, passo, d, soube, idade, zelo...}}.
"""
import copy
import ganchos as G
import tabelas_mundo as M
import tabelas_passivas_renda as TR


def _est(): import estado; return estado
def _p1(nome, senao=None):
    """uma função da parte 1 (passivas.py), se já existe"""
    try: import passivas
    except ModuleNotFoundError as e:
        if e.name != 'passivas': raise
        return senao
    return getattr(passivas, nome, senao)


# ---------- o miúdo ----------
def _g_(E, k, t):      # (variedade) o molde diz "ele": de uma mulher, "ela" (e "sócia")
    t = __import__('alma')._g(E['gente'].get(k), t)
    return t.replace('sócio', 'sócia') if t and _mulher(E, k) else t


def _mulher(E, k): p = E['gente'].get(k); return bool(p) and __import__('gente')._dela(p)      # (variedade)


def _dia(E): return E['relogio']['dia']
def _vivo(E, k): p = E['gente'].get(k) if isinstance(k, str) else None; return isinstance(p, dict) and p.get('estado') == 'vivo'
def _nome(E, k): return E['gente'][k]['nome'] if k in E['gente'] else E['lugares'][k]['nome'] if k in E['lugares'] else '?'
def _onde(E, k): return _est().onde(E, k)
def _m(E, k): return E['gente'][k].get('marca') or {}
def _oc(E): return E['mundo'].get('oculto') or {}
def _poe(k, v): return ['mundo', 'oculto', k, 'poe', v]
def _pm(pid, campo, v): return ['pessoa', pid, 'marca.' + campo, 'poe', v]
def renda(E, pid): return copy.deepcopy(_m(E, pid).get('renda') or {}) if pid in E['gente'] else {}
def _poe_renda(pid, R): return ['pessoa', pid, 'marca.renda', 'poe', R]
def ativos(R): return {K: R[K] for K in TR.RENDE if isinstance(R.get(K), dict)}
def _nm(K): return TR.RENDE[K][0]
def _na(mao): return f"{'na' if mao == 'folga' else 'no'} {mao}"
def _em(E, lid): return _est().em(E, lid)
def _gente(E, lid, fora=()): return [k for k in sorted(E['gente']) if _vivo(E, k) and E['gente'][k].get('lugar') == lid and not E['gente'][k].get('jogador') and k not in fora]
def _sorte(E, ch): return _est().sorte(E, 'passivas|' + ch)
def _prata_lugar(E, lid): return (E['lugares'][lid].get('estoque') or {}).get('prata', 0)


def _ap(E, tipo, ef, texto, eu, onde=None):
    if not ef: return None
    return _est().aplica(E, tipo, ef, onde=onde or E['gente'][eu]['lugar'], quem=[eu] if _vivo(E, eu) else [], texto=texto)


def _lembra(E, pid, eu, o_que, peso):
    import gente; return gente.lembra(E, pid, eu, o_que, peso) if _vivo(E, pid) else []


def _farpa(E, pid, eu, k, o_que, peso=3):
    """a farpa da 14, ou a memória ruim: nunca as duas"""
    if not _vivo(E, pid): return []
    lv = _est().da_etapa('lacos_var') if G.vale(E) else None
    ef = lv.farpa_ef(E, pid, k, peso) if lv and hasattr(lv, 'farpa_ef') else []
    return ef or _lembra(E, pid, eu, o_que, -peso)


def _nota(R, dia, texto, peso=None):
    """o que se diz a ele: [dia, texto] ou, se pesa mais que o miúdo da semana, [dia, texto, peso]"""
    R['notas'] = ([x for x in R.get('notas') or [] if x[1] != texto] + [[dia, texto] + ([peso] if peso else [])])[-14:]


def _cala_quebra(R, K): R['notas'] = [x for x in R.get('notas') or [] if f'`passivas.py acaba {K} ' not in x[1]]      # fechada a quebra, a pergunta velha sai da tela


def _espera(R, lid, bens):
    """o que é dele e ficou num lugar: espera ali até ele passar (_colhe)"""
    q = R.setdefault('espera', {}).setdefault(lid, {})
    for b, n in (bens or {}).items(): q[b] = q.get(b, 0) + n
    if not q: R['espera'].pop(lid)
    if not R['espera']: R.pop('espera')


def _livre(E, eu):
    f = _p1('livre')
    if f: return f(E, eu)
    m = _m(E, eu); return not (m.get('viagem') or m.get('caca') or m.get('masmorra') or E.get('luta'))


def _tem(E, p, K):
    f = _p1('tem'); return f(E, p, K) if f else None


def _erro_parede(E, p):
    r = (((p.get('marca') or {}).get('passivas') or {}).get('regra') or {}).get('erro_guardado')
    return (r or {}).get('na_parede') if _tem(E, p, 'erro_guardado') else None


def _mao_ofi(p, o): import oficio; return oficio.mao(p, o)


def par(R, a, b=None, E=None, p=None):
    """o braço dado aceso: a chave de TR.BRACOS, ou None. `b` regra ou vida (não é combinado): pergunta a passivas.tem"""
    k = TR.BRACOS.get(frozenset((a, b)))
    if not k or not isinstance(R.get(a), dict): return None
    if b in TR.RENDE: return k if isinstance(R.get(b), dict) else None
    return k if p is not None and _tem(E, p, b) else None


def fica_de(E, lid):
    """(família da essência, dobro) da peça que alguém deixou no lugar, ou None"""
    for k, p in E['gente'].items():
        if p.get('estado') != 'vivo': continue                # de quem morreu, vale o que passou ao herdeiro
        r = ((p.get('marca') or {}).get('renda') or {}).get('fica')
        if isinstance(r, dict) and r.get('onde') == lid and r.get('iid') in E['itens']['itens']:
            return r.get('familia'), 2 if r.get('mao') == 'aperto' else 1
    return None


def _familia(E, iid):
    import essencias, tabelas_essencias as TE
    it = E['itens']['itens'][iid]; mt = _est().da_etapa('materiais')
    L = essencias.da_peca(mt.vista(E, it) if mt and hasattr(mt, 'vista') else it)
    return TE.DA_FAMILIA[max(L, key=lambda x: x[1])[0]] if L else None


# ---------- a semana, pura (a prova roda anos nela) ----------
def pct(r, dia, fora=None):
    v = TR.MAO[r['mao']][1] + max(0, dia - r['idade']) // 56 + 5 * max(0, len(r.get('licoes') or ()) - 1)
    return 100 if fora == 'certo' else v * (2 if fora == 'dobra' else .5 if fora == 'meio' else 1)


def anda(R, ult, dia, dado, P):
    """R = {K: registro}; dado(K) -> 0..99; P(K) -> %. (K, 'passo'|'quebra') ou None: se dois andariam, só o de `d` mais velho"""
    q = [K for K, r in R.items() if not r.get('quebrou') and dia >= r.get('sem_passo_ate', 0) and dado(K) < P(K)]
    if not q: return None
    K = min(q, key=lambda k: (R[k]['d'], k)); r = R[K]
    if r['passo'] < 2: return K, 'passo'
    return (K, 'quebra') if r.get('soube') is not None and dia - r['soube'] >= 7 and dia - (-99 if ult is None else ult) >= 28 else None


def _soube(E, eu, R, K, r):
    """o dia em que o sinal chega a ele: hoje no lugar; senão, uma estrada por dia"""
    lid = r.get('onde'); aqui = _onde(E, eu); d = _dia(E)
    if K == 'parte' and par(R, 'parte', 'ouvido'): return d                                   # parte + ouvido: o ouvido diz já
    if lid not in E['lugares'] or aqui == lid: return d
    import regiao; return d + regiao.saltos(E, lid, so_abertas=False).get(aqui, 7)


def sabido(E, r):
    """(o passo, o sinal) que já chegaram a ele: o que ainda vem pela estrada não existe para a tela nem para os comandos"""
    if r.get('passo') and r.get('soube') is not None and r['soube'] <= _dia(E): return r['passo'], r.get('sinal')
    return tuple(r['sabia']) if r.get('passo') and r.get('sabia') else (0, None)


def _passo(E, eu, R, K, r, rastro=False):
    antes = sabido(E, r)
    if antes[0]: r['sabia'] = list(antes)
    r['passo'] += 1; r['d'] = _dia(E); r['soube'] = _soube(E, eu, R, K, r)
    s = _g_(E, r.get('com'), TR.SINAL[K][r['passo'] - 1])
    if K == 'bigorna_rua' and r['passo'] == 2 and par(R, 'punho', 'bigorna_rua') and r.get('com') in (R.get('quem') or {}): s = _g_(E, r.get('com'), 'ele lhe pede, na sua cara, o que falta aprender')
    r['sinal'] = s + (f"; {_g_(E, r.get('com'), TR.RASTRO) if r.get('com') else 'alguém de fora anda perguntando por você'}" if rastro else '')


# ---------- quem pode ser o outro lado ----------
def _oficina(E, eu): return _m(E, eu).get('oficina_propria')


def _sem_teto(E, eu, K, r): return K in TR.DA_OFICINA and _oficina(E, eu) != r.get('onde')      # o trato mora numa oficina que já não é a dele (perdida, vendida, ou trocada por outra noutra vila)


def _orfaos(E, eu, perdida=None):
    """a oficina se foi (`perdida`: a que acabou de se perder): os tratos dela acabam hoje, sem quebra, e o que é dele espera no lugar. O único fim desses tratos quando falta o teto; devolve os nomes"""
    if not _vivo(E, eu): return []
    R = renda(E, eu); Q = [K for K, r in ativos(R).items() if _sem_teto(E, eu, K, r)]; d = _dia(E); ef = []
    lid = perdida or (R[Q[0]]['onde'] if Q else None); g_ = {b: n for b, n in (_m(E, eu).get('oficina_guarda') or {}).items() if n > 0}
    guarda = bool(lid and g_ and ativos(R) and not _oficina(E, eu))
    if not Q and not guarda: return []
    for K in Q:
        r = R[K]; ef += _fecha_caixa(E, r, 'c')
        if K == 'banco': ef += _solta_ajudante(E, eu, r) + _larga_guardadas(E, eu, R, r)
        _tira_k(E, R, K); _nota(R, d, f"{_nm(K)} acabou, sem mágoa: a oficina {_est().de(E, r['onde'])} já não é sua", 95)
    if guarda:
        ef.append(_pm(eu, 'oficina_guarda', None)); _espera(R, lid, g_); _nota(R, d, f"o que estava na oficina espera por você {_em(E, lid)}: " + ', '.join(f'{n} de {_est().nome_bem(b)}' for b, n in g_.items()), 94)
    _ap(E, 'servico', ef + [_poe_renda(eu, R)], f"{E['gente'][eu]['nome']} já não tem oficina {_em(E, lid)}: os tratos dela acabam", eu)
    return [_nm(K) for K in Q]


@G.em('queda.oficina', ordem=60)
def _perdeu_oficina(E, pid, lid, por):
    if not G.vale(E) or pid != _est().eu(E) or not _vivo(E, pid): return
    antes = renda(E, pid).get('notas') or []; _orfaos(E, pid, lid); _ao_turno(E, pid, antes)


def _ao_turno(E, eu, antes):
    """as notas novas chegam ao turno, uma vez cada"""
    T = E['turno'].setdefault('notas', []); T.extend(x[1] for x in renda(E, eu).get('notas') or [] if x not in antes and x[1] not in T)


def _abrigo(E, eu, com):
    """para onde se muda quem deixa a sua terra por ele: a vila da oficina dele; sem ela, o povoado mais perto"""
    aqui = E['gente'][com]['lugar']; of = _oficina(E, eu)
    if of and of != aqui: return of
    import regiao; s = regiao.saltos(E, aqui, so_abertas=False)
    return min((v for v, l in E['lugares'].items() if l.get('pop') and v != aqui and v in s), key=lambda v: (s[v], v), default=None)


def _nao(t): raise SystemExit(t + ('' if t.endswith('Nada mudou.') else '. Nada mudou.'))


def _em_uso(E, R):
    return {r.get('com') for r in ativos(R).values() if r.get('com')}


def _cand(E, eu, K, op=None, R=None):
    """o registro novo do combinado K hoje, ou a recusa. Devolve (campos, efeitos a mais, frase)"""
    op = op or {}; R = renda(E, eu) if R is None else R; p = E['gente'][eu]; lid = _onde(E, eu); of = _oficina(E, eu); ocup = _em_uso(E, R)
    pede = op.get('com')
    def escolhe(L, falta):
        L = [k for k in L if k not in ocup]
        if pede:
            q = next((k for k in L if k == pede), None) or _nao('não há quem, com esse nome, sirva para isto aqui')
            return q
        return L[0] if L else _nao(falta)
    if K == 'banco':
        of or _nao('falta uma oficina sua de pé')
        import gente
        def serve(k): q = E['gente'][k]; return q.get('papel') == 'aprendiz' and 12 <= (q.get('idade') or 0) <= 25 and 'cônjuge' not in (q.get('lacos') or {}).values()
        loc = [k for k in _gente(E, of) if serve(k) and gente.opiniao(E, k, eu)[0] >= 2]
        fora = []
        if not loc:
            import tabelas_segredo as TS
            nomes = (getattr(TS, 'PASSIVAS', {}) or {}).get('BANCO') or ()
            fora = [k for k in nomes if _vivo(E, k) and serve(k)] or [k for k in sorted(E['gente']) if _vivo(E, k) and E['gente'][k].get('lugar') != of and serve(k)]
            if fora: fora = [_est().sorte_fixa(E, f'passivas|banco|{eu}').choice(fora)]
        com = escolhe(loc or fora, 'não há quem queira aprender na sua bigorna')
        lid == of or _nao(f'o aprendiz entra pela porta da oficina: é preciso estar {_em(E, of)}')
        ef = [['pessoa', com, 'lugar', 'poe', of]] if E['gente'][com]['lugar'] != of else []
        return dict(com=com, onde=of, licoes=['fogo'], guardadas=[]), ef, f"{_nome(E, com)} põe o avental. A mão no malho é o que ainda falta: `passivas.py ensina {com} malho`."
    if K == 'punho':
        q = [k for k in R.get('quem') or {} if _vivo(E, k)]
        len(q) >= 2 or _nao('é preciso que duas pessoas vivas tenham aprendido algo com você (`passivas.py ensina PID PAGINA`)')
        return dict(com=None, onde=lid, ult=_dia(E)), [], 'Os dois sabem para onde mandar notícia.'
    if K == 'parte':
        import nome_lamina
        n = sum(1 for it in E['itens']['itens'].values() if it.get('feito_por') == eu and it.get('dono') not in (None, eu) and _vivo(E, it.get('dono')))
        n >= 3 or _nao('falta obra sua na mão dos outros (três peças vendidas)')
        (p.get('fama') or 0) >= 10 or nome_lamina.nome_em(E, eu, p['lugar']) or _nao('o seu nome ainda não se diz aqui')
        com = escolhe([k for k in _gente(E, lid) if E['gente'][k].get('papel') == 'mercador'], 'falta um mercador aqui que aceite o trato')
        return dict(com=com, onde=lid, deve={}), [], f'{_nome(E, com)} aperta a mão: a cada revenda, a sua parte fica na loja até você passar.'
    if K == 'pe_fogo':
        of or _nao('falta uma oficina sua de pé')
        len(R.get('noites') or []) >= 14 or _nao('o corpo ainda não se acostumou àquele fogo (noites dormidas na oficina)')
        return dict(com=None, onde=of, noites=list(R.get('noites') or [])[-28:]), [], 'Daqui em diante a noite ao pé do fogo conta. O fogo come 1 de carvão ou 2 de lenha.'
    if K == 'bigorna_rua':
        of or _nao('falta uma oficina sua de pé')
        lid == of or _nao(f'isto se trata na porta da oficina, {_em(E, of)}')
        L = [k for k in sorted(_gente(E, of), key=lambda k: -E['gente'][k]['moedas']) if E['gente'][k].get('papel') in ('ferreiro', 'coureiro', 'encantador') and not _m(E, k).get('oficina_propria')
             and max(_mao_ofi(E['gente'][k], o) for o in ('forja', 'couro', 'encanto')) >= 2]
        com = escolhe(L, 'não há aqui ofício sem porta que queira a sua bigorna')
        return dict(com=com, onde=of, deve=0, junta=0, ult=_dia(E), queixa=_dia(E)), [], f'{_nome(E, com)} fica com a chave reserva. Paga por semana que você passa fora (5 na folga, 8 no justo, 14 no aperto; em casa, metade); a semana da oficina sai disso primeiro.'
    if K == 'cadeira':
        tav = next((k for k in _gente(E, lid) if E['gente'][k].get('papel') == 'taverneiro'), None) or _nao('não há taverna aqui')
        sem = sorted(set((R.get('tav') or {}).get(lid) or []))
        atual = (_dia(E) - 1) // 7
        len([s for s in sem if atual - 4 <= s <= atual]) >= 4 or _nao('a casa ainda não o viu sentar bastante (uma noite em cada uma de 4 semanas seguidas)')
        dono = (_oc(E).get('passivas/cadeiras') or {}).get(tav)
        dono = dono if _vivo(E, dono) else None
        p['moedas'] >= 6 or _nao(f"a cadeira custa uma rodada de 6 de prata, e {p['nome']} tem {p['moedas']}")
        ef = [['pessoa', eu, 'moedas', 'soma', -6], ['estoque', lid, 'prata', 'soma', 6]] + (_lembra(E, dono, eu, 'pagou a rodada e ficou com a minha cadeira', 1) if dono else [])
        return dict(com=None, onde=lid, taverneiro=tav, dono_antes=dono), ef, 'Paga a rodada, e ninguém reclama a cadeira em voz alta.'
    if K == 'ouvido':
        import gente
        L = [k for k in sorted(E['gente']) if _vivo(E, k) and E['gente'][k].get('lugar') != p['lugar'] and E['gente'][k].get('papel') in TR.PAPEL_OUVIDO and gente.afeto(E, k, eu)[0] >= 20]
        com = escolhe(L, 'não há, longe daqui, quem lhe queira bem a ponto de escutar por você')
        return dict(com=com, onde=E['gente'][com]['lugar'], assuntos=[], vem=[], ult=0), [], f'{_nome(E, com)} topa. Dê o assunto: `passivas.py assunto TIPO ALVO` (pessoa, estrada, bem ou casa).'
    if K == 'meia':
        tools = [i for i, it in sorted(E['itens']['itens'].items()) if it.get('tipo') == 'ferramenta' and it.get('dono') == eu and it.get('feito_por') == eu and it.get('forma') in ('picareta', 'serrote', 'foice') and it['dur'][0] > 0]
        tools or _nao('falta uma picareta, um serrote ou uma foice forjada por você, na sua mão')
        L = [k for k in _gente(E, lid) if E['gente'][k].get('papel') in ('mineiro', 'lenhador') or _mao_ofi(E['gente'][k], 'coleta') >= 2]
        import oficio
        for i in tools:
            base = {'picareta': 'metal', 'serrote': 'madeira', 'foice': 'erva'}[E['itens']['itens'][i]['forma']]
            ermo = next((e for e in E['lugares'][lid].get('vizinhos') or [] if (E['lugares'].get(e, {}).get('coleta') or {}).get(base + ':0', 0) >= 1), None)
            if ermo: break
        else: _nao('nenhum ermo vizinho dá o que essa ferramenta tira')
        com = escolhe(L, 'não há aqui quem cave por metade')
        return dict(com=com, onde=ermo, casa=lid, bem=base, iid=i, fundo=0, guarda={}), [['item', i, 'dono', 'poe', com]], f'{_nome(E, com)} leva a ferramenta para {E["lugares"][ermo]["nome"]}. Metade do que sair é sua.'
    if K == 'corvo':
        of or _nao('o corvo vive no telhado de uma oficina sua')
        lid == of or _nao(f'o corvo está no telhado da oficina, {_em(E, of)}')
        return dict(com=None, onde=of, dias0=_dia(E), comeu=0, achados=[], dev=0, guardei=0, casa=None), [], 'Um punhado de comida no beiral. O corvo leva quatro semanas para trazer a primeira coisa.'
    _nao('a peça que fica não se combina de boca: deixa-se (`passivas.py deixa ITEM`)')


def _barrado(E, eu, K, R):
    """o porquê de K não poder ser tomado hoje, em palavras do jogador, ou None"""
    porta = TR.RENDE[K][1]; lado = (R.get('portas') or {}).get(porta)
    if isinstance(R.get(K), dict): return f'você já tem {_nm(K)}'
    if lado and lado != K: return f'a porta está virada para {_nm(lado)}'
    outro = next((x for x in TR.PORTA_LADOS[porta] if x != K), None)
    if isinstance(R.get(outro), dict): return f'a porta já está do outro lado ({_nm(outro)})'
    if _dia(E) < (R.get('seco') or {}).get(porta, 0): return f'a porta não dá nada até o Dia {R["seco"][porta]}'
    a = (R.get('acabou') or {}).get(K)
    if a and _dia(E) < a + 28: return f'acabou há pouco: só a partir do Dia {a + 28}'
    f = _p1('fechada'); return f(E['gente'][eu], K) if f else None


def _cabe(E, eu):
    import arvore
    c = getattr(arvore, 'cabe', None); return c(E['gente'][eu], ['renda']) if c else None


def _novo(E, eu, K, mao, campos, ef, texto):
    d = _dia(E); R = renda(E, eu); porta = TR.RENDE[K][1]
    R[K] = dict(dict(mao=mao, passo=0, d=d, soube=None, idade=d, zelo=None), **campos); R.setdefault('portas', {})[porta] = K
    _ap(E, 'servico', ef + [_poe_renda(eu, R)], texto, eu)


def aceita(E, eu, K, op=None):
    K = K if K in TR.RENDE else _nao(f'não há combinado "{K}"'); op = op or {}
    p = _est().presente(E, eu, 'fechar um combinado'); R = renda(E, eu)
    if t := _barrado(E, eu, K, R): _nao(t)
    if t := _cabe(E, eu): _nao(t)
    mao = op.get('mao', 'justo'); mao in TR.MAO or _nao('a mão é folga, justo ou aperto')
    if K == 'meia' and mao == 'aperto' and _tem(E, p, 'deixa_um'): _nao('quem deixa o último pedaço não manda cavar fundo')
    campos, ef, frase = _cand(E, eu, K, op, R)
    _novo(E, eu, K, mao, campos, ef, f"{p['nome']} fecha um combinado: {_nm(K)}")
    return f"{_nm(K).upper()}. {frase} Mão: {mao}{f' ({mao_diz(E, R, K, mao)})' if mao in TR.MAO_DIZ[K] else ''}; muda-se com `passivas.py puxa {K} folga|justo|aperto`."


def nasce(E, eu):
    """o que o mundo já justifica oferecer, na ordem: [(K, de, texto, custa, fecha)]"""
    if not G.vale(E) or not _vivo(E, eu): return []
    R = renda(E, eu); out = []; lid = _onde(E, eu)
    for K in TR.ORDEM:
        if _barrado(E, eu, K, R): continue
        if K == 'bigorna_rua':
            a = _m(E, eu).get('oficina_paga')
            if not (isinstance(a, int) and _dia(E) >= a): continue
        try:
            if K == 'fica':
                if not (_deixaveis(E, eu) and any(E['gente'][k].get('papel') in TR.PAPEL_GUARDIAO for k in _gente(E, lid))): continue
                campos = {}
            else: campos = _cand(E, eu, K, {}, R)[0]
        except SystemExit: continue
        de = campos.get('com') or campos.get('taverneiro') or campos.get('onde') or lid
        outro = next(x for x in TR.PORTA_LADOS[TR.RENDE[K][1]] if x != K)
        out.append((K, de, TR.RENDE[K][2], TR.RENDE[K][3], _nm(outro)))
    return out


# ---------- a prata (nunca nasce) ----------
def _teto(E, eu, R):
    s = (_dia(E) - 1) // 7; t = R.get('teto')
    if not t or t[0] != s: t = R['teto'] = [s, 0]
    return t


def _ganha(E, eu, R, n, usado, lid=None, pid=None, todo=True):
    """n de prata à bolsa dele, de um lugar ou de uma pessoa: cortado pelo que há e pelo teto da semana. Devolve (efeitos, o que passou)"""
    t = _teto(E, eu, R); quem = lid or pid
    ha = (_prata_lugar(E, lid) if lid else E['gente'][pid]['moedas']) - usado.get(quem, 0)
    lim = 12 + E['gente'][eu].get('nivel', 1) // 5 - t[1]
    if lid: lim = min(lim, max(1, int(_prata_lugar(E, lid) // 100)))      # 1% do caixa; a loja pequena paga ao menos 1
    n = int(max(0, min(n, lim if todo else n, ha)))
    if not n: return [], 0
    usado[quem] = usado.get(quem, 0) + n; t[1] += n if todo else 0
    sai = ['estoque', lid, 'prata', 'soma', -n] if lid else ['pessoa', pid, 'moedas', 'soma', -n]
    return [sai, ['pessoa', eu, 'moedas', 'soma', n]], n


# ---------- o que cada um rende na semana ----------
class _C:
    """a semana que se monta: um evento só"""
    def __init__(s, E, eu):
        s.E, s.eu = E, eu; s.R = renda(E, eu); s.ef = []; s.usado = {}; s.guarda = dict(_m(E, eu).get('oficina_guarda') or {}); s.g0 = dict(s.guarda); s.carga = dict(E['gente'][eu].get('carga') or {})
        s.bolsa = E['gente'][eu]['moedas']; s.fora = {}; s.depois = []; s.fim = []
    def paga(s, n, lid=None, pid=None):
        """ele paga n do bolso dele ao lugar ou à pessoa; False se não tem"""
        if s.bolsa < n: return False
        s.bolsa -= n; s.ef.extend([['pessoa', s.eu, 'moedas', 'soma', -n], ['estoque', lid, 'prata', 'soma', n] if lid else ['pessoa', pid, 'moedas', 'soma', n]]); return True
    def ganha(s, n, **k):
        ef, q = _ganha(s.E, s.eu, s.R, n, s.usado, **k); s.ef += ef; return q
    def tira(s, lid, bem, n):
        """até n unidades da coleta do ermo"""
        ha = (s.E['lugares'][lid].get('coleta') or {}).get(bem, 0) - s.usado.get((lid, bem), 0); n = int(max(0, min(n, ha)))
        if n: s.usado[(lid, bem)] = s.usado.get((lid, bem), 0) + n; s.ef.append(['lugar', lid, 'coleta.' + bem, 'soma', -n])
        return n
    def toma(s, lid, bem, n=1):
        """n do celeiro do lugar, contando o que esta semana já tirou dali; False se falta"""
        q = ('celeiro', lid, bem)
        if (s.E['lugares'][lid].get('estoque') or {}).get(bem, 0) - s.usado.get(q, 0) < n: return False
        s.usado[q] = s.usado.get(q, 0) + n; s.ef.append(['estoque', lid, bem, 'soma', -n]); return True
    def pega(s, bem, n, lid, r=None):
        """n de matéria dele para a bancada de `lid`: o que deixou com o aprendiz, a guarda da oficina e, se ele está lá, a carga. False se falta"""
        aqui = _onde(s.E, s.eu) == lid; dado = (r or {}).get('metal') or {}
        if dado.get(bem, 0) + s.guarda.get(bem, 0) + (s.carga.get(bem, 0) if aqui else 0) < n: return False
        q = min(n, dado.get(bem, 0)); n -= q
        if q: r['metal'] = {b: v for b, v in dict(dado, **{bem: dado[bem] - q}).items() if v > 0}
        q = min(n, s.guarda.get(bem, 0)); n -= q
        if q: s.guarda[bem] -= q
        if n: s.carga[bem] -= n; s.ef.append(['pessoa', s.eu, 'carga.' + bem, 'soma', -n])
        return True
    def fecha(s, texto):
        if s.guarda != s.g0: s.ef.append(_pm(s.eu, 'oficina_guarda', {k: v for k, v in s.guarda.items() if v > 0} or None))
        if s.R != renda(s.E, s.eu): s.ef.append(_poe_renda(s.eu, s.R))
        _ap(s.E, 'servico', s.ef, texto, s.eu)
        for f in s.depois: f()


def _castigo(R): return R.setdefault('castigo', {})      # o que a quebra tira: fica na pessoa, com trato ou sem


def _tira_k(E, R, K):
    r = R.pop(K, None) or {}; R.setdefault('acabou', {})[K] = _dia(E); _cala_quebra(R, K)
    if K == 'banco': _espera(R, r.get('onde'), r.get('metal'))                                 # o que é dele e ainda está do outro lado espera por ele lá
    if K == 'meia': _espera(R, r.get('casa'), r.get('guarda'))
    if K == 'parte':
        for lid, v in (r.get('deve') or {}).items():
            if v >= 100: _espera(R, lid, {'prata': int(v // 100)})
    if K == 'corvo' and r.get('achados'): _nota(R, _dia(E), 'com o corvo se foram os achados: ' + '; '.join(TR.ACHADO[x['k']][0] for x in r['achados']), 60)
    if K == 'bigorna_rua' and r.get('deve') and _vivo(E, r.get('com')): R['conta'] = dict(R.get('conta') or {}, **{r['com']: (R.get('conta') or {}).get(r['com'], 0) + r['deve']})


def _colhe(c):
    """o que ficou de um trato acabado, no lugar onde ele está agora"""
    E, R = c.E, c.R; lid = _onde(E, c.eu); q = (R.get('espera') or {}).get(lid)
    if q:
        n = c.ganha(q['prata'], lid=lid) if q.get('prata') else 0; bens = {b: v for b, v in q.items() if b != 'prata' and v > 0}
        for b, v in bens.items(): c.ef.append(['pessoa', c.eu, 'carga.' + b, 'soma', v])
        if n or bens: _nota(R, _dia(E), f"o que ficou guardado para você {_em(E, lid)}: " + ', '.join([f'{v} de {_est().nome_bem(b)}' for b, v in bens.items()] + ([f'{n} de prata'] if n else [])))
        R['espera'].pop(lid); _espera(R, lid, {'prata': q['prata'] - n} if q.get('prata', 0) > n else {})
    for k, v in list((R.get('conta') or {}).items()):
        if not _vivo(E, k): R['conta'].pop(k); _nota(R, _dia(E), f'{_nome(E, k)} morreu devendo a você {v} de prata')
        elif E['gente'][k]['lugar'] == lid and (n := c.ganha(v, pid=k)): R['conta'][k] = v - n; _nota(R, _dia(E), f'{_nome(E, k)} paga {n} de prata do que ainda lhe devia'); R['conta'][k] or R['conta'].pop(k)
    if R.get('conta') == {}: R.pop('conta')
    c.ef += _pega_pecas(E, c.eu, R)


def _guardadas(E, eu, r):
    """as peças que o aprendiz guardou para ele e ainda não entregou: [iid]"""
    return [i for i in r.get('guardadas') or [] if (it := E['itens']['itens'].get(i)) and (it.get('dono') or it.get('corpo')) == r['com']]


def _entrega_guardadas(E, eu, R, r):
    """as peças guardadas passam à mão dele, se ele está lá: os efeitos"""
    L = _guardadas(E, eu, r) if _onde(E, eu) == r['onde'] else []
    if L: _nota(R, _dia(E), f"o que {_nome(E, r['com'])} guardou para você está na sua mão: " + ', '.join(E['itens']['itens'][i]['nome'] for i in L))
    r['guardadas'] = [i for i in _guardadas(E, eu, r) if i not in L]
    return [['item', i, 'dono', 'poe', eu] for i in L]


def _com_ele(E, K, r):
    it = E['itens']['itens'].get(r.get('iid')) if K == 'meia' else None
    return f"; {it['nome']}, que era sua, ficou junto do corpo" if it and (it.get('dono') or it.get('corpo')) == r['com'] else ''


def _larga_guardadas(E, eu, R, r):
    """o fim do trato com peças na guarda: entrega, se ele está lá; senão ficam com o aprendiz, e se diz"""
    ef = _entrega_guardadas(E, eu, R, r)
    if r['guardadas']:
        R['pecas'] = dict(R.get('pecas') or {}, **{i: [r['com'], r['onde']] for i in r['guardadas']})
        _nota(R, _dia(E), f"{_nome(E, r['com'])} ainda guarda o que é seu: " + ', '.join(E['itens']['itens'][i]['nome'] for i in r['guardadas']) + '. Volta à sua mão quando você passar por lá', 95); r['guardadas'] = []
    return ef


def _pega_pecas(E, eu, R):
    """a peça que ficou com quem foi aprendiz (ou junto do corpo) volta à mão dele, no lugar onde ela está: os efeitos"""
    ef = []; aqui = _onde(E, eu)
    for i, (com, lid) in list((R.get('pecas') or {}).items()):
        it = E['itens']['itens'].get(i); onde = E['gente'][com]['lugar'] if _vivo(E, com) else lid
        if not it or (it.get('dono') or it.get('corpo')) != com: R['pecas'].pop(i); _nota(R, _dia(E), f"{it['nome'] if it else 'uma peça sua'} já não está com {_nome(E, com)}", 95)
        elif onde == aqui: R['pecas'].pop(i); ef.append(['item', i, 'dono', 'poe', eu]); _nota(R, _dia(E), f"{it['nome']}, que {_nome(E, com)} guardava, está na sua mão")
    if R.get('pecas') == {}: R.pop('pecas')
    return ef


def _solta_ajudante(E, eu, r):
    """o preparo de ajudante volta ao que era antes do aprendiz"""
    return [_pm(eu, 'prep_ajudante', r.get('prep_antes'))] if r.get('prep') and _m(E, eu).get('prep_ajudante') == r['prep'] else []


def _r_banco(c, r):
    E, eu, R = c.E, c.eu, c.R; com = r['com']; lid = r['onde']
    if _oficina(E, eu) != lid: return
    if not c.paga(3, lid=lid): c.fora['banco'] = 'certo'; _nota(R, _dia(E), f'{_nome(E, com)} ficou sem pão nesta semana'); return
    c.ef.append(['pessoa', com, 'treino.forja', 'soma', 8])
    def sobe():
        import oficio; oficio.sobe(E, com, 'forja')
    c.depois.append(sobe)
    cat = 2 if 'segredo' in r['licoes'] else 1
    tem_ = _m(E, eu).get('prep_ajudante')
    if tem_ is None or tem_ < cat:      # o ajudante que alcança menos cede a vez ao aprendiz
        if not r.get('prep'): r['prep_antes'] = tem_
        c.ef.append(_pm(eu, 'prep_ajudante', cat)); r['prep'] = cat
    c.ef += _entrega_guardadas(E, eu, R, r)
    if 'malho' not in r['licoes']: return
    semana = (_dia(E) - 1) // 7
    n = 2 if r['mao'] == 'aperto' else 1 if r['mao'] == 'justo' or semana % 2 == 0 else 0
    obras = [0] * n + ([1] if 'segredo' in r['licoes'] and semana % 4 == 0 else [])
    rs = _sorte(E, f'banco|{eu}'); seq = 0
    for i, q in enumerate(obras):
        bem = f'metal:{q}'
        if c.pega(bem, 2, lid, r): pass
        elif q == 0 and par(R, 'banco', 'meia') and c.tira(R['meia']['onde'], R['meia']['bem'] + ':0', 2) == 2: pass      # banco + meia: do veio ao banco
        elif q: continue                                                                              # a peça a mais, da Incomum: sem metal dela, só não sai
        else: c.fora['banco'] = 'dobra'; _nota(R, _dia(E), f'{_nome(E, com)} varre, e se aborrece: falta metal na oficina (`passivas.py deixa metal:0 n=N`, lá)'); continue
        import pecas, itens, mercado
        x = pecas.obra(E, com, q, lid, rs)
        cat_sai = x['cat']
        if cat_sai is None and _erro_parede(E, E['gente'][eu]) and par(R, 'banco', 'erro_guardado', E, E['gente'][eu]): cat_sai = q      # o erro na parede
        if cat_sai is None: _nota(R, _dia(E), f'{_nome(E, com)} perdeu o metal numa obra que não saiu'); continue
        L = [itens.item('arma', min(cat_sai, 2), familia=f) for f in rs.sample(TR.ARMAS_APRENDIZ, len(TR.ARMAS_APRENDIZ))]
        it = max(L, key=lambda x: mercado.paga_peca(E, com, x, lid)) if mercado.tem_mercado(E, lid) else L[0]      # faz o que falta na loja dali: a que ela paga melhor hoje
        it['feito_por'] = com; it['historia'].append(f'obra de {_nome(E, com)}, na oficina de {_nome(E, eu)}'); seq += 1
        iid = f"i{E['itens']['seq'] + seq:04d}"
        val = 0 if r.get('guardar') and len(r['guardadas']) < 3 else mercado.paga_peca(E, com, it, lid) if mercado.tem_mercado(E, lid) else 0
        val = int(min(val, _prata_lugar(E, lid) - c.usado.get(lid, 0))); meu = c.ganha(val // 2, lid=lid) if val > 1 else 0
        if not meu:                                                                                   # guardada, ou a loja não paga a parte dele hoje: a peça não se dá
            it['dono'] = eu if _onde(E, eu) == lid else com; c.ef.append(['item', 'nasce', it]); r['guardadas'] += [iid] if it['dono'] == com else []
            _nota(R, _dia(E), f"{_nome(E, com)} fez {it['nome']}: " + ('é sua' if it['dono'] == eu else 'fica guardada na oficina até você voltar'))
        else:
            it['onde'] = lid; c.ef.append(['item', 'nasce', it])
            dele = int(min(val - val // 2, _prata_lugar(E, lid) - c.usado.get(lid, 0)))
            if dele > 0: c.usado[lid] = c.usado.get(lid, 0) + dele; c.ef.extend([['estoque', lid, 'prata', 'soma', -dele], ['pessoa', com, 'moedas', 'soma', dele]])
            _nota(R, _dia(E), f'{_nome(E, com)} vendeu uma peça: {meu} de prata para você')


def _paginas(E, lid):
    """as páginas que há onde a pessoa vive: matéria de nome até a Rara, do lugar dela ou dos ermos vizinhos"""
    try: import tabelas_materiais as TM
    except ModuleNotFoundError: return []
    perto = {lid, *(E['lugares'][lid].get('vizinhos') or [])}
    onde = perto | {E['lugares'].get(x, {}).get('habitat') for x in perto}
    return [f'mat/{n}@{u}' for n, m in sorted(TM.MATERIAL.items()) if m.get('cat', 9) <= 2 and onde & set(m.get('onde') or ()) for u in ('arma', 'veste', 'ferramenta')]


PERIODO = {'folga': 56, 'justo': 28, 'aperto': 14}      # de quantos em quantos dias alguém manda notícia


def _r_punho(c, r):
    E, eu, R = c.E, c.eu, c.R; q = sorted(k for k in R.get('quem') or {} if _vivo(E, k))
    import caderno
    for ch, d in list((R.get('ensinadas') or {}).items()):              # o que se ensina deixa de ser seu
        if d is None or _dia(E) - d < 28: continue
        R['ensinadas'][ch] = None; lv = _est().da_etapa('lacos_var')
        alvos = [k for k in _gente(E, E['gente'][eu]['lugar']) if E['gente'][k].get('papel') == 'ferreiro'] + ([lv.rival_de(E)] if lv and hasattr(lv, 'rival_de') else [])
        for k in dict.fromkeys(x for x in alvos if x and _vivo(E, x)): c.ef += caderno.aprende(E, k, ch)
    if not q or _dia(E) < (R.get('castigo') or {}).get('calado', 0) or _dia(E) - r.get('ult', 0) < PERIODO[r['mao']]: return      # (variedade)
    r['ult'] = _dia(E); rs = _sorte(E, f'punho|{eu}'); quem = rs.choice(q); lid = E['gente'][quem]['lugar']
    L = [x for x in _paginas(E, lid) if not caderno.sabe(E['gente'][eu], x)]
    lugares = {E['gente'][k]['lugar'] for k in q}
    if len(q) >= 6 and len(lugares) >= 4 and not caderno.sabe(E['gente'][eu], f'lugar/{lid}'): L.append(f'lugar/{lid}')
    if L:
        ch = rs.choice(L); c.ef += caderno.aprende(E, eu, ch, f'mandado por {_nome(E, quem)}'); _nota(R, _dia(E), f'{_nome(E, quem)} mandou uma página nova para o caderno')
    else: c.ef.append(['pessoa', eu, 'treino.forja', 'soma', 10]); _nota(R, _dia(E), f'{_nome(E, quem)} mandou o jeito dele com o fole: 10 de treino de forja')
    any(c.toma(lid, b) for b in ('metal:0', 'couro:0', 'madeira:0'))


def _paga_parte(c, r, lid):
    n = int((r.get('deve') or {}).get(lid, 0) // 100)
    if n and (q := c.ganha(n, lid=lid)): r['deve'][lid] -= 100 * q; _nota(c.R, _dia(c.E), f"a sua parte, {_em(c.E, lid)}: {q} de prata" + (f" (ficam {n - q} para depois)" if n > q else ''))


def _r_parte(c, r):
    aqui = _onde(c.E, c.eu)
    if aqui in (r.get('deve') or {}): _paga_parte(c, r, aqui)


def _r_fica(c, r):
    E, eu, R = c.E, c.eu, c.R; iid = r['iid']; lid = r['onde']; it = E['itens']['itens'].get(iid)
    caiu = bool(it) and not _vivo(E, r['com']) and (it.get('dono') or it.get('corpo')) == r['com']      # morreu quem respondia por ela, e a peça ficou junto do corpo
    if not it or not caiu and it.get('dono') in (eu, None): c.fim.append('fica'); _nota(R, _dia(E), f"{_nm('fica')} acabou: a peça já não está {_em(E, lid)}"); return
    if caiu:                                                       # o lugar põe outro no posto
        g = min(_gente(E, lid), key=lambda k: (E['gente'][k].get('papel') not in TR.PAPEL_GUARDIAO, k), default=None)
        if not g: c.fim.append('fica'); _nota(R, _dia(E), f"{_nm('fica')} acabou: {_nome(E, r['com'])} morreu, e não há quem responda por {it['nome']}", 95); return
        c.ef.append(['item', iid, 'dono', 'poe', g]); _nota(R, _dia(E), f"{_nome(E, r['com'])} morreu: agora quem responde por {it['nome']} é {_nome(E, g)}"); r['com'] = g
    cur, mx = it['dur']; semana = (_dia(E) - 1) // 7
    c.toma(lid, 'comida')
    c.ef.append(['item', iid, 'dur', 'soma', -1])
    if cur <= 1: c.fim.append('fica'); _nota(R, _dia(E), f"{it['nome']}, que ficou {_em(E, lid)}, se gastou até o fim"); return
    if r.get('familia') == 'brasa' and (r['mao'] != 'folga' or semana % 2 == 0):
        import corpo
        for k in _gente(E, lid):
            if E['gente'][k]['feridas']: c.ef += corpo._repouso(E['gente'][k], k, 2 if r['mao'] == 'aperto' else 1)
    if r.get('fama_ate') and _dia(E) >= r['fama_ate']: c.ef.append(['pessoa', eu, 'fama', 'soma', -1]); r['fama_ate'] = None
    if not r.get('nomeada') and _dia(E) - r['idade'] >= 182:
        r['nomeada'] = True; c.ef.append(['item', iid, 'nome', 'poe', f"a Guarda de {E['lugares'][lid]['nome']}"]); _nota(R, _dia(E), f"{_em(E, lid)}, já dão um nome à sua peça")
    if par(R, 'banco', 'fica') and R['banco']['onde'] == lid and _dia(E) - (r.get('zelo') or 0) >= 28: r['zelo'] = _dia(E); r['passo'] = 0 if r['passo'] < 2 else 2      # o aprendiz pole


def paga_bigorna(mao, socio, fora):      # (variedade)
    n = TR.BIGORNA[mao] if fora else TR.BIGORNA[mao] // 2
    return n // 2 if socio else n      # metade da paga é a parte dele, para sempre


def parte_pct(R, mao):      # (variedade)
    """o % de cada revenda que de fato chega a ele"""
    return 3 * TR.MAO[mao][0] / (2 if (R.get('castigo') or {}).get('metade') else 1)


def mao_diz(E, R, K, mao):      # (variedade)
    """o que a mão rende HOJE, com o que o sócio, o falsário ou o silêncio já tiraram"""
    t = TR.MAO_DIZ[K][mao]; C = R.get('castigo') or {}; r = R.get(K) or {}
    if K == 'bigorna_rua' and r.get('socio'): return f'{paga_bigorna(mao, True, True)} por semana que você passa fora, {paga_bigorna(mao, True, False)} em casa (a outra metade é {"da sócia" if _mulher(E, r.get("com")) else "do sócio"})' + (', só para a semana da oficina' if mao == 'folga' else '')
    if K == 'parte' and C.get('metade'): return f'{parte_pct(R, mao):g}'.replace('.', ',') + '% de cada revenda (metade da parte é do falsário)' + (', e a loja paga menos pelas peças que você mesmo vende' if mao == 'aperto' else '')
    if K == 'punho' and C.get('calado', 0) > _dia(E): return t + f", mas nenhuma antes do Dia {C['calado']}"
    if K == 'ouvido' and r.get('mudo', 0) > _dia(E): return t + f", calado até o Dia {r['mudo']}"
    return t


def _r_bigorna_rua(c, r):
    E, eu, R = c.E, c.eu, c.R; com = r['com']; lid = r['onde']
    if _oficina(E, eu) != lid: return
    fora = _onde(E, eu) != lid; pede = paga_bigorna(r['mao'], r.get('socio'), fora)      # (variedade)
    if not fora and r['deve'] and r['mao'] != 'folga' and (n := c.ganha(r['deve'], pid=com)): r['deve'] -= n; _nota(R, _dia(E), f'{_nome(E, com)} entrega o que ficou: {n} de prata')
    vende = int(max(0, min(pede, 8 if fora else 4, (_prata_lugar(E, lid) - c.usado.get(lid, 0)) // 25)))      # ele vive do que forja ali: a loja lhe compra a obra da semana, do caixa dela, e nunca mais que a paga do justo
    bolsa = E['gente'][com]['moedas'] - c.usado.get(com, 0); v = int(min(pede, vende + max(0, bolsa - r['deve']))); r['usa'] = v > 0      # o que ele tem, tirado o que já entregou e o que já prometeu, mais a obra desta semana
    if v <= 0: _nota(R, _dia(E), f'{_nome(E, com)} não teve com que pagar a semana da bigorna, e não a usa'); return
    if vende: c.usado[lid] = c.usado.get(lid, 0) + vende; c.usado[com] = c.usado.get(com, 0) - vende; bolsa += vende; c.ef.extend([['estoque', lid, 'prata', 'soma', -vende], ['pessoa', com, 'moedas', 'soma', vende]])
    antes = r['deve']; r['deve'] += v; a = _m(E, eu).get('oficina_paga')
    if r['deve'] >= 5 and bolsa >= 5 and isinstance(a, int) and a <= _dia(E) + 7:      # primeiro a semana da oficina; o resto fica devido a você
        r['deve'] -= 5; bolsa -= 5; c.usado[com] = c.usado.get(com, 0) + 5; c.ef.extend([['pessoa', com, 'moedas', 'soma', -5], ['estoque', lid, 'prata', 'soma', 5], _pm(eu, 'oficina_paga', a + 7)])
    r['deve'] = max(min(r['deve'], max(0, bolsa)), min(antes, r['deve']))      # não promete o que não tem na bolsa
    if r['mao'] == 'folga': r['deve'] = min(r['deve'], 5)      # na folga é só a semana da oficina
    if _dia(E) - r['ult'] >= 91:                      # uma estação
        r['ult'] = _dia(E)
        it = next(((i, x) for i, x in sorted(E['itens']['itens'].items()) if x.get('dono') == eu and x.get('dur') and 0 < x['dur'][0] < x['dur'][1] and not (_oc(E).get(f'peca/{i}') or {}).get('partida')), None)
        if it: q = it[1]['dur'][1] - it[1]['dur'][0]; c.ef.append(['item', it[0], 'dur', 'soma', q]); c.depois.append(lambda: G.avisa('conserto', E, com, it[0], q)); _nota(R, _dia(E), f"{_nome(E, com)} consertou {it[1]['nome']}, sem paga")
        if not (par(R, 'punho', 'bigorna_rua') and com in (R.get('quem') or {})):
            import caderno
            pg = sorted(k for k in (_m(E, eu).get('caderno') or {}) if k.startswith(('mat/', 'liga/')))
            if pg: c.ef += caderno.aprende(E, com, _sorte(E, f'espia|{eu}').choice(pg))


def _r_cadeira(c, r):
    if r['mao'] != 'aperto' or r.get('serviu') == r.get('rodada'): return      # a rodada é da semana em que ele se sentou
    r['rodada'] = r.get('serviu')
    if not c.paga(4, lid=r['onde']): c.fora['cadeira'] = 'dobra'; _nota(c.R, _dia(c.E), 'faltaram os 4 de prata da rodada, e a mesa reparou')


def fato(E, tipo, alvo, rs):
    """um fato VERDADEIRO sobre o assunto, de hoje: (texto, o que a mentira troca)"""
    d = _dia(E)
    if tipo == 'pessoa':
        if not _vivo(E, alvo): return f'no Dia {d}, contam que {_nome(E, alvo)} morreu', None
        lid = _onde(E, alvo); com = [k for k in _gente(E, E['gente'][alvo]['lugar'], (alvo,))]
        return f"no Dia {d}, {_nome(E, alvo)} estava {_em(E, lid)}" + (f', perto de {_nome(E, rs.choice(com))}' if com else ''), 'pessoa'
    if tipo == 'estrada': return f"no Dia {d}, contavam {int(E['lugares'][alvo].get('bando') or 0)} homens no bando d{E['lugares'][alvo]['nome'][:1]}{E['lugares'][alvo]['nome'][1:]}", 'bando'
    if tipo == 'bem':
        import mercado; lid, bem = alvo.split('|', 1)
        return f"no Dia {d}, {_em(E, lid)}: {int((E['lugares'][lid].get('estoque') or {}).get(bem, 0))} de {_est().nome_bem(bem)} na loja, a {mercado.preco(E, lid, bem) or 0:.1f} de prata", 'bem'
    q = next((k for k in _gente(E, alvo) if E['gente'][k].get('papel') in ('senhor', 'capitão', 'ancião')), None)
    return f"no Dia {d}, {_em(E, alvo)}: " + (f'quem manda é {_nome(E, q)}, e está lá' if q else 'não há quem mande à vista'), 'casa'


def _troca(E, tipo, alvo, rs):
    """o mesmo fato, falso: outro lugar, outro número (sempre algo que se pode conferir)"""
    d = _dia(E); outros = sorted(k for k, l in E['lugares'].items() if l.get('pop'))
    if tipo == 'pessoa': return f"no Dia {d}, {_nome(E, alvo)} estava {_em(E, rs.choice([x for x in outros if x != _onde(E, alvo)]))}"
    if tipo == 'estrada': l = E['lugares'][alvo]; return f"no Dia {d}, contavam {int(l.get('bando') or 0) + rs.randint(4, 9)} homens no bando d{l['nome'][:1]}{l['nome'][1:]}"
    if tipo == 'bem':
        lid, bem = alvo.split('|', 1); return f"no Dia {d}, {_em(E, lid)}: {int((E['lugares'][lid].get('estoque') or {}).get(bem, 0)) * 2 + 7} de {_est().nome_bem(bem)} na loja"
    return f"no Dia {d}, {_em(E, alvo)}: quem mandava saiu da terra há uma semana"


def _r_ouvido(c, r):
    E, eu, R = c.E, c.eu, c.R; com = r['com']
    if r.get('mudo', 0) > _dia(E) or not r.get('assuntos') or _dia(E) - r.get('ult', 0) < (14 if r['mao'] == 'folga' else 7): return
    if not c.paga(2, pid=com): _nota(R, _dia(E), 'sem os 2 de prata, o ouvido não manda nada'); return
    import regiao
    r['ult'] = _dia(E); lid = E['gente'][com]['lugar']; r['onde'] = lid; dias = regiao.saltos(E, lid, so_abertas=False).get(_onde(E, eu), 7)
    for i, (tipo, alvo) in enumerate(r['assuntos'][:2 if r['mao'] == 'aperto' else 1]):
        rs = _sorte(E, f'ouvido|{eu}|{i}'); t, q = fato(E, tipo, alvo, rs)
        falso = q is not None and rs.random() < (0, .25, .5)[r['passo']]
        if falso: t = _troca(E, tipo, alvo, rs)
        r.setdefault('vem', []).append(dict(d=_dia(E) + dias, t=t, falso=falso))
    if _dia(E) - r['idade'] >= 182 and not r.get('sozinho'):
        import gente
        z = next((k for k in sorted(E['gente']) if _vivo(E, k) and gente.afeto(E, k, eu)[1] >= 60), None)
        if z: r['sozinho'] = True; r['vem'].append(dict(d=_dia(E) + dias, t=f'você não perguntou, mas {_nome(E, z)} anda {_em(E, _onde(E, z))} e não lhe quer bem', falso=False))
    import gente
    for k in _gente(E, lid, (com,)):
        if gente.afeto(E, k, eu)[1] >= 60: c.ef += _lembra(E, k, eu, 'soube onde anda quem manda escutar atrás da porta', -1); break


def _r_meia(c, r):
    E, eu, R = c.E, c.eu, c.R; com = r['com']; ermo = r['onde']; it = E['itens']['itens'].get(r['iid'])
    if not it or it.get('dono') != com or it['dur'][0] <= 0: _nota(R, _dia(E), f"{_nome(E, com)} está sem ferramenta: o veio espera. Outra, forjada por você, põe o trabalho de pé: `passivas.py deixa ITEM`, {_em(E, r['casa'])}"); return
    mao = r['mao']; bem = r['bem'] + ':0'; meu = {'folga': 1, 'justo': 2, 'aperto': 3}[mao]
    if r.get('metade', 0) > _dia(E): meu = 1
    ha = (E['lugares'][ermo].get('coleta') or {}).get(bem, 0)
    if par(R, 'meia', 'deixa_um', E, E['gente'][eu]): ha -= 1                                    # a pedra em cima
    total = int(max(0, min(2 * meu, ha)))
    if not total: _nota(R, _dia(E), f"o veio, {_em(E, ermo)}, não deu nada"); return
    total = c.tira(ermo, bem, total); meu = (total + 1) // 2; ele = total - meu
    if mao == 'aperto' and _sorte(E, f'meia|{eu}').randrange(6) == 0 and c.tira(ermo, r['bem'] + ':1', 1): r['guarda'][r['bem'] + ':1'] = r['guarda'].get(r['bem'] + ':1', 0) + 1; meu -= 1
    if meu > 0:
        if _oficina(E, eu): c.guarda[bem] = c.guarda.get(bem, 0) + meu
        else: r['guarda'][bem] = r['guarda'].get(bem, 0) + meu
    if _oficina(E, eu):
        for b, n in r['guarda'].items(): c.guarda[b] = c.guarda.get(b, 0) + n
        r['guarda'] = {}
    _da_meia(c, r)
    if ele: c.ef.append(['estoque', r['casa'], bem, 'soma', ele])
    c.ef.append(['item', r['iid'], 'dur', 'soma', -min(it['dur'][0], 2 if mao == 'aperto' else 1)])
    if (n := _aguenta(E, r) - 1) in (0, 3): _nota(R, _dia(E), f"{it['nome']}, com {_nome(E, com)}, " + (f'só aguenta mais {n} semanas' if n else 'se gastou') + f": `passivas.py deixa ITEM`, {_em(E, r['casa'])}, troca por outra")
    if mao == 'aperto':
        r['fundo'] += 1
        if r['fundo'] in (6, 10):
            import caderno, tabelas_segredo as TS
            seg = (getattr(TS, 'PASSIVAS_RENDA', {}) or {}).get('fundo', {})
            txt = 'o mineiro conta onde deixou a pedra' if r['fundo'] == 10 and par(R, 'meia', 'deixa_um', E, E['gente'][eu]) else seg.get(r['fundo'], 'há mais alguma coisa lá embaixo')
            c.ef += caderno.aprende(E, eu, f'lugar/{ermo}', txt); _nota(R, _dia(E), f'{_nome(E, com)}: {txt}')


def _aguenta(E, r):
    """por quantas semanas a ferramenta do mineiro ainda dá trabalho"""
    it = E['itens']['itens'].get(r['iid']); return -(-it['dur'][0] // (2 if r['mao'] == 'aperto' else 1)) if it and it.get('dono') == r['com'] else 0


def _da_meia(c, r):
    if r.get('guarda') and _onde(c.E, c.eu) == r['casa']:
        c.ef += [['pessoa', c.eu, 'carga.' + b, 'soma', n] for b, n in r['guarda'].items()]
        _nota(c.R, _dia(c.E), f"{_nome(c.E, r['com'])} entrega a sua metade: " + ', '.join(f'{n} de {_est().nome_bem(b)}' for b, n in r['guarda'].items())); r['guarda'] = {}


def _comida(c, n):
    """n de comida dele (a carga, a guarda, ou comprada no lugar)"""
    E, eu = c.E, c.eu
    if c.carga.get('comida', 0) >= n: c.carga['comida'] -= n; c.ef.append(['pessoa', eu, 'carga.comida', 'soma', -n]); return True
    if c.guarda.get('comida', 0) >= n: c.guarda['comida'] -= n; return True
    lid = E['gente'][eu]['lugar']
    if c.bolsa >= n and c.toma(lid, 'comida', n): return c.paga(n, lid=lid)
    return False


def _r_corvo(c, r):
    E, eu, R = c.E, c.eu, c.R; lid = r['onde']; n = 2 if 'Corvo' in E['lugares'][lid]['nome'] else 1
    if not _comida(c, n):
        if c.paga(1, lid=lid): _nota(R, _dia(E), 'sem comida no beiral, o corvo levou uma prata da sua bolsa')
        return
    r['comeu'] += 1
    if len(r['achados']) >= 6: _nota(R, _dia(E), 'o ninho está cheio: o corvo come, e não traz mais nada (`passivas.py achado N devolve|guarda|usa`)'); return
    if r['comeu'] <= 4: return
    if r['mao'] == 'folga' and r['comeu'] % 2: return
    casa = r.get('casa') if r['mao'] == 'aperto' else None
    donos = [casa, casa] if _vivo(E, casa) else None
    for i in range(2 if donos else 1):
        rs = _sorte(E, f'corvo|{eu}|{i}'); L = _gente(E, lid)
        if not L and not donos: return
        dono = donos[i] if donos else rs.choice(L); k = rs.choice(sorted(TR.ACHADO)); prata = 0
        if k == 'moeda':
            dono = casa if donos else max(L, key=lambda x: (E['gente'][x]['moedas'], x))
            prata = c.ganha(rs.randint(1, 3), pid=dono)
            if not prata: continue
        if len(r['achados']) < 6: r['achados'].append(dict(k=k, dono=dono, d=_dia(E), prata=prata)); _nota(R, _dia(E), f'o corvo deixou no beiral {TR.ACHADO[k][0]} (`passivas.py achado {len(r["achados"])} devolve|guarda|usa`)')


_RENDE_F = {'banco': _r_banco, 'punho': _r_punho, 'parte': _r_parte, 'fica': _r_fica, 'bigorna_rua': _r_bigorna_rua, 'cadeira': _r_cadeira, 'ouvido': _r_ouvido, 'meia': _r_meia, 'corvo': _r_corvo}


def _mao_de_fora(c):
    """quem lhe quer mal, a até 3 estradas: o passo daquela semana é certo num combinado (o de aperto primeiro)"""
    E, eu, R = c.E, c.eu, c.R
    if _dia(E) - R.get('fora', -99) < 28: return
    import gente, regiao
    perto = regiao.saltos(E, E['gente'][eu]['lugar'], so_abertas=False)
    def ali(k): return _vivo(E, k) and perto.get(E['gente'][k].get('lugar'), 99) <= 3
    lv = _est().da_etapa('lacos_var'); rival = lv.rival_de(E) if lv and hasattr(lv, 'rival_de') else None
    mal = next((k for k in sorted(E['gente']) if ali(k) and gente.afeto(E, k, eu)[1] >= 60), None)
    if rival and ali(rival): pref = ('banco', 'parte')
    elif mal: pref = {'senhor': ('fica',)}.get(E['gente'][mal].get('papel'), ('cadeira', 'pe_fogo'))
    else: return
    A = {K: r for K, r in ativos(R).items() if r['passo'] < 2 and not r.get('quebrou') and _dia(E) >= r.get('sem_passo_ate', 0)}      # o ano sem sobressalto e o sócio valem também contra quem lhe quer mal
    if not A: return
    K = min(A, key=lambda k: (A[k]['mao'] != 'aperto', k not in pref, A[k]['d'], k))
    R['fora'] = _dia(E); c.fora['__'] = K


def _semana(E, eu):
    c = _C(E, eu); R = c.R
    if not ativos(R) and not R.get('espera') and not R.get('conta') and not R.get('pecas'): return
    for K, r in ativos(R).items():
        if K != 'fica' and r.get('com') and not _vivo(E, r['com']): c.fim.append(K); c.ef += _fecha_caixa(E, r, 'c'); _nota(R, _dia(E), f"{_nm(K)} acabou: {_nome(E, r['com'])} morreu" + _com_ele(E, K, r), 95); continue
        if f := _RENDE_F.get(K): f(c, r)
    for K in c.fim:
        if K == 'banco': c.ef += _solta_ajudante(E, eu, R[K]) + _larga_guardadas(E, eu, R, R[K])
        if K == 'fica': c.ef += _desfaz_fica(E, eu, R, R[K])
        _tira_k(E, R, K)
    c.fim = []; _colhe(c)
    if _livre(E, eu) and not _est().preso_ou_sumido(E, eu):      # nada anda nem quebra enquanto ele não pode responder
        _mao_de_fora(c)
        q = None
        A = ativos(R)
        def P(K):
            f = c.fora.get(K)
            if par(R, 'bigorna_rua', 'ouvido') and K == 'bigorna_rua' and _onde(E, eu) != R[K]['onde']: f = 'meio'
            return pct(R[K], _dia(E), f)
        dados = {K: _sorte(E, f'passo|{K}|{eu}').randrange(100) for K in sorted(A)}                    # rola o de TODOS, sempre
        rastro = c.fora.get('__')
        if rastro in A: _passo(E, eu, R, rastro, A[rastro], True)
        else: q = anda(A, R.get('ult'), _dia(E), dados.get, P)
        if q and q[1] == 'passo': _passo(E, eu, R, q[0], A[q[0]])
        if q and q[1] == 'quebra': c.depois.append(lambda: _abre_quebra(E, eu, q[0]))
    c.fecha(f"a semana dos combinados de {E['gente'][eu]['nome']}")


# ---------- a quebra ----------
def _frase(E, K, r, t): return _g_(E, r.get('com'), t).format(com=_nome(E, r.get('com')) if r.get('com') else 'ele', lid=_em(E, r['onde']) if r.get('onde') in E['lugares'] else '')


def _abre_quebra(E, eu, K):
    import caixa
    R = renda(E, eu); r = R.get(K)
    if not r: return
    t, a, b, c = TR.QUEBRA[K]; t = _frase(E, K, r, t); a, b, c = (_g_(E, r.get('com'), x) for x in (a, b, c)); prazo = _dia(E) + (1 if K == 'meia' else 7)
    de = r['com'] if _vivo(E, r.get('com')) else r['onde']
    ef = {l: [_poe(f'passivas/quebra/{K}', dict(letra=l, dia=_dia(E)))] for l in 'abc'}
    xid = caixa.nova(E, de, t, prazo, dict(a=a, b=b, c=c), ef, 'c', motivo=_nm(K), tipo='caixa')
    R = renda(E, eu); R[K]['quebrou'] = xid or True; R['ult'] = _dia(E); R[K]['prazo'] = prazo; R[K]['soube'] = min(R[K]['soube'], _dia(E))      # sem caixa, responde-se por `acaba`, com o mesmo prazo
    _nota(R, _dia(E), f'{_nm(K)}: {t}. Até o Dia {prazo}: `passivas.py acaba {K} a|b|c`; quem cala fica com a c', 97)
    _ap(E, 'servico', [_poe_renda(eu, R)], f"{_nm(K)}: {t}", eu)


def _fecha_caixa(E, r, letra):
    x = (E['mundo'].get('caixa') or {}).get(r.get('quebrou')) if isinstance(r.get('quebrou'), str) else None
    return [['mundo', 'caixa', r['quebrou'], 'fim', 'poe', letra]] if x and x.get('fim') is None else []


def _desfaz_fica(E, eu, R, r, tira=False):
    """o que a peça que fica dava ao lugar e a ele, desfeito: o único fim dela, em todo caminho (largar, ceder, perder, gastar-se, virar a porta, a herança que não passa). `tira`: ele a leva de volta, e depois de 182 dias a gente se magoa"""
    ef = [_poe(f"peca/{r['iid']}.fica", None)] + (_fama(E, eu, -1) if r.get('fama_ate') and _vivo(E, eu) else [])
    if r.get('familia') == 'fundo' and r['onde'] in E['lugares']: ef.append(['lugar', r['onde'], 'resiste', 'poe', max(0, (E['lugares'][r['onde']].get('resiste') or 0) - 1)])
    if tira and _magoa_fica(E, r):
        for k in _gente(E, r['onde']): ef += _lembra(E, k, eu, 'levou de volta a peça que era do lugar', -3)
    r['fama_ate'] = None; return ef


def _magoa_fica(E, r): return _dia(E) - r['idade'] >= 182


def _aqui(E, eu, lid): return _onde(E, eu) == lid and _livre(E, eu)


def _blocos(E, eu, n, texto, esforco='pesado', dorme=None):
    import ato
    if n: ato.passa(E, eu, n, 'servico', esforco=esforco, dorme=dorme, texto=texto, para=False)      # o custo dito é cobrado inteiro


def _fama(E, pid, n):
    f = E['gente'][pid].get('fama') or 0; n = max(n, -f) if n < 0 else n
    return [['pessoa', pid, 'fama', 'soma', n]] if n else []


def _outro_dono(E, eu, lid):
    """quem leva a peça: senhor, ladino, ou quem houver longe dali"""
    for papel in (('senhor', 'ladino'), None):
        L = [k for k in sorted(E['gente']) if _vivo(E, k) and not E['gente'][k].get('jogador') and (papel is None or E['gente'][k].get('papel') in papel) and E['gente'][k].get('lugar') != lid]
        if L: return _sorte(E, f'levam|{eu}').choice(L)


def _alcanca(E, eu, K, r, letra):
    """a saída que se faz com as mãos ou com a cara pede estar lá; a c, que é não ir, vale de qualquer lugar"""
    if letra == 'c' or r.get('com') and not _vivo(E, r['com']): return
    if K in ('banco', 'bigorna_rua', 'cadeira', 'pe_fogo', 'corvo'):
        _aqui(E, eu, r['onde']) or _nao(f"isso se faz lá, {_em(E, r['onde'])}; de longe, só a saída c")
    else: _est().presente(E, eu, 'resolver um trato')


def _sai(E, eu, K, letra, op):
    """a saída da quebra (pela letra, pelo prazo ou por `acaba`). Devolve a frase"""
    R = renda(E, eu); r = R.get(K)
    if not r: return 'Já não há esse combinado.'
    if _sem_teto(E, eu, K, r): _orfaos(E, eu); return f"{_nm(K)} acabou, sem mágoa: a oficina {_est().de(E, r['onde'])} já não é sua."
    junto = [k for k in ativos(R) if k != K]
    _alcanca(E, eu, K, r, letra)
    p = E['gente'][eu]; com = r.get('com'); lid = r.get('onde'); ef = _fecha_caixa(E, r, letra); d = _dia(E); t = TR.QUEBRA[K]['abc'.index(letra) + 1]
    cedo = not r.get('quebrou')          # no passo 2, antes da quebra: escolhe-se sem perder o que ela tomaria
    def zera(): r.update(passo=0, d=d, idade=d, soube=None, quebrou=None, sinal=None); r.pop('sabia', None)
    def fim(): _tira_k(E, R, K)
    dito = _g_(E, com, t).split(' (')[0].split(': ')[0]      # o que se escolheu, sem o preço que a pergunta já disse
    L = [f'{_nm(K)}.' if cedo and (letra == 'c' and K != 'banco' or K == 'pe_fogo') else f'{_nm(K)}: {dito}.']; rs = _sorte(E, f'sai|{K}|{eu}|{letra}'); gasta = 0; depois = []
    if com and not _vivo(E, com) and K != 'fica':
        fim(); L.append(f'{_nome(E, com)} morreu: acabou, sem mágoa' + _com_ele(E, K, r) + '.')
    elif cedo and letra == 'c' and K not in ('banco',):
        if K in ('meia', 'fica') and (E['itens']['itens'].get(r['iid']) or {}).get('dono') == com: ef.append(['item', r['iid'], 'dono', 'poe', eu]); L.append(f"{E['itens']['itens'][r['iid']]['nome']} volta à sua mão.")
        magoa = K == 'fica' and _magoa_fica(E, r)
        if K == 'fica': ef += _desfaz_fica(E, eu, R, r, True)
        fim(); L.append('Acabou antes de quebrar' + (', e a gente do lugar não gosta.' if magoa else ', sem perda.'))
    elif K == 'banco':
        if letra == 'a':
            zera(); r['sem_passo_ate'] = d + 364; r['nome_dele'] = True; ef += _fama(E, com, 1) + _lembra(E, com, eu, 'pôs o meu nome na porta', 2)
        elif letra == 'b':
            vilas = [v for v, l in sorted(E['lugares'].items()) if l.get('pop') and v != lid and not any(E['gente'][k].get('papel') == 'ferreiro' for k in _gente(E, v))] or [lid]
            v = rs.choice(vilas); ef += [['pessoa', com, 'lugar', 'poe', v], ['pessoa', com, 'papel', 'poe', 'ferreiro']] + _lembra(E, com, eu, 'soltou-me com um martelo dele', 2)
            R.setdefault('soltos', {})[com] = d; fim(); L.append(f"{_nome(E, com)} vai ser {'ferreira' if _mulher(E, com) else 'ferreiro'} {_em(E, v)}.")
        else:
            if rs.random() >= 1 - TR.BANCO_FICA / 10: r.update(passo=1, d=d, soube=d, quebrou=None); r.pop('sabia', None); L.append(f'{_nome(E, com)} fica, e cala.')      # (variedade) segurar antes de quebrar rola o mesmo dado
            else:
                g = [E['itens']['itens'][i]['nome'] for i in _guardadas(E, eu, r)][:1]; r['guardadas'] = (r.get('guardadas') or [])[1:] if g else r.get('guardadas') or []
                ef += _farpa(E, com, eu, 'largou', 'segurou-me quando eu quis o meu nome'); fim(); L.append(f'{_nome(E, com)} vai embora na mesma noite' + (f', e leva {g[0]}, da guarda.' if g else '.'))
        if not isinstance(R.get('banco'), dict): ef += _solta_ajudante(E, eu, r) + _larga_guardadas(E, eu, R, r)
    elif K == 'punho':
        q = [k for k in R.get('quem') or {} if _vivo(E, k)]
        if letra == 'a':
            (not q or any(_aqui(E, eu, E['gente'][k]['lugar']) for k in q)) or _nao('refazer a lição é na praça de quem aprendeu: ' + ', '.join(sorted({_em(E, E['gente'][k]['lugar']) for k in q})))
            gasta = 3 if q else 0
            for k in q: ef += _lembra(E, k, eu, 'foi à praça refazer a lição', 2)
            zera()
        elif letra == 'b':
            z = rs.choice(q) if q else None
            if z: ef += _farpa(E, z, eu, 'largou', 'negou que me ensinou', 5); R['quem'].pop(z); L.append(f'{_nome(E, z)} não esquece.')
            zera(); _castigo(R)['calado'] = d + 91      # (variedade) fora do trato: largar e refazer não devolve
        else: ef += _fama(E, eu, -3); zera(); _castigo(R)['desconto'] = d + 91; L.append('Fama −3, e por 91 dias a loja paga 10% menos pelas suas peças.')
    elif K == 'parte':
        if letra == 'a': gasta = 3; zera()
        elif letra == 'b': gasta = 8; zera(); _castigo(R)['velhas'] = E['itens']['seq']      # as de antes (o número delas) não pagam mais
        else: zera(); _castigo(R)['metade'] = True; L.append('Daqui em diante a sua parte é a metade.')
    elif K == 'fica':
        iid = r['iid']; it = E['itens']['itens'][iid]
        if letra == 'a':
            _aqui(E, eu, lid) or _nao(f'ficar e guardar pede estar {_em(E, lid)}')
            gasta = 3 * M.BLOCOS_DIA; chance = .75 if par(R, 'banco', 'fica') else .6
            if rs.random() < chance: zera(); L.append(f"Levantam e vão embora: a peça é do lugar.")
            else: letra = 'c'; L.append('Não bastou.')
        if letra == 'b':
            s = next((k for k in _gente(E, lid) if E['gente'][k].get('papel') == 'senhor'), None) or _outro_dono(E, eu, lid)
            ef += [['item', iid, 'dono', 'poe', s]] + _lembra(E, s, eu, 'me cedeu a peça quando pedi', 3)
            for k in _gente(E, lid, (s,)): ef += _lembra(E, k, eu, 'entregou a peça que era do lugar', -2)
            ef += _desfaz_fica(E, eu, R, r); fim(); L.append(f"{it['nome']} passa a {_nome(E, s)}, e a gente do lugar não gosta.")
        elif letra == 'c':
            s = _outro_dono(E, eu, lid); ef += [['item', iid, 'dono', 'poe', s]] + _desfaz_fica(E, eu, R, r); fim(); L.append(f"{it['nome']} segue no mundo, com dono novo.")
    elif K == 'pe_fogo':
        if cedo: fim(); L.append('O fogo se apaga antes de pegar.')
        else:
            salva = []
            viz = next((k for k in (R.get('banco', {}).get('com'),) if _vivo(E, k)), None) or next(iter(_gente(E, lid)), None)
            dois = par(R, 'pe_fogo', 'corvo'); quer = [letra] + (['b' if letra != 'b' else 'c'] if dois else [])
            soltas = [i for i, it in sorted(E['itens']['itens'].items()) if it.get('dono') == eu and not it.get('uso') and it.get('dur') and it['dur'][0] > 0]
            if 'b' in quer and soltas:
                nobre = [i for i in soltas if _familia(E, i) in ('brasa', 'brejo')]
                salva = [op.get('peca') if op.get('peca') in soltas else max(soltas, key=lambda i: (E['itens']['itens'][i].get('cat', 0), i))] + nobre[:1]
            ardeu = [i for i in soltas if i not in salva and _onde(E, eu) == lid]
            for i in ardeu: ef.append(['item', i, 'dur', 'soma', -E['itens']['itens'][i]['dur'][0]])
            if ardeu: L.append('Ardem: ' + ', '.join(E['itens']['itens'][i]['nome'] for i in ardeu) + '.')
            if salva: L.append('Salva-se: ' + ', '.join(E['itens']['itens'][i]['nome'] for i in salva) + '.')
            g_ = _m(E, eu).get('oficina_guarda')
            mt = (R.get('banco') or {}).get('metal') if (R.get('banco') or {}).get('onde') == lid else None; tudo = {b: (g_ or {}).get(b, 0) + (mt or {}).get(b, 0) for b in [*(g_ or {}), *(mt or {})]}
            if 'c' not in quer and tudo:
                if g_: ef.append(_pm(eu, 'oficina_guarda', None))
                if mt: R['banco']['metal'] = {}
                L.append('Arde a guarda: ' + ', '.join(f'{n} de {_est().nome_bem(b)}' for b, n in tudo.items()) + '.')
            elif g_: ef.append(_pm(eu, 'oficina_guarda', None)); _espera(R, lid, g_); L.append('Salva-se a guarda, e espera por você no lugar.')
            if viz and 'a' in quer: ef += _lembra(E, viz, eu, 'me tirou do fogo antes de salvar o que era dele', 5)
            elif viz and letra == 'c' and rs.random() < .5: ef += [['ferida', viz, 'abre', 'braços', True]] + _farpa(E, viz, eu, 'largou', 'deixou-me no fogo'); L.append(f'{_nome(E, viz)} sai do fogo com os braços queimados.')
            fim()
            def queima():
                import quedas
                for x in quedas.tira_oficina(E, eu, 'fogo'): L.append(x)
            depois.append(queima)
    elif K == 'bigorna_rua':
        if letra == 'a': zera(); r['socio'] = True; r['sem_passo_ate'] = 10 ** 6
        elif letra == 'b':
            import caderno
            pg = sorted(k for k in (_m(E, eu).get('caderno') or {}) if k.startswith(('mat/', 'liga/')))
            h = next(iter(_gente(E, lid, (com,))), None)
            if pg and h: ef += caderno.aprende(E, h, rs.choice(pg))
            ef += _farpa(E, com, eu, 'largou', 'pôs-me na rua'); fim()
        else:
            g_ = _m(E, eu).get('oficina_guarda') or {}
            if g_: _espera(R, lid, g_); ef.append(_pm(eu, 'oficina_guarda', None)); L.append(f'O que estava na oficina espera por você {_em(E, lid)}.')
            if v := R.pop('venda', None): R['conta'] = dict(R.get('conta') or {}, **{v['de']: (R.get('conta') or {}).get(v['de'], 0) + v['resta']})      # a venda de antes, ainda não quitada, vira dívida
            R['venda'] = dict(de=com, resta=150, d=d); ef += [_pm(eu, 'oficina_propria', None), _pm(eu, 'oficina_paga', None)] + _lembra(E, com, eu, 'me vendeu a oficina em parcelas', 3); fim()
    elif K == 'cadeira':
        if letra == 'a': z = next(iter(_gente(E, lid)), None); ef += _lembra(E, z, eu, 'pagou o meu copo em vez de brigar', 3); fim(); R['acabou'][K] = d + 63
        elif letra == 'b':
            if rs.random() < .5 + (p['atributos'].get('Carisma', 50) - 50) / 200: zera(); L.append('O outro se levanta.')
            else: fim(); R['acabou'][K] = d + 63; L.append('Quem se levanta é você.')
        else: ef += _fama(E, eu, -1); fim(); L.append('Fama −1.')
    elif K == 'ouvido':
        if letra == 'a':
            _aqui(E, eu, E['gente'][com]['lugar']) or _nao(f"ir buscar pede estar {_em(E, E['gente'][com]['lugar'])}")
            para = _abrigo(E, eu, com) or _nao(f'não há estrada por onde tirar {_nome(E, com)} dali')
            gasta = M.BLOCOS_DIA; L.append(f'{_nome(E, com)} vai morar {_em(E, para)}.')
            ef += [['pessoa', com, 'lugar', 'poe', para]] + _lembra(E, com, eu, 'foi me buscar', 3); fim()
        elif letra == 'b':
            p['moedas'] >= 1 or _nao('não há prata para a fiança')
            n = min(p['moedas'], rs.randint(20, 60))
            if n: ef += [['pessoa', eu, 'moedas', 'soma', -n], ['estoque', E['gente'][com]['lugar'], 'prata', 'soma', n]]
            zera(); r['mudo'] = d + 28; L.append(f'Fiança: {n} de prata.')
        else:
            L.append(f'{_nome(E, com)} conta tudo o que escutava para você.')
            for tipo, alvo in r.get('assuntos') or []:
                if tipo == 'pessoa': ef += _lembra(E, alvo, eu, 'mandava me escutar atrás da porta', -5)
            ef += _farpa(E, com, eu, 'largou', 'disse que não me conhecia'); fim()
    elif K == 'meia':
        if letra == 'a': return _cava(E, eu, op)
        if letra == 'b':
            n = min(4, p['moedas'] // 5)
            n or _nao('um braço custa 5 de prata, e não há')
            L.append(f'{n} braço{"s" if n > 1 else ""} por {5 * n} de prata.')
            ef += [['pessoa', eu, 'moedas', 'soma', -5 * n], ['estoque', r['casa'], 'prata', 'soma', 5 * n]]
            if any(rs.random() < .15 for _ in range(n)): zera(); L.append(f'{_nome(E, com)} sai com vida.')
            else: ef += [['pessoa', com, 'estado', 'poe', 'morto']]; fim(); L.append(f'{_nome(E, com)} não saiu' + _com_ele(E, K, r) + '.')
        elif _onde(E, eu) not in (lid, r['casa']) and rs.random() < .4: zera(); L.append(f'O lugar cavou por ele: {_nome(E, com)} saiu com vida.')
        else:
            z = next((k for k in _gente(E, r['casa'], (com,))), None)
            ef += [['pessoa', com, 'estado', 'poe', 'morto']] + (_farpa(E, z, eu, 'largou', 'deixou o nosso debaixo da pedra') if z else []); fim(); L.append(f'{_nome(E, com)} não saiu' + _com_ele(E, K, r) + '.')
    elif K == 'corvo':
        if letra == 'a':
            bolsa = p['moedas']
            for x in r['achados']:
                n = min(x.get('prata') or 0, bolsa) if _vivo(E, x['dono']) else 0
                if n: bolsa -= n; ef += [['pessoa', eu, 'moedas', 'soma', -n], ['pessoa', x['dono'], 'moedas', 'soma', n]]
                ef += _lembra(E, x['dono'], eu, 'devolveu na praça o que era meu', -1 if d - x['d'] > 7 else 1)
            if bolsa < p['moedas']: L.append(f"Voltam {p['moedas'] - bolsa} de prata aos donos.")
            r['achados'] = []; zera()
        elif letra == 'b':
            if rs.random() >= .5: ef += _fama(E, eu, -2); L.append('Não colou: ficam chamando você de ladrão por uns dias.')
            zera()
        else: fim()
    if isinstance(R.get(K), dict): R[K]['quebrou'] = None; _cala_quebra(R, K)
    ef.append(_poe_renda(eu, R))
    _ap(E, 'mestre', ef, f"{_nm(K)}: {TR.QUEBRA[K]['abc'.index(letra) + 1]}", eu)
    for f in depois: f()
    _orfaos(E, eu)
    if q := [_nm(k) for k in junto if k in TR.DA_OFICINA and k not in renda(E, eu)]: L.append(f"Com a oficina acaba também: {', '.join(q)}.")
    if gasta: _blocos(E, eu, gasta, f"{p['nome']} resolve: {_nm(K)}", dorme='chao' if K == 'fica' else None, esforco='nada' if K == 'fica' else 'pesado')
    return ' '.join(L)


def _cava(E, eu, op):
    """a galeria caída: um bloco pesado por chamada; 6 blocos de ar"""
    R = renda(E, eu); r = R['meia']; com = r['com']; ermo = r['onde']
    _aqui(E, eu, ermo) or _aqui(E, eu, r['casa']) or _nao(f'para cavar é preciso estar {_em(E, r["casa"])}')
    ajuda = [k for k in str(op.get('com') or '').split(',') if k and k != com and _vivo(E, k) and E['gente'][k].get('lugar') in (ermo, r['casa'])][:3]
    r['ar'] = r.get('ar', 0) + 1; rs = _sorte(E, f'cava|{eu}|{r["ar"]}')
    chance = min(95, 15 + 5 * len(ajuda) + 5 * _mao_ofi(E['gente'][eu], 'coleta'))
    ef = []; L = []
    if rs.randrange(10) == 0: ef.append(['ferida', eu, 'abre', 'braços', False]); L.append('Cai mais teto: você se fere.')
    if rs.randrange(100) < chance:
        ef += _fecha_caixa(E, r, 'a'); r.update(passo=0, d=_dia(E), idade=_dia(E), soube=None, quebrou=None, sinal=None, ar=0); _cala_quebra(R, 'meia'); ef += _lembra(E, com, eu, 'cavou com as mãos até me tirar', 5); L.append(f'{_nome(E, com)} sai da terra com vida.')
    elif r['ar'] >= 6:
        ef += _fecha_caixa(E, r, 'a') + [['pessoa', com, 'estado', 'poe', 'morto']]; _tira_k(E, R, 'meia'); L.append(f'O ar acabou. {_nome(E, com)} não saiu' + _com_ele(E, 'meia', r) + '.')
    else: L.append(f'Mais um bloco de pedra fora do caminho ({r["ar"]} de 6; chance {chance} em 100 por bloco).')
    _ap(E, 'mestre', ef + [_poe_renda(eu, R)], f"{E['gente'][eu]['nome']} cava na galeria caída", eu)
    _blocos(E, eu, 1, f"{E['gente'][eu]['nome']} cava na galeria")
    return ' '.join(L)


# ---------- o dia ----------
def _ofertas(E, eu):
    """a oferta respondida com a letra a (passivas.oferta só anota): cumpre-se quando ele está onde a coisa se fecha, em até 14 dias"""
    for K in TR.RENDE:
        x = _oc(E).get(f'passivas/letra/{K}')
        if not isinstance(x, dict) or x.get('letra') != 'a': continue
        feito = isinstance(renda(E, eu).get(K), dict)
        if not feito and K != 'fica':
            op = {'com': x['de']} if K in ('banco', 'parte', 'bigorna_rua', 'ouvido', 'meia') and _vivo(E, x.get('de')) else {}
            try: fez = aceita(E, eu, K, op); feito = True; R = renda(E, eu); _nota(R, _dia(E), fez, 70); _ap(E, 'servico', [_poe_renda(eu, R)], 'o trato se fechou', eu)
            except SystemExit as nao: por = str(nao).removesuffix(' Nada mudou.').rstrip('.')
        if feito or K == 'fica' or _dia(E) - x.get('dia', 0) >= 14:
            _ap(E, 'mestre', [_poe(f'passivas/letra/{K}', None)], '(segredo do Mestre) o trato respondido', eu)
            if K != 'fica' and not feito: R = renda(E, eu); _nota(R, _dia(E), f'o trato de {_nm(K)} passou, não se fechou a tempo: {por}', 70); _ap(E, 'servico', [_poe_renda(eu, R)], 'um trato que passou', eu)
            if K == 'fica' and not feito: R = renda(E, eu); _nota(R, _dia(E), 'para deixar a peça: `passivas.py deixa ITEM`'); _ap(E, 'servico', [_poe_renda(eu, R)], 'a peça que fica pede a escolha', eu)


def virada(E):
    """as letras, o que vence hoje e a semana. Quem chama (passivas.virada) já conferiu G.vale e chama por último"""
    if not G.vale(E): return
    est = _est(); eu = est.eu(E)
    if not eu or not _vivo(E, eu): return
    antes = renda(E, eu).get('notas') or []
    _vira(E, eu)
    if _vivo(E, eu): _ao_turno(E, eu, antes)      # tudo o que a virada tem a dizer chega ao turno, e a MESA e `ver` o repetem


def _calou(E, oque, nao): E['turno'].setdefault('notas', []).append(f'(só o Mestre) os combinados: {oque} não se fez: {nao}')


def _vira(E, eu):
    _orfaos(E, eu); _ofertas(E, eu)
    for K in TR.RENDE:
        x = _oc(E).get(f'passivas/quebra/{K}')
        if not isinstance(x, dict) or 'letra' not in x: continue
        _ap(E, 'mestre', [_poe(f'passivas/quebra/{K}', None)], '(segredo do Mestre) a resposta se cumpre', eu)
        r = renda(E, eu).get(K)
        if not r or not r.get('quebrou') or (K == 'meia' and x['letra'] == 'a'): continue      # a letra a da galeria é cavar, um bloco por chamada
        try: _conta_saida(E, eu, _sai(E, eu, K, x['letra'], {}))
        except SystemExit as nao:                                           # o que não cabe hoje não acontece, e ele fica sabendo por quê
            R = renda(E, eu); _nota(R, _dia(E), f"{_nm(K)}: {str(nao).removesuffix(' Nada mudou.')} Até o Dia {r.get('prazo', _dia(E))}: `passivas.py acaba {K} {x['letra']}`; depois, vale a c", 95); _ap(E, 'servico', [_poe_renda(eu, R)], 'a resposta que não coube', eu)
    for K, r in ativos(renda(E, eu)).items():                               # a caixa venceu e não sobrou letra: quem cala é a c (a da galeria a, sem cavar, também)
        x = (E['mundo'].get('caixa') or {}).get(r.get('quebrou')) if isinstance(r.get('quebrou'), str) else None
        if K not in renda(E, eu): continue                                    # acabou agora mesmo, junto com a oficina
        if r.get('quebrou') and r.get('prazo', 0) < _dia(E) and (x is None or x.get('fim') is not None):
            try: _conta_saida(E, eu, 'Ninguém respondeu a tempo. ' + _sai(E, eu, K, 'c', {}))
            except SystemExit as nao: _calou(E, f'a saída de {_nm(K)}', nao)
    try: _diario(E, eu)
    except SystemExit as nao: _calou(E, 'o dia', nao)
    if (_dia(E) - 1) % 7 == 0:
        try: _semana(E, eu)
        except SystemExit as nao: _calou(E, 'a semana', nao)


def _conta_saida(E, eu, t):
    """o fim de uma quebra que ninguém viu acabar na hora: a pessoa, a peça e a prata que se foram ficam ditas"""
    if _vivo(E, eu): R = renda(E, eu); _nota(R, _dia(E), t, 95); _ap(E, 'servico', [_poe_renda(eu, R)], t, eu)


def _diario(E, eu):
    c = _C(E, eu); R = c.R; d = _dia(E); p = E['gente'][eu]
    r = R.get('pe_fogo')
    if r and r.get('fogo') == d - 1 and r['mao'] != 'folga' and p['feridas'] and any(True for _ in p['feridas']):
        import corpo; c.ef += corpo._repouso(p, eu, 1)
    r = R.get('ouvido')
    if r and r.get('vem'):
        chegou = [x for x in r['vem'] if x['d'] <= d]
        r['vem'] = [x for x in r['vem'] if x['d'] > d]
        for x in chegou: _nota(R, d, f"do ouvido: {x['t']}"); r['ultimo'] = x['t']
    r = R.get('cadeira')
    if r and r.get('sentou') == d - 1 and r.get('serviu') != (d - 1) // 7:
        r['serviu'] = (d - 1) // 7
        if r['mao'] != 'folga' or (d // 7) % 2 == 0:
            for i in range(2 if r['mao'] == 'aperto' else 1): _vem(c, r, i)
    r = R.get('corvo')
    if r:
        for x in r['achados']:
            if d - x['d'] >= 28 and not x.get('gritou') and _vivo(E, x['dono']): x['gritou'] = True; _nota(R, d, f"{_nome(E, x['dono'])} pergunta em voz alta, na praça, por {TR.ACHADO[x['k']][0]}")
        novos = [y for y in ativos(R).values() if y['passo'] >= 2 and y.get('soube') and y['soube'] <= d and r.get('viu', 0) < y['soube']]
        if novos: r['viu'] = max(y['soube'] for y in novos); _nota(R, d, 'o corvo não voltou ao telhado esta noite')      # uma vez por sinal, e não toda noite
    v = R.get('venda')
    if v and d - v['d'] >= 7:
        if _vivo(E, v['de']):
            v['d'] = d; n = c.ganha(min(15, v['resta']), pid=v['de'], todo=False); v['resta'] -= n
            if n: _nota(R, d, f"{_nome(E, v['de'])} paga {n} de prata pela oficina" + (f": faltam {v['resta']}" if v['resta'] > 0 else ', e está quite'))
            if v['resta'] <= 0: R.pop('venda')
        else: R.pop('venda'); _nota(R, d, f"{_nome(E, v['de'])} morreu devendo {v['resta']} de prata pela oficina", 70)
    for k, desde in list((R.get('soltos') or {}).items()):
        if not _vivo(E, k): R['soltos'].pop(k); continue
        if d - desde >= 364:
            R['soltos'][k] = d
            L = [x for x in _paginas(E, E['gente'][k]['lugar']) if x not in (_m(E, eu).get('caderno') or {})]
            if L:
                import caderno; c.ef += caderno.aprende(E, eu, _sorte(E, f'solto|{k}').choice(L), f'mandado por {_nome(E, k)}'); _nota(R, d, f'{_nome(E, k)} mandou a página do ano')
    r = R.get('banco')
    if r and r.get('guardadas'): c.ef += _entrega_guardadas(E, eu, R, r)
    if R.get('espera') or R.get('conta') or R.get('pecas'): _colhe(c)
    c.fecha(f"o dia dos combinados de {p['nome']}")


def _vem(c, r, i):
    """quem vem à cadeira"""
    E, eu, R = c.E, c.eu, c.R; lid = r['onde']; rs = _sorte(E, f'vem|{eu}|{i}'); d = _dia(E)
    L = _gente(E, lid, (r.get('taverneiro'),))
    pesos = [(k, w * (2 if k == 'juizo' and par(R, 'cadeira', 'fiel_balanca', E, E['gente'][eu]) else 1)) for k, w in TR.VEM if k != r.get('ultimo') and (k != 'juizo' or _oc(E).get(f'novelo/{lid}')) and (k != 'fregues' or isinstance(_m(E, eu).get('encomendas'), dict))]
    k = rs.choices([x for x, _ in pesos], [w for _, w in pesos])[0]; r['ultimo'] = k
    q = rs.choice(L) if L else None
    if not q: k = 'ninguem'
    if par(R, 'parte', 'cadeira') and rs.randrange(3) == 0: R['parte']['zelo'] = d; _nota(R, d, 'um freguês traz à mesa uma peça, para perguntar se é sua')
    if k == 'fregues':
        m = _m(E, eu).get('encomendas')
        if isinstance(m, dict) and m.get('prox', 0) > d: c.ef.append(_pm(eu, 'encomendas', dict(m, prox=d)))
        c.ef += _lembra(E, q, eu, 'me ouviu na mesa dele sobre uma encomenda', 1); t = f'{_nome(E, q)} quer encomendar, e diz baixo que tem com que pagar'
    elif k == 'recado':
        al = _est().da_etapa('alma'); s = al.sinal_t(E, q) if al and hasattr(al, 'sinal_t') else 'anda diferente'
        t = f'deixam um recado sobre {_nome(E, q)}: {s}'
    elif k == 'juizo':
        al = _est().da_etapa('alma')
        if al and hasattr(al, 'novelo_ef'): c.ef += al.novelo_ef(E, lid, rs.choice((-1, 1))) or []
        t = 'dois que não se falam querem que você decida'
    elif k == 'fome':
        if (E['gente'][eu].get('carga') or {}).get('comida', 0) >= 1: c.ef += [['pessoa', eu, 'carga.comida', 'soma', -1]] + _lembra(E, q, eu, 'me deu pão sem eu ter com que pagar', 3); t = f'{_nome(E, q)} pede pão, e leva 1 da sua comida'
        else: t = f'{_nome(E, q)} pede pão, e você não tem'
    elif k == 'de_fora':
        import caderno
        outro = rs.choice(sorted(x for x, l in E['lugares'].items() if l.get('pop') and x != lid))
        v = _p1('verdade'); t = v(E, outro, rs) if v else fato(E, 'casa', outro, rs)[0]
        c.ef += caderno.aprende(E, eu, f'lugar/{outro}', t); t = f'um forasteiro conta: {t}'
    else:
        if E['gente'][eu]['corpo']['cansaco'] > 0: c.ef.append(['pessoa', eu, 'cansaco', 'soma', -min(2, E['gente'][eu]['corpo']['cansaco'])])
        t = 'ninguém vem: noite boa'
    _nota(R, d, t)


FRIO = 'o fogo não acendeu: falta 1 de carvão ou 2 de lenha (3 ou 6, no aperto), na carga, na oficina ou na loja'


def bloco(E, pid, esforco, dorme):
    """(no evento do bloco) as noites na oficina, o fogo, a cadeira"""
    if not G.vale(E) or pid != _est().eu(E) or not _vivo(E, pid): return []
    p = E['gente'][pid]; R = renda(E, pid); d = _dia(E); aqui = _onde(E, pid); of = _oficina(E, pid); ef = []; mudou = False
    r = R.get('pe_fogo')
    if dorme and of and aqui == of:
        noites = R.setdefault('noites', [])
        if d not in noites: R['noites'] = (noites + [d])[-28:]; mudou = True
        if r and r['onde'] == of and r.get('fogo') != d:
            guarda = dict(_m(E, pid).get('oficina_guarda') or {}); quanto = [('carvão', 3 if r['mao'] == 'aperto' else 1), ('lenha', 6 if r['mao'] == 'aperto' else 2)]
            achou = next(((b, n) for b, n in quanto if (p.get('carga') or {}).get(b, 0) >= n), None)
            if achou: ef.append(['pessoa', pid, 'carga.' + achou[0], 'soma', -achou[1]])
            elif achou := next(((b, n) for b, n in quanto if guarda.get(b, 0) >= n), None): guarda[achou[0]] -= achou[1]; ef.append(_pm(pid, 'oficina_guarda', guarda))
            else:
                achou = next(((b, n) for b, n in quanto if (E['lugares'][of].get('estoque') or {}).get(b, 0) >= n and p['moedas'] >= n), None)
                if achou: ef += [['estoque', of, achou[0], 'soma', -achou[1]], ['pessoa', pid, 'moedas', 'soma', -achou[1]], ['estoque', of, 'prata', 'soma', achou[1]]]
            if achou: r['fogo'] = d; r['frios'] = 0; mudou = True
            elif not any(x[0] == d and x[1] == FRIO for x in R.get('notas') or []): _nota(R, d, FRIO); mudou = True
    elif dorme and r and r['onde'] == of:
        r['frios'] = min(99, r.get('frios', 0) + 1); mudou = True
        costume = len([x for x in R.get('noites') or [] if d - x <= 42]) >= 20
        if costume and r['frios'] <= 14 * 4 and r['frios'] % 4 == 0: ef.append(['pessoa', pid, 'cansaco', 'soma', 1])
    if not dorme and esforco in ('nada', 'leve', 'descanso') and E['relogio']['bloco'] >= M.BLOCOS_DIA - 2 and any(E['gente'][k].get('papel') == 'taverneiro' for k in _gente(E, aqui)):
        s = (d - 1) // 7; t = R.setdefault('tav', {}).setdefault(aqui, [])
        if s not in t: R['tav'][aqui] = (t + [s])[-6:]; mudou = True
        c = R.get('cadeira')
        if c and c['onde'] == aqui and c.get('sentou') != d: c['sentou'] = d; mudou = True
    if r and esforco == 'pesado' and r.get('fogo') in (d, d - 1) and aqui == r['onde'] and p['corpo']['cansaco'] and any(isinstance(o, dict) and o.get('quem') == pid for o in (E['itens'].get('obras') or {}).values()):
        n = r.get('leves', 0) if r.get('obra_dia') == d else 0                                        # o primeiro bloco da obra, com o fogo aceso na véspera, não cansa
        if n < (2 if r['mao'] == 'aperto' else 1):
            r['obra_dia'] = d; r['leves'] = n + 1; mudou = True; ef.append(['pessoa', pid, 'cansaco', 'soma', -min(2, p['corpo']['cansaco'])])
    if mudou: ef.append(_poe_renda(pid, R))
    return ef


def fogo_conta(E, pid):
    """pe_fogo + mao_brasa: a noite ao pé do fogo conta como dia de fogo"""
    if not G.vale(E) or pid not in E['gente']: return False
    R = renda(E, pid); r = R.get('pe_fogo')
    return bool(r and r.get('fogo') == _dia(E) and par(R, 'pe_fogo', 'mao_brasa', E, E['gente'][pid]))


def primeiro_bloco(E, pid, v):
    if not G.vale(E) or pid != _est().eu(E): return []
    A = ativos(renda(E, pid)); q = [_nm(K) for K, r in A.items() if K != 'ouvido' and r.get('onde') == E['gente'][pid]['lugar']]
    return [f"Ficam sem você: {', '.join(q)}."] if q else []


def chega(E, pid):
    """o que espera por ele neste lugar"""
    if not G.vale(E) or pid != _est().eu(E) or not _vivo(E, pid): return []
    c = _C(E, pid); R = c.R; lid = _onde(E, pid); L = []; antes = list(R.get('notas') or [])
    if r := R.get('parte'):
        if lid in (r.get('deve') or {}): _paga_parte(c, r, lid)
    if (r := R.get('bigorna_rua')) and r['onde'] == lid and r.get('deve') and _vivo(E, r['com']):
        n = c.ganha(r['deve'], pid=r['com']); r['deve'] -= n
        if n: _nota(R, _dia(E), f"{_nome(E, r['com'])} entrega o que ficou: {n} de prata")
    if r := R.get('meia'): _da_meia(c, r)
    if (r := R.get('fica')) and r['onde'] == lid and r.get('mesa') != _dia(E) and (E['lugares'][lid].get('estoque') or {}).get('comida', 0) >= 1:
        if r.get('familia') == 'brasa' and E['gente'][pid]['feridas']:
            import corpo; c.ef += corpo._repouso(E['gente'][pid], pid, 1)
        r['mesa'] = _dia(E); c.ef += [['estoque', lid, 'comida', 'soma', -1]] + ([['pessoa', pid, 'fome', 'soma', -min(2, E['gente'][pid]['corpo']['fome'])]] if E['gente'][pid]['corpo']['fome'] else [])
        _nota(R, _dia(E), f'{_em(E, lid)} há mesa e cama sem pagar')
    if (r := R.get('banco')) and r.get('guardadas'): c.ef += _entrega_guardadas(E, pid, R, r)
    if R.get('espera') or R.get('conta') or R.get('pecas'): _colhe(c)
    L = [x[1] for x in R.get('notas') or [] if x not in antes]
    c.fecha(f"{E['gente'][pid]['nome']} recebe o que o esperava {_em(E, lid)}")
    return L


# ---------- a bancada ----------
def obra_abre(E, pid, o):
    """blocos a mais: a bigorna é de dois, com ele em casa"""
    if not G.vale(E) or pid not in E['gente']: return 0
    r = renda(E, pid).get('bigorna_rua')
    return 1 if r and not _sem_teto(E, pid, 'bigorna_rua', r) and r.get('usa', True) and _onde(E, pid) == r['onde'] and (o or {}).get('lid', r['onde']) == r['onde'] else 0


def obra_mostra(E, pid, o):
    if not G.vale(E) or pid not in E['gente']: return []
    L = ['A bigorna é de dois: +1 bloco nesta obra.'] if obra_abre(E, pid, o) else []
    if (r := renda(E, pid).get('pe_fogo')) and _onde(E, pid) == r['onde'] == _oficina(E, pid): L.append('Com o fogo aceso na véspera, o primeiro bloco do dia não cansa.')
    return L


# ---------- a peça ----------
def vendida(E, pid, iid, lid): return []          # a parte paga na REVENDA (peca.revendida); a venda dele à loja não muda nada aqui


def feito(E, iid):
    """a peça com feito contado paga em dobro na próxima revenda"""
    if not G.vale(E) or not (eu := _est().eu(E)) or not _vivo(E, eu): return
    R = renda(E, eu); r = R.get('parte'); it = E['itens']['itens'].get(iid)
    if r and it and it.get('feito_por') == eu and iid not in r.get('feitos', []):
        r['feitos'] = (r.get('feitos') or []) + [iid]; _ap(E, 'mestre', [_poe_renda(eu, R)], '(segredo do Mestre) a peça dele ganhou nome', eu)


@G.em('peca.revendida')
def revendida(E, iid, lid, preco):
    if not G.vale(E) or not (eu := _est().eu(E)) or not _vivo(E, eu): return
    R = renda(E, eu); r = R.get('parte'); it = E['itens']['itens'].get(iid)
    if not r or not it or it.get('tipo') != 'arma' or it.get('feito_por') != eu: return
    if str(iid)[1:].isdigit() and int(iid[1:]) <= (R.get('castigo') or {}).get('velhas', 0): return      # feita antes de o sinal mudar
    v = preco * parte_pct(R, r['mao'])                                                     # centésimos de prata (variedade)
    if iid in (r.get('feitos') or []): v *= 2; r['feitos'].remove(iid)
    r['deve'][lid] = r['deve'].get(lid, 0) + int(v)
    _ap(E, 'mestre', [_poe_renda(eu, R)], '(segredo do Mestre) a parte fica devida na loja', eu, lid)


def preco(v, E, lid, it):
    """aperto da parte: a loja paga 5 pontos a menos quando ele vende; e o desconto do `calar` do punho"""
    if not G.vale(E) or not it or not (eu := _est().eu(E)) or it.get('feito_por') != eu: return v
    R = (E['gente'][eu].get('marca') or {}).get('renda') or {}
    if it.get('dono') == eu and (R.get('parte') or {}).get('mao') == 'aperto': v *= 0.875
    if (R.get('castigo') or {}).get('desconto', 0) > _dia(E): v *= 0.9
    return v


# ---------- a morte e a herança ----------
def morreu(E, pid, ja=()):
    """quem tinha o morto do outro lado: o combinado acaba, sem saída a escolher"""
    if not G.vale(E): return []
    eu = _est().eu(E)
    if not eu or eu == pid or not _vivo(E, eu): return []
    base = next((x[4] for x in reversed(list(ja)) if x[:4] == ['pessoa', eu, 'marca.renda', 'poe']), None)
    R = copy.deepcopy(base) if base is not None else renda(E, eu); n = []
    for K, r in ativos(R).items():
        if r.get('com') == pid and K != 'fica': n += _fecha_caixa(E, r, 'c') + (_solta_ajudante(E, eu, r) + _larga_guardadas(E, eu, R, r) if K == 'banco' else []); _tira_k(E, R, K); _nota(R, _dia(E), f'{_nm(K)} acabou: {_nome(E, pid)} morreu' + _com_ele(E, K, r), 95)
    return n + [_poe_renda(eu, R)] if R != (base if base is not None else renda(E, eu)) else []


def heranca(E, morto, h, ja=()):
    """o herdeiro recebe os combinados, com o passo em 1 (dois lados da mesma porta: nunca)"""
    if not G.vale(E) or h not in E['gente']: return []
    V = (E['gente'].get(morto) or {}).get('marca', {}).get('renda') or {}
    if not ativos(V): return []
    R = renda(E, h); d = _dia(E); import arvore; ef = []; of = next((x[4] for x in reversed(list(ja)) if x[:4] == ['pessoa', h, 'marca.oficina_propria', 'poe']), _oficina(E, h))
    for K, r in ativos(V).items():
        porta = TR.RENDE[K][1]; lado = R.setdefault('portas', {}).get(porta)
        if K == 'fica': r = dict(r, fama_ate=None)      # a fama foi do morto
        if lado not in (None, K) or r.get('com') == h or _barrado(E, h, K, R): ef += _desfaz_fica(E, morto, R, r) if K == 'fica' else []; continue
        if K in TR.DA_OFICINA and of != r['onde']: _nota(R, d, f"{_nm(K)}, de {_nome(E, morto)}, acabou com ele: a oficina {_est().de(E, r['onde'])} não é sua", 70); continue
        if arvore.cabe(dict(E['gente'][h], marca=dict(_m(E, h), renda=R)), ['renda']): _nota(R, d, f"{_nm(K)}, de {_nome(E, morto)}, não passou a você: não há vaga para mais um trato", 70); ef += _desfaz_fica(E, morto, R, r) if K == 'fica' else []; continue
        x = copy.deepcopy(r); x.update(passo=1, d=d, soube=d, sinal=TR.SINAL[K][0], quebrou=None, zelo=None); x.pop('sabia', None); R[K] = x; R['portas'][porta] = K
    return ef + [_poe_renda(h, R)]


# ---------- o mundo com a mesma coisa ----------
def mexiveis(): return tuple(TR.MEXE)


def combinado_de(E, pid):
    """{K: mão} que esta pessoa do mundo tem: do que já existe nela, sem gravar nada e sem render prata a mais"""
    if not G.vale(E) or not _vivo(E, pid) or E['gente'][pid].get('jogador'): return {}
    p = E['gente'][pid]; papel = p.get('papel'); out = []
    if papel == 'ferreiro' and 'aprendiz' in (p.get('lacos') or {}).values(): out.append('banco')
    if papel == 'ferreiro' and _mao_ofi(p, 'forja') >= 6: out.append('parte')
    if papel in ('senhor', 'capitão', 'mestre de guilda'): out.append('ouvido')
    if pid in (_oc(E).get('passivas/cadeiras') or {}).values(): out.append('cadeira')
    if papel in ('mineiro', 'lenhador') or _mao_ofi(p, 'coleta') >= 3: out.append('meia')
    if papel == 'sacerdote' and E['lugares'].get(p.get('lugar'), {}).get('tipo') in ('cidade', 'capital'): out.append('fica')
    return {K: _est().sorte_fixa(E, f'passivas|mao|{K}|{pid}').choice(('folga', 'justo', 'justo', 'aperto')) for K in out}


# ---------- os comandos ----------
def _meu(E, eu, K):
    K in TR.RENDE or _nao(f'não há combinado "{K}"' if K else f'diga qual: {", ".join(TR.RENDE)}')
    R = renda(E, eu); r = R.get(K) or _nao(f'você não tem {_nm(K)}')
    _de_pe(E, eu, K, r); return R, r


def _de_pe(E, eu, K, r): _sem_teto(E, eu, K, r) and _nao(f"a oficina {_est().de(E, r['onde'])} já não é sua: {_nm(K)} acaba na virada do dia, e o que é seu espera lá")


def _vivo_eu(E, eu): p = E['gente'].get(eu); (p and p['estado'] == 'vivo') or _nao('não há quem aja'); _est().sem_luta(E); return p


def _a(pos, i, uso):
    return pos[i] if len(pos) > i else _nao(f'uso: `passivas.py {uso}`')


def c_puxa(E, eu, pos, op):
    _vivo_eu(E, eu); K = _a(pos, 0, 'puxa K folga|justo|aperto'); R, r = _meu(E, eu, K); _est().presente(E, eu, 'mudar um trato'); mao = _a(pos, 1, 'puxa K folga|justo|aperto')
    mao in TR.MAO or _nao('a mão é folga, justo ou aperto')
    r['mao'] = mao
    if K == 'meia' and mao == 'aperto' and _tem(E, E['gente'][eu], 'deixa_um'): _nao('quem deixa o último pedaço não manda cavar fundo')
    if K == 'banco' and op.get('guarda') in ('sim', 'nao'): r['guardar'] = op['guarda'] == 'sim'
    if K == 'corvo' and op.get('casa'):
        q = op['casa']; (_vivo(E, q) and E['gente'][q]['lugar'] == r['onde']) or _nao('não há essa casa aqui'); r['casa'] = q
    _ap(E, 'servico', [_poe_renda(eu, R)], f"{E['gente'][eu]['nome']} muda a mão: {_nm(K)}", eu)
    return f"{_nm(K)}: agora {_na(mao)}{f': {mao_diz(E, R, K, mao)}' if mao in TR.MAO_DIZ[K] else ''}."      # (variedade)


ZELO = {'banco': 'com o aprendiz, na oficina (1 de metal)', 'punho': 'com um discípulo, ou carta a um (2 de prata)', 'parte': 'numa loja, com as mãos na prateleira', 'fica': 'diante dela',
        'pe_fogo': 'na oficina, de porta trancada e sem fogo', 'bigorna_rua': 'na oficina, contando as ferramentas (2 de prata)', 'cadeira': 'sentado, só ouvindo (6 de prata)',
        'ouvido': 'lá, ou mandando algo que não seja prata (`zela ouvido mando=comida`)', 'meia': 'descendo junto e escorando (1 de madeira)', 'corvo': 'na oficina, de noite, esvaziando o ninho'}


def c_zela(E, eu, pos, op):
    p = _vivo_eu(E, eu); K = _a(pos, 0, 'zela K'); R, r = _meu(E, eu, K); d = _dia(E)
    not r.get('socio') or _nao(f"{_nome(E, r['com'])} é {_g_(E, r['com'], 'sócio')} da sua bigorna, para sempre: não há o que zelar")      # (variedade)
    sabido(E, r)[0] < 2 or _nao('o segundo sinal já veio: não há zelo que volte (`passivas.py acaba ' + K + ' a|b|c`)')
    cada = TR.MAO[r['mao']][2]
    r.get('zelo') is None or d - r['zelo'] >= cada or _nao(f'já zelou há pouco: só no Dia {r["zelo"] + cada}')
    p = _est().presente(E, eu, 'zelar pelo combinado'); aqui = _onde(E, eu); c = _C(E, eu); c.R = R
    def aqui_(lid): aqui == lid or _nao(f'é preciso estar {_em(E, lid)}: {ZELO[K]}')
    def bem(b, n):
        if (p.get('carga') or {}).get(b, 0) >= n: c.ef.append(['pessoa', eu, 'carga.' + b, 'soma', -n])
        elif c.pega(b, n, aqui, r): pass
        else: _nao(f'falta {n} de {_est().nome_bem(b)}')
    def prata(n, lid): c.paga(n, lid=lid) or _nao(f'falta {n} de prata')
    if K == 'banco': aqui_(r['onde']); bem('metal:0', 1); c.ef += _lembra(E, r['com'], eu, 'fez comigo a peça que eu queria', 2)
    elif K == 'punho':
        if not any(E['gente'][k]['lugar'] == aqui for k in R.get('quem') or {} if _vivo(E, k)): prata(2, aqui)
    elif K == 'parte':
        import mercado; mercado.tem_mercado(E, aqui) or _nao('é preciso estar numa loja')
    elif K == 'ouvido':
        if aqui != E['gente'][r['com']]['lugar']:
            b = op.get('mando'); (b and b != 'prata') or _nao(ZELO[K]); bem(b, 1)
    elif K == 'meia': aqui == r['casa'] or aqui_(r['onde']); bem('madeira:0', 1)
    elif K == 'corvo':
        aqui_(r['onde'])
        x = next((x for x in r['achados'] if _vivo(E, x['dono'])), None)
        if x:
            if x.get('prata'): c.paga(x['prata'], pid=x['dono'])
            r['achados'].remove(x); r['dev'] += 1
    else: aqui_(r['onde'])
    if K == 'bigorna_rua': prata(2, r['onde'])
    if K == 'cadeira': prata(6, r['onde'])
    r['zelo'] = d; r.pop('sabia', None)      # o segundo sinal que já vem a caminho não se apaga: chega, e a tela diz então
    if r['passo'] == 1: r.update(passo=0, soube=None, sinal=None)
    c.fecha(f"{p['nome']} zela: {_nm(K)}")
    _blocos(E, eu, 1, f"{p['nome']} zela pelo combinado", esforco='leve')
    return f'{_nm(K)}: feito ({ZELO[K]}). Um bloco.'


def c_acaba(E, eu, pos, op):
    _vivo_eu(E, eu); K = _a(pos, 0, 'acaba K a|b|c'); R, r = _meu(E, eu, K); letra = _a(pos, 1, 'acaba K a|b|c')
    letra in ('a', 'b', 'c') or _nao('a saída é a, b ou c')
    passo = sabido(E, r)[0]
    if letra == 'c' and not r.get('quebrou') and K in ('meia', 'fica') and passo >= 2: (_onde(E, eu) in (r['onde'], r.get('casa'))) or _nao(f"o que é seu está lá: é preciso estar {_em(E, r.get('casa') or r['onde'])}")
    passo >= 2 or _nao('ainda não há o que acabar assim: no começo, `passivas.py larga ' + K + '`')
    if K == 'meia' and letra != 'c' and not r.get('quebrou'): _nao('a galeria está de pé: antes de cair, a saída é a c')
    return _sai(E, eu, K, letra, op)


def larga_k(E, eu, K):
    """largar bem: só no passo 0"""
    p = _vivo_eu(E, eu); R, r = _meu(E, eu, K); _est().presente(E, eu, 'acabar um trato')
    passo = sabido(E, r)[0]
    passo == 0 or _nao('já há sinal: ' + ('zele primeiro (`passivas.py zela ' + K + '`)' if passo == 1 else 'escolha a saída (`passivas.py acaba ' + K + ' a|b|c`)'))
    not r.get('socio') or _nao(f"{_nome(E, r['com'])} é {_g_(E, r['com'], 'sócio')} da sua bigorna: é para sempre")
    ef = []
    if K == 'banco' and _guardadas(E, eu, r): _onde(E, eu) == r['onde'] or _nao(f'há peças guardadas para você {_em(E, r["onde"])}: é lá que se acaba'); ef += _entrega_guardadas(E, eu, R, r)
    if r.get('com'): ef += _lembra(E, r['com'], eu, 'acabamos bem o nosso trato', 1)
    if K == 'fica':
        _onde(E, eu) == r['onde'] or _nao(f'a peça está {_em(E, r["onde"])}: é lá que se tira')
        ef.append(['item', r['iid'], 'dono', 'poe', eu]); ef += _desfaz_fica(E, eu, R, r, True)
    if K == 'meia' and (E['itens']['itens'].get(r['iid']) or {}).get('dono') == r['com']: _onde(E, eu) in (r['onde'], r['casa']) or _nao(f'a ferramenta está com {_nome(E, r["com"])}: é preciso estar {_em(E, r["casa"])}'); ef.append(['item', r['iid'], 'dono', 'poe', eu])
    if K == 'banco': ef += _solta_ajudante(E, eu, r)
    _tira_k(E, R, K)
    _ap(E, 'servico', ef + [_poe_renda(eu, R)], f"{p['nome']} larga, em bons termos: {_nm(K)}", eu)
    resta = [f'{n} de {_est().nome_bem(b)} {_em(E, l)}' for l, q in (R.get('espera') or {}).items() for b, n in q.items()] + [f'{n} de prata com {_nome(E, k)}' for k, n in (R.get('conta') or {}).items()]
    return f'{_nm(K)}: acabou sem mágoa. A vaga abre; o lado da porta fica.' + (f" Espera por você: {', '.join(resta)}." if resta else '')


def c_vira(E, eu, pos, op):
    p = _vivo_eu(E, eu); porta = _a(pos, 0, 'vira PORTA'); porta in TR.PORTA_LADOS or _nao('as portas: ' + ', '.join(TR.PORTA_LADOS))
    R = renda(E, eu); lado = (R.get('portas') or {}).get(porta) or _nao('essa porta ainda não tem lado: não há o que virar')
    porta not in (R.get('virou') or []) or _nao('essa porta já se virou uma vez: está travada')
    outro = next(x for x in TR.PORTA_LADOS[porta] if x != lado)
    if op.get('sim') != '1':
        velha = lado == 'fica' and isinstance(R.get('fica'), dict) and _magoa_fica(E, R['fica'])
        return f'Virar a porta "{porta}": acaba {_nm(lado)}, quem estava nele guarda mágoa{", e toda a gente do lugar também, porque a peça já era de lá" if velha else ""}, e por 91 dias a porta não dá nada. Depois vale só {_nm(outro)}, para sempre. Uma vez na vida: `passivas.py vira {porta} sim=1`.'
    _est().presente(E, eu, 'virar a porta'); ef = []
    r = R.get(lado)
    if r:
        _de_pe(E, eu, lado, r); sabido(E, r)[0] < 2 or _nao(f'{_nm(lado)} está por um fio: resolva antes (`passivas.py acaba {lado} a|b|c`)')
        if r.get('com'): ef += _farpa(E, r['com'], eu, 'largou', 'virou as costas ao nosso trato')
        if lado == 'fica': _onde(E, eu) == r['onde'] or _nao(f'a peça está {_em(E, r["onde"])}: é lá que se tira'); ef.append(['item', r['iid'], 'dono', 'poe', eu]); ef += _desfaz_fica(E, eu, R, r, True)
        if lado == 'meia' and (E['itens']['itens'].get(r['iid']) or {}).get('dono') == r['com']: _onde(E, eu) in (r['onde'], r['casa']) or _nao(f'a ferramenta está com {_nome(E, r["com"])}: é preciso estar {_em(E, r["casa"])}'); ef.append(['item', r['iid'], 'dono', 'poe', eu])
        if lado == 'banco':
            if _guardadas(E, eu, r): _onde(E, eu) == r['onde'] or _nao(f'há peças guardadas para você {_em(E, r["onde"])}: é lá que se acaba'); ef += _entrega_guardadas(E, eu, R, r)
            ef += _solta_ajudante(E, eu, r)
        _tira_k(E, R, lado)
    R['portas'][porta] = outro; R['virou'] = (R.get('virou') or []) + [porta]; R.setdefault('seco', {})[porta] = _dia(E) + 91
    _ap(E, 'servico', ef + [_poe_renda(eu, R)], f"{p['nome']} vira uma porta da vida dele", eu)
    return f'A porta virou. Até o Dia {R["seco"][porta]} ela não dá nada.'


def c_ensina(E, eu, pos, op):
    uso = 'ensina PID PAGINA'; p = _vivo_eu(E, eu); pid = _a(pos, 0, uso); pg = ' '.join(pos[1:]) or _nao(f'uso: `passivas.py {uso}`')
    p = _est().presente(E, eu, 'ensinar')
    (_vivo(E, pid) and pid != eu and E['gente'][pid]['lugar'] == p['lugar']) or _nao('não há essa pessoa aqui')
    R = renda(E, eu); d = _dia(E)
    r = R.get('banco')
    if r and r['com'] == pid:
        _de_pe(E, eu, 'banco', r); licao = pg if pg == 'malho' else 'segredo'
        licao not in r['licoes'] or _nao('essa lição já foi dada')
        ef = []
        if licao == 'segredo':
            'malho' in r['licoes'] or _nao('primeiro o malho')
            (pg.startswith(('mat/', 'liga/')) and pg in (_m(E, eu).get('caderno') or {})) or _nao('o segredo é uma página `mat/` ou `liga/` do seu caderno')
            import caderno; ef += caderno.aprende(E, pid, pg)
        r['licoes'].append(licao)
        _ap(E, 'servico', ef + [['pessoa', pid, 'treino.forja', 'soma', 12], _poe_renda(eu, R)], f"{p['nome']} dá uma lição a {_nome(E, pid)}", eu)
        import oficio; oficio.sobe(E, pid, 'forja')
        _blocos(E, eu, 6, f"{p['nome']} ensina na bigorna")
        return f'{_nome(E, pid)} teve a lição do {licao}. Seis blocos. (Cada lição além da primeira pesa no que pode dar errado.)'
    (pg.startswith(('mat/', 'liga/', 'comb/')) and pg in (_m(E, eu).get('caderno') or {})) or _nao('só se ensina uma página `mat/`, `liga/` ou `comb/` que está no seu caderno')
    pg.startswith('comb/') or _mao_ofi(p, 'forja') >= 2 or _mao_ofi(p, 'couro') >= 2 or _nao('falta mão no ofício para ensinar isto')
    quem = R.setdefault('quem', {})
    pid in quem or len(quem) < 6 or _nao('seis discípulos é o que um homem aguenta')
    pg not in quem.get(pid, []) or _nao('isso já se aprendeu com você')
    import caderno
    quem[pid] = quem.get(pid, []) + [pg]; R.setdefault('ensinadas', {})[pg] = d
    _ap(E, 'servico', caderno.aprende(E, pid, pg) + _lembra(E, pid, eu, 'me ensinou o que sabia', 2) + [_poe_renda(eu, R)], f"{p['nome']} ensina {_nome(E, pid)}", eu)
    rn = _est().da_etapa('reinos')
    if rn and hasattr(rn, 'ensinou_de_fora'): rn.ensinou_de_fora(E, eu, pid, pg)
    _blocos(E, eu, 2, f"{p['nome']} ensina")
    return f'{_nome(E, pid)} aprendeu. Dois blocos. Discípulos: {len(quem)}.' + (' Com dois, a coisa pode virar costume: alguém ainda lhe fala disso.' if len(quem) >= 2 and 'punho' not in R else '')


def _deixaveis(E, eu):
    return [i for i, it in sorted(E['itens']['itens'].items()) if it.get('feito_por') == eu and it.get('dono') == eu and not it.get('uso') and (it.get('cat') or 0) >= 2
            and it.get('tipo') in ('arma', 'armadura', 'escudo', 'amuleto', 'ferramenta', 'foco') and it.get('dur') and it['dur'][0] > 0]


def _deixa_metal(E, eu, p, R, bem, op):
    """metal para o aprendiz trabalhar nas semanas em que ele está fora: fica com o aprendiz, e não volta sozinho para a carga. n=0 pega de volta o que sobrou"""
    r = R.get('banco') or _nao('só um aprendiz guarda metal seu para trabalhar (o Banco do Aprendiz)')
    bem in ('metal:0', 'metal:1') or _nao('o aprendiz trabalha `metal:0`; com a lição do segredo, também `metal:1`')
    p['lugar'] == r['onde'] == _oficina(E, eu) or _nao(f'o metal se deixa na oficina, {_em(E, r["onde"])}, e ela tem de ser sua')
    s = str(op.get('n', '')); s.isdigit() or _nao(f'diga quanto: `passivas.py deixa {bem} n=N` (n=0 pega de volta o que sobrou)')
    n = int(s); tem = (r.get('metal') or {}).get(bem, 0); n = n or -tem
    n or _nao('não há metal seu com ele')
    n <= (p.get('carga') or {}).get(bem, 0) or _nao(f"você não leva {n} de {_est().nome_bem(bem)}")
    r['metal'] = {b: v for b, v in dict(r.get('metal') or {}, **{bem: tem + n}).items() if v > 0}
    _ap(E, 'servico', [['pessoa', eu, 'carga.' + bem, 'soma', -n], _poe_renda(eu, R)], f"{p['nome']} {'deixa metal com o aprendiz' if n > 0 else 'pega de volta o metal'}", eu)
    if n < 0: return f'{-n} de {_est().nome_bem(bem)} de volta à sua carga.'
    return f"{_nome(E, r['com'])} guarda {tem + n} de {_est().nome_bem(bem)}: 2 por peça. Enquanto houver, a sua carga não é tocada; o que sobrar volta com `passivas.py deixa {bem} n=0`."


FORMA_DE = {'metal': 'picareta', 'madeira': 'serrote', 'erva': 'foice'}


def _deixa_ferramenta(E, eu, p, R, iid):
    """outra ferramenta para o mineiro da Meia: a nova vai com ele, e a que estava com ele volta"""
    r = R['meia']; it = E['itens']['itens'][iid]; forma = FORMA_DE[r['bem']]; v = E['itens']['itens'].get(r['iid'])
    not r.get('quebrou') or _nao(f"{_nome(E, r['com'])} está debaixo da pedra: primeiro isso (`passivas.py acaba meia a|b|c`)")
    it.get('forma') == forma or _nao(f"para aquele veio serve {'uma' if forma != 'serrote' else 'um'} {forma}")
    it.get('feito_por') == eu and it.get('dono') == eu and not it.get('uso') and it['dur'][0] > 0 or _nao('serve uma ferramenta inteira, forjada por você, na sua mão e sem uso')
    ef = [['item', iid, 'dono', 'poe', r['com']]]; volta = v and v.get('dono') == r['com']
    if volta: ef.append(['item', r['iid'], 'dono', 'poe', eu])
    r['iid'] = iid; _ap(E, 'servico', ef + [_poe_renda(eu, R)], f"{p['nome']} troca a ferramenta de {_nome(E, r['com'])}", eu)
    return f"{_nome(E, r['com'])} fica com {it['nome']}" + (f"; {v['nome']} volta à sua mão" if volta else '') + f". Aguenta {_est().tantos(_aguenta(E, r), 'semana')}."


def c_deixa(E, eu, pos, op):
    p = _vivo_eu(E, eu); iid = _a(pos, 0, 'deixa ITEM'); R = renda(E, eu)
    p = _est().presente(E, eu, 'deixar uma peça'); lid = p['lugar']
    if ':' in iid: return _deixa_metal(E, eu, p, R, iid, op)
    if (E['itens']['itens'].get(iid) or {}).get('tipo') == 'ferramenta' and isinstance(R.get('meia'), dict) and R['meia']['casa'] == lid: return _deixa_ferramenta(E, eu, p, R, iid)
    if t := _barrado(E, eu, 'fica', R): _nao(t)
    if t := _cabe(E, eu): _nao(t)
    iid in _deixaveis(E, eu) or _nao('só fica uma peça Rara ou melhor, feita por você, na sua mão e sem uso')
    E['lugares'][lid].get('pop') or _nao('a peça fica num povoado, à vista de todos')
    g = next((k for k in _gente(E, lid) if E['gente'][k].get('papel') in TR.PAPEL_GUARDIAO), None) or _nao('não há aqui quem responda por ela')
    import unica_gente
    unica_gente.vendavel(E, eu, iid, g)
    fam = _familia(E, iid); fam = fam if fam in TR.FICA else None; it = E['itens']['itens'][iid]; ef = [['item', iid, 'dono', 'poe', g], _poe(f'peca/{iid}.fica', dict(lid=lid, d=_dia(E), de=eu))]
    campos = dict(com=g, onde=lid, iid=iid, familia=fam)
    if fam is None: ef.append(['pessoa', eu, 'fama', 'soma', 1]); campos['fama_ate'] = _dia(E) + 28
    if fam == 'fundo': ef.append(['lugar', lid, 'resiste', 'poe', (E['lugares'][lid].get('resiste') or 0) + 1])
    nome = it['nome']
    _novo(E, eu, 'fica', op.get('mao') if op.get('mao') in TR.MAO else 'justo', campos, ef, f"{p['nome']} deixa {nome} {_em(E, lid)}")
    _blocos(E, eu, 1, f"{p['nome']} pendura a peça à vista", esforco='leve')
    return f'{nome} fica {_em(E, lid)}, na guarda de {_nome(E, g)}: {TR.FICA[fam][0]}. Para você: {TR.FICA[fam][1]}.'


def c_assunto(E, eu, pos, op):
    uso = 'assunto pessoa|estrada|bem|casa ALVO'; _vivo_eu(E, eu); R, r = _meu(E, eu, 'ouvido'); _est().presente(E, eu, 'mandar um assunto'); tipo = _a(pos, 0, uso); alvo = ' '.join(pos[1:]) or _nao(f'uso: `passivas.py {uso}`')
    tipo in ('pessoa', 'estrada', 'bem', 'casa') or _nao(f'uso: `passivas.py {uso}`')
    p = E['gente'][eu]
    if tipo == 'pessoa':
        q = E['gente'].get(alvo)
        (q and (q.get('lugar') == p['lugar'] or eu in (q.get('afeto') or {}) or eu in (q.get('lacos') or {}) or any(m.get('de') == eu for m in q.get('memoria') or []))) or _nao('não há quem você conheça com esse nome')
    elif tipo == 'bem':
        lid = E['gente'][r['com']]['lugar']; bem = alvo
        import mercado; mercado.preco(E, lid, bem) is not None or _nao('lá não se negocia isso')
        alvo = f'{lid}|{bem}'
    else: (alvo in E['lugares'] and (tipo != 'estrada' or E['lugares'][alvo].get('tipo') == 'estrada')) or _nao('não há esse lugar' if tipo == 'casa' else 'não há essa estrada')
    n = 2 if r['mao'] == 'aperto' else 1
    r['assuntos'] = ([[tipo, alvo]] + [x for x in r['assuntos'] if x != [tipo, alvo]])[:n]
    _ap(E, 'servico', [_poe_renda(eu, R)], f"{p['nome']} dá um assunto ao ouvido", eu)
    return f'O ouvido vai escutar. O que vier anda uma estrada por dia. ({n} assunto{"s" if n > 1 else ""} por vez.)'


def c_achado(E, eu, pos, op):
    uso = 'achado N devolve|guarda|usa'; p = _vivo_eu(E, eu); R, r = _meu(E, eu, 'corvo'); n = _a(pos, 0, uso); o = _a(pos, 1, uso)
    (n.isdigit() and 1 <= int(n) <= len(r['achados'])) or _nao('não há esse achado')
    o in ('devolve', 'guarda', 'usa') or _nao(f'uso: `passivas.py {uso}`')
    _est().presente(E, eu, 'mexer num achado'); x = r['achados'][int(n) - 1]
    x.get('guardado') or _onde(E, eu) == r['onde'] or _nao(f"o achado está no beiral, {_em(E, r['onde'])}")      # guardado, vai com ele
    k = x['k']; dono = x['dono']; q = E['gente'].get(dono) or {}; d = _dia(E); ef = []; aqui = _onde(E, eu)
    nome = _nome(E, dono); L = []
    if o == 'devolve':
        (_vivo(E, dono) and q['lugar'] == aqui) or _nao(f'o dono não está aqui ({nome})')
        if x.get('prata'):
            p['moedas'] >= x['prata'] or _nao('você já gastou a moeda')
            ef += [['pessoa', eu, 'moedas', 'soma', -x['prata']], ['pessoa', dono, 'moedas', 'soma', x['prata']]]
        ef += _lembra(E, dono, eu, 'me devolveu o que sumiu', 2 if k in ('anel', 'chave') else 1)
        if k == 'chave': ef.append(['pessoa', dono, f'afeto.{eu}', 'soma', dict(a=5, r=0)])
        diz = _g_(E, dono, TR.ACHADO[k][1])
        if k in ('anel', 'carta'):
            al = __import__('alma')
            if al.de(E, dono): ef += al._pagina(E, eu, dono, 'quer' if k == 'anel' else 'deve')
            else: diz = 'agradece, e é só'      # quem não tem o que contar não conta
        r['dev'] += 1; L.append(f'Devolvido a {nome}' + (f", com {x['prata']} de prata" if x.get('prata') else '') + f': {diz}.')
        if r['dev'] == 28: ef.append(['pessoa', eu, 'fama', 'soma', 1]); L.append('A rua passa a lhe querer bem.')
        r['achados'].remove(x)
    elif o == 'guarda':
        not x.get('guardado') or _nao('já está guardado')
        x['guardado'] = True; r['guardei'] += 1; L.append('Guardado.')
    else:
        k != 'dente' or _nao('ninguém guarda isso por querer: devolva')
        import caderno
        if k == 'anel':
            (q and any(E['gente'][z].get('papel') == 'mercador' for z in _gente(E, aqui))) or _nao('falta um mercador aqui')
            gn, v = _ganha(E, eu, R, 4, {}, lid=aqui); v or _nao('o mercador não tem com que pagar hoje'); ef += gn + _lembra(E, dono, eu, 'vendeu o que era meu', -2); r = R['corvo']; x = r['achados'][int(n) - 1]
            if r['passo'] < 2: r.update(passo=r['passo'] + 1, d=d, soube=d, sinal=TR.SINAL['corvo'][r['passo']])
            L.append(f'O mercador dá {v} de prata.')
        elif k == 'carta':
            v = int(min(10, (q.get('moedas') or 0))) if _vivo(E, dono) else 0; gn, v = _ganha(E, eu, R, v, {}, pid=dono) if v else ([], 0); ef += gn; r = R['corvo']; x = r['achados'][int(n) - 1]
            L.append(f'{nome} paga {v} de prata.' if v else 'Ele não paga.')
        elif k in ('lasca', 'vidro'): ef += caderno.aprende(E, eu, f'lugar/{q.get("lugar") or r["onde"]}', f'o que o corvo trouxe: {TR.ACHADO[k][2]}'); L.append(TR.ACHADO[k][2] + '.')
        elif k in ('botao', 'chave'): ef += caderno.aprende(E, eu, f'gente/{dono}@corvo', TR.ACHADO[k][2] + (f', até o Dia {d + 7}' if k == 'chave' else '')); L.append(TR.ACHADO[k][2] + '.')
        else: L.append(TR.ACHADO[k][2] + '.')
        R['corvo']['achados'].remove(x)
    _ap(E, 'servico', ef + [_poe_renda(eu, R)], f"{p['nome']} decide o que fazer com um achado do corvo", eu)
    return ' '.join(L)


def c_mexe(E, eu, pos, op):
    p = _vivo_eu(E, eu); pid = _a(pos, 0, 'mexe PID'); p = _est().presente(E, eu, 'mexer no que é dos outros')
    (_vivo(E, pid) and pid != eu and E['gente'][pid]['lugar'] == p['lugar']) or _nao('não há essa pessoa aqui')
    L = [K for K in combinado_de(E, pid) if K in TR.MEXE]
    K = op.get('k') or (L[0] if L else None)
    K in L or _nao('não se vê onde puxar (`passivas.py repara ' + pid + '` antes)')
    T = copy.deepcopy(_oc(E).get('passivas/mexe') or {}); passo, dia = T.get(pid, {}).get(K, [0, -99]); d = _dia(E)
    d - dia >= 28 or _nao(f'mexeu há pouco: só no Dia {dia + 28}')
    passo += 1; T.setdefault(pid, {})[K] = [passo, d]; ef = []; lin = [TR.MEXE[K][0].capitalize() + '.']
    if _sorte(E, f'mexe|{pid}|{K}|{eu}').randrange(100) < 35: ef += _farpa(E, pid, eu, 'tomou', 'sei quem anda mexendo no que é meu', 4); lin.append(f'{_nome(E, pid)} soube.')
    if passo >= 3:
        T[pid].pop(K); lin.append(f'Quebrou: {TR.MEXE[K][1]}.')
        if K in ('banco', 'parte'):
            ef += _fama(E, pid, -1 if K == 'banco' else -2)
            if K == 'banco':
                a = next((k for k, v in (E['gente'][pid].get('lacos') or {}).items() if v == 'aprendiz' and _vivo(E, k)), None)
                if a and (of := _oficina(E, eu)) and E['gente'][a]['lugar'] != of: ef.append(['pessoa', a, 'lugar', 'poe', of])
        elif K == 'ouvido':
            import noticias; ef += noticias.nova(E, p['lugar'], f'{_nome(E, pid)} mandou gente ao lugar errado', 1, ('ordem',))
        else:
            q_ = pid if _sorte(E, f'cadeira|{pid}').random() < .5 else eu; ef += _fama(E, q_, -1); lin.append(f"Fama −1 para {'você' if q_ == eu else _nome(E, q_)}.")
    else: lin.append('Ainda não caiu: daqui a 28 dias, outra vez.')
    _ap(E, 'mestre', ef + [_poe('passivas/mexe', T)], f"{p['nome']} mexe no que é de {_nome(E, pid)}", eu)
    _blocos(E, eu, 1, f"{p['nome']} se ocupa", esforco='leve')
    return ' '.join(lin)


COMANDOS = dict(puxa=c_puxa, zela=c_zela, acaba=c_acaba, vira=c_vira, ensina=c_ensina, deixa=c_deixa, assunto=c_assunto, achado=c_achado, mexe=c_mexe, larga_k=larga_k)      # larga_k: passivas.c_larga chama (E, eu, K)


# ---------- a tela ----------
def candidatas(E, eu):
    """[(peso, texto)] para a linha da MESA"""
    if not G.vale(E) or not _vivo(E, eu): return []
    R = (E['gente'][eu].get('marca') or {}).get('renda') or {}; d = _dia(E); out = []
    for K, r in ativos(R).items():
        if r.get('quebrou') and not any(f'`passivas.py acaba {K} ' in x[1] and x[0] >= d - 1 for x in R.get('notas') or []): out.append((90, f"{_nm(K)}: quebrou. Até o Dia {r.get('prazo', d)}: `passivas.py acaba {K} a|b|c`; quem cala fica com a c"))
        elif r.get('quebrou'): pass
        elif sabido(E, r)[0] and (r.get('soube') is None or r['soube'] > d or d - r['soube'] <= 14):
            out.append((40 + 20 * sabido(E, r)[0], f'{_nm(K)}: {sabido(E, r)[1]}'))
    out += [(x[2] if len(x) > 2 else 30, x[1]) for x in reversed(R.get('notas') or []) if x[0] >= d - (7 if len(x) > 2 else 1)]      # o que pesa fica uma semana na MESA: quem viaja não perde a notícia
    return out


def _tirado(R, d):      # (variedade)
    """o que as quebras ainda tiram, uma linha por castigo, com o dia do fim"""
    C = R.get('castigo') or {}; L = []
    if C.get('desconto', 0) > d: L.append(f"  a loja paga 10% menos pelas suas peças: volta ao normal no Dia {C['desconto']}")
    if C.get('calado', 0) > d: L.append(f"  os que aprenderam com você não mandam nada antes do Dia {C['calado']}, com trato novo ou sem")
    if C.get('metade'): L.append('  a sua parte de cada revenda é a metade, sem prazo (o falsário)')
    if C.get('velhas'): L.append('  as armas feitas antes de mudar o sinal não pagam mais parte, sem prazo')
    L += [f'  {_nm(K)}: só se refaz a partir do Dia {a + 28}' for K, a in (R.get('acabou') or {}).items() if d < a + 28 and not isinstance(R.get(K), dict) and (R.get('portas') or {}).get(TR.RENDE[K][1]) in (None, K)]
    L += [f'  a porta "{p}" não dá nada até o Dia {a}' for p, a in (R.get('seco') or {}).items() if d < a]
    return ['O QUE AINDA LHE TIRAM'] + L if L else []


def ver(E, pid):
    """linhas: com quem tem trato, a mão, o último sinal, o zelo; e as cinco portas"""
    if not G.vale(E) or pid not in E['gente']: return []
    R = renda(E, pid); d = _dia(E); L = []
    for K, r in ativos(R).items():
        com = f' com {_nome(E, r["com"])}' if r.get('com') else ''
        passo, sin = sabido(E, r); sin = sin or 'nenhum'      # o que já chegou a ele
        z = r.get('zelo'); cada = TR.MAO[r['mao']][2]
        zl = f"Zelo já não volta: `passivas.py acaba {K} a|b|c`" if passo >= 2 else f"Zelo: {'pode agora' if z is None or d - z >= cada else f'no Dia {z + cada}'} ({ZELO[K]})"
        if r.get('socio'): com += _g_(E, r.get('com'), ', sócio para sempre (metade da paga é dele)'); zl = ''      # (variedade)
        L.append(f"  {_nm(K)} ({K}){com}, {_na(r['mao'])}. Sinal: {sin}." + (f' {zl}.' if zl else ''))      # (variedade)
        if K == 'ouvido' and r.get('mudo', 0) > d: L.append(f"    calado até o Dia {r['mudo']} (a fiança)")      # (variedade)
        if passo >= 2:      # as saídas, antes de ele ter de escolher: enquanto não quebrou, a c acaba sem perda
            S = dict(zip('abc', TR.QUEBRA[K][1:]))
            if not r.get('quebrou') and K != 'banco': S = dict({} if K in ('meia', 'pe_fogo') else S, c='acabar agora: a peça volta, e a gente do lugar não gosta' if K == 'fica' and _magoa_fica(E, r) else 'acabar agora, sem perda')
            L.append('    ' + ' · '.join(f"{l}: {_g_(E, r.get('com'), x)}" for l, x in S.items()))
        if K == 'fica' and d - r['idade'] >= 182 - 28: L.append(f"    do Dia {r['idade'] + 182} em diante, tirá-la magoa a gente do lugar")
        if _sem_teto(E, pid, K, r): L.append(f"    a oficina {_est().de(E, r['onde'])} já não é sua: acaba na virada do dia, e o que é seu espera lá")
        if K == 'meia': n = _aguenta(E, r); L.append((f"    a ferramenta aguenta mais {_est().tantos(n, 'semana')}" if n else '    sem ferramenta: o veio espera') + f"; `passivas.py deixa ITEM`, {_em(E, r['casa'])}, põe outra no lugar")
        if K == 'cadeira': L.append('    senta-se passando na casa, acordado e sem trabalhar, um dos dois últimos blocos do dia; quem vier fala no dia seguinte')
        if K == 'banco' and 'malho' in r['licoes']: mt = {**{'metal:0': 0}, **(r.get('metal') or {})}; L.append('    metal com ele: ' + ', '.join(f'{n} de {_est().nome_bem(b)}' for b, n in mt.items()) + ' (2 por peça; `passivas.py deixa metal:0 n=N`). Sem isso, sai da guarda da oficina, ou da sua carga se você está lá; sem nada, ele varre e se aborrece')
        if K == 'banco': L.append(f"    lições: {', '.join(r['licoes'])}" + ('' if 'malho' in r['licoes'] else f' (sem o malho não sai peça sozinho da bancada: `passivas.py ensina {r["com"]} malho`)'))
        if K == 'parte' and r.get('deve'): L.append('    a receber: ' + ', '.join(f"{_em(E, l)} {int(v // 100)} de prata" for l, v in r['deve'].items()))
        if K == 'bigorna_rua' and r.get('deve'): L.append(f"    guardado para você: {r['deve']} de prata")
        if K == 'ouvido': L.append('    assuntos: ' + (', '.join(f'{a} {b}' for a, b in r['assuntos']) or 'nenhum (`passivas.py assunto TIPO ALVO`)') + (f". Último: {r['ultimo']}" if r.get('ultimo') else ''))
        if K == 'corvo' and r['achados']: L.append('    acabado o trato, os achados se vão com ele: resolva-os antes')
        if K == 'corvo': L += [f"    achado {i}: {TR.ACHADO[x['k']][0]}, de {_nome(E, x['dono'])}{' (guardado)' if x.get('guardado') else ''}; usa: {TR.ACHADO[x['k']][2]}" for i, x in enumerate(r['achados'], 1)]
    if L: L.insert(0, 'COM QUEM VOCÊ TEM TRATO')
    antes_ = len(L)      # (variedade)
    for lid, q in (R.get('espera') or {}).items(): L.append(f'  espera por você {_em(E, lid)}: ' + ', '.join(f'{n} de {_est().nome_bem(b)}' if b != 'prata' else f'{n} de prata' for b, n in q.items()))
    for k, n in (R.get('conta') or {}).items(): L.append(f'  {_nome(E, k)} ainda lhe deve {n} de prata')
    for i, (k, lid) in (R.get('pecas') or {}).items():
        if i in E['itens']['itens']: L.append(f"  {E['itens']['itens'][i]['nome']} espera por você com {_nome(E, k)}, {_em(E, E['gente'][k]['lugar'] if _vivo(E, k) else lid)}")
    if R.get('venda'): L.append(f"  {_nome(E, R['venda']['de'])} ainda paga a oficina: faltam {R['venda']['resta']} de prata, 15 por semana")
    if len(L) > antes_: L.insert(antes_, 'O QUE É SEU E ESPERA')      # (variedade)
    L += _tirado(R, d)      # (variedade) depois do que é dele: o que ainda lhe tiram não leva junto o que ele tem a receber
    if nt := [x for x in R.get('notas') or [] if x[0] >= d - 7]: L += ['O QUE HOUVE NOS ÚLTIMOS 7 DIAS'] + [f'  Dia {x[0]}: {x[1]}' for x in nt]
    if ativos(R) or R.get('portas'):
        L.append('AS CINCO PORTAS')
        for porta, lados in TR.PORTA_LADOS.items():
            lado = (R.get('portas') or {}).get(porta)
            L.append(f"  {porta}: " + ' | '.join(_nm(x) if lado in (None, x) else f'~~{_nm(x)}~~' for x in lados) + (' (travada)' if porta in (R.get('virou') or []) else ''))
    return L


def mestre(E):
    if not G.vale(E): return []
    eu = _est().eu(E)
    if not eu: return []
    out = []
    for K, r in ativos((E['gente'][eu].get('marca') or {}).get('renda') or {}).items():
        out.append(f"SÓ O MESTRE, {_nm(K)}: passo {r['passo']}, {pct(r, _dia(E)):g}% por semana" + (f"; fatos falsos a caminho: {sum(1 for x in r.get('vem', []) if x.get('falso'))}" if K == 'ouvido' else ''))
    return out
