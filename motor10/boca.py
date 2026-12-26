"""boca.py — MOTOR 10, A ETAPA DA VARIEDADE, área 14: A NOTÍCIA QUE MUDA DE BOCA. As bocas e as frases estão no tabelas_boca.py; a regra, em projeto/etapa_variedade/regras/14_boca.md.

O texto gravado da notícia não muda nunca. O que muda é o que se OUVE num lugar: quem conta (uma pessoa viva dali) e o que a boca dela troca, conforme as estradas que a notícia andou.
Nada rola dado na leitura: a escolha é o crc de `nid|lid`; a boca que o personagem já ouviu fica gravada (`mundo.oculto['boca/NID'] = {LUGAR: [quem, boca, lado, alvo, jeito, a frase]}`).

  fato(n, E=None) → {'m','quem','o_que','onde','peca','de','n',...} ou None      (alma reexporta: alma.fato)
  virada(E)       uma vez por dia, dentro da alma.virada: a boca ouvida se grava, as versões andam, o boato do inimigo acha a notícia dele, a faxina
  COMANDOS        {'bocas': (fn(E, eu, args) → texto, 'uso'), 'versao': (...)}: a fn aplica no estado (e gasta o bloco), a CLI grava
  confirma_ef(E, nid)                    a notícia fica certa (o favor `memoria_certa`)
  versao_ef(E, nid, k, de, quem=None, bardo=None)      a versão solta: k = maior | outro | culpa | calo; com `bardo` (o favor `minha_versao`), sem teste por 4 lugares. sys.exit se não cabe
  planta_ef(E, nid, de, frase, boca=None) · cala_ef(E, boca, dias)      para a 12: a frase que casa ou reino põe na notícia; a boca que fica sem assunto
  boato_ef(E, de, sobre)                 o boato do inimigo (gente._inimigo_age chama)
  enxuga(E, lid, ch) (noticias.mesa) · conto(E, pid, rs) (gente._q_conta)
Pontos que este módulo pendura sozinho: noticia.diz e missao.trama ('boca', pid)."""
import functools, re, sys, zlib
import ganchos as G
import tabelas_boca as B
import tabelas_mundo as M

_DE = {'no': 'do', 'na': 'da', 'nos': 'dos', 'nas': 'das', 'em': 'de'}; _EM = {v: k for k, v in _DE.items()}
_NOME = r"[A-ZÁÉÍÓÚÂÊÔÃÕÇ][^,:]*"
_NA = r'(?:nos|nas|no|na|em)'
FATO_RE = (
    ('fera', re.compile(rf'^(?P<quem>.+?) matou a sós (?P<o_que>uma? .+?) (?P<onde>{_NA} .+?)(?:, com (?P<peca>.+) (?P<uso>na mão|no braço|no corpo|no pescoço))?$')),
    ('missao', re.compile(r'^(?P<quem>.+?) cumpriu a missão (?P<do_lugar>(?:de|do|da|dos|das) .+?): (?P<o_que>.+?)(?:, com (?P<peca>.+) (?P<uso>na mão|no braço|no corpo|no pescoço))?$')),
    ('morte', re.compile(r'^(?P<quem>.+?) morreu(?P<como>.*)$')),
    ('frente', None),
    ('historia', re.compile(r'^(?P<quem>.+?) conta da história: no ano (?P<ano>\d+), (?P<o_que>.+)$')),
    ('laco', None), ('crime', None),
    ('obra', re.compile(r'^Nasce uma peça (?P<cat>.+?): (?P<peca>.+), de (?P<de>.+)$')),
)
_LACO = (('casa', re.compile(r'^(?P<quem>.+?) e (?P<com>.+?) se casam: há festa$')), ('largou', re.compile(r'^(?P<quem>.+?) deixou (?P<com>.+?) e foi embora$')),
         ('traiu', re.compile(r'^(?P<quem>.+?) traiu (?P<com>.+?)(?P<levou> e levou \d+ de prata)? e foi embora$')))
_BANDO = re.compile(rf'^salteadores sangraram (?P<o_que>.+?) (?P<onde>{_NA} .+?): a arma era (?P<peca>.+)$')


# ---------- as miudezas ----------
def _oc(E): return E['mundo'].get('oculto') or {}
def _crc(*a): return zlib.crc32('|'.join(map(str, a)).encode())
def _cap(t): return t[:1].upper() + t[1:]
def _um(L, i): return L[i % len(L)]
def _troca1(t, mapa): a, _, r = t.partition(' '); return f'{mapa[a]} {r}' if a in mapa else t
def _vivo(E, k): return isinstance(E['gente'].get(k), dict) and E['gente'][k].get('estado') == 'vivo'
def _dela(p): return __import__('gente')._dela(p)
def _o(E, k): return 'a' if k in E['gente'] and _dela(E['gente'][k]) else 'o'
def _nm(E, k): return E['gente'][k]['nome'] if isinstance(k, str) and isinstance(E['gente'].get(k), dict) else k


def _id(E, nome):
    """quem é o nome do texto da notícia: o id do vivo (ou do único) que se chama assim; None se não dá para saber"""
    if not nome: return None
    ks = [k for k, p in E['gente'].items() if isinstance(p, dict) and p.get('nome') == nome]; vs = [k for k in ks if _vivo(E, k)]
    return vs[0] if len(vs) == 1 else ks[0] if len(ks) == 1 else None


def _baixa(E, t):
    """a frase no meio de outra: o nome de gente ou de lugar não se abaixa"""
    w = re.split(r'[ ,:]', t, maxsplit=1)[0]
    return t if any(str(x.get('nome') or '').split(' ', 1)[0] == w for c in ('gente', 'lugares') for x in E[c].values() if isinstance(x, dict)) else t[:1].lower() + t[1:]


_BICHOS = {}
def _bichos():
    """{nome da espécie: (plural, artigo)}; refaz só quando entra espécie nova"""
    import estado, tabelas_bichos as TB, tabelas_criaturas as TC
    L = list(TB.ESPECIES) + list(getattr(TC, 'ESPECIES', None) or {}); out = _BICHOS.get(len(L))
    if out: return out
    out = _BICHOS[len(L)] = {}
    for k in L:
        s = estado.especie(k) or {}; nm = s.get('nome') or k; out[nm] = (s.get('plural') or nm + 's', s.get('artigo') or 'o')
    return out


