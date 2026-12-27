"""terras_passado.py — MOTOR 10, A ETAPA DA VARIEDADE: AS OITO MASMORRAS COM PASSADO E A FOLHA (área 13, §7 e §8; os números: tabelas_terras_passado.py; o segredo: tabelas_segredo.TERRAS; a regra: projeto/etapa_variedade/regras/13_terras_passado.md).
Não é comando: terras.py o importa e chama (o encaixe está no topo de lá).

O QUE É DAQUI: as marcas (le, mostra, conclui, conta, desdiz), as bocas (boca, desce_pela, saida, tapa), os fins (fins, fim), o risco na parede, a ordem no barro, a folha (desenha ... cruza, mapa).
O QUE masmorra.py CHAMA: desce_pela, saida, sai_ef, procurou, soterrada · catalogo.abre_picada: menos · os pontos sala.entra, rival.desce, missao.confere, missao.fim, viagem.encontro, heranca.
O QUE AS OUTRAS PARTES CHAMAM: olha (o de terras.py, no que não é dela), verbos, volta_ef, boca, boca_da_sala, fim_de, leu_alguma, desenha_por, folha_nova_ef, leva, risco_mais.
"""
import sys, os, json, re, zlib
import ganchos as G
import caderno
import terras as Z
import tabelas_terras_passado as T

if 'caso' not in dict(caderno.CAPITULOS): caderno.CAPITULOS.append(('caso', 'OS CASOS DA ESTRADA'))


# ==================== O QUE É DE TODAS AS PARTES DAQUI ====================
def _MS(): import masmorra; return masmorra
def _hoje(E): return E['relogio']['dia']
def _p(E, k): return E['gente'][k]
def _nm(E, k): return Z._nm(E, k)
def _lug(E, l): return (E['lugares'].get(l) or {}).get('nome', l)
def _cap(t): return t[:1].upper() + t[1:]
def _nao(t): sys.exit(t.rstrip('.') + ('' if t.endswith('?') else '.') + ' Nada mudou.')
def _vivo(E, k): return (E['gente'].get(k) or {}).get('estado') == 'vivo'
def _nota(E, t): E['turno'].setdefault('notas', []).append(t)
def _copia(x): return json.loads(json.dumps(x))
def _t(E, pid): x = ((E['gente'].get(pid) or {}).get('marca') or {}).get('terras'); return _copia(x) if isinstance(x, dict) else {}
def _t_ef(pid, t): return [['pessoa', pid, 'marca.terras', 'poe', {k: v for k, v in t.items() if v}]]
def _ap(E, ef, texto, tipo='variedade', onde=None, quem=()):
    import estado
    return estado.aplica(E, tipo, ef, onde=onde if onde in E['lugares'] else None, quem=[k for k in quem if k in E['gente']], texto=texto) if ef else None
def _s(n, um, muitos=None): return f"{n:g} {um if n == 1 else muitos or um + 's'}"
def _d(x): return f'{x:g}'.replace('.', ',')
def _povoado(E, l): import regiao; return regiao.povoado(E, l)
def _marcas(mid): return Z.segredo('MARCAS').get(mid) or []
def _oito(E): return [m for m in T.PUBLICO if m in E['lugares']]
def _sem(t): import magia; return magia._sem_acento(str(t)).strip().lower()
def _mid(E, pid, x=None):
    """a masmorra dita (id, nome ou um pedaço dele); sem nada, a da descida"""
    d = _MS().descida(_p(E, pid))
    if x is None: return d['masmorra'] if d else _nao('diga de que masmorra')
    if x in T.PUBLICO and x in E['lugares']: return x
    L = [m for m in _oito(E) if _sem(x) in _sem(m) or _sem(x) in _sem(T.PUBLICO[m]['curto'])]
    return L[0] if len(L) == 1 else _nao(f'"{x}" não é masmorra com história que ele conheça' + (f" ({', '.join(L)}?)" if L else ''))
def _pag(mid, n): return f'lugar/{mid}@{n}'
def _jogador(E, pid): return bool((E['gente'].get(pid) or {}).get('jogador'))
def _luz_ok(E, pid):
    if E['relogio']['bloco'] not in Z.ESC or (_p(E, pid).get('carga') or {}).get('tocha', 0) >= 1: return
    _nao('no escuro não se desenha: espere a luz do dia, ou leve uma tocha')
def _vilas(E, mid):
    """os povoados de onde se vai a esta masmorra, o mais perto primeiro"""
    MS = _MS(); return sorted((l for l, x in E['lugares'].items() if isinstance(x, dict) and _povoado(E, l) and mid in MS.masmorras(E, l)), key=lambda l: (mid not in (E['lugares'][l].get('vizinhos') or []), l))


# ==================== 1. AS MARCAS ====================
def tem_olho(E, q, k):
    O = T.OLHO[k]; p = _p(E, q); of, g = O['maestria']
    return (p.get('maestria') or {}).get(of, 0) >= g or p.get('papel') in O['papel'] or (p.get('povo') or 'humano') in O['povo']
def pede_olho(E, pid, q):
    """as masmorras onde `pid` já desceu e que têm marca para o olho de `q`"""
    return [m for m in (_p(E, pid).get('marca') or {}).get('desceu') or [] if any(tem_olho(E, q, x[1]) for x in _marcas(m))]
def _marca_da(mid, sid): return next(((n, m) for n, m in enumerate(_marcas(mid), 1) if f'{mid}_{m[0]}' == sid), None)
def _quanto(p, mid, n): return 1 if caderno.sabe(p, _pag(mid, n)) else T.MEIA if caderno.sabe(p, _pag(mid, f'{n}-meia')) else 0
def _so_la(k): return Z.segredo('PASSADO')[k]
def lidas(E, pid, mid):
    """quantas marcas desta masmorra ele tem (a meia conta metade; o que duas dizem juntas pode valer uma a mais)"""
    p = _p(E, pid); L = _marcas(mid); x = sum(_quanto(p, mid, n) for n in range(1, len(L) + 1))
    c, onde = _so_la('coveiros'); return min(len(L), x + (1 if mid in onde and caderno.sabe(p, c) else 0))
def leu_alguma(E, pid, mid): return bool(mid) and mid in E['lugares'] and lidas(E, pid, mid) > 0
def _abre_com(mid): return T.ABRE.get(mid, T.ABRE_COM)
def _letra_da(mid, sid): x = Z.segredo('LETRA').get(mid); return x[1] if x and f'{mid}_{x[0]}' == sid else None
def _pisada(E, mid): return E['lugares'][mid].get('pisada') or []
def _boca_da_marca(mid, n): return next((k for k, b in (Z.segredo('BOCAS').get(mid) or {}).items() if f'marca {n}' in b['acha'].split(',')[0]), None)
def _marca_ef(E, pid, mid, n, meia=False):
    """as páginas de uma marca: a inteira traz a boca que ela mostra; a meia, o que se vê"""
    m = _marcas(mid)[n - 1]
    if meia: return caderno.aprende(E, pid, _pag(mid, f'{n}-meia'), f"{T.PUBLICO[mid]['curto']}: {m[3]}")
    k = _boca_da_marca(mid, n); return caderno.aprende(E, pid, _pag(mid, n), f"{T.PUBLICO[mid]['curto']}: {m[2]}") + (boca_ef(E, pid, mid, k) if k else [])
def _conta_diz(E, pid, mid):
    """o que há da pergunta, em linhas"""
    x, n = lidas(E, pid, mid), _abre_com(mid); P = T.PUBLICO[mid]
    if x < n: return [f"{_cap(P['pergunta'])} ({_d(x)} de {n} marcas)"] if x else []
    c = _conclusao(E, pid, mid); R = Z.segredo('RESPOSTAS').get(mid) or {}
    return [f"{_cap(P['pergunta'])} " + ' · '.join(f"{'[' if k == c else ''}{k}) {v}{']' if k == c else ''}" for k, v in R.items()) + (f". Você acha que é {c}; troca-se enquanto não se usa." if c else f". `terras.py conclui {mid} a|b|c`: não gasta tempo, e ninguém lhe diz se acertou.")]
def _conclusao(E, pid, mid): x = Z.oc(E, f'conclui/{mid}'); return x['k'] if isinstance(x, dict) and x.get('pid') == pid else None
def _certa(E, pid, mid): return _conclusao(E, pid, mid) == Z.segredo('CERTA').get(mid)


def le(E, pid, pos, op):
    """lê a parede da sala: sem dado, depende de quem está ali e de luz"""
    import estado
    MS = _MS(); p, d = MS._minha(E, pid, fases=('anda',)); estado.sem_luta(E); sid, mid = d['sala'], d['masmorra']; copia = op.get('copia') not in (None, '0', 'não')
    x = _marca_da(mid, sid); lt = _letra_da(mid, sid); g = [q for q in MS._grupo(E, pid, d) if MS._ve(E, pid, d, q)]; rs = E['lugares'][sid].get('riscos') or []
    if not (x or lt or rs): _nao('nesta sala não há nada escrito nem riscado')
    if not g: _nao('há riscos na parede; no escuro não se lê')
    if Z.perdeu(E, pid, 'letra'):
        g = [q for q in g if q != pid]
        if not g: _nao(f"há riscos na parede, e para ele são riscos: a letra ficou no poço, até o Dia {Z._ate(E, pid, 'letra')}. Outro que lesse por ele")
    L = [_risco_diz(E, r) for r in rs]; ef = []; t = _t(E, pid); n = T.LANCE_LE; disse = []; coisa = next((k for k, c in Z.segredo('COISAS').items() if c['sala'] == sid and not c['olho'] and not Z.oc(E, 'coisa/' + k)), None)
    if x and not _quanto(p, mid, x[0]) == 1:
        i, m = x; quem = None if i in _pisada(E, mid) else next((q for q in g if tem_olho(E, q, m[1])), None)
        if quem:
            ef += _marca_ef(E, pid, mid, i) + (caderno.aprende(E, quem, _pag(mid, i), m[2]) if quem != pid else []); disse.append(f"{_nm(E, quem)} lê: {m[2]}")
        else:
            if _quanto(p, mid, i) and not copia: _nao(('alguém pisou esta marca antes: o que sobrou você já tem' if i in _pisada(E, mid) else f"ninguém aqui lê mais do que isso: {T.OLHO[m[1]]['quem']} leria. `terras.py le copia=1` leva a cópia para fora") )
            ef += _marca_ef(E, pid, mid, i, True); disse.append(f"Vê-se: {m[3]} " + ('O resto foi pisado por quem passou antes.' if i in _pisada(E, mid) else f"{_cap(T.OLHO[m[1]]['quem'])} leria mais."))
            if copia:
                if t.get('papel', 0) < 1: _nao('não há papel para a cópia (`terras.py papel N`, num povoado)')
                t['papel'] -= 1; n += T.LANCE_COPIA; ef += caderno.aprende(E, pid, _pag(mid, f'{i}-copia'), f"{T.PUBLICO[mid]['curto']}: a cópia de uma marca, para mostrar a {T.OLHO[m[1]]['quem']}"); disse.append(f'Copiada (resta {_s(t["papel"], "folha")} de papel): num povoado, `terras.py mostra PESSOA {mid}@{i}`.')
        if i not in (E['lugares'][mid].get('lida') or []): ef.append(['lugar', mid, 'lida', 'poe', sorted((E['lugares'][mid].get('lida') or []) + [i])])
    if lt and not caderno.sabe(p, _pag(mid, 'letra')):
        q = next((q for q in g if tem_olho(E, q, 'letra')), None)
        if q: ef += caderno.aprende(E, pid, _pag(mid, 'letra'), f'{T.PUBLICO[mid]["curto"]}, a ordem escrita no barro: "{lt}"'); disse.append(f'{_nm(E, q)} lê a ordem escrita no barro: "{lt}". Quem a diz passa por quem a carrega: `terras.py ordena passa`.')
        else: disse.append('Há letra funda no barro da parede, a mesma que o barro que anda traz no peito: quem lê letra velha a diria.')
    if coisa: t.setdefault('coisas', []).append(coisa); ef.append(Z.oc_ef('coisa/' + coisa, pid)); disse.append(f"Fica com você: {Z.segredo('COISAS')[coisa]['nome']}.")
    if not disse and not L: _nao('o que há aqui você já leu')
    if t != _t(E, pid): ef += _t_ef(pid, t)
    antes = lidas(E, pid, mid)
    if disse: MS._soma_lances(E, pid, n, mais=ef, texto=f"{_nm(E, pid)} para diante da parede {estado.em(E, sid)}")
    L += disse + (_conta_diz(E, pid, mid) if x and lidas(E, pid, mid) != antes else [])
    if disse: L.append(f"({_s(n, 'lance')})")
    R = MS._fecha_blocos(E, pid, L); return R['texto'] if R else '\n'.join(L)


def mostra(E, pid, pos, op):
    """a cópia completada por quem tem o olho, num povoado; o preço é que essa pessoa passa a saber"""
    import estado, ato, gente, noticias
    if len(pos) != 2 or '@' not in pos[1]: _nao('`terras.py mostra PESSOA MASMORRA@N`')
    p = estado.presente(E, pid, 'mostrar a cópia'); q = pos[0]; mid, _, n = pos[1].partition('@'); mid = _mid(E, pid, mid); n = int(n) if n.isdigit() else 0
    if q not in E['gente'] or q == pid: _nao(estado.falta_pessoa(q))
    if not 1 <= n <= len(_marcas(mid)) or not caderno.sabe(p, _pag(mid, f'{n}-copia')): _nao('você não tem cópia dessa marca')
    if caderno.sabe(p, _pag(mid, n)): _nao('essa marca você já tem inteira')
    if not _vivo(E, q) or _p(E, q)['lugar'] != p['lugar'] or estado.fora(E, q) or not _povoado(E, p['lugar']): _nao(f"{_nm(E, q)} não está aqui, num povoado, com tempo para ler")
    m = _marcas(mid)[n - 1]
    if not tem_olho(E, q, m[1]): _nao(f"{_nm(E, q)} vira a folha de um lado e do outro: isto pede {T.OLHO[m[1]]['quem']}")
    C = T.COMPLETA; paga = 0 if gente.afeto(E, q, pid)[0] >= C['afeto'] else C['prata']
    if p.get('moedas', 0) < paga: _nao(f"{_nm(E, q)} pede {paga} de prata")
    k = _boca_da_marca(mid, n); s = ((_p(E, q).get('marca') or {}).get('alma') or {}).get('s') or [None]
    ef = _marca_ef(E, pid, mid, n) + caderno.aprende(E, q, _pag(mid, n), m[2]) + ([['pessoa', pid, 'moedas', 'soma', -paga], ['pessoa', q, 'moedas', 'soma', paga]] if paga else [])
    if s[0] == 'anota': ef += noticias.nova(E, p['lugar'], f"{_nm(E, q)} anda contando o que leu num papel trazido {estado.de(E, mid)}", 2, ('historia', mid), ja=ef) + (_falada_ef(E, mid, k) if k and _b(E, mid, k) else [])
    ato.passa(E, pid, C['blocos'], 'esperar', texto=f"{p['nome']} mostra uma cópia a {_nm(E, q)}", mais=lambda i: ef if i == 0 else [], para=False)
    return '\n'.join([f"{_nm(E, q)} lê ({_s(C['blocos'], 'bloco')}{f', {paga} de prata' if paga else ', de graça'}): {m[2]}", f"Agora {_nm(E, q)} também sabe."] + _conta_diz(E, pid, mid))


