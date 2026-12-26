#!/usr/bin/env python3
"""improviso.py — MOTOR 10, A MAGIA DE IMPROVISO (a equipe do Dia 310, frente CÉU). Os números moram no tabelas_improviso.py; o comando é do magia_mundo.py.

O feitiço aprendido faz o que a página diz. O improviso faz o que a CENA pede, pequeno e uma vez: quem sabe magia mexe nas coisas da tradição dele, e o jogador diz o que quer com elas.
"Chamo o ar para levar o som dos passos." "Apago as velas da sala." "Pergunto à água do poço o que ela viu."

  AS COISAS     arcano: fogo, luz, ferro, ar · verde: planta, bicho, água, terra · fé: corpo, medo, palavra, mortos · pacto: sombra, sono, sangue, osso.
                Quem só sabe um TRUQUE mexe na coisa dele (acender: o fogo; remendar: o ferro; limpar: a água...), e só no miúdo. Quem não sabe nada não improvisa: um truque se aprende em 3 blocos.
  O TAMANHO     miúdo (o que cabe na mão): contra 23, 1 de Mana, +4 no próximo teste da cena, de quem o faz.
                médio (uma pessoa, uma porta): contra 27, 2 de Mana, +6 no próximo teste (também de outro: em=ID), ou tira um estorvo da cena por este bloco e o seguinte.
                grande (uma sala, um bando): contra 31, 4 de Mana, UMA VERDADE que o Mestre tem de dar (contra 37, se é o que alguém esconde: contra=ID), ou o começo da próxima luta.
  A CHANCE      vai à mesa ANTES, com o mesmo número do dado; e a Mana se paga, dê certo ou não.
  O FREIO       um por bloco e três por dia, de quem faz e de quem recebe; um ganho de pé por vez; vale um teste e some, no teto de +8 com o resto. Não conta como treino.
  O RETROCHOQUE falhar por 10 ou mais, ou dois 1: o foco perde 1 de durabilidade, e o próximo teste de quem lançou leva −4.
  O QUE NÃO FAZ prata, matéria, peça, comida, cura, preço, obra, estudo: o comando recusa antes do dado. O que ele soma só entra em teste.py, no pedido da fala.py (o preço não), na fuga,
                nos testes do ladino e na abertura da próxima luta: em mais nada do motor.

Uso (`python3 magia_mundo.py improviso ...`; o personagem, ou quem=ID):
  improviso                                                     o que ele mexe, a chance de cada tamanho e para que serve
  improviso COISA TAMANHO [PARA] "o que ele faz" [em=ID] [contra=ID]     mostra a conta e a chance, sem dado: é o que se escreve na opção "(magia)" da pergunta
  improviso rola                                                rola o que foi mostrado neste bloco
  improviso COISA TAMANHO [PARA] "o que ele faz" rola           mostra e rola de uma vez: só se o jogador já escolheu a opção "(magia)" da pergunta neste turno
  PARA          teste (o padrão) · fala · fuga · escondido · escutar · achar · gazua · desarmar · arrombar · (médio) frio, escuro, fumaça, barulho · (grande) fato, neblina, lama, luz, limpo
"""
import re, sys, unicodedata
import tabelas as T
import tabelas_mundo as M
import tabelas_magia_mundo as W
import tabelas_improviso as K
import estado

FIM = ('da madrugada', 'da alvorada', 'da manhã', 'da tarde', 'do entardecer', 'da noite')
DA = {'arcano': 'do arcano', 'verde': 'do verde', 'fé': 'da fé', 'pacto': 'do pacto'}


def vale(E): return __import__('ceu').vale(E)               # entra no save com o céu: um marco só
def _sa(t): return ''.join(c for c in unicodedata.normalize('NFD', str(t)) if unicodedata.category(c) != 'Mn').lower().strip()
def _acha(t, nomes): return next((n for n in nomes if _sa(n) == _sa(t)), None)
def _ou(L): L = list(L); return ', '.join(L[:-1]) + ' ou ' + L[-1]
def _pct(x): return f'{min(99, max(1, round(100 * x))) if 0 < x < 1 else round(100 * x)}%'
def _mais(v): return f"{'+' if v >= 0 else '−'}{abs(v)}"
def _e(L): L = list(L); return ', '.join(L[:-1]) + ' e ' + L[-1] if len(L) > 1 else ''.join(L)
def _de(c): d = K.COISA_DIZ[c]; return 'd' + d              # "do ar", "da luz", "dos mortos"


# ---------- quem mexe em quê ----------
def coisas(E, p):
    """{coisa: (a tradição com que a mexe, o truque dela que a pessoa sabe ou None, se é SÓ o truque)}: as da tradição dele e as de cada feitiço de grau 1 para cima que sabe, em todo tamanho; e a de
    cada truque, só no miúdo. A tradição sem o poder dela (o voto quebrado, o verde sem laço) não mexe em nada: sobra o truque"""
    import magia_mundo as MM
    fs = [f for f in p.get('feiticos') or [] if f in T.FEITICOS]
    ts = dict.fromkeys(([p['tradicao']] if p.get('tradicao') in K.COISAS else []) + [T.FEITICOS[f]['de'] for f in fs if T.FEITICOS[f]['grau'] >= 1 and T.FEITICOS[f]['de'] in K.COISAS])
    out = {c: (t, None, False) for t in ts if not MM.poder(E, p, t) for c in K.COISAS[t]}
    for f in fs:
        c = K.DO_TRUQUE.get(f)
        if c: out[c] = (out[c][0], f, False) if c in out and not out[c][2] else (MM.trad_de(p, f), f, True)
    return out


