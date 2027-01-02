"""ramos_rua.py — (variedade, área 10, segunda leva) balcão (Fiança, Novidade), folha (Selo, Folha Rasgada), conta (Própria Conta, Conta Alheia) e jura (Jura Cobrada).
Carregado no fim de ramos.py: pendura os próprios pontos e traz COMANDOS. Não importa `ramos` no topo."""
import sys, copy, math

import estado
import ganchos as G
import tabelas_ramos as TR
import tabelas_ramos_rua as TU
import ramos_mundo as RM


def R():
    import ramos; return ramos


def L_():
    import luta; return luta


def hoje(E): return E['relogio']['dia']
def _g(E, pid): return E['gente'].get(pid) or {}
def _marca(E, pid): return _g(E, pid).get('marca') or {}
def _vivo(E, pid): return _g(E, pid).get('estado') == 'vivo'
def _nm(E, pid): return _g(E, pid).get('nome') or pid
def _oc(E, k, d=None): return R().le(E, k, d)
def _tenho(E, eu, k): return k in R()._lados(_g(E, eu))
def _nada(t): sys.exit(t.rstrip('.') + '. Nada mudou.')
def _tem(f, k): return R()._tem(f, k)
def _fundo(f): return R()._fundo(f)
def _anos(p): return p.get('idade') if isinstance(p.get('idade'), int) else 25


def _usos(E, pid): return dict((_marca(E, pid).get('ramo') or {}).get('usos') or {})


def _usos_ef(E, pid, ja=(), **kv):
    m = R().atual(E, pid, ja); u = dict(m.get('usos') or {}); u.update(kv); m['usos'] = u
    return R().poe_ramo(pid, m)


def _outro(E, eu, t, adulto=True, junto=True):
    q = R()._pessoa(E, eu, t)
    if q == eu: _nada('é com outra pessoa')
    if adulto and _anos(_g(E, q)) < 18: _nada(f'{_nm(E, q)} é criança')
    if junto and not R().aqui(E, eu, q): _nada(f'{_nm(E, q)} não está aqui')
    return q


def _gosta(E, pid, eu):
    import gente
    return gente.afeto(E, pid, eu)[0]


def _op(E, a, b):
    import gente
    return gente.opiniao(E, a, b)[0]


# ================= a Fiança =================
def c_fianca(E, eu, pos, op):
    R()._precisa(E, eu, 'fianca', sempre=pos[:1] == ['paga'])      # o que se deve paga-se dormindo ou acordado
    if not pos: _nada('uso: ramos.py fianca PESSOA | paga | lugar LUGAR')
    p = _g(E, eu)
    if pos[0] == 'paga': return _paga_fianca(E, eu, pos[1:])
    if pos[0] == 'lugar':
        if not R().remate(E, eu, 'fianca'): _nada('os lugares do seu nome são do remate')
        if len(pos) < 2: _nada('diga o lugar')
        t = R()._sem(' '.join(pos[1:]))
        lid = next((l for l, v in E['lugares'].items() if l == pos[1] or R()._sem(v.get('nome', '')) == t), None)
        if not lid or not E['lugares'][lid].get('pop'): _nada('não há esse povoado')
        L = list(_usos(E, eu).get('lugares') or [])
        if lid in L: _nada('o seu nome já vale lá')
        if len(L) >= 3: _nada('são três lugares, e já foram')
        R().ap(E, 'classe', [_usos_ef(E, eu, lugares=L + [lid])], f"o nome de {p['nome']} passa a valer num lugar", (eu,))
        return f"O seu nome vale +2 na fala em {E['lugares'][lid]['nome']}."
    q = _outro(E, eu, pos[0])
    ult = _usos(E, eu).get('fiou', -99)
    if hoje(E) - ult < 14: _nada(f'o nome se empresta a cada 14 dias: o próximo no Dia {ult + 14}')
    import gente
    ef = [R().poe(f'ramos/fianca/{q}', dict(de=eu, ate=hoje(E) + 14, dia=hoje(E))), _usos_ef(E, eu, fiou=hoje(E), fiado=q)] + gente.lembra(E, q, eu, 'me emprestou o nome', 1, ajudou=True)
    R().ap(E, 'variedade', ef, f"{p['nome']} empresta o nome a {_nm(E, q)}", (eu, q))
    return f"Por 14 dias o seu nome fala por {_nm(E, q)}. Se for preso, sumir ou morrer nesse prazo, você paga o que faltar em 28 dias."


def _paga_fianca(E, eu, pos):
    m = R().atual(E, eu); d = m.get('dev')
    if not d or d.get('lado') != 'fianca': _nada('não há fiança a pagar agora (o dever chega pela caixa)')
    falha = _oc(E, f'ramos/falhou/{eu}') or {}; q = d.get('quem'); valor = falha.get('valor', 30); p = _g(E, eu)
    if not q or not _vivo(E, q) or not R().aqui(E, eu, q): _nada(f"pague a {_nm(E, q)}, em pessoa: {estado.em(E, d['onde'])}" if q and _vivo(E, q) and d.get('onde') in E['lugares'] else 'quem cobra não está')
    if p.get('moedas', 0) < valor: _nada(f'faltam {valor - p.get("moedas", 0)} de prata (ou pague em serviço: ramos.py cumpre)')
    extra = [['pessoa', eu, 'moedas', 'soma', -valor], ['pessoa', q, 'moedas', 'soma', valor]]
    e2, L = RM.cumpre(E, eu, 'fianca', extra)
    R().ap(E, 'servico', extra + e2 + [R().poe(f'ramos/falhou/{eu}', None)], f"{p['nome']} paga pelo afiançado", (eu, q))
    return '\n'.join([f'Você paga {valor} de prata a {_nm(E, q)}.'] + L)


@G.em('fala.conta', 56)
def _fala_conta(E, pid, ouvinte, degrau, jeito):
    if not G.vale(E) or pid not in E['gente']: return []
    out = []; r = _oc(E, f'ramos/fianca/{pid}')
    if r and ouvinte in E['gente'] and r.get('ate', -1) >= hoje(E) and _vivo(E, r['de']) and _tenho(E, r['de'], 'fianca'):
        v = min(6, _op(E, ouvinte, r['de']) - _op(E, ouvinte, pid))
        if v > 0: out.append((v, f"o nome de {_nm(E, r['de'])} vale por ele"))
    if _tenho(E, pid, 'fianca') and R().remate(E, pid, 'fianca') and _g(E, pid).get('lugar') in (_usos(E, pid).get('lugares') or []): out.append((2, 'aqui o seu nome tem crédito'))
    if R().fecha(E, _g(E, pid), 'novidade') and degrau in ('grande', 'absurdo'): out.append((-4, 'sabem que o que ouve, você vende'))
    return out


