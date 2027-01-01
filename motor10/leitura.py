"""leitura.py — MOTOR 10, A EQUIPE: A LEITURA DA LUTA. O jogador: "só há o ataque básico". A medida: em 56% das paradas uma ordem só pesava diferente das outras, e só 9% tinham três. Isto é a parada
que se lê: o que o outro lado vai fazer, o que você pode mandar, e quanto cada ordem tira e leva.

  linhas(S, ja)        o que o quadro ganha embaixo do PAROU PORQUE (o luta.situacao chama; `ja`: o que ele já escreveu, para a tela inteira caber no celular)
  le(S)                O QUE ELES VÃO FAZER no próximo turno, se nada mudar
  sempre(S, f)         SEMPRE PODE: atacar, com tudo, esperar, recuar, fugir, tomar fôlego, cobrir, render-se
  conta(S, f, ops)     A CONTA NA ORDEM: "tira uns 30, leva uns 20"
  abriu(S)             A ABERTA: a luta para também na hora boa (o luta.passo chama)
  ordem_fugir, foge    FUGIR DE VERDADE (o luta.ordem guarda a ordem; o luta.passo a resolve); do_mundo e volta: o que ela lê do estado e o que devolve a ele
  porta(f, nx)         o morto que guarda uma sala não larga a porta (o luta._livre chama)
  python3 leitura.py LUTA.json [Nome]      a tabela inteira, com a conta de todas as ordens (não muda nada)

A REGRA DE OURO: ler não muda luta nenhuma. Tudo aqui acontece numa CÓPIA, com OUTRO dado (o `guardado` põe de volta o da luta, mesmo se der erro): a mesma semente dá a mesma luta, com e sem a
leitura. E a cópia ESQUECE o que o jogador ainda não viu (o `esquece`): a técnica que o outro ainda não usou, o feitiço que nunca lançou, a poção na bolsa, a mudança do chefe, o dom que nem o dono
sabe que tem. O corpo, a arma e a armadura estão à vista. Assim a tela é a MESMA quer ele esconda alguma coisa, quer não: quem lê a conta não descobre nada por ela, e às vezes ela erra por isso.
A CONTA é a do próprio motor: cada ordem é tocada muitas vezes na cópia, com os mesmos dados para todas, até ser de novo a vez dele; não há fórmula à parte que envelheça quando uma regra mudar. E
nada aqui conhece ordem pelo nome: o que estiver no agora.opcoes (a técnica nova, o gesto, o feitiço cheio) entra na conta e na tela sozinho."""
import collections, contextlib, json, os, pickle, random, re, sys
import ganchos as G      # (variedade)
import tabelas as T, tabelas_leitura as TL

LIGADA = not os.environ.get('MOTOR10_SEM_LEITURA')      # o banco desliga, para provar que a luta é a mesma com e sem ela; e a bateria inteira anda depressa com MOTOR10_SEM_LEITURA=1 (cada tela custa meio segundo de ensaio)


def _lt(): import luta; return luta
def _hb(): import habilidade; return habilidade
def _mg(): import magia; return magia
def _ag(): import agora; return agora
def _copia(S): return pickle.loads(pickle.dumps(S, -1))


@contextlib.contextmanager
def guardado():
    """o dado da luta de verdade fica guardado enquanto se ensaia, e volta como estava, mesmo se o ensaio der erro"""
    L = _lt(); D0, dec, st = L.D, L._decide, random.getstate()
    try: yield L
    finally: L.D = D0; L._decide = dec; random.setstate(st)


# ---------- a cópia que esquece ----------
def esquece(S):
    """uma cópia da luta sem o que o jogador ainda não viu. É nela, e só nela, que se ensaia"""
    X = _copia(S); X.update(quieto=True, log=[], paradas=[], ensaio=True); L = _lt(); falta = False
    for f in X['L']:
        d = f.get('dons') or {}
        if d.get('raro') and not (d.get('visto') or f.get('raro_fez')): f['fol'], f['folmax'] = L._fol_visto(f); f['dons'] = dict(d, raro=None, raro_n=0); f['partes'] = {k: v for k, v in f['partes'].items() if not str(v.get('nome')).startswith('a pele (')}      # o dom que nem o dono viu (dos dois lados)
        if f['lado'] == 'B': falta = _esquece_dele(X, f) or falta
    if falta: _bandeiras(X)
    return X


def _esquece_dele(X, f):
    """tira deste inimigo o que ele ainda não mostrou (o que está escrito no quadro, ele mostrou). Devolve se tirou alguma coisa"""
    ver = lambda: json.dumps([f.get(k) for k in ('hab', 'unicas', 'feiticos', 'fases', 'sopro', 'carga', 'elixires', 'encantos', 'classe', 'lenda', 'dons')], default=str, sort_keys=True); era = ver(); d = f.get('dons') or {}
    if f.get('hab'):
        viu = set(f.get('hab_usos') or ()) | set(f.get('hab_feitas') or ()) | {f.get('acesa'), (f.get('decl') or {}).get('k'), (f.get('ponta') or {}).get('k'), f.get('postura')} | {k for k, tem in (('sanha', f.get('sanha_arma')), ('corrente', f.get('corrente')), ('trunfos', f.get('trunfos'))) if tem}
        f['hab'] = {k: g for k, g in f['hab'].items() if k in viu}
    if f.get('unicas'): f['unicas'] = {k: u for k, u in f['unicas'].items() if any((f.get('unica_usos') or {}).get(k) or ()) or k in (f.get('uni_pegou') or ())}
    if f.get('feiticos'): sabe = set((X.get('mostrou') or {}).get(f['nome']) or ()) | {(f.get('canaliza') or {}).get('nome')}; f['feiticos'] = [k for k in f['feiticos'] if k in sabe]
    if f.get('fases'): f['fases'] = f['fases'][:f.get('fase', 0)]
    if f.get('sopro') and not f.get('soprou'): f['sopro'] = None
    for k, v in (('carga', {}), ('elixires', []), ('encantos', [])):
        if f.get(k): f[k] = v
    if d: f['dons'] = {k: v for k, v in d.items() if k in ('raro', 'raro_n', 'visto', 'sinal')} if d.get('visto') or f.get('raro_fez') else {}
    for k in ('classe', 'lenda'):
        if f.get(k): f[k] = None
    if f.get('sede_arma') and not f.get('sede_acesa'): f['sede_arma'] = None
    if X.get('var'): G.avisa('luta.esconde', X, f)      # (variedade)
    return ver() != era


def _bandeiras(X):
    """as bandeiras da luta (há técnica? há única? há magia?) como o luta.nova as poria se o que se esqueceu nunca tivesse existido"""
    HB, MG = _hb(), _mg(); L_ = X['L']
    if X.get('hab') and not HB.tem_hab(X): X.pop('hab'); X.pop('artes', None)
    if X.get('artes') and not any(k in HB.H.ARTES for f in L_ for k in f.get('hab') or ()): X.pop('artes')
    if X.get('unicas') and not any(f.get('unicas') or f.get('uni') for f in L_): X.pop('unicas')
    if X.get('lenda') and not any(f.get('lenda') or f.get('sede_arma') for f in L_): X.pop('lenda')
    if X.get('magia') and not X.get('campo') and not any(MG.tem_magia(f) or f.get('est') for f in L_): X.pop('magia')
    _lt()._marca_1b(X)


def _junta(xs):
    """"esqueleto 1, 2 e 3", "Rui e o arqueiro": os nomes numa lista só, sem repetir a palavra que é a mesma"""
    out = []; tronco = None
    for x in xs:
        t, _, n = x.rpartition(' '); out.append(n if n.isdigit() and t == tronco else x); tronco = t if n.isdigit() else None
    return out[0] if len(out) == 1 else ', '.join(out[:-1]) + ' e ' + out[-1]


def avisos(S):
    """os avisos da abertura, com os do mesmo lado e a mesma falta numa frase só: contra um bando, "está sem proteção em: cabeça" saía uma vez por cabeça"""
    m = {}; lado = {f['nome']: f['lado'] for f in S['L']}
    for x in S['avisos']: q, s, o = x.partition(' está sem proteção em: '); m.setdefault((lado.get(q), o) if s else x, []).append(q)
    return [k if isinstance(k, str) else f"{_junta(v)} {'está' if len(v) == 1 else 'estão'} sem proteção em: {k[1]}" for k, v in m.items()]


def _meus(S): return [f for f in S['L'] if f['lado'] == 'A' and f.get('controla') and f['estado'] == 'pe']


# ---------- 1. o que eles vão fazer ----------
def _nao_le(S, meus, e):
    """'' se algum dos comandados lê este inimigo daqui; senão por quê: 'longe', 'escuro' ou 'neblina'"""
    L = _lt(); tp = S['tempo'] or []; por = 'escuro'; nevoa = 'neblina' in tp; rala = nevoa and S.get('ceu') and __import__('ceu').casas(S)      # a do céu é mais rala que a do feitiço: nela se lê até as casas de sempre, só o bom olho não vai além
    for f in meus:
        d = L.dist(f, e); ve = L.tem(f, 'vê no escuro') or L._raro(f) == 'olho_gato' and L._dons(f).get('visto') or L._luz(S, f, L.arma_de(S, f)) or L._fdom(f, 'voltou_fundo') and S.get('masmorra') or S.get('coruja') and f.get('coruja_bebeu')
        cego = 'escuro' in tp and not ve; breu = cego or nevoa and not rala
        if d <= (TL.LE_ESCURO if breu else TL.LE_CASAS) or not breu and not nevoa and (f.get('atributos') or {}).get('Percepção', 50) >= TL.LE_PERCEPCAO: return ''
        if not cego: por = 'neblina' if nevoa else 'longe'
    return por


