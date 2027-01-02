"""ramos_altar.py — (variedade, área 10, terceira leva) chave (Chave de Casa, sem Telhado) e altar (Altar, Adro).
Carregado no fim de ramos.py: pendura os próprios pontos e traz COMANDOS. Os números: tabelas_ramos_altar.py."""
import sys, secrets

import estado
import ganchos as G
import tabelas_ramos as TR
import tabelas_ramos_altar as TA
import ramos_mundo as RM


def R():
    import ramos; return ramos


# ================= o miúdo =================
def hoje(E): return E['relogio']['dia']
def _g(E, k): return E['gente'].get(k) or {}
def _marca(E, k): return _g(E, k).get('marca') or {}
def _vivo(E, k): return _g(E, k).get('estado') == 'vivo'
def _nm(E, k): return _g(E, k).get('nome') or str(k)
def _oc(E, k, d=None): return R().le(E, k, d)
def _tenho(E, k, lado): return lado in R()._lados(_g(E, k))
def _nada(t): sys.exit(t.rstrip('.') + '. Nada mudou.')
def _anos(p): return p.get('idade') if isinstance(p.get('idade'), int) else 25
def _usos(E, k): return dict((_marca(E, k).get('ramo') or {}).get('usos') or {})
def _dado(n): return secrets.randbelow(n) + 1      # o dado do jogador, rolado uma vez
def _ito(E, k): import gente; return 'interdita' if gente._dela(_g(E, k)) else 'interdito'
def _santo(E, lid): return E['lugares'].get(lid, {}).get('santuario') is not None
def _op(E, a, b): import gente; return gente.opiniao(E, a, b)[0]
def _lembra(E, *a, **k): import gente; return gente.lembra(E, *a, **k)
def _cansaco(E, k): return (_g(E, k).get('corpo') or {}).get('cansaco', 0)


def _usos_ef(E, pid, ja=(), **kv):
    m = R().atual(E, pid, ja); u = dict(m.get('usos') or {}); u.update(kv); m['usos'] = u
    return R().poe_ramo(pid, m)


def _gente(E, lid, fora=()):
    """os adultos com nome que estão no lugar agora, sem o personagem"""
    return sorted(k for k, p in E['gente'].items() if p.get('lugar') == lid and p.get('estado') == 'vivo' and not p.get('jogador') and _anos(p) >= 18
                  and p.get('papel') != 'criança' and k not in fora and not estado.fora(E, k))


def _outro(E, eu, t, eu_vale=False):
    q = R()._pessoa(E, eu, t)
    if q == eu:
        if eu_vale: return q
        _nada('é com outra pessoa')
    if _anos(_g(E, q)) < 18 or _g(E, q).get('papel') == 'criança': _nada(f'{_nm(E, q)} é criança')
    if not R().aqui(E, eu, q): _nada(f'{_nm(E, q)} não está aqui')
    return q


def _pode(E, eu, k, acordado=True, preso=False):
    """tem o lado, o corpo livre e (acordado) o lado age. `preso`: o ato é justamente o de quem a guarda segura"""
    if acordado: R()._precisa(E, eu, k)
    elif not _tenho(E, eu, k): _nada(f"isso é de quem é {TR.LADOS[k]['nome']}")
    elif not R().livre(E, eu): _nada('agora não dá: há luta, estrada, caça ou descida em curso')
    if not preso and (t := __import__('sombra').tranca(E)): _nada(t.replace(' Nada mudou.', ''))
    if not preso and estado.preso_ou_sumido(E, eu): _nada('preso não dá')


def _prazo(E, u, campo, dias, o_que):
    if hoje(E) < u.get(campo, -999) + dias: _nada(f"{o_que} é a cada {dias} dias: a próxima vez é no Dia {u[campo] + dias}")


def _blocos(E, eu, n, texto):
    feitos = R()._passa(E, eu, n, 'servico', texto)
    if feitos < n: sys.exit(f'o ato parou em {feitos} de {n} blocos. Nada mudou.')


def _segura(E, eu):
    """o que a guarda tem contra ele aqui: 'bolsa' (a mão na bolsa), 'detido' (a detenção leve), ou None. A cela de verdade não conta"""
    m = _marca(E, eu).get('sombra_preso')
    if isinstance(m, dict) and m.get('onde') == _g(E, eu)['lugar']: return 'bolsa'
    x = __import__('reinos_vida')._detido(E, eu)
    return 'detido' if x and x.get('g', 1) == 1 and x.get('onde', _g(E, eu)['lugar']) == _g(E, eu)['lugar'] else None


def _larga_ef(E, eu):
    s = _segura(E, eu)
    if s == 'bolsa': return [R().pm(eu, 'sombra_preso', None)]
    if s == 'detido': v = __import__('reinos_vida'); return [R().pm(eu, 'detido', None)] + v._fecha_corda(E, v._detido(E, eu))
    return []


# ================= as portas por onde o resto do jogo pergunta =================
def nao_furta(E, pid):
    """(sombra.furta)"""
    return 'você é da Chave de Casa: não tira bolsa de ninguém por conta própria. Nada mudou.' if R().fecha(E, _g(E, pid), 'chave_casa') else None


def interditos(E): return _oc(E, 'ramos/interditos') or {}


def interdito(E, pid):
    x = interditos(E).get(pid); return x if x and x['ate'] >= hoje(E) else None


def nao_serve(E, de, para):
    """(magia_mundo.preco_servico) quem está interdito num lugar não é servido ali por quem reza e cura"""
    x = interdito(E, de)
    if x and x['onde'] == _g(E, para).get('lugar') and _g(E, para).get('papel') in TA.SERVEM: return f"{_nm(E, de)} está {_ito(E, de)} {estado.em(E, x['onde'])} até o Dia {x['ate']}: {_nm(E, para)} não lhe serve. Nada mudou."
    return None


def nao_pega(E, pid, lid):
    """(magia_mundo) a bênção dada num santuário não pega em quem é do Adro"""
    return f"bênção de santuário não pega em {_nm(E, pid)}, que é do Adro: só a dada fora dele. Nada mudou." if _santo(E, lid) and R().fecha(E, _g(E, pid), 'adro') else None


def benzeu(E, pid, lid): return RM.soma_ef(E, pid, {'bencao_ali': (lid, 1)} if _santo(E, lid) else {'bencao_na_rua': 1})


def em_asilo(E, pid):
    """(sombra.presa) o asilo corre neste lugar: a guarda espera"""
    a = _usos(E, pid).get('asilo') or {}
    return bool(a) and G.vale(E) and a.get('onde') == _g(E, pid).get('lugar') and a.get('ate', -1) >= hoje(E)


# ================= a Chave de Casa =================
def _dono(E, eu): a = R().atual(E, eu).get('alvo'); return a if a and _vivo(E, a) else None