def contra_de(cs, c, tam):
    """o número do tamanho; o miúdo com a coisa de um truque que ele sabe é mais fácil: a mão já conhece o gesto"""
    return K.TRUQUE_CONTRA if tam == 'miúdo' and cs[c][1] else K.TAMANHOS[tam]['contra']


def _diz_coisas(cs):
    """ "fogo, luz, ferro e ar" · "fogo (só o miúdo)" · as duas juntas: "fogo, luz, ferro e ar, e corpo (só o miúdo)" """
    a = [c for c, v in cs.items() if not v[2]]; b = [c for c, v in cs.items() if v[2]]
    return ', e '.join(x for x in (_e(a), _e(b) + ' (só o miúdo)' if b else '') if x)


# ---------- a conta ----------
def conta(E, pid, t, contra):
    """a conta do improviso, sem rolar: a mesma do dado (2d20 + metade dos dados do atributo + a Conjuração da tradição + a pena do corpo). `chance` é a que vai à mesa: sem o dom que a pessoa
    ainda não viu, e já sem os dois 1, que falham sempre; `feio`, a do retrochoque"""
    import corpo, magia_mundo as MM
    p = E['gente'][pid]; a = T.TRADICOES[t]; n = T.dados_meia(p['atributos'][a]); vis, real = int(MM.conjuracao(E, pid, t, visivel=True)), int(MM.conjuracao(E, pid, t)); pena = corpo.pena(p, estado.agora(E))
    retro = K.RETRO['pena'] if _retro(E, p) else 0; soma = vis + pena + retro; dois = lambda alvo: sum(w for s, w in T._dist(*n).items() if 2 + s + soma >= alvo) / 400
    return dict(chance=max(0.0, T.chance_teste(contra - soma, n=n) - dois(contra)), feio=min(1.0, 1 - T.chance_teste(contra - K.RETRO['por'] + 1 - soma, n=n) + dois(contra - K.RETRO['por'] + 1)),
                atributo=a, n=n, vis=vis, real=max(vis, real), pena=pena, retro=retro, contra=contra)


def _usos(E, p):
    """quantos improvisos hoje (de quem faz e de quem recebe)"""
    m = (p.get('marca') or {}).get('improvisou'); return m.get('n', 0) if isinstance(m, dict) and m.get('dia') == E['relogio']['dia'] else 0

def _resta(E, p): n = max(0, K.NO_DIA - _usos(E, p)); return f"{'resta' if n == 1 else 'restam'} {n} de {K.NO_DIA} hoje" if n else 'por hoje, acabou'


def de_pe(E, p):
    """o ganho que ainda vale para esta pessoa (o bloco em que foi feito e o seguinte), ou None"""
    m = (p.get('marca') or {}).get('improviso')
    return m if isinstance(m, dict) and isinstance(m.get('t'), int) and 0 <= estado.agora(E) - m['t'] <= K.VALE and any(m.get('para') in x for x in (K.TESTES, K.ESTORVOS, K.CAMPOS)) else None


def _retro(E, p): m = (p.get('marca') or {}).get('retrochoque'); return isinstance(m, int) and not isinstance(m, bool) and 0 <= estado.agora(E) - m <= K.VALE


def ve(E, pid): return (de_pe(E, E['gente'][pid]) or {}).get('para') == 'escuro'      # (masmorra._ve) o estorvo do escuro: ele enxerga (procura, abre com a gazua, desarma); a luz do grupo é outra coisa


def _recusa(frase):
    """(o motivo, a palavra) do que o improviso não faz nesta frase, ou (None, None)"""
    for motivo, ps in K.RECUSA:
        v = next((x for x in ps if re.search(r'\b' + re.escape(x.rstrip('.')) + (r'\b' if x.endswith('.') else ''), _sa(frase))), None)
        if v: return motivo, v.strip(' .')
    return None, None


def _escuro(E, pid): return ((E['relogio']['bloco'] in M.ESCUROS) or ((E['relogio']['bloco'] + 1) % M.BLOCOS_DIA in M.ESCUROS) or (E['lugares'].get(estado.onde(E, pid)) or {}).get('tipo') == 'sala')


