#!/usr/bin/env python3
"""nivel.py — MOTOR 10, A PARTE 2, FASE 3: O NÍVEL PELA EXPERIÊNCIA DOS FEITOS (a variante A, a resposta 3a; o contrato: DESENHO 7.2 a 7.4; o capítulo 31; os números no tabelas_dons.py).

A RÉGUA: todo feito tem um NÍVEL (a obra pela categoria que saiu; o inimigo vencido pelo nível dele, dobrado a cada categoria que o conjunto dele passa o seu; o grau novo; a missão;
  o feito do cânone; o lugar novo e a masmorra nova, 10 fixos). O dobro do seu nível ou mais dá 40; acima do seu, 20; de 2/3 do seu até o seu, 10; abaixo, nada.
  100 = 1 nível; no máximo 100 por evento e 100 por dia. A experiência entra NO EVENTO DO FEITO (a luta, a obra, o grau, a viagem, a missão, o plano do rival).
A SUBIDA: 1 ponto de atributo (com o Sangue Largo, 2, até +20 a mais na vida) e o quarto de PV de sempre (1.2; o PV atual sobe com o máximo, e 2 por ponto em Vigor). O ponto vai ao PAR do caminho do feito que fechou o nível;
  o jogador deixa uma ORDEM QUE VALE SEMPRE (`nivel.py par forja=Vigor fio=Força`) e a mesa só relata; sem ordem, vira pergunta na MESA (`nivel.py poe ATRIBUTO`).
  A METADE: nenhum atributo leva mais da metade dos pontos de subida (os dois primeiros são livres). O TETO: a subida não leva atributo acima de 100. O NPC põe pelo molde.
  A LEI DO VALOR NÃO VÊ A SUBIDA: a Afinidade que entra na forja e no couro é a de antes (os pontos de subida moram em marca.postos).
  (A parte 2, fase 4) O TRIBUTO DA SEGUNDA CLASSE: com a segunda classe acesa que escreve um atributo (tabelas_classes.ATRIBUTO_SEGUNDA: o Sanhudo, Força; o Marcador, Afinidade),
  metade dos pontos de subida ganhos desde que ela paga o tributo (o 2º, o 4º...) vai a ele: o ponto [ATRIBUTO] entra na fila do par e vai primeiro, sozinho (no jogador também,
  sem a ordem); o que a metade ou o teto 100 não deixam fica no par do caminho (marca.tributo_pontos conta os pontos).

Uso (o personagem, ou quem=ID):
  python3 nivel.py ver                          o nível, a experiência, os pontos por pôr e a ordem do par
  python3 nivel.py poe ATRIBUTO                 põe um ponto de subida (dentro do par do feito que fechou o nível, da metade e do teto)
  python3 nivel.py par CAMINHO=ATRIBUTO ...     a ordem que vale sempre (forja=Vigor fio=Força missao=Vigor): o ponto do caminho vai sozinho; `par limpa` tira a ordem
  python3 nivel.py canone PID pequeno|lugar|regiao|reino|lenda "o que fez"     SÓ O MESTRE: o feito do cânone (um evento "mestre", com a experiência)
"""
import sys
import tabelas as T
import tabelas_dons as TD
import tabelas_talento as TT

ATRS = T.ATRIBUTOS


# ---------- ler a pessoa ----------
def experiencia(p): v = p.get('experiencia'); return v if isinstance(v, int) and not isinstance(v, bool) else 0
def pontos(p): v = p.get('pontos'); return v if isinstance(v, int) and not isinstance(v, bool) else 0
def _m(p): return p.get('marca') if isinstance(p.get('marca'), dict) else {}
def postos(p): d = _m(p).get('postos'); return {k: v for k, v in d.items() if k in ATRS and isinstance(v, int)} if isinstance(d, dict) else {}
def pares(p): d = _m(p).get('par'); return [list(x) for x in d if isinstance(x, (list, tuple))] if isinstance(d, list) else []
def ordem_par(p): d = _m(p).get('ordem_par'); return dict(d) if isinstance(d, dict) else {}
def xp_hoje(E, p): d = _m(p).get('xp_dia'); return d[1] if isinstance(d, list) and len(d) == 2 and d[0] == E['relogio']['dia'] else 0
def raro(p): return p.get('dom_raro') if p.get('dom_raro') in TD.RAROS else None


def afinidade_lei(p):
    """(7.4; NV6) A Afinidade que a Lei do Valor vê na forja e no couro: a de agora, sem os pontos de subida (a de antes da regra e a dos eventos do Mestre)"""
    return p['atributos']['Afinidade'] - postos(p).get('Afinidade', 0)


def caminho_da_arma(familia):
    """o caminho do par de uma luta: a mão da arma usada (fio, haste, peso, tiro); sem arma, 'luta' (Força·Vigor); o cajado é maça (peso)"""
    if not familia or familia == 'punho': return 'luta'
    c = TT.caminho_de('maça' if familia == 'cajado' else familia)
    return c if c in TD.PARES else 'luta'


def par_de(caminho):
    """o par do caminho, ou None (a missão e o feito do cânone: qualquer atributo)"""
    return None if caminho in TD.QUALQUER else TD.PARES.get(caminho, TD.PARES['luta'])


def caminho_diz(c): return TD.CAMINHO_DIZ.get(c, c)