def c_dono(E, eu, pos, op):
    if not pos: _nada('uso: ramos.py dono PESSOA | solta | segredo | larga')
    h = hoje(E); u = _usos(E, eu); q = _dono(E, eu)
    if pos[0] == 'solta':
        _pode(E, eu, 'chave_casa', preso=True)
        if not q: _nada('você não tem dono')
        if _g(E, eu)['lugar'] != _g(E, q)['lugar']: _nada(f"a palavra dele só vale {estado.em(E, _g(E, q)['lugar'])}")
        if not _segura(E, eu): _nada('a guarda não o segura aqui por coisa que um dono resolva')
        _prazo(E, u, 'soltou', TA.SOLTA_DIAS, 'a palavra do dono à guarda')
        ef = _larga_ef(E, eu) + [_usos_ef(E, eu, soltou=h)] + _lembra(E, q, eu, 'tive de falar por ele à guarda', -2)
        R().ap(E, 'servico', ef, f"{_nm(E, q)} fala à guarda por {_nm(E, eu)}", (eu, q)); return f'{_nm(E, q)} fala à guarda, e ela o larga, sem multa nem cepo. {_nm(E, q)} pensa 2 pior de você.'
    _pode(E, eu, 'chave_casa', acordado=pos[0] != 'larga')
    if pos[0] == 'larga':
        if not q: _nada('você não tem dono')
        livre = R().remate(E, eu, 'chave_casa') and not u.get('foi')
        m = R().atual(E, eu); m.update(alvo=None, usos=dict(u, caiu=h, foi=u.get('foi') or livre))
        carta = []
        if (m.get('dev') or {}).get('lado') == 'chave_casa': carta = RM.carta_ef(E, m['dev']); m['dev'] = None
        ef = carta + [R().poe_ramo(eu, m)]
        if not livre: ef = RM.quebra_ef(E, eu, 'chave_casa', f'você largou {_nm(E, q)}', ef) or ef
        R().ap(E, 'servico', ef + _lembra(E, q, eu, 'largou a minha chave', -2), f"{_nm(E, eu)} devolve a chave a {_nm(E, q)}", (eu, q))
        return f"Você devolve a chave a {_nm(E, q)}" + (', sem falta: era a sua vez.' if livre else ', e isso conta uma falta.') + f' Outro dono, só no Dia {h + TA.CAIU_DIAS}.'
    if pos[0] == 'segredo':
        if not R().remate(E, eu, 'chave_casa'): _nada('o segredo do dono é do remate')
        if not q: _nada('você não tem dono')
        import alma
        if not alma.de(E, q): _nada(f'não há o que saber de {_nm(E, q)}')
        ef = alma._pagina(E, eu, q, 'esconde')
        if not ef: _nada('isso você já sabe')
        R().ap_s(E, 'fala', ef, f"(segredo do Mestre) {_nm(E, eu)} sabe o que o dono da chave esconde", (eu,)); return alma._texto_parte(E, q, 'esconde') + '.'
    if q: _nada(f'você já serve a {_nm(E, q)}: antes, `ramos.py dono larga`')
    if h < u.get('caiu', -999) + TA.CAIU_DIAS: _nada(f"ninguém lhe confia chave antes do Dia {u['caiu'] + TA.CAIU_DIAS}")
    q = _outro(E, eu, pos[0])
    if _g(E, q).get('papel') not in TA.DONO: _nada(f"o dono é senhor, nobre, mercador ou mestre de guilda, e {_nm(E, q)} não é")
    if _op(E, q, eu) < 0: _nada(f'{_nm(E, q)} não gosta de você o bastante para lhe dar a chave')
    m = R().atual(E, eu); m['alvo'] = q; m['usos'] = dict(u, casa=_g(E, q)['lugar']); m.setdefault('prox', {})['chave_casa'] = h + 28
    R().ap(E, 'servico', [R().poe_ramo(eu, m)], f"{_nm(E, eu)} passa a servir a {_nm(E, q)}", (eu, q))
    return f"{_nm(E, q)} lhe dá a chave. A primeira ordem vem por volta do Dia {h + 28}."


def c_entra(E, eu, pos, op):
    _pode(E, eu, 'chave_casa'); import alma
    if not pos: _nada('uso: ramos.py entra PESSOA')
    d = _dono(E, eu)
    if not d: _nada('você não tem dono: `ramos.py dono PESSOA`')
    _prazo(E, _usos(E, eu), 'entrou', TA.ENTRA_DIAS, 'entrar na casa de alguém')
    q = _outro(E, eu, pos[0])
    if q == d: _nada('na casa do dono você já entra')
    if _g(E, q)['lugar'] != _g(E, d)['lugar']: _nada(f"a chave só abre {estado.em(E, _g(E, d)['lugar'])}")
    if _g(E, q).get('moedas', 0) >= _g(E, d).get('moedas', 0): _nada(f'{_nm(E, q)} tem tanto quanto o seu dono: essa porta a chave não abre')
    if not alma.de(E, q): _nada(f'não há o que achar na casa de {_nm(E, q)}')
    if not alma.de(E, q).get('segredo'): partes = ['esconde']
    else: partes = [x for x in alma.T.PISTAS if not alma.sabe_parte(E, eu, q, x)]
    if not partes or alma.sabe_parte(E, eu, q, 'esconde'): _nada(f'de {_nm(E, q)} você já sabe tudo o que a casa diz')
    _blocos(E, eu, 1, f'entra numa casa com a chave do dono')
    ef = (alma._pagina(E, eu, q, 'esconde') if partes == ['esconde'] else alma._pista(E, eu, q, partes[0])) + [_usos_ef(E, eu, entrou=hoje(E))]
    R().ap(E, 'fala', ef, f"{_nm(E, eu)} vê a casa de {_nm(E, q)} por dentro", (eu,))
    return f'Você entra e sai sem ninguém ver (1 bloco). {alma._texto_parte(E, q, partes[0])}.' + (f" Com isso, tudo se junta: {alma._texto_parte(E, q, 'esconde')}." if partes != ['esconde'] and alma.sabe_parte(E, eu, q, 'esconde') else '')


def c_pouso(E, eu, pos, op):
    import porta
    lid = _g(E, eu)['lugar']; lado = 'chave_casa' if _tenho(E, eu, 'chave_casa') else 'sem_telhado'
    _pode(E, eu, lado)
    if lado == 'chave_casa':
        de = _dono(E, eu)
        if not de or _g(E, de)['lugar'] != lid: _nada('a cama é na casa do seu dono, onde ele mora')
    else:
        _confere(E, eu)
        if not _povo(E, eu): _nada('aqui o povo ainda não lhe deve nada: anuncie, e tire')
        de = min(_gente(E, lid), key=lambda k: (_g(E, k).get('moedas', 0), k), default=None)
        if not de: _nada('não há quem o receba aqui')
    if porta._hospede(E, eu, lid): _nada('você já tem onde dormir aqui hoje')
    R().ap(E, 'servico', [porta._hospeda(E, eu, lid, 1, de)], f"{_nm(E, de)} dá cama a {_nm(E, eu)}", (eu, de)); return f'{_nm(E, de)} lhe dá cama e prato, sem prata, até amanhã.'