# ---------- o pedido, conferido inteiro antes de qualquer dado ----------
def _pedido(E, pid, pos, op):
    """lê e confere: devolve o registro do que se vai tentar, ou recusa com a frase (nada foi gasto)"""
    import magia_mundo as MM
    p = E['gente'].get(pid) or sys.exit(f'não há a pessoa "{pid}"'); nm = p['nome']
    if p['estado'] != 'vivo': sys.exit(f"{nm} não age: {estado.morte_diz(E, p)}")
    estado.sem_luta(E); estado.em_cena(E, pid); p = E['gente'][pid]; cs = coisas(E, p)
    if not cs:
        aqui = [(q['nome'], k, [f for f in q.get('feiticos') or [] if f in K.DO_TRUQUE]) for k, q in E['gente'].items() if k != pid and q.get('estado') == 'vivo' and q.get('lugar') == p['lugar'] and not estado.fora(E, k) and not estado.fora(E, pid)]
        aqui = sorted(x for x in aqui if x[2])[:3]          # (quem sabe um truque é coisa que se vê: a MESA o diz em "Quem está aqui")
        sem = MM.poder(E, p, p['tradicao']) if p.get('tradicao') in K.COISAS else None      # a tradição que ele tem e que não lhe responde (o voto quebrado, sem laço)
        sys.exit(f"{nm} não tem magia com que improvisar: {sem or 'quem sabe um truque que seja já mexe na coisa dele'}. Um truque se aprende em {W.ESTUDO[0]} blocos leves, com quem o sabe, que cobra a hora dele"
                 + ('. Aqui: ' + ' · '.join(f"{a} sabe {_e(T.nome_feitico(f) for f in fs)} (`magia_mundo.py estudar {fs[0]} com={k}`)" for a, k, fs in aqui) if aqui else ''))
    como = '`magia_mundo.py improviso COISA TAMANHO PARA "o que ele faz"` (sozinho, `improviso` diz o que ele mexe e a chance)'
    if len(pos) < 2: sys.exit(f'falta dizer: {como}')
    c = _acha(pos[0], K.COISA_DIZ) or sys.exit(f'não há a coisa "{pos[0]}": {nm} mexe em {_diz_coisas(cs)}. Assim: {como}')
    if c not in cs: sys.exit(f"{nm} não mexe em {c} (é {DA[next(t for t, x in K.COISAS.items() if c in x)]}): mexe em {_diz_coisas(cs)}")
    tam = _acha(pos[1], K.TAMANHOS) or sys.exit(f'o tamanho é {", ".join(K.TAMANHOS)} (veio "{pos[1]}")'); N = K.TAMANHOS[tam]; t, truque, so = cs[c]
    if so and tam != 'miúdo': sys.exit(f"com o truque ({T.nome_feitico(truque)}) {nm} só faz o miúdo com {K.COISA_DIZ[c]}: o {tam} pede saber um feitiço de grau 1 {DA[next(t_ for t_, x in K.COISAS.items() if c in x)]}")
    # PARA quê, e a frase (entre aspas: a que tem espaço; sem elas, tudo o que vem depois do PARA)
    resto = [x for x in pos[2:] if x.strip()]; conhece = [*K.TESTES, *K.ESTORVOS, *K.CAMPOS, 'fato']; dita = next((x for x in resto if ' ' in x.strip()), None); sabe = lambda x: _acha(K.PARA_OUTRO.get(_sa(x), x), conhece)
    ruim = next((x for x in resto if _sa(x) in K.PARA_RECUSA), None)
    if ruim: sys.exit(f"{K.RECUSA[K.PARA_RECUSA[_sa(ruim)]][0]}. O improviso serve para: {', '.join(conhece)}")
    soltas = [x for x in resto if x is not dita]
    if soltas and _sa(soltas[0]) == 'para': soltas = soltas[1:]
    para = sabe(soltas[0]) if soltas else None; soltas = soltas[1:] if para else soltas
    if dita and soltas: sys.exit(f'não sei para que é "{soltas[0]}"' + (f', depois de "{para}"' if para else '') + f': o improviso serve para um destes: {", ".join(conhece)}. Assim: {como}')
    frase = (dita or ' '.join(soltas)).strip(' .')
    if not frase: sys.exit(f'diga o que {nm} faz, entre aspas: {como}')
    if tam == 'grande':
        para = para or 'fato'
        if para not in K.CAMPOS and para != 'fato': sys.exit(f'o grande não soma em teste nem tira estorvo: dá uma verdade (`fato`), ou muda o começo da próxima luta ({", ".join(K.CAMPOS)})')
    else:
        para = para or 'teste'
        if para in K.CAMPOS or para == 'fato': sys.exit(f'{"a verdade" if para == "fato" else "mudar a luta"} é do grande ({K.TAMANHOS["grande"]["mana"]} de Mana, contra {K.TAMANHOS["grande"]["contra"]})')
        if para in K.ESTORVOS and tam != 'médio': sys.exit(f'tirar um estorvo da cena é do médio ({K.TAMANHOS["médio"]["mana"]} de Mana, contra {K.TAMANHOS["médio"]["contra"]})')
    faz = K.ESTORVOS.get(para) or K.CAMPOS.get(para)
    if faz and c not in faz: sys.exit(f"{K.COISA_DIZ[c]} não faz isso ({para}): quem faz é {_e(faz)}")
    import ceu; ag = estado.agora(E); b = ceu._bloco(E, pid); enc = b != ag; ts = (b,) if enc else (ag, ag + 1)      # com um bicho (ou um bando) à frente, a próxima luta é a dele, no bloco em que apareceu
    if para == 'luz' and tam == 'grande' and not (b % M.BLOCOS_DIA in M.ESCUROS if enc else _escuro(E, pid)): sys.exit('a luta deste encontro não é no escuro: a luz não a muda' if enc else 'não está escuro, nem vai estar no próximo bloco: a luz não muda essa luta')
    if para in K.CAMPOS and para != 'luz':
        import tabelas_ceu; qs = [ceu.nome(E, estado.onde(E, pid), x, pid) for x in ts]
        if para == 'limpo' and not qs[0]: sys.exit('aqui não há céu a limpar (é debaixo da terra)')
        if all(q == para for q in qs): sys.exit(f"o céu {'da luta deste encontro ' if enc else ''}já está {tabelas_ceu.DIZ[para]}{'' if enc else ', neste bloco e no próximo'}: o improviso não mudaria nada")
    motivo, v = _recusa(frase) if para != 'fato' else (None, None)      # a verdade não cria nada: pergunta-se o que se quiser
    if v: sys.exit(f'{motivo}. (Pegou pela palavra "{v}": se não é isso que ele quer ganhar, diga de outro jeito.)')
    # quem recebe, e contra quem
    em = op.get('em') or pid
    if em != pid:
        if tam == 'miúdo': sys.exit(f"o miúdo é só de quem o faz (o que cabe na mão): em outra pessoa, do médio para cima")
        if para in K.CAMPOS or para == 'fato' or para in K.ESTORVOS: sys.exit(f'`em=` é para o teste de outra pessoa: a verdade, o estorvo e a luta são da cena')
        em = MM._junto(E, pid, em)
    if para == 'fuga':                                      # a fuga do grupo é um dado só, o de quem comanda a saída: em quem vai junto o ganho não entraria em dado nenhum
        import caca; manda = caca.vai_com(E['gente'][em]) or estado.viajante(E, em) or em
        if manda != em: sys.exit(f"quem rola a fuga do grupo é {E['gente'][manda]['nome']}, que comanda a saída ({'sem `em=`' if manda == pid else f'`em={manda}`'}): em {E['gente'][em]['nome']} o ganho não entraria em dado nenhum")
    if para in K.TESTES and not _vale_ai(E, em, para, N['soma']): sys.exit(f"{E['gente'][em]['nome']} já leva {_mais(_ja(E, E['gente'][em], para))} {K.TESTE_DIZ[para]}, e o teto do que se soma num teste é +{K.TETO}: o improviso não daria nada")
    alvo = op.get('contra'); contra = contra_de(cs, c, tam)
    if alvo:
        if para != 'fato': sys.exit('`contra=` é para a verdade que alguém esconde (o grande, `fato`)')
        o = E['gente'].get(alvo) or sys.exit(f'não há a pessoa "{alvo}"')
        if alvo == pid: sys.exit('ninguém esconde nada de si mesmo')
        contra = K.VONTADE
    # o freio e a Mana
    ag = estado.agora(E); eu = estado.eu(E); recebe = list(dict.fromkeys((pid, em) + ((eu,) if para not in K.TESTES and eu in E['gente'] and estado.onde(E, eu) == estado.onde(E, pid) else ())))      # o que é da cena (o estorvo, a verdade, a luta) conta no dia do personagem também, se quem o faz é um companheiro
    for k in recebe:
        q = E['gente'][k]; m = (q.get('marca') or {}).get('improvisou'); quem = 'fez' if k == pid else 'recebeu'
        if isinstance(m, dict) and m.get('t') == ag: sys.exit(f"{q['nome']} já {quem} um improviso neste bloco: um por bloco")
        if _usos(E, q) >= K.NO_DIA: sys.exit(f"{q['nome']} já {quem} {K.NO_DIA} improvisos hoje: a cabeça não segura outro até amanhã")
    if (x := getattr(estado.da_etapa('terras'), 'nao_lanca', lambda *a: None)(E, pid)): sys.exit(x)      # (variedade) sem voz ou sem nome, o feitiço não sai
    if estado.mana(p) < N['mana']: sys.exit(f"o {tam} custa {N['mana']} de Mana; {nm} tem {MM.diz_mana(p)}")
    return dict(pid=pid, em=em, recebe=recebe, coisa=c, trad=t, tam=tam, para=para, frase=frase, alvo=alvo, contra=contra, mana=N['mana'], soma=N['soma'], conta=conta(E, pid, t, contra))