def conclui(E, pid, pos, op):
    if len(pos) < 2 or pos[-1] not in ('a', 'b', 'c'): _nao('`terras.py conclui MASMORRA a|b|c`')
    mid = _mid(E, pid, ' '.join(pos[:-1])); k = pos[-1]; x = lidas(E, pid, mid)
    if x < _abre_com(mid): _nao(f"ainda não há o que concluir: {_d(x)} de {_abre_com(mid)} marcas")
    if Z.oc(E, f'conta/{mid}'): _nao(f'você já contou esta história: antes de mudar de ideia, `terras.py desdiz {mid}`')
    _ap(E, [Z.oc_ef(f'conclui/{mid}', dict(k=k, pid=pid, dia=_hoje(E)))], f"{_nm(E, pid)} tira a sua conclusão sobre {_lug(E, mid)}", tipo='esperar', quem=[pid])
    return f"Você fica com esta: \"{Z.segredo('RESPOSTAS')[mid][k]}\". Ninguém lhe diz se é a certa."


def conta(E, pid, pos, op):
    """a história contada em praça"""
    import estado, ato, dons, noticias
    mid = _mid(E, pid, ' '.join(pos) or None); p = estado.presente(E, pid, 'contar em praça'); lid = p['lugar']; k = _conclusao(E, pid, mid); C = T.CONTA
    if not _povoado(E, lid): _nao('conta-se em praça, num povoado')
    if not k: _nao('você ainda não tem o que contar: `terras.py conclui`')
    if Z.oc(E, f'conta/{mid}'): _nao('essa história você já contou, e ela anda sozinha')
    F = [K for K, f in _fins(mid).items() if f['onde'] and lid in f['onde'].split('|') and f['pede'].get('certo') and not _falta(E, pid, mid, K, {}) and not _morto(E, mid, K)]
    if F and op.get('praca') in (None, '0'): _nao(f"aqui dá para as duas coisas: `terras.py fim {mid} {F[0]}` ({_fins(mid)[F[0]]['nome']}), ou só contar em praça: `terras.py conta {mid} praca=1`")
    certo = _certa(E, pid, mid); R = Z.segredo('RESPOSTAS')[mid][k]; s = estado.sorte(E, f'terras|conta|{mid}'); dia = _hoje(E)
    ef = dons.fama(E, pid, C['certo' if certo else 'errado']) + [Z.oc_ef(f'conta/{mid}', dict(k=k, pid=pid, dia=dia, onde=lid))]
    ef += noticias.nova(E, lid, f"{p['nome']} conta o que houve {estado.em(E, mid)}: {R}", 2, ('historia', mid), ja=ef, quem=pid)
    if certo: ef += volta_ef(E, s.randint(*C['vem']), '', [('porta', Z.segredo('ESPERA').get(mid, 'alguém de longe'), 0, 'historia')], pid, mid, lid)
    ato.passa(E, pid, C['blocos'], 'esperar', texto=f"{p['nome']} conta uma história na praça", mais=lambda i: ef if i == 0 else [], para=False)
    return f"Você conta na praça ({_s(C['blocos'], 'bloco')}): {R}. Fazem roda, e pedem que repita o fim."


def desdiz(E, pid, pos, op):
    import dons
    mid = _mid(E, pid, ' '.join(pos) or None); x = Z.oc(E, f'conta/{mid}')
    if not x or x.get('pid') != pid: _nao('você não contou história nenhuma desta masmorra')
    _ap(E, _perde_fama(E, pid, -T.CONTA['desdiz']) + [Z.oc_ef(f'conta/{mid}', None)], f"{_nm(E, pid)} desdiz o que contou de {_lug(E, mid)}", tipo='fala', onde=_p(E, pid)['lugar'], quem=[pid])
    return 'Você diz que se enganou. Riem um pouco, e passa.'
def _perde_fama(E, pid, n): import dons; f = _p(E, pid).get('fama') or 0; n = min(n, max(0, f)); return dons.fama(E, pid, -n) if n else []


def _desmente(E, mid, x):
    """alguém prova o contrário do que ele contou"""
    import estado, noticias
    pid = x['pid']; ef = [Z.oc_ef(f'conta/{mid}', None)]; k = Z.segredo('CERTA')[mid]; R = Z.segredo('RESPOSTAS')[mid]
    if _vivo(E, pid):
        ef += _perde_fama(E, pid, -T.CONTA['cai']) + caderno.aprende(E, pid, _pag(mid, 'certa'), f"{T.PUBLICO[mid]['curto']}, provado contra você: {R[k]}")
        rep = sorted((q for q, y in E['gente'].items() if _vivo(E, q) and not y.get('jogador') and y['lugar'] == x['onde'] and pid in (y.get('afeto') or {})), key=lambda q: (-(_p(E, q)['afeto'][pid].get('a') or 0), q))[:T.CONTA['repetiram']]
        for q in rep: ef += _farpa(E, q, ef)
        _nota(E, f"{_lug(E, x['onde'])}: alguém provou o contrário do que você contou de {_lug(E, mid)}: {R[k]}. Quem repetiu a sua história passou por mentiroso.")
    ef += noticias.nova(E, x['onde'], f"não foi assim {estado.em(E, mid)}: {R[k]}. A história que corria era falsa", 3, ('historia', mid), ja=ef)
    _ap(E, ef, f'desmentem o que se contava de {_lug(E, mid)}', onde=x['onde'], quem=[pid])
def _farpa(E, q, ja=()):
    try: import lacos_var
    except ModuleNotFoundError as e:
        if e.name != 'lacos_var': raise
        return []
    return lacos_var.farpa_ef(E, q, 'mentira', ja=ja) if _vivo(E, q) else []


# ==================== 2. AS BOCAS ====================
def _b(E, mid, k): b = ((E['lugares'].get(mid) or {}).get('bocas') or {}).get(k); return b if isinstance(b, dict) else None
def boca(E, mid, k=None):
    """a sala da boca k (sem k, ou 'a', a entrada de sempre); None se ela não há"""
    if k in (None, 'a'): return (E['lugares'].get(mid) or {}).get('entrada')
    b = _b(E, mid, k); return b['sala'] if b and b.get('sala') in E['lugares'] else None
def boca_da_sala(E, sid):
    """a letra da boca que dá nesta sala, ou None"""
    mid = (E['lugares'].get(sid) or {}).get('masmorra'); m = E['lugares'].get(mid) or {}
    return None if not m else 'a' if m.get('entrada') == sid else next((k for k, b in sorted((m.get('bocas') or {}).items()) if b.get('sala') == sid), None)
def _passo_ha(E, b): return b.get('regra') != 'passo' or bool(Z.lid(E, 'passo'))
def boca_ef(E, pid, mid, k):
    """os efeitos de quem aprende uma boca (nenhum, se ela ainda não há neste mundo)"""
    import estado
    b = _b(E, mid, k); return caderno.aprende(E, pid, _pag(mid, f'boca-{k}'), f"{T.PUBLICO[mid]['curto']}, outra boca ({k}): {b['nome']}, {estado.em(E, b['de'])}") if b and _passo_ha(E, b) else []
def _pagina_ef(E, pid, ch, txt):
    """uma página escrita numa tabela, e o que mais ela ensina (tabelas_segredo)"""
    V = Z.segredo('VIGIA'); return caderno.aprende(E, pid, ch, txt) + (boca_ef(E, pid, V['mid'], V['boca']) if ch == V['pagina'] else [])
def olha(E, pid, pos, op):
    """(terras.py olha, quando não é um dos lugares com regra) o que uma página ensinou a olhar de longe: um dia, sem risco (tabelas_segredo)"""
    import estado, ato
    V = Z.segredo('VIGIA'); x = ' '.join(pos)
    if _sem(x) not in V['nomes'] or V['mid'] not in E['lugares'] or not caderno.sabe(_p(E, pid), V['pagina']): _nao(f'"{x}"? Ele não conhece nenhum lugar com esse nome')
    p = estado.presente(E, pid, 'vigiar'); de = V['de']
    if p['lugar'] != de and p['lugar'] not in (E['lugares'][de].get('vizinhos') or []): _nao(f"o posto fica {_em(E, de)}: vai-se de {' ou de '.join(_lug(E, v) for v in E['lugares'][de].get('vizinhos') or [] if v in E['lugares'] and _povoado(E, v))}")
    ato.passa(E, pid, 6, 'esperar', texto=f"{p['nome']} passa um dia olhando a serra", para=False)
    if not _vivo(E, pid): return f"{p['nome']} não desce de lá."
    d = next((y['dragao'] for n in E['lugares'][V['mid']].get('niveis') or [] for s in n['salas'] for y in [E['lugares'].get(s) or {}] if isinstance(y.get('dragao'), dict)), None); f = (d or {}).get('dorme_ate')
    return 'Um dia inteiro, deitado na pedra, de frente para a boca. ' + (V['nada'] if d is None else next(t for n, t in V['faixas'] if f - _hoje(E) > n or not n) if isinstance(f, int) and f > _hoje(E) else V['acordado'])
def sabe_boca(E, pid, mid, k):
    b = _b(E, mid, k)
    if not b or not _passo_ha(E, b): return False
    return caderno.sabe(_p(E, pid), _pag(mid, f'boca-{k}')) or k in (leva(E, pid, mid, 'boca') or {}).get('ks', ()) or b.get('guarda') == 'posto' and _posto_livre(E)
def _posto_livre(E):
    import estado
    r = Z.lugar(E, 'posto'); k = estado.eu(E); t = Z._t(E, k) if k else None      # quem pediu passagem a tem nesta ida, e só nela
    return bool(r.get('aberto') and (r.get('vazio') or r.get('aberta') or r.get('fim') or t and t['k'] == 'posto' and t.get('aberta')))
def _guardada(E, b, g):
    """o porquê de a boca não deixar passar este grupo, ou None"""
    if b.get('guarda') == 'posto': return None if _posto_livre(E) else _so_la('guarda')['posto']
    if b.get('guarda') == 'fiel':
        r = _chefe(E, 'fiel')
        if not r or r.get('estado') != 'vivo': return None
        return _so_la('guarda')['fiel'] if any(it.get('dono') in g and it.get('uso') and it.get('tipo') == 'arma' for it in E['itens']['itens'].values()) else None
    return None
def _chefe(E, k):
    """o registro do chefe com nome (área 3), ou None"""
    import estado
    f = getattr(estado.da_etapa('chefes'), 'reg', None); r = f(E, k) if f else None; return r if isinstance(r, dict) else None
def _contrapeso(E): import estado; import tabelas_terras as TT; return estado.sorte_fixa(E, f'terras|contrapeso|{_hoje(E)}').random() < 1 / TT.PASSO['vem']
def _longe(E, l): v = E['lugares'][l].get('longe'); return v if isinstance(v, int) and v >= 1 else 1
def _anda(E, mid, k, casa):
    """(blocos, o povoado) de quem sai pela boca k, sendo `casa` o lugar de onde o grupo saiu de casa"""
    if k == 'a':
        MS = _MS(); V = _vilas(E, mid); return MS._longe(E, mid), casa if casa in V or not V else V[0]
    b = _b(E, mid, k); de = b['de']; n = b.get('blocos', 0)
    if _povoado(E, de): return n, de
    V = sorted(v for v in E['lugares'][de].get('vizinhos') or [] if v in E['lugares'] and _povoado(E, v)); return n + _longe(E, de), casa if casa in V or not V else V[0]
def _nicho_ef(E, mid, k):
    """a boca que dá numa sala sem passagem: de dentro, a parede falsa se vê, e abre"""
    s = boca(E, mid, k); Ls = E['lugares']
    if (Ls[s].get('vizinhos') or []): return []
    o = next((x for n in Ls[mid]['niveis'] for x in n['salas'] if any(y.get('para') == s for y in Ls[x].get('segredos') or [])), None)
    return [['lugar', o, 'segredos', 'poe', [y for y in Ls[o]['segredos'] if y.get('para') != s]], ['lugar', o, 'vizinhos', 'poe', list(Ls[o].get('vizinhos') or []) + [s]], ['lugar', s, 'vizinhos', 'poe', [o]]] if o else []
def soterrada(E, mid, sid):
    """'há pedra onde havia escada', se o nível desta sala foi soterrado; senão None"""
    return 'há pedra onde havia escada: por ali não se desce mais' if (E['lugares'].get(sid) or {}).get('nivel') in (E['lugares'][mid].get('soterra') or ()) else None
def _usa_ef(E, pid, mid, k):
    b = _b(E, mid, k); return ([] if b.get('aberta') else [['lugar', mid, f'bocas.{k}', 'poe', dict(b, aberta=1)]]) + boca_ef(E, pid, mid, k) + (caderno.aprende(E, pid, _pag(mid, x[0]), x[1]) if (x := _so_la('descobre').get((mid, k))) else [])


def desce_pela(E, pid, mid, k, com=()):
    """(masmorra.descer com boca=K) dict(sala, n, ef), ou recusa. A recusa nunca conta que a boca existe"""
    if not Z.vale(E): _nao(f'"{k}": aqui só se desce pela entrada')
    if mid not in E['lugares'] or (E['lugares'][mid].get('tipo') != 'masmorra'): _nao('diga a masmorra e a boca: `masmorra.py descer MASMORRA boca=K`')
    b = _b(E, mid, k); aqui = _p(E, pid)['lugar']
    if not b or not sabe_boca(E, pid, mid, k): _nao(f'você não conhece boca "{k}" {_de(E, mid)}')
    de = b['de']
    if aqui != de and aqui not in (E['lugares'][de].get('vizinhos') or []) or E['lugares'][de].get('tipo') != 'ermo' and aqui != de: _nao(f"{b['nome']} fica {_em(E, de)}: é de lá que se entra por ela")
    if b.get('tapada'): _nao(f"{b['nome']} está tapada (`terras.py tapa {mid} {k} tira=1`, 1 bloco, desfaz)")
    if (x := soterrada(E, mid, b['sala'])): _nao(x)
    if (x := _guardada(E, b, [pid] + list(com))): _nao(_cap(x))
    if b.get('regra') == 'passo' and not _contrapeso(E): _nao('o corredor dá em pedra: só passa quem encontra peso igual vindo de lá, e hoje não vem ninguém')
    return dict(sala=b['sala'], n=_anda(E, mid, k, aqui)[0], ef=_nicho_ef(E, mid, k) + _usa_ef(E, pid, mid, k), nome=b['nome'])
def _de(E, l): import estado; return estado.de(E, l)
def _em(E, l): import estado; return estado.em(E, l)


def saida(E, pid, d):
    """(masmorra.sair) por onde se sai da sala em que o grupo está, se não é pelo caminho de sempre: dict(k, n, para, muda, nome) ou None"""
    if not Z.vale(E): return None
    mid = d['masmorra']; k = boca_da_sala(E, d['sala']); veio = d.get('boca') or 'a'
    if k is None: return None
    if k == 'a':
        if veio == 'a' or mid in _MS().masmorras(E, d['casa']): return None
        n, para = _anda(E, mid, 'a', d['casa']); return dict(k='a', n=n, para=para, muda=para != d['casa'], nome='a entrada', ef=[])
    b = _b(E, mid, k)
    if k != veio and (not sabe_boca(E, pid, mid, k) or b.get('tapada') or _guardada(E, b, _MS()._grupo(E, pid, d)) or b.get('regra') == 'passo' and not _contrapeso(E)): return None
    n, para = _anda(E, mid, k, d['casa']); return dict(k=k, n=n, para=para, muda=para != d['casa'], nome=b['nome'], ef=_usa_ef(E, pid, mid, k))