@G.em('venda.recusa', 56)
def _venda(E, pid, iid, a_quem):
    if not G.vale(E) or pid not in E['gente'] or a_quem not in E['lugares'] or not R().fecha(E, _g(E, pid), 'fianca'): return None
    import materiais
    it = E['itens']['itens'].get(iid)
    if not it: return None
    v = materiais.vista(E, it)
    if materiais.cobra(v) and materiais.dose(v) > 0: return f"o seu lado não vende com defeito calado: {it['nome']} tem o da matéria"
    return None


# ================= a Novidade =================
def _fresca(E, lid, ja=()):
    import noticias
    return next(((d, n) for d, s, n in noticias.chegadas(E, lid) if hoje(E) - d <= 14), None)


def _nid(E, n): return next((k for k, v in (E['mundo'].get('noticias') or {}).items() if v is n or (v.get('texto') == n.get('texto') and v.get('dia') == n.get('dia'))), None)


def c_troca(E, eu, pos, op):
    R()._precisa(E, eu, 'novidade')
    if not pos: _nada('uso: ramos.py troca PESSOA')
    p = _g(E, eu); lid = p['lugar']; u = _usos(E, eu); h = hoje(E)
    q = _outro(E, eu, pos[0])
    x = _fresca(E, lid)
    if not x: _nada('você não ouviu nada fresco aqui nos últimos 14 dias')
    n = x[1]; nid = _nid(E, n); ja = list(u.get('vendidas') or [])
    if [q, nid] in ja: _nada(f'{_nm(E, q)} já ouviu essa de você')
    dever = (R().atual(E, eu).get('dev') or {}).get('lado') == 'novidade'
    val = min(TU.NOVIDADE_PRATA, _g(E, q).get('moedas', 0)) if h - u.get('vendeu', -99) >= TU.NOVIDADE_DIAS else 0
    if not val and not dever: _nada(f"prata por notícia, uma a cada {TU.NOVIDADE_DIAS} dias: a próxima no Dia {u.get('vendeu', -99) + TU.NOVIDADE_DIAS}" if h - u.get('vendeu', -99) < TU.NOVIDADE_DIAS else f'{_nm(E, q)} não tem prata para isso')
    extra = [['pessoa', q, 'moedas', 'soma', -val], ['pessoa', eu, 'moedas', 'soma', val]] if val else []
    e2, L = RM.cumpre(E, eu, 'novidade', extra) if dever else ([], [])
    m = [e for e in e2 if e[:3] == ['pessoa', eu, 'marca.ramo']]
    resto = [e for e in e2 if e not in m]
    kv = dict(vendidas=(ja + [[q, nid]])[-12:])
    if val: kv['vendeu'] = h
    R().ap(E, 'servico', extra + resto + [_usos_ef(E, eu, m, **kv)], f"{p['nome']} leva uma notícia a {_nm(E, q)}", (eu, q))
    return '\n'.join([(f"{_nm(E, q)} paga {val} de prata por: " if val else f"Você conta a {_nm(E, q)}: ") + f"\"{n['texto']}\"."] + L)


def c_novidade(E, eu, pos, op):
    R()._precisa(E, eu, 'novidade')
    if not pos or pos[0] not in ('solta', 'leva'): _nada('uso: ramos.py novidade solta TEXTO | leva LUGAR (para vender o que sabe: ramos.py troca PESSOA)')
    p = _g(E, eu); lid = p['lugar']; u = _usos(E, eu); h = hoje(E)
    import noticias
    if pos[0] == 'solta':
        if h - u.get('soltou', -999) < 56: _nada(f"uma a cada 56 dias: a próxima no Dia {u['soltou'] + 56}")
        t = ' '.join(pos[1:]).strip().strip('"')
        if not 8 <= len(t) <= 120: _nada('a notícia tem de 8 a 120 letras')
        if not E['lugares'][lid].get('pop'): _nada('num povoado')
        ef = noticias.nova(E, lid, t, 2, ('boato',))
        if not ef: _nada('daqui não corre notícia')
        R().ap(E, 'variedade', ef + [_usos_ef(E, eu, soltou=h)], f"{p['nome']} solta uma conversa", (eu,))
        return f"Soltou: \"{t}\". Vira notícia daqui, e corre como as outras."
    if not R().remate(E, eu, 'novidade'): _nada('levar a notícia na frente é do remate')
    if len(pos) < 2: _nada('a que lugar?')
    t = R()._sem(' '.join(pos[1:]))
    alvo = next((l for l, v in E['lugares'].items() if l == pos[1] or R()._sem(v.get('nome', '')) == t), None)
    if not alvo or not E['lugares'][alvo].get('pop'): _nada('não há esse povoado')
    if h - u.get('levou', -99) < 14: _nada(f"uma a cada 14 dias: a próxima no Dia {u['levou'] + 14}")
    x = next(((d, n) for d, s, n in noticias.chegadas(E, lid) if h - d <= 14 and alvo not in n.get('chegou', {})), None)
    if not x: _nada('não há notícia fresca daqui que lá ainda não saibam')
    nid = _nid(E, x[1]); n = dict(E['mundo']['noticias'][nid]); n['chegou'] = dict(n['chegou'], **{alvo: [h, 0]})
    R().ap(E, 'noticia', [['mundo', 'noticias', nid, 'poe', n]], 'uma notícia chega antes')
    R().ap(E, 'variedade', [_usos_ef(E, eu, levou=h)], f"{p['nome']} escolhe o que chega primeiro", (eu,))
    return f"\"{n['texto']}\" já se conta em {E['lugares'][alvo]['nome']}."


# ================= o Selo: a peça que dorme =================
def c_sela(E, eu, pos, op):
    R()._precisa(E, eu, 'selo')
    import materiais, essencias as ES
    p = _g(E, eu); d = R().atual(E, eu).get('dev') or {}; dever = d.get('lado') == 'selo'
    if not pos:
        if not dever: _nada('não há nada que lhe tenham trazido para calar (o dever chega pela caixa; no remate: ramos.py sela PEÇA)')
        if d.get('onde') in E['lugares'] and p['lugar'] != d['onde']: _nada(f"quem trouxe está {estado.em(E, d['onde'])}")
        if R()._passa(E, eu, 1, 'servico', 'guarda o que lhe trazem para calar') < 1: return 'Parou: nada feito.'
        e2, L = RM.cumpre(E, eu, 'selo')
        R().ap(E, 'servico', e2, f"{p['nome']} guarda o que não se quer ouvir", (eu,))
        return '\n'.join(['Guardado.'] + L)
    if not R().remate(E, eu, 'selo'): _nada('calar a essência de uma peça é do remate')
    it = R()._peca_minha(E, eu, pos[0])
    if materiais.da_peca(E, it['id']).get('muda'): _nada(f"{it['nome']} já está calada")
    if not ES.da_peca(materiais.vista(E, it)): _nada(f"{it['nome']} não tem essência para calar")
    if R()._passa(E, eu, 2, 'forjar', f"sela {it['nome']}") < 2: return 'Parou no meio: nada feito.'
    R().ap(E, 'forjar', [materiais.pe(it['id'], 'muda', True), R().poe(f"ramos/selou/{it['id']}", eu)], f"{p['nome']} sela {it['nome']}", (eu,))
    return f"{it['nome']} está calada: a essência dorme até `ramos.py soltar {it['id']}`."


