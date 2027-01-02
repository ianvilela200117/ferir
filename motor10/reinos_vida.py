#!/usr/bin/env python3
"""reinos_vida.py — MOTOR 10, A ETAPA DA VARIEDADE, OS REINOS (área 12): A VIDA. O que se pode virar, as pontes, a cidade que acorda e dorme, passar o proibido, a matéria própria. Não está em MODULOS: reinos.py o importa e chama.

O desenho: projeto/etapa_variedade/areas/12_reinos.md, seções 13, 14, 15 e 19. As tabelas: tabelas_reinos_vida.py. A regra em texto: projeto/etapa_variedade/regras/12_reinos_vida.md. A prova: provas_reinos_vida.py.

O QUE AS OUTRAS PARTES CHAMAM DAQUI:
  procura(E, pid, r, g, por)        → efeitos: fica procurado (a pena nunca desce por aqui)      prende(E, pid, r, g, por, onde=None, dias=None) → efeitos: fica detido
  perdoa(E, pid, r)                 → efeitos: um grau a menos, e a expulsão cai                 expulsa(E, pid, r) → efeitos
  cidadao(E, pid, r)                → é da terra? (quem nasceu lá, ou jurou)                      natural(E, pid, r) → nasceu lá
  da_terra(E, pid, lid, selo, como) → efeitos: a casa `selo` lhe oferece terra em lid (ele escolhe a tenência com `terra`)       resgata_terra(E, pid, selo) → efeitos: o selo novo confirma
  escondeu(E, pid, r, k)            → a carga k já passou escondida (ou paga) desta vez: a revista não a vê
  borda(E, r) · abre_ponte(E, r) · acorda(E, cid) · dorme(E, lid) → linhas; aplicam o evento deles
AS MARCAS (todas em marca., e só nascem depois de um ato): cidadania, procurado, senhorio, detido, expulso (o desenho, §2), mais: estada {r: dict(desde, multa)} (em que reino está, desde quando) · passagem {r: dia} (o direito de seguir da ponte
para dentro) · retido {r: dict(com, itens, carga)} (o que ficou guardado na ponte) · passou {r: dict(itens, corpo)} · direito_terra [..] · cacador {...} · fiador {PID: dia} · noites_mar n"""
import sys
import ganchos as G
import tabelas_reinos as TR
import tabelas_reinos_vida as V
import reinos as R



# ---------- ler ----------
def _dia(E): return E['relogio']['dia']
def _m(E, pid, k, d=None):
    x = (E['gente'][pid].get('marca') or {}).get(k); return x if x is not None else d
def _poe(pid, k, v): return ['pessoa', pid, 'marca.' + k, 'poe', v]
def _com(E, pid, k, r, v):
    """o efeito que troca só a entrada r da marca k (v None: some)"""
    d = {a: b for a, b in (_m(E, pid, k) or {}).items() if a != r}
    if v is not None: d[r] = v
    return _poe(pid, k, d or None)
def _vivo(E, k): return k in E['gente'] and E['gente'][k].get('estado') == 'vivo'
def _nome(E, k): return E['gente'][k]['nome'] if k in E['gente'] else str(k)
def _cap(t): return t[0].upper() + t[1:] if t else t
def _nota(E, *L):
    x = [y for y in L if y]
    if x: E['turno'].setdefault('notas', []).extend(x)
def _aqui(E, lid): return [k for k, p in E['gente'].items() if p.get('estado') == 'vivo' and p.get('lugar') == lid and not p.get('jogador')]
def _manda(E, lid): L = _aqui(E, lid); return next((k for q in ('capitão', 'senhor', 'guarda', 'mestre de guilda') for k in L if E['gente'][k].get('papel') == q), None)      # quem responde pela lei neste lugar
def _acesa(E, lid): return bool((E['lugares'].get(lid) or {}).get('pop'))
def _povo(E): return [k for k, l in E['lugares'].items() if l.get('tipo') == 'vila' and not l.get('fora') and l.get('reino') not in R.IDS and l.get('pop')]


def borda(E, r):
    """a vila de Belogar que faz fronteira com o reino r. Num mundo que não tem a da tabela, uma vila de lá, sempre a mesma, e uma por reino"""
    if R.borda(r) in E['lugares']: return R.borda(r)
    L = sorted(k for k in _povo(E) if k not in [R.borda(x) for x in R.IDS]); import estado
    if not L: L = sorted(k for k, l in E['lugares'].items() if l.get('pop') and l.get('reino') not in R.IDS)
    if not L: return None
    estado.sorte_fixa(E, 'reinos|bordas').shuffle(L); return L[R.IDS.index(r) % len(L)]


def natural(E, pid, r):
    n = _m(E, pid, 'de_reino') or R.HOJE; return n == r and not ((_m(E, pid, 'cidadania') or {}).get(r) or {}).get('perdeu')
def cidadao(E, pid, r): c = (_m(E, pid, 'cidadania') or {}).get(r); return natural(E, pid, r) or bool(c and not c.get('perdeu'))
def _preso_ao_no(E, pid, r): f = getattr(R.parte('leis'), 'executado', None); return bool(r == 'r_quitania' and f and f(E, pid))      # quem ainda deve do que se executou: o nome não se limpa, nem com o ano, nem com serviço
def grau(E, pid, r): return ((_m(E, pid, 'procurado') or {}).get(r) or {}).get('g', 0)
def escondeu(E, pid, r, k): return k in (((_m(E, pid, 'passou') or {}).get(r) or {}).get('itens') or [])
def acolhe(E, pid, r):
    """r está em fecho (ou em guerra) com quem procura esta pessoa: recebe-a sem ponte"""
    return any(x['g'] >= 2 and q != r and R.estado_par(E, r, q) in ('fecho', 'guerra') for q, x in (_m(E, pid, 'procurado') or {}).items())
def deve(E, pid, r='r_quitania'):
    """o que ele deve no cordão, com o juro: a conta é de reinos_leis"""
    f = getattr(R.parte('leis'), 'deve', None); return f(E, pid) if f else sum((x.get('valor') or 0) + (x.get('juros') or 0) for x in (_m(E, pid, 'nos') or {}).values() if isinstance(x, dict))


# ==================== O QUE SE PODE VIRAR ====================
def procura(E, pid, r, g, por, premio=None):
    """efeitos: a pessoa fica procurada no reino r, no grau g (ou no que já tinha, se maior). No 3 há prêmio"""
    import estado
    d = _dia(E); x = (_m(E, pid, 'procurado') or {}).get(r) or {}; g = max(1, min(3, max(int(g), x.get('g', 0)))); n = x.get('premio')
    if g == 3 and not n: n = premio or estado.sorte(E, f'reinos|premio|{pid}|{r}').randrange(V.PROCURADO['premio'][0], V.PROCURADO['premio'][1] + 1, 25)
    return [_com(E, pid, 'procurado', r, dict(g=g, por=por, desde=d, **({'premio': n} if g == 3 else {})))]


def perdoa(E, pid, r):
    x = (_m(E, pid, 'procurado') or {}).get(r); ef = []
    if x: ef.append(_com(E, pid, 'procurado', r, dict(g=x['g'] - 1, por=x.get('por'), desde=_dia(E)) if x['g'] > 1 else None))
    if (_m(E, pid, 'expulso') or {}).get(r): ef.append(_com(E, pid, 'expulso', r, None))
    return ef


def expulsa(E, pid, r): return [_com(E, pid, 'expulso', r, _dia(E))]


def prende(E, pid, r, g, por, onde=None, dias=None):
    """efeitos: a pessoa fica detida onde está. A cela de verdade (graus 2 e 3) é da área 15, `tramas.prende`; sem ela, tudo vale como grau 1: não parte, mas fala e forja ali"""
    onde = onde or E['gente'][pid]['lugar']; g = max(1, min(3, int(g)))
    try: import tramas
    except ModuleNotFoundError as e:
        if e.name != 'tramas': raise
        tramas = None
    if tramas and hasattr(tramas, 'prende'):
        x = tramas.prende(E, pid, onde, g, por)
        return x if isinstance(x, list) else []             # a que grava sozinha devolve outra coisa: nada a somar
    return [_poe(pid, 'detido', dict(r=r, onde=onde, ate=_dia(E) + (dias or V.DETIDO['dias'][g]), por=por, g=g, desde=_dia(E)))]


def _detido(E, pid):
    """a detenção que é desta parte (a da área 15 tem `com` ou `viu`: ela a guarda)"""
    x = _m(E, pid, 'detido'); return x if isinstance(x, dict) and x.get('r') and 'viu' not in x else None
def _guardado(E, pid):      # (variedade)
    """detido de qualquer jeito: o desta parte (grau 1), ou a cela de verdade (graus 2 e 3), que é de `tramas.py cela`"""
    x = _m(E, pid, 'detido'); return x if isinstance(x, dict) and x.get('r') else None
def detido_diz(E, pid):      # (variedade)
    """a linha de quem acaba de ficar detido, com o comando que vale para aquela prisão. Sem detenção (o fiador entrou por ele, a pena virou multa): vazio"""
    import estado
    x = _guardado(E, pid)
    if not x: return ''
    a = f", até o Dia {x['ate']}" if x.get('ate') else ''
    if 'viu' in x: return f"Fica na cela {estado.de(E, x['onde'])}{a}: a oferta do senhor, a fuga e a pena estão em `tramas.py cela`."
    return f"Fica detido{a}: por fiador, por fuga ou pela pena (`reinos.py solta`)."


def _fecha_corda(E, x):
    """quem sai da prisão por outra porta não tem mais o que responder ao pedido da corda"""
    f = getattr(R.parte('leis'), '_fecha', None); return f(E, x.get('cx'), 'c') if f else []


def _expulso(E, pid):
    """{reino: (o dia até o qual sai, está lá dentro)} de quem ainda está expulso"""
    aqui = R.de(E, pid); return {r: (e + V.EXPULSO_SAI, aqui == r) for r, e in (_m(E, pid, 'expulso') or {}).items() if _dia(E) - e < V.EXPULSO_DIAS}
def _expulso_anda(E, pid):
    """o ano que acaba tira a marca; quem fica além dos 7 dias passa a ser procurado, com aviso. Preso, ou atrás da Porta fechada, os dias não contam contra ele"""
    import estado
    d = _dia(E); f = getattr(R.parte('leis'), 'porta_fechada', None)
    for r, e in list((_m(E, pid, 'expulso') or {}).items()):
        n = d - e - V.EXPULSO_SAI - 1
        if d - e >= V.EXPULSO_DIAS: estado.aplica(E, 'reino', [_com(E, pid, 'expulso', r, None)], quem=[pid], texto=f"um ano depois, {_nome(E, pid)} já pode voltar {R.nome_a(E, r)}")
        elif n >= 0 and n % V.EXPULSO_CADA == 0 and R.de(E, pid) == r and not _guardado(E, pid) and grau(E, pid, r) < 1 and not (r == 'r_grundar' and f and f(E)):
            estado.aplica(E, 'reino', procura(E, pid, r, 1, 'expulso'), quem=[pid], texto=f"{_nome(E, pid)} foi expulso {R.nome_de(E, r)}, e ficou: o nome entra na lista")
            if E['gente'][pid].get('jogador'): _nota(E, f"Expulso {R.nome_de(E, r)}, e ainda lá: o nome dele entrou na lista, com {R.pena(1)}.")


def _solta(E, pid, como):
    import estado
    x = _detido(E, pid); ef = [_poe(pid, 'detido', None)] + _fecha_corda(E, x); pr = (_m(E, pid, 'procurado') or {}).get(x['r'])
    if pr: ef.append(_com(E, pid, 'procurado', x['r'], None))      # quem cumpriu a pena está limpo naquele reino
    if x['g'] >= 3 and x['r'] in R.IDS and not cidadao(E, pid, x['r']): ef += expulsa(E, pid, x['r']); como += f", e é expulso {R.nome_de(E, x['r'])} por um ano: tem {V.EXPULSO_SAI} dias para sair"      # o forasteiro que cumpre a pena maior sai limpo, e não volta tão cedo
    estado.aplica(E, 'reino', ef, onde=E['gente'][pid]['lugar'], quem=[pid], texto=f"{_nome(E, pid)} sai solto {estado.de(E, x['onde'])}: {como}"); __import__('caixa').quita(E)


def _cobra_multa(E, pid, lid, r):
    """grau 1: 30 de prata ao chegar, uma vez por visita (em Belogar, uma a cada 28 dias)"""
    import estado
    e = dict((_m(E, pid, 'estada') or {}).get(r) or dict(desde=_dia(E))); u = e.get('multa')
    if grau(E, pid, r) < 1 or u is not None and (r != R.HOJE or _dia(E) - u < V.PROCURADO['caca']): return []
    n = min(V.PROCURADO['multa'], E['gente'][pid]['moedas']); e['multa'] = _dia(E)
    estado.aplica(E, 'reino', [_com(E, pid, 'estada', r, e)] + ([['pessoa', pid, 'moedas', 'soma', -n], ['estoque', lid, 'prata', 'soma', n]] if n else []), onde=lid, quem=[pid], texto=f"{_nome(E, pid)} é procurado {estado.em(E, lid)}: paga {n} de prata na chegada")
    return [f"O seu nome está na lista daqui ({R.pena(grau(E, pid, r))}): {n} de prata na chegada, uma vez por visita." + (' A bolsa não dava para mais.' if n < V.PROCURADO['multa'] else '')]


# ---------- a cidadania ----------
def _dever(c): return c.get('deve') or 0
def _testemunha(E, lid, r):
    """quem responde por ele em Orvália: gente dali de tom 3 (a Mesa, ou o mago da terra), presente"""
    return [k for k in _aqui(E, lid) if (_m(E, k, 'de_reino') == r) and ((TR.GENTE.get(k) or {}).get('tom', 0) >= 3 or E['gente'][k].get('papel') == 'mago')]
def _nome_na_pedra(E, pid): return bool(_m(E, pid, 'nome_pedra'))


def _pode_jurar(E, pid, r):
    """(o que falta para jurar, '' se nada; com quem). O que falta vai à tela"""
    import gente
    lid = E['gente'][pid]['lugar']; C = V.CIDADAO; p = E['gente'][pid]
    if r == 'r_orvalia':
        g = (_m(E, pid, 'tom') or {}).get('g', 0); T = _testemunha(E, lid, r); q = next((k for k in T if gente.opiniao(E, k, pid)[0] >= C['opiniao']), None)
        if g < C['tom']: return f"pede tom {C['tom']}, e o seu é {g} (`reinos.py tom FEITIÇO`)", None
        return ('', q) if q else ('pede alguém de tom 3 que responda por ele: ' + (f"aqui há {', '.join(_nome(E, k) for k in T)}, e a opinião tem de ser {C['opiniao']} ou mais" if T else 'aqui não há ninguém'), None)
    if r == 'r_quitania':
        n = getattr(R.parte('leis'), 'firme', deve)(E, pid); return ('', None) if n >= C['deve'] else (f"cidadão é quem deve {C['deve']} ou mais, sem contar o que já se executou: ele deve {n}", None)
    if r == 'r_grundar': return ('', None) if _nome_na_pedra(E, pid) else ('pede o nome na pedra: uma peça que aguente o Toque', None)
    if r == 'r_mares':
        n = _m(E, pid, 'noites_mar', 0); return ('', None) if n >= C['noites'] else (f"é da água quem dormiu {C['noites']} noites nas Marés e puxou corda: ele dormiu {n}", None)
    q = _manda(E, lid); n = (_m(E, pid, 'servicos') or {}).get(r, 0)
    return ('', q) if n >= C['servicos'] * C['muro'] else (f"de fora, pede {C['servicos']} serviços a um capitão ou senhor (cada um, 3 dias de muro: `reinos.py jura belogar muro`): fez {n // C['muro']}", q)


