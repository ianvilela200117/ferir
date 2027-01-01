#!/usr/bin/env python3
"""viagem.py — MOTOR 10, ETAPA FINAL: A VIAGEM PELAS ESTRADAS. Ir de um lugar de povo ao vizinho é andar os blocos da estrada (esforço leve), com quem vai junto.
ENQUANTO A VIAGEM ESTÁ ABERTA, A GENTE ESTÁ NA ESTRADA (marca.viagem): os atos da vila são recusados; come-se da carga.
O ENCONTRO, a cada bloco, pelo acaso do mundo: a chance sai do perigo da estrada e dos salteadores contados nela (de noite, mais). Quem aparece sai da conta real:
os SALTEADORES da estrada (pedem pedágio; quem não paga, luta ou foge) ou um BICHO do ermo por onde a estrada passa. O que morre sai da conta (o bando da estrada,
os bichos do ermo). A prata dos salteadores é o estoque da estrada (o pedágio e o roubo vão para lá; quem os vence a reparte). A morte na estrada deixa tudo nela.

  python3 viagem.py ver                          a viagem aberta (ou as estradas daqui)
  python3 viagem.py ir DESTINO [com=ID,ID]       sai pela estrada até o lugar vizinho (o id ou o nome dele) e anda até chegar ou até algo aparecer
  python3 viagem.py pagar                        paga o pedágio aos salteadores e segue
  python3 viagem.py atacar [inicio=perto|longe]  ataca o que apareceu: monta a luta (a do ato.py luta) e mostra o quadro
  python3 viagem.py fugir [quebra]               foge (Agilidade de quem comanda, contra o bando): passando, volta ao lugar de onde saiu, pelos blocos que andou; falhando, luta surpreendido
                                                 (quem jurou o Corpo de Pedra, quem comanda ou quem vai junto: o comando para e pergunta; `fugir quebra` é o "quebro")
  python3 viagem.py luta ["Nome: ordem"]...      roda a luta aberta; no fim, as contas (quem morreu sai da conta; o despojo; a prata do bando)
  python3 viagem.py segue                        segue o caminho                · python3 viagem.py volta    dá meia-volta (anda de volta o que já andou)
  python3 viagem.py acampa N                     dorme N blocos na estrada, no chão (o encontro pode vir de noite)
  (só quem tem a única: `unica.py ver`) ir DESTINO marcha | promessa · acampa N manto=QUEM,... · corvo · vereda · bate · calado · cuida QUEM · chao · cata · raizes [com=ID,ID] · vento larga|espera|colado
  python3 viagem.py larga "por quê"              SÓ O MESTRE: fecha a viagem sem as contas (todos ficam no lugar de onde saíram)
"""
import json, os, sys
import tabelas as T
import tabelas_mundo as M
import tabelas_regiao as R
import tabelas_bichos as TB
import estado, ato, corpo
import ganchos as G      # (variedade)


def tem(E): return bool((E.get('mundo') or {}).get('meta'))
def _p(E, pid): return E['gente'][pid]
def minha(E, pid):
    """a viagem que a pessoa comanda (o registro), ou recusa"""
    v = (_p(E, pid).get('marca') or {}).get('viagem')
    if not isinstance(v, dict): sys.exit(f"{_p(E, pid)['nome']} não está viajando ({estado.o_aberto(E, pid, '`viagem.py ir DESTINO`')})")
    if v.get('de') is not None: sys.exit(f"{_p(E, pid)['nome']} vai junto na viagem de {_p(E, v['de'])['nome']}: quem comanda é quem decide")
    return dict(v)


def _todos(E, pid, v): return [pid] + [c for c in v.get('com', []) if E['gente'].get(c, {}).get('estado') == 'vivo']


def _marca(E, pid, v, texto, mais=(), tipo='viagem'):
    estado.aplica(E, tipo, [['pessoa', pid, 'marca.viagem', 'poe', v]] + list(mais), onde=estado.onde(E, pid), quem=_todos(E, pid, v) if v else [pid], texto=texto)


def _destino(E, lid, alvo):
    import regiao
    for e, o in regiao.estradas(E, lid):
        nm = E['lugares'][o]['nome']
        if alvo in (o, e) or alvo.lower() in (nm.lower(), nm.lower().split(' ', 1)[-1]): return e, o
    import magia; raso = lambda t: magia._sem_acento(t).replace('-', ' ').replace('_', ' ').removeprefix('para ').strip()      # (a equipe, acertos) `varzea da nevoa`, `para Várzea da Névoa`: o nome como se escreve depressa
    return next(((e, o) for e, o in regiao.estradas(E, lid) if raso(alvo) and raso(alvo) in (raso(E['lugares'][o]['nome']), raso(o))), (None, None))


def rota(E, sai, ate):
    """(o jogador de guerra) o caminho mais curto pelas estradas abertas, em palavras: por onde se passa, quantos blocos e o primeiro passo ('' se não há): a pista do fio apontava para um lugar a cinco estradas, e nada dizia como chegar lá"""
    import regiao
    c = regiao.caminho(E, sai, ate) if ate in E['lugares'] and ate != sai else None
    if not c: return ''
    m = [E['lugares'][o]['nome'] for _, o in c[:-1]]
    return ('por ' + (', '.join(m[:-1]) + ' e ' if m[:-1] else '') + m[-1] + ', ' if m else '') + f"{estado.tantos(sum(E['lugares'][e]['longe'] for e, _ in c), 'bloco', 'blocos')} de estrada (`viagem.py ir {c[0][1]}`)"


def espera_quem(E, pid, alvo, com=()):
    """(o jogador de guerra) quem prometeu levar alguém por esta estrada (o pedido da porta) e vai saindo sem ele: a ordem para e pergunta antes do primeiro passo. '' se ninguém espera"""
    L = ((_p(E, pid).get('marca') or {}).get('porta') or {}).get('L') or {}; q = E['gente'].get(L.get('de')) or {}; lid = _p(E, pid)['lugar']
    if L.get('mod') != 'acompanha' or L.get('fase') != 'aberta' or L['de'] in com or q.get('estado') != 'vivo' or q.get('lugar') != lid or L['destino'] != _destino(E, lid, alvo)[1]: return _soldo_fica(E, pid, alvo, com)
    return (f"{q['nome']} espera ir com você até {E['lugares'][L['destino']]['nome']} (até o Dia {L['ate']}): `viagem.py ir {L['destino']} com={L['de']}`; "
            f"para ir sem {q['nome']}, `viagem.py ir {L['destino']} sozinho`. Ninguém saiu do lugar")


def _soldo_fica(E, pid, alvo, com):
    """(o jogador de guerra) quem já pagou o soldo de alguém dali e vai saindo sem ele: três dias de Valora ficaram em Pedra Verde, pagos, e nada disse. '' se ninguém fica"""
    import contrato; lid = _p(E, pid)['lugar']; d = _destino(E, lid, alvo)[1]
    ks = [k for k in contrato._a_soldo(E, pid) if k not in com and E['gente'][k]['lugar'] == lid and not estado.fora(E, k)] if d else []
    if not ks: return ''
    nm = ' e '.join(E['gente'][k]['nome'] for k in ks); um = len(ks) == 1
    return (f"{nm} {'está' if um else 'estão'} a seu soldo, e {'ficaria' if um else 'ficariam'} para trás: `viagem.py ir {d} com={','.join([*com, *ks])}`; "
            f"para ir sem {nm}, `viagem.py ir {d}{' com=' + ','.join(com) if com else ''} sozinho`. Ninguém saiu do lugar")