def molde_de(p):
    """o molde pelo qual o NPC põe os pontos: a mão que mais pesa nele (o tiro, o arqueiro; uma tradição, o de quem lança; arma, o guerreiro; senão, o comum)"""
    import tabelas_magia as TM
    ma = p.get('maestria') if isinstance(p.get('maestria'), dict) else {}
    trad = p.get('tradicao') or max(T.TRADICOES, key=lambda t: (ma.get(t, 0), t))
    armas = {f: v for f, v in ma.items() if f in T.FAMILIAS}
    if ma.get(trad, 0) and ma.get(trad, 0) >= max(armas.values() or [0]): return TM.MOLDES[dict(arcano='mago', fé='clérigo', verde='druida', pacto='bruxa')[trad]][1]
    if armas:
        f = max(armas, key=lambda k: (armas[k], k))
        return T.MOLDES['arqueiro' if TT.caminho_de(f) == 'tiro' else 'guerreiro'][1]
    return T.MOLDES['comum'][1]


# ---------- o nível de cada feito ----------
def nivel_obra(cat, p=None, primeira=False):
    """o nível da obra pela categoria que SAIU (a primeira de cada categoria, da Rara para cima, conta o dobro)"""
    v = TD.NIVEL_OBRA[max(0, min(len(TD.NIVEL_OBRA) - 1, cat))]
    return v * 2 if primeira and cat >= TD.PRIMEIRA_DESDE else v


def primeira_obra(p, cat):
    """é a primeira obra desta categoria (da Rara para cima) que a pessoa faz? (marca.primeiras guarda as que já fez desde a entrada da regra)"""
    return cat >= TD.PRIMEIRA_DESDE and cat not in (_m(p).get('primeiras') or [])


def conjunto(f):
    """o CONJUNTO de um lutador (o arquivo da luta): a maior categoria entre a arma e a armadura do tronco; no bicho, a do corpo"""
    if f.get('bicho'): return f.get('cat_corpo') or 0
    a = (f.get('arma') or {}).get('cat', 0) if isinstance(f.get('arma'), dict) else 0
    tr = (f.get('partes') or {}).get('tronco'); b = tr['cat'] if isinstance(tr, dict) else 0
    if f.get('feiticos') and f.get('foco_cat') is not None: a = max(a, f['foco_cat'])
    return max(a, b)


def nivel_vencido(e, f):
    """o nível do inimigo vencido para quem o feriu: o nível dele, dobrado a cada categoria que o conjunto dele passa o seu (pela metade a cada uma abaixo)"""
    return max(0.0, (e.get('nivel') or 1) * 2.0 ** (conjunto(e) - conjunto(f)))


def nivel_missao(cat): return TD.NIVEL_MISSAO * 2 ** max(0, cat or 0)


# ---------- a experiência que entra no evento do feito ----------
def _ja(ef, pid, campo):
    """o que os efeitos já no evento somam neste campo da pessoa"""
    return sum(x[4] for x in ef if isinstance(x, list) and len(x) == 5 and x[:3] == ['pessoa', pid, campo] and x[3] == 'soma' and isinstance(x[4], int))


def ganho(E, pid, niveis=(), fixo=0, ja=()):
    """a experiência que estes feitos dão agora (a régua, cada um; os fixos fora dela), dentro do teto do evento e do dia"""
    p = E['gente'][pid]; nv = p['nivel']
    g = sum(TD.xp(x, nv) for x in niveis) + fixo
    ja_ev = _ja(list(ja), pid, 'experiencia'); dia = xp_hoje(E, p) + max(0, ja_ev)
    return max(0, min(g, TD.XP_EVENTO - max(0, ja_ev), TD.XP_DIA - dia))


def feito(E, pid, niveis=(), caminho='luta', porque='', fixo=0, ja=()):
    """OS EFEITOS DA EXPERIÊNCIA de um feito (ou de vários do mesmo evento) para esta pessoa: a experiência, o teto do dia, e, se fecha 100, o NÍVEL que sobe com os pontos
    (1, ou 2 com o Sangue Largo até +20), o par do caminho, e o ponto posto sozinho (pela ordem do jogador; o NPC, pelo molde). O dom raro que desperta pelo nível (o Sangue Largo:
    cinco níveis fechados, do 40 em diante, por feitos de nível pelo menos o dobro do seu) vem junto. Devolve [] se não há experiência, se a pessoa morreu, ou se ela tem a Jura do Nome Calado e o feito é de fama
    (não: o nome calado não tira a experiência)."""
    p = E['gente'].get(pid)
    if not isinstance(p, dict) or p.get('estado') != 'vivo' or not isinstance(p.get('nivel'), int): return []
    niveis = [x for x in niveis if x]; g = ganho(E, pid, niveis, fixo, ja)
    if g <= 0: return []
    dia = E['relogio']['dia']; ja = list(ja); ef = []
    exp0 = experiencia(p) + _ja(ja, pid, 'experiencia') - 100 * max(0, _ja(ja, pid, 'nivel'))
    if p['nivel'] + max(0, _ja(ja, pid, 'nivel')) >= TD.TETO_NIVEL:      # (o conserto da fase 3) no teto do nível, a experiência para em 99 (o que passaria não vira nível: o evento não cai)
        g = min(g, TD.XP_NIVEL - 1 - exp0)
        if g <= 0: return []
    ef += [['pessoa', pid, 'experiencia', 'soma', g], ['pessoa', pid, 'marca.xp_dia', 'poe', [dia, xp_hoje(E, p) + max(0, _ja(ja, pid, 'experiencia')) + g]]]
    if exp0 + g < TD.XP_NIVEL or p['nivel'] >= TD.TETO_NIVEL: return ef
    ef += sobe(E, pid, caminho, max(niveis) if niveis else 0, ja=ja + ef)
    return ef


