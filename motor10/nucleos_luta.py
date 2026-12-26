#!/usr/bin/env python3
"""nucleos_luta.py — MOTOR 10, A ETAPA DA VARIEDADE, ÁREA 3: O NÚCLEO NA LUTA (importado por nucleos.py, que é o módulo da área; a tabela: tabelas_nucleos.py).      (variedade)

  f['nuc']   os núcleos ACORDADOS de quem luta (até dois): dict(iid, k = a chave do núcleo, esp = a espécie do corpo, ess, cat, n, usos, grau, humor, ass, sabe, visto, lig, armado).
             No mundo quem o põe é nucleos.py (ficha.gente); no banco, sai das peças que a pessoa veste (nucleo_de, nucleo_cat e, só na prova, nucleo_grau e nucleo_humor).
  S['nuc']   alguém tem núcleo nesta luta: sem isto, todo ponto daqui sai na primeira linha.
  S['nuc_area']   o chão que um ativo mudou: dict(k = névoa | lama | canteiro, casas, ate = a última rodada, de, n).
  f['nuc_st']     o que um ativo pôs nele, em turnos dele: pedra, preso, calado, lento.

A ordem: `NOME: chamar NOME DO ATIVO [em ALVO]` (o que ainda não se viu: `chamar núcleo [em ALVO]`); com a fera solta, `calma`. Quem o jogador não comanda chama sozinho, na segunda rodada ou quando a
resposta não está à vista. O dado é o da luta (luta.D), e só rola quando um ativo prende alguém."""
import re, sys
import ganchos as G, tabelas_nucleos as TN, tabelas as T, tabelas_efeitos as TE

U = TN.NUM
def _u(k, n): v = U[k]; return v[max(3, min(5, n['cat'] if isinstance(n, dict) else n))] if isinstance(v, dict) else v      # o número da tabela, na categoria do núcleo


def _L(): import luta; return luta
def _UL(): import unica_luta; return unica_luta
def nome_ativo(esp): return re.match(r'[^:(]+', TN.NUCLEOS[esp]['ativo']).group(0).strip()
def sem_acao(esp): return '(sem ação' in TN.NUCLEOS[esp]['ativo']
def usos(cat, grau=0, humor='desperto'): return TN.USOS[max(3, min(7, cat))] + TN.HUMOR[humor]['usos'] + (1 if grau in (2, 3) else 0)


def ficha(k, cat, grau=0, humor='desperto', iid=None, ass='no-fogo', sabe=(), esp=None, ess=None):
    """o núcleo como a luta o lê; None no que não tem poder"""
    if esp is None or ess is None:
        import nucleos; esp = esp or nucleos.especie_de(k); ess = ess or nucleos.essencia_de(k)
    if esp not in TN.NUCLEOS or not cat or cat < TN.CAT_MIN: return None
    return dict(iid=iid, k=k, esp=esp, ess=ess, cat=cat, n=TN.N[min(7, cat)], usos=usos(cat, grau, humor), grau=grau, humor=humor, ass=ass, sabe=list(sabe), visto=False, lig=False, armado=None)


def _dono(it, w):
    """(ficha.peca) os campos da peça que a luta lê"""
    for k in ('nucleo_de', 'nucleo_cat', 'nucleo_grau', 'nucleo_humor', 'contra_nucleo'):
        if it.get(k) is not None: w[k] = it[k]


G.em('ficha.peca')(_dono)


def prepara(S):
    """liga a luta dos núcleos: uma vez"""
    if 'nuc_ok' in S: return bool(S.get('nuc'))
    S['nuc_ok'] = True
    for f in S['L']: _do_corpo(S, f)
    return bool(S.get('nuc'))


def _do_corpo(S, f):
    ws = [w for w in [f.get('arma'), f.get('arma2'), f.get('escudo')] + list((f.get('partes') or {}).values()) + list(f.get('fontes') or []) if w]
    if 'nuc' not in f:
        L = []; ja = set()
        for w in ws:
            if w.get('nucleo_de') and w['item'] not in ja:
                ja.add(w['item']); n = ficha(w['nucleo_de'], w.get('nucleo_cat') or w.get('cat') or 0, w.get('nucleo_grau') or 0, w.get('nucleo_humor') or 'desperto', sabe=('ligado', 'ativo'))
                if n and all(x['esp'] != n['esp'] for x in L): L.append(n)
        if L: f['nuc'] = L[:TN.ACORDADOS]
    c = [w['contra_nucleo'] for w in ws if w.get('contra_nucleo')]
    if c: f['nuc_contra'] = sorted(set(c)); S['nuc'] = True
    if f.get('nuc'): S['nuc'] = True


# ---------- quem tem, e se vale
def _surdo(S, x):
    try: import elementos
    except ModuleNotFoundError as e:
        if e.name != 'elementos': raise
        return False
    f = getattr(elementos, 'surdo', None); return bool(f and f(S, x))


def ligado(S, f, esp):
    """o núcleo desta espécie que f leva, com o ligado aceso; None"""
    n = next((n for n in f.get('nuc') or () if n['esp'] == esp), None)
    return n if n and n['grau'] < 2 and not _surdo(S, f['x']) else None


def cobra(f, esp): return next((n for n in f.get('nuc') or () if n['esp'] == esp and n['grau'] in (2, 3)), None)
def _mostra(n): n['lig'] = True
def _forca(n): return TN.FORCA[max(2, min(7, n['cat'] + TN.HUMOR[n['humor']]['cat']))]
def _esta(S, e, estado):
    try: import reacoes
    except ModuleNotFoundError as x:
        if x.name != 'reacoes': raise
        return False
    f = getattr(reacoes, 'esta', None); return bool(f and f(S, e, estado))


def _tem_ess(w, e): return any(x[0] == e for x in (w or {}).get('ess') or [])
def _ess_do_outro(S, f, e): return any(_tem_ess(_L().arma_de(S, o), e) for o in _L().inimigos(S, f))
def _sem_vida(e): return _L().tem(e, 'sem vida')
def _st(e, k): return (e.get('nuc_st') or {}).get(k) is not None
def _molhado(S): return any(k in S['tempo'] for k in ('chuva', 'água'))
def _lanca(e): return bool(e.get('feiticos')) and not e.get('nuc_so_ferro')


def nega(S, f, n):
    """o porquê de o ativo não poder sair agora, ou None"""
    if n['grau'] >= 4: return 'o núcleo dorme'
    if n['usos'] <= 0: return 'o núcleo já deu o que tinha nesta luta'
    if _surdo(S, f['x']): return 'aqui o núcleo não responde'
    ja = S.get('nuc_foi', {}).get(f['nome'])
    if ja and ja != n['ess']:
        import essencias
        if essencias.oposta(ja) == n['ess']: return f"o outro núcleo já falou, e este é o contrário dele"
    p = PODE.get(n['esp']); return p(S, f, n) if p else None


def gasta(S, f, n, diz=None):
    """o uso vai. Devolve False se alguém do outro lado tem a Resposta dele: o ativo não acontece"""
    L = _L(); n['usos'] -= 1; n['visto'] = True; n['armado'] = None; S.setdefault('nuc_foi', {})[f['nome']] = n['ess']; f['nuc_usou'] = (f.get('nuc_usou') or []) + [n['iid'] or n['k']]; f['nuc_usou_r'] = S['r']; L._conta(S, 'nucleo')
    for o in L.inimigos(S, f):
        if n['esp'] in (o.get('nuc_contra') or ()) and n['esp'] not in (o.get('nuc_contra_foi') or []):
            o['nuc_contra_foi'] = (o.get('nuc_contra_foi') or []) + [n['esp']]
            L.diz(S, f"  {f['nome']} chama {nome_ativo(n['esp'])}, e a peça de {o['nome']} responde antes: não acontece nada"); return False
    if diz: L.diz(S, f"  {f['nome']}: {diz}")
    return True


def _poe(e, k, turnos): s = e.setdefault('nuc_st', {}); s[k] = max(s.get(k) or 0, turnos)


def _pega(S, a, e, n, fam, mais=0):
    """o teste do que prende: True se o alvo falhou. Quem falha fica mais duro (o calejo da família)"""
    L = _L(); at = a.get('atributos') or {}
    meu = TE.resistencia(max(at.get('Vigor', 50), at.get('Vontade', 50)), 0, False, 0) + TN.RESISTE + 2 * n['n'] + mais; dele = L.resistencia(S, e, fam) + L.D.d(20) + L.D.d(20)
    if dele >= meu: L.diz(S, f"    {e['nome']} aguenta ({dele:g} contra {meu:g})".replace('.', ',')); return False
    e['calejo_m'][fam] += 1; return True


def _apanha(S, f, e, d, que, queima=False): return _UL()._fere(S, f, e, d, que, queima)
def _medio(S, f, e): return _UL()._medio(S, f, e)
def _filete(S, f, e, q=None):
    if 'água' in S['tempo'] or _esta(S, e, 'encharcado'): return
    _L()._filete(S, e, max(1, int(q if q is not None else _medio(S, f, e) * _forte(f, 'filete', 'dragão-da-serra'))), U['filete_rodadas'], 'fogo')


def _area(S, k, casas, rodadas, f, n):
    S['nuc_area'] = [a for a in S.get('nuc_area') or [] if not (a['k'] == k and a['de'] == f['nome'])] + [dict(k=k, casas=list(casas), ate=S['r'] + rodadas - 1, de=f['nome'], n=n['n'], forca=_forca(n))]


def _em(S, f, k): return next((a for a in S.get('nuc_area') or () if a['k'] == k and f['x'] in a['casas']), None)


