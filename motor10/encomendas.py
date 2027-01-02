#!/usr/bin/env python3
"""encomendas.py — MOTOR 10, A ENCOMENDA COM HISTÓRIA. Alguém com nome pede a mão do personagem por um motivo que o mundo já guarda; aceitar, dar de graça ou recusar muda o que acontece depois.

  O PEDIDO chega na caixa (uma aberta por vez; a cada 9 a 18 dias; `virada`): a) aceita pela prata · b) faz de graça (a pessoa fica devendo) · c) diz não
  A ENTREGA: python3 oficio.py entrega ITEM (ou o bem: `entrega cura:0`): a obra NOVA, da mão dele, da categoria pedida ou melhor, a quem pediu, onde essa pessoa mora; sem dizer o quê, vai a que ele tem e serve
  QUEM PEDE mora no lugar dele; se ali ninguém tem motivo, na vila que fica a uma estrada, depois a duas, depois a três (o recado anda): em metade dos lugares do mundo não há motivo nenhum à porta
  O DESFECHO vem dias depois, com dado do mundo (estado.sorte), e corre como notícia: a peça na mão de outro faz coisas. Peça melhor, chance melhor. Sem peça, a história acontece do mesmo jeito.
Tudo fica em marca.encomendas do personagem: {L: [as abertas e as entregues à espera do desfecho], prox: o dia da próxima, fim: [as últimas cinco, em uma linha]}
"""
import sys
import tabelas as T
import tabelas_mundo as M
import tabelas_encomendas as X
import estado


def _dia(E): return E['relogio']['dia']
def _vivo(E, k): p = E['gente'].get(k) if isinstance(k, str) else None; return p if isinstance(p, dict) and p.get('estado') == 'vivo' else None
def _m(E, pid): x = (E['gente'][pid].get('marca') or {}).get('encomendas'); return x if isinstance(x, dict) else {}
def _poe(pid, m): return ['pessoa', pid, 'marca.encomendas', 'poe', m]
def _nota(E, t): E['turno'].setdefault('notas', []).append('(só o Mestre) ' + t)
def _nome(E, k): return E['gente'][k]['nome'] if k in E['gente'] else str(k)
def _Mai(t): return t[:1].upper() + t[1:]
def _um(nm):
    """"uma espada Incomum", "um frasco de fogo Raro"; a peça que já tem nome próprio não leva artigo ("Dente do Brejo")"""
    from itens import FEMININAS
    return nm if nm[:1].isupper() else ('uma ' if nm.split()[0] in FEMININAS + ('armadura', 'poção', 'pedra', 'gazua', 'varinha') else 'um ') + nm


def oficio_dele(p):
    """o ofício de quem faz: o de maior maestria entre os quatro, ou None (sem mão de Iniciante, ninguém encomenda)"""
    mm = p.get('maestria') or {}; of = max(X.OFICIOS, key=lambda k: mm.get(k, 0)); return of if mm.get(of, 0) >= X.MAO else None


# ---------- os motivos que o estado já guarda ----------
def _aneis(E, pid):
    """de onde o pedido pode vir: [[o lugar dele], [os lugares de povo a uma estrada aberta], [a duas], ...] até X.ALCANCE. Vale o primeiro em que houver motivo: a encomenda de casa vem antes da de longe"""
    import regiao
    S = regiao.saltos(E, E['gente'][pid]['lugar']); return [sorted(k for k, l in E['lugares'].items() if isinstance(l, dict) and l.get('pop') and S.get(k) == n) for n in range(X.ALCANCE + 1)]


def _anos(q):
    """a idade na conta dos humanos (o adulto aos 16): o elfo de 80 conta 16. Sem idade no registro, é adulto"""
    import tabelas_povos as TP
    return 20 if q.get('idade') is None else q['idade'] * TP.POVOS['humano']['vida'][0] / TP.POVOS.get(q.get('povo'), TP.POVOS['humano'])['vida'][0]


def _candidatos(E, pid, onde=None):
    """[(modelo, quem pede, {alvo, frente...})] de toda história que o mundo de agora deixa contar, nos lugares de povo de `onde` (sem dizer: o dele).
    Quem guarda mágoa dele não bate à porta dele, nem a criança de colo; e o doente e o filho por quem se pede vivem ali, com quem pede"""
    import frentes, gente
    p = E['gente'][pid]; G = E['gente']; out = []; L_ = [k for k in ([p['lugar']] if onde is None else onde) if (E['lugares'].get(k) or {}).get('pop')]
    fr = {f['onde']: (k, f) for k, f in frentes.ativas(E).items() if f.get('tipo') == 'ameaça' and f.get('molde') != 'guerra' and f.get('passo', 0) >= 1}
    for k in sorted(G):
        q = _vivo(E, k)
        if not q or k == pid or q.get('lugar') not in L_ or estado.fora(E, k) or gente.opiniao(E, k, pid)[0] < 0 or (q.get('papel') == 'criança' and _anos(q) < X.CRIANCA_PEDE): continue
        ali = lambda a: G[a].get('lugar') == q['lugar'] and not estado.fora(E, a)
        ini = next(((m['de'], m['o_que']) for m in reversed(q.get('memoria') or []) if m.get('peso', 0) <= -3 and m.get('de') not in (k, pid) and _vivo(E, m.get('de')) and G[m['de']].get('papel') != 'criança'), None)
        if ini: out.append(('vinganca', k, dict(alvo=ini[0], fato=ini[1])))
        luto = next((a for a, l in sorted((q.get('lacos') or {}).items()) if l != 'inimigo' and (G.get(a) or {}).get('estado') == 'morto'), None)
        if luto: out.append(('luto', k, dict(alvo=luto)))
        if q.get('papel') == 'capitão' and q['lugar'] in fr: out.append(('guarda', k, dict(frente=fr[q['lugar']][0], alvo=None)))
        fam = [a for a, l in (q.get('lacos') or {}).items() if l in ('filho', 'aprendiz') and _vivo(E, a) and a != pid]
        jov = [a for a in fam if X.FILHO_ANOS[0] <= _anos(G[a]) <= X.FILHO_ANOS[1] and G[a].get('papel') != 'criança' and ali(a)]
        if jov: out.append(('filho', k, dict(alvo=sorted(jov)[0])))
        casa = [a for a in gente.parentes(E, k) + [a for a, l in (q.get('lacos') or {}).items() if l in ('aprendiz', 'mestre')] if _vivo(E, a) and a != pid and not G[a].get('jogador') and ali(a) and not __import__('batida').sarou(E, a)]      # a casa: o sangue, o casamento, o mestre e o aprendiz (o inimigo também é laço, e por ele ninguém pede remédio)
        if casa: out.append(('doente', k, dict(alvo=sorted(casa)[0])))
        if q.get('papel') == 'ladino': out.append(('gazua', k, dict(alvo=None)))
        if q.get('papel') == 'aventureiro' and ((p.get('fama') or 0) >= X.NOME_FAMA or _receita_falada(p)): out.append(('nome', k, dict(alvo=None)))
        if x := __import__('ramos_mundo').lado_de_quem_pede(E, q): out.append(('lado', k, dict(alvo=None, fato=x)))      # (variedade) quem tem lado pede do jeito dele
    return out


