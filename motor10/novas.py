"""novas.py: MOTOR 10, a etapa do Dia 310 (a equipe), a parte 8, NOVAS: AS TÉCNICAS NOVAS, OS GESTOS DA ARMA E A HORA CERTA (os números: tabelas_novas.py; a regra: projeto/etapa_310/regra_novas.md).

POR QUE EXISTE. O jogador disse que "só há o ataque básico". Na parada da luta ele via três ou quatro ordens, e uma ou duas que pesassem diferente. Três coisas mudam isso:
  1. 19 TÉCNICAS: os treze ofícios e tradições ganham a deles (o ferreiro joga a brasa, a curandeira conhece o nervo, o mago tem o que fazer com 1 de Mana), as armas pobres ganham a que lhes
     faltava, e quem luta de mãos ganha duas. São linhas de tabela: o executor é o das Artes (habilidade.arte_faz), e aqui mora só o que a linha nova pede e ele não sabia fazer.
  2. O GESTO DA ARMA: um por família, de quem tem a arma na mão, sem vaga nem marca (um golpe mais fraco que faz outra coisa: derruba, tonteia, afasta).
  3. O CICLO de um contra um: a GUARDA FECHADA (as ações do turno atrás da arma) deixa ABERTO quem erra nela de perto, e a HORA CERTA cobra de quem está aberto, no chão, tonto, preso ou sem fôlego.
     Bater sempre já não é a única resposta certa, e esperar deixa de ser perder a vez.

SÓ EM QUEM O JOGADOR COMANDA: o gesto entra na ficha de luta (`gestos_de`) de quem ele comanda, no começo dela ou na primeira ordem (`comanda`); o robô não o usa. A luta em que ninguém o faz é a de
antes, dado por dado (`tabelas_novas.GESTO_VALE = False` a refaz sem ele, e o banco compara as duas).

Quem chama daqui: o habilidade.py (o executor das Artes, o errar, a pena, a quebra, o robô, o quadro), o luta.py (a ordem; a perna presa pelo Agarrão numa luta sem magia), o agora.py (o alvo da linha),
o etapa310.py e o gera.py (a entrada: quem no mundo as sabe e as ensina). Nada daqui cria prata nem sorteia fora da semente."""
import tabelas_novas as N
import tabelas_habilidades as H
import luta as L
import habilidade as HB

MARCO = 'entrada/novas'
def vale(E): return ((E.get('mundo') or {}).get('oculto') or {}).get(MARCO) is not None
def _menos(x): return str(x).replace('-', '−')
def minha(k): h = H.ARTES.get(k) or {}; return bool(N.linha(k) or any(h.get(c) for c in N.CAMPOS))      # a linha é daqui, ou traz um campo que só daqui se lê (a trança de duas, por exemplo)


# ---------- o que a linha nova pede do alvo e de quem a faz ----------
def _preso(S, e): return bool(e['preso'] or (e.get('est') or {}).get('preso') or S.get('unicas') and L.unica_luta.preso(S, e))


def esta(S, f, e, x):
    """o inimigo e está neste estado agora? (x: uma das palavras do so_em; f, de quem é a técnica)"""
    if x == 'chao': return bool(e['chao'])
    if x == 'preso': return _preso(S, e)
    if x == 'sangra': return bool(e['sangra'] or e['filetes'])
    if x == 'tonto': return bool(e['perde_turno'] or e['atordoado'] or e['aberto'] >= S['r'])
    if x == 'folego': return e['fol'] <= 0
    if x == 'errou': return e.get('abriu', -1) >= S['r']
    return x == 'agressor' and f.get('agressor') == e['nome']


def _cabe(S, f, k, e):
    h = H.ARTES[k]; so = h.get('so_em'); return not so or any(esta(S, f, e, x) for x in so)
def _caiu(k, e): return bool(H.ARTES[k].get('uma_vez')) and k in (e.get('caiu_em') or ())
def serve(S, f, k, e): return _cabe(S, f, k, e) and not _caiu(k, e)
def ao_alcance(S, f, k, w): return [x[0] for x in L.alvos(S, f, dict(w, alcance=HB._arte_alc(k, w)), cerco=False) if serve(S, f, k, x[0])]