def grau_novo(E, pid, caminho, grau, ja=()):
    """O GRAU NOVO DE MAESTRIA (em qualquer dos 17 caminhos; vai no evento da subida): a experiência do grau (Iniciante 10 · Treinado 25 · Mestre 50 · Lendário 150), o vício do caminho
    no Treinado (se há vaga), a conta da Fome de Crescer desperta; e o mestre que o ensinou (o laço "mestre", vivo, com a mão nesse grau) ganha a experiência do grau do aprendiz"""
    import dons, talento
    p = E['gente'].get(pid)
    if not isinstance(p, dict) or p.get('estado') != 'vivo': return []
    c = TT.caminho_de(caminho); cam = c if c in TD.PARES else 'luta'; nv = TD.NIVEL_GRAU.get(grau, 0); ja = list(ja)
    if talento.mao_no(p, c) >= grau: return []              # (o conserto da fase 3) o CAMINHO já tinha este grau (por outra família): não é grau novo (nem a experiência, nem a Fome)
    ef = feito(E, pid, [nv], cam, f"o grau novo em {caminho}", ja=ja)
    ef += dons.vicio_novo(E, pid, caminho, grau, ja=ja + ef)
    ef += dons.desperta(E, pid, 'graus', 1, ja=ja + ef)
    if dons.fome_ativa(p) == c and not dons.visto(p) and talento.grau(p, c) < 2 and c not in ('forja', 'couro'):      # a Fome de Crescer se mostra no grau que firmou antes do tempo
        ef.append(['pessoa', pid, 'marca.raro_visto', 'poe', E['relogio']['dia']])
    for x, t in sorted((p.get('lacos') or {}).items()):
        q = E['gente'].get(x)
        if t == 'mestre' and isinstance(q, dict) and q.get('estado') == 'vivo' and talento.mao_no(q, c) >= grau:
            ef += feito(E, x, [nv], cam, f"o aprendiz {p['nome']} firmou {caminho}", ja=ja + ef)
    return ef


def sobe(E, pid, caminho, maior_feito=0, ja=()):
    """O NÍVEL SOBE (no mesmo evento do feito que fechou os 100): +1 nível, os pontos (1; com o Sangue Largo, 2, até +20 a mais), o par do caminho; o ponto posto sozinho pela ordem
    do jogador (ou pelo molde, no NPC); o Sangue Largo que se mostra na primeira subida; a conta do Sangue Largo desperto (cinco níveis fechados por feito do dobro, do 40 em diante)"""
    import dons
    p = E['gente'][pid]; dia = E['relogio']['dia']; mk = _m(p); nv_antes = p['nivel'] + max(0, _ja(list(ja), pid, 'nivel'))
    ef = [['pessoa', pid, 'nivel', 'soma', 1]] + _pv(pid, T.pv_max(0, nv_antes + 1) - T.pv_max(0, nv_antes))      # (a conferência do Dia 59) o quarto de PV a cada 4 níveis: o PV atual sobe junto
    sl = raro(p) == 'sangue_largo'; n_sl = mk.get('raro_n', 0) if sl and isinstance(mk.get('raro_n'), int) else 0
    k = TD.PONTOS_NIVEL + (1 if sl and n_sl < TD.SANGUE_TETO else 0)
    if sl and k > TD.PONTOS_NIVEL:
        ef.append(['pessoa', pid, 'marca.raro_n', 'poe', n_sl + 1])
        if not mk.get('raro_visto'): ef.append(['pessoa', pid, 'marca.raro_visto', 'poe', dia])
    par = par_de(caminho); at0, po0, _, pr0 = _sim(p, list(ja), pid)
    a2, nt, conta2 = tributo(p, k, at0, po0, pr0)          # (a parte 2, fase 4) o tributo da segunda classe: metade dos pontos vai ao atributo escrito nela
    ef += [['pessoa', pid, 'pontos', 'soma', k], ['pessoa', pid, 'marca.par', 'poe', pr0 + [[a2]] * nt + [list(par) if par else ['*']] * (k - nt)]]
    if a2: ef.append(['pessoa', pid, 'marca.tributo_pontos', 'poe', conta2])
    d_sl = TD.RAROS['sangue_largo']['desperta']                # (o conserto da fase 3) o Sangue Largo desperto: N níveis fechados, do nível `desde` em diante, por feito do dobro
    if not raro(p) and nv_antes >= d_sl.get('desde', 0) and maior_feito >= 2 * nv_antes: ef += dons.desperta(E, pid, 'nivel_dobro', 1, ja=list(ja) + ef)
    ef += _poe_sozinho(E, pid, caminho, k, ja=list(ja) + ef)
    return ef


def tributo_atributo(p):
    """(a parte 2, fase 4) O TRIBUTO DA SEGUNDA CLASSE, o item 4 (DESENHO 8.3; D5 2.5): o atributo escrito na segunda classe acesa (tabelas_classes.ATRIBUTO_SEGUNDA: a Força
    do Sanhudo, a Afinidade do Marcador), ou None (sem a segunda classe, com ela apagada, ou com a classe que a tabela ainda não escreve: aí nada muda)"""
    import tabelas_classes as TC
    c2 = p.get('classe2')
    if not isinstance(c2, dict) or not c2.get('chave') or c2.get('apagada'): return None
    a = TC.ATRIBUTO_SEGUNDA.get(c2['chave'])
    return a if a in ATRS else None


