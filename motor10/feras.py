#!/usr/bin/env python3
"""feras.py — A ETAPA DA VARIEDADE, ÁREA 3: AS FERAS (a quebra, as espécies novas, como se descobre, o que elas fazem no mundo).      (variedade)
Os números e as frases: tabelas_feras.py. Os 14 chefes com nome, as partes e os fins: chefes.py (este módulo o importa e lhe passa a vez). O núcleo: nucleos.py.

A PORTA DA QUEBRA é uma só: feras.toca(S, a, e, essência, nível). A arma, o feitiço, a tocha na mão e o que as outras áreas inventarem passam por ela.
O QUE A LUTA GUARDA (tudo em S, que se salva e se relê):
  f['fera']      dict(k: a chave da página, ess, q: [essência, efeito], pb, vezes: {essência: quantas quebras}, calado: {traço: [até o turno dele, até a rodada, 'traço' ou 'pb']}, junto, ...)
  S['fera_sabe'] as páginas que o lado do jogador traz ('lobo', 'lobo@fraco', 'lobo@habito'); S['fera_viu'], as que a luta ensinou
  f['fera_carga'] os bens da carga que viram meio; f['fera_gastou'], o que saiu
O QUE O MUNDO GUARDA: marca da pessoa: 'feras.preparo', 'feras.voz', 'feras.cervo', 'feras.cervo_ult', 'feras.lutas.ESP', 'feras.pergunta.PID', 'feras.dorme.IID'; o caderno (esp/ESP, @fraco, @habito);
  no ermo: fera_bucho {bem: n} (a barriga do rói-ferro), fera_toca {bens, itens, de}, fera_roubos, fera_dorme (mutucas no inverno), fera_cervo (o dia em que morreu), fera_verde, fera_galhada; na estrada: fera_buraco (até o dia);
  mundo.oculto: 'feras/ult' (a última luta: {nome do corpo: jeito, humor, partes, chefe}), 'feras/aposta' {peça: de, lid, dia}, 'fera/andeja', 'feras/noticia/...'
Comandos (só no mundo com o marco da etapa):
  python3 feras.py                             o que se sabe das feras daqui, e o que se pode fazer agora
  python3 feras.py espia | prepara             com o bicho à frente (caca.py), sem ter sido visto: aprender o hábito · usar o hábito antes de atacar
  python3 feras.py pergunta PID ESPÉCIE        perguntar a quem conhece o mato (prata, ou uma página sua que ele não tenha)
  python3 feras.py voz vai|cala|pergunta       alguém chamou o seu nome no escuro
  python3 feras.py aposta braço|enigma|pedra   com o gigante à frente, depois de `prepara`
  python3 feras.py seguir cervo                depois de deixar o cervo-do-musgo ir
  python3 feras.py toca                        durante a procura da caça: achar as bocas de uma toca de raposa (2 blocos; 1, com companheiro)
  python3 feras.py chefes | chefe K | seguir K | coisa K | enganar K | curar K | aliar K | enfrentar K [com A,B] | tirar PARTE | soltar K      (chefes.py)
"""
import importlib, os, sys
import ganchos as G
import tabelas as T
import tabelas_feras as F

FAREJA = ('serpe-do-lodo', 'apaga-lume')      # quem fareja resto de magia (a 2 e a 7 perguntam), vivo a até 1 estrada
VELAR_CASAS = 3
_MODS = {}


def _mod(nome):
    """outro módulo da etapa, ou None se ainda não existe"""
    if nome not in _MODS:
        try: _MODS[nome] = importlib.import_module(nome)
        except ModuleNotFoundError as x:
            if x.name != nome: raise
            _MODS[nome] = None
    return _MODS[nome]


def _L(): import luta; return luta


def _oposta(e): import essencias; return essencias.oposta(e)


def dados(k):
    """a linha da página desta espécie (de hoje, nova, dragão ou gente), ou None. Aceita a chave da espécie, a do dragão com a idade e a do chefe de ficha"""
    if not isinstance(k, str): return None
    if k in F.NOVAS: return F.NOVAS[k]
    if k in F.FERAS: return F.FERAS[k]
    for pre, t in (('dragão-da-serra', 'serra'), ('verme-do-brejo', 'brejo'), ('dragão-das-grutas', 'grutas')):
        if k.startswith(pre): return F.DRAGOES[t]
    for pre, t in (('necromante', 'necromante'), ('bruxa', 'bruxa'), ('xamã', 'goblin'), ('senhor da guerra', 'orc'), ('guardião', 'cavaleiro-da-cova')):
        if k.startswith(pre): return F.GENTE.get(t) or F.FERAS.get(t)
    return None


def pagina(k):
    """a chave da página do caderno: a da espécie; o dragão de toda idade tem uma por tipo; o chefe que é de uma espécie, a dela"""
    for pre in ('dragão-da-serra', 'verme-do-brejo', 'dragão-das-grutas', 'necromante', 'bruxa'):
        if str(k).startswith(pre): return pre
    for pre, t in (('xamã', 'goblin'), ('senhor da guerra', 'orc'), ('guardião', 'cavaleiro-da-cova')):
        if str(k).startswith(pre): return t
    return k


def nome_esp(k, artigo=True):
    import estado
    e = estado.especie(k) or {}; n = e.get('nome') or str(k).replace('-', ' ')
    return f"{e.get('artigo', 'o')} {n}" if artigo else n


# ---------- A LUTA: quem é quem ----------
def _fala(S, f):
    """enquanto as vestes (6) não existem, quem pede a conta das essências do corpo é este módulo: a peça feita de matéria de nome, de parte de chefe ou de núcleo fala no golpe (w['ess'])"""
    if _mod('vestes') or f.get('bicho') or 'ess' in f: return
    import essencias
    ws = [(w['item'], w) for w in (f.get('arma'), f.get('arma2')) if w and w.get('item') in S['itens']]
    if any(w.get('ess') for _, w in ws): return      # quem montou a luta já o disse
    ks = dict.fromkeys([k for k, _ in ws] + [(f.get('escudo') or {}).get('item')] + [x.get('item') for x in (f.get('partes') or {}).values() if x] + [x.get('item') for x in f.get('fontes') or []])
    pecas = [(k, S['itens'][k]) for k in ks if isinstance(k, str) and k in S['itens'] and (S['itens'][k].get('dur') or [1])[0] > 0]
    if any(essencias.da_peca(it) for _, it in pecas): essencias.poe_na_ficha(f, pecas, ws)


def _veste(S):
    """escreve f['fera'] em quem tem página (uma vez por lutador; também em quem entra no meio)"""
    for f in S['L']:
        if 'fera' in f: continue
        _fala(S, f)
        k = f.get('bicho') or (f.get('povo') if isinstance(f.get('povo'), str) else None); d = dados(k) if k else None
        if f['nome'].startswith(('necromante', 'bruxa')) and not f.get('bicho'): k = f['nome'].split()[0]; d = dados(k)
        if not d: f['fera'] = None; continue
        f['fera'] = dict(k=k, ess=d['ess'], q=list(d['q']) if d.get('q') else None, pb=d.get('pb'), vezes={}, calado={}, junto={})
        if k in F.NOVAS: f['fera_nova'] = dict(artigo=F.ESPECIES[k]['artigo'])


def _d(f): return f.get('fera') or {}
def _pb(f, qual):
    """o problema `qual` deste bicho está valendo agora?"""
    d = f.get('fera'); return bool(d and d.get('pb') == qual and qual not in d['calado'])
def _sabe(S, k, parte=None): return (pagina(k) + (f'@{parte}' if parte else '')) in (S.get('fera_sabe') or ())


def _aprende(S, k, parte=None):
    ch = pagina(k) + (f'@{parte}' if parte else '')
    if ch in S.setdefault('fera_sabe', []): return False
    S['fera_sabe'].append(ch); S.setdefault('fera_viu', []).append(ch); return True


# ---------- os estados (a reacoes, quando existe; senão, o manso) ----------
def _esta(S, e, est):
    R = _mod('reacoes')
    if R: return bool(R.esta(S, e, est))
    return est in (e.get('fera_est') or {}) or bool((e.get('est') or {}).get(est)) or est == 'preso' and bool(e.get('preso'))


def _poe(S, e, est, n, de, casas=2):
    """põe o estado por n turnos dele: True se pegou"""
    if any(est in F.NAO_PEGA.get(t, ()) for t in e.get('tracos') or ()): return False
    R = _mod('reacoes')
    if R: return bool(R.poe(S, e, est, n, de, casas))      # casas: só o ancorado (99: quem o segura fica livre)
    if est == 'calado' and S.get('magia') and e.get('canaliza'): import magia; magia.perde(S, e, 'a voz não sai')      # sem voz, o que se canalizava cai
    m = e.setdefault('fera_est', {}); ate = e['turnos_n'] + n; ja = m.get(est); m[est] = [max(ate, ja[0] if ja else 0), ja[1] if ja else est in ('preso', 'enraizado') and not e.get('preso')]
    if m[est][1]: e['preso'] = True
    if est == 'lento' and isinstance(e.get('est'), dict) and not e['est'].get('lento'): e['est']['lento'] = 9; m[est][1] = True
    return True


def _solta(S, e, est):
    """o estado manso acaba"""
    era = (e.get('fera_est') or {}).pop(est, None)
    if not era: return
    if era[1] and est in ('preso', 'enraizado') and not any(p == 'pernas' and g for p, g in e['feridas']) and not any(o in e['fera_est'] for o in ('preso', 'enraizado')): e['preso'] = False
    if era[1] and est == 'lento': (e.get('est') or {}).pop('lento', None)


def _aberto(S, e): return _d(e).get('aberto', -1) >= S['r']


# ---------- A QUEBRA ----------
def _pede(e): return F.PEDE.get(min(5, max(0, int(e.get('cat_corpo') or 0))), 3)


def _cala(S, e, tr, dura):
    """cala o traço (ou o problema) de e por `dura` turnos dele; volta no fim da rodada em que o prazo vence. True se havia o que calar"""
    d = e['fera']; ate = [e['turnos_n'] + dura, S['r'] + dura + 1]
    if tr in d['calado']: d['calado'][tr][:2] = [max(a, b) for a, b in zip(d['calado'][tr], ate)]; return True
    if tr == d.get('pb'): d['calado'][tr] = ate + ['pb']
    elif tr in (e.get('tracos') or ()): e['tracos'] = [x for x in e['tracos'] if x != tr]; d['calado'][tr] = ate + ['traço']
    else: return False
    if tr == 'voa': e['chao'] = True
    if tr == 'sopro': e['sopro_r'] = e.get('sopro_r', 0) + dura
    if tr == 'espelho': _desfaz_copia(S, e)
    return True


def _volta_traco(S, e, tr):
    d = e['fera']; x = d['calado'].pop(tr, None)
    if x and x[2] == 'traço' and tr not in e['tracos']: e['tracos'] = e['tracos'] + [tr]


def _quebra(S, a, e, efeito, dura, primeira):
    """o efeito da quebra, uma linha na mesa; None se neste bicho, agora, não há o que quebrar"""
    L = _L(); o, _, x = str(efeito).partition(':')
    grande = primeira and x in F.CALEJO and _mod('reacoes') and L._chefe(e)
    if o == 'cala': return F.CALA_DIZ.get(x, f'fica sem {x}') if _cala(S, e, x, dura) else None
    if o == 'estado':
        if not _poe(S, e, x, min(3, dura + (1 if grande else 0)), a['nome'] if a else 'feras'): return None
        if x in F.FICA and _mod('reacoes'): e['fera']['fica'] = [x, e['turnos_n'] + min(3, dura)]      # a dor e a força soltam o corpo; o que a fraqueza abriu nele fica até o fim do prazo
        return F.ESTADO_DIZ.get(x, x)
    if o == 'susto':
        if L.tem(e, 'sem vida'): return None
        e['medo_fontes']['feras'] = int(x); return 'se assusta'
    if o == 'racha':
        R = _mod('reacoes')
        if R: R.racha(S, e, None, dura)
        else: e['fera_racha'] = S['r'] + dura
        return 'racha: o corpo todo protege a metade'
    if o == 'arde': L._filete(S, e, max(1, int(e['pvmax'] * F.QUEBRA_PV)), dura + 1, 'fogo', soma=False); return 'pega fogo'
    return None


def toca(S, a, e, ess, nivel, meio=None):
    """A PORTA ÚNICA: a essência `ess`, neste nível (1 sussurro, 2 voz, 3 lei), tocou o bicho e pela mão de a. True se a quebra aconteceu (e já está na mesa).
    Nível abaixo do que o corpo pede, a que já se gastou nesta luta ou a que ainda dura: não acontece (sobra o RENDE do golpe e o FEITICO do feitiço)."""
    if not S.get('var') or e.get('estado') != 'pe' or not nivel: return False
    if 'fera' not in e: _veste(S)
    d = e.get('fera')
    if not d or a and a['lado'] == e['lado']: return False
    L = _L(); q = d.get('q')
    if d.get('pb') == 'bebe-luz' and ess in ('luz', 'fogo'): _engasga(S, e)
    if ess == 'fogo' and not _mod('reacoes') and 'encharcado' in (e.get('fera_est') or {}): _solta(S, e, 'encharcado'); L.diz(S, f"    o fogo em {e['nome']} vira névoa: estava molhado"); return False
    if S.get('rx_foi') == [e['nome'], ess]: return False      # a reação (2) gastou o elemento neste mesmo golpe
    if d['ess'] == ess and not (q and q[0] == ess):
        if not d.get('bebeu'):
            d['bebeu'] = True; L.diz(S, f"    {e['nome']} bebe {_ess_o(ess)}: é da mesma casa"); _aprende(S, d['k'], 'fraco')
        return False
    if not q or q[0] != ess: return False
    if d.get('pb') == 'nuvem' and ess == 'fogo':              # o fogo abre a nuvem: por um tempo, o golpe entra inteiro
        if d.get('aberta', -1) < S['r'] + F.PB['nuvem']['abre']: d['aberta'] = S['r'] + F.PB['nuvem']['abre']; L.diz(S, f"    o fogo abre {e['nome']}: por enquanto, o golpe entra inteiro"); _aprende(S, d['k'], 'fraco')
    j = d['junto'].get(ess); n = nivel
    if j and j[0] == S['r'] and a and j[1] != a['nome']: n = max(nivel, min(F.JUNTOS_ATE, max(nivel, j[2]) + 1))      # dois juntos
    d['junto'][ess] = [S['r'], a['nome'] if a else '', max(nivel, j[2] if j and j[0] == S['r'] else 0)]
    v = d['vezes'].get(ess, 0); dura = n - v
    if n < _pede(e) or dura <= 0 or v >= F.QUEBRA_VEZES or d.get('ate', -1) >= S['r']: return False
    diz = _quebra(S, a, e, q[1], dura, v == 0)
    if not diz: return False
    d['vezes'][ess] = v + 1; d['ate'] = S['r'] + dura - 1; L._conta(S, 'fera_quebras')
    L.diz(S, f"    QUEBRA: {e['nome']} {diz} ({_ess_o(ess)}, {dura} {'rodada' if dura == 1 else 'rodadas'})")
    L._para(S, e, f"{e['nome']} {diz}"); _aprende(S, d['k'], 'fraco'); return True


def _ess_o(ess): import tabelas_essencias as TE; return (TE.E.get(ess) or {}).get('nome', ess)


def _nivel_magia(k):
    import magia
    try: g = magia.grau(k)
    except (KeyError, TypeError): g = 1
    return 1 if g <= 1 else 2 if g <= 3 else 3


def _ess_do(S, a, w):      # (variedade) as essências DESTE golpe: a flecha de nome e a bainha falam no lugar da da arma (área 4)
    if a is not None and (a.get('fa_flecha') or a.get('fa_bainha')):
        import forja_outros
        if (v := forja_outros.do_golpe(S, a, w)): return [v]
    return w.get('ess') or ()


# ---------- os ganchos da conta ----------
@G.em('luta.pilha')
def _rende(S, a, e, w):
    d = e.get('fera'); v = 0
    if not d: return 0
    if _aberto(S, e): v += F.ABERTO['rende']
    m = 0
    for ess, n in _ess_do(S, a, w):      # (variedade)
        if d.get('q') and ess == d['q'][0] or d['ess'] and _oposta(d['ess']) == ess: m = max(m, F.RENDE[min(3, max(1, n + (1 if d.get('pb') == 'nuvem' and ess == 'fogo' else 0)))])
    return v + m


@G.em('luta.fixo')
def _fixo(S, f, qual, w, alvo):
    v = 0
    if qual in ('acerto', 'defesa'):
        fica = _d(f).get('fica')
        if fica and fica[1] >= f['turnos_n']: v += F.MANSO[fica[0]].get(qual, 0)
        if not _mod('reacoes'): v += sum(F.MANSO.get(k, {}).get(qual, 0) for k in f.get('fera_est') or ())
        if _d(f).get('pb') == 'bebe-luz' and _vela(S, f): v += F.MANSO['cego'].get(qual, 0)
        if qual == 'defesa' and _aberto(S, f): v += F.ABERTO['defesa']
        if qual == 'defesa' and _d(f).get('pb') == 'trança' and len(_ratos_de_pe(S, f)) < F.PB['trança']['ratos']: v += F.PB['trança']['so_defesa']
    if qual == 'coragem' and _d(f).get('pb') == 'voz' and f['pv'] < f['pvmax']: v -= 6      # o chama-nome é covarde de perto
    if qual == 'coragem' and (_d(f).get('pb') == 'trança' or f.get('fera_veio') == 'ratazana') and any(_d(o).get('pb') == 'trança' for o in _L().de_pe(S, f['lado'])): v += 20      # atadas pelo rabo: ela não anda, e enquanto ela vive as outras não fogem
    if qual == 'coragem' and _pb(f, 'desdiz'): v += F.PB['desdiz']['coragem']      # quem desfaz o que houve não teme
    return v


@G.em('luta.protecao')
def _racha(prot, S, a, e, w, pc): return prot * .5 if e.get('fera_racha', -1) >= S['r'] else prot


def _intocavel(S, e):
    """nada fere este agora: a poça antes de alguém chegar, o que está debaixo da terra"""
    return _pb(e, 'espelho') and not _d(e).get('copia') and not _d(e).get('tocada') or bool(_d(e).get('enterrado'))


