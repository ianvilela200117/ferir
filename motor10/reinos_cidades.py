"""reinos_cidades.py — MOTOR 10, A ETAPA DA VARIEDADE: O QUE SÓ CADA CIDADE DE FORA TEM (área 12, §4 do desenho). Parte de reinos.py, que o importa e chama; não entra em MODULOS.

  python3 reinos.py servico                 o que a cidade onde ele está oferece, com o preço e o que dá errado
  python3 reinos.py servico PALAVRAS        faz (as palavras de cada um saem na tela acima)
Cada serviço é uma função (E, pid, a, lid) → texto: sem palavra, diz o preço e o risco; com ela, faz. O que falta, `sys.exit`, e nada mudou. A cidade sem linha em SERVICO mostra a cara e não oferece nada.
O DEFEITO DE CADA UM vem escrito na tela antes da paga: o fiscal que espera na praia, a colheita que seca, o dono que volta, a brasa que come carvão e morre na chuva, o sonho no sétimo dia, a lembrança que não volta."""
import sys, math
import ganchos as G
import tabelas_reinos as TR
import reinos as R


# ---------- o miúdo ----------
def _m(E, pid): return E['gente'][pid].get('marca') or {}
def _dia(E): return E['relogio']['dia']
def _poe(pid, k, v): return ['pessoa', pid, 'marca.' + k, 'poe', v]
def _prata(E, pid, lid, n):
    p = E['gente'][pid]
    if p['moedas'] < n: sys.exit(f"custa {n} de prata, e {p['nome']} tem {p['moedas']}. Nada mudou.")
    return [['pessoa', pid, 'moedas', 'soma', -n], ['estoque', lid, 'prata', 'soma', n]]
def _faz(E, pid, lid, ef, texto):
    import estado; estado.aplica(E, 'servico', ef, onde=lid, quem=[pid], texto=texto); return texto + '.'      # 'servico', e não 'reino': é ato dele, e o RETOMAR o conta
def _acha(E, nome):
    """a pessoa (viva ou morta) de um nome escrito: (id, registro), ou (None, None)"""
    n = ' '.join(nome).strip().lower() if isinstance(nome, (list, tuple)) else str(nome).lower()
    if n in E['gente']: return n, E['gente'][n]
    L = [(k, p) for k, p in E['gente'].items() if p.get('nome', '').lower() == n] or [(k, p) for k, p in E['gente'].items() if p.get('nome', '').lower().split(' ')[0] == n]
    return L[0] if L else (None, None)