def c_soltar(E, eu, pos, op):
    R()._precisa(E, eu, 'selo', sempre=True)      # abrir o que selou
    if not pos: _nada('uso: ramos.py soltar PEÇA')
    import materiais
    it = R()._peca_minha(E, eu, pos[0])
    if not _oc(E, f"ramos/selou/{it['id']}"): _nada('essa você não selou')
    R().ap(E, 'forjar', [materiais.pe(it['id'], 'muda', None), R().poe(f"ramos/selou/{it['id']}", None)], f"{_nm(E, eu)} abre {it['nome']}", (eu,))
    return f"{it['nome']} acordou."


# ================= a Própria Conta e a Conta Alheia =================
def c_compra(E, eu, pos, op):
    R()._precisa(E, eu, 'propria_conta')
    p = _g(E, eu)
    if pos and pos[0] in ('divida', 'dívida'):
        if not R().remate(E, eu, 'propria_conta'): _nada('comprar a dívida de outro é do remate')
        if len(pos) < 2: _nada('de quem?')
        q = _outro(E, eu, pos[1])
        v = _marca(E, q).get('divida') or _g(E, q).get('divida') or 0
        if not isinstance(v, int) or v <= 0: _nada(f'{_nm(E, q)} não tem dívida que se possa comprar')
        import gente
        ef = [['pessoa', q, 'marca.divida', 'poe', 0], ['pessoa', eu, 'marca.divida', 'poe', (_marca(E, eu).get('divida') or 0) + v]] + gente.lembra(E, q, eu, 'tomou a minha dívida para si', 3, ajudou=True)
        R().ap(E, 'servico', ef, f"{p['nome']} toma a dívida de {_nm(E, q)}", (eu, q))
        return f"A dívida de {_nm(E, q)} ({v}) agora é sua."
    if len(pos) < 2 or not pos[1].isdigit(): _nada('uso: ramos.py compra PESSOA PRATA | compra divida PESSOA')
    q = _outro(E, eu, pos[0]); n = int(pos[1])
    if n < 5: _nada('pagar o que não era seu começa em 5 de prata')
    if p.get('moedas', 0) < n: _nada(f'você tem {p.get("moedas", 0)} de prata')
    import gente
    fav, dito = R().favor_ef(E, eu, q, 'pagou o que eu devia')
    extra = [['pessoa', eu, 'moedas', 'soma', -n], ['pessoa', q, 'moedas', 'soma', n]] + fav
    e2, L = RM.cumpre(E, eu, 'propria_conta', extra)
    R().ap(E, 'servico', extra + e2, f"{p['nome']} paga a conta de {_nm(E, q)}", (eu, q))
    return '\n'.join([f"Você paga {n} de prata por {_nm(E, q)}."] + dito + L)


def c_contrato(E, eu, pos, op):
    R()._precisa(E, eu, 'conta_alheia')
    if not R().remate(E, eu, 'conta_alheia'): _nada('o contrato é do remate')
    if not pos: _nada('uso: ramos.py contrato PESSOA')
    q = _outro(E, eu, pos[0])
    if _gosta(E, q, eu) < 20: _nada(f'{_nm(E, q)} não gosta o bastante de você para assinar')
    u = _usos(E, eu); c = u.get('contrato')
    if c and c[1] >= hoje(E) and _vivo(E, c[0]): _nada(f'já há um contrato, com {_nm(E, c[0])}, até o Dia {c[1]}')
    R().ap(E, 'classe', [_usos_ef(E, eu, contrato=[q, hoje(E) + 364])], f"{_nm(E, q)} assina pagar por {_nm(E, eu)}", (eu, q))
    return f"{_nm(E, q)} paga por você até o Dia {hoje(E) + 364}, sabendo o que assina."


def _pagantes(E, eu):
    u = _usos(E, eu); ja = u.get('pagou') or {}; c = u.get('contrato'); c = c[0] if c and c[1] >= hoje(E) else None
    L = [(k, v['nome']) for k, v in sorted(E['gente'].items()) if k != eu and v.get('estado') == 'vivo' and not v.get('jogador') and _anos(v) >= 18
         and _gosta(E, k, eu) >= 20 and (k == c or hoje(E) - ja.get(k, -999) >= 91)]
    return sorted(L, key=lambda x: (x[0] != c, -_gosta(E, x[0], eu)))[:5]


def _conta_alvo(S, f, pagante=None):
    """o fôlego e a Mana voltam ao cheio, já; quem paga é o PV máximo, ou outra pessoa"""
    f['ramo']['usos']['pago'] = True; v = []
    if f.get('folmax') and f['fol'] < f['folmax']: v.append(f"{f['folmax'] - f['fol']} de fôlego"); f['fol'] = f['folmax']
    if f.get('mana_max') and f.get('mana', 0) < f['mana_max']: v.append(f"{f['mana_max'] - f['mana']} de Mana"); f['mana'] = f['mana_max']
    L_().diz(S, f"  volta a {f['nome']}: {' e '.join(v) or 'nada faltava'}" + (f" (quem paga: {pagante})" if pagante else ''))
    if _tem(f, 'propria_conta') and not pagante:
        pct = f['ramo'].get('preso', 0)
        if pct < TU.CONTA_MAX:
            n = math.ceil(f['pvmax'] * TU.CONTA_PCT / 100); f['ramo']['preso'] = pct + TU.CONTA_PCT
            f['ramo']['preso_pv'] = f['ramo'].get('preso_pv', 0) + n; f['pvmax'] -= n; f['pv'] = min(f['pv'], f['pvmax'])
            L_().diz(S, f"    o PV máximo de {f['nome']} cai {n} (agora {f['pvmax']}) até {1 if f['ramo'].get('fundo') == 'solto' else 7} noite{'' if f['ramo'].get('fundo') == 'solto' else 's'} em cama")


