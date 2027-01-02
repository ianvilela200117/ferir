#!/usr/bin/env python3
"""forja_alta.py — MOTOR 10, A ETAPA DA VARIEDADE, ÁREA 4: A OBRA QUE PERGUNTA, E A PEÇA DE NOME DEPOIS DE PRONTA (as tabelas: tabelas_forja_alta.py).
Módulo principal da área: importa e chama forja_saga (a saga) e forja_outros (os outros ofícios).

  python3 forja_alta.py ver                              o que está aberto: obra que pergunta, falhas, peças maduras
  python3 forja_alta.py cresce IID [RUMO ...]            a peça de nome muda de rumo (sem rumo: a lista)
  python3 forja_alta.py entrega IID                      entrega a peça prometida a quem deu o sinal
  python3 forja_alta.py saga|manda|da|quebra|abre|faz ...
  python3 forja_alta.py cresce IID reforja [EFEITO em FORMA [por PESSOA] [sim]]   volta ao fogo noutra forma: sem o fim, a lista das formas; com ele, a conta inteira; com sim, abre a obra
  python3 forja_alta.py cresce IID herda guardar|tomar   a peça que veio de um morto
Na bancada: `oficio.py escolhe OBRA a|b|pressa` (a pressa só onde a tela a oferece) · `oficio.py falha [OID|IID] [ATO]` · `oficio.py jeito MATERIAL "NOME" [bens=X,Y]`
"""
import sys, math, copy

import ganchos as G
import tabelas_forja_alta as TF
import tabelas_essencias as TE

try: import forja_saga
except ModuleNotFoundError as _e:
    if _e.name != 'forja_saga': raise
    forja_saga = None
try: import forja_outros
except ModuleNotFoundError as _e:
    if _e.name != 'forja_outros': raise
    forja_outros = None


def _E():
    import estado; return estado


# ---------- o que as três partes usam ----------
def oc(E): return (E.get('mundo') or {}).get('oculto') or {}
def poe(k, v): return ['mundo', 'oculto', k, 'poe', v]
def pm(E, iid): return copy.deepcopy(oc(E).get('peca/' + iid) or {})
def _dia(E): return E['relogio']['dia']
def _I(E): return E['itens']['itens']


def do_ja(E, ja, cam, padrao):
    """o valor de `cam` ('peca/i0001.atos', 'falha/o0003') já com os efeitos do mesmo evento"""
    for f in reversed(list(ja)):
        if f[:3] == ['mundo', 'oculto', cam] and f[3] == 'poe': return copy.deepcopy(f[4])
    k, _, s = cam.partition('.'); v = oc(E).get(k)
    if s: v = (v or {}).get(s)
    return copy.deepcopy(v) if v is not None else copy.deepcopy(padrao)


def ap_mole(E, tipo, ef, onde=None, quem=(), texto=''):
    """aplica na virada sem derrubar o dia; o que caiu conta em ap_mole.caiu (a prova exige 0)"""
    if not ef: return False
    try: _E().aplica(E, tipo, ef, onde=onde, quem=list(quem), texto=texto); return True
    except SystemExit as x: ap_mole.caiu += 1; ap_mole.porque = str(x); return False


ap_mole.caiu = 0; ap_mole.porque = None


def opostos(a, b): return bool(a and b) and TE.OPOSTA.get(a) == b
def familia(ess): return TE.DA_FAMILIA.get(ess)


def ensina_pg(E, pid, cap, k, t):
    import caderno; return caderno.aprende(E, pid, f"{cap}/{str(k).replace('.', '-')}", t)


def tem(w_ou_it, fogo):
    x = w_ou_it or {}; return (x.get('mitica') or {}).get('fogo') == fogo or x.get('fa_fogo') == fogo


def panela(E, pid):
    """a brasa que a pessoa carrega (marca.ativas.brasa), se ainda vive"""
    b = (((E['gente'].get(pid) or {}).get('marca') or {}).get('ativas') or {}).get('brasa')
    return dict(b) if isinstance(b, dict) and b.get('ate', -1) >= _dia(E) else None


def acende_ef(E, pid, fogo, dias, ja=()):
    """a panela: grava marca.ativas inteira (uma brasa por pessoa)"""
    a = copy.deepcopy(((E['gente'][pid].get('marca') or {}).get('ativas')) or {})
    for f in ja:
        if f[:3] == ['pessoa', pid, 'marca.ativas'] and f[3] == 'poe': a = copy.deepcopy(f[4] or {})
    b = a.get('brasa') if isinstance(a.get('brasa'), dict) else {}
    a['brasa'] = dict(b, fogo=fogo, ate=_dia(E) + int(dias))
    return [['pessoa', pid, 'marca.ativas', 'poe', a]]


def oo_remata(E, o, fecha=False):
    """a obra do tipo `outro` fecha: a saga ou um dos outros ofícios"""
    if o.get('oo') == 'reforja': return _remata_reforja(E, o)
    m = forja_saga if o.get('oo') == 'saga' else forja_outros
    if m is None: sys.exit('esta obra não tem quem a remate: nada mudou')
    return m.remata(E, o, fecha)


def fala_do_golpe(S, f, w):
    fn = getattr(forja_outros, 'do_golpe', None); return fn(S, f, w) if fn else None


def _outra(m, nome, *a, padrao=None):
    fn = getattr(m, nome, None); return fn(*a) if fn else padrao


def _grande(t): return t[:1].upper() + t[1:]      # só a primeira letra: o nome próprio e a categoria ficam como são


# ---------- as duas portas ----------
def parcela(E, cat, peca, w=None):
    """(parcela da MATÉRIA, parcela do NÚCLEO) desta obra: a matéria de nome, da Rara para cima, vale a soma inteira"""
    import tabelas_oficio as O, tabelas_materiais as TM
    m = O.VALOR_MATERIA[min(cat, len(O.VALOR_MATERIA) - 1)]; n = O.VALOR_NUCLEO.get(cat, 0) if not w or w.get('nucleo') is None else w['nucleo']
    if cat >= 3 and G.vale(E) and (peca or {}).get('materia_de') in TM.MATERIAL: return TF.VALOR_NOME[min(cat, 5)], 0
    return m, n


def do_fogo(peca): return bool((peca or {}).get('nucleo')) and ((peca or {}).get('assenta') or 'no-fogo') == 'no-fogo'


def _livres(E, pid):
    presos = {o.get('nucleo') for o in E['itens'].get('obras', {}).values()}
    return [(i, x) for i, x in _I(E).items() if x.get('tipo') == 'nucleo' and x.get('dono') == pid and i not in presos]


def _tem_diz(E, pid, cat, min_nuc=None):      # (variedade)
    """o que ele leva que abre uma obra desta categoria, pelos nomes que ele conhece"""
    import tabelas_materiais as TM
    p = E['gente'][pid]; L = []
    for k, n in (p.get('carga') or {}).items():
        nm, _, c = k.partition(':')
        if nm in TM.MATERIAL and n and c == str(cat): L.append(f"{n} de {_E().nome_bem(k, p)}")
    L += [f"{x['nome']} ({i})" for i, x in _livres(E, pid) if cat_hoje(E, i) >= (min_nuc or max(3, cat - 1))]
    return ', '.join(L) if L else 'nada disso'


def _jeito_pede_com(E, pid, d, op):
    """o jeito dito na linha de comando (materia= e trato=) pede uma pessoa? Lê-se do que se disse: a peça ainda não o tem"""
    import materiais
    if not op.get('materia') or not op.get('trato'): return False
    n = materiais._bem(E, pid, op['materia'], levar=False)
    return bool(materiais._tr(dict(d, materia_de=n, trato=materiais._que_lado(materiais.MAT[n], op['trato'])))[0].get('com'))


def na_peca(E, pid, peca, op):
    """(oficio.main) o que se disse na linha de comando entra na peça da obra: nucleo=, assenta=, com=, tipo=, trato=meu, troca="""
    if not G.vale(E): return peca
    import materiais
    d = dict(peca); op2 = dict(op); meu = op2.get('trato') == 'meu'
    if meu:
        n = materiais._bem(E, pid, op2.get('materia', ''), levar=False) if op2.get('materia') else sys.exit('trato=meu pede materia=NOME. Nada mudou.')
        pg = materiais.pagina(E['gente'][pid], f'jeito/{n}')
        if not pg or not pg.get('meu'): sys.exit('ele ainda não escreveu um jeito próprio desta matéria (`oficio.py jeito MATERIAL "NOME"`). Nada mudou.')
        d['meu'] = copy.deepcopy(pg['meu'])
    if 'nucleo' in op:
        it = _I(E).get(op['nucleo'])
        if not it or it.get('tipo') != 'nucleo' or it.get('dono') != pid: sys.exit(f"nucleo= pede o id de um núcleo na sua mão (veio \"{op['nucleo']}\"). Nada mudou.")
        d['nucleo'] = op['nucleo']
    if 'assenta' in op:
        a = op['assenta'].replace('_', '-')
        if a not in TF.ASSENTA: sys.exit(f"assenta= pede {', '.join(TF.ASSENTA)} (veio \"{op['assenta']}\"). Nada mudou.")
        if 'nucleo' not in op: sys.exit('assenta= é do núcleo: diga também nucleo=ID. Nada mudou.')
        d['assenta'] = a
        if a == 'na-mao':
            q = op.get('com')
            if q not in E['gente']: sys.exit('assenta=na-mao pede com=ID de quem vai segurar o núcleo' + (f' (veio "{q}")' if q else '') + f'. Aqui: {_quem_aceita(E, pid)}. Nada mudou.')
            d['com_nucleo'] = q
            if not _jeito_pede_com(E, pid, d, op2): op2.pop('com', None)      # o jeito da matéria também pede alguém: é a mesma pessoa, e o com= vale para os dois
    if 'troca' in op:
        if op['troca'] not in ('materia', 'nucleo'): sys.exit(f"troca= pede materia ou nucleo: o que a peça reforçada já tem e deixa ir (veio \"{op['troca']}\"). Nada mudou.")
        if 'reforca' not in op: sys.exit('troca= é do reforço: diga também reforca=ITEM. Nada mudou.')
        d['troca'] = op['troca']
    for k in ('nucleo', 'assenta', 'troca'): op2.pop(k, None)
    return materiais.na_peca(E, pid, d, op2)


def obra_na_peca(E, iid, fora=None):
    """a obra aberta que já mexe nesta peça (ajuste, gravação, reforço, reforja, o que se faz nela), ou None: uma peça só vai a uma obra de cada vez"""
    return next((k for k, o in (E['itens'].get('obras') or {}).items() if k != fora and iid and iid in (o.get('item'), o.get('reforca'))), None)


def ocupada_diz(E, iid, oid):
    o = E['itens']['obras'][oid]; onde = ('está quebrada no fogo, na obra' if o.get('oo') == 'reforja' else 'já está num reforço, na obra' if o.get('reforca') == iid else
                                          'já está num ajuste, na obra' if o.get('tipo') == 'ajustar' else 'já está numa gravação, na obra' if o.get('tipo') == 'gravar' else 'já está na obra')
    return f"{(_I(E).get(iid) or {}).get('nome', iid)} {onde} {oid} (`oficio.py continua {oid}`, ou `oficio.py larga {oid}`): uma peça só vai a uma obra de cada vez. Nada mudou."


def ocupada_nao(E, iid, fora=None):
    """por que esta peça não vai a uma obra agora, ou None: já está noutra obra, ou na bancada de outro (a encomenda). Toda obra que mexe numa peça pronta pergunta aqui"""
    if not iid or not G.vale(E): return None
    if (k := obra_na_peca(E, iid, fora)): return ocupada_diz(E, iid, k)
    q = pm(E, iid).get('com')
    return f"{(_I(E).get(iid) or {}).get('nome', iid)} está com {(E['gente'].get(q) or {}).get('nome', 'outra pessoa')} até a entrega (`forja_alta.py manda {q} busca`, ou `desiste`): uma peça só vai a uma obra de cada vez. Nada mudou." if q else None


def cat_hoje(E, nid):
    """a categoria do núcleo para obra, como vale hoje (nucleos.cat_de: o que calou na mochila vale uma a menos)"""
    import nucleos
    return nucleos.cat_de(E, nid)


# ---------- a mão: quem segura o núcleo no último terço ----------
def _jeito(o): return o.get('assenta') or (o.get('peca') or {}).get('assenta') or 'no-fogo'
def _bloco_mao(o): return 2 * o['pede'] // 3      # os blocos que andam sem a pessoa: do seguinte em diante ela tem de estar ali


def crianca(p):
    """criança não põe a mão no ferro (a idade é a mesma do veio: terras_veios)"""
    return p.get('papel') == 'criança' or (p.get('idade') or 20) < TF.MAO_IDADE


def mao_nao(E, pid, q):
    """por que `q` não segura o núcleo desta obra hoje (ou None): o acordo dessa pessoa, crescida, presente e viva"""
    import gente
    if q == pid: return None
    p = E['gente'].get(q)
    if not p or p.get('estado') != 'vivo': return 'morreu'
    if crianca(p): return 'é criança'
    if _E().onde(E, q) != _E().onde(E, pid): return 'não está aqui'
    if gente.opiniao(E, q, pid)[0] < 0: return 'não quer segurar'
    return None


def _quem_aceita(E, pid):
    L = [f"{q['nome']} (com={k})" for k, q in sorted(E['gente'].items()) if k != pid and q.get('estado') == 'vivo' and not mao_nao(E, pid, k)]
    return (', '.join(L[:8]) + (f' e mais {len(L) - 8}' if len(L) > 8 else '') if L else 'mais ninguém') + f', ou você mesmo, com={pid}'


def _de_longe(E, o, porque):
    """a obra que está noutro lugar: a frase do `continua` (o número dela, onde está, e a saída)"""
    import oficio; return oficio._com_saida(E, o['id'], f"a obra {o['id']} está {_E().em(E, o['lugar'])}: {porque}")


def _mao_saidas(E, pid, o):
    """a obra na mão que ficou sem a mão: o que houve, e as saídas que não perdem a obra"""
    q = (o.get('peca') or {}).get('com_nucleo'); nm = (E['gente'].get(q) or {}).get('nome', 'quem ia segurar'); nao = mao_nao(E, pid, q)
    return (f"{nm} {nao}. Saídas sem perder a obra: " + ('' if nao in ('morreu', 'é criança') else 'esperar ou buscar essa pessoa; ')
            + f"outra pessoa de acordo, que passa a segurar o núcleo (`oficio.py continua {o['id']} com=ID`; aqui: {_quem_aceita(E, pid)}); "
            + f"ou passar o núcleo a frio (`oficio.py continua {o['id']} assenta=frio`: {TF.ASSENTA['frio']['defeito']})")


def muda_mao(E, pid, oid, op):
    """(oficio.main) `continua OBRA com=ID` ou `assenta=frio`: a obra na mão que perdeu a mão ganha outra, ou passa a frio. -> o que houve"""
    import oficio
    if not G.vale(E): sys.exit('nada disso aqui. Nada mudou.')
    p = oficio_vivo(E, pid); o = oficio._obra(E, pid, oid); oid = o['id']; pc = dict(o.get('peca') or {})
    if _jeito(o) != 'na-mao': sys.exit(f"com= e assenta= só mudam na obra com o núcleo na mão de alguém: a obra {oid} não é. Nada mudou.")
    if p['lugar'] != o['lugar']: sys.exit(_de_longe(E, o, 'é lá que se muda a mão'))
    velho = pc.get('com_nucleo'); nm = (E['gente'].get(velho) or {}).get('nome', 'quem ia segurar'); nao = mao_nao(E, pid, velho)
    if not nao: sys.exit(f"{nm} está aqui e de acordo: a mão do núcleo não muda. Nada mudou.")
    if 'assenta' in op:
        if op['assenta'] != 'frio' or 'com' in op: sys.exit('no meio da obra só se passa a frio (assenta=frio), ou se troca a mão (com=ID), um de cada vez. Nada mudou.')
        pc.pop('com_nucleo', None); pc['assenta'] = 'frio'; ef = [['obra', oid, 'peca', 'poe', pc], ['obra', oid, 'assenta', 'poe', 'frio']]
        txt = f"{nm} {nao}: o núcleo passa a entrar a frio. {_grande(TF.ASSENTA['frio']['regra'])}; {TF.ASSENTA['frio']['defeito']}."
    else:
        q = op.get('com')
        if q not in E['gente']: sys.exit(f"com= pede o id de uma pessoa (aqui: {_quem_aceita(E, pid)}). Nada mudou.")
        if x := mao_nao(E, pid, q): sys.exit(f"{E['gente'][q]['nome']} {x}: não serve de mão (aqui: {_quem_aceita(E, pid)}). Nada mudou.")
        pc['com_nucleo'] = q; ef = [['obra', oid, 'peca', 'poe', pc]]
        txt = f"{nm} {nao}: quem segura o núcleo agora é {E['gente'][q]['nome']}; a peça continua sua. {_grande(TF.ASSENTA['na-mao']['defeito'])}."
    _E().aplica(E, oficio.evento_de(o['oficio']), ef, onde=o['lugar'], quem=[pid], texto=f"a obra {oid} muda a mão do núcleo")
    return txt


# ---------- os três jeitos, em número, antes de o núcleo entrar ----------
def jeitos_diz(E, pid, o):
    """o que cada jeito de assentar dá, cobra, e a chance de perder o núcleo nesta obra, hoje"""
    import oficio, nucleos, tabelas_nucleos as TN
    pc = dict(o.get('peca') or {}); nid = o.get('nucleo') or pc.get('nucleo')
    if nid not in _I(E): return []
    cat = o['cat']; nc = max(3, min(7, min(_I(E)[nid]['cat'], cat))); dias = TN.PRAZO[nc]; rv = reforco(E, o) if o.get('reforca') else None
    quer = rv['cat'] + 1 if rv else 3; baixo = f"o reforço não pegar" if rv else 'a peça sair abaixo da Épica'; nome = bool(pc.get('materia_de'))
    L = [f"O NÚCLEO ({_I(E)[nid]['nome']}), três jeitos de assentar (assenta=; hoje e aqui):"]
    for j in ('no-fogo', 'frio', 'na-mao'):
        some, volta, abaixo = _sorte_nucleo(E, pid, o, j)
        prazo = max(TN.PRAZO_MIN, round(dias * TN.ASSENTA.get(j, 1)))
        if j == 'no-fogo':
            L.append(f"  no-fogo: dá: ele se funde; é o único jeito que " + ('deixa a peça passar da categoria da obra' if nome else 'abre a obra sem matéria de nome') + f". Cobra: o destino da obra é o dele. Prazo da vontade: {prazo} dias. Chance de perder o núcleo: {100 * some:.0f}%"
                     + (f" (e {100 * volta:.0f}% de ele voltar à mão em fúria, saindo abaixo da Épica)" if nome and not rv else ''))
            continue
        trava = '' if nome else ' Só com matéria de nome (materia=NOME).'
        if j == 'frio':
            L.append(f"  frio: dá: se {baixo} ({100 * abaixo:.0f}%), ele volta inteiro à sua mão. Cobra: {TF.ASSENTA[j]['defeito']}; a peça não passa da categoria da obra. Prazo da vontade: {prazo} dias. Chance de perder o núcleo: 0%.{trava}")
        else:
            L.append(f"  na-mao (com=ID de quem segura o núcleo, de acordo; a peça continua sua): dá: prazo da vontade em dobro, {prazo} dias, e o núcleo não se perde. Cobra: essa pessoa presente e viva no último terço; a peça não passa da categoria; "
                     f"se {baixo} ({100 * abaixo:.0f}%), ferida grave nos braços dela, e o núcleo volta em fúria. Chance de perder o núcleo: 0%.{trava}")
    return L


def conta_passar(E, pid, o):
    """a conta do teste de passar do foco e do amuleto: a mão, a receita própria, e um quarto do que o jeito da matéria soma (até +3). A MESMA na tela e no dado"""
    import oficio, bancada, materiais
    pc = o.get('peca') or {}; p = E['gente'][pid]; c = bancada.soma_receita(p, oficio.conta(E, pid, o['cat'], o['oficio'], o.get('lugar')), pc.get('tipo'), pc.get('forma'))
    if G.vale(E) and materiais._tem(dict(o, tipo='forjar')) and (n := max(-3, min(3, int(materiais.soma_do_trato(E, pid, o) / 4)))):
        c['mais'] += n; c['soma'] += n; c['jeito'] = n; c['acerta'], c['pouco'], c['perde'] = oficio.chances(c['soma'], c['contra'], folga=c.get('folga', 0))
    return c


def _chances(E, pid, o, d):
    """{categoria em que a peça `d` sai desta obra (None: perde-se): chance}, hoje e aqui: a Lei do Valor na forja e no couro, o teste de passar no foco e no amuleto"""
    import oficio, tabelas_oficio as O
    of = o.get('oficio') or oficio.oficio_de(d); cat = o['cat']
    if of in O.VALOR_OFICIOS: return oficio.valor(E, pid, cat, of, o.get('lugar'), o.get('quarto') or 'acaso', o.get('capricho'), d, o.get('un'))['chances']
    c = conta_passar(E, pid, dict(o, peca=d, oficio=of)); fc = -1 if c.get('ferramenta_cat') is None else c['ferramenta_cat']; ate = lambda m: oficio.chance_de(c['contra'] - c['soma'] + m)      # a chance de passar por `m` ou mais
    acima = ate(O.ACIMA_MARGEM) if oficio.passa_acima(E, o, d, fc) else 0; ok = ate(0); por = 1 if fc >= O.NADA_SE_PERDE else ate(1 - (O.POR_POUCO_RARA if fc >= 2 else O.POR_POUCO))
    return {**({cat + 1: acima} if acima else {}), cat: ok - acima, cat - 1: por - ok, None: 1 - por}


def risco_diz(E, pid, o):
    """o que se arrisca na obra de um teste só (o foco, o amuleto, a leva, a gravação, a runa) da Épica para cima, em número, com o que se perde pelo nome: a mesma conta do `pede` e do `conta`. [linhas]"""
    import oficio, tabelas_oficio as O
    if not G.vale(E) or o.get('oo') or o.get('dados') or o.get('cat', 0) < 3 or o.get('oficio') in O.VALOR_OFICIOS or o.get('tipo') not in ('forjar', 'leva', 'gravar'): return []
    nid = o.get('nucleo') or (o.get('peca') or {}).get('nucleo'); vai = _gasta_diz(E, dict(o, nucleo=nid, assenta=o.get('assenta') or (o.get('peca') or {}).get('assenta'))); f = lambda x: f'{100 * x:.0f}%'
    import tabelas_materiais as TM
    if not o.get('id') and not nid and not any(TM.MATERIAL.get(k.partition(':')[0], {}).get('cat', 0) >= 3 for k in o.get('materia') or {}): vai += (', e ' if vai else '') + 'o que abrir a porta (a matéria de nome ou o núcleo)'      # quem só pergunta, e ainda não disse com que paga
    if o['tipo'] == 'forjar':
        ch = _chances(E, pid, o, o['peca']); cat = o['cat']
        L = [] if o.get('reforca') else [      # o reforço tem a linha dele
            f"Hoje: sai {_cat(cat, True)}{' ou acima' if ch.get(cat + 1) else ''} {f(sum(v for k, v in ch.items() if k is not None and k >= cat))} · sai {_cat(cat - 1, True)} {f(ch[cat - 1])} · perde-se {f(ch[None])}, e com ela {vai}."]
    elif o['tipo'] == 'leva':
        import alquimia; L = [f"Hoje: {alquimia.risco(E, pid, o)}. Se a leva se perde, vai junto {vai}."]
    else:
        import encanto; L = [f"Hoje: {encanto.risco(E, pid, o)}. Se falha por {O.POR_POUCO if not o.get('runa') else 1} ou mais, some {vai}."]
    if o.get('id') and not o.get('blocos') and (o.get('materia') or nid): L.append(f"Antes do primeiro bloco, `oficio.py larga {o['id']}` devolve a matéria{' e o núcleo' if nid else ''}; depois, a matéria não volta." if o.get('materia') else f"Antes do primeiro bloco, `oficio.py larga {o['id']}` devolve o núcleo.")      # (variedade)
    return L


def abre_parada(E, o, blocos):
    """quantos blocos a obra que se abre trabalha no mesmo comando: a de um teste só, da Épica para cima, sem blocos= dito, só abre: a tela diz a chance e o que se perde antes do primeiro bloco"""
    return 0 if blocos is None and risco_diz(E, o['quem'], o) else blocos