def sai_ef(E, pid, d, S):
    """os efeitos de quem aparece noutro lugar (com o que a boca ensina)"""
    ef = list(S['ef'])
    if not S['muda']: return ef
    criou = __import__('porta').criou(E, pid)
    for q in _MS()._grupo(E, pid, d):
        ef.append(['pessoa', q, 'lugar', 'poe', S['para']])
        if q != pid and q in criou: lg = (_p(E, q).get('marca') or {}).get('longe') or _p(E, q)['lugar']; ef.append(['pessoa', q, 'marca.longe', 'poe', None if lg == S['para'] else lg])
    return ef


def procurou(E, pid, q, sid, testa):
    """(masmorra.procurar) o que esta parte põe na procura: a boca que se esconde como passagem (um dado) e a coisa que só o olho certo vê (nenhum). (efeitos, [o que achou])"""
    if not Z.vale(E): return [], []
    mid = (E['lugares'].get(sid) or {}).get('masmorra'); ef = []; L = []
    for k, b in sorted((E['lugares'][mid].get('bocas') or {}).items()):
        if b.get('sala') != sid or not _passo_ha(E, b) or sabe_boca(E, pid, mid, k) or b.get('guarda') == 'posto': continue
        r = testa(T.BOCA['cat']); ef += list(r.get('efeitos') or [])
        if r['passou']: ef += boca_ef(E, pid, mid, k); L.append(f"{b['nome']}, que dá para fora, {_em(E, b['de'])}")
    g = _MS()._grupo(E, pid, _MS().descida(_p(E, pid)))
    for k, c in Z.segredo('COISAS').items():
        if c['sala'] != sid or not c['olho'] or Z.oc(E, 'coisa/' + k) or not any(tem_olho(E, x, o) for x in g for o in c['olho']): continue
        t = _t(E, pid); t.setdefault('coisas', []).append(k); ef += _t_ef(pid, t) + [Z.oc_ef('coisa/' + k, pid)]; L.append(c['nome'])
    return ef, L


def _falada_ef(E, mid, k): b = _b(E, mid, k); return [] if not b or b.get('falada') else [['lugar', mid, f'bocas.{k}', 'poe', dict(b, falada=_hoje(E))]]
def _gasta_bem(E, g, sala, bem, n):
    """n de um bem, da carga da companhia e depois do que há ali; None se não chega"""
    ef = []; falta = n
    for q in g:
        x = min(falta, int((_p(E, q).get('carga') or {}).get(bem, 0)))
        if x > 0: ef.append(['pessoa', q, f'carga.{bem}', 'soma', -x]); falta -= x
    x = min(falta, int((E['lugares'].get(sala) or {}).get('estoque', {}).get(bem, 0))) if falta else 0
    if x > 0: ef.append(['estoque', sala, bem, 'soma', -x]); falta -= x
    return ef if falta <= 0 else None


def tapa(E, pid, pos, op):
    """tapa (ou destapa, tira=1) uma boca, de dentro ou de fora"""
    import estado, ato
    if len(pos) < 2: _nao('`terras.py tapa MASMORRA K` (tira=1 desfaz)')
    mid = _mid(E, pid, ' '.join(pos[:-1])); k = pos[-1]; b = _b(E, mid, k); MS = _MS(); d = MS.descida(_p(E, pid)); tira = op.get('tira') not in (None, '0'); C = T.BOCA['tapa']
    if not b or not sabe_boca(E, pid, mid, k): _nao(f'você não conhece boca "{k}" {_de(E, mid)}')
    aqui = _p(E, pid)['lugar']; perto = d['sala'] == b['sala'] and d['fase'] == 'anda' if d else aqui == b['de'] or aqui in (E['lugares'][b['de']].get('vizinhos') or [])
    if not perto: _nao(f"tapa-se {b['nome']} {_em(E, b['de'])}, ou de dentro, da sala onde ela dá")
    if bool(b.get('tapada')) != tira: _nao('ela já está ' + ('aberta' if tira else 'tapada'))
    g = MS._grupo(E, pid, d) if d else [pid]; gasta = [] if tira else next((x for bem, n in C['bens'] if estado.bem_do_mundo(E, bem) for x in [_gasta_bem(E, g, d['sala'] if d else aqui, bem, n)] if x is not None), None)
    if gasta is None: _nao('para tapar: ' + ' ou '.join(f'{n} de {estado.nome_bem(bem)}' for bem, n in C['bens'] if estado.bem_do_mundo(E, bem)))
    ef = gasta + [['lugar', mid, f'bocas.{k}', 'poe', {a: v for a, v in dict(b, tapada=None if tira else 1).items() if v is not None}]]; txt = f"{_nm(E, pid)} {'destapa' if tira else 'tapa'} uma boca {_de(E, mid)}"; L = [f"{_cap(b['nome'])} está {'aberta de novo' if tira else 'tapada: por ela não passa rival, bando nem o que vagueia'} ({_s(C['blocos'], 'bloco')})."]
    if d: MS._soma_lances(E, pid, MS.K.LANCES_BLOCO * C['blocos'], mais=ef, texto=txt); R = MS._fecha_blocos(E, pid, L); return R['texto'] if R else '\n'.join(L)
    ato.passa(E, pid, C['blocos'], 'trabalhar', esforco='leve', texto=txt, mais=lambda i: ef if i == 0 else [], para=False); return L[0]


# ==================== 3. OS FINS ====================
def _fins(mid): return {k: {**T.FORMA_FIM, **f} for k, f in (Z.segredo('FINS').get(mid) or {}).items()}
def fim_de(E, mid): f = (E['lugares'].get(mid) or {}).get('fim'); return f if isinstance(f, dict) else None
def _limpou_outro(E, mid): lp = E['lugares'][mid].get('limpa'); return isinstance(lp, dict) and not any((E['gente'].get(q) or {}).get('jogador') or q == __import__('estado').eu(E) for q in lp.get('quem') or [])
def _morto(E, mid, K):
    """este fim não se faz mais (feito, a masmorra fechada, o rival chegou antes, o chefe de outra área não existe)"""
    f = _fins(mid)[K]; m = E['lugares'][mid]
    return K in (m.get('feitos') or []) or bool(f['acaba'] and fim_de(E, mid)) or bool(f['rival'] and _limpou_outro(E, mid)) or bool(f['chefe'] and not _chefe(E, f['chefe'].split(':')[0])) or bool(f['pede'].get('vivo') and (_chefe(E, f['pede']['vivo']) or {}).get('estado') != 'vivo')
def _custo(E, pid, mid, K):
    c = dict(_fins(mid)[K]['custo'])
    pg, n = _so_la('meio_soldo')
    if c.get('prata') and caderno.sabe(_p(E, pid), pg): c['prata'] = min(c['prata'], n)
    return c
def _presentes(E, pid):
    d = _MS().descida(_p(E, pid))
    if d: return _MS()._grupo(E, pid, d)
    import estado; l = _p(E, pid)['lugar']; return [q for q, y in E['gente'].items() if isinstance(y, dict) and y.get('estado') == 'vivo' and y.get('lugar') == l and not (q != pid and estado.fora(E, q))]
def _acha_gente(E, g, alvo):
    """quem, dos presentes, serve a um dos `a|b` do pedido"""
    for a in alvo.split('|'):
        for q in g:
            if a in T.OLHO and tem_olho(E, q, a) or q == a or a.startswith('casa ') and _p(E, q).get('casa') == 'c_' + a[5:] or _p(E, q).get('papel') == a: return q
    return None
def _gente_diz(E, a): return ' ou '.join(T.OLHO[x]['quem'] if x in T.OLHO else 'alguém da casa ' + x[5:].split('_')[0].capitalize() if x.startswith('casa ') else _nm(E, x) if x in E['gente'] else 'uma pessoa que ainda não se conhece' if x in _so_la('longe') else x for x in a.split('|'))
def _ficam(E, pid, g): import gente; return [q for q in g if q != pid and gente.afeto(E, q, pid)[0] >= T.FICA]
def _falta(E, pid, mid, K, op, lugar=False):
    """o que falta para este fim: [frase]. `lugar`: também onde ele tem de estar"""
    import estado
    f = _fins(mid)[K]; P = f['pede']; p = _p(E, pid); L = []; MS = _MS(); d = MS.descida(p); g = _presentes(E, pid); sala = d['sala'] if d else p['lugar']
    if (n := max(P.get('marcas') or 0, _abre_com(mid) if P.get('certo') and not _conclusao(E, pid, mid) else 0)) and lidas(E, pid, mid) < n: L.append(f"ler mais ({_d(lidas(E, pid, mid))} de {n} marcas)")
    if P.get('certo') and not _conclusao(E, pid, mid): L.append('ter uma conclusão sobre o que houve ali')
    if (a := P.get('gente')):
        if a == 'quem aceite ficar': L += [] if _ficam(E, pid, g) else [f'alguém da companhia que aceite ficar (afeto {T.FICA} ou mais)']
        elif not _acha_gente(E, g, a): L.append(_gente_diz(E, a) + ', ali')
    if (c := P.get('coisa')):
        b, n = c
        if b in Z.segredo('COISAS'): L += [] if b in (_t(E, pid).get('coisas') or []) else ['uma coisa que está lá dentro']
        elif _gasta_bem(E, g, sala, b, n) is None: L.append(f'{n} de {estado.nome_bem(b)}')
    if P.get('pagina') and not caderno.sabe(p, P['pagina']): L.append('saber uma coisa que ainda não sabe')
    if P.get('hora') and (E['relogio']['bloco'] in Z.ESC) != (P['hora'] == 'noite'): L.append('ser ' + P['hora'])
    if P.get('fim') == 'limpa' and not E['lugares'][mid].get('limpa'): L.append('a masmorra estar limpa')
    if (n := P.get('fama')) and (p.get('fama') or 0) < n: L.append(f'{n} de fama')
    if f['chefe'] and (_chefe(E, f['chefe'].split(':')[0]) or {}).get('estado') not in ('curado', 'aliado'): L.append('o que mora ali estar em paz com você (curado)')
    for b, n in _custo(E, pid, mid, K).items():
        if b == 'prata': L += [] if p.get('moedas', 0) >= n else [f'{n} de prata']
        elif b != 'blocos' and _gasta_bem(E, g, sala, b, n) is None: L.append(f'{n} de {estado.nome_bem(b)}')
    if lugar and not _no_lugar(E, pid, mid, f): L.insert(0, 'estar ' + _onde_diz(E, mid, f))
    return L
def _sala_do_fim(E, mid, f):
    if f['sala']: return f"{mid}_{f['sala']}"
    if f['onde']: return None
    r = _chefe(E, f['chefe'].split(':')[0]) if f['chefe'] else None
    return r['lugar'] if r and r.get('lugar') in E['lugares'] else next((s for n in reversed(E['lugares'][mid]['niveis']) for s in n['salas'] if isinstance(E['lugares'][s].get('chefe'), dict)), None)
def _no_lugar(E, pid, mid, f):
    import estado
    d = _MS().descida(_p(E, pid)); s = _sala_do_fim(E, mid, f)
    e = d['fase'] == 'encontro' and any(v[0] == 'limpa' for v in f['faz']) and not (d.get('encontro') or {}).get('dragao') if d else False      # o que deixa em paz quem mora ali faz-se diante deles, antes do primeiro golpe
    return bool(d and d['sala'] == s and (d['fase'] == 'anda' or e)) if s else not d and _p(E, pid)['lugar'] in f['onde'].split('|') and not estado.fora(E, pid)
def _onde_diz(E, mid, f): s = _sala_do_fim(E, mid, f); return _em(E, s) if s else ' ou '.join(_em(E, x) for x in f['onde'].split('|') if x in E['lugares'])
def _custo_diz(E, pid, mid, K):
    import estado
    f = _fins(mid)[K]; c = [f'{n} de {estado.nome_bem(b)}' if b not in ('prata', 'blocos') else f'{n} de prata' if b == 'prata' else _s(n, 'bloco') for b, n in _custo(E, pid, mid, K).items()]; P = f['pede'].get('coisa')
    if P: c.append(Z.segredo('COISAS')[P[0]]['nome'] if P[0] in Z.segredo('COISAS') else f'{P[1]} de {estado.nome_bem(P[0])}')
    if f['pede'].get('gente') == 'quem aceite ficar': c.append('uma pessoa sua, que fica lá')
    return 'custa ' + Z._e(c) if c else 'não gasta nada'


def fins(E, pid, pos, op):
    """os outros jeitos de acabar com a masmorra que ele tem como fazer; o que lhe falta uma coisa só diz o nome e a falta; o resto é '?'"""
    mid = _mid(E, pid, ' '.join(pos) or None); m = E['lugares'][mid]; L = [f"{T.PUBLICO[mid]['curto']}: {T.PUBLICO[mid]['diz']}."]; vela = 0; f0 = fim_de(E, mid)
    if f0: L.append(f"Acabou assim, no Dia {f0['dia']}: {_fins(mid)[f0['k']]['nome']}." if f0['k'] in _fins(mid) else 'Já acabou.')
    if not leu_alguma(E, pid, mid): return '\n'.join(L + ['Limpar, sempre dá. De resto, só quem lê o que ficou nas paredes sabe se há outro jeito.'])
    for K, f in _fins(mid).items():
        if _morto(E, mid, K): continue
        x = _falta(E, pid, mid, K, op)
        if not x: L.append(f"{K}) {_cap(f['nome'])}, {_onde_diz(E, mid, f)} ({_custo_diz(E, pid, mid, K)}): `terras.py fim {mid} {K}`" + ('. Fecha a masmorra.' if f['acaba'] else '.'))
        elif len(x) == 1 and 'em paz' not in x[0]: L.append(f"{_cap(f['nome'])}: falta {x[0]}.")
        else: vela = 1
    return '\n'.join(L + (['? Um outro jeito de acabar com isto.'] if vela else []) + _conta_diz(E, pid, mid))


