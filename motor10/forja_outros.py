#!/usr/bin/env python3
"""forja_outros.py — MOTOR 10, A ETAPA DA VARIEDADE, ÁREA 4 (parte 3): os outros ofícios (§6) e o mundo com as mesmas mãos (§8).
Dados: tabelas_forja_outros.py. Importado por forja_alta.py, que é dono do `main`, da `virada` e das telas; daqui saem efeitos e linhas.

    forja_alta.py faz COISA [IID | PESSOA...] mat=MATÉRIA [conta]        flechas · gole · bainha · avesso · tambor (com `conta`, só mostra o custo e a chance)
    forja_alta.py faz tregua PESSOA... mat=MATÉRIA [sim]                 a panela de trégua (sem o sim, só mostra)
    forja_alta.py manda PESSOA COISA [IID] mat=MATÉRIA [prazo=já|dele] [olho=fica|deixa] [marca=sua|dele|duas] [sim]      (sem o sim, só mostra o preço, o prazo e a chance)
    forja_alta.py manda PESSOA busca                                      pega o que ficou pronto, ou o que era seu na mão de um artesão que morreu: no lugar do trato, esteja ele lá ou não
    forja_alta.py manda PESSOA desiste [sim]                              desfaz a encomenda: a entrada fica com ele (sem o sim, diz o que volta)
    forja_alta.py da COISA PESSOA [mat=MATÉRIA]                          flechas · gole · tambor
    forja_alta.py abre gole de ESSÊNCIA | rio | enterrar                 beber fora da luta; o que fazer das borras do jarro
    forja_alta.py quebra                                                  quebra a trégua (a comida cobra)
"""
import copy, math, sys
import ganchos as G, estado, essencias, oficio, materiais as M
import tabelas as TB, tabelas_essencias as TE, tabelas_materiais as TM, tabelas_oficio as TO, tabelas_mundo as TW
import tabelas_forja_outros as T


# ---------- o registro oculto e o miúdo ----------
def oc(E): return (E.get('mundo') or {}).get('oculto') or {}
def poe(k, v): return ['mundo', 'oculto', k, 'poe', v]
def pm(E, iid): return copy.deepcopy(oc(E).get(f'peca/{iid}') or {})
def miudo(p): return copy.deepcopy((p.get('marca') or {}).get('oo') or {})


def _poe_miudo(pid, m):
    m = {k: v for k, v in m.items() if v and not (isinstance(v, dict) and not any(v.values()))}
    return ['pessoa', pid, 'marca.oo', 'poe', m or None]


def _registros(E, pref): return [(k, v) for k, v in sorted(oc(E).items()) if k.startswith(pref) and isinstance(v, dict)]
def _nome(E, pid): return E['gente'][pid]['nome']
def _bem(E, pid, k): return estado.nome_bem(k, E['gente'].get(pid))
def _mat(k): return TM.MATERIAL[k.partition(':')[0]]
def _cat(k): return min(5, _mat(k)['cat'])
def nivel(k): return max(1, min(2, essencias.nivel(_cat(k))))


def mao(E, pid, of):
    p = E['gente'][pid]
    return max(oficio.mao(p, of), oficio.mao(p, 'coleta')) if of == 'forja' else oficio.mao(p, of)