# ---------- o fato ----------
def fato(n, E=None):
    """o fato de uma notícia, em campos: o que `noticias.nova(..., f=)` gravou e o que o texto diz por molde (FATO_RE). None: o texto não casa com nada, e sai como hoje.
    quem/com/de são nomes; quem_id/com_id/de_id, os ids que se sabe (com E, os do texto também)"""
    t = n.get('texto') or ''; tags = n.get('tags') or []; f = n.get('f') if isinstance(n.get('f'), dict) else {}; F = None
    for m, rx in FATO_RE:
        if 'história' in tags and m != 'historia': continue
        if m in ('frente', 'laco', 'crime'):
            if {'frente': 'frente', 'laco': 'laço', 'crime': 'crime'}[m] not in tags: continue
            F = dict(m=m, o_que=t)
            if m == 'laco':
                for k, r in _LACO:
                    if (x := r.match(t)): F = dict(m=m, k=k, **{a: b for a, b in x.groupdict().items() if b}); break
            elif m == 'crime' and (x := _BANDO.match(t)): F = dict(m=m, k='bando', quem='salteadores', **x.groupdict())
            break
        if (x := rx.match(t)): F = dict(m=m, **{a: b for a, b in x.groupdict().items() if b}); break
    if f.get('m') == 'segredo': F = dict(m='segredo', o_que=t)
    elif F is None: return None
    if F['m'] == 'morte' and ', ' in F['quem']: F['quem'], F['aposto'] = F['quem'].split(', ', 1)
    if F.get('peca') and not F.get('de'):
        x = re.search(r'da mão de (.+?)\)$', F['peca']) or re.search(rf'.* de ({_NOME})$', F['peca'])
        if x: F['de'] = x[1]
    for c in ('quem', 'com', 'de'):
        if f.get(c): F[c + '_id'] = f[c]; F[c] = F.get(c) or (_nm(E, f[c]) if E else f[c])
        elif E and F.get(c) and (i := _id(E, F[c])): F[c + '_id'] = i
    for c in ('k', 'cat', 'peca_id', 'mandou'):
        if f.get(c) is not None: F.setdefault(c, f[c])
    if isinstance(f.get('peca'), str): F['peca_id'] = f['peca']      # na notícia, `peca` do f é o id do item
    x = re.search(r'\d+', F.get('o_que') or '') if F['m'] == 'missao' else None
    F['n'] = int(x[0]) if x else 1; F['dia'] = n.get('dia'); F['lugar'] = n.get('onde')
    if not F.get('onde') and F.get('do_lugar'): F['onde'] = _troca1(F['do_lugar'], _EM)
    return F


def _peca(E, F):
    """o item da notícia, se dá para achar: o do f, ou a arma em uso de quem fez, da mão de quem o texto diz"""
    I = E['itens']['itens']
    if F.get('peca_id') in I: return I[F['peca_id']]
    if F.get('de_id') and F.get('quem_id'): return next((it for it in I.values() if it.get('dono') == F['quem_id'] and it.get('uso') and it.get('feito_por') == F['de_id']), None)


# ---------- quem conta ----------
def _ali(E, lid):
    """a gente com nome que mora no lugar, tem boca e está ali; os da estrada e os rivais só se não há mais ninguém"""
    import estado
    L = [k for k, p in E['gente'].items() if isinstance(p, dict) and p.get('estado') == 'vivo' and p.get('lugar') == lid and not p.get('jogador') and p.get('papel') in B.DE_PAPEL and not estado.fora(E, k)]
    return [k for k in L if not E['gente'][k].get('rival')] or L


def _lado(E, k, q):
    """'amigo', 'magoado' ou None: o que k tem com q (o laço; a farpa e o rancor, se q é o personagem; a pior opinião, com os outros)"""
    import gente
    p = E['gente'][k]; laco = (p.get('lacos') or {}).get(q) or (E['gente'][q].get('lacos') or {}).get(k)
    if E['gente'][q].get('jogador'):
        v = (p.get('marca') or {}).get('vinculo') or {}; d, mg = gente.degrau(E, k, q)
        if (v.get('de') == q and v.get('farpas')) or mg or d == 'inimigo': return 'magoado'
        if d in ('amigo', 'amigo do peito'): return 'amigo'
    if laco in ('inimigo', 'rival') or gente.opiniao(E, k, q)[0] <= -3: return 'magoado'
    return 'amigo' if laco else None


def _quem_conta(E, lid, F, nid, ali, boca=None):
    """(quem, boca, lado, alvo): primeiro quem tem laço ou mágoa com o citado; depois, por crc, uma boca que exista ali e uma pessoa dela. None se ninguém ali tem boca"""
    cit = [F[c] for c in ('quem_id', 'com_id', 'de_id') if F.get(c) in E['gente']]; hoje = E['relogio']['dia']; cala = _oc(E)
    if F['m'] == 'historia' and F.get('quem_id') in ali: k = F['quem_id']; return k, B.DE_PAPEL[E['gente'][k]['papel']], None, None
    L = [k for k in ali if k not in (F.get('quem_id'), F.get('com_id'))]; peso = lambda k: _crc(nid, lid, k)
    L = [k for k in L if (cala.get('boca/cala/' + B.DE_PAPEL[E['gente'][k]['papel']]) or 0) < hoje] or L
    if not L: return None
    if boca and (x := [k for k in L if B.DE_PAPEL[E['gente'][k]['papel']] == boca]): return min(x, key=peso), boca, None, None
    for q in cit:
        if F['m'] == 'historia': break
        x = [(k, s) for k in L if (s := _lado(E, k, q))]
        if x: k, s = min(x, key=lambda y: peso(y[0])); return k, B.DE_PAPEL[E['gente'][k]['papel']], s, q
    b = min({B.DE_PAPEL[E['gente'][k]['papel']] for k in L}, key=lambda t: _crc(nid, lid, t))
    return min((k for k in L if B.DE_PAPEL[E['gente'][k]['papel']] == b), key=peso), b, None, None


# ---------- o que a boca diz ----------
def _parente(E, k, vivo=True):
    """um parente de k, sempre o mesmo: (id, o laço dele)"""
    L = sorted((x, t) for x, t in ((E['gente'].get(k) or {}).get('lacos') or {}).items() if t in ('pai', 'mãe', 'filho', 'irmão', 'cônjuge', 'parente') and isinstance(E['gente'].get(x), dict) and (not vivo or _vivo(E, x)))
    return min(L, key=lambda x: _crc(k, x[0])) if L else None


def _dobra(o_que, m, bichos):
    """o balcão: o número dobra. O texto novo, ou o mesmo se não há número a dobrar"""
    x = re.match(r'(uma?) (.+)$', o_que)
    if m == 'fera' and x: pl, a = bichos.get(x[2], (x[2] + 's', 'a' if x[1] == 'uma' else 'o')); return f"{'duas' if a == 'a' else 'dois'} {pl}"
    x = re.search(r'\b(\d+) (\S+)', o_que)
    if m != 'missao' or not x: return o_que
    w = bichos[x[2]][0] if x[1] == '1' and x[2] in bichos else x[2]
    return o_que[:x.start()] + f'{2 * int(x[1])} {w}' + o_que[x.end():]


def _do_personagem(E, k):
    import estado
    eu = estado.eu(E); return bool(eu and k and k != eu and ((E['gente'][eu].get('lacos') or {}).get(k) or ((E['gente'].get(k) or {}).get('lacos') or {}).get(eu)))