# ================= a Jura Cobrada =================
def _juras(E, pid): return copy.deepcopy((_marca(E, pid).get('ramo_tem') or {}).get('juras') or [])


def _juras_ef(E, pid, L):
    m = dict(_marca(E, pid).get('ramo_tem') or {}); m['juras'] = L
    return R().pm(pid, 'ramo_tem', m)


def _viva(j): return not j.get('fim')


def _diz_jura(E, i, j):
    t = f"{i}. {_nm(E, j['a'])} e {_nm(E, j['b'])}: " + ('paz entre os dois' if j['k'] == 'paz' else f"{_nm(E, j['a'])} não deixa {E['lugares'][j['lid']]['nome']}") + f" (até o Dia {j['ate']})"
    if j.get('q'): t += f" · QUEBRADA por {_nm(E, j['q'])}: " + ('cobrada' if j.get('cobrada') else f"cobre até o Dia {j['qd'] + 28}")
    return t


def c_jura(E, eu, pos, op):
    R()._precisa(E, eu, 'cobra_jura')
    p = _g(E, eu); L = _juras(E, eu); h = hoje(E)
    if not pos: return '\n'.join([_diz_jura(E, i + 1, j) for i, j in enumerate(L) if _viva(j)] or ['Nenhuma jura ouvida.'])
    if pos[0] == 'cobra':
        if len(pos) < 2 or not pos[1].isdigit() or not 1 <= int(pos[1]) <= len(L): _nada('uso: ramos.py jura cobra N')
        j = L[int(pos[1]) - 1]
        if not j.get('q') or not _viva(j) or j.get('cobrada'): _nada('essa não está quebrada por cobrar')
        q = j['q']; outro = j['b'] if q == j['a'] else j['a']
        if not R().aqui(E, eu, q): _nada(f"{_nm(E, q)} não está aqui" + (f" (está {estado.em(E, estado.onde(E, q))})" if _vivo(E, q) else ''))
        if R()._passa(E, eu, 1, 'servico', 'cobra a palavra em público') < 1: return 'Parou: nada feito.'
        j['cobrada'] = h
        import gente, noticias
        ef = [_juras_ef(E, eu, L)] + gente.lembra(E, q, eu, 'cobrou a minha palavra na frente dos outros', -2)
        if _vivo(E, outro): ef += gente.lembra(E, outro, q, 'quebrou a jura que me fez', -3) + gente.lembra(E, outro, eu, 'cobrou a jura que me deviam', 2, ajudou=True)
        ef += noticias.nova(E, _g(E, q)['lugar'], f"{_nm(E, q)} quebrou a palavra dada diante de {p['nome']}", 2, ('laço',), ja=ef)
        ef += RM.soma_ef(E, eu, {'provou_quebra': 1}, ef)
        R().ap(E, 'servico', ef, f"{p['nome']} cobra a jura de {_nm(E, q)}", (eu, q))
        return f"Na frente de quem está, você cobra: {_nm(E, q)} quebrou a palavra."
    if pos[0] == 'viu':      # SÓ O MESTRE: a cena viu a quebra
        if len(pos) < 3 or not pos[1].isdigit() or not 1 <= int(pos[1]) <= len(L): _nada('uso: ramos.py jura viu N PESSOA')
        j = L[int(pos[1]) - 1]; q = R()._pessoa(E, eu, pos[2])
        if q not in (j['a'], j['b']) or j.get('q') or not _viva(j): _nada('não é quem jurou, ou já quebrou')
        j.update(q=q, qd=h)
        R().ap(E, 'mestre', [_juras_ef(E, eu, L)], '(segredo do Mestre) a jura quebrou', (eu,))
        RM.recado(E, [f"{_nm(E, q)} quebrou a jura ({estado.em(E, estado.onde(E, q))}): cobre até o Dia {h + 28}."])
        return 'SÓ O MESTRE: anotado.'
    if len(pos) < 2 or pos[-1] not in ('paz', 'fica'): _nada('uso: ramos.py jura A,B paz|fica (ou: jura cobra N)')
    nomes = [x.strip() for x in ' '.join(pos[:-1]).split(',') if x.strip()]
    if len(nomes) != 2: _nada('são duas pessoas, separadas por vírgula')
    a, b = _outro(E, eu, nomes[0]), _outro(E, eu, nomes[1])
    if a == b: _nada('são duas pessoas diferentes')
    if sum(1 for j in L if _viva(j)) >= 3: _nada('você já guarda três juras vivas')
    if R()._passa(E, eu, 1, 'servico', 'ouve uma jura') < 1: return 'Parou: nada feito.'
    L = [j for j in _juras(E, eu) if _viva(j)]
    L.append(dict(a=a, b=b, k=pos[-1], lid=_g(E, a)['lugar'], dia=h, ate=h + (91 if pos[-1] == 'fica' else 364)))
    extra = [_juras_ef(E, eu, L)]
    e2, L2 = RM.cumpre(E, eu, 'cobra_jura', extra)
    R().ap(E, 'servico', extra + e2, f"{_nm(E, a)} e {_nm(E, b)} juram diante de {p['nome']}", (eu, a, b))
    return '\n'.join([f"Ouvida: {_diz_jura(E, len(L), L[-1])}."] + L2)