def fim(E, pid, pos, op):
    """faz um fim: confere o que pede e o que custa, gasta, e faz os verbos na ordem escrita, num evento só"""
    import estado, ato
    if len(pos) < 2: _nao('`terras.py fim MASMORRA QUAL [com=PESSOA] [nome="..."]` (`terras.py fins MASMORRA` diz quais)')
    mid = _mid(E, pid, ' '.join(pos[:-1])); K = pos[-1]; F = _fins(mid); MS = _MS(); p = _p(E, pid); d = MS.descida(p)
    if K not in F or _morto(E, mid, K) or len(x := _falta(E, pid, mid, K, op)) > 1: _nao(f'"{K}" não é coisa que você saiba fazer ali (`terras.py fins {mid}`)')
    f = F[K]; P = f['pede']
    if x or not _no_lugar(E, pid, mid, f): _nao(f"{_cap(f['nome'])}: falta {Z._e(_falta(E, pid, mid, K, op, True))}")
    estado.sem_luta(E); g = _presentes(E, pid) if not d else MS._grupo(E, pid, d); sala = d['sala'] if d else p['lugar']; ef = []; L = []; fica = None
    if P.get('nome'):
        n = (op.get('nome') or '').strip()
        if not n: _nao('que nome se diz em voz alta? O de um morto que você saiba: `nome="..."`')
        if not any(_sem(n) in _sem(y.get('nome', '')) for y in E['gente'].values() if isinstance(y, dict) and y.get('estado') == 'morto') and not any(_sem(n) in _sem(v.get('t') or '') for v in caderno._livro(p).values()): _nao(f'você não sabe de morto nenhum com o nome de "{n}"')
        L.append(f'"{_cap(n)}." O nome fica lá dentro, junto.')
    if P.get('gente') == 'quem aceite ficar':
        fica = op.get('com'); Q = _ficam(E, pid, g)
        if fica not in Q: _nao('quem fica? Aceitam: ' + ', '.join(f'{_nm(E, q)} (`com={q}`)' for q in Q))
        if op.get('sim') in (None, '0'): _nao(f"{_nm(E, fica)} aceita ficar, vivo, e não volta com você. Se é isso: o mesmo comando com `sim=1`")
    if any(v[0] == 'soterra' for v in f['faz']) and op.get('sim') in (None, '0'):
        la = [y['nome'] for y in E['gente'].values() if isinstance(y, dict) and y.get('estado') == 'morto' and any(z in f['faz'] for z in [('soterra', (E['lugares'].get(y.get('lugar')) or {}).get('nivel'))]) and (E['lugares'].get(y.get('lugar')) or {}).get('masmorra') == mid]
        _nao('a pedra que cai não se tira: o que está embaixo fica lá para sempre' + (f", e com isso {Z._e(la)} e o que levava" if la else '') + '. Se é isso: o mesmo comando com `sim=1`')
    certo = not P.get('certo') or _certa(E, pid, mid)
    if (c := P.get('coisa')):
        if c[0] in Z.segredo('COISAS'): t = _t(E, pid); t['coisas'] = [z for z in t.get('coisas') or [] if z != c[0]]; ef += _t_ef(pid, t)
        else: ef += _gasta_bem(E, g, sala, *c)
    C = _custo(E, pid, mid, K); bl = C.pop('blocos', 0)
    for b, n in C.items():
        if b == 'prata': ef += [['pessoa', pid, 'moedas', 'soma', -n], ['estoque', (_vilas(E, mid) or [p['lugar']])[0], 'prata', 'soma', n]]
        else: ef += _gasta_bem(E, g, sala, b, n)
    VS = list(f['faz']) if certo else []
    if certo:
        m = E['lugares'][mid]; ef.append(['lugar', mid, 'fim', 'poe', dict(k=K, dia=_hoje(E), quem=[q for q in g if q in (pid,) or d])] if f['acaba'] else ['lugar', mid, 'feitos', 'poe', list(m.get('feitos') or []) + [K]])
        ef += verbos(E, pid, VS, mid, onde=sala, ja=ef)
        for dias, txt, vs in f['volta']: ef += volta_ef(E, dias, txt, vs, pid, mid, sala if not d else None)
        if fica: ef += [['pessoa', fica, 'marca.masmorra', 'poe', None], ['pessoa', fica, 'marca.some', 'poe', dict(onde=sala, terras=K)]]
    txt = f"{p['nome']}, {_em(E, sala)}: {f['nome']}"; L.insert(0, _cap(f['nome']) + '.')
    if d:
        d2 = _copia(d); d2['lances'] = d2.get('lances', 0) + (f['lances'] or 1) + bl * MS.K.LANCES_BLOCO
        if fica and certo:
            for a in ('com', 'ordem', 'treino'): d2[a] = [q for q in d2.get(a) or [] if q != fica]
            if (d2.get('luz') or {}).get('quem') == fica: d2['luz'] = dict(tipo=None, quem=None)
        if certo and d2['fase'] == 'encontro': d2.update(fase='anda', encontro=None)
        estado.aplica(E, MS.EVENTO, [['pessoa', pid, 'marca.masmorra', 'poe', d2]] + ef, onde=sala, quem=g, texto=txt)
    else: ato.passa(E, pid, max(1, bl), 'esperar', texto=txt, mais=lambda i: ef if i == 0 else [], para=False)
    L += _fez_diz(E, mid, VS, fica) if certo else ['Nada acontece. O que se pôs, ficou posto.']
    vence(E, ja=True)
    if d and MS.descida(_p(E, pid))['fase'] == 'encontro': return '\n'.join(L + list(MS.le_encontro(E, pid)))
    if d: R = MS._fecha_blocos(E, pid, L); return R['texto'] if R else '\n'.join(L)
    return '\n'.join(L)
def _fez_diz(E, mid, VS, fica):
    n = _lug(E, mid); K = {v[0] for v in VS}; L = []
    if 'limpa' in K: L.append(f'{_cap(n)} está em paz: o que ainda morava ali senta, foge ou se cala.')
    if 'soterra' in K: L.append('A pedra desce inteira. Onde havia escada, há pedra.')
    if 'abrigo' in K: L.append('Há ali, agora, onde dormir sem que nada venha.')
    if 'dorme' in K: L.append(_cap(_so_la('apaga')[4]) + '.')
    if fica: L.append(f'{_nm(E, fica)} fica.')
    return L or ['Feito. O resto se vê com o tempo.']


# ---------- os verbos ----------
def _seletor(E, s, q=None, r=None):
    """a gente que um seletor acha: `casa X`, `papel P em L`, um id, '{q}' (quem veio à porta)"""
    s = {'{q}': q, '{r}': r}.get(s, s)
    if not isinstance(s, str): return []
    if s in E['gente']: return [s]
    viv = [(k, y) for k, y in sorted(E['gente'].items()) if isinstance(y, dict) and y.get('estado') == 'vivo' and not y.get('jogador')]
    if s.startswith('casa '): return [k for k, y in viv if y.get('casa') == 'c_' + s[5:]]
    if s.startswith('papel '): pa, _, l = s[6:].partition(' em '); return [k for k, y in viv if y.get('papel') == pa and y.get('lugar') == l]
    return []
def _veio_com(E, mat): return next((l for l, x in sorted(E['lugares'].items()) if isinstance(x, dict) and ((x.get('veios') or {}).get(mat) or 0) >= 1), None)


def verbos(E, pid, VS, mid=None, onde=None, ja=(), q=None, r=None):
    """os verbos escritos numa tabela, feitos em efeitos do gravador (o que não cabe neste mundo fica de fora). A frente e a porta andam por evento próprio: entram na volta de hoje"""
    import estado, dons, gente, noticias, regiao
    ef = []; Ls = E['lugares']; viva = _vivo(E, pid); soma = {}; onde = onde if onde in Ls else (_vilas(E, mid) or [None])[0] if mid else None
    def poe(l, campo, tem, n, lo=0, hi=None):
        a = tem + soma.get((l, campo), 0); b = max(lo, a + n) if hi is None else min(hi, max(lo, a + n))
        if b != a: ef.append(['lugar', l, campo, 'soma', b - a]); soma[l, campo] = soma.get((l, campo), 0) + b - a
    for v in VS:
        c, a = v[0], list(v[1:])
        if c == 'limpa' and mid in Ls:
            m = Ls[mid]; ch = next((Ls[s]['chefe']['qual'] for n in reversed(m['niveis']) for s in n['salas'] if isinstance(Ls[s].get('chefe'), dict)), '')
            if not m.get('limpa'): ef.append(['lugar', mid, 'limpa', 'poe', dict(dia=_hoje(E), quem=[k for k in _presentes(E, pid)] if _MS().descida(_p(E, pid)) else [pid], chefe=ch)])
            for n in m['niveis']:
                for s in n['salas']:
                    ef += [['lugar', s, f'bichos.{e}', 'soma', -x] for e, x in (Ls[s].get('bichos') or {}).items() if x]
                    if isinstance(Ls[s].get('chefe'), dict) and Ls[s]['chefe'].get('vivo'): ef.append(['lugar', s, 'chefe', 'poe', dict(Ls[s]['chefe'], vivo=False)])
        elif c in ('frente', 'porta'): ef += volta_ef(E, 0, '', [v], pid, mid, onde)
        elif c == 'bem' and viva:
            b, n = a; tem = (_p(E, pid).get('carga') or {}).get(b, 0)
            if n < 0: n = -min(-n, tem)
            elif not estado.bem_do_mundo(E, b) or b not in __import__('tabelas_mundo').BENS and ':' not in b:
                l = _veio_com(E, b); n = min(n, int(Ls[l]['veios'][b])) if l else 0
                if n: ef.append(['lugar', l, f'veios.{b}', 'soma', -n])
            if n and estado.bem_do_mundo(E, b): ef.append(['pessoa', pid, f'carga.{b}', 'soma', n])
        elif c == 'rastro': f = getattr(Z, 'rastro_ef', None); ef += list(f(E, a[0]) or []) if f else []
        elif c == 'vagantes' and mid in Ls and (a[1] < 0 or estado.especie(a[0])): poe(mid, f'vagantes.{a[0]}', (Ls[mid].get('vagantes') or {}).get(a[0], 0), a[1])
        elif c == 'bichos' and a[0] in Ls and a[1] in (Ls[a[0]].get('bichos') or {}):
            l, e, n = a
            for campo in ('bichos', 'teto'):
                if e in (Ls[l].get(campo) or {}): poe(l, f'{campo}.{e}', Ls[l][campo][e], n)
        elif c == 'perigo' and a[0] in Ls and Ls[a[0]].get('perigo') is not None: x = max(1, min(3, Ls[a[0]]['perigo'] + a[1])); ef += [['lugar', a[0], 'perigo', 'poe', x]] if x != Ls[a[0]]['perigo'] else []
        elif c == 'produz' and a[1] in ((Ls.get(a[0]) or {}).get('produz') or {}): ef.append(['lugar', a[0], f'produz.{a[1]}', 'poe', round(Ls[a[0]]['produz'][a[1]] * a[2], 4)])
        elif c == 'pop' and (Ls.get(a[0]) or {}).get('pop'):
            l = Ls[a[0]]; n = max(1 - l['pop'], a[1]); ef += [['lugar', a[0], 'pop', 'soma', n]] + [['lugar', a[0], f'produz.{b}', 'poe', x] for b, x in regiao._escala_produz(l, (l['pop'] + n) / l['pop'])]
        elif c == 'fama' and viva: ef += dons.fama(E, pid, a[0]) if a[0] > 0 else _perde_fama(E, pid, -a[0])
        elif c == 'lembra' and viva:
            for k in _seletor(E, a[0], q, r): ef += gente.lembra(E, k, pid, 'fez o certo pelo que é meu' if a[1] > 0 else 'mexeu no que era meu', a[1])
        elif c == 'boca' and mid in Ls and _b(E, mid, a[0]):
            b = {k: x for k, x in _b(E, mid, a[0]).items() if k not in ('tapada', 'guarda') or k == 'guarda' and a[1] == 'tapa'}; ef.append(['lugar', mid, f'bocas.{a[0]}', 'poe', dict(b, tapada=1) if a[1] == 'tapa' else dict(b, aberta=1)]); ef += boca_ef(E, pid, mid, a[0]) if a[1] == 'abre' and viva else []
        elif c == 'soterra' and mid in Ls: ef.append(['lugar', mid, 'soterra', 'poe', sorted(set(Ls[mid].get('soterra') or []) | {a[0]})])
        elif c == 'dorme':
            dr = (Ls.get(a[0]) or {}).get('dragao'); h = _hoje(E)
            if isinstance(dr, dict) and isinstance(dr.get('dorme_ate'), int) and dr['dorme_ate'] > h: ef.append(['lugar', a[0], 'dragao', 'poe', dict(dr, dorme_ate=max(h + 1, dr['dorme_ate'] + a[1]))])
        elif c == 'abrigo' and mid: s = a[0] if isinstance(a[0], str) else f'{mid}_{a[0]}'; ef += [['lugar', s, 'abrigo', 'poe', True]] if s in Ls and not Ls[s].get('abrigo') else []
        elif c == 'noticia' and onde: o = onde if _povoado(E, onde) else (_vilas(E, mid) or [onde])[0] if mid else onde; ef += noticias.nova(E, o, a[0], a[1], ('terras',), ja=list(ja) + ef)
        elif c == 'pagina' and viva: ef += _pagina_ef(E, pid, a[0], _cap(a[1])); _nota(E, Z.segredo('VIGIA')['como']) if a[0] == Z.segredo('VIGIA')['pagina'] else None
        # os de dentro desta parte (não vão a tabela de fim): a prata paga à porta, o papel, o bando que usa o caminho, a farpa
        elif c == 'paga': n = int(a[0]); o = onde if onde in Ls and _povoado(E, onde) else _p(E, pid)['lugar']; ef += [['pessoa', pid, 'moedas', 'soma', -n], ['estoque', o, 'prata', 'soma', n]]
        elif c == 'papel' and viva: t = _t(E, pid); t['papel'] = min(T.PAPEL['max'], t.get('papel', 0) + a[0]); ef += _t_ef(pid, t)
        elif c == 'bando' and a[0] in Ls: import tabelas_regiao as TR; poe(a[0], 'bando', Ls[a[0]].get('bando', 0), a[1], hi=max(TR.BANDO_TETO, Ls[a[0]].get('bando', 0)))
        elif c == 'farpa': ef += _farpa(E, a[0], list(ja) + ef)
    return ef


def volta_ef(E, dias, texto, VS, pid=None, mid=None, onde=None):
    """o que volta daqui a tantos dias: o texto (o que se ouve dizer) e os verbos"""
    r = dict(d=_hoje(E) + dias, t=texto, v=[list(v) for v in VS], p=pid, m=mid, o=onde); r = {k: v for k, v in r.items() if v not in (None, '', [])}
    return [Z.oc_ef('volta/%08x' % zlib.crc32(json.dumps(r, sort_keys=True, ensure_ascii=False).encode()), r)]
def _voltas(E): return sorted(((v['d'], k, v) for k, v in Z._oc(E).items() if k.startswith('terras/volta/') and isinstance(v, dict)), key=lambda x: x[:2])
def vence(E, ja=False):
    """cobra as voltas que venceram: um evento cada; a frente e a porta, depois dele"""
    for d, k, r in _voltas(E):
        if d > _hoje(E): break
        pid = r.get('p'); mid = r.get('m'); VS = r.get('v') or []; pos = [v for v in VS if v[0] in ('frente', 'porta')]; onde = r.get('o') or (_vilas(E, mid) or [None])[0] if mid else r.get('o')
        ef = [['mundo', 'oculto', k, 'poe', None]] + (verbos(E, pid, [v for v in VS if v not in pos], mid, onde) if pid in E['gente'] else [])
        _ap(E, ef, _cap(r['t']) if r.get('t') else '(segredo do Mestre) isto volta', onde=onde, quem=[pid])
        if r.get('t') and _jogador(E, pid): _nota(E, f"{T.PUBLICO[mid]['curto'] if mid in T.PUBLICO else 'Corre'}: {r['t']}.")
        for v in pos: _frente(E, mid, v[1], v[2]) if v[0] == 'frente' else _porta(E, pid, v[1], v[3], mid, onde)


def _frente(E, mid, alvo, que):
    import frentes
    A = frentes.ativas(E); f = next((k for k, x in sorted(A.items()) if str(x.get('dono')).partition(':')[2] in ([alvo] + [s for n in (E['lugares'].get(alvo) or {}).get('niveis') or [] for s in n['salas']]) or x.get('alvo') == alvo), None) or next((k for k, x in sorted(A.items()) if x.get('molde') == alvo), None)
    if f: {'recua': frentes.recua, 'barra': frentes.barra, 'anda': frentes.passo}[que](E, f, f"o que se fez {_em(E, mid)}" if mid in E['lugares'] else 'o que se fez')