def _caso(E, F, i):
    """um caso antigo da crônica do mesmo lugar, curto: (ano, texto) ou None"""
    lid = next((k for k, l in E['lugares'].items() if isinstance(l, dict) and l.get('nome') and (F.get('onde') or '').endswith(l['nome'])), None)
    C = [x for x in E['mundo'].get('cronica') or [] if len(x['texto']) <= 60 and (lid is None or x.get('onde') == lid) and str(x['ano']) != F.get('ano')] if lid else []
    return (C[i % len(C)]['ano'], _baixa(E, C[i % len(C)]['texto'].rstrip('.'))) if C else None


def monta(E, F, b, grau, k, lado, alvo, v, nid, lid, certa=(), V=None, bichos=None):
    """a frase de uma boca, sem o rótulo: (texto, o que ela DIZ campo por campo, os campos e enfeites errados). grau: 0 onde nasceu, 1 a uma ou duas estradas, 2 mais longe. Pura"""
    import tabelas as T
    m = F['m']; D = {c: x for c, x in F.items() if c in B.CAMPO and x is not None}; erra = set(); fim = []; bichos = bichos or _bichos(); certa = set(certa); vb, i, j = v % 3, v // 3, v // 12
    onde = F.get('onde') or ''; it = _peca(E, F) if F.get('peca') else None; longe = grau >= 2; q = F.get('quem_id'); morto_meu = m == 'morte' and _do_personagem(E, q); molde = None; b1 = B.BOCAS[b]
    def troca(c, x):
        if c in certa or c not in D or D[c] == x: return False
        D[c] = x; erra.add(c); return True
    def cala(c):
        if c in certa: return False
        D.pop(c, None); erra.add('cala'); return True
    if V and V['k'] != 'planta':                             # a versão solta anda por cima da boca
        a = _nm(E, V.get('quem')); grau = 0
        if V['k'] == 'maior': x = _dobra(D['o_que'], m, bichos) if D.get('o_que') else None; x and troca('o_que', x); fim.append(_um(B.MAIOR, i)); erra.add('maior')
        elif V['k'] == 'outro' and 'quem' in D: D['quem'] = a; erra.add('quem')
        elif V['k'] == 'culpa': fim.append(_um(B.CULPA, i).format(alvo=a)); erra.add('culpa')
    elif certa: grau = 0
    # ---- a 1ª troca
    if grau >= 1 and m == 'morte':                           # quem morreu só se troca por parente, de longe; e nunca quando é laço do personagem
        if longe and morto_meu: molde = B.MORTE_DA_CASA if E['gente'][q].get('casa') in (E['mundo'].get('casas') or {}) else B.MORTE_DE_LA; [D.pop(c, None) for c in ('quem', 'como')]
        elif longe and (b in ('velho', 'menino') or i % 2) and (x := _parente(E, q, vivo=False)): troca('quem', _nm(E, x[0]))
        if b == 'menino': cala('como')
    elif grau >= 1:
        if b in B.SEM_NOME and D.get('quem') and m not in ('historia', 'crime'): cala('quem')
        elif b == 'velho' and D.get('quem') and m not in ('historia', 'crime') and q:
            x = next((y for y in E['gente'][q].get('pais') or [] if y in E['gente']), None); troca('quem', f"{'a mãe' if x and _dela(E['gente'][x]) else 'o pai'} de {F['quem']}" if i % 2 else f"o avô de {F['quem']}")
        elif b == 'salao' and D.get('quem') and m not in ('historia', 'crime'): troca('quem', 'gente ' + ('minha' if i % 2 else 'desta casa'))
        elif b == 'balcao' and D.get('o_que'): troca('o_que', _dobra(D['o_que'], m, bichos))
        elif b == 'bancada' and m in ('fera', 'missao') and F.get('peca') and F.get('de'): cala('quem') and cala('o_que'); molde = None if 'quem' in D else B.SO_A_PECA
    ch = f'{m} {F["k"]}' if f'{m} {F.get("k")}' in B.FATOS else m; tem = lambda T: T[b].get(ch) or T[b].get(m) or T[b]['*']
    pool1 = [(x, 'enfeite') for x in tem(B.MUDA1)] if grau else []
    if grau and b == 'altar' and m == 'morte' and (x := _parente(E, q)): pool1 = pool1[:1] + [(y, None) for y in B.FICOU]; D['ficou'] = _nm(E, x[0])
    if grau and b in ('salao', 'menino') and F.get('mandou'): pool1 = [(y, None) for y in B.DETALHE['mandou']] + pool1[:1]
    if grau and b == 'menino' and m != 'historia':
        ds = None
        if it: ds = 'gasta' if it.get('dur') and it['dur'][0] < 0.6 * it['dur'][1] else 'risco' if it.get('efeitos') else 'nova' if it.get('dur') and it['dur'][0] == it['dur'][1] else None
        pool1 = [(y, None) for y in B.DETALHE[ds or 'dia']] + ([] if ds else pool1); D.setdefault('dia', F['dia'])
    if m == 'historia': D.pop('dia', None)
    elif grau and b == 'carga': D.setdefault('dia', F['dia'])
    elif not (grau and b == 'menino'): D.pop('dia', None)
    # ---- o tom, o laço e a mágoa
    if lado and grau < 2 and not (V and fim) and not (grau and b in ('menino', 'bancada')):
        cl = 'peca' if alvo == F.get('de_id') and alvo != q else B.CLASSE.get(m, 'outro'); pool0 = (B.AMIGO if lado == 'amigo' else B.MAGOA)[cl]
        if grau and lado == 'magoado': erra.add('culpa')
        fim.append(_um(pool0, i).format(alvo=_nm(E, alvo)))
    elif not grau and not fim: fim.append(_um(B.TOM[b].get(ch) or B.TOM[b][m], i))
    elif grau and pool1 and not (longe and erra & {'quem', 'o_que', 'cala'}):      # de longe, quem já trocou o fato só junta a 2ª troca: a frase não cresce
        x, e = _um(pool1, i); fim.append(x)
        if e and b in ('balcao', 'quartel', 'altar', 'beco'): erra.add('motivo')
    if grau >= 2:
        x = _um(tem(B.MUDA2), j); erra.add('troca2'); fim[:] = [x] if m == 'historia' else fim + [x]      # a história velha leva uma só
        if b == 'velho' and not _caso(E, F, j): fim[-1] = _um(B.CASO_SEM, j)
    # ---- a frase
    T3 = molde or (B.HISTORIA_EU if m == 'historia' and (k == q or longe) else B.FATOS[ch])
    if longe and not molde and ch not in ('fera', 'missao', 'morte', 'laco casa', 'laco largou', 'laco traiu', 'obra'): vb = 0
    if grau == 1 and m == 'frente' and vb == 1: vb = 2       # de longe ninguém viu
    nome = D.get('quem'); de_id = F.get('de_id'); como = D.get('como') or ''; cs = _caso(E, F, j) or ('', '')
    casa = (E['mundo'].get('casas') or {}).get((E['gente'].get(q) or {}).get('casa')) if q else None; cn = (casa or {}).get('nome') or ''; a1, _, p1 = (F.get('peca') or 'a peça').partition(' ')
    nome = nome if nome else _um(B.SEM_NOME.get(b, B.SEM_NOME['roca']), i)
    txt = lambda t: t.format(quem=nome, com=F.get('com') or '', o_que=D.get('o_que') or 'o que foi pedido', o_que_b=_baixa(E, D.get('o_que') or ''), onde=onde, onde_m=_cap(onde), do_onde=_troca1(onde, _DE), do_lugar=F.get('do_lugar') or '', no_lugar=onde,
        com_peca=f", com {F['peca']} {F.get('uso') or 'na mão'}" if F.get('peca') and 'peca' in D else '', peca=F.get('peca') or '', de=F.get('de') or '', como=como, como2=(': foi' + como if re.match(r' (n?um|n?uma|no|na|em|nos|nas|de)\b', como) else como),
        ano=F.get('ano') or '', levou=F.get('levou') or '', da_casa=(_troca1(cn, {'os': 'dos', 'as': 'das', 'o': 'do', 'a': 'da'}) if cn.split(' ')[0] in ('os', 'as', 'o', 'a') else 'de ' + (cn or 'lá')), alvo=_nm(E, alvo) if alvo else '', lugar=(E['lugares'].get(F.get('lugar')) or {}).get('nome') or 'longe',
        ele='ela' if _o(E, q) == 'a' else 'ele', o=_o(E, q), eu_o=_o(E, k), bo='a' if (F.get('o_que') or '').startswith('uma ') else 'o', bs='', dia=F['dia'], dia7=F['dia'] + (7 if j % 2 else -7), din=5 * (3 + _crc(nid, b) % 12), test=ctx_test() if '{test}' in t else '', parente=D.get('ficou') or '',
        cat1=cat1, a=a1, peca1=p1.rsplit(' de ', 1)[0] if F.get('de') else p1, mandou=F.get('mandou') or '', ano2=cs[0], caso=cs[1])
    def ctx_test():
        L = sorted(x for x, p in E['gente'].items() if isinstance(p, dict) and p.get('estado') == 'vivo' and p.get('papel') and not p.get('jogador') and p.get('lugar') == lid and x not in (k, q, F.get('com_id')))
        return _nm(E, L[_crc(nid, lid, 'viu') % len(L)]) if L else 'o cego da porta'
    c = it.get('cat') if it else T.CATS.index(F['cat']) if F.get('cat') in T.CATS else 1; cat1 = re.sub('o$', 'a', T.CATS[min(len(T.CATS) - 1, (c or 0) + 1)])
    s = txt(T3[vb])
    if m == 'fera' and 'o_que' in erra: s = s.replace(' morto ', ' mortos ').replace(' morta ', ' mortas ')
    beco = b == 'beco' and grau >= 1
    if longe and not s.startswith('dizem'): s = 'dizem que ' + _baixa(E, s)
    if beco: s = B.BECO_ABRE + _baixa(E, s)
    s = _cap(s)
    for x in fim[:2]:
        x = txt(x)
        if beco and x.startswith('mas '): x = 'e ' + x[4:]
        s = s.rstrip('.') + (', ' + x if x.startswith(('e ', 'mas ')) else ('' if s.endswith('?') else '.') + ' ' + _cap(x))
    return s, D, erra