@G.em('luta.dano')
def _corta(dano, S, a, e, w):
    if _d(a).get('pb') == 'trança' and w.get('corpo') and len(_ratos_de_pe(S, a)) < F.PB['trança']['ratos']: dano = int(dano * F.PB['trança']['sozinha'])
    if _pb(a, 'leva') and w.get('corpo'): dano = int(dano * F.PB['leva']['metade'])
    if _d(a).get('pb') == 'rói' and w.get('corpo') and _metal_na_parte(S, e): dano = int(dano * F.PB['rói']['metade'])
    d = e.get('fera')
    if not d or not d.get('pb') or dano <= 0: return dano
    if _intocavel(S, e): S.setdefault('fera_dito', []); _diz1(S, e, 'intocavel', f"    o golpe passa por {e['nome']} como por água"); return 0
    if _pb(e, 'nuvem') and d.get('aberta', -1) < S['r'] and not w.get('area') and not any(x[0] == 'fogo' for x in _ess_do(S, a, w)):      # (variedade)
        t = max(1, int(e['pvmax'] * F.PB['nuvem']['teto']))
        if dano > t: _diz1(S, e, 'nuvem', f"    {e['nome']} se abre e fecha em volta do golpe: não leva mais que {t}"); dano = t
    if _pb(e, 'rói') and _de_metal(S, a, w): _diz1(S, e, 'rói', f"    o metal amolece na carapaça de {e['nome']}: entra menos da metade"); dano = max(1, int(dano * F.PB['rói']['entra']))
    if _pb(e, 'muralha') and not e['chao'] and not _aberto(S, e): _diz1(S, e, 'muralha', f"    a testa de {e['nome']} é pedra: de frente e de pé, só um quarto passa"); dano = max(1, int(dano * F.PB['muralha']['corta']))
    if _pb(e, 'trança'): dano = _nos_ratos(S, e, dano)
    return dano


@G.em('luta.vai_lancar', 30)
def _sem_voz(S, f, k, alvo): return 'está sem voz' if 'calado' in (f.get('fera_est') or {}) else None      # o preparo e a quebra que tiram a voz (com a área 2, é ela que o diz)


@G.em('luta.feitico')
def _feitico(dano, S, a, e, k, el):
    d = e.get('fera')
    if not d or dano <= 0: return dano
    if _pb(e, 'come-magia'): _engole(S, a, e, k); return 0
    if _intocavel(S, e): _diz1(S, e, 'intocavel', f"    o feitiço se perde em {e['nome']}"); return 0
    import tabelas_magia as TM
    ess = F.ELEMENTO.get(el); n = _nivel_magia(k); m = 1; area = (TM.FEITICOS.get(k) or {}).get('tipo') == 'area'
    if ess and ess == d['ess']: m = F.TEIMA
    elif ess and (d.get('q') and ess == d['q'][0] or d['ess'] and _oposta(d['ess']) == ess): m = F.FEITICO[min(3, n + (1 if d.get('pb') == 'nuvem' else 0))]
    elif d.get('pb') == 'nuvem' and area: m = F.FEITICO[min(3, n + 1)]
    if m > 1 and not _mod('elementos'):
        import magia, tabelas_feiticos as TF
        comb = max([1] + [c.get('vezes', 1) for (est, x), c in TF.COMBINA.items() if x == el and magia._esta(S, e, est)]); m = max(1, min(m, F.TETO_FEITICO / comb))
    cx = S.get('_cx')
    if cx and m != 1: cx[0 if m > 1 else 1] *= m
    dano = int(dano * m)
    if _pb(e, 'nuvem') and d.get('aberta', -1) < S['r'] and ess != 'fogo' and not area: dano = min(dano, max(1, int(e['pvmax'] * F.PB['nuvem']['teto'])))
    if _pb(e, 'muralha') and not e['chao'] and not _aberto(S, e): dano = max(1, int(dano * F.PB['muralha']['corta']))
    if _pb(e, 'trança'): dano = _nos_ratos(S, e, dano)
    return dano


@G.em('luta.cura')
def _sem_cura(g, S, e, de, tipo, k):
    s = S.get('fera_sal')
    if s and s[1] >= S['r'] and s[2] == e['lado'] and abs(e['x'] - s[0]) <= 1 and tipo != 'corpo': return 0
    if tipo == 'poção' and any(_pb(o, 'come-magia') and abs(o['x'] - e['x']) <= F.PB['come-magia']['casas'] for o in _L().inimigos(S, e)):
        _L().diz(S, f"    a poção de {e['nome']} vira água na boca: a serpe a bebeu antes"); return 0
    return g


def _diz1(S, e, que, txt):
    """uma frase, uma vez por luta e por bicho (a regra que ele acaba de mostrar)"""
    m = _d(e).setdefault('dito', [])
    if que not in m: m.append(que); _L().diz(S, txt)


# ---------- depois do golpe e do feitiço ----------
def _anota_maior(d, a, dano): m = d.setdefault('maior', {}); m[a['nome']] = max(m.get(a['nome'], 0), dano)      # o maior golpe de cada um, nesta rodada


TIPO_ELEM = {'fogo': 'fogo', 'gelo': 'gelo'}


def _soma(S, e, tipo, dano):
    """a conta do JEITO de matar (chefes.JEITO): o dano que o bicho levou, por tipo, e o último"""
    if dano <= 0: return
    m = e.setdefault('var_dano', {}); m[tipo] = m.get(tipo, 0) + dano; e['var_fim'] = tipo


@G.em('luta.golpeou')
def _golpeou(S, a, e, w, dano, parte):
    if e.get('fera'):
        d = e['fera']; d['atacada'] = S['r']
        _soma(S, e, w['golpe'] if w.get('golpe') in ('corte', 'ponta', 'impacto') else 'magia', dano)
        if dano > 0: d['engodo'] = 0; _anota_maior(d, a, dano)
        if d.get('pb') == 'nuvem' and e['estado'] == 'pe': e['sangra'] = None; e['chao'] = False; e['feridas'] = e['feridas'][:e['feridas_antes']]; e['atordoado'] = 0; e['filetes'] = [x for x in e['filetes'] if x[2] == 'fogo']
        for ess, n in list(_ess_do(S, a, w)): toca(S, a, e, ess, n)      # (variedade)
        if dano > 0 and d.get('pb') == 'rói' and 'rói' not in d['calado'] and _de_metal(S, a, w): _rói(S, a, e, w)
        if d.get('pb') == 'come-magia' and 'come-magia' not in d['calado']: _come_encanto(S, a, e, w)
    d = a.get('fera')
    if d and w.get('corpo') and dano > 0 and e['estado'] == 'pe':
        if d['k'] in F.TEIA and not d.get('teia'): d['teia'] = True; _poe(S, e, 'preso', 1, f"{a['nome']}:teia") and _L().diz(S, f"    o fio de {a['nome']} prende {e['nome']}")
        if d.get('pb') == 'rói': _rói_armadura(S, a, e, parte)
        if d.get('pb') == 'leva' and 'leva' not in d['calado'] and not d.get('levou'): _leva(S, a, e)


@G.em('luta.feiticou')
def _feiticou(S, a, e, dano, k, el):
    d = e.get('fera')
    if not d: return
    d['atacada'] = S['r']; d['engodo'] = 0; _anota_maior(d, a, dano); _soma(S, e, TIPO_ELEM.get(el, 'magia'), dano)
    ess = F.ELEMENTO.get(el)
    if ess: toca(S, a, e, ess, _nivel_magia(k))


@G.em('luta.errou')
def _errou(S, a, e, w):
    if e.get('fera'): e['fera']['atacada'] = S['r']
    if _d(a).get('pb') == 'muralha' and w.get('corpo') and a['estado'] == 'pe' and (S['lugar'].get('sem_saida') == e['lado'] or S['lugar'].get('largura') or _beira(S, e)): _na_pedra(S, a, f"{e['nome']} sai da frente, e {a['nome']} acerta a pedra")


@G.em('luta.bateu')
def _bateu(S, a, e, casas, dx):
    if _d(e).get('pb') == 'muralha' and e['estado'] == 'pe': _na_pedra(S, e, f"{e['nome']} bate de lado no que havia atrás")


def _beira(S, e):
    """há beira ou parede atrás de e? (a cena, área 11)"""
    c = _mod('cena'); return bool(c and hasattr(c, 'atras') and c.atras(S, e))


def _na_pedra(S, e, txt):
    n = F.PB['muralha']['aberto']; e['chao'] = True; e['fera']['aberto'] = max(e['fera'].get('aberto', -1), S['r'] + n - 1); _cala(S, e, 'muralha', n)
    _L().diz(S, f"    {txt}: cai, aberto, por {n} rodadas"); _aprende(S, e['fera']['k'], 'habito'); _L()._para(S, e, f"{e['nome']} está aberto")


# ---------- os problemas, um a um ----------
_CORPO_SEM_METAL = ('arco', 'besta')


def _de_metal(S, a, w):
    """a arma é de metal na parte que entra no bicho? (haste, arco, besta, punho e corpo: não; o cajado: não)"""
    if w.get('corpo') or w.get('haste') or w.get('distancia') or w is a.get('punho') or a.get('foco') and w is a.get('arma') and w.get('maos') == 2: return False
    it = S['itens'].get(w.get('item')) or {}; return it.get('tipo') != 'corpo' and it.get('nome') != 'as mãos' and it.get('familia') != 'punho'


def _rói(S, a, e, w):
    it = S['itens'].get(w['item'])
    if not it or not it.get('dur'): return
    L = _L(); era = it['dur'][0]; it['dur'][0] = max(min(1, era), era - F.PB['rói']['arma'])
    if e['estado'] != 'pe': L.diz(S, f"    {e['nome']} morde o metal: {w['nome']} perde {era - it['dur'][0]}"); return
    g = min(e['pvmax'] - e['pv'], max(1, int(e['pvmax'] * F.PB['rói']['cura']))); g = L._cura(S, e, g, e, 'corpo', 'rói'); e['pv'] += g; S['dano_r'] -= g / e['pvmax']
    L.diz(S, f"    {e['nome']} morde o metal: {w['nome']} perde {era - it['dur'][0]} e ele sara {g}")


def _metal_na_parte(S, e): return any(p.get('material') in ('malha', 'placa') for p in (e.get('partes') or {}).values()) and not e.get('bicho')


def _rói_armadura(S, a, e, parte):
    pc = (e.get('partes') or {}).get(parte)
    if not pc or pc.get('material') not in ('malha', 'placa') or e.get('bicho'): return
    it = S['itens'].get(pc['item']); era = it['dur'][0] if it and it.get('dur') else 0
    if era > 1: it['dur'][0] = max(1, era - F.PB['rói']['armadura']); _L().diz(S, f"    {a['nome']} leva um naco de {pc['nome']} ({era - it['dur'][0]})")


def _engole(S, a, e, k):
    L = _L(); c = F.PB['come-magia']; g = min(e['pvmax'] - e['pv'], max(1, int(e['pvmax'] * c['cura']))); g = L._cura(S, e, g, e, 'corpo', 'come-magia'); e['pv'] += g; S['dano_r'] -= g / e['pvmax']
    d = e['fera']; d['atacada'] = S['r']; d['papo'] = [r for r in d.get('papo', []) if r > S['r'] - c['rodadas']] + [S['r']]
    L.diz(S, f"    {e['nome']} engole o feitiço de {a['nome'] if a else 'alguém'} (+{g}: {e['pv']}/{e['pvmax']})"); _aprende(S, d['k'])
    if len(d['papo']) >= c['papo']:
        d['papo'] = []; q = int(e['pvmax'] * c['estouro']); e['pv'] -= q; e['atordoado'] = max(e['atordoado'], 9); _soma(S, e, 'magia', q); S['dano_r'] += q / e['pvmax']
        L.diz(S, f"    {e['nome']} comeu demais e ESTOURA: perde {q} e o próximo turno"); L._para(S, e, f"{e['nome']} estourou")
        if e['pv'] <= 0: e['agressor'] = a['nome'] if a else None; L._cai(S, e, q)


def _come_encanto(S, a, e, w):
    """a arma encantada ou benta que a toca volta a ser só aço até o fim da luta"""
    if w.get('corpo') or w.get('fera_nua'): return
    tinha = bool(w.get('magica') or w.get('ess') or any(k != 'nao_quebra' for k in w.get('efeitos') or {}) or a.get('benzido') or any(x.get('item') == w.get('item') for x in a.get('encantos') or []))
    if not tinha: return
    w['fera_nua'] = True; w['magica'] = False; w['ess'] = []; w['ess_fala'] = None; w['efeitos'] = {k: v for k, v in (w.get('efeitos') or {}).items() if k == 'nao_quebra'}
    a['encantos'] = [x for x in a.get('encantos') or [] if x.get('item') != w.get('item')]; a['benzido'] = False
    for s_ in a.get('fontes') or []:
        if s_.get('item') == w.get('item'): s_['efeitos'] = {k: v for k, v in s_['efeitos'].items() if k == 'nao_quebra'}
    _L().diz(S, f"    {w['nome']} de {a['nome']} fica muda: até o fim da luta, é só aço")


def _ratos_de_pe(S, e): return [o for o in _L().de_pe(S, e['lado']) if o.get('bicho') == 'ratazana' and not o.get('uni_some')]


def _nos_ratos(S, e, dano):
    """com as ratazanas de pé, o dano na trança vai inteiro para a mais perto"""
    L = _L(); R = _ratos_de_pe(S, e)
    if len(R) < F.PB['trança']['ratos']: return dano
    o = min(R, key=lambda o: (L.dist(o, e), o['pv'])); _diz1(S, e, 'trança', f"    as ratazanas se jogam na frente de {e['nome']}: o golpe vai todo nelas"); o['pv'] -= dano; o['agressor'] = e.get('agressor')
    L.diz(S, f"    {o['nome']} leva {dano} no lugar dela ({max(o['pv'], 0)}/{o['pvmax']})"); e['fera']['atacada'] = S['r']
    if o['pv'] <= 0: L._cai(S, o, dano)
    return 0


def _leva(S, a, e):
    L = _L(); bens = e.get('fera_bens') or []
    a['fera']['levou'] = [e.get('id') or e['nome'], bens[L.D.d(len(bens)) - 1] if bens else None]
    b = a['fera']['levou'][1]; L.diz(S, f"    {a['nome']} mete o focinho na carga de {e['nome']}" + (f" e sai com {_bem_diz(b)}" if b else ' e não acha o que levar')); L._para(S, e, f"{a['nome']} levou algo de {e['nome']}")


def _bem_diz(b):
    if isinstance(b, list): return b[1]
    import estado; return '1 de ' + estado.nome_bem(b)


def _engasga(S, e):
    c = F.PB['bebe-luz']; d = e['fera']; d['luzes'] = [r for r in d.get('luzes', []) if r == S['r']] + [S['r']]
    if len(d['luzes']) >= c['luzes'] and d.get('farto') != S['r']: d['farto'] = S['r']; _poe(S, e, 'pesado', c['pesado'], 'luz'); _L().diz(S, f"    {e['nome']} se engasga com tanta luz: fica pesado")


def _vela(S, f):
    """alguém do outro lado vela uma luz perto deste?"""
    v = S.get('fera_vela')
    if not v: return False
    L = _L(); g = L.por_nome(S, v[0]); return bool(g and g['estado'] == 'pe' and g['turnos_n'] <= v[1] and L.dist(g, f) <= VELAR_CASAS)


def _copia(S, e, f):
    """a poça vira quem chegou primeiro: os atributos, a mão, o PV máximo e o valor da arma (até a Épica), sem Artes nem feitiços"""
    d = e['fera']; L = _L(); w = L.arma_de(S, f); c = min(F.PB['espelho']['cat_max'], w.get('cat') or 0); fr = e['pv'] / e['pvmax']
    campos = ('atributos', 'maestria', 'nivel', 'pvmax', 'def_fixa', 'vontade_b', 'percep_b', 'agil_b', 'forca_b', 'esforcos', 'armas_corpo', 'arma', 'punho'); d['era'] = {k: e.get(k) for k in campos}
    arma = {k: v for k, v in w.items() if k not in ('ess', 'ess_fala', 'un', 'magica')}
    arma.update(nome=f"o reflexo de {w['nome']}", cat=c, mult=T.MULT[c] * (w['mult'] / T.MULT[w.get('cat') or 0]), acerto=w['acerto'] - T.BON[w.get('cat') or 0] + T.BON[c], efeitos={'nao_quebra': True}, corpo=True, item=e['arma']['item'], distancia=False, recarga=0,
                alcance=w['alcance'] if not w['distancia'] else 2)
    for k in ('atributos', 'maestria', 'nivel', 'pvmax', 'def_fixa', 'vontade_b', 'percep_b', 'agil_b', 'forca_b', 'esforcos'): e[k] = dict(f[k]) if isinstance(f.get(k), dict) else list(f[k]) if isinstance(f.get(k), list) else f.get(k)
    e.update(arma=arma, punho=arma, armas_corpo=[arma], pv=max(1, int(e['pvmax'] * fr))); d['copia'] = f['nome']
    L.diz(S, f"    {e['nome']} se levanta com o rosto de {f['nome']}, e com a força dele"); L._para(S, f, f"{e['nome']} copiou {f['nome']}"); _aprende(S, d['k'], 'habito')


def _desfaz_copia(S, e):
    d = e['fera']; d['tocada'] = True; era = d.pop('era', None)
    if era: fr = e['pv'] / e['pvmax']; e.update(era); e['pv'] = max(1, int(e['pvmax'] * fr)); d.pop('copia', None)


def _enterra(S, e): e['fera']['enterrado'] = True; e['uni_some'] = True


def _sai(S, e, x=None, morde=None, aberto=0):
    L = _L(); d = e['fera']; d.pop('enterrado', None); e.pop('uni_some', None); d['fora'] = S['r'] + 1
    if x is not None: e['x'] = x
    if aberto: d['aberto'] = S['r'] + aberto; _aprende(S, d['k'], 'habito')
    if morde: L.diz(S, f"  a terra se abre debaixo de {morde['nome']}: {e['nome']}"); w = L.arma_de(S, e); L.golpe(S, e, morde, dict(w, mult=w['mult'] * F.PB['debaixo']['bote']), livre='a terra que se abre')