def _nova_ordem(E, eu, k, quem):
    """a ordem que o dever traz (uma por vez; 1 em 3 é contra alguém)"""
    s = estado.sorte(E, f'ramos|ordem|{eu}|{k}'); lid = _g(E, quem)['lugar']; alvo = None
    if s.randrange(3) == 0:
        V = [x for x in _gente(E, lid, (quem,)) if (_g(E, x).get('moedas', 0) >= 3 if k == 'chave_casa' else _op(E, x, eu) > 0)]
        if V: alvo = s.choice(V)
    if k == 'chave_casa': t = f'cobre de {_nm(E, alvo)} o que me deve, e traga' if alvo else s.choice(('leve um recado e espere a resposta', 'vigie a minha porta esta noite'))
    else: t = f'diga na porta do santuário o erro de {_nm(E, alvo)}' if alvo else s.choice(('limpe o santuário e acenda as velas', 'leve a esmola de porta em porta'))
    return dict(lado=k, de=quem, alvo=alvo, t=t, dia=hoje(E))


def c_ordem(E, eu, pos, op):
    m = R().atual(E, eu); d = m.get('dev') or {}; k = d.get('lado')
    if not any(_tenho(E, eu, x) for x in ('chave_casa', 'altar')): _nada('isso é de quem é da Chave de Casa ou do Altar')
    if k not in ('chave_casa', 'altar'): _nada('não há ordem aberta agora')
    _pode(E, eu, k, acordado=False); o = _oc(E, f'ramos/ordem/{eu}') or {}; q = d.get('quem')
    if o.get('lado') != k: _nada('não há ordem aberta agora')
    if not q or not R().aqui(E, eu, q): _nada(f'a ordem é de {_nm(E, q)}, e se cumpre onde ele está' + (f": {estado.em(E, _g(E, q)['lugar'])}" if _vivo(E, q) else ''))
    _blocos(E, eu, 2, 'cumpre a ordem'); a = o.get('alvo'); a = a if a and R().aqui(E, eu, a) else None; L = []
    ef = _lembra(E, q, eu, 'fez o que mandei', 1)
    if k == 'chave_casa':
        if a:
            n = min(TA.TIRA, _g(E, a).get('moedas', 0))
            if n: ef += [['pessoa', a, 'moedas', 'soma', -n], ['pessoa', q, 'moedas', 'soma', n]]
            ef += _lembra(E, a, eu, 'veio cobrar em nome do dono', -3); L.append(f'{_nm(E, a)} paga {n} de prata a {_nm(E, q)}, e pensa 3 pior de você.')
        n = min(TA.ORDEM_PAGA, _g(E, q).get('moedas', 0))
        if n: ef += [['pessoa', q, 'moedas', 'soma', -n], ['pessoa', eu, 'moedas', 'soma', n]]; L.append(f'{_nm(E, q)} lhe paga {n} de prata.')
    elif a: ef += _lembra(E, a, eu, 'disse o meu erro na porta do santuário', -3); L.append(f'{_nm(E, a)} ouve, e pensa 3 pior de você.')
    e2, L2 = RM.cumpre(E, eu, k, ef); ef += e2 + [R().poe(f'ramos/ordem/{eu}', None)]
    R().ap(E, 'servico', ef, f"{_nm(E, eu)} cumpre a ordem de {_nm(E, q)}", (eu, q)); return ' '.join(['Feito (2 blocos).'] + L + L2)


# ================= o sem Telhado =================
def _povo(E, eu, lid=None): return (_usos(E, eu).get('povo') or {}).get(lid or _g(E, eu)['lugar'], -1) >= hoje(E)


def _confere(E, eu):
    """o furto dito já saiu? Lê a conta que o furto deixa na marca (sombra_mao). Devolve a frase, ou None"""
    u = _usos(E, eu); a = u.get('an')
    if not a or not _tenho(E, eu, 'sem_telhado'): return None
    n = sum(x[3] for x in (_marca(E, eu).get('sombra_mao') or {}).get(a['lid']) or [] if x[2] == a['q'] and x[3] > 0 and a['d'] <= x[0] <= a['d'] + TA.ANUNCIO_PRAZO)
    if n:
        povo = {l: d for l, d in (u.get('povo') or {}).items() if d >= hoje(E)}; povo[a['lid']] = hoje(E) + TA.POVO_DIAS
        ef = [_usos_ef(E, eu, an=None, povo=povo, tirou=dict(q=a['q'], n=n, lid=a['lid']))]
        if _vivo(E, a['q']): ef.append(R().poe(f'ramos/motivo/{eu}/sem_telhado', [hoje(E), a['q'], f"o que saiu da bolsa de {_nm(E, a['q'])}"]))
        R().ap(E, 'variedade', ef, 'o que ele disse, ele fez', (eu,)); return f"O que você disse, fez: {estado.em(E, a['lid'])} o povo o esconde até o Dia {povo[a['lid']]}. Metade dos {n} de prata é de quem precisa (`ramos.py da PESSOA`)"
    if hoje(E) > a['d'] + TA.ANUNCIO_PRAZO:
        R().ap(E, 'variedade', [_usos_ef(E, eu, an=None)], 'o anúncio passou', (eu,)); return f"Passou o prazo do que você disse de {_nm(E, a['q'])}: todos viram que não fez"
    return None


def c_anuncia(E, eu, pos, op):
    _pode(E, eu, 'sem_telhado'); _confere(E, eu)
    if not pos: _nada('uso: ramos.py anuncia PESSOA')
    u = _usos(E, eu); h = hoje(E); _prazo(E, u, 'disse', TA.ANUNCIO_DIAS, 'dizer em voz alta')
    q = _outro(E, eu, pos[0]); lid = _g(E, eu)['lugar']
    if _g(E, q).get('moedas', 0) < TA.ANUNCIO_DE: _nada(f'{_nm(E, q)} tem pouco: isso só se diz contra quem tem {TA.ANUNCIO_DE} de prata ou mais')
    import noticias
    ef = [_usos_ef(E, eu, disse=h, an=dict(q=q, d=h, lid=lid))] + _lembra(E, q, eu, 'disse na praça que ia me roubar', -1); ef += noticias.nova(E, lid, f"{_nm(E, eu)} disse na praça que vai tirar de {_nm(E, q)}", 1, ('crime',), ja=ef, quem=eu)
    R().ap(E, 'fala', ef, f"{_nm(E, eu)} diz em voz alta de quem vai tirar", (eu, q))
    return f"Dito, e ouvido. Você tem até o Dia {h + TA.ANUNCIO_PRAZO} (`manha.py furtar {q}`); enquanto isso, todo furto seu é mais difícil ({TA.ANUNCIO_PENA})."