def _sorte_nucleo(E, pid, o, j):
    """(a chance de o núcleo se perder, a de ele voltar à mão em fúria, a de a peça sair abaixo da Épica ou o reforço não pegar), hoje e aqui, neste jeito. O `pede`, a abertura e o `ver` leem daqui"""
    pc = o.get('peca') or {}; nid = o.get('nucleo') or pc.get('nucleo'); rv = reforco(E, o) if o.get('reforca') else None; quer = rv['cat'] + 1 if rv else 3
    d = pc if not o.get('previa') and j == _jeito(o) else dict(pc, assenta=j, nucleo=nid)      # a obra aberta: a peça dela mesma, para a conta ser a da obra (os apuros já respondidos)
    if j == 'na-mao' and d is not pc: d.setdefault('com_nucleo', pid)
    ch = _chances(E, pid, o, d)
    perde = sum(v for k, v in ch.items() if k is None); abaixo = sum(v for k, v in ch.items() if k is None or k < quer)
    if j == 'frio': return 0, 0, abaixo
    if j == 'na-mao': return 0, abaixo, abaixo
    return (perde, max(0, abaixo - perde), abaixo) if pc.get('materia_de') and not o.get('reforca') else (abaixo, 0, abaixo)


def jeito_linha(E, pid, o):
    """como o núcleo entra nesta obra aberta, o que isso arrisca hoje, em número, e se ainda dá para escolher outro jeito: a mesma linha ao abrir, em `oficio.py ver` e em `forja_alta.py ver`"""
    pc = o.get('peca') or {}; nid = o.get('nucleo')
    if nid not in _I(E) or o.get('previa') or o.get('dados') or not _de_porta(o): return []
    j = _jeito(o); d = TF.ASSENTA[j]; nm = _I(E)[nid]['nome']; some, volta, abaixo = _sorte_nucleo(E, pid, o, j); f = lambda x: f'{100 * x:.0f}%'
    baixo = 'o reforço não pegar' if o.get('reforca') else 'a peça se perder ou sair abaixo da Épica'
    L = [f"{nm} entra {d['nome']}: {d['regra']}. O preço: {d['defeito']}. Hoje: chance de perder o núcleo, {f(some)}"
         + (f'; de ele voltar à mão em fúria, saindo a peça abaixo da Épica, {f(volta)}' if j == 'no-fogo' and pc.get('materia_de') and not o.get('reforca') else '' if j == 'no-fogo' else f'; de {baixo}, {f(abaixo)}') + '.']
    if j == 'na-mao' and o.get('pede'):
        q = pc.get('com_nucleo'); L.append(f"Do bloco {_bloco_mao(o) + 1} de {o['pede']} em diante, {(E['gente'].get(q) or {}).get('nome', 'quem segura')} tem de estar aqui." + (' Agora: ' + _mao_saidas(E, pid, o) + '.' if mao_nao(E, pid, q) else ''))
    outros = '|'.join(x for x in TF.ASSENTA if x != j)
    if not o.get('blocos'): L.append(f"Outros jeitos: assenta={outros}" + (' (só com matéria de nome, materia=NOME)' if j == 'no-fogo' and not pc.get('materia_de') else '') + f". Só se escolhe ao abrir: `oficio.py larga {o['id']}` antes do primeiro bloco devolve a matéria e o núcleo.")
    return L


def porta_nao(E, pid, cat, materia=None, nid=None, solta=False):
    """A PORTA das obras da Épica à Lendária, uma só para todo ofício (a peça de forja e de couro, a ferramenta, o foco, o amuleto, a leva, a gravação, a runa): matéria de nome DA CATEGORIA, ou um núcleo
    da categoria. Na Mítica, só o núcleo. O porquê de não abrir, ou None. `solta`: a unidade que entra na leva e na gravação (a da peça, quem confere a categoria é materiais._nao_pode, que não a conta a quem não a sabe)"""
    if not G.vale(E) or cat < 3: return None
    if cat >= 6: return None if nid and (nid not in _I(E) or cat_hoje(E, nid) >= cat) else f"obra {_cat(cat, True)} só abre com um núcleo {_cat(cat)} (nucleo=ID): matéria de nome nenhuma o substitui. Você tem: {_tem_diz(E, pid, cat, cat)}"
    if materia and not solta: return None
    if materia:
        import materiais
        k = materiais.chave(materia)
        return None if materiais.MAT[materia]['cat'] == cat and (E['gente'][pid].get('carga') or {}).get(k, 0) >= 1 else f"pede 1 de matéria de nome {_cat(cat, True)} na carga, ou um núcleo {_cat(cat)}. Você tem: {_tem_diz(E, pid, cat)}"
    como = 'nucleo=NOME da matéria' if solta else 'materia=NOME'
    if not nid: return f"obra {_cat(cat, True)} pede matéria de nome da categoria ({como}), ou um núcleo" + (f' {_cat(cat)}' if solta else '') + f" (nucleo=ID). Você tem: {_tem_diz(E, pid, cat, cat if solta else None)}"
    if nid in _I(E) and cat_hoje(E, nid) < cat: return 'um núcleo menor que a obra (ou que calou na mochila, e vale um degrau abaixo) ' + (f'não a abre: ela pede um núcleo {_cat(cat)}, ou 1 de matéria de nome da categoria ({como})' if solta else 'só entra por cima de uma matéria de nome da categoria') + f". Você tem: {_tem_diz(E, pid, cat, cat if solta else None)}"
    return None


def essencia_alta(E, pid, cat, dito, elixir=False):
    """a leva e a gravação de Épica para cima: um núcleo, ou 1 de matéria de nome da categoria. -> (nid ou None, {a matéria de nome: 1}): quem chama soma-a à matéria da obra, e daí ela sai da carga, é dita
    ao abrir e ao perder, e volta se a obra se larga sem um bloco"""
    import oficio, materiais, tabelas_oficio as O
    it = _I(E).get(dito) if dito else None
    if elixir and G.vale(E) and cat == 3 and it is not None and it.get('tipo') == 'nucleo' and it['cat'] == 3 and cat_hoje(E, dito) < 3:      # o Épico que calou: já não serve a obra, e ainda faz o elixir Épico
        if it.get('dono') != pid or any(o.get('nucleo') == dito for o in E['itens'].get('obras', {}).values()): sys.exit(f"{it['nome']} não está livre na sua mão. Nada mudou.")
        return dito, {}
    if not G.vale(E): return oficio._nucleo(E, pid, cat, dito), {}
    if it is not None and it.get('tipo') == 'nucleo':
        nid = oficio._nucleo(E, pid, cat, dito)
        if nao := porta_nao(E, pid, cat, None, nid, solta=True): sys.exit(nao + '. Nada mudou.')
        return nid, {}
    n = materiais._bem(E, pid, dito) if dito else None
    if nao := porta_nao(E, pid, cat, n, None, solta=True): sys.exit(nao + '. Nada mudou.')
    return None, {materiais.chave(n): 1}


def essencia_diz(E, cat):
    """a porta do Épico para cima, como a conta de antes a diz (alquimia.pede, a conta da gravação); sem o marco, o núcleo de sempre"""
    import tabelas as T
    return f'um núcleo {T.CATS[cat]}' + (f' (`nucleo=ID`), ou 1 de matéria de nome {_cat(cat, True)} (`nucleo=NOME`)' if G.vale(E) else '')


@G.em('obra.recusa', 41)
def _recusa_mitica(E, pid, o):
    if o.get('tipo') != 'conserto' or o.get('cat') != 6: return None
    if o.get('pago'): return 'nenhuma oficina conserta uma peça mítica: é a mão de quem a tem, com o fogo de onde ela veio'
    r = _outra(forja_saga, 'pode_consertar', E, pid, _I(E).get(o.get('item')))
    return r if isinstance(r, str) else 'ela pede o fogo de onde veio' if r is False else None


def _de_porta(o): return o.get('tipo') == 'forjar' and not o.get('oo')      # toda peça que nasce de uma obra, de qualquer ofício


def _forja(E, o):
    """a obra de quatro partes (a forja e o couro): a que pergunta, e em que o bicho do núcleo mexe. A porta é de todas: `_de_porta`"""
    import tabelas_oficio as O
    return o.get('tipo') == 'forjar' and not o.get('oo') and o.get('oficio') in O.VALOR_OFICIOS


@G.em('obra.recusa', 40)
def _recusa(E, pid, o):
    pega = o.get('item') or o.get('iid') or o.get('reforca')
    if o.get('reforca') and not o.get('id') and (rv := reforco(E, o)) and (nao := reforco_nao(E, pid, o, rv)): return nao
    if o.get('reforca') and o.get('id') and not o.get('dados') and not reforco(E, o): return f"{o.get('reforca_nome') or 'a peça do reforço'} mudou de mão ou saiu do Livro: o reforço já não pega, e a obra não anda (`oficio.py larga {o['id']}`)"
    if o.get('reforca') and pm(E, o['reforca']).get('partida'): return f"{_I(E)[o['reforca']]['nome']} se partiu para sempre: não se reforça" + (f" (`oficio.py larga {o['id']}`)" if o.get('id') else '')
    if pega and na_forja(E, pega) not in (None, o.get('id')): return f"{(_I(E).get(pega) or {}).get('nome', 'ela')} está quebrada no fogo, na obra {na_forja(E, pega)}"
    if o.get('oo') == 'reforja' and o.get('id') and (_I(E).get(pega) or {}).get('dono') != pid: return f"a peça desta obra mudou de mão ou saiu do Livro: a obra não anda (`oficio.py larga {o['id']}`)"
    if o.get('oo') == 'reforja' and o.get('id') and (nao := _guia_nao(E, pid, o)): return nao
    if o.get('tipo') in ('conserto', 'ajustar'):
        it = _I(E).get(o.get('item') or o.get('iid')) if o.get('item') or o.get('iid') else None
        if it and pm(E, it['id']).get('partida'): return f"{it['nome']} se partiu para sempre: não se conserta, só se derrete"
        if it and (q := pm(E, it['id']).get('com')) and q != pid: return f"{it['nome']} está com {(E['gente'].get(q) or {}).get('nome', 'outra pessoa')} até a entrega"
        return None
    if o.get('tipo') != 'forjar' or o.get('oo'): return None
    pc = o.get('peca') or {}; cat = o.get('cat', 0); hoje = _dia(E); lid = o.get('lugar')
    if o.get('apuro'): return f"a obra pergunta, e espera a sua resposta: `oficio.py escolhe {o.get('id')} {_letras(o)}`"
    if o.get('espera_ate') and o['espera_ate'] > hoje: return f"a peça descansa até o Dia {o['espera_ate']}: não anda antes"
    for f in oc(E).values():
        if not isinstance(f, dict) or f.get('k') != 'bigorna' or f.get('lid') != lid or f.get('ate', 0) < hoje: continue
        import tabelas_materiais as TM
        e = (TM.MATERIAL.get(pc.get('materia_de')) or {}).get('essencia')
        if opostos(e, f.get('ess')): return f"a bigorna daqui lembra outra essência, e não trabalha esta, até o Dia {f['ate']} (ou o rito de limpar: `oficio.py falha`)"
    nid = o.get('nucleo') or pc.get('nucleo')
    j = _jeito(o)
    if nid and not o.get('id') and j != 'no-fogo' and not pc.get('materia_de'): return f"a frio e na mão o núcleo só entra por cima de uma matéria de nome da categoria (materia=NOME): sem ela, só no fogo (assenta=no-fogo, ou sem assenta=). Você tem: {_tem_diz(E, pid, cat)}"
    if j == 'na-mao':
        q = pc.get('com_nucleo')
        if not o.get('id') and (x := mao_nao(E, pid, q)): return f"na mão pede o acordo de quem vai segurar o núcleo, aqui e de corpo presente: {(E['gente'].get(q) or {}).get('nome', q)} {x} (aqui: {_quem_aceita(E, pid)})"
        if o.get('id') and o.get('blocos', 0) >= _bloco_mao(o) and mao_nao(E, pid, q): return f"do bloco {_bloco_mao(o) + 1} de {o['pede']} em diante a obra pede a mão de quem segura o núcleo, e " + _mao_saidas(E, pid, o)
    if not o.get('id') and not o.get('sem_nucleo') and (nid or not o.get('previa')) and (nao := porta_nao(E, pid, cat, pc.get('materia_de'), nid)): return nao      # a que só pergunta, sem nada dito, lê as duas portas em _mostra_obra
    if nid and not o.get('id') and str(pc.get('liga') or '') in ('casa-vizinha', 'casa-distante', 'casa-oposta'): return 'duas vozes e um bicho não cabem num ferro só: ou o núcleo, ou a alma'
    return None


def _cat(c, f=False):
    """o nome da categoria; `f`: o que concorda com a obra, a peça, a matéria"""
    import tabelas as T, itens; return (itens.FEM if f else T.CATS)[c]


@G.em('obra.valor', 1)
def _base(c, E, pid, o):
    x = next((y for y in c['partes'] if y['parte'] == 'processo'), None)
    if not x: return c
    c['fa_base'] = len(x['mais']); pc = o.get('peca') or {}
    if o.get('cat', 0) >= 3 and pc.get('materia_de') and not do_fogo(pc): c['teto'] = min(c['teto'], o['cat'])      # acima do ferro pede núcleo no fogo
    return c


def somas(E, o):
    """o que os apuros já respondidos põem no Processo: [(nome, n)]"""
    out = []
    for k, letra in o.get('apuros') or []:
        if k == '-': continue
        if letra == 'pressa': out.append(('a pressa', TF.PRESSA)); continue
        a = TF.APUROS.get(k)
        if not a: continue
        ganho = a[letra][2]; n = ganho.get('soma') or 0
        if ganho.get('escolhe') and o.get('fa_palpite') is not None: n = o['fa_palpite']      # a conta da tela: o que a marca pode dar, nunca o que ela já sorteou
        elif ganho.get('escolhe'):
            r = _E().sorte_fixa(E, f"forja_alta|pancada|{o.get('id')}").random(); ac = 0
            for p, v in ganho['escolhe']:
                ac += p; n = v
                if r < ac: break
        if n: out.append(('a resposta à obra' if len(a['diz']) else k, n))
    return out


@G.em('obra.valor', 55)
def _apuros(c, E, pid, o):
    import oficio
    for nome, n in somas(E, o): oficio.na_parte(c, 'processo', nome, n)
    if o.get('fecha_ja'):
        c['teto'] = max(0, c['teto'] - 1); oficio.na_parte(c, 'materia', 'saiu do fogo antes', -TF.DEGRAU)
    if any(f.get('k') == 'clarao' and f.get('lid') == o.get('lugar') and f.get('ate', 0) >= _dia(E) for f in oc(E).values() if isinstance(f, dict)):
        oficio.na_parte(c, 'processo', 'o telhado da oficina caiu', -1)
    return c


@G.em('obra.valor', 90)
def _corte(c, E, pid, o):
    import oficio
    x = next((y for y in c['partes'] if y['parte'] == 'processo'), None)
    if not x or 'fa_base' not in c: return c
    L = x['mais'][c.pop('fa_base'):]
    s = sum(n for k, n in L if k not in TF.FORA); a, b = TE.PROCESSO_TETO; q = max(a, min(b, s)) - s; c['fa_extra'] = s + q
    if q: oficio.na_parte(c, 'processo', 'mais fogo não ajuda: já está no ponto' if q < 0 else 'pior que isto não fica', q)
    return c


@G.em('obra.pesos', 40)
def _pesos(pesos, E, o, it):
    import tabelas_efeitos as TEF
    if not o: return pesos      # o ferreiro do mundo forja sem obra registrada
    f = next((f for f in oc(E).values() if isinstance(f, dict) and f.get('k') == 'bigorna' and f.get('lid') == o.get('lugar') and f.get('ate', 0) >= _dia(E)), None)
    if not f: return pesos
    for k in pesos:
        e = (TEF.EFEITOS.get(k) or {}).get('ess')
        if e == f.get('ess'): pesos[k] *= 2
        elif opostos(e, f.get('ess')): pesos[k] = 0
    return pesos


# ---------- a obra que para ----------
def saidas(k):
    """as respostas que esta pergunta aceita: onde uma saída já é de graça e não piora nada, seguir sem olhar não se oferece"""
    return ('a', 'b') if (TF.APUROS.get(k) or {}).get('sem_pressa') else ('a', 'b', 'pressa')


def _da_pressa(k):
    """o que seguir sem olhar deixa além do Processo: nada; só onde não ouvir já é dizer não (`nega`), o que a saída `b` deixa"""
    d = TF.APUROS.get(k) or {}; return d['b'][2] if d.get('nega') else {}


def _letras(o): return '|'.join(saidas((o.get('apuro') or {}).get('k')))


def _jornada(E, q, cat):
    """o dia de quem ajuda na bancada: o que o grau dele ganha por bloco, a jornada inteira, um dia por categoria acima da Rara (Épica 1, Única 2, Lendária 3)"""
    import oficio, tabelas_oficio as O, tabelas_mundo as W
    p = E['gente'].get(q) or {}
    return W.SALARIO[O.jornal_grau(oficio.mao(p, 'forja') if p else 0, p.get('grau_oficio', 'diarista'))] * W.JORNADA * max(1, cat - 2)


def marcos(o): return [m for m in dict.fromkeys(math.ceil(f * o['pede']) for f in TF.MARCOS.get(o.get('cat'), ())) if 0 < m < o['pede']]


def para(E, o):
    pc = o.get('peca') or {}
    return G.vale(E) and _forja(E, o) and o.get('cat', 0) < 6 and (o.get('cat', 0) >= 3 or bool(pc.get('materia_de') or pc.get('liga') or o.get('nucleo')))


def prox(o):
    L = marcos(o); i = len(o.get('apuros') or []); return L[i] if i < len(L) else None      # pelo que já se respondeu: o `pede` cresce no meio


def ate_marco(E, o, n):
    if not para(E, o) or o.get('fecha_ja') or o.get('apuro'): return 0 if o.get('apuro') else n
    m = prox(o); return n if m is None else max(0, min(n, m - o['blocos']))


def _vieram(E, pid):
    """a gente que já bateu à porta das obras desta pessoa: [(o que veio pedir, quem, o dia)], só o que ainda conta"""
    return [x for x in (oc(E).get('forja_alta/vieram') or {}).get(pid) or [] if _dia(E) - x[2] < TF.MESMO_ROSTO]


def _gente_para(E, pid, o, qual):
    """quem pode bater à porta desta obra: a mesma pergunta não volta em TF.MESMA_PORTA dias, nem a mesma pessoa em TF.MESMO_ROSTO"""
    lid = o['lugar']; import oficio, gente
    V = _vieram(E, pid)
    if any(q == qual and _dia(E) - d < TF.MESMA_PORTA for q, _, d in V): return []
    L = [k for k, p in E['gente'].items() if k != pid and p.get('estado') == 'vivo' and p.get('lugar') == lid and not p.get('jogador')]
    if qual == 'fregues': L = [k for k in L if E['gente'][k].get('moedas', 0) >= max(50, _preco(E, o))]
    else: L = [k for k in L if oficio.mao(E['gente'][k], o['oficio']) >= 3 and gente.opiniao(E, k, pid)[0] >= 0]
    return sorted(set(L) - {quem for _, quem, _ in V})


def _fam_da_obra(E, o):
    import tabelas_materiais as TM
    pc = o.get('peca') or {}; L = []
    r = TM.MATERIAL.get(pc.get('materia_de'))
    if r: L.append(familia(r['essencia']))
    for e in pc.get('liga_de') or []: L.append(familia(e))
    nu = _I(E).get(o.get('nucleo') or '')
    if nu:
        import nucleos
        k = (oc(E).get('nucleo/' + o['nucleo']) or {}).get('k') or nu.get('de')
        L.append(familia(nucleos.essencia_de(k)))
    return L


def _nucleo_k(E, o):
    nid = o.get('nucleo'); nu = _I(E).get(nid or '')
    if not nu: return None
    import nucleos
    r = oc(E).get('nucleo/' + nid) or {}
    k = r.get('k') or nu.get('de')
    return k if nucleos.especie_de(k) and r.get('como') != 'dado' else None


def reforco(E, o):
    """a peça que esta obra reforça, se ainda pode pegar (existe, e é de quem forja), ou None"""
    rv = _I(E).get(o.get('reforca') or '')
    return rv if rv and rv.get('dono') == o.get('quem') else None


def _quer(E, o, fecha_ja=False):
    """a categoria de que a obra precisa para valer: a dela (um degrau abaixo, se fecha já); no reforço, sempre um degrau acima da peça velha, senão nada pega"""
    if o.get('reforca'): return (reforco(E, o) or {}).get('cat', 98) + 1
    return o['cat'] - (1 if fecha_ja else 0)


def _gasta_diz(E, o): return ' e '.join(x for x in (', '.join(f"{n} de {_E().nome_bem(k, E['gente'][o['quem']])}" for k, n in (o.get('materia') or {}).items() if n), _I(E)[o['nucleo']]['nome'] if o.get('nucleo') in _I(E) and (o.get('assenta') or 'no-fogo') == 'no-fogo' else '') if x)


def cabe(E, pid, o, k, c):
    if 'fam' in c: return c['fam'] in _fam_da_obra(E, o)
    if 'gente' in c: return bool(_gente_para(E, pid, o, c['gente']))
    if 'liga' in c: return str((o.get('peca') or {}).get('liga') or '')[5:] in c['liga']
    if c.get('ultimo'):
        if o.get('reforca') and o['cat'] - 1 < _quer(E, o): return False      # um degrau abaixo não passa a peça velha: o reforço nunca pegaria
        return len(o.get('apuros') or []) == len(marcos(o)) - 1 and o['cat'] in c['cat'] and bool(o['cat'] > 3 or (o.get('peca') or {}).get('materia_de'))
    if c.get('nucleo'): return bool(_nucleo_k(E, o))
    return True


def qual(E, pid, o):
    """o apuro deste marco (ou None): com núcleo, o primeiro é ele_pede; os outros pelo peso, por sorte fixa; nenhum se repete"""
    ja = {a for a, _ in o.get('apuros') or []}
    if 'ele_pede' not in ja and not ja and _nucleo_k(E, o): return 'ele_pede'
    L = [(k, a['p']) for k, a in TF.APUROS.items() if k != 'ele_pede' and k not in ja and cabe(E, pid, o, k, a['cabe'])]
    if not L: return None
    x = _E().sorte_fixa(E, f"forja_alta|apuro|{o['id']}|{len(o.get('apuros') or [])}").random() * sum(p for _, p in L)
    for k, p in L:
        x -= p
        if x < 0: return k
    return L[-1][0]


def chegou(E, pid, oid):
    o = E['itens']['obras'].get(oid)
    if not o or not para(E, o) or o.get('apuro') or o.get('fecha_ja'): return
    ja = list(o.get('apuros') or []); n = sum(m <= o['blocos'] for m in marcos(o))
    if n <= len(ja) or o['blocos'] >= o['pede']: return
    pula = [['-', '-']] * (n - 1 - len(ja)); o = dict(o, apuros=ja + pula)      # a obra que andou sem ninguém perguntar (aberta antes da etapa, ou por mão que não é a de quem forja): só o último marco pergunta
    k = qual(E, pid, o)
    if not k:
        _E().aplica(E, 'forjar', [['obra', oid, 'apuros', 'poe', o['apuros'] + [['-', '-']]]], onde=o['lugar'], quem=[pid], texto='a obra segue'); return
    a = dict(k=k, n=o['blocos'])
    g = TF.APUROS[k]['cabe'].get('gente')
    if g:
        L = _gente_para(E, pid, o, g); a['quem'] = L[_E().sorte_fixa(E, f"forja_alta|quem|{oid}|{k}").randrange(len(L))]
        mais = [poe('forja_alta/vieram', dict(oc(E).get('forja_alta/vieram') or {}, **{pid: _vieram(E, pid) + [[g, a['quem'], _dia(E)]]}))]
    elif k == 'ele_pede' and E['gente'][pid].get('jogador'):
        import nucleos
        nk = _nucleo_k(E, o); mais = ensina_pg(E, pid, 'nuc', f'{nucleos.especie_de(nk)}@pede', f"o núcleo {nucleos.NC[nucleos.especie_de(nk)]['nome']}, na bancada, pediu: {nucleos.quer_de(nk)}")
    else: mais = []
    _E().aplica(E, 'forjar', ([['obra', oid, 'apuros', 'poe', o['apuros']]] if pula else []) + [['obra', oid, 'apuro', 'poe', a]] + mais, onde=o['lugar'], quem=[pid], texto=f"a obra {oid} para e pergunta")


def atrasada(E, pid, oid):
    """antes dos blocos: o marco que a obra já tinha passado sem perguntar (a mesma conta de `chegou`; na obra nova não há nenhum)"""
    chegou(E, pid, oid)