def ir(E, pid, alvo, com=(), un=(), devagar=False):
    p = estado.presente(E, pid, 'viajar'); lid = p['lugar']
    import regiao
    if not regiao.povoado(E, lid): sys.exit(f"{p['nome']} não está num lugar de povo: não há estrada daqui")
    e, o = _destino(E, lid, alvo)
    longe = next((k for k, x in E['lugares'].items() if regiao.povoado(E, k) and k != lid and alvo.lower() in (k, x['nome'].lower())), None) if not e else None; r = rota(E, lid, longe) if longe else ''
    if r: sys.exit(f"não há estrada direta {estado.de(E, lid)} a {E['lugares'][longe]['nome']}: vai-se {r}")
    if not e: sys.exit(f"não há estrada {estado.de(E, lid)} para \"{alvo}\": as que há vão para " + ', '.join(E['lugares'][o2]['nome'] for e2, o2 in regiao.estradas(E, lid)))
    l = E['lugares'][e]
    if l.get('fechada'): sys.exit(f"{l['nome']} está FECHADA ({l['fechada'].get('por')}): não se passa" + (f'. Vai-se {r}' if (r := rota(E, lid, o)) else ''))      # (a equipe, a estrada) e a volta, se há
    if (r := G.primeiro('viagem.recusa', E, pid, e, o)): sys.exit(r)      # (variedade)
    com = [c for c in com if c != pid]
    for c in com:
        q = E['gente'].get(c) or sys.exit(estado.falta_pessoa(c))
        if q['estado'] != 'vivo': sys.exit(f"{q['nome']} não vai: {estado.morte_diz(E, q)}")
        if q['lugar'] != lid or estado.fora(E, c): sys.exit(f"{q['nome']} não está {estado.em(E, lid)} (ou está fora): não vai junto")
        estado.em_cena(E, c)
    import dons
    longe = max(1, l['longe'] - 1) if 'pe_estrada' in dons.feitos(p) else l['longe']        # (a parte 2, fase 3) o PÉ DE ESTRADA: cada trecho leva 1 bloco a menos (no mínimo 1)
    v = dict(estrada=e, sai=lid, para=o, feitos=0, longe=longe, com=com, fase='anda', desde=estado.agora(E))
    import unica_oficio; v, efu, Lu = unica_oficio.parte(E, pid, v, un, devagar)      # (a etapa 310, a parte 10) as únicas ditas ao sair (a marcha, a promessa)
    if v['longe'] >= l['longe']: import catalogo; v['longe'] = catalogo.abre_picada(E, pid, e, v['longe'], com, v, efu, Lu)      # (a equipe, catálogo) a Picada: não soma com o Pé de Estrada (nem com a marcha que já encurtou)
    Lu = _prazos(E, pid, v['longe']) + Lu
    if (f_ := getattr(estado.da_etapa('passivas'), 'parte', None)): v, ef_ = f_(E, pid, v); efu = efu + ef_      # (variedade) área 9: o tempo da partida, antes do primeiro encontro
    _marca(E, pid, v, f"{p['nome']} sai {estado.de(E, lid)} pela {l['nome'][2:]}" + (f", com {', '.join(E['gente'][c]['nome'] for c in com)}" if com else ''),
           mais=[['pessoa', c, 'marca.viagem', 'poe', dict(de=pid)] for c in com] + efu)
    if devagar: return '\n'.join(Lu + [f"{p['nome']} está à saída, {estado.em(E, e)}: {estado.tantos(v['longe'], 'bloco')} até {E['lugares'][o]['nome']}. Vai devagar: `viagem.py segue` anda um bloco de cada vez."])
    return '\n'.join(Lu + [anda(E, pid)])


def _prazos(E, pid, blocos):
    """(o jogador de magia) as missões tomadas cujo prazo passa antes de esta estrada acabar: a "pronta" vencia no caminho, custava fama, e nada o dizia ao sair"""
    import missoes; fim = estado.agora(E) + blocos
    L = [f"{missoes.texto_curto(E, m)} (Dia {m['prazo']}; {'já pronta, entrega-se' if missoes.confere(E, k, pid)[0] else 'entrega-se'} {estado.em(E, m['onde'])}: `missoes.py entrega {k}`)"
         for k, m in missoes.todas(E).items() if m['estado'] == 'tomada' and m.get('quem') == pid and m['prazo'] * M.BLOCOS_DIA - 1 < fim]
    return ['O PRAZO PASSA NESTA ESTRADA, e falhar custa fama: ' + ' · '.join(L) + '.'] if L else []


def _chance(E, l, pid=None):
    K = R.VIAGEM; c = K['base'].get(l.get('perigo', 1), 0.03) + l.get('bando', 0) * K['por_bando']
    if E['relogio']['bloco'] not in M.ESCUROS: return c
    return c * (__import__('unica_oficio').noite(E, pid, K['noite']) if pid else K['noite'])


def encontro_var(E, pid, v, enc):      # (variedade)
    """(variedade) o ponto 'viagem.encontro': o encontro que o bloco trouxe, já com tudo o que o motor põe e tira dele, passa pelos módulos. Só com encontro na mão. Quem o tira devolve False (o None, num `passa`,
    é "não mexi"), e aqui sai None. No acampamento, `v['acampa']` é True"""
    return (G.passa('viagem.encontro', enc, E, pid, v) or None) if enc else enc      # (variedade)


def _encontro(E, pid, v, vezes=1):
    """rola o encontro deste bloco (o acaso do mundo). Devolve o encontro, ou None"""
    enc = _rola_encontro(E, pid, v, vezes)      # (variedade) os blocos 100 a 199 são os da noite na estrada: as noites das únicas (unica_gente) passam pelo ponto aqui; o `acampa` daqui, depois de posto o `viu` (`na_mao`)
    return encontro_var(E, pid, dict(minha(E, pid), acampa=True), enc) if enc and 100 <= v['feitos'] < 200 and not v.get('na_mao') and G.ha('viagem.encontro') else enc      # (variedade)


def _rola_encontro(E, pid, v, vezes=1):      # (variedade) a conta de antes, sem mudança
    l = E['lugares'][v['estrada']]; K = R.VIAGEM; rs = estado.sorte(E, f"viagem|{pid}|{v['estrada']}|{v['feitos']}")
    import unica_oficio                                     # (a etapa 310, a parte 10) as únicas da estrada: a noite, o encontro, o pedágio
    if rs.random() >= __import__('unica_gente').acaso(E, pid, unica_oficio.acaso(E, pid, _chance(E, l, pid), v['estrada'])) * vezes: return None
    ermo = l.get('passa'); bichos_ = {}
    if ermo in E['lugares']:
        import caca
        bichos_ = {x: q for x, q in caca.bichos_de(E, ermo).items() if not (estado.especie(x) or {}).get('chefe') and (estado.especie(x) or {}).get('cat', 0) <= max(1, l.get('perigo', 1))}
    if bichos_ and (rs.random() < K['bicho'] or not l.get('bando')):
        esp = rs.choices(list(bichos_), [bichos_[x] for x in bichos_])[0]; lo, hi = estado.especie(esp).get('bando', (1, 1))
        return dict(tipo='bicho', especie=esp, n=min(bichos_[esp], rs.randint(lo, hi)), viu=rs.choice(['nós', 'eles']), ermo=ermo, escuro=E['relogio']['bloco'] in M.ESCUROS)
    if not l.get('bando'): return None
    n = min(l['bando'], rs.randint(*K['grupo'])); nivel = rs.randint(*K['nivel'].get(l.get('perigo', 1), (3, 8)))
    taxa = K['taxa_cabeca'] * len(_todos(E, pid, v)) + K['taxa_salteador'] * n
    enc = dict(tipo='bando', n=n, nivel=nivel, taxa=unica_oficio.pedagio(E, pid, taxa, v['estrada']), viu='eles', escuro=E['relogio']['bloco'] in M.ESCUROS)
    return __import__('nome_lamina').no_encontro(E, v['estrada'], enc)      # (a equipe, nome) a peça do personagem que caiu na mão deste bando pode estar ali