# ---------- os ativos que gastam ação: PODE (o que o impede), QUANDO (a regra curta do robô: o alvo, True ou None) e FAZ
def _na_linha(S, f, casas): L = _L(); s = L.frente(f); return [o for o in L.de_pe(S) if o is not f and 1 <= (o['x'] - f['x']) * s <= casas]
def _dele(f, L_): return [o for o in L_ if o['lado'] != f['lado']]
def _meu(f, L_): return [o for o in L_ if o['lado'] == f['lado'] and o is not f]


def _bafo_casas(n): return 3 if n['n'] >= 3 else 2
def _bafo_quando(S, f, n):
    if 'vento' in S['tempo']: return None
    q = _na_linha(S, f, _bafo_casas(n)); d = [e for e in _dele(f, q) if not _sem_vida(e) and not e.get('veneno')]; return True if d and len(d) > len(_meu(f, q)) else None


def _bafo(S, f, n, alvo):
    s = _L().frente(f); casas = [f['x'] + s * i for i in range(1, _bafo_casas(n) + 1)]
    if not gasta(S, f, n, f"o {nome_ativo('serpe')}: as {len(casas)} casas à frente ficam de névoa verde"): return
    if 'vento' in S['tempo'] or _ess_do_outro(S, f, 'vento'): casas = [f['x'] - s * i for i in range(0, len(casas))]; _L().diz(S, f"    o vento devolve a névoa para cima de {f['nome']}")
    _area(S, 'névoa', casas, U['nevoa_rodadas'], f, n)
    for o in _L().de_pe(S):
        if o['x'] in casas: _nevoa(S, o)
        if o['x'] in casas and not _sem_vida(o): o['atordoado'] = max(o.get('atordoado') or 0, U['nevoa_engasga']); _L().diz(S, f"    {o['nome']} engasga (perde 1 ação)")


def _nevoa(S, o):
    a = _em(S, o, 'névoa'); L = _L()
    if not a or _sem_vida(o) or L._jura(o) == 'corpo_pedra': return
    f = L.por_nome(S, a['de']); q = max(1, int(min(o['pvmax'] * _u('nevoa', a['n'] + 2), (_medio(S, f, o) * _u('nevoa_teto', a['n'] + 2)) if f else 1e9))); v = o.get('veneno') or [0, 0]
    if v[0] < q or v[1] < 2: o['veneno'] = [max(q, v[0]), max(3, v[1])]; L.diz(S, f"    a névoa verde entra em {o['nome']} ({o['veneno'][0]} por rodada)")
    if f and f['lado'] != o['lado']: o['agressor'] = f['nome']


def _sopro_quando(S, f, n):
    if S['lugar'].get('cobertura') == _L().outro(f['lado']) or _molhado(S): return None
    q = _na_linha(S, f, U['sopro_casas']); return True if _dele(f, q) and not _meu(f, q) else None


def _sopro(S, f, n, alvo):
    q = _na_linha(S, f, U['sopro_casas'])
    if not gasta(S, f, n, f"o Sopro, em {U['sopro_casas']} casas de linha"): return
    corta = .5 if _molhado(S) or _ess_do_outro(S, f, 'água') or S['lugar'].get('cobertura') == _L().outro(f['lado']) else 1
    for e in q:
        if e['estado'] != 'pe' or f['estado'] != 'pe': continue
        d = _medio(S, f, e) * _u('sopro', n) * _forca(n) * (U['sopro_fome'] if n['grau'] in (2, 3) else 1) * (.5 if _esta(S, e, 'encharcado') else corta)
        if ligado(S, e, 'dragão-da-serra'): _mostra(ligado(S, e, 'dragão-da-serra')); _L().diz(S, f"    o fogo não pega em {e['nome']}"); continue
        if _apanha(S, f, e, d, 'o fogo', corta == 1) and e['estado'] == 'pe' and corta == 1: _filete(S, f, e)


def _colados(S, f): return [e for e in _L().inimigos(S, f) if _L().dist(f, e) <= 1]
def _enrosca_quando(S, f, n):
    q = [e for e in _colados(S, f) if not _L()._no_ar(S, e) and not _st(e, 'preso')]; return True if q else None


def _enrosca(S, f, n, alvo):
    L = _L()
    if not gasta(S, f, n, 'Enrosca: o chão em volta vira lama'): return
    if any(_tem_ess(L.arma_de(S, o), 'gelo') for o in L.de_pe(S)): L.diz(S, '    o gelo endurece a lama antes de ela pegar'); return
    f['_uni_mais'] = f.get('_uni_mais', 0) + 1               # a lama sobe sozinha: a ação volta
    _area(S, 'lama', range(f['x'] - U['enrosca'], f['x'] + U['enrosca'] + 1), _u('lama_rodadas', n), f, n)
    for e in _colados(S, f):
        if L._no_ar(S, e): L.diz(S, f"    {e['nome']} está no ar, e ri"); continue
        if _pega(S, f, e, n, 'pernas'): _poe(e, 'preso', 1); L.diz(S, f"    {e['nome']} fica preso na lama")


def _ve_no_escuro(S, e): L = _L(); return bool(L._luz(S, e, L.arma_de(S, e)) or L.tem(e, 'noturno') or L.tem(e, 'vê no escuro') or ligado(S, e, 'dragão-das-grutas') or L._ld(e, 'noite'))
def _apaga_quando(S, f, n):
    L = _L(); return True if 'escuro' not in S['tempo'] and _ve_no_escuro(S, f) and any(L.dist(f, e) <= 3 for e in L.inimigos(S, f)) and not any(_ve_no_escuro(S, e) for e in L.inimigos(S, f)) else None


def _apaga(S, f, n, alvo):
    if not gasta(S, f, n, 'Apaga: tocha e luz fraca morrem'): return
    if _ess_do_outro(S, f, 'luz'): _L().diz(S, '    a luz do outro lado não morre: o escuro não fecha'); return
    if 'escuro' not in S['tempo']: S['tempo'].append('escuro'); S['nuc_escuro'] = S['r'] + U['escuro'] - 1; _L().diz(S, '    o campo fica no escuro')


def _corpos(S, f):
    return [o for o in S['L'] if o['estado'] in ('morto', 'caido') and o is not f and not o.get('erguido') and not o.get('nuc_po') and o.get('ocupa', 1) <= 2 and not _L().tem(o, 'imaterial') and not (o['lado'] == f['lado'] and (o['estado'] == 'caido' or o.get('id')))]


def _de_pe_quando(S, f, n): q = sorted(_corpos(S, f), key=lambda o: -o['pvmax']); return q[0]['nome'] if q and not _nao_deita(S, f) else None
def _nao_deita(S, f): return any(_tem_ess(_L().arma_de(S, e), 'sal') or 'esconjuro' in (e.get('feiticos') or ()) for e in _L().inimigos(S, f))
def _de_pe(S, f, n, alvo):
    L = _L(); q = _corpos(S, f); o = next((o for o in q if o['nome'] == alvo), None) or (sorted(q, key=lambda o: -o['pvmax']) or [None])[0]
    if o is None: L.diz(S, f"  {f['nome']} chama, e nenhum corpo responde"); return
    if not gasta(S, f, n, f"De Pé. {o['nome']} abre os olhos"): return
    if _nao_deita(S, f): L.diz(S, '    o sal (ou a palavra) do outro lado o deita de novo'); return
    import copy
    x = copy.deepcopy(o); o['estado'] = 'morto'; o['nuc_po'] = True
    for k in ('id', 'controla', 'lider', 'guarda', 'gastou', 'elixires_gastos', 'venenos_gastos', 'encantos_gastos', 'maldicoes_postas', 'marcas', 'dom_fez', 'erguido', 'estavel', 'moral_r', 'avisou_fol', 'avisou_mana', 'fase', 'nuc', 'nuc_po', 'nuc_st', 'nuc_usou'): x.pop(k, None)
    nm = f"{o['nome']}, de pé"; i = 1
    while L.por_nome(S, nm): i += 1; nm = f"{o['nome']}, de pé ({i})"
    x.update(nome=nm, feridas=[], pv=max(1, int(x['pvmax'] * min(.8, U['de_pe'] * _forca(n)))), moral='firme', papel='frente', est={}, calejo=0, canaliza=None, feiticos=[], mana=0, mana_max=0, carga={}, elixires=[], encantos=[], fases=[],
             tracos=list(dict.fromkeys(list(x.get('tracos') or []) + ['sem vida'])), funda=None, doses=0, curado=0, erguido=True, nuc_de_pe=f['nome'])
    x = L._entra(S, x, f['lado'], o['x']); x['chao'] = False


def _bateu_nele(S, f): return [e for e in _L().inimigos(S, f) if (f.get('nuc_bateu') or {}).get(e['nome'], -9) >= S['r'] - 1]
def _nao_olha(S, e): return bool(_L().arma_de(S, e)['distancia'] or (e.get('est') or {}).get('cego') or _sem_vida(e) and _L().tem(e, 'imaterial'))
def _olho_quando(S, f, n): q = [e for e in _bateu_nele(S, f) if not _nao_olha(S, e) and not _st(e, 'pedra') and _L()._pode_perder(e) and not _L()._chefe(e)]; return max(q, key=lambda e: e['pv'])['nome'] if q else None
def _olho(S, f, n, alvo):
    L = _L(); e = L.por_nome(S, alvo) if isinstance(alvo, str) else None
    if e is None or e not in _bateu_nele(S, f): L.diz(S, f"  {f['nome']} abre o olho, mas só vira pedra quem o atacou agora"); return
    if not gasta(S, f, n, f"Olho de Pedra, em {e['nome']}"): return
    if _nao_olha(S, e): L.diz(S, f"    {e['nome']} não o olha"); return
    if L.efeito(S, e, 'refletora') and not L._chefe(f): L.diz(S, '    a superfície devolve o olhar'); e, f = f, e
    if _tem_ess(L.arma_de(S, e), 'som'): L.diz(S, '    o som estilhaça a pedra antes de ela fechar'); return
    if L._chefe(e): e['exposto'] = max(e['exposto'], S['r'] + 1); L.diz(S, f"    {e['nome']} é grande demais para a pedra: fica exposto"); return
    if not L._pode_perder(e): L.diz(S, f"    {e['nome']} ainda está duro da última: não pega"); return
    if _pega(S, f, e, n, 'cabeca', _u('olho_mais', n)):
        _poe(e, 'pedra', 2 if n['n'] >= 3 else 1); L.diz(S, f"    {e['nome']} vira pedra"); f['_uni_mais'] = f.get('_uni_mais', 0) + 1      # pegou: o olho não custou a mão
        L._para(S, e, f"{e['nome']} virou pedra", so_controlado=True)


