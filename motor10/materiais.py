#!/usr/bin/env python3
"""materiais.py — MOTOR 10, A ETAPA DA VARIEDADE, área 1: AS MATÉRIAS DE NOME PRÓPRIO (a tabela: tabelas_materiais.py; os defeitos, os vivos e o segundo poder: materiais_defeito.py;
achar, tirar, as ligas, comprar, a cobiça e o mundo: materiais_mundo.py; a regra: projeto/etapa_variedade/regras/01_materiais.md).

A matéria de nome só existe na categoria dela (a chave é NOME:CAT, na carga e no estoque como qualquer bem) e só entra na obra quando se diz. Quem não a conhece vê o que o olho vê, e "?" no resto.
Onde se escreve BEM ou MATÉRIA vale o que a tela mostra ("chumbo estranho") ou a chave.

  python3 materiais.py olha BEM                      a base e o sinal, e o que o caderno já sabe. Não gasta nada
  python3 materiais.py risca BEM [outra vez]         o risco na pedra: 1 bloco leve, uma vez por dia; a categoria e a família (quem erra feio escreve a errada)
  python3 materiais.py prova BEM                     o fogo: 1 unidade e 1 bloco de forja; o jeito de trabalhar e o defeito, sem dado; e às vezes um acidente
  python3 materiais.py confronta BEM CONHECIDO       a contra-prova: 1 de cada; igual, vizinha, distante ou oposta, sem dado
  python3 materiais.py pergunta PID BEM              se ele conhece, e quanto pede pela resposta. Não gasta nada
  python3 materiais.py pergunta PID BEM paga|favor   a resposta, por prata (ou um favor devido); mais gente fica sabendo o que você tem
  python3 materiais.py pergunta PID nome BEM         o nome de morto que alguma matéria pede (1 bloco, a quem não lhe quer mal)
  python3 materiais.py estuda BEM USO                arma, veste, foco, ferramenta ou coleta: a regra exata naquela peça, antes de forjar. 1 unidade e blocos leves
  python3 materiais.py cuida ITEM [solta] [com=PID] [da=ITEM]      dá à peça o que ela pede (ou desfaz: solta): é a resposta do defeito
  python3 materiais.py face ITEM ESSÊNCIA            a peça que acordou para um segundo poder: qual das duas fala
  python3 materiais.py prepara BEM                   o banho que se faz numa oficina para servir na obra de outra
  python3 materiais.py leva OBRA                     a obra que pede duas oficinas muda para a daqui
  python3 materiais.py queimada ERMO                 põe fogo na floresta, no campo ou na serra
  python3 materiais.py usa BEM [ALVO]                a matéria crua, na mão, sem forja
  python3 materiais.py peca ITEM                     o que se sabe da matéria de uma peça
  python3 materiais.py rouba banca N|cofre BEM|PID BEM [faz]       a chance e o que se arrisca; com `faz`, o roubo
  E do mundo e das ligas (materiais_mundo.py): aqui, cadinho, ensina, colhe, banca, encomenda, manda, troca, rouba, fia, paga, parente, dado, planta, morto
Na obra: python3 oficio.py pede|forjar PEÇA CATEGORIA materia=BEM trato=a|b [com=PID] [liga=BEM]"""
import math, re, sys, unicodedata
import tabelas as T, tabelas_mundo as M, tabelas_essencias as TE, tabelas_materiais as TM
import essencias as ES, caderno as C, ganchos as G

MAT = TM.MATERIAL
try:
    import tabelas_segredo as _SEG
    for _k, _e in (_SEG.MATERIAIS.get('SEGUNDA') or {}).items():
        if _k in MAT: MAT[_k]['segunda'] = _e
except ModuleNotFoundError: pass
TONS = ('aviso', 'medo', 'chamado')
USOS = ('arma', 'veste', 'foco', 'ferramenta', 'coleta')
FEMININAS = ('pele', 'flor', 'tira', 'rosa')
REL = {'igual': 'a mesma coisa por dentro', 'vizinha': 'irmãs: a mesma família, e coisas diferentes', 'distante': 'não têm nada uma com a outra', 'oposta': 'uma desfaz a outra: são o contrário'}


def _mundo():
    """a outra metade da área (as ligas, o ermo, a cobiça), se já existe"""
    try: import materiais_mundo as W
    except ModuleNotFoundError as e:
        if e.name != 'materiais_mundo': raise
        return None
    return W


def _da(nome): W = _mundo(); return getattr(W, nome, None) if W else None
def raso(t): return ' '.join(''.join(c for c in unicodedata.normalize('NFD', str(t).lower()) if not unicodedata.combining(c)).replace('-', ' ').replace('_', ' ').split())      # espaço e hífen são a mesma coisa em toda porta: digita-se como a tela escreve, ou como se fala


# ---------- quem é a matéria ----------
def reg(b): return MAT.get(str(b).partition(':')[0])
def chave(n): return f"{n}:{MAT[n]['cat']}"
def familia(n): return ES.familia(MAT[n]['essencia'])
def tetos(n): return (3, 5, 9, 11, 15, 20)[MAT[n]['cat'] - 1]          # quantos pontos de duelo a peça dela pode dar, por categoria
def _fem(nome): w = nome.replace('-', ' ').split()[0]; return w in FEMININAS or w.endswith('a')
def _artigo(nome): return 'a' if _fem(nome) else 'o'
def cat_diz(nome, c):
    from itens import FEM
    return (FEM if _fem(nome) else T.CATS)[c]


def _sinal(r): return r['sinal'].partition('|')[0]


def pagina(p, k):
    """a página do caderno desta pessoa (o dict), ou {}"""
    return (((p or {}).get('marca') or {}).get('caderno') or {}).get(k) or {}


def conhece(p, n): return bool(pagina(p, f'mat/{n}'))
def cheia(p, n): return conhece(p, n) and len(lados(p, n)) == 2


def nome_na_tela(b, p=None):
    """o nome de uma matéria de nome próprio para quem olha: o de verdade com a página; sem ela, o que o olho vê (e o que o risco disse). None: não é matéria de nome"""
    n = str(b).partition(':')[0]; r = MAT.get(n)
    if not r: return None
    pg = pagina(p, f'mat/{n}')
    if pg:
        so = _da('sobrenome'); mais = so(n) if so else ''
        return f"{r['nome']}{mais or ''} {cat_diz(r['nome'], pg.get('c', r['cat']))}"
    q = pagina(p, f'mat/{n}@risco'); d = f"{r['visto']} ({_sinal(r)}" + (f"; pelo risco: {cat_diz(r['visto'], q['c'])}, da família {_da_familia(q['f'])}" if q else '') + ')'
    return d


_CHAVE = re.compile(r'(?<![\w-])(' + '|'.join(re.escape(k) for k in sorted(MAT, key=lambda k: -len(k))) + r')(:\d+)?(?![\w-])')


def so_a_cara(txt):
    """a tela que o jogador lê (ganchos.na_tela a chama em todo comando): a chave de matéria que ele não conhece vira o que o olho vê, venha de que frase vier"""
    import estado
    E = estado._OLHA[0]
    if E is None or not G.vale(E): return txt
    p = E['gente'].get(estado.eu(E))
    return _CHAVE.sub(lambda m: m.group(0) if conhece(p, m.group(1)) or not m.group(2) and '-' not in m.group(1) else MAT[m.group(1)]['visto'], txt)


def sem_preco(E, pid, b):
    """NÃO SE PÕE PREÇO NO QUE ELE NÃO SABE DIZER O QUE É: a recusa da loja, da feira e do cadinho quando o jogador não sabe a categoria desta matéria, ou None. O preço diria a categoria, e de graça; quem lê a tela
    é o jogador, ande quem andar"""
    import estado
    n = str(b).partition(':')[0]
    if n not in MAT or not G.vale(E): return None
    eu = estado.eu(E) or pid
    if cat_sabida(E, eu, n) is not None: return None
    if not sabe_que_ha(E, E['gente'].get(eu) or {}, n): return 'isso ele não leva, não vê aqui, e ninguém lhe mostrou: não há o que apreçar'
    return f"{nome_na_tela(n, E['gente'].get(eu))}: não se põe preço nem medida no que ele não sabe dizer o que é. Primeiro o risco na pedra (`materiais.py risca`, 1 bloco leve, com 1 na carga), ou alguém que a conheça"


def _da_familia(f): return {'céu': 'do céu', 'fundo': 'do fundo', 'brasa': 'da brasa', 'brejo': 'do brejo', 'véu': 'do véu', 'fado': 'do fado'}.get(f, 'do ' + f)


def _cara_de_hoje(p, n):
    """por que nomes a TELA chama hoje esta matéria a esta pessoa"""
    r = MAT[n]; t = nome_na_tela(n, p); L = {raso(t), raso(t.partition(' (')[0])}
    if conhece(p, n): return L | {raso(r['nome'])}
    if q := pagina(p, f'mat/{n}@risco'): L |= {raso(f"{r['visto']} {cat_diz(r['visto'], q['c'])}"), raso(f"{r['visto']} {_da_familia(q['f'])}"), raso(f"{r['visto']} {cat_diz(r['visto'], q['c'])} {_da_familia(q['f'])}")}      # o monte que o risco separou
    return L


def _ha_aqui(E, p, n):
    """está na carga dele, ou no estoque de onde ele está?"""
    return (p.get('carga') or {}).get(chave(n), 0) > 0 or ((E['lugares'].get(p.get('lugar')) or {}).get('estoque') or {}).get(chave(n), 0) > 0


def quem_atende(E, p, txt, ks):
    """de `ks`, as matérias que atendem por este nome, NA ORDEM de `ks`. Quem responde é o que a tela mostra HOJE por ele. A que ele já conhece só atende pela cara antiga se nenhuma desconhecida com essa cara estiver na carga dele, no
    estoque dali ou vista nalgum lugar: senão "chumbo estranho" seria o chumbo que ele já sabe o que é, e não o que a tela chama assim. É por aqui que passa todo nome digitado (qual, e materiais_mundo._acha_nome)"""
    t = raso(txt); hoje = [k for k in ks if t in _cara_de_hoje(p, k)]
    if hoje: return hoje
    velhas = [k for k in ks if conhece(p, k) and raso(MAT[k]['visto']) == t]
    return [] if velhas and any(raso(r['visto']) == t and not conhece(p, k) and (_ha_aqui(E, p, k) or viu_nalgum(p, k)) for k, r in MAT.items()) else velhas


def sabe_que_ha(E, p, n):
    """esta matéria já lhe passou pela frente: na carga, no estoque dali, numa página do caderno, ou vista nalgum lugar? Da que não, nem o nome responde"""
    return _ha_aqui(E, p, n) or viu_nalgum(p, n) or any(v and (k == f'mat/{n}' or k.startswith(f'mat/{n}@')) for k, v in ((p.get('marca') or {}).get('caderno') or {}).items())


def viu_nalgum(p, n): return any(v and k.startswith('lugar/') and k.endswith(f'@{n}') for k, v in ((p.get('marca') or {}).get('caderno') or {}).items())      # já reparou nela em algum lugar (a página do lugar)


def qual(E, pid, palavras, viu=False):
    """as chaves (NOME:CAT) que respondem pelo que a tela mostra a pid (quem_atende): a que ele mais leva vem primeiro; depois a que está no estoque dali, depois as que o caderno conhece (com `viu`, também as que ele já viu no chão de algum
    lugar). A chave em si também vale (quem digita é o Mestre), se é de matéria que ele leva, vê ou tem no caderno: a de outra é recusada como nome que não existe. [] se não é matéria de nome"""
    t = raso(' '.join(palavras) if isinstance(palavras, (list, tuple)) else palavras); p = E['gente'].get(pid) or {}; carga = p.get('carga') or {}
    n = next((k for k in MAT if raso(k) == t.partition(':')[0]), None)
    if n and (':' not in t or t.partition(':')[2] == str(MAT[n]['cat'])) and sabe_que_ha(E, p, n): return [chave(n)]
    est = (E['lugares'].get(p.get('lugar')) or {}).get('estoque') or {}
    L = quem_atende(E, p, t, [k for k in MAT if _ha_aqui(E, p, k) or conhece(p, k) or viu and viu_nalgum(p, k)])
    return [chave(k) for k in sorted(L, key=lambda k: (-carga.get(chave(k), 0), -est.get(chave(k), 0), k))]


def para_digitar(n, p): return nome_na_tela(n, p).partition(' (')[0]      # o nome da tela, sem o que ela explica entre parênteses
def leva_diz(E, pid):
    """o que ele leva de matéria de nome, cada uma pelo nome que se digita: o fim de toda recusa que não achou a matéria dita"""
    p = E['gente'][pid]; L = list(dict.fromkeys(para_digitar(b.partition(':')[0], p) for b, q in sorted((p.get('carga') or {}).items()) if q >= 1 and reg(b)))
    return f"{p['nome']} leva: {', '.join(L)}." if L else f"{p['nome']} não leva matéria de nome nenhuma."


def como_disse(txt): return ' '.join(str(txt).partition(':')[0].replace('-', ' ').replace('_', ' ').split())      # o nome recusado, repetido como ele o disse: a chave dentro da frase viraria, na tela, a cara de uma coisa que ele nunca viu