# ---------- a rodada ----------
@G.em('luta.abre')
def _abre(S):
    _veste(S); L = _L()
    for e in L.de_pe(S):
        d = e.get('fera')
        if not d or not d.get('pb'): continue
        seus = L.de_pe(S, L.outro(e['lado']))
        if d['pb'] == 'debaixo' and 'debaixo' not in d['calado'] and not S.get('fera_pedra') and not d.get('engodo'): _enterra(S, e); L.diz(S, '  O chão está quieto. Não há ninguém à vista.')
        if d['pb'] == 'voz' and not {'voz', 'bote'} & set(d['calado']) and seus:
            if len(seus) == 1: seus[0]['atordoado'] = max(seus[0]['atordoado'], F.PB['voz']['sozinho']); L.diz(S, f"  Alguém conhecido chama {seus[0]['nome']} pelo nome, do lado errado")
            else:
                o = min((x for x in seus if not x.get('controla')), key=lambda x: x['vontade_b'], default=None)
                if o: _poe(S, o, 'confuso', F.PB['voz']['confuso'], e['nome']); L.diz(S, f"  {o['nome']} ouve alguém que não está aqui, e vira a cabeça")
        if d['pb'] == 'trança': _ratos(S, e, max(0, F.PB['trança']['ratos'] - sum(o.get('bicho') == 'ratazana' for o in L.de_pe(S, e['lado']))), 'saem da trança')
        if d['pb'] == 'bebe-luz' and 'escuro' in S['tempo']: d['farta'] = True      # não há luz que beber
    for f in L.de_pe(S):                                     # quem sabe a resposta e se comanda sozinho já entra com ela
        if f.get('bicho') or f.get('controla'): continue
        ini = L.inimigos(S, f) + [o for o in L.de_pe(S, L.outro(f['lado'])) if o.get('uni_some')]
        if any(_pb(e, 'rói') and _sabe(S, e['fera']['k']) for e in ini) and _de_metal(S, f, f['arma']) and f.get('arma2') and not _de_metal(S, f, f['arma2']): f['arma'], f['arma2'] = f['arma2'], f['arma']
        if any(_pb(e, 'come-magia') and _sabe(S, e['fera']['k']) for e in ini) and f.get('feiticos') and not S.get('fera_farta'): f['feiticos'] = []


def _ratos(S, e, n, como):
    """entram n ratazanas pelo buraco da trança: as da contagem do ermo (S['fera_ratos']); sem mundo, as que cabem no buraco"""
    if n <= 0: return
    import bichos; from pessoas import ficha
    L = _L(); tem = S.setdefault('fera_ratos', F.PB['trança']['no_buraco']); n = min(n, tem); S['fera_ratos'] = tem - n
    for _ in range(n):
        S['fera_rn'] = S.get('fera_rn', 0) + 1; f = ficha(bichos.bicho('ratazana', nome=f"ratazana da trança {S['fera_rn']}")); f['fera_veio'] = 'ratazana'; L._entra(S, f, e['lado'], e['x'])
        if S.get('fera_ratos_longe', 0) >= S['r']: _veste(S); f['fera']['longe'] = S['fera_ratos_longe']; f['uni_some'] = True
    if n: _veste(S); L.diz(S, f"  {n} {'ratazana' if n == 1 else 'ratazanas'} {como.replace('saem', 'sai') if n == 1 else como}")


@G.em('luta.rodada')
def _rodada(S):
    _veste(S); L = _L(); S['fera_passos'] = {}
    for e in L.de_pe(S):
        d = e.get('fera')
        if not d: continue
        d['feridas_r'] = len(e['feridas'])
        if d.get('longe') is not None and S['r'] > d['longe']: d.pop('longe'); e.pop('uni_some', None); L.diz(S, f"  {e['nome']} chega")
        if _pb(e, 'bebe-luz') and not d.get('farta') and 'escuro' not in S['tempo'] and not _velada(S):
            if S['r'] >= F.PB['bebe-luz']['feitico' if S.get('fera_luz') == 'feitiço' else 'tocha'] and S.get('fera_luz') != 'sol':
                S['tempo'].append('escuro'); S['fera_escuro'] = True; L.diz(S, f"  {e['nome']} bebe a luz: ESCURO"); _aprende(S, d['k'])
                for f in L.de_pe(S, L.outro(e['lado'])):
                    if (f.get('fera_carga') or {}).get('tocha', 0) >= 1: _gasta(f, 'tocha', 1); break
                L._para(S, e, 'a luz se apagou')


def _velada(S): v = S.get('fera_vela'); g = _L().por_nome(S, v[0]) if v else None; return bool(g and g['estado'] == 'pe' and g['turnos_n'] <= v[1])


@G.em('luta.pisou')
def _pisou(S, f, de):
    if S.get('anda') == f['nome'] and not f.get('bicho'): m = S.setdefault('fera_passos', {}); m[f['nome']] = m.get(f['nome'], 0) + abs(f['x'] - de)
    return _chegou(S, f)


def _chegou(S, f):
    """a poça copia o primeiro que chega à beira dela"""
    L = _L(); r = False
    for e in L.inimigos(S, f):
        frente = L.por_nome(S, S['fera_espelho']) if S.get('fera_espelho') else None
        if frente and frente is not f and frente['estado'] == 'pe': continue      # quem foi mandado à frente é o primeiro à beira
        if _pb(e, 'espelho') and not _d(e).get('copia') and not _d(e).get('tocada') and L.dist(e, f) <= F.PB['espelho']['casas']: _copia(S, e, f); r = True
    return r


@G.em('luta.turno')
def _turno(S, f):
    d = f.get('fera')
    if f['lado'] and not f.get('bicho'): _chegou(S, f)
    if not d: return
    if d['ess'] == 'fogo' and f['filetes']: f['filetes'] = [x for x in f['filetes'] if x[2] != 'fogo']      # o a mais da mesma essência não pega nele
    if d['ess'] == 'gelo' and (f.get('est') or {}).get('lento') and 'lento' not in (f.get('fera_est') or {}): f['est'].pop('lento', None)
    if d.get('levou') and 'leva' not in d['calado'] and not any(_esta(S, f, x) for x in ('ancorado', 'preso', 'enraizado')) and not any(o.get('agarrado') == f['nome'] for o in S['L']):
        f['estado'] = 'fugiu'; f['fera_sumiu'] = True; _L().diz(S, f"  {f['nome']} entra por uma boca que ninguém tinha visto, e some")
        _L()._para(S, f, f"{f['nome']} sumiu")
    elif d.get('levou') and d['pb'] == 'leva': _diz1(S, f, 'presa', f"    {f['nome']} procura a outra boca, e não acha")


@G.em('luta.fecha_rodada')
def _fecha(S):
    L = _L(); gritos = 0
    for e in list(S['L']):
        for est in list(e.get('fera_est') or {}):
            if e['turnos_n'] >= e['fera_est'][est][0]: _solta(S, e, est)
        d = e.get('fera')
        if not d: continue
        for x in e.get('filetes') or []:                      # o que arde e o que envenena também conta no jeito de matar
            if e['estado'] == 'pe': _soma(S, e, 'fogo' if x[2] == 'fogo' else e.get('var_fim', 'corte'), x[0])
        if e.get('veneno') and e['estado'] == 'pe': _soma(S, e, 'veneno', e['veneno'][0])
        for tr, x in list(d['calado'].items()):
            if e['turnos_n'] >= x[0] or S['r'] >= x[1]:
                _volta_traco(S, e, tr)
                if e['estado'] == 'pe': L.diz(S, f"  {e['nome']}: volta {'o que o fazia difícil' if x[2] == 'pb' else tr}")
        if e['estado'] != 'pe': continue
        pb = d.get('pb')
        if pb == 'desdiz' and 'desdiz' not in d['calado']:
            m = sum((d.get('maior') or {}).values())
            if m > 0:
                if len(e['feridas']) > d.get('feridas_r', 0): e['feridas'] = e['feridas'][:d.get('feridas_r', 0)]; e['sangra'] = None; e['chao'] = False; e['preso'] = any(p == 'pernas' and g for p, g in e['feridas'])
                g = min(int(m * F.PB['desdiz']['vezes']), e['pvmax'] - e['pv'])
                if g > 0: g = L._cura(S, e, g, e, 'corpo', 'desdiz'); e['pv'] += g; S['dano_r'] -= g / e['pvmax']; L.diz(S, f"  {e['nome']} olha a água, e o pior golpe de cada um não houve (+{g}: {e['pv']}/{e['pvmax']})"); _aprende(S, d['k'])
            elif d.get('atacada', 0) < S['r'] and S['r'] >= 3 and not S.get('fera_luta_dela'): e['estado'] = 'fugiu'; L.diz(S, f"  {e['nome']} esquece vocês e vai embora")
        d['maior'] = {}
        if pb == 'poupar' and S['r'] >= 1 and not d.get('engodo') and not any(_esta(S, e, x) for x in ('preso', 'enraizado')): e['estado'] = 'fugiu'; L.diz(S, f"  {e['nome']} já não está ali")
        if pb == 'alarme' and not d.get('engodo') and not e['abalado']: gritos += 1
        if pb == 'trança' and not S.get('fera_buraco') and S['r'] >= S.get('fera_ratos_longe', 0) and 'trança' not in d['calado']: _ratos(S, e, F.PB['trança']['saem'], 'saem do buraco')
        if pb == 'debaixo':
            if d.get('enterrado'):
                P = S.get('fera_passos') or {}; o = max((f for f in L.de_pe(S, L.outro(e['lado'])) if P.get(f['nome'])), key=lambda f: P[f['nome']], default=None)
                if o: _sai(S, e, x=o['x'], morde=o)
                elif L.de_pe(S, L.outro(e['lado'])): o = L.de_pe(S, L.outro(e['lado']))[0]; L.diz(S, f"  Ninguém andou. {e['nome']} sai às cegas, no meio de vocês"); _sai(S, e, x=o['x'], aberto=F.PB['debaixo']['aberto']); _poe(S, e, 'cego', 1, 'terra')
            elif S['r'] >= d.get('fora', 0) and not S.get('fera_pedra') and 'debaixo' not in d['calado'] and not _aberto(S, e) and not e['chao'] and not e['preso'] and not any(o.get('agarrado') == e['nome'] for o in S['L']): _enterra(S, e); L.diz(S, f"  {e['nome']} volta para debaixo da terra")
    if gritos: _grita(S, gritos)
    L._fim(S)


def _grita(S, n):
    L = _L(); era = S.get('fera_gritos', 0); S['fera_gritos'] = era + n; L.diz(S, f"  A gralha grita: {S['fera_gritos']}")
    so = [f for f in L.de_pe(S) if _d(f).get('pb') == 'alarme']; lado = so[0]['lado'] if so else 'B'
    if era < F.PB['alarme']['gritos'] <= era + n:
        esp = S.get('fera_reforco')
        if esp:
            import bichos; from pessoas import ficha
            f = ficha(bichos.bicho(esp, nome=f"{nome_esp(esp, False)} de fora")); f['fera_veio'] = esp; x = [o['x'] for o in L.de_pe(S, L.outro(lado))] or [0]; L._entra(S, f, lado, (max(x) if lado == 'B' else min(x)) + (F.PB['alarme']['casas'] if lado == 'B' else -F.PB['alarme']['casas'])); _veste(S)
            L.diz(S, f"  O TERCEIRO GRITO traz {nome_esp(esp)}"); L._para(S, f, 'chegou outro bicho'); S['fera_reforco'] = None; S['fera_chegou'] = f['nome']
        _aprende(S, so[0]['fera']['k'], 'habito') if so else None
    if so and all(_d(f).get('pb') == 'alarme' for f in L.de_pe(S, lado)) and not S.get('fera_gralha_so'):      # ficaram só elas: não lutam
        for f in so: f['estado'] = 'fugiu'
        L.diz(S, '  As gralhas levantam voo')


@G.em('luta.caiu')
def _caiu(S, e):
    if e.get('fera'): e['var_jeito'] = jeito(S, e)
    e.pop('uni_some', None) if e.get('fera') else None


def _preso_por_alguem(S, e):
    """preso de estado (rede, raiz, corrente) ou nas mãos de alguém; a perna quebrada não é captura"""
    m = e.get('fera_est') if not _mod('reacoes') else e.get('rx'); return any(x in (m or {}) and m[x][0] >= e['turnos_n'] for x in ('preso', 'enraizado')) or bool(e.get('agarrado'))


def jeito(S, e):
    """como este morreu: a chave do JEITO (corte, ponta, impacto, fogo, gelo, magia, veneno, misto, captura, sono)"""
    if _preso_por_alguem(S, e) or e['estado'] == 'rendido': return 'captura'
    if e.get('turnos_n', 0) == 0 or S.get('surpresa') == e['lado'] and S['r'] == 1: return 'sono'
    m = e.get('var_dano') or {}; t = sum(m.values()); k = max(m, key=m.get, default=None); return k if k and m[k] * 2 >= t else 'misto'


# ---------- o robô ----------
@G.em('luta.alvo')
def _alvo(S, f, limpos):
    al = S.get('fera_alvo')
    if al and S['r'] <= al[1] and f['lado'] == al[2]:
        x = next((x for x in limpos if x[0]['nome'] == al[0]), None)
        if x: return x
    if _d(f).get('pb') == 'nuvem':
        x = next((x for x in limpos if x[0].get('sangra') or any(q[2] != 'fogo' for q in x[0].get('filetes') or ())), None)
        if x: return x
    if not f.get('bicho'):
        for x in limpos:
            if _pb(x[0], 'alarme') and _sabe(S, x[0]['fera']['k']) and f['arma'].get('distancia'): return x
            if _d(x[0]).get('pb') and (_aberto(S, x[0]) or _d(x[0]).get('aberta', -1) >= S['r']): return x
    return None


@G.em('luta.decide')
def _decide(S, f, pagou):
    d = f.get('fera'); L = _L()
    if d:      # (o povo de criatura também: o esqueleto que espera a ronda, o orc que ficou no chamariz)
        if d.get('engodo', 0) > 0:
            if d.get('engodo_t') != f['turnos_n']: d['engodo_t'] = f['turnos_n']; d['engodo'] -= 1; L.diz(S, f"  {f['nome']} se entretém com o que acharam para ele")
            d['engodo_v'] = f['turnos_n']
        if d.get('engodo_v') == f['turnos_n']: return ('espera',)
        if d.get('longe') is not None or d.get('enterrado'): return ('espera',)
        pb = d.get('pb')
        if pb == 'espelho' and not d.get('copia') and 'espelho' not in d['calado'] and not d.get('tocada'): return ('espera',)
        if pb in ('alarme', 'passa', 'poupar'): return ('espera',)
        if pb == 'nuvem' and S['r'] % 2 == 0 and not any(o.get('sangra') or o.get('filetes') or o.get('veneno') for o in L.inimigos(S, f)): _diz1(S, f, 'sangue', f"  {f['nome']} roda sem achar quem sangre"); return ('espera',)
        if pb == 'nuvem' and 'água' in S['tempo']: return ('espera',)
        if pb == 'trança' and not f['chao'] and not L.alvos(S, f, L.arma_de(S, f)): return ('espera',)      # ela não anda
        return None
    if f.get('controla') or f['chao'] or f['sem_arma'] or f.get('bicho'): return None
    return _robo(S, f)


def _robo(S, f):
    """quem luta por conta e sabe a página usa a resposta que tem na mão"""
    L = _L(); outro = L.de_pe(S, L.outro(f['lado'])); carga = f.get('fera_carga') or {}
    for e in outro:
        d = e.get('fera')
        if not d: continue
        k = d['k']; pb = d.get('pb')
        if d.get('enterrado'):
            if not _sabe(S, k, 'habito'): return ('anda', 1 if e['x'] > f['x'] else -1, False, None) if S['r'] <= 2 and L._livre(S, f, f['x'] + (1 if e['x'] > f['x'] else -1), True) else None
            if _bate_chao(S, f) and not any(o.get('fera_bateu') == S['r'] for o in L.de_pe(S, f['lado'])): return ('fera', 'chão', None, None)
            return ('espera',)
        if pb == 'espelho' and not d.get('copia') and not d.get('tocada') and _sabe(S, k, 'habito'):
            fraco = min(L.de_pe(S, f['lado']), key=lambda o: (o['nivel'], o['arma'].get('cat', 0)))
            if fraco is not f and L.dist(f, e) <= F.PB['espelho']['casas'] + 2: return ('espera',)
        if pb == 'bebe-luz' and _sabe(S, k, 'habito') and 'escuro' not in S['tempo'] and not _velada(S) and not d.get('farta') and _mao_livre(f) and min((o for o in L.de_pe(S, f['lado']) if _mao_livre(o)), key=lambda o: o['nivel']) is f: return ('fera', 'velar', None, None)
        if pb == 'trança' and _sabe(S, k, 'habito') and not S.get('fera_buraco') and carga.get('lenha', 0) >= 1 and L.dist(f, e) <= 2: return ('fera', 'quebrar', e['nome'], 'estaca')
        if pb == 'muralha' and _sabe(S, k, 'habito'): f['postura'] = 'firme' if _aberto(S, e) or e['chao'] else 'defensiva'
        q = d.get('q')
        if not q or pb == 'alarme' or not _sabe(S, k, 'fraco') or L.dist(f, e) > 2: continue      # (a gralha cala-se com grão ou com flecha: apagar a própria luz por ela é perder a vez)
        for meio, m in F.MEIOS.items():
            if m['ess'] != q[0] or _recusa_meio(S, f, e, meio): continue
            if pb == 'nuvem' and q[0] == 'fogo' and d.get('aberta', -1) <= S['r'] and not any(o.get('fera_meio') == S['r'] for o in L.de_pe(S, f['lado'])): return ('fera', 'quebrar', e['nome'], meio)
            v = d['vezes'].get(q[0], 0)
            if v or d.get('ate', -1) >= S['r']: continue
            par = d['junto'].get(q[0]); outros = sum(1 for o in L.de_pe(S, f['lado']) if o is not f and not o.get('controla') and all((o.get('fera_carga') or {}).get(b, 0) >= n for b, n in m['gasta'].items()) and L.dist(o, e) <= 4)
            if _pede(e) <= 1 or _pede(e) == 2 and (par and par[0] == S['r'] and par[1] != f['nome'] or outros and not (par and par[0] == S['r'])): return ('fera', 'quebrar', e['nome'], meio)
    return None