def anda(E, pid):
    """anda os blocos que faltam, um a um, rolando o encontro; chega, ou para no encontro (ou no corpo que cobra)"""
    p = _p(E, pid); v = minha(E, pid); L = []
    if v['fase'] != 'anda': sys.exit(f"a viagem está em {v['fase']}: resolva antes (`viagem.py ver`)")
    if (r := G.primeiro('viagem.segura', E, pid, v)): return r      # (variedade) o que a estrada mostrou espera a resposta
    while v['feitos'] < v['longe']:
        com = [c for c in v.get('com', []) if E['gente'].get(c, {}).get('estado') == 'vivo']
        import unica_oficio; enc = unica_oficio.encontra(E, pid, v, _encontro(E, pid, v), L)      # (a parte 10) o que foi visto e se contorna, o bando que já recebeu, a promessa
        enc = __import__('desafeto').no_caminho(E, pid, v, enc, L)      # (a equipe, duelo) quem o espera na estrada toma o lugar do encontro
        enc = __import__('catalogo').calado(E, pid, enc, L)      # (a equipe, catálogo) o Passo Manso do Mestre
        enc = encontro_var(E, pid, v, enc)      # (variedade)
        k, pq = ato.passa(E, pid, 1, 'viagem', esforco='leve', texto=f"{p['nome']} anda {estado.em(E, v['estrada'])}", com=com, uso='estrada')
        v = minha(E, pid) if isinstance((_p(E, pid).get('marca') or {}).get('viagem'), dict) else v
        if _p(E, pid)['estado'] != 'vivo': return f"{p['nome']} morreu na estrada."
        v['feitos'] += k
        if enc:
            v.update(fase='encontro', encontro=enc); _marca(E, pid, v, f"{_diz_enc(E, enc, not v.get('com'))} {estado.em(E, v['estrada'])}", mais=__import__('nome_lamina').viu(E, enc) if enc.get('peca') else ())      # (a equipe, nome) quem viu a peça na mão do bando sabe onde ela está
            return '\n'.join(L + [le(E, pid)])
        _marca(E, pid, v, f"{p['nome']} anda {estado.em(E, v['estrada'])} ({v['feitos']} de {v['longe']} blocos)")
        if k: L += G.junta('viagem.bloco', E, pid, v)      # (variedade)
        if (y := v.pop('parou', None)): return '\n'.join(L + [f"A viagem para, com {v['feitos']} de {v['longe']} blocos andados: {y}{f'; {pq}' if pq else ''}. `viagem.py segue` continua."])      # (variedade) quem se pendura no ponto põe `v['parou'] = 'por quê'`, e a viagem espera a escolha
        if k and G.primeiro('viagem.segura', E, pid, v): return '\n'.join(L)      # (variedade)
        if v.get('devagar') and not pq and v['feitos'] < v['longe']: return '\n'.join(L + [f"{v['feitos']} de {v['longe']} blocos: nada no caminho. `viagem.py segue` anda mais um."])
        if pq and v['feitos'] >= v['longe']: L.append(f"No caminho: {pq}."); break      # (a equipe, a estrada) andou tudo: chega. Parava à porta, e pedia mais um `segue` que não andava nada
        if pq: return '\n'.join(L + [f"A viagem para, com {v['feitos']} de {v['longe']} blocos andados: {pq}. `viagem.py segue` continua; `viagem.py acampa N` dorme na estrada{_come_da_carga(_p(E, pid))}."])
    return chega(E, pid, L)


def _come_da_carga(p): return '; `ato.py comer carga` come da carga' if (p.get('carga') or {}).get('comida', 0) >= 1 and p['corpo']['fome'] > 0 else ''


def chega(E, pid, L=()):
    import nivel, dons
    v = minha(E, pid); todos = _todos(E, pid, v); ef = []; mesa = []
    for q in todos:
        andou = sorted(set(((E['gente'][q].get('marca') or {}).get('andou') or []) + [v['estrada']]))
        ef += [['pessoa', q, 'lugar', 'poe', v['para']], ['pessoa', q, 'marca.andou', 'poe', andou]]; x = []; fe = []; t = ''
        if q != pid and q in __import__('porta').criou(E, pid):      # (o jogador da estrada) quem o criou, levado na viagem, não leva a casa junto: a cama e o prato são os da vila dele
            longe = (E['gente'][q].get('marca') or {}).get('longe') or v['sai']; ef.append(['pessoa', q, 'marca.longe', 'poe', None if longe == v['para'] else longe])
        if v['para'] not in conhecidos(E, q):              # (a parte 2, fase 3) A PRIMEIRA CHEGADA a um lugar de povo: 10 de experiência, fixos (fora da régua)
            ef.append(['pessoa', q, 'marca.conheceu', 'poe', sorted(set(((E['gente'][q].get('marca') or {}).get('conheceu') or []) + [v['para']]))])
            x = nivel.feito(E, q, [], 'estrada', 'a primeira chegada', fixo=nivel.TD.LUGAR_NOVO, ja=ef); ef += x
        es = [k for k, l in G.passa('mapa.lugares', E['lugares'], E).items() if isinstance(l, dict) and l.get('tipo') == 'estrada']      # (variedade) as estradas de Belogar: as de fora não contam
        if len([k for k in andou if k in es] if G.vale(E) else andou) >= len(es):      # (variedade) o feito primeiro: andar todas as estradas do mapa
            fe = dons.feito(E, q, 'pe_estrada', v['para'], ja=ef); ef += fe; t = dons.mudou(E, q, fe)
        xf = [y for y in fe if isinstance(y, list) and y[:3] == ['pessoa', q, 'experiencia']]
        if (x or xf) and E['gente'][q].get('jogador'): mesa.append(f"{' e '.join(n for n, z in (('o lugar novo', x), ('o feito', xf)) if z)}: {nivel.diz_subida(E, q, x + fe)}")      # (a conferência do Dia 59) UMA frase sobre toda a experiência da chegada: a do lugar novo e a do feito primeiro
        if t and E['gente'][q].get('jogador'): mesa.append(t)
    ef += [['pessoa', q, 'marca.viagem', 'poe', None] for q in todos[1:]]
    import unica_oficio; un = unica_oficio.chega(E, pid, v, ef); mesa += [un] if un else []      # (a etapa 310, a parte 10) as únicas
    _marca(E, pid, None, f"{_e(E, todos)} {'chega' if len(todos) == 1 else 'chegam'} {estado.em(E, v['para']) if False else estado.ao_nome(E['lugares'][v['para']]['nome'])}", mais=ef)      # (variedade) "à Portela", não "a a Portela"
    mesa += __import__('porta').chegou(E, pid)               # (a equipe, porta) o quadro de perto do lugar novo, já na chegada; e quem espera o que ele leva
    mesa += G.junta('viagem.chega', E, pid)      # (variedade)
    return '\n'.join(list(L) + [f"{_e(E, todos)} {'chegou' if len(todos) == 1 else 'chegaram'} {estado.ao_nome(E['lugares'][v['para']]['nome'])} ({estado.quando(E)}{__import__('ceu').curto(E, pid)})."] + mesa)      # (a equipe, céu) e o céu de lá, com a promessa dele


def conhecidos(E, pid):
    """(a parte 2, fase 3) os lugares de povo que a pessoa já conhece: os da marca.conheceu, o lugar onde mora, e as pontas das estradas que já andou (o que fez antes da regra não
    conta para trás: a primeira chegada que dá experiência é a de um lugar que ela nunca viu)"""
    p = E['gente'][pid]; m = p.get('marca') or {}; k = set(m.get('conheceu') or []) | {p.get('lugar')}
    for e in m.get('andou') or []: k |= set((E['lugares'].get(e) or {}).get('ponta') or [])
    return k


def _e(E, ids):
    n = [E['gente'][k]['nome'] for k in ids]
    return n[0] if len(n) == 1 else ', '.join(n[:-1]) + ' e ' + n[-1]


def _presa(enc):
    """(o jogador de guerra) a presa que foge ao primeiro sangue (a corça) não barra a estrada: quem não quer a carne dela segue, e ela some no mato. As outras feras, e os homens, esperam no caminho"""
    import tabelas_habilidades as H
    return enc.get('tipo') == 'bicho' and not enc.get('desafeto') and (estado.especie(enc.get('especie')) or {}).get('coragem', 0) <= H.DUREZA_FOGE['coragem']