# ================= a virada: o que este módulo faz uma vez por dia =================
def _virada(E):
    eu = estado.eu(E)
    if not eu or not _vivo(E, eu): return
    h = hoje(E)
    if _oc(E, 'ramos/vira_rua') == h: return
    RM._ap(E, 'variedade', [R().poe('ramos/vira_rua', h)], 'o dia dos lados da rua', [eu])
    _conta_virada(E, eu)
    # as noites em cama soltam o PV preso
    u = _usos(E, eu); preso = [x for x in (_marca(E, eu).get('pv_preso') or []) if x.get('por') == 'propria_conta']
    if preso and u.get('noites', 0) >= (1 if R().solto(E, eu, 'propria_conta') else 7):
        resto = [x for x in _marca(E, eu)['pv_preso'] if x.get('por') != 'propria_conta']
        RM._ap(E, 'variedade', [R().pm(eu, 'pv_preso', resto or None), _usos_ef(E, eu, noites=0, pct=0)], 'o corpo se refaz', [eu]); RM.recado(E, [('Uma noite' if R().solto(E, eu, 'propria_conta') else 'Sete noites') + ' em cama: o PV máximo voltou ao que era.'])
    # o afeto não passa de 40 de quem é da Conta Alheia
    if R().fecha(E, _g(E, eu), 'conta_alheia'):
        ef = [['pessoa', k, f'afeto.{eu}', 'soma', dict(a=40 - _gosta(E, k, eu), r=0)] for k, v in E['gente'].items() if v.get('estado') == 'vivo' and not v.get('jogador') and _gosta(E, k, eu) > 40]
        if ef: RM._ap(E, 'variedade', ef, 'ninguém se chega mais que isso', [eu])
    # o cansaço de quem pagou
    for k, ate in sorted((_oc(E, 'ramos/cansa') or {}).items()):
        if ate >= h and _vivo(E, k):
            c = (_g(E, k).get('corpo') or {}).get('cansaco', 0)
            if c < 3: RM._ap(E, 'variedade', [['pessoa', k, 'cansaco', 'soma', 3 - c]], 'o cansaço de quem pagou', [k])
    # o afiançado que falhou
    r_ = u.get('fiado')
    if r_ and _tenho(E, eu, 'fianca'):
        rec = _oc(E, f'ramos/fianca/{r_}')
        if rec and rec.get('de') == eu and rec.get('ate', -1) >= h and (not _vivo(E, r_) or estado.preso_ou_sumido(E, r_) or any(_marca(E, r_).get(x) for x in ('cativo', 'cela', 'detido'))):
            valor = min(60, 20 + 2 * (_g(E, r_).get('nivel') or 1))
            RM._ap(E, 'variedade', [R().poe(f'ramos/falhou/{eu}', dict(quem=r_, valor=valor, dia=h)), R().poe(f'ramos/fianca/{r_}', None)], 'o afiançado falhou', [eu])
            RM.recado(E, [f"{_nm(E, r_)}, por quem você falou, falhou: a conta vem para você ({valor} de prata, ou serviço)."])
    # as juras
    L = _juras(E, eu)
    if L:
        antes = copy.deepcopy(L); avisos = []
        for j in L:
            if j.get('fim'): continue
            if not j.get('q'):
                if j['k'] == 'fica' and _vivo(E, j['a']) and _g(E, j['a']).get('lugar') != j['lid']:
                    j.update(q=j['a'], qd=h); avisos.append(f"{_nm(E, j['a'])} deixou {E['lugares'][j['lid']]['nome']}, e tinha jurado ficar (agora {estado.em(E, estado.onde(E, j['a']))}). Cobre até o Dia {h + 28}.")
                elif h > j['ate']: j['fim'] = h
            elif not j.get('cobrada') and h > j['qd'] + 28:
                j['fim'] = h
                ef = RM.quebra_ef(E, eu, 'cobra_jura', 'você deixou sem cobrar uma palavra quebrada')
                if ef: RM._ap(E, 'classe', ef, 'a jura ficou sem cobrar', [eu])
            elif j.get('cobrada') and h > j['cobrada'] + 28 and (j.get('usada') or not R().remate(E, eu, 'cobra_jura')): j['fim'] = h
            if not _vivo(E, j['a']) or not _vivo(E, j['b']): j['fim'] = h
        if L != antes: RM._ap(E, 'variedade', [_juras_ef(E, eu, L)], 'as juras andam', [eu])
        RM.recado(E, avisos)


_vira0 = RM.vira
def _vira(E):
    r = _vira0(E)
    try: _virada(E)
    except SystemExit as x: RM._ap.n += 1; RM._ap.ultimo = str(x.code)
    return r
RM.vira = _vira

# ================= o que o jogador faz e o mundo conta (os contadores do FEZ; os nomes são os de tabelas_ramos_mundo.FEZ) =================
def _soma(E, eu, **inc):
    if inc: RM._ap(E, 'variedade', RM.soma_ef(E, eu, inc), 'o que o jeito dele conta', [eu])


def _conta_virada(E, eu):
    """guardou_estranho: uma peça sua com essência que ele não usa. E o motivo do Selo, para o relógio do dever"""
    import materiais, essencias as ES
    m = _marca(E, eu)
    if not (m.get('ramo_conta') or {}).get('guardou_estranho'):
        uso = {it['id'] for v in estado.pecas(E, eu).values() for it in (v if isinstance(v, list) else [v]) if it}
        if any(it.get('dono') == eu and i not in uso and it.get('cat', 0) >= 1 and ES.da_peca(materiais.vista(E, it)) for i, it in E['itens']['itens'].items()): _soma(E, eu, guardou_estranho=1)
    lid = _g(E, eu)['lugar']
    if E['lugares'].get(lid, {}).get('pop') and _oc(E, 'ramos/rua_em') != lid: RM._ap(E, 'variedade', [R().poe('ramos/rua_em', lid)], 'onde ele esteve', [eu])
    falha = _oc(E, f'ramos/falhou/{eu}')
    if falha and _tenho(E, eu, 'fianca'):      # o motivo do dever da Fiança: quem cobra, enquanto a conta não é paga
        L = [q for q in RM._perto_gente(E, eu, 2, ('mercador', 'nobre', 'senhor', 'taverneiro')) if q != falha['quem']] or [q for q in RM._perto_gente(E, eu, 1) if q != falha['quem']]
        if L: RM._ap(E, 'variedade', [R().poe(f'ramos/motivo/{eu}/fianca', [hoje(E), L[0], f"{_nm(E, L[0])} cobra o que {_nm(E, falha['quem'])} deixou: {falha['valor']} de prata ou serviço"])], 'a conta do afiançado', [eu])
    if _tenho(E, eu, 'selo'):
        dono = {}
        for i, it in sorted(E['itens']['itens'].items()):
            if it.get('dono') and it.get('cat', 0) >= 1: dono.setdefault(it['dono'], []).append(it)
        for q in RM._perto_gente(E, eu, 0):
            x = next((it for it in dono.get(q, []) if ES.da_peca(materiais.vista(E, it))), None)
            if x:
                RM._ap(E, 'variedade', [R().poe(f'ramos/motivo/{eu}/selo', [hoje(E), q, f"{_nm(E, q)} traz {x['nome']} e quer que ela se cale"])], 'há o que calar', [eu]); break


@G.em('missao.fim', 56)
def _missao(E, mid, pid, ja):
    """promessa_cara: a missão bem paga, cumprida"""
    if not G.vale(E) or pid != estado.eu(E) or ((E['mundo'].get('missoes') or {}).get(mid) or {}).get('paga', 0) < TU.PROMESSA_CARA: return []
    return RM.soma_ef(E, pid, {'promessa_cara': 1}, ja)


@G.em('viagem.chega', 56)
def _chega(E, pid):
    """noticia_levada: chegar com o que o lugar novo ainda não ouviu"""
    if not G.vale(E) or pid != estado.eu(E): return []
    de = _oc(E, 'ramos/rua_em'); lid = _g(E, pid)['lugar']
    if de and de != lid and any(hoje(E) - n.get('dia', -99) <= 14 and de in n.get('chegou', {}) and lid not in n.get('chegou', {}) for n in (E['mundo'].get('noticias') or {}).values()): _soma(E, pid, noticia_levada=1)
    return []


