# MOTOR 10 — AS HABILIDADES ÚNICAS DO OFÍCIO (a etapa 310, a parte 10): a obra, a coleta, o rastro, a viagem, o encanto, a alquimia. O núcleo é o unica.py; os números, dados/unicas.
"""AS PORTAS que o oficio.py, o encanto.py, o alquimia.py, o caca.py, o viagem.py e a masmorra.py chamam. Quem não tem classe passa por elas sem mudar nada (o unica.mod devolve 0).
UMA FUNÇÃO POR HABILIDADE, registrada com `@faz(chave)`; a mesma função responde nos momentos dela, pelo que recebe (sempre por nome):
  · sem nada disto: é O COMANDO (`oficio.py martelada OBRA parte=tecnica`): confere, paga com o unica.gasta no MESMO evento do ato, e devolve o texto da mesa;
  · obra=A: a obra ABRE com ela dita (`oficio.py forjar ... rebite`): confere, mexe em A (a matéria, os blocos) e devolve (o que a obra guarda, o que vai ao `gasta`);
  · w=W: A CONTA EXATA da obra (o oficio.valor): soma em W o que ela rende (a parte, o prumo, a têmpera, o que faz nos dados). É a mesma conta antes de abrir, na mesa e no remate;
  · nasce=N: a obra FECHOU, antes do evento dela: `it` é a peça (None: perdeu-se), `ef` os efeitos do evento;
  · dados=(o, c, r): A PEÇA RUBRA: o que ela pode fazer com os quatro dados à vista (a lista das escolhas).
A passiva é `@unica.passiva(chave, gancho)` `def f(E, p, n, **ctx)` → o que soma. O QUE FICA: na obra, `obra['un']`; na peça, `item['unicas']` (o verbo ['item', id, 'unica.CHAVE', 'poe', {...}]);
na pessoa, `marca.X`; no lugar, `lugar.X`. O prazo de cada um vence na virada do dia (virada).
A PEÇA RUBRA: a obra de quatro partes pára com os dados à vista SÓ quando o personagem tem uma única que mexe neles e ainda a pode usar. Os dados ficam gravados na obra (obra['dados']): retomar não
rola outra vez. UM DADO SÓ SE ROLA DE NOVO UMA VEZ: o capricho, a única e o que quer que venha não se somam no mesmo dado."""
import copy, functools, math, sys
import unica
import tabelas_unicas as U
import tabelas_oficio as O
import tabelas_mundo as M
import tabelas as T


def _p(E, pid): return E['gente'].get(pid) or {}
def _of(): import oficio; return oficio
def _est(): import estado; return estado
def faz(chave):
    """o decorador das únicas do ofício: a do trio ('ferro_enterrado+fio') chega com o remate no nome, e quem a faz a conhece pelo nome da do par (as marcas na peça, no corpo e na saída são as mesmas)"""
    def d(fn):
        @functools.wraps(fn)
        def f(E, pid, k, n, **x): return fn(E, pid, unica._base(k), n, **x)
        unica.faz(chave)(f); return fn
    return d
def _num(k, g):
    if g > 2: import veio; return veio.lido(k, g)              # (a equipe, veio) o degrau guardado com o veio de quem a disse
    return ((U.HABS.get(unica._base(k)) or {}).get('numeros') or {}).get(U.GRAUS[g]) or {}      # os números do degrau em que ela foi dita (o que a obra guarda)
def _gv(E, pid, k, g): import veio; return veio.guarda(_p(E, pid), k, g, E)      # (a equipe, veio) o degrau que a obra, a saída e a marca guardam: com o veio de quem a disse
def _nome(k): return (U.HABS.get(unica._base(k)) or {}).get('nome', k)
def _tem(E, pid, k): return unica.tem(_p(E, pid), k, E)
def _nada(motivo): sys.exit(motivo + '. Nada mudou.')
def _de_fora(E): import ganchos as G; return G.vale(E) and G.ha('passiva')      # (variedade) há passiva de fora da classe neste mundo? (quem não tem classe também pode ter uma)
def _conserta(E, pid, *qs): import ganchos as G; [G.avisa('conserto', E, pid, i, q) for i, q in qs if q > 0]      # (variedade)
def _nao_conserta(E, pid, it, q=None): import oficio; x = oficio.recusa_solta(E, pid, it, q if q is not None else it['dur'][1] - it['dur'][0]); x and _nada(x.rstrip('.'))      # (variedade)
def _para_ai(E, pid, it): import oficio; x = oficio.solta_diz(E, pid, it, True); return f'; {x}' if x and it['dur'][0] < it['dur'][1] and not oficio.falta_solta(E, it) else ''      # (variedade) o remendo parou nos três quartos
def _vezes(x): return f'{x:g}'.replace('.', ',')
def _pct(x): return f"{100 * x:.0f}%"
def _mais(n): return f"+{n}" if n >= 0 else f"−{-n}"
def _dia(E): return E['relogio']['dia']
def _agora(E): return _est().agora(E)
def _gasta(E, pid, k, **ctx):
    """o unica.gasta, e o rastro dele neste ato: o remate do trio (ato_fecha) e o feito torto que usou a única dele hoje (os sabores: a Limalha, a Mão Cheia, o Vento Conta)"""
    ef = unica.gasta(E, pid, k, **ctx); PAGOU.append((pid, k)); return ef + _torto(E, pid)
def _torto(E, pid): p = _p(E, pid); return [['pessoa', pid, 'marca.unica_dia', 'poe', _dia(E)]] if (p.get('marca') or {}).get('unica_dia') != _dia(E) and any(_tem(E, pid, z) for z in ('sabor_forja', 'sabor_coleta', 'sabor_caca')) else []
PAGOU = []; ANTES = {}
def ato_abre(E, pid):
    """(o main do oficio, da caça, da viagem, da masmorra, do encanto e da alquimia) o comando começa: o que ele carrega e os dados que já caíram, para o remate do trio"""
    PAGOU.clear(); ANTES.clear(); g = __import__('unica_gente')
    if hasattr(g, 'antes'): ANTES[pid] = g.antes(E, pid)
def ato_fecha(E, pid, t):
    """(os mesmos) antes de gravar: a única do trio que se pagou neste ato, e pegou, tem o remate do terceiro caminho (unica_gente.remate); t: o texto da mesa"""
    g = __import__('unica_gente')
    for k in dict.fromkeys(k for q, k in PAGOU if q == pid):
        x = _tem(E, pid, k)
        if x and x[0].get('remate') and hasattr(g, 'remate') and pid in ANTES: t = g.remate(E, pid, x[0], t, ANTES[pid], {'com': ','.join(_quem_anda(E, pid))})
    PAGOU.clear(); return t


def _so_ao_abrir(k, como): _nada(f"{_nome(k)} se diz ao abrir a obra: `python3 {como}`")


# ================================================================ A OBRA (oficio.py) ================================================================
# AS PALAVRAS da obra: o que se diz ao abrir (`oficio.py forjar ... rebite dente=lobo`), e a habilidade de cada uma. As de COM_VALOR pedem `palavra=o quê`
PALAVRA_OBRA = dict(runa='runa_brasa', vigilia='vigilia_brasa', firme='nao_treme', rebite='rebite_dobrado', dente='dente_na_liga', azeda='tempera_azeda', sem_lenha='fogo_sem_lenha', promessa='obra_prometida',
                    casca='sumo_de_casca', empenha='forro_de_carne', solda='solda_pacto', real='bigorna_real', carcaca='carcaca_unica', fria='forja_fria', uma_vez='uma_vez', fole='primeiro_fole')
COM_VALOR = dict(runa='o feitiço', dente='a espécie do bicho', azeda='o frasco', solda='a matéria a mais', carcaca='o ser')
DADOS = ('ultima_martelada', 'avesso', 'brasa_na_cinza', 'ferro_com_sede')      # as que mexem nos quatro dados já caídos: só elas param a obra


def ditas(E, pid, pos, op):
    """(o oficio.main) as únicas ditas na linha do comando: ({chave: o que se disse}, o resto das palavras). A palavra só vale a quem tem a habilidade; quem não a tem lê por quê"""
    un = {}; resto = []; p = _p(E, pid)
    for x in pos:
        y = U.sem_acento(x)
        if y in PALAVRA_OBRA and y not in COM_VALOR and (unica.tem(p, PALAVRA_OBRA[y], E) or y == x): un[PALAVRA_OBRA[y]] = op.get('para') if y == 'promessa' else True
        elif y in COM_VALOR: _nada(f"{_nome(PALAVRA_OBRA[y])}: diga {COM_VALOR[y]} (`{y}=...`)")
        else: resto.append(x)
    for y in COM_VALOR:
        if y in op: un[PALAVRA_OBRA[y]] = op[y]
    if op.get('para') and 'obra_prometida' not in un and unica.tem(p, 'ferro_inimigo', E) and op['para'] in E['gente'] and op['para'] != pid: un['ferro_inimigo'] = op['para']
    return un, resto


def dobra(E, pid, un, cap):
    """a única dita já rola duas vezes (ou põe sem rolar) a parte do capricho? Um dado só se rola de novo uma vez"""
    if not cap or not un: return None
    for k, rec in un.items():
        n = _num(k, rec.get('g', 0)) if isinstance(rec, dict) else (_tem(E, pid, k) or (0, 0, {}))[2]
        if k in ('bigorna_real', 'carcaca_unica', 'golpe_veio') and (n.get('rola_de_novo') or n.get('dado_fixo')) and cap in _as_de_novo(k, n): return k
    return None


def _as_de_novo(k, n): return list(n.get('parte') or [])[:max(1, n.get('rola_de_novo') or 1)]      # as partes que a única rola duas vezes desde o começo (a Bigorna Real: uma, e na Plena as duas)


def _sozinhas(E, pid, of, mat):
    """as que entram na obra sem se dizer: a matéria do veio que ele ouviu (golpe_veio) e o metal que já sabe o caminho (volta_ao_fogo). {chave: a marca}"""
    m = _p(E, pid).get('marca') or {}; out = {}
    v = m.get('veio')
    if isinstance(v, dict) and v.get('bem') in mat: out['golpe_veio'] = dict(g=v.get('g', 0), bem=v['bem'])
    v = m.get('liga')
    if isinstance(v, dict) and v.get('bem') in mat: out['volta_ao_fogo'] = dict(g=v.get('g', 2), bem=v['bem'])
    return out


def abre(E, pid, peca, of, q, cap, un=None, nucleo=None, molde=None):
    """(o oficio.forjar e o oficio.pede) a obra vai abrir com as únicas ditas: confere tudo antes de qualquer preço, e devolve A = {un: {chave: o que a obra guarda, g: o degrau}, ef: os efeitos do
    preço (o mesmo evento da abertura), blocos: a mais ou a menos, quarto_paga: o quarto que se paga em blocos, muda(matéria), sem_banca, diz}. None: nada dito, nada que entre sozinho"""
    import oficio
    p = _p(E, pid); un = dict(un or {}); cat = peca['cat']; mat0 = oficio.materia_da_obra(E, pid, peca)
    if molde and unica.tem(p, 'molde', E) and not oficio.efeitos_em_uso(E, pid, of).get('molde'): un['molde'] = molde      # (a ferramenta com o molde de mestre vem antes: não gasta a única)
    so = _sozinhas(E, pid, of, mat0) if p.get('classe') or p.get('classe2') else {}
    if not un and not so: return None
    A = dict(un={}, ef=[], blocos=0, quarto_paga=q, sem_banca=False, diz='', mats=[], peca=peca, cat=cat, of=of, q=q, cap=cap, nucleo=nucleo, mat=mat0, oid=f"o{E['itens']['oseq'] + 1:04d}", lid=p['lugar'], dito=set(un))
    for k, v in un.items():
        x = unica.tem(p, k, E)
        if not x: _nada(unica.pode(E, pid, k) or f'{_nome(k)}: não é dele')
        o, g, n, _ = x; rec, ctx = unica.feita(k)(E, pid, k, n, obra=A, val=v)
        if k != 'fogo_do_vizinho' and cap and k in ('bigorna_real', 'carcaca_unica') and dobra(E, pid, {k: dict(g=_gv(E, pid, k, g))}, cap): _nada(f"{o['nome']} já rola {oficio._na(cap)} duas vezes: o capricho não se soma no mesmo dado (escolha outra parte)")
        if not ctx.pop('de_graca', None):
            ctx = dict(dict(alvo=A['oid']) if n.get('por') == 'obra' else {}, **ctx); m = unica.pode(E, pid, k, **ctx)
            if m: _nada(m)
            A['ef'] += _gasta(E, pid, k, **ctx)
        A['un'][unica._base(k)] = dict(rec, g=_gv(E, pid, k, g)); A['diz'] += f"; {o['nome']}" + (f": {rec['diz']}" if rec.get('diz') else '')
    if len([k for k in A['un'] if k in ('molde', 'solda_pacto')]) > 1: _nada('a Solda de Pacto toma o lugar do molde: uma das duas')
    for k, rec in so.items():
        A['un'][k] = rec; A['ef'].append(['pessoa', pid, 'marca.' + ('veio' if k == 'golpe_veio' else 'liga'), 'poe', None]); A['diz'] += f"; {_nome(k)} (a matéria que ele guardou)"
    def muda(mat):
        mat = dict(mat)
        for b, q_ in A['mats']: mat[b] = max(0, mat.get(b, 0) + q_)
        return {b: q_ for b, q_ in mat.items() if q_ > 0}
    A['muda'] = muda
    return A


def conta_obra(E, pid, un, of, cat, peca, q, cap, lid=None):
    """(o oficio.valor) O QUE AS ÚNICAS DESTA OBRA RENDEM, para a conta exata: {soma: {parte: [(o nome, quanto)]}, prumo: [(o nome, quanto)], tempera, duas, anula: as partes, anula_n, firme, fixo, vinte2,
    atr: {parte: os atributos}, nucleo, lastro, fagulha, blocos}"""
    w = dict(soma={}, prumo=[], tempera=0, duas=[], anula=[], anula_n=0, firme=False, fixo=[], vinte2=[], atr={}, nucleo=None, lastro=False, fagulha=False, blocos=0)
    c = dict(of=of, cat=cat, peca=peca, q=q, cap=cap, lid=lid or _p(E, pid).get('lugar'), un=un)
    for k, rec in un.items():
        if isinstance(rec, dict): unica.feita(k, 'fora')(E, pid, k, _num(k, rec.get('g', 0)), w=w, rec=rec, c=c)
    w['blocos'] = 0                                          # (os blocos já entraram ao abrir: o que a obra pede está na obra)
    return w


SOMA_OBRA = 24      # O LIMITE: o que as únicas somam numa obra, todas juntas (a segunda classe traz outra): perto do que falta de um ferreiro ao de um degrau acima, para nenhuma pilha pular a escada (CU8)
def _soma(w, parte, k, q):
    q = min(q, SOMA_OBRA - _somado(w))
    if q > 0: w['soma'].setdefault(parte, []).append((_nome(k), q))
def _somado(w): return sum(q for L in w['soma'].values() for _, q in L)
def _prumo(w, k, q):
    if q: w['prumo'].append((_nome(k), q))


def dados_un(w):
    """o que as únicas fazem nos dados, na forma que a conta exata guarda (o oficio._dado_un): () quando nada fazem"""
    return tuple((k, v) for k, v in (('anula', tuple(sorted(set(w['anula'])))), ('anula_n', w['anula_n']), ('duas', tuple(sorted(set(w['duas'])))), ('firme', bool(w['firme'])), ('fixo', tuple(sorted(w['fixo']))),
                                     ('vinte2', tuple(sorted(set(w['vinte2']))))) if v)


def valor(E, pid, oficio, c):
    """(o oficio.valor, a conta dos quatro dados pronta) o prumo das passivas e o das únicas ditas entram no prumo da obra, dentro do teto de todas as fontes; nunca na soma nem na categoria"""
    w = c.get('un'); pr = unica.mod(E, _p(E, pid), 'prumo', oficio=oficio, c=c) + (sum(q for _, q in w['prumo']) if w else 0)
    if pr: c['fx'] = dict(c['fx'], prumo=min(O.PRUMO_MAX, c['fx']['prumo'] + pr)); c['unica_prumo'] = pr
    if w and (w['tempera'] or w['lastro'] or w['fagulha']):
        c['fx'] = dict(c['fx'], tempera=c['fx'].get('tempera', 0) + w['tempera'], lastro=c['fx'].get('lastro') or w['lastro'], fagulha=c['fx'].get('fagulha') or w['fagulha'])
    return c


def fora_da_propria(E, pid, lid=None):
    """(o Dia 395, a resposta 4a do jogador) A FRAQUEZA DO TEMPERADOR: fora da própria oficina, o prumo de todas as fontes vale 0 e A Paciência não acende. A oficina própria é o lugar
    escrito em marca.oficina_propria. Só para o personagem: o ferreiro do mundo trabalha na oficina dele"""
    p = _p(E, pid)
    if not p.get('jogador'): return False
    import classe
    if not any('o prumo de todas as fontes vale 0' in str((classe.ficha_de(E, p[c]['chave']) or {}).get('fraqueza', '')) for c in ('classe', 'classe2') if isinstance(p.get(c), dict) and p[c].get('chave') and not p[c].get('apagada')): return False
    if em_casa(E, pid, lid or p['lugar']): return False      # (variedade)
    return (p.get('marca') or {}).get('oficina_propria') != (lid or p['lugar'])


def em_casa(E, pid, lid):      # (variedade)
    """(variedade) ali conta como a oficina dele: o laço do lado (ramos.em_casa), ou a bigorna de carroça armada (oficina_viva.carroca)"""
    e = _est(); fs = [getattr(e.da_etapa(m), f, None) for m, f in (('ramos', 'em_casa'), ('oficina_viva', 'carroca'))] if e.G.vale(E) else []      # (variedade)
    return any(f(E, pid, lid) for f in fs if f)      # (variedade)


def soma(E, pid, oficio, cat): return 0                       # o que soma no TESTE DE PASSAR (o ajuste, o encanto, a leva: oficio.conta); o das ditas numa gravação ou numa leva entra por ela (soma_dita)


def le(r):
    """o que a regra lê dos quatro dados da obra (o oficio.le_dados), com o que as únicas marcaram em cada um: o 1 que não conta, o dado calado (virado, posto da cinza, da carcaça), o 20 que vale dois.
    Quem não tem única: o le_dados de sempre"""
    P = r['partes']
    if not r.get('anula_n') and not any(x.get('anula') or x.get('calado') or x.get('vinte2') for x in P): return _of().le_dados([(x['parte'], x['dado']) for x in P])
    c = [x for x in P if x['parte'] != 'paciencia' and not x.get('calado')]; abre_ = lambda f, de=None: sum(1 for x in c if x['dado'][0] == f and (de is None or x['parte'] in de))
    uns = max(0, sum(1 for x in c if x['dado'][0] == 1 and not x.get('anula')) - r.get('anula_n', 0))
    return uns, abre_(20), abre_(19, O.FAGULHA_PARTES), sum(x['dado'].count(20) * (O.ACASO_VINTE if x['parte'] == 'acaso' else 1) * (2 if x.get('vinte2') else 1) for x in c)


# ---------- A PEÇA RUBRA ----------
def _sai(c, r, total=None):
    """(a categoria ou None, os efeitos, os cheios) do que estes dados dão, pela lei (o mesmo _resolve e a mesma conta_efeitos do remate)"""
    import oficio
    uns, vintes, n19, n20 = le(r); fx = c['fx']; fc = -1 if c['ferramenta_cat'] is None else c['ferramenta_cat']
    x = oficio._resolve(r['total'] if total is None else total, uns, vintes, c['teto'], fc, fx['prumo'], bool(fx.get('lastro'))); ce = oficio.conta_efeitos(x, n20, n19, bool(fx.get('fagulha')), fx.get('tempera', 0))
    return x['cat'], ce['efeitos'], ce['cheios']


def _troca(r, parte, dado=None, mais=0, **marcas):
    """uma cópia da rolagem com UMA parte mudada (o dado, a soma a mais, as marcas): o total e o caderno seguem juntos"""
    r = copy.deepcopy(r); i = next(i for i, x in enumerate(r['partes']) if x['parte'] == parte); x = r['partes'][i]; velho = x['soma']
    if dado is not None: x['dado'] = list(dado); r['dados'][i] = x['dado']
    x['mais'] += mais; x['soma'] = sum(x['dado']) + x['mais']; x.update({k: v for k, v in marcas.items() if v is not None}); r['total'] += x['soma'] - velho; r['mais'] = sum(y['mais'] for y in r['partes'])
    r['passou'] = r['total'] >= r['contra']; return r


def _vale(s): return 0.0 if s[0] is None else s[0] + 1 + 0.12 * s[1] + 0.05 * s[2]      # quanto vale uma saída, para quem decide sozinho (o ferreiro que o jogador não manda): a categoria primeiro, depois os efeitos