def _ganho(E, s, t=None):
    """o que o pedido dá, em palavras: uma frase só, a mesma antes e depois do dado"""
    q = E['gente'][s['em']]['nome']; ate = f"até o fim {FIM[((estado.agora(E) if t is None else t) + K.VALE) % M.BLOCOS_DIA]}"
    if s['para'] in K.TESTES:
        v = _vale_ai(E, s['em'], s['para'], s['soma'])
        return f"+{v} {K.TESTE_DIZ[s['para']]} de {q}, uma vez, {ate}" + (f" (e não +{s['soma']}: ele já leva {_mais(_ja(E, E['gente'][s['em']], s['para']))} nele, e o teto é +{K.TETO})" if v < s['soma'] else f' (o teto é +{K.TETO}, com o que já ajuda nele)' if s['para'] in ('teste', 'fala') else '')
    if s['para'] in K.ESTORVOS: return f"{'a' if s['para'] == 'fumaça' else 'o'} {s['para']} não pesa em {q} {ate}" + (', fora da luta (na masmorra, procura, abre com a gazua e desarma sem luz)' if s['para'] == 'escuro' else '') + ': o Mestre não cobra pena nem teste por isso'
    if s['para'] == 'fato': return f"UMA VERDADE sobre o que {q} perguntou: o que {K.COISA_DIZ[s['coisa']]} viu ou sente ali"
    return f"a próxima luta de {q} começa {K.CAMPO_DIZ[s['para']]}, se vier {ate}"