def _bloco_de_muro(E, pid, lid, texto):
    """um dia de muro: 3 blocos pesados. Devolve (quantos fez, a frase se parou)"""
    import ato
    n, pq = ato.passa(E, pid, 3, 'trabalhar', esforco='pesado', texto=texto); return n, pq


def jura(E, pid, a):
    """jura REINO: vira cidadão (ou escolhe entre dois) · jura REINO prata|muro|ITEM: paga o dever de 90 dias · jura REINO limpa: três dias de serviço ao capitão baixam a pena de procurado (prêmio, cartaz, aviso, limpo) · jura REINO contesta: leva a acusação a quem manda"""
    import estado, gente
    if not a: return _meus_papeis(E, pid)
    p = estado.presente(E, pid, 'jurar'); lid = p['lugar']; C = V.CIDADAO; d = _dia(E)
    o_que = None; r = R.rid(' '.join(a))
    if not r and len(a) > 1: r = R.rid(' '.join(a[:-1])); o_que = a[-1].lower()
    if not r or not R.ouvido(E, pid, r): sys.exit(f"\"{' '.join(a)}\"? Esse nome ele ainda não ouviu. Uso: jura REINO [prata|muro|limpa|contesta|ITEM]. Nada mudou.")
    nm = R.nome(E, r); cid = (_m(E, pid, 'cidadania') or {}).get(r) or {}
    if R.reino_de(E, lid) != r: sys.exit(f"isso se faz {R.nome_em(E, r)}, e {p['nome']} está {estado.em(E, lid)}. Nada mudou.")
    if o_que == 'limpa': return _limpa(E, pid, r, lid)
    if o_que == 'contesta': return _contesta(E, pid, r, lid)
    if o_que == 'muro' and not cidadao(E, pid, r) and r == R.HOJE:
        q = _manda(E, lid) or sys.exit(f"{estado.em(E, lid)} não há capitão nem senhor a quem servir. Nada mudou."); n, pq = _bloco_de_muro(E, pid, lid, f"{p['nome']} serve no muro {estado.de(E, lid)}")
        s = dict(_m(E, pid, 'servicos') or {}); s[r] = s.get(r, 0) + n; estado.aplica(E, 'servico', [_poe(pid, 'servicos', s)], onde=lid, quem=[pid, q], texto=f"{_nome(E, q)} conta o serviço de {p['nome']}")
        return f"{p['nome']} serve {estado.tantos(n, 'bloco')}: {s[r]} de {C['servicos'] * C['muro']}." + (f' PAROU: {pq}' if pq else '')
    if o_que: return _paga_dever(E, pid, r, lid, cid, o_que)
    if _m(E, pid, 'escolhe') and r in _m(E, pid, 'escolhe')['entre']:
        out = next(x for x in _m(E, pid, 'escolhe')['entre'] if x != r)
        estado.aplica(E, 'reino', [_perde_cid(E, pid, out), _poe(pid, 'escolhe', None)], onde=lid, quem=[pid], texto=f"{p['nome']} escolhe {nm} diante de todos")
        return f"{p['nome']} escolheu: é {R.nome_de(E, r)}, e deixa de ser {R.nome_de(E, out)}."
    if cidadao(E, pid, r): return f"{p['nome']} já é {R.nome_de(E, r)}." + (f" O próximo dever: Dia {cid['deve']}." if cid.get('deve') else ' (nasceu aqui: nada se jura)')
    falta, q = _pode_jurar(E, pid, r)
    if falta: sys.exit(f"{nm}: {falta}. Nada mudou.")
    if r == 'r_mares':
        import ato
        if (E['turno'].get('dados') is not None) and ato.passa(E, pid, 1, 'trabalhar', esforco='pesado', texto=f"{p['nome']} puxa corda no cais")[0] < 1: return 'Não chegou a puxar a corda: o corpo parou antes.'
    como = {'r_orvalia': f"{_nome(E, q)} respondeu por ele" if q else 'tom', 'r_quitania': 'deve, logo é', 'r_grundar': 'o nome na pedra', 'r_mares': 'dormiu 28 noites e puxou corda'}.get(r, 'três serviços')
    ef = [_com(E, pid, 'cidadania', r, dict(desde=d, como=como, deve=None if r in ('r_grundar', 'r_mares', R.HOJE) else d + C['cada'], faltas=0))] + (gente.lembra(E, q, pid, 'jurou, e eu respondi por ele', 1) if q else [])
    estado.aplica(E, 'reino', ef, onde=lid, quem=[pid] + ([q] if q else []), texto=f"{p['nome']} jura: é {R.nome_de(E, r)} ({como})")
    return f"{p['nome']} é {R.nome_de(E, r)}: {como}. Não paga ponte, é julgado antes de punido, e o que é Taxado sai a preço de casa." + (f" O que cobra: até o Dia {d + C['cada']}, e a cada {C['cada']} dias, uma peça Incomum ou melhor, 3 dias de muro ou {C['prata']} de prata; dois deveres faltados, e deixa de ser." if r not in ('r_grundar', 'r_mares', R.HOJE) else '')


def _perde_cid(E, pid, r):
    c = dict((_m(E, pid, 'cidadania') or {}).get(r) or {}); nasceu = (_m(E, pid, 'de_reino') or R.HOJE) == r
    return _com(E, pid, 'cidadania', r, dict(c, perdeu=_dia(E)) if nasceu else None)      # quem nasceu lá não deixa de ter nascido: perde o que o nome dava


def _paga_dever(E, pid, r, lid, cid, o_que):
    import estado
    p = E['gente'][pid]; C = V.CIDADAO; d = _dia(E)
    if not cid or cid.get('perdeu') or not cid.get('deve'): sys.exit(f"{p['nome']} não tem dever nenhum {R.nome_em(E, r)}. Nada mudou.")
    if cid['deve'] - d > C['avisa'] : sys.exit(f"o dever vence no Dia {cid['deve']}: recebe-se dele nos {C['avisa']} dias antes. Nada mudou.")
    novo = dict(cid, deve=cid['deve'] + C['cada'], muro=0); novo.pop('chamado', None)
    if o_que == 'prata':
        if p['moedas'] < C['prata']: sys.exit(f"o dever em prata é {C['prata']}, e {p['nome']} tem {p['moedas']}. Nada mudou.")
        ef = [['pessoa', pid, 'moedas', 'soma', -C['prata']], ['estoque', lid, 'prata', 'soma', C['prata']]]; t = f"{C['prata']} de prata"
    elif o_que == 'nome' and __import__('ganchos').vale(E) and __import__('ramos_mundo').paga_cidadao(E, pid):      # (variedade)
        ef = __import__('ramos_mundo').usa_cidadao_ef(E, pid); t = 'o dever do lado, feito em nome da cidade'      # (variedade)
    elif o_que == 'muro':
        n, pq = _bloco_de_muro(E, pid, lid, f"{p['nome']} serve no muro {estado.de(E, lid)}"); m = cid.get('muro', 0) + n
        if m < C['muro']:
            estado.aplica(E, 'servico', [_com(E, pid, 'cidadania', r, dict(cid, muro=m))], onde=lid, quem=[pid], texto=f"{p['nome']} cumpre {m} de {C['muro']} blocos do dever")
            return f"{p['nome']} serve {estado.tantos(n, 'bloco')}: {m} de {C['muro']} do dever." + (f' PAROU: {pq}' if pq else '')
        ef = []; t = '3 dias de muro'
    else:
        it = E['itens']['itens'].get(o_que) or sys.exit(f'"{o_que}" não serve de dever: use prata, muro, ou o número de uma peça sua (ato.py pecas). Nada mudou.')
        if it.get('dono') == pid: R.livre(E, pid, o_que)
        if it.get('dono') != pid or it.get('tipo') not in ('arma', 'armadura', 'escudo', 'foco', 'ferramenta', 'amuleto') or it['cat'] < C['peca'] or it['dur'][0] <= 0: sys.exit(f"o dever pede uma peça sua, inteira, Incomum ou melhor. Nada mudou.")
        q = _manda(E, lid); ef = [['item', o_que, 'dono', 'poe', None], ['item', o_que, 'onde', 'poe', lid]] if not q else [['item', o_que, 'dono', 'poe', q]]; ef.append(['item', o_que, 'historia', 'junta', f"Dia {d}: {p['nome']} entregou, pelo dever de cidadão"]); t = it['nome'] + (f", que fica com {_nome(E, q)}" if q else '')
    estado.aplica(E, 'servico', ef + [_com(E, pid, 'cidadania', r, novo)], onde=lid, quem=[pid], texto=f"{p['nome']} paga o dever de cidadão {R.nome_a(E, r)}: {t}")
    return f"Dever pago {R.nome_a(E, r)}: {t}. O próximo: Dia {novo['deve']}."


def _limpa(E, pid, r, lid):
    """o serviço a um capitão: 3 dias, e um grau a menos; uma vez a cada 90"""
    import estado, gente
    p = E['gente'][pid]; P = V.PROCURADO; x = (_m(E, pid, 'procurado') or {}).get(r) or sys.exit(f"{p['nome']} não é procurado aqui. Nada mudou."); d = _dia(E)
    q = _manda(E, lid) or sys.exit(f"{estado.em(E, lid)} não há capitão nem senhor a quem servir. Nada mudou.")
    if _preso_ao_no(E, pid, r): sys.exit(f"{_nome(E, q)} aponta o cordão: enquanto {p['nome']} dever do que se executou, serviço nenhum lhe limpa o nome (`reinos.py no`). Nada mudou.")
    if x.get('serviu') and d - x['serviu'] < P['servico']: sys.exit(f"{_nome(E, q)} já aceitou um serviço dele: outro, só do Dia {x['serviu'] + P['servico']} em diante. Nada mudou.")
    n, pq = _bloco_de_muro(E, pid, lid, f"{p['nome']} serve {_nome(E, q)} para limpar o nome"); m = x.get('limpa', 0) + n
    if m < P['blocos']:
        estado.aplica(E, 'servico', [_com(E, pid, 'procurado', r, dict(x, limpa=m))], onde=lid, quem=[pid, q], texto=f"{p['nome']} cumpre {m} de {P['blocos']} blocos a {_nome(E, q)}")
        return f"{p['nome']} serve {estado.tantos(n, 'bloco')}: {m} de {P['blocos']}." + (f' PAROU: {pq}' if pq else '')
    y = dict(g=x['g'] - 1, por=x.get('por'), desde=d, serviu=d) if x['g'] > 1 else None
    estado.aplica(E, 'servico', [_com(E, pid, 'procurado', r, y)] + ([_com(E, pid, 'expulso', r, None)] if not y and (_m(E, pid, 'expulso') or {}).get(r) else []) + gente.lembra(E, q, pid, 'serviu três dias para limpar o nome', 1), onde=lid, quem=[pid, q], texto=f"{_nome(E, q)} risca um pouco do nome de {p['nome']}")
    return f"{_nome(E, q)} dá o serviço por feito: " + (R.pena_desce(x['g']) + '.' if y else 'o nome dele está limpo aqui.')


def acusa(E, pid, r, g, por):
    """efeitos de acusar alguém: o cidadão é JULGADO antes de punido (tem 14 dias para contestar), e o de fora é punido já"""
    if not cidadao(E, pid, r) or r == R.HOJE and not E['gente'][pid].get('jogador'): return procura(E, pid, r, g, por)
    return [_com(E, pid, 'acusado', r, dict(g=max(int(g), ((_m(E, pid, 'acusado') or {}).get(r) or {}).get('g', 0)), por=por, ate=_dia(E) + V.CIDADAO['escolhe']))]


def _contesta(E, pid, r, lid):
    """a prova se contesta na fala: a conta vai à mesa, e o mesmo comando, dito outra vez, rola"""
    import estado, fala
    x = (_m(E, pid, 'acusado') or {}).get(r) or sys.exit(f"ninguém acusa {_nome(E, pid)} de nada aqui (o cidadão contesta antes da pena; o de fora serve: `reinos.py jura REINO limpa`). Nada mudou.")
    q = _manda(E, lid) or sys.exit(f"{estado.em(E, lid)} não há quem julgue. Nada mudou.")
    deg = 'medio' if x['g'] == 1 else 'grande'; ch = fala._chave('pede', q, fala.degrau_de(deg), 'firme', '', False)
    v = E['turno'].get('fala_vista') or {}
    if v.get('chave') != ch or (v.get('dia'), v.get('bloco')) != (_dia(E), E['relogio']['bloco']): return fala.conta_pedido(E, pid, q, deg) + f"\n  Para rolar: `reinos.py jura {r[2:]} contesta` outra vez, neste bloco. Perdeu: fica procurado, com {R.pena(x['g'])}."
    limpa = [_com(E, pid, 'acusado', r, None)]; res, t = fala.pede(E, pid, q, deg, 'que a acusação não se sustenta', efeitos_bem=limpa, efeitos_preco=limpa, chave=ch, preco_diz=f"{V.PROCURADO['multa']} de prata de custas" if E['gente'][pid]['moedas'] >= V.PROCURADO['multa'] else None)
    if res['faixa'] == 'preco':
        n = min(V.PROCURADO['multa'], E['gente'][pid]['moedas'])
        if n: estado.aplica(E, 'reino', [['pessoa', pid, 'moedas', 'soma', -n], ['estoque', lid, 'prata', 'soma', n]], onde=lid, quem=[pid], texto=f"{_nome(E, pid)} paga {n} de prata de custas")
    if not res['ganhou']: estado.aplica(E, 'reino', limpa + procura(E, pid, r, x['g'], x['por']), onde=lid, quem=[pid], texto=f"a acusação contra {_nome(E, pid)} fica de pé")
    return t + ('\n  A acusação cai.' if res['ganhou'] else f"\n  A acusação fica de pé: procurado, com {R.pena(max(x['g'], grau(E, pid, r)))}.")


def _meus_papeis(E, pid): return '\n'.join(voce_de(E, pid)) or f"{_nome(E, pid)} não jurou nada, não deve terra a ninguém e ninguém o procura."