def _dos_de_novo(c, r, parte, mais=0):
    """a conta exata de rolar UMA parte de novo: [(a chance, a rolagem nova)]"""
    import oficio
    x = next(y for y in r['partes'] if y['parte'] == parte); out = []
    d = {k: v for k, v in oficio._dado_un('paciencia' if x.get('seco') else parte, {'firme': True} if c.get('un') and c['un']['firme'] else {}).items()}
    for (a1, a20, a19, n20, s), p in d.items():
        cad = [20] * (s // 20 if s % 20 else s // 20 - 1) + [s % 20 or 20] if s > 20 else [s]; out.append((p, _troca(r, parte, cad, mais)))
    return out


def escolhas_da_rubra(E, o, c, r):
    """o que quem forja pode fazer com os dados à vista: [{k, parte, ordem, preco, saidas: {categoria: chance}, vale, melhor}], pelas funções das únicas dele (dados=)"""
    pid = o['quem']; out = []
    for k in DADOS:
        x = _tem(E, pid, k)
        if not x or not unica.feita(k): continue
        for y in unica.feita(k)(E, pid, x[0]['chave'], x[2], dados=(o, c, r)) or []:
            s = {}; v = 0.0; ef = 0.0
            for p, r2 in y.pop('saidas'): z = _sai(c, r2); s[z[0]] = s.get(z[0], 0) + p; v += p * _vale(z); ef += p * z[1]
            out.append(dict(y, k=k, saidas=s, vale=v, efeitos=ef))
    return out


def _diz_saida(z): return 'perde-se' if z[0] is None else f"{_of().FEM[z[0]]}, " + (f"com {_est().tantos(z[1], 'efeito')}" if z[1] else 'sem efeito') + (f" e {_est().tantos(z[2], 'cheio')}" if z[2] else '')
def _diz_saidas(s): return ' · '.join(f"{'perde-se' if k is None else _of().FEM[k]} {_pct(q)}" for k, q in sorted(s.items(), key=lambda t: -1 if t[0] is None else t[0], reverse=True) if q >= 0.005)


def dados(E, o, c, rola, fecha=False):
    """(o oficio._remata_valor) os quatro dados da obra. Rolam uma vez; se quem forja é o personagem e tem uma única que mexe neles e ainda pode usar, a obra PÁRA com eles gravados (None: rubra).
    Quem o jogador não comanda decide na hora, pela conta (a melhor escolha, se ela melhora a peça)"""
    if o.get('dados'): return copy.deepcopy(o['dados']) if fecha else None
    r = rola(); w = c.get('un'); n = w['anula_n'] if w else 0
    if n: r['anula_n'] = n
    if r.get('posto_a_mao') or not (_p(E, o['quem']).get('classe') or _p(E, o['quem']).get('classe2')): return r
    op = escolhas_da_rubra(E, o, c, r)
    if not op: return r
    pid = o['quem']; p = _p(E, pid)
    if p.get('jogador'):
        v = copy.deepcopy(r); v.pop('fez', None)
        _est().aplica(E, _of().evento_de(o['oficio']), [['obra', o['id'], 'dados', 'poe', v], ['obra', o['id'], 'rubra', 'poe', dict(teto=c['teto'], fc=c['ferramenta_cat'], fx=dict(c['fx']), em=_agora(E))]],
                      onde=o['lugar'], quem=[pid], texto=f"{p['nome']}: os quatro dados da obra {o['id']} caíram, e a peça ainda está rubra")
        return None
    for _ in range(len(DADOS)):                             # quem não é o personagem: a conta rápida, a escolha que mais rende, uma por vez
        op = [y for y in op if not y.get('so_guarda')]; y = max(op, key=lambda t: t['vale'], default=None)
        if not y or y['vale'] <= _vale(_sai(c, r)) + 0.1: break
        r, ef = y['faz'](r); _est().aplica(E, _of().evento_de(o['oficio']), ef, onde=o['lugar'], quem=[pid], texto=f"{p['nome']}: {_nome(y['k'])} na obra {o['id']}")
        o = E['itens']['obras'][o['id']]; op = escolhas_da_rubra(E, o, c, r)
    return r


def _conta_da(E, o):
    """a conta da obra rubra: a de quando os dados caíram (o teto, o poder e os efeitos das ferramentas guardados com eles)"""
    import oficio
    c = oficio.valor(E, o['quem'], o['cat'], o['oficio'], o['lugar'], o.get('quarto') or 'acaso', o.get('capricho'), o['peca'], o.get('un')); b = o.get('rubra')
    if b: c.update(teto=b['teto'], ferramenta_cat=b['fc'], fx=dict(b['fx']))
    return c


def mesa_rubra(E, o):
    """A PEÇA RUBRA na mesa: as quatro partes como caíram, o que acontece se fechar assim, e o que ele pode fazer, com a ordem exata e a chance exata de cada escolha"""
    import oficio, teste
    if o['tipo'] != 'forjar': return mesa_falhou(E, o)
    c = _conta_da(E, o); r = copy.deepcopy(o['dados']); r.pop('fez', None); vis = teste.total_visto(r); r2 = dict(r, total=vis); r2.pop('dom', None)
    L = [f"A PEÇA ESTÁ RUBRA: a obra {o['id']}, {oficio._nome_obra(E, o)}. Os quatro dados caíram e ficam guardados nela: retomar não rola outra vez.", teste.diz(E, r2),
         '  as CDs: ' + ' · '.join(f"{oficio.FEM[k]} {O.VALOR_CD[k]}" for k in range(min(c['teto'], len(O.VALOR_CD) - 1) + 1)) + f" (o teto: {oficio.FEM[c['teto']]})",
         f"SE FECHAR ASSIM (`python3 oficio.py fecha {o['id']}`): {_diz_saida(_sai(c, r2))}."]
    op = escolhas_da_rubra(E, o, c, r2)
    if op: L.append('O QUE ELE PODE FAZER (cada dado se mexe uma vez só; a chance é a conta exata):')
    L += [f"  `python3 {y['ordem']}` ({_nome(y['k'])}): {_diz_saidas(y['saidas'])}, {f'{y["efeitos"]:.1f}'.replace('.', ',')} efeito em média; o preço: {y['preco']}" for y in op if not y.get('igual')]
    return '\n'.join(L)


def _rubra(E, pid, oid, k):
    """a obra rubra de alguém, conferida: (a obra, a conta, a rolagem guardada)"""
    import oficio
    o = oficio._obra(E, pid, oid)
    if not o.get('dados'): _nada(f"{_nome(k)}: a obra {o['id']} ainda não está rubra (os quatro dados dela não caíram: `oficio.py continua {o['id']}`)")
    if _p(E, pid)['lugar'] != o['lugar'] or _est().fora(E, pid): _nada(f"a obra {o['id']} está {oficio._em(E, o['lugar'])}: é lá que se mexe nela")
    return o, _conta_da(E, o), copy.deepcopy(o['dados'])


def _age_na_rubra(E, pid, oid, k, parte, texto, blocos=0, mais=(), **qual):
    """a única age na peça rubra: acha a escolha (k, parte), paga e grava a rolagem nova NO MESMO evento (com os blocos dela, se pede), e mostra a mesa outra vez; sem mais nada a fazer, a obra fecha"""
    import oficio, ato
    o, c, r = _rubra(E, pid, oid, k); oid = o['id']; op = [y for y in escolhas_da_rubra(E, o, c, r) if y['k'] == k]
    if not op: _nada(unica.pode(E, pid, k, alvo=oid) or f"{_nome(k)}: nenhuma parte desta obra a aceita")
    if parte is None and len({y['parte'] for y in op}) == 1: parte = op[0]['parte']
    pt = _parte(parte, o) if parte else None; y = next((y for y in op if y['parte'] == pt and all(y.get(a) == b for a, b in qual.items())), None)
    if not y: _nada(f"{_nome(k)}: diga a parte: " + ' ou '.join(dict.fromkeys(f"parte={z['parte']}" for z in op)))
    r2, ef = y['faz'](r); ef = ef + [['obra', oid, 'dados', 'poe', r2]] + list(mais); p = _p(E, pid)
    if blocos:
        n, pq = ato.passa(E, pid, blocos, oficio.evento_de(o['oficio']), esforco='pesado', mais=lambda i: ef if i == 0 else [], texto=texto, uso=('bancada', o['oficio']))
        if not n: _nada(pq or 'o corpo não deixou')
    else: _est().aplica(E, oficio.evento_de(o['oficio']), ef, onde=o['lugar'], quem=[pid], texto=texto)
    o = E['itens']['obras'][oid]; conta = y.get('conta') or ''; velho = next(x for x in r['partes'] if x['parte'] == pt); novo = next(x for x in r2['partes'] if x['parte'] == pt)
    txt = f"{texto}: {O.PARTE_NOME[pt]} {'+'.join(map(str, velho['dado']))} → {'+'.join(map(str, novo['dado']))}, {velho['soma']} → {novo['soma']}{conta}."
    c = _conta_da(E, o); r3 = copy.deepcopy(o['dados'])
    return txt + '\n' + (mesa_rubra(E, o) + '\n' + oficio._diz_larga_rubra(o) if escolhas_da_rubra(E, o, c, r3) else oficio.remata(E, oid, fecha=True)['texto'])


def _parte(parte, o):
    x = U.sem_acento(parte or ''); q = o.get('quarto') or 'acaso'
    return q if x in ('quarto', q, 'sorte' if q == 'acaso' else 'vontade') else x


def _partes_do(n, o): return [(o.get('quarto') or 'acaso') if q == 'quarto' else q for q in n.get('parte') or []]
def _livre(r, q): return next((x for x in r['partes'] if x['parte'] == q and not x.get('mexido') and not x.get('fixo') and not (x.get('calado') and not x.get('mexido'))), None)      # o dado em que nenhuma única mexeu


@faz('ultima_martelada')
def _martelada(E, pid, k, n, alvo=None, parte=None, dados=None, **x):
    """rola de novo UMA parte: até a Firmada vale o que sair; na Plena fica o melhor, e a batida soma"""
    import oficio, teste
    if dados:
        o, c, r = dados; f = oficio.ferramentas(E, pid, 'forja').get('martelo') if o['oficio'] == 'forja' else None; it = f[0] if f else None; ctx = dict(alvo=o['id'], item=it)
        if o['oficio'] != 'forja' or unica.pode(E, pid, k, **ctx): return []
        out = []; melhor = bool(n['fica_melhor']); mais = n['soma_parte'] if n['rola_de_novo'] else 0
        for q in _partes_do(n, o):
            v = _livre(r, q)
            if not v or v.get('outro'): continue              # (a parte do capricho já rolou duas vezes)
            def faz(r0, q=q, v=v):
                d = teste.rola_parte(E, f"bater de novo {oficio._na(q)} da obra {o['id']}", next(z for z in c['partes'] if z['parte'] == q), pid)
                fica = melhor and sum(v['dado']) > sum(d); r1 = _troca(r0, q, v['dado'] if fica else d, mais, mexido=k, nota=f"bateu de novo: {'+'.join(map(str, v['dado']))} e {'+'.join(map(str, d))}")
                return r1, _gasta(E, pid, k, **ctx)
            sai = _dos_de_novo(c, r, q, mais)
            if melhor: sai = [(p_, r_ if sum(next(z for z in r_['partes'] if z['parte'] == q)['dado']) >= sum(v['dado']) else _troca(r, q, None, mais)) for p_, r_ in sai]
            out.append(dict(parte=q, faz=faz, saidas=sai, ordem=f"oficio.py martelada {o['id']} parte={q}",
                            preco=f"{n['cansaco']} de cansaço" + (f" e {-n['durabilidade']} de durabilidade do martelo" if it else '') + ('; fica o melhor dos dois' if melhor else '; vale o que sair, mesmo pior')))
        return out
    return _age_na_rubra(E, pid, alvo, k, parte, f"{_p(E, pid)['nome']} bate mais uma vez na peça rubra")


@faz('avesso')
def _avesso(E, pid, k, n, alvo=None, parte=None, dados=None, couro=None, **x):
    """vira UM dado: vale a face de baixo, até o limite do degrau; não conta como 20, e o 1 virado deixa de pesar"""
    if dados:
        o, c, r = dados; m = 'couro'; un = n['materia_custa'].get(m, 0); b = unica.acha_materia(_p(E, pid), m, un, couro); ctx = dict(alvo=o['id'], materia={m: b})
        if o['oficio'] != 'couro' or unica.pode(E, pid, k, **ctx): return []
        out = []
        for q in _partes_do(n, o):
            v = _livre(r, q); novo = min(n['vale_ate'], 21 - v['dado'][0]) if v else 0
            if not v or novo <= sum(v['dado']) and v['dado'][0] != 1: continue      # (só se vira o dado ruim)
            faz = lambda r0, q=q, v=v, novo=novo: (_troca(r0, q, [novo], 0, mexido=k, calado=True, nota=f"virado do avesso: era {v['dado'][0]}"), _gasta(E, pid, k, **ctx))
            out.append(dict(parte=q, faz=faz, saidas=[(1.0, _troca(r, q, [novo], 0, calado=True))], ordem=f"oficio.py avesso {o['id']} parte={q}", preco=f"o {v['dado'][0]} vira {novo}; " + (f"{un} de couro e " if un else '') + f"{_est().tantos(n['blocos'], 'bloco')} a mais"))
        return out
    return _age_na_rubra(E, pid, alvo, k, parte, f"{_p(E, pid)['nome']} vira a pele do avesso", blocos=n['blocos'])


def _brasas(E, pid): return [b for b in (_p(E, pid).get('marca') or {}).get('brasas') or [] if b['ate'] >= _dia(E)]


@faz('brasa_na_cinza')
def _brasa(E, pid, k, n, alvo=None, parte=None, dados=None, como=None, **x):
    """CINZA: cobre um dado alto e o guarda (nesta obra ele passa a valer pouco). BRASA: põe o guardado no lugar de um dado ruim de outra obra do mesmo ofício e da mesma matéria"""
    if dados:
        o, c, r = dados; out = []; bs = _brasas(E, pid); m0 = _p(E, pid).get('marca') or {}
        if len(bs) < n['guarda'] and not unica.pode(E, pid, k):
            for v in r['partes']:
                if not _livre(r, v['parte']) or v.get('seco') or v['dado'][0] < n['guarda_de']: continue
                vale = min(n['entra_valendo_ate'], v['dado'][0]); b = dict(oficio=o['oficio'], cat=min(o['cat'], M.MATERIA_ATE), vale=vale, ate=_dia(E) + n['dias'], de=o['id'])
                faz = lambda r0, q=v['parte'], b=b, v=v: (_troca(r0, q, [n['no_lugar_vale']], 0, mexido=k, calado=True, nota=f"o {v['dado'][0]} foi para a cinza"), _gasta(E, pid, k) + [['pessoa', pid, 'marca.brasas', 'poe', _brasas(E, pid) + [b]]])
                out.append(dict(parte=v['parte'], como='cinza', faz=faz, saidas=[(1.0, _troca(r, v['parte'], [n['no_lugar_vale']], 0, calado=True))], ordem=f"oficio.py cinza {o['id']} parte={v['parte']}", so_guarda=True,
                                preco=f"guarda o {v['dado'][0]} por {n['dias']} dias (entra noutra obra valendo {vale}); nesta, o dado passa a valer {n['no_lugar_vale']}; {_est().tantos(n['blocos'], 'bloco')} para cobrir a brasa"))
        if not o.get('brasa_posta'):
            for i, b in enumerate(m0.get('brasas') or []):
                if b['ate'] < _dia(E) or b['oficio'] != o['oficio'] or not b['cat'] <= min(o['cat'], M.MATERIA_ATE) <= b['cat'] + n['categoria_acima'] or b.get('de') == o['id']: continue
                for v in r['partes']:
                    if not _livre(r, v['parte']) or v.get('seco') or v['dado'][0] >= b['vale']: continue
                    faz = lambda r0, q=v['parte'], b=b, v=v: (_troca(r0, q, [b['vale']], 0, mexido=k, calado=True, nota=f"a brasa guardada: era {v['dado'][0]}"),
                                                             [['pessoa', pid, 'marca.brasas', 'poe', [y for y in (_p(E, pid).get('marca') or {}).get('brasas') or [] if y != b] or None], ['obra', o['id'], 'brasa_posta', 'poe', True]] + unica.solta(E, pid, k))
                    out.append(dict(parte=v['parte'], como='brasa', faz=faz, saidas=[(1.0, _troca(r, v['parte'], [b['vale']], 0, calado=True))], ordem=f"oficio.py brasa {o['id']} parte={v['parte']}", preco=f"a brasa guardada ({b['vale']}) entra no lugar do {v['dado'][0]}"))
        return out
    como = como or 'brasa'; p = _p(E, pid)
    if como == 'brasa' and not _brasas(E, pid): _nada(f"{_nome(k)}: não há brasa na cinza (guarda-se com `oficio.py cinza OBRA parte=P`, num dado de {n['guarda_de']} ou mais)")
    return _age_na_rubra(E, pid, alvo, k, parte, f"{p['nome']} cobre a brasa de cinza" if como == 'cinza' else f"{p['nome']} põe a brasa guardada no fogo de hoje", blocos=n['blocos'] if como == 'cinza' else 0, como=como)


def _gole(E, pid, n): return max(1, math.ceil(-n['pv'] * _est().pv_max(_p(E, pid))))
def _aguenta(E, pid, n): return _p(E, pid)['pv'] - _gole(E, pid, n) >= 1


def _sangue_preso(E, pid, n, k):
    """os efeitos do PV que é preço e NÃO VOLTA por uns dias (pv_dias): o PV máximo fica menor até lá (marca.pv_preso; o estado.pv_max lê)"""
    q = _gole(E, pid, n); ant = [x for x in (_p(E, pid).get('marca') or {}).get('pv_preso') or []]
    if not _aguenta(E, pid, n): _nada(f"{_nome(k)}: pede {q} de PV, e o preço não pode matar ({_nm(E, pid)} tem {_p(E, pid)['pv']})")
    return [['pessoa', pid, 'pv', 'soma', -q], ['pessoa', pid, 'marca.pv_preso', 'poe', ant + [dict(q=q, ate=_dia(E) + n['pv_dias'], por=k)]]]


@faz('ferro_com_sede')
def _sede(E, pid, k, n, alvo=None, parte=None, dados=None, **x):
    """um gole: o PV dele empurra UMA parte da obra; o terceiro na mesma obra deixa dívida"""
    if dados:
        o, c, r = dados; g = o.get('goles', 0); sem = ('pv',) if n['divida_no_terceiro'] and g >= 2 else ('pv', 'divida'); ctx = dict(alvo=o['id'], sem=sem)
        if unica.pode(E, pid, k, **ctx) or not _aguenta(E, pid, n): return []
        if _somado(conta_obra(E, pid, o.get('un') or {}, o['oficio'], o['cat'], o['peca'], o.get('quarto'), o.get('capricho'), o['lugar'])) + (g + 1) * n['soma_parte'] > SOMA_OBRA: return []      # (o limite das únicas numa obra)
        faz = lambda r0, q: (_troca(r0, q, None, n['soma_parte'], nota='o ferro bebeu'), _gasta(E, pid, k, **ctx) + _sangue_preso(E, pid, n, k) + [['obra', o['id'], 'goles', 'poe', g + 1]])
        return [dict(parte=v['parte'], igual=i > 0, faz=(lambda r0, q=v['parte']: faz(r0, q)), saidas=[(1.0, _troca(r, v['parte'], None, n['soma_parte']))], ordem=f"oficio.py sede {o['id']} parte=PARTE",      # (a soma é a mesma em qualquer parte: a mesa a diz uma vez)
                     preco=f"+{n['soma_parte']} na parte que ele disser; {_pct(-n['pv'])} do PV máximo, que não volta por {n['pv_dias']} dias" + ('' if 'divida' in sem else f" e {n['divida']} de dívida")) for i, v in enumerate(r['partes'])]
    return _age_na_rubra(E, pid, alvo, k, parte or 'tecnica', f"{_p(E, pid)['nome']} sangra na bacia, e o ferro bebe")


# ---------- O QUE A ÚNICA RENDE, antes de abrir (o oficio.pede) ----------
def _politica(c, of, q, cap, alvo, parte, mexe):
    """a chance exata de a peça sair na categoria `alvo` ou acima quando, vistos os quatro dados, ele pode mexer em UMA parte: mexe=('de_novo', a soma a mais, fica o melhor) ou ('face', f(a primeira
    face, a soma do dado) → o que passa a valer, ou None). Ele só mexe quando a peça ficaria abaixo do alvo (é o que a mesa lhe mostra)"""
    import oficio
    un = dict(c.get('un_d') or ()); fx = c['fx']; fc = -1 if c['ferramenta_cat'] is None else c['ferramenta_cat']; J = None; n1 = un.get('anula_n', 0)
    def um(x): d = oficio._dado_un(x, un) if un else oficio._dado(x); return oficio._melhor(d) if x == cap or x in (un.get('duas') or ()) else d
    for x in O.PARTES + (q,):
        if x != parte: J = um(x) if J is None else oficio._junta(J, um(x), O.UNS_PERDE + n1)
    o = {}; meu = {}; memo = {}
    for (a, b, _, _, s), p in J.items(): o[(a, b, s)] = o.get((a, b, s), 0) + p
    for (a, b, _, _, s), p in um(parte).items(): meu[(a, b, s)] = meu.get((a, b, s), 0) + p
    def ok(uns, v, s):
        kk = (min(O.UNS_PERDE, max(0, uns - n1)), min(O.VINTES_PRIMA, v), s)
        if kk not in memo: z = oficio._resolve(c['soma'] + s, kk[0], kk[1], c['teto'], fc, fx['prumo'], bool(fx.get('lastro')))['cat']; memo[kk] = z is not None and z >= alvo
        return memo[kk]
    tot = 0.0
    for (ua, va, sa), pa in o.items():
        ficam = sum(p for (a, b, s), p in meu.items() if ok(ua + a, va + b, sa + s)); rui = [((a, b, s), p) for (a, b, s), p in meu.items() if not ok(ua + a, va + b, sa + s)]
        if rui and mexe[0] == 'de_novo':
            novo = {k: sum(p for (a, b, s), p in meu.items() if ok(ua + a, va + b, sa + s + mexe[1])) for k in (0,)}[0]; ficam += sum(p for _, p in rui) * novo
        elif rui:
            for (a, b, s), p in rui:
                v = mexe[1](1 if a else 20 if b else s, s)
                if v is not None and ok(ua, va, sa + v): ficam += p
        tot += pa * ficam
    return tot


def rende(E, pid, peca, of, q, cap, un, c):
    """(o oficio.pede) as linhas do que as únicas dele rendem nesta obra: as ditas (com e sem) e as que mexem nos dados (a melhor parte, bem usada). A conta exata; nada rola"""
    import oficio
    p = _p(E, pid); cat = peca['cat']; alvo = min(cat, c['teto']); L = []
    if not (p.get('classe') or p.get('classe2')): return L
    acima = lambda ch: sum(v for k, v in ch.items() if k is not None and k >= alvo)
    if un:
        c0 = oficio.valor(E, pid, cat, of, quarto=q, capricho=cap, peca=peca)
        L.append('AS ÚNICAS ditas nesta obra (' + ', '.join(_nome(k) for k in un) + f"): {oficio.FEM[alvo]} ou melhor de {_pct(acima(c0['chances']))} para {_pct(acima(c['chances']))}; a soma de {c0['soma']} para {c['soma']}; o prumo de {c0['fx']['prumo']} para {c['fx']['prumo']}; de {_vezes(round(oficio.efeitos_de(c0)['efeitos'], 2))} para {_vezes(round(oficio.efeitos_de(c)['efeitos'], 2))} efeito por obra.")
        if un.get('runa_brasa'):                            # a runa rola à parte, quando a peça nasce
            n = _num('runa_brasa', un['runa_brasa']['g']); k = oficio.conta(E, pid, cat, 'encanto', p['lugar']); a = 1 - (1 - k['acerta']) ** (1 + n['rola_de_novo'])
            L.append(f"A runa na brasa rola à parte, quando a peça nasce: pega {_pct(a)}; se falhar por mais de {n['racha_por'] - 1}, a peça racha e cai uma categoria.")
    base = acima(c['chances']); ditas_ = []
    for k in DADOS:
        x = unica.tem(p, k, E)
        if not x: continue
        n = x[2]; o = dict(quarto=q, id=None); partes = [z for z in _partes_do(n, o) if z != cap] or [z for z in O.PARTES + (q,) if z != cap]
        if k == 'ultima_martelada' and of == 'forja': v = max(_politica(c, of, q, cap, alvo, z, ('de_novo', n['soma_parte'], bool(n['fica_melhor']))) for z in partes)
        elif k == 'avesso' and of == 'couro': v = max(_politica(c, of, q, cap, alvo, z, ('face', lambda f, s: min(n['vale_ate'], 21 - f))) for z in partes)
        elif k == 'brasa_na_cinza' and any(b['oficio'] == of and b['cat'] <= min(cat, M.MATERIA_ATE) <= b['cat'] + n['categoria_acima'] for b in _brasas(E, pid)):
            g = max(b['vale'] for b in _brasas(E, pid) if b['oficio'] == of); v = max(_politica(c, of, q, cap, alvo, z, ('face', lambda f, s: g if s < g else None)) for z in partes if z != 'paciencia')
        elif k == 'ferro_com_sede' and of in O.VALOR_OFICIOS and n['pv'] < 0: v = _politica(c, of, q, cap, alvo, 'tecnica', ('face', lambda f, s: None)); v = max(v, _com_soma(c, alvo, n['soma_parte'] * n['usos']))
        else: continue
        ditas_.append(f"{x[0]['nome']}, bem {'usado' if x[0]['nome'].startswith('o ') else 'usada'} depois dos dados: de {_pct(base)} para {_pct(v)}")
    if ditas_: L.append(f"Com os dados na mesa a obra pára, e ele ainda pode agir ({oficio.FEM[alvo]} ou melhor): " + ' · '.join(ditas_) + '.')
    return L


def _com_soma(c, alvo, mais):
    """a chance exata do alvo com `mais` na soma (o gole de sangue: uma parte sobe tanto)"""
    import oficio
    d = oficio.dist_valor(c['soma'] + mais, c['teto'], -1 if c['ferramenta_cat'] is None else c['ferramenta_cat'], c['quarto'], c['capricho'], c.get('un_d') or ()); return sum(v for k, v in d.items() if k is not None and k >= alvo)


# ---------- O TESTE DE PASSAR (a gravação e a leva): o que se diz ao abrir, e a segunda vez de quem falhou ----------
def abre_teste(E, pid, un, ctx):
    """(encanto.gravar, alquimia.fazer) as únicas ditas numa gravação ou numa leva: a mesma forma do `abre` (a função muda A: mat, blocos)"""
    if not un: return None
    A = dict(ctx, un={}, ef=[], blocos=0, mats=[], diz='', oid=f"o{E['itens']['oseq'] + 1:04d}", lid=_p(E, pid)['lugar'])
    for k, v in un.items():
        x = unica.tem(_p(E, pid), k, E)
        if not x: _nada(unica.pode(E, pid, k) or f'{_nome(k)}: não é dele')
        o, g, n, _ = x; rec, cx = unica.feita(k)(E, pid, k, n, obra=A, val=v)
        if not cx.pop('de_graca', None): A['ef'] += _paga(E, pid, k, **dict(dict(alvo=A['oid']) if n.get('por') == 'obra' else {}, **cx))
        A['un'][unica._base(k)] = dict(rec, g=_gv(E, pid, k, g)); A['diz'] += f"; {o['nome']}" + (f": {rec['diz']}" if rec.get('diz') else '')
    return A


def soma_dita(E, o, k):
    """(encanto.remata, alquimia.remata) o que as únicas ditas somam no teste desta obra: entra no `mais` da conta (a mesa o diz)"""
    v = sum(int(unica.feita(q, 'fora')(E, o['quem'], q, _num(q, r.get('g', 0)), teste=o, rec=r) or 0) for q, r in (o.get('un') or {}).items())
    if v: k['mais'] += v; k['soma'] += v; k['unica'] = k.get('unica', 0) + v
    return k


def diz_soma(k): return '' if not k.get('unica') else f", a única {_mais(k['unica'])}"


DE_NOVO = dict(leva='segunda_fervura', gravar='nome_penhorado')      # a que rola outra vez o teste que falhou


def rola_teste(E, o, k, rola, fecha=False):
    """o teste da gravação ou da leva. Rola uma vez; se FALHOU (a matéria ia embora) e quem a fez é o personagem e tem a única que o deixa tentar de novo, a obra pára com o dado guardado (None).
    Quem não é o personagem usa a sua na hora"""
    if o.get('dados'): return copy.deepcopy(o['dados']) if fecha else None
    r = rola(); q = DE_NOVO.get(o['tipo']); pid = o['quem']; p = _p(E, pid); x = _tem(E, pid, q) if q and not o.get('runa') else None
    if not x or r['total'] - r['contra'] > -O.POR_POUCO or not unica.feita(q) or not unica.feita(q)(E, pid, q, x[2], cabe=o): return r
    if not p.get('jogador'): return unica.feita(q)(E, pid, q, x[2], outra=(o, r), alvo=o['id'])
    v = copy.deepcopy(r); v.pop('fez', None)
    _est().aplica(E, _of().evento_de(o['oficio']), [['obra', o['id'], 'dados', 'poe', v]], onde=o['lugar'], quem=[pid], texto=f"{p['nome']}: {_of()._nome_obra(E, o)} falha, e ainda há o que tentar")
    return None


def mesa_falhou(E, o):
    import teste
    q = DE_NOVO[o['tipo']]; r = dict(o['dados']); r['total'] = teste.total_visto(o['dados']); r.pop('dom', None); arq = 'alquimia.py ferve' if o['tipo'] == 'leva' else 'encanto.py penhora'
    return (f"{_of()._nome_obra(E, o)[0].upper() + _of()._nome_obra(E, o)[1:]} FALHOU, e o dado fica guardado na obra {o['id']}:\n{teste.diz(E, r)}\n"
            f"SE FECHAR ASSIM (`python3 oficio.py fecha {o['id']}`): a matéria se perde" + (', e a peça sofre o que a falha manda' if o['tipo'] == 'gravar' else '') + f".\n  `python3 {arq} {o['id']}` ({_nome(q)}): rola de novo, uma vez, e vale o que sair.")


# ---------- OS BLOCOS DA OBRA ----------
COM_BLOCO = ('vigilia_brasa', 'forja_fria', 'bigorna_real', 'fogo_sem_lenha')      # as que cobram por bloco, ou que seguram quantos cabem agora


def vela_aberta(o):
    r = (o.get('un') or {}).get('vigilia_brasa'); return bool(r) and o.get('vigilia_n', 0) < r.get('noite', 0)      # a vigília ainda corre: o sono não derruba


def vela(E, pid, o):
    """(o oficio.continua ... vigilia) a vigília começa numa obra já aberta"""
    if vela_aberta(o): return
    k = 'vigilia_brasa'; x = _tem(E, pid, k) or _nada(unica.pode(E, pid, k, alvo=o['id']) or _nome(k)); oid = o['id']
    if o['tipo'] != 'forjar': _nada(f"{_nome(k)} é da obra da forja e do couro")
    if k in (o.get('un') or {}): _nada(f"{_nome(k)}: já houve vigília nesta obra")
    A = dict(blocos=0, base=max(0, o['pede'] - o['blocos'])); rec, ctx = _vigilia(E, pid, k, x[2], obra=A, val=True); m = unica.pode(E, pid, k, alvo=oid, **ctx)
    if m: _nada(m)
    _est().aplica(E, _of().evento_de(o['oficio']), _gasta(E, pid, k, alvo=oid, **ctx) + [['obra', oid, 'un', 'poe', dict(o.get('un') or {}, **{k: dict(rec, g=_gv(E, pid, k, x[1]))})]] + ([['obra', oid, 'pede', 'soma', A['blocos']]] if A['blocos'] else []),
                  onde=o['lugar'], quem=[pid], texto=f"{_p(E, pid)['nome']} abre a vigília da brasa na obra {oid}")


def blocos(E, pid, o, n):
    """(o oficio.continua) quantos blocos cabem agora com as únicas desta obra, o que cada um cobra a mais, e o que a mesa lê"""
    fs = []; txt = ''
    for k, rec in (o.get('un') or {}).items():
        if k not in COM_BLOCO or not isinstance(rec, dict): continue
        nk = _num(k, rec.get('g', 0)); fn = unica.feita(k); q, t = fn(E, pid, k, nk, quantos=(o, n), rec=rec); n = min(n, q); txt += t; fs.append((fn, k, nk, rec))
    return n, (lambda i: [y for fn, k, nk, rec in fs for y in fn(E, pid, k, nk, bloco=(o['id'], i), rec=rec)]) if fs else None, txt


def _mana(E, pid, n, k):
    """o preço em Mana de quem, na Plena, pode pagar parte em cansaço (paga_em_cansaco: a fração da Mana que o corpo cobre, 1 por 1): (o que o `gasta` não cobra, os efeitos)"""
    q = n.get('mana_custa') or 0; fr = n.get('paga_em_cansaco') or 0; tem = _est().mana(_p(E, pid))
    if not q or tem >= q or not fr or q - tem > int(q * fr): return (), []
    return ('mana_custa',), ([['pessoa', pid, 'mana', 'soma', -int(tem)]] if tem else []) + [['pessoa', pid, 'cansaco', 'soma', q - int(tem)]]


# ---------- a obra que fecha ----------
def nasce(E, o, c, r, it, ef):
    """(o oficio._remata_valor) a obra fechou, antes do evento: cada única dita nela responde (muda `it` e `ef`). Devolve o que a mesa lê a mais"""
    L = []
    if it is not None and o.get('materia'): it['obra_levou'] = dict(o['materia'])      # (o conserto da prata) a peça guarda o que a obra LEVOU de verdade (a matéria e a categoria dela, já com o poupa-ferro): é disso que a Volta ao Fogo devolve
    for k, rec in (o.get('un') or {}).items():
        if not isinstance(rec, dict): continue
        t = unica.feita(k)(E, o['quem'], k, _num(k, rec.get('g', 0)), nasce=dict(o=o, c=c, r=r, it=it, ef=ef), rec=rec)
        if t: L.append(t)
    x = _tem(E, o['quem'], 'sabor_forja')
    if x and _limalha(E, _p(E, o['quem']), x[2], c=c): ef.append(['pessoa', o['quem'], 'marca.limalha_dia', 'poe', _dia(E)]); L.append(f"{_nome('sabor_forja')} entrou nela ({_mais(x[2]['prumo'])} de prumo)")
    return ''.join(f'; {t}' for t in L)


def larga(E, o):
    """(o oficio.larga) a obra largada: a vaga da que é uma de cada vez volta"""
    return [x for k, rec in (o.get('un') or {}).items() if isinstance(rec, dict) and _num(k, rec.get('g', 0)).get('por') == 'de cada vez' for x in unica.solta(E, o['quem'], k, rec.get('alvo'))]


def conserto(E, pid, oficio, por_bloco): return max(por_bloco, unica.mod(E, _p(E, pid), 'conserto', oficio=oficio))      # os pontos por bloco de conserto: vale a melhor fonte


def _une(it, k, **v): it.setdefault('unicas', {})[k] = v      # a marca que a única deixa numa peça que nasce agora


# ---------- as que se dizem ao abrir ----------
@unica.passiva('fogo_certo', 'prumo')
def _fogo_certo(E, p, n, oficio=None, c=None, **x): return n['prumo'] if c and c['cat'] >= 1 and oficio == 'forja' else 0      # só na matéria Incomum ou melhor
@unica.passiva('mao_correia', 'conserto')
def _mao_correia(E, p, n, oficio=None, **x): return n['conserto_por_bloco'] if oficio == 'couro' else 0
@unica.passiva('mao_vila', 'conserto')
def _mao_vila(E, p, n, oficio=None, **x): return n['conserto_por_bloco'] if oficio == 'forja' else 0
@unica.passiva('olho_oficina', 'le')
def _olho_oficina(E, p, n, peca=None, **x): return n['le'] if peca else 0
@unica.passiva('ps_alq_leva', 'materia_volta')
def _leva_limpa(E, p, n, oficio=None, **x): return n['materia_volta'] if oficio == 'alquimia' else 0
@unica.passiva('peca_canta', 'prumo')
def _peca_canta(E, p, n, c=None, **x):
    """a peça que leva a runa na brasa: mais prumo (e mais, com a runa de grau 2 ou acima)"""
    g = ((c or {}).get('un') or {}).get('runa'); return 0 if g is None else max(n['prumo'], n['prumo_se_grau2'] if g >= 2 else 0)


@faz('fogo_do_vizinho')
def _atica(E, pid, k, n, alvo=None, w=None, rec=None, c=None, nasce=None, **x):
    """cuida do fogo de uma obra, dele ou de outro: o PROCESSO soma, e o 1 dele não conta, se ele estiver ali quando ela fecha"""
    if w is not None:
        q = _p(E, rec['quem'])
        if q.get('lugar') == c['lid'] and q.get('estado') == 'vivo' and not _est().fora(E, rec['quem']): _soma(w, n['parte'], k, n['soma_parte']); w['anula'] += [n['parte']] * n['anula_um']
        return
    if nasce:
        o = nasce['o']; dono = _p(E, o['quem'])
        if rec['quem'] == o['quem'] or any(m.get('de') == rec['quem'] and m.get('o_que') == 'cuidou do fogo da obra dele' and _dia(E) - m.get('dia', 0) < 7 for m in dono.get('memoria') or []): return ''
        import gente; nasce['ef'] += gente.lembra(E, o['quem'], rec['quem'], 'cuidou do fogo da obra dele', n['opiniao'], ajudou=True); return f"{_p(E, rec['quem'])['nome']} cuidou do fogo"
    o = E['itens'].get('obras', {}).get(alvo) or _nada(f'{_nome(k)}: diga a obra (o id dela: `oficio.py ver`); não há a obra "{alvo}"'); p = _p(E, pid)
    if o['tipo'] != 'forjar' or o.get('dados'): _nada(f"{_nome(k)}: a obra {alvo} " + ('já está rubra: os dados caíram' if o.get('dados') else 'não vai ao fogo'))
    if o['lugar'] != p['lugar'] or _est().fora(E, pid): _nada(f"a obra {alvo} não está onde {p['nome']} está")
    if any(z in (o.get('un') or {}) for z in ('fogo_do_vizinho', 'tempera_azeda')): _nada(f"{_nome(k)}: o PROCESSO desta obra já tem quem o guarde (uma só das duas: o fogo cuidado ou a Têmpera Azeda)")
    m = unica.pode(E, pid, k)
    if m: _nada(m)
    _est().aplica(E, _of().evento_de(o['oficio']), _gasta(E, pid, k) + [['obra', alvo, 'un', 'poe', dict(o.get('un') or {}, fogo_do_vizinho=dict(g=_gv(E, pid, k, _tem(E, pid, k)[1]), quem=pid))]], onde=o['lugar'], quem=list(dict.fromkeys([pid, o['quem']])),
                  texto=f"{p['nome']} cuida do fogo da obra {alvo}")
    return f"{p['nome']} toma conta do fogo da obra {alvo} ({_of()._nome_obra(E, o)}): o PROCESSO dela soma {_mais(n['soma_parte'])}, e o 1 que sair nele não conta, se {p['nome']} estiver ali quando ela fechar."


@faz('runa_brasa')
def _runa_na_brasa(E, pid, k, n, obra=None, val=None, w=None, rec=None, nasce=None, **x):
    """crava a runa no ferro ainda vermelho: no remate o encanto rola à parte, sem os blocos dele"""
    import encanto, magia_mundo
    if obra is not None:
        f = str(val); p = _p(E, pid); L = E['itens']['itens']
        if f not in T.FEITICOS or f in T.TRUQUES or T.FEITICOS[f]['grau'] >= 5: _nada(f'{_nome(k)}: "{f}" não é feitiço que se grave (os que há: {", ".join(z for z in T.FEITICOS if z not in T.TRUQUES and T.FEITICOS[z]["grau"] < 5 and not T.FEITICOS[z].get("var"))})')      # (variedade) var
        if obra['peca']['tipo'] not in _est().COM_ENCANTO: _nada(f"{_nome(k)}: só a arma, a armadura e o escudo levam encanto")
        if f not in (p.get('feiticos') or []) and not any(it.get('dono') == pid and it.get('tipo') == 'escrito' and f in (it.get('feiticos') or []) for it in L.values()): _nada(f"{p['nome']} não sabe {T.nome_feitico(f)}, nem o tem escrito")
        if obra['cat'] > n['sem_essencia_ate']: obra['mats'] += list(encanto.essencia(obra['cat']).items())
        g = min(n['grau_max'], max(1, magia_mundo.mao(p, magia_mundo.trad_de(p, f)) // 2)); return dict(feitico=f, grau=g, diz=f'{T.nome_feitico(f)}, grau {g}'), {}
    if w is not None: w['runa'] = rec['grau']; return
    if nasce:
        import teste, oficio
        it = nasce['it']; ef = nasce['ef']; o = nasce['o']; nm = T.nome_feitico(rec['feitico'])
        if it is None: return f'a runa de {nm} se perde com a peça'
        c = oficio.conta(E, pid, it['cat'], 'encanto', o['lugar']); vezes = 0
        while True:
            r = teste.rola(E, f"a runa de {nm} na brasa", 'Afinidade', c['contra'], mais=c['mais'], quem=pid, **oficio._bonus_lei(_p(E, pid), c), **({'dom': c['oculto']} if c['oculto'] else {})); m = r['total'] - r['contra']
            if m >= 0 or vezes >= n['rola_de_novo']: break
            vezes += 1
        txt = f"a runa na brasa ({teste.total_visto(r)} contra {r['contra']}{', a segunda vez' if vezes else ''}): "
        if m >= 0: it.setdefault('encantos', []).append(dict(feitico=rec['feitico'], grau=rec['grau'], feito_por=pid, dia=_dia(E), gasto=None)); it['historia'].append(f"Dia {_dia(E)}: {_p(E, pid)['nome']} cravou {nm} nela, na brasa"); return txt + f'{nm} pega (grau {rec["grau"]})'
        if m > -n['racha_por']: return txt + f'{nm} não pega; a peça não sente'
        return txt + f"RACHA: {nm} não pega, e " + _rebaixa(it)
    _so_ao_abrir(k, 'oficio.py forjar PEÇA CATEGORIA runa=FEITIÇO')


def _rebaixa(it):
    """a peça que nasce cai uma categoria (a runa que rachou): o nome, a durabilidade e os efeitos da de baixo; a Comum fica tosca"""
    import oficio
    if it['cat'] <= 0: it['dur'][0] = max(1, int(it['dur'][1] * O.TOSCA)); return 'a peça Comum sai tosca'
    velho = it['cat']; c = velho - 1; dm = T.DUR[c] if hasattr(T, 'DUR') else it['dur'][1]
    for a, b in ((T.CATS[velho], T.CATS[c]), (oficio.FEM[velho], oficio.FEM[c])): it['nome'] = it['nome'].replace(a, b)
    it.update(cat=c, dur=[min(it['dur'][0], dm), dm], teto_efeitos=min(it.get('teto_efeitos') or 0, O.efeitos_max(c))); cabe = max(0, it['teto_efeitos'] - len(it.get('efeitos') or [])); it['efeitos'] = it['efeitos'][:it['teto_efeitos']]
    for q, lim in (('efeitos_livres', cabe), ('cheios_livres', min(cabe, it.get('efeitos_livres') or 0))):
        if q in it: it[q] = min(it[q], lim)
        if not it.get(q): it.pop(q, None)
    return f'a peça cai para {oficio.FEM[c]}'


@faz('vigilia_brasa')
def _vigilia(E, pid, k, n, obra=None, val=None, w=None, rec=None, c=None, quantos=None, bloco=None, nasce=None, **x):
    """a noite inteira na bancada sem a pena do sono: cada bloco da vigília cobra sono a mais, e a cama do dia seguinte cura pela metade"""
    if obra is not None:
        cada = n['blocos_menos_cada']; base = obra.get('base') or O.blocos_da_obra(obra['cat'], obra['q'], obra['cap'])
        if cada: obra['blocos'] -= base // cada
        return dict(noite=n['blocos_noite'], diz=f"até {n['blocos_noite']} blocos sem a pena do sono"), dict(sem=('sono',))
    if w is not None:
        _prumo(w, k, n['prumo']); p = _p(E, pid); import corpo; t = _agora(E); sem = dict(p, corpo=dict(p['corpo'], sono=0)); _soma(w, 'tecnica', k, corpo.pena(sem, t) - corpo.pena(p, t)); return
    if quantos:
        o, q = quantos; f = max(0, rec['noite'] - o.get('vigilia_n', 0)); return (min(q, f) if f else q), (f' (a vigília: restam {f} blocos sem a pena do sono)' if f else '')
    if bloco: return [['pessoa', pid, 'sono', 'soma', n['sono']], ['obra', bloco[0], 'vigilia_n', 'soma', 1], ['pessoa', pid, 'marca.velou', 'poe', _dia(E)]] if vela_aberta(E['itens']['obras'][bloco[0]]) else []
    if nasce: return ''
    _so_ao_abrir(k, 'oficio.py forjar PEÇA CATEGORIA vigilia` (ou, na obra já aberta, `python3 oficio.py continua OBRA vigilia')


@faz('nao_treme')
def _nao_treme(E, pid, k, n, obra=None, w=None, nasce=None, **x):
    """bate devagar: um 1 não conta (na Plena, dois), e o 20 não rola de novo"""
    if obra is not None: obra['blocos'] += n['blocos_mais']; return dict(diz='o 20 não rola de novo, e o 1 não conta'), {}
    if w is not None: _prumo(w, k, n['prumo']); w['firme'] = bool(n['sem_explodir']); w['anula_n'] += n['anula_um']; return
    if nasce: return ''
    _so_ao_abrir(k, 'oficio.py forjar PEÇA CATEGORIA firme')


@faz('rebite_dobrado')
def _rebite(E, pid, k, n, obra=None, w=None, c=None, rec=None, nasce=None, **x):
    """a TÉCNICA pela mão do outro ofício (se ela for a melhor), com o que o rebite soma"""
    outro = {'forja': 'couro', 'couro': 'forja'}
    if obra is not None:
        m = {'forja': 'couro', 'couro': 'metal'}[obra['of']]; b = unica.acha_materia(_p(E, pid), m, n['materia_custa'][m]) or _nada(f"{_nome(k)}: pede {n['materia_custa'][m]} de {m} na carga")
        obra['mats'].append((b, n['materia_custa'][m])); return dict(diz=f"{n['materia_custa'][m]} de {_est().nome_bem(b)}"), dict(sem=('materia_custa',))
    if w is not None:
        import atributos
        if n['tecnica_do_outro']:
            val_ = lambda at: sum(O.bonus_parte(atributos.le(E, _p(E, pid), a)) for a in at); la = O.atributos_da_parte('tecnica', outro[c['of']], c['cat'])
            if val_(la) > val_(O.atributos_da_parte('tecnica', c['of'], c['cat'])): w['atr']['tecnica'] = la
        for q in n['parte']: _soma(w, q, k, n['soma_parte']); w['vinte2'] += [q] if n.get('vinte_vale_dois') else []
        return
    if nasce: return ''
    _so_ao_abrir(k, 'oficio.py forjar PEÇA CATEGORIA rebite')


@faz('dente_na_liga')
def _dente(E, pid, k, n, obra=None, val=None, w=None, rec=None, nasce=None, **x):
    """o dente da fera que ele mesmo abateu, moído na liga: a MATÉRIA sobe, e a arma acerta melhor na espécie"""
    if obra is not None:
        import missoes
        esp = _especie(val) or _nada(f'{_nome(k)}: não conheço o bicho "{val}"')
        if missoes._abates(E, pid, esp, 0) < 1: _nada(f"{_nome(k)}: {_p(E, pid)['nome']} não abateu {esp} nenhum: o dente é o da fera que ele mesmo derrubou")
        c = min(obra['cat'], M.MATERIA_ATE); b = next((M.materia('osso', z) for z in (c, c - 1) if z >= 0 and _p(E, pid).get('carga', {}).get(M.materia('osso', z), 0) >= n['materia_custa']['osso']), None) or _nada(f"{_nome(k)}: pede {n['materia_custa']['osso']} de osso da categoria da obra ou uma abaixo")
        if n.get('materia_menos'):
            m = next((z for z, q in sorted(obra['mat'].items(), key=lambda t: -t[1]) if M.le_materia(z)[0] == 'metal' and q >= 2), None)
            if m: obra['mats'].append((m, -n['materia_menos']))
        return dict(especie=esp, diz=f'o dente de {esp}'), dict(materia={'osso': b})
    if w is not None: [_soma(w, q, k, n['soma_parte']) for q in n['parte']]; return
    if nasce:
        it = nasce['it']
        if it is not None and it['tipo'] == 'arma' and n['vale_para']: _une(it, k, especie=rec['especie'], acerto=n['acerto']); it['historia'][-1] += f"; leva na liga o dente de {rec['especie']}"; return f"a arma lembra: {_mais(n['acerto'])} no acerto contra {rec['especie']}"
        return ''
    _so_ao_abrir(k, 'oficio.py forjar PEÇA CATEGORIA dente=BICHO')


def _especies():
    """todas as espécies do mundo (os bichos, as criaturas, os dragões), pela chave"""
    import tabelas_bichos as TB, tabelas_criaturas as TC, tabelas_dragoes as TD
    return sorted(set(TB.ESPECIES) | set(getattr(TC, 'ESPECIES', None) or {}) | set(getattr(TD, 'ESPECIES', None) or {}))
def _especie(x): return next((z for z in _especies() if U.sem_acento(str(x)) in (U.sem_acento(z), U.sem_acento(_est().especie(z)['nome']))), None)      # a chave da espécie, dita pela chave ou pelo nome
def _cat_do_ser(esp): return (_est().especie(esp) or {}).get('cat')


@faz('tempera_azeda')
def _azeda(E, pid, k, n, obra=None, val=None, w=None, nasce=None, **x):
    """mergulha o ferro no caldo do alambique: um 1 no PROCESSO deixa de pesar, e a têmpera pega mais funda"""
    if obra is not None:
        b = unica.acha_materia(_p(E, pid), 'dose', n['materia_custa']['dose'], None if val in (True, None, '') else val) or _nada(f'{_nome(k)}: não há a dose "{val}" na carga (o bem: cura:0, veneno:1...)')
        return dict(diz=f"{n['materia_custa']['dose']} de {_est().nome_bem(b)}"), dict(materia={'dose': b})
    if w is not None: [_soma(w, q, k, n['soma_parte']) for q in n['parte']]; w['anula'] += list(n['parte']) if n['anula_um'] else []; w['tempera'] += n['tempera']; return
    if nasce: return ''
    _so_ao_abrir(k, 'oficio.py forjar PEÇA CATEGORIA azeda=FRASCO')


FOGO_SOLTO = 2                                               # o fogo que é dele aguenta a brasa por um bloco sozinho; daí para mais (a cama, a saída), apaga


@faz('fogo_sem_lenha')
def _fogo_dele(E, pid, k, n, obra=None, w=None, rec=None, quantos=None, bloco=None, nasce=None, **x):
    """a fornalha acorda na mão dele: não espera esquentar, e na Firmada nem pede fornalha; se ele dorme ou sai, o fogo apaga, e reacender pede a Mana outra vez"""
    if obra is not None:
        obra['blocos'] -= n['blocos_menos']; obra['sem_banca'] = obra['sem_banca'] or bool(n.get('sem_oficina')); sem, ef = _mana(E, pid, n, k); obra['ef'] += ef; return dict(diz='o fogo é dele'), dict(sem=sem)
    if w is not None: [_soma(w, q, k, n['soma_parte']) for q in n['parte']]; return
    if quantos:
        o, q = quantos
        if not q or not isinstance(o.get('fogo_em'), int) or _agora(E) - o['fogo_em'] < FOGO_SOLTO: return q, ''
        sem, ef = _mana(E, pid, n, k); m = unica.preco(E, pid, {'mana_custa': n['mana_custa']}, sem=sem)[0]
        if m: _nada(f"o fogo da obra {o['id']} apagou (é dele: não fica sozinho), e reacendê-lo {m}")
        rec['reacende'] = ef or [['pessoa', pid, 'mana', 'soma', -n['mana_custa']]]; return q, ' (o fogo tinha apagado: ele o reacende)'
    if bloco: return (rec.pop('reacende', []) if bloco[1] == 0 else []) + [['obra', bloco[0], 'fogo_em', 'poe', _agora(E) + 1]]
    if nasce: return ''
    _so_ao_abrir(k, 'oficio.py forjar PEÇA CATEGORIA sem_lenha')


@faz('obra_prometida')
def _prometida(E, pid, k, n, obra=None, val=None, w=None, rec=None, nasce=None, vendeu=None, **x):
    """diz o nome de quem vai levar a peça: as quatro partes sobem, e a peça vai para a mão dele quando nasce; se alguém a vende, o dom cala"""
    p = _p(E, pid)
    if obra is not None:
        q = E['gente'].get(val) if isinstance(val, str) else None; cala = (p.get('marca') or {}).get('promessa_cala') or 0
        if not q or val == pid or q.get('estado') != 'vivo': _nada(f"{_nome(k)}: diga quem vai levar a peça (`para=QUEM promessa`), alguém vivo que não seja ele")
        if cala > _dia(E): _nada(f"{_nome(k)} está calada até o Dia {cala}: a última peça prometida foi vendida")
        return dict(para=val, diz=f"para {q['nome']}"), {}
    if w is not None: [_soma(w, c_['quarto'] if q == 'quarto' else q, k, n['soma_parte']) for c_ in (dict(quarto=(x.get('c') or {}).get('q') or 'acaso'),) for q in n['parte']]; return
    if nasce:
        it = nasce['it']; q = _p(E, rec['para'])
        if it is None or q.get('estado') != 'vivo': return ''
        import gente; it['dono'] = rec['para']; _une(it, k, de=pid); nasce['ef'] += gente.lembra(E, rec['para'], pid, 'forjou para ele, e não cobrou', n['opiniao']); it['historia'][-1] += f"; prometida a {q['nome']}, e dada"
        return f"a peça vai para a mão de {q['nome']}, sem paga"
    if vendeu:
        import gente; ef = [['pessoa', pid, 'mana', 'soma', -int(_est().mana(p))]] if _est().mana(p) else []; ef += [['pessoa', pid, 'marca.promessa_cala', 'poe', _dia(E) + n['dias_perde']]]
        return ef + gente.lembra(E, vendeu['por'], pid, 'a peça prometida foi vendida', n['opiniao_se_quebra'])
    _so_ao_abrir(k, 'oficio.py forjar PEÇA CATEGORIA para=QUEM promessa')


def vendeu(E, it, por, ef):
    """(mercado.vender) a peça que se vende tinha uma única: a prometida cala o dom de quem a fez; a do forro de carne não se vende. Devolve o que a mesa lê"""
    u = it.get('unicas') or {}
    if 'forro_de_carne' in u and u['forro_de_carne'].get('dono') == por: _nada(f"{it['nome']} tem a pele de {_p(E, por)['nome']} no forro: não se vende (voltava para ele)")
    r = u.get('obra_prometida')
    if r and r.get('de') in E['gente']:
        x = _tem(E, r['de'], 'obra_prometida')
        if x: ef += _prometida(E, r['de'], 'obra_prometida', x[2], vendeu=dict(por=por)); return f". A peça era PROMETIDA: {_p(E, r['de'])['nome']} perde a Mana, e o dom dele cala por {x[2]['dias_perde']} dias"
    return ''


@faz('sumo_de_casca')
def _casca(E, pid, k, n, obra=None, w=None, rec=None, nasce=None, **x):
    """curte na casca que ele mesmo colheu: a PACIÊNCIA sem os blocos dela"""
    if obra is not None:
        if obra['of'] != 'couro' or obra['q'] != 'paciencia': _nada(f"{_nome(k)} é da obra de couro com a paciência (`quarto=paciencia`)")
        q = n['materia_custa']['erva']; b = _colhida(E, pid, 'erva', q) or _nada(f"{_nome(k)}: pede {q} de erva que ele mesmo colheu"); obra['quarto_paga'] = 'acaso' if n['paciencia_sem_blocos'] else 'paciencia'
        return dict(diz=f'{q} de {_est().nome_bem(b)}'), dict(materia={'erva': b})
    if w is not None: [_soma(w, q, k, n['soma_parte']) for q in n['parte']]; return
    if nasce:
        v = n.get('materia_volta'); m = nasce['o']['materia']
        if not v or nasce['it'] is None: return ''
        b = max(m, key=lambda z: m[z]); q = max(1, round(m[b] * v)); nasce['ef'].append(['pessoa', pid, 'carga.' + b, 'soma', q]); return f"sobra {q} de {_est().nome_bem(b)}"
    _so_ao_abrir(k, 'oficio.py forjar armadura couro CATEGORIA quarto=paciencia casca')


def _colhida(E, pid, bem, q, dias=None):
    """o bem da carga que ele mesmo colheu (a marca.colheu da coleta: {bem: [o dia, quanto]}), de hoje até `dias` atrás. None: não tem"""
    p = _p(E, pid); m = (p.get('marca') or {}).get('colheu') or {}; c = p.get('carga') or {}
    return min((b for b, v in m.items() if M.le_materia(b)[0] == bem and min(v[1], c.get(b, 0)) >= q and (dias is None or _dia(E) - v[0] <= dias)), key=lambda b: M.le_materia(b)[1] or 0, default=None)


@faz('forro_de_carne')
def _forro(E, pid, k, n, obra=None, w=None, rec=None, nasce=None, **x):
    """uma tira da própria pele no forro: a MATÉRIA sobe, e a peça é só dele (volta, se lha tiram)"""
    if obra is not None:
        if obra['of'] != 'couro' or obra['peca']['tipo'] != 'armadura': _nada(f"{_nome(k)} é da armadura de couro, para ele mesmo")
        obra['ef'] += _sangue_preso(E, pid, n, k); return dict(diz='a pele dele no forro'), dict(sem=('pv',))      # (o PV sai uma vez só, no _sangue_preso: não volta por uns dias)
    if w is not None: [_soma(w, q, k, n['soma_parte']) for q in n['parte']]; return
    if nasce:
        if nasce['it'] is None or not n['volta_ao_dono']: return ''
        _une(nasce['it'], k, dono=pid); nasce['it']['historia'][-1] += f"; tem a pele de {_p(E, pid)['nome']} no forro"; return f"só serve em {_p(E, pid)['nome']}, e volta para ele"
    _so_ao_abrir(k, 'oficio.py forjar armadura couro CATEGORIA empenha')


@faz('molde')
def _molde(E, pid, k, n, obra=None, val=None, w=None, rec=None, nasce=None, **x):
    """diz ao abrir o efeito que quer: se a peça sair na categoria da obra, com efeito para dar, nasce com ele"""
    if obra is not None:
        import oficio
        if obra['cat'] >= n['categoria_teto']: _nada(f"{_nome(k)}: neste degrau, até a peça {oficio.FEM[n['categoria_teto'] - 1]}")
        ch = oficio._molde_ok(E, pid, obra['peca'], val, ferramenta=False); g = _peca_chave(obra['peca'], ch); tem_ = g in ((_p(E, pid).get('marca') or {}).get('moldes') or [])
        obra['blocos'] += (0 if tem_ else n['blocos_mais']) - (n['blocos_menos'] if tem_ else 0); return dict(chave=ch, guarda=g, diz=oficio._nome_ef(ch) + (' (o molde guardado)' if tem_ else '')), {}
    if w is not None: return
    if nasce:
        it = nasce['it']; ef = nasce['ef']; ms = list((_p(E, pid).get('marca') or {}).get('moldes') or []); g = rec['guarda']; racha = next((z['dado'][0] == 1 for z in nasce['r'].get('partes') or [] if z['parte'] == 'tecnica'), False)
        if racha or it is None:
            if g in ms: ef.append(['pessoa', pid, 'marca.moldes', 'poe', [z for z in ms if z != g] or None])
            return 'o molde rachou (a TÉCNICA abriu em 1)' if racha else 'o molde foi com a peça'
        if n['guarda_molde'] and g not in ms: ef.append(['pessoa', pid, 'marca.moldes', 'poe', (ms + [g])[-6:]])
        if not n['efeito_dito'] or it['cat'] < nasce['o']['cat'] or not it.get('efeitos_livres') or any(e.get('chave') == rec['chave'] for e in it['efeitos']): return f"o molde de {_of()._nome_ef(rec['chave'])} não pega (a peça saiu abaixo do pedido, ou sem efeito para dar)"
        import oficio; cheio = bool(it.get('cheios_livres')) and oficio.de_numero(rec['chave']); it['efeitos'].append(dict(chave=rec['chave'], **({'cheio': True} if cheio else {}))); it['efeitos_livres'] -= 1
        if cheio: it['cheios_livres'] -= 1
        for q in ('efeitos_livres', 'cheios_livres'):
            if q == 'cheios_livres' and it.get(q, 0) > it.get('efeitos_livres', 0): it[q] = it.get('efeitos_livres', 0)
            if not it.get(q): it.pop(q, None)
        return f"o molde pega: nasce com {_of()._nome_ef(rec['chave'])}"
    _so_ao_abrir(k, 'oficio.py forjar PEÇA CATEGORIA molde=EFEITO')


def _peca_chave(x, ch): return '|'.join(str(z) for z in (x['tipo'], x.get('familia') or x.get('material') or x.get('oficio') or '', x['cat'], ch))


@faz('solda_pacto')
def _solda(E, pid, k, n, obra=None, val=None, w=None, rec=None, nasce=None, **x):
    """junta no fogo o que não se junta: 1 efeito a mais, fora do teto (na Plena, ele escolhe qual)"""
    if obra is not None:
        b = str(val); nm = M.le_materia(b); tem_ = _p(E, pid).get('carga', {}).get(b, 0)
        if nm[1] is None or nm[0] in {M.le_materia(z)[0] for z in obra['mat']}: _nada(f'{_nome(k)}: diga uma matéria que esta obra NÃO leva (solda=osso:0); "{b}" não serve')
        if nm[1] < min(obra['cat'], M.MATERIA_ATE) - 1: _nada(f"{_nome(k)}: a matéria da solda é da categoria da obra, ou uma abaixo")
        obra['mats'].append((b, n['materia_mais'])); return dict(diz=f"{n['materia_mais']} de {_est().nome_bem(b)}"), {}
    if w is not None: return
    if nasce:
        import oficio
        it = nasce['it']
        if it is None or not oficio.escolhe_agora(it): return ''
        it['teto_efeitos'] = (it.get('teto_efeitos') or 0) + n['efeitos_mais']
        if n['escolhe_efeito']: it['efeitos_livres'] = it.get('efeitos_livres', 0) + n['efeitos_mais']; return f"a solda pega: {n['efeitos_mais']} efeito a mais, fora do teto, por escolher"
        cabe = sorted(z for z in oficio.efeitos_que_cabem(it) if z not in ('cacadora', 'pesa'))
        if not cabe: return 'a solda pega, mas nada mais cabe na peça'
        ch = _est().sorte(E, f"solda|{nasce['o']['id']}").choice(cabe); it['efeitos'].append(dict(chave=ch)); return f'a solda pega, e a entidade escolhe: {oficio._nome_ef(ch)}'
    _so_ao_abrir(k, 'oficio.py forjar PEÇA CATEGORIA solda=MATÉRIA')


@faz('bigorna_real')
def _bigorna(E, pid, k, n, obra=None, w=None, rec=None, quantos=None, bloco=None, nasce=None, **x):
    """a obra de núcleo na bigorna do rei: prumo, e o PROCESSO rola duas vezes sem pagar blocos (na Plena, a TÉCNICA também); cada bloco cansa mais"""
    if obra is not None:
        if not O.pede_nucleo(obra['cat']): _nada(f"{_nome(k)} é da obra de núcleo (da {_of().FEM[M.MATERIA_ATE + 1]} para cima)")
        return dict(diz='o ferro o obedece'), dict(sem=('cansaco',))
    if w is not None: _prumo(w, k, n['prumo']); w['duas'] += n['parte'][:n['rola_de_novo']]; return
    if quantos: return quantos[1], ''
    if bloco: return [['pessoa', pid, 'cansaco', 'soma', n['cansaco']]]
    if nasce: return ''
    _so_ao_abrir(k, 'oficio.py forjar PEÇA CATEGORIA nucleo=ID real')


@faz('carcaca_unica')
def _carcaca_unica(E, pid, k, n, obra=None, val=None, w=None, rec=None, c=None, nasce=None, **x):
    """a carcaça do ser faz a vez do núcleo da obra, e a MATÉRIA rola duas vezes (na Plena, vale um 20 sem rolar)"""
    if obra is not None:
        import missoes
        esp = _especie(val) or _nada(f'{_nome(k)}: não conheço o ser "{val}"')
        if not O.pede_nucleo(obra['cat']): _nada(f"{_nome(k)}: a carcaça vale por núcleo, e esta obra não leva núcleo (da {_of().FEM[M.MATERIA_ATE + 1]} para cima)")
        if missoes._abates(E, pid, esp, 0) < 1: _nada(f"{_nome(k)}: {_p(E, pid)['nome']} não derrubou {esp}")
        cs = _cat_do_ser(esp)
        if cs is None or cs < M.MATERIA_ATE + 1 or O.VALOR_NUCLEO.get(obra['cat'], 0) > n['nucleo_vale']: _nada(f"{_nome(k)}: {esp} não é ser que valha o núcleo desta obra")
        obra['sem_nucleo'] = True; return dict(ser=esp, diz=f'a carcaça de {esp} no lugar do núcleo'), dict(alvo=U.sem_acento(esp))
    if w is not None:
        w['nucleo'] = min(n['nucleo_vale'], O.VALOR_NUCLEO.get(c['cat'], 0)); _prumo(w, k, n['prumo'])      # (a carcaça vale o núcleo DA OBRA, nunca mais: o que ela dá é poupar o núcleo e o dado da matéria; não pula a escada)
        if n.get('dado_fixo'): w['fixo'] += [(q, n['dado_fixo']) for q in n['parte']]
        elif n['rola_de_novo']: w['duas'] += list(n['parte'])
        return
    if nasce: return ''
    _so_ao_abrir(k, 'oficio.py forjar PEÇA CATEGORIA carcaca=SER')


@faz('forja_fria')
def _fria(E, pid, k, n, obra=None, w=None, rec=None, quantos=None, bloco=None, nasce=None, **x):
    """bate o ferro sem fogo: o PROCESSO vai pela Vontade, a peça fere o espírito como prata benta; cada bloco leva PV e cansaço"""
    q = max(1, math.ceil(-n['pv'] * _est().pv_max(_p(E, pid))))
    if obra is not None:
        if obra['of'] != 'forja': _nada(f"{_nome(k)} é da obra de metal")
        obra['sem_banca'] = obra['sem_banca'] or bool(n['sem_fogo']); return dict(diz=f'{q} de PV por bloco'), dict(sem=('pv', 'cansaco'))
    if w is not None: w['atr']['processo'] = (n['atributo_processo'],) * 2; return
    if quantos:
        c = max(0, (_p(E, pid)['pv'] - 1) // q)
        if quantos[1] and not c: _nada(f"o frio pede {q} de PV por bloco, e {_p(E, pid)['nome']} não o tem para dar")
        return min(c, quantos[1]), (' (o PV dele não paga mais que isso)' if c < quantos[1] else '')
    if bloco: return [['pessoa', pid, 'pv', 'soma', -min(q, max(0, _p(E, pid)['pv'] - 1))], ['pessoa', pid, 'cansaco', 'soma', n['cansaco']]]
    if nasce:
        nasce['ef'] += unica.solta(E, pid, k)
        if nasce['it'] is None: return ''
        _une(nasce['it'], k, benta=n['conta_benta'], resist=n['resist'], familia=n['familia'], **({'gasta_menos': 1} if n['gasta_menos'] else {})); return 'fria como o gelo em que nasceu: fere o espírito como prata benta'
    _so_ao_abrir(k, 'oficio.py forjar PEÇA CATEGORIA fria')


@faz('uma_vez')
def _uma_vez(E, pid, k, n, obra=None, w=None, rec=None, nasce=None, **x):
    """tudo o que ele sabe numa peça só: o teto de efeitos da categoria que sair, todos cheios, e o núcleo não se perde se ela falhar. Uma vez na vida"""
    if obra is not None: obra['ef'].append(['pessoa', pid, 'atributos.Vigor', 'perde', -n['vigor']]); return dict(diz='nunca mais'), {}
    if w is not None: return
    if nasce:
        it = nasce['it']; ef = nasce['ef']; nid = nasce['o'].get('nucleo')
        if it is None:
            if nid and n['nucleo_volta']: ef[:] = [z for z in ef if z != ['item', nid, 'some']]; return 'o núcleo fica'
            return ''
        teto = O.efeitos_max(it['cat']) + (1 if n['obra_prima'] else 0); it['teto_efeitos'] = max(it.get('teto_efeitos') or 0, teto); q = max(it.get('efeitos_livres') or 0, teto + n['efeitos_no_teto'] - len(it['efeitos']))
        if q > 0: it['efeitos_livres'] = q; it['cheios_livres'] = q if n['efeitos_cheios'] else it.get('cheios_livres', 0)
        return f"tudo o que ele sabe entra nela: {_est().tantos(q, 'efeito')} por escolher, todos cheios"
    _so_ao_abrir(k, 'oficio.py forjar PEÇA CATEGORIA uma_vez')


@faz('primeiro_fole')
def _fole(E, pid, k, n, obra=None, w=None, rec=None, nasce=None, **x):
    """ACENDE: o fogo primeiro arde num lugar por uns dias, e ali qualquer pedra é forja. A obra dita `fole` tem o lastro, a fagulha e o prumo; a coroa e a igreja sabem"""
    p = _p(E, pid); lid = p['lugar']; f = E['lugares'][lid].get('fole')
    if obra is not None:
        if not isinstance(f, dict) or f.get('quem') != pid or f.get('ate', 0) < _dia(E): _nada(f"{_nome(k)}: o fogo não arde aqui (acende-se com `oficio.py acende`)")
        obra['sem_banca'] = True; est = (_dia(E) - 1) // M.ESTACAO; extra = n['efeitos_mais'] if (p.get('marca') or {}).get('fole_mae') != est else 0
        if extra: obra['ef'].append(['pessoa', pid, 'marca.fole_mae', 'poe', est])
        obra['ef'] += _coroa_e_igreja(E, pid, n['opiniao']); return dict(mais=extra, diz='no fogo primeiro' + (', e é a peça da estação' if extra else '')), dict(de_graca=True)      # (o uso é o de acender)
    if w is not None: _prumo(w, k, n['prumo']); w['lastro'] = bool(n['lastro']); w['fagulha'] = bool(n['fagulha']); w['anula_n'] += n['anula_um']; return
    if nasce:
        it = nasce['it']
        if it is None or not rec.get('mais') or not oficio_escolhe(it): return ''
        it['teto_efeitos'] = (it.get('teto_efeitos') or 0) + rec['mais']; it['efeitos_livres'] = it.get('efeitos_livres', 0) + rec['mais']; it['historia'][-1] += '; a peça da estação, no fogo primeiro'; return f"a peça da estação: {_est().tantos(rec['mais'], 'efeito')} a mais, fora do teto"
    if _est().fora(E, pid): _nada(f"{_nome(k)}: acende-se num lugar onde ele possa ficar")
    m = unica.pode(E, pid, k)
    if m and isinstance(f, dict) and f.get('quem') == pid and f.get('ate', 0) >= _dia(E): _nada(f"o fogo já arde aqui, até o Dia {f['ate']}")
    if m: _nada(m)
    _est().aplica(E, 'forjar', _gasta(E, pid, k) + [['lugar', lid, 'fole', 'poe', dict(quem=pid, ate=_dia(E) + n['dias'] - 1)]], onde=lid, quem=[pid], texto=f"{p['nome']} acende o fogo primeiro")
    return f"O fogo primeiro arde {_est().em(E, lid)} até o Dia {_dia(E) + n['dias'] - 1}: ali qualquer pedra é forja (`oficio.py forjar PEÇA CATEGORIA fole`)."


@faz('ferro_inimigo')
def _ferro_inimigo(E, pid, k, n, obra=None, val=None, w=None, rec=None, nasce=None, **x):
    """forja para quem o feriu, e forja bem: a inimizade desce; os dele podem perceber"""
    if obra is not None:
        import gente
        q = E['gente'].get(val) or {}; op = gente.opiniao(E, val, pid)[0]
        if q.get('estado') != 'vivo' or op > -2: _nada(f"{_nome(k)}: {q.get('nome', val)} não é inimigo dele (a opinião é {op}; pede −2 ou menos)")
        return dict(para=val, diz=f"para {q['nome']}, que lhe quer mal"), dict(alvo=val)
    if w is not None: _prumo(w, k, n['prumo']); return
    if nasce:
        import gente, teste
        it = nasce['it']; ef = nasce['ef']; q = _p(E, rec['para'])
        if it is None or q.get('estado') != 'vivo': return ''
        it['dono'] = rec['para']; it['historia'][-1] += f"; dada a {q['nome']}, que lhe queria mal"; ef += gente.lembra(E, rec['para'], pid, 'forjou para ele, inimigo, e forjou bem', n['opiniao']); L = []
        for c_ in _companhia(E, pid):
            r = teste.rola(E, f"perceber para quem era o ferro ({_p(E, c_)['nome']})", n['teste'], n['cd'], quem=c_)
            if r['passou']: ef += gente.lembra(E, c_, pid, 'armou o inimigo', n['opiniao_se_percebe']); L.append(_p(E, c_)['nome'])
        return f"a peça vai para {q['nome']}, e a inimizade desce" + (f"; {', '.join(L)} percebe, e não entende" if L else '') + (f"; {q['nome']} lhe fica devendo {n['verdades']} verdade (o Mestre a responde quando ele a cobrar)" if n['verdades'] else '')
    _so_ao_abrir(k, 'oficio.py forjar PEÇA CATEGORIA para=INIMIGO')


def _companhia(E, pid):
    """os companheiros dele que estão no mesmo lugar"""
    import gente; p = _p(E, pid); return [q for q in gente.companheiros(E, pid) if _p(E, q).get('lugar') == p.get('lugar') and not _est().fora(E, q)]


def oficio_escolhe(it): return _of().escolhe_agora(it)


def _coroa_e_igreja(E, pid, v):
    """a coroa e a igreja sabem que o fogo acendeu: o senhor e o sacerdote mais perto lembram"""
    import gente
    ef = []; aqui = _p(E, pid).get('lugar')
    for papel in ('senhor', 'sacerdote'):
        q = min((i for i, x in E['gente'].items() if i != pid and isinstance(x, dict) and x.get('estado') == 'vivo' and x.get('papel') == papel), key=lambda i: (_p(E, i).get('lugar') != aqui, i), default=None)
        if q: ef += gente.lembra(E, q, pid, 'acendeu um fogo que não devia', v)
    return ef


# ---------- as portas do teste de passar ----------
def gravacao(E, pid, grau, mat, blocos): return mat, blocos    # (encanto.gravar) a essência {bem: quanto} e os blocos que esta gravação pede (as ditas mudam depois: abre_teste)
def _responde(E, o, qual, **ctx):
    """o teste da gravação ou da leva fechou: cada única dita nela responde (muda os efeitos). O que a mesa lê a mais"""
    L = [unica.feita(k)(E, o['quem'], k, _num(k, rec.get('g', 0)), rec=rec, **{qual: dict(ctx, o=o)}) for k, rec in (o.get('un') or {}).items() if isinstance(rec, dict)]; return ''.join('. ' + t.rstrip('.') for t in L if t)      # (cada uma é uma frase: o ponto final é de quem chama)
def gravou(E, o, k, r, fim, ef): return _responde(E, o, 'gravou', k=k, r=r, fim=fim, ef=ef)      # (encanto.remata) antes do evento: fim é 'acertou', 'abaixo', 'perdeu' ou 'maldita'
def doses(E, pid, pocao, cat, n, o=None):
    """(alquimia.remata) quantas doses a leva que passou rende: a passiva, e as ditas nela"""
    n += unica.mod(E, _p(E, pid), 'doses', pocao=pocao, cat=cat)
    if o: n += sum(_num(k, rec.get('g', 0)).get('doses_mais') or 0 for k, rec in (o.get('un') or {}).items() if isinstance(rec, dict)) + (o.get('doses_menos') or 0)
    return max(1, n)
def leva(E, o, k, r, fim, ef):
    """(alquimia.remata) antes do evento: a matéria que volta da leva perdida (o gancho 'materia_volta'), e as ditas nela"""
    t = ''; pid = o['quem']
    if fim == 'perdeu':
        v = unica.mod(E, _p(E, pid), 'materia_volta', oficio='alquimia'); b = {m: int(q * v) for m, q in (o.get('materia') or {}).items() if int(q * v) > 0} if v else {}
        if b: ef += [['pessoa', pid, 'carga.' + m, 'soma', q] for m, q in b.items()]; t = '. Da leva perdida ele salva ' + ', '.join(f'{q} de {_est().nome_bem(m)}' for m, q in b.items())
    return t + _responde(E, o, 'leva', k=k, r=r, fim=fim, ef=ef)


# ================================================================ O QUE ESTÁ EM CURSO (a pele vestida, o sinal na pegada, a marcha: marca.em_curso) ================================================================
# Uma lista só na pessoa: {de: a habilidade, o que ela dá (rastro, encontro, escondido, escuro, sem_fome, sem_cansaco, cama...), a quem (especie, lugar, pessoas) e até quando: `ate` (o dia, inclusive),
# `fim` (o bloco), `saida` (a janela da saída, da descida ou da viagem)}. DAS ATIVAS VALE A MAIOR, nunca a soma; as passivas somam por cima, no teto do gancho
def _janela(E, pid): m = _p(E, pid).get('marca') or {}; de = next((m[x]['de'] for x in ('caca', 'viagem', 'masmorra') if isinstance(m.get(x), dict) and m[x].get('de') in E['gente']), pid); return unica.janela(E, de, 'saida')      # a saída aberta: a dele, ou a de quem ele acompanha
def _dura(E, pid, e): return e.get('ate', 10 ** 9) >= _dia(E) and e.get('fim', 10 ** 9) > _agora(E) and ('saida' not in e or e['saida'] == _janela(E, pid))
def _curso(E, pid, *de): return [e for e in (_p(E, pid).get('marca') or {}).get('em_curso') or [] if _dura(E, pid, e) and (not de or e['de'] in de)]
def _poe_curso(E, q, *novos, tira=()): return [['pessoa', q, 'marca.em_curso', 'poe', ([e for e in _curso(E, q) if e['de'] not in tira] + list(novos)) or None]]
def _id(E, p): return next((k for k, q in E['gente'].items() if q is p), None)
def _saida(E, pid): s = (_p(E, pid).get('marca') or {}).get('caca'); return s if isinstance(s, dict) and not s.get('de') else None
def _viagem(E, pid): v = (_p(E, pid).get('marca') or {}).get('viagem'); return v if isinstance(v, dict) and v.get('de') is None else None
def _un(E, pid, k): return ((_saida(E, pid) or {}).get('un') or {}).get(k)      # o que ele disse ao sair (a lua, o veio...), se esta saída foi aberta com aquilo
def _nun(k, r): return _num(k, r.get('g', 0))
def _vivos_com(E, pid): return [pid] + [c for c in _quem_anda(E, pid) if c != pid]


def _paga_ao_abrir(E, pid, k, s, onde='caca', **ctx):
    """o preço e o limite do que se diz AO SAIR: a janela é a da saída que o mesmo evento abre (conta-se como se já estivesse aberta)"""
    m = _p(E, pid).setdefault('marca', {}); tinha = onde in m; ant = m.get(onde); m[onde] = s
    try: return _paga(E, pid, k, **ctx)
    finally:
        if tinha: m[onde] = ant
        else: m.pop(onde, None)


def _no_mato(E, pid, k):
    """a saída que ele comanda, parada no ermo (nem bicho nem luta à frente)"""
    s = _saida(E, pid)
    if not s: _nada(f"{_nome(k)}: é no ermo, numa saída (`caca.py sair ERMO devagar` pára na chegada e a cada bloco)")
    _livre_agora(E, pid, k); return s


ACIMA_ATE = 1      # o que uma única faz "vir uma categoria acima" vai até a Incomum (medido na CU9: com a Rara, o palmo e o toco pagavam mais por dia que a forja inteira)
def _acima(E, pid, k, n, bem, chave):
    """a unidade que vem uma categoria acima da que se tira, até a Incomum (None: não veio): a Rara não brota de única nenhuma, é da mina e da feira dela. O dado é o do mundo, uma vez"""
    nome, c = M.le_materia(bem); return M.materia(nome, c + 1) if n.get('chance') and c < ACIMA_ATE and _est().sorte(E, f'{k}|{pid}|{chave}').random() < n['chance'] else None


# ================================================================ O ERMO (caca.py) ================================================================
# AS PALAVRAS da saída: o que se diz ao abrir (`caca.py sair ERMO alvo=lobo lua`, `caca.py coletar metal:0 veio`)
PALAVRA_ERMO = dict(caça=dict(lua='lua_costas', certo='nao_ha_toca', come='onde_o_bicho_come'), coleta=dict(veio='golpe_veio', responde='cristal_responde', dizimo='dizimo_do_mato', palmo='palmo_a_mais'))


def ditas_ermo(E, pid, quer, pos):
    """(o caca.main) (as únicas ditas ao sair, as outras palavras, se vai devagar: pára na chegada e a cada bloco)"""
    un = []; resto = []; dev = False
    for x in pos:
        y = U.sem_acento(x).lower()
        if y == 'devagar': dev = True
        elif y in PALAVRA_ERMO[quer]:
            if not _tem(E, pid, PALAVRA_ERMO[quer][y]): _nada(unica.pode(E, pid, PALAVRA_ERMO[quer][y]))
            un.append(PALAVRA_ERMO[quer][y])
        else: resto.append(x)
    return un, resto, dev


def sem_mao(E, pid, un, bem): return 'cristal_responde' in (un or ()) and bool(_cristal(E, pid, 'cristal_responde', _tem(E, pid, 'cristal_responde')[2], mao=bem))      # (caca._abre) a matéria que ele tira sem ter a mão que ela pede


def ermo(E, pid, s, un=(), devagar=False):
    """(caca._abre) a saída que abre: (o registro dela, os efeitos do mesmo evento, os blocos a mais, as linhas da mesa)"""
    A = dict(s=s, ef=[], mais=0, L=[])
    if devagar: s['devagar'] = True
    for k in un or ():
        if k in s.get('un', {}): continue
        h, g, n, _ = _tem(E, pid, k); s.setdefault('un', {})[k] = dict(unica.feita(k)(E, pid, k, n, abre=A) or {}, g=_gv(E, pid, k, g))
    if _tem(E, pid, 'ermo_conhecido'): m = dict((_p(E, pid).get('marca') or {}).get('foi_ao_ermo') or {}); m[s['ermo']] = m.get(s['ermo'], 0) + 1; A['ef'].append(['pessoa', pid, 'marca.foi_ao_ermo', 'poe', m])
    return s, A['ef'], A['mais'], A['L']


# ---------- o rastro ----------
def _rastros(E, pid, alvo=None, escuro=False, ermo=None, sangue=False):      # (variedade) sangue
    """[(o nome, quanto)]: o que as únicas somam no teste do rastro de agora. Das ativas vale a maior; o que tira (de dia, a lua; o olho no chão) tira sempre"""
    p = _p(E, pid); import tabelas_caca as K; L = []; onde = ermo or (_saida(E, pid) or {}).get('ermo') or _aqui(E, pid)
    q = unica.mod(E, p, 'rastro', alvo=alvo, escuro=escuro, sangue=sangue)      # (variedade) escuro e sangue
    if q: L.append(('a passiva', q))
    A = [(e['rastro'], _nome(e['de'])) for e in _curso(E, pid) if e.get('rastro') and e.get('especie') in (None, alvo) and e.get('lugar') in (None, onde)]
    pr = (p.get('marca') or {}).get('presa')
    if pr and alvo and _especie(pr) == alvo and _tem(E, pid, 'presa_jurada'): A.append((_tem(E, pid, 'presa_jurada')[2]['rastro'], _nome('presa_jurada')))
    if A: q, nm = max(A); L.append((nm, q))
    lua = _un(E, pid, 'lua_costas'); come = _un(E, pid, 'onde_o_bicho_come'); f = [e['escuro'] for e in _curso(E, pid) if 'escuro' in e] + ([_nun('lua_costas', lua)['escuro_pena']] if lua else [])
    if escuro and f and min(f) < 1: L.append(('os olhos no escuro', round(-K.RASTRO_ESCURO * (1 - min(f)))))
    if lua and not escuro: L.append((_nome('lua_costas') + ', de dia', _nun('lua_costas', lua)['rastro_dia']))
    if come and come.get('foi', 0) < _nun('onde_o_bicho_come', come)['usos']: L.append((_nome('onde_o_bicho_come'), _nun('onde_o_bicho_come', come)['rastro']))
    return L
def _tem_curso(p): return bool(p.get('classe') or p.get('classe2') or (p.get('marca') or {}).get('em_curso'))
def rastro(E, p, escuro=False, alvo=None, sangue=False, ermo=None, **x): return __import__('magia_cena').rastro(E, p) + (sum(q for _, q in _rastros(E, _id(E, p), alvo, escuro, ermo, sangue)) if _tem_curso(p) or _de_fora(E) else 0)      # (variedade) _de_fora      # o que soma no teste do rastro
def rastro_diz(E, p, escuro=False, alvo=None, **x): L = _rastros(E, _id(E, p), alvo, escuro) if _tem_curso(p) or _de_fora(E) else []; return f" ({', '.join(f'{a} {_mais(q)}' for a, q in L)})" if L else ''      # (variedade) _de_fora      # as parcelas, no nome da rolagem


def acaso(E, pid, chance, onde):
    """a chance do encontro ruim deste bloco (no ermo, na estrada): a passiva, e das ativas a que mais tira; a pele de um bicho só tira os da espécie dela"""
    if not chance: return chance
    x = chance * (1 - unica.mod(E, _p(E, pid), 'encontro', onde=onde)); C = [e for e in _curso(E, pid) if e.get('encontro')]
    g = min((e['encontro'] for e in C if not e.get('especie')), default=0); x *= 1 + g
    if any(e.get('especie') for e in C):
        import caca
        B = {e: q * caca.K.indole(e)[0] for e, q in caca.bichos_de(E, onde).items()}; t = sum(B.values()); x *= sum(quem_vem(E, pid, B).values()) / t if t else 1
    return x


def quem_vem(E, pid, pesos):
    """(caca) o peso de cada espécie no acaso do ermo: com a pele de uma vestida, os dela o tomam por um dos seus (se o cheiro cobre todos os que andam com ele)"""
    C = [e for e in _curso(E, pid) if e.get('encontro') and e.get('especie') and len(_vivos_com(E, pid)) <= e.get('pessoas', 99)]
    return {b: q * (1 + min((e['encontro'] for e in C if e['especie'] == b), default=0)) for b, q in pesos.items()} if C else pesos


def acha(E, pid, enc, ermo):
    """(caca._encontro) o encontro que o bloco deu: quem viu primeiro, a que distância começa"""
    if not _tem_curso(_p(E, pid)): return enc
    lua = _un(E, pid, 'lua_costas'); toca = _un(E, pid, 'nao_ha_toca')
    if lua and enc.get('escuro'): enc = _lua(E, pid, 'lua_costas', _nun('lua_costas', lua), enc=enc)
    if toca: enc = _certo(E, pid, 'nao_ha_toca', _nun('nao_ha_toca', toca), enc=enc)
    if enc['viu'] == 'bicho' and any(e.get('vantagem') for e in _curso(E, pid, 'trecho_na_frente')): enc = dict(enc, viu='caçador', batido=True)
    return enc


def investe(E, pid, enc, ermo):
    """(caca._encontro) o bicho que o viu: o que não ataca quem é do mato dele"""
    x = _tem(E, pid, 'ps_verde_bicho'); return dict(enc, investe=False, persegue=False, manso=True) if x and enc['viu'] == 'bicho' and _verde_bicho(E, _p(E, pid), x[2], ermo=ermo, especie=enc['especie']) else enc


def pegada(E, pid, s, enc):
    """(caca._encontro) o que o rastro de hoje mostrou, para quem risca o sinal na pegada"""
    return dict(pegadas=sorted(set((s.get('pegadas') or []) + [enc['especie']]))) if _tem(E, pid, 'sinal_na_pegada') and enc['viu'] == 'caçador' else {}


def certo(E, pid, alvo, ermo, escuro, L):
    """(caca._bloco_caca) o encontro que já estava escolhido ao sair (Não Há Toca): não se rola o rastro. None: não há"""
    r = _un(E, pid, 'nao_ha_toca'); return _certo(E, pid, 'nao_ha_toca', _nun('nao_ha_toca', r), acha=(alvo, ermo, escuro, L)) if r and alvo else None


def colhe_no_rastro(E, pid, ermo, L):
    """(caca._bloco_caca) o rastro passou: o que ele colhe onde o bicho parou"""
    r = _un(E, pid, 'onde_o_bicho_come')
    if r: _come(E, pid, 'onde_o_bicho_come', _nun('onde_o_bicho_come', r), colhe=(r, ermo, L))


@faz('lua_costas')
def _lua(E, pid, k, n, abre=None, enc=None, **x):
    """caça com a lua atrás: de noite o rastro perde a pena do escuro, e o encontro começa à distância que ele quiser"""
    if abre is not None: abre['ef'] += _paga_ao_abrir(E, pid, k, abre['s']); abre['L'].append(f"{_nome(k)}: de noite, a pena do escuro no rastro cai a {_pct(n['escuro_pena'])}; de dia, {_mais(n['rastro_dia'])}."); return {}
    if enc: return dict(enc, distancia=n['escolhe_distancia'], **({'viu': 'caçador'} if n['nao_visto'] and enc['viu'] == 'bicho' else {}))
    _nada(f"{_nome(k)} se diz ao sair: `python3 caca.py sair ERMO alvo=ESPECIE lua`")


@faz('nao_ha_toca')
def _certo(E, pid, k, n, abre=None, enc=None, acha=None, **x):
    """escolhe o bicho antes de sair de casa: se ele vive ali, o encontro é com ele, sem rastro que falhe"""
    if abre is not None:
        if not abre['s'].get('alvo') or not n['escolhe_especie'] or abre['s']['alvo'] == 'toca': _nada(f"{_nome(k)}: diga a espécie (`alvo=ESPECIE certo`)")
        abre['ef'] += _paga_ao_abrir(E, pid, k, abre['s']); abre['mais'] += n['blocos_mais']; abre['L'].append(f"{_nome(k)}: {_est().tantos(n['blocos_mais'], 'bloco')} a mais, sentado a favor do vento."); return {}
    if enc: return dict(enc, distancia=n['escolhe_distancia']) if enc.get('certo') else enc
    if acha:
        import caca
        alvo, ermo, escuro, L = acha; s = _saida(E, pid); r = s['un'][k]
        if r.get('foi'): return None
        ha = caca.bichos_de(E, ermo).get(alvo, 0); un = dict(s['un'], **{k: dict(r, foi=True)}); caca._marca(E, pid, dict(s, un=un), f"{_nm(E, pid)} espera {_est().especie(alvo)['nome']} na trilha")
        if not ha: L.append(f"{_nome(k)}: ele espera, e nada vem. {_est().especie(alvo)['nome'].capitalize()} não vive mais aqui."); return None
        q = caca._quantos(E, ermo, alvo, f'caca|{pid}|bando'); L.append(f"{_nome(k)}: o bicho vem pela trilha que ele disse" + (f" (separou um de {q})" if n['separa'] and q > 1 else '') + '.')
        return dict(especie=alvo, n=1 if n['separa'] else q, viu='caçador', margem=0, escuro=escuro, certo=True)
    _nada(f"{_nome(k)} se diz ao sair: `python3 caca.py sair ERMO alvo=ESPECIE certo`")


@faz('onde_o_bicho_come')
def _come(E, pid, k, n, abre=None, colhe=None, **x):
    """segue a presa sem pressa e colhe onde ela parou, no mesmo bloco da caça"""
    if abre is not None:
        import caca
        if not any(M.le_materia(b)[0] == 'erva' for b in caca.coleta_teto(E, abre['s']['ermo'])): _nada(f"{_nome(k)}: este ermo não dá erva")
        abre['L'].append(f"{_nome(k)}: {_mais(n['rastro'])} no rastro, e {_est().tantos(n['coleta_mais'], 'erva', 'ervas')} no bloco em que ele passa (até {_est().tantos(n['usos'], 'vez', 'vezes')} nesta saída)."); return {}
    if colhe:
        import caca
        r, ermo, L = colhe; s = _saida(E, pid); ha = caca.coleta_de(E, ermo); b = min((z for z, q in ha.items() if M.le_materia(z)[0] == 'erva' and q >= 1), key=lambda z: M.le_materia(z)[1], default=None)
        if r.get('foi', 0) >= n['usos'] or not b: return
        q = min(n['coleta_mais'], int(ha[b])); up = _acima(E, pid, k, n, b, s['restam']); ef = [['lugar', ermo, 'coleta.' + b, 'soma', -q], ['pessoa', pid, 'marca.caca', 'poe', dict(s, un=dict(s['un'], **{k: dict(r, foi=r.get('foi', 0) + 1)}))]] + _gasta(E, pid, k)
        ef += [['pessoa', pid, 'carga.' + z, 'soma', v] for z, v in ((b, q - bool(up)), (up, 1)) if z and v]
        _est().aplica(E, 'coletar', ef, onde=ermo, quem=[pid], texto=f"{_nm(E, pid)} colhe onde o bicho comeu"); L.append(f"  Onde o bicho comeu: {q} de {_bem(b)}" + (f"; uma delas veio melhor ({n['chance_de']}): {_bem(up)}" if up else '') + '.'); return
    _nada(f"{_nome(k)} se diz ao sair: `python3 caca.py sair ERMO come`")


# ---------- a coleta ----------
MUNDO = {'obra': (2, 4, 6), 'coleta': (1, 2, 3), 'rastro': (1, 2, 3), 'viagem': (1, 2, 3)}      # A CONTA RÁPIDA DE QUEM NÃO É O JOGADOR, por degrau: a soma da obra (perto do que o Rebite rende), e o décimo da semana de caça
def do_mundo(E, pid, *quais):
    """(pecas.obra, rivais._r_caca, a coleta do coletor a soldo) o que a única dele rende ao ferreiro, ao coletor, ao mateiro e ao rival do mundo, que não a dizem à mesa: um número só, pelo degrau (a melhor delas; as passivas já entram na conta de todos)"""
    p = E['gente'].get(pid) or {}
    if p.get('jogador') or not (p.get('classe') or p.get('classe2')): return 0
    return max((MUNDO[h['dominio']][g] for h, g, _, _ in unica.de(p, E) if h['dominio'] in quais and h['quando'] == 'ativa' and (h['dominio'] != 'obra' or unica._base(h['chave']) in DADOS + tuple(PALAVRA_OBRA.values()))), default=0)


def tira(E, p, bem):
    """o que soma no teste da coleta (o cristal que responde, no bloco em que o grupo cala)"""
    pid = _id(E, p) if p.get('classe') or p.get('classe2') else None; r = _un(E, pid, 'cristal_responde') if pid else None
    return _cristal(E, pid, 'cristal_responde', _nun('cristal_responde', r), soma=True) if r and not r.get('foi') and _saida(E, pid).get('tira') in (None, pid) else do_mundo(E, pid, 'coleta') if pid else 0


def rendeu(E, pid, tq, bem, q, ha, ux=None, L=None):
    """(caca._bloco_coleta) as unidades a mais (ou a menos) deste bloco de coleta, dentro do que o ermo ainda tem; `ux`: os efeitos que vão no mesmo evento; `L`: a mesa"""
    p = _p(E, tq); com = _p(E, pid)
    if not (p.get('classe') or p.get('classe2') or com.get('classe') or com.get('classe2')): return max(-q, min(ha - q, unica.mod(E, p, 'coleta', bem=bem, s=_saida(E, pid) or {}))) if q > 0 and _de_fora(E) else 0      # (variedade) quem não tem classe: só a passiva de fora dela
    s = _saida(E, pid) or {}; R = dict(q=q, x=0, bem=bem, ha=ha, ef=[], L=[], un=dict(s.get('un') or {}), ermo=s.get('ermo'))
    if q > 0: R['x'] = unica.mod(E, p, 'coleta', bem=bem, s=s)
    if q > 0 and unica.tem(p, 'sabor_coleta', E) and _cheia(E, p, _tem(E, tq, 'sabor_coleta')[2]): R['ef'].append(['pessoa', tq, 'marca.cheia_dia', 'poe', _dia(E)])
    if tq == pid:
        for k in ('golpe_veio', 'cristal_responde', 'dizimo_do_mato'):
            if k in R['un']: R['un'][k] = dict(R['un'][k]); unica.feita(k)(E, pid, k, _nun(k, R['un'][k]), rende=R, rec=R['un'][k])
    x = max(-q, min(ha - q, R['x'])); tot = q + x
    if tot > 0 and any(unica.tem(p, k, E) for k in ('sumo_de_casca', 'sumo_do_dia')):
        c = {b: v for b, v in ((p.get('marca') or {}).get('colheu') or {}).items() if _dia(E) - v[0] <= 91}; a = c.get(bem) or [0, 0]; c[bem] = [_dia(E), tot + min(a[1], (p.get('carga') or {}).get(bem, 0))]; R['ef'].append(['pessoa', tq, 'marca.colheu', 'poe', c])
    s2 = dict(s, **({'un': R['un']} if R['un'] else {}), **({'rendeu': sorted(set((s.get('rendeu') or []) + [bem])), 'cavou': [_agora(E), bem, q]} if q > 0 else {}))
    if s and s2 != s: R['ef'].append(['pessoa', pid, 'marca.caca', 'poe', s2])
    if ux is not None: ux += R['ef']
    if L is not None: L += R['L']
    return x


def depois_do_bloco(E, pid, L):
    """(caca._bloco_coleta) o bloco rendeu, e ele disse ao sair que cavava mais um palmo: o segundo teste, no mesmo bloco. True: apareceu bicho"""
    s = _saida(E, pid); r = _un(E, pid, 'palmo_a_mais')
    if not r or r.get('foi') or (s.get('cavou') or [None])[0] != _agora(E) or unica.pode(E, pid, 'palmo_a_mais'): return False
    L.append(_palmo(E, pid, 'palmo_a_mais', _tem(E, pid, 'palmo_a_mais')[2])); return (_saida(E, pid) or {}).get('fase') == 'encontro'


@unica.passiva('olho_erva', 'coleta')
def _olho_erva(E, p, n, bem=None, s=None, **x): return n['coleta_mais'] if bem and M.le_materia(bem)[0] == 'erva' and s is not None and bem not in (s.get('rendeu') or ()) else 0      # o primeiro bloco de erva que rende, em cada saída


def _cheia(E, p, n): m = p.get('marca') or {}; return m.get('unica_dia') == _dia(E) and (n['por'] == 'uso' or m.get('cheia_dia') != _dia(E))
@unica.passiva('sabor_coleta', 'coleta')
def _mao_cheia(E, p, n, bem=None, s=None, **x): return n['coleta_mais'] if bem and _cheia(E, p, n) else 0      # a única do feito torto usada hoje: a próxima coleta do dia (na Plena, todas as do dia) rende mais


@faz('golpe_veio')
def _veio(E, pid, k, n, w=None, rec=None, nasce=None, abre=None, rende=None, **x):
    """encosta a orelha na rocha: o minério rende a mais, e o que sai do veio dá prumo à próxima obra (na Plena, a MATÉRIA dela rola duas vezes)"""
    if w is not None:
        _prumo(w, k, n['prumo'])
        if n['rola_de_novo'] and x['c']['cap'] not in n['parte']: w['duas'] += list(n['parte'])
        return
    if nasce: return ''
    if abre is not None:
        if M.le_materia(abre['s']['alvo'])[0] != 'metal': _nada(f"{_nome(k)}: é da rocha (`caca.py coletar metal:N veio`)")
        abre['ef'] += _paga_ao_abrir(E, pid, k, abre['s']); abre['mais'] += n['blocos_mais']; abre['L'].append(f"{_nome(k)}: {_est().tantos(n['blocos_mais'], 'bloco')} a mais, a olhar a pedra; o bloco que passar rende {n['coleta_mais']} a mais."); return {}
    if rende:
        if rende['q'] > 0:
            rende['x'] += n['coleta_mais']
            if not rec.get('foi'): rec['foi'] = True; rende['ef'].append(['pessoa', pid, 'marca.veio', 'poe', dict(bem=rende['bem'], g=rec['g'])]); rende['L'].append(f"  É do veio: a próxima obra com {_bem(rende['bem'])} tem {_mais(n['prumo'])} de prumo" + (', e a MATÉRIA dela rola duas vezes' if n['rola_de_novo'] else '') + '.')
        return
    _nada(f"{_nome(k)} se diz ao sair: `python3 caca.py coletar metal:N veio`")


@faz('cristal_responde')
def _cristal(E, pid, k, n, abre=None, rende=None, rec=None, soma=None, mao=None, **x):
    """bate duas pedras e escuta qual responde: no bloco em que o grupo cala, o minério se acha mais fácil; na Plena, até o Raro, sem a mão que ele pede"""
    if mao: return n.get('raro_sem_treino') and M.le_materia(mao)[0] == 'metal'
    if soma: return n['soma']
    if abre is not None:
        if M.le_materia(abre['s']['alvo'])[0] != 'metal': _nada(f"{_nome(k)}: é da pedra (`caca.py coletar metal:N responde`)")
        abre['ef'] += _paga_ao_abrir(E, pid, k, abre['s']); abre['L'].append(f"{_nome(k)}: no primeiro bloco ninguém fala, e a pedra responde ({_mais(n['soma'])} no teste)."); return {}
    if rende:
        if not rec.get('foi') and rende['q'] > 0: rende['x'] += n.get('coleta_mais') or 0
        rec['foi'] = True; return
    _nada(f"{_nome(k)} se diz ao sair: `python3 caca.py coletar metal:N responde`")


@faz('dizimo_do_mato')
def _dizimo(E, pid, k, n, abre=None, rende=None, rec=None, **x):
    """o primeiro punhado fica na pedra, para quem é de direito; o bloco seguinte devolve com juro"""
    if abre is not None: abre['ef'] += _paga_ao_abrir(E, pid, k, abre['s']); abre['L'].append(f"{_nome(k)}: do primeiro bloco que render, {-n['deixa']} fica na pedra; o seguinte rende {n['coleta_mais']} a mais."); return {}
    if rende:
        if rende['q'] <= 0 or rec.get('foi'): return
        if not rec.get('deu'): rec['deu'] = True; rende['x'] += n['deixa']; rende['L'].append('  O primeiro punhado fica na pedra.'); return
        rec['foi'] = True; rende['x'] += n['coleta_mais']; up = _acima(E, pid, k, n, rende['bem'], 'juro')
        if up: rende['x'] -= 1; rende['ef'].append(['pessoa', pid, 'carga.' + up, 'soma', 1])
        rende['L'].append('  O mato devolve com juro' + (f", e com coisa que ninguém viu crescer ali ({n['chance_de']}): 1 de {_bem(up)}" if up else '') + '.'); return
    _nada(f"{_nome(k)} se diz ao sair: `python3 caca.py coletar MATÉRIA dizimo`")


@faz('palmo_a_mais')
def _palmo(E, pid, k, n, abre=None, **x):
    """o veio acabou, dizem, e ele cava mais um palmo: um segundo teste no mesmo bloco, sem gastar tempo; se falha, a cova chama"""
    if abre is not None: abre['L'].append(f"{_nome(k)}: no primeiro bloco que render, ele cava outra vez."); return {}
    import caca, teste, talento
    s = _no_mato(E, pid, k); c = s.get('cavou') or [None]
    if s['quer'] != 'coleta' or c[0] != _agora(E): _nada(f"{_nome(k)}: é logo depois de um bloco de coleta que rendeu (`caca.py coletar BEM devagar`, ou a palavra `palmo` ao sair)")
    if s.get('tira') not in (None, pid): _nada(f"{_nome(k)}: quem cava é ele, e quem tira nesta saída é outro")
    _, bem, q = c; p = _p(E, pid); ef = _paga(E, pid, k); ha = int(caca.coleta_de(E, s['ermo']).get(bem, 0)); nome, cat = M.le_materia(bem); tab = caca.K.COLETA[nome]
    if ha < 1: _nada(f"{_nome(k)}: não há mais {_bem(bem)} aqui")
    if s.get('un', {}).get(k): ef.append(['pessoa', pid, 'marca.caca', 'poe', dict(s, un=dict(s['un'], **{k: dict(s['un'][k], foi=True)}))])
    r = teste.rola(E, f"{_nome(k)}: tirar {_bem(bem)} {_est().em(E, s['ermo'])}" + (f" ({_mais(n['acerto'])})" if n['acerto'] else ''), tab['atributo'], caca.coleta_contra(E, s['ermo'], bem), mais=caca._soma(E, p, 'coleta', bem) - caca.corpo.pena(p, _agora(E)) + n['acerto'], quem=pid, **talento.kw(p, 'coleta'))
    L = [teste.diz(E, r)]
    if r['total'] < r['contra']: _est().aplica(E, 'coletar', ef, onde=s['ermo'], quem=[pid], texto=f"{_nm(E, pid)} cava mais um palmo, e só acha pedra"); return '\n'.join(L) + '\n  Só pedra, e a cova chama.' + _perigo(E, pid)
    y = min(ha, max(1, int(q * n['coleta_vezes']))); teto = {'Incomum': 1}.get(n.get('categoria_teto'), -1); up = M.materia(nome, cat + n['categoria_acima']) if n['categoria_acima'] and cat + n['categoria_acima'] <= teto and _est().sorte(E, f'{k}|{pid}').random() < n['chance'] else None
    ef += [['lugar', s['ermo'], 'coleta.' + bem, 'soma', -y], ['pessoa', pid, 'carga.' + bem, 'soma', y]] + ([['pessoa', pid, 'carga.' + up, 'soma', n['unidades']]] if up else [])
    _est().aplica(E, 'coletar', ef, onde=s['ermo'], quem=[pid], texto=f"{_nm(E, pid)} cava mais um palmo e tira {y} de {_bem(bem)}" + (f" e {n['unidades']} de {_bem(up)}" if up else ''))
    return '\n'.join(L) + f"\n  Um palmo abaixo havia mais: {y} de {_bem(bem)}" + (f", e um punhado melhor do que o lugar costuma dar ({n['chance_de']}): {n['unidades']} de {_bem(up)}" if up else '') + '.'


@faz('pele_pedida')
def _pede_pele(E, pid, k, n, **x):
    """senta, pede e espera: tira couro sem matar, e o mato não lhe guarda raiva"""
    import teste
    s = _no_mato(E, pid, k); p = _p(E, pid)
    if (p.get('marca') or {}).get('matou_dia') == _dia(E): _nada(f"{_nome(k)}: ele matou bicho hoje, e o mato sabe")
    at = 'Sabedoria' if 'Sabedoria' in p['atributos'] else 'Vontade'; assert n['teste']      # (o save de seis atributos não tem a Sabedoria: a Vontade responde por ela)
    _faz(E, pid, k, 'cacar', _paga(E, pid, k) + _poe_curso(E, pid, dict(de=k, encontro=n['encontro'], saida=s['desde'])), f"{_nm(E, pid)} senta, pede e espera", n['blocos'], 'nada')
    r = teste.rola(E, f"pedir a pele ao mato", at, n['cd'], quem=pid); ok = r['total'] >= n['cd']; b = M.materia('couro', 0)
    _est().aplica(E, 'coletar', [['pessoa', pid, 'carga.' + b, 'soma', n['materia_mais']]] if ok else [], onde=s['ermo'], quem=[pid], texto=f"o mato dá {n['materia_mais']} de {_bem(b)} a {_nm(E, pid)}" if ok else f"o mato não dá nada a {_nm(E, pid)}")
    return teste.diz(E, r) + '\n' + (f"A muda de uma serpente, o veludo de um cervo: {n['materia_mais']} de {_bem(b)}, sem morte." if ok else 'Nada vem. O mato ouviu, e disse que não.') + f" No resto desta saída o acaso o procura {_pct(-n['encontro'])} menos."


@faz('semente_guardada')
def _semente(E, pid, k, n, alvo=None, palavra=None, vira=None, **x):
    """enterra o que colheu e marca o lugar com três pedras: volta depois, e há mais, se ninguém chegou antes"""
    cs = list((_p(E, pid).get('marca') or {}).get('canteiros') or [])
    if vira:                                                 # a virada do dia (_virada_dele): o canteiro maduro que ninguém visita, outro colhe
        fr = [c for i, c in enumerate(cs) if not (c['pronto'] < _dia(E) and _est().sorte(E, f'{k}|{pid}|{i}|{c["ermo"]}').random() < n['roubo_por_dia'])]
        return ([['pessoa', pid, 'marca.canteiros', 'poe', fr or None]] + [y for _ in range(len(cs) - len(fr)) for y in unica.solta(E, pid, k)]) if len(fr) < len(cs) else []
    e = _no_mato(E, pid, k)['ermo']; em = _est().em(E, e)
    if palavra == 'colhe':
        meus = [c for c in cs if c['ermo'] == e and c['pronto'] <= _dia(E)]
        if not meus: _nada(f"{_nome(k)}: não há canteiro maduro {em}" + (f" (o próximo, no Dia {min(c['pronto'] for c in cs)})" if cs else ''))
        fr = [c for c in cs if c not in meus]; g = {}
        for c in meus: g[c['bem']] = g.get(c['bem'], 0) + c['rende']
        _est().aplica(E, 'coletar', [['pessoa', pid, 'marca.canteiros', 'poe', fr or None]] + [y for _ in meus for y in unica.solta(E, pid, k)] + [['pessoa', pid, 'carga.' + b, 'soma', q] for b, q in g.items()], onde=e, quem=[pid], texto=f"{_nm(E, pid)} colhe o canteiro {em}")
        return f"Entre as três pedras havia mais do que ele deixou: {_lista(g)}."
    nome, c = M.le_materia(alvo or '')
    if nome not in ('erva', 'madeira') or c is None or c >= n['categoria_teto']: _nada(f"{_nome(k)}: planta-se erva ou madeira, até a {_of().FEM[n['categoria_teto'] - 1]} (`caca.py planta erva:0`)")
    if (_p(E, pid).get('carga') or {}).get(alvo, 0) < 1: _nada(f"{_nome(k)}: pede 1 de {_bem(alvo)} na carga")
    _est().aplica(E, 'coletar', _paga(E, pid, k) + [['pessoa', pid, 'carga.' + alvo, 'soma', -1], ['pessoa', pid, 'marca.canteiros', 'poe', cs + [dict(bem=alvo, ermo=e, pronto=_dia(E) + n['prazo_dias'], rende=n['rende'])]]], onde=e, quem=[pid], texto=f"{_nm(E, pid)} planta {_bem(alvo)} {em}")
    return f"1 de {_bem(alvo)} fica na terra, entre três pedras. No Dia {_dia(E) + n['prazo_dias']} haverá {n['rende']}; daí em diante, a cada dia sem visita, 1 em {round(1 / n['roubo_por_dia'])} de outro colher."


@faz('raiz_que_grita')
def _raiz(E, pid, k, n, **x):
    """paga em sangue, puxa, ela grita, e o que sai pode ser melhor do que o chão prometia"""
    import caca
    e = _no_mato(E, pid, k)['ermo']; ha = caca.coleta_de(E, e); b = min((z for z, q in ha.items() if M.le_materia(z)[0] == 'erva' and q >= n['unidades']), key=lambda z: M.le_materia(z)[1], default=None) or _nada(f"{_nome(k)}: {_est().em(E, e)} não há erva que se arranque")
    up = _acima(E, pid, k, n, b, 'grito'); q = n['unidades']
    _est().aplica(E, 'coletar', _paga(E, pid, k) + [['lugar', e, 'coleta.' + b, 'soma', -q], ['pessoa', pid, 'carga.' + (up or b), 'soma', q]], onde=e, quem=[pid], texto=f"{_nm(E, pid)} arranca a raiz que grita")
    return f"Ele puxa, e ela grita. Sai {q} de {_bem(up or b)}" + (f" ({n['chance_de']}: o chão prometia {_bem(b)})" if up else '') + '. O grito se ouve longe.' + _perigo(E, pid, n['encontro'])


@faz('troca_no_toco')
def _toco(E, pid, k, n, alvo=None, por=None, **x):
    """deixa a mercadoria no toco e vira as costas: de manhã há outra coisa no lugar, que vale o mesmo"""
    e = _no_mato(E, pid, k)['ermo']; (a, ca), (b, cb) = M.le_materia(alvo or ''), M.le_materia(por or ''); c = _p(E, pid).get('carga') or {}
    if ca is None or cb is None or a not in M.MATERIAS or b not in M.MATERIAS or a == b and ca == cb: _nada(f"{_nome(k)}: `python3 caca.py toco MATÉRIA por=MATÉRIA` (metal:0, couro:0, osso:0, madeira:0, erva:0)")
    import tabelas_mercado as TM
    va, vb = TM.BASE_MATERIA.get(a, 1), TM.BASE_MATERIA.get(b, 1); tres = n.get('cinco_por_uma_acima') and ca == 0 and cb == 1; pede = min(5, n['unidades']) if tres else n['unidades']      # (a equipe, veio) são cinco por uma também no FUNDO, que troca mais coisa de uma vez
    if ca >= n['categoria_teto'] or cb != ca and not tres or cb > M.MATERIA_ATE: _nada(f"{_nome(k)}: o toco troca por coisa da mesma categoria, até a {_of().FEM[n['categoria_teto'] - 1]}" + ('; cinco Comuns por uma Incomum, no último degrau' if not n.get('cinco_por_uma_acima') else f' (ou {pede} Comuns por uma Incomum)'))
    if tres and va < vb: _nada(f"{_nome(k)}: {pede} por uma, só por coisa que não valha mais que a que ele deixa ({_bem(alvo)} vale {va}, {M.materia(b, 0) and _bem(M.materia(b, 0))} vale {vb})")
    q = pede if tres else min(pede, int(c.get(alvo, 0)))
    if not tres and q * va < vb: _nada(f"{_nome(k)}: {q} de {_bem(alvo)} não valem 1 de {_bem(por)}: o toco devolve o que vale o mesmo")
    if c.get(alvo, 0) < max(1, q): _nada(f"{_nome(k)}: pede {max(1, q)} de {_bem(alvo)} na carga")
    y = 1 if tres else min(q, q * va // vb); q = q if tres else math.ceil(y * vb / va); _ate_a_manha(E, pid, k, 'dormir', _paga(E, pid, k) + [['pessoa', pid, 'carga.' + alvo, 'soma', -q]], f"{_nm(E, pid)} deixa {q} de {_bem(alvo)} no toco e vira as costas")
    _est().aplica(E, 'coletar', [['pessoa', pid, 'carga.' + por, 'soma', y]], onde=e, quem=[pid], texto=f"no toco há {y} de {_bem(por)}")
    return f"De manhã, no toco, há {y} de {_bem(por)}. Ninguém viu quem trocou." + _perigo(E, pid)


# ---------- a carcaça e o campo ----------
def carcaca(E, leva, esp, bens, s=None):
    """(caca.acerta) {bem: quanto} de todas as carcaças da luta de caça, antes de repartir: a pele sem furo, o osso a mais (uma vez por saída)"""
    p = _p(E, leva)
    if not (p.get('classe') or p.get('classe2') or _de_fora(E)) or (s or {}).get('tirou'): return bens      # (variedade) _de_fora
    out = dict(bens)
    for b in bens:
        q = unica.mod(E, p, 'carcaca', bem=b)
        if q: out[b] += q
    return out


def depois(E, pid, leva, esp, saem, bens, s2, mais, S):
    """(caca.acerta) a luta fechou: o que fica escrito na saída e na mão de quem tem a única que mexe na carcaça, no campo, na presa. (a saída, os efeitos)"""
    ef = []
    if s2 is not None and saem and leva and mais and _de_fora(E): s2 = dict(s2, tirou=True)      # (variedade) uma vez por saída, também sem classe
    if s2 is not None and saem and leva and (_tem_curso(_p(E, leva))):
        if mais: s2 = dict(s2, tirou=True)
        if any(_tem(E, leva, k) for k in ('caca_agradecida', 'coracao_cru')): s2 = dict(s2, carcaca=dict(id=f"{esp}.{s2['lutas']}.{_agora(E)}", especie=esp, n=saem, bens=dict(bens), quando=_agora(E)))
        if _tem(E, leva, 'cheiro_do_bando'): ef.append(['pessoa', leva, 'marca.peles', 'poe', dict((_p(E, leva).get('marca') or {}).get('peles') or {}, **{esp: _dia(E)})])
    for q in {pid, leva} - {None}:
        if saem and _tem(E, q, 'pele_pedida'): ef.append(['pessoa', q, 'marca.matou_dia', 'poe', _dia(E)])
        if saem and _tem(E, q, 'presa_jurada') and _especie((_p(E, q).get('marca') or {}).get('presa')) == esp: ef += _presa(E, q, 'presa_jurada', _tem(E, q, 'presa_jurada')[2], morreu=esp)
    return s2, ef + campo(E, S, [f['id'] for f in S['L'] if f['lado'] == 'A' and f.get('id') in E['gente']], bens)


def campo(E, S, nossos, bens=None):
    """(caca, viagem, masmorra: acerta) o campo ficou com o grupo, e alguém tombou nele: quem junta o que fica no chão pode juntar o deste campo"""
    if S.get('fim') != 'A' or not any(f['lado'] == 'B' and f['estado'] in ('morto', 'caido') for f in S['L']): return []
    gente = [f for f in S['L'] if f['lado'] == 'B' and not f.get('bicho')]; mortos = [f['id'] for f in S['L'] if f['estado'] == 'morto' and f.get('id') in E['gente']]
    return [['pessoa', q, 'marca.campo', 'poe', dict(quando=_agora(E), onde=_aqui(E, q), gente=bool(gente), mortos=mortos)] for q in nossos if _p(E, q).get('estado') == 'vivo' and _tem(E, q, 'ficou_no_chao')]


@unica.passiva('pele_sem_furo', 'carcaca')
def _pele_sem_furo(E, p, n, bem=None, **x): return n['materia_mais'] if bem and M.le_materia(bem)[0] == 'couro' else 0
@unica.passiva('olho_pele', 'carcaca')
@unica.passiva('olho_pele', 'le')
def _olho_pele(E, p, n, bem=None, especie=None, **x): return n['materia_mais'] if bem and M.le_materia(bem)[0] == 'osso' else n['le'] if especie else 0


@faz('ficou_no_chao')
def _cata(E, pid, k, n, **x):
    """os outros levam as armas; ele leva o resto: junta a matéria que ficou no campo da luta"""
    import gente
    _livre_agora(E, pid, k); c = (_p(E, pid).get('marca') or {}).get('campo')
    if not c or c['onde'] != _aqui(E, pid) or _agora(E) - c['quando'] > 1: _nada(f"{_nome(k)}: é logo depois da luta, no campo que ficou com ele e onde alguém tombou")
    rs = _est().sorte(E, f'{k}|{pid}|{c["quando"]}'); nomes = ('metal', 'couro') if c['gente'] else ('osso', 'couro'); up = rs.random() < n['chance']; g = {}
    for i in range(n['unidades']): b = M.materia(nomes[i % 2] if n['unidades'] > 1 else rs.choice(nomes), 1 if up and i == 0 and n['categoria_teto'] > 1 else 0); g[b] = g.get(b, 0) + 1
    vista = [q for q in E['gente'] if q != pid and _p(E, q).get('estado') == 'vivo' and _aqui(E, q) == c['onde'] and any(m in gente.lacos_de(E, q) or gente.opiniao(E, q, m)[0] > 0 for m in c['mortos'])] if c['mortos'] else []
    _faz(E, pid, k, 'despojo', _paga(E, pid, k) + [['pessoa', pid, 'carga.' + b, 'soma', q] for b, q in g.items()] + [['pessoa', pid, 'marca.campo', 'poe', None]] + [y for q in vista for y in gente.lembra(E, q, pid, 'catou o chão em volta do morto', n['opiniao_se_percebe'])], f"{_nm(E, pid)} junta o que ficou no chão", n['blocos'])
    return f"No chão, entre o que ninguém quis: {_lista(g)}" + (f" (uma delas é Incomum: {_pct(n['chance'])} de chance de {n['chance_de']})" if up else '') + '.' + (f" {', '.join(_nm(E, q) for q in vista)} viu, e não gostou." if vista else '') + _perigo(E, pid)


@faz('caca_agradecida')
def _agradece(E, pid, k, n, **x):
    """ajoelha ao lado do bicho, agradece e deixa a parte da terra: o que leva rende mais, e no resto da saída vem menos coisa atrás do sangue"""
    s, c = _da_carcaca(E, pid, k); b = max((z for z in c['bens'] if M.le_materia(z)[1] is not None), key=lambda z: (c['bens'][z], z), default=None) or _nada(f"{_nome(k)}: esta carcaça não dá matéria")
    _est().aplica(E, 'cacar', _paga(E, pid, k, alvo=c['id']) + [['pessoa', pid, 'carga.' + b, 'soma', n['materia_mais']]] + _poe_curso(E, pid, dict(de=k, encontro=n['encontro'], saida=s['desde']), tira=(k,)), onde=s['ermo'], quem=[pid], texto=f"{_nm(E, pid)} agradece a caça")
    return f"Ele agradece, e deixa a parte da terra. {n['materia_mais']} de {_bem(b)} a mais; no resto desta saída o acaso o procura {_pct(-n['encontro'])} menos."


def _da_carcaca(E, pid, k):
    s = _no_mato(E, pid, k); c = s.get('carcaca')
    if not c or _agora(E) - c['quando'] > 0: _nada(f"{_nome(k)}: é na carcaça fresca, logo depois da luta (antes de o tempo andar)")
    return s, c


@faz('coracao_cru')
def _coracao(E, pid, k, n, **x):
    """come o coração da fera ainda quente: por alguns dias fareja, ouve e vê no escuro como ela"""
    s, c = _da_carcaca(E, pid, k)
    if (_est().especie(c['especie']) or {}).get('cat', 0) < 1: _nada(f"{_nome(k)}: pede fera Incomum ou acima")
    if _curso(E, pid, k): _nada(f"{_nome(k)}: ainda há um coração nele (até o Dia {_curso(E, pid, k)[0]['ate']})")
    nuc = next((i for i, it in E['itens']['itens'].items() if it.get('tipo') == 'nucleo' and it.get('dono') == pid and it.get('de') == c['especie'] and any(f"Dia {_dia(E)}:" in h for h in it.get('historia') or [])), None)
    _est().aplica(E, 'cacar', _paga(E, pid, k, alvo=c['id']) + ([['item', nuc, 'some']] if nuc else []) + _poe_curso(E, pid, dict(de=k, rastro=n['rastro'], escuro=n['escuro_pena'], ate=_dia(E) + n['dias'])), onde=s['ermo'], quem=[pid], texto=f"{_nm(E, pid)} come o coração do bicho")
    return f"O coração ainda bate quando ele o morde. Até o Dia {_dia(E) + n['dias']}: {_mais(n['rastro'])} no rastro, e o escuro não lhe pesa." + (' O núcleo foi junto.' if nuc else '')


# ---------- o encontro ----------
def le_encontro(E, pid, enc):
    """(caca._le_encontro) o que as únicas leem no bicho à frente, e o que ele pode fazer com elas. [linhas]"""
    p = _p(E, pid)
    if not (p.get('classe') or p.get('classe2')) or enc.get('toca'): return []
    import bichos
    esp = enc['especie']; e = _est().especie(esp); L = []; x = _tem(E, pid, 'olho_pele'); s = _saida(E, pid) or {}
    if x: L.append(f"{_nome('olho_pele')} ({_olho_pele(E, p, x[2], especie=esp)}): " + (f"há núcleo nele, {T.CATS[e['cat']]}." if e.get('nucleo') and e['cat'] >= bichos.TB.NUCLEO_DESDE else 'não há núcleo nele.'))
    le = _le(E, p, esp)
    if le: L.append(le)
    if enc.get('manso'): L.append(f"{_nome('ps_verde_bicho')}: ele o conhece, e não o ataca primeiro.")
    if enc.get('batido'): L.append(f"{_nome('trecho_na_frente')}: ele já o tinha visto; a vantagem é sua.")
    if enc['viu'] == 'bicho' and _tem(E, pid, 'vento_na_cara') and not unica.pode(E, pid, 'vento_na_cara'): L.append(f"{_nome('vento_na_cara')}: `caca.py vento larga` (passa ao largo) · `caca.py vento espera` (você viu primeiro) · `caca.py vento colado` (chega perto e ataca)")
    if _tem(E, pid, 'laco_firme') and (p.get('laco') or {}).get('ermo') == s.get('ermo') and not unica.pode(E, pid, 'laco_firme'): L.append(f"{_nome('laco_firme')}: `caca.py olha` (ela rola a Vontade)")
    if enc['viu'] == 'caçador' and _tem(E, pid, 'sinal_na_pegada') and not unica.pode(E, pid, 'sinal_na_pegada'): L.append(f"{_nome('sinal_na_pegada')}: `caca.py deixar`, e depois `caca.py sinal {esp}` risca a pegada dele.")
    return L


@unica.passiva('bicho_lido', 'le')
def _bicho_lido(E, p, n, especie=None, **x): return n['le'] if especie else 0      # (o +1 no acerto contra o que ele rastreou é da ficha da luta: n['acerto'], pelo classe.ficha)
@unica.passiva('sabor_caca', 'le')
@unica.passiva('sabor_caca', 'rastro')
def _vento_conta(E, p, n, especie=None, **x): m = p.get('marca') or {}; return 0 if m.get('unica_dia') != _dia(E) or not (n['usos'] and n['por']) else n['le'] if especie else n['rastro']      # a única do feito torto usada hoje: o rastro do dia, e o que o inimigo é


def _le(E, p, esp):
    """o que o caçador lê do bicho além do que todos sabem: o nível, a coragem, o PV por alto"""
    x = unica.tem(p, 'bicho_lido', E) or (unica.tem(p, 'sabor_caca', E) if (p.get('marca') or {}).get('unica_dia') == _dia(E) else None)
    if not x: return ''
    import bichos, pessoas
    q = (_bicho_lido if unica._base(x[0]['chave']) == 'bicho_lido' else _vento_conta)(E, p, x[2], especie=esp); e = _est().especie(esp); pv = ''
    if 'PV' in str(q): f = pessoas.ficha(bichos.bicho(esp)); pv = f", PV perto de {round(f['pv'] / 10) * 10 or f['pv']}"
    return f"{x[0]['nome']} ({q}): grau {e['grau']}, nível {e['nivel']}" + (f", coragem {_mais(e.get('coragem') or 0)}, {', '.join(e['tracos']) or 'sem traço'}" if 'traços' in str(q) else '') + pv + '.'


@faz('vento_na_cara')
def _vento(E, pid, k, n, alvo=None, vantagem='', **x):
    """o bicho ia vê-lo primeiro, mas ele já tinha sentido o cheiro: passa ao largo, espera, ou chega perto com vantagem"""
    import caca
    como = U.sem_acento(alvo or ''); s = _saida(E, pid); v = _viagem(E, pid)
    if como not in ('larga', 'espera', 'colado'): _nada(f"{_nome(k)}: `vento larga`, `vento espera` ou `vento colado`")
    if v and v.get('fase') == 'encontro' and 'estrada' in n['onde']:
        import viagem
        enc = v['encontro']
        if enc['tipo'] != 'bicho' or enc['viu'] == 'nós': _nada(f"{_nome(k)}: " + ('é do bicho, e não do bando' if enc['tipo'] != 'bicho' else 'ele já o viu primeiro'))
        ef = _paga(E, pid, k)
        if como == 'larga': viagem._marca(E, pid, dict(v, fase='anda', encontro=None), f"{_nm(E, pid)} sente o vento e passa ao largo", mais=ef + _poe_curso(E, pid, dict(de=k, rastro=n['rastro'], especie=enc['especie'], ate=_dia(E) + 1))); return 'Ele sente o cheiro antes, e passa ao largo. `viagem.py segue` continua o caminho.'
        viagem._marca(E, pid, dict(v, encontro=dict(enc, viu='nós')), f"{_nm(E, pid)} sente o vento, e vê primeiro", mais=ef); return viagem.atacar(E, pid, 'colado' if n['vantagens'] else 'perto') if como == 'colado' else viagem.le(E, pid)
    if not s or s['fase'] != 'encontro' or s['encontro']['viu'] != 'bicho' or 'ermo' not in n['onde']: _nada(f"{_nome(k)}: é quando o acaso traz bicho que o viu primeiro")
    ef = _paga(E, pid, k); enc = {a: b for a, b in s['encontro'].items() if a not in ('investe', 'persegue')}; esp = enc['especie']; assert n['viu'] == 'cacador'
    if como == 'larga':
        caca._marca(E, pid, dict(s, fase='procura', encontro=None), f"{_nm(E, pid)} sente o vento e passa ao largo", mais=ef + (_poe_curso(E, pid, dict(de=k, rastro=n['rastro'], especie=esp, saida=s['desde'])) if n['rastro'] else []))
        return f"Ele já está deitado quando {caca._nome(esp, 1)} passa." + (f" O bicho deixado em paz fica fácil de seguir: {_mais(n['rastro'])} no rastro dele, nesta saída." if n['rastro'] else '') + ' `caca.py segue` segue a procura.'
    enc = dict(enc, viu='caçador', margem=n['vantagens'] * caca.K.POSICAO_CADA, distancia=True); caca._marca(E, pid, dict(s, encontro=enc), f"{_nm(E, pid)} sente o vento, e vê primeiro", mais=ef)
    return caca.atacar(E, pid, inicio='colado', vantagens=[z for z in vantagem.split(',') if z]) if como == 'colado' else '\n'.join(caca._le_encontro(E, pid, enc, s['restam']))


@faz('laco_firme')
def _olha(E, pid, k, n, **x):
    """olha a fera nos olhos até uma das duas lembrar do trato: se ela falha na Vontade, o encontro se desfaz; se não, a luta abre de perto"""
    import caca
    s = _saida(E, pid); p = _p(E, pid)
    if not s or s['fase'] != 'encontro' or s['encontro'].get('toca'): _nada(f"{_nome(k)}: é com a fera à frente (na luta: {n['acao']} ação e {_mais(n['defesa'])} na Defesa, e ela {'não o golpeia' if n['nao_o_golpeia'] else ''} enquanto olha)")
    if (p.get('laco') or {}).get('ermo') != s['ermo']: _nada(f"{_nome(k)}: o trato é com o ermo do laço dele, e este não é")
    esp = s['encontro']['especie']; e = _est().especie(esp); a = e['atributos']['Vontade']; rs = _est().sorte(E, f'{k}|{pid}|{esp}'); d = [rs.randint(1, 20), rs.randint(1, 20)]; t = sum(d) + T.bonus(a) + T.dados_rola(a, lambda m: rs.randint(1, m)); ef = _paga(E, pid, k)
    conta = f"A {n['teste']}: {t} contra {n['cd']}."
    if t < n['cd']: caca._marca(E, pid, dict(s, fase='procura', encontro=None), f"{_nm(E, pid)} olha {e['nome']} nos olhos, e ele se vai", mais=ef); return conta + ' Ela baixa a cabeça primeiro, e vai embora. Podia não ter baixado. `caca.py segue` segue a procura.'
    caca._marca(E, pid, dict(s, encontro=dict(s['encontro'], viu='bicho')), f"{_nm(E, pid)} olha {e['nome']} nos olhos, e ele não cede", mais=ef)
    return caca._luta_abre(E, pid, caca.K.INICIO_ACASO, {}, None, [], [conta + ' Ela não cede, e a arma dele estava no chão: ele a apanha com o bicho já em cima.'])


@faz('isca_no_frasco')
def _isca(E, pid, k, n, alvo=None, frasco=None, **x):
    """abre o frasco contra o vento e senta: vem o bicho que ele chamou; mas o vento também leva o cheiro a outros narizes"""
    import caca
    s = _no_mato(E, pid, k); esp = _especie(alvo) or _nada(f"{_nome(k)}: diga o bicho (`caca.py isca lobo`)"); B = caca.bichos_de(E, s['ermo'])
    if esp not in caca.teto_de(E, s['ermo']) and esp not in B: _nada(f"{_nome(k)}: {_est().especie(esp)['nome']} não vive neste ermo")
    d = unica.acha_materia(_p(E, pid), 'dose', n['materia_custa']['dose'], frasco); _faz(E, pid, k, 'cacar', _paga(E, pid, k, materia={'dose': d}), f"{_nm(E, pid)} abre o frasco contra o vento", n.get('blocos') or 0, 'nada')
    if _p(E, pid)['estado'] != 'vivo' or not B: return 'O vento leva o cheiro, e nada vem.'
    esc = E['relogio']['bloco'] in M.ESCUROS; rs = _est().sorte(E, f'{k}|{pid}|{esp}')
    if B.get(esp) and rs.random() < n['chance']: enc = dict(especie=esp, n=caca._quantos(E, s['ermo'], esp, f'caca|{pid}|bando'), viu='caçador', margem=0, escuro=esc, acerto1=n.get('acerto1') or 0); t = f"Vem o bicho que ele chamou ({n['chance_de']}: {_pct(n['chance'])})."
    else:
        o = caca._sorteia({e: q * caca.K.indole(e)[0] for e, q in B.items()}, rs) or esp; enc = dict(especie=o, n=min(B.get(o, 1), caca._quantos(E, s['ermo'], o, f'caca|{pid}|bando') + 1), viu='bicho', margem=0, escuro=esc); t = f"O cheiro chamou outro nariz ({n['falhou']})."
    return caca._encontro(E, pid, enc, [t])


@faz('cheiro_do_bando')
def _veste_pele(E, pid, k, n, alvo=None, couro=None, **x):
    """veste a pele ainda fresca e anda com o cheiro deles: o bando o toma por um dos seus"""
    esp = _especie(alvo) or _nada(f"{_nome(k)}: diga a espécie (`caca.py veste lobo`)"); m = (_p(E, pid).get('marca') or {}).get('peles') or {}; nm = _est().especie(esp)['nome']
    if _dia(E) - m.get(esp, -99) > 3: _nada(f"{_nome(k)}: pede a pele fresca (até 3 dias) de um bicho desses que ele abateu")
    b = unica.acha_materia(_p(E, pid), 'couro', n['materia_custa']['couro'], couro)
    _est().aplica(E, 'ajustar', _paga(E, pid, k, materia={'couro': b}) + _poe_curso(E, pid, dict(de=k, especie=esp, rastro=n['rastro'], encontro=n['encontro'], pessoas=n['pessoas'], ate=_dia(E) + n['dias'] - 1), tira=(k,)) + [['pessoa', pid, 'marca.peles', 'poe', {a: q for a, q in m.items() if a != esp} or None]], onde=_aqui(E, pid), quem=[pid], texto=f"{_nm(E, pid)} veste a pele fresca de {nm}")
    return f"Ele anda com o cheiro de {nm}, {n['vale_para']}, até o Dia {_dia(E) + n['dias'] - 1}: {_mais(n['rastro'])} no rastro {_est().de_nome(nm)}, e o acaso traz {_pct(-n['encontro'])} menos deles" + (' (a ele e a mais um)' if n['pessoas'] > 1 else ' (se anda só)') + '. A pele se perde no fim.'


@faz('sinal_na_pegada')
def _sinal(E, pid, k, n, alvo=None, **x):
    """risca uma runa dentro da pegada ainda fresca: por alguns dias sabe para que lado e a que distância anda o dono dela"""
    import caca
    s = _no_mato(E, pid, k); esp = _especie(alvo) or _nada(f"{_nome(k)}: diga o bicho (`caca.py sinal lobo`)"); nm = _est().especie(esp)['nome']
    if esp not in (s.get('pegadas') or []) and (s.get('sangue') or {}).get('especie') != esp: _nada(f"{_nome(k)}: pede a pegada fresca de {nm} (o rastro que ele achou nesta saída, ou o sangue do que fugiu)")
    if len(_curso(E, pid, k)) >= n['unidades']: _nada(f"{_nome(k)}: já há {_est().tantos(n['unidades'], 'sinal vivo', 'sinais vivos')}")
    ate = _dia(E) + n['dias'] - 1; _est().aplica(E, 'cacar', _paga(E, pid, k) + _poe_curso(E, pid, dict(de=k, especie=esp, rastro=n['rastro'], ate=ate)), onde=s['ermo'], quem=[pid], texto=f"{_nm(E, pid)} risca o sinal na pegada {_est().de_nome(nm)}")
    q = caca.bichos_de(E, s['ermo']).get(esp, 0); R = [f"é {'um só' if q == 1 else f'um de {q}'}", 'vai ferido' if (s.get('sangue') or {}).get('especie') == esp else 'não vai ferido'][:n.get('perguntas') or 0]
    return f"A runa segura a pegada até o Dia {ate}: o dono dela anda {_est().em(E, s['ermo'])}, a {_est().tantos(caca.longe(E, s['ermo']), 'bloco')} de casa; {_mais(n['rastro'])} no rastro dele." + (f" Ela diz mais: {'; '.join(R)}." if R else '')


@faz('chao_nao_mente')
def _chao(E, pid, k, n, **x):
    """lê o que pisou ali, sem teste: quantos foram e há quanto tempo; o que o motor não guarda, o Mestre responde pela cena"""
    l = _aqui(E, pid); L_ = E['lugares'][l]; _livre_agora(E, pid, k)
    if any(e.get('lugar') == l for e in _curso(E, pid, k)): _nada(f"{_nome(k)}: ele já leu este chão hoje")
    import caca; tan = _est().tantos; v = _viagem(E, pid) or {}; d = _est().descida(E, pid); lido = []
    if d:
        import masmorra
        for z in masmorra.vizinhas(E, pid) if hasattr(masmorra, 'vizinhas') else L_.get('saidas') or L_.get('vizinhos') or []:
            z = z if isinstance(z, str) else (z or {}).get('para')
            if z in E['lugares'] and masmorra.ocupada(E, z): B = caca.bichos_de(E, z); lido.append(f"para {_est().em(E, z)[3:] if _est().em(E, z).startswith('em ') else E['lugares'][z]['nome']}: " + (', '.join(caca._nome(b, q) for b, q in B.items()) or 'alguém grande') + ', pisada de hoje')
    elif L_.get('tipo') == 'estrada':
        if L_.get('bando'): lido.append(f"{tan(L_['bando'], 'homem', 'homens')} de bota, parados à beira, pisada de hoje")
        if L_.get('passa') in E['lugares']: lido += [f"{caca._nome(b, caca._quantos(E, L_['passa'], b, f'{k}|{l}|{b}'))} cruzaram o caminho" for b, q in sorted(caca.bichos_de(E, L_['passa']).items(), key=lambda t: -t[1])[:2]]
    else:                                                    # (a contagem do ermo é do Mestre: lê-se o bando que passou, e do chefe só a pisada)
        B = sorted(caca.bichos_de(E, l).items(), key=lambda t: -t[1]); lido = [f"{caca._nome(b, caca._quantos(E, l, b, f'{k}|{l}|{b}'))}, pisada de hoje" for b, q in B if not _est().especie(b)['chefe']][:4] + ['uma pisada maior do que a de qualquer bicho daqui, de dias'] * any(_est().especie(b)['chefe'] for b, _ in B)
    _est().aplica(E, 'viagem' if v else 'masmorra' if d else 'cacar', _paga(E, pid, k) + _poe_curso(E, pid, dict(de=k, rastro=n['rastro'], lugar=l, ate=_dia(E))), onde=l, quem=[pid], texto=f"{_nm(E, pid)} lê o chão {_est().em(E, l)}")
    return f"O CHÃO {_est().em(E, l)} ({n['le']}): " + ('; '.join(lido) or 'ninguém passou aqui há dias') + f". Quem ele seguir daqui, hoje, segue com {_mais(n['rastro'])} no rastro. SÓ O MESTRE: o que o chão diz de quem não está gravado (o rumo, o ferido, o carregado) sai da cena, até onde o degrau lê."


# ---------- a surpresa ----------
ALERTA = {}                                                  # quem sentiu a tocaia sozinho nesta luta (o lado o monta: `lado`)


@unica.passiva('ermo_conhecido', 'surpresa')
def _ermo_conhecido(E, p, n, ermo=None, **x): return n['sem_surpresa'] if ermo and ((p.get('marca') or {}).get('foi_ao_ermo') or {}).get(ermo, 0) >= n['saidas'] else 0
@unica.passiva('ps_verde_bicho', 'surpresa')
def _verde_bicho(E, p, n, ermo=None, especie=None, **x):
    import tabelas_bichos as TB
    e = _est().especie(especie) if especie else None; return n['nao_o_golpeia'] if e and ermo and (p.get('laco') or {}).get('ermo') == ermo and TB.GRAUS.index(e['grau']) <= TB.GRAUS.index(n['grau_max']) else 0      # no ermo do laço, o bicho até este grau não o ataca primeiro


@faz('cheiro_de_gente')
def _nariz(E, pid, k, n, tocaia=None, **x):
    """sente a tocaia antes de entrar nela: dispara sozinha quando a luta ia abrir com o lado dele surpreendido"""
    if not tocaia: _nada(f"{_nome(k)} não tem ordem: dispara sozinha quando a luta ia abrir com ele surpreendido")
    if unica.pode(E, pid, k) or not n['sem_surpresa'] or not tocaia['gente'] and 'bicho' not in n['vale_para'] or tocaia.get('morto'): return None
    pago = _paga(E, pid, k); c = sum(e[4] for e in pago if e[:1] == ['pessoa'] and e[2:4] == ['cansaco', 'soma']); custou = f' ({str(c).replace(".", ",")} de cansaço)' if c else ''      # (a equipe, veio) o que se pagou de verdade: a FUNDA paga 2, a vez a mais da LARGA paga 3, a LEVE não paga
    _est().aplica(E, tocaia['evento'], pago, onde=_aqui(E, pid), quem=[pid], texto=f"{_nm(E, pid)} sente o cheiro da tocaia")
    if 'os seus' not in n['vale_para'] and len(_vivos_com(E, pid)) > 1: ALERTA[pid] = _agora(E); ALERTA[pid, 'diz'] = f"{_nome(k)}: {_nm(E, pid)} sentiu a tocaia, e não perde o turno; os que andam com ele, sim{custou}"; return 'só ele'
    ALERTA[pid, 'diz'] = f"{_nome(k)}: {_nm(E, pid)} sentiu a tocaia antes de entrar nela: ninguém perde o turno{custou}"
    if n['escolhe_distancia'] and DITO.get('inicio') in ('longe', 'perto', 'colado'): ALERTA[pid, 'inicio'] = DITO['inicio']
    return 'todos'


def surpresa(E, pid, surp, estrada=False, gente=False, ermo=None, especie=None, evento='cacar', morto=False, **x):
    """(caca, viagem, masmorra: _luta_abre) quem perde o primeiro turno ('A': os de casa)"""
    if surp == 'B' and __import__('ramos_presa').nao_surpreende(E, pid): ALERTA[pid, 'diz'] = 'sozinho, quem é da Batida não pega ninguém de surpresa: ninguém perde o turno'; return None      # (variedade)
    p = _p(E, pid)
    if surp != 'A' or not (_tem_curso(p) or _de_fora(E)): return surp      # (variedade) _de_fora: a passiva de quem não tem classe
    if unica.mod(E, p, 'surpresa', estrada=estrada, ermo=ermo, especie=especie): ALERTA[pid, 'diz'] = 'a classe dele não se deixa surpreender aqui: ninguém perde o turno'; return None
    return None if _tem(E, pid, 'cheiro_de_gente') and _nariz(E, pid, 'cheiro_de_gente', _tem(E, pid, 'cheiro_de_gente')[2], tocaia=dict(gente=gente, evento='viagem' if estrada else evento, morto=morto)) == 'todos' else surp


def aviso(E, pid): t = ALERTA.pop((pid, 'diz'), None); return f'\n{t}.' if t else ''      # (as mesmas) o que a mesa lê da tocaia que não pegou
def usou_na_luta(E, f, pid): return _torto(E, pid) if f.get('unica_usos') else []      # (ato.luta_fecha) o feito torto usou a única dele na luta de hoje
def lado(E, pid, A, enc):
    """(caca, viagem, masmorra: _luta_abre) a lista de quem luta do lado de casa: o que cada um leva do que as únicas fizeram antes da luta"""
    acabou_o_silencio(E, pid)
    if ALERTA.pop(pid, None) == _agora(E): A[0]['alerta'] = True      # (o Cheiro de Gente, na Recebida) ele não perde o primeiro turno; os outros, sim
    if enc.get('acerto1'): A[0]['acerto1'] = enc['acerto1']      # (a Isca no Frasco) o primeiro golpe em quem veio pelo cheiro
    if _curso(E, pid, 'trecho_na_frente') and len(A) > 1:
        for a in A[1:]: a['linha'] = 'trás'                 # (Um Trecho na Frente) ele abre a briga: os seus estão atrás
    return A


# ---------- a presa e a marca ----------
def presa_diz(E, pid, nome):
    """(classe.presa) jura a presa: confere a que há, o prazo de trocar, e a espécie"""
    x = _tem(E, pid, 'presa_jurada'); return _presa(E, pid, 'presa_jurada', x[2], alvo=nome)


@faz('presa_jurada')
def _presa(E, pid, k, n, alvo=None, morreu=None, **x):
    """cheira a terra e diz o nome: contra a presa, mais dano (o classe.ficha o leva à luta), e o rastro dela não se perde"""
    m = _p(E, pid).get('marca') or {}; so_uma = 'espécie' not in n['vale_para']; a = m.get('presa')
    if morreu: return [['pessoa', pid, 'marca.presa', 'poe', None], ['pessoa', pid, 'marca.presa_dia', 'poe', None]] if so_uma else []      # (na Recebida a presa é UMA: morta, a jura acabou)
    if not alvo: _nada(f"{_nome(k)}: `python3 classe.py presa NOME|ESPÉCIE`")
    if a and _dia(E) - (m.get('presa_dia') or -99) < n['troca_dias']: _nada(f"{_nome(k)}: {n['presas']} presa por vez, e a de agora é {a}: troca-se no Dia {m['presa_dia'] + n['troca_dias']}, ou quando ela morrer")
    esp = _especie(alvo); nome = esp or alvo
    _est().aplica(E, 'mestre', [['pessoa', pid, 'marca.presa', 'poe', nome], ['pessoa', pid, 'marca.presa_dia', 'poe', _dia(E)]] + unica.gasta(E, pid, k), onde=_aqui(E, pid), quem=[pid], texto=f"{_nm(E, pid)} jura a presa: {alvo}")      # (a equipe, veio) esta não tem preço, e a FUNDA cansa: 1 de cansaço ao jurar
    return [f"a presa jurada: {alvo} ({n['vale_para']}). Contra ela: +{_pct(n['dano'] - 1)} de dano" + (f", {_mais(n['acerto'])} no acerto" if n['acerto'] else '') + f", {_mais(n['rastro'])} no rastro" + (', e o tiro nela não vê cobertura' if n['ignora_cobertura'] else '') + f". Contra os outros, {_mais(n['acerto_fora'])} no acerto." + (f" Custou {n['cansaco']} de cansaço." if n.get('cansaco') else '')]


@faz('marca_ser')
def _marcado(E, pid, k, n, alvo=None, pergunta=None, **x):
    """a cicatriz puxa para um lado: a direção e a distância do ser e da cria, e a pergunta ao Mestre"""
    import regiao
    m = (_p(E, pid).get('marca') or {}).get('marca_ser'); ser = _especie(alvo) or (alvo if alvo in E['gente'] else None) if alvo else (m or {}).get('ser')
    if not ser: _nada(f"{_nome(k)}: diga o ser (`caca.py marca SER`)")
    if m and m['ser'] != ser: _nada(f"{_nome(k)}: a cicatriz é de {_ser_nome(E, m['ser'])}, e só dela")
    parte = (m or {}).get('parte') or _est().sorte_fixa(E, f'{k}|{pid}|parte').choice(T.PARTES[1:]); sem = (_dia(E) - 1) // 7; q = list((m or {}).get('inteiras') or [sem, 0]); q = q if q[0] == sem else [sem, 0]
    int_ = bool(pergunta) and q[1] < n['resposta_inteira']; q[1] += int_
    ef = _paga(E, pid, k) + [['pessoa', pid, 'marca.marca_ser', 'poe', dict(ser=ser, parte=parte, inteiras=q)]] + _poe_curso(E, pid, dict(de=k, especie=ser, rastro=n['rastro'], ate=_dia(E)), tira=(k,)); _est().aplica(E, 'mestre', ef, onde=_aqui(E, pid), quem=[pid], texto=f"a marca de {_nm(E, pid)} coça")
    onde = [l for l, z in E['lugares'].items() if isinstance(z, dict) and ((z.get('bichos') or {}).get(ser) or (z.get('covil') or {}).get('especie') == ser or (z.get('covil') or {}).get('chefe') == ser)] + ([_aqui(E, ser)] if ser in E['gente'] else []); cam = min((c for c in (_caminho(E, _aqui(E, pid), l) for l in onde) if c), key=lambda c: c[1], default=None)
    t = f"A marca puxa para {E['lugares'][cam[0]]['nome']}, a {_est().tantos(cam[1], 'bloco')} de caminho." if cam else 'A marca coça, e não puxa para lado nenhum: SÓ O MESTRE sabe onde ele anda (diga o lado e os dias).'
    return t + f" Hoje, {_mais(n['rastro'])} no rastro dele e da cria. Quando ele sente o ser, o ser o sente." + (f" A PERGUNTA (\"{pergunta}\"): SÓ O MESTRE responde a verdade" + (f", inteira ({q[1]} de {n['resposta_inteira']} nesta semana)" if int_ else f", com sim ou não ({n['verdades']} por dia)") + '.' if pergunta else f" E uma pergunta de sim ou não: `caca.py marca pergunta=\"...\"`.") + (f" Na parte marcada ({parte}) não se veste armadura." if n['parte_nua'] else '')


def _ser_nome(E, s): return (_est().especie(s) or {}).get('nome') or _nm(E, s)


def _caminho(E, de, para):
    """(o primeiro lugar do caminho, quantos blocos até lá), pelos vizinhos e pelas estradas. None: não há caminho"""
    if de == para: return para, 0
    import heapq
    G = {}
    for l, z in E['lugares'].items():
        if not isinstance(z, dict): continue
        for v in z.get('vizinhos') or []: G.setdefault(l, []).append((v, (E['lugares'].get(v) or {}).get('longe') or 1))
        if z.get('tipo') == 'estrada' and len(z.get('ponta') or []) == 2: a, b = z['ponta']; G.setdefault(a, []).append((b, z['longe'])); G.setdefault(b, []).append((a, z['longe'])); G.setdefault(l, []).extend([(a, 1), (b, 1)])
    H = [(0, de, None)]; vis = set()
    while H:
        d, l, pri = heapq.heappop(H)
        if l in vis: continue
        vis.add(l)
        if l == para: return pri or para, d
        for v, c in G.get(l, []):
            if v not in vis: heapq.heappush(H, (d + int(c or 1), v, pri or v))
    return None


# ================================================================ A ESTRADA (viagem.py) ================================================================
PALAVRA_ESTRADA = dict(marcha='golpe_serra', promessa='promessa_de_estrada')      # o que se diz ao sair: `viagem.py ir DESTINO promessa`
QUEBROU = 2                                                  # o cansaço de quem quebra a promessa da estrada
DIZIMO = (0.10, 5)                                           # o que a promessa cumprida deixa no fim: a fração da prata que ele leva, e o menos que deixa


def ditas_estrada(E, pid, pos):
    """(viagem.main) (as únicas ditas ao sair, as outras palavras, se vai devagar: pára a cada bloco)"""
    un = []; resto = []
    for x in pos:
        y = U.sem_acento(x).lower()
        if y in PALAVRA_ESTRADA:
            if not _tem(E, pid, PALAVRA_ESTRADA[y]): _nada(unica.pode(E, pid, PALAVRA_ESTRADA[y]))
            un.append(PALAVRA_ESTRADA[y])
        elif y != 'devagar': resto.append(x)
    return un, resto, any(U.sem_acento(x).lower() == 'devagar' for x in pos)


def parte(E, pid, v, un=(), devagar=False):
    """(viagem.ir) a viagem que abre: (o registro dela, os efeitos do mesmo evento, as linhas da mesa)"""
    A = dict(v=v, ef=[], L=[])
    if devagar: v['devagar'] = True
    for k in un or (): x = _tem(E, pid, k); unica.feita(k)(E, pid, k, x[2], abre=A, g=_gv(E, pid, k, x[1]))
    return v, A['ef'], A['L']


def noite(E, pid, vezes):
    """o quanto a noite multiplica o encontro da estrada: a passiva que anda de noite tira a parte dela"""
    pena = unica.mod(E, _p(E, pid), 'escuro_estrada'); return vezes if not pena else 1 + (vezes - 1) * max(0, 1 - pena)


@unica.passiva('ps_noite_longa', 'escuro_estrada')
def _noite_longa(E, p, n, **x): return 1 - n['escuro_pena']      # a parte da pena da noite que ele não sente
@unica.passiva('meio_pedagio', 'pedagio')
def _meio_pedagio(E, p, n, volta=None, **x): return (n.get('volta_sem_pagar_dias') or 0) if volta else -n['pedagio']


def pedagio(E, pid, taxa, estrada=None):
    """(viagem._encontro) o que o bando pede a quem tem a mão da estrada: nunca de graça, a não ser de quem pagou nesta estrada há poucos dias (na Plena)"""
    x = _tem(E, pid, 'meio_pedagio')
    if not taxa or not x: return max(1, round(taxa * (1 - unica.mod(E, _p(E, pid), 'pedagio')))) if taxa else taxa
    pg = ((_p(E, pid).get('marca') or {}).get('pagou') or {}).get(estrada); return 0 if pg is not None and _dia(E) - pg <= _meio_pedagio(E, _p(E, pid), x[2], volta=True) and x[2].get('volta_sem_pagar_dias') else max(1, round(taxa * (1 - unica.mod(E, _p(E, pid), 'pedagio'))))


def pagou(E, pid, estrada):
    """(viagem.pagar) a data do pedágio, para quem volta sem pagar"""
    x = _tem(E, pid, 'meio_pedagio'); return [['pessoa', pid, 'marca.pagou', 'poe', dict((_p(E, pid).get('marca') or {}).get('pagou') or {}, **{estrada: _dia(E)})]] if x and x[2].get('volta_sem_pagar_dias') else []


def encontra(E, pid, v, enc, L):
    """(viagem.anda) o encontro que o bloco deu, antes de o grupo chegar a ele: o que foi visto e se contorna, a vantagem de quem viu antes, o bando que já recebeu, a promessa que o faz pensar.
    None: passa-se por ele"""
    if not enc or not _tem_curso(_p(E, pid)) and not v.get('visto'): return enc
    t = str(_agora(E)); q = _p(E, pid)['nome']; vis = (v.get('visto') or {}).get(t)
    if vis == 'contorna': L.append(f"O que o corvo viu fica para trás: {'o bando' if enc['tipo'] == 'bando' else 'o bicho'} espera na estrada, e o grupo passa por fora."); return None
    if vis == 'vantagem' or any(e.get('vantagem') for e in _curso(E, pid, 'trecho_na_frente')): enc = dict(enc, viu='nós')
    if enc['tipo'] == 'bando' and not enc['taxa']: L.append(f"O bando reconhece {q}: já pagou nesta estrada, e passa sem pagar."); return None
    if enc['tipo'] == 'bando' and v.get('promessa'): return _promessa(E, pid, 'promessa_de_estrada', _num('promessa_de_estrada', v['promessa']['g']), bando=enc, L=L)
    return enc


@faz('promessa_de_estrada')
def _promessa(E, pid, k, n, abre=None, g=0, bando=None, L=None, fim=None, quebra=None, **x):
    """diz aonde vai e por quê: a estrada cansa menos, e o bando que o para pensa duas vezes. Quem ataca primeiro, ou dá meia-volta, quebra a palavra; quem chega deixa parte da prata"""
    m = _p(E, pid).get('marca') or {}; nm = _nm(E, pid)
    if abre:
        if (m.get('sem_promessa') or 0) > _dia(E): _nada(f"{_nome(k)}: ele quebrou a última; ninguém o ouve até o Dia {m['sem_promessa']}")
        v = abre['v']; abre['ef'] += _paga_ao_abrir(E, pid, k, v, 'viagem'); v['promessa'] = dict(g=g, para=v['para'])
        for q in [pid] + (list(v['com']) if 'os seus' in n['vale_para'] else []): abre['ef'] += _poe_curso(E, q, dict(de=k, cansaco=n['cansaco_por_bloco'], saida=v['desde']))
        abre['L'].append(f"{nm} diz em voz alta aonde vai e por quê: enquanto não atacar primeiro nem der meia-volta, a estrada cansa menos" + (' a todos' if 'os seus' in n['vale_para'] else '') + ', e roubar romeiro dá azar. Na chegada, deixa parte da prata que leva.'); return
    if bando:
        import teste
        at = 'Carisma' if _est().doze(E) else 'Vontade'; assert n['teste'] == 'a fala dele'
        r = teste.rola(E, 'a promessa dita ao bando', at, T.cd(n['cd']), quem=pid); L.append(teste.diz(E, r)); q = f"{bando['n']} salteadores"
        L.append(f"{q} o param, ouvem a promessa e abrem o caminho: roubar romeiro dá azar." if r['passou'] else f"{q} o param, e a promessa não os comove."); return None if r['passou'] else bando
    if quebra: return [['pessoa', pid, 'cansaco', 'soma', QUEBROU], ['pessoa', pid, 'marca.sem_promessa', 'poe', _dia(E) + n['dias_perde']]] + [y for q in _vivos_com(E, pid) for y in _poe_curso(E, q, tira=(k,)) if _curso(E, q, k)]
    if fim:
        v, ef = fim; l = E['lugares'][v['para']]; tem = _p(E, pid)['moedas']; d = min(tem, max(DIZIMO[1], int(tem * DIZIMO[0]))); altar = l.get('santuario') is not None; t = ''
        pobre = min((q for q, p in E['gente'].items() if p.get('estado') == 'vivo' and p.get('lugar') == v['para'] and not _est().fora(E, q) and q not in _vivos_com(E, pid)), key=lambda q: (E['gente'][q]['moedas'], q), default=None)
        if d and (altar or pobre): ef += [['pessoa', pid, 'moedas', 'soma', -d], ['estoque', v['para'], 'prata', 'soma', d] if altar else ['pessoa', pobre, 'moedas', 'soma', d]]; t = f"A promessa está cumprida: {nm} deixa {d} de prata {'no altar' if altar else 'na mão de ' + _nm(E, pobre) + ', a pessoa mais pobre dali'}."
        mald = [z for z in _p(E, pid).get('maldicoes') or [] if z.get('passo', 1) > 1] if altar and n.get('maldicao_recua') else []
        if mald: z = max(mald, key=lambda z: z['passo']); ef.append(['maldicao', pid, z['id'], 'passo', max(1, z['passo'] - n['maldicao_recua'])]); t += f" A maldição recua um passo ({z['passo']} → {max(1, z['passo'] - n['maldicao_recua'])})."
        return t or f"A promessa está cumprida: {nm} chega sem nada para deixar."
    _so_ao_abrir(k, 'viagem.py ir DESTINO promessa')


def quebra_promessa(E, pid, v, como):
    """(viagem.atacar, volta) quebrou a palavra: (os efeitos, a frase). Tira a promessa do registro da viagem"""
    pr = v.pop('promessa', None); return (_promessa(E, pid, 'promessa_de_estrada', _num('promessa_de_estrada', pr['g']), quebra=True), f"{_nm(E, pid)} quebra a promessa ({como}): {QUEBROU} de cansaço, e ninguém ouve outra dele por {_num('promessa_de_estrada', pr['g'])['dias_perde']} dias.\n") if pr else ([], '')


def chega(E, pid, v, ef):
    """(viagem.chega) antes do evento da chegada: a promessa cumprida (ou não: chegou a outro lugar). O que a mesa lê"""
    pr = v.get('promessa')
    if not pr: return ''
    if v['para'] != pr['para']: e2, t = quebra_promessa(E, pid, v, 'chegou a outro lugar'); ef += e2; return t.strip()
    return _promessa(E, pid, 'promessa_de_estrada', _num('promessa_de_estrada', pr['g']), fim=(v, ef))


@faz('golpe_serra')
def _marcha(E, pid, k, n, abre=None, g=0, conta=None, **x):
    """a comitiva em fila, e ninguém pára: nem fome, nem sono, nem cansaço por uns dias; no fim (ou na chegada), o corpo de cada um cobra tudo de uma vez"""
    if conta: return [['pessoa', conta, m, 'soma', M.MED_MAX] for m in ('sono', 'cansaco')] if n['paga_depois'] else []      # (a virada) a conta: dorme-se um dia inteiro
    if not abre: _so_ao_abrir(k, 'viagem.py ir DESTINO marcha')
    v = abre['v']; abre['ef'] += _paga_ao_abrir(E, pid, k, v, 'viagem'); ate = _dia(E) + n['dias'] - 1
    menos = min(v['longe'] // 2, (n.get('dias_menos') or 0) * M.BLOCOS_DIA); v['longe'] -= menos
    for q in [pid] + list(v['com']): abre['ef'] += _poe_curso(E, q, dict(de=k, sem_fome=n['sem_fome'], sem_cansaco=n['sem_cansaco'], ate=ate, saida=v['desde'], paga=1))
    abre['L'].append(f"A MARCHA: até o fim do Dia {ate}, ou até chegar, ninguém sente fome, sono nem cansaço" + (f"; a estrada gasta {menos} blocos a menos" if menos else '') + '. Na virada seguinte o corpo cobra: cada um cai de sono e no limite das forças, e pede um dia inteiro de cama.')


def _na_estrada(E, pid, k):
    v = _viagem(E, pid)
    if not v: _nada(f"{_nome(k)}: é na estrada, numa viagem (`viagem.py ir DESTINO devagar` pára na saída e a cada bloco)")
    _livre_agora(E, pid, k); return v


def _daqui_a(E, i): b = E['relogio']['bloco'] + i; return dict(E, relogio=dict(E['relogio'], dia=_dia(E) + b // M.BLOCOS_DIA, bloco=b % M.BLOCOS_DIA))      # o mundo com o relógio adiantado: a sorte de um bloco é a do bloco, e quem o olha antes vê a mesma


def _espia(E, pid, n):
    """o acaso dos n blocos que vêm, olhado antes (o mesmo dado que o bloco usa quando chega): [(daqui a quantos blocos, o que é, o bloco, o encontro)]"""
    v = _viagem(E, pid); s = _saida(E, pid); out = []
    if v:
        import viagem
        for i in range(min(n, v['longe'] - v['feitos'])):
            enc = viagem._encontro(_daqui_a(E, i), pid, dict(v, feitos=v['feitos'] + i))
            if enc and (enc['tipo'] != 'bando' or enc['taxa']): out.append((i + 1, f"{enc['n']} salteadores (nível perto de {enc['nivel']})" if enc['tipo'] == 'bando' else _quantos_nome(enc['especie'], enc['n']), _agora(E) + i, enc))
    elif s:
        import caca
        for i in range(1, min(n, s['restam']) + 1):
            F = _daqui_a(E, i); rs = _est().sorte(F, f'caca|{pid}|acaso'); B = caca.bichos_de(E, s['ermo'])
            if rs.random() < acaso(F, pid, caca.acaso(F, s['ermo'], pid), s['ermo']):      # (variedade) pid
                esp = caca._sorteia(quem_vem(F, pid, {e: q * caca.K.indole(e)[0] for e, q in B.items()}), rs)
                if esp: q = caca._quantos(F, s['ermo'], esp, f'caca|{pid}|bando'); out.append((i, _quantos_nome(esp, q), _agora(E) + i, dict(especie=esp, n=q)))
    return out


def _quantos_nome(esp, n): e = _est().especie(esp); return f"{n} {e['nome'] if n == 1 else e.get('plural') or e['nome'] + 's'}"
def _daqui(i): return 'no bloco que vem' if i == 1 else f'daqui a {i} blocos'


@faz('trecho_na_frente')
def _bate(E, pid, k, n, **x):
    """vai à frente, sozinho, e volta para contar: vê o que o acaso guarda nos trechos seguintes, e o encontro cai neles; se der em briga, ele a abre à frente dos seus"""
    v = _viagem(E, pid); s = v or _no_mato(E, pid, k)
    if v: _na_estrada(E, pid, k)
    t = n['trechos']; ef = _paga(E, pid, k)
    _faz(E, pid, k, 'viagem' if v else 'cacar', ef + _poe_curso(E, pid, dict(de=k, encontro=n['encontro'], vantagem=n['vantagem'], fim=_agora(E) + t + (0 if v else 1), saida=unica.janela(E, pid, 'saida')), tira=(k,)), f"{_nm(E, pid)} vai à frente, sozinho, bater o caminho")
    V = _espia(E, pid, t); de = 'No trecho seguinte' if t == 1 else f'Nos {t} trechos seguintes'
    if not V: return f"{_nm(E, pid)} vai e volta: {de.lower()}, nada espera. (O acaso do bloco cai {_pct(-n['encontro'])} para quem foi à frente.)"
    return f"{_nm(E, pid)} vai e volta: " + '; '.join(f'{_daqui(i)}, {q}' for i, q, _, _ in V) + ('' if v else ' (se o rastro não o levar a outro bicho antes)') + '. ' + ('Quem segue chega com a vantagem: é o lado dele que abre. ' if n['vantagem'] else '') + 'Os seus ficam atrás dele na briga. Esperar um bloco muda o que passa: ' + ('`viagem.py acampa 1`.' if v else '`caca.py volta`, ou outro bloco.')


@faz('olhos_de_corvo')
def _corvo(E, pid, k, n, **x):
    """abre os olhos do corvo: vê os trechos que vêm; o que foi visto pode ser contornado (um dado, uma vez), ou esperado"""
    v = _na_estrada(E, pid, k); so = not v.get('com') or len(_vivos_com(E, pid)) == 1; ef = _paga(E, pid, k); v = dict(v); vis = dict(v.get('visto') or {})
    if so: v['longe'] += n['blocos']
    V = _espia(E, pid, n['trechos']); L = [f"{_nm(E, pid)} fecha os olhos e abre os do corvo" + (f": sozinho e cego do próprio corpo, o caminho leva {_bl(n['blocos'])} a mais." if so else ': alguém o guia pela mão.')]
    if V:
        import teste
        L.append('Lá de cima: ' + '; '.join(f'{_daqui(i)}, {q}' for i, q, _, _ in V) + '.'); r = teste.rola_cem(E, n['chance_de'], n['chance'], quem=pid); L.append(teste.diz(E, r))
        for _, _, t, _ in V: vis[str(t)] = 'contorna' if r['passou'] else 'vantagem' if n.get('vantagem') else 'viu'
        L.append('Há volta por fora: o grupo passa sem ser visto.' if r['passou'] else 'Não há volta por fora. ' + ('Quem segue chega vendo primeiro, e abre a luta. ' if n.get('vantagem') else '') + 'Esperar muda o que passa: `viagem.py acampa 1`.')
    else: L.append(f"Lá de cima, {_tr(n['trechos'])} de estrada vazia.")
    v['visto'] = vis; _faz(E, pid, k, 'viagem', ef + [['pessoa', pid, 'marca.viagem', 'poe', v]], f"{_nm(E, pid)} olha a estrada pelos olhos de um corvo"); return '\n'.join(L)


def _bl(n): return _est().tantos(n, 'bloco')
def _tr(n): return _est().tantos(n, 'trecho')


@faz('vereda_da_corca')
def _vereda(E, pid, k, n, **x):
    """o caminho que só a corça usa: a estrada que falta encurta, e quase ninguém anda por ali"""
    v = _na_estrada(E, pid, k); l = E['lugares'][v['estrada']]; r = v['longe'] - v['feitos']; g = len(_vivos_com(E, pid))
    if l.get('passa') not in E['lugares']: _nada(f"{_nome(k)}: {l['nome']} não corre junto de mato nenhum")
    if g > n['pessoas']: _nada(f"{_nome(k)}: por ali passam {n['pessoas']}, e o grupo tem {g}")
    m = min(r - 1, max(1, math.ceil(r * n['encurta'])))
    if m < 1: _nada(f"{_nome(k)}: falta só {_bl(r)}, e não há o que encurtar")
    v = dict(v, longe=v['longe'] - m); _faz(E, pid, k, 'viagem', _paga(E, pid, k) + _poe_curso(E, pid, dict(de=k, encontro=n['encontro'], saida=v['desde'])) + [['pessoa', pid, 'marca.viagem', 'poe', v]], f"{_nm(E, pid)} acha a vereda da corça")
    return f"O mato mostra a vereda: {_bl(m)} a menos de estrada (restam {r - m}), e até a chegada o acaso do caminho cai {_pct(-n['encontro'])}."


@faz('sarou_no_caminho')
def _cuida(E, pid, k, n, alvo=None, **x):
    """colhe na beira, amassa no passo: o dia de estrada (ou de ermo) vale de repouso para a ferida de quem ele trata, sem remédio nem bloco"""
    import corpo
    if not _no_ermo(E, pid): _nada(f"{_nome(k)}: é na estrada ou no ermo, andando; em casa a ferida pede repouso e a cura")
    _livre_agora(E, pid, k); Q = list(dict.fromkeys(z for z in (alvo or '').split(',') if z)) or _nada(f"{_nome(k)}: diga quem (`cuida=QUEM`)")
    if len(Q) > n['pessoas']: _nada(f"{_nome(k)}: dá para {_est().tantos(n['pessoas'], 'pessoa')} por dia, e são {len(Q)}")
    for q in Q:
        if q not in _vivos_com(E, pid): _nada(f"{_nome(k)}: {_nm(E, q)} não anda com {_nm(E, pid)}")
        if not _p(E, q).get('feridas'): _nada(f"{_nome(k)}: {_nm(E, q)} não tem ferida aberta")
        if corpo.passo_maldicao(_p(E, q)) >= M.MALDICAO_SEM_SARAR: _nada(f"{_nome(k)}: a maldição de {_nm(E, q)} não deixa a ferida sarar")
    antes = {q: len(_p(E, q)['feridas']) for q in Q}; _faz(E, pid, k, 'viagem' if _viagem(E, pid) else 'cacar', _paga(E, pid, k) + [y for q in Q for y in corpo._repouso(_p(E, q), q, n['repouso_dias'])], f"{_nm(E, pid)} trata {' e '.join(_nm(E, q) for q in Q)} andando")
    return 'Colhe na beira e amassa no passo: ' + '; '.join(f"{_nm(E, q)} ganha {_vezes(n['repouso_dias'])} dia de repouso nas feridas" + (' (uma sarou)' if len(_p(E, q)['feridas']) < antes[q] else '') for q in Q) + '. O dia não se perdeu para elas.'


@faz('chao_calado')
def _calado(E, pid, k, n, com=None, alvo=None, quebra=None, **x):
    """pede ao chão que não conte: até o fim do dia o grupo inteiro passa mais calado; a primeira luta acaba com ele"""
    onde = _no_ermo(E, pid) or (_est().descida(E, pid) or {}).get('masmorra')
    if not onde: _nada(f"{_nome(k)}: é fora de casa (na estrada, no ermo ou lá embaixo)")
    _livre_agora(E, pid, k); g = _vivos_com(E, pid) if _no_ermo(E, pid) else [pid] + [c for c in _est().descida(E, pid).get('com') or [] if _p(E, c).get('estado') == 'vivo']
    if len(g) > n['pessoas']: _nada(f"{_nome(k)}: cobre {n['pessoas']}, e o grupo tem {len(g)}: o passo de um só já conta tudo")
    _faz(E, pid, k, 'viagem' if _viagem(E, pid) else 'cacar' if _saida(E, pid) else 'masmorra', _paga(E, pid, k) + [y for q in g for y in _poe_curso(E, q, dict(de=k, encontro=n['encontro'], escondido=n['escondido'], ate=_dia(E)), tira=(k,))], f"{_nm(E, pid)} pede silêncio ao chão")
    return f"A folha seca não estala: até o fim do dia, ou até a primeira luta, " + (f"o acaso do caminho cai {_pct(-n['encontro'])} e " if _no_ermo(E, pid) else '') + f"o grupo tem {_mais(n['escondido'])} no andar escondido."


def acabou_o_silencio(E, pid):
    """(o lado que abre a luta) falou-se e correu-se: o Chão Calado acaba para todos"""
    C = [q for q in E['gente'] if (q == pid or _est().onde(E, q) == _est().onde(E, pid)) and _p(E, q).get('estado') == 'vivo' and _curso(E, q, 'chao_calado')]
    if C: _est().aplica(E, 'virada', [y for q in C for y in _poe_curso(E, q, tira=('chao_calado',))], onde=_aqui(E, pid), quem=C, texto='a luta quebra o silêncio do chão')


def escondido(E, p):
    """(manha.mais_barulhento) o que as ativas dão ao andar escondido (a maior), e a peça forrada que não canta"""
    q = _id(E, p); return max((e['escondido'] for e in _curso(E, q) if e.get('escondido', 0) > 0), default=0) + sum(e['escondido'] for e in _curso(E, q) if e.get('escondido', 0) < 0)


@faz('manto_para_tres')
def _manto(E, pid, k, n, quem=(), noite=None, **x):
    """abre o manto, e cabe mais um: para quem está debaixo dele o chão vale por cama, e a noite no ermo conta de repouso às feridas; ele, na beirada, dorme metade"""
    import corpo
    if noite: return [y for q in noite if _p(E, q).get('feridas') and corpo.passo_maldicao(_p(E, q)) < M.MALDICAO_SEM_SARAR for y in corpo._repouso(_p(E, q), q, n['repouso_ermo'])]
    if E['relogio']['bloco'] not in M.ESCUROS: _nada(f"{_nome(k)} é da noite: espere escurecer")
    Q = [q for q in dict.fromkeys(quem) if q != pid]
    if not Q: _nada(f"{_nome(k)}: diga quem dorme debaixo dele (`manto=ID,ID`)")
    if len(Q) > n['pessoas']: _nada(f"{_nome(k)}: cobre {n['pessoas']} além dele, e são {len(Q)}")
    for q in Q:
        if q not in _vivos_com(E, pid): _nada(f"{_nome(k)}: {_nm(E, q)} não está com {_nm(E, pid)}")
    fim = _agora(E) + (M.BLOCOS_DIA - E['relogio']['bloco'] + 1 if E['relogio']['bloco'] else 1) + 1
    _faz(E, pid, k, 'viagem', _paga(E, pid, k) + _poe_curso(E, pid, dict(de=k, beirada=1, encontro=n.get('encontro') or 0, fim=fim), tira=(k,)) + [y for q in Q for y in _poe_curso(E, q, dict(de=k, cama=1, fim=fim), tira=(k,))], f"{_nm(E, pid)} abre o manto sobre {' e '.join(_nm(E, q) for q in Q)}")
    return Q


def manto(E, pid, quem): x = _tem(E, pid, 'manto_para_tres') or _nada(unica.pode(E, pid, 'manto_para_tres')); return _manto(E, pid, 'manto_para_tres', x[2], quem=quem)      # (viagem.acampa) quem dorme debaixo dele
def manheceu(E, pid, Q): x = _tem(E, pid, 'manto_para_tres'); return _manto(E, pid, 'manto_para_tres', x[2], noite=[q for q in Q if q in E['gente'] and _p(E, q).get('estado') == 'vivo'])


@faz('come_do_chao')
def _raizes(E, pid, k, n, com=None, **x):
    """cava, prova na ponta da língua e reparte: quem come não sente fome no dia. Um dado só diz se uma raiz era a outra"""
    onde = _no_ermo(E, pid)
    if not onde: _nada(f"{_nome(k)}: é no ermo ou na estrada")
    _livre_agora(E, pid, k); Q = list(dict.fromkeys([pid] + [z for z in (com or '').split(',') if z])) if com is not None else _vivos_com(E, pid)[:n['pessoas']]
    if len(Q) > n['pessoas']: _nada(f"{_nome(k)}: dá para {n['pessoas']}, com ele, e são {len(Q)}")
    for q in Q:
        if q not in _vivos_com(E, pid): _nada(f"{_nome(k)}: {_nm(E, q)} não está com {_nm(E, pid)}")
    ma = _est().sorte(E, f'raizes|{pid}').random() < n['chance']; assert 'enjoa' in n['chance_de']; import tabelas_magia_mundo as W
    ef = _paga(E, pid, k) + [y for q in Q for y in _poe_curso(E, q, dict(de=k, sem_fome=n['sem_fome'], ate=_dia(E)), tira=(k,))] + ([['pessoa', q, 'marca.enjoo', 'poe', dict(ate=_agora(E) + W.ENJOO_DURA)] for q in Q] if ma else [])
    _faz(E, pid, k, 'comer', ef, f"{_nm(E, pid)} cava raízes e reparte"); return f"{' e '.join(_nm(E, q) for q in Q)} {'comem' if len(Q) > 1 else 'come'} do chão: a fome não sobe até o fim do dia." + (' UMA DAS RAÍZES ERA A OUTRA: quem comeu enjoa (−2 em tudo por um tempo).' if ma else '')


# ================================================================ LÁ EMBAIXO (masmorra.py) ================================================================
def _descida_dele(E, pid, k):
    """a descida que ele comanda, parada: (uma cópia do registro)"""
    d = _est().descida(E, pid)
    if not d or (_p(E, pid).get('marca') or {}).get('masmorra', {}).get('de'): _nada(f"{_nome(k)}: é numa descida que ele comanda (`masmorra.py descer`)")
    if d.get('fase') not in ('anda', 'armadilha'): _nada(f"{_nome(k)}: há algo à frente; resolva antes")
    return copy.deepcopy(d)


@faz('golpe_ruina')
def _fio_da_volta(E, pid, k, n, volta=None, **x):
    """amarra o fio na entrada: o caminho de volta custa menos lances e o escuro não o dobra; a mesa diz a saída"""
    import masmorra
    if volta is not None: return n['lances_vezes'] if not volta else 1
    d = _descida_dele(E, pid, k)
    if d['sala'] != _est().boca(E, d): _nada(f"{_nome(k)}: amarra-se na entrada, antes de descer")      # (variedade)
    if d.get('fio') is not None: _nada(f"{_nome(k)}: o fio já está amarrado")
    d['fio'] = _gv(E, pid, k, _tem(E, pid, k)[1]); d['lances'] = d.get('lances', 0) + 1; masmorra._marca(E, pid, d, f"{_nm(E, pid)} amarra um fio na entrada", mais=_paga(E, pid, k)); L = []; assert n['saida_no_mapa']
    R = masmorra._fecha_blocos(E, pid, L); return '\n'.join(L + [f"O fio está preso na entrada: a volta por ele custa {'nenhum lance, se ninguém está à vista' if not n['lances_vezes'] else 'metade dos lances'}, e o escuro não a dobra."] + ([R['texto']] if R else []))


def lances_da_volta(E, d, i, custo):
    """(masmorra.voltar) os lances da sala nº i do caminho de volta: com o fio, a parte dele (e no escuro também, sem o dobro). None: sem fio, a conta de sempre"""
    import masmorra
    if d.get('fio') is None: return None
    z = _fio_da_volta(E, None, 'golpe_ruina', _num('golpe_ruina', d['fio']), volta=False); return int((i + 1) * custo * z) - int(i * custo * z)


def saida_diz(E, pid, d):
    """(masmorra.ver) a saída no mapa de quem amarrou o fio"""
    import masmorra
    if d.get('fio') is None: return ''
    r = masmorra._rota(E, pid, d); return 'O fio diz a saída: ' + ('é aqui.' if r == [] else f"{_est().tantos(len(r), 'sala')} ({' → '.join(E['lugares'][s]['nome'] for s in r)})." if r else 'uma porta trancada o prende no meio do caminho.')


@faz('porta_minha')
def _porta(E, pid, k, n, entra=None, sai=None, **x):
    """risca o batente antes de sair: na volta desce direto àquela sala; o que mora embaixo aprende o caminho também"""
    import masmorra
    m = dict((_p(E, pid).get('marca') or {}).get('portas') or {})
    if sai: return bool(n.get('sai_por_ela')) and sai['sala'] in (m.get(sai['masmorra']) or []) and 1 + len([c for c in sai.get('com') or [] if _p(E, c).get('estado') == 'vivo']) <= n['grupo']
    if entra:
        mid, g, sala = entra; S = [s for s in m.get(mid) or [] if s in E['lugares']] or _nada(f"{_nome(k)}: ele não riscou porta nenhuma ali (lá embaixo: `masmorra.py marca`)")
        if g > n['grupo']: _nada(f"{_nome(k)}: por ela passam {n['grupo']}, e o grupo tem {g}")
        if sala and sala not in S: _nada(f"{_nome(k)}: ele não riscou \"{sala}\" (as riscadas: {', '.join(S)})")
        if not sala and len(S) > 1: _nada(f"{_nome(k)}: diga qual (`porta=SALA`): {', '.join(S)}")
        return sala or S[0], _vagueia(E, mid, n['perigo'])
    d = _descida_dele(E, pid, k); mid = d['masmorra']; S = list(m.get(mid) or [])
    if d['sala'] in (E['lugares'][mid].get('entrada'), _est().boca(E, d)) or d['sala'] in S: _nada(f"{_nome(k)}: {E['lugares'][d['sala']]['nome']} não se risca" + (' de novo' if d['sala'] in S else ' (é a entrada)'))      # (variedade) boca
    cheio = len(S) >= n['pecas']; ef = _paga_no_lugar(E, pid, k, mid) if cheio else _paga(E, pid, k, alvo=mid)      # o risco novo apaga o mais velho
    m[mid] = S[1 if cheio else 0:] + [d['sala']]; ef += [['pessoa', pid, 'marca.portas', 'poe', m]] + _vagueia(E, mid, n['perigo'])
    masmorra._marca(E, pid, d, f"{_nm(E, pid)} risca o batente {_est().de(E, d['sala'])}", mais=ef)
    return f"O batente está riscado: da próxima vez, `masmorra.py descer {mid} porta` leva direto para {E['lugares'][d['sala']]['nome']}" + (', e por ela se sai' if n.get('sai_por_ela') else '') + f" (passam {'todos' if n['grupo'] > 50 else n['grupo']}). O que mora embaixo também aprendeu o caminho."


def desce_pela_porta(E, pid, mid, g, sala): x = _tem(E, pid, 'porta_minha') or _nada(unica.pode(E, pid, 'porta_minha')); return _porta(E, pid, 'porta_minha', x[2], entra=(mid, g, sala))      # (masmorra.descer)
def sai_pela_porta(E, pid, d): x = _tem(E, pid, 'porta_minha'); return bool(x and _porta(E, pid, 'porta_minha', x[2], sai=d))      # (masmorra.sair)


def _vagueia(E, mid, q):
    """mais q dos que vagueiam: dos que já vagueiam ou moram ali (não nasce espécie nova; masmorra vazia não ganha ninguém)"""
    import masmorra
    V = {e: z for e, z in masmorra._num(E['lugares'][mid].get('vagantes')).items() if z >= 1 and _est().especie(e)}; V = V or {e: 1 for s in masmorra.salas(E, mid) for e, z in masmorra.bichos_de(E, s).items() if z > 0 and not (_est().especie(e) or {}).get('chefe')}
    return [['lugar', mid, f'vagantes.{max(sorted(V), key=V.get)}', 'soma', q]] if V and q else []


def _paga_no_lugar(E, pid, k, alvo):
    """o preço e o limite de um ato que, no mesmo evento, solta antes a vaga do mais velho (a conta é feita como se ela já estivesse solta)"""
    m = _p(E, pid)['marca']['unicas']; c = f'{k}@{alvo}'; ant = m[c]; m[c] = [ant[0], ant[1] - 1]
    try: return unica.solta(E, pid, k, alvo) + _paga(E, pid, k, alvo=alvo)
    finally: m[c] = ant


@faz('correia_cintura')
def _amarra(E, pid, k, n, com=None, alvo=None, palavra=None, cai=None, **x):
    """a correia na cintura de cada um: quem cai no fosso fica pendurado, e não no fundo; amarrado, o grupo anda pior escondido"""
    import masmorra
    if cai is not None:                                     # (masmorra._dispara) q caiu: quem segura, o que resta do dano, os efeitos
        q, d = cai; c = d['correia']; seg = next((z for z in c['ids'] if z != q and _p(E, z).get('estado') == 'vivo'), None)
        return (seg, n['queda_dano'], _gasta(E, pid, k)) if q in c['ids'] and seg and not unica.pode(E, pid, k) else None
    d = _descida_dele(E, pid, k)
    if palavra == 'desamarra':
        if not d.get('correia'): _nada(f"{_nome(k)}: ninguém está amarrado")
        ids = d.pop('correia')['ids']; masmorra._marca(E, pid, d, 'o grupo se desamarra', mais=[y for q in ids if q in E['gente'] for y in _poe_curso(E, q, tira=(k,))]); return 'A correia sai da cintura: cada um anda por si.'
    g = [pid] + [c for c in d.get('com') or [] if _p(E, c).get('estado') == 'vivo']; Q = list(dict.fromkeys([pid] + [z for z in (com or '').split(',') if z])) if com else g[:n['pessoas']]
    if len(Q) < 2: _nada(f"{_nome(k)}: é preciso mais um para segurar")
    if len(Q) > n['pessoas']: _nada(f"{_nome(k)}: a correia dá para {n['pessoas']}, e são {len(Q)}")
    for q in Q:
        if q not in g: _nada(f"{_nome(k)}: {_nm(E, q)} não está no grupo")
    d['correia'] = dict(ids=Q, de=pid, g=_gv(E, pid, k, _tem(E, pid, k)[1])); masmorra._marca(E, pid, d, f"{_nm(E, pid)} passa a correia na cintura de {' e '.join(_nm(E, q) for q in Q)}", mais=[y for q in Q for y in _poe_curso(E, q, dict(de=k, escondido=n['escondido'], saida=unica.janela(E, pid, 'saida')), tira=(k,))])
    return f"Amarrados: {', '.join(_nm(E, q) for q in Q)}. Quem cair no fosso fica pendurado e leva {_pct(n['queda_dano'])} da queda" + (f"; amarrado, o grupo anda pior escondido ({_mais(n['escondido'])})" if n['escondido'] else '') + '. `masmorra.py desamarra` solta.'


def segura(E, pid, q, dano, linhas, ef):
    """(masmorra._dispara, no fosso) alguém amarrado caiu: o dano que sobra. O preço (1 de cansaço em quem segura) e o uso do dia entram no evento da armadilha"""
    d = _est().descida(E, pid) or {}; c = d.get('correia'); x = _tem(E, c['de'], 'correia_cintura') if c and c.get('de') in E['gente'] else None
    r = _amarra(E, c['de'], 'correia_cintura', x[2], cai=(q, d)) if x and dano > 0 else None
    if not r: return dano
    for y in r[2]: ef.append([y[0], r[0] if y[2] == 'cansaco' else y[1]] + list(y[2:]))
    linhas.append(f"{_nm(E, r[0])} finca o pé e segura a correia: {_nm(E, q)} fica pendurado."); return int(dano * r[1])


# ================================================================ AS ORDENS (cada uma no script do domínio dela) ================================================================
# {script: {a palavra: (a habilidade, o uso)}}. O script chama `ordem`, que confere quem a tem (e recusa antes de qualquer dado) e entrega à função dela o que se disse, por nome.
ORDENS = dict(
    oficio=dict(martelada=('ultima_martelada', 'OBRA [parte=tecnica]'), avesso=('avesso', 'OBRA [parte=P]'), cinza=('brasa_na_cinza', 'OBRA parte=P'), brasa=('brasa_na_cinza', 'OBRA parte=P'), sede=('ferro_com_sede', 'OBRA [parte=P]'),
                atica=('fogo_do_vizinho', 'OBRA'), acende=('primeiro_fole', ''), pedra=('pedra_do_rio', 'ITEM'), forrar=('pele_por_dentro', 'ITEM'), empena=('pena_coruja', ''), assenta=('fio_assentado', 'ITEM'),
                enterra=('ferro_enterrado', 'ITEM[,ITEM]'), ferve=('couro_fervido', 'ITEM contra=fogo|veneno|feitiço [em=FRASCO]'), derrete=('volta_ao_fogo', 'ITEM'), hoste=('oficina_tres', 'consertar|fazer [ARMA]')),
    encanto=dict(arranca=('runa_arrancada', 'DE=PEÇA PARA=PEÇA'), verniz=('verniz_de_runa', 'ITEM FEITIÇO'), brota=('runa_que_pega', 'ITEM FEITIÇO'), penhora=('nome_penhorado', 'OBRA'), retoca=('tinta_de_raiz', 'ITEM')),
    alquimia=dict(gota=('gota_forte', 'POÇÃO CATEGORIA'), ferve=('segunda_fervura', 'OBRA'), unge=('oleo_do_altar', 'ITEM')),
    caca=dict(vento=('vento_na_cara', 'larga|espera|colado'), palmo=('palmo_a_mais', ''), chao=('chao_nao_mente', ''), cata=('ficou_no_chao', ''), raizes=('come_do_chao', '[com=ID,ID]'), bate=('trecho_na_frente', ''), cuida=('sarou_no_caminho', 'QUEM[,QUEM]'), calado=('chao_calado', ''), olha=('laco_firme', ''),
              veste=('cheiro_do_bando', 'ESPÉCIE'), pede_pele=('pele_pedida', ''), isca=('isca_no_frasco', 'BICHO'), sinal=('sinal_na_pegada', 'BICHO'), agradece=('caca_agradecida', ''), coracao=('coracao_cru', ''), planta=('semente_guardada', 'MATÉRIA'),
              colhe=('semente_guardada', ''), arranca=('raiz_que_grita', ''), toco=('troca_no_toco', 'MATÉRIA por=MATÉRIA'), marca=('marca_ser', 'SER')),
    viagem=dict(bate=('trecho_na_frente', ''), corvo=('olhos_de_corvo', ''), vereda=('vereda_da_corca', ''), calado=('chao_calado', ''), cuida=('sarou_no_caminho', 'QUEM[,QUEM]'), cata=('ficou_no_chao', ''), raizes=('come_do_chao', '[com=ID,ID]'), chao=('chao_nao_mente', ''),
                vento=('vento_na_cara', 'larga|espera|colado')),
    masmorra=dict(fio=('golpe_ruina', ''), marca=('porta_minha', ''), amarra=('correia_cintura', '[com=ID,ID]'), desamarra=('correia_cintura', ''), calado=('chao_calado', ''), chao=('chao_nao_mente', '')))
ORDENS_OFICIO = tuple(ORDENS['oficio'])
DITO = {}                                                    # o que se disse a mais na linha do comando (inicio=...): lido pelas que deixam escolher a distância


def ordem(E, pid, script, pos, op):
    """a ordem de uma única, no script do domínio dela: quem não a tem lê por quê, antes de qualquer dado ou preço"""
    k, uso = ORDENS[script][U.sem_acento(pos[0])]; x = _tem(E, pid, k)
    if not x: _nada(unica.pode(E, pid, k) or f'{_nome(k)}: não é dele')
    if 'ITEM' in uso.split('[')[0] + uso[:4] and len(pos) < 2 and '=' not in uso.split(' ')[0] or uso.startswith('OBRA') and len(pos) < 2 and k == 'fogo_do_vizinho': _nada(f"{_nome(k)}: `python3 {script}.py {pos[0]} {uso}`")
    kw = {U.sem_acento(a).lower(): b for a, b in op.items() if a != 'quem'}; f = unica.feita(k, 'fora'); so = __import__('sombra'); so.das_unicas(script, pos[0], f, pos[1 if 'alvo' not in so._le(f) else 2:], 'resto', kw, f'{pos[0]} {uso}'.strip()); kw.setdefault('alvo', pos[1] if len(pos) > 1 else None)
    if k == 'brasa_na_cinza': kw['como'] = U.sem_acento(pos[0])
    return unica.feita(k, 'fora')(E, pid, x[0]['chave'], x[2], palavra=U.sem_acento(pos[0]), resto=pos[2:], **kw)


def _com_ele(E, pid, q): return q == pid or (_p(E, q).get('estado') == 'vivo' and _est().onde(E, q) == _est().onde(E, pid) and q in E['gente'])      # está no mesmo chão que ele
def _aqui(E, pid): return _est().onde(E, pid)
def _nm(E, q): return _p(E, q).get('nome', q)
def _bem(b): return _est().nome_bem(b)
def _lista(d): return ', '.join(f'{q} de {_bem(b)}' for b, q in d.items())


def _da_mao(E, pid, iid, k):
    """a peça, conferida: existe, tem dono, e o dono está com ele"""
    it = E['itens']['itens'].get(iid) or _nada(f'{_nome(k)}: diga a peça (o id dela no Livro de Itens); não há "{iid}"')
    if not it.get('dono') or not _com_ele(E, pid, it['dono']): _nada(f"{_nome(k)}: {it['nome']} não está na mão de ninguém que esteja com {_nm(E, pid)}")
    return it


def _quem_anda(E, pid):
    """quem anda com ele agora, fora de casa (a saída ou a viagem que ele comanda)"""
    m = _p(E, pid).get('marca') or {}; return [c for x in ('caca', 'viagem') if isinstance(m.get(x), dict) for c in m[x].get('com') or [] if _p(E, c).get('estado') == 'vivo']


def _livre_agora(E, pid, k):
    """não há bicho, bando nem luta à frente dele"""
    _est().sem_luta(E); m = _p(E, pid).get('marca') or {}
    if any(isinstance(m.get(x), dict) and m[x].get('fase') in ('encontro', 'luta') for x in ('caca', 'viagem')): _nada(f"{_nome(k)}: há algo à frente dele; resolva antes")


def _paga(E, pid, k, **ctx):
    """os efeitos do preço e do limite (ou a recusa, antes de tudo); na Plena, a Mana que falta pode sair do corpo (_mana)"""
    sem, ef = _mana(E, pid, (_tem(E, pid, k) or (0, 0, {}))[2], k); ctx = dict(ctx, sem=tuple(ctx.get('sem') or ()) + tuple(sem)); m = unica.pode(E, pid, k, **ctx)
    if m: _nada(m)
    return ef + _gasta(E, pid, k, **ctx)


def _faz(E, pid, k, evento, ef, texto, blocos=0, esforco='leve', dorme=None):
    """o ato da única: um evento só; com blocos, o do primeiro bloco (o tempo passa para ele e para quem anda com ele)"""
    if blocos:
        import ato
        n, pq = ato.passa(E, pid, int(blocos), evento, esforco=esforco, mais=lambda i: ef if i == 0 else [], texto=texto, com=_quem_anda(E, pid), para=False, dorme=dorme)
        if not n: _nada(pq or 'o corpo não deixou')
    else: _est().aplica(E, evento, ef, onde=_aqui(E, pid), quem=[pid], texto=texto)


def _perigo(E, pid, mais=0.0):
    """o acaso do bloco que ele passou parado, ou do barulho que fez: na saída e na estrada, a chance do encontro do lugar vezes (1 + mais); na masmorra, 1 de alarme. O que a mesa lê ('' se nada veio)"""
    m = _p(E, pid).get('marca') or {}; s = m.get('caca'); v = m.get('viagem')
    if isinstance(s, dict) and not s.get('de') and s.get('fase') == 'procura':
        import caca
        rs = _est().sorte(E, f'caca|{pid}|unica|{(s.get("cavou") or [0])[0]}'); B = caca.bichos_de(E, s['ermo'])      # (a sorte desta parada não é a do bloco: cada uma tem o dado dela)
        if rs.random() < acaso(E, pid, caca.acaso(E, s['ermo'], pid) * (1 + mais), s['ermo']):      # (variedade) pid
            esp = caca._sorteia(quem_vem(E, pid, {e: q * caca.K.indole(e)[0] for e, q in B.items()}), rs)
            if esp: return '\n' + caca._encontro(E, pid, dict(especie=esp, n=caca._quantos(E, s['ermo'], esp, f'caca|{pid}|bando'), viu='bicho', margem=0, escuro=E['relogio']['bloco'] in M.ESCUROS), [])['texto']
    elif isinstance(v, dict) and not v.get('de') and v.get('fase') == 'anda':
        import viagem
        enc = viagem._encontro(E, pid, dict(v, feitos=v['feitos'] + 200 + _agora(E) % 50, visto={}), 1 + mais); enc = viagem.encontro_var(E, pid, v, enc)      # (variedade) encontro_var
        if enc: v2 = dict(v, fase='encontro', encontro=enc); viagem._marca(E, pid, v2, f"{viagem._diz_enc(E, enc)} {_est().em(E, v['estrada'])}"); return '\n' + viagem.le(E, pid)
    elif _est().descida(E, pid):
        import masmorra
        d = _est().descida(E, pid); ef = masmorra._alarme_ef(E, d['masmorra'], 1)
        if ef: _est().aplica(E, 'masmorra', ef, onde=_aqui(E, pid), quem=[pid], texto='o barulho sobe pela pedra'); return ' O barulho sobe o alarme (+1).'
    return ''


# ---------- na bancada, na estrada e na oficina de ninguém ----------
def _conserto_de(E, pid, it, pontos, tem):
    """(os pontos que a matéria da carga paga, os efeitos do conserto de uma peça): a matéria pela conta de sempre (O.CONSERTO_MATERIA); tem: {bem: o que sobra na carga}, que esta conta gasta"""
    import oficio
    b = oficio._materia_conserto(it); q = min(pontos, oficio.falta_solta(E, it)); q = min(q, tem.get(b, 0) * O.CONSERTO_MATERIA) if b else 0      # (variedade) falta_solta
    if q <= 0: return 0, [], b
    un = math.ceil(q / O.CONSERTO_MATERIA); tem[b] = tem.get(b, 0) - un; return q, [['item', it['id'], 'dur', 'soma', int(q)], ['pessoa', pid, 'carga.' + b, 'soma', -un]], b


@faz('pedra_do_rio')
def _pedra(E, pid, k, n, alvo=None, **x):
    """conserta sem forja: uma pedra chata, a frio, onde quer que ele esteja"""
    import oficio
    _livre_agora(E, pid, k); it = _da_mao(E, pid, alvo, k)
    if not n['sem_oficina'] or it['tipo'] not in oficio.FORJA or oficio.oficio_de(it) != 'forja': _nada(f"{_nome(k)}: {it['nome']} não é peça de metal")
    if it['cat'] >= n['categoria_teto']: _nada(f"{_nome(k)}: neste degrau, até a peça {oficio.FEM[n['categoria_teto'] - 1]}")
    if it['dur'][0] >= it['dur'][1]: _nada(f"{it['nome']} não precisa de conserto")
    q, ef, b = _conserto_de(E, pid, it, n['conserto_por_bloco'], dict(_p(E, pid).get('carga') or {}))
    if not oficio.falta_solta(E, it): _nao_conserta(E, pid, it)      # (variedade) já nos três quartos
    if not q: _nada(f"{_nome(k)}: pede 1 de {_bem(b) if b else 'matéria'} na carga")
    _nao_conserta(E, pid, it, q)      # (variedade)
    _faz(E, pid, k, 'consertar', _paga(E, pid, k) + ef, f"{_nm(E, pid)} bate {it['nome']} numa pedra do rio", n['blocos'], 'pesado')
    _conserta(E, pid, (alvo, q))      # (variedade)
    d = E['itens']['itens'][alvo]['dur']; return f"{_nm(E, pid)} acha uma pedra chata e bate a frio: {it['nome']} volta {q} pontos ({d[0]}/{d[1]}{_para_ai(E, pid, E['itens']['itens'][alvo])}), com 1 bloco e 1 de {_bem(b)}. O malho se ouve de longe." + _perigo(E, pid, n['encontro'])


def junto(E, pid, ids, fora=(), fregues=False):
    """(DOIS FERROS NO FOGO: oficio.consertar, continua e jornal com junto=ITEM,ITEM) (os efeitos de cada bloco, o que a mesa lê no fim)"""
    k = 'dois_ferros'; x = _tem(E, pid, k)
    if not x: _nada(unica.pode(E, pid, k) or _nome(k))
    return _dois_ferros(E, pid, x[0]['chave'], x[2], ids=[i for i in str(ids).split(',') if i], fora=fora, fregues=fregues)


@faz('dois_ferros')
def _dois_ferros(E, pid, k, n, ids=None, fora=(), fregues=False, **x):
    """enquanto um ferro esquenta, bate no outro: cada bloco de bancada devolve pontos a mais uma peça (ou duas, ou três)"""
    import oficio, gente
    if not ids: _nada(f"{_nome(k)} vai com o bloco de bancada: `python3 oficio.py consertar ITEM junto=ITEM,ITEM` (ou `continua OBRA junto=...`, `jornal N junto=...`)")
    seus = [pid] + gente.companheiros(E, pid)
    if len(ids) > n['pecas']: _nada(f"{_nome(k)}: neste degrau, {_est().tantos(n['pecas'], 'peça', 'peças')} a mais")
    for i in ids:
        it = _da_mao(E, pid, i, k)
        if i in fora or it['tipo'] not in oficio.FORJA or oficio.oficio_de(it) != 'forja': _nada(f"{_nome(k)}: {it['nome']} não serve (peça de metal, e outra que não a do conserto)")
        if it['cat'] >= n['categoria_teto']: _nada(f"{_nome(k)}: neste degrau, até a peça {oficio.FEM[n['categoria_teto'] - 1]} ({it['nome']})")
        if it['dono'] not in seus and not fregues: _nada(f"{_nome(k)}: {it['nome']} é de freguês: só no jornal, e a paga é a do jornal")
        if it['dur'][0] < it['dur'][1]: _nao_conserta(E, pid, it)      # (variedade)
    m = unica.pode(E, pid, k)
    if m: _nada(m)
    pb = max(n['conserto_por_bloco'], min(O.CONSERTO_BLOCO, oficio.conserto_bloco(E, pid))); feito = {}; usa = _gasta(E, pid, k, sem=('cansaco',))
    def por_bloco(i):
        tem = dict(_p(E, pid).get('carga') or {}); ef = []; resto = {}
        for j in ids:
            it = E['itens']['itens'].get(j)
            if not it: continue
            q, e, b = _conserto_de(E, pid, it, pb, tem)
            if q: ef += e; feito[j] = feito.get(j, 0) + q
        return ef + ([['pessoa', pid, 'cansaco', 'soma', n['cansaco']]] if ef else []) + (usa if i == 0 else [])
    return por_bloco, lambda: _conserta(E, pid, *feito.items()) or (f"; {_nome(k)}: " + ', '.join(f"{E['itens']['itens'][j]['nome']} +{q} ({E['itens']['itens'][j]['dur'][0]}/{E['itens']['itens'][j]['dur'][1]}{_para_ai(E, pid, E['itens']['itens'][j])})" for j, q in feito.items())) if feito else ''      # (variedade)


@faz('pele_por_dentro')
def _forra(E, pid, k, n, alvo=None, **x):
    """forra o ferro com pelo: a armadura pára de cantar no passo, até apagar a pena dela"""
    it = _da_mao(E, pid, alvo, k); _livre_agora(E, pid, k); import tabelas_manha as TM; bl = n['blocos']
    if it['tipo'] != 'armadura' or not TM.ESCONDIDO_ARMADURA.get(it.get('material')): _nada(f"{_nome(k)}: {it['nome']} já é calada (é da malha e da placa)")
    if k in (it.get('unicas') or {}): _nada(f"{it['nome']} já está forrada, até o Dia {it['unicas'][k]['ate']}")
    if len([1 for y in E['itens']['itens'].values() if (y.get('unicas') or {}).get(k, {}).get('de') == pid]) >= n['pecas']: _nada(f"{_nome(k)}: já há {n['pecas']} forradas")
    _faz(E, pid, k, 'ajustar', _paga(E, pid, k) + [['item', alvo, 'unica.' + k, 'poe', dict(escondido=n['escondido'], ate=_dia(E) + n['dias'], de=pid)]], f"{_nm(E, pid)} forra {it['nome']}", bl)
    pena = -TM.ESCONDIDO_ARMADURA[it['material']]; return f"{it['nome']} está forrada até o Dia {_dia(E) + n['dias']}: a pena dela no andar escondido, de −{pena}, fica em {('−' + str(pena - n['escondido'])) if pena > n['escondido'] else 'nada'}."


def calada(it):
    """(manha: a pena da armadura no andar escondido) o que o forro devolve a esta peça"""
    return ((it.get('unicas') or {}).get('pele_por_dentro') or {}).get('escondido', 0)


@faz('pena_coruja')
def _coruja(E, pid, k, n, **x):
    """troca a pena de ganso pela de coruja: as flechas da leva não cantam (a luta as gasta: marca.coruja)"""
    _livre_agora(E, pid, k)
    _faz(E, pid, k, 'forjar', _paga(E, pid, k) + [['pessoa', pid, 'marca.coruja', 'poe', dict(n=n['golpes'], ate=_dia(E) + n['dias'], acerto=n['acerto'], sem_reacao=n['sem_reacao'], silenciosa=n['silenciosa'])]], f"{_nm(E, pid)} empena flechas de coruja", n['blocos'])
    return f"{n['golpes']} flechas de coruja, até o Dia {_dia(E) + n['dias']}: os primeiros tiros dele saem com {_mais(n['acerto'])} no acerto, e quem os leva não reage; se só elas voaram, ninguém ouviu nada."


@faz('fio_assentado')
def _fio(E, pid, k, n, alvo=None, **x):
    """assenta na pedra a arma de um aliado, até a próxima luta"""
    import oficio
    it = _da_mao(E, pid, alvo, k); lid = _p(E, pid)['lugar']
    if it['tipo'] != 'arma' or it['dono'] == pid: _nada(f"{_nome(k)}: é da arma de um aliado, nunca da dele ({it['nome']})")
    if _est().fora(E, pid) or oficio.banca_dele(E, pid, lid) is None: _nada(f"{_nome(k)} pede uma bancada: {oficio._sem_banca(E, lid, 'forja')}")      # (variedade) banca_dele: a bigorna de carroça serve
    if k in (it.get('unicas') or {}): _nada(f"{it['nome']} já tem o fio assentado")
    _faz(E, pid, k, 'consertar', _paga(E, pid, k) + [['item', alvo, 'unica.' + k, 'poe', dict(dano=n['dano'], **({'sangra': n['sangra']} if n.get('sangra') else {}))]], f"{_nm(E, pid)} assenta o fio de {it['nome']}", n['blocos'])
    return f"{it['nome']}, de {_nm(E, it['dono'])}, sai da pedra com o fio assentado: bate {_pct(n['dano'] - 1)} mais forte na próxima luta" + (', e a primeira ferida que ela abrir também sangra' if n.get('sangra') else '') + '.'


def _no_ermo(E, pid): f = _est().fora(E, pid); return f if f and f in E['lugares'] and not E['lugares'][f].get('masmorra') else None      # o ermo (ou a estrada) em que ele está


def _ate_a_manha(E, pid, k, evento, ef, texto, dorme='chao'):
    """a noite inteira no ermo, até o primeiro bloco da manhã: de noite começa, e só acaba com o sol. Devolve o que o acaso trouxe"""
    b = E['relogio']['bloco']; n = (M.BLOCOS_DIA - b + 1) if b >= M.BLOCOS_DIA - 2 else 1 if b == 0 else None
    if n is None: _nada(f"{_nome(k)} é da noite: espere escurecer (o bloco {M.BLOCOS_DIA - 1} do dia)")
    _faz(E, pid, k, evento, ef, texto, n, 'nada', dorme)


@faz('ferro_enterrado')
def _enterra(E, pid, k, n, alvo=None, resto=(), **x):
    """de noite devolve o ferro à terra do ermo, e de manhã a terra o devolve inteiro"""
    import oficio
    _livre_agora(E, pid, k)
    if not _no_ermo(E, pid): _nada(f"{_nome(k)}: é em terra do ermo (numa saída ou na estrada)")
    ids = [i for i in str(alvo).split(',') + list(resto) if i]
    if len(ids) > n['pecas']: _nada(f"{_nome(k)}: neste degrau, {_est().tantos(n['pecas'], 'peça', 'peças')} por noite")
    for i in ids:
        it = _da_mao(E, pid, i, k)
        if it['tipo'] not in oficio.FORJA or oficio.oficio_de(it) != 'forja' or it['dur'][0] >= it['dur'][1]: _nada(f"{_nome(k)}: {it['nome']} " + ('não é de ferro' if it['tipo'] not in oficio.FORJA or oficio.oficio_de(it) != 'forja' else 'não precisa da terra'))
        _nao_conserta(E, pid, it)      # (variedade)
    pg = _paga(E, pid, k, quantos=len(ids))
    ja = next((v for q, v in ((_p(E, pid).get('marca') or {}).get('unicas') or {}).items() if unica._base(q) == k), None); nt = unica.janela(E, pid, 'noite')
    if ja and ja[0] == nt and ja[1] + len(ids) > n['usos']: _nada(f"{_nome(k)}: já foram {ja[1]} nesta noite")
    d0 = {i: E['itens']['itens'][i]['dur'][0] for i in ids}      # (variedade)
    _ate_a_manha(E, pid, k, 'dormir', pg + [['item', i, 'dur', 'soma', min(n['durabilidade'], oficio.falta_solta(E, E['itens']['itens'][i])) if _est().G.vale(E) else n['durabilidade']] for i in ids], f"{_nm(E, pid)} enterra {_est().tantos(len(ids), 'peça', 'peças')} na terra do ermo")
    _conserta(E, pid, *[(i, E['itens']['itens'][i]['dur'][0] - x) for i, x in d0.items() if i in E['itens']['itens']])      # (variedade)
    L = E['itens']['itens']; return "De manhã a terra devolve: " + ', '.join(f"{L[i]['nome']} {L[i]['dur'][0]}/{L[i]['dur'][1]}{_para_ai(E, pid, L[i])}" for i in ids) + '. O ferro sai cheirando a chuva.' + _perigo(E, pid)


MALES = dict(fogo='fogo', veneno='veneno', feitico='feitiço')


@faz('couro_fervido')
def _couro_fervido(E, pid, k, n, alvo=None, em=None, contra=None, **x):
    """ferve o couro no caldo do frasco: por uns dias ele morde menos o fogo, o veneno ou o feitiço de quem o veste"""
    import oficio
    it = _da_mao(E, pid, alvo, k); _livre_agora(E, pid, k); ms = [MALES.get(U.sem_acento(z)) for z in str(contra or '').split(',') if z]
    if it['tipo'] != 'armadura' or oficio.oficio_de(it) != 'couro': _nada(f"{_nome(k)}: {it['nome']} não é armadura de couro")
    if not ms or None in ms or len(set(ms)) > n['males']: _nada(f"{_nome(k)}: diga contra o quê (`contra=fogo`, veneno ou feitiço" + ('; até dois, com vírgula)' if n['males'] > 1 else ', um só)'))
    d = unica.acha_materia(_p(E, pid), 'dose', n['materia_custa']['dose'], em); ef = _paga(E, pid, k, materia={'dose': d})
    _faz(E, pid, k, 'ajustar', ef + [['item', alvo, 'unica.' + k, 'poe', dict(males=sorted(set(ms)), resiste=n['resiste'], ate=_dia(E) + n['dias'])]], f"{_nm(E, pid)} ferve {it['nome']} em {_bem(d)}", n.get('blocos') or 0)
    return f"{it['nome']} aprendeu: {' e '.join(sorted(set(ms)))} {'mordem' if len(set(ms)) > 1 else 'morde'} {_pct(n['resiste'])} menos quem a veste, até o Dia {_dia(E) + n['dias']}."


@faz('volta_ao_fogo')
def _derrete(E, pid, k, n, alvo=None, w=None, rec=None, nasce=None, **x):
    """derrete a peça e tira de volta parte do metal que há nela; na Plena a liga guarda o que ela sabia (+prumo na próxima obra com ela)"""
    import oficio
    if w is not None: _prumo(w, k, n.get('prumo') or 0); return
    if nasce: return ''
    it = _da_mao(E, pid, alvo, k); lid = _p(E, pid)['lugar']
    if it['dono'] != pid: _nada(f"{_nome(k)}: {it['nome']} não é dele")
    if it['tipo'] not in oficio.FORJA or oficio.oficio_de(it) != 'forja': _nada(f"{_nome(k)}: {it['nome']} não é peça de metal")
    if _est().fora(E, pid) or oficio.banca_dele(E, pid, lid) is None: _nada(f"{_nome(k)} pede fole: {oficio._sem_banca(E, lid, 'forja')}")      # (variedade) banca_dele: a bigorna de carroça serve
    if nao := __import__('forja_alta').ocupada_nao(E, alvo): sys.exit(nao)      # (variedade) também a que está na bancada de outro
    if __import__('ramos_oficio').e_neve(E, alvo): _nada('obra de neve é gelo: não há metal a tirar dela')      # (variedade) ela não gastou matéria
    if it.get('uso') or any(o.get('item') == alvo or o.get('reforca') == alvo for o in E['itens'].get('obras', {}).values()): _nada(f"{it['nome']} está em uso (ou numa obra aberta): tire-a antes")
    # (o conserto da prata) volta do que a obra LEVOU (gravado na peça ao nascer: a categoria DA MATÉRIA e a conta já com o poupa-ferro), nunca da categoria da peça: a peça que nasceu acima da matéria dela
    # devolvia metal melhor do que entrou, e a obra com o poupa-ferro devolvia tudo (derreter e reforjar não gastava nada). Sem o registro (a comprada, a achada, a de antes): a receita, uma categoria abaixo
    cr = max(0, min(it['cat'], M.MATERIA_ATE) - 1); lv = it.get('obra_levou') if isinstance(it.get('obra_levou'), dict) else None; mat = lv if lv is not None else oficio.materia_de(it, cr)
    b, q = max(((z, v) for z, v in mat.items() if M.le_materia(z)[0] == 'metal'), key=lambda t: t[1], default=(None, 0)); volta = int(q * n['materia_volta'])
    if volta < 1: _nada(f"{_nome(k)}: de {it['nome']} não sobra 1 de metal")
    ef = _paga(E, pid, k) + [['item', alvo, 'some'], ['pessoa', pid, 'carga.' + b, 'soma', volta]] + ([['pessoa', pid, 'marca.liga', 'poe', dict(bem=b, g=_gv(E, pid, k, _tem(E, pid, k)[1]))]] if n.get('prumo') else [])
    _faz(E, pid, k, 'forjar', ef, f"{_nm(E, pid)} derrete {it['nome']}", n.get('blocos') or 0, 'pesado')
    return f"{it['nome']} volta ao fogo, e dela sai {volta} de {_bem(b)} (" + (f'a obra dela levou {q}' if lv is not None else f"ela não tem guardada a conta do que a obra levou: vale a receita, com metal {T.CATS[cr]}: {q}") + ').' + (f" A liga guarda o que ela sabia: {_mais(n['prumo'])} de prumo na próxima obra com {_bem(b)}." if n.get('prumo') else '')


@faz('oficina_tres')
def _hoste(E, pid, k, n, alvo=None, resto=(), **x):
    """com ajudantes acesos até tarde, as armas da comitiva amanhecem inteiras; ou saem peças Comuns da matéria que houver"""
    import gente, oficio
    _livre_agora(E, pid, k); aj = [q for q in _companhia(E, pid)] + [q for q in _quem_anda(E, pid)]; aj = len(set(aj)); cheio = aj >= n['ajudantes']; q = U.sem_acento(alvo or 'consertar')
    if E['relogio']['bloco'] not in (0,) + tuple(range(M.BLOCOS_DIA - 2, M.BLOCOS_DIA)): _nada(f"{_nome(k)} é da noite")
    vez = lambda v: v if cheio else max(1, int(v * n['so_sem_ajudante'])); ef = []; tem = dict(_p(E, pid).get('carga') or {}); L = []; feito_ = []
    if q == 'consertar':
        for d in [pid] + sorted(set(gente.companheiros(E, pid) + _quem_anda(E, pid))):
            for i, it in E['itens']['itens'].items():
                if it.get('dono') != d or not _com_ele(E, pid, d) or it['tipo'] not in ('arma', 'escudo', 'armadura') or not it.get('uso') or it['dur'][0] >= it['dur'][1] or it['cat'] > M.MATERIA_ATE: continue
                p_, e, b = _conserto_de(E, pid, it, vez(n['durabilidade']), tem)
                if p_: ef += e; L.append(f"{it['nome']} +{p_}"); feito_.append((i, p_))      # (variedade) feito_
        if not L: _nada(f"{_nome(k)}: não há peça gasta da comitiva que a matéria da carga conserte")
    elif q == 'fazer':
        pos = list(resto) or ['espada']; fam = pos[0]
        if fam not in T.FAMILIAS: _nada(f'{_nome(k)}: fazer o quê? (`hoste fazer espada`)')
        for _ in range(vez(n['pecas_comuns'])):
            mat = oficio.materia_de(oficio.molde('arma', 0, familia=fam))
            if any(tem.get(b, 0) < v for b, v in mat.items()): break
            for b, v in mat.items(): tem[b] -= v; ef.append(['pessoa', pid, 'carga.' + b, 'soma', -v])
            it = oficio.item('arma', 0, None, dono=pid, feito_por=pid, dia=_dia(E), familia=fam); it['historia'].append(f"Dia {_dia(E)}: saiu da oficina de três mãos de {_nm(E, pid)}, de noite"); ef.append(['item', 'nasce', it]); L.append(it['nome'])
        if not L: _nada(f"{_nome(k)}: a matéria da carga não dá uma peça")
    else: _nada(f"{_nome(k)}: `oficio.py hoste consertar` ou `oficio.py hoste fazer ARMA`")
    _faz(E, pid, k, 'forjar', _paga(E, pid, k) + ef, f"{_nm(E, pid)} vira a noite na oficina com {_est().tantos(aj, 'ajudante')}", n['blocos'], 'pesado'); _conserta(E, pid, *feito_)      # (variedade)
    return f"A oficina vira a noite ({_est().tantos(aj, 'ajudante')}{'' if cheio else ': sem os dois, a metade'}): " + ', '.join(L) + '.'


# ================================================================ A MESA DE RUNAS E A BOTICA (encanto.py, alquimia.py) ================================================================
# AS PALAVRAS da gravação e da leva: o que se diz ao abrir. Cada função muda A (a matéria, os blocos), soma no teste (`teste=`) e responde ao resultado (`gravou=`, `leva=`)
PALAVRA_TESTE = dict(gravar=dict(remendo='runa_no_remendo', tinta='tinta_de_raiz', jura='jura_gravada'), leva=dict(meio='cabeca_cauda', sumo='sumo_do_dia', mae='mae_do_vinagre', dono='veneno_com_dono'))
TESTE_VALOR = ('jura', 'dono')


def ditas_teste(E, pid, qual, pos, op):
    """(o encanto.main e o alquimia.main) as únicas ditas na gravação ou na leva: {chave: o que se disse}; a palavra de quem não a tem se recusa"""
    un = {}; Q = PALAVRA_TESTE[qual]
    for x in pos:
        y = U.sem_acento(x)
        if y in TESTE_VALOR and y in Q: _nada(f"{_nome(Q[y])}: diga o quê (`{y}=...`)")
        if y not in Q: _nada(f'não entendi "{x}"')
        un[Q[y]] = True
    for y in TESTE_VALOR:
        if y in Q and y in op: un[Q[y]] = op[y]
    if 'fio' in op: DITO['fio'] = op['fio']
    return un


def poupa(o): return any(isinstance(r, dict) and r.get('poupa') for r in (o.get('un') or {}).values())      # a falha cai no remendo: a peça não perde nada nem sai maldita


def _da_unica(ef, k, iid):
    """o encanto que este evento grava leva a marca da única que o pôs: ela o apaga quando o prazo vence"""
    for y in ef:
        if y[:3] == ['item', iid, 'encanto'] and y[3] == 'grava': y[4]['unica'] = k; return y[4]


@faz('runa_no_remendo')
def _remendo(E, pid, k, n, obra=None, teste=None, gravou=None, **x):
    """risca num remendo, e só o cose se a runa saiu boa"""
    if obra is not None:
        if obra['cat'] >= n['categoria_teto']: _nada(f"{_nome(k)}: neste degrau, até a peça {_of().FEM[n['categoria_teto'] - 1]}")
        return dict(poupa=n['falha_no_remendo'], diz='a falha fica no remendo'), dict(materia={'couro': M.materia('couro', O.cat_materia(obra['cat']))})
    if teste: return n['soma']
    if gravou: return 'O remendo vai para o fogo, e a peça nem soube.' if gravou['fim'] in ('perdeu', 'maldita') else 'O remendo está cosido.'
    _so_ao_abrir(k, 'encanto.py gravar ITEM FEITIÇO remendo')


@faz('tinta_de_raiz')
def _tinta(E, pid, k, n, obra=None, teste=None, gravou=None, alvo=None, **x):
    """a runa pintada: mato em vez de essência, e o retoque a cada tantos dias"""
    er = lambda cat: M.materia('erva', O.cat_materia(cat))
    if obra is not None:
        if obra['cat'] >= n['categoria_teto']: _nada(f"{_nome(k)}: neste degrau, até a peça {_of().FEM[n['categoria_teto'] - 1]}")
        obra['mat'] = {}; return dict(diz=f"{n['materia_custa']['erva']} de {_bem(er(obra['cat']))} no lugar da essência"), dict(materia={'erva': er(obra['cat'])})
    if teste: return n['soma']
    if gravou:
        iid = gravou['o']['item']
        if not _da_unica(gravou['ef'], k, iid): return ''
        gravou['ef'].append(['item', iid, 'unica.' + k, 'poe', dict(ate=_dia(E) + n['retoque_dias'], de=pid, encanto=True)]); return f"A runa é pintada: pede retoque até o Dia {_dia(E) + n['retoque_dias']}."
    it = _da_mao(E, pid, alvo, k); r = (it.get('unicas') or {}).get(k) or _nada(f"{_nome(k)}: {it['nome']} não tem runa pintada"); b = er(it['cat'])
    if (_p(E, pid).get('carga') or {}).get(b, 0) < n['unidades']: _nada(f"{_nome(k)}: o retoque pede {n['unidades']} de {_bem(b)}")
    _faz(E, pid, k, 'encantar', [['pessoa', pid, 'carga.' + b, 'soma', -n['unidades']], ['item', alvo, 'unica.' + k, 'poe', dict(r, ate=_dia(E) + n['retoque_dias'])]], f"{_nm(E, pid)} retoca a runa de {it['nome']}")
    return f"A runa de {it['nome']} está de tinta nova, até o Dia {_dia(E) + n['retoque_dias']}."


@faz('jura_gravada')
def _jura_gravada(E, pid, k, n, obra=None, val=None, teste=None, gravou=None, rec=None, **x):
    """grava no ferro uma promessa do dono; enquanto ele a cumpre, a runa solta uma vez a mais"""
    if obra is not None:
        if not val or val is True or len(str(val)) < 4: _nada(f"{_nome(k)}: diga a palavra do dono, uma que se possa quebrar (`jura=\"não bebo até a colheita\"`)")
        if any((y.get('unicas') or {}).get(k, {}).get('quem') == obra['dono'] for y in E['itens']['itens'].values()): _nada(f"{_nome(k)}: {_nm(E, obra['dono'])} já deu a palavra dele a outra peça (uma jura por pessoa)")
        return dict(jura=str(val), diz=f'"{val}"'), {}
    if teste: return n['soma']
    if gravou:
        iid = gravou['o']['item']
        if not _da_unica(gravou['ef'], k, iid): return ''
        gravou['ef'].append(['item', iid, 'unica.' + k, 'poe', dict(jura=rec['jura'], quem=gravou['o']['para'], de=pid, solturas=n.get('solturas_mais') or 0, encanto=True)])
        return f"A jura de {_nm(E, gravou['o']['para'])} está no ferro: \"{rec['jura']}\"" + (f"; enquanto a cumpre, a runa solta {n['solturas_mais']} vez a mais por dia" if n.get('solturas_mais') else '') + '. Quebrada, ela se apaga.'
    _so_ao_abrir(k, 'encanto.py gravar ITEM FEITIÇO jura="..."')


def quebra_jura(E, iid, como=''):
    """(encanto.py quebra ITEM: o Mestre) o dono quebrou a palavra: a runa se apaga e não acende mais"""
    it = E['itens']['itens'].get(iid) or _nada(f'não há o item "{iid}"'); r = (it.get('unicas') or {}).get('jura_gravada') or _nada(f"{it['nome']} não leva jura")
    _est().aplica(E, 'mestre', _apaga_encanto(it, iid, 'jura_gravada') + [['item', iid, 'unica.jura_gravada', 'poe', None], ['item', iid, 'historia', 'junta', f"Dia {_dia(E)}: a palavra se quebrou (\"{r['jura']}\"){': ' + como if como else ''}, e a runa se apagou"]],
                  quem=[r['quem']] if r['quem'] in E['gente'] else [], texto=f"{_nm(E, r['quem'])} quebra a palavra gravada em {it['nome']}: a runa se apaga")
    return f"A palavra se quebrou: a runa de {it['nome']} se apaga, e não acende mais."


def _teste_de_encanto(E, pid, cat, o_que, mais, k):
    """o teste da mesa de runas para o que se faz fora dela: a mesma conta (oficio.conta), com o que a única soma; o dado é um só"""
    import teste, oficio
    c = oficio.conta(E, pid, cat, 'encanto', _p(E, pid)['lugar']); c['mais'] += mais; p = _p(E, pid)
    return c, teste.rola(E, o_que, 'Afinidade', c['contra'], mais=c['mais'], quem=pid, **oficio._bonus_lei(p, c), **({'dom': c['oculto']} if c['oculto'] else {}))


def _essencia_de(E, pid, k, cat, vezes=1.0):
    """[os efeitos] da essência que sai da carga (a da categoria, vezes a fração)"""
    import encanto
    mat = {b: max(1, math.ceil(q * vezes)) for b, q in encanto.essencia(cat).items()}; c = _p(E, pid).get('carga') or {}; f = {b: q - c.get(b, 0) for b, q in mat.items() if c.get(b, 0) < q}
    if not mat: _nada(f"{_nome(k)}: a peça {_of().FEM[cat]} pede um núcleo: é da mesa de runas")
    if f: _nada(f"{_nome(k)}: falta essência: {_lista(f)}")
    return [['pessoa', pid, 'carga.' + b, 'soma', -q] for b, q in mat.items()], mat


def _pode_levar(E, pid, k, it, f):
    """a peça aceita este encanto? (as recusas da gravação)"""
    import encanto
    if f not in T.FEITICOS or T.FEITICOS[f]['grau'] >= 5 or f in T.TRUQUES: _nada(f'{_nome(k)}: "{f}" não se grava em peça')
    if T.FEITICOS[f].get('perda') == 'caro': _nada(f'{_nome(k)}: {T.nome_feitico(f)} tem o preço na Mana, e a peça não gasta Mana: não se grava')      # (a conferência da magia)
    if it['tipo'] not in _est().COM_ENCANTO: _nada(f"{_nome(k)}: {it['nome']} não leva encanto (só arma, armadura e escudo)")
    if it['dur'][0] <= 0: _nada(f"{it['nome']} está quebrada: conserte antes")
    if len(it.get('encantos') or []) >= M.encantos_max(it['cat']): _nada(f"{it['nome']} já tem os encantos que cabem nela")
    if any(o.get('item') == it['id'] for o in E['itens'].get('obras', {}).values()): _nada(f"{it['nome']} está numa obra aberta")


def _grau_que_sabe(E, pid, f):
    import magia_mundo
    if f not in (_p(E, pid).get('feiticos') or []): _nada(f"{_nm(E, pid)} não sabe {T.nome_feitico(f) if f in T.FEITICOS else f}")
    return min(4, magia_mundo.mao(_p(E, pid), magia_mundo.trad_de(_p(E, pid), f)) // 2)


@faz('runa_arrancada')
def _arranca(E, pid, k, n, de=None, para=None, qual=None, **x):
    """puxa um encanto inteiro de uma peça e o põe em outra que o aceite"""
    if not de or not para or de == para: _nada(f"{_nome(k)}: `python3 encanto.py arranca de=PEÇA para=PEÇA`")
    a = _da_mao(E, pid, de, k); b = _da_mao(E, pid, para, k); _livre_agora(E, pid, k); L = a.get('encantos') or []
    i = next((i for i, e in enumerate(L) if (not qual or e['feitico'] == qual) and not e.get('unica')), None)
    if i is None: _nada(f"{_nome(k)}: {a['nome']} não tem encanto que saia (o pintado, o envernizado, o plantado e o da jura são da peça)")
    e = L[i]
    if e.get('grau', 1) > n['grau_max']: _nada(f"{_nome(k)}: neste degrau, até o encanto de grau {n['grau_max']} (este é de {e.get('grau', 1)})")
    _pode_levar(E, pid, k, b, e['feitico'])
    if b['cat'] > M.MATERIA_ATE + 1: _nada(f"{_nome(k)}: até a peça {_of().FEM[M.MATERIA_ATE + 1]}")
    ess, mat = _essencia_de(E, pid, k, max(0, b['cat'] - 1)); pg = _paga(E, pid, k, item=de); nf = T.nome_feitico(e['feitico'])
    c, r = _teste_de_encanto(E, pid, b['cat'], f"arrancar {nf} de {a['nome']}", 0, k); ok = r['total'] >= r['contra']; ef = pg + ess
    if ok: ef += [['item', de, 'encanto', 'apaga', i], ['item', para, 'encanto', 'grava', dict(feitico=e['feitico'], grau=e.get('grau', 1), feito_por=e.get('feito_por'), dia=_dia(E))], ['item', para, 'historia', 'junta', f"Dia {_dia(E)}: {_nm(E, pid)} pôs nela {nf}, arrancado de {a['nome']}"]]
    elif n['falhou'].startswith('o encanto se perde'): ef += [['item', de, 'encanto', 'apaga', i]]
    import teste
    _faz(E, pid, k, 'encantar', ef, f"{_nm(E, pid)} arranca {nf} de {a['nome']}", 1, 'pesado')
    return teste.diz(E, r) + f"\n{nf[0].upper() + nf[1:]} sai de {a['nome']} " + (f"e entra em {b['nome']}, inteiro." if ok else f"e não entra: {n['falhou']}.") + f" Gastou {_lista(mat)}; {a['nome']} perde {-n['durabilidade']} de durabilidade."


@faz('verniz_de_runa')
def _verniz(E, pid, k, n, alvo=None, resto=(), frasco=None, **x):
    """ferve a essência até virar verniz e pinta a peça: o encanto vale até descascar"""
    it = _da_mao(E, pid, alvo, k); f = resto[0] if resto else _nada(f"{_nome(k)}: diga o feitiço (`encanto.py verniz ITEM FEITIÇO`)"); _livre_agora(E, pid, k); _pode_levar(E, pid, k, it, f); g = min(_grau_que_sabe(E, pid, f), n['grau_max'])
    ess, mat = _essencia_de(E, pid, k, it['cat'], n['essencia_vezes']); m = unica.pode(E, pid, k)
    if m: _nada(m)
    ja = [y['nome'] for y in E['itens']['itens'].values() if (y.get('unicas') or {}).get(k, {}).get('de') == pid]
    if len(ja) >= n['pecas']: _nada(f"{_nome(k)}: neste degrau, {_est().tantos(n['pecas'], 'peça envernizada', 'peças envernizadas')} de cada vez (já está: {', '.join(ja)})")
    d = unica.acha_materia(_p(E, pid), 'dose', n['materia_custa']['dose'], frasco); c, r = _teste_de_encanto(E, pid, it['cat'], f"o verniz de {T.nome_feitico(f)}", n['soma'], k); ok = r['total'] >= r['contra']; import teste
    ef = [y for y in _gasta(E, pid, k, materia={'dose': d}) if ok or y[2] != 'marca.unicas'] + ess      # (o verniz que se perde não ocupa a vaga: não há peça envernizada)
    if ok: ef += [['item', alvo, 'encanto', 'grava', dict(feitico=f, grau=g, feito_por=pid, dia=_dia(E), unica=k)], ['item', alvo, 'unica.' + k, 'poe', dict(ate=_dia(E) + n['dias'], de=pid, encanto=True)]]
    _faz(E, pid, k, 'encantar', ef, f"{_nm(E, pid)} enverniza {it['nome']} com {T.nome_feitico(f)}", n.get('blocos') or 0, 'pesado')
    return teste.diz(E, r) + '\n' + (f"{it['nome']} está envernizada: {T.nome_feitico(f)}, grau {g}, até o Dia {_dia(E) + n['dias']}." if ok else f"O verniz talha e se perde ({_lista(mat)} e {n['materia_custa']['dose']} de {_bem(d)}); a peça não sente nada.")


@faz('runa_que_pega')
def _brota(E, pid, k, n, alvo=None, resto=(), dia=None, **x):
    """planta a runa na madeira, no couro ou no osso; rega com Mana; um dia ela cresce um grau (ou não)"""
    if dia:                                                  # a virada do dia (_virada_dele): a rega, e o dia em que ela pega ou não
        ef = []; txt = []
        for i, it in E['itens']['itens'].items():
            r = (it.get('unicas') or {}).get(k)
            if not r or r.get('de') != pid or r.get('fim'): continue
            j = next((j for j, e in enumerate(it.get('encantos') or []) if e.get('unica') == k), None); acaba = [['item', i, 'unica.' + k, 'poe', dict(r, fim=True)]] + unica.solta(E, pid, k)
            sem, mn = _mana(E, pid, n, k)
            if j is None or _est().mana(_p(E, pid)) < n['mana_custa'] and not mn: ef += acaba; txt.append(f"a muda de runa em {it['nome']} seca sem rega: fica pequena"); continue
            ef += mn or [['pessoa', pid, 'mana', 'soma', -n['mana_custa']]]
            if _dia(E) >= r['cresce']:
                ok = _est().sorte(E, f'runa_que_pega|{i}|{r["cresce"]}').random() < n['chance']; e = it['encantos'][j]; ef += acaba
                if ok: ef += [['item', i, 'encanto', 'apaga', j], ['item', i, 'encanto', 'grava', dict(e, grau=min(4, e['grau'] + n['sobe']))]]; ef[-1][4].pop('gasto', None)
                txt.append(f"a runa plantada em {it['nome']} " + (f"cresceu: grau {min(4, e['grau'] + n['sobe'])}" if ok else 'não pegou: fica pequena para sempre'))
        return ef, txt
    it = _da_mao(E, pid, alvo, k); f = resto[0] if resto else _nada(f"{_nome(k)}: diga o feitiço (`encanto.py brota ITEM FEITIÇO`)"); _livre_agora(E, pid, k); _pode_levar(E, pid, k, it, f); g = _grau_que_sabe(E, pid, f)
    if not (_of().oficio_de(it) == 'couro' or 'madeira' in {M.le_materia(b)[0] for b in _of().materia_de(it, min(it['cat'], M.MATERIA_ATE))} or it.get('material') in ('couro', 'madeira', 'osso')): _nada(f"{_nome(k)}: {it['nome']} não tem madeira, couro nem osso onde a letra pegue")
    ess, mat = _essencia_de(E, pid, k, it['cat']); g0 = max(0, g - n['sobe'])
    _faz(E, pid, k, 'encantar', _paga(E, pid, k) + ess + [['item', alvo, 'encanto', 'grava', dict(feitico=f, grau=g0, feito_por=pid, dia=_dia(E), unica=k)], ['item', alvo, 'unica.' + k, 'poe', dict(de=pid, cresce=_dia(E) + n['prazo_dias'])]], f"{_nm(E, pid)} planta {T.nome_feitico(f)} em {it['nome']}")
    return f"A letra está plantada em {it['nome']}: {T.nome_feitico(f)}, grau {g0}. {n['mana_custa']} de Mana por dia de rega; no Dia {_dia(E) + n['prazo_dias']} {_pct(n['chance'])} de chance de {n['chance_de']}. Gastou {_lista(mat)}."


@faz('nome_penhorado')
def _penhora(E, pid, k, n, alvo=None, cabe=None, outra=None, **x):
    """a runa falhou: risca o próprio nome por cima, e o pior dos dois dados rola de novo"""
    import teste
    if cabe is not None: return unica.pode(E, pid, k, alvo=cabe['id'], sem=('pv', 'divida')) is None and _aguenta(E, pid, n) and bool(n['rola_de_novo'])
    o = outra[0] if outra else _falhada(E, pid, alvo, k, 'gravar'); r = copy.deepcopy(outra[1] if outra else o['dados'])
    ef = _paga(E, pid, k, alvo=o['id'], sem=('pv', 'divida')) + _sangue_preso(E, pid, n, k); i = min((0, 1), key=lambda j: sum(r['dados'][j])); velho = r['dados'][i]; novo = teste.d20x()
    r['dados'][i] = novo; dif = sum(novo) - sum(velho) + (n.get('soma') or 0); r['mais'] += n.get('soma') or 0; r['total'] += dif; r['passou'] = r['total'] >= r['contra']; r['n'] = len(E['turno']['dados']) + 1; r['o_que'] = o['nome'] + ', com o nome dele penhorado'
    if r.get('dom'): r['fez'] = r['total'] >= r['contra'] > r['total'] - r['dom']
    E['turno']['dados'].append(copy.deepcopy(r)); caiu = r['total'] - r['contra'] <= -O.POR_POUCO
    _est().aplica(E, 'encantar', ef + ([['pessoa', pid, 'divida', 'soma', n['divida']]] if caiu else []) + ([] if outra else [['obra', o['id'], 'dados', 'poe', r]]), onde=o['lugar'], quem=[pid], texto=f"{_nm(E, pid)} penhora o próprio nome na runa ({sum(velho)} vira {sum(novo)})")
    if outra: return r
    return f"{_nm(E, pid)} risca o próprio nome por cima: o {sum(velho)} sai, e cai {sum(novo)}" + (f" (+{n['soma']})" if n.get('soma') else '') + ('. Deu errado outra vez: a dívida é dele' if caiu else '') + '.\n' + _of().fecha(E, pid, o['id'])['texto']


def _falhada(E, pid, oid, k, tipo):
    """a obra dele que falhou e espera (os dados guardados)"""
    fs = [o for o in E['itens'].get('obras', {}).values() if o['quem'] == pid and o['tipo'] == tipo and o.get('dados')]
    return next((o for o in fs if oid in (None, o['id'])), None) or _nada(f"{_nome(k)}: não há {'leva' if tipo == 'leva' else 'gravação'} que tenha falhado agora à espera dele" + (f' ("{oid}")' if oid else ''))


@faz('segunda_fervura')
def _ferve(E, pid, k, n, alvo=None, cabe=None, outra=None, **x):
    """a leva desandou: volta ao fogo, e o teste rola outra vez, inteiro. Vale o que sair"""
    import oficio, teste
    if cabe is not None: return cabe['cat'] < n['categoria_teto'] and unica.pode(E, pid, k, alvo=cabe['id']) is None and bool(n['rola_de_novo'])
    o = outra[0] if outra else _falhada(E, pid, alvo, k, 'leva'); oid = o['id']; ef = _paga(E, pid, k, alvo=oid) + ([['obra', oid, 'doses_menos', 'poe', n['doses_mais']]] if n['doses_mais'] else [])
    if outra: _est().aplica(E, 'alquimia', ef, onde=o['lugar'], quem=[pid], texto=f"{_nm(E, pid)} põe a leva outra vez no fogo")
    else: _faz(E, pid, k, 'alquimia', ef, f"{_nm(E, pid)} põe a leva outra vez no fogo", n['blocos_mais'], 'pesado')
    o = E['itens']['obras'][oid]; p = _p(E, pid); c = soma_dita(E, o, oficio.conta(E, pid, o['cat'], 'alquimia', o['lugar']))
    r = teste.rola(E, o.get('nome', 'a leva') + ', a segunda fervura', 'Afinidade', c['contra'], mais=c['mais'], quem=pid, **oficio._bonus_lei(p, c), **({'dom': c['oculto']} if c['oculto'] else {}))
    if outra: return r
    v = copy.deepcopy(r); v.pop('fez', None); _est().aplica(E, 'alquimia', [['obra', oid, 'dados', 'poe', v]], onde=o['lugar'], quem=[pid], texto=f"{_nm(E, pid)}: a segunda fervura baixa")
    return 'A leva volta ao fogo, devagar.\n' + oficio.fecha(E, pid, oid)['texto']


# ---------- a leva ----------
def _doses_da_leva(ef, pid, pocao):
    """o efeito que põe as doses desta leva na carga (None: elixir, remédio, perdida)"""
    return next((y for y in ef if y[:2] == ['pessoa', pid] and str(y[2]).startswith(f'carga.{pocao}:') and y[3] == 'soma' and y[4] > 0), None)


@faz('cabeca_cauda')
def _meio(E, pid, k, n, obra=None, teste=None, leva=None, **x):
    """joga fora a cabeça e a cauda da fervura: uma dose a menos, e cada uma cura mais"""
    if obra is not None:
        if obra['pocao'] != 'cura' or obra['cat'] >= n['categoria_teto']: _nada(f"{_nome(k)}: é da poção de cura, até a {_of().FEM[n['categoria_teto'] - 1]}")
        return dict(diz=f"cada dose cura {_vezes(n['cura_vale'])} vezes"), {}      # (a dose a menos: `doses` lê o doses_mais)
    if teste: return 0
    if leva:
        y = _doses_da_leva(leva['ef'], pid, 'cura')
        if leva['fim'] == 'perdeu' or not y or leva['o']['cat'] == 0 and leva['fim'] == 'abaixo': return ''
        b = y[2][6:]; m = dict((_p(E, pid).get('marca') or {}).get('doses_boas') or {}); v = m.get(b) or dict(n=0, vale=n['cura_vale']); assert n['doses_mais'] < 0
        m[b] = dict(n=min(v['n'], (_p(E, pid).get('carga') or {}).get(b, 0)) + y[4], vale=n['cura_vale']); leva['ef'].append(['pessoa', pid, 'marca.doses_boas', 'poe', m]); return f"São do meio da fervura: curam {_vezes(n['cura_vale'])} vezes"
    _so_ao_abrir(k, 'alquimia.py fazer cura CATEGORIA meio')


def dose_boa(E, pid, b, ef=None):
    """(alquimia.beber; a luta lê pela ficha) quanto vale a dose de cura que sai agora da carga desta pessoa (1.0: a comum), e o gasto da marca em `ef`"""
    v = ((_p(E, pid).get('marca') or {}).get('doses_boas') or {}).get(b)
    if not v or min(v['n'], (_p(E, pid).get('carga') or {}).get(b, 0)) < 1: return 1.0
    if ef is not None: m = dict(_p(E, pid)['marca']['doses_boas']); m[b] = dict(v, n=v['n'] - 1); m = {q: z for q, z in m.items() if z['n'] > 0}; ef.append(['pessoa', pid, 'marca.doses_boas', 'poe', m or None])
    return v['vale']


@faz('sumo_do_dia')
def _sumo(E, pid, k, n, obra=None, teste=None, leva=None, **x):
    """a leva da erva colhida hoje (ou ontem): perdoa a mão e rende uma dose a mais"""
    if obra is not None:
        er = {b: q for b, q in obra['mat'].items() if M.le_materia(b)[0] == 'erva'}
        if obra['cat'] >= n['categoria_teto'] or not er or obra['pocao'] == 'remédio': _nada(f"{_nome(k)}: é da poção de erva, até a {_of().FEM[n['categoria_teto'] - 1]}")
        for b, q in er.items():
            v = ((_p(E, pid).get('marca') or {}).get('colheu') or {}).get(b)
            if not v or _dia(E) - v[0] > 1 or min(v[1], (_p(E, pid).get('carga') or {}).get(b, 0)) < q: _nada(f"{_nome(k)}: pede {q} de {_bem(b)} que ele mesmo colheu hoje ou ontem")
        assert n['doses_mais']; return dict(diz='a erva é do dia'), {}      # (a dose a mais: `doses` a lê)
    if teste: return n.get('soma') or 0
    if leva: return ''
    _so_ao_abrir(k, 'alquimia.py fazer POÇÃO CATEGORIA sumo')


@faz('mae_do_vinagre')
def _mae(E, pid, k, n, obra=None, teste=None, rec=None, leva=None, **x):
    """a pele viva no fundo do pote: a próxima leva da mesma poção pega mais fácil e pede menos matéria; uma dose fica com ela ao nascer, e outra a cada semana"""
    if obra is not None:
        ms = (_p(E, pid).get('marca') or {}).get('maes') or {}; viva = obra['pocao'] in ms
        if obra['pocao'] == 'remédio' or obra['cat'] >= n['categoria_teto']: _nada(f"{_nome(k)}: é de poção, até a {_of().FEM[n['categoria_teto'] - 1]}")
        if viva: obra['mat'] = {b: max(1, math.ceil(q * (1 - n['materia_menos']) - 1e-9)) for b, q in obra['mat'].items()}
        fome = not viva or _dia(E) - ms[obra['pocao']].get('comeu', 0) >= n['dias']      # ela come ao nascer, e outra vez a cada semana
        return dict(viva=viva, fica=n['materia_custa']['dose'] if fome else 0, diz=('a mãe lembra a receita' if viva else 'a mãe desta receita nasce com ela') + (', e uma dose fica no pote' if fome else '')), (dict(de_graca=True) if viva else dict(sem=('materia_custa',)))      # (a dose que fica no pote sai da leva, e não da carga)
    if teste: return n['soma'] if rec['viva'] else 0
    if leva:
        ms = dict((_p(E, pid).get('marca') or {}).get('maes') or {}); po = leva['o']['pocao']; y = _doses_da_leva(leva['ef'], pid, po)
        if leva['fim'] == 'perdeu' or not y:
            ms.pop(po, None); leva['ef'] += [['pessoa', pid, 'marca.maes', 'poe', ms or None]] + unica.solta(E, pid, k); return 'A mãe morre com a leva.'
        y[4] -= rec['fica']; ms[po] = dict(dia=_dia(E), comeu=_dia(E) if rec['fica'] else ms[po].get('comeu', 0)); leva['ef'].append(['pessoa', pid, 'marca.maes', 'poe', ms])
        if y[4] <= 0: leva['ef'].remove(y)
        return f"{rec['fica']} dose fica no pote com a mãe: ficam {max(0, y[4])} para ele." if rec['fica'] else 'A mãe comeu há pouco: a leva fica inteira para ele.'
    _so_ao_abrir(k, 'alquimia.py fazer POÇÃO CATEGORIA mae')


@faz('veneno_com_dono')
def _com_dono(E, pid, k, n, obra=None, val=None, teste=None, rec=None, leva=None, **x):
    """uma das doses passa a ter nome: para os outros é água; no dono, entra fundo"""
    if obra is not None:
        q = val if val in E['gente'] else _nada(f'{_nome(k)}: não há a pessoa "{val}" (`dono=ID`)')
        if obra['pocao'] != 'veneno': _nada(f"{_nome(k)}: é do veneno de lâmina")
        if not _com_ele(E, pid, q) and not DITO.get('fio'): _nada(f"{_nome(k)}: pede sangue, cabelo ou unha de {_nm(E, q)}: esteja onde ele está, ou diga de onde veio (`fio=\"...\"`)")
        return dict(dono=q, diz=f"com um fio de {_nm(E, q)}" + (f" ({DITO['fio']})" if DITO.get('fio') else '')), dict(alvo=q)
    if teste: return 0
    if leva:
        y = _doses_da_leva(leva['ef'], pid, 'veneno')
        if not y: return ''
        y[4] -= 1; b = y[2][6:]; ds = list((_p(E, pid).get('marca') or {}).get('doses_dono') or []) + [dict(dono=rec['dono'], cat=M.le_materia(b)[1], vezes=n['veneno_vezes'], agua=n['inofensivo_aos_outros'], sem_gosto=n.get('sem_gosto') or 0)]
        if y[4] <= 0: leva['ef'].remove(y)
        leva['ef'].append(['pessoa', pid, 'marca.doses_dono', 'poe', ds]); return f"Uma das doses tem nome: {_nm(E, rec['dono'])} (`alquimia.py lamina ARMA dono={rec['dono']}`)."
    _so_ao_abrir(k, 'alquimia.py fazer veneno CATEGORIA dono=QUEM')


def dose_com_dono(E, pid, dono):
    """(alquimia.lamina ... dono=QUEM) a dose que tem o nome dele: (o veneno da lâmina, os efeitos)"""
    ds = list((_p(E, pid).get('marca') or {}).get('doses_dono') or []); d = next((x for x in ds if x['dono'] == dono), None) or _nada(f"{_nm(E, pid)} não tem dose com o nome de {_nm(E, dono)}")
    ds.remove(d); return dict(cat=d['cat'], dono=dono, vezes=d['vezes'], agua=d['agua'], sem_gosto=d['sem_gosto']), [['pessoa', pid, 'marca.doses_dono', 'poe', ds or None]]


@faz('gota_forte')
def _gota(E, pid, k, n, alvo=None, resto=(), **x):
    """ferve doses fracas até sobrar uma da categoria de cima, sem teste"""
    from itens import cat_i
    if not alvo or not resto or alvo not in M.POCOES: _nada(f"{_nome(k)}: `python3 alquimia.py gota POÇÃO CATEGORIA` (a categoria que sai)")
    c = cat_i(resto[0]); ate = cat_i({'Rara': 'Raro'}.get(n['ate'], n['ate'])); b0 = M.materia(alvo, c - 1) if c else None; b1 = M.materia(alvo, c) if c else None; q = n['doses_que_entram']; _livre_agora(E, pid, k)
    if not c or c > min(ate, M.POCAO_ATE): _nada(f"{_nome(k)}: sai da Incomum até a {_of().FEM[ate]}, neste degrau")
    if (_p(E, pid).get('carga') or {}).get(b0, 0) < q: _nada(f"{_nome(k)}: pede {q} de {_bem(b0)}")
    _faz(E, pid, k, 'alquimia', _paga(E, pid, k) + [['pessoa', pid, 'carga.' + b0, 'soma', -q], ['pessoa', pid, 'carga.' + b1, 'soma', n['doses_que_saem']]], f"{_nm(E, pid)} ferve {q} de {_bem(b0)} até sobrar a gota", n['blocos'])
    return f"{q} de {_bem(b0)} fervem até sobrar {n['doses_que_saem']} de {_bem(b1)}."


@faz('oleo_do_altar')
def _oleo(E, pid, k, n, alvo=None, frasco=None, **x):
    """o azeite rezado: a arma morde o que já morreu e o que foi amaldiçoado, por tantos golpes"""
    it = _da_mao(E, pid, alvo, k); _livre_agora(E, pid, k)
    if it['tipo'] != 'arma': _nada(f"{_nome(k)}: unge-se a arma")
    if (it.get('unicas') or {}).get(k): _nada(f"{it['nome']} já está ungida ({it['unicas'][k]['golpes']} golpes)")
    d = unica.acha_materia(_p(E, pid), 'dose', n['materia_custa']['dose'], frasco)
    _faz(E, pid, k, 'encantar', _paga(E, pid, k, materia={'dose': d}) + [['item', alvo, 'unica.' + k, 'poe', dict(golpes=n['golpes'], dano=n['dano_maldito'])]], f"{_nm(E, pid)} unge {it['nome']}", n['blocos'])
    return f"{it['nome']} está ungida: os próximos {n['golpes']} golpes dela batem {_pct(n['dano_maldito'])} mais forte no que já morreu e em quem anda amaldiçoado."


@unica.passiva('sabor_forja', 'prumo')
def _limalha(E, p, n, oficio=None, c=None, **x):
    """a única do feito torto usada hoje: a obra que fecha hoje ganha prumo (uma vez por dia; na Plena, cada obra)"""
    m = p.get('marca') or {}; return 0 if c is None or m.get('unica_dia') != _dia(E) or (n['usos'] and n['por'] != 'uso' and m.get('limalha_dia') == _dia(E)) else n['prumo']

def em_curso_diz(E, pid):
    """(classe.linha_classe: a ficha e a MESA) o que as únicas do ofício deixaram valendo agora no corpo e na mão dele, com o prazo; vazio: nada"""
    p = _p(E, pid); m = p.get('marca') or {}; d = _dia(E); L = []; est = _est(); dia = lambda x: f"até o Dia {x['ate']}" if x.get('ate') is not None else ('neste sono' if x.get('cama') else 'até o fim do bloco') if x.get('fim') is not None else 'nesta saída'
    for e in _curso(E, pid):
        q = [f"{_mais(e['rastro'])} no rastro" + (f" de {e['especie']}" if e.get('especie') else '')] if e.get('rastro') else []
        q += [f"menos {_pct(e['encontro'])} de encontro"] if (e.get('encontro') or 0) > 0 else []; q += [f"{_mais(e['escondido'])} escondido"] if e.get('escondido') else []
        q += [t for k, t in (('sem_fome', 'sem fome'), ('sem_cansaco', 'sem sono nem cansaço'), ('cama', 'dorme como em cama')) if e.get(k)] + (['o escuro não pesa'] if e.get('escuro') == 0 else []) + (['a estrada cansa menos'] if e.get('cansaco') else [])
        L.append(f"{_nome(e['de'])} ({', '.join(q + [dia(e)])})")
    for b in _brasas(E, pid): L.append(f"brasa guardada ({b['oficio']}, matéria {T.CATS[b['cat']]}, entra valendo {b['vale']}, até o Dia {b['ate']})")
    if m.get('coruja') and m['coruja'].get('ate', 0) >= d: L.append(f"{est.tantos(m['coruja']['n'], 'flecha')} de pena de coruja (até o Dia {m['coruja']['ate']})")
    for b, v in (m.get('doses_boas') or {}).items(): L.append(f"{v['n']} de {_bem(b)} do meio da fervura (cada uma cura {_vezes(v['vale'])} vezes)")
    if m.get('liga'): L.append(f"a liga da peça derretida ({_bem(m['liga']['bem'])}: prumo na próxima obra com ela)")
    if m.get('veio'): L.append(f"a matéria do veio ({_bem(m['veio']['bem'])}: marcada para uma obra)")
    for c in m.get('canteiros') or []: L.append(f"canteiro de {_bem(c['bem'])} {est.em(E, c['ermo'])} ({'maduro' if c['pronto'] <= d else 'maduro no Dia ' + str(c['pronto'])})")
    if m.get('pv_preso'): L.append(f"{sum(x['q'] for x in m['pv_preso'])} de PV presos até o Dia {max(x['ate'] for x in m['pv_preso'])}")
    f = E['lugares'].get(p.get('lugar'), {}).get('fole')
    if isinstance(f, dict) and f.get('quem') == pid and f.get('ate', 0) >= d: L.append(f"o fogo primeiro arde aqui até o Dia {f['ate']}")
    return ['EM CURSO: ' + ' · '.join(L)] if L else []


def oficina_a_vista(E, pid):
    """(oficio.ver; o Olho de Oficina) as peças em uso de quem está na frente dele: a categoria, na Firmada a durabilidade, na Plena quem forjou"""
    x = _tem(E, pid, 'olho_oficina'); p = _p(E, pid); L = []
    if not x or _est().fora(E, pid): return []
    le = _olho_oficina(E, p, x[2], peca=True); G = {}
    for i, it in E['itens']['itens'].items():
        q = it.get('dono')
        if q != pid and it.get('uso') and q in E['gente'] and _p(E, q).get('estado') == 'vivo' and _p(E, q).get('lugar') == p['lugar'] and not _est().fora(E, q) and it.get('tipo') in _of().PECAS: G.setdefault(q, []).append(it)
    for q, its in sorted(G.items(), key=lambda t: (-max(i['cat'] for i in t[1]), t[0]))[:6]:
        L.append(f"{_nm(E, q)}: " + ', '.join(f"{i['nome']} ({T.CATS[i['cat']]}" + (f", {i['dur'][0]}/{i['dur'][1]}" if 'durabilidade' in le else '') + (f", da mão de {_nm(E, i['feito_por']) if i['feito_por'] in E['gente'] else i['feito_por']}" if 'forjou' in le and i.get('feito_por') else '') + ')' for i in its[:4]))
    return [f"{_nome('olho_oficina')[0].upper() + _nome('olho_oficina')[1:]} lê as peças de quem está aqui: " + ' · '.join(L)] if L else []


# ================================================================ NA LUTA: o que a peça marcada e o corpo marcado levam (quem não tem marca luta dado por dado como antes) ================================================================
def leva_a_luta(E, pid, d, p):
    """(estado.lutador) a presa jurada, as flechas de coruja, e a parte que a Marca não deixa vestir"""
    m = p.get('marca') or {}; c = m.get('coruja'); s = m.get('marca_ser')
    if m.get('presa'): d['presa'] = m['presa']
    if m.get('doses_boas'): d['doses_boas'] = {b: [v['n'], v['vale']] for b, v in m['doses_boas'].items()}
    if isinstance(c, dict) and c.get('n', 0) > 0 and c.get('ate', 0) >= _dia(E): d['coruja'] = dict(c)
    x = _tem(E, pid, 'marca_ser') if isinstance(s, dict) and s.get('parte') else None
    if x and x[2].get('parte_nua'):
        for a in d['equip']['armaduras']:
            if s['parte'] in (a.get('cobre') or ()): a['cobre'] = [y for y in a['cobre'] if y != s['parte']]
        d['equip']['armaduras'] = [a for a in d['equip']['armaduras'] if a.get('cobre') != []]


def ficha(F, p, eq):
    """(pessoas.ficha) o que as peças ensinam ao corpo: o couro fervido (o fogo, o veneno, o feitiço mordem menos), o ferro frio (a Firmeza). E as flechas de coruja"""
    ms = {}; fr = 0
    for it in [x for x in (eq.get('arma'), eq.get('arma2'), eq.get('escudo')) if x] + [x for x in eq.get('armaduras') or [] if x]:
        for k, r in (it.get('unicas') or {}).items():
            if k == 'couro_fervido' and it['dur'][0] > 0:
                for z in r['males']: ms[z] = max(ms.get(z, 0), r['resiste'])
            if k == 'forja_fria' and it['dur'][0] > 0: fr = max(fr, r.get('resist') or 0)
            if k == 'jura_gravada' and r.get('solturas') and not r.get('hoje'):      # (a Jura Gravada) enquanto a palavra vale, a runa solta uma vez a mais por dia: a primeira do dia é da jura, e a carga fica
                for e in F.get('encantos') or []:
                    if e['item'] is it: e['jura'] = True
    if ms: F['males'] = ms
    if fr: F['firmeza_fria'] = fr
    if p.get('coruja'): F['coruja'] = dict(p['coruja'])
    if p.get('doses_boas'): F['doses_boas'] = {b: list(v) for b, v in p['doses_boas'].items()}      # (a Cabeça e a Cauda) as doses do meio da fervura que ele leva


def na_arma(it, w):
    """(pessoas._arma) a marca que a arma traz: o fio assentado, o óleo do altar, o dente na liga, o ferro frio, a dose com dono"""
    u = it.get('unicas') or {}; un = {}
    if 'fio_assentado' in u: un['fio'] = [u['fio_assentado']['dano'] - 1, u['fio_assentado'].get('sangra')]
    if 'oleo_do_altar' in u: un['oleo'] = [u['oleo_do_altar']['golpes'], u['oleo_do_altar']['dano']]
    if 'dente_na_liga' in u: un['dente'] = [u['dente_na_liga']['especie'], u['dente_na_liga']['acerto']]
    if 'forja_fria' in u: w['magica'] = True; un.update(dict(fria=1) if u['forja_fria'].get('gasta_menos') else {})
    if isinstance(it.get('veneno'), dict) and it['veneno'].get('dono'): un['dono'] = {k: it['veneno'].get(k) for k in ('dono', 'vezes', 'sem_gosto')}
    if un: w['un'] = un


def _maldito(e): return 'sem vida' in (e.get('tracos') or ()) or 'imaterial' in (e.get('tracos') or ()) or bool(e.get('maldito'))
def golpe_acerto(f, w, e): u = (w or {}).get('un') or {}; import classe; return (u['dente'][1] if u.get('dente') and e is not None and classe._e_este(e, u['dente'][0]) else 0) + (f['coruja']['acerto'] if f.get('coruja') and (w or {}).get('distancia') and not w.get('area') else 0)      # (luta._fixo)
def golpe_pecas(e, w): u = w['un']; return (u['fio'][0] if u.get('fio') else 0) + (u['oleo'][1] if u.get('oleo') and u['oleo'][0] > 0 and _maldito(e) else 0)      # (luta._pilha) no grupo PEÇAS


def tirou(S, a, e, w):
    """(luta._golpe, com o dado já rolado) a flecha de coruja voou: gasta-se, e quem a leva não reage nesta rodada"""
    c = a['coruja']; c['n'] -= 1; a['coruja_foi'] = a.get('coruja_foi', 0) + 1
    if c.get('sem_reacao'): e['reac'] = 0
    if c['n'] <= 0: a.pop('coruja')


def golpe_feriu(S, a, e, w, dano, abriu):
    """(luta._golpe, depois do dano) o óleo do altar se gasta no que morde; na Plena, a primeira ferida que o fio assentado abre também sangra"""
    import luta
    u = w['un']
    if u.get('oleo') and u['oleo'][0] > 0 and _maldito(e): u['oleo'][0] -= 1
    if abriu and u.get('fio') and u['fio'][1] and e['estado'] == 'pe' and not luta.tem(e, 'sem vida'): q, r = u['fio'][1]; u['fio'][1] = None; luta._filete(S, e, max(1, int(dano * q)), r, f"fio:{a['nome']}"); luta.diz(S, f"    o fio assentado abre sangue em {e['nome']}")


def morde(e, mal, q):
    """o que este mal tira de quem veste o couro que aprendeu"""
    r = (e.get('males') or {}).get(mal, 0); return max(1, int(q * (1 - r))) if r and q > 0 else q


def da_luta(E, S, f, pid):
    """(ato.luta_fecha) a luta gastou: o fio assentado, os golpes do óleo, as flechas de coruja; e o feito torto que usou a única dele hoje"""
    ef = []
    for w in (f.get('arma'), f.get('arma2')):
        u = (w or {}).get('un') or {}; it = S['itens'].get(w['item']) if u else None; iid = (it or {}).get('id')
        if iid not in E['itens']['itens'] or w['item'] not in S['usadas']: continue
        un = E['itens']['itens'][iid].get('unicas') or {}
        if u.get('fio') and un.get('fio_assentado'): ef.append(['item', iid, 'unica.fio_assentado', 'poe', None])
        if u.get('oleo') and un.get('oleo_do_altar') and u['oleo'][0] != un['oleo_do_altar']['golpes']: ef.append(['item', iid, 'unica.oleo_do_altar', 'poe', dict(un['oleo_do_altar'], golpes=u['oleo'][0]) if u['oleo'][0] > 0 else None])
    ef += [['item', i, 'unica.jura_gravada', 'poe', dict(E['itens']['itens'][i]['unicas']['jura_gravada'], hoje=_dia(E))] for i in dict.fromkeys(f.get('juras_gastas') or []) if (E['itens']['itens'].get(i, {}).get('unicas') or {}).get('jura_gravada')]
    db = (_p(E, pid).get('marca') or {}).get('doses_boas') or {}; fr = {b: dict(v, n=f['doses_boas'][b][0]) if b in (f.get('doses_boas') or {}) else v for b, v in db.items()}
    if fr != db: ef.append(['pessoa', pid, 'marca.doses_boas', 'poe', {b: v for b, v in fr.items() if v['n'] > 0} or None])
    if f.get('coruja_foi'): c = _p(E, pid)['marca']['coruja']; ef.append(['pessoa', pid, 'marca.coruja', 'poe', dict(c, n=c['n'] - f['coruja_foi']) if c['n'] > f['coruja_foi'] else None])
    return ef


# ---------- a virada do dia: o que tinha prazo, vence ----------
def virada(E):
    """(o oficio.virada) a marca vencida sai da peça; a peça com a pele de alguém no forro volta para ele; o PV preso solta; a brasa apaga; o canteiro, o feitiço de verniz, a runa plantada seguem o prazo deles"""
    est = _est(); dia = _dia(E); L = E['itens']['itens']
    for i, it in list(L.items()):
        ef = []
        for k, r in list((it.get('unicas') or {}).items()):
            if k == 'jura_gravada' and r.get('hoje') and r['hoje'] < dia: ef.append(['item', i, 'unica.' + k, 'poe', {z: v for z, v in r.items() if z != 'hoje'}])      # (a soltura a mais é do dia)
            if isinstance(r.get('ate'), int) and r['ate'] < dia: ef += [['item', i, 'unica.' + k, 'poe', None]] + vence(E, i, it, k, r)
            elif k == 'forro_de_carne' and r.get('dono') != it.get('dono') and _p(E, r.get('dono')).get('estado') == 'vivo': ef += [['item', i, 'dono', 'poe', r['dono']], ['item', i, 'historia', 'junta', f"Dia {dia}: voltou, sozinha, para {_nm(E, r['dono'])}"]]
        if ef: est.aplica(E, 'mestre' if any(y[2] in ('dono', 'encanto') for y in ef) else 'virada', ef, quem=[it['dono']] if it.get('dono') else [], texto=(f"{it['nome']}: a jura vale de novo" if len(ef) == 1 and ef[0][2] == 'unica.jura_gravada' and ef[0][4] else f"{it['nome']}: o que a única pôs nela venceu") if ef[0][2] != 'dono' else f"{it['nome']} volta para quem a tem na pele")
    for q, p in list(E['gente'].items()):
        m = p.get('marca') if isinstance(p, dict) and p.get('estado') == 'vivo' else None
        if not isinstance(m, dict): continue
        ef = []; txt = []
        if m.get('pv_preso') and any(x['ate'] <= dia for x in m['pv_preso']): ef.append(['pessoa', q, 'marca.pv_preso', 'poe', [x for x in m['pv_preso'] if x['ate'] > dia] or None])
        if m.get('brasas') and any(b['ate'] < dia for b in m['brasas']): fr = [b for b in m['brasas'] if b['ate'] >= dia]; ef.append(['pessoa', q, 'marca.brasas', 'poe', fr or None])
        if m.get('coruja') and m['coruja']['ate'] < dia: ef.append(['pessoa', q, 'marca.coruja', 'poe', None])
        if _tem_curso(p): a, txt = _virada_dele(E, q, p, m); ef += a
        if ef: est.aplica(E, 'mestre' if any(y[0] == 'item' for y in ef) else 'virada', ef, quem=[q], texto=f"{p['nome']}: " + ('; '.join(txt) or 'o prazo de uma habilidade venceu'))


def vence(E, i, it, k, r):
    """a marca da peça venceu: a vaga de quem a pôs volta (o que é um de cada vez), e o que ela trazia vai embora"""
    q = r.get('de'); return (unica.solta(E, q, k) if q in E['gente'] and _num(k, (_tem(E, q, k) or (0, 0))[1]).get('por') == 'de cada vez' else []) + (_apaga_encanto(it, i, k) if r.get('encanto') is not None else [])


def _apaga_encanto(it, i, k):
    j = next((j for j, e in enumerate(it.get('encantos') or []) if e.get('unica') == k), None); return [['item', i, 'encanto', 'apaga', j]] if j is not None else []


def _virada_dele(E, q, p, m):
    """o que é da pessoa: o que estava em curso e acabou (a marcha cobra o corpo; o sinal na pegada solta a vaga), a runa que cresce, a semente que madura"""
    ef = []; txt = []; C = m.get('em_curso') or []; F = [e for e in C if not _dura(E, q, e)]
    if F:
        ef.append(['pessoa', q, 'marca.em_curso', 'poe', [e for e in C if e not in F] or None])
        for e in F:
            if e.get('paga'): ef += _marcha(E, q, 'golpe_serra', _num('golpe_serra', 0), conta=q); txt.append('a marcha acabou, e o corpo cobra')
            if _num(e['de'], 0).get('por') == 'de cada vez' and _tem(E, q, e['de']): ef += unica.solta(E, q, e['de'])
    x = _tem(E, q, 'runa_que_pega')
    if x: a, t = _brota(E, q, 'runa_que_pega', x[2], dia=True); ef += a; txt += t
    x = _tem(E, q, 'semente_guardada')
    if x and m.get('canteiros'): a = _semente(E, q, 'semente_guardada', x[2], vira=True); ef += a; txt += ['alguém colheu o canteiro que ele não visitou'] if a else []
    return ef, txt


def bloco(E, pid, esforco, dorme, ef=()):
    """(corpo.bloco) o que está em curso muda no corpo, neste bloco: a fome e o cansaço que não sobem, a promessa que descansa o pé, o chão que vale cama (e a beirada, que não), a cama de quem velou"""
    C = _curso(E, pid); m = _p(E, pid).get('marca') or {}; ganha = lambda z: sum(y[4] for y in ef if y[:2] == ['pessoa', pid] and y[2] == z and y[3] == 'soma' and y[4] > 0); out = []
    if any(e.get('sem_fome') for e in C) and ganha('fome'): out.append(['pessoa', pid, 'fome', 'soma', -ganha('fome')])
    if any(e.get('sem_cansaco') for e in C): out += [['pessoa', pid, z, 'soma', -ganha(z)] for z in ('sono', 'cansaco') if ganha(z)]
    elif ganha('cansaco') and not dorme:
        x = min((e['cansaco'] for e in C if e.get('cansaco', 0) < 0), default=0); q = min(ganha('cansaco'), int(-x * (_agora(E) + 1)) - int(-x * _agora(E)))      # meio por bloco é um a cada dois
        if q > 0: out.append(['pessoa', pid, 'cansaco', 'soma', -q])
    if dorme == 'chao' and any(e.get('cama') for e in C): out += [['pessoa', pid, 'sono', 'soma', M.SONO_CAMA - M.SONO_CHAO], ['pessoa', pid, 'cansaco', 'soma', M.CANSACO_CAMA - M.SONO_CHAO]]
    if dorme == 'chao' and any(e.get('beirada') for e in C): out.append(['pessoa', pid, 'sono', 'soma', -M.SONO_CHAO // 2])
    if dorme == 'cama' and m.get('velou') is not None and _dia(E) - m['velou'] <= 1: out += [['pessoa', pid, 'sono', 'soma', -(M.SONO_CAMA // 2)], ['pessoa', pid, 'cansaco', 'soma', -(M.CANSACO_CAMA // 2)]]      # a noite na bancada: a cama do dia seguinte cura pela metade
    return out
