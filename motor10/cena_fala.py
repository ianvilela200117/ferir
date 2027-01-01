#!/usr/bin/env python3
"""cena_fala.py: MOTOR 10, A VARIEDADE, área 11, parte 3: FALAR no meio da luta, poupar, prender, os VIVOS, a LEI do lugar e a PALAVRA (11_luta.md §4 e §7; os números: tabelas_cena_fala.py).

Quem pendura os pontos é a `cena`, que chama as funções daqui pelo nome (só `luta.errou` está aqui, porque ela não o usa). Sem luta com coisa, índole ou fala, nada se lê nem se rola.

Na luta (`falar`, `de chapa`, `amarrar`, `acabar`, `tomar`): as ordens de sempre, `NOME: ...`.
  falar JEITO com ALVO [por EXTRA]     ameaca · oferta (por 12 prata | 2 comida | conserto | passagem) · insulto · nome (por NOME DELE) · largar · tregua · semear (por 1 a 7) · blefe · aviso · baixo
  falar sim | falar nao                a resposta ao que o inimigo propôs
  falar embora | falar recolher NOME | falar pergunta        o que se faz na trégua
  de chapa [em ALVO] · de fio · amarrar NOME · acabar NOME · tomar chifre de NOME
Depois da luta (os comandos saem pelo `indole.py`): `presos`, `pergunta NOME`, `destino CHAVE [NOME|todos]`."""
import re, sys, unicodedata

import tabelas as T
import tabelas_cena_fala as F
import ganchos as G


def _L(): import luta; return luta
def _C(): import cena; return cena
def _I(): import indole; return indole
def _est(): import estado; return estado


def _raso(t):
    return ' '.join(''.join(c for c in unicodedata.normalize('NFD', str(t).lower()) if not unicodedata.combining(c)).split())


def _f0(S):
    """a conta das falas; só a AÇÃO (e a ordem) a criam: pergunta de tela lê com S.get('fala')"""
    return S.setdefault('fala', dict(n=dict(A=0, B=0), ditas=[], tregua=None, parou=False, prom=[], cego={}, raiva={}, nome={}, duvida={}, sem_chefe={}, animo={}, mentiu=[], matou=[],
                                     engoliu={}, sabe_meu=[], tirou=0, pede=None, ultima_B=-9))


def _fl(S, k): return (S.get('fala') or {}).get(k) or {}


def _gente(f): return (not f.get('bicho') or bool(f.get('povo'))) and not _L().tem(f, 'sem vida')


def _chefe(S, lado):
    """o cabeça de um lado, de pé ou não: o cabo que a índole marcou; o líder; o de maior nível"""
    L = [o for o in S['L'] if (o.get('lado0') or o['lado']) == lado and _gente(o)]
    if not L: return None
    n = (S.get('ind') or {}).get('cabo')
    return next((o for o in L if o['nome'] == n), None) or next((o for o in L if o.get('controla')), None) or next((o for o in L if o.get('lider')), None) or max(L, key=lambda o: o.get('nivel', 0))


def _est_rea(S, f, k):
    if not S.get('var'): return False
    import reacoes; return reacoes.esta(S, f, k)


def _tregua(S):
    """a trégua que VALE nesta rodada, ou None (a que se pediu nesta rodada só vale na que vem)"""
    t = (S.get('fala') or {}).get('tregua')
    return t if t and t['r'] <= S['r'] <= t['ate'] else None


def sem_olho(S, f):
    """o insultado que não olha: a Lei do Olho o conta como quem já agiu"""
    return _fl(S, 'cego').get(f['nome'], -1) >= S['r']


def _sabe_ind(S, alvo):
    k = (alvo.get('ind') or {}).get('k')
    return bool(k) and bool(_I().sabe_S(S, k))


def _meu(S, f, k, falta=0):
    """o que o personagem traz para a conversa (posto em `cenario`; no banco, o lutador ou nada)"""
    v = ((S.get('cena_fala') or {}).get(f['nome']) or {}).get(k)
    return f.get(k, falta) if v is None else v


def _bolsa(S, f):
    b = _meu(S, f, 'bolsa', 0 if S.get('mundo') else 200)
    return b - sum(n for q, _, t, n in (S.get('fala') or {}).get('prom', []) if q == f['nome'] and t == 'prata')


def preco(S, alvo):
    """o que ele quer em prata; o cabeça cobra o triplo, e leva os que sobraram"""
    n = _I().quer_dinheiro(S, alvo)
    return n * 3 if alvo is _chefe(S, alvo['lado']) and len(_L().de_pe(S, alvo['lado'])) > 1 else n


def _extra(extra):
    """o `por ...` lido: (tipo, número, texto)"""
    t = _raso(extra or '')
    m = re.match(r'^(\d+)\s*(prata|comida)?$', t)
    if m: return (m.group(2) or 'numero', int(m.group(1)), t)
    return ('texto', 0, t)


def _fato(S, f, n, alvo):
    """o fato de número n serve contra este alvo, e quem fala o vê?"""
    L = _L(); lado = alvo['lado']; ch = _chefe(S, lado); pe = L.de_pe(S, lado)
    if n == 1: return bool(ch) and ch['pv'] >= ch['pvmax'] and sum(1 for o in S['L'] if o['lado'] == lado and o['estado'] in ('caido', 'morto')) >= 2
    if n == 2: return bool(ch) and ch in pe and len(pe) > 1 and ch['x'] == (max if lado == 'B' else min)(o['x'] for o in pe)
    if n == 3: return bool(ch) and ch.get('curado', 0) > 0 and any(o is not ch and o['pv'] < o['pvmax'] * .25 for o in pe)
    if n == 4: return any(o['lado'] == lado and o['estado'] in ('caido', 'morto') and not any(L.dist(o, a) <= 1 for a in pe) for o in S['L'])
    if n == 6: return any((L.por_nome(S, v) or {}).get('lado') == lado or (L.por_nome(S, v) or {}).get('lado0') == lado for _, v in S.get('poupou') or ())
    mo = (S.get('ind') or {}).get('mo')
    if n == 5: return mo in ('soldo', 'ordem') and _sabe_ind(S, alvo)
    if n == 7: return mo == 'divida' and _sabe_ind(S, alvo)
    return False


def por_que_nao(S, f, jeito, alvo, extra=None):
    """por que esta fala não cabe (texto que só diz o que se vê), ou None. PURA"""
    L = _L(); d = F.FALA.get(jeito)
    if not d: return f"não há esse jeito de falar; há: {', '.join(F.FALA)}"
    if f['estado'] != 'pe': return f"{f['nome']} não está de pé"
    if _est_rea(S, f, 'calado'): return f"{f['nome']} está sem voz"
    if (S.get('fala') or {}).get('n', {}).get(f['lado'], 0) >= F.FALAS_POR_LADO: return f'já se falou {F.FALAS_POR_LADO} vezes do seu lado nesta luta'
    if not alvo or alvo['estado'] != 'pe' or alvo is f: return 'não há com quem falar ali'
    if jeito == 'aviso':
        if alvo['lado'] != f['lado']: return 'aviso se grita para um dos seus'
        if (S.get('fala') or {}).get('aviso_r') == S['r']: return 'já se gritou um aviso nesta rodada'
        if L.dist(f, alvo) > F.OUVE: return f"{alvo['nome']} está longe demais para ouvir"
        return None
    if alvo['lado'] == f['lado']: return 'isso se diz a quem está do outro lado'
    if L.tem(alvo, 'sem vida') or _est_rea(S, alvo, 'confuso'): return f"{alvo['nome']} não ouve"
    if not _gente(alvo) and jeito not in ('baixo', 'ameaca'): return 'bicho não entende isso (`baixo` ou `ameaca`)'
    if L.dist(f, alvo) > F.OUVE: return f"{alvo['nome']} está longe demais para ouvir"
    if jeito not in ('tregua', 'largar') and S.get('cena') and _C().veda(S, f, alvo): return 'há uma porta trancada entre os dois'
    if jeito == 'largar' and alvo['lado'] == 'B' and (S.get('ind') or {}).get('rende') is False: return 'aqui ninguém mais se ajoelha'
    if jeito == 'largar' and not (alvo['abalado'] or alvo.get('acuado') or alvo['pv'] < alvo['pvmax'] * .25): return f"{alvo['nome']} ainda não está para largar nada (abalado, acuado ou abaixo de um quarto)"
    if jeito == 'baixo':
        if _gente(alvo): return 'falar baixo é com bicho'
        if any(o['pv'] < o['pvmax'] for o in S['L'] if o['lado'] == alvo['lado']): return 'já houve sangue: ele não deixa mais ninguém ir'
    if jeito == 'tregua':
        if (S.get('fala') or {}).get('tregua'): return 'a trégua já foi pedida'
        if alvo is not _chefe(S, alvo['lado']): return 'trégua se pede a quem comanda'
        if (f.get('ind') or {}).get('k') not in ('couro_velho', 'segundo') and sum(_quatro(S, f)) < 2: return 'ninguém ali tem por que parar ainda (pede duas de quatro: ninguém deles caiu, ou caiu gente dos dois lados; o chefe deles abaixo da metade; três rodadas; gente de pé quase igual)'
    if jeito == 'semear':
        if alvo is _chefe(S, alvo['lado']): return 'a dúvida se semeia em quem obedece'
        n = _extra(extra)[1]; servem = [k for k in F.FATO if _fato(S, f, k, alvo)]
        if not servem: return 'não há, no que você vê, um fato que sirva contra o chefe deles'
        if extra and n not in servem: return 'esse fato não é verdade aqui. Servem: ' + '; '.join(f'{k}: {F.FATO[k]}' for k in servem)
    if jeito == 'oferta' and _raso(extra or '') == 'passagem' and alvo.get('controla') and not f.get('controla'):      # o inimigo vende a passagem: quem paga é o personagem
        return f"{alvo['nome']} não tem com que pagar a passagem" if preco(S, f) > _bolsa(S, alvo) else None
    if jeito == 'oferta':
        t, n, txt = _extra(extra)
        if t in ('prata', 'numero', 'texto') and txt not in ('conserto', 'passagem'):
            if t == 'texto' and txt: return 'oferta se faz `por 12 prata`, `por 2 comida`, `por conserto` ou `por passagem`'
            q = n or preco(S, alvo)
            if q < preco(S, alvo): return f'por menos de {preco(S, alvo)} de prata ele nem ouve'
            if q > _bolsa(S, f): return f"{f['nome']} não tem {q} de prata por prometer"
        if t == 'comida' and (n < F.COMIDA_BASTA or n > _meu(S, f, 'comida', 0 if S.get('mundo') else 9)): return f'comida: pelo menos {F.COMIDA_BASTA}, e que você leve'
        if txt == 'conserto':
            if not _meu(S, f, 'forja', f.get('mao_of', 0)): return f"{f['nome']} não sabe consertar"
            if _meu(S, f, 'prometeu', 0) or any(q == f['nome'] and t2 == 'conserto' for q, _, t2, _n in (S.get('fala') or {}).get('prom', [])): return 'já há um conserto prometido'
        if txt == 'passagem' and preco(S, alvo) * (2 if S['r'] > 1 else 1) > _bolsa(S, f): return 'a passagem custa mais do que você tem'
    return None


def _quatro(S, f):
    """as quatro condições da trégua"""
    L = _L(); meu, deles = f['lado'], L.outro(f['lado']); caiu = lambda l: any(o['lado'] == l and o['estado'] in ('caido', 'morto') for o in S['L']); ch = _chefe(S, deles)
    return (not caiu(deles) or caiu(meu) and caiu(deles), bool(ch) and ch['pv'] < ch['pvmax'] * .5, S['r'] >= 3, abs(len(L.de_pe(S, meu)) - len(L.de_pe(S, deles))) <= 1)