def _bem(E, pid, texto, levar=True, viu=False):
    """(comando) a matéria dita: o NOME, ou uma frase de erro. `levar`: tem de estar na carga"""
    L = qual(E, pid, texto, viu)
    if not L: sys.exit(f'não há "{como_disse(texto)}" entre as matérias de nome que ele leva, vê ou conhece. {leva_diz(E, pid)} Nada mudou.')
    if levar:
        L = [c for c in L if (E['gente'][pid].get('carga') or {}).get(c, 0) >= 1] or sys.exit(f"{E['gente'][pid]['nome']} não leva {para_digitar(L[0].partition(':')[0], E['gente'][pid])}. {leva_diz(E, pid)} Nada mudou.")
    return L[0].partition(':')[0]


# ---------- a peça ----------
def _forma(peca): return peca.get('familia') or peca.get('material') or peca.get('forma') or peca.get('oficio')


def entra(tipo, forma, nome):
    """onde a matéria entra na peça: (a parte, quantas unidades quando não é a quantia da receita, se troca o comum da receita). Do Único para cima, sempre 1"""
    r = MAT[nome]; b = r['base']; n = 1 if r['cat'] >= 4 else next((q for q, L in TM.QUANTO.items() if tipo in L or forma in L), 2)
    troca = {'metal': True, 'madeira': True, 'couro': tipo == 'armadura' and forma == 'couro', 'osso': tipo in ('amuleto', 'foco')}.get(b, False)
    return TM.PARTE[b], n, troca


def cat_sabida(E, pid, n):
    """a categoria que esta pessoa SABE desta matéria: a que lhe disseram, a do risco na pedra, a que a ferramenta que canta diz; None: ninguém lhe disse, e a tela não pode contar"""
    p = E['gente'].get(pid); pg = pagina(p, f'mat/{n}')
    return pg.get('c', MAT[n]['cat']) if pg else pagina(p, f'mat/{n}@risco').get('c') or (MAT[n]['cat'] if 'som' in colhe(E, pid) else None)


def nega(peca, nome, cat=True):
    """o porquê de esta matéria não servir a esta peça, ou None. `cat=False`: sem olhar a categoria (quem só pergunta, e não a sabe)"""
    r = MAT[nome]; t = peca['tipo']; N = r['nega']
    if cat and peca['cat'] != r['cat']: return 'esta matéria não assenta numa obra desta categoria'
    if nome in TM.SO_SAGA: return 'ninguém vivo sabe por onde se começa a trabalhar isto'
    if t == 'foco' and 'foco' in N or t in ('armadura', 'escudo', 'amuleto') and 'veste' in N or t == 'arma' and 'corte' in N and peca.get('familia') not in ('maça', 'martelo', 'malho'): return 'mole ou bravo demais: esta matéria não serve para esta peça'
    if r['base'] == 'peçonha' and t not in ('arma', 'armadura', 'escudo', 'amuleto'): return 'peçonha é banho de arma, de veste ou de amuleto'
    return None


def dose(it):
    """a dose do defeito próprio da peça: a do trato ao nascer (0, 0.5, 1 ou 2); a que não diz (a do mundo, a achada) é 1. O que o cuidado e a têmpera mudam chega pela vista e pela ficha"""
    t = (it or {}).get('trato'); r = (it or {}).get('ramo') or {}
    if r.get('tirado') == 'defeito': return 0
    d = t.get('d', 1) if isinstance(t, dict) else 1
    return d / 2 if (it or {}).get('tempera') and it['tempera'] == (MAT.get(it.get('materia_de')) or {}).get('essencia') else d


def cobra(it):
    """o NOME de quem o CORPO da peça cobra, ou None: a matéria dela; no casamento de distantes, ninguém (quem cobra é a alma: `alma`)"""
    n = (it or {}).get('materia_de'); return n if n in MAT and it.get('liga') != 'casa-distante' else None


def alma(it):
    """a ALMA do casamento vista como peça à parte, para a conta do que ela cobra (inteiro, sem trato que o abrande), ou None. O registro dela no mundo é o da peça com um til (`peca/IID~`): as datas
    da alma e as do corpo não se misturam. `dele`: a peça de verdade"""
    a = (it or {}).get('defeito_de')
    if a not in MAT or it.get('liga') not in ('casa-vizinha', 'casa-distante', 'casa-oposta'): return None
    return dict(it, id=f"{it.get('id') or it.get('nome')}~", dele=it.get('id'), materia_de=a, trato=None, liga=None, liga_de=None, defeito_de=None, ramo=None, tempera=None)


def cobradores(it):
    """quem cobra defeito nesta peça: [a peça (o corpo)] e [a alma, vista por `alma`]"""
    a = alma(it); return ([it] if cobra(it) else []) + ([a] if a else [])


def peso_da_voz(it, e, r):
    """(áreas 5 e 6) quanto vale a voz `e` da peça na rodada `r`: 1, metade ou 0. materiais_mundo.peso_da_voz: a alma do casamento não fala sempre"""
    f = _da('peso_da_voz'); return f(it, e, r) if f else 1


def vozes(it): f = _da('vozes'); return f(it) if f else None
def colhe(E, pid): f = _da('colhe'); return (f(E, pid) or {}) if f else {}


def _oc(E): return (E.get('mundo') or {}).get('oculto') or {}
def da_peca(E, iid): return _oc(E).get(f'peca/{iid}') or {}
def mm(p, k): return ((p or {}).get('marca') or {}).get(f'mat.{k}')
def mef(pid, k, v): return ['pessoa', pid, f'marca.mat.{k}', 'poe', v]      # as datas e os estados que o trato e o defeito leem: um campo por coisa
def pe(iid, campo, v): return ['mundo', 'oculto', f'peca/{iid}.{campo}', 'poe', v]      # um campo só do registro da peça: dois módulos no mesmo evento não se apagam


def _como_esta(E, it):
    """o que o mundo diz desta peça agora: {d, gasto, materia_de, liga, liga_de, segunda, segunda_n, cat...} (só o que muda a leitura dela)"""
    import materiais_defeito as X
    iid = it.get('id'); r = da_peca(E, iid); hoje = E['relogio']['dia']; out = {}; n = cobra(it)
    t = r.get('tempera')
    if t: out.update(segunda=t.get('ess') if isinstance(t, dict) else t, segunda_n=t.get('n', 1) if isinstance(t, dict) else 1, tempera=t.get('ess') if isinstance(t, dict) else t)
    if r.get('ramo'): out['ramo'] = r['ramo']
    if r.get('segunda') and not t:
        if r.get('face') == r['segunda']: out.update(segunda=r['segunda'], segunda_n=2, materia_de=None, liga=None, liga_de=None, outra=True)
    ad = r.get('alma_dorme')
    if isinstance(ad, int) and ad > hoje: out.update(liga=None, liga_de=None)
    out['d'] = 0 if out.get('outra') else dose(dict(it, **out)) if n else 0
    if n == 'ferro-ouriço' and out['d'] and r.get('conhece') and it.get('dono') and r['conhece'] != it['dono']: out['d'] = 2      # ele conhece outra mão
    if r.get('forro'): out['d'] = out['d'] / 2
    if (a := r.get('mao2')) and a.get('k') == 'avesso' and a.get('op') and (it.get('dur') or [1])[0] > 0: out['d'] = 0; out['cat'] = {6: 4, 5: 4, 4: 2, 3: 2}.get(it.get('cat', 0), 0)      # (variedade) o Avesso: o defeito se cala, o poder desce um nível
    q = r.get('calma')
    if q and (q[0] is None or q[0] >= hoje):
        out['d'] = 0
        if q[1]: out['gasto'] = True
    if r.get('dobro') and out['d']: out['d'] = 2
    d = r.get('dorme')
    if d and (not isinstance(d, int) or d > hoje): out['gasto'] = True
    if r.get('muda') is True: out['gasto'] = True      # (variedade) área 9: a peça que emudeceu na barganha (o número de dia, da Fiandeira, é outra coisa)
    if n and not out.get('outra') and X.dorme_agora(E, it, n, r): out['gasto'] = True
    v = X.fase(E, it, r) if n and MAT[n]['vivo'] else None
    if v == 'dorme': out['gasto'] = True
    elif v == 'murcha': out['cat'] = {6: 4, 5: 4, 4: 2, 3: 2}.get(it['cat'], 0)
    a = None if out.get('outra') or 'liga' in out else alma(it)
    if a:      # o que a alma cobra pode calar a peça: no de distantes, a voz do corpo; nos outros, só a dela
        y = _como_esta(E, a)
        if y.get('gasto'): out.update({'gasto': True} if it['liga'] == 'casa-distante' else {'liga': None, 'liga_de': None})
        elif 'cat' in y and it['liga'] == 'casa-distante': out['cat'] = y['cat']
    o = sys.modules.get('oficina_viva')
    if o and hasattr(o, 'sem_cuidado') and iid and o.sem_cuidado(E, iid): out['sem_cuidado'] = True
    return out


def vista(E, it, f=None):
    """uma CÓPIA da peça, só para a conta das essências (nunca para dado nem proteção), com o que mudou depois de nascida: o segundo poder que fala, a têmpera, o sono, o murchar, o descuido.
    Na luta não há mundo: com `f`, lê o que ficha.gente escreveu nele (e o que os defeitos mudaram)"""
    if not isinstance(it, dict): return it
    q = ((f or {}).get('materia') or {}).get(it.get('id') or it.get('nome'))
    if q is None: q = _como_esta(E, it) if E is not None and it.get('id') else {}
    return dict(it, **{k: v for k, v in q.items() if k in ('gasto', 'materia_de', 'liga', 'liga_de', 'segunda', 'segunda_n', 'cat', 'sem_cuidado', 'tempera', 'ramo')})


# ---------- o que se sabe ----------
def pag(E, pid, k, t, **x):
    """os efeitos que escrevem uma página com o que o código lê junto (f, c, r); nada, se já está escrita"""
    if pagina(E['gente'][pid], k): return []
    return [['pessoa', pid, f'marca.caderno.{k}', 'poe', dict(d=E['relogio']['dia'], t=t, **x)]]


def _reescreve(E, pid, k, t, **x): return [['pessoa', pid, f'marca.caderno.{k}', 'poe', dict(d=E['relogio']['dia'], t=t, **x)]]


def lados(p, n):
    """os lados do trato que a pessoa conhece: 'ab', 'a' ou ''. Quem não conhece nenhum trabalha às cegas"""
    return 'ab' if pagina(p, f'mat/{n}@trato') else 'a' if pagina(p, f'mat/{n}@a') else ''


def rotulo(n):
    """o que a essência é, em palavras de caderno"""
    e = MAT[n]['essencia']; return f"{ES.nome(e).lower()}: {TE.E[e]['verbo'].lower()}"


def ensina_ef(E, pid, n, trato=False, c=None):
    """os efeitos de saber o que a matéria é (e o jeito dela, com `trato`). `c`: a categoria que lhe disseram, se mentiram"""
    r = MAT[n]; k = f'mat/{n}'; q = r['cat'] if c is None else c; x = {} if q == r['cat'] else dict(c=q)
    ef = pag(E, pid, k, f"{r['nome']}, {cat_diz(r['nome'], q)}: {rotulo(n)}", **x)
    return ef + (_trato_ef(E, pid, n) if trato else [])


def _trato_ef(E, pid, n):
    t = MAT[n]['trato']
    if not t: return pag(E, pid, f'mat/{n}@defeito', f"{_chama(E, pid, n)}, o que cobra: {defeito_diz(n)}")      # a liga já passou pelo fogo: não tem jeito, e cobra como as outras
    return pag(E, pid, f'mat/{n}@trato', f"{_chama(E, pid, n)}, o jeito: {t['t']}. a) {t['a'][0]}; b) {t['b'][0]}") + pag(E, pid, f'mat/{n}@defeito', f"{_chama(E, pid, n)}, o que cobra: {defeito_diz(n)}")


def defeito_diz(n):
    v = TM.VIVOS.get(n); return f"é viva: pede {v['pede']} a cada {v['k']} dias; sem isso, {v['queixa']}" if v else MAT[n]['defeito']


def _chama(E, pid, n): return nome_na_tela(n, E['gente'].get(pid))


def candidatas(p, n):
    """as essências que o que está no caderno ainda deixa possíveis: a família do risco e as relações das contra-provas com matéria conhecida. [] quando as contas brigam: alguém mentiu, ou o risco errou"""
    S = list(TE.E_ORDEM); q = pagina(p, f'mat/{n}@risco')
    if q: S = [e for e in S if ES.familia(e) == q['f']]
    for k, v in (((p or {}).get('marca') or {}).get('caderno') or {}).items():
        if not v or not k.startswith('comb/') or not v.get('r'): continue
        a, _, b = k[5:].partition('+')
        if n not in (a, b): continue
        o = b if a == n else a
        if o not in MAT or o == n or not conhece(p, o): continue
        S = [e for e in S if relacao_de(e, MAT[o]['essencia']) == v['r']]
    return S


def relacao_de(a, b): return 'igual' if a == b else 'oposta' if ES.oposta(a) == b else 'vizinha' if ES.familia(a) == ES.familia(b) else 'distante'
def relacao(a, b): return relacao_de(MAT[a]['essencia'], MAT[b]['essencia'])