def _diz_enc(E, enc, so=False):
    if enc.get('desafeto'): return __import__('desafeto').encontro_diz(E, enc)      # (a equipe, duelo)
    if enc['tipo'] == 'bando': return f"{enc['n']} salteadores fecham o caminho e pedem {enc['taxa']} de prata" + (__import__('nome_lamina').diz_encontro(E, enc) if enc.get('peca') else '')      # (a equipe, nome)
    e = estado.especie(enc['especie']); nm = e['nome'] if enc['n'] == 1 else e.get('plural') or e['nome'] + 's'
    return f"aparece{'m' if enc['n'] > 1 else ''} {enc['n']} {nm}" + (f" ({'viram' if enc['n'] > 1 else 'viu'} {'você' if so else 'vocês'} primeiro)" if enc['viu'] == 'eles' else ' (você viu primeiro)' if so else ' (vocês viram primeiro)')      # (o jogador de guerra) quem anda só não é "vocês"


def _fuga_conta(E, pid, v, enc):
    """(o jogador de guerra) a ordem de fugir na estrada com a conta e o preço ditos antes do dado (diante do bicho não se dizia nem o número)"""
    if enc.get('viu') == 'nós': return f"`viagem.py fugir` (ninguém viu {'você' if not v.get('com') else 'vocês'}: é a volta a {E['lugares'][v['sai']]['nome']}, sem teste)"
    return (f"`viagem.py fugir` (a sua Agilidade, 2d20 + {_fuga_diz(E, pid)}, contra {T.cd(R.VIAGEM['fuga']) + enc.get('n', 1) - __import__('unica_gente').foge(E, pid)}, {_escapa(E, pid, enc)}%: "
            f"passando, é a volta a {E['lugares'][v['sai']]['nome']}; falhando, a luta começa" + ('' if _nao_surpreende(E, pid) else ', e pega você desprevenido' if not v.get('com') else ', e pega vocês desprevenidos') + ')')


def _escapa(E, pid, enc):
    """(o jogador de guerra) a chance de passar no teste da fuga, em cem: a mesma soma do `fugir`"""
    p = _p(E, pid); v = p['atributos']['Agilidade']; return min(99, max(1, round(100 * T.chance_teste(T.cd(R.VIAGEM['fuga']) + enc.get('n', 1) - __import__('unica_gente').foge(E, pid) - T.bonus(v) - _fuga_soma(E, pid), v))))


def _risco(E, pid, v, enc):
    """(o jogador de guerra) a conta deste encontro, como `viagem.py atacar` o abre (porta.conta_do_encontro), numa linha; '' se não se faz"""
    import porta
    if enc['tipo'] == 'bando':
        from pessoas import padrao, veste; from itens import cat_i
        B = [dict(veste(padrao(b['nome'], b['nivel'], molde=b['molde']), arma=(b['veste']['arma'][0], cat_i(b['veste']['arma'][1])), armadura=('couro', 0)), **({'linha': b['linha']} if b.get('linha') else {})) for b in _salteadores(E, pid, v, enc)]
    else: import bichos; B = bichos.bando(enc['especie'], estado.sorte_fixa(E, f"porta|bando|{enc['especie']}"), n=enc['n'])
    x = porta.conta_do_encontro(E, pid, B, v.get('com') or (), 'longe' if enc.get('viu') == 'nós' else 'perto', 'B' if enc.get('viu') == 'nós' else None, tempo=['escuro'] if enc.get('escuro') else None, aberto=True); return x and '\n' + x


def _fuga_diz(E, pid):
    """a conta da fuga como a mesa a lê antes de rolar: os dados e o bônus da Agilidade, a pena do corpo, o pé que cresceu, o povo e a Astúcia por cima (as parcelas do fugir)"""
    return T.atr_diz(_p(E, pid)['atributos']['Agilidade'], _fuga_soma(E, pid))


def _fuga_soma(E, pid):
    import dons, tabelas_dons as TD, atributos, povos
    p = _p(E, pid); pe = (TD.pe_degrau(dons.raro_n(p))[1] if dons.raro(p) == 'pe_ligeiro' else 0) + getattr(povos, 'mod', lambda *a, **k: 0)(p, 'fuga')
    pe += __import__('nome_lamina').reconhece(E, p) + __import__('caca')._passiva_fuga(E, p)      # (variedade) _passiva_fuga          # (a equipe, nome) o título: −2 onde o nome já chegou
    return corpo.pena(p, estado.agora(E)) + pe + atributos.por_cima(E, p, 'Astúcia')


def le(E, pid): return _le(E, pid) + __import__('ceu').no_encontro(E, pid)      # (a equipe, céu) o céu do bloco em que o bicho (ou o bando) apareceu: é nele que a luta vai ser
def _le(E, pid):
    v = minha(E, pid); enc = v.get('encontro') or {}
    if v['fase'] != 'encontro': return ver(E, pid)
    if enc.get('desafeto'): return __import__('desafeto').le(E, enc, v, f"a sua Agilidade, 2d20 + {_fuga_diz(E, pid)}, contra {T.cd(R.VIAGEM['fuga']) + enc['n'] - __import__('unica_gente').foge(E, pid)}, {_escapa(E, pid, enc)}%")      # (a equipe, duelo)
    if enc['tipo'] == 'bando':
        traz = __import__('nome_lamina').diz_encontro(E, enc) if enc.get('peca') else ''      # (a equipe, nome) a peça da mão dele, na mão de um deles
        if (f_ := getattr(estado.da_etapa('passivas'), 'no_encontro', None)) and (x_ := f_(E, pid, v)): traz += f'. {x_}'      # (variedade) área 9: o `senta` da Lei do Fogo
        ar = [b['veste']['arma'][0] for b in _salteadores(E, pid, v, enc)]; ar = ', '.join(f"{ar.count(a)} de {a}" for a in dict.fromkeys(sorted(ar, key=lambda a: a == 'arco')))
        return (f"NA ESTRADA ({v['feitos']} de {v['longe']} blocos): {enc['n']} salteadores (nível perto de {enc['nivel']}; {ar}; em couro) fecham o caminho e pedem "
                f"{enc['taxa']} de prata para deixar passar{traz}.{_risco(E, pid, v, enc)}\n`viagem.py pagar` · `viagem.py atacar` (perder o campo, ou fugir no meio da luta, custa metade da sua prata) · {_fuga_conta(E, pid, v, enc)}.")
    import bichos
    return f"NA ESTRADA ({v['feitos']} de {v['longe']} blocos): {_diz_enc(E, enc, not v.get('com'))}.\n{bichos.ameaca(enc['especie'], n=enc['n'], quem=(E, pid))}{_risco(E, pid, v, enc)}\n" + ('`viagem.py segue` (é caça, não barra a estrada: some no mato) · `viagem.py atacar`.' if _presa(enc) else f"`viagem.py atacar` · {_fuga_conta(E, pid, v, enc)}.")      # (variedade) quem


def pagar(E, pid):
    v = minha(E, pid); enc = v.get('encontro') or {}; p = _p(E, pid)
    if v['fase'] != 'encontro' or enc.get('tipo') != 'bando': sys.exit('não há pedágio a pagar')
    if enc.get('desafeto'): sys.exit(f"{E['gente'][enc['desafeto']]['nome']} não quer prata: quer {p['nome']}. `viagem.py atacar` ou `viagem.py fugir`")      # (a equipe, duelo)
    if p['moedas'] < enc['taxa']: sys.exit(f"{p['nome']} tem {p['moedas']} de prata; o bando pede {enc['taxa']}")
    v.update(fase='anda', encontro=None); import unica_oficio
    _marca(E, pid, v, f"{p['nome']} paga {enc['taxa']} de prata aos salteadores {estado.em(E, v['estrada'])}", mais=[['pessoa', pid, 'moedas', 'soma', -enc['taxa']], ['estoque', v['estrada'], 'prata', 'soma', enc['taxa']]] + unica_oficio.pagou(E, pid, v['estrada']))
    return f"Pagou {enc['taxa']} de prata. O bando abre o caminho.\n" + anda(E, pid)


