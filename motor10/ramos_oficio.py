"""ramos_oficio.py — (variedade, área 10, segunda leva) os lados de quem forja e veste: o molde (na Rua, Quebrado), a letra (da Condição, da Raspa), o frio (da Obra de Neve, do Calor Alheio) e a pele (da Pele Inteira, do Remendo).
Não tem `main`: ramos.py o importa no fim e junta COMANDOS. As peças prontas (ativo, _precisa, _passa, _peca_minha, ap...) são as de ramos.py, pedidas dentro das funções.
Registro por peça: mundo.oculto['peca/IID'].ramo = {'cond':{...}, 'tirado':'defeito', 'pele':ESPÉCIE, 'derrete':dia, 'remendos':[efeitos herdados]}."""
import contextlib
import hashlib
import sys

import estado
import ganchos as G
import tabelas_ramos as TR
import tabelas_ramos_oficio as TO
import tabelas as T

COMANDOS = {}
PRESENTE = set()      # as peças que estão, neste instante, sendo dadas de graça (gente.py dar): a obra de neve passa só por aqui


@contextlib.contextmanager
def presente(iid):
    PRESENTE.add(iid)
    try: yield
    finally: PRESENTE.discard(iid)


def neve_fechada(E, iid):
    """obra de neve que não se vende: todas, menos a de quem é da Obra de Neve e ficou solto na Plena"""
    d = (E['itens']['itens'].get(iid) or {}).get('dono'); return e_neve(E, iid) and not (d in E['gente'] and _R().solto(E, d, 'neve'))
def e_neve(E, iid): return bool(iid in E['itens']['itens'] and _reg(E, iid).get('derrete'))
# a segunda voz do Fogo Só na veste, medida com 4000 lutas (regras/10_ramos_oficio.md): Sorte passava o teto na Incomum (+6, teto 3) e na Rara (+7, teto 5)
TR.NAO_CABE.update({('veste', c, None, 'sorte', n) for c in (1, 2) for n in (1, 2)})


def _R():
    import ramos
    return ramos


def _RM():
    import ramos_mundo
    return ramos_mundo


def _peca_reg(E, iid):
    import materiais
    return materiais.da_peca(E, iid)


def _reg(E, iid): return dict(_peca_reg(E, iid).get('ramo') or {})
def _poe_reg(iid, r):
    import materiais
    return materiais.pe(iid, 'ramo', r or None)


def _hoje(E): return E['relogio']['dia']
def _nm(E, k): return E['gente'][k]['nome'] if k in E['gente'] else 'ninguém'
def _item(E, iid): return E['itens']['itens'].get(iid)
def _meu(E, pid): return pid == estado.eu(E) or _RM()._com_ele(E, pid)


def _conta(E, pid, c):
    """soma 1 ao contador do FEZ (só o personagem e quem anda com ele)"""
    RM = _RM(); ef = RM.soma_ef(E, pid, {c: 1})
    if ef: RM._ap(E, 'variedade', ef, 'o que já foi feito conta', [pid])


def _falta(E, eu, k, o_que):
    """o dever `nunca` quebrado sabendo"""
    ef = _RM().quebra_ef(E, eu, k, o_que)
    if ef: _R().ap(E, 'classe', ef, f"{_nm(E, eu)} quebra o dever do lado", (eu,))


def _cumpre_ef(E, eu, k):
    ef, L = _RM().cumpre(E, eu, k)
    if ef: _R().ap(E, 'servico', ef, f"{_nm(E, eu)} cumpre o dever do lado", (eu,))
    return L


def _banca(E, lid, *oficios):
    import oficio
    return any(oficio.banca(E, lid, o) is not None for o in oficios)


def _trabalha(E, eu, chave, n, tipo, texto, esforco='pesado'):
    """n blocos de trabalho que não se perdem: o que já foi feito fica guardado até o serviço acabar"""
    R = _R(); k = f'ramos/trab/{eu}/{chave}'; feito = R.le(E, k, 0)
    feito += R._passa(E, eu, n - feito, tipo, texto, esforco=esforco) if feito < n else 0
    R.ap(E, 'variedade', [R.poe(k, feito if feito < n else 0)], 'o serviço anda', (eu,))
    return None if feito >= n else f'Parou em {feito} de {n} blocos: o feito fica guardado. Repita o comando depois.'


def _ocupada(E, iid):
    import forja_alta
    if x := forja_alta.ocupada_nao(E, iid): sys.exit(str(x).rstrip('.') + '. Nada mudou.')
    if any(o.get('item') == iid or iid in [x[0] for x in o.get('ramo_rem') or []] for o in E['itens'].get('obras', {}).values()): sys.exit('essa peça está numa obra aberta. Nada mudou.')


def _peca_daqui(E, eu, iid):
    """peça sua, ou de quem está aqui e não lhe quer mal"""
    import gente
    it = _item(E, iid)
    if not it: sys.exit(f'não há essa peça ({iid}). Nada mudou.')
    d = it.get('dono')
    if d != eu:
        if d not in E['gente'] or not _R().aqui(E, eu, d): sys.exit(f"{it['nome']} não é sua, e o dono não está aqui. Nada mudou.")
        o = gente.opiniao(E, d, eu); o = o[0] if isinstance(o, tuple) else o
        if (o or 0) < 0: sys.exit(f"{_nm(E, d)} não lhe confia a peça. Nada mudou.")
    return it


# =====================================================================================================
# A CONDIÇÃO
# =====================================================================================================
def _diz_cond(E, c):
    n = c.get('alvo')
    return TO.CONDICAO_DIZ[c['k']].format(n=_nm(E, n)) + (f" ({E['lugares'][c['casa']]['nome']})" if c['k'] == 'casa' else '')


def _custa(E, eu, k): return ' não conta falta (você está solto), mas é mentira sua' if _R().solto(E, eu, k) else ' quebra o dever do lado (uma falta)'


def _contou(E, eu, k): return '' if _R().solto(E, eu, k) else '; a falta ficou contada'


def c_condicao(E, eu, pos, op):
    R = _R(); sim = 'sim' in pos; pos = [x for x in pos if x != 'sim']
    if not pos: sys.exit('uso: ramos.py condicao IID K [PESSOA] · condicao diz IID PESSOA · condicao cala IID PESSOA. K: ' + ', '.join(TO.CONDICAO_DIZ) + '. Nada mudou.')
    if pos[0] in ('diz', 'cala'):
        if 'condicao' not in R._lados(E['gente'][eu]): sys.exit('isso é de quem é da Condição. Nada mudou.')
        if len(pos) < 3: sys.exit(f'uso: ramos.py condicao {pos[0]} IID PESSOA. Nada mudou.')
        it = R._peca_minha(E, eu, pos[1]); c = _reg(E, pos[1]).get('cond')
        if not c: sys.exit(f"{it['nome']} não tem condição escrita. Nada mudou.")
        q = R._pessoa(E, eu, pos[2])
        if not R.aqui(E, eu, q): sys.exit(f'{_nm(E, q)} não está aqui para ouvir. Nada mudou.')
        if pos[0] == 'cala':
            if not sim: return f'Entregar {it["nome"]} a {_nm(E, q)} sem ler a condição{_custa(E, eu, 'condicao')}. Confirme: `ramos.py condicao cala {pos[1]} {pos[2]} sim`. Nada mudou.'
            R.ap(E, 'servico', [R.poe(f'ramos/lida/{pos[1]}', q)], f"{_nm(E, eu)} cala a condição", (eu, q))
            _falta(E, eu, 'condicao', 'entregou a peça sem ler a condição')
            return f"Calado. Pode entregar{_contou(E, eu, 'condicao')}."
        R.ap(E, 'servico', [R.poe(f'ramos/lida/{pos[1]}', q)], f"{_nm(E, eu)} lê a condição a {_nm(E, q)}", (eu, q))
        return f'Você lê em voz alta para {_nm(E, q)}: "{_diz_cond(E, c)}". Agora a peça pode ser entregue.'
    R._precisa(E, eu, 'condicao')
    if pos[0] == 'tira':
        if not R.solto(E, eu, 'condicao'): sys.exit('o que você grava não sai (só para quem ficou solto na Plena). Nada mudou.')
        if len(pos) < 2: sys.exit('uso: ramos.py condicao tira IID. Nada mudou.')
        it = R._peca_minha(E, eu, pos[1]); r = _reg(E, pos[1])
        if (r.get('cond') or {}).get('de') != eu: sys.exit(f"{it['nome']} não tem condição gravada por você. Nada mudou.")
        if not _banca(E, E['gente'][eu]['lugar'], 'forja'): sys.exit('aqui não há forja. Nada mudou.')
        if falta := _trabalha(E, eu, f'condicao_tira/{pos[1]}', 2, 'forjar', f"tira a condição de {it['nome']}"): return falta
        r.pop('cond'); R.ap(E, 'forjar', [_poe_reg(pos[1], r)], f"{_nm(E, eu)} tira a condição de {it['nome']}", (eu,))
        return f"{it['nome']} volta a valer sempre."
    if len(pos) < 2: sys.exit('uso: ramos.py condicao IID K [PESSOA]. Nada mudou.')
    iid, k = pos[0], pos[1]; it = R._peca_minha(E, eu, iid); p = E['gente'][eu]
    if k not in TO.CONDICAO_DIZ: sys.exit('não há essa condição. As que há: ' + ', '.join(TO.CONDICAO_DIZ) + '. Nada mudou.')
    if it.get('tipo') != 'arma' or it.get('cat', 0) < 1: sys.exit('a condição se grava em arma Incomum ou maior. Nada mudou.')
    r = _reg(E, iid)
    if r.get('cond'): sys.exit(f"{it['nome']} já tem condição escrita, " + (f'e sai com `ramos.py condicao tira {iid}`' if R.solto(E, eu, 'condicao') else 'e ela não sai') + '. Nada mudou.')
    _ocupada(E, iid)
    if not _banca(E, p['lugar'], 'forja'): sys.exit('aqui não há forja. Nada mudou.')
    alvo = None
    if k in ('nome', 'nunca'):
        if len(pos) < 3: sys.exit(f'diga quem: ramos.py condicao {iid} {k} PESSOA. Nada mudou.')
        alvo = R._pessoa(E, eu, pos[2])
    c = dict(k=k, alvo=alvo, cat=it.get('cat', 0), casa=p['lugar'], de=eu, dia=_hoje(E), rem=bool(R.remate(E, eu, 'condicao')))
    if not sim:
        return (f'{it["nome"]} passa a valer {_diz_cond(E, c)}: dentro, +{TO.COND_ACERTO.get(c['cat'], 1)} no acerto; fora, ferro comum (sem essência nem efeito). ' + (f'Sai com `ramos.py condicao tira {iid}`.' if R.solto(E, eu, 'condicao') else 'Não sai mais.')
                + (' Um golpe fora da condição cala a peça para sempre.' if c['rem'] else '') + f' 2 blocos. Confirme: `ramos.py condicao {iid} {k}{" " + pos[2] if alvo else ""} sim`. Nada mudou.')
    if falta := _trabalha(E, eu, f'condicao/{iid}', 2, 'forjar', f"grava uma condição em {it['nome']}"): return falta
    it = _item(E, iid)
    r['cond'] = c
    R.ap(E, 'forjar', [_poe_reg(iid, r)], f"{p['nome']} grava quando {it['nome']} vale", (eu,))
    return f'Gravado em {it["nome"]}: {_diz_cond(E, c)}.'


