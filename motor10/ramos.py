#!/usr/bin/env python3
"""ramos.py — CLASSES: OS LADOS. Quem firma a classe responde como vive: o lado abre um ato, fecha outro, traz um dever e um inimigo.
`python3 ramos.py COMANDO`. Só o seu lado usa os comandos dele; `ver` mostra o que ele faz.

GERAL: ver [PESSOA] · escolhe LADO [sim] · plena remate|solto · dever · cumpre · trai · dada veste|nega · licao PESSOA · lei insiste · sinal
OFÍCIO: agua colhe|OBRA · retempera IID · fogo ver|OBRA ESSÊNCIA|come|fica|da|acende · risca OBRA EFEITO · ferro IID para PESSOA
        condicao IID K · raspa IID defeito|encanto|condicao · neve TIPO CAT · calor IID para IID · deixa · remendo OBRA IID
        molde solta|refaz|quebra|diz|outra · prova MATÉRIA · sela [PEÇA] · soltar PEÇA
GENTE:  fila [A,B] · arraial · guarda PESSOA · batida [longe|perto] [NOME=N] · leito PESSOA|solta|passa
        dono PESSOA · entra PESSOA · fianca PESSOA|paga · compra PESSOA PRATA · contrato PESSOA · jura A,B paz|fica · reparte PESSOA
TERRA:  estaca finca|ronda|recolhe|arranca · raiz finca|guarda|pergunta · pouso · rua
FÉ E NOVIDADE: ordem · anuncia PESSOA · some · da · verdade quer|teme|deve|esconde · interdita PESSOA · retrata · asilo · troca PESSOA · novidade solta|leva
Na luta, como sempre: `NOME: fincar pé`, `NOME: desafiar X`, `NOME: na arma de X`, `NOME: medir o ferro de X` (remate do Ferro Partido; 1 ação), `NOME: recolher X`, `NOME: uma só PARTE`, `NOME: repartir X`, `NOME: remendar o ferro de X`."""
# fora da ajuda, por serem só do Mestre: `viu` e `mestre`
import sys, copy, math

import estado
import ganchos as G
import tabelas_ramos as TR
try: import ramos_mundo as RM
except ModuleNotFoundError as e:
    if e.name != 'ramos_mundo': raise
    RM = None

CAT = ('Comum', 'Incomum', 'Rara', 'Épica', 'Lendária', 'Mítica', 'Primordial')


def _rm(nome, *a, vazio=None):
    """a parte 2 da área (o que o mundo faz com o lado): chama, ou devolve `vazio` se ela ainda não está"""
    f = getattr(RM, nome, None) if RM else None
    if f is None: return vazio
    r = f(*a); return vazio if r is None else r


# ================= o miúdo =================
def hoje(E): return E['relogio']['dia']
def vale(E): return G.vale(E)
def oc(E): return (E.get('mundo') or {}).get('oculto') or {}
def le(E, k, d=None): return oc(E).get(k, d)
def poe(k, v): return ['mundo', 'oculto', k, 'poe', copy.deepcopy(v)]
def pm(pid, campo, v): return ['pessoa', pid, f'marca.{campo}', 'poe', copy.deepcopy(v)]
def poe_ramo(pid, m): return pm(pid, 'ramo', m)
def _marca(p): return p.get('marca') if isinstance(p.get('marca'), dict) else {}
def _vivo(E, k): p = E['gente'].get(k) if isinstance(k, str) else None; return isinstance(p, dict) and p.get('estado') == 'vivo'
def _nome(E, k): return E['gente'][k]['nome'] if k in E['gente'] else 'ninguém'


def ap(E, tipo, ef, texto, quem=(), onde=None):
    return estado.aplica(E, tipo, ef, onde=onde or (E['gente'][quem[0]]['lugar'] if quem else None), quem=list(quem), texto=texto)


def ap_s(E, tipo, ef, texto, quem=(), onde=None):
    """só na virada: a recusa do gravador é contada e o dia não morre"""
    if not ef: return None
    try: return ap(E, tipo, ef, texto, quem, onde)
    except SystemExit as x: ap_s.n += 1; ap_s.ultimo = str(x.code); return None
ap_s.n = 0; ap_s.ultimo = ''


def pid_de(E, p):
    if isinstance(p, str): return p
    return next((k for k, v in E['gente'].items() if v is p), None)


def atual(E, pid, ja=()):
    """cópia do marca.ramo, já com o que `ja` (efeitos do mesmo evento) grava"""
    m = copy.deepcopy(_marca(E['gente'][pid]).get('ramo') or {})
    for ef in ja:
        if len(ef) == 5 and ef[0] == 'pessoa' and ef[1] == pid and ef[2] == 'marca.ramo': m = copy.deepcopy(ef[4] or {})
    return m


def lado(p):
    m = _marca(p).get('ramo') or {}
    return m.get('lado') if m.get('lado') in TR.FEITOS and isinstance(p.get('classe'), dict) else None


def _lados(p):
    m = _marca(p).get('ramo') or {}
    return [k for k in (lado(p), m.get('par2')) if k] if isinstance(p.get('classe'), dict) else []


def fecha(E, p, k):
    """o lado k fecha para p? Quem dorme continua proibido; o fundo `solto` não"""
    p = E['gente'][p] if isinstance(p, str) else p
    return k in _lados(p) and (_marca(p).get('ramo') or {}).get('fundo') != 'solto'


def solto(E, p, k):
    """p é do lado k e respondeu `solto` na Plena: o ato menor fica, e nada do que o lado fechava fecha"""
    p = E['gente'][p] if isinstance(p, str) else p
    return k in _lados(p) and not fecha(E, p, k)


def opostas_em_uso(E, pid, k):
    """a peça que faz o lado dormir (essência oposta à dele, em voz ou lei), ou None"""
    import essencias as ES, materiais
    op = ES.T.OPOSTA.get(TR.LADOS[k]['ess'])
    for v in estado.pecas(E, pid).values():
        for it in (v if isinstance(v, list) else [v]):
            if it and any(e == op and n >= 2 for e, n, _ in ES.da_peca(materiais.vista(E, it))): return it
    return None


def dorme_por(E, pid, k):
    """None se o ato do lado age; senão o porquê, em palavras"""
    p = E['gente'][pid]; c = p.get('classe') if isinstance(p.get('classe'), dict) else None
    if not c or c.get('apagada'): return 'a classe está apagada'
    m = _marca(p).get('ramo') or {}
    if m.get('dorme'): return {'falta': 'duas faltas no dever', 'desuso': 'o ofício está parado há muito', 'corpo': 'o corpo não deixa', 'lei': 'aqui é proibido'}.get(m['dorme'], 'o ato dorme')
    it = opostas_em_uso(E, pid, k)
    return f"{it['nome']} tem a essência oposta: enquanto a usar" if it else None


def ativo(E, p, k=None):
    """o lado que AGE agora; com k, True/False (vale para os dois do traidor)"""
    pid = pid_de(E, p)
    if pid is None or not G.vale(E): return False if k else None
    L = _lados(E['gente'][pid])
    if k: return k in L and dorme_por(E, pid, k) is None
    return next((x for x in L if dorme_por(E, pid, x) is None), None)


def remate(E, pid, k=None):
    p = E['gente'][pid]; m = _marca(p).get('ramo') or {}
    return m.get('fundo') == 'remate' and (p.get('classe') or {}).get('degrau') == 2 and (k is None or m.get('lado') == k)


def livre(E, pid):
    p = E['gente'][pid]; m = _marca(p)
    return not estado.luta_aberta(E) and not any(m.get(k) for k in ('viagem', 'caca', 'masmorra'))


def aqui(E, a, b):
    return _vivo(E, a) and _vivo(E, b) and estado.onde(E, a) == estado.onde(E, b)


def alcance(E, eu, n):
    import regiao
    d = regiao.saltos(E, E['gente'][eu]['lugar'], False)
    return [l for l, s in d.items() if s <= n]


def nome_lado(E, eu, pid):
    """'da Porta' ou None, pelo que `eu` SABE"""
    p = E['gente'].get(pid)
    if not p: return None
    pg = (_marca(E['gente'][eu]).get('caderno') or {})
    if f'lado/{pid}' not in pg: return None
    k = lado(p) or (_rm('do_mundo', E, p) or {}).get('lado')
    return TR.LADOS[k]['nome'] if k in TR.FEITOS else None


def aprende(E, eu, k, t):
    import caderno
    return caderno.aprende(E, eu, k, t)


# ================= quem recebe qual pergunta =================
def par_de(E, pid, chave=None):
    """o par da classe viva, ou None (classe sem mãe, ou par que não está ligado)"""
    import classe
    p = E['gente'][pid]; c = p.get('classe') if isinstance(p.get('classe'), dict) else None
    chave = chave or (c and c['chave'])
    if not chave: return None
    par = next((k for k, v in TR.NUCLEO_PAR.items() if chave in v), None)
    if par is None:
        f = classe.ficha_de(E, chave) or {}; maes = list(f.get('maes') or [])
        if not maes: return None
        if 'forja' in maes:
            pre = chave[:2]
            if chave.startswith('C:forja') or (len(maes) == 1 and pre == 'C:'): par = 'rua'
            elif pre in ('U:', 'L:') and len(maes) == 1: par = 'molde'
            elif pre == 'X:' and 'encanto' in maes: par = 'letra'
            elif pre == 'X:' and any(x in maes for x in ('fio', 'haste', 'peso', 'tiro')): par = 'guerra'
            elif pre == 'X:' and 'couro' in maes: par = 'pele'
            else: par = 'tempera'
        elif len(maes) == 1: par = TR.PAR_DE.get(maes[0])
        else: par = next((TR.PAR_DE[x] for x in maes if TR.PAR_DE.get(x) in TR.PARES_FEITOS), None)
    return par if par in TR.PARES_FEITOS else None


def _opcoes_par(par): return [TR.PARES[par][1], TR.PARES[par][2]]


def _diz_lado(E, pid, k):
    """as linhas de um lado na tela: o que abre, o que fecha, o que deve, o que falta"""
    ab, fc, dv, rm = TR.TELA[k]; ok, falta = _rm('fez', E, pid, k, vazio=(True, ''))
    return [f"{TR.LADOS[k]['nome'].upper()} (`ramos.py escolhe {k}`)" + ('' if ok else f" · ainda não o chama; falta: {falta}"),
            f"   abre: {ab}", f"   fecha: {fc}", f"   deve: {dv}", f"   na Plena, o remate: {rm}"]


def _prazo_meia(k):
    """o remate encurta o dever: só onde há relógio"""
    import tabelas_ramos_mundo as T2
    return T2.DEVERES[k]['t'] == 'cada'


def _antes_do_sim(E, eu, k):
    """o que decide, na tela de antes do `sim`: o que pesa em todo lado, e o que é só deste"""
    L = ['Todo lado traz alguém que se põe contra você. Três faltas no dever apagam a classe.']
    if k in ('aguas', 'fogo_so'): L.append(TR.SEGUNDA_VOZ + '.')
    if k == 'aguas': L += ['As águas deste mundo:'] + [f'   {_diz_agua(E, x)}' for x in TR.AGUAS if _agua_ha(E, x)]
    if k == 'fogo_so':
        n = E['gente'][eu].get('carga', {}).get('carvão', 0)
        L.append(f"O fogo nasce {estado.em(E, E['gente'][eu]['lugar'])}. Você tem {n} de carvão: dá para {n} noite{'s' if n != 1 else ''}" + ('; sem carvão, ele apaga na segunda.' if n < 2 else '.'))
    return L


# ================= a classe firma =================
def firmou(E, pid, d, ef, L):
    """(classe._degrau_ef) d = 1: a pergunta do lado; d = 2: a do remate. Acrescenta a `ef` e a `L`, não grava"""
    p = E['gente'][pid]
    if not p.get('jogador') or not G.vale(E): return
    par = par_de(E, pid); m = atual(E, pid, ef)
    if d == 2:
        if m.get('lado') in TR.FEITOS and m.get('fundo') is None:
            L.append(f"★ O seu lado ({TR.LADOS[m['lado']]['nome']}) pede resposta na Plena: o remate, ou a liberdade (`ramos.py ver`).")
        return
    if not par: return
    if m.get('lado') and m.get('classe') == p['classe']['chave']: return
    if m.get('lado') and m.get('par') == par: ef.append(poe_ramo(pid, dict(m, classe=p['classe']['chave']))); return
    a, b = _opcoes_par(par)
    L.append(f"★ {TR.PARES[par][0]} Dois caminhos: {TR.LADOS[a]['nome']} ou {TR.LADOS[b]['nome']} (`ramos.py ver` mostra o que cada um abre, fecha e deve; sem resposta, a classe fica sem lado: nada se escolhe por você).")


def no_nome(E, pid):
    p = E['gente'][pid]; k = lado(p)
    if not k or not G.vale(E): return ''
    m = _marca(p).get('ramo') or {}
    return f" · {TR.LADOS[k]['nome']}" + (', fundo' if m.get('fundo') == 'remate' else ', solto' if m.get('fundo') == 'solto' else '')


