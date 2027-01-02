#!/usr/bin/env python3
"""parceria.py — MOTOR 10: A PARCERIA DE FERREIRO COM UMA GUILDA (REGRAS 51; aprovada pelo jogador no Dia 443). Uma por vez, fechada com o líder.

  python3 parceria.py ver                              a parceria, o que está pedido, o prazo e a paga
  python3 parceria.py pede GUILDA [jeito=manso] conta  a chance do pedido GRANDE ao líder, sem rolar (GUILDA: o nome, ou um pedaço dele)
  python3 parceria.py pede GUILDA [jeito=manso]        rola o pedido que foi mostrado
  python3 parceria.py firma · parceria.py desiste      depois de um sim COM UM PREÇO: o preço pago, começa; ou larga. `desiste` não acaba a parceria já firmada
  python3 parceria.py materia                          recebe a matéria da Rara, na sede
  python3 parceria.py entrega ITEM                     entrega uma peça pedida, na sede
Tudo fica em marca.parceria do personagem. A prata e a matéria saem do que já existe no mundo: nada nasce.
"""
import math, sys
import tabelas as T
import tabelas_mundo as M
import estado, encomendas
import tabelas_encomendas as X

CICLO = {1: 28, 2: 56}      # de quantos em quantos dias o grupo pede, pela categoria (1 Incomum, 2 Rara); o prazo é até o pedido seguinte
QUANTAS = {1: 3, 2: 1}      # até quantas peças por pedido
PAGA = {1: 0.60, 2: 0.25}   # a parte do valor da peça pedida: a Incomum inteira; a Rara, só a mão de obra
FALHA = -2                  # com o líder, por peça pedida e não entregue no prazo
PRAZOS = 2                  # prazos perdidos que acabam a parceria


def _dia(E): return E['relogio']['dia']
def _vivo(E, k): return encomendas._vivo(E, k)
def _nome(E, k): return encomendas._nome(E, k)
def _m(E, pid): x = (E['gente'][pid].get('marca') or {}).get('parceria'); return x if isinstance(x, dict) else None
def _poe(pid, m): return ['pessoa', pid, 'marca.parceria', 'poe', m]
def _g(E, g): return E['mundo']['guildas'][g]
def membros(E, g): return sorted(k for k, q in E['gente'].items() if isinstance(q, dict) and q.get('guilda') == g and q.get('estado') == 'vivo' and not q.get('jogador'))
def _folga(E, k): return int((E['gente'][k].get('moedas') or 0) * X.BOLSA)      # a mesma régua da encomenda: ninguém promete mais que esta parte da bolsa
def _slot(it): return {'arma': 'arma', 'escudo': 'escudo', 'armadura': 'veste'}.get(it['tipo'])


def acha(E, txt):
    import bancada
    sa = bancada.sem_acento; t = sa(txt); gs = E['mundo'].get('guildas') or {}
    c = [k for k, g in gs.items() if t and (t == k or t in sa(g['nome']))]
    if len(c) != 1: sys.exit(f"qual guilda? {', '.join(g['nome'] for g in gs.values())}. Nada mudou.")
    return c[0]


# ---------- o que o grupo pede ----------
def _pede_de(it, cat):
    q = dict(tipo=it['tipo'], cat=cat)
    if it['tipo'] == 'arma': q['familia'] = it['familia']
    if it['tipo'] == 'armadura': q.update(material=it['material'], cobre=list(it.get('cobre') or []))
    return q


def candidatas(E, pid, g, cat):
    """[(de quem, o que se pede)]: o que os membros vivos têm em uso, que sai da forja, que não é melhor que o Incomum e que a mão dele faz; primeiro a pior, depois a mais gasta"""
    import oficio
    I = E['itens']['itens']; out = []
    for k in membros(E, g):
        dele = [it for it in I.values() if it.get('dono') == k]
        for it in dele:
            if not it.get('uso') or it['tipo'] not in ('arma', 'armadura', 'escudo') or it['cat'] > 1: continue
            if it['tipo'] == 'armadura' and it.get('uso') != 'veste': continue
            q = _pede_de(it, cat)
            if oficio.oficio_de(oficio.molde(q['tipo'], cat, familia=q.get('familia'), material=q.get('material'), cobre=q.get('cobre'))) != 'forja': continue
            if any(o is not it and o['tipo'] == it['tipo'] and o.get('familia') == it.get('familia') and o.get('material') == it.get('material') and o['cat'] >= max(cat, it['cat'] + 1) for o in dele): continue      # já tem melhor guardada
            if not encomendas._na_mao(E, pid, q): continue
            out.append(((it['cat'], it.get('feito_por') == pid, it['dur'][0] / max(1, it['dur'][1]), it['id'] if 'id' in it else ''), k, q))
    return [(k, q) for _, k, q in sorted(out, key=lambda z: z[0])]