def _diz_apuro(E, o, a, livro=False):
    """a pergunta como vai à tela. O que o bicho pede é uma palavra (o que ele quer), nunca a regra inteira da vontade dele: essa é do caderno, por estudo (nucleos). `livro`: a página, que serve a todos"""
    d = TF.APUROS[a['k']]; q = ''
    if a['k'] == 'ele_pede':
        import nucleos
        q = 'cada um quer uma coisa' if livro else nucleos.quer_de(_nucleo_k(E, o) or '')
    return d['diz'].format(nome=(E['gente'].get(a.get('quem')) or {}).get('nome', 'Alguém'), quer=q)


def _mat_comum(E, o, n):
    """a chave da matéria comum da mesma base da obra, para completar"""
    import tabelas_materiais as TM
    r = TM.MATERIAL.get((o.get('peca') or {}).get('materia_de'))
    base = r['base'] if r else 'metal'
    k = next((k for k in o.get('materia') or {} if k.partition(':')[0] == base and k.partition(':')[0] not in TM.MATERIAL), None)
    return k or f"{base}:{min(o['cat'], 2)}"


def _custa(E, pid, o, a, letra):
    """o que a saída cobra: (dict de custo pronto, linhas em palavras, o porquê de não dar ou None)"""
    d = TF.APUROS[a['k']][letra]; c = dict(d[1]); p = E['gente'][pid]; carga = p.get('carga') or {}; bens = {}; L = []; e = _E()
    if c.pop('quer', None):
        import nucleos
        k = _nucleo_k(E, o) or ''
        sp = nucleos.especie_de(k); q = nucleos.quer_de(k) or ''
        c.update(TF.CEDE.get(sp) or TF.QUER_CUSTA.get(q) or dict(parado=4))
    if 'enterra' in c: c['prata'] = c['enterra'][o['cat']]
    if c.pop('jornada', None): c['paga'] = _jornada(E, a.get('quem'), o['cat'])
    if c.get('prata_cat'): c['prata'] = c['prata_cat'] * max(1, o['cat'] - 2)
    if c.get('blocos'): c['blocos'] = max(1, math.ceil(c['blocos'] * o['pede']))
    if c.get('comum'): k = _mat_comum(E, o, 0); bens[k] = bens.get(k, 0) + c['comum']
    if c.get('carvao_cat'): bens['carvão'] = bens.get('carvão', 0) + c['carvao_cat'] * o['cat']
    if c.get('comida'): bens['comida'] = c['comida']
    if c.get('lenha'): bens['lenha'] = c['lenha']
    if c.get('pocoes'): bens['remédio'] = c['pocoes']
    if c.get('alma'):
        al = (o.get('peca') or {}).get('alma'); import materiais
        k = materiais.chave(al) if al in materiais.MAT else _mat_comum(E, o, 0); bens[k] = bens.get(k, 0) + c['alma']
    c['bens'] = bens
    if c.get('blocos'): L.append(f"+{e.tantos(c['blocos'], 'bloco')} de obra")
    for k, n in bens.items(): L.append(f"{n} de {e.nome_bem(k, p)} (você tem {carga.get(k, 0)})")
    if c.get('prata'): L.append(f"{c['prata']} de prata" + (' (fica na terra, com a obra, e volta inteira no fim)' if 'enterra' in c else ''))
    if c.get('paga'): L.append(f"{c['paga']} de prata a {(E['gente'].get(a.get('quem')) or {}).get('nome', 'quem ajuda')}, pelo trabalho")
    if c.get('espera'): L.append(f"a peça descansa {e.tantos(c['espera'], 'dia', 'dias')}")
    if c.get('parado'): L.append(f"{e.tantos(c['parado'], 'bloco')} com a obra parada")
    if c.get('cansaco'): L.append(f"cansaço +{c['cansaco']}")
    if c.get('pv'): c['pv'] = max(1, math.ceil(e.pv_max(p) * c['pv'])); L.append(f"{c['pv']} de vida")
    if c.get('ferida'): L.append('uma ferida leve nos braços')
    if c.get('opiniao'): L.append(f"{(E['gente'].get(a.get('quem')) or {}).get('nome', 'Quem perguntou')} passa a gostar menos de você ({c['opiniao']})")
    if c.get('noticia'): L.append('a rua fica sabendo')
    falta = [f"{n - carga.get(k, 0)} de {e.nome_bem(k, p)}" for k, n in bens.items() if carga.get(k, 0) < n]
    prata = c.get('prata', 0) + c.get('paga', 0)
    if prata > p.get('moedas', 0): falta.append(f"{prata - p.get('moedas', 0)} de prata")
    if c.get('pv', 0) >= p.get('pv', 1): falta.append('vida')
    return c, L, ('falta ' + ', '.join(falta)) if falta else None


def _humor_diz(h): return 'a peça nasce ' + ('desperta, com o primeiro prazo da vontade em dobro' if h == 'desperto' else 'com o bicho em fúria: +1 uso por luta, prazo pela metade')      # o mesmo na pergunta e na resposta


def _ganha_diz(E, o, a, letra):
    g = _da_pressa(a['k']) if letra == 'pressa' else TF.APUROS[a['k']][letra][2]; L = []
    if g.get('soma'): L.append(f"{g['soma']:+d} no Processo".replace('-', '−'))
    if g.get('escolhe'): L.append(f"{g['escolhe'][0][1]:+d} no Processo em {10 * g['escolhe'][0][0]:.0f} de cada 10, {g['escolhe'][1][1]:+d} nos outros {10 * g['escolhe'][1][0]:.0f} (a marca engana)".replace('-', '−'))
    if g.get('dur'): L.append(f"{g['dur']:+.0%} de durabilidade".replace('-', '−'))
    if g.get('marca'): L.append(dict(trinca='a peça leva uma trinca calada: na primeira vez abaixo da metade, perde um quarto da durabilidade', duas_maos=f'a história leva os dois nomes: a praça paga {-TF.DUAS_MAOS:.0%} menos por ela', viram=f'a rua viu nascer: a praça paga {-TF.VIRAM:.0%} menos por ela', ninguem=f'ninguém viu nascer: a praça paga {TF.NINGUEM:.0%} mais por ela')[g['marca']])
    if g.get('dorme'): L.append(f"a essência dorme {g['dorme']} dias")
    if g.get('forro'): L.append('o defeito fica pela metade')
    if g.get('alma_dorme'): L.append(f"a alma cala {g['alma_dorme']} dias")
    if g.get('sinal'): L.append(f"sinal agora; em {g['prazo']} dias a peça tem de ser entregue a quem o deu, e a mais ninguém")
    if g.get('fecha_ja'): L.append(f'os dados caem agora: o teto da obra desce um degrau, e a matéria conta −{TF.DEGRAU}')
    if g.get('humor'): L.append(_humor_diz(g['humor']))
    return L


def _previa(E, pid, o, letra, quer=None):
    """a chance depois desta saída: a conta de oficio.valor sobre uma cópia da obra"""
    import oficio
    a = o['apuro']; o2 = dict(o, apuro=None, apuros=list(o.get('apuros') or []) + [[a['k'], letra]])
    g = TF.APUROS[a['k']][letra][2] if letra != 'pressa' else {}
    if g.get('fecha_ja'): o2['fecha_ja'] = True
    cat = o['cat']; ok = 0; quer = _quer(E, o, bool(o2.get('fecha_ja'))) if quer is None else quer
    for p_, v in g.get('escolhe') or ((1, None),):
        o3 = dict(o2, fa_palpite=v)
        E2 = dict(E, itens=dict(E['itens'], obras=dict(E['itens']['obras'], **{o['id']: o3})))
        c = oficio.valor(E2, pid, cat, o['oficio'], o['lugar'], o.get('quarto') or 'acaso', o.get('capricho'), o2['peca'], o.get('un'))
        ok += p_ * sum(q for k, q in c['chances'].items() if k is not None and k >= quer)
    return ok, c


@G.em('obra.mostra', 40)
def _mostra_obra(E, pid, o):
    L = []
    if o.get('oo') == 'reforja' and o.get('por') and G.vale(E): L.append(f"{(E['gente'].get(o['por']) or {}).get('nome', 'Quem guia')} guia a obra: {o['por_paga']} de prata a cada bloco.")
    velha = reforco(E, o) if o.get('reforca') and G.vale(E) else None; plano_ = [reforco_diz(E, pid, o, velha)] if velha else []
    if not _de_porta(o) or not G.vale(E): return L + risco_diz(E, pid, o) + plano_
    e = _E(); p = E['gente'][pid]; a = o.get('apuro')
    if o.get('previa') and (o.get('cat', 0) >= 3) and not (o.get('peca') or {}).get('materia_de') and not o.get('nucleo'):
        L.append(f"As duas portas: materia=NOME (matéria de nome {_cat(o['cat'], True)}) ou nucleo=ID (um núcleo). Você tem: {_tem_diz(E, pid, o['cat'])}.")
    if o.get('previa') and para(E, o) and marcos(dict(o, pede=max(3, o.get('pede') or _pede_de(o)))):
        n = len(marcos(dict(o, pede=max(3, o.get('pede') or _pede_de(o))))); L.append(f"Obra longa: pode parar e perguntar até {e.tantos(n, 'vez', 'vezes')} (o marco em que nada cabe passa calado). O que vai perguntar: ?")
    pc = o.get('peca') or {}; nid = o.get('nucleo')
    if o.get('previa') and (nid or pc.get('nucleo')): L += jeitos_diz(E, pid, o)
    L += jeito_linha(E, pid, o) + risco_diz(E, pid, o)
    if nid and not o.get('previa') and _forja(E, o):
        import nucleos
        sp = nucleos.especie_de(_nucleo_k(E, o) or '')
        x = TF.NA_BANCADA.get(sp) or TF.NA_BANCADA_CENA.get(sp)
        if x: L.append(f"Com o que está dentro do ferro, na oficina: {x}." + (f' {h}' if o.get('blocos', 0) < o.get('pede', 0) and (h := _hora_nao(E, o, sp)) else '') + (' A metade que espera a outra oficina não se desfaz.' if sp == 'hidra' and _duas(o) else ''))
    rv = velha
    if rv:
        q = '' if a or o.get('dados') else f" Chance de pegar, hoje: {100 * sum(x for k, x in _chances(E, pid, o, o['peca']).items() if k is not None and k > rv['cat']):.0f}%."
        L.append(f"O reforço de {rv['nome']} só pega se a peça sair {_cat(min(rv['cat'] + 1, 6), True)} ou acima. Se não, {rv['nome']} fica como está, e se gasta: {_gasta_diz(E, dict(o, nucleo=nid or pc.get('nucleo'), assenta=o.get('assenta') or pc.get('assenta')))}.{q}"); L += plano_
    chance = lambda abaixo: 'Chance de o reforço pegar' if o.get('reforca') else f"Chance de sair {_cat(o['cat'] - (1 if abaixo else 0), True)}"
    if a:
        L.append(f"A OBRA PERGUNTA (obra {o['id']}): {_diz_apuro(E, o, a)}")
        for letra in ('a', 'b'):
            d = TF.APUROS[a['k']][letra]
            if a.get('quem') and (E['gente'].get(a['quem']) or {}).get('estado') != 'vivo' and letra == 'a': L.append('  a) quem perguntou não está mais: resta ' + ' ou '.join(x for x in saidas(a['k']) if x != 'a')); continue
            c, custo, nao = _custa(E, pid, o, a, letra); ok, _ = _previa(E, pid, o, letra)
            L.append(f"  {letra}) {d[0]}. Custa: {', '.join(custo) or 'nada'}. Dá: {', '.join(_ganha_diz(E, o, a, letra)) or 'nada a mais'}. "
                     f"{chance(d[2].get('fecha_ja'))}: {100 * ok:.0f}%" + (f" (de a peça sair {_cat(o['cat'], True)}: {100 * _previa(E, pid, o, letra, o['cat'])[0]:.0f}%)" if rv and rv['cat'] + 1 < o['cat'] else '') + (f". Assim ele não pega: um degrau abaixo não passa {rv['nome']}" if rv and d[2].get('fecha_ja') and o['cat'] - 1 <= rv['cat'] else '') + (f" ({nao})" if nao else ''))
        if 'pressa' in saidas(a['k']):
            ok, _ = _previa(E, pid, o, 'pressa')
            L.append(f"  pressa) seguir sem olhar: {TF.PRESSA:+d} no Processo, ".replace('-', '−') + (f"e é dizer não: {', '.join(x)}" if (x := _ganha_diz(E, o, a, 'pressa')) else 'nada mais') + f". {'Chance de o reforço pegar' if o.get('reforca') else 'Chance'}: {100 * ok:.0f}%")
        L.append(f"Resposta: `oficio.py escolhe {o['id']} {_letras(o)}`")
    if not o.get('previa') and not o.get('dados') and (a or rv or nid):      # a chance dita acima já leva a pena do corpo: dizê-lo, e que vale o do último bloco
        import corpo; x = _outra(forja_saga, 'corpo_diz', dict(pena=corpo.pena(p, e.agora(E)))); L += [x] if x else []
    return L


def _pede_de(o):
    import tabelas_oficio as O
    return O.blocos_da_obra(o['cat'], o.get('quarto') or 'acaso', o.get('capricho'))


def c_escolhe(E, pid, a):
    """`oficio.py escolhe OBRA a|b|pressa`"""
    if not G.vale(E): sys.exit('nada a escolher aqui. Nada mudou.')
    e = _E(); L = E['itens'].get('obras', {})
    abertas = [k for k, o in L.items() if o.get('quem') == pid and o.get('apuro')]
    oid = next((x for x in a if x in L), abertas[0] if len(abertas) == 1 else None)
    letra = next((x for x in a if x in ('a', 'b', 'pressa')), None)
    o = L.get(oid)
    if not o or o.get('quem') != pid or not o.get('apuro'): sys.exit(f"não há obra perguntando" + (f" com esse id (perguntam: {', '.join(abertas)})" if abertas else '') + '. Nada mudou.')
    p = oficio_vivo(E, pid)
    if p['lugar'] != o['lugar']: sys.exit(_de_longe(E, o, 'é lá que se responde'))
    if letra not in saidas(o['apuro']['k']): sys.exit(f"diga {' ou '.join(saidas(o['apuro']['k']))}: `oficio.py escolhe {oid} {_letras(o)}`. Nada mudou.")
    ap = dict(o['apuro']); k = ap['k']; quem = ap.get('quem')
    if letra == 'a' and quem and ((E['gente'].get(quem) or {}).get('estado') != 'vivo' or e.onde(E, quem) != o['lugar']): sys.exit(f"quem perguntou não está mais aqui: responda {' ou '.join(x for x in saidas(k) if x != 'a')}. Nada mudou.")
    c, g = dict(bens={}), _da_pressa(k)
    if letra != 'pressa':
        c, _, nao = _custa(E, pid, o, ap, letra)
        if nao: sys.exit(f"{nao}: não dá para essa saída. Nada mudou.")
        g = TF.APUROS[k][letra][2]
    ef = [['obra', oid, 'apuros', 'poe', list(o.get('apuros') or []) + [[k, letra]]], ['obra', oid, 'apuro', 'poe', None]]
    if quem: ef.append(['obra', oid, 'com_quem', 'poe', dict(o.get('com_quem') or {}, **{k: quem})])      # quem perguntou é quem entra na história da peça
    ef += [['pessoa', pid, 'carga.' + b, 'soma', -n] for b, n in c.get('bens', {}).items() if n]
    lid = o['lugar']
    if c.get('prata'): ef += [['pessoa', pid, 'moedas', 'soma', -c['prata']], ['obra', oid, 'enterrada', 'poe', c['prata']] if 'enterra' in c else ['estoque', lid, 'prata', 'soma', c['prata']]]      # a enterrada fica com a obra (estado.nas_arcas a conta), nunca no caixa da vila
    if c.get('paga') and quem: ef += [['pessoa', pid, 'moedas', 'soma', -c['paga']], ['pessoa', quem, 'moedas', 'soma', c['paga']]]
    if c.get('blocos'): ef.append(['obra', oid, 'pede', 'soma', c['blocos']])
    if c.get('espera'): ef.append(['obra', oid, 'espera_ate', 'poe', _dia(E) + c['espera']])
    if c.get('cansaco'): ef.append(['pessoa', pid, 'cansaco', 'soma', c['cansaco']])
    if c.get('ferida'): ef.append(['ferida', pid, 'abre', c['ferida'], False])
    if c.get('pv'): ef.append(['pessoa', pid, 'pv', 'soma', -c['pv']])
    if c.get('opiniao') and quem: ef.append(['pessoa', quem, 'memoria', 'junta', dict(dia=_dia(E), de=pid, o_que='fechou a porta na minha cara na bancada', peso=c['opiniao'])])
    if c.get('noticia'):
        import noticias
        ef += noticias.nova(E, lid, f"a oficina {_nm_lugar(E, lid)} abriu a porta no meio de uma obra grande", peso=1, quem=pid)
    if g.get('sinal') and quem:
        import mercado, itens
        preco = _preco(E, o); v = max(0, min(int(preco * g['sinal']), E['gente'][quem].get('moedas', 0)))
        ef += [['pessoa', quem, 'moedas', 'soma', -v], ['pessoa', pid, 'moedas', 'soma', v], ['obra', oid, 'fregues', 'poe', dict(quem=quem, sinal=v, prazo=g['prazo'])]]
    if g.get('humor') and o.get('nucleo'):
        if g.get('primeiro'): ef.append(['obra', oid, 'pediu', 'poe', True])
        ef += humor_ef(E, o['nucleo'], g['humor'])
        if g['humor'] == 'em fúria':
            import nucleos
            ef += nucleos.desperta_ef(E, f"nega_ele_pede/{oid}", 1)
    if g.get('fecha_ja'): ef += [['obra', oid, 'pede', 'poe', o['blocos']], ['obra', oid, 'fecha_ja', 'poe', True]]
    frase = f"Dia {_dia(E)}: a obra perguntou ({_diz_apuro(E, o, ap)}) e a resposta foi: " + ('seguir sem olhar' if letra == 'pressa' else TF.APUROS[k][letra][0])
    ef.append(['obra', oid, 'frases', 'poe', list(o.get('frases') or []) + [frase]])
    if p.get('jogador') and k in TF.APUROS: ef += ensina_pg(E, pid, 'apuro', k, f"{_diz_apuro(E, o, ap, True)} a) {TF.APUROS[k]['a'][0]} · b) {TF.APUROS[k]['b'][0]}")
    antes = dict(carga=dict(p.get('carga') or {}), moedas=p.get('moedas', 0), pv=p.get('pv', 0), cansaco=p['corpo'].get('cansaco', 0), pede=o['pede'], sinal=(o.get('fregues') or {}).get('sinal'))
    e.aplica(E, 'forjar', ef, onde=lid, quem=[pid], texto=f"{p['nome']} responde à obra {oid}: " + ('pressa' if letra == 'pressa' else TF.APUROS[k][letra][0]))
    T = [f"{p['nome']} responde: " + ('seguir sem olhar' if letra == 'pressa' else TF.APUROS[k][letra][0]) + '.'] + _mudou_diz(E, pid, antes, E['itens']['obras'][oid], c, quem) + _marca_diz(E, E['itens']['obras'][oid], k, letra)
    if g.get('humor') and o.get('nucleo'): T.append(f"{(_I(E).get(o['nucleo']) or {}).get('nome', 'O núcleo')} fica {g['humor']}: {_humor_diz(g['humor'])}.")
    n = c.get('parado') or 0
    if n:
        import ato
        feitos, pq = ato.passa(E, pid, n, 'forjar', esforco='nada', texto=f"{p['nome']} cuida do que a obra pediu")
        T.append(f"{e.tantos(feitos, 'bloco')} {'passa' if feitos == 1 else 'passam'} sem a obra andar" + (f' (parou: {pq})' if pq else '') + '.')
        if feitos < n and oid in E['itens']['obras'] and E['gente'][pid]['estado'] == 'vivo':      # o que o corpo não aguentou hoje não se perdoa: entra na conta da obra
            e.aplica(E, 'forjar', [['obra', oid, 'pede', 'soma', n - feitos]], onde=lid, quem=[pid], texto=f"o resto do que a obra {oid} pediu fica por fazer")
            T.append(f"Pedia {e.tantos(n, 'bloco')}: {'o que falta entra' if n - feitos == 1 else f'os {n - feitos} que faltam entram'} na obra.")
        if oid not in E['itens']['obras']: return '\n'.join(T)
    if g.get('fecha_ja'):
        import oficio
        T.append(oficio.continua(E, pid, oid, 0)['texto'] if E['gente'][pid]['estado'] == 'vivo' else f"{p['nome']} morreu, e a obra fica por fechar.")
    else:
        o = E['itens']['obras'][oid]
        T.append(f"A obra {oid} está em {o['blocos']} de {o['pede']} blocos: `oficio.py continua {oid}`.")
    return '\n'.join(T)


def _marca_diz(E, o, k, letra):
    """a saída que só se sabe depois de escolhida (a marca da pancada): o que veio, com o número"""
    if letra == 'pressa' or not TF.APUROS[k][letra][2].get('escolhe'): return []
    n = next((v for _, v in reversed(somas(E, dict(o, apuros=[[k, letra]])))), 0)
    return [('A marca tinha razão: ' if n > 0 else 'A marca enganou: ') + f"{n:+d} no Processo.".replace('-', '−')]


def _mudou_diz(E, pid, antes, o, c, quem):
    """o que a resposta tirou e pôs, com o número: o que saiu do que havia"""
    e = _E(); p = E['gente'][pid]; nq = (E['gente'].get(quem) or {}).get('nome', 'quem ajuda'); S = []; L = []
    for b, n in antes['carga'].items():
        q = n - (p.get('carga') or {}).get(b, 0)
        if q > 0: S.append(f"{q} de {e.nome_bem(b, p)} (de {n})")
    if c.get('prata'): S.append(f"{c['prata']} de prata" + (' para debaixo da bigorna' if 'enterra' in c else ''))
    if c.get('paga'): S.append(f"{c['paga']} de prata a {nq}")
    if antes['pv'] > p.get('pv', 0): S.append(f"{antes['pv'] - p['pv']} de vida (de {antes['pv']})")
    if S: L.append(('Saiu: ' if len(S) == 1 else 'Saíram: ') + ', '.join(S) + '.')
    if (fr := o.get('fregues')) and antes['sinal'] is None: L.append(f"Entrou: {fr['sinal']} de prata, o sinal de {nq}.")
    if c.get('prata') or c.get('paga') or fr and antes['sinal'] is None: L.append(f"Na bolsa: {p.get('moedas', 0)} de prata.")
    if p['corpo'].get('cansaco', 0) > antes['cansaco']: L.append(f"Cansaço {antes['cansaco']} → {p['corpo']['cansaco']}.")
    if c.get('ferida'): L.append('Uma ferida leve nos braços.')
    if c.get('blocos'): L.append(f"A obra cresce {e.tantos(c['blocos'], 'bloco')}: de {antes['pede']} para {o['pede']}.")
    if c.get('espera'): L.append(f"A peça descansa até o Dia {o['espera_ate']}.")
    if c.get('opiniao') and quem: L.append(f"{nq} passa a gostar menos de você ({c['opiniao']}).")
    return [' '.join(L)] if L else []


def _nm_lugar(E, lid): l = E['lugares'].get(lid) or {}; return l.get('em') or ('em ' + l.get('nome', lid))


def oficio_vivo(E, pid):
    import oficio; return oficio._vivo(E, pid)


def _preco(E, o):
    import mercado, itens
    try:
        pc = o['peca']; it = dict(dict(familia=None, material=None, forma=None, efeitos=[], sob_medida=None, historia=[], onde=None, id=None), **dict(pc, cat=min(o['cat'], 2)))
        import tabelas as T
        it['dur'] = [T.DUR[it['cat']]] * 2
        return int(mercado.valor(it)) * (6 ** max(0, o['cat'] - 2))
    except (KeyError, TypeError): return 100 * (6 ** max(0, o['cat'] - 1))


def humor_ef(E, nid, humor):
    reg = oc(E).get('nucleo/' + nid)
    if reg: return [poe(f'nucleo/{nid}.humor', humor)]
    it = _I(E).get(nid) or {}
    return [poe(f'nucleo/{nid}', dict(humor=humor, dia=_dia(E), dono=it.get('dono')))]