def c_escolhe(E, eu, pos, op):
    sim = 'sim' in pos; pos = [x for x in pos if x != 'sim']
    if not pos: sys.exit('uso: ramos.py escolhe LADO. Nada mudou.')
    k = _acha_lado(pos[0]); p = E['gente'][eu]; c = p.get('classe') if isinstance(p.get('classe'), dict) else None
    if not c or c.get('degrau', 0) < 1: sys.exit('o lado só se escolhe com a classe Firmada. Nada mudou.')
    if c.get('apagada'): sys.exit('a classe está apagada: acenda-a antes. Nada mudou.')
    m = atual(E, eu)
    if m.get('lado') and m.get('classe') == c['chave']: sys.exit(f"você já é {TR.LADOS[m['lado']]['nome']}. Um lado por pessoa. Nada mudou.")
    par = par_de(E, eu)
    if not par or k not in _opcoes_par(par): sys.exit('a sua classe não faz essa pergunta. Veja em `ramos.py ver`. Nada mudou.')
    if k in (_marca(p).get('ramos_velhos') or []): sys.exit('esse caminho você já perdeu: não se oferece de novo. Nada mudou.')
    ok, falta = _rm('fez', E, eu, k, vazio=(True, ''))
    if not ok: sys.exit(f"{TR.LADOS[k]['nome']} ainda não o chama. Falta: {falta}. Nada mudou.")
    if not sim:
        return '\n'.join(_diz_lado(E, eu, k) + _antes_do_sim(E, eu, k) + [f"É para sempre: o que ele fecha não reabre. Confirme: `ramos.py escolhe {k} sim`. Nada mudou."])
    novo = dict(classe=c['chave'], lado=k, par=par, dia=hoje(E), fundo=None, faltas=0, mexeu=[0, hoje(E)], inimigo=None, dorme=None, alvo=None, dev=None, prox={}, ult=-99, seg=0)
    ef = _rm('carta_ef', E, m.get('dev'), vazio=[]) + [poe_ramo(eu, novo), ['pessoa', eu, f'marca.caderno.lado/{eu}', 'poe', dict(d=hoje(E), t=f"você é {TR.LADOS[k]['nome']}")]]
    if k == 'fogo_so':
        import forja_alta
        ef.append(poe(f'ramos/fogo/{eu}', dict(lid=p['lugar'], desde=hoje(E), mem=[], quem=None, frio=0, aceso=True)))
    ef += _rm('comeca_ef', E, eu, ef, vazio=[])
    ap(E, 'classe', ef, f"{p['nome']} escolhe: {TR.LADOS[k]['nome']}", (eu,))
    L = [f"Você é {TR.LADOS[k]['nome']}."] + _diz_lado(E, eu, k)[1:4]
    if k == 'fogo_so': L.append(f"O fogo de {E['lugares'][p['lugar']]['nome']} nasce hoje, sem memória. Come 1 de carvão por noite (da sua carga). Diga quem fica com ele quando você não estiver: `ramos.py fogo fica PESSOA`.")
    return '\n'.join(L)


def _acha_lado(t):
    s = t.lower().replace(' ', '_')
    if s in TR.FEITOS: return s
    sys.exit('não há esse lado. Os que se podem tomar aparecem em `ramos.py ver`. Nada mudou.')


def c_plena(E, eu, pos, op):
    sim = 'sim' in pos; pos = [x for x in pos if x != 'sim']
    p = E['gente'][eu]; m = atual(E, eu); k = m.get('lado')
    if k not in TR.FEITOS: sys.exit('você não tem lado. Nada mudou.')
    if (p.get('classe') or {}).get('degrau') != 2: sys.exit('o remate é da classe Plena. Nada mudou.')
    if m.get('fundo'): sys.exit('você já respondeu: isso não volta. Nada mudou.')
    if not pos or pos[0] not in ('remate', 'solto'): sys.exit('uso: ramos.py plena remate|solto. Nada mudou.')
    if not sim:
        t = f"remate: {TR.TELA[k][3]}" + ('; o prazo do dever cai à metade.' if _prazo_meia(k) else '.') if pos[0] == 'remate' else f'solto: acabam o dever e o inimigo; o que estava fechado abre ({TR.SOLTO[k]}); o ato menor fica; abre uma vaga de habilidade passiva; o remate nunca virá.'
        return f"{t} É para sempre. Confirme: `ramos.py plena {pos[0]} sim`. Nada mudou."
    m['fundo'] = pos[0]; carta = []
    if pos[0] == 'solto': carta = _rm('carta_ef', E, m.get('dev'), vazio=[]); m.update(inimigo=None, dev=None, prox={}, faltas=0, dorme=None)
    ap(E, 'classe', carta + [poe_ramo(eu, m)], f"{p['nome']} responde na Plena: {pos[0]}", (eu,))
    return 'Feito: ' + ('o remate é seu.' if pos[0] == 'remate' else f'você está solto: {TR.SOLTO[k]}.')


def c_ver(E, eu, pos, op):
    if pos:
        alvo = _pessoa(E, eu, pos[0]); n = nome_lado(E, eu, alvo)
        se = (_rm('do_mundo', E, E['gente'][alvo]) or {}).get('lado') or lado(E['gente'][alvo])
        if not aqui(E, eu, alvo): return f"{_nome(E, alvo)} não está aqui."
        if se not in TR.FEITOS: return f"{_nome(E, alvo)}: nada que se note."
        return f"{_nome(E, alvo)} " + (f"é {n}. " if n else '') + f"{TR.LADOS[se]['se_ve']}."
    p = E['gente'][eu]; m = atual(E, eu); L = []
    k = m.get('lado') if m.get('lado') in TR.FEITOS else None
    if k:
        d = dorme_por(E, eu, k)
        L += [f"Você é {TR.LADOS[k]['nome']}" + (f" (dorme: {d})" if d else '') + (f" · {m['fundo']}" if m.get('fundo') else '')]
        L += _diz_lado(E, eu, k)[1:5] if m.get('fundo') != 'solto' else [_diz_lado(E, eu, k)[1], f'   nada fechado: {TR.SOLTO[k]}', '   sem dever e sem remate']
        if m.get('dev'): L.append('dever aberto até o Dia ' + str(m['dev'].get('vence')) + ' (`ramos.py dever`)')
        if m.get('faltas'): L.append(f"faltas no dever: {m['faltas']} (na 2ª o ato dorme; na 3ª o lado se perde)")
        b = _marca(p).get('barril')
        if k == 'aguas': L.append(f"barril: {TR.AGUAS[b['k']][0]}, {b['n']} têmperas, até o Dia {b['ate']}" if b else 'sem barril. As águas:')
        if k == 'aguas' and not b: L += [f'   {_diz_agua(E, x)}' for x in TR.AGUAS if _agua_ha(E, x)]
        if k == 'fogo_so':
            f = le(E, f'ramos/fogo/{eu}') or {}
            L.append(_diz_fogo(E, f))
        if k == 'ferro_partido' and armas_partidas(E): L.append('partidas em luta com você: ' + _diz_partidas(E))
        if k == 'de_um' and m.get('alvo'): L.append(f"você guarda {_nome(E, m['alvo'])}")
        if remate(E, eu) is False and (p.get('classe') or {}).get('degrau') == 2 and not m.get('fundo'): L.append('falta responder na Plena: `ramos.py plena remate|solto`')
    else:
        par = par_de(E, eu); c = p.get('classe') or {}
        if not par: return 'a sua classe ainda não faz pergunta de lado.'
        L.append(TR.PARES[par][0] + ('' if c.get('degrau', 0) >= 1 else ' (responde-se quando a classe firmar)'))
        for x in _opcoes_par(par):
            if x not in (_marca(p).get('ramos_velhos') or []): L += _diz_lado(E, eu, x)
    L += _rm('dada_mesa', E, vazio=[])
    return '\n'.join(L)


def _pessoa(E, eu, t):
    import gente
    if t in E['gente']: pid = t
    else:
        s = t.lower()
        cand = [k for k, v in E['gente'].items() if v.get('estado') == 'vivo' and (v['nome'].lower() == s or v['nome'].lower().split()[0] == s)]
        cand = [k for k in cand if aqui(E, eu, k)] or cand
        if len(cand) != 1: sys.exit(('não há ninguém com esse nome' if not cand else 'há mais de um com esse nome: diga o nome inteiro') + '. Nada mudou.')
        pid = cand[0]
    if not _vivo(E, pid): sys.exit(f'{_nome(E, pid)} não está vivo. Nada mudou.')
    return pid


def dever_aberto(E, pid, k):
    """o lado dorme por falta e o dever aberto é deste lado: o ato que o paga passa (senão ele nunca acordaria)"""
    m = _marca(E['gente'][pid]).get('ramo') or {}
    return m.get('dorme') == 'falta' and (m.get('dev') or {}).get('lado') == k and opostas_em_uso(E, pid, k) is None


def _precisa(E, eu, k, agora=True, sempre=False):
    """o comando do lado k: tem o lado, ele age, e está livre. `sempre`: o comando que a própria proibição do lado exige (ou que desfaz): passa dormindo"""
    p = E['gente'][eu]
    if k not in _lados(p): sys.exit(f"isso é de quem é {TR.LADOS[k]['nome']}. Nada mudou.")
    d = dorme_por(E, eu, k)
    if d and not sempre and not dever_aberto(E, eu, k): sys.exit(f'o ato dorme: {d}. Nada mudou.')
    if agora and not livre(E, eu): sys.exit('agora não dá: há luta, estrada, caça ou descida em curso. Nada mudou.')


def _passa(E, eu, n, tipo, texto, esforco='leve'):
    import ato
    return ato.passa(E, eu, n, tipo, esforco=esforco, texto=f"{E['gente'][eu]['nome']} {texto}")[0]


def _obra(E, eu, oid):
    o = E['itens'].get('obras', {}).get(oid)
    if not o or o.get('quem') != eu: sys.exit('não há essa obra sua. Nada mudou.')
    if o.get('tipo') != 'forjar': sys.exit('isso é só para obra de forja. Nada mudou.')
    if o.get('dados'): sys.exit('os dados dessa obra já caíram: é tarde. Nada mudou.')
    if E['gente'][eu]['lugar'] != o['lugar']: sys.exit(f"a obra está {estado.em(E, o['lugar'])}. Nada mudou.")
    return o


def _peca_minha(E, eu, iid):
    it = E['itens']['itens'].get(iid)
    if not it or it.get('dono') != eu: sys.exit(f'não há essa peça sua ({iid}). Nada mudou.')
    return it


# ================= as Águas =================
def _agua_lugar(E, k):
    lid = TR.AGUAS[k][1]
    if k == 'pia': return [l for l, v in E['lugares'].items() if v.get('santuario')]
    return [lid] if lid in E['lugares'] else []


def _agua_ha(E, k): return bool(_agua_lugar(E, k))


def _diz_agua(E, k):
    n, _, quando, ess, dias = TR.AGUAS[k][:5]
    onde = 'santuário' if k == 'pia' else E['lugares'][_agua_lugar(E, k)[0]]['nome']
    return f"{n} ({onde}; {quando}; dá {ess}; o barril dura {max(BARRIL_DIAS, dias)} dias)"


def _hora_da_agua(E, k, lid):
    """None se dá para colher agora, ou o porquê"""
    import ceu, mercado
    est = estado.estacao(E); b = E['relogio']['bloco']; q = ceu.nome(E, lid) if hasattr(ceu, 'nome') else ''
    if k == 'nevoa' and b != 0: return 'só antes do sol (no primeiro bloco do dia)'
    if k == 'degelo' and est not in ('inverno', 'primavera'): return 'o degelo é no fim do inverno e na primavera'
    if k == 'brejo' and est == 'inverno': return 'no inverno o brejo está duro'
    if k == 'gruta' and b == 0: return 'só com luz'
    if k == 'charneca' and q not in ('chuva', 'lama'): return 'só depois de chover'
    return None


def _sacerdote_deixa(E, eu, lid):
    import gente
    for k, v in E['gente'].items():
        if v.get('estado') == 'vivo' and v.get('lugar') == lid and v.get('papel') in ('sacerdote', 'sacerdotisa'):
            o = gente.opiniao(E, k, eu); o = o[0] if isinstance(o, tuple) else o
            return (o or 0) >= 0, k
    return False, None


# a medida P1.5 (provas_ramos_oficio.py tempera): com 3 têmperas e 1 a 28 dias, quem era das Águas fazia 58% do que o do Fogo fazia, de tanto andar
BARRIL = 20          # têmperas por barril
BARRIL_DIAS = 28     # nenhum barril vence antes disto