def _fecha_conta(E, pid, n):
    """depois de cada prova: sobrou uma essência só? Então ele sabe o que é (evento próprio). Devolve as linhas"""
    import estado
    p = E['gente'][pid]
    if conhece(p, n): return []
    S = candidatas(p, n)
    if not S:
        ef = [['pessoa', pid, f'marca.caderno.mat/{n}@risco', 'poe', None]] if pagina(p, f'mat/{n}@risco') else []
        if ef: estado.aplica(E, 'estudar', ef, onde=p['lugar'], quem=[pid], texto=f"{p['nome']} risca do caderno uma conta que não fecha")
        return ['As contas não fecham: a pedra disse uma coisa e a contra-prova desmente. O risco estava errado, e saiu do caderno.']
    if len(S) > 1: return [f"Restam {len(S)} possibilidades: {', '.join(ES.nome(e).lower() for e in S)}."] if len(S) <= 4 else []
    antes = _chama(E, pid, n); estado.aplica(E, 'estudar', ensina_ef(E, pid, n), onde=p['lugar'], quem=[pid], texto=f"{p['nome']} descobre o que é a matéria que o intrigava")
    return [f"Só pode ser uma coisa. O que ele chamava de {antes} é {_chama(E, pid, n)}: {rotulo(n)}."]


def _mao_de(p, b):
    m = p.get('maestria'); m = m if isinstance(m, dict) else {}
    return max(m.get(o, 0) for o in TM.OFICIO_DA_BASE[b])


def _aplica(E, pid, tipo, ef, texto):
    import estado
    return estado.aplica(E, tipo, ef, onde=estado.onde(E, pid), quem=[pid], texto=texto) if ef else None


def _pede_marco(E, pid):
    import estado
    if not G.vale(E): sys.exit('este mundo ainda não recebeu a etapa da variedade')
    p = E['gente'].get(pid) or sys.exit(estado.falta_pessoa(pid))
    if p['estado'] != 'vivo': sys.exit(estado.morte_diz(E, p))
    return p


def _gasta(n, q=1, pid='eu'): return ['pessoa', pid, f'carga.{chave(n)}', 'soma', -q]


# ---------- as provas do desconhecido ----------
def olha(E, pid, bem):
    import estado
    p = _pede_marco(E, pid); n = _bem(E, pid, bem, levar=False, viu=True); r = MAT[n]; L = [f"{_chama(E, pid, n)}: {r['base']}."]; onde = [k[6:].partition('@')[0] for k, v in ((p.get('marca') or {}).get('caderno') or {}).items() if v and k.startswith('lugar/') and k.endswith(f'@{n}')]
    if onde: L.append('Ele viu: ' + ', '.join(f"{estado.em(E, l)} [{l}]" for l in onde if l in E['lugares']) + '.')
    if conhece(p, n): L.append(f"O que é: {rotulo(n)}. {r['sobre']}" + (f" ({f(n)})" if (f := _da('espera_diz')) and f(n) else ''))
    elif 'som' in colhe(E, pid): L.append(f"A ferramenta que canta diz a categoria: {T.CATS[r['cat']]}.")
    else:
        S = candidatas(p, n); L.append('O que é por dentro: ' + (' ou '.join(ES.nome(e).lower() for e in S) if len(S) <= 4 else '?') + '.')
    q = lados(p, n); t = r['trato']
    if not t: L.append('O jeito de trabalhar: nenhum. Já passou por um cadinho: é liga, e vai à obra como o que se vê.')
    else: L.append('O jeito de trabalhar: ' + ('? (o fogo mostra, ou quem conhece conta)' if not q else ' · '.join(f"{x}) {lado_diz(E, pid, n, x)}" for x in q)) + ('' if q != 'a' else ' · b) ?'))
    L.append('O que cobra: ' + (defeito_diz(n) if pagina(p, f'mat/{n}@defeito') else '?') + (f". Cala-se com: {r['anula']}." if pagina(p, f'mat/{n}@defeito') and not r['vivo'] else ''))
    us = [u for u in USOS if pagina(p, f'mat/{n}@{u}')]
    L += [f"Na {u}: {pagina(p, f'mat/{n}@{u}')['t']}" if u != 'foco' else f"No foco: {pagina(p, f'mat/{n}@{u}')['t']}" for u in us]
    if conhece(p, n): L += [f"Só ela: {r['so_ele']}." for _ in [0] if r['so_ele']] + [f"Na mão, sem forja: {r['na_mao']}." for _ in [0] if r['na_mao']] + [f"Quem quer: {r['quer']}."]
    return '\n'.join(L)


def risca(E, pid, bem, outra=False):
    """1 bloco leve: a categoria e a família de cada matéria que se vê igual a esta. O dado de cada uma rola uma vez"""
    import ato, estado, teste
    p = _pede_marco(E, pid); n = _bem(E, pid, bem); hoje = E['relogio']['dia']; carga = p.get('carga') or {}; feito = mm(p, 'risco') or {}
    todas = [n] if conhece(p, n) else [k for k in MAT if MAT[k]['visto'] == MAT[n]['visto'] and carga.get(chave(k), 0) >= 1 and not conhece(p, k)]
    if conhece(p, n) and pagina(p, f'mat/{n}').get('c') is None: sys.exit(f"{para_digitar(n, p)}: o risco já não tem nada a dizer, a categoria e a família ele sabe. Nada mudou.")
    if todas and not outra and all(pagina(p, f'mat/{k}@risco') for k in todas): sys.exit(f"{para_digitar(n, p)}: já riscou, e o que a pedra disse está no caderno (`materiais.py olha`). Riscar de novo gasta 1 bloco, e só serve para desconfiar dela: `materiais.py risca {para_digitar(n, p)} outra vez`. Nada mudou.")
    todas = [k for k in todas if feito.get(k) != hoje] or sys.exit('a pedra já disse hoje o que tinha a dizer: amanhã. Nada mudou.')
    fez, pq = ato.passa(E, pid, 1, 'estudar', esforco='leve', texto=f"{p['nome']} risca metal na pedra", uso='estudo')
    if not fez: return f'não houve bloco para isto{": " + pq if pq else ""}'
    L = [f"{p['nome']} risca {estado.tantos(len(todas), 'lasca', 'lascas')} na pedra de toque." + (' O que parecia um monte só são montes diferentes.' if len(todas) > 1 else '')]; luz = 'luz' in colhe(E, pid)
    for k in todas:
        r = MAT[k]; p = E['gente'][pid]; contra = TM.RISCA[0] + TM.RISCA[1] * r['cat']
        x = teste.rola(E, 'o risco na pedra', 'Percepção', contra, mais=_mao_de(p, r['base']), quem=pid, oculto=True); falta = contra - x['total']; f = familia(k); erro = False
        ef = [mef(pid, 'risco', {**{q: d for q, d in (mm(p, 'risco') or {}).items() if d == hoje}, k: hoje})]
        if not x['passou'] and falta >= TM.RISCA_ERRA and not luz:
            erro = True; f = estado.sorte(E, f'materiais|risco|{pid}|{k}').choice([y for y in TE.FAMILIAS if y != f])
        elif not x['passou']:
            _aplica(E, pid, 'estudar', ef, f"{p['nome']} riscou e não leu"); L.append('O risco não diz nada que se possa jurar.'); continue
        mentia = pagina(p, f'mat/{k}').get('c')
        ef += _reescreve(E, pid, f'mat/{k}@risco', f"{MAT[k]['visto']}, no risco: {cat_diz(MAT[k]['visto'], r['cat'])}, da família {_da_familia(f)}", f=f, c=r['cat'], **({'x': 1} if erro else {}))
        if mentia is not None: ef += _reescreve(E, pid, f'mat/{k}', f"{r['nome']}, {cat_diz(r['nome'], r['cat'])}: {rotulo(k)}"); L.append('A categoria que lhe disseram era mentira.')
        _aplica(E, pid, 'estudar', ef, f"{p['nome']} lê o risco na pedra")
        if erro: E['turno']['notas'].append(f"(só o Mestre) o risco de {p['nome']} saiu ERRADO: a família de {k} é {familia(k)}, e o caderno diz {f}")
        L.append(f"{MAT[k]['visto']} ({_sinal(r)}): {cat_diz(MAT[k]['visto'], r['cat'])}, da família {_da_familia(f)} ({', '.join(ES.nome(e).lower() for e in TE.FAMILIAS[f])}).")
        L += _fecha_conta(E, pid, k)
    return '\n'.join(L)


def prova(E, pid, bem):
    """o fogo: 1 unidade e 1 bloco de forja; o jeito (os dois lados) e o defeito, sem dado. E o acidente da família dela, às vezes"""
    import ato, estado, oficio
    p = _pede_marco(E, pid); n = _bem(E, pid, bem); lid = estado.presente(E, pid, 'usar o fogo da oficina')['lugar']
    if oficio.banca(E, lid, 'forja') is None: sys.exit('a prova do fogo pede uma forja, e aqui não há. Nada mudou.')
    if not MAT[n]['trato']: sys.exit('esta já passou por um cadinho: é liga, e o fogo não tem jeito nenhum a mostrar. O que ela cobra, diz quem a fez, ou quem a conhece. Nada mudou.')
    if lados(p, n) == 'ab' and pagina(p, f'mat/{n}@defeito'): sys.exit('o fogo não tem mais o que mostrar desta matéria. Nada mudou.')
    q = pagina(p, f'mat/{n}@risco'); certa = conhece(p, n) or q.get('f') == familia(n); ch = TM.ACIDENTE_CHANCE[1 if certa else 0]
    fez, pq = ato.passa(E, pid, 1, 'forjar', esforco='leve', texto=f"{p['nome']} põe uma lasca no fogo", mais=lambda i: [_gasta(n, 1, pid)], uso=('bancada', 'forja'))
    if not fez: return f'não houve bloco para isto{": " + pq if pq else ""}'
    t = MAT[n]['trato']; _aplica(E, pid, 'estudar', _trato_ef(E, pid, n), f"{p['nome']} aprende no fogo como se trabalha a matéria")
    L = [f"O fogo mostra ({t['t']}):", *(f"  {x}) {lado_diz(E, pid, n, x)}" for x in 'ab'), f"O que ela cobra: {defeito_diz(n)}."]
    if estado.sorte(E, f'materiais|acidente|{pid}|{n}').random() < ch: L.append(acidente(E, pid, n))
    return '\n'.join(L)


def acidente(E, pid, n):
    """o que a família da matéria faz com quem erra a mão (a prova do fogo; o cadinho também o chama). Aplica e devolve a linha"""
    import ato, estado
    f = familia(n); p = E['gente'][pid]; carga = (p.get('carga') or {}).get(chave(n), 0); ef = []; t = TM.ACIDENTE[f].partition(' (')[0] if f == 'céu' else TM.ACIDENTE[f]
    if f == 'céu': ef = cobica_ef(E, pid, n)
    elif f == 'fundo':
        it = next((x for x in sorted(E['itens']['itens'].values(), key=lambda x: -x['cat']) if x.get('dono') == pid and x['tipo'] == 'ferramenta' and x.get('oficio') == 'forja' and x['dur'][0] > 0), None)
        if it: ef = [['item', it['id'], 'dur', 'soma', -2]]
        else: ef = [['pessoa', pid, 'cansaco', 'soma', 1]]; t = 'trinca e salta: por sorte, só o susto (+1 de cansaço)'
    elif f == 'brasa': ef = [['ferida', pid, 'abre', 'braços', False]]
    elif f == 'brejo': ef = [['pessoa', pid, 'cansaco', 'soma', 2], mef(pid, 'fumo', estado.agora(E))]
    elif f in ('véu', 'fado'):
        if carga >= 1: ef = [_gasta(n, 1, pid)]
        if f == 'fado': ato.passa(E, pid, 1, 'esperar', texto=f"{p['nome']} perde um bloco que não lembra", para=False)
    _aplica(E, pid, 'forjar', ef, f"a oficina de {p['nome']} tem um acidente")
    return f'ACIDENTE: {t}.'


def passou(E, de, it, para): f = _da('passou'); return f(E, de, it, para) if f else []      # a peça mudou de mão: uma palavra dada se quebrou?
def vendeu_bem(E, pid, bens, lid): f = _da('vendeu_bem'); return f(E, pid, bens, lid) if f else ([], '')      # (mercado.vender) a matéria vendida solta quebra a palavra dada?
def cat(n): return (TM.MATERIAL.get(n) or {}).get('cat', 3)      # a categoria da matéria de nome, para quem é de fora da área (terras)
def cobica_ef(E, pid, n, q=1): f = _da('cobica_ef'); return f(E, pid, n, q) if f else []      # quanta gente sabe o que ele tem: a conta é da outra metade da área


def confronta(E, pid, bem, outro):
    """a contra-prova: 1 de cada, sem dado; a relação exata entre as duas. Igual ou oposta entrega a essência, se a outra é conhecida"""
    p = _pede_marco(E, pid); a = _bem(E, pid, bem); b = _bem(E, pid, outro)
    if a == b: sys.exit('são a mesma matéria: não há o que confrontar. Nada mudou.')
    k = 'comb/' + '+'.join(sorted((a, b)))
    if pagina(p, k).get('r'): sys.exit(f"essas duas ele já confrontou: {REL[pagina(p, k)['r']]}. Nada mudou.")
    if not conhece(p, a) and not conhece(p, b): sys.exit('uma das duas tem de ser conhecida: sem isso a contra-prova não responde nada. Nada mudou.')
    r = relacao(a, b); d = [_chama(E, pid, x) for x in (a, b)]
    _aplica(E, pid, 'estudar', [_gasta(a, 1, pid), _gasta(b, 1, pid)] + _reescreve(E, pid, k, f'{d[0]} com {d[1]}: {REL[r]}', r=r), f"{p['nome']} põe duas matérias uma contra a outra")
    return '\n'.join([f'{d[0]} com {d[1]}: {REL[r]}.'] + [x for n in (a, b) for x in _fecha_conta(E, pid, n)])