def tributo(p, k, at, po, pr):
    """o tributo nesta subida de k pontos: (o atributo, quantos dos k pontos vão a ele, a conta nova de marca.tributo_pontos), ou (None, 0, None). A conta conta os pontos
    ganhos desde que a segunda classe paga o tributo; a metade deles (o 2º, o 4º...; com o Sangue Largo, um de cada subida) vai ao atributo, se ele os leva (o teto 100 e a metade,
    contando os do tributo que ainda esperam). O que não cabe fica no par do caminho (o ponto não se perde) e a mesa diz por quê"""
    a2 = tributo_atributo(p)
    if not a2: return None, 0, None
    n0 = _m(p).get('tributo_pontos'); n0 = n0 if isinstance(n0, int) and not isinstance(n0, bool) and n0 >= 0 else 0
    quer = (n0 + k) // 2 - n0 // 2; ja = sum(1 for y in pr if y == [a2]); n = 0
    while n < quer and at.get(a2, 0) + ja + n + 1 <= TD.TETO_ATRIBUTO and TD.metade_ok(po, a2, ja + n + 1): n += 1
    return a2, n, n0 + k


def _e_tributo(y): return len(y) == 1 and y != ['*']          # o ponto por pôr do tributo: [ATRIBUTO] (o do par tem dois; o de qualquer atributo, ['*'])


def _pv(pid, n): return [['pessoa', pid, 'pv', 'soma', n]] if n > 0 else []
def _pv_do(pid, a):
    """(a conferência do Dia 59) o PV que o ponto de subida em Vigor dá: o PV atual sobe o mesmo tanto que o máximo (2 por ponto), no mesmo evento, como no Sangue Largo do talento"""
    return _pv(pid, T.pv_max(1, 0) - T.pv_max(0, 0)) if a == 'Vigor' else []


def _sim(p, ja, pid):
    """a pessoa como fica depois dos efeitos já no evento (só o que a conta do ponto usa: os atributos, os postos, os pontos, os pares)"""
    at = dict(p['atributos']); po = postos(p); pt = pontos(p); pr = pares(p)
    for x in ja:
        if not (isinstance(x, list) and len(x) == 5 and x[:2] == ['pessoa', pid]): continue
        if x[2] == 'pontos' and x[3] == 'soma': pt += x[4]
        elif x[2] == 'marca.par' and x[3] == 'poe': pr = [list(y) for y in x[4]]
        elif x[2] == 'marca.postos' and x[3] == 'poe': po = dict(x[4])
        elif x[2].startswith('atributos.') and x[3] == 'soma':
            a = x[2].split('.', 1)[1]; at[a] = at.get(a, 0) + x[4]; po[a] = po.get(a, 0) + x[4]
            dois = raro(p) == 'couro_bigorna' and a in ('Força', 'Agilidade'); pt -= 2 * x[4] if dois else x[4]
            for _ in range(x[4]):
                i = next((j for j, y in enumerate(pr) if y == [a]), None)      # (fase 4) o do tributo primeiro, como o gravador
                if i is None: i = next((j for j, y in enumerate(pr) if a in y or y == ['*']), None)
                if i is not None: pr.pop(i)
                if dois and pr: pr.pop(0)                   # (o conserto da fase 3) o ponto do Couro de Bigorna que custa dois gasta também o par do outro ponto (como o gravador)
    return at, po, pt, pr


def custo(p, a, dobra=True):
    """o custo do ponto de subida em `a`: 1; no Couro de Bigorna, Força e Agilidade custam 2 (`dobra=False`: a conta sem o fardo, para ver se ele muda o que acontece)"""
    return 2 if dobra and raro(p) == 'couro_bigorna' and a in ('Força', 'Agilidade') else 1


def cabe(p, at, po, pt, pr, a, dobra=True):
    """o ponto de subida em `a` cabe agora? (o par do primeiro ponto por pôr que o aceita, a metade, o teto 100, os pontos; no Couro de Bigorna, Força e Agilidade custam 2)"""
    if pt < custo(p, a, dobra): return False
    if pr and not any(a in y or y == ['*'] for y in pr): return False
    return at.get(a, 0) + 1 <= TD.TETO_ATRIBUTO and TD.metade_ok(po, a)


def _escolhe(p, at, po, pt, pr, caminho, dobra=True):
    """o atributo em que o ponto vai sozinho: a ordem do jogador para este caminho (se cabe); no NPC, pelo molde (o do par com mais peso que cabe). None: vira pergunta na MESA.
    (Fase 4) O ponto do tributo da segunda classe vai primeiro e sozinho, no jogador também: é tributo, não escolha"""
    so = next((y[0] for y in pr if _e_tributo(y) and cabe(p, at, po, pt, [y], y[0], dobra)), None)
    if so: return so
    resto = [y for y in pr if not _e_tributo(y)]
    if pr and not resto: return None
    par = resto[0] if resto else None
    cands = [a for a in (ATRS if not par or par == ['*'] else par) if cabe(p, at, po, pt, resto, a, dobra)]
    if not cands: return None
    if p.get('jogador'):
        o = ordem_par(p).get(caminho)
        return o if o in cands else None
    w = molde_de(p)
    return max(cands, key=lambda a: (w.get(a, 0), a))