def alvo(S, f, k, al):
    """em quem a mesa sugere a técnica k: o que ele já mirava, se serve; senão, o mais perto que serve; senão, o mesmo"""
    if al is None or serve(S, f, k, al): return al
    return min((e for e in L.inimigos(S, f) if serve(S, f, k, e)), key=lambda e: (L.dist(f, e), e['nome']), default=al)


def abertos(S, f): return [e for e in L.inimigos(S, f) if serve(S, f, 'hora_certa', e)]
def como(S, f, k, e):
    """por que a técnica serve neste inimigo agora: "está no chão e sem fôlego", "errou na sua guarda" ('' se não serve)"""
    out = []
    for x in H.ARTES[k]['so_em']:
        if esta(S, f, e, x): d = __import__('leitura')._no_genero(e, N.ESTADOS[x]); out.append(d[4:] if d.startswith('que ') else d if out else f'está {d}')
    return ', '.join(out[:-1]) + (' e ' if out[1:] else '') + ''.join(out[-1:])


def sem_arma(S, f, k):
    """a arma na mão não serve a esta técnica: ('espera' | 'nao', porquê)"""
    ar = H.HABILIDADES[k]['armas'] or ()
    if f['arma']['distancia'] and not f['sem_arma'] and HB._familia(S, f['arma']) in ar: return 'espera', 'inimigo colado: com a arma de perto na mão, não atira'
    return 'nao', f"{HB.nome(k)} pede {'as mãos nuas' if ar == ('punho',) else ' ou '.join(ar) + ' na mão'}"


def falta(S, f, k, alvo, w, na_ordem):
    """o que a linha nova pede e não há agora: ('espera' | 'nao', porquê), ou None. A ordem dita agora é recusada antes do dado ('nao'); a que já está de pé espera"""
    h = H.ARTES[k]; st = 'nao' if na_ordem else 'espera'
    if h.get('escudo') and not (f.get('escudo') and w['maos'] == 1 and not w['distancia'] and L.inteiro(S, f['escudo']['item'])): return 'nao', f'{HB.nome(k)} pede o escudo no braço, inteiro, e uma arma de uma mão'
    if h.get('recarga') and (f.get('gesto_t') or {}).get(k, -99) + h['recarga'] > f['turnos_n'] + (1 if na_ordem else 0): return st, 'saiu agora há pouco: volta no turno que vem'
    cs = [e for e in L.inimigos(S, f) if not alvo or e['nome'] == alvo]
    if not cs: return None                                  # (o alvo que já não está de pé: quem o diz é o arte_pode)
    if h.get('uma_vez') and all(_caiu(k, e) for e in cs): return 'nao', f'{alvo} já caiu nela nesta luta' if alvo else 'todos já caíram nela nesta luta'
    if h.get('so_em') and not any(_cabe(S, f, k, e) for e in cs):
        d = [y for x in h['so_em'] for y in N.ESTADOS[x].split(' ou ')]; return st, f"{HB.nome(k)} pede um inimigo {', '.join(d[:-1]) + ' ou ' + d[-1] if len(d) > 1 else d[0]}" + (f' ({alvo} não está)' if alvo else '')
    return None


# ---------- o preço e o que a linha nova faz ----------
def paga_diz(h): return 'sem custo' if not h['folego'] else f"{h['folego']} de fôlego"


def na_mesa(S, f, x):
    """o preço e o quanto resta das novas, na linha da mesa (habilidade.artes_agora): o que não cobra fôlego nem Mana, o sangue que ela cobra, e uma vez em cada inimigo"""
    h = H.ARTES[x['k']]
    if h.get('uma_vez'): x['preco'] = 'sem custo e sem ação'; x['resta'] = sum(1 for e in L.inimigos(S, f) if not _caiu(x['k'], e)); x['cada'] = True
    elif h['acoes'] == 'resto': x['preco'] = 'as ações do turno'; x['resta'] = None
    if h.get('pv'): x['preco'] += f" e {max(1, int(f['pvmax'] * h['pv']))} do seu PV"
    if h.get('gesto'): x['gesto'] = True


