"""lacos_var.py — MOTOR 10, A ETAPA DA VARIEDADE, área 14: OS LAÇOS QUE DURAM (a farpa, o favor e o troco, a gratidão, o amor, o mestre, o rival, a trégua, a traição com sinais; e o mundo que
faz tudo isso sem o personagem). As listas: tabelas_lacos_var.py. A regra: projeto/etapa_variedade/regras/14_lacos.md. Não está em ganchos.MODULOS: quem o importa e chama é o alma.py.

O QUE alma.py CHAMA (tudo cala sem o marco):
  virada(E)                                   uma vez por dia, dentro de alma.virada, DEPOIS do batismo dos novos
  mesa(E) → [linhas] (até 1: as da fila que cabem)                  entre(E, pid) → [linhas] · ver(E, pid) → [linhas do Mestre]
  na_conta(E, pid, ouvinte, degrau, jeito) → [(n, texto)]        a alma soma o dela e corta em −6..+6
  falou(E, pid, ouvinte, ok, jeito) → [linhas]                   para o ponto fala.depois (aplica o que for preciso)
  comando(E, eu, a) → texto | None            as palavras: repara descobre favor cobra perdoa irmao mestre tregua sonda ama posta (None: não é minha). Quem grava é quem chamou. Os usos: COMANDOS[palavra][1]
  saida(E, eu, pid, como) → texto             o `cumpre PID saida "como foi"`
  efeitos_entrada(E) → [(tipo, efeitos, texto, lugar)]           depois das almas
  morto(E, pid) → [linhas] · herda_ef(E, morto, h) → efeitos · missao_fim(E, mid, pid, ja) → efeitos: pontos morte, heranca, missao.fim (alma pendura uma função só em cada e emenda as duas)
O QUE alma.py REEXPORTA (alma.X = lacos_var.X): farpa_ef tira_farpa_ef grato_ef porta_ef visto_ef cruzou_ef trai alavanca choque piso irmao escondido
AS LINHAS EM gente.py: `_trai`, `afeto_ef` e `_semana_peso` (o piso), o irmão de escolha fora da ganância, `_inimigo_age` (escondido).
OS PONTOS QUE ESTE MÓDULO PENDURA SOZINHO: luta.dano luta.cai luta.golpeou luta.errou luta.fixo (o largado) ficha.gente (irmao, deixado) luta.volta vencido peca.feito peca.preco (a cópia do rival).
O QUE EU CHAMO DE alma.py (calo enquanto não existe): de novelos novelo_ef desejo_ef passo_ef cumpre_ef sai_ef sinal_t.
O que se escreve para as outras áreas aceita ja=() (os efeitos que já vão no mesmo evento) e devolve [] sem o marco.
"""
import copy, re, sys
import ganchos as G
import tabelas_lacos_var as V


# ---------- o miúdo ----------
def _oc(E): return (E.get('mundo') or {}).get('oculto') or {}
def _hoje(E): return E['relogio']['dia']
def _p(E, k): return (E['gente'].get(k) if isinstance(k, str) else None) or {}
def _nm(E, k): return _p(E, k).get('nome') or str(k)
def _vivo(E, k): return _p(E, k).get('estado') == 'vivo'
def _onde(E, k): import estado; return estado.onde(E, k)
_DICA = [None]      # o último personagem visto: poupa a busca pela gente toda (só vale se ainda for ele)
def _eu(E):
    import estado
    k = _DICA[0]
    if not k or not _p(E, k).get('jogador'): k = _DICA[0] = estado.eu(E)
    return k if k and _vivo(E, k) else None
def _junto(E, k, eu=None): eu = eu or _eu(E); return bool(eu) and _vivo(E, k) and _onde(E, k) == _onde(E, eu)
def _poe(chave, v): return ['mundo', 'oculto', chave, 'poe', v]
def _r(E, *k): import estado; return estado.sorte(E, 'laco14|' + '|'.join(map(str, k)))
def _rf(E, *k): import estado; return estado.sorte_fixa(E, 'laco14|' + '|'.join(map(str, k)))
def _ap(E, ef, texto, tipo='laco', onde=None, quem=()):
    import estado
    if ef: estado.aplica(E, tipo, ef, onde=onde, quem=[q for q in quem if q], texto=texto)
def _alma(f, *a, senao=None, **k):
    """uma função de alma.py, se ela existe (as três partes da área se encontram aqui); senão, o `senao`"""
    try: m = __import__('alma')
    except ModuleNotFoundError: return senao
    g = getattr(m, f, None); return g(*a, **k) if g else senao
def _de(E, pid): return _alma('de', E, pid, senao={}) or {}
def _gn(E, pid, t): return _alma('_g', _p(E, pid), t, senao=t)      # os textos dizem "ele"; de uma mulher, "ela"
def _idade(p): return p.get('idade') if isinstance(p.get('idade'), int) else 0      # quem não tem idade escrita não entra em linha de amor (a lei dos vinte)
def _moradores(E, lid): return sorted(k for k, p in E['gente'].items() if isinstance(p, dict) and p.get('estado') == 'vivo' and p.get('lugar') == lid and not p.get('jogador'))
def _arruma(args):
    """as palavras de um comando: ([as soltas], {nome: valor})"""
    pos = []; op = {}
    for a in args or []:
        k, s, v = str(a).partition('=')
        if s and re.fullmatch(r'[a-z_]+', k): op[k] = v
        else: pos.append(str(a))
    return pos, op


# ---------- o vínculo ----------
CHEIO = ('farpas', 'grato', 'favor', 'sei', 'teve', 'marca3', 'x', 't', 'g')


def vinc(E, pid, ja=(), eu=None):
    """o vínculo de pid com o personagem (sempre inteiro, numa cópia); com `ja`, o do último efeito que o escreveu no mesmo evento"""
    eu = eu or _eu(E); v = (_p(E, pid).get('marca') or {}).get('vinculo')
    for f in ja or ():
        if list(f[:4]) == ['pessoa', pid, 'marca.vinculo', 'poe']: v = f[4]
    v = copy.deepcopy(v) if isinstance(v, dict) and v.get('de') == eu else {}
    o = dict(de=eu, t=None, g=0, d=_hoje(E), farpas=[], grato=None, favor={}, sei=[], teve=[], marca3=0, x={}); o.update(v); return o


def _grava(E, pid, v, ja=()):
    """os efeitos que gravam o vínculo (só o que tem) e põem a pessoa no índice"""
    w = dict(de=v['de'], d=v['d'], **{k: v[k] for k in CHEIO if v.get(k)}); vazio = len(w) == 2
    ef = [['pessoa', pid, 'marca.vinculo', 'poe', None if vazio else w]]; L = _oc(E).get('alma/vinc') or []
    for f in ja or ():
        if list(f[:4]) == ['mundo', 'oculto', 'alma/vinc', 'poe']: L = f[4] or []
    if not vazio and pid not in L:
        L = list(L) + [pid]
        while len(L) > V.VINC_MAX:
            fora = next((k for k in L[:-1] if not _vivo(E, k)), None) or next((k for k in L[:-1] if not vinc(E, k)['farpas'] and not vinc(E, k)['grato'] and not vinc(E, k)['t']), L[0]); L.remove(fora)
        ef.append(_poe('alma/vinc', L))
    return ef


def _com(E): return [k for k in _oc(E).get('alma/vinc') or [] if _vivo(E, k)]
def farpas(E, pid): return vinc(E, pid)['farpas'] if _eu(E) else []
def _farpa(v, k): return next((f for f in v['farpas'] if f['k'] == k), None)
def _piso(v):
    if not v['farpas']: return 0
    return max(max(V.PISO_SANGUE, V.PISO * f['p']) if f['k'] == 'sangue' else V.PISO * f['p'] for f in v['farpas'])


def piso(E, pid, de, d):
    """o rancor não desce abaixo do piso da maior farpa: recebe a soma dict(a, r) que ia entrar e devolve a que cabe"""
    v = (_p(E, pid).get('marca') or {}).get('vinculo')
    if not isinstance(v, dict) or v.get('de') != de or not v.get('farpas') or (d or {}).get('r', 0) >= 0: return d
    r = ((_p(E, pid).get('afeto') or {}).get(de) or {}).get('r', 0)
    return dict(d, r=max(d['r'], min(0, _piso(v) - r)))


def irmao(E, pid): return bool(G.vale(E)) and vinc(E, pid)['t'] == 'irmao'
def irmaos(E): return [k for k in _com(E) if irmao(E, k)]
def escondido(E): return bool(G.vale(E)) and (_oc(E).get('alma/escondido') or 0) >= _hoje(E)


def _entra_farpa(E, pid, v, k, p, quem=None, dia=None, **mais):
    """põe a farpa no vínculo v. False se não entrou (três maiores do que ela)"""
    velha = _farpa(v, k); p = max(V.P_DE[0], min(V.P_DE[1], p)); p = V.P_DE[1] if velha or k in v['teve'] else p
    f = dict(k=k, d=dia or _hoje(E), p=p, quem=quem, erros=(velha or {}).get('erros', 0), ult=_hoje(E), **{a: b for a, b in mais.items() if b})
    if velha: v['farpas'].remove(velha)
    elif len(v['farpas']) >= V.FARPA_MAX:
        m = min(v['farpas'], key=lambda x: (x['p'], x['d']))
        if m['p'] > p: return False
        v['farpas'].remove(m)
    v['farpas'].append(f); v['teve'] = sorted(set(v['teve']) | {k}); return True


# ---------- o que as outras áreas escrevem ----------
def farpa_ef(E, pid, k, p=3, quem=None, ja=()):
    """a farpa e a memória −p dela (quem chama não soma outra)"""
    import gente
    eu = _eu(E)
    if not G.vale(E) or not eu or not _vivo(E, pid) or pid == eu or k not in V.FARPAS: return []
    v = vinc(E, pid, ja); ef = gente.lembra(E, pid, eu, V.FARPA_LEMBRA[k].format(quem=_nm(E, quem) if quem else 'um dos meus'), -p)
    return ef + (_grava(E, pid, v, ja) if _entra_farpa(E, pid, v, k, p, quem) else [])


def tira_farpa_ef(E, pid, k, ja=()):
    """a farpa some, com o rancor dela (−8 × p)"""
    eu = _eu(E)
    if not G.vale(E) or not eu or not _vivo(E, pid): return []
    v = vinc(E, pid, ja); f = _farpa(v, k)
    if not f: return []
    v['farpas'].remove(f); return _grava(E, pid, v, ja) + [['pessoa', pid, f'afeto.{eu}', 'soma', dict(a=0, r=-V.PISO * f['p'])]]


def grato_ef(E, pid, n, o_que, ja=()):
    """a gratidão: fica a maior (a memória de peso é de quem chama)"""
    if not G.vale(E) or not _eu(E) or not _vivo(E, pid) or _p(E, pid).get('jogador'): return []
    v = vinc(E, pid, ja)
    if (v['grato'] or {}).get('n', 0) >= n: return []
    v['grato'] = dict(n=n, d=_hoje(E), o_que=o_que); return _grava(E, pid, v, ja)


def porta_ef(E, pid, porta, ja=()):
    """abre uma porta para a trégua com quem quer mal ao personagem"""
    if not G.vale(E) or not _eu(E) or not _vivo(E, pid) or porta not in V.PORTAS: return []
    v = vinc(E, pid, ja)
    if porta in v['x'].get('portas', []): return []
    v['x'] = dict(v['x'], portas=v['x'].get('portas', []) + [porta]); return _grava(E, pid, v, ja)


def visto_ef(E, pid, ja=()):
    """a visita (ou o que vale por ela): conta como terem estado juntos hoje"""
    if not G.vale(E) or not _eu(E) or not _vivo(E, pid): return []
    v = vinc(E, pid, ja); v['x'] = dict(v['x'], visto=_hoje(E)); return _grava(E, pid, v, ja)


def cruzou_ef(E, pid, ja=()):
    """o personagem cruzou o limite de pid (o `nunca` dele): fica anotado, e é motivo de `nao_posso_mais`; o amigo do peito se afasta"""
    eu = _eu(E)
    if not G.vale(E) or not eu or not _vivo(E, pid): return []
    v = vinc(E, pid, ja); v['x'] = dict(v['x'], cruzou=_hoje(E)); ef = _grava(E, pid, v, ja)
    return ef + ([['pessoa', pid, f'afeto.{eu}', 'soma', dict(a=-12, r=0)]] if _degrau(E, pid) == 'amigo do peito' else [])


def _degrau(E, pid): import gente; eu = _eu(E); return gente.degrau(E, pid, eu)[0] if eu else 'conhecido'
def _afeto(E, pid): import gente; eu = _eu(E); return gente.afeto(E, pid, eu) if eu else (0, 0)


# ---------- a alavanca e o choque (§5) ----------
def alavanca(E, pid):
    """por onde se move esta pessoa, do mais fraco: [(parte, k, texto)], de deve, esconde, teme e quer. O mandante, o inimigo que recruta e a casa que chantageia usam esta conta, e nenhuma outra (só o Mestre)"""
    d = _de(E, pid); out = []
    x = d.get('deve') or {}
    if x.get('k'): out.append((8 if x['k'] in ('prata', 'aposta', 'aluguel') else 4, 'deve', x['k'], x.get('o_que') or x['k']))
    x = d.get('segredo') or {}
    if x.get('k'): out.append((3 + 2 * (x.get('peso') or 1), 'esconde', x['k'], x.get('t') or x['k']))
    for n, parte in ((3, 'teme'), (2, 'quer')):
        x = d.get(parte)
        if x and (parte != 'quer' or d.get('feito') != 'feito'): out.append((n, parte, x, d.get(parte + '_t') or x))      # a chave, e a frase para quem lê
    return [t[1:] for t in sorted(out, key=lambda t: -t[0])]


def _k(x): return x.get('k') if isinstance(x, dict) else x
def choque(E, a, b):
    """a frase do porquê dois não se bicam, ou None: os desejos que chocam, ou o segredo de um que é o que o outro procura"""
    A, B = _de(E, a), _de(E, b)
    if not A or not B: return None
    qa, qb = _k(A.get('quer')), _k(B.get('quer')); D = getattr(__import__('tabelas_alma'), 'DESEJOS', {}); ch = lambda k: (D.get(k) or {}).get('choca') or ()
    if qb and qa and (qb in ch(qa) or qa in ch(qb)): return f'{_nm(E, a)} e {_nm(E, b)} puxam para lados opostos: o que um quer desfaz o que o outro quer'
    for x, y, X, Y in ((a, b, A, B), (b, a, B, A)):
        if y in ((X.get('segredo') or {}).get('sabe') or []): return f'{_nm(E, y)} sabe de {_nm(E, x)} uma coisa que não se diz'
        if (X.get('segredo') or {}).get('com') == y: return f'há uma coisa entre {_nm(E, x)} e {_nm(E, y)} que não se diz'      # é parte do segredo, e não sabe dele
        if X.get('quer_alvo') == y and X.get('feito') != 'feito': return f'o que {_nm(E, x)} quer passa por {_nm(E, y)}'
    return None


# ---------- o ritmo: a semana, a caixa, a mesa ----------
def _semana(E):
    """já dá para um ato vindo dos laços tocar o personagem? (um por semana; com 5 abertos na caixa, nenhum)"""
    import caixa
    return _hoje(E) - (_oc(E).get('alma/semana') or -99) >= 7 and len(caixa.abertos(E)) < 5
def _semana_ef(E): return [_poe('alma/semana', _hoje(E))]
# A FILA DAS LINHAS: um turno dura vários dias, e a MESA só se lê no fim dele. A linha espera em alma/fila até uma MESA a mostrar: [{n: o turno em que nasceu, d: o dia, t: o texto, s: o sinal, se é um}].
# A MESA do turno que abre mostra as dos turnos já fechados (os sinais na frente); na primeira virada desse turno, o que ela mostrou sai da fila, e só então o sinal conta como visto.
def _turno(E): return (E.get('turno') or {}).get('n') or 0
def _fila(E): return _oc(E).get('alma/fila') or []
def _dita(x): return x['t'][:1].upper() + x['t'][1:] + '.'
def _cabem(E, so_velhas=False):
    """as linhas da fila que a MESA mostra, na ordem: a primeira sempre; as outras, enquanto cabem em V.LINHA_BYTES. A que nasce hoje nunca empurra a que já estava"""
    n = _turno(E); out = []; g = 0
    for x in sorted(_fila(E), key=lambda x: (x['n'] >= n, x['n'] < n and not x.get('s'))):
        g += len(_dita(x).encode()) + bool(out)
        if out and g > V.LINHA_BYTES: break
        out.append(x)
    return [x for x in out if x['n'] < n] if so_velhas else out


def _linha(E, texto, sinal=None):
    """a linha para a mesa: os efeitos que a põem na fila. [] se ela já está lá, ou se a fila está cheia de sinais. `sinal`: dict(q='trai'|'falso'|'tregua', pid, k, i)"""
    L = list(_fila(E))
    if any(x['t'] == texto for x in L): return []
    while len(L) >= V.FILA_MAX:
        fora = next((x for x in L if not x.get('s')), None)
        if not fora: return []
        L.remove(fora)
    return [_poe('alma/fila', L + [dict(n=_turno(E), d=_hoje(E), t=texto, **({'s': sinal} if sinal else {}))])]


def _saiu(E):
    """as linhas que a MESA deste turno mostrou, e que ainda não deixaram a fila"""
    return _cabem(E, True) if _oc(E).get('alma/fila_n') != _turno(E) else []


def _fila_anda(E):
    """a primeira virada do turno: o que a MESA mostrou sai da fila, e o sinal que ela mostrou passa a ser visto"""
    if _oc(E).get('alma/fila_n') == _turno(E) or not any(x['n'] < _turno(E) for x in _fila(E)): return
    foi = _saiu(E); o = _oc(E); sn = list(o.get('alma/sinais') or []); t = o.get('alma/trai'); ef = []
    for s in (x['s'] for x in foi if x.get('s')):
        if s['q'] in ('trai', 'falso'): sn = sn[-5:] + [_do_sinal(E, s)]
        if s['q'] == 'trai' and t and t['quem'] == s['pid']: t = dict(t, vistos=t['vistos'] + [[s['i'], _hoje(E)]])
        if s['q'] == 'tregua' and _vivo(E, s['pid']) and (v := vinc(E, s['pid'], ef))['t'] == 'tregua': v['x'] = dict(v['x'], mostrou=True); ef += _grava(E, s['pid'], v, ef)
    fica = [x for x in _fila(E) if x not in foi and (x.get('s') or _hoje(E) - x['d'] <= V.FILA_DIAS) and not (x.get('s') and not _vivo(E, x['s']['pid']))]
    _ap(E, ef + [_poe('alma/fila', fica or None), _poe('alma/fila_n', _turno(E))] + ([_poe('alma/sinais', sn)] if sn != (o.get('alma/sinais') or []) else []) + ([_poe('alma/trai', t)] if t != o.get('alma/trai') else []), '(segredo do Mestre) o que a mesa já disse', tipo='mestre')


def _do_sinal(E, s): return dict(pid=s['pid'], k=s['k'], i=s['i'], dia=_hoje(E), vero=s['q'] == 'trai')
def _sinais(E):
    """os sinais que o personagem viu, do mais velho: os já contados e os que a MESA deste turno mostrou"""
    return list(_oc(E).get('alma/sinais') or []) + [_do_sinal(E, x['s']) for x in _saiu(E) if x.get('s') and x['s']['q'] in ('trai', 'falso')]
def _vistos(E, t): return len(t['vistos']) + sum(1 for x in _saiu(E) if x.get('s') and x['s']['q'] == 'trai' and x['s']['pid'] == t['quem'])


def _passo(E, k, dias):
    """os primeiros de cada coisa chegam aos poucos: [] se este já se abriu, os efeitos que o abrem, ou None (ainda não: fica na espera)"""
    import fila
    ja = _oc(E).get('alma/passos') or []
    if k in ja: return []
    if _hoje(E) - (_oc(E).get('alma/dia0') or _hoje(E)) < dias: return None
    if fila.vez(E, 'alma'): return fila.marca_ef(E, 'alma', k) + [_poe('alma/passos', ja + [k])]
    _ap(E, fila.espera_ef(E, 'alma'), '(segredo do Mestre) a vez dos laços', tipo='variedade'); return None


def _caixa(E, de, k, pede, opcoes, padrao, prazo=14, motivo='', custos=None, mais=(), **reg):
    """um pedido vindo dos laços. A letra só anota o que se respondeu (e o que ela custa na hora): quem a cumpre é a virada, com o vínculo daquele dia"""
    import caixa
    if not _semana(E): return None
    ef = {l: [_poe(f'alma/letra/{de}', dict(reg, k=k, letra=l, dia=_hoje(E)))] + list((custos or {}).get(l) or []) for l in opcoes}
    g = lambda t: _alma('_g', _p(E, de), t, senao=t); pede = g(pede); opcoes = {l: g(t) for l, t in opcoes.items()}      # de uma mulher, "ela"
    return caixa.nova(E, de, pede, _hoje(E) + prazo, opcoes, ef, padrao, motivo=g(motivo), tipo='caixa', mais=_semana_ef(E) + list(mais))


def _letras(E):
    for c in sorted(x for x in _oc(E) if x.startswith('alma/letra/')):
        r = _oc(E)[c]; pid = c[len('alma/letra/'):]
        if not isinstance(r, dict) or r.get('k') not in LETRAS: continue
        _ap(E, [_poe(c, None)], '(segredo do Mestre) a resposta se cumpre', tipo='mestre')
        if _vivo(E, pid) or r.get('morto'):
            try: LETRAS[r['k']](E, pid, r['letra'], r)
            except SystemExit: pass                       # o que já não cabe (a prata que se foi, a peça que mudou de mão) não acontece


# ---------- 4.2 a farpa: nasce, dura, vence, tira-se ----------
def _casa(texto, L): return next((k for pad, k in L if (re.search(pad, texto) if pad[0] == '^' or pad[-1] == '$' else pad in texto)), None)


def _obra_que_matou(E, eu, morto):
    """a peça da mão do personagem que matou `morto` (o nome): a que está com quem lembra "com a peça que me fez, matei X" """
    q = next((k for k, p in sorted(E['gente'].items()) if isinstance(p, dict) and any(m.get('de') == eu and m.get('o_que', '').endswith(f'matei {morto}') for m in p.get('memoria') or [])), None)
    L = [i for i, it in sorted(E['itens']['itens'].items()) if it.get('tipo') == 'arma' and it.get('feito_por') == eu and it.get('dono') == q]
    return max(L, key=lambda i: (bool(E['itens']['itens'][i].get('uso')), E['itens']['itens'][i].get('cat', 0)), default=None) if q else None


def _quem_da_farpa(E, eu, k, texto):
    morto = texto.split('matou ', 1)[1].strip() if k in ('mao_armada', 'sangue') and 'matou ' in texto else None
    return dict(morto=morto, peca=_obra_que_matou(E, eu, morto) if morto and k == 'mao_armada' else None)


def _colhe(E, eu, dia, entrada=False):
    """as memórias do dia que acabou: a de −3 ou pior vira farpa; a boa que diz vida ou presente vira gratidão. (Na entrada, dia = None: todas.)"""
    ef = []; surdo = (_p(E, eu).get('marca') or {}).get('surdo') or {}; ontem_bom = {}
    for pid, p in sorted(E['gente'].items()):
        if not isinstance(p, dict) or p.get('estado') != 'vivo' or p.get('jogador'): continue
        v = None
        for m in p.get('memoria') or []:
            if m.get('de') != eu or (dia is not None and m['dia'] != dia): continue
            if m['peso'] >= 2: ontem_bom[pid] = p.get('lugar')
            if m['peso'] <= -3 and (k := _casa(m['o_que'], V.FARPA_DE)):
                v = v or vinc(E, pid)
                if any(f['k'] == k and f['d'] >= m['dia'] for f in v['farpas']): continue      # a que farpa_ef já pôs
                _entra_farpa(E, pid, v, k, -m['peso'], dia=m['dia'], **_quem_da_farpa(E, eu, k, m['o_que'])); v['_mudou'] = True
            elif m['o_que'] == 'cumpriu o pedido de confiança' and _farpa(v or vinc(E, pid), 'esperou'):      # o pedido refeito: a espera acabou
                v = v or vinc(E, pid); f = _farpa(v, 'esperou'); v['farpas'].remove(f); v['_mudou'] = True; ef.append(['pessoa', pid, f'afeto.{eu}', 'soma', dict(a=0, r=-V.PISO * f['p'])])
            elif m['peso'] > 0 and (n := _casa(m['o_que'], V.GRATO_DE)):
                v = v or vinc(E, pid)
                if (v['grato'] or {}).get('n', 0) >= n or (v['x'].get('quitou') or 0) >= m['dia']: continue
                v['grato'] = dict(n=n, d=max(m['dia'], _hoje(E) - V.GRATO_AZEDA + 1) if entrada else m['dia'], o_que=m['o_que']); v['_mudou'] = True
        if dia is not None and surdo.get(pid) == dia and len(_moradores(E, p.get('lugar'))) > 1:
            v = v or vinc(E, pid)
            if not _farpa(v, 'vergonha'): _entra_farpa(E, pid, v, 'vergonha', 3, dia=dia); v['_mudou'] = True
        if v and v.pop('_mudou', None): ef += _grava(E, pid, v, ef) + _ao_piso(E, pid, eu, v)
    if dia is not None: ef += _outro_lado(E, eu, ontem_bom, ef)
    return ef


def _ao_piso(E, pid, eu, v):
    r = _afeto(E, pid)[1]; n = _piso(v) - r
    return [['pessoa', pid, f'afeto.{eu}', 'soma', dict(a=0, r=n)]] if n > 0 and v['farpas'] else []