def _poe_sozinho(E, pid, caminho, k, ja=()):
    """os pontos que vão sozinhos: os do NPC (pelo molde) e os do jogador com a ordem do caminho; o resto fica por pôr (a MESA pergunta). (O conserto E) o Couro de Bigorna
    escondido se mostra neste evento se o custo dobrado muda o que acontece com um ponto: a ordem (ou o molde) que pedia Força ou Agilidade e não foi, o ponto que custou dois,
    o ponto que fica preso"""
    p = E['gente'][pid]; ef = []; pesa = False
    for _ in range(k):
        at, po, pt, pr = _sim(p, list(ja) + ef, pid)
        a = _escolhe(p, at, po, pt, pr, caminho)
        pesa = pesa or a != _escolhe(p, at, po, pt, pr, caminho, dobra=False) or (a is not None and custo(p, a) > 1)
        if a is None: break
        ef += [['pessoa', pid, f'atributos.{a}', 'soma', 1]] + _pv_do(pid, a)
    if pesa or _preso(p, *_sim(p, list(ja) + ef, pid)): ef += _mostra(E, pid, list(ja) + ef)
    return ef


def pendentes(p):
    """os pontos por pôr e os pares deles: [(par ou None)]"""
    return [None if y == ['*'] else tuple(y) for y in pares(p)][:pontos(p)]


PRESO = 'espera o próximo nível (o Couro de Bigorna: Força e Agilidade custam dois)'
PRESO_CALADO = 'espera o próximo nível'      # (o conserto E) com o Couro ainda escondido (um save velho), sem o nome do dom nem o custo dobrado


def preso(p):
    """(a conferência do Dia 59) O PONTO QUE O COURO DE BIGORNA PRENDE: há ponto por pôr, nenhum atributo cabe agora, e Força ou Agilidade (que custam dois) caberiam com mais um
    ponto. Ele espera o próximo nível (que traz o ponto que falta) e não vira pergunta na MESA"""
    return _preso(p, *_sim(p, [], None))


def _preso(p, at, po, pt, pr):
    """o preso sobre a pessoa como fica depois dos efeitos (o _sim)"""
    if raro(p) != 'couro_bigorna' or pt <= 0: return False
    return not any(cabe(p, at, po, pt, pr, a) for a in ATRS) and any(cabe(p, at, po, 2, pr, a) for a in ('Força', 'Agilidade'))


def _calado(p, pid, ef=()):
    """(o conserto E) o Couro de Bigorna ainda escondido: sem a marca no estado nem nos efeitos já juntados no evento"""
    return raro(p) == 'couro_bigorna' and not _m(p).get('raro_visto') and not any(isinstance(x, list) and x[:3] == ['pessoa', pid, 'marca.raro_visto'] for x in ef)


def _mostra(E, pid, ef=()):
    """(o conserto E) O COURO DE BIGORNA SE MOSTRA QUANDO O FARDO PESA: a marca, uma vez só, no evento em que o custo dobrado muda o que acontece com um ponto de subida"""
    return [['pessoa', pid, 'marca.raro_visto', 'poe', E['relogio']['dia']]] if _calado(E['gente'][pid], pid, ef) else []


def couro_diz(p):
    """(o conserto E) a frase que mostra o Couro de Bigorna, no molde das outras (dons.volta: "há alguma coisa em NOME"), com o fardo que o mostrou"""
    d = TD.RAROS['couro_bigorna']; return f"há alguma coisa em {p['nome']}: {d['nome']} ({d['faz']}; o fardo: {d['fardo']})"


def _preso_diz(q): return PRESO if _m(q).get('raro_visto') else PRESO_CALADO
def _ainda(q): return '' if not pontos(q) else f" Ainda: {_diz_pendentes(q)} {_preso_diz(q)}." if preso(q) else f" Ainda por pôr: {pontos(q)} ({_diz_pendentes(q)})."


# ---------- os atos ----------
def _F(t): return t[:1].upper() + t[1:]


def poe(E, pid, atributo):
    """o jogador põe um ponto de subida (um evento "nivel"): dentro do par do feito que fechou o nível, da metade e do teto; recusa com a frase, antes de gravar. (O conserto E)
    Com o Couro de Bigorna escondido, o ponto em Força ou Agilidade que só não cabe pelo custo dobrado não recusa calado (o _nao_aceita: o evento só com a marca); o ponto que
    custa dois, ou o que deixa outro preso, mostra o dom no evento do ponto"""
    import estado
    p = E['gente'][pid]
    a = next((x for x in ATRS if x.lower() == str(atributo).lower()), None) or sys.exit(f'atributo desconhecido: "{atributo}" (os seis: {", ".join(ATRS)})')
    if pontos(p) <= 0: sys.exit(f"{p['nome']} não tem ponto de subida por pôr (nível {p['nivel']}, {experiencia(p)} de {TD.XP_NIVEL})")
    at, po, pt, pr = _sim(p, [], pid)
    if not cabe(p, at, po, pt, pr, a):
        if _calado(p, pid) and cabe(p, at, po, pt, pr, a, dobra=False): return _nao_aceita(E, pid, a, pt)
        par = pr[0] if pr else None
        if pr and not any(a in y or y == ['*'] for y in pr) and any(_e_tributo(y) for y in pr):      # (fase 4) o ponto do tributo da segunda classe na fila
            sys.exit(f"o ponto por pôr vai a {' ou '.join(dict.fromkeys(x for y in pr for x in y))} (o par do feito que fechou o nível, ou o tributo da segunda classe): {a} não entra")
        if par and par != ['*'] and a not in par: sys.exit(f"o ponto deste nível é do par {' ou '.join(par)} (o caminho do feito que fechou o nível): {a} não entra")
        if at.get(a, 0) + 1 > TD.TETO_ATRIBUTO: sys.exit(f"{a} já está em {at[a]}: a subida não leva atributo acima de {TD.TETO_ATRIBUTO} (o ponto vai ao outro do par)")
        if raro(p) == 'couro_bigorna' and a in ('Força', 'Agilidade') and pt < 2 and not _calado(p, pid): sys.exit(f"o Couro de Bigorna: o ponto em {a} custa dois pontos ({p['nome']} tem {pt})")
        sys.exit(f"a metade: {a} já leva {po.get(a, 0)} dos {sum(po.values())} pontos de subida postos; nenhum atributo leva mais da metade (os dois primeiros são livres)")
    ef = [['pessoa', pid, f'atributos.{a}', 'soma', 1]] + _pv_do(pid, a)
    mostra = _mostra(E, pid, ef) if custo(p, a) > 1 or _preso(p, *_sim(p, ef, pid)) else []      # (o conserto E) o ponto que custou dois, ou o que deixa outro preso
    estado.aplica(E, 'nivel', ef + mostra, onde=estado.onde(E, pid), quem=[pid], texto=f"{p['nome']} põe um ponto de subida em {a}")
    q = E['gente'][pid]
    return f"{p['nome']} põe o ponto em {a}: {q['atributos'][a]}." + _ainda(q) + (f" {_F(couro_diz(q))}." if mostra else '')