def _volta(E, pid, v, todos, como):
    """(a equipe, a estrada) a volta à vila de onde saiu leva os blocos que a ida levou: a de quem foge e a de quem perde o campo"""
    falta = v['feitos']
    while falta > 0 and _p(E, pid)['estado'] == 'vivo': falta -= max(1, ato.passa(E, pid, 1, 'viagem', esforco='leve', texto=f"{_p(E, pid)['nome']} {como} {estado.em(E, v['estrada'])}", com=[c for c in todos[1:] if E['gente'].get(c, {}).get('estado') == 'vivo'], uso='estrada')[0])


def fugir(E, pid, quebra=False):
    v = minha(E, pid); enc = v.get('encontro') or {}; p = _p(E, pid)
    if v['fase'] != 'encontro': sys.exit('não há de que fugir')
    import dons, tabelas_dons as TD
    todos = _todos(E, pid, v)                               # (o conserto da fase 3, DESENHO 7.8) a JURA DO CORPO DE PEDRA: fugir a quebra. Não se recusa a ordem: PARA e pergunta, antes de qualquer dado
    jura_ef, quebraram = dons.quebra_grupo(E, todos, quebra, 'fugir', 'viagem.py fugir quebra', "`viagem.py atacar`" + (' (ou `viagem.py pagar`)' if enc.get('tipo') == 'bando' and not enc.get('desafeto') else ''),
                                           'fugiu na estrada')      # (a conferência do Dia 59) a de quem vai junto também: o grupo inteiro foge
    if enc.get('viu') == 'nós' and not enc.get('desafeto'):      # (o jogador de guerra) quem viu primeiro volta sem ser visto, sem teste, como na caça: quatro lobos que não o tinham visto o mataram na fuga que falhou
        _volta(E, pid, v, todos, 'volta sem ser visto'); q_ = _p(E, pid)['estado'] == 'vivo'
        if q_: _marca(E, pid, None, f"{p['nome']} recua sem ser visto e volta para {E['lugares'][v['sai']]['nome']}", mais=[['pessoa', q, 'marca.viagem', 'poe', None] for q in todos[1:]] + jura_ef)
        return ('Recuou sem ser visto: voltou' if len(todos) == 1 else 'Recuaram sem ser vistos: voltaram') + f" para {E['lugares'][v['sai']]['nome']}" + (f", {estado.tantos(v['feitos'], 'bloco', 'blocos')} de estrada ({estado.quando(E)})" if v['feitos'] else '') + ('.' if q_ else f", e {p['nome']} morreu na volta.") + ''.join(f" {x} quebrou {dons.nome_jura('corpo_pedra')}." for x in quebraram)
    pe = TD.pe_degrau(dons.raro_n(p)) if dons.raro(p) == 'pe_ligeiro' else None           # (a parte 2, fase 3) o PÉ QUE CRESCE no teste de fuga (+2 a +8; no degrau de 25, o salteador a pé não o alcança)
    import atributos                                        # (a etapa dos atributos) a Astúcia soma por cima na fuga da estrada
    rs = estado.sorte(E, f"viagem|fuga|{pid}|{v['estrada']}|{v['feitos']}"); t = rs.randint(1, 20) + rs.randint(1, 20) + T.dados_rola(p['atributos']['Agilidade'], lambda n: rs.randint(1, n)) + T.bonus(p['atributos']['Agilidade']) + corpo.pena(p, estado.agora(E)) + (pe[1] if pe else 0) + atributos.por_cima(E, p, 'Astúcia') + __import__('povos').mod(p, 'fuga')
    t += __import__('nome_lamina').reconhece(E, p) + __import__('caca')._passiva_fuga(E, p)      # (variedade) _passiva_fuga           # (a equipe, nome) o título: −2 onde o nome já chegou
    contra = T.cd(R.VIAGEM['fuga']) + enc.get('n', 1) - __import__('unica_gente').foge(E, pid)      # (a etapa 310, a parte 10) a sola virada
    __import__('improviso').fugiu(E, pid)                   # (a equipe, céu) o improviso que entrou no número some
    jura_txt = ''.join(f" {x} quebrou {dons.nome_jura('corpo_pedra')}." for x in quebraram)
    if t >= contra or (pe and pe[3] and enc.get('tipo') == 'bando'):
        _volta(E, pid, v, todos, 'volta correndo')
        if _p(E, pid)['estado'] != 'vivo': return f"Fugiu (Agilidade {t} contra {contra}), e {p['nome']} morreu na estrada, na volta.{jura_txt}"
        _marca(E, pid, None, f"{p['nome']} foge e volta para {E['lugares'][v['sai']]['nome']} (Agilidade {t} contra {contra})", mais=[['pessoa', q, 'marca.viagem', 'poe', None] for q in todos[1:]] + jura_ef + dons.fuga_conta(E, pid, 0, vista=True, ja=jura_ef))
        return f"Fugiu (Agilidade {t} contra {contra}" + (f", com o pé que cresceu +{pe[1]}" if pe else '') + f"): voltou para {E['lugares'][v['sai']]['nome']}" + (f", {estado.tantos(v['feitos'], 'bloco', 'blocos')} de estrada ({estado.quando(E)})" if v['feitos'] else '') + '.' + jura_txt
    if jura_ef: estado.aplica(E, 'jura', jura_ef, onde=estado.onde(E, pid), quem=todos, texto=f"{' e '.join(quebraram)} quebra{'m' if len(quebraram) > 1 else ''} {dons.nome_jura('corpo_pedra')}: tentou fugir na estrada")
    return f"A fuga falhou (Agilidade {t} contra {contra}): o que estava à frente pega {'você desprevenido' if len(todos) == 1 else 'vocês desprevenidos'}.{jura_txt}\n" + _luta_abre(E, pid, 'perto', None if _nao_surpreende(E, pid) else 'A')


def _nao_surpreende(E, pid):
    """(a parte 2, fase 3) quem comanda a viagem não é surpreendido na estrada: o PÉ DE ESTRADA (o dom de feito) e o sinal O PÉ MAIS ANDADO (o líder das estradas andadas).
    (O Sono de Lebre é de cada um, na luta: luta.passo)"""
    import dons
    p = E['gente'][pid]
    return 'pe_estrada' in dons.feitos(p) or dons.sinal(E, pid, 'estradas') or __import__('magia_cena').vigia(E, [pid])      # (a segunda leva) o truque de vigiar


def atacar(E, pid, inicio=None):
    v = minha(E, pid); enc = v.get('encontro') or {}
    if v['fase'] != 'encontro': sys.exit('não há o que atacar')
    surp = 'B' if enc.get('viu') == 'nós' else None; pr = ''
    if v.get('promessa'): import unica_oficio; v = dict(v); efu, pr = unica_oficio.quebra_promessa(E, pid, v, 'atacou primeiro'); _marca(E, pid, v, f"{_p(E, pid)['nome']} ataca primeiro, e quebra a promessa da estrada", mais=efu)      # (a parte 10)
    return pr + _luta_abre(E, pid, inicio or ('longe' if enc.get('viu') == 'nós' else 'perto'), surp)


def _salteadores(E, pid, v, enc):
    """quem fecha o caminho, com a arma de cada um: o mesmo sorteio na tela do encontro e na luta (o jogador de guerra: a tela dizia "espada ou lança" de um bando com dois arcos)"""
    rs = estado.sorte(E, f"viagem|luta|{pid}|{v['estrada']}|{v['feitos']}"); cat = 1 if E['lugares'][v['estrada']].get('perigo', 1) >= 3 and rs.random() < 0.3 else 0
    B = [dict(nome=f"salteador {i + 1}", nivel=enc['nivel'], molde=rs.choice(['guerreiro', 'guerreiro', 'arqueiro']),
              veste=dict(arma=[rs.choice(['espada', 'lança', 'machado', 'adaga']), T.CATS[cat]], armadura=['couro', T.CATS[0]])) for i in range(enc['n'])]
    for b in B:
        if b['molde'] == 'arqueiro': b['veste']['arma'] = ['arco', T.CATS[0]]; b['linha'] = 'trás'
    return B