# ---------- sair da detenção ----------
def fuga_conta(E, pid):
    import tabelas as T
    x = _detido(E, pid); F = V.DETIDO['fuga']; l = E['lugares'].get(x['onde']) or {}
    return T.cd(F['cd'] + 10) + int(l.get('guarda') or 0) // F['guarda'] + F['grau'] * x['g'], (E['gente'][pid].get('maestria') or {}).get('manha', 0)


def solta(E, pid, a):
    """solta fiador=PID: alguém dali responde por ele · solta foge: a fuga (a conta vai antes; `solta foge ja` rola)"""
    import estado, gente, teste
    x = _detido(E, pid) or sys.exit(f"{_nome(E, pid)} não está detido. Nada mudou."); D = V.DETIDO; lid = x['onde']; p = E['gente'][pid]
    s = ' '.join(a).strip().lower()
    if s.startswith('fiador='):
        t = s[7:]; q = next((k for k in _aqui(E, lid) if t in (k, E['gente'][k]['nome'].lower())), None) or sys.exit(f'"{t}" não está {estado.em(E, lid)}. Nada mudou.')
        if x['g'] >= 3: sys.exit('de uma pena destas ninguém dali tira ninguém só com a palavra. Nada mudou.')
        if not cidadao(E, q, x['r']): sys.exit(f"{_nome(E, q)} não é da terra: a palavra não vale aqui. Nada mudou.")
        v = gente.opiniao(E, q, pid)[0]
        if v < D['fiador']: sys.exit(f"{_nome(E, q)} não responde por ele: ainda não o conhece bastante (pede a opinião {D['fiador']}, e é {v}). Nada mudou.")
        estado.aplica(E, 'reino', gente.lembra(E, q, pid, 'respondi por ele, e ele me deve um favor', -1) + [_poe(pid, 'fiador', dict(_m(E, pid, 'fiador') or {}, **{q: dict(ate=_dia(E) + D['favor'], r=x['r'])})), _poe(pid, 'detido', None)], onde=lid, quem=[pid, q], texto=f"{_nome(E, q)} responde por {p['nome']}, que sai solto")
        return f"{_nome(E, q)} responde por ele: sai solto, e fica devendo um favor. Se errar de novo {R.nome_em(E, x['r'])} até o Dia {_dia(E) + D['favor']}, quem paga é {_nome(E, q)}."
    if s not in ('foge', 'foge ja', 'foge já'): sys.exit(f"não entendi. Uso: solta fiador=QUEM · solta foge. Detido {estado.em(E, lid)} até o Dia {x['ate']}. Nada mudou.")
    cd, mais = fuga_conta(E, pid); depois = 3 if x['g'] == 3 else 2
    if s == 'foge': return f"A FUGA: 2d20 + Agilidade + manha ({mais}) contra {cd}. Conseguiu: some dali, procurado, com {R.pena(depois)}. Falhou: mais {D['fuga']['mais']} dias. Para rolar: `reinos.py solta foge ja`."
    r = teste.rola(E, 'a fuga', 'Agilidade', cd, mais=mais, quem=pid)
    if r['passou']:
        estado.aplica(E, 'reino', [_poe(pid, 'detido', None)] + _fecha_corda(E, x) + procura(E, pid, x['r'], depois, x.get('por') or 'fuga'), onde=lid, quem=[pid], texto=f"{p['nome']} foge {estado.de(E, lid)}"); __import__('caixa').quita(E)
        return teste.diz(E, r) + f"\nFugiu. {_cap(R.nome_em(E, x['r']))} é procurado, com {R.pena(grau(E, pid, x['r']))}. É melhor não dormir aqui."
    estado.aplica(E, 'reino', [_poe(pid, 'detido', dict(x, ate=x['ate'] + D['fuga']['mais']))], onde=lid, quem=[pid], texto=f"{p['nome']} tenta fugir {estado.de(E, lid)}, e não consegue")
    return teste.diz(E, r) + f"\nPegaram-no no muro: fica até o Dia {x['ate'] + D['fuga']['mais']}."


def cobra_fiador(E, pid, r):
    """efeitos: quem respondeu por ele paga pelo erro novo (reinos_leis chama quando a pena sai)"""
    import gente
    F = _m(E, pid, 'fiador') or {}; ruins = [q for q, x in F.items() if x.get('r') == r and x.get('ate', 0) >= _dia(E)]
    if not ruins: return []
    return [y for q in ruins for y in gente.lembra(E, q, pid, 'errou de novo, e eu tinha respondido por ele', -4)] + [_poe(pid, 'fiador', {q: x for q, x in F.items() if q not in ruins} or None)]


# ---------- o prêmio pela cabeça ----------
def _cacadores(E, lid, fora=()):
    import regiao, rivais, estado
    s = regiao.saltos(E, lid, True); return sorted(k for k in rivais.rivais(E) if k not in fora and s.get(E['gente'][k]['lugar'], 99) <= V.PROCURADO['longe'] and not estado.fora(E, k) and not _m(E, k, 'duelo_casa'))


def _premio_ef(E, r, n, k):
    """(efeitos, quanto) do prêmio: sai do cofre do reino; o de Belogar, do caixa da capital"""
    if r in R.IDS: n = min(n, R.cofre(E, r)); return ([R.cofre_ef(r, -n), ['pessoa', k, 'moedas', 'soma', n]], n) if n > 0 else ([], 0)
    c = next((x for x, l in E['lugares'].items() if l.get('tipo') == 'capital'), None); n = min(n, int((E['lugares'].get(c) or {}).get('estoque', {}).get('prata', 0)))
    return ([['estoque', c, 'prata', 'soma', -n], ['pessoa', k, 'moedas', 'soma', n]], n) if c and n > 0 else ([], 0)


def _caca(E, pid):
    """a cada 28 dias, quem tem prêmio pela cabeça tem 1 chance em 4 (1 em 2, se venderam o nome dele) de um rival de perto vir. O personagem escolhe; a gente do mundo, o nível decide"""
    import estado, caixa, noticias, duelo
    P = V.PROCURADO; r, x = max(((r, x) for r, x in (_m(E, pid, 'procurado') or {}).items() if x['g'] >= 3), key=lambda y: y[1].get('premio') or 0, default=(None, None)); d = _dia(E)
    if not r or _guardado(E, pid) or _m(E, pid, 'cacador') or (_m(E, pid, 'cacado') or 0) > d or estado.fora(E, pid): return
    lid = E['gente'][pid]['lugar']; rs = estado.sorte(E, f'reinos|caca|{pid}'); visto = d - ((_m(E, pid, 'visto_em') or {}).get('dia') or -99) < P['caca']
    if rs.random() >= (P['visto'] if visto else P['sorte']): return
    L = _cacadores(E, lid, (pid,))
    if not L: return
    k = rs.choice(L); n = x.get('premio') or P['premio'][0]; q = E['gente'][k]
    vem = [['pessoa', k, 'lugar', 'poe', lid]] if q['lugar'] != lid else []
    if not E['gente'][pid].get('jogador'):
        ganha = rs.random() < q['nivel'] / (q['nivel'] + E['gente'][pid]['nivel']); ef, n = _premio_ef(E, r, n, k); t = f"{q['nome']} foi buscar {_nome(E, pid)}, procurado {R.nome_em(E, r)}, e " + ('trouxe' if ganha else 'voltou sem ninguém')
        ef = (ef + [_com(E, pid, 'procurado', r, None)] + prende(E, pid, r, 2, x.get('por') or 'prêmio') if ganha else [_poe(pid, 'cacado', d + P['folga'])])
        estado.aplica(E, 'reino', ef + noticias.nova(E, lid, t, 1, ('rival',), ja=ef), onde=lid, quem=[k, pid], texto=t); return
    casa = [['pessoa', k, 'marca.duelo_casa', 'poe', dict(casa=q['lugar'], volta=d + 16)]] if vem else []; ate = d + 14
    base = [_poe(pid, 'cacador', dict(de=k, r=r, n=n, ate=ate, conta=dict((_m(E, pid, 'duelo') or {}).get('conta') or {})))]
    ops, ef = {}, {}; tem = E['gente'][pid]['moedas'] >= n
    ops['a'] = f'paga você os {n} de prata, e ele nunca o viu' + ('' if tem else ' (hoje a bolsa não chega)'); ef['a'] = [['pessoa', pid, 'moedas', 'soma', -n], ['pessoa', k, 'moedas', 'soma', n], _poe(pid, 'cacador', None), _poe(pid, 'cacado', d + P['folga'])]
    ops['b'] = 'duelo, a primeiro sangue: perdeu, vai com ele; venceu, ele vai embora'; ef['b'] = [duelo._marca(pid, dict(com=k, de='ele', lugar=lid, ate=ate, aposta=dict(t='nada')))] if not _m(E, pid, 'duelo_marcado') else []
    ops['c'] = f"vai com ele: {V.DETIDO['dias'][3]} dias detido, e o nome limpo {R.nome_em(E, r)}" + (', mas expulso de lá por um ano' if r in R.IDS and not cidadao(E, pid, r) else ''); ef['c'] = [_poe(pid, 'cacador', dict(base[0][4], vai=True))]
    caixa.nova(E, k, f"a cabeça dele: {R.nome_em(E, r)} pagam {n} de prata", d + 7, ops, ef, 'b', motivo=f"nível {q['nivel']}; {duelo.diz_mao(E, k)}", mais=base + vem + casa)


def _cacador_anda(E, pid):
    """o que ficou combinado com quem veio buscá-lo: vai com ele, ou o duelo decide; quem não aparece, foi levado"""
    import estado, noticias
    c = _m(E, pid, 'cacador'); d = _dia(E)
    if not c or not E['gente'][pid].get('jogador'): return
    k, r = c['de'], c['r']; m = (_m(E, pid, 'duelo') or {}).get('conta') or {}; n0 = c.get('conta') or {}; x = (_m(E, pid, 'procurado') or {}).get(r)
    if not _vivo(E, k) or not x: estado.aplica(E, 'reino', [_poe(pid, 'cacador', None), _poe(pid, 'cacado', d + V.PROCURADO['folga'])], texto='(segredo do Mestre) ninguém mais vem buscá-lo por agora'); return
    if any(E['mundo']['caixa'][i].get('de') == k and E['mundo']['caixa'][i].get('fim') is None for i in E['mundo'].get('caixa') or {} if isinstance(E['mundo']['caixa'][i], dict)): return
    lutou = _m(E, pid, 'duelo_marcado') is None and m != n0; perdeu = m.get('perdeu', 0) > n0.get('perdeu', 0); venceu = m.get('venceu', 0) > n0.get('venceu', 0)
    if not c.get('vai') and not lutou and _m(E, pid, 'duelo_marcado') is not None and d <= c['ate']: return
    if venceu and not c.get('vai'): ef = [_poe(pid, 'cacador', None), _poe(pid, 'cacado', d + V.PROCURADO['folga'])]; t = f"{_nome(E, k)} volta sem o prêmio de {_nome(E, pid)}"
    elif c.get('vai') or perdeu or not lutou:
        ef, n = _premio_ef(E, r, c['n'], k); ef += [_poe(pid, 'cacador', None), _com(E, pid, 'procurado', r, None)] + prende(E, pid, r, 3, x.get('por') or 'prêmio')
        t = f"{_nome(E, k)} entrega {_nome(E, pid)} {R.nome_a(E, r)}" + (f", e recebe {n} de prata" if n else ''); x = next((e[4] for e in ef if e[:3] == ['pessoa', pid, 'marca.detido']), None); _nota(E, t + (f". Detido {estado.em(E, E['gente'][pid]['lugar'])} até o Dia {x['ate']}." if x else '.'))
    else: ef = [_poe(pid, 'cacador', None), _poe(pid, 'cacado', d + V.PROCURADO['folga'])]; t = f"{_nome(E, k)} e {_nome(E, pid)} mediram-se, e ninguém levou ninguém"
    lid = E['gente'][pid]['lugar']; estado.aplica(E, 'reino', ef + noticias.nova(E, lid, t, 1, ('rival',), ja=ef), onde=lid, quem=[x for x in (pid, k) if _vivo(E, x)], texto=t)


# ==================== A TERRA ====================
def da_terra(E, pid, lid, selo, como):
    """efeitos: a oferta de terra em lid, pelo selo da casa, fica à espera de ele escolher a tenência (28 dias)"""
    L = [x for x in _m(E, pid, 'direito_terra') or [] if x['lid'] != lid]; return [_poe(pid, 'direito_terra', L + [dict(lid=lid, selo=selo, como=como, ate=_dia(E) + V.SENHOR['resgate'])])]


def resgata_terra(E, pid, selo):
    """efeitos: o selo novo confirma a terra que o selo caído deu"""
    s = _m(E, pid, 'senhorio'); return [_poe(pid, 'senhorio', dict({k: v for k, v in s.items() if k != 'caiu'}, selo=selo))] if s else []


def direitos(E, pid):
    """[(lugar, selo, como)] das terras que ele pode tomar: a que lhe ofereceram, a do nó de povoado empenhado que ele comprou, e a de quem casou com senhor"""
    d = _dia(E); L = [(x['lid'], x['selo'], x['como']) for x in _m(E, pid, 'direito_terra') or [] if x.get('ate', d) >= d and x['lid'] in E['lugares']]
    for q, t in (E['gente'][pid].get('lacos') or {}).items():
        if t == 'cônjuge' and _vivo(E, q) and E['gente'][q].get('papel') == 'senhor': L.append((E['gente'][q]['lugar'], E['gente'][q].get('casa'), f"casou com {_nome(E, q)}"))
    return list({x[0]: x for x in reversed(L)}.values())


def _empenho(E, lid): f = getattr(R.parte('mesa'), 'empenho', None); return f(E, lid) if f else None


def _casa_paga(E, pid):
    """3 pontos de arma DELE na mão de uma casa, numa guerra que corre: ela paga em terra, uma vez por guerra"""
    import estado
    M = R.parte('mesa'); A = R._oc(E, 'reinos/armas') or {}; I = E['itens']['itens']; W = E['mundo'].get('casas') or {}; dada = R._oc(E, 'reinos/terra_dada') or []
    if not M or not A or _m(E, pid, 'senhorio') or not hasattr(M, 'soma_armas'): return
    for fr, lados in A.items():
        por = {}
        for i, (c, d) in ((i, x) for l in ('def', 'atq') for i, x in (lados.get(l) or {}).items()):
            it = I.get(i) or {}; q = it.get('dono')
            if it.get('feito_por') != pid or not q or not _vivo(E, q) or E['gente'][q].get('jogador'): continue
            casa = E['gente'][q].get('casa') or E['lugares'].get(E['gente'][q].get('lugar'), {}).get('casa')
            if (W.get(casa) or {}).get('tipo') == 'nobre': por.setdefault(casa, []).append((it['cat'], d))
        for casa, L in por.items():
            s = M._senhor(E, casa); lid = E['gente'][s]['lugar'] if s else None
            if M.em_pontos(M.soma_armas(L)) < V.SENHOR['armas'] or f'{fr}|{casa}' in dada or not lid or not _acesa(E, lid) or R.reino_de(E, lid) in R.IDS: continue
            estado.aplica(E, 'reino', da_terra(E, pid, lid, casa, f"armou {W[casa].get('nome', casa)} na guerra") + [['mundo', 'oculto', 'reinos/terra_dada', 'poe', (dada + [f'{fr}|{casa}'])[-12:]]], onde=lid, quem=[pid, s], texto=f"{_nome(E, s)} oferece terra a {_nome(E, pid)} {estado.em(E, lid)}")
            if E['gente'][pid].get('jogador'): _nota(E, f"{_nome(E, s)} paga as armas em terra, {estado.em(E, lid)}: `reinos.py terra` diz o que ela dá e o que cobra. A oferta vale até o Dia {_dia(E) + V.SENHOR['resgate']}.")
            return


