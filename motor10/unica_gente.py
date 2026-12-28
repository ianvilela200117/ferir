# MOTOR 10 — AS HABILIDADES ÚNICAS DA GENTE (a etapa 310, a parte 10): a fala, o preço, a cura, a manha, o sono, o estudo, a magia de fora da luta. O núcleo é o unica.py; os números, dados/unicas.
"""AS PORTAS que o fala.py, o mercado.py, o manha.py, o corpo.py, o ato.py, o alquimia.py (beber) e o magia_mundo.py chamam. Quem não tem classe passa por elas sem mudar nada (o unica.mod
devolve 0). Quem faz uma única daqui registra a função: a que se usa por comando (`python3 unica.py usa CHAVE [alvo=...]`), `@unica.faz('pecado_contado')` `def _f(E, pid, k, n, **x)` → o texto à
mesa (ela mesma aplica o evento, com os efeitos do unica.gasta no MESMO evento); a passiva, `@unica.passiva('cara_briga', 'fala')` `def _f(E, p, n, **x)` → o que soma. O uso pequeno NA LUTA
(luta_numeros) é `@unica.faz(chave, onde='luta')`: a forma é a do unica_luta.py.

COMO ESTE MÓDULO SE DIVIDE
  as portas (o que os scripts chamam) · as ordens (COMANDOS: o script, a palavra → a única) · a dívida e a palavra (marca.u_deve: o prazo cobra sozinho na virada) · o que se leva à luta
  (marca.u_*, e F['da_gente']) · as que são da luta mesmo (a Hora Emprestada, as Gotas...)
A VERDADE que uma única tira de alguém o motor não inventa: diz ao Mestre (SÓ O MESTRE) qual é a pergunta e que a resposta é verdadeira; à mesa vai só que ela foi feita."""
import json, math, sys
import unica
import tabelas as T
import tabelas_mundo as M


# ---------- AS AJUDAS ----------
def _p(E, pid): return E['gente'].get(pid) or {}
def _nm(E, q): return (E['gente'].get(q) or {}).get('nome') or str(q)
def _classe(p): return bool(p and (p.get('classe') or p.get('classe2')))
def _dia(E): return E['relogio']['dia']
def _marca(p, k): return (p.get('marca') or {}).get(k)
def _virg(x): return f'{x:g}'.replace('.', ',')
def _s(n, um, muitos): return um if n == 1 else muitos
def _lista(v): return [x for x in str(v or '').split(',') if x]
def _pct(x): return f'{round(100 * x)}%'


def _num(E, p, chave):
    """os números do degrau, se a pessoa tem a habilidade acesa (None: não tem)"""
    x = unica.tem(p, chave, E) if _classe(p) else None; return x[2] if x else None


def _gente(E, pid, alvo, longe=False):
    """a pessoa viva que está junto (longe=True: em qualquer lugar)"""
    import estado
    if not alvo: sys.exit('diga quem (o id da pessoa). Nada mudou.')
    q = E['gente'].get(alvo)
    if not isinstance(q, dict): sys.exit(f'não há a pessoa "{alvo}". Nada mudou.')
    if q['estado'] != 'vivo': sys.exit(f"{q['nome']} {estado.morte_diz(E, q)}. Nada mudou.")
    if not longe and estado.onde(E, alvo) != estado.onde(E, pid): sys.exit(f"{q['nome']} não está com {_nm(E, pid)}. Nada mudou.")
    return q


def _ids(E, pid, v, quantos, eu=True):
    """a lista de gente de uma ordem (`ids=a,b`; vazia: ele mesmo), todos juntos, até `quantos`"""
    ids = list(dict.fromkeys(_lista(v))) or ([pid] if eu else [])
    if len(ids) > quantos: sys.exit(f"são no máximo {quantos} {_s(quantos, 'pessoa', 'pessoas')} neste degrau (vieram {len(ids)}). Nada mudou.")
    for q in ids: _gente(E, pid, q)
    return ids


def _blocos(E, pid, n, ef, texto, tipo='habilidade', esforco='leve', com=(), dorme=None, quem=()):
    """o ato de uma única: `n` blocos (0: não gasta tempo), com os efeitos no PRIMEIRO evento (o preço e o feito são um só). Recusa se o corpo não deixou; devolve por que parou (ou None)"""
    import estado, ato
    n = int(math.ceil(n or 0))
    if not n:
        estado.sem_luta(E); estado.aplica(E, tipo, ef, onde=estado.onde(E, pid), quem=list(dict.fromkeys([pid, *com, *quem])), texto=texto); return None
    feitos, pq = ato.passa(E, pid, n, tipo, esforco=esforco, dorme=dorme, mais=lambda i: ef if i == 0 else [], com=tuple(c for c in com if c != pid), texto=texto)
    if not feitos: sys.exit(f'{_nm(E, pid)} não o faz agora: {pq}. Nada mudou.')
    return pq


def _parou(pq, ponto='.'): return f'{ponto} PAROU: {pq}' if pq else ponto      # (ponto='': o texto antes já fechou a frase)


def _mestre(E, txt):
    """a linha que é só do Mestre: vai às notas do turno (o SÓ O MESTRE da MESA), e a saída a repete com o rótulo"""
    t = f'(só o Mestre) {txt}'; L = E.setdefault('turno', {}).setdefault('notas', [])
    if t not in L: L.append(t)
    return f'SÓ O MESTRE: {txt}'


def _verdades(E, pid, q, n, de_quem, resta=''):
    """as `n` verdades que uma única tirou: o motor não as inventa. A pergunta é do jogador; a resposta, do Mestre, e é verdadeira"""
    return _mestre(E, f"{_nm(E, pid)} tem direito a {n} {_s(n, 'verdade', 'verdades')} de {de_quem} ({q}): o jogador pergunta, e a resposta é VERDADEIRA (ou \"não sei\", se quem responde não sabe){resta}.")


def _povoado(E, lid):
    """há gente no lugar (praça, feira, taverna)?"""
    l = E['lugares'].get(lid) or {}; return bool(l.get('pop')) or any(isinstance(q, dict) and q.get('lugar') == lid and q.get('estado') == 'vivo' and not q.get('jogador') for q in E['gente'].values()) and l.get('tipo') in M.POVOADOS


def _moradores(E, lid, menos=()):
    return sorted(q for q, x in E['gente'].items() if isinstance(x, dict) and x.get('estado') == 'vivo' and x.get('lugar') == lid and not x.get('jogador') and q not in menos)


def _lembra(E, quem, de, txt, peso):
    """a memória de quem fica (o gente.lembra: ela e o afeto); de quem não é pessoa do mundo, nada"""
    import gente
    return gente.lembra(E, quem, de, txt, peso)


def _noticia(E, onde, txt, peso=1, tags=(), quem=None, ja=()):
    import noticias
    return noticias.nova(E, onde, txt, peso, tags, quem=quem, ja=list(ja))


def _u(p, k):
    """a marca u_<k> que ainda vale (as que trazem `ate` acabam nesse bloco; as de `ate_dia`, no fim desse dia: quem chama passa o p de agora)"""
    v = _marca(p, 'u_' + k); return v if isinstance(v, dict) else None


def _vale(E, v): 
    import estado
    return bool(v) and (v.get('ate') is None or estado.agora(E) < v['ate']) and (v.get('ate_dia') is None or _dia(E) <= v['ate_dia'])


def _poe(pid, k, v): return ['pessoa', pid, 'marca.u_' + k, 'poe', v]


# ==================== AS PASSIVAS ====================
# ---------- a fala ----------
@unica.passiva('cara_briga', 'fala')
def _cara_briga(E, p, n, jeito=None, margem=None, **x):
    """a Cara de Briga: soma no jeito duro; e, com a margem (o `ofende` pergunta), diz se a falha pequena não ofende"""
    if jeito != 'duro': return 0
    if margem is None: return n['soma']
    return 1 if n.get('falhou_nao_ofende_por') and margem >= -n['falhou_nao_ofende_por'] else 0


SOLDADO = ('guarda', 'capitão', 'aventureiro')
NOBREZA = ('senhor', 'nobre', 'mestre de guilda', 'mercador')
@unica.passiva('ps_voz_tropa', 'fala')
def _voz_tropa(E, p, n, com=None, **x):
    return n['soma'] if com and (com.get('papel') in SOLDADO or com.get('grau_oficio') == 'soldado' or com.get('companheiro')) else 0


@unica.passiva('ps_nome_abre', 'fala')
def _nome_abre(E, p, n, com=None, **x):
    """nobre e guilda que conhecem a marca: os do reino por onde o nome dele já andou (a fama que não é zero), ou quem se lembra dele"""
    if not com or com.get('papel') not in NOBREZA: return 0
    conhece = any((p.get('fama') or {}).values()) if isinstance(p.get('fama'), dict) else bool(p.get('fama'))
    return n['soma'] if conhece or com.get('memoria') else 0


# ---------- o preço ----------
@unica.passiva('boca_de_praca', 'venda')
def _boca_de_praca(E, p, n, it=None, **x): return n['preco'] if it else 0


@unica.passiva('ps_marca_vista', 'venda')
def _marca_vista(E, p, n, it=None, pid=None, **x):
    return n['preco'] if it and any(isinstance(e, dict) and e.get('feito_por') == pid for e in it.get('encantos') or []) else 0


@unica.passiva('preco_outro', 'preco_vizinho')
def _preco_outro(E, p, n, **x): return n['lugares']


def vizinhos(E, pid, bem):
    """(mercado.diz_preco) o Preço do Outro Lado: quanto o bem vale hoje nos lugares vizinhos, dos mais perto aos mais longe"""
    import mercado
    p = _p(E, pid); k = unica.mod(E, p, 'preco_vizinho')
    if not k: return balcao_diz(E, pid)
    d = [(x, l) for x, l in _perto(E, p['lugar']) if mercado.tem_mercado(E, l)]
    L = [f"{E['lugares'][l]['nome']} {mercado._n(mercado.preco(E, l, bem))} (tem {mercado._m(E['lugares'][l]['estoque'].get(bem, 0))})" for x, l in d[:int(k)]]
    return balcao_diz(E, pid) + (f"\n  do outro lado (o Preço do Outro Lado): {', '.join(L)}" if L else '')


def _perto(E, lid):
    """[(blocos de estrada, o lugar povoado)] a que se chega pelas estradas abertas, do mais perto ao mais longe"""
    import regiao, heapq
    G = regiao.grafo(E); d = {lid: 0}; fila = [(0, lid)]
    while fila:
        x, l = heapq.heappop(fila)
        if x > d[l]: continue
        for y, _, bl, ab in G.get(l, []):
            if ab and x + bl < d.get(y, 1e9): d[y] = x + bl; heapq.heappush(fila, (d[y], y))
    return sorted((x, l) for l, x in d.items() if l != lid)


# ---------- a manha ----------
@unica.passiva('cara_na_multidao', 'escondido')
def _cara_na_multidao(E, p, n, onde=None, **x): return n['escondido'] if _povoado(E, onde or p.get('lugar')) else 0


@unica.passiva('mao_bolso', 'achar')
def _mao_bolso(E, p, n, **x): return n['soma']


@unica.passiva('olho_sentinela', 'notar')
def _olho_sentinela(E, p, n, teste=None, onde=None, **x):
    """só notar a emboscada (não o escutar), no lugar onde mora ou na estrada que sai dele"""
    if teste != 'atencao': return 0
    l = onde or p.get('lugar'); return n['soma'] if l == p.get('lugar') or p.get('lugar') in ((E['lugares'].get(l) or {}).get('ponta') or []) else 0


# ---------- a cura ----------
@unica.passiva('cha_cama', 'repouso')
def _cha_cama(E, p, n, **x): return n['repouso_dias']


@unica.passiva('mao_firme', 'repouso')
def _mao_firme(E, p, n, **x): return n['repouso_dias']


@unica.passiva('dose_medida', 'doses_dia')
def _dose_medida(E, p, n, so_le=False, **x): return n['le'] if so_le else n.get('doses_a_mais') or 0


@unica.passiva('ps_couro_grosso', 'ferida_leve')
def _couro_grosso(E, p, n, **x): return n['dias_vezes']


@unica.passiva('ps_frio_estanca', 'filete')
def _frio_estanca(E, p, n, **x): return n['fecha_filete']


# ---------- a magia ----------
@unica.passiva('mao_casa', 'mana_menos')
def _mao_casa(E, p, n, feitico=None, **x): return n['mana_menos'] if feitico in ('bênção', 'benzer') else 0


@unica.passiva('ps_trad_mana', 'mana_menos')
def _trad_mana(E, p, n, feitico=None, **x):
    f = T.FEITICOS.get(feitico) or {}
    return n['mana_menos'] if 1 <= f.get('grau', 0) <= n['grau_max'] and f.get('de') in ('todas', p.get('tradicao') or _tradicao(p)) else 0


def _tradicao(p):
    """a tradição de quem tem a classe do caminho dela e ainda não a escolheu"""
    c = str((p.get('classe') or {}).get('chave') or ''); return next((t for t in T.TRADICOES if t in c.split(':')), None)


@unica.passiva('ps_pacto_selo', 'divida_espera')
def _pacto_selo(E, p, n, **x): return n['dias']


@unica.passiva('pedra_lembra', 'grava')
def _pedra_lembra(E, p, n, grau=1, mat=None, pede=None, **x):
    """a Pedra que Lembra: (a essência, os blocos) da gravação de um feitiço de grau 1 (até o grau 2, na Plena): um bloco a menos; se já é um só, a essência cai"""
    if not 1 <= grau <= (n.get('grau_max') or 1): return mat, pede
    if pede > 1: return mat, pede - n['blocos_menos']
    v = n['essencia_vezes']; return {k: max(1, math.ceil(q * v)) for k, q in (mat or {}).items()}, pede


def gravacao(E, pid, f, mat, pede):
    """(encanto.gravar) a essência e os blocos que a gravação do feitiço `f` pede"""
    return grava_menos(E, pid, f, mat, pede - (_rem(E, _p(E, pid), 'encanto').get('v') or 0))


def grava_menos(E, pid, f, mat, pede):
    """a conta da Pedra que Lembra, na peça e na pedra de feitiço (bancada.pedra_pede)"""
    n = _num(E, _p(E, pid), 'pedra_lembra'); return _pedra_lembra(E, _p(E, pid), n, T.FEITICOS[f]['grau'], mat, pede) if n else (mat, pede)


@unica.passiva('runa_volta', 'soltura')
def _runa_volta(E, p, n, **x): return dict(voltas=n['solturas_mais'], forca=n['forca'], mana=n['mana_custa'])


@unica.passiva('ps_arc_truque', 'nasce')
def _arc_truque(E, p, n, **x):
    """(quantos feitiços a classe lhe deu, até que grau)"""
    return n['feiticos'], n['grau_max']


@unica.passiva('mau_olhado', 've')
def _mau_olhado(E, p, n, pid=None, **x):
    """o que ele sente das maldições de quem está no mesmo lugar (`casas`: no lugar): que há alguém; quem é; quem é e o tipo"""
    if not n.get('casas') and n['sente'].startswith('que há'): return ''
    import estado
    lid = estado.onde(E, pid); L = [(x['nome'], m) for q, x in sorted(E['gente'].items()) if q != pid and isinstance(x, dict) and x.get('estado') == 'vivo' and estado.onde(E, q) == lid for m in x.get('maldicoes') or [] if isinstance(m, dict)]
    if not L: return ''
    if n['sente'] == 'que há alguém': return 'há aqui alguém com maldição que anda'
    if n['sente'] == 'quem é': return 'maldição que anda em ' + ', '.join(sorted({a for a, _ in L}))
    return 'maldição que anda em ' + ', '.join(sorted({f"{a} (de {m.get('tipo')})" for a, m in L}))


@unica.passiva('olho_runa', 've')
def _olho_runa(E, p, n, it=None, **x):
    """o encanto na peça dos outros: se há; o encanto e o grau; e se está carregado"""
    import estado
    en = [e for e in it.get('encantos') or [] if isinstance(e, dict)]
    if not en: return 'sem encanto'
    if n['le'] == 'se há encanto': return 'há encanto'
    return ', '.join(f"{T.nome_feitico(e['feitico'])}, grau {e['grau']}" + (('' if 'carregado' not in n['le'] else ', carregado' if estado.encanto_carregado(E, e) else ', gasto')) for e in en)


def _ve(E, pid):
    """(a MESA) o que as passivas de ver mostram AGORA, sem dado"""
    p = _p(E, pid); L = []
    n = _num(E, p, 'mau_olhado'); t = _mau_olhado(E, p, n, pid=pid) if n else ''
    if t: L.append(f'O Sente o Mau-Olhado: {t}.')
    return L


# ==================== AS PORTAS ====================
# ---------- A FALA (fala.py) ----------
FALA = {}                   # o MODO deste comando (a cara emprestada, a letra miúda): o main do fala.py o põe antes de contar e de pedir, e as duas contas saem iguais


def fala(E, p, o, jeito, degrau, caminho=None, ameaca=False):
    """[(o que a mesa lê, quanto)] do que as únicas somam neste pedido (o: quem ouve, ou None). As passivas, uma a uma, dentro do teto do gancho"""
    L = []; teto = unica.GANCHOS['fala'][1]
    if _classe(p):
        unica._dominios(); fs = unica.PASSIVAS.get('fala') or {}
        for h, g, n, _ in unica.de(p, E):
            v = min(teto, fs[h['chave']](E, p, n, com=o, jeito=jeito, degrau=degrau, caminho=caminho, ameaca=ameaca)) if h['chave'] in fs else 0
            if v: L.append((h['nome'], v)); teto -= v
    if _vale(E, _u(p, 'boca')): L.append(('a palavra na boca', -4))      # quem guarda o feitiço na boca quase não fala
    return L + _soma_fala(E, p, o) + [x for x in FALA.get('soma') or []]


def ofende(E, p, jeito, margem):
    """o pedido que falhou ofende? (False: a classe segura; só diz "não")"""
    n = _num(E, p, 'cara_briga'); return not (n and _cara_briga(E, p, n, jeito=jeito, margem=margem))


def falou(E, pid, ouvinte, c, fx, ef):
    """(fala.pede) antes do evento: fx é 'bem', 'preco', 'nao' ou 'ofende' → o que a mesa lê a mais"""
    f = FALA.get('falou'); return f(E, pid, ouvinte, c, fx, ef) or '' if f else ''


def quais(E, p, g, **x):
    """[(a passiva, quanto)] do que soma no gancho: a mesa diz o nome ao lado da conta"""
    if not _classe(p): return []
    unica._dominios(); fs = unica.PASSIVAS.get(g) or {}; return [(h['nome'], v) for h, _, n, _ in unica.de(p, E) if h['chave'] in fs for v in (fs[h['chave']](E, p, n, **x),) if v]


def _parcelas(L, vez=1, un=''): return f" ({', '.join(f'{nm} +{_virg(round(vez * v, 2))}{un}' for nm, v in L)})" if L else ''


# ---------- O PREÇO (mercado.py): entra DENTRO do teto da casa, e com outro bônus de preço vale o maior ----------
VENDA = {}                  # o MODO desta venda (o papel, o orvalho, o quente...): {preco: pontos na parte, sem_fartura, vendeu: a função}


def parte(E, pid, it=None, lid=None, bem=None): return _parte(E, pid, it, lid, bem)[0]
def _parte(E, pid, it=None, lid=None, bem=None):
    """(os pontos a mais, ou a menos, na parte que a loja paga: a peça `it`, ou o bem; o motivo). A maior das passivas e do modo desta venda; o modo que tira (o papel, o quente) tira por cima"""
    p = _p(E, pid); q = VENDA.get('preco') or 0; m = _hoje_de(E, p, 'lido'); s = ((_u(p, 'selo') or {}).get('P') or {}).get((it or {}).get('id')); t = unica.GANCHOS.get('venda', ('soma', None))[1]
    L = [(min(v, t) if t is not None else v, nm) for nm, v in quais(E, p, 'venda', it=it, lid=lid, bem=bem, pid=pid)]
    if m and m['quem'] == _mercador(E, lid or p['lugar']): L.append((m['preco'], 'Ler o Bolso'))      # o mercador lido hoje
    if s: L.append((s['preco'], 'o Sinete de Mestre'))       # a peça selada
    L.append((_rem(E, p, 'comércio').get('v') or 0, 'o remate do comércio'))      # o dia em que a única dele pegou
    X = __import__('ganchos').cada('passiva', E, p, 'venda', dict(it=it, lid=lid, bem=bem, pid=pid)); bom = sum(x for x in X if x > 0); mau = sum(x for x in X if x < 0)      # (variedade) as passivas de fora da classe
    if bom: L.append((min(bom, t) if t is not None else bom, 'o que se diz da mão dele'))      # (variedade) o que põe disputa o maior, como as outras
    v, nm = max(L); r = (v, nm) if q >= 0 and v >= q else (q, None) if q >= 0 else (v + q, nm)      # (variedade) r
    return (r[0] + mau, f'{r[1]}, menos o que se diz dele' if r[1] and r[0] > 0 else 'o que se diz dele') if mau else r      # (variedade) o que tira sai por fora do maior: quem tem passiva de classe também o perde


def compra(E, pid):
    """a fração a menos no que ele paga à loja: a maior das passivas e da Moeda de Esmola dada aqui"""
    p = _p(E, pid); e = (_u(p, 'esmola') or {}).get(p.get('lugar')); return max(unica.mod(E, p, 'compra'), e['compra'] if e and _dia(E) < e['ate'] else 0, _rem(E, p, 'comércio').get('v') or 0)


def vendeu(E, pid, o_que, prata, ef):
    """(mercado.vender, vender_cesta, vender_peca) antes do evento da venda: o_que é o bem, a cesta {bem: quanto} ou a peça (dict) → o que a mesa lê a mais"""
    p = _p(E, pid); f = VENDA.get('vendeu'); t = f(E, pid, o_que, prata, ef) or '' if f else ''
    if not (_classe(p)): return t
    v, nm = _parte(E, pid, **(dict(it=o_que) if isinstance(o_que, dict) and o_que.get('id') else {})); t += _parcelas([(nm, v)], 100, ' ponto, até o teto da casa' if v <= 0.01 else ' pontos, até o teto da casa') if nm and v > 0 else ''
    if _num(E, p, 'moeda_de_esmola'): ef.append(_poe(pid, 'vendido', dict(dia=_dia(E), prata=_hoje_de(E, p, 'vendido').get('prata', 0) + prata)))      # a décima do dia
    if isinstance(o_que, dict) and o_que.get('id'): t += _selo_vendeu(E, pid, o_que, ef)
    n = _num(E, p, 'sabor_comercio')
    if n and _sabor_vale(E, p, 'comercio', n): ef.append(_sabor_gasta(E, pid, 'comercio')); t += ' (a Conta de Cabeça: a venda valeu mais)'
    return t


SIM_MAX = 0.95              # (fala.conta) a chance de um pedido, com a ajuda da única, para aqui: quem já passava disso sem ela, passa


# ---------- A MANHA (manha.py) ----------
MANHA = {}                  # o que o ato de agora soma no teste (o caixote da feira, o telhado)


def manha_diz(E, p, teste):
    """[(a passiva, quanto)] que o personagem lê no dado do ladino (o dos outros não vai à mesa)"""
    return quais(E, p, 'achar' if teste == 'achar' else 'notar' if teste in ('atencao', 'escutar') else teste, teste=teste, onde=MANHA.get('onde')) if p.get('jogador') else []


def manha(E, p, teste, **x):
    """o que as passivas e o ato de agora somam no teste do ladino"""
    g = 'escondido' if teste == 'escondido' else 'achar' if teste == 'achar' else 'notar' if teste in ('atencao', 'escutar') else teste
    v = unica.mod(E, p, g, teste=teste, onde=MANHA.get('onde'), **x) + (MANHA.get(teste) or 0)
    f = _u(p, 'feira'); r = _rem(E, p, 'manha'); v += r['v'] if teste == 'escondido' and r and r['b'] == _agora(E) else 0; v += (_rem(E, p, 'tiro').get('v') or 0) if g in ('achar', 'notar') else 0      # (os remates da manha e do tiro)
    return v + (f['soma'] if teste == 'escondido' and _vale(E, f) else 0)      # Olha a Freguesia: a praça olha para quem grita


# ---------- A CURA, O SONO E O REPOUSO (corpo.py, ato.py, alquimia.beber, magia_mundo.tratar) ----------
def dias_ferida(p, f, dias): return max(1, dias * (unica.mod(None, p, 'ferida_leve', f=f) or 1)) if not f.get('grave') else dias      # os dias de repouso que esta ferida pede
def trata(E, pid, q): return unica.mod(E, _p(E, pid), 'repouso', em=q) + (TRATA.get('dias') or 0) + cura_dele(E, pid)      # os dias de repouso a mais do tratamento


def doses(E, pid, q): return int(unica.mod(E, _p(E, pid), 'doses_dia', em=q))      # a dose a mais que o corpo aguenta de quem a preparou


# ---------- A MAGIA DE FORA DA LUTA (magia_mundo.py) ----------
def mana(E, p, f, custo): return max(1, custo - unica.mod(E, p, 'mana_menos', feitico=f)) if custo else custo      # a Mana que o feitiço custa fora da luta (nunca menos de 1)

def mana_diz(E, pid, f): return ''.join(f' ({nm}: −{v} de Mana)' for nm, v in quais(E, _p(E, pid), 'mana_menos', feitico=f) if _p(E, pid).get('jogador') and T.FEITICOS.get(f, {}).get('mana', 2) > 1)


def divida(E, pid, passou, limite):
    """(magia_mundo.virada) a dívida passou do limite nesta virada: True, espera (o Selo de Sangue dá os dias dele, contados do primeiro)"""
    p = _p(E, pid); d = unica.mod(E, p, 'divida_espera')
    if not d: return False
    import estado
    m = _u(p, 'selo')
    if not m or m.get('ult') != _dia(E) - 1 and m.get('ult') != _dia(E): m = dict(desde=_dia(E), ult=_dia(E))
    if _dia(E) - m['desde'] >= d: return False
    estado.aplica(E, 'virada', [_poe(pid, 'selo', dict(m, ult=_dia(E)))], onde=estado.onde(E, pid), quem=[pid], texto=f"o Selo de Sangue de {p['nome']} segura a dívida mais um dia"); return True


# ==================== AS ORDENS ====================
import contextlib


@contextlib.contextmanager
def _modo(D, **k):
    """o modo de UM comando (a venda por papel, o pedido com outra cara): entra, vale para as contas deste ato, e sai"""
    a = dict(D); D.clear(); D.update(k)
    try: yield
    finally: D.clear(); D.update(a)


def _paga_materia(E, pid, nome, q, k=''):
    """os efeitos de `q` da matéria `nome` da carga (a mais barata que há), ou a recusa"""
    b = unica.acha_materia(_p(E, pid), nome, q)
    if not b: sys.exit(f"{k + ': ' if k else ''}pede {q} de {nome} na carga. Nada mudou.")
    return [['pessoa', pid, 'carga.' + b, 'soma', -q]]


def _cura(E, q, frac):
    """(os efeitos, quanto) de devolver `frac` do PV máximo dentro do teto de cura do dia (metade do PV máximo, poção e feitiço somados)"""
    import estado
    b = _p(E, q); mx = estado.pv_max(b); teto = max(0, int(mx * T.CURA_TETO) - estado.hoje(E, b, 'curado')); v = max(0, min(math.ceil(mx * frac), teto, mx - b['pv']))
    return ([['pessoa', q, 'pv', 'soma', v], ['pessoa', q, 'marca.curado', 'poe', dict(dia=_dia(E), n=estado.hoje(E, b, 'curado') + v)]] if v else []), v


def _repousa(E, q, dias, i=None):
    """(os efeitos, quantas saram) de `dias` dias de repouso nas feridas de alguém (ou só na ferida `i`): pela conta do corpo; a maldição do passo 4 não deixa sarar"""
    import corpo
    b = _p(E, q)
    if not dias or not b.get('feridas') or corpo.passo_maldicao(b) >= M.MALDICAO_SEM_SARAR: return [], 0
    if i is None: ef = corpo._repouso(b, q, dias)
    else:
        f = b['feridas'][i]; ef = [['ferida', q, 'repousa', dias, i]] + ([['ferida', q, 'sara', i]] if f['repouso'] + dias >= corpo.dias_ferida(b, f) else [])
    return ef, sum(1 for x in ef if x[2] == 'sara')


def _ferida_diz(f): return f"a ferida {'grave ' if f.get('grave') else ''}{__import__('caca').NA_PARTE.get(f.get('parte'), 'no corpo')}"


# ---------- COMUNS E INCOMUNS ----------
@unica.faz('emplastro_mascado')
def _emplastro(E, pid, k, n, alvo=None, **x):
    """`cura.py emplastro PACIENTE`: a erva mascada: o PV dentro do teto do dia, e o repouso que ela adianta"""
    b = _gente(E, pid, alvo); ef = unica.gasta(E, pid, k, alvo=alvo); c, v = _cura(E, alvo, n['cura_pct']); r, sara = _repousa(E, alvo, n['repouso_dias'])
    if not c and not r: sys.exit(f"{b['nome']} não tem ferida aberta nem PV a devolver (ou o teto de cura do dia já foi). Nada mudou.")
    _blocos(E, pid, 0, ef + c + r, f"{_nm(E, pid)} põe o emplastro mascado em {b['nome']}", 'cura', quem=[alvo])
    return f"{_nm(E, pid)} masca a folha e põe na ferida de {b['nome']}: PV +{v} ({_p(E, alvo)['pv']})" + (f", e {_virg(n['repouso_dias'])} dia de repouso nas feridas" + (f": {sara} {_s(sara, 'sara', 'saram')}" if sara else '') if r else '') + '.'


@unica.faz('mal_em_mim')
def _mal_em_mim(E, pid, k, n, alvo=None, o_que=None, **x):
    """`magia_mundo.py mal PACIENTE [o_que=ferida|maldição]`: puxa para si uma ferida leve (com o repouso que o degrau poupa), ou faz a maldição recuar um passo"""
    b = _gente(E, pid, alvo); p = _p(E, pid)
    if alvo == pid: sys.exit('o mal já é dele: puxa-se o de outro. Nada mudou.')
    ef = unica.gasta(E, pid, k, alvo=alvo); i = next((i for i, f in enumerate(b.get('feridas') or []) if n['ferida_fora'] == 'leve' and not f['grave']), None)
    ms = [m for m in b.get('maldicoes') or [] if isinstance(m, dict) and m.get('passo', 1) > 1]
    if o_que in ('maldição', 'maldicao') or i is None:
        if not n.get('maldicao_recua'): sys.exit(f"{b['nome']} não tem ferida leve, e a maldição só recua na Plena. Nada mudou.")
        if not ms: sys.exit(f"{b['nome']} não tem ferida leve, nem maldição acima do primeiro passo. Nada mudou.")
        m = max(ms, key=lambda m: m['passo']); peso = math.ceil(4 * n['divide']); ef += [['maldicao', alvo, m['id'], 'passo', -n['maldicao_recua']], ['pessoa', pid, 'cansaco', 'soma', peso]]
        _blocos(E, pid, 0, ef, f"{p['nome']} põe a mão na testa de {b['nome']}", 'cura', quem=[alvo])
        return f"{p['nome']} puxa um passo da maldição de {b['nome']}, e fica com o peso dele: cansaço +{peso}."
    f = b['feridas'][i]; import corpo; dias = corpo.dias_ferida(p, dict(f, repouso=0)); poupa = round((1 - n['divide']) * dias, 1); j = len(p.get('feridas') or [])
    ef += [['ferida', alvo, 'sara', i], ['ferida', pid, 'abre', f['parte'], False]] + ([['ferida', pid, 'repousa', poupa, j]] if poupa else [])
    _blocos(E, pid, 0, ef, f"{p['nome']} põe a mão na testa de {b['nome']} e fica com {_ferida_diz(f)}", 'cura', quem=[alvo])
    return f"{p['nome']} puxa para si {_ferida_diz(f)} de {b['nome']}: a dele fecha; a que abre em {p['nome']} pede {_virg(dias - poupa)} dias de repouso."


# o que se leva à luta: marca.u_<nome>, com `ate` (o bloco) ou `ate_dia`; o lutador() a põe no F['da_gente'], e a volta() a gasta
def _amanhece(E): return _dia(E) * M.BLOCOS_DIA + 1        # o bloco em que o dia seguinte clareia (a madrugada é o bloco 0)


@unica.faz('risco_giz')
def _risco_giz(E, pid, k, n, peca=None, que=None, **x):
    """`encanto.py giz PEÇA brasa|pedra|luz` (na Plena, também um feitiço de grau 1 que ele saiba): um bloco, e o traço dura até a próxima luta ou até amanhecer"""
    import estado
    it = E['itens']['itens'].get(peca) or sys.exit(f'não há o item "{peca}" no Livro de Itens. Nada mudou.'); dono = it.get('dono')
    if dono not in E['gente']: sys.exit(f"{it['nome']} não tem dono: o giz vai na peça de alguém. Nada mudou.")
    _gente(E, pid, dono)
    if it['tipo'] not in ('arma', 'armadura', 'escudo'): sys.exit('o giz risca arma, armadura ou escudo. Nada mudou.')
    op = n['opcoes']; f = {'fogo': 'brasa'}.get(que, que)
    if f in op: o = dict(op[f])
    elif f in T.FEITICOS and n.get('grau_max') and 1 <= T.FEITICOS[f]['grau'] <= n['grau_max']:
        if f not in (_p(E, pid).get('feiticos') or []): sys.exit(f"{_nm(E, pid)} não sabe {T.nome_feitico(f)}. Nada mudou.")
        o = dict(feitico=f, grau=T.FEITICOS[f]['grau'])
    else: sys.exit(f"o risco é um de: {', '.join(op)}{' (ou um feitiço de grau 1 que ele saiba)' if n.get('grau_max') else ''}. Nada mudou.")
    ef = unica.gasta(E, pid, k); m = {i: v for i, v in (_u(_p(E, dono), 'giz') or {}).items() if _vale(E, v)}; m[peca] = dict(o, que=f, de=pid, ate=_amanhece(E))      # um risco por peça: o novo apaga o velho
    pq = _blocos(E, pid, n['blocos'], ef + [_poe(dono, 'giz', m)], f"{_nm(E, pid)} risca {f} a giz em {it['nome']}", 'encantar')
    diz = {'brasa': f"o primeiro golpe que ferir abre um filete de fogo ({_pct(o['queima'][0])} do que tirou, por {o['queima'][1]} rodadas)" if o.get('queima') else '', 'pedra': f"o primeiro golpe levado tira {_pct(o.get('reduz', 0))} menos", 'luz': 'o escuro não pesa em quem a leva'}.get(f, 'quem a leva solta o feitiço uma vez, na luta')
    return f"{_nm(E, pid)} risca {f} em {it['nome']}: {diz}. Vale até a próxima luta, ou até amanhecer" + _parou(pq)


@unica.faz('palavra_na_boca')
def _palavra_na_boca(E, pid, k, n, feitico=None, **x):
    """`magia_mundo.py guarda FEITIÇO`: paga a Mana agora; na luta a palavra sai sem gastar ação (`fazer solta em ALVO`)"""
    import estado
    p = _p(E, pid); f = feitico
    if f not in (p.get('feiticos') or []): sys.exit(f"{p['nome']} não sabe \"{f}\". Nada mudou.")
    if not 1 <= T.FEITICOS[f]['grau'] <= n['grau_max']: sys.exit(f"guarda-se na boca feitiço de grau 1{' ou 2' if n['grau_max'] > 1 else ''}. Nada mudou.")
    if _vale(E, _u(p, 'boca')): sys.exit(f"{p['nome']} já tem {T.nome_feitico(_u(p, 'boca')['f'])} na boca: uma palavra por vez. Nada mudou.")
    c = mana(E, p, f, T.FEITICOS[f]['mana'])
    if estado.mana(p) < c: sys.exit(f"{T.nome_feitico(f)} custa {c} de Mana; {p['nome']} tem {estado.mana(p)}. Nada mudou.")
    ate = estado.agora(E) + M.BLOCOS_DIA if n['dura'] == '1 dia' else min(_amanhece(E), estado.agora(E) + M.BLOCOS_DIA)      # (a equipe, acertos) a da Recebida durava 1 bloco, e o mato fica a 2: dura até o dia virar (o giz é assim); a dita de madrugada não dura mais que o dia inteiro da Firmada
    _blocos(E, pid, 0, unica.gasta(E, pid, k) + [['pessoa', pid, 'mana', 'soma', -c], _poe(pid, 'boca', dict(f=f, conjuracao=n['conjuracao'], mana=c, ate=ate))], f"{p['nome']} fecha a boca sobre uma palavra", 'lancar')
    return f"{p['nome']} diz {T.nome_feitico(f)} inteiro menos a última sílaba ({c} de Mana) e fecha a boca: na luta, `{p['nome']}: fazer solta em ALVO`, sem gastar ação. Dura {n['dura']}; enquanto isso, fala com −4."


@unica.faz('faixa_vespera')
def _faixa(E, pid, k, n, ids=None, **x):
    """`habilidade.py faixa [ID,ID]`: ata as juntas antes da briga"""
    qs = _ids(E, pid, ids, n['pessoas']); ef = unica.gasta(E, pid, k, sem=('materia_custa',)) + _paga_materia(E, pid, 'erva', n['materia_custa']['erva'] * len(qs), 'a Faixa de Véspera')
    ef += [_poe(q, 'faixa', dict(fecha_filete=n['fecha_filete'], resist=n['resist'], familia=n['familia'], ate_dia=_dia(E) + n['dias'] - 1)) for q in qs]
    _blocos(E, pid, 0, ef, f"{_nm(E, pid)} ata as juntas de " + ' e '.join(_nm(E, q) for q in qs), 'cura', quem=qs)
    return f"{_nm(E, pid)} ata {', '.join(_nm(E, q) for q in qs)}: até o fim do dia, {_s(n['fecha_filete'], 'o primeiro filete fecha sozinho', 'os dois primeiros filetes fecham sozinhos')} na hora, e os que vierem depois correm {10 * n['resist']}% menos."


@unica.faz('caldo_grosso')
def _caldo(E, pid, k, n, ids=None, **x):
    """`habilidade.py caldo [ID,ID]`: a panela da noite: o cansaço que sai no sono, a coragem do dia seguinte, e o repouso no ermo"""
    qs = _ids(E, pid, ids, n['pessoas']); ef = unica.gasta(E, pid, k)
    ef += [_poe(q, 'caldo', dict(cansaco=n['cansaco'], coragem=n['coragem'], repouso=n['repouso_ermo'], ate_dia=_dia(E) + n['dias'])) for q in qs]
    pq = _blocos(E, pid, n['blocos'], ef, f"{_nm(E, pid)} faz o caldo grosso", 'comer', quem=qs, com=[q for q in qs if q != pid], esforco='nada')
    return f"{_nm(E, pid)} dá o caldo a {', '.join(_nm(E, q) for q in qs)}: quem dormir acorda com {-n['cansaco']} de cansaço a menos, e +{n['coragem']} de coragem até a noite que vem; no ermo, a noite vale {_virg(n['repouso_ermo'])} dia de repouso" + _parou(pq)


@unica.faz('olha_a_freguesia')
def _freguesia(E, pid, k, n, ids=None, **x):
    """`fala.py feira [ID,ID]`: grita a mercadoria, e a praça olha para ele enquanto os seus andam"""
    import estado
    lid = estado.onde(E, pid)
    if not _povoado(E, lid): sys.exit('não há praça, feira nem taverna com gente aqui. Nada mudou.')
    qs = [q for q in _ids(E, pid, ids, 12, eu=False) if q != pid]; ef = unica.gasta(E, pid, k)
    ef += [_poe(q, 'feira', dict(soma=n['escondido'], quem=pid, opiniao=n['opiniao_se_percebe'], ate=estado.agora(E) + n['blocos'] + 1)) for q in qs]
    pq = _blocos(E, pid, n['blocos'], ef, f"{_nm(E, pid)} sobe no caixote e grita a mercadoria {estado.em(E, lid)}", 'fala', quem=qs)
    t = f"{_nm(E, pid)} grita, e a praça inteira olha para ele. " + (f"{', '.join(_nm(E, q) for q in qs)}: +{n['escondido']} no andar escondido até o fim deste bloco (`manha.py escondido [diante=QUEM] quem=ID`; vale para {n['vale_para']})" if qs else 'Ninguém dos seus trabalha enquanto isso') + _parou(pq)
    return t + f"\n  A praça lhe conta {n['verdades']} {_s(n['verdades'], 'coisa', 'coisas')} sem dar por isso: pergunte.\n" + _verdades(E, pid, 'Olha a Freguesia', n['verdades'], 'quem está na praça ' + estado.de(E, lid))


@unica.faz('fala_no_adro')
def _adro(E, pid, k, n, alvo=None, **x):
    """`fala.py adro`: fala para quem passa: a Vontade dele contra o número; quem ouviu lembra"""
    import estado, teste
    lid = estado.onde(E, pid); qs = _moradores(E, lid)
    if not qs: sys.exit('não há quem pare para ouvir aqui. Nada mudou.')
    estado.presente(E, pid, 'falar no adro'); s = estado.sorte(E, f'adro|{pid}|{lid}'); s.shuffle(qs); qs = sorted(qs[:n['pessoas']], key=lambda q: _nm(E, q)); ef = unica.gasta(E, pid, k, alvo=lid)
    r = teste.rola(E, f"falar no adro {estado.de(E, lid)}", n['teste'].split()[0], n['cd'], quem=pid); v = n['opiniao'] if r['passou'] else n['opiniao_falha']; txt = ('falou no adro, e ficou bem dito' if r['passou'] else 'falou no adro, e foi conversa fiada')
    for q in qs: ef += _lembra(E, q, pid, txt, v)
    if r['passou']: ef += _noticia(E, lid, f"{_nm(E, pid)} falou no adro {estado.de(E, lid)}, e a gente parou para ouvir", 1, ('fala',), quem=pid, ja=ef)
    pq = _blocos(E, pid, n['blocos'], ef, f"{_nm(E, pid)} fala no adro {estado.de(E, lid)}", 'fala')
    return teste.diz(E, r) + f"\n{len(qs)} {_s(len(qs), 'pessoa ouviu', 'pessoas ouviram')} e {_s(len(qs), 'fica', 'ficam')} com {v:+d} de opinião: ".replace('-', '−') + ', '.join(_nm(E, q) for q in qs) + _parou(pq)


@unica.faz('pedra_gemea')
def _gemea(E, pid, k, n, para=None, **x):
    """`encanto.py gemea para=ID`: parte uma pedra em duas; a do outro, apertada, aquece a dele, esteja onde estiver"""
    b = _gente(E, pid, para); p = _p(E, pid)
    if para == pid: sys.exit('a outra metade é de outro: `encanto.py gemea para=ID`. Nada mudou.')
    L = [m for m in (_u(p, 'gemea') or {}).get('pares', []) if m['com'] != para]
    if len(L) < len((_u(p, 'gemea') or {}).get('pares', [])): sys.exit(f"{b['nome']} já tem uma metade dele. Nada mudou.")
    pq = _blocos(E, pid, n['blocos'], unica.gasta(E, pid, k) + [_poe(pid, 'gemea', dict(pares=L + [dict(com=para, ate=_dia(E) + n['dias'], le=n['le'], longe=bool(n['a_qualquer_distancia']))]))], f"{p['nome']} parte uma pedra em duas, e {b['nome']} fica com metade", 'encantar', com=[para])
    return f"{p['nome']} dá a {b['nome']} metade da pedra: por {n['dias']} dias, se {b['nome']} a apertar (`encanto.py aperta quem={para}`; quem corre perigo aperta sozinho), {p['nome']} sabe {n['le']}, a qualquer distância" + _parou(pq)


def aperta(E, pid, alvo=None, palavra=None, **x):
    """`encanto.py aperta [ALVO]`: quem tem uma metade chama; a pedra que chamou racha"""
    ds = [q for q, y in E['gente'].items() if isinstance(y, dict) and any(m['com'] == pid and _dia(E) <= m['ate'] for m in (_u(y, 'gemea') or {}).get('pares', []))]
    d = alvo if alvo in ds else ds[0] if ds and not alvo else sys.exit(f"{_nm(E, pid)} não tem a metade da pedra {'de ' + _nm(E, alvo) if alvo else 'de ninguém'}. Nada mudou.")
    return _chama(E, pid, d, palavra)


def _chama(E, pid, d, palavra=None, porque=''):
    """a pedra de `d` aquece: a de `pid` racha"""
    import estado
    m = next(m for m in _u(_p(E, d), 'gemea')['pares'] if m['com'] == pid); L = [y for y in _u(_p(E, d), 'gemea')['pares'] if y is not m]
    estado.aplica(E, 'habilidade', [_poe(d, 'gemea', dict(pares=L) if L else None)] + unica.solta(E, d, 'pedra_gemea'), onde=estado.onde(E, pid), quem=[pid, d], texto=f"a pedra de {_nm(E, pid)} racha na mão; a de {_nm(E, d)} aquece")
    a, b = E['lugares'].get(estado.onde(E, d)) or {}, E['lugares'].get(estado.onde(E, pid)) or {}; lado = ''
    if 'lado' in m['le'] and 'x' in a and 'x' in b:
        dx, dy = b['x'] - a['x'], b['y'] - a['y']; lado = ', do lado ' + (('do norte' if dy > 0 else 'do sul') if abs(dy) >= abs(dx) else ('do nascente' if dx > 0 else 'do poente')) if (dx or dy) else ', daqui mesmo'
    dito = f': "{palavra}"' if palavra and 'palavra' in m['le'] else f' ({porque})' if porque and 'palavra' in m['le'] else ''
    t = f"A PEDRA AQUECE no bolso de {_nm(E, d)}: {_nm(E, pid)} chamou{lado}{dito}. A pedra rachou."
    _mestre(E, f"{_nm(E, pid)} apertou a pedra gêmea" + (f": {porque}" if porque else '') + '.'); return t


@unica.faz('santo_de_pau')
def _santo(E, pid, k, n, para=None, **x):
    """`encanto.py santo [para=ID]`: o boneco que toma o primeiro feitiço no lugar do dono"""
    q = para or pid; b = _gente(E, pid, q)
    if _u(b, 'santo') and _vale(E, _u(b, 'santo')): sys.exit(f"{b['nome']} já tem um santo: um por pessoa. Nada mudou.")
    pq = _blocos(E, pid, n['blocos'], unica.gasta(E, pid, k) + [_poe(q, 'santo', dict(reduz=n['reduz_feitico'], recua=n['maldicao_recua'], de=pid, ate_dia=_dia(E) + n['dias']))], f"{_nm(E, pid)} entalha um santo de pau com a cara de {b['nome']}", 'encantar', com=[q])
    return f"{_nm(E, pid)} entalha o santo de {b['nome']}: por {n['dias']} dias, o primeiro feitiço que vier para {b['nome']} perde {_pct(n['reduz_feitico'])} no pau, e o santo racha" + ('; se era praga, pega uma categoria mais fraca' if n['maldicao_recua'] else '') + _parou(pq)


def _santo_racha(E, q):
    """(os efeitos, o registro) do santo de `q` que racha: a vaga volta a quem o fez. (None: não há santo)"""
    m = _u(_p(E, q), 'santo')
    return ([_poe(q, 'santo', None)] + (unica.solta(E, m['de'], 'santo_de_pau') if m.get('de') in E['gente'] else []), m) if _vale(E, m) else ([], None)


def praga(E, q, reg):
    """(magia_mundo.praga) a praga que pega em `q`: (o molde de agora, os efeitos, a frase): o Santo de Pau toma parte dela"""
    ef, m = _santo_racha(E, q)
    if not m: return reg, [], ''
    return dict(reg, cat=max(0, reg['cat'] - m['recua'])), ef, f"\nO santo de pau de {_nm(E, q)} racha de cima a baixo" + (', e a praga pega mais fraca.' if m['recua'] else '.')


# ---------- A MANHA FORA DA MASMORRA: o teste, a falha com dono e a falha sem dono ----------
TELHADO = dict(contra=24, guarda=0.5)      # subir pelo telhado: o número, e meio ponto por guarda do lugar (até +6): a casa de quem tem guarda é mais vigiada
NA_MAO = ('chave', 'amuleto', 'escrito', 'gazua', 'elixir')      # o que cabe na mão fechada (o Livro de Itens não tem anel nem carta: o que não é peça vai pelo nome, e o Mestre a guarda)


def _falha(E, pid, ef, texto, com=()):
    """a manha que falhou fora da masmorra: os efeitos dela acontecem; mas quem tem o Casaco Vazio PARA aqui e responde (`manha.py casaco larga=...`), antes de a falha ter dono"""
    import estado
    lid = estado.onde(E, pid)
    if _num(E, _p(E, pid), 'casaco_vazio') and unica.pode(E, pid, 'casaco_vazio') is None:
        estado.aplica(E, 'habilidade', [_poe(pid, 'casaco', dict(ef=ef, texto=texto, onde=lid, dia=_dia(E)))], onde=lid, quem=[pid], texto=f"a mão fecha no pano de {_nm(E, pid)}")
        n = _num(E, _p(E, pid), 'casaco_vazio')
        return f"FALHOU, e a mão já fecha no pano: O CASACO VAZIO? `manha.py casaco larga=prata` ({n['prata']} de prata) ou `larga=PEÇA` (uma que ele veste; podem reconhecê-la): a falha fica sem dono. `manha.py casaco nao`: veem quem foi."
    if ef: estado.aplica(E, 'habilidade', ef, onde=lid, quem=list(dict.fromkeys([pid, *com])), texto=texto)      # (a equipe, catálogo) sem efeito nenhum, a falha é só a frase (antes o comando morria, e o dado que falhou não ficava escrito)
    return texto[:1].upper() + texto[1:] + '.'


def _masmorra_viu(E, pid):
    """(o registro da descida, a sala) se o grupo foi visto agora porque o andar escondido dele falhou"""
    import estado
    d = estado.descida(E, pid)
    if not d or d.get('fase') != 'encontro' or (d.get('encontro') or {}).get('viu') != 'eles': return None
    r = next((r for r in reversed(E['turno'].get('dados') or []) if r.get('teste') == 'escondido'), None)
    return d if r and not r['passou'] and r.get('dia') == _dia(E) else None


@unica.faz('casaco_vazio')
def _casaco(E, pid, k, n, larga=None, solto=(), **x):
    """`manha.py casaco larga=PEÇA|prata` · `manha.py casaco nao`: a resposta, quando a manha falhou: a falha fica sem dono"""
    import estado
    p = _p(E, pid); m = _u(p, 'casaco'); d = _masmorra_viu(E, pid); lid = estado.onde(E, pid)
    if not m and not d: sys.exit('o Casaco Vazio responde a uma manha que acabou de falhar: não há nenhuma em aberto. Nada mudou.')
    if m and ('nao' in solto or 'não' in solto):
        estado.aplica(E, 'habilidade', m['ef'] + [_poe(pid, 'casaco', None)], onde=m['onde'], quem=[pid], texto=m['texto']); return m['texto'][:1].upper() + m['texto'][1:] + '.' + __import__('sombra').e_agora(E, pid)      # (a equipe, sombra) a guarda segura: a escolha vai junto da frase
    if not larga: sys.exit('o que ele larga para trás? `larga=prata` ou `larga=PEÇA` (uma que ele veste). Nada mudou.')
    ef = unica.gasta(E, pid, k); it = None
    if larga == 'prata':
        if p['moedas'] < n['prata']: sys.exit(f"{p['nome']} não tem {n['prata']} de prata para largar. Nada mudou.")
        ef += [['pessoa', pid, 'moedas', 'soma', -n['prata']], ['estoque', lid, 'prata', 'soma', n['prata']]]
    else:
        it = E['itens']['itens'].get(larga)
        if not it or it.get('dono') != pid or not it.get('uso'): sys.exit(f'"{larga}" não é peça que ele veste ou leva na mão. Nada mudou.')
        ef += [['item', larga, 'uso', 'poe', None], ['item', larga, 'dono', 'poe', None], ['item', larga, 'onde', 'poe', lid], ['item', larga, 'historia', 'junta', f"Dia {_dia(E)}: largada {estado.em(E, lid)} por quem fugiu"]]
    s = estado.sorte(E, f'casaco|{pid}|{_dia(E)}'); acha = it is not None and s.randint(1, 10) <= n['reconhecem_em_10']      # (o acaso do mundo, escondido) a peça largada tem cara: alguém a reconhece dias depois
    ef += [_poe(pid, 'casaco', None), _poe(pid, 'nao_volta', dict(lugar=lid, dia=_dia(E)))] + ([_poe(pid, 'reconhece', dict(ate=_dia(E) + s.randint(1, 5), ef=(m or {}).get('ef') or [], texto=f"alguém reconhece {it['nome']}, largada {estado.em(E, lid)}: era de {p['nome']}", onde=lid, peca=it['nome']))] if acha else [])
    estado.aplica(E, 'habilidade', ef, onde=lid, quem=[pid], texto=f"alguém largou {it['nome'] if it else 'umas moedas'} {estado.em(E, lid)} e sumiu")
    t = f"A mão fecha no pano, e o pano está vazio: {p['nome']} larga {it['nome'] if it else str(n['prata']) + ' de prata'}, e a falha fica sem dono: ninguém sabe quem foi" + ('.' if n['sem_dono'] else '')
    if d:
        import masmorra
        q = dict(d, encontro=dict(d['encontro'], viu='grupo')); masmorra._marca(E, pid, q, 'o que se mexeu era só um casaco'); return t + '\n' + masmorra.recuar(E, pid)['texto'] + f" (Não volta ali hoje.)"
    return t + f" Hoje não volta {estado.em(E, lid)} para isso."


def nao_volta(E, pid, lid):
    """(masmorra.ir, o telhado, a troca) quem largou o casaco ali não volta no mesmo dia"""
    m = _u(_p(E, pid), 'nao_volta')
    if m and m['lugar'] == lid and m['dia'] == _dia(E): sys.exit(f"{_nm(E, pid)} largou o casaco ali hoje: não volta àquele lugar no mesmo dia. Nada mudou.")


def escondido(E, pid, diante=None, **x):
    """`manha.py escondido [diante=QUEM]`: o andar escondido entre a gente (fora da masmorra): a Agilidade e a mão de manha contra os olhos de quem vigia"""
    import estado, manha as mh, teste, tabelas_masmorra as K
    p = _p(E, pid); estado.sem_luta(E); b = _gente(E, pid, diante) if diante else None; contra = K.ESCONDIDO + (T.passivo(b['atributos']['Percepção']) if b else 10)
    r = mh.testa(E, pid, 'escondido', contra=contra, o_que='andar escondido ' + (f"diante de {b['nome']}" if b else 'entre a gente'), mais=mh.mais_barulhento(E, [pid], luz=False)[1])
    if r['passou']:
        if r.get('efeitos'): estado.aplica(E, 'habilidade', r['efeitos'], quem=[pid], texto=f"{p['nome']} anda sem ser visto")
        return teste.diz(E, r) + f"\n{p['nome']} passa sem que o vejam."
    if __import__('catalogo').por_pouco(E, r):              # (a equipe, catálogo) o Passo Manso: a falha por pouco não o entrega
        if r.get('efeitos'): estado.aplica(E, 'habilidade', r['efeitos'], quem=[pid], texto=f"{p['nome']} pisa em falso")
        return teste.diz(E, r) + f"\n{p['nome']} pisa em falso e congela: olham para o lado dele, e não o veem. Não passou, e ninguém sabe que ele esteve ali."
    f = _u(p, 'feira'); ef = list(r.get('efeitos') or [])
    if _vale(E, f) and b: ef += _lembra(E, diante, f['quem'], f"gritava no caixote enquanto {p['nome']} bulia onde não devia", f['opiniao'])      # Olha a Freguesia: pegaram um dos seus, e sabem quem gritava
    return teste.diz(E, r) + '\n' + _falha(E, pid, ef, f"{b['nome'] if b else 'alguém'} vê {p['nome']} onde não devia", com=[diante] if diante else [])


@unica.faz('pelo_telhado')
def _telhado(E, pid, k, n, casa=None, com=None, **x):
    """`manha.py telhado CASA [com=ID,ID]`: entra por cima, com um teste de Agilidade só: a fechadura, a barra e quem guarda a porta não entram na conta"""
    import estado, manha as mh, teste
    p = estado.presente(E, pid, 'subir no telhado'); lid = p['lugar']; nao_volta(E, pid, lid)
    if E['lugares'][lid].get('tipo') not in M.POVOADOS: sys.exit('aqui não há casa, muro nem paliçada (a masmorra não tem telhado). Nada mudou.')
    if not casa: sys.exit('que casa? `manha.py telhado "a casa do ferreiro"`. Nada mudou.')
    qs = _lista(com)
    if len(qs) + 1 > n['grupo']: sys.exit(f"a corda serve a {n['grupo']} ao todo neste degrau. Nada mudou.")
    for q in qs: _gente(E, pid, q)
    ef = unica.gasta(E, pid, k); contra = T.cd(TELHADO['contra']) + int(min(6, (E['lugares'][lid].get('guarda') or 0) * TELHADO['guarda']))
    with _modo(MANHA, onde=lid, escondido=n['soma']): r = mh.testa(E, pid, 'escondido', contra=contra, o_que=f'subir pelo telhado de {casa}')
    ef += list(r.get('efeitos') or [])
    if r['passou']:
        _blocos(E, pid, 0, ef, f"{p['nome']} anda por {casa}", quem=qs)
        return teste.diz(E, r) + f"\n{p['nome']} entra por cima em {casa}" + (f" e deixa a corda para {', '.join(_nm(E, q) for q in qs)}" if qs else '') + (', sem barulho' if n['silenciosa'] else '') + '.\n' + _mestre(E, f"{p['nome']} está dentro de {casa}, sem barulho: a fechadura, a barra e o guarda da porta não contaram. O que há lá dentro é com você.")
    cai = max(1, math.ceil(-n['pv_se_cai'] * estado.pv_max(p))); cai = min(cai, p['pv'] - 1)      # a queda quebra, mas é o preço de uma única: não mata
    return teste.diz(E, r) + '\n' + _falha(E, pid, ef + [['pessoa', pid, 'pv', 'soma', -cai]], f"{p['nome']} cai do telhado de {casa} ({cai} de PV), e a casa acorda", com=qs)


@unica.faz('um_pelo_outro')
def _troca(E, pid, k, n, coisa=None, em=None, **x):
    """`manha.py troca COISA em PESSOA`: não rouba: troca. O dono só dá pela falta dias depois"""
    import estado, manha as mh, teste, tabelas_manha as TMH
    if not coisa or not em: sys.exit('diga o quê e de quem: `python3 manha.py troca COISA em PESSOA`. Nada mudou.')
    p = _p(E, pid); b = _gente(E, pid, em); lid = estado.onde(E, pid); nao_volta(E, pid, lid)
    if em == pid: sys.exit('troca-se a coisa de outro. Nada mudou.')
    it = E['itens']['itens'].get(coisa)
    if it and (it.get('dono') != em or it['tipo'] not in NA_MAO): sys.exit(f"{it['nome']} não é de {b['nome']}, ou não cabe na mão fechada. Nada mudou.")
    if not coisa: sys.exit('trocar o quê? `manha.py troca COISA em PESSOA` (o id da peça, ou o nome: "a carta"). Nada mudou.')
    ef = unica.gasta(E, pid, k) + _paga_materia(E, pid, 'matéria', 1, 'Um pelo Outro (a coisa parecida que fica no lugar)'); F = TMH.FURTO
    contra = T.cd(F['contra']) + T.passivo(b['atributos']['Percepção']) + (F['guarda'] if b.get('papel') in ('guarda', 'mercador', 'capitão') else 0); nome = it['nome'] if it else coisa
    with _modo(MANHA, onde=lid, escondido=n['soma']): r = mh.testa(E, pid, 'escondido', contra=contra, o_que=f"trocar {nome} no bolso de {b['nome']}")
    ef += list(r.get('efeitos') or [])
    if r['passou']:
        L = [y for y in (_u(p, 'troca') or {}).get('L', [])] + [dict(item=coisa if it else None, nome=nome, dono=em, ate=_dia(E) + n['prazo_dias'])]
        if it: ef += ([['item', coisa, 'uso', 'poe', None]] if it.get('uso') else []) + [['item', coisa, 'dono', 'poe', pid]]
        _blocos(E, pid, 0, ef + [_poe(pid, 'troca', dict(L=L))], f"{p['nome']} esbarra em {b['nome']}", quem=[em])
        return teste.diz(E, r) + f"\n{nome[:1].upper() + nome[1:]} está na mão de {p['nome']}, e no bolso de {b['nome']} ficou uma coisa parecida: ele dá pela falta em {n['prazo_dias']} dias. Abre porta e prova história; não se vende (tem dono, e tem cara)."
    txt = f"{b['nome']} percebe a mão de {p['nome']} no bolso"; ef += _lembra(E, em, pid, 'meteu a mão no meu bolso', n['opiniao_se_percebe']); ef += _noticia(E, lid, f"{p['nome']} foi pego com a mão no bolso de {b['nome']}, {estado.em(E, lid)}", 2, ('crime',), quem=pid, ja=ef)
    return teste.diz(E, r) + '\n' + _falha(E, pid, ef, txt, com=[em])


def vendavel(E, pid, iid, a_quem=None):      # (variedade) a_quem
    """(mercado.vender_peca) a peça trocada não se vende: tem dono, e tem cara. (variedade) É a porta de toda venda e de todo presente (a loja, o leilão, a medida, o sangue, a mão): no fim, o ponto
    venda.recusa; a_quem = a pessoa, ou o lugar (o de quem vende, se não se diz)"""      # (variedade)
    if any(y.get('item') == iid for y in (_u(_p(E, pid), 'troca') or {}).get('L', [])): sys.exit(f"{E['itens']['itens'][iid]['nome']} saiu do bolso de outro: tem dono, e tem cara. A loja não a compra. Nada mudou.")
    if iid in (_u(_p(E, pid), 'nomes') or {}).get('L', []): sys.exit(f"{E['itens']['itens'][iid]['nome']} responde pelo nome dele: não se vende sem ele assinar (`encanto.py nomeia {iid} solta`). Nada mudou.")
    d = _nao_vende(E, _p(E, pid).get('lugar'), iid)
    if d: sys.exit(f"{E['itens']['itens'][iid]['nome']} foi a leilão aqui e ninguém a quis: não vende neste lugar até o Dia {d}. Nada mudou.")
    nao_passa(E, pid, iid, a_quem)      # (variedade)


def nao_passa(E, pid, iid, a_quem=None):      # (variedade)
    """(variedade) o ponto venda.recusa: o que o caminho dele, ou a peça, não deixa passar adiante"""
    if nao := __import__('ganchos').primeiro('venda.recusa', E, pid, iid, a_quem or _p(E, pid).get('lugar')): sys.exit(nao)      # (variedade)


@unica.faz('bolso_falso')
def _bolso_falso(E, pid, k, n, peca=None, guarda=None, **x):
    """`oficio.py bolso ARMADURA guarda=COISA,...`: o bolso que a revista não acha. Na luta, o que está ali sai sem gastar ação (`fazer bolso`)"""
    import estado
    it = E['itens']['itens'].get(peca) or sys.exit(f'não há o item "{peca}" no Livro de Itens. Nada mudou.'); dono = it.get('dono')
    if it['tipo'] != 'armadura' or it.get('material') not in ('couro', 'pano', None): sys.exit('o bolso vai em peça de couro ou de pano. Nada mudou.')
    if dono not in E['gente']: sys.exit(f"{it['nome']} não tem dono. Nada mudou.")
    b = _gente(E, pid, dono); velho = (_u(b, 'bolso') or {}).get(peca); g = [y.replace('prata:', 'prata') for y in _lista(guarda)]; prata = sum(int(y[5:]) for y in g if y.startswith('prata') and y[5:].isdigit()); g = [y for y in g if not (y.startswith('prata') and y[5:].isdigit())]
    num = velho or n
    if len(g) > num['coisas']: sys.exit(f"o bolso guarda até {num['coisas']} {_s(num['coisas'], 'coisa', 'coisas')}. Nada mudou.")
    if prata > num['ate_prata']: sys.exit(f"o bolso guarda até {num['ate_prata']} de prata. Nada mudou.")
    for y in g:
        if not (E['itens']['itens'].get(y) or {}).get('dono') == dono and not (b.get('carga') or {}).get(y): sys.exit(f'{b["nome"]} não leva "{y}". Nada mudou.')
    reg = dict({q: num[q] for q in ('coisas', 'revista_acha_com', 'ate_prata')}, guarda=g, prata=prata, placa=(velho or {}).get('placa', num.get('grave_vira_leve'))); m = dict(_u(b, 'bolso') or {}); m[peca] = reg
    if velho: estado.sem_luta(E); estado.aplica(E, 'habilidade', [_poe(dono, 'bolso', m)], quem=[dono], texto=f"{b['nome']} arruma as coisas"); pq = None      # o bolso já existe: trocar o que ele guarda não custa nada
    else: pq = _blocos(E, pid, n['blocos'], unica.gasta(E, pid, k, alvo=peca) + [_poe(dono, 'bolso', m)], f"{_nm(E, pid)} costura por dentro de {it['nome']}", 'ajustar')
    return f"O bolso de {it['nome']} guarda: {', '.join(g + ([f'{prata} de prata'] if prata else [])) or 'nada ainda'}. A revista só o acha com {num['revista_acha_com']}" + _parou(pq)


@unica.faz('ja_estava_atras')
def _atras_fora(E, pid, k, n, **x):
    """`manha.py atras`: diante de quem apareceu na masmorra, passa por eles sem luta; se falha, a luta começa com ele no meio"""
    import estado, manha as mh, teste, masmorra, tabelas_masmorra as K
    d = estado.descida(E, pid)
    if not d or d.get('fase') != 'encontro': sys.exit('é diante de um grupo parado, na masmorra (o encontro aberto). Nada mudou.')
    enc = d['encontro']; sid = enc.get('onde', enc['sala']); per, agi, at = masmorra._vigia(E, pid, d, sid); ef = unica.gasta(E, pid, k)
    with _modo(MANHA, onde=sid, escondido=n['escondido']): r = mh.testa(E, pid, 'escondido', contra=K.ESCONDIDO + per + K.ATENTO.get(at, 0), o_que='passar por eles', mais=mh.mais_barulhento(E, [pid], luz=False)[1])
    if r['passou']:
        d2 = dict(d, fase='anda', encontro=None, lances=d.get('lances', 0) + 1); masmorra._marca(E, pid, d2, f"{_nm(E, pid)} passa por quem estava ali", mais=ef + list(r.get('efeitos') or []))
        return teste.diz(E, r) + f"\n{_nm(E, pid)} já estava atrás deles, e ninguém contou quantos eram: o caminho está livre."
    masmorra._marca(E, pid, dict(d, encontro=dict(enc, viu='eles', inicio='perto')), f"{_nm(E, pid)} é visto no meio deles", mais=ef + list(r.get('efeitos') or []))
    return teste.diz(E, r) + '\nFoi visto no meio deles: `masmorra.py atacar`, e a luta começa com ele no meio (perto).'


# ==================== A DÍVIDA E A PALAVRA ====================
# marca.u_deve do que deve: {L: [{id, tipo, com, lugar, prata, ate, diz, vencida, ...}]}. Tem dia, tem quem lembre, e cobra sozinha na virada (cobra()). O que se deve não some: paga-se depois
# do prazo também, mas o que a falta custou (a opinião, a notícia) fica.
def _deve(p): return [dict(x) for x in (_u(p, 'deve') or {}).get('L', [])]
def _deve_poe(pid, L): return _poe(pid, 'deve', dict(L=L) if L else None)
def _novo_id(p): return 'd' + str(1 + max([int(x['id'][1:]) for x in _deve(p)] + [0]))


def _deve_mais(E, pid, **reg):
    """o efeito de anotar uma dívida nova (as que o MESMO evento já anotou não contam: um ato, uma dívida)"""
    p = _p(E, pid); return _deve_poe(pid, _deve(p) + [dict(reg, id=_novo_id(p), desde=_dia(E), vencida=None)])


PORTA_FECHA = ('fiado',)    # a dívida vencida que fecha a porta da loja


def porta(E, pid, lid):
    """(mercado._vivo) a loja a quem ele deve e não pagou não o atende (paga-se com `mercado.py pagar`)"""
    x = next((x for x in _deve(_p(E, pid)) if x['tipo'] in PORTA_FECHA and x['vencida'] and x['lugar'] == lid), None)
    if x: sys.exit(f"{_nm(E, x['com']) if x['com'] in E['gente'] else 'A loja'} não atende {_nm(E, pid)}: deve {x['prata']} de prata desde o Dia {x['ate']}. `mercado.py pagar {x['id']}` abre a porta. Nada mudou.")


def _mercador(E, lid):
    import fala
    try: return fala.mercador(E, lid)
    except SystemExit: return None


@unica.faz('fiado')
def _fiado(E, pid, k, n, coisa=None, n_=None, alvo=None, **x):
    """`mercado.py comprar COISA [N] fiado`: leva hoje e paga na volta, com juro e com data. Nenhuma prata nasce"""
    import estado, mercado
    p = mercado._vivo(E, pid); lid = p['lugar']; l = mercado._loja(E, lid); it = E['itens']['itens'].get(coisa)
    if it:
        if it.get('dono') or it.get('onde') != lid or it.get('solto') or not mercado._e_peca(it): sys.exit(f"{it['nome']} não está à venda aqui. Nada mudou.")
        base = mercado.preco_peca_de(E, pid, it); nome = it['nome']      # (o conserto da prata) o preço à vista DA PEÇA (o que o `comprar ITEM` cobraria dele): os 10% a mais da loja são dos bens, não das peças
        leva = [['item', coisa, 'dono', 'poe', pid], ['item', coisa, 'historia', 'junta', f"Dia {_dia(E)}: {p['nome']} levou fiado da loja {estado.de(E, lid)}"]]
    else:
        q = mercado._quantos(n_ or 1); mercado._base(coisa, E, pid); tem = l['estoque'].get(coisa, 0)      # (variedade)
        if tem < q: sys.exit(f"{l['nome']} só tem {mercado._m(tem)} de {mercado.nome_bem(coisa)}. Nada mudou.")
        base = mercado.custa(E, lid, coisa, q, pid); nome = f"{q} de {mercado.nome_bem(coisa)}"; leva = [['estoque', lid, coisa, 'soma', -q], ['pessoa', pid, 'carga.' + coisa, 'soma', q]] + comprou(E, pid, lid, coisa, q)
    prata = math.ceil(round(base * (1 + n['juro']), 6))
    if prata > n['ate_prata']: sys.exit(f"{nome} {'sai' if it or q == 1 else 'saem'} fiado por {prata} de prata: a palavra dele vale até {n['ate_prata']} em cada lugar. Nada mudou.")
    m = _mercador(E, lid); ate = _dia(E) + n['dias']
    ef = unica.gasta(E, pid, k, alvo=lid) + leva + [_deve_mais(E, pid, tipo='fiado', com=m or lid, lugar=lid, prata=prata, ate=ate, diz=f"o fiado de {nome} {estado.em(E, lid)}")]
    estado.aplica(E, 'compra', ef, onde=lid, quem=[pid] + ([m] if m else []), texto=f"{p['nome']} leva {nome} fiado {estado.em(E, lid)}")
    return f"{p['nome']} leva {nome} na palavra: deve {prata} de prata ({base} mais {_pct(n['juro'])}) até o Dia {ate}. Paga com `mercado.py pagar` ali. Vencido, a loja não o atende, a opinião de quem vendeu cai 3, e a notícia corre como a do ladrão." + (' (A palavra dele serve também no pedágio da estrada: `viagem.py pagar fiado`.)' if n['serve_no_pedagio'] else '')


def pagar_devido(E, pid, qual=None, **x):
    """`mercado.py pagar [ID]`: paga, no lugar onde deve, o fiado (o do pedágio, numa ponta da estrada), o copo, o que for de prata: a vaga da única volta"""
    import estado
    p = estado.presente(E, pid, 'pagar aqui'); lid = p['lugar']; L = _deve(p)
    aqui = [x for x in L if x.get('prata') and (x['lugar'] == lid or lid in ((E['lugares'].get(x['lugar']) or {}).get('ponta') or []))]
    x = next((x for x in aqui if x['id'] == qual), None) if qual else aqui[0] if aqui else None
    if not x: sys.exit(f"{p['nome']} não deve prata aqui" + (' (deve: ' + '; '.join(_deve_diz(E, y) for y in L) + ')' if L else '') + '. Nada mudou.')
    if p['moedas'] < x['prata']: sys.exit(f"{p['nome']} deve {x['prata']} e tem {p['moedas']} de prata. Nada mudou.")
    ef = [['pessoa', pid, 'moedas', 'soma', -x['prata']], ['pessoa', x['recebe'], 'moedas', 'soma', x['prata']] if x.get('recebe') and _p(E, x['recebe']).get('estado') == 'vivo' else ['estoque', x['lugar'], 'prata', 'soma', x['prata']], _deve_poe(pid, [y for y in L if y['id'] != x['id']])]
    if x['tipo'] == 'fiado': ef += unica.solta(E, pid, 'fiado', x['lugar'])
    if x.get('com') in E['gente'] and not x['vencida']: ef += _lembra(E, x['com'], pid, f"pagou no prazo {x['diz']}", 1) if x['prata'] >= 10 else []
    estado.aplica(E, 'compra', ef, onde=lid, quem=[pid], texto=f"{p['nome']} paga {x['diz']}: {x['prata']} de prata"); return f"{p['nome']} paga {x['diz']}: {x['prata']} de prata." + (' A porta abre de novo; o que lembraram dele, fica.' if x['vencida'] else '')


def _deve_diz(E, x): return f"[{x['id']}] {x['diz']}" + (f": {x['prata']} de prata" if x.get('prata') else '') + (f", VENCIDO no Dia {x['ate']}" if x['vencida'] else f", até o Dia {x['ate']}")


def cobra(E, pid):
    """(a virada) o prazo que passou cobra sozinho: um evento por dívida, uma vez"""
    import estado
    for x in _deve(_p(E, pid)):
        if x['vencida'] or _dia(E) <= x['ate']: continue
        p = _p(E, pid); L = _deve(p); y = next(y for y in L if y['id'] == x['id']); y['vencida'] = _dia(E); ef = []; f = VENCE.get(x['tipo'])
        fica = True
        if f: fica, ef, txt = f(E, pid, x)
        else: txt = f"venceu {x['diz']}"
        estado.aplica(E, 'virada', ef + [_deve_poe(pid, L if fica else [z for z in L if z['id'] != x['id']])], onde=x['lugar'] if x['lugar'] in E['lugares'] else estado.onde(E, pid), quem=[pid], texto=txt)
        _mestre(E, txt + '.')


VENCE = {}                  # o tipo da dívida → f(E, pid, x) → (ela continua devida?, os efeitos, o que houve)
def vence(tipo):
    def d(fn): VENCE[tipo] = fn; return fn
    return d


@vence('fiado')
def _vence_fiado(E, pid, x):
    import estado
    lid = x['lugar']; ef = _lembra(E, x['com'], pid, f"não pagou {x['diz']}", -3) if x['com'] in E['gente'] else []
    onde = lid if (E['lugares'].get(lid) or {}).get('tipo') in M.POVOADOS else ((E['lugares'].get(lid) or {}).get('ponta') or [lid])[0]
    ef += _noticia(E, onde, f"{_nm(E, pid)} levou fiado {estado.em(E, lid)} e não pagou: é ladrão com outro nome", 2, ('crime', 'dívida'), quem=pid, ja=ef)
    return True, ef, f"venceu {x['diz']}: {x['prata']} de prata que {_nm(E, pid)} não pagou"


def pedagio_fiado(E, pid):
    """(viagem.py pagar fiado) na Firmada em diante a palavra serve no pedágio: a dívida é da estrada, e paga-se numa ponta dela"""
    import estado, viagem
    v = viagem.minha(E, pid); enc = v.get('encontro') or {}
    if v.get('fase') != 'encontro' or enc.get('tipo') != 'bando': sys.exit('não há pedágio a pagar. Nada mudou.')
    n = _num(E, _p(E, pid), 'fiado')
    if not n or not n['serve_no_pedagio']: sys.exit('o fiado no pedágio pede o Fiado, na Firmada em diante. Nada mudou.')
    e = v['estrada']; m = unica.pode(E, pid, 'fiado', alvo=e)
    if m: sys.exit(m + '. Nada mudou.')
    prata = math.ceil(enc['taxa'] * (1 + n['juro']))
    if prata > n['ate_prata']: sys.exit(f"o pedágio fiado sai por {prata}: a palavra dele vale até {n['ate_prata']}. Nada mudou.")
    ate = _dia(E) + n['dias']; v = dict(v, fase='anda', encontro=None)
    viagem._marca(E, pid, v, f"{_nm(E, pid)} passa na palavra", mais=unica.gasta(E, pid, 'fiado', alvo=e) + [_deve_mais(E, pid, tipo='fiado', com=e, lugar=e, prata=prata, ate=ate, diz=f"o pedágio {estado.de(E, e)}")])
    return f"O bando aceita a palavra: {prata} de prata até o Dia {ate}, pagos numa ponta da estrada (`mercado.py pagar`)."


@unica.faz('papel_prata')
def _papel(E, pid, k, n, coisa=None, n_=None, papel=None, **x):
    """`mercado.py vender COISA N papel=LUGAR`: a mercadoria segue na caravana, e quem paga é a gaveta de lá"""
    import estado, mercado
    p = mercado._vivo(E, pid); lid = p['lugar']; l = mercado._loja(E, lid)
    if papel not in E['lugares'] or papel == lid or not mercado.tem_mercado(E, papel): sys.exit(f'"{papel}" não é outra praça com loja. Nada mudou.')
    if not any(y == papel for _, y in _perto(E, lid)): sys.exit(f"não há estrada aberta daqui a {E['lugares'][papel]['nome']}. Nada mudou.")
    q = mercado._quantos(n_ or 1); mercado._base(coisa, E, pid)      # (variedade)
    if (p.get('carga') or {}).get(coisa, 0) < q: sys.exit(f"{p['nome']} não carrega {q} de {mercado.nome_bem(coisa)}. Nada mudou.")
    prata = math.floor(round(mercado.paga(E, pid, coisa, q) * (1 + n['preco']), 6))
    if not 1 <= prata <= n['ate_prata']: sys.exit(f"o papel sairia por {prata} de prata: ele vale de 1 a {n['ate_prata']} neste degrau. Nada mudou.")
    ate = _dia(E) + n['dias']; ef = unica.gasta(E, pid, k) + [['pessoa', pid, 'carga.' + coisa, 'soma', -q], ['estoque', papel, coisa, 'soma', q], _poe(pid, 'papel', dict(lugar=papel, prata=prata, ate=ate, de=lid))]
    estado.aplica(E, 'venda', ef, onde=lid, quem=[pid], texto=f"{p['nome']} troca {q} de {mercado.nome_bem(coisa)} por um papel de {prata} de prata, a receber {estado.em(E, papel)}")
    return f"{p['nome']} leva um papel com o sinal da casa: {prata} de prata, a receber {estado.em(E, papel)} até o Dia {ate} (`mercado.py recebe`). Passado o prazo, o papel é papel."


def recebe(E, pid, **x):
    """`mercado.py recebe`: o papel na praça onde ele vale: paga a gaveta de lá, até onde ela tem"""
    import estado, mercado
    p = mercado._vivo(E, pid); m = _u(p, 'papel'); lid = p['lugar']
    if not m or m['lugar'] != lid: sys.exit(f"{p['nome']} não tem papel a receber aqui" + (f" (o dele é {estado.de(E, m['lugar'])})" if m else '') + '. Nada mudou.')
    v = min(m['prata'], int(mercado.caixa(E, lid)))
    if v < 1: sys.exit('a gaveta daqui está vazia: o papel espera (até o prazo dele). Nada mudou.')
    r = m['prata'] - v; estado.aplica(E, 'venda', [['estoque', lid, 'prata', 'soma', -v], ['pessoa', pid, 'moedas', 'soma', v], _poe(pid, 'papel', dict(m, prata=r) if r else None)] + ([] if r else unica.solta(E, pid, 'papel_prata')), onde=lid, quem=[pid], texto=f"{p['nome']} recebe {v} de prata do papel {estado.em(E, lid)}")
    return f"{p['nome']} recebe {v} de prata" + (f": a gaveta não tinha mais, e o papel ainda vale {r}." if r else '. O papel fica com a casa.')


@unica.faz('quem_da_mais')
def _leilao(E, pid, k, n, peca=None, alvo=None, minimo=None, **x):
    """`mercado.py leilao PEÇA [minimo=N]`: as bolsas mais gordas do lugar dão lance, e o maior leva. Ninguém dá o que não tem. (O conserto da prata) E ninguém dá mais que um terço da bolsa
    (BOLSA_FREGUES, como na Medida): o lance ia até a bolsa inteira, e o arremate não enche o balcão da loja. Uma espada Rara por leilão, na capital, numa estação, contra vender as mesmas à loja:
    +1.092 / +3.359 / +4.279 de prata (Recebida / Firmada / Plena; o teto é 546 / 1.092 / 1.820); com o terço, +399 / +931 / +1.058"""
    import estado, mercado
    p = mercado._vivo(E, pid); lid = p['lugar']; it = E['itens']['itens'].get(peca) or sys.exit(f'não há o item "{peca}" no Livro de Itens. Nada mudou.')
    if it.get('dono') != pid or it.get('uso') or it.get('maldita') or it['tipo'] not in mercado.LOJA_PECAS: sys.exit(f"{it['nome']} tem de ser dele, guardada, sem maldição, e coisa que se leiloe. Nada mudou.")
    vendavel(E, pid, peca, lid)      # (variedade) lid: o leilão é do lugar
    if _nao_vende(E, lid, peca): sys.exit(f"{it['nome']} já foi a leilão aqui e ninguém a quis: não vende neste lugar até o Dia {_nao_vende(E, lid, peca)}. Nada mudou.")
    val = max(1, mercado.valor_em(E, lid, it))      # (variedade) valor_em: o preço desta praça
    s = estado.sorte(E, f'leilao|{lid}|{peca}|{_dia(E)}'); qs = sorted(_moradores(E, lid), key=lambda q: (-_p(E, q)['moedas'], q))[:n['lances']]
    lances = sorted(((min(int(_p(E, q)['moedas']) // BOLSA_FREGUES, math.floor(val * n['ate_do_valor'] * s.uniform(0.5, 1))), q) for q in qs), reverse=True); lances = [(v, q) for v, q in lances if v >= 1]
    mn = int(minimo) if str(minimo or '').isdigit() else mercado.paga_peca(E, pid, it, lid) if it['cat'] <= M.PECA_LOJA_ATE else math.floor(val * 0.4)
    ef = unica.gasta(E, pid, k, alvo=lid); diz = ', '.join(f"{_nm(E, q)} {v}" for v, q in lances) or 'ninguém'
    if not lances or lances[0][0] < mn:
        pq = _blocos(E, pid, n['blocos'], ef + [_poe(pid, 'encalhe', dict(_u(p, 'encalhe') or {}, **{f'{lid}|{peca}': _dia(E) + 7}))], f"{p['nome']} leva {it['nome']} a leilão {estado.em(E, lid)}, e ninguém chega ao mínimo", 'venda')
        return f"Lances: {diz} (um lance vai até um terço da bolsa de quem o dá). Ninguém chega aos {mn} do mínimo: {it['nome']} volta com ele, e não vende em lugar nenhum dali por 7 dias" + _parou(pq)
    v, q = lances[0]
    ef += [['pessoa', q, 'moedas', 'soma', -v], ['pessoa', pid, 'moedas', 'soma', v], ['item', peca, 'dono', 'poe', q], ['item', peca, 'historia', 'junta', f"Dia {_dia(E)}: arrematada por {_nm(E, q)} {estado.em(E, lid)}, por {v} de prata"]]
    if len(lances) > 1: ef += _lembra(E, lances[1][1], q, f"levou {it['nome']} no leilão, na minha cara", -1)
    og = __import__('nome_lamina').vendida(E, pid, peca, ef)      # (a equipe, nome) o orgulho da obra vai embora com a peça arrematada, como na loja
    ef += mercado._treino(E, pid, v); pq = _blocos(E, pid, n['blocos'], ef, f"{p['nome']} leiloa {it['nome']} {estado.em(E, lid)}: {_nm(E, q)} leva por {v} de prata", 'venda', quem=[q])
    return f"{p['nome']} grita no caixote. Lances: {diz}. {_nm(E, q)} leva {it['nome']} por {v} de prata (vale {mercado._m(round(val))})" + (f"; {_nm(E, lances[1][1])} vai lembrar" if len(lances) > 1 else '') + _parou(pq) + (f' {og}' if og else '')


def _nao_vende(E, lid, peca):
    """o dia até quando a peça encalhada no leilão não vende naquele lugar (None: vende)"""
    ds = [d for q in E['gente'].values() if isinstance(q, dict) for k, d in (_u(q, 'encalhe') or {}).items() if k == f'{lid}|{peca}' and d > _dia(E)]
    return max(ds) if ds else None


PORTA_COISA = 1             # de porta em porta vendem-se coisas até esta categoria (Comuns e Incomuns)
@unica.faz('porta_em_porta')
def _porta_em_porta(E, pid, k, n, coisa=None, n_=None, alvo=None, **x):
    """`mercado.py porta COISA N`: vende onde não há loja, ou onde a gaveta está vazia: quem paga é a gente da casa, com a prata dela"""
    import estado, mercado
    p = estado.presente(E, pid, 'bater de porta em porta'); lid = p['lugar']; l = E['lugares'][lid]; vazia = mercado.caixa(E, lid) < n['ate_prata']; onde = n['onde']
    if not (onde.startswith('qualquer') and _povoado(E, lid) or l.get('tipo') in ('posto', 'aldeia') or 'gaveta' in onde and vazia and _povoado(E, lid)): sys.exit(f"neste degrau vende-se de porta em porta em: {onde}. Nada mudou.")
    q = mercado._quantos(n_ or 1); mercado._base(coisa, E, pid); c = M.le_materia(coisa)[1]      # (variedade)
    if (c or 0) > PORTA_COISA: sys.exit('de porta em porta vende-se coisa Comum e Incomum. Nada mudou.')
    if (p.get('carga') or {}).get(coisa, 0) < q: sys.exit(f"{p['nome']} não carrega {q} de {mercado.nome_bem(coisa)}. Nada mudou.")
    ha = sorted(_moradores(E, lid), key=lambda y: (-_p(E, y)['moedas'], y)); prata = min(n['ate_prata'], mercado.paga(E, pid, coisa, q)); falta = prata; ef = unica.gasta(E, pid, k, alvo=lid); paga = []
    if mercado.paga(E, pid, coisa, q) > n['ate_prata']: sys.exit(f"{q} de {mercado.nome_bem(coisa)} valem mais que os {n['ate_prata']} de prata que a ronda rende: leve menos. Nada mudou.")
    for y in ha:                                            # cada casa compra um pouco: até um terço da bolsa, ninguém fica sem
        v = min(falta, int(_p(E, y)['moedas'] // 3))
        if v >= 1: ef.append(['pessoa', y, 'moedas', 'soma', -v]); paga.append(y); falta -= v
        if falta <= 0: break
    leva = prata - falta
    if leva < 1: sys.exit('ninguém aqui tem prata que chegue para isto. Nada mudou.')
    v = q if not falta else max(1, math.floor(q * leva / prata)); ef += [['pessoa', pid, 'moedas', 'soma', leva], ['pessoa', pid, 'carga.' + coisa, 'soma', -v]] + mercado._treino(E, pid, leva)
    ef += [['estoque', lid, coisa, 'soma', v]]              # o que a casa comprou é do lugar: não some do mundo
    pq = _blocos(E, pid, n['blocos'], ef, f"{p['nome']} vende {v} de {mercado.nome_bem(coisa)} de porta em porta {estado.em(E, lid)}, por {leva} de prata", 'venda')
    return f"{p['nome']} vende {v} de {mercado.nome_bem(coisa)} por {leva} de prata, em {len(paga)} {_s(len(paga), 'casa', 'casas')}" + _parou(pq) + '\n' + _verdades(E, pid, 'de Porta em Porta', n['verdades'], 'quem abriu a porta ' + estado.em(E, lid))


@unica.faz('cadeira_da_cama')
def _cadeira(E, pid, k, n, ids=None, **x):
    """`habilidade.py cadeira ID [ID]`: o dia ao pé da cama: cada dia vale mais repouso, e a doença tira menos"""
    import estado
    qs = _ids(E, pid, ids, n['pessoas'], eu=False); estado.presente(E, pid, 'ficar ao pé da cama')
    if not qs or pid in qs: sys.exit('ao pé da cama de quem? `habilidade.py cadeira ID`. Nada mudou.')
    if not any(_p(E, q).get('feridas') or _u(_p(E, q), 'doente') for q in qs): sys.exit('nenhum deles tem ferida nem doença. Nada mudou.')
    ef = unica.gasta(E, pid, k, sem=('materia_custa',)) + _paga_materia(E, pid, 'erva', n['materia_custa']['erva'] * len(qs), 'a Cadeira ao Pé da Cama'); sara = 0
    for q in qs:
        e, s = _repousa(E, q, n['repouso_dias']); sara += s; ef += e
        if _u(_p(E, q), 'doente'): ef += [_poe(q, 'doente', dict(_u(_p(E, q), 'doente'), resiste=n['resiste'], cuidado=_dia(E)))]
    pq = _blocos(E, pid, n['blocos'], ef, f"{_nm(E, pid)} puxa a cadeira e fica ao pé da cama de {' e '.join(_nm(E, q) for q in qs)}", 'cura', quem=qs, esforco='nada')
    return f"{_nm(E, pid)} não se levanta: {', '.join(_nm(E, q) for q in qs)} {_s(len(qs), 'ganha', 'ganham')} {_virg(n['repouso_dias'])} {_s(n['repouso_dias'], 'dia', 'dias')} de repouso" + (f"; {sara} {_s(sara, 'ferida sara', 'feridas saram')}" if sara else '') + f", e a febre tira {_pct(n['resiste'])} a menos hoje" + _parou(pq)


@unica.faz('decalque')
def _decalque(E, pid, k, n, peca=None, **x):
    """`encanto.py decalque ITEM`: copia o traço; depois `encanto.py gravar OUTRO FEITIÇO decalque` grava sem saber o feitiço"""
    import estado
    it = E['itens']['itens'].get(peca) or sys.exit(f'não há o item "{peca}" no Livro de Itens. Nada mudou.'); dono = it.get('dono'); p = _p(E, pid)
    if it['cat'] > 3 if n['categoria_teto'] == 4 else it['cat'] >= n['categoria_teto']: sys.exit('a runa de peça acima da Épica não passa para a pele. Nada mudou.')
    en = [(i, e) for i, e in enumerate(it.get('encantos') or []) if T.FEITICOS[e['feitico']]['grau'] <= n['grau_max']]
    if not en: sys.exit(f"{it['nome']} não tem encanto de feitiço até o grau {n['grau_max']}. Nada mudou.")
    if dono in E['gente'] and dono != pid: _gente(E, pid, dono)
    elif dono is None and it.get('onde') != estado.onde(E, pid): sys.exit(f"{it['nome']} não está aqui. Nada mudou.")
    L = (_u(p, 'decalque') or {}).get('L', [])
    if len(L) >= n['guarda']: sys.exit(f"{p['nome']} já guarda {len(L)} {_s(len(L), 'decalque', 'decalques')}. Nada mudou.")
    i, e = en[0]; ef = unica.gasta(E, pid, k) + [_poe(pid, 'decalque', dict(L=L + [dict(feitico=e['feitico'], grau=e['grau'], soma=n['soma'])]))]
    ef += [['item', peca, 'encanto', 'gasta', i], _poe(pid, 'muda', dict(_u(p, 'muda') or {}, **{f'{peca}|{i}': _dia(E) + n['muda_dias']}))]
    aviso = ''
    if dono in E['gente'] and dono != pid:
        import gente
        if gente.opiniao(E, dono, pid)[0] < 3: ef += _lembra(E, dono, pid, f"copiou a runa de {it['nome']} sem me pedir", n['opiniao_se_percebe']); aviso = f" {_nm(E, dono)} não deixou, e lembra ({n['opiniao_se_percebe']})".replace('-', '−')
    pq = _blocos(E, pid, n['blocos'], ef, f"{p['nome']} tira o decalque da runa de {it['nome']}", 'encantar')
    return f"O carvão mostra {n['le']}: {T.nome_feitico(e['feitico'])}, grau {e['grau']}. O traço passa para a pele, e a runa de {it['nome']} fica muda um dia.{aviso}" + _parou(pq)


def com_decalque(E, pid, f):
    """(encanto.gravar … decalque) (o registro do decalque de `f`, o efeito de gastá-lo), ou a recusa"""
    p = _p(E, pid); L = (_u(p, 'decalque') or {}).get('L', []); m = next((m for m in L if m['feitico'] == f), None)
    if not m: sys.exit(f"{p['nome']} não guarda decalque de {T.nome_feitico(f)}. Nada mudou.")
    L = list(L); L.remove(m); return m, _poe(pid, 'decalque', dict(L=L) if L else None)


@unica.faz('nome_no_caderno')
def _caderno_fora(E, pid, k, n, alvo=None, promessa=None, dias=None, **x):
    """`fala.py caderno QUEM "a promessa" [dias=N]`: a promessa que o outro fez diante dele fica escrita, com dia: se a quebra, os que souberam lembram"""
    b = _gente(E, pid, alvo); d = int(dias) if str(dias or '').isdigit() else 28
    if not promessa: sys.exit('que promessa? `fala.py caderno QUEM "a promessa" [dias=N]`. Nada mudou.')
    L = (_u(_p(E, pid), 'caderno') or {}).get('L', []); reg = dict(quem=alvo, diz=promessa, ate=_dia(E) + max(1, d), peso=n['opiniao_se_quebra'])
    _blocos(E, pid, 0, unica.gasta(E, pid, k, alvo=alvo) + [_poe(pid, 'caderno', dict(L=L + [reg]))], f"{_nm(E, pid)} escreve o nome de {b['nome']} no caderno", 'fala', quem=[alvo])
    return f"No caderno: {b['nome']}, \"{promessa}\", até o Dia {reg['ate']}. Cumpriu: `fala.py caderno {alvo} cumpriu`. Quebrou: `fala.py caderno {alvo} quebrou` (os que souberam lembram {n['opiniao_se_quebra']}).".replace('-', '−')


def caderno(E, pid, alvo=None, promessa=None, dias=None, solto=(), **x):
    """`fala.py caderno QUEM cumpriu|quebrou`: fecha a linha do caderno (o que houve é do Mestre; a conta é do motor); com outra coisa, escreve"""
    import estado
    if promessa not in ('cumpriu', 'quebrou'): return unica.usa(E, pid, 'nome_no_caderno', alvo=alvo, promessa=promessa, dias=dias)
    L = (_u(_p(E, pid), 'caderno') or {}).get('L', []); m = next((m for m in L if m['quem'] == alvo), None) or sys.exit(f"não há linha de {_nm(E, alvo)} no caderno. Nada mudou.")
    ef = [_poe(pid, 'caderno', dict(L=[y for y in L if y is not m]) if len(L) > 1 else None)]; lid = _p(E, alvo).get('lugar')
    viram = [q for q in _moradores(E, lid, (alvo,))][:6] if promessa == 'quebrou' else []
    for q in viram: ef += _lembra(E, q, alvo, f"quebrou a palavra: {m['diz']}", m['peso'])
    estado.aplica(E, 'fala', ef, onde=lid, quem=[pid, alvo], texto=f"{_nm(E, alvo)} {promessa} a palavra: {m['diz']}")
    return f"{_nm(E, alvo)} {promessa} a palavra (\"{m['diz']}\")" + (f": {len(viram)} dos que souberam lembram dele {m['peso']}".replace('-', '−') if viram else '') + '. A linha está riscada.'


# ---------- O QUE ENTRA NO EVENTO DE OUTRO SCRIPT ----------
JUNTA = []                  # os efeitos (o preço da única) que vão no PRÓXIMO evento do ato que ela abre por dentro (o masmorra.abrir, o encanto.gravar): um ato, um evento
def leva(dias=0):
    """(o ato que recebe) os efeitos que a única deixou para o evento dele (o que depende do tratamento é função dos dias que ele deu)"""
    out = [y for x in JUNTA for y in (x(dias) if callable(x) else [x])]; JUNTA.clear(); return out


@unica.faz('porta_abaixo')
def _porta_abaixo(E, pid, k, n, sala=None, **x):
    """`masmorra.py abrir SALA marreta`: não força a porta: derruba, com batente e tudo"""
    import estado, masmorra, manha as mh
    p, d = masmorra._minha(E, pid, fases=('anda',)); w = estado.pecas(E, pid)['arma']; sid = d['sala']; pt = masmorra.porta(E, sid, sala) if sala in masmorra._viz(E, sid) else None
    if not pt or pt.get('estado') not in ('trancada', 'emperrada'): sys.exit('é na porta trancada ou emperrada de uma sala vizinha. Nada mudou.')
    if not w or w.get('familia') not in mh.TM.ARROMBAR_ARMAS: sys.exit(f"{p['nome']} precisa de uma arma de peso na mão. Nada mudou.")
    if pt.get('material', 'madeira') != 'madeira' and not n['vale_na_barra']: sys.exit('a porta de ferro e a de pedra só caem na Plena. Nada mudou.')
    iid = next(i for i, y in E['itens']['itens'].items() if y.get('dono') == pid and y.get('uso') == 'arma'); mid = d['masmorra']
    m = unica.pode(E, pid, k, item=iid)
    if m: sys.exit(m + '. Nada mudou.')
    JUNTA[:] = unica.gasta(E, pid, k, item=iid) + ([_poe(pid, 'derruba', dict(sala=sala, ate=estado.agora(E) + 1))] if n['surpresa'] else [])
    try:
        with _modo(MANHA, onde=sid, arrombar=n['abre'], perigo=n['perigo']): R = masmorra.abrir(E, pid, sala, 'força', pid)
    finally: JUNTA.clear()
    caiu = (masmorra.porta(E, sid, sala) or {}).get('estado') == 'arrombada'
    return R['texto'] + (f"\nA porta vai ao chão com o batente (o alarme subiu mais {n['perigo']})." + (' Quem estava atrás fica debaixo dela: a luta ali abre com eles surpreendidos (entre já).' if n['surpresa'] else '') if caiu else f"\nO batente aguenta (o alarme subiu mais {n['perigo']}).")


def alarme_mais(): return MANHA.get('perigo') or 0           # (masmorra.abrir) o que o derrubar soma no alarme, além do que o arrombar já soma


def derrubou(E, pid, sid, viu, surp):
    """(masmorra._ve_quem) a folha que caiu em cima de quem estava atrás: eles são os surpreendidos"""
    m = _u(_p(E, pid), 'derruba'); return ('grupo', 'B') if _vale(E, m) and m['sala'] == sid else (viu, surp)


def grava_decalque(E, pid, peca=None, feitico=None, para=None, blocos=None, nucleo=None, **x):
    """`encanto.py gravar OUTRO FEITIÇO decalque`: grava o feitiço do decalque sem saber lançá-lo; o resto do preço é o de sempre"""
    import encanto
    m, ef = com_decalque(E, pid, feitico); JUNTA[:] = [ef]
    try:
        with _modo(GRAVA, decalque=m, pid=pid): R = encanto.gravar(E, pid, peca, feitico, para=para, blocos=int(blocos) if str(blocos or '').isdigit() else None, nucleo=nucleo)
    finally: JUNTA.clear()
    return R['texto'] + f"\n(o Decalque: o traço de grau {m['grau']}" + (f", +{m['soma']} na obra" if m['soma'] else '') + ')'


GRAVA = {}                  # a gravação de agora: o decalque que a mão segue
def decalcado(p, f):
    """(encanto.gravar) o registro do decalque que esta gravação segue (None: grava quem sabe)"""
    m = GRAVA.get('decalque'); return m if m and m['feitico'] == f else None


# ---------- a vela, a noite dos outros ----------
def _noite_vela(E, pid, n, dormem):
    """os efeitos da vela: o preço da noite de quem fica, e o repouso de quem dorme ao lado"""
    return unica.gasta(E, pid, 'lamparina_acesa') + [_poe(q, 'noite', dict(repouso=n['repouso_ermo'], ate_dia=_dia(E) + (1 if E['relogio']['bloco'] < M.BLOCOS_DIA - 1 else 0))) for q in dormem]


@unica.faz('lamparina_acesa')
def _lamparina(E, pid, k, n, blocos=2, **x):
    """`viagem.py acampa N vela` · `masmorra.py descansar N vela`: fica acordado ao pé da luz para que os outros durmam (o alcance: `vale_para` todos os que dormem ali, menos ele)"""
    import estado
    if not n['vale_para'].startswith('todos'): return ''
    if estado.descida(E, pid): return descansa_vela(E, pid, blocos)
    return acampa_vela(E, pid, blocos)


def _vela_de(E, pid, com):
    if len(com) < 1: sys.exit('a vela é para o sono dos outros, e não há ninguém com ele. Nada mudou.')
    m = unica.pode(E, pid, 'lamparina_acesa')
    if m: sys.exit(m + '. Nada mudou.')
    return _num(E, _p(E, pid), 'lamparina_acesa')


def acampa_vela(E, pid, blocos=2, **x):
    """dormem os outros; ele não. Ninguém é pego de surpresa: o encontro da noite é visto antes"""
    import estado, viagem, ato, corpo
    v = viagem.minha(E, pid); todos = viagem._todos(E, pid, v); com = [q for q in todos if q != pid]; b = int(blocos) if str(blocos).isdigit() else 0
    if v['fase'] != 'anda': sys.exit('resolva antes o que está à frente. Nada mudou.')
    if not 1 <= b <= M.BLOCOS_DIA: sys.exit(f'de 1 a {M.BLOCOS_DIA} blocos. Nada mudou.')
    n = _vela_de(E, pid, com); eu = estado.eu(E); ator = eu if eu in com else com[0]; ef0 = _noite_vela(E, pid, n, com)
    for i in range(b):
        enc = viagem._encontro(E, pid, dict(v, feitos=v['feitos'] + 100 + i)); mao = [] if pid == eu else corpo.bloco(E, pid, 'nada')
        ato.passa(E, ator, 1, 'dormir', dorme='chao', texto=f"os outros dormem {estado.em(E, v['estrada'])}, e {_nm(E, pid)} fica ao pé da vela", com=[q for q in com if q != ator], para=False, uso='estrada', mais=lambda _: (ef0 if i == 0 else []) + mao)
        if enc:
            v = dict(viagem.minha(E, pid), fase='encontro', encontro=dict(enc, viu='nós' if n['sem_surpresa'] and enc['tipo'] == 'bicho' else enc['viu'], vela=True)); viagem._marca(E, pid, v, f"{viagem._diz_enc(E, enc)} no acampamento")
            return f"{_nm(E, pid)} vê primeiro, à luz da vela (ninguém é surpreendido): {viagem.le(E, pid)}"
    return f"Os outros dormiram {b} {_s(b, 'bloco', 'blocos')} na estrada, e {_nm(E, pid)} não pregou o olho: a noite vale a eles {_virg(n['repouso_ermo'])} dia de repouso. `viagem.py segue` continua."


def descansa_vela(E, pid, blocos=2, **x):
    import estado, masmorra, ato
    d = estado.descida(E, pid) or sys.exit('não há descida aberta. Nada mudou.'); com = [q for q in masmorra._grupo(E, pid, d) if q != pid]; n = _vela_de(E, pid, com)
    ef = _noite_vela(E, pid, n, com); b = int(blocos) if str(blocos).isdigit() else 0
    if not 1 <= b <= M.BLOCOS_DIA: sys.exit(f'de 1 a {M.BLOCOS_DIA} blocos. Nada mudou.')
    if masmorra.ocupada(E, d['sala']): sys.exit('há quem more aqui, de pé: não se dorme com eles olhando. Nada mudou.')
    estado.aplica(E, 'masmorra', ef, onde=d['sala'], quem=[pid] + com, texto=f"{_nm(E, pid)} acende a vela e fica acordado"); return masmorra.descansar(E, pid, b, vigia=pid)['texto'] + f"\nA vela: a noite vale a quem dormiu {_virg(n['repouso_ermo'])} dia de repouso."


# ---------- a febre (a peste do mundo) ----------
FEBRE = dict(contra=26, bloco=1, mao=2, pega=22)      # tratar a febre: 2d20 + a Sabedoria (ou a Afinidade) + a mão de cura contra o número; a mão de Treinado; `pega`: o Vigor de quem entra na casa marcada
def febre(E, q, dano):
    """(peso.verbo 'adoece') o que a febre tira de `q`: menos, de quem tem alguém ao pé da cama; e ele fica doente (a marca). Devolve (o dano, os efeitos)"""
    m = _u(_p(E, q), 'doente') or {}; dano = int(dano * (1 - poupa(E, _p(E, q)['lugar']))); v = int(dano * (1 - m['resiste'])) if m.get('resiste') and _dia(E) - m.get('cuidado', -99) <= 7 else dano
    return v, [_poe(q, 'doente', dict(desde=_dia(E), dano=v))]


def doente(E, pid, alvo=None, **x):
    """`cura.py doente PACIENTE`: trata a febre: um bloco leve e um remédio; passou, a febre sai, e volta o PV que ela tirou. É de qualquer mão de cura de Treinado; quem Já Teve Isso rola dois dados"""
    if unica.tem(_p(E, pid), 'ja_tive', E) and unica.pode(E, pid, 'ja_tive', alvo=alvo) is None: return unica.usa(E, pid, 'ja_tive', alvo=alvo)
    return _doente_cura(E, pid, alvo)


def _doente_cura(E, pid, alvo, dd=None):
    """dd: (o nome da única, os efeitos dela): dois dados, declarados antes, e fica o melhor"""
    import estado, teste
    p = estado.presente(E, pid, 'tratar aqui'); b = _gente(E, pid, alvo); m = _u(b, 'doente')
    if not m: sys.exit(f"{b['nome']} não tem a febre. Nada mudou.")
    mao = (p.get('maestria') or {}).get('cura', 0) if isinstance(p.get('maestria'), dict) else 0
    if mao < FEBRE['mao'] and not dd: sys.exit('tratar a febre pede mão de cura de Treinado. Nada mudou.')
    if m.get('tratado') == _dia(E): sys.exit(f"{b['nome']} já foi tratado hoje. Nada mudou.")
    q = alvo if (b.get('carga') or {}).get('remédio', 0) >= 1 else pid
    if (_p(E, q).get('carga') or {}).get('remédio', 0) < 1: sys.exit('tratar gasta 1 remédio, e nenhum dos dois leva. Nada mudou.')
    ef = [['pessoa', q, 'carga.remédio', 'soma', -1], ['pessoa', pid, 'treino.cura', 'soma', 1]] + (dd[1] if dd else [])
    rs = [teste.rola(E, f"tratar a febre de {b['nome']}" + (f" ({i + 1}º dado, declarado antes: {dd[0]})" if dd else ''), 'Sabedoria' if estado.doze(E) else 'Afinidade', T.cd(FEBRE['contra']), mais=mao, quem=pid) for i in range(2 if dd else 1)]; r = max(rs, key=lambda y: y['total'])
    if r['passou']: ef += [_poe(alvo, 'doente', None), ['pessoa', alvo, 'pv', 'soma', min(m.get('dano', 0), estado.pv_max(b) - b['pv'])]] + (_lembra(E, alvo, pid, 'tirou a febre de mim', 2) if alvo != pid else [])
    else: ef.append(_poe(alvo, 'doente', dict(m, tratado=_dia(E))))
    pq = _blocos(E, pid, FEBRE['bloco'], ef, f"{p['nome']} trata a febre de {b['nome']}", 'cura', com=[alvo])
    return '\n'.join(teste.diz(E, y) for y in rs) + '\n' + (f"A febre de {b['nome']} quebra, e volta o que ela tinha levado (PV {_p(E, alvo)['pv']})" if r['passou'] else f"A febre não larga {b['nome']} hoje") + _parou(pq)


# ---------- o que se vê sem dado, e o que a classe já deu ----------
def olha(E, pid, alvo=None, **x):
    """`encanto.py olha [PEÇA|PESSOA]`: o Olho de Runa: o encanto nas peças de quem está aqui (e na prateleira), sem gastar nada"""
    import estado
    n = _num(E, _p(E, pid), 'olho_runa') or sys.exit(f"{_nm(E, pid)} não tem o Olho de Runa. Nada mudou."); lid = estado.onde(E, pid); I = E['itens']['itens']
    ids = [alvo] if alvo in I else [i for i, it in I.items() if (it.get('dono') == alvo if alvo else it.get('dono') and it['dono'] != pid and estado.onde(E, it['dono']) == lid or it.get('onde') == lid) and it['tipo'] in estado.COM_ENCANTO]
    L = [(i, I[i], _olho_runa(E, _p(E, pid), n, it=I[i])) for i in ids]; L = [(i, it, t) for i, it, t in L if alvo or t != 'sem encanto']
    return '\n'.join(f"  {it['nome']} [`{i}`]" + (f", de {_nm(E, it['dono'])}" if it.get('dono') in E['gente'] else '') + f": {t}" for i, it, t in L) or 'nenhuma peça à vista tem encanto.'


def truque_falta(E, pid):
    """[os feitiços que o Truque Guardado ainda lhe deve], e quantos"""
    p = _p(E, pid); n = _num(E, p, 'ps_arc_truque')
    if not n: return [], 0
    q, g = _arc_truque(E, p, n); m = (_u(p, 'truque') or {}).get('n', 0); t = p.get('tradicao') or _tradicao(p)
    return ([f for f, y in T.FEITICOS.items() if y['de'] == t and 1 <= y['grau'] <= g and not y.get('base') and not y.get('var') and f not in (p.get('feiticos') or [])], q - m) if m < q else ([], 0)      # (variedade) var


def truque(E, pid, feitico=None, **x):
    """`magia_mundo.py truque [FEITIÇO]`: o Truque Guardado (sem o nome, diz os que pode escolher): o feitiço de grau 1 da tradição que ele já nasceu sabendo (escolhe-se uma vez; dois, na Plena)"""
    L, q = truque_falta(E, pid)
    if not q or not L: sys.exit(f"{_nm(E, pid)} não tem feitiço guardado a escolher. Nada mudou.")
    if feitico not in L: sys.exit(f"escolha um de: {', '.join(L)}. Nada mudou.")
    p = _p(E, pid); _blocos(E, pid, 0, [['pessoa', pid, 'feitico', 'aprende', feitico], _poe(pid, 'truque', dict(n=(_u(p, 'truque') or {}).get('n', 0) + 1))] + ([] if p.get('tradicao') else [['pessoa', pid, 'tradicao', 'poe', _tradicao(p)]]), f"{p['nome']} sabe {T.nome_feitico(feitico)} desde sempre", 'estudar')
    return f"{p['nome']} já sabia {T.nome_feitico(feitico)}, sem estudo." + (f" Falta escolher {q - 1}." if q > 1 else '')


# ==================== AS PORTAS QUE LEEM O QUE FICOU ====================
def do_corpo(p): return _classe(p) or any(k.startswith('u_') for k in p.get('marca') or {})      # (corpo.py) quem tem classe, ou quem leva coisa de uma única de outro (o caldo, a vela, a tala)


BLOCO = []                  # f(E, pid, p, esforco, dorme) → efeitos de UM bloco
REPOUSA = []                # f(E, pid, p) → quanto o dia que acaba vale de repouso (o maior vale)
VIRADA = []                 # f(E, pid, p) → None: o que vence na virada, pessoa por pessoa (cada uma aplica o evento dela)
VOCE = []                   # f(E, pid, p) → [linhas da MESA do personagem]
MESTRE = []                 # f(E, pid, p) → [linhas do SÓ O MESTRE]
def porta_(L):
    def d(fn): L.append(fn); return fn
    return d


def bloco(E, pid, esforco, dorme):
    """(corpo.bloco) os efeitos de UM bloco no corpo: o sono, o esforço"""
    p = _p(E, pid); return [x for f in BLOCO for x in f(E, pid, p, esforco, dorme) or []]


def repousa(E, pid, dias):
    """(corpo.virada) quanto o dia que acaba vale de repouso às feridas dele: 1 ou 0 pela regra; no ermo, o que o caldo, a vela e o musgo derem. O dia em que lutou não repousa ninguém"""
    if dias: return dias
    p = _p(E, pid)
    if _marca(p, 'luta_dia') == _dia(E): return 0
    return max([0] + [f(E, pid, p) or 0 for f in REPOUSA])


@porta_(BLOCO)
def _dorme_do_caldo(E, pid, p, esforco, dorme):
    m = _u(p, 'caldo')
    if dorme and _vale(E, m) and not m.get('dormiu'): return [['pessoa', pid, 'cansaco', 'soma', m['cansaco']], _poe(pid, 'caldo', dict(m, dormiu=True))]


@porta_(REPOUSA)
def _repousa_ermo(E, pid, p): return max([m['repouso'] for m in (_u(p, 'caldo'), _u(p, 'noite')) if _vale(E, m) and m.get('repouso')] + [0])


def virada(E):
    """(magia_mundo.virada) o dia virou: os prazos das únicas (a dívida cobra, o papel vence, a pedra chama, a peça trocada dá pela falta)"""
    unica._dominios()
    for pid in list(E['gente']):
        p = E['gente'][pid]
        if not isinstance(p, dict) or p.get('estado') != 'vivo': continue
        if any(k.startswith('u_') for k in p.get('marca') or {}):
            for f in VIRADA: f(E, pid, E['gente'][pid])
    for f in MUNDO: f(E)


MUNDO = []                  # f(E): o que a gente do mundo faz com as únicas dela, uma vez por dia
def _ap(E, pid, ef, texto, lid=None):
    import estado
    estado.aplica(E, 'virada', ef, onde=lid or estado.onde(E, pid), quem=[pid], texto=texto)


@porta_(VIRADA)
def _v_deve(E, pid, p):
    if _u(p, 'deve'): cobra(E, pid)


@porta_(VIRADA)
def _v_casaco(E, pid, p):
    m = _u(p, 'casaco')
    if m and _dia(E) > m['dia']: _ap(E, pid, m['ef'] + [_poe(pid, 'casaco', None)], m['texto'], m['onde'])      # não respondeu no dia: foi visto


@porta_(VIRADA)
def _v_reconhece(E, pid, p):
    m = _u(p, 'reconhece')
    if m and _dia(E) >= m['ate']: _ap(E, pid, __import__('sombra').ganha_dono(E, pid, m) + [_poe(pid, 'reconhece', None)], m['texto'], m['onde']); _mestre(E, m['texto'] + '.')


@porta_(VIRADA)
def _v_troca(E, pid, p):
    L = (_u(p, 'troca') or {}).get('L', []); v = [y for y in L if _dia(E) > y['ate'] and not y.get('soube')]
    for y in v:
        _ap(E, pid, [_poe(pid, 'troca', dict(L=[dict(z, soube=True) if z == y else z for z in (_u(_p(E, pid), 'troca') or {}).get('L', [])]))] + _noticia(E, _p(E, y['dono']).get('lugar'), f"sumiu {y['nome']} de {_nm(E, y['dono'])}, e no lugar havia outra coisa", 1, ('crime',)), f"{_nm(E, y['dono'])} dá pela falta de {y['nome']}")
        _mestre(E, f"{_nm(E, y['dono'])} deu pela falta de {y['nome']} (está com {_nm(E, pid)}): desconfia, e não sabe de quem.")


@porta_(VIRADA)
def _v_papel(E, pid, p):
    m = _u(p, 'papel')
    if m and _dia(E) > m['ate']: _ap(E, pid, [_poe(pid, 'papel', None)] + unica.solta(E, pid, 'papel_prata'), f"o papel de {m['prata']} de prata de {p['nome']} venceu: é papel")


@porta_(VIRADA)
def _v_gemea(E, pid, p):
    import estado
    for m in list((_u(p, 'gemea') or {}).get('pares', [])):
        q = _p(E, m['com']); P = [y for y in (_u(_p(E, pid), 'gemea') or {}).get('pares', []) if y['com'] != m['com']]
        if q.get('estado') != 'vivo': _ap(E, pid, [_poe(pid, 'gemea', dict(pares=P) if P else None)] + unica.solta(E, pid, 'pedra_gemea'), f"a pedra gêmea de {q.get('nome', m['com'])} esfria de vez"); _mestre(E, f"a pedra gêmea que {_nm(E, m['com'])} levava esfriou de vez no bolso de {p['nome']}.")
        elif _dia(E) > m['ate']: _ap(E, pid, [_poe(pid, 'gemea', dict(pares=P) if P else None)] + unica.solta(E, pid, 'pedra_gemea'), f"a pedra gêmea de {q['nome']} se esfarela")
        elif not q.get('jogador') and (q['pv'] < estado.pv_max(q) * 0.5 or any(f['grave'] for f in q.get('feridas') or [])): E.setdefault('turno', {}).setdefault('notas', []).append(_chama(E, m['com'], pid, None, f"{q['nome']} está ferido"))


@porta_(VIRADA)
def _v_vencem(E, pid, p):
    """o que só acaba: a marca sai do save (e a vaga do santo volta)"""
    for k, volta in (('santo', None), ('giz', None), ('boca', None), ('faixa', None), ('caldo', None), ('feira', None), ('noite', None), ('derruba', None), ('nao_volta', None), ('muda', None), ('encalhe', None)) + tuple((k, None) for k in (*ACABAM, *SO_HOJE)):
        m = _marca(_p(E, pid), 'u_' + k)
        if not isinstance(m, dict): continue
        if k == 'santo' and not _vale(E, m): _ap(E, pid, _santo_fim(E, pid, m), f"o santo de pau de {p['nome']} racha de velho")
        elif k in ('giz',) or k in POR_PECA:
            v = {i: y for i, y in m.items() if _vale(E, y)}
            if len(v) < len(m): _ap(E, pid, [_poe(pid, k, v or None)], f"o que se riscou para {p['nome']} se apaga")
        elif k in ('muda', 'encalhe'):
            v = {i: d for i, d in m.items() if d > _dia(E)}
            if len(v) < len(m): _ap(E, pid, [_poe(pid, k, v or None)], 'passou o prazo')
        elif k == 'nao_volta':
            if m['dia'] < _dia(E): _ap(E, pid, [_poe(pid, k, None)], 'passou o dia')
        elif k in SO_HOJE:
            if m.get('dia', 0) < _dia(E): _ap(E, pid, [_poe(pid, k, None)], 'passou o dia')
        elif not _vale(E, m): _ap(E, pid, [_poe(pid, k, None)], f"passa o que {p['nome']} levava de ontem")


ACABAM = ['sola', 'pano', 'duelo', 'pedra', 'sem_sombra']      # as outras marcas com prazo (`ate`, `ate_dia`) que só acabam
SO_HOJE = ('lido', 'cara', 'vendido', 'luta_unica', 'remate_solto')      # as que valem no dia em que se fez
POR_PECA = []               # as que são {peça: {ate...}}


def _santo_fim(E, q, m): return [_poe(q, 'santo', None)] + (unica.solta(E, m['de'], 'santo_de_pau') if m.get('de') in E['gente'] else [])


# ---------- a MESA e o SÓ O MESTRE ----------
@porta_(VOCE)
def _m_deve(E, pid, p):
    L = [_deve_diz(E, x) for x in _deve(p)]; out = [f"O que deve (a dívida e a palavra): {'; '.join(L)}."] if L else []
    m = _u(p, 'papel')
    if m: out.append(f"O papel que vale prata: {m['prata']} a receber {__import__('estado').em(E, m['lugar'])}, até o Dia {m['ate']} (`mercado.py recebe`, lá).")
    c = (_u(p, 'caderno') or {}).get('L', [])
    if c: out.append('No caderno: ' + '; '.join(f"{_nm(E, y['quem'])}: \"{y['diz']}\", até o Dia {y['ate']}" for y in c) + '.')
    if _u(p, 'casaco'): out.append('A MÃO FECHOU NO PANO DELE: `manha.py casaco larga=PEÇA|prata`, ou `manha.py casaco nao` (nada mais anda antes da resposta).')
    return out


LEVA_DIZ = {'boca': lambda E, m: f"{T.nome_feitico(m['f'])} na boca (`fazer solta em ALVO`)", 'faixa': lambda E, m: 'as juntas atadas', 'caldo': lambda E, m: f"o caldo grosso (+{m['coragem']} de coragem)", 'santo': lambda E, m: f"um santo de pau (até o Dia {m['ate_dia']})"}
@porta_(VOCE)
def _m_leva(E, pid, p):
    """o que ele leva pronto para a luta (ou para a noite)"""
    L = [f(E, _u(p, k)) for k, f in LEVA_DIZ.items() if _vale(E, _u(p, k))] + [f"o risco de {y['que']} em {E['itens']['itens'][i]['nome']}" for i, y in (_u(p, 'giz') or {}).items() if _vale(E, y) and i in E['itens']['itens']]
    g = [y for y in (_u(p, 'gemea') or {}).get('pares', []) if _dia(E) <= y['ate']]
    if g: L.append('a metade da pedra de ' + ', '.join(f"{_nm(E, y['com'])} (até o Dia {y['ate']})" for y in g))
    d = (_u(p, 'decalque') or {}).get('L', [])
    if d: L.append('o decalque de ' + ', '.join(f"{T.nome_feitico(y['feitico'])}, grau {y['grau']}" for y in d))
    out = [f"Leva, das únicas: {'; '.join(L)}."] if L else []
    q = truque_falta(E, pid)
    if q[1] and q[0]: out.append(f"O Truque Guardado: escolha {q[1]} que já sabia: {', '.join(q[0])} (`magia_mundo.py truque FEITIÇO`).")
    return out + _ve(E, pid)


@porta_(MESTRE)
def _s_ve(E, pid, p):
    """o que as passivas de ver dão a ele sem dado: o Mestre diz quando houver"""
    L = []; n = _num(E, p, 'dose_medida')
    if n: L.append(f"a Dose Medida: {p['nome']} vê, só de olhar, {_dose_medida(E, p, n, so_le=True)}: diga quando houver")
    if _num(E, p, 'olho_runa'): L.append(f"o Olho de Runa: `encanto.py olha [PEÇA|PESSOA]` diz o encanto da peça dos outros, sem dado")
    c = [y for y in (_u(p, 'caderno') or {}).get('L', []) if _dia(E) >= y['ate']]
    for y in c: L.append(f"o caderno: venceu a palavra de {_nm(E, y['quem'])} (\"{y['diz']}\"): cumpriu ou quebrou? (`fala.py caderno {y['quem']} cumpriu|quebrou`)")
    return L


def _eu_vivo(E):
    import estado
    pid = estado.eu(E); return pid if pid and _p(E, pid).get('estado') == 'vivo' else None


def voce(E):
    """(magia_mundo.voce) as linhas da MESA do personagem"""
    pid = _eu_vivo(E); return [x for f in VOCE for x in f(E, pid, _p(E, pid)) or []] if pid and do_corpo(_p(E, pid)) else []


def so_mestre(E):
    """(magia_mundo.so_mestre) o que é só do Mestre"""
    pid = _eu_vivo(E); return [x for f in MESTRE for x in f(E, pid, _p(E, pid)) or []] if pid and do_corpo(_p(E, pid)) else []


# ---------- as portas das Raras para cima: cada uma se põe na lista, e quem lê é o script ----------
FALHOU = []                 # f(E, pid, teste, r) → r: o teste do ladino que falhou, antes da consequência
ARMADILHA = []              # f(E, pid, a, atr, contra, linhas, ef) → True (safou-se)
BEBEU = []                  # f(E, pid, q, pocao, cat, ef) → texto
ESTUDO = []                 # f(E, pid, t, blocos) → blocos
def falhou(E, pid, teste, r):
    for f in FALHOU: r = f(E, pid, teste, r) or r
    return r


def armadilha(E, pid, a, atr, contra, linhas, ef): return any(f(E, pid, a, atr, contra, linhas, ef) for f in ARMADILHA)
def bebeu(E, pid, q, pocao, cat, ef): return ''.join(f(E, pid, q, pocao, cat, ef) or '' for f in BEBEU)


@porta_(BEBEU)
def _dose_medida_diz(E, pid, q, pocao, cat, ef):
    """a dose que só coube no corpo porque quem a deu mede"""
    import estado
    b = _p(E, q); n = estado.hoje(E, b, 'doses'); t = T.doses_dia(b['atributos']['Vigor']); L = quais(E, _p(E, pid), 'doses_dia', em=q)
    return f"O corpo aguenta mais esta ({', '.join(nm for nm, _ in L)}: {n + 1} no dia)." if L and t <= n < t + doses(E, pid, q) else ''

def estudo(E, pid, t, blocos):
    for f in ESTUDO: blocos = f(E, pid, t, blocos) or blocos
    return blocos


@unica.faz('costura_em_pe', onde='fora')
def _costura_fora(E, pid, k, n, alvo=None, **x):
    """`cura.py costura PACIENTE` (da Firmada em diante): a ferida grave, costurada em pé, vira leve. A ferida continua lá, com o repouso inteiro que falta à leve"""
    b = _gente(E, pid, alvo); i = next((i for i, f in enumerate(b.get('feridas') or []) if f['grave']), None)
    if i is None or not n['grave_vira_leve']: sys.exit(f"{b['nome']} não tem ferida grave a costurar. Nada mudou.")
    pt = b['feridas'][i]['parte']
    pq = _blocos(E, pid, 1, unica.gasta(E, pid, k, alvo=alvo) + [['ferida', alvo, 'sara', i], ['ferida', alvo, 'abre', pt, False], ['pessoa', pid, 'treino.cura', 'soma', 1]] + (_lembra(E, alvo, pid, 'me costurou em pé', 1) if alvo != pid else []), f"{_nm(E, pid)} costura {b['nome']} em pé", 'cura', com=[alvo] if alvo != pid else ())
    return f"A ferida grave ({pt}) de {b['nome']}, costurada, vira leve: pesa menos, e ainda pede o repouso dela. Um bloco, e {__import__('estado').tantos(n['materia_custa']['remédio'], 'remédio')}" + _parou(pq)


# ==================== AS RARAS PARA CIMA: A CURA ====================
TRATA = {}                  # o MODO deste tratamento: {dias: o repouso a mais}
def _mana(E, pid, n):
    """o preço em Mana de quem, na Plena, cobre com o corpo a Mana que falta (paga_em_cansaco: até essa fração, 1 de cansaço por 1): (o que o `gasta` não cobra, os efeitos)"""
    import estado
    q = n.get('mana_custa') or 0; fr = n.get('paga_em_cansaco') or 0; tem = int(estado.mana(_p(E, pid)))
    if not q or tem >= q or not fr or q - tem > int(q * fr): return (), []
    return ('mana_custa',), ([['pessoa', pid, 'mana', 'soma', -tem]] if tem else []) + [['pessoa', pid, 'cansaco', 'soma', q - tem]]


def _paga(E, pid, k, n, **c):
    """o preço e o limite, com a Mana que o corpo cobre (recusa antes do dado)"""
    sem, ef = _mana(E, pid, n); sem = tuple(sem) + tuple(c.get('sem') or ()); m = unica.pode(E, pid, k, **dict(c, sem=sem))
    if m: sys.exit(m + '. Nada mudou.')
    return unica.gasta(E, pid, k, **dict(c, sem=sem)) + ef


def _fid(q, f): return f"{q}|{f['parte']}|{f.get('dia', 0)}"                  # a ferida, para o limite que é por ferida
def _ferida_de(b, q, parte=None, grave=None):
    """(o índice, a ferida) a tratar: a da parte pedida; senão a grave, senão a de menos repouso"""
    L = [(i, f) for i, f in enumerate(b.get('feridas') or []) if (not parte or f['parte'] == parte) and (grave is None or bool(f['grave']) == grave)]
    if not L: sys.exit(f"{b['nome']} não tem {'ferida grave' if grave else 'ferida aberta'}{f' ({parte})' if parte else ''}. Nada mudou.")
    return max(L, key=lambda x: (x[1]['grave'], -x[1]['repouso'], -x[0]))


def _tratar(E, pid, alvo, ef, dias=0, sem_cobrar=False):
    """o tratamento de sempre (magia_mundo.tratar: o bloco, o remédio, a mão), com o que a única põe por cima, no mesmo evento"""
    import magia_mundo
    JUNTA[:] = ef
    try:
        with _modo(TRATA, dias=dias): return magia_mundo.tratar(E, pid, alvo, paga_=0 if sem_cobrar else None)
    finally: JUNTA.clear()


def _pena_poe(E, q, parte, **reg):
    """a ferida que pesa menos enquanto dura o que se pôs nela: marca.u_pena do ferido {L: [{parte, vezes, firmeza, ate_dia, com}]}"""
    L = [x for x in (_u(_p(E, q), 'pena') or {}).get('L', []) if x['parte'] != parte and _vale(E, x)]
    return _poe(q, 'pena', dict(L=L + [dict(parte=parte, **reg)]))


ACABAM_L = ('pena', 'pele')                                                    # as marcas {L: [{..., ate_dia}]}
@porta_(VIRADA)
def _v_listas(E, pid, p):
    for k in ACABAM_L:
        m = _u(_p(E, pid), k); L = (m or {}).get('L') or []; v = [x for x in L if _vale(E, x)]
        if len(v) < len(L): _ap(E, pid, [_poe(pid, k, dict(m, L=v) if v else None)], f"cai o que segurava a ferida de {p['nome']}")


@unica.faz('tala_de_ferro')
def _tala(E, pid, k, n, alvo=None, parte=None, **x):
    """`magia_mundo.py tratar ALVO tala`: a tala fina na medida do osso: a grave fecha antes e pesa menos na luta"""
    b = _gente(E, pid, alvo); i, f = _ferida_de(b, alvo, parte, grave='grave' in n['vale_para'] or None); fid = _fid(alvo, f)
    ef = _paga(E, pid, k, n, alvo=fid)
    import corpo
    if n['pena_da_ferida'] < 1: ef.append(_pena_poe(E, alvo, f['parte'], vezes=n['pena_da_ferida'], ate_dia=_dia(E) + max(1, math.ceil(corpo.dias_ferida(b, f) - f['repouso'])), com='a tala'))
    _bloco_antes(E, pid, n['blocos'], alvo, f"{_nm(E, pid)} bate a tala na medida de {b['nome']}")
    t = _tratar(E, pid, alvo, ef, n['repouso_dias']); return t + f"\nA tala de ferro {_ferida_onde(f)}: +{_virg(n['repouso_dias'])} de repouso" + (f"; enquanto fecha, pesa {_pct(n['pena_da_ferida'])} do que pesaria na luta" if n['pena_da_ferida'] < 1 else '') + '.'


def _ferida_onde(f): return __import__('caca').NA_PARTE.get(f.get('parte'), 'no corpo')
def _bloco_antes(E, pid, q, alvo, texto):
    """os blocos do preço antes do tratamento (a tala que se bate): sem eles, nada se fez"""
    if q and _blocos(E, pid, q, [], texto, 'cura', com=[alvo] if alvo != pid else ()): sys.exit(f"{_nm(E, pid)} para no meio: não se tratou.")


@unica.faz('segunda_pele')
def _segunda_pele(E, pid, k, n, alvo=None, parte=None, **x):
    """`magia_mundo.py tratar ALVO pele`: o couro fino cosido por cima: o dia de trabalho (na Plena, o de estrada) conta como cama para essa ferida"""
    b = _gente(E, pid, alvo); i, f = _ferida_de(b, alvo, parte); ef = _paga(E, pid, k, n, alvo=_fid(alvo, f)); L = [y for y in (_u(b, 'pele') or {}).get('L', []) if y['fid'] != _fid(alvo, f)]
    ef.append(_poe(alvo, 'pele', dict(L=L + [dict(fid=_fid(alvo, f), vale=n['repouso_de_pe'], estrada='estrada' in n['vale_para'], ate_dia=_dia(E) + n['dias'])])))
    return _tratar(E, pid, alvo, ef) + f"\nA segunda pele {_ferida_onde(f)}: por {n['dias']} dias, {n['vale_para']} vale {_pct(n['repouso_de_pe'])} de um dia de cama para ela."


def de_pe(E, pid):
    """(corpo.virada) o dia que não foi de cama: o que a Segunda Pele faz valer, ferida por ferida"""
    p = _p(E, pid); L = [y for y in (_u(p, 'pele') or {}).get('L', []) if _vale(E, y)]; ef = []; d = _dia(E)
    if not L or _marca(p, 'luta_dia') == d: return []
    import corpo
    for i, f in reversed(list(enumerate(p.get('feridas') or []))):
        y = next((y for y in L if y['fid'] == _fid(pid, f)), None)
        if y and (y['estrada'] or _marca(p, 'ermo_dia') != d): ef += [['ferida', pid, 'repousa', y['vale'], i]] + ([['ferida', pid, 'sara', i]] if f['repouso'] + y['vale'] >= corpo.dias_ferida(p, f) else [])
    return ef


@unica.faz('ponto_escrito')
def _ponto(E, pid, k, n, alvo=None, parte=None, **x):
    """`magia_mundo.py tratar ALVO ponto`: a costura em letra: a ferida pesa menos na luta, e o ferido resiste melhor a feitiço"""
    b = _gente(E, pid, alvo); i, f = _ferida_de(b, alvo, parte); ef = _paga(E, pid, k, n)
    ef.append(_pena_poe(E, alvo, f['parte'], vezes=n['pena_da_ferida'], firmeza=n['firmeza'], ate_dia=_dia(E) + n['dias'], com='o ponto escrito'))
    return _tratar(E, pid, alvo, ef) + f"\nO ponto escrito {_ferida_onde(f)}: por {n['dias']} dias pesa {_pct(n['pena_da_ferida'])} na luta, e {b['nome']} tem +{n['firmeza']} de Firmeza contra feitiço."


@unica.faz('febre_na_pedra')
def _febre_pedra(E, pid, k, n, alvo=None, **x):
    """`magia_mundo.py tratar ALVO pedra`: o mal vai para a pedra: o enjoo sai, a ferida ganha um dia, a maldição recua. A pedra fica no lugar, quente"""
    import estado
    b = _gente(E, pid, alvo); ef = _paga(E, pid, k, n); fez = []; vai = []; ld = (_u(b, 'pedra_mal') or {})
    if n['tira_enjoo'] and isinstance(_marca(b, 'enjoo'), dict) and _marca(b, 'enjoo').get('ate', -1) >= estado.agora(E): ef.append(['pessoa', alvo, 'marca.enjoo', 'poe', None]); fez.append('o enjoo sai'); vai.append('o enjoo')
    if n.get('repouso_dias') and b.get('feridas'):
        r, sara = _repousa(E, alvo, n['repouso_dias']); ef += r; fez.append(f"as feridas ganham {_virg(n['repouso_dias'])} dia de repouso" + (f" ({sara} {_s(sara, 'sara', 'saram')})" if sara else ''))
    ms = [m for m in b.get('maldicoes') or [] if isinstance(m, dict) and m.get('passo', 1) > 1 and _dia(E) - ld.get(m['id'], -99) >= 7]
    if ms:
        m = max(ms, key=lambda m: m['passo']); q = min(n['maldicao_recua'], m['passo'] - 1); ef += [['maldicao', alvo, m['id'], 'passo', -q], _poe(alvo, 'pedra_mal', dict(ld, **{m['id']: _dia(E)}))]; fez.append(f"a maldição recua {q} {_s(q, 'passo', 'passos')}"); vai.append('um passo de maldição')
    if not fez: sys.exit(f"{b['nome']} não tem o que passar à pedra (o enjoo, a ferida que ela alcance, a maldição acima do primeiro passo). Nada mudou.")
    if vai: ef.append(_poe(pid, 'pedra_quente', dict(lugar=estado.onde(E, pid), o_que=' e '.join(vai), ate_dia=_dia(E) + n['pedra_dias'])))
    _blocos(E, pid, 0, ef, f"{_nm(E, pid)} passa o mal de {b['nome']} para uma pedra", 'cura', quem=[alvo])
    if vai: _mestre(E, f"a pedra quente ficou {estado.em(E, estado.onde(E, pid))} por {n['pedra_dias']} dias: quem a apanhar leva {' e '.join(vai)}.")
    return f"{_nm(E, pid)} passa a mão em {b['nome']} e depois na pedra: {'; '.join(fez)}." + (' A pedra fica quente: ninguém deve apanhar.' if vai else '')


@unica.faz('vela_pelo_doente')
def _vela_doente(E, pid, k, n, alvo=None, solto=(), ids=None, **x):
    """`magia_mundo.py vela QUEM[,QUEM]`: a vela com o nome: a qualquer distância, um dia de repouso, e a chama diz se vive"""
    import estado
    qs = _lista(alvo) + _lista(ids) + list(solto)
    if not 1 <= len(qs) <= n['pessoas']: sys.exit(f"a vela leva até {n['pessoas']} {_s(n['pessoas'], 'nome', 'nomes')}. Nada mudou.")
    for q in qs:
        if q not in E['gente']: sys.exit(f'não há a pessoa "{q}". Nada mudou.')
        if not n['a_qualquer_distancia']: _gente(E, pid, q)
    pq = _blocos(E, pid, n['blocos'], [], f"{_nm(E, pid)} acende uma vela e se ajoelha", 'rito')
    if pq: return f"A vela se apaga antes do fim: perdeu-se a hora, e nada mais (a Mana fica)." + _parou(pq)
    ef = _paga(E, pid, k, n); L = []
    for q in qs:
        b = _p(E, q)
        if b.get('estado') != 'vivo': L.append(f"a chama de {b['nome']} não pega: {b['nome']} não vive mais"); continue
        if b.get('feridas'): r, sara = _repousa(E, q, n['repouso_dias']); ef += r; L.append(f"a de {b['nome']} segura: +{_virg(n['repouso_dias'])} dia de repouso" + (f" ({sara} {_s(sara, 'ferida sara', 'feridas saram')})" if sara else ''))
        elif _u(b, 'doente'): m = _u(b, 'doente'); ef += [_poe(q, 'doente', None), ['pessoa', q, 'pv', 'soma', min(m.get('dano', 0), estado.pv_max(b) - b['pv'])]]; L.append(f"a de {b['nome']} segura: a febre quebra")
        else: L.append(f"a de {b['nome']} segura: vive, e está inteiro")
    estado.aplica(E, 'rito', ef, onde=estado.onde(E, pid), quem=[pid], texto=f"a vela de {_nm(E, pid)} queimou até o fim"); return f"A vela queima até o fim: {'; '.join(L)}. ({n['verdades']} verdade: a chama não mente.)"


@unica.faz('cama_de_musgo')
def _musgo(E, pid, k, n, musgo=None, blocos=None, **x):
    """`viagem.py acampa [N] musgo=QUEM,...`: o ferido no musgo; ele vela metade da noite"""
    import estado, viagem
    v = viagem.minha(E, pid); todos = viagem._todos(E, pid, v); qs = _lista(musgo); b = int(blocos) if str(blocos or '').isdigit() else 2
    for q in qs:
        if q not in todos: sys.exit(f'"{q}" não está nesta viagem. Nada mudou.')
        if not _p(E, q).get('feridas'): sys.exit(f"{_nm(E, q)} não tem ferida: a cama é para quem tem. Nada mudou.")
    if not 1 <= len(qs) <= n['pessoas']: sys.exit(f"o musgo deita até {n['pessoas']} {_s(n['pessoas'], 'pessoa', 'pessoas')} (musgo=QUEM,...). Nada mudou.")
    vale = n['repouso_ermo'] + (n.get('repouso_dias') or 0); ate = _dia(E) + (1 if E['relogio']['bloco'] < M.BLOCOS_DIA - 1 else 0)
    ef = _paga(E, pid, k, n) + [_poe(q, 'noite', dict(repouso=vale, ate_dia=ate)) for q in qs]
    return _acampa(E, pid, b, ef, vela=[pid], meia=True) + f"\nO musgo sobe devagar em {' e '.join(_nm(E, q) for q in qs)}: a noite vale {_virg(vale)} {_s(vale, 'dia', 'dias')} de cama."


def _acampa(E, pid, b, ef0, vela=(), meia=False, surpreso=False, sem_surpresa=False, no_encontro=None):
    """a noite na estrada com a regra da única: quem vela não dorme (`meia`: dorme metade), o encontro vem como a única manda. Um evento por bloco"""
    import estado, viagem, ato, corpo
    v = viagem.minha(E, pid); todos = viagem._todos(E, pid, v)
    if v['fase'] != 'anda': sys.exit('resolva antes o que está à frente. Nada mudou.')
    if not 1 <= b <= M.BLOCOS_DIA: sys.exit(f'de 1 a {M.BLOCOS_DIA} blocos. Nada mudou.')
    for i in range(b):
        acorda = [q for q in vela if not meia or i < b // 2 or b == 1]; dorme = [q for q in todos if q not in acorda]; ator = estado.eu(E) if estado.eu(E) in dorme else (dorme or acorda)[0]
        enc = viagem._encontro(E, pid, dict(viagem.minha(E, pid), feitos=v['feitos'] + 100 + i)); mao = [y for q in acorda if q not in (estado.eu(E), ator) for y in corpo.bloco(E, q, 'nada')]
        ato.passa(E, ator, 1, 'dormir', dorme='chao' if ator in dorme else None, texto=f"o grupo dorme {estado.em(E, v['estrada'])}", com=[q for q in dorme if q != ator], para=False, uso='estrada', mais=lambda _: (ef0 if i == 0 else []) + mao)
        if enc:
            if sem_surpresa: enc = dict(enc, viu='nós')
            if surpreso: enc = dict(enc, viu='eles', pedra=True)
            if no_encontro: enc = no_encontro(enc)
            viagem._marca(E, pid, dict(viagem.minha(E, pid), fase='encontro', encontro=enc), f"{viagem._diz_enc(E, enc)} no acampamento"); return viagem.le(E, pid)
    return f"Dormiram {b} {_s(b, 'bloco', 'blocos')} na estrada. `viagem.py segue` continua."


@unica.faz('ferida_repartida')
def _reparte(E, pid, k, n, alvo=None, com=None, **x):
    """`magia_mundo.py reparte ALVO com=QUEM,...`: a ferida grave dividida em semanas ruins"""
    import corpo, gente, estado
    b = _gente(E, pid, alvo); i, f = _ferida_de(b, alvo); outros = [q for q in _lista(com) if q != alvo]
    if not 1 <= len(outros) <= n['pessoas'] - 1: sys.exit(f"reparte-se em até {n['pessoas']}, contando {b['nome']} (com=QUEM,...). Nada mudou.")
    for q in outros:
        _gente(E, pid, q) if q != pid else None
        if not _p(E, q).get('jogador') and q != pid and gente.opiniao(E, q, pid)[0] < 1: sys.exit(f"{_nm(E, q)} não quer levar parte nenhuma (todos têm de querer). Nada mudou.")
    tot = corpo.dias_ferida(b, f) - f['repouso']; sobra = tot * (1 - n['dias_perdidos']); leve = M.FERIDA_DIAS[0] if hasattr(M, 'FERIDA_DIAS') else corpo.dias_ferida({'feridas': []}, dict(parte=f['parte'], grave=False, repouso=0)); k_ = len(outros) + 1
    parte = min(leve, round(sobra / k_, 1)); fica = round(max(parte, sobra - parte * len(outros)), 1); ef = _paga(E, pid, k, n); j = lambda q: len(_p(E, q).get('feridas') or [])
    for q in outros: ef += [['ferida', q, 'abre', f['parte'], False]] + ([['ferida', q, 'repousa', round(leve - parte, 1), j(q)]] if leve > parte else [])
    if f['grave'] and fica <= leve: ef += [['ferida', alvo, 'sara', i], ['ferida', alvo, 'abre', f['parte'], False]] + ([['ferida', alvo, 'repousa', round(leve - fica, 1), j(alvo) - 1]] if leve > fica else [])
    else: ef.append(['ferida', alvo, 'repousa', round(max(0, tot - fica), 1), i])
    _blocos(E, pid, 0, ef, f"{_nm(E, pid)} corta as palmas, e a ferida de {b['nome']} se reparte", 'cura', quem=[alvo] + outros)
    return f"{_ferida_diz(f)[:1].upper() + _ferida_diz(f)[1:]} de {b['nome']} pedia {_virg(round(tot, 1))} dias: {_virg(round(tot - sobra, 1))} se perdem na conta, {b['nome']} fica com {_virg(fica)}, e {' e '.join(_nm(E, q) for q in outros)} com {_virg(parte)} {'cada um' if len(outros) > 1 else ''}".rstrip() + '.'


# ---------- o favor: o que não se cobrou, e a dívida que se comprou ----------
def _favor(E, pid, quem, porque):
    m = (_u(_p(E, pid), 'favor') or {}).get('L', []); return _poe(pid, 'favor', dict(L=[y for y in m if y['quem'] != quem] + [dict(quem=quem, porque=porque, dia=_dia(E))]))


@unica.faz('paga_quando_sarar')
def _sem_cobrar(E, pid, k, n, alvo=None, **x):
    """`magia_mundo.py tratar ALVO sem_cobrar`: o remédio é dele, e não estende a mão: o homem fica devendo um favor"""
    b = _gente(E, pid, alvo); m = [y for y in (_u(_p(E, pid), 'favor') or {}).get('L', []) if y['quem'] != alvo]
    if alvo == pid: sys.exit('de si mesmo não se cobra. Nada mudou.')
    if len(m) >= n['favores']: sys.exit(f"{_nm(E, pid)} já guarda {len(m)} {_s(len(m), 'favor', 'favores')} (o teto do degrau): cobre um antes (`fala.py pede QUEM ... favor`). Nada mudou.")
    tem = (b.get('carga') or {}).get('remédio', 0); troca = [['pessoa', alvo, 'carga.remédio', 'soma', 1]] if tem else []      # o remédio é dele: o do paciente, se saiu, volta
    ef = _paga(E, pid, k, n, sem=('materia_custa',) if not tem else ()) + troca + [_favor(E, pid, alvo, 'tratei e não cobrei')] + _lembra(E, alvo, pid, 'me tratou e não cobrou', n['opiniao'])
    return _tratar(E, pid, alvo, ef, sem_cobrar=True) + f"\nNão cobrou: {b['nome']} lembra (+{n['opiniao']}) e deve um favor: um pedido a ele custa {n['pedido_degrau_menos']} degrau a menos, uma vez (`fala.py pede {alvo} ... favor`)."


# ---------- o que passa pelo corpo de quem cura ----------
@unica.faz('bebe_do_meu')
def _bebe_fora(E, pid, k, n, alvo=None, **x):
    """`magia_mundo.py tratar PACIENTE sangue`: PV por PV, dentro do teto de cura do dia do paciente"""
    import estado
    b = _gente(E, pid, alvo); p = _p(E, pid)
    if alvo == pid: sys.exit('o sangue é para outro. Nada mudou.')
    q = min(int(n['pv_teto'] * estado.pv_max(p)), p['pv'] - 1); c, v = _cura(E, alvo, q / max(1, estado.pv_max(b)))
    if v <= 0: sys.exit(f"{b['nome']} está inteiro, ou o teto de cura do dia já foi. Nada mudou.")
    _blocos(E, pid, 0, _paga(E, pid, k, n) + c + [['pessoa', pid, 'pv', 'soma', -v]], f"{p['nome']} abre o pulso e dá de beber a {b['nome']}", 'cura', quem=[alvo])
    return f"{p['nome']} abre o pulso: {v} de PV saem dele ({_p(E, pid)['pv']}) e entram em {b['nome']} ({_p(E, alvo)['pv']})."


@unica.faz('ja_tive')
def _ja_tive_fora(E, pid, k, n, alvo=None, **x):
    """`cura.py doente PACIENTE`: quem já teve trata a febre com dois dados, e a ferida do mesmo homem ganha um dia"""
    b = _gente(E, pid, alvo); ef = unica.gasta(E, pid, k, alvo=alvo)
    if n.get('repouso_dias') and b.get('feridas'): ef += _repousa(E, alvo, n['repouso_dias'])[0]
    return _doente_cura(E, pid, alvo, ('Já Tive Isso', ef) if n['doenca_dois_dados'] else None)


@unica.faz('golpe_peste')
def _peste_fora(E, pid, k, n, alvo=None, solto=(), **x):
    """`magia_mundo.py tratar DOENTE[,DOENTE] peste`: entra na casa marcada: os doentes no mesmo bloco, cada um com o remédio dele; e a cada um rola se a febre o pega (duas vezes, o melhor dado)"""
    import estado, teste, tabelas_lacos as TL
    qs = _lista(alvo) + list(solto); p = _p(E, pid)
    for q in qs:
        if not _u(_gente(E, pid, q), 'doente'): sys.exit(f"{_nm(E, q)} não tem a febre. Nada mudou.")
    if not qs: sys.exit('quem? `magia_mundo.py tratar DOENTE,DOENTE peste`. Nada mudou.')
    m = unica.pode(E, pid, k, quantos=len(qs)) or ((f"até {n['usos']} por dia") if len(qs) > n['usos'] else None)
    if m: sys.exit(m + '. Nada mudou.')
    if (p.get('carga') or {}).get('remédio', 0) < len(qs): sys.exit(f"pede {len(qs)} de remédio na carga (um por doente). Nada mudou.")
    L = []; ef = [['pessoa', pid, 'carga.remédio', 'soma', -len(qs)]]; mao = (p.get('maestria') or {}).get('cura', 0); duas = 2 if n['doenca_dois_dados'] else 1
    for i, q in enumerate(qs):
        b = _p(E, q); y = _u(b, 'doente'); r = teste.rola(E, f"tratar a febre de {b['nome']}", 'Sabedoria' if estado.doze(E) else 'Afinidade', T.cd(FEBRE['contra']), mais=mao, quem=pid); L.append(teste.diz(E, r))
        if r['passou']: ef += [_poe(q, 'doente', None), ['pessoa', q, 'pv', 'soma', min(y.get('dano', 0), estado.pv_max(b) - b['pv'])]] + _lembra(E, q, pid, 'entrou na casa marcada e me tratou', 2); L.append(f"  a febre de {b['nome']} quebra")
        else: L.append(f"  a febre não larga {b['nome']} hoje")
        rs = [teste.rola(E, f"a febre de {b['nome']} não pegar em {p['nome']} ({j + 1}º dado de {duas}, declarados antes)", 'Vigor', T.cd(FEBRE['pega']), quem=pid) for j in range(duas)]; L += [teste.diz(E, z) for z in rs]
        if not any(z['passou'] for z in rs) and not _u(p, 'doente'): d = int(estado.pv_max(p) * TL.PESTE_PV / 2); d = min(d, p['pv'] - 1); ef += [_poe(pid, 'doente', dict(desde=_dia(E), dano=d)), ['pessoa', pid, 'pv', 'soma', -d]]; L.append(f"  A FEBRE O PEGOU: {p['nome']} perde {d} de PV")
        ef += unica.gasta(E, pid, k, de_vez=len(qs)) if i == 0 else []      # (a equipe, veio) de_vez: quantos doentes esta ida leva (no LARGO, a vez a mais custa)
    if len(qs) > 1: ef += [['pessoa', pid, 'marca.unicas', 'soma', {'golpe_peste': [_dia(E), len(qs) - 1]}]]
    pq = _blocos(E, pid, 1, ef, f"{p['nome']} entra na casa marcada de branco e trata {' e '.join(_nm(E, q) for q in qs)}", 'cura', com=qs)
    return '\n'.join(L) + '\nUm bloco na casa marcada' + _parou(pq)


@unica.faz('mao_firme_p')
def _mao_reino(E, pid, k, n, alvo=None, parte=None, **x):
    """`magia_mundo.py tratar PACIENTE reino`: a febre desce, o repouso soma, e a grave fecha em poucos dias"""
    import corpo
    b = _gente(E, pid, alvo); i, f = _ferida_de(b, alvo, parte); ef = _paga(E, pid, k, n, sem=() if f['grave'] else ('materia_custa',)); t = ''
    if f['grave']:
        falta = corpo.dias_ferida(b, f) - f['repouso']; t = f" A grave {_ferida_onde(f)} fecha em {n['grave_dias']} dias de repouso."
        ef.append(lambda dias: [['ferida', alvo, 'repousa', round(falta - dias - n['grave_dias'], 1), i]] if falta - dias > n['grave_dias'] else [])      # o que falta, fora o que o próprio tratamento já deu
        if n['pena_da_ferida'] < 1: ef.append(_pena_poe(E, alvo, f['parte'], vezes=n['pena_da_ferida'], ate_dia=_dia(E) + n['grave_dias'] + 1, com='a Mão do Reino')); t += ' Enquanto fecha, não pesa na luta.'
    if _u(b, 'doente'): ef.append(_poe(alvo, 'doente', None)); t += ' A febre desce.'
    return _tratar(E, pid, alvo, ef, n['repouso_dias']) + f"\nA Mão do Reino: +{_virg(n['repouso_dias'])} de repouso.{t}"


# ---------- o sono, a banha, a meia dose ----------
@unica.faz('sono_pedra')
def _sono_pedra(E, pid, k, n, blocos=None, **x):
    """`ato.py dormir N pedra` (na estrada, `viagem.py acampa N pedra`): depois da Sanha, dorme como pedra: nada o acorda"""
    import ato, estado, viagem
    p = _p(E, pid); s = _u(p, 'sanha'); b = int(blocos) if str(blocos or '').isdigit() else 2
    if not s or _dia(E) - s['dia'] > 1: sys.exit(f"{p['nome']} só dorme assim na noite depois da luta em que acendeu a Sanha. Nada mudou.")
    if b < 2: sys.exit('o sono de pedra é de 2 blocos ou mais. Nada mudou.')
    ef = unica.gasta(E, pid, k) + [_poe(pid, 'sanha', None), _poe(pid, 'pedra', dict(ate=estado.agora(E) + b, surpreso=n['surpreso']))]; c, v = _cura(E, pid, n['cura_pct'] or 0); r, sara = _repousa(E, pid, n['repouso_dias']) if p.get('feridas') else ([], 0)
    diz = f"\nDorme como pedra: cansaço {n['cansaco']}".replace('-', '−') + (f", as feridas ganham {_virg(n['repouso_dias'])} de repouso" if r else '') + (f", PV +{v}" if v else '') + '.'
    if isinstance(_marca(p, 'viagem'), dict): return _acampa(E, pid, b, ef + c + r, surpreso=bool(n['surpreso'])) + diz
    _blocos(E, pid, 0, ef + c + r, f"{p['nome']} cai no sono de pedra"); t = ato.dormir(E, pid, b, para=False)
    _mestre(E, f"nada acorda {p['nome']} nesses {b} blocos: se algo vier, ele começa a luta surpreendido."); return t + diz


@unica.faz('banha_de_caca')
def _banha(E, pid, k, n, **x):
    """`caca.py banha`: da carcaça do bicho grande que abateu (hoje, no ermo), a banha: o remédio, e a noite no ermo que vale cama"""
    import estado
    p = _p(E, pid); m = _u(p, 'carcaca'); lid = estado.onde(E, pid)
    if not m or m['dia'] != _dia(E) or m['lugar'] != lid or m['cat'] < 1: sys.exit('a banha sai da carcaça de um bicho médio ou grande, abatido hoje e aqui. Nada mudou.')
    ef = _paga(E, pid, k, n, alvo=m['id']) + [['pessoa', pid, 'carga.remédio', 'soma', n['unidades']]] + [_poe(q, 'noite', dict(repouso=n['repouso_ermo'], ate_dia=_dia(E) + 1)) for q in m['com']]
    pq = _blocos(E, pid, n.get('blocos') or 0, ef, f"{p['nome']} derrete a banha da carcaça {estado.em(E, lid)}", 'cura', quem=[q for q in m['com'] if q != pid])
    return f"A banha derretida com sal: {n['unidades']} de remédio. Esfregada quente, a noite de hoje no ermo vale {_virg(n['repouso_ermo'])} dia de cama a {' e '.join(_nm(E, q) for q in m['com'])}" + _parou(pq)


def abateu(E, pid, esp, cat, quantos, onde, com):
    """(caca.acerta) o que caiu no ermo: a carcaça que a banha usa, e a caça que a palavra prometeu. Só a quem tem a única (e do grupo inteiro). Os efeitos"""
    ef = []
    for q in com:
        p = _p(E, q)
        if _num(E, p, 'banha_de_caca'): ef.append(_poe(q, 'carcaca', dict(id=f"{onde}|{_dia(E)}|{esp}|{__import__('estado').agora(E)}", dia=_dia(E), lugar=onde, cat=cat, com=list(com))))
        m = _u(p, 'trato')
        if m and m['bicho'] == esp and _dia(E) <= m['ate'] and not m.get('tem'): ef.append(_poe(q, 'trato', dict(m, tem=min(m['n'], quantos))))
    return ef


@unica.faz('meia_dose')
def _meia_dose(E, pid, k, n, coisa=None, alvo=None, com=None, **x):
    """`alquimia.py beber POÇÃO com=ALVO meia`: a dose partida em duas, e cada metade faz mais do que a metade"""
    import estado, alquimia, magia_mundo, tabelas_magia_mundo as W
    p = _p(E, pid); q = com or alvo; b = _gente(E, pid, q)
    if q == pid: sys.exit(f"a meia é para {n['pessoas']}: com=QUEM. Nada mudou.")
    tipo, chave, pocao, cat = alquimia._a_beber(E, pid, coisa)
    if pocao not in ('cura', 'mana') or tipo != 'bem': sys.exit('parte-se a poção de cura e a de Mana. Nada mudou.')
    ef = unica.gasta(E, pid, k) + [['pessoa', pid, 'carga.' + chave, 'soma', -1]]; L = []; dado = alquimia.d(8) if pocao == 'cura' else 0
    for z in (pid, q):
        c = _p(E, z); ef.append(['pessoa', z, 'marca.doses', 'poe', dict(dia=_dia(E), n=estado.hoje(E, c, 'doses') + 1)])
        if pocao == 'cura':
            v = max(0, min(int(T.cura(dado, cat, c.get('funda')) * n['cada_um_vale']), int(estado.pv_max(c) * T.CURA_TETO) - estado.hoje(E, c, 'curado'), estado.pv_max(c) - c['pv']))
            if v: ef += [['pessoa', z, 'pv', 'soma', v], ['pessoa', z, 'marca.curado', 'poe', dict(dia=_dia(E), n=estado.hoje(E, c, 'curado') + v)]]
            L.append(f"{c['nome']} +{v} de PV ({c['pv'] + v})")
        else: v = int(W.MANA_POCAO * (cat + 1) * n['cada_um_vale']); ef.append(['pessoa', z, 'mana', 'soma', v]); L.append(f"{c['nome']} +{v} de Mana")
    _blocos(E, pid, 0, ef, f"{p['nome']} parte uma dose com {b['nome']}", 'beber', quem=[q]); return f"{p['nome']} parte a dose na ponta da faca" + (f" (1d8 = {dado})" if dado else '') + f": cada metade vale {_pct(n['cada_um_vale'])}: {' · '.join(L)}."


# ==================== AS RARAS PARA CIMA: O PREÇO ====================
def _agora(E): import estado; return estado.agora(E)
def _hoje_de(E, p, k): m = _u(p, k); return m if m and m.get('dia') == _dia(E) else {}
def _vende(E, pid, o_que, n_, **modo):
    """a venda de sempre (mercado.vender, vender_peca), com o modo da única: a parte a mais entra dentro do teto da casa"""
    import mercado
    with _modo(VENDA, **modo):
        try: return (mercado.vender_peca(E, pid, o_que) if o_que in E['itens']['itens'] else mercado.vender(E, pid, o_que, int(n_) if str(n_ or '').isdigit() else n_ or 1))['texto']
        finally: JUNTA.clear()


def _cobra(E, pid, k, n, extra=lambda prata, ef: [], diz='', **c):
    """o `vendeu` do modo: o preço e o limite da única vão no evento da venda"""
    def f(E_, pid_, o_que, prata, ef):
        if c.get('sem_conta') is None: ef += _paga(E, pid, k, n, **{q: v for q, v in c.items() if q != 'sem_conta'})
        ef += extra(prata, ef) or []; return diz
    return f


@unica.faz('vendido_quente')
def _quente(E, pid, k, n, peca=None, **x):
    """`mercado.py quente ITEM`: a peça que saiu hoje da bigorna dele, no lugar onde saiu. (O conserto da prata) A próxima, encomendada na Plena, sai pelo preço DESTA venda, com o balcão de hoje"""
    import estado, mercado
    if not peca: sys.exit('diga a peça: `python3 mercado.py quente ITEM` (o id, no Livro de Itens, da peça que saiu hoje da bigorna dele). Nada mudou.')
    it = E['itens']['itens'].get(peca) or sys.exit(f'não há o item "{peca}" no Livro de Itens. Nada mudou.'); lid = estado.onde(E, pid); h = (it.get('historia') or [''])[0]
    if it.get('feito_por') != pid or not h.startswith(f'Dia {_dia(E)}:'): sys.exit(f"{it['nome']} não saiu hoje da bigorna dele: já esfriou. Nada mudou.")
    if ja_vendida(it): sys.exit(f"{it['nome']} já passou por uma prateleira: não é mais ferro quente. Nada mudou.")
    m = _mercador(E, lid); ex = lambda prata, ef: _lembra(E, m, pid, 'me vendeu ferro ainda quente', n['opiniao']) if m and n.get('opiniao') else []
    farta = mercado.farta(E, lid, it) if lid in E['lugares'] else 1      # quanto a prateleira e o balcão tiram hoje, antes desta venda (a parte inteira na encomenda furava o balcão: uma peça nova por dia fazia +2.290 numa estação)
    t = _vende(E, pid, peca, 1, preco=n['preco'], vendeu=_cobra(E, pid, k, n, ex)) + f"\nVendido ainda quente: até {_virg(100 * n['preco'])} pontos a mais na parte, dentro do teto da casa."
    if n.get('encomenda') and _sem_encomenda(E, pid):        # (a Plena) a próxima, pela parte que a casa pagou por esta: o pedido vai à caixa, e a prata sai da loja
        _encomenda(E, pid, lid, it['tipo'], it.get('familia'), it['cat'], min(0.6, mercado.parte_peca_de(E, pid, it, lid) + n['preco']) * farta, 28, falha=-1, fama=0, livre=True, cobre=it.get('cobre')); t += ' O freguês deixa a próxima encomendada: está na caixa (`caixa.py ver`), e entrega-se com `oficio.py entrega ITEM`.'
    return t


BOLSA_FREGUES = 3           # (o conserto da prata) o morador que paga da bolsa dele por uma peça na medida, que assina um contrato de sangue ou que dá lance num leilão vai até um TERÇO do que tem hoje (a casa do Porta em Porta faz igual).
                            # Medido com o robô que faz todo dia a peça que o freguês pode levar, na capital, numa estação, contra vender as mesmas à loja (provas_unicas.py, _laco_da_medida): sem este teto,
                            # +2.292 / +1.853 / +2.294 de prata (a paga de quem trabalha a estação é 546 / 1.092 / 1.820); com a metade da bolsa, +1.178 / +1.157 / +688; com o terço, +331 / +363 / +332 (4 de prata por dia)
def _medida_cabe(E, it, para):
    """(o conserto da prata) o freguês VAI vestir ou empunhar esta peça? → (o uso em que ela entra nele, as peças dele que saem de uso), ou a recusa. A arma pede a mão dele naquela família;
    a armadura, que ele já vista aquele material; o escudo, que ele use escudo; e a peça tem de ser melhor do que as que ele tem daquele jeito, em uso ou guardadas (antes bastava não ter igual EM USO:
    o mago comprava sete espadas e nenhuma ia à mão)"""
    import estado
    b = _p(E, para); eq = estado.pecas(E, para); dele = [y for y in E['itens']['itens'].values() if y.get('dono') == para and y['tipo'] == it['tipo']]
    if it['tipo'] == 'arma':
        if not (b.get('maestria') or {}).get(it.get('familia')): sys.exit(f"{b['nome']} não tem mão em {it.get('familia')}: não é freguês desta arma (ela é de quem vai empunhá-la). Nada mudou.")
        mao = lambda y: (b.get('maestria') or {}).get(y.get('familia'), 0)      # (a melhor só toma a mão principal de quem tem nela a mesma mão que na outra: o guarda da espada não passa a lutar de adaga por ter comprado uma)
        iguais = [y for y in dele if y.get('familia') == it.get('familia')]; uso = next((y['uso'] for y in iguais if y.get('uso')), None) or ('arma' if not eq['arma'] or eq['arma']['cat'] < it['cat'] and mao(it) >= mao(eq['arma']) else 'arma2')
        saem = [eq[uso]] if eq.get(uso) else []
    elif it['tipo'] == 'armadura':
        if not any(y.get('material') == it.get('material') for y in eq['veste']): sys.exit(f"{b['nome']} não veste {it.get('material') or 'armadura assim'}: não é freguês desta armadura (ela é de quem vai vesti-la). Nada mudou.")
        iguais = [y for y in dele if set(y.get('cobre') or []) & set(it.get('cobre') or [])]; uso = 'veste'; saem = [y for y in iguais if y.get('uso')]
        nu = sorted({z for y in saem for z in y.get('cobre') or []} - set(it.get('cobre') or []))
        if nu: sys.exit(f"a armadura que {b['nome']} usa cobre também {' e '.join(nu)}: não troca a inteira por esta. Nada mudou.")
    elif it['tipo'] == 'escudo':
        if not eq['escudo']: sys.exit(f"{b['nome']} não usa escudo: não é freguês desta peça. Nada mudou.")
        iguais = dele; uso = 'escudo'; saem = [eq['escudo']]
    elif it['tipo'] == 'foco' and not [f for f in b.get('feiticos') or [] if f not in T.TRUQUES]: sys.exit(f"{b['nome']} não lança feitiço: não é freguês deste foco. Nada mudou.")
    else: iguais = dele; uso = {'foco': 'foco', 'amuleto': 'pescoco'}.get(it['tipo']); saem = [eq[uso]] if uso and eq.get(uso) else []      # (só o contrato de sangue chega aqui) o foco e o amuleto vão ao lugar deles; o escrito, a gazua e o elixir, à algibeira
    if any(y['cat'] >= it['cat'] for y in iguais + saem): sys.exit(f"{b['nome']} já tem coisa tão boa ou melhor. Nada mudou.")
    if any(estado._presa(E, y) for y in saem): sys.exit(f"{b['nome']} não larga a peça que usa: há algo de errado nela. Nada mudou.")
    return uso, saem


def _medidos(E, p):
    """{freguês: {tipo: o dia}} das peças que ele mediu nesta estação (a marca u_medida de quem vende; o que passou de uma estação sai da conta)"""
    return {q: d for q, v in ((_u(p, 'medida') or {}).get('F') or {}).items() for d in ({t: dia for t, dia in v.items() if _dia(E) - dia < M.ESTACAO},) if d}


UMA_PECA = dict(arma='uma arma', armadura='uma armadura', escudo='um escudo', foco='um foco', amuleto='um amuleto', escrito='um escrito', gazua='uma gazua')
def _ao_fregues(E, pid, it, para):
    """(o conserto da prata) a peça vendida a uma PESSOA, que não enche o balcão da loja: a Medida e o contrato de sangue passam pela mesma porta. O freguês a vai usar (_medida_cabe), e leva uma peça de
    cada tipo por estação → (o uso em que ela entra, as que saem de uso, os efeitos: o uso dela, o das que saem e a conta da estação)"""
    p = _p(E, pid); b = _p(E, para); F = _medidos(E, p); ja = (F.get(para) or {}).get(it['tipo'])
    if ja is not None: sys.exit(f"{b['nome']} já levou {UMA_PECA.get(it['tipo'], 'uma peça')} de {p['nome']} nesta estação (Dia {ja}): cada freguês, uma peça de cada tipo por estação (volta a comprar no Dia {ja + M.ESTACAO}). Nada mudou.")
    uso, saem = _medida_cabe(E, it, para)
    return uso, saem, [['item', y['id'], 'uso', 'poe', None] for y in saem] + ([['item', it['id'], 'uso', 'poe', uso]] if uso else []) + [_poe(pid, 'medida', dict(F=dict(F, **{para: dict(F.get(para) or {}, **{it['tipo']: _dia(E)})})))] + ([['item', it['id'], 'historia', 'junta', f"Dia {_dia(E)}: {p['nome']} vendeu a {b['nome']}"]] if __import__('ganchos').vale(E) else [])      # (variedade) a história diz que ele a vendeu


@unica.faz('medida_do_fregues')
def _medida(E, pid, k, n, peca=None, para=None, **x):
    """`mercado.py medida ITEM para=QUEM`: vende direto a quem vai vestir ou empunhar, com o ajuste feito: a prata sai da bolsa do freguês. (O conserto da prata) O freguês USA a peça: ela entra em uso
    nele, no lugar da pior; tem de ter mão naquela arma, ou vestir aquele material; e cada freguês compra uma peça de cada tipo por estação"""
    import estado, mercado
    if not peca or not para: sys.exit('diga a peça e o freguês: `python3 mercado.py medida ITEM para=QUEM` (o id da peça no Livro de Itens; quem vai vestir ou empunhar, presente). Nada mudou.')
    b = _gente(E, pid, para); it = E['itens']['itens'].get(peca) or sys.exit(f'não há o item "{peca}" no Livro de Itens. Nada mudou.')
    if it.get('dono') != pid or it.get('uso') or it.get('maldita'): sys.exit(f"{it['nome']} tem de ser dele, guardada e sem maldição. Nada mudou.")
    if it['tipo'] not in ('arma', 'armadura', 'escudo') or para == pid: sys.exit('mede-se arma, armadura e escudo, no corpo de outro. Nada mudou.')
    vendavel(E, pid, peca, para); p = _p(E, pid); parte_ = min(0.6, mercado.parte_peca_de(E, pid, it, None) + n['preco']); preco = max(1, math.floor(parte_ * mercado.valor_em(E, estado.onde(E, pid), it)))      # (variedade) para, valor_em
    uso, saem, usa = _ao_fregues(E, pid, it, para)
    if preco > b['moedas'] // BOLSA_FREGUES: sys.exit(f"{b['nome']} tem {b['moedas']} de prata, e por uma peça paga até um terço disso ({b['moedas'] // BOLSA_FREGUES}); esta sai por {preco}. Nada mudou.")
    ef = _paga(E, pid, k, n) + [['pessoa', para, 'moedas', 'soma', -preco], ['pessoa', pid, 'moedas', 'soma', preco], ['item', peca, 'dono', 'poe', para]] + _lembra(E, para, pid, 'me fez a peça na medida', n['opiniao'])
    if n['ajuste_feito'] and it['tipo'] == 'armadura':        # o ajuste feito: a armadura sai no corpo dele (recortada, se o corpo é outro) e sob medida
        if (it.get('talhe') or 'gente') != estado.corpo_de(b): ef.append(['item', peca, 'talhe', 'poe', None if estado.corpo_de(b) == 'gente' else estado.corpo_de(b)])
        if not it.get('sob_medida'): ef.append(['item', peca, 'sob_medida', 'poe', dict(dono=b['nome'], grau=1, id=para)])
    elif not estado.serve(it, b): sys.exit(f"{it['nome']} não serve no corpo de {b['nome']}. Nada mudou.")
    ef += usa                                               # a peça entra em uso nele (a que usava vai para a guarda); e a conta da estação
    pq = _blocos(E, pid, n.get('blocos') or 0, ef, f"{p['nome']} passa a corda em {b['nome']} e vende {it['nome']} por {preco}", 'venda', com=[para] if n.get('blocos') else (), quem=[para])
    return (f"{b['nome']} leva {it['nome']} já no ajuste, por {preco} de prata da bolsa dele ({_pct(parte_)} do valor), e sai com a peça {'no corpo' if uso == 'veste' else 'no braço' if uso == 'escudo' else 'na mão' if uso == 'arma' else 'à cinta'}"
            + (f" (guarda {', '.join(y['nome'] for y in saem)})" if saem else '') + f"; lembra (+{n['opiniao']})" + _parou(pq))


@unica.faz('vendido_no_mato')
def _no_mato(E, pid, k, n, bicho=None, com=None, quantos=1, **x):
    """`mercado.py palavra BICHO com=QUEM`: a caça vendida antes: o bicho, o dia e o preço; `mercado.py palavra entrega` recebe acima da casa"""
    import estado
    if not com: sys.exit('diga a quem ele promete a caça: `python3 mercado.py palavra BICHO com=QUEM`. Nada mudou.')
    b = _gente(E, pid, com); e = estado.especie(bicho) or sys.exit(f'não há o bicho "{bicho}". Nada mudou.')
    if _u(_p(E, pid), 'trato'): sys.exit('já há um trato de caça aberto. Nada mudou.')
    ate = _dia(E) + n['prazo_dias']; reg = dict(bicho=bicho, com=com, n=1, ate=ate, preco=n['preco'], rastro=n['rastro'], falha=n['opiniao_falha'])
    estado.aplica(E, 'venda', unica.gasta(E, pid, k) + [_poe(pid, 'trato', reg)], onde=estado.onde(E, pid), quem=[pid, com], texto=f"{_nm(E, pid)} promete {e['nome']} a {b['nome']} até o Dia {ate}")
    return f"Palavra dada: {e['nome']} para {b['nome']} até o Dia {ate}. No rastro dele, +{n['rastro']}. Trazendo, `mercado.py palavra entrega` paga {_virg(100 * n['preco'])} pontos acima da casa, da bolsa do freguês; voltando de mão vazia, ele lembra ({n['opiniao_falha']}).".replace('(-', '(−')


def palavra(E, pid, bicho=None, com=None, **x):
    """`mercado.py palavra BICHO com=QUEM`: o trato novo; `mercado.py palavra entrega`: a carne e o couro da caça prometida, ao freguês"""
    import estado, mercado
    if bicho != 'entrega': return unica.usa(E, pid, 'vendido_no_mato', bicho=bicho, com=com, **x)
    p = _p(E, pid); m = _u(p, 'trato') or sys.exit('não há caça prometida. Nada mudou.')
    if not m.get('tem'): sys.exit(f"o trato é {estado.especie(m['bicho'])['nome']}, e ainda não caiu nenhum. Nada mudou.")
    b = _gente(E, pid, m['com']); cat = estado.especie(m['bicho'])['cat']; bens = {q: v for q, v in (p.get('carga') or {}).items() if (q == 'comida' or M.le_materia(q)[0] in ('couro', 'osso', 'garra', 'presa')) and (M.le_materia(q)[1] is None or M.le_materia(q)[1] <= cat)}
    leva = {}; prata = 0.0; lid = estado.onde(E, pid); dia_ = lambda q: mercado.preco(E, lid, q) if mercado.tem_mercado(E, lid) else mercado.C.base(q)      # o preço do dia do lugar: a casa paga por ele, e o freguês acima dela
    for q, v in sorted(bens.items(), key=lambda y: -mercado.C.base(y[0])):
        k = min(int(v), 6); u = min(1.0, mercado.parte_de(E, pid) + m['preco']) * dia_(q)
        while k and int(prata + u * k) > b['moedas']: k -= 1
        if k: leva[q] = k; prata += u * k
        if len(leva) >= 3: break
    prata = int(prata)
    if prata < 1: sys.exit(f"{p['nome']} não traz o couro nem a carne do bicho, ou {b['nome']} não tem com que pagar. Nada mudou.")
    ef = [['pessoa', pid, 'carga.' + q, 'soma', -v] for q, v in leva.items()] + [['pessoa', m['com'], 'carga.' + q, 'soma', v] for q, v in leva.items()] + [['pessoa', m['com'], 'moedas', 'soma', -prata], ['pessoa', pid, 'moedas', 'soma', prata], _poe(pid, 'trato', None)] + unica.solta(E, pid, 'vendido_no_mato') + _lembra(E, m['com'], pid, 'prometeu a caça e trouxe', 1)
    estado.aplica(E, 'venda', ef, onde=estado.onde(E, pid), quem=[pid, m['com']], texto=f"{p['nome']} entrega a caça prometida a {b['nome']} por {prata}")
    return f"{b['nome']} recebe {', '.join(f'{v} de {mercado.nome_bem(q)}' for q, v in leva.items())} e paga {prata} de prata: palavra cumprida."


def rastro(E, pid, alvo): m = _u(_p(E, pid), 'trato'); return (m['rastro'] if m and m['bicho'] == alvo and _dia(E) <= m['ate'] else 0) + (_rem(E, _p(E, pid), 'caça').get('v') or 0)      # (caca) sai sabendo o que procura


@porta_(VIRADA)
def _v_trato(E, pid, p):
    m = _u(p, 'trato')
    if m and _dia(E) > m['ate']: _ap(E, pid, [_poe(pid, 'trato', None)] + unica.solta(E, pid, 'vendido_no_mato') + _lembra(E, m['com'], pid, 'prometeu a caça e voltou de mão vazia', m['falha']), f"{p['nome']} não trouxe a caça prometida a {_nm(E, m['com'])}")


def colheu(E, pid, bem, q):
    """(caca._bloco_coleta) o que saiu da terra hoje, para quem o vende com o orvalho"""
    p = _p(E, pid)
    if not _num(E, p, 'ainda_com_orvalho'): return []
    m = _hoje_de(E, p, 'colhido').get('bens') or {}; return [_poe(pid, 'colhido', dict(dia=_dia(E), bens=dict(m, **{bem: m.get(bem, 0) + q})))]


@unica.faz('ainda_com_orvalho')
def _orvalho(E, pid, k, n, coisa=None, n_=None, **x):
    """`mercado.py vender MATÉRIA N orvalho`: o fresco de hoje não entra na fartura do lugar; o que sobra na banca murcha"""
    tem = (_hoje_de(E, _p(E, pid), 'colhido').get('bens') or {}).get(coisa, 0); q = int(n_) if str(n_ or '').isdigit() else min(tem, n['unidades']); carga = (_p(E, pid).get('carga') or {}).get(coisa, 0)
    if not tem: sys.exit('só o que ele mesmo colheu hoje. Nada mudou.')
    if not 1 <= q <= min(tem, n['unidades']): sys.exit(f"até {n['unidades']} por venda, do que colheu hoje ({tem}). Nada mudou.")
    resto = min(tem, carga) - q; murcha = resto // 2
    return _vende(E, pid, coisa, q, preco=n['preco'], sem_fartura=n['sem_fartura'], vendeu=_cobra(E, pid, k, n, lambda prata, ef: [_poe(pid, 'colhido', None)] + ([['pessoa', pid, 'carga.' + coisa, 'soma', -murcha]] if murcha else []))) + f"\nAinda com orvalho: o preço não caiu a cada unidade." + (f" Do que sobrou na banca, metade murcha ({murcha})." if murcha else '')


def comprou(E, pid, lid, bem, q):
    """(mercado.comprar, o fiado) a poção que ele comprou hoje nesta loja, para quem a vende com o Gole de Prova: a prova não vale para a dose que saiu hoje desta mesma prateleira"""
    p = _p(E, pid)
    if not _num(E, p, 'gole_de_prova') or M.le_materia(bem)[0] not in M.POCOES: return []
    m = _hoje_de(E, p, 'comprado').get('bens') or {}; c = f'{lid}|{bem}'; return [_poe(pid, 'comprado', dict(dia=_dia(E), bens=dict(m, **{c: m.get(c, 0) + q})))]


@unica.faz('gole_de_prova')
def _prova(E, pid, k, n, coisa=None, n_=None, **x):
    """`mercado.py vender POÇÃO N prova`: um frasco de graça, à vista de todos, e a roda compra. (O conserto da prata) A prova é da dose que ele TROUXE: a comprada hoje nesta mesma loja não entra
    (quem esvaziava a prateleira e a vendia de volta no preço de falta fazia prata do nada); e o preço seguro fica dentro da folga da loja (mercado.lote)"""
    q = int(n_) if str(n_ or '').isdigit() else 0; tem = (_p(E, pid).get('carga') or {}).get(coisa, 0)
    if M.le_materia(coisa or '')[0] not in M.POCOES or M.le_materia(coisa)[1] is None: sys.exit('a prova é de poção. Nada mudou.')
    if q < n['doses_min']: sys.exit(f"a prova é para vender {n['doses_min']} doses ou mais. Nada mudou.")
    da = n['materia_custa']['dose']
    if tem < q + da: sys.exit(f"{q} para vender e {da} para dar: {_nm(E, pid)} tem {_virg(tem)}. Nada mudou.")
    ja = (_hoje_de(E, _p(E, pid), 'comprado').get('bens') or {}).get(f"{_p(E, pid).get('lugar')}|{coisa}", 0)
    if tem - ja < q: sys.exit(f"a prova não vale para a dose comprada hoje nesta loja (a roda viu de onde saiu): das {_virg(tem)} que {_nm(E, pid)} traz, {_virg(min(ja, tem))} saíram hoje desta prateleira, e sobram {_virg(max(0, tem - ja))} para vender com a prova. Nada mudou.")
    return _vende(E, pid, coisa, q, preco=n['preco'], sem_fartura=n.get('sem_fartura'), vendeu=_cobra(E, pid, k, n, materia={'dose': coisa})) + f"\nO gole de prova: {__import__('estado').tantos(da, 'dose')} dada{'s' if da > 1 else ''} ao mais desconfiado da roda."


@unica.faz('ler_o_bolso')
def _le_bolso(E, pid, k, n, alvo=None, **x):
    """`fala.py le QUEM`: o número que o homem tem na cabeça: a bolsa, até quanto paga; no dia, negocia e pede melhor a ele"""
    import estado
    b = _gente(E, pid, alvo); ef = _paga(E, pid, k, n) + [_poe(pid, 'lido', dict(quem=alvo, preco=n['preco'], soma=n['soma'], dia=_dia(E)))]; mago = bool(b.get('tradicao') or [f for f in b.get('feiticos') or [] if f not in T.TRUQUES])
    if mago: ef += _lembra(E, alvo, pid, 'me leu a cabeça', -2)
    estado.aplica(E, 'lancar', ef, onde=estado.onde(E, pid), quem=[pid, alvo], texto=f"{_nm(E, pid)} olha {b['nome']} nos olhos")
    lim = f"tem {b['moedas']} de prata na bolsa, e abre mão de até {max(1, int(b['moedas'] * (0.25 if b.get('papel') in ('mercador', 'nobre', 'senhor') else 0.4)))} por uma coisa que queira" if n['le_limite'] else ''
    return f"{_nm(E, pid)} vê o número: {b['nome']} {lim}. Hoje, com ele, +{n['soma']} na fala e até {_virg(100 * n['preco'])} pontos a mais no preço." + (f" {b['nome']} sabe de magia, e percebe (−2)." if mago else '')


@unica.passiva('sabor_comercio', 'venda')
def _sabor_comercio(E, p, n, pid=None, **x):
    """uma venda do dia vale mais, depois de usar a única do feito torto"""
    return n['preco'] if E is not None and _sabor_vale(E, p, 'comercio', n) else 0


@unica.passiva('sabor_alquimia', 'soltura_sabor')
def _sabor_alquimia(E, p, n, **x): return n['cura_a_mais']


def _sabor_vale(E, p, q, n):
    """a única do feito torto usada hoje abre o sabor: uma vez por dia; na Plena, uma por uso"""
    base = next((h['chave'] for h, g, _, _ in unica.de(p, E) if h['chave'].split('_')[0] != 'sabor' and h['quando'] != 'passiva'), None); ms = _marca(p, 'unicas') or {}
    usos = max([v[1] for k, v in ms.items() if k.split('@')[0] == base and v[0] == _dia(E)] + [0]); ld = _hoje_de(E, p, 'luta_unica').get('n', 0); usos = max(usos, ld)
    return usos > 0 and _hoje_de(E, p, 'sabor_' + q).get('n', 0) < (usos if n['por'] == 'uso' else n['usos'])


def _sabor_gasta(E, pid, q): return _poe(pid, 'sabor_' + q, dict(dia=_dia(E), n=_hoje_de(E, _p(E, pid), 'sabor_' + q).get('n', 0) + 1))


@porta_(BEBEU)
def _bebeu_sabor(E, pid, q, pocao, cat, ef):
    """o Frasco Cheio: a próxima poção que ele beber ou der, no dia da única, devolve 1d8 a mais"""
    import alquimia, estado
    n = _num(E, _p(E, pid), 'sabor_alquimia'); b = _p(E, q)
    if not n or pocao != 'cura' or not _sabor_vale(E, _p(E, pid), 'alquimia', n): return ''
    v = min(alquimia.d(int(n['cura_a_mais'].split('d')[1])), max(0, estado.pv_max(b) - b['pv'] - sum(y[4] for y in ef if y[:4] == ['pessoa', q, 'pv', 'soma'])))
    ef += [['pessoa', q, 'pv', 'soma', v], _sabor_gasta(E, pid, 'alquimia')]; return f"O Frasco Cheio: 1d8 a mais, +{v} de PV."


SANGUE_CASA = 5             # (o conserto da prata) Assinado em Sangue: o freguês leva o que a CASA dele (tanta gente) gasta numa estação, não mais (pelo consumo do tabelas_mercado; pelo menos 1)
                            # E assina por até um terço da prata que tem HOJE (BOLSA_FREGUES): a conta de antes, com o salário que ele ainda ia ganhar, fazia contrato que ninguém pagava


def sangue_cabe(coisa):
    """quantas unidades deste bem uma casa usa numa estação (o teto de um contrato de sangue)"""
    import tabelas_mercado as C
    return max(1, math.ceil(round((C.consumo(coisa) or 0) * SANGUE_CASA * M.ESTACAO, 6)))


@unica.faz('assinado_em_sangue')
def _em_sangue(E, pid, k, n, coisa=None, n_=None, com=None, **x):
    """`mercado.py vender ITEM sangue com=QUEM`: entrega hoje e recebe depois, a mais; quem não paga acorda com a praga. (O conserto da prata) O "a mais" é sobre o que a LOJA pagaria hoje (o preço do dia,
    com a fartura: antes era o preço de tabela, e 1.500 de comida saíam 54% acima da loja); o freguês leva o que uma casa usa, e assina pelo que tem hoje. A PEÇA segue a mesma regra: o preço de hoje na
    loja, com o balcão, e só a quem a vai usar, uma de cada tipo por estação (_ao_fregues: sem isto, a espada Incomum de cada dia ia ao mais rico da praça, +36 por dia acima da loja)"""
    import estado, mercado
    if not coisa or not com: sys.exit('diga a coisa e com quem: `python3 mercado.py vender COISA [N] sangue com=QUEM`. Nada mudou.')
    b = _gente(E, pid, com); p = _p(E, pid); it = E['itens']['itens'].get(coisa); q = int(n_) if str(n_ or '').isdigit() else 1; lid = estado.onde(E, pid)
    loja = lid in E['lugares'] and 'estoque' in E['lugares'][lid] and mercado.tem_mercado(E, lid)
    if it:
        if it.get('dono') != pid or it.get('uso') or it.get('maldita'): sys.exit(f"{it['nome']} tem de ser dele, guardada e sem maldição. Nada mudou.")
        if com == pid: sys.exit('assina outra pessoa. Nada mudou.')
        vendavel(E, pid, coisa, com); uso, saem, usa = _ao_fregues(E, pid, it, com); loja = loja and mercado._e_peca(it)      # (variedade) com
        if not estado.serve(it, b): sys.exit(f"{it['nome']} não serve no corpo de {b['nome']}. Nada mudou.")
        base = mercado.paga_peca(E, pid, it, lid) if loja else mercado.parte_peca_de(E, pid, it, None) * mercado.valor_em(E, lid, it); leva = [['item', coisa, 'dono', 'poe', com]] + usa; nome = it['nome']      # (variedade) valor_em
        sobre = 'a loja daqui pagaria hoje' if loja else 'a parte da loja no valor dela: aqui não há loja que a compre'
    else:
        if not estado.bem_conhecido(coisa or '') or (p.get('carga') or {}).get(coisa, 0) < q: sys.exit(f'{p["nome"]} não leva {q} de "{coisa}". Nada mudou.')
        if (x := mercado._sem_preco(E, pid, coisa)): sys.exit(x + '. Nada mudou.')      # (variedade)
        if mercado.C.base(coisa) is None: sys.exit(f'{mercado.nome_bem(coisa)} não tem preço de loja: não há sobre o que assinar. Nada mudou.')
        if q > sangue_cabe(coisa): sys.exit(f"{b['nome']} não assina por {q} de {mercado.nome_bem(coisa)}: uma casa usa {sangue_cabe(coisa)} numa estação, e o contrato de sangue não passa disso. Nada mudou.")
        base, sobre = (mercado.paga(E, pid, coisa, q, lid), 'a loja daqui pagaria hoje') if loja else (mercado.parte_de(E, pid) * mercado.C.base(coisa) * q, 'a parte dele no preço de tabela: aqui não há loja')      # o preço do dia, unidade a unidade (a fartura conta)
        leva = [['pessoa', pid, 'carga.' + coisa, 'soma', -q], ['pessoa', com, 'carga.' + coisa, 'soma', q]]; nome = f'{q} de {mercado.nome_bem(coisa)}'
    prata = math.floor(base * (1 + n['preco'])); folga = b['moedas'] // BOLSA_FREGUES
    if prata < 1 or prata > folga: sys.exit(f"{b['nome']} não assina por {prata} de prata: assina por até um terço do que tem hoje ({folga}). Nada mudou.")
    ate = _dia(E) + n['prazo_dias']; L = (_u(p, 'sangue') or {}).get('L', [])
    ef = _paga(E, pid, k, n) + leva + [_poe(pid, 'sangue', dict(L=L + [dict(com=com, prata=prata, ate=ate, chance=n['chance'], diz=nome)]))]
    estado.aplica(E, 'venda', ef, onde=estado.onde(E, pid), quem=[pid, com], texto=f"{b['nome']} assina com o dedo furado: {nome} por {prata}, até o Dia {ate}")
    return f"{b['nome']} leva {nome} e assina com o dedo furado: {prata} de prata no Dia {ate} ({_pct(n['preco'])} a mais do que {sobre}). A chance de {n['chance_de']} é {_pct(n['chance'])}: aí ele acorda com a praga, e {p['nome']} sem a prata. A dívida de {p['nome']} está em {_p(E, pid).get('divida', 0)} enquanto isso."


@porta_(VIRADA)
def _v_sangue(E, pid, p):
    """o dia do contrato: paga, ou acorda com a praga"""
    import teste, maldicao, estado
    for m in list((_u(p, 'sangue') or {}).get('L', [])):
        if _dia(E) < m['ate']: continue
        L = [y for y in (_u(_p(E, pid), 'sangue') or {}).get('L', []) if y != m]; b = _p(E, m['com']); base = [_poe(pid, 'sangue', dict(L=L) if L else None), ['pessoa', pid, 'divida', 'soma', -1]] + unica.solta(E, pid, 'assinado_em_sangue')
        nega = estado.sorte(E, f"sangue|{pid}|{m['com']}|{m['ate']}").random() < m['chance']; tem = b.get('estado') == 'vivo' and b['moedas'] >= m['prata']
        if tem and not nega: _ap(E, pid, base + [['pessoa', m['com'], 'moedas', 'soma', -m['prata']], ['pessoa', pid, 'moedas', 'soma', m['prata']]], f"{b['nome']} paga os {m['prata']} de prata do contrato de sangue ({m['diz']})")
        elif b.get('estado') == 'vivo':
            mol = dict(nome='a letra do dedo furado', cat=0, tipo='chaga', condicao=dict(tipo='perdao', quem=pid)); pagou = b['moedas'] // 2
            _ap(E, pid, base + ([['pessoa', m['com'], 'moedas', 'soma', -pagou], ['pessoa', pid, 'moedas', 'soma', pagou]] if not nega and pagou else []) + maldicao.poe(E, m['com'], mol, 'feitiço', fonte=pid, quem=pid), f"{b['nome']} não pagou no dia ({m['diz']}), e acorda com a praga")
        else: _ap(E, pid, base, f"{b.get('nome', m['com'])} morreu devendo {m['prata']} do contrato de sangue")


@unica.faz('dois_pesos')
def _dois_pesos(E, pid, k, n, ordem='vender', coisa=None, n_=None, **x):
    """`mercado.py comprar|vender COISA N peso=dois`: o regateio rolado duas vezes, e fica o melhor; se o segundo peso ajudou, a loja pode notar"""
    import estado, fala as fl, mercado, teste
    p, lid, it, passos, degrau, mais, quem, chave = fl._regateio(E, pid, coisa, 1, 'firme'); c = fl.conta(E, pid, quem, degrau, 'firme', 'negocio', mais_hab=mais, vont_ouvinte=50); L = []
    if not it and ordem == 'vender' and (p.get('carga') or {}).get(coisa, 0) < (int(n_) if str(n_ or '').isdigit() else 1): sys.exit(f"{p['nome']} não carrega tanto. Nada mudou.")
    rs = [teste.rola(E, f"o regateio ({'o peso certo' if i == 0 else 'o outro peso'}; os dois declarados antes)", c['atributo'], c['cd'], mais=c['mais'], quem=pid) for i in range(1 + n['rola_de_novo'])]; L = [teste.diz(E, r) for r in rs]
    r = max(rs, key=lambda y: y['total']); ajudou = rs[1]['total'] > rs[0]['total']; ef = unica.gasta(E, pid, k); m = p.get('marca') or {}
    ps = (2 if r['total'] - r['contra'] >= fl.H.FALA_BEM else 1) if r['passou'] else 0
    ef.append(['pessoa', pid, 'marca.regateio_dia', 'poe', dict((m.get('regateio_dia') or {}), **{lid: _dia(E)})])
    if ps: ef.append(['pessoa', pid, 'marca.regateio', 'poe', dict(lugar=lid, dia=_dia(E), alvo=coisa, passos=ps)])
    if ajudou and quem:
        nt = teste.rola(E, f"{_nm(E, quem)} notar o peso", n['teste'].split()[0], T.cd(n['cd']), quem=quem, oculto=True); L.append(teste.diz(E, nt))
        if nt['passou']: ef += _lembra(E, quem, pid, 'pesou com a pedra errada na minha balança', n['opiniao_se_percebe']); _mestre(E, f"{_nm(E, quem)} notou o peso trocado ({n['opiniao']}): mostre na cara dele.")
    estado.aplica(E, 'fala', ef, onde=lid, quem=[pid] + ([quem] if quem else []), texto=f"{p['nome']} põe a pedra no prato")
    q = int(n_) if str(n_ or '').isdigit() else 1
    if ordem == 'comprar' and it: t = mercado.comprar_peca(E, pid, coisa)
    elif ordem == 'comprar': t = mercado.comprar(E, pid, coisa, q)
    else: t = mercado.vender_peca(E, pid, coisa) if it else mercado.vender(E, pid, coisa, q)
    return '\n'.join(L) + f"\n{'O melhor dos dois ganha: ' + str(ps) + ' ' + _s(ps, 'passo', 'passos') + ' de 5 pontos' if ps else 'Nem com dois pesos'}. " + t['texto']


@unica.faz('sinete')
def _sela(E, pid, k, n, peca=None, **x):
    """`oficio.py sela ITEM`: o nome dele no ferro frio: vale mais na loja, a notícia corre, e a peça responde por ele"""
    import estado
    if not peca: sys.exit('diga a peça: `python3 oficio.py sela ITEM` (o id, no Livro de Itens, de uma peça dele e que ele fez). Nada mudou.')
    it = E['itens']['itens'].get(peca) or sys.exit(f'não há o item "{peca}" no Livro de Itens. Nada mudou.')
    if it.get('dono') != pid or it.get('feito_por') != pid: sys.exit('sela-se a peça que é dele e que ele fez. Nada mudou.')
    if peca in ((_u(_p(E, pid), 'selo') or {}).get('P') or {}): sys.exit(f"{it['nome']} já leva o sinete. Nada mudou.")
    m = _u(_p(E, pid), 'selo') or dict(P={}, V={})
    estado.aplica(E, 'habilidade', unica.gasta(E, pid, k) + [_poe(pid, 'selo', dict(m, P=dict(m['P'], **{peca: dict(preco=n['preco'], estradas=n['noticia_estradas'], quebra=n['opiniao_se_quebra'], encomenda=n['encomenda_estacao'])})))], onde=estado.onde(E, pid), quem=[pid], texto=f"{_nm(E, pid)} bate o sinete em {it['nome']}")
    return f"O sinete em {it['nome']}: na loja, até {_virg(100 * n['preco'])} pontos a mais na parte, dentro do teto da casa; vendida, a notícia leva o nome dele {n['noticia_estradas']} estrada adiante" + (', e uma encomenda de fora pode vir (1 por estação)' if n['encomenda_estacao'] else '') + f". Se quebrar numa luta, {n['opiniao_se_quebra']} de opinião onde foi vendida.".replace('-', '−')


def _selo_vendeu(E, pid, it, ef):
    """(vendeu) a peça selada saiu: a notícia uma estrada adiante, e onde ela foi vendida fica escrito"""
    import estado, regiao
    m = _u(_p(E, pid), 'selo') or {}; s = (m.get('P') or {}).get(it.get('id')); lid = estado.onde(E, pid)
    if not s: return ''
    P = {k: v for k, v in m['P'].items() if k != it['id']}; V = dict(m.get('V') or {}, **{it['id']: dict(lugar=lid, quebra=s['quebra'])}); fora = [y for y in _vizinhas(E, lid)][:max(1, s['estradas'])]
    ef.append(_poe(pid, 'selo', dict(m, P=P, V=dict(list(V.items())[-12:]), enc=dict(ate=_dia(E) + 28, cat=it['cat'], lugar=fora[0], tipo=it['tipo'], familia=it.get('familia'), cobre=it.get('cobre')) if s['encomenda'] and fora and _dia(E) - (m.get('enc_dia') or -99) >= M.ESTACAO else m.get('enc'))))
    for y in fora: ef += _noticia(E, y, f"há peça boa com o sinete de {_nm(E, pid)}, vendida {estado.em(E, lid)}", 1, ('obra',), quem=pid, ja=ef)
    return f"; o sinete corre: {' e '.join(_nm_l(E, y) for y in fora)} {'ouve' if len(fora) == 1 else 'ouvem'} o nome dele" if fora else ''


def _nm_l(E, lid): return (E['lugares'].get(lid) or {}).get('nome', lid)
def _vizinhas(E, lid): return [y for _, y in _perto(E, lid) if y != lid]


@porta_(VIRADA)
def _v_selo(E, pid, p):
    """a peça selada que quebrou, onde foi vendida; e a encomenda de fora, uma por estação"""
    import estado
    m = _u(p, 'selo')
    if not m: return
    V = dict(m.get('V') or {}); ef = []; I = E['itens']['itens']
    for i, v in list(V.items()):
        it = I.get(i)
        if it and it['dur'][0] > 0: continue
        V.pop(i)
        if it: ef += [y for q in _moradores(E, v['lugar'], (pid,))[:4] for y in _lembra(E, q, pid, 'a peça com o sinete dele quebrou', v['quebra'])]
    enc = m.get('enc')
    if enc and _dia(E) % 7 == 0 and _eu_vivo(E) == pid and _sem_encomenda(E, pid):
        ef.append(_poe(pid, 'selo', dict(m, V=V, enc=None, enc_dia=_dia(E)))); _ap(E, pid, ef, f"chega recado de {_nm_l(E, enc['lugar'])} pelo nome no sinete"); _encomenda(E, pid, enc['lugar'], enc['tipo'], enc.get('familia'), enc['cat'], 0.9, 42, adianta=0, falha=-1, fama=0, de=enc['lugar'], cobre=enc.get('cobre')); return
    if ef or len(V) < len(m.get('V') or {}): _ap(E, pid, ef + [_poe(pid, 'selo', dict(m, V=V))], f"a peça com o sinete de {p['nome']} quebrou")


# ---------- a encomenda: a caixa pergunta, o prazo corre, a entrega paga ----------
def encomenda_vale(tipo, familia, cat, cobre=None):
    """o valor de tabela da peça que uma encomenda pede: a categoria e o TAMANHO dela (a adaga vale um terço da espada; o elmo, um quarto da armadura inteira), como na loja"""
    import tabelas_mercado as C
    return C.valor_peca(cat, 1, 1, peso=M.peso_da_peca(tipo, cobre, familia))


def _sem_encomenda(E, pid):
    """nenhuma encomenda aceita, e nenhuma à espera na caixa: vem uma de cada vez. (O conserto da prata) O pedido guarda a lista de encomendas do dia em que chegou: com dois à espera, aceitos os dois,
    o segundo apagava o primeiro sem dizer nada; e o aceito depois de uma entrega punha de volta a encomenda já paga"""
    import caixa
    return not _u(_p(E, pid), 'obra') and not any(y[:4] == ['pessoa', pid, 'marca.u_obra', 'poe'] for _, x in caixa.abertos(E) for y in (x.get('efeitos') or {}).get('a') or [])


def _encomenda(E, pid, lid, tipo, familia, cat, paga, prazo, adianta=0.0, materia=0, falha=-3, fama=-5, de=None, livre=False, chave=None, cobre=None):
    """o pedido na caixa; aceito, vira linha da marca.u_obra {L: [...]}; a paga sai do lugar (ou do senhor), na entrega. (O conserto da prata) A paga é pelo valor da peça PEDIDA, com o tamanho dela
    (antes todas valiam a espada: a adaga Incomum, de 60, saía por 103); a armadura diz o que tem de cobrir (sem `cobre`: a inteira, tronco, braços e pernas)"""
    import caixa
    cb = list(cobre or ['tronco', 'braços', 'pernas']) if tipo == 'armadura' else None
    v = max(5, round(encomenda_vale(tipo, familia, cat, cb) * paga)); sen = de if de in E['gente'] else None; ad = int(v * adianta)
    o_que = f"{'uma ' + (familia or 'peça') if tipo == 'arma' else 'um escudo' if tipo == 'escudo' else 'uma armadura (' + ', '.join(cb) + ')'} de categoria {T.CATS[cat]} ou melhor"
    id_ = _novo_obra(E, pid); reg = dict(id=id_, lugar=lid, de=sen, tipo=tipo, familia=familia, cat=cat, cobre=cb, prata=v - ad, ate=_dia(E) + prazo, falha=falha, fama=fama); L = (_u(_p(E, pid), 'obra') or {}).get('L', [])
    fonte = lambda q: [['pessoa', sen, 'moedas', 'soma', -q]] if sen else [['estoque', lid, 'prata', 'soma', -q]]
    a = [_poe(pid, 'obra', dict(L=L + [reg]))] + (fonte(ad) + [['pessoa', pid, 'moedas', 'soma', ad]] if ad else []) + ([['pessoa', pid, 'carga.metal:' + str(min(cat, M.MATERIA_ATE)), 'soma', materia]] if materia else []) + (unica.gasta(E, pid, chave) if chave else [])
    b = [] if livre else (_lembra(E, sen, pid, 'recusou a minha encomenda', -1) if sen else [])
    return caixa.nova(E, sen or lid, f"{o_que}, em {prazo} dias, por {v} de prata" + (f" ({ad} adiantados)" if ad else '') + (f" e {materia} de metal da coroa" if materia else ''), _dia(E) + 7, dict(a='aceita a encomenda', b='diz não' + (', sem ofender' if livre else '')), dict(a=a, b=b), 'b', motivo='o nome dele chegou lá')


def _novo_obra(E, pid): return 'e' + str(1 + max([int(y['id'][1:]) for y in (_u(_p(E, pid), 'obra') or {}).get('L', [])] + [0]))


JA_VENDIDA = (' vendeu à loja ', ' comprou ', ' levou fiado da loja ', ' entregou a encomenda ', ' arrematada por ')      # o que a história de uma peça diz quando ela já passou por uma prateleira (mercado.py, o fiado, a entrega, o leilão)
def ja_vendida(it): return any(y in f' {h} ' for h in it.get('historia') or [] for y in JA_VENDIDA)


def entrega(E, pid, peca=None, **x):
    """`oficio.py entrega ITEM`: a peça da encomenda, no lugar (ou a quem) pediu: paga na hora, da bolsa de quem encomendou. (O conserto da prata) A encomenda pede peça NOVA: a que já passou por uma
    prateleira não serve (vendia-se a peça quente, comprava-se de volta e entregava-se a mesma: +77 de prata na hora); a armadura tem de cobrir o que o pedido diz; e a entrega à loja ocupa o balcão"""
    import estado, mercado
    if not peca: sys.exit('diga a peça: `python3 oficio.py entrega ITEM` (o id dela no Livro de Itens; `python3 caixa.py ver` mostra o que a encomenda pede). Nada mudou.')
    p = _p(E, pid); it = E['itens']['itens'].get(peca) or sys.exit(f'não há o item "{peca}" no Livro de Itens. Nada mudou.'); lid = estado.onde(E, pid); L = (_u(p, 'obra') or {}).get('L', [])
    m = next((y for y in L if y['tipo'] == it['tipo'] and it['cat'] >= y['cat'] and (not y.get('familia') or y['familia'] == it.get('familia')) and (not y.get('cobre') or set(y['cobre']) <= set(it.get('cobre') or [])) and y['lugar'] == lid), None) or sys.exit('nenhuma encomenda daqui pede esta peça (o tipo, a família, o que a armadura cobre, a categoria, o lugar). Nada mudou.')
    if it.get('dono') != pid or it.get('uso') or it.get('feito_por') != pid: sys.exit('entrega-se o que é dele, guardado, e que ele fez. Nada mudou.')
    if ja_vendida(it): sys.exit(f"{it['nome']} já passou por uma prateleira (a história dela o diz): a encomenda pede peça nova, saída da bigorna dele. Nada mudou.")
    if it.get('vale_peso'): sys.exit(f"{it['nome']} voltou ao fogo e mudou de forma: a encomenda pede peça forjada assim desde o começo. Nada mudou.")      # (variedade)
    nao_passa(E, pid, peca, m['de'] if (E['gente'].get(m['de']) or {}).get('estado') == 'vivo' else lid)      # (variedade) só o ponto: o resto do vendavel não valia para a encomenda
    sen = m['de'] if (E['gente'].get(m['de']) or {}).get('estado') == 'vivo' else None; bolsa = _p(E, sen)['moedas'] if sen else E['lugares'][lid]['estoque'].get('prata', 0); v = min(m['prata'], int(bolsa))
    ef = [['item', peca, 'dono', 'poe', sen]] + ([] if sen else [['item', peca, 'onde', 'poe', lid]]) + [['pessoa', sen, 'moedas', 'soma', -v] if sen else ['estoque', lid, 'prata', 'soma', -v], ['pessoa', pid, 'moedas', 'soma', v], _poe(pid, 'obra', dict(L=[y for y in L if y is not m]) if len(L) > 1 else None), ['pessoa', pid, 'fama', 'soma', 1]] + (_lembra(E, sen, pid, 'entregou a encomenda no prazo', 2) if sen else [])
    ef.append(['item', peca, 'historia', 'junta', f"Dia {_dia(E)}: {p['nome']} entregou a encomenda {estado.em(E, lid)}, por {v} de prata"])
    if not sen and mercado.tem_mercado(E, lid): ef.append(mercado.ocupa_balcao(E, lid, it))      # a peça que a LOJA encomendou vai para a prateleira dela, e ocupa o balcão como qualquer venda
    estado.aplica(E, 'venda', ef, onde=lid, quem=[pid] + ([sen] if sen else []), texto=f"{p['nome']} entrega {it['nome']}, da encomenda")
    return f"Encomenda entregue: {it['nome']}, por {v} de prata" + (f" (a bolsa só tinha isso: o trato era {m['prata']})" if v < m['prata'] else '') + '.'


@porta_(VIRADA)
def _v_obra(E, pid, p):
    for m in list((_u(p, 'obra') or {}).get('L', [])):
        if _dia(E) <= m['ate']: continue
        L = [y for y in (_u(_p(E, pid), 'obra') or {}).get('L', []) if y != m]
        _ap(E, pid, [_poe(pid, 'obra', dict(L=L) if L else None)] + (_lembra(E, m['de'], pid, 'não entregou a encomenda', m['falha']) if m['de'] else [y for q in _moradores(E, m['lugar'], (pid,))[:3] for y in _lembra(E, q, pid, 'não entregou a encomenda', m['falha'])]) + ([['pessoa', pid, 'fama', 'soma', max(m['fama'], -_p(E, pid).get('fama', 0))]] if m['fama'] and _p(E, pid).get('fama', 0) > 0 else []), f"passou o prazo da encomenda de {p['nome']}")


@unica.faz('encomenda_rei')
def _encomenda_rei(E, pid, k, n, **x):
    """(chega sozinha, na virada) o senhor mais rico do mapa manda a obra grande: a paga acima do valor, o prazo, e a matéria da coroa"""
    sens = [q for q, y in E['gente'].items() if isinstance(y, dict) and y.get('estado') == 'vivo' and y.get('papel') in ('senhor', 'mestre de guilda', 'nobre') and y.get('lugar') in E['lugares']]
    mao = (_p(E, pid).get('maestria') or {}).get('forja', 0); cat = min(3, max(1, mao // 2)); import estado
    t = estado.sorte(E, f"encomenda|{pid}|{_dia(E)}").choice([('arma', 'espada'), ('arma', 'martelo'), ('armadura', None), ('escudo', None)])      # (o conserto da prata) a peça primeiro: a paga é pelo valor DELA (o martelo vale mais que a espada), e o senhor tem de poder pagá-la
    sens = [q for q in sens if _p(E, q)['moedas'] >= encomenda_vale(t[0], t[1], cat) * n['paga_pct'] * 0.5]; cat = cat if sens else 1; sens = sens or [q for q, y in E['gente'].items() if isinstance(y, dict) and y.get('estado') == 'vivo' and y.get('papel') == 'senhor']
    if not sens: return None
    s = max(sens, key=lambda q: _p(E, q)['moedas'])
    return _encomenda(E, pid, _p(E, s)['lugar'], t[0], t[1], cat, n['paga_pct'], n['prazo_dias'], adianta=n['adianta'], materia=3 if n['materia_da_coroa'] else 0, falha=n['opiniao_falha'], de=s, livre=bool(n['recusa_livre']), chave=k)


@porta_(VIRADA)
def _v_rei(E, pid, p):
    if _dia(E) % 14 == 0 and _eu_vivo(E) == pid and unica.tem(p, 'encomenda_rei', E) and _sem_encomenda(E, pid) and unica.pode(E, pid, 'encomenda_rei') is None: unica.usa(E, pid, 'encomenda_rei')


@unica.faz('moeda_de_esmola')
def _esmola(E, pid, k, n, **x):
    """`mercado.py esmola`: a décima da venda do dia, na praça: por uns dias pede melhor e compra mais barato ali"""
    import estado
    lid = estado.onde(E, pid); p = _p(E, pid)
    if not _povoado(E, lid): sys.exit('a esmola é na praça, à vista de gente. Nada mudou.')
    v = max(-n['prata'], round(_hoje_de(E, p, 'vendido').get('prata', 0) / 10)); D = {q: y for q, y in (_u(p, 'esmola') or {}).items() if _dia(E) < y['ate'] or _dia(E) - y['dia'] < n['a_cada_dias']}
    if lid in D and _dia(E) - D[lid]['dia'] < n['a_cada_dias']: sys.exit(f"aqui, só no Dia {D[lid]['dia'] + n['a_cada_dias']}. Nada mudou.")
    if p['moedas'] < v: sys.exit(f"a esmola é {v} de prata, e {p['nome']} tem {p['moedas']}. Nada mudou.")
    pob = sorted(_moradores(E, lid, (pid,)), key=lambda q: _p(E, q)['moedas'])[:3] or sys.exit('não há a quem dar. Nada mudou.'); c, r = divmod(v, len(pob)); ef = _paga(E, pid, k, n, sem=('prata',)) + [['pessoa', pid, 'moedas', 'soma', -v]]
    for i, q in enumerate(pob): ef += ([['pessoa', q, 'moedas', 'soma', c + (i < r)]] if c + (i < r) else []) + _lembra(E, q, pid, 'deu a décima na praça', n['opiniao'])
    ef.append(_poe(pid, 'esmola', dict(D, **{lid: dict(dia=_dia(E), ate=_dia(E) + n['dias'], soma=n['soma'], compra=n['compra_menos'])})))
    estado.aplica(E, 'venda', ef, onde=lid, quem=[pid] + pob, texto=f"{p['nome']} dá {v} de prata na praça {estado.de(E, lid)}")
    return f"{p['nome']} dá {v} de prata a {', '.join(_nm(E, q) for q in pob)}, e não diz nada. A rua diz por ele: por {n['dias']} dias, com {n['vale_para']}, +{n['soma']} na fala e {_virg(100 * n['compra_menos'])}% a menos no que compra ali."


# ==================== AS RARAS PARA CIMA: A FALA ====================
def opina(E, ouvinte, pid, op):
    """(fala.conta) a opinião que entra no pedido: a de quem usa outra cara não é a dele"""
    f = FALA.get('opina'); return f(E, ouvinte, pid, op) if f else op


def _soma_fala(E, p, o):
    """o que ficou de um ato do dia: a esmola no lugar, o bolso lido, o outro sem sombra"""
    L = []; e = (_u(p, 'esmola') or {}).get((o or {}).get('lugar') or p.get('lugar')) if o else None
    if e and _dia(E) < e['ate']: L.append(('a Moeda de Esmola', e['soma']))
    m = _hoje_de(E, p, 'lido')
    if m and o and m['quem'] in E['gente'] and E['gente'][m['quem']] is o: L.append(('Ler o Bolso', m['soma']))
    s = _u(p, 'sem_sombra')
    if _vale(E, s): L.append(('sem sombra', s['opiniao']))
    return L


def _pede(E, pid, ordem, alvo, degrau, o_que, x, como, modo):
    """o pedido de sempre (a conta à mesa primeiro, a rolagem depois), com o modo da única. Na `conta` nada se gasta"""
    import fala as fl
    kw = dict(jeito=x.get('jeito', 'firme'), caminho=x.get('caminho'), ameaca='ameaca' in (x.get('solto') or ()))
    with _modo(FALA, **modo):
        if ordem == 'conta': return None, fl.conta_pedido(E, pid, alvo, degrau, kw['jeito'], kw['caminho'], kw['ameaca'])
        if not o_que: sys.exit('o quê? `fala.py pede QUEM DEGRAU "o quê" ...`. Nada mudou.')
        return fl.pede(E, pid, alvo, degrau, o_que, kw['jeito'], caminho=kw['caminho'], ameaca=kw['ameaca'], como=f"fala.py conta {alvo} {degrau} jeito={kw['jeito']} {como}")


@unica.faz('outra_cara')
def _outra_cara(E, pid, k, n, alvo=None, degrau=None, o_que=None, cara=None, ordem='pede', **x):
    """`fala.py pede QUEM DEGRAU "o quê" cara=NOME` (e `fala.py conta ... cara=NOME` antes): o pedido sem a opinião que têm dele"""
    import estado, fala as fl
    nome = 'cara:' + str(cara); b = _gente(E, pid, alvo); jeito = fl._jeito(x.get('jeito', 'firme'))
    def op(E_, ouvinte, pid_, v):
        if not n['opiniao_zero']: return v
        return max(-10, min(10, sum(m['peso'] for m in _p(E, ouvinte).get('memoria') or [] if m.get('de') == nome))) if n['cara_fica'] else 0
    def falou_(E_, pid_, ouvinte, c, fx, ef):
        for y in ef:
            if y[0] == 'pessoa' and y[2] == 'memoria' and isinstance(y[4], dict) and y[4].get('de') == pid: y[4] = dict(y[4], de=nome)
        ef += unica.gasta(E, pid, k); ef.append(_poe(pid, 'cara', dict(nome=cara, dia=_dia(E))))
        if c['margem'] <= -5:
            viu = [alvo] + [q for q in _moradores(E, estado.onde(E, pid), (pid, alvo))][:3]
            for q in viu: ef += _lembra(E, q, pid, f'fingiu ser {cara}', n['opiniao_falha'])
            return f"A CARA CAI: {len(viu)} viram quem ele é ({n['opiniao_falha']} cada)".replace('-', '−')
        return f'a memória fica com {cara}'
    R, t = _pede(E, pid, ordem, alvo, degrau, o_que, x, f'cara={cara}', dict(opina=op, soma=[('a Outra Cara', n['soma'])] if n['soma'] else [], falou=falou_)); return t


@unica.faz('letra_miuda')
def _miuda(E, pid, k, n, alvo=None, degrau=None, o_que=None, ordem='pede', dias=None, **x):
    """`fala.py pede QUEM DEGRAU "o quê" miuda` (e `fala.py conta ... miuda` antes): o trato escrito com a letra pequena"""
    import fala as fl
    b = _gente(E, pid, alvo); d = fl.degrau_de(degrau)
    if fl.H.FALA_ORDEM.index(d) > fl.H.FALA_ORDEM.index(n['pedido_ate']): sys.exit(f"o papel aguenta pedido até {fl.H.FALA_DIZ[n['pedido_ate']]}. Nada mudou.")
    def falou_(E_, pid_, ouvinte, c, fx, ef):
        ef += _paga(E, pid, k, n)
        if fx not in ('bem', 'preco'): return ''
        L = (_u(_p(E, pid), 'caderno') or {}).get('L', []); ate = _dia(E) + (int(dias) if str(dias or '').isdigit() else 28); ef.append(_poe(pid, 'caderno', dict(L=[y for y in L if y['quem'] != alvo] + [dict(quem=alvo, diz=o_que, ate=ate, peso=n['opiniao_se_quebra'], miuda=True)])))
        return f"assinado até o Dia {ate}: se {b['nome']} volta atrás, `fala.py caderno {alvo} quebrou` ({n['opiniao_se_quebra']} dos que souberam); se é {_nm(E, pid)}, `fala.py caderno {alvo} quebrei`".replace('(-', '(−')
    return _pede(E, pid, ordem, alvo, degrau, o_que, x, 'miuda', dict(soma=[('a Letra Miúda', n['soma'])], falou=falou_))[1]


def pede_favor(E, pid, alvo=None, degrau=None, o_que=None, ordem='pede', **x):
    """`fala.py pede QUEM DEGRAU "o quê" favor`: cobra o favor que ele deve: o pedido custa um degrau a menos, uma vez"""
    import fala as fl
    L = (_u(_p(E, pid), 'favor') or {}).get('L', []); m = next((y for y in L if y['quem'] == alvo), None) or sys.exit(f"{_nm(E, alvo)} não deve favor a {_nm(E, pid)}. Nada mudou.")
    d = fl.degrau_de(degrau); i = fl.H.FALA_ORDEM.index(d)
    if not i: sys.exit('o pedido pequeno já é pequeno: guarde o favor. Nada mudou.')
    gasta_ = lambda E_, p_, o_, c, fx, ef: ef.append(_poe(pid, 'favor', dict(L=[y for y in L if y is not m]) if len(L) > 1 else None)) or 'o favor está pago'
    return _pede(E, pid, ordem, alvo, fl.H.FALA_ORDEM[i - 1], o_que, x, 'favor', dict(falou=gasta_))[1] + f"\n(o favor: o que era {fl.H.FALA_DIZ[d]} conta como {fl.H.FALA_DIZ[fl.H.FALA_ORDEM[i - 1]]})"


def _tenta(E, pid, o_que, atr, base, alvo=None, resiste='Vontade', mais=0, oculto=False):
    """o teste de quem usa a única contra uma pessoa: o número, com o peso do atributo de quem resiste"""
    import teste
    b = _p(E, alvo) if alvo else None; return teste.rola(E, o_que, atr, T.cd(base) + (T.passivo(b['atributos'][resiste]) // 2 if b else 0), mais=mais, quem=pid, oculto=oculto)


def _op(E, q, pid): import gente; return gente.opiniao(E, q, pid)[0]
def _atr(E, novo, velho): import estado; return novo if estado.doze(E) else velho


@unica.faz('pecado_contado')
def _pecado(E, pid, k, n, alvo=None, espalha=None, **x):
    """`fala.py confissao QUEM`: senta, não olha, e espera: a verdade que não se diz na praça. `fala.py confissao QUEM espalha`: conta o que ouviu, e perde o dom"""
    import teste
    b = _gente(E, pid, alvo)
    if _op(E, alvo, pid) < 0: sys.exit(f"{b['nome']} não o quer por perto (a opinião é de {_op(E, alvo, pid)}). Nada mudou.")
    ef = _paga(E, pid, k, n); r = _tenta(E, pid, f"esperar que {b['nome']} conte", _atr(E, 'Empatia', 'Vontade'), 24, alvo, mais=n['soma'] + _op(E, alvo, pid))
    if r['passou']: ef.append(_poe(pid, 'ouviu', dict(L=[y for y in (_u(_p(E, pid), 'ouviu') or {}).get('L', []) if y != alvo][-5:] + [alvo])))
    pq = _blocos(E, pid, n['blocos'], ef, f"{_nm(E, pid)} senta ao lado de {b['nome']} e não olha", 'fala', com=[alvo])
    return teste.diz(E, r) + ('\n' + _verdades(E, pid, 'o Pecado Contado', n['verdades'], b['nome']) if r['passou'] else f"\n{b['nome']} fala do tempo.") + _parou(pq, '')


def confissao(E, pid, alvo=None, espalha=None, **x):
    """`fala.py confissao QUEM`: o Pecado Contado: senta-se com ele, e ele conta; `fala.py confissao QUEM espalha`: conta na praça o que ouviu, e perde o dom"""
    import estado
    if espalha != 'espalha': return unica.usa(E, pid, 'pecado_contado', alvo=alvo)
    if alvo not in (_u(_p(E, pid), 'ouviu') or {}).get('L', []): sys.exit(f"{_nm(E, alvo)} não lhe contou nada. Nada mudou.")
    ef = [_perde(E, pid, 'pecado_contado', 30)] + _lembra(E, alvo, pid, 'espalhou o que eu contei', -4) + _noticia(E, estado.onde(E, pid), f"{_nm(E, pid)} contou na praça o que {_nm(E, alvo)} lhe disse em segredo", 2, ('fala',), quem=pid)
    estado.aplica(E, 'fala', ef, onde=estado.onde(E, pid), quem=[pid], texto=f"{_nm(E, pid)} espalha a confissão de {_nm(E, alvo)}"); return f"{_nm(E, pid)} espalha: {_nm(E, alvo)} lembra (−4), e o dom o larga até o Dia {_dia(E) + 30}."


def _perde(E, pid, k, dias): return _poe(pid, 'sem', dict(_u(_p(E, pid), 'sem') or {}, **{k: _dia(E) + dias}))
def sem_dom(E, p, k):
    """(unica.pode) a única que ele perdeu por quebrar o trato dela"""
    d = (_u(p, 'sem') or {}).get(k); return f"ele a perdeu por quebrar o trato dela: volta no Dia {d}" if d and _dia(E) < d else None


@unica.faz('jura_prende')
def _jura(E, pid, k, n, alvo=None, pergunta=None, **x):
    """`fala.py jura QUEM "pergunta"`: a mão na mão: quem jura não mente até o sol se pôr"""
    import estado, teste
    b = _gente(E, pid, alvo); r = teste.rola(E, f"{b['nome']} segurar a mentira diante da jura", n['teste'], T.cd(n['cd']), quem=alvo, oculto=True); ef = unica.gasta(E, pid, k)
    if r['passou']:
        estado.aplica(E, 'fala', ef + _lembra(E, alvo, pid, 'tentou me prender numa jura', -1), onde=estado.onde(E, pid), quem=[pid, alvo], texto=f"{_nm(E, pid)} pede a jura a {b['nome']}, que tira a mão")
        return teste.diz(E, r) + f"\n{b['nome']} tira a mão: sabe que tentaram (−1), e diz o que quiser."
    estado.aplica(E, 'fala', ef, onde=estado.onde(E, pid), quem=[pid, alvo], texto=f"{b['nome']} jura na mão de {_nm(E, pid)}")
    return teste.diz(E, r) + f"\n{b['nome']} jurou" + (f" (\"{pergunta}\")" if pergunta else '') + '\n' + _verdades(E, pid, 'a Jura que Prende', n['verdades'], b['nome']) + (f"\nE {_nm(E, pid)} responde a {n['responde']} pergunta de {b['nome']}, também com a verdade: o preço." if n['responde'] else '')


@unica.faz('mortos_falam')
def _mortos(E, pid, k, n, alvo=None, **x):
    """`magia_mundo.py ouvir [MORTO]`: no escuro, junto de onde alguém morreu: um deles vem, e responde"""
    import estado
    lid = estado.onde(E, pid); ms = sorted((q for q, y in E['gente'].items() if isinstance(y, dict) and y.get('estado') == 'morto' and (y.get('morte') or {}).get('onde', y.get('lugar')) == lid), key=lambda q: -(_p(E, q).get('morte') or {}).get('dia', 0))
    if not ms: sys.exit('ninguém morreu aqui que ele possa chamar (um túmulo, um campo de batalha, um corpo). Nada mudou.')
    q = alvo if alvo in ms else ms[0]; ef = _paga(E, pid, k, n)
    pq = _blocos(E, pid, n['blocos'], ef, f"{_nm(E, pid)} senta no escuro {estado.em(E, lid)}, e um deles vem", 'rito'); m = _p(E, q).get('morte') or {}
    t = f"Vem {_nm(E, q)}" + (f", que morreu no Dia {m['dia']}" if m.get('dia') is not None else '') + '.\n' + _verdades(E, pid, 'os Mortos Falam', n['verdades'], f"{_nm(E, q)}, sobre a própria morte ou o que viu em vida")
    return t + (f"\nQuem mais está aqui: {', '.join(_nm(E, y) for y in ms if y != q) or 'mais ninguém'}." if n['verdades'] > 1 else '') + _parou(pq, '')


@unica.faz('desafio')
def _desafio_fora(E, pid, k, n, alvo=None, **x):
    """`classe.py desafio NOME`: chama pelo nome, diante de todos: quem recusa perde a fama; quem aceita, luta"""
    import estado, nivel as nv
    b = _gente(E, pid, alvo); p = _p(E, pid); lid = estado.onde(E, pid); na, nb = (nv.nivel(y) if hasattr(nv, 'nivel') else y.get('nivel', 1) for y in (p, b)); fb = b.get('fama', 0)
    aceita = nb >= na - 2 and estado.sorte(E, f"desafio|{pid}|{alvo}|{_dia(E)}").random() < min(0.9, 0.35 + 0.05 * max(0, fb) + (0.2 if nb >= na else 0) + (0.2 if _op(E, alvo, pid) <= -3 else 0)); ef = unica.gasta(E, pid, k)
    if aceita: ef.append(_poe(pid, 'duelo', dict(com=alvo, ate_dia=_dia(E) + 1)))
    else: ef += ([['pessoa', alvo, 'fama', 'soma', max(n['fama_recusa'], -fb)]] if fb > 0 else []) + _noticia(E, lid, f"{b['nome']} recusou o desafio de {p['nome']}, diante de todos", 2, ('luta',), quem=alvo)
    estado.aplica(E, 'fala', ef, onde=lid, quem=[pid, alvo], texto=f"{p['nome']} desafia {b['nome']} {estado.em(E, lid)}")
    return f"{p['nome']} chama {b['nome']} pelo nome. " + (f"{b['nome']} ACEITA: o duelo é hoje ou amanhã (`ato.py duelo {b['nome']}`); se {p['nome']} perder, {b['nome']} leva até 10 da fama de quem o chamou." if aceita else f"{b['nome']} RECUSA: perde {min(-n['fama_recusa'], max(0, fb))} de fama, e a praça conta.")


def _brecha_opcao(E, x, letra, eu):
    """os efeitos da opção sem o custo dela para quem a acha: a opinião que cairia, a fama, o que ele daria. A prata e a coisa que mudariam de mão não nascem: o que ele não dá, o outro não recebe"""
    ef = [list(y) for y in x['efeitos'].get(letra) or []]; sai = []
    for y in ef:
        ruim = y[0] == 'pessoa' and ((y[1] == eu and y[3] == 'soma' and isinstance(y[4], (int, float)) and y[4] < 0 and (y[2] in ('moedas', 'fama') or y[2].startswith('carga.'))) or (y[2] == 'memoria' and isinstance(y[4], dict) and y[4].get('de') == eu and y[4].get('peso', 0) < 0))
        if ruim: sai.append(y)
    fica = [y for y in ef if y not in sai]
    for s in sai:
        if s[2] in ('moedas',) or s[2].startswith('carga.'):
            bem = 'prata' if s[2] == 'moedas' else s[2][6:]
            for y in fica:
                if (y[0] == 'estoque' and y[2] == bem or y[0] == 'pessoa' and y[1] != eu and y[2] == s[2]) and y[3] == 'soma' and y[4] > 0: fica.remove(y); break
            if s[2].startswith('carga.'):                    # a coisa que ele não entrega, ninguém paga: a paga também não vem
                fica = [y for y in fica if not (y[0] == 'pessoa' and y[2] == 'moedas')]
    return fica, len(sai)


@unica.faz('brecha')
def _brecha(E, pid, k, n, pedido=None, letra=None, **x):
    """`caixa.py brecha XID LETRA`: outra opção do mesmo pedido, sem o custo dela; `missoes.py brecha MID`: larga a missão sem a falta"""
    import estado, teste
    W_ = E.get('mundo') or {}; mi = (W_.get('missoes') or {}).get(pedido); c = (W_.get('caixa') or {}).get(pedido); feitas = (_u(_p(E, pid), 'brechas') or {}).get('L', [])
    if pedido in feitas: sys.exit('nesse pedido ele já procurou a brecha. Nada mudou.')
    if mi:
        if 'missão' not in n['vale_para']: sys.exit('a brecha em missão é da Firmada em diante. Nada mudou.')
        if mi['estado'] != 'tomada' or mi.get('quem') != pid: sys.exit('não é missão que ele tenha tomado. Nada mudou.')
        de = mi['de']; nome = 'a missão'
    elif c:
        venceu = c.get('fim') is not None
        if venceu and not ('venceu' in n['vale_para'] and c['prazo'] >= _dia(E) - 2 and c['fim'] == c['padrao']): sys.exit('esse pedido já se resolveu. Nada mudou.')
        if letra not in c['opcoes']: sys.exit(f"diga a opção: {', '.join(f'{q}) {v}' for q, v in c['opcoes'].items())}. Nada mudou.")
        da_porta = __import__('porta').brecha(E, pid, pedido, letra)      # (a equipe, porta) o pedido de quem bateu, e o do fio: a história segue, e o que não cabe é recusado antes do dado
        de = c['de']; nome = f"\"{c['opcoes'][letra]}\""
    else: sys.exit(f'não há o pedido nem a missão "{pedido}". Nada mudou.')
    r = _tenta(E, pid, f'achar a brecha em {nome}', 'Vontade', 26, de if de in E['gente'] else None, mais=n['soma'] + ((_p(E, pid).get('maestria') or {}).get('comércio', 0)))
    ef = unica.gasta(E, pid, k) + [_poe(pid, 'brechas', dict(L=feitas[-9:] + [pedido]))]; lid = estado.onde(E, pid)
    if not r['passou']:
        estado.aplica(E, 'fala', ef + (_lembra(E, de, pid, 'procurou uma brecha no que pedi', n['opiniao_falha']) if de in E['gente'] else []), onde=lid, quem=[pid], texto=f"{_nm(E, pid)} não acha a brecha"); return teste.diz(E, r) + f"\nNão há brecha, e {_nm(E, de) if de in E['gente'] else 'quem pediu'} percebeu a procura ({n['opiniao_falha']}). O pedido continua de pé.".replace('(-', '(−')
    if mi: estado.aplica(E, 'missao', ef + [['mundo', 'missoes', pedido, 'estado', 'poe', 'falhou']], onde=mi['onde'], quem=[pid], texto=f"{_nm(E, pid)} acha a brecha e deixa a missão {pedido} sem falta"); return teste.diz(E, r) + f'\nA missão {pedido} se desfaz na letra: nem a fama nem a opinião caem.'
    fx, tirou = _brecha_opcao(E, c, letra, pid)
    if da_porta: fx, tirou = da_porta                       # (a equipe, porta)
    estado.aplica(E, 'caixa', ef + fx + [['mundo', 'caixa', pedido, 'fim', 'poe', letra]], onde=lid, quem=[pid], texto=f"o pedido {pedido}: {c['opcoes'][letra]}, pela brecha"); return teste.diz(E, r) + f"\n{pedido}: {c['opcoes'][letra]}, sem o custo ({tirou} {_s(tirou, 'perda ficou', 'perdas ficaram')} do lado de fora)."


@unica.faz('quanto_te_pagam')
def _compra_divida(E, pid, k, n, alvo=None, **x):
    """`fala.py compra QUEM`: compra a dívida do homem (o soldo de um mês dele, pago a quem ele deve): passa a ser o dono dela, e ele lhe deve um favor"""
    import estado
    b = _gente(E, pid, alvo); p = _p(E, pid); lid = estado.onde(E, pid); v = max(5, round(M.SALARIO[b.get('grau_oficio', 'diarista')] * 28 * n['preco_vezes'] / 2)); cred = _mercador(E, lid)
    if b.get('papel') in ('senhor', 'nobre') or b['moedas'] > v: sys.exit(f"{b['nome']} não deve a ninguém que se possa pagar. Nada mudou.")
    if any(y['quem'] == alvo for y in (_u(p, 'favor') or {}).get('L', [])): sys.exit(f"{b['nome']} já lhe deve. Nada mudou.")
    if p['moedas'] < v: sys.exit(f"a dívida é de {v} de prata, e {p['nome']} tem {p['moedas']}. Nada mudou.")
    pagou = [['pessoa', cred, 'moedas', 'soma', v]] if cred and cred != alvo else [['estoque', lid, 'prata', 'soma', v]]
    estado.aplica(E, 'fala', unica.gasta(E, pid, k, alvo=alvo) + [['pessoa', pid, 'moedas', 'soma', -v]] + pagou + [_favor(E, pid, alvo, 'comprei a dívida dele')], onde=lid, quem=[pid, alvo], texto=f"{p['nome']} compra a dívida de {b['nome']}")
    return f"{p['nome']} paga {v} de prata a {_nm(E, cred) if cred and cred != alvo else 'quem ' + b['nome'] + ' devia'}: a dívida de {b['nome']} agora é dele. {'Vale um pedido um degrau mais barato' if n['divida_compra'] else ''} (`fala.py pede {alvo} ... favor`)."


# ==================== AS RARAS PARA CIMA: A MAGIA E O ESTUDO ====================
def _sabe_f(E, pid, f, grau_max):
    p = _p(E, pid); L = list(p.get('feiticos') or [])
    if f not in L: sys.exit((f"{p['nome']} não sabe {T.nome_feitico(f) if f in T.FEITICOS else f}" if f else 'diga o feitiço') + (f" (sabe: {', '.join(y for y in L if y not in T.TRUQUES)})" if L else '') + '. Nada mudou.')
    if f in T.TRUQUES or T.FEITICOS[f]['grau'] > grau_max: sys.exit(f"só feitiço de luta, até o grau {grau_max}. Nada mudou.")
    return T.FEITICOS[f]


@unica.faz('frasco_de_centelha')
def _centelha(E, pid, k, n, **x):
    """`alquimia.py centelha`: fecha a Mana no vidro; `alquimia.py beber centelha` a devolve, um pouco menor"""
    L = [y for y in (_u(_p(E, pid), 'centelha') or {}).get('L', []) if y['ate'] >= _dia(E)]
    if len(L) >= n['unidades']: sys.exit(f"guarda {n['unidades']} {_s(n['unidades'], 'frasco', 'frascos')}, e já {_s(len(L), 'tem 1', f'tem {len(L)}')}. Nada mudou.")
    pq = _blocos(E, pid, n['blocos'], _paga(E, pid, k, n) + [_poe(pid, 'centelha', dict(L=L + [dict(ate=_dia(E) + n['dias'], sai=n['mana_sai'])]))], f"{_nm(E, pid)} fecha a centelha no vidro", 'alquimia')
    return f"{n['mana_entra']} de Mana no frasco: devolve {n['mana_sai']}, até o Dia {_dia(E) + n['dias']}. Não se vende" + _parou(pq)


def bebe_centelha(E, pid, **x):
    """`alquimia.py beber centelha`"""
    import estado
    p = _p(E, pid); L = [y for y in (_u(p, 'centelha') or {}).get('L', []) if y['ate'] >= _dia(E)]
    if not L: sys.exit(f"{p['nome']} não tem frasco de centelha que ainda acenda. Nada mudou.")
    q = min(L[0]['sai'], int(estado.mana_max(p) - estado.mana(p)))
    if q < 1: sys.exit(f"{p['nome']} está com a Mana cheia. Nada mudou.")
    estado.aplica(E, 'beber', [_poe(pid, 'centelha', dict(L=L[1:]) if L[1:] else None), ['pessoa', pid, 'mana', 'soma', q]], onde=estado.onde(E, pid), quem=[pid], texto=f"{p['nome']} bebe a centelha")
    return f"{p['nome']} acende por dentro: +{q} de Mana."


@unica.faz('pedra_de_tropeco')
def _tropeco(E, pid, k, n, feitico=None, **x):
    """`encanto.py tropeco FEITIÇO`: o feitiço fechado numa pedra, deixada onde ele está: sai no primeiro inimigo da luta que abrir ali"""
    import estado
    f = _sabe_f(E, pid, feitico, n['grau_max']); p = _p(E, pid); lid = _aqui_mesmo(E, pid); L = [y for y in (_u(p, 'tropeco') or {}).get('L', []) if y['ate'] >= _dia(E)]
    if f.get('alvo') in ('si', 'amigo') or __import__('tabelas_magia').FEITICOS[feitico]['tipo'] not in __import__('magia').HOSTIS: sys.exit('o que se deixa no caminho é feitiço que pega inimigo. Nada mudou.')
    if len(L) >= n['unidades']: sys.exit(f"já há {len(L)} {_s(len(L), 'pedra armada', 'pedras armadas')}. Nada mudou.")
    if estado.mana(p) < f['mana']: sys.exit(f"{T.nome_feitico(feitico)} pede {f['mana']} de Mana, e {p['nome']} tem {int(estado.mana(p))}. Nada mudou.")
    pq = _blocos(E, pid, n['blocos'], _paga(E, pid, k, n) + [['pessoa', pid, 'mana', 'soma', -f['mana']], _poe(pid, 'tropeco', dict(L=L + [dict(feitico=feitico, grau=max(1, f['grau']), lugar=lid, ate=_dia(E) + n['dias'])]))], f"{p['nome']} fecha {T.nome_feitico(feitico)} numa pedra", 'encantar')
    return f"{T.nome_feitico(feitico)} dorme numa pedra {estado.em(E, lid) if lid in E['lugares'] else 'aqui'}, até o Dia {_dia(E) + n['dias']}: na primeira luta aberta ali, sai no inimigo que vem na frente" + _parou(pq)


def _aqui_mesmo(E, pid):
    """a sala, a estrada ou o lugar onde a pessoa está de verdade"""
    m = _p(E, pid).get('marca') or {}; d = m.get('masmorra'); v = m.get('viagem'); import estado
    return d['sala'] if isinstance(d, dict) and d.get('sala') else v['estrada'] if isinstance(v, dict) and v.get('estrada') else estado.onde(E, pid)


@unica.faz('runa_pele')
def _runa_pele(E, pid, k, n, alvo=None, feitico=None, **x):
    """`encanto.py pele PESSOA FEITICO`: a runa no braço de quem nunca lançou nada: solta-se uma vez, na luta, com a ordem `usar`"""
    import estado
    q = pid if alvo in (pid, 'eu') else alvo; b = _gente(E, pid, q) if q != pid else _p(E, pid); f = _sabe_f(E, pid, feitico, n['grau_max']); p = _p(E, pid)
    if _vale(E, _u(b, 'runa')): sys.exit(f"{b['nome']} já leva uma runa na pele. Nada mudou.")
    if estado.mana(p) < f['mana']: sys.exit(f"{T.nome_feitico(feitico)} pede {f['mana']} de Mana, e {p['nome']} tem {int(estado.mana(p))}. Nada mudou.")
    dor = max(1, int(-n['pv'] * estado.pv_max(b)))
    if b['pv'] <= dor: sys.exit(f"{b['nome']} não aguenta a queimadura. Nada mudou.")
    ef = _paga(E, pid, k, n, sem=('pv',)) + [['pessoa', pid, 'mana', 'soma', -f['mana']], ['pessoa', q, 'pv', 'soma', -dor], _poe(q, 'runa', dict(feitico=feitico, grau=max(1, f['grau']), por=pid, ate_dia=_dia(E) + n['dias']))]
    pq = _blocos(E, pid, n['blocos'], ef, f"{p['nome']} escreve {T.nome_feitico(feitico)} na pele de {b['nome']}", 'encantar', com=[q] if q != pid else ())
    return f"A runa queima ({dor} de PV): {b['nome']} leva {T.nome_feitico(feitico)} no braço até o Dia {_dia(E) + n['dias']}, e o solta uma vez, na luta (a ordem `usar`)" + _parou(pq)


@porta_(MUNDO)
def _m_runa(E):
    """a runa que passou do dia sai da pele; quem a escreveu pode marcar outro"""
    for q, b in list(E['gente'].items()):
        m = _u(b, 'runa') if isinstance(b, dict) else None
        if m and _dia(E) > m['ate_dia'] and b.get('estado') == 'vivo': _ap(E, q, [_poe(q, 'runa', None)] + (unica.solta(E, m['por'], 'runa_pele') if m['por'] in E['gente'] and unica.tem(_p(E, m['por']), 'runa_pele', E) else []), f"a runa sai da pele de {b['nome']}")


MAE = 'A Marca-Mãe: '                                       # a linha da história da peça que a marca leva (vai com ela, seja de quem for)
@unica.faz('marca_mae')
def _marca_mae(E, pid, k, n, peca=None, nome=None, **x):
    """`encanto.py mae ITEM "NOME"`: o nome que a peça tinha antes de ser ferro: o feitiço dela sobe um grau e solta uma vez a mais por luta"""
    import estado
    it = E['itens']['itens'].get(peca) or sys.exit(f'não há o item "{peca}" no Livro de Itens. Nada mudou.'); p = _p(E, pid); en = it.get('encantos') or []
    if it.get('dono') != pid or it.get('maldita'): sys.exit(f"{it['nome']} tem de ser dele, e sem maldição. Nada mudou.")
    if not en: sys.exit(f"{it['nome']} não leva feitiço gravado. Nada mudou.")
    if not nome: sys.exit('que nome? `encanto.py mae ITEM "NOME"`. Nada mudou.')
    if any(h.startswith(MAE) for h in it.get('historia') or []): sys.exit(f"{it['nome']} já tem o nome dela. Nada mudou.")
    if not isinstance(p.get('idade'), int): sys.exit(f"{p['nome']} não tem idade na ficha: não há ano a dar. Nada mudou.")
    e = en[0]; g = min(n['grau_max'], e['grau'] + n['grau_mais']); g = max(g, e['grau']); ef = _paga(E, pid, k, n) + [['pessoa', pid, 'idade', 'poe', p['idade'] + n['anos_de_vida']]]
    if g > e['grau']: ef += [['item', peca, 'encanto', 'apaga', 0], ['item', peca, 'encanto', 'grava', {q: v for q, v in dict(e, grau=g).items() if q != 'gasto'}]]
    ef += [['item', peca, 'historia', 'junta', f"{MAE}{nome} (Dia {_dia(E)}, por {p['nome']}): solta {n['solturas_mais']} vez a mais por luta"]] + ([['item', peca, 'efeitos_livres', 'soma', n['efeitos_mais']]] if n.get('efeitos_mais') and _cabe_efeito(it) else [])
    estado.aplica(E, 'encantar', ef, onde=estado.onde(E, pid), quem=[pid], texto=f"{p['nome']} grava em {it['nome']} o nome que ela tinha: {nome}")
    return f"{it['nome']} responde por {nome}. {T.nome_feitico(e['feitico'])}: grau {e['grau']} → {g}, e solta {n['solturas_mais']} vez a mais por luta" + ('; e há um efeito a escolher (`oficio.py efeito ITEM`)' if any(y[:3] == ['item', peca, 'efeitos_livres'] for y in ef) else '') + f". Custou um ano de vida ({p['idade']} → {p['idade'] + n['anos_de_vida']}) e {n['cansaco']} de cansaço: não volta."


def _cabe_efeito(it): import oficio; return sum(1 for e in it.get('efeitos') or [] if not (isinstance(e, dict) and e.get('runa'))) + (it.get('efeitos_livres') or 0) < oficio.teto_de(it)      # (dentro do teto da peça)


@unica.faz('nome_fica')
def _nomeia(E, pid, k, n, peca=None, solto=(), **x):
    """`encanto.py nomeia ITEM`: a peça que responde pelo nome; `encanto.py nomeia ITEM solta`: assina, e ela se pode vender"""
    import estado
    it = E['itens']['itens'].get(peca) or sys.exit(f'não há o item "{peca}" no Livro de Itens. Nada mudou.'); L = [i for i in (_u(_p(E, pid), 'nomes') or {}).get('L', []) if i in E['itens']['itens']]
    if 'solta' in solto:
        if peca not in L: sys.exit(f"{it['nome']} não leva o nome dele. Nada mudou.")
        L = [i for i in L if i != peca]; estado.aplica(E, 'encantar', [_poe(pid, 'nomes', dict(L=L, cada=n['dias'], q=n['durabilidade']) if L else None)], onde=estado.onde(E, pid), quem=[pid], texto=f"{_nm(E, pid)} assina: {it['nome']} já não responde por ele"); return f"{it['nome']} já não responde por ele, e pode-se vender."
    if it.get('dono') != pid: sys.exit(f"{it['nome']} não é dele. Nada mudou.")
    if peca in L: sys.exit(f"{it['nome']} já responde pelo nome. Nada mudou.")
    if len(L) >= n['pecas']: sys.exit(f"já há {len(L)} peças com nome: solte uma (`encanto.py nomeia ITEM solta`). Nada mudou.")
    estado.aplica(E, 'encantar', _paga(E, pid, k, n) + [_poe(pid, 'nomes', dict(L=L + [peca], cada=n['dias'], q=n['durabilidade']))], onde=estado.onde(E, pid), quem=[pid], texto=f"{_nm(E, pid)} dá nome a {it['nome']}")
    return f"{it['nome']} responde pelo nome ({len(L) + 1} de {n['pecas']}). Não se vende sem ele assinar; o fio dela volta sozinho, {n['durabilidade']} de durabilidade {_s(n['dias'], 'por dia', 'a cada ' + str(n['dias']) + ' dias')}, menos na que se partiu; e na luta `fazer nome PECA` a chama à mão."


@porta_(VIRADA)
def _v_nomes(E, pid, p):
    """a peça com nome não esquece a forma que tinha"""
    m = _u(p, 'nomes')
    if not m or _dia(E) % m['cada']: return
    I = E['itens']['itens']; ef = [['item', i, 'dur', 'soma', min(m['q'], __import__('oficio').falta_solta(E, I[i]))] for i in m['L'] if i in I and I[i].get('dono') == pid and 0 < I[i]['dur'][0] < I[i]['dur'][1]]      # (variedade) falta_solta
    ef = [y for y in ef if y[4] > 0 and not __import__('oficio').recusa_conserto(E, pid, I[y[1]], y[4])]      # (variedade) a peça que não se deixa consertar não recobra o fio
    if ef: _ap(E, pid, ef, f"o fio volta às peças que respondem por {p['nome']}" + next((x for y in ef if (x := _para_ai(E, pid, y[1], y[4], m['q']))), '')); _consertou(E, pid, ef)      # (variedade) _consertou


def _para_ai(E, pid, i, v, q):      # (variedade)
    """(variedade) o que se diz quando a peça de matéria de nome parou nos três quartos, e recobrou menos do que podia"""
    it = E['itens']['itens'][i]; x = __import__('oficio').solta_diz(E, pid, it, True) if v < min(q, it['dur'][1] - it['dur'][0]) else ''; return f" ({it['nome']}: {x})" if x else ''      # (variedade)


def _consertou(E, pid, ef):      # (variedade)
    """(variedade) o ponto conserto, para cada peça a que estes efeitos, já gravados, devolveram durabilidade"""
    for y in ef:      # (variedade)
        if y[:1] == ['item'] and y[2:4] == ['dur', 'soma'] and y[4] > 0: __import__('ganchos').avisa('conserto', E, pid, y[1], y[4])      # (variedade)


@unica.faz('ferro_contou')
def _ferro(E, pid, k, n, peca=None, **x):
    """`itens.py escuta ITEM`: a peça conta; `itens.py escuta bancada`: ouve o ferro da próxima obra: vê o dado da MATÉRIA antes de escolher o quarto dado"""
    import estado, teste
    if peca == 'bancada':
        if (_u(_p(E, pid), 'ferro') or {}).get('dados'): sys.exit('ele já ouviu o ferro da próxima obra. Nada mudou.')
        ds = [teste.d20x() for _ in range(n['ve_dado'])]; nomes = ('MATÉRIA', 'PROCESSO')
        pq = _blocos(E, pid, n['blocos'], unica.gasta(E, pid, k) + [_poe(pid, 'ferro', dict(dados=ds))], f"{_nm(E, pid)} ouve o ferro antes de bater", 'habilidade')
        return 'O ferro diz: ' + '; '.join(f"o dado {'da' if q == 'MATÉRIA' else 'do'} {q} da próxima obra de forja ou couro já caiu: {'+'.join(map(str, d))}" for q, d in zip(nomes, ds)) + ' (os outros rolam no fim). Escolha agora: `quarto=acaso|paciencia`, `capricho=...`' + _parou(pq)
    it = E['itens']['itens'].get(peca) or sys.exit(f'não há o item "{peca}" no Livro de Itens. Nada mudou.')
    if it.get('dono') != pid and it.get('onde') != estado.onde(E, pid): sys.exit(f"{it['nome']} não está na mão dele. Nada mudou.")
    pq = _blocos(E, pid, n['blocos'], _paga(E, pid, k, n), f"{_nm(E, pid)} encosta {it['nome']} no ouvido", 'habilidade'); hs = it.get('historia') or []
    diz = {'efeitos escondidos': (f"há nela {it['efeitos_livres']} {_s(it['efeitos_livres'], 'efeito que ninguém escolheu', 'efeitos que ninguém escolheu')}" if it.get('efeitos_livres') else 'não esconde efeito'),
           'maldição': f"está MALDITA: {it['maldita'].get('nome', 'uma praga')} ({it['maldita'].get('tipo', '?')})" if it.get('maldita') else 'não tem maldição',
           'dono': f"quem a fez: {_nm(E, it['feito_por']) if it.get('feito_por') in E['gente'] else 'mão que o mundo esqueceu'}; as mãos por onde passou: {' · '.join(hs[-4:]) or 'só o silêncio'}"}
    return f"{it['nome']} conta: " + '; '.join(diz[y] for y in n['le'].split(', ') if y in diz) + '.\n' + _verdades(E, pid, 'o Ferro Me Contou', n['verdades'], f"{it['nome']} (quem morreu nela, de onde veio)") + f"\nE o ferro pergunta de volta: um sonho ruim (+{n['sono']} de sono)" + _parou(pq)


def ouvido(E, pid, reg, ef):
    """(oficio.forjar) a obra que abre leva os dados que ele já ouviu: caem na MATÉRIA (e no PROCESSO) dela, e não rolam de novo"""
    m = _u(_p(E, pid), 'ferro')
    if m and m.get('dados'): reg['ouvido'] = m['dados']; ef.append(_poe(pid, 'ferro', None))


def ouvidos(o, partes):
    """(oficio, ao fechar) as partes com o dado que já caiu"""
    return [dict(x, caiu=o['ouvido'][i]) if i < len(o.get('ouvido') or []) else x for i, x in enumerate(partes)] if o.get('ouvido') else partes


# ==================== AS RARAS PARA CIMA: A MANHA ====================
def _na_descida(E, pid, sala=None):
    """a descida aberta, a sala onde ele está, e (se pedida) a vizinha: (masmorra, d, sid)"""
    import masmorra, estado
    p, d = masmorra._minha(E, pid, fases=('anda',)); estado.sem_luta(E); sid = d['sala']
    if sala is not None and sala not in masmorra._viz(E, sid): sys.exit(f'"{sala}" não é uma sala vizinha. Nada mudou.')
    return masmorra, d, sid


def _lanca(E, pid, m, d, lances, texto, ef):
    """o ato que custa lances na descida: um evento, e o bloco que fecha"""
    L = []; d['lances'] = d.get('lances', 0) + lances; m._marca(E, pid, d, texto, mais=ef); R = m._fecha_blocos(E, pid, L)
    return ('\n' + '\n'.join(map(str, L)) if L else '') + ('\n' + R['texto'] if isinstance(R, dict) and R.get('texto') else '')


def _conta_sala(E, m, sala):
    """quantos há, e de que tamanho é o maior"""
    n = m.bichos_de(E, sala); ch = m._chefe_vivo(E, sala); dr = m._dragao(E, sala); tot = sum(n.values()) + bool(ch) + bool(dr); import estado
    tam = [(estado.especie(e) or {}).get('tamanho') or 'médio' for e in n] + (['enorme'] if dr else []); ordem = ('pequeno', 'médio', 'grande', 'enorme')
    return 'ninguém' if not tot else f"{tot} lá dentro, {'o maior é' if tot > 1 else 'e é'} {max(tam or ['médio'], key=lambda t: ordem.index(t) if t in ordem else 1)}"


def _guarda_sala(E, m, sala):
    l = E['lugares'][sala]; g = l.get('guardado'); t = m._tesouro(E, sala); return (f"guarda {g['nome']}" if isinstance(g, dict) and not g.get('aberto') else 'não guarda baú nem cofre') + (f"; há {t}" if t else '')


@unica.faz('pedra_conta')
def _pedra_conta(E, pid, k, n, sala=None, **x):
    """`masmorra.py escutar SALA pedra`: quantos há ao lado e de que tamanho; na Firmada, se há armadilha; na Plena, o que a sala guarda. Sem dado: a pedra não mente"""
    m, d, sid = _na_descida(E, pid, sala); L = [_conta_sala(E, m, sala)]
    if 'armadilha' in n['le'] or 'guarda' in n['le']: L.append('há armadilha armada' if any(a.get('feita') is None for a in E['lugares'][sala].get('armadilhas') or []) else 'não há armadilha')
    if 'guarda' in n['le']: L.append(_guarda_sala(E, m, sala))
    return f"A pedra conta: {'; '.join(L)}." + _lanca(E, pid, m, d, n['lances'], f"{_nm(E, pid)} encosta a testa na parede", _paga(E, pid, k, n))


@unica.faz('luva_sem_mao')
def _luva(E, pid, k, n, que=None, qual=None, **x):
    """`manha.py luva SALA|guardado|armadilha [N]`: a luva gira a chave ou puxa o fio, da outra ponta da sala: a armadilha que pega um só fecha os dentes nela"""
    import masmorra
    if not que: sys.exit('a luva faz o quê? `manha.py luva SALA|guardado|armadilha`. Nada mudou.')
    if que == 'armadilha': m, d, sid = masmorra, None, None; masmorra._minha(E, pid, fases=('anda', 'armadilha')); masmorra._escolhe_arm(E, pid, masmorra.descida(_p(E, pid)), qual)
    else: m, d, sid = _na_descida(E, pid, None if que == 'guardado' else que)
    if que not in ('armadilha', 'guardado'):
        pt = m.porta(E, sid, que)
        if not pt or pt.get('estado') not in ('trancada', 'fechada'): sys.exit('a luva abre a porta trancada ou fechada; esta não é. Nada mudou.')
    pago = _paga(E, pid, k, n)
    with _modo(MANHA, gazua=n['soma'], desarmar=n['soma'], perigo='luva' if n['perigo_na_luva'] else None):
        if que == 'armadilha': import estado; estado.aplica(E, 'habilidade', pago, onde=estado.onde(E, pid), quem=[pid], texto=f"{_nm(E, pid)} põe a luva a andar"); R = m.desarmar(E, pid, qual)
        else: JUNTA.extend(pago); R = m.abrir(E, pid, que, 'grampo' if que != 'guardado' and pt['estado'] == 'trancada' or que == 'guardado' and E['lugares'][sid]['guardado'].get('fechadura') is not None else 'mão')
    return f"A luva anda sozinha (+{n['soma']}).\n" + R['texto']


def perigo(E, pid, a, pega, linhas):
    """(masmorra._dispara) quem a armadilha pega: a que pega um só fecha os dentes na luva"""
    if MANHA.get('perigo') != 'luva' or not pega: return pega
    linhas.append('Os dentes fecham na luva: não há mão dentro.'); return []


@unica.faz('chave_um_dente')
def _chave(E, pid, k, n, sala=None, **x):
    """`manha.py chave SALA`: lima, diante da fechadura, a chave de um dente só; `masmorra.py abrir SALA dente` a usa"""
    m, d, sid = _na_descida(E, pid, sala); pt = m.porta(E, sid, sala); p = _p(E, pid); cs = _u(p, 'dente') or {}; pk = m._pk(sid, sala)
    if not pt or pt.get('estado') != 'trancada': sys.exit('não há fechadura trancada nessa porta. Nada mudou.')
    if pk in cs or n.get('serve_casa_toda') and any(v['casa'] == d['masmorra'] and v['toda'] for v in cs.values()): sys.exit('ele já tem a chave desta: `masmorra.py abrir SALA dente`. Nada mudou.')
    ef = unica.gasta(E, pid, k, alvo=pk) + [_poe(pid, 'dente', dict(list(cs.items())[-5:] + [(pk, dict(casa=d['masmorra'], abre=n['abre'], toda=bool(n.get('serve_casa_toda')), quieta=n['silenciosa']))]))]
    return f"A chave de um dente está pronta: `masmorra.py abrir {sala} dente` (+{n['abre']}, sem barulho e sem risco)" + (', e tenta qualquer porta desta casa.' if n.get('serve_casa_toda') else '.') + _lanca(E, pid, m, d, 12 if n.get('blocos') else 1, f"{_nm(E, pid)} lima uma chave", ef)


def abre_dente(E, pid, sala=None, **x):
    """`masmorra.py abrir SALA dente`"""
    m, d, sid = _na_descida(E, pid, sala); cs = _u(_p(E, pid), 'dente') or {}; pk = m._pk(sid, sala)
    v = cs.get(pk) or next((v for v in cs.values() if v['casa'] == d['masmorra'] and v['toda']), None) or sys.exit('ele não tem a chave desta porta: `manha.py chave SALA`. Nada mudou.')
    with _modo(MANHA, gazua=v['abre']): return m.abrir(E, pid, sala, 'grampo')['texto']


@unica.faz('porta_esquecida')
def _esquece(E, pid, k, n, sala=None, **x):
    """`manha.py esquece SALA`: a porta esquece que foi trancada; na Plena, a emperrada e a barrada também"""
    m, d, sid = _na_descida(E, pid, sala); pt = m.porta(E, sid, sala)
    if not pt or pt.get('estado') not in (('trancada', 'emperrada') if n.get('vale_na_barra') else ('trancada',)): sys.exit('esta porta não está trancada' + ('' if n.get('vale_na_barra') else ' (a emperrada e a barrada, só na Plena)') + '. Nada mudou.')
    JUNTA.extend(_paga(E, pid, k, n))
    with _modo(MANHA, gazua=n['abre'], barra=n.get('vale_na_barra')): R = m.abrir(E, pid, sala, 'grampo')
    return R['texto'] + ('\nNão range, e não guarda marca.' if n['sem_marca'] else '')


@unica.faz('cegar_a_runa')
def _cega(E, pid, k, n, qual=None, **x):
    """`manha.py cega [N]`: o polegar no olho da runa: a armadilha de runa achada (do chão, da porta, do baú) não vê ninguém passar por uns blocos"""
    import masmorra as m, estado, teste
    p, d = m._minha(E, pid, fases=('anda', 'armadilha')); estado.sem_luta(E); sid, i, a = m._escolhe_arm(E, pid, d, qual)
    if a['tipo'] != 'runa': sys.exit('só a runa tem olho: esta armadilha é de ferro. Nada mudou.')
    if a['cat'] > n['grau_max']: sys.exit(f"esta runa é de grau {a['cat']}: a mão dele cega até o {n['grau_max']}. Nada mudou.")
    if _u(p, 'cega'): sys.exit('já há uma runa sob o dedo. Nada mudou.')
    import manha as mh
    with _modo(MANHA, desarmar=n['soma']): r = mh.testa(E, pid, 'desarmar', cat=a['cat'], o_que='cobrir o olho da runa')
    n2 = dict(n, mana_custa=n['mana_custa'] * n['dura_blocos']); ef = _paga(E, pid, k, n2) + list(r.get('efeitos') or []); arms = json.loads(json.dumps(E['lugares'][sid]['armadilhas']))
    if r['passou']: arms[i]['feita'] = 'desarmada'; ef += [['lugar', sid, 'armadilhas', 'poe', arms], _poe(pid, 'cega', dict(sala=sid, i=i, ate=_agora(E) + n['dura_blocos']))]
    d['lances'] = d.get('lances', 0) + 1; m._marca(E, pid, d, f"{_nm(E, pid)} cobre o olho da runa" if r['passou'] else f"{_nm(E, pid)} tenta cobrir o olho da runa", mais=ef); L = [teste.diz(E, r)]
    if r['passou']: L.append(f"A runa não vê ninguém passar por {n['dura_blocos']} {_s(n['dura_blocos'], 'bloco', 'blocos')}" + (', e nem saberá que piscou.' if n['sem_marca'] else '.'))
    elif r.get('falhou_feio'): m._dispara(E, pid, sid, i, [pid], L, 'no dedo de quem a cobria')
    else: L.append('A runa segue de olho aberto.')
    return m._resolve(E, pid, L)['texto'] if _p(E, pid)['estado'] == 'vivo' else '\n'.join(L)


@porta_(BLOCO)
def _b_cega(E, pid, p, esforco, dorme):
    """o dedo sai: a runa volta a ver"""
    m = _u(p, 'cega')
    if not m or _agora(E) < m['ate'] - 1: return []
    arms = json.loads(json.dumps((E['lugares'].get(m['sala']) or {}).get('armadilhas') or []))
    if m['i'] < len(arms) and arms[m['i']].get('feita') == 'desarmada': arms[m['i']]['feita'] = None; return [['lugar', m['sala'], 'armadilhas', 'poe', arms], _poe(pid, 'cega', None)] + unica.solta(E, pid, 'cegar_a_runa')
    return [_poe(pid, 'cega', None)] + unica.solta(E, pid, 'cegar_a_runa')


@unica.faz('sombra_alugada')
def _sombra(E, pid, k, n, sala=None, sala2=None, **x):
    """`manha.py sombra LUGAR|SALA [SALA2]` (a sala, na masmorra): a sombra vai, conta quantos são e o que guardam; ele anda sem ela até o sol nascer"""
    import estado, masmorra
    p = _p(E, pid); ef = _paga(E, pid, k, n) + [_poe(pid, 'sem_sombra', dict(ate=(_dia(E)) * M.BLOCOS_DIA + 1, opiniao=n['opiniao_se_percebe']))]; d = masmorra.descida(p)
    if d and not masmorra.vai_com(p):
        m, d, sid = _na_descida(E, pid); S = [q for q in (sala, sala2) if q][:n['salas']]
        if not S or any(q not in E['lugares'] or masmorra._mid(E, q) != d['masmorra'] for q in S): sys.exit('a sombra vai a uma sala desta masmorra. Nada mudou.')
        perto = set(m._viz(E, sid)) | {z for y in m._viz(E, sid) for z in m._viz(E, y)}
        if any(q not in perto for q in S): sys.exit('ela vai por baixo de duas portas, não mais. Nada mudou.')
        t = ' '.join(f"{_nm_l(E, q)}: {_conta_sala(E, m, q)}; {_guarda_sala(E, m, q)}." for q in S); return f"A sombra volta e conta. {t}" + _lanca(E, pid, m, d, 1, f"{p['nome']} manda a sombra por baixo da porta", ef)
    if not sala: sys.exit('a que lugar ela vai? Nada mudou.')
    estado.aplica(E, 'habilidade', ef, onde=estado.onde(E, pid), quem=[pid], texto=f"{p['nome']} manda a sombra a {_nm_l(E, sala)}")
    return f"A sombra vai e volta. {_verdades(E, pid, 'a Sombra Alugada', n['perguntas'], f'{_nm_l(E, sala)}: quantos são, o que guardam')} Até o sol nascer ele anda sem ela, e quem repara estranha ({n['opiniao_se_percebe']} na fala).".replace('(-', '(−')


@unica.faz('copo_batizado')
def _copo(E, pid, k, n, alvo=None, **x):
    """`manha.py copo ALVO`: a gota no copo do outro: o teste contra a Percepção dele; percebeu, a opinião despenca"""
    import estado, teste
    b = _gente(E, pid, alvo); r = _tenta(E, pid, f"pôr a gota no copo de {b['nome']}", _atr(E, 'Astúcia', 'Agilidade'), 20, alvo, 'Percepção', mais=n['soma']); ef = _paga(E, pid, k, n, materia=x.get('materia'))
    ef += _lembra(E, alvo, pid, 'pôs coisa no meu copo', n['opiniao_se_percebe']) if not r['passou'] else []
    estado.aplica(E, 'fala', ef, onde=estado.onde(E, pid), quem=[pid, alvo], texto=f"{_nm(E, pid)} bebe com {b['nome']}")
    return teste.diz(E, r) + '\n' + (_verdades(E, pid, 'o Copo Batizado', n['verdades'], b['nome']) if r['passou'] else f"{b['nome']} cheira o copo e o vira no chão ({n['opiniao_se_percebe']}). Não bebe mais com ele.".replace('(-', '(−'))


@unica.faz('sola_virada')
def _sola(E, pid, k, n, com=None, culpa=None, **x):
    """`manha.py sola [com=QUEM,...] [culpa=QUEM]`: o rastro conta a história ao contrário: quem o segue vai para onde ele veio"""
    ids = _ids(E, pid, com, n['pessoas']) if com else [pid]
    if culpa and not n.get('culpa_outro'): sys.exit('levar o rastro à porta de outro é da Plena. Nada mudou.')
    if culpa and culpa not in E['gente']: sys.exit(f'não há a pessoa "{culpa}". Nada mudou.')
    ef = _paga(E, pid, k, n) + [_poe(q, 'sola', dict(ate_dia=_dia(E) + n['dias'], n=-n['rastro_de_quem_segue'], culpa=culpa)) for q in ids]
    pq = _blocos(E, pid, n['blocos'], ef, f"{_nm(E, pid)} vira a sola das botas", 'habilidade', com=[q for q in ids if q != pid])
    if culpa: _mestre(E, f"quem seguir o rastro de {_nm(E, pid)} até o Dia {_dia(E) + n['dias']} chega à porta de {_nm(E, culpa)}.")
    return f"As solas de {', '.join(_nm(E, q) for q in ids)} contam a história ao contrário por {n['dias']} dias: quem segue o rastro tem {n['rastro_de_quem_segue']}, na fuga da estrada e na do ermo".replace('tem -', 'tem −') + (f"; e acaba na porta de {_nm(E, culpa)}" if culpa else '') + _parou(pq)


def foge(E, pid):
    """(viagem.fugir, caca.fugir) o que a sola virada tira do número de quem vem atrás"""
    m = _u(_p(E, pid), 'sola'); imp = __import__('improviso').na_fuga(E, pid)      # (a equipe, céu) o improviso preparado para a fuga (e o retrochoque)
    return (m['n'] if m and _dia(E) <= m['ate_dia'] else 0) + imp


@unica.faz('cova_de_lobo')
def _cova(E, pid, k, n, blocos=1, **x):
    """`viagem.py acampa N cova`: cava antes de dormir: quem vem de noite chega pelo chão; e às vezes há carne na cova de manhã"""
    import viagem, estado
    v = viagem.minha(E, pid); b = int(blocos) if str(blocos).isdigit() else 1; lid = v['estrada']; noite = _agora(E)
    carne = _chance_de(E, f"cova|{pid}|{noite}", n['chance'])
    pq = _blocos(E, pid, n['blocos'], _paga(E, pid, k, n), f"{_nm(E, pid)} cava e cobre de galho", 'habilidade', 'pesado')
    if pq: return f"PAROU: {pq}."
    t = _acampa(E, pid, b, [], no_encontro=lambda enc: dict(enc, cova=dict(n=n['presos'], turnos=n['turnos'], cd=n['cd'], teste=n['teste'])))
    if 'Dormiram' in t and carne:
        _ap(E, pid, [['pessoa', pid, 'carga.comida', 'soma', 3]], f"havia {n['chance_de'].split()[1]} na cova"); t += ' E há carne na cova: 3 de comida.'
    return t


def _chance_de(E, chave, c): import estado; return estado.sorte(E, chave).random() < c


@unica.faz('virar_moita')
def _moita(E, pid, k, n, como=None, com=None, **x):
    """`manha.py moita`: na estrada, diante do que ele viu primeiro: some no mato e o deixa passar; `manha.py moita bate` (da Firmada): a moita bate primeiro"""
    import viagem, estado, teste, manha as mh
    v = viagem.minha(E, pid); enc = v.get('encontro') or {}; todos = viagem._todos(E, pid, v)
    if v['fase'] != 'encontro': sys.exit('ninguém vem pela trilha. Nada mudou.')
    if enc.get('viu') == 'eles': sys.exit('eles o viram primeiro: não há moita que sirva. Nada mudou.')
    if len(todos) > n['pessoas']: sys.exit(f"o mato esconde até {n['pessoas']}, e são {len(todos)}. Nada mudou.")
    if como == 'bate' and not n.get('surpresa'): sys.exit('a moita que bate é da Firmada em diante. Nada mudou.')
    per = 55 if enc['tipo'] == 'bando' else (estado.especie(enc['especie'])['atributos']['Percepção']); r = mh.testa(E, pid, 'escondido', contra=T.cd(20) + T.passivo(per) // 2, o_que='virar moita', mais=n['escondido']); pago = _paga(E, pid, k, n) + list(r.get('efeitos') or [])
    e_ = {} if enc['tipo'] == 'bando' else estado.especie(enc['especie']); quem = f"{enc['n']} salteadores" if not e_ else f"{enc['n']} {e_['nome'] if enc['n'] == 1 else e_.get('plural') or e_['nome'] + 's'}"; L = [teste.diz(E, r)]
    if not r['passou']:
        viagem._marca(E, pid, dict(v, encontro=dict(enc, viu='eles')), f"{_nm(E, pid)} tenta sumir no mato, e é visto", mais=pago); return '\n'.join(L) + '\nUm galho estala: viram vocês.\n' + viagem.le(E, pid)
    if como == 'bate':
        viagem._marca(E, pid, dict(v, encontro=dict(enc, viu='nós')), f"{_nm(E, pid)} vira moita e espera", mais=pago); return '\n'.join(L) + '\nA moita bate primeiro.\n' + viagem.atacar(E, pid, 'perto')
    _blocos_leva = [y for y in pago]; v2 = dict(v, fase='anda', encontro=None); viagem._marca(E, pid, v2, f"{_nm(E, pid)} vira moita, e {quem} {'passa' if enc['n'] == 1 else 'passam'} ao largo", mais=_blocos_leva)
    pq = _blocos(E, pid, n['blocos'], [], f"{_nm(E, pid)} espera parado no mato", 'esperar', 'nada', com=[q for q in todos if q != pid])
    return '\n'.join(L) + f"\n{quem[:1].upper() + quem[1:]} {'passa' if enc['n'] == 1 else 'passam'} ao largo ({'de armas na mão, à espreita de quem viaja' if enc['tipo'] == 'bando' else 'atrás de comida'}), e ele os contou todos" + _parou(pq) + ' `viagem.py segue` continua.'


@unica.faz('sono_no_pano')
def _pano(E, pid, k, n, alvo=None, **x):
    """`manha.py pano ALVO`: quem não o viu chegar, ou confia nele, dorme sem saber que dormiu; na masmorra, `pano bando` tira um dos que não viram o grupo"""
    import estado, teste, masmorra, manha as mh
    p = _p(E, pid); d = masmorra.descida(p)
    if alvo == 'bando':
        m = masmorra; p, d = m._minha(E, pid, fases=('encontro',)); enc = d['encontro']
        if enc.get('viu') != 'grupo': sys.exit('eles já viram o grupo. Nada mudou.')
        if sum((enc.get('n') or {}).values()) < 1 or enc.get('dragao'): sys.exit('não há aí quem o pano pegue. Nada mudou.')
        per = max(estado.especie(e)['atributos']['Percepção'] for e in enc['n']); r = mh.testa(E, pid, 'escondido', contra=T.cd(20) + T.passivo(per) // 2, o_que='chegar por trás com o pano', mais=n['soma']); ef = _paga(E, pid, k, n) + list(r.get('efeitos') or [])
        if r['passou']: ef.append(_poe(pid, 'pano', dict(lugar=d['sala'], ate=_agora(E) + n['dura_blocos'])))
        else: d['encontro'] = dict(enc, viu='eles')
        m._marca(E, pid, d, f"{_nm(E, pid)} põe um deles a dormir" if r['passou'] else f"{_nm(E, pid)} chega com o pano, e o homem grita", mais=ef)
        return teste.diz(E, r) + ('\nUm deles dorme: na luta desta sala, acorda só com pancada.' if r['passou'] else '\nO homem acorda gritando: eles viram vocês.')
    b = _gente(E, pid, alvo); confia = _op(E, alvo, pid) >= 1
    r = mh.testa(E, pid, 'escondido', contra=T.cd(20) + T.passivo(b['atributos']['Vigor' if confia else 'Percepção']) // 2, o_que=f"o pano em {b['nome']}", mais=n['soma']); ef = _paga(E, pid, k, n) + list(r.get('efeitos') or [])
    if r['passou']: ef += [] if n.get('nao_lembra') else _lembra(E, alvo, pid, 'acordei com gosto de pano na boca, e a última cara foi a dele', -2)
    else: ef += _lembra(E, alvo, pid, 'tentou me pôr um pano na cara', -4) + _noticia(E, estado.onde(E, pid), f"{b['nome']} gritou: {_nm(E, pid)} tentou lhe pôr um pano na cara", 1, ('manha',), quem=pid)
    estado.aplica(E, 'habilidade', ef, onde=estado.onde(E, pid), quem=[pid, alvo], texto=f"{_nm(E, pid)} põe {b['nome']} a dormir" if r['passou'] else f"{b['nome']} acorda gritando")
    if r['passou']: _mestre(E, f"{b['nome']} dorme por {n['dura_blocos']} {_s(n['dura_blocos'], 'bloco', 'blocos')}: não vigia, não ouve, não chama ninguém" + (', e não lembra de rosto nenhum.' if n.get('nao_lembra') else '.'))
    return teste.diz(E, r) + (f"\n{b['nome']} dorme sem saber que dormiu, por {n['dura_blocos']} {_s(n['dura_blocos'], 'bloco', 'blocos')}." if r['passou'] else f"\n{b['nome']} acorda gritando, e lembra.")


@unica.faz('o_clique')
def _clique(E, pid, k, n, a=None, atr=None, contra=None, linhas=None, ef=None, **x):
    """ouviu o clique, parou o pé: rola de novo a fuga, com a soma. O preço vai no evento da armadilha. True: escapou"""
    import teste
    if a is None: sys.exit('o Clique responde sozinho: a armadilha que dispara nele rola a fuga de novo. Nada mudou.')
    r = teste.rola(E, f"o Clique: segurar o fio ({n['rola_de_novo']} vez de novo)", atr, contra, mais=n['soma'], quem=pid); linhas.append(teste.diz(E, r)); ef += _paga(E, pid, k, n)
    if r['passou'] and n['guarda_armadilha'] and a['tipo'] in ('dardo', 'lâmina', 'pedra', 'runa'): ef.append(_poe(pid, 'arma_guardada', dict(tipo=a['tipo'], cat=a['cat'], dia=_dia(E)))); linhas.append('Ele segura o fio e a leva armada: sai no primeiro inimigo da próxima luta.')
    return r['passou']


@porta_(ARMADILHA)
def _a_clique(E, pid, a, atr, contra, linhas, ef):
    h = unica.tem(_p(E, pid), 'o_clique', E)
    return bool(h and not unica.pode(E, pid, 'o_clique') and _clique(E, pid, 'o_clique', h[2], a, atr, contra, linhas, ef))


# ==================== O REMATE DO TRIO, FORA DA LUTA ====================
# A cruzada de três mães usa a única do par, um degrau acima; se a única PEGOU (nenhum dado dele falhou naquele ato), o caminho que sobrou dá o remate. Quem chama é o unica.usa, num evento só dele, logo
# depois do ato. O que fica para o resto do dia mora na marca u_rem {caminho: {dia, ...}}; o que o paga já foi pago pela única.
def _rem(E, p, w): m = (_u(p, 'rem') or {}).get(w); return m if m and m.get('dia') == _dia(E) else {}
def _rem_poe(E, pid, w, **k): m = {q: v for q, v in (_u(_p(E, pid), 'rem') or {}).items() if q != w and (v.get('dia') == _dia(E) or v.get('fica'))}; return _poe(pid, 'rem', dict(m, **{w: dict(dia=_dia(E), **k)}))
def antes(E, pid, chave=None):
    """(unica.usa) a carga e os dados de antes do ato; e, no trio com o pacto, quanto do preço o PV vai cobrir (o que faltar de Mana ou de matéria)"""
    a = dict(n=len((E.get('turno') or {}).get('dados') or []), carga=dict(_p(E, pid).get('carga') or {})); x = chave and unica._numeros_de(E, pid, chave, {})
    if x and not isinstance(x, str) and sangue(x[0], x[1]) and unica.preco(E, pid, x[2])[0]: a['sangue'] = -sum(y[4] for y in unica.preco(E, pid, x[2], sangue=sangue(x[0], x[1]))[1] if y[2:4] == ['pv', 'soma'])
    return a


def _grupo_dele(E, pid, x):
    """quem estava com ele no ato: quem a ordem disse, e o grupo da estrada ou da descida"""
    m = _p(E, pid).get('marca') or {}; g = [y for q in ('alvo', 'com', 'ids', 'para') if isinstance(x.get(q), str) for y in x[q].split(',')]
    for q in ('masmorra', 'viagem'): g += list((m.get(q) or {}).get('com') or []) if isinstance(m.get(q), dict) else []
    return [q for q in dict.fromkeys(g + [pid]) if (E['gente'].get(q) or {}).get('estado') == 'vivo']


def remate(E, pid, o, t, a, x=None, solto=False):
    """(unica.usa) o ato pegou? Então o remate do terceiro caminho, e a linha dele na saída"""
    import estado
    r = o.get('remate'); fn = r and unica.FEITAS.get((f"remate:{r['caminho']}", 'fora')); p = _p(E, pid)
    if a.get('sangue'): t += f"\n  E {r['palavra']}: o que faltava do preço saiu do sangue: {a['sangue']} de PV."
    if not fn or p.get('estado') != 'vivo' or estado.luta_aberta(E): return t
    if any(y['quem'] == pid and not y['passou'] for y in ((E.get('turno') or {}).get('dados') or [])[a['n']:]): return t      # a única falhou: não há remate
    g = unica.tem(p, o['chave'], E); n = r['numeros'][unica.GRAUS[g[1]]] if g else None
    if not n: return t
    ef, diz = fn(E, pid, p, n, a, x or {})
    if not ef: return t
    estado.aplica(E, 'habilidade', ef + ([_poe(pid, 'remate_solto', dict(dia=_dia(E)))] if solto else []), onde=estado.onde(E, pid), quem=[pid], texto=f"o remate ({r['palavra']}) de {p['nome']}: {diz}")
    _consertou(E, pid, ef)      # (variedade)
    return t + f"\n  E {r['palavra']}: {diz}."


def remate_solto(E, pid, **x):
    """`classe.py remate`: (a Plena do trio) o remate sem a única, uma vez por dia, por 1 de cansaço"""
    import estado
    o = next((h for h, g, n, nl in unica.de(_p(E, pid), E) if h.get('remate') and n.get('remate_solto') and h['dominio'] != 'luta'), None) or sys.exit('o remate solto é da cruzada de três mães, na Plena, com a única de fora da luta. Nada mudou.')
    if _hoje_de(E, _p(E, pid), 'remate_solto'): sys.exit('o remate solto é um por dia. Nada mudou.')
    if o['remate']['caminho'] == 'pacto': sys.exit('o remate do pacto paga o que falta à única: sozinho, não tem o que pagar. Nada mudou.')
    t = remate(E, pid, o, '', dict(antes(E, pid), solto=True), {}, solto=True)
    if not t: sys.exit('o remate não tem, agora, em que pegar. Nada mudou.')
    estado.aplica(E, 'habilidade', [['pessoa', pid, 'cansaco', 'soma', 1]], onde=estado.onde(E, pid), quem=[pid], texto=f"{_nm(E, pid)} remata sem a única"); return t.strip() + ' (1 de cansaço)'


@unica.faz('remate:fio', onde='fora')
def _r_fio(E, pid, p, n, a, x):
    """corta certo: parte da matéria gasta no ato volta; a fração fica na conta até dar uma inteira"""
    c = p.get('carga') or {}; m = (_u(p, 'rem') or {}).get('fio') or {}; fr = dict(m.get('fr') or {}); ef = []; diz = []
    for b, q in a['carga'].items():
        g = q - c.get(b, 0)
        if g > 0 and M.le_materia(b)[1] is not None:
            fr[b] = round(fr.get(b, 0) + g * n['materia_volta'], 3)
            if fr[b] >= 1: ef.append(['pessoa', pid, 'carga.' + b, 'soma', int(fr[b])]); diz.append(f"volta {int(fr[b])} de {b.split(':')[0]}"); fr[b] = round(fr[b] - int(fr[b]), 3)
    return (ef + [_rem_poe(E, pid, 'fio', fr=fr, fica=True)] if fr and fr != (m.get('fr') or {}) or ef else []), ', '.join(diz) or 'o que sobrou do corte fica guardado para a próxima'


@unica.faz('remate:haste', onde='fora')
def _r_haste(E, pid, p, n, a, x): return [_rem_poe(E, pid, 'haste', v=n['encontro'])], f"vai à frente: {_pct(-n['encontro'])} menos encontro hoje"
def acaso(E, pid, c): return max(0, c * (1 + (_rem(E, _p(E, pid), 'haste').get('v') or 0)))      # (viagem, caca) a chance do acaso


@unica.faz('remate:peso', onde='fora')
def _r_peso(E, pid, p, n, a, x): v = min(p['corpo'].get('cansaco', 0), -n['cansaco']); return ([['pessoa', pid, 'cansaco', 'soma', -v]] if v > 0 else []), f'carrega o que os outros não querem: −{v} de cansaço'


@unica.faz('remate:tiro', onde='fora')
def _r_tiro(E, pid, p, n, a, x): return [_rem_poe(E, pid, 'tiro', v=n['soma'])], f"o olho mediu: +{n['soma']} em achar e em notar, hoje"


@unica.faz('remate:forja', onde='fora')
def _r_forja(E, pid, p, n, a, x):
    """uma peça do grupo recobra durabilidade: a mais gasta"""
    g = _grupo_dele(E, pid, x); L = [(i, it) for i, it in E['itens']['itens'].items() if it.get('dono') in g and isinstance(it.get('dur'), list) and 0 < it['dur'][0] < it['dur'][1]]
    if L and __import__('ganchos').ha('obra.recusa'): L = [(i, it) for i, it in L if not __import__('oficio').recusa_solta(E, pid, it, min(n['durabilidade'], it['dur'][1] - it['dur'][0]))]      # (variedade)
    if not L or _rem(E, p, 'forja'): return [], ''
    i, it = min(L, key=lambda y: y[1]['dur'][0] / y[1]['dur'][1]); v = min(n['durabilidade'], __import__('oficio').falta_solta(E, it)); return [['item', i, 'dur', 'soma', v], _rem_poe(E, pid, 'forja')], f"{it['nome']} recobra {v} de durabilidade" + _para_ai(E, pid, i, v, n['durabilidade'])      # (variedade) falta_solta, _para_ai


@unica.faz('remate:couro', onde='fora')
def _r_couro(E, pid, p, n, a, x): return [_rem_poe(E, pid, 'couro', v=n['cansaco'], fica=True)], f"a próxima noite no chão tira {-n['cansaco']} a mais de cansaço"


@unica.faz('remate:caça', onde='fora')
def _r_caca(E, pid, p, n, a, x): return [_rem_poe(E, pid, 'caça', v=n['rastro'])], f"fica com o cheiro: +{n['rastro']} no rastro de hoje"


@unica.faz('remate:coleta', onde='fora')
def _r_coleta(E, pid, p, n, a, x):
    """acha uma erva ou madeira Comum onde estiver, uma vez por dia"""
    if _rem(E, p, 'coleta'): return [], ''
    import estado; b = estado.sorte(E, f"remate|{pid}|{_dia(E)}").choice(['erva:0', 'madeira:0']); return [['pessoa', pid, 'carga.' + b, 'soma', n['coleta_mais']], _rem_poe(E, pid, 'coleta')], f"acha {n['coleta_mais']} de {b.split(':')[0]} Comum"


@unica.faz('remate:comércio', onde='fora')
def _r_comercio(E, pid, p, n, a, x): return [_rem_poe(E, pid, 'comércio', v=n['preco'])], f"hoje vende e compra {_virg(100 * n['preco'])} pontos melhor"


@unica.faz('remate:cura', onde='fora')
def _r_cura(E, pid, p, n, a, x):
    """quem esteve com ele ganha repouso numa ferida, uma vez por dia"""
    if _rem(E, p, 'cura'): return [], ''
    qs = [q for q in _grupo_dele(E, pid, x) if _p(E, q).get('feridas')]; return ([['ferida', q, 'repousa', n['repouso_dias'], 0] for q in qs] + [_rem_poe(E, pid, 'cura')] if qs else []), f"{', '.join(_nm(E, q) for q in qs)}: {_virg(n['repouso_dias'])} de dia de repouso"


@unica.faz('remate:alquimia', onde='fora')
def _r_alquimia(E, pid, p, n, a, x):
    """aproveita o resto: uma dose Comum a cada tantos usos"""
    k = ((_u(p, 'rem') or {}).get('alquimia') or {}).get('k', 0) + 1
    if k < n['a_cada_usos']: return [_rem_poe(E, pid, 'alquimia', k=k, fica=True)], f"guarda o resto ({k} de {n['a_cada_usos']} para uma dose)"
    return [['pessoa', pid, 'carga.cura:0', 'soma', n['doses_mais']], _rem_poe(E, pid, 'alquimia', k=0, fica=True)], f"do resto sai {n['doses_mais']} dose de cura Comum"


@unica.faz('remate:encanto', onde='fora')
def _r_encanto(E, pid, p, n, a, x): return [_rem_poe(E, pid, 'encanto', v=n['soma'])], f"a letra lembra: a gravação de hoje pede {n['soma']} a menos"


@unica.faz('remate:manha', onde='fora')
def _r_manha(E, pid, p, n, a, x): return [_rem_poe(E, pid, 'manha', v=n['escondido'], b=_agora(E))], f"ninguém o viu fazer: escondido +{n['escondido']} até o fim do bloco"


@unica.faz('remate:arcano', onde='fora')
def _r_arcano(E, pid, p, n, a, x):
    import estado
    if _rem(E, p, 'arcano'): return [], ''
    v = min(n['mana'], int(estado.mana_max(p) - estado.mana(p))); return ([['pessoa', pid, 'mana', 'soma', v], _rem_poe(E, pid, 'arcano')] if v > 0 else []), f'{v} de Mana volta'


@unica.faz('remate:fé', onde='fora')
def _r_fe(E, pid, p, n, a, x):
    """quem viu guarda: 1 vez por semana"""
    m = (_u(p, 'rem') or {}).get('fé') or {}; import estado
    if _dia(E) - m.get('dia', -99) < 7: return [], ''
    qs = ([q for q in _grupo_dele(E, pid, x) if q != pid] or _moradores(E, estado.onde(E, pid), (pid,)))[:n['pessoas']]
    return ([y for q in qs for y in _lembra(E, q, pid, 'eu o vi trabalhar, e guardei', n['opiniao'])] + [_rem_poe(E, pid, 'fé', fica=True)] if qs else []), f"quem viu guarda: {', '.join(_nm(E, q) for q in qs)} (+{n['opiniao']})"


@unica.faz('remate:verde', onde='fora')
def _r_verde(E, pid, p, n, a, x): return [_rem_poe(E, pid, 'verde', v=n['repouso_dias'], fica=True)], 'no ermo, a próxima noite ajuda uma ferida leve dele'


@unica.faz('remate:pacto', onde='fora')
def _r_pacto(E, pid, p, n, a, x): return [], f"{n['pv_por_ponto']} {n['pontos']}"      # (o que ele faz é no preço: unica.preco, por `sangue`: o que falta de Mana ou de matéria Comum sai do PV)


def sangue(o, g):
    """(unica.pode, unica.gasta) o trio com o remate do pacto paga em sangue o que faltar: (até quantos pontos, a fração do PV máximo por ponto)"""
    r = o.get('remate') or {}
    if r.get('caminho') != 'pacto': return None
    n = r['numeros'][unica.GRAUS[g]]; return n['pontos'], -n['pv_por_ponto']


@porta_(BLOCO)
def _b_remate(E, pid, p, esforco, dorme):
    """a noite no chão depois do remate do couro; a noite no ermo depois do da raiz"""
    m = _u(p, 'rem') or {}; ef = []
    if not dorme or not (m.get('couro') or m.get('verde')) or not (_marca(p, 'viagem') or _marca(p, 'masmorra') or dorme == 'chao'): return []
    if m.get('couro') and p['corpo'].get('cansaco', 0) > 0: ef.append(['pessoa', pid, 'cansaco', 'soma', max(m['couro']['v'], -p['corpo']['cansaco'])])
    i = next((i for i, f in enumerate(p.get('feridas') or []) if not f.get('grave')), None)
    if m.get('verde') and i is not None: ef.append(['ferida', pid, 'repousa', m['verde']['v'], i])
    fica = {q: v for q, v in m.items() if not (q == 'couro' and ef or q == 'verde' and i is not None)}
    return ef + [_poe(pid, 'rem', fica or None)] if ef else []


# ==================== AS DA GENTE QUE TAMBÉM SÃO DA LUTA (o Mal em Mim, a Costura em Pé, Já Estava Atrás, Bebe do Meu) ====================
# O que elas gastam da carga na luta (o remédio, a água benta) entra contado quando a luta abre (f['uni_leva']) e sai da carga na volta (f['uni_usei']).
LEVA_NA_LUTA = {'mal_em_mim': 'água benta', 'costura_em_pe': 'remédio'}


def _leva_da_luta(f, p):
    q = {b: int((p.get('carga') or {}).get(b, 0)) for k, b in LEVA_NA_LUTA.items() if k in (f.get('unicas') or {})}
    if q: f['uni_leva'] = q


def _tem_na_luta(f, b): return (f.get('uni_leva') or {}).get(b, 0) - (f.get('uni_usei') or {}).get(b, 0) > 0
def _usa_na_luta(f, b, q=1): u = f.setdefault('uni_usei', {}); u[b] = u.get(b, 0) + q


def _males(e):
    """o que está nele e a mão puxa, do pior ao menor: [(o que é, quanto)]"""
    est = e.get('est') or {}; L_ = []
    if e.get('veneno'): L_.append(('veneno', e['veneno'][0] * e['veneno'][1]))
    fs = [y for y in [e.get('sangra')] + list(e.get('filetes') or []) if y]
    if fs: L_.append(('filete', max(y[0] * y[1] for y in fs)))
    if e.get('abalado') or e.get('acuado'): L_.append(('medo', 0.04 * e['pvmax']))
    if est.get('olhado'): L_.append(('olhado', 0.03 * e['pvmax']))
    return sorted(L_, key=lambda y: -y[1])


@unica.faz('mal_em_mim', onde='luta')
def _mal_na_luta(S, f, k, n, quando, alvo=None, **x):
    """`fazer mal em ALIADO`: puxa para si o pior mal do outro (o veneno, o filete que sangra ou queima, o medo, o olhado) e fica com a parte dele; o que já é dele, a água benta leva inteiro"""
    import luta as L
    if quando != 'ordem': return None
    e = alvo or next((o for o in sorted(L.de_pe(S, f['lado']), key=lambda o: -(_males(o) or [('', 0)])[0][1]) if _males(o) and L.dist(o, f) <= n['casas'] and o is not f), None); m_ = _males(e) if e else []; si = e is f
    m = 'ninguém dos seus, ao alcance da mão, tem mal que se puxe' if not e or e['lado'] != f['lado'] else f"{e['nome']} não está de pé" if e['estado'] != 'pe' else f"{e['nome']} está longe da mão dele" if L.dist(f, e) > n['casas'] else f"{e['nome']} não tem mal que se puxe" if not m_ else 'o mal que já é dele só passa para a água benta, e não há nenhuma na carga' if si and not _tem_na_luta(f, 'água benta') else unica.luta_pode(S, f, k, n)
    if m: L.diz(S, f"  {f['nome']}, o Mal em Mim: {m}"); return None
    unica.luta_gasta(S, f, k, n); q = m_[0][0]; v = n['divide']; fica = ''
    if q == 'veneno':
        a, c = e['veneno'], e.get('veneno_cat', 0); e['veneno'] = None
        if not si: b = f.get('veneno') or [0, 0]; t = max(1, round(a[0] * v)); f['veneno'] = [max(b[0], t), max(b[1], a[1])]; f['veneno_cat'] = max(f.get('veneno_cat', 0), c); fica = f'{t} por {a[1]} rodadas'
    elif q == 'filete':
        fs = [y for y in [e.get('sangra')] + list(e.get('filetes') or []) if y]; a = max(fs, key=lambda y: y[0] * y[1]); fogo = len(a) > 2 and a[2] == 'fogo' or a is e.get('sangra') and e.get('queimando')
        if a is e.get('sangra'): e['sangra'] = None; e.pop('queimando', None)
        else: e['filetes'].remove(a)
        if not si: t = max(1, round(a[0] * v)); L._filete(S, f, t, a[1], 'fogo' if fogo else 'puxou'); fica = f'{t} por {a[1]} rodadas'
        q = 'fogo' if fogo else 'sangue'
    elif q == 'medo':
        e['abalado'] = False; e['acuado'] = False
        if not si:                                                             # o medo não se parte: fica com ele, ou não, pela parte que é dele
            d = L.D.d(100); f['abalado'] = f['abalado'] or d <= 100 * v; fica = 'ele fraqueja' if d <= 100 * v else 'ele o engole'
    else:
        r = e['est'].pop('olhado')
        if not si: f.setdefault('est', {})['olhado'] = max(f['est'].get('olhado') or 0, r); fica = 'inteiro: o olhado não se divide'
    nome = {'veneno': 'o veneno', 'sangue': 'o sangue que corria', 'fogo': 'o fogo', 'medo': 'o medo', 'olhado': 'o olhado'}[q]
    if si: _usa_na_luta(f, 'água benta'); L.diz(S, f"  {f['nome']}: O MAL EM MIM: {nome} passa para a água benta, e some"); return None
    L.diz(S, f"  {f['nome']}: O MAL EM MIM: puxa {nome} de {e['nome']} para si ({fica})"); return None


@unica.faz('costura_em_pe', onde='luta')
def _costura_na_luta(S, f, k, n, quando, alvo=None, **x):
    """`fazer costura em ALVO`: a ferida fica, e para de cobrar até o fim da luta; a grave que a linha ainda não cala pesa como leve"""
    import luta as L
    if quando != 'ordem': return None
    e = alvo or f; ja = (e.get('da_gente') or {}).get('costurada') or []; peso = {'braços': 3, 'pernas': 2, 'tronco': 1, 'cabeça': 0}
    pode = [i for i, (parte, gr) in enumerate(e['feridas']) if i not in ja]; m = f"{e['nome']} não é dos seus" if e['lado'] != f['lado'] else f"{e['nome']} não está de pé" if e['estado'] != 'pe' else f"{e['nome']} está longe da linha" if L.dist(f, e) > n['casas'] else f"{e['nome']} não tem ferida aberta que a linha cale" if not pode else unica.luta_pode(S, f, k, n)
    if m: L.diz(S, f"  {f['nome']}, a Costura em Pé: {m}"); return None
    unica.luta_gasta(S, f, k, n); i = max(pode, key=lambda i: (e['feridas'][i][1], peso.get(e['feridas'][i][0], 0))); parte, gr = e['feridas'][i]; g = e.setdefault('da_gente', {}); g['costurada'] = ja + [i]; custo = ''
    for b, q in n['materia_custa'].items():
        if _tem_na_luta(f, b): _usa_na_luta(f, b, q)
        else: d = min(L.D.d(6), e['pv'] - 1); e['pv'] -= d; custo = f', sem {b}: {d} de PV'
    v = 0.0 if ('grave' if gr else 'leve') in n['cala'] else 0.5; e['sangra'] = None; e.pop('queimando', None)
    if parte == 'cabeça': e['atordoado'] = 0; e.pop('turno_cabeca', None)
    else: _alivia(e, parte, gr, v)
    if parte == 'pernas': e['chao'] = False
    L.diz(S, f"  {f['nome']}: A COSTURA EM PÉ em {e['nome']}: a ferida {__import__('caca').NA_PARTE.get(parte, parte)}{' (grave)' if gr else ''} {'se cala' if not v else 'pesa como leve'} até o fim da luta{custo}"); return None


@unica.faz('ja_estava_atras', onde='luta')
def _atras_na_luta(S, f, k, n, quando, alvo=None, **x):
    """`fazer atras em ALVO`, dito antes da 1ª rodada: nela ninguém o acha e ele não age; quando a 2ª abre, está colado nas costas de quem escolheu, e bate antes de todos"""
    import luta as L
    if quando == 'luta_comeca':
        o = S['ordens'].get(f['nome']) or {}; e = L.por_nome(S, (o.get('alvos') or [''])[0]) if o.get('acao') == 'unica' and o.get('unica') == k else None
        if not e or e['lado'] == f['lado'] or e['estado'] != 'pe': return None
        if not any(o2 is not f for o2 in L.de_pe(S, f['lado'])): L.diz(S, f"  {f['nome']} está sozinho: não há entre quem sumir"); return None
        f['uni_some'] = e['nome']; L.diz(S, f"  Ninguém do outro lado contou {f['nome']}"); return None
    if quando == 'ordem':
        if not f.get('uni_some'): L.diz(S, f"  {f['nome']}: Já Estava Atrás se diz antes da primeira rodada, com um dos seus na frente"); return -1
        unica.luta_gasta(S, f, k, n); return 9                                 # não age: a rodada inteira é dar a volta
    if quando != 'rodada_vira' or not f.get('uni_some') or S['r'] < n['rodada']: return None
    e = L.por_nome(S, f.pop('uni_some')); e = e if e and e['estado'] == 'pe' else min(L.inimigos(S, f), key=lambda o: L.dist(o, f), default=None)
    if not e or f['estado'] != 'pe': return None
    x0 = f['x']; f['x'] = e['x']; w = L.arma_de(S, f); f.setdefault('da_gente', {})['fio'] = n['dado']; S['da_gente'] = True; L.diz(S, f"  {f['nome']} JÁ ESTAVA ATRÁS de {e['nome']}")      # (variedade)
    L._pisou(S, f, x0, f['nome'])      # (variedade)
    if S.get('var') and f['estado'] != 'pe': f['da_gente'].pop('fio', None); return None      # (variedade) o que havia no chão o derrubou antes do golpe
    L.golpe(S, f, e, dict(w, acerto=w['acerto'] + n['acerto']), livre='pelas costas'); f['da_gente'].pop('fio', None)      # (variedade)
    if n['exposto'] and e['estado'] == 'pe': L._prazo(S, e, 'exposto', n['exposto']); L.diz(S, f"    {e['nome']} fica exposto, virado para os dois lados")
    return None


@unica.faz('bebe_do_meu', onde='luta')
def _bebe_na_luta(S, f, k, n, quando, alvo=None, como=None, **x):
    """`fazer sangue em ALIADO`: o PV sai dele e entra no outro, um por um, e quem caiu abre os olhos; `fazer sangue si`: 8% do PV por 3 de fôlego"""
    import luta as L
    if quando != 'ordem': return None
    e = alvo
    if como == 'si' or e is f:
        o = n['opcoes']['si']; nn = dict(usos=n['usos'], por='luta', pv=o['pv'], cansaco=o.get('cansaco', 0)); m = unica.luta_pode(S, f, k, nn) or (f"{f['nome']} já está inteiro de fôlego" if f['fol'] >= f['folmax'] else None)
        if m: L.diz(S, f"  {f['nome']}, Bebe do Meu: {m}"); return None
        unica.luta_gasta(S, f, k, nn); f['fol'] = min(f['folmax'], f['fol'] + o['folego']); L.diz(S, f"  {f['nome']} bebe do próprio pulso: +{o['folego']} de fôlego ({f['pv']}/{f['pvmax']})"); return None
    tira = min(int(f['pvmax'] * n['pv_teto']), f['pv'] - 1)
    m = 'em quem?' if not e else f"{e['nome']} não é dos seus" if e['lado'] != f['lado'] else f"{e['nome']} já está fora da luta" if e['estado'] not in (('pe', 'caido') if n['levanta'] else ('pe',)) else f"{e['nome']} está longe do pulso dele" if L.dist(f, e) > n['casas'] else 'corpo sem vida não bebe' if 'sem vida' in (e.get('tracos') or ()) else unica.luta_pode(S, f, k, n)
    q = min(tira, e['pvmax'] - max(0, e['pv']), max(0, int(e['pvmax'] * T.CURA_TETO) - e.get('curado', 0))) if not m else 0
    if m or q < 1: L.diz(S, f"  {f['nome']}, Bebe do Meu: {m or e['nome'] + ' já bebeu o que o corpo aguenta nesta luta'}"); return None
    unica.luta_gasta(S, f, k, n); f['pv'] -= q; f['pv_preco'] = f.get('pv_preco', 0) + q; de = e['estado'] == 'caido'; deu = q      # (variedade) deu: o que saiu dele; q: o que entra no outro
    q = L._cura(S, e, q, f, 'única', k, max(0, int(e['pvmax'] * T.CURA_TETO) - e.get('curado', 0)))      # (variedade) o que um módulo corta se perde: quem deu, deu
    if de: e.update(estado='pe', pv=0, chao=False, morte=[0, 0], atordoado=0, perde_turno=False)
    e['pv'] += max(q, 1) if de else q; e['curado'] = e.get('curado', 0) + q      # (variedade) quem se levanta fica com 1, no mínimo (como na Linha de Tripa)
    if n.get('folego'): e['fol'] = min(e['folmax'], e['fol'] + n['folego'])
    if n.get('coragem'): e['coragem'] = e.get('coragem', 0) + n['coragem']; e['abalado'] = False; e['acuado'] = False
    L.diz(S, f"  {f['nome']}: BEBE DO MEU em {e['nome']}: {deu} de PV passam de um para o outro{f', e só {q} pegam' if q < deu else ''} ({f['pv']}/{f['pvmax']} e {e['pv']}/{e['pvmax']})" + ('; ele abre os olhos' if de else '')); return None      # (variedade)


# ==================== O QUE SE LEVOU À LUTA ====================
# O giz, a palavra na boca, a faixa, o caldo, o santo, a tala e o ponto (a ferida que pesa menos), a runa na pele, a pedra de tropeço, a armadilha no bolso, o pano, a cova, o nome da peça: a marca u_* que
# ainda vale entra UMA vez, quando a luta abre (ato.luta_nova), já no número do lutador. Só o que espera um golpe ou um feitiço fica em f['da_gente'] e liga as portas da luta (S['da_gente']): a luta de quem
# não leva nada disso é a de sempre, dado por dado. A volta (ato.luta_fecha) apaga o que se gastou.
def _encanto_solto(S, nome, feitico, grau, cat, tipo='runa'):
    """o feitiço que a pessoa leva sem peça gravada (a runa na pele, o giz da Plena, a vez a mais da Marca-Mãe): na luta vale como um encanto carregado (`usar`), e não gasta peça nenhuma do Livro"""
    import luta as L; return dict(item=L._guarda_item(S, dict(nome=nome, tipo=tipo, cat=cat, dur=[1, 1])), idx=0, feitico=feitico, grau=grau, cat=cat, carregado=True, dorme=False, nome=nome)


def _com_magia(S):
    """a luta vira de magia (alguém traz encanto): o mesmo que o luta.nova faz"""
    import magia
    if not S.get('magia'): S['magia'] = True; [magia.prepara(S, f) for f in S['L']]


def _alivia(f, parte, grave, v):
    """a ferida passa a pesar `v` do que pesa (0: cala): o braço no acerto e na Conjuração, o tronco no fôlego, a perna grave deixa andar. False: não há o que aliviar"""
    if parte == 'braços':
        q = round((1 - v) * -T.FERIDAS['braços'][1 if grave else 0])
        for w in {id(w): w for w in (f.get('arma'), f.get('arma2'), f.get('punho')) if w}.values(): w['acerto'] += q
        f['arv_conj'] = f.get('arv_conj', 0) + q
    elif parte == 'tronco': f['fol'] = min(f['folmax'], f['fol'] + round((1 - v) * T.FERIDAS['tronco'][1 if grave else 0]))
    elif parte == 'pernas' and grave and v <= 0.5 and sum(p == 'pernas' and g for p, g in f['feridas']) == 1: f['preso'] = False
    else: return False
    return True


def _sem_peso(f, L_):
    """a ferida com a tala, o ponto ou a mão do reino pesa menos: o braço no acerto e na Conjuração, o tronco no fôlego, a perna (grave) deixa andar"""
    fir = 0; out = []; vz = {(y['parte']): y for y in L_}
    for parte, grave in f['feridas']:
        y = vz.pop(parte, None)
        if not y: continue
        v = y['vezes'] if y.get('vezes') is not None else 1; fir = max(fir, y.get('firmeza') or 0)
        if v >= 1: continue
        if not _alivia(f, parte, grave, v): continue
        out.append(f"a ferida {__import__('caca').NA_PARTE.get(parte, parte)} pesa menos ({y.get('com', 'atada')})")
    if fir and f.get('firmeza0') is not None: f['firmeza0'] += fir; out.append(f'+{fir} de Firmeza pelo ponto escrito')
    return out


def _tira(S, f, e, d, que):
    """o que sai do bolso dele e fere (a armadilha guardada): nunca mata sozinho"""
    import luta as L
    d = min(int(d), e['pv'] - 1)
    if d <= 0: L.diz(S, f'  {que}: {e["nome"]} escapa'); return
    e['pv'] -= d; e['agressor'] = f['nome']; L._feriu(f, e); L.diz(S, f"  {que}: {d} em {e['nome']} ({e['pv']}/{e['pvmax']})")


def _teste_dele(S, e, atr, cd, que):
    """2d20 + o atributo de quem está do outro lado, contra cd. True: falhou"""
    import luta as L
    t = sum(L.d20x()) + sum(L.d20x()) + L.d4_de(e, atr) + T.bonus_luta((e.get('atributos') or {}).get(atr, 50)); L.diz(S, f"    {que}: {atr} de {e['nome']}, {t} contra {cd}: {'aguenta' if t >= cd else 'falha'}"); return t < cd


def _coragem_dele(S, e, cd, que):
    import luta as L
    t = sum(L.d20x()) + sum(L.d20x()) + L.d4_de(e, 'Vontade') + e['vontade_b'] + e.get('coragem', 0) + L._fixo(S, e, 'coragem'); L.diz(S, f"    {que}: a coragem de {e['nome']}, {t} contra {cd}: {'aguenta' if t >= cd else 'falha'}"); return t < cd


def _vai_embora(S, e):
    """larga a luta e sai vivo, sem golpe pelas costas"""
    import luta as L
    e['estado'] = 'fugiu'; e['uni_solto'] = True; L._para(S, e, f"{e['nome']} foi embora")
    if e.get('lider'): [L._moral(S, o, 'lider_caiu') for o in L.de_pe(S, e['lado'])]
    L._fim(S)


def luta_abre(E, S):
    """(ato.luta_nova) o que cada um trouxe pronto entra na luta. Devolve as linhas (vazio: ninguém trouxe nada)"""
    import estado, luta as L
    n0 = len(S['log']); tarde = []
    for f in list(S['L']):
        pid = f.get('id'); p = E['gente'].get(pid) if pid else None
        if not p: continue
        if (f.get('unicas') or {}) and unica.tem(p, 'quanto_te_pagam', E): f['uni_moedas'] = p['moedas']      # (a equipe, acertos) o nome `uni_bolsa` já é o da bolsa que cai no chão (unica_luta): dividiam a chave, e a luta quebrava
        _leva_da_luta(f, p)
        its = E['itens']['itens']; usa = {i for i, it in its.items() if it.get('dono') == pid and it.get('uso')}
        for e in list(f.get('encantos') or []):                                 # (a Marca-Mãe) o nome da peça solta o feitiço dela uma vez a mais
            i = S['itens'][e['item']].get('id') if isinstance(e.get('item'), str) else None
            if i in its and any(h.startswith(MAE) for h in its[i].get('historia') or []): f['encantos'].append(_encanto_solto(S, e['nome'], e['feitico'], e['grau'], e['cat'], its[i]['tipo']))
        vm = _marca(p, 'viagem'); cv = (vm.get('encontro') or {}).get('cova') if isinstance(vm, dict) else None      # a cova mora no encontro da viagem, não numa marca dela
        if not cv and not any(k.startswith('u_') for k in p.get('marca') or {}): continue
        g = {}; v = lambda k: _u(p, k) if _vale(E, _u(p, k)) else None; diz = []
        for i, y in (_u(p, 'giz') or {}).items():                               # o risco de giz
            if not _vale(E, y) or i not in usa: continue
            g['giz'] = True
            if y.get('queima'): g['brasa'] = y['queima']
            elif y.get('reduz'): g['pedra'] = y['reduz']
            elif 'escuro_pena' in y:
                for w in (f.get('arma'), f.get('arma2'), f.get('punho')):
                    if w: w['efeitos'] = dict(w.get('efeitos') or {}, luz=True)
            elif y.get('feitico'): _com_magia(S); f['encantos'].append(_encanto_solto(S, 'o giz em ' + its[i]['nome'], y['feitico'], y['grau'], max(0, its[i]['cat'] - 1), its[i]['tipo']))
            diz.append(f"o giz de {y['que']} em {its[i]['nome']}")
        m = v('boca')
        if m: f['uni_guardada'] = [m['f'], T.FEITICOS[m['f']]['grau'], m['mana']]; g['boca'] = True; diz.append(f"{T.nome_feitico(m['f'])} na boca")
        m = v('runa')
        if m: _com_magia(S); g['runa'] = len(f['encantos']); f['encantos'].append(_encanto_solto(S, 'runa da pele', m['feitico'], m['grau'], max(0, m['grau'] - 1))); diz.append(f"{T.nome_feitico(m['feitico'])} na pele (`{f['nome']}: usar runa`)")
        m = v('faixa')
        if m: g['faixa'] = m['fecha_filete']; g['corre'] = m['resist']; diz.append('as juntas atadas')
        m = v('caldo')
        if m: f['coragem'] = f.get('coragem', 0) + m['coragem']; diz.append(f"o caldo no corpo (+{m['coragem']} de coragem)")
        m = v('santo')
        if m: g['santo'] = m['reduz']; diz.append('o santo de pau')
        diz += _sem_peso(f, [y for y in (_u(p, 'pena') or {}).get('L', []) if _vale(E, y)])
        m = v('pedra')
        if m and m.get('surpreso'): f['perde_turno'] = True; g['sono'] = True; diz.append('o sono de pedra (perde o primeiro turno)')
        if diz: L.diz(S, f"  {f['nome']} traz: {'; '.join(diz)}")
        onde = _aqui_mesmo(E, pid); m = v('pano')
        if m and m['lugar'] == onde:
            e = min((e for e in L.inimigos(S, f) if not e.get('lider') and e.get('moral') != 'firme' and not e.get('da_gente')), key=lambda e: e['pvmax'], default=None); g['pano'] = True
            if e: e['da_gente'] = dict(dorme=True); e['chao'] = True; L.diz(S, f"  {e['nome']} dorme, com o pano na cara: só acorda com pancada")
        if cv:
            for e in sorted(L.inimigos(S, f), key=lambda e: L.dist(e, f))[:cv['n']]:
                if L.tem(e, 'voa'): L.diz(S, f"  {e['nome']} passa por cima da cova"); continue
                if _teste_dele(S, e, cv['teste'], cv['cd'], 'a cova'): e['chao'] = True; e['perde_turno'] = bool(cv['turnos']); L.diz(S, f"  {e['nome']} chega pelo chão: cai na cova, e perde o primeiro turno")
        if g: f['da_gente'] = g
        tarde.append((f, pid, p, onde))
    for f, pid, p, onde in tarde:                                               # o que estala no primeiro que vem
        g = f.setdefault('da_gente', {}); m = _u(p, 'arma_guardada'); es = lambda: min(L.inimigos(S, f), key=lambda e: L.dist(e, f), default=None)
        if m and es():
            import masmorra
            e = es(); d, parte, crit, esc = masmorra.golpe(e, m['tipo'], m['cat'], estado.sorte(E, f"clique|{pid}|{_dia(E)}|{_agora(E)}")); g['clique'] = True; _tira(S, f, e, d, f"{f['nome']} solta o fio da armadilha de {m['tipo']}{' (CRÍTICO)' if crit and d else ''}")
        for i, y in enumerate((_u(p, 'tropeco') or {}).get('L', [])):
            e = es()
            if y['lugar'] != onde or y['ate'] < _dia(E) or not e or S['fim']: continue
            _estala(S, f, e, y['feitico']); g['tropeco'] = g.get('tropeco', []) + [i]
        if not g: f.pop('da_gente')
    if any(f.get('da_gente') for f in S['L']): S['da_gente'] = True
    t = [x.strip() for x in S['log'][n0:]]; return '\n'.join(t)


def _estala(S, f, e, k):
    """a pedra de tropeço: o feitiço (já pago) sai em quem pisa, com a mão de quem o fechou; o retrochoque não volta a quem está longe da pedra"""
    import luta as L, magia
    _com_magia(S); x, chao, at, fo = f['x'], f['chao'], f['atordoado'], S['usadas'][:]; L.diz(S, f"  A pedra de {f['nome']} estala debaixo de {e['nome']}")
    f['x'] = e['x'] + (-1 if f['x'] <= e['x'] else 1)
    try: magia.resolve(S, f, k, alvo=e['nome'], casa=e['x'])
    finally: f['x'] = x; f['chao'] = chao; f['atordoado'] = at; S['usadas'] = fo


# ---------- as portas da luta (sempre atrás de S.get('da_gente')) ----------
def golpe(S, a, e, w, dano):
    """(luta, antes de sair do PV) o giz de pedra: o primeiro golpe levado tira menos"""
    h = a.get('da_gente') or {}
    if dano > 0 and h.get('fio'): import luta as L; q, _, l = h.pop('fio').partition('d'); v = sum(L.D.d(int(l)) for _ in range(int(q))); L.diz(S, f'    pelas costas: +{v}'); dano += v      # (Já Estava Atrás)
    g = e.get('da_gente') or {}
    if dano > 0 and g.get('pedra'): q = int(dano * g.pop('pedra')); __import__('luta').diz(S, f"    o giz de pedra segura {q} do golpe em {e['nome']}"); return dano - q
    return dano


def feriu(S, a, e, w, dano):
    """(luta, depois do golpe que feriu) o giz de brasa pega fogo; a faixa fecha o filete; quem dormia acorda"""
    import luta as L
    if dano <= 0: return
    g = a.get('da_gente') or {}
    if g.get('brasa') and a['lado'] != e['lado'] and e['estado'] == 'pe':
        q, r = g.pop('brasa')
        if 'água' in S['tempo']: L.diz(S, '    a água não deixa o giz de brasa pegar')
        else: v = max(1, int(dano * q)); L._filete(S, e, v, r, 'fogo'); L.diz(S, f"    o giz de brasa pega em {e['nome']}: {v} por {r} rodadas")
    _acorda(S, e); _fecha_faixa(S, e)


def _acorda(S, e):
    if (e.get('da_gente') or {}).pop('dorme', None): __import__('luta').diz(S, f"    {e['nome']} ACORDA com a pancada")


def _fecha_faixa(S, e):
    """a faixa da véspera: o primeiro filete fecha sozinho; os que vierem depois correm menos (um décimo por ponto de `resist`), cada um medido uma vez, quando se abre"""
    g = e.get('da_gente') or {}
    while g.get('faixa') and (e.get('sangra') and not e.get('queimando') or any(y[2] != 'fogo' for y in e.get('filetes') or [])):
        g['faixa'] -= 1; g['faixa_usou'] = g.get('faixa_usou', 0) + 1
        if e.get('sangra') and not e.get('queimando'): e['sangra'] = None
        else: e['filetes'].remove(max((y for y in e['filetes'] if y[2] != 'fogo'), key=lambda y: y[0] * y[1]))
        __import__('luta').diz(S, f"    a faixa de {e['nome']} segura o sangue: um filete se fecha")
    if g.get('corre'):
        ja = g.setdefault('medidos', []); fs = [y for y in [None if e.get('queimando') else e.get('sangra')] + [y for y in e.get('filetes') or [] if y[2] != 'fogo'] if y and y[0] not in ja]
        for y in fs: y[0] = max(1, int(y[0] * (1 - 0.1 * g['corre']))); ja.append(y[0])
        if fs: __import__('luta').diz(S, f"    a faixa de {e['nome']} segura: o filete corre {_pct(0.1 * g['corre'])} menos ({fs[0][0]} por rodada)")


def feitico(S, a, e, dano, k):
    """(magia.fere, no começo) o santo fica com a maior parte do primeiro feitiço que tira PV; quem dormia acorda"""
    g = e.get('da_gente') or {}
    if dano > 0 and a is not e:
        _acorda(S, e)
        if g.get('santo'): q = int(dano * g.pop('santo')); g['santo_foi'] = True; __import__('luta').diz(S, f"    o santo de pau racha no lugar de {e['nome']}: fica com {q}"); return dano - q
    return dano


def santo(S, a, e, k):
    """(magia.resolve) o feitiço que não tira PV pegou nele: o santo o segura inteiro, com a chance dele. True: não pega"""
    g = e.get('da_gente') or {}
    if not g.get('santo') or a is e: return False
    import luta as L
    v = g.pop('santo'); g['santo_foi'] = True; d = L.D.d(100); ok = d <= round(100 * v); L.diz(S, f"    o santo de pau racha no lugar de {e['nome']} ({d} contra {round(100 * v)}): {'o feitiço fica nele' if ok else 'mas não segura tudo'}"); return ok


def dorme(S, f):
    """(luta._turno) quem o pano pôs a dormir perde o turno até levar pancada"""
    if not (f.get('da_gente') or {}).get('dorme'): return False
    __import__('luta').diz(S, f"  {f['nome']} dorme"); return True


# ==================== AS DA GENTE QUE SÃO DA LUTA ====================
@unica.faz('linha_tripa', onde='luta')
def _tripa_luta(S, f, k, n, quando, alvo=None, dano=0, **x):
    """`fazer tripa em ALIADO`, com sangue fresco na lâmina (o turno do golpe que feriu, ou o seguinte): fecha um filete e devolve parte do que o golpe tirou"""
    import luta as L
    if quando == 'acertei': f['uni_fresco'] = [f['turnos_n'], dano] if dano > 0 and not (alvo or {}).get('bicho') == 'sem vida' else f.get('uni_fresco'); return None
    if quando != 'ordem': return None
    fr = f.get('uni_fresco') or [-9, 0]; g = alvo or min((o for o in L.de_pe(S, f['lado']) if o is not f and L.dist(o, f) <= n['casas']), key=lambda o: o['pv'] / o['pvmax'], default=None)
    m = 'não há aliado ao alcance da linha' if not g or g is f or g['lado'] != f['lado'] or L.dist(f, g) > n['casas'] else 'a lâmina está seca: só no turno em que feriu, ou no seguinte' if fr[0] < f['turnos_n'] - 1 else \
        f"{g['nome']} está caído, e a linha ainda não levanta ninguém" if g['estado'] == 'caido' and not n['levanta'] else f"{g['nome']} já está fora da luta" if g['estado'] not in ('pe', 'caido') else f"{g['nome']} não tem ferida que a linha feche" if g['estado'] == 'pe' and g['pv'] >= g['pvmax'] and not g['sangra'] and not g['filetes'] else None
    if m: L.diz(S, f"  {f['nome']}, a Linha de Tripa: {m}"); return None
    unica.luta_gasta(S, f, k, n); teto = max(0, int(g['pvmax'] * T.CURA_TETO) - g.get('curado', 0)); q = max(0, min(int(fr[1] * n['cura_do_dano']), int(g['pvmax'] * n['cura_teto']), g['pvmax'] - max(0, g['pv']), teto)); q = L._cura(S, g, q, f, 'única', k, teto); fecha = 0      # (variedade)
    while fecha < n['fecha_filete'] and (g['sangra'] or g['filetes']):
        if g['sangra']: g['sangra'] = None; g.pop('queimando', None)
        else: g['filetes'].remove(max(g['filetes'], key=lambda y: y[0] * y[1]))
        fecha += 1
    de = g['estado'] == 'caido'
    if de: g.update(estado='pe', pv=0, chao=False, morte=[0, 0], atordoado=0, perde_turno=False)
    g['pv'] += max(q, 1 if de else 0); g['curado'] = g.get('curado', 0) + q; f['uni_fresco'] = [-9, 0]
    L.diz(S, f"  {f['nome']}: A LINHA DE TRIPA em {g['nome']}: {_s(fecha, f'{fecha} filete fechado', f'{fecha} filetes fechados')}, +{q} de PV ({g['pv']}/{g['pvmax']})" + ('; ele se levanta' if de else ''))
    return None


@unica.faz('hoje_nao', onde='luta')
def _hoje_nao(S, f, k, n, quando, quem=None, alvo=None, **x):
    """um dos seus caiu por perto: o primeiro dado da morte dele cai agora, com a mão dele por cima, e se falha cai outra vez; na Plena, firme, ele se levanta"""
    import luta as L
    if quando == 'ordem':
        if alvo and alvo['lado'] == f['lado'] and alvo is not f: f['uni_hoje'] = alvo['nome']; L.diz(S, f"  {f['nome']} vela por {alvo['nome']}: hoje não")
        else: f.pop('uni_hoje', None); L.diz(S, f"  {f['nome']}, Hoje Não: vela pelo primeiro dos seus que cair (`fazer hoje em ALIADO` escolhe por quem)")      # (a equipe, acertos) sem um dos seus dito, a ordem saía da fila calada
        return None
    if quando == 'rodada_vira':
        for c in S['L']:
            if c.get('uni_hoje_por') == f['nome'] and c['estado'] == 'caido' and c['morte'][0] >= 3 and n['levanta_pct']:
                c.update(estado='pe', pv=max(1, int(c['pvmax'] * n['levanta_pct'])), chao=False, morte=[0, 0], atordoado=0, perde_turno=False); c.pop('uni_hoje_por'); L.diz(S, f"  Hoje Não: {c['nome']} se levanta ({c['pv']}/{c['pvmax']})")
        return None
    c = quem
    if quando != 'aliado_caiu' or not c or c is f or c['estado'] != 'caido' or L.dist(f, c) > n['casas'] or f.get('uni_hoje') and f['uni_hoje'] != c['nome'] and any(o['nome'] == f['uni_hoje'] and o['estado'] == 'pe' for o in S['L']) or unica.luta_pode(S, f, k, n): return None
    import habilidade; mais = n['morte_mais'] + habilidade.teima(c)      # (a equipe, catálogo) a Teima do caído vale também neste dado
    unica.luta_gasta(S, f, k, n); ds = [L.D.d(20) + mais]
    if ds[0] < T.MORTE_CD and n['rola_de_novo']: ds.append(L.D.d(20) + mais)
    ok = ds[-1] >= T.MORTE_CD; c['morte'][0 if ok else 1] += 1; c['uni_hoje_por'] = f['nome']; L.diz(S, f"  {f['nome']}: HOJE NÃO: o dado de {c['nome']} contra a morte, {' e depois '.join(map(str, ds))} contra {T.MORTE_CD}: {'agarra-se' if ok else 'escorrega'}")
    return None


@unica.faz('vai_conta', onde='luta')
def _vai_conta(S, f, k, n, quando, alvo=None, **x):
    """`fazer vai em ALVO`: o homem ferido testa a coragem: se falha, larga o ferro e vai para casa contar"""
    import luta as L
    if quando != 'ordem': return None
    e = alvo
    m = 'em quem?' if not e else f"{e['nome']} não é inimigo de pé" if e['lado'] == f['lado'] or e['estado'] != 'pe' else 'só gente vai e conta' if e.get('bicho') or 'sem vida' in (e.get('tracos') or ()) else f"{e['nome']} não tem para onde ir" if S['lugar'].get('sem_saida') == e['lado'] or e['preso'] else unica.luta_pode(S, f, k, n, alvo=e)
    if m: L.diz(S, f"  {f['nome']}, Vai e Conta: {m}"); return None
    unica.luta_gasta(S, f, k, n); L.diz(S, f"  {f['nome']} baixa a arma e diz a {e['nome']} que vá para casa e conte")
    if e.get('moral') == 'firme' or not _coragem_dele(S, e, n['rende_cd'], 'Vai e Conta'): L.diz(S, f"    {e['nome']} fica"); return None
    L.diz(S, f"    {e['nome']} larga o ferro e VAI EMBORA, vivo (quem o ferir depois disso perde a única por {n['dias_perde']} dias)"); f.setdefault('uni_soltos', []).append([e.get('id'), e['nome'], n['verdades'], n['opiniao']]); _vai_embora(S, e); return None


_tripa_luta.feitio = _vai_conta.feitio = True      # (na junção) o robô da luta (unica_luta) as escolhe pelo juízo dele


@unica.faz('quanto_te_pagam', onde='luta')
def _paga_na_luta(S, f, k, n, quando, alvo=None, **x):
    """`fazer bolsa em ALVO`: joga no chão o soldo de um mês do homem: a Vontade dele diz se pega a prata e sai"""
    import luta as L
    if quando != 'ordem': return None
    e = alvo; v = _soldo_na_luta(e, n) if e else 0; tem = f.get('uni_moedas', 0) - sum(y[2] for y in f.get('uni_paga') or [])
    m = 'em quem?' if not e else f"{e['nome']} não é inimigo de pé" if e['lado'] == f['lado'] or e['estado'] != 'pe' else 'bicho e morto não recebem soldo' if e.get('bicho') or 'sem vida' in (e.get('tracos') or ()) else f"{e['nome']} não luta por paga" if e.get('moral') == 'firme' or e.get('lider') else \
        f"o soldo de {e['nome']} é {v} de prata, e na bolsa há {max(0, tem)}" if tem < v else unica.luta_pode(S, f, k, n, alvo=e)
    if m: L.diz(S, f"  {f['nome']}, Quanto Te Pagam: {m}"); return None
    unica.luta_gasta(S, f, k, n); L.diz(S, f"  {f['nome']} joga no chão {v} de prata, diante de {e['nome']}: QUANTO TE PAGAM?")
    if not _teste_dele(S, e, n['teste'], n['rende_cd'], 'a prata'): L.diz(S, f"    {e['nome']} cospe na prata, e ela volta à bolsa depois"); return None
    f.setdefault('uni_paga', []).append([e.get('id'), e['nome'], v]); L.diz(S, f"    {e['nome']} pega a prata e sai da luta"); _vai_embora(S, e); return None


def _soldo_na_luta(e, n): nv = e.get('nivel') or 1; return max(5, round(M.SALARIO['aprendiz' if nv < 8 else 'oficial' if nv < 20 else 'mestre'] * M.JORNADA * 28 * n['preco_vezes']))


@unica.faz('ja_tive', onde='luta')
def _passa_na_luta(S, f, k, n, quando, alvo=None, **x):
    """`fazer passa em ALVO`: o que está no corpo dele (o veneno, o sangue que corre, o enjoo) passa pela mão para quem ele toca"""
    import luta as L
    if quando != 'ordem': return None
    e = alvo; est = f.get('est') or {}; tem = [y for y, h in (('veneno', f.get('veneno')), ('sangue', f.get('sangra') or f.get('filetes')), ('enjoo', est.get('enjoo'))) if h]
    m = 'em quem?' if not e else f"{e['nome']} não é inimigo de pé" if e['lado'] == f['lado'] or e['estado'] != 'pe' else f"{e['nome']} está longe do toque" if L.dist(f, e) > n['casas'] else f"não há nada no corpo de {f['nome']} que passe" if not tem else f"{e['nome']} não tem corpo que o receba" if 'sem vida' in (e.get('tracos') or ()) else unica.luta_pode(S, f, k, n, alvo=e)
    if m: L.diz(S, f"  {f['nome']}, Já Tive Isso: {m}"); return None
    unica.luta_gasta(S, f, k, n)
    for y in tem[:n['passa_estados']]:
        if y == 'veneno': a = e.get('veneno') or [0, 0]; e['veneno'] = [max(a[0], f['veneno'][0]), max(a[1], f['veneno'][1])]; e['veneno_cat'] = max(e.get('veneno_cat', 0), f.get('veneno_cat', 0)); f['veneno'] = None
        elif y == 'enjoo': e.setdefault('est', {})['enjoo'] = est.pop('enjoo')
        else:
            s = f['sangra'] or max(f['filetes'], key=lambda z: z[0] * z[1]); L._filete(S, e, s[0], s[1], 'passou')
            if f['sangra']: f['sangra'] = None; f.pop('queimando', None)
            else: f['filetes'].remove(s)
    L.diz(S, f"  {f['nome']} põe a mão em {e['nome']}: {' e '.join(tem[:n['passa_estados']])} passa{'m' if len(tem[:n['passa_estados']]) > 1 else ''} para ele"); return None


# ==================== A VOLTA DA LUTA ====================
def volta(E, S, f, pid, ja=()):
    """(ato.luta_fecha) o que a luta gastou do que ele levava; a prata que pagou, quem soltou, o duelo, a fúria que pede sono, o uso de hoje (para o sabor do feito torto)"""
    p = E['gente'][pid]; g = f.get('da_gente') or {}; ef = []; diz = lambda t: S.setdefault('hab_mesa', []).append([pid, t])
    if g.get('giz'): ef.append(_poe(pid, 'giz', None))
    for bem, q in (f.get('uni_usei') or {}).items():                          # (o Mal em Mim, a Costura) o que saiu da carga na luta, até o que ainda há nela
        q = min(q, int((p.get('carga') or {}).get(bem, 0)) + sum(y[4] for y in ja if len(y) > 4 and y[:4] == ['pessoa', pid, 'carga.' + bem, 'soma']))
        if q > 0: ef.append(['pessoa', pid, 'carga.' + bem, 'soma', -q])
    b = _u(p, 'boca')
    if g.get('boca') and b:
        cab = any(parte == 'cabeça' for parte, _ in f['feridas'][f['feridas_antes']:])
        if not f.get('uni_guardada') or cab: ef.append(_poe(pid, 'boca', None)); diz(f"a palavra saiu à toa da boca de {p['nome']}, com a pancada na cabeça") if f.get('uni_guardada') else None
    m = _u(p, 'runa')
    if 'runa' in g and m and not f['encantos'][g['runa']]['carregado']: ef.append(_poe(pid, 'runa', None)); ef += unica.solta(E, m['por'], 'runa_pele') if m.get('por') in E['gente'] and unica.tem(_p(E, m['por']), 'runa_pele', E) else []
    m = _u(p, 'santo')
    if g.get('santo_foi') and m: ef += _santo_fim(E, pid, m)
    m = _u(p, 'faixa')
    if g.get('faixa_usou') and m: ef.append(_poe(pid, 'faixa', dict(m, fecha_filete=g['faixa'])))
    for k, c in (('clique', 'arma_guardada'), ('pano', 'pano'), ('sono', 'pedra')):
        if g.get(k): ef.append(_poe(pid, c, None))
    if g.get('tropeco'): L_ = [y for i, y in enumerate(_u(p, 'tropeco')['L']) if i not in g['tropeco']]; ef.append(_poe(pid, 'tropeco', dict(L=L_) if L_ else None))
    if f.get('sanha_vezes') and unica.tem(p, 'sono_pedra', E): ef.append(_poe(pid, 'sanha', dict(dia=_dia(E))))
    us = sum(v[0] for v in (f.get('unica_usos') or {}).values())
    if us and any(h['chave'].startswith('sabor_') for h, *_ in unica.de(p, E)): h = _hoje_de(E, p, 'luta_unica').get('n', 0); ef.append(_poe(pid, 'luta_unica', dict(dia=_dia(E), n=h + us)))
    for i, nome, v in f.get('uni_paga') or []:                                 # (Quanto Te Pagam) a prata sai da bolsa dele e fica com o homem, ou no lugar
        ef += [['pessoa', pid, 'moedas', 'soma', -v], ['pessoa', i, 'moedas', 'soma', v] if i in E['gente'] else ['estoque', p['lugar'], 'prata', 'soma', v]]; diz(f"{nome} levou {v} de prata de {p['nome']}")
    sol = [y for y in (_u(p, 'soltos') or {}).get('L', [])]; ids = {y['id'] for y in sol if y.get('id')}
    if ids and any(e.get('id') in ids and e['lado'] != f['lado'] and e.get('agressor') == f['nome'] for e in S['L']):
        k = unica.tem(p, 'vai_conta', E)
        if k: ef.append(_perde(E, pid, 'vai_conta', k[2]['dias_perde'])); diz(f"{p['nome']} feriu quem tinha soltado: Vai e Conta o larga até o Dia {_dia(E) + k[2]['dias_perde']}")
    if f.get('uni_soltos'):
        for i, nome, q, op in f['uni_soltos']:
            sol.append(dict(id=i, nome=nome, dia=_dia(E), q=q))
            if i in E['gente']: ef += _lembra(E, i, pid, 'mandou-me para casa, vivo, quando podia ter-me matado', op)
        ef.append(_poe(pid, 'soltos', dict(L=sol[-12:]))); diz(f"{', '.join(y[1] for y in f['uni_soltos'])} foi para casa contar: deve-lhe a verdade (`fala.py verdade NOME \"pergunta\"`)")
    m = _u(p, 'duelo'); o = next((e for e in S['L'] if m and e.get('id') == m['com'] and e['lado'] != f['lado']), None)
    if o:
        ef.append(_poe(pid, 'duelo', None)); q = min(10, max(0, p.get('fama', 0) + sum(y[4] for y in ja if len(y) > 4 and y[:4] == ['pessoa', pid, 'fama', 'soma'])))
        if S['fim'] == o['lado'] and q: ef += [['pessoa', pid, 'fama', 'soma', -q], ['pessoa', m['com'], 'fama', 'soma', q]]; diz(f"o duelo é de {o['nome']}: leva {q} da fama de {p['nome']}")
    return ef


def verdade(E, pid, alvo=None, pergunta=None, **x):
    """`fala.py verdade NOME "pergunta"`: quem ele soltou (Vai e Conta) responde, uma vez, com a verdade"""
    import estado
    p = _p(E, pid)
    if p['estado'] != 'vivo': sys.exit(f"{p['nome']} não está vivo. Nada mudou.")
    L_ = (_u(p, 'soltos') or {}).get('L', []); y = next((y for y in L_ if y['q'] > 0 and alvo and (y.get('id') == alvo or y['nome'].lower() == str(alvo).lower())), None)
    if not y: sys.exit((f"ninguém com o nome \"{alvo}\" deve a verdade a {p['nome']}" if alvo else 'a quem?') + (f": {', '.join(z['nome'] for z in L_ if z['q'] > 0)}" if any(z['q'] > 0 for z in L_) else ' (só quem ele soltou numa luta)') + '. Nada mudou.')
    if y.get('id'): _gente(E, pid, y['id'])
    if not pergunta: sys.exit('qual é a pergunta? Nada mudou.')
    r = [dict(z, q=z['q'] - 1) if z is y else z for z in L_]; r = [z for z in r if z['q'] > 0 or z.get('id')]
    estado.aplica(E, 'fala', [_poe(pid, 'soltos', dict(L=r) if r else None)], onde=estado.onde(E, pid), quem=[pid] + ([y['id']] if y.get('id') else []), texto=f"{y['nome']} paga a {p['nome']} a verdade que devia")
    return f"{y['nome']}, que foi para casa vivo no Dia {y['dia']}, ouve: \"{pergunta}\"\n" + _verdades(E, pid, 'Vai e Conta', 1, y['nome'])


# ==================== A GENTE DO MUNDO USA AS SUAS ====================
# Quem não é o personagem não escolhe ordem: a única dele vale onde o motor faz a conta por ele, com uma régua só, pelo degrau (Recebida, Firmada, Plena). O curandeiro cura melhor, o mercador puxa o balcão
# para o lado dele, o ladrão escapa da guarda. As passivas valem para todos, no mesmo ponto da conta (unica.mod). Nada disto rola dado novo nem faz prata: só entorta a conta que já se fazia.
DO_MUNDO = dict(cura=(0.5, 1, 1.5), febre=(0.1, 0.15, 0.2), balcao=(0.01, 0.015, 0.02), escapa=(0.25, 0.5, 0.75), lucra=(1, 2, 3))      # dias de repouso a mais · a febre que não pega · os pontos do balcão · da chance de a guarda pegar · a prata da semana (a do lugar)


def dele(E, pid, dom):
    """(a habilidade, o degrau) da única de `dom` que a pessoa do mundo usa sozinha, a mais firme; None: não tem, ou é o personagem (que dá a ordem)"""
    p = E['gente'].get(pid) or {}
    if p.get('jogador') or not _classe(p) or p.get('estado') != 'vivo': return None
    return max(((h, g) for h, g, n, nl in unica.de(p, E) if h['dominio'] == dom and h['quando'] != 'passiva'), key=lambda y: y[1], default=None)


def _regua(E, pid, dom, w): x = dele(E, pid, dom); return DO_MUNDO[w][min(2, x[1])] if x else 0


def balcao(E, pid, lid=None):
    """(mercado.compra_vezes, parte_de) os pontos que o mercador do lugar puxa para o lado dele, na compra e na venda de bens (a peça segue pelos 40% dela)"""
    lid = lid or (E['gente'].get(pid) or {}).get('lugar'); m = _mercador(E, lid) if (E['gente'].get(pid) or {}).get('jogador') else None
    return _regua(E, m, 'preço', 'balcao') if m and m != pid else 0


def _nome_dela(E, q, dom, senao=''):
    """o nome da única só vai à mesa de quem o personagem conhece (e nunca o da classe Secreta)"""
    import gente
    return f" ({dele(E, q, dom)[0]['nome']})" if gente._conhecido(E, _p(E, q)) and gente.unica_vista(_p(E, q), E, True) else senao


def balcao_diz(E, pid):
    v = balcao(E, pid); m = v and _mercador(E, _p(E, pid)['lugar']); return f"\n  no balcão está {_nm(E, m)}{_nome_dela(E, m, 'preço')}: puxa {_virg(100 * v)} {'ponto' if v <= 0.01 else 'pontos'} do preço para o lado {'dela' if __import__('gente')._dela(_p(E, m)) else 'dele'}, na compra e na venda de bens" if v else ''


def escapa(E, pid): return 1 - _regua(E, pid, 'manha', 'escapa')      # (gente._q_furta) quantas vezes a chance de a guarda pegar o ladrão


def lucra(E, pid): return _regua(E, pid, 'preço', 'lucra')      # (gente._q_lucra) a prata a mais da semana do mercador: sai do lugar


def cura_dele(E, pid): return _regua(E, pid, 'cura', 'cura')      # (magia_mundo.tratar) os dias de repouso a mais


def cura_diz(E, pid, q=None):
    L = quais(E, _p(E, pid), 'repouso', em=q)
    if _p(E, pid).get('jogador'): return _parcelas(L)
    v = cura_dele(E, pid) + sum(x for _, x in L); return f" ({_virg(v)} a mais pela mão de quem trata)" + (_nome_dela(E, pid, 'cura') if cura_dele(E, pid) else '') if v else ''


def poupa(E, lid):
    """(febre) quanto da febre o curandeiro do lugar segura: a mão mais firme que houver ali"""
    return max((_regua(E, q, 'cura', 'febre') for q, p in E['gente'].items() if p.get('estado') == 'vivo' and p.get('lugar') == lid and _classe(p)), default=0)


# ==================== A MESA: o que se prometeu, o que lhe devem, o que está armado ====================
# Toda marca com dia que o jogador precisa saber tem uma linha aqui (a CU12 confere): a palavra com prazo, a prata que lhe devem, o favor, o que espera a luta ou a porta.
def _it(E, i): return (E['itens']['itens'].get(i) or {}).get('nome', i)
def _lista_de(p, k): return (_u(p, k) or {}).get('L') or []


TRATOS = {                                                  # {a marca: f(E, p) → [linhas]}: a palavra e a dívida, dos dois lados, cada uma com o dia
    'trato': lambda E, p: [f"prometeu a {_nm(E, m['com'])} {m.get('n', '')} {estado_nome(m)}".replace('  ', ' ').rstrip() + f", até o Dia {m['ate']} (`mercado.py palavra entrega`)" for m in [_u(p, 'trato')] if m],
    'obra': lambda E, p: [f"a encomenda: {m.get('familia') or m['tipo']} {T.CATS[m['cat']]}, por {m['prata']} de prata, em {E['lugares'][m['lugar']]['nome']}, até o Dia {m['ate']} (`oficio.py entrega PEÇA`)" for m in _lista_de(p, 'obra')],
    'sangue': lambda E, p: [f"{_nm(E, m['com'])} assinou em sangue: {m['prata']} de prata no Dia {m['ate']}" for m in _lista_de(p, 'sangue')],
    'favor': lambda E, p: [f"{_nm(E, m['quem'])} lhe deve um favor ({m['porque']}; `fala.py pede {m['quem']} DEGRAU \"o quê\" favor`)" for m in _lista_de(p, 'favor')],
    'soltos': lambda E, p: [f"{m['nome']} lhe deve {_s(m['q'], '1 verdade', str(m['q']) + ' verdades')} (`fala.py verdade {m['nome']} \"pergunta\"`)" for m in _lista_de(p, 'soltos') if m['q'] > 0],
    'troca': lambda E, p: [f"o que trocou de {_nm(E, m['dono'])} ({m['nome']}): até o Dia {m['ate']} ninguém dá pela falta" for m in _lista_de(p, 'troca') if not m.get('soube')],
}
PRONTAS = {                                                 # {a marca: f(E, p) → [linhas]}: o que está armado ou guardado
    'runa': lambda E, p: [f"a runa na pele ({T.nome_feitico(m['feitico'])}, até o Dia {m['ate_dia']}; na luta, `usar runa`)" for m in [_u(p, 'runa')] if _vale(E, m)],
    'arma_guardada': lambda E, p: [f"a armadilha de {m['tipo']} no bolso (estala no primeiro da próxima luta)" for m in [_u(p, 'arma_guardada')] if m],
    'tropeco': lambda E, p: [f"a pedra de tropeço em {E['lugares'].get(m['lugar'], {}).get('nome', m['lugar'])} ({T.nome_feitico(m['feitico'])}, até o Dia {m['ate']})" for m in _lista_de(p, 'tropeco')],
    'dente': lambda E, p: [f"{_s(len(_u(p, 'dente') or {}), 'uma chave de um dente', str(len(_u(p, 'dente') or {})) + ' chaves de um dente')} (`masmorra.py abrir SALA dente`)"] if _u(p, 'dente') else [],
    'bolso': lambda E, p: [f"o bolso falso em {_it(E, i)}: " + (', '.join([_it(E, y) if y in E['itens']['itens'] else __import__('estado').nome_bem(y) for y in m['guarda']] + ([f"{m['prata']} de prata"] if m['prata'] else [])) or 'vazio') for i, m in (_u(p, 'bolso') or {}).items()],
    'selo': lambda E, p: [f"{_it(E, i)} com o sinete" for i in (_u(p, 'selo') or {}).get('P') or {} if (E['itens']['itens'].get(i) or {}).get('dono')],
    'lido': lambda E, p: [f"leu {_nm(E, m['quem'])} hoje (a conversa e o preço com ele)" for m in [_u(p, 'lido')] if m and m['dia'] == _dia(E)],
    'cara': lambda E, p: [f"a cara de {m['nome']} (hoje)" for m in [_u(p, 'cara')] if m and m['dia'] == _dia(E)],
    'esmola': lambda E, p: [f"a rua de {E['lugares'][l]['nome']} fala bem dele até o Dia {m['ate'] - 1}" for l, m in (_u(p, 'esmola') or {}).items() if _dia(E) < m['ate']],
    'pena': lambda E, p: [f"a ferida {__import__('caca').NA_PARTE.get(m['parte'], m['parte'])} com {m['com']} (até o Dia {m['ate_dia']})" for m in _lista_de(p, 'pena') if _vale(E, m)],
    'sola': lambda E, p: [f"a sola virada (até o Dia {m['ate_dia']})" for m in [_u(p, 'sola')] if _vale(E, m)],
}


def estado_nome(m): return str(m.get('bicho') or m.get('o_que') or m.get('bem') or 'a caça')


@porta_(VOCE)
def _m_tratos(E, pid, p):
    a = [x for f in TRATOS.values() for x in f(E, p)]; b = [x for f in PRONTAS.values() for x in f(E, p)]
    return ([f"A palavra dada e o que lhe devem: {'; '.join(a)}."] if a else []) + ([f"Tem pronto: {'; '.join(b)}."] if b else [])


@porta_(VIRADA)
def _v_caderno(E, pid, p):
    """a palavra escrita no caderno que venceu e ninguém disse se cumpriu: o Mestre tem 7 dias; depois, quebrou, e os que souberam lembram"""
    for m in _lista_de(p, 'caderno'):
        if _dia(E) > m['ate'] + 7 and m['quem'] in E['gente']: _mestre(E, caderno(E, pid, alvo=m['quem'], promessa='quebrou') + ' (o caderno cobrou sozinho: 7 dias do prazo)')




# ==================== AS LIGAS DO OFÍCIO (as que viraram regra das únicas do par; "ligas" do cruzadas.json) ====================
unica.faz('liga:mana_mao', onde='fora')(_mana)                                   # a troca de moeda: na Plena, metade da Mana sai em cansaço (paga_em_cansaco)
unica.faz('liga:atalho', onde='fora')(_blocos)                                   # o bloco a menos: a única que na Plena não traz `blocos` não gasta tempo
unica.faz('liga:obra_cruzada', onde='fora')(unica.preco)                         # a matéria cruzada: o preço é o que o outro ofício produz (materia_custa)
@unica.faz('liga:rito_oficio', onde='fora')
def _rito_oficio():
    """uma única por par de ofício com tradição, no lugar da frase só: as que ainda não têm quem as faça (vazio: a liga está inteira)"""
    import tabelas_unicas as U
    O_, T_ = set(U.GESTOS) - {'fio', 'haste', 'peso', 'tiro'}, {'arcano', 'fé', 'verde', 'pacto'}
    return [k for k, h in U.HABS.items() if h['classe'].startswith('X:') and (y := h['classe'][2:].split('+')) and len(y) == 2 and (set(y) & T_) and not set(y) - T_ - O_ and h['quando'] != 'passiva' and not unica.feita(k)]


# ==================== O SCRIPT E A PALAVRA ====================
# {script: {palavra: (a única ou a função, os nomes do que vem depois dela)}}: `encanto.py giz i0007 brasa` chama o risco_giz com peca='i0007', que='brasa'. As opções (com=, para=...) passam como vieram.
COMANDOS = {
    'cura': {'costura': ('costura_em_pe', ('alvo',)), 'emplastro': ('emplastro_mascado', ('alvo',)), 'doente': (doente, ('alvo',))},
    'habilidade': {'faixa': ('faixa_vespera', ('ids',)), 'caldo': ('caldo_grosso', ('ids',)), 'cadeira': ('cadeira_da_cama', ('ids', 'ids2', 'ids3'))},
    'encanto': {'giz': ('risco_giz', ('peca', 'que')), 'gemea': ('pedra_gemea', ('para',)), 'aperta': (aperta, ('alvo', 'palavra')), 'santo': ('santo_de_pau', ('para',)), 'decalque': ('decalque', ('peca',)), 'olha': (olha, ('alvo',)), 'tropeco': ('pedra_de_tropeco', ('feitico',)), 'mae': ('marca_mae', ('peca', 'nome')), 'nomeia': ('nome_fica', ('peca',)), 'pele': ('runa_pele', ('alvo', 'feitico'))},
    'magia_mundo': {'mal': ('mal_em_mim', ('alvo',)), 'vela': ('vela_pelo_doente', ('alvo',)), 'reparte': ('ferida_repartida', ('alvo',)), 'guarda': ('palavra_na_boca', ('feitico',)), 'truque': (truque, ('feitico',)), 'ouvir': ('mortos_falam', ('alvo',))},
    'manha': {'casaco': ('casaco_vazio', ()), 'telhado': ('pelo_telhado', ('casa',)), 'troca': ('um_pelo_outro', ('coisa', '_em', 'em')), 'atras': ('ja_estava_atras', ()), 'escondido': (escondido, ()), 'luva': ('luva_sem_mao', ('que', 'qual')), 'chave': ('chave_um_dente', ('sala',)), 'esquece': ('porta_esquecida', ('sala',)), 'cega': ('cegar_a_runa', ('qual',)),
              'sombra': ('sombra_alugada', ('sala', 'sala2')), 'copo': ('copo_batizado', ('alvo',)), 'sola': ('sola_virada', ()), 'moita': ('virar_moita', ('como',)), 'pano': ('sono_no_pano', ('alvo',))},
    'masmorra': {}, 'viagem': {}, 'ato': {}, 'alquimia': {'centelha': ('frasco_de_centelha', ())}, 'caca': {'banha': ('banha_de_caca', ())}, 'missoes': {'brecha': ('brecha', ('pedido',))}, 'caixa': {'brecha': ('brecha', ('pedido', 'letra'))}, 'classe': {'desafio': ('desafio', ('alvo',)), 'remate': (remate_solto, ())}, 'itens': {'escuta': ('ferro_contou', ('peca',))},
    'mercado': {'leilao': ('quem_da_mais', ('peca',)), 'porta': ('porta_em_porta', ('coisa', 'n_')), 'pagar': (pagar_devido, ('qual',)), 'recebe': (recebe, ()), 'quente': ('vendido_quente', ('peca',)), 'medida': ('medida_do_fregues', ('peca',)), 'palavra': (palavra, ('bicho',)), 'esmola': ('moeda_de_esmola', ())},
    'fala': {'verdade': (verdade, ('alvo', 'pergunta')), 'feira': ('olha_a_freguesia', ('ids',)), 'adro': ('fala_no_adro', ()), 'caderno': (caderno, ('alvo', 'promessa')), 'le': ('ler_o_bolso', ('alvo',)), 'confissao': (confissao, ('alvo', 'espalha')), 'jura': ('jura_prende', ('alvo', 'pergunta')), 'compra': ('quanto_te_pagam', ('alvo',))},
    'oficio': {'bolso': ('bolso_falso', ('peca',)), 'sela': ('sinete', ('peca',)), 'entrega': (entrega, ('peca',))},
}
# as que entram por dentro de uma ordem que já existe: {script: [(a palavra da ordem, o sinal (palavra solta, ou opção=), a única ou a função, os nomes)]}
DENTRO = {
    'mercado': [('comprar', 'fiado', 'fiado', ('coisa', 'n_')), ('vender', 'papel=', 'papel_prata', ('coisa', 'n_')), ('vender', 'orvalho', 'ainda_com_orvalho', ('coisa', 'n_')), ('vender', 'prova', 'gole_de_prova', ('coisa', 'n_')), ('vender', 'sangue', 'assinado_em_sangue', ('coisa', 'n_'))]
               + [(o, 'peso=', 'dois_pesos', ('coisa', 'n_', 'ordem=' + o)) for o in ('comprar', 'vender')],
    'fala': [(o, s, k, ('alvo', 'degrau', 'o_que', 'ordem=' + o)) for o in ('pede', 'conta') for s, k in (('cara=', 'outra_cara'), ('miuda', 'letra_miuda'), ('favor', pede_favor))],
    'viagem': [('acampa', 'vela', acampa_vela, ('blocos',)), ('acampa', 'musgo=', 'cama_de_musgo', ('blocos',)), ('acampa', 'pedra', 'sono_pedra', ('blocos',)), ('acampa', 'cova', 'cova_de_lobo', ('blocos',)), ('pagar', 'fiado', lambda E, pid, **x: pedagio_fiado(E, pid), ())],
    'masmorra': [('escutar', 'pedra', 'pedra_conta', ('sala',)), ('abrir', 'dente', abre_dente, ('sala',)), ('abrir', 'marreta', 'porta_abaixo', ('sala',)), ('descansar', 'vela', descansa_vela, ('blocos',))],
    'ato': [('dormir', 'pedra', 'sono_pedra', ('blocos',))],
    'alquimia': [('beber', 'meia', 'meia_dose', ('coisa',)), ('beber', 'centelha', bebe_centelha, ())],
    'magia_mundo': [('tratar', w, k, ('alvo',)) for w, k in (('tala', 'tala_de_ferro'), ('pele', 'segunda_pele'), ('ponto', 'ponto_escrito'), ('pedra', 'febre_na_pedra'), ('sangue', 'bebe_do_meu'), ('sem_cobrar', 'paga_quando_sarar'), ('peste', 'golpe_peste'), ('reino', 'mao_firme_p'))],
    'encanto': [('gravar', 'decalque', grava_decalque, ('peca', 'feitico'))],
}


FALTA = dict(peca='a peça (o id dela, no Livro de Itens)', alvo='quem', para='para quem', ids='quem', coisa='o quê', casa='que casa', sala='a sala ou o lugar', feitico='o feitiço', bicho='o bicho', pedido='o pedido')      # o que uma ordem não faz sem que se diga (o que não está aqui, como os blocos do sono e do acampamento, tem o de sempre)


def _uso(script, ordem, k):
    """como a ordem se escreve: o trecho que começa por ela, na primeira linha da função que a faz (ou no dado da única). None: não está escrito"""
    f = unica.feita(k) if isinstance(k, str) else k; dado = str((unica.U.HABS.get(k) or {}).get('ordem') or '') if isinstance(k, str) else ''
    return next((y for y in (f.__doc__ or '').split('`')[1::2] + [z.strip().split(' (')[0] for z in dado.split(';')] if y.startswith(f'{script}.py {ordem}')), None)


def _falta(script, ordem, k, nomes, x):
    """(o conserto da prata) a ordem dada sem o que ela pede diz o USO dela: antes ia ao Livro procurar o item "None", ou a pessoa "None", e duas caíam com erro de programa. O que o uso põe entre
    colchetes é livre: vir sem ele é a ordem inteira"""
    uso = _uso(script, ordem, k); pede = (uso or '')[len(f'{script}.py {ordem}'):].strip()
    if nomes and nomes[0] in FALTA and nomes[0] not in x and pede and pede[0] != '[': sys.exit(f"diga {FALTA[nomes[0]]}: `python3 {uso}`. Nada mudou.")


def _alvo_do_limite(E, pid, k, x):
    """o limite que é por LUGAR não precisa que se diga em qual: é este"""
    import estado
    h = unica.tem(_p(E, pid), k, E)
    por = {por for por, _ in unica.limites(h[2])} if h else set()
    if not x.get('alvo') and por & {'lugar', 'descanso ali', 'masmorra'}: x['alvo'] = estado.onde(E, pid)
    if 'carcaça' in por: x['alvo'] = 'esta'                  # (a carcaça quem acha é a função: o limite dela confere lá dentro)
    if h: x['sem'] = _mana(E, pid, h[2])[0]                 # a Mana que o corpo cobre não recusa
    if not x.get('alvo') and por & {'peça', 'obra', 'fechadura'}: x['alvo'] = x.get('peca') or x.get('coisa') or x.get('sala')      # o que é por peça conta a peça da ordem
    return x


def _feitico_dito(txt):
    """(a equipe, acertos) o feitiço que tem este nome, com espaço ou hífen, com acento ou sem, em maiúscula ou não; None: nenhum"""
    from magia import _sem_acento
    raso = lambda t: _sem_acento(t).replace('-', ' ').strip(); return next((k for k in T.FEITICOS if raso(txt) in (raso(k), raso(T.nome_feitico(k)))), None)


def comando(script, a=None):
    """(o main de cada script, na primeira linha) a ordem é de uma única da gente? Faz, grava, diz e devolve True"""
    a = sys.argv[1:] if a is None else list(a)
    pos = [y for y in a if '=' not in y]; op = dict(y.split('=', 1) for y in a if '=' in y)
    if not pos: return False
    c = COMANDOS.get(script, {}).get(pos[0]); solto = None
    if not c:
        d = next((d for d in DENTRO.get(script, []) if d[0] == pos[0] and (d[1] in pos[1:] or d[1][-1] == '=' and d[1][:-1] in op)), None)
        if not d: return False
        c = d[2:]; pos = [pos[0]] + [y for y in pos[1:] if y != d[1]]
    import estado, ato
    if script == 'mercado' and 'coisa' in c[1] and len(pos) > 1:      # (a equipe, a estrada) o bem pelo nome, como no `comprar` de sempre (porta.por_nome): `comprar couro Incomum 2 fiado` era recusado ("veio Incomum")
        q = __import__('porta').por_nome(['preco'] + pos[1:])[1:]; pos = [pos[0]] + (q if len(q) < 2 or any(y.isdigit() for y in pos[1:]) else q[:-1])
    k, nomes = c; E = estado.carrega(); pos, op = estado.eu_dito(E, pos, op); pid = estado.pessoa_dita(E, op.pop('quem', None)); x = dict(op)
    x.update(y.split('=') for y in nomes if '=' in y); nomes = tuple(y for y in nomes if '=' not in y)      # ('ordem=pede': a palavra que chamou)
    if 'feitico' in nomes: pos = T.feitico_dito(pos, 1 + nomes.index('feitico'), E['gente'][pid].get('feiticos') or ())      # (a equipe, feitiços) "guarda faca de gelo", em três palavras, como no lancar
    for nome, v in zip(nomes, pos[1:]): x.setdefault(nome, v)
    if nomes[-1:] == ('feitico',) and len(pos) > len(nomes): x['feitico'] = _feitico_dito(' '.join(pos[len(nomes):])) or x['feitico']      # (a equipe, acertos) `guarda Prender`, `truque fio aceso`: como a mesa o escreve
    for q in ('alvo', 'para', 'ids'):                      # (a equipe, o jogador de ofício) `cura.py emplastro eu`: `eu` é o personagem de hoje, como no `tratar eu`; antes, "Ferord morreu no Dia 183"
        if 'eu' in str(x.get(q) or '').split(','): x[q] = ','.join(estado.pessoa_dita(E, z) if z == 'eu' else z for z in x[q].split(','))
    x['solto'] = pos[1 + len(nomes):]; f = unica.feita(k) if isinstance(k, str) else k; uso = _uso(script, pos[0], k)      # (o que sobra) a palavra e a opção que ninguém lê recusam aqui
    if nomes[-1:] in (('pergunta',), ('nome',)) and x['solto'] and nomes[-1] not in op: x[nomes[-1]] = ' '.join([x[nomes[-1]]] + x['solto']); x['solto'] = []      # (o texto livre sem aspas vale inteiro: guardava só a primeira palavra)
    __import__('sombra').das_unicas(script, pos[0], f, () if nomes[-1:] == ('feitico',) or 'degrau' in nomes else x['solto'], 'solto', op, uso.split(' ', 1)[1] if uso else ' '.join([pos[0]] + [y.upper() for y in nomes if y != '_em']))
    x = {('tipo_' if q == 'tipo' else q): v for q, v in x.items() if q != '_em'}
    if 'ids2' in x: x['ids'] = ','.join(filter(None, (x['ids'], x.pop('ids2'), x.pop('ids3', None))))
    unica._dominios(); _falta(script, pos[0], k, nomes, x)
    t = unica.usa(E, pid, k, **_alvo_do_limite(E, pid, k, x)) if isinstance(k, str) else k(E, pid, **x)
    estado.grava(E); print(t); print(ato.ultima_linha(E, pid)); return True