COMANDOS['condicao'] = c_condicao


# =====================================================================================================
# A RASPA
# =====================================================================================================
def _raspaveis(E, it):
    import materiais
    r = _reg(E, it['id']); out = []
    m = materiais.MAT.get(it.get('materia_de'))
    if m and m.get('defeito') and r.get('tirado') != 'defeito': out.append('defeito')
    if it.get('encantos'): out.append('encanto')
    if r.get('cond'): out.append('condicao')
    return out


def a_raspar(E, eu, dono=None):
    """(a peça, o que tirar) que alguém pede: a gravada a até 1 estrada, ou a de matéria ruim a até 3. Não a que falhou há menos de 28 dias"""
    import regiao
    R = _R(); d = regiao.saltos(E, E['gente'][eu]['lugar'], False); d[E['gente'][eu]['lugar']] = 0
    def serve(it, n): x = E['gente'].get(it.get('dono')) or {}; return x.get('estado') == 'vivo' and not x.get('jogador') and (dono is None or it['dono'] == dono) and (dono is not None or d.get(x.get('lugar'), 99) <= n) and (x.get('idade') or 25) >= 20 and _hoje(E) - R.le(E, f"ramos/raspa_falhou/{it['id']}", -99) >= 28
    import gente
    def confia(q): o = gente.opiniao(E, q, eu); return ((o[0] if isinstance(o, tuple) else o) or 0) >= 0      # quem lhe quer mal não entrega a peça (_peca_daqui)
    L = [it for _, it in sorted(E['itens']['itens'].items())]
    return next(((it, q) for q, n in (('encanto', 1), ('defeito', 3)) for it in L if serve(it, n) and q in _raspaveis(E, it) and confia(it['dono'])), None)


def _carrega(E, pid):
    L = (((E['gente'][pid].get('marca') or {}).get('ramo_tem')) or {}).get('raspa') or []
    return [x for x in L if _hoje(E) - x[1] < 7]


def _chance_raspa(E, eu, cat):
    import oficio
    k = oficio.conta(E, eu, cat, 'encanto', E['gente'][eu]['lugar'])
    return oficio.chance_de(k['contra'] - k['soma'], k.get('d4', 0))


def c_raspa(E, eu, pos, op):
    R = _R(); R._precisa(E, eu, 'raspa'); sim = 'sim' in pos; pos = [x for x in pos if x != 'sim']; p = E['gente'][eu]
    tem = _carrega(E, eu)
    if not pos: return 'Na mão: ' + (f'{tem[0][0]} tirado no Dia {tem[0][1]} (até o Dia {tem[0][1] + 6})' if tem else 'nada') + '. Uso: ramos.py raspa IID defeito|encanto|condicao · raspa poe IID'
    if pos[0] == 'poe':
        if not R.remate(E, eu, 'raspa'): sys.exit('pôr noutra peça é do remate (`ramos.py plena remate`). Nada mudou.')
        if len(pos) < 2: sys.exit('uso: ramos.py raspa poe IID. Nada mudou.')
        if not tem: sys.exit('você não leva nada raspado (o que se tira fica 7 dias). Nada mudou.')
        que, dia, de, dado = tem[0]; it = _peca_daqui(E, eu, pos[1]); iid = pos[1]
        if not _banca(E, p['lugar'], 'forja', 'encanto'): sys.exit('aqui não há forja nem mesa de runas. Nada mudou.')
        _ocupada(E, iid)
        ef = [R.pm(eu, 'ramo_tem', {'raspa': []})]
        if que == 'encanto':
            import tabelas_mundo as M
            if it.get('tipo') not in estado.COM_ENCANTO or len(it.get('encantos') or []) >= M.encantos_max(it.get('cat', 0)): sys.exit(f"{it['nome']} não leva este encanto. Nada mudou.")
            ef.append(['item', iid, 'encanto', 'grava', dict(dado)])
        else:
            r = _reg(E, iid)
            if it.get('tipo') != 'arma' or r.get('cond'): sys.exit('a condição só vai para outra arma que não tenha uma. Nada mudou.')
            r['cond'] = dict(dado, dia=_hoje(E)); ef.append(_poe_reg(iid, r))
        if falta := _trabalha(E, eu, f'raspa_poe/{iid}', 2, 'forjar', 'põe noutra peça o que tirou'): return falta
        R.ap(E, 'encantar', ef, f"{p['nome']} põe em {it['nome']} o que raspou", (eu,))
        return f"{it['nome']} recebeu: {que}."
    if len(pos) < 2: sys.exit('uso: ramos.py raspa IID defeito|encanto|condicao. Nada mudou.')
    iid, que = pos[0], pos[1]; it = _peca_daqui(E, eu, iid); cat = it.get('cat', 0)
    if que not in _raspaveis(E, it): sys.exit(f"em {it['nome']} não há isso a tirar (há: {', '.join(_raspaveis(E, it)) or 'nada'}). Nada mudou.")
    if tem: sys.exit(f'você ainda leva o que tirou ({tem[0][0]}, até o Dia {tem[0][1] + 6}): uma coisa de cada vez. Nada mudou.')
    u = R.le(E, f'ramos/raspa_falhou/{iid}', -99)
    if _hoje(E) - u < 28: sys.exit(f'essa peça não aceita outra raspagem antes do Dia {u + 28}. Nada mudou.')
    if not _banca(E, p['lugar'], 'forja', 'encanto'): sys.exit('aqui não há forja nem mesa de runas. Nada mudou.')
    _ocupada(E, iid)
    n = 4 * (cat + 1); chance = _chance_raspa(E, eu, cat)
    if not sim: return f"Tirar {que} de {it['nome']}: {n} blocos, {round(100 * chance)}% de sair. Se falhar, a peça não aceita outra raspagem por 28 dias. Confirme: `ramos.py raspa {iid} {que} sim`. Nada mudou."
    if falta := _trabalha(E, eu, f'raspa/{iid}/{que}', n, 'forjar', f"raspa {it['nome']}"): return falta
    it = _item(E, iid)
    if estado.sorte(E, f'ramos|raspa|{iid}').random() >= chance:
        R.ap(E, 'forjar', [R.poe(f'ramos/raspa_falhou/{iid}', _hoje(E))], f"{p['nome']} não consegue raspar {it['nome']}", (eu,))
        L = [f"Não saiu. {it['nome']} segue como estava, e só daqui a 28 dias se tenta de novo."]; devia = R.atual(E, eu).get('dev') or {}
        if devia.get('lado') == 'raspa' and devia.get('quem') == it.get('dono'): L += [f"{_nm(E, it['dono'])} viu o trabalho feito até o fim, e não cobra o que o ferro negou."] + _cumpre_ef(E, eu, 'raspa')      # o dever é tentar
        return '\n'.join(L)
    r = _reg(E, iid); dado = None; ef = []
    if que == 'defeito': r['tirado'] = 'defeito'; ef.append(_poe_reg(iid, r))
    elif que == 'encanto': dado = dict(it['encantos'][0]); ef.append(['item', iid, 'encanto', 'apaga', 0])
    else: dado = r.pop('cond'); ef.append(_poe_reg(iid, r))
    dono = it.get('dono'); devia = (R.atual(E, eu).get('dev') or {})
    ef.append(R.pm(eu, 'ramo_tem', {'raspa': [[que, _hoje(E), iid, dado]] if dado else []}))
    ef.append(['item', iid, 'historia', 'junta', f"Dia {_hoje(E)}: {p['nome']} raspou dela: {que}"])
    R.ap(E, 'forjar', ef, f"{p['nome']} raspa {it['nome']}", (eu,))
    L = [f"Saiu: {que}. {it['nome']} ficou sem."]
    if dado: L.append('Fica na sua mão por 7 dias: até lá você não raspa outra coisa e perde 1 de Defesa.')
    if devia.get('lado') == 'raspa' and devia.get('quem') == dono: L += _cumpre_ef(E, eu, 'raspa')
    return '\n'.join(L)


COMANDOS['raspa'] = c_raspa


# =====================================================================================================
# A OBRA DE NEVE
# =====================================================================================================
_NEVE = set()      # pid da obra que está abrindo com gelo (só dura o comando)