def _cresce_quando(S, f, n):
    q = [e for e in _L().inimigos(S, f) if _L().dist(f, e) <= 2]; return True if q and f['arma']['alcance'] > 1 and not any(_L().arma_de(S, e)['distancia'] or _L().arma_de(S, e)['haste'] for e in _L().inimigos(S, f)) else None


def _cresce(S, f, n, alvo):
    if not gasta(S, f, n, 'Cresce'): return
    f['nuc_cresce'] = S['r'] + U['cresce'] - 1
    for w in (f['arma'], f.get('arma2')):
        if w and not w['distancia'] and not w.get('nuc_alc'): w['alcance'] += 1; w['nuc_alc'] = 1


def _descresce(S, f):
    f.pop('nuc_cresce', None)
    for w in (f['arma'], f.get('arma2')):
        if w and w.pop('nuc_alc', None): w['alcance'] -= 1
    if f['estado'] == 'pe': _L().diz(S, f"  {f['nome']} volta ao tamanho dele")


def _faixa_quando(S, f, n):
    L = _L(); q = [e for e in L.inimigos(S, f) if L.dist(f, e) <= U['faixa'] and not _st(e, 'preso') and not _queima(S, e)]
    lon = [e for e in q if _lanca(e)] or [e for e in q if L.dist(f, e) >= 2 and (L.arma_de(S, f)['distancia'] or L.arma_de(S, f)['alcance'] > 1)] or ([max(q, key=lambda e: e['pv'])] if len(L.de_pe(S, f['lado'])) > 1 and q else [])
    return lon[0]['nome'] if lon else None


def _queima(S, e): return any(x[2] == 'fogo' for x in e.get('filetes') or []) or bool(e.get('queimando')) or bool(_L().arma_de(S, e).get('queima')) or _tem_ess(_L().arma_de(S, e), 'fogo') or bool(ligado(S, e, 'elemental-do-fogo'))
def _faixa(S, f, n, alvo):
    L = _L(); e = L.por_nome(S, alvo) if isinstance(alvo, str) else None
    if e is None or L.dist(f, e) > U['faixa']: L.diz(S, f"  a faixa de {f['nome']} não chega a ninguém"); return
    if not gasta(S, f, n, f"a Faixa enrola {e['nome']}"): return
    if _queima(S, e): L.diz(S, '    o fogo queima a faixa'); return
    if _tem_ess(L.arma_de(S, e), 'passagem') or ligado(S, e, 'espectro'): L.diz(S, '    a faixa escorre, sem ter no que pegar'); return
    t = 1; _poe(e, 'preso', t); _poe(e, 'calado', t); _perde_feitico(S, e); L.diz(S, f"    {e['nome']} fica preso e calado")


def _perde_feitico(S, e):
    if S.get('magia') and e.get('canaliza'): import magia; magia.perde(S, e, 'a voz não sai')


def _comum(w): return not (w.get('ess') or w.get('area') or w.get('encantado') or w.get('nucleo_de')) and not any(k in (w.get('efeitos') or {}) for k in ('mordida', 'luz', 'brasa'))
def _atravessa_quando(S, f, n):
    L = _L(); q = [e for e in _colados(S, f) if _comum(L.arma_de(S, e)) and not e.get('nuc_cresce')]; return True if q and f['pv'] < f['pvmax'] * .8 and not _ess_do_outro(S, f, 'espinho') else None


def _atravessa(S, f, n, alvo):
    L = _L()
    if not gasta(S, f, n, 'Atravessa'): return
    if _ess_do_outro(S, f, 'espinho'): L.diz(S, '    um espinho o prende deste lado'); return
    f['nuc_costas'] = S['r']; f['nuc_passa'] = _u('passa_golpes', n); e = L.por_nome(S, alvo) if isinstance(alvo, str) and alvo else None
    if e is not None and e is not f: s = 1 if e['x'] >= f['x'] else -1; x0 = f['x']; f['x'] = e['x'] + s; L.diz(S, f"    passa por dentro de quem está no caminho e sai do outro lado de {e['nome']}"); L._pisou(S, f, x0, f['nome'])
    else: L.diz(S, f"    {'o próximo golpe' if f['nuc_passa'] == 1 else 'os próximos dois golpes'} de aço comum" + (' passa' if f['nuc_passa'] == 1 else ' passam') + ' por ele')


def _fera_quando(S, f, n):
    L = _L(); c = _colados(S, f); m = [o for o in L.de_pe(S, f['lado']) if o is not f and L.dist(f, o) <= 2]; return True if c and not m and not f.get('nuc_fera') else None


def _fera(S, f, n, alvo):
    L = _L()
    if not gasta(S, f, n, 'A Fera'): return
    if _ess_do_outro(S, f, 'gelo'): L.diz(S, '    o gelo prende o bicho antes de ele sair'); _poe(f, 'preso', 1); return
    f['nuc_fera'] = dict(ate=S['r'] + U['fera'] - 1, controla=bool(f.get('controla'))); f['controla'] = False; S['ordens'].pop(f['nome'], None)
    f['_uni_mais'] = f.get('_uni_mais', 0) + 1; L.diz(S, f"    {f['nome']} não ouve mais ninguém: vai no mais perto, amigo ou não")


def _mansa(S, f, porque):
    x = f.pop('nuc_fera', None)
    if x: f['controla'] = x['controla'] or f.get('controla'); _L().diz(S, f"  {porque}"); _L()._para(S, f, f"{f['nome']} voltou a si", so_controlado=True)


def _acende_quando(S, f, n): return True if _colados(S, f) and not _molhado(S) and not f.get('nuc_acende') and not [o for o in _meu(f, _L().de_pe(S)) if _L().dist(f, o) <= 1] else None
def _acende(S, f, n, alvo):
    if not gasta(S, f, n, 'Acende Tudo'): return
    if _molhado(S) or _esta(S, f, 'encharcado') or any(_tem_ess(_L().arma_de(S, o), 'água') and _L().dist(f, o) <= 1 for o in _L().inimigos(S, f)): _L().diz(S, '    a água apaga na hora'); return
    f['nuc_acende'] = S['r'] + U['acende'] - 1
    for o in _L().de_pe(S):      # a primeira labareda pega quem já está colado
        if o is not f and _L().dist(f, o) <= 1 and not ligado(S, o, 'dragão-da-serra') and not _L()._no_ar(S, o): _apanha(S, f, o, _medio(S, f, o) * U['acende_estouro'], 'a labareda', True)


def _teto(S): return bool(S.get('masmorra') or S['lugar'].get('largura') or S['lugar'].get('teto'))
def _mergulho_pode(S, f, n): return 'o teto é baixo demais' if _teto(S) else 'não há asa que saia da lama' if f['preso'] or _st(f, 'preso') else None
def _mergulho_quando(S, f, n):
    L = _L(); q = [e for e in L.inimigos(S, f) if 2 <= L.dist(f, e) <= U['mergulho'] and not (L.arma_de(S, e)['haste'] and e['postura'] == 'defensiva')]
    if L.arma_de(S, f)['distancia'] or L.alvos(S, f, L.arma_de(S, f)): q = [e for e in q if _lanca(e) or L.arma_de(S, e)['distancia']]
    return min(q, key=lambda e: e['pv'] / e['pvmax'])['nome'] if q else None


def _mergulho(S, f, n, alvo):
    L = _L(); e = L.por_nome(S, alvo) if isinstance(alvo, str) else None
    if e is None or e['estado'] != 'pe' or L.dist(f, e) > U['mergulho']: L.diz(S, f"  não há em quem {f['nome']} mergulhar"); return
    if not gasta(S, f, n, f"Mergulho, em {e['nome']}"): return
    w = L.arma_de(S, e)
    if w['haste'] and e['postura'] == 'defensiva': L.diz(S, f"    a haste de {e['nome']} estava à espera"); L.golpe(S, e, f, w, livre='a haste firmada')
    if f['estado'] != 'pe': return
    x0 = f['x']; f['x'] = e['x'] - (1 if e['x'] > x0 else -1); m = f['arma'] if not f['arma']['distancia'] and not f['sem_arma'] else f['punho']; f['nuc_mergulha'] = n['cat']; L.golpe(S, f, e, m); f.pop('nuc_mergulha', None); f['fol'] -= m['folego']
    if f['estado'] == 'pe': L._pisou(S, f, x0, f['nome'])


def _surdo_ao_grito(S, e): return _sem_vida(e) or _tem_ess(_L().arma_de(S, e), 'silêncio')
def _grito_quando(S, f, n):
    L = _L(); q = [o for o in L.de_pe(S) if o is not f and L.dist(f, o) <= U['grito'] and not _surdo_ao_grito(S, o)]; d = _dele(f, q); return True if d and (len(d) > 1 or any(_lanca(e) for e in d) and not any(_lanca(o) for o in _meu(f, q))) else None