def _luta_abre(E, pid, ini, surp):
    import bichos, unica_oficio; v0 = minha(E, pid)['encontro']; e0 = estado.especie(v0['especie']) if v0['tipo'] == 'bicho' else {}; surp = unica_oficio.surpresa(E, pid, surp, estrada=True, gente=v0['tipo'] == 'bando' or bool(e0.get('povo')), especie=v0.get('especie'), ermo=v0.get('ermo'), morto='sem vida' in (e0.get('tracos') or ())); ini = unica_oficio.ALERTA.pop((pid, 'inicio'), ini)      # (a etapa 310, a parte 10) as únicas
    v = minha(E, pid); enc = dict(v['encontro']); rs = estado.sorte(E, f"viagem|luta|{pid}|{v['estrada']}|{v['feitos']}")
    if enc['tipo'] == 'bando':
        B = _salteadores(E, pid, v, enc)
        if enc.get('desafeto'): B = __import__('desafeto').lado_b(E, enc)      # (a equipe, duelo) ele, e os homens que trouxe
        if enc.get('peca'): __import__('nome_lamina').arma_bando(E, enc, B)      # (a equipe, nome) um deles luta com ela
    else:
        B = bichos.bando(enc['especie'], rs, n=enc['n'])
        if enc['especie'] not in TB.ESPECIES:
            import criaturas
            B = [criaturas.no_cenario(b) for b in B]
    A = unica_oficio.lado(E, pid, [dict(id=pid, controla=True)] + [dict(id=c) for c in v.get('com', []) if E['gente'].get(c, {}).get('estado') == 'vivo'], enc)
    pasta = os.path.join(estado.pasta(), 'lutas'); os.makedirs(pasta, exist_ok=True); base = os.path.join(pasta, f"viagem_{pid}_d{E['relogio']['dia']}b{E['relogio']['bloco']}")
    json.dump(dict(inicio=ini, lugar={}, surpresa=surp, tempo=['escuro'] if enc.get('escuro') else [], luz=not enc.get('escuro'), ermo=enc.get('ermo'), A=A, B=B),
              open(base + '_cenario.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    quadro = ato.luta_nova(E, base + '_cenario.json', base + '_luta.json')
    if enc.get('desafeto'): quadro = __import__('desafeto').abre(E, enc, base + '_luta.json')      # (a equipe, duelo) a cicatriz, o medo, a lição
    v.update(fase='luta', luta=estado.arq_guarda(base + '_luta.json'), encontro=enc)
    _marca(E, pid, v, f"{_p(E, pid)['nome']} luta {estado.em(E, v['estrada'])} contra {_diz_enc(E, enc).split(' fecham')[0].split(' (')[0]}")
    return f"A LUTA ABRE (começa {ini}" + ((', vocês surpreendidos' if v.get('com') else ', e pega você de surpresa: o primeiro turno é deles') if surp == 'A' else ', eles surpreendidos' if surp == 'B' else '') + f").\n{quadro}\nSiga com `viagem.py luta \"{_p(E, pid)['nome']}: {__import__('magia').exemplo(base + '_luta.json', _p(E, pid)['nome'])}\"`." + unica_oficio.aviso(E, pid)


def luta(E, pid, ordens=()):
    v = minha(E, pid)
    if v['fase'] != 'luta': sys.exit('não há luta aberta nesta viagem')
    out = ato.luta_roda(E, v['luta'], list(ordens))
    S = json.load(open(estado.arq_abre(v['luta']), encoding='utf-8'))
    if S['fim']: out += '\n' + acerta(E, pid)
    return out


def acerta(E, pid):
    """A LUTA ACABOU: quem morreu sai da conta (o bando da estrada, os bichos do ermo); quem ficou com o campo reparte a prata do bando e o despojo dos bichos;
    quem perdeu o campo é roubado (os salteadores levam metade da prata de quem ficou vivo)"""
    import bichos, gente, noticias
    v = minha(E, pid); enc = v['encontro']; S = json.load(open(estado.arq_abre(v['luta']), encoding='utf-8')); campo = S['fim'] == 'A'; acordo = S.get('acordo')      # (variedade) acordo: a luta que acabou sem dono do campo e sem roubo (a área 11 o escreve)
    if any(l['arq'] == v['luta'] and not l['fim'] for l in E['turno']['lutas']): ato.luta_fecha(E, S, estado.arq_abre(v['luta']))
    bs = [f for f in S['L'] if (f['lado'] == 'B' or (acordo and f.get('lado0') == 'B')) and not f.get('fera_veio')]; mortos = sum(1 for f in bs if f['estado'] == 'morto' or (campo and f['estado'] in ('caido', 'rendido')))      # (variedade)
    ficaram = [f['id'] for f in S['L'] if f['lado'] == 'A' and not (acordo and f.get('lado0') == 'B') and f.get('id') in E['gente'] and f['estado'] in ('pe', 'caido') and E['gente'][f['id']]['estado'] == 'vivo'] if campo else []      # (variedade)
    ef = []; L = []; est = v['estrada']; l = E['lugares'][est]
    if enc.get('desafeto'): ef, L, mortos = __import__('desafeto').contas(E, pid, v, enc, S, campo, ficaram, mortos)      # (a equipe, duelo) ele não é da conta do bando
    if enc['tipo'] == 'bando':
        antes = max(1, l.get('bando', 0)); saem = min(mortos, l.get('bando', 0))
        vivos = sum(f['estado'] == 'rendido' or f['estado'] == 'caido' and (f.get('morte') or (0, 0))[1] < 3 for f in bs if not enc.get('desafeto') or f.get('id') != enc['desafeto']) if S.get('var') and campo else 0; idos = max(0, saem - vivos)      # (variedade) quem vive não é dito morto
        if saem: ef.append(['lugar', est, 'bando', 'soma', -saem])
        if S.get('var') and mortos > saem > 0: L.append(f"{estado.tantos(saem, 'salteador sai', 'salteadores saem')} do bando da estrada: era tudo o que ele tinha.")      # (variedade) a luta teve mais gente do que o bando
        elif idos: L.append(f"{estado.tantos(idos, 'salteador morreu: sai', 'salteadores morreram: saem')} do bando da estrada.")
        if saem - idos and mortos <= saem: L.append(f"{estado.tantos(saem - idos, 'salteador ficou vivo no campo: sai', 'salteadores ficaram vivos no campo: saem')} do bando da estrada.")      # (variedade)
        bolsa = int(l['estoque'].get('prata', 0) * saem / antes) if saem else 0
        if campo and bolsa and ficaram:
            cada, resto = divmod(bolsa, len(ficaram)); ef.append(['estoque', est, 'prata', 'soma', -bolsa])
            ef += [['pessoa', q, 'moedas', 'soma', cada + (1 if i < resto else 0)] for i, q in enumerate(ficaram) if cada + (1 if i < resto else 0)]
            L.append(f"A bolsa dos salteadores {'vencidos' if saem - idos else 'mortos'}: {bolsa} de prata, repartida entre quem ficou com o campo.")
        if not campo and not acordo:      # (variedade) acordo
            for f in S['L']:
                q = f.get('id')
                if f['lado'] == 'A' and q in E['gente'] and E['gente'][q]['estado'] == 'vivo' and E['gente'][q]['moedas'] > 1:
                    x = E['gente'][q]['moedas'] // 2; ef += [['pessoa', q, 'moedas', 'soma', -x], ['estoque', est, 'prata', 'soma', x]]; L.append(f"Os salteadores levam {x} de prata de {E['gente'][q]['nome']}.")
                    if E['gente'].get(enc.get('desafeto') or '', {}).get('estado') == 'vivo': ef[-1] = ['pessoa', enc['desafeto'], 'moedas', 'soma', x]; L[-1] = f"{E['gente'][enc['desafeto']]['nome']} não veio pela prata, mas leva {x} de {E['gente'][q]['nome']}."      # (a equipe, duelo) a bolsa vai com ele, e volta a quem o vencer
    else:
        esp = enc['especie']; ermo = enc.get('ermo'); saem = min(mortos, ((E['lugares'].get(ermo) or {}).get('bichos') or {}).get(esp, 0)) if ermo else 0
        if saem: ef.append(['lugar', ermo, f'bichos.{esp}', 'soma', -saem])
        if campo and ficaram and mortos:
            bens = {}
            for i in range(mortos):
                b, nuc = bichos.despojo(esp, estado.sorte(E, f"viagem|despojo|{pid}|{v['feitos']}|{i}"))
                for k2, q2 in b.items(): bens[k2] = bens.get(k2, 0) + q2
            for i, (k2, q2) in enumerate(bens.items()):
                cada, resto = divmod(q2, len(ficaram))
                for j, q in enumerate(ficaram):
                    n = cada + (1 if (j - i) % len(ficaram) < resto else 0)
                    if n: ef.append(['pessoa', q, 'carga.' + k2, 'soma', n])
            mais = bichos.despojo_mais(E, [dict(especie=esp, cat=f.get('cat_corpo'), nome=f['nome']) for f in bs if f['estado'] in ('morto', 'caido', 'rendido')], ficaram, est, 'estrada'); ef += mais      # (variedade)
            if bens: L.append('Despojo: ' + ', '.join(f"{q2} de {estado.nome_bem(k2)}" for k2, q2 in bens.items()) + '.')
            L += bichos.despojo_diz(E, mais)      # (variedade)
    for q in ficaram[1:]: ef += gente.lembra(E, q, pid, 'lutou ao meu lado na estrada', 1)
    if campo and enc.get('peca'): ef += __import__('nome_lamina').toma(E, pid, enc, S, L)      # (a equipe, nome) quem a levava caiu: ela volta
    import unica_oficio; ef += unica_oficio.campo(E, S, ficaram)      # (a parte 10) o que ficou no chão
    if mortos and campo: ef += noticias.nova(E, est, f"{E['gente'][pid]['nome']} venceu {'salteadores' if enc['tipo'] == 'bando' else 'bichos'} {estado.em(E, est)}" + noticias.sinete(E, pid), 1, ('estrada',), quem=pid)       # (fase 1a) o sinete da arma vai na notícia
    vivo = E['gente'][pid]['estado'] == 'vivo'
    if not vivo:
        v2 = None; L.append(f"{E['gente'][pid]['nome']} morreu {estado.em(E, est)}: o que levava fica na estrada.")
    elif campo or S['fim'] in ('impasse', 'empate'): v2 = dict(v, fase='anda', encontro=None, luta=None)
    else: v2 = None
    todos = _todos(E, pid, v); cai = None      # (variedade) cai
    if v2 is None and vivo:                                 # (o Mestre, no achado do jogador da estrada) quem perde o campo volta a pé, como quem foge: a volta custa os blocos da ida (ele aparecia na vila na mesma hora)
        estado.aplica(E, 'viagem', ef + [['pessoa', pid, 'marca.viagem', 'poe', dict(v, fase='anda', encontro=None, luta=None)]], onde=est, quem=todos, texto=f"as contas da luta {estado.em(E, est)}"); ef = []; cai = G.primeiro('queda.decide', E, pid, v, S)      # (variedade) a prata já saiu, e a volta (em que ainda se morre) não começou
        if cai is None: _volta(E, pid, v, todos, 'volta da luta perdida')      # (variedade)
        vivo = E['gente'][pid]['estado'] == 'vivo'; n_ = v['feitos']
        if cai is not None: L += list(cai.get('linhas') or [])      # (variedade)
        else: L.append(f"{'Perderam o campo: voltam' if v.get('com') else 'Perdeu o campo: volta'} para {E['lugares'][v['sai']]['nome']}" + (f", {estado.tantos(n_, 'bloco', 'blocos')} de estrada ({estado.quando(E)})" if n_ else '') + '.' if vivo else f"{E['gente'][pid]['nome']} perdeu o campo e morreu na estrada, na volta.")      # (variedade)
    estado.aplica(E, 'viagem', ef + [['pessoa', pid, 'marca.viagem', 'poe', v2]] + ([['pessoa', q, 'marca.viagem', 'poe', None] for q in todos[1:]] if v2 is None else []),
                  onde=est, quem=todos, texto=f"as contas da luta {estado.em(E, est)}" + (': o campo é de quem viaja' if campo else '') if v2 or not vivo else f"{E['gente'][pid]['nome']} larga a viagem: a estrada foi perdida")
    if v2 and acordo and (cai := G.primeiro('queda.decide', E, pid, v, S)) is not None:      # (variedade) o acordo larga o campo, e quem ficou caído nele pode ficar na mão deles: a viagem acaba ali
        estado.aplica(E, 'viagem', [['pessoa', q, 'marca.viagem', 'poe', None] for q in todos], onde=est, quem=todos, texto=f"{E['gente'][pid]['nome']} não segue viagem"); v2 = None; L += list(cai.get('linhas') or [])      # (variedade)
    if enc.get('desafeto') and cai is None: L += __import__('desafeto').decide(E, pid, enc)      # (a equipe, duelo) quem caiu na mão dele: a caixa pergunta (variedade: cai)
    return '\n'.join(L + (['`viagem.py segue` continua o caminho.'] if v2 else []))


def segue(E, pid):
    v = minha(E, pid)
    if v['fase'] == 'luta':
        S = json.load(open(estado.arq_abre(v['luta']), encoding='utf-8'))
        if not S['fim']: sys.exit('a luta não acabou: `viagem.py luta "Nome: ordem"`')
        out = acerta(E, pid)                                # (o jogador de guerra) quem fugia da luta rodada pelo `ato.py` ficava preso na estrada: as contas o mandavam de volta à vila, a ordem recusava ("não está viajando") e nada se gravava, para sempre
        if not isinstance((_p(E, pid).get('marca') or {}).get('viagem'), dict): return out
        v = minha(E, pid); return out.replace('`viagem.py segue` continua o caminho.', '').rstrip() + '\n' + anda(E, pid)
    if v['fase'] == 'encontro' and _presa(v.get('encontro') or {}):      # (o jogador de guerra) duas corças trancavam a estrada: ou a luta, ou a volta para trás
        enc = v['encontro']; n = enc['n']; quem = _diz_enc(E, enc).split(' ', 1)[1].split(' (')[0]; v.update(fase='anda', encontro=None); _marca(E, pid, v, f"{_p(E, pid)['nome']} deixa passar {quem} {estado.em(E, v['estrada'])}")
        return f"{'A caça ergue a cabeça e some' if n == 1 else 'As cabeças se erguem, e a caça some'} no mato ({quem}).\n" + anda(E, pid)
    if v['fase'] == 'encontro': enc = v.get('encontro') or {}; sys.exit('há algo à frente: ' + ('`viagem.py pagar`, ' if enc.get('tipo') == 'bando' and not enc.get('desafeto') else '') + '`viagem.py atacar` ou `viagem.py fugir`')      # (a equipe, acertos) o pedágio só se oferece ao bando: diante do bicho, `pagar` se recusava
    return anda(E, pid)


def volta(E, pid):
    v = minha(E, pid); efu = []; pr = ''
    if v['fase'] != 'anda': sys.exit('resolva antes o que está à frente (`viagem.py ver`)')
    if v.get('promessa'): import unica_oficio; efu, pr = unica_oficio.quebra_promessa(E, pid, v, 'deu meia-volta')      # (a parte 10)
    v.pop('visto', None); v.update(sai=v['para'], para=v['sai'], feitos=v['longe'] - v['feitos'])
    _marca(E, pid, v, f"{_p(E, pid)['nome']} dá meia-volta {estado.em(E, v['estrada'])}", mais=efu)
    return pr + anda(E, pid)


def acampa(E, pid, n, manto=()):
    v = minha(E, pid)
    if v['fase'] != 'anda': sys.exit('resolva antes o que está à frente (`viagem.py ver`)')
    import unica_oficio; Q = unica_oficio.manto(E, pid, manto) if manto else []      # (a parte 10) o Manto para Três: quem dorme debaixo dele
    com = [c for c in v.get('com', []) if E['gente'].get(c, {}).get('estado') == 'vivo']
    for i in range(n):
        import magia_cena; grupo = [pid] + com; enc = _encontro(E, pid, dict(v, feitos=v['feitos'] + 100 + i, na_mao=True), vezes=magia_cena.noite(E, grupo))      # (variedade: na_mao) (a segunda leva) a casa benta: metade dos encontros, e morto não entra
        if enc and magia_cena.noite(E, grupo, enc): enc = None
        if enc: enc = dict(enc, parado=True)                # (a equipe, céu) ele dormia: não andou neste bloco, e o céu da luta é o de onde a cama está (ceu.terra)
        ato.passa(E, pid, 1, 'dormir', dorme='chao', texto=f"{_p(E, pid)['nome']} dorme {estado.em(E, v['estrada'])}", com=com, para=False, uso='estrada')
        if enc and G.ha('viagem.encontro') and (e2 := encontro_var(E, pid, dict(v, acampa=True), dict(enc, viu='eles'))) != dict(enc, viu='eles'):      # (variedade) trocado ou tirado: tirado, o sono segue
            if e2: v.update(fase='encontro', encontro=e2); _marca(E, pid, v, f"{_diz_enc(E, e2)} no acampamento"); return f"No meio do sono: {le(E, pid)}"      # (variedade)
            continue      # (variedade)
        if enc:
            v.update(fase='encontro', encontro=dict(enc, viu='eles')); _marca(E, pid, v, f"{_diz_enc(E, enc)} no acampamento")
            return f"No meio do sono: {le(E, pid)}"
    efu = unica_oficio.manheceu(E, pid, Q) if Q and n >= 2 else []
    if efu: _marca(E, pid, minha(E, pid), 'a noite debaixo do manto vale de repouso às feridas', mais=efu)
    return f"Dormiu {n} blocos na estrada{', com o manto aberto: debaixo dele o chão valeu por cama' if Q else ''}. `viagem.py segue` continua."


def larga(E, pid, porque):
    p = _p(E, pid); v = (p.get('marca') or {}).get('viagem')
    if not isinstance(v, dict) or v.get('de') is not None: sys.exit(f"{p['nome']} não comanda viagem aberta")
    if not (porque or '').strip(): sys.exit('diga por que a viagem é fechada: `viagem.py larga "por quê"`')
    acabou, conta = ato.luta_da_saida(E, v.get('luta'), v.get('fase') == 'luta' and isinstance(v.get('encontro'), dict))      # (a equipe, acertos) como o `caca.py larga`
    if acabou:
        conta += '\n' + acerta(E, pid); v = (_p(E, pid).get('marca') or {}).get('viagem')
        if not v: return conta
    todos = [pid] + [c for c in v.get('com', []) if c in E['gente']]
    estado.aplica(E, 'mestre', [['pessoa', q, 'marca.viagem', 'poe', None] for q in todos if isinstance((E['gente'][q].get('marca') or {}).get('viagem'), dict)], quem=todos,
                  texto=f"o Mestre fecha a viagem de {p['nome']}: {porque}")
    if acabou: return f'{conta}\nA viagem foi fechada ({porque}): as contas da luta entraram, e nada mais.'
    return 'A viagem foi fechada sem as contas.' + conta


def ver(E, pid):
    p = _p(E, pid); v = (p.get('marca') or {}).get('viagem')
    if isinstance(v, dict) and v.get('de') is None:
        if v['fase'] == 'encontro': return le(E, pid)
        return f"{p['nome']} está {estado.em(E, v['estrada'])}, de {E['lugares'][v['sai']]['nome']} para {E['lugares'][v['para']]['nome']}: {v['feitos']} de {v['longe']} blocos" + (f"; EM LUTA: `viagem.py luta \"{p['nome']}: atacar\"` (acabada a luta, `viagem.py segue`)." if v['fase'] == 'luta' else '. `viagem.py segue` continua; `viagem.py volta` dá meia-volta; `viagem.py acampa N` dorme na estrada.')      # (a equipe, acertos) dizia "(anda)" ou "(luta)", e não o que cabe
    import regiao
    return '\n'.join(regiao.mesa(E)) or 'não há estrada daqui.'


def mesa(E):
    if not tem(E): return []
    eu = estado.eu(E)
    if not eu or E['gente'][eu]['estado'] != 'vivo': return []
    k = estado.viajante(E, eu)
    return [f"**A viagem:** {ver(E, k)}"] if k else []


@G.na_tela      # (variedade)
def main(a=None):
    import unica_oficio
    a = sys.argv[1:] if a is None else list(a); op = dict(x.split('=', 1) for x in a if '=' in x and not x.startswith('"')); pos = [x for x in a if x not in [f'{k}={v}' for k, v in op.items()]]
    cmds = ('ver', 'ir', 'pagar', 'atacar', 'fugir', 'luta', 'segue', 'volta', 'acampa', 'larga')
    if not pos or pos[0] not in cmds and unica_oficio.U.sem_acento(pos[0]) not in unica_oficio.ORDENS['viagem']: print(__doc__); return
    pos = __import__('sombra').palavras('viagem', pos, op)      # (o que sobra) a palavra e a opção que o comando não conhece recusam aqui: tabelas_palavras.py
    E = estado.carrega(); pid = estado.pessoa_dita(E, op.get('quem'))
    c = pos[0]
    if c == 'ver': print(ver(E, pid)); return
    unica_oficio.DITO = {k: v for k, v in op.items() if k in ('inicio',)}; unica_oficio.ato_abre(E, pid)
    if c == 'ir':
        un, resto, dev = unica_oficio.ditas_estrada(E, pid, [x for x in pos[1:] if x != 'sozinho'])      # (a etapa 310, a parte 10) o que se diz ao sair: marcha, promessa; devagar
        if not resto: sys.exit('use: `viagem.py ir DESTINO [com=ID,ID] [devagar]`')
        com = [x for x in op.get('com', '').split(',') if x]; destino = ' '.join(resto); fica = espera_quem(E, pid, destino, com)
        if fica and 'sozinho' not in pos[1:]: sys.exit(fica)
        out = ir(E, pid, destino, com, un, dev)
    elif c not in cmds: out = unica_oficio.ordem(E, pid, 'viagem', pos, op)      # (a parte 10) as ordens das únicas da estrada
    elif c == 'atacar': out = atacar(E, pid, op.get('inicio'))
    elif c == 'luta': out = luta(E, pid, pos[1:])
    elif c == 'acampa':
        if len(pos) != 2 or not pos[1].isdigit(): sys.exit('use: `viagem.py acampa N [manto=ID,ID]`')
        out = acampa(E, pid, int(pos[1]), [x for x in op.get('manto', '').split(',') if x])
    elif c == 'larga':
        if len(pos) < 2: sys.exit('use: `viagem.py larga "por quê"`')
        out = larga(E, pid, ' '.join(pos[1:]))              # (a equipe, acertos) idem: a razão inteira
    elif c == 'fugir': out = fugir(E, pid, quebra='quebra' in pos[1:])
    else: out = {'pagar': pagar, 'segue': segue, 'volta': volta}[c](E, pid)
    out = '\n'.join([unica_oficio.ato_fecha(E, pid, out)] + __import__('catalogo').disse(E)); estado.grava(E); print(out)      # (a equipe, catálogo) a Marcha Longa e o grau que subiu


if __name__ == '__main__':
    __import__('ganchos').tela_inteira()      # (variedade)
    import signal; hasattr(signal, 'SIGPIPE') and signal.signal(signal.SIGPIPE, signal.SIG_DFL)
    if __import__('unica_gente').comando('viagem'): sys.exit()      # (a etapa 310, a parte 10) a ordem de uma única da gente
    main()
