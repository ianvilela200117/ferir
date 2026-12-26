#!/usr/bin/env python3
"""corpo.py — MOTOR 10: O CORPO. Fome, sono e cansaço (0 a 10), a ferida que dura, o PV que volta com a noite.

Este script não grava nada: ele só diz QUAIS EFEITOS um bloco de tempo tem no corpo. Quem aplica é o estado.py.
  a pena do corpo (a PIOR das três, não somam) entra em todo teste, no acerto e na Defesa;
  cada 3 pontos de cansaço tiram 1 do fôlego máximo;
  a ferida sara com dias de REPOUSO: não conta o dia de dois blocos pesados, nem o dia em que a pessoa lutou, nem o dia em que passou um bloco ou mais numa saída ao ermo;
  O DESCANSO EM CASA (`casa`): quem NÃO é o personagem cuida de si quando não está em cena. Passados 3 blocos ou mais do último bloco em cena, a fome, o sono e o cansaço voltam a zero;
  a cada 6 blocos inteiros, uma noite de cura e um dia de repouso nas feridas (e a Mana de quem lança volta pela regra da tradição: magia_mundo.casa). O personagem nunca descansa de graça.
  A MALDIÇÃO (etapa da magia) pesa no corpo: a pior pena das maldições que andam na pessoa soma com a pena do corpo (em todo teste e na luta); do passo 3 a noite
  não devolve PV; do passo 4 as feridas não saram (e a Mana não volta fora da luta: quem faz a volta da Mana confere passo_maldicao).
  O ENJOO da poção a mais (marca.enjoo) tira 2 de todo teste até o bloco que ele marca.

Uso (para olhar): python3 corpo.py ver [ID]      o corpo de alguém (sem ID: o do personagem)
"""
import sys
import tabelas_mundo as M


def _tarda(p, m):
    """(a etapa 310, a parte 10) quantos passos do medidor m a pessoa aguenta a mais antes de ele pesar (a Barriga Vazia, na fome); no topo do medidor pesa em todos"""
    if m != 'fome': return 0      # (variedade)
    import unica; return unica.mod(None, p, 'fome')      # (variedade) quem não tem classe também: uma passiva de fora dela


def limiar(p, m, l): return min(M.MED_MAX, l + _tarda(p, m))


def pena_corpo(p):
    """a pena do corpo de hoje (0 ou negativa): vale o pior dos três medidores"""
    pior = 0
    for m, faixas in M.PENAS.items():
        for lim, v in faixas:
            if p['corpo'][m] >= limiar(p, m, lim): pior = min(pior, v); break
    return pior


def passo_maldicao(p): return max([m.get('passo', 1) for m in p.get('maldicoes') or [] if isinstance(m, dict)] + [0])       # o passo mais alto das maldições que andam na pessoa (0: nenhuma)
def pena_maldicao(p): return min([M.MALDICAO_PENA.get(m.get('passo', 1), 0) for m in p.get('maldicoes') or [] if isinstance(m, dict)] + [0])       # das penas de maldição, vale a pior


def pena_enjoo(p, t):
    """o enjoo da poção a mais (marca.enjoo = {ate: bloco}): a pena dele enquanto o bloco de agora (t) não chegou ao fim; sem t, nada"""
    m = (p.get('marca') or {}).get('enjoo')
    return M.ENJOO_PENA if t is not None and isinstance(m, dict) and isinstance(m.get('ate'), int) and m['ate'] > t else 0


def pena(p, t=None):
    """a pena de todo teste hoje (0 ou negativa): a do corpo (o pior dos três medidores) mais a pior das maldições, e o enjoo da poção a mais
    (quem chama passa o bloco de agora, t = estado.agora(E), para o enjoo contar)"""
    return pena_corpo(p) + pena_maldicao(p) + pena_enjoo(p, t)


def folego_menos(p): return p['corpo']['cansaco'] // M.CANSACO_FOLEGO


def faixa(p, m):
    """em quantos limiares o medidor já passou (0, 1 ou 2): serve para saber quando a ação longa para"""
    return sum(1 for l in M.LIMIARES[m] if p['corpo'][m] >= limiar(p, m, l))


def faixas(p): return {m: faixa(p, m) for m in M.MEDIDORES}       # o retrato dos limiares, para comparar depois (cruzou)


def cruzou(p, antes):
    """o que o corpo cruzou para cima desde `antes` (o que faixas() devolveu): a frase que faz o ato longo parar, ou None"""
    nomes = dict(fome=['', 'está com fome', 'passa fome'], sono=['', 'está com sono', 'está caindo de sono'], cansaco=['', 'está no limite das forças'])       # frases que servem a qualquer pessoa: não dependem de gênero
    L = [nomes[m][faixa(p, m)] for m in M.MEDIDORES if faixa(p, m) > antes[m]]
    return f"{p['nome']} " + ' e '.join(L) if L else None