def _receita_falada(p):
    """(o nome, a receita) da receita própria que já corre o mundo, no ofício dele (bancada.receita_feita: a 5ª obra), ou None: é por ela que se pede a peça com o nome dele"""
    import bancada
    of = oficio_dele(p); correu = (p.get('marca') or {}).get('correu') or []; do = lambda r: 'alquimia' if r['tipo'] == 'leva' else 'encanto' if r['tipo'] in ('pedra', 'amuleto', 'foco') else __import__('oficio').oficio_de(dict(tipo=r['tipo'], material=r['q']))
    return next(((nm, r) for nm, r in reversed(list(bancada._receitas(p).items())) if do(r) == of and f"{r['tipo']}|{r['q'] or ''}" in correu and bancada._pedivel(r['tipo'], r['q'])), None)


def _peca_de(E, mod, of, de, cat, pid=None):
    """o que se pede, de verdade: {tipo..., cat} da peça (a arma, na família que a mão de quem pede já sabe) ou {bem, n}. Na história do nome, a receita dele que já corre o mundo vem primeiro"""
    q = X.PEDE[mod].get(of); r = _receita_falada(E['gente'][pid]) if mod == 'nome' and pid else None
    if not q: return None
    if r and r[1]['tipo'] in ('leva', 'pedra'): q = ('bem', r[1]['q'], 2) if of == 'alquimia' else ('pedra', (r[1]['q'],))
    elif r: return dict(tipo=r[1]['tipo'], cat=cat, **({'familia': r[1]['q']} if r[1]['tipo'] == 'arma' else dict(material=r[1]['q'], cobre=['tronco']) if r[1]['tipo'] == 'armadura' else {}))
    if q[0] == 'pedra':                                     # a pedra do feitiço que ele sabe e que mais serve à história; quem não sabe nenhum que caiba nela faz um amuleto
        import tabelas_bancada as B
        f = next((f for f in q[1] if f in ((E['gente'].get(pid) or {}).get('feiticos') or []) and B.PEDRA_DE[f] <= cat), None)
        return dict(bem=M.materia(f'pedra de {f}', cat), n=B.PEDRA_RENDE[max(1, T.FEITICOS[f]['grau'])]) if f else dict(tipo='amuleto', cat=cat)
    if q[0] == 'bem': return dict(bem=M.materia(q[1], cat), n=q[2])
    d = dict(q[1]); mm = E['gente'][de].get('maestria') or {}
    if d['tipo'] == 'arma': d['familia'] = max((f for f in T.FAMILIAS if f in mm and not T.FAMILIAS[f].get('natural')), key=lambda f: mm[f], default='espada')
    return dict(d, cat=cat)


def _da_receita(q, r):
    """o que se pede é mesmo a obra da receita falada? (quem grava o raio com a ajuda de outro não ouve o pedido da pedra: ouve o do amuleto, e a frase da receita cala)"""
    return M.le_materia(q['bem'])[0] in (r['q'], f"pedra de {r['q']}") if q.get('bem') else q['tipo'] == r['tipo'] and (q['tipo'] in ('escudo', 'amuleto') or r['q'] in (q.get('familia'), q.get('material')))


def _valor(q):
    import tabelas_mercado as C
    if q.get('bem'): return C.base(q['bem']) * q['n']
    return C.valor_peca(q['cat'], 1, 1, peso=M.peso_da_peca(q['tipo'], q.get('cobre'), q.get('familia')))


def _paga(q): return round(_valor(q) * (X.PAGA_BEM if q.get('bem') else X.PAGA))


def diz_peca(q):
    if q.get('bem'): import bancada; return f"{bancada.quantos(q['n'], q['bem'])}, ou melhor"
    from itens import FEM, FEMININAS
    fam = q.get('familia'); cobre = q.get('cobre') or []
    n = {'arma': f"{'uma' if fam in FEMININAS else 'um'} {fam}", 'escudo': 'um escudo', 'gazua': 'uma gazua', 'amuleto': 'um amuleto'}.get(q['tipo']) or (f"um elmo de {q.get('material')}" if cobre == ['cabeça'] else f"uma armadura de {q.get('material')} ({', '.join(cobre)})")
    return f"{n}, {(FEM if n.startswith('uma ') else T.CATS)[q['cat']]} ou melhor"


def como_faz(q):
    """a ordem que faz a obra pedida, como a mesa a escreve: quem aceitou não tem de adivinhar"""
    if q.get('bem'): import tabelas_bancada as B; n, c = M.le_materia(q['bem']); return f'encanto.py pedra {B.PEDRAS[n]} {T.CATS[c]}' if n in B.PEDRAS else f'alquimia.py fazer {n} {T.CATS[c]}'
    if q['tipo'] == 'amuleto': return f"encanto.py fazer amuleto {T.CATS[q['cat']]}"
    return 'oficio.py forjar ' + ' '.join(x for x in (q['tipo'], q.get('familia') or q.get('material'), T.CATS[q['cat']]) if x) + (f" cobre={','.join(q['cobre'])}" if q.get('cobre') else '')