def c_agua(E, eu, pos, op):
    _precisa(E, eu, 'aguas', agora=False, sempre=True)      # sem a água a obra Incomum não fecha, durma o lado ou não
    if estado.luta_aberta(E): sys.exit('há uma luta aberta. Nada mudou.')
    if not pos: sys.exit('uso: ramos.py agua colhe|OBRA. Nada mudou.')
    p = E['gente'][eu]
    if pos[0] == 'colhe':
        lid = estado.onde(E, eu)
        aqui_ = [k for k in TR.AGUAS if lid in _agua_lugar(E, k)]
        if not aqui_: sys.exit('aqui não há água de têmpera. As que você conhece: ' + '; '.join(_diz_agua(E, x) for x in TR.AGUAS if _agua_ha(E, x)) + '. Nada mudou.')
        k = aqui_[0]
        if _marca(p).get('viagem') or _marca(p).get('masmorra'): sys.exit('não na estrada nem na descida. Nada mudou.')
        nao = _hora_da_agua(E, k, lid)
        if nao: sys.exit(f'{TR.AGUAS[k][0]}: {nao}. Nada mudou.')
        if k == 'pia':
            ok, sac = _sacerdote_deixa(E, eu, lid)
            if not ok: sys.exit('a Pia é do templo: o sacerdote daqui tem de deixar (ele não está, ou não gosta de você). Nada mudou.')
            u = le(E, f'ramos/pia/{lid}', -99)
            if hoje(E) - u < 28: sys.exit(f'o templo só dá um barril a cada 28 dias: o próximo no Dia {u + 28}. Nada mudou.')
        b = _marca(p).get('barril')
        if b and 'sim' not in pos: sys.exit(f"você já leva um barril ({TR.AGUAS[b['k']][0]}, {b['n']} têmperas): ele se joga fora. Confirme com `ramos.py agua colhe sim`. Nada mudou.")
        n, _, _, _, dias = TR.AGUAS[k][:5]; dias = max(BARRIL_DIAS, dias)
        ef = [pm(eu, 'barril', dict(k=k, n=BARRIL, ate=hoje(E) + dias, de=lid))]
        if k == 'pia': ef.append(poe(f'ramos/pia/{lid}', hoje(E)))
        custo = 2 if k in ('salmoura', 'brejo') else 1
        _passa(E, eu, custo, 'coletar', f'enche um barril de {n}')
        ef += _rm('soma_ef', E, eu, dict(agua_colhida=1), vazio=[])
        ap(E, 'coletar', ef, f"{p['nome']} leva um barril de {n}", (eu,))
        return f"Barril cheio: {n}, {BARRIL} têmperas, vence no Dia {hoje(E) + dias}. Dá a segunda voz de {TR.AGUAS[k][3]} (`ramos.py agua OBRA`, antes do último bloco)."
    o = _obra(E, eu, pos[0]); b = _marca(p).get('barril')
    if not b or b['ate'] < hoje(E): sys.exit('você não tem barril vivo: `ramos.py agua colhe`, no lugar da água. Nada mudou.')
    if o.get('cat', 0) < 1: sys.exit('peça Comum não tem voz: não gaste o barril nela. Nada mudou.')
    if o.get('tempera'): sys.exit('essa obra já leva água. Nada mudou.')
    if o['blocos'] >= o['pede']: sys.exit('os blocos já fecharam. Nada mudou.')
    ess = TR.AGUAS[b['k']][3]; v = _voz(E, o['peca'], o['cat'], ess, 1, 'agua-' + b['k'])
    if v['n'] and (c := _quem_fala(E, o['peca'], v, o['cat'])) and 'sim' not in pos:
        return f"Nesta arma quem fala no golpe é {c}: a água daria {ess} só de toque (reage e conta no corpo), sem efeito próprio. Para dar assim mesmo: `ramos.py agua {o['id']} sim`. Nada mudou."
    ef = [['obra', o['id'], 'tempera', 'poe', v]]
    ap(E, 'forjar', ef, f"{p['nome']} separa a água para a obra", (eu,))
    return f"A obra {o['id']} vai temperar em {TR.AGUAS[b['k']][0]}. " + _diz_voz(E, dict(o['peca'], cat=o['cat']), v)


def _voz(E, it, cat, ess, n, de, vezes=0):
    import essencias as ES, materiais
    mat = materiais.MAT.get(it.get('materia_de')) or {}
    uso = ES.uso_da_peca(it)
    while n and (uso, cat, mat.get('essencia'), ess, n) in TR.NAO_CABE: n -= 1
    return dict(ess=ess, n=n, de=de, vezes=vezes)


def _diz_voz(E, it, v):
    import materiais, essencias as ES
    mat = (materiais.MAT.get(it.get('materia_de')) or {}).get('essencia')
    if mat == v['ess']: return f"A matéria já é {mat}: não há segunda voz, e o defeito dela cai à metade."
    if mat and ES.T.OPOSTA.get(mat) == v['ess']: return f"Cuidado: {v['ess']} briga com a matéria ({mat}): a peça sai com as duas caladas a meio."
    if not v['n']: return f"Nesta peça {v['ess']} fica só no sinal."
    calada = _quem_fala(E, it, v)
    if calada: return f"Segunda voz: {v['ess']}. Nesta arma quem fala no golpe é {calada}: {v['ess']} só toca (reage e conta no corpo), sem efeito próprio."
    return f"Segunda voz: {v['ess']}."


def _quem_fala(E, it, v, cat=None):
    """na arma fala uma voz só: a essência que fala no lugar da de v, ou None"""
    import materiais, essencias as ES
    if ES.uso_da_peca(it) != 'arma': return None
    x = dict(it, segunda=v['ess'], segunda_n=v['n'], tempera=v['ess'])
    if cat is not None: x['cat'] = cat
    L = sorted(((e, n) for e, n, d in ES.da_peca(materiais.vista(E, x)) if d != 'núcleo'), key=lambda y: -y[1])
    return L[0][0] if L and L[0][0] != v['ess'] else None


def _rof(): import ramos_oficio; return ramos_oficio


def c_retempera(E, eu, pos, op):
    _precisa(E, eu, 'aguas')
    if not remate(E, eu, 'aguas'): sys.exit('retemperar é do remate (a classe Plena, `ramos.py plena remate`). Nada mudou.')
    sim = 'sim' in pos; lava = 'lava' in pos; pos = [x for x in pos if x not in ('sim', 'lava')]
    if not pos: sys.exit('uso: ramos.py retempera IID [lava]. Nada mudou.')
    iid = pos[0]; it = _peca_minha(E, eu, iid); p = E['gente'][eu]; b = _marca(p).get('barril')
    if it.get('tipo') not in ('arma', 'armadura', 'escudo', 'amuleto', 'foco') or it.get('cat', 0) < 1: sys.exit('só peça de luta Incomum ou maior tem voz. Nada mudou.')
    r = le(E, f'peca/{iid}') or {}; t = r.get('tempera') if isinstance(r.get('tempera'), dict) else None
    vezes = max((t or {}).get('vezes', 0), r.get('lavada', 0))
    if vezes >= 2: sys.exit(f"{it['nome']} já voltou ao fogo duas vezes: mais ela não aguenta. Nada mudou.")
    if lava and not t: sys.exit('essa peça não tem segunda voz para lavar. Nada mudou.')
    if not b or b['ate'] < hoje(E): sys.exit('falta barril vivo (`ramos.py agua colhe`). Nada mudou.')
    if it['dur'][1] <= 4: sys.exit(f"{it['nome']} está fraca demais (durabilidade máxima {it['dur'][1]}). Nada mudou.")
    import oficio
    if oficio.banca(E, p['lugar'], 'forja') is None: sys.exit('aqui não há forja. Nada mudou.')
    perde = math.ceil(it['dur'][1] / 4)
    nova = None if lava else _voz(E, it, it['cat'], TR.AGUAS[b['k']][3], 2 if it['cat'] >= 3 else 1, 'agua-' + b['k'], vezes + 1)
    if not sim: return (f"{it['nome']}: 6 blocos pesados (o corpo cansa no quinto: dá em dois dias, e o feito fica guardado; o barril vale até o Dia {b['ate']}), 1 têmpera do barril, a durabilidade máxima cai {perde}. " + ('A segunda voz sai.' if lava else _diz_voz(E, it, nova))
                        + f" Confirme: `ramos.py retempera {iid}{' lava' if lava else ''} sim`. Nada mudou.")
    if falta := _rof()._trabalha(E, eu, f'retempera/{iid}', 6, 'forjar', f"retempera {it['nome']}"): return falta + f" O barril vale até o Dia {b['ate']}."
    b = _marca(E['gente'][eu]).get('barril')
    if not b or b['ate'] < hoje(E): return 'O barril morreu antes do fim: a peça fica como estava, e o serviço recomeça com outro.'
    ef = [['item', iid, 'dur_max', 'soma', -perde], _barril_gasta(eu, b)]
    ef.append(['mundo', 'oculto', f'peca/{iid}.tempera', 'poe', nova])
    if lava: ef.append(['mundo', 'oculto', f'peca/{iid}.lavada', 'poe', vezes + 1])
    ap(E, 'forjar', ef, f"{p['nome']} retempera {it['nome']}", (eu,))
    return f"{it['nome']} saiu do barril: " + ('lavada.' if lava else _diz_voz(E, it, nova)) + f" Durabilidade máxima −{perde}."


def _barril_gasta(eu, b):
    return pm(eu, 'barril', dict(b, n=b['n'] - 1) if b['n'] > 1 else None)


def barril_vale(E, pid):
    """(materiais) o barril cheio serve de água corrente para o trato da matéria"""
    b = _marca(E['gente'][pid]).get('barril')
    return bool(b and b.get('ate', -1) >= hoje(E))


def em_casa(E, pid, lid):
    """(unica_oficio) o laço das Águas: no povoado de onde veio o barril, o Temperador está em casa"""
    p = E['gente'][pid]
    if (p.get('classe') or {}).get('chave') != 'temperador' or not ativo(E, pid, 'aguas'): return False
    b = _marca(p).get('barril')
    if not b or b.get('ate', -1) < hoje(E): return False
    return b.get('de') == lid and E['lugares'].get(lid, {}).get('pop', 0) > 0


# ================= o favor =================
FAVOR_CADA = 28      # a mesma pessoa só pensa melhor de você por favor do lado uma vez nesse prazo


def favor_ef(E, eu, q, o_que, peso=2):
    """(efeitos, linhas): o que q guarda do favor. Dentro do prazo, nada se conta de novo, e se diz"""
    k = f'ramos/favor/{eu}/{q}'; u = le(E, k, -999)
    if hoje(E) - u < FAVOR_CADA: return [], [f'{_nome(E, q)} já lhe deve um agrado deste mês: não pensa melhor de você por mais este (conta de novo no Dia {u + FAVOR_CADA}).']
    import gente
    ef = gente.lembra(E, q, eu, o_que, peso, ajudou=True)
    return (ef + [poe(k, hoje(E))], []) if ef else ([], [])


# ================= o Fogo Só =================
def _diz_fogo(E, f):
    if not f: return 'sem fogo'
    if not f.get('aceso'): return f"o fogo {estado.de(E, f['lid'])} apagou (`ramos.py fogo acende`, lá)"
    q = _nome(E, f['quem']) if f.get('quem') else 'ninguém'
    return f"o fogo {estado.de(E, f['lid'])}, aceso há {hoje(E) - f['desde']} dias, lembra: {', '.join(f['mem']) or 'nada ainda'}; fica com ele quando você sai: {q}" + (' · passou uma noite só!' if f.get('frio') else '')