def diz(p):
    c = p['corpo']; pn = pena(p); fm = folego_menos(p)
    nomes = dict(fome=['sem fome', 'com fome', 'passando fome'], sono=['sem sono', 'com sono', 'caindo de sono'], cansaco=['com forças', 'no limite das forças'])
    partes = [f"{nomes[m][faixa(p, m)]} ({m.replace('cansaco', 'cansaço')} {c[m]})" for m in M.MEDIDORES]
    return ' · '.join(partes) + (f' · pena −{-pn} em todo teste' if pn else '') + (f' · fôlego máximo −{fm}' if fm else '')


def bloco(E, pid, esforco='nada', dorme=None):
    """os efeitos de UM bloco no corpo de alguém. esforco: pesado, leve, nada, descanso. dorme: None, 'cama' ou 'chao'.
    Chamar ANTES de o relógio andar (a fome sobe pelo relógio de agora)."""
    import estado
    p = E['gente'][pid]; ef = []; t = estado.agora(E); rr = _raro(p)
    import cozinha as _CZ
    if (t + 1) % (1 if rr == 'sangue_largo' else M.FOME_A_CADA) == 0 and not _CZ.vale(E, p, 'fome'): ef.append(['pessoa', pid, 'fome', 'soma', 1])      # (fase 3) o fardo do Sangue Largo: a fome sobe a cada bloco
    if estado.fora(E, pid) and p.get('marca', {}).get('ermo_dia') != E['relogio']['dia']: ef.append(['pessoa', pid, 'marca.ermo_dia', 'poe', E['relogio']['dia']])       # o dia em que passou um bloco numa saída ao ermo não é dia de repouso (virada)
    if dorme:
        q = M.SONO_CAMA if dorme == 'cama' else M.SONO_CHAO
        if rr == 'sono_lebre' and dorme == 'cama': q = -_TD().SONO_CAMA       # (fase 3) o fardo do Sono de Lebre: a cama tira 2 de sono por bloco, não 3
        sab = 0
        if dorme == 'chao' and estado.doze(E):              # (a etapa dos atributos) a Sabedoria na estrada: acampar e dormir no chão tiram 1 de cansaço a mais a cada 20 acima de 50
            import atributos, tabelas_atributos as TA
            sab = TA.sono(atributos.le(E, p, 'Sabedoria'))
        ef.append(['pessoa', pid, 'sono', 'soma', q]); ef.append(['pessoa', pid, 'cansaco', 'soma', M.CANSACO_CAMA if dorme == 'cama' else M.SONO_CHAO - sab])
        hoje = p.get('marca', {}); curou = hoje.get('curou', 0) if hoje.get('curou_dia') == E['relogio']['dia'] else 0
        if p['corpo']['fome'] < limiar(p, 'fome', M.LIMIARES['fome'][0]) and curou < M.CURA_DIA and p['pv'] < estado.pv_max(p) and passo_maldicao(p) < M.MALDICAO_SEM_NOITE:
            ef.append(['pessoa', pid, 'pv', 'soma', max(1, int(estado.pv_max(p) * M.CURA_BLOCO * (_CZ.vale(E, p, 'cura') or 1)))])
            ef.append(['pessoa', pid, 'marca.curou_dia', 'poe', E['relogio']['dia']]); ef.append(['pessoa', pid, 'marca.curou', 'poe', curou + 1])
    else:
        ef.append(['pessoa', pid, 'sono', 'soma', M.SONO_ACORDADO])
        if M.ESFORCO[esforco]: ef.append(['pessoa', pid, 'cansaco', 'soma', M.ESFORCO[esforco]])
        if esforco == 'pesado':
            hoje = p.get('marca', {}); n = hoje.get('pesados', 0) if hoje.get('pesados_dia') == E['relogio']['dia'] else 0
            ef.append(['pessoa', pid, 'marca.pesados_dia', 'poe', E['relogio']['dia']]); ef.append(['pessoa', pid, 'marca.pesados', 'poe', n + 1])
    if p.get('classe') or p.get('classe2') or _leva_unica(p): import unica_gente; ef += unica_gente.bloco(E, pid, esforco, dorme)      # (a etapa 310, a parte 10) as únicas
    if p.get('classe') or p.get('classe2') or (p.get('marca') or {}).get('em_curso'): import unica_oficio; ef += unica_oficio.bloco(E, pid, esforco, dorme, ef)      # (a parte 10) a marcha, a raiz que tira a fome, o manto
    return ef