def _obra(E, pid, q):
    """a obra que cumpre o pedido, hoje e aqui: (o ofício, a matéria de uma vez, quantas levas, a chance de sair na categoria pedida: a mesma que o `pede` mostra e que o dado usa)"""
    import bancada, oficio, alquimia, tabelas_bancada as B, tabelas_magia_mundo as W
    p = E['gente'][pid]; lid = p['lugar']
    if q.get('bem'):
        n, c = M.le_materia(q['bem']); of, tipo, f, mat = ('encanto', 'pedra', B.PEDRAS[n], {f'{k}:{c}': v for k, v in B.PEDRA_MATERIA.items()}) if n in B.PEDRAS else ('alquimia', 'leva', n, alquimia.materia_leva(n, c))
        return of, mat, 1 if tipo == 'pedra' else -(-q['n'] // W.DOSES), bancada.soma_receita(p, oficio.conta(E, pid, c, of, lid), tipo, f)['acerta']
    c = q['cat']; pc = oficio.molde(q['tipo'], c, familia=q.get('familia'), material=q.get('material'), cobre=q.get('cobre')); of = oficio.oficio_de(pc)
    return of, oficio.materia_da_obra(E, pid, pc), 1, bancada.soma_receita(p, oficio.conta(E, pid, c, of, lid), q['tipo'], q.get('forma'))['acerta'] if of == 'encanto' else sum(v for k, v in oficio.valor(E, pid, c, of, lid, peca=pc)['chances'].items() if k is not None and k >= c)


def _na_mao(E, pid, q):
    """a mão dele faz isto? pelo menos X.CHANCE das vezes, com o corpo descansado (quem pede olha a mão, não a fome de hoje): ninguém pede o que ela mais perde do que acerta"""
    p = E['gente'][pid]; return _obra(dict(E, gente={**E['gente'], pid: dict(p, corpo=dict(p['corpo'], fome=0, sono=0, cansaco=0))}), pid, q)[3] >= X.CHANCE


def como_vai(E, pid, q):
    """" (hoje, aqui: 44%; falta 1 de osso Incomum)": a chance e a matéria que falta, para quem decide se aceita e para quem vai abrir a obra"""
    import oficio
    of, mat, levas, ch = _obra(E, pid, q); ca = E['gente'][pid].get('carga') or {}; aqui = oficio.banca(E, E['gente'][pid]['lugar'], of) is not None and not estado.fora(E, pid); falta = {k: v * levas - ca.get(k, 0) for k, v in mat.items() if ca.get(k, 0) < v * levas}
    return ' (' + '; '.join([f'hoje, aqui: {ch:.0%}' if aqui else 'aqui não há bancada para a obra'] + ([f'são {levas} levas'] if levas > 1 else []) + ([oficio._falta(falta)] if falta else [])) + ')'


def pede(E, pid, escolha=None):
    """monta uma encomenda com história e a põe na caixa. Devolve o id do pedido, ou None (nenhum motivo no mundo de agora). `escolha`: (modelo, quem, mais), para a prova"""
    import caixa, frentes, tabelas_bancada as B
    p = E['gente'][pid]; of = oficio_dele(p); m = _m(E, pid); r = estado.sorte(E, f'encomenda|{pid}|{_dia(E)}')
    cs = [escolha] if escolha else next((y for y in ([c for c in _candidatos(E, pid, L_) if of in X.PEDE[c[0]] and c[1] not in (m.get('quem') or [])] for L_ in _aneis(E, pid)) if y), [])
    if not of or not cs: return None
    mods = sorted({c[0] for c in cs}); mod = r.choices(mods, [X.MODELOS[k]['peso'] for k in mods])[0]; _, de, mais = r.choice([c for c in cs if c[0] == mod]); q = E['gente'][de]; Y = X.MODELOS[mod]
    teto = min(2, max(0, (p['maestria'].get(of, 0)) // 2)); bolsa = int((q.get('moedas') or 0) * X.BOLSA); sp = None; paga = 0; falada = _receita_falada(p) if mod == 'nome' else None
    piso = B.PEDRA_DE.get(falada[1]['q'], 0) if falada and falada[1]['tipo'] == 'pedra' else 0      # (a receita de que se fala se pede mesmo se a mão erra muito: a pedra de raio só existe na Rara, e ele já fez cinco)
    for c in range(teto, -1, -1):                            # a melhor categoria que a mão dele faz e que a bolsa de quem pede paga
        s = _peca_de(E, mod, of, de, c, pid)
        if not s or (s.get('bem') and not estado.bem_conhecido(s['bem'])): continue
        if c > piso and not _na_mao(E, pid, s): continue
        v = _paga(s)
        if v <= bolsa or c == 0: sp = s; paga = min(v, bolsa) if bolsa >= v * X.PAGA_MIN else 0; break
    if not sp: return None
    fr = frentes.todas(E).get(mais.get('frente')); nomes = dict(de=q['nome'], alvo=_nome(E, mais.get('alvo')) if mais.get('alvo') else '', frente=fr['nome'] if fr else '', fato=mais.get('fato') or ''); falada = falada if falada and _da_receita(sp, falada[1]) else None
    hoje = _dia(E); reg = dict(id=f"h{hoje}", mod=mod, de=de, lugar=q['lugar'], pede=sp, prata=paga, ate=hoje + X.RESPOSTA + Y.get('prazo', X.PRAZO), fase='aberta', **{k: v for k, v in mais.items() if v and k != 'fato'})
    base = dict(m, quem=((m.get('quem') or []) + [de])[-12:]); olha = max((p['atributos'].get('Empatia') or 50), (p['atributos'].get('Percepção') or 50)) >= X.MARCA_OLHAR
    motivo = f"{Y['titulo']}. {_Mai(Y['conta'].format(**nomes))}" + ('; quem bate à porta é uma criança' if q.get('papel') == 'criança' else '') + ('; mas o olhar diz que a porta não é a dessa pessoa' if mod == 'gazua' and olha else '')
    com = dict(base, L=[reg]); fiado = dict(base, L=[dict(reg, prata=0, fiado=True)]); nao = dict(base, L=[dict(reg, fase='sem', depois=hoje + X.RESPOSTA + Y['dias'][0])])
    esc = ([(f"aceita, por {paga} de prata: entrega até o Dia {reg['ate']}", com)] if paga else []) + [('faz de graça, e a pessoa fica devendo a você' + ('' if paga else ' (prata ela não tem)') + f": entrega até o Dia {reg['ate']}", fiado), ('diz não', nao)]      # as letras vão sempre do a em diante: quem não pode pagar não oferece a paga
    recado = '' if q['lugar'] == p['lugar'] else f"; o recado veio de {E['lugares'][q['lugar']]['nome']}, e a entrega é lá"
    return caixa.nova(E, de, f"{diz_peca(sp)}: {Y['pede'].format(**nomes)}{f' (é a receita de que se fala: {falada[0]})' if falada else ''}{recado}", hoje + X.RESPOSTA, {'abc'[i]: t for i, (t, _) in enumerate(esc)}, {'abc'[i]: [_poe(pid, y)] for i, (_, y) in enumerate(esc)}, 'abc'[len(esc) - 1], motivo=motivo,
                      mais=[_poe(pid, dict(m, L=[dict(reg, fase='pedida', ate=hoje + X.RESPOSTA)], quem=base['quem']))])


# ---------- a entrega ----------
def aberta(E, pid): return next((x for x in _m(E, pid).get('L') or [] if x['fase'] == 'aberta'), None)


def acha(E, pid, x, alvo=None):
    """o que ele quis dizer: o id da peça, o bem ("cura:1"), o nome de um ou de outro ("poção de cura", "Dente do Brejo"), ou nada: o que ele tem e serve, do mais baixo para cima"""
    import bancada
    p = E['gente'][pid]; q = x['pede']; ca = p.get('carga') or {}
    if q.get('bem'):
        if alvo in ca: return alvo
        n0, c0 = M.le_materia(q['bem']); tem = sorted((M.le_materia(k)[1], k) for k, v in ca.items() if v > 0 and M.le_materia(k)[0] == n0)
        if alvo is None: return next((k for c, k in tem if c >= c0 and serve(E, pid, k) is None), next((k for c, k in reversed(tem)), q['bem']))
        return bancada.acha_bem([k for _, k in sorted(tem, key=lambda z: serve(E, pid, z[1]) is not None)], alvo) or alvo      # o nome sem a categoria: primeiro a que serve
    minhas = {i: it for i, it in E['itens']['itens'].items() if it.get('dono') == pid}
    if alvo in E['itens']['itens']: return alvo
    if alvo is None: return next((i for i, it in sorted(minhas.items(), key=lambda z: (z[1]['cat'], z[0])) if serve(E, pid, i) is None), None) or next((i for i, it in sorted(minhas.items(), key=lambda z: (z[1]['cat'], z[0])) if serve(E, pid, i, True) is None), None)      # (variedade) a que só a venda.recusa segura: o porquê chega a quem entrega
    sa = bancada.sem_acento; ord_ = sorted(minhas.items(), key=lambda z: (serve(E, pid, z[0]) is not None, z[1]['cat'], z[0])); w = {x for x in sa(alvo).split() if x not in ('o', 'a', 'um', 'uma', 'de', 'do', 'da')}
    return next((i for i, it in ord_ if sa(it['nome']) == sa(alvo)), None) or next((i for i, it in ord_ if w and w <= set(sa(it['nome']).split())), alvo)      # ("elmo", "o elmo de malha": o nome por um pedaço, e primeiro a que serve)


def serve(E, pid, alvo, so_pede=False):      # (variedade) so_pede: só o que a encomenda pede, sem perguntar a venda.recusa
    """a peça (ou o bem) serve à encomenda aberta? (None, ou o porquê que não)"""
    x = aberta(E, pid)
    if not x: return 'não há encomenda com história aberta'
    if isinstance(alvo, str) and ((E.get('mundo') or {}).get('oculto') or {}).get(f'peca/{alvo}', {}).get('com'): return 'essa peça está na mão de outro: busque-a antes'      # (variedade)
    q = x['pede']; p = E['gente'][pid]
    if alvo is None: return f"{p['nome']} não tem o que {_nome(E, x['de'])} pede: {diz_peca(q)}, obra da própria mão, guardada (o que está em uso guarda-se antes: `ato.py tirar ITEM`)"
    if q.get('bem'):
        import bancada
        n, c = M.le_materia(alvo); n0, c0 = M.le_materia(q['bem']); tem = (p.get('carga') or {}).get(alvo, 0)
        if n != n0 or c is None or c < c0: return f"{_nome(E, x['de'])} pede {diz_peca(q)}"
        if tem < q['n']: return f"{_nome(E, x['de'])} pede {diz_peca(q)}, e {p['nome']} leva {bancada.quantos(tem, alvo) if tem else 'nenhuma'}"
        if bancada.saiu(p, alvo) < q['n']: return f"{_nome(E, x['de'])} pede obra da mão de {p['nome']}, {bancada.quantos(q['n'], alvo)}, e " + (f"só {bancada.saiu(p, alvo)} do que leva saiu da própria bancada" if bancada.saiu(p, alvo) else 'o que leva não saiu da própria bancada')
        return None
    it = E['itens']['itens'].get(alvo)
    if not it or it.get('dono') != pid: return f'{p["nome"]} não tem a peça "{alvo}"'
    if it.get('uso'): return f"{it['nome']} está em uso: guarde-a antes"
    if it.get('feito_por') != pid: return f"a encomenda pede obra da mão de {p['nome']}"
    if __import__('unica_gente').ja_vendida(it): return 'a peça já passou por uma prateleira: a encomenda pede peça nova'
    if it.get('vale_peso'): return 'a peça voltou ao fogo e mudou de forma: a encomenda pede peça forjada assim desde o começo'      # (variedade) a volta ao fogo não vende tamanho
    if it['tipo'] != q['tipo'] or it['cat'] < q['cat'] or (q.get('familia') and it.get('familia') != q['familia']) or (q.get('material') and it.get('material') != q['material']) or (q.get('cobre') and not set(q['cobre']) <= set(it.get('cobre') or [])): return f"{_nome(E, x['de'])} pede {diz_peca(q)}"
    nao = None if so_pede else __import__('ganchos').primeiro('venda.recusa', E, pid, alvo, x['alvo'] if x['mod'] == 'filho' and _vivo(E, x.get('alvo')) else x['de'])      # (variedade)
    return nao.rstrip('.') if nao else None      # (variedade)


def entrega(E, pid, alvo=None):
    """a peça muda de mão, a prata também (da bolsa de quem pediu); o desfecho fica marcado para daqui a uns dias, com o dado do mundo"""
    import gente, bancada, ato
    ato._vivo(E, pid); x = aberta(E, pid) or sys.exit('não há encomenda com história aberta: o pedido chega na caixa (`caixa.py ver`) e só se entrega o que se aceitou. Nada mudou.')
    q = _vivo(E, x['de'])
    if not q: sys.exit(f"{_nome(E, x['de'])} não está mais entre os vivos: a encomenda acabou ali. Nada mudou.")
    alvo = acha(E, pid, x, alvo); por = serve(E, pid, alvo); p = E['gente'][pid]
    if por: sys.exit(f'{por}. Nada mudou.')
    if estado.onde(E, pid) != q['lugar']: sys.exit(f"a entrega é na mão de {q['nome']}, {estado.em(E, q['lugar'])}. Nada mudou.")
    v = min(x['prata'], int(q.get('moedas') or 0)); sp = x['pede']; ef = []; cat = M.le_materia(alvo)[1] if sp.get('bem') else E['itens']['itens'][alvo]['cat']; r = estado.sorte(E, f"entrega|{x['id']}")
    if sp.get('bem'): ef += [['pessoa', pid, 'carga.' + alvo, 'soma', -sp['n']], ['pessoa', x['de'], 'carga.' + alvo, 'soma', sp['n']]] + bancada.saiu_ef(E, pid, alvo, -sp['n']); o_que = bancada.quantos(sp['n'], alvo)
    else:
        it = E['itens']['itens'][alvo]; veste = x['alvo'] if x['mod'] == 'filho' and _vivo(E, x.get('alvo')) else x['de']; o_que = it['nome']
        ef += [['item', alvo, 'historia', 'junta', f"Dia {_dia(E)}: {p['nome']} entregou a encomenda {estado.em(E, q['lugar'])}: {X.MODELOS[x['mod']]['titulo'].lower()}"], ['item', alvo, 'dono', 'poe', veste]]
    if v: ef += [['pessoa', x['de'], 'moedas', 'soma', -v], ['pessoa', pid, 'moedas', 'soma', v]]
    dias = r.randint(*X.MODELOS[x['mod']]['dias']); novo = dict(x, fase='entregue', cat=cat, item=None if sp.get('bem') else alvo, bem=alvo if sp.get('bem') else None, depois=_dia(E) + dias)
    ef += [_poe(pid, dict(_m(E, pid), L=[novo])), ['pessoa', pid, 'fama', 'soma', X.FAMA['entrega']]] + gente.lembra(E, x['de'], pid, 'fez a peça de que eu precisava' + (', e não quis prata' if x.get('fiado') else ''), X.FIADO if x.get('fiado') else 1, ajudou=True)
    estado.aplica(E, 'venda', ef, onde=q['lugar'], quem=[pid, x['de']], texto=f"{p['nome']} entrega {o_que} a {q['nome']}: {X.MODELOS[x['mod']]['titulo']}")
    return f"Entregue: {o_que}, a {q['nome']}" + (f", por {v} de prata" + (f" (a bolsa só tinha isso: o trato era {x['prata']})" if v < x['prata'] else '') if x['prata'] else ', de graça: fica devendo a você') + '. O que essa obra vai fazer no mundo, os dias dizem.'


# ---------- o desfecho ----------
def _fecha(E, pid, x, txt, ef, onde, peso=2, boa=True, quem=(), anda=True):
    """a história acaba: o que houve (txt), a notícia que anda pelo mundo (anda), a fama, e o dia em que quem fez a obra fica sabendo (soube: uma estrada por dia, como a notícia)"""
    import noticias, regiao
    p = E['gente'][pid]; m = _m(E, pid); r = estado.sorte(E, f"prox|{x['id']}"); soube = _dia(E) + regiao.saltos(E, p['lugar'], so_abertas=False).get(onde, 0); fim = ((m.get('fim') or []) + [f"Dia {_dia(E)}: {X.MODELOS[x['mod']]['titulo']}. {_Mai(txt)}{' (você aceitou esta encomenda e não a entregou)' if x.get('falhou') else ''}"])[-5:]
    ef = list(ef) + (noticias.nova(E, onde, txt, peso, ('encomenda',), quem=pid) if anda else []) + [_poe(pid, dict(m, L=[], prox=_dia(E) + r.randint(*X.INTERVALO), fim=fim, soube=soube, ult=x['de'] if x['fase'] == 'entregue' else None))]
    if x['fase'] == 'entregue' and boa: ef.append(['pessoa', pid, 'fama', 'soma', X.FAMA['bom']])
    estado.aplica(E, 'noticia', ef, onde=onde, quem=[k for k in dict.fromkeys((pid,) + tuple(quem)) if _vivo(E, k) or k == pid], texto=txt)


def desfecho(E, pid, x):
    """o dado do mundo cai: o que a peça fez (ou o que aconteceu sem ela)"""
    import gente, conta, frentes
    G = E['gente']; Y = X.MODELOS[x['mod']]; r = estado.sorte(E, f"desfecho|{x['id']}|{x['de']}"); de = _vivo(E, x['de']); al = _vivo(E, x.get('alvo')); tem = x['fase'] == 'entregue'; eu = G[pid]['nome']
    lid = de['lugar'] if de else x['lugar']; mais = X.MELHOR * max(0, (x.get('cat') or 0) - ((x['pede'].get('cat') if not x['pede'].get('bem') else M.le_materia(x['pede']['bem'])[1]) or 0))
    ch = min(0.97, (Y.get('base', 0.5) + mais) if tem else Y.get('sem', 0.5)); it = E['itens']['itens'].get(x.get('item') or ''); peca = _um(it['nome'] if it else estado.nome_bem(x.get('bem') or x['pede'].get('bem') or '') if x['pede'].get('bem') else 'peça') if tem else 'nada na mão'
    if not de: return _fecha(E, pid, x, f"{_nome(E, x['de'])} morreu, e a história acabou ali" + ('' if tem else ' (ninguém espera mais a encomenda)'), [], lid, 1, boa=False, anda=False)
    if x['mod'] == 'vinganca':
        if not al: return _fecha(E, pid, x, f"{de['nome']} chegou tarde: {_nome(E, x['alvo'])} já não vive", [], lid, 1, boa=False)
        lid = al['lugar']                                   # a conta se acerta onde o outro mora
        if it and it.get('dono') == x['de'] and it['tipo'] == 'arma': estado.aplica(E, 'vestir', [['item', i, 'uso', 'poe', None] for i, y in E['itens']['itens'].items() if y.get('dono') == x['de'] and y.get('uso') == 'arma'] + [['item', it['id'], 'uso', 'poe', 'arma']], onde=lid, quem=[x['de']])
        try: c = conta.chance([estado.lutador(E, x['de'])], [estado.lutador(E, x['alvo'])])
        except (KeyError, ValueError, SystemExit): c = 0.5
        ganhou = r.random() < min(0.95, c + (0.10 if tem and not (it and it['tipo'] == 'arma') else 0)); v, m_ = (x['de'], x['alvo']) if ganhou else (x['alvo'], x['de'])
        ef = [['pessoa', m_, 'estado', 'poe', 'morto']]
        if tem and ganhou: ef += [y for k in gente.parentes(E, m_)[:3] if k not in (v, pid) for y in gente.lembra(E, k, pid, f"armou a mão que matou {G[m_]['nome']}", -3)]      # quem arma a mão carrega a culpa: a casa do morto sabe de quem é a obra
        if tem: ef += gente.lembra(E, v, pid, f"com a peça que me fez, matei {G[m_]['nome']}", 3) if ganhou else (([['item', it['id'], 'dono', 'poe', v], ['item', it['id'], 'historia', 'junta', f"Dia {_dia(E)}: {G[v]['nome']} a tomou do corpo de {G[m_]['nome']}"]] if it and it.get('dono') == m_ else []) + gente.lembra(E, v, pid, f"armou {G[m_]['nome']} contra mim", -3))
        return _fecha(E, pid, x, f"{G[v]['nome']} matou {G[m_]['nome']} {estado.em(E, lid)}" + ((f": levava {peca}, obra de {eu}" if ganhou else f"; {peca}, obra de {eu}, agora anda na mão de {G[v]['nome']}" if it else f"; levava {peca}, obra de {eu}, e não bastou") if tem else f" ({de['nome']} foi com o que tinha)"), ef, lid, 3, boa=ganhou, quem=(v,))
    if x['mod'] == 'guarda':
        fid = x.get('frente'); f = frentes.ativas(E).get(fid); bom = r.random() < ch
        if not f: return _fecha(E, pid, x, f"a patrulha de {de['nome']} achou a estrada já limpa", [], lid, 1)
        ef = gente.lembra(E, x['de'], pid, 'armou a patrulha', 2) if tem else gente.lembra(E, x['de'], pid, 'deixou a patrulha ir de mãos vazias', -1); nf = f['nome']
        _fecha(E, pid, x, f"a patrulha de {de['nome']} " + (f"fez {nf} recuar" if bom else f"voltou menor da saída contra {nf}") + (f": levava {peca}, obra de {eu}" if tem else ''), ef, lid, 2, boa=bom, quem=(x['de'],))
        if bom: frentes.recua(E, fid, 'a patrulha' + (f' armada por {eu}' if tem else ''))
        return
    if x['mod'] in ('filho', 'doente'):
        if not al: return _fecha(E, pid, x, f"{de['nome']} enterrou {_nome(E, x['alvo'])} antes da hora", [], lid, 1, boa=False)
        bom = r.random() < ch
        if x['mod'] == 'filho': txt = f"{al['nome']}, da casa de {de['nome']}, " + ("não voltou da estrada" if not bom else "voltou da estrada" + (f": quem levou o golpe foi a peça ({peca}, obra de {eu})" if tem and it else f": gastou {peca} no caminho, e foi o que valeu" if tem else " com vida"))
        else: txt = f"a febre largou {al['nome']}, da casa de {de['nome']}" + (f": foi o remédio de {eu}" if tem else ', sem remédio nenhum') if bom else f"{al['nome']}, da casa de {de['nome']}, morreu de febre" + ('' if tem else ' à espera de remédio')
        ef = [] if bom else [['pessoa', x['alvo'], 'estado', 'poe', 'morto']]
        ef += (gente.lembra(E, x['de'], pid, f"devo-lhe a vida de {al['nome']}", 4) + gente.lembra(E, x['alvo'], pid, 'devo-lhe a vida', 4)) if tem and bom else gente.lembra(E, x['de'], pid, f"esperei a obra para {al['nome']}, e não chegou" if x.get('falhou') else f"pedi por {al['nome']}, e a resposta foi não", -3) if not tem and not bom and _vivo(E, pid) else []
        return _fecha(E, pid, x, txt, ef, lid, 2, boa=bom, quem=(x['de'],))
    if x['mod'] == 'gazua':
        if not tem: return _fecha(E, pid, x, f"{de['nome']} foi pedir a chave a outra porta", [], lid, 1, boa=False)
        vs = sorted((k for k in G if _vivo(E, k) and k not in (pid, x['de']) and G[k]['lugar'] == lid and (G[k].get('moedas') or 0) >= 60), key=lambda k: -G[k]['moedas'])[:4]; bom = bool(vs) and r.random() < ch
        if not bom: return _fecha(E, pid, x, f"viram {de['nome']} de noite, mexendo na porta de outra casa", [], lid, 1, boa=False)
        v = r.choice(vs); q = min(int(G[v]['moedas'] * X.FURTO[0]), X.FURTO[1]); ef = [['pessoa', v, 'moedas', 'soma', -q], ['pessoa', x['de'], 'moedas', 'soma', q]] + gente.lembra(E, x['de'], pid, 'abriu uma porta para mim e não perguntou', 2)
        achou = r.random() < X.PRESO
        if achou: ef += ([['pessoa', pid, 'fama', 'soma', -min(X.FAMA['furto'], G[pid].get('fama', 0))]] if G[pid].get('fama') else []) + [y for k in G if _vivo(E, k) and G[k].get('papel') == 'capitão' and G[k]['lugar'] == lid for y in gente.lembra(E, k, pid, 'fez a gazua do furto', -3)] + gente.lembra(E, v, pid, 'fez a gazua que me abriu a casa', -4)
        else: _nota(E, f"a casa de {G[v]['nome']} foi aberta por {de['nome']} com a peça de {eu}; ninguém ligou uma coisa à outra")
        return _fecha(E, pid, x, f"abriram a casa de {G[v]['nome']} de noite sem quebrar a porta: levaram {q} de prata" + (f"; a guarda achou {'a gazua' if it else 'o frasco vazio'}, e conhece a mão de {eu}" if achou else ''), ef, lid, 2, boa=False)
    if x['mod'] == 'luto':
        bom = r.random() < ch
        if not tem: return _fecha(E, pid, x, f"{de['nome']} guardou o luto por {_nome(E, x['alvo'])} sem peça nenhuma", [], lid, 1, boa=False)
        ef = gente.lembra(E, x['de'], pid, f"deu nome de novo a {_nome(E, x['alvo'])}", 3) + ([['pessoa', pid, 'fama', 'soma', X.FAMA['luto']]] if bom else []) + ([['item', it['id'], 'dur', 'soma', -(it['dur'][0] // 2)]] if not bom and it and (it.get('dur') or [0])[0] > 1 else [])
        return _fecha(E, pid, x, f"{de['nome']} pôs {peca} à vista de quem entra, com o nome de {_nome(E, x['alvo'])}, e conta quem fez" if bom else f"{de['nome']} saiu atrás do que levou {_nome(E, x['alvo'])}, e voltou sem falar: {peca}, obra de {eu}, veio {dict(arma='com o gume comido até o meio', amuleto='com uma racha de lado a lado').get(it['tipo'], 'com um rasgo de cima a baixo') if it else 'em cacos'}", ef, lid, 2, boa=bom, quem=(x['de'],))
    # 'nome': a peça anda pelo mundo com o nome dele
    if not tem: return _fecha(E, pid, x, f"{de['nome']} comprou a peça de outra mão", [], lid, 1, boa=False)
    bom = r.random() < ch; ef = gente.lembra(E, x['de'], pid, 'a peça que me fez não me falhou', 2) if bom else []
    return _fecha(E, pid, x, f"{de['nome']} voltou de um covil, e conta em toda taverna quem fez o que levava: {peca}, obra de {eu}" if bom else f"{de['nome']} penhorou numa mesa de dados o que levou daqui: {peca}, obra de {eu}", ef + ([['pessoa', pid, 'fama', 'soma', X.FAMA['nome']]] if bom else []), lid, 2, boa=bom, quem=(x['de'],))


def _tira_da_caixa(E, x):
    """o pedido que ninguém mais espera sai da caixa (morreu quem pediu, ou quem ia fazer)"""
    import caixa
    for k, y in caixa.abertos(E):
        if y['de'] == x['de'] and str(y.get('motivo')).startswith(X.MODELOS[x['mod']]['titulo']): estado.aplica(E, 'caixa', [['mundo', 'caixa', k, 'fim', 'poe', y['padrao']]], texto=f"o pedido {k} acaba com a morte no meio")


def _espera(E, x):
    """quem pediu, ou aquele por quem se pediu, está fora de casa (na estrada, na descida, no ermo com o personagem)? A história espera a volta: ninguém morre em casa estando ao lado dele"""
    return any(_vivo(E, k) and estado.fora(E, k) for k in (x['de'], x.get('alvo')))


def orfas(E):
    """a encomenda de quem já não joga (o personagem que morreu, ou que deixou a cadeira): o pedido sai da caixa, o que se aceitou e não se entregou não chega, e a obra entregue segue o caminho dela: o mundo
    conta o desfecho sem ele. Corre quando a cadeira muda de dono (cria.py) e a cada dia"""
    eu = estado.eu(E) if _vivo(E, estado.eu(E)) else None; hoje = _dia(E)      # (o morto ainda está na cadeira até a herança ou a criação)
    for k in sorted(k for k, p in E['gente'].items() if k != eu and isinstance(p, dict)):
        for x in list(_m(E, k).get('L') or []):
            if x['fase'] == 'pedida': _tira_da_caixa(E, x)
            if x['fase'] in ('pedida', 'aberta'): estado.aplica(E, 'mestre', [_poe(k, dict(_m(E, k), L=[dict(x, fase='sem', depois=hoje + X.MODELOS[x['mod']]['dias'][0])]))], texto=f"a obra que {_nome(E, x['de'])} pediu a {_nome(E, k)} não vem mais")
            elif hoje >= x['depois'] and not _espera(E, x): desfecho(E, k, x)


def virada(E):
    """o dia virou: o prazo que passou, o desfecho que chegou, o pedido novo"""
    pid = estado.eu(E); import bancada
    if not (E.get('mundo') or {}).get('meta') or not bancada.vale(E): return
    orfas(E)
    if not pid or not _vivo(E, pid): return
    m = _m(E, pid); hoje = _dia(E)
    if not m: estado.aplica(E, 'mestre', [_poe(pid, dict(L=[], prox=hoje + estado.sorte(E, 'encomenda|1').randint(*X.PRIMEIRA)))], texto='a primeira encomenda com história já anda na estrada (segredo do Mestre)'); return
    for x in list(m.get('L') or []):
        if x['fase'] in ('pedida', 'aberta') and not _vivo(E, x['de']):      # quem pediu morreu: o pedido sai da caixa, a encomenda fecha, e o que ele já fez fica com ele
            if x['fase'] == 'pedida': _tira_da_caixa(E, x)
            desfecho(E, pid, x)
        elif x['fase'] == 'aberta' and hoje > x['ate']:
            import gente
            estado.aplica(E, 'mestre', gente.lembra(E, x['de'], pid, 'aceitou a encomenda e não entregou', X.FALHA) + [_poe(pid, dict(m, L=[dict(x, fase='sem', falhou=True, depois=hoje + 1)]))], texto=f"o prazo da encomenda de {_nome(E, x['de'])} passou")
        elif x['fase'] == 'pedida' and hoje > x['ate'] + 1: estado.aplica(E, 'mestre', [_poe(pid, dict(m, L=[], prox=hoje + X.INTERVALO[0]))], texto='o pedido se perdeu')
        elif x['fase'] in ('entregue', 'sem') and hoje >= x['depois'] and not _espera(E, x): desfecho(E, pid, x)
    m = _m(E, pid)
    if not m.get('L') and hoje >= m.get('prox', 0) and not estado.fora(E, pid) and not __import__('batida').ocupada(E, pid) and not (E['mundo'].get('oculto', {}).get('oficina/dilema') or {}).get('aberto') and pede(E, pid): __import__('batida').passa_a_vez(E, pid)      # (na estrada, no ermo ou na descida ninguém bate à porta: o pedido espera a volta) (a equipe, porta) nunca dois pedidos abertos, nem um colado no outro · (variedade) nem com a encomenda de dilema da oficina aberta


def mesa(E):
    pid = estado.eu(E)
    if not pid or not _vivo(E, pid): return []
    m = _m(E, pid); L = []; x = aberta(E, pid); hoje = _dia(E); mora = lambda x: estado.em(E, E['gente'][x['de']]['lugar']) if _vivo(E, x['de']) else None
    if x and mora(x):
        i = acha(E, pid, x); pronta = serve(E, pid, i) is None; falta = x['ate'] - hoje
        L.append(f"**A encomenda de {_nome(E, x['de'])}** ({X.MODELOS[x['mod']]['titulo']}): {diz_peca(x['pede'])}, " + (f"por {x['prata']} de prata" if x['prata'] else 'de graça') + f"; a entrega é {mora(x)}, até o Dia {x['ate']} (" + ('é HOJE' if falta <= 0 else f"falta{'m' if falta > 1 else ''} {estado.tantos(falta, 'dia')}") + ')'
                 + (f": a obra já está com você, `oficio.py entrega {i}`" if pronta and ' ' not in str(i) else ": a obra já está com você, `oficio.py entrega`" if pronta else f"; faz-se com `{como_faz(x['pede'])}`{como_vai(E, pid, x['pede'])}, e entrega-se com `oficio.py entrega`"))
    elif x: L.append(f"{_nome(E, x['de'])} morreu: a encomenda acaba ali, e a obra fica com você.")
    z = next((z for z in m.get('L') or [] if z['fase'] == 'pedida'), None)
    if z and mora(z): L.append(f"**O pedido de {_nome(E, z['de'])}** está na caixa, à espera da resposta: a obra faz-se com `{como_faz(z['pede'])}`{como_vai(E, pid, z['pede'])}")
    f = next((x for x in m.get('L') or [] if x['fase'] == 'sem' and x.get('falhou')), None)      # (a equipe, o jogador de ofício) o prazo passava calado: a mesa dizia só que não havia encomenda
    if f and mora(f): L.append(f"O prazo da encomenda de {_nome(E, f['de'])} passou, e a obra não chegou: {_nome(E, f['de'])} guarda isso de você.")
    y = next((x['de'] for x in m.get('L') or [] if x['fase'] == 'entregue'), None) or (m.get('ult') if hoje < m.get('soube', 0) else None)
    if y: L.append(f"Você entregou a encomenda de {_nome(E, y)}. O que saiu dela ainda não se sabe.")
    if m.get('fim') and 0 <= hoje - m.get('soube', 0) <= X.FIM_NA_MESA: L.append('O que a sua obra fez, ou o que se deu sem ela: ' + m['fim'][-1])
    obras = [(it, E['gente'][it['dono']]) for it in E['itens']['itens'].values() if it.get('feito_por') == pid and it.get('dono') not in (None, pid) and _vivo(E, it.get('dono')) and it.get('tipo') in ('arma', 'armadura', 'escudo', 'foco', 'amuleto')]
    if __import__('nome_lamina').vale(E): obras = []         # (a equipe, nome) a linha das peças em mão alheia é uma só, no bloco SUAS PEÇAS NO MUNDO (nome_lamina.mesa)
    if obras: L.append(f"Obra sua em mão alheia ({len(obras)}): " + ', '.join(f"{it['nome']} com {q['nome']}" for it, q in sorted(obras, key=lambda z: (-z[0]['cat'], z[0]['nome']))[:4]))
    return ['## Encomendas'] + L if L else []


def so_mestre(E):
    """em que pé está a encomenda, quando o desfecho cai, e o que quem pede esconde (a gazua é para a casa dos outros: quem não leu o rosto só o sabe pela cena)"""
    pid = estado.eu(E)
    if not pid: return []
    return [f"encomenda com história{'' if k == pid else f' que ficou de {_nome(E, k)}'}: {X.MODELOS[x['mod']]['titulo']} ({x['mod']}), de {_nome(E, x['de'])}, fase {x['fase']}" + (f", o desfecho cai no Dia {x['depois']}" if x.get('depois') else '') + ('; MENTE: a porta que quer abrir é a de outra casa' if x['mod'] == 'gazua' and x['fase'] in ('pedida', 'aberta') else '') for k in sorted(E['gente'], key=lambda k: k != pid) for x in _m(E, k).get('L') or []]


def comando(a=None):
    """`oficio.py entrega [ITEM]` na linha de comando. A palavra `entrega` é também da encomenda das únicas (unica_gente.COMANDOS), que responde antes do main do oficio.py e não conhece esta: o __main__ de lá
    chama isto primeiro. Com uma encomenda com história aceita (e nenhuma das únicas à espera desta mesma peça), a ordem é daqui: faz, grava, diz e devolve True"""
    a = sys.argv[1:] if a is None else list(a)
    if a[:1] != ['entrega']: return False
    import ato
    E = estado.carrega(); pid = next((y.split('=', 1)[1] for y in a if y.startswith('quem=')), None) or estado.eu(E); alvo = ' '.join(y for y in a[1:] if '=' not in y) or None
    if pid not in E['gente'] or not aberta(E, pid): return False
    outra = ((E['gente'][pid].get('marca') or {}).get('u_obra') or {}).get('L')
    if outra and serve(E, pid, acha(E, pid, aberta(E, pid), alvo)): return False
    t = entrega(E, pid, alvo); estado.grava(E); print(t); print(ato.ultima_linha(E, pid)); return True


if __name__ == '__main__':
    E_ = estado.carrega(); print('\n'.join(mesa(E_)) or 'nenhuma encomenda com história agora.')
