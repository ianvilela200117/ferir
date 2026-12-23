#!/usr/bin/env python3
"""encomendas.py — MOTOR 10, A ENCOMENDA COM HISTÓRIA. Alguém com nome pede a mão do personagem por um motivo que o mundo já guarda; aceitar, dar de graça ou recusar muda o que acontece depois.

  O PEDIDO chega na caixa (uma aberta por vez; a cada 9 a 18 dias; `virada`): a) aceita pela prata · b) faz de graça (a pessoa fica devendo) · c) diz não
  A ENTREGA: python3 oficio.py entrega ITEM (ou o bem: `entrega cura:0`): a peça NOVA, feita por ele, da categoria pedida ou melhor, a quem pediu, no lugar dela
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


def oficio_dele(p):
    """o ofício de quem faz: o de maior maestria entre os quatro, ou None (sem mão de Iniciante, ninguém encomenda)"""
    mm = p.get('maestria') or {}; of = max(X.OFICIOS, key=lambda k: mm.get(k, 0)); return of if mm.get(of, 0) >= X.MAO else None


# ---------- os motivos que o estado já guarda ----------
def _candidatos(E, pid):
    """[(modelo, quem pede, {alvo, frente...})] de toda história que o mundo de agora deixa contar, num lugar de povo a até um passo do dele"""
    import frentes
    p = E['gente'][pid]; G = E['gente']; out = []; perto = {p['lugar']} | set((E['lugares'].get(p['lugar']) or {}).get('vizinhos') or []); L_ = [k for k in perto if (E['lugares'].get(k) or {}).get('pop')]
    fr = {f['onde']: (k, f) for k, f in frentes.ativas(E).items() if f.get('tipo') == 'ameaça' and f.get('molde') != 'guerra' and f.get('passo', 0) >= 1}
    for k in sorted(G):
        q = _vivo(E, k)
        if not q or k == pid or q.get('lugar') not in L_ or estado.fora(E, k): continue
        ini = next(((m['de'], m['o_que']) for m in reversed(q.get('memoria') or []) if m.get('peso', 0) <= -3 and m.get('de') not in (k, pid) and _vivo(E, m.get('de')) and G[m['de']].get('papel') != 'criança'), None)
        if ini: out.append(('vinganca', k, dict(alvo=ini[0], fato=ini[1])))
        luto = next((a for a in sorted(q.get('lacos') or {}) if (G.get(a) or {}).get('estado') == 'morto'), None)
        if luto: out.append(('luto', k, dict(alvo=luto)))
        if q.get('papel') == 'capitão' and q['lugar'] in fr: out.append(('guarda', k, dict(frente=fr[q['lugar']][0], alvo=None)))
        fam = [a for a, l in (q.get('lacos') or {}).items() if l in ('filho', 'aprendiz') and _vivo(E, a) and a != pid]
        jov = [a for a in fam if 14 <= (G[a].get('idade') or 20) <= 30 and G[a].get('papel') != 'criança']
        if jov: out.append(('filho', k, dict(alvo=sorted(jov)[0])))
        casa = [a for a in (q.get('lacos') or {}) if _vivo(E, a) and a != pid and not G[a].get('jogador')]
        if casa: out.append(('doente', k, dict(alvo=sorted(casa)[0])))
        if q.get('papel') == 'ladino': out.append(('gazua', k, dict(alvo=None)))
        if q.get('papel') == 'aventureiro' and (p.get('fama') or 0) >= 10: out.append(('nome', k, dict(alvo=None)))
    return out


def _peca_de(E, mod, of, de, cat):
    """o que se pede, de verdade: {tipo..., cat} da peça (a arma, na família que a mão de quem pede já sabe) ou {bem, n}"""
    q = X.PEDE[mod].get(of)
    if not q: return None
    if q[0] == 'bem': return dict(bem=M.materia(q[1], cat), n=q[2])
    d = dict(q[1]); mm = E['gente'][de].get('maestria') or {}
    if d['tipo'] == 'arma': d['familia'] = max((f for f in T.FAMILIAS if f in mm and not T.FAMILIAS[f].get('natural')), key=lambda f: mm[f], default='espada')
    return dict(d, cat=cat)


def _valor(q):
    import tabelas_mercado as C
    if q.get('bem'): return C.base(q['bem']) * q['n']
    return C.valor_peca(q['cat'], 1, 1, peso=M.peso_da_peca(q['tipo'], q.get('cobre'), q.get('familia')))


def _paga(q): return round(_valor(q) * (X.PAGA_BEM if q.get('bem') else X.PAGA))


def diz_peca(q):
    if q.get('bem'): return f"{q['n']} de {estado.nome_bem(q['bem'])}"
    fam = q.get('familia'); cobre = q.get('cobre') or []
    n = {'arma': f"{'uma' if fam in ('adaga', 'espada', 'maça', 'lança', 'alabarda', 'besta') else 'um'} {fam}", 'escudo': 'um escudo', 'gazua': 'uma gazua'}.get(q['tipo']) or (f"um elmo de {q.get('material')}" if cobre == ['cabeça'] else f"uma armadura de {q.get('material')} ({', '.join(cobre)})")
    return f"{n}, {T.CATS[q['cat']]} ou melhor"


def pede(E, pid, escolha=None):
    """monta uma encomenda com história e a põe na caixa. Devolve o id do pedido, ou None (nenhum motivo no mundo de agora). `escolha`: (modelo, quem, mais), para a prova"""
    import caixa, frentes
    p = E['gente'][pid]; of = oficio_dele(p); m = _m(E, pid); r = estado.sorte(E, f'encomenda|{pid}|{_dia(E)}')
    cs = [escolha] if escolha else [c for c in _candidatos(E, pid) if of in X.PEDE[c[0]] and c[1] not in (m.get('quem') or [])]
    if not of or not cs: return None
    mods = sorted({c[0] for c in cs}); mod = r.choices(mods, [X.MODELOS[k]['peso'] for k in mods])[0]; _, de, mais = r.choice([c for c in cs if c[0] == mod]); q = E['gente'][de]; Y = X.MODELOS[mod]
    teto = min(2, max(0, (p['maestria'].get(of, 0)) // 2)); bolsa = int((q.get('moedas') or 0) * X.BOLSA); sp = None; paga = 0
    for c in range(teto, -1, -1):                            # a melhor categoria que a mão dele alcança e que a bolsa de quem pede paga
        s = _peca_de(E, mod, of, de, c)
        if s and s.get('bem') and not estado.bem_conhecido(s['bem']): continue
        v = _paga(s)
        if v <= bolsa or c == 0: sp = s; paga = min(v, bolsa) if bolsa >= v * X.PAGA_MIN else 0; break
    if not sp: return None
    fr = frentes.todas(E).get(mais.get('frente')); nomes = dict(de=q['nome'], alvo=_nome(E, mais.get('alvo')) if mais.get('alvo') else '', frente=fr['nome'] if fr else '', fato=mais.get('fato') or '')
    hoje = _dia(E); reg = dict(id=f"h{hoje}", mod=mod, de=de, lugar=q['lugar'], pede=sp, prata=paga, ate=hoje + X.RESPOSTA + X.PRAZO, fase='aberta', **{k: v for k, v in mais.items() if v and k != 'fato'})
    base = dict(m, quem=((m.get('quem') or []) + [de])[-12:]); olha = max((p['atributos'].get('Empatia') or 50), (p['atributos'].get('Percepção') or 50)) >= X.MARCA_OLHAR
    motivo = f"{Y['titulo']}. {Y['conta'].format(**nomes)}" + (' (os olhos dele dizem que a porta não é a dele)' if mod == 'gazua' and olha else '')
    com = dict(base, L=[reg]); fiado = dict(base, L=[dict(reg, prata=0, fiado=True)]); nao = dict(base, L=[dict(reg, fase='sem', depois=hoje + X.RESPOSTA + Y['dias'][0])])
    op = ({'a': f'aceita, por {paga} de prata'} if paga else {}) | {'b': 'faz de graça: fica devendo a você', 'c': 'diz não'}
    ef = ({'a': [_poe(pid, com)]} if paga else {}) | {'b': [_poe(pid, fiado)], 'c': [_poe(pid, nao)]}
    return caixa.nova(E, de, f"{diz_peca(sp)}: {Y['pede'].format(**nomes)}", hoje + X.RESPOSTA, op, ef, 'c', motivo=motivo, mais=[_poe(pid, dict(m, L=[dict(reg, fase='pedida', ate=hoje + X.RESPOSTA)], quem=base['quem']))])


# ---------- a entrega ----------
def aberta(E, pid): return next((x for x in _m(E, pid).get('L') or [] if x['fase'] == 'aberta'), None)


def serve(E, pid, alvo):
    """a peça (ou o bem) serve à encomenda aberta? (None, ou o porquê que não)"""
    x = aberta(E, pid)
    if not x: return 'não há encomenda com história aberta'
    q = x['pede']; p = E['gente'][pid]
    if q.get('bem'):
        n, c = M.le_materia(alvo); n0, c0 = M.le_materia(q['bem'])
        return None if n == n0 and c is not None and c >= c0 and (p.get('carga') or {}).get(alvo, 0) >= q['n'] else f"ela pede {diz_peca(q)}"
    it = E['itens']['itens'].get(alvo)
    if not it or it.get('dono') != pid: return f'não há a peça "{alvo}" com ele'
    if it.get('uso'): return f"{it['nome']} está em uso: guarde-a antes"
    if it.get('feito_por') != pid: return 'a encomenda pede obra da mão dele'
    if __import__('unica_gente').ja_vendida(it): return 'a peça já passou por uma prateleira: a encomenda pede peça nova'
    if it['tipo'] != q['tipo'] or it['cat'] < q['cat'] or (q.get('familia') and it.get('familia') != q['familia']) or (q.get('material') and it.get('material') != q['material']) or (q.get('cobre') and not set(q['cobre']) <= set(it.get('cobre') or [])): return f"ela pede {diz_peca(q)}"
    return None


def entrega(E, pid, alvo):
    """a peça muda de mão, a prata também (da bolsa de quem pediu); o desfecho fica marcado para daqui a uns dias, com o dado do mundo"""
    import gente
    x = aberta(E, pid); por = serve(E, pid, alvo); p = E['gente'][pid]
    if por: sys.exit(f'{por}. Nada mudou.')
    q = _vivo(E, x['de'])
    if not q: sys.exit(f"{_nome(E, x['de'])} não está mais entre os vivos: a encomenda acabou com ele")
    if estado.onde(E, pid) != q['lugar']: sys.exit(f"a entrega é na mão de {q['nome']}, {estado.em(E, q['lugar'])}. Nada mudou.")
    v = min(x['prata'], int(q.get('moedas') or 0)); sp = x['pede']; ef = []; cat = M.le_materia(alvo)[1] if sp.get('bem') else E['itens']['itens'][alvo]['cat']; r = estado.sorte(E, f"entrega|{x['id']}")
    if sp.get('bem'): ef += [['pessoa', pid, 'carga.' + alvo, 'soma', -sp['n']], ['pessoa', x['de'], 'carga.' + alvo, 'soma', sp['n']]]; o_que = f"{sp['n']} de {estado.nome_bem(alvo)}"
    else:
        it = E['itens']['itens'][alvo]; veste = x.get('alvo') if x['mod'] == 'filho' else x['de']; o_que = it['nome']
        ef += [['item', alvo, 'historia', 'junta', f"Dia {_dia(E)}: {p['nome']} entregou a encomenda {estado.em(E, q['lugar'])}: {X.MODELOS[x['mod']]['titulo'].lower()}"], ['item', alvo, 'dono', 'poe', veste]]
    if v: ef += [['pessoa', x['de'], 'moedas', 'soma', -v], ['pessoa', pid, 'moedas', 'soma', v]]
    dias = r.randint(*X.MODELOS[x['mod']]['dias']); novo = dict(x, fase='entregue', cat=cat, item=None if sp.get('bem') else alvo, bem=alvo if sp.get('bem') else None, depois=_dia(E) + dias)
    ef += [_poe(pid, dict(_m(E, pid), L=[novo])), ['pessoa', pid, 'fama', 'soma', 1]] + gente.lembra(E, x['de'], pid, 'fez a peça de que eu precisava' + (', e não quis prata' if x.get('fiado') else ''), X.FIADO if x.get('fiado') else 1, ajudou=True)
    estado.aplica(E, 'venda', ef, onde=q['lugar'], quem=[pid, x['de']], texto=f"{p['nome']} entrega {o_que} a {q['nome']}: {X.MODELOS[x['mod']]['titulo']}")
    return f"Entregue: {o_que}, a {q['nome']}" + (f", por {v} de prata" if v else ', de graça: fica devendo a você') + '. O que essa obra vai fazer no mundo, os dias dizem.'


# ---------- o desfecho ----------
def _fecha(E, pid, x, txt, ef, onde, peso=2, boa=True, quem=()):
    import noticias
    p = E['gente'][pid]; m = _m(E, pid); r = estado.sorte(E, f"prox|{x['id']}"); fim = ((m.get('fim') or []) + [f"Dia {_dia(E)}: {X.MODELOS[x['mod']]['titulo']}. {txt}"])[-5:]
    ef = list(ef) + noticias.nova(E, onde, txt, peso, ('encomenda',), quem=pid) + [_poe(pid, dict(m, L=[], prox=_dia(E) + r.randint(*X.INTERVALO), fim=fim))]
    if x['fase'] == 'entregue' and boa: ef.append(['pessoa', pid, 'fama', 'soma', 1])
    estado.aplica(E, 'noticia', ef, onde=onde, quem=[k for k in dict.fromkeys((pid,) + tuple(quem)) if _vivo(E, k) or k == pid], texto=txt)


def desfecho(E, pid, x):
    """o dado do mundo cai: o que a peça fez (ou o que aconteceu sem ela)"""
    import gente, conta, frentes
    G = E['gente']; Y = X.MODELOS[x['mod']]; r = estado.sorte(E, f"desfecho|{x['id']}|{x['de']}"); de = _vivo(E, x['de']); al = _vivo(E, x.get('alvo')); tem = x['fase'] == 'entregue'; eu = G[pid]['nome']
    lid = de['lugar'] if de else x['lugar']; mais = X.MELHOR * max(0, (x.get('cat') or 0) - ((x['pede'].get('cat') if not x['pede'].get('bem') else M.le_materia(x['pede']['bem'])[1]) or 0))
    ch = min(0.97, (Y.get('base', 0.5) + mais) if tem else Y.get('sem', 0.5)); it = E['itens']['itens'].get(x.get('item') or ''); peca = it['nome'] if it else (estado.nome_bem(x.get('bem') or x['pede'].get('bem') or '') if tem and x['pede'].get('bem') else 'a peça' if tem else 'nada na mão')
    if not de: return _fecha(E, pid, x, f"{_nome(E, x['de'])} morreu antes de a história dele acabar", [], lid, 1, boa=False)
    if x['mod'] == 'vinganca':
        if not al: return _fecha(E, pid, x, f"{de['nome']} chegou tarde: {_nome(E, x['alvo'])} já não vive", [], lid, 1)
        if it and it.get('dono') == x['de'] and it['tipo'] == 'arma': estado.aplica(E, 'vestir', [['item', i, 'uso', 'poe', None] for i, y in E['itens']['itens'].items() if y.get('dono') == x['de'] and y.get('uso') == 'arma'] + [['item', it['id'], 'uso', 'poe', 'arma']], onde=lid, quem=[x['de']])
        try: c = conta.chance([estado.lutador(E, x['de'])], [estado.lutador(E, x['alvo'])])
        except (KeyError, ValueError, SystemExit): c = 0.5
        ganhou = r.random() < min(0.95, c + (0.10 if tem and not (it and it['tipo'] == 'arma') else 0)); v, m_ = (x['de'], x['alvo']) if ganhou else (x['alvo'], x['de'])
        ef = [['pessoa', m_, 'estado', 'poe', 'morto']]
        if tem: ef += gente.lembra(E, v, pid, f"com a peça dele matei {G[m_]['nome']}", 3) if ganhou else (([['item', it['id'], 'dono', 'poe', v], ['item', it['id'], 'historia', 'junta', f"Dia {_dia(E)}: {G[v]['nome']} a tomou do corpo de {G[m_]['nome']}"]] if it and it.get('dono') == m_ else []) + gente.lembra(E, v, pid, f"armou {G[m_]['nome']} contra mim", -3))
        return _fecha(E, pid, x, f"{G[v]['nome']} matou {G[m_]['nome']} {estado.em(E, lid)}" + ((f": levava {peca}, obra de {eu}" if ganhou else f"; {peca}, obra de {eu}, agora anda na mão de {G[v]['nome']}" if it else f"; levava {peca}, obra de {eu}, e não bastou") if tem else ': foi à conta com o que tinha'), ef, lid, 3, boa=ganhou, quem=(v,))
    if x['mod'] == 'guarda':
        fid = x.get('frente'); f = frentes.ativas(E).get(fid); bom = r.random() < ch
        if not f: return _fecha(E, pid, x, f"a patrulha de {de['nome']} achou a estrada já limpa", [], lid, 1)
        ef = gente.lembra(E, x['de'], pid, 'armou a patrulha', 2) if tem else gente.lembra(E, x['de'], pid, 'deixou a patrulha ir de mãos vazias', -1); nf = f['nome']
        _fecha(E, pid, x, f"a patrulha de {de['nome']} " + (f"fez {nf} recuar" if bom else f"voltou menor da saída contra {nf}") + (f": levava {peca}, de {eu}" if tem else ''), ef, lid, 2, boa=bom, quem=(x['de'],))
        if bom: frentes.recua(E, fid, 'a patrulha' + (f' armada por {eu}' if tem else ''))
        return
    if x['mod'] in ('filho', 'doente'):
        if not al: return _fecha(E, pid, x, f"{de['nome']} enterrou {_nome(E, x['alvo'])} antes da hora", [], lid, 1, boa=False)
        bom = r.random() < ch
        if x['mod'] == 'filho': txt = f"{al['nome']}, da casa de {de['nome']}, " + ("não voltou da estrada" if not bom else "voltou da estrada" + (f": o golpe ficou em {peca}, obra de {eu}" if tem and it else f": gastou {peca} no caminho, e foi o que valeu" if tem else " com vida"))
        else: txt = f"a febre largou {al['nome']}, da casa de {de['nome']}" + (f": foi o remédio de {eu}" if tem else ' sem remédio nenhum') if bom else f"{al['nome']}, da casa de {de['nome']}, morreu de febre" + ('' if tem else ' à espera de remédio')
        ef = [] if bom else [['pessoa', x['alvo'], 'estado', 'poe', 'morto']]
        ef += (gente.lembra(E, x['de'], pid, f"devo a ele a vida de {al['nome']}", 4) + gente.lembra(E, x['alvo'], pid, 'estou vivo pela mão dele', 4)) if tem and bom else gente.lembra(E, x['de'], pid, f"pedi por {al['nome']}, e ele disse não", -3) if not tem and not bom else []
        return _fecha(E, pid, x, txt, ef, lid, 2, boa=bom, quem=(x['de'],))
    if x['mod'] == 'gazua':
        if not tem: return _fecha(E, pid, x, f"{de['nome']} foi pedir a chave a outra porta", [], lid, 1, boa=False)
        vs = sorted((k for k in G if _vivo(E, k) and k not in (pid, x['de']) and G[k]['lugar'] == lid and (G[k].get('moedas') or 0) >= 60), key=lambda k: -G[k]['moedas'])[:4]; bom = bool(vs) and r.random() < ch
        if not bom: return _fecha(E, pid, x, f"{de['nome']} foi visto de noite mexendo numa porta que não era a dele", [], lid, 1, boa=False)
        v = r.choice(vs); q = min(int(G[v]['moedas'] * X.FURTO[0]), X.FURTO[1]); ef = [['pessoa', v, 'moedas', 'soma', -q], ['pessoa', x['de'], 'moedas', 'soma', q]] + gente.lembra(E, x['de'], pid, 'abriu uma porta para mim e não perguntou', 2)
        achou = r.random() < X.PRESO
        if achou: ef += ([['pessoa', pid, 'fama', 'soma', -min(2, G[pid].get('fama', 0))]] if G[pid].get('fama') else []) + [y for k in G if _vivo(E, k) and G[k].get('papel') == 'capitão' and G[k]['lugar'] == lid for y in gente.lembra(E, k, pid, 'fez a gazua do furto', -3)] + gente.lembra(E, v, pid, 'fez a gazua que me abriu a casa', -4)
        else: _nota(E, f"a casa de {G[v]['nome']} foi aberta por {de['nome']} com a peça de {eu}; ninguém ligou uma coisa à outra")
        return _fecha(E, pid, x, f"abriram a casa de {G[v]['nome']} de noite sem quebrar a porta: levaram {q} de prata" + (f"; a guarda achou a ferramenta, e conhece a mão de {eu}" if achou else ''), ef, lid, 2, boa=False)
    if x['mod'] == 'luto':
        bom = r.random() < ch
        if not tem: return _fecha(E, pid, x, f"{de['nome']} guardou o luto por {_nome(E, x['alvo'])} sem peça nenhuma", [], lid, 1, boa=False)
        ef = gente.lembra(E, x['de'], pid, f"deu nome de novo a {_nome(E, x['alvo'])}", 3) + ([['pessoa', pid, 'fama', 'soma', 1]] if bom else []) + ([['item', it['id'], 'dur', 'soma', -(it['dur'][0] // 2)]] if not bom and it and (it.get('dur') or [0])[0] > 1 else [])
        return _fecha(E, pid, x, f"{de['nome']} pôs {peca} à vista de quem entra, com o nome de {_nome(E, x['alvo'])}, e conta quem fez" if bom else f"{de['nome']} saiu atrás do que levou {_nome(E, x['alvo'])}, com {peca} na mão, e voltou com ela partida ao meio e sem falar", ef, lid, 2, boa=bom, quem=(x['de'],))
    # 'nome': a peça anda pelo mundo com o nome dele
    if not tem: return _fecha(E, pid, x, f"{de['nome']} comprou a peça de outra mão", [], lid, 1, boa=False)
    bom = r.random() < ch; ef = gente.lembra(E, x['de'], pid, 'a peça dele não me falhou', 2) if bom else []
    return _fecha(E, pid, x, f"{de['nome']} voltou de um covil com {peca} na mão, e conta em toda taverna que é obra de {eu}" if bom else f"{de['nome']} penhorou {peca} numa mesa de dados", ef + ([['pessoa', pid, 'fama', 'soma', 2]] if bom else []), lid, 2, boa=bom, quem=(x['de'],))


def virada(E):
    """o dia virou: o prazo que passou, o desfecho que chegou, o pedido novo"""
    pid = estado.eu(E); import bancada
    if not pid or not _vivo(E, pid) or not (E.get('mundo') or {}).get('meta') or not bancada.vale(E): return
    m = _m(E, pid); hoje = _dia(E)
    if not m: estado.aplica(E, 'mestre', [_poe(pid, dict(L=[], prox=hoje + estado.sorte(E, 'encomenda|1').randint(*X.PRIMEIRA)))], texto='a primeira encomenda com história já anda na estrada'); return
    for x in list(m.get('L') or []):
        if x['fase'] == 'aberta' and hoje > x['ate']:
            import gente
            estado.aplica(E, 'mestre', gente.lembra(E, x['de'], pid, 'aceitou a encomenda e não entregou', X.FALHA) + [_poe(pid, dict(m, L=[dict(x, fase='sem', depois=hoje + 1)]))], texto=f"o prazo da encomenda de {_nome(E, x['de'])} passou")
        elif x['fase'] == 'pedida' and hoje > x['ate'] + 1: estado.aplica(E, 'mestre', [_poe(pid, dict(m, L=[], prox=hoje + X.INTERVALO[0]))], texto='o pedido se perdeu')
        elif x['fase'] in ('entregue', 'sem') and hoje >= x['depois']: desfecho(E, pid, x)
    m = _m(E, pid)
    if not m.get('L') and hoje >= m.get('prox', 0): pede(E, pid)


def mesa(E):
    pid = estado.eu(E)
    if not pid or not _vivo(E, pid): return []
    m = _m(E, pid); L = []; x = aberta(E, pid); hoje = _dia(E)
    if x: L.append(f"**A encomenda de {_nome(E, x['de'])}** ({X.MODELOS[x['mod']]['titulo']}): {diz_peca(x['pede'])}, " + (f"por {x['prata']} de prata" if x['prata'] else 'de graça') + f"; entregar na mão dela {estado.em(E, x['lugar'])} até o Dia {x['ate']} (faltam {x['ate'] - hoje}) (`oficio.py entrega ITEM`)")
    y = next((x for x in m.get('L') or [] if x['fase'] == 'entregue'), None)
    if y: L.append(f"Você entregou a encomenda de {_nome(E, y['de'])}. O que saiu dela ainda não se sabe.")
    if m.get('fim'): L.append('O que as suas peças já fizeram: ' + ' · '.join(m['fim'][-2:]))
    obras = [(it, E['gente'][it['dono']]) for it in E['itens']['itens'].values() if it.get('feito_por') == pid and it.get('dono') not in (None, pid) and _vivo(E, it.get('dono')) and it.get('tipo') in ('arma', 'armadura', 'escudo', 'foco', 'amuleto')]
    if __import__('nome_lamina').vale(E): obras = []         # (a equipe, nome) a linha das peças em mão alheia é uma só, no bloco SUAS PEÇAS NO MUNDO (nome_lamina.mesa)
    if obras: L.append(f"Obra sua em mão alheia ({len(obras)}): " + ', '.join(f"{it['nome']} com {q['nome']}" for it, q in sorted(obras, key=lambda z: (-z[0]['cat'], z[0]['nome']))[:4]))
    return ['## Encomendas'] + L if L else []


def so_mestre(E):
    pid = estado.eu(E)
    if not pid: return []
    return [f"encomenda com história: {x['mod']}, de {_nome(E, x['de'])}, fase {x['fase']}" + (f", o desfecho cai no Dia {x['depois']}" if x.get('depois') else '') for x in _m(E, pid).get('L') or []]


if __name__ == '__main__':
    E_ = estado.carrega(); print('\n'.join(mesa(E_)) or 'nenhuma encomenda com história agora.')