def _da_casa(E, x, vila):
    """quem responde pela casa: o senhor, o mais velho; sem ninguém vivo, um adulto dela aparece, uma vez só"""
    L = _seletor(E, 'casa ' + x); c = 'c_' + x
    if L: return next((k for k in L if _p(E, k).get('papel') == 'senhor'), max(L, key=lambda k: (_p(E, k).get('idade') or 30, k)))
    if c not in (E['mundo'].get('casas') or {}) or 'da_' + x in E['gente'] or vila not in E['lugares']: return None
    import estado, nomes, pessoas, talento
    rs = estado.sorte(E, f'terras|casa|{x}'); n = nomes.Nomes(rs, usados=[g['nome'] for g in E['gente'].values()]).gente('humano'); pid = 'da_' + x
    reg = talento.nasce(E, pid, dict(nome=n, nivel=2, atributos=pessoas.padrao(n, 2)['atributos'], lugar=vila, papel='lavrador', maestria={}, moedas=0, idade=rs.randint(25, 45), sobre='o nome que usa não é o da família'))
    reg['casa'] = c; _ap(E, [['pessoa', 'nasce', pid, reg]], f'{n} chega de fora, a perguntar pela {_lug(E, vila)} de antes', tipo='gera', onde=vila, quem=[pid]); return pid
def _porta(E, pid, quem, assunto, mid=None, onde=None, r=None):
    """alguém vem à porta dele (a caixa): prazo 14, e o padrão, que nada gasta e nada ganha, é deixar passar"""
    import caixa
    k, _, n = assunto.partition(' '); P = {**T.PORTAS, **Z.segredo('PORTAS_PASSADO')}.get(k); eu = Z.eu(E)
    if not P or not eu or pid != eu or E['gente'][eu].get('jogador') is None: return None
    vila = (_vilas(E, mid) or [_p(E, eu)['lugar']])[0] if mid else _p(E, eu)['lugar']; q = quem if quem in E['gente'] else _da_casa(E, quem[5:], vila) if quem.startswith('casa ') else None
    if quem in E['gente'] and not _vivo(E, quem): return None
    est = next((e for F in _fins(mid).values() for v in F['faz'] if v[0] == 'perigo' for e in [v[1]] if (E['lugares'].get(e) or {}).get('tipo') == 'estrada'), '') if mid else ''
    D = {'{n}': n, '{m}': _lug(E, mid) if mid else '', '{estrada}': est}
    def troca(x):
        if isinstance(x, str):
            for a, b in D.items(): x = x.replace(a, str(b))
        return x
    op = {l: troca(t) for l, (t, _) in P[1].items()}; op[T.PASSA[0]] = T.PASSA[1]
    ef = {l: verbos(E, pid, [tuple(troca(y) for y in v) for v in vs], mid, vila, q=q, r=r) for l, (_, vs) in P[1].items()}; ef[T.PASSA[0]] = []
    return caixa.nova(E, q or (_cap(quem) if not quem.startswith('casa ') else 'Um homem da casa'), troca(P[0]), _hoje(E) + T.PORTA_PRAZO, op, ef, T.PASSA[0], motivo=_cap(_lug(E, mid)) if mid else '')


# ==================== 4. O RISCO NA PAREDE, E A ORDEM NO BARRO ====================
def _risco_diz(E, r): return f'Riscado na pedra, Dia {r["dia"]}{", letra de " + _nm(E, r["de"]) if r["de"] in E["gente"] else ""}: "{r["t"]}"'
def risca(E, pid, pos, op):
    import estado
    MS = _MS(); p, d = MS._minha(E, pid, fases=('anda',)); estado.sem_luta(E); t = ' '.join(pos).strip().strip('"'); N = T.RISCO; s = d['sala']
    if not t: _nao('`terras.py risca "o que fica escrito"` (até 60 letras; falso=1, se é para enganar)')
    if len(t) > N['letras']: _nao(f"a pedra dá para {N['letras']} letras (essas são {len(t)})")
    if not MS._ve(E, pid, d, pid): _nao('no escuro não se risca')
    R = list(E['lugares'][s].get('riscos') or []) + [dict(de=pid, dia=_hoje(E), t=t, **({'f': 1} if op.get('falso') not in (None, '0') else {}))]
    MS._soma_lances(E, pid, N['lances'], mais=[['lugar', s, 'riscos', 'poe', R[-N['sala']:]]], texto=f"{p['nome']} risca a parede {_em(E, s)}"); L = [f'Fica na pedra: "{t}" ({_s(N["lances"], "lance")}). Quem passar, lê.']
    R = MS._fecha_blocos(E, pid, L); return R['texto'] if R else '\n'.join(L)
def risco_mais(E, mid):
    """o que o risco dele soma na chance de quem ele manda a esta masmorra (o que mente não soma)"""
    return T.RISCO['mais'] if Z.vale(E) and any(not r.get('f') and r.get('t') for n in (E['lugares'].get(mid) or {}).get('niveis') or [] for s in n['salas'] for r in E['lugares'][s].get('riscos') or []) else 0


def ordena(E, pid, pos, op):
    """diante do barro que anda: dizer a ordem que ele traz (passa) ou escrever outra por cima (segura)"""
    import estado
    MS = _MS(); p, d = MS._minha(E, pid, fases=('encontro',)); estado.sem_luta(E); e = d.get('encontro') or {}; mid = d['masmorra']; sid = d['sala']; N = T.BARRO; a = pos[0] if pos else ''; g = MS._grupo(E, pid, d)
    if a not in ('passa', 'segura'): _nao('`terras.py ordena passa` (dizer a ordem dele) ou `ordena segura` (escrever outra por cima)')
    if set(e.get('n') or {}) != {N['especie']} or e.get('chefe') or e.get('dragao'): _nao('só o barro que anda obedece a letra')
    if a == 'passa' and not caderno.sabe(p, _pag(mid, 'letra')): _nao('você não sabe a ordem que ele traz: a letra está em alguma parede daqui, para quem a lê')
    ef = []; L = []; cu = N[a if a == 'passa' else 'muda']; d2 = _copia(d); d2['lances'] = d2.get('lances', 0) + cu
    if a == 'segura' and not (caderno.sabe(p, _pag(mid, 'letra')) and any(tem_olho(E, q, 'forja') for q in g)):
        d2['encontro'] = dict(e, viu='eles', surpresa=None); MS._marca(E, pid, d2, f"{p['nome']} erra a letra no barro"); return f'Você erra a letra ({_s(cu, "lance")}). Ele acorda, e olha para vocês.\n' + '\n'.join(MS.le_encontro(E, pid))
    if a == 'segura':
        b = next((b for b in ('barro', 'pedra', 'metal:0') if estado.bem_do_mundo(E, b)), 'metal:0'); x = _gasta_bem(E, g, sid, b, 1)
        if x is None: _nao(f'para escrever por cima: 1 de {estado.nome_bem(b)}')
        ef += x + [['lugar', sid, f"bichos.{N['especie']}", 'soma', -(E['lugares'][sid].get('bichos') or {}).get(N['especie'], 0)]]; L.append(f'A ordem nova pega ({_s(cu, "lance")}): ele segura a parede, e não larga mais.')
    else: L.append(f'Você diz a frase, inteira ({_s(cu, "lance")}). Ele encosta na parede, e deixa passar.'); d2['largo'] = list(dict.fromkeys(list(d2.get('largo') or []) + [sid]))
    d2.update(fase='anda', encontro=None); MS._marca(E, pid, d2, f"{p['nome']} dá uma ordem ao barro {_em(E, sid)}", mais=ef)
    R = MS._fecha_blocos(E, pid, L); return R['texto'] if R else '\n'.join(L + MS._aqui(E, pid))


# ==================== 5. A FOLHA ====================
def _folhas(E, pid): return {a: f for a, f in ((_t(E, pid)).get('folhas') or {}).items() if isinstance(f, dict)}
def leva(E, pid, alvo, k):
    """o traço k da folha do lugar `alvo`, se esta pessoa o tem: na mão, na cabeça de quem a fez, ou dado por quem a desenhou. O traço errado volta com 'falso'"""
    f = (((_p(E, pid).get('marca') or {}).get('terras') or {}).get('folhas') or {}).get(alvo)
    if isinstance(f, dict) and k in f['tr']: x = f['tr'][k]; return dict(x, falso=None) if f.get('de') in (None, pid) else x
    if _jogador(E, pid): return None
    eu = Z.eu(E); f = (((_p(E, eu).get('marca') or {}).get('terras') or {}).get('folhas') or {}).get(alvo) if eu else None
    return f['tr'].get(k) if isinstance(f, dict) and (f.get('onde') == pid or pid in (f.get('com') or ())) else None
def menos(E, pid, alvo, n):
    """(catalogo.abre_picada, quando não há Picada) quantos blocos o caminho desenhado tira da ida: 1, e a ida nunca fica com menos de 1"""
    if n <= 1 or not Z.vale(E): return 0
    x = leva(E, pid, alvo, 'caminho'); return 0 if not x else -1 if x.get('falso') else 1


def _alvo(E, pid, x):
    if not x: _nao('de que lugar? (o id ou o nome)')
    if x in E['lugares'] and E['lugares'][x].get('tipo') != 'sala': return x
    L = [k for k, l in E['lugares'].items() if isinstance(l, dict) and l.get('tipo') != 'sala' and _sem(x) in (_sem(l.get('nome', '')), _sem(k))] or [k for k, l in E['lugares'].items() if isinstance(l, dict) and l.get('tipo') != 'sala' and _sem(x) in _sem(l.get('nome', ''))]
    return L[0] if len(L) == 1 else _nao(f'"{x}": que lugar é esse?' + (f" ({', '.join(L[:6])})" if L else ''))
def _foi(E, pid, a):
    """ele já esteve lá?"""
    m = _p(E, pid).get('marca') or {}; t = m.get('terras') or {}; l = E['lugares'][a]
    if l.get('tipo') == 'masmorra': return a in (m.get('desceu') or [])
    if l.get('tipo') == 'estrada': return a in (m.get('andou') or [])
    if l.get('tipo') == 'ermo': return a in (t.get('foi') or []) or any(k == f'lugar/{a}' or k.startswith(f'lugar/{a}@') for k in caderno._livro(_p(E, pid))) or (m.get('caca') or {}).get('ermo') == a
    import viagem; return a in viagem.conhecidos(E, pid)
def sabe_de(E, pid, a):
    """o que ele sabe pôr no papel deste lugar: {traço: dict(t, ...)}"""
    import estado
    l = E['lugares'][a]; p = _p(E, pid); foi = _foi(E, pid, a); R = {}; esp = lambda e: (estado.especie(e) or {}).get('plural') or (estado.especie(e) or {}).get('nome') or e
    if foi and l.get('tipo') in ('ermo', 'masmorra', 'estrada'): R['caminho'] = dict(t=f"por onde se vai, sem errar: {_s(_MS()._longe(E, a) if l['tipo'] == 'masmorra' else _longe(E, a), 'bloco')}")
    ks = [k for k in sorted(l.get('bocas') or {}) if caderno.sabe(p, _pag(a, f'boca-{k}'))]
    if ks: R['boca'] = dict(t='; '.join(f"{k}: {l['bocas'][k]['nome']}, {_em(E, l['bocas'][k]['de'])}" for k in ks), ks=ks)
    V = Z.parte('veios'); f = getattr(V, 'conhece', None); vs = [m for m in l.get('veios') or {} if f and f(E, pid, a, m)]
    if vs: R['veio'] = dict(t=', '.join(vs))
    gr = [k for k in Z.T_ if Z.lid(E, k) == a and Z.grau(E, pid, k)]
    if foi and l.get('tipo') == 'masmorra':
        mp = ((p.get('marca') or {}).get('mapa') or {}).get(a) or {}; n = len(mp.get('armadilhas') or []); R['perigo'] = dict(t=f"{_s(len(mp.get('salas') or []), 'sala')} vista{'s' if len(mp.get('salas') or []) != 1 else ''}, {_s(n, 'armadilha')}")
    elif foi and l.get('tipo') in ('ermo', 'estrada'): R['perigo'] = dict(t=f"perigo {l.get('perigo', 1)}" + (f"; anda ali: {', '.join(esp(e) for e, q in sorted((l.get('bichos') or {}).items(), key=lambda x: -x[1])[:2] if q >= 1)}" if any(q >= 1 for q in (l.get('bichos') or {}).values()) else '') + ''.join(f"; {Z.T_[k]['nome']}: {__import__('tabelas_terras').MEDE[k]}" for k in gr if Z.grau(E, pid, k) in ('visto', 'regra', 'senhor')))
    if a in ((p.get('marca') or {}).get('terras') or {}).get('dormiu', ()): R['abrigo'] = dict(t='onde se dorme com as costas na pedra')
    k = Z.segredo('GENTE').get(a)
    if k and Z.grau(E, pid, k) in ('visto', 'regra', 'senhor'): R['gente'] = dict(t='há gente que mora ali e não quer visita')
    dv = Z.segredo('DUVIDA').get(a)
    if dv and (caderno.sabe(p, dv[0]) if '/' in dv[0] else foi if dv[0] == 'ida' else Z.grau(E, pid, dv[0].split(':')[1]) in ('visto', 'regra', 'senhor')): R['duvida'] = dict(t=dv[1])
    return R
def _tr(k): return T.TRACO.get(k, {}).get('nome', k)          # o nome do traço na tela
def _chave_tr(x): return next((k for k in T.TRACO if x in (k, _tr(k))), x)          # o que ele escreveu, com acento ou sem
def _onde_folha(E, f): return {'carga': 'na bolsa', 'casa': f"guardada {_em(E, f['lid'])}" if f.get('lid') in E['lugares'] else 'em casa', 'cinza': 'queimada'}.get(f['onde']) or f"com {_nm(E, f['onde'])}"
def _na_mao(E, pid, a):
    f = _folhas(E, pid).get(a) or _nao(f'você não tem folha {_de(E, a)}')
    if f['onde'] == 'casa' and f.get('lid') != _p(E, pid)['lugar'] or f['onde'] not in ('carga', 'casa'): _nao(f'a folha {_de(E, a)} não está à mão ({_onde_folha(E, f)})')
    return f
def _poe_folha(E, pid, a, f, t=None): t = t or _t(E, pid); t.setdefault('folhas', {})[a] = f; t['folhas'] = {k: v for k, v in t['folhas'].items() if v}; return _t_ef(pid, t)
def _abriu_na_mesa(E, pid, a):
    """a folha aberta na mesa de uma taverna: uma vez por taverna, alguém pode ter olhado"""
    import estado
    l = _p(E, pid)['lugar']; t = _t(E, pid); f = (t.get('folhas') or {}).get(a)
    if not f or l in (f.get('viram') or []) or f.get('lid') == l or not any(_vivo(E, q) and y['lugar'] == l and y.get('papel') == 'taverneiro' for q, y in E['gente'].items()): return [], None
    f['viram'] = (f.get('viram') or []) + [l]; vaza = estado.sorte(E, f'terras|mostrada|{a}').random() < T.VAZA['mostrada']
    return _poe_folha(E, pid, a, f, t) + (vaza_ef(E, pid, a, f) if vaza else []), 'Há mais gente na taverna do que cadeiras, e a folha ficou aberta.'


def papel(E, pid, pos, op):
    import estado
    n = int(pos[0]) if pos and pos[0].isdigit() else 1; p = estado.presente(E, pid, 'comprar papel'); l = p['lugar']; P = T.PAPEL; t = _t(E, pid); tem = t.get('papel', 0)
    if not _povoado(E, l) or not any(_vivo(E, q) and y['lugar'] == l and y.get('papel') in P['quem'] for q, y in E['gente'].items()): _nao('aqui ninguém vende papel (o escriba, o taverneiro, o templo e o mago vendem)')
    if n < 1 or tem + n > P['max']: _nao(f"cabem {P['max']} folhas (você tem {tem})")
    if p['moedas'] < n * P['preco']: _nao(f"são {n * P['preco']} de prata")
    t['papel'] = tem + n; _ap(E, [['pessoa', pid, 'moedas', 'soma', -n * P['preco']], ['estoque', l, 'prata', 'soma', n * P['preco']]] + _t_ef(pid, t), f"{p['nome']} compra papel", tipo='compra', onde=l, quem=[pid]); return f"{_s(n, 'folha')} de papel por {n * P['preco']} de prata: você tem {tem + n}."