def _nao_aceita(E, pid, a, pt):
    """(o conserto E) o `poe` em Força ou Agilidade sem os dois pontos, com o Couro de Bigorna escondido: não recusa calado. O evento "nivel" grava só a marca (nenhum ponto
    muda), e o dom se mostra; daí, a recusa é a de sempre"""
    import estado
    p = E['gente'][pid]; d = TD.RAROS['couro_bigorna']
    estado.aplica(E, 'nivel', _mostra(E, pid), onde=estado.onde(E, pid), quem=[pid], texto=f"o corpo de {p['nome']} não aceita o ponto em {a}: {d['nome']} se mostra")
    return (f"o corpo de {p['nome']} não aceita: é {d['nome']} ({d['faz']}). Força e Agilidade custam dois pontos de subida; {p['nome']} tem {pt}. "
            + ('O ponto espera o próximo nível.' if preso(E['gente'][pid]) else 'O ponto fica por pôr.'))


def par(E, pid, ordens):
    """a ORDEM QUE VALE SEMPRE (7.3): {CAMINHO: ATRIBUTO}; o atributo tem de ser do par do caminho (a missão e o cânone: qualquer um). Os pontos por pôr que ela cobre vão na hora."""
    import estado
    p = E['gente'][pid]; o = ordem_par(p)
    if ordens == ['limpa']: novo = {}
    else:
        novo = dict(o)
        for x in ordens:
            c, _, a = x.partition('=')
            c = c.strip().lower(); a = next((y for y in ATRS if y.lower() == a.strip().lower()), None)
            c = {'comercio': 'comércio', 'caca': 'caça', 'fe': 'fé', 'missão': 'missao', 'cânone': 'canone'}.get(c, c)
            if c not in TD.PARES and c not in TD.QUALQUER: sys.exit(f'caminho desconhecido: "{c}" (os que há: {", ".join(list(TD.PARES) + list(TD.QUALQUER))})')
            if not a: sys.exit(f'atributo desconhecido em "{x}" (os seis: {", ".join(ATRS)})')
            pr = par_de(c)
            if pr and a not in pr: sys.exit(f"o par {de_caminho(c)} é {' ou '.join(pr)}: {a} não entra")
            novo[c] = a
    if novo == o: return 'a ordem já era essa: nada mudou.'
    ef = [['pessoa', pid, 'marca.ordem_par', 'poe', novo or None]]
    ef += _poe_sozinho_todos(E, pid, novo, ef)
    estado.aplica(E, 'nivel', ef, onde=estado.onde(E, pid), quem=[pid], texto=f"{p['nome']} deixa a ordem do par: " + (', '.join(f"{c}={a}" for c, a in novo.items()) or 'nenhuma'))
    q = E['gente'][pid]; postos_ = [x[2].split('.', 1)[1] for x in ef if x[2].startswith('atributos.')]; mostrou = any(x[:3] == ['pessoa', pid, 'marca.raro_visto'] for x in ef)
    return (f"A ordem que vale sempre: {', '.join(f'{caminho_diz(c)} → {a}' for c, a in novo.items()) or 'nenhuma (a MESA pergunta cada ponto)'}."
            + (f" Pela ordem, foram agora: {', '.join(postos_)}." if postos_ else '') + _ainda(q) + (f" {_F(couro_diz(q))}." if mostrou else ''))


def de_caminho(c): return f"da {caminho_diz(c)}" if c in TD.CAMINHO_DIZ else f"de {c}"