def _grito(S, f, n, alvo):
    L = _L()
    if not gasta(S, f, n, 'o Grito'): return
    for e in L.de_pe(S):
        if e is f or L.dist(f, e) > U['grito']: continue
        if _surdo_ao_grito(S, e): L.diz(S, f"    {e['nome']} não ouve"); continue
        _poe(e, 'calado', 1); _perde_feitico(S, e); L.diz(S, f"    {e['nome']} fica sem voz e com a cabeça a zunir")
        L._carga(S, e, dict(cat=n['cat']), 'cabeca', int((U['grito_carga'] + U['grito_n'] * n['n']) * _forca(n)), dict(cat=0), True, None)
        if e['estado'] == 'pe' and e['lado'] != f['lado'] and not e['perde_turno'] and not e['atordoado'] and _pega(S, f, e, n, 'cabeca', U['grito_mais']): e['atordoado'] = U['grito_perde']; L.diz(S, f"    {e['nome']} perde as próximas ações")


def _prensa(S, f, e, s):
    """o que há atrás de e, no rumo da carga: gente, parede ou beira"""
    L = _L(); nx = e['x'] + s; o = next((o for o in L.de_pe(S) if o is not e and o is not f and o['x'] == nx), None)
    if o: return o['nome']
    if S['lugar'].get('sem_saida') == e['lado'] and s == -L.frente(e) or S.get('var') and G.algum('luta.barra', S, e, nx): return 'a parede'
    return None


def _corredor(S, f):
    L = _L(); s = L.frente(f); return s, sorted([o for o in L.de_pe(S) if o is not f and 1 <= (o['x'] - f['x']) * s <= U['arranca']], key=lambda o: (o['x'] - f['x']) * s)


def _arranca_pode(S, f, n): return 'preso, não arranca' if f['preso'] or _st(f, 'preso') or f['chao'] else None
def _arranca_quando(S, f, n):
    s, q = _corredor(S, f); d = _dele(f, q); return True if d and not d[-1]['chao'] and not _meu(f, q) and _prensa(S, f, d[-1], s) and not any(_L().arma_de(S, e)['haste'] and e['postura'] == 'defensiva' for e in d) else None


def _arranca(S, f, n, alvo):
    L = _L(); s, q = _corredor(S, f); f['var_mais'] = T.ACOES - 1
    if not gasta(S, f, n, 'Arranca, de cabeça baixa'): return
    if _ess_do_outro(S, f, 'vento'): L.diz(S, '    o vento o tira da linha: passa ao lado de todos'); q = []
    h = next((e for e in _dele(f, q) if L.arma_de(S, e)['haste'] and e['postura'] == 'defensiva'), None)
    if h: L.diz(S, f"    a haste firmada de {h['nome']} o espera"); L.golpe(S, h, f, L.arma_de(S, h), livre='a haste firmada')
    if f['estado'] != 'pe': return
    pr = _prensa(S, f, q[-1], s) if q else None
    for e in q:
        if L._derruba(S, f, e) and not e['chao']: e['chao'] = True; L.diz(S, f"    {e['nome']} vai ao chão")
    x0 = f['x']; f['x'] = (q[-1]['x'] - s) if pr else x0 + s * U['arranca']
    if pr: e = q[-1]; L.diz(S, f"    {e['nome']} fica prensado contra {pr}"); _apanha(S, f, e, _medio(S, f, e) * _u('arranca_golpe', n) * min(1, _forca(n)), 'a cabeçada')
    else: f['aberto'] = max(f['aberto'], S['r'] + 1); L.diz(S, f"    {f['nome']} não prensa ninguém e fica aberto")
    if f['estado'] == 'pe' and f['x'] != x0: L._pisou(S, f, x0, f['nome'])


def _papo_quando(S, f, n): L = _L(); return True if any(_lanca(e) and L.dist(f, e) <= _u('papo_casas', n) + 1 for e in L.inimigos(S, f)) and not f.get('nuc_papo') else None
def _papo(S, f, n, alvo):
    if not gasta(S, f, n, f"Papo Cheio: a peça abre a boca"): return
    if _ess_do_outro(S, f, 'elo'): _L().diz(S, '    e o elo a cala'); return
    f['nuc_papo'] = dict(ate=S['r'] + U['papo'] - 1, q=0)


def _cura_se(S, e): return bool(_L().tem(e, 'regenera') or _L().efeito(S, e, 'regenera') or _L().efeito(S, e, 'mordida') or (e.get('elixires') or 0) or any(x in ('cura', 'cura-em-roda') for x in e.get('feiticos') or ()))
def _canteiro_quando(S, f, n):
    L = _L(); q = [e for e in L.inimigos(S, f) if L.dist(f, e) <= U['canteiro'] and not _em(S, e, 'canteiro')]; c = [e for e in q if _cura_se(S, e) and e['pv'] < e['pvmax'] * .8] or [e for e in q if L.arma_de(S, f)['distancia'] and 2 <= L.dist(f, e) <= 3 and not L.arma_de(S, e)['distancia']] or sorted((e for e in q if L.dist(f, e) <= 1 and not _sem_vida(e)), key=lambda e: -e['pv'])
    return c[0]['nome'] if c else None


def _canteiro(S, f, n, alvo):
    L = _L(); e = L.por_nome(S, alvo) if isinstance(alvo, str) else None
    if e is None or L.dist(f, e) > U['canteiro']: L.diz(S, f"  o canteiro de {f['nome']} não chega lá"); return
    if not gasta(S, f, n, f"o Canteiro: a casa de {e['nome']} floresce, cinza"): return
    if any(_tem_ess(L.arma_de(S, o), 'fogo') for o in L.de_pe(S)): L.diz(S, '    o fogo limpa a casa antes de ela abrir'); return
    x = e['x'] + (L.frente(f) if 'vento' in S['tempo'] else 0)
    if x != e['x']: L.diz(S, '    o vento o leva uma casa para lá')
    _area(S, 'canteiro', [x], U['canteiro_rodadas'], f, n); [(_come(S, o), o['estado'] == 'pe' and _pisa_canteiro(S, o)) for o in L.de_pe(S) if o['x'] == x]


def _come(S, o):
    """o mofo come quem está na casa, na hora em que abre e no começo de cada turno ali (sem vida não tem o que apodrecer, e quem o chamou não é comido)"""
    a = _em(S, o, 'canteiro'); f = a and _L().por_nome(S, a['de'])
    if a and f and o is not f and not _sem_vida(o): _apanha(S, f, o, _medio(S, f, o) * U['canteiro_come'] * a['forca'], 'o mofo')


def _pisa_canteiro(S, o):
    a = _em(S, o, 'canteiro'); f = a and _L().por_nome(S, a['de'])
    if not a or o is f or _st(o, 'lento') or not f: return
    if _pega(S, f, o, dict(n=a['n']), 'pernas'): _poe(o, 'lento', 1); _L().diz(S, f"    {o['nome']} fica lento")


def _muda_quando(S, f, n): return True if any(_lanca(e) for e in _L().inimigos(S, f)) and not any(_lanca(o) for o in _L().de_pe(S, f['lado'])) and not _muda(S) else None
def _muda(S): return S.get('nuc_muda', -1) >= S['r']
def _cala_tudo(S, f, n, alvo):
    L = _L()
    if not gasta(S, f, n, 'a Rodada Muda: nenhum som sai de ninguém'): return
    if any(_tem_ess(L.arma_de(S, o), 'som') for o in L.inimigos(S, f)): L.diz(S, '    e um som a rasga'); return
    _custa(S, f, _u('muda_custa', n), 'calar tudo'); S['nuc_muda'] = S['r'] + _u('muda_dura', n); f['var_mais'] = U['muda'][min(5, n['cat'])]; f['fol'] = max(1, f['fol'] + _u('muda_folego', n)); [_perde_feitico(S, o) for o in L.de_pe(S)]
    for o in L.de_pe(S):
        if o.get('guarda'): o['nuc_guarda'] = o['guarda']; o['guarda'] = None


PODE = {'necromante': lambda S, f, n: None if _corpos(S, f) else 'não há corpo caído que responda', 'grifo': _mergulho_pode, 'boi-de-cerro': _arranca_pode, 'gigante': lambda S, f, n: 'no corredor não cabe' if S['lugar'].get('largura') else None}
QUANDO = {'serpe': _bafo_quando, 'dragão-da-serra': _sopro_quando, 'verme-do-brejo': _enrosca_quando, 'dragão-das-grutas': _apaga_quando, 'necromante': _de_pe_quando, 'basilisco': _olho_quando, 'gigante': _cresce_quando, 'múmia': _faixa_quando,
          'espectro': _atravessa_quando, 'lobisomem': _fera_quando, 'elemental-do-fogo': _acende_quando, 'grifo': _mergulho_quando, 'harpia': _grito_quando, 'boi-de-cerro': _arranca_quando, 'serpe-do-lodo': _papo_quando, 'bolor': _canteiro_quando,
          'fiandeira': _muda_quando}
FAZ = {'serpe': _bafo, 'dragão-da-serra': _sopro, 'verme-do-brejo': _enrosca, 'dragão-das-grutas': _apaga, 'necromante': _de_pe, 'basilisco': _olho, 'gigante': _cresce, 'múmia': _faixa, 'espectro': _atravessa, 'lobisomem': _fera,
       'elemental-do-fogo': _acende, 'grifo': _mergulho, 'harpia': _grito, 'boi-de-cerro': _arranca, 'serpe-do-lodo': _papo, 'bolor': _canteiro, 'fiandeira': _cala_tudo}