def _preve(X, nomes):
    """o próximo turno de cada um destes inimigos, votado: a luta anda na cópia, com as ordens que estão de pé, até todos terem agido uma vez; repete-se com outros dados, e conta-se o que cada um fez. (Rodar só o
    turno dele, como se ninguém mais se mexesse, errava uma vez em cinco: o seu também anda.) Devolve {nome: Counter de (que, em quem, o quê)}"""
    L = _lt(); b = pickle.dumps(X, -1); votos = {nm: collections.Counter() for nm in nomes}; era = L._decide
    for i in range(max(TL.LE_ENSAIOS_PISO, min(TL.LE_ENSAIOS, TL.LE_TURNOS // max(1, len(L.de_pe(X)))))):
        Y = pickle.loads(b); L.semente(TL.SEMENTE + 5000 + i); faltam = {e['nome']: e for e in Y['L'] if e['nome'] in votos}; acs = []
        def olha(S, g, pagou): ac = era(S, g, pagou); acs.append((g, ('espera',) if S.get('var') and G.primeiro('luta.recusa', S, g, ac) else ac)); return ac      # (variedade)
        L._decide = olha
        try:
            for _ in range(3 * len(Y['L'])):
                if Y['fim'] or not faltam: break
                antes = {nm: (e['turnos_n'], e.get('canaliza')) for nm, e in faltam.items()}; acs.clear(); L.passo(Y)
                for nm in [nm for nm, e in faltam.items() if e['turnos_n'] > antes[nm][0]]: e = faltam.pop(nm); votos[nm][_pesa_mais(Y, e, [a for g, a in acs if g is e], antes[nm][1], X)] += 1      # (variedade)
        finally: L._decide = era
    return votos


def _mais_votado(v):
    """o que se diz deste inimigo: o ato mais votado e, se quase sempre é na mesma pessoa, em quem ("em um de vocês", se varia). Quem ora chega e bate, ora só chega ("vem, e bate se alcançar") não é dito como certo"""
    if not v: return None
    n = sum(v.values()); atos = collections.Counter()
    for (que, q, oq), k in v.items(): atos[que, oq] += k
    vem, bate = atos['vem', None], atos['vem_bate', None]
    if vem + bate > n / 2 and min(vem, bate) >= n / 4: return ('vem_se', None, None)
    (que, oq), k = atos.most_common(1)[0]; em = collections.Counter()
    for (x, q, y), c in v.items():
        if q: em[q] += c
    if not any(q for (x, q, y) in v if (x, y) == (que, oq)): return (que, None, oq)
    # (a conferência da leitura) em quem, contado em TODAS as vezes em que ele pega alguém, e não só nas deste ato: quem ora vem até você e ora bate no aliado que veio até ele saía "vem e bate em você", e em mais da metade batia no outro
    q, c = em.most_common(1)[0]; return (que, q if c >= TL.LE_CERTO * sum(em.values()) else 'um de vocês', oq)


def _em_quem(Y, f, ac):
    """o nome de quem este ato pega, se pega alguém"""
    nomes = {x['nome'] for x in Y['L']}
    for x in ac[1:]:
        if isinstance(x, dict) and x.get('nome') in nomes and x is not f: return x['nome']
        if isinstance(x, str) and x in nomes and x != f['nome']: return x
        if isinstance(x, (list, tuple)): q = _em_quem(Y, f, (None, *x))
        else: q = None
        if q: return q
    return None


def _o_que(k, X=None, f=None):      # (variedade)
    """o nome do que ele faz: a técnica, a Arte, a única ou o feitiço"""
    if X and X.get('var') and k in T.FEITICOS: return _mg().dito(X, f, k)      # (variedade) a palavra que ninguém deste lado conhece não tem nome aqui
    import tabelas_unicas as U
    H = _hb().H; return H.HABILIDADES[k]['nome'] if k in H.HABILIDADES else T.nome_feitico(k) if k in T.FEITICOS else (U.hab(k) or {}).get('nome') or str(k)


def _pesa_mais(Y, f, acs, puxa, X=None):      # (variedade) X: a luta de antes do ensaio (no ensaio a palavra já saiu, e com ela o nome)
    """o ato que pesa no turno ensaiado: (que, em quem, o quê)"""
    L = _lt(); t = {}
    if puxa and not f.get('canaliza'): q = puxa.get('alvo'); return ('solta' if q else 'solta_so', q, _o_que(puxa['nome'], X, f))      # (variedade)
    if not acs: return ('perde', None, None)
    if Y.get('var'):                                         # (variedade) a frase que um módulo dá à ação dele: (singular, plural); com {a} nela, diz-se em quem
        for a in acs:      # (variedade)
            q = G.primeiro('luta.ato', Y, f, a)      # (variedade)
            if q: return ('var', _em_quem(Y, f, a) if '{a}' in q[0] else None, tuple(q))      # (variedade)
    for i, a in enumerate(acs): t.setdefault('recua' if a[0] == 'anda' and a[2] else a[0], (i, a))
    chega = lambda k: 'anda' in t and t['anda'][0] < t[k][0]
    if 'lanca' in t: a = t['lanca'][1]; q = _em_quem(Y, f, a[1:]); return ('comeca', None, _o_que(a[1], X, f)) if f.get('canaliza') else ('lanca' if q else 'lanca_so', q, _o_que(a[1], X, f))      # (variedade)
    for k in ('unica', 'hab'):
        if k in t: a = t[k][1]; q = _em_quem(Y, f, a[1:]); return ('faz' if q else 'faz_so', q, _o_que(a[1]))
    if 'sopro' in t: return ('sopro', None, None)
    if 'golpe' in t:
        q = t['golpe'][1][1]['nome']; tiro = L.arma_de(Y, f)['distancia']
        return (('recua_atira' if 'recua' in t else 'vem_atira' if chega('golpe') else 'atira') if tiro else 'vem_bate' if chega('golpe') else 'levanta_bate' if 'levanta' in t else 'bate', q, None)
    for k, que in (('atira', 'faz_so'), ('bebe', 'bebe'), ('anda', 'vem'), ('recua', 'recua'), ('levanta', 'levanta'), ('pega', 'pega'), ('recarrega', 'recarrega'), ('atar', 'cuida'), ('animar', 'anima'), ('folego', 'folego')):
        if k in t: return (que, None, 'o frasco que tem na mão' if k == 'atira' else None)
    return ('espera', None, None)


def _antes_deles(S, X, meus):
    """(a conferência da leitura) em nenhum ensaio um deles chegou a agir, e a linha sumia: é o sangue, o veneno ou o fogo que acaba com alguém antes. É o que há de mais urgente a dizer"""
    L = _lt(); tira = lambda f: L._filetes_rodada(f) + (f['veneno'][0] if f.get('veneno') else 0); q = [m for m in meus if tira(m) >= max(1, m['pv'])]
    if q: return f"O QUE ELES VÃO FAZER: nada antes de {_junta([m['nome'] for m in q])} cair: {'as feridas tiram' if len(q) > 1 else f'o sangue e o veneno tiram {tira(q[0])}' if q[0].get('veneno') and L._filetes_rodada(q[0]) else f'o veneno tira {tira(q[0])}' if q[0].get('veneno') else f'o sangue tira {tira(q[0])}'} de PV no fim desta rodada"
    return 'O QUE ELES VÃO FAZER (se nada mudar): nenhum deles chega a agir'


def le(S, X=None):
    """O QUE ELES VÃO FAZER, numa linha: o próximo turno de cada inimigo de pé, SE NADA MUDAR (se cada um seguir com a ordem que tem). '' se não há o que ler. Quem faz a mesma coisa na mesma pessoa vem junto"""
    L = _lt(); meus = _meus(S); eles = [e for e in L.de_pe(S, 'B') if not e.get('uni_some')]
    if not meus or not eles or S.get('fim'): return ''
    X = X or esquece(S); grupos = {}; ditos = {}; viu = lambda e: (S.get('mostrou') or {}).get(e['nome']) or []
    for e in eles:
        por = _nao_le(S, meus, e)
        if S['r'] == 0 and S['surpresa'] == 'B': ditos[e['nome']] = ('surpreso', None, None)
        elif por: ditos[e['nome']] = (por, None, None)
        elif e.get('feiticos') and e.get('mana_max') and not viu(e) and not e.get('canaliza'): ditos[e['nome']] = ('guarda', None, None)      # a Mana dele está escrita no quadro: que há feitiço, vê-se; qual, não
    faltam = [e['nome'] for e in eles if e['nome'] not in ditos]
    if faltam:
        with guardado(): votos = _preve(X, faltam)
        ditos.update({nm: _mais_votado(v) for nm, v in votos.items()})
        for e in eles:                                      # quem luta de longe (o foco na mão) e só mostrou o que não fere: o ensaio, sem o resto, o punha a bater de cajado
            if (ditos.get(e['nome']) or ('',))[0] in TL.DE_CAJADO and (e.get('mana') or 0) > 0 and _mg().de_longe(S, dict(e, feiticos=['seta'])) and not any(_mg().TM.FEITICOS[k]['tipo'] == 'dano' for k in viu(e)): ditos[e['nome']] = ('guarda', None, None)
    for e in eles:                                          # o que não se ensaia não se diz
        if ditos.get(e['nome']): grupos.setdefault(ditos[e['nome']], []).append(e['nome'])
    if faltam and all(nm not in ditos or not ditos[nm] for nm in faltam) and not grupos: return _antes_deles(S, X, meus)
    if not grupos: return ''
    gs = sorted(grupos.items(), key=lambda x: x[0][0] in ('longe', 'escuro', 'neblina')); diz = [f"{_junta(ns)} {(q[2] if q[0] == 'var' else TL.ATOS[q[0]])[len(ns) > 1].format(a=q[1], q=q[2])}" for q, ns in gs[:TL.LE_LINHAS]]      # (variedade)
    if gs[TL.LE_LINHAS:]: diz.append(f'e mais {sum(len(ns) for _, ns in gs[TL.LE_LINHAS:])}')
    return 'O QUE ELES VÃO FAZER (se nada mudar): ' + ' · '.join(diz)


# ---------- 2. a conta na ordem ----------
def _ate_ele(Y, g, voltas=1):
    """toca a cópia até ele ter agido (`voltas` vezes) e ser de novo a vez dele: a conta é de uma volta inteira, o que ele faz e o que os outros fazem antes de ele poder mandar outra coisa. O feitiço longo sai
    no começo dessa vez, e é desta ordem: entra. Devolve dict(abre: quantos inimigos se abriram no turno dele; outros, foram: o PV que os aliados dele tiraram e quantos inimigos acabaram, que não são da
    ordem dele; cura, cura_seus: o PV que a ordem devolveu a ele e aos seus; longo: se ela só sai na vez que vem)"""
    L = _lt(); t = g['turnos_n']; fim = t + voltas; abertos = tirou = acabou = 0; eles = [e for e in Y['L'] if e['lado'] != g['lado'] and e['estado'] == 'pe']; fechado = [e for e in eles if not _como_abriu(Y, e)]
    errou = lambda e: e.get('abriu', -1) >= Y['r']; inteiro = [e for e in eles if not errou(e)]      # (com as NOVAS juntas) quem erra na Guarda Fechada fica aberto até a vez dele voltar
    seus = {o['nome'] for o in Y['L'] if o['lado'] == g['lado'] and o is not g}
    refez = lambda: (g.get('curado', 0), sum(o.get('curado', 0) for o in Y['L'] if o['nome'] in seus)); cura = cura_seus = 0
    for _ in range(400):
        if Y['fim'] or g['estado'] != 'pe': break
        if not Y['fila']:
            L._abre_rodada(Y)
            if Y['fim'] or not Y['fila']: break
        quem = Y['fila'][0]
        if g['turnos_n'] >= fim and quem == g['nome']: break
        era = g['turnos_n']; antes = [(e, max(0, e['pv']), e['estado'] == 'pe') for e in eles] if seus else (); tinha = refez() if quem == g['nome'] and era == t else None; L.passo(Y)
        for e, p, inteiro_ in antes:                        # com aliado: o que cada inimigo perde é de quem o feriu por último, na vez de quem for (a riposta, o corte que sangra no fim da rodada); na vez dele, é dele o que nenhum dos seus feriu
            a = e.get('agressor')
            if a in seus or a != g['nome'] and quem != g['nome']: tirou += p - max(0, e['pv']); acabou += inteiro_ and e['estado'] != 'pe'
        if tinha: tem = refez(); cura, cura_seus = tem[0] - tinha[0], tem[1] - tinha[1]
        if era == t and g['turnos_n'] > t: abertos = sum(1 for e in fechado if e['estado'] == 'pe' and _como_abriu(Y, e))
    longo = bool(g.get('canaliza')) and g['estado'] == 'pe' and not Y['fim']
    if longo: inteiros = [e for e in fechado if not _como_abriu(Y, e)]; _mg().comeco(Y, g); abertos += sum(1 for e in inteiros if e['estado'] == 'pe' and _como_abriu(Y, e))
    return dict(abre=max(abertos, sum(1 for e in inteiro if e['estado'] == 'pe' and errou(e))), outros=tirou, foram=acabou, cura=cura, cura_seus=cura_seus, longo=longo)


CONTA = ('n', 'tira', 'outros', 'leva', 'seus', 'cai', 'morre', 'sai', 'acaba', 'abre', 'cura', 'cura_seus', 'longo', 'fica', 'duelo')      # as somas dos ensaios: o que ele tira, o que os aliados tiram, o que ele perde, o que os aliados perdem (já com o que se curou); em quantos ele cai, morre, sai, acaba com um, abre um; o que a ordem devolve, a ele e aos seus; em quantos ela só sai na vez que vem; em quantos a de uma vez ficou esperando, e não saiu; em quantos é um duelo (aí `cai` é perdê-lo e `acaba`, vencê-lo: ele acaba na metade do PV, com os dois de pé)


def _ensaia(b, nome, de, ate, voltas, c):
    """soma em `c` os ensaios de número `de` até `ate` desta cópia (já com a ordem dada)"""
    L = _lt()
    for i in range(de, ate):
        Y = pickle.loads(b); L.semente(TL.SEMENTE + i); g = L.por_nome(Y, nome); eles = [(e, max(0, e['pv'])) for e in Y['L'] if e['lado'] != g['lado'] and e['estado'] == 'pe']; seus = [(o, max(0, o['pv'])) for o in Y['L'] if o['lado'] == g['lado'] and o is not g and o['estado'] == 'pe']; pv = g['pv']; o = Y['ordens'].get(nome)
        r = _ate_ele(Y, g, voltas); deles = r['outros']; duelo = _no_duelo(Y); perdeu = duelo and Y['duelo'].get('perdeu')
        c['n'] += 1; c['tira'] += max(0, sum(p - max(0, e['pv']) for e, p in eles) - deles); c['outros'] += deles; c['leva'] += pv - max(0, g['pv']); c['seus'] += sum(p - max(0, o['pv']) for o, p in seus)
        c['cai'] += perdeu == nome if duelo else g['estado'] in ('caido', 'morto'); c['sai'] += g['estado'] == 'saiu'; c['acaba'] += perdeu not in (None, nome) if duelo else sum(e['estado'] != 'pe' for e, _ in eles) > r['foram']; c['abre'] += bool(r['abre']); c['duelo'] += duelo; c['fica'] += L.de_uma_vez(o) and any(x is o for x in L._fila(Y, g))
        for k in ('cura', 'cura_seus', 'longo'): c[k] += r[k]
        if g['estado'] == 'caido' and Y['fim']: L._fecha_luta(Y)      # quem cai e perde o campo ainda rola a vida: é o motor que diz se ele morre
        c['morre'] += g['estado'] == 'morto'


def _nota(c, f, S, mais=0):
    """quanto esta ordem rende: o que os dois lados perdem (em parte do PV de cada lado inteiro), menos o risco de ele cair, mais o inimigo que sai da luta ou se abre (`mais`: o PV que ela poupa depois desta rodada)"""
    L = _lt(); n = max(1, c['n']); eles = sum(e['pvmax'] for e in L.de_pe(S, 'B')) or 1; seus = sum(o['pvmax'] for o in L.de_pe(S, 'A')) or 1
    return ((c['tira'] + c['outros']) / eles - (c['leva'] + c['seus']) / seus - TL.VALE_CAIR * c['cai'] + (TL.VALE_CAIR if c['duelo'] else TL.VALE_ACABAR) * c['acaba'] + TL.VALE_ABRIR * c['abre']) / n + mais / seus


def _voltas(S, f): return 2 if S.get('hab') and _hb().tem(f, 'olho_luta') else 1      # o Olho de Luta vê duas voltas


def conta(S, f, ops, X=None, todas=False, reparte=1):
    """ensaia cada ordem possível desta lista e escreve nela `conta` (as somas dos ensaios: ver CONTA) e `nota`. A primeira passada é curta e em todas; a segunda, inteira, nas que vão à tela. Os mesmos
    dados para todas: a diferença entre duas ordens é das ordens. A ordem que a cópia recusa, ou que dá erro, fica sem conta. A parada inteira gasta os TURNOS da tabela, seja a luta de dois ou de
    dezesseis: quanto mais gente de pé, menos ensaios (`reparte`: quantos comandados dividem a conta)"""
    L = _lt(); X = X or esquece(S); vivas = [o for o in ops if o['pode'] and o['ordem'] and not o.get('sem_conta')]; gente = len(L.de_pe(S)); voltas = _voltas(S, f)
    if not vivas or f['estado'] != 'pe': return ops
    volta = max(1, gente * voltas); total = (TL.TURNOS_VAR if _nova(S) else TL.TURNOS) // reparte; linhas_ = max(TL.MINIMO, TL.LINHAS // reparte)      # (variedade)
    with guardado():
        base = pickle.dumps(X, -1); prontas = {}
        def passa(o, de, ate):
            try: _ensaia(prontas[id(o)], f['nome'], de, ate, voltas, o['conta'])
            except (SystemExit, Exception): o['conta'] = None
        for o in vivas:
            o['conta'] = dict.fromkeys(CONTA, 0)
            try: Y = pickle.loads(base); L.leva(Y, [o['ordem'] if o.get('de') else f"{f['nome']}: {o['ordem']}"] + ([f"{f['nome']}: {o['com']}"] if o.get('com') else [])); prontas[id(o)] = pickle.dumps(Y, -1)
            except (SystemExit, Exception): o['conta'] = None
        vivas = [o for o in vivas if o['conta']]; q = max(1, len(vivas)) * volta; n1 = max(TL.PISO_PENEIRA, min(TL.PENEIRA, total // 3 // q)); anota = lambda: [o.update(nota=_nota(o['conta'], f, S, o.get('poupa', 0))) for o in vivas if o['conta']]
        for o in vivas: passa(o, 0, n1)
        for o in vivas:                                     # a técnica que espera o alcance (longe, e a ordem que fica não o leva até lá) e quase nunca sai nesta rodada: a conta dela era a da outra ordem
            if o.get('espera') and o['conta'] and o['conta']['fica'] > o['conta']['n'] / 2: o.update(pode=False, porque=o['espera'], conta=None)
        anota(); tela = [o for x in arruma(S, f, ops) for o in x if o.get('conta')]; tela = tela if todas else tela[:linhas_]; n2 = max(TL.PISO, min(TL.ENSAIOS, n1 + (total - n1 * q) // max(1, len(tela) * volta)))
        for o in tela: passa(o, n1, n2)
        anota()
    return ops


def _uns(x): r = TL.ARREDONDA * round(x / TL.ARREDONDA); return f'uns {r}' if r > 0 else 'quase nada' if x >= 0.5 else 'nada'


def _voce(S, f): return 'você' if f.get('jogador') or len(_meus(S)) == 1 else f['nome']      # os outros que ele comanda, pelo nome


def diz_conta(o, com_outros=False, quem='você'):
    """a conta de uma ordem, na tela: "tira uns 30, leva uns 20; um a menos: 4 em 10"; '' sem conta. A que devolve vida o diz primeiro, e aí o que ele leva é o que os golpes tiram, sem descontar; a que não
    é de ferir (`so_leva`: recuar, tomar fôlego) não conta o que não tira; a que só sai na vez que vem (o feitiço longo), diz; com aliado de pé, diz também o que eles levam. No fim, em quantas de dez ele
    cai e em quantas morre (o golpe que mata de uma vez, e quem cai sozinho, perde o campo e não resiste); num duelo, em quantas o perde e em quantas o vence"""
    c = o.get('conta')
    if not c: return ''
    n = c['n']; devolve = (c['cura'] + c['cura_seus']) / n; cura = devolve >= TL.ARREDONDA / 2; tira, leva, seus = c['tira'] / n, (c['leva'] + cura * c['cura']) / n, (c['seus'] + cura * c['cura_seus']) / n; dez = lambda k: round(10 * c[k] / n); out = []
    if cura: out.append(f'devolve {_uns(devolve)}')
    # (a equipe, o jogador de ofício) com o inimigo no fim, todo golpe "tirava quase nada" (são os 3 de PV que lhe restam): aí quem fala é o "um a menos"
    if not ((o.get('so_leva') or cura or dez('acaba') >= TL.EM_DEZ['acaba']) and tira < TL.ARREDONDA / 2): out.append((f'tira {_uns(tira)}' if tira >= 0.5 else 'não tira nada') + (' (sai na próxima vez)' if c['longo'] > n / 2 else ''))
    if leva >= TL.ARREDONDA / 2 or dez('cai') < 2: out.append(f'recupera {_uns(-leva)}' if leva <= -TL.ARREDONDA / 2 else f'leva {_uns(leva)}' if leva >= 0.5 else 'não leva nada')      # (com 2 de PV, "leva quase nada; você cai: 9 em 10" se desdizia)
    if com_outros and seus >= TL.ARREDONDA / 2: out.append(f'os seus levam {_uns(seus)}')
    cai, morre = dez('cai'), dez('morre'); du = c['duelo']; risco = [f'perde o duelo: {cai} em 10'] * (cai >= TL.EM_DEZ['cai']) if du else [f'{quem} morre: {morre} em 10'] if morre and morre >= cai else [f'{quem} cai: {cai} em 10' + (f', morre: {morre} em 10' if morre else '')] if cai >= TL.EM_DEZ['cai'] else []
    return '; '.join([', '.join(out)] * bool(out) + [f'{diz}: {dez(k)} em 10' for k, diz in (('acaba', 'vence o duelo' if du else 'um a menos'), ('abre', 'deixa um aberto')) if dez(k) >= TL.EM_DEZ[k]] + risco)


def difere(a, b):
    """estas duas ordens pesam diferente? (o que tiram, o que levam, o quanto abrem o inimigo, ou uma acaba com um deles e a outra não; e a fuga, pela chance; render-se é sempre outra coisa)"""
    if a.get('sem_conta') or b.get('sem_conta'): p, q = a.get('chance'), b.get('chance'); return p is None or q is None or abs(p - q) >= TL.PESA[2]
    x, y = a.get('conta'), b.get('conta')
    if not x or not y: return False
    m = lambda c, k: c[k] / max(1, c['n']); longe = lambda p, q: abs(p - q) >= max(TL.PESA[0], TL.PESA[1] * max(abs(p), abs(q)))
    return longe(m(x, 'tira'), m(y, 'tira')) or longe(m(x, 'leva') + m(x, 'seus'), m(y, 'leva') + m(y, 'seus')) or any(abs(m(x, k) - m(y, k)) >= TL.PESA[2] for k in ('abre', 'acaba', 'sai'))


def _perde(a, b):
    """pelo que a tela diz, `a` não ganha de `b` em nada? (a ordem que perde em tudo não é escolha, e não toma um dos três primeiros lugares, que são os que o Mestre oferece)"""
    x, y = a['conta'], b['conta']; v = lambda c, u, *ks: round(sum(c[k] for k in ks) / max(1, c['n']) / u); pv = lambda c, *ks: v(c, TL.ARREDONDA, *ks); dez = lambda c, k: v(c, 0.1, k)
    return pv(x, 'tira') <= pv(y, 'tira') and pv(x, 'leva', 'seus') >= pv(y, 'leva', 'seus') and dez(x, 'cai') >= dez(y, 'cai') and all(dez(x, k) <= dez(y, k) for k in ('abre', 'acaba', 'sai'))


def distintas(ops):
    """quantas ordens desta lista pesam diferente de todas as que vieram antes"""
    fica = []
    for o in ops:
        if (o.get('conta') or o.get('sem_conta')) and all(difere(o, p) for p in fica): fica.append(o)
    return len(fica)


# ---------- 3. sempre pode ----------
def _op(k, nome, ordem, faz='', preco='', **mais): return dict(k=k, nome=nome, ordem=ordem, faz=faz, preco=preco, pode=True, porque='', **mais)


def aperto(f): return f['pv'] < f['pvmax'] * TL.APERTO


def sempre(S, f):
    """SEMPRE PODE: o que toda pessoa sempre pôde mandar e a tela não mostrava, no molde do agora.opcoes (o `nome` fica vazio quando a ordem já o diz). `saida`: a ordem que tira do aperto; `so_leva`: a que não
    existe para ferir; `so_aperto`: a que só vai à tela no aperto. A defensiva fica fora: medida, é um mau negócio (quem a quiser ainda a escreve), e só entra se faltar o que escolher"""
    L = _lt(); ini = L.inimigos(S, f); al = _ag()._perto(S, f)
    if not ini or al is None: return []
    w = L.arma_de(S, f); tiro = w['distancia']; perto = min(L.dist(f, e) for e in ini); em = al['nome']; p = f.get('postura') or 'firme'; out = []; fv, fm = L._fol_visto(f)
    alcanca = {x[0]['nome'] for x in L.alvos(S, f, w)}; vai = '' if em in alcanca else 'chega perto e atira' if tiro else 'vai até ele e bate'
    out.append(_op('atacar', '', f'atacar {em}', ', '.join(x for x in ('segue com tudo' if p == 'agressiva' else 'segue na defensiva' if p == 'defensiva' else '', vai) if x)))
    if p != 'agressiva': out.append(_op('agressiva', 'com tudo', f'atacar {em} agressiva', 'acerta mais, defende menos (até trocar)'))
    if p != 'firme': out.append(_op('firme', 'com a guarda de sempre', f'atacar {em} firme'))
    fraco = min((e for e in ini if e is not al and (e['nome'] in alcanca or not alcanca)), key=lambda e: e['pv'] / e['pvmax'], default=None)
    if fraco and fraco['pv'] / fraco['pvmax'] <= al['pv'] / al['pvmax'] - TL.OUTRO_FERIDO: out.append(_op('fraco', 'o mais ferido', f"atacar {fraco['nome']}"))
    if perto > 1 and not alcanca: out.append(_op('segurar', '', 'segurar', 'fica onde está e ' + ('atira em quem entrar no alcance' if tiro else 'bate em quem chegar')))
    if fv < fm * TL.FOLEGO_BAIXO: out.append(_op('folego', '', 'folego', f'respira e se resguarda até encher (tem {fv} de {fm})', so_leva=True))
    tras = -L.frente(f); rt = _hb().retirada(S, f) if S.get('hab') else T.RETIRADA; falta = rt - perto
    if not L._nao_anda(S, f) and not f['chao'] and S['lugar'].get('sem_saida') != f['lado'] and L._livre(S, f, f['x'] + tras, False):
        mortos = S.get('masmorra') and all(L.tem(e, 'sem vida') for e in ini)
        so = max((__import__('sombra').fora_do_alcance(S, f, e) for e in ini), default=0) if mortos and len(L.de_pe(S, f['lado'])) == 1 else 0      # (a equipe, sombra) sozinho, basta sair do alcance deles: eles voltam para a sala
        out.append(_op('recuar', '', 'recuar', (f'os mortos param a {TL.PORTA} casas da porta; ' if mortos else '') + (f"fora do alcance deles, a luta acaba ({'falta' if so == 1 else 'faltam'} {so})" if 0 < so < falta else f"a {rt} casas deles, {'deixa a praça: perde o duelo' if _no_duelo(S) else 'sai da luta'} ({'falta' if falta == 1 else 'faltam'} {falta})" if falta > 0 else f"{'perde o duelo' if _no_duelo(S) else 'sai da luta'} nesta rodada, se não vierem atrás"), so_leva=True, saida=True))
    out += _fugas(S, f)
    perto_ = [a for a in L.de_pe(S, f['lado']) if a is not f and L.dist(a, f) <= 1]; ferida = min((a for a in perto_ if a['pv'] < a['pvmax'] * TL.FERIDO and f.get('guarda') != a['nome']), key=lambda a: a['pv'] / a['pvmax'], default=None)
    if ferida: out.append(_op('guardar', '', f"guardar {ferida['nome']}", f"o golpe que ia em {ferida['nome']} vai em {f['nome']}, um por rodada"))
    out += _socorro(S, f)
    a = next((a for a in perto_ if a.get('guarda') != f['nome'] and not aperto(a) and not L.arma_de(S, a)['distancia']), None)
    if a: out.append(_op('cobre', '', f"{a['nome']}: guardar {f['nome']}", f"o golpe que ia em {f['nome']} vai em {a['nome']}, um por rodada", de=a['nome'], saida=True, so_aperto=True))
    if not L.sem_prisao(ini): out.append(_op('render', '', 'render', 'baixa a arma: perde o duelo, e ninguém o prende' if _no_duelo(S) else 'para de lutar: sai com vida, nas mãos deles', saida=True, sem_conta=True, so_aperto=not _no_duelo(S)))
    for o in out:
        g = L.por_nome(S, o['de']) if o.get('de') else f; q = _ag().recusa(S, g, o['ordem'].partition(': ')[2] if o.get('de') else o['ordem'])
        if q: o.update(pode=False, porque=q)
    if sum(1 for o in out if o['pode'] and not o.get('so_aperto')) < TL.MINIMO and p != 'defensiva': out.append(_op('defensiva', 'com cautela', f'atacar {em} defensiva', 'acerta menos, defende mais (até trocar)'))
    return out


def _socorro(S, f):
    """(a conferência da leitura) as ordens que a luta sempre aceitou e tela nenhuma dizia: `atar`, que é de toda pessoa (quem tem a Mão que Estanca já a lê no agora.opcoes), e as do dom e da peça de quem os tem:
    `puxar`, `dobrar`, `animar`, `sede`. `poupa`: o sangue das rodadas que a conta de uma rodada não vê"""
    L = _lt(); out = []; fs = L._dons(f).get('feitos') or (); perto = lambda x, n: L.dist(f, x) <= n
    colados = [a for a in L.de_pe(S, f['lado']) if a is not f and perto(a, 1)]; sabe = lambda x: S.get('hab') and _hb().tem(x, TL.ATA_SABE)
    def ata(o, de=None):
        q, r, fogo = max([(x[0], x[1], x[2] == 'fogo') for x in o['filetes'] if not x[3]] + ([(*o['sangra'], bool(o.get('queimando')))] if o['sangra'] else []), default=(0, 0, False))
        if q >= o['pvmax'] * TL.ATA_DESDE: out.append(_op('atar', '', f"{de['nome']}: atar {o['nome']}" if de else 'atar' if o is f else f"atar {o['nome']}", f"{'apaga o fogo' if fogo else 'estanca o sangue'} que tira {q} por rodada" + (f" (ainda {r} rodadas)" if r > 1 else ''), '1 ação' + (f" de {de['nome']}" if de else ''), poupa=min(q * min(r - 1, TL.ATA_RODADAS), max(0, o['pv'])), **(dict(de=de['nome']) if de else {})))
    if not sabe(f):
        for o in [f] + sorted(colados, key=lambda a: -L._ataveis_rodada(a))[:1]: ata(o)      # ele, e o dos seus colados que mais sangra
    if colados: ata(f, max(colados, key=lambda a: (not a.get('controla'), bool(sabe(a)), a['pv'])))      # e o aliado colado pode atá-lo, sem gastar a vez dele
    d = L._dons(f); D = L.TD.FEITOS
    if 'maos_puxam' in fs and (d.get('maos_dia') or 0) + int(f.get('maos_usos') or 0) < D['maos_puxam']['usos'][1]:
        x = next((x for x in S['L'] if x['lado'] == f['lado'] and x['estado'] == 'caido' and perto(x, 1) and max(x['morte']) < 3), None)
        if x: out.append(_op('puxar', 'as Mãos que Puxam', f"puxar {x['nome']}", 'quem caiu para de sangrar e não rola mais a morte', '1 ação, 1 vez por dia'))
    if 'voz_dobra' in fs and 'voz_dobra' not in f['usou'] and (d.get('voz_dia') or 0) + int(f.get('voz_usos') or 0) < D['voz_dobra']['usos'][2] and any(perto(e, D['voz_dobra']['casas']) and e.get('moral') != 'firme' for e in L.inimigos(S, f)):
        out.append(_op('dobrar', 'a Voz que Dobra', 'dobrar', f"todo inimigo a {D['voz_dobra']['casas']} casas testa a coragem", '1 ação, 1 vez por luta'))
    if L.efeito(S, f, 'escudo_que_conta') and 'escudo_que_conta' not in f['usou'] and any(perto(o, L.TE.ESCUDO_CONTA['casas']) and (o is not f or o['abalado']) for o in L.de_pe(S, f['lado'])):
        out.append(_op('animar', 'o Escudo que Conta', 'animar', f"os seus a {L.TE.ESCUDO_CONTA['casas']} casas perdem um degrau do medo e resistem mais a ele", '1 ação, 1 vez por luta'))
    if f.get('sede_arma') and not f.get('sede_acesa'): out.append(_op('sede', 'a Sede acorda', 'sede', f"+{round(100 * L.TPC.SEDE['dano'])}% de dano até o fim da luta; a maldição da arma anda um passo", '1 ação, 1 vez por luta'))
    return out


def opcoes(S, f):
    """tudo o que ele pode mandar agora: o que sempre pode e o que o agora.opcoes trouxer (a técnica, a Arte, o feitiço, a poção, a única, e o que outra mão puser lá), sem repetir ordem"""
    out = []; ja = set()
    for o in sempre(S, f) + _ag().opcoes(S, f):
        k = ' '.join(str(o.get('ordem') or '').lower().split())
        if k and k in ja: continue
        ja.add(k); out.append(o)
    com = _com_o_que(S, f, out)
    for o in out:
        if com and o.get('unica') and o['pode'] and str(o.get('preco')).startswith('sem gastar ação'): o['com'] = com
    return out


def _com_o_que(S, f, ops):
    """o feitiço que vai junto da única que não gasta ação, na linha de quem luta de longe e não segue ordem nenhuma: mandada sozinha, ela saía e a vez ficava por usar"""
    L = _lt(); mg = _mg(); fica = next((x for x in L._fila(S, f) if not L.de_uma_vez(x)), None)
    if not S.get('magia') or not mg.de_longe(S, f) or fica and fica['acao'] != 'segurar' and not _alvo_caiu(S, f): return None
    fere = [o for o in ops if o['pode'] and str(o['ordem']).startswith('lancar ') and o['ordem'].endswith(' sempre') and ' e depois ' not in o['ordem']]; return min(fere, key=lambda o: '(longe' in o['faz'], default=dict(ordem=None))['ordem']      # (variedade)


# ---------- 5. a aberta ----------
def _no_genero(e, t):
    """a frase no gênero do BICHO, que a espécie diz (a corça está presa: ESTÁ ABERTA); de gente a luta não sabe o gênero, e a frase fica como é"""
    return re.sub(r'\b(pres|tont|ABERT)([oO])\b', lambda m: m[1] + ('A' if m[2] == 'O' else 'a'), t) if _lt()._oa(e) == 'A' else t


def _como_abriu(S, e):
    """de que jeito este inimigo está aberto agora: 'turno' (perde o próximo), 'chao', 'preso', 'folego', ou None"""
    if e['estado'] != 'pe': return None
    return 'turno' if e['perde_turno'] else 'chao' if e['chao'] else 'preso' if _lt()._nao_anda(S, e) else 'folego' if e['fol'] <= 0 else None


def _alvo_caiu(S, f):
    """o nome do alvo da ordem que ele segue, se é um inimigo que já não está de pé"""
    o = S['ordens'].get(f['nome']); e = _lt().por_nome(S, o['alvo']) if isinstance(o, dict) and o.get('alvo') else None
    return e['nome'] if e and e['lado'] != f['lado'] and e['estado'] != 'pe' else None


def abriu(S):
    """A ABERTA (o luta.passo chama, acabado o turno de cada um): um inimigo ao alcance de quem o jogador comanda foi ao chão, ficou tonto, preso ou sem fôlego AGORA: a luta para e diz. No máximo uma vez por
    rodada, nunca na rodada que já parou por outra coisa, e nunca se ele se levanta (ou respira) antes de alguém dos seus poder agir. Só para: não rola, não escreve no registro"""
    _ABERTA.clear()      # (variedade)
    if S.get('ensaio') or not LIGADA: return
    L = _lt(); meus = _meus(S)
    if not meus: return
    for m in meus:                                          # O FEITIÇO QUE SEGUE ACABA COM O ALVO DELE. Se o alvo caiu no último gesto da vez, ou por outra mão, a vez seguinte inteira ia só para perguntar: pergunta-se já
        o = S['ordens'].get(m['nome']); q = _alvo_caiu(S, m)
        if q and o['acao'] in ('lancar', 'fazer') and (o.get('antes') or dict(so_chega=1)).get('so_chega') and not o.get('avisou') and not m.get('canaliza') and L.inimigos(S, m):
            o['avisou'] = True; S['paradas'].append(f"o alvo de {m['nome']} ({q}) não está mais de pé: a ordem `{L._escrita(o)}` acabou"); S['houve_parada'] = True
        if S.get('magia') and m['turnos_n'] and L.inimigos(S, m): _mg().sem_ordem(S, m)      # o mago que gastou a ordem (a Arte, a única, a poção) e ficou sem nenhuma: a pergunta vem já, e não na vez seguinte
    for e in S['L']:
        if e['lado'] != 'B': continue
        q = _como_abriu(S, e); era = e.get('abertura'); e['abertura'] = q
        if not q or q == era or S['houve_parada'] or S['fim'] or e.get('uni_some'): continue
        perto = [m['nome'] for m in meus if L.dist(m, e) <= max(TL.ABERTA_CASAS, L.arma_de(S, m)['alcance'])]; fila = S['fila']
        if not perto or q != 'preso' and e['nome'] in fila and not any(m in fila and fila.index(m) < fila.index(e['nome']) for m in perto): continue
        S['paradas'].append(L.TB.contrai(f"{e['nome']} {__import__('magia')._gen(e, TL.ABERTA[q])}")); S['houve_parada'] = True      # (a equipe, feitiços) "a corça está tonta"
        _ABERTA[id(S)] = (e['nome'], S['paradas'][-1])      # (variedade)


_ABERTA = {}      # (variedade) o aviso que a abriu acabou de pôr, só até o fim deste mesmo passo da luta: nada se grava na luta


def _nova(S): return S.get('var') and G.ha('luta.linha')      # (variedade) o texto novo da tela: com o marco na luta e as áreas penduradas; sem um dos dois, a tela é a de antes, letra por letra


def paradas_diz(S):      # (variedade; sem o marco, a lista tal qual) só o texto do PAROU PORQUE (S['paradas'] não muda): quem está abaixo de 25% já está abaixo de 50%, e as feridas do mesmo se juntam
    L = list(S['paradas'])
    if not _nova(S): return L
    L = [p for p in L if 'abaixo de 50%' not in p or p.replace('abaixo de 50%', 'abaixo de 25%') not in L]
    achou = {}; out = []
    for p in L:
        m = re.fullmatch(r'(.*?) levou uma ferida \((.*)\)', p)
        if not m: out.append(p); continue
        q = m.group(1)
        if q not in achou: achou[q] = [len(out), [m.group(2)]]; out.append(p); continue
        i, partes = achou[q]; partes.append(m.group(2)); out[i] = f"{q} levou feridas ({', '.join(partes)})"
    return out


def fechou(S):      # (variedade) o fim da rodada matou ou levantou quem a parada anunciava aberto: o aviso sai
    q = _ABERTA.pop(id(S), None)
    if not q or not _nova(S): return
    e = _lt().por_nome(S, q[0])
    if e and e['estado'] == 'pe' and _como_abriu(S, e): return
    if q[1] in S['paradas']: S['paradas'].remove(q[1])
    if not S['paradas']: S['houve_parada'] = False


# ---------- 6. fugir ----------
def _atras(S, f):
    """quem pode ir atrás de quem foge: o que está de pé, solto e com a cabeça no lugar"""
    L = _lt(); sep = getattr(__import__('estado').da_etapa('cena'), 'separa', None) if S.get('var') else None      # (variedade) a porta barrada, a ponte caída: quem ficou do outro lado não vai atrás
    return [e for e in L.inimigos(S, f) if not _como_abriu(S, e) in ('chao', 'turno', 'preso') and not (sep and sep(S, f, e))]      # (variedade) sep


def _manda(S, f):
    """é ele quem leva os outros? O personagem do jogador, o líder, ou o único que o jogador comanda"""
    meus = _meus(S); dono = next((m for m in meus if m.get('jogador')), None) or next((m for m in meus if m.get('lider')), None) or (meus[0] if len(meus) == 1 else None)
    return f is dono


def _vao(S, f):
    """quem foge com ele: os seus de pé que ninguém comanda um a um, que podem correr e que nenhuma jura segura (se é ele quem leva os outros)"""
    L = _lt(); return [f] + ([a for a in L.de_pe(S, f['lado']) if a is not f and not a.get('controla') and not L._nao_anda(S, a) and not L._nao_recua(S, a)] if _manda(S, f) else [])


def _impede(S, f):
    """por que ele não tem como correr agora, ou None"""
    L = _lt()
    if S['surpresa'] == f['lado'] and (S['r'] == 0 or S['r'] == 1 and S['fila']): return f"a surpresa pegou {f['nome']}: na primeira rodada não age, nem para correr"
    if S['fila'] and (S.get('foge_r') or {}).get(f['nome']) == S['r']: return f"{f['nome']} já tentou correr nesta rodada: só na próxima"
    q = L._agarrado(S, f)
    if q: return f"{q['nome']} não solta {f['nome']}: não há como correr"
    if L._nao_anda(S, f): return f"algo prende {f['nome']} no lugar: não há como correr"
    if S.get('unicas') and __import__('unica_luta')._st(S, f, 'sem_recuo'): return f"{f['nome']} fincou o pé: não corre agora"
    if S['lugar'].get('sem_saida') == f['lado']: return 'não há por onde: atrás não tem saída'
    if S.get('var'): return G.primeiro('luta.recusa', S, f, ('fugir',))      # (variedade) o que o caminho dele não faz
    return None


def fuga(S, f, larga=None):
    """A CONTA DE FUGIR AGORA, a mesma que o dado usa: dict(contra, soma, agil, chance, vao, atras). Contra: a base de quem foge na caça e a Agilidade do mais ligeiro que pode ir atrás (quem não rola, metade
    do peso: tabelas.passivo), +4 com um deles colado, +3 por colado a mais (até quatro, os que cabem em volta de um corpo), +4 do chão, −6 de quem largou a carga ou a arma. Soma: o bônus da Agilidade, a pena do corpo, o Pé que Cresce que ele já viu, o
    povo e a sola virada; o dado é o 2d20 de todo teste, mais os dados da Agilidade. Sem ninguém que possa ir atrás, é certo"""
    import tabelas_caca as K, tabelas_dons as TD
    L = _lt(); atras = _atras(S, f); vao = _vao(S, f); ag = lambda x: (x.get('atributos') or {}).get('Agilidade', 50); d = L._dons(f)
    pe = TD.pe_degrau(d.get('raro_n', 0))[1] if d.get('raro') == 'pe_ligeiro' and (d.get('visto') or f.get('raro_fez')) else 0
    soma = T.bonus(ag(f)) + f.get('pena', 0) + pe + f.get('povo_fuga', 0) + f.get('sola', 0)
    if not atras: return dict(contra=None, soma=soma, agil=ag(f), chance=1.0, vao=vao, atras=[])
    col = min(T.CERCO, sum(1 for e in atras if any(L.dist(e, a) <= 1 for a in vao)))      # na horda, só conta quem cabe em volta de um corpo (o cerco)
    contra = T.pelo_peso(K.FUGA_BASE_PESO, K.FUGA_BASE) + max(T.passivo(ag(e)) for e in atras) + (TL.COLADO + TL.COLADO_MAIS * (col - 1) if col else 0) + (TL.NO_CHAO if f['chao'] else 0) + (TL.LARGA if larga or f.get('foge_sem') else 0)
    return dict(contra=contra, soma=soma, agil=ag(f), chance=T.chance_teste(contra - soma, ag(f)), vao=vao, atras=atras)


def pct(x): return '100%' if x >= 1 else f'{min(99, max(1, round(100 * x)))}%'


def _largaveis(S, f):
    """o que ele tem para largar: a carga, se leva alguma coisa; a arma, se está com ela na mão"""
    return [] if f.get('foge_sem') else [k for k, tem in (('carga', f.get('com_carga') or f.get('carga')), ('arma', not f['sem_arma'] and not (f.get('punho') and f['arma'].get('item') == f['punho'].get('item')))) if tem]


def _no_duelo(S): return bool(S.get('duelo')) and S['duelo']['fase'] != 'serio'      # (a junção) num duelo, largar é perder o duelo: não há campo, nem despojo, nem preso


def _fugas(S, f):
    """as linhas de fugir, no molde do agora.opcoes: a de sempre e, se há o que largar e adianta, a de quem larga"""
    if _impede(S, f) or _no_duelo(S): return []             # (num duelo, quem quer largar baixa a arma: `render`, que não rola dado. A ordem `fugir`, escrita, segue valendo)
    q = fuga(S, f); L = _lt(); caidos = [a['nome'] for a in S['L'] if a['lado'] == f['lado'] and a is not f and a['estado'] == 'caido']; ficam = [a['nome'] for a in L.de_pe(S, f['lado']) if a not in q['vao']]
    com = (f" com {_junta([a['nome'] for a in q['vao'][1:]])}" if len(q['vao']) > 1 else '') + (f"; {_junta(ficam)} {'fica' if len(ficam) == 1 else 'ficam'}" if ficam else '') + (f"; {_junta(caidos)} fica{'m' if len(caidos) > 1 else ''} no chão" if caidos else '')
    perde = 'perde o campo e o despojo'
    if not q['atras']: return [_op('fugir', '', 'fugir', f'{pct(1)} de sair{com}: ninguém pode ir atrás agora', perde, saida=True, sem_conta=True, chance=1.0)]
    out = [_op('fugir', '', 'fugir', f"{pct(q['chance'])} de sair{com}; se falhar, leva um golpe livre e perde a vez", perde, saida=True, sem_conta=True, chance=q['chance'])]
    if q['chance'] < 0.97:
        for k in _largaveis(S, f)[:1]:
            z = fuga(S, f, k); out.append(_op('fugir_' + k, '', f'fugir {TL.LARGAR[k]}', f"{pct(z['chance'])} de sair, e {'a carga' if k == 'carga' else 'a arma'} fica para trás", saida=True, sem_conta=True, chance=z['chance'], par=q['chance']))
    return out


def larga_o_que(resto):      # (variedade)
    """o que a cauda do `fugir` manda largar: None (nada), 'carga', 'arma', ou 0 (cauda que o motor não conhece)"""
    return {'': None, 'largando a carga': 'carga', 'largando carga': 'carga', 'largando a arma': 'arma', 'largando arma': 'arma'}.get(' '.join((resto or '').lower().split()), 0)


def ordem_fugir(S, f, resto=None, quebra=False):
    """(o luta.ordem chama) `Nome: fugir` ou `Nome: fugir largando a carga|a arma`: guarda a fuga, que VALE JÁ, quando a luta volta a andar (o `foge`): por isso a chance que a mesa leu é a que o dado enfrenta.
    A jura e o voto de não recuar param e perguntam, como no recuo. Nada rola aqui; a ordem que ele tinha fica de pé, para o caso de a fuga falhar"""
    L = _lt(); nm = f['nome']; r = ' '.join((resto or '').lower().split()); larga = larga_o_que(resto)      # (variedade) larga_o_que, para o luta.ordem ler a mesma cauda
    if larga == 0: sys.exit(f'"fugir" vai sozinho, ou `fugir largando a carga`, ou `fugir largando a arma` (veio "{resto}")')
    q = _impede(S, f)
    if q: sys.exit(q)
    if larga and larga not in _largaveis(S, f): sys.exit(f"{nm} já largou o que tinha de largar" if f.get('foge_sem') else f"{nm} não leva carga que valha largar" if larga == 'carga' else f"{nm} não tem arma na mão para largar")
    k = L._jura_que_quebra(S, f, 'recuar'); vq = L.classe.voto_quebra(S, f, 'recuar') if f.get('classe') else None; dita = f"{nm}: fugir{' ' + r if r else ''} quebra"
    if k and not quebra: sys.exit(f"fugir quebra {L.TD.JURAS[k]['nome']} de {nm} ({L.TD.JURAS[k]['preco']}). A luta para e pergunta: (a) quebro: `{dita}` (o ganho acaba, quem viu lembra −2, e a jura não se faz de novo) · (b) fico: dê outra ordem (`{nm}: atacar`). Nada rolou.")
    if vq and not quebra: sys.exit(f"fugir quebra {L.TC_VOTO(vq)} de {nm} (a classe apaga na hora). A luta para e pergunta: (a) quebro: `{dita}` · (b) fico: dê outra ordem (`{nm}: atacar`). Nada rolou.")
    if k: f['jura_pende'] = 'fugir'
    if vq: f['voto_quebrou'] = 'recuar'
    f['controla'] = True; f['acuado'] = False; S.setdefault('foge', {})[nm] = larga or ''


def foge(S):
    """(o luta.passo chama, com a rodada aberta) AS FUGAS MANDADAS, antes de qualquer um agir: um dado só, contra o número que a mesa leu. Passou: ele sai da luta, e com ele quem o segue. Falhou: um golpe livre de
    quem o alcança, e a tentativa gasta a vez dos que correram (a desta rodada; quem já tinha agido paga com a da próxima). Devolve True se alguém tentou: a luta para ali, e o jogador manda de novo"""
    L = _lt(); fs = S.pop('foge', None) or {}; deve = S.get('foge_deve') or []; tentou = False
    for nm in [x for x in deve if x in S['fila']]:          # a vez que ele ficou devendo
        S['fila'].remove(nm); deve.remove(nm); g = L.por_nome(S, nm)
        if g['estado'] == 'pe': g['turnos_n'] += 1; L.diz(S, f"  {nm} ainda se recompõe da corrida: perde a vez")
    if not deve: S.pop('foge_deve', None)
    for nm, larga in fs.items():
        f = L.por_nome(S, nm)
        if not f or f['estado'] != 'pe' or S['fim'] or _impede(S, f): continue
        q = fuga(S, f, larga or None); tentou = True; vao = q['vao']; S.setdefault('foge_r', {}).update({a['nome']: S['r'] for a in vao}); quem = _junta([a['nome'] for a in vao])
        if f.get('jura_pende'): f['jura_quebrou'] = f.pop('jura_pende'); L.diz(S, f"  {nm} vira as costas: quebra {L.TD.JURAS[L._dons(f).get('jura')]['nome'] if L._dons(f).get('jura') in L.TD.JURAS else 'a jura'}")
        if larga:
            f['foge_sem'] = larga; L.diz(S, f"  {nm} larga {'a carga' if larga == 'carga' else S['itens'][f['arma']['item']].get('nome') or 'a arma'} e corre")
            if larga == 'arma': f['sem_arma'] = True
            else: f['carga'] = {}
        if q['contra'] is None: passou = True; dado = 'ninguém pode ir atrás'
        else: total = sum(L.d20x()) + sum(L.d20x()) + T.dados_rola(q['agil'], L.D.d) + q['soma']; passou = total >= q['contra']; dado = f"{L._n(total)} contra {L._n(q['contra'])}"
        if passou:
            for a in vao: a['estado'] = 'saiu'
            if f.get('foge_sem'): f['largou'] = f['foge_sem']
            L.diz(S, f"  {quem} {'FOGEM' if len(vao) > 1 else 'FOGE'} ({dado}): {'saem' if len(vao) > 1 else 'sai'} da luta"); L._para(S, f, f"{nm} fugiu da luta")
        else:
            L.diz(S, f"  {quem} {'tentam' if len(vao) > 1 else 'tenta'} fugir ({dado}): {'não conseguem' if len(vao) > 1 else 'não consegue'}")
            for a in vao:
                if a['nome'] in S['fila']: S['fila'].remove(a['nome']); a['turnos_n'] += 1
                elif a['nome'] not in S.setdefault('foge_deve', []): S['foge_deve'].append(a['nome'])
            if not (S.get('unicas') and __import__('unica_luta').sai_livre(S, f)): L._golpe_livre(S, f, 'pelas costas')
            L._para(S, f, f"{nm} não conseguiu fugir ({dado})")
        L._fim(S)
    if tentou and (S['fim'] or not S['fila']): S['fila'] = []; L._fecha_rodada(S)
    elif not S['fila']: L._fecha_rodada(S); return True      # (só havia na fila quem devia a vez)
    return tentou


def do_mundo(E, S):
    """(o ato.luta_nova chama) o que a fuga lê do estado: quem é o personagem, se leva carga, e a sola virada"""
    import unica_gente
    for f in S['L']:
        p = E['gente'].get(f.get('id') or '')
        if f['lado'] != 'A' or not isinstance(p, dict): continue
        if p.get('jogador'): f['jogador'] = True
        if any((q or 0) > 0 for q in (p.get('carga') or {}).values()): f['com_carga'] = True
        n = unica_gente.foge(E, f['id']) - __import__('improviso').na_fuga(E, f['id'])      # (o improviso preparado para a fuga é da estrada e do bicho: a luta não o usa, nem o gasta)
        if n: f['sola'] = n + f.get('sola', 0)      # (variedade) soma-se ao que um módulo pôs na ficha (ficha.gente): na luta, é por f['sola'] que se mexe na fuga


def volta(E, S, f, pid, ja=()):
    """(o ato.luta_fecha chama) o que ficou para trás na fuga: a carga inteira (fora o que a luta já gastou), que se perde, ou a arma, que fica solta no chão do lugar, de quem achar, com a história dela.
    Devolve (os efeitos, as linhas)"""
    import estado
    p = E['gente'][pid]; ef = []; lid = estado.onde(E, pid)
    if f.get('largou') == 'carga':
        foi = {}
        for x in ja:
            if len(x) > 4 and x[0] == 'pessoa' and x[1] == pid and str(x[2]).startswith('carga.') and x[3] == 'soma': foi[x[2][6:]] = foi.get(x[2][6:], 0) + x[4]
        fica = {b: q + foi.get(b, 0) for b, q in (p.get('carga') or {}).items() if q + foi.get(b, 0) > 0}
        return [['pessoa', pid, 'carga.' + b, 'soma', -q] for b, q in fica.items()], ([f"  {p['nome']} deixou a carga para trás: {', '.join(f'{q} de {estado.nome_bem(b)}' for b, q in fica.items())}"] if fica else [])
    iid = S['itens'][f['arma']['item']].get('id'); it = E['itens']['itens'].get(iid)
    if f.get('largou') != 'arma' or not it or it.get('dono') != pid: return [], []
    ef = [['item', iid, 'uso', 'poe', None], ['item', iid, 'dono', 'poe', None], ['item', iid, 'onde', 'poe', lid], ['item', iid, 'solto', 'poe', True], ['item', iid, 'historia', 'junta', f"Dia {E['relogio']['dia']}: largada {estado.em(E, lid)} por quem fugiu"]]
    return ef, [f"  {p['nome']} deixou {it['nome']} para trás, no chão: é de quem achar"]


def porta(f, nx):
    """(o luta._livre chama, só na masmorra) o morto que guarda a sala não vai além de tantas casas da porta por onde se entrou (a casa 0): quem recua dele sai mesmo"""
    return f['lado'] == 'B' and nx < -TL.PORTA and _lt().tem(f, 'sem vida')


# ---------- 4. a tela ----------
def _corta(t, n):
    """a frase até n letras, cortada onde ela respira; as reticências dizem que há mais (o que se corta pode ser justo o preço: a tabela inteira o diz)"""
    t = str(t or '').strip().rstrip('.'); t = re.sub(r'\s*\((?:segue lançando|longe:|serve também|troque as)[^)]*\)', '', t) if len(t) > n else t
    if len(t) <= n: return t
    p = max((t.rfind(s, 0, n + 1) for s in ('. ', ': ', '; ', ', ', ' (', ' e ')), default=-1)
    if p < n // 3: p = t.rfind(' ', 0, n)
    t = t[:max(p, 0)]; t = t[:t.rfind('(')] if t.count('(') > t.count(')') else t      # (o parêntese que ficou aberto sai inteiro)
    t = re.sub(r'(?:[ ,;:.(]+(?:[aoe]|[oa]s|uma?|ou|mas|que|se|d[eoa]|n[oa]|em|com|por|para|até|\d+))*[ ,;:.(]*$', '', t); return t + '...' if t else ''      # e a frase não para no "e", no "por 3"


def _preco(o, n=0):
    """o preço da linha. O da ÚNICA de veio passa do corte, e o que ficava de fora era justo o que dói (a FUNDA dizia "sem gastar ação, 2 de fôlego...", e calava a Defesa e o exposto): diz-se em curto, e inteiro"""
    t = o['preco']
    if n > TL.TEXTO[0][0]: return t                          # (a conferência da leitura) a tabela inteira o cortava também
    if o.get('unica') and len(t) > 64:
        for a, b in TL.PRECO_CURTO: t = t.replace(a, b)
        return _corta(t, TL.PRECO_UNICA)
    return _corta(t, 64)


def _curto(o, n):
    """o que a ordem faz, para a linha de n letras: a única cujo texto não cabe tem a frase curta dela (TL.CURTO), que diz o efeito e não a cena. A de quem tem veio, sempre: tirados do texto os números de todo mundo,
    sobrava "Some no Mato: no ermo,"; os números do veio vêm atrás, se couberem"""
    t = str(o.get('faz') or ''); v = o.get('veio'); c = o.get('unica') and (TL.CURTO.get(f"{o.get('k')} si" if str(o.get('ordem')).endswith(' si') else '') or TL.CURTO.get(o.get('k')))
    if not c or not v and len(t) <= n: return t
    if v: return f'{c} · {v}' if len(c) + len(v) + 3 <= n else __import__('veio').na_tela(dict(o, faz=c), n)      # (a equipe, veio) não cabendo tudo, os números do veio dele vêm primeiro, inteiros
    return c


def _linha(o, n, com_outros=False, quem='você', cima=None, junta=False):
    """a linha de uma ordem: a ordem exata, o nome, a conta (`cima`: a da linha de cima, para não repetir a que é igual), o que ela faz (até n letras) e o preço. Com n em 0, só o nome, a conta e o preço; com
    −1, nem o preço, nem o nome que a ordem já diz"""
    foge_ = o.get('chance') is not None; faz = o['faz'] if foge_ else (_curto(o, n) if o.get('veio') and o.get('unica') and n <= TL.TEXTO[0][0] else _corta(_curto(o, n), n)) if n > 0 else ''; preco = _preco(dict(o, preco=_ag().sem_dobro(faz, o['preco'])) if o.get('unica') and o.get('preco') else o, n) if n > 0 or n == 0 and not foge_ else ''; nome = '' if n < 0 and o['nome'].lower() in o['ordem'].lower() else o['nome']
    c = diz_conta(o, com_outros, quem)
    if junta and c and cima and c != cima and (i := c.find('leva ')) > 0 and (i := i - 4 * c[:i].endswith('não ')) > 0 and len(c) - i > 28 and cima.endswith(c[i:]): c = c[:i] + 'leva o mesmo de cima'      # (variedade) o risco igual se diz uma vez
    x = ' · '.join(y for y in ('a mesma conta de cima' if c and c == cima else c, faz, preco) if y); return f"  `{o['ordem']}`" + (f" e `{o['com']}`" if o.get('com') else '') + (f" {nome}" if nome else '') + (f': {x}' if x else '') + (f" · custa também: {o['perde']}" if o.get('perde') else '')      # (variedade) a perda não se corta


def _sem_ar(S, f, era):
    """(variedade) a ordem que segue não sai agora por falta de fôlego: a Arte, pela conta dela; o golpe, pela da arma (luta._decide)"""
    if era.get('acao') == 'fazer' and era.get('hab') not in _hb().H.ARTES: return False      # (o dom e o rito têm outra conta, e nada se diz deles)
    if era.get('acao') == 'fazer': r = _hb().arte_pode(S, f, era['hab'], era.get('alvo'), pagou=False, na_ordem=True); return r[0] == 'nao' and ' de fôlego (' in r[1]
    return era.get('acao') == 'atacar' and f['fol'] < min(_lt().arma_de(S, f)['folego'], f['folmax'])


def _nao_cabe(S, f, txt):      # (variedade)
    """a técnica que segue pede uma coisa que agora não há (o inimigo aberto): dada de novo, a luta a recusa; a ordem fica, e a linha o diz"""
    try: _lt().ordem(pickle.loads(pickle.dumps(S, -1)), f"{f['nome']}: {txt}")
    except SystemExit as e: return ' de fôlego (' not in str(e)
    return False


def cabeca(S, f, ops, curta=False):
    """a linha de cima das ordens de alguém: como se escreve, o que ele faz sem ordem nova, e o que sai uma vez só (a ordem de magia e a Arte não ficam: com `sempre`, sim). A `curta`, da tela cheia, só diz o que ele faz sem ordem nova"""
    L = _lt(); H = _hb().H; q = [nm for nm, tem in (('o feitiço', any(str(o.get('ordem')).startswith('lancar ') for o in ops)), ('a Arte', any(o.get('k') in H.ARTES for o in ops))) if tem]
    uma = f"; {' e '.join(q)} {'saem' if len(q) > 1 else 'sai'} uma vez, e com `sempre` no fim {'seguem' if len(q) > 1 else 'segue'}" if q and not curta else ''; era = S['ordens'].get(f['nome']); era = era if isinstance(era, dict) else None; pos = (era or {}).get('postura') or f.get('postura')
    cai = era and era.get('acao') != 'unica' and _alvo_caiu(S, f) and era['acao']      # o alvo da ordem não está mais de pé: o feitiço e a Arte acabam com ele (vale a de debaixo, ou nenhuma), e o golpe passa ao mais perto
    if cai: era = era.get('antes') if cai in ('lancar', 'fazer') else era; era = None if not era or era.get('so_chega') else dict(era, alvo=None) if (_lt().por_nome(S, era.get('alvo') or '') or {}).get('estado', 'pe') != 'pe' else era
    mg = _mg(); segura = not era and (cai == 'lancar' or S.get('magia') and hasattr(mg, 'sem_ordem') and mg.de_longe(S, f))      # (com a regra da MAGIA junto: quem luta de longe e está sem ordem não vai para cima, segura e pergunta)
    segue = 'segura e pergunta' if segura else 'ataca' if not era else 'vale a de antes' if era.get('acao') == 'unica' else f"segue `{L._escrita(era)}{' ' + pos if pos not in (None, 'firme') else ''}`" + (' (espera o fôlego)' if _nova(S) and _sem_ar(S, f, era) else ' (agora não cabe)' if _nova(S) and era.get('acao') in ('fazer', 'var') and _nao_cabe(S, f, L._escrita(era) + (' ' + pos if pos not in (None, 'firme') else '')) else '')      # (variedade) a ordem fica, e sai quando ele respirar (ou quando couber)
    como = '' if curta else f"escreva `{f['nome']}: ORDEM`; "; return f"ORDENS DE AGORA, {f['nome']} ({como}sem ordem nova, {segue}{uma}):"


def _vive(o, base):
    """de 0 a 1, o quanto esta saída o tira vivo daqui: a fuga, a chance dela (e, se falhar, o que costuma acontecer com quem fica); as outras, não cair nesta volta nem na outra; render-se, por último"""
    c = o.get('conta'); p = o.get('par', o.get('chance'))
    if p is not None: return p + (1 - p) * (1 - base) ** 2 / 2 - (1e-6 if 'par' in o else 0)      # (fugir e fugir largando vão juntas: comparam-se as duas)
    return ((1 - c['cai'] / c['n']) ** 2 if c else 0) + 0.001 * o.get('nota', 0)


def no_aperto(f, ops):
    """ele está no aperto? Com menos de 40% do PV, ou se até na melhor das ordens de luta a conta o põe no chão muitas vezes"""
    cs = [o['conta'] for o in ops if o.get('conta') and not o.get('saida')]; return aperto(f) or bool(cs) and not cs[0]['duelo'] and min(c['cai'] / c['n'] for c in cs) >= TL.APERTO_CAI      # (num duelo ninguém morre: largar é perder, e não é saída)


def arruma(S, f, ops):
    """(as saídas, as outras), cada lista já na ordem da tela. As três que mais rendem primeiro, e que sejam escolha (pesam diferente entre si, e nenhuma perde em tudo para outra); depois as outras, da melhor para a pior; recuar e fugir no fim. No aperto, as saídas
    vêm antes de tudo, a mais segura primeiro: fugir, recuar, o aliado que cobre, render-se, e o que devolve vida ou a poupa (que não se conhece pelo nome: é a ordem que o ensaio mostrou que a devolve, ou que faz
    ele levar menos sem ferir)"""
    ap = no_aperto(f, ops); vivas = [o for o in ops if o['pode'] and o['ordem'] and (ap or not o.get('so_aperto'))]; n = max((o['conta']['n'] for o in vivas if o.get('conta')), default=0); nota = lambda o: ((o.get('conta') or {}).get('n', 0) < n, -o.get('nota', -9)); base = next((o['conta'] for o in vivas if o['k'] == 'atacar' and o.get('conta')), None); saidas = []
    if ap:
        poupa = lambda c, k, x: (base[k] / base['n'] - c[k] / c['n']) * x >= TL.SALVA * f['pvmax']; salva = lambda c: base and c and (poupa(c, 'cura', -1) or poupa(c, 'leva', 1) and c['tira'] / c['n'] < base['tira'] / base['n'] / 2); cai = base['cai'] / base['n'] if base else 0.5
        saidas = sorted((o for o in vivas if o.get('saida') or salva(o.get('conta'))), key=lambda o: -_vive(o, cai))
    resto = sorted((o for o in vivas if not any(o is x for x in saidas) and not o.get('saida')), key=nota); fim = [o for o in vivas if o.get('saida') and not saidas]; tres = []
    for o in resto:
        if len(tres) < TL.MINIMO and o.get('conta') and all(difere(o, x) and not _perde(o, x) for x in tres): tres.append(o)
    return saidas, tres + [o for o in resto if not any(o is x for x in tres)] + fim


def _bloco(S, f, X, reparte):
    """o que a tela tem deste comandado, sem cortar: o cabeçalho, as ordens arrumadas, as que não podem, as que valem sozinhas"""
    A = _ag(); HB = _hb(); L = _lt(); ops = conta(S, f, opcoes(S, f), X, reparte=reparte); w = L.arma_de(S, f); saidas, outras = arruma(S, f, ops)
    soz = [A._nm(HB.nome(k)) for k in (f.get('hab') or {}) if k in A.SOZINHAS and HB.arma_ok(S, f, k, w) and (f.get('feiticos') or HB.H.HABILIDADES[k]['campo'] != 'lançar')] if S.get('hab') else []
    prontas = [o for o in ops if o.get('pronta') and o['pode'] and o['faz']]; soz += [_corta(o['faz'].split(':')[0], 70) for o in prontas if not o['faz'].startswith('`') and not o.get('fixa')]
    return dict(f=f, cab=cabeca(S, f, ops), curto=cabeca(S, f, ops, True), saidas=saidas, ops=saidas + outras, forma=[_corta(o['faz'], 60) for o in prontas if o['faz'].startswith('`') and not o.get('fixa')], fixa=[o['faz'] for o in prontas if o.get('fixa')], soz=soz, max=max(TL.MINIMO, TL.LINHAS // reparte),
                nao=[f"{o['nome'] or '`' + o['ordem'] + '`'}, {_corta(o['porque'] or 'a luta não deixa', 60)}" for o in ops if not o['pode'] and not o.get('so_aperto')])


def _agiu(S, f):
    """"você já agiu nesta rodada", quando é o caso, e quem ainda age antes de a ordem valer"""
    L = _lt()
    if not S['fila'] or f['nome'] in S['fila'] or S['r'] < 1: return ''
    antes = [x for x in S['fila'] if (L.por_nome(S, x) or {}).get('estado') == 'pe' and L.por_nome(S, x)['lado'] == 'B']
    return f"  ({f['nome']} já agiu nesta rodada: a ordem vale na próxima" + (f"; antes dela ainda age{'m' if len(antes) > 1 else ''} {_junta(antes)}" if antes else '') + ')'


def _sem_folego(nao):
    """(variedade) as que só esperam fôlego, juntas: o fôlego que ele tem se diz uma vez"""
    tem = None; juntas = []; resto = []
    for x in nao:
        m = re.search(r'^(.+?), .*?(\d+) de fôlego \(.*?tem (\d+)\)', x)
        if m: juntas.append(f'{m[1]} ({m[2]})'); tem = m[3]
        else: resto.append(x)
    return [f"falta fôlego (tem {tem}): {', '.join(juntas)}"] + resto if len(juntas) > 1 else nao


def _desenha(S, blocos, ler, n, m, avisa=True, passa=0):
    """a tela com o texto do que a ordem faz em n letras e m linhas de ordem por comandado (`avisa`: com o "não agora" e o "valem sozinhas"). `passa`: os bytes que ainda sobram com tudo encolhido: a linha
    "também" perde as ordens que menos rendem (as saídas, nunca) e diz quantas"""
    L = _lt(); out = [ler if n >= 0 else ler.replace(' (se nada mudar)', '')] if ler else []; com_outros = len(L.de_pe(S, 'A')) > 1
    if S['r'] == 0: out.append(f"(tira e leva: a média de {'duas rodadas (o Olho de Luta)' if any(_voltas(S, b['f']) > 1 for b in blocos) else 'uma rodada'}, a sua vez e a deles, sem o que eles ainda não mostraram)")
    for b in blocos:
        q = min(m, b['max']); s = min(len(b['saidas']), q - (1 if q < 5 else 2)); outras = b['ops'][len(b['saidas']):]; s = min(len(b['saidas']), max(s, q - len(outras)))      # no aperto, as saídas não tomam a tela inteira: sobra lugar para lutar
        mostra = b['saidas'][:s] + outras[:q - s]; resto = b['saidas'][s:] + outras[q - s:]; out.append(b['cab'] if n > 0 else b['curto']); ag = _agiu(S, b['f'])
        if ag: out.append(ag)
        quem = _voce(S, b['f']); cs = [None] + [diz_conta(o, com_outros, quem) for o in mostra]; out += [_linha(o, n, com_outros, quem, c, _nova(S)) for o, c in zip(mostra, cs)]
        tambem = [(f"`{o['ordem']}`" + (f" e `{o['com']}`" if o.get('junto') else ' (junto do feitiço)' if o.get('com') else '') + (f" ({pct(o['chance'])})" if o.get('chance') is not None else f" ({o['curto']})" if o.get('curto') and n > 0 else '') + (f" (custa {o['perde']})" if o.get('perde') else ''), bool(o.get('saida'))) for o in resto if not o.get('ruim')] + [(x, False) for x in b['forma']] + [(f"`{o['ordem']}`" + (f" (custa {o['perde']})" if o.get('perde') else ''), None) for o in resto if o.get('ruim')]; tam = lambda: len(' · '.join(x for x, _ in tambem).encode()); cabe = tam() - passa // len(blocos) - 12; foram = 0      # (variedade) o efeito de chamar que não coube diz, na abertura, o que faz e quanto custa (`curto`); a voz que não gasta ação traz a ordem que vai junto dela
        while passa and tam() > cabe and not all(s for _, s in tambem): tambem.pop(max(i for i, (_, s) in enumerate(tambem) if not s)); foram += 1
        ruins = [x for x, s in tambem if s is None]; tambem = [x for x, s in tambem if s is not None]      # (variedade) o que serve, mas agora custa mais do que rende, vai à parte
        if tambem or foram: out.append('  também: ' + ' · '.join(tambem + [f'e mais {foram}'] * bool(foram)))
        if ruins: out.append('  agora não pagam o que custam: ' + ' · '.join(ruins))      # (variedade)
        out += ['  ' + x for x in b['fixa']]      # (variedade) a linha que não se corta
        if b['nao'] and avisa: out.append('  não agora: ' + _corta(' · '.join(_sem_folego(b['nao']) if _nova(S) else b['nao']), TL.SOZINHAS_BYTES))
        if b['soz'] and avisa: out.append('  valem sozinhas: ' + _corta(' · '.join(b['soz']), TL.SOZINHAS_BYTES))
    if n > 0 and any(not a.get('controla') and a['papel'] != 'guarda' for a in L.de_pe(S, 'A')): out.append('  os outros: `grupo: atacar` · `grupo: segurar` · `grupo: recuar`')
    return out


def _cabe(S, blocos, ler, gasto):
    """a tela que cabe no que sobra dos bytes do celular (`gasto`: o que o registro e o quadro já tomaram): o texto encolhe, depois as linhas, até caber, e nunca ficam menos de três ordens; a que não coube vai na
    linha "também" com a ordem exata. As ordens só saem dessa linha se é isso que faz a tela caber"""
    tam = lambda x: len('\n'.join(x).encode()); out = []
    for n, menos, avisa in TL.TEXTO:                         # encolhe primeiro o texto, e só depois tira linhas
        for m in range(TL.LINHAS, menos - 1, -1):
            out = _desenha(S, blocos, ler, n, m, avisa)
            if gasto + tam(out) <= TL.TELA: return out
    curto = _desenha(S, blocos, ler, n, m, avisa, gasto + tam(out) - TL.TELA)
    return curto if gasto + tam(curto) <= TL.TELA else out


def _monta(S, ja=()):
    """a tela inteira: o registro do que houve e o quadro (que já estão escritos), e embaixo o que eles vão fazer e as ordens de cada um que o jogador comanda"""
    meus = _meus(S)
    if not meus or S.get('fim'): return []
    X = esquece(S); ler = le(S, X); blocos = [_bloco(S, f, X, len(meus)) for f in meus]; blocos = [b for b in blocos if b['ops'] or b['nao'] or b['soz']]
    return _cabe(S, blocos, ler, len(('\n'.join(list(S.get('log') or []) + list(ja))).encode()) + TL.RODAPE + 3 + S.get('cabecalho', 0))      # (3: as linhas em branco entre o registro, o quadro e isto)


def enxuga(log, S=None):
    """(o ato.luta_roda chama) o registro que já passa de TL.REGISTRO bytes: os golpes seguidos do mesmo no mesmo, que erram contra o mesmo número, numa linha só (os dados, todos escritos). Numa luta de muita gente
    eles enchiam a tela, e as ordens é que encolhiam"""
    if len('\n'.join(log).encode()) <= TL.REGISTRO: return log
    if S and _nova(S):      # (variedade) a linha que se repete igual, logo em seguida, sai uma vez, com a conta; e o nome da rodada, em curto
        if len('\n'.join(log).encode()) > 1.7 * TL.REGISTRO: log = [l for l in log if not re.fullmatch(r'  .+ avança \(\d+ casas?\)', l)]      # muitas rodadas numa parada só: quem só andou já está, com a casa, no quadro
        sai = []
        for l in log:
            if sai and sai[-1][0] == l and l.startswith('  '): sai[-1][1] += 1
            else: sai.append([l, 1])
        log = [re.sub(r'^— (RODADA \d+) —$', r'\1', l) + (f' (×{n})' if n > 1 else '') for l, n in sai]
    out = []; era = None; ds = []
    def poe():
        if era: a, c = era; out.append(f"{a}: {ds[0]} contra {c}, erra" if len(ds) == 1 else f"{a} e erra as {len(ds)}: {' · '.join(ds)} contra {c}")
    for l in log:
        m = re.match(r'^(  .+? (?:golpeia|atira em) .+?): ([−\d,]+) contra ([−\d,]+), erra$', l); q = m and (m[1], m[3])
        if q and q == era: ds.append(m[2]); continue
        poe(); era = q or None; ds = [m[2]] if m else []
        if not m: out.append(l)
    poe(); return out


ERROS = []      # (variedade) os erros que `linhas` engoliu neste processo


def linhas(S, ja=()):
    """(o luta.situacao chama) o que o quadro ganha embaixo do PAROU PORQUE. A leitura nunca para a luta: se alguma coisa nela der erro, sai a tabela seca de sempre (agora.linhas)"""
    if S.get('duelo') and (q_ := __import__('duelo').agora(S)): return q_      # (a junção; a equipe, duelo) o duelo parado só tem duas ordens: `parar` e `seguir`
    if not LIGADA: return _ag().linhas(S)
    try: return _monta(S, ja)
    except (Exception, SystemExit) as e: ERROS.append(repr(e)[:160]); del ERROS[:-50]; return _ag().linhas(S)      # (variedade) a tela seca salva a luta, mas o erro se guarda: a prova pede zero


def inteira(S, nome=None):
    """a tabela inteira, sem a medida do celular: todas as ordens com a conta, e o texto todo (o comando `python3 leitura.py LUTA.json [Nome]`)"""
    X = esquece(S); out = [le(S, X)]
    for f in _meus(S):
        if nome and f['nome'].lower() != nome.lower(): continue
        ops = conta(S, f, opcoes(S, f), X, todas=True); a, b = arruma(S, f, ops); out.append(cabeca(S, f, ops)); out += [_linha(o, 400, len(_lt().de_pe(S, 'A')) > 1, _voce(S, f)) for o in a + b]
        out += ['  ' + o['faz'] for o in ops if o.get('pronta') and o['pode']] + [f"  não agora: {o['nome'] or '`' + o['ordem'] + '`'}, {o['porque'] or 'a luta não deixa'}" for o in ops if not o['pode']]
    return '\n'.join(x for x in out if x)


if __name__ == '__main__':
    import estado
    a = sys.argv[1:]
    if not a: print(__doc__); sys.exit()
    arq = next((x for x in (a[0], estado.arq_abre(a[0]), os.path.join(estado.pasta(), 'lutas', a[0])) if os.path.exists(x)), None) or sys.exit(f'não há a luta "{a[0]}"')
    if os.path.exists(os.path.join(estado.pasta(), 'relogio.json')): estado.carrega()      # as tranças e os feitiços que este mundo inventou entram no catálogo (a luta gravada só traz a chave deles)
    S_ = json.load(open(arq, encoding='utf-8')); print('esta luta já acabou.' if S_.get('fim') else inteira(S_, a[1] if len(a) > 1 else None))
