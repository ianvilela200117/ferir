#!/usr/bin/env python3
"""batida.py — MOTOR 10, A ETAPA DO DIA 310, A EQUIPE: A PORTA BATE PARA TODOS (o contrato: projeto/etapa_310/DESENHO_EQUIPE.md, 2.7; os números e as frases: tabelas_porta.py).

De tempos em tempos (a cada 6 a 12 dias, contando junto com a encomenda com história, e nunca dois pedidos abertos) alguém com nome procura o personagem pelo que ELE sabe fazer: quem tem
arma guarda uma casa de noite ou acompanha alguém na estrada; quem tem magia tira um mau-olhado, aquieta uma casa, lê uma marca; quem cura vai à cama do doente; o ladino traz de volta o que
ficou na casa errada, ou descobre quem abriu a porta de alguém; o do mato acha quem se perdeu e mata a fera; quem fala cobra a dívida e diz a palavra no enterro.

  O MOTIVO é do mundo: a mágoa que está na memória de alguém, o morto que tem nome, o furto que aconteceu, o medo da frente que anda ali, o bicho que está na contagem do mato, a febre.
  A PAGA sai da bolsa de quem pede (até 60%); sem prata, cama e comida, matéria do estoque ou ensino. De graça, a pessoa lembra mais.
  A CHANCE vai à mesa antes, com o número que o dado usa. Quem tem mais mão é procurado para o caso mais difícil, que paga mais.
  O QUE MUDA: se ele faz, se falha e se não vai, com nome de gente: alguém sara ou morre, muda de vila, faz as pazes ou deixa de falar; e corre como notícia.
O pedido fica em marca.porta.L do personagem: {mod, de, alvo, onde, ate, fase: pedida | aberta | guarda | luta | achou | cobrou | sem, contra, paga, troca...}. O comando é o `porta.py faz`.
"""
import json, os, re, sys
import tabelas as T
import tabelas_mundo as M
import tabelas_porta as P
import estado
import porta
from porta import _dia, _p, _nm, _vivo


def _L(E, pid): x = porta._m(E, pid).get('L'); return x if isinstance(x, dict) else None
def _com(E, pid, L, **mais): return porta._poe(pid, dict(porta._m(E, pid), L=L, **mais))
def _nota(E, t): E['turno'].setdefault('notas', []).append('(só o Mestre) ' + t)
def _pc(x): return f'{100 * x:.0f}%'


def ocupada(E, pid):
    """(encomendas.virada) há um pedido da porta aberto, ou alguém bateu há menos de P.INTERVALO[0] dias: a encomenda com história espera a vez"""
    if not porta.vale(E): return False
    L = _L(E, pid); return (bool(L) and L.get('fase') != 'sem') or _dia(E) < (porta._m(E, pid).get('ult') or -99) + P.INTERVALO[0]


def passa_a_vez(E, pid):
    """(encomendas.virada) a encomenda pediu primeiro: a porta só bate de novo passado o intervalo"""
    m = porta._m(E, pid)
    if porta.vale(E) and m: estado.aplica(E, 'mestre', [porta._poe(pid, dict(m, prox=max(m.get('prox') or 0, _dia(E) + estado.sorte(E, 'porta|vez').randint(*P.INTERVALO))))], texto='a vez de bater foi da encomenda (segredo do Mestre)')


# ---------- a mão dele ----------
def _maestrias(p): return {k: v for k, v in (p.get('maestria') or {}).items() if isinstance(v, int) and not isinstance(v, bool)}
def _arma(p): mm = _maestrias(p); return max((f for f in T.FAMILIAS if f in mm), key=lambda f: mm[f], default=None)


def maos(E, pid):
    """{luta, magia, cura, sombra, mato, fala: a força da mão dele} pela maestria (a da build e a da classe), pelo berço e, na fala, pelo Carisma"""
    import fio
    p = E['gente'][pid]; mm = _maestrias(p); out = {k: min(4, max([mm.get(a, 0) for a in artes])) for k, artes in P.MAOS.items()}; arma = _arma(p); out['luta'] = min(3, mm.get(arma, 0)) if arma else 0
    for k in P.BERCO_MAO.get(fio.berco(E, p), ()): out[k] = out.get(k, 0) + 2
    if max(p['atributos'].get('Carisma', 0), p['atributos'].get('Empatia', 0)) >= P.CARISMA_FALA: out['fala'] += 1
    return out


def _peso(E, pid, Y, mm=None):
    """quanto este molde é para a mão dele: 0 é "não o procuram para isso\""""
    mm = maos(E, pid) if mm is None else mm
    return max([mm.get(k, 0) * w for k, w in Y['maos'].items()] + [Y.get('todos', 0)])


def conta(E, pid, L, modo='', calma=False):
    """a conta do teste deste pedido: {atributo, mao, contra, mais, chance, porque}. É a mesma que o dado usa (teste.rola: o bônus do atributo, a pena do corpo e o `mais`)"""
    import corpo
    p = E['gente'][pid]; t = P.TESTE[L['mod']][modo]; a = max(t['atr'], key=lambda x: p['atributos'].get(x, 0)); v = p['atributos'][a]; mm = _maestrias(p)
    k = _arma(p) if t['maos'] == ('luta',) else max(t['maos'], key=lambda x: mm.get(x, 0)); mao = mm.get(k, 0) if k else 0; fe = next((f for f in t['feiticos'] if f in (p.get('feiticos') or [])), None)
    mais = mao + (P.FEITICO if fe else 0) + (P.CALMA if calma else 0); contra = L['contra'] + t.get('duro', 0) + (P.PERDIDO_DIA * (max(0, _dia(E) - L['desde']) + L.get('buscas', 0)) if L['mod'] == 'perdido' else 0)
    soma = [f"+{mao} da mão em {k}"] * bool(mao) + [f"+{P.FEITICO} do feitiço {fe}"] * bool(fe) + [f"+{P.CALMA} da calma"] * calma
    return dict(atributo=a, mao=k if mao else None, contra=contra, mais=mais, chance=T.chance_teste(contra - (T.bonus(v) + corpo.pena(p, estado.agora(E)) + mais), v), porque=f" ({', '.join(soma)})" if soma else '')


# ---------- quem bate, e por quê: cada um devolve o que o molde precisa, ou None ----------
def _sabe(E, k, mod): mm = _maestrias(E['gente'][k]); return mod in P.SABE and max(mm.get(a, 0) for a in P.MAOS[P.SABE[mod]]) >= P.ENSINO_MAO      # quem é Treinado nisto não pede isto a ninguém
def _dele(E, pid): return set(porta.criou(E, pid)) | set(_p(E, pid).get('lacos') or {}) | {pid}
def _res(E, pid, lid): d = _dele(E, pid); return [k for k in porta._moradores(E, lid) if k not in d]      # os adultos do lugar, fora os da casa dele


def _todos_de(E, pid, lid):
    """toda a gente viva do lugar que está em casa (com as crianças), fora os da casa dele e os rivais"""
    d = _dele(E, pid); return [k for k, g in sorted(E['gente'].items()) if g.get('estado') == 'vivo' and g.get('lugar') == lid and k not in d and not g.get('rival') and not estado.fora(E, k)]