def c_fogo(E, eu, pos, op):
    _precisa(E, eu, 'fogo_so', agora=False, sempre=bool(not pos or pos[0] in ('ver', 'acende', 'fica', 'sozinho', 'da')))      # cuidar do fogo é obrigação: dorme o ganho, não o fogo
    if estado.luta_aberta(E): sys.exit('há uma luta aberta. Nada mudou.')
    p = E['gente'][eu]; f = le(E, f'ramos/fogo/{eu}') or {}; cmd = pos[0] if pos else 'ver'; k = f'ramos/fogo/{eu}'
    if cmd == 'ver': return _diz_fogo(E, f)
    if cmd == 'acende':
        if f.get('aceso'): sys.exit('o seu fogo está aceso. Nada mudou.')
        if _marca(p).get('viagem'): sys.exit('não na estrada. Nada mudou.')
        _passa(E, eu, 1, 'forjar', 'acende o fogo de novo')
        ap(E, 'forjar', [poe(k, dict(lid=p['lugar'], desde=hoje(E), mem=[], quem=f.get('quem'), frio=0, aceso=True))], f"{p['nome']} acende um fogo novo", (eu,))
        return f"Fogo novo {estado.em(E, p['lugar'])}, sem memória."
    if not f.get('aceso'): sys.exit('o seu fogo apagou: `ramos.py fogo acende`. Nada mudou.')
    if cmd == 'sozinho':
        ap(E, 'forjar', [poe(k, dict(f, quem=None, dito=hoje(E)))], f"{p['nome']} deixa o fogo sem ninguém", (eu,))
        return 'O fogo fica só. Duas noites sem ninguém em casa, e ele apaga com a memória.'
    if cmd == 'fica':
        if len(pos) < 2: sys.exit('uso: ramos.py fogo fica PESSOA. Nada mudou.')
        q = _pessoa(E, eu, pos[1]); g = E['gente'][q]
        if q == eu: sys.exit('dormir lá você já dorme quando está em casa. Diga quem fica. Nada mudou.')
        if g['lugar'] != f['lid']: sys.exit(f"{g['nome']} não mora {estado.em(E, f['lid'])}. Nada mudou.")
        import gente
        o = gente.opiniao(E, q, eu); o = o[0] if isinstance(o, tuple) else o
        comp = g.get('grupo') and g.get('grupo') == p.get('grupo')
        if not comp and (o or 0) < 2: sys.exit(f"{g['nome']} não lhe deve esse favor ainda (aceita quem anda com você ou gosta muito de você). Nada mudou.")
        ap(E, 'forjar', [poe(k, dict(f, quem=q, dito=hoje(E)))], f"{g['nome']} fica com o fogo de {p['nome']}", (eu,))
        return f"{g['nome']} dorme ao pé do fogo quando você não estiver."
    if cmd == 'da':
        if len(pos) < 2: sys.exit('uso: ramos.py fogo da PESSOA. Nada mudou.')
        q = _pessoa(E, eu, pos[1])
        if p['lugar'] != f['lid'] or not aqui(E, eu, q): sys.exit('a brasa se dá ao pé do fogo, a quem está ali. Nada mudou.')
        if _passa(E, eu, 1, 'forjar', f'separa brasa para {_nome(E, q)}') < 1: return 'Parou: a brasa ficou no fogo.'
        ef, L = _rm('cumpre', E, eu, 'fogo_so', vazio=([], []))
        e2, dito = favor_ef(E, eu, q, 'me deu brasa quando o meu fogo apagou')
        ef = list(ef) + e2; L = list(L) + dito
        if ef: ap(E, 'forjar', ef, f"{p['nome']} dá brasa a {_nome(E, q)}", (eu, q))
        return '\n'.join([f"{_nome(E, q)} leva a brasa."] + L)
    if cmd == 'come':
        if not remate(E, eu, 'fogo_so'): sys.exit('comer peça é do remate (`ramos.py plena remate`). Nada mudou.')
        sim = 'sim' in pos; args = [x for x in pos[1:] if x != 'sim']
        if len(args) < 2: sys.exit('uso: ramos.py fogo come IID EFEITO. Nada mudou.')
        iid, efk = args[0], args[1]; it = _peca_minha(E, eu, iid)
        if p['lugar'] != f['lid']: sys.exit('o fogo come em casa. Nada mudou.')
        if it.get('cat', 0) < 2: sys.exit('o fogo só come peça Rara ou maior. Nada mudou.')
        tem = [e.get('chave') for e in it.get('efeitos') or [] if isinstance(e, dict)]
        if efk not in tem: sys.exit(f"{it['nome']} não tem esse efeito (tem: {', '.join(tem) or 'nenhum'}). Nada mudou.")
        nao = G.primeiro('venda.recusa', E, eu, iid, f['lid'])
        if nao and 'loja' not in nao: sys.exit(str(nao).rstrip('.') + '. Nada mudou.')
        if not sim: return f"O fogo vai comer {it['nome']}: ela some do mundo, e a próxima obra desta casa em que {efk} couber, e só do mesmo tipo ({it['tipo']}), pode nascer com ele (91 dias). Confirme: `ramos.py fogo come {iid} {efk} sim`. Nada mudou."
        if it.get('uso'): sys.exit('guarde a peça antes (ela está em uso). Nada mudou.')
        ap(E, 'forjar', [['item', iid, 'some'], poe(k, dict(f, come=dict(ef=efk, ate=hoje(E) + 91, tipo=it['tipo'])))], f"o fogo de {p['nome']} come {it['nome']}", (eu,))
        return f"{it['nome']} foi-se. A próxima obra da casa (do mesmo tipo: {it['tipo']}, onde o efeito couber) leva {efk}."
    o = _obra(E, eu, cmd)
    if len(pos) < 2: sys.exit('uso: ramos.py fogo OBRA ESSÊNCIA. Nada mudou.')
    ess = pos[1].lower(); achou = next((e for e in f['mem'] if e == ess or _sem(e) == _sem(ess)), None)
    if not achou: sys.exit(f"o fogo não lembra disso (lembra: {', '.join(f['mem']) or 'nada ainda'}). Nada mudou.")
    if o['lugar'] != f['lid'] and not _panela(E, eu): sys.exit('isso só no seu fogo, ou com a brasa dele na panela. Nada mudou.')
    if o.get('cat', 0) < 1: sys.exit('peça Comum não tem voz. Nada mudou.')
    if o.get('tempera'): sys.exit('essa obra já leva a sua voz. Nada mudou.')
    v = _voz(E, o['peca'], o['cat'], achou, 1, 'fogo')
    if v['n'] and (c := _quem_fala(E, o['peca'], v, o['cat'])) and 'sim' not in pos:
        return f"Nesta arma quem fala no golpe é {c}: o fogo daria {achou} só de toque (reage e conta no corpo), sem efeito próprio. Para dar assim mesmo: `ramos.py fogo {o['id']} {ess} sim`. Nada mudou."
    ap(E, 'forjar', [['obra', o['id'], 'tempera', 'poe', v]], f"o fogo de {p['nome']} devolve o que lembra", (eu,))
    return f"O fogo devolve {achou} à obra {o['id']}. " + _diz_voz(E, dict(o['peca'], cat=o['cat']), v)


def _sem(t):
    import unicodedata
    return ''.join(c for c in unicodedata.normalize('NFD', t) if not unicodedata.combining(c)).lower()


def _panela(E, pid):
    import forja_alta
    return forja_alta.panela(E, pid) if hasattr(forja_alta, 'panela') else None


def _vigia(E, eu, f):
    """alguém dorme ao pé do fogo nesta noite?"""
    if E['gente'][eu]['lugar'] == f['lid'] and not _marca(E['gente'][eu]).get('viagem'): return True
    q = f.get('quem')
    return bool(q and _vivo(E, q) and E['gente'][q]['lugar'] == f['lid'])


def vigia(E, pid):
    """(oficina_viva) o fogo do lado já tem quem durma ao pé dele"""
    f = le(E, f'ramos/fogo/{pid}')
    return bool(f and f.get('aceso') and ativo(E, pid, 'fogo_so') and f.get('quem') and _vivo(E, f['quem']))


# ================= a Peça Só =================
def _cabem_na_obra(E, o):
    import oficio
    it = dict(o['peca'], efeitos=[], efeitos_livres=1)
    return oficio.efeitos_que_cabem(it)