def _primavera_que_vem(d):
    import tabelas_mundo as M
    return ((d - 1) // M.ANO + 1) * M.ANO + 1


def _obras_neve(E, pid): return [o for o in E['itens'].get('obras', {}).values() if o.get('quem') == pid and o.get('ramo_neve')]


def c_neve(E, eu, pos, op):
    R = _R()
    if pos and pos[0] in ('diz', 'cala'):
        sim = 'sim' in pos; pos = [x for x in pos if x != 'sim']
        if 'neve' not in R._lados(E['gente'][eu]): sys.exit('isso é de quem é da Obra de Neve. Nada mudou.')
        if len(pos) < 3: sys.exit(f'uso: ramos.py neve {pos[0]} IID PESSOA. Nada mudou.')
        it = R._peca_minha(E, eu, pos[1]); r = _reg(E, pos[1])
        if not r.get('derrete'): sys.exit(f"{it['nome']} não é obra de neve. Nada mudou.")
        q = R._pessoa(E, eu, pos[2])
        if not R.aqui(E, eu, q): sys.exit(f'{_nm(E, q)} não está aqui para ouvir. Nada mudou.')
        if pos[0] == 'cala' and not sim: return f'Dar sem dizer o dia{_custa(E, eu, "neve")}. Confirme: `ramos.py neve cala {pos[1]} {pos[2]} sim`. Nada mudou.'
        R.ap(E, 'servico', [R.poe(f'ramos/lida/{pos[1]}', q)], f"{_nm(E, eu)} diz o dia da obra de neve", (eu, q))
        if pos[0] == 'cala': _falta(E, eu, 'neve', 'entregou obra de neve sem dizer o dia'); return f"Calado. Pode dar (vender não se vende){_contou(E, eu, 'neve')}."
        return f"Você diz a {_nm(E, q)}: \"{it['nome']} dura até o Dia {r['derrete']}\". Agora pode dar de presente (vender não se vende)."
    R._precisa(E, eu, 'neve'); p = E['gente'][eu]; sim = 'sim' in pos; pos = [x for x in pos if x != 'sim']
    if pos and pos[0] == 'guarda':
        if not R.remate(E, eu, 'neve'): sys.exit('guardar uma do degelo é do remate (`ramos.py plena remate`). Nada mudou.')
        if len(pos) < 2: sys.exit('uso: ramos.py neve guarda IID. Nada mudou.')
        it = R._peca_minha(E, eu, pos[1]); r = _reg(E, pos[1])
        if not r.get('derrete'): sys.exit(f"{it['nome']} não é obra de neve. Nada mudou.")
        ano = (_hoje(E) - 1) // 364
        if estado.estacao(E) != 'inverno': sys.exit('só se guarda no inverno. Nada mudou.')
        if R.le(E, f'ramos/neve_guarda/{eu}') == ano: sys.exit('já guardou uma neste inverno. Nada mudou.')
        r['derrete'] += 364
        R.ap(E, 'forjar', [_poe_reg(pos[1], r), R.poe(f'ramos/neve_guarda/{eu}', ano)], f"{p['nome']} guarda {it['nome']} do degelo", (eu,))
        return f"{it['nome']} dura até o Dia {r['derrete']}."
    if len(pos) < 2: sys.exit('uso: ramos.py neve TIPO CATEGORIA [familia=F] [material=M] ["Nome"]. Nada mudou.')
    import oficio
    if estado.estacao(E) != 'inverno': sys.exit('obra de neve é de inverno. Nada mudou.')
    if _obras_neve(E, eu): sys.exit(f"há uma obra de neve aberta ({_obras_neve(E, eu)[0]['id']}): uma por vez. Nada mudou.")
    kv = dict(x.split('=', 1) for x in pos[2:] if '=' in x); kv.update({k: v for k, v in (op or {}).items() if k in ('familia', 'material')})
    nome = next((x for x in pos[2:] if '=' not in x), None)
    peca = oficio.molde(pos[0], pos[1], nome, familia=kv.get('familia'), material=kv.get('material'))
    if peca['cat'] < 1 or peca['cat'] > 2: sys.exit('o gelo faz obra Incomum ou Rara. Nada mudou.')
    if oficio.mao(p, oficio.oficio_de(peca)) < oficio.O.MAO_DA_OBRA[peca['cat']]: sys.exit('a sua mão ainda não alcança essa categoria. Nada mudou.')
    if not _banca(E, p['lugar'], oficio.oficio_de(peca)): sys.exit('aqui não há oficina. Nada mudou.')
    if not sim: return (f'Obra de neve: sem matéria, com voz de gelo, derrete no Dia {_primavera_que_vem(_hoje(E))}. Ela NÃO SE VENDE a ninguém (loja, pessoa, encomenda, feira, penhor): só se dá de presente. '
                        f'2 blocos para buscar o gelo. Confirme: `ramos.py neve {" ".join(pos)} sim`. Nada mudou.')
    if R._passa(E, eu, 2, 'coletar', 'busca gelo limpo', esforco='pesado') < 2: return 'Parou no caminho: o gelo ficou lá.'
    antes = set(E['itens'].get('obras', {}))
    _NEVE.add(eu)
    try: out = oficio.forjar(E, eu, peca, blocos=0)
    finally: _NEVE.discard(eu)
    oid = next(iter(set(E['itens'].get('obras', {})) - antes), None)
    return (f"Obra de neve aberta ({oid}): sem matéria, nasce com voz de gelo e derrete no Dia {_primavera_que_vem(_hoje(E))}. Trabalhe com `oficio.py continua {oid}`, ainda no inverno.\n" + out.get('texto', ''))


COMANDOS['neve'] = c_neve


# =====================================================================================================
# O CALOR ALHEIO
# =====================================================================================================
def _essencia_que_da(E, it):
    """(essência, nível) que a peça pode dar: a da matéria ou a segunda; None se não há"""
    import essencias as ES, materiais
    L = [(n, e) for e, n, de in ES.da_peca(materiais.vista(E, it)) if de in ('matéria', 'segundo poder')]
    return (max(L)[1], max(L)[0]) if L else None


def c_calor(E, eu, pos, op):
    import materiais
    R = _R(); R._precisa(E, eu, 'calor_alheio'); p = E['gente'][eu]; sim = 'sim' in pos; pos = [x for x in pos if x != 'sim']
    if pos and pos[0] == 'tira':
        if not R.remate(E, eu, 'calor_alheio'): sys.exit('tirar a febre é do remate (`ramos.py plena remate`). Nada mudou.')
        if len(pos) < 2: sys.exit('uso: ramos.py calor tira PESSOA. Nada mudou.')
        q = R._pessoa(E, eu, pos[1])
        if not R.aqui(E, eu, q) or not (E['gente'][q].get('marca') or {}).get('u_doente'): sys.exit(f'{_nm(E, q)} não está aqui com febre. Nada mudou.')
        u = R.le(E, f'ramos/calor/{eu}', -99)
        if _hoje(E) - u < 28: sys.exit(f'só uma vez a cada 28 dias: a próxima no Dia {u + 28}. Nada mudou.')
        if not sim: return f'Tirar a febre de {_nm(E, q)}: 2 blocos, e custa 1 ano do seu corpo. Confirme: `ramos.py calor tira {pos[1]} sim`. Nada mudou.'
        if R._passa(E, eu, 2, 'servico', 'toma o calor de quem arde') < 2: return 'Parou no meio: a febre segue.'
        R.ap(E, 'variedade', [['pessoa', q, 'marca.u_doente', 'poe', None], ['pessoa', eu, 'marca.anos_a_mais', 'poe', ((p.get('marca') or {}).get('anos_a_mais') or 0) + 1], R.poe(f'ramos/calor/{eu}', _hoje(E))],
             f"{p['nome']} tira a febre de {_nm(E, q)}", (eu, q))
        L = _cumpre_ef(E, eu, 'calor_alheio') if (R.atual(E, eu).get('dev') or {}).get('quem') == q else []
        return '\n'.join([f'A febre largou {_nm(E, q)}. Você leva um ano a mais no corpo.'] + L)
    if len(pos) < 3 or pos[1] != 'para': sys.exit('uso: ramos.py calor IID para IID. Nada mudou.')
    a, b = pos[0], pos[2]; da = R._peca_minha(E, eu, a); rec = _peca_daqui(E, eu, b)
    if a == b: sys.exit('são a mesma peça. Nada mudou.')
    x = None if materiais.vista(E, da).get('gasto') else _essencia_que_da(E, da)
    if not x: sys.exit(f"{da['nome']} está calada: não tem o que dar. Nada mudou.")
    if rec.get('tipo') not in ('arma', 'armadura', 'escudo', 'amuleto', 'foco') or rec.get('cat', 0) < 1: sys.exit('só peça de luta Incomum ou maior recebe voz. Nada mudou.')
    if _peca_reg(E, b).get('tempera') or _peca_reg(E, b).get('segunda') or rec.get('segunda'): sys.exit(f"{rec['nome']} já tem segunda voz. Nada mudou.")
    _ocupada(E, a); _ocupada(E, b)
    if not _banca(E, p['lugar'], 'forja'): sys.exit('aqui não há forja. Nada mudou.')
    if da['dur'][1] < 2: sys.exit(f"{da['nome']} está fraca demais. Nada mudou.")
    v = R._voz(E, rec, rec['cat'], x[0], min(2, x[1]), 'calor'); perde = da['dur'][1] // 2
    if not sim: return (f"{da['nome']} dá {x[0]} a {rec['nome']}: 6 blocos, sem dado. {da['nome']} cala para sempre e a durabilidade máxima dela cai {perde}. "
                        f"{R._diz_voz(E, rec, v)} Confirme: `ramos.py calor {a} para {b} sim`. Nada mudou.")
    if falta := _trabalha(E, eu, f'calor/{a}/{b}', 6, 'forjar', f"passa o calor de {da['nome']} a {rec['nome']}"): return falta
    R.ap(E, 'forjar', [materiais.pe(a, 'muda', True), ['item', a, 'dur_max', 'soma', -perde], materiais.pe(b, 'tempera', v)], f"{p['nome']} tira o calor de {da['nome']}", (eu,))
    return f"{da['nome']} calou. {rec['nome']} ganhou {x[0]}" + ('' if v['n'] else ' (só no sinal)') + '.'


COMANDOS['calor'] = c_calor


# =====================================================================================================
# A PELE INTEIRA
# =====================================================================================================
def _carcaca(E, pid):
    """a espécie do último bicho que ele matou há até 7 dias, ou None"""
    L = [x for x in _R().le(E, f'ramos/carcaca/{pid}') or [] if _hoje(E) - x[1] <= 7]
    return L[-1][0] if L else None


def _couro(peca): return peca.get('tipo') == 'armadura' and peca.get('material') == 'couro'


@G.em('despojo', 55)
def _despojo(E, corpos, quem, lid, como):
    if not G.vale(E): return []
    esp = [c.get('especie') for c in corpos if c.get('especie') and estado.especie(c.get('especie')) and not c.get('chefe')]
    if not esp: return []
    ef = []
    for q in quem:
        if q in E['gente'] and _meu(E, q):
            L = [x for x in _R().le(E, f'ramos/carcaca/{q}') or [] if _hoje(E) - x[1] <= 7][-4:]
            ef.append(_R().poe(f'ramos/carcaca/{q}', L + [[e, _hoje(E)] for e in dict.fromkeys(esp)]))
    return ef


def c_deixa(E, eu, pos, op):
    R = _R(); R._precisa(E, eu, 'pele_inteira', agora=False)
    if estado.luta_aberta(E): sys.exit('há uma luta aberta. Nada mudou.')
    s = (E['gente'][eu].get('marca') or {}).get('caca'); lid = estado.onde(E, eu)
    import caca
    if not s or s.get('de') or not caca.bichos_de(E, lid): sys.exit('isso é numa saída ao ermo, com bicho por perto. Nada mudou.')
    L = _cumpre_ef(E, eu, 'pele_inteira')
    if not L: sys.exit('ainda é cedo: o dever não pede bicho nenhum agora. Nada mudou.')
    return '\n'.join(['Você deixa o bicho ir.'] + L)


COMANDOS['deixa'] = c_deixa


# =====================================================================================================
# O REMENDO
# =====================================================================================================
def _chaves(it): return [e.get('chave') for e in it.get('efeitos') or [] if isinstance(e, dict)]


def _poe_efeito(E, iid, k, ef, ja):
    """o efeito herdado entra num lugar livre, ou no lugar do último do sorteio. `ja`: os que já entraram agora. True se coube"""
    import oficio
    it = E['itens']['itens'][iid]; tem = [x for x in _chaves(it) if x not in ja]
    if k in _chaves(it): return False
    livre = it.get('efeitos_livres') or 0
    resto = _chaves(it) if livre else [x for x in _chaves(it) if not tem or x != tem[-1]]
    if not livre and not tem: return False
    if k not in oficio.efeitos_que_cabem(dict(it, efeitos=[{'chave': x} for x in resto], efeitos_livres=1)): return False
    if livre: ef += [['item', iid, 'efeitos_livres', 'soma', -1], ['item', iid, 'efeito', 'junta', dict(chave=k)]]
    else: ef += [['item', iid, 'efeito', 'tira', tem[-1]], ['item', iid, 'efeito', 'junta', dict(chave=k)]]
    return True


def c_remendo(E, eu, pos, op):
    R = _R(); R._precisa(E, eu, 'pano_velho', agora=False, sempre=True); p = E['gente'][eu]      # a armadura de couro não fecha sem o pedaço: durma o lado ou não
    if estado.luta_aberta(E): sys.exit('há uma luta aberta. Nada mudou.')
    if pos and pos[0] in ('devolve', 'diz'):
        d = R.atual(E, eu).get('dev') or {}
        if d.get('lado') != 'pano_velho' or not d.get('quem'): sys.exit('ninguém reconheceu pedaço nenhum. Nada mudou.')
        q = d['quem']
        if len(pos) < 2: sys.exit('uso: ramos.py remendo devolve IID · remendo diz PESSOA. Nada mudou.')
        if not R.aqui(E, eu, q): sys.exit(f'quem reconheceu o pedaço ({_nm(E, q)}) não está aqui. Nada mudou.')
        if pos[0] == 'diz':
            if R._pessoa(E, eu, pos[1]) != q: sys.exit(f'quem pergunta é {_nm(E, q)}. Nada mudou.')
            if R._passa(E, eu, 1, 'servico', 'conta por que ficou com o pedaço') < 1: return 'Parou: nada dito.'
            return '\n'.join([f'Você diz a {_nm(E, q)} por que o pedaço fica.'] + _cumpre_ef(E, eu, 'pano_velho'))
        it = R._peca_minha(E, eu, pos[1])
        if not _reg(E, pos[1]).get('remendos') and not any(x[0] == pos[1] for x in R.le(E, 'ramos/remendos') or []): sys.exit(f"{it['nome']} não é a veste remendada. Nada mudou.")
        if it.get('uso'): sys.exit('tire a peça antes. Nada mudou.')
        R.ap(E, 'servico', [['item', pos[1], 'dono', 'poe', q]], f"{p['nome']} devolve {it['nome']} a {_nm(E, q)}", (eu, q))
        return '\n'.join([f"{_nm(E, q)} leva {it['nome']}."] + _cumpre_ef(E, eu, 'pano_velho'))
    if len(pos) < 2: sys.exit('uso: ramos.py remendo OBRA IID[:EFEITO][,IID[:EFEITO]]. Nada mudou.')
    o = R._obra(E, eu, pos[0])
    if o['peca'].get('tipo') != 'armadura': sys.exit('remendo entra em armadura. Nada mudou.')
    if o.get('ramo_rem'): sys.exit('essa obra já leva os pedaços dela. Nada mudou.')
    L = []; vistos = []
    for parte in ','.join(pos[1:]).split(','):
        iid, _, k = parte.strip().partition(':')
        if not iid: continue
        it = R._peca_minha(E, eu, iid)
        if iid in vistos: sys.exit('a mesma peça duas vezes. Nada mudou.')
        if it.get('uso'): sys.exit(f"tire {it['nome']} antes. Nada mudou.")
        _ocupada(E, iid)
        if not it.get('dur') or it['dur'][0] > it['dur'][1] // 4: sys.exit(f"{it['nome']} ainda não está quebrada (precisa estar com 1/4 da durabilidade ou menos). Nada mudou.")
        if k and k not in _chaves(it): sys.exit(f"{it['nome']} não tem esse efeito (tem: {', '.join(_chaves(it)) or 'nenhum'}). Nada mudou.")
        if k:
            import oficio
            if k not in oficio.efeitos_que_cabem(dict(o['peca'], cat=o['cat'], efeitos=[], efeitos_livres=1)): sys.exit(f'esse efeito não cabe na armadura desta obra. Nada mudou.')
        vistos.append(iid); L.append([iid, k or None])
    if not L or len(L) > 2: sys.exit('são uma ou duas peças. Nada mudou.')
    R.ap(E, 'forjar', [['obra', o['id'], 'ramo_rem', 'poe', L]], f"{p['nome']} separa os pedaços velhos", (eu,))
    return ('Separado para a obra ' + o['id'] + ': ' + ', '.join(f"{_item(E, i)['nome']}" + (f' (dá {k})' if k else '') for i, k in L)
            + '. Quando ela fechar, essas peças somem nela; o efeito só entra se a peça nova tiver lugar para ele.')


COMANDOS['remendo'] = c_remendo


# =====================================================================================================
# O MOLDE (na Rua e Quebrado)
# =====================================================================================================
def _qual(it): return it.get('familia') or it.get('forma') or it.get('material') or ''
def _tipo(it): return [it.get('tipo'), _qual(it)]
def _comb(it): return f"{it.get('tipo')}~{_qual(it)}~{it.get('materia_de') or ''}"      # sem ponto: é chave
def _comb_diz(it): return f"{_qual(it) or it.get('tipo')} de {it.get('materia_de') or 'matéria sem nome'}"


def _soltos(E, pid): return [list(x) for x in _R().le(E, f'ramos/molde/{pid}') or []]
def _fechadas(E): return _R().le(E, 'ramos/moldes') or {}


def _copiavel(it):
    """o que um ferreiro ou coureiro do mundo faz para a loja: arma de forja ou veste de couro"""
    return (it.get('tipo') == 'arma' and it.get('familia') in T.FAMILIAS and not T.FAMILIAS[it['familia']].get('natural') and it.get('material') != 'couro') or _couro(it)


def _casa(E, pid): return (E['gente'][pid].get('marca') or {}).get('oficina_propria') or E['gente'][pid]['lugar']


def _perto(E, a, b, n=3):
    import regiao
    return a == b or regiao.saltos(E, a, False).get(b, 99) <= n


def _molde_do_mundo(E, q):
    """o molde que anda na rua de quem não é o jogador e é do Molde na Rua: a arma da mão dele (ou a família que a sorte fixa lhe dá)"""
    if (_RM().do_mundo(E, E['gente'][q]) or {}).get('lado') != 'molde_rua': return None
    return ['arma', estado.sorte_fixa(E, f'ramos|molde|{q}').choice(['espada', 'lança', 'machado', 'adaga', 'maça'])]


def pelo_molde(E, ferreiro, lid, it):
    """(gente.py) o ferreiro do mundo ia fazer `it` para a loja: se há um molde na rua a até 3 estradas, faz a peça PELO MOLDE (troca o tipo, não a categoria, nem a paga).
    Devolve (a peça, os efeitos que vão no MESMO evento, com o `item nasce` antes). Não nasce peça a mais, e nenhum dado a mais"""
    if not G.vale(E): return it, []
    R = _R(); h = _hoje(E); eu = estado.eu(E); cand = []
    couro = _couro(it)
    for q in ([eu] if eu in E['gente'] else []) + sorted(k for k, p in E['gente'].items() if k != eu and p.get('papel') == 'ferreiro' and p.get('estado') == 'vivo'):
        if q == ferreiro or h < R.le(E, f'ramos/molde_prox/{q}', 0): continue
        if q == eu:
            if not R.ativo(E, eu, 'molde_rua'): continue
            tp = next((x for x in reversed(_soltos(E, eu)) if (x[0] == 'armadura') == couro), None)
        else:
            tp = _molde_do_mundo(E, q)
            if tp and couro: tp = None
        if tp and _perto(E, _casa(E, q), lid): cand.append((q, tp)); break
    if not cand: return it, []
    import itens, materiais
    q, tp = cand[0]
    novo = itens.item('armadura', it['cat'], material='couro', onde=lid) if couro else itens.item('arma', it['cat'], familia=tp[1], onde=lid)
    for k in ('feito_por', 'teto_efeitos', 'efeitos_livres', 'cheios_livres'):
        if k in it: novo[k] = it[k]
    if it['dur'][0] < it['dur'][1]: novo['dur'][0] = max(1, round(novo['dur'][1] * it['dur'][0] / it['dur'][1]))
    novo.setdefault('feito_por', ferreiro)
    iid = f"i{E['itens']['seq'] + 1:04d}"
    n = R.le(E, f'ramos/copias_n/{q}', 0) + 1
    ef = [materiais.pe(iid, 'ramo', dict(copia_de=q)), R.poe(f'ramos/molde_prox/{q}', h + 28), R.poe(f'ramos/copias_n/{q}', n),
          R.poe('ramos/copias', (R.le(E, 'ramos/copias') or [])[-19:] + [[iid, q, ferreiro, lid, h]])]
    if q == eu:
        recado = []
        if n % 3 == 0:
            import caderno
            ef += caderno.aprende(E, eu, f'mao/molde-{ferreiro}', f"{_nm(E, ferreiro)}, {estado.em(E, lid)}, faz peça pelo meu molde.")
            recado.append(f"a {n}ª cópia do seu molde: você fica sabendo de {_nm(E, ferreiro)}, {estado.em(E, lid)} (no caderno)")
        if R.remate(E, eu, 'molde_rua') and estado.sorte_fixa(E, f'ramos|copia_boa|{iid}').randrange(4) == 0:
            ef.append(R.poe(f'ramos/jeito/{eu}', dict(tp=tp, de=_nm(E, ferreiro))))
            recado.append(f"{_nm(E, ferreiro)} mudou uma coisa no seu molde, para melhor: a sua próxima obra de {tp[1] or tp[0]} leva +2 no Processo")
        if recado: ef.append(R.poe('ramos/recado', (R.le(E, 'ramos/recado') or [])[-2:] + [[h, x, 0] for x in recado]))
    return novo, ef


def _copias_na_luta(S):
    """o inimigo também compra: 1 em 6 dos que enfrentam com arma quem soltou o molde traz a cópia, e sabe onde o molde é fraco"""
    for f in S['L']:
        tp = (f.get('ofi') or {}).get('solto')
        if not tp: continue
        fams = [x[1] for x in tp if x[0] == 'arma']
        for b in S['L']:
            if b['lado'] == f['lado'] or b.get('bicho') or b['estado'] != 'pe': continue
            x = S['itens'].get((b.get('arma') or {}).get('item')) or {}
            if not x or (fams and len(fams) == len(tp) and x.get('familia') not in fams): continue
            if hashlib.sha256(f"ramos|copia|{f['ofi']['dia']}|{f['nome']}|{b['nome']}".encode()).digest()[0] % 6 == 0:      # sorte fixa do par, sem gastar dado da luta
                b.setdefault('ofi', {})['copia'] = f['nome']
                _L().diz(S, f"    {b['nome']} conhece o molde de {f['nome']}: +1 no acerto contra quem o soltou")


def c_molde(E, eu, pos, op):
    R = _R(); p = E['gente'][eu]; sim = 'sim' in pos; pos = [x for x in pos if x != 'sim']
    uso = 'uso: ramos.py molde solta IID · molde refaz IID · molde diz PESSOA (Molde na Rua) · molde quebra IID · molde outra IID PESSOA ha|nao (Molde Quebrado). Nada mudou.'
    if not pos:
        L = [f'Na rua, pelo seu molde: {b or a}' for a, b in _soltos(E, eu)] + [f"Não se faz mais: {k.split('~')[1]} de {k.split('~')[2] or 'matéria sem nome'}" for k, v in _fechadas(E).items() if v.get('de') == eu]
        return '\n'.join(L or ['Nenhum molde seu solto nem quebrado.'])
    v = pos[0]
    if v in ('solta', 'refaz', 'diz') and 'molde_rua' not in R._lados(p): sys.exit('isso é de quem é do Molde na Rua. Nada mudou.')
    if v in ('quebra', 'outra') and 'molde_quebrado' not in R._lados(p): sys.exit('isso é de quem é do Molde Quebrado. Nada mudou.')
    if len(pos) < 2: sys.exit(uso)
    if v == 'solta':
        R._precisa(E, eu, 'molde_rua'); it = R._peca_minha(E, eu, pos[1])
        if it.get('feito_por') != eu or it.get('cat', 0) < 1 or not _copiavel(it): sys.exit('solta-se o molde de obra sua, Incomum ou maior, que um ferreiro do mundo faça: arma de forja ou veste de couro. Nada mudou.')
        _ocupada(E, pos[1])
        tp = _tipo(it)
        if tp in _soltos(E, eu): sys.exit('esse molde já está na rua. Nada mudou.')
        nome = tp[1] or tp[0]
        fim = '' if R.solto(E, p, 'molde_rua') else f': de {nome} você não faz mais nada acima da Rara'
        if not sim: return (f'O molde de {it["nome"]} vai para a rua, para sempre{fim}. A cada 28 dias um ferreiro a até 3 estradas faz a peça dele para a loja por esse molde (sem prata para você). ' +
                            ('' if R.solto(E, p, 'molde_rua') else 'E 1 em 6 dos que o enfrentarem com arma conhece o molde (+1 no acerto contra você). ') + f'1 bloco. Confirme: `ramos.py molde solta {pos[1]} sim`. Nada mudou.')
        if R._passa(E, eu, 1, 'servico', f"solta o molde de {it['nome']}") < 1: return 'Parou: o molde segue guardado.'
        R.ap(E, 'forjar', [R.poe(f'ramos/molde/{eu}', _soltos(E, eu) + [tp])], f"{p['nome']} solta um molde na rua", (eu,))
        return f'O molde de {nome} está na rua.'
    if v in ('refaz', 'diz'):
        if estado.luta_aberta(E): sys.exit('há uma luta aberta. Nada mudou.')
        d = R.atual(E, eu).get('dev') or {}
        if d.get('lado') != 'molde_rua' or not d.get('quem'): sys.exit('ninguém trouxe cópia nenhuma que falhou. Nada mudou.')
        q = d['quem']
        if not R.aqui(E, eu, q): sys.exit(f'quem ficou com a cópia quebrada ({_nm(E, q)}) não está aqui. Nada mudou.')
        if v == 'diz':
            if R._pessoa(E, eu, pos[1]) != q: sys.exit(f'o dono é {_nm(E, q)}. Nada mudou.')
            if R._passa(E, eu, 1, 'servico', 'diz diante do dono quem errou') < 1: return 'Parou: nada dito.'
            return '\n'.join([f'Você diz a {_nm(E, q)}, olhando a peça, quem errou.'] + _cumpre_ef(E, eu, 'molde_rua'))
        it = _item(E, pos[1])
        if not it or it.get('dono') != q or _reg(E, pos[1]).get('copia_de') != eu: sys.exit('essa não é a cópia que lhe trouxeram. Nada mudou.')
        bem = 'couro:0' if _couro(it) else 'metal:0'
        if (p.get('carga') or {}).get(bem, 0) < 1: sys.exit(f'falta 1 de {estado.nome_bem(bem)} na sua carga (ou responda com `ramos.py molde diz`). Nada mudou.')
        if not _banca(E, p['lugar'], 'forja', 'couro'): sys.exit('aqui não há oficina. Nada mudou.')
        if falta := _trabalha(E, eu, f'molde_refaz/{pos[1]}', 2, 'forjar', 'refaz de graça a cópia que falhou'): return falta
        it = _item(E, pos[1])
        R.ap(E, 'forjar', [['pessoa', eu, 'carga.' + bem, 'soma', -1], ['item', pos[1], 'dur', 'soma', it['dur'][1] - it['dur'][0]]], f"{p['nome']} refaz a cópia de {_nm(E, q)}", (eu, q))
        return '\n'.join([f"{it['nome']} está inteira de novo, na mão de {_nm(E, q)}."] + _cumpre_ef(E, eu, 'molde_rua'))
    if v == 'outra':
        if len(pos) < 4 or pos[3] not in ('ha', 'nao'): sys.exit('uso: ramos.py molde outra IID PESSOA ha|nao (há outra igual?). Nada mudou.')
        it = _item(E, pos[1])
        if not it or _reg(E, pos[1]).get('so_uma') is None or it.get('feito_por') != eu: sys.exit('essa não é uma das suas que nasceram só uma. Nada mudou.')
        q = R._pessoa(E, eu, pos[2])
        if not R.aqui(E, eu, q): sys.exit(f'{_nm(E, q)} não está aqui para perguntar. Nada mudou.')
        ha = any(i != pos[1] and _comb(x) == _comb(it) and x.get('cat', 0) >= 2 for i, x in E['itens']['itens'].items())
        mente = (pos[3] == 'ha') != ha
        if mente and 'minto' not in pos: sys.exit(f"{'há' if ha else 'não há'} outra igual: responder o contrário{_custa(E, eu, 'molde_quebrado')}. Confirme: `ramos.py molde outra {pos[1]} {pos[2]} {pos[3]} minto`. Nada mudou.")
        if R._passa(E, eu, 1, 'servico', 'responde se há outra') < 1: return 'Parou: nada dito.'
        if mente: _falta(E, eu, 'molde_quebrado', 'mentiu a quem perguntou se há outra'); return f"Você mente a {_nm(E, q)}{_contou(E, eu, 'molde_quebrado')}."
        return f"Você diz a {_nm(E, q)} a verdade: {'há outra' if ha else 'não há outra'}."
    if v == 'quebra':
        R._precisa(E, eu, 'molde_quebrado')
        if not R.remate(E, eu, 'molde_quebrado'): sys.exit('quebrar o molde de outro é do remate (`ramos.py plena remate`). Nada mudou.')
        it = R._peca_minha(E, eu, pos[1])
        if it.get('feito_por') == eu: sys.exit('é obra sua: quebra-se o molde de outro. Nada mudou.')
        if not it.get('materia_de'): sys.exit('ferro sem nome é de todos: só se quebra molde de matéria com nome. Nada mudou.')
        c = _comb(it)
        if (_fechadas(E).get(c) or {}).get('todos'): sys.exit('esse molde já está quebrado. Nada mudou.')
        if not _banca(E, p['lugar'], 'forja', 'couro'): sys.exit('aqui não há oficina. Nada mudou.')
        if not sim: return f'Quebrar o molde de {it["nome"]} ({_comb_diz(it)}): 8 blocos. Dali em diante NINGUÉM faz essa combinação: nem você, nem quem a inventou. Confirme: `ramos.py molde quebra {pos[1]} sim`. Nada mudou.'
        if falta := _trabalha(E, eu, f'molde_quebra/{pos[1]}', 8, 'forjar', f"estuda {it['nome']} até saber o molde"): return falta
        R.ap(E, 'forjar', [R.poe('ramos/moldes', dict(_fechadas(E), **{c: dict(de=eu, todos=True)}))], f"{p['nome']} quebra um molde", (eu,))
        return f'Quebrado: {_comb_diz(it)} não se faz mais.'
    sys.exit(uso)


COMANDOS['molde'] = c_molde


def _fecha_molde(E, pid, o):
    """o porquê de o molde não deixar abrir esta obra, ou None"""
    R = _R(); p = E['gente'][pid]; pc = o.get('peca') or {}
    x = _fechadas(E).get(_comb(pc))
    if x and (x.get('todos') or (x.get('de') == pid and o.get('cat', 0) >= 2 and R.fecha(E, p, 'molde_quebrado'))): return f'essa combinação ({_comb_diz(pc)}) não se faz mais: o molde foi quebrado'
    if o.get('cat', 0) >= 3 and R.fecha(E, p, 'molde_rua') and _tipo(pc) in _soltos(E, pid): return f'o molde de {_qual(pc) or pc.get("tipo")} é da rua: dele você não faz nada acima da Rara'
    return None


@G.em('obra.recusa', 57)
def _recusa_molde(E, pid, o):
    if not G.vale(E) or pid not in E['gente']: return None
    if o.get('tipo') == 'conserto': return 'essa peça nasceu só uma: não se conserta, nem por quem a fez' if o.get('iid') in E['itens']['itens'] and _reg(E, o['iid']).get('so_uma') and not (E['itens']['itens'][o['iid']].get('feito_por') == pid and _R().solto(E, pid, 'molde_quebrado')) else None      # o solto conserta a que ele fez
    return _fecha_molde(E, pid, o) if o.get('tipo') == 'forjar' and not o.get('id') else None


@G.em('obra.valor', 61)
def _valor_jeito(c, E, pid, o):
    if not G.vale(E) or not o or o.get('tipo') not in (None, 'forjar'): return c
    j = _R().le(E, f'ramos/jeito/{pid}')
    if j and _tipo(o.get('peca') or {}) == j['tp']:
        import oficio
        oficio.na_parte(c, 'processo', f"o jeito que {j['de']} mostrou", 2)
    return c


@G.em('obra.fechou', 62)
def _fechou_molde(E, pid, iid, o):
    if not G.vale(E) or pid not in E['gente'] or o.get('tipo') != 'forjar': return []
    R = _R(); ef = []; L = []; it = _item(E, iid) if iid else None; pc = o.get('peca') or {}
    j = R.le(E, f'ramos/jeito/{pid}')
    if j and _tipo(pc) == j['tp']: ef.append(R.poe(f'ramos/jeito/{pid}', None))
    if max(o.get('cat', 0), (it or {}).get('cat', 0)) >= 2 and 'molde_quebrado' in R._lados(E['gente'][pid]):      # o defeito: errou o dado, foi-se
        c = _comb(it or pc); m = _fechadas(E); livre = R.solto(E, pid, 'molde_quebrado')
        if not livre: ef.append(R.poe('ramos/moldes', dict(m, **{c: dict(m.get(c) or {}, de=pid)})))
        if it and livre: ef.append(_poe_reg(iid, dict(_reg(E, iid), so_uma=True))); L.append('Nasceu só uma: ninguém a copia.')
        elif livre: pass
        elif it:
            ef.append(_poe_reg(iid, dict(_reg(E, iid), so_uma=True))); L.append(f'Nasceu só uma: {_comb_diz(it)} Rara ou maior você não faz mais, e ela não se conserta.')
        else: L.append(f'A obra se perdeu, e o molde com ela: {_comb_diz(pc)} Rara ou maior você não faz mais.')
    if ef: R.ap(E, 'forjar', ef, f"o molde na obra de {E['gente'][pid]['nome']}", (pid,))
    return L


@G.em('obra.mostra', 57)
def _mostra_molde(E, pid, o):
    if not G.vale(E) or o.get('tipo') != 'forjar': return []
    L = []; p = E['gente'][pid]
    if max(o.get('cat', 0), 0) >= 2 and 'molde_quebrado' in _R()._lados(p): L.append('esta nasce só uma: ' + ('ninguém a copia' if _R().solto(E, p, 'molde_quebrado') else 'a combinação não se repete (nem se a obra falhar), e a peça não se conserta'))
    j = _R().le(E, f'ramos/jeito/{pid}')
    if j and _tipo(o.get('peca') or {}) == j['tp']: L.append(f"leva o jeito que {j['de']} mostrou: +2 no Processo")
    return L


@G.em('peca.feito', 60)
def _feito_copia(E, iid, que, onde):
    """o feito de uma cópia dá ao dono do molde metade da fama: 1 de fama a cada dois feitos"""
    if not G.vale(E): return None
    q = _reg(E, iid).get('copia_de') if iid in E['itens']['itens'] else None
    if q != estado.eu(E) or q not in E['gente']: return None
    import dons
    R = _R(); n = R.le(E, f'ramos/fama_copia/{q}', 0) + 1
    R.ap_s(E, 'variedade', [R.poe(f'ramos/fama_copia/{q}', n)] + (dons.fama(E, q, 1) if n % 2 == 0 else []), 'o feito de uma cópia do molde', (q,))
    return None


def _copia_falhou(E, eu, m):
    """o motivo do dever do Molde na Rua: alguém do lugar compra a cópia da prateleira (a prata vai para o lugar) e ela parte na mão. Devolve (quem, frase, efeitos) ou None"""
    import mercado
    R = _R(); h = _hoje(E)
    for iid, q, ferreiro, lid, d in R.le(E, 'ramos/copias') or []:
        it = _item(E, iid)
        if q != eu or d > h - 7 or not it or it.get('dono') or it.get('onde') != lid or it['dur'][0] <= 0: continue
        preco = max(1, int(mercado.valor(it)))
        quem = next((k for k, x in sorted(E['gente'].items()) if x.get('lugar') == lid and x.get('estado') == 'vivo' and not x.get('jogador') and k != ferreiro and (x.get('idade') or 25) >= 20 and x.get('moedas', 0) >= preco), None)
        if not quem: continue
        ef = [['pessoa', quem, 'moedas', 'soma', -preco], ['estoque', lid, 'prata', 'soma', preco], ['item', iid, 'dono', 'poe', quem], ['item', iid, 'onde', 'poe', None], ['item', iid, 'dur', 'soma', -it['dur'][0]],
              ['item', iid, 'historia', 'junta', f"Dia {h}: {_nm(E, quem)} a comprou, e ela partiu na mão"]]
        return quem, f'{_nm(E, quem)} comprou a cópia pelo seu molde ({it["nome"]}, {iid}) e ela partiu na mão', ef
    return None


# =====================================================================================================
# OS PONTOS DA OBRA
# =====================================================================================================
@G.em('obra.materia', 60)
def _materia(mat, E, pid, peca):
    return {} if pid in _NEVE else mat


@G.em('obra.abre', 60)
def _abre(E, pid, o, ef):
    if not G.vale(E): return
    R = _R()
    if pid in _NEVE: o['ramo_neve'] = True
    if o.get('tipo') == 'forjar' and 'pele_inteira' in R._lados(E['gente'][pid]) and _couro(o.get('peca') or {}) and (e := _carcaca(E, pid)): o['ramo_pele'] = e


@G.em('obra.recusa', 56)
def _recusa(E, pid, o):
    if not G.vale(E) or pid not in E['gente']: return None
    R = _R(); p = E['gente'][pid]
    forja = o.get('oficio') == 'forja' and o.get('tipo') in ('forjar', 'ajustar')
    if forja and R.fecha(E, p, 'neve') and estado.estacao(E) in ('primavera', 'verão'): return 'o seu lado não acende forja do degelo ao outono: só conserto e ensino'
    if o.get('ramo_neve') and estado.estacao(E) != 'inverno': return 'o gelo da obra se foi com o inverno (`oficio.py larga`)'
    if R.fecha(E, p, 'raspa') and (o.get('tipo') == 'gravar' or o.get('runa')): return 'o seu lado não grava mais nada: da sua mão sai limpo'
    if o.get('tipo') == 'gravar' and R.fecha(E, p, 'condicao') and _reg(E, o.get('item')).get('cond'): return 'peça com condição não recebe encanto'
    if o.get('tipo') == 'forjar' and not o.get('id') and not o.get('previa') and R.fecha(E, p, 'pele_inteira') and _couro(o.get('peca') or {}) and not _carcaca(E, pid):
        return 'o seu lado não corta couro de bicho que não matou há até 7 dias'
    return None


@G.em('obra.ate', 72)
def _ate(n, E, pid, o):
    if not G.vale(E) or o.get('tipo') != 'forjar': return n
    if o.get('ramo_neve') and estado.estacao(E) != 'inverno': return 0
    if _R().fecha(E, E['gente'][pid], 'pano_velho') and _couro(o.get('peca') or {}) and not o.get('ramo_rem'): return max(0, min(n, o['pede'] - o['blocos'] - 1))
    return n


@G.em('obra.mostra', 56)
def _mostra(E, pid, o):
    if not G.vale(E) or o.get('tipo') != 'forjar': return []
    L = []
    if o.get('ramo_neve'): L.append(f'obra de neve: derrete no Dia {_primavera_que_vem(_hoje(E))}' if estado.estacao(E) == 'inverno' else 'o gelo se foi: esta obra não anda mais (`oficio.py larga`)')
    if o.get('ramo_pele'): L.append(f"leva a pele de {o['ramo_pele']}")
    if o.get('ramo_rem'): L.append('pedaços velhos: ' + ', '.join((_item(E, i) or {}).get('nome', 'sumida') for i, _ in o['ramo_rem']))
    elif o.get('id') and _couro(o.get('peca') or {}) and _R().fecha(E, E['gente'][pid], 'pano_velho'): L.append(f"falta o pedaço velho para o último bloco: `ramos.py remendo {o['id']} IID` (ou `oficio.py larga {o['id']}`)")
    return L


@G.em('obra.fechou', 61)
def _fechou(E, pid, iid, o):
    if not G.vale(E) or pid not in E['gente']: return []
    R = _R(); L = []; h = _hoje(E)
    it = _item(E, iid) if iid else None
    if it is None: return []
    if _meu(E, pid):
        if o.get('tipo') == 'ajustar' and it.get('tipo') in ('armadura', 'escudo', 'amuleto'): _conta(E, pid, 'veste_refeita')
        if o.get('reforca'): _conta(E, pid, 'desfez')
        if o.get('tipo') == 'forjar' and _couro(it) and _carcaca(E, pid): _conta(E, pid, 'veste_sua_caca')
        if o.get('tipo') == 'forjar' and estado.estacao(E) == 'inverno': _conta(E, pid, 'obra_inverno')
    if o.get('tipo') != 'forjar': return L
    r = _reg(E, iid); ef = []
    if o.get('ramo_neve'):
        import materiais
        r['derrete'] = _primavera_que_vem(h)
        v = R._voz(E, it, it.get('cat', 0), 'gelo', 1, 'neve')
        ef += [materiais.pe(iid, 'tempera', v), R.poe('ramos/neve', (R.le(E, 'ramos/neve') or []) + [iid])]
        L.append(f"É de neve: voz de gelo{'' if v['n'] else ' (só no sinal)'}, e derrete no Dia {r['derrete']}.")
    if o.get('ramo_pele') and it.get('tipo') == 'armadura': r['pele'] = o['ramo_pele']; L.append(f"Leva a pele de {o['ramo_pele']}: a espécie escolhe outro antes de quem a veste.")
    herdou = []
    for velho, k in o.get('ramo_rem') or []:
        x = _item(E, velho)
        if not x or x.get('dono') != pid: L.append('Um dos pedaços velhos já não é seu: ficou de fora.'); continue
        if k:
            if k in _chaves(x) and _poe_efeito(E, iid, k, ef, herdou): herdou.append(k); L.append(f"De {x['nome']} veio {k}.")
            else: L.append(f"{x['nome']}: {k} não coube na peça nova; o pedaço ficou com você."); continue
        else: L.append(f"Um pedaço de {x['nome']} entrou.")
        ef.append(['item', iid, 'historia', 'junta', f"Dia {h}: leva um pedaço de {x['nome']}. " + ' / '.join((x.get('historia') or [])[-3:])])
        ef.append(['item', velho, 'some'])
        quem = x.get('feito_por')
        if quem and quem != pid: ef.append(R.poe('ramos/remendos', (R.le(E, 'ramos/remendos') or [])[-9:] + [[iid, quem, x['nome']]]))
    if herdou: r['remendos'] = herdou
    elif o.get('ramo_rem'): r.setdefault('remendos', [])
    if r != _reg(E, iid): ef.append(_poe_reg(iid, r))
    if ef: R.ap(E, 'forjar', ef, f"o lado de {E['gente'][pid]['nome']} na obra", (pid,))
    return L


@G.em('peca.mostra', 56)
def _peca(E, it, pid):
    if not G.vale(E) or not it.get('id'): return []
    r = _reg(E, it['id']); L = []
    if c := r.get('cond'): L.append(f'Tem uma condição gravada: {_diz_cond(E, c)}.')
    if r.get('derrete'): L.append(f"É de neve: dura até o Dia {r['derrete']}. Não se vende: só se dá.")
    if r.get('so_uma'): L.append('Nasceu só uma: ninguém a copia, ninguém a conserta.')
    if r.get('copia_de') in E['gente']: L.append(f"Foi feita pelo molde de {_nm(E, r['copia_de'])}.")
    if r.get('pele'): L.append(f"Leva a pele de {r['pele']}.")
    if r.get('tirado') == 'defeito': L.append('Alguém raspou dela o que ela cobrava.')
    if r.get('remendos') is not None: L.append('Tem um pedaço que já foi de outra peça.')
    return L


@G.em('peca.preco', 60)
def _preco(preco, E, lid, it):
    if not it.get('id') or not G.vale(E) or not _reg(E, it['id']).get('derrete'): return preco
    return preco / 4


@G.em('venda.recusa', 56)
def _venda(E, pid, iid, a_quem):
    if not G.vale(E) or pid not in E['gente']: return None
    R = _R(); p = E['gente'][pid]; r = _reg(E, iid)
    if neve_fechada(E, iid) and iid not in PRESENTE: return 'obra de neve não se vende a ninguém, nem vai em encomenda, feira ou penhor: só se dá de presente (`gente.py dar PESSOA ITEM`)'
    if a_quem == R.le(E, f'ramos/lida/{iid}'): return None
    if r.get('derrete') and R.fecha(E, p, 'neve'): return f'diga o dia antes (`ramos.py neve diz {iid} PESSOA`), ou entregue calado (`ramos.py neve cala {iid} PESSOA`: é falta)'
    if r.get('cond') and R.fecha(E, p, 'condicao'):
        if a_quem in E['lugares']: return 'peça com condição não vai à loja: quem a leva tem de ouvir (`ramos.py condicao diz IID PESSOA`)'
        return f'leia a condição antes (`ramos.py condicao diz {iid} PESSOA`), ou entregue calado (`ramos.py condicao cala {iid} PESSOA`: é falta)'
    return None


@G.em('prato.recusa', 56)
def _prato(E, pid, prato):
    if G.vale(E) and pid in E['gente'] and _R().fecha(E, E['gente'][pid], 'calor_alheio'): return 'o prato quente não lhe faz nada: é o seu lado'
    return None


@G.em('ermo.acaso', 56)
def _acaso(x, E, pid, lid):
    if not pid or not G.vale(E) or pid not in E['gente'] or estado.estacao(E) != 'primavera': return x
    import caca
    for it in estado.pecas(E, pid)['veste']:
        e = _reg(E, it['id']).get('pele')
        if e and e in caca.bichos_de(E, lid): return 1.0
    return x


# =====================================================================================================
# A LUTA
# =====================================================================================================
def _L():
    import luta
    return luta


@G.em('ficha.gente', 56)
def _ficha(E, p, F):
    """o que a luta precisa das peças: a condição (e o que dela só se sabe fora da luta), a pele, o remendo, a neve"""
    if not G.vale(E): return
    pid = F.get('id') or _R().pid_de(E, p)
    if pid not in E['gente']: return
    import regiao
    veste = estado.pecas(E, pid); o = {}
    todas = [x for v in veste.values() for x in (v if isinstance(v, list) else [v]) if x]
    for it in todas:
        r = _reg(E, it['id'])
        if c := r.get('cond'):
            o.setdefault('cond', {})[it['id']] = dict(c, dentro_casa=c['k'] != 'casa' or regiao.saltos(E, c['casa'], False).get(E['gente'][pid]['lugar'], 99) <= 1 or E['gente'][pid]['lugar'] == c['casa'],
                                                     meu=c['k'] != 'nome' or c.get('alvo') == pid, nome=_nm(E, c.get('alvo')))
        if r.get('pele'): o['pele'] = r['pele']
        if r.get('remendos') is not None and it.get('tipo') == 'armadura' and not (it.get('feito_por') == pid and _R().solto(E, pid, 'pano_velho')): o.setdefault('rem', []).append(it['id'])
        if r.get('derrete'): o.setdefault('neve', []).append(it['id'])
        if r.get('so_uma'): o.setdefault('so_uma', []).append(it['id'])
    if pid != estado.eu(E): _do_mundo(E, pid, todas, o)
    if _carrega(E, pid): o['leva'] = True
    if _R().ativo(E, pid, 'molde_rua') and _R().fecha(E, pid, 'molde_rua') and (tp := [x for x in _soltos(E, pid) if any(_tipo(it) == x for it in todas)]): o['solto'] = tp; o['dia'] = _hoje(E)
    if _R().ativo(E, pid, 'pele_inteira') and _R().remate(E, pid, 'pele_inteira'): o['pele_medo'] = True
    if o: F['ofi'] = o


def _do_mundo(E, pid, pecas, o):
    """o mundo também usa: quem não é o jogador e tem um destes lados (ramos_mundo.do_mundo) leva na luta o que o lado faz nas peças que veste no Livro"""
    k = (_RM().do_mundo(E, E['gente'][pid]) or {}).get('lado')
    if k == 'molde_quebrado': o.setdefault('so_uma', []).extend(x['id'] for x in pecas if x.get('cat', 0) >= 2 and x['id'] not in o.get('so_uma', []))
    elif k == 'condicao':
        for it in pecas:
            if it.get('tipo') == 'arma' and it.get('cat', 0) >= 1:
                o.setdefault('cond', {}).setdefault(it['id'], dict(k=('defende', 'sozinho', 'noite')[estado.sorte_fixa(E, f"ramos|cond|{it['id']}").randrange(3)], alvo=None, cat=it['cat'], rem=False, nome='ninguém'))
    elif k in ('pele_inteira', 'pano_velho'):
        couro = [it for it in pecas if _couro(it)]
        if not couro: return
        if k == 'pano_velho': o.setdefault('rem', []).extend(x['id'] for x in couro[:1] if x['id'] not in o.get('rem', []))
        else:
            import caca
            bichos = sorted(caca.bichos_de(E, E['gente'][pid]['lugar']) or ['lobo'])
            o.setdefault('pele', estado.sorte_fixa(E, f'ramos|pele|{pid}').choice(bichos))


def _dentro(S, f, c):
    k = c['k']
    if k == 'noite': return 'escuro' in (S.get('tempo') or [])
    if k == 'defende': return (S.get('ofi') or {}).get('primeiro') not in (None, f['lado'])
    if k == 'sozinho': return not any(o is not f and o['lado'] == f['lado'] and o['estado'] == 'pe' for o in S['L'])
    if k == 'casa': return c.get('dentro_casa', False)
    if k == 'nome': return c.get('meu', False)
    return True


def _iid(S, w):
    """o id no Livro da peça que esta arma é (na luta a peça tem outra chave)"""
    return (S['itens'].get((w or {}).get('item')) or {}).get('id')


def _cond_da_arma(S, f):
    w = f.get('arma') or {}; return (w.get('item'), ((f.get('ofi') or {}).get('cond') or {}).get(_iid(S, w)))


def _cala(S, f):
    """fora da condição a arma é ferro comum: sem essência e sem efeito; dentro, volta"""
    import armas_var
    iid, c = _cond_da_arma(S, f)
    if not c: return
    w = f['arma']; fora = not _dentro(S, f, c); calou = 'cond_ef' in f['ofi']
    if fora and not calou:
        f['ofi']['cond_ef'] = w.get('efeitos') or {}; w['efeitos'] = {}
        f.setdefault('av', {}).setdefault('calada', []).append(iid); armas_var.refaz(S, f)
    elif not fora and calou:
        w['efeitos'] = f['ofi'].pop('cond_ef')
        if iid in (f.get('av') or {}).get('calada', []): f['av']['calada'].remove(iid); armas_var.refaz(S, f)


@G.em('luta.abre', 56)
def _l_abre(S):
    if not any(f.get('ofi') for f in S['L']): return
    S['ofi'] = dict(primeiro=None)
    for f in S['L']:
        if f.get('ofi', {}).get('cond'): _cala(S, f)
    _copias_na_luta(S)
    for f in S['L']:
        if f.get('ofi', {}).get('pele_medo') and f.get('ofi', {}).get('pele'):
            for b in S['L']:
                if b.get('bicho') == f['ofi']['pele'] and b['lado'] != f['lado'] and b['estado'] == 'pe': _L()._moral(S, b, 'ramo_pele', cd=24)


@G.em('luta.rodada', 56)
def _l_rodada(S):
    if 'ofi' not in S: return
    for f in S['L']:
        if f.get('ofi', {}).get('cond'): _cala(S, f)


@G.em('luta.fixo', 56)
def _l_fixo(S, f, qual, w=None, alvo=None):
    o = f.get('ofi')
    if not o: return 0
    if qual == 'defesa' and o.get('leva'): return -1
    if qual == 'acerto' and o.get('copia') and alvo is not None and alvo['nome'] == o['copia']: return 1
    if qual == 'acerto' and o.get('cond') and w is not None:
        c = o['cond'].get(_iid(S, w))
        if c and _dentro(S, f, c) and not (c['k'] == 'nunca' and alvo is not None and alvo['nome'] == c['nome']): return TO.COND_ACERTO.get(c.get('cat'), 1)
    return 0


def _bateu(S, a, e, w):
    if S['ofi'].get('primeiro') is None: S['ofi']['primeiro'] = a['lado']
    iid = _iid(S, w); c = ((a.get('ofi') or {}).get('cond') or {}).get(iid)
    if c and c.get('rem') and (not _dentro(S, a, c) or (c['k'] == 'nunca' and e['nome'] == c['nome'])):
        S['ofi'].setdefault('quebrou', {})[iid] = [a['nome'], e['nome']]


@G.em('luta.golpeou', 56)
def _l_golpeou(S, a, e, w, dano, parte):
    if 'ofi' in S: _bateu(S, a, e, w)


@G.em('luta.errou', 56)
def _l_errou(S, a, e, w):
    if 'ofi' in S: _bateu(S, a, e, w)


@G.em('luta.protecao', 70)
def _l_prot(prot, S, a, e, w, pc):
    o = e.get('ofi')
    if not o or not o.get('rem') or not pc or _iid(S, pc) not in o['rem'] or not (S.get('gv') or {}).get('crit'): return prot
    x = S['itens'].get((w or {}).get('item')) or {}
    golpe = (T.FAMILIAS.get(x.get('familia')) or {}).get('golpe') if x.get('familia') else (w or {}).get('golpe')
    return prot * 0.75 if golpe == 'ponta' else prot


@G.em('luta.feitico', 56)
def _l_feitico(dano, S, a, e, k, elemento):
    o = e.get('ofi')
    if o and o.get('neve') and elemento == 'fogo' and 'ofi' in S:
        for iid in o['neve']:
            n = S['ofi'].setdefault('fogo', {}); n[iid] = n.get(iid, 0) + 1
    return dano


@G.em('luta.alvo', 57)
def _l_alvo(S, f, limpos):
    """o bicho: a espécie da pele escolhe outro; as outras escolhem quem a veste"""
    b = f.get('bicho')
    if not b or 'ofi' not in S or len(limpos) < 2: return None
    com = [x for x in limpos if (x[0].get('ofi') or {}).get('pele')]
    if not com: return None
    iguais = [x for x in com if x[0]['ofi']['pele'] == b]
    if iguais:
        outros = [x for x in limpos if x not in iguais]
        return min(outros, key=lambda x: abs(x[0]['x'] - f['x'])) if outros else None
    return min(com, key=lambda x: abs(x[0]['x'] - f['x']))


@G.em('luta.volta', 56)
def _l_volta(E, S, f, pid, ja):
    if not G.vale(E) or 'ofi' not in S or not f.get('ofi') or pid not in E['gente']: return []
    R = _R(); ef = []; o = f['ofi']
    import materiais
    for iid, n in (S['ofi'].get('fogo') or {}).items():
        if iid in (o.get('neve') or []) and n >= 3 and _item(E, iid): ef.append(['item', iid, 'some'])
    for iid, (quem, contra) in (S['ofi'].get('quebrou') or {}).items():
        if quem == f['nome'] and _item(E, iid):
            ef.append(materiais.pe(iid, 'muda', True))
            c = (o.get('cond') or {}).get(iid) or {}
            if c.get('de') in E['gente']: ef.append(R.poe('ramos/recado', (R.le(E, 'ramos/recado') or [])[-2:] + [[_hoje(E), f"a condição quebrou: {quem} bateu em {contra} fora dela, e a peça calou para sempre", 0]]))
    for iid in o.get('rem') or []:
        it = _item(E, iid); w = next((x for x in S['itens'].values() if x.get('id') == iid), None)
        if it and w and w.get('dur') and w['dur'][0] <= 0 and R.fecha(E, E['gente'][pid], 'pano_velho') and R.remate(E, pid, 'pano_velho'):
            r = _reg(E, iid); h = [k for k in r.get('remendos') or [] if k in _chaves(it)]
            if not h: continue
            r['remendos'] = [k for k in r['remendos'] if k != h[-1]]
            ef += [['item', iid, 'dur', 'soma', min(3, it['dur'][1])], ['item', iid, 'efeito', 'tira', h[-1]], _poe_reg(iid, r)]
    return ef


# =====================================================================================================
# A VIRADA (ramos.virada chama antes do que a parte 2 faz)
# =====================================================================================================
def virada(E, eu, L):
    R = _R(); h = _hoje(E)
    vivas = []
    for iid in R.le(E, 'ramos/neve') or []:
        it = _item(E, iid)
        if not it: continue
        r = _reg(E, iid)
        if r.get('derrete', 0) <= h:
            if R.ap_s(E, 'variedade', [['item', iid, 'some']], 'o degelo leva a obra de neve', (eu,)) is not None:
                if it.get('dono') == eu or it.get('feito_por') == eu: L.append(f"o degelo levou {it['nome']}")
            else: vivas.append(iid)
        else: vivas.append(iid)
    if R.le(E, 'ramos/neve') and vivas != R.le(E, 'ramos/neve'): R.ap_s(E, 'variedade', [R.poe('ramos/neve', vivas)], 'o degelo', (eu,))
    m = R.atual(E, eu)
    for k in [m.get('lado'), m.get('par2')]:
        if k == 'molde_rua' and not m.get('dev') and h >= (m.get('prox') or {}).get(k, h):
            x = R.le(E, f'ramos/motivo/{eu}/{k}')
            if not (x and x[0] >= h - 28) and (a := _copia_falhou(E, eu, m)): R.ap_s(E, 'variedade', a[2] + [R.poe(f'ramos/motivo/{eu}/{k}', [h, a[0], a[1]])], 'uma cópia falha', (eu, a[0]))
        if k in ('raspa', 'calor_alheio', 'pano_velho') and not m.get('dev'):
            x = R.le(E, f'ramos/motivo/{eu}/{k}')
            if x and x[0] >= h - 7: continue
            a = _motivo(E, eu, k)
            if a: R.ap_s(E, 'variedade', [R.poe(f'ramos/motivo/{eu}/{k}', [h, a[0], a[1]])], '(segredo do Mestre) há motivo', (eu,))


def _motivo(E, eu, k):
    """quem pede, se há motivo REAL no estado; senão None"""
    R = _R(); p = E['gente'][eu]
    import regiao
    d = regiao.saltos(E, p['lugar'], False); d[p['lugar']] = 0

    def gente(q, n): x = E['gente'].get(q) or {}; return x.get('estado') == 'vivo' and not x.get('jogador') and d.get(x.get('lugar'), 99) <= n and (x.get('idade') or 25) >= 20
    if k == 'raspa':
        if x := a_raspar(E, eu):
            it, que = x; q = it['dono']; return q, f"{_nm(E, q)} " + ('quer a peça gravada sem a letra' if que == 'encanto' else 'tem uma peça de matéria ruim e quer que lhe tirem o defeito') + f": {it['nome']} (`ramos.py raspa {it['id']} {que}`)"
    if k == 'calor_alheio':
        q = next((q for q, x in sorted(E['gente'].items()) if (x.get('marca') or {}).get('u_doente') and gente(q, 1)), None)
        if q: return q, f'{_nm(E, q)} arde em febre'
    if k == 'pano_velho':
        for iid, q, nome in R.le(E, 'ramos/remendos') or []:
            if _item(E, iid) and (_item(E, iid).get('dono') == eu) and gente(q, 3): return q, f'{_nm(E, q)} reconhece um pedaço de {nome}'
    return None