def _guarda(E, lid): return next((k for q in ('guarda', 'capitão', 'caçador', 'lenhador', 'mineiro', 'aprendiz') for k in _aqui(E, lid) if E['gente'][k].get('papel') == q), None)


def terra(E, pid, a):
    """terra: o que há · terra courela|pedreira|portagem [LUGAR]: toma a terra · terra colhe: leva o que o celeiro guardou · terra homem ITEM: arma um homem (o dever de 90 dias) · terra cobra|poupa: tira a parte mesmo com fome, ou não · terra larga"""
    import estado, gente, mercado
    S = V.SENHOR; s = _m(E, pid, 'senhorio'); d = _dia(E); p = E['gente'][pid]
    aqui = p['lugar']; emp = _empenho(E, aqui)
    if a and a[0].lower() == 'compra':
        if s: sys.exit(f"{p['nome']} já tem terra: larga-se uma para tomar outra (`reinos.py terra larga`). Nada mudou.")
        if not emp or E['lugares'][aqui].get('reino') in R.IDS: sys.exit(f"{estado.em(E, estado.presente(E, pid, 'comprar a dívida')['lugar'])} não há dívida de povoado à venda. Nada mudou.")
        if p['moedas'] < emp['n']: sys.exit(f"a dívida {estado.de(E, aqui)} é de {emp['n']} de prata, e {p['nome']} tem {p['moedas']}. Nada mudou.")
        estado.presente(E, pid, 'comprar a dívida'); estado.aplica(E, 'reino', [['pessoa', pid, 'moedas', 'soma', -emp['n']], R.cofre_ef('r_quitania', emp['n']), ['mundo', 'oculto', 'reinos/empenho', 'poe', {k: v for k, v in (R._oc(E, 'reinos/empenho') or {}).items() if k != aqui}]] + da_terra(E, pid, aqui, None, 'comprou a dívida do lugar'), onde=aqui, quem=[pid], texto=f"{p['nome']} compra a dívida {estado.de(E, aqui)}, por {emp['n']} de prata")
        return f"Por {emp['n']} de prata, a dívida {estado.de(E, aqui)} é dele, e o lugar lhe deve terra: `reinos.py terra courela|pedreira|portagem {aqui}`."
    if not a:
        L = [f"- a dívida {estado.de(E, aqui)} está à venda por {emp['n']} de prata: `reinos.py terra compra`"] if emp and not s else []
        L += [f"- {estado.em(E, l)} ({c}): `reinos.py terra courela|pedreira|portagem {l}`" for l, _, c in direitos(E, pid)] if not s else []
        if s: return '\n'.join(_terra_diz(E, pid, s) + [f"- {k}: {t['diz']}" for k, t in V.TENENCIA.items() if k == s['qual']])
        return '\n'.join(['As terras que ele pode tomar:'] + L + [f"  {k}: {t['diz']}" for k, t in V.TENENCIA.items()] + [f"  O que cobra: a cada {S['cada']} dias, um homem armado por você; e com menos de {S['fome']} dias de comida no lugar, a culpa é sua. Duas faltas, e a terra volta."]) if L else 'Ninguém lhe deu terra: dá-a uma casa a quem lhe armou os homens (3 pontos); o casamento com quem é senhor; ou a dívida comprada de um lugar empenhado.'
    c = a[0].lower()
    if c in V.TENENCIA:
        if s: sys.exit(f"{p['nome']} já tem terra {estado.em(E, s['lid'])}: larga-se uma para tomar outra (`reinos.py terra larga`). Nada mudou.")
        Ds = direitos(E, pid); alvo = ' '.join(a[1:]).lower()
        x = next((y for y in Ds if not alvo or alvo in (y[0], E['lugares'][y[0]]['nome'].lower())), None) or sys.exit('ninguém lhe deu terra ali. Nada mudou.' if Ds else 'ninguém lhe deu terra. Nada mudou.')
        n = dict(lid=x[0], qual=c, selo=x[1], desde=d, deve=d + S['cada'], faltas=0, guarda={}, juizo=d, como=x[2])
        estado.aplica(E, 'reino', [_poe(pid, 'senhorio', n), _poe(pid, 'direito_terra', [y for y in _m(E, pid, 'direito_terra') or [] if y['lid'] != x[0]] or None)], onde=x[0], quem=[pid], texto=f"{p['nome']} recebe {V.TENENCIA[c]['nome']} {estado.de(E, x[0])}: {x[2]}")
        return f"{p['nome']} é senhor de terra {estado.em(E, x[0])}: {V.TENENCIA[c]['nome']} ({V.TENENCIA[c]['diz']}). O que cobra: um homem armado por você até o Dia {n['deve']}, e a cada {S['cada']} dias; a fome de lá é culpa sua; e uma causa por lua para julgar."
    if not s: sys.exit(f"{p['nome']} não tem terra. Nada mudou.")
    lid = s['lid']
    if c == 'larga':
        estado.aplica(E, 'reino', [_poe(pid, 'senhorio', None)], onde=lid, quem=[pid], texto=f"{p['nome']} devolve {V.TENENCIA[s['qual']]['nome']} {estado.de(E, lid)}"); return f"A terra {estado.de(E, lid)} já não é dele."
    if c in ('cobra', 'poupa'):
        estado.aplica(E, 'reino', [_poe(pid, 'senhorio', dict(s, cobra=c == 'cobra'))], onde=lid, quem=[pid], texto=f"{p['nome']} manda {'tirar a parte dele mesmo com fome' if c == 'cobra' else 'deixar a parte dele no celeiro quando faltar comida'} {estado.em(E, lid)}")
        return 'A parte dele sai do celeiro todas as semanas, haja o que houver.' if c == 'cobra' else f"Com menos de {S['fome']} dias de comida, a parte dele fica no celeiro."
    if estado.presente(E, pid, 'cuidar da terra')['lugar'] != lid: sys.exit(f"isso se faz {estado.em(E, lid)}. Nada mudou.")
    if c == 'colhe':
        g = {b: n for b, n in (s.get('guarda') or {}).items() if n > 0}
        if not g: sys.exit('o celeiro ainda não guardou nada para ele. Nada mudou.')
        estado.aplica(E, 'reino', [['pessoa', pid, 'carga.' + b, 'soma', int(n)] for b, n in g.items()] + [_poe(pid, 'senhorio', dict(s, guarda={}))], onde=lid, quem=[pid], texto=f"{p['nome']} leva a parte dele {estado.de(E, lid)}")
        return 'Leva: ' + ', '.join(f'{int(n)} de {estado.nome_bem(b)}' for b, n in g.items()) + '.'
    if c == 'homem':
        i = a[1] if len(a) > 1 else sys.exit('qual arma? Uso: terra homem ITEM (uma arma feita por você). Nada mudou.')
        it = E['itens']['itens'].get(i) or sys.exit(f'não há a peça {i}. Nada mudou.')
        if it.get('dono') != pid or it.get('tipo') != 'arma' or it.get('feito_por') != pid or it['dur'][0] <= 0: sys.exit('o dever é um homem armado POR ELE: uma arma sua, inteira, feita por você. Nada mudou.')
        R.livre(E, pid, i)
        if s['deve'] - d > S['avisa']: sys.exit(f"o dever vence no Dia {s['deve']}: recebe-se nos {S['avisa']} dias antes. Nada mudou.")
        q = _guarda(E, lid) or sys.exit(f"{estado.em(E, lid)} não há quem pegue em arma. Nada mudou.")
        estado.aplica(E, 'reino', [['item', i, 'dono', 'poe', q], ['item', i, 'historia', 'junta', f"Dia {d}: {p['nome']} deu a {_nome(E, q)}, pelo dever da terra"], ['lugar', lid, 'guarda', 'soma', 1], _poe(pid, 'senhorio', dict(s, deve=s['deve'] + S['cada']))] + gente.lembra(E, q, pid, f"me armou com {it['nome']}", 2), onde=lid, quem=[pid, q], texto=f"{p['nome']} arma {_nome(E, q)} com {it['nome']}: o dever da terra")
        return f"{_nome(E, q)} fica com {it['nome']}, e a guarda {estado.de(E, lid)} ganha um homem. O próximo: Dia {s['deve'] + S['cada']}."
    sys.exit('não entendi. Uso: terra [compra | courela|pedreira|portagem LUGAR | colhe | homem ITEM | cobra | poupa | larga]. Nada mudou.')


def _terra_diz(E, pid, s):
    import estado
    g = ', '.join(f'{int(n)} de {estado.nome_bem(b)}' for b, n in (s.get('guarda') or {}).items() if n)
    return [f"Senhor de terra {estado.em(E, s['lid'])}: {V.TENENCIA[s['qual']]['nome']}. Um homem armado por ele até o Dia {s['deve']}" + (f" (já faltou {s['faltas']})" if s.get('faltas') else '') + (f". No celeiro: {g}" if g else '') + (f". O SELO QUE A DEU CAIU: resgata-se até o Dia {s['caiu'] + V.SENHOR['resgate']}" if s.get('caiu') else '') + '.']


def _terra_semana(E, pid):
    """a parte da semana: sai do que o lugar tem, e nada se cria"""
    import estado, regiao, caca, gente
    s = _m(E, pid, 'senhorio'); lid = s['lid']; l = E['lugares'].get(lid); S = V.SENHOR; t = V.TENENCIA[s['qual']]; d = _dia(E)
    if not l or not l.get('pop') or R.reino_de(E, lid) == 'r_mares': return
    dc = regiao.dias_de_comida(E, lid); fome = dc < S['fome']; g = dict(s.get('guarda') or {}); ef = []; s = dict(s)
    if s['qual'] == 'courela' and (not fome or s.get('cobra')):
        n = min(t['n'], int(l['estoque'].get('comida', 0)), t['n'] * S['guarda'] - int(g.get('comida', 0)))
        if n > 0: ef.append(['estoque', lid, 'comida', 'soma', -n]); g['comida'] = g.get('comida', 0) + n
    elif s['qual'] == 'pedreira' and any(i.get('dono') == pid and i.get('tipo') == 'ferramenta' and i.get('forma') == 'picareta' and i['dur'][0] > 0 for i in E['itens']['itens'].values() if isinstance(i, dict)):
        b = max((k for k in l['estoque'] if k.endswith(':1') and k.split(':')[0] in ('metal', 'madeira', 'osso', 'couro') and l['estoque'][k] >= 1), key=lambda k: (l['estoque'][k], k), default=None)
        if b and sum(g.values()) < S['guarda']: ef.append(['estoque', lid, b, 'soma', -1]); g[b] = g.get(b, 0) + 1
    elif s['qual'] == 'portagem' and all(not E['lugares'][e].get('fechada') or E['lugares'][e]['fechada'].get('por') == V.POR_ORA for e, _ in regiao.estradas(E, lid)):
        n = min(20, int(l['estoque'].get('prata', 0) * t['n'] / 5))      # o que passa pela barreira na semana é um quinto do caixa, e a parte dele, 5% disso
        if n > 0: ef += [['estoque', lid, 'prata', 'soma', -n], ['pessoa', pid, 'moedas', 'soma', n]]
    if ef: s['guarda'] = g
    if fome and d - (s.get('culpa') or -99) >= S['culpa']:
        s['culpa'] = d
        for q in _aqui(E, lid)[:6]: ef += gente.lembra(E, q, pid, 'passamos fome na terra dele', -1)
        if E['gente'][pid].get('jogador'): _nota(E, f"Falta comida {estado.em(E, lid)}, e a terra é dele: a culpa também.")
    if s != _m(E, pid, 'senhorio') or ef: estado.aplica(E, 'reino', ef + [_poe(pid, 'senhorio', s)], onde=lid, quem=[pid], texto=f"a parte de {_nome(E, pid)} {estado.em(E, lid)}: {t['nome']}")


def _sem_aluguel(E, pid):
    """a oficina própria em terra sua não paga a semana: o dia dela anda sozinho"""
    import estado
    s = _m(E, pid, 'senhorio'); a = _m(E, pid, 'oficina_paga')
    if _m(E, pid, 'oficina_propria') == s['lid'] and isinstance(a, int) and a - _dia(E) <= 1: estado.aplica(E, 'servico', [_poe(pid, 'oficina_paga', _dia(E) + 1 + 7)], onde=s['lid'], quem=[pid], texto=f"em terra sua, a oficina de {_nome(E, pid)} não paga a semana")


def _terra_prazos(E, pid):
    import estado
    s = _m(E, pid, 'senhorio'); d = _dia(E); S = V.SENHOR; n = dict(s); fim = None
    if d > s['deve']: n.update(faltas=s.get('faltas', 0) + 1, deve=s['deve'] + S['cada'])
    if n.get('faltas', 0) >= S['faltas']: fim = 'dois deveres faltados'
    est, L = R.coroa(E)
    if s.get('selo') and est == 'una' and L and s['selo'] not in L: n.setdefault('caiu', d)
    elif 'caiu' in n: n.pop('caiu')
    if n.get('caiu') and d - n['caiu'] > S['resgate']: fim = 'o selo que a deu perdeu a coroa, e ninguém o resgatou'
    if not E['gente'][pid].get('jogador') and n.get('faltas', 0) > s.get('faltas', 0) and not fim: n['faltas'] = 0      # a gente do mundo arma o homem dela com o que tem
    if n == s and not fim: return
    t = f"{_nome(E, pid)} perde a terra {estado.de(E, s['lid'])}: {fim}" if fim else f"o selo que deu a terra {estado.de(E, s['lid'])} caiu" if n.get('caiu') and not s.get('caiu') else f"{_nome(E, pid)} faltou ao dever da terra {estado.de(E, s['lid'])}" if n.get('faltas', 0) > s.get('faltas', 0) else f"a terra {estado.de(E, s['lid'])} segue"
    estado.aplica(E, 'reino', [_poe(pid, 'senhorio', None if fim else n)], onde=s['lid'], quem=[pid], texto=t)
    if E['gente'][pid].get('jogador'): _nota(E, t + '.')


