#!/usr/bin/env python3
"""nucleos_mundo.py — A ETAPA DA VARIEDADE, ÁREA 3: OS NÚCLEOS NO MUNDO (a virada, a fome e o que ela toma, o bruto na mochila, os cinco destinos, os comandos).      (variedade)
É a segunda metade do nucleos.py, que o importa e pelo qual se chama (python3 nucleos.py ...). Os números: tabelas_nucleos.py. O segredo: tabelas_segredo.FERAS.
"""
import sys
import ganchos as G, tabelas as T, tabelas_nucleos as TN

NC = TN.NUCLEOS


def _N(): import nucleos; return nucleos
def _st(): import estado; return estado
def _dia(E): return E['relogio']['dia']
def _I(E): return E['itens']['itens']
def _o(E): return E['mundo'].get('oculto') or {}
def _nm(E, q): return (E['gente'].get(q) or {}).get('nome') or 'alguém'
def _poe(k, v): return ['mundo', 'oculto', k, 'poe', v]
def _aplica(E, ef, t, onde=None, quem=(), tipo='variedade'): return _st().aplica(E, __import__('feras').tipo_do_ato(E, tipo, quem, t), ef, onde=onde, quem=[q for q in quem if q], texto=t) if ef else None
def _nota(E, lid, t, peso=2, tags=('núcleo',), quem=None): import noticias; return noticias.nova(E, lid, t, peso, tags, quem=quem) if lid else []
def _lembra(E, q, de, t, peso): import gente; return gente.lembra(E, q, de, t, peso) if q in E['gente'] and de in E['gente'] else []
def _jog(E, q): return bool((E['gente'].get(q) or {}).get('jogador'))
def _vila(E, lid): l = E['lugares'].get(lid) or {}; return bool(l.get('pop')) and l.get('tipo') not in ('ermo', 'sala', 'masmorra', 'estrada')
def _dali(E, lid, fora=()): return sorted(k for k, p in E['gente'].items() if p.get('lugar') == lid and p['estado'] == 'vivo' and k not in fora and not p.get('jogador'))
def _um(E, ch, L): return _st().sorte(E, ch).choice(L) if L else None


# ---------- a virada
def virada(E):
    if not G.vale(E): return
    N = _N(); hoje = _dia(E); ef = N._batiza(E, []); q = []
    for it in list(_I(E).values()):
        if it.get('tipo') == 'nucleo':
            if it['cat'] >= TN.CAT_MIN: _bruto(E, it, ef)
        elif it.get('nucleo_de') and N.com_vontade(E, it): _fome(E, it, ef)
    _aplica(E, _limpa(E, ef), '(segredo do Mestre) o que os núcleos querem'); _fins(E)
    for lid, l in E['lugares'].items():
        r = l.get('regra')
        if isinstance(r, dict) and str(r.get('k')).startswith('nucleo/'): _lugar_dia(E, lid, l, r)
    _entra_rival(E); _fome_do_mundo(E)


def _limpa(E, ef):
    """os recados do dia num só, e nada de fome ou sono em quem o motor não conta o corpo"""
    rec = [x[4][1] for x in ef if x[:3] == ['mundo', 'oculto', 'nucleos/recado']]; seq = ef[:0]
    for x in ef:
        if x[:3] == ['mundo', 'oculto', 'nucleos/recado'] or x[0] == 'pessoa' and x[2] in ('fome', 'sono', 'cansaco') and not isinstance(((E['gente'].get(x[1]) or {}).get('corpo') or {}).get(x[2]), (int, float)): continue
        seq.append(x)
    if rec: rec.sort(key=lambda t: ('se serviu' not in t, 'à beira' not in t, 'com fome' not in t)); seq.append(_poe('nucleos/recado', [_dia(E), ' · '.join(rec[:4]) + (f' · e mais {len(rec) - 4}' if len(rec) > 4 else '')]))
    return seq


def _fome(E, it, ef):
    """uma peça num dia: o que se atende sozinho no prazo, o grau que sobe, o cobra do dia, e o que ela toma"""
    N = _N(); hoje = _dia(E); i = it['id']; dono = it.get('dono'); r = N._peca(E, i); v = N.vontade(E, i); v0 = dict(v); novo = 'vontade' not in r; e = N.especie_de(it['nucleo_de']); q = N.quer_de(it['nucleo_de'])
    p = E['gente'].get(dono); vivo = bool(p) and p['estado'] == 'vivo'
    if v.get('espera'): _na_porta(E, it, v, ef); return
    if not vivo:                                            # sem dono não anda: dorme
        if novo or v['dia'] != hoje and hoje - v['dia'] > 6: v['dia'] = hoje; ef.append(N._vef(i, v))
        return
    if v.get('dono') and v['dono'] != dono and not novo: v.update(dono=dono, grau=3 if v['grau'] < 4 else 4, agrado=0, acordo=0, dia=hoje, avisa=hoje); ef += _avisa_ef(E, it, v)
    elif not v.get('dono'): v['dono'] = dono
    g = v['grau']; d = hoje - v['dia']
    # o que ela pede e o dia já deu
    if q == 'sossego':
        if v.get('lug') != p['lugar'] or _st().fora(E, dono) or _st().viajante(E, dono): v.update(lug=p['lugar'], desde=hoje) if v.get('lug') != p['lugar'] or v.get('desde') != hoje and (_st().fora(E, dono) or _st().viajante(E, dono)) else None
        elif hoje - v.get('desde', hoje) >= 3 and (g or d >= 3): ef += N.atende_v(E, i, v); v['desde'] = hoje
    elif q == 'boca fechada' and _jog(E, dono) and v.get('falou', v['dia']) < hoje - 1 and (g or d >= 3): ef += N.atende_v(E, i, v)
    elif q == 'palavra' and _jog(E, dono):
        L = [x for x in ((p.get('marca') or {}).get('encomendas') or {}).get('L') or [] if isinstance(x, dict)]; ok = sum(1 for x in L if x.get('fase') == 'entregue'); mau = sum(1 for x in L if x.get('falhou'))
        if 'ok' in v and ok > v['ok']: ef += N.atende_v(E, i, v)
        if it['tipo'] == 'ferramenta' and e == 'cavaleiro-da-cova': ef += _jurada(E, dono, v['grau'], ef)
        if 'mau' in v and mau > v['mau'] and v['grau'] < 3: v['grau'] = min(3, v['grau'] + 2); v['avisa'] = hoje; ef += _avisa_ef(E, it, v)
        if v.get('ok') != ok or v.get('mau') != mau: v.update(ok=ok, mau=mau)
    P = N.prazo(E, i, v); g = v['grau']; d = hoje - v['dia']
    if P is not None and d >= P and g < 4:
        if _sozinho(E, it, q, P, ef) or not _jog(E, dono) and g < 3 and not v.get('nao') and _npc_sabe(E, i): ef += N.atende_v(E, i, v)
        elif g < 3: v.update(grau=g + 1, dia=hoje); ef += _avisa_ef(E, it, v) if _jog(E, dono) else []
        if v['grau'] == 3 and g == 2: v['avisa'] = hoje
    if e == 'lobisomem' and hoje % 28 == 0 and v['grau'] < 3 and v.get('lua') != hoje: v.update(grau=v['grau'] + 1, lua=hoje, avisa=hoje)
    if v.get('cedo') and v['grau'] < 2: v.pop('cedo'); ef += _prazos(E, dono, 1, ef)
    if v['grau'] == 3 and v.get('avisa', hoje) < hoje: _toma(E, it, v, ef)      # sempre com véspera
    elif v['grau'] in (2, 3): _cobra(E, it, e, v, ef)
    if e == 'hidra' and v['grau'] < 2 and it['dur'][0] <= 0 and q: ef.append(['item', i, 'dur', 'soma', it['dur'][1]]); (v['grau'] and ef.extend(N.atende_v(E, i, v)))
    if e == 'cavaleiro-da-cova' and v['grau'] < 2 and r.get('jurada') in E['gente'] and _jog(E, dono):
        j = E['gente'][r['jurada']]; n = len(j['feridas']) + (99 if j['estado'] != 'vivo' else 0)
        if n > v.get('jf', n): ef.append(N._recado(E, f"{it['nome']} endurece na sua mão: {j['nome']} {'morreu' if n > 98 else 'foi ferido, onde quer que esteja'}"))
        v['jf'] = n
    if N.cat_de(E, i) >= 6 and v['grau'] < 2 and hoje % 7 == 0 and _vila(E, p['lugar']) and not no_lugar(E, p['lugar']):      # a Mítica: o que ela daria a um lugar vale onde o dono dorme, com o preço dele junto
        V = TN.LUGAR.get(e) or {}; ef += _verbos(E, p['lugar'], e, V.get('semana') or (), 'semana') + (_verbos(E, p['lugar'], e, V.get('estacao') or (), 'estacao') if hoje % 91 == 0 else [])
    if v != v0 or novo: ef.append(N._vef(i, v))


def _enc(E, pid, ja):
    """as encomendas dele, com o que este mesmo evento já mexeu nelas"""
    import copy
    return copy.deepcopy(next((x[4] for x in reversed(list(ja)) if x[:3] == ['pessoa', pid, 'marca.encomendas']), None) or (E['gente'][pid].get('marca') or {}).get('encomendas'))