@G.em('manha.mais', 57)
def _mais(E, p, teste):
    if teste != 'furto' or not G.vale(E) or not p.get('jogador'): return 0
    a = ((((p.get('marca') or {}).get('ramo') or {}).get('usos')) or {}).get('an')
    return TA.ANUNCIO_PENA if a and hoje(E) <= a['d'] + TA.ANUNCIO_PRAZO and not any(x[2] == a['q'] and x[0] >= a['d'] and x[3] > 0 for x in ((p.get('marca') or {}).get('sombra_mao') or {}).get(a['lid']) or []) else 0


def c_some(E, eu, pos, op):
    _pode(E, eu, 'sem_telhado', preso=True); _confere(E, eu); u = _usos(E, eu)
    if not _povo(E, eu): _nada('aqui o povo ainda não lhe deve nada')
    if not _segura(E, eu): _nada('a guarda não o segura aqui por coisa de que o povo possa tirá-lo')
    _prazo(E, u, 'soltou', TA.SOLTA_DIAS, 'sumir no meio do povo')
    R().ap(E, 'servico', _larga_ef(E, eu) + [_usos_ef(E, eu, soltou=hoje(E))], f"{_nm(E, eu)} some no meio do povo", (eu,)); return 'Uma porta se abre, três pessoas entram na frente, e a guarda perde você de vista. Sem multa nem cepo.'