def blocos(k_coisa, cat):
    import tabelas_magia_mundo as W
    B = W.blocos_gravar(cat)
    return max(1, B // 2) if k_coisa == 'flechas' else B


def conta(E, pid, cat, of, lid):
    """a conta do teste desta pessoa nesta coisa: a MESMA para dizer a chance e para rolar"""
    c = oficio.conta(E, pid, cat, of, lid)
    extra = mao(E, pid, of) - oficio.mao(E['gente'][pid], of)
    if extra: c['mais'] += extra; c['soma'] += extra; c['mao_do_mato'] = extra
    c['acerta'], c['pouco'], c['perde'] = oficio.chances(c['soma'], c['contra'])
    return c


def _mai(t): return t[:1].upper() + t[1:]


def _pct(x): return f'{round(100 * x)}%'


def _le(a):
    op = dict(x.split('=', 1) for x in a if '=' in x); r = [x for x in a if '=' not in x]
    conta_ = 'conta' in r or 'so_conta' in r
    return op, [x for x in r if x not in ('conta', 'so_conta')], conta_


def _materia(E, pid, op, k):
    txt = op.get('mat') or sys.exit('falta dizer a matéria: mat=MATÉRIA. Nada mudou.')
    L = [b for b in M.qual(E, pid, txt) if b.partition(':')[0] in TM.MATERIAL]
    if not L: sys.exit(T.RECUSA_MAT)
    b = L[0]; m = _mat(b); d = T.OUTROS[k]
    if d['base'] and m['base'] not in d['base'] and not (k == 'gole' and m['essencia'] == 'sangue'):
        sys.exit(f"{_bem(E, pid, b)} não serve para {d['nome']} (pede {' ou '.join(d['base'])}). Nada mudou.")
    return b


def _iid(E, pid, r, tipos):
    meus = {i: it for i, it in E['itens']['itens'].items() if it.get('dono') == pid and it.get('tipo') in tipos}
    if r and r[0] in meus: return r[0]
    t = M.raso(' '.join(r))
    L = [i for i, it in meus.items() if t and t in M.raso(it.get('nome', ''))]
    if len(L) == 1: return L[0]
    sys.exit('diga qual peça sua (o código dela): ' + (', '.join(f"{i} {it['nome']}" for i, it in meus.items()) or 'você não tem peça que sirva') + '. Nada mudou.')


def _inteira(it): return (it.get('dur') or [1])[0] > 0


def _serve(E, pid, k, b, iid, mud=None):
    """a essência pega? Devolve o porquê de não pegar, ou None"""
    ess = _mat(b)['essencia']; it = E['itens']['itens'].get(iid) if iid else None
    if it is not None:
        if not _inteira(it): return f"{it['nome']} está quebrada"
        r = pm(E, iid); import forja_alta
        if (oid := forja_alta.na_forja(E, iid)): return f"{it['nome']} está quebrada no fogo, na obra {oid}"
        if r.get('luto', 0) > E['relogio']['dia']: return f"{it['nome']} está de luto até o Dia {r['luto']}"
        if r.get('com') not in (None, mud): return forja_alta.ocupada_nao(E, iid).replace(' Nada mudou.', '').rstrip('.')
        if k == 'avesso':
            if r.get('mao2'): return f"{it['nome']} já tem segunda mão"
            if it.get('materia_de') not in TM.MATERIAL: return f"não pega: só em peça feita de matéria de nome"
            if not any(TE.OPOSTA.get(e) == ess for e, _n, _d in essencias.da_peca(it)): return f"não pega: o forro tem de ser da essência oposta à de {it['nome']}"
        if k == 'bainha':
            if r.get('bainha'): return f"{it['nome']} já tem bainha que fala"
            if any(e == ess for e, _n, _d in essencias.da_peca(it)): return f"não pega: a bainha pede essência diferente da de {it['nome']}"
    if k == 'tambor' and not _mat(b).get('tira'): return f'{_bem(E, pid, b)} não é pele de um bicho só'
    return None


def _custo(E, pid, k, b, mania=None):
    cat = _cat(b); d = {b: 2 if mania == 'ponto' else 1}
    for base, n in T.OUTROS[k]['comum'].items():
        chave = base if base in ('comida', 'lenha') else f"{base}:{0 if k == 'tambor' else min(2, cat)}"
        d[chave] = d.get(chave, 0) + n + (1 if mania == 'retalho' and base not in ('comida', 'lenha') else 0)
    return d


def _falta(E, pid, d):
    carga = E['gente'][pid].get('carga') or {}
    L = [f"{n - carga.get(k, 0)} de {_bem(E, pid, k)}" for k, n in d.items() if carga.get(k, 0) < n]
    return ', '.join(L)


def _tira(pid, d): return [['pessoa', pid, 'carga.' + k, 'soma', -n] for k, n in d.items()]
def _diz_custo(E, pid, d): return ', '.join(f'{n} de {_bem(E, pid, k)}' for k, n in d.items())


def ressaca_vale():
    """a ressaca só cobra quando o gole rende: com as vestes (a essência de roupa que protege) no jogo"""
    return estado.da_etapa('vestes') is not None


def _gole_diz(): return f'Amanhã, a ressaca: {T.RESSACA} em coragem e em resistência' if ressaca_vale() else T.GOLE_HOJE
def _regra(k): return T.OUTROS[k]['regra'] + (f'. {_gole_diz()}' if k == 'gole' else '')


def _quanto(k, b):
    if k == 'gole': return 1 if _cat(b) >= 3 else T.OUTROS[k]['rende']
    return T.OUTROS[k].get('rende', 1)


def _cabe(p, k, q):
    m = miudo(p)
    if k == 'flechas' and sum((m.get('flechas') or {}).values()) + q > T.LIMITE['flechas']: return f"não cabem: no máximo {T.LIMITE['flechas']} flechas de nome"
    if k == 'gole' and sum((m.get('gole') or {}).values()) + q > T.LIMITE['gole']: return f"não cabem: no máximo {T.LIMITE['gole']} goles guardados"
    if k == 'tambor' and m.get('tambor'): return 'você já leva um tambor'
    return None


def _entrega(E, pid, k, b, iid, n, por, dia, m=None):
    """os efeitos que a coisa pronta deixa: no miúdo de quem recebe, ou na peça"""
    ess = _mat(b)['essencia']
    if k == 'avesso': return [poe(f'peca/{iid}.mao2', dict(k='avesso', ess=ess, op=True, mat=b, cat=_cat(b), por=por, dia=dia, n=n))]
    if k == 'bainha': return [poe(f'peca/{iid}.bainha', dict(ess=ess, n=n, mat=b, por=por, dia=dia))]
    m = miudo(E['gente'][pid]) if m is None else m
    if k == 'flechas': ch = f'{b}'; m.setdefault('flechas', {})[ch] = m.get('flechas', {}).get(ch, 0) + _quanto(k, b)
    elif k == 'gole': ch = f'{ess}:{n}'; m.setdefault('gole', {})[ch] = m.get('gole', {}).get(ch, 0) + _quanto(k, b); m.setdefault('borra', {})[ess] = m.get('borra', {}).get(ess, 0) + 1
    elif k == 'tambor': m['tambor'] = dict(esp=_mat(b)['tira']['de'], cat=_cat(b), mat=b)
    return [_poe_miudo(pid, m)]


# ---------- faz: abrir a obra ----------
def c_faz(E, a):
    op, r, so = _le(a); pid = op.pop('quem', None) or estado.eu(E)
    if not r or r[0] not in T.OUTROS: sys.exit(f"faz o quê? {', '.join(T.OUTROS)}: `faz COISA [IID | PESSOA...] mat=MATÉRIA [conta]` (com `conta`, só mostra o custo e a chance; a trégua só se faz com `sim`). Nada mudou.")
    k = r[0]; r = r[1:]; d = T.OUTROS[k]
    p = estado.presente(E, pid, 'trabalhar'); lid = p['lugar']
    if k == 'tregua': return _panela(E, pid, [x for x in r if x != 'sim'], op, so or 'sim' not in r)
    b = _materia(E, pid, op, k); n = nivel(b); of = d['of']; cat = _cat(b)
    iid = _iid(E, pid, r, ('armadura',) if k == 'avesso' else ('arma',)) if k in ('avesso', 'bainha') else None
    for nao in (_serve(E, pid, k, b, iid), _cabe(p, k, _quanto(k, b))):
        if nao: sys.exit(nao + '. Nada mudou.')
    if mao(E, pid, of) < T.MAO_NIVEL[n]: sys.exit(f"isto pede mão {T.MAO_NIVEL[n]} de {of}, e a sua é {mao(E, pid, of)}. Nada mudou.")
    if (nao := __import__('forja_alta').ocupada_nao(E, iid)): sys.exit(nao)      # uma peça, uma obra
    custo = _custo(E, pid, k, b); B = blocos(k, cat); c = conta(E, pid, cat, of, lid)
    diz = (f"{_mai(d['nome'])}: {_regra(k)}.\nGasta {_diz_custo(E, pid, custo)}; {estado.tantos(B, 'bloco')} de obra.\n"
           f"Chance: {_pct(c['acerta'])} sai como se quer; {_pct(c['pouco'])} sai no nível 1 (no que já é de nível 1: perde a obra, volta metade da matéria); {_pct(c['perde'])} perde a matéria"
           + (' e a peça perde até 5 de durabilidade' if iid else '') + '.')
    if so: return diz
    if (f := _falta(E, pid, custo)): sys.exit(f'falta {f}. Nada mudou.')
    if oficio.banca_dele(E, pid, lid, of) is None and k != 'flechas': sys.exit(f"{E['lugares'][lid]['nome']} não tem {'botica' if of == 'alquimia' else 'oficina'}. Nada mudou.")
    if oficio.obras_de(E, pid): sys.exit('há uma obra aberta: feche-a ou largue-a (`oficio.py larga ID`) antes. Nada mudou.')
    reg = dict(quem=pid, lugar=lid, tipo='outro', oo=k, nome=d['nome'], oficio=of, cat=cat, blocos=0, pede=B, materia=custo, nucleo=None, op=dict(b=b, n=n), **({'item': iid} if iid else {}), **({'sem_banca': True} if k == 'flechas' else {}))
    if (nao := G.primeiro('obra.recusa', E, pid, reg)): sys.exit(nao.rstrip('.') + '. Nada mudou.')
    estado.aplica(E, oficio.evento_de(of, 'outro'), _tira(pid, custo) + [['obra', 'abre', reg]], onde=lid, quem=[pid], texto=f"{p['nome']} começa {d['nome']}")
    oid = sorted(oficio.obras_de(E, pid))[-1]
    return diz + f'\nA obra {oid} está aberta: `python3 oficio.py continua {oid}`.'


def remata(E, o, fecha=False):
    """o teste das obras desta parte (chamado por forja_alta.oo_remata). Aplica o evento e devolve {fim, item, rolagem, texto}"""
    pid = o['quem']; p = E['gente'][pid]; k = o['oo']; d = T.OUTROS[k]; b = o['op']['b']; n = o['op']['n']; of = o['oficio']; cat = o['cat']; iid = o.get('item'); lid = o['lugar']
    it = E['itens']['itens'].get(iid) if iid else None
    if iid and (not it or it.get('dono') != pid): sys.exit('a peça desta obra mudou de mão ou saiu do Livro: ela não fecha (largue-a com `larga`)')
    c = conta(E, pid, cat, of, lid)
    import teste
    r = teste.rola(E, o['nome'], 'Afinidade', c['contra'], mais=c['mais'], quem=pid, **oficio._bonus_lei(p, c), **({'dom': c['oculto']} if c['oculto'] else {}))
    margem = r['total'] - r['contra']; oficio._faixa_do_dom(r, c, margem); ef = [['obra', o['id'], 'fecha']]; dia = E['relogio']['dia']
    if margem >= 0 or (margem > -TO.POR_POUCO and n > 1 and k not in ('avesso', 'tambor')):
        fim = 'acertou' if margem >= 0 else 'abaixo'; nn = n if margem >= 0 else 1
        ef += _entrega(E, pid, k, b, iid, nn, pid, dia)
        txt = f"Saiu: {d['nome']}, de {_bem(E, pid, b)}, nível {nn}." + ('' if margem >= 0 else ' Errou por pouco: saiu um nível abaixo.')
        if k == 'gole': txt += f' Ficou 1 borra no jarro: {_borra_diz()}.'
    elif margem > -TO.POR_POUCO:
        volta = math.ceil(o['materia'].get(b, 1) / 2); fim = 'perdeu'; ef.append(['pessoa', pid, 'carga.' + b, 'soma', volta])
        txt = f"Não saiu: voltam {volta} de {_bem(E, pid, b)}; o resto se perdeu."
    else:
        fim = 'perdeu'; txt = f"Não saiu, e a matéria se foi: {_diz_custo(E, pid, o['materia'])}."
        if it:
            tira = min(5, max(0, it['dur'][0] - 1))
            if tira: ef.append(['item', iid, 'dur', 'soma', -tira]); txt += f" {it['nome']} perdeu {tira} de durabilidade."
    estado.aplica(E, oficio.evento_de(of, 'outro'), ef, onde=lid, quem=[pid], texto=f"{p['nome']} fecha {d['nome']}: {'sai' if fim != 'perdeu' else 'se perde'}")
    return dict(fim=fim, item=iid if fim != 'perdeu' else None, rolagem=r, texto=teste.diz(E, r) + '\n' + txt)


@G.em('obra.recusa', 42)
def _recusa(E, pid, o):
    if o.get('tipo') != 'outro' or o.get('oo') not in T.OUTROS or not o.get('item'): return None
    it = E['itens']['itens'].get(o['item'])
    if not it or it.get('dono') != pid: return 'a peça desta obra mudou de mão ou saiu do Livro: a obra não anda (largue-a com `larga`)'
    if not _inteira(it): return f"{it['nome']} está quebrada: a obra não anda"
    if pm(E, o['item']).get('com'): return f"{it['nome']} está na mão de outro: a obra não anda"
    return None


# ---------- a panela de trégua ----------
def _gente_aqui(E, pid, txt):
    lid = E['gente'][pid]['lugar']; t = M.raso(txt)
    for k, q in E['gente'].items():
        if k != pid and q['estado'] == 'vivo' and q['lugar'] == lid and (k == txt or M.raso(q['nome']) == t): return k
    sys.exit(f'não há "{txt}" aqui. Nada mudou.')


def _veneno(cat): return .10 + .05 * cat      # o que a comida da trégua cobra de quem a quebra, em parte do PV cheio


def _panela(E, pid, r, op, so):
    d = T.OUTROS['tregua']; p = E['gente'][pid]; lid = p['lugar']
    quem = [_gente_aqui(E, pid, x) for x in r]
    if not quem: sys.exit('quem come da panela com você? `faz tregua PESSOA... mat=MATÉRIA [sim]`. Nada mudou.')
    if len(quem) > 7: sys.exit('a panela dá para 8, contando você. Nada mudou.')
    b = _materia(E, pid, op, 'tregua')
    if _mat(b)['essencia'] not in T.TREGUA_ESS: sys.exit(f"{_bem(E, pid, b)} não serve: a panela pede matéria de {', '.join(T.TREGUA_ESS)}. Nada mudou.")
    custo = _custo(E, pid, 'tregua', b); import gente
    raiva = [(x, y) for x in quem for y in [pid] + quem if x != y and gente.opiniao(E, x, y)[0] <= T.TREGUA_RAIVA]
    nao = ('Não come: ' + '; '.join(f"{_nome(E, x)}, que não senta com {'você' if y == pid else _nome(E, y)} (opinião {gente.opiniao(E, x, y)[0]})".replace('-', '−') for x, y in raiva)) if raiva else ''
    diz = f"{_mai(d['nome'])}: {d['regra']}. Quem quebrar (`forja_alta.py quebra`) perde {100 * _veneno(_cat(b)):.0f}% do PV cheio para o veneno da comida (nunca mata), e o nome vai na notícia. Gasta {_diz_custo(E, pid, custo)} e 1 bloco."
    if so: return diz + (f'\n{nao}.' if nao else '\nPara fazer: o mesmo, com `sim` no fim.')
    if nao: sys.exit(f'{nao}. A panela não se faz com quem não come. Nada mudou.')
    if (f := _falta(E, pid, custo)): sys.exit(f'falta {f}. Nada mudou.')
    import ato
    estado.aplica(E, 'consumo', _tira(pid, custo), onde=lid, quem=[pid], texto=f"{p['nome']} cozinha uma panela para dois lados")
    ato.passa(E, pid, 1, 'comer', texto=f"{p['nome']} e os outros comem da mesma panela", esforco='leve')
    if E['gente'][pid]['estado'] != 'vivo': return f"{_nome(E, pid)} morreu no meio disto."
    n = 1 + max([int(k.split('/')[1]) for k, _ in _registros(E, 'tregua/')], default=0); todos = [pid] + quem
    estado.aplica(E, 'comer', [poe(f'tregua/{n}', dict(lid=lid, quem=todos, cat=_cat(b), ate=E['relogio']['dia'] + 1))], onde=lid, quem=todos, texto=f"trégua de panela entre {', '.join(_nome(E, x) for x in todos)}")
    return diz + f"\nComeram: {', '.join(_nome(E, x) for x in todos)}. Vale até a próxima alvorada."


def _tregua_de(E, pid):
    return [(k, v) for k, v in _registros(E, 'tregua/') if pid in (v.get('quem') or []) and E['relogio']['dia'] < v.get('ate', 0)]


def _presos(E, C):
    """(o lado que perde gente, [(quem fica de fora, com quem comeu)], os que restam desse lado): quem comeu da panela com alguém do lado do personagem (ou do lado A) não entra contra ele"""
    eu = estado.eu(E); ident = lambda x: (eu if x.get('id') == 'eu' else x.get('id')) if isinstance(x, dict) else None
    meu = 'B' if any(ident(x) == eu for x in C.get('B') or []) else 'A'; outro = 'A' if meu == 'B' else 'B'; mesas = [v.get('quem') or [] for _k, v in _registros(E, 'tregua/') if E['relogio']['dia'] < v.get('ate', 0)]
    aqui = [i for x in C.get(meu) or [] if (i := ident(x)) in E['gente']]; fora = []; resta = []
    for y in C.get(outro) or []:
        i = ident(y); com = next((x for x in aqui if any(x in q and i in q for q in mesas)), None) if i in E['gente'] else None
        fora.append((i, com)) if com else resta.append(y)
    return outro, fora, resta


def tregua_nega(E, C):
    """a luta que o cenário C pede só abriria entre gente que comeu da mesma panela? O porquê, ou None"""
    if not G.vale(E): return None
    _, fora, resta = _presos(E, C)
    if not fora or resta: return None
    y, x = fora[0]; perde = _veneno(max(v.get('cat', 1) for _k, v in _tregua_de(E, x))); return f"{_nome(E, x)} e {_nome(E, y)} comeram da mesma panela: até a alvorada ninguém fere primeiro (`python3 forja_alta.py quebra` quebra, e a comida cobra {100 * perde:.0f}% do PV cheio). Nada mudou."


def tregua_fora(E, C):
    """(o cenário sem quem comeu da panela com o outro lado, a linha que diz quem ficou de fora)"""
    if not G.vale(E): return C, ''
    lado, fora, resta = _presos(E, C)
    if not fora or not resta: return C, ''
    return dict(C, **{lado: resta}), 'De fora desta luta, pela panela de trégua: ' + ', '.join(f"{_nome(E, y)} (comeu com {_nome(E, x)})" for y, x in fora) + '.'


def c_quebra(E, a):
    op, _r, _so = _le(a); pid = op.get('quem') or estado.eu(E); p = estado.presente(E, pid, 'quebrar a trégua')
    L = _tregua_de(E, pid)
    if not L: sys.exit('você não está em trégua nenhuma. Nada mudou.')
    cat = max(v.get('cat', 1) for _k, v in L); lid = p['lugar']
    tira = max(0, min(p['pv'] - 1, math.ceil(_veneno(cat) * estado.pv_max(p))))
    ef = [poe(k, dict(v, ate=0, quebrou=pid)) for k, v in L] + ([['pessoa', pid, 'pv', 'soma', -tira]] if tira else [])
    import noticias
    ef += noticias.nova(E, lid, f"{p['nome']} quebrou a trégua da panela", peso=2, ja=ef, quem=pid)
    estado.aplica(E, 'comer', ef, onde=lid, quem=[pid], texto=f"{p['nome']} quebra a trégua: a comida cobra {tira} de PV")
    return f"A trégua acabou. A comida cobra o veneno: -{tira} de PV. A notícia sai com o seu nome. Se a luta abrir agora, o Mestre decide se o outro lado é pego de surpresa."


# ---------- beber, borra, dar ----------
def corpo_gole(E, pid):
    """a voz de empréstimo que esta pessoa tem agora: [(essência, nível)] (só a do dia)"""
    b = miudo(E['gente'].get(pid) or {}).get('bebeu')
    return [(b['ess'], b['n'])] if isinstance(b, dict) and b.get('dia') == E['relogio']['dia'] else []


def _acha_gole(g, txt):
    t = M.raso(txt).replace('gole de ', '').replace('gole ', '')
    L = sorted((k for k, q in g.items() if q > 0 and M.raso(k.split(':')[0]) == t), key=lambda k: -int(k.split(':')[1]))
    return L[0] if L else None


def c_abre(E, a):
    op, r, _so = _le(a); pid = op.get('quem') or estado.eu(E); p = estado.presente(E, pid, 'mexer nisso'); m = miudo(p); lid = p['lugar']; t = M.raso(' '.join(r))
    if t in ('rio', 'enterrar'):
        bo = {e: q for e, q in (m.get('borra') or {}).items() if q > 0}
        if not bo: sys.exit('você não tem borra no jarro. Nada mudou.')
        if t == 'rio' and not M._lugar_tem(E, lid, 'rio'): sys.exit(f"{E['lugares'][lid]['nome']} não tem rio. Nada mudou.")
        m.pop('borra'); ef = [_poe_miudo(pid, m)]
        if t == 'rio':
            seq = 1 + max([int(k.split('/')[1]) for k, _ in _registros(E, 'borra/')], default=0)
            ef += [poe(f'borra/{seq + i}', dict(lid=lid, ess=e, dia=E['relogio']['dia'])) for i, e in enumerate(sorted(bo))]
            estado.aplica(E, 'consumo', ef, onde=lid, quem=[pid], texto=f"{p['nome']} despeja a borra no rio")
            return 'A borra foi no rio, de graça. O que o rio leva chega a alguém.'
        import ato
        ato.passa(E, pid, 1, 'trabalhar', texto=f"{p['nome']} enterra a borra fora da vila", esforco='leve')
        if E['gente'][pid]['estado'] != 'vivo': return f"{_nome(E, pid)} morreu no meio disto."
        estado.aplica(E, 'consumo', ef, onde=lid, quem=[pid], texto=f"{p['nome']} enterra a borra")
        return 'Enterrada: 1 bloco, e acabou mesmo.'
    ch = _acha_gole(m.get('gole') or {}, ' '.join(r))
    if not ch: sys.exit('abrir o quê? `abre gole de ESSÊNCIA` (dos que você leva) · `abre rio` · `abre enterrar`. Nada mudou.')
    ess, n = ch.split(':'); n = int(n)
    m['gole'][ch] -= 1; m['gole'] = {x: q for x, q in m['gole'].items() if q > 0}
    import ato
    ato.passa(E, pid, 1, 'beber', texto=f"{p['nome']} bebe o gole emprestado", esforco='leve')
    if E['gente'][pid]['estado'] != 'vivo': return f"{_nome(E, pid)} morreu no meio disto."
    m.update(bebeu=dict(ess=ess, n=n, dia=E['relogio']['dia'], bloco=E['relogio']['bloco']))
    if ressaca_vale(): m['ressaca'] = E['relogio']['dia'] + 1
    estado.aplica(E, 'beber', [_poe_miudo(pid, m)], onde=estado.onde(E, pid), quem=[pid], texto=f"{p['nome']} bebe um gole de {ess}")
    return f"Bebido: o corpo tem {ess} (nível {n}) na próxima luta de hoje. {_gole_diz()}."


def c_da(E, a):
    op, r, _so = _le(a); pid = op.get('quem') or estado.eu(E); p = estado.presente(E, pid, 'dar')
    if len(r) < 2: sys.exit('dar o quê, a quem? `da flechas|gole|tambor PESSOA [mat=MATÉRIA]`. Nada mudou.')
    k = r[0]; q = _gente_aqui(E, pid, ' '.join(r[1:])); m = miudo(p); mq = miudo(E['gente'][q])
    if k not in ('flechas', 'gole', 'tambor') or not m.get(k): sys.exit(f'você não tem {k} para dar. Nada mudou.')
    if k == 'tambor':
        if mq.get('tambor'): sys.exit(f'{_nome(E, q)} já leva um tambor. Nada mudou.')
        mq['tambor'] = m.pop('tambor')
    else:
        txt = M.raso(op.get('mat') or '')
        chs = [c for c in sorted(m[k]) if not txt or txt in (M.raso(c.split(':')[0]), M.raso(_bem(E, pid, c)) if k == 'flechas' else '')]
        if not chs: sys.exit('dessa você não tem. Nada mudou.')
        c = chs[0]; cabe = T.LIMITE[k] - sum((mq.get(k) or {}).values()); vai = min(m[k][c], cabe)
        if vai <= 0: sys.exit(f'{_nome(E, q)} não leva mais disso. Nada mudou.')
        mq.setdefault(k, {})[c] = mq.get(k, {}).get(c, 0) + vai; m[k][c] -= vai; m[k] = {x: n for x, n in m[k].items() if n > 0}
    estado.aplica(E, 'consumo', [_poe_miudo(pid, m), _poe_miudo(q, mq)], onde=p['lugar'], quem=[pid, q], texto=f"{p['nome']} dá {k} a {_nome(E, q)}")
    return f"{_nome(E, q)} agora leva o que você deu."


# ---------- mandar fazer ----------
def mania(E, pid):
    import tabelas_segredo
    fixa = (getattr(tabelas_segredo, 'OFICIOS', None) or {}).get('MANIA_FIXA') or {}
    return fixa.get(pid) or estado.sorte_fixa(E, f'forja_alta|mania|{pid}').choice(sorted(T.MANIA))


def pedidos(E, de=None, por=None, vivos=True):
    return [(k, v) for k, v in _registros(E, 'pedido/') if (de is None or v.get('de') == de) and (por is None or v.get('a') == por) and (not vivos or v.get('fim') not in ('entregue', 'levado', 'roubado'))]


def preco(E, a_pid, k, b, prazo, marca):
    of = T.OUTROS[k]['of']; sal = TW.SALARIO[TO.jornal_grau(mao(E, a_pid, of))]
    return max(1, math.ceil(blocos(k, _cat(b)) * sal * T.PRAZO[prazo][2] * T.MARCA[marca]))


def _mod_pedido(man, prazo, olho, pago_em_prata=True):
    soma = T.PRAZO[prazo][0] + T.OLHO[olho]
    if olho == 'deixa' and not (man == 'troca' and not pago_em_prata): soma += T.MANIA[man][2]
    return soma


def c_manda(E, a):
    op, r, so = _le(a); pid = op.pop('quem', None) or estado.eu(E); p = estado.presente(E, pid, 'encomendar')
    if len(r) < 2: sys.exit('`manda PESSOA COISA [IID] mat=MATÉRIA [prazo=já|dele] [olho=fica|deixa] [marca=sua|dele|duas] [sim]` (sem o `sim`, só mostra o preço e a chance), ou `manda PESSOA busca|desiste`. Nada mudou.')
    if r[1] == 'busca': return _busca(E, pid, _de_quem(E, pid, r[0]))
    if r[1] == 'desiste': return _desiste(E, pid, r[0], 'sim' in r[2:] and not so)
    q = _gente_aqui(E, pid, r[0]); k = r[1]; so = so or 'sim' not in r[2:]; r = [x for x in r[2:] if x != 'sim']; lid = p['lugar']
    if k not in T.OUTROS or not T.OUTROS[k]['of']: sys.exit(f"mandar fazer o quê? {', '.join(x for x, d in T.OUTROS.items() if d['of'])}. Nada mudou.")
    prazo = op.get('prazo', 'dele'); prazo = 'já' if prazo == 'ja' else prazo; olho = op.get('olho', 'deixa'); marca = op.get('marca', 'dele')
    if prazo not in T.PRAZO or olho not in T.OLHO or marca not in T.MARCA: sys.exit('prazo=já|dele · olho=fica|deixa · marca=sua|dele|duas. Nada mudou.')
    if pedidos(E, de=pid): sys.exit('você já tem um pedido na mão de alguém: um de cada vez. Nada mudou.')
    if pedidos(E, por=q): sys.exit(f'{_nome(E, q)} está ocupado com outro pedido. Nada mudou.')
    b = _materia(E, pid, op, k); n = nivel(b); of = T.OUTROS[k]['of']; cat = _cat(b)
    import gente
    if gente.opiniao(E, q, pid)[0] < -2: sys.exit(f'{_nome(E, q)} não quer trabalhar para você. Nada mudou.')
    if mao(E, q, of) < T.MAO_NIVEL[n]: sys.exit(f'{_nome(E, q)} diz que isso está acima do que sabe fazer. Nada mudou.')
    iid = _iid(E, pid, r, ('armadura',) if k == 'avesso' else ('arma',)) if k in ('avesso', 'bainha') else None
    for nao in (_serve(E, pid, k, b, iid), _cabe(p, k, _quanto(k, b))):
        if nao: sys.exit(nao + '. Nada mudou.')
    if (nao := __import__('forja_alta').ocupada_nao(E, iid)): sys.exit(nao)      # a peça que já está numa obra não vai à bancada de outro
    import caderno
    man = mania(E, q); sabe = caderno.sabe(p, f'mao/{q}')
    if man == 'mede' and olho != 'fica': sys.exit(f'{_nome(E, q)} só trabalha com o dono presente: olho=fica. Nada mudou.')
    if man == 'jura' and iid and any('inocente' in str(h) for h in E['itens']['itens'][iid].get('historia') or []): sys.exit(f'{_nome(E, q)} não põe a mão nessa peça. Nada mudou.')
    custo = _custo(E, pid, k, b, man if olho == 'deixa' else None); B = blocos(k, cat); prata = preco(E, q, k, b, prazo, marca); metade = prata // 2
    c = conta(E, q, cat, of, lid); soma = c['soma'] + _mod_pedido(man if sabe else 'mede', prazo, olho)
    ac, po, pe = oficio.chances(soma, c['contra'])
    dias = max(1, math.ceil(math.ceil(B / 2) * T.PRAZO[prazo][1])); olha = min(T.OLHO_BLOCOS, max(1, B // 2)) if olho == 'fica' else 0
    diz = (f"{_nome(E, q)} faz {T.OUTROS[k]['nome']} por {prata} de prata ({metade} agora, {prata - metade} na entrega), com {_diz_custo(E, pid, custo)}. "
           f"Fica pronto em {dias} a {dias + 6} dias.\nChance: {_pct(ac)} sai como se quer; {_pct(po)} um nível abaixo ou volta metade; {_pct(pe)} perde a matéria.\n"
           + (f"Você fica de olho: {estado.tantos(olha, 'bloco')}.\n" if olha else '')
           + f"Marca ({marca}): {T.MARCA_DIZ[marca]}.\n"
           + (f"Mania: {T.MANIA[man][0]} — {T.MANIA[man][1]}." if sabe else 'Mania: ? (só se conhece trabalhando com ele; a chance não a conta, e o prazo pode passar 3 dias do dito).')
           + (f"\nEsta peça fica com {_nome(E, q)} até a entrega." if iid else '') + '\n' + _risco_diz(cat, olho, prata))
    if so: return diz + '\nPara fechar o trato: o mesmo, com `sim` no fim.'
    if (f := _falta(E, pid, custo)): sys.exit(f'falta {f}. Nada mudou.')
    if p.get('moedas', 0) < metade: sys.exit(f"falta prata: a metade é {metade}, você tem {p.get('moedas', 0)}. Nada mudou.")
    if olho == 'fica':
        import ato
        ato.passa(E, pid, olha, 'esperar', para=False, texto=f"{p['nome']} fica de olho em {_nome(E, q)}", esforco='leve')
        if E['gente'][pid]['estado'] != 'vivo': return f"{_nome(E, pid)} morreu no meio disto."
        p = E['gente'][pid]
    dia = E['relogio']['dia']; N = 1 + max([int(x.split('/')[1]) for x, _ in _registros(E, 'pedido/')], default=0)
    escorrega = estado.sorte_fixa(E, f'forja_alta|fila|{N}').randint(0, 6)
    if olho == 'deixa': escorrega += T.MANIA[man][3]
    volta = olho != 'fica' and estado.sorte_fixa(E, f'forja_alta|volta|{N}').random() < _sem_volta(cat)
    reg = dict(de=pid, a=q, k=k, iid=iid, peca=E['itens']['itens'][iid]['nome'] if iid else None, mat=b, n=n, cat=cat, dia=dia, pronto=dia + dias + escorrega, prazo=prazo, olho=olho, marca=marca, resta=prata - metade, preco=prata, man=man, lid=lid, materia=custo, sem_volta=volta, fim=None)
    ef = _tira(pid, custo) + [poe(f'pedido/{N}', reg), *caderno.aprende(E, pid, f'mao/{q}', f"{_nome(E, q)}: {T.MANIA[man][0]} — {T.MANIA[man][1]}.")]
    if metade: ef += [['pessoa', pid, 'moedas', 'soma', -metade], ['pessoa', q, 'moedas', 'soma', metade]]
    if iid: ef += [poe(f'peca/{iid}.com', q)] + ([['item', iid, 'uso', 'poe', None]] if E['itens']['itens'][iid].get('uso') else [])
    estado.aplica(E, 'servico', ef, onde=lid, quem=[pid, q], texto=f"{p['nome']} encomenda {T.OUTROS[k]['nome']} a {_nome(E, q)}")
    return diz + f"\nFeito o trato. Mania: {T.MANIA[man][0]}. O trabalho fica {estado.em(E, lid)}, mesmo que {_nome(E, q)} mude de lugar: volte lá e diga `forja_alta.py manda {q} busca` (`manda {q} desiste` desfaz o trato, e a entrada não volta)."


def _sem_volta(cat): return T.SEM_VOLTA[1 if cat >= 2 else 0]


def _risco_diz(cat, olho, prata):
    """o risco de a encomenda não voltar, dito no trato: quanto é, o que custa buscar, o prazo, e o que o tira"""
    if olho == 'fica': return 'Com você de olho, não há risco de ela não voltar no prazo.'
    return (f"Risco: 1 em {round(1 / _sem_volta(cat))} de ela não voltar no prazo (olho=fica tira o risco). Aí, buscar custa, conforme o que houve, até {estado.tantos(max(v[1] for v in T.VOLTA.values()), 'bloco')} "
            f"ou até {math.ceil(prata * max(v[2] for v in T.VOLTA.values()))} de prata além do que se deve, em {T.SEM_VOLTA_DIAS} dias; depois disso fica com outro.")


def _custa_buscar(v):
    """o que custa buscar a encomenda hoje: (blocos, prata). A linha da tela e o `busca` leem daqui"""
    blo, fr = (1, 0) if v['fim'] == 'morreu' else T.VOLTA[v['motivo']][1:] if v['fim'] == 'sem_volta' else (0, 0)
    return blo, (v['resta'] if v['fim'] in ('pronto', 'sem_volta') else 0) + math.ceil(v['preco'] * fr)


def _de_quem(E, pid, txt):
    """o artesão de um pedido seu, pelo nome ou pelo código, vivo, mudado ou morto: o que ele fazia fica onde se combinou, e é lá que se busca"""
    v = _meu_pedido(E, pid, txt)
    if not v: return _gente_aqui(E, pid, txt)      # quem não tem pedido seu: a recusa de sempre
    if E['gente'][pid]['lugar'] != v['lid']: sys.exit((f"{_nome(E, v['a'])} morreu, e o que era seu ficou" if E['gente'][v['a']]['estado'] != 'vivo' else f"O que você encomendou a {_nome(E, v['a'])} ficou") + f" {estado.em(E, v['lid'])}: é lá que se busca. Nada mudou.")
    return v['a']


def _meu_pedido(E, pid, txt):
    t = M.raso(txt); return next((v for _k, v in pedidos(E, de=pid) if v['a'] == txt or M.raso((E['gente'].get(v['a']) or {}).get('nome', '')) == t), None)


def _desiste(E, pid, txt, sim):
    """desfaz a encomenda. A entrada fica com quem fazia; a peça deixada só se tira de lá no lugar dela; a matéria só volta do que ainda não foi feito, e lá"""
    v = _meu_pedido(E, pid, txt)
    if not v: sys.exit('não há encomenda sua com essa pessoa. Nada mudou.')
    q = v['a']; nk, v = _acha_pedido(E, pid, q); v = _do_morto(E, v); iid = v.get('iid'); la = E['gente'][pid]['lugar'] == v['lid']; onde = estado.em(E, v['lid'])
    if v['fim'] == 'morreu': sys.exit(f"{_nome(E, q)} morreu: `forja_alta.py manda {q} busca`, {onde}, devolve tudo o que era seu. Nada mudou.")
    if v['fim'] == 'sem_volta': sys.exit(f"o que você encomendou não está com {_nome(E, q)}: até o Dia {v['ate']} busca-se com `forja_alta.py manda {q} busca`, {onde}; depois o pedido acaba sozinho. Nada mudou.")
    if iid and not la: sys.exit(f"a sua peça ficou {onde}: é lá que se desiste. Nada mudou.")
    volta = la and v['fim'] is None; peca = E['itens']['itens'][iid]['nome'] if iid else None; entrada = v['preco'] - v['resta']; mat = _diz_custo(E, pid, v['materia'])
    diz = (f"{peca} volta como era; " if iid else '') + (f"a matéria ({mat}) {'volta' if volta else 'fica com quem a recebeu'}" if mat else '') + (f"; os {entrada} de prata da entrada não voltam" if entrada else '')
    if not sim: return f"Desistir da encomenda com {_nome(E, q)}: {diz}. `forja_alta.py manda {q} desiste sim` desfaz o trato."
    ef = [poe(nk, dict(v, fim='entregue'))] + ([poe(f'peca/{iid}.com', None)] if iid else []) + ([['pessoa', pid, 'carga.' + b, 'soma', n] for b, n in v['materia'].items()] if volta else [])
    estado.aplica(E, 'servico', ef, onde=E['gente'][pid]['lugar'], quem=[pid], texto=f"{_nome(E, pid)} desiste do que encomendou a {_nome(E, q)}")
    return f"Trato desfeito com {_nome(E, q)}: {diz}."


def _sumiu_diz(E, v, it):
    """a encomenda que acabou porque a peça sumiu, ou já não é de quem encomendou: o que houve com o sinal e com a matéria"""
    ent = v['preco'] - v['resta']
    return f"A encomenda com {_nome(E, v['a'])} acabou: {it['nome'] if it else v.get('peca') or 'a peça'} {'já não é sua' if it else 'já não existe'}. A matéria ({_diz_custo(E, v['de'], v['materia'])})" + (f" e {'os' if ent > 1 else 'o'} {ent} de prata da entrada não voltam." if ent > 0 else ' não volta.') + (f" Os {v['resta']} da entrega não se pagam." if v['resta'] > 1 else '')


def _acha_pedido(E, pid, q):
    L = pedidos(E, de=pid, por=q); it_ = lambda v: E['itens']['itens'].get(v['iid'])
    if L and L[0][1].get('iid') and (it_(L[0][1]) or {}).get('dono') != pid and L[0][1].get('fim') != 'entregue': sys.exit(_sumiu_diz(E, L[0][1], it_(L[0][1])) + ' Nada mudou agora.')      # antes de a virada fechar o pedido
    if not L and (V_ := [v for _, v in pedidos(E, de=pid, por=q, vivos=False) if v.get('fim') == 'roubado']): sys.exit(_sumiu_diz(E, V_[-1], it_(V_[-1])) + ' Nada mudou agora.')
    if not L: sys.exit(f'não há pedido seu com {_nome(E, q)}. Nada mudou.')
    return L[0]


def _do_morto(E, v):
    """o pedido de quem morreu trabalhando nele: o que não estava pronto volta como era, e por um prazo"""
    if (E['gente'].get(v['a']) or {}).get('estado') == 'vivo' or v.get('fim') in ('pronto', 'entregue', 'levado', 'roubado') or v.get('fim') == 'morreu' and v.get('ate'): return v
    return dict(v, fim='morreu', ate=E['relogio']['dia'] + T.MORTO_DIAS)


def _busca(E, pid, q):
    nk, v = _acha_pedido(E, pid, q); v = _do_morto(E, v); p = E['gente'][pid]; iid = v.get('iid'); k = v['k']; nome = T.OUTROS[k]['nome']
    if v['fim'] is None: sys.exit(f"ainda não está pronto: falta pelo menos {estado.tantos(max(1, v['pronto'] - E['relogio']['dia']), 'dia')}. Nada mudou.")
    ef = []; blo, paga = _custa_buscar(v)
    if p.get('moedas', 0) < paga: sys.exit(f"falta prata: {paga} na entrega, você tem {p.get('moedas', 0)}. Nada mudou.")
    if blo:
        import ato
        ato.passa(E, pid, blo, 'esperar', para=False, texto=f"{p['nome']} vai atrás do que encomendou", esforco='leve')
        if E['gente'][pid]['estado'] != 'vivo': return 'Não chegou a buscar.'
        v2 = dict(_registros(E, 'pedido/')).get(nk) or {}      # os blocos podem ter virado o dia: o prazo que venceu no caminho venceu
        if v2.get('fim') in ('levado', 'roubado', 'entregue'): return f'Gastou {estado.tantos(blo, "bloco")}, e o prazo acabou no caminho: ' + ('hoje ela anda com outra pessoa.' if v2['fim'] == 'levado' else 'a peça voltou, a matéria não.' if iid and v2['fim'] == 'entregue' else 'não há mais o que buscar.')
    q_vivo = E['gente'][q]['estado'] == 'vivo'; fora = q_vivo and E['gente'][q]['lugar'] != E['gente'][pid]['lugar']      # mudou de lugar: a casa entrega, e a prata chega a ele
    if paga: ef += [['pessoa', pid, 'moedas', 'soma', -paga]] + ([['pessoa', q, 'moedas', 'soma', paga]] if q_vivo else [['estoque', v['lid'], 'prata', 'soma', paga]])
    txt = ' e '.join(([f'pagou {paga} de prata'] if paga or not blo else []) + ([f"gastou {estado.tantos(blo, 'bloco')}"] if blo else [])); txt = txt[0].upper() + txt[1:] + '.' + (f' {_nome(E, q)} não está; quem ficou na casa entrega' + (', e manda a prata.' if paga else '.') if fora else '')
    if iid: ef.append(poe(f'peca/{iid}.com', None))
    if v['fim'] == 'morreu':
        ef += [['pessoa', pid, 'carga.' + b, 'soma', n] for b, n in v['materia'].items()]
        txt += f" Quem fazia morreu: {'a peça e a matéria voltam como estavam' if iid else 'a matéria volta como estava'}." + (f" Os {v['preco'] - v['resta']} de prata da entrada não voltam." if v['preco'] > v['resta'] else '')
    elif v['res'] == 'perdeu':
        txt += ' O trabalho não saiu: a matéria se perdeu.'
    elif v['res'] == 'metade':
        ef.append(['pessoa', pid, 'carga.' + v['mat'], 'soma', 1]); txt += f" Não saiu: volta 1 de {_bem(E, pid, v['mat'])}."
    else:
        nn = v['nsai']
        ef += _entrega(E, pid, k, v['mat'], iid, nn, q, E['relogio']['dia'])
        txt += f" {_mai(nome)}, de {_bem(E, pid, v['mat'])}, nível {nn}, é {'sua' if nome.startswith('a ') else 'seu'}."
        ef_m, t_m = _marca(E, pid, q, v, iid, q_vivo); ef += ef_m; txt += t_m
    if v.get('motivo') == 'não dá' and iid: ef.append(['item', iid, 'historia', 'junta', f"Dia {E['relogio']['dia']}: sai com o nome de {_nome(E, q)}"])
    ef.append(poe(nk, dict(v, fim='entregue')))
    estado.aplica(E, 'servico', ef, onde=E['gente'][pid]['lugar'], quem=[pid] if fora else [pid, q], texto=f"{p['nome']} busca o que encomendou a {_nome(E, q)}")
    return txt


def _marca(E, pid, q, v, iid, q_vivo):
    """a marca combinada, quando a obra sai como se quis ou abaixo: (efeitos, o que a tela diz)"""
    marca = v.get('marca', 'dele'); dia = E['relogio']['dia']; ef = []
    if marca == 'dele': return ef, ''
    if iid: ef.append(['item', iid, 'historia', 'junta', f"Dia {dia}: leva a marca de {_nome(E, pid)}" + (f" e a de {_nome(E, q)}" if marca == 'duas' else '')])
    if marca == 'sua':
        if v['nsai'] < v['n']: return ef, ' Saiu abaixo: a sua marca vai nela, sem fama.'
        return ef + [['pessoa', pid, 'fama', 'soma', 1]], ' A sua marca vai nela: +1 de fama.'
    if not q_vivo: return ef, ''
    import gente
    return ef + gente.lembra(E, q, pid, 'assinou comigo a obra', 1), f' As duas marcas vão nela: {_nome(E, q)} passa a falar bem de você.'


# ---------- o dia que vira ----------
def _rola_pedido(E, nk, v, ef):
    """o dado da mão alheia: uma vez, pela MESMA conta que se disse"""
    N = nk.split('/')[1]; q = v['a']; of = T.OUTROS[v['k']]['of']
    c = conta(E, q, v['cat'], of, v['lid']); man = v['man']
    soma = c['soma'] + _mod_pedido(man, v['prazo'], v['olho'])
    r = estado.sorte(E, f'forja_alta|pedido|{N}'); m = r.randint(1, 20) + r.randint(1, 20) + soma - c['contra']
    n = v['n']; res, nsai = ('saiu', n) if m >= 0 else (('saiu', 1) if n > 1 and v['k'] not in ('avesso', 'tambor') else ('metade', 0)) if m > -TO.POR_POUCO else ('perdeu', 0)
    if res == 'saiu' and man == 'corrige' and v['olho'] == 'deixa' and r.random() < 1 / 3 and r.random() < .5: nsai = min(2, nsai + 1)
    if v.get('sem_volta'):
        motivo = r.choice(sorted(T.VOLTA)); v2 = dict(v, fim='sem_volta', motivo=motivo, res=res, nsai=nsai, ate=E['relogio']['dia'] + T.SEM_VOLTA_DIAS)
    else: v2 = dict(v, fim='pronto', res=res, nsai=nsai)
    ef.append(poe(nk, v2))
    if man == 'boca' and v['olho'] == 'deixa':
        import noticias
        ef += noticias.nova(E, v['lid'], f"{_nome(E, q)} anda contando o que {_nome(E, v['de'])} mandou fazer", peso=1, ja=ef)


def vira(E):
    """o dia virou: os pedidos, o que não voltou, a borra do rio e do jarro. Chamado pela virada de forja_alta"""
    if not G.vale(E): return []
    L_ = []
    for nk, v in list(_registros(E, 'pedido/')):
        if v.get('fim') in ('entregue', 'levado', 'roubado'): continue
        v = dict(v); dia = E['relogio']['dia']; ef = []; iid = v.get('iid'); it = E['itens']['itens'].get(iid) if iid else None
        de = E['gente'].get(v['de']); a = E['gente'].get(v['a'])
        if iid and (not it or (it.get('dono') != v['de'])):
            if it and de and de['estado'] != 'vivo' and it.get('dono') in E['gente']: v['de'] = it['dono']; ef.append(poe(nk, v))      # o dono morreu: o herdeiro leva o pedido
            else:
                ef += [poe(nk, dict(v, fim='roubado')), poe(f'peca/{iid}.com', None)]
                if de and de.get('jogador'): L_.append(_sumiu_diz(E, v, it))
        elif de and de['estado'] != 'vivo' and not iid:
            eu = estado.eu(E)      # sem peça no meio, o pedido passa a quem herdou a casa
            if eu and eu != v['de'] and E['gente'][eu]['estado'] == 'vivo': ef.append(poe(nk, dict(v, de=eu)))
        elif (not a or a['estado'] != 'vivo') and v['fim'] != 'pronto':      # o que já estava pronto continua pronto, na casa dele
            v2 = _do_morto(E, v)
            if v2 != v: ef.append(poe(nk, v2))
            elif dia >= v['ate']:
                ef += [poe(nk, dict(v, fim='entregue'))] + ([poe(f'peca/{iid}.com', None)] if iid else [])
                if de and de.get('jogador'): L_.append(f"Passaram {T.MORTO_DIAS} dias da morte de {_nome(E, v['a'])}, e ninguém foi buscar: " + (f"a casa devolve {it['nome']}, e fica com a matéria." if iid else 'a matéria ficou com a casa.') + ' O pedido acabou.')
        elif v['fim'] is None and dia >= v['pronto']: _rola_pedido(E, nk, v, ef)
        elif v['fim'] == 'sem_volta' and dia >= v['ate']:
            L = sorted(k for k, q in E['gente'].items() if k not in (v['de'], v['a']) and q['estado'] == 'vivo' and not q.get('jogador'))
            if L:
                novo = estado.sorte(E, f'forja_alta|levou|{nk}').choice(L); ef += [poe(nk, dict(v, fim='levado', novo=novo))]
                if iid: ef += [['item', iid, 'dono', 'poe', novo], ['item', iid, 'historia', 'junta', f"Dia {dia}: ficou {E['gente'][v['a']]['nome']} sem ela; hoje anda com {E['gente'][novo]['nome']}"], poe(f'peca/{iid}.com', None)]
                if de and de.get('jogador'):
                    L_.append(f"Passaram os {T.SEM_VOLTA_DIAS} dias, e ninguém foi buscar o que {_nome(E, v['a'])} não devolveu: {it['nome'] if iid else T.OUTROS[v['k']]['nome']} agora é de {_nome(E, novo)}{', ' + estado.em(E, E['gente'][novo]['lugar']) if E['gente'][novo].get('lugar') in E['lugares'] else ''}. O pedido acabou.")
        if ef: _ap(E, ef, v['lid'], f"o pedido com {E['gente'][v['a']]['nome'] if v['a'] in E['gente'] else 'alguém'} anda")
    return L_ + _vira_borra(E)


def _ap(E, ef, onde, texto, quem=()):
    """aplica na virada sem derrubar o dia"""
    try: estado.aplica(E, 'variedade', ef, onde=onde, quem=list(quem), texto=texto); return True
    except SystemExit as x: print(f'(forja_outros: não entrou — {x.code})', file=sys.stderr); return False


def _rio_abaixo(E, lid):
    import regiao
    for _e, v in sorted(regiao.estradas(E, lid)):
        if E['lugares'].get(v, {}).get('rio'): return v
    return None


def _borra_diz(): return f'três iguais ou duas opostas estouram na virada do dia, e quem é da casa e está ali perde {100 * T.ESTOURO:.0f}% do PV cheio (`forja_alta.py abre rio`, de graça, onde há rio, ou `abre enterrar`, 1 bloco)'


def _vira_borra(E):
    """a borra do rio que chega e o jarro que estoura; devolve o que o jogador tem de ouvir"""
    dia = E['relogio']['dia']; L_ = []
    for nk, v in list(_registros(E, 'borra/')):
        if v.get('fim') or dia < v['dia'] + T.BORRA_DIAS[0]: continue
        baixo = _rio_abaixo(E, v['lid'])
        ef = [poe(nk, dict(v, fim=True, ate=dia + T.BORRA_DIAS[1] if baixo else dia, baixo=baixo))]
        if baixo:
            import noticias
            ef += noticias.nova(E, baixo, f"a água {E['lugares'][baixo].get('em', 'do povoado')} anda com gosto de {v['ess']}, e alguém sobe a margem perguntando", peso=2, ja=ef)
        _ap(E, ef, baixo or v['lid'], 'a borra desce o rio')
    for pid, q in list(E['gente'].items()):
        bo = ((q.get('marca') or {}).get('oo') or {}).get('borra')
        if not bo or q['estado'] != 'vivo': continue
        L = [e for e, n in bo.items() if n > 0]
        if not (any(n >= 3 for n in bo.values()) or any(TE.OPOSTA.get(e) in L for e in L)): continue
        lid = q['lugar']; m = miudo(q); m.pop('borra', None); ef = [_poe_miudo(pid, m)]; ditos = []
        for x, o in E['gente'].items():
            if o['estado'] == 'vivo' and o['lugar'] == lid and (x == pid or o.get('casa') and o.get('casa') == q.get('casa')):
                tira = max(0, min(o['pv'] - 1, math.ceil(T.ESTOURO * estado.pv_max(o))))
                if tira: ef.append(['pessoa', x, 'pv', 'soma', -tira]); ditos.append(f"{o['nome']} -{tira}")
        t = f"o jarro de borra de {q['nome']} estoura" + (f": {', '.join(ditos)} de PV" if ditos else '')
        if _ap(E, ef, lid, t, [pid]) and (q.get('jogador') or any(o.get('jogador') and x in [e[1] for e in ef] for x, o in E['gente'].items())): L_.append(_mai(t) + '.')
    return L_


def morreu(E, pid):
    """linhas do que uma morte solta nesta parte (quem chama é forja_alta; a conta do pedido se acerta na virada)"""
    L = [f"O pedido que {v['a'] and _nome(E, v['a'])} fazia fica para o herdeiro." for _k, v in pedidos(E, de=pid)]
    L += [f"{_nome(E, v['de'])}: quem fazia o seu pedido morreu; `forja_alta.py manda {pid} busca`, {estado.em(E, v['lid'])}, devolve o que era seu (1 bloco; {T.MORTO_DIAS} dias)." for _k, v in pedidos(E, por=pid)]
    return L


def novidade(E, k): return None
def entrada_ef(E): return []


# ---------- as telas (o principal junta) ----------
def _preco_busca(v):
    blo, paga = _custa_buscar(v)
    return ' e '.join(([estado.tantos(blo, 'bloco')] if blo else []) + ([f"{paga} de prata" + (f" ({v['resta']} são da entrega)" if v['resta'] and paga > v['resta'] else '')] if paga else [])) or 'nada'


def _linha_pedido(E, v):
    a = E['gente'][v['a']]['nome']; nome = T.OUTROS[v['k']]['nome']
    if v['fim'] is None: return f"Encomenda: {nome} com {a}, {estado.em(E, v['lid'])} (pronta a partir do dia {v['pronto']}; `forja_alta.py manda {v['a']} desiste` desfaz o trato)."
    if v['fim'] == 'pronto': return f"Encomenda PRONTA: {nome} com {a}{'' if E['gente'][v['a']]['estado'] == 'vivo' else ', que morreu'}: está {estado.em(E, v['lid'])}, e é lá que se busca (`forja_alta.py manda {v['a']} busca`; faltam {v['resta']} de prata)."
    if v['fim'] == 'sem_volta': return f"Encomenda que não voltou: {a} {T.VOLTA[v['motivo']][0]}. Até o Dia {v['ate']} se busca {estado.em(E, v['lid'])} (`forja_alta.py manda {v['a']} busca`): custa {_preco_busca(v)}. Depois disso fica com outro."
    return f"{a} morreu com o seu pedido: `forja_alta.py manda {v['a']} busca`, {estado.em(E, v['lid'])} (1 bloco" + (f", até o Dia {v['ate']}" if v.get('ate') else '') + ').'


def linhas_voce(E, pid=None):
    pid = pid or estado.eu(E); p = E['gente'].get(pid)
    if not G.vale(E) or not p: return []
    m = miudo(p); L = []
    if m.get('flechas'): L.append('Flechas de nome: ' + ', '.join(f'{n} de {_bem(E, pid, b)}' for b, n in m['flechas'].items()) + '.')
    if m.get('gole'): L.append('Goles guardados: ' + ', '.join(f"{n} de {c.split(':')[0]} (nível {c.split(':')[1]})" for c, n in m['gole'].items()) + '.')
    if m.get('borra'): L.append('Borra no jarro: ' + ', '.join(f'{n} de {e}' for e, n in m['borra'].items()) + f'. {_mai(_borra_diz())}.')
    if m.get('tambor'): L.append(f"Tambor de pele de {m['tambor']['esp']}.")
    if corpo_gole(E, pid): L.append(f"Gole no corpo hoje: {corpo_gole(E, pid)[0][0]}.")
    if m.get('ressaca') == E['relogio']['dia'] and ressaca_vale(): L.append(f'Ressaca do gole: {T.RESSACA} em coragem e em resistência hoje.')
    return L + [_linha_pedido(E, v) for _k, v in pedidos(E, de=pid)]


def linhas_mesa(E):
    if not G.vale(E): return []
    pid = estado.eu(E)
    L = [_linha_pedido(E, v) for _k, v in pedidos(E, de=pid) if v['fim'] is not None]
    L += [f"Trégua de panela até a alvorada: {', '.join(_nome(E, x) for x in v['quem'] if x in E['gente'])}." for _k, v in _tregua_de(E, pid)]
    return L


linhas_retomar = linhas_mesa


def linhas_mestre(E):
    if not G.vale(E): return []
    return [f"(segredo do Mestre) pedido {k}: {v['a']}, mania {v['man']}, sem_volta={v['sem_volta']}" for k, v in pedidos(E)]


@G.em('peca.mostra', 42)
def _mostra(E, it, pid):
    iid = it.get('id'); r = pm(E, iid) if G.vale(E) else {}; L = []
    if not r: return L
    if (x := r.get('mao2')): L.append(f"Forro (o Avesso, de {_bem(E, pid, x['mat'])}): o defeito dela se cala, e o poder fala um nível abaixo.")
    if (x := r.get('bainha')): L.append(f"Bainha que fala: {x['ess']} (nível {x['n']}) no primeiro golpe que ferir, se a luta abrir com a arma guardada" + (' (já falou hoje)' if x.get('gasta') == E['relogio']['dia'] else '') + '.')
    return L


# ---------- quem anda armado no mundo ----------
def _armado(E, pid, F):
    """(§8) gente de nível alto leva, às vezes, o que o jogador leva: flecha de nome, bainha, gole. Sorte fixa: a mesma pessoa anda sempre do mesmo jeito"""
    p = E['gente'][pid]
    if p.get('jogador') or p.get('nivel', 0) < 30: return
    r = estado.sorte_fixa(E, f'forja_alta|armado|{pid}'); x = r.random()
    ess = r.choice(sorted(TE.E))
    if x < 1 / 12: F['fa_leva'] = dict(flechas_ess={f'{ess}:1': 3})
    elif x < 1 / 12 + 1 / 15: F['fa_bainha'] = [ess, 1]
    elif x < 1 / 12 + 1 / 15 + 1 / 20: F['fa_gole'] = [(ess, 1)]


@G.em('ficha.gente', 42)
def _ficha(E, p, F):
    if not G.vale(E): return
    pid = F.get('id')
    if pid not in E['gente']: return
    m = miudo(E['gente'][pid])
    leva = {k: m[k] for k in ('flechas', 'gole', 'tambor') if m.get(k)}
    if leva: F['fa_leva'] = leva
    if (g := corpo_gole(E, pid)): F['fa_gole'] = g
    if m.get('ressaca') == E['relogio']['dia'] and ressaca_vale(): F['fa_ressaca'] = True
    for iid, it in E['itens']['itens'].items():
        if it.get('dono') == pid and it.get('uso') == 'arma' and _inteira(it):
            b = pm(E, iid).get('bainha')
            if b and (b.get('gasta') is None or E['relogio']['dia'] > b['gasta']): F['fa_bainha_de'] = [iid, b['ess'], b['n']]
    _armado(E, pid, F)


@G.em('luta.cenario', 42)
def _cenario(E, S, C):
    """a bainha fala quando a luta abre com a arma guardada: quem armou a tocaia, ou já lutou neste dia, está de arma na mão"""
    for f in S['L']:
        if not f.get('fa_bainha_de'): continue
        pid = f.get('id'); p = E['gente'].get(pid) or {}
        emboscou = S.get('surpresa') and S['surpresa'] != f['lado']
        if emboscou or (p.get('marca') or {}).get('luta_dia') == E['relogio']['dia']: continue
        iid, ess, n = f['fa_bainha_de']; f['fa_bainha'] = [ess, n]; f['fa_bainha_item'] = iid


@G.em('luta.abre', 28)
def _abre(S):
    for f in S['L']:
        if f.get('fa_gole'): _veste_voz(S, f)


def _veste_voz(S, f):
    """a voz de empréstimo entra na conta do corpo (essencias.no_corpo), como peça a mais. É o que feras._fala faz, com o `corpo`"""
    if f.get('bicho'): return
    if (V := estado.da_etapa('vestes')) is not None: return V.refaz(S, f)      # com a área 6 no jogo a porta é uma só (peça quebrada, coberta ou sem sintonia não fala)
    ws = [(w['item'], w) for w in (f.get('arma'), f.get('arma2')) if w and w.get('item') in S['itens']]
    ks = dict.fromkeys([k for k, _ in ws] + [(f.get('escudo') or {}).get('item')] + [x.get('item') for x in (f.get('partes') or {}).values() if x] + [x.get('item') for x in f.get('fontes') or []])
    pecas = [(k, S['itens'][k]) for k in ks if isinstance(k, str) and k in S['itens'] and (S['itens'][k].get('dur') or [1])[0] > 0]
    essencias.poe_na_ficha(f, pecas, ws, corpo=dict(gole=[tuple(x) for x in f['fa_gole']]))


def do_golpe(S, f, w):
    """a essência de fora que fala NESTE golpe: (ess, n) da flecha de nome, ou da bainha; None. Não escreve nada"""
    if not S.get('var') or not w: return None
    if f.get('fa_flecha') and w.get('distancia'): return tuple(f['fa_flecha'])
    if f.get('fa_bainha') and not w.get('distancia') and (not f.get('fa_bainha_item') or w.get('item') == f['fa_bainha_item']): return tuple(f['fa_bainha'])
    return None


@G.em('luta.golpeou', 97)
def _golpeou(S, a, e, w, dano, parte):
    if dano > 0 and a.get('fa_bainha') and not (w or {}).get('distancia'):
        a.pop('fa_bainha'); a['fa_bainha_falou'] = True


@G.em('luta.fixo', 42)
def _fixo(S, f, qual, w, alvo):
    return T.RESSACA if f.get('fa_ressaca') and qual in ('coragem', 'resistencia') else 0


# ---------- na luta ----------
def _leva(f, k): return {c: n for c, n in ((f.get('fa_leva') or {}).get(k) or {}).items() if n > 0}


def _flechas(f):
    d = {c: n for c, n in _leva(f, 'flechas').items()}
    for c, n in _leva(f, 'flechas_ess').items(): d[c] = n
    return d


def _ess_flecha(c):
    a, _, b = c.partition(':')
    return (_mat(c)['essencia'], nivel(c)) if a in TM.MATERIAL else (a, int(b))


def _nome_flecha(c): return estado.nome_bem(c) if c.partition(':')[0] in TM.MATERIAL else c.partition(':')[0]


def _atira_com(f):
    for w in (f.get('arma'), f.get('arma2')):
        if w and w.get('distancia'): return w
    return None


@G.em('luta.ordem', 42)
def _ordem(S, f, txt):
    ws = txt.replace(' quebra', '').split()
    if not ws: return None
    v = ws[0].lower(); resto = M.raso(' '.join(ws[1:]))
    def fica(ac, d): S['ordens'][f['nome']] = dict(acao='var', ac=ac, diz=d)
    if v == 'bater' and resto in ('o tambor', 'tambor'):
        if not (f.get('fa_leva') or {}).get('tambor'): return None
        if S.get('fa_tambor'): sys.exit('o tambor já falou nesta luta')
        fica(['fa_tambor'], 'bater o tambor'); return f"{f['nome']} vai bater o tambor"
    if v == 'beber' and resto.startswith('gole'):
        ch = _acha_gole(_leva(f, 'gole'), resto)
        if not ch: sys.exit('não leva esse gole. Leva: ' + (', '.join(f"gole de {c.split(':')[0]}" for c in _leva(f, 'gole')) or 'nenhum'))
        fica(['fa_gole', ch], f"beber gole de {ch.split(':')[0]}"); return f"{f['nome']} vai beber o gole"
    if v == 'atirar' and resto.startswith('flecha de '):
        pref = None; alvo = None
        for c in _flechas(f):
            n = M.raso(_nome_flecha(c))
            if resto.startswith(f'flecha de {n} em '): pref, alvo = c, resto[len(f'flecha de {n} em '):]
        if not pref: sys.exit('`atirar flecha de MATÉRIA em ALVO`. Leva: ' + (', '.join(f'{n} de {_nome_flecha(c)}' for c, n in _flechas(f).items()) or 'nenhuma de nome'))
        if not _atira_com(f): sys.exit('sem arco nem besta não se atira flecha')
        if f.get('fa_atirou', 0) >= T.MAX_FLECHAS: sys.exit(f'já foram {T.MAX_FLECHAS} flechas de nome nesta luta')
        import luta
        e = next((x for x in luta.inimigos(S, f) if M.raso(x['nome']) == alvo or M.raso(x['nome']).endswith(' ' + alvo)), None)
        if not e: sys.exit('não há esse alvo de pé do outro lado')
        fica(['fa_flecha', pref, e['nome']], f"atirar flecha de {_nome_flecha(pref)} em {e['nome']}"); return f"{f['nome']} vai pôr a flecha de {_nome_flecha(pref)} na corda"
    return None


def _gasta(f, k, c):
    lv = f['fa_leva']; lv[k][c] -= 1
    f.setdefault('fa_gasto', []).append([k, c])


@G.em('luta.acao', 42)
def _acao(S, f, ac):
    if ac[0] not in ('fa_tambor', 'fa_gole', 'fa_flecha'): return False
    import luta
    if ac[0] == 'fa_tambor':
        t = f['fa_leva']['tambor']
        if S.get('fa_tambor'): return True
        S['fa_tambor'] = True; luta.diz(S, f"  {f['nome']} bate o tambor de pele de {t['esp']}")
        import tabelas_bichos as TBI
        ordem = list(TBI.TAMANHOS); teto = None
        try: import bichos; teto = ordem.index(bichos.bicho(t['esp'])['bicho']['tamanho'])
        except Exception: teto = 1
        for e in luta.inimigos(S, f):
            b = e.get('bicho')
            if b and (b == t['esp'] or ordem.index(e.get('tamanho', 'médio')) < teto):
                luta._moral(S, e, 'medo', cd=T.TAMBOR_CD[0] + T.TAMBOR_CD[1] * t['cat'])
    elif ac[0] == 'fa_gole':
        ch = ac[1]
        if _leva(f, 'gole').get(ch):
            ess, n = ch.split(':'); _gasta(f, 'gole', ch); f['fa_gole'] = [(ess, int(n))]; f['fa_bebeu'] = [ess, int(n)]
            _veste_voz(S, f); luta.diz(S, f"  {f['nome']} bebe o gole: {ess} no corpo. {_gole_diz()}")
    else:
        c = ac[1]; e = next((x for x in luta.inimigos(S, f) if x['nome'] == ac[2]), None); w = _atira_com(f)
        if not e or not w or not _flechas(f).get(c): luta.diz(S, f"  {f['nome']} fica com a flecha na mão: não há em quem"); return True
        if f.get('recarga'): f['recarga'] -= 1; luta.diz(S, f"  {f['nome']} recarrega"); return True
        k = 'flechas' if _leva(f, 'flechas').get(c) else 'flechas_ess'
        _gasta(f, k, c); f['fa_atirou'] = f.get('fa_atirou', 0) + 1; f['fa_flecha'] = list(_ess_flecha(c))
        try: luta.golpe(S, f, e, w)
        finally: f.pop('fa_flecha', None)
        f['fol'] -= w['folego']; f['recarga'] = w.get('recarga', 0)
    return True


@G.em('luta.decide', 42)
def _robo(S, f, pagou):
    import luta
    L = _flechas(f)
    if not L or f.get('bicho') or f.get('fa_atirou', 0) >= T.MAX_FLECHAS or f.get('recarga') or not _atira_com(f): return None
    I = luta.inimigos(S, f)
    if not I: return None
    e = min(I, key=lambda x: (x['pv'], x['nome'])); w = _atira_com(f)
    if not 1 < luta.dist(f, e) <= w.get('alcance', 0) or (f.get('arma') or {}) is not w: return None
    return ('fa_flecha', sorted(L)[0], e['nome'])


@G.em('luta.opcoes', 42)
def _opcoes(S, f):
    L = []; o = lambda k, nome, ordem, faz, preco, pode=True, pq='': L.append(dict(k=k, nome=nome, ordem=ordem, faz=faz, preco=preco, pode=pode, porque=pq))
    cheio = f.get('fa_atirou', 0) >= T.MAX_FLECHAS
    for c, n in _flechas(f).items():
        if _atira_com(f): o('fa_flecha', f'Flecha de {_nome_flecha(c)}', f'atirar flecha de {_nome_flecha(c)} em NOME', f'o golpe fala {_ess_flecha(c)[0]} no lugar da essência do arco', f'1 ação; leva {n}; {T.MAX_FLECHAS} por luta', not cheio, f'já foram {T.MAX_FLECHAS}')
    for c, n in _leva(f, 'gole').items():
        ess = c.split(':')[0]
        o('fa_gole', f'Gole de {ess}', f'beber gole de {ess}', f'o corpo tem {ess} até o fim da luta. {_gole_diz()}', f'1 ação; leva {n}')
    t = (f.get('fa_leva') or {}).get('tambor')
    if t: o('fa_tambor', 'Bater o tambor', 'bater o tambor', f"bicho ({t['esp']} ou menor) testa a coragem contra {T.TAMBOR_CD[0] + T.TAMBOR_CD[1] * t['cat']}", '1 ação, 1 vez por luta', not S.get('fa_tambor'), 'já falou')
    return L


@G.em('luta.volta', 42)
def _volta(E, S, f, pid, ja):
    """o que a luta gastou sai do mundo: flechas, goles, a bainha que falou"""
    if pid not in E['gente'] or not (f.get('fa_gasto') or f.get('fa_bainha_falou') or f.get('fa_bebeu')): return []
    ef = []
    if f.get('fa_bainha_falou') and f.get('fa_bainha_item') in E['itens']['itens']:
        iid = f['fa_bainha_item']; b = pm(E, iid).get('bainha')
        if b: ef.append(poe(f'peca/{iid}.bainha', dict(b, gasta=E['relogio']['dia'])))
    if f.get('fa_gasto') or f.get('fa_bebeu'):
        m = miudo(E['gente'][pid])
        for x in reversed(list(ja or ())):
            if list(x[:3]) == ['pessoa', pid, 'marca.oo'] and x[3] == 'poe': m = copy.deepcopy(x[4] or {}); break
        muda = False
        for k, c in f.get('fa_gasto') or []:
            if (m.get(k) or {}).get(c): m[k][c] -= 1; m[k] = {a: n for a, n in m[k].items() if n > 0}; muda = True
        if f.get('fa_bebeu') and ressaca_vale(): m['ressaca'] = E['relogio']['dia'] + 1; muda = True
        if muda: ef.append(_poe_miudo(pid, m))
    return ef