def _outro_lado(E, eu, bons, ja):
    """quem viu ontem o personagem fazer o bem a um inimigo seu, no mesmo lugar (só quem já tem alguma coisa com ele se importa)"""
    ef = []
    for x, lid in sorted(bons.items()):
        for q in _moradores(E, lid):
            if q == x or (_p(E, q).get('lacos') or {}).get(x) not in ('inimigo', 'rival') or not (_p(E, q).get('afeto') or {}).get(eu): continue
            v = vinc(E, q, list(ja) + ef)
            if _farpa(v, 'outro_lado') or _hoje(E) - (v['x'].get('outro') or -99) < V.MES: continue
            v['x']['outro'] = _hoje(E)
            if _entra_farpa(E, q, v, 'outro_lado', 3, quem=x): ef += _grava(E, q, v, list(ja) + ef) + _ao_piso(E, q, eu, v)
    return ef


def _ela(E, pid, t):
    """os textos das farpas dizem "ela" (a pessoa); de um homem, a tela diz "ele" """
    return t if __import__('gente')._dela(_p(E, pid)) else re.sub(r'\b(d|n)?ela\b', lambda m: (m[1] or '') + 'ele', t).replace('ter sido escolhida', 'ter sido escolhido').replace('você a ', 'você o ')
def _quer(E, pid, k): return _ela(E, pid, V.FARPAS[k][3])


def _jeitos(E, pid, f):
    """os três jeitos na ordem sorteada (a da pessoa e da farpa): [(o que vale: 0 certo, 1 meio, 2 pior; o texto; o custo)]"""
    L = [(i, _ela(E, pid, x[0]), x[1]) for i, x in enumerate(V.FARPAS[f['k']][2]) if x]; _rf(E, 'jeitos', pid, f['k'], f['d']).shuffle(L); return L


def _custo_diz(c):
    out = ['o pedido inteiro, sem paga'] if c.get('refaz') else []
    if c.get('blocos'): out.append(f"{c['blocos']} bloco{'s' if c['blocos'] > 1 else ''}")
    if c.get('prata'): out.append(f"{c['prata']} de prata")
    if c.get('bem'): out.append(f"{c['bem'][1]} de {c['bem'][0].split(':')[0]}")
    if c.get('fama'): out.append(f"fama {c['fama']}".replace('-', '−'))
    if c.get('peca'): out.append('a peça sai do mundo' if c['peca'] == 'some' else 'a peça fica com quem a recebe')
    if c.get('feito'): out.append('já feito em cena')
    return ', '.join(out) or 'nada'


def _cobra_custo(E, eu, pid, c, op, f=None, longe=False):
    """confere e devolve os efeitos do custo de um ato (o tempo, à parte): sai com uma frase se não cabe"""
    p = _p(E, eu); q = _p(E, pid); ef = []
    if not (longe or c.get('longe')) and not _junto(E, pid, eu): sys.exit(f"{q.get('nome')} não está aqui: é cara a cara. Nada mudou.")
    if c.get('prata'):
        if p.get('moedas', 0) < c['prata']: sys.exit(f"isso custa {c['prata']} de prata, e {p['nome']} tem {p.get('moedas', 0)}. Nada mudou.")
        ef += [['pessoa', eu, 'moedas', 'soma', -c['prata']], ['estoque', q['lugar'], 'prata', 'soma', c['prata']] if c.get('ao_lugar') else ['pessoa', pid, 'moedas', 'soma', c['prata']]]
    if c.get('bem'):
        b, n = c['bem']
        if (p.get('carga') or {}).get(b, 0) < n: sys.exit(f"isso gasta {n} de {b.split(':')[0]}, e {p['nome']} leva {(p.get('carga') or {}).get(b, 0)}. Nada mudou.")
        ef.append(['pessoa', eu, f'carga.{b}', 'soma', -n])
    if c.get('fama'): ef.append(['pessoa', eu, 'fama', 'soma', c['fama']])
    if c.get('peca'):
        i = op.get('peca') or (f or {}).get('peca'); it = E['itens']['itens'].get(i or '')
        if not it: sys.exit('diga qual peça: `peca=ITEM`. Nada mudou.')
        if it.get('dono') != eu: sys.exit(f"{it['nome']} não está com {p['nome']}: primeiro é preciso tê-la na mão. Nada mudou.")
        if nao := __import__('forja_alta').ocupada_nao(E, i): sys.exit(nao)      # a peça numa obra, ou na bancada de outro
        if (f or {}).get('peca') and c['peca'] == 'some' and i != f['peca']: sys.exit('a peça tem de ser aquela, a que matou. Nada mudou.')
        if c.get('a_coisa') and (f or {}).get('peca') and i != f['peca']: sys.exit('tem de ser a coisa dela, e não outra. Nada mudou.')
        if c.get('acima') and it.get('cat', 0) < 1: sys.exit('a coisa igual tem de ser Incomum ou melhor. Nada mudou.')
        ef += [['item', i, 'some']] if c['peca'] == 'some' else ([['item', i, 'uso', 'poe', None]] if it.get('uso') else []) + [['item', i, 'dono', 'poe', pid], ['item', i, 'historia', 'junta', f"Dia {_hoje(E)}: {p['nome']} deu a {q['nome']}"]]
    if c.get('feito') and 'feito' not in op.get('_pos', ()): sys.exit('isso se faz em cena, e depois se escreve: a mesma ordem com `feito` no fim. Nada mudou.')
    return ef


def _gasta(E, eu, blocos, ef, texto, quem=()):
    """o ato, com o tempo dele: os efeitos vão no primeiro bloco"""
    import ato
    if not blocos: return _ap(E, ef, texto, quem=(eu,) + tuple(quem), onde=_onde(E, eu))
    n, pq = ato.passa(E, eu, blocos, 'laco', esforco='leve', texto=texto, mais=lambda i: ef if i == 0 else [], para=False)
    if not n: sys.exit(f'não se fez: {pq}')


def _refaz(E, eu, pid):
    """o mesmo pedido de confiança, agora sem paga: volta às missões dele (missao_fim ou o repara o fecham). None se não era um pedido desses"""
    import classe
    ms = dict((_p(E, eu).get('marca') or {}).get('missoes') or {})
    if pid in ms: return []
    if 'deixou o pedido de confiança' not in ' '.join(m['o_que'] for m in _p(E, pid).get('memoria') or [] if m.get('de') == eu): return None
    m = classe._pedido(E, pid, eu); m.update(dia=_hoje(E), ate=_hoje(E) + m['prazo'], abates0=(_p(E, eu).get('marca') or {}).get('abates', 0), paga=0, segredo=None, refeito=True); ms[pid] = m
    return [['pessoa', eu, 'marca.missoes', 'poe', ms]]


def c_repara(E, eu, args):
    """`repara PID [N] [k=FARPA] [peca=ITEM] [feito]`: os três jeitos com o preço; com N, o ato"""
    import gente
    pos, op = _arruma(args); op['_pos'] = pos
    if not pos: sys.exit('uso: repara PESSOA [1|2|3] [k=FARPA] [peca=ITEM] [feito]')
    pid = pos[0]; q = E['gente'].get(pid) or sys.exit(f'não há a pessoa "{pid}"'); v = vinc(E, pid)
    if not v['farpas']: sys.exit(f"não há nada a acertar com {q['nome']} (que se veja)")
    f = _farpa(v, op['k']) if op.get('k') else max(v['farpas'], key=lambda x: (x['p'], -x['d']))
    if not f: sys.exit(f"com {q['nome']}, a farpa é: {', '.join(x['k'] for x in v['farpas'])}")
    nome, frase, *_ = V.FARPAS[f['k']]; nome = _ela(E, pid, nome); quer = _quer(E, pid, f['k']); L = _jeitos(E, pid, f); fech = {k: d for k, d in (f.get('fechado') or {}).items() if d > _hoje(E)}
    if f['erros'] >= V.ERROS: sys.exit(f"{q['nome']} não ouve mais sobre isso. Só uma trégua abre essa porta (`alma.py tregua {pid}`).")
    n = next((x for x in pos[1:] if x.isdigit()), None)
    if n is None:
        out = [f"{q['nome']}: \"{frase}\" ({nome})"] + ([f"  o que se sabe: {quer}"] if f['k'] in v['sei'] else [])
        for i, (vale, t, c) in enumerate(L, 1):
            fim = 'é isto' if vale == 0 and f['k'] in v['sei'] else 'fechado por ora' if str(vale) in fech else '?'
            out.append(f"  {i}. {t} · custa: {_custo_diz(c)} · {fim}")
        return '\n'.join(out)
    if not 1 <= int(n) <= len(L): sys.exit(f'os jeitos vão de 1 a {len(L)}')
    vale, t, c = L[int(n) - 1]
    if str(vale) in fech: sys.exit(f"esse jeito não: {q['nome']} ainda se lembra da última vez (até o Dia {fech[str(vale)]})")
    if vale == 1 and f.get('meio'): sys.exit(f"isso já foi feito uma vez, e {q['nome']} viu. Falta o resto.")
    if c.get('refaz'):
        r = _refaz(E, eu, pid) if 'feito' not in pos else None
        if r is not None:
            if not r: sys.exit(f"o pedido de {q['nome']} já está aberto outra vez: é fazê-lo")
            if not _junto(E, pid, eu): sys.exit(f"{q['nome']} não está aqui: é cara a cara. Nada mudou.")
            _ap(E, r, f"{_nm(E, eu)} toma de novo o pedido de {q['nome']}, sem paga", quem=(eu, pid)); return f"{q['nome']} diz outra vez o que queria, e não fala em paga. O pedido está aberto de novo."
        if 'feito' not in pos: sys.exit('o que ela esperava se faz em cena, e depois se escreve: a mesma ordem com `feito` no fim. Nada mudou.')
    ef = _cobra_custo(E, eu, pid, c, op, f)
    if vale == 0:
        v['farpas'].remove(f); v['sei'] = [k for k in v['sei'] if k != f['k']]
        ef += _grava(E, pid, v) + gente.lembra(E, pid, eu, V.CERTO_LEMBRA, 2) + [['pessoa', pid, f'afeto.{eu}', 'soma', dict(a=0, r=-V.PISO * f['p'])]]
        if c.get('abre'): v['x'] = dict(v['x'], sabe=_hoje(E)); ef[:] = [f for f in ef if f[2:4] != ['marca.vinculo', 'poe']] + _grava(E, pid, v)
        out = f"{q['nome']} não diz nada por um tempo. Depois fala de outra coisa, e a farpa se foi."
    elif vale == 1:
        r = _afeto(E, pid)[1]; f['p'] = max(V.P_DE[0], f['p'] - 1); f['meio'] = True; n_ = max(-V.PISO, min(0, _piso(v) - r))
        ef += _grava(E, pid, v) + ([['pessoa', pid, f'afeto.{eu}', 'soma', dict(a=0, r=n_)]] if n_ else []); out = f"{q['nome']} aceita, e não é isso. Dói menos, e continua ali."
    else:
        f['erros'] += 1; f['fechado'] = dict(fech, **{str(vale): _hoje(E) + V.FECHA}); v['sei'] = sorted(set(v['sei']) | {f['k']}) if f['erros'] < V.ERROS else v['sei']
        ef += _grava(E, pid, v) + gente.lembra(E, pid, eu, 'veio falar do que houve, e piorou', -1)
        out = f"{q['nome']} fecha a cara. Foi pior do que calar." + (f' Mas no erro se viu uma coisa: {quer}.' if f['erros'] < V.ERROS else ' Não vai ouvir outra vez.')
    _gasta(E, eu, c.get('blocos', 0), ef, f"{_nm(E, eu)} tenta acertar o que há com {q['nome']}: {t}", quem=(pid,)); return out


def c_mostra(E, eu, args):
    """`descobre PID [k=FARPA] de=QUEM`: o jeito certo, pela boca de quem conhece a pessoa (parente ou amigo dela) ou por uma hora com ela (Empatia 70)"""
    import gente, atributos
    pos, op = _arruma(args); pid = pos[0] if pos else sys.exit('uso: descobre PESSOA [de=QUEM a conhece] [k=FARPA]')
    v = vinc(E, pid); f = _farpa(v, op['k']) if op.get('k') else max(v['farpas'], key=lambda x: x['p'], default=None)
    if not f: sys.exit(f'não há nada a acertar com {_nm(E, pid)} (que se veja)')
    if f['k'] in v['sei']: return f"Já se sabe: {_quer(E, pid, f['k'])}."
    de = op.get('de')
    if de:
        if not _junto(E, de, eu): sys.exit(f'{_nm(E, de)} não está aqui. Nada mudou.')
        if not ((_p(E, de).get('lacos') or {}).get(pid) or (_p(E, pid).get('lacos') or {}).get(de)): sys.exit(f'{_nm(E, de)} não conhece {_nm(E, pid)} tão de perto. Nada mudou.')
        if _degrau(E, de) not in ('amigo', 'amigo do peito') and 'ganhou' not in pos: sys.exit(f'{_nm(E, de)} ainda não tem essa amizade com você: é um pedido pequeno (`fala.py conta {de} pequeno`, depois `pede`), e, se ganhou, a mesma ordem com `ganhou`. Nada mudou.')
    else:
        if not _junto(E, pid, eu): sys.exit(f'{_nm(E, pid)} não está aqui. Nada mudou.')
        if atributos.le(E, _p(E, eu), 'Empatia') < 70: sys.exit(f'{_nm(E, eu)} não lê isso no rosto de ninguém (pede Empatia 70). Quem a conhece de perto pode dizer: `de=PESSOA`. Nada mudou.')
    v['sei'] = sorted(set(v['sei']) | {f['k']}); _gasta(E, eu, 1, _grava(E, pid, v), f'{_nm(E, eu)} quer entender {_nm(E, pid)}', quem=(pid,)); return f"Entende-se: {_quer(E, pid, f['k'])}."


def _amigos_dela(E, pid, eu): return [k for k in sorted((_p(E, pid).get('lacos') or {})) if k != eu and _vivo(E, k) and not _p(E, k).get('jogador')]
def _guarda(E, lid, fora=()): return next((k for k in _moradores(E, lid) if _p(E, k).get('papel') in ('guarda', 'capitão') and k not in fora), None)


def _farpas_andam(E, eu):
    """a farpa que ninguém tira: a cada 28 dias mostra-se (uma por semana, com o personagem perto); no prazo, a consequência (uma vez). True se tocou o personagem"""
    import gente, noticias, estado
    hoje = _hoje(E); perto = []
    for pid in _com(E):
        for f in vinc(E, pid)['farpas']:
            if hoje - f['d'] >= V.FARPAS[f['k']][4] and not f.get('venceu'): return _farpa_vence(E, eu, pid, f['k'])
            if hoje - f['ult'] >= V.DURA: perto.append((not _junto(E, pid, eu), f['ult'], pid, f['k']))
    for longe, _, pid, k in sorted(perto):
        ini = _passo(E, 'farpa', 7) if not longe else []
        if ini is None: return False
        ve = not longe and _mostra(E, pid, k); t = _frase(E, pid, k); _farpa_dura(E, eu, pid, k, ve, ini)
        if not ve: continue
        com = [p for l_, _, p, k_ in sorted(perto) if k_ == k and p != pid and not l_ and _mostra(E, p, k)][:V.DURA_JUNTA - 1]      # a mesma farpa, e o mesmo dia: uma linha só
        for p in com: _farpa_dura(E, eu, p, k, True)
        if com: ns = [_nm(E, p) for p in [pid] + com]; t = V.DURA_VEZ[_farpa(vinc(E, pid), k)['n'] - 1].format(f"{', '.join(ns[:-1])} e {ns[-1]} {V.FARPAS[k][5][-1]}")
        _ap(E, _linha(E, t) + _semana_ef(E), '(segredo do Mestre) o que a mesa vai ver da farpa', tipo='mestre'); return True
    return False


def _mostra(E, pid, k): return _farpa(vinc(E, pid), k).get('n', 0) < (1 if k in V.DURA_UMA else V.DURA_VE)      # depois de tantas vezes já se sabe: o que ela faz, faz calada
def _frase(E, pid, k): L = V.FARPAS[k][5][:-1]; return L[(_rf(E, 'frase', pid, k).randrange(len(L)) + _farpa(vinc(E, pid), k).get('n', 0)) % len(L)].format(n=_nm(E, pid))      # cada pessoa começa por uma, e a vez seguinte é outra


def _farpa_dura(E, eu, pid, k, ve, ini=()):
    """mais DURA dias de uma farpa: o que ela faz (`ve`: e a MESA o diz, e conta a vez)"""
    import gente
    v = vinc(E, pid); f = _farpa(v, k); f['ult'] = _hoje(E); q = _p(E, pid); faz = V.FARPA_DURA[k]; ef = list(ini)
    if faz == 'boca':
        x = [z for z in _amigos_dela(E, pid, eu) if _p(E, z).get('lugar') == q['lugar']] or [z for z in _moradores(E, q['lugar']) if z != pid]
        if x: ef += gente.lembra(E, _r(E, 'boca', pid).choice(x), eu, f"ouviu de {q['nome']} o que houve", -1)
    elif faz == 'guarda' and not f.get('disse') and (g := _guarda(E, q['lugar'], (pid,))): f['disse'] = True; ef += gente.lembra(E, g, eu, f"{q['nome']} deu queixa", -2)
    if k == 'ausente': ef.append(['pessoa', pid, f'afeto.{eu}', 'soma', dict(a=-6, r=0)])
    if ve: f['n'] = f.get('n', 0) + 1
    ef = _grava(E, pid, v) + ef
    if ve: _ap(E, ef, f"o que há entre {q['nome']} e {_nm(E, eu)}", tipo='variedade', onde=q['lugar'])
    else: _ap(E, ef, '(segredo do Mestre) a farpa dura', tipo='mestre')


def _farpa_vence(E, eu, pid, k):
    import gente, noticias, regiao
    v = vinc(E, pid); f = _farpa(v, k); f['venceu'] = hoje = _hoje(E); q = _p(E, pid); lid = q['lugar']; ef = _grava(E, pid, v); n = q['nome']; eu_n = _nm(E, eu); noti = None
    if k == 'mao_armada':
        xs = sorted((_idade(_p(E, x)) or 99, x) for x in gente.parentes(E, pid) if x != eu and not _p(E, x).get('jogador') and _farpa(vinc(E, x), k) is None)
        if xs and xs[0][0] < (_idade(q) or 99):
            v['farpas'].remove(f); ef = _grava(E, pid, v); x = xs[0][1]; w = vinc(E, x); _entra_farpa(E, x, w, k, f['p'], morto=f.get('morto'), peca=f.get('peca')); ef += _grava(E, x, w, ef) + _ao_piso(E, x, eu, w)
            ef += _linha(E, f'{n} já não olha para você; quem olha é {_nm(E, x)}')
    elif k == 'esperou':
        z = next((x for x in _com(E) if vinc(E, x)['t'] == 'rival' and x != pid), None)
        ef += _linha(E, _rf(E, 'esperou', pid, f['d']).choice(V.ESPEROU_VENCE).format(n=n, z=_nm(E, z) if z else V.ESPEROU_OUTRO)) + (gente.lembra(E, pid, z, 'fez o que eu tinha pedido', 2) if z else [])
    elif k == 'palavra':
        for x in _amigos_dela(E, pid, eu)[:2]: ef += gente.lembra(E, x, eu, f'{n} avisou: com ele, só com penhor', -1)
    elif k == 'vergonha':
        if _semana(E) and _junto(E, pid, eu):
            _ap(E, ef, '(segredo do Mestre) a farpa venceu', tipo='mestre')
            return bool(_caixa(E, pid, 'desafio', 'que você meça com ele, na praça, aquilo em que ele é melhor', {'a': f'aceito ({V.DESAFIO:.0%} de você ser o melhor: fama +1; senão, fama −1; a farpa sai dos dois jeitos)', 'b': 'não (a farpa cresce)'}, 'b', motivo='a vergonha que ficou'))
    elif k == 'segredo_solto': _ap(E, ef, '(segredo do Mestre) a farpa venceu', tipo='mestre'); _ap(E, _alma('sai_ef', E, pid, None, senao=[]) or [], '(segredo do Mestre) o segredo correu', tipo='mestre'); return False
    elif k == 'outro_lado':
        nv = _alma('novelos', E, lid, senao=None)
        ef += (_alma('novelo_ef', E, lid, 1, senao=[]) or []) if nv else [['pessoa', eu, 'fama', 'soma', -1]] if (_p(E, eu).get('fama') or 0) > 0 else []
    elif k == 'roubo' and (g := _guarda(E, lid, (pid,))): ef += gente.lembra(E, g, eu, f'tem o seu nome escrito, da parte de {n}', -3)
    elif k == 'sangue':
        ef += gente.lembra(E, pid, eu, 'ninguém pagou pelo meu morto', -1)
        if _semana(E) and _junto(E, pid, eu):
            _ap(E, ef, '(segredo do Mestre) a farpa venceu', tipo='mestre')
            return bool(_caixa(E, pid, 'sangue', 'o preço do morto dele: 30 de prata', {'a': 'pago', 'b': 'não pago'}, 'b', motivo='o sangue', custos={'a': [['pessoa', eu, 'moedas', 'soma', -30], ['pessoa', pid, 'moedas', 'soma', 30]]}))
        ps = [x for _, x in regiao.estradas(E, lid, abertas=True)]
        if ps: ef.append(['pessoa', pid, 'lugar', 'poe', _r(E, 'vai', pid).choice(sorted(ps))]); ef += noticias.nova(E, lid, f'{n} fechou a casa e foi embora', 1, ('laço',), ja=ef)
    _ap(E, ef, '(segredo do Mestre) a farpa que ninguém tirou', tipo='mestre'); return False


def l_desafio(E, pid, letra, r):
    import gente
    eu = _eu(E); v = vinc(E, pid); f = _farpa(v, 'vergonha')
    if letra == 'a':
        ganhou = _r(E, 'desafio', pid).random() < V.DESAFIO; ef = tira_farpa_ef(E, pid, 'vergonha') + gente.lembra(E, pid, eu, 'mediu-se comigo, na praça', 1) + [['pessoa', eu, 'fama', 'soma', 1 if ganhou else -1]]
        _ap(E, ef + _linha(E, f"na praça, {_nm(E, eu if ganhou else pid)} foi melhor, e {_nm(E, pid)} apertou a sua mão"), f'o desafio de {_nm(E, pid)}', quem=(eu, pid))
    elif f: f['p'] = 5; _ap(E, _grava(E, pid, v) + _ao_piso(E, pid, eu, v) + ([['pessoa', eu, 'fama', 'soma', -1]] if (_p(E, eu).get('fama') or 0) > 0 else []), f'{_nm(E, eu)} não aceita o desafio de {_nm(E, pid)}', quem=(eu, pid))


def l_sangue(E, pid, letra, r):
    eu = _eu(E); v = vinc(E, pid); f = _farpa(v, 'sangue')
    if letra == 'a' and f: f['p'] = max(2, f['p'] - 1); f['meio'] = True; _ap(E, _grava(E, pid, v), f'o preço de sangue, pago a {_nm(E, pid)}', quem=(eu, pid))
    elif letra == 'b': import gente; _ap(E, gente.lembra(E, pid, eu, 'não pagou pelo meu morto', -2), f'{_nm(E, pid)} espera o preço', quem=(pid,))


# ---------- 4.3 a amizade: o favor e o troco · 4.4 a gratidão ----------
def _papel_favor(E, pid): return V.DE_PAPEL.get(_p(E, pid).get('papel'))


def c_favor(E, eu, args):
    """`favor PID [o que o favor pede]`: o do papel dele; depois, um troco. Sem o que pedir, diz o que ele pode fazer"""
    pos, op = _arruma(args); op['_pos'] = pos[1:]; pid = pos[0] if pos else sys.exit('uso: favor PESSOA (e o que o favor pede)')
    q = E['gente'].get(pid) or sys.exit(f'não há a pessoa "{pid}"'); k = _papel_favor(E, pid); v = vinc(E, pid); dg = _degrau(E, pid)
    if 'busca' in pos: return _busca(E, eu, pid)
    if not k: sys.exit(f"{q['nome']} não tem o que oferecer nesse caminho")
    if dg not in V.CADA: sys.exit(f"{q['nome']} ainda não tem essa amizade com você: favor se pede a amigo (quem lhe deve algo, `alma.py cobra {pid}`)")
    if v['farpas']: sys.exit(f"há algo entre você e {q['nome']}: antes, `alma.py repara {pid}`")
    if v['favor'].get('devo'): sys.exit(f"você ainda deve um troco a {q['nome']}")
    cada = V.CADA[dg]; ult = v['favor'].get('ult')
    if ult is not None and _hoje(E) - ult < cada: sys.exit(f"{q['nome']} fez um favor no Dia {ult}: outro, do Dia {ult + cada} em diante")
    o = V.FAVORES[k]
    if len(pos) == 1 and not [a for a in op if a != '_pos'] and o[1] and not o[1].startswith('dias'): return f"{q['nome']} pode: {o[0]}. Diga: `alma.py favor {pid} {o[1]}`. O risco dele: {o[2]}. Depois, um troco."
    return _faz_favor(E, eu, pid, k, op, dg)


def _troco_ef(E, pid, v, k=None):
    r = _r(E, 'troco', pid); v['favor'] = dict(v['favor'], ult=_hoje(E), devo=k or r.choice(V.TROCOS_SORTE), quando=_hoje(E) + r.randint(*V.TROCO))


def _faz_favor(E, eu, pid, k, op, dg='', troco=True):
    """o favor k, feito: aplica e devolve o texto"""
    import estado
    if not _junto(E, pid, eu): sys.exit(f'{_nm(E, pid)} não está aqui: favor se pede cara a cara. Nada mudou.')
    v = vinc(E, pid); ef, txt = globals()['_f_' + k](E, eu, pid, op, v)
    if troco: _troco_ef(E, pid, v, 'erva' if k == 'leito_calado' else None)
    else: v['grato'] = None; v['x'] = dict(v['x'], quitou=_hoje(E), cobrou=_hoje(E))
    _ap(E, ef + _grava(E, pid, v, ef), f"{_nm(E, pid)} faz um favor a {_nm(E, eu)}", quem=(eu, pid), onde=_onde(E, eu)); return txt