def _poe_sozinho_todos(E, pid, ordem, ja):
    """com a ordem nova, os pontos por pôr que ela cobre (o par do ponto tem o atributo da ordem de algum caminho dele). (O conserto E) o Couro de Bigorna escondido se mostra
    se o custo dobrado muda o que acontece com um ponto (a ordem que pedia Força ou Agilidade e não foi, o ponto que custou dois, o ponto que fica preso), como no _poe_sozinho"""
    p = E['gente'][pid]; ef = []; pesa = False
    for _ in range(pontos(p)):
        at, po, pt, pr = _sim(p, list(ja) + ef, pid)
        if pt <= 0 or not pr: break
        a = next((y[0] for y in pr if _e_tributo(y) and cabe(p, at, po, pt, [y], y[0])), None)      # (fase 4) o do tributo vai primeiro, sozinho
        if a is None:
            par_ = next((y for y in pr if not _e_tributo(y)), None)
            if par_ is None: break
            quer = [a for c, a in ordem.items() if (par_ == ['*'] and c in TD.QUALQUER) or (par_ != ['*'] and par_de(c) and tuple(par_) == tuple(par_de(c)))]
            a = next((x for x in quer if cabe(p, at, po, pt, [par_], x)), None)
            pesa = pesa or a != next((x for x in quer if cabe(p, at, po, pt, [par_], x, dobra=False)), None) or (a is not None and custo(p, a) > 1)
        if a is None: break
        ef += [['pessoa', pid, f'atributos.{a}', 'soma', 1]] + _pv_do(pid, a)
    if pesa or _preso(p, *_sim(p, list(ja) + ef, pid)): ef += _mostra(E, pid, list(ja) + ef)
    return ef


def canone(E, pid, tamanho, como):
    """SÓ O MESTRE: o feito do cânone (pequeno 10, do lugar 25, da região 50, do reino 100, de lenda 200), num evento "mestre", com a experiência (o ponto: qualquer atributo)"""
    import estado
    p = E['gente'].get(pid) or sys.exit(f'não há a pessoa "{pid}"')
    if tamanho not in TD.CANONE: sys.exit(f'o tamanho do feito é um de: {", ".join(TD.CANONE)}')
    if not como.strip(): sys.exit('diga o que a pessoa fez, entre aspas')
    ef = feito(E, pid, [TD.CANONE[tamanho]], 'canone', como)
    if not ef: return f"o feito ({TD.CANONE_DIZ[tamanho]}, nível {TD.CANONE[tamanho]}) não dá experiência a {p['nome']} agora (nível {p['nivel']}: abaixo de 2/3, ou o teto do dia)."
    t = frase(E, pid, ef)                                   # (o conserto) a experiência, a subida e o dom que acordou nela
    estado.aplica(E, 'mestre', ef, onde=estado.onde(E, pid), quem=[pid], texto=f"o feito do cânone ({TD.CANONE_DIZ[tamanho]}): {p['nome']} {como}")
    return f"O feito do cânone ({TD.CANONE_DIZ[tamanho]}, nível {TD.CANONE[tamanho]}): " + t


# ---------- a mesa ----------
def _diz_pendentes(p):
    pd = pendentes(p)
    if not pd: return ''
    grupos = {}
    for x in pd: grupos[x] = grupos.get(x, 0) + 1
    return '; '.join(f"{n} {'ponto' if n == 1 else 'pontos'} " + ((f"em {x[0]} (o tributo da segunda classe)" if len(x) == 1 else f"em {' ou '.join(x)}") if x else 'em qualquer atributo')
                     for x, n in grupos.items())


def diz_subida(E, pid, ef):
    """a frase da experiência e da subida que estes efeitos trazem (a saída do ato; a do NPC vai ao SÓ O MESTRE). Chame ANTES do evento: a conta sai dos efeitos sobre o estado de
    agora (a experiência que fica, o nível novo, os pontos por pôr)"""
    p = E['gente'][pid]; mk = _m(p)
    soma = lambda campo: sum(x[4] for x in ef if isinstance(x, list) and len(x) == 5 and x[:3] == ['pessoa', pid, campo] and x[3] == 'soma' and isinstance(x[4], int))
    poe = lambda campo, padrao: next((x[4] for x in reversed(ef) if isinstance(x, list) and len(x) == 5 and x[:3] == ['pessoa', pid, campo] and x[3] == 'poe'), padrao)
    g = soma('experiencia'); subiu = soma('nivel'); exp = experiencia(p) + g - TD.XP_NIVEL * max(0, subiu); nv = p['nivel'] + subiu
    pos = [x[2].split('.', 1)[1] for x in ef if isinstance(x, list) and x[:2] == ['pessoa', pid] and str(x[2]).startswith('atributos.') and x[3] == 'soma']
    at, po, pt, pr = _sim(p, ef, pid); q = dict(p, atributos=at, pontos=pt, marca=dict(mk, par=pr, postos=po))      # (a conferência do Dia 59) os pontos que sobram, pelo _sim (como o gravador): o ponto que a ordem já pôs não fica por pôr
    couro = raro(p) == 'couro_bigorna' and not mk.get('raro_visto') and poe('marca.raro_visto', None) is not None      # (o conserto E) o Couro escondido que o fardo mostra neste evento
    t = f"+{g} de experiência ({exp} de {TD.XP_NIVEL})" if g else ''
    if subiu:
        t += f"; ★ SUBIU AO NÍVEL {nv}"
        a2 = tributo_atributo(p) if poe('marca.tributo_pontos', None) is not None else None      # (fase 4) o tributo da segunda classe nesta subida
        nt = (sum(1 for y in (poe('marca.par', None) or []) if y == [a2]) - sum(1 for y in pares(p) if y == [a2])) if a2 else 0
        n_tr = min(max(0, nt), pos.count(a2)) if a2 else 0; resto = list(pos)
        for _ in range(n_tr): resto.remove(a2)
        partes = ([f"{', '.join([a2] * n_tr)}: o tributo da segunda classe"] if n_tr else []) + ([', '.join(resto) + (', pela sua ordem' if p.get('jogador') else '')] if resto else [])
        if partes: t += f" (o ponto foi para {'; '.join(partes)})"
        if a2:
            n0 = mk.get('tributo_pontos') if isinstance(mk.get('tributo_pontos'), int) and not isinstance(mk.get('tributo_pontos'), bool) else 0
            falta = poe('marca.tributo_pontos', 0) // 2 - n0 // 2 - max(0, nt)
            if falta > 0: t += f"; o tributo da segunda classe não coube em {a2} (a metade ou o teto 100): {'o ponto fica' if falta == 1 else 'os pontos ficam'} no par"
        if pontos(q): t += f"; {_diz_pendentes(q)} {PRESO if mk.get('raro_visto') or couro else PRESO_CALADO}" if preso(q) else f"; por pôr: {_diz_pendentes(q)} (`nivel.py poe ATRIBUTO`)"      # (a conferência do Dia 59) o ponto que o Couro prende não vira pergunta
        if couro: t += '; ' + couro_diz(p)
        if raro(p) == 'sangue_largo' and poe('marca.raro_n', None) is not None and not mk.get('raro_visto'):      # (a conferência do Dia 59) a subida que o mostra (o do talento vem com raro_n já contado)
            t += '; o corpo cresce mais que o dos outros: o Sangue Largo (2 pontos por nível, até +20)'
    return t