PEDE_ALVO = ('basilisco', 'múmia', 'grifo', 'bolor')
TURNO_TODO = ('boi-de-cerro',)
ARMADOS = tuple(k for k in TN.NUCLEOS if sem_acao(k))         # hidra, vampiro, cavaleiro, golem, garça


def armado(S, f, esp):
    """o ativo que não gasta ação está pronto? De quem o jogador comanda, só o que ele armou (o Até o Fim age sozinho: é o dia dele que se acaba)"""
    n = next((n for n in f.get('nuc') or () if n['esp'] == esp), None)
    if not n or nega(S, f, n): return None
    return n if n['armado'] or not f.get('controla') or esp == 'cavaleiro-da-cova' else None


# ---------- os pontos
@G.em('luta.abre')
def _abre(S):
    if not prepara(S): return
    for f in S['L']:
        if cobra(f, 'gigante'): f['fol'] = max(1, f['fol'] + U['gigante_folego']); _L().diz(S, f"  {f['nome']} começa sem fôlego: a peça quer comer")


@G.em('luta.turno')
def _turno(S, f):
    if not S.get('nuc'): return
    L = _L(); st = f.get('nuc_st')
    if st:
        if st.get('pedra'): f['perde_turno'] = True; L.diz(S, f"  {f['nome']} é pedra")
        for k in list(st):
            if st[k] <= 0: st.pop(k); k == 'pedra' and L.diz(S, f"  a pedra solta {f['nome']}")
            else: st[k] -= 1
        if not st: f.pop('nuc_st')
    x = f.pop('nuc_extra', None)
    if x and not f['perde_turno']: f['_uni_mais'] = f.get('_uni_mais', 0) + x; f['nuc_seco'] = f['turnos_n']; L.diz(S, f"  a ferida de {f['nome']} brota: {'um golpe' if x == 1 else 'dois golpes'} a mais"); _brota_carne(S, f)
    if f.get('nuc_fera') and not f['perde_turno']:
        if f.get('controla'): f['controla'] = False; f['nuc_fera']['controla'] = True; S['ordens'].pop(f['nome'], None); L.diz(S, f"  {f['nome']} não ouve ordem nenhuma: é a fera (`{f['nome']}: calma`)")
        f['_uni_mais'] = f.get('_uni_mais', 0) + 1
    if _em(S, f, 'névoa'): _nevoa(S, f)
    if _em(S, f, 'canteiro'):
        _come(S, f)
        if f['estado'] != 'pe': return
        _pisa_canteiro(S, f)
    if f['x'] != f.get('nuc_x'): f['nuc_mexeu'] = True
    else: f.pop('nuc_mexeu', None)
    f['nuc_x'] = f['x']


def _brota_carne(S, f):
    """a carne que brota devolve um tanto do PV (o começo do turno seguinte à ferida)"""
    n = next((n for n in f['nuc'] if n['esp'] == 'hidra'), None); q = min(f['pvmax'] - f['pv'], int(f['pvmax'] * _u('brota_pv', n))) if n else 0
    if q > 0: q = _L()._cura(S, f, q, f, 'corpo', 'brota'); f['pv'] += q; S['dano_r'] -= q / f['pvmax']


@G.em('luta.decide', ordem=40)
def _decide(S, f, pagou):
    if not S.get('nuc'): return None
    if f.get('nuc_fera'): return _da_fera(S, f)
    if not f.get('nuc') or f['chao'] or f['fol'] <= 0: return None
    for n in f['nuc']:
        q = QUANDO.get(n['esp'])
        if not q or nega(S, f, n) or n['esp'] in TURNO_TODO and pagou: continue
        if S['r'] < 2 and _a_vista(S, f, n): continue
        a = q(S, f, n)
        if a: return ('nucleo', n['esp'], a if isinstance(a, str) else None)
    return None


def _a_vista(S, f, n):
    """a resposta deste ativo está à vista do outro lado? (o tempo que o corta, a arma que o espera, a essência que o desfaz)"""
    L = _L(); ini = L.inimigos(S, f); ess = {'serpe': 'vento', 'dragão-da-serra': 'água', 'verme-do-brejo': 'gelo', 'dragão-das-grutas': 'luz', 'necromante': 'sal', 'basilisco': 'som', 'múmia': 'passagem', 'espectro': 'espinho', 'lobisomem': 'gelo',
                                             'elemental-do-fogo': 'água', 'harpia': 'silêncio', 'boi-de-cerro': 'vento', 'serpe-do-lodo': 'elo', 'bolor': 'fogo', 'fiandeira': 'som'}.get(n['esp'])
    return bool(ess and _ess_do_outro(S, f, ess)) or n['esp'] in ('dragão-da-serra', 'elemental-do-fogo') and _molhado(S) or n['esp'] in ('gigante', 'grifo', 'boi-de-cerro') and any(L.arma_de(S, e)['haste'] for e in ini) or any(n['esp'] in (e.get('nuc_contra') or ()) for e in ini)


def _da_fera(S, f):
    L = _L(); w = L.arma_de(S, f); q = sorted([o for o in L.de_pe(S) if o is not f], key=lambda o: (L.dist(f, o), o['lado'] == f['lado']))
    if not q: return None
    if f['chao']: return ('levanta',)
    if f['fol'] < min(w['folego'], f['folmax']): return ('folego',)
    e = q[0]; d = L.dist(f, e)
    if d <= max(1, w['alcance']) and not (w['distancia'] and d < 2): return ('golpe', e)
    return ('anda', 1 if e['x'] > f['x'] else -1, False, e) if e['lado'] != f['lado'] else ('espera',)


@G.em('luta.acao')
def _acao(S, f, ac):
    if ac[0] != 'nucleo': return False
    prepara(S); n = next((n for n in f.get('nuc') or () if n['esp'] == ac[1]), None); L = _L()
    if not n: return True
    q = nega(S, f, n)
    if q: L.diz(S, f"  {f['nome']} chama {nome_ativo(ac[1])}: {q}"); L._para(S, f, f"o núcleo de {f['nome']} não respondeu: {q}", so_controlado=True); return True
    FAZ[ac[1]](S, f, n, ac[2] if len(ac) > 2 else None); return True


@G.em('luta.passo')
def _passo(p, S, f):
    if not S.get('nuc') or p >= T.PASSO: return None
    n = ligado(S, f, 'verme-do-brejo')
    if n and not (f.get('est') or {}).get('lento') and any(k in S['tempo'] for k in ('lama', 'água')): _mostra(n); return T.PASSO


@G.em('luta.pisou')
def _pisou(S, f, de):
    if not S.get('nuc'): return False
    if S.get('nuc_area'):
        if _em(S, f, 'névoa'): _nevoa(S, f)
        if _em(S, f, 'canteiro'): _pisa_canteiro(S, f)
        a = _em(S, f, 'lama')
        if a and a['de'] != f['nome'] and not _L()._no_ar(S, f) and not ligado(S, f, 'verme-do-brejo'): return True
    return _st(f, 'lento')


@G.em('luta.barra')
def _barra(S, f, nx): return bool(S.get('nuc') and S.get('anda') == f['nome'] and (_st(f, 'preso') or _st(f, 'pedra')))


@G.em('luta.recusa')
def _recusa(S, f, ac):
    if not S.get('nuc'): return None
    if ac[0] == 'anda' and _st(f, 'preso'): return f"{f['nome']} está preso: não sai do lugar"
    if (ac[0] == 'anda' and ac[2] or ac[0] == 'fugir') and cobra(f, 'boi-de-cerro'): return f"a peça de {f['nome']} não volta atrás: não recua"
    if _muda(S) and ac[0] in ('dobrar', 'animar'): return 'nenhum som sai: não há ordem que se ouça'
    return None


@G.em('luta.alvo')
def _alvo(S, f, limpos):
    if not S.get('nuc') or f['turnos_n'] != 1 or len(limpos) < 2: return None
    fica = [x for x in limpos if not ligado(S, x[0], 'basilisco')]
    if len(fica) == len(limpos) or not fica: return None
    [_mostra(ligado(S, x[0], 'basilisco')) for x in limpos if x not in fica]
    return min(fica, key=lambda x: x[0]['pv'] / x[0]['pvmax'])


@G.em('luta.fixo')
def _fixo(S, f, qual, w=None, alvo=None):
    if not S.get('nuc'): return 0
    v = 0
    if qual == 'acerto':
        tiro = (w or {}).get('distancia')
        if f.get('nuc'):
            if 'escuro' in S['tempo'] and not _luz_dele(S, f, w):
                n = ligado(S, f, 'dragão-das-grutas')
                if n: v -= round(2 * T.TEMPO['escuro']['tiro' if tiro else 'acerto'] * U['olho_fundo'][min(5, n['cat'])]) / 2; _mostra(n)
            if f.get('nuc_costas') == S['r']: v += U['passa_acerto']
            if cobra(f, 'dragão-das-grutas') and 'escuro' not in S['tempo'] and not S.get('masmorra'): v += U['sol']
        if alvo is not None and f['turnos_n'] == 1 and not f.get('nuc_ja_olhou') and ligado(S, alvo, 'basilisco') and not tiro: v += U['olhar']; _mostra(ligado(S, alvo, 'basilisco'))
    elif qual == 'defesa':
        if f.get('nuc_cresce'): v += _forte(f, 'cresce_defesa')
        if _st(f, 'preso') and not f['preso']: v += T.PRESO
        if 'água' in S['tempo'] and ligado(S, f, 'verme-do-brejo'): v -= T.TEMPO['água']['defesa']
    return v