# ================= a luta =================
@G.em('ficha.gente', 56)
def _ficha(E, p, F):
    if not G.vale(E) or not F.get('ramo'): return
    pid = F.get('id') or R().pid_de(E, p)
    if pid not in E['gente']: return
    r = F['ramo']; ks = (r.get('k'), r.get('par2')); u = _usos(E, pid)
    if 'folha_rasgada' in ks and u.get('folha') == hoje(E): r['usos']['folha'] = True
    if 'propria_conta' in ks: r['preso'] = u.get('pct', 0) if any(x.get('por') == 'propria_conta' for x in (_marca(E, pid).get('pv_preso') or [])) else 0
    if 'conta_alheia' in ks and _g(E, pid).get('jogador'): r['pagantes'] = [list(x) for x in _pagantes(E, pid)]
    if 'cobra_jura' in ks:
        r['quebraram'] = [[i, _nm(E, j['q'])] for i, j in enumerate(_juras(E, pid)) if _viva(j) and j.get('q') and not j.get('usada')]


def _vistos(S): return S.get('ramo', {}).get('vistos') or []


@G.em('luta.lancou', 5)      # antes do elementos_var, que lê o S['_lanca'] e o tira
def _lancou(S, f, k, alvo):
    forcado = S.get('_lanca', {}).get('fonte') is None and S.get('_lanca', {}).get('forcado')
    if not S.get('ramo_ha'):      # quem ainda não é de lado nenhum também anda o caminho da Folha
        if forcado and S.get('mundo'): S.setdefault('ramo', {}).setdefault('sangrou', {})[f['nome']] = True
        return
    rm = S.setdefault('ramo', {})
    if S.get('_lanca', {}).get('fonte') is None:
        rm.setdefault('vistos', []).append([k, f['nome'], f['lado']])
        if S.get('_lanca', {}).get('forcado'): rm.setdefault('sangrou', {})[f['nome']] = True      # o lance que saiu torto (no osso, ou sem a mão certa)


@G.em('luta.vai_lancar', 56)
def _vai_lancar(S, f, k, alvo):
    if not S.get('ramo_ha'): return None
    rm = S.get('ramo') or {}; import magia
    s = (rm.get('selado') or {}).get(k)
    if s and S['r'] <= s[0]: return f"o selo de {s[1]} segura {magia.nome(k)}"
    if not f.get('ramo'): return None
    if _tem(f, 'selo') and f['ramo'].get('fundo') != 'solto' and f.get('mana', 0) < magia.custo(f, k): return 'quem é do Selo não lança no osso'
    if _tem(f, 'folha_rasgada') and f['ramo'].get('fundo') != 'solto' and _longo(k): return 'quem é da Folha Rasgada não canaliza feitiço longo'
    return None


def _longo(k):
    import magia, tabelas as T, tabelas_magia as TM
    return bool(TM.FEITICOS[k].get('longo', TM.LONGO.get(T.FEITICOS[k]['grau'])))


@G.em('luta.selados', 56)
def _selados(S, f):
    rm = S.get('ramo') or {} if S.get('ramo_ha') else {}
    return [k for k, s in (rm.get('selado') or {}).items() if S['r'] <= s[0]]


@G.em('luta.feitico_ordem', 56)
def _feitico_ordem(S, f, k, alvo): return _vai_lancar(S, f, k, alvo) if S.get('ramo_ha') else None


def _selavel(S, f):
    """o último feitiço do outro lado que ainda não está selado"""
    rm = S.get('ramo') or {}
    for k, quem, lado in reversed(_vistos(S)):
        if lado != f['lado'] and not (rm.get('selado') or {}).get(k): return k
    return None


def _sela(S, f, k):
    import magia
    f['ramo']['usos']['selou'] = True; S.setdefault('ramo', {}).setdefault('selado', {})[k] = [S['r'] + 1, f['nome']]
    L_().diz(S, f"  {f['nome']} SELA {magia.nome(k)}: até o fim da rodada {S['r'] + 1}, ninguém lança")


@G.em('luta.turno', 56)
def _turno(S, f):
    """quem não é comandado sela sozinho, sem gastar a vez"""
    if not S.get('ramo_ha') or not f.get('ramo') or f.get('controla'): return
    if _tem(f, 'selo') and not f['ramo']['usos'].get('selou') and (k := _selavel(S, f)): _sela(S, f, k)
    if _tem(f, 'cobra_jura') and _fundo(f) and (q := _quebrou_aqui(S, f)): _cobra(S, f, q[0][1], q[0][0])


def _cobra(S, f, nome, i):
    f['ramo']['usos'].setdefault('cobradas', []).append(str(i)); S.setdefault('ramo', {}).setdefault('cobrados', {})[nome] = S['r'] + 1
    L_().diz(S, f"  {f['nome']} cobra a jura de {nome}: −{TU.COBRA_PENA['acerto']} no acerto e na Defesa até o fim da rodada {S['r'] + 1}")


_ALVO = ('dano', 'poe', 'area', 'medo', 'empurra'); _PROPRIO = ('cura', 'escudo', 'bencao', 'amparo', 'guarda')


def _arrancavel(S, f):
    """(k, de quem) do último feitiço visto, e que ele consegue pagar em dobro"""
    import magia, tabelas_magia as TM, tabelas as T
    if f.get('mana') is None: return None
    for k, quem, lado in reversed(_vistos(S)):
        if quem == f['nome']: continue
        if TM.FEITICOS[k]['tipo'] not in _ALVO + _PROPRIO or T.FEITICOS[k]['grau'] >= magia.GRAU5 or _longo(k): return None
        return (k, quem) if f['mana'] >= 2 * magia.custo(f, k) else None
    return None


def _quebrou_aqui(S, f):
    return [(i, n) for i, n in (f['ramo'].get('quebraram') or []) if any(o['nome'] == n and o['estado'] == 'pe' and o is not f for o in S['L']) and str(i) not in (f['ramo']['usos'].get('cobradas') or [])]


def _pagante(f, nome):
    s = R()._sem(nome.strip())
    L = f['ramo'].get('pagantes') or []
    x = [p for p in L if R()._sem(p[1]) == s] or [p for p in L if R()._sem(p[1]).startswith(s)]
    return x[0] if len(x) == 1 else None