def _mostra(E, s):
    """a conta como vai à mesa, antes do dado"""
    import magia_mundo as MM
    p = E['gente'][s['pid']]; c = s['conta']; dd = T.dados_txt(*c['n']); tem = MM.foco_de(E, s['pid']); velho = de_pe(E, E['gente'][s['em']])
    return (f"IMPROVISO de {p['nome']}, {K.COISA_DIZ[s['coisa']]} ({s['tam']}): \"{s['frase']}\"\n"
            f"  a chance: {_pct(c['chance'])}, por {s['mana']} de Mana (tem {MM.diz_mana(p)}) · 2d20{' + ' + dd if dd else ''} {_mais(c['vis'])} de Conjuração {DA[s['trad']]}"
            + (f" {_mais(c['pena'])} do corpo" if c['pena'] else '') + (f" {_mais(c['retro'])} do retrochoque de antes" if c['retro'] else '') + f", contra {s['contra']}" + (' (é o que alguém esconde)' if s['alvo'] else '')
            + f"\n  se der: {_ganho(E, s)}" + (f" (o improviso que já estava de pé some: um por vez)" if velho and s['para'] != 'fato' else '')
            + f"\n  se não der: a Mana vai. Se sair muito mal ({_pct(c['feio'])}): " + (f"{tem['nome']} perde {K.RETRO['foco']} de durabilidade, e " if tem else '') + f"o próximo teste da cena de {p['nome']} leva −{-K.RETRO['pena']}" + (f"\n  (só o Mestre) quem o esconde: {E['gente'][s['alvo']]['nome']}" if s['alvo'] else ''))


def _opcao(s): return f"(magia) {s['frase']}: {s['mana']} de Mana, {_pct(s['conta']['chance'])} de dar certo"


# ---------- o dado ----------
def _rola(E, s):
    """rola uma vez (teste.rola), paga a Mana, e grava num evento só o que deu"""
    import teste, talento, magia_mundo as MM
    pid = s['pid']; p = E['gente'][pid]; c = s['conta']; ag = estado.agora(E); dia = E['relogio']['dia']; lid = estado.onde(E, pid)
    r = teste.rola(E, f"improviso {_de(s['coisa'])} ({s['tam']})", c['atributo'], s['contra'], mais=c['vis'] + c['retro'] - T.bonus(p['atributos'][c['atributo']]), quem=pid, rotulo=f"Conjuração {DA[s['trad']]}", n4=c['n'],
                   **({'dom': c['real'] - c['vis']} if c['real'] > c['vis'] else {}))
    if E.get('_uso') and E['_uso'][-1] == (pid, c['atributo']): E['_uso'].pop()      # o improviso não treina: nem o atributo, nem a tradição
    if not E.get('_uso'): E.pop('_uso', None)
    dois = r['dados'][0] == [1] and r['dados'][1] == [1]
    if dois: r['passou'] = False; r['fez'] = False
    feio = not r['passou'] and (dois or teste.total_visto(r) - s['contra'] <= -K.RETRO['por'])
    ef = [['pessoa', pid, 'mana', 'soma', -s['mana']]] + [['pessoa', k, 'marca.improvisou', 'poe', dict(dia=dia, n=_usos(E, E['gente'][k]) + 1, t=ag)] for k in s['recebe']] + ([['pessoa', pid, 'marca.retrochoque', 'poe', None]] if c['retro'] else [])
    L = [teste.diz(E, r) + (' (dois 1: falha sempre)' if dois else '')]
    if r['passou']:
        if s['para'] == 'fato':
            import unica_gente
            sobre = f"o que {E['gente'][s['alvo']]['nome']} esconde" if s['alvo'] else f"o que {K.COISA_DIZ[s['coisa']]} viu ou sente ali"
            L += [f"DEU CERTO: {K.COISA_DIZ[s['coisa']]} {'respondem' if s['coisa'] == 'mortos' else 'responde'} a {p['nome']}.",
                  unica_gente._mestre(E, f"{p['nome']} tem direito a UMA VERDADE ({sobre}): \"{s['frase']}\". Responda numa frase, e que seja VERDADEIRA (ou \"não há o que saber ali\", se não há)")]
        else:
            ef.append(['pessoa', s['em'], 'marca.improviso', 'poe', dict(t=ag, para=s['para'], soma=s['soma'], coisa=s['coisa'], frase=s['frase'], de=pid)])
            L.append(f"DEU CERTO ({s['frase']}): {_ganho(E, s)}.")
    elif feio:
        fo = MM.foco_de(E, pid); ef.append(['pessoa', pid, 'marca.retrochoque', 'poe', ag])
        if fo: ef.append(['item', fo['id'], 'dur', 'soma', -K.RETRO['foco']])
        L.append(f"VOLTOU CONTRA {p['nome']}: " + (f"{fo['nome']} perde {K.RETRO['foco']} de durabilidade ({fo['dur'][0] - K.RETRO['foco']}/{fo['dur'][1]}" + (': gasto, não serve até o conserto' if fo['dur'][0] <= K.RETRO['foco'] else '') + "), e " if fo else '') + f"o próximo teste da cena leva −{-K.RETRO['pena']}. A Mana foi.")
    else: L.append('Não deu: a Mana foi, e mais nada.')
    if c['retro']: r['unica'] = list(r.get('unica') or []) + [('o retrochoque', c['retro'])]; L[0] = teste.diz(E, r) + (' (dois 1: falha sempre)' if dois else '')
    if talento.decidiu(r): ef += talento.mostra(E, pid)
    estado.aplica(E, 'lancar', ef, onde=lid, quem=list(dict.fromkeys([pid, s['em']])), texto=f"{p['nome']} improvisa com {K.COISA_DIZ[s['coisa']]} ({s['frase']}): {'deu certo' if r['passou'] else 'voltou contra ele' if feio else 'não deu'}")
    return '\n'.join(L + [f"Mana {MM.diz_mana(E['gente'][pid])} · improviso: {_resta(E, E['gente'][pid])}."])