def _luz_dele(S, f, w): L = _L(); return L._ld(f, 'noite') or L._luz(S, f, w or f['arma']) or L.tem(f, 'vê no escuro') or L.tem(f, 'noturno')


@G.em('luta.dado')
def _dado(j, S, a, e, w, df, bon):
    if not S.get('nuc'): return None
    if a.get('nuc_seco') == a['turnos_n'] and j['crit']: a.pop('nuc_seco'); return dict(j, crit=False)


def _forte(a, que='cresce_golpe', de='gigante'): return _u(que, next((n['cat'] for n in a.get('nuc') or () if n['esp'] == de), 3))


@G.em('luta.pilha')
def _pilha(S, a, e, w):
    if not S.get('nuc'): return 0
    return (min(U['papo_teto'], a['nuc_cheio'] * U['papo_mais']) if a.get('nuc_cheio') and w.get('item') else 0) + (U['mergulho_golpe'][min(5, a['nuc_mergulha'])] if a.get('nuc_mergulha') else 0) + (_forte(a) if a.get('nuc_cresce', -1) >= S['r'] and w.get('item') and not w['distancia'] else 0) + (_forte(a, 'fera_golpe', 'lobisomem') if a.get('nuc_fera') else 0)


@G.em('luta.dano')
def _dano(dano, S, a, e, w):
    if not S.get('nuc') or dano <= 0: return None
    L = _L(); d = dano
    if e.get('nuc_passa') and _comum(w): e['nuc_passa'] -= 1; e['nuc_passa'] <= 0 and e.pop('nuc_passa'); L.diz(S, f"    o golpe passa por dentro de {e['nome']}"); return 0
    if e.get('nuc_contra') and a.get('bicho') and _especie(a) in e['nuc_contra'] and _especie(a) not in (e.get('nuc_contra_foi') or []) and (w.get('area') or d >= e['pvmax'] * .25):
        e['nuc_contra_foi'] = (e.get('nuc_contra_foi') or []) + [_especie(a)]; L.diz(S, f"    a peça de {e['nome']} conhece este bicho, e responde: não acontece nada"); return 0
    if _st(e, 'pedra'): d *= _u('pedra', next((n for n in a.get('nuc') or () if n['esp'] == 'basilisco'), 3))
    n = ligado(S, e, 'boi-de-cerro')
    if n and not w['distancia'] and not w.get('area') and e.get('nuc_dura') != S['r'] and not e.get('nuc_mexeu') and e['turnos_n'] and e['x'] == e.get('nuc_x', e['x']) and len({x for x, _ in e['golpeado']} | {a['nome']}) == 1:
        e['nuc_dura'] = S['r']; _mostra(n); d *= _u('cabeca_dura', n); L.diz(S, f"    {e['nome']} recebe de cabeça")
    return d if d != dano else None


def _especie(a): b = a.get('bicho'); return (b.get('especie') if isinstance(b, dict) else b) or None      # em S, o `bicho` do lutador é o nome da espécie (pessoas.ficha)


@G.em('luta.golpeou')
def _golpeou(S, a, e, w, dano, parte):
    if not S.get('nuc'): return
    L = _L(); a.pop('nuc_cheio', None) if dano > 0 else None
    if e.get('nuc'): e.setdefault('nuc_bateu', {})[a['nome']] = S['r']
    _anota(S, a, e, dano)
    if dano <= 0: return
    if e['estado'] == 'pe': _brota(S, a, e, w)
    n = armado(S, a, 'vampiro')
    if n and not w['distancia'] and not _sem_vida(e) and (e['sangra'] or any(x[2] != 'fogo' for x in e['filetes'])) and a['pv'] < a['pvmax'] * (1 if n['armado'] else .8) and a['estado'] == 'pe' and dano >= a['pvmax'] * .05: _bebe(S, a, e, n, dano)
    if a.get('nuc_cresce', -1) >= S['r'] and e['estado'] == 'pe': _empurra(S, a, e)
    if a.get('nuc_acende', -1) >= S['r'] and a.get('nuc_filou') != S['r'] and e['estado'] == 'pe' and not ligado(S, e, 'dragão-da-serra'): a['nuc_filou'] = S['r']; _filete(S, a, e, _medio(S, a, e) * _forte(a, 'acende_filete', 'elemental-do-fogo'))


def _bebe(S, a, e, n, dano):
    L = _L(); teto = max(0, int(a['pvmax'] * T.CURA_TETO) - a.get('curado', 0)); g = min(a['pvmax'] - a['pv'], teto, int(min(dano, a['pvmax'] * U['bebe'] * min(1, _forca(n)))))
    if g <= 0 or not gasta(S, a, n): return
    if _tem_ess(L.arma_de(S, e), 'sal'): L.diz(S, '    e o sal corta a boca'); return
    g = L._cura(S, a, g, a, 'peça', 'vampira', teto)
    if g > 0: a['pv'] += g; a['curado'] = a.get('curado', 0) + g; S['dano_r'] -= g / a['pvmax']; L.diz(S, f"  {a['nome']} BEBE (+{g}: {a['pv']}/{a['pvmax']})")


def _empurra(S, a, e):
    import habilidade as H
    if not H._move(S, a, e): return
    dx = 1 if e['x'] > a['x'] else -1 if e['x'] < a['x'] else _L().frente(a); foi = H._desliza(S, e, dx, U['empurra'])
    if foi: _L().diz(S, f"    {e['nome']} é jogado {foi} casa{'s' if foi > 1 else ''} para trás")
    H._bateu(S, a, e, dx, U['empurra'], foi)


def _brota(S, a, e, w):
    """Duas no Lugar de Uma: a ferida que acabou de abrir não fica grave, e no turno seguinte há um golpe a mais"""
    k = len(e['feridas']); era = e.get('nuc_fer', e.get('feridas_antes', 0)); e['nuc_fer'] = k
    if k <= era: return
    n = armado(S, e, 'hidra')
    if not n: return
    if w.get('queima') or _tem_ess(w, 'fogo') or _tem_ess(w, 'podridão') or any(x[2] == 'fogo' for x in e['filetes']): _L().diz(S, f"    a ferida de {e['nome']} queima, e não brota") if n['armado'] else None; return
    if not gasta(S, e, n): return
    p, g = e['feridas'][-1]
    if g:
        e['feridas'][-1] = [p, False]; outras = [x for x in e['feridas'][:-1] if x[1]]
        if p == 'braços' and not any(x[0] == 'braços' for x in outras): e['sem_arma'] = False
        if p == 'pernas' and not any(x[0] == 'pernas' for x in outras): e['preso'] = False
        if p == 'cabeça': e['atordoado'] = min(e['atordoado'], 1); e.pop('turno_cabeca', None)
    e['nuc_extra'] = _u('brota', n); _L().diz(S, f"  {e['nome']}: onde abriu uma, brotam duas" + (' (a ferida não fica grave)' if g else ''))


@G.em('luta.feiticou')
def _feiticou(S, a, e, dano, k, elemento):
    if not S.get('nuc'): return
    _anota(S, a, e, dano)
    if e['estado'] == 'pe' and dano > 0: _brota(S, a, e, dict(queima=elemento == 'fogo'))
    if elemento in ('fogo', 'gelo') and S.get('nuc_area') and a['lado'] != e['lado']:
        q = {'fogo': ('névoa', 'canteiro'), 'gelo': ('lama',)}[elemento]; n = len(S['nuc_area']); foi = [x for x in S['nuc_area'] if x['k'] in q and e['x'] in x['casas']]
        if foi:
            S['nuc_area'] = [x for x in S['nuc_area'] if x not in foi]; _L().diz(S, f"    o {elemento} limpa a casa")
            if elemento == 'gelo': [(o.get('nuc_st') or {}).pop('preso', None) for o in S['L']]


@G.em('luta.errou')
def _errou(S, a, e, w):
    if S.get('nuc') and e.get('nuc'): e.setdefault('nuc_bateu', {})[a['nome']] = S['r']


@G.em('luta.feitico')
def _feitico(dano, S, a, e, k, elemento):
    if not S.get('nuc') or dano <= 0: return None
    d = dano; L = _L()
    if _st(e, 'pedra'): d *= _u('pedra', next((n for n in a.get('nuc') or () if n['esp'] == 'basilisco'), 3))
    if k in _magias():
        n = ligado(S, e, 'golem-de-barro')
        if n and not e.get('nuc_escorreu'): e['nuc_escorreu'] = True; _mostra(n); d = min(d * U['escorre'], e['pvmax'] * U['escorre_teto']); L.diz(S, f"    a magia escorre de {e['nome']}: conta quatro quintos")
        if _foco_dorme(S, a): d *= .5
    n = ligado(S, e, 'dragão-da-serra')
    if n and elemento == 'fogo' and a['nome'] != e['nome']: _mostra(n); d *= .5 if k in _magias() else 1
    return int(d) if d != dano else None


def _magias(): return T.FEITICOS


def _foco_dorme(S, a): return any(cobra(o, 'serpe-do-lodo') and _L().dist(o, a) < 3 for o in _L().de_pe(S, a['lado']))


@G.em('luta.cura')
def _cura(g, S, e, de, tipo, k):
    if not S.get('nuc') or g <= 0: return None
    if _em(S, e, 'canteiro'): _L().diz(S, f"    no canteiro nada fecha: {e['nome']} não se cura"); return 0
    if tipo in ('poção', 'magia'):
        for o in _L().de_pe(S):
            n = ligado(S, o, 'serpe-do-lodo')
            if n and _L().dist(o, e) <= U['lodo'] and tipo == 'poção': _mostra(n); _L().diz(S, f"    a peça de {o['nome']} bebe antes: nada acontece"); return 0
    if tipo == 'magia':
        n = ligado(S, e, 'golem-de-barro')
        if n and not e.get('nuc_escorreu'): e['nuc_escorreu'] = True; _mostra(n); return int(g * U['escorre'])
        if de is not None and _foco_dorme(S, de): return int(g * .5)