def _jurada(E, pid, g, ja=()):
    """o cavaleiro na ferramenta: a encomenda que se abre com ela quieta fica jurada (metade a mais de prazo), e a jurada que falhou pesa em dobro na lembrança de quem pediu"""
    import tabelas_encomendas as X
    m = _enc(E, pid, ja) or {}; ef = []; mexeu = False
    for x in m.get('L') or []:
        if not isinstance(x, dict): continue
        if x.get('fase') == 'aberta' and x.get('ate') and not x.get('jurada') and g < 2: x['ate'] += max(1, (x['ate'] - _dia(E)) // 2); x['jurada'] = True; mexeu = True; ef.append(_N()._recado(E, f"a encomenda de {_nm(E, x.get('de'))} está jurada: até o Dia {x['ate']}, e falhar pesa em dobro"))
        elif x.get('jurada') and x.get('falhou') and not x.get('pesou'): x['pesou'] = True; mexeu = True; ef += _lembra(E, x.get('de'), pid, 'jurou a encomenda, e não entregou', X.FALHA)
    return ef + ([['pessoa', pid, 'marca.encomendas', 'poe', m]] if mexeu else [])


def _npc_sabe(E, i): return _st().sorte_fixa(E, f'nucleos|sabe|{i}').random() < .5


def _sozinho(E, it, q, P, ef):
    """o que se paga no prazo sem ato nenhum: a prata que está com ele, a comida da carga"""
    p = E['gente'][it['dono']]; n = TN.N[max(3, min(7, _N().cat_de(E, it['id'])))]
    if q == 'prata': return p['moedas'] >= 100 * 3 ** (n - 1)
    if q == 'comida':
        if (p.get('carga') or {}).get('comida', 0) >= P: ef.append(['pessoa', it['dono'], 'carga.comida', 'soma', -P]); return True
    return False


def _avisa_ef(E, it, v):
    if not _jog(E, it.get('dono')): return []
    N = _N(); k = it['nucleo_de']; g = v['grau']; ef = N.aprende_ef(E, it['dono'], k, '') if not N.sabe(E['gente'][it['dono']], k, 'quer') else []      # ela mesma o diz: a página se escreve junto, e a mesa nunca conta o que o caderno não tem
    return ef + [N._recado(E, f"{it['nome']} está {TN.GRAUS[g]}: quer {N.quer_diz(k)}" + (' (esta noite, se nada mudar)' if g == 3 else ''))]


def _cobra(E, it, e, v, ef):
    """o que ela cobra por dia, com fome (a luta, a fala, a estrada e a cama cobram no lugar delas)"""
    pid = it['dono']; p = E['gente'][pid]; i = it['id']; j = _jog(E, pid)
    if e == 'serpe' and (p.get('carga') or {}).get('comida', 0) >= 1: ef.append(['pessoa', pid, 'carga.comida', 'soma', -1])
    elif e == 'hidra' and p['feridas']:                     # a ferida sara pela metade: do repouso de ontem para hoje, metade se perde
        t = sum(f['repouso'] for f in p['feridas']); a = v.get('rep', t); n = len(p['feridas']); x = min((t - a) / 2 / n, min(f['repouso'] for f in p['feridas'])) if t > a else 0
        if x > 0: ef.append(['ferida', pid, 'repousa', -x]); t -= x * n
        v['rep'] = t
    elif e == 'vampiro': ef.append(['pessoa', pid, 'fome', 'soma', 1]) if (p.get('corpo') or {}).get('fome', 99) < 12 else None
    elif e == 'espectro':
        f = p.get('fama', 0); a = v.get('fama', f)
        if f > a: ef.append(['pessoa', pid, 'fama', 'soma', a - f]); f = a
        v['fama'] = f
    elif e == 'elemental-do-fogo' and j:
        for x in _I(E).values():
            if x.get('dono') == pid and x.get('uso') and x['id'] != i and x['dur'][0] > 1 and (x.get('familia') in ('couro', 'pano', 'gibão') or x.get('material') in ('couro', 'madeira', 'pano') or x['tipo'] == 'arma' and x.get('familia') in ('arco', 'cajado', 'lança', 'clava')): ef.append(['item', x['id'], 'dur', 'soma', -1])
    elif e == 'garça-velha' and j and not v.get('cedo'): v['cedo'] = 1; ef += _prazos(E, pid, -1, ef)


def _prazos(E, pid, n, ja=()):
    """a garça com fome: cada encomenda aberta vence um dia antes; atendida, o dia volta"""
    m = _enc(E, pid, ja); L = [x for x in (m or {}).get('L') or [] if isinstance(x, dict) and x.get('fase') == 'aberta' and x.get('ate')] if isinstance(m, dict) else []
    for x in L: x['ate'] += n
    return [['pessoa', pid, 'marca.encomendas', 'poe', m]] if L else []


def _vitima(E, it, longe=False):
    """quem dorme perto: um companheiro que está com ele, senão alguém do lugar"""
    import gente
    pid = it['dono']; L = [q for q in gente.companheiros(E, pid) if E['gente'][q]['lugar'] == E['gente'][pid]['lugar']] if _jog(E, pid) else []
    return _um(E, f"nucleos|vitima|{it['id']}|{_dia(E)}", L if L and not longe else _dali(E, E['gente'][pid]['lugar'], (pid,)))


def _toma(E, it, v, ef):
    """a noite em que a peça se serve. Uma por grau 3: depois volta a ter fome; a segunda sem ter sido atendida a faz calar"""
    N = _N(); hoje = _dia(E); i = it['id']; pid = it['dono']; p = E['gente'][pid]; lid = p['lugar']; l = E['lugares'].get(lid) or {}; e = N.especie_de(it['nucleo_de']); nm = it['nome']; j = _jog(E, pid); rs = _st().sorte(E, f'nucleos|toma|{i}|{hoje}'); vila = _vila(E, lid); fora = _st().fora(E, pid)
    v['toma'] = v.get('toma', 0) + 1; v['grau'] = 4 if v['toma'] >= 2 else 2; v['dia'] = hoje; v.pop('avisa', None); v['seg'] = 0
    x = _vitima(E, it); ln = ''; mais = []; culpa = -3
    if e == 'serpe':
        x = x if x and j else x or pid; q = E['gente'][x]; mais = [['pessoa', x, 'pv', 'soma', -min(max(0, q['pv'] - 1), max(1, _st().pv_max(q) // 6))], ['pessoa', x, 'cansaco', 'soma', 2]]; ln = f"{q['nome'] if x != pid else 'você'} acorda envenenado: dois furos no pulso"
    elif e == 'hidra': mais = [['item', i, 'dur', 'soma', 1 - it['dur'][0]]] if it['dur'][0] > 1 else []; ln = 'a peça amanhece rachada de ponta a ponta'; x = None
    elif e == 'dragão-da-serra':
        import mercado
        L = sorted(mercado.prateleira(E, lid)) if vila and not fora else []; k = rs.choice(L) if L else None
        if k: mais = [['item', k, 'dono', 'poe', pid], ['item', k, 'onde', 'poe', None], ['item', k, 'historia', 'junta', f"Dia {hoje}: sumiu da loja {_st().de(E, lid)} numa noite"]]; x = next((q for q in _dali(E, lid, (pid,)) if E['gente'][q]['papel'] in ('mercador', 'taverneiro', 'ferreiro')), x); ln = f"{_I(E)[k]['nome']}, da loja, amanhece na {'sua mochila' if j else 'mochila de ' + p['nome']}"
        else: x = None; ln = 'a prata da sua bolsa amanhece toda empilhada, moeda sobre moeda'
    elif e == 'verme-do-brejo': mais = [_poe(f'peca/{i}.parado', hoje)]; ln = 'os pés pesam como na lama: hoje não se parte'; x = None
    elif e == 'dragão-das-grutas': mais = [_poe(f'peca/{i}.presa', hoje)]; ln = 'as forjas do lugar amanhecem apagadas: hoje nada anda na bancada'; x = next((q for q in _dali(E, lid, (pid,)) if E['gente'][q]['papel'] == 'ferreiro'), None); culpa = -1
    elif e == 'necromante':
        M = [q for q in E['gente'].values() if q.get('estado') == 'morto' and q.get('lugar') == lid]; m = M[-1]['nome'] if M else None
        ln = f"{m} anda uma noite, morto, até a porta de casa" if m else 'um morto antigo, sem nome, anda uma noite entre as casas'; culpa = -4
    elif e == 'vampiro' and x: q = E['gente'][x]; mais = [['pessoa', x, 'pv', 'soma', -min(max(0, q['pv'] - 1), _st().pv_max(q) // 4)]]; ln = f"{q['nome']} acorda fraco, com frio, e sabe que algo houve"
    elif e == 'basilisco' and x: mais = [['ferida', x, 'abre', 'braços', False]]; ln = f"{_nm(E, x)} olhou: acorda com a mão dura"
    elif e == 'gigante': n = int(min(10, (l.get('estoque') or {}).get('comida', 0))); mais = [['estoque', lid, 'comida', 'soma', -n]] if n else []; ln = 'some comida de dez pessoas, e as migalhas dão na ' + ('sua cama' if j else 'cama de ' + p['nome'])
    elif e == 'cavaleiro-da-cova':
        por = _quem_espera(E, pid) or lid; onde = E['gente'][por]['lugar'] if por in E['gente'] else por; v.update(espera=por, grau=2)
        mais = [['item', i, 'uso', 'poe', None]] * bool(it.get('uso')) + [['item', i, 'dono', 'poe', None], ['item', i, 'onde', 'poe', onde], ['item', i, 'solto', 'poe', True]]; x = por if por in E['gente'] else None; culpa = -1; ln = f"de manhã a peça não está: foi esperar na porta de {_nm(E, por) if por in E['gente'] else _st().em(E, lid)}"
    elif e == 'múmia': mais = [_poe(f'peca/{i}.fechada', hoje + 3)]; ln = 'a mochila não abre: nada guardado se vende por três dias'; x = None
    elif e == 'espectro':
        L = [(len([m for m in q.get('memoria') or [] if m.get('de') == pid]), k) for k, q in E['gente'].items() if k != pid and any(m.get('de') == pid for m in q.get('memoria') or [])]; x = min(L)[1] if L else None
        if x: mais = [['pessoa', x, 'memoria', 'poe', [m for m in E['gente'][x]['memoria'] if m.get('de') != pid]]]; ln = f"{_nm(E, x)} não sabe mais quem {'você' if j else p['nome']} é, no bem e na raiva"; culpa = 0
        else: ln = 'ninguém que o conheça mal havia para esquecer'
    elif e == 'lobisomem':
        n = int(min(20, (l.get('estoque') or {}).get('comida', 0))) if vila else 0; mais = [['pessoa', pid, 'cansaco', 'soma', 2]] + ([['estoque', lid, 'comida', 'soma', -n]] if n else []); er = next((k for k in l.get('vizinhos') or [] if (E['lugares'].get(k) or {}).get('tipo') == 'ermo'), None)
        ln = f"{'você acorda' if j else p['nome'] + ' acorda'} {_st().em(E, er) if er else 'no mato'}, com sangue na mão, e a vila tem um rebanho a menos"; culpa = -4
    elif e == 'elemental-do-fogo': bs = [(b, int(n * .1)) for b, n in (l.get('estoque') or {}).items() if str(b).startswith(('madeira', 'lenha')) and n * .1 >= 1]; mais = [['estoque', lid, b, 'soma', -n] for b, n in bs]; ln = 'pega fogo na madeira do lugar: um décimo do estoque'; culpa = -4
    elif e == 'grifo': ln = 'cala debaixo da terra, e só acorda com o céu'; x = None
    elif e == 'harpia':
        C = sorted((p.get('marca') or {}).get('caderno') or {}); k = rs.choice(C) if C else None; x = None; ln = 'conta sozinha, alto, na praça: ' + (f"\"{str(p['marca']['caderno'][k].get('t'))[:90]}\"" if k else f"onde {'você' if j else p['nome']} dormiu, e com que medo")
    elif e == 'golem-de-barro':
        onde = r_posto(E, i) or lid; v.update(espera='posto', grau=2); mais = [['item', i, 'uso', 'poe', None]] * bool(it.get('uso')) + [['item', i, 'dono', 'poe', None], ['item', i, 'onde', 'poe', onde], ['item', i, 'solto', 'poe', True]]; x = None; ln = f"voltou ao último posto que lhe deram, {_st().em(E, onde)}, e fica lá"
    elif e == 'boi-de-cerro': c = min(p['moedas'], 10 * 3 ** (TN.N[max(3, min(7, N.cat_de(E, i)))] - 1)); mais = [['pessoa', pid, 'moedas', 'soma', -c], ['estoque', lid, 'prata', 'soma', c]] if c and vila else []; ln = 'há um buraco na parede de onde ' + ('você dorme' if j else p['nome'] + ' dorme') + (f': o dono cobra {c} de prata' if c and vila else '')
    elif e == 'garça-velha':
        o = max((o for o in (E['itens'].get('obras') or {}).values() if o.get('quem') == pid and o.get('blocos', 0) > 0), key=lambda o: o['blocos'], default=None); x = None
        mais = [['obra', o['id'], 'blocos', 'soma', -min(3, o['blocos'])]] if o else [['pessoa', pid, 'sono', 'soma', 2]]; ln = 'o que se fez na bancada voltou atrás: três blocos da obra aberta não aconteceram' if o else 'a noite dormida não aconteceu: o sono é o de ontem'
    elif e == 'serpe-do-lodo':
        L = [k for k, z in _I(E).items() if z.get('encantos') and k != i and (z.get('onde') == lid or (E['gente'].get(z.get('dono')) or {}).get('lugar') == lid)]; k = max(L, key=lambda k: (_I(E)[k]['cat'], k), default=None)
        if k: mais = [_poe(f'peca/{k}.apagada', hoje + 30)]; x = _I(E)[k].get('dono') if _I(E)[k].get('dono') != pid else None; ln = f"come: {_I(E)[k]['nome']} apaga por trinta dias"
        else: ln = 'fareja o lugar a noite inteira, e não acha encanto que comer'; x = None
    elif e == 'bolor':
        D = [k for k in _dali(E, lid, (pid,)) if (E['gente'][k].get('marca') or {}).get('u_doente')]; S_ = [k for k in _dali(E, lid, (pid,)) if not (E['gente'][k].get('marca') or {}).get('u_doente') and E['gente'][k]['papel'] != 'criança']
        if D and S_: a = rs.choice(D); b = rs.choice(S_); m = E['gente'][a]['marca']['u_doente']; mais = [['pessoa', a, 'marca.u_doente', 'poe', None], ['pessoa', b, 'marca.u_doente', 'poe', dict(m, desde=hoje) if isinstance(m, dict) else m]]; x = b; ln = f"{_nm(E, a)} acorda são, e {_nm(E, b)} acorda doente"
        else: ln = 'bate de porta em porta, e nenhum doente abre'; x = None
    elif e == 'fiandeira': mais = [_poe(f'peca/{i}.muda', hoje)] + ([['pessoa', x, 'cansaco', 'soma', 2]] if x else []); ln = ('você não tem voz hoje' if j else f"{p['nome']} não tem voz hoje") + (f"; {_nm(E, x)} amanhece enrolado, e vivo, no celeiro" if x else '')
    ln = ln or 'passa a noite a andar pelo quarto, e não acha quem tomar'
    if x and x != pid: mais += _lembra(E, x, pid, f"numa noite em que {'ele' if j else p['nome']} dormiu ali: {ln}", culpa) if culpa else []
    ef += mais + N.desperta_ef(E, ('' if j else 'mundo/') + f'toma/{i}/{hoje}', N._vale('toma'))
    if j: ef.append(N._recado(E, f"{nm} se serviu esta noite: {ln}" + ('. Calou-se: só três agrados a acordam' if v['grau'] == 4 else '')))
    if vila and (not j and x or e in ('harpia', 'elemental-do-fogo', 'lobisomem', 'necromante')): ef += _nota(E, lid, f"{_st().em(E, lid)[0].upper() + _st().em(E, lid)[1:]}, uma noite destas: {ln.replace('você acorda', 'alguém acorda').replace('você dormiu', 'um forasteiro dormiu')}", 2)
    if not j and v['toma'] >= 1: v['pede'] = hoje           # quem não sabe o que ela quer procura quem a arranque


def r_posto(E, i): x = _N()._peca(E, i).get('posto'); return x if x in E['lugares'] else None


def _quem_espera(E, pid):
    L = [x for x in ((E['gente'][pid].get('marca') or {}).get('encomendas') or {}).get('L') or [] if isinstance(x, dict) and (x.get('falhou') or x.get('fase') == 'aberta') and x.get('de') in E['gente']]
    return max(L, key=lambda x: (bool(x.get('falhou')), x.get('ate') or 0))['de'] if L else None


def _na_porta(E, it, v, ef):
    """a que saiu sozinha: quem a pega de volta (dono outra vez) a acha à espera"""
    if it.get('dono'):
        if it['dono'] == v.get('dono'): v.pop('espera'); v['dia'] = _dia(E); v['grau'] = 1; ef.append(_N()._vef(it['id'], v))
        else: v.pop('espera'); v.update(dono=it['dono'], grau=3, avisa=_dia(E), agrado=0, acordo=0, dia=_dia(E)); ef += [_N()._vef(it['id'], v)] + _avisa_ef(E, it, v)


def _fome_do_mundo(E):
    """quem não aguenta mais a peça que leva bate à porta de quem sabe arrancar: um pedido na caixa, na vez da área"""
    import fila, caixa, gente, oficio
    eu = _st().eu(E)
    if not eu or E['gente'][eu]['estado'] != 'vivo' or oficio.mao(E['gente'][eu]) < 4: return
    for it in list(_I(E).values()):
        v = (_N()._peca(E, it['id']).get('vontade') or {}) if it.get('nucleo_de') else {}
        if not v.get('pede') or v.get('pediu') or it.get('dono') in (None, eu) or not _N().com_vontade(E, it) or (E['gente'].get(it['dono']) or {}).get('estado') != 'vivo': continue
        q = it['dono']; mao = TN.ARRANCA.get(it.get('assenta') or 'no-fogo', (5, 3))[0]
        if oficio.mao(E['gente'][eu]) < mao or gente.opiniao(E, q, eu)[0] <= -20: continue
        if not fila.vez(E, 'nucleos'): e = fila.espera_ef(E, 'nucleos'); _aplica(E, e, 'a fila da caixa'); return
        c = _paga_arranca(E, it); i = it['id']
        caixa.nova(E, q, f"que lhe arranque o núcleo de {it['nome']} ({T.CATS[it['cat']]}): já não aguenta o que ela faz à noite", _dia(E) + 14, dict(a=f'vai ({c} de prata, pagos na bancada; `nucleos.py arranca {i}`, onde ele estiver)', b='ensina o que ela quer, se você sabe', c='não é com você'),
                   dict(a=[_poe(f'peca/{i}.chamou', eu)] + _lembra(E, q, eu, 'aceitou arrancar o que me comia', 2), b=(_lembra(E, q, eu, 'disse o que a peça queria, e ela sossegou', 3) + [_poe(f'peca/{i}.vontade', dict(_N().vontade(E, i), grau=0, dia=_dia(E), pede=None))]) if _N().sabe(E['gente'][eu], it['nucleo_de'], 'quer') else [], c=_lembra(E, q, eu, 'me deixou sozinho com a peça', -1)), 'c', mais=[_poe(f'peca/{i}.vontade', dict(_N().vontade(E, i), pediu=_dia(E)))] + fila.marca_ef(E, 'nucleos', i)); return


def _paga_arranca(E, it): import tabelas_oficio as O; return O.conserto_pago(it['cat'], max(1, it['dur'][1] // 2))


# ---------- o bruto na mochila e no chão
def _bruto(E, it, ef):
    N = _N(); hoje = _dia(E); i = it['id']; r = dict(N._reg(E, i))
    if not r or r.get('fim'): return
    oid = N.na_obra(E, i, fogo=True)
    if oid and E['itens']['obras'][oid]['quem'] == it.get('dono'):      # no ferro não envelhece: não cala, não corre a notícia, ninguém o leva. `forno`: o dia em que a conta parou
        if not r.get('forno') or r.get('cala'): cala = r.pop('cala', None); ef.append(_poe('nucleo/' + i, dict(r, forno=max(hoje - 1, r.get('dia', hoje - 1)), **({'dia': max(r.get('dia', hoje), hoje - TN.BRUTO['cala'] + 1)} if cala else {}))))      # o que calou já dentro da obra não estava na mochila: volta a servir
        return
    if r.get('forno'): r['dia'] = r.get('dia', hoje) + hoje - r.pop('forno'); ef.append(_poe('nucleo/' + i, dict(r)))      # a obra largada (ou perdida, com ele na mão): os dias voltam a correr de onde estavam
    dono = it.get('dono'); d = hoje - r.get('dia', hoje); p = E['gente'].get(dono)
    if not p:
        l = E['lugares'].get(it.get('onde')) or {}
        if l.get('tipo') == 'ermo' and it.get('solto') and d >= TN.COMIDO: _comido(E, it, l, r, ef)
        return
    if p['estado'] != 'vivo': return
    lid = p['lugar']; j = _jog(E, dono)
    if d >= TN.BRUTO['cala'] and not r.get('cala'): r['cala'] = True; ef.append(_poe('nucleo/' + i, r)); j and ef.append(N._recado(E, f"{it['nome']} calou na mochila: vale uma categoria a menos para obra")); return
    if not j or d < TN.BRUTO['noticia']: return
    if not r.get('noticia'):
        r['noticia'] = hoje; k = N.chave_do(E, i); ef += [_poe('nucleo/' + i, r)] + _nota(E, lid, f"Dizem que {p['nome']} anda com um núcleo {T.CATS[it['cat']]} na mochila", 2, quem=dono)
        c = next((c for c in interessados(E, i, dono) if c['tipo'] in ('rival', 'casa', 'criminoso')), None)
        if c: ef.append(_poe('nucleo/' + i, dict(r, ofertas=[c]))); ef.append(N._recado(E, f"{_nm(E, c['quem'])} mandou dizer: {c['prata']} de prata pelo {it['nome']} (`nucleos.py vende {i} 1`)"))
        return
    if d >= TN.BRUTO['roubo'] and not r.get('tentou'):
        r['tentou'] = hoje; ef.append(_poe('nucleo/' + i, r)); l = E['lugares'].get(lid) or {}
        if l.get('guarda', 0) >= TN.BRUTO['guarda'] or _st().fora(E, dono): return
        L = [k for k in _dali(E, lid, (dono,)) if E['gente'][k]['papel'] in ('ladino', 'bandido', 'aventureiro') and not (E['gente'][k].get('lacos') or {}).get(dono)]; x = _um(E, f'nucleos|ladrão|{i}', L); rs = _st().sorte(E, f'nucleos|roubo|{i}')
        a = sum(rs.randint(1, 20) for _ in 'ab') + T.bonus((E['gente'].get(x) or p)['atributos'].get('Agilidade', 40) if x else 50); b = sum(rs.randint(1, 20) for _ in 'ab') + T.bonus(p['atributos'].get('Percepção', p['atributos'].get('Sabedoria', 40)))
        if a > b and x: ef += [['item', i, 'dono', 'poe', x], ['item', i, 'historia', 'junta', f"Dia {hoje}: levado da mochila de {p['nome']} {_st().em(E, lid)}"], N._recado(E, f"levaram o {it['nome']} da sua mochila, {_st().em(E, lid)}: o fecho foi aberto, não cortado"), _poe('nucleo/' + i, dict(r, dono=x, fim=dict(como='forja' if E['gente'][x].get('rival') else 'crime', quem=x, de=dono, dia=hoje + rs.randint(*TN.VENDE['volta']), roubado=True)))]
        else: ef.append(N._recado(E, f"alguém mexeu na sua mochila esta noite, {_st().em(E, lid)}: {'você acordou, e só viu as costas' if a <= b else 'não levou nada'}. Queria o {it['nome']}"))


def _comido(E, it, l, r, ef):
    """largado num ermo: o maior predador o come, e passa a lutar com ele"""
    N = _N(); lid = it['onde']; hoje = _dia(E)
    if lid in (_o(E).get('nucleos/comeu') or {}): return
    L = [((_st().especie(k) or {}).get('cat', 0), k) for k, n in (l.get('bichos') or {}).items() if n >= 1 and (_st().especie(k) or {}).get('indole') not in ('presa', 'manso')]
    if not L: return
    k = max(L)[1]; ef += [['item', it['id'], 'some'], _poe('nucleos/comeu.' + lid, dict(esp=k, k=N.chave_do(E, it['id']), cat=min(it['cat'], N.cat_de(E, it['id']))))] + _nota(E, next((x for x in l.get('vizinhos') or [] if _vila(E, x)), lid), f"Há um bicho {_st().em(E, lid)} que não luta mais como os outros: {NC[N.especie_de(N.chave_do(E, it['id']))]['sinal']}", 2) if N.especie_de(N.chave_do(E, it['id'])) else []


# ---------- vender: os que querem, e o fim que volta
def interessados(E, i, pid):
    """até três de quem quer isto, com o dinheiro que têm: [dict(quem, tipo, prata, mais)]. O dado é fixo por núcleo e por semana: perguntar de novo não muda"""
    import mercado, itens
    it = _I(E)[i]; hoje = _dia(E); lid = E['gente'][pid]['lugar']; val = mercado.valor(itens.item('arma', _N().cat_de(E, i), familia='espada')) if _N().cat_de(E, i) else 1; rs = _st().sorte_fixa(E, f'nucleos|oferta|{i}|{hoje // TN.VENDE["procura"]}'); C = {}
    for k, q in E['gente'].items():
        if q['estado'] != 'vivo' or k == pid or q.get('jogador'): continue
        pl = q['papel']; sede = E['lugares'].get(q['lugar']) or {}
        t = 'rival' if q.get('rival') and q['nivel'] >= 30 else 'casa' if pl in ('senhor', 'nobre') else 'santuário' if pl == 'sacerdote' and sede.get('santuario') is not None else 'botica' if pl in ('alquimista', 'curandeiro') and sede.get('botica') else 'criminoso' if pl == 'ladino' else 'vila' if pl == 'ancião' and not isinstance(sede.get('regra'), dict) else None
        if t: C.setdefault(t, []).append(k)
    out = []; ts = sorted(C); rs.shuffle(ts)
    for t in ts:
        k = max(C[t], key=lambda k: (E['gente'][k]['lugar'] == lid, E['gente'][k]['moedas'], k)) if t in ('casa', 'rival') else sorted(C[t], key=lambda k: (E['gente'][k]['lugar'] != lid, k))[0]
        q = E['gente'][k]; bolso = q['moedas'] + (int((E['lugares'][q['lugar']].get('estoque') or {}).get('prata', 0) * .3) if t in ('casa', 'santuário', 'botica') else 0)
        n = int(min(bolso, val * rs.uniform(*TN.VENDE['paga']) * (TN.VENDE['criminoso'] if t == 'criminoso' else TN.VENDE['santuario'] if t == 'santuário' else 1))) if t != 'vila' else 0
        x = {}
        if t == 'rival': x = dict(peca=next((z['id'] for z in sorted(_I(E).values(), key=lambda z: (-z['cat'], z['id'])) if z.get('dono') == k and not z.get('uso') and z['tipo'] in ('arma', 'armadura', 'escudo', 'foco') and z['cat'] < it['cat'] and not z.get('nucleo_de')), None))
        if t == 'vila': x = dict(bens={b: int(n) for b, n in list(((b, n * .15) for b, n in (sede_est(E, q['lugar'])).items() if b.split(':')[0] in ('carvão', 'lenha', 'madeira', 'metal') and n * .15 >= 1))[:3]})
        if n >= 1 or x.get('peca') or x.get('bens'): out.append(dict(quem=k, tipo=t, prata=n, **{a: b for a, b in x.items() if b}))
    return out[:TN.VENDE['ate']]


def sede_est(E, lid): return (E['lugares'].get(lid) or {}).get('estoque') or {}


def _of_diz(E, n, c):
    q = E['gente'][c['quem']]; pg = [f"{c['prata']} de prata"] if c['prata'] else []
    if c.get('peca') in _I(E): pg.append(_I(E)[c['peca']]['nome'])
    if c.get('bens'): pg.append(', '.join(f'{b} de {_st().nome_bem(k)}' for k, b in c['bens'].items()))
    return f"  {n}. {q['nome']}, {q['papel']} {_st().de(E, q['lugar'])}: {' e '.join(pg)}. Diz que {TN.COMPRADOR[c['tipo']][0]}"


def oferece(E, pid, i):
    N = _N(); it = _meu_nucleo(E, pid, i); _st().presente(E, pid, 'procurar comprador'); r = N._reg(E, i); f, por = _passa(E, pid, 1, 'esperar', 'fala de um núcleo a quem sabe ouvir')
    if f < 1: return _parou(por)
    L = interessados(E, i, pid); _aplica(E, [_poe('nucleo/' + i, dict(N._reg(E, i), ofertas=L, ofe=_dia(E)))] + (_nota(E, E['gente'][pid]['lugar'], f"{_nm(E, pid)} tem um núcleo para vender", 1, quem=pid) if not r.get('noticia') else []), f"{_nm(E, pid)} oferece {it['nome']}", quem=[pid])
    return '\n'.join([f"Quem quer o {it['nome']} [{i}] (vale até o Dia {_dia(E) + 14}; `nucleos.py vende {i} N`):"] + [_of_diz(E, n + 1, c) for n, c in enumerate(L)]) if L else f"Ninguém por aqui tem com que pagar um {it['nome']}."


def vende(E, pid, i, n):
    N = _N(); it = _meu_nucleo(E, pid, i); r = dict(N._reg(E, i)); L = r.get('ofertas') or []; hoje = _dia(E)
    if not str(n).isdigit() or not 1 <= int(n) <= len(L): sys.exit(f'diga o número da oferta (`nucleos.py oferece {i}` as acha)')
    c = L[int(n) - 1]; q = E['gente'].get(c['quem']) or {}
    if q.get('estado') != 'vivo': sys.exit(f"{_nm(E, c['quem'])} já não compra nada")
    _st().presente(E, pid, 'vender'); lid = q['lugar']; a = min(c['prata'], q['moedas']); b = min(c['prata'] - a, int(sede_est(E, lid).get('prata', 0))); rs = _st().sorte(E, f'nucleos|volta|{i}'); t = c['tipo']
    ef = [['item', i, 'dono', 'poe', c['quem']], ['item', i, 'historia', 'junta', f"Dia {hoje}: {_nm(E, pid)} o vendeu a {q['nome']}"]]
    if a: ef += [['pessoa', c['quem'], 'moedas', 'soma', -a], ['pessoa', pid, 'moedas', 'soma', a]]
    if b: ef += [['estoque', lid, 'prata', 'soma', -b], ['pessoa', pid, 'moedas', 'soma', b]]
    if c.get('peca') in _I(E) and _I(E)[c['peca']].get('dono') == c['quem']: ef += [['item', c['peca'], 'dono', 'poe', pid], ['item', c['peca'], 'historia', 'junta', f"Dia {hoje}: trocada por um núcleo"]]
    for k, m in (c.get('bens') or {}).items():
        m = int(min(m, sede_est(E, lid).get(k, 0)))
        if m: ef += [['estoque', lid, k, 'soma', -m], ['pessoa', pid, 'carga.' + k, 'soma', m]]
    r.pop('ofertas', None); ef.append(_poe('nucleo/' + i, dict(r, dono=c['quem'], dia=hoje, fim=dict(como=TN.COMPRADOR[t][1], quem=c['quem'], de=pid, dia=hoje + (rs.randint(*TN.VENDE['volta']) if t not in ('santuário', 'vila') else rs.randint(3, 12)))))); ef += _lembra(E, c['quem'], pid, f"me vendeu um núcleo {T.CATS[it['cat']]}", 2)
    _aplica(E, ef, f"{_nm(E, pid)} vende {it['nome']} a {q['nome']}", onde=lid, quem=[pid, c['quem']]); return f"Vendido a {q['nome']}: {_of_diz(E, n, c).split(': ', 1)[1]}. O que virá disso, o tempo diz."


def _fins(E):
    """os núcleos que mudaram de mão chegam ao fim que o comprador lhes deu"""
    N = _N(); hoje = _dia(E); o = _o(E)
    for key in [k for k, r in o.items() if k.startswith('nucleo/') and isinstance(r, dict) and (r.get('fim') or {}).get('dia', hoje + 1) <= hoje]:
        i = key[7:]; r = o[key]; f = r['fim']; it = _I(E).get(i); q = f['quem']; de = f.get('de'); como = f['como']; ef = [_poe(key, None)]
        if not it or it.get('dono') != q or (E['gente'].get(q) or {}).get('estado') != 'vivo': _aplica(E, [_poe(key, {**{k: v for k, v in r.items() if k != 'fim'}, 'dono': (it or {}).get('dono'), 'dia': hoje} if it else None)], '(segredo do Mestre) um núcleo perdeu o destino'); continue
        k = N.chave_do(E, i); esp = N.especie_de(k); lid = E['gente'][q]['lugar']; nm = f"núcleo {NC[esp]['nome']}" if esp else it['nome']; rs = _st().sorte(E, f'nucleos|fim|{i}')
        if como == 'forja':
            n0 = E['itens']['seq']; import rivais; rivais._r_forja(E, q, [], dict(alvo=i)); nova = f'i{n0 + 1:04d}'; p = _I(E).get(nova)
            if p and p.get('dono') == q: ef += N.desperta_ef(E, f'mundo/nasce/{nova}', N._vale('nasce').get(p['cat'], 0)) + _nota(E, lid, f"{_nm(E, q)} tem uma peça nova, forjada com o {nm} que {_nm(E, de)} {'perdeu' if f.get('roubado') else 'vendeu'}", 2)
        elif como == 'cofre':
            if not f.get('guardou'): ef = [_poe(key, dict(r, fim=dict(f, guardou=hoje, dia=hoje + 90)))]
            else:
                L = [x for x, z in E['gente'].items() if z['papel'] == 'ladino' and z['estado'] == 'vivo']; x = _um(E, f'nucleos|cofre|{i}', sorted(L))
                ef = ([['item', i, 'dono', 'poe', x], _poe(key, dict(r, dono=x, dia=hoje, fim=dict(como='crime', quem=x, de=de, dia=hoje + 45)))] if x else []) + _nota(E, lid, f"Abriram o cofre de {_nm(E, q)}: levaram o {nm}, e mais nada", 3)
                _aplica(E, ef, '(segredo do Mestre) o cofre foi aberto', onde=lid); ef = []
                if de and _jog(E, de):
                    import caixa, fila
                    caixa.nova(E, q, f"saber onde você estava na noite em que o cofre se abriu: só quem vendeu sabia do {nm}", hoje + 10, dict(a='mostra a mochila e a cara: não foi você', b='oferece-se para achar quem foi', c='não dá satisfação'), dict(a=_lembra(E, q, de, 'abriu a mochila sem eu ter de pedir', 1), b=_lembra(E, q, de, 'prometeu trazer o que me levaram', 2) + ([_poe('nucleos/recado', [hoje, f'o {nm} do cofre de {_nm(E, q)} está com alguém que não o forja: pergunte por quem compra calado'])]), c=_lembra(E, q, de, 'não quis dizer onde estava quando me roubaram', -3)), 'c')
        elif como == 'queima':
            ef += [['item', i, 'some']] + N.desperta_ef(E, f'queima/{i}', N._vale('queima')) + _lembra(E, q, de, 'trouxe um núcleo ao fogo do santuário', 4) + ([_poe(f'nucleos/odio.{esp}', hoje + TN.DEVOLVE_ANO)] if esp and _jog(E, de) else []) + _nota(E, lid, f"O santuário {_st().de(E, lid)} queimou um {nm}: gritou até de manhã", 2)
        elif como == 'elixir':
            import itens
            pc = 'cura'; seis = []
            for a in range(6): z = itens.item('elixir', N.cat_de(E, i), pocao=pc, dono=q, feito_por=q, dia=hoje); z['historia'].append(f"Dia {hoje}: {_nm(E, q)} fez {_st().em(E, lid)}, com um {nm}"); seis.append(['item', 'nasce', z])
            D = [(len(z['feridas']), k2) for k2, z in E['gente'].items() if z['estado'] == 'vivo' and z['feridas'] and any(m.get('de') == de for m in z.get('memoria') or [])]; b = max(D)[1] if D else None
            ef += [['item', i, 'some']] + seis[:5 if b else 6] + ([['ferida', b, 'sara', 0]] if b else []) + _nota(E, lid, f"A botica {_st().de(E, lid)} fez seis elixires de um núcleo só" + (f"; {_nm(E, b)} bebeu um, e a ferida fechou" if b else ''), 2)
        elif como == 'crime':
            L = [x for x in E['gente'] if E['gente'][x]['papel'] in ('guarda', 'mercador', 'capitão', 'taverneiro') and E['gente'][x]['estado'] == 'vivo' and x != de]; x = _um(E, f'nucleos|crime|{i}', sorted(L)); c = int(min(E['gente'][x]['moedas'] * .5, 200)) if x else 0
            ef = [_poe(key, dict({a: b for a, b in r.items() if a != 'fim'}, dono=q, dia=hoje))] + ([['ferida', x, 'abre', 'tronco', True], ['pessoa', x, 'moedas', 'soma', -c], ['pessoa', q, 'moedas', 'soma', c]] if x else []) + (_nota(E, E['gente'][x]['lugar'], f"{_nm(E, x)} foi achado ferido e sem a bolsa: quem viu a ferida diz que foi obra {NC[esp]['nome'] if esp else 'de bicho'}, e bicho não leva bolsa", 3) if x else [])
        elif como == 'lugar':
            if isinstance((E['lugares'][lid].get('regra')), dict): ef = [_poe(key, {a: b for a, b in r.items() if a != 'fim'})]
            else: ef += dar_ef(E, i, lid, de) + _lembra(E, q, de, 'deixou à vila o que podia ter vendido', 4)
        _aplica(E, ef, '(segredo do Mestre) o fim de um núcleo', onde=lid)


# ---------- dar a um lugar
def no_lugar(E, lid):
    """a espécie cujo núcleo mora no lugar, ou None: as outras áreas perguntam por aqui"""
    r = (E['lugares'].get(lid) or {}).get('regra'); return r['k'][7:] if isinstance(r, dict) and str(r.get('k')).startswith('nucleo/') else None


def _verbos(E, lid, esp, V, cada='estacao'):
    l = E['lugares'][lid]; est = l.get('estoque') or {}; ef = []; rs = _st().sorte(E, f'nucleos|lugar|{lid}|{_dia(E)}|{cada}'); erm = [k for k in l.get('vizinhos') or [] if (E['lugares'].get(k) or {}).get('tipo') == 'ermo'] or ([lid] if l.get('tipo') == 'ermo' else [])
    for v in V:
        o = v[0]
        if o == 'campo':
            a = l.get(v[1]) or 0; b = max(0, a + v[2]); b = min(b, getattr(__import__('tabelas_oficio'), 'BANCADA_MAX', 3)) if v[1] == 'santuario' else b
            if b != a and (a or v[1] != 'santuario'): ef.append(['lugar', lid, v[1], 'poe', b])
        elif o == 'bem': n = int(est.get(v[1], 0) * v[2]); ef += [['estoque', lid, v[1], 'soma', n]] if n and (v[1] != 'prata' or n < 0) else []; ef += [['estoque', _cripta(E, lid), 'prata', 'soma', -n]] if v[1] == 'prata' and n < 0 else []
        elif o == 'mais' and l.get('botica'): ef.append(['estoque', lid, v[1], 'soma', v[2]])
        elif o == 'ermo' and erm:
            for k in erm:
                c = E['lugares'][k]
                if v[1] == 'teto': ef += [['lugar', k, f'teto.{b}', 'poe', max(int(n) + 1, int(n * v[3] + .5))] for b, n in (c.get('teto') or {}).items()]
                else: ef += [['lugar', k, f'coleta_teto.{b}', 'poe', max(1, int(n * v[3]))] for b, n in (c.get('coleta_teto') or {}).items() if str(b).startswith(v[2])]
        elif o == 'ermo_limpa': ef += [['lugar', k, f'bichos.{b}', 'poe', 0] for k in erm[:1] for b, n in (E['lugares'][k].get('bichos') or {}).items() if b in v[1] and n]
        elif o == 'sara': ef += [['ferida', q, 'repousa', v[1]] for q in _dali(E, lid) if E['gente'][q]['feridas']]
        elif o == 'oficina': ef.append(['lugar', lid, 'oficina', 'poe', max(l.get('oficina') or 0, v[1])]) if l.get('pop') else None; ef.append(['lugar', lid, 'preparo.fogo', 'poe', max(3, (l.get('preparo') or {}).get('fogo') or 0)]) if isinstance(l.get('preparo'), dict) else None
        elif o == 'definha':
            L = [q for q in _dali(E, lid) if not E['gente'][q].get('rival') and not (E['gente'][q].get('marca') or {}).get('u_doente')]; q = rs.choice(L) if L else None
            if q: ef += [['pessoa', q, 'pv', 'soma', -min(E['gente'][q]['pv'] - 1, _st().pv_max(E['gente'][q]) // 2)], ['pessoa', q, 'cansaco', 'soma', 3]] + _nota(E, lid, f"{_nm(E, q)} definha sem doença que se conheça", 1)
        elif o == 'frente':
            for f, x in (E['mundo'].get('frentes') or {}).items():
                if x.get('onde') in [lid] + (l.get('vizinhos') or []) and not x.get('fim') and v[1] in (str(x.get('molde')) + ' ' + str(x.get('nome')) + ' ' + str(x.get('publico'))).lower() and x.get('passo', 0) > 0: ef.append(['mundo', 'frentes', f, 'passo', 'poe', x['passo'] - 1]) 
    return ef


def _cripta(E, lid): return next((k for k in E['lugares'][lid].get('vizinhos') or [] if (E['lugares'].get(k) or {}).get('tipo') == 'masmorra' and isinstance(E['lugares'][k].get('estoque'), dict)), lid)


def _lugar_dia(E, lid, l, r):
    e = r['k'][7:]; V = TN.LUGAR.get(e) or {}; d = _dia(E) - r.get('dia', _dia(E)); ef = []
    if d and d % 7 == 0 and V.get('semana'): ef += _verbos(E, lid, e, V['semana'], 'semana')
    if d and d % 91 == 0: ef += _verbos(E, lid, e, V.get('estacao') or (), 'estacao')
    _aplica(E, ef, f"o núcleo {NC[e]['nome']} {_st().em(E, lid)}: o que dá e o que cobra", onde=lid)


def dar_ef(E, i, lid, pid):
    N = _N(); k = N.chave_do(E, i); e = N.especie_de(k); hoje = _dia(E); d = NC[e]
    return [['item', i, 'some'], ['lugar', lid, 'regra', 'poe', dict(k='nucleo/' + e, essencia=N.essencia_de(k), dia=hoje, cat=N.cat_de(E, i), de=pid, quer=N.quer_de(k), diz=f"{d['dado']}; em troca, {d['paga']}")]] + _verbos(E, lid, e, (TN.LUGAR.get(e) or {}).get('ja') or (), 'ja') + _nota(E, lid if _vila(E, lid) else next((x for x in E['lugares'][lid].get('vizinhos') or [] if _vila(E, x)), None), f"{_st().em(E, lid)[0].upper() + _st().em(E, lid)[1:]} mora agora um núcleo {d['nome']}: {d['dado']}", 3)


def dar(E, pid, i, lid=None):
    N = _N(); it = _meu_nucleo(E, pid, i); aqui = _st().onde(E, pid); lid = lid or aqui
    if lid != aqui: sys.exit(f"é preciso estar no lugar: você está {_st().em(E, aqui)}")
    l = E['lugares'][lid]; e = N.especie_de(N.chave_do(E, i))
    if not e: sys.exit('este núcleo não tem poder que dar a um lugar')
    if l.get('regra'): sys.exit(f"{l['nome']} já tem dono: a terra dali não aceita outro")
    if N._reg(E, i).get('cala'): sys.exit('ele calou na mochila: já não acorda para lugar nenhum')
    t = ''
    if _vila(E, lid):
        import teste, gente
        ch = next((q for pl in ('senhor', 'capitão', 'ancião', 'sacerdote', 'taverneiro') for q in _dali(E, lid) if E['gente'][q]['papel'] == pl), None)
        if (_o(E).get('nucleos/nao') or {}).get(lid, -99) > _dia(E) - 28: sys.exit(f"{l['nome']} já disse que não este mês")
        if ch:
            op = gente.opiniao(E, ch, pid)[0]; r = teste.rola(E, f"a licença de {_nm(E, ch)} para o núcleo morar {_st().em(E, lid)}", 'Carisma', TN.DIFICIL, mais=max(-6, min(8, int(op / 10))), quem=pid); t = teste.diz(E, r) + '\n'
            if not r['passou']: _aplica(E, [_poe('nucleos/nao.' + lid, _dia(E))] + _lembra(E, ch, pid, 'quis pôr um núcleo no meio das nossas casas', -1), f"{_nm(E, ch)} não dá licença", onde=lid, quem=[pid]); return t + f"{_nm(E, ch)} não o quer entre as casas. Este mês, não se pergunta de novo."
    f, por = _passa(E, pid, TN.LUGAR_BLOCOS, 'trabalhar', f"assenta um núcleo {_st().em(E, lid)}")
    if f < TN.LUGAR_BLOCOS: return t + _parou(por)
    _aplica(E, dar_ef(E, i, lid, pid) + N.aprende_ef(E, pid, N.chave_do(E, i), '') + [x for q in _dali(E, lid)[:5] for x in _lembra(E, q, pid, f"deu à nossa terra o núcleo {NC[e]['nome']}", 2)], f"{_nm(E, pid)} dá um núcleo {NC[e]['nome']} a {l['nome']}", onde=lid, quem=[pid])
    return t + f"O núcleo {NC[e]['nome']} é {_st().de(E, lid)}: {NC[e]['dado']}. O que cobra: {NC[e]['paga']}."


# ---------- devolver
def _serve_devolver(E, pid, i):
    """'' se aqui e agora é o lugar dele, ou a frase do que falta"""
    N = _N(); e = N.especie_de(N.chave_do(E, i)); H, Ts, B, com = TN.DEVOLVE_EM[e]; s = N._hab(E, pid); aqui = _st().onde(E, pid); l = E['lugares'].get(aqui) or {}
    if aqui != N._reg(E, i).get('lid') and (l.get('masmorra') or aqui) != N._reg(E, i).get('lid') and not (s & (set(H) | set(Ts))) or _vila(E, aqui) and 'doente' not in Ts: return 'aqui não é o lugar dele'
    if B and E['relogio']['bloco'] not in B: return 'o lugar é este; a hora, não'
    if com and (E['gente'][pid].get('carga') or {}).get('comida', 0) < com: return f'falta deixar {com} de comida com ele'
    return ''


def devolve(E, pid, i):
    N = _N(); it = _meu_nucleo(E, pid, i); k = N.chave_do(E, i); e = N.especie_de(k)
    if not e: sys.exit('este núcleo não tem a quem voltar')
    m = _serve_devolver(E, pid, i)
    if m: sys.exit(f"{m}. Quem sabe diz: {NC[e]['devolve']}" if N.sabe(E['gente'][pid], k, 'quer') else m)
    f, por = _passa(E, pid, 1, 'esperar', f"devolve um núcleo {NC[e]['nome']}")
    if f < 1: return _parou(por)
    com = TN.DEVOLVE_EM[e][3]; hoje = _dia(E); c = max(3, min(7, N.cat_de(E, i)))
    ef = [['item', i, 'some'], _poe('nucleo/' + i, None), _poe('nucleos/paz.' + e, hoje + TN.DEVOLVE_ANO), _poe('nucleos/volta.' + e, hoje)] + ([['pessoa', pid, 'carga.comida', 'soma', -com]] if com else []) + N.aprende_ef(E, pid, k, '', 'ligado', 'ativo') + N.desperta_ef(E, f'devolve/{i}', (N._seg('DESPERTA').get('vale') or {}).get('devolve', {}).get(c, 0))
    if e in (_o(E).get('nucleos/odio') or {}): ef.append(_poe('nucleos/odio.' + e, None))
    _aplica(E, ef, f"{_nm(E, pid)} devolve um núcleo {NC[e]['nome']}", onde=_st().onde(E, pid), quem=[pid]); return f"Devolvido. Não há prata, nem peça. {NC[e]['nome'][0].upper() + NC[e]['nome'][1:]} em Belogar, ninguém o ataca primeiro até o Dia {hoje + TN.DEVOLVE_ANO}; e uma coisa, uma vez, ele lhe deve."


def volta(E, esp, o_que):
    v = _o(E).get('nucleos/volta') or {}; e = _N().especie_de(esp)
    if e not in v: sys.exit('esta espécie não lhe deve nada')
    if v[e] == 'feito': sys.exit('já aconteceu, e acontece uma vez só')
    _aplica(E, [_poe('nucleos/volta.' + e, 'feito')], f"o que o núcleo {NC[e]['nome']} devia: {o_que}", quem=[_st().eu(E)]); return f"Anotado: {NC[e]['volta']}"


# ---------- estudar
def _meu_nucleo(E, pid, i):
    it = _I(E).get(i)
    if not it or it.get('tipo') != 'nucleo' or it.get('dono') != pid: sys.exit(f'"{i}" não é um núcleo que está com {_nm(E, pid)}')
    if (oid := _N().na_obra(E, i)): sys.exit(f"{it['nome']} está na obra {oid}: enquanto ela durar, é dela. `oficio.py larga {oid}` o solta" + (', e a matéria que já foi ao fogo se perde' if E['itens']['obras'][oid].get('blocos') else ', com a matéria de volta') + '. Nada mudou.')
    return it


def _passa(E, pid, n, tipo, texto, esforco='nada', uso=None): import ato; return ato.passa(E, pid, n, tipo, esforco=esforco, texto=texto, uso=uso)
def _parou(por): return f"Parou no meio: {por or 'o corpo não deixou'}. Nada se fez."


def olha(E, pid, i):
    N = _N(); it = _I(E).get(i) or {}
    if it.get('tipo') != 'nucleo': sys.exit(f'"{i}" não é um núcleo')
    if it.get('dono') != pid and it.get('onde') != _st().onde(E, pid): sys.exit('ele não está aqui')
    k = N.chave_do(E, i)
    if not N.especie_de(k): return f"{it['nome']}: vale pela categoria, e não tem vontade nem poder."
    f, por = _passa(E, pid, 1, 'estudar', f"olha {it['nome']} de perto")
    if f < 1: return _parou(por)
    _aplica(E, N.aprende_ef(E, pid, k, ''), f"{_nm(E, pid)} olha um núcleo", quem=[pid]); return ver(E, pid, i)


def abre(E, pid, i, fim=False):
    import teste
    N = _N(); it = _meu_nucleo(E, pid, i); k = N.chave_do(E, i); e = N.especie_de(k); p = E['gente'][pid]; c = max(3, min(7, it['cat']))
    if not e: sys.exit(f"{it['nome']} vale pela categoria: dentro dele não há o que ler")
    if fim and not N.sabe(p, k, 'ativo'): sys.exit(f'o terceiro corte vem depois do segundo: primeiro `nucleos.py abre {i}`')
    if not fim and N.sabe(p, k, 'ligado') and N.sabe(p, k, 'ativo'): sys.exit('o que ele faz já está no caderno; o terceiro corte é o `desfaz`')
    n = TN.ESTUDA[c]; feito = int(N._reg(E, i).get('lido' if not fim else 'gasto', 0)); f, por = _passa(E, pid, n - feito, 'estudar', f"{'desfaz' if fim else 'abre'} {it['nome']}", 'leve', 'estudo'); ch = 'gasto' if fim else 'lido'
    if feito + f < n: _aplica(E, [_poe('nucleo/' + i, dict(N._reg(E, i), **{ch: feito + f}))], f"o estudo de {it['nome']} fica pelo meio", quem=[pid]); return f"Parou em {feito + f} de {n} blocos ({por or 'o corpo pediu'}): o feito fica, e continua-se com o mesmo comando."
    if fim:
        _aplica(E, [['item', i, 'some'], _poe('nucleo/' + i, None)] + N.aprende_ef(E, pid, k, '', 'ligado', 'ativo', 'saber') + _das_feras(E, pid, e) + N.desperta_ef(E, f'desfaz/{i}', N._vale('desfaz')), f"{_nm(E, pid)} desfaz um núcleo {NC[e]['nome']}, até o fim", quem=[pid])
        return f"O núcleo acabou, e gritou ao acabar. Ficou a página que nenhum outro jeito dá: em peça Épica ou melhor, sem núcleo, você pode pôr a Resposta a ele (`contra={e}` na obra). O que o desfaz: {NC[e]['resposta']}."
    m = (T.bonus(p['atributos'].get('Sabedoria', 40)) + 1) // 2; r = teste.rola(E, f"abrir {it['nome']} sem o acordar", 'Inteligência', TN.ABRE_CD[c], mais=m, quem=pid)
    if r['passou']: _aplica(E, N.aprende_ef(E, pid, k, '', 'ligado', 'ativo') + [_poe('nucleo/' + i, {a: b for a, b in N._reg(E, i).items() if a != 'lido'})], f"{_nm(E, pid)} abre um núcleo {NC[e]['nome']}", quem=[pid]); return teste.diz(E, r) + '\n' + ver(E, pid, i)
    _aplica(E, [_poe('nucleo/' + i, dict({a: b for a, b in N._reg(E, i).items() if a not in ('lido', 'cala')}, humor='em fúria'))] + N.aprende_ef(E, pid, k, ''), f"{_nm(E, pid)} acorda um núcleo em fúria", quem=[pid]); return teste.diz(E, r) + f"\n{it['nome']} acordou, e está em fúria: na peça, {TN.HUMOR['em fúria']['diz'].split(': ')[1]}."


def _das_feras(E, pid, e):
    """com o terceiro corte, a fraqueza e o hábito do bicho ficam escritos também"""
    try: import feras; f = feras.texto_pagina
    except (ImportError, AttributeError): return []
    out = []
    for q in ('fraco', 'habito'):
        try: out += _N()._cad().aprende(E, pid, f'esp/{e}@{q}', f(e, q))
        except Exception as x:
            if not isinstance(x, (KeyError, TypeError)): raise
    return out


def pergunta(E, pid, q, esp):
    N = _N(); e = N.especie_de(esp); Q = E['gente'].get(q) or sys.exit(_st().falta_pessoa(q)); p = E['gente'][pid]
    if not e: sys.exit(f'não há núcleo de "{esp}" que se conheça')
    if Q.get('lugar') != p['lugar'] or Q['estado'] != 'vivo': sys.exit(f"{Q['nome']} não está aqui")
    if (Q.get('marca') or {}).get('nuc_disse', -9) > _dia(E) - 7: sys.exit(f"{Q['nome']} já falou disso esta semana")
    ofi = Q['papel'] in ('sacerdote', 'alquimista', 'curandeiro', 'mago', 'druida', 'bruxa', 'mestre de guilda') or Q['papel'] == 'ferreiro' and (Q.get('maestria') or {}).get('forja', 0) >= 5; L = sorted(NC); rs = _st().sorte_fixa(E, f'nucleos|sabem|{q}'); sabe_ = set(rs.sample(L, TN.PERGUNTA['sabem'])) if ofi else set()
    sabe_ |= {x for x in NC if N._cad().sabe(Q, f'nuc/{x}')}
    if e not in sabe_: f, _ = _passa(E, pid, 1, 'esperar', f"pergunta a {Q['nome']} por um núcleo"); return f"{Q['nome']} não sabe nada deste." + (' (Mas conhece outros.)' if sabe_ else '')
    c = TN.PERGUNTA['paga']      # a conta é da Épica: a página é a mesma para todas
    if p['moedas'] < c: sys.exit(f"{Q['nome']} sabe, e conta por {c} de prata")
    f, por = _passa(E, pid, 1, 'esperar', f"ouve {Q['nome']} falar de um núcleo")
    if f < 1: return _parou(por)
    ef = [['pessoa', pid, 'moedas', 'soma', -c], ['pessoa', q, 'moedas', 'soma', c], ['pessoa', q, 'marca.nuc_disse', 'poe', _dia(E)]] + N.aprende_ef(E, pid, e, '', 'ligado')
    _aplica(E, ef, f"{Q['nome']} conta o que sabe do núcleo {NC[e]['nome']}", onde=p['lugar'], quem=[pid, q]); d = NC[e]; return f"{Q['nome']} conta, por {c} de prata: essência de {d['ess']}; {d['sinal']}. Quer {d['quer']}. {d['ligado']}. O golpe dele, não viu."


# ---------- na peça
def _peca_de(E, pid, i, minha=True):
    it = _I(E).get(i)
    if not it or not it.get('nucleo_de') or it.get('tipo') == 'nucleo': sys.exit(f'"{i}" não é uma peça com núcleo')
    if minha and it.get('dono') != pid: sys.exit(f"{it['nome']} não está com {_nm(E, pid)}")
    if not _N().com_vontade(E, it): sys.exit(f"{it['nome']}: o núcleo dela não tem voz")
    return it


def arranca(E, pid, i):
    import oficio, tabelas_oficio as O, teste, itens
    N = _N(); it = _peca_de(E, pid, i, False); p = E['gente'][pid]; dono = it.get('dono'); r = N._peca(E, i); cham = r.get('chamou') == pid; j = it.get('assenta') or 'no-fogo'; mao, bl = TN.ARRANCA.get(j, TN.ARRANCA['no-fogo'])
    if dono != pid and not (dono in E['gente'] and cham and E['gente'][dono]['lugar'] == p['lugar']): sys.exit(f"{it['nome']} não é sua, e o dono não lhe pediu")
    if j == 'na-mao' and dono != pid and not cham: sys.exit('assentado na mão, só sai quando o dono da mão pede')
    _st().presente(E, pid, 'arrancar um núcleo'); m = oficio.mao(p)
    if m < mao: sys.exit(f'pede mão de forja {mao}, e você tem {m}')
    if not (E['lugares'][p['lugar']].get('oficina')): sys.exit('pede uma bancada de forja')
    if (x := __import__('forja_alta').ocupada_nao(E, i)): sys.exit(x)      # a peça numa obra, ou na bancada de outro, não se abre
    c = O.conserto_pago(it['cat'], 1) if dono == pid else 0
    if p['moedas'] < c: sys.exit(f'faltam as miudezas: {c} de prata')
    f, por = _passa(E, pid, bl, 'trabalhar', f"arranca o núcleo de {it['nome']}", 'leve', ('bancada', 'forja'))
    if f < bl: return _parou(por)
    t = ''; ok = True
    if j != 'frio': q = teste.rola(E, f"arrancar o núcleo de {it['nome']} sem a perder", 'Destreza' if 'Destreza' in p['atributos'] else 'Agilidade', 22 + 6 * it['cat'], mais=2 * m, quem=pid); ok = q['passou']; t = teste.diz(E, q) + '\n'
    n = min(it.get('nucleo_cat') or it['cat'], it['cat']); novo = f"i{E['itens']['seq'] + 1:04d}"; k = it['nucleo_de']; e = N.especie_de(k); nu = itens.item('nucleo', n, f"núcleo {NC[e]['nome']}", de=k if not N._chefe(k) else e, dono=dono); nu['historia'].append(f"Dia {_dia(E)}: arrancado de {it['nome']} por {p['nome']}")
    ef = [['item', 'nasce', nu], _poe('nucleo/' + novo, dict(humor='em fúria', dia=_dia(E), dono=dono, **({'k': k} if N._chefe(k) else {}))), _poe('peca/' + i, dict({a: b for a, b in r.items() if a not in ('vontade', 'chamou')}, mudo=_dia(E))), ['item', i, 'historia', 'junta', f"Dia {_dia(E)}: {p['nome']} lhe arrancou o núcleo" + ('' if ok else ', e a peça quebrou')]]
    if not ok: ef.append(['item', i, 'dur', 'soma', -it['dur'][0]])
    if c: ef += [['pessoa', pid, 'moedas', 'soma', -c], ['estoque', p['lugar'], 'prata', 'soma', c]]
    if dono != pid: g = min(E['gente'][dono]['moedas'], _paga_arranca(E, it)); ef += [['pessoa', dono, 'moedas', 'soma', -g], ['pessoa', pid, 'moedas', 'soma', g]] + _lembra(E, dono, pid, 'arrancou o que me comia' if ok else 'arrancou o que me comia, e quebrou a peça', 4 if ok else -1)
    _aplica(E, ef, f"{p['nome']} arranca o núcleo de {it['nome']}", onde=p['lugar'], quem=[pid] + [dono] * (dono != pid)); return t + (f"O núcleo saiu, em fúria [{novo}]" + (', e a peça ficou inteira e muda.' if ok else ', e a peça quebrou.')) + (f" {_nm(E, dono)} paga {g} de prata." if dono != pid else '')


def acorda(E, pid, *ids):
    N = _N()
    if not 1 <= len(ids) <= TN.ACORDADOS: sys.exit(f'até {TN.ACORDADOS} acordam no mesmo corpo')
    L = [_peca_de(E, pid, i) for i in ids]
    if len({N.especie_de(x['nucleo_de']) for x in L}) < len(L): sys.exit('dois do mesmo bicho são um só')
    cal = [x['nome'] for x in L if N.grau(E, x['id']) >= 4]
    if cal: sys.exit(f"{cal[0]} está calada: três agrados, em dias diferentes, a acordam")
    f, por = _passa(E, pid, 1, 'esperar', 'escolhe quem acorda')
    if f < 1: return _parou(por)
    _aplica(E, [['pessoa', pid, 'marca.nucleos', 'poe', list(ids)]], f"{_nm(E, pid)} acorda: {', '.join(x['nome'] for x in L)}", quem=[pid]); return 'Acordam em você, quando vestidas: ' + ' e '.join(x['nome'] for x in L) + '. As outras calam.'


def alimenta(E, pid, i, *r):
    N = _N(); it = _peca_de(E, pid, i); q = N.quer_de(it['nucleo_de']); p = E['gente'][pid]; car = p.get('carga') or {}; r = [x for x in r if x]; aqui = _st().onde(E, pid); n = TN.N[max(3, min(7, N.cat_de(E, i)))]; ef = []; bl = 0; I = _I(E); H = N._hab(E, pid); v = N.vontade(E, i); extra = {}
    x = r[0] if r else None; val = lambda k: k in I and I[k].get('dono') == pid and k != i or sys.exit('diga a peça que lhe dá, das que estão com você')
    if x in I and I[x].get('dono') == pid and q in ('morto', 'encanto', 'oferta') and (nao := __import__('forja_alta').ocupada_nao(E, x)): sys.exit(nao)      # a peça numa obra, ou na bancada de outro, não se gasta
    if q == 'morto':
        val(x)
        if not N._cat_serve(E, it, I[x]): sys.exit('é pouco: o despojo que se larga é da categoria dela, ou uma abaixo')
        if not any(str(_dia(E)) in str(h) for h in (I[x].get('historia') or [])[-2:]): sys.exit('tem de ser despojo de hoje: o que se tirou do corpo, no corpo fica')
        ef = [['item', x, 'uso', 'poe', None]] * bool(I[x].get('uso')) + [['item', x, 'dono', 'poe', None], ['item', x, 'onde', 'poe', aqui], ['item', x, 'solto', 'poe', True]]
    elif q == 'oferta':
        if not H & {'masmorra', 'cripta', 'sala'}: sys.exit('a oferta se deixa numa cripta ou ruína')
        if x in (None, 'prata'):
            c = 20 * 3 ** (n - 1); sid = aqui if isinstance(E['lugares'][aqui].get('estoque'), dict) else sys.exit('aqui não há onde deixar')
            if p['moedas'] < c: sys.exit(f'são {c} de prata')
            ef = [['pessoa', pid, 'moedas', 'soma', -c], ['estoque', sid, 'prata', 'soma', c]]
        else:
            val(x)
            if I[x]['cat'] < N.cat_de(E, i) - 2: sys.exit('é pouco para ela')
            ef = [['item', x, 'uso', 'poe', None]] * bool(I[x].get('uso')) + [['item', x, 'dono', 'poe', None], ['item', x, 'onde', 'poe', aqui], ['item', x, 'solto', 'poe', True]]
    elif q == 'vigília':
        M = v.get('mortos') or []; m = E['gente'].get(x)
        if not m or m['estado'] != 'morto': sys.exit('diga quem se vela: um morto com nome')
        if x in M: sys.exit(f"{m['nome']} já foi velado: cada vez um morto diferente")
        if not (H & {'masmorra', 'cripta', 'sala'} or E['lugares'].get(aqui, {}).get('santuario') is not None or m.get('lugar') == aqui): sys.exit('vela-se num santuário, numa cripta ou na cova dele')
        bl = 1; extra = dict(mortos=(M + [x])[-20:])
    elif q == 'novidade':
        o = E['gente'].get(x); pg = r[1] if len(r) > 1 else None; C = N._cad()
        if not o or o.get('lugar') != p['lugar'] or o['estado'] != 'vivo': sys.exit('diga a quem se conta, e que esteja aqui')
        if not pg or not C.sabe(p, pg): sys.exit('diga a página do seu caderno (a chave que o `caderno.py` mostra)')
        if C.sabe(o, pg): sys.exit(f"{o['nome']} já sabia disso: não é novidade")
        ef = C.aprende(E, x, pg, p['marca']['caderno'][pg].get('t')) + _lembra(E, x, pid, 'me contou uma coisa que quase ninguém sabe', 2)
    elif q == 'ordem': 
        if not x: sys.exit('diga o que ela guarda, entre aspas')
        ef = [_poe(f'peca/{i}.posto', aqui), _poe(f'peca/{i}.longe', _st().agora(E) + 6)] + ([['item', i, 'uso', 'poe', None]] if it.get('uso') else []); bl = 6
    elif q == 'lenha':
        b = next((b for b in car if (b.startswith('madeira') or b == 'lenha') and car[b] >= 1), None); ef = [['pessoa', pid, 'carga.' + b, 'soma', -1]] if b else [['pessoa', pid, 'carga.carvão', 'soma', -3]] if car.get('carvão', 0) >= 3 else sys.exit('pede 1 de madeira, ou 3 de carvão')
    elif q == 'doente':
        o = E['gente'].get(x)
        if not o or x == pid or o.get('lugar') != p['lugar'] or not ((o.get('marca') or {}).get('u_doente') or o['feridas']): sys.exit('diga o doente à cabeceira de quem se fica')
        bl = 1; ef = _lembra(E, x, pid, 'ficou ao pé da minha cama', 1)
    elif q == 'encanto':
        if x in I: val(x); (I[x]['tipo'] in ('escrito', 'elixir') or I[x].get('encantos')) or sys.exit('isso não tem encanto que comer'); ef = [['item', x, 'some']]
        else:
            L = [b for b in car if _st().e_pocao(b) and car[b] >= 1]; tot = sum(car[b] for b in L)
            if tot < 2: sys.exit('pede um escrito, um elixir, ou duas poções')
            falta = 2
            for b in L: k = min(falta, int(car[b])); falta -= k; ef += [['pessoa', pid, 'carga.' + b, 'soma', -k]] if k else []
    elif q == 'corte':
        if len(p['feridas']) >= 3: sys.exit('já há corte demais em você')
        ef = [['ferida', pid, 'abre', 'braços', False]]
    elif q == 'sangue':
        m = _st().pv_max(p) // 5
        if p['pv'] <= m: sys.exit('não há sangue que chegue')
        ef = [['pessoa', pid, 'pv', 'soma', -m]]
    elif q == 'comida':
        c = N.prazo(E, i)
        if car.get('comida', 0) < c: sys.exit(f'come {c} de comida de uma vez')
        ef = [['pessoa', pid, 'carga.comida', 'soma', -c]]
    else: sys.exit(f"isto não se dá na mão: {TN.SOZINHO.get(q, '')}" if N.sabe(p, it['nucleo_de'], 'quer') else 'não é coisa que se dê na mão')
    if bl:
        f, por = _passa(E, pid, bl, 'esperar', f"atende {it['nome']}")
        if f < bl: return _parou(por)
    v = dict(N.vontade(E, i), **extra); a = N.atende_v(E, i, v); _aplica(E, ef + a + [N._vef(i, v)] + N.aprende_ef(E, pid, it['nucleo_de'], ''), f"{_nm(E, pid)} atende {it['nome']}", onde=p['lugar'], quem=[pid]); return f"{it['nome']} está {TN.GRAUS[v['grau']]}." + (' Há um acordo entre vocês.' if v.get('acordo') and not N.vontade(E, i).get('acordo0') and any(x[2].startswith('despertar') for x in a if len(x) > 2) else '')


def jura(E, pid, i, q):
    N = _N(); it = _peca_de(E, pid, i)
    if N.especie_de(it['nucleo_de']) != 'cavaleiro-da-cova': sys.exit('só o cavaleiro da cova guarda jura')
    if q not in E['gente'] or q == pid or E['gente'][q]['estado'] != 'vivo': sys.exit('jura-se guardar UMA pessoa viva, pelo nome')
    _aplica(E, [_poe(f'peca/{i}.jurada', q), N._vef(i, dict(N.vontade(E, i), jf=len(E['gente'][q]['feridas'])))], f"{_nm(E, pid)} jura guardar {_nm(E, q)}", quem=[pid]); return f"Jurado: {_nm(E, q)}. No mesmo dia em que for ferido, você sabe."


def usa(E, pid, i, *r):
    """o ligado que responde fora da luta, e a mesma palavra na ferramenta: uma pergunta ao Livro, com o prazo de cada uma"""
    N = _N(); it = _peca_de(E, pid, i); e = N.especie_de(it['nucleo_de']); p = E['gente'][pid]; hoje = _dia(E); x = r[0] if r else None; u = dict(N._peca(E, i).get('usou') or {}); fer = it['tipo'] == 'ferramenta'; aqui = _st().onde(E, pid); I = _I(E)
    if N.grau(E, i) >= 2: sys.exit(f"{it['nome']} está {TN.GRAUS[N.grau(E, i)]}: não responde")
    tab = TN.FERR if fer else TN.USA; dias = (tab.get(e) or (None,))[0]
    if dias is None: sys.exit(f"{TN.DA_CENA}: {NC[e]['ferr' if fer else 'ligado']}" if e in (TN.CENA_FERR if fer else TN.CENA_LIGADO) else 'o que ela faz não se pede: acontece (na luta, na cama, na estrada ou na bancada)')
    ch = f'{e}|{aqui}' if e == 'garça-velha' and not fer else e
    if dias and hoje - u.get(ch, -999) < dias: sys.exit(f'já respondeu: só no Dia {u[ch] + dias}')
    ef = []; bl = 0; out = ''
    if fer and e == 'serpe':
        a = I.get(x) or {}
        if a.get('tipo') != 'arma' or a.get('dono') != pid: sys.exit('diga a lâmina, das que estão com você')
        import tabelas_magia as TM; ef = [['item', x, 'veneno', 'poe', dict(cat=min(2, a['cat']), ate=_st().agora(E) + getattr(TM, 'VENENO_DURA', 12))]]; out = f"{a['nome']} sai com uma dose de veneno"
    elif fer and e == 'garça-velha':
        a = I.get(x) or {}
        if a.get('dono') != pid or 'dur' not in a: sys.exit('diga a peça gasta')
        ef = [['item', x, 'dur', 'soma', a['dur'][1] - a['dur'][0]]] if a['dur'][0] < a['dur'][1] else sys.exit('ela está como nasceu'); out = f"{a['nome']} volta ao dia em que nasceu, com os feitos que tem"
    elif fer and e == 'bolor':
        n = int(min(5, (p.get('carga') or {}).get('comida', 0)))
        if n < 1: sys.exit('pede comida, que ele estraga')
        ef = [['pessoa', pid, 'carga.comida', 'soma', -n], ['pessoa', pid, 'carga.erva:0', 'soma', n]]; out = f'{n} de comida viram {n} de erva Comum'
    elif fer and e in ('necromante', 'serpe-do-lodo', 'lobisomem'):
        a = I.get(x) or sys.exit('diga a peça'); bl = 1 if e == 'necromante' else 0
        if e == 'necromante': out = f"{a['nome']}: feita por {_nm(E, a.get('feito_por'))}, {a.get('material') or 'de matéria sem nome'}" + (f", liga {a['liga']}" if a.get('liga') else '') + '. ' + ' '.join((a.get('historia') or [])[:1])
        elif e == 'serpe-do-lodo': out = f"{a['nome']}: {'encantada' if a.get('encantos') else 'maldita' if a.get('maldicao') or a.get('rancor') else 'limpa'}"
        else: d = a.get('usada_por') or a.get('dono'); q = E['gente'].get(d); out = f"quem usa {a['nome']}: {'vive' if q and q['estado'] == 'vivo' else 'não vive'}" + (f", para os lados {_st().de(E, q['lugar'])}" if q and q['estado'] == 'vivo' else '')
    elif fer and e == 'dragão-da-serra':
        q = E['gente'].get(x) or sys.exit('diga o comprador'); out = f"{q['nome']} tem {q['moedas']} de prata, e nem uma a mais"
    elif fer and e == 'grifo':
        a, q = I.get(x) or {}, (r[1] if len(r) > 1 else None); import regiao
        if a.get('dono') != pid or a.get('uso') or q not in E['gente']: sys.exit('diga a peça guardada e a pessoa que a recebe')
        c = regiao.caminho(E, p['lugar'], E['gente'][q]['lugar'])
        if c is None or len(c) > 3: sys.exit('é longe demais: até três estradas')
        ef = [['item', x, 'dono', 'poe', q], ['item', x, 'historia', 'junta', f'Dia {hoje}: chegou pelo ar']] + _lembra(E, q, pid, 'me mandou uma peça pelo ar', 1); out = f"{a['nome']} está com {E['gente'][q]['nome']} antes da noite"
    elif fer and e == 'fiandeira':
        if (p.get('carga') or {}).get('couro:0', 0) < 1: sys.exit('pede 1 de couro')
        bl = 1; ef = [['pessoa', pid, 'carga.couro:0', 'soma', -1], ['pessoa', pid, 'carga.rede', 'soma', 1]] if 'rede' in getattr(_st(), 'BENS', {}) else [['pessoa', pid, 'carga.couro:0', 'soma', -1], _poe(f'peca/{i}.redes', min(2, N._peca(E, i).get('redes', 0) + 1))]; out = 'uma rede: em cena, prende uma vez, um turno (o Mestre a gasta)'
    elif fer and e == 'golem-de-barro':
        o = (E['itens'].get('obras') or {}).get(x) or sys.exit('diga a obra aberta (o número dela)'); F_ = list(N._peca(E, i).get('obras') or [])
        if o['quem'] != pid or o['lugar'] == aqui: sys.exit('ele trabalha enquanto você está fora: peça da estrada, ou de outro lugar')
        if x in F_: sys.exit('nesta obra ele já deu o que sabe')
        n = min(3, o['pede'] - o.get('blocos', 0))
        if n < 1: sys.exit('esta obra já está nos blocos dela')
        ef = [['obra', x, 'blocos', 'soma', n], _poe(f'peca/{i}.obras', (F_ + [x])[-12:])]; out = f"a obra {x} anda {_N()._bl(n)} sozinha: repete o que viu, sem capricho"
    elif fer and e == 'espectro':
        o = (E['itens'].get('obras') or {}).get(x) or sys.exit('diga a obra aberta (o número dela)'); q = r[1] if len(r) > 1 else p['lugar']
        if o['quem'] != pid or not (E['lugares'].get(q) or {}).get('oficina'): sys.exit('diga a sua obra e um lugar que tenha oficina')
        ef = [['obra', x, 'lugar', 'poe', q]]; out = f"a obra {x} amanhece na oficina {_st().de(E, q)}"
    elif e == 'necromante':
        q = E['gente'].get(x); 
        if not q or q['estado'] != 'morto' or q.get('lugar') != p['lugar']: sys.exit('diga o morto diante de você')
        out = f"{q['nome']}: {_st().morte_diz(E, q)}"
    elif e == 'garça-velha':
        bl = 1; ln = [h for h in _do_livro(E, aqui, hoje - 7)]; rs = _st().sorte(E, f'nucleos|houve|{aqui}'); out = 'o que se passou ali: ' + (rs.choice(ln) if ln else 'nada que deixasse marca'); ef = []
    elif e == 'lobisomem': 
        a = I.get(x); q = E['gente'].get((a or {}).get('dono') if (a or {}).get('dono') != pid else _antes(E, a)) if a else E['gente'].get(x)
        if not q: sys.exit('diga a coisa que foi de alguém (uma peça), ou a pessoa, se há coisa dela na mão')
        out = f"o rastro de {q['nome']}: " + (f"está {_st().em(E, _st().onde(E, q['id'] if 'id' in q else x))}" if q.get('lugar') == p['lugar'] else 'não passa por aqui' if q['estado'] == 'vivo' else 'acaba numa cova')
    elif e == 'grifo':
        L = [k for k in E['lugares'][p['lugar']].get('vizinhos') or []]; import regiao
        ls = [f"{E['lugares'][a]['nome']}: {'há gente escondida' if (E['lugares'][a].get('bando') or 0) >= 1 else 'livre'}" for a, b in regiao.estradas(E, p['lugar'])]; out = 'de cima se vê: ' + '; '.join(ls or ['nenhuma estrada'])
    elif e == 'cavaleiro-da-cova': sys.exit(f'jura-se com `nucleos.py jura {i} PESSOA`')
    if bl:
        f, por = _passa(E, pid, bl, 'esperar', f"escuta {it['nome']}")
        if f < bl: return _parou(por)
    if dias: u[ch] = hoje; ef.append(_poe(f'peca/{i}.usou', {k: d for k, d in u.items() if hoje - d < 100}))
    _aplica(E, ef + N.aprende_ef(E, pid, it['nucleo_de'], 'ligado'), f"{_nm(E, pid)} ouve {it['nome']}", quem=[pid]); return f"{it['nome']}: {out}."


def _antes(E, it):
    h = ' '.join(it.get('historia') or []); return next((k for k, p in E['gente'].items() if p['nome'] in h), None)


def _do_livro(E, lid, desde):
    """o que as memórias de quem mora ali e as notícias dizem deste lugar nos últimos dias"""
    out = [f"{p['nome']} viu: {m['o_que']}" for p in E['gente'].values() if p.get('lugar') == lid for m in p.get('memoria') or [] if m.get('dia', 0) >= desde]
    return out + [n['texto'] for n in (E['mundo'].get('noticias') or {}).values() if isinstance(n, dict) and n.get('onde') == lid and n.get('dia', 0) >= desde]


def dado_ef(E, pid, k, cat, promessa):
    """(para as outras áreas e para o Mestre) o núcleo que uma criatura viva quis dar: não cobra dia nenhum, cobra a promessa. Os efeitos de ele nascer"""
    import itens
    N = _N(); it = itens.item('nucleo', cat, f"núcleo {NC[N.especie_de(k)]['nome']}, dado", de=k, dono=pid); it['humor'] = 'dado'; it['promessa'] = str(promessa); it['historia'].append(f"Dia {_dia(E)}: dado de viva vontade a {_nm(E, pid)}, por uma promessa: {promessa}"); return [['item', 'nasce', it]]


def quebrou(E, i):
    """a promessa quebrada: o núcleo dado se apaga para sempre, solto ou na peça"""
    N = _N(); it = _I(E).get(i) or sys.exit(f'não há a coisa "{i}"')
    if (N.vontade(E, i).get('h') if it.get('tipo') != 'nucleo' else N.humor_do(E, i)) != 'dado': sys.exit(f"{it['nome']} não foi dado por promessa")
    ef = [['item', i, 'some'], _poe('nucleo/' + i, None)] if it.get('tipo') == 'nucleo' else [_poe('peca/' + i, dict({a: b for a, b in N._peca(E, i).items() if a != 'vontade'}, mudo=_dia(E))), ['item', i, 'historia', 'junta', f"Dia {_dia(E)}: a promessa se quebrou, e o núcleo apagou"]]
    _aplica(E, ef, f"a promessa se quebrou: {it['nome']} apagou", quem=[it.get('dono')]); return f"{it['nome']} apagou, e não acende mais."


# ---------- ver
def _calada(E, pid, it, ac):
    """a peça vestida que não acorda: a tela o diz (calada, o mesmo bicho de outra acordada, a escolha do dono, ou o corpo só leva duas)"""
    if not it.get('uso'): return ''
    N = _N()
    if N.grau(E, it['id']) >= 4: return ', não acorda em você: três agrados, em dias diferentes, a acordam'
    if N.especie_de(it['nucleo_de']) in {N.especie_de(_I(E)[i]['nucleo_de']) for i in ac}: return ', não acorda: já há uma deste bicho acordada em você'
    if set(ac) & set((E['gente'][pid].get('marca') or {}).get('nucleos') or []): return ', calada: você escolheu outras (`acorda PEÇA PEÇA`)'
    return ', não acorda: só duas por corpo (`acorda PEÇA PEÇA`)' if len(ac) == TN.ACORDADOS else ''


def ver(E, pid, i=None):
    N = _N(); p = E['gente'][pid]; I = _I(E)
    if i is None:
        L = [f"{x['id']} {x['nome']} ({T.CATS[x['cat']]}): {'calou na mochila' if N._reg(E, x['id']).get('cala') else humor_diz(E, x['id'])}, {f'na obra {o_}' if (o_ := N.na_obra(E, x['id'])) else f"há {_st().tantos(N.dias_mochila(E, x['id']), 'dia', 'dias')} com você"}" for x in N.soltos(E) if x.get('dono') == pid]; ac = [x['id'] for x in N.acordados(E, pid)]
        L += [f"{x['id']} {x['nome']}: {TN.GRAUS[N.grau(E, x['id'])]}" + (', acordada em você' if x['id'] in ac else _calada(E, pid, x, ac)) + f"; quer {N._ou(p, x['nucleo_de'], 'quer', N.quer_diz(x['nucleo_de']))}" for x in N.pecas_de(E, pid)]
        return '\n'.join(L) if L else 'Nenhum núcleo, e nenhuma peça que tenha um.'
    it = I.get(i) or sys.exit(f'não há a coisa "{i}"'); nu = it.get('tipo') == 'nucleo'; k = N.chave_do(E, i); e = N.especie_de(k)
    if it.get('dono') != pid and it.get('onde') != _st().onde(E, pid) and (E['gente'].get(it.get('dono')) or {}).get('lugar') != p['lugar']: sys.exit('ele não está aqui')
    if not e: return f"{it['nome']}: vale pela categoria; não tem vontade nem poder." if nu else f"{it['nome']} não tem núcleo."
    d = NC[e]; w = lambda q, t: N._ou(p, k, q, t); cena = lambda t, x: f' ({TN.DA_CENA})' if e in t and N.sabe(p, k, x) else ''; L = [f"{it['nome']} [{i}] ({T.CATS[it['cat']]})", f"  o sinal: {d['sinal']}", f"  essência: {w('ess', N.essencia_de(k))} · quer: {w('quer', N.quer_diz(k))}", f"  faz: {w('ligado', d['ligado'])}{cena(TN.CENA_LIGADO, 'ligado')}", f"  chamado: {w('ativo', d['ativo'])}", f"  o que o desfaz: {w('ativo', d['resposta'])}"]
    if nu:
        c = max(3, min(7, it['cat'])); r = N._reg(E, i); falta = lambda q: f" (falta{'m' if TN.ESTUDA[c] - r[q] > 1 else ''} {TN.ESTUDA[c] - r[q]})" if r.get(q) else ''; L += [f"  humor: {humor_diz(E, i)}" + (' · calou: vale uma categoria a menos para obra' if r.get('cala') else ''), '  as portas:', f"    forjar: na obra, `nucleo={i}` (nunca se gasta sem ser dito)", "      três jeitos (assenta=): no-fogo, o destino dele é o da obra (a chance de o perder é a de ela cair: `oficio.py pede PEÇA CATEGORIA nucleo=ID` diz em número); frio (só com matéria de nome), 0% de o perder, o prazo da vontade cai a dois terços e um crítico tem 1 em 4 de o soltar; na-mao com=PESSOA (só com matéria de nome, ela de acordo e presente no último terço), 0% de o perder, prazo em dobro, e ferida grave nela se a peça sair abaixo da Épica", f"    vender: `oferece {i}`, 1 bloco. Loja não compra", f"    estudar: `olha` 1 bloco · `abre` {TN.ESTUDA[c]} blocos{falta('lido')}, contra {TN.ABRE_CD[c]} · `desfaz` {TN.ESTUDA[c]} blocos{falta('gasto')}, e ele acaba", f"    dar a um lugar: `da {i}`, {TN.LUGAR_BLOCOS} blocos: {w('quer', d['dado'] + '; em troca, ' + d['paga'])}", f"    devolver: `devolve {i}`: {w('quer', d['devolve'])}"]
        if it.get('dono') == pid and (oid := N.na_obra(E, i, fogo=True)): L.append(f"  no ferro da obra {oid}: ali os dias não contam")
        elif it.get('dono') == pid and not r.get('cala'): L.append(f"  na mochila há {_st().tantos(N.dias_mochila(E, i), 'dia', 'dias')} (aos {TN.BRUTO['noticia']} corre a notícia; aos {TN.BRUTO['cala']} ele cala)")
    else:
        v = N.vontade(E, i); P = N.prazo(E, i, v); q = N.quer_de(k); L += [f"  está {TN.GRAUS[v['grau']]}" + ('' if P is None else f"; o próximo passo da fome, no Dia {v['dia'] + P}" if v['grau'] < 3 and N.sabe(p, k, 'quer') else '') + (f"; {['', 'há um acordo entre vocês', 'ela escolheu o dono dela, e é você'][v.get('acordo', 0)]}" if v.get('acordo') else '')]
        if N.sabe(p, k, 'quer'): L.append(f"  atende-se assim: {TN.ALIMENTA.get(q) or TN.SOZINHO.get(q, '')}" + (f"; ou {TN.SOZINHO[q]}" if q in TN.ALIMENTA and q in TN.SOZINHO else '')); L.append(f"  com fome, cobra: {d['cobra']}. À beira, toma: {d['toma']}")
        cl = it.get('dono') == pid and i not in [x['id'] for x in N.acordados(E, pid)] and _calada(E, pid, it, [x['id'] for x in N.acordados(E, pid)])
        if cl: L.append('  ' + cl.lstrip(', '))
        if it['tipo'] == 'ferramenta': L.append(f"  na bancada: {w('ligado', d['ferr'])}{cena(TN.CENA_FERR, 'ligado')}")
    return '\n'.join(L)


def humor_diz(E, i): return TN.HUMOR[_N().humor_do(E, i)]['diz']


# ---------- a entrada
def efeitos_entrada(E):
    """os três da entrada: dois no dia, calados; o do rival, no dia do calendário"""
    import itens
    N = _N(); X = N._seg('ENTRADA_NUC')
    if not X: return []
    out = []; hoje = _dia(E); m, nv, ct, esp = X['sala']
    L = sorted(k for k, l in E['lugares'].items() if l.get('tipo') == 'sala' and str(l.get('masmorra')).startswith(m) and l.get('nivel') == nv and not any(x.get('onde') == k and x['tipo'] != 'nucleo' for x in _I(E).values()))
    if L:
        s = _st().sorte_fixa(E, 'nucleos|entrada|sala').choice(L); it = itens.item('nucleo', 3, f"núcleo {NC[esp]['nome']}", de=esp, onde=s, solto=True); nid = f"i{E['itens']['seq'] + 1:04d}"
        out.append(('entrada', [['item', 'nasce', it], _poe('nucleo/' + nid, dict(humor='dormindo', dia=hoje - 999, cala=True, lid=s))], '(segredo do Mestre) um núcleo calado, no fundo', s))
    for lid, e in X['certo'].items():
        if (E['lugares'].get(lid) or {}).get('bichos', {}).get(e, 0) >= 1:
            out.append(('entrada', [_poe('nucleos/certo', lid)] + (_nota(E, X['conta'], f"Um caçador diz que há uma {e} {_st().em(E, lid)} em que mosca nenhuma pousa", 1) if X['conta'] in E['lugares'] else []), '(segredo do Mestre) a que traz núcleo certo', lid))
    out.append(('entrada', [_poe('nucleos/rival', dict(dia=hoje + X['rival']['dia']))], '(segredo do Mestre) o núcleo que vem', None)); return out


def _entra_rival(E):
    x = _o(E).get('nucleos/rival'); hoje = _dia(E)
    if not isinstance(x, dict) or x.get('dia', hoje + 1) > hoje: return
    import itens
    N = _N(); X = N._seg('ENTRADA_NUC')['rival']
    if x.get('peca'):
        it = _I(E).get(x['peca']) or {}; q = it.get('dono')
        if q in E['gente']: _aplica(E, [_poe('nucleos/rival', dict(feito=hoje))] + _nota(E, E['gente'][q]['lugar'], f"Quem dorme na mesma pousada que {_nm(E, q)} acorda fraco. {_nm(E, q)} pergunta por um ferreiro que saiba arrancar", 3), '(segredo do Mestre) a pousada', onde=E['gente'][q]['lugar'], quem=[q])
        else: _aplica(E, [_poe('nucleos/rival', dict(feito=hoje))], '(segredo do Mestre) a peça sem dono')
        return
    L = sorted(k for k, p in E['gente'].items() if p.get('rival') and p['estado'] == 'vivo' and p['nivel'] >= X['nivel'] and p['lugar'] != X['fora'] and not any(n in p['nome'] for n in X['nunca']) and not p.get('tradicao')); rs = _st().sorte_fixa(E, 'nucleos|entrada|rival')
    if not L: _aplica(E, [_poe('nucleos/rival', dict(pulou=hoje))], '(segredo do Mestre) não há rival para o núcleo: pulado'); return
    q = rs.choice(L); p = E['gente'][q]; a = next((z for z in _I(E).values() if z.get('dono') == q and z.get('uso') == 'arma'), None); fam = (a or {}).get('familia') or 'espada'; nid = f"i{E['itens']['seq'] + 1:04d}"
    it = itens.item('arma', 3, f"{fam.capitalize()} de {p['nome']}, a que não esfria", dono=q, familia=fam, historia=[f"Dia {hoje}: forjada longe, com um núcleo, para {p['nome']}"]); it.update(nucleo_de=X['esp'], nucleo_cat=3, nucleo_essencia=N.essencia_de(X['esp']))
    ef = [['item', 'nasce', it]] + ([['item', a['id'], 'uso', 'poe', None]] if a else []) + [['item', nid, 'uso', 'poe', 'arma'], _poe('nucleos/rival', dict(dia=hoje + rs.randint(*X['sinal']), peca=nid)), _poe(f'peca/{nid}.vontade', dict(grau=2, dia=hoje, agrado=0, acordo=0, dono=q, h='desperto', pede=hoje, nao=True))] + N.desperta_ef(E, f'mundo/nasce/{nid}', N._vale('nasce').get(3, 0))
    _aplica(E, ef, '(segredo do Mestre) a peça do rival', onde=p['lugar'], quem=[q])


# ---------- o que a mesa vê
def mesa(E):
    if not G.vale(E): return []
    N = _N(); eu = _st().eu(E)
    if not eu: return []
    L = []; r = _o(E).get('nucleos/recado')
    if r and _dia(E) - r[0] <= 1: L.append(r[1])
    F = [x for x in N.pecas_de(E, eu) if N.grau(E, x['id']) in (1, 2, 3)]
    if F and not L: L.append('; '.join(f"{x['nome']} está {TN.GRAUS[N.grau(E, x['id'])]}" for x in F))
    if not L: return []
    t = 'Núcleos: ' + L[0]; b = t.encode()
    if len(b) > TN.MESA * 2: t = b[:TN.MESA * 2 - 3].decode('utf-8', 'ignore').rsplit(' ', 1)[0] + '…'
    return [t] if not r or _dia(E) - r[0] <= 1 else [t if len(b) <= TN.MESA else b[:TN.MESA - 3].decode('utf-8', 'ignore').rsplit(' ', 1)[0] + '…']


def so_mestre(E):
    if not G.vale(E): return []
    N = _N(); o = _o(E); L = []; t = o.get('despertar') or 0
    if t: L.append(f'o contador: {t} de 100')
    r = o.get('nucleos/recado'); S = N._seg('SONHO_MESTRE'); s = o.get('nucleos/sonho')
    if s and s[1] and _dia(E) - s[0] <= 1 and s[1][-1] in S: L.append('o sonho: ' + S[s[1][-1]])
    F = [f"{x['nome']} [{x['id']}] de {_nm(E, x.get('dono'))}: {TN.GRAUS[N.grau(E, x['id'])]}, quer {N.quer_de(x['nucleo_de'])}" for x in _I(E).values() if x.get('nucleo_de') and N.com_vontade(E, x) and N.grau(E, x['id'])]
    L += F[:6]; L += [f"fim de um núcleo no Dia {v['fim']['dia']}: {v['fim']['como']}, {_nm(E, v['fim']['quem'])}" for k, v in o.items() if k.startswith('nucleo/') and isinstance(v, dict) and v.get('fim')][:4]
    L += [f"{NC[e]['nome']} lhe deve, uma vez: {NC[e]['volta']} (`nucleos.py volta {e} \"...\"`)" for e, d in (o.get('nucleos/volta') or {}).items() if d != 'feito' and e in NC][:3]
    return ['Núcleos (só o Mestre): ' + ' · '.join(L)] if L else []


def retomar(E):
    if not G.vale(E): return []
    eu = _st().eu(E); N = _N(); L = [f"{x['nome']} [{x['id']}] {TN.GRAUS[N.grau(E, x['id'])]}" for x in N.pecas_de(E, eu)] if eu else []; L += [f"{x['nome']} [{x['id']}] na mochila" for x in N.soltos(E) if eu and x.get('dono') == eu]; return ['Núcleos: ' + '; '.join(L[:6])] if L else []


def mestre(E):
    N = _N(); o = _o(E); L = ['O CONTADOR: ' + str(o.get('despertar') or 0)] + [f'  {k}: {v:+g}' for k, v in (o.get('despertar/feitos') or {}).items()] + ['AS PEÇAS']
    L += [f"  {x['id']} {x['nome']} · {_nm(E, x.get('dono'))} · {x['nucleo_de']} · {TN.GRAUS[N.grau(E, x['id'])]} · quer {N.quer_de(x['nucleo_de'])} · prazo {N.prazo(E, x['id'])} · {N.vontade(E, x['id'])}" for x in _I(E).values() if x.get('nucleo_de') and N.com_vontade(E, x)] + ['OS SOLTOS']
    L += [f"  {x['id']} {x['nome']} · {x.get('dono') or x.get('onde')} · {N._reg(E, x['id'])}" for x in N.soltos(E)] + ['OS QUE CERTAMENTE TRAZEM (o próximo Épico de cada lugar)']
    L += [f'  {lid}: {b}' for lid, l in E['lugares'].items() for b, n in (l.get('bichos') or {}).items() if n >= 1 and N.especie_de(b) and (_st().especie(b) or {}).get('cat', 0) >= 3 and N.vem(E, lid, b)]
    return '\n'.join(L + ['OS LUGARES'] + [f'  {lid}: {no_lugar(E, lid)}' for lid in E['lugares'] if no_lugar(E, lid)])


def main(a=None):
    a = list(sys.argv[1:] if a is None else a); N = _N()
    if a[:1] in (['ajuda'], ['-h'], ['--help']): print(N.__doc__); return
    import estado
    E = estado.carrega(); G.carrega()
    if not G.vale(E): sys.exit('este mundo ainda não recebeu a etapa da variedade')
    G.registra(E); op = dict(x.split('=', 1) for x in a if '=' in x); a = [x for x in a if '=' not in x]; a = __import__('sombra').palavras('nucleos', a, op) if a else ['ver']; pid = op.get('quem') or estado.eu(E); c, r = a[0], a[1:]
    if c == 'mestre': print(mestre(E)); return
    if pid not in E['gente']: sys.exit(estado.falta_pessoa(pid))
    if c == 'ver': print(ver(E, pid, *r[:1])); return
    F = dict(olha=(olha, 1), abre=(abre, 1), desfaz=(lambda E, p, i: abre(E, p, i, True), 1), pergunta=(pergunta, 2), oferece=(oferece, 1), vende=(vende, 2), da=(dar, 1), devolve=(devolve, 1), arranca=(arranca, 1), acorda=(acorda, 1), alimenta=(alimenta, 1), usa=(usa, 1), jura=(jura, 2), quebrou=(lambda E, p, i: quebrou(E, i), 1), volta=(lambda E, p, e, *t: volta(E, e, ' '.join(t)), 2))
    if c not in F: sys.exit(f'comando desconhecido: "{c}" (python3 nucleos.py ajuda)')
    f, n = F[c]
    if len(r) < n: sys.exit('falta dizer do que (python3 nucleos.py ajuda)')
    t = G.primeiro('ato.tranca', E)
    if t: sys.exit(t)
    estado.sem_luta(E)
    if c == 'pergunta': r = [r[0], ' '.join(r[1:]).replace(' ', '-') if ' '.join(r[1:]).replace(' ', '-') in NC else ' '.join(r[1:])]
    import inspect
    try: inspect.signature(f).bind(E, pid, *r)
    except TypeError: sys.exit(f'sobrou palavra em "{c} {' '.join(r)}" (python3 nucleos.py ajuda). Nada mudou.')
    out = f(E, pid, *r); estado.grava(E); print(out)