def _leva_unica(p): return any(k.startswith('u_') for k in p.get('marca') or {})      # (a etapa 310, a parte 10) quem leva coisa de uma única de outro (o caldo, a vela, a tala)


def repousou(E, pid):
    """o dia que está acabando conta como REPOUSO para as feridas desta pessoa? Não conta o dia de dois blocos pesados, nem o dia em que ela lutou (marca.luta_dia),
    nem o dia em que passou um bloco ou mais numa saída ao ermo (marca.ermo_dia). Chamar ANTES de o relógio virar o dia."""
    m = E['gente'][pid].get('marca') or {}; dia = E['relogio']['dia']
    pesados = m.get('pesados', 0) if m.get('pesados_dia') == dia else 0
    return pesados < M.PESADOS_SEM_REPOUSO and m.get('luta_dia') != dia and m.get('ermo_dia') != dia


def _raro(p):
    """(a parte 2, fase 3) o dom raro da pessoa (os fardos do corpo: o Sangue Largo, o Sono de Lebre, o Osso Duro, o Fôlego de Mula), ou None"""
    k = p.get('dom_raro') if isinstance(p, dict) else None
    return k if isinstance(k, str) else None


def _TD():
    import tabelas_dons as TD
    return TD


def dias_ferida(p, f, vista=False):
    """os dias de repouso que esta ferida pede para sarar (7; a grave, 21); (fase 3) o fardo do Osso Duro: um dia a mais. `vista` (o conserto F): a conta da MESA, onde o Osso Duro
    escondido não entra (o dom escondido não se vê em número antes de se mostrar, 31.3); o sarar segue com o de verdade"""
    osso = _raro(p) == 'osso_duro' and (not vista or bool((p.get('marca') or {}).get('raro_visto')))
    d = M.FERIDA_DIAS[1 if f['grave'] else 0] + (1 if osso else 0)
    if p.get('classe') or p.get('classe2'): import unica_gente; d = unica_gente.dias_ferida(p, f, d)      # (a etapa 310, a parte 10) as únicas
    return d


def ferida_faz(f):
    """(o jogador de guerra) o que a ferida aberta tira na luta, com o número da tabela ('' se ela só conta para sarar): a MESA dizia a parte e os dias, e quem ia lutar com a perna presa só o sabia lá dentro"""
    import tabelas as T
    g = 1 if f['grave'] else 0
    return dict(braços=f"{T.FERIDAS['braços'][g]} no acerto".replace('-', '−'), tronco=f"−{T.FERIDAS['tronco'][g]} de fôlego ao começar a luta", pernas='na luta, não sai do lugar' if g else '').get(f['parte'], '')


def _repouso(p, pid, dias):
    """os efeitos de `dias` dias de repouso nas feridas de alguém: todas somam os dias, e a que chega ao prazo sara (7 dias; a grave, 21; com o Osso Duro, um a mais)"""
    ef = [['ferida', pid, 'repousa', dias]]
    for i in reversed(range(len(p['feridas']))):
        f = p['feridas'][i]
        if f['repouso'] + dias >= dias_ferida(p, f): ef.append(['ferida', pid, 'sara', i])
    return ef


def virada(E, pid):
    """os efeitos da virada do dia no corpo: a fome que come o PV, a ferida que sara com repouso"""
    import estado
    p = E['gente'][pid]; ef = []
    if p['corpo']['fome'] >= limiar(p, 'fome', M.LIMIARES['fome'][1]): ef.append(['pessoa', pid, 'pv', 'soma', -max(1, int(estado.pv_max(p) * M.FOME_PV))])
    if _raro(p) == 'folego_mula': ef.append(['pessoa', pid, 'fome', 'soma', 1])      # (fase 3) o fardo do Fôlego de Mula: a fome sobe 1 a mais por dia
    rp = 1 if p['feridas'] and repousou(E, pid) else 0
    if p['feridas'] and (p.get('classe') or p.get('classe2') or _leva_unica(p)): import unica_gente; rp = unica_gente.repousa(E, pid, rp)      # (a etapa 310, a parte 10) as únicas: o dia no ermo ou de trabalho que conta em parte
    if not rp and p['feridas'] and _leva_unica(p) and passo_maldicao(p) < M.MALDICAO_SEM_SARAR: ef += unica_gente.de_pe(E, pid)      # (a parte 10) a Segunda Pele: o dia de trabalho que conta para uma ferida
    if rp and passo_maldicao(p) < M.MALDICAO_SEM_SARAR: ef += _repouso(p, pid, rp)       # a maldição do passo 4 não deixa a ferida sarar
    return ef