BENCAO = ('bênção', 'escudo', 'guarda', 'arma-acesa', 'fúria', 'pele-de-pedra')


@G.em('luta.vai_lancar', ordem=40)
def _vai_lancar(S, f, k, alvo):
    if not S.get('nuc'): return None
    L = _L()
    if _muda(S): return 'nenhum som sai da boca'
    if _st(f, 'calado'): return 'está sem voz'
    for o in L.inimigos(S, f):                              # o papo e o engole, de quem está contra ele
        pp = o.get('nuc_papo')
        if pp and pp['ate'] >= S['r'] and L.dist(o, f) <= _forte(o, 'papo_casas', 'serpe-do-lodo'):
            pp['q'] += 1; _custa(S, o, _forte(o, 'papo_custa', 'serpe-do-lodo'), 'engolir')
            if pp['q'] >= U['papo_estoura']: _estoura(S, o)
            return f"cai na peça de {o['nome']}, que o engole ({pp['q']})"
        if alvo is not None and (alvo is o or alvo['lado'] == o['lado'] and L.dist(alvo, o) <= 1):
            n = armado(S, o, 'golem-de-barro')
            if n and (T.FEITICOS.get(k) or {}).get('grau', 1) <= _u('engole_grau', n) and gasta(S, o, n): return f"a peça de {o['nome']} o engole"
    if k in BENCAO and alvo is not None:
        for o in L.de_pe(S):
            n = ligado(S, o, 'serpe-do-lodo')
            if n and L.dist(o, alvo) <= U['lodo']: _mostra(n); return f"a peça de {o['nome']} bebe a bênção no ar"
    return None


def _custa(S, f, q, que):
    """o que o ativo cobra do próprio dono, em PV (nunca o derruba)"""
    d = min(f['pv'] - 1, int(f['pvmax'] * q))
    if d > 0: f['pv'] -= d; S['dano_r'] += d / f['pvmax']; _L().diz(S, f"    {que} custa a {f['nome']}: {d} ({f['pv']}/{f['pvmax']})")


def _estoura(S, o):
    L = _L(); o.pop('nuc_papo'); d = max(1, int(o['pvmax'] * U['papo_pv'])); o['pv'] -= d; S['dano_r'] += d / o['pvmax']
    for n in o['nuc']:
        if n['esp'] == 'serpe-do-lodo': n['usos'] = 0
    L.diz(S, f"  a peça de {o['nome']} estoura de farta: {d} ({max(o['pv'], 0)}/{o['pvmax']})")
    if o['pv'] <= 0: L._cai(S, o, 0)


@G.em('luta.cai', ordem=60)
def _cai(S, e, dano):
    if not S.get('nuc'): return False
    if e.get('nuc_fim', -1) >= S['r']: return True
    n = armado(S, e, 'cavaleiro-da-cova'); L = _L()
    if not n or e['fx_usos'].get('imortal') or L._dons(e).get('salvo_dia') or e.get('ferro_usou') or e.get('salvo_dia') or not any(o is not e for o in L.de_pe(S, e['lado'])): return False
    if dano > e['pvmax'] * _u('fim_golpe', n): return False      # o golpe grande demais a jura não segura
    if not gasta(S, e, n): return False
    e['fx_usos']['imortal'] = 1; e['nuc_salvou'] = 1; e['atordoado'] = max(e.get('atordoado') or 0, U['fim_joelho'][min(5, n['cat'])]); e['chao'] = e['chao'] or n['cat'] < 5; e['nuc_fim'] = S['r'] + U['ate_o_fim'][min(5, n['cat'])]; e['pv'] = 1
    L.diz(S, f"    {e['nome']} NÃO CAI: há um dos seus de pé, e a jura o segura (1 de PV, até o fim {'desta rodada' if e['nuc_fim'] == S['r'] else 'da rodada que vem'}; o salvamento do dia foi-se)"); L._para(S, e, f"a jura segurou {e['nome']} de pé, com 1 de PV"); return True


@G.em('luta.quebra')
def _quebra(S, f, rende): return 'fica' if S.get('nuc') and _muda(S) and rende else None


@G.em('luta.agarra')
def _agarra(S, a, e):
    n = ligado(S, e, 'gigante') if S.get('nuc') else None
    if n and a.get('ocupa', 1) <= max(2, e.get('ocupa', 1)): _mostra(n); return True
    return False


# ---------- o Desdiz: o maior dano único da rodada, por corpo
def _anota(S, a, e, dano):
    if dano <= 0 or not any(n['esp'] == 'garça-velha' for o in S['L'] for n in o.get('nuc') or ()): return
    m = S.setdefault('nuc_maior', {}).get(e['nome']); 
    if S.get('nuc_maior_r') != S['r']: S['nuc_maior'] = {}; S['nuc_maior_r'] = S['r']; m = None
    if m is None or dano > m['d']: S['nuc_maior'][e['nome']] = dict(d=dano, fer=len(e['feridas']) if len(e['feridas']) > e.get('nuc_fer_d', e.get('feridas_antes', 0)) else 0, caiu=e['estado'] in ('caido', 'morto'), de=a['nome'])
    e['nuc_fer_d'] = len(e['feridas'])


def _desdiz(S):
    L = _L()
    if S.get('nuc_maior_r') != S['r'] or not S.get('nuc_maior'): return
    for f in L.de_pe(S):
        n = armado(S, f, 'garça-velha')
        if not n or any(_tem_ess(L.arma_de(S, o), 'sorte') for o in L.inimigos(S, f)): continue
        meus = [o for o in S['L'] if o['lado'] == f['lado'] and o['nome'] in S['nuc_maior'] and o['estado'] in ('pe', 'caido', 'morto') and not o.get('nuc_po')]
        if isinstance(n['armado'], str) and n['armado'] != 'sim': meus = [o for o in meus if o['nome'] == n['armado']]
        meus = [o for o in meus if S['nuc_maior'][o['nome']]['d'] >= o['pvmax'] * (.12 if n['armado'] else .2) or S['nuc_maior'][o['nome']]['caiu']]
        if not meus: continue
        o = max(meus, key=lambda o: (S['nuc_maior'][o['nome']]['caiu'], S['nuc_maior'][o['nome']]['d'])); m = S['nuc_maior'].pop(o['nome'])
        if not gasta(S, f, n): continue
        q = int(min(m['d'] * U['desdiz'][min(5, n['cat'])] * min(1, _forca(n)), o['pvmax'] - max(o['pv'], 0)))
        if m['caiu']: o['estado'] = 'pe'; o['morte'] = [0, 0]; o['pv'] = max(0, o['pv']); o['chao'] = False
        o['pv'] = max(1, min(o['pvmax'], o['pv'] + q)); S['dano_r'] -= q / o['pvmax']
        if m['fer'] and len(o['feridas']) >= m['fer']:
            p, g = o['feridas'].pop(m['fer'] - 1); o['sangra'] = None if len(o['feridas']) <= o['feridas_antes'] else o['sangra']; o['nuc_fer'] = o['nuc_fer_d'] = len(o['feridas'])
            if p == 'pernas' and not any(x == ['pernas', True] for x in o['feridas']): o['preso'] = False; o['chao'] = False
            if p == 'braços': o['sem_arma'] = False
            if p == 'cabeça': o['atordoado'] = 0
        a = L.por_nome(S, m['de'])
        if a and a.get('nuc_usou'):
            for x in a.get('nuc') or ():
                if (x['iid'] or x['k']) == a['nuc_usou'][-1] and a.get('nuc_usou_r') == S['r']: x['usos'] += 1
        L.diz(S, f"  {f['nome']} DESDIZ: o golpe de {m['d']} em {o['nome']} não houve ({o['pv']}/{o['pvmax']})"); L._para(S, o, f"o golpe em {o['nome']} não houve")


@G.em('luta.fecha_rodada')
def _fecha(S):
    if not S.get('nuc'): return
    L = _L(); r = S['r']; _desdiz(S)
    for f in L.de_pe(S):
        if f.get('nuc_acende', -1) >= r:
            if _molhado(S): f['nuc_acende'] = -1; L.diz(S, f"  a água apaga {f['nome']}")
            else:
                for o in L.de_pe(S):
                    if o is not f and L.dist(f, o) <= 1 and not ligado(S, o, 'dragão-da-serra') and not L._no_ar(S, o): _apanha(S, f, o, _medio(S, f, o) * _forte(f, 'acende_colado', 'elemental-do-fogo'), f"o calor de {f['nome']}", True)
        v = f.get('veneno'); n = ligado(S, f, 'serpe') if v else None
        if n and not _sem_vida(f): f['veneno'] = None; _mostra(n); L.diz(S, f"  o veneno acaba em {f['nome']}")
        n = ligado(S, f, 'dragão-da-serra') if f['filetes'] or f.get('queimando') else None
        if n:
            q = [x for x in f['filetes'] if x[2] != 'fogo']
            if len(q) < len(f['filetes']) or f.get('queimando'): f['filetes'] = q; f['sangra'] = None if f.pop('queimando', None) else f['sangra']; _mostra(n); L.diz(S, f"  o fogo não pega em {f['nome']}")
        if S.get('masmorra') and cobra(f, 'grifo'): f['fol'] = max(0, f['fol'] - U['grifo_folego'])
    for f in S['L']:
        if f.get('nuc_cresce') is not None and f['nuc_cresce'] <= r: _descresce(S, f)
        if f.get('nuc_fera') and f['nuc_fera']['ate'] <= r: _mansa(S, f, f"a fera larga {f['nome']}")
        p = f.get('nuc_papo')
        if p and p['ate'] <= r: f.pop('nuc_papo'); f.update(nuc_cheio=p['q']) if p['q'] else None; L.diz(S, f"  a peça de {f['nome']} fecha a boca" + (f": {p['q']} no papo, e o próximo golpe sai com isso" if p['q'] else ', vazia'))
        if f.get('nuc_guarda') and S.get('nuc_muda', -1) <= r: f['guarda'] = f['guarda'] or f.pop('nuc_guarda'); f.pop('nuc_guarda', None)
    if S.get('nuc_escuro') is not None and S['nuc_escuro'] <= r:
        S.pop('nuc_escuro'); 'escuro' in S['tempo'] and S['tempo'].remove('escuro'); L.diz(S, '  a luz volta ao campo')
    if S.get('nuc_area'): S['nuc_area'] = [a for a in S['nuc_area'] if a['ate'] > r]


