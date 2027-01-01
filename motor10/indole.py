#!/usr/bin/env python3
"""indole.py — MOTOR 10, A ETAPA DA VARIEDADE, ÁREA 11 (a luta): QUEM ESTÁ NA FRENTE (a índole, o motivo e o plano), QUEM VOLTA, e o rival que aprende o jeito de lutar do personagem.
O desenho: projeto/etapa_variedade/areas/11_luta.md, §5, §6, §8. As tabelas: tabelas_indole.py. A fala, os vivos e a palavra são de cena_fala.py; o chão é de cena.py.

Na luta tudo só existe com S['ind'] ou S['plano']: sem a chave, nada se lê nem se rola. No mundo, só com o marco da etapa.

  python3 indole.py presos | pergunta NOME | destino CHAVE [NOME|todos]     os vivos da última luta (a conta é de cena_fala.py)
  python3 indole.py soltos                                                  quem saiu vivo das suas mãos e ainda anda por aí
  python3 indole.py volta PID LETRA                                         responde a quem voltou (é a mesma caixa)
  python3 indole.py mestre                                                  SÓ O MESTRE: os cabos, o rol, a volta marcada
"""
import sys
import ganchos as G
import tabelas_indole as T
import tabelas_essencias as TE


def _L(): import luta; return luta


def _vizinho(nome):
    try: return __import__(nome)
    except ModuleNotFoundError as e:
        if e.name != nome: raise
        return None


def _cena(nome, *a, **k):
    fn = getattr(_vizinho('cena'), nome, None); return fn(*a, **k) if fn else None


def _tem_fala(nome): return getattr(_vizinho('cena_fala'), nome, None)


def _ativa(S): return not S.get('duelo') and bool(S.get('ind') or S.get('plano'))


def _tapa(S, f):
    if getattr(_vizinho('cena'), 'tapa', None): return _cena('tapa', S, f)
    L = _L(); t = f['x'] - L.frente(f)
    return S['lugar'].get('sem_saida') == f['lado'] or any(e['x'] == t for e in L.inimigos(S, f))


# ==================== o que se pergunta ====================
def calado(S, f): return ((f.get('ind') or {}).get('calou') or 0) >= S['r']


def de(S, nome):
    """a chave da índole de quem tem esse nome, ou None (também quando a essência oposta a calou)"""
    f = _L().por_nome(S, nome); i = f.get('ind') if f else None
    return i.get('k') if i and not calado(S, f) else None


def cabo(S, lado='B'):
    n = (S.get('ind') or {}).get('cabo'); f = _L().por_nome(S, n) if n else None
    return f if f and f['lado'] == lado and f['estado'] == 'pe' else None


def motivo(S): return (S.get('ind') or {}).get('mo') or 'soldo'


def sabe(E, k):
    import estado, caderno
    eu = estado.eu(E); return bool(eu) and caderno.sabe(E['gente'][eu], f'hab/ind-{k}')


def sabe_S(S, k): return k in (S.get('sabe') or ())


def _caiu_dos_dele(S, f): return any(o is not f and o['lado'] == f['lado'] and o['estado'] in ('caido', 'morto', 'rendido') for o in S['L'])


def fala_resp(S, alvo, jeito, extra=None):
    """a coluna do RESPONDE resolvida para agora: 0 (nada muda), 1, -1, 2 (cede sem dado) ou 'x' (sai ao contrário)"""
    k = de(S, alvo['nome'])
    if not k: return 0
    if jeito == 'semear': return 1 if k in ('segundo', 'arrastado') else 'x' if k == 'cao' else 0
    if jeito not in T.COLUNA: return 0
    if k == 'sem_nada' and jeito == 'oferta' and alvo['pv'] < alvo['pvmax'] and alvo.get('agressor'): return 'x'      # ferido por vocês, não ouve mais
    r = T.RESPONDE[k][T.COLUNA[jeito]]
    if r == 2: return 2 if _caiu_dos_dele(S, alvo) or alvo['pv'] < alvo['pvmax'] or k == 'sem_nada' and jeito == 'oferta' else 1
    if r == 'c': c = _L().por_nome(S, (S.get('ind') or {}).get('cabo')); return 2 if c and c is not alvo and c['estado'] != 'pe' else 0
    return 1 if r == '+' else -1 if r == '-' else r


def ouviu(S, alvo, jeito, passou, sobra=0, quem=None):
    """depois da fala (cena_fala a chama): o que saiu ao contrário firma o ânimo dele até o fim"""
    if not passou and fala_resp(S, alvo, jeito) == 'x' and not alvo['ind'].get('animo'):
        alvo['ind']['animo'] = 1; alvo['coragem'] = alvo.get('coragem', 0) + 2


def quer_dinheiro(S, alvo): return 2 * int(alvo.get('nivel') or 1) * (2 if alvo['pv'] >= alvo['pvmax'] else 1)


def verdade(E, mo, LID=None): return T.MOTIVOS.get(mo, T.MOTIVOS['soldo'])['verdade']


def destino(*a, **k):
    import cena_fala; return cena_fala.destino(*a, **k)


def quebrou(E, lid):
    fn = _tem_fala('quebrou'); return bool(fn and fn(E, lid))


def solto_ef(E, n, ind, mo, onde, como, ja=(), mao=False):
    """o efeito que põe alguém no rol (leve: só texto), no máximo T.ROL_MAX, o mais velho sai"""
    rol = list((E['mundo'].get('oculto') or {}).get('soltos') or [])
    for f in ja or ():
        if list(f[:4]) == ['mundo', 'oculto', 'soltos', 'poe']: rol = list(f[4])
    rol.append(dict(n=n, ind=ind, mo=mo, dia=E['relogio']['dia'], onde=onde, como=como, **(dict(mao=True) if mao else {}), **(dict(ate=E['relogio']['dia'] + T.DESCALCO_DIAS) if como == 'descalca' else {})))
    return [['mundo', 'oculto', 'soltos', 'poe', rol[-T.ROL_MAX:]]]


# ==================== as duas portas: sair e virar ====================
def tira(S, f, estado, txt=None, golpe=False, quite=False):
    """a ÚNICA porta de saída da área: rendido, saiu ou fugiu. Devolve False se não saiu"""
    L = _L()
    if f['estado'] != 'pe' or S['fim']: return False
    f['estado'] = estado; f.pop('pende', None)
    if quite: f['quite'] = True
    t = txt or f"{f['nome']} " + dict(rendido='SE RENDE', saiu='sai da luta', fugiu='FOGE')[estado]
    L.diz(S, '  ' + t); L._para(S, f, f"{f['nome']} se rendeu" if estado == 'rendido' else t)
    if golpe:
        L._golpe_livre(S, f, 'pelas costas')
        if L._nao_saiu(S, f): return False
    if f.get('lider'):
        for o in list(L.de_pe(S, f['lado'])): L._moral(S, o, 'lider_caiu')
    if (S.get('ind') or {}).get('cabo') == f['nome']: _sem_cabo(S, f)
    L._fim(S); return True


def vira(S, f, txt=None):
    """muda de lado (o lado em que começou fica em f['lado0'], para as contas do bando)"""
    L = _L()
    if f['estado'] != 'pe' or S['fim']: return False
    f['lado0'] = f.get('lado0') or f['lado']; f['lado'] = L.outro(f['lado']); f.update(lider=False, guarda=None, papel='frente', cacado=None, agressor=None, abalado=False, acuado=False)
    for o in S['L']:
        if o.get('cacado') == f['nome']: o['cacado'] = None
        if o.get('guarda') == f['nome']: o['guarda'] = None
    L.diz(S, '  ' + (txt or f"{f['nome']} larga os dele e se põe do seu lado")); L._para(S, f, f"{f['nome']} mudou de lado"); L._fim(S); return True


def _cabo_de_pe(S, f): return bool(cabo(S, f['lado']))


def _sem_cabo(S, c):
    """o cabo caiu, saiu ou se rendeu: o que isso faz em quem estava com ele (uma vez)"""
    I = S.get('ind')
    if not I or I.get('cabo_fora'): return
    I['cabo_fora'] = 1; L = _L(); lado = c.get('lado0') or c['lado']
    p = S.get('plano')
    if p and not p.get('feito') and p['k'] not in ('levar', 'chifre'): quebra_plano(S, 'sem o chefe')
    kc = (c.get('ind') or {}).get('k')
    for o in [x for x in S['L'] if x['lado'] == lado and x is not c and x['estado'] == 'pe']:
        if S['fim']: return
        k = de(S, o['nome'])
        if k == 'cao':
            o.update(guarda=None, papel='frente'); _moral0(o)
            if c['estado'] == 'rendido': _viu(S, o); tira(S, o, 'rendido', f"{o['nome']} larga a arma junto com o dono")
            else: o['cacado'] = c.get('agressor'); _viu(S, o)
        elif k == 'arrastado' and o['pv'] >= o['pvmax'] and len(L.de_pe(S, lado)) < len(L.de_pe(S, L.outro(lado))):
            _viu(S, o)
            if o['ind'].get('vira') == 'vira': vira(S, o)
            else: tira(S, o, 'saiu', f"{o['nome']} baixa a arma e vai embora", quite=True)
        elif k == 'segundo':
            I['cabo'] = o['nome']; I['cabo_fora'] = 0; _viu(S, o); o['ind']['trato'] = 1
            _propoe(S, o)
    if kc == 'mao_fria':
        for o in [x for x in S['L'] if x['lado'] == lado and x is not c and x['estado'] == 'pe']:
            if S['fim']: return
            if o['pv'] < o['pvmax'] * (.75 if _tapa(S, o) else .5): tira(S, o, 'rendido', f"{o['nome']} larga a arma: ninguém mais o obriga")


def _moral0(f):
    m = (f.get('ind') or {}).get('moral0')
    if m: f['moral'] = m


def _firma(f):
    if 'moral0' not in f['ind']: f['ind']['moral0'] = f.get('moral', 'testa')
    f['moral'] = 'firme'


def _viu(S, f):
    k = f['ind']['k']; f['ind']['visto'] = True
    if k not in S.setdefault('ind_viu', []): S['ind_viu'].append(k)


def _quem_manda(S, lado):
    L = _L(); g = L.de_pe(S, lado)
    return next((o for o in g if o.get('controla')), None) or L.lider(S, lado) or (g[0] if g else None)