def desenha(E, pid, pos, op):
    """o que ele sabe de um lugar, posto no papel; o que ele deixa de fora, a folha também diz"""
    import estado, ato
    a = _alvo(E, pid, ' '.join(pos)); estado.sem_luta(E); R = sabe_de(E, pid, a); t = _t(E, pid); v = (t.get('folhas') or {}).get(a) or {}; sem, falso = ([_chave_tr(x) for x in (op.get(o) or '').split(',') if x] for o in ('sem', 'falso'))
    if not R: _nao(f'você ainda não sabe nada {_de(E, a)} que se ponha no papel')
    if (x := [x for x in sem + falso if x not in T.TRACO]): _nao(f'"{x[0]}" não é traço ({", ".join(map(_tr, T.TRACO))})')
    if (x := [x for x in falso if x not in R]): _nao(f'você não sabe {_tr(x[0])} de lá: não há o que trocar')
    if (x := [x for x in R if x in T.PERGUNTA and x not in sem]) and op.get('sim') in (None, '0'): _nao(f"vai ao papel também: {Z._e(f'{y} ({R[y]['t']})' for y in x)}. É para pôr? O mesmo comando com `sim=1` põe; com `sem={','.join(x)}` deixa em branco")
    tr = {k: dict(y, fonte='visto', dia=_hoje(E), **({'falso': 1} if k in falso else {})) for k, y in R.items() if k not in sem}
    if not tr: _nao('assim a folha sai em branco')
    if t.get('papel', 0) < 1: _nao('falta papel (`terras.py papel N`, num povoado)')
    _luz_ok(E, pid); t['papel'] -= 1; f = {k: y for k, y in dict(tr=tr, d=_hoje(E), onde='carga', br=[k for k in R if k in sem], com=v.get('com')).items() if y}; ef = _poe_folha(E, pid, a, f, t)
    def faz(i): return ef if i == 0 else []
    if _MS().descida(_p(E, pid)): _nao('lá embaixo não se desenha: suba primeiro')
    ato.passa(E, pid, T.PAPEL['blocos'], 'esperar', texto=f"{_nm(E, pid)} desenha uma folha", mais=faz, para=False)
    return '\n'.join([f"A folha {_de(E, a)} (1 bloco, 1 papel):"] + [f'- {_tr(k)}: {y["t"]}' + (' (ERRADO, de propósito)' if y.get('falso') else '') for k, y in tr.items()] + [f'- em branco: {_tr(k)}' for k in f.get('br', [])])
def desenha_por(E, k, de, lid, n, torta=False):
    """(terras_veios, quem foi mandado `riscar`) os efeitos da folha que ele traz: n traços do que se vê indo lá; de quem não lê nem escreve, um deles pode vir errado"""
    import estado
    l = E['lugares'].get(lid)
    if not l or l.get('tipo') == 'sala' or not _vivo(E, de): return []
    s = estado.sorte(E, f'terras|risca|{k}'); V = {'caminho': 'por onde se vai, no risco de quem foi', 'perigo': f"perigo {l.get('perigo', 1)}, no dizer de quem foi", 'abrigo': 'onde ele dormiu e ninguém veio'}; ks = list(V)[:max(1, min(n, len(V)))]
    if l.get('tipo') == 'masmorra': ks = [x for x in ks if x != 'abrigo']
    tr = {x: dict(t=V[x], fonte=k, dia=_hoje(E)) for x in ks}
    if torta and s.random() < .25: tr[ks[-1]]['falso'] = 1
    v = _folhas(E, de).get(lid) or {}; return _poe_folha(E, de, lid, {**v, 'tr': {**tr, **(v.get('tr') or {})}, 'd': _hoje(E), 'onde': v['onde'] if v.get('onde') in ('casa',) else 'carga', 'de': v.get('de') if v else k})
def folha_nova_ef(E, pid):
    """(o trocador da estrada) a folha que sai do saco: a do morto dele, se ainda anda por aí; senão, a de um ermo aonde ele não foi"""
    import estado
    for q, nome, a, tr, com in Z.segredo('FOLHAS') or []:
        f = _folhas(E, q).get(a) if q in E['gente'] and q != pid else None
        if f and not _folhas(E, pid).get(a): return _poe_folha(E, pid, a, dict(f, onde='carga', de=q)) + _tira_folha(E, q, a)
    L = sorted(k for k, l in E['lugares'].items() if isinstance(l, dict) and l.get('tipo') == 'ermo' and not _foi(E, pid, k) and k not in _folhas(E, pid))
    if not L: return []
    a = estado.sorte(E, 'terras|troca').choice(L); l = E['lugares'][a]; return _poe_folha(E, pid, a, dict(tr={'caminho': dict(t='por onde se vai, em letra de outro', fonte='o trocador', dia=_hoje(E)), 'perigo': dict(t=f"perigo {l.get('perigo', 1)}", fonte='o trocador', dia=_hoje(E))}, d=_hoje(E), onde='carga', de='trocador'))
def _tira_folha(E, q, a): t = _t(E, q); t['folhas'] = {k: v for k, v in (t.get('folhas') or {}).items() if k != a and v}; return _t_ef(q, t)


def _dos_outros(E, pid):
    """as folhas de quem já morreu que estão onde ele está: no corpo, na casa, ou com alguém dali: [(de quem, alvo, folha, com quem)]"""
    import estado
    d = _MS().descida(_p(E, pid)); aqui = d['sala'] if d else _p(E, pid)['lugar']; R = []
    for q, y in E['gente'].items():
        if q == pid or not isinstance(y, dict) or y.get('estado') != 'morto': continue
        for a, f in _folhas(E, q).items():
            if f['onde'] == 'carga' and (y.get('morte') or {}).get('onde', y.get('lugar')) in (aqui, None if d else (_p(E, pid).get('marca') or {}).get('caca', {}).get('ermo') if isinstance((_p(E, pid).get('marca') or {}).get('caca'), dict) else None): R.append((q, a, f, None))
            elif f['onde'] == 'casa' and f.get('lid') == aqui: R.append((q, a, f, None))
            elif f['onde'] in E['gente'] and _vivo(E, f['onde']) and _p(E, f['onde'])['lugar'] == aqui and not estado.fora(E, f['onde']) and not d: R.append((q, a, f, f['onde']))
    return R
def folhas(E, pid, pos, op):
    F = _folhas(E, pid); t = _t(E, pid); L = [f"Papel: {_s(t.get('papel', 0), 'folha')}."]
    for a, f in sorted(F.items(), key=lambda x: x[1]['d']):
        L.append(f"{_cap(_lug(E, a))} (Dia {f['d']}, {_onde_folha(E, f)}" + (f", cópias: {f['copias']}" if f.get('copias') else '') + (f"; com {Z._e(_nm(E, q) for q in f['com'])}" if f.get('com') else '') + '): ' + ' · '.join(f"{_tr(k)}: {y['t']}" + (' (errado, de propósito)' if y.get('falso') and f.get('de') in (None, pid) else '') for k, y in f['tr'].items()) + (f"; em branco: {', '.join(map(_tr, f['br']))}" if f.get('br') else ''))
    L += [f"Aqui há uma folha que foi de {_nm(E, q)}{f', na mão de {_nm(E, c)}' if c else ''}: {_lug(E, a)} (`terras.py pega {a}`)." for q, a, f, c in _dos_outros(E, pid) if not c or __import__('gente').afeto(E, c, pid)[0] >= 15]
    return '\n'.join(L if len(L) > 1 else L + ['Nenhuma folha ainda: `terras.py desenha LUGAR` põe no papel o que você sabe dele.'])
def pega(E, pid, pos, op):
    """a folha de volta: a dele, de quem a tem; ou a de um morto, de onde ficou"""
    import estado, gente
    a = _alvo(E, pid, ' '.join(pos)); f = _folhas(E, pid).get(a); p = _p(E, pid)
    if f and f['onde'] in E['gente'] and f['onde'] != pid:
        q = f['onde']
        if not _vivo(E, q) or estado.fora(E, q) or _p(E, q)['lugar'] != p['lugar']: _nao(f'{_nm(E, q)} não está aqui')
        _ap(E, _poe_folha(E, pid, a, dict(f, onde='carga')), f"{p['nome']} pede de volta uma folha a {_nm(E, q)}", tipo='fala', quem=[pid, q]); return f'{_nm(E, q)} devolve a folha. O que leu, leu.'
    if f and f['onde'] == 'casa':
        if f.get('lid') != p['lugar']: _nao(f'a folha está {_onde_folha(E, f)}')
        _ap(E, _poe_folha(E, pid, a, {k: v for k, v in dict(f, onde='carga').items() if k != 'lid'}), f"{p['nome']} tira uma folha da arca", tipo='esperar', quem=[pid]); return 'A folha está na bolsa.'
    x = next(((q, g, c) for q, b, g, c in _dos_outros(E, pid) if b == a), None)
    if not x: _nao(f'aqui não há folha {_de(E, a)}')
    q, g, c = x
    if c and gente.afeto(E, c, pid)[0] < 15: _nao(f'{_nm(E, c)} não diz que tem folha nenhuma')
    v = f or {}; _ap(E, _poe_folha(E, pid, a, {**{k: y for k, y in g.items() if k not in ('lid', 'com')}, 'tr': {**g['tr'], **(v.get('tr') or {})}, 'onde': 'carga', 'de': q}) + _tira_folha(E, q, a), f"{p['nome']} fica com uma folha que foi de {_nm(E, q)}", tipo='esperar', quem=[pid] + [c] * bool(c))
    return f"A folha que foi de {_nm(E, q)}: " + ' · '.join(f"{_tr(k)}: {y['t']}" for k, y in g['tr'].items()) + '.'
def guarda(E, pid, pos, op):
    a = _alvo(E, pid, ' '.join(pos)); f = _na_mao(E, pid, a); l = _p(E, pid)['lugar']
    if f['onde'] == 'casa': _nao('ela já está guardada aqui')
    if not _povoado(E, l) or not (__import__('porta').lar(E, pid, l) or (_p(E, pid).get('marca') or {}).get('oficina_propria') == l): _nao('guarda-se folha num povoado, debaixo do teto onde você dorme sem pagar, ou na sua oficina')
    _ap(E, _poe_folha(E, pid, a, dict(f, onde='casa', lid=l)), f"{_nm(E, pid)} guarda uma folha em casa", tipo='esperar', onde=l, quem=[pid]); return f'A folha fica {_em(E, l)}. Em casa vaza pouco, mas vaza; e é o que o seu herdeiro acha.'
def copia(E, pid, pos, op):
    import ato
    a = _alvo(E, pid, ' '.join(pos)); f = _na_mao(E, pid, a); t = _t(E, pid)
    if t.get('papel', 0) < 1: _nao('falta papel')
    _luz_ok(E, pid); t['papel'] -= 1; f = dict(f, copias=f.get('copias', 0) + 1); e = _poe_folha(E, pid, a, f, t); ato.passa(E, pid, 1, 'esperar', texto=f"{_nm(E, pid)} copia uma folha", mais=lambda i: e if i == 0 else [], para=False); m, L = _abriu_na_mesa(E, pid, a); _ap(E, m, '(segredo do Mestre) a folha aberta na taverna', quem=[pid]); return f"Copiada (1 bloco, 1 papel): {_s(f['copias'], 'cópia')}." + (f' {L}' if L else '')
def _da_mao(E, pid, a, f):
    """a folha sai da mão: uma cópia, se há; senão, ela mesma"""
    return ({k: v for k, v in dict(f, copias=f['copias'] - 1).items() if k != 'copias' or v}, True) if f.get('copias') else (dict(f), False)
def da(E, pid, pos, op):
    import estado, gente
    if len(pos) < 2: _nao('`terras.py da LUGAR PESSOA`')
    q = pos[-1]; a = _alvo(E, pid, ' '.join(pos[:-1])); f = _na_mao(E, pid, a); p = _p(E, pid)
    if q not in E['gente'] or q == pid or not _vivo(E, q) or _p(E, q)['lugar'] != p['lugar'] or estado.fora(E, q): _nao(f'{_nm(E, q)} não está aqui para receber')
    ef = []; L = []; br = [k for k in f.get('br') or [] if q not in (f.get('disse') or [])]
    if br and op.get('cala') in (None, '0') and op.get('diz') in (None, '0'): _nao(f'{_nm(E, q)} vira a folha: "e aqui, por que está em branco?" ({", ".join(map(_tr, br))}). `diz=1` conta; `cala=1` cala (e custa afeto)')
    g, cop = _da_mao(E, pid, a, f)
    if br:
        if op.get('diz') not in (None, '0'): ef += [y for k in br for y in caderno.aprende(E, q, f'lugar/{a}@folha-{k}', sabe_de(E, pid, a).get(k, {}).get('t', ''))]; L.append(f'Você diz, e {_nm(E, q)} passa a saber.')
        else: ef += gente.lembra(E, q, pid, 'deu-me um mapa com um buraco, e não disse por quê', T.CALAR); L.append(f'Você cala. {_nm(E, q)} dobra a folha devagar.')
        g['disse'] = (g.get('disse') or []) + [q]
    else: ef += gente.lembra(E, q, pid, 'deu-me um mapa feito por ele', 1)
    if any(y.get('falso') for y in f['tr'].values()) and f.get('de') in (None, pid):
        ve = tem_olho(E, q, 'letra') and estado.sorte(E, f'terras|falso|{a}|{q}').random() < T.FALSO['ve']
        if ve: _ap(E, _farpa(E, q), f'{_nm(E, q)} vê que a folha mente', tipo='fala', quem=[pid, q]); return f'{_nm(E, q)} olha a folha, olha para você, e a devolve. "Isto está errado, e você sabe."'
        ef += volta_ef(E, 30, '', [('farpa', q)], pid)
    if cop: g['com'] = list(dict.fromkeys((g.get('com') or []) + [q]))
    else: g['onde'] = q; g.pop('lid', None)
    _ap(E, _poe_folha(E, pid, a, g) + ef, f"{p['nome']} dá uma folha a {_nm(E, q)}", tipo='fala', onde=p['lugar'], quem=[pid, q]); return '\n'.join([f"{_nm(E, q)} fica com {'a cópia' if cop else 'a folha'} {_de(E, a)}."] + L)
def vende(E, pid, pos, op):
    import estado
    if len(pos) < 2: _nao('`terras.py vende LUGAR PESSOA`')
    q = pos[-1]; a = _alvo(E, pid, ' '.join(pos[:-1])); f = _na_mao(E, pid, a); p = _p(E, pid); V = T.VENDE
    if q not in E['gente'] or q == pid or not _vivo(E, q) or _p(E, q)['lugar'] != p['lugar'] or estado.fora(E, q): _nao(f'{_nm(E, q)} não está aqui para comprar')
    if _p(E, q).get('papel') not in V['quem'] and not _p(E, q).get('guilda'): _nao(f'{_nm(E, q)} não compra mapa (o mercador, o escriba e a gente de guilda compram)')
    if any(y.get('falso') for y in f['tr'].values()) and tem_olho(E, q, 'letra') and estado.sorte(E, f'terras|falso|{a}|{q}').random() < T.FALSO['ve']: _ap(E, _farpa(E, q), f'{_nm(E, q)} vê que a folha mente', tipo='fala', quem=[pid, q]); return f'{_nm(E, q)} passa o dedo pela folha e a empurra de volta. "Não compro mentira."'
    n = min(sum(V['alto'] if k in V['altos'] else V['traco'] for k in f['tr']), _p(E, q).get('moedas', 0)); g, cop = _da_mao(E, pid, a, f)
    if n < 1: _nao(f'{_nm(E, q)} não tem com que pagar')
    if not cop: g['onde'] = 'cinza' if g.get('com') else 'vendida'
    ef = [['pessoa', q, 'moedas', 'soma', -n], ['pessoa', pid, 'moedas', 'soma', n]] + (_poe_folha(E, pid, a, g) if cop or g.get('com') else _tira_folha(E, pid, a)) + vaza_ef(E, pid, a, f)
    _ap(E, ef, f"{p['nome']} vende uma folha a {_nm(E, q)}", tipo='venda', onde=p['lugar'], quem=[pid, q]); return f"{_nm(E, q)} paga {n} de prata. Folha vendida é folha de todo mundo."