# ---------- o plano do lugar ----------
def _grau(s): return 0 if s < B.SALTO_1 else 1 if s < B.SALTO_2 else 2


def _versao(E, nid, lid, s=0):
    """a versão que vale neste lugar: a que alguém soltou, não caiu, e só aonde a notícia chegou depois dela (a da 12 vale em todo lugar)"""
    V = _oc(E).get('versao/' + str(nid))
    if not V or V.get('caiu') or V['k'] == 'calo' or (V['k'] != 'planta' and lid in V.get('ja', ())): return None
    return V


def _ditas(E): return {r[5] for k, x in _oc(E).items() if k.startswith('boca/n') for r in x.values()}


def _uma(E, nid, lid, n, s, ali, bichos, usadas=None):
    """[quem, boca, lado, alvo, jeito, a frase] desta notícia neste lugar, a mesma com o rótulo, e o que ela erra. O que ele já ouviu fica como ouviu; senão, o primeiro jeito, a partir do crc, que ninguém usou.
    None se a notícia não casa com nada, ou se não há boca ali"""
    F = fato(n, E)
    if not F or n.get('janela'): return None
    V = _versao(E, nid, lid); reg = (_oc(E).get(f'boca/{nid}') or {}).get(lid); certa = (_oc(E).get(f'certa/{nid}') or {}).get('c') or ()
    com_bardo = V and V.get('bardo') and _vivo(E, V['bardo']) and (lid in V['foi'][:B.BARDO_LUGARES] or (lid not in V['foi'] and len(V['foi']) < B.BARDO_LUGARES))
    if com_bardo: x = (V['bardo'], 'balcao', None, None)
    elif V and V['k'] == 'planta' and not certa: x = _quem_conta(E, lid, F, nid, ali, V.get('boca'))
    elif reg and isinstance(E['gente'].get(reg[0]), dict): x = tuple(reg[:4])
    else: x = _quem_conta(E, lid, F, nid, ali)
    if not x: return None
    k, b, lado, alvo = x; p = E['gente'][k]; rot = f"**{p['nome']}, {B.DA.get(p.get('papel'), 'daqui')}:** "
    if V and V['k'] == 'planta' and not certa: return [k, b, lado, alvo, 0, ''], rot + V['frase'], {'planta'}
    v0 = reg[4] if reg else _crc(nid, lid) % 36
    for d in range(1 if reg or usadas is None else 36):
        v = (v0 + d) % 36; t, D, e = monta(E, F, b, _grau(s), k, lado, alvo, v, nid, lid, certa, V, bichos)
        if reg or not usadas or t not in usadas: break
    if reg and reg[5] and not V and not certa: t = reg[5]      # o que ele já ouviu não muda porque a testemunha se mudou
    if usadas is not None: usadas.add(t)
    return [k, b, lado, alvo, v, t], rot + t, e


def _plano(E, lid, pede=None):
    """{nid: (registro, frase, erros)} das notícias que a MESA deste lugar pode mostrar (e a pedida), na ordem em que chegaram: assim duas do mesmo dia não saem com a mesma frase"""
    hoje = E['relogio']['dia']; N = E['mundo'].get('noticias') or {}; ch = sorted((n['chegou'][lid][0], nid) for nid, n in N.items() if lid in (n.get('chegou') or {}))
    L = [nid for d, nid in ch if hoje - d <= B.NOTICIA_DIAS_MESA]; L = [nid for _, nid in ch if nid in L or nid == pede or nid in [y for _, y in ch[-2:]]]
    ali = _ali(E, lid); bichos = _bichos(); us = _ditas(E); out = {}
    for nid in L:
        if (x := _uma(E, nid, lid, N[nid], N[nid]['chegou'][lid][1], ali, bichos, us)): out[nid] = x
        if nid == pede: break
    return out