def _rateio(E, g, v, de=None, tudo=False, ja=None):
    """{membro: quanto} que soma v: primeiro quem recebe a peça, depois os de bolsa mais cheia; None se não chega. `tudo`: a bolsa inteira (na entrega, o trato já está feito)"""
    ja = ja or {}; pode = {k: max(0, (int(E['gente'][k].get('moedas') or 0) if tudo else _folga(E, k)) - ja.get(k, 0)) for k in membros(E, g)}; d = {}
    for k in sorted(pode, key=lambda k: (k != de, -pode[k], k)):
        x = min(pode[k], v)
        if x > 0: d[k] = x; v -= x
        if v <= 0: return d
    return d if tudo else None


def _compra(E, lid, mat):
    """o preço da matéria na loja da sede, ou None se a loja não a tem"""
    import mercado
    est = E['lugares'][lid].get('estoque') or {}
    if any(est.get(b, 0) < n for b, n in mat.items()): return None
    return sum(math.ceil(round(mercado.lote(E, lid, b, n, compra=True), 6)) for b, n in mat.items())


def _pedido(E, pid, m, cat):
    """o pedido novo desta categoria: (as linhas, os efeitos)"""
    import oficio
    g = m['g']; lid = _g(E, g)['sede']; hoje = _dia(E); L = []; ef = []; ja = {}
    for z in m['L']:                                         # o que já está prometido nas outras linhas abertas
        for a, b in (_rateio(E, g, z['paga'], z['para'], ja=ja) or {}).items(): ja[a] = ja.get(a, 0) + b
    for k, q in candidatas(E, pid, g, cat):
        if len(L) >= QUANTAS[cat]: break
        if any(z['para'] == k and z['pede']['tipo'] == q['tipo'] for z in m['L']): continue
        v = round(encomendas._valor(q) * PAGA[cat]); custo = 0; mat = None
        if cat == 2:
            mat = oficio.materia_de(oficio.molde(q['tipo'], cat, familia=q.get('familia'), material=q.get('material'), cobre=q.get('cobre'))); custo = _compra(E, lid, mat)
            if custo is None: continue
        r = _rateio(E, g, v + custo, k, ja=ja)
        if r is None: continue
        for a, b in r.items(): ja[a] = ja.get(a, 0) + b
        if mat:                                              # o grupo compra na loja da sede, e o líder guarda até o ferreiro buscar
            ef += [['pessoa', a, 'moedas', 'soma', -b] for a, b in _rateio(E, g, custo, k).items()] + [['estoque', lid, 'prata', 'soma', custo]]
            for b, n in mat.items(): ef += [['estoque', lid, b, 'soma', -n], ['pessoa', m['lider'], 'carga.' + b, 'soma', n]]
        L.append(dict(id=f"p{hoje}{'abcd'[len(L)]}{cat}", para=k, pede=q, paga=v, ate=hoje + CICLO[cat] - 1, **(dict(mat=mat, com='lider') if mat else {})))
    return L, ef


def _corre(E, pid, cats):
    """abre os pedidos cujo dia chegou"""
    for cat in cats:
        m = _m(E, pid); L, ef = _pedido(E, pid, m, cat); hoje = _dia(E)
        novo = dict(m, L=m['L'] + L, prox=dict(m['prox'], **{str(cat): hoje + CICLO[cat]}))
        estado.aplica(E, 'noticia' if L else 'mestre', ef + [_poe(pid, novo)], onde=_g(E, m['g'])['sede'], quem=[pid, m['lider']],
                      texto=f"{_g(E, m['g'])['nome']} pede a {_nome(E, pid)}: " + '; '.join(f"{encomendas.diz_peca(z['pede'])}, para {_nome(E, z['para'])}" for z in L) if L else f"{_g(E, m['g'])['nome']} não tem o que pedir, ou com que pagar")