def c_risca(E, eu, pos, op):
    _precisa(E, eu, 'peca_so', agora=False)
    if len(pos) < 2: sys.exit('uso: ramos.py risca OBRA EFEITO. Nada mudou.')
    o = _obra(E, eu, pos[0]); cabem = _cabem_na_obra(E, o)
    if o.get('parou'): sys.exit('essa obra já parou um dia: não aceita mais risco. Nada mudou.')
    k = next((x for x in cabem if x == pos[1] or _sem(x) == _sem(pos[1])), None)
    if not k: sys.exit(f"nesta peça não sai esse efeito. Os que podem sair: {', '.join(cabem) or 'nenhum'}. Nada mudou.")
    ja = list(o.get('risco') or [])
    if k in ja: sys.exit('esse já está riscado. Nada mudou.')
    maximo = max(1, len(cabem) // 2) if remate(E, eu, 'peca_so') else 1
    if len(ja) >= maximo or len(ja) + 1 >= len(cabem): sys.exit(f'nesta obra você risca até {maximo} (e sobra sempre um). Nada mudou.')
    ap(E, 'forjar', [['obra', o['id'], 'risco', 'poe', ja + [k]]], f"{E['gente'][eu]['nome']} risca um efeito antes do fogo", (eu,))
    return f"Riscado: {k}. Podem sair: {', '.join(x for x in cabem if x not in ja + [k])}. (Um dia sem bloco nesta obra, e o risco some.)"


# ================= a Fila =================
def _gastas(E, pid):
    return sorted((it for i, it in E['itens']['itens'].items() if it.get('dono') == pid and it.get('dur') and it['dur'][0] < it['dur'][1] and it['dur'][1] > 2 and it.get('tipo') in ('arma', 'armadura', 'escudo', 'ferramenta')),
                  key=lambda it: it['dur'][0] / it['dur'][1])


def c_fila(E, eu, pos, op):
    _precisa(E, eu, 'fila')
    p = E['gente'][eu]; lid = p['lugar']
    if not E['lugares'][lid].get('pop'): sys.exit('a fila é num povoado. Nada mudou.')
    u = le(E, f'ramos/fila/{eu}', -99)
    if hoje(E) - u < 7: sys.exit(f'uma fila por semana: a próxima no Dia {u + 7}. Nada mudou.')
    gente_ = [(k, _gastas(E, k)) for k, v in E['gente'].items() if k != eu and v.get('estado') == 'vivo' and v.get('lugar') == lid]
    gente_ = sorted([(k, g) for k, g in gente_ if g], key=lambda x: (x[1][0]['dur'][0] / x[1][0]['dur'][1], x[0]))[:5]
    if not gente_: sys.exit('aqui ninguém traz peça gasta hoje. Nada mudou.')
    if not pos:
        return '\n'.join(['Na fila:'] + [f"  {_nome(E, k)}: {g[0]['nome']} ({g[0]['dur'][0]}/{g[0]['dur'][1]})" for k, g in gente_] + ['Escolha até três: `ramos.py fila NOME,NOME,NOME` (2 blocos).'])
    nomes = [x for x in ' '.join(pos).split(',') if x.strip()]
    quem = [_pessoa(E, eu, x.strip()) for x in nomes[:3]]
    fila_ids = dict(gente_)
    if any(q not in fila_ids for q in quem) or len(set(quem)) != len(quem): sys.exit('escolha só quem está na fila, cada um uma vez. Nada mudou.')
    if _passa(E, eu, 2, 'consertar', 'atende a fila', esforco='pesado') < 2: return 'Parou no meio: a fila foi embora sem conserto.'
    import gente
    ef = [poe(f'ramos/fila/{eu}', hoje(E))]; L = []
    for q in quem:
        it = fila_ids[q][0]; iid = it['id']; q_ = it['dur'][1] - 1 - it['dur'][0]
        ef.append(['item', iid, 'dur_max', 'soma', -1])
        if q_ > 0: ef.append(['item', iid, 'dur', 'soma', q_])
        ef += gente.lembra(E, q, eu, 'consertou a minha peça sem pedir nada', 1, ajudou=True)
        L.append(f"  {_nome(E, q)}: {it['nome']} inteira (a máxima desce 1)")
    e2, L2 = _rm('cumpre', E, eu, 'fila', vazio=([], []))
    ef += list(e2)
    h = [d for d in (le(E, f'ramos/filas/{lid}') or []) if hoje(E) - d <= 91] + [hoje(E)]
    ef.append(poe(f'ramos/filas/{lid}', h))
    if remate(E, eu, 'fila') and len(h) >= 3: ef.append(poe(f'ramos/de_pe/{lid}', hoje(E) + 7)); L2 = L2 + ['Este lugar está de pé: a próxima frente que o atacar perde um passo.']
    ap(E, 'consertar', ef, f"{p['nome']} atende a fila", (eu,))
    return '\n'.join(['A fila saiu contente:'] + L + L2)


@G.em('frente.anda')
def _de_pe_(E, fid, f):
    return -1 if G.vale(E) and le(E, f"ramos/de_pe/{f.get('onde')}", -1) >= hoje(E) else 0


# ================= o Arraial, o Ferro Partido, de Um Só =================
def c_arraial(E, eu, pos, op):
    _precisa(E, eu, 'arraial')
    p = E['gente'][eu]; grupo = [eu] + [k for k, v in E['gente'].items() if k != eu and v.get('estado') == 'vivo' and p.get('grupo') and v.get('grupo') == p.get('grupo') and aqui(E, eu, k)]
    ef = []; L = []
    for q in grupo:
        for it in _gastas(E, q):
            meio = math.ceil(it['dur'][1] / 2)
            if it.get('tipo') == 'arma' and it.get('uso') and it['dur'][0] < meio:
                ef.append(['item', it['id'], 'dur', 'soma', meio - it['dur'][0]]); L.append(f"{_nome(E, q)}: {it['nome']} a {meio}/{it['dur'][1]}")
    if not ef: sys.exit('ninguém do grupo tem arma em uso abaixo da metade. Nada mudou.')
    if _passa(E, eu, 1, 'consertar', 'passa as armas do grupo na pedra') < 1: return 'Parou: nada feito.'
    ap(E, 'consertar', ef, f"{p['nome']} põe as armas do grupo em ordem", (eu,))
    return 'Feito, sem forja: ' + '; '.join(L) + '.'


def c_ferro(E, eu, pos, op):
    _precisa(E, eu, 'ferro_partido')
    if len(pos) < 3 or pos[1] != 'para': sys.exit('uso: ramos.py ferro IID para PESSOA. ' + (f"Quebradas em luta com você: {_diz_partidas(E)}. " if armas_partidas(E) else 'Não há arma partida em luta com você. ') + 'Nada mudou.')
    iid = pos[0]; it = E['itens']['itens'].get(iid); q = _pessoa(E, eu, pos[2]); p = E['gente'][eu]
    quebradas = le(E, 'ramos/quebradas') or {}
    if not it or iid not in quebradas: sys.exit('essa não é arma que quebrou em luta com você. Nada mudou.')
    if it['dur'][0] > 0: sys.exit('essa arma já foi consertada. Nada mudou.')
    if q == eu or not aqui(E, eu, q): sys.exit('entregue a quem está aqui. Nada mudou.')
    if _passa(E, eu, 3, 'forjar', 'faz da arma quebrada uma ferramenta', esforco='pesado') < 3: return 'Parou no meio: a arma segue como estava.'
    import gente
    ef, L = _rm('cumpre', E, eu, 'ferro_partido', vazio=([], []))
    ef = [['item', iid, 'some'], poe('ramos/quebradas', {a: b for a, b in quebradas.items() if a != iid})] + list(ef) + gente.lembra(E, q, eu, 'devolveu o ferro da casa feito ferramenta', 2, ajudou=True)
    ap(E, 'forjar', ef, f"{p['nome']} devolve o ferro a {_nome(E, q)}", (eu, q))
    return '\n'.join([f"{_nome(E, q)} recebe a ferramenta."] + L)


def c_guarda(E, eu, pos, op):
    _precisa(E, eu, 'de_um')
    if not pos: sys.exit('uso: ramos.py guarda PESSOA. Nada mudou.')
    q = _pessoa(E, eu, pos[0]); m = atual(E, eu)
    if q == eu or not aqui(E, eu, q): sys.exit('o nome que se guarda está aqui, e é outro. Nada mudou.')
    if m.get('alvo') and _vivo(E, m['alvo']) and (fecha(E, eu, 'de_um') or m['alvo'] == q): sys.exit(f"você já guarda {_nome(E, m['alvo'])}, enquanto viver. Nada mudou.")
    m.update(alvo=q, longe=0)
    ap(E, 'classe', [poe_ramo(eu, m)], f"{E['gente'][eu]['nome']} passa a guardar {_nome(E, q)}", (eu, q))
    return f"Agora o golpe em {_nome(E, q)}, a uma casa de você, é seu." + (' Não durma longe.' if fecha(E, eu, 'de_um') else '')


# ================= os pontos da obra =================
def _obra_aberta(E, pid, menos=None):
    return [o for o in E['itens'].get('obras', {}).values() if o.get('quem') == pid and o.get('tipo') == 'forjar' and o.get('id') != menos]


@G.em('obra.recusa', 55)
def _recusa(E, pid, o):
    if not G.vale(E) or pid not in E['gente']: return None
    p = E['gente'][pid]
    if fecha(E, p, 'peca_so'):
        outra = _obra_aberta(E, pid, o.get('id'))
        if o.get('tipo') != 'leva' and outra and not o.get('id'): return f"o seu lado não deixa: há a obra {outra[0]['id']} aberta, e mais nada entra na bancada até ela fechar (ou `oficio.py larga {outra[0]['id']}`)"
    if fecha(E, p, 'fogo_so') and o.get('tipo') == 'forjar' and o.get('oficio') == 'forja':
        f = le(E, f'ramos/fogo/{pid}') or {}
        if not f.get('aceso'): return 'o seu fogo apagou: `ramos.py fogo acende` antes'
        if o.get('lugar') != f.get('lid') and not _panela(E, pid): return f"o seu lado não forja em fogo alheio: o seu está {estado.em(E, f['lid'])} (ou leve a brasa na panela)"
    if fecha(E, p, 'fila') and o.get('tipo') == 'forjar' and o.get('cat', 0) >= 2 and le(E, f'ramos/fila/{pid}') == hoje(E):
        return 'hoje foi dia de fila: obra Rara ou maior fica para amanhã'
    return None


@G.em('obra.ate', 70)
def _ate(n, E, pid, o):
    if not G.vale(E) or o.get('tipo') != 'forjar' or o.get('cat', 0) < 1 or o.get('tempera') or not fecha(E, E['gente'][pid], 'aguas'): return n
    return max(0, min(n, o['pede'] - o['blocos'] - 1))


@G.em('obra.abre', 55)
def _abre(E, pid, o, ef):
    if G.vale(E) and fecha(E, E['gente'][pid], 'peca_so'): o['ramo_d'] = hoje(E)


@G.em('obra.bloco', 55)
def _bloco_obra(E, pid, o, i):
    if not G.vale(E) or not o.get('id') or not fecha(E, E['gente'][pid], 'peca_so') or o.get('ramo_d') == hoje(E): return []
    return [['obra', o['id'], 'ramo_d', 'poe', hoje(E)]]


@G.em('obra.valor', 60)
def _valor(c, E, pid, o):
    if not G.vale(E) or not (o or {}).get('parou'): return c
    import oficio
    oficio.na_parte(c, 'processo', 'a peça parou', -4)
    return c


@G.em('obra.pesos', 64)
def _pesos(pesos, E, o, it):
    if not o or not G.vale(E): return pesos
    for k in o.get('risco') or []:
        if k in pesos and not o.get('parou'): pesos[k] = 0.0
    t = o.get('tempera')
    if t:
        import essencias as ES, marcas_var
        w = ES.puxa(t['ess'], {k: marcas_var.essencia_do_efeito(k) for k in pesos})
        for k in pesos: pesos[k] = min(5.0, pesos[k] * (1 + (w[k] - 1) / 2))
    return pesos


@G.em('obra.mostra', 55)
def _mostra(E, pid, o):
    if not G.vale(E) or o.get('tipo') != 'forjar': return []
    p = E['gente'][pid]; L = []
    if o.get('tempera'): L.append('segunda voz desta obra: ' + o['tempera']['ess'] + (' (só no sinal)' if not o['tempera']['n'] else ''))
    elif fecha(E, p, 'aguas') and o.get('cat', 0) >= 1 and o.get('id'):
        L.append(f"falta a água para o último bloco: `ramos.py agua {o['id']}` (ou `oficio.py larga {o['id']}`)")
    if o.get('risco'): L.append('riscado: ' + ', '.join(o['risco']) + (' (a obra parou: não vale mais)' if o.get('parou') else ''))
    if o.get('parou'): L.append('a peça parou um dia: −4 no Processo')
    return L


@G.em('obra.fechou', 60)
def _fechou(E, pid, iid, o):
    if not G.vale(E): return []
    p = E['gente'][pid]; L = []
    if o.get('tipo') == 'forjar' and (k := _lados(p)):
        ef = []; t = o.get('tempera'); it = E['itens']['itens'].get(iid) if iid else None
        b = _marca(p).get('barril')
        if t and str(t.get('de', '')).startswith('agua-') and b:
            ef.append(_barril_gasta(pid, b))
        if it and t:
            ef.append(['mundo', 'oculto', f'peca/{iid}.tempera', 'poe', t]); L.append('A peça ' + ('ganhou a segunda voz: ' + t['ess'] if t['n'] else f"levou {t['ess']} só no sinal") + '.')
        f = le(E, f'ramos/fogo/{pid}')
        if it and f and f.get('aceso') and 'fogo_so' in k and o.get('lugar') == f.get('lid'):
            import materiais
            m = (materiais.MAT.get(it.get('materia_de')) or {}).get('essencia') or it.get('nucleo_essencia')
            novo = dict(f)
            if m and it.get('cat', 0) >= 1: novo['mem'] = ([x for x in f['mem'] if x != m] + [m])[-3:]; L.append(f"O fogo guarda {m}.")
            come = f.get('come')
            if come and come.get('ate', 0) >= hoje(E) and come.get('tipo') == it.get('tipo'):
                entrou, dito = _devolve_efeito(E, pid, iid, come['ef'], ef); L += dito
                if entrou: novo.pop('come', None)
            if novo != f: ef.append(poe(f'ramos/fogo/{pid}', novo))
        if ef: ap(E, 'forjar', ef, f"o lado de {p['nome']} na obra", (pid,))
    return L + _rm('obra_fechou', E, pid, iid, o, vazio=[])


def _devolve_efeito(E, pid, iid, k, ef):
    """o efeito comido entra na peça no lugar de um do sorteio (ou num lugar livre); senão, fica dito"""
    it = E['itens']['itens'][iid]; tem = [e for e in it.get('efeitos') or [] if isinstance(e, dict)]
    if any(e.get('chave') == k for e in tem): return False, [f'o fogo quis dar {k}, e a peça já o tem; fica guardado até o prazo.']
    import oficio
    if k not in oficio.efeitos_que_cabem(dict(it, efeitos=tem[:-1] if tem else [], efeitos_livres=1)): return False, [f'o fogo quis dar {k}, e ele não cabe nesta peça; fica guardado até o prazo.']
    if tem: ef.append(['item', iid, 'efeito', 'tira', tem[-1]['chave']])
    ef.append(['item', iid, 'efeito', 'junta', dict(chave=k)])
    return True, [f"O fogo devolve {k} na peça."]


@G.em('obra.largada', 55)
def _largada(E, pid, o):
    L = []
    if G.vale(E) and o.get('tipo') == 'forjar' and not o.get('volta') and fecha(E, E['gente'][pid], 'peca_so'):
        ef = _rm('quebra_ef', E, pid, 'peca_so', 'largou uma obra aberta', vazio=[])
        if ef: ap(E, 'classe', ef, f"{E['gente'][pid]['nome']} larga a obra que não se larga", (pid,)); L.append('Você largou a obra: falta no dever.')
    return L + _rm('obra_largada', E, pid, o, vazio=[])


@G.em('peca.mostra', 55)
def _peca(E, it, pid):
    if not G.vale(E) or not it.get('id'): return []
    t = (le(E, f"peca/{it['id']}") or {}).get('tempera')
    if not isinstance(t, dict): return []
    if str(t.get('de', '')).startswith('agua-'):
        k = t['de'][5:]
        return [TR.AGUAS[k][5].capitalize() + '.'] if k in TR.AGUAS else []
    return [f"Há nela uma segunda voz: {t['ess']}."]


@G.em('venda.recusa', 55)
def _venda(E, pid, iid, a_quem):
    if not G.vale(E) or pid not in E['gente']: return None
    p = E['gente'][pid]; it = E['itens']['itens'].get(iid) or {}
    if it.get('tipo') == 'arma' and a_quem in E['lugares'] and (fecha(E, p, 'arraial') or fecha(E, p, 'ferro_partido')):
        return 'o seu lado não vende arma na loja'
    return _rm('venda_recusa', E, pid, iid, a_quem)


@G.em('peca.vendida', 55)
def _vendida(E, pid, iid, lid): return _rm('peca_vendida', E, pid, iid, lid, vazio=[]) if G.vale(E) else []


# ================= o mundo: os pontos que só a parte 2 usa =================
@G.em('conserto', 55)
def _conserto(E, pid, iid, q):
    if G.vale(E): _rm('conserto', E, pid, iid, q)


@G.em('ermo.entra', 55)
def _ermo(E, pid, lid): return _rm('ermo_entra', E, pid, lid, vazio=[]) if G.vale(E) else []


@G.em('coleta.rendeu', 55)
def _coleta(E, p, lid, bem, n, para): return _rm('coleta_rendeu', E, p, lid, bem, n, para, vazio=[]) if G.vale(E) else []


@G.em('bloco', 55)
def _bloco(E, pid, esforco, dorme): return _rm('bloco', E, pid, esforco, dorme, vazio=[]) if G.vale(E) else []


@G.em('fala.conta', 55)
def _fala(E, pid, ouvinte, degrau, jeito): return _rm('fala_conta', E, pid, ouvinte, degrau, jeito, vazio=[]) if G.vale(E) else []


@G.em('fala.depois', 55)
def _fala2(E, pid, ouvinte, ok, jeito): return _rm('fala_depois', E, pid, ouvinte, ok, jeito, vazio=[]) if G.vale(E) else []


@G.em('viagem.chega', 55)
def _chega(E, pid): return _rm('viagem_chega', E, pid, vazio=[]) if G.vale(E) else []


@G.em('missao.fim', 55)
def _missao(E, mid, pid, ja): return _rm('missao_fim', E, mid, pid, ja, vazio=[]) if G.vale(E) else []


@G.em('morte', 55)
def _morte(E, pid): return _rm('morte', E, pid, vazio=[]) if G.vale(E) else []


@G.em('heranca', 55)
def _heranca(E, morto, h): return _rm('heranca', E, morto, h, vazio=[]) if G.vale(E) else []


@G.em('passiva', 55)
def _passiva(E, p, gancho, ctx): return _rm('passiva', E, p, gancho, ctx, vazio=0) if E is not None and G.vale(E) else 0


@G.em('gente.ver', 55)
def _ver_(E, pid): return _rm('gente_ver', E, pid, vazio=[]) if G.vale(E) else []


@G.em('vagas', 55)
def _vagas(p, passiva):
    return 1 if passiva and ((p.get('marca') or {}).get('ramo') or {}).get('fundo') == 'solto' else 0


@G.em('viagem.recusa', 55)
def _partir(E, pid, estrada, destino):
    """o Fogo Só não parte sem dizer quem fica (uma vez)"""
    if not G.vale(E) or pid != estado.eu(E) or not fecha(E, E['gente'][pid], 'fogo_so'): return None
    f = le(E, f'ramos/fogo/{pid}') or {}
    if not f.get('aceso') or f.get('quem') or f.get('dito') is not None or E['gente'][pid]['lugar'] != f.get('lid'): return None
    return 'o seu fogo fica só: diga quem dorme ao pé dele (`ramos.py fogo fica PESSOA`) ou `ramos.py fogo sozinho`. Duas noites sem ninguém, e ele apaga'


# ================= a luta =================
def _tem(f, k):
    r = f.get('ramo') or {}
    return k in (r.get('k'), r.get('par2'))


def _fecha_l(f, k): return _tem(f, k) and (f.get('ramo') or {}).get('fundo') != 'solto'      # na luta: o que o lado proíbe (o solto não)
def _fundo(f): return (f.get('ramo') or {}).get('fundo') == 'remate'
def _de(S, nome): return next((o for o in S['L'] if o['nome'] == nome), None)
def _L():
    import luta
    return luta


@G.em('ficha.gente', 55)
def _ficha(E, p, F):
    if not G.vale(E): return
    pid = F.get('id') or pid_de(E, p)
    if pid not in E['gente']: return
    q = E['gente'][pid]; k = None; m = _marca(q).get('ramo') or {}
    if _lados(q):
        L = [x for x in _lados(q) if dorme_por(E, pid, x) is None]
        if not L: return
        k = L[0]; par2 = L[1] if len(L) > 1 else None; fundo = m.get('fundo') if (q.get('classe') or {}).get('degrau') == 2 or m.get('fundo') == 'solto' else None
    else:
        d = _rm('do_mundo', E, q)
        if not d or d.get('lado') not in TR.FEITOS: return
        k = d['lado']; par2 = None; fundo = None
    F['ramo'] = dict(k=k, fundo=fundo, usos={}, par2=par2)
    if 'de_um' in (k, par2) and m.get('alvo') in E['gente']: F['ramo']['alvo'] = E['gente'][m['alvo']]['nome']


@G.em('luta.abre', 55)
def _l_abre(S):
    if not any(f.get('ramo') for f in S['L']): return
    S['ramo_ha'] = True; S.setdefault('ramo', {})      # o desafio feito antes da rodada 1 já está aqui: não se apaga
    if any(_tem(f, 'arraial') and _fundo(f) for f in S['L']):
        S['ramo']['guardadas'] = {f['nome']: copy.deepcopy(f['arma']) for f in S['L']}


def _porta_para(S, f):
    for o in S['L']:
        if o['estado'] != 'pe' or o['lado'] == f['lado'] or not _tem(o, 'porta') or o['ramo'].get('finc') != o['x']: continue
        linha = [o] + ([a for a in S['L'] if a is not o and a['lado'] == o['lado'] and a['estado'] == 'pe' and abs(a['x'] - o['x']) <= 1] if _fundo(o) else [])
        if any(abs(f['x'] - a['x']) <= 1 for a in linha): return o
    return None


def _desafia(S, f, o):
    """o desafio: sem gastar ação. Devolve a frase"""
    L = _L(); f['ramo']['usos']['desafiou'] = True; rm = S.setdefault('ramo', {})
    aceita = bool(o.get('chefe') or o.get('lider'))
    if not aceita:
        aceita = sum(L.d20x()) + sum(L.d20x()) + o.get('vontade_b', 0) + o.get('coragem', 0) + L._fixo(S, o, 'coragem') >= 22
    if not aceita: return f"{o['nome']} não aceita o desafio de {f['nome']}"
    rm['duelo'] = dict(a=f['nome'], b=o['nome'], ate=max(1, S['r']) + TR.PRACA_RODADAS[_fundo(f)] - 1)
    return f"{o['nome']} aceita o desafio de {f['nome']}: os dois a sós"


def _antes_do_golpe(S): return S['r'] <= 1 and not (S.get('ramo') or {}).get('duelo') and not any(x.get('ramo_feriu') or x.get('golpes') for x in S['L'])


@G.em('luta.turno', 55)
def _l_turno(S, f):
    """quem não é comandado finca o pé quando o inimigo já está colado"""
    if f.get('ramo') and _tem(f, 'praca') and not f.get('controla') and not f['ramo']['usos'].get('desafiou') and _antes_do_golpe(S):
        ini = [o for o in S['L'] if o['estado'] == 'pe' and o['lado'] != f['lado']]; meus = [o for o in S['L'] if o['estado'] == 'pe' and o['lado'] == f['lado']]
        gente_ = [o for o in ini if not o.get('bicho')]
        if gente_ and (len(ini) == 1 or len(ini) > len(meus)): _L().diz(S, '  ' + _desafia(S, f, max(gente_, key=lambda o: o.get('nivel', 0))))
    if f.get('ramo') and _tem(f, 'porta') and not f.get('controla') and any(o['estado'] == 'pe' and o['lado'] != f['lado'] and abs(o['x'] - f['x']) <= 1 for o in S['L']): f['ramo']['finc'] = f['x']


@G.em('luta.pisou', 55)
def _l_pisou(S, f, de):
    if not S.get('ramo_ha'): return False
    L = _L()
    if f.get('ramo') and f['ramo'].get('finc') is not None and f['x'] != f['ramo']['finc']: f['ramo'].pop('finc')
    if L._no_ar(S, f): return False
    o = _porta_para(S, f)
    if o and not any(abs(de - a['x']) <= 1 for a in [o]):
        L.diz(S, f"    {o['nome']} fincou o pé: {f['nome']} para ali"); return True
    return False


@G.em('luta.fixo', 55)
def _l_fixo(S, f, qual, w=None, alvo=None):
    if not f.get('ramo') and not (alvo and alvo.get('ramo')): return 0
    v = 0
    if qual == 'defesa' and f.get('ramo') and _tem(f, 'porta') and f['ramo'].get('finc') == f['x']: v += TR.PORTA_DEF[_fundo(f)]
    if qual == 'acerto':
        if alvo and alvo.get('ramo') and _tem(alvo, 'porta') and alvo['ramo'].get('finc') == alvo['x'] and w and w.get('distancia'): v += 2
        du = (S.get('ramo') or {}).get('duelo')
        if du and f['nome'] == du['a'] and alvo and alvo['nome'] == du['b']: v += TR.PRACA_ACERTO[_fundo(f)]
    return v


@G.em('luta.pilha', 55)
def _l_pilha(S, a, e, w):
    if not S.get('ramo_ha') or not a.get('ramo'): return 0
    return TR.BAINHA_MAIS if _tem(a, 'bainha') and a['ramo']['usos'].get('dele') == e['nome'] else 0


def _no_ferro(S, a, e):
    """o golpe de a em e vai na arma? O comandado, só em quem ele disse; os outros, em quem já está com o ferro fraco"""
    if not a.get('ramo') or not _tem(a, 'ferro_partido') or e.get('bicho') or (a.get('arma') or {}).get('nome') in (None, 'as mãos'): return False
    if a.get('controla'): return a['ramo'].get('ferro') == e['nome']
    it = S['itens'].get((_L().arma_de(S, e) or {}).get('item'))
    return bool(it and it.get('nome') != 'as mãos' and it['dur'][0] > 0)


def _guardiao(S, e):
    return next((g for g in S['L'] if g['estado'] == 'pe' and g['lado'] == e['lado'] and g is not e and _tem(g, 'de_um') and g['ramo'].get('alvo') == e['nome'] and abs(g['x'] - e['x']) <= 1), None)


@G.em('luta.dano', 92)
def _l_dano(dano, S, a, e, w):
    if not S.get('ramo_ha'): return dano
    rm = S['ramo']
    g = _guardiao(S, e)
    if g and dano > 0:
        u = g['ramo']['usos']
        if u.get('r') != S['r']: u['r'], u['n'] = S['r'], 0
        if u['n'] < 2:
            u['n'] += 1; rm['passa'] = [g['nome'], e['nome'], dano]; return 0
    return dano


def _parte_o_ferro(S, a, e, ew, it):
    """a arma parte; quem a perdeu puxa a de reserva, uma categoria abaixo (só nesta luta: a partida segue partida no Livro)"""
    import tabelas as T
    L = _L(); cat = ew['cat']; L._gasta(S, e, ew, it['dur'][0] + 1)
    if it['dur'][0]: return      # a peça que não quebra
    S['ramo'].setdefault('quebradas', []).append([it.get('id'), a['lado']])      # o id no Livro: a chave da peça na luta ('p5') não vale fora dela
    c = max(0, cat - 1)
    ew.update(acerto=ew['acerto'] - T.QUEBRADA + T.BON[c], mult=T.MULT[c] * (T.DUAS_MAOS if ew['maos'] == 2 and not ew['distancia'] else 1), cat=c, nome='o ferro de reserva')
    L.diz(S, f"    {e['nome']} larga o que sobrou e puxa o ferro de reserva ({CAT[c]})")


@G.em('luta.golpeou', 55)
def _l_golpeou(S, a, e, w, dano, parte):
    if not S.get('ramo_ha'): return
    L = _L(); rm = S['ramo']
    pas = rm.pop('passa', None)
    if pas and pas[1] == e['nome']:
        g = _de(S, pas[0])
        if g and g['estado'] == 'pe':
            g['pv'] -= pas[2]; L.diz(S, f"    {g['nome']} toma o golpe que era de {e['nome']} ({pas[2]})")
            if g['pv'] <= 0: g['agressor'] = a['nome']; L._cai(S, g, pas[2])
    if dano > 0:
        a.setdefault('ramo_feriu', True) if a.get('ramo') else None
        if a.get('ramo') and _tem(a, 'bainha'):
            u = a['ramo']['usos']; d = _de(S, u.get('dele')) if u.get('dele') else None
            if not d or d['estado'] != 'pe' and _fundo(a):      # Firmada: um só por luta; no remate, caiu o seu, o próximo é o que ferir
                u['dele'] = e['nome']; L.diz(S, f"    {e['nome']} é o {'próximo de' if d else 'de'} {a['nome']}")
                if d:
                    for o in [x for x in S['L'] if x['lado'] != a['lado'] and x['estado'] == 'pe' and x is not e]: L._moral(S, o, 'ramo_bainha', cd=24)
    if _no_ferro(S, a, e):
        ew = L.arma_de(S, e)
        it = S['itens'].get(ew.get('item')) if ew else None
        if it and it.get('nome') != 'as mãos' and it['dur'][0] > 0:
            n = 8 if w.get('cat_dano') == 'impacto' or str(w.get('familia', '')) in ('maca', 'maça', 'martelo', 'malho') else 4
            n = max(n, -(-it['dur'][1] * n // (4 * TR.FERRO_PARTE[_fundo(a)])))      # a arma grande também cede
            medido = rm.pop('medido', None) == e['nome']
            if medido: n *= 2
            piso = max(1, it['dur'][1] // TR.FERRO_PISO); u = a['ramo']['usos']
            L._gasta(S, e, ew, max(0, min(n, it['dur'][0] - piso)))      # os golpes comem a arma só até o piso
            if (S['r'] >= TR.FERRO_RODADA or medido) and not u.get('partir'):      # o ponto fraco: UMA vez por luta se rola para partir
                u['partir'] = True
                if L.D.d(TR.FERRO_PARTIR[_fundo(a)]) == 1: _parte_o_ferro(S, a, e, ew, it)
                else: L.diz(S, f"    o ferro de {e['nome']} range e aguenta")
            if it['dur'][0]: L.diz(S, f"    o ferro de {e['nome']} fica em {it['dur'][0]} de {it['dur'][1]}")
    d = rm.get('duelo')
    if d and e['nome'] in (d['a'], d['b']) and a['nome'] not in (d['a'], d['b']): rm.pop('duelo'); L.diz(S, '    o duelo acabou: alguém de fora tocou um deles')      # só por feitiço ou por coisa do chão: golpe de fora não entra (duelo_barra)


@G.em('luta.cai', 55)
def _l_cai(S, e, dano):
    if not S.get('ramo_ha'): return False
    g = _guardiao(S, e)
    if not g or not _fundo(g) or g['ramo']['usos'].get('troca'): return False
    g['ramo']['usos']['troca'] = True; L = _L()
    L.diz(S, f"    {g['nome']} fica no lugar de {e['nome']}: cai quem guarda"); g['pv'] = 0; L._cai(S, g, 1)
    return True


@G.em('luta.caiu', 55)
def _l_caiu(S, e):
    if not S.get('ramo_ha'): return
    rm = S['ramo']
    d = rm.get('duelo'); L = _L()
    if d and e['nome'] == d['b'] and S['r'] <= d['ate'] and not rm.get('venceu'):
        a = _de(S, d['a'])
        if a and a['estado'] == 'pe' and e.get('agressor') == a['nome'] and _tem(a, 'praca') and _fundo(a):      # o remate: o vencido cai vivo, e os dele viram
            rm.pop('duelo'); rm['venceu'] = [a['nome'], e['nome']]
            if e['estado'] == 'caido' and not e.get('bicho'): e['morte'] = [3, e['morte'][1]]; e['sangra'] = None
            L.diz(S, f"    {a['nome']} venceu o desafio diante de todos" + (f": {e['nome']} cai vivo, e é de {a['nome']} o que se faz dele" if e['estado'] == 'caido' else ''))
            for o in [x for x in S['L'] if x['lado'] == e['lado'] and x['estado'] == 'pe']: L._moral(S, o, 'ramo_praca', cd=TR.PRACA_MORAL)


@G.em('luta.quebra', 55)
def _l_quebra(S, f, rende):
    if not S.get('ramo_ha'): return None
    dono = next((a for a in S['L'] if a['estado'] == 'pe' and a.get('ramo') and _tem(a, 'bainha') and a['ramo']['usos'].get('dele') == f['nome']), None)
    return 'fica' if dono else None


def _duelo(S):
    """o desafio que corre agora, ou None (acabou o prazo, ou caiu um dos dois)"""
    d = (S.get('ramo') or {}).get('duelo')
    return d if d and S['r'] <= d['ate'] and all((_de(S, n) or {}).get('estado') == 'pe' for n in (d['a'], d['b'])) else None


def duelo_barra(S, a, e):
    """(luta.golpe e as reações) enquanto o desafio corre, só os dois se batem: todo golpe de fora, e para fora, não sai"""
    d = _duelo(S); return bool(d) and {a['nome'], e['nome']} != {d['a'], d['b']}


def duelo_vence(S, a, e):
    """o golpe de a em e, dentro do desafio, é o de quem é da Praça no remate?"""
    d = _duelo(S); return bool(d) and a['nome'] == d['a'] and e['nome'] == d['b'] and _tem(a, 'praca') and _fundo(a)


@G.em('luta.recusa', 55)
def _l_recusa(S, f, ac):
    if not ac or not (f.get('ramo') or S.get('ramo_ha')): return None
    rm = S.get('ramo') or {}; t = ac[0]
    d = _duelo(S)
    if not d: rm.pop('duelo', None)
    elif t not in ('anda', 'fugir', 'guardar'):
        ini = {o['nome'] for o in S['L'] if o['lado'] != f['lado']}; mira = {n for n in (x.get('nome') if isinstance(x, dict) else x for x in ac[1:]) if isinstance(n, str)} & ini
        bate = t in ('golpe', 'atira', 'lanca', 'sopro')
        if f['nome'] not in (d['a'], d['b']):
            if bate or mira: return f"{f['nome']} não se mete: o desafio ainda corre"
        elif mira - {d['a'], d['b']}: return f"{f['nome']} só tem o desafiado até o desafio acabar"
    if not f.get('ramo'): return None
    if t == 'fugir':
        if _fecha_l(f, 'porta') and any(o is not f and o['lado'] == f['lado'] and o['estado'] == 'pe' for o in S['L']): return f"{f['nome']} não foge com um dos seus de pé"
        if _fecha_l(f, 'bainha'):
            o = _de(S, f['ramo']['usos'].get('dele'))
            if o and o['estado'] == 'pe': return f"{f['nome']} não larga o seu enquanto {o['nome']} estiver de pé"
    if t == 'golpe' and len(ac) > 1 and isinstance(ac[1], dict):
        e = ac[1]
        if _fecha_l(f, 'praca') and (e['estado'] != 'pe' or e.get('preso') or (S.get('surpresa') and S['r'] <= 1)): return f"{f['nome']} não golpeia quem não está de frente para ele"
        if (f['ramo'].get('remendou') == S['r']) and _fecha_l(f, 'arraial'): return f"{f['nome']} remendou nesta rodada: não golpeia"
    if t == 'guardar' and _fecha_l(f, 'de_um') and len(ac) > 1:
        n = ac[1]['nome'] if isinstance(ac[1], dict) else ac[1]
        if n != f['ramo'].get('alvo'): return f"{f['nome']} guarda um nome só"
    return None


@G.em('luta.encara', 55)
def _l_encara(S, f):
    """o desafiado e o desafiante vão um no outro, comandados ou não, por cima da ordem e de quem a cena pusera na mira"""
    d = (S.get('ramo') or {}).get('duelo') if S.get('ramo_ha') else None
    if not d or S['r'] > d['ate'] or f['nome'] not in (d['a'], d['b']): return None
    o = _de(S, d['b'] if f['nome'] == d['a'] else d['a'])
    return o['nome'] if o and o['estado'] == 'pe' else None


@G.em('luta.alvo', 55)
def _l_alvo(S, f, limpos):
    d = (S.get('ramo') or {}).get('duelo') if S.get('ramo_ha') else None
    if not d or f['nome'] not in (d['a'], d['b']): return None
    o = d['b'] if f['nome'] == d['a'] else d['a']
    return next((x for x in limpos if x[0]['nome'] == o), None)


def _acha_na_luta(S, nome, lado=None, gente_so=False):
    s = _sem(nome.strip())
    L = [o for o in S['L'] if o['estado'] == 'pe' and (lado is None or o['lado'] == lado) and (not gente_so or not o.get('bicho'))]
    x = [o for o in L if _sem(o['nome']) == s] or [o for o in L if _sem(o['nome']).startswith(s)]
    return x[0] if len(x) == 1 else None


def _ordem_poe(S, f, ac, diz):
    S['ordens'][f['nome']] = dict(acao='var', ac=ac, diz=diz)
    return ''


@G.em('luta.ordem', 36)
def _l_ordem(S, f, txt):
    t = ' '.join(txt.split()); s = _sem(t)
    if s == 'fincar pe' or s.startswith('fincar o pe'):
        if not _tem(f, 'porta'): sys.exit(f"fincar o pé é de quem é da Porta, e {f['nome']} não é. Nada mudou.")
        f['ramo']['finc'] = f['x']
        return f"{f['nome']} finca o pé (sem gastar ação)"
    if s.startswith('desafiar '):
        if not _tem(f, 'praca'): sys.exit(f"desafiar assim é de quem é da Praça, e {f['nome']} não é. Nada mudou.")
        o = _acha_na_luta(S, t[9:], gente_so=True)
        if not o or o['lado'] == f['lado']: sys.exit('não há esse inimigo de pé (e só se desafia gente). Nada mudou.')
        if not _antes_do_golpe(S) or f['ramo']['usos'].get('desafiou'): sys.exit('o desafio é antes do primeiro golpe, uma vez por luta. Nada mudou.')
        return _desafia(S, f, o) + ' (sem gastar ação)'
    if s.startswith('na arma de '):
        if not _tem(f, 'ferro_partido'): sys.exit(f"bater no ferro é do Ferro Partido, e {f['nome']} não é. Nada mudou.")
        o = _acha_na_luta(S, t[11:])
        if not o or o['lado'] == f['lado']: sys.exit('não há esse inimigo de pé. Nada mudou.')
        if o.get('bicho'): sys.exit(f"{o['nome']} não tem ferro: garra e dente não se quebram. Nada mudou.")
        if (f.get('arma') or {}).get('nome') in (None, 'as mãos'): sys.exit(f"com as mãos não se quebra ferro. Nada mudou.")
        f['ramo']['ferro'] = o['nome']; era = S['ordens'].get(f['nome']) or {}
        S['ordens'][f['nome']] = dict(acao='atacar', alvo=o['nome'], antes=era)
        return f"{f['nome']} vai no ferro de {o['nome']}: os golpes nele miram a arma"
    if s.startswith('medir o ferro de '):
        if not (_tem(f, 'ferro_partido') and _fundo(f)): sys.exit(f"medir o ferro é do remate do Ferro Partido. Nada mudou.")
        o = _acha_na_luta(S, t[17:])
        if not o or o.get('bicho') or o['lado'] == f['lado']: sys.exit('não há esse inimigo armado de pé. Nada mudou.')
        r = _ordem_poe(S, f, ('ramo', 'medir', o['nome']), 'medir o ferro de ' + o['nome'])
        f['ramo']['ferro'] = o['nome']; S['ordens'][f['nome']]['antes'] = dict(acao='atacar', alvo=o['nome'])      # medido, o golpe seguinte já vai no ferro dele
        return r
    if s.startswith('remendar o ferro de ') or s.startswith('remendar '):
        if not _tem(f, 'arraial'): sys.exit(f"remendar o ferro é do Arraial, e {f['nome']} não é. Nada mudou.")
        o = _acha_na_luta(S, t.split()[-1], lado=f['lado'])
        if not o: sys.exit('não há esse aliado de pé. Nada mudou.')
        if f['ramo']['usos'].get('remendo', 0) >= 3: sys.exit('três remendos por luta: já foram. Nada mudou.')
        if abs(o['x'] - f['x']) > 1: sys.exit(f"{o['nome']} está longe: é preciso estar colado. Nada mudou.")
        return _ordem_poe(S, f, ('ramo', 'remenda', o['nome']), 'remendar o ferro de ' + o['nome'])
    if _tem(f, 'bainha') and (f.get('ramo') or {}).get('fundo') != 'solto':
        w = s.split()
        if 'chapa' in w or w[:1] in (['amarrar'], ['tregua']) or s.startswith('aceitar rend'): sys.exit(f"{f['nome']} não poupa: a Bainha Seca não faz isso. Nada mudou.")
    return None


@G.em('luta.acao', 55)
def _l_acao(S, f, ac):
    if not ac or ac[0] != 'ramo' or not S.get('ramo_ha') or not f.get('ramo'): return False
    L = _L(); rm = S.setdefault('ramo', {}); que = ac[1]; o = _de(S, ac[2]) if len(ac) > 2 else None
    po = S['ordens'].get(f['nome'])
    if que != 'ferro' and po and list(po.get('ac') or []) == list(ac):      # a ordem que se faz uma vez sai: volta a de antes (fincado, segura onde está)
        S['ordens'][f['nome']] = dict(acao='segurar') if que == 'finca' else (po.get('antes') or {})
        if not S['ordens'][f['nome']]: S['ordens'].pop(f['nome'])
    if que == 'finca':
        f['ramo']['finc'] = f['x']; L.diz(S, f"  {f['nome']} finca o pé"); return True
    if not o or o['estado'] != 'pe': L.diz(S, f"  {f['nome']} não acha o alvo"); return True
    if que == 'medir':
        ew = L.arma_de(S, o); it = S['itens'].get(ew.get('item')) if ew else None
        L.diz(S, f"  {f['nome']} mede: a arma de {o['nome']} tem {it['dur'][0]} de {it['dur'][1]}" if it else f"  {o['nome']} não tem ferro")
        if it: rm['medido'] = o['nome']
        return True
    if que == 'remenda':
        import reacoes
        f['ramo']['usos']['remendo'] = f['ramo']['usos'].get('remendo', 0) + 1; f['ramo']['remendou'] = S['r']
        reacoes.racha(S, o, None, 0)
        chaves = [x.get('item') for x in [o.get('arma'), o.get('escudo')] + list((o.get('partes') or {}).values()) if x]
        pecas = [S['itens'][k] for k in chaves if k in S['itens'] and S['itens'][k].get('dur') and S['itens'][k]['dur'][0] < S['itens'][k]['dur'][1]]
        if pecas:
            it = min(pecas, key=lambda i: i['dur'][0] / max(1, i['dur'][1]))
            volta = it['dur'][0] == 0
            if volta and not (_fundo(f) and not f['ramo']['usos'].get('pos_de_pe')): L.diz(S, f"  a peça de {o['nome']} está quebrada demais"); return True
            if volta:
                f['ramo']['usos']['pos_de_pe'] = True; it['dur'][0] = min(3, it['dur'][1])
                g = (rm.get('guardadas') or {}).get(o['nome'])
                if g and g.get('item') == o['arma'].get('item'): o['arma'].update(g)
                rm.setdefault('volta_zero', []).append(next(k for k in chaves if S['itens'].get(k) is it))      # a chave DA LUTA: o luta.volta a zera antes de a durabilidade voltar ao Livro
            else: it['dur'][0] = min(it['dur'][1], it['dur'][0] + 4)
        L.diz(S, f"  {f['nome']} remenda o ferro de {o['nome']}"); return True
    return True


@G.em('luta.opcoes', 54)
def _l_opcoes(S, f):
    if not f.get('ramo'): return []
    ops = []; k = f['ramo']['k']; ini = [o for o in S['L'] if o['estado'] == 'pe' and o['lado'] != f['lado']]
    def op(nome, ordem, faz, preco='1 ação'): ops.append(dict(k=f'ramo/{k}', nome=nome, ordem=ordem, faz=faz, preco=preco, pode=True, porque=''))
    if _tem(f, 'porta') and f['ramo'].get('finc') != f['x']: op('fincar o pé', 'fincar pé', f'quem entrar colado a você para, e você tem +{TR.PORTA_DEF[_fundo(f)]} de Defesa enquanto não andar; quem atira em você acerta melhor (+2)', 'sem gastar ação')
    if _tem(f, 'praca') and _antes_do_golpe(S) and not f['ramo']['usos'].get('desafiou'):
        o = next((o for o in ini if not o.get('bicho')), None)
        if o: op('desafiar', f"desafiar {o['nome']}", f'se aceitar: os outros esperam e você tem +{TR.PRACA_ACERTO[_fundo(f)]} no acerto nele', 'sem gastar ação')
    if _tem(f, 'ferro_partido') and (f.get('arma') or {}).get('nome') not in (None, 'as mãos'):
        o = next((o for o in ini if not o.get('bicho')), None)
        if o: op('bater no ferro', f"na arma de {o['nome']}", 'os seus golpes nele comem também a arma', 'sem gastar ação')
        if o and _fundo(f): op('medir o ferro', f"medir o ferro de {o['nome']}", 'diz quanto o ferro dele aguenta; o golpe seguinte vai na arma e tira o dobro')
    if _tem(f, 'arraial') and f['ramo']['usos'].get('remendo', 0) < 3:
        o = next((o for o in S['L'] if o['estado'] == 'pe' and o['lado'] == f['lado'] and abs(o['x'] - f['x']) <= 1), None)
        if o: op('remendar', f"remendar o ferro de {o['nome']}", 'tira a racha, +4 numa peça')
    return ops


@G.em('luta.decide', 48)
def _l_decide(S, f, pagou):
    if not S.get('ramo_ha') or not f.get('ramo') or pagou: return None
    ini = [o for o in S['L'] if o['estado'] == 'pe' and o['lado'] != f['lado']]
    if not ini: return None
    if _tem(f, 'arraial') and f['ramo']['usos'].get('remendo', 0) < 3:
        for o in S['L']:
            if o['estado'] == 'pe' and o['lado'] == f['lado'] and abs(o['x'] - f['x']) <= 1 and (o.get('rx_racha') or any((S['itens'].get((x or {}).get('item')) or {}).get('dur', [9, 9])[0] <= 3 for x in [o.get('arma')])):
                return ('ramo', 'remenda', o['nome'])
    return None


@G.em('luta.ato', 55)
def _l_ato(S, f, ac):
    if not ac or ac[0] != 'ramo': return None
    return {'ferro': ('mira a arma', 'miram as armas'),
            'medir': ('olha os ferros', 'olham os ferros'), 'remenda': ('remenda o ferro', 'remendam')}.get(ac[1])


@G.em('luta.linha', 55)
def _l_linha(S, f):
    if not S.get('ramo_ha') or not f.get('ramo'): return []
    L = []
    if f['ramo'].get('finc') == f['x']: L.append('fincado')
    d = f['ramo']['usos'].get('dele')
    if d and (o := _de(S, d)) and o['estado'] == 'pe': L.append(f'o dele: {d}')
    du = S['ramo'].get('duelo')
    if du and f['nome'] in (du['a'], du['b']): L.append('no desafio')
    return L


@G.em('luta.volta', 55)
def _l_volta(E, S, f, pid, ja):
    if not G.vale(E): return []
    ef = []
    if S.get('ramo_ha') and f.get('ramo'):
        if _tem(f, 'bainha') and (f['ramo'].get('fundo') != 'solto') and f['estado'] == 'pe' and not f.get('ramo_feriu') and pid in E['gente'] and E['gente'][pid].get('jogador'):
            n = min(math.ceil(E['gente'][pid]['pv'] * 0.1), max(0, E['gente'][pid]['pv'] - 1))
            if n: ef.append(['pessoa', pid, 'pv', 'soma', -n])
        for k in (S['ramo'].get('volta_zero') or []):      # a peça posta de pé era sucata: volta quebrada (o fecho da luta grava a diferença das peças depois daqui)
            if k in S['itens']: S['itens'][k]['dur'][0] = 0
    if S.get('ramo_ha') and pid == estado.eu(E) and 'ferro_partido' in _lados(E['gente'][pid]):
        ids = [i for i, lado_ in (S.get('ramo') or {}).get('quebradas') or [] if lado_ == f['lado']]      # a que o seu lado partiu no ferro
        for b in S['L']:      # e a do outro lado que acabou a luta partida, quebrada como for
            x = S['itens'].get((b.get('arma') or {}).get('item')) or {}
            if b['lado'] != f['lado'] and not b.get('bicho') and x.get('dur') and x['dur'][0] <= 0: ids.append(x.get('id'))
        novas = [i for i in dict.fromkeys(ids) if i and i in E['itens']['itens']]      # a arma de quem só existe na cena não tem id: não se entrega, e não conta
        if novas: ef.append(poe('ramos/quebradas', dict(le(E, 'ramos/quebradas') or {}, **{i: hoje(E) for i in novas})))
    return ef + _rm('luta_volta', E, S, f, pid, ja + ef, vazio=[])


def armas_partidas(E, desde=None):
    """as armas partidas em luta com o personagem que ainda se podem entregar: estão no Livro e seguem quebradas"""
    I = E['itens']['itens']
    return [i for i, d in (le(E, 'ramos/quebradas') or {}).items() if i in I and I[i].get('dur') and I[i]['dur'][0] <= 0 and (desde is None or d >= desde)]


def _diz_partidas(E):
    return ' · '.join(f"{E['itens']['itens'][i]['nome']} (`ramos.py ferro {i} para PESSOA`)" for i in armas_partidas(E))


@G.em('luta.depois', 55)
def _l_depois(E, S):
    if not G.vale(E): return []
    L = []; eu = estado.eu(E)
    if S.get('ramo_ha') and eu and 'ferro_partido' in _lados(E['gente'][eu]):
        x = [i for i in armas_partidas(E, hoje(E)) if any(it.get('id') == i for it in S['itens'].values())]
        L = [f"{E['itens']['itens'][i]['nome']} partiu em luta com você: `ramos.py ferro {i} para PESSOA` a devolve à família, feita ferramenta." for i in x]
    return L + _rm('luta_depois', E, S, vazio=[])


# ================= a virada, a mesa, a entrada =================
def virada(E):
    if not G.vale(E): return []
    eu = estado.eu(E); d = hoje(E); L = []
    if eu and _vivo(E, eu):
        p = E['gente'][eu]
        b = _marca(p).get('barril')
        if b and b['ate'] < d:
            ap_s(E, 'variedade', [pm(eu, 'barril', None)], 'a água do barril passou', (eu,))
            L.append(f"a água do barril ({TR.AGUAS.get(b['k'], ('',))[0]}) passou: agora é água")
        _vira_fogo(E, eu, L)
        _vira_peca(E, eu, L)
        _vira_guarda(E, eu, L)
        for m in PARTES:      # a segunda leva: o que cada família faz no dia
            if hasattr(m, 'virada'):
                try: m.virada(E, eu, L)
                except SystemExit as x: ap_s.n += 1; ap_s.ultimo = str(x.code)
        if L: ap_s(E, 'variedade', [poe('ramos/recado', (le(E, 'ramos/recado') or [])[-2:] + [[d, x, 0] for x in L])], 'recado dos lados', (eu,))
    try: r = _rm('vira', E, vazio=[])
    except SystemExit as x: ap_s.n += 1; ap_s.ultimo = str(x.code); r = []
    return L + r


def _vira_fogo(E, eu, L):
    f = le(E, f'ramos/fogo/{eu}')
    if not f or not f.get('aceso') or not fecha(E, E['gente'][eu], 'fogo_so') or f.get('visto') == hoje(E): return      # o solto não deve nada ao fogo: ele não come nem apaga
    p = E['gente'][eu]; tem = p.get('carga', {}).get('carvão', 0); ef = []; novo = dict(f, visto=hoje(E))
    alguem = _vigia(E, eu, f)
    if alguem and tem > 0: ef.append(['pessoa', eu, 'carga.carvão', 'soma', -1])
    if not alguem or tem <= 0:
        novo['frio'] = f.get('frio', 0) + 1
        if novo['frio'] >= 2: novo.update(aceso=False, mem=[]); L.append(f"o seu fogo {estado.em(E, f['lid'])} apagou: duas noites " + ('sem carvão' if alguem else 'sem ninguém' if tem > 0 else 'sem ninguém e sem carvão') + '. A memória se foi')
        else: L.append(f"o seu fogo {estado.em(E, f['lid'])} passou a noite " + ('só' if not alguem else 'sem carvão') + ': mais uma e apaga')
    else: novo['frio'] = 0
    ap_s(E, 'variedade', [poe(f'ramos/fogo/{eu}', novo)] + ef, 'a noite do fogo', (eu,))


def _vira_peca(E, eu, L):
    p = E['gente'][eu]
    if not fecha(E, p, 'peca_so'): return
    folga = 3 if remate(E, eu, 'peca_so') else 1
    for o in _obra_aberta(E, eu):
        if not o.get('parou') and o.get('ramo_d') is not None and hoje(E) - o['ramo_d'] > folga:
            if ap_s(E, 'variedade', [['obra', o['id'], 'parou', 'poe', True], ['obra', o['id'], 'risco', 'poe', []]], 'a obra parou', (eu,)) is not None:
                L.append(f"a obra {o['id']} parou um dia: os riscos somem e o Processo perde 4")


def _vira_guarda(E, eu, L):
    """de Um Só: dormir a mais de 1 estrada do nome por mais de 3 noites é falta"""
    p = E['gente'][eu]; m = atual(E, eu)
    if not fecha(E, p, 'de_um') or not m.get('alvo') or not _vivo(E, m['alvo']) or m.get('visto') == hoje(E): return
    d = _rm('_dist', E, p['lugar'], E['gente'][m['alvo']]['lugar'], vazio=9)
    n = m.get('longe', 0) + 1 if d > 1 else 0
    ef = [poe_ramo(eu, dict(m, longe=n, visto=hoje(E)))]
    if n == 3: L.append(f"há três noites você dorme longe de {_nome(E, m['alvo'])}: mais uma é falta")
    if n == 4: ef += _rm('quebra_ef', E, eu, 'de_um', 'dormiu longe de quem guarda', ef, vazio=[]); L.append('quatro noites longe: falta no dever')
    ap_s(E, 'variedade', ef, 'a guarda à distância', (eu,))


def mesa(E):
    if not G.vale(E): return []
    eu = estado.eu(E)
    if not eu: return []
    L = [t for d, t, _ in (le(E, 'ramos/recado') or []) if hoje(E) - d <= 1]
    L += list(_rm('mesa', E, vazio=[]))
    if not L: return []
    t = ' · '.join(L)
    while len(t.encode()) > 250: t = t[:-2] + '…'
    return [t]


def voce(E):
    if not G.vale(E): return []
    eu = estado.eu(E)
    k = lado(E['gente'][eu]) if eu else None
    return [f"lado: {TR.LADOS[k]['nome']}" + (' (dorme)' if dorme_por(E, eu, k) else '')] if k else []


def retomar(E): return voce(E)


def so_mestre(E): return _rm('mestre', E, vazio=[]) if G.vale(E) else []


def efeitos_entrada(E):
    ef = [poe('ramos/desde', hoje(E)), poe('ramos/moldes', {})]
    eu = estado.eu(E)
    if eu:
        obras = [it for it in E['itens']['itens'].values() if it.get('feito_por') == eu]
        if obras: ef.append(poe(f'ramos/conta/{eu}', {'obra_mesmo_fogo': {(E['gente'][eu].get('marca') or {}).get('oficina_propria') or E['gente'][eu].get('lugar'): min(4, len(obras))}}))
    return [('entrada', ef, '(segredo do Mestre) os lados contam daqui', None)] + list(_rm('entrada', E, vazio=[]))


# ================= o comando =================
SO_MESTRE = ('viu', 'mestre')


def _todos():
    C = dict(getattr(RM, 'COMANDOS', {}) or {}) if RM else {}
    C.update(ver=c_ver, escolhe=c_escolhe, plena=c_plena, agua=c_agua, retempera=c_retempera, fogo=c_fogo, risca=c_risca, fila=c_fila, arraial=c_arraial, ferro=c_ferro, guarda=c_guarda)
    for m in PARTES: C.update(getattr(m, 'COMANDOS', {}))
    return C


@G.na_tela
def comando(a):
    a = list(a)
    if not a: print(__doc__); return
    cmd, resto = a[0], a[1:]
    E = estado.carrega(); C = _todos()
    if not G.vale(E): sys.exit('isso ainda não existe neste mundo. Nada mudou.')
    if cmd not in C: sys.exit(f'não há esse comando: {", ".join(sorted(x for x in C if x not in SO_MESTRE))}. Nada mudou.')
    eu = estado.eu(E)
    if not eu or not _vivo(E, eu): sys.exit('não há personagem vivo em jogo. Nada mudou.')
    try: out = C[cmd](E, eu, resto, {})
    except SystemExit as nao:
        t = nao.code if isinstance(nao.code, str) else ''
        if not t or t.rstrip().endswith('Nada mudou.'): raise
        sys.exit(t.rstrip().rstrip('.') + '. Nada mudou.')
    estado.grava(E); print(out)


# a segunda leva: cada módulo pendura os próprios pontos ao ser importado, e traz COMANDOS
PARTES = []
if __name__ != '__main__':
    import importlib
    for _n in TR.MODULOS:
        try: PARTES.append(importlib.import_module(_n))
        except ModuleNotFoundError as e:
            if e.name != _n: raise


if __name__ == '__main__':
    import ramos
    ramos.comando(sys.argv[1:])