SO_UMA = ', uma vez em cada inimigo'


def na_ordem(S, f, a, al, o):
    """a linha das ORDENS DE AGORA (agora._artes): o preço de quem não cobra fôlego nem Mana sai inteiro, sem "dá para"; e a que pede um estado diz qual deles o alvo tem"""
    if a.get('cada'): o['preco'] = f"{a['preco']}{SO_UMA}"; o['faz'] = o['faz'].replace(f', sem gastar ação{SO_UMA}', '')      # (o preço já o diz)
    elif a['resta'] is None: o['preco'] = a['preco']
    if a['pode'] and H.ARTES[a['k']].get('so_em') and al and (q := como(S, f, a['k'], al)):
        diz, _, resto = o['faz'].partition(' em quem '); resto = resto[resto.index(' ('):] if ' (' in resto else ''      # (dito por que o alvo serve, o "só em quem..." da frase não diz mais nada; a nota de quem está longe fica)
        o['faz'] = f"{diz.removesuffix(' só').rstrip(',:;')}: {al['nome']} {q}{resto}"      # o que ela dá primeiro: a tela apertada corta o fim


def cobra(S, f, k):
    """o que a linha nova cobra além do fôlego e da Mana: o próprio sangue (nunca o derruba) e o descanso do gesto"""
    h = H.ARTES[k]
    if h.get('recarga'): f.setdefault('gesto_t', {})[k] = f['turnos_n']
    if h.get('pv'):
        q = min(max(1, int(f['pvmax'] * h['pv'])), f['pv'] - 1)
        if q > 0: f['pv'] -= q; L.diz(S, f"  {f['nome']} paga {q} do próprio sangue ({f['pv']}/{f['pvmax']})")


def pega(k, es):
    """a de uma vez por inimigo já foi neles, pegue ou não"""
    if H.ARTES[k].get('uma_vez'):
        for e in es: e.setdefault('caiu_em', []).append(k)


def fecha_guarda(S, f, k, gr):
    """A GUARDA FECHADA: as ações do turno viram Defesa até o próximo turno e 1 de fôlego de volta; quem errar nele de perto se abre (`errou`)"""
    f['pele_f'] = HB._an(k, 'defesa', gr); f['guarda_t'] = f['turnos_n']; tinha = f['fol']; f['fol'] = min(f['folmax'], f['fol'] + HB._an(k, 'devolve', gr, 0))
    L.diz(S, f"  {f['nome']} fecha a guarda: +{f['pele_f']} na Defesa até o próximo turno" + (f" e {f['fol'] - tinha} de fôlego de volta" if f['fol'] > tinha else '') + ' (quem errar nele de perto se abre)')


def na_guarda(f): return f.get('guarda_t') is not None and f['guarda_t'] == f['turnos_n']


def errou(S, a, e, k=None):
    """a errou em e (um golpe; ou o lance da Arte k, se ele ia contra a Defesa): se e está na Guarda Fechada e a bateu de perto, a fica ABERTO para a Hora Certa até o fim da rodada seguinte (e a luta de quem o
    jogador comanda para: é a hora de cobrar)"""
    if k and H.ARTES[k].get('contra') == 'firmeza' or not na_guarda(e) or e['estado'] != 'pe' or a['estado'] != 'pe' or L.dist(a, e) > N.GUARDA_CASAS or a.get('abriu', -1) > S['r']: return
    a['abriu'] = S['r'] + 1; HB._conta(S, 'abriu'); L.diz(S, f"    {a['nome']} errou na guarda de {e['nome']}: está com a guarda ABERTA")
    if e.get('cobra_t') == e['turnos_n']: return            # (a luta já parou nesta guarda: quem se abre depois do primeiro fica no quadro, e a mesa não pergunta quatro vezes a mesma coisa)
    e['cobra_t'] = e['turnos_n']
    L._para(S, e, f"{a['nome']} errou na guarda de {e['nome']} e está com a guarda ABERTA: é a hora de cobrar", so_controlado=True)      # (a ordem quem a escreve são as ORDENS DE AGORA, logo embaixo: aqui ela saía também a quem já não tinha fôlego para ela)