@G.em('noticia.diz')
def diz(E, n, saltos):
    """o texto da notícia no lugar em que se ouve (a cópia traz _nid e _lid). None: como hoje"""
    if n.get('_pronto'): return n['_pronto']
    nid, lid = n.get('_nid'), n.get('_lid')
    if not nid or lid not in E['lugares'] or n.get('janela') or nid not in (E['mundo'].get('noticias') or {}): return None
    if lid not in (n.get('chegou') or {}): return None
    x = _plano(E, lid, nid).get(nid)
    if x: return x[1]
    V = _versao(E, nid, lid)
    if not V: return None
    a = _nm(E, V.get('quem')); d = _nm(E, V['de']); t = n['texto']      # o texto que não casa com molde nenhum também leva a versão
    return V['frase'] if V['k'] == 'planta' else t.replace(d, a, 1) if V['k'] == 'outro' else t + ', ' + _um(B.MAIOR if V['k'] == 'maior' else B.CULPA, _crc(nid)).format(alvo=a)


@G.em('missao.trama')
def trama(E, reg):
    """quem contou torto a ameaça que esta missão combate: a boca que se ouve no lugar do quadro, se ela troca alguma coisa"""
    fid, lid = reg.get('frente'), reg.get('onde')
    if not fid or lid not in E['lugares']: return None
    L = [(n['chegou'][lid][0], nid) for nid, n in (E['mundo'].get('noticias') or {}).items() if fid in (n.get('tags') or []) and 'frente' in n['tags'] and lid in (n.get('chegou') or {}) and not n.get('janela')]
    x = _plano(E, lid, max(L)[1]).get(max(L)[1]) if L else None
    return [('boca', x[0][0])] if x and x[2] - {'cala'} else None


# ---------- a MESA mais curta, e o conto que não se repete ----------
def enxuga(E, lid, ch):
    """(noticias.mesa) três feras ou mais do mesmo lugar em 28 dias viram UMA linha, com os nomes, no lugar da mais nova"""
    if not G.vale(E): return ch
    hoje = E['relogio']['dia']; gr = {}
    for i, (d, s, n) in enumerate(ch):
        if hoje - d <= B.FERA_DIAS and not n.get('janela') and not _oc(E).get('versao/' + str(n.get('_nid'))) and (F := fato(n)) and F['m'] == 'fera': gr.setdefault(F['onde'], []).append((i, F))
    out = list(ch); bichos = None
    for onde, L in gr.items():
        if len(L) < B.FERA_JUNTA: continue
        bichos = bichos or _bichos(); i0 = L[0][0]; d, s, n = ch[i0]; nomes = []
        for _, F in L: nomes.append(F['quem']) if F['quem'] not in nomes else None
        bs = {F['o_que'] for _, F in L}; x = re.match(r'(uma?) (.+)$', L[0][1]['o_que']) if len(bs) == 1 else None; pl, a = bichos.get(x[2], (x[2] + 's', 'o')) if x else ('feras', 'a')
        num = B.NUM.get(len(L), str(len(L))); num = 'duas' if num == 'dois' and a == 'a' else num; nn = ', '.join(nomes[:-1]) + ' e ' + nomes[-1] if len(nomes) > 1 else nomes[0]
        t = _um(B.ENXUGA, _crc(n.get('_nid'), lid)).format(Onde=_cap(onde), onde=onde, dias=B.FERA_DIAS, n=f'{num} {pl}', nomes=nn)
        des = {F.get('de') for _, F in L}; t += f'; o ferro era todo de {min(des)}' if len(des) == 1 and None not in des else ''      # o nome de quem forjou não se perde
        out[i0] = (d, s, dict(n, _pronto=('dizem que ' + _baixa(E, t)) if s >= B.SALTO_2 else _cap(t)))
        for i, _ in L[1:]: out[i] = None
    return [x for x in out if x]


_FECHO = re.compile(r'^(- .*?:\*\* .*?[^.?!…][.?])\s+[^.?]+[.?]?$'); _RABO = re.compile(r'^(- .*?:\*\* .+), (?:e|mas) ((?:\S+ ?){1,2}).*$'); _PAPEL = re.compile(r'(\*\*[^*,:]+), [^*:]+:\*\*')
@functools.lru_cache(maxsize=1)
def _do_fato():
    """as palavras com que um molde do próprio fato segue depois de ", e": essas não são enfeite, e não se cortam"""
    return {' '.join(re.sub(r'\{.*', '', x).split()[:1]) for T3 in B.FATOS.values() for t in T3 for x in re.findall(r', (?:e|mas) (.+)', t)}


def mesa_cabe(E, L, velho):
    """(noticias.mesa) as linhas das notícias, encurtadas até o que a área soma à MESA (elas mais a linha dos laços, menos o que a MESA já dizia sem ela) caber na cota. Da mais velha para a mais nova sai primeiro
    a segunda troca, ou o fecho; depois o rabo da primeira; depois o ofício de quem conta; por fim, a notícia mais velha. O fato, torto ou certo, não muda; a frase inteira está no `noticias.py ver` e no `alma.py bocas`"""
    a = sys.modules.get('alma'); tam = lambda x: len('\n'.join(x).encode()); outra = a.mesa(E) if a else []; cota = B.MESA_COTA - (tam(outra) + 1 if outra else 0) + tam(velho); L = list(L)
    def fecho(l): x = _FECHO.match(l); return x[1].rstrip('.') if x else l
    def rabo(l): x = _RABO.match(l); return x[1] if x and x[2].split()[0] not in _do_fato() else l
    for f in (fecho, rabo, lambda l: _PAPEL.sub(r'\1:**', l, count=1)):
        for i in range(len(L) - 1, 0, -1):
            if tam(L) <= cota: return L
            if ':** ' in L[i]: L[i] = f(L[i])
    while tam(L) > cota and len(L) > 2: L.pop()
    return L