# ---------- fechar com o líder ----------
def _nova(E, g): return dict(g=g, lider=_g(E, g)['lider'], desde=_dia(E), falhas=0, L=[], prox={'1': _dia(E), '2': _dia(E) + CICLO[2]})


def pede(E, pid, g, jeito='manso', so_conta=False):
    import fala
    m = _m(E, pid)
    if m: sys.exit(f"{'já há parceria com' if not m.get('espera') else 'falta acertar o preço com'} {_g(E, m['g'])['nome']}: uma por vez. Nada mudou.")
    lider = _g(E, g).get('lider')
    if not _vivo(E, lider): sys.exit(f"{_g(E, g)['nome']} está sem líder vivo: não há com quem fechar. Nada mudou.")
    jeito = fala._jeito(jeito); cam = 'oficio:forja'; chave = fala._chave('parceria', g, jeito); como = f"parceria.py pede {g} jeito={jeito} conta"
    if so_conta:
        fala._presentes(E, pid, lider, 'grande'); c = fala.conta(E, pid, lider, 'grande', jeito, cam)
        return fala.diz_conta(E, c) if c['surdo'] else fala.mostra(E, pid, chave, c, fala.diz_conta(E, c))
    R, t = fala.pede(E, pid, lider, 'grande', f"a parceria de ferreiro com {_g(E, g)['nome']}", jeito, caminho=cam, chave=chave, como=como,
                     efeitos_bem=[_poe(pid, _nova(E, g))], efeitos_preco=[_poe(pid, dict(g=g, lider=lider, espera=True, L=[]))])
    if R['faixa'] == 'bem': _corre(E, pid, [1]); t += '\n' + '\n'.join(mesa(E))
    elif R['faixa'] == 'preco': t += '\n  Acertado o preço: `parceria.py firma`. Se desistir: `parceria.py desiste`.'
    return t


def firma(E, pid):
    m = _m(E, pid)
    if not (m and m.get('espera')): sys.exit('não há parceria à espera de preço. Nada mudou.')
    if not _vivo(E, m['lider']): sys.exit(f"{_nome(E, m['lider'])} não está mais entre os vivos: `parceria.py desiste`. Nada mudou.")
    estado.aplica(E, 'fala', [_poe(pid, _nova(E, m['g']))], onde=_g(E, m['g'])['sede'], quem=[pid, m['lider']], texto=f"{_nome(E, pid)} fecha a parceria de ferreiro com {_g(E, m['g'])['nome']}")
    _corre(E, pid, [1]); return '\n'.join(mesa(E))


def desiste(E, pid):
    m = _m(E, pid)
    if not (m and m.get('espera')): sys.exit('não há parceria à espera de preço. Nada mudou.')
    estado.aplica(E, 'fala', [_poe(pid, None)], quem=[pid, m['lider']], texto=f"{_nome(E, pid)} desiste da parceria com {_g(E, m['g'])['nome']}"); return 'A parceria não foi fechada.'


# ---------- a matéria e a entrega ----------
def _na_sede(E, pid):
    m = _m(E, pid)
    if not m or m.get('espera'): sys.exit('não há parceria firmada. Nada mudou.')
    import ato
    ato._vivo(E, pid); lid = _g(E, m['g'])['sede']
    if estado.onde(E, pid) != lid: sys.exit(f"isto se faz na sede, {estado.em(E, lid)}. Nada mudou.")
    return m, lid


def materia(E, pid):
    m, lid = _na_sede(E, pid); z = next((z for z in m['L'] if z.get('com') == 'lider'), None) or sys.exit('não há matéria à sua espera. Nada mudou.')
    tem = E['gente'][m['lider']].get('carga') or {}
    if any(tem.get(b, 0) < n for b, n in z['mat'].items()): sys.exit(f"{_nome(E, m['lider'])} não tem mais a matéria. Nada mudou.")
    ef = [e for b, n in z['mat'].items() for e in (['pessoa', m['lider'], 'carga.' + b, 'soma', -n], ['pessoa', pid, 'carga.' + b, 'soma', n])]
    estado.aplica(E, 'servico', ef + [_poe(pid, dict(m, L=[dict(y, com='ele') if y is z else y for y in m['L']]))], onde=lid, quem=[pid, m['lider']], texto=f"{_nome(E, pid)} recebe de {_nome(E, m['lider'])} a matéria da obra Rara")
    return 'Recebido: ' + ', '.join(f"{n} de {estado.nome_bem(b)}" for b, n in z['mat'].items()) + f", para {encomendas.diz_peca(z['pede'])}."


