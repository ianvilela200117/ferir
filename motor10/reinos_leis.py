"""reinos_leis.py — MOTOR 10, A ETAPA DA VARIEDADE, OS REINOS (área 12): AS LEIS E A LEI DA VEZ, O TOM, O CORDÃO, A LETRA DE OBRA, AS MOEDAS, GRUNDAR E AS MARÉS (o desenho, §6 a §9; as listas: tabelas_reinos_leis.py).
Parte de reinos.py, que a importa e chama (virada, mesa, voce, so_mestre, retomar, fatores, chegou, ver, COMANDOS); não entra em MODULOS. A regra e como narrar: projeto/etapa_variedade/regras/12_reinos_leis.md.

A PORTA DAS LEIS: crime(E, pid, k, viu=(), iid=, valor=, vitima=, r=) → linhas. Confere o reino, dá o aviso (e meia pena) no primeiro erro, a pena depois, e grava. Quem a chama: aqui, a luta fechada, a venda, a chegada e a virada;
fora daqui, a área dona do ato (7, 10, 15, 16), por reinos.crime. O que só acontece na narração (perguntar de onde veio, usar brasão, negar corda ao náufrago) o Mestre aplica: `reinos.py crime LEI`.
A PRATA: nada aqui a cria. Empréstimo e juro andam entre a bolsa e o cofre do reino; multa e troco, entre a bolsa e o caixa do lugar. Prego, claro, furada e nó são promessa, e não entram na conta.
O DEFEITO, A RESPOSTA E QUEM MAIS QUER de cada coisa: tabelas_reinos_leis.CONTRA, e a tela os diz antes da escolha."""
import sys, math, re
import ganchos as G
import tabelas_reinos as TR, tabelas_reinos_leis as TL
import reinos as R

ORV, QUI, GRU, MAR = R.IDS; BEL = R.HOJE


# ---------- o miúdo ----------
def _m(E, pid): return (E['gente'].get(pid) or {}).get('marca') or {}
def _dia(E): return E['relogio']['dia']
def _ano(E): return (_dia(E) - 1) % 364 + 1                 # o dia do ano, de 1 a 364
def _poe(pid, k, v): return ['pessoa', pid, 'marca.' + k, 'poe', v]
def _oc(E, k, d=None): return (E['mundo'].get('oculto') or {}).get(k, d)
def _nm(E, pid): return E['gente'][pid]['nome'] if pid in E['gente'] else TL.CASA.get(pid) or (E['lugares'].get(pid) or {}).get('nome') or (R.nome(E, pid) if pid in R.TODOS else str(pid))
def _de(E, k): n = _nm(E, k); return 'das ' + n[3:] if n[:3] == 'As ' else {'a ': 'da ', 'o ': 'do '}.get(n[:2], 'de ' + n[:2]) + n[2:]
def _em(E, r): return R.nome_em(E, r)
def _a(E, k): n = _nm(E, k); return {'a ': 'à ', 'o ': 'ao '}.get(n[:2], 'a ' + n[:2]) + n[2:]
def _moeda(b, n): return _s(n, 'letra de casa', 'letras de casa') if b == 'papel' else _s(n, b)
def _mao(p): m = p.get('maestria'); return m.get('forja', 0) if isinstance(m, dict) else 0
def _s(n, um, muitos=None): return f'{n} {um if n == 1 else muitos or um + "s"}'
def _ap(E, tipo, ef, pid, texto, lid=None):
    import estado; return estado.aplica(E, tipo, ef, onde=lid or E['gente'][pid]['lugar'], quem=[pid], texto=texto) if ef else None
def _nao(t): sys.exit(t + ' Nada mudou.')
def _num(x, que='quantos?'):
    try: n = int(x)
    except (TypeError, ValueError): n = 0
    return n if n > 0 else _nao(que)
def _aqui(E, pid, fazer):
    """a condição de todo ato: vivo, no lugar onde está, sem luta. (o lugar, o reino dele)"""
    import estado; p = estado.presente(E, pid, fazer); return p['lugar'], R.reino_de(E, p['lugar'])
def _gasta(E, pid, n, para):
    """n de prata da bolsa para um caixa (lugar) ou cofre (reino de fora)"""
    p = E['gente'][pid]
    if p['moedas'] < n: _nao(f"custa {n} de prata, e {p['nome']} tem {p['moedas']}.")
    return [['pessoa', pid, 'moedas', 'soma', -n], R.cofre_ef(para, n) if para in R.IDS else ['estoque', para, 'prata', 'soma', n] if para in E['lugares'] else ['pessoa', para, 'moedas', 'soma', n]]
def _caixa(E, lid): return int((E['lugares'][lid].get('estoque') or {}).get('prata', 0))
def _borda(E, r):
    """a vila de Belogar colada ao reino r, como ESTE mundo a tem (a parte da vida acha a mais perto, se o nome da tabela não existe)"""
    v = R.parte('vida'); return v.borda(E, r) if v else R.borda(r)
def _sub(pid, m, k, r, v):
    """marca.k[r] = v (None apaga; o que fica vazio some)"""
    d = {x: y for x, y in (m.get(k) or {}).items() if x != r}
    if v: d[r] = v
    return _poe(pid, k, d or None)
def _gente(E, lid, menos=()): return [k for k, q in E['gente'].items() if q.get('estado') == 'vivo' and q.get('lugar') == lid and k not in menos and q.get('papel') != 'criança']
def _pede(E, pid, ouv, degrau, o_que, a, preco='fica devendo um favor'):
    """a fala em dois passos: (None, a conta) sem `pede`; com ele, (ganhou, o texto)"""
    import fala
    if 'pede' not in a: return None, fala.conta_pedido(E, pid, ouv, degrau) + '\nPara pedir de verdade, o mesmo comando com `pede` no fim.'
    r, t = fala.pede(E, pid, ouv, degrau, o_que, preco_diz=preco); return bool(r['ganhou']), t
def _ess(it): import essencias; return essencias.da_peca(it)
def _ess_bem(b):
    """a essência de um bem da carga (só a matéria de nome tem: área 1), ou None"""
    import essencias; m = essencias._material(b.split(':')[0]); return (m or {}).get('essencia')
def _peca(E, iid, pid=None, sai=False):
    """a peça dele, conferida; `sai`: vai deixar a mão dele, e por isso não pode estar empenhada nem no meio de um pedido aberto"""
    it = E['itens']['itens'].get(iid)
    if not it or pid and it.get('dono') != pid: _nao(f'"{iid}" não é peça sua (o id dela, como em `itens.py`).')
    if sai: R.livre(E, pid, iid)
    return it
def _oculta(E, iid): return _oc(E, f'peca/{iid}') or {}
def _semana_usou(E, pid, k): x = _m(E, pid).get('semana_reino') or {}; return (x.get(k) or 0) if x.get('s') == _dia(E) // 7 else 0
def _semana_ef(E, pid, k, n): x = _m(E, pid).get('semana_reino') or {}; x = dict(x) if x.get('s') == _dia(E) // 7 else dict(s=_dia(E) // 7); return _poe(pid, 'semana_reino', {**x, k: (x.get(k) or 0) + n})
def _guia(E, pid, r, k): a = (_m(E, pid).get('guias') or {}).get(r, {}).get(k); return a is not None and a >= _dia(E)
def _guia_ef(E, pid, r, k, ate): m = _m(E, pid); g = {x: y for x, y in (m.get('guias') or {}).get(r, {}).items() if x != k}; return _sub(pid, m, 'guias', r, {**g, k: ate} if ate else g)
def veto(E, pid, r, k):
    """a pena `k` ainda corre no reino r? (None no registro: até limpar)"""
    v = (_m(E, pid).get('veto') or {}).get(r) or {}; return k in v and (v[k] is None or v[k] >= _dia(E))
def _veto_ef(E, pid, r, k, dias):
    m = _m(E, pid); v = dict((m.get('veto') or {}).get(r) or {}); v[k] = None if dias is None else max(_dia(E) + dias, v.get(k) or 0); return _sub(pid, m, 'veto', r, v)
def raspado(E, pid): return veto(E, pid, GRU, 'nome')


# ---------- AS LEIS: a porta única ----------
def _pagina(E, pid, r, k): x = TL.LEI[r][k]; return R.aprende(E, pid, r, 'lei_' + k, f"{x['nome']}: {x['crime']}. A pena: {x['pena']}. A saída: {x['saida']}")
def _meio(n, meia): return math.ceil(n / 2) if meia else n


def _grau(E, pid, r, k, g, fugiu=False):
    """detido (pego ali) ou procurado (fugiu, ou não estava): a conta dos papéis é da parte da vida. O credor não deixa prender quem lhe deve por grau 1 ou 2, em reino de trato com Quitânia"""
    import estado
    if g <= 0 or r == QUI: return []
    lid = estado.onde(E, pid)
    if g <= 2 and not fugiu and r != QUI and faixa(E, pid)[1] in TL.SEGURO and R.estado_par(E, *sorted((r, QUI))) in ('trato', 'aliados'):
        return [f'Um homem de Quitânia levanta o cordão {_de(E, pid)} e conta os nós em voz alta. O credor responde por quem lhe deve: ninguém o prende por isso.']
    v = R.parte('vida'); foge = fugiu or not E['gente'][pid].get('jogador') or R.reino_de(E, lid) != r
    if v and v.cidadao(E, pid, r) and r != BEL:             # o cidadão é julgado antes de punido
        _ap(E, 'reino', v.acusa(E, pid, r, g, k), pid, f"{_nm(E, pid)} é acusado {_em(E, r)}"); return [f"É da terra: acusado, e julgado antes de punido. A pena, se perder: {TL.GRAU_DIZ[g]}. Contesta-se em 14 dias (`reinos.py jura {r[2:]} contesta`)."]
    if v and not foge:
        if v._guardado(E, pid): return []      # (variedade) a cela da área 15 também
        _ap(E, 'reino', v.prende(E, pid, r, g, k), pid, f"{_nm(E, pid)} é detido {_em(E, r)}")
        return [t] if (t := v.detido_diz(E, pid)) else []      # (variedade) nos graus 2 e 3 a cela é de `tramas.py cela`
    pr = (_m(E, pid).get('procurado') or {}).get(r) or {}
    _ap(E, 'reino', v.procura(E, pid, r, g, k) if v else [_sub(pid, _m(E, pid), 'procurado', r, dict(pr, g=max(g, pr.get('g') or 0), por=k, desde=_dia(E)))], pid, f"{_nm(E, pid)} passa a ser procurado {_em(E, r)} ({R.pena(g)})")
    return [f'{_nm(E, pid)} passa a ser procurado {_em(E, r)}, com {R.pena(g)}: {TL.GRAU_DIZ[g]}.']


def crime(E, pid, k, viu=(), iid=None, valor=0, vitima=None, r=None, lid=None, fugiu=False):
    """A PORTA DAS LEIS (o topo do arquivo). viu: quem viu. iid: a peça do crime. valor: o que se levou, o preço da peça, ou o que se cobrou. vitima: o id de quem sofreu. Lei que não é do reino do lugar: []"""
    import estado
    if not R.vale(E) or pid not in E['gente'] or E['gente'][pid]['estado'] != 'vivo': return []
    lid = lid or estado.onde(E, pid); r = r or R.reino_de(E, lid); x = (TL.LEI.get(r) or {}).get(k)
    if not x or not x['f'] or x['f'].get('fora'): return []
    if r == MAR and k == 'perguntar' and da_vez(E) == 'nome': return []
    m = _m(E, pid); f = x['f']; nm = _nm(E, pid); av = (m.get('avisado') or {}).get(r) or []; meia = x['aviso'] and k not in av
    if m.get('perdao_mares') and r == MAR and k != 'calar_sino':
        _ap(E, 'reino', [_poe(pid, 'perdao_mares', None)], pid, f'o porto devia um sino a {nm}, e paga: perdoa {x["nome"]}'); return [f'O porto ainda ouve o sino que {nm} refez, e olha para o outro lado: perdoado. Uma vez.']
    if _guia(E, pid, r, 'lei_' + k): return []               # a Mesa dos Doze adormeceu esta lei para ele (a guia de uma lei)
    ef = [] if k in av else [_sub(pid, m, 'avisado', r, av + [k])]; ef += _pagina(E, pid, r, k); L = []; g = max(1, int(valor) - 1) if k == 'teto' and valor else f.get('grau', 0)
    if f.get('grau_se') == 'ramo' or f.get('grau_se') == 'rei': g = (0 if meia else 1 if f['grau_se'] == 'ramo' else 2)
    elif meia: g = max(0, g - 1)
    tem = E['gente'][pid]['moedas']; cx = lid if lid in E['lugares'] and E['lugares'][lid].get('pop') else R.perto(E, r) if r in R.IDS else E['gente'][pid]['lugar']
    if isinstance(f.get('multa'), (int, str)):
        n = {'preço': valor, 'dobro': 2 * valor}.get(f['multa'], f['multa']); n = _meio(math.ceil(n), meia); q = min(n, tem)
        if q: ef += [['pessoa', pid, 'moedas', 'soma', -q], ['estoque', cx, 'prata', 'soma', q]]; L.append(f'multa de {q} de prata')
        if n > q and r != QUI: g = max(g, 1); L.append(f'faltaram {n - q}, e quem não paga, fica')
    if f.get('furadas'):
        n = _meio(f['furadas'], meia); q = min(n, m.get('furadas') or 0); falta = n - q; c = min(tem, falta * 10)
        if q: ef.append(_poe(pid, 'furadas', (m.get('furadas') or 0) - q or None))
        if c: ef += [['pessoa', pid, 'moedas', 'soma', -c], ['estoque', cx, 'prata', 'soma', c]]
        L.append(f'paga {q} furadas' + (f' e {c} de prata no lugar das outras' if c else ''))
        if k == 'fogo_no_cais': g = 0 if falta * 10 <= tem else 2      # 14 dias de remo OU as furadas
    if f.get('veto'):
        o, dias = f['veto']; ef += _raspa(E, pid)[:1] + _raspa(E, pid)[2:] if o == 'nome' and not meia and m.get('nome_pedra') else []; ef.append(_veto_ef(E, pid, r, o, None if dias is None else _meio(dias, meia)) if not (meia and dias is None) else None)
        if not (meia and dias is None): L.append(VETO_DIZ[o] + ('' if dias is None else f', até o Dia {_dia(E) + _meio(dias, meia)}'))
    if f.get('tom') and m.get('tom'): ef.append(_poe(pid, 'tom', dict(m['tom'], cai=_dia(E) + _meio(f['tom'], meia)))); L.append('o tom desce um')
    if k == 'mao_aberta' and valor: q = min(tem, _meio(2 * valor, meia)); ef += [['pessoa', pid, 'moedas', 'soma', -q], ['estoque', cx, 'prata', 'soma', q]] if q else []; L.append(f'devolve {q} de prata, o dobro do cobrado')
    it = E['itens']['itens'].get(iid) if iid else None
    if f.get('toma') and it and not meia:
        dono = it.get('dono'); ef += ([['item', iid, 'dono', 'poe', None]] if dono else []) + [['item', iid, 'onde', 'poe', cx], ['item', iid, 'historia', 'junta', f"Dia {_dia(E)}: tomada {_em(E, r)} ({x['nome']})"]]; L.append(f"{it['nome']} fica com o reino")
        if f['toma'] == 'ano': ef += [['mundo', 'oculto', 'reinos/retido', 'poe', {**(_oc(E, 'reinos/retido') or {}), iid: [pid, _dia(E) + 364]}]]; L[-1] += ', por um ano'
    if f.get('quebra') and it and not meia: ef.append(['item', iid, 'dur', 'soma', -it['dur'][0]]); L.append(f"{it['nome']} é quebrada ali mesmo")
    if f.get('ferida') and not meia: ef.append(['ferida', pid, 'abre', 'pernas', False]) if _ferida_ok(E, pid) else None; L.append('uma maré atado à estaca')
    if f.get('expoe') and m.get('furadas') and not meia: ef.append(_poe(pid, 'furadas', None)); L.append('perde as furadas que tem')
    if f.get('falso'): ef.append(_poe(pid, 'pregos', dict(m.get('pregos') or {}, falso=True, chama=None))); L.append('mão falsa: prego seu não vale mais em Grundar, até pagar em dobro (`prego paga`)')
    if f.get('no') == 'triplo' or f.get('no') == 'sangue':
        n = _meio(math.ceil(3 * valor if f['no'] == 'triplo' else valor), meia); de = vitima if f['no'] == 'triplo' and vitima in E['gente'] else 'casa_mae'
        if n: ef.append(_poe(pid, 'nos', {**(m.get('nos') or {}), _no_id(m): dict(de=de, valor=n, juro=TL.NO['juro'], vence=_dia(E) + (28 if f['no'] == 'triplo' else TL.NO['prazo']), desde=_dia(E), penhor=None, tipo='furto' if f['no'] == 'triplo' else 'sangue')})); L.append(f'um nó de {n} no cordão, a favor {_de(E, de)}')
    if f.get('nos') and m.get('nos') and not meia: ef.append(_poe(pid, 'nos', {i: dict(n, vence=min(n['vence'], _dia(E))) for i, n in m['nos'].items()})); L.append('todos os nós no reino vencem hoje')
    if f.get('letras') and not meia:
        for i, l in letras(E, pid): ef.append(['mundo', 'oculto', f'letra/{i}', 'poe', dict(l, ate=min(l.get('ate') or 10 ** 9, _dia(E) + 7), fase='aceita')])
    if viu:
        import gente
        for q in viu:
            if q in E['gente']: ef += gente.lembra(E, q, pid, x['nome'] + ', diante de mim', -1)
    ef = [e for e in ef if e]
    if ef: _ap(E, 'reino', ef, pid, f"{x['nome']} ({R.nome(E, r)}): {nm} " + ('é avisado' if meia else 'paga a pena') + (': ' + '; '.join(L) if L else ''), lid)
    cab = f"A LEI, {x['nome']}: {x['crime']}."
    out = [f"{cab} Foi a primeira vez: aviso" + (f", e meia pena ({'; '.join(L)})" if L else '') + f". A saída: {x['saida']}." if meia else f"{cab} " + ('; '.join(L)[:1].upper() + '; '.join(L)[1:] + '. ' if L else '') + f"A saída: {x['saida']}."]
    v = R.parte('vida')
    if v and not meia and not fugiu: _ap(E, 'reino', v.cobra_fiador(E, pid, r), pid, f'quem respondeu por {nm} paga pelo erro novo')
    if k == 'corda': return out + _corda(E, pid, iid)
    if k == 'rol' and it and not meia: out += _rol_toma(E, pid, iid)
    return out + _grau(E, pid, r, k, g, fugiu)


VETO_DIZ = dict(pedido='mordaça: sem pedido de degrau médio ou maior no reino', mana='a Mana vale metade', muro='dorme fora do muro', ramo='o nome riscado: o ofício é recusado no reino', marca='a casa põe o nome dele em obra dos outros: a dele vale um quinto a menos', obra='sem abrir obra',
                toque='sem Toque', nome='o nome raspado da pedra', barco='nenhum barco o leva', tom='o tom, um abaixo')
def _ferida_ok(E, pid): return not any(f.get('parte') == 'pernas' for f in E['gente'][pid].get('feridas') or [])


def _corda(E, pid, iid):
    """a corda: a sentença nunca se cumpre sem as três saídas na mesa. Calar é fugir: ninguém espera a corda sentado"""
    import caixa
    d = _dia(E); m = _m(E, pid); p = E['gente'][pid]; it = E['itens']['itens'].get(iid) if iid else None
    if not p.get('jogador'): return _grau(E, pid, ORV, 'corda', 3, True)
    veio = (it or {}).get('feito_por'); veio = veio if veio in E['gente'] and veio != pid and E['gente'][veio]['estado'] == 'vivo' else None
    larga = _larga_ef(E, pid, iid)
    conta = [_sub(veio, _m(E, veio), 'procurado', ORV, dict(g=3, por='corda', desde=d))] if veio else []
    reg, ch, pq = _regente(E, pid); solta = [_poe(pid, 'detido', None)]; pr = _sub(pid, m, 'procurado', ORV, dict(g=3, por='corda', desde=d, premio=300)); certo = ch >= 100
    b = f'{_nm(E, reg)} responde por você: larga o que cala, e fica devendo um favor a quem não esquece' if certo else f'espera que um regente responda por você: ' + (f'{_nm(E, reg)} ainda não disse nada (`reinos.py regente`: a fala, {ch} em 100)' if reg else f'? ({pq})') + '. Sem quem responda até o dia da corda, resta fugir'
    x = caixa.nova(E, PORTADOR_CORDA, 'a sua resposta, antes da corda', d + 7, dict(a='entrega o que cala, e diz de quem veio' + (f" ({E['gente'][veio]['nome']} passa a ser caçado)" if veio else ' (diz o que sabe)'), b=b, c='foge: procurado em Orvália, com prêmio pela cabeça'),
               dict(a=larga + conta + solta, b=larga + solta + _favor_ef(E, pid, reg) if certo else [], c=solta + [pr]), 'c', motivo='a sentença cumpre-se em 7 dias; as três saídas estão abertas')
    _ap(E, 'reino', [_poe(pid, 'detido', dict(r=ORV, onde=p['lugar'], ate=d + 14, desde=d, por='corda', g=3, **({'cx': x} if x else {}), **({'iid': iid} if it else {})))], pid, f"{p['nome']} é preso em Orvália: a corda, em 7 dias")
    return ['Preso. A corda é em 7 dias, e há três saídas na mesa: entregar e dizer de quem veio; um regente que responda; fugir.' + ('' if certo else f' O regente ainda é "?": ' + (f'`reinos.py regente` diz a conta da fala com {_nm(E, reg)}.' if reg else pq + '.'))]


def _larga_ef(E, pid, iid):
    """o que cala a magia sai da mão dele: a peça do crime, e a carga de vazio"""
    p = E['gente'][pid]; it = E['itens']['itens'].get(iid) if iid else None
    return ([['item', iid, 'dono', 'poe', None], ['item', iid, 'onde', 'poe', p['lugar']]] if it and it.get('dono') == pid else []) + [['pessoa', pid, 'carga.' + b, 'soma', -q] for b, q in (p.get('carga') or {}).items() if q and _ess_bem(b) == 'vazio']


def _regente(E, pid):
    """(o regente que pode responder por ele, a chance em 100, o que falta). Regente: gente viva de tom de canto alto em Orvália, menos quem carrega a corda. Quem tem tom de canto, ou sete curas dadas, é ouvido por direito; os outros, pela fala"""
    m = _m(E, pid); g = tom_de(E, pid); X = TL.REGENTE; import tabelas as T
    if m.get('favor_deve'): return None, 0, f"ele já deve um favor {_a(E, next(iter(m['favor_deve'])))}: ninguém responde duas vezes"
    reg = min((k for k, q in E['gente'].items() if q.get('estado') == 'vivo' and k != pid and k != 'severo_luzarte' and tom_de(E, k) >= X['tom'] and R.reino_de(E, q['lugar']) == ORV), key=lambda k: (-tom_de(E, k), k), default=None)
    if not reg: return None, 0, 'não há regente ao alcance do recado'
    if g >= X['direito'] or len((m.get('curas') or {}).get('dei') or []) >= TL.CURA['isenta'] or _isento(E, pid): return reg, 100, ''
    A = E['gente'][pid].get('atributos') or {}; return reg, max(X['piso'], min(X['teto'], X['base'] + X['bonus'] * T.bonus(A.get('Carisma', A.get('Vontade', 10))) + X['por_tom'] * g)), ''


def _favor_ef(E, pid, reg):
    """o favor nasce com o dia em que será cobrado, que ele não sabe"""
    import estado; return [_poe(pid, 'favor_deve', {reg: dict(desde=_dia(E), quando=_dia(E) + estado.sorte(E, f'reinos|favor|{pid}').randint(*TL.REGENTE['volta']))})]


def regente(E, pid, a):
    """preso pela corda: a conta da fala com um regente, e `regente pede` (uma vez por prisão). Devendo: `regente entrega ITEM`, a obra que paga o favor"""
    import estado
    m = _m(E, pid); x = m.get('detido') or {}; F = m.get('favor_deve') or {}; X = TL.REGENTE
    if a and a[0] == 'entrega':
        q, f = next(iter(F.items()), (None, None)); q or _nao('ele não deve favor a regente nenhum.')
        if not f.get('cx'): _nao(f'{_nm(E, q)} ainda não cobrou: o favor é o que se pedir, no dia em que se pedir.')
        _aqui(E, pid, 'entregar a obra'); it = _peca(E, a[1] if len(a) > 1 else '', pid, sai=True)
        if it.get('feito_por') != pid or it['cat'] < X['cat'] or it.get('uso') or it['dur'][0] < it['dur'][1]: _nao('é uma obra da mão dele, Incomum ou melhor, inteira e fora de uso.')
        import gente
        _ap(E, 'servico', [['item', a[1], 'dono', 'poe', q], ['item', a[1], 'historia', 'junta', f'Dia {_dia(E)}: paga um favor de {_nm(E, pid)}'], _poe(pid, 'favor_deve', None)] + _fecha(E, f['cx'], 'a') + ([R.disse_ef('favor')] if R.disse(E, 'favor') else []) + gente.lembra(E, q, pid, 'pagou o favor da corda com obra', 1), pid, f"{_nm(E, pid)} paga o favor {_a(E, q)}, com {it['nome']}"); _quita(E)
        return f"{it['nome']} vai {_a(E, q)}. O favor está pago."
    if x.get('por') != 'corda':
        q, f = next(iter(F.items()), (None, None))
        return 'Ele não deve favor a regente nenhum.' if not q else f"Deve um favor {_a(E, q)}, que respondeu por ele diante da corda. " + (f"Cobrado: `regente entrega ITEM` (uma obra sua, Incomum ou melhor)" + (f", até o Dia {f['ate']}." if f.get('ate') else '.') if f.get('cx') else 'Ninguém disse ainda o que é, nem quando.')
    reg, ch, pq = _regente(E, pid)
    if not reg: return f'Um regente: ? ({pq}).'
    if x.get('pediu'): _nao(f'{_nm(E, reg)} já respondeu, e foi não.')
    if 'pede' not in a: return f"{_nm(E, reg)} pode responder por ele: {ch if ch < 100 else 'por direito, sem dado: 100'} em 100. Ganhou: larga o que cala, sai solto, e deve um favor, cobrado entre {X['volta'][0]} e {X['volta'][1]} dias depois. Perdeu: sobram as outras duas saídas. Uma vez por prisão: `regente pede`."
    ok = ch >= 100 or estado.sorte(E, f'reinos|regente|{pid}').randint(1, 100) <= ch
    if not ok: _ap(E, 'fala', [_poe(pid, 'detido', dict(x, pediu=True))], pid, f'{_nm(E, reg)} não responde por {_nm(E, pid)}'); return f'{_nm(E, reg)} manda dizer que não. ({ch} em 100.) Restam entregar, ou fugir.'
    _ap(E, 'fala', _larga_ef(E, pid, x.get('iid')) + [_poe(pid, 'detido', None)] + _favor_ef(E, pid, reg) + _fecha(E, x.get('cx'), 'b'), pid, f'{_nm(E, reg)} responde por {_nm(E, pid)}, que sai solto e devendo'); _quita(E)
    return f'{_nm(E, reg)} responde por ele. ({ch} em 100.) O que cala fica com a Torre, e ele sai solto, devendo um favor.'


def _corda_virada(E, pid):
    """o dia da corda chegou e ninguém respondeu por ele (escolheu esperar um regente que não veio): foge, como quem cala"""
    x = _m(E, pid).get('detido') or {}; d = _dia(E)
    if x.get('por') != 'corda' or d < x.get('desde', d) + 7 or _fecha(E, x.get('cx'), 'c'): return []
    _ap(E, 'reino', [_poe(pid, 'detido', None), _sub(pid, _m(E, pid), 'procurado', ORV, dict(g=3, por='corda', desde=d, premio=300))], pid, f'{_nm(E, pid)} foge na véspera da corda'); return ['Nenhum regente respondeu, e a corda era hoje. Ele fugiu de noite: procurado em Orvália, com prêmio pela cabeça.']


def _favor_virada(E, pid):
    """o favor volta: de 28 a 60 dias depois, o regente cobra pela caixa (uma obra, ou prata). Negar, calar ou deixar passar o prazo traz a corda de volta"""
    import caixa, estado, gente
    X = TL.REGENTE; d = _dia(E); F = _m(E, pid).get('favor_deve') or {}
    for q, f in F.items():
        nm = _nm(E, q)
        if E['gente'].get(q, {}).get('estado') != 'vivo': _ap(E, 'reino', [_poe(pid, 'favor_deve', None)] + _fecha(E, f.get('cx'), 'a') + [R.disse_ef('favor')] * bool(R.disse(E, 'favor')), pid, f'{nm} morreu, e o favor morreu junto'); _quita(E); return [f'{nm} morreu. O favor que ele devia morreu junto.']
        if not f.get('cx'):
            if d < f['quando'] or estado.fora(E, pid): return []
            x = caixa.nova(E, q, 'o favor da corda: uma obra da mão dele, Incomum ou melhor', d + X['prazo'], dict(a=f"a obra: `reinos.py regente entrega ITEM`, até o Dia {d + X['entrega']}", b=f"em prata: {X['prata']}", c='nega: quem respondeu por ele retira a palavra, e a corda volta a valer'),
                           dict(a=[R.disse_ef('favor', 'a')], b=[['pessoa', pid, 'moedas', 'soma', -X['prata']], R.cofre_ef(ORV, X['prata']), R.disse_ef('favor', 'b')], c=[R.disse_ef('favor', 'c')]), 'c', motivo='respondeu por ele diante da corda')
            if x: _ap(E, 'reino', [_poe(pid, 'favor_deve', {q: dict(f, cx=x)})], pid, f'{nm} cobra o favor')
            return []
        c = R.disse(E, 'favor'); limpa = [R.disse_ef('favor')] * bool(c)
        if c == 'a': _ap(E, 'reino', [_poe(pid, 'favor_deve', {q: dict(f, ate=(E['mundo']['caixa'].get(f['cx']) or {}).get('desde', d) + X['entrega'])})] + limpa, pid, f'{nm} espera a obra'); return []
        if c == 'b': _ap(E, 'reino', [_poe(pid, 'favor_deve', None)] + limpa, pid, f'o favor {_de(E, q)} está pago em prata'); return [f'O favor {_de(E, q)} está pago.']
        if c == 'c' or f.get('ate') and d > f['ate']:
            v = R.parte('vida'); lid = E['gente'][q]['lugar']; pr = v.procura(E, pid, ORV, 3, 'corda', 300) if v else [_sub(pid, _m(E, pid), 'procurado', ORV, dict(g=3, por='corda', desde=d, premio=300))]
            ef = [_poe(pid, 'favor_deve', None)] + limpa + pr + gente.lembra(E, q, pid, 'respondi por ele, e ele me negou o favor', X['magoa']); _ap(E, 'reino', ef + R.nova(E, lid, f'{nm} respondeu por {_nm(E, pid)} diante da corda, e retira a palavra', 2, ('crime',), ja=ef), pid, f'{nm} retira a palavra que deu por {_nm(E, pid)}')
            return [f'{nm} retira a palavra que deu por ele: a corda volta a valer. Procurado em Orvália, com prêmio pela cabeça.']
    return []