def _propoe(S, f):
    """a trégua que o Segundo e o Couro Velho propõem (a fala é de cena_fala)"""
    fn = _tem_fala('fala'); L = _L(); a = _quem_manda(S, L.outro(f['lado']))
    if fn and a and not f['ind'].get('propos'): f['ind']['propos'] = 1; fn(S, f, 'tregua', a, None, robo=True)


# ==================== o banco: pôr à mão ====================
def poe(S, ind=None, plano=None, obj=None, lado='B', cabo=None, mo='soldo', gesto=None):
    """o mesmo que o luta.cenario põe, escrito à mão: ind = {nome: chave}; gesto = {nome: chave}"""
    L = _L()
    if obj: _cena('quer', S, obj)
    if ind is None and plano is None: return
    ind = ind or {}; g = L.de_pe(S, lado)
    c = cabo or next((f['nome'] for f in g if f.get('lider')), None) or next((n for n, k in ind.items() if k not in T.SO_COM_CABO), None) or max(g, key=lambda f: f.get('nivel') or 0)['nome']
    S['ind'] = dict(cabo=c, mo=mo, rende=True, lado=lado)
    for n, k in ind.items(): _da(S, L.por_nome(S, n), k)
    if plano: _poe_plano(S, plano, lado)
    for n, k in (gesto or {}).items():
        f = L.por_nome(S, n); f.setdefault('ind', dict(k=None, ess=None, visto=False))['gesto'] = k; S['cartas'] = S.get('cartas', 0) + 1


def _da(S, f, k, vira_='vai', depois='mao_fria'):
    L = _L(); c = S['ind']['cabo']
    f['ind'] = dict(k=k, ess=T.INDOLES[k]['ess'], visto=False)
    if k == 'cao' and c != f['nome']: f['guarda'] = c; f['papel'] = 'guarda'
    if k == 'arrastado': f['ind']['vira'] = vira_
    if k == 'primeira': f['ind']['depois'] = depois
    if k == 'conta_certa':
        al = L.de_pe(S, L.outro(f['lado']))
        if al: f['cacado'] = max(al, key=lambda o: (o.get('nivel') or 0, o['nome']))['nome']


def _poe_plano(S, k, lado):
    L = _L(); g = L.de_pe(S, lado); c = (S.get('ind') or {}).get('cabo'); out = [f for f in g if f['nome'] != c] or g
    if k == 'roda': quem = [f['nome'] for f in sorted(out, key=lambda f: (L.arma_de(S, f)['folego'], f['nome']))[:2 if len(g) >= 5 else 1]]
    elif k == 'ferro_pescoco' and c: quem = [c]      # começa quando perdem metade, e o cabo caído quebra qualquer plano: num bando de três só sobra ele, e com outro no lugar o plano nunca começava
    elif k in ('levar', 'ferro_pescoco', 'chifre', 'trapo'): quem = [max(out, key=lambda f: (f.get('nivel') or 0, f['nome']))['nome']]
    elif k == 'chao': quem = [c] if c else [g[0]['nome']]
    else: quem = [f['nome'] for f in g]
    S['plano'] = dict(k=k, lado=lado, passo=0, quem=quem, casa=None, feito=None); S['cartas'] = S.get('cartas', 0) + (2 if k == 'chao' else 1)


def quebra_plano(S, por):
    L = _L(); p = S.get('plano')
    if not p or p.get('feito'): return
    p['feito'] = 'quebrado'; S['plano_viu'] = p['k']
    for n in p['quem']:
        f = L.por_nome(S, n)
        if f and f['estado'] == 'pe': f['atordoado'] = max(f['atordoado'], 1); f.pop('volta_por', None); f.pop('trapo', None); f.pop('refem', None)
    _fim_cerco(S)
    L.diz(S, f"    o plano deles se desfaz ({por})")


def desfaz_trapo(S, f, e, como):
    """quem olha de perto o joelho no chão (`medir`), ou o amarra, acha a faca: o plano se desfaz"""
    S['plano_viu'] = 'trapo'; _L().diz(S, f"  {f['nome']} {como} {e['nome']} e vê a faca na mão boa: a rendição era falsa"); quebra_plano(S, 'viram a faca')


def _fim_cerco(S):
    if 'sem_saida0' in S:
        v = S.pop('sem_saida0')
        if v: S['lugar']['sem_saida'] = v
        else: S['lugar'].pop('sem_saida', None)


# ==================== na luta ====================
@G.em('luta.abre', 45)
def _abre(S):
    if not _ativa(S): return
    L = _L()
    for f in S['L']:
        i = f.get('ind')
        if not i or not i.get('k'): pass
        elif i['k'] in ('sem_nada', 'olho_branco') or i['k'] == 'cao' and cabo(S, f['lado']) not in (None, f): _firma(f)
        if i and i.get('gesto'): _liga_gesto(S, f)
    p = S.get('plano')
    if p:
        al = L.de_pe(S, L.outro(p['lado']))
        if al: p['x0'] = [min(f['x'] for f in al), max(f['x'] for f in al)]


def _liga_gesto(S, f):
    import habilidade as HB, novas
    if not S.get('hab'):
        S['hab'] = True
        for o in S['L']: HB.prepara(S, o)
    g = novas.gestos_de(S, f)
    f.setdefault('hab', {}).update(g); f['ind']['gesto_g'] = g.get(f['ind']['gesto']); S['artes'] = True


@G.em('luta.turno', 45)
def _turno(S, f):
    if not _ativa(S) or not f.get('ind'): return
    L = _L(); i = f['ind']
    if i.get('calou') and i['calou'] < S['r'] and i.get('moral0') and (i['k'] != 'cao' or _cabo_de_pe(S, f)): f['moral'] = 'firme'
    if i.get('gesto_g'):                                    # a cada três rodadas
        if (S['r'] - 1) % 3: f['hab'].pop(i['gesto'], None)
        else: f['hab'][i['gesto']] = i['gesto_g']
    if i.get('ferro'):
        o = L.por_nome(S, i['ferro'][0])
        if o and o['estado'] == 'caido' and S['r'] > i['ferro'][1] and L.dist(f, o) <= 1 and not calado(S, f):
            o['morte'][1] += 1; L.diz(S, f"  o ferro de {f['nome']} desce sobre {o['nome']}: um passo para a morte ({o['morte'][1]}/3)")
            if o['morte'][1] >= 3: o['estado'] = 'morto'; L.diz(S, f"  ☠ {o['nome']} morre"); L._para(S, o, f"{o['nome']} morreu"); G.avisa('luta.caiu', S, o)
        if not o or o['estado'] != 'caido' or S['r'] > i['ferro'][1]: i.pop('ferro')
    if i.get('k') == 'primeira' and S['r'] >= 4 and f['estado'] == 'pe':
        k = i.get('depois') or 'mao_fria'; i.update(k=k, ess=T.INDOLES[k]['ess'])
        if k == 'cao' and cabo(S, f['lado']) not in (None, f): f['guarda'] = S['ind']['cabo']; f['papel'] = 'guarda'


@G.em('luta.decide', 41)
def _decide(S, f, pagou):
    if not _ativa(S): return None
    L = _L()
    if f.get('controla') or f['chao'] or f['fol'] <= 0 or f.get('pende') or L._agarrado(S, f): return None
    r = _plano_faz(S, f)
    if r: return r
    k = de(S, f['nome'])
    if not k or f['lado'] == 'A' and k not in T.DO_LADO_DE_CA: return None
    i = f['ind']; ini = L.inimigos(S, f)
    if not ini: return None
    colado = [e for e in ini if L.dist(f, e) <= 1]
    par = next((o for o in L.de_pe(S, f['lado']) if o is not f and (o.get('ind') or {}).get('par') and S['r'] - o['ind']['par'][1] <= 1 and de(S, o['nome']) == 'peito'), None)
    if par and f['lado'] == 'B' and not colado and S['r'] <= 1: return ('espera',)
    if k == 'pe_leve' and not i.get('tentou') and (f['pv'] < f['pvmax'] * .15 or _caiu_dos_dele(S, f) and f['pv'] < f['pvmax'] * .3): return ('ind', 'foge', None)
    if k == 'de_soldo' and sum(o['pv'] for o in L.de_pe(S, f['lado'])) < .35 * sum(o['pv'] for o in ini): return ('ind', 'sai', None)
    if k == 'olho_branco' and f['pv'] < f['pvmax'] * .25 and colado and not i.get('agarrou'): return ('ind', 'agarra', colado[0]['nome'])
    if k == 'mao_fria' and not i.get('ferro'):
        for o in S['L']:
            if o['lado'] != f['lado'] and o['estado'] == 'caido' and L.dist(f, o) <= 1 and max(o['morte']) < 3 and not any(L.dist(a, o) <= 1 for a in ini): return ('ind', 'ferro', o['nome'])
    if k == 'primeira' and not i.get('esperou') and not colado: i['esperou'] = S['r']; return ('espera',)
    if k == 'couro_velho':
        if f['fol'] <= f['folmax'] // 6 and not colado: return ('folego',)
        if len(ini) >= 2 * len(L.de_pe(S, f['lado'])) and not i.get('propos') and _tem_fala('fala'):
            a = _quem_manda(S, L.outro(f['lado'])); nao = _tem_fala('por_que_nao')      # se a fala não cabe agora, ele bate: a ação não se perde
            if a and not (nao and nao(S, f, 'tregua', a, None)): i['propos'] = 1; return ('fala', 'tregua', a['nome'], None)
    if k == 'segundo':
        c = cabo(S, f['lado'])
        if c and c is not f and c['pv'] < c['pvmax'] * .5:
            dx = -L.frente(f)
            if not i.get('atras') and L._livre(S, f, f['x'] + dx, False): i['atras'] = 1; _viu(S, f); return ('anda', dx, True, None)
            return ('espera',)
    return None


