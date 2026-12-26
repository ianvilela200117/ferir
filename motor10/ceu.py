#!/usr/bin/env python3
"""ceu.py — MOTOR 10, O CÉU DO DIA (a equipe do Dia 310, frente CÉU). Os números moram no tabelas_ceu.py.

O motor já sabia lutar na chuva, no vento, na neblina, na lama e no calor (tabelas.TEMPO), e a magia já sabia o que a água faz ao raio, ao gelo e ao fogo (tabelas_feiticos.COMBINA);
mas ninguém dizia QUANDO chove: só se o Mestre escrevesse o tempo à mão. O céu escolhe. Ele não cria conta nenhuma: diz qual dos tempos vale agora, a céu aberto, dos dois lados.

  DE ONDE SAI   da semente, da terra (as da capital e as de cada cidade), do dia, do bloco e da estação: é função pura (nada se guarda, nada se rola). O mesmo mundo tem sempre o mesmo céu,
                e por isso a PROMESSA nunca mente: "chuva, para à tarde e deixa lama" é o que vai acontecer. Esperar é escolha.
  ONDE VALE     num lugar só, o ato.luta_nova, a céu aberto: a praça, a estrada, o ermo. Debaixo de teto não há céu: a masmorra, a gruta, e a luta com `"teto": true` no cenário (a taverna, a casa).
                O tempo que o Mestre escreve à mão no cenário manda no do céu.
  O FREIO       a neblina cobre só as duas primeiras rodadas, e nela a flecha ainda acha quem está a até 6 casas (na do feitiço, a 3); a lama, quando a luta não começa longe, só pega da segunda em diante.
                (A medida está no tabelas_ceu.py.)
  O CÉU DE CADA TRADIÇÃO   chuva: o verde · neblina: o pacto · vento: o arcano · calor, e a alvorada de céu limpo: a fé. Na luta, cada feitiço dela custa 1 de Mana a menos (nunca abaixo de 1).
                O raio corre na água: a chuva não lhe tira a mira.
  A MESA        a primeira linha diz o céu e a promessa; a segunda, só se muda alguma coisa para ELE (quem atira, quem mira feitiço, quem veste metal no calor, quem anda no ermo).

Uso:
  python3 ceu.py              o céu daqui, o que ele muda para o personagem, e (só o Mestre) os próximos seis blocos, nas três terras
  python3 ceu.py LUGAR        o céu de outro lugar, agora
  python3 ceu.py entrada      põe o céu (e o improviso) num save em que a etapa do Dia 310 já entrou sem ele. No save novo não precisa: o etapa310.py entrada e o gera.py já o chamam
Sem o marco no mundo (os bancos, a vila de teste), o céu fica calado, e a luta sai igual, golpe por golpe.
"""
import sys
import tabelas as T
import tabelas_mundo as M
import tabelas_ceu as K
import estado
import ganchos as G      # (variedade)

MARCO = 'entrada/ceu'


def vale(E): return ((E.get('mundo') or {}).get('oculto') or {}).get(MARCO) is not None


def efeitos_entrada(E):
    """[(tipo, efeitos, texto, lugar)] da entrada desta frente: só o marco (o céu e o improviso não põem nada no mundo: nem prata, nem matéria, nem gente). Recusa rodar duas vezes."""
    if vale(E): sys.exit('o céu do dia já entrou neste save: não roda duas vezes')
    return [('entrada', [['mundo', 'oculto', MARCO, 'poe', E['relogio']['dia']]], 'o céu do dia e a magia de improviso passam a valer', None)]


def entrada(E):
    """a entrada sozinha, num save que já existe: o marco, o estado conferido e a prata do mundo igual"""
    import mercado; antes = mercado.prata_do_mundo(E)
    for tipo, ef, txt, lid in efeitos_entrada(E): estado.aplica(E, tipo, ef, onde=lid, texto=txt)
    P = estado.valida(E)
    if P: sys.exit('A ENTRADA NÃO FOI GRAVADA, o estado ficou torto:\n  ' + '\n  '.join(P[:8]))
    if mercado.prata_do_mundo(E) != antes: sys.exit('A ENTRADA NÃO FOI GRAVADA: a prata do mundo mudou')
    return f"o céu do dia e a magia de improviso entraram (Dia {E['relogio']['dia']}); a prata do mundo é a mesma ({antes})."