def _parcelas(S, f, jeito, alvo, extra):
    """as parcelas da HORA: [(chave, número, o personagem sabe)]. PURA"""
    L = _L(); H = F.HORA; P = []; fl = S.get('fala') or {}
    def p(k, n=None, sabe=True): P.append((k, H[k] if n is None else n, sabe))
    r = alvo['pv'] / max(1, alvo['pvmax'])
    if r < .25: p('alvo_25')
    elif r < .5: p('alvo_50')
    if alvo.get('acuado'): p('acuado')
    elif alvo['abalado']: p('abalado')
    ch = _chefe(S, alvo['lado'])
    if ch and ch is not alvo and ch['estado'] != 'pe': p('chefe_caiu')
    eles, nos = len(L.de_pe(S, alvo['lado'])), len(L.de_pe(S, f['lado']))
    if nos >= 2 * eles: pass
    if eles < nos: p('em_menos')
    elif eles >= 2 * nos: p('em_dobro')
    if f['pv'] < f['pvmax'] * .25: p('voce_25')
    if S['r'] >= 2 and not f.get('golpes') and not f.get('feriu_t'): p('feriu_ninguem')
    ind = S.get('ind') or {}; t = _extra(extra)[2]; mo = ind.get('mo')
    if t == 'medo' and ind.get('teme') and alvo['lado'] == 'B': p('sabe_medo', sabe=_sabe_ind(S, alvo))
    if t in _motivos():
        p('sabe_motivo' if t == mo else 'errou_motivo', sabe=_sabe_ind(S, alvo))
    if _meu(S, f, 'cumpriu', 0): p('cumpriu')
    if ind.get('rende') is False and f['lado'] == 'A' or _meu(S, f, 'quebrou', 0): p('quebrou')
    if any((L.por_nome(S, v) or {}).get('lado0', (L.por_nome(S, v) or {}).get('lado')) == alvo['lado'] for q, v in S.get('poupou') or () if q == f['nome']): p('poupou')
    if f['nome'] in fl.get('matou', ()) or any(q == f['nome'] for q, _ in S.get('rendido_morto') or ()):
        if jeito == 'ameaca': p('matou_caido_ameaca')
        elif jeito in F.PEDE: p('matou_caido_pede')
    if any(q == f['nome'] and j == jeito and a == alvo['nome'] for _, q, j, a, _p in fl.get('ditas', ())): p('segunda')
    if f['nome'] in fl.get('mentiu', ()): p('mentiu')
    if (fl.get('nome') or {}).get(alvo['nome'], [None, -1])[0] == f['nome'] and fl['nome'][alvo['nome']][1] >= S['r']: p('trocou_nome')
    if f['nome'] in alvo.get('nome_errado', ()): p('errou_nome')
    if jeito == 'oferta':
        e = _extra(extra)
        if e[0] == 'comida' and mo != 'fome': p('sem_fome', sabe=_sabe_ind(S, alvo))
        if e[2] == 'conserto': p('forja', min(F.FORJA_ATE, _meu(S, f, 'forja', f.get('mao_of', 0))))
    if jeito == 'blefe' and any(c[0] == 'sino' for c in S.get('conta') or ()): p('aviso_ronda', 6)
    if jeito == 'baixo' and alvo.get('bicho') not in _meu(S, f, 'esp', ()): p('sem_pagina_bicho')
    return P


def _motivos():
    import tabelas_indole as TI; return TI.MOTIVOS


def conta(S, f, jeito, alvo, extra=None):
    """None se não cabe. PURA. dict(precisa, chance, vista, parc=[(chave, n, sabe)], r, sabido): o que ele não sabe entra na conta (chance) e não no que se mostra (vista)"""
    if por_que_nao(S, f, jeito, alvo, extra): return None
    if jeito == 'aviso': return dict(precisa=0, chance=1.0, vista=1.0, parc=[], r=2, sabido=True)
    base = F.BASE[jeito] + alvo['vontade_b'] + alvo.get('coragem', 0)
    soma = T.bonus_luta((f.get('atributos') or {}).get(F.FALA[jeito]['atr'], 50))
    parc = _parcelas(S, f, jeito, alvo, extra)
    r = _I().fala_resp(S, alvo, jeito, extra) if alvo.get('ind') else 0
    sabe = _sabe_ind(S, alvo) if alvo.get('ind') else True
    vende = not (jeito == 'oferta' and (S.get('ind') or {}).get('mo') in ('fe', 'vinganca') and alvo['lado'] == 'B')      # quem veio por fé ou por vingança não vende: só se descobre ouvindo o não
    precisa = base - soma - sum(n for _, n, _ in parc) - (4 * r if r in (1, -1) else 0)
    chance = 0.0 if r == 'x' or not vende else 1.0 if r == 2 else _C().chance2(precisa)
    vis = base - soma - sum(n for _, n, s in parc if s) - (4 * r if sabe and r in (1, -1) else 0)
    vista = (0.0 if r == 'x' else 1.0 if r == 2 else _C().chance2(vis)) if sabe else _C().chance2(vis)
    return dict(precisa=precisa, chance=chance, vista=vista, parc=parc, r=r, vende=vende, sabido=abs(vista - chance) < 1e-9 and sabe and all(s for _, _, s in parc))


# ---------- os efeitos ----------
def _persegue(S, o, f):
    if not o.get('cacado'): o['cacado'] = f['nome']      # o alvo posto por outro dono não se sobrescreve


def _sai(S, o, estado, txt=None):
    if _I().tira(S, o, estado, txt, quite=estado == 'saiu'):
        _f0(S)['tirou'] += 1; return True
    return False


def _paga(S, f, alvo, extra):
    fl = _f0(S); t, n, txt = _extra(extra); L = _L()
    if txt == 'conserto': pago = ('conserto', 0)
    elif txt == 'passagem': pago = ('prata', preco(S, alvo) * (2 if S['r'] > 1 else 1))
    elif t == 'comida': pago = ('comida', n)
    else: pago = ('prata', n or preco(S, alvo))
    chefe = alvo is _chefe(S, alvo['lado'])
    fl['prom'].append([f['nome'], alvo['nome'], pago[0], pago[1]])
    que = 'a palavra do conserto' if pago[0] == 'conserto' else f'{pago[1]} de {pago[0]}'
    todos = list(L.de_pe(S, alvo['lado'])) if chefe else [alvo]
    for o in todos:
        if not _gente(o): continue
        _sai(S, o, 'saiu', f"{o['nome']} leva {que} e vai embora" if o is alvo else f"{o['nome']} vai atrás")
    if chefe:
        if not S['fim']: _C().acordo(S, 'fala', 'o pagamento encerra a luta')
        else: S['acordo'] = 'fala'