def cega(S, e, v):
    """a areia, o ácido, o braço dormente, a voz: e golpeia pior por v[1] turno(s) dele (vale a pior; não soma)"""
    if e['estado'] != 'pe': return
    velha = e.get('areia'); q, ate = v[0], e['turnos_n'] + v[1]
    if velha and velha[1] > e['turnos_n']: q, ate = min(q, velha[0]), max(ate, velha[1])
    e['areia'] = [q, ate]; HB._conta(S, 'cega'); L.diz(S, f"    {e['nome']} vai golpear pior ({_menos(q)} no acerto) no{'s' if v[1] > 1 else ''} próximo{'s' if v[1] > 1 else ''} {f'{v[1]} turnos' if v[1] > 1 else 'turno'}")


def cego(e): x = e.get('areia'); return bool(x and x[1] > e['turnos_n'])      # a pena ainda vai valer no turno que vem dele
def pena(a): x = a.get('areia'); return x[0] if x and a['turnos_n'] <= x[1] else 0


def onde(a, parte):
    """(luta._golpe) a técnica que diz onde bate, bate lá: o Tiro na Perna abre ferida na perna. O dado rolou do mesmo jeito, e é dele a peça que protege: mirar na cabeça de quem não tem elmo não multiplica o
    golpe por dois e meio (quem luta sem elmo guarda a cabeça primeiro)"""
    return (H.ARTES.get(a['_arte']['k']) or {}).get('parte') or parte


def meia(k, w):
    """na arma que se recarrega, esta técnica soma a metade? As de MEIA_NA_BESTA, e a trança pequena que leva uma delas (a que paga Mana é um lance, e não um tiro da arma; a que só a besta faz vai inteira)"""
    h = H.ARTES.get(k) or {}
    return bool(w.get('recarga')) and h.get('porte') == 'pequena' and (H.HABILIDADES.get(k) or {}).get('armas') != ('besta',) and any(x in N.MEIA_NA_BESTA for x in (k, *(h.get('de') or ())))