# ---------- o senhor julga ----------
def _causa(E, lid, pid, rs):
    """uma causa com duas pessoas de verdade do lugar: (chave, a, b, a peça ou None), ou None"""
    L = sorted(k for k in _aqui(E, lid) if E['gente'][k].get('papel') not in ('criança', 'senhor') and k != pid and not E['gente'][k].get('rival'))
    if len(L) < 2: return None
    obra = next(((i, it) for i, it in E['itens']['itens'].items() if isinstance(it, dict) and it.get('tipo') == 'arma' and it.get('feito_por') == pid and it.get('dono') in L), None)
    ks = [k for k in V.CAUSAS if k != 'peça' or obra]; ja = (_m(E, pid, 'senhorio') or {}).get('causas') or []; k = rs.choice([x for x in ks if x not in ja[-3:]] or ks); a, b = rs.sample(L, 2)
    if k == 'peça': a = obra[1]['dono']; b = rs.choice([x for x in L if x != a])
    return k, a, b, obra[1]['nome'] if k == 'peça' else None


def _juizo_ef(E, k, a, b, letra, juiz):
    """quem a sentença contraria lembra (−3), e quem ela ouve (+2); a terceira tira do bolso, e os dois lembram bem"""
    import gente
    S = V.SENHOR; q = {'a': ((a, S['ganha'], 'julgou a meu favor'), (b, S['perde'], 'julgou contra mim')), 'b': ((b, S['ganha'], 'julgou a meu favor'), (a, S['perde'], 'julgou contra mim')), 'c': ((a, 1, 'pagou do bolso dele para acabar a briga'), (b, 1, 'pagou do bolso dele para acabar a briga'))}[letra]
    return [y for w, v, t in q for y in gente.lembra(E, w, juiz, f'{t} (a causa: {k})', v)]


def _julga(E, pid):
    """a cada 28 dias, uma causa vai à caixa do senhor de terra"""
    import estado, caixa
    s = _m(E, pid, 'senhorio'); lid = s['lid']; c = _causa(E, lid, pid, estado.sorte(E, f'reinos|causa|{pid}'))
    if not c: return
    k, a, b, peca = c; C = V.CAUSAS[k]; f = dict(a=_nome(E, a), b=_nome(E, b), peca=peca); ops = {x: C[x].format(**f) for x in 'abc'}; ops['c'] += f" ({C['custo']} de prata)"
    ef = {x: _juizo_ef(E, k, a, b, x, pid) for x in 'abc'}; ef['c'] = [['pessoa', pid, 'moedas', 'soma', -C['custo']], ['estoque', lid, 'prata', 'soma', C['custo']]] + ef['c']
    caixa.nova(E, lid, 'que julgue: ' + C['t'].format(**f), _dia(E) + V.SENHOR['prazo'], ops, ef, estado.sorte(E, f'reinos|velho|{pid}').choice('ab'), motivo='os dois têm razão; sem ele, julgam os velhos, e em nome dele',
               mais=[_poe(pid, 'senhorio', dict(s, juizo=_dia(E), causas=((s.get('causas') or []) + [k])[-6:]))])


def _senhor_daqui_julga(E, eu):
    """os senhores do mundo também julgam: uma vez por lua, o da vila onde o personagem está, e a vila conta como"""
    import estado, noticias
    lid = E['gente'][eu]['lugar']; q = next((k for k in _aqui(E, lid) if E['gente'][k].get('papel') == 'senhor'), None); rs = estado.sorte(E, f'reinos|senhor|{lid}')
    c = _causa(E, lid, q, rs) if q else None
    if not c: return
    k, a, b, _ = c; C = V.CAUSAS[k]; x = rs.choice('ab'); f = dict(a=_nome(E, a), b=_nome(E, b), peca='')
    if k == 'peça': return
    ef = _juizo_ef(E, k, a, b, x, q); t = f"{_nome(E, q)} julgou {estado.em(E, lid)}: {C['t'].format(**f)}. A sentença: {C[x].format(**f)}"
    estado.aplica(E, 'reino', ef + noticias.nova(E, lid, t, 1, ('justiça',), ja=ef), onde=lid, quem=[q, a, b], texto=t)


# ==================== AS PONTES E AS CIDADES ====================
def _gerador(E, chave):
    """a mão que veste gente nova: a do gera.py, com o acaso próprio deste lugar (não anda o de ninguém)"""
    import gera, nomes, estado
    g = object.__new__(gera.Gerador); g.E = E; g.r = estado.sorte_fixa(E, f'reinos|nasce|{chave}'); g.s = E['relogio']['semente']; g.L = []
    g.N = nomes.Nomes(g.r, usados=[p['nome'] for p in E['gente'].values()] + [x['nome'] for x in TR.GENTE.values()] + [y[1] for x in V.PONTES.values() for y in x['gente']]); return g


def _papel_diz(papel, l): import tabelas_regiao as X; return X.SOBRE.get(papel, papel).format(lugar=l['nome'], casa='')