def _bom(S, f, jeito, alvo, sobra, extra):
    fl = _f0(S); L = _L(); nm = alvo['nome']; lado = alvo['lado']
    if jeito == 'ameaca':
        alvo.setdefault('medo_fontes', {})['fala'] = min(29, 20 + max(0, sobra) // 2); L.diz(S, f'    {nm} engole seco')
    elif jeito == 'oferta': _paga(S, f, alvo, extra)
    elif jeito == 'insulto':
        fl['cego'][nm] = S['r'] + 1; alvo['guarda'] = None; _persegue(S, alvo, f); L.diz(S, f"    {nm} vem em {f['nome']} sem olhar para mais nada")
    elif jeito == 'nome':
        alvo['reac'] = 0; fl['nome'][nm] = [f['nome'], S['r'] + 1]; L.diz(S, f'    {nm} hesita')
    elif jeito == 'largar':
        _sai(S, alvo, 'rendido', f'{nm} larga a arma e SE RENDE')
    elif jeito == 'tregua':
        fl['tregua'] = dict(r=S['r'] + 1, ate=S['r'] + 1, por=f['nome'], fez={}, sobra=sobra)
        for o in S['ordens'].values():
            if isinstance(o, dict): o['tregua'] = True
        L.diz(S, '    TRÉGUA: na próxima rodada ninguém golpeia'); L._para(S, f, 'há trégua na próxima rodada (`falar embora`, `falar recolher NOME`, `falar pergunta`)')
    elif jeito == 'semear':
        fl['duvida'][nm] = S['r'] + 2; fl['sem_chefe'][lado] = True; alvo['cacado'] = None; alvo['guarda'] = None; L.diz(S, f'    {nm} olha para o próprio chefe')
    elif jeito == 'blefe':
        if (S.get('ind') or {}).get('mo') not in ('fe', 'terra'):
            for o in L.de_pe(S, lado):
                if _gente(o) and o.get('papel') != 'guarda': o.setdefault('medo_fontes', {})['fala'] = 25
        L.diz(S, '    eles olham para trás')
    elif jeito == 'baixo':
        for o in L.de_pe(S, f['lado']):
            for _ in range(3):
                nx = o['x'] - L.frente(o)
                if not L._livre(S, o, nx, False): break
                o['x'] = nx
        _C().acordo(S, 'bicho', 'o bicho deixa ir: os seus recuam devagar, e ninguém deve nada a ninguém')


def _ruim(S, f, jeito, alvo, sobra, extra):
    fl = _f0(S); L = _L(); nm = alvo['nome']; lado = alvo['lado']; dele = L.de_pe(S, lado)
    if jeito == 'ameaca':
        if sobra <= -5: _persegue(S, alvo, f); fl['raiva'][nm] = 1; L.diz(S, f"    {nm} vem em {f['nome']}")
    elif jeito == 'oferta':
        fl['cobica'] = f['nome']; L.diz(S, '    agora sabem que há prata')
        for o in dele:
            if (o.get('ind') or {}).get('k') == 'sem_nada' or (S.get('ind') or {}).get('mo') in ('soldo', 'fome'): _persegue(S, o, f)
    elif jeito == 'insulto':
        o = next((o for o in dele if o['abalado']), None)
        if o: o['abalado'] = o['acuado'] = False; L.diz(S, f"    eles riem, e {o['nome']} se refaz")
    elif jeito == 'nome': fl['sabe_meu'].append([f['nome'], nm]); L.diz(S, f"    {nm} repete o nome de {f['nome']}")
    elif jeito == 'largar': alvo['encurralado'] = True; fl['raiva'][nm] = 1; L.diz(S, f'    {nm} aperta a arma: encurralado')
    elif jeito == 'tregua':
        o = next((o for o in dele if o.get('acuado')), None) or next((o for o in dele if o['abalado']), None)
        if o:
            if o.get('acuado'): o['acuado'] = False
            else: o['abalado'] = False
        L.diz(S, '    tomam por fraqueza')
    elif jeito == 'semear': fl['animo'][lado] = fl['animo'].get(lado, 0) + 2; L.diz(S, '    o chefe ri alto, e os dele se firmam')
    elif jeito == 'blefe': fl['mentiu'].append(f['nome']); L.diz(S, '    "Mentira."')
    elif jeito == 'baixo': _persegue(S, alvo, f); L.diz(S, f'    {nm} avança no que falou')


def _aviso(S, f, ali):
    L = _L(); fl = _f0(S); fl['aviso_r'] = S['r']; nx = ali['x'] - L.frente(ali)
    L.diz(S, f"  {f['nome']}: {F.FALA['aviso']['diz'][len(fl['ditas']) % 2]} ({ali['nome']})")
    if not L._nao_anda(S, ali) and L._livre(S, ali, nx, False):
        era = ali['x']; ali['x'] = nx; L.diz(S, f"    {ali['nome']} sai do lugar (e perde uma ação no próximo turno)"); ali['atordoado'] = max(ali['atordoado'], 1)
        if S.get('var'): G.algum('luta.pisou', S, ali, era)
    else: L.diz(S, f"    {ali['nome']} não tem para onde")


def fala(S, f, jeito, alvo, extra=None, robo=False):
    """a AÇÃO de falar, por inteiro (o `luta.acao` e a índole que propõe chamam). True se se disse alguma coisa"""
    L = _L(); alvo = L.por_nome(S, alvo) if isinstance(alvo, str) else alvo
    porque = por_que_nao(S, f, jeito, alvo, extra)
    if porque:
        if robo and f['lado'] == 'B': _f0(S)['ultima_B'] = S['r']      # a tentativa do robô fica anotada: não se repete a cada ação
        if not robo: L.diz(S, f"  {f['nome']} não chega a dizer: {porque}")
        return False
    if f.get('fala_t') == f.get('turnos_n') and f.get('turnos_n'): return False
    if jeito == 'aviso': _aviso(S, f, alvo); return True
    c = conta(S, f, jeito, alvo, extra); fl = _f0(S); frase = F.FALA[jeito]['diz'][len(fl['ditas']) % 2]
    f['fala_t'] = f.get('turnos_n'); fl['n'][f['lado']] += 1
    if f['lado'] == 'B': fl['ultima_B'] = S['r']
    if alvo.get('controla') and not f.get('controla') and jeito in ('insulto', 'oferta', 'largar', 'tregua'):      # no personagem do jogador a fala vira escolha, nunca tira a mão dele
        fl['ditas'].append([S['r'], f['nome'], jeito, alvo['nome'], None])
        if fl['parou']: return True
        n = preco(S, f) if jeito == 'oferta' else 0
        fl['parou'] = True; fl['pede'] = dict(jeito=jeito, de=f['nome'], para=alvo['nome'], r=S['r'], n=n)
        o = dict(insulto=f"{f['nome']} chama {alvo['nome']} para a briga: aceitar (`falar sim`) ou engolir (`falar nao`)", oferta=f"{f['nome']} propõe: {n} de prata e vocês passam (`falar sim` ou `falar nao`)",
                 largar=f"{f['nome']} manda largar a arma (`falar sim` rende, `falar nao`)", tregua=f"{f['nome']} pede trégua (`falar sim` ou `falar nao`)")[jeito]
        L.diz(S, f"  {f['nome']} a {alvo['nome']}: {frase}"); L._para(S, alvo, o); return True
    ditas = [S['r'], f['nome'], jeito, alvo['nome'], None]; L.diz(S, f"  {f['nome']} a {alvo['nome']}: {frase}")
    t, n, txt = _extra(extra)
    if jeito == 'nome' and txt and txt != _raso(alvo.get('nome_real') or alvo['nome']): alvo.setdefault('nome_errado', []).append(f['nome'])
    if c['r'] == 'x' or not c['vende']: passou, sobra = False, -99
    elif c['r'] == 2: passou, sobra = True, 0
    else:
        d = _C().rola2(); passou, sobra = d >= c['precisa'], d - c['precisa']; L.diz(S, f"    ({d} contra {c['precisa']}{'' if passou else ': não pega'})")
    ditas[4] = passou; fl['ditas'].append(ditas)
    lado_alvo = alvo['lado']
    (_bom if passou else _ruim)(S, f, jeito, alvo, sobra if sobra != -99 else -9, extra)
    if alvo.get('ind') and alvo['lado'] == lado_alvo: _I().ouviu(S, alvo, jeito, passou, sobra, f)
    return True


def responde(S, f, sim):
    """o personagem responde ao que o inimigo propôs"""
    fl = _f0(S); p = fl.get('pede'); L = _L()
    if not p or p['para'] != f['nome']: return 'ninguém propôs nada a ele'
    fl['pede'] = None; de = L.por_nome(S, p['de']); j = p['jeito']
    if j == 'insulto':
        if sim: fl['cego'][f['nome']] = S['r'] + 1; return f"{f['nome']} vai até {p['de']}: +2 no acerto e −2 na Defesa por duas rodadas"
        fl['engoliu'][f['nome']] = 1; return f"{f['nome']} engole: −2 de coragem até o fim"
    if not sim: return f"{f['nome']} diz que não"
    if not de or de['estado'] != 'pe': return f"{p['de']} já não está para cumprir o que disse"
    if j == 'oferta':
        if p['n'] > _bolsa(S, f): return f"{f['nome']} não tem {p['n']} de prata"
        fl['prom'].append([f['nome'], p['de'], 'prata', p['n']]); _C().acordo(S, 'fala', f"{f['nome']} paga, e os dois lados se separam"); return f"{p['n']} de prata, e a estrada se abre"
    if j == 'largar': S['ordens'][f['nome']] = dict(acao='render'); f['controla'] = True; return f"{f['nome']} larga a arma"
    fl['tregua'] = dict(r=S['r'] + 1, ate=S['r'] + 1, por=p['de'], fez={}, sobra=0)
    for o in S['ordens'].values():
        if isinstance(o, dict): o['tregua'] = True
    return 'trégua: na próxima rodada ninguém golpeia'


# ---------- as ordens ----------
def _acha(S, gente, txt):
    x = _L()._quem_e(gente, txt)
    if not x: sys.exit(f"não há \"{txt}\" ali. {('Há: ' + ', '.join(o['nome'] for o in gente)) if gente else 'Não há ninguém'}. Nada mudou.")
    return x


def _ac(S, f, ac, diz):
    S['ordens'][f['nome']] = dict(acao='var', ac=list(ac), diz=diz); return ''


def ordem(S, f, txt):
    """a ordem escrita (sem o nome de quem a cumpre). None: não é daqui. Recusa: sys.exit, antes de qualquer dado e sem mudar nada"""
    if S.get('duelo') or not (S.get('mundo') or S.get('ind') or S.get('cena') or S.get('fala')): return None
    L = _L(); t = _raso(re.sub(r'["“].*?["”]', ' ', txt)); pal = t.split()
    if not pal: return None
    v = pal[0]; inimigos = L.inimigos(S, f); meus = [o for o in L.de_pe(S, f['lado']) if o is not f]
    if t == 'de fio':
        f['chapa'] = False; return f"{f['nome']} volta a bater de fio"
    if pal[:2] == ['de', 'chapa']:
        r = pal[2:]; r = r[1:] if r[:1] == ['em'] else r
        e = _acha(S, inimigos, ' '.join(r)) if r else None
        f['chapa'] = True
        if e: S['ordens'][f['nome']] = dict(acao='atacar', alvo=e['nome'])
        return f"{f['nome']} passa a bater de chapa (dano menor; o golpe que derrubaria rende). `de fio` desfaz"
    if v in ('amarrar', 'acabar'):
        caidos = [o for o in S['L'] if o['lado'] != f['lado'] and (o['estado'] in ('rendido', 'caido') or v == 'amarrar' and o['estado'] == 'pe' and o.get('trapo')) and not (v == 'amarrar' and o.get('atado'))]
        if len(pal) < 2: sys.exit(f"{v} quem? {', '.join(o['nome'] for o in caidos) or 'não há ninguém caído nem rendido'}. Nada mudou.")
        e = _acha(S, caidos, ' '.join(pal[1:]))
        r = _ac(S, f, ['fala', v, e['nome']], f"{v} {e['nome']}")
        return f"(acabar com {e['nome']}: se ele se rendeu, fama −{F.QUEBROU_FAMA} e ninguém mais se rende a você por aqui{_lei_luta(S)})" if v == 'acabar' and e['estado'] == 'rendido' else r
    if v == 'tomar':
        m = re.match(r'^tomar (?:(.*?) )?de (.+)$', t)
        if not m or (m.group(1) and m.group(1) not in ('chifre', 'bolsa', 'coisa', 'simbolo', 'prata')): return None      # a arma e o frasco são de outra área, que já leu
        e = _acha(S, inimigos, m.group(2))
        if not _tem_coisa(S, e): sys.exit(f"não há o que tomar de {e['nome']}. Nada mudou.")
        return _ac(S, f, ['fala', 'tomar', e['nome']], f"tomar coisa de {e['nome']}")
    if v != 'falar': return None
    resto = t[5:].strip()
    if resto in ('sim', 'nao'): return responde(S, f, resto == 'sim')
    if resto == 'embora' or resto == 'pergunta' or resto.startswith('recolher'):
        tg = (S.get('fala') or {}).get('tregua')
        if not tg: sys.exit('não há trégua. Nada mudou.')
        if resto == 'embora': tg['fez'][f['lado']] = 'embora'; return 'os seus vão embora quando a trégua acabar (se eles também forem)'
        if resto == 'pergunta':
            if tg.get('sobra', 0) < 5: return '"Quem nos mandou não é da sua conta."'
            return f'"Quem mandou?" Ouve-se: {_verdade_luta(S)}'
        caidos = [o for o in S['L'] if o['lado'] == f['lado'] and o['estado'] == 'caido']
        e = _acha(S, caidos, resto[8:].strip() or (caidos[0]['nome'] if caidos else '?'))
        _recolhe(S, e); return f"{e['nome']} é recolhido e sai da luta"
    m = re.match(r'^(.+?) (?:com|em) (.+?)(?: por (.+))?$', resto)
    jeitos = ', '.join(F.FALA)
    if not m: sys.exit(f'falar se escreve `falar JEITO com ALVO [por ...]`; os jeitos: {jeitos}. Nada mudou.')
    jeito = F.COMO_SE_DIZ.get(m.group(1))
    if not jeito: sys.exit(f'não há o jeito "{m.group(1)}"; há: {jeitos}. Nada mudou.')
    gente = meus if jeito == 'aviso' else inimigos
    alvo = _acha(S, gente, m.group(2)); extra = m.group(3)
    q = por_que_nao(S, f, jeito, alvo, extra)
    if q: sys.exit(q + '. Nada mudou.')
    diz = f"falar {jeito} com {alvo['nome']}" + (f' por {extra}' if extra else '')
    if jeito == 'aviso': _aviso(S, f, alvo); return ''
    return _ac(S, f, ['fala', jeito, alvo['nome'], extra], diz)


def _verdade_luta(S):
    import tabelas_indole as TI
    mo = (S.get('ind') or {}).get('mo'); d = TI.MOTIVOS.get(mo) or {}
    return d.get('verdade') or 'um nome que você não conhece'


def _tem_coisa(S, e):
    p = S.get('plano') or {}
    return bool(e.get('levou')) or p.get('k') == 'chifre' and not p.get('feito') and e['nome'] in (p.get('quem') or ())


def _recolhe(S, e):
    e['estado'] = 'saiu'; e['morte'][0] = 3; e['quite'] = True; _L()._fim(S)


def _chega_perto(S, f, e, ac):
    """anda até ficar colado; True se já está. Senão anda uma ação e repõe a ordem"""
    L = _L()
    if L.dist(f, e) <= 1: return True
    dx = 1 if e['x'] > f['x'] else -1
    k = L._anda(S, f, dx, recuo=dx != L.frente(f), ate=e) if not L._nao_anda(S, f) and not f['chao'] else 0
    if k: L.diz(S, f"  {f['nome']} vai até {e['nome']}"); f['fol'] -= 1; S['ordens'][f['nome']] = dict(acao='var', ac=list(ac), diz=f"{ac[1]} {ac[2]}", antes=S['ordens'].get(f['nome']))
    else: L.diz(S, f"  {f['nome']} não chega até {e['nome']}")
    return False


def acao(S, f, ac):
    """luta.acao: ('fala', verbo ou jeito, alvo[, extra])"""
    if not ac or ac[0] != 'fala': return False
    L = _L(); que = ac[1]; e = L.por_nome(S, ac[2]) if len(ac) > 2 and ac[2] else None
    if que == 'tregua_faz': _faz_na_tregua(S, f, ac[2]); return True
    if que in ('amarrar', 'acabar'):
        falso = bool(e and que == 'amarrar' and e['estado'] == 'pe' and e.get('trapo'))      # o joelho no chão era fingido: quem vai amarrar vê a faca
        if not e or e['estado'] not in ('rendido', 'caido') and not falso: L.diz(S, f"  já não há quem {f['nome']} {que}"); return True
        if not _chega_perto(S, f, e, ac): return True
        if falso: _I().desfaz_trapo(S, f, e, 'vai amarrar'); return True
        if que == 'amarrar': e['atado'] = True; L.diz(S, f"  {f['nome']} amarra {e['nome']} com o cinto dele"); return True
        era = e['estado']; rendeu = era == 'rendido' or e.get('quite')
        e['agressor'] = f['nome']; e['estado'] = 'morto'; e['pv'] = min(e['pv'], 0); _f0(S)['matou'].append(f['nome'])
        L.diz(S, f"  {f['nome']} acaba com {e['nome']}"); L._para(S, f, f"{e['nome']} morreu pela mão de {f['nome']}")
        if rendeu: S.setdefault('rendido_morto', []).append([f['nome'], e['nome']]); quebra_palavra(S, f, e, 'rendido')
        if S.get('var'): G.avisa('luta.caiu', S, e)
        return True
    if que == 'tomar':
        if not e or e['estado'] != 'pe' or not _tem_coisa(S, e): L.diz(S, f"  já não há o que {f['nome']} tomar"); return True
        if not _chega_perto(S, f, e, ac): return True
        b = lambda o: max(T.bonus_luta((o.get('atributos') or {}).get(k, 50)) for k in ('Força', 'Agilidade'))
        a, d = _C().rola2() + b(f), _C().rola2() + b(e)
        if a < d: L.diz(S, f"  {f['nome']} puxa e não arranca ({a} contra {d})"); return True
        e.pop('levou', None)
        p_ = S.get('plano') or {}
        if not p_.get('feito') and e['nome'] in (p_.get('quem') or ()): _I().quebra_plano(S, 'arrancaram o que ele ia usar')
        L.diz(S, f"  {f['nome']} arranca a coisa da mão de {e['nome']} ({a} contra {d})"); return True
    fala(S, f, que, e, ac[3] if len(ac) > 3 else None, robo=not f.get('controla')); return True


def _faz_na_tregua(S, f, que):
    tg = (S.get('fala') or {}).get('tregua'); L = _L()
    if not tg: return
    tg['fez'][f['lado']] = que
    if que == 'recolhe':
        e = next((o for o in S['L'] if o['lado'] == f['lado'] and o['estado'] == 'caido'), None)
        if e: L.diz(S, f"  {f['nome']} recolhe {e['nome']}"); _recolhe(S, e)
    elif que == 'embora': L.diz(S, f"  {f['nome']} junta os seus para ir embora")


def decide(S, f, pagou):
    """o robô: o que faz na trégua, e o que o inimigo diz. None nas outras horas (o banco sem índole não ganha dado nenhum)"""
    if S.get('duelo') or not (S.get('fala') or S.get('ind')) or f.get('bicho') or not _gente(f): return None
    L = _L(); tg = _tregua(S)
    if tg:
        if f['lado'] not in tg['fez']:
            pv = lambda l: sum(max(0, o['pv']) for o in L.de_pe(S, l)); mo = (S.get('ind') or {}).get('mo')
            que = 'embora' if pv(f['lado']) < .6 * pv(L.outro(f['lado'])) or f['lado'] == 'B' and mo in ('soldo', 'fome') else \
                'recolhe' if any(o['lado'] == f['lado'] and o['estado'] == 'caido' for o in S['L']) else 'nada'
            return ('fala', 'tregua_faz', que)
        return ('espera',)
    if not S.get('ind') or f['lado'] != 'B' or f.get('controla') or f['chao'] and f['pv'] >= f['pvmax']: return None
    if getattr(_C(), 'degrau', lambda S: S.get('degrau', 9))(S) < 2: return None
    if f.get('turnos_n') and f.get('fala_t') == f['turnos_n']: return None
    fl = S.get('fala') or {}
    if S['r'] - fl.get('ultima_B', -9) < 2 or fl.get('n', {}).get('B', 0) >= F.FALAS_POR_LADO: return None
    deles = L.de_pe(S, 'A'); ch = _chefe(S, 'B'); jeitos = []
    if S['r'] == 1: jeitos += ['oferta', 'ameaca']
    if any(o['lado'] == 'B' and o['estado'] in ('caido', 'morto') for o in S['L']): jeitos += ['insulto', 'tregua']
    if ch and ch['pv'] < ch['pvmax'] * .5: jeitos += ['tregua']
    if any(o['pv'] < o['pvmax'] * .25 for o in deles): jeitos += ['largar']
    melhor = None
    for j in dict.fromkeys(jeitos):
        for o in deles:
            if j == 'oferta' and not o.get('controla'): continue      # a passagem se vende a quem carrega a bolsa
            if fl.get('parou') and o.get('controla') and j != 'ameaca': continue
            if j == 'largar' and (o['pv'] >= o['pvmax'] * .25 or any(d[2] == 'largar' and (L.por_nome(S, d[1]) or {}).get('lado') == 'B' for d in fl.get('ditas', ()))): continue      # só se manda largar uma vez por luta
            if j == 'oferta': p = 1.0 if not fl.get('parou') and not por_que_nao(S, f, j, o, 'passagem') else 0
            else:
                c = conta(S, f, j, o); p = c['chance'] if c else 0
                if j == 'tregua' and o is not _chefe(S, 'A'): p = 0
            if j == 'oferta' and len(deles) > len(L.de_pe(S, 'B')): p = 0      # só quem não está em menor número cobra pedágio
            if p >= F.MINIMO_ROBO and (not melhor or p > melhor[0]): melhor = (p, j, o['nome'])
    if not melhor: return None
    return ('fala', melhor[1], melhor[2], 'passagem' if melhor[1] == 'oferta' else None)


# ---------- o resto dos pontos da luta ----------
def cenario(E, S, C):
    """o que cada um dos seus traz para a conversa"""
    estado = _est(); d = {}
    for f in S['L']:
        pid = f.get('id')
        if f['lado'] != 'A' or pid not in E['gente']: continue
        p = E['gente'][pid]; m = p.get('marca') or {}; pal = m.get('palavra_dada') or {}
        d[f['nome']] = dict(bolsa=p.get('moedas', 0), comida=(p.get('carga') or {}).get('comida', 0), forja=(p.get('maestria') or {}).get('forja', 0),
                            cumpriu=pal.get('cumpriu', 0) if p.get('fama', 0) > 20 else 0, prometeu=1 if m.get('promessa_oficio') else 0,
                            quebrou=1 if quebrou(E, p['lugar']) else 0, esp=[k[4:] for k in (m.get('caderno') or {}) if k.startswith('esp/')])
    if d: S['cena_fala'] = d


def abre(S): return None


def turno(S, f):
    fl = S.get('fala')
    if not fl: return
    if fl.get('pede') and fl['pede']['para'] == f['nome'] and fl['pede']['r'] < S['r']: _L().diz(S, f"  {responde(S, f, False)}")      # quem não responde disse não
    if fl['duvida'].get(f['nome'], -1) >= S['r']: f['cacado'] = None; f['guarda'] = None


def recusa(S, f, ac):
    if not ac: return None
    if ac[0] == 'fala' and ac[1] in F.FALA and _est_rea(S, f, 'calado'): return f"{f['nome']} está sem voz"
    if ac[0] == 'fala' and ac[1] in F.FALA and ac[1] != 'aviso' and f.get('turnos_n') and f.get('fala_t') == f['turnos_n']: return f"{f['nome']} já falou nesta vez"
    if ac[0] in ('golpe', 'lanca', 'atira', 'sopro') and _tregua(S) and not f.get('bicho'):
        o = S['ordens'].get(f['nome'])
        if not f.get('controla') or not isinstance(o, dict) or o.get('tregua'): return f"há trégua: {f['nome']} não golpeia (romper pede ordem nova)"
    return None


def opcoes(S, f):
    """no máximo uma linha: amarrar quem se rendeu ao lado, ou a melhor fala. PURA"""
    if S.get('duelo') or not (S.get('ind') or S.get('cena')) or not f.get('controla') or f['estado'] != 'pe' or S.get('degrau', 9) < 2: return []
    L = _L()
    e = next((o for o in S['L'] if o['lado'] != f['lado'] and (o['estado'] == 'rendido' or o['estado'] == 'pe' and o.get('trapo')) and not o.get('atado') and L.dist(f, o) <= 1), None)
    if e: return [dict(k='fala/amarrar', nome=f"Amarrar {e['nome']}", ordem=f"amarrar {e['nome']}", faz='não apanha a arma de volta', preco='1 ação', pode=True, porque='')]
    melhor = None
    for j in ('oferta', 'largar', 'tregua', 'semear', 'insulto', 'ameaca', 'baixo'):
        for o in L.inimigos(S, f):
            extra = None
            if j == 'semear': extra = next((str(k) for k in F.FATO if _fato(S, f, k, o)), None)
            c = conta(S, f, j, o, extra)
            if c and c['vista'] >= F.MINIMO_ROBO and (not melhor or c['vista'] > melhor[0]['vista']): melhor = (c, j, o, extra)
    if not melhor: return []
    c, j, o, extra = melhor
    if j == 'oferta': extra = f'{preco(S, o)} prata'
    return [dict(k='fala/' + j, nome=f"{F.FALA[j]['nome'].capitalize()}: {o['nome']}", ordem=f"falar {j} com {o['nome']}" + (f' por {extra}' if extra else ''),
                 faz=f"{round(100 * c['vista'])}%" + ('' if c['sabido'] else ' (?)'), preco='1 ação', pode=True, porque='')]


def lugar(S):
    if not (S.get('cena') or S.get('ind') or S.get('fala')): return []
    out = []
    r = [f"{o['nome']} ({'amarrado' if o.get('atado') else 'solto'})" for o in S['L'] if o['estado'] == 'rendido']
    if r: out.append('rendidos: ' + ', '.join(r) + (f' (`acabar NOME` custa fama −{F.QUEBROU_FAMA}' + _lei_luta(S) + ')' if any(o['estado'] == 'rendido' and o['lado'] == 'B' for o in S['L']) else ''))
    tg = (S.get('fala') or {}).get('tregua')
    if tg: out.append('trégua' if _tregua(S) else 'trégua na próxima rodada')
    return out


def linha(S, f): return ['bate de chapa'] if f.get('chapa') else []


def fixo(S, f, qual, w=None, alvo=None):
    fl = S.get('fala')
    if not fl: return 0
    nm = f['nome']; v = 0
    if qual == 'acerto':
        if fl['raiva'].get(nm): v += 2
        if sem_olho(S, f): v += 2
    elif qual == 'defesa':
        if sem_olho(S, f): v -= 2
        if _tregua(S) and alvo is not None and not alvo.get('bicho'): v -= 4      # quem golpeia na trégua acerta como contra surpreso
    elif qual == 'coragem':
        v += fl['animo'].get(f['lado'], 0) - (2 if fl['engoliu'].get(nm) else 0)
        if fl['sem_chefe'].get(f['lado']):
            ch = _L().lider(S, f['lado'])
            if ch and ch is not f and ch['estado'] == 'pe': v -= T.MORAL_LIDER
    return v


def _pode_chapa(a, e, w):
    ess = str((w or {}).get('ess') or ''); ef = (w or {}).get('efeitos') or {}
    return _gente(e) and not (w or {}).get('distancia') and 'fogo' not in ess and 'veneno' not in ess and not ef.get('chamas') and not ef.get('veneno')


def dano(d, S, a, e, w):
    if not a.get('chapa') or not _pode_chapa(a, e, w): return None
    a['chapa_agora'] = [S['r'], e['nome']]
    return max(1, int(d * .75)) if d > 0 else d


def cai(S, e, dano_):
    a = _L().por_nome(S, e.get('agressor')) if e.get('agressor') else None
    if not a or a.get('chapa_agora') != [S['r'], e['nome']]: return False
    if (e.get('ind') or {}).get('k') == 'olho_branco' or (S.get('ind') or {}).get('rende') is False and e['lado'] == 'B': return False
    a.pop('chapa_agora', None); era = e['pv']; e['pv'] = 1; e['chao'] = True; txt = f"{e['nome']} vai ao chão de chapa e SE RENDE"
    if e['estado'] == 'fugiu':      # o golpe nas costas de quem foge também rende: quem chamou o golpe já conta a saída (o chefe, o fim da luta)
        L = _L(); e['estado'] = 'rendido'; S['paradas'] = [x for x in S['paradas'] if x != f"{e['nome']} fugiu"]; L.diz(S, '  ' + txt); L._para(S, e, f"{e['nome']} se rendeu"); return True
    if _I().tira(S, e, 'rendido', txt): return True
    e['pv'] = era; return False


def caiu(S, e): return None


def _trai(S, a, e):
    if _tregua(S) and a['lado'] != e['lado'] and not a.get('bicho'):
        quebra_palavra(S, a, e, 'trégua'); _f0(S)['tregua'] = None; _L().diz(S, f"  {a['nome']} quebra a trégua"); _L()._para(S, e, f"{a['nome']} quebrou a trégua")


def golpeou(S, a, e, w=None, dano_=0, parte=None):
    a.pop('chapa_agora', None); _trai(S, a, e)


@G.em('luta.errou', 50)
def errou(S, a, e, w=None):
    if not S.get('duelo') and S.get('fala'): _trai(S, a, e)      # o golpe que erra na trégua também a quebra


def feiticou(S, a, e, dano_=0, k=None, el=None): _trai(S, a, e)


def ato(S, f, ac):
    if ac and ac[0] == 'fala' and ac[1] in F.FALA: return ('vai falar', 'vão falar')
    return None


def fecha(S):
    """o fim da rodada: a trégua acaba (ou a luta, se os dois querem ir) e o rendido que ninguém amarrou pode apanhar a arma"""
    L = _L(); fl = S.get('fala'); tg = fl and fl.get('tregua')
    if tg and S['r'] >= tg['ate']:
        fl['tregua'] = None
        for o in S['ordens'].values():
            if isinstance(o, dict): o.pop('tregua', None)
        if tg['fez'].get('A') == 'embora' and tg['fez'].get('B') == 'embora':
            fl['honrada'] = True
            for o in L.de_pe(S):
                if _gente(o) and o['lado'] == 'B': o['quite'] = True
            _C().acordo(S, 'tregua', 'os dois lados juntam os seus e se separam')
        else: L.diz(S, '  A trégua acaba.')
    if S['fim'] or not S.get('ind'): return
    for e in S['L']:
        if e['estado'] == 'rendido' and not e.get('atado') and e['pv'] > 0 and (e.get('ind') or {}).get('k') in ('mao_fria', 'segundo') and len(L.de_pe(S, e['lado'])) > len(L.de_pe(S, L.outro(e['lado']))):
            e['estado'] = 'pe'; L.diz(S, f"  {e['nome']} apanha a arma outra vez"); L._para(S, e, f"{e['nome']} voltou à luta (não estava amarrado)")


def esconde(S, o): return None


def quebra_palavra(S, f, alvo, por):
    """na luta só se anota; o mundo cobra no `depois`"""
    S.setdefault('quebrou_palavra', []).append([f['nome'], alvo['nome'], por])


# ---------- o mundo ----------
def _oc(E): return (E.get('mundo') or {}).get('oculto') or {}


def _o(k, v): return ['mundo', 'oculto', k, 'poe', v]


def _mole(E, tipo, ef, quem, texto):
    """um evento que o gancho aplica sozinho: se o gravador recusar, o mundo segue e a conta fica para a prova (nunca sys.exit num gancho)"""
    if not ef: return
    try: _est().aplica(E, tipo, ef, onde=E['gente'][quem]['lugar'], quem=[quem], texto=texto); return True
    except SystemExit as x:
        _mole.n += 1; E['turno']['notas'].append(f'(só o Mestre) cena_fala não gravou "{texto}": {x}')


_mole.n = 0


def quebrou(E, lid):
    """aqui se sabe que ele quebrou a palavra? (91 dias, até duas estradas do povoado mais perto; a estrada, o ermo e a sala valem pelo povoado deles)"""
    hoje = E['relogio']['dia']; L = [k[8:] for k, d in _oc(E).items() if k.startswith('quebrou/') and d is not None and hoje - d <= F.QUEBROU_DIAS]
    if not L: return False
    import regiao
    lid = _povoado_perto(E, lid)
    return any(k == lid or k in E['lugares'] and regiao.saltos(E, k, so_abertas=False).get(lid, 99) <= F.QUEBROU_RAIO for k in L)


def _povoado_perto(E, lid):
    """o povoado que responde por um lugar: ele mesmo; da estrada, uma das pontas; da sala, o da masmorra; do ermo, o vizinho de menos passos"""
    import regiao
    L = E['lugares']; visto = {lid}; fila = [lid]
    for x in fila:
        if regiao.povoado(E, x): return x
        l = L.get(x) or {}
        for y in [*(l.get('ponta') or ()), l.get('masmorra'), *sorted(l.get('vizinhos') or ()), *sorted(k for k, v in L.items() if x in (v.get('vizinhos') or ()) or v.get('passa') == x)]:
            if y in L and y not in visto: visto.add(y); fila.append(y)
    return lid


def _oa(E, k): return 'a' if __import__('gente')._dela(E['gente'][k]) else 'o'


def _fama(E, pid, n): q = min(n, max(0, E['gente'][pid].get('fama', 0))); return [['pessoa', pid, 'fama', 'soma', -q]] if q else []


def _quebrou_ef(E, pid, lid, testemunhas):
    ef = [_o(f'quebrou/{_povoado_perto(E, lid)}', E['relogio']['dia'])] + _fama(E, pid, F.QUEBROU_FAMA)
    lv = _est().da_etapa('lacos_var')
    for q in testemunhas:
        if lv and hasattr(lv, 'farpa_ef'): ef += lv.farpa_ef(E, q, 'palavra', ja=ef)
    return ef


# ---------- um corpo, um destino: a conta única, que todas as portas consultam ----------
# As portas: `indole.py destino` (os presos sem nome), a caixa (quem ganhou nome, ou voltou com nome), `tramas.py prende` e `entrega` (quedas.py), e a virada.
def pedido_de(E, k):
    """(xid, o pedido) aberto na caixa sobre a vida de k; (None, None) se não há"""
    m = ((E['gente'].get(k) or {}).get('marca') or {}).get('desafeto')
    if not isinstance(m, dict) or m.get('fim') != __import__('desafeto').NA_MAO: return None, None
    return next(((i, x) for i, x in sorted((E['mundo'].get('caixa') or {}).items()) if x.get('de') == k and x.get('fim') is None and any(y[:3] == ['pessoa', k, 'estado'] for L_ in x['efeitos'].values() for y in L_)), (None, None))


def destino_de(E, k):
    """A FONTE ÚNICA de quem se venceu e tem nome: 'morto', 'preso' (já levado), 'caixa' (pedido aberto), 'mao' (rendido ou caído na sua mão, sem resposta) ou None (não está na sua mão)"""
    p = E['gente'].get(k) or {}
    if p.get('estado') != 'vivo': return 'morto'
    if isinstance((p.get('marca') or {}).get('cativo'), dict): return 'preso'
    if pedido_de(E, k)[0]: return 'caixa'
    x = _oc(E).get('tramas/rendidos') or {}
    return 'mao' if k in (x.get('pids') or ()) and x.get('dia', -9) >= E['relogio']['dia'] - 1 else None


def fecha_ef(E, k, diz=None):
    """uma porta decidiu k: as outras se fecham. O pedido da caixa se resolve com o que se fez (sem cobrar nem dar nada), e ele sai dos rendidos"""
    ef = []; x = _oc(E).get('tramas/rendidos') or {}; i, pd = pedido_de(E, k)
    if k in (x.get('pids') or ()): ef.append(_o('tramas/rendidos', dict(x, pids=[q for q in x['pids'] if q != k])))
    if i and diz:
        l = next(c for c in 'zyxwvut' if c not in pd['opcoes']); ef.append(['mundo', 'caixa', i, 'poe', dict(pd, opcoes={**pd['opcoes'], l: diz}, fim=l)])
    return ef


def ja_decidido(E, x):
    """(caixa.py) o pedido é sobre a vida de quem outra porta já decidiu? A frase, ou None"""
    k = x.get('de'); m = ((E['gente'].get(k) or {}).get('marca') or {}).get('desafeto')
    if not isinstance(m, dict) or m.get('fim') != __import__('desafeto').NA_MAO or pedido_de(E, k)[1] is not x: return None
    q = destino_de(E, k)
    return f"{E['gente'][k]['nome']} " + ('já morreu' if q == 'morto' else 'já está presa' if __import__('gente')._dela(E['gente'][k]) else 'já está preso') if q in ('morto', 'preso') else None


# ---------- a conta da luta: a fama da entrega, o preço de matar e a lei, uma vez por luta, por qualquer porta ----------
def _conta(E, n=None, com=None):
    """a conta da luta `n` (a dos presos), ou a da luta em que `com` foi vencido"""
    c = _oc(E).get('luta/conta') or {}
    if c and (n is not None and c.get('n') == n or com is not None and com in c.get('com', ())): return c
    return dict(n=n, com=[], pago=0, fama=0, lei=False)


def _conta_ef(c): return [_o('luta/conta', c)] if c.get('n') is not None else []


def _iguala_ef(E, pid, c):
    """os pedidos abertos desta luta passam a cobrar, e a dizer, só o que falta: a conta parte sempre do preço inteiro, guardado no pedido"""
    ef = []
    for d in c.get('com') or ():
        k, x = pedido_de(E, d)
        if not k: continue
        cheio = x.get('cheio') or {l: [_fama_de(x, l, pid), t] for l, t in x['opcoes'].items()}; ef_ = dict(x['efeitos']); op = dict(x['opcoes'])
        for l, (v, t) in cheio.items():
            resta = max(0, v - c['fama']) if v > 0 else min(0, v + c['pago']) if v < 0 and _matou(x, l) else v
            if c['lei']: t = t.replace(LEI_DITA, '')
            if resta != v: t = re.sub(r'custa \d+ de fama, e ', f'custa {-resta} de fama, e ' if resta else '', t) if 'rendido' in t else re.sub(r' \(custa \d+ de fama: matou quem já não lutava\)', f' (custa {-resta} de fama: matou quem já não lutava)' if resta else '', t) if v < 0 else re.sub(r', e \+\d+ de fama', f', e +{resta} de fama' if resta else '', t)
            ef_[l] = [y for y in x['efeitos'].get(l) or [] if y[:3] != ['pessoa', pid, 'fama']] + ([['pessoa', pid, 'fama', 'soma', resta]] if resta else []); op[l] = t
        if op != x['opcoes'] or any(_fama_de(dict(efeitos=ef_), l, pid) != _fama_de(x, l, pid) for l in op): ef.append(['mundo', 'caixa', k, 'poe', dict(x, efeitos=ef_, opcoes=op, cheio=cheio)])
    return ef


def iguala(E, d):
    """(desafeto.decide) o pedido nasceu depois de a luta já ter cobrado alguma coisa: ele diz só o que falta"""
    pid = _est().eu(E); _mole(E, 'caixa', _iguala_ef(E, pid, _conta(E, com=d)), pid, 'a conta da luta')


def _cobra_morte(E, pid, c, rendeu, lid):
    """(os efeitos, as linhas, a conta nova) de matar quem já não lutava: o maior preço (3 se tinha se rendido, senão 1), uma vez por luta"""
    q = -sum(y[4] for y in _fama(E, pid, max(0, (F.QUEBROU_FAMA if rendeu else 1) - c['pago']))); ef = []; L = []
    if rendeu:
        ef += [y for y in _quebrou_ef(E, pid, lid, []) if y[:3] != ['pessoa', pid, 'fama']]
        if not c['lei']: L.append(('Tinham' if rendeu is not True and rendeu > 1 else 'Tinha') + ' se rendido: ' + (f'fama −{q}, e ' if q else '') + 'por aqui ninguém mais se ajoelha.')
    elif q: L.append(f'Fama −{q}.')
    if q: ef.append(['pessoa', pid, 'fama', 'soma', -q])
    return ef, L, dict(c, pago=c['pago'] + q, lei=c['lei'] or bool(rendeu))


LEI_DITA = ', e a lei do lugar cobra'


def _lei_luta(S): return LEI_DITA if S.get('lei_rendido') else ''      # dentro da luta: o fato guardado ao abrir (indole.py)


def _lei_ve(E, pid, lid):
    """matar ali quem se rendeu chama a lei? (em povoado, com quem viu)"""
    rl = _est().da_etapa('reinos_leis')
    return bool(rl) and __import__('regiao').povoado(E, lid) and bool(((rl.TL.LEI.get(rl.R.reino_de(E, lid)) or {}).get('rendido') or {}).get('f')) and any(g.get('lugar') == lid and k != pid and g.get('estado') == 'vivo' and destino_de(E, k) is None for k, g in E['gente'].items())      # o próprio vencido não conta


def da_luta(E, S, pid, f):
    """(desafeto.py) o que se guarda na marca de quem se decide na caixa: se ele se rendeu, e onde foi"""
    return dict(rendeu=f['estado'] == 'rendido', lid=_lid(E, S, pid), ja=[bool(S.get('quebrou_palavra') or S.get('rendido_morto')), bool(S.get('rendido_morto'))])      # ja: a palavra, e a lei, que esta luta já cobrou


def mata_rendido(E, pid, lid=None, ja=None):
    """(os efeitos, o preço dito) de matar pela caixa quem se rendeu: o mesmo do `destino mata`"""
    lid = lid if lid in E['lugares'] else E['gente'][pid]['lugar']; q = -sum(x[4] for x in _fama(E, pid, F.QUEBROU_FAMA)); ja = ja or (False, False); ef = _quebrou_ef(E, pid, lid, [])
    if ja[0]: q = 0; ef = [y for y in ef if y[:3] != ['pessoa', pid, 'fama']]
    return ef, ' (tinha se rendido: ' + (f'custa {q} de fama, e ' if q else '') + 'por aqui ninguém mais se rende a você' + (LEI_DITA if not ja[1] and _lei_ve(E, pid, lid) else '') + ')'


def _crime(E, pid, lid):
    rl = _est().da_etapa('reinos_leis')
    if not _lei_ve(E, pid, lid): return []      # a mesma conta que a tela disse antes
    return rl.crime(E, pid, 'rendido', viu=[k for k, g in E['gente'].items() if g.get('lugar') == lid and k != pid and g.get('estado') == 'vivo'][:1], lid=lid) or []


def da_caixa(E, d, letra, antes):
    """o que a caixa fez do vencido que tem nome: as outras portas se fecham, a conta da luta anda, e as leis e os votos sabem, como nos presos. Devolve as linhas"""
    pid = _est().eu(E); p = E['gente'].get(d) or {}; m = (p.get('marca') or {}).get('desafeto') or {}
    if not pid or antes is None: return []
    lid = antes.get('lid') if antes.get('lid') in E['lugares'] else E['gente'][pid]['lugar']; morto = p.get('estado') == 'morto'; matou = morto and m.get('dizer') != 'forca'; c = _conta(E, com=d)
    x = next((y for _, y in sorted((E['mundo'].get('caixa') or {}).items(), reverse=True) if y.get('de') == d and y.get('fim') == letra), None); v = _fama_de(x, letra, pid) if x else 0
    novo = dict(c, pago=c['pago'] + (max(0, -v) if matou else 0), fama=c['fama'] + max(0, v), lei=c['lei'] or bool(matou and antes.get('rendeu')))
    _mole(E, 'caixa', fecha_ef(E, d) + (_conta_ef(novo) + _iguala_ef(E, pid, novo) if novo != c else []), pid, 'a conta da luta')
    L = _crime(E, pid, lid) if matou and antes.get('rendeu') and not c['lei'] else []
    G.avisa('vencido', E, pid, d, ('matou_rendido' if antes.get('rendeu') else 'matou_caido') if matou else 'poupou', lid)
    return L


def _fama_de(x, letra, pid): return sum(y[4] for y in x['efeitos'].get(letra) or [] if y[:3] == ['pessoa', pid, 'fama'])


def _matou(x, letra):
    """a opção da caixa que mata ali (a forca da guarda não é: essa é entrega)"""
    E_ = x['efeitos'].get(letra) or []
    return any(y[2:] == ['estado', 'poe', 'morto'] for y in E_) and not any(y[2:3] == ['marca.desafeto'] and (y[4] or {}).get('dizer') == 'forca' for y in E_)


def _lid(E, S, pid):
    c = (S.get('cena_lid') or [None])[0]
    return c if c in E['lugares'] else E['gente'][pid]['lugar']


def volta(E, S, f, pid, ja=()):
    """efeitos no evento da luta: o que se prometeu pagar, e a palavra cumprida. Nada cria prata"""
    fl = S.get('fala') or {}; prom = [x for x in fl.get('prom', []) if x[0] == f['nome']]
    if not prom and not (fl.get('honrada') and f['lado'] == 'A' and E['gente'][pid].get('jogador')): return []
    p = E['gente'][pid]; ef = []; lid = _lid(E, S, pid); L = _L()
    moedas = p.get('moedas', 0) + sum(x[4] for x in ja if x[:3] == ['pessoa', pid, 'moedas']); comida = (p.get('carga') or {}).get('comida', 0)
    for _, alvo, tipo, n in prom:
        a = L.por_nome(S, alvo) or {}; aid = a.get('id') if a.get('id') in E['gente'] else None
        if tipo == 'prata':
            n = min(n, max(0, moedas)); moedas -= n
            if n: ef += [['pessoa', pid, 'moedas', 'soma', -n], ['pessoa', aid, 'moedas', 'soma', n] if aid else ['estoque', lid, 'prata', 'soma', n]]
        elif tipo == 'comida':
            n = min(n, max(0, comida)); comida -= n
            if n: ef += [['pessoa', pid, 'carga.comida', 'soma', -n]] + ([['pessoa', aid, 'carga.comida', 'soma', n]] if aid else [])
        elif tipo == 'conserto' and not (p.get('marca') or {}).get('promessa_oficio'):
            ef.append(['pessoa', pid, 'marca.promessa_oficio', 'poe', dict(dia=E['relogio']['dia'], lid=lid, quem=aid)])
    if (prom and any(x[2] != 'conserto' for x in prom) or fl.get('honrada')) and not any(x[0] == f['nome'] for x in S.get('quebrou_palavra') or ()):
        c = ((p.get('marca') or {}).get('palavra_dada') or {}).get('cumpriu', 0)
        ef.append(['pessoa', pid, 'marca.palavra_dada', 'poe', dict(cumpriu=c + 1, dia=E['relogio']['dia'])])
    return ef


def depois(E, S):
    """linhas, fechada a luta: quem ficou vivo, a palavra quebrada e a conta do bando de quem mudou de lado"""
    L = _L(); estado = _est()
    A = {f['nome']: f for f in S['L'] if (f.get('lado0') or f['lado']) == 'A' and f.get('id') in E['gente']}
    pid = estado.eu(E)
    if not any(f['id'] == pid for f in A.values()): pid = next((f['id'] for f in A.values()), None)
    if not pid or E['gente'][pid]['estado'] != 'vivo': return []
    lid = _lid(E, S, pid); est = lid if (E['lugares'].get(lid) or {}).get('tipo') == 'estrada' else None
    ef = []; out = []; fim = S.get('fim'); campo = fim == 'A'
    vivos = [f for f in S['L'] if f['lado'] == 'B' and not f.get('id') and _gente(f) and f['estado'] in ('caido', 'rendido') and not f.get('quite') and not f.get('com_nome')] if campo or S.get('acordo') in ('tregua', 'fala', 'objetivo') else []
    vivos = [f for f in vivos if not (f['estado'] == 'caido' and max(f['morte']) >= 3 and f['morte'][1] >= 3)]
    bando = (E['lugares'].get(est) or {}).get('bando', 0) if est else 0
    com = [(f.get('com_nome') or f['id'], f['estado']) for f in S['L'] if (f.get('lado0') or f['lado']) == 'B' and (f.get('com_nome') or f.get('id') in E['gente']) and f['estado'] in ('caido', 'rendido')] if campo else []
    com = [k for k, _ in com if destino_de(E, k) != 'morto']; conta = None
    if vivos or com: conta = dict(n=((_oc(E).get('luta/conta') or {}).get('n') or 0) + 1, com=com, pago=0, fama=0, lei=bool(S.get('rendido_morto')))      # a conta desta luta: as portas todas cobram dela
    if vivos:
        velhos = _oc(E).get('presos')
        if velhos: ef += _solta_todos(E, velhos); bando += sum(1 for _ in velhos['L']) if velhos.get('fora') else 0
        R = [dict(n=f['nome'], ind=(f.get('ind') or {}).get('k'), nv=f.get('nivel', 1), como=f['estado'], **(dict(mao=True) if any(g and p in ('braços', 'pernas') for p, g in f.get('feridas') or ()) else {})) for f in vivos]
        ind = S.get('ind') or {}; na_caixa = [k for k in com if pedido_de(E, k)[0] or k == (S.get('desafeto') or {}).get('id')]
        ef.append(_o('presos', dict(dict(dia=E['relogio']['dia'], bloco=E['relogio']['bloco'], lid=lid, estrada=est, mo=ind.get('mo') or 'soldo', cabo=ind.get('cabo'), fora=bool(est and campo), anda=False, L=R), conta=conta['n'])))
        out.append(f"Ficam vivos {len(R)}: " + ', '.join(f"{x['n']} ({'rendido' if x['como'] == 'rendido' else 'caído'})" for x in R) + '. Ver: `indole.py presos`. Sem resposta até o próximo bloco, eles se arrastam embora.' + (f" Fora {', '.join(E['gente'][k]['nome'] for k in na_caixa)}, que se decide na caixa." if na_caixa else ''))
    meus = [f for f in A.values() if f['id'] != pid and f['estado'] in ('pe', 'caido')]
    quebra = [x for x in S.get('quebrou_palavra') or () if x[0] in A] + [x for x in S.get('rendido_morto') or () if x[0] in A]
    if quebra:
        e_ = _quebrou_ef(E, pid, lid, [f['id'] for f in meus]); ef += e_
        if conta: conta['pago'] = -sum(y[4] for y in e_ if y[:3] == ['pessoa', pid, 'fama'])      # o que a palavra já custou na luta não se cobra outra vez depois dela
        out.append('A palavra foi quebrada: por aqui, ninguém mais se rende aos seus, e a fama paga.')
    if est:
        saiu = sum(1 for f in S['L'] if f.get('lado0') == 'B' and f['lado'] == 'A' and not (S.get('acordo') and f['estado'] == 'morto'))
        saiu = min(saiu, max(0, (E['lugares'][est].get('bando') or 0)))
        if saiu: ef.append(['lugar', est, 'bando', 'soma', -saiu]); out.append(f"{saiu} {'largou' if saiu == 1 else 'largaram'} o bando da estrada.")
    if conta: ef += _conta_ef(conta) + _iguala_ef(E, pid, conta)
    _mole(E, 'variedade', ef, pid, 'o que ficou da luta')
    return out


def _volta_bando(p, L):
    """os que vão embora como vieram voltam ao bando de onde saíram"""
    est = p.get('estrada'); n = sum(1 for x in L if x['ind'] not in ('primeira', 'arrastado'))
    return [['lugar', est, 'bando', 'soma', n]] if est and p.get('fora') and n else []


def _solta_todos(E, p):
    """sem resposta: eles vão embora como vieram"""
    return _volta_bando(p, p['L']) + [_o('presos', None)]


# ---------- os vivos ----------
def _presos(E): return _oc(E).get('presos')


def _peca_de(E, pid):
    """a peça em que o outro põe a mão: longe de casa, uma das que ele leva no corpo"""
    return next((i for i, it in sorted(E['itens']['itens'].items(), key=lambda x: (not x[1].get('uso'), x[0])) if it.get('dono') == pid and it.get('tipo') in ('arma', 'armadura', 'escudo') and (it.get('uso') or _no_povoado(E, pid))), None)


def _no_povoado(E, pid):
    """ele está mesmo no povoado (na estrada, no ermo e lá embaixo o `lugar` ainda diz de onde ele saiu)"""
    import regiao
    p = E['gente'][pid]; m = p.get('marca') or {}
    return bool(regiao.povoado(E, p.get('lugar'))) and not any(isinstance(m.get(k), dict) for k in ('viagem', 'caca', 'masmorra'))


def _tem_forja(E, pid):
    return _no_povoado(E, pid) and _forja_em(E, pid)


def _forja_em(E, pid):
    p = E['gente'][pid]; lid = p.get('lugar')
    return bool((E['lugares'].get(lid) or {}).get('oficina') is not None or (p.get('marca') or {}).get('oficina_propria') == lid)


def _ao_fole(E, pid, x):
    """(os efeitos, a linha) de quem começa os seus dias no fole"""
    import tabelas_oficio as TO
    hoje = E['relogio']['dia']; mk = TO.PREPAROS['ajudante'][1]; era = (E['gente'][pid].get('marca') or {}).get(mk); ajuda = era is None or era < F.FOLE_CAT
    ef = [['pessoa', pid, f'marca.{mk}', 'poe', F.FOLE_CAT]] if ajuda else []
    ef.append(_o(f'fole/{pid}', dict(n=x['n'], ind=x['ind'], desde=hoje, ate=hoje + F.FOLE_DIAS, ajuda=ajuda, era=era)))
    return ef, f"{x['n']} vai puxar o fole por {F.FOLE_DIAS} dias (1 de comida por dia): ajudante na sua forja enquanto ficar."


def _cabe_destino(E, p, k):
    """a tela só oferece o que o `destino` aceita agora"""
    oc = _oc(E); pid = _est().eu(E)
    if k == 'entrega': return bool(_pendentes(p)) and len(p['L']) - len(_pendentes(p)) < _maos(E, _est().eu(E))
    if k == 'fole': return not oc.get(f'fole/{pid}') and not any(x.get('vai') for x in p['L']) and (_tem_forja(E, pid) or bool(_pendentes(p)) and not _no_povoado(E, pid) and len(p['L']) - len(_pendentes(p)) < _maos(E, pid))
    if k == 'troca': return not oc.get('resgate') and any(x['n'] == p.get('cabo') for x in p['L'])
    if k == 'jura': return bool(_peca_de(E, pid)) and any(x['ind'] not in F.JURA['nao'] for x in p['L'])
    return True


def _pendentes(p): return [x for x in p['L'] if not x.get('anda')]


def _maos(E, pid):
    """quantos presos o grupo leva: um para cada um dos seus"""
    eu = E['gente'][pid]
    return 1 + len([c for c in ((eu.get('marca') or {}).get('viagem') or {}).get('com') or () if (E['gente'].get(c) or {}).get('estado') == 'vivo'])


def c_presos(E, a):
    p = _presos(E)
    if not p: return 'Não há ninguém nas suas mãos.'
    L = [f"Nas suas mãos ({len(p['L'])}):"] + [f"  {x['n']} · {'rendido' if x['como'] == 'rendido' else 'caído'}" + (' · vai com você ' + ('ao fole' if x.get('vai') else 'à guarda') if x.get('anda') else '') for x in p['L']]
    L.append('Uma pergunta a cada um é de graça: `indole.py pergunta NOME`. O que fazer: `indole.py destino CHAVE [NOME|todos]`:')
    pao = min(len(p['L']), int((E['gente'][_est().eu(E)].get('carga') or {}).get('comida', 0))) if p['mo'] == 'fome' else 0
    extra = dict(solta=f'; leva pão: 1 de comida cada um ({pao} da sua carga)' if pao else '')
    if any(x['como'] == 'rendido' for x in p['L']) and not _conta(E, p.get('conta'))['lei'] and _lei_ve(E, _est().eu(E), p['lid']): extra['mata'] = LEI_DITA
    c = _conta(E, p.get('conta')); faz = {}
    if c['pago'] and 'mata' in F.DESTINOS:      # já se pagou morte nesta luta: a lista diz só o que falta
        resta = {q: max(0, v - c['pago']) for q, v in ((1, 1), (3, F.QUEBROU_FAMA))}; rend = any(x['como'] == 'rendido' for x in p['L'])
        faz['mata'] = (f'mais fama −{resta[3]}' if rend and resta[3] else 'a fama desta luta já está paga') + (', e por aqui ninguém mais se rende a você' if rend else '')
    elif p['L'] and len({x['como'] for x in p['L']}) == 1: faz['mata'] = f'fama −{F.QUEBROU_FAMA}, e por aqui ninguém mais se rende a você' if p['L'][0]['como'] == 'rendido' else 'fama −1'
    L += [f"  {k}: {faz.get(k) or d['faz']}{extra.get(k, '')}" for k, d in F.DESTINOS.items() if _cabe_destino(E, p, k)]
    return '\n'.join(L)


def _qual(p, nome):
    q = _raso(nome)
    if q in ('', 'todos'): return list(p['L'])
    L = [x for x in p['L'] if _raso(x['n']) == q] or [x for x in p['L'] if q in _raso(x['n'])]
    if len(L) != 1: sys.exit(f"não há \"{nome}\" entre os presos ({', '.join(x['n'] for x in p['L'])}). Nada mudou.")
    return L


def _verdade(E, mo, lid):
    try: return _I().verdade(E, mo, lid)
    except (ImportError, AttributeError): return _motivos()[mo].get('verdade', 'não sabe')


def c_pergunta(E, a):
    p = _presos(E)
    if not p: sys.exit('não há a quem perguntar. Nada mudou.')
    if not a: sys.exit(f"perguntar a quem? {', '.join(x['n'] for x in p['L'])}. Nada mudou.")
    x = _qual(p, ' '.join(a))[0]; mo = p['mo']
    if x['ind'] in ('mao_fria', 'segundo') and _est().sorte_fixa(E, f"mente|{p['lid']}|{p['dia']}|{x['n']}").random() < 1 / 3: mo = 'soldo' if mo != 'soldo' else 'ordem'
    return f"{x['n']}: {_verdade(E, mo, p['lid'])}"


def c_destino(E, a):
    if not a or a[0] not in F.DESTINOS: sys.exit(f"destino CHAVE [NOME|todos]; as chaves: {', '.join(F.DESTINOS)}. Nada mudou.")
    _, L = destino(E, _est().eu(E), ' '.join(a[1:]) or 'todos', a[0])
    return '\n'.join(L)


def _com_id(E, pid, nome):
    q = _raso(nome)
    return nome if nome in E['gente'] and nome != pid else next((k for k, p in E['gente'].items() if k != pid and _raso(p.get('nome', '')) == q and p.get('estado') == 'vivo'), None) if q not in ('', 'todos') else None


def destino(E, pid, nome, chave, preco=None):
    """o que se faz com quem se venceu. Aplica o próprio evento, avisa `vencido` e devolve ([], linhas): ninguém o chama duas vezes"""
    if chave not in F.DESTINOS: sys.exit(f"não há o destino \"{chave}\". Há: {', '.join(F.DESTINOS)}. Nada mudou.")
    if not pid or pid not in E['gente'] or E['gente'][pid]['estado'] != 'vivo': sys.exit('não há quem decida. Nada mudou.')
    if (E['gente'][pid].get('marca') or {}).get('detido') and chave not in ('solta',): sys.exit('detido, você não decide o destino deles: a guarda só deixa `solta`. Nada mudou.')
    p = _presos(E)
    achado = p and (_raso(nome) in ('', 'todos') or any(_raso(nome) in _raso(x['n']) for x in p['L']))
    if not achado:
        k = _com_id(E, pid, nome)
        if k: return _destino_com_id(E, pid, k, chave)
        sys.exit('não há ninguém assim nas suas mãos. Nada mudou.')
    estado = _est(); pend = _pendentes(p); todos = _raso(nome) in ('', 'todos')
    escolhidos = list(pend or p['L']) if todos else _qual(p, nome); hoje = E['relogio']['dia']; lid = p['lid']; est = p.get('estrada'); mo = p['mo']; eu = E['gente'][pid]
    ef = []; L = []; que = {}; saem = 0; voltam = 0; crime = False; oc = _oc(E)
    r = lambda x, k: estado.sorte(E, f"cena|destino|{chave}|{x['n']}|{k}")
    solto = lambda x, como: _solto(E, x, mo, lid, como, ef)
    if chave == 'entrega':
        escolhidos = [x for x in escolhidos if not x.get('anda')]
        if not escolhidos: sys.exit('eles já vão com você. Nada mudou.')
        vaga = _maos(E, pid) - (len(p['L']) - len(pend))
        if vaga <= 0: sys.exit('só se leva um para cada um de vocês, e já vão todos os que dá. Nada mudou.')
        if len(escolhidos) > vaga: escolhidos = escolhidos[:vaga]; L.append('Só se leva um para cada um de vocês; o resto fica para decidir.')
        nomes = [x['n'] for x in escolhidos]
        ef.append(_o('presos', dict(p, anda=True, L=[dict(x, anda=True) if x['n'] in nomes else x for x in p['L']])))
        _mole_cmd(E, ef, pid, f"{eu['nome']} leva preso à guarda")
        if _no_povoado(E, pid): return [], L + chega(E, pid)      # já se está no povoado: a lei do lugar vale agora, não na próxima chegada
        return [], L + [f"{', '.join(nomes)} {'vai' if len(nomes) == 1 else 'vão'} com você: 1 de comida por dia cada um; na estrada podem fugir; em ermo não entram."]
    if chave == 'fole':
        if oc.get(f'fole/{pid}'): sys.exit('já há um no fole. Nada mudou.')
        if not _tem_forja(E, pid):
            if _no_povoado(E, pid): sys.exit('neste povoado não há forja em que ele sirva. Nada mudou.')
            escolhidos = [x for x in escolhidos if not x.get('anda')][:1]
            if not escolhidos or len(p['L']) - len(pend) >= _maos(E, pid) or any(x.get('vai') for x in p['L']): sys.exit('não dá para levar mais um. Nada mudou.')
            n_ = escolhidos[0]['n']
            _mole_cmd(E, [_o('presos', dict(p, anda=True, L=[dict(x, anda=True, vai='fole') if x['n'] == n_ else x for x in p['L']]))], pid, f"{eu['nome']} leva {n_} para o fole")
            return [], [f'{n_} vai com você até um povoado com forja, e só lá começa no fole: até lá, 1 de comida por dia, e na estrada pode fugir.']
        escolhidos = escolhidos[:1]
    if chave == 'troca':
        escolhidos = [x for x in escolhidos if x['n'] == p.get('cabo')]
        if not escolhidos: sys.exit('por nenhum destes alguém paga: só o cabeça do bando vale resgate. Nada mudou.')
        if oc.get('resgate'): sys.exit('já se espera um resgate. Nada mudou.')
    iid = None
    if chave == 'jura':
        iid = _peca_de(E, pid)
        if not iid: sys.exit('não há uma peça sua para ele pôr a mão. Nada mudou.')
        nao = [x for x in escolhidos if x['ind'] in F.JURA['nao']]
        escolhidos = [x for x in escolhidos if x not in nao]
        L += [f"{x['n']} cospe no chão e não põe a mão." for x in nao]
        if not escolhidos: return [], L
    juras = list(oc.get('juras') or []); amarrados = list(oc.get('amarrados') or []); comida = (eu.get('carga') or {}).get('comida', 0); metal = 0
    for x in escolhidos:
        deixa = True      # deixa de contar no bando
        if chave == 'solta':
            alim = mo == 'fome' and comida >= 1
            if alim: comida -= 1; ef.append(['pessoa', pid, 'carga.comida', 'soma', -1])
            deixa = alim or x['ind'] in ('primeira', 'arrastado')
            if not deixa and r(x, 'rol').random() < .25: solto(x, 'solto')
            L.append(f"{x['n']} vai embora" + (', com pão (1 de comida)' if alim else '') + '.'); que[x['n']] = 'poupou'
        elif chave == 'descalca':
            metal += 1; que[x['n']] = 'poupou'
            if (E['lugares'].get(est or lid) or {}).get('perigo', 0) >= 3 and r(x, 'frio').random() < 1 / 3: L.append(f"{x['n']} não chega a lugar nenhum: morre no caminho.")
            else: solto(x, 'descalca'); L.append(f"{x['n']} vai embora descalço.")
        elif chave == 'amarra': amarrados.append(dict(n=x['n'], ind=x['ind'], mo=mo, lid=lid, est=est, dia=hoje)); L.append(f"{x['n']} fica amarrado à beira do caminho.")
        elif chave == 'jura':
            cumpre = x['ind'] in F.JURA['sempre'] or r(x, 'jura').random() < .5
            juras.append(dict(n=x['n'], ind=x['ind'], mo=mo, lid=lid, est=est, dia=hoje, iid=iid, cumpre=cumpre, quem=pid)); que[x['n']] = 'poupou'
            ef.append(['item', iid, 'historia', 'junta', f"Dia {hoje}: {x['n']} jurou sobre ela"]); L.append(f"{x['n']} põe a mão numa peça sua ({E['itens']['itens'][iid]['nome']}) e jura não pisar mais ali.")
        elif chave == 'fole':
            q_, l_ = _ao_fole(E, pid, x); ef += q_; L.append(l_)
        elif chave == 'troca':
            quando = hoje + r(x, 'dias').randint(*F.RESGATE)
            ef.append(_o('resgate', dict(n=x['n'], est=est, lid=lid, quando=quando, quer=max(2, 6 * x['nv']), quem=pid))); L.append(f"Mandam recado por {x['n']}. Resposta até o Dia {quando}.")
        elif chave == 'mata':
            rendeu = x['como'] == 'rendido'; que[x['n']] = 'matou_rendido' if rendeu else 'matou_caido'; L.append(f"{x['n']} morre ali mesmo.")
            if rendeu: crime = int(crime) + 1
        if est:
            if p.get('fora') and not deixa: voltam += 1
            elif not p.get('fora') and deixa: saem += 1
    if metal // 2: ef.append(['pessoa', pid, 'carga.metal:0', 'soma', metal // 2]); L.append(f'Das armas e botas, {metal // 2} de metal.')
    elif metal: L.append('O que ele trazia não dá um lingote.')
    if chave == 'amarra': ef.append(_o('amarrados', amarrados))
    if chave == 'jura': ef.append(_o('juras', juras))
    if chave == 'mata':
        c = _conta(E, p.get('conta')); ja_lei = c['lei']; e_, l_, c = _cobra_morte(E, pid, c, crime, lid)      # o preço de matar e a lei, uma vez por luta
        ef += e_ + _conta_ef(c) + _iguala_ef(E, pid, c); L += l_
    if est and voltam: ef.append(['lugar', est, 'bando', 'soma', voltam])
    if est and saem:
        saem = min(saem, E['lugares'][est].get('bando') or 0)
        if saem: ef.append(['lugar', est, 'bando', 'soma', -saem])
    nomes = [x['n'] for x in escolhidos]; resto = [x for x in p['L'] if x['n'] not in nomes]
    ef.append(_o('presos', dict(p, L=resto, anda=any(x.get('anda') for x in resto)) if resto else None))
    _mole_cmd(E, ef, pid, f"{eu['nome']}: {F.DESTINOS[chave]['nome']} ({', '.join(nomes)})")
    if crime:
        if not ja_lei: L += _crime(E, pid, lid)
    for n, q in que.items(): G.avisa('vencido', E, pid, n, q, lid)
    return [], L


def _mole_cmd(E, ef, pid, texto):
    """o evento de um comando do jogador: a recusa do gravador aparece (é o comando que falha)"""
    _est().aplica(E, 'despojo', ef, onde=E['gente'][pid]['lugar'], quem=[pid], texto=texto)


def _solto(E, x, mo, lid, como, ef):
    try: ef += _I().solto_ef(E, x['n'], x['ind'], mo, lid, como, ja=ef, mao=bool(x.get('mao')))
    except (ImportError, AttributeError): pass


def _destino_com_id(E, pid, k, chave):
    """o vencido que tem nome no mundo: `solta` e `mata` valem aqui; levar e cobrar são os comandos das tramas"""
    nm = E['gente'][k]['nome']; q = destino_de(E, k); x = _oc(E).get('tramas/rendidos') or {}
    if q == 'caixa': sys.exit(f"{nm} se decide na caixa (`caixa.py ver`)" + (f', ou vai pres{_oa(E, k)} com você (`tramas.py prende {k}`)' if k in (x.get('pids') or ()) else '') + '. Nada mudou.')
    if q == 'preso' and E['gente'][k]['marca']['cativo'].get('meu'): sys.exit(f'{nm} já está pres{_oa(E, k)} com você: `tramas.py entrega {k} casa|solta`. Nada mudou.')
    if q != 'mao': sys.exit(f'{nm} não está rendid{_oa(E, k)} na sua mão. Nada mudou.')
    if chave == 'troca':
        import quedas; return [], [quedas.leva_preso(E, pid, k)]
    if chave not in ('solta', 'mata'): sys.exit(f'para quem tem nome, aqui só `solta`, `mata` e `troca`. Para levar: `tramas.py prende {k}`. Nada mudou.')
    ef = fecha_ef(E, k); lid = x['onde'] if x.get('onde') in E['lugares'] else E['gente'][pid]['lugar']; rendeu = k not in (x.get('caidos') or ()); L = []; c = _conta(E, com=k); ja_lei = c['lei']
    if chave == 'mata': e_, L, c = _cobra_morte(E, pid, c, rendeu, lid); ef += [['pessoa', k, 'estado', 'poe', 'morto']] + e_ + _conta_ef(c) + _iguala_ef(E, pid, c)
    _mole_cmd(E, ef, pid, f"{E['gente'][pid]['nome']} {'mata' if chave == 'mata' else 'solta'} {nm}")
    if chave == 'mata' and rendeu and not ja_lei: L += _crime(E, pid, lid)
    G.avisa('vencido', E, pid, k, ('matou_rendido' if rendeu else 'matou_caido') if chave == 'mata' else 'poupou', lid)
    mortes = [f'{x_}' for x_ in _est().mortes(E)] if chave == 'mata' else []
    return [], [f"{nm} {'morre ali' if chave == 'mata' else 'vai embora'}."] + L + mortes


def chega(E, pid):
    """chegou a um povoado com presos: a lei do lugar"""
    p = _presos(E)
    if not p or not p.get('anda') or pid != _est().eu(E): return []
    import regiao
    lid = E['gente'][pid]['lugar']
    if not regiao.povoado(E, lid): return []
    out = []; f_ = next((x for x in p['L'] if x.get('vai') == 'fole'), None)
    if f_ and _forja_em(E, pid) and not _oc(E).get(f'fole/{pid}'):
        ef, l_ = _ao_fole(E, pid, f_)
        if p.get('estrada') and not p.get('fora') and (E['lugares'][p['estrada']].get('bando') or 0): ef.append(['lugar', p['estrada'], 'bando', 'soma', -1])
        resto = [x for x in p['L'] if x is not f_]; p = dict(p, L=resto, anda=any(x.get('anda') for x in resto)) if resto else None
        if _mole(E, 'variedade', ef + [_o('presos', p)], pid, f"{f_['n']} chega ao fole") is None: return []
        out.append(l_)
    if not p or not any(x.get('anda') and not x.get('vai') for x in p['L']): return out
    levados = [x for x in p['L'] if x.get('anda') and not x.get('vai')]; fica = [x for x in p['L'] if x not in levados]
    rv = _est().da_etapa('reinos'); r = rv.reino_de(E, lid) if rv and hasattr(rv, 'reino_de') else 'r_hoje'
    frase, fama = F.LEI.get(r, F.LEI['r_hoje'])
    if fama is None: return out + [frase + ' (`indole.py destino solta` ou outro).']
    c = _conta(E, p.get('conta')); fama = 0 if p.get('fama') else max(0, fama - c['fama'])      # a fama é da captura, e não de cada viagem à guarda; e uma só por luta, venha da caixa ou daqui
    if __import__('dons').calado(E, pid): fama = 0
    n = len(levados); ef = [_o('presos', dict(p, L=fica, anda=any(x.get('anda') for x in fica), fama=bool(fama) or bool(p.get('fama'))) if fica else None)] + ([['pessoa', pid, 'fama', 'soma', fama]] if fama else [])
    if fama: c = dict(c, fama=c['fama'] + fama); ef += _conta_ef(c) + _iguala_ef(E, pid, c)      # a guarda já deu a fama desta luta: entregar o outro depois não dá de novo
    if p.get('estrada') and not p.get('fora'):
        q = min(n, E['lugares'][p['estrada']].get('bando') or 0)
        if q: ef.append(['lugar', p['estrada'], 'bando', 'soma', -q])
    _mole(E, 'variedade', ef, pid, 'os presos entregues')
    for x in levados: G.avisa('vencido', E, pid, x['n'], 'poupou', lid)
    return out + [f"{frase} ({n} {'entregue' if n == 1 else 'entregues'}{f'; fama +{fama}' if fama else ''})."]


def bloco_ef(E, pid, esforco=None, dorme=False):
    """efeitos no evento do bloco: o que ficou sem resposta vai embora; quem vai junto come e foge; no ermo não entram"""
    p = _presos(E)
    if not p or pid != _est().eu(E): return []
    r = E['relogio']; passou = (r['dia'], r['bloco']) != (p['dia'], p['bloco'])
    if not p.get('anda'): return _solta_todos(E, p) if passou else []
    estado = _est(); eu = E['gente'][pid]; m = eu.get('marca') or {}
    if m.get('caca') or m.get('masmorra'): return _solta_todos(E, p)
    pend = _pendentes(p); L = [x for x in p['L'] if x.get('anda')]; ef = []
    if pend and passou:
        ef += _volta_bando(p, pend)
        E['turno']['notas'].append(f"(à mesa) sem resposta, {', '.join(x['n'] for x in pend)} {'vai' if len(pend) == 1 else 'vão'} embora")
        pend = []
    ficam = []; fogem = 0; comida = tinha = (eu.get('carga') or {}).get('comida', 0); comeu = p.get('comeu') == r['dia']; q = .12 if r['bloco'] >= 3 else .06
    if dorme is False: q /= 2
    for x in L:
        foge = bool(m.get('viagem')) and estado.sorte(E, f"cena|foge|{x['n']}").random() < q
        if not comeu:
            if comida >= 1: comida -= 1; ef.append(['pessoa', pid, 'carga.comida', 'soma', -1])
            else: foge = True
        if foge: fogem += 1
        else: ficam.append(x)
    if tinha > comida: E['turno']['notas'].append(f'os presos comem {tinha - comida} de comida')
    if fogem and p.get('estrada') and p.get('fora'): ef.append(['lugar', p['estrada'], 'bando', 'soma', fogem])
    if fogem: E['turno']['notas'].append(f'{fogem} dos presos fugiu' if fogem == 1 else f'{fogem} dos presos fugiram')
    if fogem or not comeu or len(ficam) + len(pend) != len(p['L']):
        fica = ficam + pend
        ef.append(_o('presos', dict(p, L=fica, comeu=r['dia'], anda=bool(ficam)) if fica else None))
    return ef


def nao_leva(E, pid):
    """a recusa de entrar em ermo ou masmorra com presos na mão (ou None)"""
    p = _presos(E)
    if not p or not p.get('anda') or pid != _est().eu(E): return None
    n = [x['n'] for x in p['L'] if x.get('anda')]
    return f"com {', '.join(n)} preso{'s' if len(n) > 1 else ''} na mão não se entra ali: entregue num povoado ou decida antes (`indole.py destino CHAVE`)"


def dia(E):
    """o dia virou: o tronco, a jura, o resgate, o conserto prometido e os presos sem resposta. Barato: lê e sai"""
    oc = _oc(E); pid = _est().eu(E)
    if not pid or E['gente'][pid]['estado'] != 'vivo' or _est().luta_aberta(E): return
    hoje = E['relogio']['dia']; estado = _est(); eu = E['gente'][pid]
    p = oc.get('presos')
    if p and not p.get('anda') and p['dia'] < hoje: _mole(E, 'variedade', _solta_todos(E, p), pid, 'os presos se arrastam embora')
    elif p and _pendentes(p) and p['dia'] < hoje:
        vao = [x for x in p['L'] if x.get('anda')]
        _mole(E, 'variedade', _volta_bando(p, _pendentes(p)) + [_o('presos', dict(p, L=vao, anda=True))], pid, 'os presos sem resposta se arrastam embora')
    am = oc.get('amarrados') or []
    velhos = [x for x in am if x['dia'] < hoje]
    if velhos:
        ef = []; volta_ = {}
        for x in velhos:
            d = estado.sorte(E, f"cena|tronco|{x['n']}").randrange(100)
            if F.AMARRA[0] <= d < F.AMARRA[0] + F.AMARRA[1]:
                if x.get('est'): volta_[x['est']] = volta_.get(x['est'], 0) + 1
                _solto(E, x, x['mo'], x['lid'], 'amarrado', ef)
        ef += [['lugar', k, 'bando', 'soma', n] for k, n in volta_.items()]
        _mole(E, 'variedade', ef + [_o('amarrados', [x for x in am if x not in velhos] or None)], pid, 'o que foi feito dos que ficaram no tronco')
    juras = oc.get('juras') or []
    if juras:
        fica = []; ef = []
        for x in juras:
            it = E['itens']['itens'].get(x['iid']) or {}
            quebra_ = not x['cumpre'] or it.get('dono') != x['quem']
            if quebra_ and hoje - x['dia'] >= F.CONSERTO_DIAS:
                if x.get('est'): ef.append(['lugar', x['est'], 'bando', 'soma', 1])
                _solto(E, x, x['mo'], x['lid'], 'jurou e quebrou', ef)
            elif hoje - x['dia'] < 91: fica.append(x)
        if len(fica) != len(juras): _mole(E, 'variedade', ef + [_o('juras', fica or None)], pid, 'uma jura chega ao fim')
    g = oc.get('resgate')
    if g and hoje >= g['quando']:
        ef = [_o('resgate', None)]; tem = ((E['lugares'].get(g.get('est') or g['lid']) or {}).get('estoque') or {}).get('prata', 0)
        x = min(g['quer'], tem // 2) if estado.sorte(E, f"cena|resgate|{g['n']}").random() >= .25 else 0
        if x: ef += [['estoque', g.get('est') or g['lid'], 'prata', 'soma', -x], ['pessoa', pid, 'moedas', 'soma', x]]
        _mole(E, 'variedade', ef, pid, f"o resgate de {g['n']}")
        E['turno']['notas'].append(f"O resgate de {g['n']}: {x} de prata." if x else f"Vieram por {g['n']} sem prata nenhuma, e o levaram de noite.")
    pr = (eu.get('marca') or {}).get('promessa_oficio')
    if pr and pr.get('quem') and (dono := E['gente'].get(pr['quem']) or {}).get('estado') != 'vivo':      # (variedade) a promessa a quem morreu some, com uma nota; o pedido que já nasceu sai sem custo
        x = (E['mundo'].get('caixa') or {}).get(pr.get('xid'))
        if x and x.get('fim') is None: _mole(E, 'caixa', [['mundo', 'caixa', pr['xid'], 'fim', 'poe', x['padrao']]], pid, 'o pedido de quem morreu sai da caixa'); __import__('caixa').quita(E)
        if _mole(E, 'variedade', [['pessoa', pid, 'marca.promessa_oficio', 'poe', None]], pid, 'a promessa a quem morreu se desfaz'): E['turno']['notas'].append(f"(à mesa) {dono.get('nome', 'quem pediu')} morreu: o conserto que você prometeu não se cobra mais.")
        return
    if pr and not pr.get('xid') and hoje - pr['dia'] >= F.CONSERTO_DIAS // 2:
        import caixa
        nada = ['pessoa', pid, 'marca.promessa_oficio', 'poe', None]; metal = min((b for b, n in (eu.get('carga') or {}).items() if b.startswith('metal:') and n >= 1), default='metal:0'); c = ((eu.get('marca') or {}).get('palavra_dada') or {}).get('cumpriu', 0)
        try:
            xid = caixa.nova(E, pr.get('quem') or pr['lid'], 'o conserto que você prometeu no meio da briga', hoje + 7, dict(a='consertar (1 de metal)', b='não consertar (fama −1)' if eu.get('fama', 0) > 0 else 'não consertar'),
                             dict(a=[['pessoa', pid, f'carga.{metal}', 'soma', -1], ['pessoa', pid, 'marca.palavra_dada', 'poe', dict(cumpriu=c + 1, dia=hoje)], nada], b=[nada] + _fama(E, pid, 1)), 'b', tipo='variedade')
        except SystemExit: _mole.n += 1; return
        if xid: _mole(E, 'variedade', [['pessoa', pid, 'marca.promessa_oficio', 'poe', dict(pr, xid=xid)]], pid, 'o dono da peça apareceu'); __import__('cena').avisa(E, xid, 'o conserto prometido no meio da briga não se fez' + (' (fama −1)' if eu.get('fama', 0) > 0 else ''))


def conta_fala(E, pid, ouvinte, degrau=None, jeito=None):
    """fala.conta: fora da luta, a palavra quebrada também pesa"""
    return [(-4, 'aqui se sabe que você quebrou a palavra')] if pid in E['gente'] and quebrou(E, E['gente'][pid]['lugar']) else []


def linha_mesa(E):
    p = _presos(E)
    if not p: return ''
    vao = len(p['L']) - len(_pendentes(p))
    return f"Presos: {len(p['L'])}" + (f' ({vao} a caminho da guarda)' if vao else '') + (' (decidir: `indole.py presos`)' if _pendentes(p) else '') + '.'


def linhas_mestre(E):
    oc = _oc(E); out = []
    p = oc.get('presos')
    if p: out.append(f"presos em {p['lid']} (motivo {p['mo']}): " + ', '.join(f"{x['n']} [{x['ind']}]" for x in p['L']))
    for k in ('amarrados', 'juras', 'resgate'):
        if oc.get(k): out.append(f'{k}: {oc[k]}')
    return out


def efeitos_entrada(E): return []
