#!/usr/bin/env python3
"""passivas.py — MOTOR 10, A ETAPA DA VARIEDADE, área 9 (o módulo principal): as habilidades passivas. A regra: projeto/etapa_variedade/regras/09_passivas.md.
Os dez combinados que rendem estão em passivas_renda.py, que este módulo importa e chama (um dono por ponto de gancho).
Uso: passivas.py ver [PID] · repara PID · aprende K [de=PID] · copia K · larga K · pendura ITEM · mete OBRA · travesseiro BEM|ITEM · troca ITEM BEM · fia BEM N
     senta · julga LUGAR a|b · volto · boca · corpo ESSÊNCIA · perde CHAVE · aceita K · e os dos combinados (puxa zela acaba vira ensina deixa assunto achado mexe)"""
import copy, math, sys

import estado, ganchos as G, tabelas_passivas as TP
try: import passivas_renda as PR
except ImportError: PR = None


def _a(p, t): return __import__('alma')._g(p, t)      # o molde diz "ele": de uma mulher, "ela"


def _pr(nome, *a, vazio=None):
    f = getattr(PR, nome, None)
    return f(*a) if f else vazio


def _hoje(E): return E['relogio']['dia']
def _g(nome): return __import__(nome)
def _vivo(E, k): p = E['gente'].get(k) if isinstance(k, str) else None; return isinstance(p, dict) and p.get('estado') == 'vivo'
def _nome(E, k): return E['gente'][k]['nome']


# ================= o registro =================
def pas(p):
    m = copy.deepcopy(((p or {}).get('marca') or {}).get('passivas') or {})
    for k in ('regra', 'vida', 'visto', 'perdeu', 'largou', 'saindo', 'feito'): m.setdefault(k, {})
    m.setdefault('aberta', []); return m


def renda(p): return copy.deepcopy(((p or {}).get('marca') or {}).get('renda') or {})
def poe_pas(pid, m): return ['pessoa', pid, 'marca.passivas', 'poe', m]
def poe_renda(pid, m): return ['pessoa', pid, 'marca.renda', 'poe', m]
def oc(E): return (E.get('mundo') or {}).get('oculto') or {}
def poe(k, v): return ['mundo', 'oculto', k, 'poe', v]
def _da_peca(E, iid): return oc(E).get(f'peca/{iid}') or {}      # o gravador guarda `peca/IID.campo` como o campo dentro de `peca/IID`
def muda(E, iid): return _da_peca(E, iid).get('muda') is True      # (o número de dia que outra área guarda no mesmo campo é outra coisa)
def partida(E, iid): return bool(_da_peca(E, iid).get('partida'))


def atual(E, ja, pid):
    """o marca.passivas como vai ficar depois do evento que está sendo montado (dois efeitos no mesmo campo: o segundo apagaria o primeiro)"""
    for e in reversed(ja or []):
        if len(e) == 5 and e[0] == 'pessoa' and e[1] == pid and e[2] == 'marca.passivas' and e[3] == 'poe': return pas(dict(marca=dict(passivas=e[4])))
    return pas(E['gente'][pid])


def ap(E, tipo, ef, texto, quem=(), onde=None):
    if not ef: return None
    q = [k for k in dict.fromkeys(quem) if _vivo(E, k)]
    if onde is None and q: onde = estado.onde(E, q[0])
    return estado.aplica(E, tipo, ef, onde=onde if onde in E['lugares'] else None, quem=q, texto=texto)


def ap_s(E, tipo, ef, texto, quem=(), onde=None):
    try: return ap(E, tipo, ef, texto, quem, onde)
    except SystemExit: return None


def _nota(E, txt): E['turno'].setdefault('notas', []).append(txt)


def farpa_ou(E, pid, k, peso, o_que, ja=()):
    eu = estado.eu(E)
    if not _vivo(E, k) or k == pid: return []
    try:
        import lacos_var
        if G.vale(E) and pid == eu: return lacos_var.farpa_ef(E, pid, o_que.replace(' ', '_')[:24], -peso, k, ja=ja) or _g('gente').lembra(E, k, pid, o_que, -peso)
    except (ImportError, AttributeError): pass
    return _g('gente').lembra(E, k, pid, o_que, -peso)


# ================= ler: tem, do_corpo, da_gente =================
def _oposta_vestida(E, p, K):
    """a essência oposta à da regra está numa peça em uso e acordada"""
    pid = p.get('id') or next((k for k, v in E['gente'].items() if v is p), None)
    if not pid: return False
    import tabelas_essencias as TE, essencias as ES
    op = TE.OPOSTA.get(TP.ESSENCIA.get(K))
    if not op: return False
    eq = estado.pecas(E, pid); pecas = [x for x in (eq['arma'], eq['arma2'], eq['escudo'], eq['foco'], eq['pescoco'], *eq['veste']) if x]
    return any(ES.da_peca(x) and op in _essencias_de(ES.da_peca(x)) for x in pecas)


def _essencias_de(v):
    """o que essencias.da_peca devolve, lido com tolerância: nomes de essência que aparecem nele"""
    import tabelas_essencias as TE
    if isinstance(v, str): return {v} if v in TE.E else set()
    if isinstance(v, dict): return {x for k, y in v.items() for x in _essencias_de(k) | _essencias_de(y)}
    if isinstance(v, (list, tuple, set)): return {x for y in v for x in _essencias_de(y)}
    return set()


def tem(E, p, K):
    """None | True (de regra, combinado) | 1..3 (da vida: o grau que não dorme)"""
    if not isinstance(p, dict) or (E is not None and not G.vale(E)): return None
    m = (p.get('marca') or {}).get('passivas') or {}
    if E is not None and estado.sem_nome(p): return None
    if K in TP.VIDA:
        v = (m.get('vida') or {}).get(K) or {}; n = (v.get('g') or 0) - (v.get('z') or 0); return n if n > 0 else None
    if K in TP.REGRA:
        has = (m.get('regra') or {}).get(K) or (E is not None and K in da_gente(E, p))
        if not has or (E is not None and (_oposta_vestida(E, p, K) or _calada(E, m, K))): return None
        return True
    return True if isinstance(((p.get('marca') or {}).get('renda') or {}).get(K), dict) else None


CALOU = dict(deixa_um='você tirou o último', erro_guardado='a segunda também saiu torta')
def _calada(E, m, K):
    """a regra que se calou por um prazo (o último pedaço tirado, o segundo erro): dorme até o Dia sem_ate"""
    return (((m.get('regra') or {}).get(K) or {}).get('sem_ate') or 0) > _hoje(E)


def da_gente(E, p):
    """as que a gente do mundo tem pelo que é (desenho 9), sem gravar nada: {K: grau ou True}"""
    if not isinstance(p, dict) or p.get('jogador') or not G.vale(E): return {}
    out = {}; m = p.get('maestria') or {}; papel = p.get('papel'); n = p.get('nivel') or 1; idade = p.get('idade') or 0
    if papel == 'ferreiro' and (m.get('forja') or 0) >= 4: out['mao_brasa'] = 1 if (m.get('forja') or 0) < 6 else 2
    if papel == 'mineiro' and n >= 6: out['olho_fundo'] = 1
    if papel == 'guarda' and n >= 12: out['um_por_vez'] = True
    if papel == 'caçador' and n >= 10: out['cheiro_deles'] = 1
    if papel in ('capitão', 'aventureiro') and n >= 20: out['mao_matou'] = 1 if n < 40 else 2
    if papel == 'ancião' and idade >= 60: out['palavra_vale'] = 2
    return out


def do_corpo(p):
    """(essencias.no_corpo, vestes) a passiva da vida no grau 3 é uma voz do corpo: (essência, 2) ou None"""
    m = (p or {}).get('marca') or {}; m = m.get('passivas') or {}; V = m.get('vida') or {}
    prontas = [K for K, v in V.items() if K in TP.VIDA and (v.get('g') or 0) - (v.get('z') or 0) >= 3]
    if not prontas: return None
    K = next((k for k in prontas if TP.VIDA[k]['essencia'] == m.get('corpo')), None) or min(prontas, key=lambda k: (V[k].get('d3') or 0, k))
    return TP.VIDA[K]['essencia'], 2


def combinado_de(E, pid): return _pr('combinado_de', E, pid, vazio={})


# ================= portas, ofertas, livre =================
def fechada(p, k):
    """None, ou por que este combinado/regra está fechado para esta pessoa (em palavras do jogador)"""
    marca = (p or {}).get('marca') or {}; m = marca.get('passivas') or {}; r = marca.get('renda') or {}; tenho = set((m.get('regra') or {})) | {x for x in TP.RENDE_K if isinstance(r.get(x), dict)}
    for porta, (perg, a, b) in TP.PORTAS.items():
        if k in (a, b):
            o = b if k == a else a
            if o in tenho: return f'“{perg}”: você já respondeu ({TP.NOMES[o]})'
    if k in ((r.get('virou') or {}) if isinstance(r.get('virou'), dict) else {}): return 'você já virou essa porta: não se volta a ela'
    donos = {}
    for d, cortadas in TP.FECHA.items():
        for c in cortadas: donos.setdefault(c.split('@')[0], []).append(d)
    jura = _g('dons').jura(p)
    for d in donos.get(k, []):
        base, _, gr = d.partition('@')
        if d.startswith('ramo:'):
            m_ = marca.get('ramo') or {}      # (variedade)
            if d[5:] in (m_.get('lado'), m_.get('par2')) and m_.get('fundo') != 'solto' and p.get('classe'): return 'o caminho que você escolheu fecha essa porta'
        elif base == jura: return 'a sua jura fecha essa porta'
        elif base in tenho: return f'{TP.NOMES.get(base, "o que você já sabe")} fecha essa porta'
        elif base in TP.VIDA:
            v = (m.get('vida') or {}).get(base) or {}
            if (v.get('g') or 0) >= int(gr or 1): return f'{TP.NOMES[base]} fecha essa porta'
    for d, cortadas in TP.FECHA.items():      # o outro sentido: quem tem k não aprende d
        if k == d.split('@')[0]:
            for c in cortadas:
                if c.split('@')[0] in tenho and '@' not in c: return f'{TP.NOMES[c]} fecha essa porta'
    return None


def livre(E, eu):
    p = E['gente'][eu]; m = p.get('marca') or {}
    return not estado.luta_aberta(E) and not any(m.get(k) for k in ('viagem', 'caca', 'masmorra'))      # marca.duelo é o calendário dos desafios, e nunca sai: o duelo aberto é luta aberta


def oferta(E, K, de, texto, custa, fecha):
    """uma pessoa (ou a caixa) oferece um combinado: a vez é a comum, 14 dias, 28 entre duas; a letra só anota"""
    eu = estado.eu(E); hoje = _hoje(E); fila = _g('fila')
    if not eu or fechada(E['gente'][eu], K): return False
    R = dict(oc(E).get('passivas/ordem') or {})
    if hoje - R.get('ultima', -99) < 28 or hoje - R.get(K, -999) < 91: return False
    if not fila.vez(E, 'passivas'):
        e = fila.espera_ef(E, 'passivas'); e and ap_s(E, 'habilidade', e, '(segredo do Mestre) um trato espera a vez'); return False
    import caixa
    cabeca = f"{TP.NOMES[K]}: {texto} · custa: {custa}" + (f" · fecha: {fecha}" if fecha else '')
    ok = caixa.nova(E, de if _vivo(E, de) else eu, cabeca, 14, {'a': 'aceito', 'b': 'não'}, {'a': [poe(f'passivas/letra/{K}', dict(letra='a', dia=hoje, de=de))], 'b': []}, 'b', 'um trato', tipo='caixa')
    if not ok: return False
    R.update(ultima=hoje); R[K] = hoje
    ap_s(E, 'habilidade', [poe('passivas/ordem', R)] + fila.marca_ef(E, 'passivas', K), '(segredo do Mestre) um trato foi oferecido')
    return True


def verdade(E, lid, r=None):
    """uma frase verdadeira e conferível sobre os arredores de um lugar (nunca de segredo)"""
    import regiao
    r = r or estado.sorte(E, f'passivas|verdade|{lid}')
    L = []
    for est, outro in regiao.estradas(E, lid):
        l = E['lugares'][est]
        if l.get('bando'): L.append(f"há quem cobre pedágio na estrada para {E['lugares'][outro]['nome']}")
        else: L.append(f"a estrada para {E['lugares'][outro]['nome']} está sem quem cobre pedágio")
        gente = sum(1 for p in E['gente'].values() if p.get('estado') == 'vivo' and p.get('lugar') == outro)
        if gente: L.append(f"em {E['lugares'][outro]['nome']} mora{'m' if gente > 1 else ''} {gente} de nome conhecido lá")
    l = E['lugares'][lid]
    if (l.get('estoque') or {}).get('comida'): L.append(f"há comida guardada {estado.em(E, lid)}")
    return r.choice(sorted(L)) if L else f"{estado.em(E, lid)}, nada de novo"


def conta_prazo(E, pid, ok, ja=()):
    """a palavra: prazo cumprido conta; prazo vencido desce um grau inteiro"""
    if not G.vale(E) or not _vivo(E, pid): return []
    m = atual(E, ja, pid); d = _hoje(E)
    if ok:
        if not conta_dia(m, 'palavra_vale', d): return []
    else:
        v = m['vida'].get('palavra_vale')
        if not v: return []
        v['g'] = max(0, v.get('g', 0) - 1); v['n'] = TP.VIDA['palavra_vale']['passos'][v['g'] - 1] if v['g'] else 0; v['z'] = 0
    return [poe_pas(pid, m)]


# ================= contar, subir, secar =================
def conta_dia(m, K, dia, alvo=None):
    v = m['vida'].setdefault(K, dict(n=0, g=0, u=None, z=0))
    if v.get('u') == dia: return False
    v['u'] = dia; v['n'] += 1
    if v.get('z'): v['acorda'] = v.get('acorda', 0) + 1
    if alvo is not None: v['alvo'] = alvo
    return True


FRASE_SINAL = dict(mao_brasa='as mãos já não recuam do calor como antes', ferro_so='o martelo acha sozinho o caminho dessa peça', palavra_vale='já há quem não peça sinal a você', cicatriz='uma cicatriz coça antes da chuva', mao_matou='a sua mão parou de tremer depois', mao_poupa='a sua mão parou no alto, sozinha', sono_chao='o chão da estrada já não dói', olho_fundo='você enxerga no escuro um pouco antes dos outros',
                   sangue_amargo='o enjoo passou mais depressa do que devia', cheiro_deles='os cachorros olharam para você e se deitaram', voto_velho='o seu voto já não pesa como promessa: pesa como osso')