@G.em('luta.ordem', 37)
def _ordem(S, f, txt):
    t = ' '.join(txt.split()); s = R()._sem(t)
    import magia
    if s == 'selar' or s.startswith('selar '):
        if not _tem(f, 'selo'): sys.exit(f"selar é de quem é do Selo, e {f['nome']} não é. Nada mudou.")
        k = _selavel(S, f)
        if s.startswith('selar '):
            quer = R()._sem(t[6:]); k = next((x for x, q, l in reversed(_vistos(S)) if R()._sem(magia.nome(x)) == quer), None)
        if not k: sys.exit('só se sela feitiço que já saiu nesta luta. Nada mudou.')
        if f['ramo']['usos'].get('selou'): sys.exit('um selo por luta: já foi. Nada mudou.')
        _sela(S, f, k)
        return f"{f['nome']} sela {magia.nome(k)} (sem gastar ação): ninguém lança até o fim da rodada {S['r'] + 1}"
    if s in ('arrancar o feitico', 'arrancar'):
        if not _tem(f, 'folha_rasgada'): sys.exit(f"arrancar o feitiço é de quem é da Folha Rasgada, e {f['nome']} não é. Nada mudou.")
        if f['ramo']['usos'].get('folha'): sys.exit('uma vez ao dia: já foi. Nada mudou.')
        if not _arrancavel(S, f): sys.exit('não há feitiço visto que se possa arrancar, ou falta o dobro da Mana. Nada mudou.')
        return R()._ordem_poe(S, f, ('rua', 'folha'), 'arrancar o feitiço')
    if s == 'pago eu':
        if not _tem(f, 'propria_conta'): sys.exit(f"pago eu é de quem é da Própria Conta, e {f['nome']} não é. Nada mudou.")
        if f['ramo']['usos'].get('pago'): sys.exit('uma vez por luta: já foi. Nada mudou.')
        _conta_alvo(S, f)
        return f"{f['nome']}: pago eu (sem gastar ação): fôlego e Mana cheios"
    if s.startswith('paga '):
        if not _tem(f, 'conta_alheia'): return None
        if f['ramo']['usos'].get('pago'): sys.exit('uma vez por luta: já foi. Nada mudou.')
        x = _pagante(f, t[5:])
        if not x: sys.exit('essa pessoa não paga por você' + (': podem pagar ' + ', '.join(p[1] for p in f['ramo'].get('pagantes') or []) if f['ramo'].get('pagantes') else ': ninguém gosta de você o bastante') + '. Nada mudou.')
        f['ramo']['pagou_por'] = x[0]
        _conta_alvo(S, f, x[1])
        return f"{x[1]} paga por {f['nome']} (7 dias de cansaço): fôlego e Mana cheios"
    if s.startswith('cobrar a jura de '):
        if not (_tem(f, 'cobra_jura') and _fundo(f)): sys.exit('cobrar a jura na luta é do remate da Jura Cobrada. Nada mudou.')
        o = R()._acha_na_luta(S, t[17:])
        x = o and next((i for i, n in _quebrou_aqui(S, f) if n == o['nome']), None)
        if x is None: sys.exit('essa pessoa não tem jura quebrada que se cobre aqui. Nada mudou.')
        _cobra(S, f, o['nome'], x)
        return f"{f['nome']} cobra a jura de {o['nome']} (sem gastar ação)"
    return None


@G.em('luta.acao', 56)
def _acao(S, f, ac):
    if not ac or ac[0] != 'rua' or not S.get('ramo_ha') or not f.get('ramo') or ac[1] != 'folha': return False
    L = L_(); import magia
    rm = S.setdefault('ramo', {}); po = S['ordens'].get(f['nome'])
    if po and list(po.get('ac') or []) == list(ac):
        if po.get('antes'): S['ordens'][f['nome']] = po['antes']
        else: S['ordens'].pop(f['nome'])
    x = _arrancavel(S, f)
    if not x or f['ramo']['usos'].get('folha'): L.diz(S, f"  {f['nome']} não acha o feitiço"); return True
    k, quem = x; import tabelas_magia as TM
    f['ramo']['usos']['folha'] = True; rm['folhou'] = True
    inim = L.inimigos(S, f)
    o = next((y for y in inim if y['nome'] == quem), None) or (min(inim, key=lambda y: L.dist(f, y)) if inim else None)
    alvo = f if TM.FEITICOS[k]['tipo'] in _PROPRIO else o
    if alvo is None: return True
    if L.D.d(4) == 1:
        outros = [y for y in S['L'] if y['estado'] == 'pe' and y is not alvo and y is not f] or [f]
        alvo = min(outros, key=lambda y: L.dist(alvo, y)); L.diz(S, f"  a folha de {f['nome']} escapa: vai em {alvo['nome']}")
    custo = magia.custo(f, k)
    L.diz(S, f"  {f['nome']} ARRANCA {magia.nome(k)} de {quem} (o dobro da Mana)")
    d = L.por_nome(S, quem)
    if _fundo(f) and d and d['lado'] != f['lado'] and d['estado'] == 'pe':      # o remate: o arrancado fica de boca aberta
        d['atordoado'] = max(d['atordoado'], TU.FOLHA_TIRA); L.diz(S, f"    {quem} fica com a boca vazia: perde o turno seguinte")
    antes = f['mana']
    magia.lanca(S, f, k, alvo=alvo['nome'], casa=alvo['x'] if TM.FEITICOS[k]['tipo'] == 'area' else None)
    if f['mana'] > antes - 2 * custo: f['mana'] = max(0, antes - 2 * custo)
    return True


@G.em('luta.fixo', 56)
def _fixo(S, f, qual, w=None, alvo=None):
    if not S.get('ramo_ha') or qual not in ('acerto', 'defesa'): return 0
    c = (S.get('ramo') or {}).get('cobrados') or {}
    return -TU.COBRA_PENA[qual] if c.get(f['nome'], -1) >= S['r'] else 0


@G.em('luta.opcoes', 56)
def _opcoes(S, f):
    if not f.get('ramo'): return []
    import magia
    ops = []; u = f['ramo']['usos']; k0 = f['ramo']['k']
    def op(nome, ordem, faz, preco='1 ação'): ops.append(dict(k=f'ramo/{k0}', nome=nome, ordem=ordem, faz=faz, preco=preco, pode=True, porque=''))
    if _tem(f, 'selo') and not u.get('selou') and (k := _selavel(S, f)): op('selar', 'selar', f'ninguém lança {magia.nome(k)} por 2 rodadas', 'sem gastar ação')
    if _tem(f, 'folha_rasgada') and not u.get('folha') and (x := _arrancavel(S, f)): op('arrancar o feitiço', 'arrancar o feitiço', f'lança {magia.nome(x[0])}, pelo dobro da Mana (1 em 4 erra o alvo)')
    if _tem(f, 'propria_conta') and not u.get('pago'): op('pago eu', 'pago eu', 'fôlego e Mana cheios; PV máximo −5% até 7 noites em cama', 'sem gastar ação')
    if _tem(f, 'conta_alheia') and not u.get('pago') and f['ramo'].get('pagantes'):
        n = f['ramo']['pagantes'][0][1]; op('paga outro', f'paga {n}', f'fôlego e Mana cheios; {n} fica 7 dias com cansaço', 'sem gastar ação')
    if _tem(f, 'cobra_jura') and _fundo(f) and (q := _quebrou_aqui(S, f)): op('cobrar a jura', f'cobrar a jura de {q[0][1]}', 'quem quebrou perde 1 no acerto e na Defesa por 2 rodadas', 'sem gastar ação')
    return ops