def queima(E, pid, pos, op):
    a = _alvo(E, pid, ' '.join(pos)); f = _na_mao(E, pid, a); com = f.get('com')
    _ap(E, _poe_folha(E, pid, a, {k: v for k, v in dict(f, onde='cinza', copias=None).items() if v}) if com else _tira_folha(E, pid, a), f"{_nm(E, pid)} queima uma folha", tipo='esperar', quem=[pid]); return 'A folha vira cinza.' + (f" {Z._e(_nm(E, q) for q in com)} ainda {'tem' if len(com) == 1 else 'têm'} cópia." if com else '')


def vaza_ef(E, pid, a, f):
    """a folha correu: cada traço faz o que tem de fazer, no prazo dele"""
    import estado
    ef = []; s = estado.sorte(E, f'terras|vaza|{a}'); T_ = f['tr']; vilas = _vilas(E, a) if E['lugares'][a].get('tipo') == 'masmorra' else []; mid = a if vilas else None; onde = (vilas or [v for v in E['lugares'][a].get('vizinhos') or E['lugares'][a].get('ponta') or [] if v in E['lugares'] and _povoado(E, v)] or [None])[0]; falso = [k for k, y in T_.items() if y.get('falso')]
    if falso:                                               # quem a usou foi parar no lugar errado
        ef += volta_ef(E, s.randint(5, 20), 'quem seguia uma folha comprada não achou o caminho' + (', e não voltou' if s.random() < T.FALSO['morre'] else ', e voltou sem nada'), [], pid, mid, onde); T_ = {k: y for k, y in T_.items() if k not in falso}
    if 'caminho' in T_ and E['lugares'][a].get('tipo') == 'estrada': ef += volta_ef(E, T.BANDO_EM, '', [('bando', a, 1)], pid, None, onde)
    elif 'caminho' in T_:
        e = next((v for v, l in sorted(E['lugares'].items()) if isinstance(l, dict) and l.get('tipo') == 'estrada' and onde in (l.get('ponta') or [])), None); ef += volta_ef(E, T.BANDO_EM, '', [('bando', e, 1)], pid, None, onde) if e else []
    for k in (T_.get('boca') or {}).get('ks', ()): ef += _falada_ef(E, a, k)
    if 'veio' in T_:
        for m in T_['veio']['t'].split(', '):
            if ((E['lugares'][a].get('veios') or {}).get(m) or 0) >= 1: ef.append(['lugar', a, f'veios.{m}', 'soma', -1])
        c = getattr(estado.da_etapa('materiais'), 'cobica_ef', None); ef += list(c(E, pid, 1) or []) if c else []
    if 'gente' in T_:
        g = Z.segredo('GENTE').get(a); ef += volta_ef(E, s.randint(*T.COBRA_EM), f'foram cobrar de quem mora escondido {_em(E, a)}', [('noticia', f'acharam gente morando {_em(E, a)}, fora de todo livro, e foram cobrar', 3)] + ([('rastro', _so_la('cobra')[g])] if g in _so_la('cobra') else []), pid, None, onde)
    if 'abrigo' in T_: ef.append(Z.oc_ef(f'abrigo/{a}', _hoje(E)))
    return ef


def cruza(E, pid, pos, op):
    """duas folhas (ou três) na mesa: dedução dele, sem dado"""
    import ato
    if not 2 <= len(pos) <= 3: _nao('`terras.py cruza LUGAR LUGAR [LUGAR]`: as folhas, na mesa')
    A = [_alvo(E, pid, x) for x in pos]; F = {a: _na_mao(E, pid, a) for a in A}
    if len(set(A)) < 2: _nao('cruza-se uma folha com outra')
    _luz_ok(E, pid); t = _t(E, pid); par = '+'.join(sorted(A)); C = {k: d for k, d in (t.get('cruz') or {}).items() if _hoje(E) - d < T.CRUZA_ESPERA}
    if par in C: _nao(f'você já virou estas de todos os lados: de novo, do Dia {C[par] + T.CRUZA_ESPERA} em diante')
    p = _p(E, pid); novas = []
    for (a, b), que, N, como, ch, txt in Z.segredo('CRUZA') or []:
        if a not in F or b not in F or caderno.sabe(p, ch) or ch[6:] in Z.T_ and Z.grau(E, pid, ch[6:]): continue
        ok = [(caderno.sabe(p, _pag(x, N[x])) if que == 'marca' else que in F[x]['tr'] and not F[x]['tr'][que].get('falso')) for x in (a, b)]
        if any(ok) if como == 'algum' else all(ok): novas.append((ch, txt))
    ef = []; L = []; LG = []
    for ch, txt in novas:
        m, _, k = ch.partition('/')[2].partition('@boca-')
        if k: e = boca_ef(E, pid, m, k)
        elif ch[6:] in Z.T_: f = getattr(Z, 'pista_ef', None); e = list(f(E, pid, ch[6:], 'coisa') or []) if f else []; LG.append(ch[6:])
        else: e = _pagina_ef(E, pid, ch, txt)
        if e: ef += e; L += [txt] + ([Z.segredo('VIGIA')['como']] if ch == Z.segredo('VIGIA')['pagina'] else [])
    t['cruz'] = {**C, **({} if L else {par: _hoje(E)})}; ef += _t_ef(pid, t); ato.passa(E, pid, 1, 'esperar', texto=f"{_nm(E, pid)} põe duas folhas lado a lado", mais=lambda i: ef if i == 0 else [], para=False)
    for k in LG: L += list(Z.acha(E, pid, k) or []) if len(Z.lugar(E, k).get('pistas') or []) >= 3 else []      # a terceira pista abre o lugar
    M = []
    for a in A: m, x = _abriu_na_mesa(E, pid, a); _ap(E, m, '(segredo do Mestre) a folha aberta na taverna', quem=[pid]); M += [x] if x and x not in M else []
    return '\n'.join(['Você põe as folhas lado a lado (1 bloco).'] + (L or ['As linhas não se encontram.']) + M)


def mapa(E, pid, pos, op):
    """o mapa dele: só o que está nas folhas, com os buracos à vista"""
    import estado, html
    F = {a: f for a, f in _folhas(E, pid).items() if a in E['lugares']}
    if not F: _nao('você não tem folha nenhuma')
    P = {}
    def xy(a, n=0):
        l = E['lugares'].get(a) or {}
        if isinstance(l.get('x'), (int, float)): return l['x'], l['y']
        V = [z for v in list(l.get('vizinhos') or []) + list(l.get('ponta') or []) if n < 2 and v in E['lugares'] and E['lugares'][v].get('tipo') != 'sala' for z in [xy(v, n + 1)] if z]
        return (sum(x for x, _ in V) / len(V), sum(y for _, y in V) / len(V)) if V else None
    for a in F: P[a] = xy(a) or (0, 0)
    xs, ys = [x for x, _ in P.values()], [y for _, y in P.values()]; lx, ly = max(max(xs) - min(xs), 1), max(max(ys) - min(ys), 1); W, H = 1000, 760; pos_ = lambda a: (90 + (P[a][0] - min(xs)) / lx * (W - 340), 110 + (P[a][1] - min(ys)) / ly * (H - 220)); e = html.escape
    A = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" font-family="Georgia, serif"><rect width="{W}" height="{H}" fill="#efe3c6"/><text x="40" y="52" font-size="26" fill="#3b2a18">As folhas de {e(_nm(E, pid))}</text>']; usados = []
    for a in sorted(F, key=lambda a: P[a]):
        x, y = pos_(a)
        while any(abs(x - u) < 240 and abs(y - w) < 74 for u, w in usados): y += 76
        usados.append((x, y)); f = F[a]; A.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="7" fill="none" stroke="#3b2a18" stroke-width="2"/><text x="{x + 14:.0f}" y="{y + 5:.0f}" font-size="16" fill="#3b2a18">{e(_cap(_lug(E, a)))}</text>'); i = 0
        for k, v in f['tr'].items(): i += 1; A.append(f'<text x="{x + 14:.0f}" y="{y + 5 + 14 * i:.0f}" font-size="11" fill="#6b5232">{e(_tr(k))}: {e(v["t"][:58])}</text>')
        for k in f.get('br') or []: i += 1; A.append(f'<text x="{x + 14:.0f}" y="{y + 5 + 14 * i:.0f}" font-size="11" fill="#9a8560" font-style="italic">{e(k)}: em branco</text>')
    alto = max([H] + [y + 110 for _, y in usados]); A[0] = A[0].replace(f'viewBox="0 0 {W} {H}"', f'viewBox="0 0 {W} {alto:.0f}"').replace(f'height="{H}"', f'height="{alto:.0f}"'); arq = os.path.join(estado.pasta(), 'MAPA_MEU.svg')
    with open(arq, 'w', encoding='utf-8') as g: g.write('\n'.join(A + ['</svg>\n']))
    return f'O seu mapa, só com o que está nas suas folhas ({len(F)}): {arq}'


# ==================== 6. OS PONTOS ====================
@G.em('sala.entra', ordem=60)
def _na_sala(E, pid, sid):
    """a linha de graça, uma vez por sala: há algo na parede; e o que alguém riscou"""
    if not Z.vale(E) or not _jogador(E, pid): return []
    MS = _MS(); d = MS.descida(_p(E, pid)); mid = (E['lugares'].get(sid) or {}).get('masmorra'); R = E['lugares'][sid].get('riscos') or []; x = _marca_da(mid, sid); lt = _letra_da(mid, sid)
    if not d or not (x or R or lt): return []
    t = _t(E, pid); viu = t.get('viu') or []
    if sid in viu: return []
    if not MS._alguem_ve(E, pid, d): return [T.ESCURO]
    L = [_risco_diz(E, r) for r in R]; ef = []
    if x and _quanto(_p(E, pid), mid, x[0]) < 1: L.append(f"{_cap(T.SENTIDO[x[1][1]])} (`terras.py le`, {_s(T.LANCE_LE, 'lance')})" + ('' if t.get('viu') else '. Lê quem entende da coisa; quem não entende leva metade, e pode copiar'))
    elif lt and not caderno.sabe(_p(E, pid), _pag(mid, 'letra')): L.append('há letra funda no barro da parede (`terras.py le`)'.capitalize())
    if x and not t.get('viu'): ef += Z.vez_ef(E, 'marca')
    t['viu'] = viu + [sid]; _ap(E, _t_ef(pid, t) + ef, f"{_nm(E, pid)} repara na parede {_em(E, sid)}", tipo=MS.EVENTO, onde=sid, quem=[pid])
    return [x.rstrip('.') + '.' if not x.endswith('"') else x for x in L]


@G.em('ermo.entra', ordem=60)
def _no_ermo(E, pid, lid):
    """onde ele já esteve (o que se pode pôr no papel), e a folha que avisa do perigo na primeira descida"""
    if not Z.vale(E) or not _jogador(E, pid): return []
    t = _t(E, pid); l = E['lugares'].get(lid) or {}; f = (t.get('folhas') or {}).get(lid)
    if l.get('tipo') == 'ermo' and lid not in (t.get('foi') or []): t['foi'] = (t.get('foi') or []) + [lid]; _ap(E, _t_ef(pid, t), f"{_nm(E, pid)} conhece o caminho {_de(E, lid)}", tipo='cacar', quem=[pid])
    if l.get('tipo') == 'masmorra' and isinstance(f, dict) and f.get('de') not in (None, pid) and 'perigo' in f['tr'] and not f.get('usou'):
        f['usou'] = _hoje(E); _ap(E, _poe_folha(E, pid, lid, f, t), f"{_nm(E, pid)} desce com uma folha na mão", tipo='masmorra', quem=[pid]); return [f"A folha avisa: {f['tr']['perigo']['t']}. Nesta descida, o que mora aí não o apanha desprevenido."] if not f['tr']['perigo'].get('falso') else [f"A folha avisa: {f['tr']['perigo']['t']}."]
    return []
def avisado(E, pid, d):
    """(masmorra._ve_quem) a folha de outro, na primeira descida com ela: nenhum desprevenido"""
    f = (((_p(E, pid).get('marca') or {}).get('terras') or {}).get('folhas') or {}).get(d['masmorra']) if Z.vale(E) else None
    return bool(isinstance(f, dict) and f.get('usou') is not None and f['usou'] >= d.get('dia', 0) and not (f['tr'].get('perigo') or {}).get('falso'))


@G.em('bloco', ordem=60)
def _dormiu(E, pid, esforco, dorme):
    """quem dorme na estrada fica sabendo onde se dorme"""
    if not dorme or not Z.vale(E) or not _jogador(E, pid): return []
    v = (_p(E, pid).get('marca') or {}).get('viagem'); e = v.get('estrada') if isinstance(v, dict) else None; t = _t(E, pid)
    if not e or e in (t.get('dormiu') or []): return []
    t['dormiu'] = (t.get('dormiu') or []) + [e]; return _t_ef(pid, t)


@G.em('viagem.encontro', ordem=60)
def _no_abrigo(enc, E, pid, v):
    """o abrigo desenhado: metade dos encontros da noite na estrada, menos quando a folha correu e já há quem durma ali"""
    if not enc or not v.get('acampa') or not Z.vale(E): return None
    x = leva(E, pid, v.get('estrada'), 'abrigo'); import estado
    if not x or x.get('falso'): return None
    s = estado.sorte(E, f"terras|abrigo|{pid}|{v.get('feitos')}")
    if Z.oc(E, f"abrigo/{v.get('estrada')}") and s.random() < T.ABRIGO_VAZOU: return None
    return False if s.random() < T.ABRIGO else None


@G.em('rival.desce', ordem=60)
def _rival(E, pid, ids, mid, n):
    """o rival que desce: pisa uma marca não lida, e lê o que está riscado (o que mente o faz perder a semana, uma vez em duas)"""
    import estado
    if not Z.vale(E) or mid not in T.PUBLICO: return 0
    m = E['lugares'][mid]; R = [r for s in m['niveis'][n - 1]['salas'] for r in E['lugares'][s].get('riscos') or []]
    if n == 1:
        s = estado.sorte(E, f'terras|pisa|{mid}|{pid}'); L = [i for i in range(1, len(_marcas(mid)) + 1) if i not in (m.get('lida') or []) and i not in (m.get('pisada') or [])]
        if L and len(m.get('pisada') or []) < T.PISA: _ap(E, [['lugar', mid, 'pisada', 'poe', sorted((m.get('pisada') or []) + [s.choice(L)])]], '(segredo do Mestre) alguém passou por cima do que estava na parede', tipo='rival', onde=mid)
    if any(r.get('f') for r in R) and estado.sorte(E, f'terras|risco|{mid}|{pid}|{n}').random() < T.RISCO['engana']: return -9
    return T.RISCO['mais'] if any(not r.get('f') for r in R) else 0