# ---------- a ordem e a tela
def _raso(x): import magia; return magia._sem_acento(x).replace('-', ' ').strip()
def _sem_artigo(x): return x[2:] if x[:2] in ('o ', 'a ') else x      # dos dois lados da comparação: A Fera, a fera e fera são o mesmo nome


ALCANCE = {'múmia': 'faixa', 'grifo': 'mergulho', 'bolor': 'canteiro'}
def alvo_de(S, f, n):
    """o alvo que a ordem escrita na tela leva, no ativo que pede um: o que o próprio núcleo escolheria; senão, o mais perto que ele alcança. (o nome, None) ou (None, por que não há)"""
    L = _L(); a = QUANDO[n['esp']](S, f, n)
    if isinstance(a, str): return a, None
    if n['esp'] == 'basilisco': q = _bateu_nele(S, f); pq = 'só vira pedra quem o atacou agora'
    else: c = U[ALCANCE[n['esp']]]; q = [e for e in L.inimigos(S, f) if L.dist(f, e) <= c]; pq = f'ninguém a {c} casas'
    return (min(q, key=lambda e: (L.dist(f, e), e['nome']))['nome'], None) if q else (None, pq)


@G.em('luta.ordem', ordem=90)      # por último: `chamar` também é dos efeitos, das combinações e das marcas da área 2, e a recusa é de quem fala por fim
def _ordem(S, f, txt):
    t = _raso(txt); L = _L()
    if t == 'calma':
        if not f.get('nuc_fera'): return None
        at = f['atributos'].get('Vontade', 50); q = L.D.d(20) + L.D.d(20) + T.bonus(at) + L.d4_de(f, 'Vontade')
        if q >= TN.CD_CALMA: _mansa(S, f, f"{f['nome']} volta a si (Vontade {q:g} contra {TN.CD_CALMA})".replace('.', ',')); return ''
        f['controla'] = False; f['nuc_fera']['controla'] = True; sys_ = f"{f['nome']} não volta (Vontade {q:g} contra {TN.CD_CALMA})".replace('.', ','); S['ordens'].pop(f['nome'], None); return sys_
    if t.split()[:1] != ['chamar']: return None
    if not prepara(S) or not f.get('nuc'): sys.exit(f"{f['nome']} não leva núcleo que responda")
    if f.get('nuc_fera'): sys.exit(f"{f['nome']} está com a fera solta: só `calma`")
    corpo, _, alvo = txt.strip()[len('chamar'):].strip().partition(' em '); c = _sem_artigo(_raso(corpo)); alvo = alvo.strip()
    vis = [n for n in f['nuc'] if 'ativo' in n['sabe'] or n['visto']]
    n = next((n for n in f['nuc'] if n in vis and _sem_artigo(_raso(nome_ativo(n['esp']))) == c), None)
    if n is None and c in ('nucleo', ''): q = [x for x in f['nuc'] if x not in vis] or f['nuc']; n = q[0] if len(q) == 1 or c else None
    if n is None:
        q = ['`chamar ' + (nome_ativo(x['esp']) if x in vis else 'núcleo') + '`' for x in f['nuc']]
        q += [t for o in G.junta('luta.opcoes', S, f) if str(o.get('ordem', '')).startswith('chamar ') and o.get('pode', True) and not str(o.get('k', '')).startswith('nucleo:') and (t := f"`{o['ordem']}`") not in q]      # o que as peças dele também atendem
        sys.exit(f"chamar o quê? {' · '.join(q)}")
    q = nega(S, f, n)
    if q: sys.exit(f"{nome_ativo(n['esp']) if n in vis else 'o núcleo'}: {q}")
    e = None
    if alvo:
        e = L._quem_e(S['L'], alvo) or sys.exit(f"não há \"{alvo}\" nesta luta")
    if n['esp'] in ARMADOS:
        n['armado'] = e['nome'] if e else 'sim'; return f"o núcleo de {f['nome']} fica armado" + (f": {nome_ativo(n['esp'])}" if n in vis else '')
    if n['esp'] in PEDE_ALVO and not e:
        a = QUANDO[n['esp']](S, f, n) or min((x for x in L.inimigos(S, f)), key=lambda x: L.dist(f, x))['nome']; e = L.por_nome(S, a) if isinstance(a, str) else None
    S['ordens'][f['nome']] = dict(acao='var', ac=['nucleo', n['esp'], e['nome'] if e else None], diz=f"chamar {nome_ativo(n['esp']) if n in vis else 'núcleo'}" + (f" em {e['nome']}" if e else '')); return ''


@G.em('luta.opcoes')
def _opcoes(S, f):
    if 'nuc_ok' not in S: S, f = G.de_lado(S, f)            # a tela da abertura vem antes do luta.abre: só olha
    if not prepara(S) or not f.get('nuc'): return []
    if f.get('nuc_fera'): return [dict(k='nucleo:calma', nome='voltar a si', ordem='calma', faz=f"Vontade contra {TN.CD_CALMA}: a fera larga", preco='nada', pode=True, porque='')]
    out = []
    for n in f['nuc']:
        v = 'ativo' in n['sabe'] or n['visto']; q = nega(S, f, n); nm = nome_ativo(n['esp']) if v else 'núcleo'; al = None
        if v and not q and n['esp'] in PEDE_ALVO: al, q = alvo_de(S, f, n)      # a ordem sai com o nome de alguém: a tela confere cada ordem antes de a dar por possível
        out.append(dict(k='nucleo:' + n['esp'], nome=nm if v else 'o núcleo', ordem='chamar ' + nm + (f' em {al}' if al else ''), faz=TN.NUCLEOS[n['esp']]['ativo'].partition(':')[2].strip() if v else '?',
                        preco=('sem ação' if n['esp'] in ARMADOS else 'o turno todo' if n['esp'] in TURNO_TODO else '1 ação') + f"; {n['usos']} por luta", pode=not q and not n['armado'], porque=q or ('já está armado' if n['armado'] else '')))
    return out


@G.em('luta.ato')
def _ato(S, f, ac):
    if ac[0] != 'nucleo': return None
    n = next((n for n in f.get('nuc') or () if n['esp'] == ac[1]), None)
    if n and n['visto']: return (f"chama de novo {nome_ativo(ac[1])}" + (' em {a}' if len(ac) > 2 and ac[2] else ''), f"chamam de novo {nome_ativo(ac[1])}")
    return ('põe a mão na peça, e ela responde', 'põem a mão na peça, e ela responde')


@G.em('luta.linha')
def _linha(S, f):
    if not S.get('nuc'): return []
    st = f.get('nuc_st') or {}; r = S['r']; out = [x for k, x in (('pedra', 'é pedra'), ('preso', 'preso'), ('calado', 'sem voz'), ('lento', 'lento')) if k in st]
    if f.get('nuc_cresce', -1) >= r: out.append(f"cresceu (até a rodada {f['nuc_cresce']})")
    if f.get('nuc_fera'): out.append(f"a fera solta (até a rodada {f['nuc_fera']['ate']})")
    if f.get('nuc_acende', -1) >= r: out.append(f"aceso (até a rodada {f['nuc_acende']})")
    if f.get('nuc_papo'): out.append(f"o papo aberto ({f['nuc_papo']['q']} engolido{'s' if f['nuc_papo']['q'] != 1 else ''})")
    if f.get('nuc_cheio'): out.append('o próximo golpe leva o que ela engoliu')
    if f.get('nuc_fim', -1) >= r: out.append('de pé pela jura')
    if f.get('nuc_passa'): out.append('o próximo aço comum passa por ele')
    if f['lado'] == 'A': out += [f"{nome_ativo(n['esp']) if 'ativo' in n['sabe'] or n['visto'] else 'o núcleo'} armado" for n in f.get('nuc') or () if n['armado']]
    return out


@G.em('luta.lugar')
def _lugar(S):
    if not S.get('nuc'): return []
    d = {'névoa': 'névoa verde', 'lama': 'lama revolvida', 'canteiro': 'mofo em flor'}
    out = [f"{d[a['k']]} na{'s' if len(a['casas']) > 1 else ''} casa{'s' if len(a['casas']) > 1 else ''} {', '.join(map(str, sorted(a['casas'])))} (até a rodada {a['ate']})" for a in S.get('nuc_area') or ()]
    return out + (['nenhum som sai de ninguém'] if _muda(S) else [])


@G.em('luta.esconde')
def _esconde(S, o):
    if o.get('nuc'): o['nuc'] = [n for n in o['nuc'] if n['visto']]
    o.pop('nuc_contra', None)