def no_golpe(k, gr, w):
    """o que a técnica pequena põe no golpe da arma (o `_arte` da ficha): o acerto e o dano da linha dela, no grau; na besta, as de MEIA_NA_BESTA somam a metade (e o fogo também: habilidade._arte_efeitos)"""
    ac, dn = HB._an(k, 'acerto', gr, 0), HB._an(k, 'dano', gr, 1.0)
    return dict(k=k, gr=gr, acerto=ac // 2, dano=1 + (dn - 1) / 2, meia=True) if meia(k, w) else dict(k=k, gr=gr, acerto=ac, dano=dn)


def quebra(a, w, pc, vestida, q0):
    """a fração da armadura MELHOR que a arma que protege contra esta técnica (a Veia da Pedra, a Faca na Costela): a mais forte entre ela e a do Golpe de Quebra, sem somar. O fôlego que a quebra cobra no
    luta._golpe volta: a técnica já cobrou o dela"""
    x = a.get('_arte'); q = HB._an(x['k'], 'quebra', x['gr']) if x and vestida and pc and pc['cat'] > w['cat'] else None
    if not q: return q0
    a['fol'] += 1; return min(q, q0) if q0 else q


def de_novo(S, f, k, gr, w, alvo):
    """a pequena de mais de um golpe (as Duas Setas): os outros da mesma puxada, já pagos. Caiu o primeiro alvo, vão no seguinte ao alcance"""
    for _ in range(HB._an(k, 'golpes', gr) - 1):
        es = HB._arte_alvos(S, f, k, w, alvo) or HB._arte_alvos(S, f, k, w)
        if f['estado'] != 'pe' or S['fim'] or not es: return
        f['_arte'] = dict(k=k, gr=gr, acerto=HB._an(k, 'acerto', gr, 0), dano=HB._an(k, 'dano', gr, 1.0))
        try: L.golpe(S, f, es[0], w, livre=HB.nome(k))
        finally: f.pop('_arte', None)


def mao_livre(k): return bool((H.ARTES.get(k) or {}).get('mao_livre'))


def punhado(S, f, e, w, k, gr):
    """A OUTRA MÃO É QUE JOGA (a linha com mao_livre: a Areia nos Olhos). O acerto e o peso do golpe são os dele, e nada da arma que está na outra mão vai junto nem se gasta: o efeito, a dose, o óleo e o fio dela
    ficam; a besta continua carregada; o poder da peça de lenda e o remate da única esperam o golpe de verdade; e o primeiro golpe da luta ainda está por vir (o Primeiro Talho não vai num punhado de terra)"""
    w = dict({c: w[c] for c in N.DA_MAO if c in w}, nome='a mão livre', item=(f.get('punho') or w)['item'], efeitos={'nao_quebra': True}, distancia=False, haste=False, recarga=0)
    fica = {c: f.pop(c) for c in N.FICA_NA_ARMA if c in f}; f['classe_bateu'] = True; f['_arte'] = dict(k=k, gr=gr, acerto=HB._an(k, 'acerto', gr, 0), dano=HB._an(k, 'dano', gr, 1.0))
    try: L.golpe(S, f, e, w, livre=HB.nome(k))
    finally:
        for c in ('_arte',) + N.FICA_NA_ARMA: f.pop(c, None)
        f.update(fica)


# ---------- a perna presa pelo Agarrão, na luta sem magia (na de magia, o prazo é do magia.fim_turno) ----------
def preso(S, f): return bool(S.get('artes') and not S.get('magia') and (f.get('est') or {}).get('preso'))


def fim_turno(S, f):
    s = f.get('est') or {}
    if S.get('magia') or not s.get('preso'): return
    s['preso'] -= 1
    if s['preso'] <= 0:
        s.pop('preso')
        if f['estado'] == 'pe' and not f['preso']: L.diz(S, f"  {f['nome']} se solta")      # (a perna ferida ou o laço da única ainda podem segurar: aí, não se diz que ele está livre)


# ---------- os gestos: quem os tem, e quando ----------
def _familias(S, f):
    """{família: a mão dele nela} das armas que ele leva à luta (e das mãos nuas)"""
    out = {}
    for w in (f.get('arma'), f.get('arma2'), f.get('punho')):
        fam = HB._familia(S, w) if w else None
        if fam: out[fam] = max(out.get(fam, 0), w['mao'] if isinstance(w.get('mao'), int) else f.get('maestria', 0) or 0)
    return out


def gestos_de(S, f):
    """{gesto: a casa} de quem o jogador comanda: o de cada família que ele leva, pela mão nela; a Hora Certa e a Guarda Fechada, pela melhor mão das armas dele"""
    so = _gesto_do_mundo(f)      # (variedade)
    if not N.GESTO_VALE or f.get('bicho') or not so and (not f.get('controla') or f['lado'] != 'A'): return {}      # (variedade) so
    fams = _familias(S, f); arma = {x: m for x, m in fams.items() if x != 'punho'} or fams; out = {}
    for k, h in N.GESTOS.items():
        ms = [m for x, m in fams.items() if x in h['armas']] if h['armas'] else list(arma.values())
        if ms and (not so or k == so): out[k] = N.casa(max(ms))      # (variedade) so
    return out


def _gesto_do_mundo(f): return None if f.get('controla') else (f.get('ind') or {}).get('gesto')      # (variedade) f['ind']['gesto']: o único gesto de quem o jogador não comanda, que a índole (11) lhe deu


def tem_gesto(S): return N.GESTO_VALE and any((f.get('controla') and f['lado'] == 'A' or _gesto_do_mundo(f)) and not f.get('bicho') for f in S['L'])      # (variedade) _gesto_do_mundo


def comanda(S, f):
    """a primeira ordem a quem o jogador ainda não comandava, no meio da luta: os gestos dele entram (e a luta sem habilidade passa a tê-la). Nada mais muda nele"""
    if not N.GESTO_VALE or f['lado'] != 'A' or f.get('bicho') or 'hora_certa' in (f.get('hab') or {}): return
    if not S.get('hab'):
        S['hab'] = True
        for o in S['L']: HB.prepara(S, o)
    f['hab'].update(gestos_de(S, dict(f, controla=True))); S['artes'] = True


def larga(S, f, k):
    """o gesto que mexe na carga de cabeça liga a conta dela na luta (a cabeça firme, o turno perdido: 3.5) quando sai, e só então: a luta em que ninguém o faz é a de antes"""
    if H.ARTES[k].get('gesto') and 'cabeca' in H.ARTES[k]['g']: S['gesto_cabeca'] = True; S['carga_cabeca'] = True


def inteiro(S, f, resto):
    """a ordem `fazer NOME...` diz o nome INTEIRO de uma técnica ou de um gesto que ele tem, de duas palavras ou mais? Então ela é dela, e não da única da classe que divide com ela a primeira palavra (a correia,
    a ponta, a hora). O nome de uma palavra só continua primeiro da única"""
    import magia
    pal = magia._sem_acento(resto).split()[1:]
    return any(len(w) > 1 and pal[:len(w)] == w for w in (magia._sem_acento(HB.nome(k)).split()[1:] for k in HB.artes_de(f)))


# ---------- o robô: quando a gente do mundo solta uma das novas ----------
def _feitico_sai(f):
    """quem lança: ainda há Mana para um feitiço que fere ou que cura? Então a técnica barata espera (a Mana é dele)"""
    import magia; TM = magia.TM
    return any((TM.FEITICOS[x].get('dado') or TM.FEITICOS[x].get('tipo') in ('cura', 'amparo', 'seiva')) and TM.FEITICOS[x].get('tipo') != 'rito' and (f.get('mana') or 0) >= magia.custo(f, x) for x in f.get('feiticos') or () if x in TM.FEITICOS)


def robo(S, f, k, w):
    """a regra curta das novas para quem o jogador não comanda: (alvo, None): vai nele · False: agora não · None: a regra das outras Artes decide"""
    h = H.ARTES[k]; perto = HB._arte_ao_alcance(S, f, k, w)
    if h.get('gesto') and _gesto_do_mundo(f) != k or not perto: return False      # (variedade) _gesto_do_mundo
    if k in N.FRACA and _feitico_sai(f): return False
    if h['g'].get('cega') and all(cego(e) for e in HB._arte_alvos(S, f, k, w)): return False
    if k == 'agarrao':                                      # trava quem ainda não está preso
        cs = [e for e in perto if not _preso(S, e)]; return (cs[0]['nome'], None) if cs else False
    if k == 'ajoelha':                                      # não derruba quem já está no chão
        cs = [e for e in perto if not e['chao']]; ag = next((e for e in cs if e['nome'] == f.get('agressor')), None)
        return ((ag or min(cs, key=lambda e: (e['pv'] / e['pvmax'], e['nome'])))['nome'], None) if cs else False
    if k == 'virote_joga': return (perto[0]['nome'], None) if w['distancia'] else False
    if h['g'].get('quebra') and L.T.FAMILIAS.get(HB._familia(S, w), {}).get('peso') == 'leve' and not any(pc and pc['cat'] > w['cat'] and L.inteiro(S, pc['item']) for e in perto for pc in e['partes'].values()): return False      # a arma leve fere pouco por golpe, e o fôlego a mais só se paga contra a armadura melhor que ela (medido: contra a igual, a adaga perdia de 2 a 6 pontos)
    return None


# ---------- o quadro da luta ----------
def quadro(S, f):
    """o que as novas põem na linha do lutador no quadro (também em quem não tem habilidade)"""
    out = []
    if f['estado'] != 'pe': return out
    if na_guarda(f): out.append(f"na Guarda Fechada (+{f.get('pele_f') or 0} na Defesa)")
    if f.get('abriu', -1) >= S['r']: out.append('guarda ABERTA: errou na de quem se fechou (é a Hora Certa)')
    if cego(f): out.append(f"golpeia pior no próximo turno ({_menos(f['areia'][0])})")
    return out


# ---------- o catálogo (habilidade.py ver) ----------
def que_e(k):
    h = H.ARTES[k]
    if h.get('gesto'): return 'gesto da arma: não ocupa vaga e ninguém o ensina; o número sobe com a sua mão na arma'
    if not h.get('arvore'): return 'técnica das mãos nuas: sem nó na árvore, quem a sabe ensina'
    return f"técnica do degrau {('I', 'II', 'III', 'IV')[h['degrau'] - 1]} do ramo {('I', 'II', 'III')[h['ramo']]} da árvore ({h['arvore']})"


def casas_diz(k, diz, d):
    """os números do gesto, casa a casa: a mão na arma"""
    out = []
    for c, v in H.ARTES[k]['g'].items():
        if c not in diz: continue
        v = v[:N.GESTO_TOPO + 1]; out.append(f"  {diz[c]}: " + (d(c, v[0]) if len(set(v)) == 1 else ' · '.join(f"{m}: {d(c, x)}" for m, x in zip(('mão 0 ou 1', '2', '3', '4 ou 5', '6 ou mais'), v))))
    return out


def catalogo():
    um = lambda k: f"{HB.Nome(k)} [{k}] ({H.HABILIDADES[k]['custo']})"
    return ['AS TÉCNICAS DOS OFÍCIOS E DAS TRADIÇÕES: ' + ' · '.join(um(k) for k, h in N.ARTES_NOVAS.items() if h.get('arvore') and h['degrau'] == 2),
            'AS DA ADAGA, DO ARCO, DA BESTA E DO ESCUDO: ' + ' · '.join(um(k) for k, h in N.ARTES_NOVAS.items() if h.get('arvore') and h['degrau'] == 3), 'AS DAS MÃOS NUAS: ' + ' · '.join(um(k) for k in N.MAOS_NUAS),
            'OS GESTOS (de quem tem a arma na mão; não ocupam vaga): ' + ' · '.join(f"{HB.Nome(k)} [{k}] ({' ou '.join(h['armas']) if h['armas'] else 'qualquer arma'})" for k, h in N.GESTOS.items())]


# ---------- A ENTRADA NO MUNDO: quem as sabe e as ensina ----------
def _grau(p, k, mao):
    """o grau que a mão explica (e o que o talento e a mão deixam): do Aprendiz para cima, que é o que se ensina"""
    import talento
    c = HB.caminho_hab(p, k); g = min(N.ENSINA_GRAU.get(mao, max(N.ENSINA_GRAU.values())), H.ORIGEM_TETO['mestre'], H.TETO_TALENTO.get(talento.grau(p, c), H.GM))
    while g > 0 and talento.mao_no(p, c) < H.MAO_DO_GRAU[g]: g -= 1
    return g


def _mao_que(p, k):
    """a mão que explica que esta pessoa saiba k: a do ofício ou da tradição; a da arma dela; nas de mãos nuas e na do escudo, a melhor mão de arma de quem vive da luta"""
    ma = p.get('maestria') or {}
    if not isinstance(ma, dict): return 0
    h = N.ARTES_NOVAS[k]; armas = h.get('armas')
    if k in N.MAOS_NUAS or h.get('escudo'): return max([v for x, v in ma.items() if x in N.ARMAS_DE_ESCUDO] + [0]) if p.get('papel') in HB.VIVE_DA_LUTA else 0
    if armas: return max([ma.get(x, 0) for x in armas] + [ma.get(x, 0) for x in N.ENSINA_VIZINHA.get(k, ())])
    return ma.get(h['arvore'], 0)


def quem_sabe(E):
    """{pessoa: [(técnica, grau)]}: função pura da semente e da gente de hoje. (1) O mestre de ofício ou de tradição (a mão em ENSINA_MAO ou mais) tem a do ramo dele. (2) Cada técnica tem no mundo ao menos
    ENSINAM pessoas que a ensinam: as de melhor mão, de lugares diferentes quando há. Ninguém esquece nada para sabê-la (só quem ainda tem vaga); o personagem não entra, nem o bicho; o rival de mão de mestre luta com a dele, e não conta entre os que ensinam"""
    import estado
    G = {k: p for k, p in E['gente'].items() if isinstance(p, dict) and p.get('estado') == 'vivo' and not p.get('jogador') and isinstance(p.get('maestria'), dict)}
    vaga = {k: HB.vagas_livres(p) for k, p in G.items()}; out = {}
    def poe(pid, k):
        g = _grau(G[pid], k, _mao_que(G[pid], k))
        if vaga[pid] < 1 or g < H.ENSINA_DESDE: return False
        out.setdefault(pid, []).append((k, g)); vaga[pid] -= 1; return True
    for k, h in N.ARTES_NOVAS.items():
        sabe = lambda p: k in (p.get('habilidades') or {}); r = estado.sorte_fixa(E, f'novas|{k}')
        cs = [(pid, _mao_que(p, k)) for pid, p in sorted(G.items()) if not sabe(p)]; cs = [(pid, m, r.random()) for pid, m in cs if m >= min(N.ENSINA_GRAU)]
        if h.get('arvore') and not h.get('armas') and not h.get('escudo'):
            for pid, m, _ in cs:
                if m >= N.ENSINA_MAO: poe(pid, k)
        ensina = [pid for pid, p in G.items() if not p.get('rival') and (sabe(p) and HB.grau_de(p['habilidades'][k]) >= H.ENSINA_DESDE or any(x[0] == k for x in out.get(pid, ())))]; onde = {G[x].get('lugar') for x in ensina}
        fila = sorted((x for x in cs if not G[x[0]].get('rival') and x[0] not in ensina), key=lambda x: (-x[1], len(out.get(x[0], ())), x[2]))
        for longe in (True, False):                         # primeiro, em lugar onde ninguém a ensina
            for pid, m, _ in fila:
                if len(ensina) >= N.ENSINAM: break
                if pid in ensina or longe and G[pid].get('lugar') in onde: continue
                if poe(pid, k): ensina.append(pid); onde.add(G[pid].get('lugar'))
    return out


def serve_a(E, pid, k):
    """a técnica nova serve a esta pessoa hoje? É o que a linha "Ensinam aqui" da MESA pergunta (habilidade.mestres): a dos ofícios e das tradições vale com qualquer arma, tenha ela a mão do ofício ou não; a Ombrada, a
    quem leva escudo; as das mãos nuas, a quem não leva arma. As de uma arma só são da regra de sempre"""
    h = N.ARTES_NOVAS.get(k); usa = {it.get('uso') for it in E['itens']['itens'].values() if isinstance(it, dict) and it.get('dono') == pid} if h else ()
    return bool(h) and ('escudo' in usa if h.get('escudo') else not {'arma', 'arma2'} & usa if k in N.MAOS_NUAS else not h.get('armas'))


def efeitos_entrada(E):
    """[(tipo, efeitos, texto, lugar)] da entrada (etapa310.FRENTES; o gera.mundo chama a mesma): o marco, e quem no mundo sabe e ensina as técnicas novas. Sem dado e sem prata. Recusa rodar duas vezes"""
    import sys
    if vale(E): sys.exit('as técnicas novas já entraram neste save: não roda duas vezes')
    q = quem_sabe(E); ef = [['pessoa', pid, 'habilidade', 'aprende', dict(chave=k, origem='mestre', grau=g)] for pid in sorted(q) for k, g in q[pid]]
    return [('entrada', [['mundo', 'oculto', MARCO, 'poe', E['relogio']['dia']]], 'as técnicas novas dos ofícios, das tradições e das armas, os gestos e a Hora Certa passam a valer', None)] + ([('entrada', ef, f'{len(q)} pessoas do mundo sabem e ensinam as técnicas novas', None)] if ef else [])