def _da_missao(E, m):
    """a masmorra de que uma missão de investigar trata, ou None"""
    a = m.get('alvo'); f = ((E['mundo'].get('frentes') or {}).get(m.get('frente') or a) or {})
    for x in (a, f.get('alvo'), str(f.get('dono')).partition(':')[2]):
        x = (E['lugares'].get(x) or {}).get('masmorra') or x
        if x in T.PUBLICO and x in E['lugares']: return x
    return None
@G.em('missao.confere', ordem=60)
def _confere(E, m, pid):
    """investigar uma das oito aceita a conclusão DADA, certa ou não (recusar a errada a denunciaria)"""
    if not Z.vale(E) or m.get('tipo') != 'investigar': return None
    mid = _da_missao(E, m); return (True, 'você já tem o que contar') if mid and _conclusao(E, pid, mid) else None
@G.em('missao.fim', ordem=60)
def _missao_fim(E, mid_, pid, ja):
    """a conclusão entregue corre como a contada em praça"""
    m = (E['mundo'].get('missoes') or {}).get(mid_) or {}
    if not Z.vale(E) or m.get('tipo') != 'investigar': return []
    mid = _da_missao(E, m); return [Z.oc_ef(f'conta/{mid}', dict(k=_conclusao(E, pid, mid), pid=pid, dia=_hoje(E), onde=m.get('onde') or _p(E, pid)['lugar']))] if mid and _conclusao(E, pid, mid) and not Z.oc(E, f'conta/{mid}') else []


@G.em('heranca', ordem=60)
def _herda(E, morto, herdeiro):
    """as folhas da casa passam ao herdeiro; as do corpo ficam onde ele caiu; as páginas, não"""
    if not Z.vale(E) or herdeiro not in E['gente']: return []
    F = _folhas(E, morto); v = {a: dict(f, de=f.get('de') or morto) for a, f in F.items() if f['onde'] == 'casa'}
    if not v: return []
    t = _t(E, morto); t['folhas'] = {a: f for a, f in F.items() if a not in v}; h = _t(E, herdeiro); h['folhas'] = {**v, **(h.get('folhas') or {})}; return _t_ef(morto, t) + _t_ef(herdeiro, h)


# ==================== 7. O QUE TERRAS.PY CHAMA ====================
def efeitos_entrada(E):
    """as outras bocas, os riscos e as folhas que já existiam; nada na ficha dele, nada no caderno, nenhuma prata"""
    R = []; Ls = E['lugares']
    for mid, B in Z.segredo('BOCAS').items():
        if mid not in Ls or Ls[mid].get('bocas'): continue
        b = {k: {a: v for a, v in dict(sala=f"{mid}_{x['sala']}", de=x['de'], nome=x['nome'], blocos=x.get('blocos'), guarda=x.get('guarda'), regra=x.get('regra')).items() if v} for k, x in B.items() if f"{mid}_{x['sala']}" in Ls and x['de'] in Ls}
        if b: R.append(('entrada', [['lugar', mid, 'bocas', 'poe', b]], f'(segredo do Mestre) as outras bocas {_de(E, mid)}', mid))
    for s, rs in Z.segredo('RISCOS').items():
        L = [r for r in rs if r['de'] in E['gente'] and (E['gente'][r['de']].get('morte') or {}).get('onde') == s]
        if s in Ls and L: R.append(('entrada', [['lugar', s, 'riscos', 'poe', L]], '(segredo do Mestre) o que ficou riscado na pedra', s))
    for q, nome, a, tr, com in Z.segredo('FOLHAS') or []:
        y = E['gente'].get(q) or {}
        if y.get('estado') != 'morto' or y.get('nome') != nome or a not in Ls or com != 'carga' and not _vivo(E, com): continue
        R.append(('entrada', _t_ef(q, dict(folhas={a: dict(tr={k: dict(t=t, fonte='visto', dia=(y.get('morte') or {}).get('dia', 1)) for k, t in tr.items()}, d=(y.get('morte') or {}).get('dia', 1), onde=com, de=q)})), '(segredo do Mestre) a folha de quem morreu', None))
    return R


def virada(E):
    """as voltas do dia; por semana, a história errada, a folha que vaza, a boca aberta; a vez da folha"""
    import estado
    h = _hoje(E); vence(E); eu = Z.eu(E)
    if (v := Z.oc(E, 'vazou_folha')) and not v.get('fez') and eu:      # a que ficou no saco do velho dos caminhos
        a = v['lid']; tr = {k: y for k, y in sabe_de(E, eu, a).items()} if a in E['lugares'] else {}; _ap(E, [Z.oc_ef('vazou_folha', dict(v, fez=1))] + (vaza_ef(E, eu, a, dict(tr=tr)) if tr else []), '(segredo do Mestre) a folha corre de mão em mão')
    for mid in _oito(E):
        x = Z.oc(E, f'conta/{mid}')
        if x and h > x['dia'] and (h - x['dia']) % 7 == 0 and x['k'] != Z.segredo('CERTA')[mid] and estado.sorte(E, f'terras|desmente|{mid}').random() < T.CONTA['semana']: _desmente(E, mid, x)
    if h % 7 == 3 and eu: _semana_folha(E, eu)
    if h % 7 == 5: _semana_boca(E)
    mid, dias, sem, K, txt = _so_la('apaga'); m = E['lugares'].get(mid) or {}; lp = m.get('limpa')
    if isinstance(lp, dict) and h - lp['dia'] >= dias and not fim_de(E, mid) and not set(sem) & set(m.get('feitos') or []):
        q = eu or next(iter(E['gente'])); _ap(E, [['lugar', mid, 'feitos', 'poe', list(m.get('feitos') or []) + [K]]] + verbos(E, q, _fins(mid)[K]['faz'], mid), txt, onde=mid); _nota(E, f"{T.PUBLICO[mid]['curto']}: {txt}.")
    if eu: _pede_folha(E, eu)
def _semana_folha(E, eu):
    import estado
    for a, f in _folhas(E, eu).items():
        s = estado.sorte(E, f'terras|semana|{a}'); g = [q for q in (f.get('com') or []) if _vivo(E, q)] + ([f['onde']] if f['onde'] in E['gente'] else []); vaza = f['onde'] == 'casa' and s.random() < T.VAZA['casa']
        for q in g: vaza = s.random() < T.VAZA['pessoa'] or vaza
        if vaza and a in E['lugares']: _ap(E, vaza_ef(E, eu, a, f) or [Z.oc_ef(f'vazou/{a}', _hoje(E))], '(segredo do Mestre) uma folha correu', quem=[eu])
def _semana_boca(E):
    """a boca aberta solta o que vagueia; a sabida por outros traz rival"""
    import estado, rivais
    for mid in _oito(E):
        m = E['lugares'][mid]
        for k, b in sorted((m.get('bocas') or {}).items()):
            if b.get('tapada') or b.get('guarda') or not (b.get('aberta') or b.get('falada')): continue
            s = estado.sorte(E, f'terras|boca|{mid}|{k}'); de = b['de']; er = de if E['lugares'][de].get('tipo') == 'ermo' else next((v for v in E['lugares'][de].get('vizinhos') or [] if (E['lugares'].get(v) or {}).get('tipo') == 'ermo'), None); V = sorted(e for e, n in (m.get('vagantes') or {}).items() if n >= 1 and er and (E['lugares'][er].get('bichos') or {}).get(e, 0) + 1 <= (E['lugares'][er].get('teto') or {}).get(e, 99))
            x, y = s.random(), s.random()
            if x < T.BOCA['vagante'] and V: e = s.choice(V); _ap(E, [['lugar', mid, f'vagantes.{e}', 'soma', -1], ['lugar', er, f'bichos.{e}', 'soma', 1]], f'(segredo do Mestre) alguma coisa saiu {_de(E, mid)} por uma boca aberta', onde=er)
            if b.get('falada') and y < T.BOCA['rival'] and not m.get('limpa') and m.get('molde') != 'covil':
                L = sorted((q for q in rivais.rivais(E) if not (_p(E, q).get('marca') or {}).get('some') and _p(E, q)['lugar'] in E['lugares']), key=lambda q: (-_p(E, q)['nivel'], q))
                if L: q = L[min(len(L) - 1, int(s.random() * 3))]; rivais._limpa(E, q, rivais.grupo(E, q), mid, estado.sorte(E, f'terras|boca_rival|{mid}|{q}'), ate=1)
def _pede_folha(E, eu):
    """a primeira folha: alguém lhe pede o mapa de um lugar aonde ele foi, e outra pessoa, que não o faça (uma vez, na vez da fila)"""
    import estado, fila
    if Z.oc(E, 'pediu_folha') or _folhas(E, eu) or estado.fora(E, eu): return
    p = _p(E, eu); l = p['lugar']; A = [m for m in (p.get('marca') or {}).get('desceu') or [] if m in T.PUBLICO and m in E['lugares']]
    if not A or not _povoado(E, l): return
    G_ = sorted((q for q, y in E['gente'].items() if isinstance(y, dict) and y.get('estado') == 'vivo' and y.get('lugar') == l and not y.get('jogador') and not estado.fora(E, q) and (y.get('idade') or 30) >= 14), key=lambda q: (_p(E, q).get('papel') not in ('guarda', 'capitão', 'mercador', 'nobre', 'senhor'), q))
    if len(G_) < 2: return
    if not Z.vez(E, miuda=False): _ap(E, Z.espera_ef(E, miuda=False), '(segredo do Mestre) a folha espera a vez dela'); return
    q, r = G_[0], next((x for x in G_[1:] if _p(E, x).get('papel') in ('ancião', 'sacerdote', 'curandeiro', 'benzedeira')), G_[1]); mid = A[-1]
    if _porta(E, eu, q, 'mapa', mid, r=r): _ap(E, [Z.oc_ef('pediu_folha', _hoje(E))] + Z.vez_ef(E, 'folha', miuda=False), '(segredo do Mestre) a folha entra', quem=[q]); _nota(E, f'{_nm(E, r)} soube do pedido de {_nm(E, q)}, e pede-lhe o contrário: que {_lug(E, mid)} não vá ao papel.')


def _abertas(E, pid): return [m for m in _oito(E) if not fim_de(E, m) and lidas(E, pid, m) > 0 and not _conclusao(E, pid, m)]
def mesa_pedacos(E, pid):
    L = []; d = _MS().descida(_p(E, pid))
    for m in sorted(_abertas(E, pid), key=lambda m: not (d and d['masmorra'] == m))[:1]: x, n = lidas(E, pid, m), _abre_com(m); L.append(f"{T.PUBLICO[m]['curto']}: " + (f'{_d(x)} de {n} marcas' if x < n else 'dá para concluir'))
    return L
def voce(E):
    eu = Z.eu(E); t = _t(E, eu) if eu else {}; F = [a for a, f in (t.get('folhas') or {}).items() if f and f['onde'] == 'carga' and a in E['lugares']]; L = []
    if F or t.get('papel'): L.append('Folhas: ' + (', '.join(_lug(E, a) for a in F) or 'nenhuma') + f"; papel: {t.get('papel', 0)}.")
    if t.get('coisas'): L.append('Leva, e não pesa: ' + ', '.join(Z.segredo('COISAS')[k]['nome'] for k in t['coisas'] if k in Z.segredo('COISAS')) + '.')
    return L
def retomar(E):
    eu = Z.eu(E); L = [f"A história que você contou de {_lug(E, m)} (Dia {x['dia']}): \"{Z.segredo('RESPOSTAS')[m][x['k']]}\"." for m in _oito(E) if (x := Z.oc(E, f'conta/{m}')) and x.get('pid') == eu]
    return L[:2]
def so_mestre(E):
    """o que só o Mestre vê: da masmorra onde ele está (ou da última lida), o que falta ler, a certa, e as voltas que vêm"""
    eu = Z.eu(E); d = _MS().descida(_p(E, eu)) if eu else None; L = []; M = [d['masmorra']] if d and d['masmorra'] in T.PUBLICO else [m for m in _oito(E) if eu and lidas(E, eu, m)][-1:]
    for m in M:
        c = Z.segredo('CERTA')[m]; k = _conclusao(E, eu, m); falta = [f'{n} (sala {x[0]}, {x[1]})' for n, x in enumerate(_marcas(m), 1) if _quanto(_p(E, eu), m, n) < 1]
        L.append(f"{T.PUBLICO[m]['curto']}: a certa é {c}) {Z.segredo('RESPOSTAS')[m][c]}" + (f'; ele acha que é {k}' if k else '') + (f"; por ler: {', '.join(falta)}" if falta else '') + f"; bocas: {', '.join(k + ' na ' + str(b['sala']).rsplit('_', 1)[1] for k, b in sorted((E['lugares'][m].get('bocas') or {}).items()))}")
    L += [f"No Dia {x}: {r['t']}" for x, _, r in _voltas(E) if r.get('t')][:3]
    return L


LETRA = ('mostra', 'risca', 'desenha', 'folhas', 'mapa', 'copia', 'cruza')      # o que pede olho de quem lê e mão de quem escreve: sem a letra (o poço ficou com ela), não se faz. A parede (`le`) pode outro ler por ele
def _so(fn, uso):
    """o comando com as opções dele, e só elas: a que ele não conhece recusa, em vez de sumir calada"""
    ok = set(re.findall(r'(\w+)=', uso)); nome = uso.split()[0]
    def faz(E, pid, pos, op):
        if (x := [k for k in op if k not in ok]): _nao(f'não entendi "{x[0]}=": `terras.py {uso}`')
        if (nome in LETRA or nome == 'ordena' and pos[:1] == ['segura']) and Z.perdeu(E, pid, 'letra'): _nao(f"Ele olha, e é traço: a letra ficou no poço, até o Dia {Z._ate(E, pid, 'letra')}.")
        return fn(E, pid, pos, op)
    return faz, uso
COMANDOS = {k: _so(*v) for k, v in {
    'le': (le, 'le [copia=1]'), 'mostra': (mostra, 'mostra PESSOA MASMORRA@N'), 'conclui': (conclui, 'conclui MASMORRA a|b|c'), 'conta': (conta, 'conta MASMORRA [praca=1]'), 'desdiz': (desdiz, 'desdiz MASMORRA'),
    'fins': (fins, 'fins MASMORRA'), 'fim': (fim, 'fim MASMORRA QUAL [com=PESSOA] [nome="..."] [sim=1]'), 'risca': (risca, 'risca "até 60 letras" [falso=1]'), 'ordena': (ordena, 'ordena passa|segura'),
    'tapa': (tapa, 'tapa MASMORRA BOCA [tira=1]'), 'papel': (papel, 'papel [N]'), 'desenha': (desenha, 'desenha LUGAR [sem=TRAÇO,TRAÇO] [falso=TRAÇO] [sim=1]'), 'folhas': (folhas, 'folhas'), 'mapa': (mapa, 'mapa'),
    'guarda': (guarda, 'guarda LUGAR (a folha, em casa)'), 'pega': (pega, 'pega LUGAR (a folha: a sua de volta, ou a de um morto)'), 'copia': (copia, 'copia LUGAR'), 'da': (da, 'da LUGAR PESSOA [diz=1|cala=1]'), 'vende': (vende, 'vende LUGAR PESSOA'),
    'queima': (queima, 'queima LUGAR'), 'olha': (olha, 'olha LUGAR'), 'cruza': (cruza, 'cruza LUGAR LUGAR [LUGAR]'),
}.items()}