# ---------- o que ele leva, e a lei disso ----------
def _nucleo(it): return it.get('tipo') == 'nucleo' or bool(it.get('nucleo_de') or it.get('nucleo_essencia'))
def da_lei(E, pid, r):
    """o que ele leva que toca a lei do reino r: [dict(k='item'|'bem', id, nome, ess, lei='proibido'|'taxado'|'sagrado'|'nucleo'|'fogo', crime, guia)]. crime: a lei própria dele, ou None; guia: o preço, ou None"""
    import mercado, estado
    p = E['gente'][pid]; T_ = TL.LEI_ESSENCIA.get(r) or {}; out = []
    def lei_de(e, mat=None):
        try: import tabelas_materiais as TM; x = (TM.MATERIAL.get(mat) or {}).get('lei') or {}
        except ImportError: x = {}
        return x.get(r) or T_.get(e)
    for iid, it in sorted(E['itens']['itens'].items()):
        if it.get('dono') != pid: continue
        solto = it.get('tipo') == 'nucleo'
        if r == GRU and _nucleo(it): out.append(dict(k='item', id=iid, nome=it['nome'], ess=None, lei='proibido', crime='nucleo', guia=None)); continue
        if r == ORV and solto and not _guia(E, pid, r, 'nucleo'): out.append(dict(k='item', id=iid, nome=it['nome'], ess=None, lei='nucleo', crime='oferta', guia=TL.GUIA['nucleo'][0]))
        for e, n, _ in _ess(it):
            q = lei_de(e, it.get('materia_de')) if n else None
            if not q or _guia(E, pid, r, iid): continue
            if r == MAR and e == 'fogo':
                if it.get('uso') == 'arma': out.append(dict(k='item', id=iid, nome=it['nome'], ess=e, lei='fogo', crime='fogo_no_cais', guia=None))
                continue
            c = TL.DO_VAZIO.get((r, e)) or ('guia' if (r, e) == (ORV, 'silêncio') else 'salto' if (r, e) == (QUI, 'passagem') else None)
            pr = TL.GUIA['silencio'][0] if c == 'guia' else TL.GUIA['caucao'] * n if c == 'salto' else TL.GUIA['lacre'] if (r, e) == (QUI, 'vazio') else max(TL.GUIA['piso'], math.ceil(mercado.valor(it) * TL.GUIA['parte'])) if q == 'taxado' else None
            if not (c == 'salto' and _guia(E, pid, r, 'caucao')) and not ((r, e) == (QUI, 'vazio') and _guia(E, pid, r, 'lacre')): out.append(dict(k='item', id=iid, nome=it['nome'], ess=e, lei=q, crime=c, guia=pr))
    for b, n in sorted((p.get('carga') or {}).items()):
        e = _ess_bem(b) if n else None; q = lei_de(e, b.split(':')[0]) if e else None
        if q and not _guia(E, pid, r, b): out.append(dict(k='bem', id=b, nome=estado.nome_bem(b, p), ess=e, lei=q, crime=TL.DO_VAZIO.get((r, e)), guia=max(TL.GUIA['piso'], math.ceil((mercado.preco(E, p['lugar'], b) or 5) * n * TL.GUIA['parte'])) if q == 'taxado' else None))
    return out
def _escondeu(E, pid, r, i):
    """a carga ou a peça já passou pela ponte com o jeito dela (guardada, escondida, paga): quem sabe é a parte da vida"""
    f = getattr(R.parte('vida'), 'escondeu', None); return bool(f and f(E, pid, r, i))


def guia(E, pid, a=()):
    """`passa guia [ITEM|BEM|tudo]`: a guia do que é taxado, o lacre do vazio, a caução do salto e a passagem do núcleo, na ponte ou no portão. A caução vai ao cofre e volta na saída"""
    lid, r = _aqui(E, pid, 'tirar guia'); L = [x for x in da_lei(E, pid, r) if x['guia']]
    if r == BEL: _nao('em Belogar não se pede guia de nada.')
    if not L: return 'Nada do que ele leva pede guia aqui.'
    if not a or a[0] not in [x['id'] for x in L] + ['tudo']: return 'Guias daqui: ' + ' · '.join(f"{x['nome']} [{x['id']}]: {x['guia']} de prata" + (' (volta na saída)' if x['crime'] == 'salto' else '') for x in L) + '. `passa guia ID` ou `passa guia tudo`'
    L = [x for x in L if a[0] in ('tudo', x['id'])]; tot = sum(x['guia'] for x in L); d = _dia(E); m = _m(E, pid); g = dict((m.get('guias') or {}).get(r) or {})
    if E['gente'][pid]['moedas'] < tot: _nao(f"custa {tot} de prata, e {_nm(E, pid)} tem {E['gente'][pid]['moedas']}.")
    cau = sum(x['guia'] for x in L if x['crime'] == 'salto'); ef = [['pessoa', pid, 'moedas', 'soma', -tot]] + ([['estoque', lid, 'prata', 'soma', tot - cau]] if tot > cau else []) + ([R.cofre_ef(QUI, cau), _poe(pid, 'caucao', (m.get('caucao') or 0) + cau)] if cau else [])
    for x in L: k = {'salto': 'caucao', 'oferta': 'nucleo'}.get(x['crime']) or ('lacre' if (r, x['ess']) == (QUI, 'vazio') else x['id']); g[k] = d + (TL.GUIA['nucleo'][1] if k == 'nucleo' else TL.GUIA['silencio'][1] if x['crime'] == 'guia' else TL.GUIA['dias'])
    _ap(E, 'compra', ef + [_sub(pid, m, 'guias', r, g)], pid, f"{_nm(E, pid)} tira guia {_em(E, r)}: {tot} de prata"); return f"Guia tirada: {', '.join(x['nome'] for x in L)}, por {tot} de prata."


def oferta(E, pid, a):
    """declarar o núcleo solto: a Torre tem a primeira palavra e paga 1,2 vez a tabela, do cofre do reino"""
    lid, r = _aqui(E, pid, 'declarar núcleo'); ns = [i for i, it in E['itens']['itens'].items() if it.get('dono') == pid and it.get('tipo') == 'nucleo']
    if r != ORV: _nao('a oferta do núcleo é lei de Orvália.')
    pr = lambda it: math.ceil(TL.OFERTA * _tabela(it['cat'], 1.0))
    if not a or a[0] not in ns: return ('Núcleos dele: ' + ' · '.join(f"{E['itens']['itens'][i]['nome']} [{i}]: a Torre paga {pr(E['itens']['itens'][i])}" for i in ns) + '. `oferta ID` vende à Torre; `passa guia ID` (40 de prata, 30 dias) passa com ele.') if ns else 'Não há núcleo solto com ele.'
    it = _peca(E, a[0], pid, sai=True); n = pr(it)
    if R.cofre(E, ORV) < n: _nao('a Torre não tem essa prata hoje: a guia de passagem continua valendo.')
    _ap(E, 'venda', [R.cofre_ef(ORV, -n), ['pessoa', pid, 'moedas', 'soma', n], ['item', a[0], 'dono', 'poe', None], ['item', a[0], 'onde', 'poe', lid], ['item', a[0], 'historia', 'junta', f'Dia {_dia(E)}: a Torre comprou'], ['item', a[0], 'some']] + _so_mestre_ef(a[0]), pid, f"{_nm(E, pid)} vende {it['nome']} à Torre, por {n} de prata")
    return f"A Torre paga {n} de prata por {it['nome']}, e leva-o num pano. Ninguém diz para onde."
def _so_mestre_ef(iid):
    """a conta que só o Mestre lê (tabelas_segredo.REINOS)"""
    import tabelas_segredo as TS; k, n = 'despertar', TS.REINOS.get('AFOGA') or 0; return [['mundo', 'oculto', k, 'soma', n]] if n else []


@G.em('viagem.recusa', ordem=20)
def _parte(E, pid, estrada, destino):
    """antes de partir: a Porta; o dízimo; o marco que apaga (a corda, e o sino nas Marés); o ferro e o sal da vez. O aviso se grava ANTES da resposta, porque ela acaba em sys.exit"""
    import estado
    if not R.vale(E): return None
    de_, r0 = E['gente'][pid]['lugar'], R.reino_de(E, E['gente'][pid]['lugar']); r = R.reino_de(E, destino); m = _m(E, pid)
    if (x := porta_barra(E, pid, de_, destino)): return x
    if r != r0:
        for lei, rr, e in (('corda', ORV, 'vazio'), ('calar_sino', MAR, 'silêncio')):
            if r != rr or lei in ((m.get('avisado') or {}).get(rr) or []): continue
            q = next((x for x in da_lei(E, pid, rr) if x['crime'] == lei), None)
            if not q: continue
            _ap(E, 'reino', [_sub(pid, m, 'avisado', rr, ((m.get('avisado') or {}).get(rr) or []) + [lei])] + _pagina(E, pid, rr, lei), pid, f"o marco avisa {_nm(E, pid)}"); estado.grava(E)
            return ('a pedra do marco apagou na sua mão' if lei == 'corda' else 'na Barra, o barqueiro para de remar e olha para a sua carga: o sino da boia não soou') + f". {q['nome']} é crime dali em diante: {TL.LEI[rr][lei]['pena']}. Deixe antes de ir, ou repita a partida: seguir assim mesmo é escolha sua"
    if r0 == MAR and r != MAR:
        v = da_vez(E); x = _preso_na_vez(E, pid, v)
        if x: return x
    if r == ORV and (R.cidade(destino) or {}).get('tipo') == 'cidade' and not _isento(E, pid):
        p = E['gente'][pid]; k, n = dizimo(E, pid)
        if (estado.mana(p) if k == 'mana' else p['moedas']) < n: return f"o portão de {R.cidade(destino)['nome']} cobra o dízimo: {n} de {'Mana' if k == 'mana' else 'prata'}, e {p['nome']} não tem. Sete curas dadas isentam"
    return None


def _entra(E, pid, r):
    """quem chega a um reino: o que ficou aberto nos outros se fecha (o aviso da corda, a caução que volta), e nas Marés se anota o metal que trouxe"""
    m = _m(E, pid); ef = []; av = {x: [k for k in L if x == r or k not in ('corda', 'calar_sino')] for x, L in (m.get('avisado') or {}).items()}; av = {x: L for x, L in av.items() if L}
    if av != (m.get('avisado') or {}): ef.append(_poe(pid, 'avisado', av or None))
    if r != QUI and m.get('caucao'):
        n = min(m['caucao'], R.cofre(E, QUI)); g = {k: v for k, v in ((m.get('guias') or {}).get(QUI) or {}).items() if k != 'caucao'}
        ef += ([R.cofre_ef(QUI, -n), ['pessoa', pid, 'moedas', 'soma', n]] if n else []) + [_poe(pid, 'caucao', None), _sub(pid, m, 'guias', QUI, g)]
    en = {x: v for x, v in (m.get('entrou') or {}).items() if x != MAR}
    if r == MAR and MAR not in (m.get('entrou') or {}): ef += [_poe(pid, 'entrou', {**en, MAR: _metal(E, pid) or {'metal:0': 0}}), _poe(pid, 'mares_desde', _dia(E))]
    elif r != MAR and MAR in (m.get('entrou') or {}): ef += [_poe(pid, 'entrou', en or None), _poe(pid, 'mares_desde', None)]
    if r != MAR and m.get('anel'): ef.append(_poe(pid, 'anel', None))      # fora das Marés o anel volta ao dedo
    return ef


def chegou(E, pid, lid, r):
    """a chegada (reinos.py chama, já com a cara do lugar): a revista PERGUNTA antes de punir; o dízimo; a lei da vez; uma lei que toca o que ele leva. Até 3 linhas de lei, mais a pena, se houve"""
    import estado
    ef = _entra(E, pid, r); L = []; dev = _m(E, pid).get('caucao')
    if ef: _ap(E, 'reino', ef, pid, f"{_nm(E, pid)} muda de terra" + (': a caução volta' if dev and r != QUI else ''), lid); L += [f'A caução do salto volta à bolsa: {dev} de prata.'] if dev and r != QUI else []
    if r == BEL: return L + _rol_chega(E, pid, lid)
    m = _m(E, pid); c = R.cidade(lid) or {}; ponte = lid == R.ponte(r); av = (m.get('avisado') or {}).get(r) or []; pag = []
    if r == MAR:
        k = da_vez(E); v = TL.VEZ[k]; pag = ([] if R.sabe(E, pid, r, 'vez') else R.aprende(E, pid, r, 'vez')) + ([_poe(pid, 'vez_ouviu', [k, _dia(E)])] if (m.get('vez_ouviu') or [0])[0] != k else [])
        L.append(f'O sino diz: "{v[1]}". É {v[0]}: {v[2]}.' + (f' Pena: {v[3]}.' if v[3] else '')); mar_ = (_reconhecido(E, pid, lid) if k == 'nome' else []) + _anel_chega(E, pid) + _trato_chega(E, pid)
    else: mar_ = []
    if r == ORV and c.get('tipo') == 'cidade': L += _cobra_dizimo(E, pid, lid)
    achou = [x for x in da_lei(E, pid, r) if not _escondeu(E, pid, r, x['id'])]
    for x in achou:
        if x['crime'] in ('corda', 'calar_sino'):
            if x['crime'] in av or not ponte: return L[:3] + crime(E, pid, x['crime'], iid=x['id'] if x['k'] == 'item' else None)      # avisado no marco, e veio assim mesmo
    if not ponte and c:                                     # o portão da cidade: o que a ponte perguntou e ele não resolveu
        for x in achou:
            if x['crime'] == 'salto' or x['lei'] == 'sagrado' or not (x['crime'] in av or 'lei_' + str(x['crime'] or x['ess']) in (m.get('perguntou') or [])): continue
            if x['crime']: L += crime(E, pid, x['crime'], iid=x['id'] if x['k'] == 'item' else None); break
            L += _perde_lote(E, pid, r, x, lid); break
    m = _m(E, pid); novas = [x for x in achou if 'lei_' + str(x['crime'] or x['ess']) not in (m.get('perguntou') or [])]; per = []
    for x in {(x['crime'] or x['ess']): x for x in novas}.values():
        per.append('lei_' + str(x['crime'] or x['ess'])); pag += _pagina(E, pid, r, x['crime']) if x['crime'] else []
        L.append(PERGUNTA[x['crime']].format(**x) if x['crime'] in PERGUNTA else f"A revista para em {x['nome']}: aqui é {x['lei']}." + (f" A guia custa {x['guia']} de prata (`passa guia {x['id']}`)." if x['guia'] else ' Só quem é da terra vende e compra; a coroa compra de você (`sagrado`), uma vez por estação.' if x['lei'] == 'sagrado' else ' Mostre, esconda ou deixe (`passa`).'))
    if not per:
        k = next((k for k in TL.DE_GRACA[r] if not R.sabe(E, pid, r, 'lei_' + k) and not (r == MAR and k == 'perguntar' and da_vez(E) == 'nome')), None)      # na maré do nome perguntar não é crime: não se diz que é
        if k: pag += _pagina(E, pid, r, k); x = TL.LEI[r][k]; L.append(f"Dizem de graça a quem chega: {x['crime']}. Pena: {x['pena']}.")
    if per: pag.append(_poe(pid, 'perguntou', sorted(set(m.get('perguntou') or []) | set(per))))
    if r in (ORV, QUI, GRU) and ponte and not R.sabe(E, pid, r, 'moeda'): pag += R.aprende(E, pid, r, 'moeda')
    if r == MAR and not R.sabe(E, pid, r, 'furada'): pag += R.aprende(E, pid, r, 'furada')
    if pag: _ap(E, 'reino', pag, pid, f"{_nm(E, pid)} ouve a lei da terra", lid)
    return L[:4] + mar_