def _pend(E, **r):
    L = list(_oc(E).get('alma/pend') or []); L.append(r); return [_poe('alma/pend', L)]
def _item(E, op):
    it = E['itens']['itens'].get(op.get('peca') or ''); return it or sys.exit('diga qual peça: `peca=ITEM`. Nada mudou.')
def _outro(E, op, n='a'):
    x = op.get(n); return x if _vivo(E, x) else sys.exit(f'diga quem: `{n}=PESSOA` (viva). Nada mudou.')


def _f_ronda(E, eu, pid, op, v):
    import regiao, noticias
    e = op.get('em'); q = _p(E, pid); b = (E['lugares'].get(e) or {}).get('bando', 0)
    if e not in [x for x, _ in regiao.estradas(E, q['lugar'])]: sys.exit(f"diga a estrada: `em=ID` (de {E['lugares'][q['lugar']]['nome']} saem: {', '.join(x for x, _ in regiao.estradas(E, q['lugar']))}). Nada mudou.")
    r = _r(E, 'ronda', pid); forca = q['nivel'] // 10 + r.randint(1, 10) + r.randint(1, 10) + (4 if q['papel'] == 'capitão' else 0)
    n = min(b, V.BANDO_RONDA, 1 + max(0, (forca - 10 - b) // 5)) if b else 0; ef = [['lugar', e, 'bando', 'soma', -n]] if n else []
    if r.randrange(V.RONDA_FERE) == 0 and q.get('pv', 0) > 4: ef += [['pessoa', pid, 'pv', 'soma', -(q['pv'] // 3)]] + _pend(E, k='ferido', pid=pid, dia=_hoje(E) + 1)
    return ef, f"{q['nome']} passa a semana em {E['lugares'][e]['nome']}" + (f': {n} salteador{"es" if n > 1 else ""} a menos nela.' if n else ': não achou ninguém, e isso também é notícia.')


def _f_ouvido(E, eu, pid, op, v):
    import regiao, gente
    sal = regiao.saltos(E, _onde(E, eu)); L = [k for k, p in sorted(E['gente'].items()) if isinstance(p, dict) and p.get('estado') == 'vivo' and not p.get('jogador') and k != pid and _afeto(E, k)[1] >= 30 and sal.get(p.get('lugar'), 9) <= 2]
    ef = []; r = _r(E, 'ouvido', pid)
    if L and r.randrange(V.OUVIDO_SABE) == 0: ef = [['pessoa', r.choice(L), f'afeto.{eu}', 'soma', dict(a=0, r=2)]]
    t = f"{_nm(E, pid)} baixa a voz: perguntaram por você: " + ('; '.join(f"{_nm(E, k)}, em {E['lugares'][_p(E, k)['lugar']]['nome']}" for k in L[:4]) if L else 'ninguém, nestes dias')
    s = _sinais(E)
    if s: x = s[-1]; t += f". E do que se viu em {_nm(E, x['pid'])}: " + ('"isso não é conversa de taverna. Eu abria o olho."' if x['vero'] else '"isso não é nada. Gente é assim."')
    return ef, t + '.'


def _f_fundo_da_loja(E, eu, pid, op, v):
    import mercado
    lid = _p(E, pid)['lugar']; b = op.get('bem') or sys.exit('diga o que separar: `bem=BEM n=1 a 4`. Nada mudou.'); n = int(op.get('n') or 1) if str(op.get('n') or 1).isdigit() else 0
    if not 1 <= n <= V.LOJA[0]: sys.exit(f'separa-se de 1 a {V.LOJA[0]}. Nada mudou.')
    if (E['lugares'][lid].get('estoque') or {}).get(b, 0) < n or b == 'prata': sys.exit(f"não há {n} de {b} em {E['lugares'][lid]['nome']}. Nada mudou.")
    pr = max(1, int(round(mercado.preco(E, lid, b) * n)))
    v['x'] = dict(v['x'], loja=dict(bem=b, n=n, preco=pr, ate=_hoje(E) + V.LOJA[1], lid=lid))
    return [['estoque', lid, b, 'soma', -n], ['pessoa', pid, f'carga.{b}', 'soma', n]], f'{_nm(E, pid)} põe {n} de {b} no fundo da loja, por {pr} de prata, até o Dia {_hoje(E) + V.LOJA[1]} (`alma.py favor {pid} busca`).'


def _busca(E, eu, pid):
    v = vinc(E, pid); x = v['x'].get('loja') or sys.exit(f'{_nm(E, pid)} não guarda nada para você'); p = _p(E, eu)
    if not _junto(E, pid, eu): sys.exit(f'{_nm(E, pid)} não está aqui. Nada mudou.')
    if p.get('moedas', 0) < x['preco']: sys.exit(f"custa {x['preco']} de prata, e {p['nome']} tem {p.get('moedas', 0)}. Nada mudou.")
    v['x'] = {a: b for a, b in v['x'].items() if a != 'loja'}
    _ap(E, [['pessoa', eu, 'moedas', 'soma', -x['preco']], ['estoque', x['lid'], 'prata', 'soma', x['preco']], ['pessoa', pid, f"carga.{x['bem']}", 'soma', -x['n']], ['pessoa', eu, f"carga.{x['bem']}", 'soma', x['n']]] + _grava(E, pid, v),
        f"{p['nome']} busca o que {_nm(E, pid)} separou", tipo='compra', quem=(eu, pid), onde=x['lid']); return f"{x['n']} de {x['bem']} por {x['preco']} de prata: o preço do dia em que foi separado."


def _boca(f, *a, **k):
    try: m = __import__('boca')
    except ModuleNotFoundError: m = None
    g = getattr(m, f, None); return g(*a, **k) if g else sys.exit('as notícias ainda não mudam de boca neste mundo. Nada mudou.')


def _f_memoria_certa(E, eu, pid, op, v):
    nid = op.get('noticia') or sys.exit('diga qual notícia: `noticia=ID`. Nada mudou.')
    if nid not in (E['mundo'].get('noticias') or {}): sys.exit(f'não há a notícia "{nid}". Nada mudou.')
    return list(_boca('confirma_ef', E, nid) or []), f'{_nm(E, pid)} fecha os olhos, conta nos dedos, e diz como foi. A notícia está confirmada.'


def _f_minha_versao(E, eu, pid, op, v):
    nid = op.get('noticia') or sys.exit('diga qual notícia e como a contar: `noticia=ID de=maior|outro|culpa|calo`. Nada mudou.')
    return list(_boca('versao_ef', E, nid, op.get('de') or 'maior', eu, quem=op.get('quem'), bardo=pid) or []), f'{_nm(E, pid)} já acha a rima. Por quatro estradas, vai ser assim que se conta.'


def _f_leito_calado(E, eu, pid, op, v):
    import corpo
    p = _p(E, eu); ef = [_poe('alma/escondido', _hoje(E) + V.ESCONDE)]
    if p.get('feridas'): ef += corpo._repouso(p, eu, 2)
    return ef, f"{_nm(E, pid)} fecha a janela, " + ('troca as ataduras (2 dias de repouso nas feridas) ' if p.get('feridas') else '') + f"e a ninguém diz quem dorme ali: até o Dia {_hoje(E) + V.ESCONDE}, quem lhe quer mal não o acha."


def _f_pergunta_no_altar(E, eu, pid, op, v):
    import gente
    x = _outro(E, op); lid = _p(E, pid)['lugar']
    if _p(E, x)['lugar'] != lid or x == pid: sys.exit(f'{_nm(E, x)} não é daqui: o sacerdote só chama quem é do lugar. Nada mudou.')
    perg = next((a for a in op['_pos'] if a not in ('inocente',)), None) or sys.exit('diga a pergunta, entre aspas. Nada mudou.')
    fiel = _k(_de(E, x).get('nunca')) in ('altar', 'mentir_morto', 'palavra'); fala = fiel or _r(E, 'altar', x, perg).random() < 0.5
    ef = farpa_ef(E, x, 'vergonha', 3) if 'inocente' in op['_pos'] else gente.lembra(E, x, eu, 'me mandou chamar ao altar', -2)
    if 'inocente' in op['_pos']:
        for f in ef:
            if f[2:4] == ['memoria', 'junta']: f[4]['o_que'] = 'me levou ao altar sem razão'
    return ef, f'{_nm(E, x)}, com a mão na pedra, ouve: "{perg}". ' + ('Responde, e é verdade (o Mestre diz o quê: `alma.py ver`).' if fala else 'Não responde. Todo mundo viu que não respondeu.')


def _f_trilha(E, eu, pid, op, v):
    import mercado
    e = op.get('em'); l = E['lugares'].get(e or '')
    if not l or l.get('tipo') != 'ermo': sys.exit('diga o ermo: `em=ID`. Nada mudou.')
    b = ', '.join(f'{n} de {k}' for k, n in sorted((l.get('bichos') or {}).items()) if n); c = ', '.join(f'{int(n)} de {k}' for k, n in sorted((l.get('coleta') or {}).items()) if n >= 1)
    v['x'] = dict(v['x'], trilha=_hoje(E)); return [], f"{_nm(E, pid)} risca no chão: em {l['nome']}, hoje, " + (f'andam {b}' if b else 'não anda bicho') + '; ' + (f'há {c}' if c else 'não há o que tirar') + '. "E o meu quarto da caça, você não esquece."'


def _f_mao_na_bancada(E, eu, pid, op, v):
    q = _p(E, pid); m = max([(q.get('maestria') or {}).get(o, 0) for o in ('forja', 'couro', 'alquimia', 'encanto')] + [0]); cat = min(5, max(0, m // 2 + 1))
    import tabelas as T
    v['x'] = dict(v['x'], viu_liga=_hoje(E)); return [['pessoa', eu, 'marca.prep_ajudante', 'poe', cat]], f"{q['nome']} arregaça as mangas: na próxima obra, até {T.CATS[cat]}, você tem ajudante sem paga. E ele vê como você faz."


def _f_olho_sem_paga(E, eu, pid, op, v):
    import caderno
    it = _item(E, op)
    if it.get('dono') != eu: sys.exit(f"{it['nome']} não está na sua mão. Nada mudou.")
    import essencias
    x = [e for e, *_ in sorted(essencias.da_peca(it), key=lambda t: -t[1])]
    falta = next((e for e in x if not caderno.sabe(_p(E, eu), f"obra/{it['id']}@{e}")), None) or sys.exit(f"{_nm(E, pid)} não vê nada em {it['nome']} que você já não saiba. Nada mudou.")
    return caderno.aprende(E, eu, f"obra/{it['id']}@{falta}", f"em {it['nome']}, {_nm(E, pid)} vê {essencias.nome(falta)}"), f"{_nm(E, pid)} vira {it['nome']} contra a luz: há {essencias.nome(falta)} nisso. E a lasca que caiu, ele guarda."


def _foi_dele(E, eu, it):
    """a peça era do personagem, e saiu dele sem ele querer? Feita por ele (a carta também), ou com uma linha de POSSE dele na história; e a última linha que fala da mão dele não é de quem
    vendeu, deu, entregou, pagou ou só guardava para outro. Ajuste, gravação e nome dado não dizem de quem ela é"""
    n = re.escape(_nm(E, eu)); foi = it.get('feito_por') == eu or it.get('corpo') == eu
    for h in it.get('historia') or []:
        if any(re.search(x.replace('EU', n), h) for x in V.LARGOU_A): foi = False
        elif any(re.search(x.replace('EU', n), h) for x in V.TEVE_A): foi = True
    na_medida = ((__import__('unica_gente')._u(_p(E, eu), 'medida') or {}).get('F') or {}).get(it.get('dono')) or {}      # a venda na medida e a do contrato de sangue de antes da etapa não escreveram na história: ficam na conta do freguês
    return foi and it.get('tipo') not in na_medida


def _f_traz_de_volta(E, eu, pid, op, v):
    import regiao
    it = _item(E, op); n = _nm(E, pid)
    if it.get('dono') == eu: sys.exit(f"{it['nome']} já está com você. Nada mudou.")
    if not _foi_dele(E, eu, it): sys.exit(f"{it['nome']} nunca foi sua, ou saiu da sua mão porque você quis (vendida, dada, entregue): {n} traz de volta, não rouba. Nada mudou.")
    de = it.get('dono') or it.get('onde'); lid = _onde(E, de) if de in E['gente'] else de
    s = regiao.saltos(E, _p(E, pid)['lugar'], so_abertas=False).get(lid)
    if s is None: sys.exit(f"{it['nome']} está onde {n} não vai. Nada mudou.")
    m = (_p(E, pid).get('maestria') or {}).get('manha', 0); d = V.TRAZ[3] + V.TRAZ_ESTRADA * s; ch = min(V.TRAZ[2], V.TRAZ[0] + V.TRAZ[1] * m)
    return _pend(E, k='traz', pid=pid, item=it['id'], de=de, ch=ch, dia=_hoje(E) + d), f"{n} não pergunta por quê. Volta em {d} dias" + (f' ({s} estrada{"s" if s > 1 else ""} até lá)' if s else '') + f": {ch:.0%} de ser com ela; senão, com a guarda atrás. Quem a perder vai desconfiar de você."


def _sentiu_falta(E, eu, it, de):
    """quem ficou sem a peça sabe de quem ela era antes"""
    import gente
    if _vivo(E, de) and not _p(E, de).get('jogador'): return gente.lembra(E, de, eu, f"{it['nome']} sumiu da minha casa, e era dele antes", -2)
    g = _guarda(E, de) if de in E['lugares'] and not it.get('solto') else None; return gente.lembra(E, g, eu, f"{it['nome']} sumiu da loja, e era dele antes", -1) if g else []


def _f_carta_de_nome(E, eu, pid, op, v): return [_poe('alma/carta', dict(de=pid, ate=_hoje(E) + V.CARTA[1]))], f'{_nm(E, pid)} escreve três linhas e aperta o selo: vale +{V.CARTA[0]} num pedido, uma vez, até o Dia {_hoje(E) + V.CARTA[1]}.'


def _f_sem_soldo(E, eu, pid, op, v):
    import contrato
    n = int(op.get('dias') or V.SOLDO) if str(op.get('dias') or V.SOLDO).isdigit() else 0
    if not 1 <= n <= V.SOLDO: sys.exit(f'vai com você de 1 a {V.SOLDO} dias. Nada mudou.')
    return [], contrato.favor(E, eu, pid, n, 'um favor de amigo')


def _f_palheiro(E, eu, pid, op, v):
    it = _item(E, op)
    if it.get('dono') != eu: sys.exit(f"{it['nome']} não está na sua mão. Nada mudou.")
    return ([['item', it['id'], 'uso', 'poe', None]] if it.get('uso') else []) + [['item', it['id'], 'dono', 'poe', pid]] + _pend(E, k='palheiro', pid=pid, item=it['id'], dia=_hoje(E) + V.PALHEIRO[0]), \
        f"{it['nome']} fica debaixo do feno de {_nm(E, pid)} até o Dia {_hoje(E) + V.PALHEIRO[0]}: nem ladrão, nem penhora, nem busca."


def _f_olho_de_rua(E, eu, pid, op, v): x = _outro(E, op); return _pend(E, k='rua', pid=pid, a=x, dia=_hoje(E) + V.RUA), f'{_nm(E, pid)} já saiu correndo. Volta em {V.RUA} dias.'


def _f_le_a_magoa(E, eu, pid, op, v):
    x = _outro(E, op); w = vinc(E, x, _grava(E, pid, v) if x == pid else ())
    f = max(w['farpas'], key=lambda z: z['p'], default=None) or sys.exit(f'{_nm(E, pid)} fecha os olhos e não acha nada entre você e {_nm(E, x)}. Nada mudou.')
    w['sei'] = sorted(set(w['sei']) | {f['k']}); v['x'] = dict(v['x'], quer_segredo=_hoje(E)); return _grava(E, x, w), f"{_nm(E, pid)} diz de {_nm(E, x)}: {_quer(E, x, f['k'])}. \"E um dia você me conta uma coisa sua, das que não se conta.\""


def c_cobra(E, eu, args):
    """`cobra PID [o que o favor pede]`: quem deve faz o favor do papel dele, em qualquer degrau, e a dívida acaba. Cobrar duas vezes a mesma é farpa"""
    pos, op = _arruma(args); op['_pos'] = pos[1:]; pid = pos[0] if pos else sys.exit('uso: cobra PESSOA (e o que o favor pede)')
    q = E['gente'].get(pid) or sys.exit(f'não há a pessoa "{pid}"'); v = vinc(E, pid); k = _papel_favor(E, pid)
    if not v['grato']:
        if v['x'].get('cobrou') and _hoje(E) - v['x']['cobrou'] < 364 and _junto(E, pid, eu): _ap(E, farpa_ef(E, pid, 'palavra', 3), f"{_nm(E, eu)} cobra de {q['nome']} o que já foi pago", quem=(eu, pid)); return f"{q['nome']} olha para você: \"isso eu já paguei\". E pagou."
        sys.exit(f"{q['nome']} não lhe deve nada")
    if not k: sys.exit(f"{q['nome']} não tem favor de ofício para pagar assim: `alma.py perdoa {pid}`, ou espere o que {_gn(E, pid, 'ele')} trouxer")
    if not [a for a in op if a != '_pos'] and V.FAVORES[k][1] and k != 'sem_soldo': return f"{q['nome']} paga com o que tem: {V.FAVORES[k][0]}. Diga: `alma.py cobra {pid} {V.FAVORES[k][1]}`. A dívida acaba."
    return _faz_favor(E, eu, pid, k, op, troco=False) + ' A dívida acabou.'


def c_perdoa(E, eu, args):
    import gente
    pid = (args or [None])[0] or sys.exit('uso: perdoa PESSOA'); v = vinc(E, pid)
    if not v['grato']: sys.exit(f'{_nm(E, pid)} não lhe deve nada')
    if not _junto(E, pid, eu): sys.exit(f'{_nm(E, pid)} não está aqui: diz-se cara a cara. Nada mudou.')
    v['grato'] = None; v['x'] = dict(v['x'], quitou=_hoje(E)); _ap(E, _grava(E, pid, v) + gente.lembra(E, pid, eu, 'disse que eu não lhe devia nada', 2), f'{_nm(E, eu)} perdoa a dívida de {_nm(E, pid)}', quem=(eu, pid))
    return f'"Não me deve nada." {_nm(E, pid)} demora a entender que é de verdade.'


def _troco_vem(E, eu):
    """o troco que venceu, ou a gratidão que vem pagar (um por semana). True se tocou"""
    hoje = _hoje(E)
    for pid in _com(E):
        v = vinc(E, pid); f = v['favor']
        if not f.get('devo') or hoje < f.get('quando', 0) or not _junto(E, pid, eu): continue
        k = f['devo']; n = max(1, min(V.EMPRESTA[1], _p(E, eu).get('moedas', 0) // V.EMPRESTA[0])); c = _custo_troco(E, eu, pid, k, n)
        t, pq = V.TROCOS[k]; v['favor'] = {a: b for a, b in f.items() if a not in ('devo', 'quando')}; v['x'] = dict(v['x'], ped=hoje)
        livre = bool(f.get('livre'))
        return bool(_caixa(E, pid, 'troco', t.format(n=n), {'a': f'sim ({pq})', 'b': 'não'}, 'b', motivo='o troco do que ele fez', custos={'a': c}, mais=_grava(E, pid, v), troco=k, n=n, livre=livre))
    for pid in _com(E):
        v = vinc(E, pid); g = v['grato']
        if not g or hoje - g['d'] < V.GRATO_VEM: continue
        if hoje - g['d'] >= V.GRATO_AZEDA and g['n'] == 3:
            v['grato'] = None; v['x'] = dict(v['x'], evita=hoje); _ap(E, _grava(E, pid, v) + [['pessoa', pid, f'afeto.{eu}', 'soma', dict(a=-10, r=0)]], '(segredo do Mestre) a dívida que ninguém tocou azeda', tipo='mestre'); continue
        if v['x'].get('veio') or not _junto(E, pid, eu): continue
        ini = _passo(E, 'grato', 21)
        if ini is None: return False
        v['x'] = dict(v['x'], veio=hoje); k = _papel_favor(E, pid)
        return bool(_caixa(E, pid, 'paga', f"pagar o que lhe deve ({g['o_que']})", {'a': 'que pague' + (f': {V.FAVORES[k][0]}' if k else ' com um dia de trabalho'), 'b': 'não me deve nada', 'c': 'deixo para depois'}, 'c', motivo='a dívida dele', mais=_grava(E, pid, v) + ini))
    return False


def _custo_troco(E, eu, pid, k, n):
    p = _p(E, eu); lid = _p(E, pid)['lugar']
    if k == 'emprestimo': return [['pessoa', eu, 'moedas', 'soma', -n], ['pessoa', pid, 'moedas', 'soma', n]]
    if k == 'receber': return [['pessoa', eu, 'moedas', 'soma', -3], ['estoque', lid, 'prata', 'soma', 3]]
    if k == 'companhia': return [['pessoa', eu, 'cansaco', 'soma', 2]]
    if k == 'calar': return [['pessoa', eu, 'fama', 'soma', -1]] if (p.get('fama') or 0) > 0 else [['pessoa', eu, 'cansaco', 'soma', 1]]
    if k == 'erva': return [['pessoa', eu, 'carga.remédio', 'soma', -1], ['pessoa', pid, 'carga.remédio', 'soma', 1]]
    if k == 'conserto':
        b = next((x for x in ('metal:0', 'couro:0', 'metal:1', 'couro:1') if (p.get('carga') or {}).get(x, 0) >= 1), 'metal:0'); return [['pessoa', eu, f'carga.{b}', 'soma', -1]]
    return []


def l_troco(E, pid, letra, r):
    import gente
    eu = _eu(E); n = _nm(E, pid); k = r['troco']
    if letra != 'a':
        ef = gente.lembra(E, pid, eu, 'pedi pouco, e disse não', -1) if r.get('livre') else farpa_ef(E, pid, 'palavra', 3)
        return _ap(E, ef, f'{_nm(E, eu)} nega o troco a {n}', quem=(eu, pid))
    ef = gente.lembra(E, pid, eu, 'pagou o favor que eu fiz', 1)
    if k == 'emprestimo': ef += _pend(E, k='volta', pid=pid, n=r['n'], dia=_hoje(E) + V.EMPRESTA[2] * (2 if _r(E, 'atrasa', pid).randrange(V.EMPRESTA[3]) == 0 else 1))
    if k == 'ficar_ao_lado' and (x := [z for z in _moradores(E, _p(E, pid)['lugar']) if z != pid]): ef += gente.lembra(E, _r(E, 'lado', pid).choice(x), eu, f'ficou do lado de {n}', -1)
    if k == 'conserto':
        L = sorted((it['dur'][0] / max(1, it['dur'][1]), i) for i, it in E['itens']['itens'].items() if it.get('dono') == pid and it.get('dur') and it['tipo'] in ('arma', 'armadura', 'escudo'))
        if L and L[0][0] < 1: it = E['itens']['itens'][L[0][1]]; ef.append(['item', L[0][1], 'dur', 'soma', it['dur'][1] - it['dur'][0]])
    if k == 'companhia': v = vinc(E, pid); v['x'] = dict(v['x'], foi_com=_hoje(E)); ef += _grava(E, pid, v, ef)
    _ap(E, ef, f'{_nm(E, eu)} paga o troco a {n}', quem=(eu, pid))


def l_paga(E, pid, letra, r):
    import gente
    eu = _eu(E); v = vinc(E, pid); g = v['grato']
    if not g or letra == 'c': return
    v['grato'] = None; v['x'] = dict(v['x'], quitou=_hoje(E))
    if letra == 'b': return _ap(E, _grava(E, pid, v) + gente.lembra(E, pid, eu, 'disse que eu não lhe devia nada', 2), f'{_nm(E, eu)} perdoa a dívida de {_nm(E, pid)}', quem=(eu, pid))
    k = _papel_favor(E, pid)      # paga do jeito dele: o favor que não pede escolha faz-se já; o que pede, fica dito que é só pedir (sem troco)
    if k in ('leito_calado', 'mao_na_bancada', 'carta_de_nome'): ef, _ = globals()['_f_' + k](E, eu, pid, {'_pos': []}, v)
    elif k: v['grato'] = g; v['x'] = {a: b for a, b in v['x'].items() if a != 'quitou'}; v['grato']['d'] = _hoje(E); return _ap(E, _grava(E, pid, v) + _linha(E, f'{_nm(E, pid)} quer pagar o que lhe deve: é só dizer o quê'), f'{_nm(E, pid)} quer pagar', quem=(eu, pid))
    else: ef = [['pessoa', eu, 'cansaco', 'soma', -min(3, _p(E, eu)['corpo'].get('cansaco', 0))]] if _p(E, eu)['corpo'].get('cansaco', 0) else []
    _ap(E, ef + _grava(E, pid, v, ef), f'{_nm(E, pid)} paga o que devia', quem=(eu, pid))


def _favor_sem_pedir(E, eu):
    """de vez em quando um amigo faz por conta própria o que não lhe pediram (fala bem de você a alguém do lugar), e um dia pede um troco pequeno. Negar esse custa menos"""
    import gente
    L = [k for k in _moradores(E, _onde(E, eu)) if _degrau(E, k) in V.CADA and not vinc(E, k)['farpas'] and not vinc(E, k)['favor'].get('devo') and _hoje(E) - (vinc(E, k)['favor'].get('ult') or -99) >= 56]
    r = _r(E, 'sem_pedir')
    if not L or r.random() >= V.NAO_PEDIDO: return
    pid = r.choice(L); v = vinc(E, pid); _troco_ef(E, pid, v); v['favor']['livre'] = True; x = [k for k in _moradores(E, _onde(E, eu)) if k != pid]
    _ap(E, _grava(E, pid, v) + (gente.lembra(E, r.choice(x), eu, f'{_nm(E, pid)} fala bem dele', 1) if x else []), f'{_nm(E, pid)} fala bem de {_nm(E, eu)}', tipo='variedade', quem=(pid,))


def _pendencias(E, eu):
    """o que ficou andando: a busca do ladino, a criança que segue, o palheiro, o empréstimo, o ferido da ronda"""
    import gente
    hoje = _hoje(E); L = list(_oc(E).get('alma/pend') or []); vai = [x for x in L if x['dia'] <= hoje]
    if not vai: return
    ef = [_poe('alma/pend', [x for x in L if x['dia'] > hoje] or None)]; _ap(E, ef, '(segredo do Mestre) o que ficou andando', tipo='mestre')
    for x in vai:
        pid = x['pid']; q = _p(E, pid); it = E['itens']['itens'].get(x.get('item') or ''); r = _r(E, 'pend', pid, x['k']); n = _nm(E, pid)
        try:
            if x['k'] == 'traz' and it and _vivo(E, pid):
                if it.get('dono') == eu: continue
                if (it.get('dono') or it.get('onde')) != x['de']: _ap(E, _linha(E, f"{n} voltou sem {it['nome']}: já não estava onde se dizia"), f'{n} volta de mãos vazias', quem=(pid,))
                elif r.random() < x['ch']: _ap(E, _sentiu_falta(E, eu, it, x['de']) + ([['item', it['id'], 'uso', 'poe', None]] if it.get('uso') else []) + ([['item', it['id'], 'solto', 'poe', None]] if it.get('solto') else []) + [['item', it['id'], 'dono', 'poe', eu], ['item', it['id'], 'onde', 'poe', None], ['item', it['id'], 'historia', 'junta', f'Dia {hoje}: voltou à mão de {_nm(E, eu)}, trazida por {n}']] + _linha(E, f"{n} pôs {it['nome']} na sua mesa"), f"{n} traz {it['nome']} de volta", quem=(eu, pid))
                else:
                    g = _guarda(E, q['lugar'], (pid,)); diz = _k(_de(E, pid).get('nunca')) != 'nomes'
                    ef = (gente.lembra(E, g, pid, 'pegou-o com a mão na porta', -2) + (gente.lembra(E, g, eu, f'{n} disse que foi a seu mando', -2) if diz else []) if g else []) + _linha(E, f'a guarda pegou {n}' + _gn(E, pid, ', e ele disse o seu nome' if diz and g else ', e ele não disse nome nenhum'))
                    _ap(E, ef, f'{n} é pego', quem=(pid,))
            elif x['k'] == 'palheiro' and it:
                if it.get('dono') != pid:
                    if it.get('dono') != eu: _ap(E, _linha(E, f"{n} já não tem {it['nome']} que guardava para você"), f'{n} perdeu o que guardava', quem=(pid,))
                    continue
                ef = [['item', it['id'], 'dono', 'poe', eu]]
                if r.randrange(V.PALHEIRO[1]) == 0 and _vivo(E, pid): ef += farpa_ef(E, pid, 'largou', 4) + _linha(E, f'acharam o esconderijo de {n}' + _gn(E, pid, '; a peça ele salvou'))
                _ap(E, ef, f"{n} devolve {it['nome']}", quem=(eu, pid))
            elif x['k'] == 'rua' and _vivo(E, pid):
                a = x['a']
                if r.randrange(V.RUA_PEGO) == 0:
                    d = next((k for k in gente.parentes(E, pid) if not _p(E, k).get('jogador')), pid); _ap(E, farpa_ef(E, d, 'largou', 3) + _linha(E, f'pegaram {n} atrás de {_nm(E, a)}'), f'{n} é pego', quem=(pid,)); continue
                dv = _de(E, a).get('deve') or {}; t = _oc(E).get('alma/trai') or {}; am = _amigos_dela(E, a, eu)
                diz = (f"{_nm(E, a)} fala com {_nm(E, r.choice(am)) if am else 'pouca gente'}" + (f", e deve a {_nm(E, dv['a'])}" if dv.get('a') in E['gente'] else ', e deve a alguém de fora' if dv.get('k') else ', e não deve a ninguém')
                       + ('. E foi duas vezes a uma porta que não é a dele' if t.get('quem') == a else ''))
                import caderno
                _ap(E, caderno.aprende(E, eu, f'gente/{a}@deve', diz) + _linha(E, f'{n} voltou: {diz}'), f'{n} conta o que viu', quem=(eu, pid))
                if t.get('quem') == a: _abre_saida(E, a)
            elif x['k'] == 'volta' and _vivo(E, pid):
                v = min(x['n'], q.get('moedas', 0))
                if v > 0: _ap(E, [['pessoa', pid, 'moedas', 'soma', -v], ['pessoa', eu, 'moedas', 'soma', v]] + _linha(E, f'{n} devolveu {v} de prata' + ('' if v == x['n'] else ': era o que tinha')), f'{n} devolve o empréstimo', quem=(eu, pid))
            elif x['k'] == 'mau_uso' and it and _vivo(E, pid) and it.get('dono') == pid:      # a arma que o cônjuge pediu para o parente: alguém paga
                import noticias
                L_ = [k for k in _moradores(E, q['lugar']) if k != pid and _p(E, k).get('papel') != 'criança' and not gente._familia(E, pid, k)]; brig = [k for k in L_ if 'inimigo' in ((q.get('lacos') or {}).get(k), (_p(E, k).get('lacos') or {}).get(pid)) or 'rival' in ((q.get('lacos') or {}).get(k), (_p(E, k).get('lacos') or {}).get(pid))]
                if not L_: continue
                w = r.choice(brig or L_); dano = min(_p(E, w).get('pv', 1) - 1, max(1, _p(E, w).get('pv', 1) // 3)); t = f"{n} feriu {_nm(E, w)} com a arma que {_nm(E, eu)} fez"
                ef = ([['pessoa', w, 'pv', 'soma', -dano]] if dano > 0 else []) + gente.lembra(E, w, pid, 'feriu-me por uma conta velha', -4) + gente.lembra(E, w, eu, 'pôs na mão dele a arma que me feriu', -2) + ([['pessoa', eu, 'fama', 'soma', -1]] if (_p(E, eu).get('fama') or 0) > 0 else [])
                _ap(E, ef + noticias.nova(E, q['lugar'], t, 1, ('laço',), ja=ef), t, tipo='variedade', onde=q['lugar'], quem=(pid, w))
            elif x['k'] == 'ferido' and _vivo(E, pid):
                if _caixa(E, pid, 'vela', 'alguém que o vele: voltou ferido da ronda que você pediu', {'a': 'pago o curandeiro (5 de prata)', 'b': 'não posso'}, 'b', prazo=4, motivo='a ronda', custos={'a': [['pessoa', eu, 'moedas', 'soma', -5], ['estoque', q['lugar'], 'prata', 'soma', 5]]}) is None:
                    _ap(E, _pend(E, **dict(x, dia=hoje + 3)), '(segredo do Mestre) o ferido espera', tipo='mestre') if x.get('vez', 0) < 3 else None
        except SystemExit: pass


def l_vela(E, pid, letra, r):
    import gente
    eu = _eu(E); _ap(E, gente.lembra(E, pid, eu, 'cuidou de mim quando voltei ferido', 2) if letra == 'a' else farpa_ef(E, pid, 'largou', 3), f'{_nm(E, pid)} volta da ronda', quem=(eu, pid))


def c_irmao(E, eu, args):
    """`irmao PID`: o irmão de escolha. Pede afeto 85, nenhuma farpa e um feito (um salvou o outro, ou guardou um segredo com prejuízo); até dois vivos"""
    pos, op = _arruma(args); pid = pos[0] if pos else sys.exit('uso: irmao PESSOA ["o feito", se o Mestre o atesta]'); v = vinc(E, pid); q = E['gente'].get(pid) or sys.exit(f'não há a pessoa "{pid}"')
    if v['t'] == 'irmao': sys.exit(f"{q['nome']} já é seu irmão de escolha")
    if not _junto(E, pid, eu): sys.exit(f"{q['nome']} não está aqui. Nada mudou.")
    if v['farpas']: sys.exit(f"há algo entre você e {q['nome']}: antes, `alma.py repara {pid}`")
    if _afeto(E, pid)[0] < V.IRMAO_AFETO: sys.exit(f"{q['nome']} ainda não é isso para você, nem você para {_gn(E, pid, 'ele')}. Nada mudou.")
    if not (v['x'].get('salvou') or (v['grato'] or {}).get('n') == 3 or len(pos) > 1 or any(m.get('de') == eu and _casa(m['o_que'], V.GRATO_DE) == 3 for m in q.get('memoria') or [])): sys.exit('falta o feito: um ter salvado o outro, ou ter guardado um segredo com prejuízo. Nada mudou.')
    if len(irmaos(E)) >= V.IRMAOS: sys.exit(f'irmão de escolha são {V.IRMAOS}, no máximo. Nada mudou.')
    if (q.get('lacos') or {}).get(eu) in ('cônjuge',): sys.exit(f"{q['nome']} já é mais do que isso")
    v['t'] = 'irmao'; v['x'] = dict(v['x'], irmao_d=_hoje(E)); ef = _grava(E, pid, v)
    if not (q.get('lacos') or {}).get(eu): ef += [['pessoa', eu, f'lacos.{pid}', 'poe', 'jurado'], ['pessoa', pid, f'lacos.{eu}', 'poe', 'jurado']]
    _ap(E, ef, f"{_nm(E, eu)} e {q['nome']} se dizem irmãos", quem=(eu, pid), onde=_onde(E, eu)); return f"{q['nome']} aperta a sua mão e não solta logo. Irmãos, agora. Numa luta, uma vez, o golpe que derrubaria um acerta o outro no lugar: salva da queda, e só; não faz ninguém bater melhor."


def _irmao_pede(E, eu):
    """uma vez na vida, de 91 dias depois do aperto de mão em diante, o irmão de escolha faz o pedido que não se nega"""
    for pid in irmaos(E):
        v = vinc(E, pid); d = v['x'].get('irmao_d') or v['d']
        if v['x'].get('pediu') or _hoje(E) - d < V.IRMAO_PEDE[0] or not _junto(E, pid, eu) or _rf(E, 'irmao_pede', pid, d).randint(*V.IRMAO_PEDE) > _hoje(E) - d: continue
        n = _p(E, eu).get('moedas', 0) // V.IRMAO_PARTE; v['x'] = dict(v['x'], pediu=_hoje(E)); o = 'não diz o quê: "preciso de você, agora, e não pergunte"'
        cu = [['pessoa', eu, 'cansaco', 'soma', 2]] + ([['pessoa', eu, 'moedas', 'soma', -n], ['pessoa', pid, 'moedas', 'soma', n]] if n > 0 else [])
        if _caixa(E, pid, 'irmao', o, {'a': 'vou' + (f' ({n} de prata, e cansaço)' if n > 0 else ' (cansaço)'), 'b': 'não'}, 'b', motivo='o irmão', custos={'a': cu}, mais=_grava(E, pid, v)): return


def l_irmao(E, pid, letra, r):
    import gente
    eu = _eu(E)
    if letra == 'a': return _ap(E, gente.lembra(E, pid, eu, 'foi, e não perguntou', 4), f'{_nm(E, eu)} vai com {_nm(E, pid)}', quem=(eu, pid))
    v = vinc(E, pid); v['t'] = None; ef = _grava(E, pid, v); ef += farpa_ef(E, pid, 'palavra', 5, ja=ef) + [['pessoa', a, f'lacos.{b}', 'poe', None] for a, b in ((eu, pid), (pid, eu)) if (_p(E, a).get('lacos') or {}).get(b) == 'jurado']
    _ap(E, ef, f'{_nm(E, pid)} já não é irmão de {_nm(E, eu)}', quem=(eu, pid))


# ---------- 4.5 o amor ----------
def _pode_amar(E, a, b):
    """a lei dos vinte, dos dois lados: idade escrita, 20 ou mais, os dois livres, sem sangue nem lição entre eles"""
    import gente, tabelas_lacos as TL
    x, y = _p(E, a), _p(E, b)
    return _idade(x) >= TL.CORTE_IDADE and _idade(y) >= TL.CORTE_IDADE and 'criança' not in (x.get('papel'), y.get('papel')) and gente._livre(E, a) and gente._livre(E, b) and not gente._familia(E, a, b) \
        and not ({(x.get('lacos') or {}).get(b), (y.get('lacos') or {}).get(a)} & {'aprendiz', 'mestre'}) and not (x.get('casa') and x.get('casa') == y.get('casa'))


def _de_amor(E, a, b):
    """um casal de que se conta amor: os dois com idade escrita e 20 anos ou mais, e fora do casamento de papel (18 anos ou mais de diferença)"""
    import tabelas_lacos as TL, tabelas_alma as TA
    x, y = _idade(_p(E, a)), _idade(_p(E, b)); return min(x, y) >= TL.CORTE_IDADE and abs(x - y) < TA.PAPEL_DIF


def _adultos(E, *ks): import tabelas_lacos as TL; return all(_idade(_p(E, k)) >= TL.CORTE_IDADE for k in ks)


def _amor_mudo(E, eu):
    """quem virou amigo do peito e é livre como o personagem: 1 em 6 passa a querer outra coisa, sem dizer. Não respondido em 91 dias, vai embora"""
    import regiao, noticias
    for pid in _moradores(E, _onde(E, eu)):
        v = vinc(E, pid)
        if v['x'].get('ama_viu') or _degrau(E, pid) != 'amigo do peito' or not _pode_amar(E, eu, pid): continue
        v['x'] = dict(v['x'], ama_viu=_hoje(E)); ama = _rf(E, 'amor', pid, eu).randrange(V.MUDO) == 0
        if ama: v['x']['ama'] = _hoje(E)
        ef = _grava(E, pid, v); _ap(E, ef + ((_alma('desejo_ef', E, pid, 'amor_mudo', eu, senao=[], ja=ef) or []) + _linha(E, f'{_nm(E, pid)} perdeu o que ia dizer quando você entrou') if ama else []), '(segredo do Mestre) o que cresceu calado', tipo='mestre')
    for pid in _com(E):
        v = vinc(E, pid)
        if v['x'].get('ama') and _hoje(E) - v['x']['ama'] >= V.MUDO_VAI:
            v['x'] = {a: b for a, b in v['x'].items() if a != 'ama'}; lid = _p(E, pid)['lugar']; ps = sorted(x for _, x in regiao.estradas(E, lid, abertas=True)); ef = _grava(E, pid, v) + [['pessoa', pid, f'afeto.{eu}', 'soma', dict(a=-20, r=0)]]
            if ps: ef.append(['pessoa', pid, 'lugar', 'poe', _r(E, 'parte', pid).choice(ps)])
            _ap(E, ef + noticias.nova(E, lid, f'{_nm(E, pid)} foi embora sem dizer por quê', 1, ('laço',), ja=ef), '(segredo do Mestre) o amor que ninguém viu', tipo='mestre')


def c_ama(E, eu, args):
    """`ama PID sim|nao`: a resposta a quem gosta dele e não disse. Sim abre a corte sem rolar; não, com clareza, custa e passa"""
    pos, _ = _arruma(args)
    if len(pos) < 2 or pos[1] not in ('sim', 'nao', 'não'): sys.exit('uso: ama PESSOA sim|nao')
    pid = pos[0]; v = vinc(E, pid)
    if not v['x'].get('ama'): sys.exit(f'{_nm(E, pid)} não espera essa resposta de você')
    if not _junto(E, pid, eu): sys.exit(f'{_nm(E, pid)} não está aqui: isso se diz cara a cara. Nada mudou.')
    v['x'] = {a: b for a, b in v['x'].items() if a != 'ama'}; ef = _grava(E, pid, v)
    if pos[1] == 'sim':
        if not _pode_amar(E, eu, pid): sys.exit('os dois não estão livres. Nada mudou.')
        ef.append(['pessoa', eu, 'marca.corte', 'poe', dict((_p(E, eu).get('marca') or {}).get('corte') or {}, **{pid: _hoje(E)})]); t = f'{_nm(E, pid)} ri, e demora a parar. A corte está aberta (`gente.py pede {pid}`, quando for a hora).'
    else: ef += [['pessoa', pid, f'afeto.{eu}', 'soma', dict(a=V.MUDO_NAO, r=0)]] + (_alma('desejo_ef', E, pid, 'partir', None, senao=[], ja=ef) or []); t = f'{_nm(E, pid)} agradece por você ter dito. É verdade que agradece.'
    _ap(E, ef, f'{_nm(E, eu)} responde a {_nm(E, pid)}', quem=(eu, pid)); return t


def c_posta(E, eu, args):
    """`posta sinal|farpa PID|pedido ID`: a mesa posta. Uma vez a cada 28 dias, em casa, o cônjuge responde UMA coisa"""
    import gente
    pos, _ = _arruma(args); c = gente.conjuge(E, eu) or sys.exit(f'{_nm(E, eu)} não é casado'); v = vinc(E, c); hoje = _hoje(E)
    if not pos or pos[0] not in ('sinal', 'farpa', 'pedido'): sys.exit('uso: posta sinal (o último que se viu) | farpa PESSOA | pedido ID')
    if not _junto(E, c, eu) or _onde(E, eu) != _p(E, eu)['lugar']: sys.exit(f'a mesa posta é em casa, com {_nm(E, c)}. Nada mudou.')
    if v['farpas']: sys.exit(f'há algo entre vocês: {_nm(E, c)} responde pela metade. Antes, `alma.py repara {c}`')
    if hoje < (v['x'].get('mesa') or 0): sys.exit(f"já se falou à mesa: outra pergunta, do Dia {v['x']['mesa']} em diante")
    ef = []
    if pos[0] == 'sinal':
        s = (_sinais(E) or [None])[-1] or sys.exit('não houve sinal nenhum. Nada mudou.'); vero = s['vero']
        if v['x'].pop('torta', None): vero = not vero
        t = f"de {_nm(E, s['pid'])}: " + ('"olha de novo. Ninguém faz isso à toa"' if vero else '"é cansaço. Eu conheço cansaço"')
    elif pos[0] == 'farpa':
        x = pos[1] if len(pos) > 1 else ''; w = vinc(E, x); f = max(w['farpas'], key=lambda z: z['p'], default=None) or sys.exit('não há farpa ali. Nada mudou.')
        w['sei'] = sorted(set(w['sei']) | {f['k']}); ef = _grava(E, x, w); t = f"de {_nm(E, x)}: \"{_quer(E, x, f['k'])}\""
    else:
        r = (E['mundo'].get('caixa') or {}).get(pos[1] if len(pos) > 1 else '') or sys.exit('não há esse pedido na caixa. Nada mudou.')
        t = '"esse não disse tudo"' if r.get('oculto') or any(isinstance(z, list) and 'trama' in str(z) for z in (r.get('efeitos') or {}).values()) else '"esse pede o que pede, e mais nada"'
    v['x'] = dict(v['x'], mesa=hoje + V.MESA_POSTA); _ap(E, ef + _grava(E, c, v, ef), 'a mesa posta', quem=(eu, c)); return f'À mesa, {_nm(E, c)} diz {t}.'


def _prova_cabe(E, eu, c):
    """as provas do amor que têm motivo hoje"""
    import gente
    p, q = _p(E, eu), _p(E, c); lid = q['lugar']; v = vinc(E, c); L = []
    if (q.get('feridas') or q.get('pv', 1) < 5 or any(m['dia'] >= _hoje(E) - 7 and 'a morte de' in m['o_que'] for m in q.get('memoria') or [])): L.append('a_noite')
    if _pior_farpa(E, c)[0]: L.append('o_que_esconde')
    if _parente_torto(E, c) and (p.get('maestria') or {}).get('forja', 0) >= 2 and (E['lugares'][lid].get('estoque') or {}).get('metal:0', 0) >= V.PROVA_METAL: L.append('sangue_dela')
    if (_k(_de(E, c).get('quer')) or '') in ('partir', 'volta', 'terra', 'nome_limpo', 'livre'): L.append('outra_terra')
    if any(_p(E, k).get('papel') == 'criança' and not gente.parentes(E, k) for k in _moradores(E, lid)) and not v['x'].get('crianca'): L.append('a_crianca')
    if [k for k in _moradores(E, lid) if k != c and _idade(_p(E, k)) >= 20 and _idade(q) >= 20 and gente._livre(E, k) and not gente._familia(E, c, k)]: L.append('quem_veio_antes')
    return [k for k in L if k not in v['x'].get('provas', [])]


def _prova(E, eu):
    """uma prova do amor por estação, pela caixa; e o ciúme de quem corteja dois"""
    import gente
    cs = sorted(k for k, d in ((_p(E, eu).get('marca') or {}).get('corte') or {}).items() if _vivo(E, k) and _hoje(E) - d <= 91 and _adultos(E, eu, k))      # a lei dos vinte, também aqui
    if len(cs) >= 2 and _junto(E, cs[0], eu) and _hoje(E) - (_oc(E).get('alma/ciume') or -99) >= V.MES:
        return bool(_caixa(E, cs[0], 'ciume', f'que você escolha: ele ou {_nm(E, cs[1])}', {'a': f'{_nm(E, cs[0])}', 'b': f'{_nm(E, cs[1])}', 'c': 'calo'}, 'c', motivo='o ciúme', mais=[_poe('alma/ciume', _hoje(E))], outro=cs[1]))
    c = gente.conjuge(E, eu)
    if not c or not _junto(E, c, eu) or not _adultos(E, eu, c): return False
    v = vinc(E, c)
    if _hoje(E) - (v['x'].get('prova') or -99) < V.PROVA_CADA: return False
    L = _prova_cabe(E, eu, c)
    if not L: return False
    return _prova_pede(E, eu, c, _r(E, 'prova', c).choice(L))


def _parente_torto(E, c): import gente; return next((x for x in gente.parentes(E, c) if _vivo(E, x) and not _p(E, x).get('jogador') and _p(E, x).get('papel') != 'criança' and _idade(_p(E, x)) >= 14), None)
def _pior_farpa(E, menos):
    """a farpa mais funda que o personagem tem com outra pessoa: (quem, a farpa) ou (None, None)"""
    return max(((k, x) for k in _com(E) if k != menos for x in vinc(E, k)['farpas'] if x['p'] >= 3 and _hoje(E) - x['d'] >= V.MES), key=lambda t: (t[1]['p'], t[0]), default=(None, None))


def _prova_pede(E, eu, c, k):
    """a prova k, na caixa: o sim cobra o que diz (a prata e a peça, na hora; o resto é promessa com prazo, que _promessas confere todo dia). False se hoje não cabe"""
    import itens
    o = V.PROVAS[k]; v = vinc(E, c); lid = _p(E, c)['lugar']; z = None; cu = []; mais = {}
    if k == 'sangue_dela':
        z = _parente_torto(E, c)
        if not z or E['lugares'][lid].get('estoque', {}).get('metal:0', 0) < V.PROVA_METAL: return False
        it = itens.item('arma', 0, familia=_rf(E, 'sangue_dela', c, z).choice(('espada', 'machado', 'adaga', 'maça')), dono=z); it['feito_por'] = eu; it['historia'] = list(it.get('historia') or []) + [f'Dia {_hoje(E)}: {_nm(E, eu)} forjou para {_nm(E, z)}, a pedido de {_nm(E, c)}']
        cu = [['pessoa', eu, 'moedas', 'soma', -5], ['estoque', lid, 'prata', 'soma', 5], ['estoque', lid, 'metal:0', 'soma', -V.PROVA_METAL], ['item', 'nasce', it]]
    if k == 'o_que_esconde':
        z, f = _pior_farpa(E, c)
        if not z: return False
        mais = dict(farpa=f['k'])
    v['x'] = dict(v['x'], prova=_hoje(E), provas=v['x'].get('provas', []) + [k]); w = dict(z=_nm(E, z) if z else '', lugar=E['lugares'][lid]['nome'])
    return bool(_caixa(E, c, 'prova', o[0].format(**w), {'a': o[1].format(**w), 'b': o[2].format(**w)}, 'b', motivo='o que é de casa', custos={'a': cu}, mais=_grava(E, c, v), prova=k, quem=z, **mais))


def l_prova(E, pid, letra, r):
    import gente
    eu = _eu(E); k = r['prova']; v = vinc(E, pid); sim = letra == 'a'; ef = []; n = _nm(E, pid); hoje = _hoje(E); z = r.get('quem')
    if sim:
        if k == 'a_noite': v['x'] = dict(v['x'], noite=dict(n=0, ate=hoje + V.NOITE[1])); ef = _grava(E, pid, v)      # a memória boa vem quando os dias se cumprem
        else: ef = gente.lembra(E, pid, eu, 'disse sim ao que eu pedi', 3 if k == 'a_crianca' else 1 if k == 'outra_terra' else 2)
        if k == 'o_que_esconde': v['x'] = dict(v['x'], sabe=hoje, **({'acerta': dict(com=z, k=r.get('farpa'), ate=hoje + V.ACERTA)} if z else {})); ef += _grava(E, pid, v)
        if k == 'a_crianca':
            z = next((x for x in _moradores(E, _p(E, pid)['lugar']) if _p(E, x).get('papel') == 'criança' and not gente.parentes(E, x)), None)
            if z: v['x'] = dict(v['x'], crianca=z); ef += _grava(E, pid, v) + [['pessoa', a, f'lacos.{b}', 'poe', t] for a, b, t in ((eu, z, 'filho'), (z, eu, 'pai'), (pid, z, 'filho'), (z, pid, 'mãe'))]
        if k == 'outra_terra': v['x'] = dict(v['x'], terra=dict(de=_p(E, pid)['lugar'], ate=hoje + V.TERRA[1])); ef += _grava(E, pid, v)
        if k == 'quem_veio_antes': v['x'] = dict(v['x'], torta=True); ef += _grava(E, pid, v)
        if k == 'sangue_dela' and z and (L := [i for i, it in sorted(E['itens']['itens'].items()) if it.get('dono') == z and it.get('feito_por') == eu and it.get('tipo') == 'arma']): ef += _pend(E, k='mau_uso', pid=z, item=L[-1], dia=hoje + _r(E, 'mau_uso', z).randint(*V.MAU_USO))
    elif k == 'a_noite': ef = farpa_ef(E, pid, 'ausente', 3)
    elif k == 'o_que_esconde': ef = farpa_ef(E, pid, 'mentira', 3)
    elif k == 'outra_terra': ef = [['pessoa', pid, f'afeto.{eu}', 'soma', dict(a=V.OUTRA_TERRA, r=0)]]
    elif k == 'quem_veio_antes': v['x'] = dict(v['x'], mesa=hoje + V.MESA_FECHA); ef = _grava(E, pid, v)
    elif k == 'sangue_dela': z = z or _parente_torto(E, pid); ef = gente.lembra(E, z, eu, 'negou-me uma peça, sendo de casa', -3) if z else []
    else: ef = gente.lembra(E, pid, eu, 'disse que não podíamos', -1)
    _ap(E, ef, f'o que {n} pediu', quem=(eu, pid))


def _promessas(E, eu):
    """o que se prometeu ao cônjuge, conferido todo dia: os dias em casa, a mudança, o acerto com quem se magoou. Cumprida, ele lembra; vencida, é farpa"""
    import gente
    c = gente.conjuge(E, eu)
    if not c: return
    v = vinc(E, c); x = dict(v['x']); hoje = _hoje(E); ef = []; n = _nm(E, c); fim = lambda k, bom, t, p=0, farpa='palavra': (x.pop(k), ef.extend(gente.lembra(E, c, eu, t, p) if bom else [['_farpa', farpa]]))
    if (y := x.get('noite')):
        m = y['n'] + 1 if _junto(E, c, eu) else 0
        if m >= V.NOITE[0]: fim('noite', True, 'ficou, quando eu pedi', 3)
        elif hoje >= y['ate']: fim('noite', False, '', farpa='ausente')
        elif m != y['n']: x['noite'] = dict(y, n=m)
    if (y := x.get('terra')):
        fora = _junto(E, c, eu) and _p(E, c)['lugar'] == _p(E, eu)['lugar'] != y['de']; l = _p(E, c)['lugar']
        if fora and y.get('la') == l and hoje - y['desde'] >= V.TERRA[0]: fim('terra', True, 'levou-me para outra terra, como disse', 4)
        elif hoje >= y['ate']: fim('terra', False, '')
        elif fora and y.get('la') != l: x['terra'] = dict(y, la=l, desde=hoje)
        elif not fora and y.get('la'): x['terra'] = dict(de=y['de'], ate=y['ate'])
    if (y := x.get('acerta')):
        if not _vivo(E, y['com']): x.pop('acerta')
        elif not _farpa(vinc(E, y['com']), y['k']): fim('acerta', True, f"foi acertar-se com {_nm(E, y['com'])}, como me disse", 3)
        elif hoje >= y['ate']: fim('acerta', False, '')
    if x == v['x']: return
    v['x'] = x; fs = [f[1] for f in ef if f[0] == '_farpa']; ef = _grava(E, c, v) + [f for f in ef if f[0] != '_farpa']
    for k in fs: ef += farpa_ef(E, c, k, 4 if k == 'palavra' else 3, ja=ef)
    _ap(E, ef + (_linha(E, f'{n} esperava uma coisa que você prometeu, e o dia passou') if fs else []), f'o que se prometeu a {n}', quem=(eu, c))


def l_ciume(E, pid, letra, r):
    eu = _eu(E); o = r['outro']; cs = dict((_p(E, eu).get('marca') or {}).get('corte') or {}); ef = []
    if letra == 'c':
        for x in (pid, o): ef += farpa_ef(E, x, 'mentira', 3, ja=ef)
    else: perde = o if letra == 'a' else pid; cs.pop(perde, None); ef = [['pessoa', eu, 'marca.corte', 'poe', cs]] + farpa_ef(E, perde, 'tomou', 3)
    _ap(E, ef, f'{_nm(E, eu)} entre dois', quem=(eu, pid, o))


def _casa_paga(E, eu):
    """a criança que ficou come por semana (a prata vai ao lugar)"""
    import gente
    c = gente.conjuge(E, eu); z = vinc(E, c)['x'].get('crianca') if c else None
    if z and _vivo(E, z) and (n := min(V.CRIANCA_PRATA, _p(E, eu).get('moedas', 0))) > 0: _ap(E, [['pessoa', eu, 'moedas', 'soma', -n], ['estoque', _p(E, z)['lugar'], 'prata', 'soma', n]], f'o que {_nm(E, z)} come', tipo='semana', quem=(eu,))


def _casais(E, eu):
    """O MUNDO: uma vez por mês, um casal tem a sua prova: acerta-se, briga ou se separa"""
    import noticias, regiao
    L = sorted((a, b) for a, p in E['gente'].items() if isinstance(p, dict) and p.get('estado') == 'vivo' and a != eu for b, t in (p.get('lacos') or {}).items() if t == 'cônjuge' and a < b and _vivo(E, b) and b != eu and (_p(E, b).get('lacos') or {}).get(a) == 'cônjuge' and _de_amor(E, a, b))
    if not L: return
    r = _r(E, 'casal'); a, b = r.choice(L); x = r.random(); lid = _p(E, a)['lugar']; na, nb = _nm(E, a), _nm(E, b); mem = lambda q, de, t, w: ['pessoa', q, 'memoria', 'junta', dict(dia=_hoje(E), de=de, o_que=t, peso=w)]
    if x < V.CASAL['separa'] and any(m.get('de') == b and m['peso'] < 0 for m in _p(E, a).get('memoria') or []):
        ps = sorted(z for _, z in regiao.estradas(E, lid, abertas=True)); ef = [['pessoa', a, f'lacos.{b}', 'poe', None], ['pessoa', b, f'lacos.{a}', 'poe', None], mem(a, b, 'deixou esta casa', -3)] + ([['pessoa', b, 'lugar', 'poe', r.choice(ps)]] if ps else [])
        t = f'{nb} saiu de casa com uma trouxa só; {na} fechou a janela'
    elif x < V.CASAL['separa'] + V.CASAL['briga']: ef = [mem(a, b, 'disse o que não se diz', -2), mem(b, a, 'disse o que não se diz', -2)]; t = f'{na} e {nb} brigaram na rua, e a rua ouviu'
    else: ef = [mem(a, b, 'ficou, quando era mais fácil ir', 2), mem(b, a, 'ficou, quando era mais fácil ir', 2)]; t = f'{na} e {nb} andam de braço dado outra vez'
    _ap(E, ef + noticias.nova(E, lid, t, 0, ('laço',), ja=ef), t, tipo='variedade', onde=lid, quem=(a, b))


# ---------- 4.6 o mestre ----------
def mestre_de(E): return next((k for k in _com(E) if vinc(E, k)['t'] == 'mestre'), None)
def _oficio(E, pid):
    q = _p(E, pid); o = V.OFICIO_DE.get(q.get('papel')); m = q.get('maestria') or {}
    return o or max((k for k in m if k in set(V.OFICIO_DE.values())), key=lambda k: m[k], default=None)


def c_mestre(E, eu, args):
    """`mestre PID` pede, ou mostra onde se está · `mestre PID paga [peca=] [feito]` paga a cobrança e sobe · `mestre PID mao` o preparo do mês · `mestre PID nega`"""
    pos, op = _arruma(args); op['_pos'] = pos; pid = pos[0] if pos else mestre_de(E) or sys.exit('uso: mestre PESSOA'); q = E['gente'].get(pid) or sys.exit(f'não há a pessoa "{pid}"')
    v = vinc(E, pid); hoje = _hoje(E); of = _oficio(E, pid); que = pos[1] if len(pos) > 1 else None
    if v['t'] != 'mestre':
        ja = mestre_de(E)
        if ja: sys.exit(f'{_nm(E, ja)} é o seu mestre: um por vez')
        if not of: sys.exit(f"{q['nome']} não tem ofício de mão para ensinar assim (feitiço e golpe se aprendem no `ensino.py`)")
        if (v['x'].get('fecha') or 0) > hoje: sys.exit(f"a porta de {q['nome']} está fechada até o Dia {v['x']['fecha']}")
        if (q.get('maestria') or {}).get(of, 0) <= (_p(E, eu).get('maestria') or {}).get(of, 0): sys.exit(f"{q['nome']} não sabe de {of} mais do que você")
        if v['farpas']: sys.exit(f"há algo entre você e {q['nome']}: antes, `alma.py repara {pid}`")
        if _afeto(E, pid)[0] < V.MESTRE_AFETO: sys.exit(f"{q['nome']} ainda não o conhece bastante para isso. Nada mudou.")
        if v['t']: sys.exit(f"{q['nome']} já é outra coisa para você")
        if 'ganhou' not in pos: return f"{q['nome']} ouve. É um pedido grande: `fala.py conta {pid} grande`, depois `pede`; se ganhou, `alma.py mestre {pid} ganhou`. Ele não ensina por prata: cobra de outro jeito, e um mestre magoado fala mal da sua obra com autoridade."
        if not _junto(E, pid, eu): sys.exit(f"{q['nome']} não está aqui. Nada mudou.")
        cs = list(V.COBRANCAS); _rf(E, 'cobra', pid).shuffle(cs); quer = _k(_de(E, pid).get('quer')); pri = {'nome_casa': 'sem_nome', 'obra': 'quebra', 'perdao': 'o_recado', 'ensinar': 'a_volta', 'ultimo': 'a_vigilia', 'dever_nada': 'a_recusa'}.get(quer)
        if pri: cs.remove(pri); cs.insert(0, pri)
        v.update(t='mestre', g=0, d=hoje); v['x'] = dict(v['x'], cob=cs[:4], sobe=hoje, of=of); _ap(E, _grava(E, pid, v), f"{q['nome']} aceita ensinar {_nm(E, eu)}", quem=(eu, pid), onde=_onde(E, eu))
        return f"{q['nome']} aponta o chão ao lado da porta: é ali que se começa. O que ele cobra primeiro: {V.COBRANCAS[cs[0]][0]}."
    g = v['g']; k = v['x']['cob'][g] if g < 4 else None; o = V.COBRANCAS.get(k)
    if que is None: return f"{q['nome']}: você está {V.DEGRAUS[g]}." + (f" Ele cobra: {o[0]} (custa: {_custo_diz(o[1])}), do Dia {v['x']['sobe'] + V.MESTRE_CADA} em diante." if o else ' Não há mais o que ele cobre.') + (' Uma obra por mês, ele trabalha ao seu lado: `mao`.' if 2 <= g < 4 else '')
    if que == 'nega': v['x'] = dict(v['x'], fecha=hoje + V.MESTRE_FECHA, sobe=hoje + V.MESTRE_FECHA - V.MESTRE_CADA); _ap(E, _grava(E, pid, v), f"{_nm(E, eu)} nega o que {q['nome']} cobra", quem=(eu, pid)); return f"{q['nome']} não expulsa ninguém. Só fecha a porta, até o Dia {hoje + V.MESTRE_FECHA}."
    if (v['x'].get('fecha') or 0) > hoje: sys.exit(f"a porta de {q['nome']} está fechada até o Dia {v['x']['fecha']}")
    if que == 'mao':
        if not 2 <= g < 4: sys.exit(f'{_nm(E, pid)} só põe a mão na sua obra a partir do degrau "{V.DEGRAUS[2]}". Nada mudou.')
        if hoje - (v['x'].get('mao') or -99) < V.MES: sys.exit('uma obra por mês. Nada mudou.')
        if not _junto(E, pid, eu): sys.exit(f"{q['nome']} não está aqui. Nada mudou.")
        ef, t = _f_mao_na_bancada(E, eu, pid, op, v); v['x'] = dict(v['x'], mao=hoje); _ap(E, ef + _grava(E, pid, v, ef), f"{q['nome']} trabalha ao lado de {_nm(E, eu)}", quem=(eu, pid)); return t
    if que != 'paga' or not o: sys.exit('uso: mestre PESSOA [paga|mao|nega] [peca=ITEM] [feito]')
    if hoje < v['x']['sobe'] + V.MESTRE_CADA: sys.exit(f"ainda é cedo: do Dia {v['x']['sobe'] + V.MESTRE_CADA} em diante. Nada mudou.")
    ef = _cobra_custo(E, eu, pid, o[1], op); v['g'] = g = g + 1; v['x'] = dict(v['x'], sobe=hoje); of = v['x']['of']; p = _p(E, eu)
    if g == 1: ef.append(['pessoa', eu, f'treino.{of}', 'soma', V.BANCO_TREINO]); d = f'Do banco se vê melhor: +{V.BANCO_TREINO} blocos de treino em {of}, agora e a cada estação.'
    elif g == 2: d = f'Uma obra por mês, ele trabalha ao seu lado (`alma.py mestre {pid} mao`).'
    elif g == 3:
        s = list((p.get('marca') or {}).get('segredos') or []); ch = f'caminho:{of}'; d = f'Ele conta o que só os de {of} sabem (a chave `{ch}`).'
        if ch not in s: ef.append(['pessoa', eu, 'marca.segredos', 'poe', s + [ch]])
    else: import gente; ef += gente.lembra(E, pid, eu, 'aprendeu tudo o que eu tinha', 3); d = 'Falta só uma coisa, e essa ninguém ensina: uma obra maior do que a maior dele.'
    if k == 'calado': v['x']['calado'] = hoje + 364
    _gasta(E, eu, o[1].get('blocos', 0), ef + _grava(E, pid, v, ef), f"{_nm(E, eu)} paga o que {q['nome']} cobra: {o[0]}", quem=(pid,)); return f"Pago. Agora você está {V.DEGRAUS[g]}. {d}"


def _mestre_anda(E, eu):
    """por estação, o banco ensina; a primeira obra acima da maior dele pergunta quem ensinou; aos 60, ele pede um lugar na oficina. True se tocou o personagem"""
    pid = mestre_de(E)
    if not pid: return False
    v = vinc(E, pid); hoje = _hoje(E); of = v['x'].get('of')
    if 1 <= v['g'] and hoje - (v['x'].get('banco') or v['x'].get('sobe', hoje)) >= 91 and _junto(E, pid, eu) and not v['farpas']: v['x'] = dict(v['x'], banco=hoje); _ap(E, _grava(E, pid, v) + [['pessoa', eu, f'treino.{of}', 'soma', V.BANCO_TREINO]], f'o banco de {_nm(E, pid)}', tipo='variedade', quem=(eu, pid))
    if v['g'] >= 1 and not v['x'].get('disse'):
        obras = [(it.get('cat', 0), it['nome']) for it in E['itens']['itens'].values() if it.get('feito_por') == eu and it.get('tipo') in ('arma', 'armadura', 'escudo')]; dele = [it.get('cat', 0) for it in E['itens']['itens'].values() if it.get('feito_por') == pid] + [((_p(E, pid).get('maestria') or {}).get(of, 0)) // 2]
        if obras and max(obras)[0] > max(dele):
            v['x'] = dict(v['x'], disse=hoje); return bool(_caixa(E, pid, 'passou', f'nada, e olha {max(obras)[1]}: é maior do que a maior dele. Perguntam quem ensinou você', {'a': f'digo que foi {_nm(E, pid)} (metade da fama é dele)', 'b': 'não digo'}, 'b', motivo='o mestre', mais=_grava(E, pid, v)))
    if _idade(_p(E, pid)) >= V.MESTRE_TERMO and v['g'] >= 3 and not v['x'].get('lugar'): v['x'] = dict(v['x'], lugar=hoje); return bool(_caixa(E, pid, 'lugar', 'um banco na sua oficina, perto do fogo', {'a': 'tem (3 de prata, para a mudança)', 'b': 'não há lugar'}, 'b', motivo='o mestre velho', mais=_grava(E, pid, v), custos={'a': [['pessoa', eu, 'moedas', 'soma', -3], ['pessoa', pid, 'moedas', 'soma', 3]]}))
    return False


def l_passou(E, pid, letra, r):
    import gente
    eu = _eu(E); v = vinc(E, pid); v['g'] = 4 if letra == 'a' else v['g']; f = max(0, _p(E, eu).get('fama') or 0)
    if letra == 'a': n = min(2, f); ef = _grava(E, pid, v) + ([['pessoa', eu, 'fama', 'soma', -n]] if n else []) + [['pessoa', pid, 'fama', 'soma', max(1, n)]] + gente.lembra(E, pid, eu, 'disse a todos quem o ensinou', 3)
    else:
        ef = farpa_ef(E, pid, 'tomou', 4); x = [k for k in _moradores(E, _p(E, pid)['lugar']) if k != pid]
        for k in _r(E, 'passou', pid).sample(x, min(2, len(x))): ef += gente.lembra(E, k, eu, f'{_nm(E, pid)} diz que a obra dele não dura', -1)
    _ap(E, ef, f'quem ensinou {_nm(E, eu)}', quem=(eu, pid))


def l_lugar(E, pid, letra, r):
    import gente
    eu = _eu(E); casa = _p(E, eu)['lugar']; ef = gente.lembra(E, pid, eu, 'deu-me um banco perto do fogo', 4) if letra == 'a' else gente.lembra(E, pid, eu, 'não teve lugar para mim', -2)
    if letra == 'a' and _p(E, pid)['lugar'] != casa: ef.append(['pessoa', pid, 'lugar', 'poe', casa])
    _ap(E, ef, f'{_nm(E, pid)} pede um lugar', quem=(eu, pid))


# ---------- 4.7 o rival ----------
def _segredo(k, senao=None): return (getattr(__import__('tabelas_segredo'), 'ALMA', None) or {}).get(k, senao)
def rival_de(E): return next((k for k in _com(E) if vinc(E, k)['t'] == 'rival'), None)


def _escolhe_rival(E, eu):
    import regiao, gente
    sal = regiao.saltos(E, _p(E, eu)['lugar']); p = _p(E, eu); r = _segredo('RIVAL')
    if r and _vivo(E, r) and sal.get(_p(E, r).get('lugar'), 99) <= V.RIVAL_LONGE and not gente._familia(E, eu, r) and vinc(E, r)['t'] is None: return r
    ma = p.get('maestria') or {}; of = max((o for o in ma if o in set(V.OFICIO_DE.values())), key=lambda o: ma[o], default=None); C = []
    for k, q in sorted(E['gente'].items()):
        if not isinstance(q, dict) or q.get('estado') != 'vivo' or k == eu or q.get('papel') == 'criança' or gente._familia(E, eu, k) or vinc(E, k)['t'] or sal.get(q.get('lugar'), 99) > V.RIVAL_LONGE: continue
        v = vinc(E, k); dele = _oficio(E, k); lut = (p.get('nivel') or 0) - V.RIVAL_FAIXA[0] <= (q.get('nivel') or 0) <= (p.get('nivel') or 0) + V.RIVAL_FAIXA[1]
        if not ((of and dele == of and abs((q.get('maestria') or {}).get(of, 0) - ma[of]) <= 4) or (not of and q.get('papel') in ('aventureiro', 'capitão', 'guarda') and lut)): continue
        if any(m.get('de') == eu for m in q.get('memoria') or []) or _farpa(v, 'tomou'): C += [k] * (4 if _farpa(v, 'tomou') else 1)
    return _rf(E, 'rival', eu).choice(C) if C else None


def _rival_anda(E, eu):
    """o rival cresce com o personagem; e, com 28 dias ou mais entre eles, os cinco atos, cada um esperando o fato. True se tocou"""
    import caixa
    hoje = _hoje(E); pid = rival_de(E)
    if not pid:
        if hoje - (_oc(E).get('alma/dia0') or hoje) < V.RIVAL_DIA or hoje - (_oc(E).get('alma/semrival') or -99) < V.MES: return False
        k = _escolhe_rival(E, eu)
        if not k: _ap(E, [_poe('alma/semrival', hoje)], '(segredo do Mestre) ninguém à altura, por ora', tipo='mestre'); return False
        v = vinc(E, k); v.update(t='rival', g=0, d=hoje); v['x'] = dict(v['x'], ato=hoje - V.RIVAL_CADA); _ap(E, _grava(E, k, v), '(segredo do Mestre) alguém mede o mesmo caminho', tipo='mestre'); pid = k
    v = vinc(E, pid); g = v['g']
    if hoje - (v['x'].get('ato') or 0) < V.RIVAL_CADA or g >= 5 or not _semana(E): return False
    p = _p(E, eu); q = _p(E, pid); ini = _passo(E, 'rival', V.RIVAL_DIA)
    if ini is None: return False
    antes = v['x'].get('ato') or 0; v['x'] = dict(v['x'], ato=hoje); v['g'] = g + 1; ef = _grava(E, pid, v) + ini
    if g == 4: return _rival_fim(E, eu, pid, v, ef)
    ato = V.ATOS[g]; o = V.RIVAL[ato]; cu = {}; w = dict(o[1]); reg = {}; txt = o[0]
    if ato in ('copia', 'passa'):                           # os dois só acontecem com uma coisa de verdade na mão: a peça que ele põe à venda, a encomenda que ele quer levar
        reg = (_copia if ato == 'copia' else _leva)(E, eu, pid)
        if not reg:                                         # espera; passado muito tempo sem haver o quê, o ato fica para trás
            if hoje - antes >= V.RIVAL_ESPERA: _ap(E, ef, '(segredo do Mestre) um ato que não teve com o quê', tipo='mestre')
            return False
        ef += reg.pop('ef', []); d = reg.pop('diz'); txt = txt.format(**d); w = {l: t.format(**d) for l, t in w.items()}
    minhas = [i for i, it in sorted(E['itens']['itens'].items()) if it.get('dono') == eu and it.get('feito_por') == eu and not it.get('uso') and it.get('tipo') in ('arma', 'armadura', 'escudo')]
    if ato == 'mede':
        if not minhas:                                      # espera haver uma peça para medir; se não há nunca, o ato fica para trás
            if hoje - antes >= V.RIVAL_ESPERA: _ap(E, ef, '(segredo do Mestre) um ato que não teve com o quê', tipo='mestre')
            return False
        import mercado
        i = min(minhas, key=lambda i: E['itens']['itens'][i].get('cat', 0)); pr = min(q.get('moedas', 0), mercado.preco_peca(E['itens']['itens'][i])); cu = {'a': [['item', i, 'dono', 'poe', pid], ['item', i, 'historia', 'junta', f"{p['nome']} vendeu a {q['nome']}, que mede o mesmo caminho, por {pr} de prata"], ['pessoa', pid, 'moedas', 'soma', -pr], ['pessoa', eu, 'moedas', 'soma', pr]]}
        ped = f"{o[0]}: {E['itens']['itens'][i]['nome']}, por {pr} de prata"
        return bool(_caixa(E, pid, 'rival', ped, o[1], 'b', motivo='quem mede', custos=cu, mais=ef, ato=ato))
    if ato in ('copia', 'passa'): cu = {'a': [['pessoa', eu, 'fama', 'soma', -1]] if ato == 'copia' and (p.get('fama') or 0) > 0 else [], 'b': [['pessoa', eu, 'cansaco', 'soma', 2]], 'c': []}
    if ato == 'cai':
        cu = {x: [['pessoa', eu, 'moedas', 'soma', -V.RIVAL_PRATA], ['pessoa', pid, 'moedas', 'soma', V.RIVAL_PRATA]] for x in 'ab'}; i = next((i for i, it in sorted(E['itens']['itens'].items()) if it.get('dono') == pid and not it.get('uso')), None)
        if i: w['b'] = w['b'].format(peca=E['itens']['itens'][i]['nome']); reg = dict(item=i)
        else: w.pop('b'); cu.pop('b')                       # não tem o que vender: não há o que comprar barato
    return bool(_caixa(E, pid, 'rival', txt, w, 'c' if ato == 'cai' else 'a', motivo='o rival', custos=cu, mais=ef, ato=ato, **reg))


def _copia(E, eu, pid):
    """a cópia: uma peça do rival, do feitio da última que o personagem fez, na prateleira da praça dele, mais barata (peca.preco). Sai da mão do rival, ou da forja dele, com a matéria do lugar. {} se não dá"""
    import itens, mercado
    lid = _p(E, eu)['lugar']; I = E['itens']['itens']; minha = max((i for i, it in I.items() if it.get('feito_por') == eu and it.get('tipo') in ('arma', 'armadura', 'escudo') and not ((_oc(E).get(f'peca/{i}') or {}).get('ramo') or {}).get('so_uma')), default=None)
    if not minha or not mercado.tem_mercado(E, lid): return {}
    m = I[minha]; est = E['lugares'][lid].get('estoque') or {}; igual = lambda it: (it.get('tipo'), it.get('familia'), it.get('material')) == (m.get('tipo'), m.get('familia'), m.get('material'))
    i = next((i for i, it in sorted(I.items()) if it.get('dono') == pid and not it.get('uso') and it.get('feito_por') != eu and igual(it) and mercado._e_peca(it)), None)
    if i: it = I[i]; ef = [['item', i, 'dono', 'poe', None], ['item', i, 'onde', 'poe', lid]]
    else:
        bem = 'couro' if m.get('material') == 'couro' else 'metal'; mao = max((_p(E, pid).get('maestria') or {}).get(o, 0) for o in ('forja', 'couro')) // 2
        c = next((c for c in range(min(m.get('cat', 0), mao, 2), -1, -1) if est.get(f'{bem}:{c}', 0) >= V.PROVA_METAL), None)
        if c is None: return {}
        try: it = itens.item(m['tipo'], c, onde=lid, **{a: m[a] for a in ('familia', 'material', 'cobre') if m.get(a)})
        except SystemExit: return {}
        it['feito_por'] = pid; i = f"i{E['itens']['seq'] + 1:04d}"; ef = [['estoque', lid, f'{bem}:{c}', 'soma', -V.PROVA_METAL], ['item', 'nasce', it]]
    pr = max(1, int(-(-mercado.valor(it) * V.COPIA // 1)))
    return dict(item=i, lid=lid, ef=ef + [_poe('alma/copia', dict(item=i, lid=lid, de=pid))], diz=dict(peca=it['nome'], minha=m['nome'], n=pr, menos=f'{1 - V.COPIA:.0%}'))


@G.em('peca.preco')
def _mais_barata(v, E, lid, it):
    x = _oc(E).get('alma/copia'); return v * V.COPIA if x and x['item'] == it.get('id') and x['lid'] == lid and it.get('onde') == lid else v


def _tira_copia(E, some=False):
    """a cópia sai da praça (se ninguém a comprou): volta à mão do rival, ou se parte à vista de todos"""
    x = _oc(E).get('alma/copia')
    if not x: return []
    it = E['itens']['itens'].get(x['item']) or {}; ef = [_poe('alma/copia', None)]
    if it.get('onde') != x['lid'] or it.get('dono'): return ef
    return ef + ([['item', x['item'], 'some']] if some else [['item', x['item'], 'dono', 'poe', x['de']]] if _vivo(E, x['de']) else [])


def _leva(E, eu, pid):
    """a encomenda (ou o pedido de confiança) aberta do personagem, que o rival quer levar: {} se não há nenhuma"""
    M_ = _p(E, eu).get('marca') or {}; x = next((x for x in (M_.get('encomendas') or {}).get('L') or [] if x.get('fase') == 'aberta' and _vivo(E, x.get('de')) and x['de'] != pid), None)
    if x: return dict(ped=['encomenda', x['id'], x['de']], diz=dict(freg=_nm(E, x['de']), ch=f'{V.DISPUTA:.0%}'))
    k = next((k for k, m in sorted((M_.get('missoes') or {}).items()) if isinstance(m, dict) and not m.get('feito') and not m.get('refeito') and _vivo(E, k) and k != pid), None)
    return dict(ped=['missao', k, k], diz=dict(freg=_nm(E, k), ch=f'{V.DISPUTA:.0%}')) if k else {}


def _perde(E, eu, pid, ped):
    """o pedido vai com o rival: sai do personagem sem mágoa, e a paga (o que houver na bolsa) é dele. [] se já não estava aberto"""
    import gente, tabelas_encomendas as X
    k, x, de = ped; M_ = _p(E, eu).get('marca') or {}
    if k == 'encomenda':
        m = M_.get('encomendas') or {}; r = next((y for y in m.get('L') or [] if y.get('id') == x and y.get('fase') == 'aberta'), None)
        if not r: return []
        ef = [['pessoa', eu, 'marca.encomendas', 'poe', dict(m, L=[y for y in m['L'] if y is not r], prox=_hoje(E) + X.INTERVALO[0])]]; pg = r.get('prata') or 0
    else:
        ms = dict(M_.get('missoes') or {}); r = ms.pop(x, None)
        if not r or r.get('feito'): return []
        ef = [['pessoa', eu, 'marca.missoes', 'poe', ms], _poe('missoes_fechadas', list(_oc(E).get('missoes_fechadas') or []) + [x])]; pg = r.get('paga') or 0
    pg = int(min(pg, _p(E, de).get('moedas', 0)))
    return ef + ([['pessoa', de, 'moedas', 'soma', -pg], ['pessoa', pid, 'moedas', 'soma', pg]] if pg > 0 else []) + gente.lembra(E, de, pid, 'fez o que eu tinha pedido a outro', 2)


def l_rival(E, pid, letra, r):
    import gente
    eu = _eu(E); v = vinc(E, pid); ato = r['ato']; v['marca3'] += V.RIVAL[ato][2][letra]; ef = []; n = _nm(E, pid)
    if ato == 'copia': ef = _tira_copia(E, some=letra == 'c')
    if (ato, letra) == ('mede', 'c'): ef = [['pessoa', pid, 'treino.forja', 'soma', 6]] + gente.lembra(E, pid, eu, 'abriu a peça comigo e não escondeu nada', 2)
    elif (ato, letra) == ('mede', 'b'): ef = gente.lembra(E, pid, eu, 'não quis vender para mim', -1)
    elif (ato, letra) == ('copia', 'c'): ef += _grava(E, pid, v); ef += farpa_ef(E, pid, 'vergonha', 3, ja=ef)
    elif (ato, letra) == ('copia', 'b'): ef += [['pessoa', eu, 'fama', 'soma', 1]]
    elif ato == 'passa' and not (vai := _perde(E, eu, pid, r['ped'])): ef = _linha(E, f"o que {_nm(E, r['ped'][2])} pediu já estava resolvido quando {n} chegou")      # o pedido se cumpriu, ou acabou, antes da resposta
    elif (ato, letra) == ('passa', 'a'): ef = vai + gente.lembra(E, pid, eu, 'viu-me ganhar e tirou o chapéu', 1)
    elif (ato, letra) == ('passa', 'b'): w = _r(E, 'disputa', pid).random() < V.DISPUTA; ef = ([] if w else vai) + [['pessoa', eu if w else pid, 'fama', 'soma', 1]] + _linha(E, f"diante de {_nm(E, r['ped'][2])}, {_nm(E, eu if w else pid)} ficou com a obra")
    elif (ato, letra) == ('passa', 'c'): ef = gente.lembra(E, pid, eu, 'falou mal da minha obra ao freguês', -2)
    elif (ato, letra) == ('cai', 'a'): ef = gente.lembra(E, pid, eu, 'levantou-me quando eu caí', 4)
    elif (ato, letra) == ('cai', 'b'):
        i = r.get('item'); it = E['itens']['itens'].get(i or '') or {}; ef = ([['item', i, 'uso', 'poe', None]] if it.get('uso') else []) + [['item', i, 'dono', 'poe', eu]] if it.get('dono') == pid else [['pessoa', pid, 'moedas', 'soma', -(m := min(V.RIVAL_PRATA, _p(E, pid).get('moedas', 0)))], ['pessoa', eu, 'moedas', 'soma', m]] if _p(E, pid).get('moedas', 0) > 0 else []; ef += gente.lembra(E, pid, eu, 'comprou barato o que era a minha vida', -3)
    if not any(f[2:4] == ['marca.vinculo', 'poe'] for f in ef if len(f) > 3): ef += _grava(E, pid, v, ef)
    _ap(E, ef, f'{n} e {_nm(E, eu)}', quem=(eu, pid))


def _rival_fim(E, eu, pid, v, ef):
    import gente, noticias
    n = _nm(E, pid); m = v['marca3']; lid = _p(E, pid)['lugar']
    if m >= 2: v['x'] = dict(v['x'], socio=_hoje(E)); t = f'{n} propõe sociedade a {_nm(E, eu)}: uma obra por mês, a quatro mãos'; ef = _grava(E, pid, v) + gente.lembra(E, pid, eu, 'melhor com ele do que contra', 3)
    elif m <= -2: v['t'] = None; ef = _grava(E, pid, v) + [['pessoa', pid, f'lacos.{eu}', 'poe', 'inimigo'], ['pessoa', eu, f'lacos.{pid}', 'poe', 'inimigo'], ['pessoa', pid, f'afeto.{eu}', 'soma', dict(a=0, r=60)]]; t = f'{n} jura, na praça, que vai fechar a porta de {_nm(E, eu)}'
    else: v['g'] = 4; v['x'] = dict(v['x'], ato=_hoje(E) + 336); ef = _grava(E, pid, v); t = f'{n} e {_nm(E, eu)} mediram-se outra vez, e o vencido pagou a festa'
    _ap(E, ef + noticias.nova(E, lid, t, 1, ('laço',), ja=ef) + _semana_ef(E), t, tipo='variedade', onde=lid, quem=(eu, pid)); return True


def _rival_cresce(E, eu):
    """quem está atrás leva por semana metade da experiência que o personagem ganhou; nunca é empurrado acima dele"""
    import nivel
    p = _p(E, eu); t = (p.get('nivel') or 0) * 100 + nivel.experiencia(p); antes = _oc(E).get('alma/xp'); ef = [_poe('alma/xp', t)] if t != antes else []; pid = rival_de(E)
    if pid and antes is not None and t > antes and (_p(E, pid).get('nivel') or 0) < (p.get('nivel') or 0): ef += nivel.feito(E, pid, (), 'forja' if _oficio(E, pid) else 'luta', 'mede o mesmo caminho', fixo=int((t - antes) * V.RIVAL_FATIA), ja=ef)
    _ap(E, ef, '(segredo do Mestre) o que cresce do outro lado da rua', tipo='mestre')
    if pid and (s := vinc(E, pid)['x']).get('socio') and _junto(E, pid, eu) and _hoje(E) - (s.get('mao') or -99) >= V.MES:
        v = vinc(E, pid); f, _ = _f_mao_na_bancada(E, eu, pid, {}, v); v['x'] = dict(v['x'], mao=_hoje(E)); _ap(E, f + _grava(E, pid, v), f'{_nm(E, pid)}, a quatro mãos', tipo='variedade', quem=(eu, pid))


# ---------- 4.8 a trégua ----------
def _portas(E, eu, pid):
    """as portas que o estado já abre, com as que alguém abriu à mão"""
    import gente, frentes
    v = vinc(E, pid); L = list(v['x'].get('portas', [])); q = _p(E, pid)
    if 'terceiro' not in L and any(f.get('tipo') != 'fio' and f.get('dono') not in (pid, eu) and f.get('onde') in (q.get('lugar'), _p(E, eu).get('lugar')) and f.get('passo', 0) >= 3 for f in frentes.ativas(E).values()): L.append('terceiro')
    if 'o_filho' not in L and any(_vivo(E, k) and k != eu and ((vinc(E, k)['grato'] or {}).get('n') == 3 or any(m.get('de') == eu and _casa(m['o_que'], V.GRATO_DE) == 3 and m['peso'] > 0 for m in _p(E, k).get('memoria') or [])) for k in gente.parentes(E, pid)): L.append('o_filho')
    if 'cansou' not in L and (_idade(q) >= V.IDADE_CANSA or (v['x'].get('perdeu') or 0) >= V.CANSOU): L.append('cansou')
    return L


def _falha(E, pid):
    a, r = _afeto(E, pid); c = max(V.FALHA[0], min(V.FALHA[1], (r - a) / V.FALHA[2])); return max(V.FALHA[0], c - (vinc(E, pid)['x'].get('firme') or 0))      # `firme`: a 16 baixa a chance de ele falhar


def _magoa_quem(E, eu, pid):
    """quem se magoa se o personagem andar com ele: quem tem laço de inimigo com ele, ou parente que ele feriu"""
    return [k for k, q in sorted(E['gente'].items()) if isinstance(q, dict) and q.get('estado') == 'vivo' and k not in (eu, pid) and not q.get('jogador') and (q.get('afeto') or {}).get(eu)
            and ((q.get('lacos') or {}).get(pid) in ('inimigo', 'rival') or any(m.get('de') == pid and m['peso'] <= -3 for m in q.get('memoria') or []))][:4]


def c_tregua(E, eu, args):
    """`tregua PID [dias=7 a 28] [sim]`: a porta, o risco e quem se magoa; com `sim`, começa · `tregua PID perdao|jura|cada` no fim"""
    import contrato, gente
    pos, op = _arruma(args); pid = pos[0] if pos else sys.exit('uso: tregua PESSOA [dias=7 a 28] [sim]'); q = E['gente'].get(pid) or sys.exit(f'não há a pessoa "{pid}"'); v = vinc(E, pid); que = pos[1] if len(pos) > 1 else None
    if v['t'] == 'tregua': sys.exit(f"já há trégua com {q['nome']}, até o Dia {v['x'].get('ate')}: no fim, {_gn(E, pid, 'ele')} vem perguntar")
    if _degrau(E, pid) != 'inimigo' and not any(f['k'] == 'sangue' or f['erros'] >= V.ERROS for f in v['farpas']) and _afeto(E, pid)[1] < 30 and (q.get('lacos') or {}).get(eu) != 'inimigo': sys.exit(f"{q['nome']} não é seu inimigo: não há guerra para parar")
    if v['t']: sys.exit(f"{q['nome']} já é outra coisa para você")
    L = _portas(E, eu, pid)
    if not L: return f"Não há porta: {q['nome']} não tem por que ouvir. Portas abrem: poupá-lo podendo matar; um perigo que quer os dois; alguém dele salvo por você; a prova de que a ofensa era mentira de outro; ou ele cansar de perder."
    quem = _magoa_quem(E, eu, pid); dias = int(op.get('dias') or 14) if str(op.get('dias') or 14).isdigit() else 0
    if que != 'sim': return f"Há porta: {', '.join(V.PORTAS[x] for x in L)}. {q['nome']} ouve, sem dado. Dura um trabalho juntos (7 a 28 dias), e {_falha(E, pid):.0%} é o risco de ele falhar antes do fim (dá sinal antes; se falha, leva até um quarto da sua prata, no máximo 20). " + (f"Vão se magoar: {', '.join(_nm(E, k) for k in quem)}. " if quem else 'Ninguém daqui se magoa com isso. ') + f'Para começar: `alma.py tregua {pid} dias=14 sim`.'
    if not V.TREGUA_DIAS[0] <= dias <= V.TREGUA_DIAS[1]: sys.exit(f'a trégua dura de {V.TREGUA_DIAS[0]} a {V.TREGUA_DIAS[1]} dias. Nada mudou.')
    if not _junto(E, pid, eu): sys.exit(f"{q['nome']} não está aqui: isso se fala cara a cara. Nada mudou.")
    falha = _r(E, 'tregua', pid).random() < _falha(E, pid); hoje = _hoje(E); v.update(t='tregua', d=hoje); v['x'] = dict(v['x'], ate=hoje + dias, falha=falha, porta=L[0]); ef = _grava(E, pid, v)
    for k in quem: ef += gente.lembra(E, k, eu, 'anda com quem me feriu', V.MAGOA_TREGUA)
    for a, b in ((eu, pid), (pid, eu)):
        if (_p(E, a).get('lacos') or {}).get(b) == 'inimigo': ef.append(['pessoa', a, f'lacos.{b}', 'poe', None])
    _ap(E, ef, f"trégua entre {_nm(E, eu)} e {q['nome']}, até o Dia {hoje + dias}", quem=(eu, pid), onde=_onde(E, eu)); junto = ''
    try: contrato.favor(E, eu, pid, min(dias, contrato.C.CONTRATO_DIAS), 'a trégua'); junto = ' Ele anda com você.'
    except SystemExit: junto = ' Cada um faz a sua parte: junto, ele não anda.'
    return f"{q['nome']} cospe no chão, e depois estende a mão. Até o Dia {hoje + dias}.{junto}"


def _tregua_anda(E, eu):
    """a trégua que corre: o sinal no meio, se vai falhar; no fim, ou falha, ou pergunta"""
    import gente, noticias
    hoje = _hoje(E)
    for pid in _com(E):
        v = vinc(E, pid); x = v['x']
        if v['t'] != 'tregua': continue
        if x.get('falha') and not x.get('sinal') and hoje >= (v['d'] + x['ate']) // 2 and _junto(E, pid, eu):      # `mostrou` só quando a MESA o disser (_fila_anda)
            l = _linha(E, _r(E, 'fala', pid).choice([_gn(E, pid, z) for z in V.TRAICAO['preco_melhor'][0]]).format(n=_nm(E, pid)), dict(q='tregua', pid=pid))
            if l: v['x'] = dict(x, sinal=hoje); _ap(E, _grava(E, pid, v) + l, '(segredo do Mestre) o sinal no meio da trégua', tipo='mestre')
            continue
        if hoje < x.get('ate', 0): continue
        if x.get('falha') and x.get('mostrou'):
            v['t'] = None; v['x'] = {a: b for a, b in x.items() if a not in ('ate', 'falha', 'sinal', 'mostrou', 'porta', 'portas', 'fim')}; ef = _grava(E, pid, v); m = min(20, _p(E, eu).get('moedas', 0) // 4) if _junto(E, pid, eu) else 0
            if m: ef += [['pessoa', eu, 'moedas', 'soma', -m], ['pessoa', pid, 'moedas', 'soma', m]]
            ef += [['pessoa', pid, f'lacos.{eu}', 'poe', 'inimigo'], ['pessoa', eu, f'lacos.{pid}', 'poe', 'inimigo']]
            _ap(E, ef + _linha(E, f'{_nm(E, pid)} foi embora antes do sol' + (f', com {m} de prata sua' if m else '')), f'{_nm(E, pid)} quebra a trégua', quem=(eu, pid)); continue
        if x.get('falha') and hoje < x['ate'] + 14: continue      # o sinal ainda não se viu: espera um pouco; se nunca se viu, não falha
        if x.get('fim') and hoje - x['fim'] < 21: continue
        jura = x.get('porta') in V.JURA_DE and not _farpa(v, 'sangue') and not (_p(E, pid).get('lacos') or {}).get(eu)
        op = {'a': 'está perdoado, dos dois lados', **({'b': 'fique comigo (jura)'} if jura else {}), 'c': 'cada um na sua'}
        if _junto(E, pid, eu): v['x'] = dict(x, fim=hoje); _caixa(E, pid, 'tregua', 'saber o que são agora, acabado o trabalho', op, 'c', motivo='o fim da trégua', mais=_grava(E, pid, v))
        elif hoje >= x['ate'] + 56: l_tregua(E, pid, 'c', {})


def l_tregua(E, pid, letra, r):
    import gente
    eu = _eu(E); v = vinc(E, pid); a, rr = _afeto(E, pid); sang = _farpa(v, 'sangue'); v['t'] = None; v['x'] = {k: z for k, z in v['x'].items() if k not in ('ate', 'falha', 'sinal', 'mostrou', 'porta', 'portas', 'fim', 'traiu')}; ef = []
    if letra in 'ab':
        v['farpas'] = [dict(sang, p=3, calada=True, erros=0)] if sang else []; alvo = 30 if sang else V.PERDAO_R; ef = _grava(E, pid, v) + ([['pessoa', pid, f'afeto.{eu}', 'soma', dict(a=0, r=alvo - rr)]] if rr != alvo else [])
        ef += gente.lembra(E, pid, eu, 'parou a guerra entre nós', 3)
        if letra == 'b': ef += [['pessoa', eu, f'lacos.{pid}', 'poe', 'jurado'], ['pessoa', pid, f'lacos.{eu}', 'poe', 'jurado'], ['pessoa', pid, f'afeto.{eu}', 'pago', _hoje(E)]]
    else: n = min(rr, 59) - rr; v['x'] = dict(v['x'], na_sua=_hoje(E)); ef = _grava(E, pid, v) + ([['pessoa', pid, f'afeto.{eu}', 'soma', dict(a=0, r=n)]] if n else [])      # abaixo do degrau de inimigo: não age mais
    _ap(E, ef, f'o fim da trégua com {_nm(E, pid)}', quem=(eu, pid))


# ---------- 4.9 a traição que se entende ----------
def _perto(E, eu):
    """quem pode trair: companheiro, amigo do peito, cônjuge, mestre, aprendiz, gente em trégua"""
    import gente
    L = set(gente.companheiros(E, eu)) | {k for k in _com(E) if vinc(E, k)['t'] in ('mestre', 'tregua')} | {k for k in _moradores(E, _p(E, eu)['lugar']) if _degrau(E, k) == 'amigo do peito'}
    c = gente.conjuge(E, eu); return sorted(k for k in L | ({c} if c else set()) if _vivo(E, k) and not irmao(E, k) and _p(E, k).get('papel') != 'criança')


def _mandante(E, eu):
    import fio
    F = fio.de(E, eu); q = fio.inimigo(E, F) if F else None; return q if _vivo(E, q) else None


def _motivos(E, eu, k):
    """os motivos da tabela que estão de pé hoje, na ordem dela"""
    import gente, frentes
    q = _p(E, k); v = vinc(E, k); d = _de(E, k); L = []; dv = d.get('deve') or {}; of = gente._oferta(E, eu, k); man = _mandante(E, eu)
    if dv.get('k') in ('prata', 'aposta', 'aluguel') and dv.get('a') != eu and not dv.get('paga') and (dv.get('a') not in E['gente'] or _p(E, dv['a']).get('lugar') != q.get('lugar')) and (man or _segredo('MANDANTE')): L.append('preso_na_divida')
    if any((_p(E, x).get('marca') or {}).get('cativo') for x in (q.get('lacos') or {})): L.append('tem_um_dos_meus')
    if (v['x'].get('obras') or 0) >= V.OBRAS_SEM_NOME: L.append('sem_meu_nome')
    if _hoje(E) - (v['x'].get('cruzou') or -999) < 364: L.append('nao_posso_mais')
    if any(f.get('tipo') == 'fio' and f.get('fio') == eu and f.get('passo', 0) >= 4 for f in frentes.ativas(E).values()) and _afeto(E, k)[0] >= 70: L.append('para_te_salvar')
    if any(x != eu and _vivo(E, x) and _degrau(E, x) == 'inimigo' for x in (q.get('lacos') or {}) if (q.get('lacos') or {})[x] not in ('inimigo', 'rival')): L.append('do_outro_lado')
    if k in gente.companheiros(E, eu) and not gente._querer_pago(E, eu, k) and of: L.append('preco_melhor')
    return L


def _pode_abrir(E, eu, k):
    o = _oc(E); m = _p(E, k).get('marca') or {}; esc = (_p(E, eu).get('marca') or {}).get('escola') or {}
    drama = any(isinstance(x, dict) and x.get('pid') == k and x.get('perto') for x in esc.get('L') or []) or (isinstance(m.get('banco'), dict) and m['banco'].get('passo'))      # o drama do aprendiz da 9 e da 16 cala este
    return not o.get('alma/trai') and _hoje(E) - (o.get('alma/trai_fim') or -999) >= V.TRAI_ENTRE and not drama and _hoje(E) - (o.get('alma/dia0') or _hoje(E)) >= V.TRAI_ENTRADA


def trai(E, eu, k):
    """no lugar de gente._trai: a conta de hoje (lealdade, oferta, dado) abre um relógio, em vez de trair"""
    import gente, tabelas_lacos as TL, estado
    if not G.vale(E) or not _vivo(E, k) or irmao(E, k): return
    a, r = gente.afeto(E, k, eu); leal = a - r
    if leal >= TL.LEALDADE_TRAI or not _pode_abrir(E, eu, k) or not gente._oferta(E, eu, k): return
    if estado.sorte(E, f'trai|{k}').random() >= TL.TRAI_BASE + (TL.LEALDADE_TRAI - leal) / 100: return
    _abre_trai(E, eu, k, (_motivos(E, eu, k) or ['preco_melhor'])[0])


def _abre_trai(E, eu, k, m):
    ini = _passo(E, 'traicao', V.TRAI_ENTRADA)
    if ini is None: return False
    x = dict(quem=k, k=m, passo=0, d=_hoje(E), prox=_hoje(E) + _r(E, 'trai', k).randint(*V.TRAI_PASSO), vistos=[], mandante=_mandante(E, eu))
    _ap(E, ini + [_poe('alma/trai', x)], f'(segredo do Mestre) o relógio de {_nm(E, k)}: {m}', tipo='mestre'); return True


def _sem_sinais(E): L = [x for x in _fila(E) if (x.get('s') or {}).get('q') != 'trai']; return [_poe('alma/fila', L or None)] if L != _fila(E) else []      # o relógio acabou: o gesto que ainda não saiu já não sai
def _fecha_trai(E, porque, mais=(), conta=True): _ap(E, [_poe('alma/trai', None)] + ([_poe('alma/trai_fim', _hoje(E))] if conta else []) + _sem_sinais(E) + list(mais), f'(segredo do Mestre) o relógio parou: {porque}', tipo='mestre')


def _trai_anda(E, eu):
    """o relógio aberto: um sinal a cada 14 a 21 dias; o ato, só com dois sinais VISTOS. True se tocou o personagem"""
    t = _oc(E).get('alma/trai')
    if not t: return False
    k = t['quem']; hoje = _hoje(E)
    if not _vivo(E, k) or t.get('eu') not in (None, eu): _fecha_trai(E, 'quem ia trair já não está'); return False
    if _junto(E, k, eu): t = _longe(E, t, None)
    elif not t.get('longe'): t = _longe(E, t, hoje)
    elif hoje - t['longe'] >= V.TRAI_LONGE: _fecha_trai(E, 'os dois não se veem há muito', conta=False); return False      # quem se mudou não fica com um relógio aberto para sempre, e outro pode começar
    if hoje < t['prox']: return False
    r = _r(E, 'trai_anda', k); prox = hoje + r.randint(*V.TRAI_PASSO)
    if t['k'] == 'preco_melhor' and __import__('gente')._querer_pago(E, eu, k) and _afeto(E, k)[0] - _afeto(E, k)[1] >= 10: _fecha_trai(E, 'ele tem o que queria'); return False
    if not _junto(E, k, eu): return False      # sem o personagem por perto, espera: o sinal que ninguém vê não conta
    if t['passo'] < 3:
        i = t['passo']; l = _linha(E, _gn(E, k, V.TRAICAO[t['k']][0][i]).format(n=_nm(E, k)) + (_amigo_avisa(E, eu, k) if i else ''), dict(q='trai', pid=k, k=t['k'], i=i))
        if not l: return False      # a fila está cheia: amanhã
        _ap(E, l + [_poe('alma/trai', dict(t, passo=i + 1, prox=prox))], '(segredo do Mestre) o sinal', tipo='mestre'); return False
    if len(t['vistos']) < V.TRAI_VISTOS or not _semana(E): return False      # os sinais que a MESA ainda não mostrou não contam: espera que ela os mostre
    return _ato(E, eu, t)


def _longe(E, t, d):
    """anota desde quando os dois não se veem (None: estão juntos)"""
    if t.get('longe') == d: return t
    t = {a: b for a, b in dict(t, longe=d).items() if a != 'longe' or b}; _ap(E, [_poe('alma/trai', t)], '(segredo do Mestre) perto ou longe', tipo='mestre'); return t


def _ato(E, eu, t):
    """a traição: leva no máximo UMA coisa (a prata, a fama, um passo de frente, uma peça guardada); nunca mata, nunca tira da mão"""
    import gente, noticias, fio, frentes, tabelas_lacos as TL
    k = t['quem']; m = t['k']; p = _p(E, eu); n = _nm(E, k); lid = _p(E, k)['lugar']; ef = []; levou = 0; dep = _hoje(E) + _r(E, 'depois', k).randint(*V.TRAI_DEPOIS); a, _ = _afeto(E, k); laco = (p.get('lacos') or {}).get(k); passo = None
    if m in ('preco_melhor', 'preso_na_divida'):
        q, preco = gente.ganancia(E, k); levou = int(min(p.get('moedas', 0) * TL.TRAI_LEVA, (preco if q == 'prata' else 10) * 3))
        if levou > 0: ef += [['pessoa', eu, 'moedas', 'soma', -levou], ['pessoa', k, 'moedas', 'soma', levou]]
        elif m == 'preso_na_divida' and (L := [i for i, it in sorted(E['itens']['itens'].items()) if it.get('dono') == eu and not it.get('uso') and it.get('tipo') in ('arma', 'armadura', 'escudo')]): ef.append(['item', L[0], 'dono', 'poe', k])
    elif m in ('tem_um_dos_meus', 'do_outro_lado'):
        F = fio.de(E, eu); f = frentes.todas(E).get(F['frente']) or {} if F else {}
        if f and not f.get('fim') and f['passo'] < 5: passo = F['frente']
        elif (p.get('fama') or 0) > 0: ef.append(['pessoa', eu, 'fama', 'soma', -min(2, p['fama'])])
    else:
        if (p.get('fama') or 0) > 0: ef.append(['pessoa', eu, 'fama', 'soma', -min(2, p['fama'])])
        if m != 'sem_meu_nome' and (g := _guarda(E, lid, (k,))): ef += gente.lembra(E, g, eu, f'{n} contou o que ele anda fazendo', -2)
    v = vinc(E, k); v['x'] = dict(v['x'], traiu=dict(k=m, dep=dep, levou=levou), obras=0)
    if v['t'] in ('mestre', 'tregua'): v['t'] = None
    if m == 'sem_meu_nome' and not rival_de(E): v.update(t='rival', g=0); v['x']['ato'] = _hoje(E)
    ef += _grava(E, k, v) + [['pessoa', k, f'afeto.{eu}', 'soma', dict(a=-a // 2 if m != 'preco_melhor' else -a, r=0)]]
    if laco in TL.COMPANHEIRO or m == 'preco_melhor':
        z = 'inimigo' if m == 'preco_melhor' else None; ef += [['pessoa', eu, f'lacos.{k}', 'poe', z], ['pessoa', k, f'lacos.{eu}', 'poe', z]]
    ef += noticias.nova(E, lid, f'{n} traiu {p["nome"]}: {V.TRAICAO[m][2]}' + (f' ({levou} de prata)' if levou else ''), 2, ('laço', 'traição'), ja=ef)
    _ap(E, ef + _sem_sinais(E) + [_poe('alma/trai', None), _poe('alma/trai_fim', _hoje(E)), _poe('alma/trai_feitas', (_oc(E).get('alma/trai_feitas') or []) + [dict(quem=k, k=m, dia=_hoje(E), vistos=len(t['vistos']))])] + _semana_ef(E), f'{n} trai {p["nome"]}', quem=(eu, k), onde=lid)
    if passo: frentes.passo(E, passo, 'alguém de dentro')
    return True


def _amigo_avisa(E, eu, k):
    """o amigo do peito que está no lugar também viu o segundo sinal, e diz"""
    a = next((x for x in _moradores(E, _onde(E, eu)) if x != k and _junto(E, x, eu) and _degrau(E, x) == 'amigo do peito' and not vinc(E, x)['farpas']), None); return f'; {_nm(E, a)} também viu, e olhou para você' if a else ''


def _depois(E, eu):
    """de 14 a 56 dias depois do ato, o motivo chega, e a caixa pergunta o que se faz com ele"""
    for pid in _com(E):
        v = vinc(E, pid); x = v['x'].get('traiu')
        if not x or _hoje(E) < x['dep'] or x.get('veio'): continue
        n = _nm(E, pid); mais = []
        if x['k'] == 'preso_na_divida' and x.get('levou') and (m := min(x['levou'] // 2, _p(E, pid).get('moedas', 0))) > 0: mais = [['pessoa', pid, 'moedas', 'soma', -m], ['pessoa', eu, 'moedas', 'soma', m]]
        v['x'] = dict(v['x'], traiu=dict(x, veio=_hoje(E)))
        if _caixa(E, pid, 'depois', f"nada. {_gn(E, pid, V.TRAICAO[x['k']][3]).format(n=n)}. O que você faz com ele", {'a': 'perdoo (vira trégua)', 'b': 'entrego', 'c': 'deixo ir'}, 'c', motivo='o depois', mais=_grava(E, pid, v) + mais): return True
    return False


def l_depois(E, pid, letra, r):
    import gente, regiao
    eu = _eu(E); v = vinc(E, pid); v['x'] = {a: b for a, b in v['x'].items() if a != 'traiu'}; hoje = _hoje(E); n = _nm(E, pid); lid = _p(E, pid)['lugar']
    if letra == 'a': v['t'] = v['t'] or 'tregua'; v['x'].update(ate=hoje + V.TREGUA_DIAS[1], falha=False, porta='poupado', **{}); v['d'] = hoje; ef = _grava(E, pid, v) + gente.lembra(E, pid, eu, 'me perdoou, e eu não teria perdoado', 3) + [['pessoa', a, f'lacos.{b}', 'poe', None] for a, b in ((eu, pid), (pid, eu)) if (_p(E, a).get('lacos') or {}).get(b) == 'inimigo']
    elif letra == 'b': g = _guarda(E, lid, (pid,)); ef = _grava(E, pid, v) + gente.lembra(E, pid, eu, 'me entregou à guarda', -4) + (gente.lembra(E, g, eu, f'entregou {n}, com o nome e o porquê', 1) if g else [])
    else: ps = sorted(z for _, z in regiao.estradas(E, lid, abertas=True)); ef = _grava(E, pid, v) + ([['pessoa', pid, 'lugar', 'poe', _r(E, 'some', pid).choice(ps)]] if ps and (_p(E, pid).get('lacos') or {}).get(eu) != 'cônjuge' else [])
    _ap(E, ef, f'o que se fez com {n}', quem=(eu, pid))


def _abre_saida(E, pid):
    t = _oc(E).get('alma/trai') or {}
    if t.get('quem') == pid and not t.get('aberta'): _ap(E, [_poe('alma/trai', dict(t, aberta=_hoje(E)))], '(segredo do Mestre) a saída se abre', tipo='mestre')


def saida(E, eu, pid, como=''):
    """a saída de uma traição, cumprida em cena (o `cumpre PID saida "como foi"`): o relógio para, e ele não esquece"""
    import gente
    t = _oc(E).get('alma/trai') or {}
    if t.get('quem') != pid: sys.exit(f'{_nm(E, pid)} não precisa de saída nenhuma. Nada mudou.')
    v = vinc(E, pid); v['x'] = dict({a: b for a, b in v['x'].items() if a != 'cruzou'}, obras=0); ef = _grava(E, pid, v) + gente.lembra(E, pid, eu, como or 'tirou-me de onde eu não saía', 3)
    if (_p(E, eu).get('lacos') or {}).get(pid) in ('jurado', 'aprendiz', 'amigo'): ef.append(['pessoa', pid, f'afeto.{eu}', 'pago', _hoje(E)])
    _fecha_trai(E, 'a saída', ef); return f'{_nm(E, pid)} não ia dizer nunca. Agora diz: o que ia fazer, e a quem. E não vai fazer.'


def c_sonda(E, eu, args):
    """`sonda PID pergunta|segue|isca`: um bloco. Perguntar fere um inocente; seguir arrisca quem segue; a isca é uma mentira pequena"""
    import gente
    pos, op = _arruma(args)
    if len(pos) < 2 or pos[1] not in V.JEITOS_SONDA: sys.exit('uso: sonda PESSOA pergunta|segue por=AMIGO|isca')
    pid, j = pos[:2]; q = E['gente'].get(pid) or sys.exit(f'não há a pessoa "{pid}"'); t = _oc(E).get('alma/trai') or {}; ele = t.get('quem') == pid; a, r = _afeto(E, pid); n = q['nome']
    if not _junto(E, pid, eu): sys.exit(f'{n} não está aqui. Nada mudou.')
    if j == 'segue':
        por = op.get('por') or sys.exit('diga quem segue: `por=AMIGO` (criança, aprendiz ou ladino, com um favor a dar). Nada mudou.')
        if _papel_favor(E, por) not in ('olho_de_rua', 'traz_de_volta'): sys.exit(f'{_nm(E, por)} não sabe seguir ninguém. Nada mudou.')
        v = vinc(E, por); dg = _degrau(E, por)
        if dg not in V.CADA or v['farpas'] or v['favor'].get('devo') or _hoje(E) - (v['favor'].get('ult') or -99) < V.CADA.get(dg, 99): sys.exit(f'{_nm(E, por)} não lhe faz esse favor agora. Nada mudou.')
        return _faz_favor(E, eu, por, 'olho_de_rua', {'a': pid, '_pos': []})
    if j == 'isca':
        _gasta(E, eu, 1, [_poe('alma/isca', dict(quem=pid, d=_hoje(E)))], f'{_nm(E, eu)} conta uma coisa a {n}', quem=(pid,)); return f'Você conta a {n} uma coisa que não é verdade, e fica um pouco parecido com quem procura. Se em {V.ISCA_DIAS} dias ela voltar por outra boca, é ele.'
    if a - r < V.SONDA_LEAL and not {'ganhou', 'perdeu'} & set(pos): sys.exit(f'{n} não lhe conta isso por gosto: é um pedido médio (`fala.py conta {pid} medio`, depois `pede`), e a mesma ordem com `ganhou` ou `perdeu`. Nada mudou.')
    if 'perdeu' in pos: _gasta(E, eu, 1, [['pessoa', eu, 'marca.sondou', 'poe', _hoje(E)]], f'{_nm(E, eu)} pergunta a {n}', quem=(pid,)); return f'{n} diz que não é nada, e olha para a porta.'
    if ele:
        _gasta(E, eu, 1, [_poe('alma/trai', dict(t, aberta=_hoje(E)))], f'{_nm(E, eu)} pergunta a {n}', quem=(pid,)); return f"{n} senta. Conta. A saída: {V.TRAICAO[t['k']][1]}. (Feito em cena: `alma.py cumpre {pid} saida \"como foi\"`.)"
    _gasta(E, eu, 1, gente.lembra(E, pid, eu, 'perguntou se eu ia traí-lo', -1), f'{_nm(E, eu)} pergunta a {n}', quem=(pid,)); return f'{n} leva um tempo para entender o que você perguntou. Depois entende.'


def _isca(E, eu):
    x = _oc(E).get('alma/isca')
    if not x or _hoje(E) - x['d'] < 5: return
    t = _oc(E).get('alma/trai') or {}
    if t.get('quem') == x['quem'] and _hoje(E) - x['d'] >= _rf(E, 'isca', x['d']).randint(5, V.ISCA_DIAS):
        l = _linha(E, f"uma coisa que você só contou a {_nm(E, x['quem'])} chegou à taverna antes de você")
        if l: _ap(E, l + [_poe('alma/isca', None), _poe('alma/trai', dict(t, aberta=_hoje(E)))], '(segredo do Mestre) a isca voltou', tipo='mestre')
    elif _hoje(E) - x['d'] > V.ISCA_DIAS: _ap(E, [_poe('alma/isca', None)], '(segredo do Mestre) a isca não voltou', tipo='mestre')


def _sinal_falso(E, eu):
    """a cada 56 dias um inocente mostra UM sinal da lista: nunca dois do mesmo motivo na mesma pessoa, nunca o motivo que corre"""
    o = _oc(E); u = o.get('alma/falso') or {}
    if _hoje(E) - (u.get('d') or o.get('alma/dia0') or _hoje(E)) < V.FALSO_CADA: return
    t = o.get('alma/trai') or {}; C = [k for k in _perto(E, eu) if k != t.get('quem') and _junto(E, k, eu)] or [k for k in _moradores(E, _onde(E, eu)) if k != t.get('quem') and _degrau(E, k) == 'amigo']
    if not C: return
    r = _r(E, 'falso'); pid = r.choice(C); dados = u.get('L') or []; ms = [m for m in V.TRAICAO if m != t.get('k') and [pid, m] not in dados]
    if not ms: return
    m = r.choice(ms); i = r.randrange(3); l = _linha(E, _gn(E, pid, V.TRAICAO[m][0][i]).format(n=_nm(E, pid)), dict(q='falso', pid=pid, k=m, i=i))
    if l: _ap(E, l + [_poe('alma/falso', dict(d=_hoje(E), L=(dados + [[pid, m]])[-12:]))], '(segredo do Mestre) um gesto à toa', tipo='mestre')


def _mundo_trai(E, eu):
    """O MUNDO: uma vez por estação, entre senhor e capitão, ou dentro de uma guilda: dois sinais na rua, e depois o ato, na notícia"""
    import noticias, gente, regiao
    o = _oc(E); t = o.get('alma/trai_mundo') or {}; hoje = _hoje(E)
    if t.get('quem'):
        if hoje < t['prox']: return
        a, c = t['quem'], t['contra']
        if not _vivo(E, a) or not _vivo(E, c) or _p(E, a)['lugar'] != t['lid']: _ap(E, [_poe('alma/trai_mundo', dict(d=t['d']))], '(segredo do Mestre) a traição do mundo não deu em nada', tipo='mestre'); return
        S, ato = V.MUNDO_TRAI[t['m']]; w = dict(n=_nm(E, a), c=_nm(E, c), o=_p(E, a).get('papel') or 'gente de confiança', l=E['lugares'][t['lid']]['nome']); r = _r(E, 'mundo_trai', a)
        if t['passo'] < 2: _ap(E, noticias.nova(E, t['lid'], S[t['passo']].format(**w), 0, ('laço',)) + [_poe('alma/trai_mundo', dict(t, passo=t['passo'] + 1, prox=hoje + r.randint(*V.TRAI_PASSO)))], S[t['passo']].format(**w), tipo='variedade', onde=t['lid']); return
        ps = sorted(z for _, z in regiao.estradas(E, t['lid'], abertas=True)); ef = [['pessoa', a, f'lacos.{c}', 'poe', 'inimigo'], ['pessoa', c, f'lacos.{a}', 'poe', 'inimigo'], ['pessoa', c, 'memoria', 'junta', dict(dia=hoje, de=a, o_que='virou-me as costas', peso=-5)]] + ([['pessoa', a, 'lugar', 'poe', r.choice(ps)]] if ps else [])
        m = min(30, _p(E, c).get('moedas', 0) // 4)
        if m > 0: ef += [['pessoa', c, 'moedas', 'soma', -m], ['pessoa', a, 'moedas', 'soma', m]]
        _ap(E, ef + noticias.nova(E, t['lid'], ato.format(**w), 2, ('laço', 'traição'), ja=ef) + [_poe('alma/trai_mundo', dict(d=hoje))], ato.format(**w), tipo='variedade', onde=t['lid'], quem=(a, c)); return
    if hoje - (t.get('d') or o.get('alma/dia0') or hoje) < 91: return
    C = []
    for lid in regiao.povoados(E):
        L = _moradores(E, lid); s = next((k for k in L if _p(E, k).get('papel') == 'senhor'), None); C += [(k, s, lid) for k in L if s and _p(E, k).get('papel') == 'capitão' and not gente._familia(E, s, k)]
        C += [(k, g, lid) for g in L if _p(E, g).get('papel') == 'mestre de guilda' for k in L if k != g and _p(E, k).get('guilda') and _p(E, k)['guilda'] == _p(E, g).get('guilda') and not gente._familia(E, g, k)]
    r = _r(E, 'mundo_trai')
    if not C: _ap(E, [_poe('alma/trai_mundo', dict(d=hoje))], '(segredo do Mestre) ninguém para trair', tipo='mestre'); return
    a, c, lid = r.choice(C); _ap(E, [_poe('alma/trai_mundo', dict(quem=a, contra=c, lid=lid, m=r.choice(sorted(V.MUNDO_TRAI)), passo=0, prox=hoje + 7, d=hoje))], '(segredo do Mestre) alguém no mundo pensa em trair', tipo='mestre')


# ---------- §5: a semana das almas, o vazamento ----------
def _almas_andam(E, eu):
    """duas almas andam por semana: uma onde o personagem está, uma fora. r: 0 → 1 dá sinal; 1 → 2 paga um preço; 2 → 3 decide"""
    import gente, noticias, caderno
    lid = _onde(E, eu) if eu else None; nv = {}; tem = lambda k: bool((_p(E, k).get('marca') or {}).get('alma')) and (_p(E, k)['marca']['alma'].get('e') or {}).get('q') not in ('feito',)
    livro = ((_p(E, eu).get('marca') or {}).get('caderno') or {}) if eu else {}
    def peso(k):
        l = _p(E, k)['lugar']
        if l not in nv: nv[l] = {x for n in (_alma('novelos', E, l, senao=[]) or []) for x in n['papeis'].values()}
        return (3 if k in nv[l] else 1) * (4 if any(c.startswith(f'gente/{k}@') for c in livro) else 1)
    viv = [k for k, p in sorted(E['gente'].items()) if isinstance(p, dict) and p.get('estado') == 'vivo' and not p.get('jogador') and tem(k)]; r = _r(E, 'almas')
    aqui = [k for k in viv if _p(E, k)['lugar'] == lid]; la = [k for k in viv if _p(E, k)['lugar'] != lid and _p(E, k)['lugar'] in E['lugares']]
    if la: la = r.sample(la, min(30, len(la)))
    for L in (aqui, la):
        if not L: continue
        k = r.choices(L, [peso(x) for x in L])[0]; p = _p(E, k); e = p['marca']['alma'].get('e') or {}; n = e.get('r', 0); l = p['lugar']
        if n == 0: _ap(E, (_alma('passo_ef', E, k, 1, senao=[]) or []) + (_na_rua(E, k) if l == lid else []), '(segredo do Mestre) uma alma anda', tipo='mestre')
        elif n == 1:
            v = min(p.get('moedas', 0), r.randint(*V.ALMA_PRECO)); ef = _alma('passo_ef', E, k, 2, senao=[]) or []; x = next((z for z in _moradores(E, l) if z != k and choque(E, k, z)), None)
            if x and r.random() < 0.5: ef.append(['pessoa', x, 'memoria', 'junta', dict(dia=_hoje(E), de=k, o_que='passou por cima de mim para chegar aonde quer', peso=-2)])
            elif v > 0: ef += [['pessoa', k, 'moedas', 'soma', -v], ['estoque', l, 'prata', 'soma', v]]
            _ap(E, ef, '(segredo do Mestre) uma alma paga o preço', tipo='mestre')
        else:
            z = r.random(); ef = []
            if z < V.ALMA_DECIDE[0]:
                ef = _alma('cumpre_ef', E, k, senao=[]) or []
                try: _ap(E, ef, f'(segredo do Mestre) {p["nome"]} consegue o que queria', tipo='mestre')
                except SystemExit: ef = []
            elif z < sum(V.ALMA_DECIDE):
                d = _de(E, k).get('quer'); vira = (getattr(__import__('tabelas_alma'), 'DESEJOS', {}).get(_k(d)) or {}).get('vira')
                ef = (_alma('desejo_ef', E, k, vira, None, senao=[]) or []) if vira else []
                try: _ap(E, ef, f'(segredo do Mestre) {p["nome"]} perde o que queria', tipo='mestre')
                except SystemExit: ef = []
            if not ef: _ap(E, _alma('passo_ef', E, k, 1, senao=[]) or [], '(segredo do Mestre) uma alma recua', tipo='mestre')


def _na_rua(E, k):
    u = _oc(E).get('alma/ruas') or []; l = _linha(E, _rua(E, k)) if k not in u else []; return l + [_poe('alma/ruas', (u + [k])[-12:])] if l else []      # o gesto de alguém não volta enquanto não passarem outros doze


def _rua(E, k):
    """o que se vê na rua de quem começou a andar: um gesto, sem comentário"""
    g = _alma('sinal_t', E, k, senao=None); n = _nm(E, k); return g.format(n=n) if g and '{n}' in g else f'{n} {g}' if g else f'{n} anda com pressa, e não diz para onde'


def _vaza(E):
    """O RITMO: de 61 a 85 dias entre um e outro (assim, em 364 dias quaisquer, saem de 4 a 6), UM segredo de peso 2 ou mais, que alguém sabe ou desconfia, sai sozinho; o que o personagem prometeu calar, não.
    No dia em que não há o que sair, espera o seguinte"""
    hoje = _hoje(E); prox = _oc(E).get('alma/vaza_prox') or (_oc(E).get('alma/dia0') or hoje) + _rf(E, 'vaza_ini').randint(*V.VAZA[0])
    if hoje < prox: return
    r = _r(E, 'vaza')
    o = _oc(E); C = []
    for k, p in sorted(E['gente'].items()):
        if not isinstance(p, dict) or p.get('estado') != 'vivo' or p.get('jogador') or not (p.get('marca') or {}).get('alma') or (p['marca']['alma'].get('e') or {}).get('s'): continue
        s = p['marca']['alma'].get('s') or [None]
        if s[0] and (_alma('peso_de', E, k, s[0], senao=0) or 0) >= V.VAZA[1] and _alma('_sabem', p, senao=()) and (o.get(f'alma/cala/{k}') or {'pago': True}).get('pago'): C.append(k)
    r.shuffle(C)
    for k in C[:4]:
        try:
            ef = _alma('sai_ef', E, k, None, senao=[]) or []
            if ef: _ap(E, ef + [_poe('alma/vazou', (o.get('alma/vazou') or 0) + 1), _poe('alma/vaza_prox', hoje + r.randint(*V.VAZA[0]))], f'(segredo do Mestre) o que {_nm(E, k)} escondia saiu sozinho', tipo='mestre'); return
        except SystemExit: continue


def _presenca(E, eu):
    """por semana: quem viu o personagem; e quem não o vê há 56 dias (amigo do peito, cônjuge, mestre)"""
    import gente
    hoje = _hoje(E); c = gente.conjuge(E, eu); ef = []; faz = []
    for pid in sorted(set(_com(E)) | {k for k, p in E['gente'].items() if isinstance(p, dict) and p.get('estado') == 'vivo' and not p.get('jogador') and (p.get('afeto') or {}).get(eu, {}).get('a', 0) >= 70} | ({c} if c else set())):
        v = vinc(E, pid, ef); vis = v['x'].get('visto'); conta = v['t'] in ('mestre', 'irmao') or pid == c or _degrau(E, pid) == 'amigo do peito'
        if not conta: continue
        if vis is None or _junto(E, pid, eu): v['x'] = dict(v['x'], visto=hoje); ef += _grava(E, pid, v, ef)
        elif hoje - vis >= 56 and not _farpa(v, 'ausente') and not _p(E, pid).get('jogador'): faz.append(pid)
    _ap(E, ef, '(segredo do Mestre) quem o viu', tipo='mestre')
    for pid in faz[:1]:
        e = farpa_ef(E, pid, 'ausente', 3); w = next((f for f in e if f[2:4] == ['marca.vinculo', 'poe']), None)
        if w: w[4]['x'] = dict(w[4].get('x') or {}, visto=hoje)
        _ap(E, e, f'{_nm(E, pid)} já não olha a estrada', tipo='variedade', quem=(pid,))


def _afazeres(E, eu):
    """a loja que ninguém buscou, a carta que venceu, o rancor de quem feriu e o limite que o amigo do peito avisa"""
    import gente
    hoje = _hoje(E)
    for pid in _com(E):
        v = vinc(E, pid); x = v['x'].get('loja')
        if x and hoje > x['ate']: v['x'] = {a: b for a, b in v['x'].items() if a != 'loja'}; n = min(x['n'], (_p(E, pid).get('carga') or {}).get(x['bem'], 0)); _ap(E, _grava(E, pid, v) + ([['pessoa', pid, f"carga.{x['bem']}", 'soma', -n], ['estoque', x['lid'], x['bem'], 'soma', n]] if n else []) + gente.lembra(E, pid, eu, 'guardei, e não veio buscar', -1), f"{_nm(E, pid)} devolve à prateleira o que separou", quem=(pid,))
    if (c := _oc(E).get('alma/copia')) and rival_de(E) != c['de']: _ap(E, _tira_copia(E), '(segredo do Mestre) a cópia saiu da praça', tipo='mestre')
    if (c := _oc(E).get('alma/carta')) and hoje > c['ate']: _ap(E, [_poe('alma/carta', None)], '(segredo do Mestre) a carta venceu', tipo='mestre')


# ---------- a virada ----------
def virada(E):
    """uma vez por dia. Os atos que tocam o personagem saem nesta ordem, um por semana: traição, troco (e a gratidão que vem), farpa, prova do amor, rival, mestre"""
    if not G.vale(E): return
    eu = _eu(E); hoje = _hoje(E); sem = (hoje - 1) % 7 == 0
    if 'alma/dia0' not in _oc(E): _ap(E, [_poe('alma/dia0', hoje)], '(segredo do Mestre) os laços começam a contar', tipo='mestre')
    if eu:
        _fila_anda(E); _letras(E); _ap(E, _colhe(E, eu, hoje - 1), '(segredo do Mestre) o que o dia deixou entre as pessoas', tipo='mestre'); _pendencias(E, eu); _promessas(E, eu); _afazeres(E, eu); _isca(E, eu); _tregua_anda(E, eu)
        if sem: _presenca(E, eu); _casa_paga(E, eu); _rival_cresce(E, eu); _amor_mudo(E, eu); _trai_comeca(E, eu)
        if _semana(E): _trai_anda(E, eu) or _depois(E, eu) or _troco_vem(E, eu) or _farpas_andam(E, eu) or _prova(E, eu) or _rival_anda(E, eu) or _mestre_anda(E, eu)
        elif _oc(E).get('alma/trai'): _trai_anda(E, eu)      # o sinal não espera a semana (o ato, sim)
        if (hoje - 1) % 7 == 3: _sinal_falso(E, eu)
        if (hoje - 1) % 7 == 1: _irmao_pede(E, eu)
        if hoje % 28 == 11: _favor_sem_pedir(E, eu)
    if sem: _almas_andam(E, eu)
    _vaza(E)
    if hoje % 28 == 19: _casais(E, eu)
    _mundo_trai(E, eu)


def _trai_comeca(E, eu):
    """quem está perto e tem motivo: 4 em 100 por semana de começar (o companheiro mal pago passa pelo gente._trai)"""
    for k in _perto(E, eu):
        if not _pode_abrir(E, eu, k): continue
        ms = _motivos(E, eu, k)
        if ms and _r(E, 'motivo', k).random() < V.TRAI_SEMANA: _abre_trai(E, eu, k, ms[0]); return


# ---------- a tela ----------
def mesa(E):
    if not G.vale(E): return []
    t = ' '.join(_dita(x) for x in _cabem(E)); return [t] if t else []


def entre(E, pid):
    """o que há entre os dois, sem a traição nem o rival"""
    if not G.vale(E) or not _eu(E) or pid not in E['gente']: return []
    v = vinc(E, pid); n = _nm(E, pid); L = []; k = _papel_favor(E, pid); dg = _degrau(E, pid)
    if v['t'] in ('irmao', 'mestre', 'tregua'): L.append({'irmao': f'{n} é seu irmão de escolha: numa luta, uma vez, salva você da queda (e você, a ele)', 'mestre': f"{n} é seu mestre: você está {V.DEGRAUS[v['g']]}", 'tregua': f"há trégua com {n}, até o Dia {v['x'].get('ate')}"}[v['t']])
    for f in v['farpas']:
        L.append(f"\"{V.FARPAS[f['k']][1]}\" ({_ela(E, pid, V.FARPAS[f['k']][0])})" + ('; não ouve mais: só uma trégua' if f['erros'] >= V.ERROS else f": três jeitos de acertar (`alma.py repara {pid}`), " + (_quer(E, pid, f['k']) if f['k'] in v['sei'] else _ela(E, pid, 'e o que ela quer: ?'))))
    if v['grato']: L.append(f"{n} lhe deve ({v['grato']['o_que']}): cobrar, perdoar ou deixar que pague")
    if v['favor'].get('devo'): L.append(f'você deve um troco a {n}: ainda não disse qual')
    if k: L.append(f"o favor de {n}: " + (_gn(E, pid, f'{V.FAVORES[k][0]} (o risco dele: {V.FAVORES[k][2]})') if dg in V.CADA or v['grato'] else '?'))
    if v['x'].get('loja'): L.append(f"{n} guarda {v['x']['loja']['n']} de {v['x']['loja']['bem']} até o Dia {v['x']['loja']['ate']}")
    return L


def ver(E, pid):
    """só o Mestre: o vínculo e o que corre, em até duas linhas"""
    if not G.vale(E) or not _eu(E): return []
    v = vinc(E, pid); t = _oc(E).get('alma/trai') or {}; L = []; p = []
    if v['farpas']: p.append('farpas ' + ', '.join(f"{f['k']} {f['p']}" + (' (não ouve)' if f['erros'] >= V.ERROS else '') for f in v['farpas']) + '; o certo: ' + ' / '.join((V.FARPAS[f['k']][2][0] or ('só a trégua',))[0] for f in v['farpas']))
    if v['t']: p.append(f"{v['t']} (g {v['g']}, marca {v['marca3']})" + (', vai falhar' if v['x'].get('falha') else ''))
    if v['grato']: p.append(f"grato {v['grato']['n']}")
    if v['x'].get('ama'): p.append('ama calado')
    if p: L.append('LAÇOS: ' + ' · '.join(p))
    if t.get('quem') == pid: L.append(f"TRAIÇÃO: {t['k']}, passo {t['passo']}, {_vistos(E, t)} sinais vistos, o próximo no Dia {t['prox']}; a saída: {V.TRAICAO[t['k']][1]}" + (f"; quem manda: {_nm(E, t['mandante'])}" if t.get('mandante') else ''))
    return L


def na_conta(E, pid, ouvinte, degrau='', jeito=''):
    """o que os laços põem na conta de um pedido do personagem (a alma soma com o dela, e corta)"""
    if not G.vale(E) or pid != _eu(E) or not ouvinte: return []
    v = vinc(E, ouvinte); L = []; fs = [f for f in v['farpas'] if not f.get('calada')]
    if fs: L.append((V.PEDIDO_FARPA, 'há uma farpa entre vocês'))
    if any(f['k'] == 'mentira' and f.get('venceu') for f in fs): L.append((V.PEDIDO_MENTIRA, 'confere o que você diz'))
    b = next((k for k in irmaos(E) if k != ouvinte and 'inimigo' in ((_p(E, ouvinte).get('lacos') or {}).get(k), (_p(E, k).get('lacos') or {}).get(ouvinte)) or k != ouvinte and __import__('gente').afeto(E, ouvinte, k)[1] >= 30), None)
    if b: L.append((V.PEDIDO_IRMAO, f'as brigas de {_nm(E, b)} são suas'))
    c = _oc(E).get('alma/carta')
    if c and c['de'] != ouvinte and _hoje(E) <= c['ate'] and __import__('gente').opiniao(E, ouvinte, c['de'])[0] >= 0: L.append((V.CARTA[0], f"a carta de {_nm(E, c['de'])}"))
    return L


def falou(E, pid, ouvinte, ok, jeito=''):
    """depois do pedido: a carta gasta-se; quem evita o personagem por vergonha volta, se ele pede; e, se ofendeu com a carta na mão, a vergonha é de quem a escreveu"""
    if not G.vale(E) or pid != _eu(E) or not ouvinte: return []
    c = _oc(E).get('alma/carta'); L = []; ef = []
    if c and any(t.startswith('a carta de') for _, t in na_conta(E, pid, ouvinte)):
        ef = [_poe('alma/carta', None)]; L.append(f"A carta de {_nm(E, c['de'])} foi lida.")
        if not ok and ((_p(E, pid).get('marca') or {}).get('surdo') or {}).get(ouvinte) == _hoje(E): ef += farpa_ef(E, c['de'], 'vergonha', 3); L.append(f"{_nm(E, c['de'])} vai saber como você usou o nome dele.")
    v = vinc(E, ouvinte, ef)
    if v['x'].get('evita'): v['x'] = {a: b for a, b in v['x'].items() if a != 'evita'}; ef += _grava(E, ouvinte, v, ef) + [['pessoa', ouvinte, f'afeto.{pid}', 'soma', dict(a=10, r=0)]]; L.append(f'{_nm(E, ouvinte)} andava evitando você. Precisava que você pedisse alguma coisa.')
    _ap(E, ef, 'o que o pedido deixou', tipo='laco', quem=(pid, ouvinte)); return L


# ---------- a entrada ----------
def efeitos_entrada(E):
    """as memórias de −3 ou pior viram farpas; a vida devida vira gratidão. Sem prata, sem gente nova, sem tocar na ficha do personagem"""
    eu = _eu(E); L = [('mestre', [_poe('alma/dia0', _hoje(E))], '(segredo do Mestre) os laços começam a contar', None)]
    if eu and (ef := _colhe(E, eu, None, entrada=True)): L.append(('mestre', ef, '(segredo do Mestre) o que já havia entre as pessoas', None))
    return L


# ---------- a morte e a herança (alma.py pendura; isto é a parte dos laços) ----------
def morto(E, pid):
    """o que o amigo do peito deixa quando morre: um pedido inacabado, a peça que era da mão do personagem, ou a dívida, com o credor à porta"""
    import gente
    eu = _eu(E)
    if not G.vale(E) or not eu or pid == eu or pid not in E['gente']: return []
    volta = _do_feno(E, eu, pid); return volta + _deixa(E, eu, pid)


def _do_feno(E, eu, pid):
    """morreu quem guardava uma peça do personagem (o `palheiro`): se ele está ali, a peça é dele outra vez; se não, a MESA diz onde ela ficou"""
    L = _oc(E).get('alma/pend') or []; meus = [x for x in L if x['k'] == 'palheiro' and x['pid'] == pid]; out = []; n = _nm(E, pid)
    if not meus: return out
    ef = [_poe('alma/pend', [x for x in L if x not in meus] or None)]; longe = []
    for x in meus:
        it = E['itens']['itens'].get(x['item']) or {}
        if not it or it.get('corpo') != pid and it.get('dono') != pid: continue
        if it.get('dono') == pid or it.get('onde') == _onde(E, eu): ef += [['item', x['item'], 'dono', 'poe', eu], ['item', x['item'], 'historia', 'junta', f'Dia {_hoje(E)}: voltou a {_nm(E, eu)}, de onde {n} a escondia']] + ([['item', x['item'], 'solto', 'poe', None]] if it.get('solto') else []); out.append(f"{n} escondia {it['nome']} para você: você sabia onde, e foi buscar.")
        else: longe.append(f"{it['nome']}, que {n} escondia para você, ficou com o corpo, {__import__('estado').em(E, it['onde'])}")
    _ap(E, ef + (_linha(E, '; '.join(longe)) if longe else []), f'o que {n} escondia', quem=(eu,)); return out + [t[:1].upper() + t[1:] + '.' for t in longe]


def _deixa(E, eu, pid):
    import gente
    v = vinc(E, pid)
    if _degrau(E, pid) != 'amigo do peito' and v['t'] != 'irmao' or v['x'].get('deixou'): return []
    n = _nm(E, pid); L = [i for i, it in sorted(E['itens']['itens'].items()) if it.get('feito_por') == eu and (it.get('dono') == pid or it.get('corpo') == pid)]; ps = [k for k in gente.parentes(E, pid) if k != eu and not _p(E, k).get('jogador')]
    dv = _de(E, pid).get('deve') or {}; C = (['peca'] if L else []) + (['pedido'] if ps else []) + (['divida'] if dv.get('a') in E['gente'] and _vivo(E, dv['a']) and dv['a'] != eu else [])
    if not C: return []
    k = _rf(E, 'deixa', pid).choice(C); v['x'] = dict(v['x'], deixou=k); ef = [['pessoa', pid, 'marca.vinculo', 'poe', dict(de=v['de'], d=v['d'], x=v['x'])]]
    if k == 'peca': it = E['itens']['itens'][L[0]]; _ap(E, ef + [['item', L[0], 'historia', 'junta', f'Dia {_hoje(E)}: voltou a quem a fez, porque {n} tinha pedido'], ['item', L[0], 'dono', 'poe', eu]] + ([['item', L[0], 'solto', 'poe', None]] if it.get('solto') else []), f"{it['nome']} volta a {_nm(E, eu)}", quem=(eu,)); return [f"{n} tinha deixado dito a quem ficava {it['nome']}: a quem a fez."]
    _ap(E, ef, '(segredo do Mestre) o que ficou', tipo='mestre')
    if k == 'pedido': _caixa(E, ps[0], 'deixou', f'que você acabe o que {n} começou', {'a': 'acabo (cansaço)', 'b': 'não posso'}, 'b', prazo=28, motivo='o que ficou por fazer', custos={'a': [['pessoa', eu, 'cansaco', 'soma', 2]]}); return [f'{n} deixou uma coisa por acabar, e {_nm(E, ps[0])} não sabe a quem mais pedir.']
    _caixa(E, dv['a'], 'credor', f'que alguém pague o que {n} devia: 10 de prata', {'a': 'pago', 'b': 'não era minha'}, 'b', prazo=14, motivo='a dívida do morto', custos={'a': [['pessoa', eu, 'moedas', 'soma', -10], ['pessoa', dv['a'], 'moedas', 'soma', 10]]}); return [f"{_nm(E, dv['a'])} esperou o enterro acabar. Só isso."]


def l_deixou(E, pid, letra, r):
    import gente
    eu = _eu(E); t = {('deixou', 'a'): ('acabou o que ele tinha começado', 3), ('deixou', 'b'): ('não pôde', -1), ('credor', 'a'): ('pagou o que não devia', 1), ('credor', 'b'): ('disse que a dívida não era dele', -1)}[r['k'], letra]
    _ap(E, gente.lembra(E, pid, eu, *t), f'o que o morto deixou, com {_nm(E, pid)}', quem=(eu, pid))


def herda_ef(E, morto_, h):
    """o herdeiro recebe as farpas com um ponto a menos, a gratidão e os irmãos de escolha (como amigos do peito)"""
    ef = []
    if not G.vale(E): return ef
    for pid in _oc(E).get('alma/vinc') or []:
        v = (_p(E, pid).get('marca') or {}).get('vinculo')
        if pid == h or not _vivo(E, pid) or not isinstance(v, dict) or v.get('de') != morto_: continue
        fs = [dict(f, p=max(2, f['p'] - 1), erros=0, fechado={}, d=_hoje(E), ult=_hoje(E)) for f in v.get('farpas') or []]; w = dict(de=h, d=_hoje(E), **{a: b for a, b in (('farpas', fs), ('grato', v.get('grato')), ('teve', v.get('teve'))) if b})
        ef.append(['pessoa', pid, 'marca.vinculo', 'poe', w if len(w) > 2 else None]); r = ((_p(E, pid).get('afeto') or {}).get(h) or {}); da = max(0, 70 - r.get('a', 0)) if v.get('t') == 'irmao' else 0; dr = max(0, _piso(dict(farpas=fs)) - r.get('r', 0)) if fs else 0
        if da or dr: ef.append(['pessoa', pid, f'afeto.{h}', 'soma', dict(a=da, r=dr)])
    return ef + ([_poe('alma/trai', None)] if _oc(E).get('alma/trai') else [])


def missao_fim(E, mid, pid, ja=()):
    """a missão de quem esperava, cumprida: a espera acabou"""
    if not G.vale(E) or pid != _eu(E): return []
    de = ((E['mundo'].get('missoes') or {}).get(mid) or {}).get('de'); return tira_farpa_ef(E, de, 'esperou', ja) if _vivo(E, de) else []


# ---------- a luta ----------
def _da_gente(f): return {x for x in (f.get('id'), f.get('nome')) if x}


@G.em('ficha.gente')
def _ficha_irmao(E, p, F):
    """quem este lutador protege com o corpo: o personagem e o irmão de escolha, um ao outro; no mundo, o jurado ao seu senhor, e o guarda ao capitão do lugar"""
    import estado
    pid = F.get('id') or next((k for k, q in E['gente'].items() if q is p), None); eu = _eu(E); L = []
    if pid == eu: L = irmaos(E)
    elif pid and irmao(E, pid): L = [eu]
    elif pid:
        L = [k for k, t in sorted((p.get('lacos') or {}).items()) if t == 'jurado' and k != eu and _vivo(E, k) and _p(E, k).get('papel') in ('senhor', 'nobre', 'capitão', 'mestre de guilda')]
        if p.get('papel') == 'guarda':
            g = _guarda_costas(E, p.get('lugar')); L += [g[1]] if g and g[0] == pid else []
    if L: F['irmao'] = L
    if pid and pid != eu and (f := _farpa(vinc(E, pid), 'largou')) and f.get('venceu'): F['deixado'] = eu


def _guarda_costas(E, lid):
    """(o guarda, o capitão): em cada lugar com capitão, um guarda anda a um passo dele (o primeiro da lista)"""
    L = _moradores(E, lid); c = next((k for k in L if _p(E, k).get('papel') == 'capitão'), None); g = next((k for k in L if _p(E, k).get('papel') == 'guarda'), None); return (g, c) if c and g else None


@G.em('luta.dano', ordem=95)
def _nota_golpe(dano, S, a, e, w):
    """só o golpe de arma conta (o fogo de um sopro, não); feitiço, veneno e sangria não passam por aqui"""
    if any(f.get('irmao') for f in S['L'] if f['lado'] == e['lado'] and f is not e): S['alma_golpe'] = None if w.get('golpe') == 'sopro' or w.get('area') else [a['nome'], e['nome']]      # sem irmão nenhum na luta, nada se escreve nela


def _na_frente(S, e):
    import luta
    quem = _da_gente(e); usou = S.get('alma_irmao') or []
    for f in luta.de_pe(S, e['lado']):
        if f is not e and quem & set(f.get('irmao') or ()) and f['nome'] not in usou and not f.get('preso') and not f.get('chao') and not luta._agarrado(S, f) and not (f.get('est') or {}).get('preso') and not f.get('atordoado') and luta.dist(f, e) <= V.FRENTE_CASAS: return f
    return None


@G.em('luta.cai')
def _entra_na_frente(S, e, dano):
    """o irmão de pé, solto e a até 2 casas leva o golpe de arma que derrubaria o outro: uma vez por luta"""
    import luta
    g = S.get('alma_golpe')
    if not g or g[1] != e['nome'] or not dano: return None
    f = _na_frente(S, e)
    if not f: return None
    S['alma_golpe'] = None; S['alma_irmao'] = (S.get('alma_irmao') or []) + [f['nome']]; S['alma_salvou'] = (S.get('alma_salvou') or []) + [[f['nome'], e['nome']]]
    e['pv'] = 1; f['pv'] -= dano; f['agressor'] = g[0]; luta.diz(S, f"    {f['nome']} ENTRA NA FRENTE: o golpe era de {e['nome']}, e quem o leva é {f['nome']} ({max(f['pv'], 0)}/{f['pvmax']})")
    if f['pv'] <= 0: luta._cai(S, f, dano)
    return True


@G.em('luta.golpeou')
def _apaga_acerto(S, a, e, w, dano, parte): S.pop('alma_golpe', None)
@G.em('luta.errou')
def _apaga_erro(S, a, e, w): S.pop('alma_golpe', None)


@G.em('luta.fixo')
def _largado(S, f, qual, w=None, alvo=None):
    """quem já foi largado por ele, e nunca ouviu dele uma palavra, luta com medo ao lado dele"""
    if qual != 'coragem' or not f.get('deixado'): return 0
    return V.LARGOU_MEDO if any(o.get('id') == f['deixado'] and o['lado'] == f['lado'] and o is not f for o in S['L']) else 0


@G.em('luta.volta')
def _da_luta(E, S, f, pid, ja):
    """da luta para os laços: quem foi deixado caído; quem se salvou por outro; os seus de quem morreu; quem foi poupado"""
    import gente
    eu = _eu(E); ef = []
    if not eu: return ef
    todos = lambda: list(ja) + ef; F = {o['nome']: o for o in S['L']}; ele = next((o for o in S['L'] if o.get('id') == eu), None); poup = [x[1] for x in S.get('poupou') or [] if isinstance(x, (list, tuple)) and len(x) == 2 and (x[0] in (eu, _nm(E, eu)))]
    if pid == eu:
        if f['estado'] == 'fugiu':
            for o in S['L']:
                if o.get('id') in E['gente'] and o['lado'] == f['lado'] and o is not f and o['estado'] == 'caido': ef += farpa_ef(E, o['id'], 'largou', 4, ja=todos())
        return ef
    if not ele: return ef
    if f['estado'] == 'morto':
        if f.get('agressor') == ele['nome'] and f['lado'] != ele['lado']:
            for k in [x for x in gente.parentes(E, pid) if x != eu and not _p(E, x).get('jogador')][:4]:
                if not any(z[:2] == ['pessoa', k] and z[2:4] == ['memoria', 'junta'] and f"matou {f['nome']}" in z[4].get('o_que', '') for z in todos() if len(z) > 4): ef += farpa_ef(E, k, 'sangue', 5, quem=pid, ja=todos())
        return ef
    for quem, salvo in S.get('alma_salvou') or []:
        if salvo == f['nome'] and quem == ele['nome']: ef += gente.lembra(E, pid, eu, 'entrou na minha frente: devo-lhe a vida', 5) + grato_ef(E, pid, 3, 'entrou na minha frente: devo-lhe a vida', ja=todos())
        if quem == f['nome'] and salvo == ele['nome']: v = vinc(E, pid, todos()); v['x'] = dict(v['x'], salvou=_hoje(E)); ef += _grava(E, pid, v, todos())
    if f['lado'] != ele['lado']:
        if f['nome'] in poup or pid in poup: ef += porta_ef(E, pid, 'poupado', ja=todos())
        if f['estado'] in ('caido', 'rendido', 'fugiu') and (_p(E, pid).get('afeto') or {}).get(eu, {}).get('r', 0) >= 30: v = vinc(E, pid, todos()); v['x'] = dict(v['x'], perdeu=(v['x'].get('perdeu') or 0) + 1); ef += _grava(E, pid, v, todos())
    return ef


@G.em('vencido')
def _poupou(E, quem, nome, que, lid):
    if que != 'poupou' or quem != _eu(E): return
    k = next((k for k, p in sorted(E['gente'].items()) if isinstance(p, dict) and p.get('estado') == 'vivo' and not p.get('jogador') and nome in (k, p.get('nome'))), None)
    if k: _ap(E, porta_ef(E, k, 'poupado'), '(segredo do Mestre) quem foi poupado não esquece', tipo='mestre', quem=(k,))


@G.em('peca.feito')
def _arma_que_matou(E, iid, que, onde):
    """a peça da mão do personagem fez um feito: conta para quem trabalha com ele e nunca foi citado; e, se matou gente com nome, a peça guarda quem"""
    import gente
    eu = _eu(E); it = E['itens']['itens'].get(iid) or {}; ef = []
    if not eu or it.get('feito_por') != eu: return
    h = [p for p in E['gente'].values() if isinstance(p, dict) and p.get('estado') == 'morto' and (p.get('morte') or {}).get('dia') in (_hoje(E), _hoje(E) - 1) and (p.get('morte') or {}).get('onde') == onde and any(m.get('de') == eu and m['o_que'].endswith(f"matei {p['nome']}") for m in _p(E, it.get('dono')).get('memoria') or [])]
    if h: ef.append(_poe(f'alma/arma/{iid}', sorted(set(_oc(E).get(f'alma/arma/{iid}') or []) | {p['nome'] for p in h})))
    for k in gente.companheiros(E, eu):
        if _p(E, k)['lugar'] == _p(E, eu)['lugar']: v = vinc(E, k, ef); v['x'] = dict(v['x'], obras=(v['x'].get('obras') or 0) + 1); ef += _grava(E, k, v, ef)
    _ap(E, ef, '(segredo do Mestre) de quem era a mão ao lado', tipo='mestre')


# ---------- os comandos (a CLI é de alma.py: `comando` devolve o texto, ou None se a palavra não é daqui) ----------
COMANDOS = {'repara': (c_repara, 'repara PESSOA [1|2|3] [k=FARPA] [peca=ITEM] [feito]'), 'descobre': (c_mostra, 'descobre PESSOA [de=QUEM] [k=FARPA] [ganhou]'), 'favor': (c_favor, 'favor PESSOA [o que o favor pede]'),
            'cobra': (c_cobra, 'cobra PESSOA [o que o favor pede]'), 'perdoa': (c_perdoa, 'perdoa PESSOA'), 'irmao': (c_irmao, 'irmao PESSOA ["o feito"]'), 'mestre': (c_mestre, 'mestre PESSOA [ganhou|paga|mao|nega] [peca=ITEM] [feito]'),
            'tregua': (c_tregua, 'tregua PESSOA [dias=7 a 28] [sim]'), 'sonda': (c_sonda, 'sonda PESSOA pergunta|segue|isca [por=AMIGO] [ganhou|perdeu]'), 'ama': (c_ama, 'ama PESSOA sim|nao'), 'posta': (c_posta, 'posta sinal|farpa PESSOA|pedido ID')}
LETRAS = {'irmao': l_irmao, 'desafio': l_desafio, 'sangue': l_sangue, 'troco': l_troco, 'paga': l_paga, 'vela': l_vela, 'prova': l_prova, 'ciume': l_ciume, 'passou': l_passou, 'lugar': l_lugar, 'rival': l_rival, 'tregua': l_tregua, 'depois': l_depois,
          'deixou': l_deixou, 'credor': l_deixou}


def comando(E, eu, a):
    """a = ['repara', 'PID', ...]: o texto, ou None"""
    if not a or a[0] not in COMANDOS: return None
    if not G.vale(E): sys.exit('os laços que duram ainda não entraram neste mundo')
    if not eu or not _vivo(E, eu): sys.exit('não há personagem vivo')
    for x in a[1:2]:
        if x not in E['gente'] and a[0] not in ('posta',): sys.exit(f'não há a pessoa "{x}" (o id é o nome sem acento: `gente.py quem`)')
    t = COMANDOS[a[0]][0](E, eu, list(a[1:])); q = _p(E, a[1] if len(a) > 1 else mestre_de(E) if a[0] == 'mestre' else None); return _alma('_g', q, t, senao=t) if q and a[0] not in ('repara', 'descobre') else t      # de uma mulher, "ela"