def frase(E, pid, ef):
    """(o conserto da fase 3, REGRAS 31.12) A FRASE DO ATO: a experiência e a subida (diz_subida) e o dom que acordou (dons.acordou) que estes efeitos trazem, para a saída de todo
    caminho que dá experiência. Chame ANTES do evento. '' se não há nada a dizer"""
    import dons
    g = any(isinstance(x, list) and len(x) == 5 and x[:3] == ['pessoa', pid, 'experiencia'] for x in ef)
    return '; '.join(x for x in ((diz_subida(E, pid, ef) if g else ''), dons.acordou(E, pid, ef)) if x)


def frase_de(E, pid, p0, ef):
    """(a conferência do Dia 59) A FRASE DE VÁRIOS EVENTOS SEGUIDOS da mesma pessoa (os graus de uma vez, um evento cada): a experiência de todos numa frase só, contada da
    pessoa de antes do primeiro (p0, o registro de antes: o aplica não o muda, troca-o) com os efeitos de todos, na ordem. '' se não há nada a dizer"""
    return frase(dict(E, gente={**E['gente'], pid: p0}), pid, ef)


def linha(E, pid):
    """A LINHA DO NÍVEL (a MESA, em "Você"): o nível, a experiência, os pontos por pôr com o par, a ordem que vale sempre"""
    p = E['gente'][pid]; o = ordem_par(p)
    t = f"NÍVEL {p['nivel']} · {experiencia(p)} de {TD.XP_NIVEL} de experiência (hoje {xp_hoje(E, p)} de {TD.XP_DIA})"
    if pontos(p): t += f" · {_diz_pendentes(p)} {_preso_diz(p)}" if preso(p) else f" · PONTOS POR PÔR: {pontos(p)} ({_diz_pendentes(p)}: `nivel.py poe ATRIBUTO`)"      # (a conferência do Dia 59) o ponto que o Couro prende não vira pergunta (o conserto E: com o dom escondido, sem o nome)
    po = postos(p)
    sl_n = _m(p).get('raro_n') if isinstance(_m(p).get('raro_n'), int) and not isinstance(_m(p).get('raro_n'), bool) else 0
    if po and not (raro(p) == 'sangue_largo' and not _m(p).get('raro_visto') and sl_n > 0):      # (a conferência do Dia 59) os pontos do Sangue Largo escondido (o do talento) não vão à mesa como "subida posta"; (o conserto F) só quando há pontos de nascença (o raro_n do escondido): o dom posto pelo Mestre sem eles não apaga a subida de verdade
        t += ' · subida posta: ' + ', '.join(f"{a} +{n}" for a, n in po.items() if n)
    t += ' · ordem do par: ' + (', '.join(f"{caminho_diz(c)} → {a}" for c, a in o.items()) if o else 'nenhuma (`nivel.py par forja=Vigor`; sem ordem, a MESA pergunta cada ponto)')
    return t


def voce(E):
    import estado
    pid = estado.eu(E)
    if not pid or E['gente'][pid].get('estado') != 'vivo': return []
    return [linha(E, pid)]


if __name__ == '__main__':
    import signal; hasattr(signal, 'SIGPIPE') and signal.signal(signal.SIGPIPE, signal.SIG_DFL)
    a = sys.argv[1:]
    if not a: print(__doc__); sys.exit()
    import estado, ato
    op = dict(x.split('=', 1) for x in a if x.startswith('quem=')); pos = [x for x in a if not x.startswith('quem=')]
    E = estado.carrega(); pid = op.get('quem') or estado.eu(E)
    if pid not in E['gente']: sys.exit(f'não há a pessoa "{pid}"')
    if pos[0] == 'ver': print(linha(E, pid)); sys.exit()
    if pos[0] == 'poe' and len(pos) == 2: out = poe(E, pid, pos[1])
    elif pos[0] == 'par' and len(pos) >= 2: out = par(E, pid, pos[1:])
    elif pos[0] == 'canone' and len(pos) == 4: out = canone(E, pos[1], pos[2], pos[3])
    else: print(__doc__); sys.exit()
    estado.grava(E); print(out); print(ato.ultima_linha(E, pid))