def porque_nao(E, pid, z, iid):
    """a peça serve a esta linha do pedido? None, ou o porquê que não"""
    it = E['itens']['itens'].get(iid); q = z['pede']
    if not it or it.get('dono') != pid: return f'você não tem a peça "{iid}"'
    if ((E['mundo'].get('oculto') or {}).get(f'peca/{iid}') or {}).get('com'): return 'essa peça está na mão de outro: busque-a antes'
    if it.get('uso'): return f"{it['nome']} está em uso: guarde-a antes"
    if it.get('feito_por') != pid: return 'a parceria pede obra da sua mão'
    if __import__('unica_gente').ja_vendida(it) or it.get('vale_peso'): return 'a parceria pede peça nova'
    if it['dur'][0] < it['dur'][1]: return 'a peça está gasta: conserte-a antes'
    if it['tipo'] != q['tipo'] or it['cat'] < q['cat'] or any(q.get(c) and it.get(c) != q[c] for c in ('familia', 'material')) or not set(q.get('cobre') or []) <= set(it.get('cobre') or []): return f"{_nome(E, z['para'])} espera {encomendas.diz_peca(q)}"
    if not estado.serve(it, E['gente'][z['para']]): return f"a peça não cabe no corpo de {_nome(E, z['para'])}"
    nao = __import__('ganchos').primeiro('venda.recusa', E, pid, iid, z['para']); return nao.rstrip('.') if nao else None


def entrega(E, pid, iid):
    m, lid = _na_sede(E, pid); g = m['g']
    if not m['L']: sys.exit('o grupo não espera peça nenhuma agora. Nada mudou.')
    nao = [(z, porque_nao(E, pid, z, iid)) for z in sorted(m['L'], key=lambda z: -z['pede']['cat'])]; z = next((z for z, x in nao if x is None), None)
    if not z: sys.exit('; '.join(dict.fromkeys(x for _, x in nao)) + '. Nada mudou.')
    it = E['itens']['itens'][iid]; k = z['para']; r = _rateio(E, g, z['paga'], k, tudo=True); v = sum(r.values())
    ef = [['item', iid, 'historia', 'junta', f"Dia {_dia(E)}: {_nome(E, pid)} a entregou a {_nome(E, k)}, pela parceria com {_g(E, g)['nome']}"], ['item', iid, 'dono', 'poe', k]] + [['pessoa', a, 'moedas', 'soma', -b] for a, b in r.items()]
    if v: ef.append(['pessoa', pid, 'moedas', 'soma', v])
    estado.aplica(E, 'venda', ef + [_poe(pid, dict(m, L=[y for y in m['L'] if y is not z]))], onde=lid, quem=[pid, k], texto=f"{_nome(E, pid)} entrega {it['nome']} a {_nome(E, k)}, pela parceria, por {v} de prata")
    s = _slot(it); usa = [(i, y) for i, y in E['itens']['itens'].items() if y.get('dono') == k and y.get('uso') == s]
    if usa and all(y['cat'] < it['cat'] for _, y in usa): estado.aplica(E, 'vestir', [['item', i, 'uso', 'poe', None] for i, _ in usa] + [['item', iid, 'uso', 'poe', s]], onde=lid, quem=[k], texto=f"{_nome(E, k)} passa a usar {it['nome']}")
    return f"Entregue: {it['nome']}, a {_nome(E, k)}, por {v} de prata" + (f" (o grupo só tinha isso: o trato era {z['paga']})" if v < z['paga'] else '') + '.' + (f" Ainda esperam {len(m['L']) - 1}." if len(m['L']) > 1 else '')


# ---------- o dia ----------
def _devolve(E, pid, m, z):
    """a matéria da Rara que ele recebeu e não foi ao fogo volta ao líder"""
    ca = E['gente'][pid].get('carga') or {}; ef = []
    for b, n in z['mat'].items():
        x = min(n, int(ca.get(b, 0)))
        if x > 0: ef += [['pessoa', pid, 'carga.' + b, 'soma', -x], ['pessoa', m['lider'], 'carga.' + b, 'soma', x]]
    return ef