def conto(E, pid, rs):
    """(gente._q_conta) o conto da semana: (registro da crônica, efeitos). Nunca um dos 60 últimos do mundo; pesa mais o que é da casa ou do lugar de quem conta. O `rs` acaba aqui"""
    C = E['mundo'].get('cronica') or []; ja = list(_oc(E).get('contos') or []); p = E['gente'][pid]
    L = [i for i in range(len(C)) if i not in ja] or [i for i in range(len(C)) if i not in ja[-max(1, len(C) // 2):]] or list(range(len(C)))
    i = rs.choices(L, [B.CONTO_DE_CASA if C[i].get('onde') == p['lugar'] or (p.get('casa') and p['casa'] in (C[i].get('tags') or [])) else 1 for i in L])[0]
    return C[i], [['mundo', 'oculto', 'contos', 'poe', (ja + [i])[-B.CONTOS:]]]


# ---------- a versão: a dele, a do inimigo, a de fora ----------
def _cita(E, n, pid):
    F = fato(n, E) or {}; nm = E['gente'][pid]['nome']; return pid in (F.get('quem_id'), F.get('com_id'), F.get('de_id')) or re.search(rf'\b{re.escape(nm)}\b', n['texto']) is not None


def _dono(E, n, pid):
    """o feito é dele? (quem fez, ou o primeiro nome do texto)"""
    F = fato(n, E) or {}; return F.get('quem_id') == pid or (not F.get('quem_id') and n['texto'].startswith(E['gente'][pid]['nome'] + ' '))


def _solta(E, nid, k, de, quem=None, **mais):
    n = E['mundo']['noticias'][nid]; o = n['onde']; viu = [x for x, p in E['gente'].items() if isinstance(p, dict) and p.get('estado') == 'vivo' and p.get('lugar') == o and p.get('papel') and not p.get('jogador') and x != de][:B.VIU_MAX]
    return [['mundo', 'oculto', f'versao/{nid}', 'poe', dict(de=de, k=k, quem=quem, dia=E['relogio']['dia'], ja=sorted(n.get('chegou') or {}), viu=viu, n=0, foi=[], **mais)]]


def versao_ef(E, nid, k, de, quem=None, bardo=None):
    """os efeitos da versão que `de` solta sobre a notícia nid. sys.exit, com a razão, quando não cabe"""
    n = (E['mundo'].get('noticias') or {}).get(nid); g = E['gente']
    if not G.vale(E): sys.exit('este mundo ainda não recebeu a etapa da variedade')
    if not n: sys.exit(f'não há notícia "{nid}" (as daqui, com o número: `python3 alma.py bocas`)')
    if k not in B.JEITOS: sys.exit('o jeito é um de: maior, outro=PESSOA, culpa=PESSOA, calo')
    if n.get('janela'): sys.exit('essa já correu o mundo inteiro: ninguém a muda')
    if _oc(E).get(f'versao/{nid}'): sys.exit('essa notícia já tem uma versão andando: só cabe uma')
    if E['relogio']['dia'] - n['dia'] > B.VERSAO_ATE: sys.exit(f"já é tarde: a versão se solta até {B.VERSAO_ATE} dias depois do fato, e esse é do Dia {n['dia']}")
    if not bardo and g[de]['lugar'] not in (n.get('chegou') or {}): sys.exit('essa notícia ainda não chegou aqui')
    if k in ('maior', 'outro') and not _dono(E, n, de): sys.exit('esse feito não é seu: não há o que aumentar nem o que dar')
    if k == 'maior' and (x := (_oc(E).get('boca/maior') or -99) + B.MAIOR_CADA) > E['relogio']['dia']: sys.exit(f'você já aumentou uma história há pouco: outra, só no Dia {x}')
    if k in ('outro', 'culpa'):
        if not isinstance(g.get(quem), dict) or quem == de or g[quem].get('jogador'): sys.exit(f'diga de quem: `{k}=PESSOA` (o id de alguém que não é você)')
        if not _vivo(E, quem) and k == 'outro': sys.exit(f"{g[quem]['nome']} já morreu: o mérito não lhe serve")
    if k == 'culpa' and _dono(E, n, quem): sys.exit(f"a notícia já é sobre {g[quem]['nome']}")
    if k == 'calo':
        if not (_cita(E, n, de) or n['onde'] == g[de]['lugar']): sys.exit('você não está nessa notícia, nem ela nasceu aqui: não há boca que você cale')
        return _solta(E, nid, k, de) + [['mundo', 'noticias', nid, 'parada', 'poe', True]]
    ef = _solta(E, nid, k, de, quem, **({'bardo': bardo} if bardo else {}))
    if k == 'maior': ef.append(['mundo', 'oculto', 'boca/maior', 'poe', E['relogio']['dia']])
    if k == 'outro' and (f := getattr(sys.modules.get('alma'), 'tira_farpa_ef', None)): ef += f(E, quem, 'tomou')
    return ef


def planta_ef(E, nid, de, frase, boca=None):
    """(a área 12: casa ou reino) a frase que alguém pôs na notícia; `boca`: a que a conta, onde houver. (Como ela se comporta: regras/14_boca_SO_O_MESTRE.md.) [] se a notícia já tem versão, é janela ou não há"""
    n = (E['mundo'].get('noticias') or {}).get(nid)
    if not G.vale(E) or not n or n.get('janela') or _oc(E).get(f'versao/{nid}') or not frase: return []
    return _solta(E, nid, 'planta', de, frase=_cap(frase), **({'boca': boca} if boca in B.BOCAS else {}))


def cala_ef(E, boca, dias):
    """(a área 12) uma boca sem assunto por tantos dias: outra conta no lugar dela, onde houver outra"""
    return [['mundo', 'oculto', 'boca/cala/' + boca, 'poe', E['relogio']['dia'] + dias]] if G.vale(E) and boca in B.BOCAS else []


def boato_ef(E, de, sobre):
    """o boato do inimigo: uma `culpa` na notícia fresca que cita `sobre`; sem ela, fica à espera da próxima (28 dias). [] se já há um boato à espera (aí o inimigo faz o de sempre)"""
    if not G.vale(E): return []
    hoje = E['relogio']['dia']; b = _oc(E).get('boca/boato')
    if b and hoje - b['dia'] <= B.BOATO_ESPERA: return []
    nid = _fresca(E, sobre)
    return _solta(E, nid, 'culpa', de, sobre) if nid else [['mundo', 'oculto', 'boca/boato', 'poe', dict(de=de, sobre=sobre, dia=hoje)]]


def _fresca(E, sobre):
    hoje = E['relogio']['dia']; oc = _oc(E)
    return next((k for k, n in sorted((E['mundo'].get('noticias') or {}).items(), reverse=True) if 0 <= hoje - n['dia'] <= B.VERSAO_ATE and not n.get('janela') and not n.get('parada') and f'versao/{k}' not in oc and _cita(E, n, sobre)), None)


def _cai_ef(E, nid, V, lid, ja=()):
    """a versão caiu: fama −2 a quem a soltou, a farpa `mentira` de quem foi citado (contra o personagem), e a queda vira notícia"""
    import dons, gente, noticias
    n = E['mundo']['noticias'][nid]; de, q = V['de'], V.get('quem'); ef = [['mundo', 'oculto', f'versao/{nid}', 'poe', dict(V, caiu=E['relogio']['dia'])]]; p = E['gente'].get(de)
    if not isinstance(p, dict): return ef
    x = -min(-B.VERSAO_FAMA, max(0, p.get('fama') or 0)); ef += dons.fama(E, de, x) if x else []
    if p.get('jogador'):
        F = fato(n, E) or {}; q = q or next((F[c] for c in ('com_id', 'de_id') if F.get(c) and F[c] != de), None)
        if q and _vivo(E, q) and not E['gente'][q].get('jogador'):
            f = getattr(sys.modules.get('alma'), 'farpa_ef', None); ef += (f(E, q, 'mentira', 3, de) if f else []) or gente.lembra(E, q, de, 'mentiu para mim', -3)
    t = f"{p['nome']} contou torto {_o_caso(E, n)}, e já se sabe" if V['k'] == 'maior' else f"{p['nome']} pôs a culpa em {_nm(E, V.get('quem'))} sem ter por quê, e já se sabe"
    return ef + noticias.nova(E, lid, t, 1, ('versão',), ja=list(ja) + ef, quem=de)


def _o_caso(E, n):
    F = fato(n, E) or {}; return {'fera': 'a história do bicho', 'missao': 'a história do serviço', 'morte': 'a história da morte', 'laco': 'a história da casa'}.get(F.get('m'), 'o que houve')


def confirma_ef(E, nid):
    """a notícia fica certa em todos os campos (o favor de quem tem o livro)"""
    n = (E['mundo'].get('noticias') or {}).get(nid)
    if not G.vale(E) or not n: return []
    F = fato(n, E) or {}; r = dict(_oc(E).get(f'certa/{nid}') or {}); return [['mundo', 'oculto', f'certa/{nid}', 'poe', dict(r, c=sorted(c for c in B.CAMPO if F.get(c) is not None))]]


# ---------- o dia ----------
def virada(E):
    if not G.vale(E) or not E['mundo'].get('noticias'): return
    import estado, dons, gente
    oc = _oc(E); N = E['mundo']['noticias']; hoje = E['relogio']['dia']; ef = []
    for k in list(oc):                                       # a faxina: o que era da notícia que já sumiu
        a, _, r = k.partition('/')
        if (a in ('certa', 'versao') or (a == 'boca' and re.match(r'n\d+$', r))) and r not in N: ef.append(['mundo', 'oculto', k, 'poe', None])
        elif k.startswith('boca/cala/') and oc[k] < hoje: ef.append(['mundo', 'oculto', k, 'poe', None])
    b = oc.get('boca/boato')
    if b and (hoje - b['dia'] > B.BOATO_ESPERA or not _vivo(E, b['de']) or not _vivo(E, b['sobre'])): ef.append(['mundo', 'oculto', 'boca/boato', 'poe', None])
    elif b and (nid := _fresca(E, b['sobre'])): ef += _solta(E, nid, 'culpa', b['de'], b['sobre']) + [['mundo', 'oculto', 'boca/boato', 'poe', None]]
    for k in sorted(x for x in oc if x.startswith('versao/')):
        nid = k[7:]; V = oc[k]; n = N.get(nid)
        if not n or V.get('caiu') or V['k'] in ('calo', 'planta'): continue
        novos = [l for l in sorted(n['chegou'], key=lambda l: (n['chegou'][l][0], l)) if l not in V['ja'] and l not in V['foi']]
        if not novos: continue
        V = dict(V, foi=list(V['foi'])); q = V.get('quem'); cai = None; F = fato(n, E) or {}; cit = q or next((F[c] for c in ('com_id', 'de_id', 'quem_id') if F.get(c) and F[c] != V['de']), None)      # de quem mais fala a notícia
        for lid in novos:
            V['n'] += 1; V['foi'].append(lid)
            if V['n'] <= B.VERSAO_LUGARES:
                if V['k'] == 'maior': ef += dons.fama(E, V['de'], 1)
                elif V['k'] == 'outro' and _vivo(E, q): ef += dons.fama(E, q, 1)
                elif V['k'] == 'culpa' and _vivo(E, q):
                    L = [x for x in _ali(E, lid) if x not in (q, V['de']) and not (E['gente'][x].get('lacos') or {}).get(q)]
                    if L: x = min(L, key=lambda x: _crc(nid, lid, 'ouviu', x)); ef += gente.lembra(E, x, q, f"ouviu de longe que a culpa foi de {_nm(E, q)}", -1)
            if V['k'] in B.MENTE and not (V.get('bardo') and V['n'] <= B.BARDO_LUGARES):
                L = [x for x, p in E['gente'].items() if isinstance(p, dict) and p.get('estado') == 'vivo' and p.get('lugar') == lid and not p.get('jogador') and x != V['de'] and (x in V['viu'] or any((p.get('lacos') or {}).get(z) not in (None, 'inimigo', 'rival') for z in [cit] + V['viu']))]
                if estado.sorte(E, f'alma|versao|{nid}|{lid}').random() < (B.VERSAO_CAI if L else B.VERSAO_CAI_BASE): cai = lid; break
        ef += _cai_ef(E, nid, V, cai, ja=ef) if cai else [['mundo', 'oculto', k, 'poe', V]]
    eu = estado.eu(E)
    if eu and _vivo(E, eu) and not estado.fora(E, eu):
        lid = E['gente'][eu]['lugar']
        for nid, (reg, _, _) in _plano(E, lid).items():
            r = oc.get(f'boca/{nid}') or {}
            if lid not in r and reg[5]: ef.append(['mundo', 'oculto', f'boca/{nid}', 'poe', dict(r, **{lid: reg})])
    if ef: estado.aplica(E, 'noticia', ef, texto='as notícias mudam de boca')


# ---------- os comandos (a CLI é a do alma.py) ----------
def _aqui(E, eu):
    import estado
    if not G.vale(E): sys.exit('este mundo ainda não recebeu a etapa da variedade')
    if not eu or not _vivo(E, eu): sys.exit('não há personagem vivo')
    lid = E['gente'][eu]['lugar']
    if estado.fora(E, eu) or E['lugares'][lid].get('tipo') not in M.POVOADOS: sys.exit('aqui não há boca nenhuma: volte a um povoado')
    return lid


def _pagina(b, longe=False): return f"gente/boca-{b}" + ('@longe' if longe else '')


def bocas(E, eu, a=()):
    """sem número: as notícias daqui, com o número, e o que ele já sabe de cada boca. Com o número: 1 bloco, e ouve mais duas bocas de outro tipo; o que duas dizem igual fica certo"""
    import noticias, caderno, ato
    lid = _aqui(E, eu); p = E['gente'][eu]; hoje = E['relogio']['dia']; a = list(a or ())
    if len(a) > 1: sys.exit('uso: python3 alma.py bocas [NOTÍCIA]')
    if not a:
        L = [(d, s, n) for d, s, n in noticias.chegadas(E, lid) if hoje - d <= B.NOTICIA_DIAS_MESA and fato(n) and not n.get('janela')][:12]
        out = ['As notícias daqui em que cabe outra boca (`python3 alma.py bocas NÚMERO`: 1 bloco):'] + [f"- {n['_nid']} · Dia {d}: {noticias.diz(E, n, s)}" + (' (já conferida)' if (_oc(E).get('certa/' + n['_nid']) or {}).get('c') else '') for d, s, n in L] if L else ['Nenhuma notícia fresca aqui em que caiba outra boca.']
        tem = {B.DE_PAPEL[E['gente'][k]['papel']] for k in _ali(E, lid)}
        return '\n'.join(out + ['As bocas daqui:'] + [f"- {_cap(r['nome'])}: " + (caderno.mostra(p, _pagina(b), f"acerta {r['certo']}; {r['muda1']}") + ('; de longe, ' + r['muda2'] if caderno.sabe(p, _pagina(b, True)) else '')) for b, r in B.BOCAS.items() if b in tem])
    nid = a[0]; N = E['mundo'].get('noticias') or {}; n = N.get(nid)
    if not n or lid not in (n.get('chegou') or {}): sys.exit(f'não há notícia "{nid}" aqui (as daqui, com o número: `python3 alma.py bocas`)')
    F = fato(n, E)
    if n.get('janela') or not F: sys.exit('essa todo mundo conta igual: não há o que conferir')
    x = _plano(E, lid, nid).get(nid); r = dict(_oc(E).get(f'certa/{nid}') or {}); ali = [k for k in _ali(E, lid) if k not in (F.get('quem_id'), F.get('com_id'))]; bichos = _bichos()
    if not x: sys.exit('aqui não há quem conte isso')
    if set(r.get('c') or ()) >= {c for c in B.CAMPO if F.get(c) is not None and c != 'dia'}: sys.exit('essa ele já conferiu: está certa em tudo o que se sabe')
    s = n['chegou'][lid][1]; g = _grau(s); disse = {b: dict(d) for b, d in (r.get('f') or {}).items()}; tipos = sorted({B.DE_PAPEL[E['gente'][k]['papel']] for k in ali} - set(r.get('o') or ()) - {x[0][1]}, key=lambda b: _crc(nid, lid, 'outra', b))[:2]
    if not tipos: sys.exit('aqui não há mais boca de outro tipo que saiba disso')
    out = []; err = {}; V = _versao(E, nid, lid)
    posta = V['frase'] if V and V['k'] == 'planta' else None
    def ouve(k, b, lado, alvo, v, fala=True):
        if posta: out.append(f"**{E['gente'][k]['nome']}, {B.DA[E['gente'][k]['papel']]}:** {posta}") if fala else None; disse[b] = {}; return
        t, D, e = monta(E, F, b, g, k, lado, alvo, v, nid, lid, (), None, bichos); disse[b] = {c: str(y) for c, y in D.items() if c in B.CAMPO}; err[b] = e
        if fala: out.append(f"**{E['gente'][k]['nome']}, {B.DA[E['gente'][k]['papel']]}:** {t}")
    if x[0][1] not in disse: ouve(*x[0][:5], fala=False)
    for b in tipos: k = min((k for k in ali if B.DE_PAPEL[E['gente'][k]['papel']] == b), key=lambda k: _crc(nid, lid, k)); ouve(k, b, None, None, _crc(nid, lid, b) % 36)
    c = sorted(c for c in B.CAMPO if any(sum(d.get(c) == y for d in disse.values()) >= 2 for y in {d.get(c) for d in disse.values()} - {None}))
    ef = [['mundo', 'oculto', f'certa/{nid}', 'poe', dict(c=c, o=sorted(set(r.get('o') or ()) | set(tipos) | {x[0][1]}), f=disse)]]
    if c:
        for b, e in err.items():
            if e and g: ef += caderno.aprende(E, eu, _pagina(b), f"{_cap(B.BOCAS[b]['nome'])}: acerta {B.BOCAS[b]['certo']}; {B.BOCAS[b]['muda1']}.") + (caderno.aprende(E, eu, _pagina(b, True), f"{_cap(B.BOCAS[b]['nome'])}, de longe: {B.BOCAS[b]['muda2']}.") if g >= 2 else [])
        if V and V['k'] in B.MENTE and V['de'] != eu: ef += _cai_ef(E, nid, V, lid, ja=ef); out.append(f"E ninguém aqui confirma a culpa: quem a pôs foi {_nm(E, V['de'])}." if V['k'] == 'culpa' else 'E ninguém aqui confirma o tamanho que lhe dão.')
    ato.passa(E, eu, B.OUVE_BLOCOS, 'investigar', esforco='leve', texto=f"{p['nome']} ouve mais de uma boca sobre a mesma notícia", mais=lambda i: ef if i == 0 else [])
    dizem = lambda c: str(next(y for y in (d.get(c) for d in disse.values()) if y and sum(d.get(c) == y for d in disse.values()) >= 2)).strip(' :;,')
    return '\n'.join(out + [('Duas bocas dizem igual: ' + '; '.join(f'{B.CAMPO[y]} ({dizem(y)})' for y in c) + '.') if c else 'Nada fica certo ainda.'])


def versao_conta(E, nid, k, q=None):
    """a prévia: o que a versão rende e a chance de cair, com os números que a virada usa"""
    n = _nm(E, q); L = B.VERSAO_LUGARES
    if k == 'calo': return 'A notícia para onde está. Não há dado: quem já ouviu continua sabendo.'
    if k == 'outro': return f'O mérito vai com o nome de {n}: fama +1 a {n} em cada um dos próximos {L} lugares. Não há dado: esta não cai.'
    return (f'A história sai maior: fama +1 para você em cada um dos próximos {L} lugares.' if k == 'maior' else f'A culpa vai com o nome de {n}: nos próximos {L} lugares, alguém passa a querer menos a {n} (−1).') + \
        f" Em cada lugar aonde ela chegar, {B.VERSAO_CAI_BASE:.0%} de cair; onde houver quem viu, ou gente de quem viu ou de quem a notícia fala, {B.VERSAO_CAI:.0%}. Se cair: fama {B.VERSAO_FAMA}, todo mundo sabe que você mentiu, e a pessoa citada guarda isso." + (f' Outra assim, só daqui a {B.MAIOR_CADA} dias.' if k == 'maior' else '')


def versao(E, eu, a=()):
    """solta a versão dele: NOTÍCIA maior | outro=PESSOA | culpa=PESSOA | calo. Não gasta bloco"""
    import estado
    _aqui(E, eu); a = list(a or ()); so = 'conta' in a[2:]; a = a[:2] + [x for x in a[2:] if x != 'conta']; uso = 'uso: python3 alma.py versao NOTÍCIA maior|outro=PESSOA|culpa=PESSOA|calo [conta]'
    if len(a) != 2: sys.exit(uso)
    k, tem, q = a[1].partition("=")
    if k not in B.JEITOS or bool(tem) != (k in ('outro', 'culpa')): sys.exit(uso)
    ef = versao_ef(E, a[0], k, eu, q or None); nm = E['gente'][eu]['nome']
    if so: return versao_conta(E, a[0], k, q or None) + f'\n  (soltar: `alma.py versao {a[0]} {a[1]}`)'
    estado.aplica(E, 'fala', ef, onde=E['gente'][eu]['lugar'], quem=[eu], texto=f"{nm} conta do seu jeito o que houve" if k != 'calo' else f"{nm} pede que não se fale mais nisso")
    n = _nm(E, q); return {'maior': 'A história sai maior do que foi. Anda com a notícia, e em cada lugar pode haver quem a desminta.', 'outro': f'O mérito vai com o nome de {n}.', 'culpa': f'A culpa vai com o nome de {n}. Quem viu, ou quem gosta de {n}, pode desmentir.',
                           'calo': 'A notícia para onde está. Quem já ouviu continua sabendo.'}[k]


COMANDOS = {'bocas': (bocas, 'bocas [NOTÍCIA]'), 'versao': (versao, 'versao NOTÍCIA maior|outro=PESSOA|culpa=PESSOA|calo [conta]')}