def c_da(E, eu, pos, op):
    _pode(E, eu, 'sem_telhado', acordado=False); _confere(E, eu)
    if not pos: _nada('uso: ramos.py da PESSOA')
    t = _usos(E, eu).get('tirou')
    if not t or t.get('deu'): _nada('não há o que repartir: o dever é do que você anunciou e tirou')
    q = _outro(E, eu, pos[0]); n = -(-t['n'] // 2)
    if q == t['q']: _nada('foi dessa bolsa que saiu')
    if _g(E, q).get('moedas', 0) >= TA.POBRE: _nada(f'{_nm(E, q)} não precisa: tem {TA.POBRE} de prata ou mais')
    if _g(E, eu).get('moedas', 0) < n: _nada(f'metade são {n} de prata, e você tem {_g(E, eu).get("moedas", 0)}')
    achou = _dado(TA.ACHADO) == 1 and _vivo(E, t['q']); dest = t['q'] if achou else q
    ef = [['pessoa', eu, 'moedas', 'soma', -n], ['pessoa', dest, 'moedas', 'soma', n], _usos_ef(E, eu, tirou=dict(t, deu=n)), R().poe(f'ramos/motivo/{eu}/sem_telhado', None)]
    ef += _lembra(E, q, eu, 'acharam comigo o que ele me deu' if achou else 'me deu o que eu precisava', -3 if achou else 2, ajudou=not achou)
    e2, L = RM.cumpre(E, eu, 'sem_telhado', ef); ef = [x for x in ef if x[2] != 'marca.ramo'] + e2 if e2 else ef
    R().ap(E, 'servico', ef, f"{_nm(E, eu)} reparte o que tirou", (eu, q))
    return ' '.join([f'{_nm(E, q)} recebe {n} de prata.' if not achou else f"{_nm(E, q)} recebe {n} de prata, e no mesmo dia acham: a prata volta a {_nm(E, t['q'])}, e {_nm(E, q)} pensa 3 pior de você."] + L)


def c_verdade(E, eu, pos, op):
    _pode(E, eu, 'sem_telhado'); _confere(E, eu); import alma
    if not R().remate(E, eu, 'sem_telhado'): _nada('comprar com verdade é do remate')
    if not pos or pos[0] not in ('quer', 'teme', 'deve', 'esconde'): _nada('uso: ramos.py verdade quer|teme|deve|esconde')
    t = _usos(E, eu).get('tirou')
    if not t: _nada('não há o que devolver: é do que você anunciou e tirou')
    q = t['q']; n = t['n'] - t.get('deu', 0)
    if not R().aqui(E, eu, q): _nada(f'{_nm(E, q)} não está aqui')
    if n < 1: _nada('não sobrou nada para devolver')
    if _g(E, eu).get('moedas', 0) < n: _nada(f'faltam {n - _g(E, eu).get("moedas", 0)} de prata para devolver os {n}')
    if not alma.de(E, q): _nada(f'não há o que saber de {_nm(E, q)}')
    ef = alma._pagina(E, eu, q, pos[0])
    if not ef: _nada('isso você já sabe')
    if not t.get('deu'): ef += [R().poe(f'ramos/motivo/{eu}/sem_telhado', None)]
    ef += [['pessoa', eu, 'moedas', 'soma', -n], ['pessoa', q, 'moedas', 'soma', n], _usos_ef(E, eu, tirou=None)]; e2, L = RM.cumpre(E, eu, 'sem_telhado', ef)
    if e2: ef = [x for x in ef if x[2] != 'marca.ramo'] + e2
    R().ap(E, 'fala', ef, f"{_nm(E, q)} compra de volta o que era seu com uma verdade", (eu, q)); return ' '.join([f'Você devolve {n} de prata. {alma._texto_parte(E, q, pos[0])}.'] + L)


# ================= o Altar =================
def _interdita_ef(E, alvo, por, lid, dias): return [R().poe('ramos/interditos', dict({k: x for k, x in interditos(E).items() if x['ate'] >= hoje(E)}, **{alvo: dict(por=por, onde=lid, ate=hoje(E) + dias)}))]


def c_interdita(E, eu, pos, op):
    _pode(E, eu, 'altar'); import alma, noticias
    if not pos: _nada('uso: ramos.py interdita PESSOA')
    lid = _g(E, eu)['lugar']; h = hoje(E)
    if not _santo(E, lid): _nada('aqui não há santuário')
    _prazo(E, _usos(E, eu), 'interditou', TA.INTER_CADA, 'o interdito')
    q = _outro(E, eu, pos[0])
    if interdito(E, q): _nada(f'{_nm(E, q)} já está {_ito(E, q)}')
    sabe = alma.de(E, q).get('segredo') and alma.sabe_parte(E, eu, q, 'esconde'); n = len(alma.pistas(E, eu, q)) if alma.de(E, q).get('segredo') else 0
    if not sabe and not n: _nada(f'falta o fato: um sinal do que {_nm(E, q)} esconde (`alma.py olha {q}`, ou a voz de alguém)')
    falso = not sabe and _dado(TA.INTER_ERRO[min(n, 2)]) == 1; ef = _lembra(E, q, eu, 'me acusou no santuário', -3)
    if falso:
        ef += _interdita_ef(E, eu, q, lid, TA.VOLTA_DURA); t = f"O fato era falso, e {_nm(E, q)} prova diante de todos. O interdito é você, {estado.em(E, lid)}, até o Dia {h + TA.VOLTA_DURA}: quem cura e reza ali não o serve, e você luta com {TA.INTER_CORAGEM} de coragem. {_nm(E, q)} pensa 3 pior de você."
    else:
        viz = _gente(E, lid, (q,)); estado.sorte(E, f'ramos|interdito|{q}').shuffle(viz); ef += _interdita_ef(E, q, eu, lid, TA.INTER_DURA)
        for v in viz[:3]: ef += _lembra(E, v, q, 'o que se disse dele no santuário', -2)
        t = f'{_nm(E, q)} está {_ito(E, q)} {estado.em(E, lid)} até o Dia {h + TA.INTER_DURA}: {min(3, len(viz))} vizinhos pensam 2 pior dessa pessoa, você fala com ela com +{TA.INTER_FALA}, e ela luta com {TA.INTER_CORAGEM} de coragem. Ela pensa 3 pior de você. `ramos.py retrata {q}` desfaz.'
    ef += [_usos_ef(E, eu, interditou=h)]; ef += noticias.nova(E, lid, f"{_nm(E, eu if falso else q)} foi {_ito(E, eu if falso else q)} no santuário", 1, ('laço',), ja=ef, quem=eu)
    R().ap(E, 'fala', ef, f"{_nm(E, eu)} fala no santuário contra {_nm(E, q)}", (eu, q)); return t


def c_retrata(E, eu, pos, op):
    _pode(E, eu, 'altar', acordado=False)
    if not pos: _nada('uso: ramos.py retrata PESSOA')
    q = _outro(E, eu, pos[0]); x = interdito(E, q)
    if not x or x['por'] != eu: _nada(f'{_nm(E, q)} não está {_ito(E, q)} por você')
    ef = [R().poe('ramos/interditos', {k: v for k, v in interditos(E).items() if k != q})] + _lembra(E, q, eu, 'me devolveu o santuário', 2)
    R().ap(E, 'fala', ef, f"{_nm(E, q)} se retrata diante de todos", (eu, q)); return f'{_nm(E, q)} se retrata, e o interdito acaba. Pensa 2 melhor de você.'


def c_asilo(E, eu, pos, op):
    _pode(E, eu, 'altar', preso=True); lid = _g(E, eu)['lugar']; h = hoje(E)
    if not R().remate(E, eu, 'altar'): _nada('o asilo é do remate')
    if estado.preso_ou_sumido(E, eu) and not _segura(E, eu): _nada('da cela não se pede asilo')
    if not _santo(E, lid): _nada('aqui não há santuário')
    _prazo(E, _usos(E, eu), 'pediu', TA.ASILO_CADA, 'o asilo')
    R().ap(E, 'servico', [x for x in _larga_ef(E, eu) if x[2] != 'marca.sombra_preso'] + [_usos_ef(E, eu, pediu=h, asilo=dict(onde=lid, ate=h + TA.ASILO_DURA))], f"{_nm(E, eu)} pede asilo no santuário", (eu,))
    return f"O santuário o recebe até o Dia {h + TA.ASILO_DURA}: {estado.em(E, lid)}, a guarda não o segura, e quem lutar contra você tem {TA.ASILO_CORAGEM} de coragem. O que a guarda tem contra você pela mão na bolsa espera o fim do prazo."


# ================= o Adro =================
def c_reparte(E, eu, pos, op):
    _pode(E, eu, 'adro')
    if not pos: _nada('uso: ramos.py reparte PESSOA (ou o seu próprio nome)')
    _prazo(E, _usos(E, eu), 'repartiu', TA.REPARTE_CADA, 'repartir o cansaço')
    q = _outro(E, eu, pos[0], eu_vale=True); T = _cansaco(E, q)
    if T < 2: _nada(f'{_nm(E, q)} não tem cansaço que se reparta (2 ou mais)')
    junto = ([eu] if q != eu else []) + [k for k in sorted(_gente(E, _g(E, eu)['lugar'], (q,)), key=lambda k: (_cansaco(E, k), -_op(E, k, eu), k)) if _op(E, k, eu) >= 0 and _cansaco(E, k) < T]
    junto = junto[:3 if q == eu else 4]
    if not junto: _nada('ninguém aqui aceita dividir')
    parte, resto = divmod(T, len(junto) + 1); L = []; ef = []
    for i, k in enumerate(junto):
        n = parte + (1 if i < resto - 1 else 0)
        if n: ef.append(['pessoa', k, 'cansaco', 'soma', n]); L.append(f'{_nm(E, k)} +{n}')
    tira = sum(x[4] for x in ef)
    if not tira: _nada('é pouco para dividir')
    ef += [['pessoa', q, 'cansaco', 'soma', -tira], _usos_ef(E, eu, repartiu=hoje(E))] + (_lembra(E, q, eu, 'repartiu o meu cansaço', 1, ajudou=True) if q != eu else [])
    R().ap(E, 'servico', ef, f"{_nm(E, eu)} reparte o cansaço de {_nm(E, q)}", (eu,)); return f"{_nm(E, q)} fica com {T - tira} de cansaço, de {T}. Levaram o resto: {', '.join(L)}."


def c_rua(E, eu, pos, op):
    _pode(E, eu, 'adro', preso=True)
    if not R().remate(E, eu, 'adro'): _nada('encher a rua é do remate')
    if not _segura(E, eu): _nada('a guarda não o segura aqui por coisa que a rua resolva')
    _prazo(E, _usos(E, eu), 'encheu', TA.RUA_CADA, 'encher a rua'); G_ = [k for k in _gente(E, _g(E, eu)['lugar']) if _g(E, k).get('papel') in ('guarda', 'capitão')]
    ef = _larga_ef(E, eu) + [_usos_ef(E, eu, encheu=hoje(E))]
    for k in G_: ef += _lembra(E, k, eu, 'encheu a rua contra nós', -2)
    R().ap(E, 'servico', ef, f"a rua se enche por {_nm(E, eu)}", (eu,)); return 'A rua se enche, e a guarda vai embora. Ela volta sabendo os rostos' + (f": {', '.join(_nm(E, k) for k in G_)} pensam 2 pior de você." if G_ else '.')


# ================= a fala e o que o mundo lê =================
@G.em('fala.conta', 57)
def _fala(E, pid, ouvinte, degrau, jeito):
    if not G.vale(E) or not (x := interdito(E, ouvinte)) or x['por'] != pid or not R().ativo(E, pid, 'altar'): return []
    return [(TA.INTER_FALA, 'só você desfaz o interdito')]


def _proibida(E, pid):
    """a peça em uso com voz de essência que o templo não aceita"""
    import essencias as ES, materiais
    for v in estado.pecas(E, pid).values():
        for it in (v if isinstance(v, list) else [v]):
            if it and any(e in TA.PROIBE and n >= 2 for e, n, _ in ES.da_peca(materiais.vista(E, it))): return it
    return None


def _liga():
    """o que dorme (ramos.dorme_por) e o que o inimigo faz (ramos_mundo._resposta) nestes lados"""
    r = R()
    if getattr(RM, '_altar', False): return
    RM._altar = True; dorme0, resp0 = r.dorme_por, RM._resposta

    def dorme_por(E, pid, k):
        x = dorme0(E, pid, k)
        if x: return x
        if not r.fecha(E, pid, k): return None      # o solto: o que fechava não fecha
        if k == 'sem_telhado' and _marca(E, pid).get('oficina_propria'): return 'você tem oficina sua, e quem é sem Telhado não tem'
        if k == 'altar' and (it := _proibida(E, pid)): return f"{it['nome']} tem voz que o templo proíbe: enquanto a usar"
        return None

    def resposta(E, pid, k, q):
        if k == 'chave_casa' and (d := _dono(E, pid)) and d != q: return _lembra(E, d, pid, 'a conta que me mostraram', -3), f'{_nm(E, q)} mostra ao seu dono a conta do que você fez: {_nm(E, d)} pensa 3 pior de você. Abaixo de zero, a chave cai.'
        meu = next((a for a, x in sorted(interditos(E).items()) if x['por'] == pid and x['ate'] >= hoje(E)), None) if k == 'altar' else None
        if meu: return [R().poe('ramos/interditos', {a: x for a, x in interditos(E).items() if a != meu})], f'{_nm(E, q)} diz que o seu fato é falso: o interdito de {_nm(E, meu)} acaba.'
        return resp0(E, pid, k, q)

    r.dorme_por, RM._resposta = dorme_por, resposta


# ================= o dia =================
def virada(E, eu, L):
    if _oc(E, 'ramos/altar_dia') == hoje(E): return
    ap = R().ap_s; h = hoje(E); ap(E, 'variedade', [R().poe('ramos/altar_dia', h)], 'o dia dos lados')
    velhos = {k: x for k, x in interditos(E).items() if x['ate'] < h or not _vivo(E, k)}
    if velhos:
        ap(E, 'variedade', [R().poe('ramos/interditos', {k: x for k, x in interditos(E).items() if k not in velhos})], 'o interdito passou')
        L += [f'O interdito de {_nm(E, k)} passou' if k != eu else 'O seu interdito passou' for k, x in velhos.items() if k == eu or x['por'] == eu]
    lid = _g(E, eu)['lugar']; livre = not estado.fora(E, eu) and not estado.preso_ou_sumido(E, eu)
    _justo(E, eu)
    if _tenho(E, eu, 'chave_casa'): _dia_chave(E, eu, L, ap)
    if _tenho(E, eu, 'sem_telhado'):
        if (t := _confere(E, eu)): L.append(t)
        sobra = _g(E, eu).get('moedas', 0) - TA.TETO
        pobre = min(_gente(E, lid), key=lambda k: (_g(E, k).get('moedas', 0), k), default=None) if livre and R().fecha(E, _g(E, eu), 'sem_telhado') and E['lugares'][lid].get('pop') else None
        if sobra > 0 and pobre and ap(E, 'servico', [['pessoa', eu, 'moedas', 'soma', -sobra], ['pessoa', pobre, 'moedas', 'soma', sobra]] + _lembra(E, pobre, eu, 'deixou prata na minha porta', 1), 'o que passa fica na primeira porta', (eu, pobre)) is not None:
            L.append(f'Você não guarda mais de {TA.TETO} de prata: {sobra} ficam na porta de {_nm(E, pobre)}')
    if _tenho(E, eu, 'altar'): _dia_ordem(E, eu, 'altar', next((q for q in RM._perto_gente(E, eu, 3, ('sacerdote',))), None), ap)
    if R().fecha(E, _g(E, eu), 'adro'): _oferta(E, eu, L, ap, livre)
    _mundo(E, eu, L, ap)


def _justo(E, eu):
    """furto_justo: a mão que tirou de quem manda (a conta do próprio furto, lida uma vez)"""
    if (_marca(E, eu).get('ramo_conta') or {}).get('furto_justo'): return
    if any(x[3] > 0 and _g(E, x[2]).get('papel') in TA.DONO + ('capitão',) for v in (_marca(E, eu).get('sombra_mao') or {}).values() for x in v or []): R().ap_s(E, 'variedade', RM.soma_ef(E, eu, {'furto_justo': 1}), 'o que o jeito dele conta', (eu,))


def _dia_ordem(E, eu, k, quem, ap):
    m = R().atual(E, eu)
    if not quem or m.get('fundo') == 'solto' or (m.get('dev') or {}).get('lado') == k or hoje(E) < (m.get('prox') or {}).get(k, 0) or RM._dito(E, eu, k): return
    o = _nova_ordem(E, eu, k, quem)
    ap(E, 'variedade', [R().poe(f'ramos/ordem/{eu}', o), R().poe(f'ramos/motivo/{eu}/{k}', [hoje(E), quem, f"{_nm(E, quem)} manda: {o['t']}"])], 'a ordem', (eu,))


def _dia_chave(E, eu, L, ap):
    m = R().atual(E, eu); a = m.get('alvo'); h = hoje(E)
    if not a: return
    casa = (m.get('usos') or {}).get('casa'); p = _g(E, a)
    pq = 'morreu' if not _vivo(E, a) else 'mudou de vida' if p.get('papel') not in TA.DONO else 'foi embora' if p.get('lugar') != casa else 'já não gosta de você' if _op(E, a, eu) < 0 else None
    if not pq: return _dia_ordem(E, eu, 'chave_casa', a, ap)
    m.update(alvo=None); m['usos'] = dict(m['usos'], caiu=h)
    carta = []
    if (m.get('dev') or {}).get('lado') == 'chave_casa': carta = RM.carta_ef(E, m['dev']); m['dev'] = None
    ef = carta + [R().poe_ramo(eu, m), R().poe(f'ramos/motivo/{eu}/chave_casa', None), R().poe(f'ramos/ordem/{eu}', None)]; V = _gente(E, casa, (a,))[:3]
    for v in V: ef += _lembra(E, v, eu, 'a chave que ele usava', -1)
    if ap(E, 'variedade', ef, 'caiu o dono, caiu a chave', (eu,)) is not None: L.append(f'{_nm(E, a)} {pq}: a chave caiu, e {len(V)} pessoas de lá pensam 1 pior de você. Outro dono, a partir do Dia {h + TA.CAIU_DIAS}')


def _oferta(E, eu, L, ap, livre):
    import caixa
    h = hoje(E); u = _usos(E, eu)
    if _oc(E, 'ramos/letra/adro') == 'a':
        ef = [R().poe('ramos/letra/adro', None)]; ap(E, 'variedade', ef + RM.quebra_ef(E, eu, 'adro', 'você aceitou prata por bênção', ef), 'a bênção vendida', (eu,)); return
    if u.get('oferta') is None: ap(E, 'variedade', [_usos_ef(E, eu, oferta=h - TA.OFERTA_CADA // 2)], 'o relógio da oferta', (eu,)); return
    if not livre or h < u['oferta'] + TA.OFERTA_CADA or len(caixa.abertos(E)) >= 4: return
    q = next((k for k in sorted(_gente(E, _g(E, eu)['lugar']), key=lambda k: estado.sorte_fixa(E, f'ramos|oferta|{h}|{k}').random()) if _g(E, k).get('moedas', 0) >= TA.OFERTA * 2), None)
    if not q: return
    ef = dict(a=[['pessoa', q, 'moedas', 'soma', -TA.OFERTA], ['pessoa', eu, 'moedas', 'soma', TA.OFERTA], R().poe('ramos/letra/adro', 'a')], b=_lembra(E, q, eu, 'me abençoou sem prata', 1))
    if caixa.nova(E, q, f'uma bênção, e oferece {TA.OFERTA} de prata por ela', h + 7, dict(a=f'aceito os {TA.OFERTA} de prata (conta falta: é o que o Adro nunca faz)', b='abençoo de graça (a pessoa pensa 1 melhor de você)'), ef, 'b', 'o seu lado'): ap(E, 'variedade', [_usos_ef(E, eu, oferta=h)], 'a oferta', (eu,))


def _mundo(E, eu, L, ap):
    """os ladinos e os sacerdotes do mundo usam o lado deles, cada um no seu dia; a prata só muda de mão"""
    h = hoje(E); c = dict(_oc(E, 'ramos/altar_mundo') or {}); antes = dict(c); cheg = lambda l: l == _g(E, eu)['lugar'] and not estado.fora(E, eu)
    for k, p in sorted(E['gente'].items()):
        if p.get('papel') not in ('ladino', 'sacerdote', 'benzedeira') or p.get('estado') != 'vivo' or estado.fora(E, k): continue
        d = (RM.do_mundo(E, p) or {}).get('lado'); lid = p['lugar']
        if d not in TA.FEITOS or not E['lugares'].get(lid, {}).get('pop'): continue
        x = c.setdefault(k, dict(prox=h + estado.sorte_fixa(E, f'ramos|mundo|{k}').randint(3, 28))); ef = []; t = ''
        if x.get('q'):      # o que ele disse há 7 dias
            q = x['q']; c[k] = dict(prox=h + TA.ANUNCIO_DIAS) if h >= x['d'] + TA.ANUNCIO_PRAZO else x
            if h >= x['d'] + TA.ANUNCIO_PRAZO and _vivo(E, q) and _g(E, q)['lugar'] == lid and not estado.fora(E, q) and _g(E, q).get('moedas', 0) >= TA.ANUNCIO_DE:
                n = estado.sorte(E, f'ramos|tira|{k}').randint(4, 9); pobre = min([v for v in _gente(E, lid, (q, k))], key=lambda v: (_g(E, v).get('moedas', 0), v), default=k)
                ef = [['pessoa', q, 'moedas', 'soma', -n], ['pessoa', k, 'moedas', 'soma', n - n // 2], ['pessoa', pobre, 'moedas', 'soma', n // 2]] if pobre != k else [['pessoa', q, 'moedas', 'soma', -n], ['pessoa', k, 'moedas', 'soma', n]]
                ef += _lembra(E, q, k, 'tirou da minha bolsa', -2); t = f'{_nm(E, k)} tirou {n} de prata de {"você" if q == eu else _nm(E, q)}, como tinha dito'
            if ef and ap(E, 'habilidade', ef, f'{_nm(E, k)} tira o que disse', (k, q), lid) is not None and cheg(lid): L.append(t)
            continue
        if h < x['prox']: continue
        c[k] = dict(prox=h + (28 if d in ('chave_casa', 'adro') else TA.ANUNCIO_DIAS))
        if d == 'sem_telhado':
            V = [v for v in _gente(E, lid, (k,)) + ([eu] if cheg(lid) else []) if _g(E, v).get('moedas', 0) >= TA.ANUNCIO_DE * 2]
            if not V: continue
            q = estado.sorte(E, f'ramos|diz|{k}').choice(V); c[k] = dict(prox=h, q=q, d=h)
            if cheg(lid): L.append(f"{_nm(E, k)} disse na praça que em {TA.ANUNCIO_PRAZO} dias tira de {'você' if q == eu else _nm(E, q)}" + (f': sair daqui ou ter menos de {TA.ANUNCIO_DE} de prata na bolsa nesse dia evita' if q == eu else ''))
        elif d == 'chave_casa':
            dono = max([v for v in _gente(E, lid, (k,)) if _g(E, v).get('papel') in TA.DONO], key=lambda v: (_g(E, v).get('moedas', 0), v), default=None)
            V = [v for v in _gente(E, lid, (k, dono)) + ([eu] if dono and cheg(lid) and _op(E, dono, eu) < 0 else []) if _g(E, v).get('moedas', 0) >= 3 and v != dono]
            if not dono or not V: continue
            q = eu if eu in V else estado.sorte(E, f'ramos|cobra|{k}').choice(V)
            if ap(E, 'servico', [['pessoa', q, 'moedas', 'soma', -3], ['pessoa', dono, 'moedas', 'soma', 3]] + _lembra(E, q, k, 'cobrou em nome do dono', -1), f'{_nm(E, k)} cobra para {_nm(E, dono)}', (k, q), lid) is not None and q == eu: L.append(f'{_nm(E, k)} veio cobrar 3 de prata em nome de {_nm(E, dono)}, que não gosta de você')
        elif d == 'altar':
            V = [v for v in ([eu] if cheg(lid) else []) + _gente(E, lid, (k,)) if _op(E, k, v) <= -3 and not interdito(E, v)]
            if not _santo(E, lid) or not V: continue
            import noticias
            q = V[0]; ef = _interdita_ef(E, q, k, lid, TA.VOLTA_DURA); ef += noticias.nova(E, lid, f'{_nm(E, k)} interditou {_nm(E, q)}', 1, ('laço',), ja=ef, quem=k)
            if ap(E, 'fala', ef, f'{_nm(E, k)} interdita {_nm(E, q)}', (k, q), lid) is not None and cheg(lid): L.append(f"{_nm(E, k)} interditou você {estado.em(E, lid)} por {TA.VOLTA_DURA} dias: quem cura e reza ali não o serve" if q == eu else f'{_nm(E, k)} interditou {_nm(E, q)}')
        else:
            V = [v for v in ([eu] if cheg(lid) else []) + _gente(E, lid, (k,)) if _cansaco(E, v) >= 3 and _op(E, k, v) >= 0]
            if not V: c[k] = dict(prox=h + 1); continue
            q = V[0]; n = _cansaco(E, q) // 2
            if _cansaco(E, k) + n <= 6 and ap(E, 'servico', [['pessoa', q, 'cansaco', 'soma', -n], ['pessoa', k, 'cansaco', 'soma', n]], f'{_nm(E, k)} reparte o cansaço de {_nm(E, q)}', (k, q), lid) is not None and q == eu: L.append(f'{_nm(E, k)} leva {n} do seu cansaço')
    if c != antes: ap(E, 'variedade', [R().poe('ramos/altar_mundo', c)], '(segredo do Mestre) os lados do mundo', ())


# ================= a luta =================
@G.em('ficha.gente', 57)
def _ficha(E, p, F):
    if E is None or not G.vale(E): return
    pid = F.get('id') or R().pid_de(E, p)
    if pid not in E['gente']: return
    if interdito(E, pid): F['interdito'] = True
    if p.get('jogador') and em_asilo(E, pid): F['asilo'] = True


@G.em('luta.fixo', 57)
def _fixo(S, f, qual, w=None, alvo=None):
    if qual != 'coragem': return 0
    return (TA.INTER_CORAGEM if f.get('interdito') else 0) + (TA.ASILO_CORAGEM if not f.get('bicho') and any(o.get('asilo') and o['lado'] != f['lado'] for o in S['L']) else 0)


def _colados(S, e): return sorted((o for o in S['L'] if o is not e and o['estado'] == 'pe' and o['lado'] == e['lado'] and abs(o['x'] - e['x']) <= 1), key=lambda o: -o['pv'])[:2]
def _pode_mais(f): return f['ramo']['usos'].get('repartiu', 0) < TA.REPARTE_USOS[R()._fundo(f)]


def _reparte(S, f, e):
    u = f['ramo']['usos']; u['repartiu'] = u.get('repartiu', 0) + 1; f['ramo']['reparte'] = [e['nome'], S['r'] + 1]      # no lutador: a ordem pode vir antes da primeira rodada, e luta.abre zera o S['ramo']
    R()._L().diz(S, f"  {f['nome']} REPARTE: por uma rodada, o que ferir {e['nome']} se divide com quem está colado")


def _vale_em(S, e): return any(o['estado'] == 'pe' and o['lado'] == e['lado'] and (o['ramo'].get('reparte') or [None, -1])[0] == e['nome'] and o['ramo']['reparte'][1] >= S['r'] for o in S['L'] if o.get('ramo'))


@G.em('luta.turno', 57)
def _turno(S, f):
    if not S.get('ramo_ha') or not f.get('ramo') or not R()._tem(f, 'adro'): return
    if f.get('controla'): return
    f['ramo'].pop('reparte', None)      # o do robô começa no turno dele, e dura até o turno seguinte
    if not _pode_mais(f): return
    V = [o for o in S['L'] if o is not f and o['estado'] == 'pe' and o['lado'] == f['lado'] and o['pv'] < o['pvmax'] * .6 and _colados(S, o)]
    if V: _reparte(S, f, min(V, key=lambda o: o['pv'] / o['pvmax']))


@G.em('luta.ordem', 38)
def _ordem(S, f, txt):
    t = ' '.join(txt.split()); s = R()._sem(t)
    if s != 'repartir' and not s.startswith('repartir '): return None
    if not R()._tem(f, 'adro'): sys.exit(f"repartir é de quem é do Adro, e {f['nome']} não é. Nada mudou.")
    if not _pode_mais(f): sys.exit('já repartiu o que podia nesta luta. Nada mudou.')
    o = R()._acha_na_luta(S, t[8:], f['lado']) if t[8:].strip() else None
    if not o or o is f: sys.exit('diga um aliado de pé: `repartir ALIADO`. Nada mudou.')
    if not _colados(S, o): sys.exit(f"não há ninguém colado a {o['nome']} com quem dividir. Nada mudou.")
    _reparte(S, f, o); return f"{f['nome']} reparte o que ferir {o['nome']} (sem gastar ação), por uma rodada"


@G.em('luta.dano', 93)
def _dano(dano, S, a, e, w):
    if not S.get('ramo_ha') or dano <= 1: return dano
    if not _vale_em(S, e): return dano
    V = _colados(S, e)
    if not V: return dano
    n = dano // (len(V) + 1)
    if not n: return dano
    S['ramo']['levam'] = [e['nome'], n, [o['nome'] for o in V]]; return dano - n * len(V)


@G.em('luta.golpeou', 57)
def _golpeou(S, a, e, w, dano, parte):
    if not S.get('ramo_ha'): return
    x = S['ramo'].pop('levam', None)
    if not x or x[0] != e['nome']: return
    L = R()._L()
    for nome in x[2]:
        o = R()._de(S, nome)
        if not o or o['estado'] != 'pe': continue
        o['pv'] -= x[1]; L.diz(S, f"    {nome} leva {x[1]} do golpe ({max(o['pv'], 0)}/{o['pvmax']})")
        if o['pv'] <= 0: o['agressor'] = a['nome']; L._cai(S, o, x[1])


@G.em('luta.opcoes', 57)
def _opcoes(S, f):
    if not f.get('ramo') or not R()._tem(f, 'adro') or not _pode_mais(f): return []
    V = [o for o in S['L'] if o is not f and o['estado'] == 'pe' and o['lado'] == f['lado'] and _colados(S, o)]
    if not V: return []
    o = min(V, key=lambda o: o['pv'] / o['pvmax'])
    return [dict(k='ramo/adro', nome='repartir', ordem=f"repartir {o['nome']}", faz='o golpe que ferir esse aliado se divide com os colados a ele (três no máximo), por uma rodada', preco='sem gastar ação', pode=True, porque='')]


@G.em('luta.linha', 57)
def _linha(S, f): return ['o golpe se reparte'] if S.get('ramo_ha') and _vale_em(S, f) else []


_liga()
COMANDOS = dict(dono=c_dono, entra=c_entra, pouso=c_pouso, ordem=c_ordem, anuncia=c_anuncia, some=c_some, da=c_da, verdade=c_verdade,
                interdita=c_interdita, retrata=c_retrata, asilo=c_asilo, reparte=c_reparte, rua=c_rua)