def sabe_dele(E, pid, n):
    """esta pessoa conhece esta matéria? A gente de `sabe`, sempre; quem tem mão 4 no ofício da base, por uma chance fixa nela; o jogador, pelo caderno"""
    import estado
    p = E['gente'][pid]; r = MAT[n]
    if p.get('jogador'): return conhece(p, n)
    pp = p.get('papel') or p.get('oficio') or ''
    if any(pp == x or x.startswith(pp + ' ') and _povo_de(p) in x for x in r['sabe'] if pp): return True
    if _mao_de(p, r['base']) < TM.SABE_MAO: return False
    ch = TM.SABE[min(r['cat'], 6)] + (TM.SABE_MESTRE if _mao_de(p, r['base']) >= 8 else 0)
    l = E['lugares'].get(p['lugar']) or {}; perto = [p['lugar']] + list(l.get('vizinhos') or [])
    if any(((E['lugares'].get(x) or {}).get('veios_teto') or {}).get(n) for x in perto): ch *= 2
    return estado.sorte_fixa(E, f'materiais|sabe|{pid}|{n}').random() < ch


def _povo_de(p): q = p.get('povo'); return (q.get('povo') if isinstance(q, dict) else q) or 'humano'


def _preco_comum(base, c):
    """o que vale a unidade de uma matéria sem nome desta base e categoria (do Épico para cima não há loja: a conta das de nome)"""
    import tabelas_mercado as TC, tabelas_materiais_mundo as W
    return TC.base(f'{base}:{c}') or W.PRECO_ALTO[c] * W.PRECO_PARTE[base]


def pergunta(E, pid, quem, bem, favor=False, paga_=True):
    """quem conhece conta o que é e como se trabalha, por prata ou favor. Sem `paga_` (o comando sem a palavra `paga`), só diz o preço: nada se cobra sem aviso"""
    import estado, gente
    p = _pede_marco(E, pid); n = _bem(E, pid, bem, levar=False); r = MAT[n]
    if quem not in E['gente'] or quem == pid: sys.exit(f'não há a quem perguntar: "{quem}". Nada mudou.')
    q = E['gente'][quem]; lid = p['lugar']
    if q['estado'] != 'vivo' or estado.onde(E, quem) != estado.onde(E, pid): sys.exit(f"{q['nome']} não está aqui. Nada mudou.")
    if cheia(p, n): sys.exit('disso ele já sabe tudo o que se pergunta. Nada mudou.')
    if not sabe_dele(E, quem, n):
        o = next((x['nome'] for k, x in sorted(E['gente'].items()) if k not in (pid, quem) and x['estado'] == 'vivo' and x.get('lugar') == lid and not x.get('jogador') and sabe_dele(E, k, n)), None)
        ofs = sorted({x for x in r['sabe'] if x not in ('livro',)})
        return f"{q['nome']} vira na mão, cheira, e devolve: não conhece." + (f" \"Pergunte a {o}.\"" if o else f" \"Isso é coisa de {estado.sorte_fixa(E, f'materiais|indica|{quem}|{n}').choice(ofs)}.\"" if ofs else '') + ' Nada foi cobrado.'
    import tabelas_mercado as TC
    sabe = cat_sabida(E, estado.eu(E) or pid, n) is not None; pr = lambda b: max(2, round((TC.base(b) or 400) * (.5 if r['cat'] >= 3 else 1)))
    paga = 0 if favor else min(TM.PERGUNTA_ATE, pr(chave(n))) if sabe else TM.PERGUNTA_ATE      # sem o risco, o preço é um só: o que o outro pede não pode dizer a categoria
    if favor:
        if gente.opiniao(E, quem, pid)[0] < 3: sys.exit(f"{q['nome']} não faz favor desses a quem mal conhece: a resposta custa prata. Nada mudou.")
    elif not paga_: return f"{q['nome']} vira na mão, e conhece. Pela resposta, pede {paga} de prata{'' if sabe else ' (de quem nem leu o risco na pedra, cobra o que quer)'}: `materiais.py pergunta {quem} {para_digitar(n, p)} paga`. Quem lhe deve ou lhe quer bem conta por favor: `materiais.py pergunta {quem} {para_digitar(n, p)} favor`. Nada foi cobrado."
    elif p['moedas'] < paga: sys.exit(f"{q['nome']} pede {paga} de prata pela resposta; {p['nome']} tem {p['moedas']} (ou peça como favor: `materiais.py pergunta {quem} {para_digitar(n, p)} favor`). Nada mudou.")
    mente = gente.ganancia(E, quem)[0] in ('prata', 'peça') and gente.opiniao(E, quem, pid)[0] < 5 and r['cat'] >= 2 and not favor and cat_sabida(E, pid, n) is None      # a quem já leu o risco não se mente a categoria
    ef = ([['pessoa', pid, 'moedas', 'soma', -paga], ['pessoa', quem, 'moedas', 'soma', paga]] if paga else []) + cobica_ef(E, pid, n)
    ef += [['pessoa', pid, f'marca.caderno.mat/{n}@risco', 'poe', None]] if conhece(p, n) is False and pagina(p, f'mat/{n}@risco').get('x') else []
    if favor: ef += gente.lembra(E, quem, pid, 'devo-lhe eu: contou-me o que era uma matéria', -1)
    ef += ensina_ef(E, pid, n, trato=not mente, c=r['cat'] - 1 if mente else None)
    antes = _chama(E, pid, n); _aplica(E, pid, 'fala', ef, f"{p['nome']} pergunta a {q['nome']} por uma matéria")
    L = [f"{q['nome']}" + (f" recebe {paga} de prata e" if paga else '') + f" diz o que é {_artigo(antes)} {antes}: {_chama(E, pid, n)}, {rotulo(n)}."]
    if mente:
        E['turno']['notas'].append(f"(só o Mestre) {q['nome']} MENTIU sobre {n}: é {T.CATS[r['cat']]}, disse {T.CATS[r['cat'] - 1]}, e quer para si. O risco na pedra desmente")
        L.append(f"\"Coisa pequena. Eu fico com ela, se quiser: {max(1, round(_preco_comum(r['base'], r['cat'] - 1) * TM.OFERTA_DE_MENTIROSO))} de prata cada.\" Do jeito de trabalhar, não fala.")
    else: L += [f"O jeito ({t['t']}): a) {lado_diz(E, pid, n, 'a')}; b) {lado_diz(E, pid, n, 'b')}." for t in [r['trato']] if t] + [f"O que cobra: {defeito_diz(n)}."] * (not r['trato']) + [f"Onde: {', '.join(r['onde']) or ('sai do cadinho' if r['de'] == 'liga' else 'só de bicho')}. Quem quer: {r['quer']}."]
    return '\n'.join(L)


def pergunta_nome(E, pid, quem, bem):
    """o nome que a matéria pede (de quem ela foi, de quem morreu ali): quem é dali e não lhe quer mal conta, em 1 bloco de conversa"""
    import ato, estado, gente, nomes
    p = _pede_marco(E, pid); n = _bem(E, pid, bem, levar=False)
    if not (n == 'roseira-da-penha' or MAT[n]['trato'] and any((MAT[n]['trato'][s][1].get('pede') or {}).get('nome') for s in 'ab')): sys.exit('esta não pergunta nome nenhum. Nada mudou.')
    if pagina(p, f'mat/{n}@nome'): sys.exit('esse nome ele já sabe. Nada mudou.')
    if quem not in E['gente'] or not _presente(E, pid, quem): sys.exit('não está aqui a quem perguntar. Nada mudou.')
    q = E['gente'][quem]
    if gente.opiniao(E, quem, pid)[0] < 1: sys.exit(f"{q['nome']} não fala dos mortos dali com quem mal conhece. Nada mudou.")
    mortos = sorted(x['nome'] for x in E['gente'].values() if x['estado'] == 'morto'); r = estado.sorte_fixa(E, f'materiais|nome|{n}'); nome = r.choice(mortos) if mortos else r.choice(nomes.HUMANO_DADO)
    fez, pq = ato.passa(E, pid, 1, 'esperar', esforco='leve', texto=f"{p['nome']} ouve uma história de {q['nome']}")
    if not fez: return f'não houve bloco para isto{": " + pq if pq else ""}'
    _aplica(E, pid, 'fala', pag(E, pid, f'mat/{n}@nome', f"o nome que {_chama(E, pid, n)} pergunta: {nome}"), f"{q['nome']} diz um nome a {p['nome']}"); return f"{q['nome']} demora, e diz: {nome}. Foi ao caderno."


def estuda(E, pid, bem, uso):
    import ato, atributos
    p = _pede_marco(E, pid); n = _bem(E, pid, bem); r = MAT[n]; uso = next((u for u in USOS if raso(u) == raso(uso)), None) or sys.exit(f"estuda-se um uso: {', '.join(USOS)} (veio \"{uso}\"). Nada mudou.")
    if pagina(p, f'mat/{n}@{uso}'): sys.exit('esse uso ele já estudou. Nada mudou.')
    if uso == 'foco' and 'foco' in r['nega'] or uso == 'veste' and 'veste' in r['nega']: sys.exit('esta matéria não serve para isso: não há o que estudar. Nada mudou.')
    import vestes      # (variedade) o que o código FAZ neste uso (a área das vestes); sem regra, recusa antes de gastar matéria e bloco
    da_area = vestes.texto_uso(r['essencia'], uso, ES.nivel(r['cat'])) if uso in ('veste', 'foco', 'ferramenta') else None
    if da_area == '': sys.exit('nisso esta matéria não mostra nada: não há o que estudar. Nada mudou.')
    b = atributos.estudo(E, pid, TM.ESTUDA_BLOCOS * r['cat']); m = mm(p, 'estudo') or {}; ja = m.get(f'{n}@{uso}', 0); falta = max(1, b - ja)
    ef0 = lambda i: [_gasta(n, 1, pid)] if i == 0 and not ja else []
    fez, pq = ato.passa(E, pid, falta, 'estudar', esforco='leve', texto=f"{p['nome']} estuda uma matéria", mais=ef0, uso='estudo')
    p = E['gente'][pid]; est = dict(mm(p, 'estudo') or {})
    if fez < falta:
        if fez: est[f'{n}@{uso}'] = ja + fez; _aplica(E, pid, 'estudar', [mef(pid, 'estudo', est)], f"{p['nome']} para o estudo no meio")
        return f"{fez + ja} de {b} blocos de estudo" + (f'. PAROU: {pq}' if pq else '')
    est.pop(f'{n}@{uso}', None); e = r['essencia']; fr = _da('frase_coleta'); txt = fr(e, ES.nivel(r['cat'])) if uso == 'coleta' and fr else da_area or TE.E[e][uso][ES.nivel(r['cat']) - 1]      # na coleta, a frase do que a ferramenta faz de verdade
    ef = [mef(pid, 'estudo', est)] * bool(ja) + pag(E, pid, f'mat/{n}@{uso}', txt); L = [f"{'No' if uso == 'foco' else 'Na'} {uso}, {_chama(E, pid, n)}: {txt}"]
    feitos = sum(1 for u in USOS if pagina(p, f'mat/{n}@{u}')) + 1
    if r.get('segunda') and feitos >= 3 and not pagina(p, f'mat/{n}@dica'):
        d = f"há outra voz aqui embaixo: {TM.ACORDA[r['segunda']][2]}"; ef += pag(E, pid, f'mat/{n}@dica', f'{_chama(E, pid, n)}: {d}'); L.append(f'E uma coisa que não estava em livro: {d}.')
    _aplica(E, pid, 'estudar', ef, f"{p['nome']} aprende o que a matéria faz na peça")
    return '\n'.join(L + _fecha_conta(E, pid, n))


# ---------- o trato: a obra ----------
DO_JEITO = ('trato', 'liga', 'com', 'ligado', 'tom', 'jeito', 'promessa', 'gasta')      # as opções da obra que só existem com matéria de nome (oficio.main não usa nenhuma delas para mais nada): sem materia=, recusam-se


def _que_lado(r, dito):
    """trato=: a, b, meu, ou palavras do jeito, inteiras, que só um dos lados tenha (e uma delas, ao menos, de 3 letras). None: não dá para saber qual"""
    t = raso(dito)
    if t in ('a', 'b', 'meu'): return t
    P = {x: set(re.findall(r'\w+', raso(r['trato'][x][0]))) for x in 'ab'}; ws = set(re.findall(r'\w+', t)); L = [x for x in 'ab' if ws and ws <= P[x]]
    return L[0] if len(L) == 1 and any(len(w) >= 3 and w not in P['b' if L[0] == 'a' else 'a'] for w in ws) else None


def _sem_uso(d, r, op):
    """a opção que o jeito desta obra não usa: recusa-se antes de abrir, em vez de se engolir. None: todas servem (ou ele ainda não disse o jeito, e a obra vai pedir que diga)"""
    ditas = [k for k in ('com', 'ligado', 'tom', 'jeito', 'promessa') if k in op]; s = d.get('trato')
    if not ditas or r['trato'] and s in (None, 'meu'): return None
    if s == 'cego': return f"{ditas[0]}= é de quem sabe o jeito de trabalhar esta matéria, e ele não sabe. Tire o {ditas[0]}=. Nada mudou."
    pede, _, da = _tr(d); gente_ = bool(pede.get('com') or pede.get('sem_ajudante') or da.get('escolhe') == 'ligado' or da.get('marca') in ('par', 'dono:outro'))
    serve = dict(com=gente_, ligado=pede.get('com') == 'ligado' or bool(pede.get('nome')), tom=da.get('escolhe') == 'tom', promessa=da.get('escolhe') == 'promessa', jeito=False)
    x = next((k for k in ditas if not serve[k]), None)
    return f"{x}= não serve a este jeito de trabalhar: tire o {x}=. Nada mudou." if x else None