def _semana(E): return _dia(E) // 7
def _vez(E, pid, k, n=1, por=7):
    """quantas ainda cabem nesta semana (ou lua, por=28) deste serviço"""
    c = _m(E, pid).get(k); return n - (c[1] if isinstance(c, (list, tuple)) and c[0] == _dia(E) // por else 0)
def _usa(E, pid, k, n=1, por=7): c = _m(E, pid).get(k); return _poe(pid, k, [_dia(E) // por, n + (c[1] if isinstance(c, (list, tuple)) and c[0] == _dia(E) // por else 0)])
def _anda(E, pid, n, esforco, texto, tipo='servico', **k):
    import ato
    f, pq = ato.passa(E, pid, n, tipo, esforco=esforco, texto=texto, **k)
    return f, pq


# ---------- Orvália ----------
DOZE = ('ordem', 'guia', 'selo', 'oferta', 'dizimo', 'mao_aberta', 'sem_registro')      # as leis que podem dormir: a da corda, nunca
def _doze():
    """{código: nome} das que hoje se podem adormecer: a que ainda espera a área dela não está na lista"""
    X = getattr(__import__('tabelas_reinos_leis'), 'LEI')['r_orvalia']; return {k: X[k]['nome'] for k in DOZE if not X[k]['espera']}
def _adormece(m, pid, ks, ate):
    """as leis `ks` de Orvália dormem para ele até o dia: `marca.lei_dorme` (reinos_leis.crime lê) e `guias.r_orvalia.lei_K` (o que a ponte e o portão perguntam)"""
    g = dict(m.get('guias') or {}); g['r_orvalia'] = dict(g.get('r_orvalia') or {}, **{'lei_' + k: ate for k in ks})
    return [_poe(pid, 'guias', g), _poe(pid, 'lei_dorme', dict(m.get('lei_dorme') or {}, **{k: ate for k in ks}))]
def altafonte(E, pid, a, lid):
    import estado
    m = _m(E, pid); g = (m.get('tom') or {}).get('g') or 0; dei = len((m.get('curas') or {}).get('dei') or []); ch = min(90, 35 + 10 * g + (10 if dei >= 7 else 0)); est = _dia(E) // 91
    if not a: return f"Pedir à Mesa: uma vez por estação, 2 blocos de espera no Pátio, e a palavra diante dos Doze. {ch} em 100 de ser ouvido. Ouvido, uma lei dorme para ele por 90 dias: {'; '.join(_doze().values())}. Não ouvido, a estação passou. `servico LEI` (o nome, ou parte dele)"
    t = ' '.join(a).lower(); k = next((k for k, n in _doze().items() if t in (k, n.lower())), None) or next((k for k, n in _doze().items() if len(t) > 3 and t in n.lower()), None)
    if not k: sys.exit(f"a Mesa não adormece \"{t}\" (só: {'; '.join(_doze().values())}). Nada mudou.")
    if g < 3 and not (g >= 2 and dei >= 7): sys.exit('os Doze só ouvem quem tem tom de canto, ou de fala com sete curas dadas. Nada mudou.')
    if m.get('doze') == est: sys.exit('nesta estação ele já falou à Mesa. Nada mudou.')
    ok = estado.sorte(E, f'reinos|doze|{pid}').randint(1, 100) <= ch
    f, pq = _anda(E, pid, 2, 'nada', f"{E['gente'][pid]['nome']} espera no Pátio dos Que Esperam", mais=lambda i: [_poe(pid, 'doze', est)])
    if f < 2: return f'Ele não chegou a falar: {pq}. A estação passou.'
    if not ok: return _faz(E, pid, lid, [_poe(pid, 'doze', est + 0), _poe(pid, 'doze_nao', _dia(E))], f"a Mesa ouve {E['gente'][pid]['nome']} e não responde")
    return _faz(E, pid, lid, _adormece(m, pid, (k,), _dia(E) + 90), f"a Mesa dos Doze ouve {E['gente'][pid]['nome']}: {_doze()[k]} dorme para ele até o Dia {_dia(E) + 90}")


def vau_do_eco(E, pid, a, lid): return 'O truque dobrado não se compra: na luta, aqui, todo feitiço de grau 0 ou 1 rola um dado de 6 ao sair. No 1, não sai, e a Mana fica. No 6, fere em dobro; o que não fere devolve a Mana. Vale para os dois lados.'


ACENDE = dict(prata=2, semana=20, velho=40)
def lume_de_baixo(E, pid, a, lid):
    cl = [list(x) for x in _m(E, pid).get('claros') or []]; d = _dia(E); ap = [x for x in cl if d - x[1] > ACENDE['velho']]; tem = sum(x[0] for x in ap); cabe = _vez(E, pid, 'lume', ACENDE['semana'])
    if not a: return f"Acender claro apagado: {ACENDE['prata']} de prata cada, até {ACENDE['semana']} por semana, só os dele que já perderam a luz. Ele tem {tem} apagados. O claro volta a apagar em 40 dias. `servico N`"
    if not a[0].isdigit() or int(a[0]) < 1: sys.exit('quantos? `reinos.py servico N`. Nada mudou.')
    n = int(a[0])
    if n > tem: sys.exit(f'ele tem {tem} claros apagados. Nada mudou.')
    if n > cabe: sys.exit(f'os Fornos ainda acendem {cabe} dele nesta semana. Nada mudou.')
    ef = _prata(E, pid, lid, n * ACENDE['prata']); f = n
    for x in sorted(ap, key=lambda x: x[1]): k = min(f, x[0]); x[0] -= k; f -= k
    return _faz(E, pid, lid, ef + [_poe(pid, 'claros', [x for x in cl if x[0] > 0] + [[n, d]]), _usa(E, pid, 'lume', n)], f"{E['gente'][pid]['nome']} acende {n} claro{'s' if n > 1 else ''} nos Fornos de Lume de Baixo")


POMAR = dict(partes=(2, 3), graus=(1, 2), dias=90)
def _lembrancas(E, pid):
    """quem ele tem para dar: gente viva com laço de sangue, ou que guarda dele coisa boa que pese 3 ou mais"""
    out = []
    for k, q in E['gente'].items():
        if k == pid or q.get('estado') != 'vivo' or (_m(E, pid).get('estranha') or {}).get(k, 0) > _dia(E): continue
        if k in (E['gente'][pid].get('lacos') or {}) or sum(x.get('peso', 0) for x in q.get('memoria') or [] if x.get('de') == pid) >= 3: out.append(k)
    return out
def pomar_dos_sete(E, pid, a, lid):
    import tabelas as T, tabelas_magia_mundo as W, magia_mundo as MM, talento
    if not a: return ('Estudo pago com lembrança: um feitiço de grau 1 ou 2 da tradição dele, em dois terços do tempo e sem prata. A paga é uma lembrança forte: a pessoa lembrada vira estranha por 90 dias (o que ela pensa dele não o ajuda em pedido nenhum), '
                      'e a lembrança não volta sozinha. Quem ele pode dar: ' + (', '.join(f"{E['gente'][k]['nome']} [{k}]" for k in _lembrancas(E, pid)[:8]) or 'ninguém') + '. `servico FEITIÇO PESSOA`')
    p = E['gente'][pid]; f = a[0].lower()
    if f not in T.FEITICOS or T.FEITICOS[f]['grau'] not in POMAR['graus']: sys.exit(f'"{a[0]}" não é feitiço de grau 1 ou 2. Nada mudou.')
    if f in (p.get('feiticos') or []): sys.exit(f"{p['nome']} já o sabe. Nada mudou.")
    t = MM.trad_de(p, f)
    if t != p.get('tradicao') and T.FEITICOS[f]['de'] != 'todas': sys.exit('as mestras só ensinam o que é da tradição de quem aprende. Nada mudou.')
    pq = MM.poder(E, p, t) if T.FEITICOS[f]['de'] != 'todas' else None
    if pq: sys.exit(f"{p['nome']} não tem o poder: {pq}. Nada mudou.")
    pg = (_m(E, pid).get('pomar') or {}); ja = pg.get('f') == f; k = None
    if not ja:
        k, _ = _acha(E, a[1:]) if len(a) > 1 else (None, None)
        if k not in _lembrancas(E, pid): sys.exit('quem? É preciso alguém de quem ele se lembre forte, e que ainda não tenha dado. Nada mudou.')
    a_, b_ = POMAR['partes']; quer = max(1, math.ceil(talento.blocos(p, t, W.ESTUDO[T.FEITICOS[f]['grau']]) * a_ / b_)); feitos = pg.get('n', 0) if ja else 0
    est = dict(_m(E, pid).get('estranha') or {}); ini = [_poe(pid, 'estranha', dict(est, **{k: _dia(E) + POMAR['dias']}))] if k else []
    n, pq = _anda(E, pid, quer - feitos, W.ESTUDO_ESFORCO, f"{p['nome']} estuda no Pomar dos Sete", 'estudar', uso='estudo', mais=lambda i: (ini if i == 0 else []) + [_poe(pid, 'pomar', dict(f=f, n=feitos + i + 1)), ['pessoa', pid, 'treino.' + t, 'soma', 1]])
    if feitos + n < quer: return f"{feitos + n} de {quer} blocos: {pq}. `servico {f}` continua, sem pagar de novo."
    return _faz(E, pid, lid, [['pessoa', pid, 'feitico', 'aprende', f], _poe(pid, 'pomar', None)], f"{p['nome']} aprende {T.FEITICOS[f].get('nome', f)} no Pomar dos Sete" + (f", e já não sabe por que o nome de {E['gente'][k]['nome']} o comovia" if k else '')) + __import__('elementos_var').aprendeu(E, pid, f)


TRAS = dict(prata=60, pego=15, dias=3)
def barra_branca(E, pid, a, lid):
    import estado
    if not a: return f"A porta de trás: por {TRAS['prata']} de prata um barqueiro põe a carga do outro lado, e por {TRAS['dias']} dias nem o portão, nem o selo, nem a Torre perguntam por ela. {TRAS['pego']} em 100, o fiscal espera na praia: a paga se perde e ele fica conhecido (procurado, com aviso). O metal que cala a magia o barqueiro não leva. `servico vai`"
    if a[0].lower() != 'vai': sys.exit('`reinos.py servico vai`. Nada mudou.')
    ef = _prata(E, pid, lid, TRAS['prata']); nm = E['gente'][pid]['nome']; m = _m(E, pid)
    if estado.sorte(E, f'reinos|tras|{pid}').randint(1, 100) <= TRAS['pego']:
        pr = dict(m.get('procurado') or {}); x = dict(pr.get('r_orvalia') or dict(g=0, desde=_dia(E), premio=0)); pr['r_orvalia'] = dict(x, g=max(1, x.get('g', 0)), por='guia')
        return _faz(E, pid, lid, ef + [_poe(pid, 'procurado', pr)], f"o fiscal do sal esperava {nm} na praia: a carga volta, a prata não, e o nome dele fica no rol")
    ate = _dia(E) + TRAS['dias']; return _faz(E, pid, lid, ef + _adormece(m, pid, ('guia', 'selo', 'oferta'), ate), f"a carga de {nm} passa pela porta de trás: até o Dia {ate} ninguém pergunta")


# ---------- Quitânia ----------
def mealha(E, pid, a, lid):
    if not a: return 'Ler o Muro: 10 de prata e um nome, e se sabe a quem ele deve e quanto. Só há cordão de quem deve ou nasceu em Quitânia; e quem pergunta também fica anotado. `servico NOME`'
    ef = _prata(E, pid, lid, 10); k, q = _acha(E, a)
    if not q: sys.exit(f"o arquivista não acha \"{' '.join(a)}\". Nada mudou, nem a prata.")
    nos = (q.get('marca') or {}).get('nos') or {}; quem = lambda x: E['gente'][x]['nome'] if x in E['gente'] else {'casa_mae': 'a Casa-Mãe', 'trigal': 'a Casa Trigal', 'mealheiro': 'a Casa Mealheiro'}.get(x, str(x))
    f = getattr(R.parte('leis'), 'nos_de', None); puro = f(E, k) if f and not nos else None
    if nos: t = f"{q['nome']} deve " + ' · '.join(f"{math.ceil(n.get('valor', 0))} a {quem(n.get('de'))} (vence no Dia {n.get('vence')})" for n in nos.values() if n)
    elif isinstance(puro, dict) and puro.get('valor'): t = f"{q['nome']} deve {puro['valor']}" + (f" a {quem(puro['de'])}" if puro.get('de') else '')
    else: t = f"não há cordão com o nome de {q['nome']}: não deve nada a leste"
    return _faz(E, pid, lid, ef, 'no Muro de Mealha, ' + t)


PENHOR = dict(n=3, parte=0.70, volta=28, chance=0.25)
def _vencidas(E):
    """as três peças da semana, com o nome de quem as deixou: função pura da semana"""
    import estado, itens, nomes as NM, tabelas as T, mercado
    out = []
    for k in range(PENHOR['n']):
        r = estado.sorte_fixa(E, f'reinos|penhor|{_semana(E)}|{k}'); cat = r.choice((0, 1, 1)); dono = r.choice(NM.CASA_COMUM); fam = r.choice(('espada', 'machado', 'lança', 'martelo', 'adaga', 'arco')); fam = fam if fam in itens.FAMILIAS else sorted(itens.FAMILIAS)[0]
        it = itens.item('arma', cat, f"{fam[0].upper() + fam[1:]} dos {dono}", familia=fam); it['dur'] = [max(1, int(it['dur'][1] * r.uniform(.5, .9))), it['dur'][1]]
        out.append((it, f'alguém dos {dono}', max(1, math.ceil(mercado.valor(it) * PENHOR['parte']))))
    return out
def penhor_da_ribeira(E, pid, a, lid):
    V = _vencidas(E); m = _m(E, pid); foi = m.get('leilao') or []; foi = foi[1] if foi and foi[0] == _semana(E) else []
    if not a: return 'Peça de prazo vencido, até três por semana, a 70% do preço, com o nome de quem a deixou. Em 28 dias, 1 em 4 de o dono vir pedi-la de volta. ' + ' · '.join(f"{i + 1}) {it['nome']} ({it['dur'][0]}/{it['dur'][1]}), de {d}: {c} de prata" + (' [levada]' if i in foi else '') for i, (it, d, c) in enumerate(V)) + '. `servico N`'
    if not a[0].isdigit() or not 1 <= int(a[0]) <= len(V): sys.exit('qual das três? `reinos.py servico N`. Nada mudou.')
    i = int(a[0]) - 1; it, dono, c = V[i]
    if i in foi: sys.exit('essa já saiu nesta semana. Nada mudou.')
    ef = _prata(E, pid, lid, c); it = dict(it, dono=pid, historia=[f"Dia {_dia(E)}: penhor vencido {'de ' + dono} em Penhor da Ribeira"]); iid = f"i{E['itens']['seq'] + 1:04d}"
    L = list(R._oc(E, 'reinos/penhor') or [])
    import estado; txt = f"{E['gente'][pid]['nome']} arremata {it['nome']} no leilão, por {c}"
    antes = set(E['itens']['itens']); estado.aplica(E, 'servico', ef + [['item', 'nasce', it], _poe(pid, 'leilao', [_semana(E), foi + [i]])], onde=lid, quem=[pid], texto=txt); novo = next(iter(set(E['itens']['itens']) - antes), iid)
    if estado.sorte_fixa(E, f'reinos|penhor|dono|{novo}').random() < PENHOR['chance']: estado.aplica(E, 'reino', [['mundo', 'oculto', 'reinos/penhor', 'poe', L + [[novo, dono, c, _dia(E) + 7 + estado.sorte_fixa(E, 'penhor|' + novo).randint(0, PENHOR['volta'] - 7)]]]], texto='(segredo do Mestre) o dono do penhor soube quem o levou')
    return txt + '.'


COLHE = dict(prata=100, comida=180, dias=60, seca=0.25, melhor=2)
def trigais(E, pid, a, lid):
    if not a: return f"Colheita comprada em pé: {COLHE['prata']} de prata hoje, {COLHE['comida']} de comida em {COLHE['dias']} dias, postas no povoado que ele disser (o povo de lá come, e lembra). 1 em 4 de vir só metade (seca); estrada fechada ou guerra no caminho, também. `servico LUGAR`"
    n = ' '.join(a).lower(); d = next((k for k, l in E['lugares'].items() if l.get('pop') and n in (k, l['nome'].lower())), None)
    if not d: sys.exit(f"\"{' '.join(a)}\" não é povoado que o carroceiro conheça. Nada mudou.")
    L = list(R._oc(E, 'reinos/colheita') or [])
    if any(x[0] == pid for x in L): sys.exit('uma colheita de cada vez: a outra ainda está em pé. Nada mudou.')
    ate = _dia(E) + COLHE['dias']
    return _faz(E, pid, lid, _prata(E, pid, lid, COLHE['prata']) + [['mundo', 'oculto', 'reinos/colheita', 'poe', L + [[pid, d, ate]]]], f"{E['gente'][pid]['nome']} compra em pé uma colheita de Trigais, para {E['lugares'][d]['nome']}, no Dia {ate}")


JURA = dict(prata=30, bem='linho-de-jura', dias=14, parte=0.25)
def juramento(E, pid, a, lid):
    import estado
    J = R._oc(E, 'reinos/juras') or {}
    if not a: return f"A jura de linho: um fio de linho-de-jura e {JURA['prata']} de prata, sobre um acordo entre dois que se ouvem. Quem o quebra perde um quarto do fôlego por {JURA['dias']} dias, e a notícia corre; vale para ele também. `servico PESSOA o que se jurou`"
    k, q = _acha(E, a[:1]); p = E['gente'][pid]
    if not q or k == pid or q.get('estado') != 'vivo' or estado.onde(E, k) != lid: sys.exit('os dois têm de estar ali, um diante do outro. Nada mudou.')
    if len(a) < 2: sys.exit('e o que se jura? `reinos.py servico PESSOA o que se jurou`. Nada mudou.')
    if (p.get('carga') or {}).get(R.chave_bem(JURA['bem']), 0) < 1: sys.exit('falta o fio de linho-de-jura. Nada mudou.')
    n = str(len(J) + 1)
    return _faz(E, pid, lid, _prata(E, pid, lid, JURA['prata']) + [['pessoa', pid, f"carga.{R.chave_bem(JURA['bem'])}", 'soma', -1], ['mundo', 'oculto', 'reinos/juras', 'poe', dict(J, **{n: dict(a=pid, b=k, o=' '.join(a[1:]), dia=_dia(E))})]], f"{p['nome']} e {q['nome']} atam o linho na Casa das Duas Penas (jura {n}): {' '.join(a[1:])}")
def quebra_jura(E, pid, a):
    """(o Mestre, quando a cena mostra) `reinos.py quebrou N PESSOA`: a jura de linho cobra-se sozinha"""
    J = dict(R._oc(E, 'reinos/juras') or {}); n = a[0] if a else ''; j = J.get(n); k, q = _acha(E, a[1:]) if len(a) > 1 else (None, None)
    if not j or k not in (j['a'], j['b']): sys.exit('uso: `reinos.py quebrou N PESSOA` (N é o número da jura; a pessoa, um dos dois). Nada mudou.')
    del J[n]; ef = [['mundo', 'oculto', 'reinos/juras', 'poe', J], _poe(k, 'fio', _dia(E) + JURA['dias'])]; t = f"{q['nome']} quebrou a jura de linho: {j['o']}"
    outro = j['b'] if k == j['a'] else j['a']
    import gente; ef += gente.lembra(E, outro, k, 'quebrou a jura de linho', -4)
    return _faz(E, k, E['gente'][k]['lugar'], ef + R.nova(E, E['gente'][k]['lugar'], t, 2, ja=ef), t)
@G.em('luta.cenario')
def _fio(E, S, C):
    """o fio que a jura quebrada atou: um quarto do fôlego a menos, enquanto dura"""
    if not R.vale(E): return None
    for f in S['L']:
        p = E['gente'].get(f.get('id')) if f.get('id') else None
        if p and ((p.get('marca') or {}).get('fio') or 0) >= E['relogio']['dia'] and f.get('folmax'): f['folmax'] = max(1, f['folmax'] - math.ceil(f['folmax'] * JURA['parte'])); f['fol'] = min(f['fol'], f['folmax'])


# ---------- Grundar ----------
def porta_da_neve(E, pid, a, lid):
    import estado
    if not a: return 'A contagem: 1 prego e um nome, e Hargia diz se passou por ali, quando, com quem, e se saiu. O livro só conta quem cruzou a Porta; quem veio por outro caminho não está nele. `servico NOME`'
    k, q = _acha(E, a)
    if not q: sys.exit(f"Hargia não tem \"{' '.join(a)}\" no livro. Nada mudou.")
    ef, diz = R.paga(E, pid, lid, 'prego', 1); m = q.get('marca') or {}; r = R.reino_de(E, q.get('lugar')); v = R._oc(E, 'reinos/porta') or {}
    if k in v: t = f"{q['nome']} entrou no Dia {v[k]['dia']}" + (f", com {v[k]['com']}" if v[k].get('com') else ', sem ninguém') + ('; ainda não saiu' if r == 'r_grundar' else '; já saiu')
    elif q.get('povo') == 'anão' and estado.sorte_fixa(E, 'reinos|saiu|' + k).random() < .5: x = estado.sorte_fixa(E, 'reinos|quando|' + k); t = f"{q['nome']} saiu por esta porta no ano de {x.randint(max(1212, 1219 - (q.get('idade') or 40) + 16), 1218)}, {x.choice(('sem ninguém', 'com uma mula', 'atrás de um irmão'))}, e não voltou"
    else: t = f"{q['nome']} não passou por aqui"
    return _faz(E, pid, lid, ef, 'no livro da Porta: ' + t) + f' (Pagou {diz}.)'


BRASA = dict(pregos=6, cat=4, dias=28)
def fornalha_do_meio(E, pid, a, lid):
    if not a: return f"Levar a brasa: {BRASA['pregos']} pregos, e uma panela com o fogo de 611. Come 1 de carvão da carga dele por dia, e a chuva sem capa a apaga. `reinos.py brasa` a põe na oficina onde ele estiver: por {BRASA['dias']} dias o fogo dali é de mestre, para todos que lá forjam. `servico leva`"
    if a[0].lower() != 'leva': sys.exit('`reinos.py servico leva`. Nada mudou.')
    if _m(E, pid).get('brasa611'): sys.exit('ele já leva uma brasa. Nada mudou.')
    if (E['gente'][pid].get('carga') or {}).get('carvão', 0) < 1: sys.exit('sem carvão na carga a brasa morre antes da porta. Nada mudou.')
    ef, diz = R.paga(E, pid, lid, 'prego', BRASA['pregos'])
    return _faz(E, pid, lid, ef + [_poe(pid, 'brasa611', _dia(E))], f"{E['gente'][pid]['nome']} leva numa panela o fogo de 611") + f' (Pagou {diz}.)'
def poe_brasa(E, pid, a):
    import estado
    lid = E['gente'][pid]['lugar']; l = E['lugares'][lid]
    if not _m(E, pid).get('brasa611'): sys.exit('ele não leva brasa nenhuma. Nada mudou.')
    if not l.get('oficina') or estado.fora(E, pid): sys.exit('é preciso uma oficina. Nada mudou.')
    B = dict(R._oc(E, 'reinos/brasa') or {})
    if B.get(lid): sys.exit('o fogo dali já é o de 611. Nada mudou.')
    era = (l.get('preparo') or {}).get('fogo') or 0; B[lid] = dict(era=era, ate=_dia(E) + BRASA['dias'])
    return _faz(E, pid, lid, [_poe(pid, 'brasa611', None), ['lugar', lid, 'preparo.fogo', 'poe', max(era, BRASA['cat'])], ['mundo', 'oculto', 'reinos/brasa', 'poe', B]], f"o fogo de 611 pega na oficina de {l['nome']}: até o Dia {B[lid]['ate']}, fogo de mestre")


SOPA = dict(dias=7, prata=6, bem='barba-do-fundo')
def candeia(E, pid, a, lid):
    tem = (E['gente'][pid].get('carga') or {}).get(R.chave_bem(SOPA['bem']), 0) >= 1
    if not a: return f"A sopa de três dias, uma vez por lua: por {SOPA['dias']} dias o primeiro bloco pesado do dia não cansa. No sétimo, ele sonha com quem mais magoou, e acorda sem ter descansado (2 de cansaço). Paga-se com {'1 de barba-do-fundo, ou ' if _ha(SOPA['bem']) else ''}{SOPA['prata']} de prata. `servico come`"
    if a[0].lower() != 'come': sys.exit('`reinos.py servico come`. Nada mudou.')
    if _vez(E, pid, 'sopa_lua', 1, 28) < 1: sys.exit('nesta lua ele já comeu dela. Nada mudou.')
    ef = [['pessoa', pid, f"carga.{R.chave_bem(SOPA['bem'])}", 'soma', -1]] if tem else _prata(E, pid, lid, SOPA['prata'])
    return _faz(E, pid, lid, ef + [_poe(pid, 'sopa', _dia(E)), _usa(E, pid, 'sopa_lua', 1, 28)], f"{E['gente'][pid]['nome']} come a sopa de três dias no Salão das Panelas")


def poco_do_eco(E, pid, a, lid):
    if not a: return 'Escutar a peça: 3 pregos, e o poço diz em voz alta o que ela esconde (a praga, a obra que não é de quem se diz, o que já fez). Quem estiver perto também ouve. `servico ITEM`'
    it = E['itens']['itens'].get(a[0])
    if not it or it.get('dono') != pid: sys.exit('a peça tem de ser dele, e estar com ele. Nada mudou.')
    ef, diz = R.paga(E, pid, lid, 'prego', 3); oc = R._oc(E, 'peca/' + a[0]) or {}; L = []
    if it.get('maldita'): L.append('há uma praga nela')
    fez = it.get('feito_por'); L.append(f"a mão que a fez é a de {E['gente'][fez]['nome'] if fez in E['gente'] else fez}" if fez else 'ninguém lhe deu nome')
    if oc.get('toque'): L.append('três mestres já bateram nela')
    if it.get('historia'): L.append('ela repete: ' + str(it['historia'][-1]))
    t = f"o poço diz de {it['nome']}: " + '; '.join(L); per = [k for k, q in E['gente'].items() if k != pid and q.get('lugar') == lid and q.get('estado') == 'vivo']
    if it.get('maldita') and per: import gente; ef += [x for k in per[:6] for x in gente.lembra(E, k, pid, 'trouxe peça com praga ao Poço', -1)]
    return _faz(E, pid, lid, ef, t) + f' (Pagou {diz}.)' + (' Quem estava no Banco dos Surdos ouviu.' if per else '')


def livro_de_pedra(E, pid, a, lid):
    import tabelas_mundo as M, itens
    if not a: return 'Procurar um nome: 1 prego. De um ferreiro ou de uma peça: quem fez, com quem aprendeu, a melhor obra. Nome raspado não responde. `servico NOME` ou `servico ITEM`'
    it = E['itens']['itens'].get(a[0]); k, q = (it.get('feito_por'), E['gente'].get(it.get('feito_por'))) if it else _acha(E, a)
    ef, diz = R.paga(E, pid, lid, 'prego', 1)
    if not q: t = 'não há letra para essa peça: ninguém assinou' if it else f"\"{' '.join(a)}\" não está na parede"
    else:
        ob = [x for x in E['itens']['itens'].values() if x.get('feito_por') == k]; me = max(ob, key=lambda x: (x['cat'], x['dur'][1]), default=None); mt = (q.get('marca') or {}).get('mestre') or next((z for z, v in (q.get('lacos') or {}).items() if v in ('mestre', 'pai', 'mãe') and ((E['gente'].get(z) or {}).get('maestria') or {}).get('forja')), None)
        t = f"{q['nome']}: " + (f"aprendeu com {E['gente'][mt]['nome']}" if mt in E['gente'] else 'não se diz com quem aprendeu') + (f"; a melhor obra é {me['nome']} ({itens.CATS[me['cat']]})" if me else '; nenhuma obra na parede')
    return _faz(E, pid, lid, ef, 'no Livro de Pedra: ' + t) + f' (Pagou {diz}.)'


def _materia_da(it):
    import oficio
    m = dict(oficio.materia_de(it)); d = it.get('materia_de')
    if isinstance(d, str) and m: k = max(m, key=lambda x: m[x]); m[d] = m.get(d, 0) + 1; m[k] = max(0, m[k] - 1)
    return {k: v for k, v in m.items() if v > 0}
def escoria(E, pid, a, lid):
    it = E['itens']['itens'].get(a[0]) if a else None
    if not a: return 'Refundir: desfaz uma peça dele e devolve toda a matéria dela. A peça e a história acabam; o núcleo, os efeitos e o encanto não voltam. 1 bloco pesado. `servico ITEM`'
    if not it or it.get('dono') != pid: sys.exit('a peça tem de ser dele. Nada mudou.')
    if it['tipo'] not in ('arma', 'armadura', 'escudo', 'ferramenta'): sys.exit('isso o Monte não desfaz. Nada mudou.')
    if it.get('uso'): sys.exit('está em uso: tire antes (`ato.py tirar`). Nada mudou.')
    if it.get('maldita'): sys.exit('peça com praga ninguém aqui põe no fogo. Nada mudou.')
    R.livre(E, pid, a[0])
    m = _materia_da(it); nm = it['nome']; n, pq = _anda(E, pid, 1, 'pesado', f"{E['gente'][pid]['nome']} refunde {nm} no Monte", mais=lambda i: [['item', a[0], 'some']] + [['pessoa', pid, 'carga.' + k, 'soma', v] for k, v in m.items()])
    return f"{nm} acabou. Volta à carga: {', '.join(f'{v} de {__import__('estado').nome_bem(k)}' for k, v in m.items())}." if n else f'Não deu: {pq}.'


# ---------- as Marés ----------
RIO = {'penha_das_rosas': 4, 'varzea_da_nevoa': 6}; RIO_CARGA = 60; RIO_FURADAS = 3
def foz_da_penha(E, pid, a, lid):
    import ceu, estado, viagem
    ag = estado.agora(E); choveu = any(ceu.nome(E, 'penha_das_rosas', t) == 'chuva' for t in range(max(0, ag - 18), ag + 1)); cg = sum((E['gente'][pid].get('carga') or {}).values())
    if not a: return f"Subir o rio: {RIO_FURADAS} furadas, e um barco o leva com até {RIO_CARGA} de carga a Penha das Rosas ({RIO['penha_das_rosas']} blocos) ou Várzea da Névoa ({RIO['varzea_da_nevoa']}), sem estrada e sem bando. Só se choveu nos últimos três dias: agora, {'o rio está cheio' if choveu else 'o rio está raso, e não sobe'}. `servico LUGAR`"
    n = ' '.join(a).lower(); d = next((k for k in RIO if k in E['lugares'] and n in (k, E['lugares'][k]['nome'].lower())), None)
    if not d: sys.exit('o barco sobe a Penha das Rosas ou a Várzea da Névoa. Nada mudou.')
    if not choveu: sys.exit('o rio está raso: não choveu nos últimos três dias. Nada mudou.')
    if cg > RIO_CARGA: sys.exit(f'o barco leva até {RIO_CARGA} de carga, e ele tem {cg}. Nada mudou.')
    if (pq := G.primeiro('viagem.recusa', E, pid, R.ponte('r_mares'), d)): sys.exit(pq)
    ef, diz = R.paga(E, pid, lid, 'furada', RIO_FURADAS); nm = E['gente'][pid]['nome']
    _faz(E, pid, lid, ef, f'{nm} paga a subida do rio'); _anda(E, pid, RIO[d], 'nada', f'{nm} sobe o rio', 'viagem', para=False)      # no meio do rio não se desce: como no barco, a viagem vai até o fim
    if E['gente'][pid]['estado'] != 'vivo': return f'{nm} não chegou.'
    con = sorted(viagem.conhecidos(E, pid) | {d})
    t = _faz(E, pid, d, [['pessoa', pid, 'lugar', 'poe', d], _poe(pid, 'conheceu', con)], f"{nm} desce do barco em {E['lugares'][d]['nome']}")
    return '\n'.join([t + f' (Pagou {diz}.)'] + G.junta('viagem.chega', E, pid))


VEZ_PEDE = dict(furadas=10, semana=7)
def barra_grande(E, pid, a, lid):
    import estado
    V = getattr(R.parte('leis'), 'vez_proximas', None)      # vez_proximas(E) → [(k, nome)] as duas em disputa; a conta da lei da vez lê oculto['reinos/vez_quer'] = [lua, k]
    if not V: return 'Aqui não há nada que só aqui se tenha, por enquanto.'
    d = _dia(E); falta = 28 - d % 28; duas = V(E); g = E['gente'][pid]; import tabelas as T; ch = max(10, min(80, 30 + 5 * T.bonus(g['atributos'].get('Carisma', g['atributos']['Vontade']))))
    if not a: return f"Falar à Mesa, na semana antes da maré grande (faltam {falta} dias): {VEZ_PEDE['furadas']} furadas de aguardente e uma fala difícil ({ch} em 100). Ganhou, a próxima lei da vez é a que ele quer, entre duas: " + ' ou '.join(f'{k} ({n})' for k, n in duas) + '. Perdeu, a aguardente bebeu-se. `servico LEI`'
    if falta > VEZ_PEDE['semana']: sys.exit(f'a Mesa só ouve disso na semana antes da maré grande (faltam {falta} dias). Nada mudou.')
    if a[0].lower() not in [k for k, _ in duas]: sys.exit('só entre as duas que estão na mesa. Nada mudou.')
    if _m(E, pid).get('mesa_mares') == d // 28: sys.exit('nesta maré ele já falou. Nada mudou.')
    ef, diz = R.paga(E, pid, lid, 'furada', VEZ_PEDE['furadas']); ok = estado.sorte(E, f'reinos|mesa|{pid}').randint(1, 100) <= ch
    return _faz(E, pid, lid, ef + [_poe(pid, 'mesa_mares', d // 28)] + ([['mundo', 'oculto', 'reinos/vez_quer', 'poe', [d // 28 + 1, a[0].lower()]]] if ok else []), f"a Mesa das Marés bebe com {g['nome']}" + (f': na próxima maré, {dict(duas)[a[0].lower()]}' if ok else ' e vota em outra coisa')) + f' (Pagou {diz}.)'


CORDA = dict(bem='metal:0', n=10, blocos=4, furadas=9)
def cordame(E, pid, a, lid):
    if not a: return f"Prego de navio, uma vez por semana: {CORDA['n']} de metal Comum e {CORDA['blocos']} blocos de bancada, por {CORDA['furadas']} furadas. A furada derrete na chuva e só vale nos portos. `servico faz`"
    if a[0].lower() != 'faz': sys.exit('`reinos.py servico faz`. Nada mudou.')
    p = E['gente'][pid]
    if _vez(E, pid, 'navio') < 1: sys.exit('nesta semana a Companhia já tem os pregos dele. Nada mudou.')
    if (p.get('carga') or {}).get(CORDA['bem'], 0) < CORDA['n']: sys.exit(f"faltam {CORDA['n'] - (p.get('carga') or {}).get(CORDA['bem'], 0)} de metal Comum. Nada mudou.")
    if ((p.get('maestria') or {}).get('forja') or 0) < 1: sys.exit('é serviço para quem já sabe forjar. Nada mudou.')
    if (E['lugares'][lid].get('estoque') or {}).get('sal', 0) < 3 * CORDA['furadas']: sys.exit('o porto está sem sal para prensar a paga. Nada mudou.')
    f, pq = _anda(E, pid, CORDA['blocos'], 'pesado', f"{p['nome']} bate prego de navio no Estaleiro", 'forjar', uso=('bancada', 'forja'))
    if f < CORDA['blocos']: return f'{f} de {CORDA["blocos"]} blocos, e parou: {pq}. A Companhia não paga por meia caixa; o metal continua com ele.'
    q = _m(E, pid).get('furadas') or 0
    return _faz(E, pid, lid, [['pessoa', pid, f"carga.{CORDA['bem']}", 'soma', -CORDA['n']], ['estoque', lid, CORDA['bem'], 'soma', CORDA['n']], ['estoque', lid, 'sal', 'soma', -3 * CORDA['furadas']], _poe(pid, 'furadas', q + CORDA['furadas']), _usa(E, pid, 'navio')], f"{p['nome']} entrega uma caixa de pregos à Companhia da Corda, por {CORDA['furadas']} furadas")


COSTURA = dict(dias=3, metal=('metal:1', 3), blocos=6)
def porto_manco(E, pid, a, lid):
    p = E['gente'][pid]; m = _m(E, pid); gr = [i for i, x in enumerate(p['feridas']) if x.get('grave')]; deve = m.get('mao_de_aco')
    if not a: return ('Nessico costura: a ferida grave vira leve em 3 dias, se ele fica. Não cobra prata: fica-se devendo uma mão de aço, e enquanto não a der, não há segunda costura e a gente do porto não esquece. '
                      + (f"Ele deve uma desde o Dia {deve}: `servico mao` ({COSTURA['metal'][1]} de metal Incomum e {COSTURA['blocos']} blocos). " if deve else '') + ('`servico costura`' if gr else 'Ele não tem ferida grave.'))
    if a[0].lower() == 'mao':
        b, n = COSTURA['metal']
        if not deve: sys.exit('ele não deve mão nenhuma. Nada mudou.')
        if (p.get('carga') or {}).get(b, 0) < n: sys.exit(f'são {n} de metal Incomum. Nada mudou.')
        f, pq = _anda(E, pid, COSTURA['blocos'], 'leve', f"{p['nome']} faz uma mão de aço que fecha", 'forjar', uso=('bancada', 'forja'))
        if f < COSTURA['blocos']: return f'Parou: {pq}. A mão ficou por fazer; o metal continua com ele.'
        import gente; return _faz(E, pid, lid, [['pessoa', pid, 'carga.' + b, 'soma', -n], _poe(pid, 'mao_de_aco', None)] + gente.lembra(E, 'nessico', pid, 'fez a mão de aço', 3), f"{p['nome']} dá a Nessico uma mão de aço que fecha")
    if a[0].lower() != 'costura': sys.exit('`reinos.py servico costura`, ou `mao`. Nada mudou.')
    if not gr: sys.exit('ele não tem ferida grave. Nada mudou.')
    if deve: sys.exit('falta a mão de aço da outra vez. Nada mudou.')
    import tabelas_mundo as M
    f = 0; pq = None; est = lambda: E['lugares'][lid]['estoque'].get('comida', 0) >= 1
    prato = lambda j: ([_poe(pid, 'mao_de_aco', _dia(E))] if f + j == 0 else []) + ([['pessoa', pid, 'fome', 'soma', M.REFEICAO], ['estoque', lid, 'comida', 'soma', -1]] if j == 0 and est() else [])      # a Enfermaria dá o prato e a cama
    for _ in range(COSTURA['dias']):
        for n, esf, tipo, dorme in ((4, 'descanso', 'descansar', None), (2, 'nada', 'dormir', 'cama')):
            k, pq = _anda(E, pid, n, esf, f"{p['nome']} fica na Enfermaria", tipo, dorme=dorme, para=False, mais=prato if n == 4 else None); f += k
            if k < n: break
        if k < n: break
    p = E['gente'][pid]; gr = [i for i, x in enumerate(p['feridas']) if x.get('grave')]
    if p['estado'] != 'vivo' or f < COSTURA['dias'] * 6: return f'A costura não acabou: {pq}.'
    if not gr: return 'A ferida já tinha fechado o bastante. A mão de aço fica devida.'
    x = p['feridas'][gr[0]]; return _faz(E, pid, lid, [['ferida', pid, 'sara', gr[0]], ['ferida', pid, 'abre', x['parte'], False]], f"Nessico costura {p['nome']}: a ferida ({x['parte']}) agora é leve; ele fica a dever uma mão de aço")


# ---------- os que vivem num comando das leis ----------
def _aponta(texto, *cs):
    """o serviço que é um comando das leis: só se oferece se o comando existe"""
    def f(E, pid, a, lid):
        C = R.comandos(); tem = [C[c][1] for c in cs if c in C]
        return texto + ' ' + ' · '.join(f'`reinos.py {x}`' for x in tem) + '.' if tem else 'Aqui não há nada que só aqui se tenha, por enquanto.'
    f.comandos = cs; return f


SERVICO = dict(altafonte=altafonte, vau_do_eco=vau_do_eco, lume_de_baixo=lume_de_baixo, pomar_dos_sete=pomar_dos_sete, barra_branca=barra_branca, mealha=mealha, penhor_da_ribeira=penhor_da_ribeira, trigais=trigais, juramento=juramento,
               porta_da_neve=porta_da_neve, fornalha_do_meio=fornalha_do_meio, candeia=candeia, poco_do_eco=poco_do_eco, livro_de_pedra=livro_de_pedra, escoria=escoria, foz_da_penha=foz_da_penha, barra_grande=barra_grande, cordame=cordame, porto_manco=porto_manco,
               dois_fiadores=_aponta('A mesa de letras: escrever letra de obra, pedir emprestado com penhor, trocar papel. O portador da letra ninguém escolhe.', 'letra', 'no', 'troca'),
               bigorna_velha=_aponta('A forja mestra (a oficina do lugar alcança a Lendária; pede vez), e o Toque: três mestres batem na peça, uma vez na vida dela.', 'toque'),
               sal_branco=_aponta('Prensar: 4 de sal viram 1 furada, até 12 por semana. Na chuva ela derrete.', 'prensar', 'quebrar'),
               lanterna=_aponta('A Feira sem Lanterna, só na noite da maré grande: compra-se no escuro, um saquinho e um caixote por pessoa.', 'feira'))
FORA_DE_USO = ('runal', 'vila_quite')                       # a runa que ouve e o refúgio: pedem o roubo da oficina e o cobrador que anda, que outras áreas trazem; até lá, a cara e nada mais
COMANDOS = {'brasa': (poe_brasa, 'brasa'), 'quebrou': (quebra_jura, 'quebrou N PESSOA')}


def _ha(bem): import estado; return bool(estado.bem_conhecido(R.chave_bem(bem)))
def pronto(cid):
    f = SERVICO.get(cid)
    if not f: return False
    if getattr(f, 'comandos', None): return any(c in R.comandos() for c in f.comandos)
    if cid == 'juramento': return _ha(JURA['bem'])          # o fio é matéria da área 1: sem ela, a Casa das Duas Penas não ata nada
    return cid != 'barra_grande' or hasattr(R.parte('leis'), 'vez_proximas')
TR.PRONTO = pronto


def servico(E, pid, a):
    import estado
    lid = E['gente'][pid]['lugar']; c = TR.CID.get(lid)
    if estado.fora(E, pid) or not c: sys.exit('só numa cidade das terras de fora, e com ele lá. Nada mudou.')
    return SERVICO[lid](E, pid, a, lid) if pronto(lid) else f"{c['nome']} não tem, por enquanto, nada que só ela venda."


# ---------- os pontos ----------
@G.em('luta.vai_lancar')
def _eco(S, f, k, alvo):
    """(Vau do Eco) o truque dobrado: o dado de 6 ao sair"""
    if not S.get('dobra'): return None
    import luta, tabelas as T
    if T.FEITICOS[k]['grau'] > 1: f.pop('eco', None); return None
    d = luta.D.d(6); f['eco'] = [k, d, False]
    return 'a casa o engole (o eco, 1): a Mana fica' if d == 1 else None
@G.em('luta.feitico', ordem=80)
def _eco_fere(dano, S, a, e, k, elemento):
    x = a.get('eco') if S.get('dobra') and isinstance(a, dict) else None
    if x and x[0] == k and x[1] == 6: x[2] = True; import luta; luta.diz(S, '    o eco repete o feitiço: em dobro'); return dano * 2
@G.em('luta.lancou')
def _eco_foi(S, f, k, alvo):
    x = f.pop('eco', None) if S.get('dobra') else None
    if x and x[0] == k and x[1] == 6 and not x[2]:
        import tabelas_magia as TM, magia_mundo, magia, luta
        if TM.FEITICOS[k].get('tipo') in ('dano', 'area', 'chuva'): return      # errou: não há o que dobrar
        q = min(magia.custo_ja(S, f, k), f.get('mana_max', 0) - f['mana']); f['mana'] += max(0, q); luta.diz(S, f"    o eco devolve a Mana a {f['nome']}")
@G.em('luta.lugar')
def _eco_diz(S): return ['o eco: feitiço de grau 0 ou 1 rola 1d6 ao sair (1: não sai; 6: em dobro)'] if S.get('dobra') else []


@G.em('fala.conta')
def _estranha(E, pid, ouvinte, degrau, jeito):
    """quem ele deu ao Pomar: a boa opinião que ela tem dele não o ajuda (ele não sabe o que ela espera)"""
    if not R.vale(E): return None
    if not ouvinte or (_m(E, pid).get('estranha') or {}).get(ouvinte, 0) <= _dia(E): return []
    import gente; o = gente.opiniao(E, ouvinte, pid); v = o[0] if isinstance(o, (tuple, list)) else o
    return [(-v, 'ele já não sabe quem ela é')] if v > 0 else []


@G.em('bloco')
def _bloco(E, pid, esforco, dorme):
    """a brasa come carvão e teme a chuva; a sopa tira o cansaço do primeiro bloco pesado do dia, e no sétimo traz o sonho"""
    if not R.vale(E): return None
    import estado
    m = _m(E, pid)
    if not (m.get('brasa611') or m.get('sopa')): return []
    import tabelas_mundo as M
    ef = []; d = _dia(E); p = E['gente'][pid]
    if m.get('brasa611'):
        lid = estado.onde(E, pid); rua = (E['lugares'].get(lid) or {}).get('tipo') in ('estrada', 'ermo'); morre = False
        if rua and not m.get('capa'):
            import ceu; morre = ceu.nome(E, lid, pid=pid) == 'chuva' and not any(it.get('dono') == pid and it.get('uso') and it.get('veste') == 'capa' for it in E['itens']['itens'].values())
        if not morre and E['relogio']['bloco'] == 0 and m['brasa611'] != d:
            if (p.get('carga') or {}).get('carvão', 0) >= 1: ef.append(['pessoa', pid, 'carga.carvão', 'soma', -1])
            else: morre = True
        if morre: ef.append(_poe(pid, 'brasa611', None))
    s = m.get('sopa')
    if s:
        if d - s >= SOPA['dias']: ef += [_poe(pid, 'sopa', None)]
        elif esforco == 'pesado' and m.get('sopa_dia') != d: ef += [['pessoa', pid, 'cansaco', 'soma', -M.ESFORCO['pesado']], _poe(pid, 'sopa_dia', d)]
    return ef


def chegou(E, pid, lid, r):
    """(reinos.py chama na chegada) Hargia escreve no livro quem cruza a Porta, e com quem"""
    if lid != 'porta_da_neve': return []
    import estado; v = (_m(E, pid).get('viagem') or {}); L = [E['gente'][k]['nome'] for k in v.get('com') or [] if k in E['gente'] and k != pid]
    estado.aplica(E, 'reino', [['mundo', 'oculto', 'reinos/porta', 'poe', dict(R._oc(E, 'reinos/porta') or {}, **{pid: dict(dia=_dia(E), **({'com': ', '.join(L)} if L else {}))})]], onde=lid, quem=[pid], texto=f"Hargia conta: {E['gente'][pid]['nome']} entra"); return []


def _magoou(E, pid):
    """quem ele mais magoou: a pessoa viva ou morta que guarda dele a soma mais funda"""
    L = [(sum(x.get('peso', 0) for x in q.get('memoria') or [] if x.get('de') == pid), k) for k, q in E['gente'].items() if k != pid]; L = [x for x in L if x[0] < 0]
    return min(L)[1] if L else None


def virada(E):
    import estado, gente, caixa
    d = _dia(E); oc = lambda k: R._oc(E, k)
    for pid, p in [(k, p) for k, p in E['gente'].items() if p.get('estado') == 'vivo' and (p.get('marca') or {}).get('sopa') is not None and d - p['marca']['sopa'] >= SOPA['dias']]:
        k = _magoou(E, pid); estado.aplica(E, 'reino', [_poe(pid, 'sopa', None), ['pessoa', pid, 'cansaco', 'soma', 2]], onde=p['lugar'], quem=[pid], texto=f"{p['nome']} sonha com {E['gente'][k]['nome'] if k else 'uma cadeira vazia'}, e acorda sem ter descansado")
    for k in [k for k in R.disse(E) if k.startswith('penhor_')]:      # ele disse que devolve: vale se a peça ainda está com ele, e com a prata que o reino tem hoje
        iid = k[7:]; dono, c = R.disse(E, k); it = E['itens']['itens'].get(iid); eu = R._eu(E); cf = min(c, R.cofre(E, 'r_quitania')); ok = bool(eu and it and it.get('dono') == eu)
        estado.aplica(E, 'reino', [R.disse_ef(k)] + ([['item', iid, 'uso', 'poe', None]] * bool((it or {}).get('uso')) + [['item', iid, 'some'], ['pessoa', eu, 'moedas', 'soma', cf], R.cofre_ef('r_quitania', -cf)] if ok else []), onde=E['gente'][eu]['lugar'] if eu else None, quem=[eu] if eu else [], texto=f"{it['nome']} volta ao filho de quem a deixou em penhor, por {cf} de prata" if ok else 'a peça do penhor não está mais com ele: quem veio buscá-la vai embora sem nada')
    B = oc('reinos/brasa') or {}
    if any(x['ate'] <= d for x in B.values()):
        for lid, x in [(l, x) for l, x in B.items() if x['ate'] <= d]:
            B = {k: v for k, v in B.items() if k != lid}; estado.aplica(E, 'reino', [['lugar', lid, 'preparo.fogo', 'poe', x['era']], ['mundo', 'oculto', 'reinos/brasa', 'poe', B]], onde=lid, texto=f"o fogo de 611 volta a ser fogo comum {estado.em(E, lid)}")
    for x in [x for x in oc('reinos/colheita') or [] if x[2] <= d]:
        pid, lid, _ = x; resto = [y for y in oc('reinos/colheita') if y != x]; meia = estado.sorte_fixa(E, f'reinos|colheita|{pid}|{x[2]}').random() < COLHE['seca'] or any(l.get('fechada') and lid in l.get('ponta', []) for l in E['lugares'].values() if l.get('tipo') == 'estrada')
        n = COLHE['comida'] // (2 if meia else 1); ef = [['mundo', 'oculto', 'reinos/colheita', 'poe', resto], ['estoque', lid, 'comida', 'soma', n]]
        nm = E['gente'][pid]['nome']; ef += [z for k, q in E['gente'].items() if q.get('lugar') == lid for z in gente.lembra(E, k, pid, 'mandou trigo quando ninguém mandava', COLHE['melhor'])]
        estado.aplica(E, 'reino', ef + R.nova(E, lid, f"chegaram {n} de trigo de Trigais, pagas por {nm}" + (', metade do que vinha' if meia else ''), 1, ja=ef), onde=lid, texto=f"a colheita de Trigais chega {estado.em(E, lid)}: {n} de comida")
    for x in [x for x in oc('reinos/penhor') or [] if x[3] <= d]:
        iid, dono, c, _ = x; it = E['itens']['itens'].get(iid); eu = R._eu(E); resto = [y for y in oc('reinos/penhor') if y != x]; tira = ['mundo', 'oculto', 'reinos/penhor', 'poe', resto]
        cf = min(c, R.cofre(E, 'r_quitania'))
        if it and it.get('dono') == eu and eu and not estado.fora(E, eu) and not it.get('uso') and cf > 0:
            caixa.nova(E, dono, f"de volta {it['nome']}, que deixou em penhor: era do pai, e traz {cf} de prata", d + 7, dict(a=f'devolve, por {cf} de prata (levam-na na virada do dia)', b='fica com ela: comprou, é dele'),
                       dict(a=[R.disse_ef(f'penhor_{iid}', [dono, cf])], b=[_poe(eu, 'penhor_nao', d)]), 'b', motivo='o leilão disse quem a levou', mais=[tira])
        else: estado.aplica(E, 'reino', [tira], texto='(segredo do Mestre) o dono do penhor desiste')
