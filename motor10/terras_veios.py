#!/usr/bin/env python3
"""terras_veios.py — MOTOR 10, A ETAPA DA VARIEDADE: OS VEIOS E QUEM OS DISPUTA, O TETO QUE CAI, MANDAR ALGUÉM, OS ACHADOS DE ESTRADA (área 13, §5, §6, §9 e §10 do desenho).
Parte do terras.py, que o importa, chama e grava; não entra em MODULOS. Os números sem segredo: tabelas_terras_veios.py. O que o mundo esconde: tabelas_segredo.TERRAS.

O QUE OS OUTROS CHAMAM
  veios_de(k) → {matéria: (n, teto)} do lugar k que nasce · tira_ef(E, lid, mat, n) → efeitos: tira n do veio, nas duas bocas se ele tem duas (a área 1 tira por aqui) · conhece(E, pid, lid, mat)
  disputa(E, lid, mat) → a notícia do veio correu: começa a disputa (a área 1 chama; quem cala o veio nunca a tem)
  manda(E, pid, ordem, alvo, se=, diz=, leva=, de=, bem=, vai=1) → as linhas: pid é QUEM VAI. Sem `vai`, só a conta (a área 1 chama com ordem='buscar' e bem=)
  bateu(E, pid, lid, margem, escorado) → bateu num VEIO em mina ou caverna e falhou por `margem`: o pó, ou o teto · soterra(E, pid, lid, pids, cat=) → o teto cai já (o Terceiro Sino)
OS FATOS (mundo.oculto['terras/...']): achado/K a verdade (0 ou 1; depois de visto, [verdade, dia, letra]) · achado_em o que está na frente dele · achado_volta/K o que volta, e quando · deixou/K o dia ·
  manda/PID a ida · sumiu/PID quem não voltou · luto/PID a família que vem · disputa/LID|MAT · soterra o teto caído · mina_ano, mina_dia. Na pessoa: marca.some (fora, a serviço) e marca.terra_foi = {lugar: idas}."""
import math, os, json, sys
import ganchos as G
import terras as Z
import tabelas_terras_veios as T
import tabelas_mundo as M
import caderno
if 'caso' not in dict(caderno.CAPITULOS): caderno.CAPITULOS.append(('caso', 'OS CASOS DA ESTRADA'))      # o que os achados ensinam


# ---------- as miudezas ----------
def _hoje(E): return E['relogio']['dia']
def _p(E, k): return E['gente'].get(k) or {}
def _nm(E, k): return _p(E, k).get('nome') or str(k)
def _vivo(E, k): return _p(E, k).get('estado') == 'vivo'
def _s(n, um, muitos=None): return f"{n} {um if n == 1 else muitos or um + 's'}"
def _pc(x): return f'{round(100 * x)}%'
def _cap(t): return t[:1].upper() + t[1:]
def _e(L): L = list(L); return ''.join(L) if len(L) <= 1 else ', '.join(L[:-1]) + ' e ' + L[-1]
def _ja(p): return bool(p.get('marca')) and p['marca']
def _em(E, lid): import estado; return estado.em(E, lid)
def _ao(E, lid):
    """'à Toca do Sal', 'ao Souto': o caminho para lá"""
    a, _, r = _em(E, lid).partition(' '); return {'no': 'ao', 'na': 'à', 'nos': 'aos', 'nas': 'às', 'em': 'a'}.get(a, a) + ' ' + r
def _segredo(n): return Z.segredo(n)
def _dela(E, k, dele, dela): import gente; return dela if gente._dela(_p(E, k)) else dele
def _oculto(E): return (E.get('mundo') or {}).get('oculto') or {}
def _todos(E, prefixo): pre = 'terras/' + prefixo + '/'; return sorted((k[len(pre):], v) for k, v in _oculto(E).items() if k.startswith(pre))
def _nao(t): sys.exit(t + ('' if t.endswith('.') or t.endswith('?') else '.') + ' Nada mudou.')
def _so(op, *pode):
    """a opção que este comando não conhece recusa, em vez de passar calada"""
    x = [k for k in op if k not in pode]
    if x: _nao(f'não entendi "{x[0]}="' + (' (cabem: ' + ', '.join(k + '=' for k in pode) + ')' if pode else ''))
def _anda(E):
    """o ato que mexe no mundo respeita a luta aberta, a cela e a pedra"""
    import estado
    if (x := G.primeiro('ato.tranca', E)): sys.exit(x)
    estado.sem_luta(E)
def _nota(E, t): E['turno'].setdefault('notas', []).append('(à mesa) ' + t)
def _mestre(E, t): E['turno'].setdefault('notas', []).append('(só o Mestre) ' + t)


def _ap(E, ef, texto, tipo='variedade', onde=None, quem=()):
    import estado
    if ef: estado.aplica(E, tipo, ef, onde=onde if onde in E['lugares'] else None, quem=[k for k in quem if k in E['gente']], texto=texto)


_MODS = {}
def _mod(n):
    """um módulo de outra área, ou None se ela ainda não chegou (pergunta uma vez só)"""
    if n not in _MODS:
        import importlib
        try: _MODS[n] = importlib.import_module(n)
        except ModuleNotFoundError as e:
            if e.name != n: raise
            _MODS[n] = None
    return _MODS[n]
def _materia(b): x = getattr(_mod('tabelas_materiais'), 'MATERIAL', None); return (x.get(b) if isinstance(x, dict) else None) or {}      # a ficha da matéria, da área 1


def _olho_tabela(): return getattr(_mod('tabelas_terras_passado'), 'OLHO', None) or T.OLHO


def tem_olho(E, k, o):
    """esta pessoa lê com o olho `o`? (a maestria, o papel ou o povo: basta um)"""
    r = _olho_tabela().get(o); p = _p(E, k)
    if not r or not _vivo(E, k): return False
    of, n = r['maestria']; b = p.get('povo'); b = (b.get('povo') or b.get('especie')) if isinstance(b, dict) else b
    return ((p.get('maestria') or {}).get(of) or 0) >= n or p.get('papel') in r['papel'] or (b or 'humano') in r['povo']