def fora_de_cena(E, pid):
    """quantos blocos passaram desde O BLOCO EM QUE o corpo desta pessoa foi mexido pela última vez (o último bloco em que esteve em cena: o gravador o guarda em marca.cena,
    de quem não é o personagem). Quem volta do ermo no bloco da noite e é chamado às 8h passou 3 (dois blocos inteiros em casa). Quem nunca teve o corpo mexido, e a gente de um
    save de antes de a marca existir, conta como tendo descansado: tantos blocos quantos zeram o corpo, e nenhuma noite de cura que o motor não viu passar."""
    import estado
    visto = (E['gente'][pid].get('marca') or {}).get('cena'); t = estado.agora(E)
    return t - visto if isinstance(visto, int) and not isinstance(visto, bool) and 0 <= visto <= t else M.CASA_ZERA


def casa(E, pid):
    """O DESCANSO EM CASA: os efeitos do tempo que alguém que NÃO é o personagem passou fora de cena (quem aplica é o estado.em_cena, num evento só, quando a pessoa volta a agir).
    Conta-se do último bloco em que ela esteve em cena. 3 blocos ou mais: a fome, o sono e o cansaço voltam a zero (comeu e dormiu por conta própria). A cada 6 blocos inteiros (um dia): uma noite dormida de cura
    (a mesma do personagem: CURA_BLOCO × CURA_DIA do PV máximo) e um dia de repouso nas feridas; a Mana de quem lança, pelos módulos que têm o gancho "casa" (magia_mundo.casa).
    Menos de 3 blocos: nada muda (ela ainda carrega o que a última saída deixou)."""
    import estado
    p = E['gente'][pid]; passou = fora_de_cena(E, pid)
    if p.get('jogador') or p['estado'] != 'vivo' or passou < M.CASA_ZERA: return []
    ef = [['pessoa', pid, m, 'soma', -p['corpo'][m]] for m in M.MEDIDORES if p['corpo'][m] > 0]; noites = passou // M.CASA_NOITE; cura = []
    if noites and p['pv'] < estado.pv_max(p) and passo_maldicao(p) < M.MALDICAO_SEM_NOITE: cura.append(['pessoa', pid, 'pv', 'soma', noites * M.CURA_DIA * max(1, int(estado.pv_max(p) * M.CURA_BLOCO))])
    if noites and p['feridas'] and passo_maldicao(p) < M.MALDICAO_SEM_SARAR: cura += _repouso(p, pid, noites)
    if noites:
        for mod in estado.modulos('casa'): cura += mod.casa(E, pid, noites)       # a etapa da magia: a Mana que voltou nas noites em casa (magia_mundo.casa)
    visto = (p.get('marca') or {}).get('cena')
    if (cura or (noites and passo_maldicao(p) >= M.MALDICAO_SEM_NOITE)) and isinstance(visto, int): cura.append(['pessoa', pid, 'marca.cena', 'poe', visto + noites * M.CASA_NOITE])      # as noites que a maldição comeu também não voltam      # as noites contadas não se contam de novo; o que sobra do dia segue contando para a próxima
    return ef + cura


if __name__ == '__main__':
    import signal; hasattr(signal, 'SIGPIPE') and signal.signal(signal.SIGPIPE, signal.SIG_DFL)      # a saída cortada (`| head`) acaba o comando calada, sem erro de programa: tudo já foi gravado antes de falar
    a = sys.argv[1:]
    if a[:1] != ['ver'] or len(a) > 2: print(__doc__); sys.exit()
    import estado
    E = estado.carrega(); pid = a[1] if len(a) > 1 else estado.eu(E)
    p = E['gente'].get(pid) or sys.exit(estado.falta_pessoa(pid))
    if p['estado'] != 'vivo': print(f"{p['nome']} {estado.morte_diz(E, p)}."); sys.exit()        # do morto só se diz que morreu: não tem fome, nem sono, nem forças
    casa_ = estado.em_cena(E, pid); p = E['gente'][pid]      # quem não é o personagem aparece como VOLTA À CENA agora (o descanso em casa); este comando só olha: nada é gravado
    print(f"{p['nome']} · PV {p['pv']}/{estado.pv_max(p)} · {diz(p)}" + (' · descansou em casa desde a última vez em cena' if casa_ else ''))
    for f in p['feridas']: print(f"  ferida{' GRAVE' if f['grave'] else ''}: {f['parte']} (Dia {f['dia']}; {estado.num(f['repouso'])} de {dias_ferida(p, f, vista=True)} dias de repouso)")