def sobe(E, eu, pid):
    """a subida, a seca e o acordar de uma pessoa (um evento). Devolve as frases"""
    p = E['gente'][pid]; m = pas(p); d = _hoje(E); L = []; mudou = False
    for K, v in m['vida'].items():
        if K not in TP.VIDA: continue
        T = TP.VIDA[K]; g = v.get('g', 0); z = v.get('z', 0)
        if T['seca'] and g and v.get('u') is not None:
            nz = min(g, 2, max(0, (d - v['u']) // T['seca']))
            if nz > z: v['z'] = nz; v['acorda'] = 0; mudou = True; L.append(f"{TP.NOMES[K]} está dormindo: faz tempo que você não vive disso")
            elif z and (v.get('acorda', 0) >= 3): v['z'] = 0; v['acorda'] = 0; mudou = True; L.append(f"{TP.NOMES[K]} acordou")
        if g == 0 and not v.get('sinal') and v.get('n', 0) >= math.ceil(T['passos'][0] * 2 / 3): v['sinal'] = d; mudou = True; L.append(f"alguma coisa está mudando em você: {FRASE_SINAL[K]}")
    prontas = [(v['n'] / TP.VIDA[K]['passos'][v.get('g', 0)], K) for K, v in m['vida'].items() if K in TP.VIDA and v.get('g', 0) < 3 and v.get('n', 0) >= TP.VIDA[K]['passos'][v.get('g', 0)]]
    if prontas and d - m.get('subiu', -99) >= 7:
        K = max(prontas)[1]; v = m['vida'][K]; g = v.get('g', 0); vai = True; extra = []
        if g == 0 and pid == eu:
            fila = _g('fila'); v.setdefault('pronta', d)
            if fila.vez(E, 'passivas') or d - v['pronta'] >= 28: extra = fila.marca_ef(E, 'passivas', K)
            else: vai = False; extra = fila.espera_ef(E, 'passivas'); mudou = True
        if vai:
            v['g'] = g + 1; m['subiu'] = d; v['z'] = 0; mudou = True
            if v['g'] == 3: v['d3'] = d
            T = TP.VIDA[K]; L.append(f"{TP.NOMES[K].upper()} (grau {v['g']}): {T['g'][v['g'] - 1]}. O que custa: {T['custa'][v['g'] - 1]}")
            extra = extra + (_g('caderno').aprende(E, pid, f'hab/{K}', f"{TP.NOMES[K]} (grau {v['g']}): {T['g'][v['g'] - 1]}; custa: {T['custa'][v['g'] - 1]}") if pid == eu else [])
    else: extra = []
    if mudou or extra: ap_s(E, 'habilidade', [poe_pas(pid, m)] + extra, f"{p['nome']}: o corpo aprende", quem=[pid])
    return L


def _passado(E, eu, pid):
    """uma vez: o que o save já prova, até um dia antes do primeiro passo"""
    p = E['gente'][pid]; m = pas(p)
    if m.get('passado'): return
    d = _hoje(E); m['passado'] = d
    mz = p.get('maestria') or {}
    prova = dict(mao_brasa=((p.get('treino') or {}).get('forja') or 0), cicatriz=len(p.get('feridas') or []), olho_fundo=len(((p.get('marca') or {}).get('descidas') or [])))
    if mz.get('forja'): prova['mao_brasa'] = max(prova['mao_brasa'] if isinstance(prova['mao_brasa'], int) else 0, mz['forja'] * 4)
    for K, n in prova.items():
        if isinstance(n, int) and n > 0:
            v = m['vida'].setdefault(K, dict(n=0, g=0, u=None, z=0)); v['n'] = max(v['n'], min(n, TP.VIDA[K]['passos'][0] - 1))
    ap_s(E, 'habilidade', [poe_pas(pid, m)], f"{p['nome']}: o que os dias já fizeram", quem=[pid])


def _dos_meus(E):
    eu = estado.eu(E)
    if not eu: return eu, []
    out = [eu] + [k for k, v in E['gente'].items() if v.get('estado') == 'vivo' and v.get('grupo') and v.get('grupo') == E['gente'][eu].get('grupo') and k != eu]
    return eu, [k for k in out if _vivo(E, k)]


# ================= o dia no corpo =================
@G.em('bloco', 80)
def _bloco(E, pid, esforco, dorme):
    if not G.vale(E) or not _vivo(E, pid): return []
    p = E['gente'][pid]; efs = list(_pr('bloco', E, pid, esforco, dorme, vazio=[]) or [])
    if not ((p.get('marca') or {}).get('passivas') or p.get('jogador')): return efs
    m = atual(E, efs, pid); d = _hoje(E); antes = copy.deepcopy(m); lid = estado.onde(E, pid); l = E['lugares'].get(lid) or {}
    o = next((o for _, o in _obras_de(E, pid)), None)
    if esforco == 'pesado' and (o or {}).get('oficio') == 'forja': conta_dia(m, 'mao_brasa', d)
    elif (dorme or esforco == 'descanso') and _pr('fogo_conta', E, pid, vazio=False): conta_dia(m, 'mao_brasa', d)
    if l.get('tipo') in ('masmorra', 'mina', 'gruta', 'sala') or (p.get('marca') or {}).get('masmorra'): conta_dia(m, 'olho_fundo', d)
    if dorme == 'chao': conta_dia(m, 'sono_chao', d)
    for x in ((p.get('marca') or {}).get('encomendas') or {}).get('L') or [] if p.get('jogador') else []:      # a encomenda só se entrega no prazo: a entregue é palavra cumprida, uma vez
        if x.get('fase') == 'entregue' and x.get('id') != m.get('entregou') and conta_dia(m, 'palavra_vale', d): m['entregou'] = x.get('id')
    if dorme:
        v = m['vida'].get('sono_chao')
        if v is not None:
            t = v.get('teto') or [None, 0, None]
            if t[2] != d: v['teto'] = [lid, t[1] + 1 if t[0] == lid else 1, d]
    if (p.get('marca') or {}).get('passivas', {}).get('voto_dias') is not None or p.get('jogador'):
        if _g('classe').ficha_de and _voto_aceso(p): conta_dia(m, 'voto_velho', d)
    dz = (p.get('marca') or {}).get('doses')      # a marca guarda o dia em que se bebeu: é esse o dia que conta, uma vez
    if isinstance(dz, dict) and (dz.get('n') or 0) >= 2 and (dz.get('dia') or 0) > ((m['vida'].get('sangue_amargo') or {}).get('u') or -1): conta_dia(m, 'sangue_amargo', dz['dia'])
    g = tem(E, p, 'sono_chao')
    if g and dorme: efs += _sono_de_estrada(E, p, pid, m, g, dorme, d)
    if dorme and (tem(E, p, 'cicatriz') or 0) >= 2 and m['vida']['cicatriz'].get('molhou') != d and _tempo_ruim(E, lid, ('chuva', 'neve', 'tempestade')):
        m['vida']['cicatriz']['molhou'] = d; efs.append(['pessoa', pid, 'cansaco', 'soma', 1])
    if tem(E, p, 'suor_reza') and p.get('mana') is not None:
        r = m['regra'].setdefault('suor_reza', {}); mx = estado.mana_max(p); hj = r.get('hoje') or [d, 0]; hj = hj if hj[0] == d else [d, 0]
        if esforco == 'pesado' and (o or {}).get('oficio') == 'forja' and hj[1] < 6:
            n = min(2, 6 - hj[1], max(0, mx - p['mana']))
            if n > 0: efs.append(['pessoa', pid, 'mana', 'soma', n]); r['hoje'] = [d, hj[1] + n]
        elif dorme or esforco == 'descanso':
            import magia_mundo
            q = magia_mundo._volta(p, mx, p['mana'], esforco, dorme, l.get('tipo'))
            if q > 0: efs.append(['pessoa', pid, 'mana', 'soma', -(q - q // 2)])
    if m != antes: efs.append(poe_pas(pid, m))
    return efs


def _sono_de_estrada(E, p, pid, m, g, dorme, d):
    """o chão vale a cama (o que corpo.bloco deu no chão, completado até o da cama); a cama tira 1 de sono a menos; no grau 3, o primeiro bloco dormido do dia vale por dois"""
    M = estado.M; ef = []
    if dorme == 'chao':
        sab = 0
        if estado.doze(E):
            import atributos, tabelas_atributos as TA
            sab = TA.sono(atributos.le(E, p, 'Sabedoria'))
        for c, falta in (('sono', M.SONO_CAMA - M.SONO_CHAO), ('cansaco', M.CANSACO_CAMA - (M.SONO_CHAO - sab))):
            if falta < 0: ef.append(['pessoa', pid, c, 'soma', falta])
    else: ef.append(['pessoa', pid, 'sono', 'soma', 1])
    v = m['vida'].get('sono_chao') or {}
    if g >= 3 and v.get('dobro') != d and (p['corpo']['sono'] or p['corpo']['cansaco']):
        v['dobro'] = d; ef += [['pessoa', pid, 'sono', 'soma', M.SONO_CAMA], ['pessoa', pid, 'cansaco', 'soma', M.CANSACO_CAMA]]
    return ef


def _voto_aceso(p):
    return any(isinstance(p.get(k), dict) and p[k].get('voto') and not p[k].get('apagada') for k in ('classe', 'classe2')) or bool(_g('dons').jura(p))


# ================= a ficha =================
def _bicho(f): return f.get('especie') or f.get('bicho') or None      # na ficha da luta a espécie do bicho está em `bicho`
def _de_gente(f): return not _bicho(f) and 'sem vida' not in (f.get('tracos') or [])

def _causa(a, w):
    esp = _bicho(a) or a.get('povo')
    return f"bicho:{esp}" if esp else f"golpe:{(w or {}).get('golpe', 'corte')}"


@G.em('ficha.gente', 80)
def _ficha(E, p, F):
    if not G.vale(E): return
    pid = F.get('id'); m = pas(p); tudo = {}
    for K in list(TP.REGRA) + list(TP.VIDA):
        v = tem(E, p, K)
        if v: tudo[K] = v
    for K, v in da_gente(E, p).items():
        if K in TP.VIDA: tudo.setdefault(K, v)
    pe = m['perdeu']; X = {}
    eq = F.get('equip') or {}
    pecas = [x for x in [eq.get('arma'), eq.get('arma2'), eq.get('escudo'), eq.get('foco'), eq.get('amuleto'), *(eq.get('armaduras') or [])] if x]
    for x in pecas:      # de quem quer que a leve: a peça que emudeceu, e a que o Ferro não Mata o Pai fez
        if x.get('id') and muda(E, x['id']): x['efeitos'] = []; x.pop('encantos', None)
        f = x.get('feito_por')
        if f and f in E['gente'] and tem(E, E['gente'][f], 'ferro_pai'): x['pai'] = f
    if p.get('jogador') or (p.get('marca') or {}).get('passivas'): X['conta'] = 1      # a luta guarda o que fez cada ferida, também de quem ainda não tem passiva nenhuma: é assim que a primeira nasce
    if tudo: F['pas'] = tudo
    if pe.get('dedos'): eq['arma2'] = None
    if tudo.get('ferro_primeiro'):
        X['ferro'] = [x['id'] for x in pecas if x.get('tipo') in ('armadura', 'escudo') and x.get('id') and (x.get('cat') or 0) >= 1 and (x.get('feito_por') == pid or (x.get('sob_medida') or {}).get('dono') == pid)]
    if tudo.get('cicatriz'): X['causas'] = [list(a) for a in (m['vida'].get('cicatriz') or {}).get('alvo') or []][-tudo['cicatriz']:]
    if tudo.get('barganha_chao'): X['perdas'] = _perdas_possiveis(E, pid, m) if E['relogio']['dia'] - m.get('barganhou', -999) >= 364 else []
    if tudo.get('voto_velho'): X['voto'] = 1
    if tudo.get('cheiro_deles') and (m['vida'].get('cheiro_deles') or {}).get('alvo'): X['especie'] = m['vida']['cheiro_deles']['alvo']
    if pe.get('olho'): X['olho'] = 1
    if tudo.get('olho_fundo') and E['relogio']['bloco'] in (2, 3, 4) and (E['lugares'].get(estado.onde(E, pid)) or {}).get('tipo') not in ('masmorra', 'mina', 'gruta', 'sala'): X['claro'] = 1
    if pe.get('voz'): X['voz'] = 1
    if X: F['pas_x'] = X


def _perdas_possiveis(E, pid, m):
    p = E['gente'][pid]; out = []
    for k in TP.PERDAS:
        if k in m['perdeu']: continue
        if k == 'anos':
            n = _anos(p)
            if not n or (p.get('idade') or 0) + n > _vida_max(p): continue
        if k == 'peca' and not _melhor_peca(E, pid): continue
        if k == 'nome' and not _querido(E, pid): continue
        out.append(k)
    r = estado.sorte_fixa(E, f"passivas|barganha|{pid}|{len(m['perdeu'])}")      # três SORTEADAS: quem chama leva as três primeiras
    return r.sample(out, len(out))


def _vida_max(p): return (estado._povo_reg(p).get('vida') or (0, 0, 90))[2]
def _anos(p):
    if not isinstance(p.get('idade'), int): return 0
    import tabelas_magia_mundo as W; return W.anos_grau5(_vida_max(p))


def _melhor_peca(E, pid):
    eq = estado.pecas(E, pid); L = [x for x in (eq['arma'], eq['arma2'], eq['escudo'], eq['foco'], eq['pescoco'], *eq['veste']) if x and x.get('id') and x.get('cat')]
    return max(L, key=lambda x: (x['cat'], x['id']))['id'] if L else None


def _querido(E, pid):
    import gente
    best = None
    for k, q in E['gente'].items():
        if k != pid and q.get('estado') == 'vivo':
            o = gente.opiniao(E, k, pid)[0]
            if o > 0 and (best is None or (o, k) > best): best = (o, k)
    return best[1] if best else None


# ================= a luta =================
FOTO = ('chao', 'preso', 'sem_arma', 'atordoado', 'turno_cabeca', 'fol')
def _L(): import luta; return luta
def _on(S, f): return bool(S.get('var') and f.get('pas'))


def _especie_dele(f, bicho): return (f.get('pas_x') or {}).get('especie') in (None, _bicho(bicho))


@G.em('luta.abre', 50)
def _abre(S):
    if not S.get('var'): return
    L = _L()
    for f in [x for x in S['L'] if x.get('pas')]:
        P = f['pas']
        if P.get('mao_matou'): f.setdefault('testou', []).extend(x for x in ('lider_caiu', 'metade_caiu') if x not in f.get('testou', []))
        if P.get('cheiro_deles', 0) >= 2:
            for b in L.inimigos(S, f):
                if _bicho(b) and _especie_dele(f, b): L._moral(S, b, 'medo')
        if P.get('mao_poupa', 0) >= 3:
            gente = [b for b in L.inimigos(S, f) if _de_gente(b) and b is not L.lider(S, b['lado'])]
            if len(gente) >= 2 and not gente[-1].get('controla'): gente[-1]['estado'] = 'fugiu'; L.diz(S, f"{gente[-1]['nome']} reconhece {f['nome']} e vai embora antes do primeiro golpe.")


@G.em('luta.turno', 12)
def _turno(S, f):
    if not S.get('var'): return
    f.pop('pas_golpe', None)
    if not f.get('pas') and not f.get('pas_x'): return
    f['pas_x0'] = f.get('pas_x1'); f['pas_x1'] = f['x']; X = f.get('pas_x') or {}
    if X.get('olho') and S.get('r') == 1: f['reac'] = max(0, f.get('reac', 1) - 1)
    P = f.get('pas') or {}
    if P.get('voto_velho') and f.get('tradicao') == 'fé':      # o voto velho: o feitiço da fé sai sem palavra (as três mudezes: a da lâmina do silêncio, a do estado, a da mordaça)
        f['calado'] = -1; f['calado_no'] = False; re_ = _g('reacoes')
        if re_.esta(S, f, 'calado'): re_.tira(S, f, 'calado')
    if X.get('voz'):      # a voz perdida: o brado chega à metade das casas
        import tabelas_habilidades as H
        L = _L()
        for e in L.inimigos(S, f):
            if f"brado:{f['nome']}" in (e.get('medo_fontes') or {}) and L.dist(f, e) > H.BRADO_CASAS // 2: e['medo_fontes'].pop(f"brado:{f['nome']}")
    v = f.get('veneno')
    if not v: f.pop('pas_ven', None)
    else:
        f['pas_envenenou'] = 1
        if P.get('sangue_amargo'):      # cada veneno que entra, uma vez: o que restava no turno passado só desce; se subiu, é outro
            if f.get('pas_ven') is None or v[1] > f['pas_ven']: v[1] = 1 if P['sangue_amargo'] >= 3 else max(1, v[1] // 2)
            f['pas_ven'] = v[1]


def _dom(e, K):
    """o teto somado por pessoa (desenho 2.5): numa luta só UM dos dons de aguentar age, o primeiro que a cena pedir. Chamar só quando este ia agir"""
    return e.setdefault('pas_dom', K) == K


def _menor_primeiro(e, chave):
    u = e.setdefault('pas_usou', [])
    if chave in u: return False
    u.append(chave); return True


@G.em('luta.dano', 90)
def _dano(dano, S, a, e, w):
    if not S.get('var') or not (e.get('pas') or a.get('pas') or e.get('pas_x') or a.get('pas_x')): return None
    P = e.get('pas') or {}; L = _L(); it = (S.get('itens') or {}).get((w or {}).get('item')) or {}; fogo = (w or {}).get('golpe') == 'sopro' and str(a.get('bicho') or '').startswith('dragão')
    e['pas_golpe'] = dict(por=a['nome'], por_id=a.get('id'), pai=it.get('pai'), filho=bool(e.get('id')) and it.get('feito_por') == e.get('id'), r=S['r'], ja=e['estado'] == 'caido', causa=_causa(a, w), n=len(e['feridas']))
    e['pas_fogo'] = fogo      # o sopro do dragão é fogo, e passa por aqui; o golpe que veio depois de um fogo não é
    if P.get('dor_depois') or P.get('cicatriz') == 3: e['pas_foto'] = dict({k: e.get(k) for k in FOTO}, n=len(e['feridas']), sangra=copy.deepcopy(e.get('sangra')))
    v = 1.0; um = False
    if P.get('um_por_vez') and not (w or {}).get('distancia') and not L._no_ar(S, a) and a.get('ocupa', 1) < 2:
        r = e.get('pas_perto'); r = r if r and r[0] == S['r'] else [S['r'], []]
        if a['nome'] not in r[1]: r[1].append(a['nome'])
        e['pas_perto'] = r
        if len(r[1]) >= TP.UM_POR_VEZ[0] and e.get('pas_x1') in (None, e['x']) and e.get('pas_x0') in (None, e['x']) and _dom(e, 'um_por_vez'): v = min(v, TP.UM_POR_VEZ[1]); um = True
    causa = e['pas_golpe']['causa']
    if P.get('cicatriz') and any(c[0] == causa for c in (e.get('pas_x') or {}).get('causas') or []) and _dom(e, 'cicatriz') and _menor_primeiro(e, 'primeiro'): v = min(v, TP.PRIMEIRO); um = False
    if P.get('voto_velho', 0) >= 2 and (w or {}).get('golpe') in ('corte', 'ponta') and _dom(e, 'voto_velho') and _menor_primeiro(e, 'primeiro'): v = min(v, TP.PRIMEIRO); um = False
    if fogo and P.get('mao_brasa') and _dom(e, 'mao_brasa') and (P['mao_brasa'] >= 3 or _menor_primeiro(e, 'brasa')): v = min(v, .5); um = False
    if v >= 1: return None
    n = dano - math.ceil(dano * v); e['pas_corte'] = n if um and n > 0 else 0
    return dano - n


@G.em('luta.golpeou', 48)
def _golpeou(S, a, e, w, dano, parte):
    if not S.get('var'): return
    L = _L(); corte = e.pop('pas_corte', 0)
    if corte:
        q = next((x for x in L.de_pe(S, e['lado']) if x is not e and L.dist(x, e) <= 1), None)
        if q:
            q['pv'] -= corte; L.diz(S, f"O que não coube em {e['nome']} sobra para {q['nome']}: {corte}.")
            if q['pv'] <= 0: L._cai(S, q, 0)
    if (e.get('pas') or {}).get('sangue_amargo', 0) >= 2 and _bicho(a) and not a.get('veneno') and _menor_primeiro(e, 'fel:' + a['nome']): a['veneno'] = [2, 2]; L.diz(S, f"{a['nome']} provou o sangue de {e['nome']} e está envenenado.")
    if e.get('veneno') and e.get('pas_x'): e['pas_envenenou'] = 1
    _depois_do_golpe(S, e)


def _depois_do_golpe(S, e):
    """o que o golpe deixou: cada ferida nova que ficou (também a que a Dor segura) guarda a causa dela, para a cicatriz; e a peça da própria mão que o feriu, para o Ferro não Mata o Pai"""
    g = e.pop('pas_golpe', None); novas = [list(x) for x in e['feridas'][g['n']:]] if g else []
    if _segura(S, e, g): novas = []
    if not g: return
    if novas: e.setdefault('pas_feridas', []).extend([x[0], bool(x[1]), g['causa']] for x in novas)
    if g['filho'] and not g['ja'] and (novas or e['estado'] != 'pe'): e['pas_filho'] = 1


def _segura(S, e, g):
    """a Dor que Vem Depois e a casca da Cicatriz. True: a ferida nova não abriu, nem abre depois"""
    foto = e.pop('pas_foto', None); P = e.get('pas') or {}; L = _L()
    if not foto or len(e['feridas']) <= foto['n']: return False
    novas = e['feridas'][foto['n']:]
    if P.get('dor_depois') and len(e.get('pas_dor') or []) < TP.DOR_FERIDAS and not any(x[1] for x in novas) and _dom(e, 'dor_depois'):      # a grave pesa na hora
        if e['estado'] != 'pe':
            e['feridas'] = e['feridas'][:foto['n']] + [[x[0], True] for x in novas + (e.pop('pas_dor', None) or [])]; return False
        sobra = novas[TP.DOR_FERIDAS - len(e.get('pas_dor') or []):]
        e.setdefault('pas_dor', []).extend([list(x) for x in novas if x not in sobra]); e['feridas'][foto['n']:] = sobra
        if sobra: return False
        for k in ('chao', 'preso', 'sem_arma', 'atordoado', 'turno_cabeca'):
            if not foto.get(k) and e.get(k): e[k] = foto.get(k)
        if foto.get('fol') is not None and e.get('fol', 0) < foto['fol']: e['fol'] = foto['fol']
        L.diz(S, f"{e['nome']} apanha e não sente. Ainda não.")
    elif P.get('cicatriz') == 3 and len(novas) == 1 and not novas[0][1] and g and foto['n']:
        partes = {c[1] for c in (e.get('pas_x') or {}).get('causas') or []}
        if novas[0][0] in partes and _dom(e, 'cicatriz') and _menor_primeiro(e, 'casca:' + novas[0][0]):
            del e['feridas'][foto['n']:]; e['sangra'] = foto['sangra']; L.diz(S, f"A carne velha de {e['nome']} não abre de novo."); return True
    return False


@G.em('luta.feitico', 70)
def _feitico(dano, S, a, e, k, elemento):
    if not S.get('var') or not (e.get('pas') or a.get('pas')): return None
    P = e.get('pas') or {}; fogo = str(elemento or '') == 'fogo'
    e['pas_fogo'] = bool(fogo)
    if P.get('dor_depois'): e['pas_foto'] = dict({x: e.get(x) for x in FOTO}, n=len(e['feridas']), sangra=copy.deepcopy(e.get('sangra')))
    g = P.get('mao_brasa', 0)
    if fogo and g and _dom(e, 'mao_brasa') and (g >= 3 or _menor_primeiro(e, 'brasa')): return dano - dano // 2
    if g and str(elemento or '') == 'gelo': return dano + dano // 4      # o que custa: gelo morde mais
    return None


@G.em('luta.feiticou', 48)
def _feiticou(S, a, e, *resto):
    if S.get('var') and isinstance(e, dict) and e.get('pas_foto'): _depois_do_golpe(S, e)


def _peca_que_serve(S, e):
    ids = set((e.get('pas_x') or {}).get('ferro') or []); achou = []
    for k, it in S.get('itens', {}).items():
        if it.get('id') in ids and isinstance(it.get('dur'), list) and it['dur'][0] > 0 and it['dur'][0] * 2 >= it['dur'][1] and not it.get('nao_quebra') and not any(x.get('item') == k and (x.get('efeitos') or {}).get('nao_quebra') for x in e.get('fontes') or []): achou.append((it.get('cat', 0), k))
    return min(achou)[1] if achou else None


def _queda_livre(S, e): return e['nome'] not in (S.get('pas_queda') or {})
def _gasta_queda(S, e, k): S.setdefault('pas_queda', {})[e['nome']] = k


@G.em('luta.cai', 48)
def _cai(S, e, dano):
    g = e.get('pas_golpe')
    if not _on(S, e) or not e['pas'].get('ferro_primeiro') or not g or g['ja'] or not _queda_livre(S, e): return None
    import vestes
    if vestes._ja_salvo(e): return None
    k = _peca_que_serve(S, e)
    if k is None or not _dom(e, 'ferro_primeiro'): return None
    L = _L(); it = S['itens'][k]
    L._gasta_armadura(S, e, it['nome'], k, it['dur'][0]); e.setdefault('fx_usos', {})['imortal'] = 1; e['ferro_usou'] = 1; e['vs_salvou'] = 'ferro'
    e['pas_partiu'] = it['id']; _gasta_queda(S, e, 'ferro_primeiro'); e.pop('pas_foto', None); e['chao'] = 1      # o baque o joga no chão (medido: de pé, passava do teto)
    L.diz(S, f"{it['nome']} se parte no lugar de {e['nome']}: o baque o joga no chão, com 1 PV.")
    return True


def _cai_firme(S, e, frase):
    e['estado'] = 'caido'; e['morte'] = [3, 0]; L = _L(); L.diz(S, frase)
    P = S.get('paradas')
    if isinstance(P, list): S['paradas'] = [frase if isinstance(x, str) and x.startswith(e['nome']) and 'morre' in x.lower() else x for x in P]


@G.em('luta.caiu', 35)
def _caiu(S, e):
    if not S.get('var') or e.get('estado') not in ('morto', 'caido') or e['estado'] == 'caido' and max(e.get('morte') or [0]) >= 3: return      # já está firme (o duelo, o fio manso)
    g = e.get('pas_golpe') or {}
    pai = bool(g.get('pai')) and g['pai'] == e.get('id')
    if (pai or _veste_do_autor(S, e, g.get('por_id'))) and _queda_livre(S, e) and not g.get('ja'):      # também quem ficou caído: firme, para não morrer no chão
        _gasta_queda(S, e, 'ferro_pai'); _cai_firme(S, e, f"O ferro não mata o pai: {e['nome']} cai, e cai firme."); return
    P = e.get('pas') or {}
    if e['estado'] == 'morto' and P.get('barganha_chao') and _queda_livre(S, e) and not g.get('ja') and not e.get('pas_fogo') and len((e.get('pas_x') or {}).get('perdas') or []) >= 3:
        _gasta_queda(S, e, 'barganha_chao'); e['pas_barganhou'] = 1; _cai_firme(S, e, f"{e['nome']} não morre. Alguma coisa vai ser cobrada.")


def _veste_do_autor(S, e, por):
    """golpe de quem sabe o Ferro não Mata o Pai não mata quem veste armadura da mão dele"""
    if not por or not e.get('id'): return False
    return any(isinstance(it, dict) and it.get('pai') == por and it.get('tipo') in ('armadura', 'escudo') and it.get('dono') == e['id'] for it in S.get('itens', {}).values())


@G.em('luta.caiu', 65)
def _terror(S, e):
    if not S.get('var') or e.get('estado') == 'pe': return
    g = e.get('pas_golpe') or {}; L = _L()
    a = L.por_nome(S, g['por']) if g.get('por') else None
    if not a or a.get('pas', {}).get('mao_matou', 0) < 2 or not _menor_primeiro(a, 'terror'): return
    b = next((b for b in L.inimigos(S, a) if b is not e and L.dist(a, b) <= 1), None)
    if b: L._moral(S, b, 'medo')


@G.em('luta.quebra', 45)
def _quebra(S, f, rende):
    if not S.get('var'): return None
    L = _L(); adv = L.inimigos(S, f)
    g = max([a.get('pas', {}).get('mao_poupa', 0) for a in adv] or [0]); m = max([a.get('pas', {}).get('mao_matou', 0) for a in adv] or [0])
    if not rende and g >= 1 and _de_gente(f): return 'rende'
    if rende is None and m >= 3 and _de_gente(f) and not f.get('controla'): return 'fica'
    return None


@G.em('luta.alvo', 45)
def _alvo(S, f, limpos):
    if not S.get('var') or not _bicho(f): return None
    for x in limpos:
        if x[0].get('pas', {}).get('cheiro_deles', 0) >= 1 and _especie_dele(x[0], f): return x
    return None


def _rende(P, tipo, fe):
    """quanto rende em quem tem estas passivas a poção de cura (o Fel no Sangue) e a cura da fé (a Mão que Acaba, do grau 2)"""
    v = {1: .8, 2: .65, 3: .5}.get(P.get('sangue_amargo'), 1.0) if tipo == 'poção' else 1.0
    return min(v, .5) if tipo == 'magia' and fe and (P.get('mao_matou') or 0) >= 2 else v


@G.em('luta.cura', 65)
def _cura(g, S, e, de, tipo, k=None):
    if not S.get('var') or not e.get('pas'): return None
    fe = False
    if tipo == 'magia' and k in _g('tabelas_magia').FEITICOS: fe = _g('magia').trad_de(de or {}, k) == 'fé'
    v = _rende(e['pas'], tipo, fe); return int(g * v) if v < 1 else None


def rende_cura(E, p, tipo, trad=None):
    """(alquimia.usa, magia_mundo.lanca) a mesma conta fora da luta: (quanto rende, o porquê)"""
    if not G.vale(E): return 1.0, ''
    v = _rende(dict(sangue_amargo=tem(E, p, 'sangue_amargo'), mao_matou=tem(E, p, 'mao_matou')), tipo, trad == 'fé')
    return v, '' if v == 1 else (f" × {v:g} (o fel no sangue)" if tipo == 'poção' else f" × {v:g} (a mão que acaba)").replace('.', ',')


@G.em('luta.fixo', 60)
def _fixo(S, f, qual, w=None, alvo=None):
    if not S.get('var'): return 0
    P = f.get('pas') or {}; X = f.get('pas_x') or {}; n = 0
    if qual == 'coragem':
        if P.get('cicatriz') and any(c[0] == _causa(x, x.get('arma') or {}) for x in ([alvo] if alvo is not None else [x for x in S.get('L', []) if x.get('lado') != f.get('lado') and x.get('estado') == 'pe']) for c in X.get('causas') or []): n -= 2      # o teste de coragem não traz alvo: vale quem está de pé do outro lado
        g = max([x.get('pas', {}).get('mao_poupa', 0) for x in S.get('L', []) if x.get('lado') != f.get('lado')] or [0])
        if g: n += 2 if g >= 3 else 1      # sabem que ele poupa: têm mais coragem
    if qual == 'coragem' and P.get('voto_velho', 0) >= 3: n += 1
    if qual == 'acerto' and X.get('claro') and (w or {}).get('distancia'): n -= 2
    if qual == 'acerto' and X.get('olho') and (w or {}).get('distancia'): n -= 4
    return n


def gente_morta(S, lado): return [b for b in S['L'] if b.get('lado') != lado and _de_gente(b) and b.get('estado') == 'morto']


def _rendidos_mortos(S):
    """S['rendido_morto'] (a conta é da área 11), lido com tolerância: [(quem matou, quem morreu)]"""
    x = S.get('rendido_morto'); out = []
    for y in (x if isinstance(x, list) else [x]):
        if isinstance(y, dict): out.append((y.get('por') or y.get('quem'), y.get('nome') or y.get('vitima')))
        elif isinstance(y, (list, tuple)) and y: out.append((y[0], y[1] if len(y) > 1 else None))
    return out


def mata(m, d, quem, rendido):
    """gente morta pela mão dele: conta na que acaba; na que solta, o rendido morto apaga tudo e cada outra morte tira 1"""
    conta_dia(m, 'mao_matou', d)
    v = m['vida'].get('mao_poupa')
    if not v: return
    if rendido: v.update(n=0, g=0, z=0); v.pop('sinal', None)
    else: v['n'] = max(0, v['n'] - len(quem))


def poupa(m, d, quem):
    """vidas poupadas (cada nome uma vez no dia, venha da luta ou do que se decide depois): conta na que solta, e cada uma desconta 1 da que acaba"""
    reg = m.get('poupei') or [d, []]; reg = reg if reg[0] == d else [d, []]; novos = [x for x in dict.fromkeys(quem) if x not in reg[1]]
    if not novos: return
    m['poupei'] = [d, reg[1] + novos]; conta_dia(m, 'mao_poupa', d)
    v = m['vida'].get('mao_matou')
    if v: v['n'] = max(0, v['n'] - len(novos))


@G.em('vencido', 80)
def _vencido(E, quem, nome, que, lid):
    """o que se decide depois da luta (a área 11)"""
    if not G.vale(E) or not _vivo(E, quem): return
    p = E['gente'][quem]
    if not (p.get('jogador') or (p.get('marca') or {}).get('passivas')): return
    m = pas(p); antes = copy.deepcopy(m); d = _hoje(E)
    if que == 'poupou': poupa(m, d, [nome])
    elif que in ('matou_rendido', 'matou_caido'): mata(m, d, [nome], que == 'matou_rendido')
    if m != antes: ap_s(E, 'habilidade', [poe_pas(quem, m)], f"{p['nome']}: a mão se lembra", quem=[quem])


def conta_bichos(m, d, mortos):
    """O Cheiro Deles: a contagem é por espécie; o alvo é a mais morta, e n é a contagem dela. Uma morte por dia conta (a da espécie em que ele já vai mais longe)"""
    if not mortos: return
    v = m['vida'].setdefault('cheiro_deles', dict(n=0, g=0, u=None, z=0))
    por = v.setdefault('por', {v['alvo']: v['n']} if v.get('alvo') else {})
    if v.get('u') == d: return
    esp = max(sorted(set(mortos)), key=lambda k: por.get(k, 0)); por[esp] = por.get(esp, 0) + 1
    alvo = max(sorted(por), key=lambda k: (por[k], k == v.get('alvo')))
    v.update(u=d, alvo=alvo, n=por[alvo])
    if v.get('z'): v['acorda'] = v.get('acorda', 0) + 1


@G.em('luta.volta', 80)
def _volta(E, S, f, pid, ja):
    if not G.vale(E) or pid not in E['gente']: return []
    p = E['gente'][pid]; efs = []
    if not (p.get('jogador') or (p.get('marca') or {}).get('passivas') or f.get('pas')): return []
    m = atual(E, ja, pid); antes = copy.deepcopy(m); d = _hoje(E)
    for x in f.get('pas_dor') or []: efs.append(['ferida', pid, 'abre', x[0], True])
    no_corpo = [x[0] for x in (f.get('feridas') or []) + (f.get('pas_dor') or [])]
    for parte, grave, causa in f.get('pas_feridas') or []:      # uma causa por ferida; a que se fechou na própria luta não espera sarar
        if sum(1 for a in m['aberta'] if a[0] == parte) < no_corpo.count(parte): m['aberta'].append([parte, bool(grave), d, causa])
    if f.get('pas_envenenou'): conta_dia(m, 'sangue_amargo', d)
    if f.get('pas_partiu'): efs.append(poe(f"peca/{f['pas_partiu']}.partida", dict(d=d)))
    if f.get('pas_barganhou'): m['barganhou'] = d; m['escolhe'] = dict(t='perda', L=list((f.get('pas_x') or {}).get('perdas') or [])[:3], d=d)
    lado = f.get('lado'); inim = [b for b in S['L'] if b.get('lado') != lado]
    gente = [b for b in inim if _de_gente(b) and b.get('id') in E['gente']]
    if not S.get('duelo'):
        eu_ = (pid, f['nome'])
        rend = [x for x in _rendidos_mortos(S) if x[0] in eu_]
        mortos = [b['nome'] for b in gente_morta(S, lado) if b.get('agressor') == f['nome'] and b['nome'] not in [x[1] for x in rend]]
        if rend: mata(m, d, [x[1] for x in rend], True)
        if mortos: mata(m, d, mortos, False)
        campo = S.get('fim') == lado and f.get('estado') == 'pe'      # só poupa quem ficou de pé, com o campo: de quem fugiu ou caiu, o vencido não era
        poupados = [b['nome'] for b in inim if _de_gente(b) and b.get('estado') in ('rendido', 'caido')] if campo else []
        poupados += [x[1] for x in S.get('poupou') or [] if isinstance(x, (list, tuple)) and len(x) == 2 and x[0] in eu_ and x[1] not in poupados]
        if poupados: poupa(m, d, poupados)
    conta_bichos(m, d, [_bicho(b) for b in inim if _bicho(b) and b.get('estado') == 'morto'])
    if f.get('estado') == 'pe' and len(f.get('feridas') or []) + len(f.get('pas_dor') or []) >= 2 and not any(b.get('estado') == 'pe' for b in inim): m['feito'].setdefault('dor_depois', d)
    if f.get('estado') == 'caido' and (f.get('morte') or [0, 0])[1] >= 2: m['feito'].setdefault('barganha_chao', d)
    meu = [it for it in S.get('itens', {}).values() if isinstance(it, dict) and it.get('dono') == pid and it.get('feito_por') == pid]
    if meu and f.get('estado') == 'caido': m['feito'].setdefault('ferro_primeiro', d)
    if f.get('pas_filho') and f.get('estado') != 'morto': m['feito'].setdefault('ferro_pai', d)
    for b in S['L']:      # ver em cena, 3 dias diferentes: o sinal que se aprende olhando
        if b is f or not b.get('pas') or not p.get('jogador'): continue
        for K in b['pas']:
            if K in TP.REGRA:
                v = m['visto'].get(K) or [0, 0]
                if v[1] != d: m['visto'][K] = [v[0] + 1, d]
    if m != antes: efs.append(poe_pas(pid, m))
    return efs


@G.em('luta.depois', 80)
def _depois(E, S):
    if not G.vale(E): return []
    for f in S.get('L', []):
        pid = f.get('id')
        if _vivo(E, pid) and E['gente'][pid].get('jogador') and (tem(E, E['gente'][pid], 'mao_poupa') or 0) >= 2 and any(b.get('lado') != f.get('lado') and _de_gente(b) and b.get('estado') == 'rendido' for b in S['L']):
            _nota(E, f"Antes de ir, um dos que você poupou diz: {verdade(E, E['gente'][pid]['lugar'])}.")
        if not f.get('pas_barganhou') or not _vivo(E, pid): continue
        e = (pas(E['gente'][pid]).get('escolhe') or {})
        if e.get('t') != 'perda': continue
        if E['gente'][pid].get('jogador'):
            _nota(E, 'A BARGANHA NO CHÃO cobra: ' + ' · '.join(f"{TP.PERDAS[k]['nome']} ({TP.PERDAS[k]['faz']}) `passivas.py perde {k}`" for k in e['L']) + '. Quem não escolhe hoje perde a primeira.')
        else: cobra(E, pid, e['L'][0])
    return []


def cobra(E, pid, k):
    """a perda, num evento de mestre (a idade só muda nele)"""
    p = E['gente'][pid]; m = pas(p); d = _hoje(E); ef = []
    m['perdeu'][k] = d; m.pop('escolhe', None)
    if k == 'anos': ef.append(['pessoa', pid, 'idade', 'poe', p['idade'] + _anos(p)])
    if k == 'peca':
        iid = _melhor_peca(E, pid)
        if iid: ef += [poe(f'peca/{iid}.muda', True)] + [['item', iid, 'efeito', 'tira', x['chave']] for x in E['itens']['itens'][iid].get('efeitos') or []]      # no Livro e na marca: calada em qualquer mão, dentro e fora da luta
    if k == 'nome':
        q = _querido(E, pid)
        if q:
            cad = _g('caderno')
            for ch in list(cad._livro(p)):
                if ch == f'gente/{q}' or ch.startswith(f'gente/{q}@'): ef += cad.esquece(E, pid, ch)
            ef += farpa_ou(E, pid, q, 2, 'não me reconheceu')
    ap(E, 'mestre', [poe_pas(pid, m)] + ef, f"{p['nome']} paga a barganha: {TP.PERDAS[k]['nome']}", quem=[pid])
    return f"{p['nome']} perde {TP.PERDAS[k]['nome']}: {TP.PERDAS[k]['faz']}."


def segura_diz(E, pid): return 'poupar pede Vontade contra 24: a mão quer acabar'
def segura(E, pid):
    """(a área 11, indole) com a Mão que Acaba no grau 3, aceitar uma rendição pede Vontade contra 24: (ok, texto)"""
    p = E['gente'].get(pid)
    if not tem(E, p, 'mao_matou') == 3: return True, ''
    r = estado.sorte(E, f'passivas|segura|{pid}'); n = r.randint(1, 20) + (p.get('atributos') or {}).get('Vontade', 10) // 2
    return (True, 'a mão obedece') if n >= 24 else (False, 'a mão não para a tempo')


@G.em('fala.conta')
def _fala(E, pid, ouvinte, degrau, jeito):
    if not G.vale(E) or not _vivo(E, pid): return []
    p = E['gente'][pid]; out = []
    g = tem(E, p, 'mao_matou')
    if g and jeito == 'manso': out.append((-1 if g == 1 else -2, 'a mão que acaba'))
    if jeito in ('manso', 'firme') and ((p.get('marca') or {}).get('passivas') or {}).get('perdeu', {}).get('voz'): out.append((-4, 'a voz que perdeu'))
    return out


# ================= a bancada =================
def _obras_de(E, pid): return list(_g('oficio').obras_de(E, pid).items()) if E['itens'].get('obras') else []


def tipo_da_obra(o):
    """a mesma leitura para a obra aberta e para a peça pronta"""
    t = o.get('peca') if isinstance(o.get('peca'), dict) else o
    if t.get('familia'): return t['familia']
    if t.get('parte'): return 'veste/' + t['parte']
    return t.get('forma') or t.get('tipo') or o.get('tipo')


def _na_parede(E, pid, r):
    """o erro que continua na parede (a peça segue dele, sem uso, há no máximo 91 dias), ou None"""
    w = r.get('na_parede')
    if not w or _hoje(E) - w['d'] > 91: return None
    it = E['itens']['itens'].get(w['iid']) or {}
    return w if it.get('dono') == pid and not it.get('uso') else None


@G.em('obra.valor', 70)
def _valor(c, E, pid, o):
    if not G.vale(E) or not _vivo(E, pid): return None
    p = E['gente'][pid]; m = pas(p); x = 0; t = tipo_da_obra(o); cat = o.get('cat'); d = _hoje(E)
    r = m['regra'].get('erro_guardado')
    if r and tem(E, p, 'erro_guardado'):
        w = _na_parede(E, pid, r)
        if w: x += 8 if (w['tipo'], w['cat']) == (t, cat) else -2 if w['tipo'] != t else 0
    if m.get('meteu') and o.get('id') and m['meteu'].get('o') == o['id']: x += 4      # só na obra em que ele a meteu
    g = tem(E, p, 'ferro_so'); v = m['vida'].get('ferro_so') or {}
    if g:
        tp = v.get('tipos') or {}; seu = max(tp, key=lambda k: (tp[k], k)) if tp else None
        if seu and t != seu: x -= g
        elif seu:
            x += g - 1
            if v.get('banca') is not None and c.get('oficina') is not None and v['banca'] > c['oficina']:      # a melhor bancada em que já fez um
                _g('oficio').na_parte(c, 'processo', 'a melhor bancada em que você já fez um', v['banca'] - c['oficina']); c['oficina'] = v['banca']      # na_parte muda c e não devolve nada
    q = tem(E, p, 'voto_velho')
    if q and q >= 2 and t in ('espada', 'montante', 'adaga', 'machado', 'lança', 'alabarda', 'arco', 'besta'): x -= 2 if q == 2 else 4
    s = m['vida'].get('sono_chao') or {}
    if (tem(E, p, 'sono_chao') or 0) >= 2 and (s.get('teto') or [0, 0])[1] >= 14: x -= 1
    x = max(-6, min(8, x))
    if x: _g('oficio').na_parte(c, 'processo', 'o corpo e o jeito', x)
    return c


@G.em('obra.abre', 70)
def _obra_abre(E, pid, o, ef):
    if not G.vale(E) or not _vivo(E, pid): return
    mais = (1 if pas(E['gente'][pid])['perdeu'].get('dedos') else 0) + _pr('obra_abre', E, pid, o, vazio=0)
    if mais and isinstance(o.get('pede'), int): o['pede'] += mais


@G.em('obra.mostra', 70)
def _obra_mostra(E, pid, o):
    if not G.vale(E) or not _vivo(E, pid): return []
    L = list(_pr('obra_mostra', E, pid, o, vazio=[]) or [])
    if pas(E['gente'][pid])['perdeu'].get('dedos'): L.append('com a mão incompleta, a obra pede 1 bloco a mais')
    return L


@G.em('obra.fechou', 70)
def _obra_fechou(E, pid, iid, o):
    if not G.vale(E) or not _vivo(E, pid): return []
    p = E['gente'][pid]; m = pas(p); antes = copy.deepcopy(m); d = _hoje(E); L = []; efs = []; t = tipo_da_obra(o)
    if (m.get('meteu') or {}).get('o') == o.get('id') and m.pop('meteu', None): efs.append(['ferida', pid, 'abre', 'braços', False]); L.append('A mão que entrou no fogo cobra: uma ferida leve no braço.')
    r = m['regra'].get('erro_guardado')
    if r and r.get('na_parede') and (r['na_parede']['tipo'], r['na_parede']['cat']) == (t, o.get('cat')):
        r.pop('na_parede')
        if o.get('fim') != 'acertou': r['sem_ate'] = d + 28; L.append(f"Errou também a segunda: até o Dia {d + 28}, nada vai para a parede.")
    if o.get('tipo') == 'forjar':
        if iid and o.get('fim') == 'abaixo':
            ab = m.get('abaixo') or {}; ab[iid] = dict(tipo=t, cat=o.get('cat'), d=d); m['abaixo'] = dict(sorted(ab.items(), key=lambda x: x[1]['d'])[-6:])
        v = m['vida'].get('ferro_so') or dict(n=0, g=0, u=None, z=0, tipos={}, fora=0)
        tp = v.setdefault('tipos', {}); tp[t] = tp.get(t, 0) + 1; seu = max(tp, key=lambda k: (tp[k], k == t, k))
        if t == seu:
            v['n'] = tp[t]; v['u'] = d; v['fora'] = 0
            nivel = _g('oficio').oficina(E, o.get('lugar') or p['lugar'])
            if nivel is not None: v['banca'] = max(v.get('banca') or 0, nivel)
        else:
            v['fora'] = v.get('fora', 0) + 1
            if v['fora'] >= 10 and v.get('g'): v['g'] -= 1; v['fora'] = 0
        m['vida']['ferro_so'] = v
    if m != antes: efs.append(poe_pas(pid, m))
    if efs: ap_s(E, 'habilidade', efs, f"{p['nome']}: o que a obra deixa", quem=[pid])
    return L


@G.em('obra.recusa')
def _sem_conserto(E, pid, o):
    if not G.vale(E) or o.get('tipo') != 'conserto' or not partida(E, o.get('iid')): return None
    return 'essa peça se partiu no lugar de quem a vestia: não se conserta, só se funde'


@G.em('peca.mostra', 80)
def _peca_mostra(E, it, pid):
    if not G.vale(E) or not it.get('id'): return []
    return ['O aço ficou cinzento: esta peça emudeceu, e não fala em mão nenhuma.'] if muda(E, it['id']) else []


# ================= a estrada =================
CHUVA = ('chuva', 'neve', 'vento forte', 'neblina', 'tempestade')


def _tempo_ruim(E, lid, quais=CHUVA):
    ceu = estado.da_etapa('ceu')
    if not ceu or not ceu.vale(E) or lid not in E['lugares']: return False
    q = ceu.nome(E, lid); t = f"{q} {ceu.K.DIZ.get(q, '')}".lower() if q else ''
    return any(x in t for x in quais)


def parte(E, pid, v):
    """(viagem.ir) o tempo da PARTIDA, decidido antes de o primeiro bloco rolar o encontro e gravado na viagem; a viagem de tempo ruim fica anotada fora dela, que a chegada apaga. (v, efeitos)"""
    if not G.vale(E) or not G.ha('viagem.bloco') or not _vivo(E, pid): return v, []      # ninguém pendurado, a viagem é a de antes
    p = E['gente'][pid]; ruim = bool(_tempo_ruim(E, p['lugar'])); v = dict(v, pas_chuva=ruim); m = pas(p); antes = copy.deepcopy(m)
    m.pop('viagem_chuva', None)
    if ruim and p.get('jogador'): m['viagem_chuva'] = v['para']
    return v, ([poe_pas(pid, m)] if m != antes else [])


@G.em('viagem.bloco', 70)
def _vbloco(E, pid, v):
    if not G.vale(E) or not _vivo(E, pid): return []
    L = list(_pr('primeiro_bloco', E, pid, v, vazio=[]) or [])
    if v.get('pas_chuva') and tem(E, E['gente'][pid], 'sai_chuva'): ap_s(E, 'habilidade', [['pessoa', pid, 'cansaco', 'soma', 1]], f"{_nome(E, pid)} anda debaixo do tempo ruim", quem=[pid])
    return L


def _todos_tem(E, pid, v, K): return all(tem(E, E['gente'].get(k), K) for k in [pid] + list(v.get('com') or []) if _vivo(E, k))


@G.em('viagem.encontro', 80)
def _encontro(enc, E, pid, v):
    if not enc or not G.vale(E): return None
    r = _troca_encontro(enc, E, pid, v)
    if r is False or not v.get('acampa') or (tem(E, E['gente'][pid], 'sono_chao') or 0) < 2: return r
    return dict(r or enc, acampou=True)      # o encontro que nasceu no acampamento leva a marca até a luta (o `acampa` do bloco não se grava): _passiva a lê


def _troca_encontro(enc, E, pid, v):
    p = E['gente'][pid]; tipo = enc.get('tipo')
    if tipo != 'bicho' and v.get('lei_ate', 0) > estado.agora(E): return False      # o pão partido: até o sol ninguém fere ninguém, nem desafeto
    if tipo != 'bicho' and not enc.get('desafeto') and v.get('pas_chuva') and _todos_tem(E, pid, v, 'sai_chuva'): return False
    if tipo == 'bicho' and v.get('pas_chuva') and tem(E, p, 'sai_chuva') and enc.get('viu') != 'eles' and not tem(E, p, 'cheiro_deles'): return dict(enc, viu='eles')
    if tipo == 'bicho' and tem(E, p, 'cheiro_deles') and (enc.get('n') or 1) == 1:
        if (pas(p)['vida'].get('cheiro_deles') or {}).get('alvo') in (None, enc.get('especie')): return False
    if tipo == 'bando' and not enc.get('desafeto'):
        novo = dict(enc)
        if (tem(E, p, 'voto_velho') or 0) >= 2 and _g('dons').jura(p) in ('pobreza', 'voto_pobreza') and 'taxa' in novo: novo['taxa'] = 0
        elif (oc(E).get('passivas/estrada') or {}).get(v.get('estrada'), -1) >= _hoje(E) and novo.get('taxa'): novo['taxa'] = int(novo['taxa'] * 1.5)
        if v.get('acampa') and tem(E, p, 'lei_fogo'): novo['lei'] = True
        if novo != enc: return novo
    return None


def no_encontro(E, pid, v):
    """(para a tela do encontro) a linha do `senta`"""
    enc = v.get('encontro') or {}
    if enc.get('lei'): return 'A Lei do Fogo vale: `passivas.py senta` (1 de comida por cabeça deles)'
    return ''


@G.em('viagem.chega', 80)
def _chega(E, pid):
    if not G.vale(E) or not _vivo(E, pid): return []
    L = list(_pr('chega', E, pid, vazio=[]) or [])
    m = pas(E['gente'][pid])
    if E['gente'][pid].get('jogador') and m.get('viagem_chuva'):
        if m.pop('viagem_chuva') == E['gente'][pid]['lugar']:
            m['chuvas'] = m.get('chuvas', 0) + 1
            if m['chuvas'] >= 3: m['feito'].setdefault('sai_chuva', _hoje(E))
        ap_s(E, 'habilidade', [poe_pas(pid, m)], 'uma viagem de tempo ruim', quem=[pid])
    return L


@G.em('passiva', 80)
def _passiva(E, p, gancho, ctx):
    if E is None or not G.vale(E) or not isinstance(p, dict): return 0
    if gancho == 'surpresa':
        g = tem(E, p, 'cicatriz') or 0
        esp = (ctx or {}).get('especie')
        if g >= 2 and esp and any(c[0] == f'bicho:{esp}' for c in (pas(p)['vida'].get('cicatriz') or {}).get('alvo') or []): return 1
        if (tem(E, p, 'olho_fundo') or 0) >= 3 and (p.get('marca') or {}).get('masmorra'): return 1
        if (tem(E, p, 'cheiro_deles') or 0) >= 3 and esp and esp == (pas(p)['vida'].get('cheiro_deles') or {}).get('alvo'): return 1
        if (tem(E, p, 'sono_chao') or 0) >= 2 and (((p.get('marca') or {}).get('viagem') or {}).get('encontro') or {}).get('acampou'): return 1
    if gancho == 'rastro' and tem(E, p, 'cheiro_deles') and (ctx or {}).get('especie') and (ctx or {}).get('especie') == (pas(p)['vida'].get('cheiro_deles') or {}).get('alvo'): return -4
    return 0


# ================= a mina, o veio, a fala =================
def sente(E, pid, v=None):
    """(masmorra._sente) o que o Olho de Mina diz antes de a sala abrir: texto, ou ''"""
    if not G.vale(E) or not tem(E, E['gente'].get(pid), 'olho_fundo'): return ''
    if v not in E['lugares']: return ''
    ms = _g('masmorra'); n = ms.bichos_de(E, v); ch = ms._chefe_vivo(E, v); dr = ms._dragao(E, v)      # a mesma leitura do `escutar`
    mortos = (n or ch) and not dr and all(ms._sem_vida(e) for e in n)
    return 'alguma coisa respira lá dentro' if (n or ch or dr) and not mortos else 'nada respira lá dentro'


def _quem_e(E, p):
    if isinstance(p, str): return p
    return (p or {}).get('id') or next((k for k, v in E['gente'].items() if v is p), None) or estado.eu(E)


def _tirou(E, pid, lid, bem, ha, n, cat, arranca=False):
    """alguém tirou n das `ha` unidades que o lugar tinha deste veio (de coleta ou de matéria com nome): o Deixa Um guarda o que ficou em 1 e se perde com o que ficou em 0"""
    if not G.vale(E) or not _vivo(E, pid) or ha <= 0 or n <= 0: return []
    pp = E['gente'][pid]; resta = 0 if arranca else ha - n
    if not (pp.get('jogador') or (pp.get('marca') or {}).get('passivas')): return []
    m = pas(pp); antes = copy.deepcopy(m); d = _hoje(E); r = m['regra'].get('deixa_um'); ch = f'{lid}@{bem}'
    if r is not None and tem(E, pp, 'deixa_um'):
        if resta <= 0:
            r['sem_ate'] = d + 364
            if pp.get('jogador'): _nota(E, f"Saiu o último: o Deixa Um se cala até o Dia {d + 364}.")
        elif resta == 1 and cat >= 2: r.setdefault('veios', {})[ch] = d
    if resta == 1 and ch not in (m.get('veios_vivos') or []):
        m['veios_vivos'] = ((m.get('veios_vivos') or []) + [ch])[-3:]
        if len(m['veios_vivos']) >= 3 and pp.get('jogador'): m['feito'].setdefault('deixa_um', d)
    return [poe_pas(pid, m)] if m != antes else []


@G.em('coleta.rendeu', 80)
def _rendeu(E, p, lid, bem, n, para):
    if ':' not in str(bem): return []
    cat = str(bem).partition(':')[2]; ha = int(((E['lugares'].get(lid) or {}).get('coleta') or {}).get(bem, 0))
    return _tirou(E, _quem_e(E, p), lid, bem, ha, min(n or 0, ha), int(cat) if cat.isdigit() else 0)


def veio_tirado(E, pid, lid, k, n, arranca=False):
    """(materiais_mundo._passo) o veio de matéria com nome, antes de o evento o descontar"""
    ha = int(((E['lugares'].get(lid) or {}).get('veios') or {}).get(k, 0))
    return _tirou(E, pid, lid, k, ha, n, _cat_veio(k), arranca)


def _cat_veio(bem):
    if ':' in bem: return int(bem.split(':')[1])
    return (_g('materiais_mundo')._m(bem) or {}).get('cat', 0)


@G.em('missao.fim', 80)
def _missao(E, mid, pid, ja):
    return conta_prazo(E, pid, True, ja) if G.vale(E) and _vivo(E, pid) and E['gente'][pid].get('jogador') else []


# ================= o que some com a pessoa =================
@G.em('morte', 80)
def _morte(E, pid):
    if not G.vale(E) or pid not in E['gente']: return []
    ef = list(_pr('morreu', E, pid, [], vazio=[]) or [])
    if ef: ap_s(E, 'habilidade', ef, 'o que morre com quem morre')
    return []


@G.em('heranca', 80)
def _heranca(E, morto, h):
    if not G.vale(E): return []
    return list(_pr('heranca', E, morto, h, [], vazio=[]) or [])


@G.em('peca.preco', 85)
def _preco(v, E, lid, it):
    if not G.vale(E): return None
    f = getattr(PR, 'preco', None); x = f(v, E, lid, it) if f else None; x = v if x is None else x
    eu = estado.eu(E)
    if it and eu and it.get('dono') == eu and _hoje(E) - (((pas(E['gente'][eu])['regra'].get('troca_palma') or {}).get('praca') or {}).get(lid, -99)) < 14: x *= 0.925      # 3 pontos a menos na praça que aprendeu
    return x


@G.em('peca.vendida', 80)
def _vendida(E, pid, iid, lid, *resto):
    if G.vale(E): _pr('vendida', E, pid, iid, lid)
    return []


@G.em('peca.feito', 80)
def _feito(E, iid, *resto):
    if G.vale(E): _pr('feito', E, iid)
    return []


# ================= os comandos =================
NADA_APRENDER = 'não há o que aprender com esse nome. Nada mudou.'
AUSENTE = 'não há essa pessoa aqui. Nada mudou.'


def _gente_aqui(E, eu, pid):
    """quem está no mesmo lugar, viva: a mesma frase para quem não existe e para quem ele não alcança"""
    if not _vivo(E, pid) or pid == eu or estado.onde(E, pid) != estado.onde(E, eu): sys.exit(AUSENTE)
    return E['gente'][pid]


def _mesmo_passo(E, eu):
    if not livre(E, eu): sys.exit('agora não: há luta, viagem, caça ou descida em aberto. Nada mudou.')
    estado.presente(E, eu, 'fazer isto')


def _sabe_dela(E, p, eu, K):
    m = pas(E['gente'][eu])
    return K in m['feito'] or (m['visto'].get(K) or [0])[0] >= 1 or (m.get('aprende') or {}).get('k') == K


def _tem_regra(E, pid, K):
    q = E['gente'][pid]; return bool((pas(q)['regra']).get(K)) or K in da_gente(E, q)


def _pode_aprender(E, eu, K):
    p = E['gente'][eu]; m = pas(p)
    if K in m['regra']: sys.exit('você já sabe isso. Nada mudou.')
    ab = _g('arvore')
    nao = ab.cabe(p, ['regra'])
    if nao: sys.exit(f'não cabe: {nao}. Nada mudou.' if isinstance(nao, str) else 'não cabe: nenhuma vaga para o que vale sempre. Nada mudou.')
    por = fechada(p, K)
    if por: sys.exit(f'{por}. Nada mudou.')
    if _oposta_vestida(E, p, K): sys.exit('o que você veste é o contrário disso: tire a peça antes. Nada mudou.')


def _porque_nao(E, eu, K):
    try: _pode_aprender(E, eu, K)
    except SystemExit as x: return str(x.code).removesuffix(' Nada mudou.').rstrip('.')
    return None


def _ganha(E, eu, K, de=None):
    m = pas(E['gente'][eu]); d = _hoje(E); R = TP.REGRA[K]
    m.pop('ferro_dito' if K == 'ferro_primeiro' else '', None)      # (variedade)
    m['regra'][K] = dict(d=d, de=de or 'feito'); m.pop('aprende', None); m.pop('dito', None); m['feito'].pop(K, None); m['visto'].pop(K, None)
    ap(E, 'habilidade', [poe_pas(eu, m)] + _g('caderno').aprende(E, eu, f'hab/{K}', f"{R['nome']}: {R['faz']}. Custa: {R['custa']}. Anula: {R['anula']}"), f"{_nome(E, eu)} aprende: {R['nome']}", quem=[eu])
    return f"{R['nome'].upper()}: {R['faz']}.\nO que custa: {R['custa']}.\nO que anula: {R['anula']}."


def _dito(E, eu, *oque):
    """True: isto já foi dito a ele num comando anterior, com estas mesmas palavras. Senão guarda o que se vai dizer, e nada acontece ainda"""
    m = pas(E['gente'][eu]); x = [str(y) for y in oque]
    if m.get('dito') == x: return True
    m['dito'] = x; ap(E, 'habilidade', [poe_pas(eu, m)], f"{_nome(E, eu)} ouve o preço antes", quem=[eu]); return False


def _preco_mestre(E, eu, K, mestre):
    """o preço dito do mestre, cobrado no fim: (efeitos, frase). Recusa (antes do primeiro bloco) se não há com que pagar"""
    p = E['gente'][eu]
    if K == 'dor_depois': return [['ferida', eu, 'abre', 'braços', False]], 'uma ferida leve'
    if K == 'um_por_vez': return [['ferida', eu, 'abre', 'tronco', False]], 'uma ferida leve'
    if K == 'lei_fogo':
        if (p.get('carga') or {}).get('comida', 0) < 2: sys.exit('o preço é a janta dele: 2 de comida, e você não leva tanto. Nada mudou.')
        return [['pessoa', eu, 'carga.comida', 'soma', -2]], '2 de comida para a janta'
    if K == 'ferro_primeiro':
        iid = _vestivel_inteira(E, eu)
        dita = pas(p).get('ferro_dito')      # (variedade) depois de começado o treino, não vale peça menor que a dita
        if dita and (not iid or (E['itens']['itens'][iid].get('cat') or 0) < dita[1]): sys.exit(f"o preço é quebrar uma peça vestível {__import__('tabelas_efeitos').FEM[dita[1]]} ou melhor, como a que foi dita, e você não tem nenhuma inteira. Nada mudou.")      # (variedade)
        if not iid: sys.exit('o preço é quebrar diante dele a sua melhor peça vestível, e você não tem nenhuma inteira. Nada mudou.')      # (variedade)
        it = E['itens']['itens'][iid]
        return [['item', iid, 'dur', 'soma', -it['dur'][0]]], f"{it['nome']} quebra diante dele"      # o gravador só aceita `dur` somando
    if K == 'erro_guardado':
        ab = [(v['d'], i) for i, v in (pas(p).get('abaixo') or {}).items() if (E['itens']['itens'].get(i) or {}).get('dono') == eu and not E['itens']['itens'][i].get('uso')]
        if not ab: sys.exit('o preço é a sua pior peça, e você não guarda nenhuma que tenha saído abaixo. Nada mudou.')
        iid = min(ab)[1]; return [['item', iid, 'dono', 'poe', mestre]], f"{E['itens']['itens'][iid]['nome']} fica na parede dele"
    return [], TP.REGRA[K]['ganha']['mestre']['preco']


def _vestivel_inteira(E, pid):      # (variedade)
    """a melhor peça de vestir (armadura ou escudo) que é dele e ainda está inteira, vestida ou não: o preço do Ferro vai Primeiro. Entre as melhores, a que já foi dita"""
    L = {i: x.get('cat') or 0 for i, x in E['itens']['itens'].items() if x.get('dono') == pid and x.get('tipo') in ('armadura', 'escudo') and isinstance(x.get('dur'), list) and x['dur'][0] > 0}
    if not L: return None
    dita = pas(E['gente'][pid]).get('ferro_dito'); teto = max(L.values())
    if dita and L.get(dita[0]) == teto: return dita[0]
    return max(L, key=lambda i: (L[i], bool(E['itens']['itens'][i].get('uso')), i))


def _marca_ferro(E, m, efp):      # (variedade)
    iid = efp[0][1]; m['ferro_dito'] = [iid, E['itens']['itens'][iid].get('cat') or 0]


def c_aprende(E, eu, pos, op, dobro=False):
    if len(pos) != 1: sys.exit('uso: aprende K [de=PESSOA]. Nada mudou.')
    K = pos[0]; de = op.get('de'); p = E['gente'][eu]
    if K not in TP.REGRA: sys.exit(NADA_APRENDER)
    R = TP.REGRA[K]; G_ = R['ganha']; m = pas(p); d = _hoje(E)
    if K in m['feito'] and not de: _mesmo_passo(E, eu); _pode_aprender(E, eu, K); return _ganha(E, eu, K)
    if not de:
        if G_.get('come') and _sabe_dela(E, p, eu, K): return _cha(E, eu, K)
        sys.exit(NADA_APRENDER)
    q = _gente_aqui(E, eu, de); me = G_.get('mestre')
    if not dobro:
        if not me or not _tem_regra(E, de, K): sys.exit(NADA_APRENDER)
        if q.get('papel') not in me['papel'] or (me.get('mao') and (q.get('maestria') or {}).get(me['mao'][0], 0) < me['mao'][1]): sys.exit(f"{q['nome']} não ensina isso. Nada mudou.")
    _mesmo_passo(E, eu); _pode_aprender(E, eu, K)
    a = m.get('aprende')
    if a and a['k'] != K and d - a.get('d', d) < 91: sys.exit(f"você já está aprendendo {TP.NOMES[a['k']]}: um treino por vez. Nada mudou.")
    total = (me or {}).get('blocos', 8) * (2 if dobro or K in m['largou'] else 1)
    mesma = any(TP.ESSENCIA[K] in _essencias_de(_g('essencias').da_peca(x)) for x in _vestidas(E, eu))
    if mesma: total = max(1, total // 2)
    efp, frase = ([], '') if dobro else _preco_mestre(E, eu, K, de)
    falta = a['falta'] if a and a['k'] == K else total
    n = max(1, min(falta, int(op.get('blocos', 2)))) if str(op.get('blocos', 2)).isdigit() else sys.exit('blocos pede um número. Nada mudou.')
    n = min(n, falta)      # o treino feito e o preço por pagar: não se treina de novo
    ids = [x[1] for x in efp]      # (variedade) a peça dita, e não só o nome dela
    if frase and not _dito(E, eu, 'aprende', K, de, frase, ids): return f"{q['nome']} ensina {R['nome']}: {estado.tantos(falta, 'bloco')} de treino, e o preço, no fim: {_a(q, frase)}. " + ('O preço mudou, e nada se gastou: o mesmo comando, outra vez, segue.' if a and a['k'] == K else 'Nada começou ainda: o mesmo comando, outra vez, começa.')      # (variedade)
    if K == 'ferro_primeiro' and efp:      # (variedade)
        m2 = pas(E['gente'][eu]); _marca_ferro(E, m2, efp); ap(E, 'habilidade', [poe_pas(eu, m2)], f"{p['nome']} aceita o preço", quem=[eu])      # (variedade)
    feitos, por = _g('ato').passa(E, eu, n, 'treinar', esforco='leve' if dobro or K not in ('suor_reza', 'troca_palma', 'deixa_um', 'sai_chuva') else 'pesado', texto=f"{p['nome']} treina com {q['nome']}: {R['nome']}", com=()) if n else (0, '')
    if not _vivo(E, eu): return 'o treino acabou ali.'
    falta -= feitos; m = pas(E['gente'][eu])
    if falta > 0:
        m['aprende'] = dict(k=K, de=de, falta=falta, modo='copia' if dobro else 'mestre', d=_hoje(E))
        ap(E, 'habilidade', [poe_pas(eu, m)], f"{p['nome']} segue aprendendo", quem=[eu])
        return f"{feitos} bloco(s) de {R['nome']}; faltam {falta}." + (f" Parou: {por.rstrip('.')}." if por else '') + (f' O preço no fim: {_a(q, frase)}.' if frase else '')
    if not dobro:      # o preço é o que há na hora de pagar, e não o de antes do treino
        try: efp, agora = _preco_mestre(E, eu, K, de)
        except SystemExit as nao: efp, agora = None, str(nao.code).removesuffix(' Nada mudou.')
        if efp is None or agora != frase or [x[1] for x in efp] != ids:      # o que se paga mudou no meio: o treino fica, e o preço se diz antes de ser cobrado (variedade)
            m.pop('dito', None)      # (variedade)
            if efp is not None:      # (variedade) dito agora: o próximo comando paga
                m['dito'] = [str(y) for y in ('aprende', K, de, agora, [x[1] for x in efp])]      # (variedade)
                if K == 'ferro_primeiro': _marca_ferro(E, m, efp)      # (variedade)
            m['aprende'] = dict(k=K, de=de, falta=0, modo='mestre', d=_hoje(E))
            ap(E, 'habilidade', [poe_pas(eu, m)], f"{p['nome']} acaba o treino", quem=[eu])
            return f"O treino de {R['nome']} está feito, mas o preço mudou: {agora if efp is None else _a(q, agora)}. O mesmo comando, depois, acerta a conta."
    if efp: ap(E, 'habilidade', efp, f"{p['nome']} paga o preço da lição", quem=[eu, de])
    return _ganha(E, eu, K, de) + (f"\nO preço: {_a(E['gente'][de], frase)}." if frase else '')


def c_copia(E, eu, pos, op):
    if len(pos) != 1: sys.exit('uso: copia K de=PESSOA. Nada mudou.')
    K = pos[0]; m = pas(E['gente'][eu])
    if K not in TP.REGRA or (m['visto'].get(K) or [0])[0] < 3 or not op.get('de'): sys.exit('você não viu isso o bastante para copiar (três dias diferentes; diga `de=PESSOA`). Nada mudou.')
    return c_aprende(E, eu, pos, op, dobro=True)


def _vestidas(E, pid):
    eq = estado.pecas(E, pid); return [x for x in (eq['arma'], eq['arma2'], eq['escudo'], eq['foco'], eq['pescoco'], *eq['veste']) if x]


def _cha(E, eu, K):
    """o Ferro no Travesseiro pela erva: um chá forte, e o enjoo"""
    _mesmo_passo(E, eu); _pode_aprender(E, eu, K); p = E['gente'][eu]
    erva = sorted(k for k, q in (p.get('carga') or {}).items() if k.startswith('erva:') and q >= 1 and int(k.split(':')[1]) >= TP.BEM_ERVA_RARA)
    if not erva: sys.exit('o chá pede uma erva rara, e você não leva nenhuma. Nada mudou.')
    ap(E, 'habilidade', [['pessoa', eu, f'carga.{erva[0]}', 'soma', -1], ['pessoa', eu, 'cansaco', 'soma', 2]], f"{p['nome']} bebe um chá forte", quem=[eu])
    return _ganha(E, eu, K) + '\nO dia seguinte pesa.'


def c_larga(E, eu, pos, op):
    if len(pos) != 1: sys.exit('uso: larga K. Nada mudou.')
    K = pos[0]; p = E['gente'][eu]; m = pas(p)
    if K in TP.RENDE_K:
        f = (getattr(PR, 'COMANDOS', {}) or {}).get('larga_k')
        if not f or K not in renda(p): sys.exit('você não tem isso para largar. Nada mudou.')
        return f(E, eu, K)
    if K not in m['regra']: sys.exit('você não tem isso para largar. Nada mudou.')
    if K in m['saindo']: sys.exit('já está largando. Nada mudou.')
    m['saindo'][K] = _hoje(E); ap(E, 'habilidade', [poe_pas(eu, m)], f"{p['nome']} começa a largar um jeito", quem=[eu])
    return f"{TP.NOMES[K]} sai em 7 dias; diga em cena o motivo. Para reaprender, o dobro."


def c_pendura(E, eu, pos, op):
    p = E['gente'][eu]; m = pas(p)
    if 'erro_guardado' in m['regra'] and _calada(E, m, 'erro_guardado'): sys.exit(f"a segunda também saiu torta: a parede espera até o Dia {m['regra']['erro_guardado']['sem_ate']}. Nada mudou.")
    if not tem(E, p, 'erro_guardado'): sys.exit('você não guarda os seus erros. Nada mudou.')
    if len(pos) != 1: sys.exit('uso: pendura ITEM. Nada mudou.')
    iid = pos[0]; r = m['regra'].setdefault('erro_guardado', dict(d=_hoje(E)))
    it = E['itens']['itens'].get(iid) or {}; ab = (m.get('abaixo') or {}).get(iid)
    if not ab or it.get('dono') != eu or it.get('uso'): sys.exit('só vai para a parede a obra sua que saiu abaixo, guardada com você e fora de uso. Nada mudou.')
    r['na_parede'] = dict(iid=iid, tipo=ab['tipo'], cat=ab['cat'], d=_hoje(E)); _mesmo_passo(E, eu)
    ap(E, 'habilidade', [poe_pas(eu, m)], f"{p['nome']} pendura o que saiu torto", quem=[eu])
    return f"{it['nome']} vai para a parede: a próxima obra igual leva +8 no Processo (91 dias); as outras, −2."


def c_mete(E, eu, pos, op):
    p = E['gente'][eu]
    if (tem(E, p, 'mao_brasa') or 0) < 2: sys.exit('a sua mão não aguenta o fogo desse jeito. Nada mudou.')
    O_ = {i: o for i, o in _obras_de(E, eu) if o.get('tipo') == 'forjar'}
    if not O_: sys.exit('não há obra de forja aberta. Nada mudou.')
    if len(pos) != 1 or pos[0] not in O_: sys.exit(f"diga em qual obra: {', '.join(f'`passivas.py mete {i}`' for i in O_)}. Nada mudou.")
    m = pas(p); oid = pos[0]
    if (m.get('meteu') or {}).get('o') in O_: sys.exit('a mão já está na obra. Nada mudou.')
    m['meteu'] = dict(o=oid, d=_hoje(E)); ap(E, 'habilidade', [poe_pas(eu, m)], f"{p['nome']} mete a mão na obra", quem=[eu])
    return 'A mão vai ao fogo: +4 no Processo desta obra, e uma ferida leve no braço quando ela fechar.'


def c_travesseiro(E, eu, pos, op):
    p = E['gente'][eu]
    if not tem(E, p, 'sonho_ferro'): sys.exit('o ferro não fala com você no sono. Nada mudou.')
    if len(pos) != 1: sys.exit('uso: travesseiro BEM ou ITEM. Nada mudou.')
    x = pos[0]; it = E['itens']['itens'].get(x); ES = _g('essencias'); d = _hoje(E)
    if it and it.get('dono') == eu: es = [y[0] for y in ES.da_peca(it)]; oque = it['nome']      # a principal (a da matéria) vem primeiro
    elif (p.get('carga') or {}).get(x, 0) >= 1: M_ = ES._material(x.split(':')[0]) or {}; es = [y for y in (M_.get('essencia'), M_.get('segunda')) if y]; oque = estado.nome_bem(x)
    else: sys.exit('só se põe sob o travesseiro o que você leva. Nada mudou.')
    m = pas(p); r = m['regra'].setdefault('sonho_ferro', dict(d=d))
    if d - r.get('u', -99) < 7: sys.exit('o sono ainda não voltou a ser seu: uma vez a cada 7 dias. Nada mudou.')
    _mesmo_passo(E, eu)
    if not p['corpo']['sono'] and not p['corpo']['cansaco'] and p['pv'] >= estado.pv_max(p): sys.exit('você não tem sono nenhum: o ferro só fala a quem dorme. Nada mudou.')
    if not es: sys.exit('isto não tem essência: não há o que sonhar com ele. Nada mudou.')
    feitos, por = _g('ato').passa(E, eu, 2, 'dormir', esforco='nada', dorme='cama', texto=f"{p['nome']} dorme sobre {oque}", para=False)      # acordar descansado no 1º bloco cortava o sonho
    if not _vivo(E, eu): return 'o sono acabou ali.'
    if feitos < 2: return f'o sono foi cortado: {por}. O ferro não disse nada.'
    m = pas(E['gente'][eu]); m['regra'].setdefault('sonho_ferro', dict(d=d))['u'] = d
    ap(E, 'habilidade', [poe_pas(eu, m), ['pessoa', eu, 'cansaco', 'soma', 1]], f"{p['nome']} sonha com {oque}", quem=[eu])
    e = es[0]; TE = _g('tabelas_essencias'); viz = estado.sorte(E, f'passivas|sonho|{eu}').choice(ES.vizinhas(e))
    par = sorted([e, viz])
    return f"No sonho, duas: {ES.nome(par[0])} e {ES.nome(par[1])}. Uma é a de {oque}." + (' Por baixo há uma segunda voz, que o sonho não diz.' if len(es) > 1 else '')


# ---------- a loja ----------
def _loja_de(E, eu):
    m = _g('mercado'); p = m._vivo(E, eu); return m, p, p['lugar'], m._loja(E, p['lugar'])


def c_troca(E, eu, pos, op):
    p = E['gente'][eu]
    if not tem(E, p, 'troca_palma'): sys.exit('você não tem a palma para isso: venda por prata. Nada mudou.')
    if len(pos) != 2: sys.exit('uso: troca ITEM BEM. Nada mudou.')
    iid, bem = pos; _mesmo_passo(E, eu); M_, p, lid, l = _loja_de(E, eu)
    it = E['itens']['itens'].get(iid)
    if not it or it.get('dono') != eu or it.get('uso'): sys.exit('você não tem essa peça solta para pôr no balcão. Nada mudou.')
    _g('unica_gente').vendavel(E, eu, iid, lid)
    m = pas(p); r = m['regra'].setdefault('troca_palma', dict(d=_hoje(E)))
    if _hoje(E) - (r.get('praca') or {}).get(lid, -99) < 7: sys.exit('uma peça por praça a cada 7 dias. Nada mudou.')
    preco = M_.preco(E, lid, bem); tem_ = (l.get('estoque') or {}).get(bem, 0)
    if not preco or tem_ < 1: sys.exit(f'{l["nome"]} não tem isso para dar. Nada mudou.')
    n = min(int(tem_), int(M_.paga_peca(E, eu, it, lid) * 1.15 / preco))
    if n < 1: sys.exit('o que a peça vale não paga uma unidade disso. Nada mudou.')
    vale = int(M_.paga_peca(E, eu, it, lid) * 1.15 / preco)
    if not _dito(E, eu, 'troca', iid, bem, lid, n): return f"{l['nome']} dá {n} de {estado.nome_bem(bem)} por {it['nome']}" + (f' (vale {vale}, e a loja não tem mais que isso)' if n < vale else '') + '. Nada mudou ainda: o mesmo comando, outra vez, fecha.'
    m = pas(p); m.pop('dito', None); r = m['regra']['troca_palma'] = m['regra'].get('troca_palma') or dict(d=_hoje(E)); r.setdefault('praca', {})[lid] = _hoje(E)
    ap(E, 'venda', [['item', iid, 'dono', 'poe', None], ['item', iid, 'onde', 'poe', lid], M_.ocupa_balcao(E, lid, it), ['estoque', lid, bem, 'soma', -n], ['pessoa', eu, f'carga.{bem}', 'soma', n], poe_pas(eu, m)],
       f"{p['nome']} troca {it['nome']} por bens em {l['nome']}", quem=[eu], onde=lid)
    return f"{it['nome']} fica no balcão; você leva {n} de {estado.nome_bem(bem)}."


def c_fia(E, eu, pos, op):
    p = E['gente'][eu]
    if not tem(E, p, 'palavra_vale'): sys.exit('ainda não há praça que fie a você. Nada mudou.')
    if len(pos) != 2 or not pos[1].isdigit() or int(pos[1]) < 1: sys.exit('uso: fia BEM N. Nada mudou.')
    bem, n = pos[0], int(pos[1]); _mesmo_passo(E, eu); M_, p, lid, l = _loja_de(E, eu); m = pas(p)
    if m.get('fiado'): sys.exit('pague primeiro o que já fiou (`fia` de novo só depois). Nada mudou.')
    preco = M_.preco(E, lid, bem); tem_ = (l.get('estoque') or {}).get(bem, 0)
    if not preco or tem_ < n: sys.exit('a loja não tem isso, ou não tanto. Nada mudou.')
    total = max(1, math.ceil(preco * n * 1.1))
    teto = 120 if tem(E, p, 'palavra_vale') >= 3 else 60
    if total > teto: sys.exit(f'fiado vai até {teto} de prata. Nada mudou.')
    m['fiado'] = dict(lid=lid, n=total, ate=_hoje(E) + 28)
    ap(E, 'venda', [['estoque', lid, bem, 'soma', -n], ['pessoa', eu, f'carga.{bem}', 'soma', n], poe_pas(eu, m)], f"{p['nome']} leva fiado em {l['nome']}", quem=[eu], onde=lid)
    return f"Leva {n} de {estado.nome_bem(bem)} fiado: {total} de prata até o Dia {m['fiado']['ate']} (paga sozinho na virada, se você tiver)."


# ---------- a estrada e a rua ----------
def _sol(E):
    """o bloco (contado do começo do mundo) em que o próximo sol nasce"""
    x = estado.agora(E); B = estado.M.BLOCOS_DIA; escuro = estado.M.ESCUROS
    while x % B not in escuro: x += 1
    while x % B in escuro: x += 1
    return x


def c_senta(E, eu, pos, op):
    p = E['gente'][eu]; v = copy.deepcopy(((p.get('marca') or {}).get('viagem')) or {}); enc = v.get('encontro') or {}
    if v.get('fase') != 'encontro' or not enc.get('lei') or not tem(E, p, 'lei_fogo'): sys.exit('não há com quem partir o pão. Nada mudou.')
    n = enc.get('n') or 1; comida = (p.get('carga') or {}).get('comida', 0)
    if comida < n: sys.exit(f'são {n}, e você leva {int(comida)} de comida. Nada mudou.')
    viagem = _g('viagem'); v.update(fase='anda', encontro=None, lei_ate=_sol(E)); ef = [['pessoa', eu, 'carga.comida', 'soma', -n]]
    r = estado.sorte(E, f'passivas|senta|{eu}|{v.get("estrada")}')
    if r.random() < .4:
        R = dict(oc(E).get('passivas/estrada') or {}); R[v['estrada']] = _hoje(E) + 28; ef.append(poe('passivas/estrada', R))
    frase = verdade(E, E['lugares'][v['estrada']]['ponta'][0], r)
    viagem._marca(E, eu, v, f"{p['nome']} senta à fogueira com quem veio roubá-lo", mais=ef)
    return f"Comem. Antes de ir, contam: {frase}.\nAté o sol, gente nenhuma levanta a mão contra você: `viagem.py acampa N` dorme o resto da noite, `viagem.py segue` anda."


def c_julga(E, eu, pos, op):
    p = E['gente'][eu]
    if not tem(E, p, 'fiel_balanca'): sys.exit('ninguém aceita a sua sentença sem disputa. Nada mudou.')
    if len(pos) != 2 or pos[1] not in ('a', 'b'): sys.exit('uso: julga LUGAR a|b. Nada mudou.')
    lid, lado = pos; _mesmo_passo(E, eu)
    if lid != p['lugar']: sys.exit('julga-se onde se está. Nada mudou.')
    alma = _g('alma'); r = oc(E).get(f'novelo/{lid}')
    if not r: sys.exit('não há nó na rua aqui. Nada mudou.')
    N = next((n for n in alma.novelos(E, lid) if n['k'] == r.get('k')), None)
    if not N: sys.exit('não há nó na rua aqui. Nada mudou.')
    m = pas(p); reg = m['regra'].setdefault('fiel_balanca', dict(d=_hoje(E)))
    pr = next((k for k, ks in TP.PRINCIPIO.items() if N['k'] in ks), None); leis = reg.setdefault('leis', {}); perde = False
    if pr:
        if pr in leis and leis[pr] != lado:
            perde = True
            if not _dito(E, eu, 'julga', lid, N['k'], lado): return f"Você já julgou um caso pelo mesmo motivo ({pr}), e do outro jeito. Se julgar assim, ninguém volta a pedir a sua sentença: perde {TP.NOMES['fiel_balanca']}. Nada mudou ainda: o mesmo comando, outra vez, julga."
        leis.setdefault(pr, lado)
    fim = list(oc(E).get(f'alma/novelo_fim/{lid}') or []) + [N['k']]
    ef = [poe(f'novelo/{lid}', None), poe(f'alma/novelo_fim/{lid}', fim), poe_pas(eu, m)]
    A, B = N['papeis'].get('A'), N['papeis'].get('B')
    ganha, perde_ = (A, B) if lado == 'a' else (B, A)
    if _vivo(E, ganha): ef += _g('gente').lembra(E, ganha, eu, 'julgou por mim', 2)
    if _vivo(E, perde_): ef += _g('gente').lembra(E, perde_, eu, 'julgou contra mim', -2)
    if perde: m.pop('dito', None); m['regra'].pop('fiel_balanca'); m['largou']['fiel_balanca'] = _hoje(E)
    ap(E, 'noticia', ef, f"{p['nome']} dá a sentença, e a rua aceita", quem=[eu], onde=lid)
    return 'A sentença é aceita na hora.' + (' Mas você já julgou o contrário pelo mesmo motivo: ninguém volta a pedir a sua sentença (perdeu o Fiel da Balança).' if perde else (' Agora é lei sua: o mesmo motivo tem de sair igual.' if pr else ''))


def c_volto(E, eu, pos, op):
    p = E['gente'][eu]
    if (tem(E, p, 'palavra_vale') or 0) < 2: sys.exit('a sua palavra ainda não basta para isso. Nada mudou.')
    m = pas(p); d = _hoje(E)
    if d - m.get('volto', -999) < estado.M.ESTACAO: sys.exit('uma vez por estação. Nada mudou.')
    v = copy.deepcopy(((p.get('marca') or {}).get('viagem')) or {}); enc = v.get('encontro') or {}
    if v.get('fase') != 'encontro' or enc.get('tipo') != 'bando' or enc.get('desafeto'): sys.exit('não há quem segure você agora. Nada mudou.')
    m['volto'] = d; v.update(fase='anda', encontro=None); viagem = _g('viagem')
    viagem._marca(E, eu, v, f"{p['nome']} dá a palavra de que volta, e passa", mais=[poe_pas(eu, m)])
    return 'Deixam passar: a sua palavra basta.\n' + viagem.anda(E, eu)


def c_boca(E, eu, pos, op):
    p = E['gente'][eu]
    if (tem(E, p, 'olho_fundo') or 0) < 2: sys.exit('você não sabe de outra saída. Nada mudou.')
    ms = _g('masmorra')
    if ms.vai_com(p): sys.exit('nesta descida quem manda é outra pessoa. Nada mudou.')
    if not ms.descida(p): sys.exit('é preciso estar numa descida, lá embaixo. Nada mudou.')
    _, d = ms._minha(E, eu)
    if d.get('fase') != 'anda': sys.exit('agora não se acha saída: resolva o que está na frente. Nada mudou.')
    m = pas(p)
    desta = [d.get('masmorra'), d.get('desde')]      # esta descida, e não a masmorra: outro dia, outra vez
    if m.get('boca') == desta: sys.exit('já usou nesta descida. Nada mudou.')
    m['boca'] = desta; d['sala'] = estado.boca(E, d)
    ap(E, 'masmorra', [['pessoa', eu, 'marca.masmorra', 'poe', d], poe_pas(eu, m)], f"{p['nome']} acha outra boca", quem=[eu])
    R = ms.sair(E, eu)
    return 'Você sabe de uma fresta que leva para fora.\n' + str(R.get('texto', R) if isinstance(R, dict) else R)


def c_corpo(E, eu, pos, op):
    p = E['gente'][eu]; m = pas(p)
    if len(pos) != 1: sys.exit('uso: corpo ESSÊNCIA. Nada mudou.')
    es = pos[0]; donas = [K for K, v in m['vida'].items() if K in TP.VIDA and (v.get('g') or 0) - (v.get('z') or 0) >= 3 and TP.VIDA[K]['essencia'] == es]
    if not donas: sys.exit('o seu corpo não tem essa voz. Nada mudou.')
    if _hoje(E) - m.get('corpo_d', -99) < 28: sys.exit('o corpo só muda de voz de 28 em 28 dias. Nada mudou.')
    m['corpo'] = es; m['corpo_d'] = _hoje(E); ap(E, 'habilidade', [poe_pas(eu, m)], f"{p['nome']}: o corpo muda de voz", quem=[eu])
    return f'O corpo passa a falar de {es}.'


def c_perde(E, eu, pos, op):
    m = pas(E['gente'][eu]); e = m.get('escolhe') or {}
    if len(pos) != 1 or e.get('t') != 'perda' or pos[0] not in (e.get('L') or []): sys.exit('não há nada sendo cobrado com esse nome. Nada mudou.')
    return cobra(E, eu, pos[0])


def c_aceita(E, eu, pos, op):
    if len(pos) != 1 or not PR: sys.exit('uso: aceita K. Nada mudou.')
    K = pos[0]
    if K not in TP.RENDE_K or K not in (oc(E).get('passivas/ordem') or {}): sys.exit('ninguém ofereceu isso a você. Nada mudou.')
    por = fechada(E['gente'][eu], K) or _g('arvore').cabe(E['gente'][eu], ['renda'])
    if por: sys.exit(f'{por}. Nada mudou.' if isinstance(por, str) else 'não cabe. Nada mudou.')
    return PR.aceita(E, eu, K, op)


# ---------- o que se vê ----------
def _passo(v, passos):
    g = v.get('g', 0)
    if g >= 3: return 'no fim'
    a = v.get('n', 0) / passos[g]
    return 'longe' if a < .34 else 'a meio' if a < .67 else 'perto'


def ver_linhas(E, eu, pid):
    p = E['gente'][pid]; m = pas(p); L = []
    if pid != eu:
        L.append(f"{p['nome']}: o que se vê.")
        for K in dict.fromkeys(list(da_gente(E, p)) + list(m['regra'])):
            if K in TP.REGRA: L.append(f"- ? {TP.REGRA[K]['sinal']}")
        return L + list(_pr('ver', E, pid, vazio=[]) or [])
    ab = _g('arvore'); L.append(f"O que vale sempre: {ab.habs_ocupam(p, True)} de {ab.vagas(p, True)}.")
    for K, r in m['regra'].items():
        if K in TP.REGRA:
            R = TP.REGRA[K]; dorme = ' (dorme: o que você veste é o contrário)' if _oposta_vestida(E, p, K) else f" (calado até o Dia {r['sem_ate']}: {CALOU.get(K, 'por ora')})" if _calada(E, m, K) else ''
            L.append(f"- {R['nome']}{dorme}: {R['faz']}. Custa: {R['custa']}. " + ('Está saindo.' if K in m['saindo'] else f'`passivas.py larga {K}`'))
    if sum(1 for K in TP.AGUENTA if tem(E, p, K)) > 1: L.append('- numa luta, só um dos jeitos de aguentar age: o primeiro que a cena pedir.')
    for K, v in m['vida'].items():
        if K not in TP.VIDA: continue
        T = TP.VIDA[K]; g = v.get('g', 0); z = v.get('z', 0)
        if g: L.append(f"- {T['nome']} (grau {g - z}{', dormindo' if z else ''}): {T['g'][g - 1]}. Custa: {T['custa'][g - 1]}. Adiante: ? ({_passo(v, T['passos'])})")
        elif v.get('sinal'): L.append(f"- ? {FRASE_SINAL[K]} ({_passo(v, T['passos'])})")
    for K, n in m['visto'].items():
        if K in TP.REGRA and K not in m['regra']: L.append(f"- ? {TP.REGRA[K]['sinal']}" + (f" (visto {n[0]} vezes: `passivas.py copia {K} de=PESSOA`{f'; com quem ensina, na hora: `passivas.py aprende {K} de=PESSOA`' if TP.REGRA[K]['ganha'].get('mestre') else ''}{'; ou ' + TP.REGRA[K]['ganha']['come'] + f': `passivas.py aprende {K}`' if TP.REGRA[K]['ganha'].get('come') else ''})" if n[0] >= 3 else ''))
    for K in m['feito']:
        if K in TP.REGRA and K not in m['regra']: L.append(f"- aconteceu, e ficou: {TP.REGRA[K]['nome']}? " + (f"({x})" if (x := _porque_nao(E, eu, K)) else f"(`passivas.py aprende {K}`)"))
    for k, d in m['perdeu'].items(): L.append(f"- perdido: {TP.PERDAS[k]['nome']} (Dia {d}).")
    if m.get('escolhe'): L.append('- a barganha espera (quem não escolhe hoje perde a primeira): ' + ' · '.join(f"{TP.PERDAS[k]['nome']}, {TP.PERDAS[k]['faz']}: `passivas.py perde {k}`" for k in m['escolhe']['L']))
    if m.get('fiado'): L.append(f"- fiado: {m['fiado']['n']} de prata até o Dia {m['fiado']['ate']}.")
    L += list(_pr('ver', E, pid, vazio=[]) or [])
    r = renda(p); tenho = set(m['regra']) | {x for x in TP.RENDE_K if isinstance(r.get(x), dict)}
    L.append('As portas: ' + ' · '.join(f"{q} {TP.NOMES[a]} / {TP.NOMES[b]}" + (f" (fechado: {TP.NOMES[b if a in tenho else a]})" if a in tenho or b in tenho else '') for q, a, b in TP.PORTAS.values() if _oferecida(E, a, b, tenho)))
    if L[-1] == 'As portas: ': L.pop()
    return L


def _oferecida(E, a, b, tenho): R = oc(E).get('passivas/ordem') or {}; return a in tenho or b in tenho or a in R or b in R


def c_ver(E, eu, pos, op):
    pid = pos[0] if pos else eu
    if pid != eu: _gente_aqui(E, eu, pid)
    return '\n'.join(ver_linhas(E, eu, pid))


def c_repara(E, eu, pos, op):
    if len(pos) != 1: sys.exit('uso: repara PESSOA. Nada mudou.')
    _mesmo_passo(E, eu); q = _gente_aqui(E, eu, pos[0]); p = E['gente'][eu]
    _g('ato').passa(E, eu, 1, 'descansar', esforco='nada', texto=f"{p['nome']} repara em {q['nome']}")
    m = pas(E['gente'][eu]); d = _hoje(E); q = E['gente'][pos[0]]
    for K in list(da_gente(E, q)) + list(pas(q)['regra']):
        if K in TP.REGRA:
            v = m['visto'].get(K) or [0, 0]
            if v[1] != d: m['visto'][K] = [v[0] + 1, d]
    if _vivo(E, eu): ap_s(E, 'habilidade', [poe_pas(eu, m)], f"{p['nome']} guarda o que viu", quem=[eu])
    tratos = [f"- um trato dela: {TP.NOMES[K]} (`passivas.py mexe {pos[0]} k={K}`: três vezes, com 28 dias entre elas, 1 bloco cada; de cada vez pode ficar sabendo que foi você)" for K in _pr('combinado_de', E, pos[0], vazio={}) if K in _pr('mexiveis', vazio=())]
    return '\n'.join(ver_linhas(E, eu, pos[0]) + [_a(q, x.replace('dela', 'dele')) for x in tratos])


COMANDOS = dict(ver=c_ver, repara=c_repara, aceita=c_aceita, aprende=c_aprende, copia=c_copia, larga=c_larga, pendura=c_pendura, mete=c_mete, travesseiro=c_travesseiro, troca=c_troca, fia=c_fia,
                senta=c_senta, julga=c_julga, volto=c_volto, boca=c_boca, corpo=c_corpo, perde=c_perde)


def _todos_os_comandos():
    d = dict((k, v) for k, v in (getattr(PR, 'COMANDOS', {}) or {}).items() if k != 'larga_k'); d.update(COMANDOS); return d


@G.na_tela
def comando(a):
    a = list(a)
    if not a: print(__doc__); return
    cmd, resto = a[0], a[1:]
    pos = [x for x in resto if '=' not in x]; op = dict(x.split('=', 1) for x in resto if '=' in x)
    E = estado.carrega(); C = _todos_os_comandos()
    if not G.vale(E): sys.exit('isso ainda não existe neste mundo. Nada mudou.')
    if cmd not in C: sys.exit(f'não há esse comando: {", ".join(sorted(C))}. Nada mudou.')
    pos = _g('sombra').palavras('passivas', [cmd] + pos, op)[1:]      # a palavra e a opção que o comando não conhece recusam aqui (tabelas_palavras.py)
    if cmd == 'vira' and 'sim' in pos: pos.remove('sim'); op['sim'] = '1'      # `sim` e `sim=1` valem o mesmo
    eu = estado.eu(E)
    if not eu or not _vivo(E, eu): sys.exit('não há personagem vivo em jogo. Nada mudou.')
    try: out = C[cmd](E, eu, pos, op)
    except SystemExit as nao:      # a recusa que vem de outro módulo termina como as desta área: nada foi gravado
        t = nao.code if isinstance(nao.code, str) else ''
        if not t or t.rstrip().endswith('Nada mudou.'): raise
        sys.exit(t.rstrip().rstrip('.') + '. Nada mudou.')
    estado.grava(E); print(out)


# ================= a entrada =================
def _segredo():
    import tabelas_segredo as S
    return getattr(S, 'PASSIVAS', {}) or {}


def efeitos_entrada(E):
    """[(tipo, ef, texto, lugar)]: a regra em até 14 pessoas vivas, o dono antigo da cadeira de cada taverna e quem já existe. Nada na ficha do jogador, nem prata, nem relógio"""
    S = _segredo(); out = []; usados = set(); vivos = sorted(k for k, q in E['gente'].items() if q.get('estado') == 'vivo' and not q.get('jogador') and k != 'eu_3')
    dono = S.get('REGRA') or {}
    for K, quem in sorted(dono.items() if isinstance(dono, dict) else []):
        if K not in TP.REGRA: continue
        r = estado.sorte_fixa(E, f'passivas|regra|{K}')
        cand = [quem] if isinstance(quem, str) else list(quem or [])
        pid = r.choice(cand) if len(cand) > 1 else cand[0] if cand else None
        if pid not in vivos or pid in usados:
            papeis = (TP.REGRA[K]['ganha'].get('mestre') or {}).get('papel') or ()
            prox = [k for k in vivos if k not in usados and E['gente'][k].get('papel') in papeis] or [k for k in vivos if k not in usados]
            pid = r.choice(prox) if prox else None
        if not pid: continue
        usados.add(pid); m = pas(E['gente'][pid]); m['regra'][K] = dict(d=_hoje(E), de='entrada')
        out.append(('entrada', [poe_pas(pid, m)], f"(segredo do Mestre) {E['gente'][pid]['nome']} já sabe um jeito", E['gente'][pid]['lugar']))
    cad = S.get('CADEIRA') or {}; C = {}
    for tav in sorted(k for k, q in E['gente'].items() if q.get('estado') == 'vivo' and q.get('papel') == 'taverneiro'):
        d = cad.get(tav) if isinstance(cad, dict) else None
        if d not in vivos:
            L = [k for k in vivos if k != tav and E['gente'][k]['lugar'] == E['gente'][tav]['lugar']]
            d = estado.sorte_fixa(E, f'passivas|cadeira|{tav}').choice(L) if L else None
        C[tav] = d
    out.append(('entrada', [poe('passivas/cadeiras', C), poe('passivas/gente', sorted(E['gente']))], '(segredo do Mestre) as cadeiras das tavernas têm dono', None))
    return out


# ================= a virada, a mesa =================
def virada(E):
    if not G.vale(E): return []
    eu, meus = _dos_meus(E); L = []; d = _hoje(E)
    if eu:
        for pid in meus: _passado(E, eu, pid)
        for pid in [eu] + [k for k in E['gente'] if k != eu and any(((E['gente'][k].get('marca') or {}).get('passivas') or {}).get(c) for c in ('vida', 'aberta')) and _vivo(E, k)]:
            if not _vivo(E, pid): continue
            _sarou(E, pid); r = sobe(E, eu, pid)
            if pid == eu: L += r
        _prazos(E, eu, L)
    _nascidos(E)
    _pr('virada', E)
    _oferecer(E)
    for x in L: _nota(E, x)
    return []


def _sarou(E, pid):
    """a ferida de luta que fechou vira conta da Cicatriz, com a causa e a parte dela (de cada parte, a mais velha sara primeiro)"""
    p = E['gente'][pid]; m = pas(p); d = _hoje(E); ficam = []
    if not m['aberta']: return
    falta = {}
    for f in p.get('feridas') or []: falta[f['parte']] = falta.get(f['parte'], 0) + 1
    for x in reversed(m['aberta']):
        if falta.get(x[0], 0) > 0: falta[x[0]] -= 1; ficam.insert(0, x)
    if len(ficam) == len(m['aberta']): return
    v = m['vida'].setdefault('cicatriz', dict(n=0, g=0, u=None, z=0)); resto = list(ficam)
    for x in m['aberta']:
        if x in resto: resto.remove(x); continue
        v['n'] += 1; v['u'] = d; al = [y for y in v.get('alvo') or [] if y != [x[3], x[0]]]; v['alvo'] = (al + [[x[3], x[0]]])[-3:]
    m['aberta'] = ficam; ap_s(E, 'habilidade', [poe_pas(pid, m)], f"{p['nome']}: uma ferida fechou", quem=[pid])


def _prazos(E, eu, L):
    p = E['gente'][eu]; m = pas(p); d = _hoje(E); antes = copy.deepcopy(m); efs = []
    if (m.get('escolhe') or {}).get('t') == 'perda' and d > m['escolhe']['d']:
        cobra(E, eu, m['escolhe']['L'][0]); p = E['gente'][eu]; m = pas(p); antes = copy.deepcopy(m)
    for K, dia in list(m['saindo'].items()):
        if d - dia >= 7: m['saindo'].pop(K); m['regra'].pop(K, None); m['largou'][K] = d; L.append(f"{TP.NOMES[K]} ficou para trás")
    f = m.get('fiado')
    if f and d >= f['ate'] and (not f.get('venceu') or (p.get('moedas') or 0) >= f['n']):
        lid = f['lid']
        if (p.get('moedas') or 0) >= f['n']:
            efs += [['pessoa', eu, 'moedas', 'soma', -f['n']], ['estoque', lid, 'prata', 'soma', f['n']]]; m.pop('fiado'); f.get('venceu') or conta_dia(m, 'palavra_vale', d); L.append(f"o fiado se pagou ({f['n']} de prata)")
        elif d > f['ate'] and not f.get('venceu'):
            tem_ = max(0, int(p.get('moedas') or 0))      # leva o que há; o resto continua devido
            if tem_: efs += [['pessoa', eu, 'moedas', 'soma', -tem_], ['estoque', lid, 'prata', 'soma', tem_]]; f['n'] -= tem_
            f['venceu'] = True; v = m['vida'].get('palavra_vale')
            if v and v.get('g'): v['g'] -= 1; v['n'] = TP.VIDA['palavra_vale']['passos'][v['g'] - 1] if v['g'] else 0
            L.append(f"o fiado venceu: a praça levou {tem_} de prata, e faltam {f['n']}")
    if m.get('meteu') and m['meteu'].get('o') not in (E['itens'].get('obras') or {}): m.pop('meteu')      # a obra foi largada: não há o que cobrar
    if m != antes: efs.append(poe_pas(eu, m))
    for c, r in list(m['regra'].items()):
        for k, q in list((r.get('veios') or {}).items() if c == 'deixa_um' else []):
            lid, _, bem = k.partition('@')
            dias = {2: 60, 3: 182, 4: 364}.get(_cat_veio(bem))
            if dias and d - q >= dias and lid in E['lugares']:
                campo = 'coleta' if ':' in bem else 'veios'      # o veio volta para onde saiu
                if (E['lugares'][lid].get(campo) or {}).get(bem, 0) < 2: efs.append(['lugar', lid, f'{campo}.{bem}', 'soma', 1])
                r['veios'].pop(k)
                if poe_pas(eu, m) not in efs: efs.append(poe_pas(eu, m))
    ofert = [k for k, q in E['gente'].items() if k != eu and any(x.get('de') == eu and x.get('o_que') == 'fez o que ninguém fazia' for x in q.get('memoria') or [])]
    if ofert and 'fiel_balanca' not in m['regra'] and 'fiel_balanca' not in m['feito']:
        m['feito']['fiel_balanca'] = d; efs = [e for e in efs if e[2] != 'marca.passivas'] + [poe_pas(eu, m)]; L.append('você acabou um nó pelo terceiro caminho, e há quem queira a sua sentença')
    if efs: ap_s(E, 'habilidade', efs, f"{p['nome']}: os dias passam", quem=[eu])


def _nascidos(E):
    R = oc(E).get('passivas/gente')
    if R is None: return
    novos = sorted(k for k in E['gente'] if k not in set(R))
    if not novos: return
    efs = [poe('passivas/gente', sorted(set(R) | set(novos)))]
    for k in novos:
        r = estado.sorte_fixa(E, f'passivas|nasce|{k}')
        if _vivo(E, k) and not E['gente'][k].get('jogador') and r.randrange(25) == 0:
            papel = E['gente'][k].get('papel'); L = sorted(K for K, x in TP.REGRA.items() if papel in ((x['ganha'].get('mestre') or {}).get('papel') or ()))
            if L: m = pas(E['gente'][k]); m['regra'][r.choice(L)] = dict(d=_hoje(E), de='berço'); efs.append(poe_pas(k, m))
    ap_s(E, 'habilidade', efs, '(segredo do Mestre) gente nova no mundo')


def _oferecer(E):
    eu = estado.eu(E)
    if not eu or not _vivo(E, eu): return
    for K, de, texto, custa, fecha in _pr('nasce', E, eu, vazio=[]) or []:
        if oferta(E, K, de, texto, custa, fecha): break


def mesa(E):
    if not G.vale(E): return []
    eu = estado.eu(E)
    if not eu or not _vivo(E, eu): return []
    p = E['gente'][eu]; m = pas(p); C = []
    if m.get('escolhe'): C.append((99, 'A barganha cobra: `passivas.py perde ' + m['escolhe']['L'][0] + '`'))
    v = (p.get('marca') or {}).get('viagem') or {}
    if v.get('fase') == 'encontro' and no_encontro(E, eu, v): C.append((90, no_encontro(E, eu, v)))
    for K in m['feito']:
        if K in TP.REGRA and K not in m['regra'] and not _porque_nao(E, eu, K): C.append((60, f"Aconteceu, e ficou: {TP.REGRA[K]['nome']}? `passivas.py aprende {K}`"))
    r = m['regra'].get('erro_guardado')
    if r and _na_parede(E, eu, r): C.append((30, 'Há um erro na parede esperando a irmã.'))
    C += list(_pr('candidatas', E, eu, vazio=[]) or [])
    if not C: return []
    t = max(C, key=lambda x: x[0])[1]; mais = f' (e mais {len(C) - 1}: `passivas.py ver`)' if len(C) > 1 else ''; cabe = 228 - len(mais.encode())
    if len(t.encode()) > cabe: mais = mais or ' (`passivas.py ver`)'; t = t.encode()[:225 - len(mais.encode())].decode('utf-8', 'ignore').rstrip() + '…'
    return ['- ' + t + mais]


def voce(E):
    if not G.vale(E): return []
    eu = estado.eu(E)
    if not eu or not _vivo(E, eu): return []
    p = E['gente'][eu]; m = pas(p); n = [TP.NOMES[K] for K in m['regra'] if K in TP.NOMES] + [f"{TP.NOMES[K]} {v['g'] - v.get('z', 0)}" for K, v in m['vida'].items() if K in TP.NOMES and v.get('g', 0) - v.get('z', 0) > 0]
    return ['Passivas: ' + ', '.join(n) + ' (`passivas.py ver`)'] if n else []


def retomar(E):
    if not G.vale(E): return []
    eu = estado.eu(E)
    if not eu or not _vivo(E, eu): return []
    m = pas(E['gente'][eu])
    return ['Passivas: a barganha espera a escolha (`passivas.py perde CHAVE`).'] if m.get('escolhe') else []


def so_mestre(E):
    if not G.vale(E): return []
    L = [f"- {q['nome']}: " + ', '.join(TP.NOMES.get(K, K) for K in ((q.get('marca') or {}).get('passivas') or {}).get('regra') or {}) for k, q in E['gente'].items()
         if q.get('estado') == 'vivo' and ((q.get('marca') or {}).get('passivas') or {}).get('regra') and not q.get('jogador')]
    L += list(_pr('mestre', E, vazio=[]) or [])
    return (['Passivas que a gente já tem:'] + L) if L else []


@G.em('gente.ver', 80)
def _ver_gente(E, pid):
    if not G.vale(E) or not _vivo(E, pid): return []
    s = [TP.REGRA[K]['sinal'] for K in list(da_gente(E, E['gente'][pid])) + list(pas(E['gente'][pid])['regra']) if K in TP.REGRA]
    return [f'Um jeito: {s[0]}'] if s else []


if __name__ == '__main__':
    import passivas; passivas.comando(sys.argv[1:])