# ---------- o comando (magia_mundo.py improviso) ----------
def _mesmo(a, b): return [_sa(x) for x in a] == [_sa(x) for x in b]


def comando(E, pid, pos, op):
    if not vale(E): sys.exit('a magia de improviso não vale neste mundo: falta a entrada (`etapa310.py entrada`, a da etapa inteira; ou `ceu.py entrada`, se a etapa já entrou sem ela)')
    pos = [str(x) for x in pos]; op = {k: op[k] for k in ('em', 'contra') if op.get(k)}
    if not pos: return ajuda(E, pid)
    v = E['turno'].get('improviso_visto') or {}; ag = estado.agora(E)
    if _mesmo(pos, ['rola']):                               # o 2º passo: rola o que foi à mesa
        if v.get('t') != ag: sys.exit('não há improviso mostrado neste bloco: primeiro a conta, sem dado: `magia_mundo.py improviso COISA TAMANHO PARA "o que ele faz"`')
        s = _pedido(E, v['pid'], v['pos'], v['op'])
        if abs(s['conta']['chance'] - v['chance']) > 1e-6:
            v['chance'] = s['conta']['chance']; return _mostra(E, s) + '\n  A CONTA MUDOU desde que foi mostrada (o corpo, o foco): nada rolou. Com o sim do jogador, `magia_mundo.py improviso rola`.'
        E['turno'].pop('improviso_visto', None); return f"(a chance: {_pct(s['conta']['chance'])}) " + _rola(E, s)
    ja = _sa(pos[-1]) == 'rola' and len(pos) > 1; pos = pos[:-1] if ja else pos; s = _pedido(E, pid, pos, op)
    ditas = [int(m.group(1)) for x in E['turno'].get('respondidas') or [] for m in [re.search(r'\(magia\).*?(\d+)% de dar certo', str(x.get('opcao', '')))] if m][E['turno'].get('improviso_escolhido', 0):]      # a chance que foi à mesa na pergunta do turno passado, e que o jogador escolheu (uma vez por opção; a opção sem a chance escrita não serve)
    caiu = bool(ditas) and round(100 * s['conta']['chance']) < ditas[0] - 1      # a chance que ele escolheu era maior que a de agora: vai à mesa outra vez
    visto = v.get('t') == ag and v.get('pid') == pid and _mesmo(v.get('pos') or [], pos) and v.get('op') == op and abs(v.get('chance', -1) - s['conta']['chance']) < 1e-6
    if ja and (visto or ditas and not caiu):
        if not visto: E['turno']['improviso_escolhido'] = E['turno'].get('improviso_escolhido', 0) + 1
        E['turno'].pop('improviso_visto', None); return _mostra(E, s) + '\n' + _rola(E, s)
    E['turno']['improviso_visto'] = dict(pid=pid, pos=pos, op=op, t=ag, chance=s['conta']['chance'])
    return (_mostra(E, s) + f"\n  para a pergunta: {_opcao(s)}\n  " + ('NADA ROLOU: ' + (f'a chance que o jogador escolheu era {ditas[0]}%, e agora é menor. ' if ja and caiu else 'a chance vai à mesa antes. ') if ja else '') + 'Com o sim do jogador, neste bloco: `magia_mundo.py improviso rola`')


def ajuda(E, pid):
    """o que ele mexe, a chance de cada tamanho, e para que serve"""
    p = E['gente'][pid]; cs = coisas(E, p)
    if not cs: _pedido(E, pid, [], {})                      # recusa com o caminho (o truque que se aprende)
    L = [f"IMPROVISO de {p['nome']}: mexe em {_diz_coisas(cs)}. Um por bloco; {_resta(E, p)}."]
    ch = lambda t, x: _pct(conta(E, pid, t, x)['chance']); N = K.TAMANHOS
    for t in dict.fromkeys(v[0] for v in cs.values() if not v[2]):
        L.append(f"  {_e(c for c, v in cs.items() if v[0] == t and not v[2])}: " + ' · '.join(f"{tam} {ch(t, x['contra'])}" for tam, x in N.items()) + f" ({ch(t, K.VONTADE)} no que alguém esconde)")
    tr = [(c, v) for c, v in cs.items() if v[1]]
    if tr: L.append('  o miúdo com o truque que a mão já sabe: ' + ' · '.join(f"{c} {ch(v[0], K.TRUQUE_CONTRA)} ({T.nome_feitico(v[1])})" for c, v in tr))
    todo = any(not v[2] for v in cs.values())
    L.append(f"  miúdo ({N['miúdo']['alcanca']}): {N['miúdo']['mana']} de Mana, +{N['miúdo']['soma']} num teste" + (f" · médio ({N['médio']['alcanca']}): {N['médio']['mana']} de Mana, +{N['médio']['soma']} num teste (também de outro: em=ID), ou tira {_ou(K.ESTORVOS)} da cena"
             f" · grande ({N['grande']['alcanca']}): {N['grande']['mana']} de Mana, uma verdade (`fato`), ou a próxima luta com {_ou(K.CAMPOS)}" if todo else ''))
    L.append(f"  o teste (PARA): {', '.join(K.TESTES)}"); c0 = next(iter(cs))
    L.append(f"  `magia_mundo.py improviso {c0} miúdo escondido \"o que ele faz\"` mostra a chance, sem dado")
    return '\n'.join(L)