def _gastou(f): return f.get('fol', 0) < f.get('folmax', 0) // 3 or bool(f.get('mana_max') and f.get('mana', 0) < f['mana_max'] // 3)


@G.em('luta.decide', 49)
def _decide(S, f, pagou):
    if not S.get('ramo_ha') or not f.get('ramo') or pagou: return None
    u = f['ramo']['usos']
    if (_tem(f, 'propria_conta') or _tem(f, 'conta_alheia')) and not u.get('pago') and _gastou(f):
        if _tem(f, 'propria_conta'): _conta_alvo(S, f)
        else:
            a = next((o for o in S['L'] if o['estado'] == 'pe' and o['lado'] == f['lado'] and o is not f), None)
            if a: a['fol'] = max(0, a.get('fol', 0) - 3); _conta_alvo(S, f, a['nome'])
    if _tem(f, 'folha_rasgada') and not u.get('folha') and _arrancavel(S, f): return ('rua', 'folha')
    return None


@G.em('luta.ato', 56)
def _ato(S, f, ac):
    if not ac or ac[0] != 'rua': return None
    return {'folha': ('arranca um feitiço', 'arrancam um feitiço')}.get(ac[1])


@G.em('luta.linha', 56)
def _linha(S, f):
    if not S.get('ramo_ha'): return []
    return ['com a jura cobrada'] if (S.get('ramo') or {}).get('cobrados', {}).get(f['nome'], -1) >= S.get('r', 0) else []


@G.em('luta.depois', 56)
def _depois(E, S):
    if not G.vale(E): return []
    eu = estado.eu(E); L = []
    rm = S.get('ramo') or {}
    for f in S.get('L', []):
        pid = f.get('id')
        if not pid or pid not in E['gente'] or not _vivo(E, pid): continue
        r = f.get('ramo') or {}; u = r.get('usos') or {}; ef = []
        if pid == eu:
            inc = {}
            if f.get('estado') == 'pe':
                meus = [o for o in S['L'] if o['lado'] == f['lado'] and o is not f]
                if (rm.get('sangrou') or {}).get(f['nome']): inc['errou_e_viveu'] = 1
                if meus and all(o['estado'] != 'pe' for o in meus) and f.get('pv', 0) * 2 < f.get('pvmax', 0): inc['pagou_podia'] = 1
                if any(o['estado'] in ('caido', 'morto') for o in meus) and f.get('pv', 0) >= f.get('pvmax', 1): inc['pagaram'] = 1
                if S.get('duelo') and S.get('fim') == f['lado']: inc['provou_quebra'] = 1
            ef += RM.soma_ef(E, pid, inc)
        if r:
            ks = (r.get('k'), r.get('par2')); novos = {}
            if 'folha_rasgada' in ks and u.get('folha'): novos['folha'] = hoje(E)
            if 'propria_conta' in ks and r.get('preso_pv'):
                lista = list(_marca(E, pid).get('pv_preso') or []) + [dict(q=r['preso_pv'], ate=999999, por='propria_conta')]
                ef.append(R().pm(pid, 'pv_preso', lista)); novos.update(pct=r['preso'], noites=0)
                sobra = _g(E, pid).get('pv', 0) - (estado.pv_max(_g(E, pid)) - r['preso_pv'])
                if sobra > 0: ef.append(['pessoa', pid, 'pv', 'soma', -sobra])
            if 'conta_alheia' in ks and r.get('pagou_por'):
                q = r['pagou_por']; pg = dict(_usos(E, pid).get('pagou') or {}); pg[q] = hoje(E); novos['pagou'] = pg
                c = dict(_oc(E, 'ramos/cansa') or {}); c[q] = hoje(E) + 7; ef.append(R().poe('ramos/cansa', c))
                L.append(f"{_nm(E, q)} vai passar 7 dias de cansaço por sua conta.")
            if novos: ef.append(_usos_ef(E, pid, ef, **novos))
            if 'cobra_jura' in ks and u.get('cobradas'):
                J = _juras(E, pid)
                for i in u['cobradas']:
                    if int(i) < len(J): J[int(i)]['usada'] = True
                ef.append(_juras_ef(E, pid, J))
        if ef: RM._ap(E, 'variedade', ef, 'o que a luta deixa no lado', [pid])
    # a paz jurada que a luta quebrou
    if eu and _tenho(E, eu, 'cobra_jura'):
        J = _juras(E, eu); mudou = False
        porid = {f.get('id'): f for f in S.get('L', []) if f.get('id')}
        for j in J:
            a, b = porid.get(j['a']), porid.get(j['b'])
            if not a or not b or j['k'] != 'paz' or j.get('q') or j.get('fim') or a['lado'] == b['lado']: continue
            q = j['b'] if a.get('agressor') == b['nome'] else j['a'] if b.get('agressor') == a['nome'] else None
            if not q: continue
            j.update(q=q, qd=hoje(E)); mudou = True
            L.append(f"{_nm(E, q)} quebrou a paz jurada diante de você: cobre até o Dia {hoje(E) + 28}.")
        if mudou: RM._ap(E, 'variedade', [_juras_ef(E, eu, J)], 'a paz quebrada', [eu])
    return L


@G.em('bloco', 56)
def _bloco(E, pid, esforco, dorme):
    """uma noite em cama conta para soltar o PV preso (uma por dia)"""
    if not G.vale(E) or dorme != 'cama' or pid != estado.eu(E) or not _vivo(E, pid): return []
    u = _usos(E, pid)
    if not any(x.get('por') == 'propria_conta' for x in (_marca(E, pid).get('pv_preso') or [])) or u.get('noite_d') == hoje(E): return []
    return [_usos_ef(E, pid, noites=u.get('noites', 0) + 1, noite_d=hoje(E))]


COMANDOS = dict(fianca=c_fianca, troca=c_troca, novidade=c_novidade, sela=c_sela, soltar=c_soltar, compra=c_compra, contrato=c_contrato, jura=c_jura)