def na_peca(E, pid, peca, op):
    """(oficio.main) o que se disse na linha de comando vai dentro da peça da obra: materia=, trato=, com=, e o que o jeito escolhe. A alma da liga é da outra metade da área"""
    if not G.vale(E): return peca
    if 'materia' not in op:
        x = next((k for k in DO_JEITO if k in op), None)
        return sys.exit(f'{x}= só vale com materia=, e o nome da matéria. Nada mudou.') if x else peca
    p = E['gente'][pid]; n = _bem(E, pid, op['materia'], levar=False); d = dict(peca, materia_de=n)
    r = MAT[n]; L = lados(p, n)
    if 'trato' in op and not r['trato']: sys.exit('esta já passou por um cadinho: não tem jeito que se escolha. Tire o trato=. Nada mudou.')
    if 'trato' in op:
        t = _que_lado(r, op['trato']) or sys.exit(f'trato= pede a ou b, como `olha` os mostra (veio "{op["trato"]}"). Nada mudou.')
        if t == 'meu' and not pagina(p, f'jeito/{n}'): sys.exit("o jeito dele, desta matéria, ele ainda não escreveu: trato= pede a ou b. Nada mudou.")
        if t in ('a', 'b') and t not in L: sys.exit('este material pede um jeito que ele não sabe; do seu, sai mudo (sem trato=, a obra abre às cegas). Nada mudou.')
        d['trato'] = t
    elif r['trato'] and not L: d['trato'] = 'cego'
    if nao := _sem_uso(d, r, op): sys.exit(nao)
    for k in ('com', 'ligado'):
        if op.get(k): d[k] = op[k] if op[k] in E['gente'] else sys.exit(f'não há a pessoa "{op[k]}" ({k}=). Nada mudou.')
    for k in ('tom', 'promessa'):
        if op.get(k): d[k] = op[k]
    if op.get('gasta'):
        ids = list(dict.fromkeys(x for x in op['gasta'].split(',') if x)); d['gasta'] = ids
        if not _tr(d)[1].get('pecas_raras'): sys.exit('gasta= é do jeito que come peça sua, e este não come. Nada mudou.')
        if nao := next((f"{x} é a peça que o reforço pega: não se come a si mesma. Nada mudou." if x == op.get('reforca') else y for x in ids if x == op.get('reforca') or E['itens']['itens'].get(x, {}).get('dono') == pid and (y := _presa(E, x))), None): sys.exit(nao)
        if ruim := [x for x in ids if x not in _vao(E, pid, d)]: sys.exit(f'gasta=: {", ".join(ruim)} não serve para isto (`oficio.py pede` diz as que servem). Nada mudou.')
    if op.get('liga'):
        f = _da('na_peca') or sys.exit('o casamento de duas matérias ainda não existe neste mundo. Nada mudou.'); d = f(E, pid, d, op)
    return d


def _tr(peca):
    """(pede, custa, da) do lado do trato que a obra leva; vazios às cegas, sem trato, e na liga com nome"""
    r = MAT.get(peca.get('materia_de')) or {}; t = r.get('trato'); s = peca.get('trato')
    x = t[s][1] if t and s in ('a', 'b') else {}
    if s == 'meu': x = peca.get('meu') or {}      # (variedade) o terceiro jeito, escrito por ele (forja_alta.c_jeito)
    return x.get('pede') or {}, x.get('custa') or {}, x.get('da') or {}


_CUSTA_PROPRIO = ('blocos', 'materia', 'pv', 'pv_bloco', 'cansaco', 'receita', 'pecas_raras', 'bigorna', 'anos', 'encanto')


@G.em('obra.materia')
def _materia(mat, E, pid, peca):
    n = peca.get('materia_de')
    if n not in MAT: return None
    _, q, troca = entra(peca['tipo'], _forma(peca), n); r = MAT[n]; out = dict(mat); _, cu, _ = _tr(peca); base = r['base']
    if cu.get('receita'): out = {k: v + cu['receita'] for k, v in out.items()}
    L = [k for k in out if k.partition(':')[0] == base]
    if troca and L:
        k = max(L, key=lambda x: out[x]); q = (1 if peca['cat'] >= 4 else out[k]) if base == 'metal' else min(q, out[k])
        out[k] -= q
        if not out[k]: del out[k]
    if r.get('rende') == 'obra':      # a parte de quem tinha nome: uma só paga a matéria principal da obra, seja qual for a base
        q = 1; out = dict(mat); out.pop(max((k for k in out if ':' in k), key=lambda x: out[x], default=None), None); cu = {b: v for b, v in cu.items() if b not in ('materia', 'receita')}
    m = cu.get('materia'); q = math.ceil(q / 2) if m == 'metade' else q * 2 if m == 'dobro' else q + (m or 0)
    out[chave(n)] = q
    for b, v in cu.items():
        if b not in _CUSTA_PROPRIO and not b.endswith('_bloco'): out[b] = out.get(b, 0) + v
    return out


def _lugar_tem(E, lid, o_que):
    l = E['lugares'].get(lid) or {}
    if o_que == 'rio': return bool(l.get('rio')) or any(x in (l.get('nome') or '') for x in ('Ribeira', 'Águas', 'Rio'))
    if o_que == 'caverna': return l.get('habitat') == 'caverna' or l.get('tipo') in ('masmorra', 'sala', 'mina')
    if o_que == 'fora': v = l.get('oficina'); return l.get('tipo') not in ('sala', 'masmorra') and (v is None or not isinstance(v, (int, float)) or v <= 2)
    return False


def _presente(E, pid, q): import estado; return q in E['gente'] and q != pid and E['gente'][q]['estado'] == 'vivo' and estado.onde(E, q) == estado.onde(E, pid)


def _nao_pode(E, pid, o):
    """o que falta para abrir, e que o tempo não resolve sozinho: o porquê, ou None"""
    import estado, itens, oficio
    pc = o['peca']; n = pc['materia_de']; p = E['gente'][pid]; pede, cu, da = _tr(pc); hoje = E['relogio']['dia']; lid = o['lugar']; l = E['lugares'].get(lid) or {}
    sei = cat_sabida(E, pid, n) if p.get('jogador') and (o.get('previa') or not o.get('id') and o.get('quem')) else pc['cat']      # a pergunta não conta a categoria de graça; e a obra não abre com matéria que ele não riscou
    if sei is None and not o.get('previa'): return 'ele não sabe de que categoria é esta matéria, e na obra errada ela se perde: risque antes (`materiais.py risca`, 1 bloco leve)'
    if sei is not None and sei != pc['cat']: return f"pelo que ele sabe, esta matéria é {itens.FEM[sei]}: não assenta numa obra desta categoria"
    x = nega(pc, n, cat=not o.get('previa'))
    if x and pc['cat'] != MAT[n]['cat'] and not o.get('previa'): return 'no fogo ela não assenta como a categoria que lhe disseram: quem contou errou, ou mentiu. A pedra de risco diz a certa'
    if x: return x
    r = MAT[n]; s = pc.get('trato')
    if r['trato'] and not s: return 'diga o jeito: ' + ' ou '.join(f"trato={k} ({r['trato'][k][0]})" for k in lados(p, n))
    com = pc.get('com'); quem = pede.get('com')
    if quem:
        if quem == 'dono' and not com: return 'quem vai usar a peça tem de estar aqui, na sua frente: com=PID'
        if quem == 'ligado': com = com or pc.get('ligado')
        if not com: return f"este jeito pede {dict(ajudante='um ajudante (mão 2 no ofício)', companheiro='alguém de confiança ao lado', ligado='a pessoa a quem a peça fica ligada').get(quem, 'alguém')}: com=PID"
        if not _presente(E, pid, com): return f"{E['gente'].get(com, {}).get('nome', com)} não está aqui"
        import gente
        if gente.opiniao(E, com, pid)[0] <= -4: return f"{E['gente'][com]['nome']} não faz isto por ele"
        if quem == 'ajudante' and oficio.mao(E['gente'][com], o['oficio']) < 2: return f"{E['gente'][com]['nome']} não tem mão que ajude neste ofício (2 ou mais)"
    if pede.get('sem_ajudante') and com: return 'este jeito se faz sozinho'
    if pede.get('forca') and p['atributos']['Força'] < pede['forca']: return f"o jeito pede Força {pede['forca']}: a dele é {p['atributos']['Força']}"
    if pede.get('rio') and not _lugar_tem(E, lid, 'rio') and colhe(E, pid).get('água') != 1 and not __import__('ramos').barril_vale(E, pid): return 'este jeito pede água corrente: aqui não há'      # (variedade)
    if pede.get('fora') and not _lugar_tem(E, lid, 'fora'): return 'este jeito se faz a céu aberto, no pátio: a oficina daqui é fechada demais'
    if pede.get('caverna') and not _lugar_tem(E, lid, 'caverna'): return 'este jeito se faz debaixo da terra'
    if pede.get('sem_runa') and (l.get('runas') or any(_presente(E, pid, q) and E['gente'][q].get('feiticos') for q in gente_perto(E, pid))): return 'perto de runa ou de quem lança, este jeito não pega'
    if pede.get('luta_vencida') and hoje - (mm(p, 'venceu') or -999) > pede['luta_vencida']: return 'este jeito pede sangue de inimigo caído hoje na sua mão'
    if pede.get('morto') and not any(q['estado'] == 'morto' and (q.get('morte') or {}).get('onde') == lid and hoje - ((q.get('morte') or {}).get('dia') or -999) <= pede['morto'] for q in E['gente'].values()): return f"este jeito pede velar, aqui, um morto de até {pede['morto']} dias"
    if pede.get('cratera') and not (l.get('cratera') and hoje - l['cratera'] <= pede['cratera']): return 'este jeito só se faz na cratera, com a queda ainda quente'
    if pede.get('nome') and not (pagina(p, f'mat/{n}@nome') or pc.get('ligado')): return f"é preciso saber um nome ({pede['nome']}): ouvido em cena, vai ao caderno"
    if pede.get('dado') and any(str(k).startswith('furtada/') and isinstance(v, dict) and v.get('bem') == chave(n) and v.get('quem', pid) == pid for k, v in _oc(E).items()): return 'isto foi tomado à força: assim ela não se deixa trabalhar deste jeito'
    if pede.get('tirado_ate'):
        d = [x for x in (_oc(E).get(f'cru/{pid}') or {}).get(n) or [] if hoje - x[0] <= pede['tirado_ate']]
        if not d: return f"o jeito pede matéria tirada há até {pede['tirado_ate']} dias"
    if da.get('marca') == 'par' and not _irma(E, com or pc.get('ligado')): return 'a outra metade entra numa peça de uso de quem você disser: ela não tem uma que sirva'
    if pede.get('preparado'):
        b = (_oc(E).get(f'banho/{pid}') or {}).get(n)
        if not b or hoje - b[0] > 3 or b[1] == lid: return 'o banho se faz noutra oficina, até 3 dias antes: `materiais.py prepara`'
    if cu.get('pecas_raras') and len(_raras(E, pid, o.get('reforca'))) < cu['pecas_raras']: return f"o jeito come {cu['pecas_raras']} peças Raras suas (guardadas, fora de uso e de outra obra): há {len(_raras(E, pid, o.get('reforca')))}"
    if o.get('id') is None and cu.get('pecas_raras') and len(_vao(E, pid, pc, o.get('reforca'))) != cu['pecas_raras']: return f"o jeito come {cu['pecas_raras']} peças Raras suas, e elas não voltam. Diga quais: gasta=ID,ID,ID (servem: {_nomeia(E, _raras(E, pid, o.get('reforca')))})"
    if cu.get('bigorna') and not (l.get('preparo') or {}).get('bigorna'): return 'o jeito racha a bigorna boa da oficina: aqui não há uma'
    if cu.get('pv') and p['pv'] <= cu['pv'] * estado.pv_max(p) + 1: return 'ele não tem sangue para isto hoje'
    if da.get('escolhe') == 'tom' and raso(pc.get('tom') or '') not in TONS: return 'escolha a nota da peça: tom=aviso, tom=medo ou tom=chamado'
    if da.get('escolhe') == 'promessa' and not pc.get('promessa'): return 'diga o que promete ao que é vivo ali dentro: promessa="..."'
    return None


def _irma(E, q): return next((k for k, it in sorted(E['itens']['itens'].items(), key=lambda x: (-x[1]['cat'], x[0])) if q and it.get('dono') == q and it.get('uso') and it['tipo'] in ('arma', 'armadura', 'escudo') and it['dur'][0] > 0), None)
def gente_perto(E, pid): lid = E['gente'][pid].get('lugar'); return [k for k, q in E['gente'].items() if k != pid and q.get('lugar') == lid and q['estado'] == 'vivo']
def _presa(E, i): return __import__('forja_alta').ocupada_nao(E, i)      # a peça numa obra (ajuste, gravação, reforço) ou na bancada de outro não se gasta: o porquê, ou None