# ---------- ONDE O GANHO ENTRA (uma vez, e some) ----------
def _ja(E, p, que, pedra=None):
    """o que já ajuda a pessoa neste teste e conta no teto de +8, além do atributo, da mão e da pena do corpo. Sai das contas de quem rola, inteiras (a do ladino, manha._a_mais; a da fuga, caca._soma, e a
    sola virada), menos a mão e a pena: a árvore, o povo, a única, o vício, a magia de casa, e a parcela nova que alguém somar lá. No `teste.py` e no pedido, quem chama é que sabe (o `ja` do _somas)"""
    if que == 'fuga':
        import unica_gente as UG, caca, corpo
        m = UG._u(p, 'sola'); return (m['n'] if m and UG._dia(E) <= m['ate_dia'] else 0) + caca._soma(E, p, 'fuga') - corpo.pena(p, estado.agora(E))
    if que in ('teste', 'fala'): return 0
    import manha, masmorra, tabelas_manha as TM
    if pedra is None:                                       # (antes do teste) na sala de pedra, o achar do anão já conta o que a pedra lhe dá
        k = next((k for k, q in E['gente'].items() if q is p), None); sid = estado.onde(E, k) if k else None
        pedra = que == 'achar' and (E['lugares'].get(sid) or {}).get('tipo') == 'sala' and masmorra.na_pedra(E, sid)
    return manha._a_mais(E, p, que, 0, pedra) - (manha.grau(p) if TM.TESTES[que][1] else 0)


def _cabe(soma, ja): return min(soma, max(0, K.TETO - max(0, ja)))      # o que ainda cabe no teto
def _vale_ai(E, pid, que, soma): return _cabe(soma, _ja(E, E['gente'][pid], que))      # quanto o ganho soma de verdade: é o número que vai à mesa


def _somas(E, p, que, ja=0, pedra=None):
    """[(o nome para a mesa, quanto)]: o improviso de pé para este teste, dentro do teto com o que já se soma (o _ja, e o `ja` de quem chama), e o retrochoque. [] para quem não tem nada: o
    teste sai igual"""
    m = de_pe(E, p); L = []
    if m and m.get('para') == que:
        v = _cabe(int(m.get('soma') or 0), ja + _ja(E, p, que, pedra))
        if v > 0: L.append((f"{K.COISA_DIZ.get(m.get('coisa'), 'o improviso')}, de improviso,", v))
    if _retro(E, p): L.append(('o retrochoque', K.RETRO['pena']))
    return L


def _gasto(pid, L): return [['pessoa', pid, 'marca.retrochoque' if n == 'o retrochoque' else 'marca.improviso', 'poe', None] for n, _ in L]


def usou(E, pid, L, r=None, teste=None):
    """o teste rolou: o que entrou nele some (um evento só), e o nome vai à linha do dado"""
    if not L: return
    if r is not None: r['unica'] = list(r.get('unica') or []) + L
    if teste == 'achar': return                             # a procura da masmorra rola um dado por coisa escondida, e o ganho é de todos: quem o apaga é o `procurou`, no fim dela
    estado.aplica(E, 'mestre' if estado.luta_aberta(E) else 'lancar', _gasto(pid, L), onde=estado.onde(E, pid), quem=[pid], texto=f"{E['gente'][pid]['nome']} gasta {' e '.join(n.replace(', de improviso,', ' que chamou') for n, _ in L)}")


def no_teste(E, op, oculto=False, o_que=''):
    """(teste.py, a linha de comando) o improviso preparado e o retrochoque entram em op['mais']; o teste oculto do Mestre não os vê. O que foi preparado para um teste certo (andar escondido,
    escutar, a fala...) entra também aqui, se o nome do teste diz que é ele. O que ficou para "o próximo teste" (ou para a fala) não entra no de prata, de preço, de obra, de cura nem de estudo,
    que o improviso não faz: fica de pé, e o comando diz por quê. Devolve o que entrou, para o `usou`"""
    p = E['gente'].get(op.get('quem') or estado.eu(E))
    if oculto or not isinstance(p, dict) or not re.fullmatch(r'[+-]?\d+', str(op.get('mais', 0))): return []
    pr = (de_pe(E, p) or {}).get('para'); que = pr if any(x in _sa(o_que) for x in K.TESTE_PALAVRA.get(pr, ())) else 'teste'; motivo, _ = _recusa(o_que)
    if motivo and que == pr and pr in ('teste', 'fala'): print(f'(o improviso de pé não entra neste teste: {motivo})'); que = None
    L = _somas_mestre(E, p, que, int(op.get('mais', 0)))
    if L: op['mais'] = str(int(op.get('mais', 0)) + sum(v for _, v in L))
    return L


def _somas_mestre(E, p, que, mais):
    """(teste.py) o teste é do Mestre: o que já ajuda é o `mais=` dele, e mais nada (o povo, a árvore e a única só entram ali se ele os puser)"""
    m = de_pe(E, p); v = _cabe(int(m.get('soma') or 0), mais) if m and que and m.get('para') == que else 0
    return ([(f"{K.COISA_DIZ.get(m.get('coisa'), 'o improviso')}, de improviso,", v)] if v > 0 else []) + ([('o retrochoque', K.RETRO['pena'])] if _retro(E, p) else [])