# ---------- onde ----------
def aberto(E, lid):
    """há céu em cima deste lugar? (a masmorra, a sala e a gruta não têm)"""
    l = E['lugares'].get(lid)
    return isinstance(l, dict) and l.get('tipo') not in ('sala', 'masmorra') and l.get('habitat') != 'caverna'


def _xy(E, lid):
    l = E['lugares'].get(lid) or {}
    return (l['x'], l['y']) if isinstance(l.get('x'), (int, float)) and isinstance(l.get('y'), (int, float)) else None


def terras(E): return sorted(k for k, l in E['lugares'].items() if isinstance(l, dict) and l.get('tipo') in ('capital', 'cidade') and _xy(E, k)) or ['']


def terra(E, lid, pid=None, t=None):
    """a terra de um lugar: a da capital ou da cidade mais perto. A estrada é da terra da ponta mais perto de quem anda (a primeira metade, a de onde saiu; depois, a de para onde vai). No encontro, o bloco `t`
    em que o bando (ou o bicho) apareceu é o que se andava: a terra é a de onde esse bloco começou, a mesma que a MESA dizia antes de andar (no acampamento ninguém andou: viagem.acampa).
    O ermo tem o céu do povoado de onde se vai a ele: o que a MESA disse a quem saiu para caçar é o que ele acha lá"""
    l = E['lugares'].get(lid) or {}
    if l.get('tipo') == 'estrada':
        v = estado.viagem(E, pid) if pid in E['gente'] else None; pt = l.get('ponta') or [None]
        f = v.get('feitos', 0) - (1 if t is not None and t < estado.agora(E) and v.get('fase') in ('encontro', 'luta') and not (v.get('encontro') or {}).get('parado') else 0) if v else 0
        lid = (v['sai'] if 2 * f < v.get('longe', 1) else v['para']) if v and v.get('estrada') == lid else pt[0]
    elif l.get('tipo') == 'ermo':
        povo = [k for k in l.get('vizinhos') or [] if (E['lugares'].get(k) or {}).get('tipo') in M.POVOADOS and _xy(E, k)]; casa = (E['gente'].get(pid) or {}).get('lugar')
        lid = casa if casa in povo else povo[0] if povo else lid
    a = _xy(E, lid) or next((q for q in (_xy(E, k) for k in l.get('vizinhos') or []) if q), None); ts = terras(E)
    return ts[0] if a is None else min(ts, key=lambda k: ((_xy(E, k) or a)[0] - a[0]) ** 2 + ((_xy(E, k) or a)[1] - a[1]) ** 2)