def _plano_faz(S, f):
    L = _L(); p = S.get('plano')
    if not p or p.get('feito') or f['lado'] != p['lado'] or f['nome'] not in p['quem']: return None
    k = p['k']; ini = L.inimigos(S, f)
    if not ini: return None
    colado = [e for e in ini if L.dist(f, e) <= 1]; tras = -L.frente(f)
    vai = lambda e: ('anda', 1 if e['x'] > f['x'] else -1, False, e) if e['x'] != f['x'] and L._livre(S, f, f['x'] + (1 if e['x'] > f['x'] else -1), True) else None
    foge = lambda: ('anda', tras, True, None) if L._livre(S, f, f['x'] + tras, False) else None
    if k == 'roda' and S['r'] <= 1: f['volta_por'] = 1; return ('espera',)
    if k == 'cansar':
        f['postura'] = 'defensiva'
        return None if colado else ('espera',)
    if k == 'tempo' and S['r'] < 3 and not colado: f['postura'] = 'defensiva'; return ('espera',)
    if k == 'levar':
        if f.get('roubou'): return foge()
        if p['passo']: return None                                  # uma tentativa só: errou a mão, vai à briga
        al = [e for e in ini if e.get('id') or not f.get('mundo')]
        if not al: return None
        e = max(al, key=lambda e: (((S.get('cena_fala') or {}).get(e['nome']) or {}).get('bolsa') or 0, -L.dist(f, e), e['nome']))
        return ('ind', 'rouba', e['nome']) if L.dist(f, e) <= 1 else vai(e)
    if k == 'chifre':
        return ('ind', 'toca', None)
    if k == 'chao' and S['r'] in (1, 3) and p.get('casa') != S['r']:
        r = _cena('usa_robo', S, f, forca=True)
        if r: p['casa'] = S['r']; return r
    if k == 'ferro_pescoco' and not f.get('refem'):
        g = [o for o in S['L'] if o['lado'] == p['lado']]
        if len(L.de_pe(S, p['lado'])) * 2 > len(g): return None
        v = next((o for o in S['L'] if o['lado'] != p['lado'] and not o.get('controla') and (o['estado'] == 'caido' or o['estado'] == 'pe' and o.get('guardado'))), None)
        if not v: return None
        return ('ind', 'pescoco', v['nome']) if L.dist(f, v) <= 1 else vai(v)
    if k == 'ferro_pescoco': return ('espera',)
    if k == 'trapo':
        if f.get('trapo'): return ('ind', 'trapo', colado[0]['nome']) if colado and S['r'] > f['trapo'] else ('espera',)      # a faca só sai na rodada seguinte: dá tempo de o medir, de o amarrar ou de se afastar
        if S['r'] >= 2 and f['pv'] > f['pvmax'] * .5 and not p['passo']: return ('ind', 'ajoelha', None)
    return None


@G.em('luta.alvo', 50)
def _alvo(S, f, limpos):
    if not _ativa(S) or f.get('controla'): return None
    L = _L(); resto = _cena('sem_altar', S, f, limpos) or limpos
    fora = [x for x in resto if not x[0].get('volta_por')] or resto
    p = S.get('plano')
    if p and not p.get('feito') and p['k'] == 'mao_que_cura' and f['lado'] == p['lado']:
        e = min(fora, key=lambda x: (not x[0].get('feiticos'), not L.arma_de(S, x[0])['distancia'], x[0]['pv'] / x[0]['pvmax'], x[0]['nome']))
        if (S.get('ind') or {}).get('cabo') == f['nome']:
            for o in L.de_pe(S, f['lado']): o['cacado'] = e[0]['nome']
        return e
    k = de(S, f['nome'])
    if not k or f['lado'] == 'A' and k not in T.DO_LADO_DE_CA: return None
    if k == 'peito':
        if S['r'] > 1 or any(L.dist(f, x[0]) <= 1 for x in limpos): return None      # procura o maior na chegada; engajado, bate em quem dá
        g = [x for x in fora if x[0]['pv'] >= x[0]['pvmax'] * .12]
        if not g: return None
        e = max(g, key=lambda x: (x[0].get('nivel') or 0, -L.dist(f, x[0]), x[0]['nome'])); f['ind']['alvo'] = e[0]['nome']; return e
    if k == 'mao_fria': return min(fora, key=lambda x: (x[0]['pv'], x[0]['nome']))
    if k == 'sem_nada':
        if f['pv'] < f['pvmax'] * .7: f['postura'] = 'agressiva'
        return max(fora, key=lambda x: (((S.get('cena_fala') or {}).get(x[0]['nome']) or {}).get('bolsa') or 0, x[0]['nome']))
    return fora[0] if len(fora) < len(limpos) and len(fora) == 1 else None