def _poe_gente(E, lid, r, lista):
    """a gente do lugar nasce num evento só. lista: papéis, ids de tabelas_reinos.GENTE, ou tuplas de tabelas_reinos_vida.PONTES. A prata de cada um sai do caixa dali (até 35% dele): nada nasce"""
    import gera, estado, tabelas_segredo as TS
    g = _gerador(E, lid); l = E['lugares'][lid]; novos = []; ef = []; ids = set(E['gente']); alma = (TS.ALMA.get('FIXAS_FORA') or {})
    for k, x in enumerate(lista):
        if isinstance(x, tuple): pid, nm, papel, povo, idade, nivel, sobre = x; mais = {}
        elif x in TR.GENTE: y = TR.GENTE[x]; pid, nm, papel, povo, idade, nivel, sobre, mais = x, y['nome'], y['papel'], y['povo'], y['idade'], y['nivel'], y['quem'], y
        else: papel, mais = x, {}; povo = g._povo_de(lid); nm = g.N.gente(povo); pid = gera.slug(nm.split()[0], ids); idade = nivel = None; sobre = _papel_diz(papel, l)
        if pid in ids: continue
        ids.add(pid); m = dict(de_reino=r)
        if mais.get('tom'): m['tom'] = dict(g=mais['tom'], dia=_dia(E))
        if pid in alma and isinstance(alma[pid], dict): m['alma'] = dict(alma[pid])
        reg, pecas = g._registro(pid, nm, papel, lid, povo, nivel=nivel, idade=idade, extra=dict(sobre=sobre, marca=m))
        if mais.get('forja'): reg['maestria'] = dict(reg['maestria'], forja=mais['forja'] // 2 * 2); reg['grau_oficio'] = 'mestre'
        novos.append((pid, reg, pecas))
    caixa = int(l['estoque'].get('prata', 0)); tot = sum(x[1]['moedas'] for x in novos); f = min(1, .35 * caixa / tot) if tot else 0; s0 = E['itens']['seq']; off = 0
    for pid, reg, pecas in novos:
        reg['moedas'] = int(reg['moedas'] * f); es = [['pessoa', 'nasce', pid, reg]] + ([['estoque', lid, 'prata', 'soma', -reg['moedas']]] if reg['moedas'] else [])
        for y in g._pecas(pid, reg['nome'], reg.get('povo', 'humano'), pecas):
            if y[1] != 'nasce': y[1] = f"i{int(y[1][1:]) + off:04d}"
            es.append(y)
        off += sum(1 for y in es if y[:2] == ['item', 'nasce']); ef += es
    if ef: estado.aplica(E, 'gera', ef, onde=lid, texto=f"(segredo do Mestre) a gente {estado.de(E, lid)}: " + ', '.join(f"{x[1]['nome']} ({x[1]['papel']})" for x in novos))
    return [x[0] for x in novos]


def _estrada(E, a, na, b, nb, longe, perigo, r, fechada=False):
    n = f"a estrada de {na} a {nb}"; return ['lugar', 'nasce', f'estrada_{a}_{b}', dict(nome=n, em='na ' + n[2:], tipo='estrada', ponta=[a, b], longe=longe, perigo=perigo, bando=0, passa=None, estoque={}, fora=r, **({'fechada': dict(por=V.POR_ORA, dia=_dia(E))} if fechada else {}))]
def _sem_artigo(n): return n[2:] if n[:2] in ('a ', 'o ') else n


def _tipo_de(lid): return 'ponte' if lid in V.PONTES else 'cidade' if R.cidade(lid) else None
def acesas(E, tipo): return [k for k in (V.PONTES if tipo == 'ponte' else TR.CIDADES) if _acesa(E, k)]


def _abre_vaga(E, tipo, poupa=()):
    """o teto: duas pontes e duas cidades acesas. A que vai acender põe para dormir a mais longe dele"""
    import regiao, estado
    eu = R._eu(E); A = acesas(E, tipo); L = []
    if len(A) < V.TETO[tipo]: return L
    s = regiao.saltos(E, E['gente'][eu]['lugar'], False) if eu else {}
    for k in sorted((k for k in A if k not in poupa and not (eu and E['gente'][eu]['lugar'] == k)), key=lambda k: (-s.get(k, 99), k))[:len(A) - V.TETO[tipo] + 1]: L += dorme(E, k, 'outra terra acordou, e esta ficou longe') or []
    return L


def dorme(E, lid, como='ninguém de cá a vê há muito tempo'):
    """o lugar de fora para: o povo e a produção guardam-se em dorme_pop, a estrada fecha por ora. Nada se perde: a gente, a prata e o que lá ficou esperam"""
    import estado, regiao
    l = E['lugares'][lid]
    if not l.get('pop') or not _tipo_de(lid): return []
    r = l.get('reino'); q = int(l['estoque'].get('prata', 0)) if _tipo_de(lid) == 'cidade' and r in R.IDS else 0      # a prata da cidade que dorme volta ao cofre do reino (e sai dele outra vez na volta): o cofre não seca, e nada nasce
    ef = [['lugar', lid, 'dorme_pop', 'poe', dict(pop=l['pop'], produz=dict(l.get('produz') or {}), dia=_dia(E), prata=q)], ['lugar', lid, 'pop', 'poe', 0], ['lugar', lid, 'produz', 'poe', {}]] + ([['estoque', lid, 'prata', 'soma', -q], R.cofre_ef(r, q)] if q else [])
    ef += [['lugar', e, 'fechada', 'poe', dict(por=V.POR_ORA, dia=_dia(E))] for e, o in regiao.estradas(E, lid) if not E['lugares'][e].get('fechada')]
    estado.aplica(E, 'reino', ef, onde=lid, texto=f"(segredo do Mestre) {l['nome']} dorme: {como}"); return []


def _reabre(E, lid, abre=True):
    """efeitos: as estradas de quem dorme abrem na ponta em que ele está (por ali se parte, e a cidade acorda na partida) e fecham de novo quando ele sai"""
    import regiao
    ef = []
    for e, o in regiao.estradas(E, lid):
        f = E['lugares'][e].get('fechada'); dorm = [x for x in (lid, o) if _tipo_de(x) and not _acesa(E, x)]
        if not dorm: ef += [['lugar', e, 'fechada', 'poe', None]] if f and f.get('por') == V.POR_ORA else []
        elif abre and f and f.get('por') == V.POR_ORA: ef.append(['lugar', e, 'fechada', 'poe', None])
        elif not abre and not f: ef.append(['lugar', e, 'fechada', 'poe', dict(por=V.POR_ORA, dia=_dia(E))])
    return ef


def _volta(E, lid):
    """a que dormia repõe os números"""
    import estado
    l = E['lugares'][lid]; x = l['dorme_pop']; L = _abre_vaga(E, _tipo_de(lid), (lid,)); q = min(x.get('prata') or 0, R.cofre(E, l.get('reino')))
    estado.aplica(E, 'reino', ([['estoque', lid, 'prata', 'soma', q], R.cofre_ef(l['reino'], -q)] if q > 0 else []) + [['lugar', lid, 'pop', 'poe', x['pop']], ['lugar', lid, 'produz', 'poe', dict(x['produz'])], ['lugar', lid, 'dorme_pop', 'poe', None]], onde=lid, texto=f"(segredo do Mestre) {l['nome']} acorda outra vez")
    ef = _reabre(E, lid)
    if ef: estado.aplica(E, 'reino', ef, texto=f"a estrada {estado.de(E, lid)} abre")
    return L


def abre_ponte(E, r, como='alguém de cá chegou à fronteira'):
    """a ponte de r nasce (ou acorda), ligada só à vila da borda; o caixa dela é um quarto do da vila"""
    import estado, mercado
    lid = R.ponte(r); P = V.PONTES[lid]; b = borda(E, r)
    if b is None: return []
    if lid in E['lugares']: return _volta(E, lid) if not _acesa(E, lid) and E['lugares'][lid].get('dorme_pop') else []
    L = _abre_vaga(E, 'ponte'); q = int(E['lugares'][b]['estoque'].get('prata', 0) * V.CAIXA_PONTE); nb = E['lugares'][b]['nome']; d = _dia(E)
    reg = dict(nome=P['nome'], em=P['em'], tipo='posto', cama=True, estoque={}, resiste=P['resiste'], guarda=P['guarda'], reino=r, vizinhos=[], oficina=P['oficina'], preparo={'fogo': P['oficina'], 'bigorna': P['oficina']}, povos=dict(P['povos']), fora=r)
    ef = [['lugar', 'nasce', lid, reg], _estrada(E, b, nb, lid, _sem_artigo(P['nome']), P['longe'], P['perigo'], r)] + ([['estoque', b, 'prata', 'soma', -q], ['estoque', lid, 'prata', 'soma', q]] if q else [])
    ef += [['mundo', 'fora', r, 'ponte', 'poe', d]] + ([['mundo', 'fora', r, 'sabido', 'junta', 'ponte']] if 'ponte' not in (R.reg(E, r).get('sabido') or []) else [])
    estado.aplica(E, 'gera', ef, onde=lid, texto=f"abre-se {P['nome']}, a {P['longe']} blocos de {nb}: {como}")
    mercado.funda(E, lid, P['pop'], prata=q); _poe_gente(E, lid, r, P['gente'])
    ef = R.nova(E, b, f"Há passagem aberta para fora: {P['nome']}, a {P['longe']} blocos de {nb}", 2, ('ponte',), abre=(r, 'ponte')); 
    if ef: estado.aplica(E, 'reino', ef, onde=b, texto=f"em {nb} fala-se da passagem")
    return L + [f"Dali para fora há passagem: {P['nome']}, a {P['longe']} blocos ({P['passa']})."]


def _casca(E, cid, de, blocos):
    """a cidade vizinha existe, e dorme sem ninguém: só o nome e a estrada. Acorda quando ele parte para ela"""
    c = TR.nasce(cid); r = c['reino']
    reg = dict(nome=c['nome'], em=c['em'], tipo=c['tipo'], cama=True, estoque={}, resiste=c['resiste'], guarda=c['guarda'], reino=r, vizinhos=[], fora=r, **({'coroa': c['coroa']} if c.get('coroa') else {}))
    return [['lugar', 'nasce', cid, reg]] + ([_estrada(E, de, _sem_artigo(E['lugares'][de]['nome']), cid, c['nome'], blocos, 2, r)] if de else [])


def acorda(E, cid):
    """a cidade cid acorda: por `gera`, com a prata tirada do cofre do reino, o mercado, e a gente. Devolve as linhas, ou None se já está acesa ou não se visita"""
    import estado, mercado
    c0 = R.cidade(cid)
    if not c0 or c0.get('visita') is False or _acesa(E, cid): return None
    if (E['lugares'].get(cid) or {}).get('dorme_pop'): return _volta(E, cid)
    c = TR.nasce(cid); r = c['reino']; L = _abre_vaga(E, 'cidade', (cid,)); p = R.ponte(r); ef = []
    if cid not in E['lugares']: ef += _casca(E, cid, p if p in E['lugares'] and TR.PRIMEIRA[r] == cid else None, V.LONGE_DA_PONTE)
    q = min(int(c['pop']), int(R.cofre(E, r) * V.ACENDER))
    ef += [['lugar', cid, k, 'poe', c[k]] for k in ('oficina', 'preparo', 'botica', 'runas', 'santuario', 'povos') if c.get(k)] + ([R.cofre_ef(r, -q), ['estoque', cid, 'prata', 'soma', q]] if q else [])
    ef += [['mundo', 'fora', r, 'acordou', 'poe', dict(R.reg(E, r).get('acordou') or {}, **{cid: _dia(E)})]] + ([['lugar', cid, 'coroa', 'poe', c['coroa']]] if c.get('coroa') and cid in E['lugares'] else [])
    estado.aplica(E, 'gera', ef, onde=cid, texto=f"a estrada chega a {c['nome']}, {R.nome(E, r)}")
    mercado.funda(E, cid, c['pop'], prata=q)
    if c.get('botica'): mercado.funda_magia(E, cid)
    _poe_gente(E, cid, r, c['gente']); _repoe(E, cid)
    ef = _reabre(E, cid)
    if ef: estado.aplica(E, 'reino', ef, texto=f"a estrada {estado.de(E, cid)} abre")
    return L


def _vizinhas(E, cid):
    """efeitos: as cidades que saem de cid pelo caminho do reino existem, dormindo, com a estrada"""
    return [y for b, n in TR.vizinhas(cid) if b not in E['lugares'] and R.cidade(b) and R.cidade(b).get('visita') is not False for y in _casca(E, b, cid, n)]


def _repoe(E, lid):
    """§15: a loja da cidade acordada repõe a matéria que só aquele reino tem: por semana, até 3 da Incomum e 1 da Rara; da Épica para cima, só por troca. Fecho: nada sai de lá (o preço é da mesa)"""
    import estado
    try: import tabelas_materiais as X
    except ModuleNotFoundError as e:
        if e.name != 'tabelas_materiais': raise
        return
    r = R.reino_de(E, lid); l = E['lugares'][lid]; ef = []
    for k in V.PROPRIA.get(r, ()):
        c = (X.MATERIAL.get(k) or {}).get('cat'); n = V.REPOE.get(c, 0); k = R.chave_bem(k); tem = l['estoque'].get(k, 0)
        if tem < n: ef.append(['estoque', lid, k, 'soma', n - tem])
    if ef: estado.aplica(E, 'reino', ef, onde=lid, texto=f"(segredo do Mestre) a loja {estado.de(E, lid)} repõe o que é da terra")


# ---------- chegar e sair ----------
def _entra(E, pid, lid, r):
    """a linha da ponte (com o preço antes), e o direito de seguir"""
    import estado
    P = V.PONTES.get(lid); L = []; d = _dia(E); p = E['gente'][pid]; ef = []; est = dict(_m(E, pid, 'estada') or {})
    if r in R.IDS and r not in est: est[r] = dict(desde=d); ef.append(_poe(pid, 'estada', est))
    if P:
        L.append(P['chega'] if lid not in ((_m(E, pid, 'pontes') or [])) else f"{_cap(P['nome'])}: {P['passa']}.")
        if lid not in (_m(E, pid, 'pontes') or []): ef.append(_poe(pid, 'pontes', sorted(set((_m(E, pid, 'pontes') or []) + [lid])))); L.append(f"Como se passa: {P['passa']}.")
        ef += R.aprende(E, pid, r, 'ponte')
        ab = (_m(E, pid, 'passagem') or {}).get(r)
        if ab is None:
            if acolhe(E, pid, r): L.append(f"{_cap(R.nome_em(E, r))} não se entrega quem o outro procura: recebem-no sem ponte e sem conta.")
            espera = r == 'r_grundar' and (p.get('maestria') or {}).get('forja', 0) < V.FORJA_PASSA and not cidadao(E, pid, r)
            franco = cidadao(E, pid, r) or acolhe(E, pid, r) or r == 'r_grundar' and not espera; ef.append(_com(E, pid, 'passagem', r, d + (2 if espera else 0 if franco else 1)))
            if franco and _acesa(E, TR.PRIMEIRA[r]): L.append('A estrada para dentro já está aberta para ele.')
            else: L.append({'r_orvalia': 'A estrada para dentro abre amanhã, com vela ou com fita.', 'r_quitania': 'Entrou: a conta da saída já corre, e a estrada para dentro abre amanhã.', 'r_grundar': 'A bigorna não reconheceu a mão: espera-se um dia.' if espera else 'Bateu na bigorna, e abriram: a estrada para dentro abre amanhã.', 'r_mares': 'Na próxima maré baixa de amanhã a estrada para dentro aparece.'}[r])
    if _cartaz(E, pid, lid, r): L.append(f"O cartaz {'da porta' if P else 'do portão do cais'} tem a cara dele: às claras não passa daqui para dentro. `reinos.py passa esconde`: {chance_esconder(E, pid, lid, sum(x['n'] for x in proibido(E, pid, r)), [x['k'] for x in proibido(E, pid, r)])} em 100; pego, fica detido.")
    if P:
        if lid == 'barra':
            ef.append(_poe(pid, 'visto_em', dict(lid=lid, dia=d)))      # Mirela vende o nome no mesmo dia: quem o caça tem 1 em 2 de vir, por 28 dias
        x = _sucata(E, pid) if r == 'r_grundar' else []
        if x: L.append(f"Olham as suas peças: {', '.join(i['nome'] for i in x)} fica no monte de sucata, ou volta para casa (`reinos.py passa mostra` deixa guardado).")
    if ef: estado.aplica(E, 'reino', ef, onde=lid, quem=[pid], texto=f"{p['nome']} entra {R.nome_em(E, r)}" + (f", {E['lugares'][lid]['em']}" if P else ''))
    return L


def _sai(E, pid, r):
    """saiu do reino r: a conta de Quitânia, e volta o que ficou guardado"""
    import estado
    L = []; e = (_m(E, pid, 'estada') or {}).get(r) or {}; d = _dia(E); lid = E['gente'][pid]['lugar']; ef = [_com(E, pid, 'estada', r, None)]; p = E['gente'][pid]
    if (_m(E, pid, 'passou') or {}).get(r): ef.append(_com(E, pid, 'passou', r, None))
    if (_m(E, pid, 'avisado') or {}).get(r) and 'corda' in _m(E, pid, 'avisado')[r]: pass      # o aviso da corda é de reinos_leis: ela o tira
    if r == 'r_quitania' and e.get('desde') is not None and not cidadao(E, pid, r) and not acolhe(E, pid, r):
        n = V.FIADO['sai'] + V.FIADO['dia'] * max(0, d - e['desde']); on = 'fiado' if 'fiado' in E['lugares'] else borda(E, r)
        if p['moedas'] >= n: ef += [['pessoa', pid, 'moedas', 'soma', -n], ['estoque', on, 'prata', 'soma', n]]; L.append(f"Na Ponte do Fiado cobraram a saída: {n} de prata ({V.FIADO['sai']}, e 1 por dia lá dentro).")
        else:
            nos = dict(_m(E, pid, 'nos') or {}); k = next(f'saida{i}' for i in range(1, 99) if f'saida{i}' not in nos); nos[k] = dict(de='casa_mae', valor=n, juro=V.FIADO['juro'], vence=d + V.FIADO['vence'], penhor=None, tipo='saida')
            ef.append(_poe(pid, 'nos', nos)); L.append(f"Sem {n} de prata para a saída da Ponte do Fiado: deram-lhe um nó no cordão. Vence no Dia {nos[k]['vence']}, com {round(100 * V.FIADO['juro'])}% de juro.")
    x = (_m(E, pid, 'retido') or {}).get(r)
    if x: e2, t = _devolve(E, pid, x); ef += e2 + [_com(E, pid, 'retido', r, None)]; L.append(t)
    estado.aplica(E, 'reino', ef, onde=lid, quem=[pid], texto=f"{p['nome']} sai {R.nome_de(E, r)}" + (': ' + ' '.join(L) if L else '')); return L


def _devolve(E, pid, x):
    """(efeitos, a frase) do que ficou guardado: o que ainda está com quem o guardou"""
    c = x['com']; ef = []; v = []; f = []; I = E['itens']['itens']
    for i in x.get('itens') or []:
        it = I.get(i)
        if it and it.get('dono') == c or it and it.get('corpo') == c and not it.get('dono'): ef.append(['item', i, 'dono', 'poe', pid]); v.append(it['nome'])
        else: f.append((it or {}).get('nome', i))
    import estado
    for b, n in (x.get('carga') or {}).items():
        t = min(n, (E['gente'].get(c) or {}).get('carga', {}).get(b, 0))
        if t: ef += [['pessoa', c, 'carga.' + b, 'soma', -t], ['pessoa', pid, 'carga.' + b, 'soma', t]]; v.append(f'{t} de {estado.nome_bem(b)}')
        if t < n: f.append(f'{n - t} de {estado.nome_bem(b)}')
    return ef, (f"Devolveram o que ficou guardado: {', '.join(v)}." if v else '') + (f" Não estava mais lá: {', '.join(f)}." if f else '')


def chegou(E, pid, lid, r):
    """reinos.py chama a cada chegada a povoado"""
    import estado
    L = []
    for x in list(_m(E, pid, 'estada') or {}):
        if x != r and x in R.IDS: L += _sai(E, pid, x)
    if r in R.IDS: L += _entra(E, pid, lid, r)
    L += _cobra_multa(E, pid, lid, r)
    if E['gente'][pid].get('jogador'):
        for x in R.IDS:
            if borda(E, x) == lid and not _acesa(E, R.ponte(x)): L += abre_ponte(E, x)
            if borda(E, x) == lid and R.ponte(x) in E['lugares'] and (y := R.aprende(E, pid, x, 'ponte')): estado.aplica(E, 'reino', y, onde=lid, quem=[pid], texto=f"{_nome(E, pid)} ouve, {estado.em(E, lid)}, o que há adiante")      # na vila da borda todos sabem da ponte: a linha da chegada a nomeia, e o caderno também
        ef = _reabre(E, lid) + (_vizinhas(E, lid) if R.cidade(lid) else [])
        if ef: estado.aplica(E, 'gera', ef, texto='(segredo do Mestre) as estradas de fora, daqui')
    return L


def _sucata(E, pid):
    """a obra vergonhosa: quebrada, ou Comum de mão de Mestre"""
    G_ = E['gente']; return [dict(it, id=i) for i, it in E['itens']['itens'].items() if isinstance(it, dict) and it.get('dono') == pid and it.get('tipo') in ('arma', 'armadura', 'escudo', 'ferramenta') and isinstance(it.get('dur'), list)
            and (it['dur'][0] <= 0 or it.get('cat') == 0 and it.get('feito_por') in G_ and (G_[it['feito_por']].get('maestria') or {}).get('forja', 0) >= 6)]


def _cartaz(E, pid, lid, r):
    """o portão que lê o cartaz: a ponte, e o cais de onde o barco liga dois reinos. Quem se escondeu ali (`passa esconde`) já passou, até sair do reino"""
    return r in R.IDS and (lid in V.PONTES or lid in V.CAIS) and grau(E, pid, r) >= 2 and not ((_m(E, pid, 'passou') or {}).get(r) or {}).get('corpo')


@G.em('viagem.recusa', ordem=90)
def _recusa(E, pid, estrada, destino):
    """o detido não parte; o expulso não passa; o procurado de cartaz não segue da ponte às claras; a maré e a bigorna têm a hora delas. A cidade que dorme acorda quando ele parte para ela"""
    if not R.vale(E): return None
    import estado, tabelas_mundo as M
    d = _dia(E); lid = E['gente'][pid]['lugar']; r = R.reino_de(E, destino); x = _detido(E, pid)
    if x: return f"{_nome(E, pid)} está detido {estado.em(E, x['onde'])} até o Dia {x['ate']} ({R.nome(E, x['r'])}): não parte. Fala e trabalha ali; sai pela pena, por um fiador (`reinos.py solta fiador=QUEM`) ou fugindo (`reinos.py solta foge`)."
    e = (_m(E, pid, 'expulso') or {}).get(r)
    if e and r in R.IDS and R.reino_de(E, lid) != r and d - e < V.EXPULSO_DIAS: return f"Foi expulso {R.nome_de(E, r)} no Dia {e}: a ponte não abre para ele até o Dia {e + V.EXPULSO_DIAS}."
    if destino != lid and r == R.reino_de(E, lid) and _cartaz(E, pid, lid, r): return f"O cartaz {estado.de(E, lid)} tem a cara dele: às claras não passa (`reinos.py passa esconde` tenta; `reinos.py jura {r[2:]} limpa`: {R.pena_desce(grau(E, pid, r))})."
    if lid in V.PONTES and r in R.IDS and destino != lid and r == E['lugares'][lid]['reino']:
        ab = (_m(E, pid, 'passagem') or {}).get(r)
        if ab is not None and ab > d: return f"Ainda não abriram: a estrada para dentro abre no Dia {ab}."
        if r == 'r_mares' and E['relogio']['bloco'] not in V.MARE_BAIXA: return f"A maré está alta {estado.em(E, lid)}: só se passa na maré baixa, na {M.BLOCOS[1]} e ao {M.BLOCOS[4]}."
        if r == 'r_grundar' and (s := _sucata(E, pid)): return f"Com {s[0]['nome']} na mão ninguém passa do Batente: deixe guardado (`reinos.py passa mostra`), conserte, ou volte."
    if _tipo_de(destino) and not _acesa(E, destino): acorda(E, destino) if _tipo_de(destino) == 'cidade' else abre_ponte(E, r)
    return None


# ==================== PASSAR O PROIBIDO ====================
def proibido(E, pid, r):
    """o que ele leva e a revista de r não deixa passar sem mais: [dict(k=item ou bem, nome, n, valor, lei=o crime ou None, taxa)]. A lista é a de reinos_leis.da_lei (uma lei, uma conta); daqui saem o sagrado
    (que só não se vende), o fogo (que se embrulha), o que já passou, e o Taxado de quem é da terra. Sem as leis: nada"""
    import mercado
    f = getattr(R.parte('leis'), 'da_lei', None); out = {}; terra = cidadao(E, pid, r); I = E['itens']['itens']; p = E['gente'][pid]
    for x in f(E, pid, r) if f else []:
        i = x['id']
        if x['lei'] in ('sagrado', 'fogo') or terra and x['lei'] == 'taxado' or escondeu(E, pid, r, i) or i in out and (out[i]['lei'] or not x['crime']): continue
        item = x['k'] == 'item'; n = 1 if item else int(p['carga'][i])
        if n > 0: out[i] = dict(k=i, nome=x['nome'] if item else f"{n} de {x['nome']}", n=n, valor=mercado.preco_peca(I[i]) if item else max(1, round((mercado.preco(E, p['lugar'], i) or 5) * n)), lei=x['crime'], taxa=x['lei'] == 'taxado', item=item)
    return list(out.values())


def chance_esconder(E, pid, lid, n, itens=()):
    """de 5 a 90 em 100: 40, +10 por grau de manha, +10 se há onde esconder (peça de sombra, silêncio ou passagem), −5 por unidade além de 3, menos a guarda do lugar"""
    import essencias
    P = V.PASSA; man = (E['gente'][pid].get('maestria') or {}).get('manha', 0) // 2
    som = any(isinstance(it, dict) and it.get('dono') == pid and i not in itens and any(e in P['essencias'] for e, *_ in essencias.da_peca(it)) for i, it in E['itens']['itens'].items())
    c = P['base'] + P['manha'] * man + (P['sombra'] if som else 0) - P['unidade'] * max(0, n - P['livres']) - int(E['lugares'][lid].get('guarda') or 0)
    return max(P['piso'], min(P['teto'], c))


def passa(E, pid, a):
    """passa: o que a revista pararia, e o preço de cada jeito · passa mostra: fica guardado, e volta na saída · passa esconde: a chance dita, e o dado · passa paga: um quinto do valor a quem vigia (só na Barra e no Fiado) · passa guia: a guia de quem quer passar às claras"""
    import estado, gente, teste
    p = estado.presente(E, pid, 'passar carga'); lid = p['lugar']; r = R.reino_de(E, lid); s = a[0].lower() if a else ''
    if s == 'guia':
        f = getattr(R.parte('leis'), 'guia', None); return f(E, pid, a[1:]) if f else sys.exit('aqui ainda não se vende guia. Nada mudou.')
    if r not in R.IDS: sys.exit(f"a revista é nas pontes e nos portões de fora, e {p['nome']} está {estado.em(E, lid)}. Nada mudou.")
    if s not in ('', 'mostra', 'esconde', 'paga'): sys.exit('não entendi. Uso: passa [mostra|esconde|paga|guia]. Nada mudou.')
    L = proibido(E, pid, r); suc = [dict(k=i['id'], nome=i['nome'], n=1, valor=0, lei=None, item=True) for i in _sucata(E, pid)] if r == 'r_grundar' else []
    corpo = grau(E, pid, r) >= 2 and not ((_m(E, pid, 'passou') or {}).get(r) or {}).get('corpo')
    if not L and not corpo and not (suc and s in ('', 'mostra')): return 'Nada do que ele leva pararia na revista daqui.'
    n = sum(x['n'] for x in L); ch = chance_esconder(E, pid, lid, n, [x['k'] for x in L]); custo = max(1, -(-sum(x['valor'] for x in L) // 5)) + (V.PROCURADO['multa'] if corpo else 0); q = _manda(E, lid); corda = [x for x in L if x['lei'] in V.PASSA['so_nao']]
    pode_paga = lid in V.PASSA['paga_em'] and not corda and q
    if not s:
        return '\n'.join(['A revista pararia: ' + ', '.join([x['nome'] + (' (paga guia)' if x.get('taxa') else '') for x in L + suc] + (['ele mesmo, pelo cartaz'] if corpo else [])) + '.',
                          '- `passa mostra`: fica guardado aqui, e volta na saída' + (' (o cartaz não se mostra)' if corpo else '') + '.', f"- `passa esconde`: {ch} em 100; pego, vale a lei daqui." if L or corpo else '',
                          f"- `passa paga`: {custo} de prata a {_nome(E, q)}, que lembra o que viu." if pode_paga else '- Pagar para não ver: aqui não' + (', e por isto em lugar nenhum' if corda else '') + '.', '- `passa guia`: o papel de quem quer passar às claras, se a lei o vende.']).replace('\n\n', '\n')
    if s == 'mostra':
        G_ = L + suc
        if not G_: sys.exit('o cartaz não se mostra: esconde-se, ou limpa-se o nome. Nada mudou.')
        q = q or sys.exit(f"{estado.em(E, lid)} não há quem guarde. Nada mudou."); x = dict((_m(E, pid, 'retido') or {}).get(r) or dict(com=q, itens=[], carga={})); c = x['com'] if _vivo(E, x['com']) else q
        x = dict(com=c, itens=list(x['itens']) + [y['k'] for y in G_ if y['item']], carga=dict(x['carga'])); ef = [['item', y['k'], 'dono', 'poe', c] for y in G_ if y['item']]
        for y in G_:
            if not y['item']: x['carga'][y['k']] = x['carga'].get(y['k'], 0) + y['n']; ef += [['pessoa', pid, 'carga.' + y['k'], 'soma', -y['n']], ['pessoa', c, 'carga.' + y['k'], 'soma', y['n']]]
        estado.aplica(E, 'reino', ef + [_com(E, pid, 'retido', r, x)], onde=lid, quem=[pid, c], texto=f"{p['nome']} mostra a carga: {', '.join(y['nome'] for y in G_)} fica com {_nome(E, c)}")
        return f"{_nome(E, c)} guarda: {', '.join(y['nome'] for y in G_)}. Volta às suas mãos quando sair {R.nome_de(E, r)}."
    y = dict((_m(E, pid, 'passou') or {}).get(r) or {}); y['itens'] = sorted(set((y.get('itens') or []) + [x['k'] for x in L])); y['corpo'] = y.get('corpo') or corpo
    if s == 'paga':
        if corda: sys.exit(f"{corda[0]['nome']}: disto ninguém finge que não viu, por preço nenhum. Nada mudou.")
        if not pode_paga: sys.exit(f"{estado.em(E, lid)} ninguém aceita prata para não ver. Nada mudou.")
        if p['moedas'] < custo: sys.exit(f"custa {custo} de prata, e {p['nome']} tem {p['moedas']}. Nada mudou.")
        estado.aplica(E, 'reino', [['pessoa', pid, 'moedas', 'soma', -custo], ['pessoa', q, 'moedas', 'soma', custo], _com(E, pid, 'passou', r, y)] + gente.lembra(E, q, pid, 'me pagou para não ver a carga dele', 1), onde=lid, quem=[pid, q], texto=f"{p['nome']} paga {custo} de prata a {_nome(E, q)}, que não viu nada")
        return f"{_nome(E, q)} conta {custo} de prata, olha para o rio, e não viu nada. Mas lembra."
    d = teste.rola_cem(E, 'esconder a carga da revista', ch / 100, quem=pid)
    if d['passou']:
        estado.aplica(E, 'reino', [_com(E, pid, 'passou', r, y)], onde=lid, quem=[pid], texto=f"{p['nome']} passa a revista {estado.de(E, lid)} com o que não mostrou"); return teste.diz(E, d) + '\nNinguém viu. Vale até ele sair do reino.'
    out = [teste.diz(E, d), 'Acharam.']; ord_ = ['corda', 'calar_sino', 'nucleo', 'fogo_no_cais', 'guia', 'oferta', 'salto', 'selo_falso']; ks = sorted({x['lei'] for x in L if x['lei']}, key=lambda k: ord_.index(k) if k in ord_ else 99); sem = [x for x in L if not x['lei']]
    estado.aplica(E, 'reino', [['mundo', 'oculto', 'reinos/revista', 'poe', dict(dia=_dia(E), quem=pid, r=r)]], onde=lid, quem=[pid], texto=f"a revista {estado.de(E, lid)} acha o que {p['nome']} escondia")
    if ks: out += R.crime(E, pid, ks[0], viu=[q] if q else [], iid=next((x['k'] for x in L if x['lei'] == ks[0] and x['item']), None)) or []
    if sem:                                                 # sem crime próprio: perde o lote
        ef = [z for x in sem for z in ([['item', x['k'], 'dono', 'poe', None], ['item', x['k'], 'onde', 'poe', lid]] if x['item'] else [['pessoa', pid, 'carga.' + x['k'], 'soma', -x['n']], ['estoque', lid, x['k'], 'soma', x['n']]]) if x['k'] in E['itens']['itens'] or not x['item']]
        estado.aplica(E, 'reino', ef, onde=lid, quem=[pid], texto=f"{p['nome']} perde o lote: {', '.join(x['nome'] for x in sem)}"); out.append('Perde o lote: ' + ', '.join(x['nome'] for x in sem) + '.')
    if (corpo or not ks and any(not x['taxa'] for x in sem)) and not _guardado(E, pid):
        g = grau(E, pid, r) if corpo else 1; ef = prende(E, pid, r, g, 'revista')
        if ef: estado.aplica(E, 'reino', ef, onde=lid, quem=[pid], texto=f"{p['nome']} fica detido {estado.em(E, lid)}")
        if (t := detido_diz(E, pid)): out.append(t)      # (variedade) a cela de verdade manda para `tramas.py cela`
    return '\n'.join(out)


# ==================== O DIA VIRA ====================
def _lances_de_fora(E):
    """os reinos cujos lances em curso passam pela ponte deles"""
    out = []
    for x in R._oc(E, 'reinos/lances') or []:
        if isinstance(x, dict): out += [r for r in (x.get('a'), x.get('b')) if r in R.IDS and r not in out]
    return out


def _ponte_por_lance(E):
    """um lance passa por uma ponte que ainda não abriu: depois do 45º dia, com vez na fila, uma por 28 dias"""
    import estado, fila
    d = _dia(E); d0 = R._oc(E, 'entrada/reinos') or R._oc(E, G.MARCO) or d; u = R._oc(E, 'reinos/ponte') or -999
    if d - d0 < V.LANCE_ABRE['depois'] or d - u < V.LANCE_ABRE['cada']: return
    r = next((r for r in _lances_de_fora(E) if R.ponte(r) not in E['lugares'] and borda(E, r)), None)
    if not r or len(acesas(E, 'ponte')) >= V.TETO['ponte'] or not fila.vez(E, 'reinos'): return
    abre_ponte(E, r, 'gente de fora passou primeiro'); estado.aplica(E, 'reino', [['mundo', 'oculto', 'reinos/ponte', 'poe', d]] + fila.marca_ef(E, 'reinos', 'ponte/' + r), texto='(segredo do Mestre) a passagem abriu por causa de um lance')


def _sono(E):
    """fecha o que ficou aberto sem ele, e adormece quem ficou 56 dias a mais de 3 estradas"""
    import estado, regiao
    F = [k for k in E['lugares'] if _tipo_de(k)]; eu = R._eu(E)
    if not F or not eu: return
    lid = E['gente'][eu]['lugar']; s = regiao.saltos(E, lid, False); lon = dict(R._oc(E, 'reinos/longe') or {}); d = _dia(E); novo = {}; ef = []
    for k in F:
        if not _acesa(E, k):
            if k != lid: ef += [y for y in _reabre(E, k, False) if lid not in E['lugares'][y[1]]['ponta'] and y not in ef]
            continue
        if s.get(k, 99) <= V.DORME['longe'] or k == lid: continue
        novo[k] = lon.get(k, d)
        if d - novo[k] >= V.DORME['dias']: dorme(E, k); novo.pop(k)
    if novo != lon: ef.append(['mundo', 'oculto', 'reinos/longe', 'poe', novo])
    ef = [y for y in ef if y[0] != 'lugar' or not E['lugares'][y[1]].get('fechada')]
    if ef: estado.aplica(E, 'reino', ef, texto='(segredo do Mestre) as estradas de quem dorme')


def _papeis(E, pid):
    """o que vence hoje nos papéis desta pessoa"""
    import estado
    d = _dia(E); eu = E['gente'][pid].get('jogador'); C = V.CIDADAO
    x = _detido(E, pid)
    if x and d >= x['ate']:
        _solta(E, pid, 'a pena acabou')
        if eu: _nota(E, f"A pena acabou: {_nome(E, pid)} está solto, e limpo {R.nome_em(E, x['r'])}." + (f" Mas expulso de lá: tem até o Dia {y[0]} para sair." if (y := _expulso(E, pid).get(x['r'])) else ''))
    _expulso_anda(E, pid)
    for r, y in list((_m(E, pid, 'procurado') or {}).items()):
        if d - y['desde'] >= V.PROCURADO['limpa'] and not _preso_ao_no(E, pid, r): estado.aplica(E, 'reino', perdoa(E, pid, r), quem=[pid], texto=f"um ano limpo: {_nome(E, pid)} é menos procurado {R.nome_em(E, r)}")
    for r, y in list((_m(E, pid, 'acusado') or {}).items()):
        if d > y['ate']:
            estado.aplica(E, 'reino', [_com(E, pid, 'acusado', r, None)] + procura(E, pid, r, y['g'], y['por']), quem=[pid], texto=f"{_nome(E, pid)} não contestou a acusação {R.nome_em(E, r)}")
            if eu: _nota(E, f"A acusação {R.nome_em(E, r)} ficou sem resposta: procurado, com {R.pena(grau(E, pid, r))}.")
    cs = _m(E, pid, 'cidadania') or {}
    for r, c in list(cs.items()):
        if c.get('perdeu'): continue
        fim = None; n = dict(c)
        if r == 'r_quitania' and deve(E, pid) <= 0: fim = 'não deve mais nada a ninguém'
        if c.get('deve') and not fim:
            if not c.get('chamado') and any(R.estado_par(E, r, o) == 'guerra' for o in R.TODOS if o != r) and c['deve'] > d + C['guerra']: n.update(deve=d + C['guerra'], chamado=True)
            if d > c['deve']: n.update(faltas=c.get('faltas', 0) + 1, deve=c['deve'] + C['cada'], muro=0)
            if n['faltas'] >= C['faltas']: fim = 'dois deveres faltados'
        if not fim and n == c: continue
        t = f"{_nome(E, pid)} deixa de ser {R.nome_de(E, r)}: {fim}" if fim else f"Há guerra {R.nome_em(E, r)}, e chamam {_nome(E, pid)}: o dever vence no Dia {n['deve']}" if n.get('chamado') and not c.get('chamado') else f"{_nome(E, pid)} faltou ao dever {R.nome_de(E, r)}"
        estado.aplica(E, 'reino', [_perde_cid(E, pid, r) if fim else _com(E, pid, 'cidadania', r, n)], quem=[pid], texto=t)
        if eu: _nota(E, t + '.')
    _dois_juramentos(E, pid)


def _dois_juramentos(E, pid):
    """cidadão de dois reinos cujo par chega ao fecho: 14 dias para escolher, e quem não escolhe perde os dois"""
    import estado
    d = _dia(E); x = _m(E, pid, 'escolhe'); cs = [r for r in R.TODOS if cidadao(E, pid, r)]
    if not x:
        if len(cs) < 2: return
        par = next(((a, b) for i, a in enumerate(cs) for b in cs[i + 1:] if R.estado_par(E, a, b) in ('fecho', 'guerra')), None)
        if not par: return
        estado.aplica(E, 'reino', [_poe(pid, 'escolhe', dict(entre=list(par), ate=d + V.CIDADAO['escolhe']))], quem=[pid], texto=f"{R.nome(E, par[0])} e {R.nome(E, par[1])} fecharam um para o outro, e {_nome(E, pid)} jurou aos dois")
        if E['gente'][pid].get('jogador'): _nota(E, f"OS DOIS JURAMENTOS: {R.nome(E, par[0])} e {R.nome(E, par[1])} fecharam um para o outro. Até o Dia {d + V.CIDADAO['escolhe']} ele escolhe, lá, com `reinos.py jura REINO`; sem escolher, perde os dois.")
        return
    if any(not cidadao(E, pid, r) for r in x['entre']) or R.estado_par(E, *x['entre']) not in ('fecho', 'guerra'): estado.aplica(E, 'reino', [_poe(pid, 'escolhe', None)], quem=[pid], texto=f"ninguém mais cobra a escolha de {_nome(E, pid)}"); return
    if d <= x['ate']: return
    if not E['gente'][pid].get('jogador'): ef = [_perde_cid(E, pid, x['entre'][1])]      # a gente do mundo escolhe onde nasceu
    else:
        ef = [_perde_cid(E, pid, x['entre'][0])]; m = dict(ef[0][4] or {}); y = _perde_cid(E, pid, x['entre'][1])[4] or {}
        m.pop(x['entre'][1], None)
        if (y.get(x['entre'][1]) or {}).get('perdeu'): m[x['entre'][1]] = y[x['entre'][1]]
        ef = [_poe(pid, 'cidadania', m or None)]; _nota(E, f"Não escolheu: {_nome(E, pid)} não é mais {R.nome_de(E, x['entre'][0])} nem {R.nome_de(E, x['entre'][1])}.")
    estado.aplica(E, 'reino', ef + [_poe(pid, 'escolhe', None)], quem=[pid], texto=f"{_nome(E, pid)} calou, e os dois reinos o riscaram" if E['gente'][pid].get('jogador') else f"{_nome(E, pid)} fica com {R.nome(E, x['entre'][0])}")


PAPEIS = ('detido', 'procurado', 'acusado', 'cidadania', 'escolhe', 'expulso')
def virada(E):
    if not R.vale(E): return
    import estado, regiao
    d = _dia(E); eu = R._eu(E); sem = d % 7 == R.SEMANA; lua = d % 28 == R.SEMANA
    # a gente com papel: poucos, e só eles
    L = [k for k, p in E['gente'].items() if p.get('estado') == 'vivo' and (m := p.get('marca')) and any(m.get(x) for x in PAPEIS + ('senhorio', 'cacador'))]
    for k in L:
        _papeis(E, k)
        if _m(E, k, 'cacador'): _cacador_anda(E, k)
        if _m(E, k, 'senhorio'):
            _sem_aluguel(E, k); _terra_prazos(E, k)
            if _m(E, k, 'senhorio') and sem: _terra_semana(E, k)
            if _m(E, k, 'senhorio') and E['gente'][k].get('jogador') and d - (_m(E, k, 'senhorio').get('juizo') or d) >= V.SENHOR['juizo']: _julga(E, k)
        if lua: _caca(E, k)
    if not eu: return
    lid = E['gente'][eu]['lugar']; r = R.reino_de(E, lid)
    if r == 'r_mares' and not estado.fora(E, eu): estado.aplica(E, 'reino', [_poe(eu, 'noites_mar', (_m(E, eu, 'noites_mar') or 0) + 1)], quem=[eu], onde=lid, texto='(segredo do Mestre) mais uma noite na água')
    if lid in V.PONTES and not estado.fora(E, eu):            # um dia na ponte deixa ver mais uma pista do que ela esconde (quem a põe em cena é o Mestre: so_mestre)
        x = R._oc(E, 'reinos/segredo') or {}
        if x.get(lid, 0) < 3: estado.aplica(E, 'reino', [['mundo', 'oculto', 'reinos/segredo', 'poe', dict(x, **{lid: x.get(lid, 0) + 1})]], texto='(segredo do Mestre) um dia na ponte: mais uma pista à vista')
    # o direito de seguir abre a estrada da primeira cidade
    if lid in V.PONTES:
        r = E['lugares'][lid]['reino']; ab = (_m(E, eu, 'passagem') or {}).get(r); c = TR.PRIMEIRA[r]
        if ab is not None and d >= ab and c not in E['lugares']: acorda(E, c); _nota(E, f"A estrada {estado.de(E, lid)} para dentro está aberta: {E['lugares'][c]['nome']}, a {V.LONGE_DA_PONTE} blocos.")
    if sem:
        _ponte_por_lance(E); _sono(E); _casa_paga(E, eu)
        for k in acesas(E, 'cidade'): _repoe(E, k)
    if lua and not estado.fora(E, eu): _senhor_daqui_julga(E, eu)


# ==================== A TELA E OS PONTOS ====================
def voce_de(E, pid):
    import estado
    L = []; x = _detido(E, pid); d = _dia(E)
    if x: L.append(f"DETIDO {estado.em(E, x['onde'])} até o Dia {x['ate']}: não parte; fala e trabalha ali. `reinos.py solta fiador=QUEM` ou `solta foge`.")
    for r, y in (_m(E, pid, 'procurado') or {}).items(): L.append(f"Procurado {R.nome_em(E, r)}, com {R.pena(y['g'])}" + (f" ({y['premio']} de prata)" if y.get('premio') else '') + (': enquanto dever do que se executou, nem o tempo nem o serviço lhe limpam o nome (`reinos.py no`).' if _preso_ao_no(E, pid, r) else f": {R.pena_desce(y['g'])} no Dia {y['desde'] + V.PROCURADO['limpa']}, ou com três dias de serviço a um capitão (`reinos.py jura REINO limpa`)."))
    for r, (s, la) in _expulso(E, pid).items():
        fim = _m(E, pid, 'expulso')[r] + V.EXPULSO_DIAS; L.append(f"Expulso {R.nome_de(E, r)}: " + (f"tem até o Dia {s} para sair; ficando, o nome dele entra na lista" if la and d <= s else 'já devia ter saído' if la else 'nem a ponte nem o barco o levam') + f". A expulsão acaba no Dia {fim}.")
    for r, y in (_m(E, pid, 'acusado') or {}).items(): L.append(f"Acusado {R.nome_em(E, r)}: contesta-se lá até o Dia {y['ate']} (`reinos.py jura {r[2:]} contesta`).")
    for r, c in (_m(E, pid, 'cidadania') or {}).items():
        if not c.get('perdeu'): L.append(f"Cidadão {R.nome_de(E, r)}" + (f": o dever vence no Dia {c['deve']} (peça Incomum ou melhor, 3 dias de muro ou {V.CIDADAO['prata']} de prata)" if c.get('deve') else '') + (f"; já faltou {c['faltas']}" if c.get('faltas') else '') + '.')
    if (y := _m(E, pid, 'escolhe')): L.append(f"Jurou a dois que se fecharam ({R.nome(E, y['entre'][0])} e {R.nome(E, y['entre'][1])}): escolhe até o Dia {y['ate']}, ou perde os dois.")
    if (s := _m(E, pid, 'senhorio')): L += _terra_diz(E, pid, s)
    elif direitos(E, pid): L.append('Ofereceram-lhe terra: `reinos.py terra`.')
    for r, y in (_m(E, pid, 'retido') or {}).items(): L.append(f"Guardado na ponte {R.nome_de(E, r)}: {estado.tantos(len(y.get('itens') or []) + len(y.get('carga') or {}), 'coisa')}; volta na saída.")
    return L


def voce(E): eu = R._eu(E); return voce_de(E, eu) if eu else []
def mesa(E):
    """uma linha, curta: só o que prende ou vence em 30 dias"""
    import estado
    eu = R._eu(E); d = _dia(E)
    if not eu: return []
    L = []; x = _detido(E, eu); s = _m(E, eu, 'senhorio')
    if x: L.append(f"DETIDO até o Dia {x['ate']}")
    if (y := _m(E, eu, 'escolhe')): L.append(f"dois juramentos: escolher até o Dia {y['ate']}")
    L += [f"expulso {R.nome_de(E, r)}: " + (f'sair até o Dia {k}' if d <= k else 'já devia ter saído') for r, (k, la) in _expulso(E, eu).items() if la]
    L += [f"dever {R.nome_a(E, r)}: Dia {c['deve']}" for r, c in (_m(E, eu, 'cidadania') or {}).items() if c.get('deve') and not c.get('perdeu') and c['deve'] - d <= V.CIDADAO['avisa']]
    if s and s['deve'] - d <= V.SENHOR['avisa']: L.append(f"a terra pede um homem armado: Dia {s['deve']}")
    L += [f"procurado com {R.pena(c['g'])} ({R.nome(E, r)})" for r, c in (_m(E, eu, 'procurado') or {}).items() if c['g'] >= 2]
    if not L: return []
    n = next((n for n in range(len(L), 1, -1) if len('; '.join(L[:n]).encode()) <= MESA_LINHA), 1)      # a linha é uma só, e curta: o que prende vem primeiro, e o resto está em `reinos.py jura`
    return ['**Papéis**: ' + '; '.join(L[:n]) + (f'; +{len(L) - n} em `reinos.py jura`' if n < len(L) else '')]
MESA_LINHA = 140


def retomar(E):
    eu = R._eu(E); return [x for x in voce_de(E, eu) if 'Dia' in x or x.startswith('Procurado')] if eu else []


def so_mestre(E):
    """o que dorme, o que está aceso, e a pista da ponte onde ele está"""
    import tabelas_segredo as TS
    F = [k for k in E['lugares'] if _tipo_de(k)]; eu = R._eu(E)
    if not F: return []
    L = ['As terras de fora: ' + '; '.join(f"{E['lugares'][k]['nome']} {'acesa' if _acesa(E, k) else 'dorme'}" for k in F) + '. Cofres: ' + ', '.join(f"{R.nome(E, r)} {R.cofre(E, r)}" for r in R.IDS) + '.']
    lid = E['gente'][eu]['lugar'] if eu else None; s = (TS.REINOS.get('SEGREDO_PONTE') or {}).get(lid)
    if s: n = (R._oc(E, 'reinos/segredo') or {}).get(lid, 0); L.append(f"O segredo {E['lugares'][lid]['nome']}: {s['t']}. Pistas ({n} de {len(s['p'])} já à vista; uma por dia que ele passa ali): {' · '.join(s['p'][:n]) or 'nenhuma ainda'}. A seguinte: {(s['p'][n:] or ['não há'])[0]}. E se: {s['se']}.")
    return L


def ver(E, pid, r):
    if r == R.HOJE: return []
    L = []; C = V.CIDADAO
    if cidadao(E, pid, r): L.append('- Ele é da terra.')
    elif R.sabe(E, pid, r, 'ponte'): L.append('- Para ser da terra: ' + {'r_orvalia': f"tom {C['tom']} e alguém de tom 3 que responda por ele", 'r_quitania': f"dever {C['deve']} ou mais; quem se quita deixa de ser", 'r_grundar': 'o nome na pedra', 'r_mares': f"dormir {C['noites']} noites e puxar corda"}[r] + ' (`reinos.py jura`).')
    return L


@G.em('fala.conta', ordem=41)
def _fala_procurado(E, pid, ouvinte, degrau, jeito):
    """a guarda não conversa com cartaz: grau 2 ou mais, −2"""
    if not ouvinte or not R.vale(E) or E['gente'][ouvinte].get('papel') not in ('guarda', 'capitão'): return []
    r = R.de(E, ouvinte); return [(V.PROCURADO['fala'], f'procurado {R.nome_em(E, r)}, e quem ouve é da guarda')] if grau(E, pid, r) >= 2 else []


@G.em('peca.preco', ordem=60)
def _contrabando(preco, E, lid, it):
    """na Barra compram sem ver a marca, e de quem foge pagam melhor: a peça vale 20% a mais para quem o cartaz procura"""
    if lid != 'barra' or not R.vale(E): return preco
    eu = R._eu(E); return preco * (1 + V.PROCURADO['contrabando']) if eu and E['gente'][eu].get('lugar') == lid and any(x['g'] >= 2 for x in (_m(E, eu, 'procurado') or {}).values()) else preco


@G.em('viagem.bloco')
def _patrulha(E, pid, v):
    """a patrulha que lê o cartaz: quem é procurado no grau 2 ou mais, na estrada do reino que o procura"""
    if not R.vale(E) or not _m(E, pid, 'procurado'): return []
    import estado
    r = R.reino_de(E, v['estrada']); fr = E['lugares'][v['estrada']].get('fora'); r = fr or r
    if grau(E, pid, r) < 2 or estado.sorte(E, f'reinos|patrulha|{pid}').random() >= V.PROCURADO['patrulha']: return []
    lid = v['para']; n = min(E['gente'][pid]['moedas'], V.PROCURADO['multa'])
    if n < V.PROCURADO['multa']:
        estado.aplica(E, 'reino', [_poe(pid, 'visto_em', dict(lid=lid, dia=_dia(E)))], quem=[pid], texto=f"uma patrulha reconhece {_nome(E, pid)} pelo cartaz, e ele escapa"); return ['Uma patrulha compara a cara dele com um papel. Ele sai da estrada a tempo, mas agora sabem por onde anda.']
    estado.aplica(E, 'reino', [['pessoa', pid, 'moedas', 'soma', -n], ['estoque', lid, 'prata', 'soma', n]], quem=[pid], texto=f"uma patrulha reconhece {_nome(E, pid)} pelo cartaz: {n} de prata para rasgar o papel")
    return [f'Uma patrulha compara a cara dele com um papel. {n} de prata, e o papel vai ao vento.']


@G.em('heranca')
def _heranca(E, morto, herdeiro):
    """a terra passa ao herdeiro, se o selo que a deu ainda está de pé; o que ficou guardado na ponte também"""
    if not R.vale(E) or herdeiro not in E['gente']: return []
    s = _m(E, morto, 'senhorio'); ef = []; est, L = R.coroa(E)
    if s and not _m(E, herdeiro, 'senhorio') and not s.get('caiu') and (est != 'una' or not L or not s.get('selo') or s['selo'] in L): ef.append(_poe(herdeiro, 'senhorio', dict(s, como=f"herdou de {_nome(E, morto)}")))
    if _m(E, morto, 'retido'): ef.append(_poe(herdeiro, 'retido', _m(E, morto, 'retido'))); ef.append(_poe(herdeiro, 'estada', _m(E, morto, 'estada')))
    return ef


COMANDOS = {'passa': (passa, 'passa [mostra|esconde|paga|guia]'), 'jura': (jura, 'jura REINO [prata|muro|ITEM|limpa|contesta]'), 'terra': (terra, 'terra [compra|courela|pedreira|portagem LUGAR|colhe|homem ITEM|cobra|poupa|larga]'), 'solta': (solta, 'solta fiador=QUEM|foge')}