def no_ladino(E, pid, teste, o_que=None, pedra=False, mais=0):
    """(manha._soma, manha.testa) o mesmo, no teste do ladino que se pediu (`mais`: o que quem chama já dá; o que ele tira, a armadura e a luz, não abre espaço no teto). O que o corpo faz
    sozinho (notar a emboscada, ver de passagem) não o gasta: o jogador não o pediu"""
    if teste not in K.TESTES or str(o_que or '').startswith('ver de passagem'): return []
    return _somas(E, E['gente'][pid], teste, max(0, mais), pedra)


def procurou(E, pid):
    """(masmorra.procurar) quem procurou, procurou: o improviso vale esta procura, haja ou não o que achar (senão, o que sobra de pé contava que não havia nada)"""
    return _gasto(pid, _somas(E, E['gente'][pid], 'achar'))


def _do(n): return 'd' + n.replace(', de improviso,', ', de improviso')      # "o fogo, de improviso," -> "do fogo, de improviso"; "do retrochoque"


def na_fala(E, p, caminho, ja):
    """(fala.conta) [(quanto, como vai à conta)] no pedido; o preço (o regateio, o contrato: caminho 'negocio') não leva improviso"""
    return [] if caminho == 'negocio' else [(v, f'{_mais(v)} {_do(n)}') for n, v in _somas(E, p, 'fala', ja)]


def falou(E, pid, c):
    """(fala.pede) os efeitos do que entrou na conta do pedido que acabou de rolar"""
    L = [] if c.get('caminho') == 'negocio' else _somas(E, E['gente'][pid], 'fala'); return _gasto(pid, [x for x in L if any(h.endswith(' ' + _do(x[0])) for h in c['habs'])])


def na_fuga(E, pid): return sum(v for _, v in _somas(E, E['gente'][pid], 'fuga'))      # (unica_gente.foge) o que ele tira do número de quem vem atrás (o texto e o dado leem do mesmo lugar)
def fugiu(E, pid): usou(E, pid, _somas(E, E['gente'][pid], 'fuga'))                      # (viagem.fugir, caca.fugir) o teste de fuga rolou


def na_proxima(E, pid):
    """(ceu._da_luta) o que o improviso grande de pé põe no lugar do céu na próxima luta dele ('neblina', 'lama', 'luz', 'limpo'), ou None: o dele, ou o de quem caça ou viaja com ele"""
    a = E['gente'][pid].get('marca') or {}; s = a.get('caca') or a.get('viagem'); com = (s.get('com') or []) if isinstance(s, dict) else []
    return next((m['para'] for x in [pid] + [y for y in com if y in E['gente']] for m in [de_pe(E, E['gente'][x])] if m and m['para'] in K.CAMPOS), None)


def na_luta(E, ids, tempo, c, bloco, longe):
    """(ceu.na_luta) o GRANDE que muda a próxima luta de quem está nela: um estado por vez, no lugar do céu, com o prazo que o do céu teria; e a luz tira o escuro. Some ao abrir;
    a luz numa luta de dia e o céu limpo numa que já o tem não se gastam"""
    import ceu, tabelas_ceu
    k = next((x for x in ids if (de_pe(E, E['gente'][x]) or {}).get('para') in K.CAMPOS), None)
    if k is None: return c
    m = de_pe(E, E['gente'][k]); q = m['para']; nm = E['gente'][k]['nome']
    if q == 'luz' and 'escuro' not in tempo or q == 'limpo' and c.get('q') in (None, '', 'limpo'): return c      # não há o que tirar desta: fica de pé para a que vier (no prazo dela)
    if q == 'luz':
        if 'escuro' in tempo: tempo.remove('escuro')
    else:
        for x in tabelas_ceu.ESTADOS:
            if x in tempo: tempo.remove(x)
        c = dict(ceu.registro(q, bloco, longe, tempo), trad=c.get('trad'))      # o céu de cada tradição segue o do dia: o improviso muda o chão e o ar, não o dia
    c['fez'] = f"{nm} improvisou, e a luta começa {K.CAMPO_DIZ[q]}"
    estado.aplica(E, 'lancar', [['pessoa', k, 'marca.improviso', 'poe', None]], onde=estado.onde(E, k), quem=[k], texto=f"{nm} entra na luta {K.CAMPO_DIZ[q]}")
    return c


# ---------- a MESA ----------
def voce(E):
    """uma linha no "Você", e só para quem sabe magia: o que ele mexe, quantos hoje, e o que está de pé"""
    pid = estado.eu(E); p = E['gente'].get(pid) if pid else None
    if not isinstance(p, dict) or p.get('estado') != 'vivo' or not vale(E): return []
    cs = coisas(E, p); m = de_pe(E, p)
    if not cs and not m and not _retro(E, p): return []
    L = [f"Improviso (`magia_mundo.py improviso`): mexe em {_diz_coisas(cs)} · {_resta(E, p)}"] if cs else ['Improviso']
    if m: L.append(f"de pé: {_ganho(E, dict(m, em=pid), m['t'])} ({m.get('frase', '')})")
    if _retro(E, p): L.append(f"o retrochoque: −{-K.RETRO['pena']} no próximo teste da cena")
    return [' · '.join(L)]


if __name__ == '__main__': print(__doc__)