def _vao(E, pid, pc, fora=None):
    """as peças que o jeito desta obra come: as ditas (gasta=ID,ID), das que servem"""
    v = _raras(E, pid, fora) if _tr(pc)[1].get('pecas_raras') else []; return [i for i in pc.get('gasta') or [] if i in v]


def _encantada(E, pid, fora=None): return next((it for k, it in sorted(E['itens']['itens'].items()) if it.get('dono') == pid and it.get('encantos') and k != fora and not _presa(E, k)), None)      # a peça de cujo encanto o lírio se serve: é ele que escolhe, e a tela diz qual
def _encanto_diz(it): return f"o encanto {T.nome_feitico(it['encantos'][0]['feitico'])} de {it['nome']} ({it['id']}), para sempre"
def _nomeia(E, ids): return ', '.join(f"{E['itens']['itens'][i]['nome']} ({i})" for i in ids)


def _raras(E, pid, fora=None): return sorted((k for k, it in E['itens']['itens'].items() if it.get('dono') == pid and k != fora and not it.get('uso') and it['cat'] == 2 and it['tipo'] in ('arma', 'armadura', 'escudo', 'foco', 'amuleto', 'ferramenta') and not _presa(E, k)), key=lambda k: E['itens']['itens'][k]['dur'][0])


@G.em('obra.recusa')
def _recusa(E, pid, o):
    import estado
    if mm(E['gente'][pid], 'fumo') == estado.agora(E): return 'a fumaça da prova ainda está na oficina: neste bloco não se trabalha'
    if o.get('tipo') != 'forjar': return None
    x = amanha_cobra(E, pid)
    if x: return x
    if o.get('id') or (o.get('peca') or {}).get('materia_de') not in MAT: return None
    f = _da('obra_recusa'); return _nao_pode(E, pid, o) or (f(E, pid, o) if f else None)


def amanha_cobra(E, pid):
    """o ferro que adianta a mão, e cobra no dia seguinte: os dois primeiros blocos do dia não rendem"""
    q = mm(E['gente'][pid], 'cobra')
    return 'a mão chegou ontem antes do resto, e hoje o corpo cobra: até o segundo bloco do dia nada rende' if q == E['relogio']['dia'] and E['relogio']['bloco'] < 2 else None