@G.em('luta.acao', 50)
def _acao(S, f, ac):
    if ac[0] != 'ind': return False
    L = _L(); que = ac[1]; e = L.por_nome(S, ac[2]) if len(ac) > 2 and ac[2] else None; i = f.get('ind') or {}; p = S.get('plano') or {}
    if i.get('k') and que in ('foge', 'sai', 'agarra', 'ferro'): _viu(S, f)
    if que == 'foge':
        i['tentou'] = 1; saiu = tira(S, f, 'rendido', f"{f['nome']} não acha saída e SE RENDE") if _tapa(S, f) else tira(S, f, 'fugiu', f"{f['nome']} vira as costas e FOGE", golpe=True)
    elif que == 'sai': tira(S, f, 'saiu', f"{f['nome']} faz a conta, abre as mãos e vai embora", quite=True)
    elif que == 'agarra' and e and e['estado'] == 'pe':
        i['agarrou'] = 1; import reacoes; reacoes.poe(S, e, 'preso', 1, f['nome']); e['exposto'] = f['exposto'] = S['r']; L.diz(S, f"  {f['nome']} se agarra em {e['nome']}: os dois ficam abertos")
    elif que == 'ferro' and e and e['estado'] == 'caido':
        i['ferro'] = [e['nome'], S['r']]; L.diz(S, f"  {f['nome']} põe o ferro no pescoço de {e['nome']}"); L._para(S, e, f"{f['nome']} pôs o ferro no pescoço de {e['nome']}")
    elif que == 'pescoco' and e:
        f['refem'] = [e['nome'], S['r']]; S['plano_viu'] = 'ferro_pescoco'; L.diz(S, f"  {f['nome']} agarra {e['nome']}: \"Mais um passo e eu corto!\""); L._para(S, e, f"{f['nome']} pôs o ferro no pescoço de {e['nome']}")
    elif que == 'rouba' and e:
        e['exposto'] = S['r']; p['passo'] = 1; meu = sum(L.d20x()) + sum(L.d20x()) + (f.get('nivel') or 0) // 8 + T.MAO_LEVE; dele = sum(L.d20x()) + sum(L.d20x()) + (e.get('nivel') or 0) // 8; S['plano_viu'] = 'levar'
        if meu > dele: f['roubou'] = dict(de=e['nome']); L.diz(S, f"  {f['nome']} arranca a bolsa de {e['nome']}"); L._para(S, e, f"{f['nome']} levou a bolsa de {e['nome']}")
        else: p['feito'] = 'falhou'; L.diz(S, f"  {f['nome']} tenta a bolsa de {e['nome']}, e não leva")      # errou a mão: acabou o plano, sem ninguém perder o passo
        if meu > dele: f['resguardo'] = True
    elif que == 'toca':
        if f['chao'] or not p or p.get('feito'): return True
        ref = (S.get('reserva') or {}).get(f['lado']) or 0; p['feito'] = 'cumprido'; S['plano_viu'] = 'chifre'
        L.diz(S, f"  {f['nome']} toca o chifre"); L._para(S, f, f"{f['nome']} tocou o chifre")
        if ref: _cena('chama', S, f['lado'], max(1, ref // 2), 1)
        else: L.diz(S, '    ninguém responde')
    elif que == 'ajoelha':
        p['passo'] = 1; f['trapo'] = S['r']; L.diz(S, f"  {f['nome']} cai de joelhos: \"Chega, eu me entrego\""); L._para(S, f, f"{f['nome']} se rendeu")
    elif que == 'trapo' and e and e['estado'] == 'pe':
        f.pop('trapo', None); p['feito'] = 'cumprido'; S['plano_viu'] = 'trapo'; e['exposto'] = S['r']; L.diz(S, f"  o trapo era falso: {f['nome']} puxa a faca"); L.golpe(S, f, e, L.arma_de(S, f), livre='o trapo')
    elif que == 'medir' and e and e.get('trapo'): desfaz_trapo(S, f, e, 'mede')
    elif que == 'medir' and e:
        if not e.get('ind') or not e['ind'].get('k'): L.diz(S, f"  {f['nome']} mede {e['nome']}: um soldado como os outros"); return True
        k = e['ind']['k']; _viu(S, e); L.diz(S, f"  {f['nome']} mede {e['nome']}: {T.INDOLES[k]['nome']} ({T.INDOLES[k]['fraco']})")
    return True


@G.em('luta.quebra', 70)
def _quebra(S, f, rende):
    if not _ativa(S) or (S.get('ind') or {}).get('rende') is False: return None
    k = de(S, f['nome'])
    if not k: return None
    _viu(S, f)
    return 'rende' if k == 'pe_leve' and _tapa(S, f) else T.QUEBRA[k]


@G.em('luta.fixo', 50)
def _fixo(S, f, qual, w, alvo):
    if S.get('duelo') or not f.get('ind') or calado(S, f): return 0
    k = f['ind'].get('k')
    if qual == 'acerto' and k == 'arrastado': return -1 if f['pv'] >= f['pvmax'] else 2
    if qual == 'acerto' and k == 'mao_fria': return int(bool(alvo and alvo['pv'] < alvo['pvmax'] * .5))
    if qual == 'acerto' and k == 'conta_certa' and alvo and alvo['nome'] == f.get('cacado'): return 2
    if qual == 'acerto' and k == 'sem_nada': return 2
    if qual == 'acerto' and k == 'peito': return 1
    if qual == 'acerto' and k == 'segundo' and alvo and alvo['pv'] < alvo['pvmax']: return 1
    if qual == 'defesa' and k == 'conta_certa' and alvo and f.get('cacado') and alvo['nome'] != f['cacado']: return -2
    return 0


@G.em('luta.dado', 60)
def _dado(j, S, a, e, w, df, bon):
    if not _ativa(S) or (e.get('ind') or {}).get('k') != 'couro_velho' or calado(S, e): return j
    n = (S.get('gv') or {}).get('livre')
    if not n: return j
    import habilidade as HB
    if n not in {HB.nome(k) for k in HB.artes_de(a)}: return j
    v = e['ind'].setdefault('vistas', {}); v[n] = v.get(n, 0) + 1
    if v[n] < 2: return j
    _viu(S, e); _L().diz(S, f"    {e['nome']} já viu esse golpe"); return dict(j, total=j['total'] - 4)


def _avesso(S, f, essencias_):
    """a essência oposta, em voz ou lei, cala a índole por uma rodada, uma vez por luta"""
    i = f.get('ind')
    if not i or not i.get('k') or i.get('calou') or f['estado'] != 'pe': return
    op = TE.OPOSTA.get(i.get('ess'))
    if any(x[0] == op and x[1] >= 2 for x in essencias_):
        i['calou'] = S['r'] + 1; _moral0(f); _L().diz(S, f"    {f['nome']} perde o jeito por um instante: {TE.E[op]['nome']} o desarma")


@G.em('luta.golpeou', 55)
def _golpeou(S, a, e, w, dano, parte):
    if not _ativa(S): return
    L = _L(); i = e.get('ind') or {}
    if e.get('ind'): _avesso(S, e, (a.get('ess') or {}).get('arma') or ())
    if a.get('ind'): _avesso(S, a, (e.get('ess') or {}).get('veste') or ())
    if i.get('par') is not None or de(S, e['nome']) == 'peito' and a['nome'] == i.get('alvo'): i['par'] = [a['nome'], S['r']]
    p = S.get('plano')
    if dano <= 0: return
    if p and not p.get('feito') and e['nome'] in p['quem']:
        if e.get('roubou') and dano > e['pvmax'] * .25: e.pop('roubou'); quebra_plano(S, 'o ladrão largou o que levava')
        elif e.get('volta_por') and w and w.get('distancia'): quebra_plano(S, 'o tiro pegou quem dava a volta')
    if e.get('refem'):
        v = L.por_nome(S, e['refem'][0])
        if v and v['estado'] == 'pe': v['pv'] = max(1, v['pv'] - dano // 2); L.diz(S, f"    a faca de {e['nome']} resvala em {v['nome']}")
        if e['estado'] == 'pe': e.pop('refem'); L.diz(S, f"    {e['nome']} larga {v['nome'] if v else 'quem segurava'}"); quebra_plano(S, 'feriram quem segurava')
    if de(S, e['nome']) == 'primeira' and 0 < e['pv'] < e['pvmax'] * .2 and e['lado'] == 'B': _viu(S, e); tira(S, e, 'rendido', f"{e['nome']} solta a arma e SE RENDE")


@G.em('luta.feiticou', 55)
def _feiticou(S, a, e, dano, k, el):
    if _ativa(S) and el and e.get('ind'): _avesso(S, e, [(el, 2)])


@G.em('luta.caiu', 55)
def _caiu(S, e):
    if not _ativa(S): return
    p = S.get('plano')
    if p and not p.get('feito') and e['nome'] in p['quem'] and p['k'] in ('chifre', 'ferro_pescoco', 'levar', 'trapo'): quebra_plano(S, f"{e['nome']} caiu")
    e.pop('refem', None)
    if (S.get('ind') or {}).get('cabo') == e['nome']: _sem_cabo(S, e)


@G.em('luta.fecha_rodada', 55)
def _fecha(S):
    if not _ativa(S) or S['fim']: return
    L = _L(); p = S.get('plano')
    if not p or p.get('feito'): _fim_cerco(S); return
    k = p['k']; lado = p['lado']; al = L.de_pe(S, L.outro(lado)); meus = [f for f in (L.por_nome(S, n) for n in p['quem']) if f and f['estado'] == 'pe']
    if not al: return
    x0 = p.get('x0') or [min(f['x'] for f in al), max(f['x'] for f in al)]
    if k == 'roda':
        if not meus: _fim_cerco(S)
        elif S['r'] == 1 and min(f['x'] for f in al) <= x0[0] - 2: quebra_plano(S, 'vocês recuaram antes do cerco')
        elif S['r'] >= 1:
            for f in meus:
                f.pop('volta_por', None); era = f['x']; f['x'] = min(o['x'] for o in al) - 1; L._pisou(S, f, era, f['nome'])
                v = min((o for o in al if o['estado'] == 'pe'), key=lambda o: (L.dist(f, o), o['nome']), default=None)
                if f['estado'] == 'pe' and v and L.dist(f, v) <= 1: v['exposto'] = S['r']; L.golpe(S, f, v, L.arma_de(S, f), livre='o cerco')
            S['sem_saida0'] = S['lugar'].get('sem_saida'); S['lugar']['sem_saida'] = L.outro(lado); S['plano_viu'] = 'roda'
            L.diz(S, f"  {', '.join(f['nome'] for f in meus)} aparece atrás de vocês"); S['paradas'].append('eles apareceram atrás de vocês'); S['houve_parada'] = True
    elif k == 'isca' and S.get('fora') and (S['r'] >= 3 or max(f['x'] for f in al) >= x0[1] + 3):
        seguiu = max(f['x'] for f in al) >= x0[1] + 3
        for g in S.pop('fora') if seguiu else [S['fora'].pop(0)]:
            x = min(o['x'] for o in al) - 1 if seguiu else max([o['x'] for o in L.de_pe(S, lado)] or [max(o['x'] for o in al) + 2]) + 1
            L._entra(S, g, lado, x); S['L'].append(g) if g not in S['L'] else None
            L.diz(S, f"  {g['nome']} sai de onde esperava"); L._para(S, g, f"{g['nome']} entrou na luta") ; S['paradas'].append('chegou gente deles'); S['houve_parada'] = True
        S['plano_viu'] = 'isca'
        if not S.get('fora'): S.pop('fora', None); p['feito'] = 'cumprido'
    elif k == 'cansar' and S.get('sem_dano', 0) >= 2: L.diz(S, '  cansam de esperar, e vêm'); quebra_plano(S, 'ninguém se cansou primeiro')
    elif k == 'tempo':
        frente = max(o['x'] for o in L.de_pe(S, lado))
        c = cabo(S, lado)
        if max(f['x'] for f in al) > frente or c and c['pv'] < c['pvmax'] * .5: quebra_plano(S, 'vocês romperam a espera')
        elif S['r'] >= 3:
            p['feito'] = 'cumprido'; S['plano_viu'] = k; n = (S.get('reserva') or {}).get(lado) or 0
            if n: _cena('chama', S, lado, -(-n // 4), 1)
            else: L.diz(S, '  o que eles esperavam não vem: avançam')
    elif k == 'levar':
        for f in meus:
            if f.get('roubou') and all(L.dist(f, e) >= 3 for e in al):
                tira(S, f, 'saiu', f"{f['nome']} some com o que levou"); p['feito'] = 'cumprido'
                if not S['fim']: _cena('acordo', S, 'longe', 'os outros somem atrás dele: conseguiram o que queriam')
    elif k == 'ferro_pescoco':
        for f in meus:
            v = L.por_nome(S, f['refem'][0]) if f.get('refem') else None
            if not v or S['r'] - f['refem'][1] < 2: continue
            f['refem'][1] = S['r']
            if v['estado'] == 'caido': v['morte'][1] += 1
            elif v['estado'] == 'pe': v['pv'] = max(1, v['pv'] - v['pvmax'] // 4)
            L.diz(S, f"  {f['nome']} corta {v['nome']}")
            if v['estado'] == 'caido' and v['morte'][1] >= 3: v['estado'] = 'morto'; L.diz(S, f"  ☠ {v['nome']} morre"); G.avisa('luta.caiu', S, v)


@G.em('luta.lugar', 50)
def _lugar(S):
    if not _ativa(S): return None
    L = _L(); out = []
    if S['r'] == 0:
        for f in S['L']:
            i = f.get('ind') or {}; k = i.get('k')
            if k and f['lado'] == 'B' and f['estado'] == 'pe':
                out.append(f"{f['nome']}: {T.INDOLES[k]['nome']} ({T.INDOLES[k]['fraco']})" if sabe_S(S, k) else T.INDOLES[k]['sinal'].format(n=f['nome']))
    p = S.get('plano')
    if p and not p.get('feito'):
        k = p['k']; h = T.PLANOS[k]
        if sabe_S(S, 'plano-' + k) or S.get('plano_viu') == k:      # (variedade) por extenso só na primeira parada em que se diz (a mesma parada redita sai igual); depois, só o nome
            agora_ = [S['r'], list(S.get('fila') or ())]; out.append(f"plano deles, {h['nome']}: {h['quebra']}" if S.setdefault('plano_dito', agora_) == agora_ else f"plano deles: {h['nome']}")
        elif S['r'] <= 1: out.append(h['sinal'])
        if k == 'isca' and S.get('fora'): out.append(f"faltam {len(S['fora'])} dos que se disse")
    return out[:3]


@G.em('luta.linha', 50)
def _linha(S, f):
    if not _ativa(S): return None
    i = f.get('ind') or {}; k = i.get('k'); out = []
    if f.get('trapo'): out.append('de joelhos, mãos à mostra')
    if f.get('refem'): out.append(f"com o ferro em {f['refem'][0]}")
    if k and (i.get('visto') or sabe_S(S, k)): out.append(T.INDOLES[k]['nome'])
    return out


@G.em('luta.opcoes', 50)
def _opcoes(S, f):
    if not _ativa(S) or not S.get('ind') or any(t in S['tempo'] for t in ('escuro', 'neblina')): return None
    L = _L()
    e = next((e for e in L.inimigos(S, f) if L.dist(f, e) <= 4 and (e.get('ind') or {}).get('k') and not e['ind'].get('visto') and not sabe_S(S, e['ind']['k'])), None)
    if not e: return None
    return [dict(k='ind/medir', nome='medir', ordem=f"medir {e['nome']}", faz='? (que gente é essa)', preco='1 ação', pode=True, porque='')]


@G.em('luta.ordem', 40)
def _ordem(S, f, txt):
    pal = txt.split()
    if not pal or pal[0] != 'medir': return None
    if not _ativa(S):
        if S.get('var') and not S.get('duelo'): sys.exit('não há o que medir nestes aqui. Nada mudou.')
        return None
    L = _L(); nome = ' '.join(pal[1:])
    e = L._quem_e(L.inimigos(S, f), nome) if nome else None
    if not e: sys.exit(f'não há "{nome}" de pé do outro lado para medir. De pé: {", ".join(x["nome"] for x in L.inimigos(S, f))}. Nada mudou.')
    if any(t in S['tempo'] for t in ('escuro', 'neblina')): sys.exit('com esse tempo não se enxerga o bastante para medir ninguém. Nada mudou.')
    if L.dist(f, e) > 4: sys.exit(f"{e['nome']} está longe demais para medir (até 4 casas). Nada mudou.")
    S['ordens'][f['nome']] = dict(acao='var', ac=['ind', 'medir', e['nome']], diz=f"medir {e['nome']}"); return ''


_ATOS = dict(foge=('procura a saída', 'procuram a saída'), sai=('faz a conta e vai embora', 'fazem a conta e vão embora'), agarra=('se agarra em {a}', 'se agarram em {a}'),
             ferro=('põe o ferro no pescoço de {a}', 'põem o ferro no pescoço de {a}'), pescoco=('agarra {a} pelo pescoço', 'agarram {a} pelo pescoço'), rouba=('vai na bolsa de {a}', 'vão na bolsa de {a}'),
             toca=('leva o chifre à boca', 'levam o chifre à boca'), ajoelha=('baixa o joelho', 'baixam o joelho'), trapo=('fica de joelhos', 'ficam de joelhos'), medir=('mede {a}', 'medem {a}'))


@G.em('luta.ato', 50)
def _ato(S, f, ac):
    return _ATOS.get(ac[1]) if ac[0] == 'ind' else None


@G.em('luta.esconde', 50)
def _esconde(X, o):
    if not _ativa(X): return
    p = X.get('plano'); i = o.get('ind')
    if p and not (sabe_S(X, 'plano-' + p['k']) or X.get('plano_viu') == p['k']): X.pop('plano'); X.pop('fora', None); o.pop('volta_por', None); o.pop('trapo', None)
    if i and not (i.get('visto') or sabe_S(X, i.get('k'))):
        if i.get('moral0'): o['moral'] = i['moral0']
        if i.get('k') == 'cao': o['guarda'] = None; o['papel'] = 'frente'
        if i.get('k') == 'conta_certa': o['cacado'] = None
        if i.get('gesto'): (o.get('hab') or {}).pop(i['gesto'], None)
        o.pop('ind')


# ==================== o mundo: quem está na estrada ====================
def _oc(E): return E['mundo'].get('oculto') or {}
def _seg(k, senao): return (getattr(__import__('tabelas_segredo'), 'CENA', None) or {}).get(k) or senao
def _hoje(E): return E['relogio']['dia']


def _mole(E, tipo, ef, texto, **k):
    """grava o que é do mundo sem derrubar o ato de quem chama; conta a recusa (a prova exige zero)"""
    import estado
    try: estado.aplica(E, tipo, ef, texto=texto, **k); return True
    except SystemExit as x: _mole.n += 1; _mole.ultimo = str(x)[:200]; return False
_mole.n = 0; _mole.ultimo = ''


def motivo_de(E, lid, B):
    """o primeiro motivo que o mundo dá (nada se sorteia)"""
    g = E['gente']
    if any(((g.get(f.get('id')) or {}).get('marca') or {}).get('desafeto') for f in B): return 'vinganca'
    l = E['lugares'].get(lid) or {}; pontas = l.get('ponta') or []
    vivas = [f for f in (E['mundo'].get('frentes') or {}).values() if not f.get('fim')]
    aqui = [f for f in vivas if f.get('onde') == lid or f.get('estrada') == lid or f.get('onde') in pontas]
    for mo, moldes in FRENTES_DE(('ordem', 'fe')):
        if any(f.get('molde') in moldes for f in aqui): return mo
    povo = next((f.get('povo') for f in B if f.get('povo')), None)
    if povo in ('goblin', 'orc') and l.get('tipo') in ('toca', 'covil'): return 'forcado' if povo == 'orc' else 'terra'
    if povo in ('goblin', 'homem-lagarto') and l.get('tipo') == 'ermo': return 'terra'
    if any(f.get('molde') in ('fome', 'seca') for f in aqui): return 'fome'
    if l.get('reino') not in (None, 'belogar'): return 'divida'
    return 'soldo'


def FRENTES_DE(q): return [x for x in T.FRENTE_MOTIVO if x[0] in q]


def _da_alma(E, pid):
    """a índole de quem tem nome: o limite, o medo, o desejo; o desafeto é de conta certa"""
    a = {}
    al = _vizinho('alma')
    if al: a = al.de(E, pid) or {}
    k = T.DO_LIMITE.get(a.get('nunca')) or T.DO_MEDO.get(a.get('teme')) or T.DO_DESEJO.get(a.get('quer'))
    return k or ('conta_certa' if ((E['gente'].get(pid) or {}).get('marca') or {}).get('desafeto') else None)


def _papel(f, frente_fe=False):
    if frente_fe: return 'culto'
    if f.get('povo') in T.PESO: return f['povo']
    n = f['nome'].rsplit(' ', 1)[0]
    return n if n in T.PESO else 'salteador'


def _sorteia(r, papel, mo, ja, idade):
    peso = dict(T.PESO[papel])
    for k, m in (T.PESO_MOTIVO.get(mo) or {}).items():
        if k in peso: peso[k] *= m
    L = [(k, p) for k, p in peso.items() if p and k not in ja and (k != 'primeira' or idade is None or 16 <= idade <= 20)]
    return r.choices([k for k, _ in L], [p for _, p in L])[0] if L else 'de_soldo'


def _idade(E, f):
    p = E['gente'].get(f.get('id'))
    if not p: return None
    import alma; return 10 if alma.crianca(p) else alma._i(p)


@G.em('luta.cenario', 76)
def _cenario(E, S, C):
    import estado, caderno
    if S.get('duelo'): return
    L = _L(); eu = estado.eu(E)
    if not eu: return
    m = E['gente'][eu].get('marca') or {}; estr = (m.get('viagem') or {}).get('estrada'); oc = _oc(E)
    B = [f for f in L.de_pe(S, 'B') if (not f.get('bicho') or f.get('povo')) and 'sem vida' not in f.get('tracos', ())]
    riv = oc.get('indole/rival') or {}; pre = oc.get('indole/preco') or {}
    for f in B:
        if riv and f.get('id') == riv.get('pid') and not f.get('licao'): f['licao'] = riv['licao']
    if not B: return
    if pre and estr and pre.get('onde') == estr and _hoje(E) <= pre.get('ate', 0): max(B, key=lambda f: f.get('nivel') or 0).setdefault('licao', pre['licao'])
    lid = (S.get('cena_lid') or [None])[0] or E['gente'][eu]['lugar']
    if not estr and (v := _tem_fala('_lei_ve')) and v(E, eu, lid): S['lei_rendido'] = True      # matar rendido aqui chama a lei, em qualquer degrau: a luta o diz antes
    if S.get('degrau', 9) < 2: return
    onde = estr or lid
    ent = oc.get(f'cabo/{estr}') if estr else None
    mo = (ent or {}).get('mo') or motivo_de(E, onde, B)
    fe = mo == 'fe'
    lider = next((f for f in B if f.get('lider')), None) or max(B, key=lambda f: f.get('nivel') or 0)
    outros = [f for f in B if f is not lider]
    S['ind'] = dict(cabo=lider['nome'], mo=mo, rende=not quebrou(E, lid), lado='B', teme=(ent or {}).get('teme'), estrada=estr)
    ja = []; fixos = list((ent or {}).get('outros') or [])
    for n_, f in enumerate([lider] + outros):
        if len(ja) >= 3: break
        r = estado.sorte_fixa(E, f"ind|{onde}|{_hoje(E)}|{f['nome']}")
        k = f.get('id') and _da_alma(E, f['id'])
        if f is lider and ent: k = ent.get('cabo') or ent.get('ind')
        elif not k and ent and ent.get('cabo') and ent['ind'] not in ja: k = ent['ind']
        elif not k and fixos: k = fixos.pop(0)
        if f is lider and k in T.SO_COM_CABO: k = 'de_soldo'
        if not k or k in ja: k = _sorteia(r, _papel(f, fe), mo, ja + (list(T.SO_COM_CABO) if f is lider else []), _idade(E, f))
        ja.append(k); _da(S, f, k, 'vira' if r.random() < .5 else 'vai', 'mao_fria' if r.random() < .5 else 'cao')
    esp = oc.get('indole/espera')
    if esp and estr == esp['onde'] and _hoje(E) <= esp['ate'] and not lider.get('id') and not any(o['nome'] == esp['n'] for o in S['L']):
        _reve(E, S, lider, esp)
    for f in L.de_pe(S, 'A'):
        if not f.get('id') or f.get('controla'): continue
        k = _da_alma(E, f['id'])
        if k in T.DO_LADO_DE_CA and k != 'cao': _da(S, f, k)
    S['sabe'] = sorted(k.split('-', 1)[1] if k.startswith('hab/ind-') else 'plano-' + k.split('-', 1)[1]
                       for k in ([f'hab/ind-{x}' for x in T.INDOLES] + [f'hab/plano-{x}' for x in T.PLANOS]) if caderno.sabe(E['gente'][eu], k))
    if S.get('degrau', 9) >= 3: _plano_do_mundo(E, S, B, onde, mo, ent)
    feitos = 0
    for f in B:                                             # o gesto: o cabo e quem tem nome, nível 8+, uma carta por luta
        k = (f.get('ind') or {}).get('k')
        if S.get('cartas', 0) >= 2 or feitos >= 2 or k not in T.GESTO_DE or (f.get('nivel') or 0) < T.GESTO_NIVEL or not (f is lider or f.get('id')): continue
        g = T.GESTO_DE[k]
        if not g:
            import tabelas_novas as N
            fam = (E['itens']['itens'].get((f.get('arma') or {}).get('item')) if isinstance((f.get('arma') or {}).get('item'), str) else S['itens'].get((f.get('arma') or {}).get('item'))) or {}
            g = next((x for x, h in N.GESTOS.items() if fam.get('familia') in (h.get('armas') or ())), None)
        if g and estado.sorte_fixa(E, f"gesto|{onde}|{_hoje(E)}|{f['nome']}").random() < .5: f['ind']['gesto'] = g; feitos += 1; S['cartas'] = S.get('cartas', 0) + 1


def _gesto_da_mao(E, S, f):
    import tabelas_novas as N
    it = (f.get('arma') or {}).get('item')
    fam = (E['itens']['itens'].get(it) if isinstance(it, str) and it in E['itens']['itens'] else (S.get('itens') or {}).get(it) if isinstance(it, str) else None) or {}
    return next((x for x, h in N.GESTOS.items() if fam.get('familia') in (h.get('armas') or ())), 'hora_certa')


def _reve(E, S, f, esp):
    """a volta `estrada`: o que ele soltou está à frente do bando, e traz um jeito a mais"""
    antigo = f['nome']; novo = esp['n']; S['ind']['cabo'] = novo; f['nome'] = novo
    for o in S['L']:
        for q in ('cacado', 'guarda', 'agressor'):
            if o.get(q) == antigo: o[q] = novo
    if antigo in (S.get('ordens') or {}): S['ordens'][novo] = S['ordens'].pop(antigo)
    if S.get('fila'): S['fila'] = [novo if x == antigo else x for x in S['fila']]
    _da(S, f, esp['ind'])
    f['ind']['gesto'] = T.GESTO_DE.get(esp['ind']) or _gesto_da_mao(E, S, f); S['cartas'] = S.get('cartas', 0) + 1
    S['ind']['espera'] = novo; _L().diz(S, f"  {novo} está à frente deles, e reconhece você")


def _plano_do_mundo(E, S, B, onde, mo, ent):
    import estado
    r = estado.sorte_fixa(E, f"plano|{onde}|{_hoje(E)}|{E['relogio']['bloco']}")
    n = len(B)
    if n < 2 or S.get('cartas', 0) >= 2: return
    oc = _oc(E); trapo_ok = S.get('degrau', 9) >= 5 and (oc.get('cena/lutas') or 0) - (oc.get('indole/trapo') if oc.get('indole/trapo') is not None else -99) >= T.TRAPO_A_CADA
    fixo = (ent or {}).get('plano1') if ent and not ent.get('usou') else None
    if fixo == 'trapo' and not trapo_ok: fixo = 'levar'
    if not fixo and r.random() >= T.CHANCE_PLANO[min(n, 3)]: return
    ks = {(f.get('ind') or {}).get('k') for f in B} | {f.get('povo') for f in B}
    serve = []
    for k, h in T.PLANOS.items():
        if h['quem'] and not ks & set(h['quem']): continue
        if n < h['minimo'] or 'goblin' in ks and k not in T.DE_GOBLIN: continue
        if h.get('motivo') and mo not in h['motivo']: continue
        if h.get('lugar') == 'cena' and not S.get('cena'): continue
        if h.get('lugar') == 'aberto' and S['lugar'].get('largura'): continue
        if k == 'trapo' and (not trapo_ok or max(f.get('nivel') or 0 for f in B) < h['nivel']): continue
        if k == 'chao' and S.get('cartas', 0): continue
        if k == 'chifre' and not (S.get('reserva') or {}).get('B'): continue      # sem gente na conta do lugar, o chifre não teria quem chamar
        serve.append(k)
    k = fixo or (r.choice(serve) if serve else None)
    if not k: return
    if k == 'isca':
        if any(f.get('id') for f in B): return
        fora = [f for f in B if f['nome'] != S['ind']['cabo'] and not f.get('ind')][-max(1, n // 3):]
        if not fora: return
        S['fora'] = fora; S['L'] = [f for f in S['L'] if not any(f is g for g in fora)]
    _poe_plano(S, k, 'B')


# ==================== depois da luta ====================
@G.em('luta.volta', 80)
def _volta(E, S, f, pid, ja):
    import estado, caderno
    if not (S.get('ind') or S.get('plano')) and not (S.get('mundo') and pid == estado.eu(E)): return []
    L = _L(); eu = estado.eu(E); ef = []
    if pid == eu:
        for k in S.get('ind_viu') or []: ef += caderno.aprende(E, pid, f'hab/ind-{k}', f"{T.INDOLES[k]['nome']}: {T.INDOLES[k]['fraco']}")
        k = S.get('plano_viu')
        if k:
            ef += caderno.aprende(E, pid, f'hab/plano-{k}', f"{T.PLANOS[k]['nome']}: {T.PLANOS[k]['quebra']}")
            if k == 'trapo': ef.append(['mundo', 'oculto', 'indole/trapo', 'poe', _oc(E).get('cena/lutas') or 0])
        lv = _vizinho('lacos_var')
        if lv and G.vale(E) and lv.rival_de(E):              # o jeito de lutar que o rival ouve contar: o que mais tirou PV nesta luta
            import desafeto
            q = desafeto._mais(*[o for o in S['L'] if o['lado'] != f['lado']], de=f['nome'])
            if q:
                j = dict(_oc(E).get('indole/jeito') or {}); j[q] = j.get(q, 0) + 1
                ef.append(['mundo', 'oculto', 'indole/jeito', 'poe', dict(sorted(j.items(), key=lambda x: -x[1])[:6])])
    if S.get('ind') and f['lado'] == 'A' and any((o.get('roubou') or {}).get('de') == f['nome'] and o['estado'] == 'saiu' for o in S['L']):
        p = E['gente'][pid]; est = S['ind'].get('estrada') or p['lugar']
        ja_tira = -sum(x[4] for x in list(ja) + ef if x[:4] == ['pessoa', pid, 'moedas', 'soma'] and x[4] < 0)
        n = int((p.get('moedas') or 0) - ja_tira) // 2
        if n > 0 and est in E['lugares']: ef += [['pessoa', pid, 'moedas', 'soma', -n], ['estoque', est, 'prata', 'soma', n]]; E['turno']['notas'].append(f"levaram {n} de prata da bolsa de {f['nome']}")
    return ef


@G.em('luta.depois', 80)
def _depois(E, S):
    if not S.get('ind'): return []
    L = _L(); linhas = []; est = S['ind'].get('estrada'); ent = _oc(E).get(f'cabo/{est}') if est else None; ef = []
    c = L.por_nome(S, S['ind'].get('cabo'))
    if ent and c:
        novo = dict(ent, usou=1)
        if ent.get('n') and not ent.get('sabido') and c['estado'] in ('fugiu', 'saiu', 'rendido', 'pe'):
            novo['sabido'] = 1; linhas.append(f"um deles grita pelo que mandava: {ent['n']}")
        if c['estado'] == 'morto': novo = None
        ef.append(['mundo', 'oculto', f'cabo/{est}', 'poe', novo])
    for o in S['L']:
        if o['estado'] == 'morto' and not o.get('id') and (o.get('ind') or {}).get('k') == 'primeira' and (o.get('lado0') or o['lado']) == 'B':
            ef += solto_ef(E, o['nome'], 'primeira', motivo(S), est, 'morto', ja=ef)
    if S['ind'].get('espera'): ef.append(['mundo', 'oculto', 'indole/espera', 'poe', None])
    if ef: _mole(E, 'variedade', ef, '(segredo do Mestre) o que ficou de quem mandava')
    return linhas


# ==================== a entrada ====================
def efeitos_entrada(E):
    import estado
    lit = _seg('CABOS_DO_SAVE', {}); ef = []
    for k, l in sorted(E['lugares'].items()):
        if not isinstance(l, dict) or l.get('tipo') != 'estrada' or not (l.get('bando') or 0) > 0: continue
        if k in lit: ef.append(['mundo', 'oculto', f'cabo/{k}', 'poe', dict(lit[k])]); continue
        r = estado.sorte_fixa(E, f'cabo|{k}'); mo = r.choice(['soldo', 'soldo', 'fome', 'ordem', 'divida'])
        ef.append(['mundo', 'oculto', f'cabo/{k}', 'poe', dict(n=None, ind=r.choice([x for x in T.INDOLES if x not in T.SO_COM_CABO]), mo=mo, teme=r.choice(['fogo', 'sangue', 'água', 'som']))])
    return [('mestre', ef, '(segredo do Mestre) há quem mande nas estradas', None)] if ef else []


# ==================== a virada: o rival, o fole, quem volta ====================
def virada(E):
    import estado
    if not G.vale(E): return
    eu = estado.eu(E)
    if not eu or E['gente'][eu].get('estado') != 'vivo' or estado.luta_aberta(E): return
    _bocas(E, eu); _rival(E); _fole(E, eu); _descalcos(E); _quem_volta(E, eu); _mao(E); _mundo_faz(E)


def _perto(E, eu, lid):
    import regiao
    l = E['lugares'].get(lid) or {}; s = regiao.saltos(E, E['gente'][eu]['lugar'])
    return min([s.get(x, 99) for x in (l.get('ponta') or [lid])]) <= 2


def _bocas(E, eu):
    """a notícia de cada cabo de nome, pelo sinal dele, três, dez e dezessete dias depois da entrada (só se o personagem está perto)"""
    import noticias
    d0 = _oc(E).get(G.MARCO); lit = _seg('CABOS_DO_SAVE', {})
    if not isinstance(d0, int): return
    feitas = _oc(E).get('indole/bocas') or 0
    cabos = [(k, v) for k, v in lit.items() if _oc(E).get(f'cabo/{k}') and v.get('boca')]
    if feitas >= len(cabos) or _hoje(E) < d0 + 3 + 7 * feitas: return
    k, v = cabos[feitas]; ef = [['mundo', 'oculto', 'indole/bocas', 'poe', feitas + 1]]
    if _perto(E, eu, k):
        ponta = (E['lugares'].get(k) or {}).get('ponta') or []
        if ponta: ef += noticias.nova(E, ponta[0], v['boca'], peso=1, ja=ef)
    _mole(E, 'variedade', ef, 'conta-se na estrada')


def _rival(E):
    lv = _vizinho('lacos_var')
    j = _oc(E).get('indole/jeito')
    if not lv or not j: return
    pid = lv.rival_de(E); p = E['gente'].get(pid) or {}
    if not pid or p.get('estado') != 'vivo' or p.get('papel') not in ('aventureiro', 'capitão', 'guarda') or lv._oficio(E, pid) or lv.vinc(E, pid)['g'] < 2: return
    fonte = max(j, key=j.get); antes = _oc(E).get('indole/rival') or {}
    if j[fonte] < 3 or j[fonte] * 2 < sum(j.values()): return
    if antes and (antes['licao'] == fonte and antes['pid'] == pid or _hoje(E) - antes['dia'] < 28): return
    import tabelas_duelo as X, noticias
    ef = [['mundo', 'oculto', 'indole/rival', 'poe', dict(pid=pid, licao=fonte, dia=_hoje(E))]]
    ef += noticias.nova(E, p['lugar'], f"{p['nome']} andou perguntando como {E['gente'][lv._eu(E)]['nome']} luta: {fonte}, disseram", peso=1, ja=ef)
    _mole(E, 'variedade', ef, f"{p['nome']} aprende um jeito (+{X.LICAO} na Defesa contra {fonte})")


def _fole(E, eu):
    import estado
    v = _oc(E).get(f'fole/{eu}')
    if not v or v.get('dia') == _hoje(E): return
    import tabelas_oficio as TO
    p = E['gente'][eu]; ch = f'fole/{eu}'; chave = TO.PREPAROS['ajudante'][1]
    sai = [['pessoa', eu, f'marca.{chave}', 'poe', v.get('era')]] if v.get('ajuda') and (p.get('marca') or {}).get(chave) == 1 else []      # o ajudante vai embora com ele
    if _hoje(E) >= v['ate']:
        if _mole(E, 'variedade', [['mundo', 'oculto', ch, 'poe', None]] + sai, f"{v['n']} vai embora do fole, livre"):
            G.avisa('vencido', E, eu, v['n'], 'poupou', p['lugar']); E['turno']['notas'].append(f"(à mesa) {v['n']} larga o fole no dia combinado, agradece e vai embora")
        return
    come = (p.get('carga') or {}).get('comida', 0) >= 1
    risco = .01 if v.get('ind') in ('cao', 'primeira', 'couro_velho', 'arrastado') else .06 if v.get('ind') == 'mao_fria' else .03
    if not come or estado.sorte(E, f'fole|{eu}').random() < risco:
        bem = next((k for k, n in sorted((p.get('carga') or {}).items()) if n >= 1 and k != 'comida'), None)
        ef = [['mundo', 'oculto', ch, 'poe', None]] + sai + ([['pessoa', eu, f'carga.{bem}', 'soma', -1]] if bem else [])
        if _mole(E, 'variedade', ef, f"{v['n']} sumiu de noite" + (f" com 1 de {estado.nome_bem(bem)}" if bem else '')):
            E['turno']['notas'].append(f"(à mesa) de manhã a cama de {v['n']} está feita e vazia" + (f"; falta 1 de {estado.nome_bem(bem)}" if bem else '') + ('' if come else '; não havia o que lhe dar de comer'))
        return
    _mole(E, 'variedade', [['pessoa', eu, 'carga.comida', 'soma', -1], ['mundo', 'oculto', ch, 'poe', dict(v, dia=_hoje(E))]], f"{v['n']} come e fica no fole")


def _descalcos(E):
    rol = _oc(E).get('soltos') or []
    volta = [x for x in rol if x.get('como') == 'descalca' and x.get('ate') and x['ate'] <= _hoje(E)]
    if not volta: return
    ef = [['mundo', 'oculto', 'soltos', 'poe', [dict(x, como='solto', ate=None) if x in volta else x for x in rol]]]
    for x in volta:
        if (E['lugares'].get(x['onde']) or {}).get('tipo') == 'estrada': ef.append(['lugar', x['onde'], 'bando', 'soma', 1])
    _mole(E, 'variedade', ef, '(segredo do Mestre) os descalços arranjaram bota e voltaram')


def _nasce(E, ch, lugar, papel, sobre, nivel):
    """a gente que o rol guardava vira pessoa (os efeitos e o nome)"""
    import estado, nomes, pessoas, talento, vila_teste
    r = estado.sorte(E, f'volta|nome|{ch}'); N = nomes.Nomes(r, usados=[g['nome'] for g in E['gente'].values()]); nome = N.gente('humano').split()[0]
    pid = 'volta_' + nomes._sem_acento(nome).replace(' ', '_')
    while pid in E['gente']: pid += '_'
    ma = dict(espada=2 * max(1, min(4, nivel // 12 + 1)))
    reg = talento.nasce(E, pid, dict(nome=nome, nivel=nivel, atributos=pessoas.padrao(nome, nivel)['atributos'], lugar=lugar, grau_oficio='oficial', maestria=ma,
                                     treino=vila_teste.treino_da_mao(ma), moedas=0, papel=papel, sobre=sobre, marca={}))
    return pid, nome, [['pessoa', 'nasce', pid, reg]]


def _arma_do_eu(E, eu):
    import estado
    return ((estado.pecas(E, eu).get('arma') or {}).get('familia'))


def _volta_de(E, eu, k, x, i):
    """(pid, quem pede, o pedido, opções, efeitos, padrão, o que vai junto) da volta k para o do rol x; None se não cabe aqui"""
    import regiao
    p = E['gente'][eu]; lugar = p['lugar']
    if not regiao.povoado(E, lugar): return None
    nivel = max(1, int(p['nivel'] * .6)); prata = int(p.get('moedas') or 0); onde = x.get('onde')
    nas = lambda papel, sobre: _nasce(E, f"{x['n']}|{x['dia']}", lugar, papel, sobre, nivel)
    afeto = lambda pid, a, r: ['pessoa', pid, f'afeto.{eu}', 'soma', dict(a=a, r=r)]
    if k == 'mao_de_ferro':
        import estado, noticias
        if not (p.get('maestria') or {}).get('forja'): return None
        pid, nome, mais = nas('lavrador', 'perdeu a força de uma mão numa briga de estrada')
        carga = p.get('carga') or {}
        metal = next((b for b, q in sorted(carga.items()) if b.split(':')[0] == 'metal' and q >= 2), None)
        couro = next((b for b, q in sorted(carga.items()) if b.split(':')[0] == 'couro' and q >= 1), None)
        mato = [['mundo', 'oculto', 'indole/mao', 'poe', dict(n=nome, pid=pid, lid=lugar, quando=_hoje(E) + T.MAO_DIAS)]]
        op = dict(c='fechar a porta'); ef = dict(c=[afeto(pid, -10, 14)])
        if metal and couro:
            op['a'] = 'fazer-lhe a peça (2 de metal, 1 de couro); ele conta o que sabe'
            conta = noticias.nova(E, lugar, f"{nome} conta por que estava na estrada: {T.MOTIVOS.get(x.get('mo'), T.MOTIVOS['soldo'])['verdade']}", peso=1)
            ef['a'] = [['pessoa', eu, f'carga.{metal}', 'soma', -2], ['pessoa', eu, f'carga.{couro}', 'soma', -1], afeto(pid, 14, 0)] + mato + list(conta)
        est = E['lugares'].get(onde) or {}
        if metal and est.get('tipo') == 'estrada' and (est.get('estoque') or {}).get('prata', 0) >= T.MAO_PRATA:
            op['b'] = f'vender-lhe um ferro pronto (2 de metal; {T.MAO_PRATA} de prata, que ele toma emprestado de quem não devia)'
            ef['b'] = [['pessoa', eu, f'carga.{metal}', 'soma', -2], ['estoque', onde, 'prata', 'soma', -T.MAO_PRATA], ['pessoa', eu, 'moedas', 'soma', T.MAO_PRATA], ['lugar', onde, 'bando', 'soma', 1]]
        if len(op) < 2: op['a'] = 'dizer que hoje não tem com que a fazer; ele vai embora sem ela'; ef['a'] = [afeto(pid, -4, 6)]      # o pedido tem sempre duas saídas, também para quem está sem matéria
        return (pid, 'à porta da forja, desarmado: quer que quem lhe tirou a mão lhe faça outra', op, ef, 'c', mais)
    if k == 'chefia':
        l = E['lugares'].get(onde) or {}
        if l.get('tipo') != 'estrada' or not l.get('bando'): return None
        pid, nome, mais = nas('ladino', 'manda agora no bando de uma estrada')
        c = dict(n=nome, ind='segundo', mo=x.get('mo') or 'soldo', teme=None, pid=pid)
        return (pid, f"para dizer que agora manda em {l['nome']}, e que você passa sem pagar", dict(a='aceitar passar de graça' + (' (fama −1)' if (p.get('fama') or 0) > 0 else ''), b='pagar como todos'),
                dict(a=[['mundo', 'oculto', f'cabo/{onde}', 'poe', dict(c, passa=True)], ['pessoa', eu, 'fama', 'soma', -min(1, p.get('fama') or 0)]], b=[['mundo', 'oculto', f'cabo/{onde}', 'poe', c]]), 'b', mais)
    if k == 'farda':
        pid, nome, mais = nas('guarda', 'guarda de vila; já andou do outro lado de uma estrada')
        return (pid, 'para pedir, de farda, que ninguém saiba de onde veio', dict(a='calar', b='dizer ao capitão quem foi'), dict(a=[afeto(pid, 8, 0)], b=[afeto(pid, -8, 20)]), 'a', mais)
    if k == 'aviso':
        f = next((f for _, f in sorted((E['mundo'].get('frentes') or {}).items()) if not f.get('fim') and f.get('passo', 0) < len(f.get('passos') or [])), None)
        if not f: return None
        pid, nome, mais = nas('ladino', 'veio de noite avisar uma coisa, e não quer ser visto')
        verd = f"{f['passos'][f.get('passo', 0)]} ({E['lugares'].get(f.get('onde'), {}).get('nome', 'perto daqui')})"
        return (pid, f"para dizer uma coisa só, de noite: \"Vem aí: {verd}\"", dict(a='ouvir e agradecer', b='mandar embora'), dict(a=[afeto(pid, 6, 0)], b=[afeto(pid, -4, 4)]), 'a', mais)
    if k == 'parente':
        pid, nome, mais = nas('lavrador', 'procura saber como morreu um dos seus')
        op = dict(a='contar a verdade', b='contar uma mentira boa'); ef = dict(a=[afeto(pid, -4, 4)], b=[afeto(pid, 2, 0)])
        if prata >= T.SANGUE_PRATA:
            op['c'] = f'pagar o preço de sangue ({T.SANGUE_PRATA} de prata)'; ef['c'] = [['pessoa', eu, 'moedas', 'soma', -T.SANGUE_PRATA], ['pessoa', pid, 'moedas', 'soma', T.SANGUE_PRATA], afeto(pid, 4, 0)]
        return (pid, 'para saber como foi que o rapaz morreu', op, ef, 'b', mais)
    if k == 'beira':
        pid, nome, mais = nas('lavrador', 'caído na beira do caminho, com febre')
        op = dict(b='seguir caminho'); ef = dict(b=[afeto(pid, 0, 6)])
        if (p.get('carga') or {}).get('comida', 0) >= 1: op['a'] = 'dar pão (1 de comida)'; ef['a'] = [['pessoa', eu, 'carga.comida', 'soma', -1], afeto(pid, 12, 0)]
        else: op['a'] = 'parar e ficar um pouco'; ef['a'] = [afeto(pid, 6, 0)]
        return (pid, 'ajuda, sem dizer: está pior do que você o deixou', op, ef, 'b', mais)
    if k == 'preco':
        arma = _arma_do_eu(E, eu)
        if not arma or (E['lugares'].get(onde) or {}).get('tipo') != 'estrada': return None
        pid, nome, mais = nas('ladino', 'vende o que sabe de quem já o venceu')
        li = [['mundo', 'oculto', 'indole/preco', 'poe', dict(licao=arma, ate=_hoje(E) + 56, onde=onde)]]
        op = dict(b='deixar que venda'); ef = dict(b=li)
        if prata >= T.PRECO_PRATA: op['a'] = f'pagar mais que o comprador ({T.PRECO_PRATA} de prata)'; ef['a'] = [['pessoa', eu, 'moedas', 'soma', -T.PRECO_PRATA], ['pessoa', pid, 'moedas', 'soma', T.PRECO_PRATA]]
        else: op['a'] = 'pedir que não venda (sem prata, ele vende do mesmo jeito)'; ef['a'] = [afeto(pid, 2, 0)] + li
        return (pid, f"para dizer que há quem pague para saber como você luta com {arma}", op, ef, 'b', mais)
    return None


def _quem_volta(E, eu):
    """no máximo uma volta fora da estrada a cada 28 dias, uma aberta por vez"""
    import caixa, fila, estado
    ab = _oc(E).get('indole/aberta')
    if ab:
        x = (E['mundo'].get('caixa') or {}).get(ab['xid'])
        if x and x.get('fim') is None: return
        _mole(E, 'variedade', [['mundo', 'oculto', 'indole/aberta', 'poe', None]], 'quem tinha voltado teve a resposta'); return
    rol = _oc(E).get('soltos') or []
    if estado.fora(E, eu): return                                   # ninguém bate à porta de quem está no ermo, na estrada ou lá embaixo
    if not rol or _hoje(E) - (_oc(E).get('indole/volta_dia') if _oc(E).get('indole/volta_dia') is not None else -99) < T.VOLTA_ENTRE: return
    viu = list(_oc(E).get('indole/viu') or []); quer = False
    for i, x in enumerate(rol):
        if _hoje(E) - x['dia'] < T.VOLTA_ESPERA or x.get('como') == 'descalca' and x.get('ate'): continue
        ks = ['parente'] if x.get('como') == 'morto' else [k for k, h in T.VOLTAS.items() if x.get('ind') in h['quem']] + (['mao_de_ferro'] if x.get('mao') else [])
        if (E['lugares'].get(x.get('onde')) or {}).get('tipo') != 'estrada' or _oc(E).get('indole/espera'): ks = [k for k in ks if k != 'estrada']
        if x.get('como') == 'solto' and x.get('ind') not in ('sem_nada', 'pe_leve'): ks = [k for k in ks if k != 'beira']
        ks.sort(key=lambda k: (k in viu, k))
        for k in ks:
            if k not in viu and not fila.vez(E, 'indole'): quer = quer or _pode_voltar(E, eu, k, x, i); continue
            if k == 'estrada':
                mais = [['mundo', 'oculto', 'indole/espera', 'poe', dict(n=x['n'], ind=x['ind'], onde=x['onde'], ate=_hoje(E) + T.ESPERA_DIAS)],
                        ['mundo', 'oculto', 'soltos', 'poe', [y for j, y in enumerate(rol) if j != i]], ['mundo', 'oculto', 'indole/volta_dia', 'poe', _hoje(E)]]
                if k not in viu: mais += fila.marca_ef(E, 'indole', k) + [['mundo', 'oculto', 'indole/viu', 'poe', viu + [k]]]
                mais += list(__import__('noticias').nova(E, E['gente'][eu]['lugar'], f"dizem que {x['n']} anda em {E['lugares'][x['onde']]['nome']} perguntando por {E['gente'][eu]['nome']}", peso=1, ja=mais))
                _mole(E, 'variedade', mais, 'alguém espera na estrada')
                return
            v = _volta_de(E, eu, k, x, i)
            if not v: continue
            pid, pede, op, ef, padrao, mais = v
            if len(op) < 2 or padrao not in op: _mole.n += 1; _mole.ultimo = f'a volta {k} sem duas saídas'; continue      # antes de nascer a pessoa
            mais = mais + [['mundo', 'oculto', 'soltos', 'poe', [y for j, y in enumerate(rol) if j != i]], ['mundo', 'oculto', 'indole/volta_dia', 'poe', _hoje(E)]]
            if k not in viu: mais += fila.marca_ef(E, 'indole', k) + [['mundo', 'oculto', 'indole/viu', 'poe', viu + [k]]]
            if not _mole(E, 'mestre', mais[:1], '(segredo do Mestre) alguém que andava por aí chega'): return
            try: xid = caixa.nova(E, pid, pede, _hoje(E) + 7, op, ef, padrao, motivo=T.VOLTAS[k]['nome'], mais=mais[1:])
            except SystemExit as erro:      # o dia vira do mesmo jeito: ele fica no lugar como gente dali, sai do rol, e a vez passa
                _mole.n += 1; _mole.ultimo = str(erro)[:200]; _mole(E, 'variedade', [m for m in mais[1:] if m[2] in ('soltos', 'indole/volta_dia')], '(segredo do Mestre) quem voltou ficou por ali'); return
            if xid: _mole(E, 'variedade', [['mundo', 'oculto', 'indole/aberta', 'poe', dict(xid=xid, pid=pid, k=k)]], '(segredo do Mestre) alguém voltou')
            return
    if quer and (ef := fila.espera_ef(E, 'indole')): _mole(E, 'variedade', ef, '(segredo do Mestre) alguém espera a hora de voltar')      # há quem voltar e a vez não veio: fica na espera, como as outras áreas


def _pode_voltar(E, eu, k, x, i): return k == 'estrada' or _volta_de(E, eu, k, x, i) is not None


def _mao(E):
    """noventa e um dias depois, a mão que ele fez faz um feito: 3 em 4 bom"""
    v = _oc(E).get('indole/mao')
    if not v or _hoje(E) < v['quando']: return
    import estado, noticias
    bom = estado.sorte(E, f"volta|mao|{v['pid']}").randrange(4) > 0
    texto = f"{v['n']}, com a mão nova, " + ('segurou uma porta e tirou gente de um fogo' if bom else 'foi visto com a mão nova numa garganta')
    ef = [['mundo', 'oculto', 'indole/mao', 'poe', None]]
    ef += noticias.nova(E, v['lid'], texto, peso=1, ja=ef)
    _mole(E, 'variedade', ef, texto)


def _mundo_faz(E):
    """a cada 91 dias, uma pessoa com nome solta ou prende alguém, e vira notícia (sem prata)"""
    import estado, noticias, regiao
    d = _oc(E).get('indole/mundo')
    if d is None: _mole(E, 'variedade', [['mundo', 'oculto', 'indole/mundo', 'poe', _hoje(E)]], '(segredo do Mestre) o mundo também solta e prende'); return
    if _hoje(E) - d < T.MUNDO_A_CADA: return
    g = sorted(k for k, p in E['gente'].items() if p.get('estado') == 'vivo' and not p.get('jogador') and p.get('papel') in ('capitão', 'guarda', 'taverneiro', 'nobre', 'mercador') and regiao.povoado(E, p.get('lugar')))
    ef = [['mundo', 'oculto', 'indole/mundo', 'poe', _hoje(E)]]
    if g:
        r = estado.sorte(E, 'indole|mundo'); p = E['gente'][r.choice(g)]
        ef += noticias.nova(E, p['lugar'], r.choice(T.FRASES).format(a=p['nome']), peso=1, ja=ef)
    _mole(E, 'variedade', ef, 'o mundo também solta e prende')


@G.em('viagem.encontro', 60)
def _passa(enc, E, pid, v):
    """o trato com o novo dono da estrada: o bando dele não cobra de quem o soltou"""
    c = _oc(E).get(f"cabo/{v.get('estrada')}") if isinstance(v, dict) else None
    if c and c.get('passa') and isinstance(enc, dict) and enc.get('tipo') == 'bando' and not enc.get('desafeto'): return False
    return None


def linha_mesa(E):
    """(a `cena` a junta na MESA) quem está à porta"""
    ab = _oc(E).get('indole/aberta')
    if not ab: return []
    p = E['gente'].get(ab['pid']) or {}; return [f"à porta: {p.get('nome')} (caixa {ab['xid']})"]


def so_mestre(E):
    if not G.vale(E): return []
    oc = _oc(E); L = [f"cabos: " + ', '.join(f"{k[5:]}={v.get('n') or v.get('ind')}" for k, v in sorted(oc.items()) if k.startswith('cabo/') and v and v.get('n'))]
    if oc.get('soltos'): L.append('soltos: ' + ', '.join(f"{x['n']} ({x.get('como')}, Dia {x['dia']})" for x in oc['soltos']))
    if oc.get('indole/rival'): L.append(f"o rival aprendeu: {oc['indole/rival']['licao']}")
    return L


# ==================== os comandos ====================
def _soltos(E):
    rol = [x for x in _oc(E).get('soltos') or [] if x.get('como') != 'morto']
    if not rol: return 'Ninguém que você tenha deixado vivo anda por aí que se saiba.'
    nome = lambda k: (E['lugares'].get(k) or {}).get('nome') or 'longe daqui'
    return '\n'.join(f"{x['n']}: saiu vivo no Dia {x['dia']}, {nome(x.get('onde'))}" for x in rol)


def comando(a):
    import estado
    if not a or a[0] not in ('presos', 'pergunta', 'destino', 'soltos', 'volta', 'mestre'): sys.exit(__doc__.split('\n\n')[-1].strip())
    E = estado.carrega()
    if a[0] in ('destino', 'volta'): estado.sem_luta(E)
    if not G.vale(E): sys.exit('a etapa da variedade ainda não entrou neste mundo. Nada mudou.')
    v, r = a[0], a[1:]
    if v == 'soltos': print(_soltos(E)); return
    if v == 'mestre': print('SÓ O MESTRE\n' + '\n'.join(so_mestre(E))); return
    if v == 'volta':
        ab = _oc(E).get('indole/aberta')
        if len(r) != 2 or not ab or r[0] != ab['pid']: sys.exit('uso: indole.py volta PID LETRA (quem está à porta aparece em `caixa.py ver`). Nada mudou.')
        import caixa; print(caixa.responde(E, ab['xid'], r[1])); estado.grava(E); return
    fn = _tem_fala('c_' + ('presos' if v == 'presos' else 'pergunta' if v == 'pergunta' else 'destino'))
    if not fn: sys.exit('não há vivos na sua mão agora. Nada mudou.')
    print(fn(E, r)); estado.grava(E)


if __name__ == '__main__':
    import indole
    G.na_tela(indole.comando)(sys.argv[1:])