# ---------- o plano do dia (função pura) ----------
def _dia(E, z, dia):
    """(o tempo do dia nesta terra, o primeiro bloco dele, o último): ('limpo', 0, 5) no dia sem nada. Sai da semente, da terra, do dia e da estação"""
    if dia < 1: return ('limpo', 0, 5)
    r = estado.sorte_fixa(E, f'ceu|{z}|{dia}'); P = dict(K.DIAS[M.ESTACOES[((dia - 1) % M.ANO) // M.ESTACAO]]); nm = ((E['lugares'].get(z) or {}).get('nome') or '').lower()
    for pal, (q, x) in K.NOME_PUXA.items():
        if pal in nm: P[q] *= x
    q = r.choices(list(P), weights=list(P.values()))[0]
    if q == 'limpo': return ('limpo', 0, 5)
    comeca, dura = K.JANELA[q]; n = r.choice(dura); b = r.choice([x for x in comeca if x + n <= M.BLOCOS_DIA])
    return (q, b, b + n - 1)


def _em(E, z, t):
    """o céu da terra `z` no bloco `t` (blocos desde o começo do mundo, como o estado.agora)"""
    def cru(t):
        q, a, b = _dia(E, z, t // M.BLOCOS_DIA + 1); return q if q != 'limpo' and a <= t % M.BLOCOS_DIA <= b else 'limpo'
    q = cru(t)
    q = 'lama' if q == 'limpo' and any(cru(t - k) == 'chuva' for k in range(1, K.LAMA + 1)) else q      # (variedade)
    return G.passa('ceu.tempo', q, E, z, t)      # (variedade)


def nome(E, lid, t=None, pid=None):
    """o céu de um lugar agora (ou no bloco `t`): 'limpo', 'chuva', 'vento', 'neblina', 'lama', 'calor'; '' se a regra não vale neste mundo ou se ali não há céu"""
    return _em(E, terra(E, lid, pid, t), estado.agora(E) if t is None else t) if vale(E) and aberto(E, lid) else ''


def muda(E, lid, t=None, pid=None):
    """(daqui a quantos blocos o céu muda, para o quê), ou None se não muda em um dia"""
    t = estado.agora(E) if t is None else t; z = terra(E, lid, pid, t); q = _em(E, z, t)
    return next(((k, x) for k in range(1, K.OLHA + 1) for x in [_em(E, z, t + k)] if x != q), None)


def _promessa(q, m, t):
    """a promessa do céu, em palavras: ", para à tarde e deixa lama"; '' se não muda"""
    if not m: return '' if q == 'limpo' else ', sem mudar até amanhã'
    k, x = m; quando = ('amanhã ' if k >= K.AMANHA and t % M.BLOCOS_DIA + k >= M.BLOCOS_DIA else '') + K.QUANDO[(t + k) % M.BLOCOS_DIA]      # (a equipe, feitiços) o "amanhã" de quem lê à tarde "para à tarde"
    return f", {K.PARA[q]} {quando}" if x == 'limpo' else f", para {quando} e deixa lama" if x == 'lama' else f", {K.VEM[x]} {quando}"


def _seguindo(E, pid, lid, q):
    """a promessa de quem SEGUE na estrada entre duas terras, se não é a de quem para ali: "; seguindo viagem, para à tarde". '' fora da estrada, ou onde o caminho todo é da mesma terra"""
    v = estado.viagem(E, pid)
    if not v or v.get('estrada') != lid or not v.get('longe'): return ''
    t = estado.agora(E); f = v.get('feitos', 0); r = v['longe'] - f; ts = [terra(E, v['sai'] if 2 * (f + k) < v['longe'] else v['para']) for k in range(1, r + 1)]
    vai = [_em(E, z, t + k) for k, z in enumerate(ts, 1)]; fica = [nome(E, lid, t + k, pid) for k in range(1, r + 1)]
    if vai == fica: return ''
    m = next(((k, x) for k, x in enumerate(vai, 1) if x != q), None)
    return '; seguindo viagem' + (_promessa(q, m, t) if m else ', é este até chegar')


def curto(E, pid=None, t=None):
    """ " · céu: chuva, para à tarde e deixa lama": para o fim de uma linha ('' onde não há céu, ou onde a regra não vale). Com um bicho (ou um bando) à frente, diz também o céu em que ele
    apareceu, se não é o de agora: é nele que a luta vai ser"""
    pid = pid or estado.eu(E)
    if not vale(E) or not pid or pid not in E['gente'] or E['gente'][pid].get('estado') != 'vivo': return ''
    lid = estado.onde(E, pid); q = nome(E, lid, t, pid)
    if not q: return ''
    x = f" · céu: {K.DIZ[q]}{_promessa(q, muda(E, lid, t, pid), estado.agora(E) if t is None else t)}"
    if t is not None: return x
    e = _da_luta(E, pid)[0] if _bloco(E, pid) != estado.agora(E) and not estado.luta_aberta(E) else q; return x + _seguindo(E, pid, lid, q) + (f"; na luta deste encontro: {K.DIZ[e]}" if e != q else '')


# ---------- o que ele muda para quem ----------
def tradicao(q, bloco):
    """a tradição de quem este céu é a favor, ou None"""
    return K.TRADICAO.get(q) or ('fé' if q == 'limpo' and bloco == K.FE_ALVORADA else None)


def _s(n): return '−' + str(abs(n))


def para_ele(E, pid, q, bloco, fora=None, trad=''):
    """[as frases] do que este céu muda, na luta, para esta pessoa: só o que muda, com os números do tabelas.TEMPO e da COMBINAÇÃO. [] para quem não sente nada. `trad`: a tradição a favor, se
    não é a deste céu (o improviso muda o tempo da luta, e não a tradição do dia)"""
    import tabelas_magia as TM, tabelas_feiticos as TF, tabelas_habilidades as H, magia_mundo as MM
    p = E['gente'][pid]; W = estado.pecas(E, pid); tp = T.TEMPO.get(q) or {}; L = []; fs = [f for f in p.get('feiticos') or [] if f not in T.TRUQUES and not MM.poder(E, p, MM.trad_de(p, f))]
    fam = lambda it: T.FAMILIAS.get((it or {}).get('familia')) or {}
    atira = any(fam(W[k]).get('distancia') for k in ('arma', 'arma2')); mira = [f for f in fs if (TM.FEITICOS.get(f) or {}).get('tipo') in ('dano', 'area', 'chuva')]
    el = {TM.FEITICOS[f].get('elem') for f in mira}; livres = [f for f in mira if K.NAO_PERDE_MIRA.get(TM.FEITICOS[f].get('elem')) != q and not TM.FEITICOS[f].get('limpa')]      # (o que tem a mira `limpa` não sente o tempo)
    olho = 1 if q in ('chuva', 'vento') and 'olho_vento' in (p.get('vicios') or []) else 0      # o olho que mede o vento (a conta é do luta.py): 1 a menos, só no tiro
    voa = [] if atira else [H.ARTES[k]['nome'] for k in p.get('habilidades') or {} if k in H.ARTES and H.ARTES[k].get('voa') and H.ARTES[k]['contra'] != 'firmeza']      # a Arte que voa da lâmina, da lança e do martelo também se mira (habilidade._arte_lance)
    if tp.get('tiro') and (atira or livres or voa):
        cheio = (['no feitiço mirado'] if livres else []) + (['na Arte que voa (' + ', '.join(voa) + ')'] if voa else []); junto = atira and not olho      # os que levam o número inteiro; o do tiro é o mesmo, sem o olho que mede o vento
        quem = ' e '.join(([f"{_s(tp['tiro'] + olho)} no tiro"] if atira else []) + [('' if i or junto else f"{_s(tp['tiro'])} ") + x for i, x in enumerate(cheio)])
        cedo = f" nas {K.FREIO[q]['ate']} primeiras rodadas" if (K.FREIO.get(q) or {}).get('ate') else ''
        L.append(quem + cedo + (f", e nelas a flecha não acha ninguém a mais de {(K.FREIO.get(q) or {}).get('casas') or tp['sem_tiro_longe']} casas" if tp.get('sem_tiro_longe') and atira else ''))
    if q == 'chuva':
        for e in ('raio', 'gelo', 'fogo'):
            c = TF.COMBINA.get(('molhado', e))
            if e in el and c: L.append(c['diz'].split(': ', 1)[-1] + (', e a chuva não lhe tira a mira' if K.NAO_PERDE_MIRA.get(e) == q else ''))
    if tp.get('passo') and (atira or mira or fora): L.append(f"quem anda leva {tp['passo']} casa por ação, não {T.PASSO}" + (' (bom para quem atira de longe)' if atira or mira else ''))
    if tp.get('folego_armadura') and any((it or {}).get('material') not in (None, 'couro') for it in W['veste']): L.append(f"a sua armadura de metal cansa {tp['folego_armadura']} a mais por rodada")
    tr = tradicao(q, bloco) if trad == '' else trad
    if tr and any(MM.trad_de(p, f) == tr and T.FEITICOS[f]['mana'] > 1 for f in fs): L.append(f"{dict(verde='o verde', pacto='o pacto', arcano='o arcano', fé='a fé')[tr]} corre cheio".replace('a fé corre cheio', 'a fé corre cheia') + f": cada feitiço seu custa {K.MANA_MENOS} de Mana a menos")
    return L


def _ruim(L): return bool(L) and (L[0].startswith('−') or 'cansa' in L[0])      # o céu é contra ele? (o que é contra vem na frente, no para_ele)


def espera(E, pid):
    """(quantos blocos esperar para lutar melhor do que agora, o que se espera): o primeiro bloco, até um dia à frente, que menos pesa contra ele; None se nenhum é melhor. O escuro pesa mais do
    que qualquer céu (−8 no tiro, −4 no golpe: tabelas.TEMPO): a chuva que para quando a noite cai não é espera, é troca para pior"""
    lid = estado.onde(E, pid); t = estado.agora(E); noite = lambda x: x % M.BLOCOS_DIA in M.ESCUROS
    w = [(2 * noite(t + k) + _ruim(para_ele(E, pid, nome(E, lid, t + k, pid), (t + k) % M.BLOCOS_DIA)), k) for k in range(K.OLHA + 1)]; pesa, k = min(w)
    return (k, 'clarear' if pesa == 1 else 'passar e clarear' if pesa == 0 and any(noite(t + x) for x in range(k)) else 'passar') if pesa < w[0][0] else None


def _da_luta(E, pid):
    """(o céu, se é no escuro, a tradição a favor, o improviso que mudou isso ou None) da luta que ele abrir agora a céu aberto: a mesma conta do `na_luta`, com o bloco dela e com o improviso
    grande que está de pé nele ou em quem anda com ele"""
    t = _bloco(E, pid); b = t % M.BLOCOS_DIA; q = nome(E, estado.onde(E, pid), t, pid); escuro = b in M.ESCUROS; tr = tradicao(q, b); m = __import__('improviso').na_proxima(E, pid) if q else None
    if m == 'luz': return q, False, tr, m if escuro else None
    return (m, escuro, tr, m) if m and m != q else (q, escuro, tr, None)


def linha(E, pid=None):
    """a linha do que o céu muda para ele na luta: o de agora, com o comando de esperar se é contra ele e se há bloco melhor; com um bicho (ou um bando) à frente, o do encontro, que é o da luta;
    com um improviso de pé que muda a próxima luta, o dele. '' se não muda nada, e com uma luta aberta, que já tem o tempo dela no quadro"""
    pid = pid or estado.eu(E); t = _bloco(E, pid); ag = estado.agora(E); q, escuro, tr, imp = _da_luta(E, pid); fora = estado.fora(E, pid)
    L = para_ele(E, pid, q, t % M.BLOCOS_DIA, fora=fora, trad=tr) if q and not estado.luta_aberta(E) else []
    if not L: return ''
    x = espera(E, pid) if _ruim(L) and not fora and not imp else None
    return ('Na próxima luta, com o que ele improvisou' if imp and imp != 'luz' else 'Na luta a céu aberto, agora' if t == ag else 'Na luta deste encontro') + (' (além do escuro)' if escuro else '') + ': ' + '; '.join(L) + '.' + (f" Esperar {x[1]}: `ato.py esperar {x[0]}`." if x else '')


def no_alto(E):
    """(turno.mesa) o que o céu põe na PRIMEIRA linha da MESA: o céu e a promessa; e, embaixo dela, só o que ele muda para o personagem. '' sem o marco ou sem céu"""
    pid = estado.eu(E); c = curto(E, pid)
    if not c: return ''
    x = linha(E, pid); return c + (f'\n{x}' if x else '')


def no_encontro(E, pid):
    """(caca._le_encontro, viagem.le) o céu do bloco em que o bicho (ou o bando) apareceu: é nele que a luta vai ser, como o escuro. '' se não há encontro, ou se era e é limpo"""
    t = _bloco(E, pid); ag = estado.agora(E); lid = estado.onde(E, pid); q, _, tr, imp = _da_luta(E, pid); imp = imp if imp != 'luz' else None
    if t == ag or not q: return ''
    L = para_ele(E, pid, q, t % M.BLOCOS_DIA, fora=True, trad=tr)
    return f" O céu da luta{', do improviso' if imp else ''}: {K.DIZ[q]}" + (f" ({'; '.join(L)})" if L else '') + '.' if L or imp or q != 'limpo' or nome(E, lid, ag, pid) != 'limpo' else ''


def so_mestre(E):
    """uma linha, e só quando o céu muda a luta e há casa por perto: o teto que o cenário precisa dizer"""
    pid = estado.eu(E)
    if not pid or E['gente'][pid].get('estado') != 'vivo' or not vale(E): return []
    lid = estado.onde(E, pid); q = nome(E, lid, pid=pid)
    return [f"céu ({K.DIZ[q]}): vale em toda luta ao ar livre daqui; a luta debaixo de teto (taverna, casa, templo) leva `\"teto\": true` no cenário"] if q not in ('', 'limpo') and (E['lugares'].get(lid) or {}).get('tipo') in M.POVOADOS else []


# ---------- NA LUTA ----------
def _longe(C):
    i = C.get('inicio', 'perto'); return (T.INICIO.get(i, 0) if isinstance(i, str) else i) >= K.LONGE


def _bloco(E, pid):
    """o bloco em que a luta é: o de agora; na caçada e na estrada, o bloco em que o bicho (ou o bando) apareceu, que o relógio já passou (e segue sendo o dela até ela acabar): a mesma
    conta do escuro delas"""
    s = ((E['gente'][pid].get('marca') or {}).get('caca') or estado.viagem(E, pid)) if pid else None
    return estado.agora(E) - (1 if isinstance(s, dict) and s.get('fase') in ('encontro', 'luta') else 0)


def na_luta(E, C, tempo):
    """(ato.luta_nova) o céu desta luta: põe em `tempo` o que ele traz (o escuro já está lá) e devolve o registro que a luta guarda em S['ceu'] (None só sem o marco).
    Debaixo de teto (a masmorra, a gruta, `"teto": true` no cenário) não há céu. O tempo escrito à mão no cenário manda no do céu, e vale a luta inteira."""
    if not vale(E): return None
    ids = [x['id'] for x in C['A'] + C['B'] if isinstance(x, dict) and x.get('id') in E['gente']]; pid = ids[0] if ids else estado.eu(E)
    lid = estado.onde(E, pid) if pid else C.get('ermo') if C.get('ermo') in E['lugares'] else None; t = _bloco(E, pid)
    b = t % M.BLOCOS_DIA; dito = next((x for x in tempo if x in K.ESTADOS), None)
    if 'limpo' in tempo: tempo.remove('limpo')              # o céu limpo dito à mão vale; e não é um dos tempos da luta (tabelas.TEMPO)
    if isinstance(C.get('masmorra'), str) or C.get('teto') or not aberto(E, lid): c = dict(q='', trad=None)
    else: c = dict(q=dito, trad=tradicao(dito, b)) if dito else registro(nome(E, lid, t, pid) or 'limpo', b, _longe(C), tempo)
    return __import__('improviso').na_luta(E, ids, tempo, c, b, _longe(C))      # o improviso grande que muda a próxima luta: um estado por vez, no lugar do céu


def registro(q, bloco, longe, tempo):
    """o que a luta guarda deste céu (S['ceu']), com o freio dele, e o estado posto em `tempo` se ele já vale na primeira rodada: `q` o céu, `trad` a tradição a favor de quem ele é,
    `ate` a última rodada em que cobre (a neblina), `casas` até onde nela se atira, `de` a rodada em que começa a pesar (a lama de perto)"""
    c = dict(q=q, trad=tradicao(q, bloco)); fr = K.FREIO.get(q) or {}
    if fr.get('ate'): c['ate'] = fr['ate']
    if fr.get('casas'): c['casas'] = fr['casas']
    if fr.get('de_perto') and not longe: c['de'] = fr['de_perto']
    if q != 'limpo' and not c.get('de'): tempo.append(q)
    return c


def abre(S, c):
    """(ato.luta_nova) a luta aberta guarda o céu dela: o prazo da neblina e da lama, e quem tem a tradição do céu (o magia.custo lê). O quadro de abertura diz o que ele faz"""
    if not c: return
    S['ceu'] = c; import magia; tr = c.get('trad'); diz = []      # o que o outro lado sabe não vai à mesa: a Mana a menos só se diz se é de alguém do lado do jogador
    for f in S['L']:
        if tr and any(magia.trad_de(f, k) == tr and T.FEITICOS[k]['mana'] > 1 for k in f.get('feiticos') or [] if k in T.FEITICOS): f['ceu_mana'] = tr
    if c.get('ate'): diz.append(f"a {c['q']} cobre só as {c['ate']} primeiras rodadas" + (f" (e nelas a flecha não acha ninguém a mais de {c['casas']} casas)" if c.get('casas') else ''))
    if c.get('de'): diz.append(f"o chão vira lama da {c['de']}ª rodada em diante")
    if any(f.get('ceu_mana') for f in S['L'] if f['lado'] == 'A'): diz.append(f"os feitiços {dict(verde='do verde', pacto='do pacto', arcano='do arcano', fé='da fé')[tr]} custam {K.MANA_MENOS} de Mana a menos")
    if diz: S['avisos'].append('o céu: ' + '; '.join(diz))
    if c.get('fez'): S['avisos'].append(c['fez'])


def no_ensaio(E, S, pid, longe=False):
    """(quem diz uma chance medida em lutas de ensaio: o duelo, a volta do desafeto) põe numa luta que acabou de nascer (luta.nova) o céu com que a de verdade abriria agora, onde a pessoa está: a chance
    dita é a da luta que vem. É a mesma conta da linha da MESA, e nada se gasta: o improviso grande de pé entra na medida e segue de pé. Devolve a própria luta"""
    if not vale(E): return S
    q, escuro, tr, _ = _da_luta(E, pid)
    if not escuro and 'escuro' in S['tempo'] and _bloco(E, pid) % M.BLOCOS_DIA in M.ESCUROS: S['tempo'].remove('escuro')      # a luz, de improviso
    if q: abre(S, dict(registro(q, _bloco(E, pid) % M.BLOCOS_DIA, longe, S['tempo']), trad=tr))
    return S


def casas(S):
    """(luta.alvos, luta._no_sopro) até quantas casas a flecha acha alguém na neblina do céu, que é mais rala do que a do feitiço. 0 (vale o número do tabelas.TEMPO) se um feitiço de névoa está
    de pé, ou se foi o Mestre quem escreveu a neblina no cenário"""
    c = S['ceu']; return 0 if any(v.get('poe') == c.get('q') for v in (S.get('campo') or {}).values()) else c.get('casas', 0)


def fecha_rodada(S):
    """(luta._fecha_rodada) o freio: a neblina abre no fim da rodada dela, e o chão pisado vira lama. A névoa que um feitiço sustenta fica por conta dele"""
    c = S['ceu']; q = c['q']; import luta as L
    if c.get('de') == S['r'] + 1:
        for v in (S.get('campo') or {}).values():           # a lama que um feitiço pôs antes: quando ele acabar, a do céu fica
            if v.get('poe') == q: v['pos'] = False
        if q not in S['tempo']: S['tempo'].append(q); L.diz(S, f"  o chão pisado vira {q}: daqui em diante cada ação de andar leva {T.TEMPO[q]['passo']} casa")
    if c.get('ate') == S['r'] and q in S['tempo']: tira(S, 'a neblina abre')


def tira(S, txt):
    """a neblina do céu sai da luta (o prazo dela, ou o vento da rajada). Se um feitiço de névoa está de pé, ela segue por conta dele"""
    import luta as L
    c = S.get('ceu') or {}; q = c.get('q'); c.pop('ate', None)
    v = next((v for v in (S.get('campo') or {}).values() if v.get('poe') == q), None)
    if v: v['pos'] = True; return
    if q in S['tempo']: S['tempo'].remove(q)
    L.diz(S, f'  {txt}')
    for f in S['L']:
        if f['estado'] == 'pe' and (L.arma_de(S, f)['distancia'] or f.get('feiticos')): L._para(S, f, f'{txt}: já se acerta de longe', so_controlado=True)


def rajada(S):
    """(magia.empurra) o feitiço de vento leva também a neblina do céu"""
    if (S.get('ceu') or {}).get('q') == 'neblina' and 'neblina' in S['tempo']: tira(S, 'o vento leva a neblina')


def nao_perde(S, sp):
    """(magia.resolve) o que o tempo não tira da mira deste elemento: o raio na chuva (a do céu, ou a do aguaceiro)"""
    q = K.NAO_PERDE_MIRA.get(sp.get('elem')); return -T.TEMPO[q]['tiro'] if q and q in S['tempo'] and sp.get('tipo') in ('dano', 'area') and not sp.get('limpa') else 0      # (o de mira `limpa` já não sente o tempo: não há o que devolver)


# ---------- a linha de comando ----------
def ver(E, lid=None):
    """o céu daqui (ou de `lid`), o que ele muda para o personagem, e, para o Mestre, os próximos blocos em cada terra"""
    if not vale(E): return 'o céu do dia não vale neste mundo: falta a entrada (`etapa310.py entrada`, a da etapa inteira; ou `ceu.py entrada`, se a etapa já entrou sem ele)'
    pid = estado.eu(E); lid = lid or (estado.onde(E, pid) if pid else terras(E)[0])
    if lid not in E['lugares']: sys.exit(f'não há o lugar "{lid}"')
    t = estado.agora(E); q = nome(E, lid, pid=pid); onde = estado.em(E, lid)
    L = [f"{estado.quando(E)}, {onde}: " + (f"céu {K.DIZ[q]}{_promessa(q, muda(E, lid, pid=pid), t)}." if q else 'aqui não há céu (é debaixo da terra).')]
    if pid and E['gente'][pid].get('estado') == 'vivo' and lid == estado.onde(E, pid): L += [x for x in [linha(E, pid)] if x] or (['Há uma luta aberta: o tempo que vale é o do quadro dela.' if estado.luta_aberta(E) else 'Para ele, não muda nada na luta.'] if q else [])
    L.append('(só o Mestre) os próximos blocos, em cada terra:')
    L += [f"  {E['lugares'][z]['nome'] if z in E['lugares'] else 'o mundo'}: " + ' · '.join(f"{M.BLOCOS[(t + k) % M.BLOCOS_DIA]} {K.DIZ[_em(E, z, t + k)]}" for k in range(1, K.OLHA + 1)) for z in terras(E)]
    return '\n'.join(L)


if __name__ == '__main__':
    import signal; hasattr(signal, 'SIGPIPE') and signal.signal(signal.SIGPIPE, signal.SIG_DFL)
    if sys.argv[1:] and sys.argv[1] in ('-h', '--help', 'ajuda'): print(__doc__); sys.exit()
    E_ = estado.carrega()
    if sys.argv[1:] == ['entrada']: t_ = entrada(E_); estado.grava(E_); print(t_)
    else: print(ver(E_, sys.argv[1] if len(sys.argv) > 1 and sys.argv[1] != 'ver' else None))