def _bloco_serve(E, o, t):
    """no bloco `t` (blocos desde o começo do mundo), o que falta de hora, céu ou estação: o texto, ou None"""
    import ceu
    pede = _tr(o['peca'])[0]; b = t % M.BLOCOS_DIA; dia = t // M.BLOCOS_DIA + 1
    if pede.get('hora') and b not in pede['hora']: return 'o bloco certo (' + ' ou '.join(M.BLOCOS[x] for x in pede['hora']) + ')'
    if pede.get('escuro') and b not in M.ESCUROS: return 'o escuro'
    if pede.get('estacao'):
        e = pede['estacao']; e = (e,) if isinstance(e, str) else e
        if M.ESTACOES[((dia - 1) % M.ANO) // M.ESTACAO] not in e: return ' ou '.join(e)
    if pede.get('ceu'):
        q = ceu.nome(E, o['lugar'], t); e = pede['ceu']
        if q and q not in e and not (q == 'lama' and 'limpo' in e): return 'o céu certo (' + ' ou '.join(e) + ')'
    return None


def _espera(E, o, k):
    """o bloco de número `k` da obra ainda tem de esperar dias? O texto (sem dizer quantos, quando ninguém sabe), ou None"""
    import estado
    e = _tr(o['peca'])[0].get('espera'); ini = o.get('mat_ini', estado.agora(E)); foi = (estado.agora(E) - ini) // M.BLOCOS_DIA
    if not e: return None
    if isinstance(e, int): return f'descansa mais {e - foi} dia{"s" if e - foi != 1 else ""} antes do primeiro bloco' if k == 0 and foi < e else None
    a, b = map(int, e.split('-')); n = estado.sorte_fixa(E, f"materiais|espera|{o.get('id')}").randint(a, b)
    return 'falta o último bloco, e a hora dele não chegou: a peça avisa' if k >= o['pede'] - 1 and foi < n else None


def _la_fora(o, k):
    if not _tr(o['peca'])[0].get('duas_oficinas'): return None
    return f"a primeira metade está feita: a outra é noutra oficina, a um dia ou mais daqui (lá: `materiais.py leva {o.get('id') or 'OBRA'}`)" if k >= o['pede'] // 2 and not o.get('mat_la') else None


def _falta(E, o, k, t):
    """o que falta para andar o bloco `k` da obra no bloco `t` do mundo, ou None"""
    ult = _tr(o['peca'])[0].get('ultimo')
    return _espera(E, o, k) or _la_fora(o, k) or (None if ult and k < o['pede'] - 1 else _bloco_serve(E, o, t)) or (None if not _acabou(E, o) else _acabou(E, o))


def _acabou(E, o):
    c = [b for b in _tr(o['peca'])[1] if b.endswith('_bloco') and b not in ('pv_bloco',)]
    q = [b[:-6] for b in c if (E['gente'][o['quem']].get('carga') or {}).get(b[:-6], 0) < 1]
    return f"cada bloco come 1 de {q[0]}, e acabou" if q else None


def _tem(o): return o.get('tipo') == 'forjar' and (o.get('peca') or {}).get('materia_de') in MAT


@G.em('obra.ate')
def _ate(n, E, pid, o):
    import estado
    if not _tem(o): return None
    t = estado.agora(E); k = 0
    while k < n and not _falta(E, o, o['blocos'] + k, t + k): k += 1
    c = [b[:-6] for b in _tr(o['peca'])[1] if b.endswith('_bloco') and b != 'pv_bloco']
    return min([k] + [int((E['gente'][pid].get('carga') or {}).get(b, 0)) for b in c])


@G.em('obra.abre')
def _abre(E, pid, o, ef):
    import estado
    if not _tem(o): return
    pede, cu, da = _tr(o['peca']); p = E['gente'][pid]; n = o['peca']['materia_de']; o['mat_ini'] = o['mat_ult'] = estado.agora(E)
    if cu.get('blocos'): o['pede'] = max(1, math.floor(o['pede'] * (1 + cu['blocos']) + .5))
    if pede.get('duas_oficinas'): o['pede'] = max(2, o['pede'])
    foi = []; vao = _vao(E, pid, o['peca'], o.get('reforca'))      # o que o jeito cobra ao abrir, dito na mesma tela em que se cobra
    if cu.get('pv'): x = _pv_do_jeito(p, cu['pv']); ef.append(['pessoa', pid, 'pv', 'soma', -x]); foi.append(f"{x} de PV (de {p['pv']}, ficam {p['pv'] - x})")
    if cu.get('pecas_raras'): ef += [['item', i, 'some'] for i in vao]; foi.append(_nomeia(E, vao))
    if cu.get('bigorna'): foi.append('a bigorna boa da oficina'); ef.append(['lugar', o['lugar'], 'preparo.bigorna', 'poe', 0])
    if cu.get('anos'): foi.append(estado.tantos(cu['anos'], 'ano de vida', 'anos de vida')); ef.append(['pessoa', pid, 'marca.anos_a_mais', 'poe', ((p.get('marca') or {}).get('anos_a_mais') or 0) + cu['anos']])
    if cu.get('encanto'):
        x = _encantada(E, pid, o.get('reforca')); foi.append(_encanto_diz(x) if x else f"a Mana, até o Dia {E['relogio']['dia'] + 30}"); ef += [['item', x['id'], 'encanto', 'apaga', 0]] if x else [mef(pid, 'sem_mana', E['relogio']['dia'] + 30), ['pessoa', pid, 'mana', 'poe', 0]]      # sem_mana: a estado.mana_max a lê
    if x := foi[1 if cu.get('pv') else 0:]: o['comeu'] = '; '.join(x)      # o que não volta, para quem larga a obra ler
    if foi: o['cobrou'] = 'O jeito cobrou: ' + '; '.join(foi)
    if pede.get('preparado'): ef.append(['mundo', 'oculto', f'banho/{pid}.{n}', 'poe', None])


@G.em('obra.bloco')
def _obra_bloco(E, pid, o, i):
    import estado
    if not _tem(o): return []
    pede, cu, da = _tr(o['peca']); oid = o['id']; p = E['gente'][pid]; t = estado.agora(E); ef = [['obra', oid, 'mat_ult', 'poe', t + 1]]; ult = o.get('mat_ult', t) if i == 0 else t
    if i == 0 and not o.get('mat_quebrou') and o['blocos'] > 0:
        if pede.get('seguido') and t - ult > 2 or pede.get('calado') and (mm(p, 'pediu') or -1) >= ult: ef.append(['obra', oid, 'mat_quebrou', 'poe', True])
    if i == 0 and o['blocos'] == 0 and pede.get('calado') and (mm(p, 'pediu') or -1) >= o.get('mat_ini', t): ef.append(['obra', oid, 'mat_quebrou', 'poe', True])
    for b in cu:
        if b.endswith('_bloco') and b != 'pv_bloco': ef.append(['pessoa', pid, f'carga.{b[:-6]}', 'soma', -cu[b]])
    if cu.get('pv_bloco') and p['pv'] > 1: ef.append(['pessoa', pid, 'pv', 'soma', -min(p['pv'] - 1, max(1, round(cu['pv_bloco'] * estado.pv_max(p))))])
    if cu.get('cansaco'): ef.append(['pessoa', pid, 'cansaco', 'soma', cu['cansaco']])
    if da.get('risco'):
        ch, que = da['risco']
        if estado.sorte_fixa(E, f"materiais|risco|{oid}|{o['blocos'] + i}").random() < ch:
            import materiais_defeito as X
            if 'dobra' in que:
                if not o.get('mat_dobro'): ef.append(['obra', oid, 'mat_dobro', 'poe', True]); X.cobrou(E, dict(id=oid, nome='A obra', dono=pid), '=desafinou num golpe errado: o que a peça cobra nasce em dobro')
            else:
                x = min(p['pv'] - 1, max(1, round(.15 * estado.pv_max(p)))); ef += [['pessoa', pid, 'pv', 'soma', -x]] if x > 0 else []; X.cobrou(E, dict(id=oid, nome='Um raio, na obra,', dono=pid), 'pv' if x > 0 else '=caiu ao lado dele', max(1, x))
    return ef


def soma_do_trato(E, pid, o):
    """o que o jeito soma na parte do Processo (dentro de PROCESSO_TETO; quem soma mais ali, a área 4 e a 9, corta junto)"""
    import estado
    pede, _, da = _tr(o['peca']); n = 0 if o.get('mat_quebrou') else da.get('soma') or 0
    if da.get('marca') == 'às_escuras' and o.get('id') and o['blocos'] >= o['pede']: n += estado.sorte_fixa(E, f"materiais|escuras|{o['id']}").randint(-6, 12)
    a, b = TE.PROCESSO_TETO; return max(a, min(b, n))


@G.em('obra.valor')
def _valor(c, E, pid, o):
    import oficio
    if not _tem(o): return None
    oficio.na_parte(c, 'processo', 'o trato', soma_do_trato(E, pid, o))
    if _tr(o['peca'])[0].get('sem_forja'):
        x = next((y for y in c['partes'] if y['parte'] == 'processo'), None); v = next((q for k, q in (x or {}).get('mais') or [] if k == 'oficina'), 0)
        oficio.na_parte(c, 'processo', 'a fornalha apagada', -v)
    return c


def _pv_do_jeito(p, fr): import estado; return max(1, min(p['pv'] - 1, round(fr * estado.pv_max(p))))      # a conta é uma só: a da tela e a que se cobra


def lado_diz(E, pid, n, x):
    """um lado do trato com o preço em número, onde não há obra à vista: a prova do fogo e quem conta"""
    return _pede_diz(E, dict(quem=pid, peca=dict(materia_de=n)), x)


def _pede_diz(E, o, s):
    """o que um lado pede, custa e dá, em palavras curtas"""
    import estado
    pid = o['quem']; p = E['gente'][pid]; pc = dict(o['peca'], trato=s); rf = o.get('reforca'); vao = _vao(E, pid, pc, rf); serve = _raras(E, pid, rf); enc = _encantada(E, pid, rf)
    x = MAT[o['peca']['materia_de']]['trato'][s][1]; pd, cu, da = x.get('pede') or {}, x.get('custa') or {}, x.get('da') or {}; P = []; K = []; D = []
    nm = {'rio': 'água corrente', 'fora': 'a céu aberto', 'caverna': 'debaixo da terra', 'sem_runa': 'longe de runa e de quem lança', 'sem_forja': 'com a fornalha apagada', 'sem_ajudante': 'sozinho', 'calado': 'sem pedir nada a ninguém até acabar',
          'seguido': 'sem largar a obra por mais de 2 blocos', 'duas_oficinas': 'metade noutra oficina, a um dia ou mais', 'preparado': 'com o banho feito noutra oficina', 'dado': 'só se foi dada', 'ultimo': 'só no último bloco', 'escuro': 'no escuro'}
    for k, v in pd.items():
        P.append(nm[k] if k in nm else f"com {dict(dono='quem vai usar', ligado='a pessoa a quem fica ligada').get(v, 'um ' + str(v))}" if k == 'com' else f"nos blocos {' e '.join(M.BLOCOS[y] for y in v)}" if k == 'hora' else f"com {' ou '.join(v)}" if k == 'ceu'
                 else f'parada {v} dias' if k == 'espera' and isinstance(v, int) else 'parada até ela avisar' if k == 'espera' else f'Força {v}' if k == 'forca' else f'sabendo {v}' if k == 'nome' else 'com sangue de hoje' if k == 'luta_vencida'
                 else f'tirada há até {v} dias' if k == 'tirado_ate' else f'velando um morto de até {v} dias' if k == 'morto' else 'na cratera' if k == 'cratera' else str(v))
    b = cu.get('blocos')
    if b: K.append(f"{'+' if b > 0 else '−'}{abs(b):.0%} dos blocos")
    for k, v in cu.items():
        if k != 'blocos': K.append({'materia': f'mais {v} dela' if isinstance(v, int) else f'o {v} dela' if v == 'dobro' else f'só {v} dela', 'pv': f"{_pv_do_jeito(p, v)} de PV ao abrir ({v:.0%} do total; ele tem {p['pv']})" if k == 'pv' else '', 'pv_bloco': f"{max(1, round(v * estado.pv_max(p)))} de PV por bloco ({v:.0%} do total; ele tem {p['pv']})" if k == 'pv_bloco' else '', 'cansaco': f'+{v} de cansaço por bloco', 'receita': f'mais {v} de cada coisa da receita', 'pecas_raras': f"{v} peças Raras suas, para sempre: " + (f'vão {_nomeia(E, vao)}' if vao else f'diga quais com gasta=ID,ID,ID (servem: {_nomeia(E, serve) or "nenhuma das suas"})') if k == 'pecas_raras' else '', 'bigorna': 'a bigorna boa', 'anos': f'{v} ano de vida', 'encanto': _encanto_diz(enc) if enc else 'um encanto de peça sua; não há nenhum, e então são 30 dias sem Mana'}.get(k) or f"{v} de {k.replace('_bloco', '')}" + (' por bloco' if k.endswith('_bloco') else ''))
    passa = o['peca'].get('tipo') in ('foco', 'amuleto')      # quem não tem Processo, tem o teste de passar: entra um quarto, até 3 (forja_alta.conta_passar)
    if da.get('soma') and (x := max(-3, min(3, int(da['soma'] / 4))) if passa else da['soma']): D.append(f"{x:+d} no {'teste' if passa else 'Processo'}".replace('-', '−'))
    d = da.get('defeito')
    if d is not None and d != 1: D.append({0: 'sem o defeito', .5: 'metade do defeito', 2: 'o defeito em dobro'}[d])
    if da.get('dur'): D.append(f"{da['dur']:+.0%} de durabilidade".replace('-', '−'))
    if da.get('efeitos'): D.append('um efeito a menos')
    if da.get('dorme'): D.append('a essência dorme ' + (f"{da['dorme']} dias" if isinstance(da['dorme'], int) else da['dorme']))
    if da.get('fere'): D.append('uma ferida leve')
    if da.get('risco'): D.append(f"{da['risco'][0]:.0%} por bloco: {da['risco'][1]}")
    if da.get('marca') == 'às_escuras': D.append('no teste, de −1 a +3: só se sabe no fim' if passa else 'no Processo, de −6 a +12: só se sabe no fim')
    return MAT[o['peca']['materia_de']]['trato'][s][0] + (f" · pede: {', '.join(P)}" if P else '') + (f" · custa: {', '.join(K)}" if K else '') + (f" · dá: {', '.join(D)}" if D else '')


@G.em('obra.mostra')
def _obra_mostra(E, pid, o):
    import estado
    if not _tem(o): return []
    n = o['peca']['materia_de']; p = E['gente'][pid]; s = o['peca'].get('trato'); L = []; q = lados(p, n)
    if o.get('previa'):
        if (f := _da('casa_diz')) and o['peca'].get('alma'): L += f(E, pid, o['peca'], o.get('oficio') or 'forja')
        if cat_sabida(E, pid, n) is None: L.append('Se ela assenta numa obra desta categoria, ele não sabe, e assim a obra não abre: o risco na pedra diz (`materiais.py risca`, 1 bloco leve).')
        L.append(f"A matéria de nome: {_chama(E, pid, n)}, na peça: {entra(o['peca']['tipo'], _forma(o['peca']), n)[0]}." + (f" Ali, {pagina(p, f'mat/{n}@{_uso(o)}')['t']}" if pagina(p, f'mat/{n}@{_uso(o)}') else ' O que ela faz ali: ? (estudar, ou ver).'))
        if s == 'cego': L.append('O JEITO: ele não sabe. Do dele, a peça sai muda: a matéria se gasta, e o erro ensina.')
        else: L += [f"  trato={x}: {_pede_diz(E, o, x)}" + (' ← o dito' if x == s else '') for x in q]
    elif o['blocos'] < o['pede']:
        f = _falta(E, o, o['blocos'], estado.agora(E))
        if f: L.append(f'A OBRA ESPERA: {f}.')
        if o.get('mat_quebrou'): L.append('O jeito se quebrou no caminho: a obra segue, sem o que ele somava.')
    return L


def _uso(o): return ES.uso_da_peca(o['peca']) or 'arma'


@G.em('obra.nasce', 40)
def _nasce(E, pid, o, it):
    if o.get('tipo') != 'forjar': return
    pc = o.get('peca') or {}; n = pc.get('materia_de')
    for k in ('com', 'materia_de', 'trato'): it.pop(k, None)
    if n not in MAT: return
    s = pc.get('trato'); _, _, da = _tr(pc)
    if s == 'cego': o['mat_muda'] = True; return
    d = 2 if o.get('mat_dobro') else da.get('defeito', 1)
    it['materia_de'] = n; it['trato'] = dict(l=s, d=d) if s else dict(l=None, d=1)
    if da.get('dur') and it.get('dur'): x = max(1, round(it['dur'][1] * (1 + da['dur']))); it['dur'] = [x, x]
    if da.get('efeitos'):
        if it.get('efeitos_livres'): it['efeitos_livres'] -= 1; it['cheios_livres'] = min(it.get('cheios_livres') or 0, it['efeitos_livres'])
        elif it.get('efeitos'): it['efeitos'] = it['efeitos'][:-1]
    e = da.get('escolhe') or da.get('sorteia')
    if e == 'ligado': it['ligado'] = pc.get('ligado') or pc.get('com')
    elif e == 'tom':
        import estado
        it['tom'] = raso(pc.get('tom')) if da.get('escolhe') else estado.sorte_fixa(E, f"materiais|tom|{o.get('id')}").choice(TONS)
    elif e in ('gorda', 'seca'): it['jeito'] = e
    elif e == 'promessa': it['promessa'] = pc.get('promessa')
    if da.get('marca') == 'sem_autor': it.pop('sinete', None); it['sem_autor'] = True
    for k in ('cheios_livres', 'efeitos_livres'):
        if k in it and not it[k]: del it[k]


@G.em('obra.fechou', 40)
def _fechou(E, pid, iid, o):
    if not _tem(o): return []
    import materiais_defeito as X
    velha = E['itens']['itens'].get(iid) if iid and o.get('materia_segue') else None      # o reforço de peça que já era de matéria de nome: nada nasce outra vez
    n = o['peca']['materia_de']; p = E['gente'][pid]
    if o['peca'].get('trato') == 'cego':
        _aplica(E, pid, 'estudar', pag(E, pid, f'mat/{n}@a', f"{_chama(E, pid, n)}, o jeito que o erro ensinou: {MAT[n]['trato']['a'][0]}"), f"{p['nome']} aprende com o erro")
        return [f"A matéria entrou e não falou: {'a peça segue sendo de ' + _chama(E, pid, velha['materia_de']) if velha else 'a peça é só do metal, da madeira ou do couro que se vê'}. Mas agora ele sabe: {MAT[n]['trato']['a'][0]}."]
    if not iid or iid not in E['itens']['itens'] or velha: return []
    return X.nasceu(E, pid, iid, o, n, _tr(o['peca'])[2])


# ---------- os outros comandos ----------
def prepara(E, pid, bem):
    import ato, oficio
    p = _pede_marco(E, pid); n = _bem(E, pid, bem); lid = p['lugar']
    if not any((MAT[n]['trato'] or {}).get(s, ('', {}))[1].get('pede', {}).get('preparado') for s in 'ab') or not lados(p, n): sys.exit('para esta matéria ele não sabe de banho nenhum que se prepare antes. Nada mudou.')
    if oficio.banca(E, lid, 'forja') is None and oficio.banca(E, lid, 'couro') is None: sys.exit('o banho pede uma oficina. Nada mudou.')
    fez, pq = ato.passa(E, pid, 1, 'forjar', esforco='leve', texto=f"{p['nome']} prepara um banho")
    if not fez: return f'não houve bloco para isto{": " + pq if pq else ""}'
    _aplica(E, pid, 'forjar', [['mundo', 'oculto', f'banho/{pid}.{n}', 'poe', [E['relogio']['dia'], lid]]], f"{p['nome']} guarda o banho pronto")
    return 'O banho está pronto e tapado: serve numa obra de OUTRA oficina, por 3 dias.'


def leva(E, pid, oid):
    import estado, oficio
    p = _pede_marco(E, pid); o = (E['itens'].get('obras') or {}).get(oid) or sys.exit(f'não há a obra "{oid}". Nada mudou.')
    if o.get('quem') != pid or not _tem(o) or not _tr(o['peca'])[0].get('duas_oficinas'): sys.exit('só a obra que pede duas oficinas muda de bancada. Nada mudou.')
    if o['blocos'] < o['pede'] // 2: sys.exit(f"a primeira metade se faz onde ela está ({estado.em(E, o['lugar'])}): {o['blocos']} de {o['pede'] // 2} blocos. Volte lá e trabalhe o que falta (`oficio.py continua {oid}`). Ou largue a obra, de onde estiver: `oficio.py larga {oid}`. Nada mudou.")
    if p['lugar'] == o['lugar'] or estado.agora(E) - o.get('mat_ult', 0) < M.BLOCOS_DIA: sys.exit(f"a outra oficina tem de estar a um dia de caminho, ou mais, {estado.de(E, o['lugar'])}. Ou largue a obra, de onde estiver: `oficio.py larga {oid}`. Nada mudou.")
    if oficio.banca(E, p['lugar'], o['oficio']) is None: sys.exit(f'aqui não há oficina que a receba: leve-a a um lugar que tenha. Ou largue a obra, de onde estiver: `oficio.py larga {oid}`. Nada mudou.')
    _aplica(E, pid, 'forjar', [['obra', oid, 'lugar', 'poe', p['lugar']], ['obra', oid, 'mat_la', 'poe', True], ['obra', oid, 'mat_ult', 'poe', estado.agora(E)]] + ([['obra', oid, 'ult', 'poe', E['relogio']['dia']]] if o.get('ult') is not None else []), f"{p['nome']} leva a obra para outra oficina")
    return f'A obra {oid} agora está aqui: `oficio.py continua {oid}`.'


def acha_peca(E, pid, dito):
    """o ID da peça dita pelo ID ou pelo nome (o aviso de perda só traz o nome): o nome vale quando uma só peça dele o usa. `~` no fim segue junto"""
    base = dito.rstrip('~'); cauda = dito[len(base):]
    if base in E['itens']['itens']: return dito
    L = [k for k, it in E['itens']['itens'].items() if it.get('dono') == pid and raso(it['nome']) == raso(base)]
    if len(L) > 1: sys.exit(f'há {len(L)} peças com esse nome: diga qual ({", ".join(L)}). Nada mudou.')
    return L[0] + cauda if L else dito


def face(E, pid, iid, ess):
    p = _pede_marco(E, pid); it = E['itens']['itens'].get(iid) or sys.exit(f'não há a peça "{iid}". Nada mudou.'); r = da_peca(E, iid); s = r.get('segunda'); n = it.get('materia_de')
    if it.get('dono') != pid or not s: sys.exit('essa peça tem uma cara só (ou não é dele). Nada mudou.')
    e = next((x for x in (MAT[n]['essencia'], s) if raso(x) == raso(ess) or raso(ES.nome(x)) == raso(ess)), None) or sys.exit(f"ela fala por {ES.nome(MAT[n]['essencia']).lower()} ou por {ES.nome(s).lower()}. Nada mudou.")
    if (r.get('face') or MAT[n]['essencia']) == e: sys.exit('já é essa que fala. Nada mudou.')
    _aplica(E, pid, 'vestir', [pe(iid, 'face', s if e == s else None)], f"{p['nome']} vira {it['nome']} para a outra cara")
    return f"{it['nome']} muda: agora fala {ES.nome(e).lower()}. Quem já viu as duas caras espera pela outra."


def queimada(E, pid, lid):
    """põe fogo no ermo: 1 bloco. Madeira e erva a zero, tetos pela metade por um ano, dois terços dos bichos ao vizinho, e gente que lembra"""
    import ato, ceu, estado, gente, noticias
    p = _pede_marco(E, pid); l = E['lugares'].get(lid) or sys.exit(f'não há o ermo "{lid}". Nada mudou.')
    if l.get('tipo') != 'ermo' or l.get('habitat') not in ('floresta', 'campo', 'serra'): sys.exit('só arde floresta, campo ou serra. Nada mudou.')
    aqui = estado.onde(E, pid)
    if aqui != lid and lid not in ((E['lugares'].get(p['lugar']) or {}).get('vizinhos') or []): sys.exit(f"{l['nome']} não fica ao lado de onde ele está. Nada mudou.")
    if ceu.nome(E, lid, pid=pid) in ('chuva', 'lama', 'neblina'): sys.exit('molhado, não pega. Nada mudou.')
    if (_oc(E).get(f'queimado/{lid}') or {}).get('dia', -999) > E['relogio']['dia'] - M.ANO: sys.exit('ali já ardeu há menos de um ano: não há o que queimar. Nada mudou.')
    fez, pq = ato.passa(E, pid, 1, 'esperar', esforco='leve', texto=f"{p['nome']} passa um bloco fora")
    if not fez: return f'não houve bloco para isto{": " + pq if pq else ""}'
    viu = estado.sorte(E, f'materiais|queimada|{lid}').random() < .5; ef = queima_ef(E, lid, pid if viu else None)
    if viu:
        ls = [lid] + list(l.get('vizinhos') or []); quem = [k for k, q in sorted(E['gente'].items()) if q['estado'] == 'vivo' and not q.get('jogador') and q.get('lugar') in ls][:3]
        for k in quem: ef += gente.lembra(E, k, pid, f"pôs fogo {estado.no(E, lid) if hasattr(estado, 'no') else 'no ermo'}", -4)
        ef += [['pessoa', pid, 'fama', 'soma', -3]] if isinstance(p.get('fama'), (int, float)) else []
        ef += noticias.nova(E, lid, f"alguém viu {p['nome']} sair de {l['nome']} com o fogo atrás", peso=2, tags=['crime', 'fogo'], ja=ef)
    ef.append(mef(pid, 'queimou', E['relogio']['dia']))
    _aplica(E, pid, 'esperar', ef, f"{l['nome']} arde")
    return f"{l['nome']} arde até a noite. A caça foge, e o que era verde é cinza por um ano." + (' E alguém viu: é crime, e vai correr.' if viu else ' Parece que ninguém viu.')


def queima_ef(E, lid, quem=None):
    """os efeitos do fogo num ermo (o jogador, o dragão, a guerra): a matéria dali, os bichos que fogem, e o dia, para o que nasce depois"""
    l = E['lugares'][lid]; ef = []; viz = next((k for k in l.get('vizinhos') or [] if (E['lugares'].get(k) or {}).get('tipo') == 'ermo'), None)
    for b, q in (l.get('coleta') or {}).items():
        if b.partition(':')[0] in ('madeira', 'erva') and q: ef.append(['lugar', lid, f'coleta.{b}', 'poe', 0])
    tetos_ = {b: q for b, q in (l.get('coleta_teto') or {}).items() if b.partition(':')[0] in ('madeira', 'erva')}
    ef += [['lugar', lid, f'coleta_teto.{b}', 'poe', max(1, int(q // 2))] for b, q in tetos_.items() if q >= 2]      # número inteiro: o que rebrota é contado um a um, e não pode passar do que cabe
    for b, q in (l.get('bichos') or {}).items():
        f = q * 2 // 3
        if not f: continue
        ef.append(['lugar', lid, f'bichos.{b}', 'soma', -f]); v = E['lugares'].get(viz) or {}
        if viz and b in (v.get('bichos') or {}): ef.append(['lugar', viz, f'bichos.{b}', 'soma', max(0, min(f, int((v.get('teto') or {}).get(b, 0) - v['bichos'][b])))])
    vs = {n: q for n, q in (l.get('veios') or {}).items() if n in MAT and MAT[n]['base'] in ('madeira', 'erva') and q}
    ef += [['lugar', lid, f'veios.{n}', 'poe', 0] for n in vs]
    return [x for x in ef if x[-1] != 0 or x[-2] == 'poe'] + [['mundo', 'oculto', f'queimado/{lid}', 'poe', dict(dia=E['relogio']['dia'], teto=tetos_, **({'quem': quem} if quem else {}))]]


def _rebrota(E):
    """um ano depois do fogo, os tetos voltam; do dia 60 em diante há pinho ali"""
    ef = []; hoje = E['relogio']['dia']
    for k, v in _oc(E).items():
        if not k.startswith('queimado/') or not isinstance(v, dict): continue
        lid = k[9:]
        if lid not in E['lugares']: ef.append(['mundo', 'oculto', k, 'poe', None]); continue
        if hoje - v['dia'] == 60 and not v.get('pinho'):
            import estado
            n = estado.sorte_fixa(E, f"materiais|pinho|{lid}|{v['dia']}").randint(1, 3); q = E['lugares'][lid]
            ef += [['lugar', lid, 'veios', 'poe', {**(q.get('veios') or {}), 'pinho-da-queimada': n}], ['lugar', lid, 'veios_teto', 'poe', {**(q.get('veios_teto') or {}), 'pinho-da-queimada': n}], ['mundo', 'oculto', f'{k}.pinho', 'poe', 1]]
        if hoje - v['dia'] >= M.ANO: ef += [['lugar', lid, f'coleta_teto.{b}', 'poe', max(q, (E['lugares'][lid].get('coleta') or {}).get(b, 0))] for b, q in (v.get('teto') or {}).items()] + [['mundo', 'oculto', k, 'poe', None]]
    return ef


# ---------- a tela ----------
@G.em('peca.mostra')
def _peca_mostra(E, it, pid):
    n = it.get('materia_de'); f = _da('peca_mostra'); do_mundo = list((f(E, it, pid) if f else None) or [])      # o casamento, a liga, e o que ficou guardado no martelo
    if n not in MAT: return do_mundo
    import materiais_defeito as X
    p = E['gente'].get(pid); r = MAT[n]; iid = it.get('id'); q = da_peca(E, iid) if iid else {}; L = [f"Matéria: {nome_na_tela(n, p)}" + (f": {rotulo(n)}." if conhece(p, n) else '. O que faz: ?')]
    f = _da('casa_sabida'); par = not f or f(E, it, pid); mudo = False
    for x in cobradores(it):
        m = x['materia_de']
        if not pagina(p, f'mat/{m}@defeito'):      # o que ele não sabe se diz com "?"; sem saber que par é este, não se diz qual das duas cobra
            if par: L.append(f"O que {'a alma ' if x is not it else ''}cobra: ?")
            elif not mudo: mudo = True; L.append('O que cobra: ?')
        else: d = _como_esta(E, x)['d'] if iid else dose(x); L.append(f"O que {'a alma ' if x is not it else ''}cobra{ {0: ' (calado)', .5: ' (a metade)', 2: ' (em dobro)'}.get(d, '')}: {defeito_diz(m)}.")
    if q.get('segunda') and it.get('dono') == pid: L.append(f"Acordou para outra coisa: {ES.nome(q['segunda']).lower()}. Agora fala {ES.nome(q.get('face') or r['essencia']).lower()} (`materiais.py face`).")
    L += X.peca_diz(E, it, p, q)
    return L + do_mundo


def _donos(E, pid): return [it for it in E['itens']['itens'].values() if it.get('dono') == pid and it.get('materia_de') in MAT]


def voce(E):
    """as linhas do VOCÊ (MESA): o que as peças dele pedem hoje"""
    if not G.vale(E): return []
    import estado, materiais_defeito as X
    pid = estado.eu(E)
    if not pid or E['gente'][pid]['estado'] != 'vivo': return []
    L = [x for it in _donos(E, pid) for x in X.avisa(E, it, pid)]
    f = _da('voce'); L += list((f(E) if f else None) or [])
    return L


def na_hora(E): import materiais_defeito as X; return X.na_hora(E)      # (estado.grava) o que as peças cobraram neste ato, e a novidade que chegou


def conta_passa(E):
    """(turno.fecha) o que a MESA ainda deve ao jogador, para o turno que vem"""
    import materiais_defeito as X
    f = _da('conta_coube'); return X.conta_passa(E, f(E) if f else [])


def mesa(E):
    if not G.vale(E): return []
    f = _da('mesa'); return list((f(E) if f else None) or [])


def so_mestre(E):
    if not G.vale(E): return []
    import estado, materiais_defeito as X
    L = []; pid = estado.eu(E); p = E['gente'].get(pid) or {}
    erradas = [k[4:].partition('@')[0] for k, v in ((p.get('marca') or {}).get('caderno') or {}).items() if v and v.get('x')]
    if erradas: L.append('o caderno dele tem o RISCO ERRADO de: ' + ', '.join(erradas))
    des = [f"{c.partition(':')[0]} é o que ele chama de {MAT[c.partition(':')[0]]['visto']}" for c, q in (p.get('carga') or {}).items() if q and reg(c) and not conhece(p, c.partition(':')[0])]
    if des: L.append('na carga: ' + '; '.join(des))
    L += X.mestre_diz(E, pid)
    f = _da('so_mestre'); return L + list((f(E) if f else None) or [])


def retomar(E):
    if not G.vale(E): return []
    f = _da('retomar'); return list((f(E) if f else None) or [])


def virada(E):
    """o dia virou: o que as peças de matéria cobram, os vivos, o segundo poder, o que rebrota; e a metade do mundo"""
    if not G.vale(E): return
    import estado, materiais_defeito as X
    ef = _rebrota(E) + X.virada(E)
    if ef: estado.aplica(E, 'variedade', ef, texto='(segredo do Mestre) as matérias de nome cobram o dia')      # o que elas tiraram DELE quem diz é X.cobrou, na tela do ato e na MESA
    f = _da('virada')
    if f: f(E)


def efeitos_entrada(E): f = _da('efeitos_entrada'); return f(E) if f else []


C.soma_total('mat', lambda E: sum(1 for n in TM.PROPRIAS))
C.soma_total('seg', lambda E: sum(1 for r in MAT.values() if r.get('segunda')))


# ---------- a linha de comando ----------
@G.na_tela
def main(a):
    import estado
    if not a: print(__doc__); return
    op = dict(x.split('=', 1) for x in a if '=' in x); pos = [x for x in a if '=' not in x]
    if not pos: print(__doc__); return
    c = pos[0]; pos = __import__('sombra').palavras('materiais', pos, op); E = estado.carrega(); G.carrega(); pid = estado.pessoa_dita(E, op.get('quem')); r = pos[1:]
    falta = lambda k, ex: len(r) >= k or sys.exit(f'faltou dizer o quê: `python3 materiais.py {ex}`. Nada mudou.')
    if c in (_da('COMANDOS') or {}): out = _da('comando')(E, pid, c, r, op)      # os verbos do mundo e das ligas: a lista é uma só, a de lá
    elif c == 'olha': falta(1, 'olha BEM'); print(olha(E, pid, ' '.join(r))); return
    elif c == 'peca':
        falta(1, 'peca ITEM'); nm = ' '.join(r); it = E['itens']['itens'].get(acha_peca(E, pid, nm)) or sys.exit(f'não há a peça "{nm}"')
        print('\n'.join(_peca_mostra(E, it, pid) or ['não há matéria de nome que se veja nesta peça'])); return
    elif c == 'risca': falta(1, 'risca BEM'); vez = [raso(x) for x in r[-2:]] == ['outra', 'vez']; out = risca(E, pid, ' '.join(r[:-2] if vez else r), outra=vez)
    elif c == 'prova': falta(1, 'prova BEM'); out = prova(E, pid, ' '.join(r))
    elif c == 'confronta':
        falta(2, 'confronta BEM CONHECIDO'); i = next((i for i in range(1, len(r)) if qual(E, pid, r[:i]) and qual(E, pid, r[i:])), 1); out = confronta(E, pid, ' '.join(r[:i]), ' '.join(r[i:]))
    elif c == 'pergunta' and r[1:2] == ['nome']: falta(3, 'pergunta PID nome BEM'); out = pergunta_nome(E, pid, r[0], ' '.join(r[2:]))
    elif c == 'pergunta': falta(2, 'pergunta PID BEM [paga|favor] (ou pergunta PID nome BEM)'); fv = r[-1] if len(r) > 2 and r[-1] in ('favor', 'paga') else None; out = pergunta(E, pid, r[0], ' '.join(r[1:-1] if fv else r[1:]), fv == 'favor', fv == 'paga')
    elif c == 'estuda': falta(2, 'estuda BEM USO'); out = estuda(E, pid, ' '.join(r[:-1]), r[-1])
    elif c == 'face': falta(2, 'face ITEM ESSÊNCIA'); out = face(E, pid, acha_peca(E, pid, ' '.join(r[:-1])), r[-1])
    elif c == 'prepara': falta(1, 'prepara BEM'); out = prepara(E, pid, ' '.join(r))
    elif c == 'leva': falta(1, 'leva OBRA'); out = leva(E, pid, r[0])
    elif c == 'queimada': falta(1, 'queimada ERMO'); out = queimada(E, pid, r[0])
    elif c == 'usa':
        import materiais_defeito as X
        falta(1, 'usa BEM'); i = next((i for i in range(len(r), 0, -1) if qual(E, pid, r[:i])), len(r)); out = X.usa(E, pid, ' '.join(r[:i]), r[i:])
    elif c == 'cuida':
        import materiais_defeito as X
        nm = ' '.join(x for x in r if x != 'solta'); falta(1, 'cuida ITEM'); _pede_marco(E, pid); out = X.cuida(E, pid, acha_peca(E, pid, nm), solta='solta' in r, com=op.get('com'), da=op.get('da'))
    else: sys.exit(f'não conheço "{c}": `python3 materiais.py` mostra os comandos')
    estado.grava(E); print(out)


if __name__ == 'materiais': _mundo(); import materiais_defeito      # as outras duas partes penduram o que é delas já no G.carrega: importadas só na primeira pergunta, a luta e o dia corriam antes disso sem elas
if __name__ == '__main__':
    import materiais as _eu; _eu.main(sys.argv[1:])      # o quadro dos ganchos é o do módulo importado