@G.em('obra.ate', 40)
def _ate(n, E, pid, o):
    if o.get('oo') == 'reforja' and o.get('por') and G.vale(E): return min(n, E['gente'][pid].get('moedas', 0) // o['por_paga'])
    if not _de_porta(o) or not G.vale(E): return n
    if _jeito(o) == 'na-mao' and mao_nao(E, pid, (o.get('peca') or {}).get('com_nucleo')): n = min(n, max(0, _bloco_mao(o) - o['blocos']))      # sem a mão, a obra para onde ela faz falta
    if not _forja(E, o): return n
    if o.get('espera_ate', 0) > _dia(E): return 0
    nid = o.get('nucleo')
    if nid:
        import nucleos
        if _hora_nao(E, o, nucleos.especie_de(_nucleo_k(E, o) or '')): return 0
    return n


def _duas(o): import materiais; return materiais._tem(o) and bool(materiais._tr(o['peca'])[0].get('duas_oficinas')) and not o.get('mat_la')


def _hora_nao(E, o, sp):
    """o que há no ferro e não o deixa andar agora, com o que se faz para andar, ou ''"""
    if sp == 'vampiro' and E['relogio']['bloco'] == 3: return 'É meio-dia: espere um bloco (`ato.py esperar 1`).'
    if sp == 'espectro' and _E().sorte_fixa(E, f"forja_alta|sumiu|{o['id']}|{_dia(E)}").randrange(6) == 0: return 'Hoje ela não está onde ficou: só noutro dia (`ato.py dormir`).'
    return ''


@G.em('obra.bloco', 40)
def _bloco_obra(E, pid, o, i):
    E['_na_bancada'] = o['id']      # para `_falta_a_mao`, depois deste bloco
    if o.get('oo') == 'reforja' and o.get('por') and G.vale(E): return [['pessoa', pid, 'moedas', 'soma', -o['por_paga']], ['pessoa', o['por'], 'moedas', 'soma', o['por_paga']], ['obra', o['id'], 'guia_pago', 'soma', o['por_paga']]]
    if not _forja(E, o) or not o.get('nucleo') or not G.vale(E): return []
    import nucleos
    sp = nucleos.especie_de(_nucleo_k(E, o) or '')
    ef = [['obra', o['id'], 'ult', 'poe', _dia(E)]]
    if sp == 'boi-de-cerro': ef.append(['pessoa', pid, 'cansaco', 'soma', 1])
    return ef


@G.em('bloco.passou', 42)
def _falta_a_mao(E, pid, esforco, dorme, para):
    """a mão de outro que a obra pede (quem guia a reforja, quem segura o núcleo) confere-se depois de cada bloco trabalhado: se ela morreu, saiu ou não quer mais, o trabalho para ali, e não no fim do comando"""
    oid = E.pop('_na_bancada', None); o = (E['itens'].get('obras') or {}).get(oid)
    if not o or not G.vale(E) or o['blocos'] >= o['pede']: return []
    q = o.get('por') if o.get('oo') == 'reforja' else (o.get('peca') or {}).get('com_nucleo') if _jeito(o) == 'na-mao' and o['blocos'] >= _bloco_mao(o) else None
    if not q or not (_guia_nao(E, pid, o) if o.get('oo') == 'reforja' else mao_nao(E, pid, q)): return []
    if o.get('oo') == 'reforja' and E['gente'][pid].get('moedas', 0) < o['por_paga'] and q in _guias(E, pid, _I(E)[o['item']]): return []      # a prata que acabou já parou o comando em `_ate`
    return [f"falta a mão de {(E['gente'].get(q) or {}).get('nome', 'quem ajudava')} na obra {oid} (`oficio.py continua {oid}` diz as saídas)"]


# ---------- o destino do núcleo ----------
NUCLEO_DELA = ('nucleo_de', 'nucleo_cat', 'nucleo_essencia', 'nucleo_humor', 'assenta')      # o que a peça guarda do núcleo


def destino(E, o, it):
    """o que acontece ao núcleo no remate: os efeitos. Sem o marco: some, como sempre"""
    nid = o.get('nucleo')
    if nid not in _I(E): return []
    if o.get('nucleo_segue') and it: return []      # a peça já tinha núcleo, e ele segue: este não entrou
    if not G.vale(E) or it and it['cat'] >= 3: return [['item', nid, 'some']]
    j = _jeito(o)
    if j == 'frio': return []
    if j == 'na-mao': return humor_ef(E, nid, 'em fúria') + _ferida_mao(E, o)
    return humor_ef(E, nid, 'em fúria') if it and (o.get('peca') or {}).get('materia_de') else [['item', nid, 'some']]


def destino_diz(E, o, it, ef, nome):
    """a frase do destino do núcleo, lida dos efeitos que vão mesmo valer (`ef`, com o que o reforço e as únicas mudaram neles): o remate não tem caso em que o núcleo mude calado"""
    nid = o.get('nucleo')
    if nid not in _I(E): return ''
    if ['item', nid, 'some'] in ef: return (f'; {nome} fica preso nela' if _jeito(o) == 'frio' else f'; {nome} se funde nela') if it and it['cat'] >= 3 else f'; {nome} se perde'
    if not any(x in ef for x in humor_ef(E, nid, 'em fúria')): return f'; {nome} não chegou a entrar, e fica na mão'
    q = next((x[1] for x in ef if x[0] == 'ferida' and x[2:] == ['abre', 'braços', True]), None)
    return f'; {nome} volta à mão, em fúria' + (f", e {E['gente'][q]['nome']} sai com ferida grave nos braços" if q else '')


def rebaixou(E, o, it, ef):
    """a única que baixa a peça já nascida (a runa que racha na brasa): se ela caiu abaixo da Épica, vale o que a tela disse da peça abaixo da Épica, e o núcleo sai dela. Muda `it` e `ef`"""
    nid = o.get('nucleo')
    if not G.vale(E) or not it or it['cat'] >= 3 or ['item', nid, 'some'] not in ef or not it.get('nucleo_de'): return
    for k in NUCLEO_DELA: it.pop(k, None)
    ef[:] = [x for x in ef if x != ['item', nid, 'some']] + destino(E, o, it)


def _ferida_mao(E, o):
    q = (o.get('peca') or {}).get('com_nucleo')
    return [['ferida', q, 'abre', 'braços', True]] if (E['gente'].get(q) or {}).get('estado') == 'vivo' else []


@G.em('obra.nasce', 90)
def _nasce(E, pid, o, it):
    if not G.vale(E) or o.get('oo') or o.get('tipo') != 'forjar': return
    if it.get('cat', 0) < 3:
        for k in NUCLEO_DELA: it.pop(k, None)
    elif o.get('nucleo') and it.get('nucleo_de'):
        nu = _I(E).get(o['nucleo']) or {}
        it['assenta'] = o.get('assenta') or 'no-fogo'; it['nucleo_cat'] = min(nu.get('cat', it['cat']), it['cat'])
    for k, letra in o.get('apuros') or []:
        if letra in ('a', 'b') and k in TF.APUROS:
            d = TF.APUROS[k][letra][2].get('dur')
            if d and it.get('dur'): x = max(1, round(it['dur'][1] * (1 + d))); it['dur'] = [x, x]
    it['historia'] = list(it.get('historia') or []) + list(o.get('frases') or [])


@G.em('obra.fechou', 90)
def _fechou(E, pid, iid, o):
    if not G.vale(E) or o.get('oo') or o.get('tipo') != 'forjar': return []
    L = []; e = _E(); lid = o.get('lugar'); it = _I(E).get(iid) if iid else None; ef = []
    if o.get('enterrada'):
        ef.append(['pessoa', pid, 'moedas', 'soma', o['enterrada']]); L.append(f"A prata debaixo da bigorna se desenterra inteira: {o['enterrada']}.")
    fr = o.get('fregues')
    if it:
        for k, letra in o.get('apuros') or []:
            if letra not in ('a', 'b') or k not in TF.APUROS: continue
            g = TF.APUROS[k][letra][2]; m = g.get('marca')
            if m: ef.append(poe(f'peca/{iid}.{m}', dict(d=_dia(E)))); 
            if g.get('dorme'): ef.append(poe(f'peca/{iid}.dorme', _dia(E) + g['dorme']))
            if g.get('forro'): ef.append(poe(f'peca/{iid}.forro', True))
            if g.get('alma_dorme'): ef.append(poe(f'peca/{iid}.alma_dorme', _dia(E) + g['alma_dorme']))
            if m == 'duas_maos':
                q = (o.get('com_quem') or {}).get(k)
                if q in E['gente']:
                    ef.append(['pessoa', q, 'memoria', 'junta', dict(dia=_dia(E), de=pid, o_que='me deu o outro martelo numa obra grande', peso=2)])
                    ef.append(['item', iid, 'historia', 'junta', f"Dia {_dia(E)}: bateram nela {E['gente'][pid]['nome']} e {E['gente'][q]['nome']}"])
                    pc = o.get('peca') or {}
                    if pc.get('materia_de'): ef += ensina_pg(E, q, 'obra', iid, f"viu {E['gente'][pid]['nome']} trabalhar {e.nome_bem(pc['materia_de'] + ':' + str(o['cat']), E['gente'][q])}")
        if fr: ef.append(poe(f'peca/{iid}.prometida', dict(quem=fr['quem'], sinal=fr['sinal'], de=pid, ate=_dia(E) + fr['prazo'], resto=max(0, min(_preco(E, o), _preco(E, dict(o, cat=min(it['cat'], 5)))) - fr['sinal']))))
        pc = o.get('peca') or {}
        if pc.get('materia_de') and pc.get('trato') in ('a', 'b'):
            k = f"{pid}|{pc['materia_de']}"; ja = list((oc(E).get('forja_alta/fez') or {}).get(k) or [])
            if pc['trato'] not in ja:
                ef.append(poe('forja_alta/fez', dict(oc(E).get('forja_alta/fez') or {}, **{k: ja + [pc['trato']]})))
                if ja and E['gente'][pid].get('jogador'): L.append('Você já fez esta matéria dos dois modos. Há um terceiro, e não está em livro nenhum: `oficio.py jeito MATERIAL "NOME"`.')
    elif fr:
        a, t = _volta(E, pid, fr['quem'], fr['sinal'], 'perdeu a peça que me prometeu', -1); ef += a
        if t: L.append(f"A peça prometida se perdeu: do sinal de {fr['sinal']}, {t}.")
    if ef: e.aplica(E, 'forjar', ef, onde=lid, quem=[pid], texto='o que a obra deixa')
    if it and E['gente'][pid].get('jogador') and (x := _pediu_diz(E, pid, it)): L.append(x)
    L += falha(E, pid, iid, o)
    return L


# ---------- as falhas ----------
def _dado1(o, parte):
    r = o.get('dados') or {}
    return any(x.get('parte') == parte and not x.get('calado') and (x.get('dado') or [0])[0] == 1 for x in r.get('partes') or [])


def _por_pouco(o):
    """a soma dos dados chegou à categoria da obra, ou faltou menos de POR_POUCO"""
    import tabelas_oficio as TO
    t = (o.get('dados') or {}).get('total'); return t is not None and TO.VALOR_CD[min(o['cat'], len(TO.VALOR_CD) - 1)] - t < TO.POR_POUCO


def _causa(E, o, causa, ess):
    nid = o.get('nucleo'); j = o.get('assenta') or 'no-fogo'; fim = o.get('fim')
    if causa == 'nucleo': return bool(nid) and j == 'no-fogo' and fim == 'perdeu' and bool(_nucleo_k(E, o) or o.get('nucleo_k'))
    if causa == 'morto': return bool(nid) and not (o.get('peca') or {}).get('materia_de') and fim == 'abaixo' and (o.get('sai') or 0) < 3
    if causa == 'comedor': return ess in ('vida', 'fome', 'sangue', 'podridão')
    if causa == 'clara': return familia(ess) in ('céu', 'brasa')
    if causa == 'processo1': return _dado1(o, 'processo') and bool((o.get('peca') or {}).get('materia_de'))
    if causa == 'fado': return familia(ess) == 'fado' and _por_pouco(o)      # só a que quase foi: senão, falhar a obra alta de propósito rendia mais do que acertá-la
    if causa == 'acaso1': return _dado1(o, 'acaso') or _dado1(o, 'paciencia')
    return True


def vivas(E, pid=None):
    """as falhas que ainda contam: {OID: registro} (as soltas) e {IID: k} das que ficaram na peça"""
    return {k[6:]: v for k, v in oc(E).items() if k.startswith('falha/') and isinstance(v, dict) and (pid is None or v.get('quem') == pid)}


def _ermo_perto(E, lid):
    l = E['lugares'].get(lid) or {}
    L = [k for k, x in E['lugares'].items() if isinstance(x, dict) and x.get('bichos') is not None and x.get('tipo') not in ('masmorra', 'sala')]
    viz = [k for k in L if k in (l.get('estradas') or l.get('vizinhos') or {})]
    return lid if lid in L else sorted(viz or L)[0] if (viz or L) else None


def _fuga(E, lid, k0):
    """(a espécie, o ermo) para onde vai o bicho do núcleo k0; None no que falta"""
    import nucleos
    esp = nucleos.especie_de(k0 or '') or k0
    return (esp if esp and _E().especie(esp) else None), _ermo_perto(E, lid)


def falha_nome(v): return 'o que se soltou da obra' if v.get('saga') else dict(TF.FALHAS)[v['k']]['nome']


def _cabe_falha_ef(E, pid):
    """(efeitos, quem sai): a falha solta que entra tira a mais velha de quem já tem três, e a mais velha do mundo depois de sessenta"""
    V = vivas(E); minhas = sorted((v['d'], kk) for kk, v in V.items() if v.get('quem') == pid)
    fora = [kk for _, kk in minhas[:max(0, len(minhas) + 1 - TF.FALHAS_VIVAS)]]
    todas = sorted((v['d'], kk) for kk, v in V.items() if kk not in fora)
    fora += [kk for _, kk in todas[:max(0, len(todas) + 1 - TF.FALHAS_TETO)]]
    return [x for kk in fora for x in _tira_falha(E, kk, V[kk])], [falha_nome(V[kk]) for kk in fora if V[kk].get('quem') == pid]


def foge(E, nid, lid):
    """(a chave, a espécie, o ermo) de para onde vai o bicho deste núcleo se a saga se soltar; None se não há espécie que ande nos ermos, ou ermo"""
    k0 = (oc(E).get('nucleo/' + str(nid)) or {}).get('k') or (_I(E).get(nid) or {}).get('de'); esp, ermo = _fuga(E, lid, k0) if k0 else (None, None)
    return (k0, esp, ermo) if esp and ermo else None


def solta_bicho_ef(E, pid, oid, lid, nid):
    """(efeitos, o registro ou None, o que saiu para dar lugar): o núcleo da saga que se soltou volta a ser bicho no ermo, pela mesma porta da falha `fugiu` (_fugiu_morto o devolve)"""
    nu = _I(E).get(nid) or {}; x = foge(E, nid, lid)
    if not x: return [], None, []
    k0, esp, ermo = x
    hoje = _dia(E); reg = dict(k='fugiu', saga=True, quem=pid, lid=lid, d=hoje, ess=None, mat=None, cat=nu['cat'], fim='perdeu', ate=hoje + 28, ermo=ermo, esp=esp, nk=k0, ncat=nu['cat'])
    ef, sai = _cabe_falha_ef(E, pid)
    return ef + [['lugar', ermo, f'bichos.{esp}', 'soma', 1], poe(f'falha/{oid}', reg)], reg, sai


def _onde_fugiu(E, v):
    return f"Ele anda {_E().em(E, v['ermo'])} até o Dia {v['ate']}: o primeiro que você matar lá, da espécie dele ({_E().especie(v['esp']).get('nome', v['esp'])}), é ele."


@G.em('luta.depois', 95)
def _fugiu_morto(E, S):
    """o bicho que saiu pela janela, morto no ermo dele dentro do prazo, devolve o núcleo, em fúria"""
    if not G.vale(E): return []
    pid = _meu(E); p = E['gente'].get(pid) or {}
    if not pid or p.get('estado') != 'vivo': return []
    meu = next((f for f in S['L'] if f.get('id') == pid), None)
    if not meu: return []
    m = p.get('marca') or {}; e = _E()
    aqui = {(m.get('caca') or {}).get('ermo'), ((m.get('viagem') or {}).get('encontro') or {}).get('ermo'), e.onde(E, pid)}
    mortos = {f.get('bicho') for f in S['L'] if f.get('estado') == 'morto' and f.get('lado') != meu.get('lado')}
    L = []
    for k, v in list(vivas(E, pid).items()):
        if v.get('k') != 'fugiu' or v.get('ermo') not in aqui or v.get('esp') not in mortos or v.get('ate', 0) < _dia(E): continue
        import itens, nucleos
        nk = v['nk']; nome = f"núcleo {nucleos.NC[v['esp']]['nome']}" if v['esp'] in nucleos.NC else 'núcleo'
        it = itens.item('nucleo', v['ncat'], nome, de=nk, dono=pid); it['humor'] = 'em fúria'; it['veio'] = v['ermo']; it['abatido'] = pid
        it['historia'].append(f"Dia {_dia(E)}: voltou de quem {'se soltou da obra' if v.get('saga') else 'saiu pela janela da oficina'}")
        e.aplica(E, 'variedade', [['item', 'nasce', it], poe('falha/' + k, None)], onde=e.onde(E, pid), quem=[pid], texto=f"{p['nome']} acha o que tinha fugido")
        L.append(f"Era o que {'se soltou da sua obra' if v.get('saga') else 'saiu pela sua janela'}. O núcleo volta para a sua mão, em fúria.")
    return L


def falha(E, pid, iid, o):
    """a obra alta que caiu ou saiu abaixo às vezes deixa uma coisa. -> linhas"""
    if not para(E, o) or o.get('fecha_ja') or o.get('velha') or o.get('fim') not in ('abaixo', 'perdeu'): return []
    import tabelas_materiais as TM
    e = _E(); pc = o.get('peca') or {}; r = TM.MATERIAL.get(pc.get('materia_de')) or {}; ess = r.get('essencia')
    k0 = None
    if o.get('nucleo'):
        nu_k = (oc(E).get('nucleo/' + o['nucleo']) or {}).get('k') or (o.get('nuc_antes') or {}).get('de')
        k0 = nu_k; o = dict(o, nucleo_k=nu_k)
        if not ess and nu_k:
            import nucleos
            ess = nucleos.essencia_de(nu_k)
    for k, d in TF.FALHAS:
        if d.get('mora') == 'peca' and iid not in _I(E): continue      # a que mora na peça só com peça: o reforço que não pega sai abaixo, e não faz peça nova
        if d['fim'] != o['fim'] or not _causa(E, o, d['causa'], ess): continue
        if k == 'fugiu' and not all(_fuga(E, o['lugar'], k0)): continue      # sem ermo perto, ou sem bicho dele no mundo, não há o que sair pela janela
        if e.sorte_fixa(E, f"forja_alta|falha|{o['id']}|{k}").random() >= d['p']: continue
        return _deixa(E, pid, iid, o, k, d, ess, k0)
    return []


def _deixa(E, pid, iid, o, k, d, ess, k0):
    e = _E(); lid = o['lugar']; hoje = _dia(E); ef = []
    reg = dict(k=k, quem=pid, lid=lid, d=hoje, ess=ess, mat=(o.get('peca') or {}).get('materia_de'), cat=o['cat'], fim=o['fim'])
    if iid:
        ef.append(poe(f'peca/{iid}.falha', k))
        if k == 'tardia': ef.append(poe(f'peca/{iid}.tardia', dict(dia=hoje + 200 + e.sorte_fixa(E, f"forja_alta|tardia|{iid}").randrange(201), alvo=o['cat'])))
        if k in ('marca_velha',): ef.append(poe(f'falha/{o["id"]}', dict(reg, iid=iid, ate=hoje + 28)))
    else:
        if k == 'fugiu':
            esp, ermo = _fuga(E, lid, k0)
            if not (esp and ermo): return []      # (falha() já não a sorteia sem os dois)
            reg.update(ate=hoje + 28, ermo=ermo, esp=esp, nk=k0, ncat=(o.get('nuc_antes') or {}).get('cat') or o['cat'])
            ef.append(['lugar', ermo, f'bichos.{esp}', 'soma', 1])
        if k == 'bigorna': reg.update(ate=hoje + 91)
        if k == 'clarao': reg.update(ate=hoje + 9999)
        if k == 'torrao': reg.update(fome=0, comido=0)
        ef.append(poe(f'falha/{o["id"]}', reg))
    # o teto: três por pessoa, sessenta no mundo (a mais velha sai)
    solta = not iid or k == 'marca_velha'; ef2, sai = _cabe_falha_ef(E, pid) if solta else ([], []); ef += ef2      # a marca velha espera alguém: conta com as soltas. A fria e a tardia moram na peça, e não contam
    ef += ensina_pg(E, pid, 'falha', k, f"{d['nome']}: {d['regra']}") if E['gente'][pid].get('jogador') else []
    e.aplica(E, 'forjar', ef, onde=lid, quem=[pid], texto=f"a obra deixa uma coisa: {d['nome']}")
    if not E['gente'][pid].get('jogador'): return []
    return [f"A obra deixa uma coisa: {d['nome']}. {_grande(d['sinal'])}. {_grande(d['regra'])}." + (' ' + _onde_fugiu(E, reg) if k == 'fugiu' else '') + (f" (`oficio.py falha {o['id']}`)" if not iid else '') + (f" São {TF.FALHAS_VIVAS} por pessoa: {', '.join(sai)} se perdeu, por ser a mais velha." if sai else '')]


def _tira_falha(E, k, v):
    """(efeitos) a falha que sai para dar lugar: a marca velha sai também da peça, e o que fugiu, do ermo"""
    ef = [poe('falha/' + k, None)]
    if v.get('iid') in _I(E) and pm(E, v['iid']).get('falha') == v['k']: ef.append(poe(f"peca/{v['iid']}.falha", None))
    if v['k'] == 'fugiu' and ((E['lugares'].get(v.get('ermo')) or {}).get('bichos') or {}).get(v.get('esp'), 0) > 0: ef.append(['lugar', v['ermo'], f"bichos.{v['esp']}", 'soma', -1])
    return ef


def _aos_poucos(E, pid, k, v, bem, q, pede, esforco, o_que):
    """o conserto que leva blocos: a matéria sai uma vez, o que se fez fica escrito, e só acaba quando os blocos todos passaram. -> (acabou, o que se diz)"""
    import ato
    e = _E(); p = E['gente'][pid]; ja = v.get('feito', 0); lid = v.get('lid')
    if e.onde(E, pid) != lid: sys.exit(f"é {e.em(E, lid)} que isto se faz. Nada mudou.")
    if 'feito' not in v:
        if (p.get('carga') or {}).get(bem, 0) < q: sys.exit(f"pede {q} de {e.nome_bem(bem, p)} e {e.tantos(pede, 'bloco')}. Nada mudou.")
        v = dict(v, feito=0); e.aplica(E, 'forjar', [['pessoa', pid, 'carga.' + bem, 'soma', -q], poe('falha/' + k, v)], onde=lid, quem=[pid], texto=f"{p['nome']} {o_que}: a matéria")
    n, pq = ato.passa(E, pid, pede - ja, 'forjar', esforco=esforco, texto=f"{p['nome']} {o_que}")
    if ja + n >= pede and E['gente'][pid]['estado'] == 'vivo':
        e.aplica(E, 'forjar', [poe('falha/' + k, None)], onde=lid, quem=[pid], texto=f"{p['nome']} {o_que}: feito"); return True, f"{e.tantos(n, 'bloco')}."
    if E['gente'][pid]['estado'] != 'vivo': return False, f"{e.tantos(n, 'bloco')}, e {p['nome']} morre no meio."
    if k in vivas(E): e.aplica(E, 'forjar', [poe('falha/' + k, dict(vivas(E)[k], feito=ja + n))], onde=lid, quem=[pid], texto=f"{p['nome']} {o_que}: {ja + n} de {pede} blocos")
    return False, f"{ja + n} de {pede} blocos feitos" + (f' (parou: {pq})' if pq else '') + ', e nada mudou ainda. A matéria já está paga: o mesmo comando continua.'


def c_falha(E, pid, a):
    """`oficio.py falha [OID|IID] [ato]`: as que há, e o que se faz com cada uma"""
    if not G.vale(E): sys.exit('nada disso aqui. Nada mudou.')
    e = _E(); V = vivas(E, pid); p = E['gente'][pid]
    pecas = {i: pm(E, i)['falha'] for i, x in _I(E).items() if x.get('dono') == pid and pm(E, i).get('falha')}
    D = dict(TF.FALHAS)
    if not a:
        L = [f"{k} · {falha_nome(v)} ({_ato_diz(v['k'], E, v)})" for k, v in V.items()] + [f"{i} {_I(E)[i]['nome']}: {D[f]['nome']}. {D[f]['regra']}" for i, f in pecas.items() if f in D]
        return '\n'.join(L) if L else 'Nenhuma obra falhada deixou nada com você.'
    k = a[0]; ato_ = a[1] if len(a) > 1 else None
    v = V.get(k)
    if not v:
        if k in pecas: return f"{_I(E)[k]['nome']}: {D[pecas[k]]['nome']}. {D[pecas[k]]['regra']}." + (' Para agir sobre ela, use o número da obra.' if any(x.get('iid') == k for x in V.values()) else '')
        sys.exit(f'não há "{k}" nas suas falhas. Nada mudou.')
    n = v['k']; lid = p['lugar']
    if not ato_: return f"{falha_nome(v)}: {D[n]['regra']}. " + (_onde_fugiu(E, v) if n == 'fugiu' and v.get('ermo') else _ato_diz(n))
    ef = []
    if n == 'torrao':
        if ato_ == 'alimenta':
            if p['lugar'] != v.get('lid'): sys.exit(f"o torrão ficou no canto da oficina, {e.em(E, v.get('lid'))}. Nada mudou.")
            if v.get('dia_c') == _dia(E): sys.exit('o torrão já comeu hoje: 1 de carvão por dia. Nada mudou.')
            if (p.get('carga') or {}).get('carvão', 0) < 1: sys.exit('pede 1 de carvão. Nada mudou.')
            ef = [['pessoa', pid, 'carga.carvão', 'soma', -1], poe('falha/' + k, dict(v, fome=0, comido=v.get('comido', 0) + 1, dia_c=_dia(E)))]
            txt = f"O torrão come. {v.get('comido', 0) + 1} de 30 dias."
        elif ato_ == 'joga': ef = [poe('falha/' + k, None)]; txt = 'Foi para a rua. Vai comer na rua.'
        else: sys.exit('o torrão se alimenta ou se joga: alimenta|joga. Nada mudou.')
    elif n == 'bigorna':
        if ato_ != 'limpa': sys.exit('diga limpa. Nada mudou.')
        fim, t = _aos_poucos(E, pid, k, v, 'sal', max(1, v['cat'] - 2), 3, 'leve', 'limpa a bigorna')
        return t + (' A bigorna volta a ser de ninguém.' if fim else '')
    elif n == 'clarao':
        if ato_ != 'conserta': sys.exit('diga conserta. Nada mudou.')
        fim, t = _aos_poucos(E, pid, k, v, 'madeira:0', 6, 4, 'pesado', 'conserta o telhado')
        return t + (' O telhado volta, e o fogo da oficina com ele.' if fim else '')
    elif n == 'caco':
        q = ato_ if ato_ in E['gente'] else (a[2] if len(a) > 2 else None)
        if q not in E['gente'] or q == pid: sys.exit('mostra ID: um ferreiro de mão maior que a sua. Nada mudou.')
        import oficio
        if e.onde(E, q) != e.onde(E, pid) or E['gente'][q]['estado'] != 'vivo' or oficio.mao(E['gente'][q], 'forja') <= oficio.mao(p, 'forja'): sys.exit('quem olha tem de estar aqui e ter a mão maior que a sua. Nada mudou.')
        if v.get('mostrado'): sys.exit('o caco já foi mostrado uma vez. Nada mudou.')
        ef = [poe('falha/' + k, dict(v, mostrado=True))]
        txt = f"{E['gente'][q]['nome']} olha o caco: " + ("há outro jeito de tratar esta matéria, e agora você o sabe." if v.get('mat') else 'foi a mão, e não a matéria.')
        if v.get('mat'):
            import materiais
            ef += materiais.ensina_ef(E, pid, v['mat'], trato=True)
        e.aplica(E, 'forjar', ef, onde=lid, quem=[pid], texto=f"{p['nome']} mostra o caco")
        import ato
        ato.passa(E, pid, 1, 'forjar', esforco='nada', texto=f"{p['nome']} mostra o caco"); return txt
    elif n == 'marca_velha':
        q = v.get('quem_conhece'); i = v.get('iid')
        if (_I(E).get(i or '') or {}).get('dono') != pid: sys.exit('a peça do sinal não está mais com você: não há o que dar nem raspar. Nada mudou.')
        if not q: sys.exit('ninguém apareceu ainda. Nada mudou.')
        if ato_ == 'dá':
            if e.onde(E, q) != e.onde(E, pid): sys.exit(f"{E['gente'][q]['nome']} não está aqui. Nada mudou.")
            ef = [['item', i, 'dono', 'poe', q], ['item', i, 'uso', 'poe', None], ['pessoa', q, 'memoria', 'junta', dict(dia=_dia(E), de=pid, o_que='me devolveu um ferro que era dos meus', peso=4)], poe('falha/' + k, None)]
            txt = f"{E['gente'][q]['nome']} leva o ferro que conhecia."
        elif ato_ == 'raspa':
            ef = [['pessoa', q, 'memoria', 'junta', dict(dia=_dia(E), de=pid, o_que='raspou a marca de um ferro dos meus', peso=-3)], poe('falha/' + k, None)]; txt = 'A marca some. A história, não.'
        else: sys.exit('diga dá ou raspa. Nada mudou.')
    else: sys.exit('esta se resolve sozinha: não há ato. Nada mudou.')
    e.aplica(E, 'forjar', ef, onde=lid, quem=[pid], texto=f"{p['nome']} cuida do que a obra deixou")
    return txt


def _ato_diz(n, E=None, v=None):
    if n == 'fugiu' and E and v and v.get('ermo'): return f"cace o bicho {_E().em(E, v['ermo'])} até o Dia {v['ate']}"
    return dict(torrao='alimenta | joga', bigorna='limpa: 3 blocos e sal, 1 por categoria acima da Rara', clarao='conserta: 4 blocos e 6 de madeira', caco='mostra ID', marca_velha='dá | raspa (quando alguém aparecer)', fugiu='cace o bicho no ermo antes do prazo').get(n, 'sem ato')


# ---------- o terceiro jeito ----------
def c_jeito(E, pid, a, op=None):
    """`oficio.py jeito MATERIAL "NOME" [bens=X,Y]`"""
    if not G.vale(E): sys.exit('nada disso aqui. Nada mudou.')
    import materiais
    e = _E(); op = op or {}; p = oficio_vivo(E, pid)
    if len(a) < 2: sys.exit('diga a matéria e o nome do jeito: `oficio.py jeito MATERIAL "NOME"`. Nada mudou.')
    n = materiais._bem(E, pid, a[0]); r = materiais.MAT[n]; t = r.get('trato'); nome = ' '.join(a[1:]).strip().replace('.', '')[:40]
    if not nome: sys.exit('o jeito precisa de um nome. Nada mudou.')
    if not t or not {'a', 'b'} <= set((oc(E).get('forja_alta/fez') or {}).get(f'{pid}|{n}') or []): sys.exit('ele ainda não fez uma peça desta matéria de cada um dos dois modos. Nada mudou.')
    if materiais.pagina(p, f'jeito/{n}'): sys.exit('o jeito dele desta matéria já está escrito. Nada mudou.')
    ja = sum(1 for k in ((p.get('marca') or {}).get('caderno') or {}) if k.startswith('jeito/'))
    if ja >= 5: sys.exit('cinco jeitos é o que uma vida dá. Nada mudou.')
    k = materiais.chave(n)
    if (p.get('carga') or {}).get(k, 0) < 1: sys.exit(f'pede 1 de {e.nome_bem(k, p)} e 2 blocos leves. Nada mudou.')
    A = t['a'][1]; B = t['b'][1]; pede = dict(A.get('pede') or {})
    for kk, v in (B.get('pede') or {}).items():
        if kk in pede and pede[kk] != v: sys.exit(f'os dois modos brigam ({kk}: um pede {pede[kk]}, o outro {v}): não há terceiro jeito desta matéria. Nada mudou.')
        pede[kk] = v
    custa = dict(A.get('custa') or {})
    for kk, v in (B.get('custa') or {}).items():
        x = custa.get(kk); custa[kk] = v if x is None else x + v if isinstance(x, (int, float)) and isinstance(v, (int, float)) else x
    bens = {}; males = {}
    for d in (A.get('da') or {}, B.get('da') or {}):
        for kk, v in d.items():
            ruim = kk in ('fere', 'risco', 'dorme', 'efeitos') or kk in ('soma', 'dur') and v < 0 or kk == 'defeito' and v > 1
            (males if ruim else bens)[f'{kk}={v}' if kk in bens and bens[kk] != v else kk] = v
    pedidos = [x for x in (op.get('bens') or '').split(',') if x]
    if len(bens) > 2 and len(pedidos) != 2: sys.exit(f"escolha dois dos bens com bens=X,Y (os que há: {', '.join(bens)}). Nada mudou.")
    if pedidos and any(x not in bens for x in pedidos): sys.exit(f"bens= pede dois destes: {', '.join(bens)}. Nada mudou.")
    da = dict(males); da.update({x.partition('=')[0]: bens[x] for x in (pedidos or list(bens)[:2])})
    meu = dict(pede=pede, custa=custa, da=da)
    q = oc(E).get('forja_alta/jeitos') or 0
    e.aplica(E, 'forjar', [['pessoa', pid, 'carga.' + k, 'soma', -1], ['pessoa', pid, f'marca.caderno.jeito/{n}', 'poe', dict(d=_dia(E), t=nome, meu=meu)], poe('forja_alta/jeitos', q + 1)], onde=p['lugar'], quem=[pid], texto=f"{p['nome']} escreve um jeito dele: {nome}")
    import ato
    ato.passa(E, pid, 2, 'forjar', esforco='leve', para=False, texto=f"{p['nome']} experimenta o jeito {nome}")      # dois blocos ditos, dois blocos passados
    return f'O jeito "{nome}" está no caderno. Na bancada: materia={materiais.nome_na_tela(n, p).partition(" (")[0]} trato=meu.'


# ---------- o reforço: a peça que volta à bigorna é a mesma ----------
DA_MATERIA = ('materia_de', 'trato', 'ligado', 'tom', 'promessa', 'jeito', 'viva', 'segunda', 'sem_autor', 'dada')      # o que a peça só ganha da matéria de nome, ao nascer
DA_LIGA = ('liga', 'liga_de', 'defeito_de', 'conjunto')      # da segunda matéria, da liga, do sangue na têmpera, da parte de um chefe
OC_MATERIA = ('viva', 'dorme', 'conhece', 'outro', 'medo', 'porta', 'par', 'solto_doi', 'assobia', 'parda', 'repete', 'gravada', 'fala_só', 'bolor', 'voos', 'jeito_meu', 'mao', 'sal', 'molhou', 'lastro', 'chao', 'raio', 'doentes', 'calma', 'salas',
              'tregua_morta', 'segunda', 'face', 'bebeu', 'ligado', 'dur')      # e o que o mundo guarda disso, com o id dela
OC_NUCLEO = ('vontade', 'presa', 'parado', 'fechada', 'apagada', 'longe', 'muda', 'mudo', 'noite', 'usou', 'chamou', 'jurada', 'posto', 'redes', 'obras')
REFORCO_MUDA = ('id', 'tipo', 'cat', 'dur', 'nome', 'efeitos', 'efeitos_livres', 'cheios_livres', 'teto_efeitos', 'historia', 'uso', 'dono', 'onde', 'feito_por', 'obra_levou')      # o que o reforço muda, ou junta por conta própria; todo o resto SEGUE


def tem_nucleo(E, it): return bool(it and it.get('nucleo_de')) and pm(E, it.get('id')).get('mudo') is None      # o que lhe arrancaram, ou se apagou, já não está lá
def _de_casa(it): return str(it.get('liga') or '').startswith('casa-') and it['liga'] != 'casa-igual'
def _nome_mat(E, pid, n): import materiais; return _E().nome_bem(materiais.chave(n), E['gente'][pid]).split(' (')[0]      # sem a descrição de quem ainda não a conhece


def nucleo_nome(k):
    import nucleos
    e = nucleos.especie_de(k); return f"o núcleo {nucleos.NC[e]['nome']}" if e else 'o núcleo que tem'


def plano(E, o, v):
    """o que a obra `o` faz com a matéria e com o núcleo que a peça velha `v` já tem: 'segue', 'troca' (dita com a palavra), 'nao' (a obra traz outro, e ninguém disse a troca: o velho fica), ou None (ela não tem)"""
    pc = o.get('peca') or {}; nid = o.get('nucleo') or pc.get('nucleo'); m0 = v.get('materia_de'); t0 = v.get('trato'); l0 = t0.get('l') if isinstance(t0, dict) else t0
    m1 = pc.get('materia_de') if pc.get('trato') != 'cego' else None; casada = bool(v.get('liga')) and not str(v['liga']).startswith('sangue-') and v['liga'] != m0
    mesma = m1 == m0 and l0 == pc.get('trato') and not (pc.get('alma') and casada)
    d = lambda qual: 'troca' if pc.get('troca') == qual else 'nao'
    return dict(materia=None if not m0 else 'segue' if not m1 or mesma else d('materia'), nucleo=None if not tem_nucleo(E, v) else 'segue' if not nid else d('nucleo'), nova=m1, nid=nid)


def _perde_materia(E, pid, v):
    x = [_nome_mat(E, pid, v['materia_de'])]
    if _de_casa(v) or v.get('liga') == 'casa-igual': x.append('a segunda matéria casada com ela')
    if v.get('conjunto') and not str(v.get('liga') or '').startswith('sangue-'):
        import chefes
        try: x.append(f"o lugar no conjunto {_E().de_nome(chefes.nome(v['conjunto']))}")
        except KeyError: x.append('o lugar no conjunto')
    if v.get('ligado') in E['gente']: x.append(f"o que a liga a {E['gente'][v['ligado']]['nome']}")
    return _lista_e(x) + ', com o que ela sabe fazer'


def _lista_e(x): return ', '.join(x[:-1]) + (' e ' if len(x) > 1 else '') + x[-1] if x else ''


def reforco_nao(E, pid, o, v):
    """por que esta obra não reforça esta peça, ou None: nome, matéria, núcleo e história SEGUEM; o que tomaria o lugar de um deles não entra, e só onde a obra não abre de outro modo se troca, com a palavra dita, sabendo o que se perde"""
    pc = o.get('peca') or {}; cat = o.get('cat', 0); P = plano(E, o, v); nid = P['nid']; nm = v['nome']; porta = cat >= 3 and _de_porta(o); m0 = v.get('materia_de')
    tb = ' (e o assenta=)' if pc.get('assenta') else ''; nn = nucleo_nome(v.get('nucleo_de')); novo = (_I(E).get(nid) or {}).get('nome', 'outro núcleo')
    if P['nucleo'] in ('nao', 'troca'):
        if not porta: return f"{nm} já traz {nn}, e ele segue nela: outro não entra. Tire o nucleo={tb}"
        if pc.get('materia_de'): return f"{nm} já traz {nn}, e ele segue nela: outro não entra. A matéria de nome já abre esta obra: tire o nucleo={tb}"
        if not m0: return f"{nm} já traz {nn}, e ele segue nela: outro não entra. Esta obra abre, sem perder nada, com matéria de nome {_cat(cat, True)} no lugar do núcleo (materia=NOME)"
        if P['nucleo'] == 'nao': return (f"{nm} já traz {nn}, e já é de {_nome_mat(E, pid, m0)}. Para {novo} entrar, {nn} sai e se perde para sempre, com a vontade e o poder dele, se o reforço pegar: se é isso, diga troca=nucleo. "
                                         f"Ou abra com materia=NOME e troca=materia: aí fica o núcleo, e o que se perde é {_nome_mat(E, pid, m0)}")
    if nid and _de_casa(v) and P['materia'] != 'troca': return f"{nm} é de duas matérias casadas, e duas vozes e um bicho não cabem num ferro só: aqui o núcleo não entra. A obra abre com matéria de nome (materia=NOME)"
    if pc.get('alma') and P['nucleo'] in ('segue', 'nao') and str(pc.get('liga') or '') != 'casa-igual':
        import materiais_mundo as MM
        a, b = MM._m(MM._nome_de(pc['alma'])), MM._m(pc.get('materia_de'))
        if a and b and MM.relacao(b['essencia'], a['essencia']) != 'igual': return f"{nm} traz {nn}, e duas vozes e um bicho não cabem num ferro só: tire o liga="
    if P['materia'] in ('nao', 'troca'):
        velha, nova = _nome_mat(E, pid, m0), _nome_mat(E, pid, P['nova']); outra = f"outra não entra" if P['nova'] != m0 else 'outro jeito, ou outra casada com ela, não entra'
        if not porta: return f"{nm} já é de {velha}, e ela segue: {outra}. Tire o materia="
        if nid and _jeito(o) == 'no-fogo' and cat_hoje(E, nid) >= cat: return f"{nm} já é de {velha}, e ela segue: {outra}. O núcleo já abre esta obra: tire o materia="
        if P['materia'] == 'nao': return (f"{nm} já é de {velha}, e nesta obra entra {nova}{', de outro modo' if P['nova'] == m0 else ''}: se o reforço pegar, perde-se para sempre {_perde_materia(E, pid, v)}: se é isso, diga troca=materia. "
                                          + ('Sem perder nada, a obra abre com um núcleo no fogo (nucleo=ID)' if not tem_nucleo(E, v) and not _de_casa(v) else f"Ou abra com nucleo=ID e troca=nucleo: aí fica a matéria, e o que se perde é {nn}, com a vontade e o poder dele" if tem_nucleo(E, v) else 'Esta peça não sobe sem isso'))
    if pc.get('troca') and pc['troca'] != next((k for k in ('materia', 'nucleo') if P[k] == 'troca'), None): return f"troca={pc['troca']}: nesta obra não há o que trocar, nada nela se perde. Tire o troca="
    return None


def reforco_diz(E, pid, o, v, feito=False):
    """o que segue na peça, o que entra e o que se perde se o reforço pegar (`feito`: pegou). A mesma conta ao perguntar, ao abrir, na obra em curso e no fim"""
    P = plano(E, o, v); pc = o.get('peca') or {}; nm = v['nome']; seg = ['o nome', 'a história'] + (['os efeitos'] if v.get('efeitos') else []); entra = []; perde = []; fora = []
    if P['materia'] in ('segue', 'nao'): seg.append(_nome_mat(E, pid, v['materia_de']))
    if P['nucleo'] in ('segue', 'nao'): seg.append(nucleo_nome(v['nucleo_de']))
    sm = v.get('sob_medida')
    if sm: seg.append(f"o sob medida de {sm.get('dono') if isinstance(sm, dict) else sm}")
    if v.get('encantos'): seg.append('os encantos')
    if v.get('maldita'): seg.append('a maldição')
    si = v.get('sinete'); autor = si and pc.get('materia_de') and _sem_autor(o) and P['materia'] in (None, 'troca')
    if si and not autor: seg.append('o sinete')
    if P['nova'] and P['materia'] in (None, 'troca'): entra.append(_nome_mat(E, pid, P['nova']))
    elif P['nova'] and P['materia'] == 'nao': fora.append(_nome_mat(E, pid, P['nova']))
    nn = (_I(E).get(P['nid']) or {}).get('nome')
    if nn and P['nucleo'] in (None, 'troca'): entra.append(nn)
    elif nn: fora.append(nn)
    if P['materia'] == 'troca': perde.append(_perde_materia(E, pid, v))
    if P['nucleo'] == 'troca': perde.append(nucleo_nome(v['nucleo_de']) + ', com a vontade e o poder dele')
    if autor: perde.append('o sinete, que este jeito não deixa')
    f = v.get('feito_por'); L = [f"Segue{'m' if len(seg) > 1 else ''} em {nm}: {_lista_e(seg)}."]
    if entra: L.append(f"{'Entrou' if feito else 'Entra'}: {_lista_e(entra)}.")
    if fora: L.append(f"Não {'entrou' if feito else 'entra'}, porque ela já tem: {_lista_e(fora)}.")
    if perde: L.append((f"Perdeu-se para sempre: " if feito else 'PERDE-SE para sempre, se pegar: ') + '; e '.join(perde) + '.')
    if f and f != pid: L.append(f"{'Passou' if feito else 'Passa'} a contar como obra da sua mão, e não mais de {(E['gente'].get(f) or {}).get('nome', 'quem a fez')}.")
    if v['tipo'] != 'ferramenta': L.append(f"O laço {'recomeçou' if feito else 'recomeça'} do grau 2.")
    return ('' if feito else 'Se o reforço pegar: ') + ' '.join(L)


def _sem_autor(o):
    import materiais; return materiais._tr(o.get('peca') or {})[2].get('marca') == 'sem_autor'


def segue(E, o, v, it):
    """(oficio._remata_valor, bancada.cresceu) o reforço pegou: a peça nova `it` é a velha `v`. Tudo o que ela trazia segue, menos o que o reforço muda e o que se disse trocar. Muda `it`; marca em `o` o que já era dela, para os ganchos do fim não fazerem
    nascer outra vez; -> os efeitos que passam ao id novo o que o mundo guarda dela"""
    import oficio, tabelas_oficio as O, materiais
    P = plano(E, o, v); pid = o['quem']; mat = P['materia'] in ('segue', 'nao'); nuc = P['nucleo'] in ('segue', 'nao'); sangue = str(v.get('liga') or '').startswith('sangue-')
    novo_liga = {k: it.pop(k, None) for k in DA_LIGA}
    for k, x in v.items():
        if k in REFORCO_MUDA or k in DA_MATERIA or k in DA_LIGA or k in NUCLEO_DELA: continue
        if k == 'sinete' and it.get('sem_autor') and not mat: continue
        it[k] = copy.deepcopy(x)
    if mat:
        for k in DA_MATERIA:
            if k in v: it[k] = copy.deepcopy(v[k])
            else: it.pop(k, None)
        d = None if (o.get('peca') or {}).get('materia_de') else materiais._tr(dict(materia_de=v['materia_de'], trato=(v['trato'] or {}).get('l') if isinstance(v.get('trato'), dict) else None))[2].get('dur')
        if d: x = max(1, round(it['dur'][1] * (1 + d))); it['dur'] = [max(1, round(it['dur'][0] * x / it['dur'][1])), x]
    velha_liga = {k: v.get(k) for k in DA_LIGA} if mat or sangue and not novo_liga['liga'] or not v.get('materia_de') and not novo_liga['liga'] else {}
    if velha_liga.get('liga') or not novo_liga['liga']: liga = {**novo_liga, **{k: x for k, x in velha_liga.items() if x and (k != 'conjunto' or mat or not novo_liga['conjunto'])}}
    else: liga = {**novo_liga, 'conjunto': velha_liga.get('conjunto') or novo_liga['conjunto']}
    if velha_liga.get('liga'): o['liga_segue'] = True
    if mat and not velha_liga.get('liga') and not novo_liga['liga']: liga = velha_liga
    it.update({k: copy.deepcopy(x) for k, x in liga.items() if x})
    if nuc:
        for k in NUCLEO_DELA:
            if k in v: it[k] = copy.deepcopy(v[k])
            else: it.pop(k, None)
    if mat: o['materia_segue'] = True
    if nuc: o['nucleo_segue'] = True
    if v['tipo'] == 'ferramenta':      # a de luta tem a conta dela em bancada.cresceu
        te = lambda x: x['teto_efeitos'] if isinstance(x.get('teto_efeitos'), int) else O.efeitos_max(x['cat']); base = O.efeitos_max(it['cat']); n = sum(1 for e in it['efeitos'] if not e.get('runa'))
        it['teto_efeitos'] = min(base + 2, max(te(it), base + max(0, te(v) - O.efeitos_max(v['cat'])), n)); it['efeitos_livres'] = (it.get('efeitos_livres') or 0) + (v.get('efeitos_livres') or 0)
    novo = _novo_iid(E); ef = muda_iid(E, v['id'], novo, ja=[['pessoa', pid, 'marca.laco']] if v['tipo'] != 'ferramenta' else (), fora=(), sem=(OC_MATERIA if P['materia'] == 'troca' else ()) + (OC_NUCLEO if P['nucleo'] == 'troca' or v.get('nucleo_de') and not nuc and P['nid'] else ()))
    if v.get('liga') == 'ferro-gêmeo' and it.get('liga') != 'ferro-gêmeo': ef += [poe(f'gêmeo/{x}', None) for x in (novo, oc(E).get(f"gêmeo/{v['id']}")) if x]
    return ef


# ---------- a peça que muda de id ----------
def _troca(x, a, b):
    if isinstance(x, str): return (b, True) if x == a else (x[:-len(a)] + b, True) if x.endswith('/' + a) else (x, False)
    if isinstance(x, (list, tuple)):
        L = [_troca(y, a, b) for y in x]; return [y for y, _ in L], any(m for _, m in L)
    if isinstance(x, dict):
        L = [(_troca(k, a, b), _troca(v, a, b)) for k, v in x.items()]; return {k[0]: v[0] for k, v in L}, any(k[1] or v[1] for k, v in L)
    return x, False


def muda_iid(E, velho, novo, ja=(), fora=('laco',), sem=()):
    """a peça troca de id: o que o mundo guarda com o id velho passa ao novo, no mesmo evento (`sem`: o que não vai com ela). -> efeitos"""
    ef = []; feito = {tuple(map(str, f[:3])) for f in ja if len(f) > 2}; O = oc(E)
    for k in sorted(O):
        if k == 'peca/' + velho: continue
        k2, a = _troca(k, velho, novo); v2, b = _troca(O[k], velho, novo)
        if a: ef += [poe(k, None), poe(k2, v2)]
        elif b: ef.append(poe(k, v2))
    pc = {k: v for k, v in (O.get('peca/' + velho) or {}).items() if k != 'tardia' and (k, v) != ('falha', 'tardia') and k not in sem}      # a que voltou ao fogo, ou subiu, não espera mais dia nenhum
    ef += [poe('peca/' + velho, None), poe('peca/' + novo, dict(_troca(copy.deepcopy(pc), velho, novo)[0], antes=velho))]
    for q, p in E['gente'].items():
        for k, v in (p.get('marca') or {}).items():
            if k in fora or ('pessoa', q, 'marca.' + k) in feito: continue
            v2, m = _troca(v, velho, novo)
            if m: ef.append(['pessoa', q, 'marca.' + k, 'poe', v2])
    return ef


def teto_segue(it, era):
    """a peça muda de categoria: os lugares de efeito a mais que ela tinha (o laço, a obra-prima, o molde) seguem"""
    import tabelas_oficio as O
    a = (it.pop('teto_efeitos', None) or 0) - O.efeitos_max(era)
    if a > 0: it['teto_efeitos'] = O.efeitos_max(it['cat']) + min(a, 2)


def tres_quartos(it): return math.ceil(.75 * it['dur'][1])


def segue_conserto(E, it):
    """o conserto que passou dos três quartos e parou antes do fim (o corpo cansou, ou se pediram menos pontos): enquanto a peça não se gastar, é o mesmo, e a unidade da matéria já entrou"""
    return it['dur'][0] > tres_quartos(it) and pm(E, it['id']).get('conserto') == it['dur'][0]


def teto_conserto(E, iid):
    """até quantos pontos a peça volta: a de nome, sem 1 da matéria dela na carga, só três quartos; a partida, nada"""
    it = _I(E)[iid]
    if not G.vale(E): return it['dur'][1]
    if pm(E, iid).get('partida'): return 0
    import materiais
    n = it.get('materia_de')
    if n not in materiais.MAT: return it['dur'][1]
    dono = it.get('dono'); c = (E['gente'].get(dono) or {}).get('carga') or {}
    return it['dur'][1] if c.get(materiais.chave(n), 0) >= 1 or segue_conserto(E, it) else tres_quartos(it)


# ---------- a peça de nome que muda de rumo ----------
def _atos(E, iid): return pm(E, iid).get('atos') or 0


def madura(E, iid):
    it = _I(E).get(iid) or {}
    return bool(G.vale(E) and it.get('cat') in TF.VIRADA and _atos(E, iid) >= TF.VIRADA[it['cat']])


def pode_virar(E, iid):
    it = _I(E)[iid]; r = pm(E, iid); vd = r.get('viradas') or []
    if not madura(E, iid) or r.get('partida'): return False
    return len(vd) < TF.VIDAS[it['cat']] and (not vd or _dia(E) - vd[-1] >= TF.ENTRE)


def espera(E, iid):
    """a peça espera por quem a leva: tem os atos, ainda pode virar hoje, não está no fogo, e há rumo que o comando faça. A MESA, a ficha, a lista e `cresce` perguntam aqui"""
    return pode_virar(E, iid) and not na_forja(E, iid) and bool(_rumos(E, iid))


def espera_nao(E, iid):
    """a peça com os atos que ainda assim não espera nada: o porquê, ou None"""
    it = _I(E)[iid]; vd = pm(E, iid).get('viradas') or []
    if not madura(E, iid) or espera(E, iid): return None
    if (oid := na_forja(E, iid)): return f'está no fogo, na obra {oid}'
    if pm(E, iid).get('partida'): return 'se partiu, e não muda mais'
    if len(vd) >= TF.VIDAS[it['cat']]: return f"já mudou {_E().tantos(len(vd), 'vez', 'vezes')}: é o que ela tinha"
    if vd and _dia(E) - vd[-1] < TF.ENTRE: return f'mudou há pouco: só volta a mudar no Dia {vd[-1] + TF.ENTRE}'
    return 'tem os atos, mas hoje não há o que aprender nem outra forma a tomar'


def apelido_de(E, iid):
    return pm(E, iid).get('apelido')


def _novo_iid(E, k=1): return f"i{E['itens']['seq'] + k:04d}"


def _refaz(E, iid, muda):
    """a peça vira outra, com os campos de nascença mudados: (novo_iid, efeitos)"""
    it = copy.deepcopy(_I(E)[iid]); it.pop('id', None); muda(it); novo = _novo_iid(E)
    ef = [['item', 'nasce', it], ['item', iid, 'some']]
    return novo, ef + muda_iid(E, iid, novo, fora=())


def ef_nome(k):
    """o nome do efeito como a mesa o diz (nunca a chave)"""
    import tabelas_efeitos as TEF
    return (TEF.EFEITOS.get(k) or TEF.LEGADO.get(k) or {}).get('nome') or str(k).replace('_', ' ')


def ef_diz(e, cat):
    """o efeito pelo nome e pelo que faz, na peça desta categoria"""
    import tabelas_efeitos as TEF
    k = str(e.get('chave'))
    if k not in TEF.EFEITOS: return ef_nome(k)
    return TEF.frase(k, cat, bool(e.get('cheio')), e.get('contra'))


def ef_lido(txt, chaves):
    """a chave que o jogador escreveu pelo nome (ou pela chave), entre as que valem agora; None se nenhuma"""
    import tabelas_efeitos as TEF
    t = TEF.chave(txt)
    return next((k for k in chaves if t == k or t == TEF.chave(ef_nome(k))), None)


def aprende_tres(E, iid, vez):
    """os três que ela pode aprender agora: os do catálogo que o gravador aceita no lugar de QUALQUER dos que ela tem, e que não pedem alvo"""
    import tabelas_efeitos as TEF, itens
    it = _I(E)[iid]; tem = [e for e in it.get('efeitos') or []]; efs = [str(e.get('chave')) for e in tem]
    def cabe(k):
        if k in efs or TEF.escolhe_nao(k) or TEF.EFEITOS[k].get('contra') or k not in itens.EFEITOS or it['tipo'] not in itens.EFEITOS[k][1]: return False
        return all(_E()._efeito_erro(dict(it, efeitos=[e for e in tem if e is not fora]), dict(chave=k), novo=True) is None for fora in tem)
    pool = [k for k in TEF.EFEITOS if tem and cabe(k)]
    R = _E().sorte_fixa(E, f"forja_alta|aprende|{iid}|{vez}"); R.shuffle(pool); return pool[:3]


# ---------- voltar ao fogo: a mesma peça, noutra forma ----------
def na_forja(E, iid):
    """a obra em que esta peça está quebrada para bater de novo, ou None"""
    return next((k for k, o in (E['itens'].get('obras') or {}).items() if o.get('oo') == 'reforja' and o.get('item') == iid), None) if iid else None


def no_reforco(E, iid):
    """a obra que reforça esta peça, ou None"""
    return next((k for k, o in (E['itens'].get('obras') or {}).items() if o.get('reforca') == iid), None) if iid else None


def _receita(it):
    """a matéria que a forma pede, por base"""
    import tabelas_oficio as O
    return {k.partition(':')[0]: n for k, n in O.materia(it['tipo'], it['cat'], it.get('forma') if it['tipo'] == 'foco' else it.get('familia'), it.get('material'), it.get('cobre')).items()}


def _leva(it, mat):
    """a matéria que forjar esta forma do zero leva, pela conta da obra: a de nome no corpo que é dela, a comum no resto"""
    import materiais
    rec = {f"{b}:{min(it['cat'], 2)}": n for b, n in _receita(it).items()}
    return (materiais._materia(rec, None, None, dict({k: it.get(k) for k in ('tipo', 'cat', 'familia', 'material', 'cobre', 'forma')}, materia_de=mat)) if mat else None) or rec


def _forma_diz(it):
    if it['tipo'] == 'armadura': return ('elmo' if it.get('cobre') == ['cabeça'] else 'armadura') + ' de ' + str(it.get('material'))
    return it['tipo'] if it['tipo'] == 'escudo' else str(it.get('familia') or it.get('forma'))


def _noutra(it, sai, campos):
    """a peça sem o efeito que sai, com a forma nova"""
    x = {k: copy.deepcopy(v) for k, v in it.items() if k not in ('familia', 'material', 'cobre', 'forma', 'tipo') and not (k == 'talhe' and campos['tipo'] != 'armadura')}
    return dict(x, **campos, efeitos=[dict(y) for y in it.get('efeitos') or [] if y.get('chave') != sai])


def formas(E, it, sai):
    """o que esta peça pode virar, perdendo o efeito `sai`: {o nome da forma: (os campos, {matéria a mais: n})}. A forma nova tem de levar a mesma matéria, aceitar a matéria de nome e todos os efeitos que ficam"""
    import tabelas_oficio as O, tabelas_mundo as W, materiais
    if it['tipo'] == 'arma': C = [dict(tipo='arma', familia=f) for f in O.MATERIA_ARMA]
    elif it['tipo'] in ('armadura', 'escudo'):
        C = [dict(tipo='armadura', material=m, cobre=c) for m in O.MATERIA_ARMADURA for c in (['cabeça'], ['tronco', 'braços', 'pernas'])] + [dict(tipo='escudo')]
    elif it['tipo'] == 'foco': C = [dict(tipo='foco', forma=f) for f in W.MATERIA_FOCO]
    else: return {}
    tinha = _receita(it); mat = it.get('materia_de'); mat = mat if mat in materiais.MAT else None; e = _E(); out = {}
    corpo = materiais.MAT[mat]['base'] if mat and materiais.entra(it['tipo'], materiais._forma(it), mat)[2] else None      # a matéria de nome que é o corpo da peça tem de caber no corpo da nova
    for campos in C:
        x = _noutra(it, sai, campos)
        if _forma_diz(x) == _forma_diz(it): continue
        pede = _receita(x)
        if not (set(pede) & set(tinha)) or corpo and corpo not in pede or mat and materiais.nega(x, mat): continue
        if any(y.get('chave') in ('critico_19', 'sangra') or e._efeito_erro(x, y) for y in x['efeitos']): continue
        agora, era = _leva(x, mat), _leva(it, mat); out[_forma_diz(x)] = (campos, {b: n - era.get(b, 0) for b, n in agora.items() if n > era.get(b, 0)})
    return out


def _reforja_blocos(it, bens=()):
    """um terço da obra de forjar, e mais um nono dela por unidade de matéria que a forma nova pede a mais; nunca mais do que forjar do zero"""
    import tabelas_oficio as O
    n = O.blocos(it['cat']); return max(1, min(n, n // 3 + n // 9 * sum(q for b, q in dict(bens).items() if ':' in b)))


def _mao_pede(it):
    import tabelas_oficio as O
    return O.MAO_DA_OBRA[min(it['cat'], len(O.MAO_DA_OBRA) - 1)]


def _guias(E, pid, it):
    """{quem tem a mão desta obra, está aqui e aceita guiar: a prata por bloco}: o jornal de quem serve na bancada"""
    import oficio, gente, tabelas_oficio as O, tabelas_mundo as W
    of = oficio.oficio_de(it); lid = E['gente'][pid].get('lugar')
    return {k: W.SALARIO[O.jornal_grau(oficio.mao(q, of), q.get('grau_oficio', 'diarista'))] for k, q in sorted(E['gente'].items())
            if k != pid and q.get('estado') == 'vivo' and q.get('lugar') == lid and not q.get('jogador') and oficio.mao(q, of) >= _mao_pede(it) and gente.opiniao(E, k, pid)[0] >= 0}


def _guia_nao(E, pid, o):
    """a obra de volta ao fogo que anda com a mão de outro: o porquê de ela não andar agora, ou None"""
    por = o.get('por'); it = _I(E).get(o.get('item') or '')
    if not por or not it: return None
    G_ = _guias(E, pid, it); q = E['gente'].get(por) or {}; nm = q.get('nome', 'quem guiava')
    troca = f"`forja_alta.py cresce {it['id']} reforja por PESSOA` chama outra mão ({_guias_diz(E, G_) or 'ninguém aqui a tem'}); `oficio.py larga {o['id']}` devolve a peça como era"
    if por not in G_: return f"{nm} {'morreu' if q.get('estado') != 'vivo' else 'não está aqui, ou já não quer guiar'}, e a obra pede essa mão. {troca}"
    if E['gente'][pid].get('moedas', 0) < o['por_paga']: return f"{nm} cobra {o['por_paga']} de prata por bloco, e você tem {E['gente'][pid].get('moedas', 0)}. {troca}"
    return None


def _guias_diz(E, G_): return ', '.join(f"{E['gente'][k]['nome']} ({k}), {v} de prata por bloco" for k, v in G_.items())


def _refeita(E, it, sai, campos, bens):
    """a peça como sai do fogo: a praça a paga pelo tamanho que ela tinha, se era menor (o fogo não cria preço), e a conta do metal que ela levou cresce com o que entrou"""
    import tabelas_mundo as W
    x = _noutra(it, sai, campos); v = min(it.get('vale_peso') or 99, W.peso_do_item(it))
    if it.get('vale_peso') or v < W.peso_do_item(x): x['vale_peso'] = v
    if isinstance(it.get('obra_levou'), dict): x['obra_levou'] = {k: it['obra_levou'].get(k, 0) + bens.get(k, 0) for k in {**it['obra_levou'], **bens}}
    return x


def _fica_diz(E, pid, it, ve=0):
    """o que o fogo não conserta, dito antes: o desgaste e a trinca"""
    import oficio
    t = pm(E, it['id']).get('trinca'); ve = max(ve, oficio.mao(E['gente'][pid], 'forja')) >= 3
    return (f"O fogo não conserta: o desgaste fica ({it['dur'][0]} de {it['dur'][1]} de durabilidade)" + ('.' if ve and not t else ', e a trinca no miolo também.' if ve else ', e a trinca no miolo, se houver, também.'))


def c_reforja(E, pid, iid, resto):
    """`forja_alta.py cresce IID reforja [EFEITO QUE SAI em FORMA [por PESSOA] [sim]]`: sem o fim, a lista; com a forma, a conta inteira; com sim, abre a obra"""
    import oficio, materiais, mercado, tabelas as T
    e = _E(); it = _I(E)[iid]; p = E['gente'][pid]; efs = [str(x.get('chave')) for x in it.get('efeitos') or []]; of = oficio.oficio_de(it)
    if not efs: sys.exit(f"{it['nome']} não tem efeito nenhum, e o fogo cobra um. Nada mudou.")
    F_ = {k: formas(E, it, k) for k in efs}; resto = list(resto); G_ = _guias(E, pid, it); minha = oficio.mao(p, of) >= _mao_pede(it)
    custa = lambda bens, curto=False: ''.join(f" +{q} de {e.nome_bem(b, p).partition(' (')[0] if curto else e.nome_bem(b, p)}" for b, q in bens.items())
    como = f"`forja_alta.py cresce {iid} reforja EFEITO QUE SAI em FORMA`"
    pede = f"A obra pede mão de {T.MAESTRIAS[_mao_pede(it)]} em {of}: " + ('a sua serve.' if minha else 'a sua não chega; quem a tem aqui: ' + (_guias_diz(E, G_) + ' (ponha `por PESSOA` no fim do comando)' if G_ else 'ninguém') + '.')
    if not any(F_.values()): sys.exit(f"{it['nome']} não tem outra forma: nenhuma leva a mesma matéria e aceita os efeitos que ficariam. Nada mudou.")
    if not resto:
        L = [f"{it['nome']} ({_forma_diz(it)}) quebra-se e bate-se de novo: obra pesada, sem dado. Ficam o nome, a história e a essência; vai-se o efeito que você escolher, o laço volta a zero, e a bainha e o forro se perdem.", _fica_diz(E, pid, it), pede]
        juntos = {}
        for k in efs: juntos.setdefault(', '.join(f"{f} ({e.tantos(_reforja_blocos(it, b), 'bloco')}{',' + custa(b, True) if b else ''})" for f, (_, b) in F_[k].items()), []).append(ef_nome(k))      # os efeitos que deixam as mesmas formas numa linha só
        L += [f"  sai {' ou '.join(ks)}: pode virar " + (fs or 'nada (um dos outros efeitos não cabe em forma nenhuma)') for fs, ks in juntos.items()]
        q = next(k for k in efs if F_[k])
        return '\n'.join(L + [f"{como} mostra a conta inteira (por exemplo: {ef_nome(q)} em {next(iter(F_[q]))})"])
    sim = materiais.raso(resto[-1]) == 'sim'; resto = resto[:-1] if sim else resto; por = None
    if len(resto) > 1 and 'por' in (R_ := [materiais.raso(x) for x in resto])[1:]:
        k = len(R_) - 1 - R_[::-1].index('por'); quem = materiais.raso(' '.join(resto[k + 1:])); resto = resto[:k]
        por = next((q for q in G_ if quem in (materiais.raso(q), materiais.raso(E['gente'][q]['nome']))), None)
        if not por: sys.exit(f"diga quem guia a obra: {_guias_diz(E, G_) or 'ninguém aqui tem a mão que ela pede'}. Nada mudou.")
    par = None
    for i in range(1, len(resto)):
        if materiais.raso(resto[i]) == 'em' and (k := ef_lido(' '.join(resto[:i]), efs)): par = (k, next((f for f in F_[k] if materiais.raso(f) == materiais.raso(' '.join(resto[i + 1:]))), None))
    if not par: sys.exit(f"diga o efeito que ela perde ({', '.join(map(ef_nome, efs))}) e a forma: {como}. Nada mudou.")
    sai, forma = par
    if not forma: sys.exit(f"sem {ef_nome(sai)}, ela pode virar: {', '.join(F_[sai]) or 'nada'}. Nada mudou.")
    campos, bens = F_[sai][forma]; n = _reforja_blocos(it, bens); r = pm(E, iid); lid = p['lugar']; falta = [f"{q - (p.get('carga') or {}).get(b, 0)} de {e.nome_bem(b, p)}" for b, q in bens.items() if (p.get('carga') or {}).get(b, 0) < q]
    if not sim:
        import tabelas_oficio as O_
        nova = _refeita(E, it, sai, campos, bens); v0 = mercado.valor(it); v1 = mercado.valor(nova); c0, c1 = (O_.conserto_pago(it['cat'], 10, oficio.peso_preco(x)) for x in (it, nova))
        L = [f"{it['nome']}: de {_forma_diz(it)} a {forma}, sem {ef_nome(sai)} (não volta). {e.tantos(n, 'bloco')} de obra pesada{', com' + custa(bens) if bens else ''}{' (falta ' + ', '.join(falta) + ')' if falta else ''}. O laço volta a zero, e a bainha e o forro se perdem.",
             _fica_diz(E, pid, it, 9 if por else 0), f"Na praça, vale hoje {v0:.0f} de prata; de volta do fogo, {v1:.0f}" + (': a loja paga pela peça que ela foi, não pelo tamanho novo.' if v1 >= v0 - .5 else ', pelo tamanho novo.') + f" O conserto pago segue o mesmo preço: 10 pontos custam {c1} de prata" + (', como hoje.' if c0 == c1 else f' (hoje, {c0}).'),
             f"{E['gente'][por]['nome']} guia a sua mão e cobra {G_[por]} de prata a cada bloco: {G_[por] * n} ao todo. Sem {E['gente'][por]['nome']} por perto, a obra não anda." if por else pede]
        return '\n'.join(L + ["Para abrir a obra, o mesmo comando com `sim` no fim." if minha or por else "Sem a mão, a obra não abre."])
    if (nao := pode_vestir(E, pid, iid)): sys.exit(f'{nao}. Nada mudou.')
    if (pr := r.get('prometida')) and pr['ate'] >= _dia(E): sys.exit(f"ela está prometida a {(E['gente'].get(pr['quem']) or {}).get('nome', 'alguém')}. Nada mudou.")
    if e.onde(E, pid) != lid or oficio.banca_dele(E, pid, lid, of) is None: sys.exit('volta ao fogo só numa oficina. Nada mudou.')
    if (nao := ocupada_nao(E, iid)): sys.exit(nao)
    if oficio.obras_de(E, pid): sys.exit('há uma obra aberta: feche-a ou largue-a (`oficio.py larga ID`) antes. Nada mudou.')
    if not minha and not por: sys.exit(f"{pede} Nada mudou.")
    if falta: sys.exit(f"falta {', '.join(falta)}. Nada mudou.")
    reg = dict(quem=pid, lugar=lid, tipo='outro', oo='reforja', nome=f"{it['nome']} de volta ao fogo", oficio=of, cat=it['cat'], blocos=0, pede=n, materia=bens, nucleo=None, item=iid, op=dict(sai=sai, forma=forma), **(dict(por=por, por_paga=G_[por]) if por else {}))
    if (nao := G.primeiro('obra.recusa', E, pid, reg)): sys.exit(nao)
    e.aplica(E, oficio.evento_de(of, 'outro'), [['pessoa', pid, 'carga.' + b, 'soma', -q] for b, q in bens.items()] + ([['item', iid, 'uso', 'poe', None]] if it.get('uso') else []) + [['obra', 'abre', reg]], onde=lid, quem=[pid], texto=f"{p['nome']} quebra {it['nome']} para bater de novo")
    oid = sorted(oficio.obras_de(E, pid))[-1]
    return f"{it['nome']} vai ao fogo para sair {forma}, sem {ef_nome(sai)}: {e.tantos(n, 'bloco')}{', com' + custa(bens) if bens else ''}{f', pela mão de ' + E['gente'][por]['nome'] + f', {G_[por]} de prata por bloco' if por else ''}. Quando fechar, o laço vai a zero{', a bainha se perde' if pm(E, iid).get('bainha') else ''}{', o forro se perde' if pm(E, iid).get('mao2') else ''}. Até fechar, não se usa nem se vende; largar a obra devolve a peça como era{' (a matéria a mais só volta se nenhum bloco andou)' if bens else ''}. `oficio.py continua {oid}`."


def _troca_guia(E, pid, iid, oid, resto):
    """`cresce IID reforja por PESSOA` com a obra aberta: outra mão guia dali em diante"""
    import materiais
    it = _I(E)[iid]; G_ = _guias(E, pid, it); q = materiais.raso(' '.join(resto)); por = next((k for k in G_ if q in (materiais.raso(k), materiais.raso(E['gente'][k]['nome']))), None); o = E['itens']['obras'][oid]
    if not o.get('por'): sys.exit('esta obra anda pela sua mão. Nada mudou.')
    if not por: sys.exit(f"diga quem guia a obra: {_guias_diz(E, G_) or 'ninguém aqui tem a mão que ela pede'}. Nada mudou.")
    _E().aplica(E, 'forjar', [['obra', oid, 'por', 'poe', por], ['obra', oid, 'por_paga', 'poe', G_[por]]], onde=E['gente'][pid]['lugar'], quem=[pid, por], texto=f"{E['gente'][por]['nome']} passa a guiar a obra {oid}")
    return f"{E['gente'][por]['nome']} guia a obra {oid} dali em diante: {G_[por]} de prata a cada bloco, {_E().tantos(o['pede'] - o['blocos'], 'bloco')} por fazer."


def _remata_reforja(E, o):
    """os blocos fecharam: a peça sai noutra forma (id novo), com o nome, a história e a essência. Sem dado"""
    import oficio, bancada
    e = _E(); pid = o['quem']; iid = o['item']; it = _I(E).get(iid); p = E['gente'][pid]; larga = f"(`oficio.py larga {o['id']}` fecha a obra)"
    if not it or it.get('dono') != pid: sys.exit(f'a peça desta obra mudou de mão ou saiu do Livro: ela não fecha {larga}')
    sai, forma = o['op']['sai'], o['op']['forma']; F_ = formas(E, it, sai)
    if forma not in F_: sys.exit(f"{it['nome']} já não aceita a forma de {forma} {larga}")
    era = _forma_diz(it)
    def muda(x):
        velho = copy.deepcopy(x); n = _refeita(E, x, sai, F_[forma][0], o.get('materia') or {}); x.clear(); x.update(n)
        if velho['nome'] == bancada._padrao(velho): x['nome'] = bancada._padrao(x)      # quem não tem nome próprio diz o que é
        x['historia'] = list(x.get('historia') or []) + [f"Dia {_dia(E)}: voltou ao fogo; era {era}, é {forma}"]
    novo, ef = _refaz(E, iid, muda); r = pm(E, iid)
    m = {k: v for k, v in ((p.get('marca') or {}).get('laco') or {}).items() if k not in (iid, novo)}
    ef += [poe(f'peca/{novo}.viradas', list(r.get('viradas') or []) + [_dia(E)]), ['pessoa', pid, 'marca.laco', 'poe', m]] + [poe(f'peca/{novo}.{k}', None) for k in ('mao2', 'bainha') if r.get(k)] + [['obra', o['id'], 'fecha']]
    nome = it['nome']; e.aplica(E, oficio.evento_de(o['oficio'], 'outro'), ef, onde=o['lugar'], quem=[pid], texto=f"{p['nome']} bate de novo {nome}: era {era}, é {forma}")
    it = _I(E)[novo]
    return dict(fim='refeita', item=novo, rolagem=None, texto=f"{it['nome']} sai do fogo: era {era}, agora é {forma} ({novo}), com {it['dur'][0]} de {it['dur'][1]} de durabilidade, como entrou. Perdeu {ef_nome(sai)}; o laço volta a zero" + (', e a bainha e o forro se foram' if r.get('mao2') or r.get('bainha') else '') + '. O nome, a história e a essência ficaram.' + (f" A quem guiou foram {o['guia_pago']} de prata ao todo." if o.get('guia_pago') else ''))


def _herda(E, pid, iid, resto):
    """a peça que veio de um morto: guardar (28 dias parada, e o laço DELE passa) ou tomar (já, do zero). -> (efeitos, o que se diz)"""
    import tabelas_bancada as B
    q = next((x for x in resto if x in ('guardar', 'tomar')), None); it = _I(E)[iid]; r = pm(E, iid); I = _I(E)
    if not r.get('herdada'): sys.exit('ela não lhe veio de um morto. Nada mudou.')
    if not q: sys.exit(f'herda pede guardar ou tomar: `forja_alta.py cresce {iid} herda guardar`. Nada mudou.')
    meu = {k: v for k, v in ((E['gente'][pid].get('marca') or {}).get('laco') or {}).items() if k != iid and (I.get(k) or {}).get('dono') == pid}
    morto = E['gente'].get(r['herdada']) or {}; lm = ((morto.get('marca') or {}).get('laco') or {}).get(iid)
    if q == 'tomar': return [poe(f'peca/{iid}.herdada', None), ['pessoa', pid, 'marca.laco', 'poe', meu]], f"{it['nome']}: você a usa já; o laço com quem morreu não passa."
    ef = [poe(f'peca/{iid}.luto', _dia(E) + 28), poe(f'peca/{iid}.herdada', None)] + ([['item', iid, 'uso', 'poe', None]] if it.get('uso') else [])
    if not isinstance(lm, dict): return ef, f"{it['nome']}: 28 dias de luto, sem usar (até o Dia {_dia(E) + 28}). {morto.get('nome', 'Quem morreu')} não tinha laço com ela: não há o que passar."
    if len(meu) >= B.LACO_PEGA:
        sys.exit(f"o laço de {morto['nome']} não tem onde caber: você já tem com {' e '.join(f'''{I[k]['nome']} ({k})''' for k in meu)}, e são {B.LACO_PEGA} por pessoa. Largue um (`bancada.py larga ITEM`) e guarde depois, ou tome. Nada mudou.")
    return ef + [['pessoa', pid, 'marca.laco', 'poe', {**meu, iid: copy.deepcopy(lm)}]], f"{it['nome']}: 28 dias de luto, sem usar (até o Dia {_dia(E) + 28}); o laço de {morto['nome']} passa inteiro: {B.LACO_NOME[lm.get('grau', 0)]}, {lm.get('n', 0)} pontos."


def _fogo_velho(E, it): return (_outra(forja_saga, '_mitica', E, it) or {}).get('fogo') == 'velho'


def _rumos(E, iid):
    """o que esta peça pode de verdade, pela mesma conta que o comando faz: {'aprende': True, 'reforja': 'de X a Y blocos de obra'}"""
    it = _I(E)[iid]; out = {}
    if _fogo_velho(E, it): return out
    if aprende_tres(E, iid, len(pm(E, iid).get('viradas') or []) + 1): out['aprende'] = True
    B_ = sorted({_reforja_blocos(it, b) for x in it.get('efeitos') or [] for _, b in formas(E, it, str(x.get('chave'))).values()})
    if B_: out['reforja'] = (_E().tantos(B_[0], 'bloco') if len(B_) == 1 else f'de {B_[0]} a {B_[-1]} blocos') + ' de obra, conforme a forma'
    return out


def c_cresce(E, pid, a):
    if not G.vale(E): sys.exit('nada disso aqui. Nada mudou.')
    e = _E(); p = E['gente'][pid]
    iid = a[0] if a else None; it = _I(E).get(iid or '')
    if not it or it.get('dono') != pid: sys.exit('diga uma peça sua: `forja_alta.py cresce IID`. Nada mudou.')
    if it.get('cat') not in TF.VIRADA: sys.exit('só a peça Épica, Única ou Lendária muda de rumo. Nada mudou.')
    if len(a) > 1 and a[1] in ('aprende', 'reforja') and _fogo_velho(E, it): sys.exit(f"{it['nome']} nasceu no Fogo que Não Apagou: nunca muda. Nada mudou.")
    r = pm(E, iid)
    if len(a) == 1:
        if not madura(E, iid): return f"{it['nome']} ainda não espera nada de você."
        if (oid := na_forja(E, iid)): return f"{it['nome']} está quebrada no fogo, na obra {oid} (`oficio.py continua {oid}`): só muda de rumo depois de sair."
        L = [f"{it['nome']} {'espera por você' if espera(E, iid) else espera_nao(E, iid)} (vidas: {len(r.get('viradas') or [])} de {TF.VIDAS[it['cat']]})."]
        vd = r.get('viradas') or []; muda = pode_virar(E, iid); podem = _rumos(E, iid) if muda else {}
        for k, d in TF.RUMOS.items():
            if k == 'herda' and not r.get('herdada') or k in ('aprende', 'reforja') and k not in podem: continue      # só o que ela pode hoje
            tempo = f" {podem[k][0].upper() + podem[k][1:]}. {_fica_diz(E, pid, it)}" if k == 'reforja' else ''
            L.append(f"  {k}: {d['nome']}. {d['faz']}. O preço: {d['defeito']}.{tempo} `forja_alta.py {d['tela']}`".replace('IID', iid) + (f" ({d['mostra']})" if d.get('mostra') else ''))
        if not muda: L.append('  Aprender e voltar ao fogo: ' + ('ela se partiu.' if r.get('partida') else 'ela já mudou o que podia na vida.' if len(vd) >= TF.VIDAS[it['cat']] else f'só a partir do Dia {vd[-1] + TF.ENTRE}.'))
        elif not podem: L.append('  Aprender e voltar ao fogo: ' + ('ela nasceu no Fogo que Não Apagou, e nunca muda.' if _fogo_velho(E, it) else 'não há outro efeito nem outra forma que caiba nela.'))
        return '\n'.join(L)
    rumo = a[1]
    if rumo == 'ultimo':
        q = a[2] if len(a) > 2 else None
        if q not in ('sim', 'nao'): sys.exit(f'diga sim ou nao: `forja_alta.py cresce {iid} ultimo sim`. Nada mudou.')
        e.aplica(E, 'forjar', [poe(f'peca/{iid}.ultimo', q == 'sim')], onde=p['lugar'], quem=[pid], texto=f"{p['nome']} decide o que {it['nome']} fará por ele")
        return f"{it['nome']}: " + ('no golpe que mataria você, ou alguém do seu lado colado em você, ela se parte no lugar (uma vez na vida, e a peça se perde; pede o laço no grau 2).' if q == 'sim' else 'ela não se parte por ninguém.')
    if (oid := na_forja(E, iid)) and rumo == 'reforja' and len(a) > 3 and a[2] == 'por': return _troca_guia(E, pid, iid, oid, a[3:])
    if (oid := na_forja(E, iid)): sys.exit(f"{it['nome']} está quebrada no fogo, na obra {oid} (`oficio.py continua {oid}`). Nada mudou.")
    if rumo not in ('aprende', 'reforja', 'herda'): sys.exit('os rumos: aprende, reforja, herda, ultimo. Nada mudou.')
    if it['cat'] >= 3 and not pode_virar(E, iid) and rumo != 'herda': sys.exit('ela não está pronta para mudar de rumo, ou já mudou o que podia. Nada mudou.')
    vd = list(r.get('viradas') or []) + [_dia(E)]; lid = p['lugar']
    efs = [str(x.get('chave')) for x in it.get('efeitos') or []]
    ditos = '; '.join(ef_diz(x, it['cat']) for x in it.get('efeitos') or []) or 'nenhum'
    if rumo == 'aprende':
        tres = aprende_tres(E, iid, len(vd))
        if not tres: sys.exit(f"{it['nome']} não tem o que trocar: não há outro efeito que caiba no lugar dos dela. Nada mudou.")
        lista = '\n'.join('  entra: ' + ef_diz(dict(chave=k), it['cat']) for k in tres)
        como = f"`forja_alta.py cresce {iid} aprende SAI ENTRA` (pelo nome: {ef_nome(efs[0])} / {ef_nome(tres[0])})"
        if len(a) < 4: return f"Sai um dos que ela tem ({ditos}); entra um destes três:\n{lista}\n{como}"
        rest = a[2:]; par = next(((s_, t_) for n in range(1, len(rest)) if (s_ := ef_lido(' '.join(rest[:n]), efs)) and (t_ := ef_lido(' '.join(rest[n:]), tres))), None)
        if not par: sys.exit(f"o que sai tem de estar nela ({', '.join(map(ef_nome, efs))}), e o que entra num dos três ({', '.join(map(ef_nome, tres))}). Nada mudou.")
        sai, entra = par
        ef = [['item', iid, 'efeito', 'tira', sai], ['item', iid, 'efeito', 'junta', dict(chave=entra)], ['item', iid, 'historia', 'junta', f"Dia {_dia(E)}: aprendeu {ef_nome(entra)}"], poe(f'peca/{iid}.viradas', vd)]
        txt = f"{it['nome']} aprende: {ef_diz(dict(chave=entra), it['cat'])}. Perde {ef_nome(sai)}."
    elif rumo == 'reforja': return c_reforja(E, pid, iid, a[2:])
    else: ef, txt = _herda(E, pid, iid, a[2:])
    e.aplica(E, 'forjar', ef, onde=lid, quem=[pid], texto=f"{it['nome']} muda de rumo")
    return txt


@G.em('heranca', 95)
def _heranca_(E, morto, herdeiro):
    if not G.vale(E): return []
    return [poe(f'peca/{i}.herdada', morto) for i, it in _I(E).items() if it.get('cat') in TF.VIRADA and (it.get('dono') == morto or not it.get('dono') and it.get('solto') and it.get('corpo') == morto) and madura(E, i)]      # só o que veio do morto


@G.em('morte', 95)
def _morte(E, pid):
    if not G.vale(E): return []
    ef = [poe('falha/' + k, None) for k, v in vivas(E, pid).items() if v.get('k') in ('caco', 'torrao')]
    if ef: ap_mole(E, 'variedade', ef, texto='(segredo do Mestre) o que era do morto se perde')
    x = _outra(forja_saga, 'morreu', E, pid)      # efeitos
    if x: ap_mole(E, 'variedade', x, texto='(segredo do Mestre) o morto deixa coisas')
    return list(_outra(forja_outros, 'morreu', E, pid) or [])      # linhas


def pode_vestir(E, pid, iid):
    """(ato.vestir pergunta) a peça que está com outra mão, ou de luto"""
    if not G.vale(E): return None
    r = pm(E, iid)
    if (oid := na_forja(E, iid)): return f'ela está quebrada no fogo, na obra {oid}'
    if r.get('com') and r['com'] != pid: return f"ela está com {(E['gente'].get(r['com']) or {}).get('nome', 'outra pessoa')} até a entrega"
    if r.get('luto', 0) > _dia(E): return f"ela está de luto até o Dia {r['luto']}"
    if r.get('partida'): return 'ela está partida para sempre'
    return None


@G.em('venda.recusa', 40)
def _venda(E, pid, iid, a_quem):
    if not G.vale(E): return None
    r = pm(E, iid)
    if (oid := na_forja(E, iid)): return f'a peça está quebrada no fogo, na obra {oid}'
    if r.get('com') and r['com'] != pid: return f"a peça está com {(E['gente'].get(r['com']) or {}).get('nome', 'outra pessoa')} até a entrega"
    pr = r.get('prometida')
    if pr and pr['ate'] >= _dia(E) and a_quem != pr['quem']: return f"ela está prometida a {(E['gente'].get(pr['quem']) or {}).get('nome', 'alguém')}, que deu o sinal (`forja_alta.py entrega {iid}`)"
    return None


def c_entrega(E, pid, a):
    if not G.vale(E): sys.exit('nada disso aqui. Nada mudou.')
    e = _E(); iid = a[0] if a else None; it = _I(E).get(iid or ''); pr = pm(E, iid).get('prometida') if it else None
    if not it or it.get('dono') != pid or not pr: sys.exit('diga uma peça sua prometida a alguém. Nada mudou.')
    q = pr['quem']; p = E['gente'][pid]
    if __import__('ramos_oficio').neve_fechada(E, iid): sys.exit('obra de neve não se vende: só se dá de presente. Nada mudou.')      # (variedade)
    if (nao := pode_vestir(E, pid, iid)) and not pm(E, iid).get('luto'): sys.exit(f'{nao}. Nada mudou.')
    if E['gente'][q]['estado'] != 'vivo' or e.onde(E, q) != e.onde(E, pid): sys.exit(f"{E['gente'][q]['nome']} não está aqui. Nada mudou.")
    v = pr['resto']
    if E['gente'][q].get('moedas', 0) < v: sys.exit(f"{E['gente'][q]['nome']} não tem hoje o resto ({v} de prata) e não leva. A peça fica com você até o prazo. Nada mudou.")
    e.aplica(E, 'forjar', [['pessoa', q, 'moedas', 'soma', -v], ['pessoa', pid, 'moedas', 'soma', v], ['item', iid, 'uso', 'poe', None], ['item', iid, 'dono', 'poe', q], poe(f'peca/{iid}.prometida', None)],
             onde=p['lugar'], quem=[pid], texto=f"{p['nome']} entrega {it['nome']} a {E['gente'][q]['nome']}")
    return f"{E['gente'][q]['nome']} leva {it['nome']} e paga o resto: {v} de prata."


# ---------- na luta ----------
@G.em('ficha.gente', 95)
def _ficha_gente(E, p, F):
    if not G.vale(E): return
    pid = p.get('id') if p.get('id') in E['gente'] else next((k for k, q in E['gente'].items() if q is p), None)
    if not pid: return
    frio = []; fria = False; ult = None
    laco = ((p.get('marca') or {}).get('laco') or {})
    for i, it in _I(E).items():
        if it.get('dono') != pid or not it.get('uso'): continue
        if it.get('assenta') == 'frio' and it.get('nucleo_de'): frio.append(i)
        r = oc(E).get('peca/' + i) or {}
        if r.get('falha') == 'fria': fria = True
        if it.get('cat', 0) >= 3 and (laco.get(i) or {}).get('grau', 0) >= 2 and not r.get('partida') and it.get('dur', [1])[0] > 0 and (r.get('ultimo') or not p.get('jogador')): ult = i      # o dele só se ele deixou
    if frio: F['fa_frio'] = frio
    if fria: F['fa_fria'] = 1
    if ult and not (p.get('marca') or {}).get('fa_ultimo'): F['fa_ult'] = ult; F['fa_pid'] = pid


@G.em('luta.abre', 95)
def _abre(S):
    for f in S['L']:
        if not f.get('fa_fria'): continue
        for g in S['L']:
            if g['lado'] == f['lado'] and abs(g.get('x', 0) - f.get('x', 0)) <= 1 and g.get('nuc'): g['nuc'] = []


@G.em('luta.golpeou', 95)
def _golpeou(S, a, e, w, dano, parte):
    if not e.get('fa_frio') or not (S.get('gv') or {}).get('crit') or not e.get('nuc'): return
    import luta
    if luta.D(4) == 1:
        e['nuc'] = [n for n in e['nuc'] if n.get('iid') not in e['fa_frio']]
        luta.diz(S, f"  o que estava preso a frio em {e['nome']} se solta até o fim da luta")


@G.em('luta.caiu', 95)
def _ultimo(S, e):
    if e.get('estado') != 'morto' or S.get('duelo') or e.get('segurou'): return
    guard = e if e.get('fa_ult') else next((g for g in S['L'] if g is not e and g['lado'] == e['lado'] and g.get('estado') == 'pe' and g.get('fa_ult') and abs(g.get('x', 0) - e.get('x', 0)) <= 1), None)
    if not guard: return
    import luta
    e['estado'] = 'caido'; e['morte'] = [3, 0]; e['pv'] = max(1, e.get('pv', 1)); e['sangra'] = None
    guard.setdefault('fa_partiu', guard.pop('fa_ult'))
    e['fa_salvo'] = 1
    luta.diz(S, f"  {e['nome']} devia morrer. A peça de {guard['nome']} recebe o golpe e se parte: {e['nome']} cai, e respira")


@G.em('luta.depois', 95)
def _depois(E, S):
    if not G.vale(E): return []
    L = []; ef = []; e = _E(); hoje = _dia(E); prontas = []
    for f in S['L']:
        pid = f.get('fa_pid') or f.get('id')
        if pid not in E['gente']: continue
        if f.get('fa_partiu') and f['fa_partiu'] in _I(E):
            i = f['fa_partiu']; it = _I(E)[i]
            ef += [poe(f'peca/{i}.partida', dict(d=hoje)), ['item', i, 'dur', 'soma', -it['dur'][0]], ['pessoa', pid, 'marca.fa_ultimo', 'poe', hoje]]
            L.append(f"{it['nome']} se partiu para sempre.")
    # os atos das peças de nome: quem derrubou alguém à altura, com a peça em uso
    for f in S['L']:
        pid = f.get('fa_pid') or f.get('id')
        if pid not in E['gente'] or f.get('bicho'): continue
        caidos = [o for o in S['L'] if o['lado'] != f['lado'] and o.get('estado') == 'morto' and o.get('agressor') == f['nome']]
        if not caidos: continue
        cat_o = max(o.get('cat_corpo') or min(5, (o.get('nivel') or 0) // 8) for o in caidos)
        for i, it in _I(E).items():
            if it.get('dono') != pid or not it.get('uso') or it.get('cat') not in TF.VIRADA or cat_o < it['cat'] - 0: continue
            n = _atos(E, i) + 1; ef.append(poe(f'peca/{i}.atos', n))
            if n == 2 and not apelido_de(E, i):
                nome = f"a de {caidos[0]['nome']}"; ef.append(poe(f'peca/{i}.apelido', nome)); L.append(f"Quem viu chama {it['nome']} de \"{nome}\".")
            if n == TF.VIRADA[it['cat']] and E['gente'][pid].get('jogador'): prontas.append(i)
        # a trinca calada: abaixo da metade, a primeira vez, perde um quarto
    for i, it in _I(E).items():
        r = oc(E).get('peca/' + i) or {}
        if r.get('trinca') and not r['trinca'].get('foi') and it.get('dur') and it['dur'][0] < it['dur'][1] / 2:
            q = max(1, int(it['dur'][1] * TF.TRINCA))
            ef += [poe(f'peca/{i}.trinca', dict(r['trinca'], foi=hoje)), ['item', i, 'dur_max', 'soma', -q]]
            L.append(f"A trinca de {it['nome']} abre: perde {q} de durabilidade para sempre.")
    if ef: ap_mole(E, 'variedade', ef, texto='(segredo do Mestre) o que a luta deixou nas peças de nome')
    return L + [f"{_I(E)[i]['nome']} espera por você: `forja_alta.py cresce {i}`." for i in prontas if espera(E, i)]


# ---------- a tela ----------
def _pediu_diz(E, pid, it):
    """o que o bicho desta peça pediu na bancada, a quem o ouviu e ainda não sabe a vontade inteira (a linha de nucleos diz "?")"""
    k = it.get('nucleo_de')
    if not k: return None
    import nucleos, caderno
    p = E['gente'].get(pid) or {}; esp = nucleos.especie_de(k)
    return f"O que está dentro dela pediu, na bancada: {nucleos.quer_de(k)}." if esp and not nucleos.sabe(p, k, 'quer') and caderno.sabe(p, f'nuc/{esp}@pede') else None


@G.em('peca.mostra', 40)
def _mostra_peca(E, it, pid):
    if not G.vale(E) or not it.get('id'): return []
    r = pm(E, it['id']); L = []; D = dict(TF.FALHAS)
    if r.get('apelido'): L.append(f"Chamam-na \"{r['apelido']}\".")
    if r.get('falha') in D: d = D[r['falha']]; L.append(f"{_grande(d['nome'])}: {d['regra']}.")
    if (x := _pediu_diz(E, pid, it)): L.append(x)
    if it.get('assenta') in TF.ASSENTA and it.get('nucleo_de'):
        import nucleos
        d_ = nucleos.prazo(E, it['id']) if nucleos.com_vontade(E, it) else None
        L.append(f"O núcleo assentado {TF.ASSENTA[it['assenta']]['nome']}: {TF.ASSENTA[it['assenta']]['ficha']}" + (f" (prazo hoje: {_E().tantos(d_, 'dia', 'dias')})." if d_ else '.'))
    if r.get('partida'): L.append('Está partida para sempre.')
    elif it.get('dono') == pid and it.get('materia_de') and it.get('dur') and it['dur'][0] < it['dur'][1] and not e_fora(E, pid) and not na_forja(E, it['id']): L.append(f"O conserto ({it['dur'][0]}/{it['dur'][1]}): {__import__('oficio').diz_conserto(E, pid, it)}.")
    if r.get('duas_maos'): L.append(f'A história dela leva duas mãos: a praça paga {-TF.DUAS_MAOS:.0%} menos por ela.')
    if it.get('cat', 0) >= 5 and (x := _outra(forja_saga, 'muda_falta', E, it['id'])): L.append(x)
    if r.get('viram'): L.append(f'A rua viu nascer: a praça paga {-TF.VIRAM:.0%} menos por ela.')
    if r.get('ninguem'): L.append(f'Ninguém viu nascer: a praça paga {TF.NINGUEM:.0%} mais por ela.')
    if r.get('trinca') and (E['gente'].get(pid) or {}).get('maestria', {}).get('forja', 0) >= 3: L.append('Há uma trinca no miolo, fechada por cima.')
    if (oid := na_forja(E, it['id'])): L.append(f'Está quebrada no fogo, na obra {oid}: não se usa até fechar.')
    if r.get('luto', 0) > _dia(E): L.append(f"De luto até o Dia {r['luto']}: não se usa.")
    if r.get('herdada') and it.get('dono') == pid: L.append(f"Veio de um morto: guardar ou tomar (`forja_alta.py cresce {it['id']} herda guardar|tomar`).")
    if r.get('com'): L.append(f"Está na bancada de {(E['gente'].get(r['com']) or {}).get('nome', 'outro')}.")
    pr = r.get('prometida')
    if pr and pr['ate'] >= _dia(E): L.append(f"Prometida a {(E['gente'].get(pr['quem']) or {}).get('nome', 'alguém')} até o Dia {pr['ate']}.")
    if it.get('dono') == pid and espera(E, it['id']): L.append(f"Ela espera por você (`forja_alta.py cresce {it['id']}`).")
    elif it.get('dono') == pid and (x := espera_nao(E, it['id'])): L.append(f'Ela {x}.')
    return L


def e_fora(E, pid): return bool(_E().fora(E, pid))


def _meu(E):
    return _E().eu(E)


def mesa(E):
    if not G.vale(E): return []
    pid = _meu(E)
    if not pid: return []
    P = []
    for k, o in E['itens'].get('obras', {}).items():
        if o.get('quem') == pid and o.get('apuro'): P.append(f"a obra {k} pergunta: oficio.py escolhe {k}")
    for k, v in vivas(E, pid).items():
        if v.get('ate') and v['ate'] < _dia(E) + 400: P.append(f"{falha_nome(v)}: Dia {v['ate']}")
    for x in _outra(forja_saga, 'linhas_mesa', E, padrao=[]) or []: P.append(x)
    for x in _outra(forja_outros, 'linhas_mesa', E, padrao=[]) or []: P.append(x)
    for i, it in _I(E).items():
        if it.get('dono') == pid and espera(E, i): P.append(f"{it['nome']} espera por você")
    s = ''
    for x in P:
        t = (s + ' · ' + x) if s else x
        if len(t.encode()) > 250: break
        s = t
    return [s] if s else []


def voce(E):
    if not G.vale(E): return []
    pid = _meu(E); D = [f"Você deve {v} de prata a {E['gente'][q]['nome']} (o sinal de uma peça)." for k, v in (oc(E).get('forja_alta/deve') or {}).items() for p_, _, q in [k.partition('|')] if p_ == pid and q in E['gente']]
    return D + (_outra(forja_saga, 'linhas_voce', E, padrao=[]) or []) + (_outra(forja_outros, 'linhas_voce', E, padrao=[]) or [])


def so_mestre(E):
    if not G.vale(E): return []
    L = []
    for k, v in vivas(E).items():
        if v.get('k') == 'fugiu' and v.get('ermo'): L.append(f"ofícios: o bicho que fugiu da forja anda {_E().em(E, v['ermo'])} até o Dia {v['ate']}")
    for i in _I(E):
        t = (oc(E).get('peca/' + i) or {}).get('tardia')
        if t: L.append(f"ofícios: {_I(E)[i]['nome']} sobe no Dia {t['dia']} se nada a tocar")
    return L + (_outra(forja_saga, 'linhas_mestre', E, padrao=[]) or []) + (_outra(forja_outros, 'linhas_mestre', E, padrao=[]) or [])


def retomar(E):
    if not G.vale(E): return []
    pid = _meu(E)
    L = [f"obra {k} parada numa pergunta (`oficio.py escolhe {k} {_letras(o)}`)" for k, o in E['itens'].get('obras', {}).items() if o.get('quem') == pid and o.get('apuro')]
    return L + (_outra(forja_saga, 'linhas_retomar', E, padrao=[]) or []) + (_outra(forja_outros, 'linhas_retomar', E, padrao=[]) or [])


# ---------- a virada ----------
def virada(E):
    if not G.vale(E): return []
    L = []; e = _E(); hoje = _dia(E)
    for k, v in list(vivas(E).items()):
        n = v.get('k'); ef = []
        if n == 'torrao' and v.get('quem') in E['gente'] and E['gente'][v['quem']]['estado'] == 'vivo':
            L += _torrao(E, k, v)
        elif n == 'marca_velha' and (_I(E).get(v.get('iid') or '') or {}).get('dono') != v.get('quem'):
            ef = [poe('falha/' + k, None)]      # a peça foi vendida, dada ou se perdeu: quem conhece o sinal não tem a quem perguntar
            if (E['gente'].get(v.get('quem')) or {}).get('jogador'): L.append('O ferro que trazia o sinal de outro já não está com você: ninguém vem perguntar por ele.')
        elif n == 'marca_velha' and not v.get('quem_conhece') and v.get('ate', 0) <= hoje:
            dono = v.get('quem'); aqui = e.onde(E, dono) if dono in E['gente'] else None
            gente_ = [q for q, x in E['gente'].items() if x.get('estado') == 'vivo' and not x.get('jogador') and q != dono]
            cand = sorted(q for q in gente_ if E['gente'][q].get('lugar') == aqui) or sorted(q for q in gente_ if E['gente'][q].get('lugar') == v.get('lid')) or sorted(gente_)
            meu = (E['gente'].get(dono) or {}).get('jogador')
            if cand:
                q = cand[e.sorte_fixa(E, f'forja_alta|conhece|{k}').randrange(len(cand))]; ef = [poe('falha/' + k, dict(v, quem_conhece=q, ate=hoje + 28))]
                onde_q = (E['lugares'].get(E['gente'][q].get('lugar')) or {}).get('nome', 'outro lugar')
                if meu: L.append(f"{E['gente'][q]['nome']}, de {onde_q}, conhece o sinal naquele ferro (`oficio.py falha {k}`; até o Dia {hoje + 28}).")
            else:
                ef = [poe('falha/' + k, None)]
                if meu: L.append('Ninguém apareceu que conhecesse o sinal no ferro. A marca fica sendo sua.')
        elif v.get('ate') is not None and v['ate'] < hoje:
            ef = [poe('falha/' + k, None)]
            if (E['gente'].get(v.get('quem')) or {}).get('jogador'):
                if n == 'marca_velha': L.append('O prazo de quem conhecia o sinal passou: ninguém volta a perguntar.')
                if n == 'fugiu': L.append(f"Passaram os 28 dias: {falha_nome(v)} foi embora, e o núcleo com ele.")
            if n == 'fugiu' and v.get('ermo'):
                b = (E['lugares'].get(v['ermo']) or {}).get('bichos') or {}
                if b.get(v['esp'], 0) > 0: ef.append(['lugar', v['ermo'], f"bichos.{v['esp']}", 'soma', -1])
        ap_mole(E, 'variedade', ef, texto='(segredo do Mestre) o que as obras falhadas fazem com o tempo') if ef else None
    for i in [i for i in _I(E) if (oc(E).get('peca/' + i) or {}).get('tardia')]:
        L += _tarde(E, i)
    for i, pr in [(i, (oc(E).get('peca/' + i) or {}).get('prometida')) for i in _I(E) if (oc(E).get('peca/' + i) or {}).get('prometida')]:
        if pr and pr['ate'] < hoje:
            it = _I(E)[i]; d = pr.get('de') or it.get('dono'); q = pr['quem']
            if d in E['gente'] and q in E['gente']:
                limpa = [poe(f'peca/{i}.prometida', None)]; nq = E['gente'][q]['nome']
                if E['gente'][q].get('moedas', 0) < pr['resto'] and it.get('dono') == d:
                    ef = limpa; t = f"Venceu o prazo de {it['nome']}: {nq} não juntou o resto ({pr['resto']}). O sinal fica com você, e a peça também."
                else:
                    vendeu = it.get('dono') != d
                    ef, t = _volta(E, d, q, pr['sinal'] * (2 if vendeu else 1), 'vendeu a outro a peça que me prometeu' if vendeu else 'prometeu a peça e não entregou', -2 if vendeu else -1); ef += limpa
                    t = f"Venceu o prazo de {it['nome']}" + (', que já não está com você: o sinal volta em dobro. ' if vendeu else ': ') + (t + '.' if t else 'não há a quem devolver.')
                ap_mole(E, 'variedade', ef, texto='o prazo da peça prometida venceu')
                if E['gente'][d].get('jogador'): L.append(t)
    for k, o in list(E['itens'].get('obras', {}).items()):
        if o.get('nucleo') and o.get('ult') is not None and hoje - o['ult'] >= 2 and o.get('blocos', 0) > 0 and o.get('desfez', 0) < 3 and _forja(E, o):
            import nucleos, materiais
            if materiais._tem(o) and materiais._la_fora(o, o['blocos']): continue      # a metade que espera a outra oficina não se desfaz no caminho
            if nucleos.especie_de(_nucleo_k(E, o) or '') == 'hidra':
                ap_mole(E, 'variedade', [['obra', k, 'blocos', 'soma', -1], ['obra', k, 'desfez', 'poe', o.get('desfez', 0) + 1], ['obra', k, 'ult', 'poe', hoje - 1]], texto='a obra se desfaz um pouco')
    x = _outra(forja_saga, 'vira', E, padrao=[]); L += list(x or [])
    x = _outra(forja_outros, 'vira', E, padrao=[]); L += list(x or [])
    if hoje % 28 == 0: _ferreiro_falha(E)
    if hoje % 91 == 1: L += _mundo_rumo(E)
    L += _cobranca(E)
    L += _fila_(E)
    if L: E['turno'].setdefault('notas', []).extend(f'(à mesa) {x}' for x in L)
    return L


def _torrao(E, k, v):
    """um dia do torrão (o de ontem): se não foi alimentado à mão, come 1 de carvão; sem carvão, a conta dos 30 volta a zero e ele come o que há: a matéria sem nome, depois a ferramenta"""
    import materiais, materiais_defeito as X
    e = _E(); pid = v['quem']; p = E['gente'][pid]; ontem = _dia(E) - 1; carga = p.get('carga') or {}; aqui = e.onde(E, pid) == v.get('lid')
    ef = []; L = []; com = v.get('comido', 0); cobra = None; diz = p.get('jogador')
    if v.get('dia_c', -99) >= ontem: novo = v
    elif aqui and carga.get('carvão', 0) >= 1:
        com += 1; ef = [['pessoa', pid, 'carga.carvão', 'soma', -1]]; novo = dict(v, comido=com, dia_c=ontem, fome=0); cobra = 'carga.carvão'
    else:
        com = 0; novo = dict(v, comido=0, fome=v.get('fome', 0) + 1)
        if aqui:
            bem = next((b for b, q in sorted(carga.items(), key=lambda x: (x[0].partition(':')[2], x[0])) if q >= 1 and b.partition(':')[0] in ('metal', 'madeira', 'couro')), None)
            if bem:
                ef = [['pessoa', pid, 'carga.' + bem, 'soma', -1]]; cobra = 'carga.' + bem; L.append(f"Sem carvão, o torrão comeu 1 de {e.nome_bem(bem, p)}, e a conta dos 30 dias voltou a zero.")
            else:
                t = next((i for i, x in sorted(_I(E).items()) if x.get('dono') == pid and x.get('tipo') == 'ferramenta' and x['dur'][0] > 0), None)
                if t:
                    ef = [['item', t, 'dur', 'soma', -1]]; cobra = 'dur.' + t; x = _I(E)[t]; L.append(f"Sem carvão, o torrão roeu {x['nome']}: 1 de durabilidade ({x['dur'][0] - 1} de {x['dur'][1]}). A conta dos 30 dias voltou a zero.")
    if com >= TF.TORRAO_DIAS:
        m = v.get('mat'); ef += [poe('falha/' + k, None)] + ([['pessoa', pid, 'carga.' + materiais.chave(m), 'soma', 1]] if m in materiais.MAT else [])
        L.append('O torrão se abriu' + (f" e devolveu 1 de {e.nome_bem(materiais.chave(m), p)}." if m in materiais.MAT else '. Dentro não havia nada que se aproveite.'))
    else: ef.append(poe('falha/' + k, novo))
    ap_mole(E, 'variedade', ef, texto='(segredo do Mestre) o torrão')
    if cobra: X.cobrou(E, dict(id=f'torrao:{k}', nome='O torrão', dono=pid), cobra, 1)
    return L if diz else []


def _volta(E, pid, q, v, o_que, peso):
    """v de prata de pid de volta a q: o que está na mão vai já, o resto fica devido. -> (efeitos, o que se diz)"""
    if q not in E['gente'] or E['gente'][q].get('estado') != 'vivo' or v <= 0: return [], ''
    ja = min(v, E['gente'][pid].get('moedas', 0)); falta = v - ja; nq = E['gente'][q]['nome']; ef = []
    if ja: ef += [['pessoa', pid, 'moedas', 'soma', -ja], ['pessoa', q, 'moedas', 'soma', ja]]
    if falta:
        dv = dict(oc(E).get('forja_alta/deve') or {}); k = f'{pid}|{q}'; dv[k] = dv.get(k, 0) + falta; ef.append(poe('forja_alta/deve', dv))
    ef.append(['pessoa', q, 'memoria', 'junta', dict(dia=_dia(E), de=pid, o_que=o_que, peso=peso - (1 if falta else 0))])
    return ef, f"{ja} de prata voltam a {nq}" + (f"; {falta} você já tinha gasto e ficam devidos ({nq} cobra quando vocês estiverem no mesmo lugar)" if falta else '')


def _cobranca(E):
    """quem ficou sem o sinal de volta cobra quando os dois estão no mesmo lugar"""
    L = []; e = _E()
    for k, v in list((oc(E).get('forja_alta/deve') or {}).items()):
        pid, q = k.split('|'); a = E['gente'].get(pid) or {}; b = E['gente'].get(q) or {}
        dv = dict(oc(E).get('forja_alta/deve') or {})
        if a.get('estado') != 'vivo' or b.get('estado') != 'vivo': dv.pop(k); ap_mole(E, 'variedade', [poe('forja_alta/deve', dv)], texto='(segredo do Mestre) a dívida morre com quem morreu'); continue
        ja = min(v, a.get('moedas', 0))
        if ja <= 0 or e.onde(E, pid) != e.onde(E, q): continue
        if v - ja: dv[k] = v - ja
        else: dv.pop(k)
        ap_mole(E, 'variedade', [['pessoa', pid, 'moedas', 'soma', -ja], ['pessoa', q, 'moedas', 'soma', ja], poe('forja_alta/deve', dv)], texto=f"{b['nome']} cobra o que lhe devem")
        if a.get('jogador'): L.append(f"{b['nome']} cobra o sinal: {ja} de prata saem da sua mão" + (f", e faltam {v - ja}." if v - ja else '. Quitado.'))
    return L


@G.em('obra.largada', 95)
def _largada_dinheiro(E, pid, o):
    """largar a obra devolve o sinal de quem encomendou, e desenterra a prata"""
    if not G.vale(E): return []
    ef = []; L = []; lid = o.get('lugar')
    if o.get('enterrada'):
        ef.append(['pessoa', pid, 'moedas', 'soma', o['enterrada']]); L.append(f"A prata debaixo da bigorna se desenterra inteira: {o['enterrada']}.")
    fr = o.get('fregues')
    if fr:
        a, t = _volta(E, pid, fr['quem'], fr['sinal'], 'largou a peça que me prometeu', -1); ef += a
        if t: L.append(f"A peça prometida não vai existir: do sinal de {fr['sinal']}, {t}.")
    if ef: _E().aplica(E, 'forjar', ef, onde=lid, quem=[pid], texto='o que a obra largada devolve')
    return L


@G.em('peca.preco', ordem=65)
def _preco_nascenca(preco, E, lid, it):
    """a peça que a rua viu nascer vale menos; a que ninguém viu, mais; a de duas mãos, menos"""
    if not G.vale(E): return preco
    iid = it.get('id') or next((i for i, x in _I(E).items() if x is it), None)
    r = oc(E).get('peca/' + str(iid)) or {}
    return preco * (1 + (TF.VIRAM if r.get('viram') else TF.NINGUEM if r.get('ninguem') else 0) + (TF.DUAS_MAOS if r.get('duas_maos') else 0))


def _tarde(E, i):
    r = (oc(E).get('peca/' + i) or {}).get('tardia'); it = _I(E).get(i); hoje = _dia(E)
    if not r or not it: return []
    import oficio, tabelas as T
    tocada = it.get('cat', 0) >= r['alvo'] or na_forja(E, i) or no_reforco(E, i) or (r.get('dono') and r['dono'] != it.get('dono'))
    if not r.get('dono'): ap_mole(E, 'variedade', [poe(f'peca/{i}.tardia', dict(r, dono=it.get('dono'), dur=it['dur'][1]))], texto='(segredo do Mestre) a que espera'); return []
    if tocada or it['dur'][1] != r.get('dur', it['dur'][1]): ap_mole(E, 'variedade', [poe(f'peca/{i}.tardia', None), poe(f'peca/{i}.falha', None)], texto='(segredo do Mestre) a espera se quebrou'); return []
    if hoje < r['dia'] or obra_na_peca(E, i): return []      # com a peça numa obra, o dia espera: a obra não fica sem a peça no meio
    def muda(x):
        x['cat'] = r['alvo']; x['dur'] = [T.DUR[r['alvo']]] * 2; x['historia'] = list(x.get('historia') or []) + [f"Dia {hoje}: chegou o dia que faltava"]; teto_segue(x, it['cat'])
    novo, ef = _refaz(E, i, muda)
    ef = [z for z in ef if z[:3] != ['mundo', 'oculto', f'peca/{novo}']] + [poe(f'peca/{novo}', dict(pm(E, i), tardia=None, falha=None, antes=i))]
    if not ap_mole(E, 'variedade', ef, onde=(E['gente'].get(it.get('dono')) or {}).get('lugar'), texto=f"{it['nome']} amanhece maior do que era"): return []
    return [f"{it['nome']} amanhece outra: era só um dia que faltava."] if (E['gente'].get(it.get('dono')) or {}).get('jogador') else []


def tarda(E, iid):
    """esta peça ainda espera o dia que falta?"""
    r = pm(E, iid); return bool(G.vale(E) and (r.get('tardia') or r.get('falha') == 'tardia'))


@G.em('conserto', 40)
def _consertou(E, pid, iid, q):
    """consertada (na bancada, paga, ou por qualquer remendo), a que ainda não é deixa de esperar"""
    if q <= 0 or not tarda(E, iid): return
    ap_mole(E, 'variedade', [poe(f'peca/{iid}.tardia', None), poe(f'peca/{iid}.falha', None)], texto='(segredo do Mestre) a espera se quebrou')
    if (E['gente'].get(_I(E)[iid].get('dono')) or {}).get('jogador'): E['turno'].setdefault('notas', []).append(f"(à mesa) {_I(E)[iid]['nome']} foi consertada: o dia que lhe faltava não vem mais.")


def _ferreiro_falha(E):
    """o mundo com as mesmas mãos: a cada 28 dias um ferreiro do mundo perde uma obra alta, e o bicho dele anda ou o telhado vai (até 4 por ano)"""
    e = _E(); hoje = _dia(E); ja = [d for d in oc(E).get('forja_alta/mundo') or [] if hoje - d < 364]
    if len(ja) >= 4: return
    import oficio
    L = sorted(q for q, p in E['gente'].items() if p.get('estado') == 'vivo' and not p.get('jogador') and oficio.mao(p, 'forja') >= 5)
    R = e.sorte(E, 'forja_alta|mundo_falha')
    if not L or R.random() > .5: return
    q = L[R.randrange(len(L))]; lid = E['gente'][q]['lugar']; import noticias
    ef = [poe('forja_alta/mundo', ja + [hoje])]
    ef += noticias.nova(E, lid, f"o telhado da oficina de {E['gente'][q]['nome']} foi pelos ares no meio de uma obra grande", peso=2, quem=q)
    ap_mole(E, 'variedade', ef, onde=lid, texto='(segredo do Mestre) um ferreiro do mundo perde uma obra')


def _mundo_rumo(E):
    """a cada estação: a peça de mais atos do mundo (de outro) ganha nome na praça"""
    e = _E(); L = []
    c = [(_atos(E, i), i) for i, it in _I(E).items() if it.get('cat') in TF.VIRADA and it.get('dono') in E['gente'] and not E['gente'][it['dono']].get('jogador') and _atos(E, i) >= 1 and not apelido_de(E, i)]
    if not c: return L
    _, i = max(c); it = _I(E)[i]; d = it['dono']; lid = E['gente'][d].get('lugar'); import noticias
    nome = f"a de {E['gente'][d]['nome']}"
    ap_mole(E, 'variedade', [poe(f'peca/{i}.apelido', nome)] + noticias.nova(E, lid, f"na praça já chamam {it['nome']} de \"{nome}\"", peso=1), onde=lid, texto='(segredo do Mestre) uma peça ganha nome')
    return L


def _fila_(E):
    """a entrada em jogo: uma coisa por vez, na fila das novidades"""
    import fila
    e = _E(); ja = list(oc(E).get('forja_alta/fila') or []); ordem = [1, 'fogo', 3, 5, 6, 7, 8]
    falta = [k for k in ordem if k not in ja]
    if not falta: return []
    if not fila.vez(E, 'oficios'):
        ef = fila.espera_ef(E, 'oficios'); ap_mole(E, 'variedade', ef, texto='(segredo do Mestre) espera a vez') if ef else None; return []
    for k in falta:
        ef = None; txt = []
        if k == 'fogo':
            import tabelas_segredo as TS, noticias
            lug = next((x for x in TS.OFICIOS.get('BOATOS_FOGO', {}).values() if x in E['lugares']), None)
            if lug: ef = noticias.nova(E, lug, f"dizem que há um fogo que não se apaga com água, para os lados de {E['lugares'][lug]['nome']}", peso=1)
        elif k == 7:
            c = sorted(i for i, it in _I(E).items() if it.get('cat') in TF.VIRADA and it.get('dono') in E['gente'] and not E['gente'][it['dono']].get('jogador') and not apelido_de(E, i))
            if c:
                i = c[0]; d = _I(E)[i]['dono']; nome = f"a de {E['gente'][d]['nome']}"; lid = E['gente'][d].get('lugar'); import noticias
                ef = [poe(f'peca/{i}.apelido', nome)] + noticias.nova(E, lid, f"na praça já chamam {_I(E)[i]['nome']} de \"{nome}\"", peso=1)
        else: ef = _outra(forja_outros, 'novidade', E, k)
        if ef:
            if ap_mole(E, 'variedade', ef + fila.marca_ef(E, 'oficios', str(k)) + [poe('forja_alta/fila', ja + [k])], texto='(segredo do Mestre) uma coisa nova dos ofícios'): return txt
        else: ja.append(k)
    if ja != list(oc(E).get('forja_alta/fila') or []): ap_mole(E, 'variedade', [poe('forja_alta/fila', ja)], texto='(segredo do Mestre) a fila dos ofícios')
    return []


# ---------- a entrada ----------
def efeitos_entrada(E):
    import tabelas_segredo as TS
    S = TS.OFICIOS; I = _I(E); out = []; ef = []
    for i, m in (S.get('MITICAS_ENTRADA') or {}).items():
        if (I.get(i) or {}).get('cat', 0) >= 5: ef.append(poe(f'peca/{i}.mitica', dict(m)))
    for tipo, d in (S.get('GASTOS_ENTRADA') or {}).items():
        for k, i in d.items():
            if (I.get(i) or {}).get('cat', 0) >= 5: ef.append(poe(f'mitica/{tipo}/{k}', dict(iid=i, dia=_dia(E))))
    teto = S.get('ATOS_TETO') or {}
    for i, it in I.items():
        if it.get('cat') in TF.VIRADA and it.get('dono') in E['gente']:
            n = min(teto.get(it['cat'], 0), max(0, len(it.get('historia') or []) - 1))
            if n: ef.append(poe(f'peca/{i}.atos', n))
    if ef: out.append(('variedade', ef, '(segredo do Mestre) as peças que já têm história', None))
    for m in (forja_saga, forja_outros): out += list(_outra(m, 'entrada_ef', E, padrao=[]) or [])
    return out


# ---------- a linha de comando ----------
def c_ver(E, pid, a):
    e = _E(); L = []
    for k, o in E['itens'].get('obras', {}).items():
        if o.get('quem') != pid: continue
        L.append(f"obra {k}: {o['blocos']} de {o['pede']} blocos" + (f' · PERGUNTA (`oficio.py escolhe {k} {_letras(o)}`)' if o.get('apuro') else ''))
        L += _mostra_obra(E, pid, o) if o.get('apuro') else jeito_linha(E, pid, o)
    L.append(c_falha(E, pid, []))
    for i, it in _I(E).items():
        if it.get('dono') == pid and espera(E, i): L.append(f"{it['nome']} ({i}) espera por você: `forja_alta.py cresce {i}`")
    L += voce(E) if pid == _meu(E) else _outra(forja_outros, 'linhas_voce', E, pid, padrao=[]) or []      # a saga, as encomendas, os goles, as flechas, a borra, o que se deve
    return '\n'.join(L) or 'Nada aberto.'


@G.na_tela
def main(a=None):
    a = sys.argv[1:] if a is None else list(a)
    if not a: print(__doc__); return
    cmds = ('ver', 'cresce', 'entrega', 'saga', 'manda', 'da', 'quebra', 'abre', 'faz')
    if a[0] in ('ajuda', '-h', '--help'): print(__doc__); return
    if a[0] not in cmds: sys.exit(f'comando desconhecido: "{a[0]}" (os que há: {", ".join(cmds)}). Nada mudou.')
    op = dict(x.split('=', 1) for x in a if '=' in x); pos = [x for x in a if '=' not in x]
    pos = __import__('sombra').palavras('forja_alta', pos, op)
    e = _E(); E = e.carrega(); pid = op.get('quem') or e.eu(E)
    if pid not in E['gente']: sys.exit(e.falta_pessoa(pid))
    if not G.vale(E): sys.exit('nada disso aqui ainda. Nada mudou.')
    c = pos[0]; resto = pos[1:] + [f'{k}={v}' for k, v in op.items() if k != 'quem']
    if c == 'ver': print(c_ver(E, pid, resto)); return
    if c == 'cresce': out = c_cresce(E, pid, pos[1:])
    elif c == 'entrega': out = c_entrega(E, pid, pos[1:])
    else:
        m = forja_saga if c == 'saga' else forja_outros
        fn = getattr(m, 'c_' + c, None)
        if not fn: sys.exit('ninguém daqui sabe disso. Nada mudou.')
        out = fn(E, resto)
    e.grava(E); print(out)


if __name__ == '__main__':
    G.tela_inteira()
    main()