def _mao_livre(f): w = f['arma']; return not f.get('bicho') and (w.get('maos') == 1 and not f.get('escudo') or f.get('sem_arma'))


# ---------- as ordens ----------
def _bate_chao(S, f): w = _L().arma_de(S, f); return bool(w.get('golpe') == 'impacto' or w.get('haste'))


def _recusa_meio(S, f, e, meio):
    """o porquê de f não poder usar este meio em e agora, ou None"""
    m = F.MEIOS[meio]; L = _L(); carga = f.get('fera_carga') or {}
    for b, n in m['gasta'].items():
        if carga.get(b, 0) < n: return f"{f['nome']} não tem {b} na carga"
    if meio == 'tocha' and 'chuva' in S['tempo']: return 'na chuva a tocha não pega'
    if meio == 'barulho' and not (f['arma'].get('item') and not f['sem_arma'] and not f['arma'].get('distancia') and (S['itens'].get(f['arma']['item']) or {}).get('nome') != 'as mãos' or f.get('escudo')): return 'barulho pede metal na mão'
    if meio == 'água' and not ({'chuva', 'água', 'lama'} & set(S['tempo']) or S.get('fera_brejo')): return 'não há água aqui'
    if meio == 'escuro' and 'escuro' in S['tempo']: return 'já está escuro'
    if meio == 'nome' and not _sabe(S, _d(e).get('k', ''), 'habito'): return 'ninguém aqui sabe quem ele é'
    if L.dist(f, e) > 2: return f"chegue a 2 casas ({e['nome']} está a {L.dist(f, e)})"      # a distância por último: a tela só manda andar por um meio que, chegando, serve
    return None


@G.em('luta.ordem')
def _ordem(S, f, txt):
    pal = txt.lower().split(); L = _L()
    if not pal or pal[0] not in ('quebrar', 'bater', 'velar'): return None
    if pal[:2] == ['bater', 'chão'] or pal[:3] == ['bater', 'no', 'chão']:
        if not _bate_chao(S, f): sys.exit('bater o chão pede arma de impacto ou de haste')
        S['ordens'][f['nome']] = dict(acao='var', ac=['fera', 'chão', None, None], diz='bater chão'); return f"{f['nome']} vai bater no chão"
    if pal[:2] == ['velar', 'luz']:
        if not _mao_livre(f): sys.exit('velar a luz pede uma mão livre (sem escudo, e sem arma de duas mãos)')
        if 'escuro' in S['tempo'] and not (S.get('fera_escuro') and (f.get('fera_carga') or {}).get('tocha', 0) >= 1): sys.exit('não há luz que velar' + (': acender outra pede 1 tocha na carga' if S.get('fera_escuro') else ''))
        S['ordens'][f['nome']] = dict(acao='var', ac=['fera', 'velar', None, None], diz='velar luz'); return f"{f['nome']} vai guardar a luz com a mão"
    if pal[0] != 'quebrar' or ' com ' not in txt.lower(): return None if pal[0] != 'quebrar' else sys.exit('a ordem é `quebrar ALVO com MEIO` (meios: ' + ', '.join(F.MEIOS) + ')')
    alvo, _, meio = txt[len('quebrar'):].rpartition(' com '); meio = meio.strip().lower().replace('água benta', 'água-benta').removeprefix('a ').removeprefix('o ')
    alvo = alvo.strip(); alvo = alvo[3:] if alvo.lower().startswith('em ') else alvo
    meio = {'agua': 'água', 'agua-benta': 'água-benta', 'agua benta': 'água-benta', 'lenha': 'estaca'}.get(meio, meio)
    if meio not in F.MEIOS: sys.exit(f'meio desconhecido: "{meio}" (há: {", ".join(F.MEIOS)})')
    e = L._quem_e([x for x in L.inimigos(S, f)], alvo)
    if not e: sys.exit(f'não há "{alvo}" de pé do outro lado. De pé: ' + ', '.join(x['nome'] for x in L.inimigos(S, f)))
    pq = _recusa_meio(S, f, e, meio)
    if pq and 'casas' not in pq: sys.exit(pq)
    if pq: sys.exit(pq)
    S['ordens'][f['nome']] = dict(acao='var', ac=['fera', 'quebrar', e['nome'], meio], diz=f"quebrar {e['nome']} com {meio}", alvo=e['nome']); return f"{f['nome']} vai a {e['nome']} com {meio}"


def _gasta(f, bem, n):
    c = f.setdefault('fera_carga', {}); c[bem] = max(0, c.get(bem, 0) - n); g = f.setdefault('fera_gastou', {}); g[bem] = g.get(bem, 0) + n


@G.em('luta.acao')
def _acao(S, f, ac):
    if not ac or ac[0] != 'fera': return False
    L = _L(); que = ac[1]
    if que == 'chão':
        f['fera_bateu'] = S['r']; L.diz(S, f"  {f['nome']} bate no chão, três vezes")
        for e in L.de_pe(S, L.outro(f['lado'])):
            if _d(e).get('enterrado'): L.diz(S, f"  a terra se levanta ao lado de {f['nome']}: {e['nome']} sai aberto"); _sai(S, e, x=f['x'], aberto=F.PB['debaixo']['chamado'] - 1)
            elif _d(e).get('k') == 'surucucu': _cala(S, e, 'bote', 99)
        return True
    if que == 'velar':
        if 'escuro' in S['tempo'] and S.get('fera_escuro') and (f.get('fera_carga') or {}).get('tocha', 0) >= 1: _gasta(f, 'tocha', 1); S['tempo'].remove('escuro'); S.pop('fera_escuro'); L.diz(S, f"  {f['nome']} acende outra tocha")
        S['fera_vela'] = [f['nome'], f['turnos_n'] + 1]; L.diz(S, f"  {f['nome']} guarda a luz com a mão"); return True
    e = L.por_nome(S, ac[2]); meio = ac[3]
    if not e or e['estado'] != 'pe' or e.get('uni_some'): L.diz(S, f"  {f['nome']} procura {ac[2]} e não acha"); return True
    pq = _recusa_meio(S, f, e, meio)
    if pq: L.diz(S, f"  {f['nome']} não usa {meio}: {pq}"); L._para(S, f, pq, so_controlado=True); return True
    usa(S, f, e, meio); return True


def usa(S, f, e, meio):
    """o MEIO na mão: gasta, paga o "mas" e toca o bicho com nível 1, sem dado e sem ferir"""
    L = _L(); m = F.MEIOS[meio]; f['fera_meio'] = S['r']; L.diz(S, f"  {f['nome']} vai a {e['nome']} com {meio}")
    for b, n in m['gasta'].items(): _gasta(f, b, n)
    if meio == 'sal': S['fera_sal'] = [e['x'], S['r'], f['lado']]
    if meio == 'estaca':
        f['fera_fincou'] = f['turnos_n']
        if _d(e).get('pb') == 'trança' and not S.get('fera_buraco'): S['fera_buraco'] = True; L.diz(S, f"    {f['nome']} tapa o buraco: não sai mais ratazana"); _aprende(S, e['fera']['k'], 'habito')
    if meio == 'barulho':
        if any(_d(o).get('pb') == 'alarme' for o in L.de_pe(S)): _grita(S, 1)
        S['fera_barulho'] = S.get('fera_barulho', 0) + 1
    if meio == 'escuro' or meio == 'tocha' and S.get('fera_noite') and not any((o.get('fera_carga') or {}).get('tocha', 0) for o in L.de_pe(S, f['lado'])):
        if 'escuro' not in S['tempo']: S['tempo'].append('escuro'); S['fera_escuro'] = True; L.diz(S, '    fica escuro, para todos')
    R = _mod('reacoes')
    S.pop('rx_foi', None)
    reagiu = bool(R and R.toca(S, f, e, m['ess']))
    if reagiu and S.get('rx_foi') == [e['nome'], m['ess']]: return      # a reação gastou o elemento; a que não gasta nada soma com a quebra
    if toca(S, f, e, m['ess'], 1, meio=meio):
        if e['estado'] == 'pe' and not e['atordoado'] and _d(e).get('pb') is None and not L._chefe(e): e['atordoado'] = F.MEIO_TIRA; L.diz(S, f"    {e['nome']} recua do que lhe puseram na cara: perde {F.MEIO_TIRA} ações")
    elif not reagiu and _d(e).get('pb') != 'nuvem': L.diz(S, f"    {e['nome']} não se importa" + (f" (um só não basta: {_ess_o(m['ess'])} pede mais)" if _d(e).get('q') and _d(e)['q'][0] == m['ess'] and _pede(e) > 1 and _sabe(S, _d(e)['k'], 'fraco') else ''))


@G.em('luta.recusa')
def _recusa(S, f, ac):
    if ac and ac[0] in ('anda', 'fugir') and f.get('fera_fincou') == f['turnos_n'] and f.get('fera_fincou') is not None: return f"{f['nome']} segura a estaca: neste turno não sai dali"
    return None


# ---------- a tela da luta ----------
@G.em('luta.linha')
def _linha(S, f):
    d = f.get('fera'); out = []
    if not _mod('reacoes'): out += [F.ESTADO_DIZ.get(k, k).replace('fica ', '') for k in f.get('fera_est') or () if k != 'lento' or True]
    if d:
        for tr, x in d['calado'].items():
            if x[0] < 90: n = max(1, x[0] - f['turnos_n']); out.append(f"{F.CALA_DIZ.get(tr, 'sem ' + tr)}, {n} {'rodada' if n == 1 else 'rodadas'}")
        if _aberto(S, f): out.append('ABERTO')
        if d.get('copia'): out.append(f"com o rosto de {d['copia']}")
        if d.get('engodo'): out.append('entretido')
    return out


@G.em('luta.lugar')
def _lugar(S):
    out = []
    if S.get('fera_gritos'): out.append(f"a gralha gritou {S['fera_gritos']} de {F.PB['alarme']['gritos']}")
    if any(_d(e).get('enterrado') for e in _L().de_pe(S)): out.append('algo se mexe debaixo da terra')
    if _velada(S): out.append(f"a luz está na mão de {S['fera_vela'][0]}")
    return out


@G.em('luta.opcoes')
def _opcoes(S, f):
    if any('fera' not in x for x in S['L']): S, f = G.de_lado(S, f)      # a tela da abertura vem antes do luta.abre: só olha
    _veste(S); L = _L(); out = []; vis = L.inimigos(S, f)
    if any(_d(e).get('enterrado') for e in L.de_pe(S, L.outro(f['lado']))):
        if _bate_chao(S, f): out.append(dict(k='fera/chao', nome='bater no chão', ordem='bater chão', faz='chama para você o que está debaixo da terra, já aberto' if any(_sabe(S, _d(e)['k'], 'habito') for e in L.de_pe(S, L.outro(f['lado'])) if _d(e).get('enterrado')) else '?', preco='1 ação', pode=True, porque=''))
    if any(_d(e).get('pb') == 'bebe-luz' for e in vis) and _mao_livre(f) and ('escuro' not in S['tempo'] or S.get('fera_escuro') and (f.get('fera_carga') or {}).get('tocha', 0) >= 1): out.append(dict(k='fera/velar', nome='velar a luz', ordem='velar luz', faz='a luz não se apaga até o seu próximo turno', preco='1 ação, e uma mão livre', pode=True, porque=''))
    alvo = min((e for e in vis if e.get('fera')), key=lambda e: L.dist(e, f), default=None)
    if alvo:
        d = alvo['fera']; sab = _sabe(S, d['k'], 'fraco')
        for meio, m in F.MEIOS.items():
            pq = _recusa_meio(S, f, alvo, meio); certo = sab and d.get('q') and d['q'][0] == m['ess']
            if pq and 'casas' not in pq: continue
            if meio in ('escuro', 'barulho', 'água', 'nome') and not certo: continue      # o que está sempre à mão só se mostra quando se sabe que serve
            if sab and not certo: continue
            o_, _, x = str((d.get('q') or ['', ''])[1]).partition(':'); efeito = (F.CALA_DIZ.get(x) or F.ESTADO_DIZ.get(x) or {'susto': 'se assusta', 'racha': 'racha', 'arde': 'pega fogo'}.get(o_, '')) if certo else '?'
            if certo and _pede(alvo) > 1: efeito += ' (um só não basta: dois na mesma rodada)'
            od = f"quebrar {alvo['nome']} com {meio}"; out.append(dict(k=f'fera/{meio}', nome=f'`{od}`' if pq else f'{meio} em {alvo["nome"]}', ordem=od, faz=efeito, preco='1 ação' + ''.join(f", {n} de {b}" for b, n in m['gasta'].items()) + (f"; {m['mas']}" if certo else ''), pode=not pq, porque=pq or ''))
    return out[:6]


@G.em('luta.ato')
def _ato(S, f, ac):
    if ac and ac[0] == 'fera': return {'chão': ('bate no chão', 'batem no chão'), 'velar': ('guarda a luz', 'guardam a luz')}.get(ac[1], ('vai a {a} com ' + str(ac[3]), 'vão a {a} com ' + str(ac[3])))
    return None


@G.em('luta.esconde')
def _esconde(S, o):
    d = o.get('fera')
    if d: o['fera'] = dict(d, q=d.get('q') if _sabe(S, d['k'], 'fraco') else None, ess=d['ess'] if _sabe(S, d['k'], 'fraco') else None) if not d.get('pb') or _sabe(S, d['k']) else dict(k=d['k'], ess=None, q=None, pb=None, vezes={}, calado={}, junto={})