def _quem(E, pid, res, papeis, rs, fora=()):
    """quem pede: um morador que não o detesta e que não bateu há pouco; de preferência do papel que costuma ter esse motivo"""
    import gente
    n = min(8, len(porta._moradores(E, E['gente'][pid]['lugar'])) // 2); ja = set((porta._m(E, pid).get('quem') or [])[-n:] if n else []) | set(fora)      # numa vila pequena, só os últimos: há sempre quem peça
    c = [k for k in res if k not in ja and gente.opiniao(E, k, pid)[0] >= -2]; d = [k for k in c if E['gente'][k].get('papel') in papeis]
    return rs.choice(d or c) if c else None


def _da_casa(E, k, res): return [a for a in sorted(_p(E, k).get('lacos') or {}) if a in res]      # os laços dele que moram ali
def _laco(E, k, a): return 'da mesma oficina' if (_p(E, k).get('lacos') or {}).get(a) in ('aprendiz', 'mestre') else 'da mesma casa'


def _mortos(E, pid, lid, mod):
    """os mortos com nome dali que ainda não vieram neste molde"""
    ja = set(porta._m(E, pid).get('mortos') or []); return [k for k, g in sorted(E['gente'].items()) if g.get('estado') == 'morto' and g.get('lugar') == lid and not g.get('jogador') and f'{mod}:{k}' not in ja]


def _salteadores(n, nivel, rs):
    return [dict(nome=f'salteador {i + 1}' if n > 1 else 'o salteador', nivel=nivel, molde='guerreiro', veste=dict(arma=[rs.choice(['espada', 'lança', 'machado', 'adaga']), T.CATS[0]], armadura=['couro', T.CATS[0]])) for i in range(n)]


def _monta(d):
    from pessoas import padrao, veste
    v = d['veste']; return veste(padrao(d['nome'], d['nivel'], molde=d['molde']), arma=(v['arma'][0], 0), armadura=(v['armadura'][0], 0))


def _bando(E, L, n=None):
    """quem vem na noite de guarda: os bichos contados no mato, ou os salteadores da estrada, prontos para a luta (a medida e a luta usam os mesmos)"""
    import bichos
    n = n or L['n']; return bichos.bando(L['esp'], estado.sorte_fixa(E, f"porta|noite|{L['esp']}"), n=n) if L.get('esp') else [_monta(d) for d in L['gang'][:n]]


def _noite(E, pid, de, B):
    """a noite de guarda contra estes: (em quantas ele vence, em quantas ele morre, quem fica ao lado): sozinho, ou com quem pediu. (0, 0, None): não é para ele"""
    import conta as C, copy
    for junto in (None, de):
        A = [porta.inteiro(E, k) for k in (pid, junto) if k]
        try:
            if C.chance(copy.deepcopy(A), copy.deepcopy(B)) < 0.08: continue
        except (KeyError, ValueError, ZeroDivisionError): continue
        c, m, eu = porta.mede(E, A, B, P.VIGIA_CHANCE, P.VIGIA_MORRE)
        if c >= P.VIGIA_CHANCE and eu <= P.VIGIA_MORRE and m <= P.MORRE: return c, eu, junto
    return 0, 0, None


def _da_conta(E, k, B):
    """esta pessoa, sozinha, dá conta destes? (a conta rápida do motor)"""
    import conta as C, copy
    try: return C.chance([porta.inteiro(E, k)], copy.deepcopy(B)) >= P.VIGIA_SO
    except (KeyError, ValueError, ZeroDivisionError): return False


def _a_vigia(E, pid, lid, rs, res):
    import bichos, caca, regiao
    medo = lambda B: _quem(E, pid, [k for k in res if not _da_conta(E, k, B)], P.BATE['vigia']['papeis'], rs)      # quem dá conta sozinho do que ronda a casa não pede companhia
    for est, _ in regiao.estradas(E, lid):                  # os salteadores da estrada, se os há: os mais novos do bando
        b = int(E['lugares'][est].get('bando') or 0)
        for nivel in (8, 6, 4, 3) if b else ():
            G = _salteadores(min(2, b), nivel, rs); B = [_monta(d) for d in G]; de = medo(B)
            if not de: continue
            c, m, junto = _noite(E, pid, de, B)
            if c: return dict(de=de, est=est, gang=G, n=len(G), quer=round(P.BATE['vigia']['paga'] + 0.6 * nivel * len(G)), junto=junto, chance=c, risco=m)
    ops = [(estado.especie(e)['nivel'] * n, er, e, n) for er in porta.matos(E, lid) for e, (a, b) in P.NOITE.items() for n in range(a, b + 1) if caca.bichos_de(E, er).get(e, 0) >= n]
    for w, er, esp, n in sorted(ops, key=lambda x: (-x[0], x[1], x[2])):
        B = bichos.bando(esp, estado.sorte_fixa(E, f'porta|noite|{esp}'), n=n); de = medo(B)
        if not de: continue
        c, m, junto = _noite(E, pid, de, B)
        if c: return dict(de=de, er=er, esp=esp, n=n, quer=round(P.BATE['vigia']['paga'] + 0.6 * w), junto=junto, chance=c, risco=m)
    return None


def _a_acompanha(E, pid, lid, rs, res):
    import regiao, frentes
    viz = {o: e for e, o in regiao.estradas(E, lid) if not E['lugares'][e].get('fechada') and regiao.povoado(E, o) and porta.risco(E, e) <= P.BATE_RISCO}; gente_ = [k for k in res if E['gente'][k].get('papel') in P.MUDA_PAPEIS]
    c = [(k, G['lugar'], f"quer ir ficar com {G['nome']}, que mora lá" if G['estado'] == 'vivo' else f"quer ver onde enterraram {G['nome']}") for k in gente_ for a in sorted(_p(E, k).get('lacos') or {}) for G in [_p(E, a)]
         if G.get('lugar') in viz and G.get('estado') in ('vivo', 'morto')]
    if not c and viz:
        f = next((f for _, f in sorted(frentes.ativas(E).items()) if f.get('onde') == lid and f.get('tipo') != 'fio' and f.get('passo', 0) >= P.MEDO_PASSO), None)
        if f: c = [(k, rs.choice(sorted(viz)), f"tem medo de ficar aqui, com o que se conta ({f['passos'][f['passo'] - 1]})") for k in gente_]
    c = [x + (0,) for x in c if x[0] == _quem(E, pid, [x[0]], (), rs)]
    if viz and (not c or rs.random() < P.FEIRA_VEZ):
        k = _quem(E, pid, [x for x in res if E['gente'][x].get('papel') in P.FEIRA_PAPEIS and E['gente'][x]['moedas'] >= 6], (), rs)
        if k: c = [(k, rs.choice(sorted(viz)), 'vai vender na feira de lá, volta com a carroça do fim da semana, e não quer ir só', rs.randint(*P.FEIRA_VOLTA))]
    if not c: return None
    k, o, pq, volta = rs.choice(c); return dict(de=k, destino=o, est=viz[o], motivo=pq, quer=(P.BATE['acompanha']['paga'] + E['lugares'][viz[o]].get('perigo', 1) - 1) * E['lugares'][viz[o]].get('longe', 3), **({'volta': volta} if volta else {}))


def _a_fera(E, pid, lid, rs, res):
    import missoes, bichos
    memo = {}; ja = {m['alvo'] for m in missoes.todas(E).values() if m.get('perto') and m['onde'] == lid and m['estado'] in ('aberta', 'tomada')}
    c = [(estado.especie(e)['nivel'], er, e, porta.cabecas(E, pid, e, *nn, memo), pg, pq) for er in porta.matos(E, lid) for e, (nn, pg, pq) in P.CACA.items() if e not in ja and porta._ha_fera(E, er, e, nn[1]) and porta.chance_fera(E, pid, e, memo) >= P.ALCANCE]
    if not c: return None
    _, er, esp, n, pg, pq = max(c, key=lambda x: (x[0], x[1])); B = bichos.bando(esp, estado.sorte_fixa(E, f'porta|bando|{esp}'), n=n)
    de = _quem(E, pid, [k for k in res if E['gente'][k].get('papel') == 'senhor' or not _da_conta(E, k, B)], P.BATE['fera']['papeis'], rs)      # quem a mata sozinho não pede (o senhor paga a quem mate)
    return de and dict(de=de, er=er, esp=esp, n=n, porque=porta._pq(E, pq, rs), quer=round(n * pg * P.FERA_PAGA), briga=[round(x, 3) for x in porta.fera(E, pid, esp, memo)])


def _a_mau_olhado(E, pid, lid, rs, res):
    c = [(m['de'], q, m['o_que']) for q in _todos_de(E, pid, lid) for m in E['gente'][q].get('memoria') or [] if m.get('peso', 0) <= -2 and m.get('de') in res and m['de'] != q]
    c = [x for x in c if x[0] == _quem(E, pid, [x[0]], (), rs)]
    if not c: return None
    v, q, fato = rs.choice(c); g = E['gente'][v]; dano = min(int(estado.pv_max(g) * 0.2), g['pv'] - 1)
    return dict(de=v, alvo=v, quem=q, fato=fato, dano=dano, mais=[['pessoa', v, 'pv', 'soma', -dano]] if dano > 0 else [])


def _a_casa(E, pid, lid, rs, res, mod='casa'):
    ds = _mortos(E, pid, lid, mod); rs.shuffle(ds)
    for d in ds:
        de = _quem(E, pid, [k for k in res if d in (_p(E, k).get('lacos') or {})], (), rs) or _quem(E, pid, res, P.BATE[mod]['papeis'], rs)
        if de: return dict(de=de, morto=d)
    return None


def _a_perdido(E, pid, lid, rs, res):
    er = porta.matos(E, lid); tds = _todos_de(E, pid, lid)
    c = [(k, a, 4 if E['gente'][a].get('papel') == 'criança' else 1) for k in res for a in _da_casa(E, k, tds) if a != k and E['gente'][a].get('papel') not in P.FICA_PAPEIS and k == _quem(E, pid, [k], (), rs)]
    c = c or [(k, a, 1) for k in [_quem(E, pid, res, P.BATE['perdido']['papeis'], rs)] if k for a in tds if a != k and E['gente'][a].get('papel') not in P.FICA_PAPEIS]
    if not er or not c: return None
    k, a, _ = rs.choices(c, [x[2] for x in c])[0]; e = rs.choice(er); return dict(de=k, alvo=a, er=e, laco=_laco(E, k, a) if a in (_p(E, k).get('lacos') or {}) else 'que mora ao lado', mais=[['pessoa', a, 'lugar', 'poe', e]])


def _a_marca(E, pid, lid, rs, res):
    import frentes
    perto = porta.a_um_dia(E, lid); c = [(f['onde'] != lid, f['onde'] not in perto, k, next(x for x in ('dono', 'meta', 'passo', 'onde') if x not in frentes.sabe(E, pid, k))) for k, f in sorted(frentes.ativas(E).items())
                                         if f.get('tipo') != 'fio' and len(frentes.sabe(E, pid, k)) < 4]
    de = _quem(E, pid, res, (), rs)
    if not c or not de: return None
    melhor = min(x[:2] for x in c); _, _, fid, campo = rs.choice([x for x in c if x[:2] == melhor]); return dict(de=de, frente=fid, campo=campo)


def sarou(E, k):
    """(a equipe, o jogador de ofício) o personagem tirou esta pessoa da cama há pouco (pela porta, pela mão da cura ou pela encomenda): ela não adoece outra vez, para ele, logo em seguida"""
    eu = porta._eu(E); return any(m.get('de') == eu and m.get('o_que') in ('tirou a febre de mim', 'devo-lhe a vida') and _dia(E) - m.get('dia', 0) < P.FEBRE_VOLTA for m in _p(E, k).get('memoria') or [])


def _a_doente(E, pid, lid, rs, res):
    tds = [k for k in _todos_de(E, pid, lid) if not (E['gente'][k].get('marca') or {}).get('u_doente') and not sarou(E, k) and E['gente'][k]['pv'] >= 0.6 * estado.pv_max(E['gente'][k])]
    c = [(k, a, _laco(E, k, a)) for k in res for a in _da_casa(E, k, tds) if a != k and k == _quem(E, pid, [k], (), rs)]
    if not c:
        k = _quem(E, pid, res, (), rs); a = [x for x in tds if x != k]; c = [(k, rs.choice(a), 'que mora ao lado')] if k and a else []
    if not c: return None
    k, a, laco = rs.choice(c); dano = int(estado.pv_max(E['gente'][a]) * 0.25)
    return dict(de=k, alvo=a, laco=laco, dano=dano, mais=[['pessoa', a, 'pv', 'soma', -dano], ['pessoa', a, 'marca.u_doente', 'poe', dict(desde=_dia(E), dano=dano)]])


def _a_volta(E, pid, lid, rs, res):
    c = [(k, m['de']) for k in res for m in E['gente'][k].get('memoria') or [] if m.get('peso', 0) <= -1 and m.get('de') in res and m['de'] != k]
    c = c or [(k, a) for k in res for a in res if a != k and E['gente'][a].get('papel') in ('mercador', 'taverneiro', 'nobre', 'ladino', 'alquimista')] or [(k, a) for k in res for a in res if a != k]
    c = [x for x in c if x[0] == _quem(E, pid, [x[0]], (), rs)]
    if not c: return None
    k, a = rs.choice(c); return dict(de=k, alvo=a, objeto=rs.choice(P.OBJETOS))


def _furtos(E, lid):
    """os furtos de verdade dos últimos dias, com o dono da bolsa a morar ali: [(vítima, ladrão, quanto)], do registro (o evento "querer" do ladino)"""
    arq = os.path.join(estado.pasta(), 'eventos.jsonl'); rabo = []; hoje = _dia(E)
    if os.path.exists(arq):
        with open(arq, 'rb') as f: f.seek(max(0, os.path.getsize(arq) - 1_500_000)); rabo = [json.loads(l) for l in f.read().decode('utf-8', 'ignore').splitlines()[1:] if '"querer"' in l and 'furta' in l]
    out = []
    for e in rabo + [e for e in E['_novos'] if e['tipo'] == 'querer']:
        if e.get('dia', 0) < hoje - P.FURTO_DIAS or not re.match(r'alguém furta \d+ de prata de ', e.get('texto') or ''): continue
        x = [y for y in e.get('efeitos') or [] if len(y) == 5 and y[0] == 'pessoa' and y[2] == 'moedas']; v = next((y for y in x if y[4] < 0), None); t = next((y for y in x if y[4] > 0), None)
        if v and t and _vivo(E, v[1]) and _vivo(E, t[1]) and _p(E, v[1]).get('lugar') == lid and _p(E, t[1]).get('moedas', 0) >= 5: out.append((v[1], t[1], int(t[4])))
    return out


def _a_quem_foi(E, pid, lid, rs, res):
    ja = set(porta._m(E, pid).get('mortos') or []); c = [x for x in _furtos(E, lid) if x[0] in res and x[1] != pid and f'furto:{x[0]}:{x[1]}' not in ja and x[0] == _quem(E, pid, [x[0]], (), rs)]
    if not c: return None
    v, t, q = c[-1]; return dict(de=v, alvo=v, ladrao=t, valor=q)


def _a_divida(E, pid, lid, rs, res):
    c = [k for k in res if E['gente'][k]['moedas'] >= 25]
    if not c: return None
    a = rs.choice(c); de = _quem(E, pid, res, P.BATE['divida']['papeis'], rs, fora=(a,)); v = min(P.DIVIDA_MAX, int(E['gente'][a]['moedas'] * rs.uniform(*P.DIVIDA)))
    return dict(de=de, alvo=a, valor=v, quer=max(3, round(v * P.DIVIDA_PARTE))) if de else None


ACHA = dict(vigia=_a_vigia, acompanha=_a_acompanha, fera=_a_fera, mau_olhado=_a_mau_olhado, casa=_a_casa, perdido=_a_perdido, marca=_a_marca, doente=_a_doente, volta=_a_volta, quem_foi=_a_quem_foi, divida=_a_divida,
            luto=lambda E, pid, lid, rs, res: _a_casa(E, pid, lid, rs, res, 'luto'))


# ---------- as frases ----------
def _feras(esp, n):
    import caca
    e = estado.especie(esp); return f"{'um' if e['artigo'] == 'o' else 'uma'} {e['nome']}" if n == 1 else caca._nome(esp, n)


def nomes(E, pid, L):
    """os nomes que as frases do molde usam"""
    n = dict(eu=_nm(E, pid), de=_nm(E, L['de']), alvo=_nm(E, L['alvo']) if L.get('alvo') else '', morto=_nm(E, L['morto']) if L.get('morto') else '', quem=_nm(E, L['quem']) if L.get('quem') else '',
             ladrao=_nm(E, L['ladrao']) if L.get('ladrao') else '', destino=_nm(E, L['destino']) if L.get('destino') else '', onde=estado.em(E, L['onde']), **{k: L.get(k) or '' for k in ('objeto', 'valor', 'motivo', 'porque', 'laco')})
    if L.get('esp'): n['feras'] = _feras(L['esp'], L['n'])
    elif L.get('gang'): n['feras'] = estado.tantos(L['n'], 'salteador', 'salteadores')
    if L.get('er') in E['lugares']: n.update(onde_mato=estado.em(E, L['er']), o_mato=E['lugares'][L['er']]['nome'], de_onde=estado.de(E, L['er']))
    elif L.get('est') in E['lugares']: n.update(de_onde=estado.de(E, L['est']))
    return n


def pede_diz(E, pid, L):
    t = P.BATE[L['mod']]['pede'].format(**nomes(E, pid, L)); return t.replace(' rondam ', ' ronda ') if L['mod'] == 'vigia' and L.get('n') == 1 else t


def chance_curta(E, pid, L):
    """a chance de cada jeito, numa linha (a mesa e a caixa)"""
    if L['mod'] == 'vigia': return chance_diz(E, pid, L)
    out = []
    for modo, t in (P.TESTE.get(L['mod']) or {}).items():
        c = conta(E, pid, L, modo); out.append((f"{t['diz']}: " if t.get('diz') else '') + f"`porta.py faz{' ' + modo if modo else ''}`, {c['atributo']}, {_pc(c['chance'])} (com `calma` no fim, {_pc(conta(E, pid, L, modo, True)['chance'])})")
    return ' · '.join(out)


def _vence(E, L, c, m):
    """(a noite de guarda) os dois números, ditos de quem são: com alguém ao lado, os dois vencem, e quem morre é ele"""
    return f"você e {_nm(E, L['junto'])} vencem {porta.cem(c)}, e você morre em {porta.cem(m)}" if L.get('junto') else f"você vence {porta.cem(c)} e morre em {porta.cem(m)}"


def chance_diz(E, pid, L):
    """a chance de cada jeito de fazer, com a conta inteira e o comando (o aceite e o `porta.py ver`)"""
    if L['mod'] == 'vigia': return f"de cada 100 lutas como esta, descansado e {porta.so_faz(_p(E, pid))}, {_vence(E, L, L['chance'], L.get('risco', 0))}"
    if L['mod'] not in P.TESTE: return ''
    out = []
    for modo, t in P.TESTE[L['mod']].items():
        c = conta(E, pid, L, modo); k = conta(E, pid, L, modo, True); cmd = f"porta.py faz{' ' + modo if modo else ''}"
        out.append(f"`{cmd}`{', ' + t['diz'] if t.get('diz') else ''}: {c['atributo']} contra {c['contra']}{c['porque']}, {_pc(c['chance'])}; com calma (`{cmd} calma`, um bloco a mais), {_pc(k['chance'])}")
    return ' · '.join(out)


def _opcoes(E, pid, L):
    """as respostas do pedido, com a chance de hoje ao lado de aceitar: é o que o jogador lê antes de escolher"""
    if L['mod'] == 'vigia': c = f"de 100 noites destas, {porta.so_faz(_p(E, pid))}, {_vence(E, L, L['chance'], L.get('risco', 0))}"
    elif L.get('briga'): c = porta.briga(L['esp'], *L['briga'], so=porta.so_faz(_p(E, pid)))
    elif L.get('est') in E['lugares']: c = porta.estrada_diz(E, L['est'])
    else: c = ', '.join(_pc(conta(E, pid, L, m)['chance']) + (f" {t['diz']}" if t.get('diz') else '') for m, t in (P.TESTE.get(L['mod']) or {}).items()); c = c and f'no Dia {_dia(E)}, ' + c      # (a equipe, a estrada) o dia da conta: a pergunta fica no RETOMAR, e o "hoje" de três dias atrás desmentia o `porta.py ver`
    c = f' ({c})' if c else ''; paga = L.get('paga') or L.get('troca')
    return ({'a': f"aceitar, por {paga_diz(E, L)}{c}"} if paga else {}) | {'b': f"aceitar sem cobrar{'' if paga else c}: {_nm(E, L['de'])} não esquece", 'c': 'dizer não'}


def _motivo(E, pid, L):
    """o que a caixa diz ao lado das respostas: até quando dá para fazer, e a chance de cada jeito, com o dia em que foi medida"""
    return f"dá para fazer até o Dia {L['ate']}" + (f"; no Dia {_dia(E)}, {chance_curta(E, pid, L)}" if L['mod'] in P.TESTE else '') + ('; cada dia que passa fica mais difícil' if L['mod'] == 'perdido' else '')


def fresco(E, xid, x):
    """(caixa.linhas) o pedido que ainda espera resposta, com a conta do corpo de agora, a mesma do `porta.py ver`"""
    eu = estado.eu(E); L = eu and _L(E, eu)
    return dict(x, opcoes=_opcoes(E, eu, L), motivo=_motivo(E, eu, L)) if L and L.get('xid') == xid and L.get('fase') == 'pedida' and not _acabou(E, L) else x


def noite_hoje(E, pid, L):
    """(porta.py ver) a mesma noite de guarda, com o corpo de agora: a frase, ou ''"""
    if L['mod'] != 'vigia' or L['fase'] != 'aberta': return ''
    junto = L.get('junto') if L.get('junto') and _vivo(E, L['junto']) else None
    c, _, m = porta.mede(E, [estado.lutador(E, k) for k in (pid, junto) if k], _bando(E, L)); return f"Com o corpo de agora e {porta.so_faz(_p(E, pid))}, de cada 100 noites destas, {_vence(E, dict(L, junto=junto), c, m)}."


def como(E, pid, L, curto=False):
    """o que fazer agora, com o comando exato (curto: a linha da mesa)"""
    n = nomes(E, pid, L); mod = L['mod']; onde = '' if _p(E, pid).get('lugar') == L['onde'] else f" {n['onde']}"
    if L['fase'] == 'luta': return 'a luta desta noite está aberta: `ato.py luta`'
    if L['fase'] == 'achou': d, c = _saidas(E, pid, L, n); return f"foi {n['ladrao']}: `porta.py faz denuncia` ({d}) ou `porta.py faz cala` ({c})"
    if L['fase'] == 'cobrou': return f"os {L['valor']} de prata que {n['alvo']} devia estão com você: `porta.py faz entrega`{onde}, a {n['de']}"
    if mod == 'vigia': return f"`porta.py faz`{onde}, de noite (das 20h às 4h): {chance_diz(E, pid, L)}"
    if mod == 'acompanha' and _p(E, pid).get('lugar') == L['destino'] == _p(E, L['de']).get('lugar'): return 'vocês já chegaram: `porta.py faz`'      # (a equipe, a estrada) mandava viajar para onde os dois já estavam
    if mod == 'acompanha' and estado.viajante(E, L['de']) == pid: return f"{n['de']} já vai com você: `viagem.py segue` até {n['destino']}, e lá `porta.py faz`"
    if mod == 'acompanha' and _p(E, L['de']).get('lugar') == L['destino']: return f"{n['de']} já está {estado.em(E, L['destino'])}: vá até lá, e `porta.py faz`"
    if mod == 'acompanha' and _p(E, pid).get('lugar') != L['onde']: return f"{'a espera é' if curto else n['de'] + ' espera'} {n['onde']}: volte lá, e então `viagem.py ir {L['destino']} com={L['de']}`"      # (a conferência) mandava ir para onde ele já estava, ou por estrada que dali não há
    if mod == 'acompanha': return f"`viagem.py ir {L['destino']} com={L['de']}` ({porta.estrada_diz(E, L['est'])}), e lá `porta.py faz`" + ('' if curto else f'. {P.LEVA_AVISO[:-1]}')
    if mod == 'fera': return f"`caca.py sair {L['er']} alvo={L['esp']}` ({porta.serve(E, pid, 'caça', L['esp'], L['ev0'])} de {L['n']}), e depois `porta.py faz`{onde}"
    return (chance_curta if curto else chance_diz)(E, pid, L) + (f" ({estado.em(E, L['onde'])})" if onde else '') + (' · hoje já tentou: só amanhã' if L.get('tentou') == _dia(E) else '')


def paga_diz(E, L):
    if L.get('fiado'): return 'sem paga: fica devendo a você'
    return porta.paga_diz(E, dict(paga=L.get('paga') or 0, troca=L.get('troca'), de=(L.get('troca') or {}).get('com') or L['de']))


# ---------- a batida ----------
def _calibra(E, pid, L, rs):
    """o número do teste: o mais alto que ainda lhe dá a chance sorteada em CHANCE_ALVO (procuram-no para o que está ao alcance da mão dele)"""
    alvo = rs.uniform(*P.CHANCE_ALVO); lo, hi = P.CONTRA
    return next((c for c in range(hi, lo, -1) if max(conta(E, pid, dict(L, contra=c), m)['chance'] for m in P.TESTE[L['mod']]) >= alvo), lo)      # (a conferência) pelo jeito em que ele é melhor: medido só pelo primeiro, o guerreiro cobrava a dívida pelo medo com 95%


def _paga(E, pid, L, quer, rs):
    """a paga combinada: da bolsa de quem pede, até P.BOLSA dela; se não chega a 60% do que valia, cama e comida, matéria ou ensino; se nem isso, nada (só de graça)"""
    if L['mod'] == 'divida': return dict(paga=quer, troca=None)      # sai da dívida que ele cobrou
    bolsa = int((_p(E, L['de']).get('moedas') or 0) * P.BOLSA)
    if bolsa >= max(3, 0.6 * quer): return dict(paga=min(quer, bolsa), troca=None)
    k, t = porta._troca(E, L['onde'], pid, quer, (), rs)
    return dict(paga=0, troca=dict(t, com=L['de'] if t['k'] == 'casa' else k) if t else None)


def bate(E, pid, so=None):
    """alguém bate: escolhe o molde pela mão dele e pelo que há no mundo, e põe o pedido na caixa, com a pergunta aberta. O id do pedido, ou None (ninguém tem motivo hoje). `so`: um molde só (a prova)"""
    import caixa, regiao
    p = E['gente'][pid]; lid = p['lugar']; m = porta._m(E, pid); hoje = _dia(E)
    if estado.fora(E, pid) or not regiao.povoado(E, lid) or len(caixa.abertos(E)) >= M.CAIXA_MAX: return None
    rs = estado.sorte(E, f"porta|bate|{pid}|{p['nome']}"); res = _res(E, pid, lid); mm = maos(E, pid); ja = (m.get('mods') or [])[-4:]; c = None
    pesa = {so: 1} if so else {k: x for k, x in ((k, _peso(E, pid, Y, mm)) for k, Y in P.BATE.items()) if x > 0}
    for w in ({k: x for k, x in pesa.items() if k not in ja}, {k: x for k, x in pesa.items() if k in ja[:-1]}, {k: x for k, x in pesa.items() if k in ja[-1:]}):      # o que veio há pouco só volta se não há outro motivo no lugar
        while w and not c:
            ks = sorted(w); mod = rs.choices(ks, [w[k] for k in ks])[0]; w.pop(mod); c = ACHA[mod](E, pid, lid, rs, [k for k in res if not _sabe(E, k, mod)])
    if not c: return None
    Y = P.BATE[mod]; mais = c.pop('mais', []); xid = f"cx{((E['mundo'].get('seq') or {}).get('caixa') or 0) + 1:04d}"; resp = Y.get('resposta', P.RESPOSTA)
    L = dict(id=f'b{hoje}', xid=xid, mod=mod, onde=lid, desde=hoje, ate=hoje + resp + Y['prazo'], fase='pedida', ev0=E['relogio']['eventos'], **c)
    if mod in P.TESTE: L['contra'] = _calibra(E, pid, L, rs)
    quer = L.pop('quer', None) or round(Y['paga'] * (1 + P.PAGA_CONTRA * max(0, L.get('contra', 0) - P.PAGA_BASE_CONTRA))); L.update(_paga(E, pid, L, quer, rs))
    op = _opcoes(E, pid, L)
    marca = [f"{mod}:{L['morto']}"] if L.get('morto') else [f"furto:{L['de']}:{L['ladrao']}"] if L.get('ladrao') else []
    m2 = dict(m, L=L, ult=hoje, prox=hoje + rs.randint(*P.INTERVALO), quem=((m.get('quem') or []) + [L['de']])[-8:], mods=((m.get('mods') or []) + [mod])[-6:], mortos=((m.get('mortos') or []) + marca)[-24:])
    k = caixa.nova(E, L['de'], pede_diz(E, pid, L), hoje + resp, op, {a: [] for a in op}, 'c', motivo=_motivo(E, pid, L), mais=[porta._poe(pid, m2)] + mais)
    if k: caixa.pergunta(E, k)
    if k and L.get('quem'): _nota(E, f"o mau-olhado de {_nm(E, L['de'])} é a mágoa de {_nm(E, L['quem'])} ({L['fato']})")
    if k and L.get('ladrao'): _nota(E, f"quem abriu a casa de {_nm(E, L['de'])} foi {_nm(E, L['ladrao'])}")
    return k


def sem_culpa(E, pid):
    """disse não: a história segue sem ele, e acaba em um ou dois dias (a mágoa de quem ouviu o não é à parte: a Brecha a tira)"""
    L = _L(E, pid); return [_com(E, pid, dict(L, fase='sem', depois=_dia(E) + estado.sorte_fixa(E, f"porta|sem|{L['id']}|{_nm(E, L['de'])}").randint(1, 2)))]


def responde(E, pid, xid, letra, porque=''):
    """a resposta do pedido na caixa: a) aceita · b) aceita sem cobrar · c) diz não (ou calou): a coisa se resolve sem ele"""
    import gente
    L = _L(E, pid); x = E['mundo']['caixa'][xid]; de = L['de']; n = _nm(E, de); dito = f"o pedido {xid} ({n}): {x['opcoes'][letra]}" + (f' ({porque})' if porque else ''); lid = E['gente'][pid]['lugar']
    if _acabou(E, L): _perdeu(E, pid, L); return f'{xid}: já não há o que fazer: a morte chegou antes.'
    if letra == 'c':
        estado.aplica(E, 'caixa', [porta._fecha_ef(xid, letra)] + sem_culpa(E, pid) + gente.lembra(E, de, pid, 'disse não quando eu bati à porta', P.RECUSA_PESO), onde=lid, quem=[pid], texto=dito)
        return f'{xid}: você disse não. {n} vai resolver como puder.'
    novo = dict(L, fase='aberta', **(dict(paga=0, troca=None, fiado=True) if letra == 'b' else {}))
    estado.aplica(E, 'caixa', [porta._fecha_ef(xid, letra), _com(E, pid, novo)], onde=lid, quem=[pid], texto=dito)
    return f"{xid}: você aceitou ({paga_diz(E, novo)}). Até o Dia {L['ate']}. {como(E, pid, novo)}." + (' ' + porta.aviso(E, pid, L['esp']) if L['mod'] == 'fera' else '')


def negocia(E, pid, xid, o_que, degrau):
    """(porta.negocia) mais prazo (para responder e para fazer), ou mais paga: +25% ou +50%, até P.BOLSA do que quem pede tem (a da dívida, até P.BOLSA dela). (degrau, o que muda, os efeitos)"""
    import fala, tabelas_habilidades as H
    L = _L(E, pid); x = E['mundo']['caixa'][xid]; de = L['de']
    if o_que in (L.get('negociou') or ()): sys.exit(f"{'o prazo' if o_que == 'prazo' else 'a paga'} deste pedido já mudou uma vez: {_nm(E, de)} não muda outra. Nada mudou.")      # (a conferência) pedida e ganha quatro vezes no mesmo dia, a paga ia de 17 a 40
    L = dict(L, negociou=list(L.get('negociou') or []) + [o_que])
    if o_que == 'prazo': n = H.CAIXA_PRAZO; return 'pequeno', f"o prazo vai ao Dia {x['prazo'] + n}, e o da coisa, ao Dia {L['ate'] + n}", [['mundo', 'caixa', xid, 'prazo', 'poe', x['prazo'] + n], _com(E, pid, dict(L, ate=L['ate'] + n))]
    if o_que != 'paga': sys.exit('na caixa se negocia o prazo ou a paga')
    degrau = fala.degrau_de(degrau or 'medio')
    if degrau not in H.CAIXA_PAGA: sys.exit('mais paga é médio (+25%) ou grande (+50%)')
    if L.get('troca') or not L.get('paga'): sys.exit(f"{_nm(E, de)} não tem prata para pagar: a paga é {paga_diz(E, L)}" if L.get('troca') else f"{_nm(E, de)} não tem com que pagar")
    nova = int(min(L['paga'] * (1 + H.CAIXA_PAGA[degrau]), P.BOLSA * (L['valor'] if L['mod'] == 'divida' else _p(E, de).get('moedas') or 0)))
    if nova <= L['paga']: sys.exit(f"{_nm(E, de)} não tem prata para pagar mais")
    novo = dict(L, paga=nova); return degrau, f"a paga vai a {nova} de prata", [['mundo', 'caixa', xid, 'opcoes', 'poe', _opcoes(E, pid, novo)], _com(E, pid, novo)]


# ---------- o fecho ----------
def _fecho(E, pid, L, txt, ef=(), ok=None, veio=True, peso=1, calado=False):
    """(os efeitos do fim, o que a mesa ouve da paga). ok: True (fez) · False (tentou, e falhou) · None (acabou sem ele: veio=False se prometeu e faltou, True se tentou até o fim). A paga, a memória de quem pediu, a notícia, a experiência de uma missão, e a conta da próxima"""
    import gente, noticias, nivel, dons
    Y = P.BATE[L['mod']]; de = L['de']; hoje = _dia(E); ef = list(ef); m = porta._m(E, pid); diz = []; n = nomes(E, pid, L)
    if ok and _vivo(E, de):
        v = 0 if L.get('fiado') else min(int(L.get('paga') or 0), int(_p(E, de).get('moedas') or 0) + sum(y[4] for y in ef if y[:3] == ['pessoa', de, 'moedas']))
        if v > 0: ef += [['pessoa', de, 'moedas', 'soma', -v], ['pessoa', pid, 'moedas', 'soma', v]]; diz.append(f'{v} de prata')
        if L.get('troca') and not L.get('fiado'):
            t = porta.paga_ef(E, dict(de=L['troca'].get('com') or de, onde=L['onde'], troca=L['troca']), pid); ef += t; diz += [paga_diz(E, L)] if t else []
        ef += gente.lembra(E, de, pid, Y['lembra'].format(**n), 3 + (P.FIADO if L.get('fiado') else 0), ajudou=True)
    if ok and not dons.calado(E, pid): ef.append(['pessoa', pid, 'fama', 'soma', 1]); diz.append('fama +1')
    if ok is None and veio is False: ef += gente.lembra(E, de, pid, 'prometeu e não veio', P.FALTA_PESO)
    elif ok is None and veio and veio != 'morto': ef += gente.lembra(E, de, pid, 'veio, e fez o que pôde', 1)
    if txt and not calado: ef += noticias.nova(E, L['onde'], txt, peso, ('porta',), quem=pid if ok is not None else None, ja=ef)
    if ok:
        xp = nivel.feito(E, pid, [nivel.nivel_missao(0)], 'missao', Y['titulo'], ja=ef); ef += xp; fr = nivel.frase(E, pid, xp)
        if fr: diz.append(fr)
    if ok and L.get('esp') and (L['mod'] == 'fera' or L.get('mortos')): m = porta.pago(E, pid, L['esp'], *((L['n'], L['ev0']) if L['mod'] == 'fera' else (L['mortos'], E['relogio']['eventos'])))      # o mesmo bicho não paga também a missão do quadro
    if L.get('volta') and _vivo(E, de) and ['pessoa', de, 'estado', 'poe', 'morto'] not in ef: m = dict(m, voltas=(m.get('voltas') or []) + [[de, L['onde'], L['destino'], hoje + L['volta']]])      # quem foi à feira volta para casa
    return ef + [porta._poe(pid, dict(m, L=None, prox=max(m.get('prox') or 0, hoje + P.FOLGA), fim=((m.get('fim') or []) + [f'Dia {hoje}: {txt}'])[-5:]))], diz


def _pv(E, k, v): g = E['gente'][k]; v = max(1 - g['pv'], min(estado.pv_max(g) - g['pv'], int(v))); return [['pessoa', k, 'pv', 'soma', v]] if v else []
def _lembra(E, k, de, o_que, peso): import gente; return gente.lembra(E, k, de, o_que, peso)
def _capitao(E, lid): return next((k for k in porta._moradores(E, lid) if E['gente'][k].get('papel') == 'capitão'), None)


def _deu(E, pid, L, modo, ok):
    """o que o teste fez no mundo: (a frase, os efeitos, ok: True/False/None para "ainda não acabou", o pedido como fica se não acabou, o que só o personagem ouve, a notícia cala?)"""
    n = nomes(E, pid, L); mod = L['mod']; al = L.get('alvo'); f = n
    if mod == 'mau_olhado':
        if ok: return f"{f['eu']} tirou o mau-olhado de {f['alvo']}, e a cor voltou", _pv(E, al, L['dano']), True, None, f"Vinha de {f['quem']}, que guarda isto: \"{L['fato']}\". Só você sabe.", False
        return f"{f['eu']} tentou tirar o mau-olhado de {f['alvo']}, e não saiu", _pv(E, al, -0.1 * estado.pv_max(E['gente'][al])), False, None, '', False
    if mod == 'casa':
        fam = [k for k in _todos_de(E, pid, L['onde']) if L['morto'] in (_p(E, k).get('lacos') or {}) and k != L['de']][:3]
        if ok: return f"a casa de {f['morto']} voltou a dormir: {f['eu']} ficou lá até ela sossegar, e falou com quem não queria ir", [y for k in fam for y in _lembra(E, k, pid, f"falou com {f['morto']} por nós", 1)], True, None, '', False
        return f"{f['eu']} ficou na casa de {f['morto']} até não aguentar, e saiu de lá sem cor no rosto", [['pessoa', pid, 'sono', 'soma', 2]], False, None, 'A casa não quis ouvir, e tirou-lhe o sono (sono +2).', False
    if mod == 'perdido':
        if ok: return f"{f['eu']} achou {f['alvo']} {f['onde_mato']}, com vida", [['pessoa', al, 'lugar', 'poe', L['onde']]] + _lembra(E, al, pid, 'me achou no mato', 4), True, None, '', False
        return f"{f['eu']} procurou {f['alvo']} {f['onde_mato']}, e não achou rastro", [], None, dict(L, buscas=L.get('buscas', 0) + 1), f"Dá para tentar de novo, até o Dia {L['ate']}; cada busca e cada dia deixam mais difícil.", False
    if mod == 'marca':
        import frentes
        if ok:
            c = L['campo']; E2 = dict(E, mundo=dict(E['mundo'], oculto=dict(E['mundo'].get('oculto') or {}, **{f"frente/{L['frente']}/{c}": _dia(E)})))
            return f"{f['eu']} leu a marca da porta de {f['de']}", [['mundo', 'oculto', f"frente/{L['frente']}/{c}", 'poe', _dia(E)]], True, None, f"A marca diz {dict(passo='há quanto tempo isto anda', dono='quem está por trás', meta='o que se quer', onde='de onde vem')[c]}: {frentes.diz(E2, pid, L['frente']).split(' · ', 1)[1]} (a {L['frente']} da sua lista).", False
        return f"{f['eu']} olhou a marca da porta de {f['de']}, e não soube dizer o que era", [], False, None, 'Você olhou o risco de todos os lados, e ele não lhe disse nada.', False
    if mod == 'doente':
        doente = (E['gente'][al].get('marca') or {}).get('u_doente')
        if ok: return f"a febre largou {f['alvo']}: {f['eu']} não saiu do pé da cama", ([['pessoa', al, 'marca.u_doente', 'poe', None]] if doente else []) + _pv(E, al, L['dano']) + (_lembra(E, al, pid, 'tirou a febre de mim', 3) if al != L['de'] else []), True, None, '', False
        return f"{f['eu']} cuidou de {f['alvo']}, e a febre não cedeu", [], None, dict(L, tentou=_dia(E)), f"Dá para tentar de novo amanhã, até o Dia {L['ate']}.", False
    if mod == 'volta':
        if ok and not modo: return f"{f['objeto']} apareceu de manhã à porta de {f['de']}, e ninguém sabe quem trouxe", [], True, None, f"{f['alvo']} não viu nada.", False
        if ok: return f"{f['eu']} falou com {f['alvo']}, e {f['objeto']} voltou para {f['de']}", [], True, None, '', False
        if not modo: return f"{f['alvo']} pegou {f['eu']} com a mão no baú", _lembra(E, al, pid, 'mexeu no que era meu', -3) + ([['pessoa', pid, 'fama', 'soma', -1]] if _p(E, pid).get('fama') else []), False, None, 'Isso corre de boca em boca.', False
        return f"{f['alvo']} fechou a porta na cara de {f['eu']}: {f['objeto']} fica onde está", [], False, None, '', False
    if mod == 'quem_foi':
        if ok: return f"{f['eu']} já sabe quem abriu a casa de {f['de']}", [], None, dict(L, fase='achou'), f"Foi {f['ladrao']}" + (', que criou você' if L['ladrao'] in porta.criou(E, pid) else '') + ". Só você sabe. `porta.py faz denuncia`: {} · `porta.py faz cala`: {}.".format(*_saidas(E, pid, L, f)), True
        return f"ninguém soube quem abriu a casa de {f['de']}", [], False, None, 'O rastro acabou na rua.', False
    if mod == 'divida':
        v = min(L['valor'], int(E['gente'][al]['moedas'])); raiva = _lembra(E, al, pid, 'arrancou prata de mim com ameaça' if ok else 'quis arrancar prata de mim com ameaça', -3) if modo else []
        if ok: return f"{f['alvo']} pagou o que devia, na mão de {f['eu']}", [['pessoa', al, 'moedas', 'soma', -v], ['pessoa', pid, 'moedas', 'soma', v]] + raiva, None, dict(L, fase='cobrou', valor=v), f"Os {v} de prata estão com você: `porta.py faz entrega`, a {f['de']}, que paga a sua parte. Ficar com eles também se pode, e {f['de']} vai saber.", True
        return f"{f['alvo']} riu da cobrança de {f['eu']}" if not modo else f"{f['alvo']} não teve medo de {f['eu']}, e contou na taverna", raiva + ([['pessoa', pid, 'fama', 'soma', -1]] if modo and _p(E, pid).get('fama') else []), False, None, '', False
    fam = [k for k in _todos_de(E, pid, L['onde']) if L['morto'] in (_p(E, k).get('lacos') or {}) and k != L['de']][:3]      # o luto
    if ok: return f"{f['eu']} falou por {f['morto']}, e houve quem chorasse de novo", [y for k in fam for y in _lembra(E, k, pid, f"falou por {f['morto']}", 2)], True, None, '', False
    return f"{f['eu']} falou por {f['morto']}, e ninguém levantou os olhos", [], False, None, '', False


# ---------- o que ele faz ----------
def _aberto_ou_sai(E, pid):
    L = _L(E, pid)
    if not L or L['fase'] == 'sem': sys.exit('ninguém espera nada de você agora. Nada mudou.')
    if L['fase'] == 'pedida': sys.exit(f"{_nm(E, L['de'])} ainda espera a sua resposta: `caixa.py responde {L['xid']} LETRA`. Nada mudou.")
    return L


def _no_lugar(E, pid, lid, n):
    if E['gente'][pid]['lugar'] != lid: sys.exit(f"isto se faz {estado.em(E, lid)}, onde {n} espera; você está {estado.em(E, E['gente'][pid]['lugar'])}. Nada mudou.")


def _sai(E, pid, L, r, txt, diz, dito, parou=''):
    import teste
    return '\n'.join(([teste.diz(E, r)] if r else []) + [txt[0].upper() + txt[1:] + '.' + (f' {dito}' if dito else '')] + ([f"De {_nm(E, L['de'])}: " + ', '.join(diz) + '.'] if diz else []) + ([f'PAROU: {parou}'] if parou else []))


def faz(E, pid, pals=()):
    """`porta.py faz [JEITO] [calma]`: faz o que pediram. O dado rola uma vez, com o número que a mesa disse"""
    import ato, teste
    L = _aberto_ou_sai(E, pid); pals = [str(x).lower() for x in pals]; mod = L['mod']; de = L['de']; n = _nm(E, de); calma = 'calma' in pals; pals = [x for x in pals if x != 'calma']
    jeitos = dict(achou=('denuncia', 'cala'), cobrou=('entrega',)).get(L['fase']) or tuple(P.TESTE.get(mod, {'': 0})); modo = pals[0] if pals else ''
    if len(pals) > 1 or modo not in jeitos or (calma and (mod not in P.TESTE or L['fase'] != 'aberta')):
        sys.exit('este pedido se faz assim: ' + ' ou '.join(f"`porta.py faz{' ' + j if j else ''}`" for j in jeitos) + ('' if mod not in P.TESTE or L['fase'] != 'aberta' else ' (e `calma` no fim, por um bloco a mais)') + '. Nada mudou.')
    if L['fase'] == 'luta': sys.exit(f"a luta desta noite está aberta: `ato.py luta roda {L['luta']} \"{_nm(E, pid)}: {porta.ordem_simples(_p(E, pid))}\"`. Nada mudou.")
    p = estado.presente(E, pid, 'atender quem pediu')
    if not _vivo(E, de): _perdeu(E, pid, L); return f'{n} morreu: já não há quem espere.'
    if mod == 'acompanha': return _chegou(E, pid, L)
    if _mudou(E, L): return _foi(E, pid, L) + ': já não há o que fazer.'
    _no_lugar(E, pid, L['onde'], n)
    if L['fase'] == 'achou': return _ladrao(E, pid, L, modo)
    if L['fase'] == 'cobrou': return _entrega(E, pid, L)
    if mod == 'vigia': return _guarda(E, pid, L)
    if mod == 'fera': return _fera(E, pid, L)
    if L.get('alvo') and not _vivo(E, L['alvo']): _perdeu(E, pid, L); return f"{_nm(E, L['alvo'])} morreu: já não há o que fazer."
    if L.get('tentou') == _dia(E): sys.exit(f"hoje você já tentou: a febre de {_nm(E, L['alvo'])} se trata de novo amanhã. Nada mudou.")
    if mod == 'doente' and not (E['gente'][L['alvo']].get('marca') or {}).get('u_doente'): return _sarou(E, pid, L)
    c = conta(E, pid, L, modo, calma); r = teste.rola(E, P.BATE[mod]['titulo'], c['atributo'], c['contra'], mais=c['mais'], quem=pid)
    txt, ef, fim, novo, dito, calado = _deu(E, pid, L, modo, r['passou']); treino = [['pessoa', pid, 'treino.' + c['mao'], 'soma', 1]] if c['mao'] else []; diz = []
    if fim is None: ef = list(ef) + [_com(E, pid, novo)]
    else:
        ef, diz = _fecho(E, pid, L, txt, ef, ok=fim, calado=calado)
        if fim is False and mod in P.SEGUE: ef = ef[:-1] + [porta._poe(pid, dict(ef[-1][4], L=dict(L, fase='sem', depois=_dia(E) + estado.sorte_fixa(E, f"porta|segue|{L['id']}").randint(1, 2))))]      # (a última é a marca da porta) a história segue sem ele
    bl = P.TESTE[mod][modo]['blocos'] + calma; _, pq = ato.passa(E, pid, 1, 'missao', esforco='leve', texto=txt, mais=lambda i: ef + treino)
    if bl > 1 and not pq and E['gente'][pid]['estado'] == 'vivo': _, pq = ato.passa(E, pid, bl - 1, 'investigar', esforco='leve', texto=f"{p['nome']} acaba o que foi fazer ({P.BATE[mod]['titulo']})")
    return _sai(E, pid, L, r, txt, diz, dito, pq)


def _curou(E, pid, L):
    """ele já tirou a febre pela porta de sempre (`cura.py doente`): quem sarou lembra"""
    return any(m.get('de') == pid and m.get('o_que') == 'tirou a febre de mim' and m.get('dia', 0) >= L['desde'] for m in _p(E, L['alvo']).get('memoria') or [])


def _sarou(E, pid, L):
    """a febre já não está: foi ele (e a paga é a mesma), ou foi outro"""
    n = nomes(E, pid, L); ok = _curou(E, pid, L); txt = f"a febre largou {n['alvo']}: {n['eu']} não saiu do pé da cama" if ok else f"a febre de {n['alvo']} já tinha passado"
    ef, diz = _fecho(E, pid, L, txt, ok=ok); estado.aplica(E, 'missao', ef, onde=L['onde'], quem=[pid, L['de']], texto=txt); return _sai(E, pid, L, None, txt, diz, '')


def _saidas(E, pid, L, n):
    """quem descobriu o ladrão: o que a denúncia e o silêncio dão e custam hoje. A prata que já se foi não se promete; e, se foi quem o criou, a casa se fecha"""
    t = L['ladrao']; tem = int(_p(E, t).get('moedas') or 0) if _vivo(E, t) else 0
    volta = f"a prata volta a {n['de']}" if tem >= L['valor'] else f"volta a {n['de']} o que resta da prata" if tem else 'a prata já se foi'
    if not _vivo(E, t): return f'{volta}, e {n["ladrao"]} já morreu', 'ninguém mais mexe nisso'
    return f"{volta}, e {n['ladrao']} não perdoa" + (', nem lhe dá mais cama e prato' if t in porta.criou(E, pid) else ''), f"{n['ladrao']} " + ('lhe dá uma parte, e ' if tem else '') + 'não esquece'


def _sem_perdao(E, k, pid):
    """quem foi entregue não perdoa, nem sendo quem o criou: a opinião vai a −3 ou pior, seja qual for a de antes (um fato pesa até 5, e o que falta vem em mais de um)"""
    import gente
    falta = max(4, gente.opiniao(E, k, pid)[0] + 3); ef = []
    for o_que in ('me entregou', 'por isso perdi o nome aqui', 'e eu confiava em quem me entregou'):
        if falta > 0: w = min(M.MEMORIA_PESO, falta); ef += _lembra(E, k, pid, o_que, -w); falta -= w
    return ef


def _ladrao(E, pid, L, modo):
    n = nomes(E, pid, L); t = L['ladrao']; tem = int(_p(E, t).get('moedas') or 0) if _vivo(E, t) else 0
    if modo == 'denuncia':
        v = min(L['valor'], tem); cap = _capitao(E, L['onde'])
        ef = ([['pessoa', t, 'moedas', 'soma', -v], ['pessoa', L['de'], 'moedas', 'soma', v]] if v else []) + _sem_perdao(E, t, pid) + (_lembra(E, cap, pid, 'achou um ladrão', 1) if cap and cap != t else [])
        txt = f"{n['eu']} disse quem abriu a casa de {n['de']}: foi {n['ladrao']}" + (f', e {v} de prata voltaram' if v else ', e a prata já tinha ido'); ef, diz = _fecho(E, pid, L, txt, ef, ok=True, peso=2)
        casa = _vivo(E, t) and t in porta.criou(E, pid); estado.aplica(E, 'missao', ef, onde=L['onde'], quem=[pid, L['de']] + ([t] if _vivo(E, t) else []), texto=txt)
        return _sai(E, pid, L, None, txt, diz, f"{n['ladrao']} fechou-lhe a porta: ali já não há cama nem prato de graça." if casa else '')
    v = min(tem, max(1, int(L['valor'] * P.CALA_PARTE))); ef = ([['pessoa', t, 'moedas', 'soma', -v], ['pessoa', pid, 'moedas', 'soma', v]] if v else []) + _lembra(E, t, pid, 'sabia, e calou', 3)
    txt = f"ninguém soube quem abriu a casa de {n['de']}"; ef, _ = _fecho(E, pid, L, txt, ef, ok=False); estado.aplica(E, 'missao', ef, onde=L['onde'], quem=[pid] + ([t] if _vivo(E, t) else []), texto=f"{n['eu']} sabe quem abriu a casa de {n['de']}, e cala")
    _nota(E, f"{n['eu']} calou o furto de {n['ladrao']}"); return f"Você disse a {n['de']} que não achou nada. {n['ladrao']} " + (f'lhe deu {v} de prata, e ' if v else '') + 'não esquece.'


def _entrega(E, pid, L):
    n = nomes(E, pid, L); v = min(L['valor'], int(E['gente'][pid]['moedas']))
    if v < L['valor']: sys.exit(f"a dívida era de {L['valor']} de prata, e você tem {v}: junte o resto, ou explique-se. Nada mudou.")
    txt = f"{n['eu']} cobrou {v} de prata que {n['alvo']} devia a {n['de']}"; ef, diz = _fecho(E, pid, L, txt, [['pessoa', pid, 'moedas', 'soma', -v], ['pessoa', L['de'], 'moedas', 'soma', v]], ok=True)
    estado.aplica(E, 'missao', ef, onde=L['onde'], quem=[pid, L['de']], texto=txt); return _sai(E, pid, L, None, txt, diz, '')


def _chegou(E, pid, L):
    n = nomes(E, pid, L); lid = E['gente'][pid]['lugar']
    if E['gente'][L['de']]['lugar'] != L['destino'] or lid != L['destino']: sys.exit(f"{n['de']} ainda não chegou com você a {n['destino']}: {como(E, pid, L)}. Nada mudou.")
    txt = f"{n['eu']} levou {n['de']} até {n['destino']}, sem faltar um pedaço"; ef, diz = _fecho(E, pid, L, txt, ok=True); estado.aplica(E, 'missao', ef, onde=lid, quem=[pid, L['de']], texto=txt); return _sai(E, pid, L, None, txt, diz, f"{n['de']} volta daqui a uns dias, com a carroça da feira." if L.get('volta') else f"{n['de']} fica por lá.")


def _fera(E, pid, L):
    n = nomes(E, pid, L); k = porta.serve(E, pid, 'caça', L['esp'], L['ev0'])
    if k < L['n']: sys.exit(f"ainda não: {k} de {L['n']}. {como(E, pid, L)}. Nada mudou.")
    txt = f"{n['eu']} matou o que rondava a casa de {n['de']}: {n['feras']}"; ef, diz = _fecho(E, pid, L, txt, ok=True); estado.aplica(E, 'missao', ef, onde=L['onde'], quem=[pid, L['de']], texto=txt); return _sai(E, pid, L, None, txt, diz, '')


def _guarda(E, pid, L):
    """a noite de guarda: passa um bloco acordado, e a luta de verdade abre no quintal, com fogo aceso (sem o escuro). Quem vem é o que está contado no mato, ou no bando da estrada"""
    import ato, caca
    n = nomes(E, pid, L); b = E['relogio']['bloco']
    if b not in M.ESCUROS: sys.exit(f"eles vêm de noite: é das 20h às 4h, e agora são {4 * b}h. `ato.py esperar {5 - b}` leva até lá. Nada mudou.")
    ha = caca.bichos_de(E, L['er']).get(L['esp'], 0) if L.get('esp') else int(E['lugares'][L['est']].get('bando') or 0); k = min(L['n'], ha)
    if k < 1: txt = f"{n['eu']} guardou a casa de {n['de']} uma noite inteira, e nada veio"; ef, diz = _fecho(E, pid, L, txt, ok=True); _, pq = ato.passa(E, pid, 2, 'missao', esforco='leve', texto=txt, mais=lambda i: ef if i == 0 else []); return _sai(E, pid, L, None, txt, diz, '', pq)
    _, pq = ato.passa(E, pid, 1, 'missao', esforco='leve', texto=f"{n['eu']} guarda a casa de {n['de']}", mais=lambda i: [_com(E, pid, dict(L, fase='guarda', n=k, ate=max(L['ate'], _dia(E) + 1)))], para=False); L = _L(E, pid)
    if E['gente'][pid]['estado'] != 'vivo' or not L: return pq or 'a noite acabou.'
    junto = L.get('junto') if L.get('junto') and _vivo(E, L['junto']) and _p(E, L['junto']).get('lugar') == L['onde'] else None
    B = _bando(E, L, k) if L.get('esp') else L['gang'][:k]
    pasta = os.path.join(estado.pasta(), 'lutas'); os.makedirs(pasta, exist_ok=True); base = os.path.join(pasta, f"porta_{pid}_d{_dia(E)}b{E['relogio']['bloco']}")
    json.dump(dict(inicio='perto', lugar={}, luz=True, tempo=[], ermo=None, A=[dict(id=pid, controla=True)] + ([dict(id=junto)] if junto else []), B=B), open(base + '_cenario.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    quadro = ato.luta_nova(E, base + '_cenario.json', base + '_luta.json'); arq = estado.arq_guarda(base + '_luta.json')
    estado.aplica(E, 'mestre', [_com(E, pid, dict(L, fase='luta', luta=arq))], onde=L['onde'], quem=[pid], texto=f"{n['eu']} guarda a casa de {n['de']}, e {_feras(L['esp'], k) if L.get('esp') else estado.tantos(k, 'salteador', 'salteadores')} {'entra' if k == 1 else 'entram'} no quintal")
    return f"Passa a noite, e {_feras(L['esp'], k) if L.get('esp') else estado.tantos(k, 'salteador', 'salteadores')} {'entra' if k == 1 else 'entram'} no quintal de {n['de']}. A LUTA ABRE.\n{quadro}\nSiga com `ato.py luta roda {arq} \"{_nm(E, pid)}: {porta.ordem_simples(_p(E, pid))}\"`."


def da_luta(E, S, arq):
    """(ato.luta_fecha) a luta da noite de guarda acabou: as contas do mato (ou do bando), a carcaça, a paga; quem perde o campo deixa a casa sem guarda"""
    pid = porta._eu(E) or (estado.eu(E) if porta.vale(E) else None); L = _L(E, pid) if pid else None
    if not L or L.get('fase') != 'luta' or not arq or estado.arq_guarda(arq) != L.get('luta'): return []
    import bichos
    caiu = not _vivo(E, pid)                                # morreu guardando a casa: as contas do mato fecham do mesmo jeito, e ninguém paga a um morto
    n = nomes(E, pid, L); campo = S['fim'] == 'A'; bs = [f for f in S['L'] if f['lado'] == 'B' and not f.get('fera_veio')]; mortos = sum(f['estado'] == 'morto' or (campo and f['estado'] in ('caido', 'rendido')) for f in bs); ef = []; bens = {}; mais = []      # (variedade) mais
    if L.get('esp'):
        saem = min(mortos, int((E['lugares'][L['er']].get('bichos') or {}).get(L['esp'], 0))); L = dict(L, mortos=saem); ef += [['lugar', L['er'], f"bichos.{L['esp']}", 'soma', -saem]] if saem else []
        for i in range(saem if campo and not caiu else 0):
            for k, q in bichos.despojo(L['esp'], estado.sorte(E, f'porta|despojo|{i}'))[0].items(): bens[k] = bens.get(k, 0) + q
        if campo and not caiu: mais = bichos.despojo_mais(E, [dict(especie=L['esp'], cat=f.get('cat_corpo'), nome=f['nome']) for f in bs if f['estado'] in ('morto', 'caido', 'rendido')][:saem], [pid], L['onde'], 'guarda'); ef += mais      # (variedade)
        ef += [['pessoa', pid, 'carga.' + k, 'soma', q] for k, q in bens.items() if q]
    else: saem = min(mortos, int(E['lugares'][L['est']].get('bando') or 0)); ef += [['lugar', L['est'], 'bando', 'soma', -saem]] if saem else []
    if campo and caiu: txt = f"{n['eu']} morreu guardando a casa de {n['de']}, e o que veio de noite não voltou"; ef, diz = _fecho(E, pid, L, txt, ef, ok=False)
    elif campo: txt = f"{n['eu']} guardou a casa de {n['de']}, e o que veio de noite não voltou"; ef, diz = _fecho(E, pid, L, txt, ef, ok=True)
    else: t2, e2 = _estrago(E, pid, L); txt = f"{n['eu']} {'não segurou a noite' if _vivo(E, pid) else 'morreu de guarda'}: {t2}"; ef, diz = _fecho(E, pid, L, txt, ef + e2, ok=False)
    estado.aplica(E, 'missao', ef, onde=L['onde'], quem=[pid] * _vivo(E, pid) + [L['de']] * _vivo(E, L['de']), texto=txt)
    return [txt[0].upper() + txt[1:] + '.'] + ([f"De {n['de']}: " + ', '.join(diz) + '.'] if diz else []) + (['A carcaça é sua: ' + ', '.join(f'{q} de {estado.nome_bem(k)}' for k, q in bens.items() if q) + '.'] if any(bens.values()) else []) + bichos.despojo_diz(E, mais)      # (variedade)


def _estrago(E, pid, L):
    """o que a noite levou de quem ficou sem guarda: a prata (os salteadores) ou a comida (os bichos). (a frase, os efeitos)"""
    n = nomes(E, pid, L); de = L['de']
    if L.get('gang'):
        v = int(_p(E, de).get('moedas') or 0) // 3; return f"levaram {v} de prata da casa de {n['de']}", ([['pessoa', de, 'moedas', 'soma', -v], ['estoque', L['est'], 'prata', 'soma', v]] if v else [])
    v = min(estado.sorte_fixa(E, f"porta|estrago|{L['id']}").randint(*P.COMIDA_FERA), int(E['lugares'][L['onde']]['estoque'].get('comida', 0))); return f"a criação de {n['de']} amanheceu morta no quintal", ([['estoque', L['onde'], 'comida', 'soma', -v]] if v else [])


def larga(E, pid):
    """`porta.py larga`: larga o pedido que aceitou: quem pediu lembra, e a coisa se resolve sem ele"""
    L = _aberto_ou_sai(E, pid); estado.sem_luta(E); n = _nm(E, L['de'])
    if L['mod'] == 'acompanha' and estado.viajante(E, L['de']) == pid: sys.exit(f"{n} está na estrada com você: não se larga ninguém no meio do caminho. `viagem.py segue` chega, `viagem.py volta` volta. Nada mudou.")
    if L['mod'] == 'acompanha' and _p(E, L['de']).get('lugar') == L['destino']: sys.exit(f"{n} já está {estado.em(E, L['destino'])}: `porta.py faz`, lá, fecha o que você prometeu. Nada mudou.")
    txt = _sem(E, pid, L, veio=False); return f"Você largou o pedido de {n}, e {n} vai lembrar. {txt[0].upper() + txt[1:]}."


# ---------- sem ele ----------
def _acabou(E, L): return not _vivo(E, L['de']) or (bool(L.get('alvo')) and not _vivo(E, L['alvo']))      # quem pediu, ou quem precisava, já morreu


def _mudou(E, L):
    """quem pediu já não mora ali (não há a quem fazer), ou quem devia, quem ficou com a coisa ou quem tem febre se mudou de vila (não há com quem): o id de quem foi embora, ou None"""
    if L['mod'] == 'acompanha' or L['fase'] not in ('pedida', 'aberta', 'achou'): return None
    return next((k for k in [L['de']] + [L.get('alvo')] * (L['mod'] in ('doente', 'volta', 'divida')) if _p(E, k).get('lugar') != L['onde'] and not estado.fora(E, k)), None)


def _foi(E, pid, L): return _perdeu(E, pid, L, f"{_nm(E, _mudou(E, L))} foi embora {estado.de(E, L['onde'])} antes de a história acabar")


def _perdeu(E, pid, L, txt=None):
    """a razão do pedido acabou (quem pediu, ou quem precisava, morreu): fecha sem culpa"""
    n = nomes(E, pid, L); txt = txt or (f"{n['de']} morreu antes de a história acabar" if not _vivo(E, L['de']) else f"{n['alvo']} morreu antes de alguém chegar")
    volta = [['pessoa', L['alvo'], 'lugar', 'poe', L['onde']]] if L['mod'] == 'perdido' and _vivo(E, L['alvo']) and _p(E, L['alvo']).get('lugar') == L['er'] else []
    if L['mod'] == 'doente' and _vivo(E, L['alvo']) and (_p(E, L['alvo']).get('marca') or {}).get('u_doente'): volta.append(['pessoa', L['alvo'], 'marca.u_doente', 'poe', None])      # (a febre não fica para sempre em quem ninguém mais vigia)
    if porta._aberto(E, L['xid']): volta.append(porta._fecha_ef(L['xid'], 'c'))
    estado.aplica(E, 'noticia', _fecho(E, pid, L, txt, volta, ok=False)[0], onde=L['onde'], quem=[pid], texto=txt); return txt


def _sem(E, pid, L, veio=None):
    """o prazo passou, ele largou, ou disse não: a coisa acaba do jeito que o dado do mundo quiser. veio=False: tinha prometido (pesa mais na memória). A frase"""
    import frentes, regiao
    n = nomes(E, pid, L); mod = L['mod']; de = L['de']; al = L.get('alvo'); rs = estado.sorte_fixa(E, f"porta|desfecho|{L['id']}|{n['de']}"); x = rs.random(); ef = []; peso = 1; depois = None; quem = [de]
    if mod == 'vigia': txt, ef = _estrago(E, pid, L)
    elif mod == 'acompanha':
        ef = [['pessoa', de, 'lugar', 'poe', L['destino']]]; v = int(E['gente'][de]['moedas']) // 2; txt = f"{n['de']} foi a {n['destino']} sem companhia, e chegou"
        if x < P.SEM['estrada_mata']: ef = [['pessoa', de, 'estado', 'poe', 'morto']]; txt = f"{n['de']} foi a {n['destino']} sem companhia, e não chegou"; peso = 2
        elif x < P.SEM['estrada_mata'] + P.SEM['estrada_rouba'] and v: ef += [['pessoa', de, 'moedas', 'soma', -v], ['estoque', L['est'], 'prata', 'soma', v]]; txt = f"{n['de']} chegou a {n['destino']} sem metade do que levava: não tinha companhia"
    elif mod == 'fera':
        v = min(rs.randint(*P.COMIDA_FERA), int(E['lugares'][L['onde']]['estoque'].get('comida', 0))); ef = [['estoque', L['onde'], 'comida', 'soma', -v]] if v else []; txt = f"{n['feras']} {'voltou' if L['n'] == 1 else 'voltaram'} à casa de {n['de']}"
        if x < P.SEM['fera']: ef += _pv(E, de, -0.35 * estado.pv_max(E['gente'][de])); txt += f", e {n['de']} saiu com marca de dente"
    elif mod == 'mau_olhado': ef = _pv(E, al, -0.15 * estado.pv_max(E['gente'][al])) + _lembra(E, al, L['quem'], 'pôs o olho em mim', -2); txt = f"{n['alvo']} levou dias a levantar da cama, e agora diz que foi {n['quem']}"; quem = [al, L['quem']] if _vivo(E, L['quem']) else [al]
    elif mod == 'casa':
        viz = sorted(o for e, o in regiao.estradas(E, L['onde']) if not E['lugares'][e].get('fechada') and regiao.povoado(E, o)); txt = f"na casa de {n['morto']} ainda se acende luz sem ninguém dentro"
        if viz and x < P.SEM['casa'] and E['gente'][de].get('papel') in P.MUDA_PAPEIS: o = rs.choice(viz); ef = [['pessoa', de, 'lugar', 'poe', o]]; txt = f"{n['de']} não aguentou a casa de {n['morto']}, e mudou-se para {_nm(E, o)}"
    elif mod == 'perdido':
        if x < P.SEM['perdido']: ef = [['pessoa', al, 'estado', 'poe', 'morto']]; txt = f"acharam {n['alvo']} {n['onde_mato']}, tarde demais"; peso = 2
        else: ef = [['pessoa', al, 'lugar', 'poe', L['onde']]] + _pv(E, al, 0.35 * estado.pv_max(E['gente'][al]) - E['gente'][al]['pv']); txt = f"{n['alvo']} voltou {n['de_onde']} por conta própria, sem forças para contar"
        quem = [de] + [al] * (x >= P.SEM['perdido'])
    elif mod == 'marca':
        txt = f"a marca da porta de {n['de']} apareceu noutras duas portas" if x < P.SEM['marca'] else f"a chuva levou a marca da porta de {n['de']}"; f = frentes.todas(E).get(L['frente']) or {}
        if x < P.SEM['marca'] and not f.get('fim') and f.get('passo', 0) < M.FRENTE_PASSOS - 1: depois = lambda: frentes.passo(E, L['frente'], 'a marca que ninguém leu')
    elif mod == 'doente':
        tem = (E['gente'][al].get('marca') or {}).get('u_doente')
        if tem and x < P.SEM['doente']: ef = [['pessoa', al, 'estado', 'poe', 'morto']]; txt = f"a febre levou {n['alvo']}"; peso = 2
        else: ef = [['pessoa', al, 'marca.u_doente', 'poe', None]] if tem else []; txt = f"a febre largou {n['alvo']}, sem ninguém saber como"
    elif mod == 'volta': ef = _lembra(E, de, al, f"ficou com {L['objeto']}", -2); txt = f"{n['de']} e {n['alvo']} já não se falam: {n['objeto']} ficou onde estava"
    elif mod == 'quem_foi': txt = f"ninguém soube quem abriu a casa de {n['de']}"
    elif mod == 'divida' and L['fase'] == 'cobrou' and veio == 'morto': txt = f"{n['eu']} cobrou a dívida de {n['alvo']}, e morreu antes de a entregar a {n['de']}"
    elif mod == 'divida' and L['fase'] == 'cobrou':
        cap = _capitao(E, L['onde']); ef = _lembra(E, de, pid, 'ficou com a prata que era minha', -4) + (_lembra(E, cap, pid, 'ficou com prata que não era dele', -2) if cap and cap != de else []) + ([['pessoa', pid, 'fama', 'soma', -min(2, _p(E, pid).get('fama') or 0)]] if _p(E, pid).get('fama') else [])
        txt = f"{n['eu']} cobrou a dívida de {n['alvo']}, e {n['de']} nunca viu a prata"; veio = None
    elif mod == 'divida': ef = _lembra(E, de, al, 'me deve, e não paga', -2); txt = f"{n['alvo']} não pagou, e {n['de']} já não vende fiado a ninguém"
    else: txt = f"a cova de {n['morto']} ficou sem uma palavra"
    pior = [y for y in ef if y[:1] == ['pessoa'] and y[2:] == ['estado', 'poe', 'morto'] and y[1] != de]
    if pior and not veio: ef += _lembra(E, de, pid, f"pedi por {n['alvo']}, e não tive quem viesse", -2 if veio is False else -1)
    estado.aplica(E, 'noticia', _fecho(E, pid, L, txt, ef, ok=None, veio=veio, peso=peso)[0], onde=L['onde'], quem=[pid] + [k for k in quem if _vivo(E, k)], texto=txt)
    if depois: depois()
    return txt


def do_morto(E, pid):
    """(porta.dos_mortos) o personagem morreu com a história aberta: ela acaba como se ele não estivesse, e ninguém o culpa; quem foi à feira volta quando é o dia"""
    L = _L(E, pid)
    if L:
        if porta._aberto(E, L['xid']): estado.aplica(E, 'caixa', [porta._fecha_ef(L['xid'], 'c')], onde=L['onde'], texto=f"o pedido {L['xid']}: {_nm(E, pid)} morreu")
        if _acabou(E, L): _perdeu(E, pid, L)
        else: _sem(E, pid, L, veio='morto')
    _voltas(E, pid)


def _voltas(E, pid):
    """quem foi à feira da vila vizinha volta para casa no dia dito (se ainda está lá, e em casa: quem já tomou outro rumo segue o rumo dele)"""
    m = porta._m(E, pid); v = m.get('voltas') or []; hoje = _dia(E); vem = [x for x in v if hoje >= x[3] and not (_vivo(E, x[0]) and estado.fora(E, x[0]))]
    if not vem: return
    ef = [['pessoa', k, 'lugar', 'poe', casa] for k, casa, la, _ in vem if _vivo(E, k) and _p(E, k).get('lugar') == la and casa in E['lugares']]
    estado.aplica(E, 'mestre', ef + [porta._poe(pid, dict(m, voltas=[x for x in v if x not in vem]))], quem=[x[1] for x in ef], texto=('a carroça da feira traz de volta ' + ', '.join(_nm(E, x[1]) for x in ef)) if ef else 'a carroça da feira voltou sem ninguém')


def virada(E, pid):
    """o dia virou: o prazo que passou, o que se resolve sem ele, e a batida nova (se ninguém mais espera nada dele: nem aqui, nem na bancada)"""
    import encomendas
    _voltas(E, pid)
    m = porta._m(E, pid); hoje = _dia(E); L = _L(E, pid)
    if not m.get('prox'): estado.aplica(E, 'mestre', [porta._poe(pid, dict(m, prox=hoje + estado.sorte(E, 'porta|primeira').randint(*P.PRIMEIRA)))], texto='a conta da porta (segredo do Mestre)'); return
    if L:
        fase = L['fase']
        if _acabou(E, L): _perdeu(E, pid, L)
        elif _mudou(E, L): _foi(E, pid, L)
        elif fase == 'sem' and hoje >= L['depois']: _sem(E, pid, L)
        elif fase in ('aberta', 'achou', 'cobrou', 'guarda') and hoje > L['ate'] and not (L['mod'] == 'acompanha' and estado.viajante(E, L['de'])): _passou(E, pid, L)      # (quem já está na estrada com ele chega)
        elif fase == 'luta' and not estado.luta_aberta(E): estado.aplica(E, 'mestre', [_com(E, pid, dict(L, fase='aberta'))], texto='a noite de guarda ficou por fechar (segredo do Mestre)')
        elif fase == 'pedida' and not porta._aberto(E, L['xid']): estado.aplica(E, 'mestre', [_com(E, pid, None)], texto='o pedido da porta se perdeu (segredo do Mestre)')
        return
    e = next((x for x in (E['gente'][pid].get('marca', {}).get('encomendas') or {}).get('L') or [] if x.get('fase') in ('pedida', 'aberta')), None)
    if hoje >= m['prox']:
        if e: passa_a_vez(E, pid)
        else: bate(E, pid)


def _passou(E, pid, L):
    """o prazo passou com o pedido aberto: se a coisa está feita e só faltava dizer, vale (a fera morta, a pessoa que chegou); senão, prometeu e não veio"""
    if L['mod'] == 'acompanha' and _p(E, L['de']).get('lugar') == L['destino']: txt = f"{_nm(E, pid)} levou {_nm(E, L['de'])} até {_nm(E, L['destino'])}"
    elif L['mod'] == 'fera' and porta.serve(E, pid, 'caça', L['esp'], L['ev0']) >= L['n']: txt = f"{_nm(E, pid)} matou o que rondava a casa de {_nm(E, L['de'])}"
    elif L['mod'] == 'doente' and _curou(E, pid, L): txt = f"a febre largou {_nm(E, L['alvo'])}: {_nm(E, pid)} não saiu do pé da cama"
    else: return _sem(E, pid, L, veio=bool(L.get('buscas') or L.get('tentou')))      # quem tentou até o fim não é quem faltou
    estado.aplica(E, 'missao', _fecho(E, pid, L, txt, ok=True)[0], onde=L['onde'], quem=[pid, L['de']], texto=txt); return txt


# ---------- a mesa ----------
def _falta(E, L): n = L['ate'] - _dia(E); return 'HOJE' if n <= 0 else 'falta 1 dia' if n == 1 else f'faltam {n} dias'


def mesa(E, pid):
    L = _L(E, pid)
    if not L or L['fase'] in ('pedida', 'sem'): return []
    return [f"**{_nm(E, L['de'])} espera você** ({P.BATE[L['mod']]['titulo']}): {como(E, pid, L, True)} · até o Dia {L['ate']} ({_falta(E, L)}) · {paga_diz(E, L)}"]


def ver(E, pid):
    """(porta.py ver) o pedido aberto com a conta inteira, e o que as portas de antes deixaram"""
    L = _L(E, pid); m = porta._m(E, pid); out = []
    if not L or L['fase'] == 'sem': out.append('Ninguém bateu à sua porta por agora.')
    elif L['fase'] == 'pedida': out.append(f"{_nm(E, L['de'])} pede {pede_diz(E, pid, L)}: responda com `caixa.py responde {L['xid']} LETRA`. {chance_diz(E, pid, L)}".strip())
    else: out += [f"{_nm(E, L['de'])} espera você ({P.BATE[L['mod']]['titulo']}), até o Dia {L['ate']}, por {paga_diz(E, L)}: {como(E, pid, L)}."] + [x for x in [noite_hoje(E, pid, L)] if x]
    return out + (['O que ficou das outras: ' + ' · '.join(m['fim'][-3:])] if m.get('fim') else [])


def so_mestre(E, pid):
    L = _L(E, pid); m = porta._m(E, pid); out = []
    if L: out.append(f"a porta: {P.BATE[L['mod']]['titulo']}, de {_nm(E, L['de'])}, fase {L['fase']}" + (f", acaba sem ele no Dia {L['depois']}" if L['fase'] == 'sem' else '') + (f"; quem abriu a casa foi {_nm(E, L['ladrao'])}" if L.get('ladrao') else '') + (f"; o mau-olhado é de {_nm(E, L['quem'])}" if L.get('quem') else ''))
    elif m.get('prox'): out.append(f"a porta: a próxima batida no Dia {m['prox']}, ou no primeiro dia com motivo")
    return out