def _reconhecido(E, pid, lid):
    """a maré do nome: quem outro reino procura e desce num cais das Marés é reconhecido, 1 vez em 2. O porto cobra, e o caçador de prêmio sabe onde ele está (reinos_vida lê `visto_em`)"""
    import estado
    m = _m(E, pid); pr = [r for r, x in (m.get('procurado') or {}).items() if r != MAR and x.get('g')]; X = TL.VEZ_NOME
    if not pr or m.get('nome_dito') == _dia(E) // 28: return []
    if estado.sorte(E, f'reinos|nome|{pid}').random() >= X['sorte']: _ap(E, 'reino', [_poe(pid, 'nome_dito', _dia(E) // 28)], pid, f'{_nm(E, pid)} diz o nome no cais, e ninguém o liga a nada', lid); return ['Perguntaram o nome dele no cais. Ninguém o ligou a nada, nesta maré.']
    n = min(m.get('furadas') or 0, X['furadas']); _ap(E, 'reino', [_poe(pid, 'nome_dito', _dia(E) // 28), _poe(pid, 'visto_em', dict(lid=lid, dia=_dia(E)))] + ([_poe(pid, 'furadas', m['furadas'] - n or None)] if n else []), pid, f'{_nm(E, pid)} é reconhecido no cais, na maré do nome', lid)
    return [f"Disse o nome, e alguém no cais o conhecia: {R.nome(E, pr[0])} o procura. O porto fica com {_s(n, 'furada')}, e por 28 dias quem caça prêmio sabe onde ele andou."]


def _anel_chega(E, pid):
    """nenhum rei: o senhor de terra que chega com o anel à mostra. Da primeira vez perguntam; dali em diante é a lei"""
    m = _m(E, pid)
    if not m.get('senhorio') or m.get('anel'): return []
    if 'lei_rei' in (m.get('perguntou') or []): return crime(E, pid, 'rei')
    _ap(E, 'reino', [_poe(pid, 'perguntou', sorted(set(m.get('perguntou') or []) | {'lei_rei'}))] + _pagina(E, pid, MAR, 'rei'), pid, 'no cais olham o anel'); return ['Olham o anel da terra dele, e alguém ri: aqui não há rei nem senhor. Guarde-o (`reinos.py anel guarda`): à mostra na próxima chegada, é crime.']
def anel(E, pid, a):
    """`anel guarda` · `anel mostra`: nas Marés, senhor com o anel à mostra é crime. Guardado, ninguém o trata por senhor; ao sair das Marés, volta ao dedo"""
    m = _m(E, pid); _aqui(E, pid, 'mexer no anel')
    if not m.get('senhorio'): return 'Ele não tem terra, nem anel de senhor.'
    if not a or a[0] not in ('guarda', 'mostra'): return f"O anel da terra está {'guardado: ninguém o trata por senhor' if m.get('anel') else 'à mostra'}. `anel guarda` · `anel mostra`."
    _ap(E, 'vestir', [_poe(pid, 'anel', True if a[0] == 'guarda' else None)], pid, f"{_nm(E, pid)} {'guarda' if a[0] == 'guarda' else 'põe'} o anel da terra"); return 'Guardado, junto do corpo. Volta ao dedo quando ele sair das Marés.' if a[0] == 'guarda' else 'O anel está à mostra.'


FALHOU_TRATO = ('não entregou a encomenda', 'aceitou a encomenda e não entregou')
def _trato_virada(E, pid):
    """a mão molhada: a encomenda de gente das Marés que venceu hoje (a memória de quem esperou o diz). O sino bate em 3 dias, ou 3 dias depois de ele voltar às Marés"""
    d = _dia(E); m = _m(E, pid); x = m.get('mao_molhada'); L = []; r = R.de(E, pid)
    if not x:
        q = next((k for k, g in E['gente'].items() if g.get('estado') == 'vivo' and R.reino_de(E, g.get('lugar')) == MAR and any(y.get('de') == pid and y.get('dia') == d and str(y.get('o_que') or '').startswith(FALHOU_TRATO) for y in g.get('memoria') or [])), None)
        if not q: return []
        x = dict(de=q, **({'ate': d + TL.TRATO['dias']} if r == MAR else {})); _ap(E, 'reino', [_poe(pid, 'mao_molhada', x)] + _pagina(E, pid, MAR, 'mao_molhada'), pid, f'{_nm(E, pid)} quebrou trato fechado de mão com {_nm(E, q)}'); return ['A mão molhada: ' + _trato_diz(E, x)]
    if x.get('ate') and d > x['ate'] and r == MAR: _ap(E, 'reino', [_poe(pid, 'mao_molhada', None)], pid, 'o sino bateu'); L = crime(E, pid, 'mao_molhada')
    elif x.get('ate') and r != MAR: _ap(E, 'reino', [_poe(pid, 'mao_molhada', dict(de=x['de']))], pid, 'o sino das Marés espera a volta dele')
    return L
def _trato_diz(E, x): T_ = TL.TRATO; return f"ele quebrou trato fechado de mão com {_nm(E, x['de'])}. " + (f"O sino bate no Dia {x['ate']}: `reinos.py trato paga` ({T_['furadas']} furadas, ou {T_['prata']} de prata), ou a estaca." if x.get('ate') else 'Nas Marés ninguém esquece: o sino espera a volta dele.')
def _trato_chega(E, pid):
    x = _m(E, pid).get('mao_molhada')
    if not x or x.get('ate'): return []
    x = dict(x, ate=_dia(E) + TL.TRATO['dias']); _ap(E, 'reino', [_poe(pid, 'mao_molhada', x)], pid, 'o porto lembra do trato quebrado'); return ['O porto lembra: ' + _trato_diz(E, x)]
def trato(E, pid, a):
    """`trato`: o trato de mão que ele quebrou nas Marés, e o dia do sino · `trato paga`: paga a quem esperou, antes dele"""
    x = _m(E, pid).get('mao_molhada')
    if not x: return 'Ele não quebrou trato nenhum nas Marés.'
    if not a or a[0] != 'paga': return _trato_diz(E, x)[0].upper() + _trato_diz(E, x)[1:]
    lid, r = _aqui(E, pid, 'pagar o trato'); T_ = TL.TRATO; f = _m(E, pid).get('furadas') or 0
    if r != MAR: _nao('paga-se num porto das Marés, a quem esperou.')
    q = x['de'] if E['gente'].get(x['de'], {}).get('estado') == 'vivo' else lid
    ef = [_poe(pid, 'furadas', f - T_['furadas'] or None), ['estoque', lid, 'sal', 'soma', TL.FURADA['sal'] * T_['furadas']]] if f >= T_['furadas'] else _gasta(E, pid, T_['prata'], q)
    _ap(E, 'servico', ef + [_poe(pid, 'mao_molhada', None)], pid, f'{_nm(E, pid)} paga o trato quebrado antes do sino'); return f"Pago {'em furadas' if f >= T_['furadas'] else 'em prata'}, antes do sino. {_nm(E, x['de'])} sacode a mão, e a mão está seca."


def escondeu_gente(E, pid, q, g):
    """(reinos_mesa, o lance do teto) ele esconde quem um reino procura: é crime em Belogar, e a guarda pode bater enquanto ele estiver ali. (efeitos, a frase)"""
    if R.de(E, pid) != BEL: return [], ''
    return [_poe(pid, 'escondeu', {**(_m(E, pid).get('escondeu') or {}), q: [E['gente'][pid]['lugar'], int(g or 1)]})] + _pagina(E, pid, BEL, 'teto'), f"É crime em Belogar (o teto): enquanto {_nm(E, q)} estiver aqui, e houver quem procure, a guarda bate {round(100 * TL.TETO)} semanas em 100. A pena é a dele, uma abaixo."
def _teto_virada(E, pid):
    import estado
    X = _m(E, pid).get('escondeu') or {}; L = []; fica = {}
    for q, (lid, g) in X.items():
        p = E['gente'].get(q) or {}; pr = [x.get('g', 0) for x in (_m(E, q).get('procurado') or {}).values()]
        if p.get('estado') != 'vivo' or p.get('lugar') != lid or not pr: continue
        if estado.sorte(E, f'reinos|teto|{q}').random() < TL.TETO: L.append(f'A guarda bate {estado.em(E, lid)}, e acha {_nm(E, q)}.'); L += crime(E, pid, 'teto', valor=max(pr), r=BEL, lid=lid, fugiu=E['gente'][pid]['lugar'] != lid)
        else: fica[q] = [lid, max(pr)]
    if fica != X: _ap(E, 'reino', [_poe(pid, 'escondeu', fica or None)], pid, 'quem ele escondia não está mais escondido')
    return L


def furto_diz(E, lid):
    """(sombra.lista) o preço de ser pego com a mão na bolsa FORA de Belogar, ou None (a guarda, a multa e o cepo de sempre: Belogar, Orvália e Grundar)"""
    r = R.reino_de(E, lid); eu = R._eu(E)
    if not R.vale(E) or r not in (QUI, MAR): return None
    if r == QUI: return 'aqui não há cela nem cepo: três vezes o que a mão levaria vira nó no cordão, a favor da vítima, com 28 dias (da primeira vez, metade)' if R.sabe(E, eu, r, 'lei_mao_leve') else 'aqui a pena é outra: ? (`reinos.py leis paga`)'
    return 'aqui não há guarda nem cepo: o cais tira da bolsa dele três vezes o que a mão levaria, e dá à vítima; o que faltar, em furadas; e se ainda faltar, fica ali por conta'
def furto(E, pid):
    """(sombra.e_agora) a guarda segura quem foi pego com a mão na bolsa. Em Quitânia não há cela nem cepo: é a lei da mão leve (o triplo num nó). Nas Marés quem cobra é o cais. Em Orvália e em Grundar, a multa ou o cepo, como em Belogar: None"""
    import tabelas_manha as TM
    if not R.vale(E): return None
    m = _m(E, pid); x = m.get('sombra_preso'); r = R.reino_de(E, x['onde']) if isinstance(x, dict) and isinstance(x.get('multa'), int) and x.get('onde') in E['lugares'] else None
    if r not in (QUI, MAR): return None
    lid, v, n = x['onde'], x.get('vitima'), x['multa']; vivo = E['gente'].get(v, {}).get('estado') == 'vivo'; solta = [_poe(pid, 'sombra_preso', None)]
    if r == QUI:
        _ap(E, 'reino', solta, pid, f'{_nm(E, pid)} é solto: em Quitânia furto não dá cepo', lid)
        return '\n'.join(['A mão que o segurava abre: em Quitânia não há cela nem cepo para isso. Vem alguém com uma linha.'] + crime(E, pid, 'mao_leve', vitima=v, valor=n // TM.FURTO['pena'], r=QUI, lid=lid))
    q = min(n, E['gente'][pid]['moedas']); f = min(m.get('furadas') or 0, math.ceil((n - q) / TL.MOEDA['furada']['vale'])); falta = n - q - f * TL.MOEDA['furada']['vale']
    _ap(E, 'reino', solta + ([['pessoa', pid, 'moedas', 'soma', -q], ['pessoa', v, 'moedas', 'soma', q] if vivo else ['estoque', lid, 'prata', 'soma', q]] if q else []) + ([_poe(pid, 'furadas', m['furadas'] - f or None), ['estoque', lid, 'sal', 'soma', TL.FURADA['sal'] * f]] if f else []), pid, f"o cais cobra {_de(E, pid)} a mão na bolsa: {q} de prata" + (f" e {_s(f, 'furada')}" if f else ''), lid)
    return '\n'.join([f"Não há guarda nas Marés, nem cepo. Os do cais viram a bolsa dele na tábua: {q} de prata" + (f" e {_s(f, 'furada')}" if f else '') + (f' vão para {_nm(E, v)}.' if vivo else ' ficam no porto.')] + ([f'Faltaram {falta}.'] + _grau(E, pid, MAR, 'furto', 1) if falta > 0 else []))
PERGUNTA = {'nucleo': '{nome}: "é a lei". Mostrar (`passa mostra`) guarda na caixa de chumbo, e volta na saída; esconder (`passa esconde`), achado, é retido um ano. Ninguém diz o porquê.', 'oferta': '{nome}: a Torre pergunta primeiro. `oferta {id}` declara e vende; `passa guia {id}` passa com ele por {guia} de prata.',
            'guia': '{nome} não faz barulho, e aqui isso pede guia: {guia} de prata, 90 dias (`passa guia {id}`). Sem ela, a peça fica no portão.', 'salto': '{nome} sabe abrir passagem. Usar aqui dentro sem caução vence todos os nós. A caução: {guia} de prata, que volta na saída (`passa guia {id}`).',
            'fogo_no_cais': '{nome} é fogo, e o cais é de madeira e breu. "Embrulha?" (`reinos.py pano`: em pano molhado, fora de uso.)', 'corda': 'Os lampiões baixam quando {nome} passa. Dali em diante é crime de corda.', 'calar_sino': '"Isso fica na Barra", dizem de {nome}. No cais, é crime que não se paga.'}


def _perde_lote(E, pid, r, x, lid):
    """proibido sem crime próprio: perde o lote e fica procurado, com aviso; taxado sem guia: o lote fica retido no portão"""
    ef = [['item', x['id'], 'dono', 'poe', None], ['item', x['id'], 'onde', 'poe', lid]] if x['k'] == 'item' else [['pessoa', pid, 'carga.' + x['id'], 'soma', -E['gente'][pid]['carga'].get(x['id'], 0)], ['estoque', lid, x['id'], 'soma', E['gente'][pid]['carga'].get(x['id'], 0)]]
    _ap(E, 'reino', ef, pid, f"{x['nome']} fica no portão ({x['lei']}, sem guia)", lid)
    return [f"{x['nome']} fica no portão: {x['lei']}, e sem guia."] + (_grau(E, pid, r, x['ess'], 1) if x['lei'] == 'proibido' else [])


def pano(E, pid, a):
    """as Marés: a arma de fogo embrulhada em pano molhado não está em uso, e não é crime"""
    lid, r = _aqui(E, pid, 'embrulhar a arma'); L = [i for i, it in E['itens']['itens'].items() if it.get('dono') == pid and it.get('uso') and any(e == 'fogo' for e, n, _ in _ess(it) if n)]
    if not L: return 'Não há arma de fogo à mostra.'
    _ap(E, 'vestir', [['item', i, 'uso', 'poe', None] for i in L], pid, f"{_nm(E, pid)} embrulha o fogo em pano molhado"); return 'Embrulhada em pano molhado, fora de uso: ' + ', '.join(E['itens']['itens'][i]['nome'] for i in L) + '.'


def sagrado(E, pid, a):
    """o sagrado do forasteiro: a coroa compra a 1,2 vez, uma vez por estação, do cofre"""
    import mercado
    lid, r = _aqui(E, pid, 'vender o sagrado'); L = {x['id']: x for x in (da_lei(E, pid, r) if r != BEL else []) if x['lei'] == 'sagrado'}; m = _m(E, pid); est = _dia(E) // 91
    if not L: return 'Nada do que ele leva é sagrado aqui.'
    def vale(x): return math.ceil(TL.SAGRADO * (mercado.valor(E['itens']['itens'][x['id']]) if x['k'] == 'item' else (mercado.preco(E, lid, x['id']) or 5) * E['gente'][pid]['carga'][x['id']]))
    if not a or a[0] not in L: return 'A coroa compra: ' + ' · '.join(f"{x['nome']} [{i}]: {vale(x)}" for i, x in L.items()) + '. Uma vez por estação. `sagrado ID`'
    if (m.get('sagrado') or {}).get(r) == est: _nao('a coroa já comprou de você nesta estação.')
    x = L[a[0]]; n = vale(x)
    if x['k'] == 'item': R.livre(E, pid, a[0])
    if R.cofre(E, r) < n: _nao('o cofre do reino não tem essa prata.')
    ef = [['item', a[0], 'dono', 'poe', None], ['item', a[0], 'onde', 'poe', lid]] if x['k'] == 'item' else [['pessoa', pid, 'carga.' + a[0], 'soma', -E['gente'][pid]['carga'][a[0]]], ['estoque', lid, a[0], 'soma', E['gente'][pid]['carga'][a[0]]]]
    _ap(E, 'venda', ef + [R.cofre_ef(r, -n), ['pessoa', pid, 'moedas', 'soma', n], _sub(pid, m, 'sagrado', r, est)], pid, f"a coroa compra {x['nome']} {_de(E, pid)}, por {n} de prata"); return f"A coroa paga {n} de prata por {x['nome']}."


def leis(E, pid, a):
    """`leis [REINO]`: as que ele sabe; `leis paga`: por 5 de prata, um guia da terra diz todas"""
    lid, r = _aqui(E, pid, 'perguntar das leis')
    if a and a[0] == 'paga':
        if r == BEL: _nao('guia de lei só há nas pontes e nas cidades de fora.')
        ef = [x for k, y in TL.LEI[r].items() if k != 'herda' and not y['espera'] for x in _pagina(E, pid, r, k)]
        if not ef: return 'As leis daqui ele já sabe todas.'
        ef = list({str(x): x for x in ef}.values()); _ap(E, 'compra', _gasta(E, pid, TL.GUIA['conta'], lid) + ef, pid, f"um guia conta {_a(E, pid)} as leis {_de(E, r)}"); r_ = r
    else: r_ = (R.rid(' '.join(a)) if a else r) or _nao('esse nome ele ainda não ouviu.')
    if not R.ouvido(E, pid, r_): _nao('esse nome ele ainda não ouviu.')
    sei = [k for k in TL.LEI[r_] if R.sabe(E, pid, r_, 'lei_' + k)]
    return '\n'.join([f'As leis {_de(E, r_)} que ele conhece:' if sei else f'As leis {_de(E, r_)}: ? (`leis paga`: um guia as diz por {TL.GUIA["conta"]} de prata, lá)'] + [f"- {x['nome']}: {x['crime']}. Pena: {x['pena']}. Saída: {x['saida']}" for k in sei for x in [TL.LEI[r_][k]]] + ([f"Lá pode, e aqui não: {TL.PODE_LA[r_]}."] if sei and r_ in TL.PODE_LA else []))


def crime_cmd(E, pid, a):
    """o Mestre aplica a lei do ato que só a narração mostrou (a regra, item 5, diz quais o motor já vê sozinho), ou a pena da maré (`crime vez`)"""
    lid, r = _aqui(E, pid, 'responder pela lei')
    if a and a[0] == 'vez' and r == MAR:
        v = TL.VEZ[da_vez(E)]
        if not v[3]: _nao('a maré de agora não tem pena.')
        m = _m(E, pid)
        if 'remo' in v[3]: return '\n'.join([f'{v[0]}: {v[3]}.'] + _grau(E, pid, MAR, 'vez', 2))
        n = (m.get('furadas') or 0) if 'todas' in v[3] else min(m.get('furadas') or 0, int(v[3].split()[0])); _ap(E, 'reino', [_poe(pid, 'furadas', (m.get('furadas') or 0) - n or None)] if n else [], pid, f"{_nm(E, pid)} paga a pena da maré: {n} furadas"); return f'{v[0]}: paga {n} furadas.'
    if not a or a[0] not in TL.LEI[r]: _nao('o Mestre diz a lei: ' + ', '.join(k for k in TL.LEI[r] if k != 'herda') + '.')
    return '\n'.join(crime(E, pid, a[0], viu=[x for x in a[1:] if x in E['gente']], valor=next((int(x) for x in a[1:] if x.isdigit()), 0), iid=next((x for x in a[1:] if x in E['itens']['itens']), None))) or 'Essa lei não se aplica aqui.'


_NA_AUDIENCIA = []
def audiencia(E, pid, a):
    """um pedido de degrau grande a quem manda ali, uma por estação em cada reino: ganhou, cai uma pena (veto ou procurado), menos a da corda e a do sino"""
    lid, r = _aqui(E, pid, 'pedir audiência'); m = _m(E, pid); d = _dia(E); est = d // 91; penas = [k for k in ((m.get('veto') or {}).get(r) or {}) if veto(E, pid, r, k)] + (['procurado'] if ((m.get('procurado') or {}).get(r) or {}).get('por') not in TL.AUDIENCIA_NAO + (None,) else [])
    if not penas: return 'Não há pena correndo aqui que uma audiência derrube.'
    if (m.get('audiencia') or {}).get(r) == est: _nao('nesta estação ele já teve a audiência dele aqui.')
    q = next((k for k in _gente(E, lid, (pid,)) if E['gente'][k].get('papel') in ('senhor', 'capitão') or tom_de(E, k) == 4), None)
    if not q: _nao('não há aqui quem mande.')
    if not a or a[0] not in penas: return f"{_nm(E, q)} ouve uma vez por estação. As penas: " + ' · '.join(f'{k} ({VETO_DIZ.get(k) or "procurado: " + R.pena_desce(m["procurado"][r]["g"])})' for k in penas) + '. `audiencia PENA`'
    _NA_AUDIENCIA.append(1)                                 # quem manda OUVE: ali a mordaça não vale
    try: ok, t = _pede(E, pid, q, 'grande', f'a pena de {a[0]}', a)
    finally: _NA_AUDIENCIA.clear()
    if ok is None: return t
    m = _m(E, pid); ef = [_sub(pid, m, 'audiencia', r, est)]
    if ok:
        if a[0] == 'procurado': x = dict(m['procurado'][r]); x['g'] -= 1; ef.append(_sub(pid, m, 'procurado', r, x if x['g'] > 0 else None))
        else: ef.append(_sub(pid, m, 'veto', r, {k: v for k, v in m['veto'][r].items() if k != a[0]}))
    _ap(E, 'reino', ef, pid, f"{_nm(E, pid)} é ouvido por {_nm(E, q)}" + (': a pena cai' if ok else ': a pena fica')); return t + ('\nA pena cai.' if ok else '\nA pena fica.')


# ---------- A LEI DA VEZ (não gasta evento: sai da semente) ----------
def _vez_de(E, n):
    """a lei da maré n (cada maré, 28 dias): cada volta de seis traz as seis, em ordem sorteada, e nunca a mesma duas vezes seguidas. A Mesa pode ter votado outra (oculto['reinos/vez_quer'])"""
    import estado
    q = _oc(E, 'reinos/vez_quer') or []
    if len(q) == 2 and q[0] == n and q[1] in TL.VEZ: return q[1]
    def volta(b): L = sorted(TL.VEZ); estado.sorte_fixa(E, f'reinos|vez|{b}').shuffle(L); return L
    b, i = divmod(n, 6); L = volta(b)
    if b and volta(b - 1)[-1] == L[0]: L[0], L[1] = L[1], L[0]      # a troca não toca a última: a volta seguinte olha a mesma
    if len(q) == 2 and q[0] == n - 1 and L[i] == q[1]: return L[i - 1] if i else L[1]
    return L[i]
def da_vez(E, n=None): return _vez_de(E, _dia(E) // 28 if n is None else n)
def vez_proximas(E):
    """as duas em disputa na Mesa para a próxima maré: [(k, nome)]"""
    n = _dia(E) // 28; a = _vez_de(E, n + 1); b = next(k for k in (_vez_de(E, n + 2), *sorted(TL.VEZ)) if k not in (a, _vez_de(E, n))); return [(k, TL.VEZ[k][0]) for k in (a, b)]
def _metal(E, pid): return {b: n for b, n in (E['gente'][pid].get('carga') or {}).items() if n and b.startswith('metal')}
def _preso_na_vez(E, pid, v):
    m = _m(E, pid)
    if v == 'luto' or m.get('vez_passa') == _dia(E) // 28: return None      # no luto, por terra se vai (barco, não); e quem escondeu nesta maré já passou, por terra ou por mar
    if v == 'ferro' and MAR in (m.get('entrou') or {}):
        en = m['entrou'][MAR]; x = {b: n - en.get(b, 0) for b, n in _metal(E, pid).items() if n > en.get(b, 0)}
        if x: return 'é a maré do ferro: o metal que ele não trouxe não sai (' + ', '.join(f'{n} de {__import__("estado").nome_bem(b)}' for b, n in x.items()) + '). `reinos.py vez larga` o deixa no porto; `vez esconde` tenta passar (metade das vezes, e pego paga 30 furadas)'
    if v == 'sal' and m.get('furadas'): return f"é a maré do sal: furada não sai. `troca furada {m['furadas']}` dá {TL.VEZ_NUM['sal']} de prata cada; `vez esconde` tenta passar (metade das vezes, e pego perde todas)"
    return None


def vez(E, pid, a):
    """a lei da vez: ver, largar o metal, esconder, remar na maré do perdão, acertar em pé na da espada"""
    import estado, ato
    p = E['gente'][pid]; r = R.de(E, pid); m = _m(E, pid)
    if r != MAR:
        o = m.get('vez_ouviu'); return f"A última que ele ouviu: {TL.VEZ[o[0]][0]} (\"{TL.VEZ[o[0]][1]}\"), há {_dia(E) - o[1]} dias. Pode já ter virado: muda a cada maré grande." if o else 'A lei da vez, na costa: ?'
    k = da_vez(E); v = TL.VEZ[k]; t = f'{v[0][0].upper()}{v[0][1:]}: "{v[1]}". {v[2]}.' + (f' Pena: {v[3]}.' if v[3] else '') + f' Muda em {28 - _dia(E) % 28} dias.'
    if not a: return t + (' `vez rema` rema.' if k == 'perdao' else ' `vez espada NÓ` propõe o duelo.' if k == 'espada' and m.get('nos') else '')
    lid, _ = _aqui(E, pid, 'mexer com a lei da vez')
    if a[0] == 'larga' and k == 'ferro':
        en = (m.get('entrou') or {}).get(MAR) or {}; x = {b: n - en.get(b, 0) for b, n in _metal(E, pid).items() if n > en.get(b, 0)}
        if not x: _nao('não há metal a mais com ele.')
        _ap(E, 'reino', [y for b, n in x.items() for y in (['pessoa', pid, 'carga.' + b, 'soma', -n], ['estoque', lid, b, 'soma', n])], pid, f"{p['nome']} deixa no porto o ferro que não trouxe"); return 'O metal fica no porto.'
    if a[0] == 'esconde' and k in ('ferro', 'sal'):
        if m.get('vez_escondeu') == _dia(E) // 28: _nao('nesta maré ele já tentou.')
        ok = estado.sorte(E, f'reinos|esconde|{pid}').random() < .5; f = m.get('furadas') or 0; q = min(30, f) if k == 'ferro' else f
        ef = [_poe(pid, 'vez_escondeu', _dia(E) // 28)] + ([_poe(pid, 'entrou', {**(m.get('entrou') or {}), MAR: _metal(E, pid)})] if ok and k == 'ferro' else [_poe(pid, 'vez_passa', _dia(E) // 28)] if ok else [_poe(pid, 'furadas', f - q or None)])
        _ap(E, 'reino', ef, pid, f"{p['nome']} tenta passar o que a maré prende: " + ('passa' if ok else f'pego, paga {q} furadas'))
        return 'Passou: ninguém olhou debaixo do pano. Agora é ir.' if ok else f'Pego: paga {q} furadas.'
    if a[0] == 'rema' and k == 'perdao':
        x = m.get('remo') or {}; x = x if x.get('mare') == _dia(E) // 28 else dict(mare=_dia(E) // 28, n=0)
        if x.get('dia') == _dia(E): _nao('hoje ele já remou.')
        f, pq = ato.passa(E, pid, 2, 'servico', esforco='pesado', texto=f"{p['nome']} rema na maré do perdão")
        if f < 2: return f'O remo para: {pq}. O dia não conta.'
        m = _m(E, pid); x = dict(x, n=x['n'] + 1, dia=_dia(E)); limpo = x['n'] >= TL.VEZ_NUM['remo']; pr = (m.get('procurado') or {}).get(MAR); ef = [_poe(pid, 'remo', None if limpo else x)]
        if limpo: ef += [_sub(pid, m, 'veto', MAR, None)] + ([_sub(pid, m, 'procurado', MAR, None)] if pr and pr.get('por') != 'calar_sino' else [])
        _ap(E, 'reino', ef, pid, f"{p['nome']} remou {x['n']} de {TL.VEZ_NUM['remo']} dias" + (': sai limpo' if limpo else '')); return 'Sete dias de remo: sai limpo de tudo, menos de calar o sino.' if limpo else f"Remou {x['n']} de {TL.VEZ_NUM['remo']} dias."
    if a[0] == 'espada' and k == 'espada':
        i = a[1] if len(a) > 1 else ''; n = (m.get('nos') or {}).get(i) or _nao('qual nó? (`no` os mostra)')
        if n.get('espada') == _dia(E) // 28: _nao('dessa conta já se falou nesta maré.')
        presente = n['de'] in E['gente'] and E['gente'][n['de']]['lugar'] == lid; aceita = presente and estado.sorte(E, f'reinos|espada|{i}').random() < .5; n = dict(n, espada=_dia(E) // 28)
        if not presente: _nao(f"{_nm(E, n['de'])} não está neste porto: conta em pé é entre dois presentes.")
        _ap(E, 'reino', [_poe(pid, 'nos', {**m['nos'], i: n if aceita else dict(n, valor=math.ceil(n['valor'] / 2))})] + ([_poe(pid, 'espada', i)] if aceita else []), pid, f"{p['nome']} chama {_nm(E, n['de'])} a acertar em pé: " + ('aceita' if aceita else 'recusa, e perde metade'))
        return f"{_nm(E, n['de'])} aceita: `ato.py duelo {_nm(E, n['de'])}`, até render. Vencendo, o nó se desfaz." if aceita else f"{_nm(E, n['de'])} recusa, e quem recusa perde metade: o nó desce a {math.ceil(n['valor'] / 2)}."
    _nao('nesta maré isso não se faz. ' + t)


def fatores(E, lid, bem):
    """o que a lei da vez põe no preço (reinos.py junta tudo e segura entre 0,6 e 1,8)"""
    if (E['lugares'].get(lid) or {}).get('reino') != MAR: return []
    k = da_vez(E); return [TL.VEZ_NUM['metal']] if k == 'ferro' and bem.startswith('metal') else [TL.VEZ_NUM['comida']] if k == 'luto' and bem == 'comida' else []


# ---------- ORVÁLIA: o tom, o selo, o dízimo, a mão aberta ----------
def _noite_muda(E): return _ano(E) == 273                    # a última noite do outono: os mudos mandam
def _feit(): import tabelas as T; return T.FEITICOS
def _e_cura(k): import tabelas_magia as TM; return (TM.FEITICOS.get(k) or {}).get('tipo') == 'cura' or k in TL.CURA['feiticos']
def tom_do(k): g = (_feit().get(k) or {}).get('grau', 0); return TL.TOM_DO_GRAU.get(g, 3)
def tom_de(E, pid):
    """o tom de uma pessoa, de 0 a 4. O personagem: o que mostrou na vela (nada, mudo). A gente: a cadeira que tem, ou o maior grau que sabe"""
    if _noite_muda(E): return 0
    p = E['gente'].get(pid) or {}; t = (p.get('marca') or {}).get('tom')
    if isinstance(t, dict): g = t.get('g', 0) - (1 if (t.get('cai') or 0) >= _dia(E) else 0); return max(0, g)
    if p.get('jogador'): return 0
    if pid in TR.GENTE and 'tom' in TR.GENTE[pid]: return TR.GENTE[pid]['tom']
    return max([tom_do(k) for k in p.get('feiticos') or [] if k in _feit()] + [0])


def tom(E, pid, a):
    """a prova do tom, na vela da ponte ou no portão: UM feitiço que ele sabe, a Mana dele, sem dado"""
    import estado
    p = E['gente'][pid]; m = _m(E, pid); fs = [k for k in p.get('feiticos') or [] if k in _feit()]; t = m.get('tom'); T_ = __import__('tabelas')
    tab = '\n'.join([f"- {T_.nome_feitico(k)} [{k}], {_feit()[k]['mana']} de Mana: {TL.TOM_DIZ[tom_do(k)]}" + ('. É CURA: mostrada, não se nega nem se cobra; sete dadas valem 90 dias sem dízimo' if _e_cura(k) else '') for k in fs] + [f'- nada: {TL.TOM_DIZ[0]}'])
    cab = f"O tom dele: {TL.TOM[tom_de(E, pid)]}" + (f" (mostrou {t['com'] or 'nada'}, no Dia {t['dia']})" if t else ' (não mostrou nada)') + '. ' + _contra('tom')
    if not a: return cab + '\nO que cada escolha dá e cobra (`tom FEITIÇO`, na ponte ou numa cidade de Orvália):\n' + tab
    lid, r = _aqui(E, pid, 'mostrar o tom')
    if r != ORV: _nao('a vela do tom só há em Orvália, da ponte para lá.')
    n = ' '.join(a).lower(); k = None if n == 'nada' else next((k for k in fs if n in (k, T_.nome_feitico(k).lower())), 0)
    if k == 0: _nao('esse feitiço ele não sabe.\n' + tab)
    g = tom_do(k) if k else 0
    if t and _dia(E) - t['dia'] < TL.TOM_REFAZ and g <= t['g']: _nao(f"a prova se refaz depois de {TL.TOM_REFAZ} dias (Dia {t['dia'] + TL.TOM_REFAZ}), ou na hora, para subir.")
    c = _feit()[k]['mana'] if k else 0
    if estado.mana(p) < c: _nao(f'pede {c} de Mana, e ele tem {estado.mana(p)}.')
    _ap(E, 'lancar', ([['pessoa', pid, 'mana', 'soma', -c]] if c else []) + [_poe(pid, 'tom', dict(g=g, com=k, dia=_dia(E)))] + R.aprende(E, pid, ORV, 'tom'), pid, f"{p['nome']} " + (f'acende a vela com {T_.nome_feitico(k)}: tom de {TL.TOM[g]}' if k else 'não mostra nada: leva fita cinza'))
    return (f'A vela pega. Tom: {TL.TOM_DIZ[g]}.' if k else 'A vela fica apagada, e amarram-lhe a fita cinza no braço.') + (' Mostrou cura: em cidade de Orvália vão bater à porta dele.' if k and _e_cura(k) else '')
def _contra(k): a, b, c = TL.CONTRA[k]; return f'Quando é ruim: {a}. O que anula: {b}. Quem mais quer: {c}.'


def _isento(E, pid): return _guia(E, pid, ORV, 'lei_dizimo') or _guia(E, pid, ORV, 'dizimo') or (R.disse(E, 'isenta') or 0) >= _dia(E)
def dizimo(E, pid):
    """('mana'|'prata', quanto): um décimo da Mana máxima (mínimo 1); mudo, 6 de prata"""
    import estado; return ('prata', TL.DIZIMO['mudo']) if tom_de(E, pid) == 0 else ('mana', max(1, math.ceil(estado.mana_max(E['gente'][pid]) * TL.DIZIMO['parte'])))
def _cobra_dizimo(E, pid, lid):
    import estado
    if _isento(E, pid): return []
    k, n = dizimo(E, pid); p = E['gente'][pid]; tem = estado.mana(p) if k == 'mana' else p['moedas']
    if tem < n: return crime(E, pid, 'dizimo')
    _ap(E, 'reino', ([['pessoa', pid, 'mana', 'soma', -n]] if k == 'mana' else [['pessoa', pid, 'moedas', 'soma', -n], ['estoque', lid, 'prata', 'soma', n]]) + [_poe(pid, 'dizimo', _dia(E))], pid, f"{p['nome']} dá o dízimo: {n} de {'Mana' if k == 'mana' else 'prata'}", lid)
    return [f"O portão toma o dízimo: {n} de {'Mana' if k == 'mana' else 'prata'}."]


def selo(E, pid, a):
    """o selo da obra em Orvália: a tela mostra as três vias; a escolha vale para a próxima venda da peça"""
    import mercado
    lid, r = _aqui(E, pid, 'selar obra')
    if r != ORV: _nao('o selo da obra é lei de Orvália.')
    if not a: return 'De que peça? `selo ITEM`. ' + _contra('selo')
    it = _peca(E, a[0], pid); t = tom_de(E, pid); calada = not (_ess(it) or it.get('encanto') or any(isinstance(e, dict) and e.get('runa') for e in it.get('efeitos') or [])); p0 = mercado.valor(it); S = TL.SELO
    sel = _selador(E, lid); vias = {'pago': (1 - S['parte'], f"15% vai a {_nm(E, sel) if sel else 'um selador'}, e a fama da venda é dele"), 'proprio': (S['calada'] if calada else 1.0, 'selado por ele' + (', mas a peça não tem encanto, runa nem essência: vende a 80%' if calada else ', sem taxa')), 'fora': (S['por_fora'], 'sem selo: 115% do preço, sem fama, e 20 em 100 de perder a peça e pagar o preço dela')}
    if len(a) < 2 or a[1] not in vias: return f"As três vias de {it['nome']}: " + ' · '.join(f'`selo {a[0]} {k}`: vale {math.floor(p0 * f)} ({d})' + ('' if k != 'proprio' or t >= 2 else ' [pede tom de fala: ele não tem]') for k, (f, d) in vias.items()) + '. ' + _contra('selo')
    if a[1] == 'proprio' and t < 2: _nao('para selar a própria obra é preciso tom de fala.')
    if a[1] == 'pago' and not sel: _nao('não há aqui quem tenha tom de fala para selar.')
    _ap(E, 'servico', [_poe(pid, 'selo', {**(_m(E, pid).get('selo') or {}), a[0]: a[1]})], pid, f"{_nm(E, pid)} escolhe o selo de {it['nome']}: {a[1]}"); return f"Feito: {vias[a[1]][1]}. Agora `mercado.py vender {a[0]}`."
def _selador(E, lid): return next((k for k in _gente(E, lid) if tom_de(E, k) >= 2 and not E['gente'][k].get('jogador')), None)


def _pede_cura(E, pid):
    """a mão aberta: quem mostrou cura recebe, por dia em cidade, 35 em 100 de um pedido à porta. Negar não custa nada na hora: conta"""
    import caixa, estado, gente
    t = _m(E, pid).get('tom') or {}; lid = E['gente'][pid]['lugar']; d = _dia(E); m = _m(E, pid)
    if not t.get('com') or not _e_cura(t['com']) or estado.fora(E, pid) or (R.cidade(lid) or {}).get('tipo') != 'cidade' or R.reino_de(E, lid) != ORV: return
    if any(x.get('motivo') == 'a mão aberta' for _, x in caixa.abertos(E)) or estado.sorte(E, f'reinos|cura|{pid}').random() >= TL.CURA['pede']: return
    c = _feit()[t['com']]['mana']; g = _gente(E, lid, (pid,)); q = estado.sorte(E, f'reinos|cura|quem|{pid}').choice(g) if g else 'uma mulher com uma criança no colo'
    cu = m.get('curas') or {}; dei = [x for x in cu.get('dei') or [] if d - x < 364][-6:] + [d]; neg = [x for x in cu.get('neguei') or [] if d - x < TL.CURA['janela']] + [d]
    ok = [_poe(pid, 'curas', dict(cu, dei=[] if len(dei) >= TL.CURA['isenta'] else dei)), ['pessoa', pid, 'mana', 'soma', -c]] + (gente.lembra(E, q, pid, 'curou-me à porta, e não cobrou', 1) if q in E['gente'] else []) + ([R.disse_ef('isenta', d + TL.CURA['dias'])] if len(dei) >= TL.CURA['isenta'] else [])
    caixa.nova(E, q, f'que ele cure ({c} de Mana)', d + 1, dict(a=f'cura, sem cobrar ({len(dei)} de {TL.CURA["isenta"]} para 90 dias sem dízimo)', b='cura, e cobra 5 de prata', c='nega'),
               dict(a=ok, b=[ok[1], _poe(pid, 'curas', dict(cu, cobrei=d))] + ([['pessoa', q, 'moedas', 'soma', -5], ['pessoa', pid, 'moedas', 'soma', 5]] if q in E['gente'] and E['gente'][q]['moedas'] >= 5 else []), c=[_poe(pid, 'curas', dict(cu, neguei=neg))]), 'c', motivo='a mão aberta')


# ---------- QUITÂNIA: o cordão ----------
def devido(n): return int(n.get('valor', 0) + n.get('juros', 0))
def _exec(n): return bool(n.get('calote') or n.get('braco'))      # o nó que já se executou
def executado(E, pid): return any(_exec(n) for n in (_m(E, pid).get('nos') or {}).values())
def firme(E, pid): return sum(devido(n) for n in (_m(E, pid).get('nos') or {}).values() if not _exec(n))      # o que um credor ainda espera receber: só isto o protege, e só isto o faz de casa
def deve(E, pid): m = _m(E, pid); return sum(devido(n) for n in (m.get('nos') or {}).values()) + ((m.get('palavra') or {}).get('valor') or 0)
def faixa(E, pid): s = firme(E, pid) or min(1, deve(E, pid)); return next((q, n) for q, n in reversed(TL.FAIXA) if s >= q)
def _cordao(E, pid):
    m = _m(E, pid); s = deve(E, pid); x = s - firme(E, pid)
    return faixa(E, pid)[1] + (f', {s} de prata' if s else '') + (f' em {_s(len(m["nos"]), "nó")}' if m.get('nos') else '') + (', com a palavra empenhada' if m.get('palavra') else '') + (f'; {x} do que já se executou, e isso não o protege de ninguém' if x else '')
def _prazo(E, pid, n):
    """(o dia que ainda vem, ou None; o que acontece): nunca uma data que já passou"""
    d = _dia(E); mar = R.de(E, pid) == MAR; x = n['vence'] + TL.NO['calote'] + 1
    if n.get('casa'): return None, f"executado: a oficina paga {TL.NO['oficina']} de prata por semana"
    if n.get('braco'):
        if mar or _procurado(E, pid): return None, 'executado: trabalha até pagar' + ('' if mar else ', e é procurado')
        x = d + 28 - (d - n.get('fez', d)) % 28; return x, f'executado: trabalha até pagar; se não abater mais {max(1, _falta(E, n))}, é procurado no Dia {x}'
    return (n['vence'], f"vence no Dia {n['vence']}") if d <= n['vence'] else (None, 'vencido: executa-se quando ele sair das Marés') if mar else (None, 'vencido: executa-se hoje, na virada') if x <= d else (x, f'vencido: executa-se no Dia {x}')
def _juro(n): return math.ceil(n['valor'] * n.get('juro', .1))
def _falta(E, n): c, s = n.get('falta') or (None, 0); return s if c == (_dia(E) - n.get('fez', _dia(E))) // 28 else _juro(n)      # o que falta abater, neste mês do nó executado, para contar como aparecer
def _abate(E, n, q):
    """o nó depois de `q` abatidos, em prata ou em trabalho. No que já se executou, aparece no mês quem abate ao menos o juro dele, de uma vez ou somando"""
    d = _dia(E); j = min(q, n.get('juros', 0)); s = _falta(E, n) - q; return dict(n, juros=n.get('juros', 0) - j, valor=n['valor'] - (q - j), **({} if not n.get('braco') else dict(fez=d, falta=None) if s <= 0 else dict(falta=[(d - n.get('fez', d)) // 28, s])))
def _procurado(E, pid): return (((_m(E, pid).get('procurado') or {}).get(QUI) or {}).get('g') or 0) >= 2
def _ate(E, pid, a): return f' até o Dia {a}' if a >= _dia(E) else ', mas o prazo passou, e espera do lado de cá' if R.de(E, pid) == MAR else ', mas o prazo passou: só até a virada de hoje'      # vai colado ao que vem antes
def _mes(E, n):
    """o empréstimo custa ao menos um mês de juro: quem paga antes do 28º dia já o leva na conta (e no 28º ele não se soma outra vez)"""
    return dict(n, juros=n.get('juros', 0) + math.ceil(n['valor'] * n.get('juro', .1)), mes=True) if n.get('tipo') == 'letra' and not _exec(n) and not n.get('mes') and _dia(E) - n.get('desde', 0) < TL.NO['cada'] else n
def _no_id(m): ks = m.get('nos') or {}; return next(f'n{i}' for i in range(1, 99) if f'n{i}' not in ks)
def diaria(E, pid): import tabelas_mundo as M; return 3 * M.SALARIO.get(E['gente'][pid].get('grau_oficio', 'diarista'), 2)
def nos_de(E, pid):
    """os nós de uma pessoa, para quem lê o cordão: os que ela assinou, ou, na gente de Quitânia, a função pura (diárias da mão × 10 a 60, 0 a 3 filhos; 1 em 30 é quite). None: não tem cordão"""
    import estado
    p = E['gente'].get(pid) or {}; s = deve(E, pid)
    if s: return dict(valor=s, de=next((n['de'] for n in (_m(E, pid).get('nos') or {}).values()), None) or _m(E, pid)['palavra']['casa'], filhos=len([1 for v in (p.get('lacos') or {}).values() if v in ('filho', 'filha')]))
    if p.get('jogador') or R.reino_de(E, p.get('lugar')) != QUI: return None
    return _nos_puro(E, pid, diaria(E, pid))
def _nos_puro(E, chave, dia_):
    import estado; rs = estado.sorte_fixa(E, f'reinos|nos|{chave}'); g = TL.GENTE_NOS
    if rs.randrange(g['quite']) == 0: return dict(valor=0, de=None, filhos=rs.randint(*g['filhos']))
    return dict(valor=dia_ * rs.randint(*g['vezes']), de=rs.choice(list(TL.CASA)), filhos=rs.randint(*g['filhos']))
def diz_nos(x): return 'quite' if not x or not x.get('valor') else f"nós: {x['valor']} ({TL.CASA.get(x['de'], x['de'])}), {_s(x.get('filhos') or 0, 'filho')}"


def _penhor_teto(E, pid, ph):
    import mercado
    k, _, i = ph.partition(':')
    if k == 'peca':
        it = _peca(E, i, pid)
        if __import__('ramos_oficio').neve_fechada(E, i): _nao('obra de neve não serve de penhor: ela derrete.')      # (variedade)
        if it.get('tipo') == 'nucleo' or any((n.get('penhor') or '') == ph for n in (_m(E, pid).get('nos') or {}).values()): _nao('essa peça não serve de penhor.')
        return math.floor(mercado.valor(it) * TL.PENHOR_ATE['peca'])
    if any((n.get('penhor') or '').split(':')[0] == k for n in (_m(E, pid).get('nos') or {}).values()): _nao('isso já está empenhado noutro nó.')
    if k == 'braco': return TL.PENHOR_ATE['braco'] * diaria(E, pid)
    if k == 'oficina' and not _oficina(E, pid): _nao('ele não tem oficina para empenhar.')
    import estado      # (variedade)
    if k == 'oficina' and estado.G.vale(E) and (v := estado.da_etapa('oficina_viva')) and v.tem_lado(E, 'pedra_viva', pid): return 500      # (variedade) a bigorna na pedra viva
    return TL.PENHOR_ATE.get(k) or _nao('o penhor é: ' + ' · '.join(TL.PENHOR) + ' (peca:ID).')
def _penhor_diz(E, ph): k, _, i = str(ph).partition(':'); return (E['itens']['itens'].get(i) or {}).get('nome', 'uma peça') if k == 'peca' else {'braco': 'o braço', 'marca': 'a marca', 'oficina': 'a oficina', 'palavra': 'a palavra'}.get(k, k)
def _loja_paga(it): import mercado; return math.floor(mercado.valor(it) * TL.NO['leilao'])      # por quanto se conta a peça levada, ou a que cumpre a palavra
def _calote_porta(E, pid):
    """por que mesa nenhuma lhe empresta: deu calote há menos de um ano, ou ainda deve do que se executou. None: pode"""
    m = _m(E, pid); ate = m.get('calote') or 0
    if m.get('palavra') or any(n.get('calote') for n in (m.get('nos') or {}).values()): return 'o nome dele está no livro dos que não pagaram, e ainda deve do que se executou: mesa nenhuma lhe empresta, nem aceita letra, até ele acertar' + (f' (e, acertado, só depois do Dia {ate})' if ate >= _dia(E) else '') + '.'
    return f'o nome dele está no livro dos que não pagaram: mesa nenhuma lhe empresta, nem aceita letra, até o Dia {ate}.' if ate >= _dia(E) else None
def _oficina(E, pid): return bool(_m(E, pid).get('oficina_propria'))


def no(E, pid, a):
    """o cordão: ver · pede N penhor=P [assina] · paga ID [N] · adia ID · passa ID QUEM · serve ID ITEM · trabalha ID N · presente QUEM N"""
    import estado, ato, mercado
    m = _m(E, pid); nos = m.get('nos') or {}; p = E['gente'][pid]; d = _dia(E)
    if not a:
        L = [f"O cordão dele: {_cordao(E, pid)}. " + _contra('no')]
        L += [f"- [{i}] {devido(n)} {_a(E, n['de'])}, {_prazo(E, pid, n)[1]}" + (f", penhor: {_penhor_diz(E, n['penhor'])}" if n.get('penhor') else ', sem penhor') + (', do que se executou' if n.get('calote') and not n.get('braco') and not n.get('casa') else '') + (f"; serviço pedido: uma obra Comum{_ate(E, pid, n['serve'])}" if n.get('serve') else '') + (f'; para acertar hoje: {devido(x)}' if (x := _mes(E, n)) is not n else '') for i, n in nos.items()]
        if m.get('palavra'): L.append('- ' + palavra(E, pid, []))
        if (x := _calote_porta(E, pid)): L.append('- ' + x[0].upper() + x[1:])
        return '\n'.join(L + ['`no pede N penhor=P` · `no paga ID [N]` · `no adia ID` · `no passa ID QUEM` · `no serve ID ITEM` · `no trabalha ID N`'] + [f'  {k}: {v}' for k, v in TL.PENHOR.items()])
    c = a[0]; lid, r = _aqui(E, pid, 'mexer no cordão'); perto = r == QUI or lid == _borda(E, QUI)
    if c == 'pede':
        n = _num(a[1] if len(a) > 1 else 0, 'quanto? `no pede N penhor=P`.'); ph = next((x.partition('=')[2] for x in a if x.startswith('penhor=')), None)
        if lid not in ('fiado', 'dois_fiadores'): _nao('empresta-se na Ponte do Fiado (até 100) e na mesa de Dois Fiadores.')
        if lid == 'fiado' and n > TL.NO['ponte']: _nao(f"Ximeno empresta até {TL.NO['ponte']}. O resto, em Dois Fiadores.")
        if (x := _calote_porta(E, pid)): _nao(x)
        if len(nos) >= TL.NO['maximo']: _nao('no cordão dele não cabe mais nó.')
        if any(x['vence'] < d for x in nos.values()): _nao('há nó vencido: primeiro esse.')
        if not ph: return 'Sem penhor ninguém empresta. O que se empenha: ' + ' · '.join(f'`{k}` ({v})' for k, v in TL.PENHOR.items())
        t = _penhor_teto(E, pid, ph); cf = R.cofre(E, QUI)
        if n > t: _nao(f'por esse penhor, até {t}.')
        if cf - n < TL.NO['reserva']: _nao('a casa diz que hoje não há prata para emprestar.')
        cred = _creditos(E); casa = min(cred, key=lambda k: abs(cred[k] - 1) + estado.sorte(E, f'reinos|casa|{k}').random() / 9); j = math.ceil(n * TL.NO['juro'])
        if 'assina' not in a: return f"{n} de prata hoje, {_de(E, casa)}. Prazo: Dia {d + TL.NO['prazo']}. Juro: {j} a cada 28 dias, e o primeiro mês se paga mesmo que ele acerte antes. Penhor: {TL.PENHOR[ph.split(':')[0]]}. Passados 28 dias do prazo, executa-se: a dívida cresce {round(100 * TL.NO['custas'])}% de custas, e por um ano, e enquanto sobrar dívida, mesa nenhuma lhe empresta. A cada 28 dias a casa pode pedir um serviço no lugar do juro: duas recusas, e executa-se já, sem esperar o prazo. {_contra('no')} Para assinar: o mesmo comando com `assina`."
        _ap(E, 'servico', [R.cofre_ef(QUI, -n), ['pessoa', pid, 'moedas', 'soma', n], _poe(pid, 'nos', {**nos, _no_id(m): dict(de=casa, valor=n, juro=TL.NO['juro'], vence=d + TL.NO['prazo'], desde=d, penhor=ph, tipo='letra')})] + R.aprende(E, pid, QUI, 'nos'), pid, f"{p['nome']} assina um nó de {n} {_a(E, casa)}, com penhor ({_penhor_diz(E, ph)})")
        return f"Assinado. {n} de prata na bolsa, e um nó a mais no pulso: o cordão dele agora é de {faixa(E, pid)[1]}."
    if c == 'presente':
        import gente
        if r != QUI: _nao('presente vira nó só em Quitânia.')
        q = a[1] if len(a) > 1 else None; x = _num(a[2] if len(a) > 2 else 0, 'de quanto? `no presente QUEM N`.')
        t = gente.presente(E, pid, q, x); _ap(E, 'reino', [_poe(pid, 'favor', {**(m.get('favor') or {}), q: d})], pid, f"{_nm(E, q)} dá um nó no próprio cordão, a favor de {p['nome']}"); return str(t) + f'\n{_nm(E, q)} dá um nó no próprio cordão: deve-lhe um. Vale, uma vez, um degrau a menos num pedido.'
    i = a[1] if len(a) > 1 else ''; n = nos.get(i) or _nao('qual nó? `no` os mostra, com o id.'); sem = {k: v for k, v in nos.items() if k != i}; n = _mes(E, n) if c in ('paga', 'adia', 'trabalha') else n
    if c == 'paga':
        if not (perto or n['de'] in E['gente'] and E['gente'][n['de']]['lugar'] == lid): _nao('paga-se em Quitânia, na ponte, ou em Ermida Verde.')
        q = min(devido(n), _num(a[2], 'quanto?') if len(a) > 2 else devido(n)); para = n['de'] if n['de'] in E['gente'] and E['gente'][n['de']]['estado'] == 'vivo' else QUI; novo = _abate(E, n, q)
        _ap(E, 'servico', _gasta(E, pid, q, para) + [_poe(pid, 'nos', ({**nos, i: novo} if devido(novo) > 0 else sem) or None)], pid, f"{p['nome']} paga {q} de um nó {_a(E, n['de'])}")
        return f'Pago: {q} de prata. ' + (_falta_diz(E, pid, novo) if devido(novo) > 0 else 'O nó se desfaz' + ('. Ele está quite: agora ninguém o perde.' if not sem else '.'))
    if c == 'adia':
        if _exec(n): _nao('o que já se executou não se adia: abate-se, com `no paga` ou `no trabalha`.')
        if n.get('adiou'): _nao('esse nó já foi adiado uma vez.')
        q = math.ceil(devido(n) / 2)
        if not perto: _nao('adia-se em Quitânia, na ponte, ou em Ermida Verde.')
        j = min(q, n.get('juros', 0)); _ap(E, 'servico', _gasta(E, pid, q, QUI) + [_poe(pid, 'nos', {**nos, i: dict(n, juros=n.get('juros', 0) - j, valor=n['valor'] - (q - j), vence=max(d, n['vence']) + 28, adiou=True)})], pid, f"{p['nome']} paga metade de um nó, e ganha 28 dias"); return f'Pagou {q}; o resto vence no Dia {max(d, n["vence"]) + 28}. Uma vez por nó.'
    if c == 'passa':
        q = a[2] if len(a) > 2 else ''
        if q not in E['gente'] or E['gente'][q]['lugar'] != lid or q == pid or n.get('penhor') or n.get('calote'): _nao('o nó sem penhor, que ainda não se executou, passa a alguém que esteja aqui: `no passa ID QUEM`.')
        ok, t = _pede(E, pid, q, 'grande', f'que fique com um nó de {devido(n)}', a)
        if ok: mq = _m(E, q); _ap(E, 'servico', [_poe(pid, 'nos', sem or None), _poe(q, 'nos', {**(mq.get('nos') or {}), _no_id(mq): dict(n, tipo='herdado')})], pid, f"{_nm(E, q)} fica com um nó de {p['nome']}: {devido(n)} {_a(E, n['de'])}")
        return t
    if c == 'serve':
        if not n.get('serve'): _nao('a casa não pediu serviço por esse nó.')
        it = _peca(E, a[2] if len(a) > 2 else '', pid, sai=True); q = min(2 * math.ceil(n['valor'] * n.get('juro', .1)), math.floor(mercado.valor(it))); j = min(q, n.get('juros', 0)); novo = dict(n, juros=n.get('juros', 0) - j, valor=max(0, n['valor'] - (q - j)), serve=None); cx = lid if E['lugares'][lid].get('pop') else R.perto(E, QUI)
        if it.get('feito_por') != pid or it.get('uso') or it['dur'][0] < it['dur'][1] or it.get('tipo') not in ('arma', 'armadura', 'escudo', 'ferramenta'): _nao('serve uma obra da mão dele, inteira, fora de uso.')
        if not perto: _nao('entrega-se em Quitânia, na ponte, ou em Ermida Verde.')
        _ap(E, 'servico', [['item', a[2], 'dono', 'poe', None], ['item', a[2], 'onde', 'poe', cx], ['item', a[2], 'historia', 'junta', f'Dia {d}: serviço pago à casa credora'], _poe(pid, 'nos', ({**nos, i: novo} if devido(novo) else sem) or None)], pid, f"{p['nome']} entrega {it['nome']} à casa: abate {q}"); return f"A casa leva {it['nome']} e abate {q} (o dobro do juro do mês, ou o que a obra vale, se vale menos). Faltam {devido(novo)}."
    if c == 'trabalha':
        if r != QUI: _nao('trabalha-se para o credor em Quitânia.')
        import tabelas_mundo as M
        k = _num(a[2] if len(a) > 2 else 3); sal = M.SALARIO.get(p.get('grau_oficio', 'diarista'), 2); k = min(k, math.ceil(devido(n) / sal)); Q = []
        def abate(_):                                        # bloco a bloco: o que se trabalhou antes da virada conta antes dela
            nos = _m(E, pid).get('nos') or {}
            if i not in nos: return []
            n = _mes(E, nos[i]); Q.append(min(devido(n), sal)); novo = _abate(E, n, Q[-1]); return [_poe(pid, 'nos', {x: y for x, y in {**nos, i: novo}.items() if x != i or devido(y) > 0} or None)]
        f, pq = ato.passa(E, pid, k, 'trabalhar', esforco='pesado', mais=abate, texto=f"{p['nome']} trabalha para {_nm(E, n['de'])}, e abate do nó"); n = (_m(E, pid).get('nos') or {}).get(i)
        return f'{_s(f, "bloco")} de trabalho {"abate" if f == 1 else "abatem"} {sum(Q)}. ' + (_falta_diz(E, pid, n) if n else 'O nó se desfaz.') + (f' Parou: {pq}.' if pq else '')
    _nao('`no pede|paga|adia|passa|serve|trabalha|presente`.')


def _falta_diz(E, pid, n): return f'Faltam {devido(n)}' + (f' ({_prazo(E, pid, n)[1]}).' if n.get('braco') else '.')
def _executa(E, pid, i, porque='Passaram 28 dias do prazo'):
    """o calote: soma as custas, e o penhor se executa. Nenhum penhor vale mais do que rende: a peça conta pelo que uma loja paga, o selo abate um mês de juro, a palavra pede obra que valha a dívida; o que falta fica no cordão, sem penhor, e a mesa se fecha ao nome dele"""
    m = _m(E, pid); nos = dict(m['nos']); n = nos[i]; ph = n.get('penhor') or 'braco'; k, _, iid = ph.partition(':'); d = _dia(E); nm = _nm(E, pid); c = math.ceil(n['valor'] * TL.NO['custas']); s = devido(n) + c; casa = _nm(E, n['de']); ef = []
    L = [f"{porque}: {casa} executa o nó de {devido(n)} de {nm}, com mais {c} de custas: {s}."]
    onde = next((c for c in ('penhor_da_ribeira', 'dois_fiadores', 'fiado', _borda(E, QUI)) if c in E['lugares'] and E['lugares'][c].get('pop')), E['gente'][pid]['lugar'])
    if k == 'peca' and (it := E['itens']['itens'].get(iid)) and it.get('dono') == pid:
        q = _loja_paga(it); ef += [['item', iid, 'dono', 'poe', None], ['item', iid, 'onde', 'poe', onde], ['item', iid, 'historia', 'junta', f'Dia {d}: levada por um nó vencido de {nm}']]; nos[i] = _resto(E, n, s - q); L.append(f"Levam {it['nome']}, contada por {q} de prata." + _resto_diz(E, s - q))
    elif k == 'marca': q = math.ceil(n['valor'] * TL.NO['selo']); ef.append(_veto_ef(E, pid, QUI, 'marca', 90)); nos[i] = _resto(E, n, s - q); L.append(f'A casa põe o nome dele em obra dos outros por 90 dias, e isso abate {q}.' + _resto_diz(E, s - q))
    elif k == 'palavra' and not m.get('palavra'): nos.pop(i); ef.append(_poe(pid, 'palavra', dict(casa=n['de'], ate=d + 28, valor=s))); L.append(f"{casa} cobra a palavra: uma obra da mão dele, Incomum ou melhor, que valha {s} de prata pelo que uma loja paga, entregue em Quitânia ou em Ermida Verde até o Dia {d + 28} (`reinos.py palavra ITEM`). O que faltar fica no cordão. Esse pedido não se recusa.")
    elif k == 'oficina' and _oficina(E, pid): nos[i] = dict(n, casa=True, serve=None, juros=n.get('juros', 0) + c, calote=True); L.append(f"A oficina passa a trabalhar para a casa: {TL.NO['oficina']} de prata por semana, da bolsa dele, até pagar.")
    else: nos[i] = dict(n, braco=True, serve=None, fez=d, juros=n.get('juros', 0) + c, calote=True); L.append('Não há outro penhor que sirva: trabalha para o credor até pagar (`reinos.py no trabalha`), e não abre obra sua em Quitânia enquanto isso. Vinte e oito dias sem abater ao menos o juro do mês, em prata ou em trabalho, e ele é procurado; e enquanto dever, nem o tempo nem o serviço lhe limpam o nome.')
    L.append('A mesa fecha o livro ao nome dele: por um ano, e enquanto sobrar dívida, ninguém ali lhe empresta.')
    ef += [_poe(pid, 'calote', d + TL.NO['fechada']), _poe(pid, 'nos', {x: y for x, y in nos.items() if y} or None)]; _ap(E, 'reino', ef + _pagina(E, pid, QUI, 'calote'), pid, ' '.join(L)); return L
def _resto(E, n, s):
    """o nó do que o penhor não cobriu: sem penhor, com prazo de 28 dias; vencido, resta o braço. None: cobriu tudo"""
    d = _dia(E); return dict(de=n['de'], valor=s, juro=TL.NO['juro'], vence=d + 28, desde=d, penhor=None, tipo='letra', calote=True) if s > 0 else None
def _resto_diz(E, s): return f' Faltam {s}, que ficam no cordão, sem penhor: vencem no Dia {_dia(E) + 28}, e depois disso é o braço.' if s > 0 else ' O nó se desfaz.'


def palavra(E, pid, a):
    lid, r = _aqui(E, pid, 'cumprir a palavra'); w = _m(E, pid).get('palavra')
    if not w: return 'Não há palavra empenhada.'
    v = w.get('valor') or 0
    if not a: return f"{_nm(E, w['casa'])} espera uma obra da mão dele, Incomum ou melhor{_ate(E, pid, w['ate'])}" + (f": a dívida é de {v}, a obra conta pelo que uma loja paga, e o que faltar fica no cordão" if v else '') + '. `reinos.py palavra ITEM`, em Quitânia ou em Ermida Verde.'
    it = _peca(E, a[0], pid, sai=True)
    if it.get('feito_por') != pid or it['cat'] < 1 or it.get('uso') or it['dur'][0] < it['dur'][1] or r != QUI and lid != _borda(E, QUI): _nao('é uma obra da mão dele, Incomum ou melhor, inteira, fora de uso, entregue em Quitânia ou em Ermida Verde.')
    q = _loja_paga(it); falta = max(0, v - q)
    if falta and 'assina' not in a: return f"{it['nome']} conta por {q}, e a dívida é de {v}: faltariam {falta}, que ficam no cordão, sem penhor. Uma obra só, e é a que se entrega. Para entregar assim mesmo: `reinos.py palavra {a[0]} assina`."
    m = _m(E, pid); nos = dict(m.get('nos') or {}); falta and nos.__setitem__(_no_id(m), _resto(E, dict(de=w['casa']), falta))
    _ap(E, 'servico', [['item', a[0], 'dono', 'poe', None], ['item', a[0], 'onde', 'poe', lid], ['item', a[0], 'historia', 'junta', f'Dia {_dia(E)}: {_nm(E, pid)} entregou, pela palavra empenhada'], _poe(pid, 'palavra', None)] + ([_poe(pid, 'nos', nos)] if falta else []), pid, f"{_nm(E, pid)} cumpre a palavra empenhada, com {it['nome']}"); return f"Cumprida. {it['nome']} segue para quem a casa escolheu." + (_resto_diz(E, falta) if falta else ' A dívida acaba ali.' if v else '')


def _queima(E, pid):
    """o primeiro dia do ano, em cidade de Quitânia: queima-se um cordão na praça. É o dele em 1 de 30, e a maior dívida some"""
    import estado
    lid = E['gente'][pid]['lugar']; nos = _m(E, pid).get('nos')
    if _ano(E) != 1 or not nos or R.reino_de(E, lid) != QUI or (R.cidade(lid) or {}).get('tipo') != 'cidade' or estado.fora(E, pid): return []
    if estado.sorte(E, 'reinos|queima').randrange(TL.NO['queima']): return ['A Queima: na praça, tiram um cordão do cesto, e não é o dele. Queimam-no assim mesmo, com palmas.']
    i = max(nos, key=lambda k: devido(nos[k])); n = nos[i]; _ap(E, 'reino', [_poe(pid, 'nos', {k: x for k, x in nos.items() if k != i} or None)], pid, f"a Queima: o cordão sorteado é {_de(E, pid)}, e {devido(n)} que devia {_a(E, n['de'])} somem na praça")
    return [f"A Queima: na praça, o cordão que sai do cesto é o dele. Os {devido(n)} que devia {_a(E, n['de'])} viram fumaça."]


def _nos_virada(E, pid):
    """a volta do cordão: o juro a cada 28 dias, o serviço que a casa pede no lugar dele, o prazo, o calote. Nas Marés só o juro corre: o serviço, a execução e o cartaz esperam do lado de cá"""
    import estado, caixa
    d = _dia(E); m = _m(E, pid); nos = dict(m.get('nos') or {}); no_mar = R.de(E, pid) == MAR; fx = faixa(E, pid)[1]; L = []; muda = False; eu = E['gente'][pid].get('jogador'); duas = set()
    for i, n in list(nos.items()):
        if n.get('terra'): continue      # (variedade) a dívida de Belogar é da área 15 (quedas.py): sem juro, sem braço
        meses = d - n.get('desde', d)
        if meses == TL.NO['cada'] and n.get('mes'): nos[i] = n = dict(n, mes=None); muda = True      # este mês ele já pagou
        elif meses and meses % TL.NO['cada'] == 0 and n.get('tipo') not in ('furto', 'saida'):
            j = math.ceil(n['valor'] * n.get('juro', .1)); chama = eu and not no_mar and not n.get('serve') and not _exec(n) and estado.sorte(E, f'reinos|chama|{i}').random() < TL.NO['chama'].get(fx, 0)
            nos[i] = n = dict(n, juros=n.get('juros', 0) + (0 if chama else j), **({'serve': d + TL.NO['servico']} if chama else {})); muda = True
            if chama: L.append(f"{_nm(E, n['de'])} abre mão do juro do mês, e pede uma obra Comum até o Dia {n['serve']} (`reinos.py no serve {i} ITEM`: abate o dobro do juro, até o que a obra vale). Recusar, ou calar, faz a dívida crescer 10%; duas recusas, e executa-se já.")
        if n.get('serve') and n['serve'] < d and not no_mar:
            nos[i] = n = dict(n, serve=None, negou=n.get('negou', 0) + 1, valor=n['valor'] + math.ceil(n['valor'] * TL.NO['recusa'])); muda = True; L.append(f"O serviço não veio: a dívida {_a(E, n['de'])} cresce 10%." + (' Foi a segunda recusa: executa-se já.' if n['negou'] > 1 else ' Na segunda recusa, executa-se já.'))
            if n['negou'] > 1: nos[i] = n = dict(n, vence=min(n['vence'], d - TL.NO['calote'] - 1)); duas.add(i)
    if muda: _ap(E, 'reino', [_poe(pid, 'nos', nos)], pid, 'o cordão: ' + (' '.join(L) or f'o juro do mês. {_nm(E, pid)} deve {sum(devido(n) for n in nos.values())}'))
    for i, n in list(nos.items()):
        if no_mar or i not in (_m(E, pid).get('nos') or {}) or n.get('terra'): continue      # (variedade)
        if n.get('casa'):                                    # a oficina empenhada paga por semana; sem prata ou sem oficina, resta o braço
            if d % 7 == 0:
                q = min(devido(n), TL.NO['oficina'])
                if _oficina(E, pid) and E['gente'][pid]['moedas'] >= q: j = min(q, n.get('juros', 0)); novo = dict(n, juros=n.get('juros', 0) - j, valor=n['valor'] - (q - j)); _ap(E, 'servico', _gasta(E, pid, q, QUI) + [_poe(pid, 'nos', {x: y for x, y in {**_m(E, pid)['nos'], i: novo}.items() if devido(y) > 0} or None)], pid, f'a semana da oficina vai à casa credora: {q} de prata')
                else: _ap(E, 'reino', [_poe(pid, 'nos', {**_m(E, pid)['nos'], i: dict(n, casa=None, braco=True, fez=d)})], pid, 'a oficina não pagou a semana: resta o braço')
        elif not n.get('braco') and d > n['vence'] + TL.NO['calote']: L += _executa(E, pid, i, *(['A casa pediu serviço duas vezes, e duas vezes ele não veio'] if i in duas or n.get('negou', 0) > 1 else []))
        elif n.get('braco') and d > n.get('fez', d) and (d - n['fez']) % 28 == 0 and not _procurado(E, pid): L += _grau_fora(E, pid)      # todo mês, não só no primeiro: quem tirou o cartaz por outra porta torna a tê-lo
    w = _m(E, pid).get('palavra')
    if w and w['ate'] < d and not no_mar:                    # a palavra quebrada devolve a dívida ao cordão, e o braço a paga
        m = _m(E, pid); nos = {**(m.get('nos') or {}), **({_no_id(m): dict(_resto(E, dict(de=w['casa']), w['valor']), braco=True, fez=d)} if w.get('valor') else {})}
        _ap(E, 'reino', [_poe(pid, 'palavra', None), _poe(pid, 'nos', nos or None)] + R.nova(E, E['gente'][pid]['lugar'], f'{_nm(E, pid)} quebrou palavra empenhada a leste', 2, ('crime',)), pid, f'{_nm(E, pid)} quebra a palavra empenhada'); L += ([f"A palavra não se cumpriu: os {w['valor']} voltam ao cordão, e trabalha para o credor até pagar."] if w.get('valor') else []) + _grau_fora(E, pid)
    return L
def _grau_fora(E, pid):
    m = _m(E, pid); v = R.parte('vida'); _ap(E, 'reino', v.procura(E, pid, QUI, 2, 'calote') if v else [_sub(pid, m, 'procurado', QUI, dict(g=2, por='calote', desde=_dia(E)))], pid, f'{_nm(E, pid)} é procurado em Quitânia: foge do que deve'); return [f'{_nm(E, pid)} é procurado em Quitânia, com cartaz: não é por dever, é por não aparecer.']


# ---------- a letra de obra ----------
def _tabela(cat, peso=1.0): import tabelas_mundo as M; return M.PECA_BASE * M.PECA_VEZES ** cat * peso
def _forma(txt):
    """'espada', 'machado', 'escudo', 'cota' ('malha', 'couro', 'placa') → o dict da peça, ou None"""
    import tabelas as T
    t = txt.lower(); return dict(tipo='arma', familia=t) if t in T.FAMILIAS and t != 'cajado' else dict(tipo='escudo') if t == 'escudo' else dict(tipo='armadura', material={'cota': 'malha'}.get(t, t)) if t in ('cota', 'malha', 'couro', 'placa') else None
def _peso(f): import tabelas_mundo as M; return M.peso_da_peca(f['tipo'], cobre=['tronco', 'braços', 'pernas'] if f['tipo'] == 'armadura' else None, familia=f.get('familia'))
def _cat(txt):
    import tabelas as T; t = str(txt).lower(); return next((i for i, c in enumerate(T.CATS) if t in (c.lower(), str(i), c.lower()[:-1] + 'a')), None)
def letras(E, pid=None): return [(k[6:], l) for k, l in (E['mundo'].get('oculto') or {}).items() if k.startswith('letra/') and isinstance(l, dict) and (pid is None or l.get('de') == pid)]


def portador(E, lid_, de):
    """(o tipo, o id ou None) de quem traz a letra de volta: sai da semente e do id. Quem o odeia é desafeto ou rival vivo dele; sem nenhum, um soldado"""
    import estado
    rs = estado.sorte_fixa(E, f'reinos|letra|{lid_}'); x = rs.randrange(100); s = 0
    for t, q in TL.PORTADOR:
        s += q
        if x < s: break
    vivos = {k: q for k, q in E['gente'].items() if q.get('estado') == 'vivo' and k != de and not q.get('jogador') and q.get('papel') != 'criança'}; ps = []
    if t == 'quem_o_odeia':
        import tabelas_segredo as TS; f = _inimigo_do_fio(E, de); X = TS.REINOS.get('LETRA') or {}
        if f in vivos and rs.random() < X.get('fio', 0): return t, f
        ps = [k for k, q in vivos.items() if sum(y.get('peso', 0) for y in q.get('memoria') or [] if y.get('de') == de) < 0 or (q.get('rival') and _mao(q) >= 2)]
    elif t == 'quem_precisa': ps = [k for k, q in vivos.items() if _sofre(E, q['lugar'])]
    if t in ('nobre', 'mercador'): ps = [k for k, q in vivos.items() if q.get('papel') in ((t, 'senhor') if t == 'nobre' else (t,))]
    if not ps: t = 'soldado' if t in ('quem_o_odeia', 'quem_precisa') else t; ps = [k for k, q in vivos.items() if q.get('papel') in ('guarda', 'capitão', 'aventureiro')]
    return t, rs.choice(sorted(ps)) if ps else None
def _inimigo_do_fio(E, pid):
    import fio, tabelas_segredo as TS
    F = fio.de(E, pid) if fio.vale(E) else None; return fio.inimigo(E, F) if F and F.get('inimigos') and F.get('abertas', 0) >= TS.REINOS['LETRA']['camada'] else None
def _sofre(E, lid):
    l = E['lugares'].get(lid) or {}; pop = l.get('pop') or 0; return bool(pop) and (l.get('estoque') or {}).get('comida', 0) < 10 * pop


def _letra_nova(E, de, lid, f, cat, tab, q, nominal=False):
    """(id, efeitos) da letra que nasce: a volta e o portador saem da semente"""
    import estado
    i = 'l%04d' % ((_oc(E, 'reinos/letra_n') or 0) + 1); t, quem = portador(E, i, de); rs = estado.sorte_fixa(E, f'reinos|letra|volta|{i}')
    return i, [['mundo', 'oculto', 'reinos/letra_n', 'soma', 1], ['mundo', 'oculto', f'letra/{i}', 'poe', dict(de=de, forma=f, cat=cat, q=q, tabela=tab, dia=_dia(E), volta=_dia(E) + rs.randint(*TL.LETRA['volta']), portador=quem, tipo=t, onde=lid, nominal=nominal, fase='corre')]]


def _forma_diz(l, um=False):
    """'espada Rara', 'escudo Raro'; com `um`, o artigo vem junto"""
    import tabelas as T, itens; f = l['forma']; fem = f['tipo'] == 'armadura' or f.get('familia') in itens.FEMININAS
    return ('uma ' if fem else 'um ') * um + f"{f.get('familia') or ('escudo' if f['tipo'] == 'escudo' else 'armadura de ' + f.get('material', ''))} {(itens.FEM if fem else T.CATS)[l['cat']]}"
def letra(E, pid, a):
    """a letra de obra: escreve FORMA CAT [nominal] [assina] · honra ITEM · recompra · prazo · recusa (as três últimas, com a letra de volta na mesa)"""
    import tabelas as T
    m = _m(E, pid); L = letras(E, pid); h = m.get('letras') or {}; p = E['gente'][pid]; d = _dia(E); teto = min(TL.LETRA['teto'], TL.LETRA['abertas'] + h.get('honradas', 0)); volta = next(((i, l) for i, l in L if l['fase'] in ('volta', 'aceita')), None)
    diz = lambda i, l: f"- [{i}] {_forma_diz(l)}: " + ('correndo mundo' + (f", com {_nm(E, l['portador'])}" if l.get('nominal') and l.get('portador') else '') if l['fase'] == 'corre' else f"voltou com {_nm(E, l['portador']) if l.get('portador') else TL.PORTADOR_DIZ[l['tipo']]}; entrega{_ate(E, pid, l['ate'])}; recompra: {math.ceil(l['tabela'] * TL.LETRA['resgate'])} de prata")
    if not a: return '\n'.join([f"Letras de obra dele: {len(L)} de {teto}" + ('. A mesa não aceita mais letra dele' if h.get('nunca') else '') + '. ' + _contra('letra')] + [diz(i, l) for i, l in L] + ['`letra escreve FORMA CATEGORIA [nominal]` (em Dois Fiadores) · `letra honra ITEM` · `letra recompra` · `letra prazo` · `letra recusa`'])
    lid, r = _aqui(E, pid, 'tratar de letra'); c = a[0]
    if c == 'escreve':
        f = _forma(a[1]) if len(a) > 1 else None; cat = _cat(a[2]) if len(a) > 2 else None; nom = 'nominal' in a
        if lid != 'dois_fiadores': _nao('letra de obra se escreve na mesa de Dois Fiadores.')
        if h.get('nunca'): _nao('a mesa olha o nome, e devolve a pena: não aceita mais.')
        if (x := _calote_porta(E, pid)): _nao(x)
        if not f or cat is None or cat > TL.LETRA['ate_cat']: _nao('diga a forma (uma arma, escudo, malha, couro ou placa) e a categoria, até a Rara: `letra escreve espada Rara`.')
        if _mao(p) < 2 * cat: _nao('a mesa conhece mão: essa categoria a dele ainda não alcança.')
        if len(L) >= teto: _nao(f'ele já tem {_s(len(L), "letra aberta", "letras abertas")}: cada uma honrada abre mais uma, até três.')
        tab = _tabela(cat, _peso(f)); q = math.floor(tab * TL.LETRA['nominal' if nom else 'paga']); i, ef = _letra_nova(E, pid, lid, f, cat, tab, q, nom); por = ef[1][4]
        if _caixa(E, lid) < q: _nao('a mesa não tem essa prata hoje: volte na semana que vem.')
        quem = _nm(E, por['portador']) if por['portador'] else 'um soldado sem nome'
        if 'assina' not in a: return f"{q} de prata hoje por {_forma_diz(por, True)}, que se forja quando o papel voltar, na mão de quem estiver com ele. " + (f'Nominal: é para {quem}. ' if nom else 'A nominal paga menos, e diz antes para quem é. ') + f"Quando voltar: 42 dias para entregar; recomprar custa {math.ceil(tab * TL.LETRA['resgate'])}. {_contra('letra')} Para assinar, o mesmo comando com `assina`."
        _ap(E, 'servico', [['estoque', lid, 'prata', 'soma', -q], ['pessoa', pid, 'moedas', 'soma', q]] + ef + R.aprende(E, pid, QUI, 'letra'), pid, f"{p['nome']} assina uma letra de obra: {_forma_diz(por)}, por {q} de prata"); return f'Assinada. {q} de prata na bolsa. O papel sai pela porta antes dele.'
    if not volta: _nao('nenhuma letra dele voltou ainda.')
    i, l = volta; quem = l.get('portador') if l.get('portador') in E['gente'] and E['gente'][l['portador']]['estado'] == 'vivo' else None
    if c == 'honra':
        it = _peca(E, a[1] if len(a) > 1 else '', pid, sai=True); f = l['forma']
        if it.get('feito_por') != pid or it['tipo'] != f['tipo'] or f.get('familia') and it.get('familia') != f['familia'] or f.get('material') and it.get('material') != f['material'] or it['cat'] < l['cat'] or it['dur'][0] < it['dur'][1] or it.get('uso'): _nao(f'a letra pede {_forma_diz(l, True)} (ou melhor): obra da mão dele, inteira e fora de uso.')
        ef = [['item', a[1], 'dono', 'poe', quem]] + ([] if quem else [['item', a[1], 'onde', 'poe', lid]]) + [['item', a[1], 'historia', 'junta', f'Dia {d}: paga uma letra de {p["nome"]}']] + _letra_acaba(E, i, 'a') + [_poe(pid, 'letras', dict(h, honradas=h.get('honradas', 0) + 1)), ['mundo', 'oculto', 'fora/r_quitania/selo', 'poe', dict(conta=(_oc(E, 'fora/r_quitania/selo') or {}).get('conta', 0) + 1)]]
        _ap(E, 'servico', ef, pid, f"{p['nome']} honra a letra: {it['nome']} vai a {_nm(E, quem) if quem else 'quem a trouxe'}"); _quita(E); s = _selo_fala(E); return f"Honrada. {it['nome']} sai na mão de {_nm(E, quem) if quem else 'quem a trouxe'}. A mesa abre mais uma letra a ele." + (f'\n{s}' if s else '')
    if c == 'recompra':
        n = math.ceil(l['tabela'] * TL.LETRA['resgate']); _ap(E, 'servico', _gasta(E, pid, n, quem or lid) + _letra_acaba(E, i, 'a'), pid, f"{p['nome']} recompra a letra por {n} de prata"); _quita(E); return f'Recomprada por {n} de prata. O papel queima bem.'
    if c == 'prazo':
        if l.get('prazo'): _nao('prazo se pede uma vez.')
        if not quem or E['gente'][quem]['lugar'] != lid and not l.get('aqui') == lid: _nao('o portador não está aqui para ouvir.')
        ok, t = _pede(E, pid, quem, 'grande', 'mais 28 dias para a letra', a) if E['gente'][quem]['lugar'] == lid else (None, 'o portador já foi: o prazo se pedia na porta.')
        if ok is not None: _ap(E, 'servico', [['mundo', 'oculto', f'letra/{i}', 'poe', dict(l, prazo=True, ate=l['ate'] + (TL.LETRA['mais'] if ok else 0))]] + _fecha(E, l.get('cx'), 'a'), pid, 'a letra: ' + ('mais 28 dias' if ok else 'o prazo não muda')); _quita(E)
        return t
    if c == 'recusa': return '\n'.join(_calote_letra(E, pid, i))
    _nao('`letra escreve|honra|recompra|prazo|recusa`.')
def _selo_fala(E):
    import tabelas_segredo as TS; X = TS.REINOS.get('LETRA') or {}; return TS.REINOS.get('SELO_FALA') if (_oc(E, 'fora/r_quitania/selo') or {}).get('conta') == X.get('conta', -1) else None


def _fecha(E, xid, com):
    """efeitos: o pedido que o próprio ato resolveu sai da caixa com a opção `com` (depois de gravar: caixa.quita). O efeito guardado na caixa é velho no dia da resposta: ele nunca reescreve a coisa inteira"""
    x = (E['mundo'].get('caixa') or {}).get(xid) if xid else None; return [['mundo', 'caixa', xid, 'fim', 'poe', com]] if x and x.get('fim') is None else []
def _letra_acaba(E, i, com): return [['mundo', 'oculto', f'letra/{i}', 'poe', None]] + ([['mundo', 'oculto', f'reinos/disse.{i}', 'poe', None]] if i in (_oc(E, 'reinos/disse') or {}) else []) + _fecha(E, (_oc(E, f'letra/{i}') or {}).get('cx'), com)
def _quita(E): import caixa; caixa.quita(E)


def _calote_letra(E, pid, i):
    l = _oc(E, f'letra/{i}'); nm = _nm(E, pid); m = _m(E, pid); ef = _letra_acaba(E, i, 'b') + [_poe(pid, 'letras', dict(m.get('letras') or {}, nunca=True)), _poe(pid, 'calote', _dia(E) + TL.NO['fechada'])]
    import gente
    if l.get('portador') in E['gente']: ef += gente.lembra(E, l['portador'], pid, 'não honrou a letra que assinou', -3)
    ef += R.nova(E, E['gente'][pid]['lugar'], f'{nm} assinou uma letra e não a honrou', 2, ('crime',), ja=ef)
    q = 'dois_fiadores' if 'dois_fiadores' in E['lugares'] else _borda(E, QUI)
    if q in E['lugares'] and q != E['gente'][pid]['lugar']: ef += R.nova(E, q, f'o papel de {nm} não vale o fio que o amarra', 2, ('crime',), ja=ef)
    _ap(E, 'reino', ef, pid, f'{nm} não honra a letra'); _quita(E); return [f'A letra não se honra. A notícia corre dos dois lados da fronteira, e a mesa de Dois Fiadores nunca mais aceita letra dele; e por um ano ninguém ali lhe empresta.']


def _letras_virada(E):
    """a letra que volta: no dia dela, o portador aparece onde ele estiver (nas Marés não entra: espera do lado de cá). O prazo que passa é calote. A letra da gente do mundo se resolve sozinha"""
    import caixa, estado
    d = _dia(E); L = []
    for i, l in letras(E):
        de = l['de']; p = E['gente'].get(de)
        if not p or p['estado'] != 'vivo':
            if l['fase'] == 'corre' and d >= l['volta']: _letra_orfa(E, i, l)
            continue
        if not p.get('jogador'):
            if d >= l['volta']: L += _letra_da_gente(E, i, l)
            continue
        if l['fase'] == 'corre' and d >= l['volta'] and not estado.fora(E, de) and R.de(E, de) != MAR:
            q = l.get('portador') if l.get('portador') in E['gente'] and E['gente'][l['portador']]['estado'] == 'vivo' else None; l = dict(l, portador=q, fase='volta', ate=d + TL.LETRA['entrega'], aqui=p['lugar'])
            f = lambda quem: caixa.nova(E, quem, f"o que diz a letra que ele assinou no Dia {l['dia']}: {_forma_diz(l, True)}", d + TL.LETRA['prazo'], dict(a=f"forja e entrega até o Dia {l['ate']}", b='recusa: calote'), dict(a=[], b=[['mundo', 'oculto', f'reinos/disse.{i}', 'poe', 'recusa']]), 'a',
                       motivo=f"{TL.PORTADOR_DIZ[l['tipo']]}; também se recompra (`letra recompra`, {math.ceil(l['tabela'] * TL.LETRA['resgate'])} de prata) ou se pede prazo")
            x = (f(q) if q else None) or f(TL.PORTADOR_DIZ['soldado'])      # quem o teme não vem ele mesmo: manda o papel por outro
            estado.aplica(E, 'reino', [['mundo', 'oculto', f'letra/{i}', 'poe', dict(l, **({'cx': x} if x else {}))]], onde=p['lugar'], quem=[de], texto='a letra de obra volta, na mão de quem a comprou')
        elif l['fase'] in ('volta', 'aceita') and R.de(E, de) != MAR and (l['ate'] < d or (_oc(E, 'reinos/disse') or {}).get(i) == 'recusa'): L += _calote_letra(E, de, i)
    if (x := [k for k in _oc(E, 'reinos/disse') or {} if re.fullmatch(r'l\d+', k) and not _oc(E, f'letra/{k}')]): estado.aplica(E, 'reino', [['mundo', 'oculto', f'reinos/disse.{k}', 'poe', None] for k in x], texto='(segredo do Mestre) a resposta a um papel que já se resolveu não vale nada')
    return L
def _letra_orfa(E, i, l):
    """a letra de um mestre morto: em Penhor da Ribeira, pode vir à mão do jogador; senão, vira papel"""
    import estado; estado.aplica(E, 'reino', [['mundo', 'oculto', f'letra/{i}', 'poe', dict(l, fase='orfa', volta=_dia(E))]], texto='(segredo do Mestre) uma letra de quem já morreu vai a leilão')
def _letra_da_gente(E, i, l):
    """o ferreiro sem prata que escreveu: 3 em 4 honram (a peça da mão dele, da matéria do lugar, ou a prata, para o portador); 1 em 4, não, e corre a notícia"""
    import estado, itens
    p = E['gente'][l['de']]; q = l.get('portador') if l.get('portador') in E['gente'] and E['gente'][l['portador']]['estado'] == 'vivo' else None; ok = estado.sorte_fixa(E, f'reinos|honra|{i}').random() < .75; ef = [['mundo', 'oculto', f'letra/{i}', 'poe', None]]
    if ok and q: ef.append(['item', 'nasce', itens.item(**{k: v for k, v in l['forma'].items()}, cat=l['cat'], dono=q, feito_por=l['de'], historia=[f'Dia {_dia(E)}: paga uma letra de {p["nome"]}'])])
    else: ef += R.nova(E, p['lugar'], f"{p['nome']} assinou uma letra a leste e não a honrou", 1, ('crime',))
    estado.aplica(E, 'reino', ef, onde=p['lugar'], quem=[l['de']], texto=f"a letra de {p['nome']} volta: " + ('honrada' if ok and q else 'não honrada')); return []


# ---------- AS MOEDAS ----------
def _creditos(E): return dict(TL.CREDITO, **((R.fora(E).get(QUI) or {}).get('credito') or {}))
def claros(E, pid):
    """(inteiros, meios, apagados): por leva, pela idade"""
    d = _dia(E); i = h = v = 0
    for n, q in _m(E, pid).get('claros') or []:
        if d - q <= TL.CLARO['inteiro']: i += n
        elif d - q <= TL.CLARO['metade']: h += n
        else: v += n
    return i, h, v
def _tira_claros(E, pid, vale):
    """a marca nova depois de gastar `vale` claros (o meio claro vale metade; os mais velhos primeiro), ou None se não chega"""
    d = _dia(E); L = [list(x) for x in sorted(_m(E, pid).get('claros') or [], key=lambda x: x[1])]; falta = vale
    for x in L:
        f = 1 if d - x[1] <= TL.CLARO['inteiro'] else .5 if d - x[1] <= TL.CLARO['metade'] else 0
        if f and falta > 0: k = min(x[0], math.ceil(falta / f)); x[0] -= k; falta -= k * f
    return None if falta > 0 else [x for x in L if x[0] > 0] or None
def papel_vale(E, pid, casa):
    """o que valem hoje, em letras, os papéis de uma casa: +1% por semana, até 50"""
    n, d0 = (_m(E, pid).get('papeis') or {}).get(casa) or (0, 0); return n + min(TL.PAPEL['teto'], n) * TL.PAPEL['semana'] * ((_dia(E) - d0) // 7)
def prego_vale(E, pid): import tabelas_mundo as M; h = _mao(E['gente'][pid]); return M.SALARIO['mestre' if h >= 6 else 'oficial' if h >= 4 else 'aprendiz'] if h >= TL.PREGO['mao'] else 0
def _pregos(E, pid): return dict(dict(rua={}, tenho={}, chama=None, falso=False), **(_m(E, pid).get('pregos') or {}))
def _na_rua(x): return sum(n for n, _ in x['rua'].values())
def _raspa(E, pid):
    """o nome some da pedra, e com ele o de ser de lá (quem nasceu lá não deixa de ter nascido)"""
    m = _m(E, pid); return [_poe(pid, 'nome_pedra', None), _veto_ef(E, pid, GRU, 'nome', None)] + ([_sub(pid, m, 'cidadania', GRU, None)] if GRU in (m.get('cidadania') or {}) else [])
def na_pedra(E, pid): return bool(_m(E, pid).get('nome_pedra'))
def prego_teto(E, pid): return TL.PREGO['rua'] * _mao(E['gente'][pid]) * (2 if na_pedra(E, pid) else 1)


def paga_ef(E, pid, lid, moeda, n):
    """os efeitos de pagar n pregos ou furadas a um lugar (reinos.paga); um texto com o porquê, se não dá"""
    m = _m(E, pid)
    if moeda == 'furada':
        f = m.get('furadas') or 0; return [_poe(pid, 'furadas', f - n or None), ['estoque', lid, 'sal', 'soma', TL.FURADA['sal'] * n]] if f >= n else f'ele tem {f}'
    x = _pregos(E, pid); seu = x['tenho'].get(pid, 0)
    if x['falso']: return 'prego dele não vale mais'
    if seu < n: return f'ele tem {seu} batidos'
    rua = {**x['rua'], lid: [(x['rua'].get(lid) or [0])[0] + n, (x['rua'].get(lid) or [0, _dia(E)])[1]]}; return [_poe(pid, 'pregos', dict(x, rua=rua, tenho={k: v for k, v in {**x['tenho'], pid: seu - n}.items() if v}))]


def _claro_hoje(E): f = getattr(R.parte('mesa'), 'moeda_fator', None); return f(E, ORV) if f else 1.0      # os fornos apagados (o movimento da semana, reinos_mesa): o claro custa mais, e volta por mais, na mesma conta; comprar e trocar segue dando prejuízo (10 e 6)
def _onde_vale(E, moeda, lid): r = R.reino_de(E, lid); return r == TL.MOEDA[moeda].get('r')
def compra(E, pid, a):
    """`compra BEM N com=claro|papel|prego|furada|corvo`: com a moeda da terra, sai sem os 10% de quem paga em prata. `compra claro|papel|furada N [casa=K]`: a própria moeda, em prata"""
    import mercado, estado
    if len(a) < 2: _nao('`compra BEM N com=MOEDA`, ou `compra claro|papel|furada N`. ' + ' · '.join(f'{k}: {v["diz"]}' for k, v in TL.MOEDA.items() if k != 'corvo'))
    lid, r = _aqui(E, pid, 'comprar'); com = next((x.partition('=')[2] for x in a if x.startswith('com=')), None); p = E['gente'][pid]; m = _m(E, pid); d = _dia(E); b, n = a[0], _num(a[1])
    if b in ('claro', 'papel', 'furada') and not com:
        if not _onde_vale(E, b, lid): _nao(f'{TL.MOEDA[b]["nome"]} só se compra na terra dele.')
        if b == 'claro':
            c = math.ceil(round(TL.MOEDA['claro']['vale'] * n * _claro_hoje(E), 6)); _ap(E, 'compra', _gasta(E, pid, c, lid) + [_poe(pid, 'claros', (m.get('claros') or []) + [[n, d]])] + R.aprende(E, pid, ORV, 'moeda'), pid, f"{p['nome']} compra {_s(n, 'claro')} por {c} de prata"); return f'{_s(n, "claro")} por {c} de prata{", mais caro: os fornos estão apagados" if c > TL.MOEDA["claro"]["vale"] * n else ""}. Inteiros por 40 dias. {_contra("claro")}'
        if b == 'furada':
            if (E['lugares'][lid].get('estoque') or {}).get('sal', 0) < 3 * n: _nao('o porto não tem sal para tantas.')
            _ap(E, 'compra', _gasta(E, pid, 10 * n, lid) + [['estoque', lid, 'sal', 'soma', -3 * n], _poe(pid, 'furadas', (m.get('furadas') or 0) + n)], pid, f"{p['nome']} compra {_s(n, 'furada')} por {10 * n} de prata"); return f'{_s(n, "furada")} por {10 * n} de prata. Chuva come uma em dez.'
        casa = next((x.partition('=')[2] for x in a if x.startswith('casa=')), 'casa_mae'); C = _creditos(E)
        if casa not in C: _nao('as casas: ' + ', '.join(C) + '.')
        if C[casa] < TL.CREDITO_FILA: _nao(f'na porta {_de(E, casa)} há fila: hoje ela não assina papel novo.')
        k = m.get('papeis') or {}
        if (k.get(casa) or [0])[0] + n > TL.PAPEL['teto']: _nao(f"uma casa assina até {TL.PAPEL['teto']} a cada um.")
        c = math.ceil(round(10 * n * C[casa], 6)); velho = papel_vale(E, pid, casa); _ap(E, 'compra', _gasta(E, pid, c, QUI) + [_poe(pid, 'papeis', {**k, casa: [math.floor(velho) + n, d]})], pid, f"{p['nome']} compra {_s(n, 'letra', 'letras')} {_de(E, casa)} por {c} de prata"); return f'{n} de papel {_de(E, casa)} por {c} de prata (o crédito dela hoje: {C[casa]:.2f}). {_contra("papel")}'.replace('.', ',', 0)
    com = com or 'corvo'
    if com not in TL.MOEDA: _nao('as moedas: ' + ', '.join(TL.MOEDA) + '.')
    if com == 'corvo': return mercado.comprar(E, pid, b, n)['texto']
    if not _onde_vale(E, com, lid): _nao(f'aqui ninguém aceita {TL.MOEDA[com]["nome"]}.')
    if mercado.preco(E, lid, b) is None or not mercado.tem_mercado(E, lid): _nao(f'a loja não negocia "{b}".')
    tem = (E['lugares'][lid]['estoque'] or {}).get(b, 0)
    if tem < n: _nao(f"a loja só tem {tem:g} de {estado.nome_bem(b)}.")
    if da_vez(E) == 'luto' and r == MAR and E['relogio']['bloco'] >= 4: _nao('é a maré do prato vazio: do entardecer em diante, loja fechada.')
    c = mercado.custa(E, lid, b, n, pid); real = max(math.ceil(c / (TL.DEZ_POR_CENTO if r in (ORV, GRU) else 1) - 1e-9), mercado.paga(E, pid, b, n) + 1); cr = _creditos(E)      # o piso: com a moeda da terra não se compra por menos do que a loja paga de volta
    if com == 'claro':
        q = math.ceil(real / 10 * 2) / 2; nv = _tira_claros(E, pid, q); i, h, _ = claros(E, pid); (nv is None and i + h / 2 < q) and _nao(f'custa {q:g} claros, e ele tem {i} inteiros e {h} pela metade.'); ef = [_poe(pid, 'claros', nv)]; diz = _s(int(q) if q == int(q) else str(q).replace('.', ','), 'claro')
    elif com == 'papel':
        casa = max((m.get('papeis') or {'': 0}), key=lambda k: papel_vale(E, pid, k) * cr.get(k, 0) if k else 0); q = math.ceil(real / (10 * cr.get(casa, 1))) if casa else 0; v = papel_vale(E, pid, casa) if casa else 0
        if not casa or v < q: _nao(f'custa {q or math.ceil(real / 10)} letras de casa, e ele tem {v:g}.')
        if cr[casa] < TL.CREDITO_FILA: _nao('papel dessa casa hoje ninguém quer: há fila na porta dela.')
        ef = [_poe(pid, 'papeis', {k: v for k, v in {**m['papeis'], casa: [math.floor(v) - q, d]}.items() if v[0] > 0} or None)]; diz = f"{_s(q, 'letra')} {_de(E, casa)}"
    elif com == 'furada': q = math.ceil(real / TL.MOEDA['furada']['vale']); ef = paga_ef(E, pid, lid, 'furada', q); isinstance(ef, str) and _nao(f'custa {q} furadas, e {ef}.'); diz = _s(q, 'furada')
    else:
        v = prego_vale(E, pid); v or _nao('prego se bate com mão de forja: Iniciante não.'); q = math.ceil(real / v); ef = paga_ef(E, pid, lid, 'prego', q); isinstance(ef, str) and _nao(f'custa {q} pregos dele, e {ef} (`prego bate N`).'); diz = _s(q, 'prego')
    _ap(E, 'compra', ef + [['estoque', lid, b, 'soma', -n], ['pessoa', pid, 'carga.' + b, 'soma', n]], pid, f"{p['nome']} compra {n} de {estado.nome_bem(b)} com {diz}"); return f"{n} de {estado.nome_bem(b)} por {diz}, sem os 10% de quem paga em prata." if r in (ORV, GRU) else f"{n} de {estado.nome_bem(b)} por {diz}."


def troca(E, pid, a):
    """`troca claro|papel|furada N [casa=K]`: a moeda de volta a prata, de um caixa que já a tinha"""
    if not a or a[0] not in ('claro', 'papel', 'furada'): _nao('`troca claro|papel|furada N`. O prego não se troca: `prego resgata` paga o dobro.')
    lid, r = _aqui(E, pid, 'trocar moeda'); b, n = a[0], _num(a[1] if len(a) > 1 else 0); m = _m(E, pid); p = E['gente'][pid]; d = _dia(E)
    if b == 'claro':
        if lid != R.ponte(ORV): _nao('claro volta a prata só na Portela das Velas, a 6.')
        if _semana_usou(E, pid, 'claro') + n > TL.MOEDA['claro']['semana']: _nao(f"a ponte troca até {TL.MOEDA['claro']['semana']} por semana.")
        nv = _tira_claros(E, pid, n); i, h, _ = claros(E, pid)
        if i + h / 2 < n: _nao(f'ele tem {i} inteiros e {h} pela metade.')
        q = math.floor(round(6 * n * _claro_hoje(E), 6)); ef = [_poe(pid, 'claros', nv), _semana_ef(E, pid, 'claro', n)]; de = lid
    elif b == 'furada':
        import mercado
        if (m.get('furadas') or 0) < n: _nao(f"ele tem {m.get('furadas') or 0} furadas.")
        if r != MAR: _nao('furada só volta a prata nos portos. Fora, `quebrar N` a faz sal.')
        u = min(TL.VEZ_NUM['sal'] if da_vez(E) == 'sal' else TL.MOEDA['furada']['volta'], max(1, math.floor(3 * (mercado.preco(E, lid, 'sal') or 3)))); q = u * n; ef = [_poe(pid, 'furadas', m['furadas'] - n or None), ['estoque', lid, 'sal', 'soma', 3 * n]]; de = lid      # nunca mais do que vale o sal dela ali: prensar sal barato não vira prata
    else:
        k = m.get('papeis') or {}; casa = next((x.partition('=')[2] for x in a if x.startswith('casa=')), next(iter(k), None)); v = papel_vale(E, pid, casa) if casa in k else 0
        if v < n: _nao(f'ele tem {v:g} de papel dessa casa.')
        cr = _creditos(E)[casa]
        if r == QUI:
            if cr < TL.CREDITO_FILA: teto = max(1, math.floor(v / 2)); n > teto and _nao(f'há fila: a casa paga hoje até metade, {teto}.')
            if _semana_usou(E, pid, 'papel') + n > TL.MOEDA['papel']['semana']: _nao('a mesa troca até 50 por semana.')
            q = math.floor(round(10 * n * cr, 6)); de = QUI
        elif lid in [R.ponte(x) for x in R.IDS] or E['lugares'][lid].get('tipo') in ('cidade', 'capital'): q = math.floor(round(10 * n * cr * TL.PAPEL['fora'] * TL.PAPEL['cambio'].get(R.estado_par(E, *sorted((QUI, r))), .9), 6)); de = lid
        else: _nao('fora de Quitânia, só mercador de ponte ou de cidade compra papel.')
        resto = math.floor(v) - n; ef = [_poe(pid, 'papeis', {x: y for x, y in {**k, casa: [resto, d]}.items() if y[0] > 0} or None), _semana_ef(E, pid, 'papel', n)]
    cx = R.cofre(E, de) if de in R.IDS else _caixa(E, de)
    if cx < q: _nao('o caixa não tem essa prata.')
    _ap(E, 'venda', ef + [R.cofre_ef(de, -q) if de in R.IDS else ['estoque', de, 'prata', 'soma', -q], ['pessoa', pid, 'moedas', 'soma', q]], pid, f"{p['nome']} troca {_moeda(b, n)} por {q} de prata"); return f'{_moeda(b, n)} por {q} de prata.'


# ---------- GRUNDAR: o prego, o Toque, a Porta, o nome na pedra ----------
def prego(E, pid, a):
    """bate N · paga (a cobrança: blocos sem salário) · resgata [QUEM] (o dobro, em prata) · junto QUEM (o mestre vem bater na próxima obra) · devolve QUEM"""
    import ato
    m = _m(E, pid); x = _pregos(E, pid); p = E['gente'][pid]; v = prego_vale(E, pid); teto = prego_teto(E, pid); d = _dia(E); fora_ = _na_rua(x) + x['tenho'].get(pid, 0)
    if not a:
        L = [f"Pregos dele: vale {v} de prata cada; {x['tenho'].get(pid, 0)} na bolsa, {_na_rua(x)} na rua (no máximo {teto})" + ('. MÃO FALSA: ninguém os aceita' if x['falso'] else '') + '. ' + _contra('prego')] + [f"- {n} com {_nm(E, q)}, desde o Dia {q0}" for q, (n, q0) in x['rua'].items()]
        if x['chama']: L.append(f"COBRAM: {_nm(E, x['chama']['de'])}, {_s(x['chama']['n'], 'bloco')} de forja até o Dia {x['chama']['ate']} (`prego paga`, ou `prego resgata`)")
        return '\n'.join(L + [f'- tem {n} {_de(E, q)}: `prego junto {q}` ou `prego devolve {q}`' for q, n in x['tenho'].items() if q != pid] + ['`prego bate N` · `prego paga` · `prego resgata [QUEM]`'])
    lid, r = _aqui(E, pid, 'tratar de prego'); c = a[0]; of = E['lugares'][lid].get('oficina') or 0
    if c == 'bate':
        n = _num(a[1] if len(a) > 1 else 0)
        if _mao(p) < TL.PREGO['mao']: _nao('prego se bate com mão de Aprendiz de forja em diante.')
        if x['falso']: _nao('mão falsa: prego dele não vale mais. `prego paga` limpa, em dobro.')
        if not of: _nao('não há bigorna aqui.')
        if fora_ + n > teto: _nao(f'na rua, no máximo {teto}: a mão dele não promete mais do que isso. Tem {fora_}.')
        k = math.ceil(n / TL.PREGO['por_metal'])
        if (p.get('carga') or {}).get('metal:0', 0) < k: _nao(f'pede {k} de metal Comum.')
        _ap(E, 'forjar', [['pessoa', pid, 'carga.metal:0', 'soma', -k], _poe(pid, 'pregos', dict(x, tenho={**x['tenho'], pid: x['tenho'].get(pid, 0) + n}))] + R.aprende(E, pid, GRU, 'prego'), pid, f"{p['nome']} bate {_s(n, 'prego')} com o seu sinete"); return f'{_s(n, "prego")} com o sinete dele. Cada um é um bloco de forja prometido, e vale {v} de prata em Grundar. {_contra("prego")}'
    if c == 'paga':
        ch = x['chama'] or (dict(de=next(iter(x['rua']), None), n=_na_rua(x)) if x['falso'] else None)
        if not ch or not ch['de']: _nao('ninguém cobra prego dele agora.')
        if not of: _nao('é trabalho de forja: pede um lugar com oficina.')
        vezes = 2 if x['falso'] else 1; quer = ch['n'] * vezes - x.get('fez', 0); f, pq = ato.passa(E, pid, quer, 'trabalhar', esforco='pesado', texto=f"{p['nome']} paga prego com trabalho", mais=lambda i: [['pessoa', pid, 'treino.forja', 'soma', 1]]); x = _pregos(E, pid); fez = x.get('fez', 0) + f
        ok = fez >= ch['n'] * vezes; rua = dict(x['rua'])
        if ok:
            if x['falso']: rua = {}
            elif ch['de'] in rua: rua[ch['de']] = [rua[ch['de']][0] - ch['n'], rua[ch['de']][1]]
        nv = dict(x, rua={k: q for k, q in rua.items() if q[0] > 0}, fez=0 if ok else fez)
        if ok: nv.update(chama=None, falso=False)
        _ap(E, 'trabalhar', [_poe(pid, 'pregos', nv)], pid, f"{p['nome']} trabalha {_s(f, 'bloco')} por prego: " + ('pago' if ok else f'faltam {ch["n"] * vezes - fez}')); return f'{_s(f, "bloco")} de forja, sem salário. ' + ('Pago: os pregos voltam e entram no fogo.' if ok else f'Faltam {ch["n"] * vezes - fez}.') + (f' Parou: {pq}.' if pq else '')
    if c == 'resgata':
        q = a[1] if len(a) > 1 else (x['chama'] or {}).get('de') or next(iter(x['rua']), None)
        if q not in x['rua']: _nao('com quem? ' + ', '.join(x['rua']) + '.')
        n = x['rua'][q][0]; s = TL.PREGO['resgate'] * v * n; morto = q in E['gente'] and E['gente'][q]['estado'] != 'vivo'; para = E['gente'][q]['lugar'] if morto else q
        _ap(E, 'servico', _gasta(E, pid, s, para) + [_poe(pid, 'pregos', dict(x, rua={k: y for k, y in x['rua'].items() if k != q}, chama=None if (x['chama'] or {}).get('de') == q else x['chama']))], pid, f"{p['nome']} resgata {_s(n, 'prego')} por {s} de prata"); return f'{_s(n, "prego")} de volta, por {s} de prata: o dobro.'
    q = a[1] if len(a) > 1 else ''
    if c in ('junto', 'devolve'):
        if not x['tenho'].get(q) or q == pid: _nao('de quem? (`prego` mostra os que ele tem.)')
        if E['gente'].get(q, {}).get('estado') != 'vivo': _nao('quem bateu esse prego já morreu: é ferro velho.')
        if c == 'devolve' and E['gente'][q]['lugar'] != lid: _nao(f'devolve-se na mão {_de(E, q)}.')
        nv = dict(x, tenho={k: y for k, y in {**x['tenho'], q: x['tenho'][q] - 1}.items() if y})
        if c == 'junto': nv['junto'] = q
        else: nv['fala'] = {**(x.get('fala') or {}), q: 1}
        _ap(E, 'servico', [_poe(pid, 'pregos', nv)], pid, f"{p['nome']} " + (f'chama {_nm(E, q)} a bater junto na próxima obra' if c == 'junto' else f'devolve um prego {_a(E, q)}')); return f'{_nm(E, q)} vem bater junto na próxima obra: vale de ajudante até a {__import__("tabelas").CATS[min(6, _mao(E["gente"][q]) // 2)]}.' if c == 'junto' else f'{_nm(E, q)} olha o próprio sinete, e fecha a mão. Vale +5 numa fala com ele, uma vez.'
    _nao('`prego bate N|paga|resgata [QUEM]|junto QUEM|devolve QUEM`.')


def _pregos_virada(E, pid):
    """a semana do prego: 1 em 4, por dono, de apresentar até 5; uma cobrança por vez; o monte velho vai para Quitânia, que cobra tudo junto; o prazo que passa é mão falsa. Nas Marés ninguém cobra"""
    import estado
    x = _pregos(E, pid); d = _dia(E); L = []; P = TL.PREGO
    if not (x['rua'] or x['chama']) or x['falso']: return L
    if x['chama'] and x['chama']['ate'] < d and R.de(E, pid) != MAR:
        _ap(E, 'reino', R.nova(E, E['gente'][pid]['lugar'], f'{_nm(E, pid)} não honrou o prego que bateu', 2, ('crime',)) + [_poe(pid, 'pregos', dict(x, falso=True, chama=None))], pid, f'{_nm(E, pid)} não honra o próprio prego: mão falsa'); return [f'O prazo do prego passou: MÃO FALSA. Em Grundar, prego {_de(E, pid)} não vale mais; limpa-se pagando o dobro dos blocos (`prego paga`).']
    if d % 7 or x['chama'] or R.de(E, pid) == MAR: return L
    for q, (n, d0) in sorted(x['rua'].items()):
        if q != QUI and d - d0 >= P['velho'] and estado.sorte(E, f'reinos|junta|{pid}|{q}').random() < P['junta']:
            rua = {k: y for k, y in x['rua'].items() if k != q}; rua[QUI] = [(rua.get(QUI) or [0])[0] + n, d]; x = dict(x, rua=rua, chama=dict(de=QUI, n=rua[QUI][0], ate=d + P['prazo'])); L.append(f"Os pregos que estavam com {_nm(E, q)} foram parar em Quitânia, e Quitânia cobra todos juntos: {_s(rua[QUI][0], 'bloco')} de forja até o Dia {d + P['prazo']}."); break
        if estado.sorte(E, f'reinos|cobra|{pid}|{q}').random() < P['cobra']: k = min(n, P['ate']); x = dict(x, chama=dict(de=q, n=k, ate=d + P['prazo'])); L.append(f"Um portador põe {_s(k, 'prego')} na bancada, com o sinete {_de(E, pid)}, da parte {_de(E, q)}: {_s(k, 'bloco')} de forja até o Dia {d + P['prazo']}."); break
    if L: _ap(E, 'reino', [_poe(pid, 'pregos', x)], pid, L[0])
    return L


def toque_chance(E, pid, it):
    import caderno; n = TL.TOQUE; m = it.get('materia_de'); c = n['base'] + n['mao'] * _mao(E['gente'][pid]) - n['cat'] * it['cat'] + (n['caderno'] if m and caderno.sabe(E['gente'][pid], f'mat/{m}') else 0); return max(n['piso'], min(n['teto'], c))
def _bate_toque(E, pid, iid, custo=()):
    """o Toque rola uma vez na vida da peça: (passou, a linha)"""
    import estado
    it = E['itens']['itens'][iid]; ch = toque_chance(E, pid, it); x = estado.sorte(E, f'reinos|toque|{iid}').randint(1, 100); lid = E['gente'][pid]['lugar']; ok = x <= ch; por_pouco = not ok and x - ch <= TL.TOQUE['trinca']; d = _dia(E); p = E['gente'][pid]
    ef = list(custo) + [['mundo', 'oculto', f'peca/{iid}', 'poe', dict(_oculta(E, iid), toque=dict(dia=d, onde=lid, ok=ok))], ['item', iid, 'historia', 'junta', f'Dia {d}: o Toque, ' + ('passou' if ok else 'trincou' if por_pouco else 'rachou')]]
    if por_pouco: ef += [['item', iid, 'dur', 'soma', -math.ceil(it['dur'][0] / 2)], ['pessoa', pid, 'treino.forja', 'soma', TL.TOQUE['treino']]]
    elif not ok: ef.append(['item', iid, 'dur', 'soma', -it['dur'][0]])
    if ok: ef.append(_poe(pid, 'toques', (_m(E, pid).get('toques') or []) + [[iid, it['cat'], d]]))
    ef += R.nova(E, lid, f"{it['nome']}, de {p['nome']}, " + ('passou no Toque: três mestres bateram, e aguentou' if ok else 'não aguentou o Toque'), 2 if ok or it['cat'] >= 2 else 1, ('oficio',), ja=ef)
    _ap(E, 'forjar', ef, pid, f"o Toque de {it['nome']} ({x} em {ch}): " + ('passou' if ok else 'trincou' if por_pouco else 'rachou')); return ok, f'{ch} em 100, saiu {x}: ' + ('três mestres bateram, e ela aguentou.' if ok else 'uma trinca. Perde metade da durabilidade, e um dos três lhe mostra por quê.' if por_pouco else 'racha de fora a fora, na praça. Conserta-se como sempre.')


def toque(E, pid, a):
    """`toque ITEM [ver]`: na Bigorna Velha ou em Porta da Neve, por 1 prego; de graça em qualquer cidade no dia 183"""
    if not a: return 'O Toque: três mestres batem na peça, uma vez na vida dela. `toque ITEM ver` diz a chance. ' + _contra('toque')
    lid, r = _aqui(E, pid, 'levar peça ao Toque'); it = _peca(E, a[0], pid); festa = _ano(E) == TL.TOQUE['dia'] and E['lugares'][lid].get('tipo') in ('cidade', 'capital')
    if it.get('tipo') not in ('arma', 'armadura', 'escudo', 'ferramenta') or it['cat'] < 1: _nao('o Toque é de peça Incomum ou melhor.')
    if it.get('feito_por') != pid: _nao('quem a leva é quem a fez.')
    if it['dur'][0] < it['dur'][1]: _nao('só peça inteira: gasta, racha.')
    if 'toque' in _oculta(E, a[0]): _nao('essa já bateu uma vez, e é uma vez na vida.')
    ch = toque_chance(E, pid, it); t = f"O Toque de {it['nome']}: {ch} em 100. Passou: " + (f'vale {TL.TOQUE["vezes"]:g} vez em Grundar e Belogar, e corre a notícia'.replace('.', ',') if it['cat'] >= 2 else 'corre a notícia') + '. Falhou por até 20: trinca, e perde metade da durabilidade. Por mais: racha. ' + _contra('toque')
    if 'ver' in a: return t
    if not festa and lid not in TL.TOQUE['onde']: _nao('o Toque se faz na Bigorna Velha ou em Porta da Neve; no dia 183 do ano, em qualquer cidade.')
    if veto(E, pid, GRU, 'toque') or raspado(E, pid): _nao('a Bancada não toca peça dele: a pena ainda corre.')
    cu = []
    if not festa: cu, _ = R.paga(E, pid, lid, 'prego', 1)
    ok, l = _bate_toque(E, pid, a[0], list(cu) + R.aprende(E, pid, GRU, 'toque')); return l + (f'\n{_pedra_diz(E, pid)}' if ok else '')
def _pedra_diz(E, pid):
    t = _m(E, pid).get('toques') or []; n, rs = len(t), sum(1 for x in t if x[1] >= 2); return f'Para o nome na pedra: {min(n, 3)} de 3 Toques passados' + ('' if rs else ', e um tem de ser em peça Rara ou melhor') + ('. `pedra`: falta um mestre que fale por ele.' if n >= 3 and rs else '.')


def pedra(E, pid, a):
    """o nome na pedra (o cidadão de Grundar): três Toques, um em Rara ou melhor, e um mestre que fale por ele. Depois, uma peça Rara ou melhor por ano para a parede"""
    lid, r = _aqui(E, pid, 'tratar do nome na pedra'); m = _m(E, pid); cd = m.get('nome_pedra'); t = m.get('toques') or []; d = _dia(E)
    if cd:
        if not a: return f"O nome dele está na pedra desde o Dia {cd['desde']}. A parede espera uma peça Rara ou melhor até o Dia {cd['parede']}. `pedra ITEM` (a peça sai do mundo; a história fica)."
        it = _peca(E, a[0], pid, sai=True)
        if r != GRU or it.get('feito_por') != pid or it['cat'] < TL.PEDRA['cat'] or it.get('uso'): _nao('é uma peça Rara ou melhor, da mão dele, fora de uso, entregue em Grundar.')
        _ap(E, 'servico', [['item', a[0], 'some'], _poe(pid, 'nome_pedra', dict(cd, parede=cd['parede'] + TL.PEDRA['cada'], faltas=0)), ['mundo', 'oculto', 'reinos/parede', 'poe', (_oc(E, 'reinos/parede') or []) + [[pid, it['nome'], d]]]], pid, f"{_nm(E, pid)} dá {it['nome']} à parede"); return f"{it['nome']} entra na parede, e não sai mais. Por baixo, cortam o nome dele e o que ela fez."
    if raspado(E, pid): _nao('o nome dele está raspado: antes, a audiência.')
    if r != GRU: _nao('a pedra é em Grundar.')
    if len(t) < TL.PEDRA['toques'] or not any(x[1] >= 2 for x in t): return _pedra_diz(E, pid)
    q = next((k for k in _gente(E, lid, (pid,)) if _mao(E['gente'][k]) >= 5 or E['gente'][k].get('papel') == 'ferreiro' and _mao(E['gente'][k]) >= 4), None)
    if not q: _nao('não há aqui um mestre que fale por ele.')
    ok, x = _pede(E, pid, q, 'grande', 'que fale por ele diante da Bancada', a)
    if ok: _ap(E, 'reino', [_poe(pid, 'nome_pedra', dict(desde=d, parede=d + TL.PEDRA['cada'], faltas=0)), _sub(pid, _m(E, pid), 'cidadania', GRU, dict(desde=d, como='o nome na pedra', deve=None, faltas=0))] + R.nova(E, lid, f'cortaram na pedra de Grundar o nome {_de(E, pid)}', 3, ('oficio',)), pid, f'o nome {_de(E, pid)} entra na pedra')
    return x + ('\nCortam o nome dele na pedra: bigorna sem vez, portinhola, o dobro de pregos. Uma peça Rara ou melhor por ano, para a parede.' if ok else '')


def porta_fechada(E): return TL.PORTA['fecha'] <= _ano(E) <= TL.PORTA['abre']
def porta_barra(E, pid, de_, destino):
    """a Porta da Neve, dos dias 274 a 364 do ano, nos dois sentidos: só pela portinhola (dias múltiplos de 14), com o nome na pedra, um prego de mestre, ou Hargia convencida"""
    P = TL.PORTA; c = P['cidade']; fora_ = lambda l: R.reino_de(E, l) != GRU or l == R.ponte(GRU)
    if not (de_ == c and fora_(destino) or destino == c and fora_(de_)) or not porta_fechada(E): return None
    m = _m(E, pid); falta = 365 - _ano(E)
    if _dia(E) % P['cada'] == 0:
        if na_pedra(E, pid) or m.get('portinhola') == _dia(E): return None
        return 'a Porta está fechada até a primavera; hoje abre a portinhola, para quem tem o nome na pedra, quem dá um prego de mestre, ou quem convence a porteira: `reinos.py portinhola`'
    return f"a Porta da Neve fechou no dia 274, e abre em {_s(falta, 'dia')}. A portinhola abre a cada 14 dias: no Dia {(_dia(E) // P['cada'] + 1) * P['cada']}"


def portinhola(E, pid, a):
    lid, r = _aqui(E, pid, 'pedir a portinhola'); P = TL.PORTA; m = _m(E, pid); x = _pregos(E, pid)
    if not porta_fechada(E): return 'A Porta está aberta: não é preciso pedir.'
    if lid not in (P['cidade'], R.ponte(GRU)) or _dia(E) % P['cada']: _nao(f"a portinhola abre na Porta, nos dias múltiplos de 14: Dia {(_dia(E) // P['cada'] + 1) * P['cada']}.")
    if m.get('portinhola') == _dia(E): return 'Já está aberta para ele. Hoje.'
    mestre = next((q for q in x['tenho'] if q != pid and _mao(E['gente'].get(q) or {}) >= 6), None) or (pid if x['tenho'].get(pid) and _mao(E['gente'][pid]) >= 6 else None)
    if mestre: _ap(E, 'servico', [_poe(pid, 'pregos', dict(x, tenho={k: v for k, v in {**x['tenho'], mestre: x['tenho'][mestre] - 1}.items() if v})), _poe(pid, 'portinhola', _dia(E))], pid, f'{_nm(E, pid)} dá um prego de mestre, e a portinhola abre'); return 'Um prego de mestre na mão da porteira. A portinhola abre. Hoje.'
    q = P['guarda'] if E['gente'].get(P['guarda'], {}).get('estado') == 'vivo' and E['gente'][P['guarda']]['lugar'] == lid else next((k for k in _gente(E, lid, (pid,)) if E['gente'][k].get('papel') in ('capitão', 'guarda')), None) or _nao('não há quem abra.')
    import tabelas_segredo as TS; c, n = TS.REINOS['JEITOS']; j = _oc(E, c) or 0; jeito = (len(j) if isinstance(j, (list, dict)) else j) >= n
    ok, t = _pede(E, pid, q, 'medio' if jeito else 'grande', 'que abra a portinhola', a)
    if ok: _ap(E, 'servico', [_poe(pid, 'portinhola', _dia(E))], pid, f'{_nm(E, q)} abre a portinhola {_a(E, pid)}')
    return t + ('\nA portinhola abre. Hoje.' if ok else '')


# ---------- AS MARÉS: a furada, o barco, a Feira, o sino ----------
def prensar(E, pid, a):
    lid, r = _aqui(E, pid, 'prensar sal'); n = _num(a[0] if a else 0); m = _m(E, pid); F = TL.FURADA; p = E['gente'][pid]
    if lid != 'sal_branco': _nao('prensa-se em Sal Branco.')
    if _semana_usou(E, pid, 'prensa') + n > F['semana']: _nao(f"até {F['semana']} por semana.")
    if (p.get('carga') or {}).get('sal', 0) < F['prensa'] * n: _nao(f"pede {F['prensa'] * n} de sal.")
    _ap(E, 'servico', [['pessoa', pid, 'carga.sal', 'soma', -F['prensa'] * n], ['estoque', lid, 'sal', 'soma', n], _poe(pid, 'furadas', (m.get('furadas') or 0) + n), _semana_ef(E, pid, 'prensa', n)], pid, f"{p['nome']} prensa {_s(n, 'furada')}"); return f'{_s(n, "furada")}. O quarto sal de cada uma fica no porto.'
def quebrar(E, pid, a):
    lid, r = _aqui(E, pid, 'quebrar furada'); n = _num(a[0] if a else 0); f = _m(E, pid).get('furadas') or 0
    if f < n: _nao(f'ele tem {f}.')
    _ap(E, 'servico', [_poe(pid, 'furadas', f - n or None), ['pessoa', pid, 'carga.sal', 'soma', TL.FURADA['sal'] * n]], pid, f'{_nm(E, pid)} quebra {_s(n, "furada")}: volta a ser sal'); return f'{TL.FURADA["sal"] * n} de sal.'


def rotas(lid): return [(b if a == lid else a, n) for a, b, n in TL.ROTAS if lid in (a, b)]
def barco(E, pid, a):
    """`barco DESTINO [puxa]`: sai nos blocos 1 e 4; vento forte e a maré do prato vazio o seguram. Uma furada a cada 2 blocos, ou o braço no remo"""
    import ato, ceu, estado, viagem
    lid, r = _aqui(E, pid, 'embarcar'); L = rotas(lid); p = E['gente'][pid]; nm = lambda c: TR.CID[c]['nome']
    if not L: _nao('daqui não sai barco.')
    custo = lambda n: math.ceil(n / TL.BARCO['por'])
    alvo = ' '.join(x for x in a if x != 'puxa').lower(); d = next((x for x in L if alvo and alvo in (x[0], nm(x[0]).lower())), None)
    if not d: return 'Barcos daqui: ' + ' · '.join(f'{nm(c)}, {_s(n, "bloco")}: {_s(custo(n), "furada")}, ou o braço no remo (`barco {c} puxa`)' for c, n in L) + '. Saem na alvorada e ao entardecer.'
    if veto(E, pid, MAR, 'barco'): _nao('nenhum barco o leva: negou corda a quem veio do mar.')
    if da_vez(E) == 'luto' and r == MAR: _nao('é a maré do prato vazio: ninguém embarca.')
    if E['relogio']['bloco'] not in TL.BARCO['blocos']: _nao('o barco sai na alvorada e ao entardecer.')
    if ceu.nome(E, lid) == 'vento': _nao('vento forte: hoje não sai.')
    if R.reino_de(E, d[0] if d[0] in E['lugares'] else lid) != MAR and (x := _preso_na_vez(E, pid, da_vez(E))): _nao(x + '.')
    if d[0] == 'barra_branca' and any(x['crime'] == 'corda' for x in da_lei(E, pid, ORV)) and 'corda' not in ((_m(E, pid).get('avisado') or {}).get(ORV) or []): _ap(E, 'reino', [_sub(pid, _m(E, pid), 'avisado', ORV, ((_m(E, pid).get('avisado') or {}).get(ORV) or []) + ['corda'])], pid, 'o barqueiro avisa'); return 'O barqueiro olha a carga: "lá, isso é corda". Deixe antes de ir, ou repita o embarque.'
    if (x := G.primeiro('viagem.recusa', E, pid, R.ponte(MAR), d[0])): sys.exit(x)      # por mar não se escapa do que por terra segura: o detido, o expulso, o cartaz, o dízimo do portão
    puxa = 'puxa' in a; ef, diz = ([], 'o braço no remo') if puxa else R.paga(E, pid, lid, 'furada', custo(d[1]))
    if ef: _ap(E, 'servico', ef, pid, f"{p['nome']} paga o barco para {nm(d[0])}")
    if d[0] not in E['lugares'] or not E['lugares'][d[0]].get('pop'): R.acorda(E, d[0])
    if d[0] not in E['lugares']: return f'O barco volta da barra: hoje não se encosta em {nm(d[0])}. (Pagou {diz}.)'
    return navega(E, pid, d[0], 0, d[1], puxa, diz)      # (variedade)


def navega(E, pid, onde, i, n, puxa, diz):      # (variedade)
    """os blocos de mar que faltam (de i até n) e a chegada. O ponto mar.bloco pode segurar o barco no meio: quem o segurou chama isto de novo, com o i em que parou"""
    import ato, viagem
    p = E['gente'][pid]; nm = lambda c: TR.CID[c]['nome']
    while i < n:
        ato.passa(E, pid, 1, 'viagem', esforco='pesado' if puxa and i % 6 == 0 else 'nada', texto=f"{p['nome']} vai por mar a {nm(onde)}", para=False); i += 1
        if E['gente'][pid]['estado'] != 'vivo': return f"{p['nome']} não chegou."
        if i < n and (x := G.primeiro('mar.bloco', E, pid, onde, i, n, puxa, diz)): return x
    _ap(E, 'viagem', [['pessoa', pid, 'lugar', 'poe', onde], _poe(pid, 'conheceu', sorted(viagem.conhecidos(E, pid) | {onde}))], pid, f"{p['nome']} desce em {nm(onde)}", onde); return '\n'.join([f'{p["nome"]} desce em {nm(onde)} ({diz}).'] + G.junta('viagem.chega', E, pid))


def mare_grande(E):
    """o dia da lua cheia e o seguinte: lei nova e canal aberto (a mesa também pergunta aqui)"""
    return _dia(E) % 28 in (0, 1)
def feira_aberta(E, lid): return lid in TL.FEIRA['onde'] and __import__('fila').lua(E) == 'cheia' and E['relogio']['bloco'] in TL.FEIRA['blocos']
def _mat_nome(E, cat, rs):
    """uma matéria de nome da categoria (área 1); sem a área 1, a matéria sem nome da mesma categoria (até a Rara)"""
    try: import tabelas_materiais as TM; L = sorted(k for k, x in TM.MATERIAL.items() if x['cat'] == cat and x['base'] in ('metal', 'couro', 'madeira', 'osso'))
    except (ImportError, KeyError, AttributeError): L = []
    if L: k = rs.choice(L); return f'{k}:{cat}'
    return f'metal:{min(cat, 2)}'
def _sem_dono(E, cat, minha=None):
    """peças que já existem, sem dono vivo e fora das masmorras: o caixote nunca faz nascer nenhuma"""
    pov = {k for k, l in E['lugares'].items() if l.get('tipo') in ('capital', 'cidade', 'vila', 'aldeia', 'posto')}; pen = {i for n in (_oc(E, 'reinos/retido') or {}, _oc(E, 'reinos/rol_penhor') or {}) for i in n}
    return [i for i, it in sorted(E['itens']['itens'].items()) if it.get('dono') is None and it['cat'] == cat and it.get('tipo') in ('arma', 'armadura', 'escudo') and it.get('onde') in pov and i not in pen and (minha is None or it.get('feito_por') == minha)]
def volume(E, pid, k):
    """o que há no volume desta noite: sai do dia e da pessoa, e não muda ao olhar. dict(t='bem'|'peca'|'areia', ...)"""
    import estado
    rs = estado.sorte_fixa(E, f'reinos|feira|{_dia(E)}|{pid}|{k}'); x = rs.randrange(100); s = 0; F = TL.FEIRA
    for t, q in F['saco' if k == 'saquinho' else 'caixa']:
        s += q
        if x < s: break
    if t in ('incomum', 'rara', 'epica'): return dict(t='bem', bem=_mat_nome(E, {'incomum': 1, 'rara': 2, 'epica': 3}[t], rs), n=F['n']['rara_caixa' if t == 'rara' and k == 'caixote' else t])
    if t == 'peca':
        L = _sem_dono(E, 2, pid) if rs.random() < F['minha'] else []; L = L or _sem_dono(E, 2); return dict(t='peca', iid=rs.choice(L)) if L else dict(t='bem', bem=_mat_nome(E, 2, rs), n=F['n']['rara_caixa'])
    if t == 'encrenca':
        L = [i for c in (0, 1, 2) for i in _sem_dono(E, c) if E['itens']['itens'][i].get('maldita') or (E['gente'].get(E['itens']['itens'][i].get('feito_por')) or {}).get('estado') == 'vivo' and E['itens']['itens'][i].get('feito_por') != pid]
        if L: i = rs.choice(L); return dict(t='peca', iid=i, dono=None if E['itens']['itens'][i].get('maldita') else E['itens']['itens'][i]['feito_por'], encrenca=True)
    return dict(t='areia')
def _sinal(E, v, s):
    import tabelas_essencias as TE
    if v['t'] == 'areia': return 'pesa igual dos dois lados'
    e = _ess_bem(v['bem']) if v['t'] == 'bem' else next((e for e, n, _ in _ess(E['itens']['itens'][v['iid']]) if n), None)
    return TE.E[e]['sinal'] if e else {'pesar': 'pesa mais de um lado', 'cheirar': 'cheira a graxa e a mão de gente' if v['t'] == 'peca' else 'cheira a terra', 'bater': 'soa inteiro' if v['t'] == 'peca' else 'soa surdo, em pedaços'}[s]


def feira(E, pid, a):
    """a Feira sem Lanterna: `feira saquinho|caixote pesar|cheirar|bater` (um sentido só) · `feira leva saquinho|caixote` · `feira vende ITEM`"""
    import mercado
    m = _m(E, pid); F = TL.FEIRA; lid, r = _aqui(E, pid, 'ir à Feira'); f = m.get('furadas') or 0; p = E['gente'][pid]
    if not feira_aberta(E, lid): return f'A Feira sem Lanterna se faz na noite da maré grande (Dia {(_dia(E) // 28 + (1 if _dia(E) % 28 else 0)) * 28}, blocos 4 e 5), em Lanterna e num barco dela em Foz da Penha.' if R.sabe(E, pid, MAR, 'feira') else 'Uma feira? Dizem: "quando não houver luz". Mais, ninguém diz.'
    w = m.get('feira') or {}; w = w if w.get('dia') == _dia(E) else dict(dia=_dia(E)); ef0 = R.aprende(E, pid, MAR, 'feira')
    if not a: ef0 and _ap(E, 'reino', ef0, pid, f"{p['nome']} acha a Feira sem Lanterna"); return f"Nada aceso. Um saquinho ({F['saquinho']} furadas) e um caixote ({F['caixote']}) por pessoa, fechados. Um sentido só por volume: `feira saquinho pesar|cheirar|bater`. `feira leva saquinho`. `feira vende ITEM`: 60% do valor, em furadas, sem pergunta; e a peça perde a história. {_contra('feira')}"
    k = a[0]
    if k in ('saquinho', 'caixote') and len(a) > 1 and a[1] in TL.SENTIDO:
        if w.get(k): _nao('um sentido só, e esse já foi: ' + (w[k] if isinstance(w[k], str) else 'levado') + '.')
        s = _sinal(E, volume(E, pid, k), a[1]); _ap(E, 'reino', [_poe(pid, 'feira', {**w, k: s})] + ef0, pid, f"{p['nome']} prova o {k} {TL.SENTIDO_DIZ[a[1]]}"); return f'O {k}, {TL.SENTIDO_DIZ[a[1]]}: {s}.'
    if k == 'leva' and len(a) > 1 and a[1] in ('saquinho', 'caixote'):
        if w.get('levou_' + a[1]): _nao('um por pessoa, por noite.')
        v = volume(E, pid, a[1]); ef, diz = R.paga(E, pid, lid, 'furada', F[a[1]]); ef = list(ef) + [_poe(pid, 'feira', {**w, 'levou_' + a[1]: True})] + ef0; import estado
        if v['t'] == 'bem': ef.append(['pessoa', pid, 'carga.' + v['bem'], 'soma', v['n']]); t = f"{v['n']} de {estado.nome_bem(v['bem'], p)}"
        elif v['t'] == 'peca':
            it = E['itens']['itens'][v['iid']]; ef += [['item', v['iid'], 'dono', 'poe', pid], ['item', v['iid'], 'historia', 'junta', f'Dia {_dia(E)}: saiu de um volume fechado da Feira sem Lanterna']]; t = it['nome'] + (', da mão dele: uma que o mundo tinha perdido' if it.get('feito_por') == pid else '')
            if v.get('dono'): import estado; ef.append(['mundo', 'oculto', f"reinos/reconhece.{v['iid']}", 'poe', dict(de=v['dono'], dia=_dia(E) + estado.sorte(E, 'reinos|reconhece').randint(7, F['reconhece']))])
        else: t = 'areia'
        _ap(E, 'compra', ef, pid, f"{p['nome']} leva um {a[1]} da Feira: {t}"); return f'Abre longe dali, onde há luz: {t}. (Pagou {diz}.)'
    if k == 'vende' and len(a) > 1:
        it = _peca(E, a[1], pid, sai=True)
        if it.get('uso') or it.get('tipo') in ('chave', 'escrito'): _nao('essa peça não se vende (em uso, ou não é obra).')
        n = math.floor(mercado.valor(it) * F['parte'] / TL.MOEDA['furada']['vale'])
        if n < 1: _nao('ninguém dá uma furada por isso.')
        if 'vende' not in a[2:]: return f"{it['nome']}: {_s(n, 'furada')}, sem pergunta. Ela perde a história, e pode voltar na mão de qualquer um. Para vender: `feira vende {a[1]} vende`."
        if (E['lugares'][lid]['estoque'].get('sal') or 0) < 3 * n: _nao(f'o barco da Feira não tem {n} furadas hoje.')
        ef = [['item', a[1], 'dono', 'poe', None], ['item', a[1], 'onde', 'poe', lid], ['estoque', lid, 'sal', 'soma', -3 * n], _poe(pid, 'furadas', f + n), ['mundo', 'oculto', f'peca/{a[1]}', 'poe', dict(_oculta(E, a[1]), sem_historia=_dia(E))]]
        _ap(E, 'venda', ef + ef0, pid, f"{p['nome']} vende {it['nome']} no escuro, por {_s(n, 'furada')}"); return f'{_s(n, "furada")}, contadas no tato. Dali em diante, ninguém sabe de quem ela foi.'
    _nao('`feira saquinho|caixote pesar|cheirar|bater`, `feira leva saquinho|caixote`, `feira vende ITEM`.')


def _porto_do_sino(E):
    """o porto que pede o sino neste ano: sai da semente"""
    import estado; ps = [k for k, c in TR.CID.items() if c['reino'] == MAR and c['visita'] and k in E['lugares']]; return estado.sorte_fixa(E, f'reinos|sino|{(_dia(E) - 1) // 364}').choice(sorted(ps)) if ps else None
def sino(E, pid, a):
    import ato, estado
    lid, r = _aqui(E, pid, 'refazer o sino'); S = TL.SINO; p = E['gente'][pid]; ano = (_dia(E) - 1) // 364
    if r != MAR or _porto_do_sino(E) != lid or _oc(E, 'reinos/sino') == ano: return 'O sino daqui está inteiro.' if r == MAR else 'Sino que manda, só nos portos.'
    som = next((b for b, n in sorted((p.get('carga') or {}).items()) if n >= 1 and _ess_bem(b) == 'som'), None); b, n = S['metal']; m = _m(E, pid); fez = (m.get('sino') or {}).get('fez', 0) if (m.get('sino') or {}).get('ano') == ano else None
    if not a: return f"O sino do porto rachou, e pedem que alguém o refaça: {n} de metal Incomum, {S['blocos']} blocos de bancada (oficina 2), por {S['furadas']} furadas. Com 1 de matéria de som, o porto fica lhe devendo uma pena perdoada. `sino refaz`" + (f' Já fez {fez} blocos.' if fez else '')
    if a[0] != 'refaz': _nao('`sino refaz`.')
    if (E['lugares'][lid].get('oficina') or 0) < S['oficina']: _nao('a oficina daqui não basta.')
    if fez is None:
        if (p.get('carga') or {}).get(b, 0) < n: _nao(f'pede {n} de metal Incomum.')
        _ap(E, 'forjar', [['pessoa', pid, 'carga.' + b, 'soma', -n], _poe(pid, 'sino', dict(ano=ano, fez=0, som=bool(som)))] + ([['pessoa', pid, 'carga.' + som, 'soma', -1]] if som else []), pid, f"{p['nome']} começa o sino"); fez = 0
    f, pq = ato.passa(E, pid, S['blocos'] - fez, 'forjar', esforco='pesado', texto=f"{p['nome']} refaz o sino", mais=lambda i: [['pessoa', pid, 'treino.forja', 'soma', 1]]); w = dict(_m(E, pid)['sino'], fez=fez + f)
    if w['fez'] < S['blocos']: _ap(E, 'forjar', [_poe(pid, 'sino', w)], pid, f"o sino: {w['fez']} de {S['blocos']} blocos"); return f"O sino: {w['fez']} de {S['blocos']} blocos. Parou: {pq}."
    if (E['lugares'][lid]['estoque'].get('sal') or 0) < 3 * S['furadas']: k = (E['lugares'][lid]['estoque'].get('sal') or 0) // 3
    else: k = S['furadas']
    k = int(k); _ap(E, 'forjar', [_poe(pid, 'sino', None), ['mundo', 'oculto', 'reinos/sino', 'poe', ano], _poe(pid, 'furadas', (_m(E, pid).get('furadas') or 0) + k), ['estoque', lid, 'sal', 'soma', -3 * k]] + ([_poe(pid, 'perdao_mares', True)] if w['som'] else []) + R.nova(E, lid, f"o sino de {E['lugares'][lid]['nome']} toca de novo, da mão de {p['nome']}", 2, ('oficio',)), pid, f"{p['nome']} refaz o sino de {E['lugares'][lid]['nome']}")
    return f'O sino toca. {k} furadas' + (', e o porto lhe deve uma pena perdoada (menos calar um sino).' if w['som'] else '.')


# ---------- Belogar: o rol das peças grandes ----------
def _capital(E): return next((k for k, l in E['lugares'].items() if l.get('tipo') == 'capital' and l.get('reino') in (None, BEL)), None)
def _rol_chega(E, pid, lid):
    n = [i for i in (_m(E, pid).get('rol') or {}) if E['itens']['itens'].get(i, {}).get('dono') == pid]; return [f"O selo da capital quer ver {', '.join(E['itens']['itens'][i]['nome'] for i in n)} (`reinos.py rol ITEM`): até o Dia {min(_m(E, pid)['rol'][i] for i in n) + 28}."] if n and lid == _capital(E) else []
def _rol_toma(E, pid, iid):
    import mercado; it = E['itens']['itens'][iid]; n = math.ceil(mercado.valor(it) * .05); cap = _capital(E) or E['gente'][pid]['lugar']; m = _m(E, pid); r = {k: v for k, v in (m.get('rol') or {}).items() if k != iid}
    _ap(E, 'reino', [['item', iid, 'dono', 'poe', None], ['item', iid, 'onde', 'poe', cap], _poe(pid, 'rol', r or None), ['mundo', 'oculto', 'reinos/rol_penhor', 'poe', {**(_oc(E, 'reinos/rol_penhor') or {}), iid: [pid, n]}]], pid, f"{it['nome']} é tomada em penhor pelo selo da capital, até pagar {n} de prata"); return [f"{it['nome']} é tomada em penhor, na capital: {n} de prata a soltam (`rol {iid}`)."]
def rol(E, pid, a):
    """o rol da capital: mostrar a peça Épica ou melhor ao selo, ou soltar a que foi tomada"""
    lid, r = _aqui(E, pid, 'ir ao rol'); m = _m(E, pid); pen = {i: v for i, v in (_oc(E, 'reinos/rol_penhor') or {}).items() if v[0] == pid}; ro = m.get('rol') or {}
    if not a or a[0] not in list(pen) + list(ro): return 'O rol da capital: ' + ' · '.join([f"{E['itens']['itens'][i]['nome']} [{i}], mostrar até o Dia {d + 28}" for i, d in ro.items() if i in E['itens']['itens']] + [f"{E['itens']['itens'][i]['nome']} [{i}], em penhor por {v[1]} de prata" for i, v in pen.items() if i in E['itens']['itens']] or ['nada dele por mostrar']) + '. Mostrada, entra no rol, e a casa que o tem sabe o que ele fez.'
    if lid != _capital(E): _nao('o rol é na capital.')
    if a[0] in pen: _ap(E, 'servico', _gasta(E, pid, pen[a[0]][1], lid) + [['item', a[0], 'dono', 'poe', pid], ['mundo', 'oculto', 'reinos/rol_penhor', 'poe', {i: v for i, v in (_oc(E, 'reinos/rol_penhor') or {}).items() if i != a[0]}]], pid, f'{_nm(E, pid)} solta a peça do penhor'); return 'Paga, e volta à mão dele, já no rol.'
    it = _peca(E, a[0], pid); _ap(E, 'servico', [_poe(pid, 'rol', {i: v for i, v in ro.items() if i != a[0]} or None), ['mundo', 'oculto', f'peca/{a[0]}', 'poe', dict(_oculta(E, a[0]), rol=_dia(E))]], pid, f"{it['nome']} entra no rol da capital"); return f"{it['nome']} entra no rol. Quem tem o rol já sabe o que ele fez."


# ---------- OS PONTOS ----------
@G.em('fala.conta', ordem=50)
def _na_fala(E, pid, ouvinte, degrau, jeito):
    """o tom (só em Orvália, até ±6 já com o que o reino diz), o nó a favor, o Toque e a mão falsa com ferreiro de Grundar, o nome raspado, a maré do prato vazio"""
    if not R.vale(E) or not ouvinte or ouvinte not in E['gente']: return []
    q = E['gente'][ouvinte]; r = R.reino_de(E, q['lugar']); L = []; m = _m(E, pid)
    if r == ORV:
        a, b = tom_de(E, pid), tom_de(E, ouvinte); t = TL.TOM_PASSO if a == b == 0 and not E['gente'][pid].get('tom') else TL.TOM_PASSO * (a - b); base = sum(v for v, _ in R._fala(E, pid, ouvinte, degrau, jeito)); t = max(-TL.TOM_MAX, min(TL.TOM_MAX, base + t)) - base
        if t: L.append((t, f'o tom ({TL.TOM[a]} diante de {TL.TOM[b]})'))
        if veto(E, pid, ORV, 'pedido') and not _NA_AUDIENCIA and degrau in ('medio', 'grande', 'absurdo', 'médio'): L.append((-20, 'a mordaça'))
    if ouvinte in (m.get('favor') or {}): L.append((6, 'o nó a favor: um degrau a menos'))
    ferreiro = _mao(q) >= 2
    if r == GRU:
        if raspado(E, pid): L.append((TL.RASPADO, 'o nome raspado'))
        elif (m.get('pregos') or {}).get('falso'): L.append((TL.MAO_FALSA, 'mão falsa'))
        elif ferreiro and m.get('toques'): L.append((TL.TOQUE_FALA, 'o Toque'))
    if ((m.get('pregos') or {}).get('fala') or {}).get(ouvinte): L.append((TL.PREGO['fala'], 'o prego devolvido'))
    if r == MAR and jeito == 'manso' and da_vez(E) == 'luto': L.append((TL.VEZ_NUM['manso'], 'a maré do prato vazio'))
    return L


@G.em('fala.depois', ordem=50)
def _depois_da_fala(E, pid, ouvinte, ok, jeito):
    """o que se gasta (o nó a favor, o prego devolvido) e a lei da ordem: o duro a quem tem mais tom, havendo gente"""
    if not R.vale(E) or ouvinte not in E['gente']: return []
    m = _m(E, pid); ef = []; L = []; lid = E['gente'][ouvinte]['lugar']
    if ouvinte in (m.get('favor') or {}): ef.append(_poe(pid, 'favor', {k: v for k, v in m['favor'].items() if k != ouvinte} or None)); L.append(f'{_nm(E, ouvinte)} desata o nó: não deve mais nada.')
    x = m.get('pregos') or {}
    if (x.get('fala') or {}).get(ouvinte): ef.append(_poe(pid, 'pregos', dict(x, fala={k: v for k, v in x['fala'].items() if k != ouvinte})))
    _ap(E, 'fala', ef, pid, f'{_nm(E, ouvinte)} deu o que devia')
    if jeito == 'duro' and R.reino_de(E, lid) == ORV and tom_de(E, ouvinte) > tom_de(E, pid):
        viu = _gente(E, lid, (pid, ouvinte)); L += crime(E, pid, 'ordem', viu=viu[:2]) if viu else []
    if R.reino_de(E, lid) == MAR and E['gente'][pid].get('jogador') and _PERGUNTA.search(_do_que(E, pid, ouvinte)): L += crime(E, pid, 'perguntar')
    return L
_PERGUNTA = re.compile(r"\b(de onde|donde|de que (terra|reino|porto|lado)|quem (era|foi|fez|trouxe|vendeu|mandou)|a origem|de quem (é|era|foi))\b", re.I)
def _do_que(E, pid, ouv):
    """o pedido que acabou de se rolar, nas palavras dele (o texto do evento da fala)"""
    e = next((e for e in reversed(E.get('_novos') or []) if e.get('tipo') == 'fala' and (e.get('quem') or [])[:2] == [pid, ouv]), None); return str((e or {}).get('texto') or '').partition(': ')[2]


FOGO = ('acender', 'lança-de-fogo', 'bola-de-fogo', 'chuva-de-brasa', 'fogo-manso', 'fio-aceso'); SALTO = ('passo-curto', 'porta-da-torre'); CALA = ('mordaça',); SURDA = ('hora-surda',)
def _ess_feitico(k):
    try: import tabelas_elementos as TX; return (getattr(TX, 'FEITICO_ESS', {}) or {}).get(k)
    except ImportError: return None


@G.em('luta.cenario', ordem=60)
def _na_luta(E, S, C):
    """anota na luta o que a lei vai olhar: o reino do chão, se é cidade, e os nós de cada pessoa em Quitânia (no bando, 3 em 4 cortaram o cordão)"""
    import estado
    if not R.vale(E): return
    eu = next((f.get('id') for f in S['L'] if f.get('id') in E['gente']), None); lid = estado.onde(E, eu) if eu else None; r = R.reino_de(E, lid) if lid else BEL
    if r != BEL: S['lei_r'] = r; S['lei_cidade'] = bool((R.cidade(lid) or {}).get('tipo') == 'cidade')
    if r == QUI:
        S['nos'] = {}
        for n, f in enumerate(S['L']):
            if f.get('bicho') or f.get('especie') or f.get('id') == estado.eu(E): continue
            if f.get('id') in E['gente']: x = nos_de(E, f['id']); S['nos'][f['nome']] = x
            else: rs = estado.sorte_fixa(E, f"reinos|bando|{_dia(E)}|{lid}|{f['nome']}|{n}"); S['nos'][f['nome']] = None if rs.random() < TL.GENTE_NOS['cortou'] else _nos_puro(E, f"{_dia(E)}|{lid}|{f['nome']}|{n}", 9)


@G.em('luta.linha', ordem=60)
def _linha(S, f):
    N = S.get('nos')
    if N is not None and f['nome'] in N: return [diz_nos(N[f['nome']]) if N[f['nome']] else 'cordão cortado']
    if S.get('lei_r') == ORV and any(k in SURDA for k in f.get('feiticos') or []): return ['aqui, a hora-surda dá corda']
    return []


@G.em('luta.lancou', ordem=60)
def _lancou(S, f, k, alvo):
    r = S.get('lei_r')
    if not r or not f.get('id'): return
    e = _ess_feitico(k); c = 'corda' if r == ORV and (k in SURDA) else 'guia' if r == ORV and k in CALA else 'fogo_no_cais' if r == MAR and (k in FOGO or e == 'fogo') else 'salto' if r == QUI and S.get('lei_cidade') and (k in SALTO or e == 'passagem') else None
    if c: S.setdefault('lei', []); [f['id'], c] in S['lei'] or S['lei'].append([f['id'], c])


@G.em('luta.depois', ordem=60)
def _luta_fechou(E, S):
    """as leis que a luta quebrou, com ela já fechada: o sangue, o rendido, a lâmina envenenada, e as que o feitiço anotou. Sem testemunha viva, não há crime"""
    import estado
    if not R.vale(E): return []
    L = []; eus = [f for f in S['L'] if f.get('id') in E['gente'] and E['gente'][f['id']].get('jogador')]
    if S.get('duelo'):
        for f in eus:
            i = _m(E, f['id']).get('espada')
            if i: v = S.get('fim') == f['lado']; m = _m(E, f['id']); _ap(E, 'reino', [_poe(f['id'], 'espada', None)] + ([_poe(f['id'], 'nos', {k: n for k, n in (m.get('nos') or {}).items() if k != i} or None)] if v else []), f['id'], 'a conta acertada em pé: ' + ('o nó se desfaz' if v else 'o nó fica')); L.append('A maré da espada: ' + ('o nó se desfaz.' if v else 'o nó fica.'))
        return L                                            # duelo aceito diante de gente não é sangue
    for f in eus:
        pid = f['id']
        if E['gente'][pid]['estado'] != 'vivo': continue
        lid = estado.onde(E, pid); r = R.reino_de(E, lid); viu = [x['id'] for x in S['L'] if x.get('id') in E['gente'] and x['id'] != pid and x['lado'] != f['lado'] and E['gente'][x['id']]['estado'] == 'vivo'] + (_gente(E, lid, (pid,))[:3] if E['lugares'].get(lid, {}).get('pop') else [])
        outros = any(x['lado'] != f['lado'] and x['estado'] != 'morto' for x in S['L']); viu_ = viu or ([None] if outros else [])
        for q, k in S.get('lei') or []:
            if q == pid and viu_ and not (k == 'guia' and tom_de(E, pid) >= 2): L += crime(E, pid, k, viu=viu)      # com tom de fala, a palavra dele basta
        if r == QUI:
            for x in S['L']:
                n = (S.get('nos') or {}).get(x['nome'])
                if x['estado'] == 'morto' and x['lado'] != f['lado'] and x.get('agressor') == f['nome'] and n: L += crime(E, pid, 'sangue', viu=viu, valor=n['valor'] + TL.GENTE_NOS['filho'] * n['filhos'])      # corpo na estrada se acha: não pede testemunha
        if r == BEL and E['lugares'].get(lid, {}).get('pop'):
            if S.get('rendido_morto') and viu: L += crime(E, pid, 'rendido', viu=viu)
            w = next((i for i, it in E['itens']['itens'].items() if it.get('dono') == pid and it.get('uso') in ('arma', 'arma2') and it.get('veneno')), None)
            if w and estado.sorte(E, f'reinos|veneno|{pid}').random() < .25: L += crime(E, pid, 'veneno', viu=viu, iid=w)
    return L


def _penhor_peca(E, pid, iid): return any((n.get('penhor') or '') == f'peca:{iid}' for n in (_m(E, pid).get('nos') or {}).values())
PORTADOR_CORDA = 'o Portador da Corda'
def _no_pedido(E, iid):
    """o pedido que fala desta peça (o dono do penhor, quem a reconheceu, a corda): até a resposta se cumprir, ela não muda de mão"""
    import caixa
    if R.disse(E, f'era_{iid}') or R.disse(E, f'penhor_{iid}'): return 'ele já disse que a devolve'
    return next((x for x, y in caixa.abertos(E) if any(isinstance(f, list) and (f[:2] == ['item', iid] and y['de'] == PORTADOR_CORDA or f[1:2] == ['oculto'] and f[2] in (f'reinos/disse.era_{iid}', f'reinos/disse.penhor_{iid}')) for L in y['efeitos'].values() for f in L)), None)
@G.em('venda.recusa', ordem=60)
def _recusa_venda(E, pid, iid, a_quem):
    """a peça empenhada não passa adiante. Na loja: em Orvália, pergunta do selo; em Grundar, da peça sem autor e da gasta. A venda pergunta antes; insistir é escolha dita"""
    import estado
    if not R.vale(E): return None
    if _penhor_peca(E, pid, iid): return 'está empenhada em Quitânia: continua com ele, e não se vende'
    if E['gente'][pid].get('jogador') and (x := _no_pedido(E, iid)): return f'está no meio de um pedido ({x}): responda antes, ou espere a resposta se cumprir'
    if a_quem not in E['lugares'] or not E['gente'][pid].get('jogador'): return None
    r = R.reino_de(E, a_quem); m = _m(E, pid); it = E['itens']['itens'][iid]
    if r == MAR and da_vez(E) == 'luto' and E['relogio']['bloco'] >= 4: return 'é a maré do prato vazio: do entardecer em diante, loja fechada'
    if r == ORV and iid not in (m.get('selo') or {}): return f'obra sem selo não se vende em Orvália: escolha a via antes (`reinos.py selo {iid}`)'
    dito = (m.get('disse') or {}).get(iid)
    if r == GRU and (not it.get('feito_por') or estado.raspada(E, it)) and dito != 'insiste' and R.cidade(a_quem) and a_quem != 'escoria': return f'peça que ninguém assina não se vende em Grundar: fica no monte de sucata. A Escória a compra. (`reinos.py disse {iid} insiste` vende assim mesmo, e é crime)'
    if r == GRU and it['dur'][0] * 2 < it['dur'][1] and dito not in ('diz', 'calou'): return f'está abaixo da metade, e a loja pergunta se é inteira. `reinos.py disse {iid} diz` (20% a menos) ou `disse {iid} cala` (uma fala; perder é crime)'
    if r == GRU and it['cat'] >= 1 and raspado(E, pid): return 'o nome dele está raspado: em Grundar ninguém compra obra sem nome'
    return None


def disse(E, pid, a):
    """a peça gasta ou sem autor, no balcão de Grundar: diz, cala (uma fala média) ou insiste"""
    import fala, mercado
    lid, r = _aqui(E, pid, 'falar da peça'); it = _peca(E, a[0] if a else '', pid); k = a[1] if len(a) > 1 else ''; m = _m(E, pid)
    if r != GRU or k not in ('diz', 'cala', 'insiste'): _nao('`disse ITEM diz|cala|insiste`, em Grundar.')
    if k == 'cala':
        q = fala.mercador(E, lid) or next(iter(_gente(E, lid, (pid,))), None) or _nao('não há mercador aqui.'); ok, t = _pede(E, pid, q, 'medio', f"que {it['nome']} passe por inteira", a)
        if ok is None: return t
        if not ok: return '\n'.join([t] + crime(E, pid, 'mentida', valor=math.ceil(mercado.valor(it))))
        k = 'calou'
    else: t = 'Dito: a loja desconta um quinto.' if k == 'diz' else 'Ele insiste. O mercador olha para a porta.'
    _ap(E, 'servico', [_poe(pid, 'disse', {**(m.get('disse') or {}), a[0]: k})], pid, f"{_nm(E, pid)} fala de {it['nome']} no balcão: {k}"); return t


@G.em('peca.preco', ordem=60)
def _valor(preco, E, lid, it):
    """o Toque (×1,25, da Rara em diante, em Grundar e Belogar); a via do selo; a gasta que se diz; a maré do ferro"""
    if not R.vale(E): return None
    r = R.reino_de(E, lid); f = 1.0; iid = it.get('id'); m = _m(E, it.get('dono'))
    if it.get('cat', 0) >= 2 and r in (GRU, BEL) and (_oculta(E, iid).get('toque') or {}).get('ok'): f *= TL.TOQUE['vezes']
    if r == ORV and (v := (m.get('selo') or {}).get(iid)): f *= {'pago': 1 - TL.SELO['parte'], 'fora': TL.SELO['por_fora']}.get(v) or (1.0 if _ess(it) or it.get('encanto') or any(isinstance(e, dict) and e.get('runa') for e in it.get('efeitos') or []) else TL.SELO['calada'])
    if r == GRU and (m.get('disse') or {}).get(iid) == 'diz': f *= .8
    if r == QUI and it.get('feito_por') and veto(E, it['feito_por'], QUI, 'marca'): f *= TL.MARCA_VALE      # há obra ruim com o nome dele em toda loja de lá
    if r == MAR and it.get('tipo') in ('arma', 'armadura', 'escudo') and da_vez(E) == 'ferro': f *= TL.VEZ_NUM['metal']
    return preco * f if f != 1.0 else None


@G.em('peca.vendida', ordem=60)
def _vendida(E, pid, iid, lid):
    """depois da venda: a paga do selador, o risco de quem vendeu por fora, o nome empenhado, a peça sem autor em que ele insistiu"""
    import estado, mercado, gente
    if not R.vale(E) or not E['gente'][pid].get('jogador'): return []
    r = R.reino_de(E, lid); m = _m(E, pid); it = E['itens']['itens'][iid]; L = []; ef = []; v = (m.get('selo') or {}).get(iid); val = math.ceil(mercado.valor(it))
    if v:
        ef.append(_poe(pid, 'selo', {k: x for k, x in m['selo'].items() if k != iid} or None))
        if v == 'pago' and (q := _selador(E, lid)): n = min(_caixa(E, lid), math.floor(val * TL.SELO['parte'] * .5)); ef += ([['estoque', lid, 'prata', 'soma', -n], ['pessoa', q, 'moedas', 'soma', n]] if n else []) + R.nova(E, lid, f"{_nm(E, q)} selou uma obra que todos querem ver", 1, ('oficio',)); L.append(f'O selo é {_de(E, q)}: {n} de prata, e a fama.')
    dito = (m.get('disse') or {}).get(iid)
    if dito: ef.append(_poe(pid, 'disse', {k: x for k, x in m['disse'].items() if k != iid} or None))
    _ap(E, 'venda', ef, pid, f"{it['nome']} vendida" + (f', selo {v}' if v else ''), lid)
    if v == 'fora' and r == ORV and estado.sorte(E, f'reinos|selo|{iid}').random() < TL.SELO['risco']: L += crime(E, pid, 'selo', iid=iid, valor=val)
    if dito == 'insiste' and r == GRU: L += crime(E, pid, 'sem_nome', iid=iid) + _devolve_paga(E, pid, lid, val)
    if r == QUI and it.get('feito_por') == pid and any((n.get('penhor') or '') == 'marca' for n in (m.get('nos') or {}).values()) and not _oculta(E, iid).get('marca_de'): L += crime(E, pid, 'nome', iid=iid)
    return L
def _devolve_paga(E, pid, lid, val):
    n = min(E['gente'][pid]['moedas'], math.floor(val * .5)); _ap(E, 'reino', [['pessoa', pid, 'moedas', 'soma', -n], ['estoque', lid, 'prata', 'soma', n]] if n else [], pid, 'a loja toma a paga de volta', lid); return [f'A loja toma de volta {n} de prata.'] if n else []


@G.em('peca.mostra', ordem=60)
def _mostra(E, it, pid):
    if not R.vale(E): return []
    o = _oculta(E, it.get('id')); L = []; t = o.get('toque')
    if t: L.append(('Três mestres bateram: ' + ('aguenta' if t.get('ok') else 'não aguentou') + f" (o Toque, Dia {t['dia']})") if R.sabe(E, pid, GRU, 'toque') else 'Três marcas de pancada, iguais, perto da base: ?')
    if o.get('marca_de') and it.get('feito_por') == pid: L.append(f"Leva o selo {_de(E, o['marca_de'])}, por um nome empenhado")
    if o.get('sem_historia') and it.get('feito_por') != pid: L.append('O sinal de quem a fez não diz nada a ninguém: ?')
    if _penhor_peca(E, pid, it.get('id')): L.append('Empenhada em Quitânia: não se vende')
    return L


@G.em('obra.recusa', ordem=60)
def _recusa_obra(E, pid, o):
    """núcleo em Grundar; a vez da forja mestra; a mão penhorada e o ferro na mão; o nome raspado; o braço que deve"""
    if not R.vale(E): return None
    lid = o.get('lugar'); r = R.reino_de(E, lid); con = o.get('tipo') == 'conserto'
    if r == GRU and o.get('nucleo'): return 'o núcleo não entra em forja de Grundar. É a lei; o porquê, ninguém diz'
    if r == GRU and raspado(E, pid): return 'o nome dele está raspado: em Grundar não há bigorna para ele'
    if con: return None
    if veto(E, pid, r, 'ramo'): return f'riscaram o nome dele {_em(E, r)}: ali o ofício lhe é recusado, até uma audiência'
    if r in (QUI, BEL) and veto(E, pid, r, 'obra'): return ('a mão está penhorada' if r == QUI else 'ferro na mão') + f": não abre obra até o Dia {_m(E, pid)['veto'][r]['obra']}"
    if r == QUI and any(n.get('braco') for n in (_m(E, pid).get('nos') or {}).values()): return 'enquanto dever o braço, trabalha para o credor (`reinos.py no trabalha`), não para si'
    if lid == TL.MESTRA['onde'] and o.get('cat', 0) >= TL.MESTRA['cat'] and not o.get('blocos') and not na_pedra(E, pid):
        x = _pregos(E, pid); n = o.get('pede') or 1
        if x['falso'] or x['tenho'].get(pid, 0) < n: return f"a forja mestra pede vez: {_s(n, 'prego')} dele, um por bloco (`reinos.py prego bate {n}`); ele tem {x['tenho'].get(pid, 0)}"
    return None


@G.em('obra.valor', ordem=60)
def _ajuda(c, E, pid, o):
    """o mestre do prego veio bater junto: é o ajudante, até a categoria mão dele ÷ 2 (o +2 de sempre, que não soma com outro ajudante)"""
    import oficio
    q = (_m(E, pid).get('pregos') or {}).get('junto')
    if not q or not R.vale(E) or o.get('cat', 9) > _mao(E['gente'].get(q) or {}) // 2: return None
    a = (c.get('preparo') or {}).get('ajudante') if isinstance(c.get('preparo'), dict) else None
    if a is not None and a is not False and (a is True or isinstance(a, int) and a >= o.get('cat', 0)): return None
    oficio.na_parte(c, next((x['parte'] for x in c['partes'] if x['parte'] in ('acaso', 'paciencia')), 'tecnica'), f'{_nm(E, q)}, o mestre do prego', TL.PREGO['ajudante']); return c


@G.em('obra.fechou', ordem=60)
def _obra_fechou(E, pid, iid, o):
    """a vez da forja mestra se paga; o mestre do prego vai embora; a obra do nome empenhado leva o selo da casa; a Épica entra na conta do rol"""
    if not R.vale(E) or o.get('tipo') != 'forjar': return []
    m = _m(E, pid); x = _pregos(E, pid); ef = []; L = []; n = o.get('pede') or 1; it = E['itens']['itens'].get(iid) if iid else None; P = dict(x)
    if o.get('lugar') == TL.MESTRA['onde'] and o.get('cat', 0) >= TL.MESTRA['cat'] and not na_pedra(E, pid) and not isinstance(e := paga_ef(E, pid, o['lugar'], 'prego', min(n, x['tenho'].get(pid, 0))), str) and x['tenho'].get(pid): P = e[0][4]; L.append(f"A vez da forja mestra: {_s(min(n, x['tenho'][pid]), 'prego')} seus ficam na Bancada.")
    if P.get('junto'): L.append(f"{_nm(E, P['junto'])} limpa o malho e vai embora."); P = dict(P, junto=None)
    if P != x: ef.append(_poe(pid, 'pregos', P))
    if it:
        k = next((v['de'] for v in (m.get('nos') or {}).values() if v.get('penhor') == 'marca'), None)
        if k: ef.append(['mundo', 'oculto', f'peca/{iid}', 'poe', dict(_oculta(E, iid), marca_de=k)]); L.append(f'O selo {_de(E, k)} vai ao lado do nome dele: é o que está empenhado.')
        if it['cat'] >= 3 and E['gente'][pid].get('jogador') and R.reino_de(E, o['lugar']) == BEL: ef.append(_poe(pid, 'rol', {**(m.get('rol') or {}), iid: _dia(E)})); L.append(f'Peça desse tamanho se mostra ao selo da capital em 28 dias (Dia {_dia(E) + 28}), ou é tomada em penhor: `reinos.py rol {iid}`.')
    _ap(E, 'forjar', ef, pid, 'a obra e a lei da terra', o.get('lugar')); return L


@G.em('viagem.encontro', ordem=60)
def _bando_olha(enc, E, pid, v):
    """o bando do leste conta os nós: quem deve bastante passa; quem não deve nada vale a viagem de mais um homem"""
    import estado
    if not enc or not R.vale(E) or enc.get('tipo') != 'bando' or QUI not in (R.reino_de(E, v.get('estrada')), R.reino_de(E, v.get('para')) if v.get('para') in E['lugares'] else None): return None
    fx = faixa(E, pid)[1]; x = estado.sorte(E, f"reinos|cordao|{pid}|{v.get('feitos')}").random()
    if x < TL.SEGURO.get(fx, 0): return False
    if fx == 'quite' and x < TL.QUITE and isinstance(enc.get('n'), int): return dict(enc, n=enc['n'] + 1)
    return None


@G.em('bloco', ordem=60)
def _bloco(E, pid, esforco, dorme):
    """a chuva na furada (o primeiro bloco do dia ao relento); a Mana pela metade; quem dorme fora do muro; a cama sem nome depois de 28 dias"""
    import estado, ceu
    m = _m(E, pid)
    if not m or not R.vale(E): return []
    p = E['gente'][pid]; ef = []; f = m.get('furadas') or 0
    if f and m.get('molhou') != _dia(E):
        lid = estado.onde(E, pid)
        if estado.fora(E, pid) and ceu.aberto(E, lid) and ceu.nome(E, lid) == 'chuva' and not _capa(E, pid) and (p.get('carga') or {}).get('pano', 0) < 1: ef += [_poe(pid, 'furadas', f - math.ceil(f * TL.FURADA['derrete']) or None), _poe(pid, 'molhou', _dia(E))]
    if (m.get('veto') or {}).get(ORV) and veto(E, pid, ORV, 'mana') and R.de(E, pid) == ORV and estado.mana(p) > estado.mana_max(p) // 2: ef.append(['pessoa', pid, 'mana', 'poe', estado.mana_max(p) // 2])
    if dorme and (m.get('veto') or {}).get(ORV) and veto(E, pid, ORV, 'muro') and R.de(E, pid) == ORV: ef.append(['pessoa', pid, 'cansaco', 'soma', 1])
    if dorme and m.get('mares_desde') and _dia(E) - m['mares_desde'] >= TL.REFUGIO['dias'] and MAR not in (m.get('cidadania') or {}) and m.get('cama_paga') != _dia(E) and R.de(E, pid) == MAR:
        ef.append(_poe(pid, 'cama_paga', _dia(E)))
        if f and not ef[:-1]: ef.append(_poe(pid, 'furadas', f - 1 or None))
        elif p['moedas'] >= 10 and E['lugares'].get(p['lugar'], {}).get('pop'): ef += [['pessoa', pid, 'moedas', 'soma', -10], ['estoque', p['lugar'], 'prata', 'soma', 10]]
    return ef
def _capa(E, pid): return any(it.get('dono') == pid and it.get('uso') and it.get('veste') == 'capa' for it in E['itens']['itens'].values())


@G.em('heranca', ordem=60)
def _heranca(E, morto, h):
    """o nó passa ao filho: nós, letras, claros, papéis, pregos e furadas, a mesma soma. A letra do morto passa a ser dele"""
    if not R.vale(E): return []
    a, b = _m(E, morto), _m(E, h); ef = []; nos = dict(b.get('nos') or {})
    for n in (a.get('nos') or {}).values(): nos[_no_id(dict(nos=nos))] = dict(n, tipo='herdado', braco=None, calote=None, penhor=n.get('penhor') if str(n.get('penhor') or '').startswith('peca') else None)
    if (w := a.get('palavra')) and w.get('valor'): nos[_no_id(dict(nos=nos))] = dict(_resto(E, dict(de=w['casa']), w['valor']), tipo='herdado', calote=None)      # a palavra não se herda; a dívida dela, sim
    if a.get('nos') or w and w.get('valor'): ef.append(_poe(h, 'nos', nos))
    if a.get('furadas'): ef.append(_poe(h, 'furadas', (b.get('furadas') or 0) + a['furadas']))
    if a.get('claros'): ef.append(_poe(h, 'claros', (b.get('claros') or []) + a['claros']))
    if a.get('papeis'): P = dict(b.get('papeis') or {}); [P.__setitem__(k, [(P.get(k) or [0])[0] + n, max(d, (P.get(k) or [0, 0])[1])]) for k, (n, d) in a['papeis'].items()]; ef.append(_poe(h, 'papeis', P))
    if a.get('pregos'):
        x, y = _pregos(E, morto), _pregos(E, h); rua = dict(y['rua']); [rua.__setitem__(k, [(rua.get(k) or [0])[0] + n, min(d, (rua.get(k) or [0, d])[1])]) for k, (n, d) in x['rua'].items()]
        t = dict(y['tenho']); [t.__setitem__(h if k == morto else k, t.get(h if k == morto else k, 0) + n) for k, n in x['tenho'].items()]; ef.append(_poe(h, 'pregos', dict(y, rua=rua, tenho=t, chama=y['chama'] or x['chama'], falso=y['falso'])))
    return ef + [['mundo', 'oculto', f'letra/{i}', 'poe', dict(l, de=h)] for i, l in letras(E, morto)] + ([_poe(k, 'nos', None) for k in (morto,) if a.get('nos')])


@G.em('gente.ver', ordem=60)
def _ver_gente(E, pid):
    if not R.vale(E): return []
    r = R.de(E, pid); L = []; x = nos_de(E, pid); g = tom_de(E, pid)
    if r == ORV or _m(E, pid).get('tom'): L.append(f'tom: {TL.TOM[g]}')
    if x: L.append(diz_nos(x))
    if (q := _de_quem_e_o_prego(E, pid)): L.append(f'traz um prego {_de(E, q)}')
    return L


# ---------- A VIRADA, e o mundo que usa o mesmo ----------
def _de_quem_e_o_prego(E, pid):
    """1 em 3 dos anões com nome traz prego de alguém: um ferreiro vivo de outro lugar (sai da semente)"""
    import estado
    p = E['gente'].get(pid) or {}
    if p.get('povo') != 'anão' or p.get('jogador') or p.get('papel') == 'criança' or _m(E, pid).get('prego_gasto'): return None
    rs = estado.sorte_fixa(E, f'reinos|prego|{pid}')
    if rs.randrange(TL.PREGO['um_em']): return None
    L = sorted(k for k, q in E['gente'].items() if q.get('estado') == 'vivo' and _mao(q) >= 2 and k != pid and not q.get('jogador')); return rs.choice(L) if L else None


def _semana_do_mundo(E):
    """uma coisa por semana, no máximo, e só do reino de que já se fala: o anão que cobra o prego, o ferreiro sem prata que assina letra; e o crédito das casas anda"""
    import estado
    d = _dia(E); s = d // 7
    if R.falado(E, QUI):
        c = _creditos(E); rs = estado.sorte(E, 'reinos|credito'); k = sorted(c)[s % 3]; n = round(max(TL.CREDITO_FAIXA[0], min(TL.CREDITO_FAIXA[1], c[k] + rs.choice((-1, 1)) * TL.CREDITO_PASSO)), 2)
        if n != c[k]: estado.aplica(E, 'reino', [['mundo', 'fora', QUI, 'credito', 'poe', {**c, k: n}]], texto='(segredo do Mestre) o crédito das casas anda')
    if R.falado(E, GRU) and s % 4 == 1:
        L = [(k, q) for k in sorted(E['gente']) if E['gente'][k].get('povo') == 'anão' and E['gente'][k].get('estado') == 'vivo' and (q := _de_quem_e_o_prego(E, k))]
        if L:
            k, q = estado.sorte(E, 'reinos|anao').choice(L); v = 2 * prego_vale(E, q); n = min(v, E['gente'][q]['moedas'])
            estado.aplica(E, 'reino', [_poe(k, 'prego_gasto', d)] + ([['pessoa', q, 'moedas', 'soma', -n], ['pessoa', k, 'moedas', 'soma', n]] if n else []) + R.nova(E, E['gente'][q]['lugar'], f"{E['gente'][k]['nome']} pôs um prego na bancada de {E['gente'][q]['nome']}, e " + ('foi pago em dobro' if n == v else 'saiu sem ser pago'), 1), onde=E['gente'][q]['lugar'], quem=[k, q], texto=f"{E['gente'][k]['nome']} cobra um prego de {E['gente'][q]['nome']}")
    if R.falado(E, QUI) and d % 91 < 7:
        L = [k for k in sorted(E['gente']) if (q := E['gente'][k]).get('estado') == 'vivo' and not q.get('jogador') and q.get('papel') == 'ferreiro' and _mao(q) >= 2 and q['moedas'] < 40 and R.reino_de(E, q['lugar']) == BEL and not letras(E, k)]; lid = _borda(E, QUI)
        if L:
            k = estado.sorte(E, 'reinos|assina').choice(L); p = E['gente'][k]; f = dict(tipo='arma', familia='espada'); cat = min(1, _mao(p) // 2); tab = _tabela(cat); q = math.floor(tab * TL.LETRA['paga'])
            if R.cofre(E, QUI) - q >= TL.NO['reserva']: i, ef = _letra_nova(E, k, lid if lid in E['lugares'] else p['lugar'], f, cat, tab, q); estado.aplica(E, 'reino', [R.cofre_ef(QUI, -q), ['pessoa', k, 'moedas', 'soma', q]] + ef, onde=p['lugar'], quem=[k], texto=f"{p['nome']}, sem prata, assina uma letra de obra a leste, por {q}")


def _dia_da_prova(E):
    """o dia 183: o rei e os rivais ferreiros levam peça ao Toque. Rei que falha: a Bancada escolhe outro"""
    import estado, rivais
    if not R.falado(E, GRU): return
    rei, mao_, cat = TL.TOQUE['rei']; n = TL.TOQUE; ch = lambda m, c: max(n['piso'], min(n['teto'], n['base'] + n['mao'] * m - n['cat'] * c)); ef = []; T_ = []; lid = R.perto(E, GRU); reg = R.fora(E).get(GRU) or {}; ano = (_dia(E) - 1) // 364
    rn = (reg.get('coroa') or TR.FORA[GRU]['coroa']); ok = estado.sorte(E, 'reinos|toque|rei').randint(1, 100) <= ch(mao_, cat)
    if ok: T_.append(f'na Prova, a peça de {rn} aguentou')
    else: novo = estado.sorte(E, 'reinos|toque|novo').choice([x for x in ('Kreldia, a Rainha do Malho', 'Torgim, o Rei do Malho', 'Halda, a Rainha do Malho', 'Brunek, o Rei do Malho') if x != rn]); ef.append(['mundo', 'fora', GRU, 'coroa', 'poe', novo]); T_.append(f'na Prova, a peça de {rn} rachou: a Bancada escolheu {novo}')
    for k in rivais.rivais(E):
        q = E['gente'][k]; i = next((i for i, it in sorted(E['itens']['itens'].items()) if it.get('feito_por') == k and it['cat'] >= 1 and it.get('dono') == k and it['dur'][0] == it['dur'][1] and 'toque' not in _oculta(E, i)), None) if _mao(q) >= 2 else None
        if i and len(T_) < 4: it = E['itens']['itens'][i]; o = estado.sorte(E, f'reinos|toque|{i}').randint(1, 100) <= ch(_mao(q), it['cat']); ef += [['mundo', 'oculto', f'peca/{i}', 'poe', dict(_oculta(E, i), toque=dict(dia=_dia(E), onde=q['lugar'], ok=o))]] + ([] if o else [['item', i, 'dur', 'soma', -math.ceil(it['dur'][0] / 2)]]); T_.append(f"{q['nome']} " + ('passou no Toque' if o else 'viu a peça trincar'))
    ef += R.nova(E, lid, T_[0][0].upper() + T_[0][1:] + ('; ' + '; '.join(T_[1:]) if T_[1:] else ''), 3, ('oficio',), ja=ef); estado.aplica(E, 'reino', ef + [['mundo', 'oculto', 'reinos/prova', 'poe', ano]], onde=lid, texto='a Prova do Rei: ' + '; '.join(T_))


def virada(E):
    """o fim de cada dia. Barata: só olha quem tem marca de cordão, prego, letra, claro ou lei"""
    import estado, caixa
    if not R.vale(E): return
    d = _dia(E); eu = R._eu(E); L = _letras_virada(E) if letras(E) else []
    for pid in [k for k, p in E['gente'].items() if p.get('estado') == 'vivo' and p.get('marca') and (p['marca'].get('nos') or p['marca'].get('pregos') or p['marca'].get('palavra'))]:
        x = (_nos_virada(E, pid) if _m(E, pid).get('nos') or _m(E, pid).get('palavra') else []) + (_pregos_virada(E, pid) if _m(E, pid).get('pregos') else [])
        if pid == eu: L += x
    if eu:
        m = _m(E, eu); r = R.de(E, eu)
        if (x := R.disse(E, 'isenta')): _ap(E, 'reino', [_guia_ef(E, eu, ORV, 'lei_dizimo', x), R.disse_ef('isenta')], eu, 'sete curas dadas: noventa dias sem dízimo'); m = _m(E, eu)
        cu = m.get('curas') or {}
        if len([x for x in cu.get('neguei') or [] if d - x <= TL.CURA['janela']]) >= 2: _ap(E, 'reino', [_poe(eu, 'curas', dict(cu, neguei=[]))], eu, 'a mão que se nega é contada'); L += crime(E, eu, 'mao_aberta', r=ORV)
        if cu.get('cobrei'): _ap(E, 'reino', [_poe(eu, 'curas', {k: v for k, v in cu.items() if k != 'cobrei'})], eu, 'a cura cobrada é contada'); L += crime(E, eu, 'mao_aberta', r=ORV, valor=5)
        m = _m(E, eu)
        if m.get('tom'): _pede_cura(E, eu)                   # depois da conta das curas: o pedido novo nasce com ela já feita
        L += _corda_virada(E, eu) + _favor_virada(E, eu) + _queima(E, eu)
        if (x := furto(E, eu)): L += x.split('\n')           # o flagrante que ganhou dono dias depois (o Casaco Vazio)
        L += _trato_virada(E, eu)
        if d % 7 == 0 and m.get('escondeu'): L += _teto_virada(E, eu)
        if r == ORV and (R.cidade(E['gente'][eu]['lugar']) or {}).get('tipo') == 'cidade' and m.get('dizimo') and d - m['dizimo'] >= TL.DIZIMO['cada'] and not estado.fora(E, eu): L += _cobra_dizimo(E, eu, E['gente'][eu]['lugar'])
        for i, q in list((m.get('rol') or {}).items()):
            if d - q > 28 and E['itens']['itens'].get(i, {}).get('dono') == eu: L += crime(E, eu, 'rol', iid=i, r=BEL) if 'rol' in ((m.get('avisado') or {}).get(BEL) or []) else crime(E, eu, 'rol', iid=i, r=BEL) + _mais_rol(E, eu, i)
        if r == GRU and porta_fechada(E): _inverno(E, eu)
        cd = m.get('nome_pedra')
        if cd and cd['parede'] < d:
            f = cd.get('faltas', 0) + 1; m = _m(E, eu); cai = f >= TL.PEDRA['faltas']
            _ap(E, 'reino', _raspa(E, eu) if cai else [_poe(eu, 'nome_pedra', dict(cd, faltas=f, parede=cd['parede'] + TL.PEDRA['cada']))], eu, 'a parede esperou ' + ('dois anos: o nome é raspado' if cai else 'um ano sem peça'))
            L.append('A parede de Grundar esperou dois anos sem peça: o nome dele é raspado.' if cai else 'Um ano sem peça para a parede de Grundar. Dois, e o nome é raspado.')
        _reconhece(E, eu)
    if d % 7 == 0: _semana_do_mundo(E)
    if _ano(E) == TL.TOQUE['dia'] and _oc(E, 'reinos/prova') != (d - 1) // 364: _dia_da_prova(E)
    ret = _oc(E, 'reinos/retido') or {}
    for i, (q, ate) in list(ret.items()):
        if ate <= d: vivo = E['gente'].get(q, {}).get('estado') == 'vivo'; estado.aplica(E, 'reino', [['mundo', 'oculto', 'reinos/retido', 'poe', {k: v for k, v in (_oc(E, 'reinos/retido') or {}).items() if k != i}]] + ([['item', i, 'dono', 'poe', q]] if vivo and E['itens']['itens'].get(i, {}).get('dono') is None and i in E['itens']['itens'] else []), texto='Grundar devolve o que reteve um ano')
    if L: E['turno'].setdefault('notas', []).extend(L)
def _mais_rol(E, pid, i): m = _m(E, pid); _ap(E, 'reino', [_poe(pid, 'rol', {**(m.get('rol') or {}), i: _dia(E) - 14})], pid, 'o selo da capital espera mais 14 dias'); return ['O selo da capital espera mais 14 dias.']
def _inverno(E, pid):
    """a Porta fechada: falta mão, e a diária de Grundar paga um quarto a mais (do caixa do lugar, no fim do dia)"""
    import ato, tabelas_mundo as M
    m = _m(E, pid); n = m.get('jornada', 0) if m.get('jornada_dia') in (_dia(E), _dia(E) - 1) and m.get('inverno') != m.get('jornada_dia') else 0; lid = E['gente'][pid]['lugar']
    if n: q = min(_caixa(E, lid), math.ceil(n * M.SALARIO.get(E['gente'][pid].get('grau_oficio', 'diarista'), 2) * (TL.PORTA['diaria'] - 1))); _ap(E, 'trabalhar', ([['estoque', lid, 'prata', 'soma', -q], ['pessoa', pid, 'moedas', 'soma', q]] if q else []) + [_poe(pid, 'inverno', m['jornada_dia'])], pid, f'o inverno paga melhor: mais {q} de prata')
def _reconhece(E, pid):
    """a encrenca da Feira: o dono com nome reconhece a peça. Devolver, comprar ou brigar"""
    import caixa, mercado, gente
    R_ = _oc(E, 'reinos/reconhece') or {}; d = _dia(E)
    for k in [k for k in R.disse(E) if k.startswith('era_')]:      # a resposta, com a peça como ela está hoje
        c, q, n = R.disse(E, k); i = k[4:]; it = E['itens']['itens'].get(i) or {}; tem = it.get('dono') == pid; ef = [R.disse_ef(k)]; vivo = E['gente'].get(q, {}).get('estado') == 'vivo'
        if c == 'a' and tem and vivo: ef += [['item', i, 'uso', 'poe', None]] * bool(it.get('uso')) + [['item', i, 'dono', 'poe', q]] + gente.lembra(E, q, pid, 'devolveu o que era meu', 2); t = f"{it['nome']} volta a {_nm(E, q)}"
        elif vivo: ef += gente.lembra(E, q, pid, 'ficou com o que era meu', -4); t = f'{_nm(E, q)} não leva o que era seu'
        else: t = 'ninguém mais reclama a peça'
        _ap(E, 'reino', ef, pid, t)
    cedo = R.de(E, pid) == MAR and da_vez(E) == 'nome'      # a maré do nome: pergunta-se a origem de tudo
    for i, x in list(R_.items()):
        if x['dia'] > d and not cedo: continue
        it = E['itens']['itens'].get(i) or {}; q = x['de']; resto = [['mundo', 'oculto', f'reinos/reconhece.{i}', 'poe', None]]
        if it.get('dono') != pid or it.get('uso') or E['gente'].get(q, {}).get('estado') != 'vivo': _ap(E, 'reino', resto, pid, '(segredo do Mestre) ninguém reconhece a peça'); continue
        n = min(math.ceil(mercado.valor(it) / 2), E['gente'][pid]['moedas'])
        caixa.nova(E, q, f"{it['nome']}: era minha, e sumiu", d + 7, dict(a='devolve', b=f'compra outra vez, por {n} de prata', c='não devolve'), dict(a=[R.disse_ef(f'era_{i}', ['a', q, n])], b=[['pessoa', pid, 'moedas', 'soma', -n], ['pessoa', q, 'moedas', 'soma', n]] if n else [], c=gente.lembra(E, q, pid, 'ficou com o que era meu', -4)), 'c', motivo='reconheceu a mão', mais=resto); return


def mesa(E):
    """uma linha: o que ele deve e guarda, e só se deve ou guarda"""
    eu = R._eu(E)
    if not eu: return []
    m = _m(E, eu); s = deve(E, eu); P = []; x = _pregos(E, eu); i, h, _ = claros(E, eu)
    if s: a, t = min((_prazo(E, eu, n) for n in (m.get('nos') or {}).values()), key=lambda y: y[0] or 10 ** 9, default=(None, '')); P.append(f'Deve {s} a leste' + (f' (Dia {a})' if t[:6] == 'vence ' else f' ({t})' if t else ''))
    if m.get('palavra'): P.append(f"palavra: obra{_ate(E, eu, m['palavra']['ate'])}")
    if x['chama']: P.append(f"cobram {_s(x['chama']['n'], 'prego')} (Dia {x['chama']['ate']})")
    for _, l in letras(E, eu):
        if l['fase'] in ('volta', 'aceita'): P.append(f"letra: {_forma_diz(l)}{_ate(E, eu, l['ate'])}")
    if i or h: P.append(f"{i + h} claros, {max(0, min(q for n, q in m['claros'] if _dia(E) - q <= 80) + (40 if i else 80) - _dia(E))} dias de luz")
    if m.get('furadas'): P.append(_s(m['furadas'], 'furada'))
    return ['. '.join(P) + '.'] if P else []
def voce(E):
    eu = R._eu(E); m = _m(E, eu) if eu else {}; L = []; d = _dia(E)
    if m.get('tom'): L.append(f"Em Orvália, tom de {TL.TOM[tom_de(E, eu)]}" + (', e a mão aberta: cura não se nega nem se cobra' if m['tom'].get('com') and _e_cura(m['tom']['com']) else ''))
    if m.get('nos') or m.get('palavra'): L.append(f'No cordão: {_cordao(E, eu)}')
    for r, v in (m.get('veto') or {}).items(): L += [f'{_em(E, r)[0].upper() + _em(E, r)[1:]}: {VETO_DIZ[k]}' + (f' (até o Dia {a})' if a else '') for k, a in v.items() if a is None or a >= d]
    if (m.get('pregos') or {}).get('falso'): L.append('Em Grundar: mão falsa')
    L += [f'Deve um favor {_a(E, q)}, que respondeu por ele diante da corda' + (' (cobrado: `reinos.py regente entrega ITEM`)' if f.get('cx') else '') for q, f in (m.get('favor_deve') or {}).items()]
    return L
def so_mestre(E):
    """as letras que correm: na mão de quem, e o dia. E o que a Feira ainda vai cobrar"""
    return [f"Letra {i} {_de(E, l['de'])} ({_forma_diz(l)}): com {_nm(E, l['portador']) if l.get('portador') else 'um soldado'} ({l['tipo']}), volta no Dia {l['volta']}" for i, l in letras(E) if l['fase'] == 'corre'] + [f"{_nm(E, x['de'])} vai reconhecer {E['itens']['itens'].get(i, {}).get('nome', i)} no Dia {x['dia']}" for i, x in (_oc(E, 'reinos/reconhece') or {}).items()] + ([f'A lei da vez nas Marés: {TL.VEZ[da_vez(E)][0]}; depois, {TL.VEZ[da_vez(E, _dia(E) // 28 + 1)][0]}'] if R.falado(E, MAR) else [])
def retomar(E):
    eu = R._eu(E); d = _dia(E); L = []
    if not eu: return []
    m = _m(E, eu); L += [f"Nó {_a(E, n['de'])}: {devido(n)}, {_prazo(E, eu, n)[1]}" + (f"; serviço pedido{_ate(E, eu, n['serve'])}" if n.get('serve') else '') for n in (m.get('nos') or {}).values()]
    if m.get('palavra'): L.append(f"Palavra empenhada: uma obra Incomum ou melhor" + (f", que valha {m['palavra']['valor']} de prata" if m['palavra'].get('valor') else '') + f"{_ate(E, eu, m['palavra']['ate'])} (`reinos.py palavra ITEM`)")
    L += [f"Letra de obra que voltou: {_forma_diz(l, True)}{_ate(E, eu, l['ate'])}, ou recompra por {math.ceil(l['tabela'] * TL.LETRA['resgate'])} de prata (`reinos.py letra`)" for _, l in letras(E, eu) if l['fase'] in ('volta', 'aceita')]
    L += [f"O favor da corda, {_a(E, q)}: uma obra Incomum até o Dia {f['ate']} (`reinos.py regente entrega ITEM`)" for q, f in (m.get('favor_deve') or {}).items() if f.get('ate')]
    if R.de(E, eu) == GRU and TL.PORTA['avisa'] <= _ano(E) < TL.PORTA['fecha']: L.append(f"A Porta da Neve fecha em {_s(TL.PORTA['fecha'] - _ano(E), 'dia')}: quem está dentro fica até a primavera")
    return L
def ver(E, pid, r):
    """o que ele sabe das leis e das moedas deste reino, na tela do reino"""
    n = [k for k in TL.LEI[r] if R.sabe(E, pid, r, 'lei_' + k)]; m = _m(E, pid); L = [f"- Leis que ele conhece: {', '.join(TL.LEI[r][k]['nome'] for k in n)} (`leis {R.nome(E, r)}`)" if n else '- As leis de lá: ?'] if r != BEL else []
    if r == MAR and m.get('vez_ouviu'): L.append('- ' + vez(E, pid, []))
    if r == GRU and R.sabe(E, pid, GRU, 'porta') and R.de(E, pid) == GRU: L.append(f'- A Porta: ' + (f'fechada; abre em {365 - _ano(E)} dias' if porta_fechada(E) else f'fecha em {max(0, 274 - _ano(E))} dias'))
    return L


@G.em('viagem.bloco', ordem=60)
def _aviso_da_porta(E, pid, v):
    """dentro de Grundar, do dia 260 em diante, toda viagem diz quantos dias faltam"""
    if not R.vale(E) or R.reino_de(E, v.get('estrada')) != GRU or not TL.PORTA['avisa'] <= _ano(E) < TL.PORTA['fecha'] or v.get('feitos') != 1: return []
    return [f"Riscado a giz na pedra: faltam {_s(TL.PORTA['fecha'] - _ano(E), 'dia')} para a Porta fechar."]


COMANDOS = {
    'compra': (compra, 'compra BEM N com=MOEDA'), 'troca': (troca, 'troca MOEDA N'), 'tom': (tom, 'tom [FEITIÇO|nada]'), 'selo': (selo, 'selo ITEM'), 'no': (no, 'no [pede N penhor=P|paga ID]'), 'letra': (letra, 'letra [escreve FORMA CATEGORIA|honra ITEM]'),
    'prego': (prego, 'prego [bate N|paga|resgata]'), 'toque': (toque, 'toque ITEM [ver]'), 'pedra': (pedra, 'pedra'), 'portinhola': (portinhola, 'portinhola'), 'barco': (barco, 'barco [DESTINO]'), 'prensar': (prensar, 'prensar N'), 'quebrar': (quebrar, 'quebrar N'),
    'feira': (feira, 'feira'), 'sino': (sino, 'sino'), 'vez': (vez, 'vez'), 'pano': (pano, 'pano'), 'leis': (leis, 'leis [REINO|paga]'), 'crime': (crime_cmd, 'crime LEI (o Mestre)'), 'audiencia': (audiencia, 'audiencia PENA'), 'oferta': (oferta, 'oferta ITEM'), 'sagrado': (sagrado, 'sagrado ID'),
    'disse': (disse, 'disse ITEM diz|cala'), 'palavra': (palavra, 'palavra ITEM'), 'rol': (rol, 'rol ITEM'), 'regente': (regente, 'regente [pede|entrega ITEM]'), 'anel': (anel, 'anel [guarda|mostra]'), 'trato': (trato, 'trato [paga]'),
}