# ---------- O PREPARO: a regra do hábito, posta na abertura da luta ----------
def aplica_preparo(S, k, inverno=False):
    """põe na luta o preparo da espécie k (tabelas_feras: p e mas). Devolve a linha da mesa, ou '' se a página não tem preparo de luta"""
    d = dados(k); p = (d or {}).get('p')
    if not p: return ''
    _veste(S); L = _L(); nome, regra, _ = p; o, _, x = regra.partition(':'); x, _, n = x.partition(':'); alvo = [e for e in S['L'] if e['estado'] == 'pe' and _d(e).get('k') == k and not e.get('fera_veio')]
    if not alvo: return ''
    lado = alvo[0]['lado']
    if o == 'engoda':
        for e in alvo[:1] if k == 'corpo-seco' else alvo: e['fera']['engodo'] = int(x)
    elif o == 'engoda_meio':
        for e in alvo[:(len(alvo) + 1) // 2]: e['fera']['engodo'] = int(x)
    elif o == 'longe' and k == 'trança-de-ratos': S['fera_ratos_longe'] = int(x)      # quem vai ao grão é o bando; ela fica
    elif o == 'longe':
        for e in alvo[(len(alvo) + 1) // 2 if len(alvo) > 1 else 0:]: e['fera']['longe'] = int(x); e['uni_some'] = True
    elif o == 'tira':
        for e in alvo: _cala(S, e, x, int(n))
    elif o == 'pega':
        dono = L.por_nome(S, S['fera_quem']) if S.get('fera_quem') else next(iter(L.de_pe(S, L.outro(lado))), None)
        for e in alvo: _poe(S, e, x, min(3, int(n)), dono['nome'] if x == 'ancorado' and dono else 'preparo', casas=99)      # o ancorado vale enquanto está de pé quem o segura: pede um nome de gente
    elif o == 'coragem':
        for e in alvo: e['coragem'] = e.get('coragem', 0) + int(x)
    elif o == 'lugar': S['lugar'][x] = lado if F.PREPARO_LADO.get(pagina(k), 'B') == 'B' else L.outro(lado)
    elif o == 'alvo':
        S['fera_alvo'] = [S.get('fera_alvo_nome') or next((f['nome'] for f in L.de_pe(S, L.outro(lado))), ''), 2, lado]; f = L.por_nome(S, S['fera_alvo'][0])
        if k == 'poça-espelho' and f:      # o que vai à frente chega primeiro à beira, e sem arma na mão: é ele que ela copia, seja quem for
            S['fera_espelho'] = f['nome']; f['sem_arma'] = True; f['arma2'] = None; e = alvo[0]; f['x'] = e['x'] + (-1 if f['x'] <= e['x'] else 1) * F.PB['espelho']['casas']
    m = F.MAS.get(pagina(k)) or {}
    for e in alvo:
        if m.get('coragem') and (inverno or not m.get('inverno')): e['coragem'] = e.get('coragem', 0) + m['coragem']
        if m.get('pv'): q = int(e['pvmax'] * m['pv']); e['pvmax'] += q; e['pv'] += q
        if m.get('enche'): e['pv'] = e['pvmax']
    if m.get('tempo') and m['tempo'] not in S['tempo']: S['tempo'].append(m['tempo'])
    if m.get('sem_saida'): S['lugar'].setdefault('sem_saida', L.outro(lado))
    if m.get('surpresa') is False: S['surpresa'] = None
    if m.get('vem'): _vem(S, *m['vem'], lado)
    quem = L.por_nome(S, S['fera_quem']) if S.get('fera_quem') else next(iter(L.de_pe(S, L.outro(lado))), None)      # quem fez o preparo
    if m.get('chama') and quem: S['fera_alvo'] = [quem['nome'], m['chama'], lado]
    if m.get('voz') and quem: _poe(S, quem, 'calado', m['voz'], 'preparo')
    if m.get('colado'):
        x0 = min(f['x'] for f in L.de_pe(S, 'B')) - 1 if lado == 'B' else 0
        for f in L.de_pe(S, L.outro(lado)): f['x'] = max(f['x'], x0)
    S['fera_preparo'] = k; return f"PREPARO: {nome}. {mas_diz(k)}."


def mas_diz(k):
    """o defeito do preparo, dito como é: o que tem regra é `o mas`; o que só a cena cobra diz que é do Mestre"""
    return ('Na cena, o Mestre julga: ' if pagina(k) in F.MAS_CENA else 'O mas: ') + dados(k)['mas']


# ======================================================================================================================================================
# O MUNDO: o que se sabe, o que se faz antes da luta, o que a luta deixa, a semana das espécies. Nada daqui fala sem o marco da etapa.
# ======================================================================================================================================================
def _cad(): import caderno; return caderno
def tipo_do_ato(E, tipo, quem, texto):
    """o que o personagem fez tem de aparecer no turno e no RETOMAR: o tipo `variedade` é só do mundo que anda sozinho e do que é do Mestre (o texto que começa por "(segredo do Mestre)")"""
    return 'investigar' if tipo == 'variedade' and not str(texto).startswith('(segredo do Mestre)') and any((E['gente'].get(q) or {}).get('jogador') for q in quem) else tipo


def _corre(E, lid, txt, quem=None, ja=()):
    """a notícia nasce no povoado mais perto de onde a coisa foi"""
    import noticias; H = _mod('chefes'); v = next(iter(H._vilas(E, lid)), None) if H and lid in E['lugares'] else None
    return noticias.nova(E, v, txt, peso=2, ja=list(ja), quem=quem) if v else []


def _aplica(E, ef, texto, onde=None, quem=(), tipo='variedade'):
    import estado; return estado.aplica(E, tipo_do_ato(E, tipo, quem, texto), ef, onde=onde, quem=list(quem), texto=texto) if ef else None
def _oculto(E, k, padrao=None): return (E['mundo'].get('oculto') or {}).get(k, padrao)
def _fm(p):
    """o que é das feras na marca da pessoa: marca['feras.X'] ou marca['feras.X.Y'] (preparo, voz, lutas, pergunta, cervo), num dict só"""
    m = {}
    for c, v in (p.get('marca') or {}).items():
        if c.startswith('feras.') and v is not None: a, _, b = c[6:].partition('.'); m.setdefault(a, {}).__setitem__(b, v) if b else m.__setitem__(a, v)
    return m
def nomes_paginas(): return list(F.FERAS) + ['dragão-da-serra', 'verme-do-brejo', 'dragão-das-grutas'] + list(F.GENTE) + list(F.NOVAS)


def efeito_diz(k):
    """o que quebra esta espécie, em palavras de mesa"""
    d = dados(k); o, _, x = d['q'][1].partition(':'); return f"{_ess_o(d['q'][0])}: {({'cala': F.CALA_DIZ, 'estado': F.ESTADO_DIZ}.get(o) or {}).get(x) or {'susto': 'se assusta', 'racha': 'racha, e o corpo todo protege a metade', 'arde': 'pega fogo'}.get(o, x)}"


def texto_pagina(k, parte=None):
    """o que o caderno escreve de uma página da espécie"""
    d = dados(k); n = nome_esp(k) if not str(k).startswith(('dragão-', 'verme-')) else 'o ' + str(k).replace('-', ' ')
    if parte == 'fraco': return f"{n}: o que o quebra é {efeito_diz(k)}"
    if parte == 'habito': return f"{n}: {d['h']}" + (f". O preparo: {d['p'][0]}" if d.get('p') else '')
    return f"{n}: {d['sinal']}"


def _cap(t): return t[:1].upper() + t[1:]
def _pag(k, parte=None): return 'esp/' + pagina(k) + (f'@{parte}' if parte else '')
def sabe(p, k, parte=None):
    """a página está escrita, e não é só o que alguém contou errado"""
    c = ((p.get('marca') or {}).get('caderno') or {}).get(_pag(k, parte)); return bool(c) and not str(c.get('t') or '').startswith(F.DIZEM)


def sabe_diz(E, pid, k):
    """a frase do encontro com uma espécie nova: o que se vê, e a resposta só se está no caderno de quem lê. None no resto (vale a frase de sempre da espécie)"""
    if k not in F.NOVAS or not G.vale(E): return None
    p = E['gente'].get(pid) or {}; t = (((p.get('marca') or {}).get('caderno') or {}).get(_pag(k, 'fraco')) or {}).get('t')
    return f"o que se vê: {dados(k)['sinal']}. " + (f"O que o quebra: {efeito_diz(k)}" if sabe(p, k, 'fraco') else _cap(t) if t else 'Ninguém aqui lhe sabe a resposta (?)')


def aprende_ef(E, pid, k, parte=None):
    """os efeitos que escrevem a página; a contada errada é reescrita"""
    if sabe(E['gente'][pid], k, parte): return []
    return [['pessoa', pid, f'marca.caderno.{_pag(k, parte)}', 'poe', dict(d=E['relogio']['dia'], t=texto_pagina(k, parte))]]


def _paginas(E): return len(nomes_paginas()) if G.vale(E) else 0


def _liga_caderno():
    import caderno; caderno.soma_total('esp', _paginas)


_liga_caderno()


# ---------- a luta se monta e se desmonta ----------
def _meu_grupo(E, S): return [f for f in S['L'] if f.get('id') in E['gente'] and f['lado'] == 'A']


@G.em('luta.cenario', 40)
def _cenario(E, S, C):
    import caca, estado
    L = _L(); _veste(S); lid = C.get('ermo') if C.get('ermo') in E['lugares'] else None; l = E['lugares'].get(lid) or {}; hab = l.get('habitat'); esc = E['relogio']['bloco'] in __import__('tabelas_mundo').ESCUROS; B = caca.bichos_de(E, lid) if lid else {}
    S['fera_ermo'] = lid; S['fera_sabe'] = sorted({c[4:] for f in _meu_grupo(E, S) for c in ((E['gente'][f['id']].get('marca') or {}).get('caderno') or {}) if c.startswith('esp/') and sabe(E['gente'][f['id']], *_abre_pag(c[4:]))})
    usam = {b for m in F.MEIOS.values() for b in m['gasta']}
    for f in S['L']:
        p = E['gente'].get(f.get('id'))
        if not p: continue
        c = p.get('carga') or {}; f['fera_carga'] = {b: q for b, q in c.items() if isinstance(q, (int, float)) and q >= 1 and (b in usam or b.startswith('metal:'))}
        if any(_d(o).get('pb') == 'leva' for o in S['L']): f['fera_bens'] = _levaveis(E, f['id'])
    S['fera_brejo'] = hab == 'brejo'; S['fera_noite'] = esc; S['fera_pedra'] = hab in ('caverna', 'ruína') or bool(C.get('masmorra'))
    luz = (((E['gente'].get(next((f['id'] for f in _meu_grupo(E, S)), None)) or {}).get('marca') or {}).get('masmorra') or {}).get('luz') if C.get('masmorra') else None
    S['fera_luz'] = 'feitiço' if (luz or {}).get('tipo') == 'feitiço' else 'sol' if not esc and not S['fera_pedra'] else 'tocha'
    if S['fera_brejo']:
        for f in S['L']:
            if _d(f).get('k') and (_d(f)['k'] in F.MOLHADO or pagina(_d(f)['k']) in F.MOLHADO): _poe(S, f, 'encharcado', 2, 'brejo')
    dela = {_d(f).get('k') for f in S['L'] if f['lado'] == 'B'}
    if lid:
        S['fera_ratos'] = max(0, B.get('ratazana', 0) - sum(f.get('bicho') == 'ratazana' for f in S['L']))
        if dela == {'gralha-sineira'}: S['fera_gralha_so'] = True
        elif B.get('gralha-sineira') and any(f.get('bicho') or f.get('povo') for f in S['L'] if f['lado'] == 'B') and 'gralha-sineira' not in dela:
            r = estado.sorte(E, f"feras|gralha|{lid}|{E['relogio']['dia']}|{E['relogio']['bloco']}")
            if r.randrange(F.PB['alarme']['em']) == 0: _pousam(S, min(B['gralha-sineira'], r.randint(*F.PB['alarme']['quantas'])))
        ref = [e for e in B if e not in dela and e != 'gralha-sineira' and (estado.especie(e) or {}).get('cat', 9) <= F.PB['alarme']['cat_max'] and not (estado.especie(e) or {}).get('chefe')]
        S['fera_reforco'] = max(ref, key=lambda e: (estado.especie(e)['cat'], estado.especie(e)['nivel'], e), default=None)
    for f in _meu_grupo(E, S):
        pr = _fm(E['gente'][f['id']]).get('preparo')
        if pr and pr.get('dia', -9) >= E['relogio']['dia'] - 1 and any(_d(o).get('k') == pr['k'] and o['lado'] == 'B' for o in S['L']):
            S['fera_quem'] = f['nome']
            if pr.get('alvo'): S['fera_alvo_nome'] = next((x['nome'] for x in S['L'] if x.get('id') == pr['alvo']), None)
            txt = aplica_preparo(S, pr['k'], inverno=estado.estacao(E) == 'inverno')
            if txt: L.diz(S, '  ' + txt)
            break


def _abre_pag(c): k, _, parte = c.partition('@'); return k, parte or None


def _vem(S, k, n, lado):
    """entram mais n da espécie k, do lado dela"""
    import bichos; from pessoas import ficha
    L = _L(); x = (max if lado == 'B' else min)(o['x'] for o in L.de_pe(S, lado))
    for i in range(n): f = ficha(bichos.bicho(k, nome=f'{dados_nome(k)} {i + 1}')); f['fera_veio'] = k; L._entra(S, f, lado, x)
def dados_nome(k): import estado; return (estado.especie(k) or {}).get('nome', k)


def _pousam(S, n):
    import bichos; from pessoas import ficha
    L = _L(); x = max(o['x'] for o in L.de_pe(S, 'B')) + 2
    for i in range(n): f = ficha(bichos.bicho('gralha-sineira', nome=f'gralha-sineira {i + 1}' if n > 1 else None)); f['fera_veio'] = 'gralha-sineira'; L._entra(S, f, 'B', x)
    _veste(S); L.diz(S, f"  {n} {'gralha-sineira pousa' if n == 1 else 'gralhas-sineiras pousam'} por perto, e {'olha' if n == 1 else 'olham'}")


def _levaveis(E, pid):
    """o que a raposa pode levar: um bem da carga, ou uma peça solta na bolsa. Nunca o que está na mão ou no corpo, nem a peça que alguma missão, obra ou encomenda nomeia"""
    import estado, json
    p = E['gente'][pid]; eq = estado.pecas(E, pid); posto = {x.get('id') for v in eq.values() for x in (v if isinstance(v, list) else [v]) if isinstance(x, dict)}
    bens = sorted(b for b, q in (p.get('carga') or {}).items() if isinstance(q, (int, float)) and q >= 1); I = E['itens']['itens']; soltas = [i for i, it in I.items() if it.get('dono') == pid and not it.get('uso') and it not in [x for v in eq.values() for x in (v if isinstance(v, list) else [v])] and i not in posto and it.get('tipo') not in ('nucleo',)]
    if soltas: preso = json.dumps([E.get('obras'), E['mundo'].get('missoes'), E['mundo'].get('encomendas'), E['mundo'].get('oculto', {}).get('feras/aposta')], ensure_ascii=False, default=str); soltas = [i for i in soltas if f'"{i}"' not in preso and not I[i].get('encomenda')]
    return bens + [[i, I[i]['nome']] for i in sorted(soltas)[:6]]


@G.em('luta.volta', 40)
def _volta(E, S, f, pid, ja):
    p = E['gente'][pid]; ef = []
    for b, n in (f.get('fera_gastou') or {}).items():
        ja_ = -sum(e[4] for e in ja if e[:3] == ['pessoa', pid, f'carga.{b}'] and e[3] == 'soma'); n = min(n, (p.get('carga') or {}).get(b, 0) - ja_)
        if n > 0: ef.append(['pessoa', pid, f'carga.{b}', 'soma', -n])
    if f['lado'] == 'A':
        for c in S.get('fera_viu') or (): ef += aprende_ef(E, pid, *_abre_pag(c))
        m = _fm(p); lutas = dict(m.get('lutas') or {})
        for k in sorted({pagina(_d(o)['k']) for o in S['L'] if o['lado'] == 'B' and o.get('fera') and not o['fera'].get('enterrado')}):
            if k in F.NOVAS: ef += aprende_ef(E, pid, k)
            lutas[k] = lutas.get(k, 0) + 1; ef.append(['pessoa', pid, f'marca.feras.lutas.{k}', 'poe', lutas[k]])
            if lutas[k] >= 3 and not any(e[2].endswith(_pag(k, 'habito')) for e in ef): ef += aprende_ef(E, pid, k, 'habito')
        if m.get('preparo'): ef.append(['pessoa', pid, 'marca.feras.preparo', 'poe', None])
    lid = S.get('fera_ermo')
    for o in S['L']:
        lv = _d(o).get('levou')
        if not lv or lv[0] != pid or not lv[1] or o['estado'] != 'fugiu' or not lid: continue
        b = lv[1]; T_ = E['lugares'][lid].get('fera_toca') or {}
        if isinstance(b, list):
            if (E['itens']['itens'].get(b[0]) or {}).get('dono') == pid: ef += [['item', b[0], 'dono', 'poe', None], ['item', b[0], 'onde', 'poe', lid], ['lugar', lid, 'fera_toca.itens', 'poe', list(T_.get('itens') or []) + [b[0]]], ['lugar', lid, 'fera_toca.de', 'poe', dict(T_.get('de') or {}, **{b[0]: pid})]]
        elif (p.get('carga') or {}).get(b, 0) - sum(-e[4] for e in ja + ef if e[:3] == ['pessoa', pid, f'carga.{b}'] and e[3] == 'soma') >= 1: ef += [['pessoa', pid, f'carga.{b}', 'soma', -1], ['lugar', lid, f'fera_toca.bens', 'poe', _mais(T_.get('bens'), {b: 1})]]
    return ef


def _mais(a, b): a = dict(a or {}); [a.__setitem__(k, a.get(k, 0) + v) for k, v in b.items()]; return a


@G.em('luta.depois', 30)
def _depois(E, S):
    import estado
    ef = []; out = []; lid = S.get('fera_ermo'); campo = S.get('fim') == 'A'; N = _mod('nucleos'); H = _mod('chefes'); ult = {}
    for f in S['L']:
        if not (f.get('bicho') or f.get('fera') or f.get('chefe_k')): continue
        if f['estado'] not in ('morto', 'caido', 'rendido'): continue
        j = f.get('var_jeito') or jeito(S, f); ult[f['nome']] = dict(jeito=j)
        if f.get('chefe_k'): ult[f['nome']]['chefe'] = f['chefe_k']
        if hasattr(N, 'humor_de'): ult[f['nome']]['humor'] = N.humor_de(S, f)
        if hasattr(H, 'partes_da_luta'): ult[f['nome']]['partes'] = H.partes_da_luta(S, f, E)
    if ult: ef.append(['mundo', 'oculto', 'feras/ult', 'poe', ult])
    m = F.MAS.get(pagina(S.get('fera_preparo'))) or {}
    if m.get('morto') and any(_d(f).get('k') == S['fera_preparo'] and f['estado'] == 'morto' for f in S['L']): ef += _corre(E, lid or estado.onde(E, estado.eu(E)), m['morto'], ja=ef)
    if lid:
        c = {}
        for f in S['L']:
            v = f.get('fera_veio')
            if v and (f['estado'] == 'morto' or campo and f['estado'] in ('caido', 'rendido')): c[v] = c.get(v, 0) + 1
        for v, n in c.items():
            n = min(n, (E['lugares'][lid].get('bichos') or {}).get(v, 0))
            if n >= 1: ef.append(['lugar', lid, f'bichos.{v}', 'soma', -n]); out.append(f"Também {'caiu' if n == 1 else 'caíram'} {n} {nome_esp(v, False) if n == 1 else (estado.especie(v) or {}).get('plural') or nome_esp(v, False) + 's'}: {'sai' if n == 1 else 'saem'} da conta do ermo")
        for f in S['L']:
            lv = _d(f).get('levou')
            if lv and lv[1] and f['estado'] == 'fugiu' and lv[0] in E['gente']: out.append(f"{f['nome']} se foi com {_bem_diz(lv[1])} de {E['gente'][lv[0]]['nome']}: está em alguma toca {estado.de(E, lid)}")
            if _d(f).get('k') == 'cervo-do-musgo' and f['estado'] == 'morto': ef.append(['lugar', lid, 'fera_cervo', 'poe', E['relogio']['dia']]); out.append('Onde ele caiu, o musgo fica cinza')
    novas = [c for c in S.get('fera_viu') or () if S.get('mundo')]
    if novas: out.append('O caderno: ' + '; '.join(texto_pagina(*_abre_pag(c)) for c in novas[:4]))
    _aplica(E, ef, '(segredo do Mestre) as feras depois da luta', onde=lid); return out


@G.em('despojo', 40)
def _despojo(E, corpos, quem, lid, como):
    """o que elas guardavam: a barriga do rói-ferro, a toca da raposa. A matéria muda de lugar, não nasce"""
    l = E['lugares'].get(lid) or {}; ef = []; ks = {c['especie'] for c in corpos}
    if not quem: return []
    if 'rói-ferro' in ks:
        for b, n in (l.get('fera_bucho') or {}).items():
            n = int(n)
            if n >= 1: ef += [['pessoa', quem[0], f'carga.{b}', 'soma', n], ['lugar', lid, f'fera_bucho.{b}', 'soma', -n]]
    if 'raposa-de-duas-tocas' in ks: ef += toca_ef(E, quem[0], lid)
    return ef


def toca_ef(E, pid, lid):
    """os efeitos de esvaziar a toca da raposa: tudo vai para quem a achou; de quem era cada peça fica escrito nela"""
    tc = E['lugares'][lid].get('fera_toca') or {}; ef = []; I = E['itens']['itens']
    for b, n in (tc.get('bens') or {}).items():
        if int(n) >= 1: ef.append(['pessoa', pid, f'carga.{b}', 'soma', int(n)])
    for i in tc.get('itens') or []:
        if i in I and not I[i].get('dono'):
            de = (tc.get('de') or {}).get(i); ef += [['item', i, 'onde', 'poe', None], ['item', i, 'dono', 'poe', pid]]
            if de and de != pid: ef.append(['item', i, 'historia', 'junta', f"Dia {E['relogio']['dia']}: achada numa toca {__import__('estado').de(E, lid)}; era de {E['gente'].get(de, {}).get('nome', 'alguém')}"])
    return ef + [['lugar', lid, 'fera_toca', 'poe', {}]] if ef else []


# ---------- antes da luta: o que está à frente ----------
def a_frente(E, pid):
    """o bicho à frente de quem comanda, seja na caça, na estrada ou na masmorra: dict(onde, esps, n, viu (o grupo viu primeiro?), lid, desfaz(texto)), ou None"""
    p = E['gente'][pid]; m = p.get('marca') or {}
    import caca, estado
    s = caca.saida(p)
    if s and s['fase'] == 'encontro' and not s['encontro'].get('toca'):
        def desfaz(txt, mais=(), restam=None):
            t = dict(s, fase='procura', encontro=None); t['restam'] = s['restam'] if restam is None else restam; caca._marca(E, pid, t, txt, mais=mais)
        return dict(onde='caça', esps=[s['encontro']['especie']], n=s['encontro']['n'], viu=s['encontro']['viu'] == 'caçador', lid=s['ermo'], desfaz=desfaz, s=s, com=s.get('com') or [], segue='`caca.py segue` ou `caca.py volta`', ataca='`caca.py atacar`')
    v = m.get('viagem')
    if isinstance(v, dict) and v.get('de') is None and v.get('fase') == 'encontro' and (v.get('encontro') or {}).get('tipo') == 'bicho':
        import viagem
        def desfaz(txt, mais=(), restam=None): viagem._marca(E, pid, dict(v, fase='anda', encontro=None), txt, mais=mais)
        return dict(onde='estrada', esps=[v['encontro']['especie']], n=v['encontro']['n'], viu=v['encontro']['viu'] == 'nós', lid=v['encontro'].get('ermo') or v['estrada'], desfaz=desfaz, s=v, com=v.get('com') or [], segue='`viagem.py segue`', ataca='`viagem.py atacar`')
    d = m.get('masmorra')
    if isinstance(d, dict) and d.get('de') is None and d.get('fase') == 'encontro' and not d['encontro'].get('ouviu'):
        import masmorra
        def desfaz(txt, mais=(), restam=None): masmorra._marca(E, pid, dict(d, fase='anda', encontro=None), txt, mais=mais)
        es = [e for e in d['encontro'].get('n') or {}]; dr = masmorra._dragao(E, d['encontro']['sala'])
        if d['encontro'].get('dragao') and dr: es = [pagina({'serra': 'dragão-da-serra', 'brejo': 'verme-do-brejo', 'grutas': 'dragão-das-grutas'}.get(dr.get('tipo'), ''))] + es
        if d['encontro'].get('chefe'): es = [d['encontro']['chefe']] + es
        return dict(onde='masmorra', esps=es, n=sum((d['encontro'].get('n') or {}).values()) or 1, viu=d['encontro']['viu'] == 'grupo', lid=d['encontro']['sala'], desfaz=desfaz, s=d, com=[x for x in d.get('com') or []], segue='`masmorra.py ver`', ataca='`masmorra.py atacar`')
    return None


def _qual(fr, quero=None):
    """a espécie com página, entre as que estão à frente"""
    es = [e for e in fr['esps'] if dados(e)]
    if quero: es = [e for e in es if quero in (e, pagina(e), nome_esp(e, False))] or sys.exit(f'"{quero}" não está à frente')
    return es[0] if es else sys.exit('não há o que ler no que está à frente')


def _passa_tempo(E, pid, fr, txt):
    """espiar custa: 1 bloco da procura na caça, 1 na estrada, os lances de esperar escondido na masmorra"""
    import ato
    if fr['onde'] == 'masmorra':
        import masmorra; d = dict(fr['s'], lances=fr['s'].get('lances', 0) + masmorra.K.CUSTO['esperar']); masmorra._marca(E, pid, d, txt); fr['s'] = d; return
    ato.passa(E, pid, 1, 'cacar' if fr['onde'] == 'caça' else 'viagem', esforco='leve', texto=txt, com=[c for c in fr['com'] if E['gente'].get(c, {}).get('estado') == 'vivo'], uso='caça' if fr['onde'] == 'caça' else 'estrada')


def espia(E, pid, quero=None):
    """espiar sem ser visto: o hábito (e, com sobra, o que o quebra)"""
    import caca, estado, teste
    fr = a_frente(E, pid) or sys.exit('não há bicho à frente para espiar')
    if not fr['viu']: sys.exit('ele já viu você: só se espia quem não sabe que é olhado')
    k = _qual(fr, quero); p = E['gente'][pid]; cat = (estado.especie(k) or {}).get('cat', 5 if str(k).startswith(('dragão-', 'verme-')) else 3)
    if sabe(p, k, 'habito') and sabe(p, k, 'fraco'): sys.exit(f'você já sabe o que há para saber de quem está à frente ({nome_esp(k, False)}): `caderno.py ver`')
    if fr['onde'] == 'caça' and fr['s']['restam'] < 1: sys.exit('não resta bloco de procura: espiar gasta um')
    contra = F.ESPIA['base'] + F.ESPIA['cat'] * cat; _passa_tempo(E, pid, fr, f"{p['nome']} espia {nome_esp(k)}")
    if E['gente'][pid]['estado'] != 'vivo': return 'Você não viu o fim.'
    r = teste.rola(E, f'espiar {nome_esp(k)}', 'Percepção', contra, mais=caca.mao(E['gente'][pid]), quem=pid); L = [teste.diz(E, r)]; m = r['total'] - contra; fr2 = a_frente(E, pid) or fr
    resto = fr['s']['restam'] - 1 if fr['onde'] == 'caça' else None
    if m >= 0:
        ef = aprende_ef(E, pid, k, 'habito') + aprende_ef(E, pid, k) + (aprende_ef(E, pid, k, 'fraco') if m >= F.ESPIA['sobra'] or sabe(p, k, 'habito') else [])
        if fr['onde'] == 'caça': ef.append(['pessoa', pid, 'marca.caca', 'poe', dict(caca.saida(E['gente'][pid]), restam=resto)])
        _aplica(E, ef, f"{p['nome']} aprende o que {nome_esp(k)} faz quando ninguém olha", onde=fr['lid'], quem=[pid], tipo='cacar' if fr['onde'] == 'caça' else 'variedade')
        L += [_cap(texto_pagina(k, 'habito')) + '.'] + ([_cap(texto_pagina(k, 'fraco')) + '.'] if sabe(E['gente'][pid], k, 'fraco') else ['O que o quebra: ?'])
        L.append(f"Ele não viu você. `feras.py prepara` usa o que você viu · {fr['ataca']}")
    elif m <= F.ESPIA['visto'] and fr['onde'] == 'caça':
        import tabelas_caca as K
        s = dict(fr['s'], restam=resto, encontro=dict(fr['s']['encontro'], viu='bicho', margem=0)); s['encontro']['investe'] = estado.sorte(E, f'caca|{pid}|investe|{resto}|espia').random() < K.indole(k)[1]; s['encontro']['persegue'] = s['encontro']['investe']
        caca._marca(E, pid, s, f'{nome_esp(k)} vê quem o espiava'); L.append('Um galho, e ele VIU VOCÊ. `caca.py atacar` · `caca.py deixar` · `caca.py fugir`')
    else: fr2['desfaz'](f"{nome_esp(k)} vai embora antes de mostrar alguma coisa", restam=resto); L.append(f"Ele levanta a cabeça e vai embora. {fr['segue']}")
    return '\n'.join(L)


def preparo_diz(p, k):
    """a linha do preparo desta espécie para a tela: o que custa e o mas; "?" se o hábito não está no caderno"""
    d = dados(k)
    if not d.get('p'): return ''
    if not sabe(p, k, 'habito'): return f"O que {nome_esp(k)} faz sempre: ?"
    import estado
    return f"{d['p'][0]}" + (' (gasta ' + ', '.join(f'{n} de {estado.nome_bem(b)}' for b, n in d['p'][2].items()) + ')' if d['p'][2] else '') + '; ' + mas_diz(k)[0].lower() + mas_diz(k)[1:]


PEDE_PREPARO = {      # o que a coluna `mas` ou o nome do preparo exige de antemão: (a conta, a frase da recusa)
    'corça': ('bloco', (1,), 'só na alvorada'), 'homem-lagarto': ('bloco', (1,), 'só na alvorada'), 'vampiro': ('dia', None, 'só com o sol alto'), 'surucucu': ('haste', None, 'pede arma de haste ou cajado na mão'), 'raposa-de-duas-tocas': ('com', None, 'pede um companheiro para a outra boca')}


def prepara(E, pid, quero=None, alvo=None):
    """usa o hábito que se sabe, uma vez por encontro: gasta na hora, e vale na luta que abrir agora (ou não há luta: `poupa`)"""
    import caca, estado, tabelas_mundo as M
    fr = a_frente(E, pid) or sys.exit('não há bicho à frente')
    if not fr['viu']: sys.exit('ele já viu você: o preparo pede ter visto primeiro')
    k = _qual(fr, quero); d = dados(k); p = E['gente'][pid]
    if _fm(p).get('preparo') and _fm(p)['preparo'].get('lid') == fr['lid'] and _fm(p)['preparo'].get('bl') == fr['s'].get('restam', fr['s'].get('lances')): sys.exit('um preparo por encontro: este já está feito')
    if not d.get('p'): sys.exit(f'não há o que preparar contra {nome_esp(k)}')
    if not sabe(p, k, 'habito'): sys.exit(f'você não sabe o que {nome_esp(k)} faz sempre: `feras.py espia`, ou `feras.py pergunta PID {pagina(k)}`')
    nome, regra, gasta = d['p']; o, _, x = regra.partition(':'); bl = E['relogio']['bloco']; pq = PEDE_PREPARO.get(k)
    if pq:
        w = estado.pecas(E, pid).get('arma') or {}
        ok = {'bloco': lambda: bl in pq[1], 'dia': lambda: bl not in M.ESCUROS, 'haste': lambda: (T.FAMILIAS.get(w.get('familia')) or {}).get('haste') or w.get('familia') == 'cajado' or w.get('tipo') == 'foco', 'com': lambda: bool(fr['com'])}[pq[0]]()
        if not ok or k == 'homem-lagarto' and estado.estacao(E) == 'verão': sys.exit(f'{nome}: {pq[2]}')
    for b, n in gasta.items():
        if (p.get('carga') or {}).get(b, 0) < n: sys.exit(f"{nome}: pede {n} de {estado.nome_bem(b)} na carga ({p['nome']} tem {(p.get('carga') or {}).get(b, 0):g})")
    enc = []
    if k == 'serpe-do-lodo':      # um encantado à frente: a peça dorme sete dias (sem efeito) e volta
        enc = [i for i, it in E['itens']['itens'].items() if it.get('dono') == pid and (it.get('efeitos') or it.get('encantos')) and it.get('dur', [1])[0] > 0] or sys.exit(f'{nome}: pede uma peça encantada sua')
    alvo = alvo or (min([pid] + fr['com'], key=lambda c: E['gente'][c]['nivel']) if k == 'poça-espelho' else pid)
    if o == 'alvo' and alvo not in [pid] + fr['com']: sys.exit(f'"{alvo}" não está aqui: o preparo escolhe um dos seus')
    ef = [['pessoa', pid, f'carga.{b}', 'soma', -n] for b, n in gasta.items()]; m = F.MAS.get(pagina(k)) or {}; lid = fr['lid']; l = E['lugares'].get(lid) or {}
    ganha = m.get('outro') or k
    if m.get('conta') and (l.get('bichos') or {}).get(ganha) is not None and l['bichos'][ganha] < (l.get('teto') or {}).get(ganha, 0): ef.append(['lugar', lid, f'bichos.{ganha}', 'soma', m['conta']])
    if o == 'aposta':
        _aplica(E, ef + [['pessoa', pid, 'marca.feras.preparo', 'poe', dict(k=k, dia=E['relogio']['dia'], lid=lid, bl=fr['s'].get('restam', fr['s'].get('lances')), aposta=True)]], f"{p['nome']} chama {nome_esp(k)} para uma aposta", onde=lid, quem=[pid])
        return f"Ele senta. `feras.py aposta braço|enigma|pedra` (contra {F.APOSTA['contra']}: Força, Vontade ou Agilidade). {mas_diz(k)}."
    if o == 'poupa':
        if k == 'cervo-do-musgo': ef.append(['pessoa', pid, 'marca.feras.cervo', 'poe', dict(lid=lid, dia=E['relogio']['dia'])])
        if k == 'alma-penada': import ato; ato.passa(E, pid, 1, 'esperar', esforco='leve', texto=f"{p['nome']} ouve até o fim", com=fr['com'])
        (a_frente(E, pid) or fr)['desfaz'](f"{p['nome']}: {nome}. {nome_esp(k)} deixa passar", mais=ef)
        return f"PREPARO: {nome}. Não há luta. {mas_diz(k)}." + (' `feras.py seguir cervo`, agora, se quiser ver aonde ele vai.' if k == 'cervo-do-musgo' else '') + f" {fr['segue']}"
    if m.get('passa'):      # o preparo que gasta tempo: um bloco da procura, um da estrada, ou os lances de esperar
        if fr['onde'] == 'caça' and fr['s']['restam'] < 1: sys.exit('não resta bloco de procura: este preparo gasta um')
        _passa_tempo(E, pid, fr, f"{p['nome']}: {nome}")
        if fr['onde'] == 'caça': fr['s'] = dict(caca.saida(E['gente'][pid]) or fr['s'], restam=fr['s']['restam'] - 1); ef.append(['pessoa', pid, 'marca.caca', 'poe', fr['s']])
    ef.append(['pessoa', pid, 'marca.feras.preparo', 'poe', dict(k=k, dia=E['relogio']['dia'], lid=lid, bl=fr['s'].get('restam', fr['s'].get('lances')), **({'alvo': alvo} if o == 'alvo' else {}), **({'peca': enc[0]} if enc else {}))])
    if m.get('sabe'): ef += _corre(E, lid, m['sabe'].format(nome=p['nome']), pid)
    if enc: ef.append(['pessoa', pid, f'marca.feras.dorme.{enc[0]}', 'poe', E['relogio']['dia'] + 7])
    _aplica(E, ef, f"{p['nome']} se prepara para {nome_esp(k)}: {nome}", onde=lid, quem=[pid], tipo='cacar' if fr['onde'] == 'caça' else 'variedade')
    return f"PREPARO: {nome}" + (f" (quem vai à frente é {E['gente'][alvo]['nome']})" if o == 'alvo' else '') + (f" ({E['itens']['itens'][enc[0]]['nome']} fica no chão, à vista)" if enc else '') + f". {mas_diz(k)}. Vale na luta que abrir agora: {fr['ataca']}"


@G.em('luta.cenario', 41)
def _isca_dorme(E, S, C):
    """a peça largada como isca dorme sete dias: na luta, é só aço"""
    for f in _meu_grupo(E, S):
        dorme = {i for i, d in (_fm(E['gente'][f['id']]).get('dorme') or {}).items() if d >= E['relogio']['dia']}
        for w in (f.get('arma'), f.get('arma2')):
            if w and (S['itens'].get(w.get('item')) or {}).get('id', w.get('item')) in dorme: _come_encanto(S, f, {'fera': {}}, w)


def aposta(E, pid, jogo=None):
    import estado, teste
    fr = a_frente(E, pid); pr = _fm(E['gente'][pid]).get('preparo') or {}; A = F.APOSTA; p = E['gente'][pid]; dev = _oculto(E, 'feras/aposta') or {}
    if not fr or not pr.get('aposta') or pr.get('lid') != fr['lid']: sys.exit('a aposta é com o gigante à frente, depois de `feras.py prepara`')
    if jogo not in A['jogos']: sys.exit(f"a aposta é de {', '.join(A['jogos'])}")
    eq = estado.pecas(E, pid); mao = [x for x in (eq.get('arma'),) if x]; I = E['itens']['itens']
    minhas = sorted((i for i, it in I.items() if it.get('dono') == pid and it not in mao and it.get('tipo') != 'nucleo'), key=lambda i: (-I[i].get('cat', 0), i)); perdida = [i for i, x in dev.items() if x['de'] == pid and x['lid'] == fr['lid'] and i in I]
    cedo = [i for i in perdida if E['relogio']['dia'] < dev[i]['dia'] + A['revanche']]; perdida = [i for i in perdida if i not in cedo]
    if not minhas and not perdida: sys.exit('você não tem o que apostar além do que está na mão')
    r = teste.rola(E, f'a aposta com o gigante ({jogo})', A['jogos'][jogo], A['contra'], quem=pid); L = [teste.diz(E, r)]; ef = [['pessoa', pid, 'marca.feras.preparo', 'poe', None]]
    if r['passou']:
        if perdida: i = perdida[0]; ef += [['item', i, 'onde', 'poe', None], ['item', i, 'dono', 'poe', pid], ['mundo', 'oculto', 'feras/aposta', 'poe', {k: v for k, v in dev.items() if k != i}]]; L.append(f"Ele devolve {I[i]['nome']}, e abre passagem.")
        else:
            nova = _pagina_nova(E, pid, fr['lid']); ef += aprende_ef(E, pid, *nova) if nova else []; L.append('Ele ri, abre passagem' + (f", e conta uma coisa: {texto_pagina(*nova)}." if nova else '.'))
    elif minhas:
        i = minhas[0]; ef += [['item', i, 'dono', 'poe', None], ['item', i, 'onde', 'poe', fr['lid']], ['mundo', 'oculto', 'feras/aposta', 'poe', dict(dev, **{i: dict(de=pid, lid=fr['lid'], dia=E['relogio']['dia'])})]]; L.append(f"Perdeu, paga: ele fica com {I[i]['nome']}. A revanche vale do Dia {E['relogio']['dia'] + A['revanche']} em diante, aqui mesmo.")
    else: L.append('Perdeu, e não há mais o que pagar. Ele aponta o caminho de volta.')
    fr['desfaz'](f"{p['nome']} aposta com o gigante: {'ganha' if r['passou'] else 'perde'}", mais=ef); return '\n'.join(L + [fr['segue']])


def _pagina_nova(E, pid, lid):
    """uma página que ele não tem, de uma espécie que vive por ali: primeiro o hábito, depois o que a quebra"""
    import caca, estado
    p = E['gente'][pid]; ks = [k for k in sorted(caca.bichos_de(E, lid)) if dados(k)] if lid in E['lugares'] else []; ks += [k for k in nomes_paginas() if k not in ks and k in (E['lugares'].get(lid) or {}).get('teto', {})]
    L = [(k, parte) for parte in ('habito', 'fraco') for k in ks if not sabe(p, k, parte)]; return L[estado.sorte(E, f'feras|conta|{pid}|{lid}').randrange(len(L))] if L else None


# ---------- perguntar ----------
def conta_mato(E, q):
    """esta pessoa conhece o mato? (a categoria até onde vai o que ela sabe, ou None)"""
    import caca
    papel = str(q.get('papel') or '') + ' ' + str((q.get('classe') or {}).get('nome', '')) + ' ' + str((q.get('classe') or {}).get('chave', ''))
    return 1 + caca.mao(q) // F.PERGUNTA['mao'] if any(x in papel for x in F.CONTAM) or caca.mao(q) >= 2 or q.get('idade', 0) >= F.IDADE else None


def pergunta(E, pid, quem, k, paga='prata'):
    import caca, estado, gente
    q = E['gente'].get(quem) or sys.exit(estado.falta_pessoa(quem)); p = E['gente'][pid]; k = pagina(k); P = F.PERGUNTA
    if k not in nomes_paginas(): k = next((x for x in nomes_paginas() if nome_esp(x, False) == k), None) or sys.exit(f'ninguém ouviu falar de "{k}"')
    estado.presente(E, pid, 'perguntar')
    if q['estado'] != 'vivo' or q['lugar'] != p['lugar'] or estado.fora(E, quem) or quem == pid: sys.exit(f"{q['nome']} não está aqui")
    ate = conta_mato(E, q); cat = (estado.especie(k) or {}).get('cat', 5 if k.startswith(('dragão-', 'verme-')) else 3)
    if ate is None: sys.exit(f"{q['nome']} não conhece bicho: pergunte a quem caça, a quem colhe, a um druida ou a um velho")
    perto = {e for v in caca.ermos(E, q['lugar']) for e in caca.bichos_de(E, v)}
    if cat > ate or not (k in perto or any(pagina(e) == k for e in perto)): sys.exit(f"{q['nome']} coça a cabeça: disso, não sabe nada")
    ult = (_fm(p).get('pergunta') or {}).get(quem, -99)
    if E['relogio']['dia'] - ult < P['dias']: sys.exit(f"{q['nome']} já contou o que tinha esta semana (volte no Dia {ult + P['dias']})")
    parte = 'habito' if not sabe(p, k, 'habito') else 'fraco' if not sabe(p, k, 'fraco') else sys.exit(f'{q["nome"]} não sabe mais do que você sobre {nome_esp(k)}')
    ef = [['pessoa', pid, f'marca.feras.pergunta.{quem}', 'poe', E['relogio']['dia']]]
    if paga == 'página':
        minha = next(((c, x) for c, x in sorted(((p.get('marca') or {}).get('caderno') or {}).items()) if x and c.startswith('esp/') and '@' in c and not _cad().sabe(q, c) and not str(x.get('t')).startswith(F.DIZEM)), None) or sys.exit(f"você não tem página de bicho que {q['nome']} já não saiba: paga-se em prata")
        ef.append(['pessoa', quem, f'marca.caderno.{minha[0]}', 'poe', dict(d=E['relogio']['dia'], t=minha[1]['t'])]); preco = f"em troca, você conta: {minha[1]['t']}"
    else:
        n = P['prata'] * P['vezes'] ** cat
        if p.get('moedas', 0) < n: sys.exit(f"{q['nome']} pede {n} de prata, e você tem {p.get('moedas', 0)} (ou uma página sua: `feras.py pergunta {quem} {k} página`)")
        ef += [['pessoa', pid, 'moedas', 'soma', -n], ['pessoa', quem, 'moedas', 'soma', n]]; preco = f'{n} de prata'
    if parte == 'fraco' and gente.opiniao(E, quem, pid)[0] <= P['odeia']:      # quem o odeia conta errado: a fraqueza de outro bicho, nunca o perigo
        ks = [x for x in F.FERAS if dados(x)['q'][0] != dados(k)['q'][0]]; o = ks[estado.sorte_fixa(E, f'feras|mente|{quem}|{k}').randrange(len(ks))]; t = F.DIZEM + f"{nome_esp(k)} não aguenta {efeito_diz(o)}"
        ef.append(['pessoa', pid, f'marca.caderno.{_pag(k, parte)}', 'poe', dict(d=E['relogio']['dia'], t=t)])
    else: t = texto_pagina(k, parte); ef += aprende_ef(E, pid, k, parte)
    _aplica(E, ef, f"{p['nome']} pergunta a {q['nome']} sobre {nome_esp(k)}", onde=p['lugar'], quem=[pid, quem]); return f"{q['nome']} conta ({preco}). {t[:1].upper() + t[1:]}."


# ---------- os sinais, a voz, o cervo ----------
def _sinal(E, pid, lid):
    """um sinal por saída: de uma espécie que mora ali e de que ele ainda não sabe o hábito (as novas primeiro)"""
    import caca, estado
    p = E['gente'][pid]; ks = [k for k in sorted(caca.bichos_de(E, lid)) if dados(k) and not sabe(p, k, 'habito')]; ks = [k for k in ks if k in F.NOVAS] or ks
    return f"Pelo caminho: {dados(ks[estado.sorte(E, f'feras|sinal|{lid}').randrange(len(ks))])['sinal']}." if ks else ''


def _voz(E, pid, lid, junto):
    """alguém que ele conhece, e que está longe, o chama no escuro"""
    import caca, estado, gente, tabelas_mundo as M
    if E['relogio']['bloco'] not in M.ESCUROS or lid not in E['lugares'] or not caca.bichos_de(E, lid).get('chama-nome'): return ''
    m = _fm(E['gente'][pid]).get('voz') or {}
    if E['relogio']['dia'] - m.get('dia', -999) < F.VOZ['dias']: return ''
    r = estado.sorte(E, f'feras|voz|{pid}|{lid}')
    if r.randrange(F.VOZ['em']): return ''
    aqui = E['gente'][pid]['lugar']; cs = sorted(q for q in gente.lacos_de(E, pid) if q in E['gente'] and q not in junto and (E['gente'][q]['estado'] != 'vivo' or E['gente'][q]['lugar'] != aqui)) or sorted({x['de'] for x in E['gente'][pid].get('memoria') or [] if x.get('de') in E['gente'] and E['gente'][x['de']]['lugar'] != aqui} - set(junto))
    if not cs: return ''
    q = cs[r.randrange(len(cs))]; _aplica(E, [['pessoa', pid, 'marca.feras.voz', 'poe', dict(dia=E['relogio']['dia'], bloco=E['relogio']['bloco'], lid=lid, quem=q, aberta=True)]], f"uma voz chama {E['gente'][pid]['nome']} no escuro", onde=lid, quem=[pid])
    return f"NO ESCURO, a voz de {E['gente'][q]['nome']} chama {E['gente'][pid]['nome']} pelo nome, duas vezes, longe da trilha. `feras.py voz vai` · `voz cala` · `voz pergunta`"


@G.em('ermo.entra', 40)
def _entra(E, pid, lid):
    import caca
    com = (caca.saida(E['gente'][pid]) or {}).get('com') or []; return [x for x in (_sinal(E, pid, lid) if lid in E['lugares'] else '', _voz(E, pid, lid, com)) if x]


@G.em('viagem.bloco', 40)
def _bloco_estrada(E, pid, v):
    import estado
    ermo = E['lugares'].get(v.get('estrada'), {}).get('passa'); out = []
    if ermo not in E['lugares']: return []
    if v.get('feitos') == 1 and estado.sorte(E, f'feras|sinal|{pid}|{ermo}|estrada').randrange(4) == 0: out.append(_sinal(E, pid, ermo))
    return [x for x in out + [_voz(E, pid, ermo, v.get('com') or [])] if x]


def voz(E, pid, que=None):
    import caca, estado, teste, tabelas_mundo as M
    p = E['gente'][pid]; m = _fm(p).get('voz') or {}
    if not m.get('aberta') or estado.agora(E) - ((m['dia'] - 1) * M.BLOCOS_DIA + m['bloco']) > 2: sys.exit('ninguém está chamando')
    if que not in ('vai', 'cala', 'pergunta'): sys.exit('`feras.py voz vai`, `voz cala` ou `voz pergunta`')
    fecha = [['pessoa', pid, 'marca.feras.voz', 'poe', dict(m, aberta=False)]]; lid = m['lid']; quem = E['gente'].get(m['quem'], {}).get('nome', 'alguém')
    if que == 'cala': _aplica(E, fecha, f"{p['nome']} não responde à voz", onde=lid, quem=[pid]); return f'Você não responde. A voz de {quem} chama mais uma vez, e desiste.'
    L = []; viu = 'caçador'
    if que == 'pergunta':
        r = teste.rola(E, f'perguntar à voz o que só {quem} saberia', 'Vontade', F.VOZ['contra'], quem=pid); L.append(teste.diz(E, r)); fecha += aprende_ef(E, pid, 'chama-nome', 'habito') if r['passou'] else []
        L.append('A voz só repete o seu nome. Não é ele, e você sabe de onde vem: você o vê PRIMEIRO.' if r['passou'] else f'Era a voz de {quem}. Você já deu três passos quando pensa em perguntar.'); viu = 'caçador' if r['passou'] else 'bicho'
    else: viu = 'alcançado'; L.append(f'Você vai até a voz de {quem}. Ela vem de trás.')
    if not caca.bichos_de(E, lid).get('chama-nome'): _aplica(E, fecha, 'a voz se cala', onde=lid, quem=[pid]); return '\n'.join(L + ['Não há ninguém ali.'])
    s = caca.saida(p); v = (p.get('marca') or {}).get('viagem')
    if s and s['fase'] == 'procura':
        enc = dict(especie='chama-nome', n=1, viu=viu, margem=0, escuro=True, investe=True, persegue=True); caca._marca(E, pid, dict(s, fase='encontro', encontro=enc), 'o que chamava aparece', mais=fecha)
        if viu == 'alcançado': return caca._luta_abre(E, pid, 'perto', {}, 'A', [], L)['texto']
        return '\n'.join(L + caca._le_encontro(E, pid, enc, s['restam']))
    if isinstance(v, dict) and v.get('fase') == 'anda' and v.get('de') is None:
        import viagem
        enc = dict(tipo='bicho', especie='chama-nome', n=1, viu='nós' if viu == 'caçador' else 'eles', ermo=lid, escuro=True); viagem._marca(E, pid, dict(v, fase='encontro', encontro=enc), 'o que chamava aparece', mais=fecha)
        return '\n'.join(L + [viagem._luta_abre(E, pid, 'perto', 'A') if viu == 'alcançado' else viagem.le(E, pid)])
    _aplica(E, fecha, 'a voz se cala', onde=lid, quem=[pid]); return '\n'.join(L + ['Quando você chega, já não há nada.'])


def segue_cervo(E, pid):
    import ato, caca, estado, tabelas_mundo as M
    p = E['gente'][pid]; m = _fm(p).get('cervo') or {}; lid = m.get('lid'); s = caca.saida(p); d = E['relogio']['dia']; C_ = F.CERVO
    if not s or s['ermo'] != lid or d - m.get('dia', -99) > 1 or m.get('feito'): sys.exit('não há cervo a seguir: ele só leva quem o deixou ir, e na mesma hora')
    if s['fase'] != 'procura' or s['restam'] < 1: sys.exit('seguir gasta 1 bloco da procura')
    ult = (_fm(p).get('cervo_ult') or -999)
    if d - ult < C_['dias']: sys.exit('ele já o levou uma vez nesta estação')
    ato.passa(E, pid, 1, 'cacar', esforco='leve', texto=f"{p['nome']} segue o cervo", com=s.get('com') or [], uso='caça'); ef = [['pessoa', pid, 'marca.caca', 'poe', dict(s, restam=s['restam'] - 1)], ['pessoa', pid, 'marca.feras.cervo', 'poe', dict(m, feito=True)], ['pessoa', pid, 'marca.feras.cervo_ult', 'poe', d]]
    L = ['Ele anda sem pressa, e para quando você para.']; Tm = _mod('terras')
    if hasattr(Tm, 'lugar_do_cervo'): L += Tm.lugar_do_cervo(E, pid, lid)
    else:
        ervas = [b for b in sorted(caca.coleta_de(E, lid), reverse=True) if M.le_materia(b)[0] == 'erva' and caca.coleta_de(E, lid)[b] >= 1]
        if ervas: ef += [['lugar', lid, f'coleta.{ervas[0]}', 'soma', -1], ['pessoa', pid, f'carga.{ervas[0]}', 'soma', 1]]; L.append(f"No fim, um lugar que não está no seu mapa: um chão que já queimou, e em cima dele a melhor planta dali. 1 de {estado.nome_bem(ervas[0])}.")
        else: L.append('No fim, um lugar que não está no seu mapa. Não há nada ali, e é o lugar mais verde que você já viu.')
    if estado.estacao(E) == 'outono' and d - (E['lugares'][lid].get('fera_galhada') or -999) >= M.ANO: ef += [['lugar', lid, 'fera_galhada', 'poe', d]] + [['pessoa', pid, f'carga.{b}', 'soma', n] for b, n in C_['galhada'].items()]; L.append('Entre as folhas, a galhada do ano passado: ' + ', '.join(f'{n} de {estado.nome_bem(b)}' for b, n in C_['galhada'].items()) + '.')
    _aplica(E, ef, f"{p['nome']} segue o cervo até o fim", onde=lid, quem=[pid], tipo='cacar'); return '\n'.join(L)


def procura_toca(E, pid):
    """a boca da toca da raposa, sem a raposa: dois rastros (o segundo, só se não há companheiro para a outra boca)"""
    import ato, caca, estado, teste
    p = E['gente'][pid]; s = caca.saida(p)
    if not s or s['fase'] != 'procura': sys.exit('procura-se a toca durante uma saída de caça (`caca.py sair ERMO alvo=raposa-de-duas-tocas`)')
    lid = s['ermo']; com = [c for c in s.get('com') or [] if E['gente'].get(c, {}).get('estado') == 'vivo']; n = 1 if com else 2
    if s['restam'] < n: sys.exit(f"pede {n} {'bloco' if n == 1 else 'blocos'} de procura" + ('' if com else ': sozinho, são duas bocas'))
    ato.passa(E, pid, n, 'cacar', esforco='leve', texto=f"{p['nome']} procura as bocas de uma toca", com=com, uso='caça'); L = []; ok = True; fr = [['pessoa', pid, 'marca.caca', 'poe', dict(s, restam=s['restam'] - n)]]
    for i in range(n):
        r = teste.rola(E, f"a {'primeira' if i == 0 else 'segunda'} boca da toca", 'Percepção', 27, mais=caca.mao(E['gente'][pid]), quem=pid); L.append(teste.diz(E, r)); ok = ok and r['passou']
        if not ok: break
    ef = toca_ef(E, pid, lid) if ok else []
    _aplica(E, fr + ef, f"{p['nome']} " + ('esvazia uma toca de raposa' if ef else 'não acha toca nenhuma'), onde=lid, quem=[pid], tipo='cacar')
    return '\n'.join(L + ([f"A TOCA, por trás de uma raiz: {_ganhos(E, ef)}. O que tem dono está escrito na história da peça: devolver, vender ou calar é com você."] if ef else ['Não há toca, ou não é essa.' if ok else 'O rastro some no limpo.']))


def _ganhos(E, ef): import estado; return ', '.join([f"{e[4]:g} de {estado.nome_bem(e[2][6:])}" for e in ef if e[0] == 'pessoa' and str(e[2]).startswith('carga.')] + [E['itens']['itens'][e[1]]['nome'] for e in ef if e[0] == 'item' and e[2] == 'dono']) or 'nada'


# ---------- a semana das espécies ----------
def fauna_nova(E, lid, habitat, perigo):
    """{espécie: teto} das novas que cabem num ermo novo: no máximo duas na borda e três no resto (a serpe-do-lodo e a andeja nunca: vêm por causa)"""
    import estado
    ks = [k for k, (desde, n) in F.TETO.items() if habitat in F.NOVAS[k]['hab'] and perigo >= desde and k != 'serpe-do-lodo']; r = estado.sorte_fixa(E, f'feras|fauna|{lid}'); r.shuffle(ks)
    return {k: F.TETO[k][1] for k in ks[:F.TETO_ERMO.get(perigo, F.TETO_ERMO_RESTO)]}


def _vila(E, lid): return next((v for v in E['lugares'][lid].get('vizinhos') or [] if (E['lugares'].get(v) or {}).get('pop')), None)


def _pior(E, ef, k, lid, texto, vez):
    """a notícia da primeira vez e a da pior: nunca a cada semana"""
    import noticias
    m = f'feras/noticia/{k}/{lid}/{vez}'
    if _oculto(E, m) or any(x[:2] == ['mundo', 'noticias'] for x in ef): return      # uma notícia de fera por semana: a outra espera a próxima
    n = noticias.nova(E, lid, texto, ja=ef); ef += n + [['mundo', 'oculto', m, 'poe', E['relogio']['dia']]]


def sobra(E, ja, lid):
    """o estoque do lugar com o que este mesmo evento já tirou dele: dois ermos da mesma vila bebem da mesma despensa, e ninguém tira o que não há"""
    est = dict((E['lugares'].get(lid) or {}).get('estoque') or {})
    for x in ja:
        if x[0] == 'estoque' and x[1] == lid and x[3] == 'soma': est[x[2]] = est.get(x[2], 0) + x[4]
    return est


def semana(E):
    """um passo por semana das espécies onde elas vivem: os efeitos (um evento só)"""
    import caca, estado, tabelas_caca as K, tabelas_mundo as M
    d = E['relogio']['dia']; N = d // F.SEMANA; est = estado.estacao(E); ef = []; I = None
    for lid in sorted(E['lugares']):
        l = E['lugares'][lid]; B = l.get('bichos') or {}; dorme = l.get('fera_dorme') or 0
        if dorme and est != 'inverno': ef += [['lugar', lid, 'bichos.mutuca', 'soma', dorme], ['lugar', lid, 'fera_dorme', 'poe', 0]]
        if l.get('fera_cervo'): _murcha(E, lid, l, ef, d)
        ks = [k for k in F.NOVAS if B.get(k, 0) >= 1]
        if not ks: continue
        v = _vila(E, lid); r = lambda k: estado.sorte_fixa(E, f'feras|semana|{k}|{lid}|{N}'); nv = (E['lugares'].get(v) or {}).get('nome', ''); em = (E['lugares'].get(v) or {}).get('em', '')
        for k in ks:
            vest = sobra(E, ef, v)
            if k == 'rói-ferro':
                c = l.get('coleta') or {}; b, n = next(((b, min(n, int(c.get(b, 0)))) for b, n in F.COME[k]['ermo'] if c.get(b, 0) >= 1), (None, 0))
                if b: ef += [['lugar', lid, f'coleta.{b}', 'soma', -n], ['lugar', lid, f'fera_bucho.{b}', 'soma', n]]
                elif v and vest.get(F.COME[k]['vila'][0], 0) >= 1:
                    b, n = F.COME[k]['vila'][0], min(F.COME[k]['vila'][1], int(vest[F.COME[k]['vila'][0]])); ef += [['estoque', v, b, 'soma', -n], ['lugar', lid, f'fera_bucho.{b}', 'soma', n]]; _pior(E, ef, k, v, f'{em}, some ferro da forja de noite: ficam as marcas de dente', 'vila')
            elif k == 'trança-de-ratos':
                q, t = B.get('ratazana', 0), (l.get('teto') or {}).get('ratazana', 0)
                if t and q >= t and v and vest.get('comida', 0) >= 100: ef.append(['estoque', v, 'comida', 'soma', -int(vest['comida'] * F.COME[k]['comida'])]); _pior(E, ef, k, v, f'{em}, os ratos levam o grão em fila, e não comem no caminho', 'vila')
                elif q >= 2 and q < t: n = min(int(t - q), int(q * K.cria(0) * F.SEMANA * (1 - q / t)) + (r(k).random() < .5)); ef += [['lugar', lid, 'bichos.ratazana', 'soma', n]] if n else []
            elif k == 'mutuca':
                if est == 'inverno': ef += [['lugar', lid, 'bichos.mutuca', 'soma', -B[k]], ['lugar', lid, 'fera_dorme', 'poe', dorme + B[k]]]
                elif est == 'verão' and v and E['lugares'][v]['pop'] >= F.COME[k]['por']:
                    n = min(int(vest.get('comida', 0)), int(E['lugares'][v]['pop'] // F.COME[k]['por']))
                    if n: ef.append(['estoque', v, 'comida', 'soma', -n]); _pior(E, ef, k, v, f'{em}, o gado não quer descer ao brejo: volta sangrando de mil furos', 'vila')
            elif k == 'raposa-de-duas-tocas' and v:
                bs = sorted(b for b, q in vest.items() if b != 'prata' and isinstance(q, (int, float)) and q >= 2)
                ja_ = (l.get('fera_toca') or {}).get('bens') or {}; bs = [b for b in bs if b in ja_] or bs if len(ja_) >= F.COME[k]['cabe'] else bs      # a toca é pequena: depois de umas coisas diferentes, só mais do mesmo
                if bs: b = bs[r(k).randrange(len(bs))]; n = (l.get('fera_roubos') or 0) + 1; ef += [['estoque', v, b, 'soma', -1], ['lugar', lid, 'fera_toca.bens', 'poe', _mais((l.get('fera_toca') or {}).get('bens'), {b: 1})], ['lugar', lid, 'fera_roubos', 'poe', n]]; n >= F.COME[k]['vezes'] and _pior(E, ef, k, v, f'{em}, sumiu a terceira coisa da mesma loja, e já se fala um nome', 'roubo')
            elif k == 'cava-fundo' and N % 13 == sum(map(ord, lid)) % 13:
                e = next((e for e in sorted(E['lugares']) if E['lugares'][e].get('passa') == lid), None)
                if e: ef.append(['lugar', e, 'fera_buraco', 'poe', d + F.BURACO['dias']]); _pior(E, ef, k, (E['lugares'][e].get('ponta') or [v])[0], f"{E['lugares'][e]['em']}, a roda afunda no seco: o chão está oco", 'estrada')
            elif k == 'cervo-do-musgo':
                for b, t in (l.get('coleta_teto') or {}).items():
                    m = M.le_materia(b)[0]; c = (l.get('coleta') or {}).get(b, 0)
                    if m in ('erva', 'madeira') and m in K.COLETA and c < t: n = min(int(t - c), int(t * K.COLETA[m]['volta'] * F.SEMANA * (F.PB['poupar']['volta'] - 1) + r(k + b).random())); ef += [['lugar', lid, f'coleta.{b}', 'soma', n]] if n else []
                if N % 52 == sum(map(ord, lid)) % 52 and r(k).randrange(2 if l.get('fera_contado') else 6) == 0: ef += [['lugar', lid, f'bichos.{k}', 'soma', -1], ['lugar', lid, 'fera_cervo', 'poe', d]]; v and _pior(E, ef, k, v, f'{em}, um caçador vendeu uma galhada com musgo vivo, e não dorme desde então', f'morto{N}')
            elif k == 'garça-velha' and N % 13 == sum(map(ord, lid)) % 13:
                I = I if I is not None else [(i, it.get('onde')) for i, it in sorted(E['itens']['itens'].items()) if it.get('onde') and not it.get('dono')]; ruas = {e for e, x in E['lugares'].items() if x.get('passa') == lid}
                x = [i for i, o in I if (o in ruas or o == lid) and not E['itens']['itens'][i].get('solto') and not estado.de_morto(E['itens']['itens'][i]) and i not in (_oculto(E, 'feras/aposta') or {}) and i not in ((l.get('fera_toca') or {}).get('itens') or [])]
                if x: i = x[r(k).randrange(len(x))]; ef += ([['item', i, 'onde', 'poe', lid]] if E['itens']['itens'][i]['onde'] != lid else []) + [['item', i, 'solto', 'poe', True]]
    return ef


def _murcha(E, lid, l, ef, d):
    """onde o cervo morreu, a erva e a madeira voltam a um quarto por um ano: da volta da semana, três partes se perdem"""
    P = F.PB['poupar']; c = {b: q for b, q in (l.get('coleta') or {}).items() if b.startswith(('erva:', 'madeira:'))}; era = l.get('fera_verde') or c
    if d - l['fera_cervo'] > P['dias']: ef += [['lugar', lid, 'fera_cervo', 'poe', None], ['lugar', lid, 'fera_verde', 'poe', {}]]; return
    novo = {}
    for b, q in c.items():
        n = int(max(0, q - era.get(b, q)) * (1 - P['morto'])); novo[b] = q - n
        if n: ef.append(['lugar', lid, f'coleta.{b}', 'soma', -n])
    if novo != l.get('fera_verde'): ef.append(['lugar', lid, 'fera_verde', 'poe', novo])


@G.em('viagem.recusa', 40)
def _fechada(E, pid, estrada, destino):
    a = _oculto(E, 'fera/andeja') or {}; f = a.get('fecha')
    if f and f[0] == estrada and E['relogio']['dia'] < f[1]: return f"{E['lugares'][estrada]['em']}, um monte atravessou o caminho e continua atravessando: a estrada abre no Dia {f[1]}"
    return None


def andeja_nasce_ef(E, rumo):
    """os efeitos que põem a andeja no mundo (uma só): `rumo` = os lugares da volta dela, na ordem (quem chama os lê do arquivo do Mestre)"""
    rumo = [x for x in rumo if x in E['lugares']]
    return [['mundo', 'oculto', 'fera/andeja', 'poe', dict(onde=rumo[0], rumo=rumo, i=0, anda=E['relogio']['dia'] + F.ANDEJA['passo'], avisou=0)]] if len(rumo) >= 2 and not _oculto(E, 'fera/andeja') else []


def andeja(E, ja=()):
    """a andeja anda um passo por estação, com aviso de dez dias. Os efeitos"""
    import estado, noticias
    a = _oculto(E, 'fera/andeja'); A = F.ANDEJA; d = E['relogio']['dia']; ef = []
    if not a: return []
    for lid, ate in (a.get('salgado') or {}).items():
        c = (E['lugares'].get(lid) or {}).get('coleta') or {}
        if d < ate: ef += [['lugar', lid, f'coleta.{b}', 'soma', -q] for b, q in c.items() if b.startswith('erva:') and q >= 1]
    vai = a['rumo'][(a['i'] + 1) % len(a['rumo'])]
    if a['anda'] - A['aviso'] <= d < a['anda'] and a.get('avisou') != a['anda']:
        return ef + noticias.nova(E, vai, f"{E['lugares'][vai]['em']}, o morro que não estava ali ontem está mais perto hoje", peso=2, ja=ef) + [['mundo', 'oculto', 'fera/andeja', 'poe', dict(a, avisou=a['anda'])]]
    if d < a['anda'] or a.get('avisou') != a['anda']: return ef if d < a['anda'] else ef + [['mundo', 'oculto', 'fera/andeja', 'poe', dict(a, anda=d + A['aviso'])]]
    l = E['lugares'][vai]; eu = estado.eu(E); novo = dict(a, i=(a['i'] + 1) % len(a['rumo']), onde=vai, anda=d + A['passo'])
    if l.get('pop') and eu and E['gente'][eu]['lugar'] == vai: return ef + [['mundo', 'oculto', 'fera/andeja', 'poe', dict(a, anda=d + A['aviso'], avisou=0)]]      # nunca em cima de onde ele está: ela espera
    if l.get('tipo') == 'estrada': novo['fecha'] = [vai, d + A['fecha']]
    elif l.get('pop'):
        q = int(sobra(E, list(ja) + ef, vai).get('comida', 0) * A['perde']); ef += [['estoque', vai, 'comida', 'soma', -q]] if q else []
    else:
        novo['salgado'] = dict({k: x for k, x in (a.get('salgado') or {}).items() if x > d}, **{vai: d + A['campo']}); v = _vila(E, vai)
        if v: ef.append(['estoque', v, 'sal', 'soma', A['sal']])
    ef += noticias.nova(E, vai, f"{l['em']}, a andeja passou: ficou o rastro branco, e o chão duro como mesa", peso=2, ja=ef); return ef + [['mundo', 'oculto', 'fera/andeja', 'poe', novo]]


@G.em('viagem.encontro', 30)
def _sem_mortos(enc, E, pid, v):
    """onde a andeja deixou sal, nenhum morto anda por um ano"""
    import estado
    if not enc or enc.get('tipo') != 'bicho': return enc
    a = _oculto(E, 'fera/andeja') or {}; ate = (a.get('salgado') or {}).get(enc.get('ermo'))
    return False if ate and 'sem vida' in ((estado.especie(enc['especie']) or {}).get('tracos') or ()) else enc


@G.em('viagem.bloco', 45)
def _buraco(E, pid, v):
    """a estrada que o cava-fundo desceu: 1 bloco a mais, uma vez por viagem"""
    import viagem
    l = E['lugares'].get(v.get('estrada')) or {}
    if (l.get('fera_buraco') or 0) <= E['relogio']['dia'] or v.get('fera_buraco') or v.get('feitos') != 1: return []
    v2 = dict(viagem.minha(E, pid), longe=v['longe'] + 1, fera_buraco=True); viagem._marca(E, pid, v2, 'a estrada tem um buraco novo'); v.update(v2); return ['O chão cedeu no meio da estrada, e a carroça dá a volta: 1 bloco a mais.']


def virada(E):
    """o dia virou: uma vez por semana, um evento das espécies; a andeja; e a vez dos chefes"""
    if not G.vale(E): return
    d = E['relogio']['dia']; ef = semana(E) if d % F.SEMANA == 0 else []
    if d % F.SEMANA == 0 or d == (_oculto(E, 'fera/andeja') or {}).get('anda'): ef += andeja(E, ef)
    _aplica(E, ef, '(segredo do Mestre) a semana das feras')
    H = _mod('chefes'); hasattr(H, 'virada') and H.virada(E)


def registra(E):
    """o mundo se abriu: as partes dos que têm nome entram (ou saem) da tabela dos materiais (quem chama é o quadro; chefes não está na lista dele)"""
    H = _mod('chefes'); hasattr(H, 'registra') and H.registra(E)


def efeitos_entrada(E): H = _mod('chefes'); return H.efeitos_entrada(E) if hasattr(H, 'efeitos_entrada') else []


# ---------- as telas ----------
def _linhas(E, pid, curta=False):
    p = E['gente'][pid]; L = []; fr = a_frente(E, pid)
    if fr:
        ks = [k for k in dict.fromkeys(fr['esps']) if dados(k)][:1 if curta else 3]
        for k in ks:
            q = efeito_diz(k) if sabe(p, k, 'fraco') else (((p.get('marca') or {}).get('caderno') or {}).get(_pag(k, 'fraco')) or {}).get('t', '?'); n = nome_esp(k)[:1].upper() + nome_esp(k)[1:]
            if curta: L.append(f"{n}: quebra {q} · hábito {(dados(k)['p'][0] if dados(k).get('p') else dados(k)['h']) if sabe(p, k, 'habito') else '?'}")
            else: L.append(f"{n}: {dados(k)['sinal']} · o que o quebra: {q} · {preparo_diz(p, k)}")
        ops = [] if not ks or not fr['viu'] else ([] if all(sabe(p, k, x) for k in ks for x in ('habito', 'fraco')) else ['`feras.py espia`']) + (['`feras.py prepara`'] if any(sabe(p, k, 'habito') and dados(k).get('p') for k in ks) else [])
        if ops: L.append(' · '.join(ops))
    m = _fm(p).get('voz') or {}
    if m.get('aberta') and m.get('dia') == E['relogio']['dia']: L.append('Alguém chama o seu nome no escuro: `feras.py voz vai|cala|pergunta`')
    return L


def mesa(E):
    if not G.vale(E): return []
    import estado
    pid = estado.eu(E); L = ['- ' + x for x in _linhas(E, pid, True)] if pid and E['gente'][pid]['estado'] == 'vivo' else []; H = _mod('chefes'); L += list(H.mesa(E)) if hasattr(H, 'mesa') else []
    return ['## As feras'] + L + [''] if L else []


def so_mestre(E):
    if not G.vale(E): return []
    import estado, caca
    pid = estado.eu(E); L = []
    for lid in caca.ermos(E, E['gente'][pid]['lugar']) if pid else []:
        l = E['lugares'][lid]; x = [f"a barriga do rói-ferro: {sum((l.get('fera_bucho') or {}).values()):g} de metal"] if sum((l.get('fera_bucho') or {}).values()) >= 1 else []; t = l.get('fera_toca') or {}
        if t.get('bens') or t.get('itens'): x.append(f"a toca da raposa: {sum((t.get('bens') or {}).values()):g} bens, {len(t.get('itens') or [])} peças")
        if x: L.append(f"feras {estado.em(E, lid)}: " + '; '.join(x))
    a = _oculto(E, 'fera/andeja')
    if a: L.append(f"a andeja: {estado.em(E, a['onde'])}; anda no Dia {a['anda']}")
    H = _mod('chefes'); return L + (list(H.so_mestre(E)) if hasattr(H, 'so_mestre') else [])


def retomar(E): H = _mod('chefes'); return list(H.retomar(E)) if G.vale(E) and hasattr(H, 'retomar') else []


def ver(E, pid):
    import caca, estado
    p = E['gente'][pid]; L = _linhas(E, pid); viz = caca.ermos(E, p['lugar']) if not estado.fora(E, pid) else [estado.onde(E, pid)]
    for lid in viz:
        ks = [k for k in sorted(caca.bichos_de(E, lid), key=lambda k: ((estado.especie(k) or {}).get('cat', 0), k)) if dados(k) and (k not in F.NOVAS or sabe(p, k)) and not (estado.especie(k) or {}).get('chefe')]
        if ks: L.append(f"{E['lugares'][lid]['nome']}: " + ' · '.join(f"{nome_esp(k, False)} (quebra: {efeito_diz(k) if sabe(p, k, 'fraco') else '?'}; hábito: {dados(k)['h'] if sabe(p, k, 'habito') else '?'})" for k in ks))
    qs = [f"{q['nome']} ({i})" for i, q in sorted(E['gente'].items()) if i != pid and q['estado'] == 'vivo' and q['lugar'] == p['lugar'] and conta_mato(E, q) is not None][:5]
    if qs and not estado.fora(E, pid): L.append('Quem conhece o mato aqui: ' + ', '.join(qs) + ' · `feras.py pergunta PID ESPÉCIE`')
    return '\n'.join(L) or 'Não há bicho por perto de que se saiba alguma coisa.'


def main(a=None):
    a = list(sys.argv[1:] if a is None else a)
    if a[:1] in (['ajuda'], ['-h'], ['--help']): print(__doc__); return
    H = _mod('chefes')
    if a and a[0] in {*getattr(H, 'USO', ()), *getattr(H, 'COMANDOS', ('chefes', 'chefe', 'mestre'))} and a[1:2] != ['cervo']:
        return H.main(a) if hasattr(H, 'main') else sys.exit('os que têm nome ainda não chegaram a este mundo')
    import estado
    E = estado.carrega(); G.carrega()
    if not G.vale(E): sys.exit('este mundo ainda não recebeu a etapa da variedade')
    op = dict(x.split('=', 1) for x in a if '=' in x); a = [x for x in a if '=' not in x]; pid = op.get('quem') or estado.eu(E)
    if pid not in E['gente']: sys.exit(estado.falta_pessoa(pid))
    if not a or a[0] == 'ver': print(ver(E, pid)); return
    G.primeiro('ato.tranca', E) and sys.exit(G.primeiro('ato.tranca', E)); estado.sem_luta(E); c, r = a[0], a[1:]
    if c == 'espia': t = espia(E, pid, ' '.join(r) or None)
    elif c == 'prepara': t = prepara(E, pid, ' '.join(r) or None, op.get('alvo'))
    elif c == 'pergunta' and len(r) >= 2: pg = 'página' if r[-1] in ('página', 'pagina') else 'prata'; t = pergunta(E, pid, r[0], ' '.join(r[1:-1] if pg == 'página' else r[1:]), pg)
    elif c == 'voz': t = voz(E, pid, (r or [None])[0])
    elif c == 'aposta': t = aposta(E, pid, (r or [None])[0])
    elif c == 'seguir': t = segue_cervo(E, pid)
    elif c == 'toca': t = procura_toca(E, pid)
    else: sys.exit(f'comando desconhecido: "{c}" (python3 feras.py ajuda)')
    estado.grava(E); print(t)


_mod('chefes')      # os que têm nome: é deste módulo que o chefes.py se pendura no quadro


if __name__ == '__main__': __import__('feras').main()