def virada(E):
    import gente
    pid = estado.eu(E)
    if not pid or not _vivo(E, pid) or not (m := _m(E, pid)): return
    hoje = _dia(E); g = _g(E, m['g'])
    if not _vivo(E, m['lider']): estado.aplica(E, 'noticia', [_poe(pid, None)], onde=g['sede'], quem=[pid], texto=f"{_nome(E, m['lider'])} morreu, e a parceria com {g['nome']} acaba ali"); return
    if m.get('espera'): return
    L = [z for z in m['L'] if _vivo(E, z['para'])]; venc = [z for z in L if hoje > z['ate']]
    if len(L) < len(m['L']) or venc:
        fica = [z for z in L if z not in venc]; n = m['falhas'] + len({z['ate'] for z in venc}); fim = n >= PRAZOS; ef = []
        largados = venc + [z for z in m['L'] if not _vivo(E, z['para'])] + (fica if fim else [])
        soma = {}
        for z in largados:
            if z.get('com') == 'ele':
                for b, q in z['mat'].items(): soma[b] = soma.get(b, 0) + q
        if soma: ef += _devolve(E, pid, m, dict(mat=soma))
        if venc: ef += gente.lembra(E, m['lider'], pid, f"não entregou {estado.tantos(len(venc), 'peça')} da parceria no prazo", FALHA * len(venc))
        estado.aplica(E, 'noticia', ef + [_poe(pid, None if fim else dict(m, L=fica, falhas=n))], onde=g['sede'], quem=[pid, m['lider']],
                      texto=(f"o prazo de {g['nome']} passou sem {estado.tantos(len(venc), 'peça')}" + ('; a parceria acabou' if fim else '') if venc else f"{g['nome']} perdeu gente: o pedido de quem morreu cai"))
        if fim: return
        m = _m(E, pid)
    _corre(E, pid, [c for c in (1, 2) if hoje >= m['prox'][str(c)]])


def mesa(E):
    pid = estado.eu(E)
    if not pid or not _vivo(E, pid) or not (m := _m(E, pid)): return []
    g = _g(E, m['g']); T_ = ['## A parceria de ferreiro']
    if m.get('espera'): return T_ + [f"{_nome(E, m['lider'])} aceita, com um preço: falta acertá-lo (`parceria.py firma`, ou `desiste`)."]
    T_.append(f"Com {g['nome']} ({_nome(E, m['lider'])}), {estado.em(E, g['sede'])}" + (f" · prazos perdidos: {m['falhas']} de {PRAZOS}" if m['falhas'] else '') + f" · o próximo pedido: Incomuns no Dia {m['prox']['1']}, Rara no Dia {m['prox']['2']}")
    for z in m['L']:
        T_.append(f"- {encomendas.diz_peca(z['pede'])}, para {_nome(E, z['para'])}: {z['paga']} de prata, até o Dia {z['ate']}" + ('; a matéria espera na sede (`parceria.py materia`)' if z.get('com') == 'lider' else '; a matéria já está com você' if z.get('com') == 'ele' else '') + f" · `{encomendas.como_faz(z['pede'])}`{encomendas.como_vai(E, pid, z['pede'])}")
    return T_ + (['Entrega-se na sede: `parceria.py entrega ITEM`.'] if m['L'] else ['Nada pedido agora.'])


if __name__ == '__main__':
    a = sys.argv[1:]; op = dict(x.split('=', 1) for x in a if '=' in x); pos = [x for x in a if '=' not in x]
    if not pos or pos[0] not in ('ver', 'pede', 'firma', 'desiste', 'materia', 'entrega') or set(op) - {'jeito'}: print(__doc__); sys.exit()
    E = estado.carrega(); pid = estado.eu(E)
    if pos[0] == 'ver': print('\n'.join(mesa(E)) or 'Nenhuma parceria.'); sys.exit()
    if pos[0] == 'pede':
        sc = 'conta' in pos[1:]; t = pede(E, pid, acha(E, ' '.join(x for x in pos[1:] if x != 'conta')), op.get('jeito', 'manso'), sc)
    elif pos[0] == 'entrega': t = entrega(E, pid, pos[1] if len(pos) == 2 else sys.exit('entregar qual? `parceria.py entrega ITEM`. Nada mudou.'))
    else: t = {'firma': firma, 'desiste': desiste, 'materia': materia}[pos[0]](E, pid)
    estado.grava(E); print(t)
    if not (pos[0] == 'pede' and sc): import ato; print(ato.ultima_linha(E, pid))