def _povoados(E, lid):
    """os lugares de povo de onde se chega a `lid`: [(povoado, os blocos dali até lá)], o mais perto primeiro. Estrada: as pontas. Sala: a masmorra dela"""
    import regiao
    L = E['lugares']; l = L.get(lid) or {}
    if l.get('tipo') == 'sala': lid = l.get('masmorra'); l = L.get(lid) or {}
    if regiao.povoado(E, lid): return [(lid, 0)]
    if l.get('tipo') == 'estrada': return [(x, max(1, l.get('longe', 2) // 2)) for x in l['ponta']]
    out = {}; meu = l.get('longe') or 1
    for v in l.get('vizinhos') or []:
        if regiao.povoado(E, v): out[v] = min(out.get(v, 99), meu)
        elif v in L and L[v].get('tipo') == 'ermo':
            for w in L[v].get('vizinhos') or []:
                if regiao.povoado(E, w): out[w] = min(out.get(w, 99), meu + (L[v].get('longe') or 1))
    return sorted(out.items(), key=lambda x: (x[1], x[0]))


def _blocos_ate(E, de, lid):
    """(os blocos só de ida, a vila de onde se entra), ou None se não há caminho aberto"""
    import regiao
    m = None
    for v, n in _povoados(E, lid):
        c = regiao.caminho(E, de, v) if de != v else []
        if c is None: continue
        t = n + sum(E['lugares'][e].get('longe', 2) for e, _ in c)
        if m is None or t < m[0]: m = (t, v)
    return m


def _perigo(E, lid, nivel=0):
    """o perigo do lugar: o do ermo ou da estrada; em masmorra, o do ermo vizinho e o nível"""
    l = E['lugares'].get(lid) or {}
    if l.get('tipo') == 'sala': return _perigo(E, l.get('masmorra'), l.get('nivel') or 1)
    if l.get('tipo') == 'masmorra':
        v = [E['lugares'][x].get('perigo', 1) for x in l.get('vizinhos') or [] if x in E['lugares'] and E['lugares'][x].get('tipo') == 'ermo']
        return (max(v) if v else 1) + max(1, nivel)
    return l.get('perigo') or 1


def _perto(E, lid, papeis, fora=(), raio=9):
    """a gente viva e nomeada de um destes papéis, a mais perto de `lid` primeiro: [pid]"""
    import estado, regiao, gente
    v = _povoados(E, lid)
    if not v: return []
    d = regiao.saltos(E, v[0][0]); eu = Z.eu(E); meus = set(gente.parentes(E, eu)) | {eu} if eu else set()
    L = [(d[p['lugar']], k) for k, p in E['gente'].items() if p.get('estado') == 'vivo' and not p.get('jogador') and not p.get('rival') and p.get('papel') in papeis and p.get('lugar') in d and d[p['lugar']] <= raio and k not in fora and k not in meus and not estado.fora(E, k)]
    return [k for _, k in sorted(L)]


def _bem(b):
    """o nome do bem como o motor o carrega: o que já é bem, ou a matéria de nome com a categoria dela (área 1); None se esta cópia não a conhece"""
    import estado
    if estado.bem_conhecido(b): return b
    if ':' in b: return None
    c = _materia(b).get('cat')
    return f'{b}:{c}' if c is not None and estado.bem_conhecido(f'{b}:{c}') else None


def _tem(p, nome):
    """as chaves da carga que servem a um custo escrito sem categoria ('madeira', 'cura'), a mais barata primeiro: [(chave, quanto)]"""
    c = p.get('carga') or {}; nome = {'cura': 'remédio'}.get(nome, nome)
    return sorted(((b, int(q)) for b, q in c.items() if q >= 1 and (b == nome or b.split(':')[0] == nome)), key=lambda x: (len(x[0].split(':')) > 1 and x[0].split(':')[1] or '0', x[0]))


def _gasta_ef(E, k, nome, n):
    """os efeitos que tiram n de um bem da carga, ou None se não chega"""
    ef = []
    for b, q in _tem(_p(E, k), nome):
        x = min(q, n); n -= x; ef.append(['pessoa', k, 'carga.' + b, 'soma', -x])
        if n <= 0: return ef
    return None if n > 0 else ef


def _pv_ef(E, k, parte):
    """o golpe que não vem de luta: a parte do PV cheio, e nunca o último ponto"""
    import estado
    p = _p(E, k); n = min(p['pv'] - 1, round(parte * estado.pv_max(p))); return [['pessoa', k, 'pv', 'soma', -int(n)]] if n > 0 else []


# ---------- os veios (§5) ----------
def veios_de(k): return dict(_segredo('VEIOS_TERRAS').get(k) or {})
def veio(E, lid, mat): return int(((E['lugares'].get(lid) or {}).get('veios') or {}).get(mat) or 0)
def conhece(E, pid, lid, mat): import caderno; return caderno.sabe(_p(E, pid), f'lugar/{lid}@{mat}')


def _bocas(E, lid, mat):
    """os lugares onde se vê esta mesma conta (o veio de duas bocas), só os que já a têm"""
    L = _segredo('ESPELHO').get(mat) or (); return [x for x in L if mat in ((E['lugares'].get(x) or {}).get('veios') or {})] if lid in L else [lid]


def tira_ef(E, lid, mat, n=1):
    """n unidades a menos no veio (até o que há), nas duas bocas se ele tem duas"""
    n = min(int(n), veio(E, lid, mat)); return [['lugar', x, f'veios.{mat}', 'soma', -min(n, veio(E, x, mat))] for x in _bocas(E, lid, mat)] if n > 0 else []


def _espelha(E, fora=None):
    """quem tirou por outra porta que não a daqui deixou as duas bocas diferentes: vale a conta menor"""
    for mat, L in _segredo('ESPELHO').items():
        v = {x: veio(E, x, mat) for x in L if mat in ((E['lugares'].get(x) or {}).get('veios') or {})}
        if len(set(v.values())) > 1: _ap(E, [['lugar', x, f'veios.{mat}', 'poe', min(v.values())] for x in v if v[x] != min(v.values())], '(segredo do Mestre) o que falta numa boca falta na outra', tipo='mestre')


# ---------- a disputa (§5): quatro degraus, sete dias cada ----------
def _disp(E, lid, mat): return Z.oc(E, f'disputa/{lid}|{mat}')
def _disp_ef(lid, mat, d): return [Z.oc_ef(f'disputa/{lid}|{mat}', d)]
def _onde_diz(E, lid): return _em(E, lid)


def disputa(E, lid, mat):
    """a notícia do veio correu: alguém com nome vai perguntar por ele. Devolve [] (o jogador só sabe quando o enviado abre a boca)"""
    if not Z.vale(E) or mat not in T.QUEM_QUER or lid not in E['lugares'] or veio(E, lid, mat) < 1: return []
    if any(_disp(E, x, mat) for x in _bocas(E, lid, mat)): return []      # duas bocas, uma briga só: a da boca de que se falou
    L = _perto(E, lid, T.QUEM_QUER[mat][0], fora=[d['quem'] for _, d in _todos(E, 'disputa')]) or _perto(E, lid, ('mercador', 'aventureiro', 'guarda', 'ladino'))
    if not L: return []
    import estado
    q = L[0] if len(L) == 1 else estado.sorte(E, f'terras|disputa|{lid}|{mat}').choice(L[:4]); v = _povoados(E, lid)[0][0]
    _ap(E, _disp_ef(lid, mat, dict(grau=1, quem=q, dia=_hoje(E), vila=v)), f'(segredo do Mestre) {_nm(E, q)} ouviu falar do veio {_em(E, lid)}', onde=v, quem=[q])
    return []


def _corre(E, lid, mat, d):
    """os sete dias acabaram: o que este degrau faz antes de subir. A disputa calada, com dono (o direito de mina) ou de veio vazio não anda"""
    import estado, noticias
    h = _hoje(E); D = T.DISPUTA; n = veio(E, lid, mat); q = d.get('quem'); vila = d.get('vila') if d.get('vila') in E['lugares'] else (_povoados(E, lid) or [(None, 0)])[0][0]
    if n < 1:
        _ap(E, [Z.oc_ef(f'disputa/{lid}|{mat}', None)] + (noticias.nova(E, vila, f'acabou o que se tirava {_em(E, lid)}, e foi-se embora quem brigava por isso', 1) if d['grau'] >= 2 else []), 'um veio acaba, e a briga por ele também', onde=vila); return
    if (d.get('mina') or 0) >= h or (d.get('calado') or 0) >= h or d['grau'] >= 4 or h - d['dia'] < D['dias']: return
    r = estado.sorte(E, f'terras|disputa|{lid}|{mat}|{d["grau"]}'); ef = []; g = d['grau'] + 1; novo = dict(d, grau=g, dia=h); txt = ''
    if not _vivo(E, q):
        L = _perto(E, lid, T.QUEM_QUER[mat][0]); q = novo['quem'] = L[0] if L else None
        if not q: _ap(E, [Z.oc_ef(f'disputa/{lid}|{mat}', None)], '(segredo do Mestre) ninguém mais disputa o veio'); return
    if g == 2: txt = f'{_nm(E, q)} saiu com dois ou três, de saco vazio, para os lados de {E["lugares"][lid]["nome"]}'
    if g == 3:
        if r.random() < D['pega'] and not estado.fora(E, q):      # o lugar pega o enviado: preso, enterrado ou perdido; quem o tirar tem um devedor
            ef += _some_ef(E, q, lid) + [Z.oc_ef(f'sumiu/{q}', dict(onde=lid, dia=h, de=None, vila=vila, porque='disputa'))]; txt = f'{_nm(E, q)} não voltou {estado.de(E, lid)}; os que foram junto voltaram, armaram paliçada, e pedem gente que cave'
        else: ef += tira_ef(E, lid, mat, D['tira']); txt = f'há uma paliçada nova {_em(E, lid)}, e {_nm(E, q)} diz quem entra'
    if g == 4:
        if r.random() < D['fica'] * (0 if d.get('meias') else 1): ef += tira_ef(E, lid, mat, D['tira'])
        txt = f'a coroa pôs guarda e selo {_em(E, lid)}: quem tirar dali responde por furto'
    _ap(E, ef + _disp_ef(lid, mat, novo) + noticias.nova(E, vila, txt, min(3, g), ja=ef), txt, onde=vila, quem=[q])


def _alvo_veio(E, pid, t):
    """'LUGAR@MATÉRIA' ou só o lugar, entre as disputas que ele pode ver: (lid, mat, d)"""
    t = (t or '').strip(); L = [(k.split('|')[0], k.split('|')[1], d) for k, d in _todos(E, 'disputa')]; a, _, b = t.partition('@')
    L = [x for x in L if (conhece(E, pid, x[0], x[1]) or x[2]['grau'] >= 2) and (not t or a in (x[0], E['lugares'][x[0]]['nome']) and (not b or b == x[1] or b == _ch_mat(E, pid, x[0], x[1]) or b == '?' and _nome_mat(E, pid, x[0], x[1]) == '?'))]
    if not L: _nao('ninguém disputa veio nenhum, que você saiba' + (f' {_em(E, a)}' + (f' ({_nome_mat(E, pid, a, b)})' if b else '') if a in E['lugares'] else f' em "{t}"' if t else ''))
    if len(L) > 1: _nao('de qual deles? ' + ' · '.join(f"{E['lugares'][x[0]]['nome']}, {(n := _nome_mat(E, pid, x[0], x[1]))} (`{x[0]}@{n.replace(' ', '-')}`)" for x in L))
    return L[0]


def _nome_mat(E, pid, lid, mat):
    """o nome da matéria só para quem já escreveu a página dela (ou a do veio); antes, o que se vê"""
    import caderno
    if not (conhece(E, pid, lid, mat) or caderno.sabe(_p(E, pid), 'mat/' + mat)): return '?'
    return Z.nome_mat(E, pid, mat).replace('-', ' ')      # viu o veio: o que se vê; o nome, só quem o sabe
def _ch_mat(E, pid, lid, mat): return _nome_mat(E, pid, lid, mat).replace(' ', '-')      # como se digita: nunca o nome que ele não sabe


def _disputa_diz(E, pid, lid, mat, d):
    D = T.DISPUTA; h = _hoje(E); q = _nm(E, d['quem']); g = d['grau']; onde = E['lugares'][lid]['nome']; falta = D['dias'] - (h - d['dia']); L = [f'{_cap(onde)}, {_nome_mat(E, pid, lid, mat)}: ' + {
        1: f'{q} anda perguntando.', 2: f'{q} já sobe com dois ou três.', 3: f'{q} pôs acampamento: de seis a dez, uma paliçada, e um preço.', 4: 'a coroa cercou, com guarda e selo.'}[g]]
    if (d.get('mina') or 0) >= h: return L + [f'O direito é seu até o Dia {d["mina"]}: um em cada {D["quinto"]} fica com a coroa.']
    if (d.get('calado') or 0) >= h: return L + [f'Por ora a pergunta morreu (até o Dia {d["calado"]}).']
    op = {1: [f'`mente`: Astúcia contra a Percepção de {q}; se pega, são três semanas de sossego; se não, sabe-se quem mentiu'], 2: [], 3: [f'`paga`: {D["paga"]} de prata, e desarmam a paliçada por uma estação', '`meias`: metade do que você tirar é deles, e ninguém mais tira', '`ataca`: são de seis a dez, com armas de vila, e há arqueiro'],
          4: ['`licenca`: pedir a quem manda; vale 30 dias', f'tirar sem licença: {D["multa"]} de multa e o nome sujo']}[g]
    if g < 3: op.append(f'`mina`: pedir o direito ao senhor {_dono_da_terra(E, lid, True)}; é seu por um ano, com um quinto para a coroa, e o lugar fica escrito num livro que outros leem')
    return L + (['Em ' + _s(max(1, falta), 'dia') + ' isto sobe um degrau.'] if g < 4 else []) + ['  ' + x for x in op] + [f'  por fora: {T.QUEM_QUER[mat][2]}'] * conhece(E, pid, lid, mat)


def _dono_da_terra(E, lid, diz=False):
    """quem manda no povoado mais perto: o senhor, senão o capitão, senão o ancião de lá"""
    import estado, regiao
    v = _povoados(E, lid)
    if not v: return '?' if diz else None
    d = regiao.saltos(E, v[0][0])
    for papel in ('senhor', 'capitão', 'ancião', 'guarda'):
        L = sorted((d[p['lugar']], k) for k, p in E['gente'].items() if p.get('estado') == 'vivo' and not p.get('jogador') and p.get('papel') == papel and p.get('lugar') in d and d[p['lugar']] <= 2 and not estado.fora(E, k))
        if L: return f"({_nm(E, L[0][1])}, {_em(E, _p(E, L[0][1])['lugar'])})" if diz else L[0][1]
    return '?' if diz else None


def _pede_a(E, pid, k, o_que, vai):
    """o pedido na fala, de degrau médio: primeiro a conta, depois o dado. Devolve (a faixa ou None, o texto)"""
    import fala, estado
    if not k: _nao('não há quem mande por aqui')
    if estado.onde(E, pid) != estado.onde(E, k): _nao(f'{_nm(E, k)} está {_em(E, estado.onde(E, k))}: isto se pede de frente')
    if not vai: return None, fala.conta_pedido(E, pid, k, 'medio') + '\nPara pedir: o mesmo comando, com `vai` no fim.'
    r, t = fala.pede(E, pid, k, 'medio', o_que); return r, t


def _cmd_disputa(E, pid, pos, op):
    import estado, gente, teste, tabelas as TB
    ATOS = ('mente', 'mina', 'paga', 'meias', 'licenca', 'ataca', 'acerta'); ato_ = next((x for x in pos if x in ATOS), None); vai = 'vai' in pos; alvo = next((x for x in pos if x not in ATOS and x != 'vai'), '')
    lid, mat, d = _alvo_veio(E, pid, alvo); D = T.DISPUTA; h = _hoje(E); g = d['grau']; q = d['quem']; eu = _nm(E, pid); vila = d.get('vila')
    _so(op)
    if not ato_: return '\n'.join(_disputa_diz(E, pid, lid, mat, d))
    if ato_ != 'acerta': _anda(E)
    if (d.get('mina') or 0) >= h: _nao('o direito já é seu')
    if ato_ == 'mente':
        if g != 1: _nao('já não há quem enganar com palavra')
        if estado.onde(E, pid) != estado.onde(E, q): _nao(f'{_nm(E, q)} está {_em(E, estado.onde(E, q))}: mente-se olhando na cara')
        r = teste.rola(E, f'mentir a {_nm(E, q)} sobre o veio', 'Astúcia', 20 + TB.passivo(_p(E, q)['atributos']['Percepção']), quem=pid)
        if r['passou']: _ap(E, _disp_ef(lid, mat, dict(d, calado=h + D['mentir'], dia=h + D['mentir'])), f'{eu} manda {_nm(E, q)} procurar longe', tipo='fala', onde=vila, quem=[pid, q]); return teste.diz(E, r) + f'\n{_nm(E, q)} agradece e toma nota do lugar errado. São três semanas.'
        _ap(E, _disp_ef(lid, mat, dict(d, dia=h - D['dias'], sabe=1)) + gente.lembra(E, q, pid, 'mentiu sobre um veio', -3), f'{_nm(E, q)} percebe a mentira de {eu}', tipo='fala', onde=vila, quem=[pid, q]); return teste.diz(E, r) + f'\n{_nm(E, q)} fecha o caderno devagar. "Curioso", diz. Amanhã sobe, e sabe quem mentiu.'
    if ato_ == 'mina':
        if g >= 3: _nao('tarde demais: já há paliçada, e o papel não a derruba')
        k = _dono_da_terra(E, lid); r, t = _pede_a(E, pid, k, f'o direito de mina {_em(E, lid)}', vai)
        if r is None: return t
        if not _aceitou(r): return t
        import noticias
        ef = _disp_ef(lid, mat, dict(d, mina=h + D['ano'], tirou=0)); _ap(E, ef + noticias.nova(E, vila, f'{eu} tem o direito de mina {_em(E, lid)}: está escrito no livro', 1, ja=ef), f'{eu} ganha o direito de mina', tipo='fala', onde=vila, quem=[pid, k])
        return t + f'\nO nome do lugar entra no livro, com o seu ao lado. É seu até o Dia {h + D["ano"]}; de cada {D["quinto"]}, um é da coroa. E livro tem leitor.'
    if ato_ == 'licenca':
        if g != 4: _nao('ninguém cercou nada: licença de quê?')
        k = _dono_da_terra(E, lid); r, t = _pede_a(E, pid, k, f'licença para tirar {_em(E, lid)}', vai)
        if r is None or not _aceitou(r): return t
        _ap(E, _disp_ef(lid, mat, dict(d, licenca=h + 30)), f'{eu} tem licença por 30 dias', tipo='fala', onde=vila, quem=[pid, k]); return t + f'\nUm papel, um selo, uma data: o Dia {h + 30}.'
    if g != 3: _nao('não há acampamento ali')
    if ato_ in ('paga', 'meias'):
        if not _la(E, pid, lid) and estado.onde(E, pid) != vila: _nao(f'eles estão {_em(E, lid)}; o homem deles bebe {_em(E, vila)}')
        if ato_ == 'meias': _ap(E, _disp_ef(lid, mat, dict(d, meias=1, dia=h, calado=h + D['ano'])), f'{eu} trabalha a meias com o acampamento', tipo='fala', onde=vila, quem=[pid, q]); return 'Cospem na palma e apertam. De cada dois que você tirar, um é deles. E ninguém mais chega perto.'
        if _p(E, pid)['moedas'] < D['paga']: _nao(f'pedem {D["paga"]} de prata, e você tem {_p(E, pid)["moedas"]}')
        _ap(E, [['pessoa', pid, 'moedas', 'soma', -D['paga']], ['estoque', vila, 'prata', 'soma', D['paga']]] + _disp_ef(lid, mat, dict(d, grau=1, dia=h + 91, calado=h + 91)), f'{eu} paga o acampamento para desarmar', tipo='fala', onde=vila, quem=[pid, q]); return f'{D["paga"]} de prata mudam de mão. No dia seguinte só ficam os buracos das estacas. Volta gente, um dia: não antes de uma estação.'
    if ato_ == 'ataca': return _ataca(E, pid, lid, mat, d)
    return _acerta(E, pid, lid, mat, d)


def _aceitou(r): return bool(r.get('passou')) if isinstance(r, dict) else r in (True, 'sim', 'cede', 'ganha')
def _la(E, pid, lid):
    """ele está naquele lugar? (no ermo, na saída dele; na masmorra, em qualquer sala dela)"""
    import estado
    o = estado.onde(E, pid); l = E['lugares'].get(o) or {}; return o == lid or (l.get('tipo') == 'sala' and l.get('masmorra') == lid)


def guarda_do_acampamento(E, lid, mat, d, r=None):
    """os de dentro da paliçada, para o cenário da luta (a prova usa a mesma)"""
    import estado, tabelas as TB
    r = r or estado.sorte_fixa(E, f'terras|acampamento|{lid}|{mat}|{d["quem"]}'); D = T.DISPUTA; B = []
    for i in range(r.randint(*D['gente'])):
        a = r.random() < .25; B.append(dict(nome=f'homem da paliçada {i + 1}', nivel=r.randint(*D['nivel']), molde='arqueiro' if a else 'guerreiro', veste=dict(arma=['arco' if a else r.choice(['lança', 'machado', 'espada']), TB.CATS[0]], armadura=['couro', TB.CATS[0]])))
        if a: B[-1]['linha'] = 'trás'
    return B


def _ataca(E, pid, lid, mat, d):
    import estado, ato
    if not _la(E, pid, lid): _nao(f'eles estão {_em(E, lid)}: é lá que se briga')
    com = [c for c in ((_p(E, pid).get('marca') or {}).get('caca') or {}).get('com') or [] if _vivo(E, c)]
    pasta = os.path.join(estado.pasta(), 'lutas'); os.makedirs(pasta, exist_ok=True); base = os.path.join(pasta, f"terras_{pid}_d{_hoje(E)}b{E['relogio']['bloco']}"); escuro = E['relogio']['bloco'] in M.ESCUROS
    with open(base + '_cenario.json', 'w', encoding='utf-8') as f: json.dump(dict(inicio='longe', lugar={}, tempo=['escuro'] if escuro else [], luz=not escuro, A=[dict(id=pid, controla=True)] + [dict(id=c) for c in com], B=guarda_do_acampamento(E, lid, mat, d)), f, ensure_ascii=False, indent=1)
    quadro = ato.luta_nova(E, base + '_cenario.json', base + '_luta.json')
    _ap(E, _disp_ef(lid, mat, dict(d, luta=estado.arq_guarda(base + '_luta.json'))), f'{_nm(E, pid)} ataca a paliçada', tipo='luta', onde=lid, quem=[pid] + com)
    return f'{quadro}\nAs ordens são as de toda luta (`ato.py`). Acabada: `terras.py disputa {lid}@{_ch_mat(E, pid, lid, mat)} acerta`.'


def _acerta(E, pid, lid, mat, d):
    import estado, noticias
    if not d.get('luta'): _nao('não houve luta por este veio')
    S = json.load(open(estado.arq_abre(d['luta']), encoding='utf-8'))
    if not S['fim']: _nao('a luta não acabou')
    h = _hoje(E); d = {k: v for k, v in d.items() if k != 'luta'}
    if S['fim'] != 'A': _ap(E, _disp_ef(lid, mat, dict(d, dia=h)), 'a paliçada fica de pé', onde=lid, quem=[pid]); return 'A paliçada fica de pé, e agora tem um homem a mais acordado de noite.'
    v = d.get('vila'); ef = _disp_ef(lid, mat, dict(d, grau=1, dia=h + 91, calado=h + 91)); _ap(E, ef + noticias.nova(E, v, f'{_nm(E, pid)} botou abaixo a paliçada {_em(E, lid)}, e houve sangue', 3, ja=ef, quem=pid), f'{_nm(E, pid)} toma o acampamento', onde=lid, quem=[pid])
    return 'As estacas viram lenha. Por uma estação ninguém sobe. Quem perdeu irmão ali, sabe o seu nome.'


@G.em('coleta.rendeu', ordem=70)
def _rendeu(E, p, lid, bem, n, para):
    """o que o veio cobra de quem o tira: a outra boca, o quinto da coroa, a metade do acampamento, a multa da cerca. A matéria comum do ermo nunca passa por aqui"""
    mat = str(bem).split(':')[0]; L = E['lugares'].get(lid) or {}
    if mat not in T.QUEM_QUER or not Z.vale(E) or mat not in (L.get('veios') or {}): return []
    ef = [['lugar', x, f'veios.{mat}', 'soma', -min(n, veio(E, x, mat))] for x in _bocas(E, lid, mat) if x != lid and veio(E, x, mat)]; d = _disp(E, lid, mat); h = _hoje(E); D = T.DISPUTA
    if not d or para not in E['gente']: return ef
    def fica(x): return [['pessoa', para, 'carga.' + bem, 'soma', -x]] + ([['estoque', d['vila'], bem, 'soma', x]] if d.get('vila') in E['lugares'] else []) if x else []
    if (d.get('mina') or 0) >= h or d.get('meias'):
        k = 'tirou'; c = D['quinto'] if (d.get('mina') or 0) >= h else 2; t0 = d.get(k) or 0; x = (t0 + n) // c - t0 // c; return ef + _disp_ef(lid, mat, dict(d, tirou=t0 + n)) + fica(min(n, x))
    if d['grau'] == 4 and (d.get('licenca') or 0) < h:
        m = min(D['multa'], _p(E, para)['moedas']); return ef + ([['pessoa', para, 'moedas', 'soma', -m], ['estoque', d['vila'], 'prata', 'soma', m]] if m and d.get('vila') in E['lugares'] else []) + [['pessoa', para, 'fama', 'soma', D['fama']]]
    return ef


# ---------- mandar alguém (§9) ----------
def _mandar(): return getattr(_mod('materiais'), 'MANDAR', None) or getattr(_mod('tabelas_materiais'), 'MANDAR', None) or T.MANDAR


def _some_ef(E, k, lid): return [['pessoa', k, 'marca.some', 'poe', dict(onde=lid, mandado=1)]]
def _volta_ef(k): return [['pessoa', k, 'marca.some', 'poe', None]]
def _cat(mat): c = _materia(mat).get('cat'); return c if c is not None else 2 if mat in T.RAROS else 3


def _folha(E, k, lid):
    """a folha daquele lugar na mão desta pessoa (a §7 guarda as folhas em marca.terras.folhas)"""
    f = (((_p(E, k).get('marca') or {}).get('terras') or {}).get('folhas') or {}).get(lid); return f if isinstance(f, dict) and f.get('onde') == 'carga' else None


def _le_leva(t):
    """'folha,cura:2,prata:10,pano' → {'folha': 1, 'cura': 2, 'prata': 10, 'pano': 1}"""
    out = {}
    for x in str(t or '').split(','):
        x = x.strip()
        if x: a, _, b = x.rpartition(':'); a, b = (a, int(b)) if a and b.isdigit() else (x, 1); out[a] = out.get(a, 0) + b
    return out


def _preparos(E, lid, leva, k18=None):
    """quantos preparos do lugar com regra ele mandou levar (a folga de quem vai), até três"""
    k = k18 or (Z.regra(E, lid) if hasattr(Z, 'regra') else None)
    import tabelas_terras as TT; P = TT.PREPARO.get(k) or ()
    return min(T.PREPARO_MAX, sum(1 for x in P if any(x == b or x.startswith(b + ':') or x.startswith('tem:' + b) for b in leva)))


def conta(E, k, ordem, lid, nivel=0, se='volta', diz='pouco', folha=False, cura=False, cat=0, preparos=0):
    """a conta de quem vai: dict(p a chance, morre a da morte, partes [(o que é, quanto)], perigo)"""
    N = _mandar(); O = T.ORDEM[ordem]; p = _p(E, k); mao = max([0] + [v for o, v in (p.get('maestria') or {}).items() if isinstance(v, (int, float)) and o in ('caça', 'coleta', 'manha', 'fio', 'haste', 'tiro', 'impacto', 'verde')]); per = _perigo(E, lid, nivel)
    foi = ((p.get('marca') or {}).get('terra_foi') or {}).get(lid, 0); dali = any(v == p.get('lugar') for v, n in _povoados(E, lid) if n <= 2)
    L = [('a base', N['base']), ('a mão dele', N['mao'] * max(0, mao - 4)), ('conhece o lugar', N['guia'] * bool(foi or dali)), ('a folha na mão', N['mapa'] * bool(folha)), ('a cura que leva', N['cura'] * bool(cura)), ('o perigo de lá', N['perigo'] * max(0, per - 1)), ('é coisa rara', N['cat'] * max(0, cat - 2)),
         (f'a ordem ({ordem})', O['dif']), ('o seu risco na parede', Z._chama('passado', 'risco_mais', 0, E, lid) if E['lugares'][lid].get('tipo') == 'masmorra' else 0), (T.SE[se]['diz'], T.SE[se]['conta']), (T.DIZ[diz]['diz'], T.DIZ[diz]['conta']), ('tem olho para isto', T.OLHO_MAIS * bool(O['olho'] and tem_olho(E, k, O['olho']))), ('vai preparado', T.PREPARO_MAIS * min(T.PREPARO_MAX, preparos))]
    a, b = N['entre']; return dict(p=min(b, max(a, sum(x for _, x in L))), morre=min(.9, N['morre'] * per * T.SE[se]['morre'] * (.5 if cura else 1)), partes=[(t, x) for t, x in L if abs(x) > 1e-9], perigo=per)


def faixas(c):
    """de quem volta: (a chance de trazer, a de um dia tarde com metade, a de dar errado). As mesmas faixas do resultado"""
    p = max(0, c['p']); m = min(T.META, 1 - p); return p, m, max(0, 1 - p - m)
def _limite(c):
    """a soma das parcelas passou do chão ou do teto da conta: a tela diz por que o total não fecha"""
    a, b = _mandar()['entre']; s = sum(x for _, x in c['partes']); return f'  (o mínimo é {_pc(a)})' if s < a - 1e-9 else f'  (o máximo é {_pc(b)})' if s > b + 1e-9 else ''
def resultado(r, c, se):
    """um dado só na volta: 'morreu', 'trouxe', 'meia', ou a linha torta ('nada', 'ferido', 'sumiu')"""
    if r.random() < c['morre']: return 'morreu'
    x = r.random() if c['p'] >= 0 else 1
    if x < c['p']: return 'trouxe'
    if x < c['p'] + T.META: return 'meia'
    y = r.random(); t = 0
    for k, v in T.SE[se]['torto'].items():
        t += v
        if y < t: return k
    return 'nada'


def _fora_ja(E, de): return [k for k, r in _todos(E, 'manda') if r.get('de') == de]


def _alvo_manda(E, pid, ordem, alvo, bem=None):
    """para onde: dict(lid, mat, k18, quem, nivel). `alvo`: um lugar, LUGAR@MATÉRIA, LUGAR#NÍVEL, um dos dezoito, ou (com `trazer`) uma pessoa"""
    import estado, caderno
    t = str(alvo or '').strip(); quem = None; a, _, mat = t.partition('@'); a, _, nv = a.partition('#')
    if ordem == 'trazer' and a in E['gente']:
        quem = a; s = Z.oc(E, f'sumiu/{a}') or Z.oc(E, f'corpo/{a}'); lid = s['onde'] if s else _p(E, a)['lugar']
    else:
        k18 = a if a in _segredo('ONDE') or (hasattr(Z, 'lid') and a not in E['lugares']) else None; lid = a if a in E['lugares'] else (Z.lid(E, a) if k18 and hasattr(Z, 'lid') and caderno.sabe(_p(E, pid), 'lugar/' + a) else None) or next((k for k, l in E['lugares'].items() if l.get('nome', '').lower() == a.lower() and l.get('tipo') != 'sala'), None)
    if lid not in E['lugares'] or E['lugares'][lid].get('tipo') == 'sala' and ordem != 'buscar': _nao(f'"{alvo}": não sei onde fica')
    if ordem == 'trazer' and not quem:
        L = [k for k, s in _todos(E, 'sumiu') + _todos(E, 'corpo') if s['onde'] == lid]; quem = L[0] if L else _nao('trazer quem? (o nome de quem sumiu, ou o de alguém de lá)')
    l = E['lugares'][lid]
    if ordem == 'descer' and l.get('tipo') != 'masmorra': _nao('descer é em masmorra')
    n = int(nv) if nv.isdigit() else 1 if l.get('tipo') == 'masmorra' and ordem in ('descer', 'buscar') else 0
    if l.get('tipo') == 'masmorra' and n > len(l.get('niveis') or [1]): _nao('não há tanto fundo, que se saiba')
    return dict(lid=lid, mat=bem or mat or None, quem=quem, nivel=n)


def _que_bem(E, pid, lid, mat):
    """o que ele manda buscar: (o nome do bem na carga, a matéria do veio ou None, a categoria)"""
    import caca, estado
    if mat and mat.split(':')[0] in T.QUEM_QUER:
        m = mat.split(':')[0]
        if not conhece(E, pid, lid, m): _nao('você não sabe de veio desses ali')
        if not _bem(m): _nao('disso ninguém aqui sabe tirar um pedaço')
        if (x := Z.ano_cheio(E, m)) is not None: _nao(Z.ano_diz(x))
        return _bem(m), m, _cat(m)
    c = caca.coleta_de(E, lid)
    if not mat: mat = max(c, key=lambda b: (c[b] >= 1, M.le_materia(b)[1], b), default=None)
    if mat and ':' not in mat: mat = next((b for b in sorted(c) if b.split(':')[0] == mat), mat)
    if not mat or c.get(mat, 0) < 1: _nao('diga o que buscar, entre o que há lá: ' + (_e(estado.nome_bem(b) for b, q in sorted(c.items()) if q >= 1) or 'nada, que se saiba'))
    return mat, None, M.le_materia(mat)[1]


def _recusa(E, pid, k, ordem, diz):
    """por que esta pessoa não vai (o texto), ou None"""
    import gente, estado, contrato, corpo
    p = _p(E, k); n = _nm(E, k); O = T.ORDEM[ordem]; a, rc = gente.afeto(E, k, pid)
    if p.get('papel') == 'criança' or (p.get('idade') or 20) < 14: return f'{n} é criança'
    if p.get('rival'): return f'{n} corre a própria corrida'
    if (p['pv'] < estado.pv_max(p) * M.INTEIRO_PV or p.get('feridas')): return f"{n} está {_dela(E, k, 'ferido', 'ferida')}"
    if k in (Z.oc(E, 'porta_fechada') or []): return f'a casa de {n} fechou a porta para você'
    if gente.degrau(E, k, pid)[0] == 'inimigo': return f'{n} não faz nada por você'
    c = contrato.vivo(E, k)
    if c and c['de'] != pid: return f"{n} já tem contrato com {_nm(E, c['de'])}"
    al = _mod('alma')
    if al and (al.de(E, k) or {}).get('teme') in O['medo'] and a < T.MEDO_CEDE: return f'{n} ouve o nome do lugar, e a resposta é não. Não diz por quê; só não é preguiça'
    if a + T.DIZ[diz]['aceita'] < T.ACEITA: return f"{n} acha que você devia ir em pessoa" + (', depois de ouvir tudo' if diz == 'tudo' and a >= T.ACEITA else '')
    return None


def manda(E, pid, ordem, alvo, se='volta', diz='pouco', leva='', de=None, bem=None, vai=0, dias=None):
    """pid é quem vai. Sem `vai`: a conta e o preço, e nada acontece"""
    import estado, contrato, gente
    eu = de or Z.eu(E)
    if not Z.vale(E) or not eu: return []
    if ordem not in T.ORDEM: _nao('a ordem é uma de: ' + ', '.join(T.ORDEM))
    if se not in T.SE: _nao('se der errado (se=): ' + ', '.join(f'{k} ({v["diz"]})' for k, v in T.SE.items()))
    if diz not in T.DIZ: _nao('o que você conta (diz=): ' + ', '.join(T.DIZ))
    if pid not in E['gente'] or pid == eu: _nao('mandar quem?')
    if not _vivo(E, pid): _nao(f'{_nm(E, pid)} não vai a lugar nenhum')
    if estado.onde(E, pid) != estado.onde(E, eu) or estado.fora(E, pid): _nao(f'{_nm(E, pid)} não está com você')
    A = _alvo_manda(E, eu, ordem, alvo, bem); lid = A['lid']; O = T.ORDEM[ordem]; n = _nm(E, pid); q = _p(E, pid)
    if A['quem'] == pid: _nao('ninguém vai buscar a si mesmo')
    if len(_fora_ja(E, eu)) >= T.MANDADOS: _nao(f'já há {T.MANDADOS} fora a seu mando: espere um voltar')
    if (r := _recusa(E, eu, pid, ordem, diz)): _nao(r)
    b = _blocos_ate(E, q['lugar'], lid)
    if not b: _nao('não há caminho aberto até lá')
    B = _que_bem(E, eu, lid, A['mat']) if ordem == 'buscar' else (None, None, 0); L = _le_leva(leva); folha = bool(L.pop('folha', 0)); prata = L.pop('prata', 0)
    if prata < 0: _nao('prata se leva, não se tira')
    if folha and not _folha(E, eu, lid): _nao('você não tem à mão uma folha desse lugar')
    fica = max(1, min(T.GUARDA, int(dias or 7) if str(dias or 7).isdigit() else _nao('dias=: um número, até ' + str(T.GUARDA)))) if ordem == 'guardar' else 0; ds = max(1, math.ceil((2 * b[0] + O['no']) / T.BLOCOS_DIA)) + fica
    ef = []; ep = _p(E, eu)
    for x, y in L.items():
        g = _gasta_ef(E, eu, x, y) if y > 0 else None
        if g is None: _nao(f'você não tem {y} de {x} para mandar' if y > 0 else f'quanto de {x}?')
        ef += g + [['pessoa', pid, z[2], 'soma', -z[4]] for z in g]
    cura = L.get('cura', 0) + L.get('remédio', 0); prep = _preparos(E, lid, L, alvo if alvo in _segredo('ONDE') else None); c = conta(E, pid, ordem, lid, A['nivel'], se, diz, folha, cura, B[2], prep)
    dobro = 2 if ((q.get('marca') or {}).get('terra_foi') or {}).get(lid, 0) >= 2 else 1; di = contrato.diaria(E, pid) * dobro; com = _tem(ep, 'comida'); tem_c = sum(y for _, y in com); cg = min(tem_c, ds); custo = int(math.ceil(di * ds)) + (ds - cg) * M.REFEICAO_PRECO + prata
    D = [f"{n} vai {_ao(E, lid)}: {_s(ds, 'dia')}" + (f" (dos quais {fica} de guarda)" if fica else '') + f'. Traz {O["traz"]}.' + (f' ({estado.nome_bem(B[0])})' if B[0] else ''),
         f"Chance: {_pc(c['p'])}  =  " + ' '.join(f"{'+' if x > 0 else '−'}{abs(round(100 * x))} {t}" for t, x in c['partes']) + _limite(c), f"Não volta mais: {round(100 * c['morre'], 1):g}%. Esse dado cai primeiro: o resto é de quem volta. Ou volta um dia tarde, com metade: {_pc(faixas(c)[1])}." + ('' if faixas(c)[2] < 1e-9 else f" Se der errado ({_pc(faixas(c)[2])}), {T.SE[se]['diz']}: " + ', '.join(f"{ {'nada': 'volta sem nada', 'ferido': 'volta ' + _dela(E, pid, 'ferido', 'ferida'), 'sumiu': 'some'}[t]} {_pc(x)}" for t, x in T.SE[se]['torto'].items()) + '.'),
         f"Custa {custo} de prata adiantados" + (f' e {cg} de comida' if cg else '') + (f' ({n} já foi lá duas vezes, e pede o dobro)' if dobro == 2 else '') + '.']
    k18 = Z.regra(E, lid)
    if k18 and Z.grau(E, eu, k18): D.append('Lá há regra, e ela não está nesta conta: se o lugar pegar quem vai, vale o que der errado.' + (f' Vai com {_s(prep, "preparo certo", "preparos certos")}.' if prep else ''))
    if not vai: return D + ['Para mandar: o mesmo comando, com `vai` no fim.']
    _anda(E)
    if ep['moedas'] < custo: _nao(f'são {custo} de prata, e você tem {ep["moedas"]}')
    if cg: ef += _gasta_ef(E, eu, 'comida', cg)
    ef += [['pessoa', eu, 'moedas', 'soma', -custo], ['pessoa', pid, 'moedas', 'soma', custo]]
    if folha:
        f = _folha(E, eu, lid); ef.append(['pessoa', eu, f'marca.terras.folhas.{lid}', 'poe', dict(f, onde=pid)])
    h = _hoje(E); r = dict(de=eu, ordem=ordem, lid=lid, sai=h, volta=h + ds, se=se, diz=diz, p=round(c['p'], 3), morre=round(c['morre'], 4), quem=A['quem'], nivel=A['nivel'], bem=B[0], mat=B[1], folha=int(folha), cura=cura, vila=b[1], casa=q['lugar'], prep=prep or None)
    _ap(E, ef + _some_ef(E, pid, lid) + [Z.oc_ef(f'manda/{pid}', {k: v for k, v in r.items() if v is not None})], f'{_nm(E, eu)} manda {n} {_ao(E, lid)}: {ordem}', tipo='servico', onde=q['lugar'], quem=[eu, pid])
    return D[:2] + [f"{n} ajeita a correia e sai sem olhar para trás. Volta no Dia {h + ds}, se voltar."]


def _entrega(E, k, r, meia):
    """o que a pessoa traz quando deu certo (ou metade): (efeitos, o que ela diz)"""
    import estado, caca, caderno, gente
    lid = r['lid']; l = E['lugares'][lid]; o = r['ordem']; de = r.get('de'); n = _nm(E, k); on = _em(E, lid); s = estado.sorte(E, f'terras|entrega|{k}|{r["sai"]}'); ef = []; P = Z.parte('passado')
    if o == 'olhar':
        L = []
        if l.get('tipo') == 'masmorra': v = {x: q for x, q in (l.get('vagantes') or {}).items() if q >= 1}
        else: v = caca.bichos_de(E, lid)
        v = sorted(v, key=lambda x: -v[x]); L += [f"há {_e((estado.especie(x) or {}).get('plural') or (estado.especie(x) or {}).get('nome') or x for x in v[:1 if meia else 3])}"] if v else ['não viu bicho nenhum']
        g = [_nm(E, x) for x, y in _todos(E, 'sumiu') if y['onde'] == lid and x != k]; L += [f'há alguém preso lá: {_e(g)}'] if g and not meia else []
        ds = [d for x, d in _todos(E, 'disputa') if x.split('|')[0] == lid and d['grau'] >= 2]; L += ['há gente de fora armando tenda'] if ds else []
        t = '; '.join(L); return (caderno.aprende(E, de, f'lugar/{lid}@olhado', f'{n}, no Dia {_hoje(E)}: {t}') if de else []), t
    if o == 'riscar':
        f = getattr(P, 'desenha_por', None)
        if f and de: return f(E, k, de, lid, 1 if meia else 1 + s.randint(0, 2), not tem_olho(E, k, 'letra')), 'traz a folha dobrada em quatro'
        return (caderno.aprende(E, de, f'lugar/{lid}@risco', f'o risco de {n}: por onde se entra, e onde não pisar') if de else []), 'traz o caminho riscado num couro'
    if o == 'buscar':
        q = s.randint(1, 3); q = max(1, q // 2) if meia else q; b = r['bem']; ha = veio(E, lid, r['mat']) if r.get('mat') else int(l.get('coleta', {}).get(b, 0)); q = min(q, ha); uma = Z.ano_ef(E, r['mat']) if r.get('mat') else []
        if uma: q = min(q, 1 if Z.ano_cheio(E, r['mat']) is None else 0)      # uma Lendária por ano, venha ela na mão de quem vier
        if q < 1: return [], 'não havia mais nada para tirar'
        ef = tira_ef(E, lid, r['mat'], q) + uma if r.get('mat') else [['lugar', lid, f'coleta.{b}', 'soma', -q]]; esc = 1 if de and q == 3 and gente.afeto(E, k, de)[0] < 40 else 0
        if esc: _mestre(E, f'{n} trouxe {q}, e escondeu {esc}: há de gastar na taverna'); ef.append(['pessoa', k, 'carga.' + b, 'soma', esc])
        return ef + ([['pessoa', de, 'carga.' + b, 'soma', q - esc]] if de else []), f'traz {q - esc} de {estado.nome_bem(b)}'
    if o == 'trazer':
        x = r.get('quem'); su = Z.oc(E, f'sumiu/{x}'); co = Z.oc(E, f'corpo/{x}')
        if su and _vivo(E, x): return _acha_ef(E, x, de, su, por=k), f'traz {_nm(E, x)} pelo braço'
        if co: return _enterra_ef(E, x, de, co), f'traz {_nm(E, x)} coberto com a manta'
        if not _vivo(E, x) or x is None: return [], 'chegou tarde: não havia quem trazer'
        if de and (gente.afeto(E, x, de)[0] < T.ACEITA or meia): return [], f'{_nm(E, x)} ouviu o recado, e não quis vir'
        return ([['pessoa', x, 'lugar', 'poe', _p(E, de)['lugar']]] if de and _p(E, x)['lugar'] != _p(E, de)['lugar'] and not estado.fora(E, x) else []), f'{_nm(E, x)} vem junto'
    if o == 'guardar':
        L = [p['nome'] for p in (_p(E, x) for x in _perto(E, lid, ('mercador', 'caçador', 'aventureiro', 'ladino', 'lenhador', 'mineiro', 'capitão'), raio=1))]; s.shuffle(L); L = L[:1 if meia else s.randint(1, 3)]; b = [d for x, d in _todos(E, 'disputa') if x.split('|')[0] == lid]
        return [], ('viu passar ' + _e(L) if L else 'não passou ninguém') + (', e gente de saco vazio olhando o chão' if b else '')
    n1 = r.get('nivel', 1); sl = (next((x for x in l.get('niveis') or [] if x.get('n') == n1), None) or {}).get('salas') or []; v = [E['lugares'][x] for x in sl if x in E['lugares']]      # descer
    b = sorted({(estado.especie(e) or {}).get('nome') or e for x in v for e, q in (x.get('bichos') or {}).items() if q >= 1}); t = f'são {len(sl)} salas naquele fundo' + ('' if meia else f"; moram ali: {_e(b[:4]) or 'nada, que se veja'}"); ef = caderno.aprende(E, de, f'lugar/{lid}@nivel-{n1}', f'{n}: {t}') if de else []
    if P and de and not meia:                               # o que viu na parede: a marca daquele nível, inteira se ele tem o olho dela
        m = next(((i, m) for i, m in enumerate(P._marcas(lid), 1) if f'{lid}_{m[0]}' in sl and not P._quanto(_p(E, de), lid, i)), None)
        if m: ef += P._marca_ef(E, de, lid, m[0], not tem_olho(E, k, m[1][1])); t += f'. Na parede: {m[1][3]}'.rstrip('.')
    return ef, t


def _rol(E, ef, L):
    """soma a L os efeitos cuja página (poe) ainda não vai no mesmo evento"""
    ja = {json.dumps(x[:4], ensure_ascii=False) for x in L if x[3:4] == ['poe']}; return L + [x for x in ef if x[3:4] != ['poe'] or json.dumps(x[:4], ensure_ascii=False) not in ja]


def _devolve_folha(E, k, de):
    """a folha que esta pessoa levou volta à mão de quem a mandou (a de quem morreu fica com o corpo, até alguém o trazer)"""
    f = (((_p(E, de).get('marca') or {}).get('terras') or {}).get('folhas') or {}) if de else {}
    return [['pessoa', de, f'marca.terras.folhas.{a}', 'poe', dict(x, onde='carga')] for a, x in f.items() if isinstance(x, dict) and x.get('onde') == k]


def _a_regra(E, k, kk, r, s):
    """o lugar com regra faz a conta dele com quem foi: o golpe vira a linha torta; quem tinha ordem de voltar à primeira coisa torta volta no aviso, sem nada. None: passou"""
    I = Z.ida_npc(E, [k], kk, max(1, T.ORDEM[r['ordem']]['no']), r.get('prep') or 0, sorte=s, sai_no_aviso=r['se'] != 'insiste')
    if I['golpe'] or I['morreu'] or I['refem']: return resultado(s, dict(p=-1, morre=0), r['se'])
    return 'nada' if I['aviso'] and r['se'] != 'insiste' else None


def _chega_de_la(E, k, r):
    """o dia da volta: um dado, e o que ele disse"""
    import estado, gente, caderno, noticias
    lid = r['lid']; de = r.get('de') if _vivo(E, r.get('de')) else None; n = _nm(E, k); h = _hoje(E); s = estado.sorte_fixa(E, f'terras|manda|{k}|{r["sai"]}'); se = r['se']; on = _em(E, lid); tira = [Z.oc_ef(f'manda/{k}', None)]; casa = _p(E, k)['lugar']
    x = 'meia' if r.get('tarde') else resultado(s, dict(p=r['p'], morre=r['morre']), se)
    if x in ('trouxe', 'meia') and not r.get('tarde') and (kk := Z.regra(E, lid)) in Z.REGRA and kk not in T.SEM_GOLPE: x = _a_regra(E, k, kk, r, s) or x
    if x == 'meia' and not r.get('tarde'): _ap(E, [Z.oc_ef(f'manda/{k}', dict(r, volta=h + 1, tarde=1))], '(segredo do Mestre) alguém se atrasa'); return
    if x == 'morreu':
        ef = tira + _volta_ef(k) + [['pessoa', k, 'lugar', 'poe', lid], ['pessoa', k, 'estado', 'poe', 'morto']] if E['lugares'][lid].get('tipo') != 'sala' else tira + _volta_ef(k) + [['pessoa', k, 'estado', 'poe', 'morto']]
        luto = dict(dia=h + s.randint(*T.FAMILIA['vem']), de=de, onde=lid, casa=casa, diz=r['diz'])
        _ap(E, ef + ([Z.oc_ef(f'luto/{k}', luto), Z.oc_ef(f'corpo/{k}', dict(onde=lid, dia=h, casa=casa))] if de else []) + noticias.nova(E, casa, f'{n} foi {_ao(E, lid)} e não volta: acharam o que sobrou', 2 if de else 1, ja=ef), f'{n} morre {on}', onde=casa, quem=[k])
        if de: _nota(E, f'{n} não volta {estado.de(E, lid)}. Quem traz a notícia traz também a bota.')
        return
    if x == 'sumiu':
        _ap(E, tira + _some_ef(E, k, lid) + [Z.oc_ef(f'sumiu/{k}', dict(onde=lid, dia=h, de=de, vila=r.get('vila'), diz=r['diz'], casa=casa, folha=r.get('folha', 0)))], f'(segredo do Mestre) {n} não voltou {estado.de(E, lid)}', quem=[k])
        if de: _nota(E, f'Era hoje, e {n} não veio. O último lugar que se sabe: {E["lugares"][lid]["nome"]}. Dá para aguentar uns {T.PROCURA} dias: ir lá e procurar, ou mandar quem procure.')
        elif (eu := Z.eu(E)): _familia_procura(E, k, lid, eu)
        return
    foi = dict((_p(E, k).get('marca') or {}).get('terra_foi') or {}); foi[lid] = foi.get(lid, 0) + 1; ef = tira + _volta_ef(k) + _devolve_folha(E, k, de) + [['pessoa', k, 'marca.terra_foi', 'poe', foi]] + caderno.aprende(E, k, f'lugar/{lid}', 'esteve lá'); fala = ''
    if x in ('trouxe', 'meia'):
        e2, fala = _entrega(E, k, r, x == 'meia'); ef = _rol(E, e2, ef); fala = ('um dia mais tarde, e com metade: ' if x == 'meia' else '') + fala
        if de: ef += gente.lembra(E, k, de, 'mandou-me longe, e paguei a palavra', 1)
    elif x == 'ferido': ef += [['ferida', k, 'abre', s.choice(['pernas', 'braços', 'tronco']), False]] + _pv_ef(E, k, .5); fala = 'volta sem nada, e ' + _dela(E, k, 'ferido', 'ferida')
    else: fala = 'volta sem nada' + (', e largou o que levava' if se == 'larga' else '') + ': ' + s.choice(['a trilha acabou num barranco novo', 'havia fogo aceso, e não era de amigo', 'ouviu passos três noites, e não quis a quarta', 'a chuva levou o caminho'])
    if de and r['diz'] == 'nada': ef += _mentiu(E, k, ef)
    if de and r.get('folha') and _anota(E, k) and x != 'nada':
        ef += [Z.oc_ef(f'copiou/{k}', dict(lid=lid, dia=h))]; _mestre(E, f'{n} copiou a folha {estado.de(E, lid)} antes de a devolver')
    if de: ef += _cobica(E, de, r)
    _ap(E, ef, f'{n} volta {estado.de(E, lid)}: {x}', tipo='servico', onde=casa, quem=[k] + [de] * bool(de))
    if de: _nota(E, f'{n} voltou {estado.de(E, lid)}: {fala}.')


def _anota(E, k): al = _mod('alma'); return bool(al) and ((al.de(E, k) or {}).get('segredo') or {}).get('k') == 'anota'


def _mentiu(E, k, ja=()): lv = _mod('lacos_var'); return lv.farpa_ef(E, k, 'mentira', ja=ja) if lv else []


def _cobica(E, de, r):
    """quem foi buscar coisa boa sabe onde ela fica: a cobiça sobe 1 (área 1)"""
    if not r.get('mat'): return []
    f = getattr(_mod('materiais'), 'cobica_ef', None); return f(E, de, r['mat'], 1) if f else []


def _acha_ef(E, k, eu, s, por=None):
    """achado a tempo: volta ferido, e deve a vida a quem o buscou"""
    import gente
    n = _nm(E, k); ef = _volta_ef(k) + _devolve_folha(E, k, eu) + [Z.oc_ef(f'sumiu/{k}', None), ['ferida', k, 'abre', 'pernas', False]] + _pv_ef(E, k, .6)
    if eu and _vivo(E, eu):
        ef += gente.lembra(E, k, eu, 'foi quem não me deixou lá', 5)
        ef += _mod('lacos_var').grato_ef(E, k, 3, 'não me deixou onde eu tinha ficado', ja=ef) if _mod('lacos_var') else []
        for x in gente.parentes(E, k)[:4]:
            if x != eu: ef += gente.lembra(E, x, eu, f'trouxe {n} de volta', 3)
    return ef


def _enterra_ef(E, k, eu, c):
    import gente
    ef = [Z.oc_ef(f'corpo/{k}', None)] + _devolve_folha(E, k, eu)
    for x in _casa(E, k): ef += gente.lembra(E, x, eu, f'trouxe {_nm(E, k)} para casa', 3) if eu else []
    return ef


def _casa(E, k):
    """os da casa de alguém: os parentes vivos dela, e quem tem o mesmo sobrenome de casa"""
    import gente
    c = _p(E, k).get('casa'); return sorted(set(gente.parentes(E, k)) | ({x for x, p in E['gente'].items() if c and p.get('casa') == c and p.get('estado') == 'vivo'} - {k}))


def _some_dia7(E, k, s):
    """o sétimo dia: metade não volta; a outra volta só, com um medo novo; da toca, quem prende manda o preço"""
    import estado, gente, noticias
    r = estado.sorte_fixa(E, f'terras|setimo|{k}|{s["dia"]}'); n = _nm(E, k); lid = s['onde']; de = s.get('de') if _vivo(E, s.get('de')) else None; h = _hoje(E); casa = _p(E, k)['lugar']; tira = [Z.oc_ef(f'sumiu/{k}', None)]; l = E['lugares'].get(lid) or {}
    if r.random() < T.PROCURADO_NO_DIA_7:
        ef = tira + _volta_ef(k) + [['pessoa', k, 'estado', 'poe', 'morto']]
        _ap(E, ef + ([Z.oc_ef(f'luto/{k}', dict(dia=h + r.randint(*T.FAMILIA['vem']), de=de, onde=lid, casa=casa, diz=s.get('diz', 'pouco'))), Z.oc_ef(f'corpo/{k}', dict(onde=lid, dia=h, casa=casa))] if de else []) + noticias.nova(E, casa, f'pararam de procurar {n}', 2 if de else 1, ja=ef), f'{n} não voltou', onde=casa, quem=[k])
        if de: _nota(E, f'Pararam de procurar {n}.')
        return
    ef = tira + _volta_ef(k) + _devolve_folha(E, k, de) + _pv_ef(E, k, .6); a = (_p(E, k).get('marca') or {}).get('alma')
    if isinstance(a, dict) and a.get('v'): ef.append(['pessoa', k, 'marca.alma', 'poe', dict(a, m=['fechado' if l.get('tipo') in ('masmorra', 'sala') or l.get('habitat') == 'caverna' else 'escuro', None])])
    if de and s.get('diz') == 'nada': ef += _mentiu(E, k, ef)
    preso = l.get('molde') == 'toca'; mais = [['pessoa', k, 'moedas', 'soma', -(v := min(20, _p(E, k)['moedas'])) if preso else 0], ['estoque', casa, 'prata', 'soma', v]] if preso and _p(E, k)['moedas'] and casa in E['lugares'] else []
    t = f'{n} voltou por conta própria' + (': pagou a quem o prendia, e não diz quanto' if mais else ', sem forças para contar')
    _ap(E, ef + mais + noticias.nova(E, casa, t, 1, ja=ef), t, onde=casa, quem=[k])
    if de: _nota(E, t + '. Dorme com a luz acesa.')


def _familia_procura(E, k, lid, eu):
    """alguém que o MUNDO mandou não voltou: a família pergunta à porta dele, se há vez na caixa"""
    import caixa, estado
    L = [x for x in _casa(E, k) if not estado.fora(E, x)]
    if not L or len(caixa.abertos(E)) >= 5: return
    h = _hoje(E); n = _nm(E, k)
    caixa.nova(E, L[0], f"que procurem {n}, que foi {_ao(E, lid)} e não voltou", h + T.PROCURA, {'a': f'ir atrás (até o Dia {h + T.PROCURA}; lá: `terras.py busca {k}`)', 'b': 'não posso'}, {'a': [Z.oc_ef(f'prometi/{k}', h)], 'b': []}, 'b', motivo=f'{n} aguenta uns {T.PROCURA} dias, se aguentar')


def _luto(E, k, r):
    """a família de quem ele mandou e não voltou vem à porta: três saídas"""
    import caixa, contrato, gente, estado
    de = r['de']; L = [x for x in _casa(E, k) if not estado.fora(E, x)]
    if not _vivo(E, de) or de != Z.eu(E) or not L: _ap(E, [Z.oc_ef(f'luto/{k}', None)], '(segredo do Mestre) ninguém veio à porta'); return
    if len(caixa.abertos(E)) >= M.CAIXA_MAX: return
    x = L[0]; n = _nm(E, k); soldo = int(math.ceil(contrato.diaria(E, k) * T.FAMILIA['luto'])); fecha = sorted(set(Z.oc(E, 'porta_fechada') or []) | set(L))
    boa = [y for z in L[:6] for y in gente.lembra(E, z, de, f'pagou por {n} sem que se pedisse duas vezes', 2)]; ma = [y for z in L for y in [['pessoa', z, f'afeto.{de}', 'soma', dict(a=-T.FAMILIA['soldo'], r=0)]] + gente.lembra(E, z, de, f'mandou {n} e não abriu a porta', -3)]
    me = [y for z in L[:6] if r.get('diz') == 'nada' for y in _mentiu(E, z)]
    ef = {'a': [['pessoa', de, 'moedas', 'soma', -soldo], ['pessoa', x, 'moedas', 'soma', soldo]] + boa, 'b': [Z.oc_ef(f'corpo/{k}', dict(onde=r['onde'], dia=_hoje(E), casa=r.get('casa'), ate=_hoje(E) + T.FAMILIA['prazo'], prometeu=1))], 'c': ma + [Z.oc_ef('porta_fechada', fecha)]}
    if caixa.nova(E, x, f'que você responda por {n}, que foi {_ao(E, r["onde"])} a seu mando', _hoje(E) + T.FAMILIA['prazo'], {'a': f'pagar {soldo} de prata: sessenta dias de soldo', 'b': f'ir buscar o corpo, ou mandar quem o traga (`terras.py busca {k}`, lá)', 'c': 'não abrir a porta'}, ef, 'c', motivo='a casa de quem não voltou', mais=[Z.oc_ef(f'luto/{k}', None)] + me): _nota(E, f'Batem à porta: é a casa de {n}.')


def _mundo_manda(E):
    """uma vez por semana, 1 em 12: alguém do mundo desce a uma das masmorras, pela mesma conta e sem tela"""
    import estado
    r = estado.sorte(E, 'terras|o mundo manda')
    if r.random() >= 1 / T.MUNDO_MANDA: return
    ms = sorted(k for k, l in E['lugares'].items() if l.get('tipo') == 'masmorra' and not l.get('limpa'))
    if not ms: return
    m = r.choice(ms); L = _perto(E, m, ('aventureiro', 'caçador', 'ladino', 'guarda', 'mineiro', 'mago'), raio=3)
    if not L: return
    k = r.choice(L[:12]); se = r.choice(sorted(T.SE)); b = _blocos_ate(E, _p(E, k)['lugar'], m)
    if not b: return
    c = conta(E, k, 'descer', m, 1, se, 'tudo'); h = _hoje(E); ds = max(1, math.ceil((2 * b[0] + 2) / T.BLOCOS_DIA))
    _ap(E, _some_ef(E, k, m) + [Z.oc_ef(f'manda/{k}', dict(ordem='descer', lid=m, sai=h, volta=h + ds, se=se, diz='tudo', p=round(c['p'], 3), morre=round(c['morre'], 4), nivel=1, vila=b[1], casa=_p(E, k)['lugar']))], f'(segredo do Mestre) mandam {_nm(E, k)} {_ao(E, m)}', onde=_p(E, k)['lugar'], quem=[k])


def _cmd_manda(E, pid, pos, op):
    _so(op, 'se', 'diz', 'leva', 'bem', 'dias')
    x = [y for y in pos if y != 'vai']
    if len(x) < 3: _nao('`manda PESSOA ORDEM LUGAR [se=volta|insiste|larga] [diz=tudo|pouco|nada] [leva=folha,cura:N,prata:N] [dias=N] [vai]`. As ordens: ' + ' · '.join(f'{k} (traz {v["traz"]})' for k, v in T.ORDEM.items()))
    return '\n'.join(manda(E, x[0], x[1], ' '.join(x[2:]), vai='vai' in pos or op.get('vai'), **op))


def _fora_linhas(E, pid):
    import estado
    h = _hoje(E); L = [f"{_nm(E, k)}: {r['ordem']}, {_em(E, r['lid'])}; volta no Dia {r['volta'] if not r.get('tarde') else r['volta'] - 1} ({_pc(r['p'])}); {T.SE[r['se']]['diz']}" for k, r in _todos(E, 'manda') if r.get('de') == pid]
    return L + [f"{_nm(E, k)} não voltou {estado.de(E, s['onde'])}: aguenta, se aguentar, até o Dia {s['dia'] + T.PROCURA}" for k, s in _todos(E, 'sumiu') if s.get('de') == pid or Z.oc(E, f'prometi/{k}')] + [f"{_nm(E, k)} ficou {_em(E, c['onde'])}: você prometeu trazê-lo até o Dia {c['ate']}" for k, c in _todos(E, 'corpo') if c.get('prometeu')]


def _cmd_fora(E, pid, pos, op): _so(op); return '\n'.join(_fora_linhas(E, pid) or ['Não há ninguém fora a seu mando.'])


def _cmd_busca(E, pid, pos, op):
    """ir em pessoa ao último lugar sabido: um bloco de procura (o corpo que se prometeu também)"""
    import ato, estado
    k = next((x for x in pos if x in E['gente']), None) or _nao('buscar quem? (`terras.py fora` diz quem falta)')
    s = Z.oc(E, f'sumiu/{k}'); c = Z.oc(E, f'corpo/{k}'); r = s or c
    if not (s and (s.get('de') == pid or Z.oc(E, f'prometi/{k}') or s.get('porque')) or c): _nao(f'{_nm(E, k)} não falta a ninguém, que se saiba')
    if not _la(E, pid, r['onde']): _nao(f"foi {_em(E, r['onde'])} que se soube {_dela(E, k, 'dele', 'dela')} por último: é lá que se procura")
    _so(op); _anda(E); _, pq = ato.passa(E, pid, 1, 'investigar', esforco='leve', texto=f'{_nm(E, pid)} procura {_nm(E, k)} {_em(E, r["onde"])}')
    if not _vivo(E, pid): return f'{_nm(E, pid)} não aguentou a procura.'
    s = Z.oc(E, f'sumiu/{k}')                                # a virada do dia pode ter corrido neste bloco
    if s and _vivo(E, k):
        _ap(E, _acha_ef(E, k, pid, s) + [Z.oc_ef(f'prometi/{k}', None)], f'{_nm(E, pid)} acha {_nm(E, k)} {_em(E, s["onde"])}', tipo='investigar', onde=s['onde'], quem=[pid, k]); return f"{_nm(E, k)} está atrás de uma pedra, com a perna atada no próprio cinto. Demora a acreditar que é você. {_dela(E, k, 'Ele', 'Ela')} vive, e não vai esquecer quem veio."
    if (c := Z.oc(E, f'corpo/{k}')): _ap(E, _enterra_ef(E, k, pid, c), f'{_nm(E, pid)} traz o corpo de {_nm(E, k)}', tipo='investigar', onde=c['onde'], quem=[pid]); return f'O que ficou de {_nm(E, k)} cabe na manta. A casa vai ter onde pôr a pedra.'
    return f'{_nm(E, k)} já não está aqui.'


# ---------- o teto que cai (§6) ----------
_VERBO = [0]                          # dentro de um verbo daqui, a tranca se cala
def _teto(E): s = Z.oc(E, 'soterra'); return s if isinstance(s, dict) else None
def _fechado(E, lid): l = E['lugares'].get(lid) or {}; m = E['lugares'].get(l.get('masmorra')) or l; return l.get('habitat') == 'caverna' or m.get('habitat') == 'caverna' or m.get('molde') == 'mina'


def bateu(E, pid, lid, margem, escorado=False, cat=1):
    """bateu num veio, debaixo de pedra, e falhou por `margem`. Sem escora e por 10 ou mais: primeiro o pó; da outra vez, o teto"""
    import estado
    if not Z.vale(E) or escorado or margem < T.SOTERRA['erro'] or not _fechado(E, lid) or _teto(E): return []
    s = Z.oc(E, f'teto/{lid}'); a = estado.agora(E)
    if not isinstance(s, int) or a <= s or a - s > T.SOTERRA['vale'] * M.BLOCOS_DIA:
        _ap(E, [Z.oc_ef(f'teto/{lid}', a)], 'pó em linha no teto', onde=lid, quem=[pid]); return ['Um fio de pó desce do teto, em linha, de uma parede à outra. A pedra avisou. (Escorar custa 1 de madeira; bater outra vez sem escora é com você.)']
    m = (_p(E, pid).get('marca') or {}); com = [c for c in ((m.get('caca') or {}).get('com') or (m.get('masmorra') or {}).get('com') or []) if _vivo(E, c)]
    return soterra(E, pid, lid, [pid] + com, cat)


def soterra(E, pid, lid, pids, cat=1):
    """o teto cai sobre `pids`: quem falha na Agilidade leva a metade do golpe e fica do lado de dentro"""
    import teste, estado
    S = T.SOTERRA
    if not Z.vale(E) or _teto(E): return []
    pids = [k for k in dict.fromkeys(pids) if _vivo(E, k)]; L = ['O teto vem inteiro, e sem barulho até tocar o chão.']; dentro = []; ef = []
    for k in pids:
        r = teste.rola(E, f'sair de baixo do teto {_em(E, lid)}', 'Agilidade', S['agilidade'], quem=k); L.append(teste.diz(E, r))
        if not r['passou']: dentro.append(k); ef += _pv_ef(E, k, S['golpe'] * S['meio'])
    if not dentro: _ap(E, ef + [Z.oc_ef(f'teto/{lid}', None)], f'o teto cai {_em(E, lid)}, e ninguém fica', onde=lid, quem=pids); return L + ['Todos estão do lado de fora, brancos de pó, contando-se uns aos outros.']
    eu = Z.eu(E); fora = [k for k in pids if k not in dentro]; d = dict(lid=lid, dentro=dentro, fora=fora, falta=S['falta'], folego=S['folego'], t=estado.agora(E), n=0, ouviram=int(bool(fora)))
    for k in dentro:
        if k != eu: ef += _some_ef(E, k, lid) if not estado.fora(E, k) else []
    _ap(E, ef + [Z.oc_ef('soterra', d), Z.oc_ef(f'teto/{lid}', None)], f'o teto cai {_em(E, lid)} com {_s(len(dentro), "pessoa")} dentro', onde=lid, quem=pids)
    return L + [f'{_e(_nm(E, k) for k in dentro)}: do lado de dentro.'] + _teto_diz(E, eu, d)


def _teto_diz(E, eu, d):
    """o que ele sabe da pedra: na primeira vez, com as regras; depois, só a conta"""
    f = f"{d['folego']:g}".replace('.', ','); p = _s(math.ceil(d['falta']), 'bloco')
    if eu in d['dentro']:
        L = [(f"Escuro, e o ar é o que há: dá para {f} blocos de gente quieta e acordada. Entre você e o dia, {p} de entulho" if not d['n'] else f'Ar para {f} blocos; {p} de entulho') + (', e há quem cave do outro lado.' if d['fora'] or d['ouviram'] else '. Ainda ninguém sabe.')]
        return L + (['`terras.py soterrado bate` (dois toques, dois toques: chama quem ouça, e depois tira 2; gasta 1 de ar) · `cava` (tira 1; gasta 2) · `cala` (gasta metade) · com `escuro` no fim, a luz apagada: 1 de ar a menos, e ninguém vê nada'] if not d['n'] else ['`terras.py soterrado bate|cava|cala` (com `escuro`, 1 de ar a menos)'])
    L = [f"{_s(len(d['dentro']), 'pessoa')} do outro lado da pedra, e ar para uns {f} blocos. Faltam {p} de um homem cavando" + ('; até quatro cavam juntos, e anão vale dois.' if not d['n'] else '.')]
    return L + ([f'`terras.py soterrado cava` (1 bloco; com `escora`, gasta 1 de madeira, tira mais 1 e segura o que está em cima; sem escora, 1 em 6 de cair mais {T.SOTERRA["mais"]})'] if not d['n'] else ['`terras.py soterrado cava [escora]`'])


@G.em('ato.tranca', ordem=30)
def _tranca(E):
    """soterrado, ele não faz mais nada: ou bate, ou cava, ou cala"""
    d = _teto(E) if Z.vale(E) else None; eu = Z.eu(E)
    return None if not d or _VERBO[0] or eu not in d['dentro'] else f"há {_s(math.ceil(d['falta']), 'bloco')} de pedra entre {_nm(E, eu)} e qualquer outra coisa: `terras.py soterrado bate|cava|cala`"


def _bracos(E, ks): return sum((T.SOTERRA['anao'] if 'anão' in str(_p(E, k).get('povo') or '') else 1) for k in ks if _vivo(E, k))


def _livra(E, d, por=None):
    """o entulho abriu: todos saem, e quem veio ajudar é lembrado"""
    import gente, noticias, caixa
    eu = Z.eu(E); ef = [Z.oc_ef('soterra', None)]; viv = [k for k in d['dentro'] if _vivo(E, k)]; L = []
    for k in viv:
        if k != eu and (_p(E, k).get('marca') or {}).get('some'): ef += _volta_ef(k)
    if por == eu and eu:
        for k in viv: ef += gente.lembra(E, k, eu, 'cavou até me achar', 4)
        if d.get('mina'): ef += [['pessoa', eu, 'fama', 'soma', T.MINA['fama']]]
    v = d.get('vila'); t = (f"{_nm(E, eu)} tirou {_e(_nm(E, k) for k in viv)} de baixo da pedra {_em(E, d['lid'])}" if por == eu else f"saíram vivos {_em(E, d['lid'])}: {_e(_nm(E, k) for k in viv)}") if viv else ''
    if v and t: ef += noticias.nova(E, v, t, 3, ja=ef)
    _ap(E, ef, t or 'o entulho abre', onde=d['lid'], quem=viv + [eu] * bool(eu))
    if d.get('preco') and eu in d['dentro'] and _vivo(E, d['preco']):
        k = d['preco']; p = T.SOTERRA['preco']; caixa.nova(E, k, f'{p} de prata: foi {_dela(E, k, "ele", "ela")} quem cavou', _hoje(E) + 14, {'a': f'pagar os {p}', 'b': 'dizer que não pediu'}, {'a': [['pessoa', eu, 'moedas', 'soma', -p], ['pessoa', k, 'moedas', 'soma', p]] + gente.lembra(E, k, eu, 'pagou o que me devia, e sem cara feia', 2), 'b': [['pessoa', eu, 'fama', 'soma', -3]] + gente.lembra(E, k, eu, 'cavei para ele, e ele disse que não pediu', -2)}, 'b', motivo='o preço de quem ajuda sem gostar'); L.append(f'A mão que puxa você é a de {_nm(E, k)}. Não solta logo. "Depois a gente conversa", diz.')
    return L


def _acaba_ar(E, d):
    """o ar acabou para quem ficou"""
    eu = Z.eu(E); viv = [k for k in d['dentro'] if _vivo(E, k)]; import noticias
    ef = [Z.oc_ef('soterra', None)] + [x for k in viv for x in ([['pessoa', k, 'marca.some', 'poe', None]] if (_p(E, k).get('marca') or {}).get('some') else []) + [['pessoa', k, 'estado', 'poe', 'morto']]]; v = d.get('vila') or (_povoados(E, d['lid']) or [(None, 0)])[0][0]
    _ap(E, ef + (noticias.nova(E, v, f'a pedra não devolveu {_e(_nm(E, k) for k in viv)}, {_em(E, d["lid"])}', 3, ja=ef) if v else []), f'o ar acaba {_em(E, d["lid"])}', onde=d['lid'], quem=viv)
    return [f'O ar acaba. {_e(_nm(E, k) for k in viv)}: a pedra não devolve.']


def _socorro(E, d):
    """quem bate é ouvido: vem gente da vila mais perto. Um desafeto dele também pode vir, e põe preço"""
    import estado, gente
    eu = Z.eu(E); v = _povoados(E, d['lid'])
    if not v or v[0][1] > 3: return d, []
    vila = v[0][0]; r = estado.sorte_fixa(E, f'terras|socorro|{d["lid"]}|{d["t"]}'); L = [k for k, p in sorted(E['gente'].items()) if p.get('estado') == 'vivo' and p.get('lugar') == vila and not p.get('jogador') and p.get('papel') not in ('criança', 'senhor', 'nobre') and k not in d['dentro'] and not estado.fora(E, k)]
    ruins = [k for k in L if gente.degrau(E, k, eu)[1] or gente.degrau(E, k, eu)[0] == 'inimigo']; r.shuffle(L); q = L[:T.SOTERRA['ajuda']]
    if ruins and r.random() < .5: q = [ruins[0]] + [k for k in q if k != ruins[0]][:1]; d = dict(d, preco=ruins[0])
    return dict(d, ouviram=1, fora=d['fora'] + q), (['Do outro lado, muito longe, alguém bate de volta: dois toques.'] if q else [])


def _cmd_soterrado(E, pid, pos, op):
    import ato, estado
    d = _teto(E) or _nao('não há ninguém debaixo de pedra, que se saiba'); S = T.SOTERRA; eu = pid; a = next((x for x in pos if x in ('bate', 'bater', 'cava', 'cavar', 'cala', 'calar')), None); escuro = 'escuro' in pos or 'apaga' in pos; escora = 'escora' in pos or op.get('escora')
    _so(op, 'escora')
    if not a: return '\n'.join(_teto_diz(E, eu, d))
    _VERBO[0] += 1
    try: _anda(E)
    finally: _VERBO[0] -= 1
    a = {'bater': 'bate', 'cavar': 'cava', 'calar': 'cala'}.get(a, a); d = dict(d); L = []
    if eu in d['dentro']:
        n, ar, t = T.GESTO[a]; ar = max(.5, ar - 1) if escuro else ar
        if a == 'cala' and sum(1 for k in d['dentro'] if _vivo(E, k)) < 2: ar = .5
        _VERBO[0] += 1
        try: ato.passa(E, eu, 1, 'esperar', esforco='pesado' if a == 'cava' else 'nada', texto=f'{_nm(E, eu)}, debaixo da pedra: {a}', para=False)
        finally: _VERBO[0] -= 1
        if not _vivo(E, eu): return f'{_nm(E, eu)} não saiu.'
        L.append(t); d['n'] += 1; d['folego'] = round(d['folego'] - ar, 2)
        if a == 'bate' and not d['ouviram']: d, x = _socorro(E, d); L += x or ['Ninguém bate de volta. Por aqui não passa ninguém.']
        elif a == 'bate': d['falta'] -= n
        elif a == 'cava': d['falta'] -= n
        if d['fora']: d['falta'] -= min(S['cavam'], _bracos(E, d['fora'])) if d['n'] > 1 else 0
    else:
        if not _la(E, eu, d['lid']) and estado.onde(E, eu) != d.get('vila'): _nao(f"é {_em(E, d['lid'])} que se cava")
        if a != 'cava': _nao('daqui de fora, só cavando')
        tem = _gasta_ef(E, eu, 'madeira', 1) if escora else None
        if escora and tem is None: _nao('não há madeira para escorar')
        com = [k for k in d['fora'] if k != eu and _vivo(E, k)]; n = min(S['cavam'], _bracos(E, [eu] + com))
        _VERBO[0] += 1
        try: ato.passa(E, eu, 1, 'servico', esforco='pesado', texto=f'{_nm(E, eu)} cava {_em(E, d["lid"])}', para=False, mais=lambda i: tem or [])
        finally: _VERBO[0] -= 1
        d2 = _teto(E)
        if not d2: return 'Quando a última pedra sai, já é tarde, ou já saíram pelo outro lado.'
        d = dict(d2); d['falta'] -= n + bool(tem); d['n'] += 1; d['folego'] = round(d['folego'] - (.5 if len(d['dentro']) > 1 else 1), 2); L.append(f'{_cap(_s(n, "par"))} de braços contra a pedra.' if n > 1 else 'Pedra por pedra, passada para trás.')
        if not tem and estado.sorte(E, f'terras|cai mais|{d["n"]}').random() < S['cai']: d['falta'] += S['mais']; L.append('Um estalo, e o que estava em cima desce: mais dois blocos de entulho.')
        d['por'] = 1
    d['t'] = estado.agora(E) if 't0' not in d else d['t']
    if d['falta'] <= 0: return '\n'.join(L + ['A pedra cede, e entra luz.'] + _livra(E, d, por=eu if eu not in d['dentro'] else None))
    if d['folego'] <= 0: return '\n'.join(L + _acaba_ar(E, d))
    _ap(E, [Z.oc_ef('soterra', d)], '(segredo do Mestre) a pedra, bloco a bloco', onde=d['lid'], quem=[eu]); return '\n'.join(L + _teto_diz(E, eu, d))


def _mina_cai(E):
    """uma vez por ano, em qualquer mina ou gruta, três a seis presos e o sino da vila tocando. O dia do ano sai da semente"""
    import estado, noticias
    h = _hoje(E); ano = (h - 1) // M.ANO
    if Z.oc(E, 'mina_ano') == ano or _teto(E): return
    r = estado.sorte_fixa(E, f'terras|a mina do ano|{ano}'); 
    if (h - 1) % M.ANO < r.randint(30, 330): return
    ms = [(k, v[0][0]) for k, l in sorted(E['lugares'].items()) if l.get('tipo') in ('ermo', 'masmorra') and _fechado(E, k) and (v := _povoados(E, k))]
    if not ms: return
    m, vila = r.choice(ms); L = [k for k in _perto(E, m, ('mineiro', 'lavrador', 'lenhador', 'ferreiro', 'guarda', 'caçador', 'aventureiro', 'mercador'), raio=1)]; r.shuffle(L); L = L[:r.randint(*T.MINA['gente'])]
    if len(L) < T.MINA['gente'][0]: _ap(E, [Z.oc_ef('mina_ano', ano)], '(segredo do Mestre) neste ano, mina nenhuma'); return
    d = dict(lid=m, dentro=L, fora=[], falta=T.SOTERRA['falta'], folego=T.SOTERRA['folego'], t=estado.agora(E), n=0, ouviram=1, vila=vila, mina=1, t0=estado.agora(E)); ef = [x for k in L for x in _some_ef(E, k, m)] + [Z.oc_ef('soterra', d), Z.oc_ef('mina_ano', ano)]
    t = f'o teto caiu {_em(E, m)} com {_s(len(L), "pessoa")} dentro: {_e(_nm(E, k) for k in L)}. O sino de {E["lugares"][vila]["nome"]} não para'
    _ap(E, ef + noticias.nova(E, vila, t, 3, ja=ef), t, onde=vila, quem=L)
    eu = Z.eu(E); import regiao
    if eu and regiao.saltos(E, vila).get(_p(E, eu)['lugar'], 9) <= 1: _nota(E, f'{_cap(t)}. Quem cava, cava nestes dois dias (`terras.py soterrado cava`, lá).')


def _teto_anda(E):
    """o que ele não vê também se resolve: a mina do ano, em dois dias; o companheiro soterrado de quem foi embora"""
    import estado, noticias
    d = _teto(E); eu = Z.eu(E)
    if not d or (eu in d['dentro'] and _vivo(E, eu)): return
    if estado.agora(E) - (d.get('t0') or d['t']) < T.MINA['blocos'] - 2: return
    r = estado.sorte_fixa(E, f'terras|a pedra|{d["lid"]}|{d["t"]}'); L = [k for k in d['dentro'] if _vivo(E, k)]; p = T.MINA['salva'] + (.35 if d.get('por') else 0); s = [k for k in L if r.random() < p]; m = [k for k in L if k not in s]; v = d.get('vila') or (_povoados(E, d['lid']) or [(None, 0)])[0][0]
    ef = [Z.oc_ef('soterra', None)] + [x for k in L for x in _volta_ef(k)] + [['pessoa', k, 'estado', 'poe', 'morto'] for k in m]; t = (f'tiraram vivos {_e(_nm(E, k) for k in s)}' if s else 'não tiraram ninguém vivo') + f' {_em(E, d["lid"])}' + (f'; {_e(_nm(E, k) for k in m)} ficou' if len(m) == 1 else f'; ficaram {_e(_nm(E, k) for k in m)}' if m else '')
    _ap(E, ef + (noticias.nova(E, v, t, 3, ja=ef) if v else []), t, onde=v, quem=L)


@G.em('coleta.depois', ordem=60)
def _depois_da_coleta(E, pid, lid):
    """a coleta de um VEIO que falhou feio, debaixo de pedra; a terra comum do ermo nunca cai. E as duas bocas do Passo voltam a dizer a mesma conta"""
    if not Z.vale(E): return []
    _espelha(E); s = (_p(E, pid).get('marca') or {}).get('caca')
    if not isinstance(s, dict) or str(s.get('alvo')).split(':')[0] not in T.QUEM_QUER: return []
    r = next((x for x in reversed(E['turno'].get('dados') or []) if x['quem'] in (pid, s.get('tira'))), None)
    return bateu(E, pid, lid, r['contra'] - r['total'], bool(s.get('escora')), _cat(str(s['alvo']).split(':')[0])) if r and not r['passou'] else []


# ---------- os achados de estrada (§10) ----------
def _veio_achado(E, k): x = Z.oc(E, f'achado/{k}'); return x if isinstance(x, int) else None      # a verdade dele, se ainda está na estrada
def _cabe(E, pid, v, onde):
    l = E['lugares'][v['estrada']]; p = l.get('perigo', 1); g = l.get('longe', 1)
    return {'*': True, 'perigo<=2': p <= 2, 'perigo>=2': p >= 2, 'longe>=3': g >= 3, 'andou': v['estrada'] in ((_p(E, pid).get('marca') or {}).get('andou') or []), 'noite': E['relogio']['bloco'] in M.ESCUROS}[onde]


def _conhecidos(E, pid):
    """quem cabe na tábua da cova: vivo, gosta um pouco dele, e os dois se falaram neste mês"""
    import gente
    h = _hoje(E); return sorted(k for k, p in E['gente'].items() if p.get('estado') == 'vivo' and not p.get('jogador') and (p.get('afeto') or {}).get(pid) and 10 <= gente.afeto(E, k, pid)[0] <= 60 and any(m.get('de') == pid and h - m.get('dia', -99) <= 30 for m in p.get('memoria') or []))


def _serve(E, pid, v, k):
    A = T.ACHADOS[k]
    if _veio_achado(E, k) is None or not _cabe(E, pid, v, A['onde']): return False
    if k == 'cova': return bool(_conhecidos(E, pid))
    if k == 'procissao':
        import regiao
        c = [x for x, l in E['lugares'].items() if l.get('tipo') == 'ermo' and l.get('nome', '').startswith('a Charneca')]; c = c[0] if c else None
        return bool(c) and min((regiao.saltos(E, x).get(v['sai'], 9) for x, _ in _povoados(E, c)), default=9) <= 3
    return True


@G.em('viagem.bloco', ordem=40)
def _no_bloco(E, pid, v):
    """um bloco sem encontro: talvez um achado. O primeiro do save espera a vez das novidades; os outros, só a distância entre eles"""
    import estado
    if not Z.vale(E) or pid != Z.eu(E) or Z.oc(E, 'achado_em') or v.get('fase') != 'anda': return []
    h = _hoje(E); u = Z.oc(E, 'achado_ult'); ef = []
    if u is None:
        if not _serve(E, pid, v, T.PRIMEIRO): return []
        if not Z.vez(E): _ap(E, Z.espera_ef(E), '(segredo do Mestre) a estrada espera a vez dela'); return []
        k = T.PRIMEIRO; ef = Z.vez_ef(E, 'achado')
    else:
        r = estado.sorte(E, f"terras|achado|{h}|{E['relogio']['bloco']}")
        if h - u < T.ACHADO['vao'] or r.random() >= T.ACHADO['chance']: return []
        L = [x for x in T.ACHADOS if _serve(E, pid, v, x)]
        if not L: return []
        k = r.choice(L)
    vd = _verdade(E, k); a = dict(k=k, v=vd, dia=h, estrada=v['estrada'], vila=v['para'], de=v['sai'])
    if k == 'cova': a['con'] = estado.sorte_fixa(E, 'terras|cova').choice(_conhecidos(E, pid))
    if k == 'crianca': a['preco'] = _preco(E)
    com = [c for c in v.get('com', []) if _vivo(E, c)]; o = next((x for x in [pid] + com if tem_olho(E, x, T.ACHADOS[k]['olho'])), None)
    if o: a['viu'] = o
    _ap(E, ef + [Z.oc_ef('achado_em', a), Z.oc_ef('achado_ult', h), Z.oc_ef(f'achado/{k}', [vd, h, None])], f"na estrada, {T.ACHADOS[k]['nome']}", tipo='viagem', onde=v['estrada'], quem=[pid] + com)
    return _tela_achado(E, a)


def _verdade(E, k):
    """a verdade da entrada; duas delas mudam com o que já aconteceu (tabelas_segredo.TERRAS['MUDA'])"""
    v = _veio_achado(E, k); m = _segredo('MUDA').get((k, v))
    return m[2] if m and (conhece_pagina(E, m[1]) if m[0] == 'sabe' else Z.lid(E, m[1])) else v


def conhece_pagina(E, ch): return bool(Z.eu(E)) and caderno.sabe(_p(E, Z.eu(E)), ch)


def _preco(E):
    """o preço da praça do que se vende à beira da estrada (o mesmo para as duas verdades)"""
    import tabelas_mercado as TM
    b = next((x[1] for x in _segredo('RENDE')[('crianca', 0)]['a'] if x[0] == 'bem'), None); return max(5, round((TM.base(_bem(b)) if _bem(b) else 0) or TM.base('metal:2')))


def _ops(E, a):
    """as opções que estão na mesa: [(letra, o que se faz, o que custa, a conta)]"""
    if a.get('outra'): L = _segredo('ACHADO_OUTRA')[a['outra']][a['v']][1]
    else: L = T.ACHADOS[a['k']]['op']
    return [('abcd'[i], t, c.replace('{preco}', str(a.get('preco', ''))), x) for i, (t, c, x) in enumerate(L)]


def _tela_achado(E, a, texto=None):
    A = T.ACHADOS[a['k']]; L = [texto if texto is not None else A['cena'].replace('{conhecido}', _nm(E, a.get('con')))]
    if a.get('viu') and not a.get('outra'): s = _segredo('VERDADES')[a['k']][a['v']][1]; L.append((f"Você nota: {s}." if a['viu'] == Z.eu(E) else f"{_nm(E, a['viu'])} nota: {s}."))
    return [x for x in L if x] + [f'  {l}) {t}: {c}' for l, t, c, _ in _ops(E, a)] + ['(`terras.py responde ' + '|'.join(l for l, *_ in _ops(E, a)) + '`; a estrada espera)']


def segura(E, pid, v=None):
    """o que segura a viagem até ele escolher, ou None"""
    a = Z.oc(E, 'achado_em') if Z.vale(E) and pid == Z.eu(E) else None
    if not a: return None
    return f"{_cap(T.ACHADOS[a['k']]['nome'])}: a estrada espera a sua resposta.\n" + '\n'.join(f'  {l}) {t}: {c}' for l, t, c, _ in _ops(E, a)) + '\n(`terras.py responde ' + '|'.join(l for l, *_ in _ops(E, a)) + '`)'


@G.em('viagem.segura', ordem=40)
def _segura(E, pid, v): return segura(E, pid, v)


def _cmd_responde(E, pid, pos, op):
    _so(op); a = Z.oc(E, 'achado_em') or _nao('a estrada não lhe perguntou nada'); O = {l: (t, c, x) for l, t, c, x in _ops(E, a)}; l = next((x for x in pos if x in O), None) or _nao('responda com ' + ', '.join(O))
    _anda(E); return '\n'.join(_escolhe(E, pid, a, l, O[l][2]))


def _escolhe(E, pid, a, letra, x):
    """a letra dita: confere o que ela pede, cobra, dá, e guarda o que volta depois"""
    import ato, estado, teste, viagem
    k, vd = a['k'], a['v']; p = _p(E, pid); L = []; ef = []; vila = a['vila'] if a['vila'] in E['lugares'] else p['lugar']; com = [c for c in ((p.get('marca') or {}).get('viagem') or {}).get('com') or [] if _vivo(E, c)]; est = a['estrada']; q = x.get('como') or (f"{a['como']}" if a.get('como') else letra)
    if x.get('exige') == 'folha' and not _na_mao(E, pid): _nao('você não tem folha nenhuma à mão para trocar')
    pag = None
    if x.get('exige') == 'pagina':
        import caderno; pag = next(iter(sorted(caderno._livro(p), key=lambda y: caderno._livro(p)[y].get('d', 0))), None) or _nao('o seu caderno ainda está em branco')
    for b, n in (x.get('gasta') or {}).items():
        g = _gasta_ef(E, pid, b, n)
        if g is None: _nao(f'você não tem {n} de {b}')
        ef += g
    n = a.get('preco') if x.get('paga') == 'preco' else x.get('paga')
    if n:
        if p['moedas'] < n: _nao(f'são {n} de prata, e você tem {p["moedas"]}')
        ef += [['pessoa', pid, 'moedas', 'soma', -n], ['estoque', vila, 'prata', 'soma', n]]
    ef += [['pessoa', pid, f'carga.{b}', 'soma', m] for b, m in (x.get('da') or {}).items()]; blocos = x.get('blocos', 0); recebe = x.get('recebe', 0); cansa = x.get('cansa', 0); ok = True
    if x.get('cura'):
        g = _gasta_ef(E, pid, 'cura', 1)
        if g: ef += g
        else: r = teste.rola(E, 'tirar da corda um homem que ainda respira', x['cura'][0], x['cura'][1], quem=pid); L.append(teste.diz(E, r)); ok = r['passou']
        if not ok: L.append('Ele pesa no seu braço como pesa quem já não está. Foi por pouco, e foi hoje.'); q = 'x'
    if x.get('teste'):
        at, cd, perde = x['teste']; r = teste.rola(E, T.ACHADOS[k]['nome'], at, cd, quem=pid); L.append(teste.diz(E, r))
        if not r['passou']: blocos += perde.get('blocos', 0); cansa += perde.get('cansa', 0); recebe = perde.get('recebe', recebe); ef += _pv_ef(E, pid, perde['pv']) if perde.get('pv') else []; ok = False; q = 'x' if x.get('so_se') or (k == 'eixo' and not a.get('outra') and vd) else q; L.append(x['falha'] if x.get('falha') else {'fumaca': 'A perna não obedece. Você fica olhando a fumaça até ela acabar.', 'fogueiras': 'A roda se fecha com você no meio, e os dois lados batem no que está no meio.', 'ponte': 'A água leva a perna, e devolve o resto tremendo.', 'eixo': 'Um dos quatro grita. Você corre, e o que vem atrás corre também.'}.get(k, 'Não deu.'))
    if recebe: m = min(recebe, int(E['lugares'][vila].get('estoque', {}).get('prata', 0))); ef += [['pessoa', pid, 'moedas', 'soma', m], ['estoque', vila, 'prata', 'soma', -m]] if m else []
    if cansa: ef.append(['pessoa', pid, 'cansaco', 'soma', cansa])
    if x.get('faz') and (ok or not x.get('teste')): L.append(x['faz'])
    if pag: ef.append(Z.oc_ef('vazou', dict(chave=pag, dia=_hoje(E))))
    if x.get('exige') == 'folha': ef += _troca_folha(E, pid)
    if x.get('bigorna'): ef.append(Z.oc_ef('bigorna', _hoje(E)))
    if x.get('farpa') and com:
        import lacos_var
        for c in com: ef += lacos_var.farpa_ef(E, c, x['farpa'], ja=ef)
    dz = _segredo('ACHADO_DIZ').get((k, vd, letra)) if ok or k in ('ponte', 'eixo') else None
    if dz and not a.get('outra'):
        import caderno; L.append(dz); ef += [y for y in caderno.aprende(E, pid, f'caso/{k}', dz)]
    prox = x.get('outra') if x.get('outra') and vd in (_segredo('ACHADO_OUTRA').get(x['outra']) or {}) and q != 'x' and (ok or k == 'ponte') else None
    fim = dict(a, outra=prox, como=letra) if prox else None
    if not prox:
        ef += [Z.oc_ef(f'achado/{k}', [vd, _hoje(E), q])]
        if x.get('deixa'): ef.append(Z.oc_ef(f'deixou/{k}', dict(dia=_hoje(E), v=vd, vila=vila)))
    _ap(E, ef + [Z.oc_ef('achado_em', fim)], f"{_nm(E, pid)}, {T.ACHADOS[k]['nome']}: {(_ops(E, a)['abcd'.index(letra)][1])}", tipo='viagem', onde=est, quem=[pid] + com)
    if blocos or x.get('dorme'): _, pq = ato.passa(E, pid, blocos or x['dorme'], 'viagem', esforco='leve' if blocos else 'nada', dorme=None if blocos else 'chao', texto=f"{_nm(E, pid)} para {_em(E, est)}", com=com, para=False, **({'uso': 'estrada'} if blocos else {}))
    if not _vivo(E, pid): return L + [f'{_nm(E, pid)} não passou daqui.']
    if prox: t = _segredo('ACHADO_OUTRA')[prox][vd][0]; return L + _tela_achado(E, fim, t)
    L += _rende(E, k, vd, q, dict(vila=vila, con=a.get('con')))
    v = (_p(E, pid).get('marca') or {}).get('viagem')
    if x.get('encontro') and isinstance(v, dict) and v.get('fase') == 'anda':
        enc = viagem._encontro(E, pid, dict(v, feitos=v['feitos'] + 300), vezes=x['encontro'])
        if enc: _ap(E, [['pessoa', pid, 'marca.viagem', 'poe', dict(v, fase='encontro', encontro=enc)]], 'a estrada de noite', tipo='viagem', onde=est, quem=[pid]); return L + [viagem.le(E, pid)]
    return L + ['`viagem.py segue` continua.'] * isinstance(v, dict)


def _na_mao(E, pid): return sorted(x for x, y in (((_p(E, pid).get('marca') or {}).get('terras') or {}).get('folhas') or {}).items() if isinstance(y, dict) and y.get('onde') == 'carga')


def _troca_folha(E, pid):
    """uma folha dele entra no saco do velho; a que sai do saco é a da §7. A que sai da mão vai por último: a de lá escreve as folhas todas de uma vez"""
    k = _na_mao(E, pid)[0]; g = getattr(Z.parte('passado'), 'folha_nova_ef', None)
    return (g(E, pid) if g else []) + [['pessoa', pid, f'marca.terras.folhas.{k}', 'poe', None], Z.oc_ef('vazou_folha', dict(lid=k, dia=_hoje(E)))]


# ---------- o que volta (RENDE): o que vale na hora, e o que vem semanas depois ----------
NA_HORA = ('bem', 'rastro', 'pagina')


def _rende(E, k, vd, letra, ctx):
    """guarda a volta desta escolha, e faz já o que é de já. Devolve o que ele vê agora"""
    import estado
    vs = (_segredo('RENDE').get((k, vd)) or {}).get(letra) or []
    if not vs: return []
    ja = [x for x in vs if x[0] in NA_HORA]; dep = [list(x) for x in vs if x[0] not in NA_HORA]; L = _faz(E, ja, ctx, f'o que ficou de {T.ACHADOS[k]["nome"]}') if ja else []
    if dep: _ap(E, [Z.oc_ef(f'achado_volta/{k}', dict(dia=_hoje(E) + estado.sorte_fixa(E, f'terras|volta|{k}').randint(*T.ACHADO['volta']), l=letra, v=vd, **{a: b for a, b in ctx.items() if b}))], '(segredo do Mestre) isto volta')
    return L


def _faz(E, vs, ctx, texto, ja=()):
    """os verbos do que volta, num evento só; a porta (a caixa) e a frente andam depois dele. Devolve as linhas da mesa"""
    import estado, gente, noticias, caderno, frentes, dons
    eu = Z.eu(E); ef = list(ja); L = []; pos = []
    if not eu: return []
    vila = ctx.get('vila') if ctx.get('vila') in E['lugares'] else _p(E, eu)['lugar']; T_ = lambda t: str(t).replace('{eu}', _nm(E, eu)).replace('{vila}', E['lugares'][vila]['nome']).replace('`', '')
    for x in vs:
        c = x[0]
        if c == 'fama': n = x[1] if x[1] > 0 else -min(-x[1], max(0, _p(E, eu).get('fama') or 0)); ef += dons.fama(E, eu, n) if n else []
        elif c == 'pagina':
            if 'pista' in x[2]: f = getattr(Z, 'pista_ef', None); e2 = (f(E, eu, x[1].split('/')[1], 'coisa') or []) if f else []; ef += e2
            else: e2 = caderno.aprende(E, eu, x[1], _cap(T_(x[2]))); ef += e2; L += [f'(no caderno) {_cap(T_(x[2]))}.'] if e2 else []
        elif c == 'rastro': f = getattr(Z, 'rastro_ef', None); ef += (f(E, x[1]) or []) if f else []
        elif c == 'bem':
            b = _bem(x[1]) or 'metal:2'; ef.append(['pessoa', eu, 'carga.' + b, 'soma', x[2]]); L.append(f'(na carga) {x[2]} de {estado.nome_bem(b)}.')
        elif c == 'noticia': ef += noticias.nova(E, vila, T_(x[1]), x[2], ja=ef)
        elif c == 'lembra':
            a = ctx.get('con') if x[1] == '{conhecido}' else next((k for k, p in sorted(E['gente'].items()) if p.get('estado') == 'vivo' and p.get('papel') == 'ancião' and p.get('lugar') == x[1].split(' em ')[-1]), None)
            ef += gente.lembra(E, a, eu, 'soube de uma coisa minha, e agiu' if x[2] > 0 else 'mexeu no que era meu', x[2]) if a and _vivo(E, a) else []
        elif c == 'pop': ef += [['lugar', vila, 'pop', 'soma', x[2]]] if E['lugares'][vila].get('pop') is not None else []
        elif c == 'dorme':
            m = next((k for k, l in E['lugares'].items() if isinstance(l.get('dragao'), dict) and (k == x[1] or x[1].startswith(k) or (l.get('masmorra') and x[1].startswith(l['masmorra'])))), None); d = E['lugares'][m]['dragao'] if m else {}
            if d.get('dorme_ate'): ef.append(['lugar', m, 'dragao', 'poe', dict(d, dorme_ate=d['dorme_ate'] + x[2])])
        elif c == 'treino': ef.append(['pessoa', eu, f'treino.{x[1]}', 'soma', x[2]])
        elif c == 'frente': pos.append(x)
        elif c == 'porta': pos.append(x)
    if ef: _ap(E, ef, texto, onde=vila, quem=[eu])
    for x in pos:
        if x[0] == 'frente':
            f = next((k for k, f in sorted(frentes.ativas(E).items()) if x[1] in str(f.get('tipo')) or x[1] in str(f.get('molde')) or x[1] in str(f.get('nome'))), None)
            if f: frentes.passo(E, f, _segredo('FRENTE')[0])
            else: _ap(E, noticias.nova(E, vila, _segredo('FRENTE')[1].format(em=_em(E, vila)), 3), _segredo('FRENTE')[2], onde=vila)
        else: _porta(E, x, ctx, vila)
    return L


def _porta(E, x, ctx, vila):
    """alguém do achado bate à porta: o que pede, as saídas, e o que cada uma faz"""
    import caixa
    eu = Z.eu(E); P = _segredo('PORTA').get(x[3].split(' ')[0].rstrip(':,'))
    if not P or not eu: return
    pede, padrao, op = P; ef = {}; diz = {}; est = int(E['lugares'][vila].get('estoque', {}).get('prata', 0))
    for l, (t, vs) in op.items():
        e2 = []; dep = []
        for y in vs:
            if y[0] in ('paga', 'perde'): n = y[1] if y[0] == 'paga' else min(y[1], _p(E, eu)['moedas']); e2 += [['pessoa', eu, 'moedas', 'soma', -n], ['estoque', vila, 'prata', 'soma', n]] if n else []
            elif y[0] == 'recebe': n = min(y[1], est); e2 += [['pessoa', eu, 'moedas', 'soma', n], ['estoque', vila, 'prata', 'soma', -n]] if n else []
            elif y[0] == 'larga': e2.append(Z.oc_ef('bigorna', None))
            else: dep.append(list(y))
        if dep: e2.append(Z.oc_ef('porta_letra', dict(vs=dep, vila=vila, **({'con': ctx['con']} if ctx.get('con') else {}))))
        ef[l] = e2; diz[l] = t
    if len(caixa.abertos(E)) >= M.CAIXA_MAX: return
    q = x[1]; caixa.nova(E, q, pede, _hoje(E) + 7, diz, ef, padrao, motivo='uma coisa que ficou na estrada')


@G.em('viagem.chega', ordem=60)
def _chegou(E, pid):
    """a pergunta que ficou para trás vale a última opção; e a bigorna que ele carrega acha lugar na oficina dele"""
    if not Z.vale(E) or pid != Z.eu(E): return []
    return (_nao_escolheu(E, pid) if Z.oc(E, 'achado_em') else []) + _poe_bigorna(E, pid)


def _nao_escolheu(E, pid):
    a = Z.oc(E, 'achado_em'); O = _ops(E, a); l, t, _, x = O[-1]
    try: return [f'(Não escolheu: {t}.)'] + [y for y in _escolhe(E, pid, a, l, {k: v for k, v in x.items() if k in ('deixa', 'faz', 'como')}) if 'viagem.py' not in y]
    except SystemExit: _ap(E, [Z.oc_ef('achado_em', None)], '(segredo do Mestre) a pergunta passou'); return []


def _poe_bigorna(E, pid):
    p = _p(E, pid); lid = p.get('lugar'); m = p.get('marca') or {}
    if not Z.oc(E, 'bigorna') or m.get('oficina_propria') != lid or lid not in E['lugares']: return []
    n = (E['lugares'][lid].get('preparo') or {}).get('bigorna') or 0; _ap(E, [Z.oc_ef('bigorna', None)] + ([['lugar', lid, 'preparo.bigorna', 'poe', 1]] if n < 1 else []), f'{_nm(E, pid)} assenta a bigorna do mato na oficina', tipo='servico', onde=lid, quem=[pid]); return ['A bigorna do mato assenta no cepo como se nunca tivesse saído dali.' + (' Alcança o Incomum.' if n < 1 else '')]


# ---------- o que terras.py chama ----------
def efeitos_entrada(E):
    """a verdade de cada achado (escolhida pela semente, e sem ninguém ver). A bigorna, que abre a estrada, tem a dela escrita"""
    import estado
    ja = _oculto(E); return [('entrada', [Z.oc_ef(f'achado/{k}', 0 if k == T.PRIMEIRO else estado.sorte_fixa(E, f'terras|verdade|{k}').randint(0, 1)) for k in T.ACHADOS if f'terras/achado/{k}' not in ja], '(segredo do Mestre) as estradas têm o que mostrar', None)]


def virada(E):
    import estado, noticias, caixa
    if not Z.vale(E): return
    h = _hoje(E); eu = Z.eu(E); X = _oculto(E); C = [k for k in list(X) if k.startswith('terras/')]
    a = Z.oc(E, 'achado_em')
    if a and eu and not isinstance((_p(E, eu).get('marca') or {}).get('viagem'), dict): _nao_escolheu(E, eu)
    if (x := Z.oc(E, 'porta_letra')): _ap(E, [Z.oc_ef('porta_letra', None)], '(segredo do Mestre) a resposta se cumpre'); [_nota(E, y) for y in _faz(E, x['vs'], x, 'o que se respondeu à porta')]
    for c in C:
        t = c[7:]; r = X.get(c)
        if r is None: continue
        if t.startswith('manda/') and r['volta'] <= h:
            k = t[6:]
            if _vivo(E, k): _chega_de_la(E, k, r)
            else: _ap(E, [Z.oc_ef(t, None)], '(segredo do Mestre) quem foi mandado morreu por outra mão')
        elif t.startswith('sumiu/') and h - r['dia'] > T.PROCURA:
            k = t[6:]
            if _vivo(E, k): _some_dia7(E, k, r)
            else: _ap(E, [Z.oc_ef(t, None)], '(segredo do Mestre) já não se procura')
        elif t.startswith('luto/') and r['dia'] <= h: _luto(E, t[5:], r)
        elif t.startswith('corpo/') and h > r.get('ate', r['dia'] + 60):
            ef = [Z.oc_ef(t, None)]
            if r.get('prometeu') and eu:
                import gente; ef += [y for z in _casa(E, t[6:]) for y in gente.lembra(E, z, eu, f'prometeu trazer {_nm(E, t[6:])}, e não trouxe', -3)]
            _ap(E, ef, '(segredo do Mestre) o prazo do corpo passou')
        elif t.startswith('prometi/') and not Z.oc(E, 'sumiu/' + t[8:]): _ap(E, [Z.oc_ef(t, None)], '(segredo do Mestre) a promessa acabou')
        elif t.startswith('disputa/'): lid, mat = t[8:].split('|'); _corre(E, lid, mat, r)
        elif t.startswith('deixou/') and h - r['dia'] >= T.ACHADO['some']:
            k = t[7:]; vila = r['vila']; L = [y for y, p in sorted(E['gente'].items()) if p.get('estado') == 'vivo' and not p.get('jogador') and p.get('lugar') == vila and p.get('papel') and p.get('papel') != 'criança'] if vila in E['lugares'] else []
            tx = _segredo('DEIXOU')[k][r['v']]; ef = [Z.oc_ef(t, None)]
            if L: ef += noticias.nova(E, vila, tx.format(quem=_nm(E, estado.sorte_fixa(E, f'terras|deixou|{k}').choice(L)), vila=E['lugares'][vila]['nome']), 1, ja=ef)
            _ap(E, ef, '(segredo do Mestre) o que ele deixou, outro achou', onde=vila)
        elif t.startswith('achado_volta/') and r['dia'] <= h and eu and len(caixa.abertos(E)) < 5:
            k = t[13:]; vs = [y for y in (_segredo('RENDE').get((k, r['v'])) or {}).get(r['l']) or [] if y[0] not in NA_HORA]; _ap(E, [Z.oc_ef(t, None)], '(segredo do Mestre) a estrada cobra ou paga'); [_nota(E, y) for y in _faz(E, vs, r, f'o que voltou de {T.ACHADOS[k]["nome"]}')]
    if h % 7 == 0: _mundo_manda(E); _espelha(E)
    _teto_anda(E); _mina_cai(E)


def mesa_pedacos(E, pid=None):
    """os pedaços curtos da linha da MESA"""
    if not Z.vale(E): return []
    pid = pid or Z.eu(E); h = _hoje(E); L = []; F = [(k, r) for k, r in _todos(E, 'manda') if r.get('de') == pid]
    if F: L.append('Fora: ' + ', '.join(f"{_nm(E, k)}, {_s(max(0, r['volta'] - h), 'dia')} ({_pc(r['p'])})" for k, r in F))
    S = [(k, s) for k, s in _todos(E, 'sumiu') if s.get('de') == pid or Z.oc(E, f'prometi/{k}')]
    if S: L.append('Não voltou: ' + ', '.join(f"{_nm(E, k)} (até o Dia {s['dia'] + T.PROCURA})" for k, s in S))
    d = _teto(E)
    if d and (pid in d['dentro'] or pid in d['fora'] or d.get('vila') == _p(E, pid).get('lugar')): L.append(f"Debaixo da pedra {_em(E, d['lid'])}: {len(d['dentro'])}")
    L += [f"Veio {_em(E, x.split('|')[0])}: {T.GRAUS[y['grau']]}" for x, y in _todos(E, 'disputa') if y['grau'] < 4 and (y.get('mina') or 0) < h and (y.get('calado') or 0) < h and conhece(E, pid, *x.split('|'))][:2]
    if (a := Z.oc(E, 'achado_em')): L.append(f"Na estrada: {T.ACHADOS[a['k']]['nome']}")
    return L


def retomar(E):
    if not Z.vale(E) or not Z.eu(E): return []
    pid = Z.eu(E); L = _fora_linhas(E, pid); a = segura(E, pid); d = _teto(E); return L + ([a] if a else []) + (_teto_diz(E, pid, d) if d and pid in d['dentro'] + d['fora'] else [])


def voce(E): return ['Você carrega a bigorna do mato: ela quer uma oficina que seja sua.'] if Z.vale(E) and Z.oc(E, 'bigorna') else []


def so_mestre(E):
    """o que só o Mestre lê: a verdade do achado aberto, o que ainda volta, o que anda fora da vista"""
    if not Z.vale(E): return []
    L = []; V = _segredo('VERDADES'); h = _hoje(E); a = Z.oc(E, 'achado_em')
    if a: x = V[a['k']][a['v']]; L.append(f"{T.ACHADOS[a['k']]['nome']}: {x[0]}. Depois: {x[2]}. Se ele deixar: {x[3]}.")
    for k in T.ACHADOS:
        y = Z.oc(E, f'achado/{k}')
        if isinstance(y, list) and y[2] and h - y[1] <= 60: L.append(f"{T.ACHADOS[k]['nome']} (Dia {y[1]}, {y[2]}): {V[k][y[0]][0]}; {V[k][y[0]][2]}" + (f" [volta no Dia {r['dia']}]" if (r := Z.oc(E, f'achado_volta/{k}')) else ''))
    L += [f"disputa {x}: grau {d['grau']}, {_nm(E, d['quem'])}, desde o Dia {d['dia']}" for x, d in _todos(E, 'disputa')] + [f"{_nm(E, k)} foi {_ao(E, r['lid'])} pelo mundo; volta no Dia {r['volta']}" for k, r in _todos(E, 'manda') if not r.get('de')] + [f"{_nm(E, k)} está {_em(E, s['onde'])}, sem poder voltar, até o Dia {s['dia'] + T.PROCURA}" for k, s in _todos(E, 'sumiu')]
    if (v := Z.oc(E, 'vazou')) and h - v['dia'] <= 14: L.append(f"o velho dos caminhos passa adiante a página {v['chave']}")
    if (v := Z.oc(E, 'vazou_folha')) and h - v['dia'] <= 14: L.append(f"a folha {v['lid']} corre de mão em mão")
    return L[:12]


@G.em('gente.ver', ordem=60)
def _sobre(E, pid):
    """a nota do Mestre sobre quem está na frente dele: a família de quem não voltou, o que foi e viu"""
    if not Z.vale(E): return []
    import gente
    ps = set(gente.parentes(E, pid)); L = [f"é da casa de {_nm(E, k)}, que não voltou {__import__('estado').de(E, s['onde'])}" for k, s in _todos(E, 'sumiu') if k in ps]
    L += ['é quem anda perguntando pelo veio ' + _em(E, x.split('|')[0]) for x, d in _todos(E, 'disputa') if d['quem'] == pid and d['grau'] == 1]
    if Z.oc(E, f'copiou/{pid}'): L.append('tem uma cópia de uma folha que não é dela')
    return L


COMANDOS = {'manda': (_cmd_manda, 'manda PESSOA ORDEM LUGAR [se=volta|insiste|larga] [diz=tudo|pouco|nada] [leva=folha,cura:N,prata:N] [bem=] [dias=N] [vai]'), 'fora': (_cmd_fora, 'fora'), 'busca': (_cmd_busca, 'busca PESSOA'), 'responde': (_cmd_responde, 'responde a|b|c|d'),
            'disputa': (_cmd_disputa, 'disputa [LUGAR[@MATÉRIA]] [mente|mina|paga|meias|licenca|ataca|acerta] [vai]'), 'soterrado': (_cmd_soterrado, 'soterrado [bate|cava|cala] [escuro] [escora]')}
