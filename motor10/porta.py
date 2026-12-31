#!/usr/bin/env python3
"""porta.py — MOTOR 10, A ETAPA DO DIA 310, A EQUIPE: A PORTA (o contrato: projeto/etapa_310/DESENHO_EQUIPE.md, seção 2; os números e as frases: tabelas_porta.py).

O PRIMEIRO DIA NÃO É MAIS VAZIO, e nenhum dia depois dele:
  O FIO NA PRIMEIRA CENA: alguém do lugar onde ele nasceu olha e reconhece alguma coisa (as mãos, a voz, o nome). É um pedido na caixa: ouve (1 bloco, e a primeira camada do fio se
    abre pela porta de sempre), deixa para outro dia, ou manda calar. Quem deixa ou cala dá um passo ao relógio do inimigo, e o que o inimigo faz se ouve na rua, sem número e sem nome.
  O QUADRO DE PERTO: onde ele está, e a até um dia, há sempre uma missão que ele alcança (a caça que a conta diz que ele vence, o que se colhe no mato ao lado). Paga quem tem a bolsa;
    sem prata, a paga é cama e comida, matéria do estoque ou ensino. E a missão de um mato aparece no quadro das vilas encostadas nele, não só no da capital.
  O MATO DE PERTO (o arrabalde, onde não havia mato nem masmorra ao lado) e A FEIRA DA SEMANA (a loja de vila não fica sem uma moeda: a prata sai da bolsa de quem mora ali).
  A CASA DE QUEM O CRIOU: cama e prato sem pagar, se a pessoa mora ali e não lhe quer mal. O JORNAL QUE NÃO TEM COM QUE PAGAR paga em cama e comida, ou recusa antes de gastar o bloco.
  A PORTA BATE PARA TODOS (batida.py): de tempos em tempos, gente com nome procura o personagem pelo que ele sabe fazer.
  O BEM PELO NOME: `mercado.py comprar poção de cura Comum` vale `comprar cura:0 1` (por_nome, chamado pelo mercado.main).

  python3 porta.py ver            o que há com a porta: a casa onde você não paga, o pedido aberto, o fio
  python3 porta.py faz [JEITO] [calma]    faz o que lhe pediram (a chance aparece antes, no `ver` e na mesa); com calma, um bloco a mais e a mão mais certa
                                  JEITO, quando o pedido tem mais de um: fala (pedir de volta pela porta da frente) · aperta (cobrar pelo medo) · denuncia ou cala (quem descobriu o ladrão) · entrega
  python3 porta.py larga          larga o pedido que aceitou (quem pediu lembra)
O marco é mundo.oculto['entrada/porta']: sem ele, tudo isto fica calado e o motor joga como antes.
"""
import heapq, sys
import tabelas as T
import tabelas_mundo as M
import tabelas_porta as P
import estado

MARCO = P.MARCO


def tem(E): return bool((E.get('mundo') or {}).get('meta'))
def vale(E): return tem(E) and ((E.get('mundo') or {}).get('oculto') or {}).get(MARCO) is not None
def _dia(E): return E['relogio']['dia']
def _p(E, k): return E['gente'].get(k) or {}
def _nm(E, k): return _p(E, k).get('nome') or (E['lugares'].get(k) or {}).get('nome') or str(k)
def _vivo(E, k): return _p(E, k).get('estado') == 'vivo'
def _m(E, pid): return dict((_p(E, pid).get('marca') or {}).get('porta') or {})
def _poe(pid, m): return ['pessoa', pid, 'marca.porta', 'poe', m]
def _eu(E): k = estado.eu(E) if vale(E) else None; return k if k and _vivo(E, k) else None


# ---------- 5. a casa de quem o criou, e a hospedagem ----------
def criou(E, pid):
    """quem criou esta pessoa: o chefe do berço (marca.porta.criou), ou, em quem nasceu antes da porta, os laços de pai, mãe e mestre"""
    k = _m(E, pid).get('criou')
    return [k] if k else [q for q, t in (_p(E, pid).get('lacos') or {}).items() if t in P.CRIOU]


def _hospede(E, pid, lid):
    """a hospedagem ganha neste lugar, se ainda vale hoje: {de, ate} ou None (marca.hospede guarda uma por lugar: a que ganhou aqui não apaga a de lá)"""
    h = ((_p(E, pid).get('marca') or {}).get('hospede') or {}).get(lid); return h if isinstance(h, dict) and isinstance(h.get('ate'), int) and h['ate'] >= _dia(E) else None


def lar(E, pid, lid=None):
    """onde o personagem come e dorme sem pagar, no lugar onde está: a casa de quem o criou (se mora ali, vive e não lhe quer mal), ou a hospedagem ganha. {de, ate} ou None"""
    p = _p(E, pid)
    if not vale(E) or not p.get('jogador'): return None
    import gente
    lid = lid or p.get('lugar')
    for k in criou(E, pid):
        if _vivo(E, k) and _p(E, k).get('lugar') == lid and ((_p(E, k).get('marca') or {}).get('longe') or lid) == lid and gente.opiniao(E, k, pid)[0] >= 0:      # (o jogador da estrada) quem foi levado em viagem não tem casa ali (marca.longe: a vila dele)
            return dict(de=k, ate=None)
    h = _hospede(E, pid, lid); return dict(de=h.get('de'), ate=h['ate']) if h else None


def lar_diz(E, c): return f"na casa de {_nm(E, c['de'])}" + (f", até o Dia {c['ate']}" if c.get('ate') else '')


def come(E, pid, c):
    """(ato.comer) a refeição na casa de quem o criou, ou de quem o hospeda: o prato sai do celeiro do lugar, e ele não paga"""
    p = E['gente'][pid]; lid = p['lugar']
    estado.aplica(E, 'comer', [['estoque', lid, 'comida', 'soma', -1], ['pessoa', pid, 'fome', 'soma', M.REFEICAO]], onde=lid, quem=[pid], texto=f"{p['nome']} come {lar_diz(E, c)}, sem pagar")
    return f"{p['nome']} come {lar_diz(E, c)}, sem pagar (fome {E['gente'][pid]['corpo']['fome']}; {E['gente'][pid]['moedas']} de prata)"


def deita(E, pid, c):
    """(ato.dormir) a noite na casa de quem o criou, ou de quem o hospeda: a mesma cama paga de sempre, sem a prata"""
    p = E['gente'][pid]; lid = p['lugar']
    estado.aplica(E, 'dormir', [['pessoa', pid, 'marca.cama', 'poe', dict(ate=estado.agora(E) + M.CAMA_VALE, onde=lid)]], onde=lid, quem=[pid], texto=f"{p['nome']} tem cama {lar_diz(E, c)}, sem pagar")


def _hospeda(E, pid, lid, dias, de):
    """o efeito de ganhar tantos dias de cama e comida num lugar: soma ao que já tinha ali, até o teto"""
    hoje = _dia(E); H = {k: h for k in (_p(E, pid).get('marca') or {}).get('hospede') or {} for h in [_hospede(E, pid, k)] if h}
    return ['pessoa', pid, 'marca.hospede', 'poe', dict(H, **{lid: dict(ate=min(hoje + P.HOSPEDE_MAX, (H[lid]['ate'] if lid in H else hoje) + dias), de=de)})]


def aqui(E, L):
    """(turno._aqui) onde ele come e dorme sem pagar, as linhas de comer e de dormir dizem isso, no lugar do preço"""
    pid = _eu(E); c = lar(E, pid) if pid and not estado.fora(E, pid) else None
    if not c: return L
    onde = lar_diz(E, c); out = []; sem = E['lugares'][_p(E, pid)['lugar']]['estoque'].get('comida', 0) < 1      # (sem comida no lugar, nem a mãe serve o prato)
    for x in L:
        if x.startswith('**'): x = x.replace('não há cama: dorme-se no chão', 'não há cama que se pague')      # (ele tem cama: a linha de dormir diz onde)
        if x.startswith('- comer:') and sem: x = '- comer: não há comida no lugar, e ninguém serve prato; só da sua carga (`ato.py comer carga`)'
        elif x.startswith('- comer:'): x = f"- comer: sem pagar, {onde}, fome −{-M.REFEICAO} (`ato.py comer`; da sua carga: `ato.py comer carga`)"
        elif x.startswith('- dormir:'): x = f"- dormir: cama sem pagar, {onde}; cada bloco tira {-M.SONO_CAMA} de sono e de cansaço (no chão, {-M.SONO_CHAO}) e devolve PV (`ato.py dormir N`)"
        out.append(x.replace('não há cama: dorme-se no chão', 'não há cama que se alugue'))      # (a equipe, a estrada) dizia "dorme-se no chão" duas linhas acima da cama que ele tem na casa dos seus
    return out


# ---------- 6. o jornal que não tem com que pagar ----------
def _oficina(E, lid):
    """quem responde pela oficina do lugar (a boca que paga o jornal em casa): o primeiro papel de P.OFICINA que mora ali; sem nenhum, um morador"""
    M0 = _moradores(E, lid)
    return next((k for x in P.OFICINA for k in M0 if E['gente'][k].get('papel') == x), M0[0] if M0 else None)


def jornal(E, pid, lid, paga, blocos):
    """(oficio.jornal) ANTES de gastar o bloco: a oficina tem a prata do serviço de hoje? None: tem, e paga como sempre (ou a jornada de hoje acabou: o bloco é só treino, e a tela diz).
    Se falta: cada bloco sem prata se paga em cama e comida. Quem já come e dorme de graça ali, ou o lugar sem comida, só serve os blocos que a prata paga; se não paga nenhum, a recusa vem antes do bloco.
    {paga, com: os blocos que há prata, dias: de casa por bloco sem prata, de: quem hospeda ou None, blocos: até onde vai}"""
    import ato
    vagas = min(blocos, M.JORNADA - ato.jornada(E, pid))
    if not vale(E) or not _p(E, pid).get('jogador') or vagas <= 0: return None
    l = E['lugares'][lid]; tem_ = l['estoque'].get('prata', 0); com = tem_ // paga
    if com >= vagas: return None
    c = lar(E, pid); dias = max(1, round(paga / P.TROCA_DIA)); quem = _oficina(E, lid); de = quem if quem and not (c and not c.get('ate')) and l['estoque'].get('comida', 0) >= 2 * dias * vagas else None
    if de is None and not com:
        sys.exit(f"não há quem pague o serviço {estado.em(E, lid)}: o bloco vale {paga} de prata, e o caixa tem {tem_}. "
                 + (f"Cama e comida você já tem, {lar_diz(E, c)}" if c and not c.get('ate') else 'Nem comida há para pagar em casa') + '. Nada mudou (a prata volta com a feira da semana).')
    return dict(paga=paga, com=com, dias=dias, de=de, blocos=vagas if de else com, pediu=int(blocos))


def jornal_ef(E, pid, lid, tr):
    """os efeitos da paga de um bloco do jornal: a prata, enquanto há; depois, os dias de cama e comida (e o bloco na jornada do dia)"""
    import ato
    if E['lugares'][lid]['estoque'].get('prata', 0) >= tr['paga']: return ato.paga_bloco(E, pid, lid, tr['paga'])
    return [_hospeda(E, pid, lid, tr['dias'], tr['de']), ['pessoa', pid, 'marca.jornada_dia', 'poe', _dia(E)], ['pessoa', pid, 'marca.jornada', 'poe', ato.jornada(E, pid) + 1]]


def jornal_diz(E, pid, tr):
    if not tr['de']: return f" (o caixa daqui só tinha a prata de {estado.tantos(tr['com'], 'bloco')}: o resto do dia fica livre)"
    lid = _p(E, pid).get('lugar'); h = _hospede(E, pid, lid)
    return f"; o caixa daqui não tem a prata, e {_nm(E, tr['de'])} paga em cama e comida: você come e dorme sem pagar {estado.em(E, lid)} até o Dia {h['ate']}" + (f" (passados os {tr['blocos']} do dia, não há mais serviço: o resto fica livre)" if tr['pediu'] > tr['blocos'] > 1 else ' (por hoje não há mais serviço)' if tr['pediu'] > tr['blocos'] else '') if h else ''


# ---------- 1. o fio na primeira cena ----------
def _moradores(E, lid):
    """os adultos com nome que moram ali, vivos e em casa (fora o personagem e os rivais)"""
    return [k for k, g in sorted(E['gente'].items()) if isinstance(g, dict) and g.get('estado') == 'vivo' and g.get('lugar') == lid and not g.get('jogador') and not g.get('rival')
            and g.get('papel') != 'criança' and not estado.fora(E, k) and not _de_passagem(g, lid)]


def _de_passagem(g, lid):
    """(o jogador de ofício) está no lugar e não mora nele: veio de fora para um duelo, ou o contrato acabou longe de casa. (O desafiante pedia companhia para voltar à própria vila, "ficar com o filho, que mora lá")"""
    m = g.get('marca') or {}; return isinstance(m.get('duelo_casa'), dict) or isinstance(m.get('contrato'), dict) and m['contrato'].get('casa') not in (None, lid)


def _quem_lembra(E, pid, F, lid, rs):
    """quem mora onde ele nasceu e pode contar a primeira camada: ninguém da casa dele, nem do inimigo do fio; de preferência quem guarda história (tabelas_fio.LEMBRA_PAPEIS)"""
    import tabelas_fio as TF
    fam = set(_p(E, pid).get('lacos') or {}) | set(F.get('inimigos') or []); ordem = {x: i for i, x in enumerate(TF.LEMBRA_PAPEIS)}
    c = [k for k in _moradores(E, lid) if k not in fam] or [k for k in _moradores(E, lid) if k not in (F.get('inimigos') or [])]
    c.sort(key=lambda k: (ordem.get(E['gente'][k].get('papel'), 99), -(E['gente'][k].get('idade') or 0), k))
    return rs.choice(c[:3]) if c else None


def _fio_na_porta(E, pid):
    """o pedido do primeiro dia. Se quem lembra mora noutra vila, a história passa a alguém dali que a ouviu dele (a camada muda de boca, e a tela diz de quem veio)"""
    import fio, caixa
    F = fio.de(E, pid)
    if not F or F.get('abertas') or F.get('fim') or _m(E, pid).get('fio'): return None
    p = E['gente'][pid]; lid = p['lugar']; c = F['camadas'][0]; q = c.get('quem'); mais = []
    rs = estado.sorte_fixa(E, f"porta|fio|{pid}|{p['nome']}")
    if not _vivo(E, q) or _p(E, q).get('lugar') != lid or q not in _moradores(E, lid):
        novo = _quem_lembra(E, pid, F, lid, rs)
        if not novo: return None
        mais.append(['mundo', 'oculto', fio.chave(pid), 'poe', dict(F, camadas=[dict(c, quem=novo, onde=lid, ouviu=q if q in E['gente'] else None)] + F['camadas'][1:])]); q = novo
    viu, disse = rs.choice(P.RECONHECE.get(F.get('berco')) or P.RECONHECE_SEM); nome = _nm(E, q)
    xid = f"cx{((E['mundo'].get('seq') or {}).get('caixa') or 0) + 1:04d}"
    mais.append(_poe(pid, dict(_m(E, pid), fio=xid)))
    k = caixa.nova(E, q, f"um bloco da sua atenção: {viu} e disse: \"{disse}\"", _dia(E) + P.FIO_PRAZO, {a: t.format(nome=nome) for a, t in P.FIO_OPCOES.items()}, {a: [] for a in P.FIO_OPCOES}, 'b',
                   motivo='o fio do seu sangue: `fio.py ver`', mais=mais)
    if k: caixa.pergunta(E, k)
    return k


ANTES = 8          # quem conta, e quem lhe contou, têm pelo menos tantos anos a mais que o personagem: só então a história é de antes de ele nascer


def _do_fio(E, pid, xid): return _m(E, pid).get('fio') == xid
def _fecha_ef(xid, letra): return ['mundo', 'caixa', xid, 'fim', 'poe', letra]
def _aberto(E, xid): return bool(xid) and ((E['mundo'].get('caixa') or {}).get(xid) or {'fim': 1}).get('fim') is None


def ouviu(E, pid):
    """(fio.investigar, no evento da conversa) o pedido do fio na caixa se fecha: ele ouviu"""
    xid = _m(E, pid).get('fio') if vale(E) else None
    return [_fecha_ef(xid, 'a')] if _aberto(E, xid) else []


def de_quem(E, c):
    """(fio.investigar) quem conta ouviu de outro: a história diz de quem veio"""
    q = c.get('ouviu')
    if q not in E['gente']: return ''
    ia = lambda k: _p(E, k).get('idade') or 0; quando = 'que esteve aqui antes de você nascer' if min(ia(q), ia(c.get('quem'))) >= ia(estado.eu(E)) + ANTES else 'que passou por aqui há muitos anos'      # (a conferência) o elfo de 81 anos ouvia que a mulher de 45 viera antes de ele nascer
    return f" (ouviu de {_nm(E, q)}, {estado.em(E, E['gente'][q]['lugar'])}, {quando})" if E['gente'][q].get('estado') == 'vivo' and E['gente'][q].get('lugar') in E['lugares'] else f" (ouviu de {_nm(E, q)}, que já morreu)"


def _anda(E, pid, porque):
    """o relógio do inimigo anda 1, pela porta que já existe (frentes.passo: o passo faz o que faz, e deixa o sinal)"""
    import fio, frentes
    F = fio.de(E, pid) or {}; f = frentes.todas(E).get(F.get('frente')) or {}
    if not f or f.get('fim') or f.get('passo', 0) >= M.FRENTE_PASSOS: return False
    frentes.passo(E, F['frente'], porque); return True


def _fio_fecha(E, pid, xid, letra, porque=''):
    """deixou para outro dia (b), ou mandou calar (c): o pedido se fecha, a mágoa, e o relógio anda"""
    import gente
    x = E['mundo']['caixa'][xid]; q = x['de']; n = _nm(E, q)
    ef = [_fecha_ef(xid, letra)] + (gente.lembra(E, q, pid, 'mandou-me calar quando eu quis contar a história do sangue da casa', P.CALA_PESO) if letra == 'c' else [])
    estado.aplica(E, 'caixa', ef, onde=E['gente'][pid]['lugar'], quem=[pid], texto=f"o pedido {xid} ({n}): {x['opcoes'][letra]}" + (f" ({porque})" if porque else ''))
    _anda(E, pid, 'a história ficou por contar'); lid = _p(E, q).get('lugar')
    onde = estado.em(E, lid) if lid in E['lugares'] else ''
    return (f"{xid}: ficou para outro dia. {n} espera {onde}: `fio.py investigar`, 1 bloco, quando você quiser ouvir." if letra == 'b'
            else f"{xid}: {n} se calou, e guardou mágoa. Só conta depois que ela passar (um presente, um favor: `gente.py ver {q}`).") + ' Alguém ganhou tempo com isso: veja o que a rua conta.'


def _fio_responde(E, pid, xid, letra):
    import fio
    F = fio.de(E, pid) or {}
    if F.get('abertas'): estado.aplica(E, 'caixa', [_fecha_ef(xid, 'a')], quem=[pid], texto=f'o pedido {xid}: ele já ouviu'); return f'{xid}: essa história você já ouviu (`fio.py ver`).'
    if letra == 'a': return '\n'.join(fio.investigar(E, pid))      # (o fecho do pedido vai no evento da conversa: ouviu())
    return _fio_fecha(E, pid, xid, letra)


def _fio_dia(E, pid):
    """(a virada) o pedido do fio que perdeu a razão se fecha sozinho: ele já ouviu por outra porta, ou quem ia contar morreu"""
    import fio
    xid = _m(E, pid).get('fio')
    if not _aberto(E, xid): return
    F = fio.de(E, pid) or {}; q = E['mundo']['caixa'][xid]['de']
    if F.get('abertas') or F.get('fim') or not F: estado.aplica(E, 'caixa', [_fecha_ef(xid, 'a')], quem=[pid], texto=f'o pedido {xid}: ele já ouviu')
    elif not _vivo(E, q): estado.aplica(E, 'caixa', [_fecha_ef(xid, 'b')], quem=[pid], texto=f"o pedido {xid}: {_nm(E, q)} morreu antes de contar")


def sinal(E, f, k, ja=()):
    """(frentes.passo, do fio) o que a rua conta quando o relógio do inimigo anda: uma notícia onde o personagem mora, sem número e sem o nome dele"""
    import noticias
    pid = f.get('fio')
    if not vale(E) or not _vivo(E, pid) or not _p(E, pid).get('jogador'): return []
    fr = P.SINAL[max(1, min(k, max(P.SINAL)))]; rs = estado.sorte_fixa(E, f'porta|sinal|{pid}|{k}|{_dia(E)}')
    return noticias.nova(E, E['gente'][pid]['lugar'], rs.choice(fr).format(nome=_nm(E, pid)), 2, ('fio',), ja=ja)


# ---------- a caixa: o que é da porta (caixa.responde e caixa.vence perguntam antes) ----------
def em_dia(E, xid=None):
    """(a virada; turno.fecha) a pergunta do pedido da caixa que já se resolveu sai das abertas: não se pergunta ao jogador o que já passou. (fala.caixa, com `xid`) e a do que se negociou diz a
    paga e o prazo novos"""
    import caixa
    if not vale(E) or estado.luta_aberta(E): return
    dos_mortos(E); C = E['mundo'].get('caixa') or {}; t = E['turno']
    t['perguntas'] = [q for q in t['perguntas'] if q.get('caixa') not in C or _aberto(E, q['caixa'])]
    for q in t['perguntas']:
        if xid and q.get('caixa') == xid: x = C[q['caixa']]; q.update(texto=caixa._pergunta_diz(E, q['caixa'], x), opcoes=dict(x['opcoes']))


def dela(E, xid):
    """o pedido da caixa é da porta? (o do fio, ou o de quem bateu)"""
    k = _eu(E); m = _m(E, k) if k else {}
    return bool(m) and (m.get('fio') == xid or (m.get('L') or {}).get('xid') == xid) or bool(vale(E) and _de_morto(E, xid))


def _de_morto(E, xid):
    """o pedido foi feito a um personagem que já morreu? (o id dele, ou None)"""
    return next((k for k, p in E['gente'].items() if isinstance(p, dict) and p.get('estado') == 'morto' and _m(E, k) and (_m(E, k).get('fio') == xid or (_m(E, k).get('L') or {}).get('xid') == xid)), None)


def dos_mortos(E):
    """o que ficou aberto com o personagem que morreu acaba sem ele: o pedido de quem bateu (quem se perdeu não fica no mato, a febre não fica para sempre), o do fio, quem foi à feira volta, e as
    missões de perto postas para a mão dele saem do quadro (a conta da briga era a dele)"""
    import batida, missoes
    if not vale(E): return
    for k in [k for k, p in E['gente'].items() if isinstance(p, dict) and p.get('estado') == 'morto' and _m(E, k)]:
        batida.do_morto(E, k); xid = _m(E, k).get('fio')
        if _aberto(E, xid): estado.aplica(E, 'caixa', [_fecha_ef(xid, 'b')], texto=f'o pedido {xid}: {_nm(E, k)} morreu antes de ouvir')
        velhas = [i for i, m in missoes.todas(E).items() if m.get('perto') and m.get('para') == k and m['estado'] == 'aberta']
        if velhas: estado.aplica(E, 'missao', [['mundo', 'missoes', i, 'estado', 'poe', 'venceu'] for i in velhas], texto=f"saem do quadro as missões que esperavam {_nm(E, k)}")


def responde(E, xid, letra):
    k = _eu(E); d = _de_morto(E, xid)
    if d: dos_mortos(E); return f'{xid}: quem batia chamava por {_nm(E, d)}, que morreu. Já não há o que responder.'
    if _do_fio(E, k, xid): return _fio_responde(E, k, xid, letra)
    import batida; return batida.responde(E, k, xid, letra)


def vence(E, xid, porque, letra=''):
    """`letra`: a que o jogador já tinha dito, e o Mestre não cumpriu (caixa.dita); sem ela, vale o padrão. A história do fio não corre numa virada: fica para outro dia"""
    k = _eu(E)
    if _de_morto(E, xid): dos_mortos(E); return
    if _do_fio(E, k, xid): return _fio_fecha(E, k, xid, 'b', porque)
    import batida; return batida.responde(E, k, xid, letra or E['mundo']['caixa'][xid]['padrao'], porque)


def brecha(E, pid, xid, letra):
    """(unica_gente, a Brecha do mercador) o pedido da porta dito não sem o custo: (os efeitos a mais, quantas perdas ficaram de fora), ou None se não é da porta. O que se aceita não tem brecha: recusa antes do dado"""
    if not dela(E, xid): return None
    if not _aberto(E, xid): sys.exit('esse pedido já se resolveu. Nada mudou.')
    if _de_morto(E, xid): sys.exit(f'quem pediu chamava por {_nm(E, _de_morto(E, xid))}, que morreu. Nada mudou.')
    if _do_fio(E, pid, xid):
        if letra == 'a': sys.exit('ouvir não tem custo de que fugir: a brecha é para "outro dia" ou "mandar calar". Nada mudou.')
        return [], 1 if letra == 'b' else 2                 # (b) quem não quer essa história contada não ganha tempo; (c) e quem ia contar não guarda mágoa
    if letra != 'c': sys.exit('aceitar não tem custo de que fugir: a brecha é para dizer não. Nada mudou.')
    import batida; return batida.sem_culpa(E, pid), 1


def negocia(E, xid, o_que, degrau):
    """(fala._caixa_pedido) o pedido de quem bateu à porta, negociado pelo mesmo teste de fala: (degrau, o que muda, os efeitos). None: não é um deles (o do fio só tem prazo, e vai pelo caminho de sempre)"""
    k = _eu(E)
    if _de_morto(E, xid): sys.exit(f'quem pediu chamava por {_nm(E, _de_morto(E, xid))}, que morreu. Nada mudou.')
    if not dela(E, xid) or _do_fio(E, k, xid): return None
    import batida; return batida.negocia(E, k, xid, o_que, degrau)


# ---------- 2. o quadro de perto ----------
def a_um_dia(E, lid, ate=None):
    """{lugar de povo: blocos de estrada aberta} a até um dia daqui (o próprio, 0)"""
    import regiao
    ate = P.PERTO_BLOCOS if ate is None else ate; G = regiao.grafo(E); d = {lid: 0}; fila = [(0, lid)]
    while fila:
        c, x = heapq.heappop(fila)
        if c > d.get(x, 99): continue
        for y, _, bl, ab in G.get(x, []):
            n = c + bl
            if ab and n <= ate and n < d.get(y, 99): d[y] = n; heapq.heappush(fila, (n, y))
    return d


def matos(E, lid):
    """os ermos encostados neste lugar, a até ALVO_BLOCOS de ida, do mais perto ao mais longe"""
    import caca
    return sorted((e for e in caca.ermos(E, lid) if caca.longe(E, e) <= P.ALVO_BLOCOS), key=lambda e: (caca.longe(E, e), E['lugares'][e].get('perigo', 1), e))


def _conta(E, pid, esp, n):
    """a chance pela conta de sempre (conta.chance), barata: serve à missão que outro pôs no quadro, e poupa a medida da fera sem esperança"""
    import conta, bichos
    try: return conta.chance([inteiro(E, pid)], bichos.bando(esp, estado.sorte_fixa(E, f'porta|bando|{esp}'), n=n))
    except (SystemExit, KeyError, ValueError, ZeroDivisionError): return 0.0


def _fere(p):
    """o feitiço de ferir que esta pessoa sabe, ou None"""
    import tabelas_magia as TM
    return next((x for x in p.get('feiticos') or [] if (TM.FEITICOS.get(x) or {}).get('tipo') == 'dano' and 'dado_outro' not in TM.FEITICOS[x]), None)      # (o castigo da fé só fere o maldito)


def ordem_simples(p):
    """a ordem mais simples de quem o jogador comanda, e que fica valendo: lançar o feitiço de ferir que ele sabe; quem não sabe nenhum, atacar"""
    f = _fere(p); return f'lancar {f} sempre' if f else 'atacar'


def so_faz(p): f = _fere(p); return f'só lançando {f}' if f else 'só atacando'      # a mesma ordem, em palavras: é com ela que a conta da tela foi medida


def abre(A, B, surpresa=None, cena=None, eu=0):
    """a luta medida abre como a do jogo: o primeiro de A é o personagem, comandado, com a ordem mais simples (quem o jogador comanda não foge nem se rende pelo dado)"""
    import copy, luta
    A = [dict(copy.deepcopy(x), **({'controla': True} if i == eu else {})) for i, x in enumerate(A)]; c = dict(cena or dict(surpresa=surpresa)); q = c.pop('ceu', None); S = luta.nova(A, copy.deepcopy(B), quieto=True, **c); q and __import__('ceu').abre(S, dict(q)); o = ordem_simples(A[eu])
    if o != 'atacar':
        try: luta.ordem(S, f"{A[eu]['nome']}: {o}")
        except SystemExit: pass                              # (sem foco ou sem Mana para isso: ataca)
    return S


def mede(E, A, B, basta=0, risco=1, k=None, cena=None, cego=False, eu=0):
    """k lutas de verdade do lado A contra o B, com um dado à parte (o da luta do jogo não anda), o primeiro de A comandado e só atacando: (vence, morre alguém de A, morre o primeiro de A).
    Para cedo quando já não chega a `basta` de vitória, ou quando o primeiro já morreu mais que `risco` (e, depois de oito, quando está longe demais dos dois para chegar lá)"""
    import luta
    k = k or P.MEDE; guarda = luta.D; luta.semente(31); v = m = m1 = n = 0; folga = lambda q: 2.6 * (n * q * (1 - q)) ** 0.5
    try:
        while n < k and v + k - n >= basta * k and m1 <= risco * k and (n < 8 or (v >= basta * n - folga(basta) and m1 <= risco * n + folga(risco))):
            S = abre(A, B, cena=cena, eu=eu); S = __import__('leitura').esquece(S) if cego else S; luta.corre(S, interativo=False); foi = [f['estado'] == 'morto' for f in S['L'] if f['lado'] == 'A']; n += 1
            v += S['fim'] == 'A'; m += any(foi); m1 += next((f['estado'] == 'morto' for f in S['L'] if f['lado'] == 'A' and f['nome'] == A[eu]['nome']), False)
    finally: luta.D = guarda
    return v / n, m / n, m1 / n


def _ceu_dela(E, pid, inicio, tempo):
    """o céu da luta que ele abriria agora a céu aberto, como o ceu.na_luta o põe (com o improviso que estiver de pé), sem gastar nada: escreve em `tempo` e devolve o registro, ou None"""
    import ceu
    if not ceu.vale(E) or not ceu.aberto(E, estado.onde(E, pid)): return None
    q, _, _, imp = ceu._da_luta(E, pid)
    if imp == 'luz' and 'escuro' in tempo: tempo.remove('escuro')
    return ceu.registro(q or 'limpo', ceu._bloco(E, pid) % M.BLOCOS_DIA, ceu._longe(dict(inicio=inicio)), tempo)


def conta_do_encontro(E, pid, B, com=(), inicio='perto', surpresa=None, lugar=None, tempo=None, passagem=None, chefe=False, aberto=False, ordem=None):
    """(o jogador de guerra) A CONTA DO ENCONTRO, dita antes de ele escolher (a caça, a estrada, a masmorra): de cada 100 lutas como esta, com o corpo de agora e só atacando, em quantas ele vence e em
    quantas morre, medida em P.MEDE_ENCONTRO lutas do próprio motor, com outro dado (o da luta do jogo não anda). Dois personagens morreram para as ratazanas, e a tela só dizia "perigo de morte para quem está
    sozinho". Com `passagem` (o lugar da boca do corredor), a conta de esperar ali também. O que o chefe esconde a conta não sabe, e diz (leitura.esquece). Cala com a leitura desligada (os bancos que jogam muitas lutas) e quando a conta não se faz"""
    import leitura, copy
    p = _p(E, pid); ids = [c for c in ordem or [pid, *(c for c in com if c != pid)] if E['gente'].get(c, {}).get('estado') == 'vivo']; i = ids.index(pid) if pid in ids else 0      # (na masmorra, a ordem de marcha diz quem fica na frente na boca)
    if not (leitura.LIGADA and (E.get('mundo') or {}).get('meta') and B and p.get('estado') == 'vivo'): return ''
    try:
        tempo = list(tempo or []); ceu_ = _ceu_dela(E, pid, inicio, tempo) if aberto else None
        with leitura.guardado():
            A = [estado.lutador(E, k, **({'linha': 'trás'} if ordem and __import__('masmorra')._de_tras(E, k) else {})) for k in ids]; v, m, eu = mede(E, A, copy.deepcopy(B), k=P.MEDE_ENCONTRO, cena=dict(inicio=inicio, surpresa=surpresa, lugar=lugar, tempo=tempo, ceu=ceu_), cego=chefe, eu=i); boca = mede(E, A, copy.deepcopy(B), k=P.MEDE_ENCONTRO, cena=dict(inicio='perto', lugar=passagem, tempo=tempo), cego=chefe, eu=i) if passagem else None
    except (SystemExit, KeyError, ValueError, TypeError, ZeroDivisionError, StopIteration, AttributeError): return ''
    so = len(ids) == 1; diz = lambda x: f"{'você vence' if so else 'vocês vencem'} {cem(x[0])} e {'morre' if so else 'você morre'} em {cem(x[2])}" + (f" (alguém dos seus, em {cem(x[1])})" if not so and x[1] > x[2] else '')
    return (f"A CONTA, com o corpo de agora e {so_faz(p)}: de cada 100 lutas como esta, {diz((v, m, eu))}" + (f"; na `passagem`, {diz(boca)}" if boca else '') + (' (sem contar o que o chefe esconde).' if chefe else '.')
            + (' É BRIGA DE MORTE.' if min(eu, boca[2] if boca else 1) >= P.ENCONTRO_MORTE else ''))


def conta_curta(E, pid, B):
    """(o jogador de guerra; masmorra.costuma_morar) a pessoa sozinha, com o corpo descansado e só atacando, contra este bando: (em quantas de 100 vence, em quantas morre), ou None"""
    import leitura
    if not (leitura.LIGADA and (E.get('mundo') or {}).get('meta')): return None
    v, _, m = mede(E, [inteiro(E, pid)], B, k=P.MEDE_ENCONTRO // 2); return cem(v), cem(m)


def mede_caca(A, B, rastro, basta=0, risco=1, k=None, semente=31):
    """k encontros inteiros de caçada, como o jogo os abre: a fera achada pelo rastro perde o primeiro turno; a que foge ferida se segue na hora (`caca.py sangue`, com a chance de `rastro`, uma por
    perseguição), e cada um volta à luta com o PV, as feridas e a Mana que tinha. Devolve (em quantos o bando inteiro cai, em quantos ele morre, em quantos cai ao menos uma e ele sai vivo); para cedo como o `mede`"""
    import luta, random
    k = k or P.MEDE; guarda = luta.D; luta.semente(semente); r = random.Random(semente); v = m = u = n = 0; folga = lambda q: 2.6 * (n * q * (1 - q)) ** 0.5
    try:
        while n < k and v + k - n >= basta * k and m <= risco * k and (n < 8 or (v >= basta * n - folga(basta) and m <= risco * n + folga(risco))):
            a, b, vez, uma = A, B, 0, False; n += 1
            while True:
                S = abre([a], b, 'B'); luta.corre(S, interativo=False); f = next(x for x in S['L'] if x['lado'] == 'A'); foge = [x for x in S['L'] if x['lado'] == 'B' and x['estado'] == 'fugiu']; m += f['estado'] == 'morto'
                uma = f['estado'] != 'morto' and (uma or S['fim'] == 'A' and any(x['estado'] in ('morto', 'caido') for x in S['L'] if x['lado'] == 'B'))
                if S['fim'] != 'A' or not foge: v += S['fim'] == 'A'; break
                if any(not x['feridas'] for x in foge) or r.random() >= rastro[min(vez, len(rastro) - 1)]: break      # a que foge inteira, ou cujo rastro se perde, não conta
                vez += 1; a = dict(a, pv=f['pv'], feridas=[list(x) for x in f['feridas']], **({'mana': f['mana']} if 'mana' in a and isinstance(f.get('mana'), int) else {})); b = [dict(q, pv=x['pv'], feridas=[list(y) for y in x['feridas']]) for q, x in zip(B, foge)]
            u += uma
    finally: luta.D = guarda
    return v / n, m / n, u / n


def _rastro(E, pid, esp):
    """a chance de seguir o sangue da fera que fugiu ferida (a conta do caca.sangue, com o corpo descansado e o mato cheio), na primeira perseguição, na segunda..."""
    import caca, arvore, povos, talento, unica_oficio, tabelas_caca as K
    p = _p(E, pid); v = p['atributos']['Percepção']; mais = caca.mao(p) + arvore.mod(p, 'rastro') + povos.mod(p, 'rastro') + talento.dom_visto(p, 'caça') + unica_oficio.rastro(E, p, escuro=False, alvo=esp, sangue=True, ermo=None)
    return tuple(round(T.chance_teste(T.cd(K.RASTRO_BASE) + K.arisco(esp) - K.SANGUE + K.SANGUE_ESFRIA * x - T.bonus(v) - mais, v), 3) for x in range(4))


def inteiro(E, k):
    """o lutador descansado, sem ferida e com a Mana cheia: o que está "ao alcance" não depende do cansaço de hoje (o prazo é de dias)"""
    p = E['gente'][k]; q = dict(p, pv=estado.pv_max(p), feridas=[], corpo=dict(fome=0, sono=0, cansaco=0)); q.update({'mana': estado.mana_max(p)} if isinstance(p.get('mana'), int) else {})
    return estado.lutador(dict(E, gente={**E['gente'], k: q}), k)


_MEDIDA = {}      # (o lutador inteiro, a fera, quantas) -> (em quantas caem todas, em quantas ele morre, em quantas cai ao menos uma): a mesma pessoa com as mesmas peças não se mede duas vezes no mesmo comando


def _contra(E, pid, esp, n, basta=0, risco=1):
    """(em quantos encontros ele derruba todas, em quantos ele morre, em quantos derruba ao menos uma) contra tantas desta fera, sozinho, descansado, de dia, só atacando, com as peças de agora e indo atrás do sangue da que foge:
    medido em lutas de verdade"""
    import bichos, json
    A = inteiro(E, pid); r = _rastro(E, pid, esp); k = (json.dumps(A, sort_keys=True, default=str), r, esp, n, basta, risco)
    if k not in _MEDIDA: _MEDIDA[k] = mede_caca(A, bichos.bando(esp, estado.sorte_fixa(E, f'porta|bando|{esp}'), n=n), r, basta, risco)
    return _MEDIDA[k]


def fera(E, pid, esp, memo=None):
    """(a chance de derrubar, a de morrer) contra o menor bando desta fera: é com esse que ele escolhe brigar; o bando maior, ele deixa passar. A fera que o mata mais que P.MORRE das vezes, ou
    mais que P.MORRE_TODO até a primeira cair, fica abaixo do alcance, por mais que ele derrube as outras"""
    if memo is not None and esp in memo: return memo[esp]
    n = estado.especie(esp)['bando'][0]; c, m = _conta(E, pid, esp, n), 1.0
    if c >= 0.12:
        c, m, _ = _contra(E, pid, esp, n, P.ALCANCE, P.MORRE)
        if m > P.MORRE or _todo(c, m) > P.MORRE_TODO: c = min(c, P.ALCANCE - 0.01)
    if memo is not None: memo[esp] = (c, m)
    return c, m


def chance_fera(E, pid, esp, memo=None): return fera(E, pid, esp, memo)[0]


def _todo(c, m, bandos=1): return 1 - (1 - m) ** (bandos / max(c, 0.01))      # a chance de ele morrer até derrubar tantos bandos, contados os encontros em que a fera escapa


def cabecas(E, pid, esp, de, ate, memo=None):
    """quantas cabeças desta fera se pedem a ele: `ate`, ou menos (nunca menos que `de`), até o risco do pedido inteiro, uma briga com o menor bando de cada vez, caber em P.MORRE_TODO"""
    b = estado.especie(esp)['bando'][0]; c, m = fera(E, pid, esp, memo); n = ate
    while n > de and _todo(c, m, -(-n // b)) > P.MORRE_TODO: n -= 1
    return n


def cem(x): return max(1, min(99, round(100 * x)))      # de cada 100: luta nenhuma é certa, nem para vencer nem para morrer


def briga(esp, c, m, n=None, so='só atacando'):
    """a conta da briga, em palavras: `contra uma, de dia, só atacando e indo atrás do sangue, você a derruba em 94 de 100 e morre em 3`"""
    e = estado.especie(esp); n = n or e['bando'][0]; return f"contra {('um' if e['artigo'] == 'o' else 'uma') if n == 1 else n}, de dia, {so} e indo atrás do sangue, você {_derruba(esp, n)} em {cem(c)} de 100 e morre em {cem(m)}"


def _derruba(esp, n): o = estado.especie(esp)['artigo']; return f'{o} derruba' if n == 1 else f'derruba {o}s {n}'


def aviso(E, pid, esp, ms=None):
    """(missoes.toma; a fera que lhe pedem) a conta antes de sair: contra o menor bando, e contra o maior que aparece. A quem leva alguma coisa, a hora de sair"""
    if (ms or {}).get('leva'): return P.LEVA_AVISO if not _veio(E, ms) else f"{_nm(E, ms['de'])} está aqui hoje: entregue antes que se vá."
    a, b = estado.especie(esp)['bando'][:2]; c, m, _ = _contra(E, pid, esp, a); p = _p(E, pid); o = ordem_simples(p); ele = estado.especie(esp)['artigo'] == 'o'; diz = f"Descansado, {briga(esp, c, m, so=so_faz(p))}"
    if b > a: _, m2, u = _contra(E, pid, esp, b); diz += f"; contra {b}, derruba ao menos {'um' if ele else 'uma'} em {cem(u)} e morre em {cem(m2)}. O bando que não serve, `caca.py deixar`"
    if o != 'atacar': diz += f". A ordem é `caca.py luta \"{p['nome']}: {o}\"`, em cada luta: sem ela, você bate com a mão"
    return f"{diz}. {'O' if ele else 'A'} que foge não conta: se vai {'ferido' if ele else 'ferida'}, `caca.py sangue` segue o rastro na hora, sem gastar bloco. No escuro é pior; quem usa as habilidades, e não só `{o}`, costuma sair-se melhor."


def _ha_fera(E, er, esp, n):
    import caca, tabelas_bichos as TB
    return esp in TB.ESPECIES and esp in P.CACA and caca.bichos_de(E, er).get(esp, 0) >= n


def alcanca(E, pid, m, lid):
    """esta missão, neste quadro, é para a mão dele hoje? A caça que ele vence num mato encostado, com bicho que chegue; o que se colhe num mato encostado, com matéria que chegue"""
    import caca, regiao
    if m.get('leva'): return m.get('para') == pid and _vivo(E, m['de']) and _p(E, m['de']).get('lugar') in [lid] + [o for _, o in regiao.estradas(E, lid, abertas=True)]      # (lid: quem ia receber veio por ali naquele dia)
    if m['tipo'] == 'caça':
        er = m.get('ermo') or next((e for e in matos(E, lid) if caca.bichos_de(E, e).get(m['alvo'], 0) >= m['n']), None)
        return er in matos(E, lid) and _ha_fera(E, er, m['alvo'], m['n']) and (m.get('para') == pid or _conta(E, pid, m['alvo'], estado.especie(m['alvo'])['bando'][0]) >= P.ALCANCE_CONTA)
    if m['tipo'] == 'entrega' and M.le_materia(m['alvo'])[1] == 0:
        return any(caca.coleta_de(E, e).get(m['alvo'], 0) >= m['n'] for e in ([m['ermo']] if m.get('ermo') in E['lugares'] else matos(E, lid)))
    return False


def _paga_quem(E, lid, pid, quer, papeis, rs, foi=None):
    """quem paga: um morador com a bolsa (de preferência do papel que tem motivo, e não o da última vez), que não detesta o personagem; senão, a loja do lugar; senão, None (a paga é em casa, matéria ou ensino)"""
    import gente
    c = [k for k in _moradores(E, lid) if int(E['gente'][k]['moedas'] * P.BOLSA) >= quer and k not in (_p(E, pid).get('lacos') or {}) and gente.opiniao(E, k, pid)[0] >= -2]; c = [k for k in c if k not in (foi or ())] or c
    do_papel = [k for k in c if E['gente'][k].get('papel') in papeis]
    if do_papel: return min(rs.sample(do_papel, min(3, len(do_papel))), key=lambda k: papeis.index(E['gente'][k]['papel']))
    if c: return rs.choice(c)
    return lid if int(E['lugares'][lid]['estoque'].get('prata', 0) * P.BOLSA) >= quer else None


def _troca(E, lid, pid, quer, papeis, rs):
    """a paga de quem não tem prata: cama e comida por uns dias, matéria do estoque, ou ensino. (quem pede, {k, ...}), ou (None, None)"""
    import mercado
    M0 = [k for k in _moradores(E, lid) if k not in (_p(E, pid).get('lacos') or {})] or _moradores(E, lid)
    if not M0: return None, None
    est = E['lugares'][lid]['estoque']; ops = []; quem = next((k for x in papeis for k in M0 if E['gente'][k].get('papel') == x), rs.choice(M0))
    dias = max(P.TROCA_DIAS[0], min(P.TROCA_DIAS[1], round(quer / P.TROCA_DIA)))
    if est.get('comida', 0) >= 20 * dias and not lar(E, pid, lid): ops.append((quem, dict(k='casa', dias=dias)))
    mm = _p(E, pid).get('maestria') or {}
    for b in dict.fromkeys([P.TROCA_MATERIA[k] for k in sorted(mm, key=lambda k: (-(mm[k] or 0), k)) if mm[k] and k in P.TROCA_MATERIA] + list(P.TROCA_ORDEM)):
        n = max(1, round(quer / max(1, mercado.preco(E, lid, b))))
        if est.get(b, 0) >= 3 * n: ops.append((quem, dict(k='materia', bem=b, n=n))); break
    sabe = {k for k, v in mm.items() if v}
    mestres = [(k, x) for k in M0 for x, v in sorted((E['gente'][k].get('maestria') or {}).items()) if isinstance(v, int) and v >= P.ENSINO_MAO and x in sabe and v > mm.get(x, 0)]
    if mestres: k, x = rs.choice(mestres); ops.append((k, dict(k='ensino', arte=x, n=max(2, round(quer / P.ENSINO_BLOCO)))))
    return rs.choice(ops) if ops else (None, None)


def torta(m):
    """(estado: a forma da missão) o que a porta põe a mais numa missão, e que quebraria a mesa se viesse torto: a frase do erro, ou None"""
    b, t = m.get('briga'), m.get('troca'); inteiro_ = lambda x: isinstance(x, int) and not isinstance(x, bool) and x > 0
    if b is not None and not (isinstance(b, list) and len(b) == 2 and all(isinstance(x, (int, float)) and not isinstance(x, bool) and 0 <= x <= 1 for x in b)): return 'a conta da briga são duas frações: em quantas ele vence e em quantas morre'
    if t is not None and not (isinstance(t, dict) and (t.get('k') == 'casa' and inteiro_(t.get('dias')) or t.get('k') == 'materia' and isinstance(t.get('bem'), str) and estado.bem_conhecido(t['bem']) and inteiro_(t.get('n'))
                                                      or t.get('k') == 'ensino' and isinstance(t.get('arte'), str) and inteiro_(t.get('n')))): return 'a paga sem prata é casa (dias), matéria (bem e quantas) ou ensino (a arte e os blocos)'
    return None


def paga_diz(E, m, paga=None):
    """a paga de uma missão, em palavras (missoes: a mesa, o tomar e o entregar)"""
    t = m.get('troca')
    if not isinstance(t, dict): return f"{m['paga'] if paga is None else paga} de prata" + (', de quem recebe' if m.get('leva') and paga is None else '')
    if t['k'] == 'casa': return f"cama e comida por {estado.tantos(t['dias'], 'dia')}"
    if t['k'] == 'materia': return f"{t['n']} de {estado.nome_bem(t['bem'])}"
    return f"ensino ({estado.tantos(t['n'], 'bloco')} de {t['arte']} com {_nm(E, m['de'])})"


def fama(E, m, pid):
    """(missoes.cumpre, missoes.entrega) a fama de cumprir esta missão: a de sempre. A de perto só a dá a quem ainda não tem nome (P.PERTO_FAMA); e a Jura do Nome Calado não tem nenhuma"""
    import dons, tabelas_regiao as R
    return 0 if dons.calado(E, pid) or (m.get('perto') and (_p(E, pid).get('fama') or 0) >= P.PERTO_FAMA) else R.MISSAO_FAMA[m['tipo']]


def fama_diz(E, m, pid):
    import dons
    n = fama(E, m, pid); return f'fama +{n}' if n else 'sem fama' + ('' if dons.calado(E, pid) else f' (a do quadro de perto para em {P.PERTO_FAMA}: o seu nome já passou disso)')


def paga_ef(E, m, pid):
    """(missoes.cumpre) o que a missão sem prata dá: a hospedagem, a matéria que sai do estoque do lugar (o que houver), ou os blocos de ensino (se quem ensina ainda vive). E, na caça e na
    colheita, a conta do que já se pagou (`serve`)"""
    t = m.get('troca'); ef = [_poe(pid, pago(E, pid, m['alvo'], m['n'], m.get('ev0', 0)))] if vale(E) and _m(E, pid) and (m.get('tipo') == 'caça' or m.get('colhe')) else []
    if m.get('leva') and m.get('com') in E['gente']: import gente; ef += gente.lembra(E, m['com'], pid, f"entregou o que eu lhe confiei ({m['alvo']})", P.LEVA_SOUBE)
    if not isinstance(t, dict): return ef
    if t['k'] == 'casa': return ef + [_hospeda(E, pid, m['onde'], t['dias'], m['de'])]
    if t['k'] == 'materia':
        n = min(t['n'], int(E['lugares'][m['onde']]['estoque'].get(t['bem'], 0)))
        return ef + ([['estoque', m['onde'], t['bem'], 'soma', -n], ['pessoa', pid, 'carga.' + t['bem'], 'soma', n]] if n > 0 else [])
    return ef + ([['pessoa', pid, 'treino.' + t['arte'], 'soma', t['n']]] if _vivo(E, m['de']) else [])


def porque(E, m, lid=None):
    """(missoes.mesa) o porquê da missão de perto e a conta da briga; e, na que veio do quadro de outra vila, de onde ela é"""
    t = '' if not m.get('leva') else 'está aqui hoje' if _veio(E, m) else _caminho(E, m)
    if m['tipo'] == 'limpar' and E['lugares'].get(m.get('alvo'), {}).get('molde'): t = 'são muitas salas, e quem conhece não vai só: o que costuma morar lá, e a conta, `masmorra.py ver`' + next((f' {estado.em(E, k)}' for k in sorted(encostadas(E, m['alvo'])) if lid and m['alvo'] not in __import__('masmorra').masmorras(E, lid)), '')      # (o jogador de guerra) a mais cara do quadro não dizia palavra do perigo
    return (f" · {m['porque']}" if m.get('porque') else '') + (f" · {t}" if t else '') + (f" · {briga(m['alvo'], *m['briga'], so=so_faz(_p(E, m.get('para'))))}" if m.get('briga') else '') + (f" · posta {estado.em(E, m['onde'])}" if lid and m['onde'] != lid else '')


def _caminho(E, m):
    """o caminho de quem leva alguma coisa, de onde o personagem está: quantos blocos de estrada, e o perigo dela. '' se dali não há estrada direta e aberta"""
    import regiao
    la, eu = _p(E, m['de']).get('lugar'), _p(E, _eu(E)).get('lugar'); e = next((e for e, o in regiao.estradas(E, eu, abertas=True) if o == la), None) if eu in E['lugares'] else None
    return estrada_diz(E, e) if e else ''


def estrada_diz(E, e):
    """quantos blocos tem a estrada, e o perigo dela nas palavras da mesa: "3 blocos de estrada tranquila\""""
    import regiao
    return f"{estado.tantos(E['lugares'][e]['longe'], 'bloco')} de estrada {regiao.perigo_diz(E, e)}"


def como(E, m):
    """(missoes: o tomar e a mesa) o comando da missão de perto: onde se vai, e atrás de quê"""
    if m.get('leva'): t = _caminho(E, m); return f" · `viagem.py ir {_p(E, m['de']).get('lugar')}` ({t})" if t else ''
    if not m.get('perto') or m.get('ermo') not in E['lugares']: return ''
    return f" · `caca.py sair {m['ermo']} alvo={m['alvo']}`" if m['tipo'] == 'caça' else f" · `caca.py coletar {m['alvo']} {m['ermo']}`"


def _candidatas(E, pid, lid, memo):
    """o que dá para pedir neste lugar a quem tem a mão dele: ([caça], [colheita]), cada uma (peso, tipo, mato, alvo, (de, a), paga por unidade, papéis, porquês)"""
    import caca
    c = []; k = []; L = _m(E, pid).get('L') or {}; ja = L.get('esp') if L.get('mod') == 'fera' else None      # a fera que alguém já lhe pediu não vai também ao quadro: o mesmo bicho não se paga duas vezes
    for er in matos(E, lid):
        for esp, (nn, pg, pq) in P.CACA.items():
            if esp != ja and _ha_fera(E, er, esp, nn[1]) and chance_fera(E, pid, esp, memo) >= P.ALCANCE: c.append((estado.especie(esp)['nivel'], 'caça', er, esp, nn, pg, P.CACA_PAPEIS, pq))
        for bem, (nn, pg, papeis, pq) in P.COLHE.items():
            if caca.coleta_de(E, er).get(bem, 0) < nn[1] * P.COLHE_FOLGA: continue
            ch, rende = caca.coleta_conta(E, pid, er, bem); k.append((round(ch, 3), 'entrega', er, bem, (nn[0], max(nn[0], min(nn[1], round(rende * P.COLHE_BLOCOS)))), pg, papeis, pq))
    return c, [x for x in k if x[0] >= P.COLHE_ALCANCE] or sorted(k, key=lambda x: (-x[0], x[2], x[3]))[:1]


def _pq(E, pqs, rs):
    """um porquê que nenhuma missão de perto ainda no livro usou, nem quem bateu à porta (o jogador de guerra: a mesma casca roída vinha da porta e, no outro dia, do quadro); se todos já saíram, o que saiu há mais tempo"""
    import missoes
    ja = {m.get('porque'): (m.get('desde') or 0, k) for k, m in sorted(missoes.todas(E).items(), key=lambda x: (x[1].get('desde') or 0, x[0]))}
    for k, x in ((E.get('mundo') or {}).get('caixa') or {}).items(): ja.update({y: max(ja.get(y, (0, '')), (x.get('desde') or 0, k)) for y in pqs if y in str(x.get('pede'))})
    novos = [x for x in pqs if x not in ja]; return rs.choice(novos) if novos else min(pqs, key=lambda x: ja[x])


def risco(E, e):
    """a chance de topar com alguma coisa numa estrada, só de ida e de dia: a conta do `viagem._chance` (do Mestre)"""
    import tabelas_regiao as R
    l = E['lugares'][e]; return 1 - (1 - R.VIAGEM['base'].get(l.get('perigo', 1), 0.03) - l.get('bando', 0) * R.VIAGEM['por_bando']) ** l.get('longe', 3)


def _leva(E, pid, lid, fora, rs):
    """o que ficou aqui com alguém e é de quem mora na vila vizinha, a até P.LEVA_BLOCOS de estrada aberta (de preferência gente dos seus): quem recebe paga, lá. A missão, ou None"""
    import gente, missoes, regiao
    vila = {o: E['lugares'][e] for e, o in regiao.estradas(E, lid, abertas=True) if regiao.povoado(E, o) and E['lugares'][e].get('longe', 3) <= P.LEVA_BLOCOS and risco(E, e) <= P.LEVA_RISCO}; dele = set(_p(E, pid).get('lacos') or {}); aqui_ = [k for k in _moradores(E, lid) if k not in dele]
    la = {a: max(P.LEVA_MIN, P.LEVA_PAGA.get(l.get('perigo', 1), 3) * l.get('longe', 3)) for o, l in sorted(vila.items()) for a in _moradores(E, o) if a not in dele and gente.opiniao(E, a, pid)[0] >= -2}; la = {a: v for a, v in la.items() if int(E['gente'][a]['moedas'] * P.BOLSA) >= v}
    pares = [(k, a) for k in aqui_ for a in sorted(_p(E, k).get('lacos') or {}) if a in la] or ([(rs.choice(aqui_), a) for a in la] if aqui_ else [])
    if not pares: return None
    ja = {m['alvo']: k for k, m in sorted(missoes.todas(E).items()) if m.get('leva')}; L = [x for x in P.LEVA if x[0] not in fora]; obj, pq = rs.choice([x for x in L if x[0] not in ja] or [min(L, key=lambda x: ja[x[0]])]); k, a = rs.choice(pares)
    return dict(de=a, com=k, tipo='entrega', leva=True, alvo=obj, n=1, paga=la[a], cat=0, porque=pq.format(com=_nm(E, k)))


def leva_diz(E, m): la = _p(E, m['de']).get('lugar'); return f"levar {m['alvo']} a {_nm(E, m['de'])}" + (f", {estado.em(E, la)}" if la in E['lugares'] else '')      # (missoes.texto)
def _veio(E, m): eu = _eu(E); return bool(eu and m.get('leva') and _vivo(E, m['de'])) and _p(E, m['de']).get('lugar') == _p(E, eu).get('lugar') and not estado.fora(E, m['de']) and not estado.fora(E, eu)      # quem recebe está onde ele está: entrega-se sem andar


def confere_leva(E, m, pid):
    """(missoes.confere) o que se leva se entrega em mãos, onde a pessoa está"""
    q = m['de']; n = _nm(E, q); la = _p(E, q).get('lugar')
    if not _vivo(E, q): return False, f'{n} morreu: já não há quem receba'
    if estado.fora(E, q): return False, f'{n} saiu, e volta'
    return (True, f'{n} recebe em mãos') if la == _p(E, pid).get('lugar') and not estado.fora(E, pid) else (False, f"{n} espera {estado.em(E, la)}")


def faltou(E, m, pid):
    """(missoes: a largada e a que passou do prazo) quem confiou alguma coisa a ele também lembra, e não só quem ia receber"""
    import gente
    return gente.lembra(E, m['com'], pid, f"ficou com o que eu lhe confiei ({m['alvo']})", P.LEVA_FALTA) if m.get('leva') and m.get('com') in E['gente'] else []


def _no_quadro(E, lid, reg, quem):
    """a missão de perto vai ao quadro (um evento "querer" de quem a pede, ou de quem tem o que se leva). O id"""
    import missoes
    reg = dict(reg, **dict(__import__('ganchos').junta('missao.trama', E, reg)))      # (variedade)
    mid = f"m{((E['mundo'].get('seq') or {}).get('missao') or 0) + 1:04d}"
    estado.aplica(E, 'querer', [['mundo', 'seq', 'missao', 'soma', 1], ['mundo', 'missoes', mid, 'poe', reg]], onde=lid, quem=[quem] if quem in E['gente'] else [],
                  texto=f"no quadro {estado.de(E, lid)}: {missoes.texto(E, reg)} ({paga_diz(E, reg)}; {_nm(E, quem)})")
    return mid


def cria_perto(E, pid, lid, memo=None, fora=()):
    """põe no quadro deste lugar uma missão que ele alcança (um evento "querer" de quem a pede). Não conta nas vagas do quadro: a missão grande de quem manda segue cabendo. O id, ou None.
    `fora`: o que ele já tem por fazer dali, e que a nova não repete"""
    import missoes
    rs = estado.sorte(E, f"porta|perto|{lid}|{_nm(E, pid)}|{(E['mundo'].get('seq') or {}).get('missao') or 0}"); c, k = ([x for x in y if x[3] not in fora] for y in _candidatas(E, pid, lid, {} if memo is None else memo)); mm = _p(E, pid).get('maestria') or {}
    reg = dict(onde=lid, prazo=_dia(E) + rs.randint(*P.PRAZO), frente=None, estado='aberta', quem=None, desde=_dia(E), perto=True, para=pid)
    ult = next((m for _, m in sorted(missoes.todas(E).items(), reverse=True) if m.get('perto') and m['onde'] == lid), {}); c2, k2 = ([x for x in y if x[3] != ult.get('alvo')] for y in (c, k))
    if not c and not k or (ult.get('para') == pid and not ult.get('leva') and (not c2 and not k2 or rs.random() < P.LEVA_VEZ)):      # a primeira dele ali é sempre do mato; depois, às vezes, a estrada
        L = _leva(E, pid, lid, fora, rs)
        if L: return _no_quadro(E, lid, dict(reg, **L), L['com'])
        if not c and not k: return None
    arma = max((v or 0 for a, v in mm.items() if a in T.FAMILIAS), default=0); so_arma = arma > max((v or 0 for a, v in mm.items() if a not in T.FAMILIAS), default=0)
    vez = P.CACA_VEZ['caça' if mm.get('caça', 0) > mm.get('coleta', 0) else 'coleta' if mm.get('coleta', 0) > mm.get('caça', 0) else 'arma' if so_arma else None]
    if c2 or k2: c, k = c2, k2                              # duas seguidas não pedem a mesma coisa, se o mato dá outra
    lista = c if c and (not k or rs.random() < vez) else k
    _, tipo, er, alvo, nn, pg, papeis, pqs = rs.choices(lista, [max(0.01, x[0]) for x in lista])[0]; n = rs.randint(*nn); n = cabecas(E, pid, alvo, nn[0], n, memo) if tipo == 'caça' else n; quer = max(3, n * pg); pq = _pq(E, pqs, rs)
    de = _paga_quem(E, lid, pid, quer, papeis, rs, [ult.get('de')] + (_m(E, pid).get('quem') or [])[-1:]); troca = None      # (o jogador de guerra) nem quem acabou de lhe bater à porta
    if de is None:
        de, troca = _troca(E, lid, pid, quer, papeis, rs)
        if de is None: return None
    reg.update(de=de, tipo=tipo, alvo=alvo, n=n, paga=0 if troca else quer, cat=estado.especie(alvo).get('cat', 0) if tipo == 'caça' else 0, ermo=er, porque=pq)
    if tipo == 'entrega': reg['colhe'] = True
    else: reg['briga'] = [round(x, 3) for x in fera(E, pid, alvo, memo)]      # (três casas: com duas, o quadro dizia "morre em 1" e o tomar, "morre em 2")
    if troca: reg['troca'] = troca
    return _no_quadro(E, lid, reg, de)


def garante(E, pid):
    """o quadro de perto: onde ele está (de onde ele saiu, se está fora), e nos lugares a até um dia, há uma missão que ele alcança. A que ele tomou dali conta como ela por uns dias
    (P.TOMADA_DIAS): se ele ainda não a fez, aparece outra, até P.TOMADAS tomadas no mesmo lugar"""
    import missoes, noticias
    base = noticias.origem(E, E['gente'][pid]['lugar']); memo = {}; feitas = []
    if not base: return feitas
    for k, m in list(missoes.todas(E).items()):             # quem ia receber morreu: a missão acaba, e não é falta de quem a tomou
        if m.get('leva') and m['estado'] in ('aberta', 'tomada') and not _vivo(E, m['de']): estado.aplica(E, 'missao', [['mundo', 'missoes', k, 'estado', 'poe', 'venceu']], onde=m['onde'], texto=f"a missão {k} acabou: {_nm(E, m['de'])} morreu antes de receber")
    minhas = [m for m in missoes.todas(E).values() if m['estado'] == 'tomada' and m.get('quem') == pid and m.get('perto')]
    for lid in sorted(a_um_dia(E, base), key=lambda x: (x != base, x)):
        dali = [m for m in minhas if m['onde'] == lid]
        if len(dali) >= P.TOMADAS or any(_dia(E) - m['desde'] < P.TOMADA_DIAS for m in dali) or any(alcanca(E, pid, m, lid) for m in missoes.abertas(E, lid).values()): continue
        k = cria_perto(E, pid, lid, memo, {m['alvo'] for m in dali})
        if k: feitas.append(k)
    return feitas


def chegou(E, pid):
    """(viagem.chega) ele chegou a outro lugar: o quadro de perto de lá não espera a virada do dia; e quem espera o que ele leva já o viu. As linhas da chegada"""
    import missoes
    if not vale(E) or not _vivo(E, pid) or not _p(E, pid).get('jogador'): return []
    garante(E, pid); return [f"{_nm(E, m['de'])} já viu você chegar com {m['alvo']}: `missoes.py entrega {k}`." for k, m in missoes.todas(E).items() if m.get('leva') and m['estado'] == 'tomada' and m.get('quem') == pid and confere_leva(E, m, pid)[0]]


def _mato_da(E, m):
    """o mato (ou a masmorra) de que a missão trata: o ermo da caça, a toca da horda, a masmorra que se limpa, ou None"""
    import missoes
    tc = missoes.toca(E, m)
    if tc: return tc[1]
    if m.get('ermo') in E['lugares']: return m['ermo']
    a = m.get('alvo'); return a if m['tipo'] == 'limpar' and a in E['lugares'] else None


def encostadas(E, er):
    """os lugares de povo encostados num mato (os que o têm de vizinho); a masmorra que só dá para o mato vale os do mato"""
    Ls = E['lugares']; e_povo = lambda k: (Ls.get(k) or {}).get('tipo') in M.POVOADOS
    v = {k for k, l in Ls.items() if isinstance(l, dict) and e_povo(k) and er in (l.get('vizinhos') or [])} | {k for k in (Ls.get(er) or {}).get('vizinhos') or [] if e_povo(k)}
    if v or (Ls.get(er) or {}).get('tipo') != 'masmorra': return v
    return {k for w in (Ls[er].get('vizinhos') or []) if (Ls.get(w) or {}).get('tipo') == 'ermo' for k in encostadas(E, w)}


def tambem(E, m, lid):
    """a missão está no quadro de outra vila, mas o mato dela é encostado aqui: aparece aqui também, e aqui se toma"""
    if not vale(E) or m['onde'] == lid or m.get('perto'): return False
    er = _mato_da(E, m); return bool(er) and lid in encostadas(E, er)


def do_mato(E, lid):
    """(missoes.mesa) as missões dos matos encostados neste lugar, postas em quadros de outras vilas: [(id, missão)], as que vencem antes primeiro"""
    import missoes
    if not vale(E): return []
    return sorted(((k, m) for k, m in missoes.abertas(E).items() if tambem(E, m, lid)), key=lambda x: (x[1]['prazo'], x[0]))[:P.TAMBEM]


def _tirou(E, pid, campo):
    """[(evento, quanto)]: o que a pessoa (ou o grupo dela) tirou do mato, pelo registro: `bichos.corça`, `coleta.erva:0`"""
    import json, os
    arq = os.path.join(estado.pasta(), 'eventos.jsonl'); evs = [json.loads(l) for l in open(arq, encoding='utf-8') if campo in l] if os.path.exists(arq) else []      # (só as linhas que falam dela: o registro tem megas)
    return [(e['id'], -x[4]) for e in evs + E['_novos'] if pid in (e.get('quem') or []) for x in e.get('efeitos') or []
            if isinstance(x, (list, tuple)) and len(x) == 5 and x[0] == 'lugar' and x[2] == campo and x[3] == 'soma' and x[4] < 0]


def serve(E, pid, tipo, alvo, ev0):
    """(missoes.confere) quantas cabeças, ou quanto da matéria, ele tirou do mato desde que tomou este pedido e que ainda não pagaram outro: o mesmo bicho não se paga duas vezes"""
    L = _tirou(E, pid, ('bichos.' if tipo == 'caça' else 'coleta.') + alvo); tem = sum(n for i, n in L if i > ev0)
    for x in _m(E, pid).get('pagos') or []:
        if x['k'] == alvo and x['ev'] > ev0: tem -= max(0, x['n'] - sum(n for i, n in L if x['de'] < i <= ev0))      # (o que o outro pedido já tinha antes deste não sai daqui)
    return max(0, int(tem))


def pago(E, pid, alvo, n, ev0):
    """a marca dele com mais um pedido de caça ou de colheita pago (os últimos doze: os prazos são curtos)"""
    m = _m(E, pid); return dict(m, pagos=((m.get('pagos') or []) + [dict(k=alvo, n=n, de=ev0, ev=E['relogio']['eventos'] + 1)])[-12:])


def confere_colhe(E, m, pid):
    """(missoes.confere) a missão de colher: o que se leva saiu do mato depois de tomada (comprar na loja e entregar não é colher)"""
    k = serve(E, pid, 'entrega', m['alvo'], m.get('ev0', 0)); c = int((_p(E, pid).get('carga') or {}).get(m['alvo'], 0))
    return k >= m['n'] and c >= m['n'], f"colheu {min(k, m['n'])} de {m['n']}" + (f", e carrega {c}" if k >= m['n'] > c else '')


# ---------- 3. o mato de perto ----------
def sem_mato(E):
    """os lugares de povo sem mato nem masmorra ao lado"""
    Ls = E['lugares']; perto = lambda l: any((Ls.get(v) or {}).get('tipo') in ('ermo', 'masmorra') for v in l.get('vizinhos') or [])
    dela_ = {k for w in Ls.values() if isinstance(w, dict) and w.get('tipo') in ('ermo', 'masmorra') for k in w.get('vizinhos') or []}
    return [k for k, l in Ls.items() if isinstance(l, dict) and l.get('tipo') in M.POVOADOS and not perto(l) and k not in dela_]


def _arrabaldes(E):
    """[(efeitos, texto, lugar)]: um arrabalde a 1 bloco de cada lugar sem mato, com caça miúda e o que se colhe, contados como em qualquer ermo"""
    import gera, nomes
    r = estado.sorte_fixa(E, 'porta|arrabaldes'); saco = []; usados = set(E['lugares']); out = []
    for lid in sem_mato(E):
        if not saco: saco = r.sample(P.ARRABALDES, len(P.ARRABALDES))
        n0, hab = saco.pop(); l = E['lugares'][lid]; nome = f"{n0} {estado.de_nome(l['nome'])}"; eid = gera.slug(nome, usados); usados.add(eid); A = P.ARRABALDE[hab]
        reg = dict(nome=nome, em=nomes.em(nome), tipo='ermo', habitat=hab, perigo=P.ARRABALDE_PERIGO, longe=P.ARRABALDE_LONGE, estoque={}, vizinhos=[lid], teto=dict(A['teto']), bichos=dict(A['teto']),
                   coleta_teto=dict(A['coleta']), coleta=dict(A['coleta']))
        if isinstance(l.get('x'), (int, float)) and isinstance(l.get('y'), (int, float)): reg.update(x=round(l['x'] + r.uniform(-0.6, 0.6), 2), y=round(l['y'] + r.uniform(-0.6, 0.6), 2))
        out.append(([['lugar', 'nasce', eid, reg], ['lugar', lid, 'vizinhos', 'poe', list(l.get('vizinhos') or []) + [eid]]], f"{nome}: o mato de perto, a 1 bloco, com caça miúda e lenha verde", lid))
    return out


# ---------- 4. a feira da semana ----------
def devia(E, lid):
    """quanta prata o caixa deste lugar devia ter (a conta do mercado, por cabeça)"""
    import mercado, tabelas_mercado as C
    return C.PRATA_CABECA * mercado.povo(E, lid)


def caixa_baixo(E, lid, tem_): return vale(E) and tem_ < devia(E, lid) * P.FEIRA_META      # (regiao._comercio) o caixa está abaixo do que a feira da semana procura encher


def feira(E, lid):
    """os efeitos da feira de um lugar: quem mora ali gasta na loja até o caixa chegar a FEIRA_META do que devia ter. Cada um dá na proporção do que lhe sobra; nenhuma prata nasce. (efeitos, quanto)"""
    l = E['lugares'][lid]; quer = int(devia(E, lid) * P.FEIRA_META + 0.5) - int(l['estoque'].get('prata', 0))
    if quer <= 0: return [], 0
    sobra = {k: int(max(0, E['gente'][k]['moedas'] - P.FEIRA_SOBRA) * P.FEIRA_BOLSA) for k in _moradores(E, lid)}; sobra = {k: v for k, v in sobra.items() if v > 0}; tot = sum(sobra.values()); leva = min(quer, tot)
    if leva <= 0: return [], 0
    da = {k: v * leva // tot for k, v in sobra.items()}; falta = leva - sum(da.values())
    for k in sorted(sobra, key=lambda k: (-(sobra[k] - da[k]), k)):
        if falta <= 0: break
        x = min(falta, sobra[k] - da[k]); da[k] += x; falta -= x
    return [['pessoa', k, 'moedas', 'soma', -v] for k, v in da.items() if v] + [['estoque', lid, 'prata', 'soma', leva]], leva


def dia_de_feira(E, lid): return estado.sorte_fixa(E, f'porta|feira|{lid}').randrange(M.SEMANA)      # o dia da semana da feira deste lugar (0 a 6)
def e_feira(E, lid): return (_dia(E) - 1) % M.SEMANA == dia_de_feira(E, lid)


def _feiras(E):
    """(a virada) o dia de feira de cada lugar"""
    import mercado
    for lid, l in list(E['lugares'].items()):
        if not isinstance(l, dict) or l.get('tipo') not in M.POVOADOS or not e_feira(E, lid) or not mercado.tem_mercado(E, lid): continue
        ef, v = feira(E, lid)
        if ef: estado.aplica(E, 'semana', ef, onde=lid, texto=f"a feira {estado.de(E, lid)}: {estado.tantos(len(ef) - 1, 'morador gasta', 'moradores gastam')} {v} de prata na loja")


# ---------- 8. o bem pelo nome, com espaço e sem crase ----------
def _raso(t):
    """a palavra sem maiúscula, sem acento e sem o plural, para comparar nomes ("Poções" e "poção" são a mesma)"""
    import unicodedata
    t = ''.join(c for c in unicodedata.normalize('NFD', t.lower()) if not unicodedata.combining(c))
    return t[:-3] + 'ao' if t.endswith('oes') else t[:-2] + 'm' if t.endswith('uns') else t[:-1] if t.endswith('s') and len(t) > 3 else t


def _da_materia(palavras, E=None, pid=None):      # (variedade)
    """(variedade) a matéria de nome próprio, dita como a tela a mostra a pid: materiais.qual(E, pid, palavras) → as chaves que respondem por esse nome. Volta a que ele mais leva, ou None.
    Sem E: o mundo aberto (ou o do save, se o comando ainda não o abriu)"""
    f = getattr(estado.da_etapa('materiais'), 'qual', None)      # (variedade)
    if not f: return None      # (variedade)
    E = E or estado._OLHA[0] or estado.carrega(); pid = pid or estado.eu(E)      # (variedade)
    if not vale_a_etapa(E) or pid not in E['gente']: return None      # (variedade)
    ks = list(f(E, pid, list(palavras)) or []); ca = E['gente'][pid].get('carga') or {}; return max(ks, key=lambda k: ca.get(k, 0), default=None)      # (variedade)


def vale_a_etapa(E): return __import__('ganchos').vale(E)      # (variedade)


def bem_de(palavras, E=None, pid=None):      # (variedade) E, pid: quem diz o nome (a matéria de nome próprio)
    """a chave do bem dito por extenso: "poção de cura Comum" é cura:0, "água benta" é água benta. Sem a categoria, vale a mais baixa que o bem tem. None: não é bem que se carregue"""
    if (k := _da_materia(palavras, E, pid)): return k      # (variedade)
    from itens import FEM
    ws = [_raso(x) for w in palavras for x in w.split()]; ws = ws[1:] if ws[:1] == ['de'] else ws; cats = {_raso(x): i for L in (T.CATS, FEM) for i, x in enumerate(L)}
    c = cats.get(ws[-1]) if len(ws) > 1 else None; nome = ' '.join(ws[:-1] if c is not None else ws); chave = ' '.join(palavras)
    if (b_ := next((b for b in M.BENS_VAR if _raso(b) == nome), None)) and not estado.bem_do_mundo(E or estado._OLHA[0] or estado.carrega(), b_): return None      # (variedade) a corda só existe no mundo com a etapa
    if estado.bem_conhecido(chave): return chave
    com = {' '.join(_raso(y) for y in x.split()): n for n, x in [(n, n) for n in list(M.MATERIAS) + list(M.POCOES) + list(M.PEDRAS)] + list(M.POCOES.items()) + [(n, f'pedra de {T.nome_feitico(f)}') for n, f in M.PEDRAS.items()]}
    if nome in com: n = com[nome]; k = M.materia(n, c if c is not None else M.PEDRA_DE[M.PEDRAS[n]] if n in M.PEDRAS else 0)
    else: k = next((b for b in M.BENS if c is None and ' '.join(_raso(y) for y in b.split()) == nome), None)
    return k if k and estado.bem_conhecido(k) else None


def por_nome(a):
    """(mercado.main) `comprar 2 poção de cura Comum` vira `comprar cura:0 2`: o bem pelo nome, com espaço e sem crase, e o número antes ou depois. Comprar sem dizer quantos é comprar 1"""
    pos = [x for x in a if '=' not in x]; op = [x for x in a if '=' in x]
    if len(pos) < 2 or pos[0] not in ('preco', 'comprar', 'vender'): return a
    ws = pos[1:]; n = None; e_n = lambda x: x.lstrip('-').replace(',', '.').replace('.', '', 1).isdigit() or (x == 'tudo' and pos[0] == 'vender')
    if len(ws) > 1 and e_n(ws[-1]): n = ws.pop()
    elif len(ws) > 1 and e_n(ws[0]): n = ws.pop(0)
    k = bem_de(ws, pid=next((x[5:] for x in op if x.startswith('quem=')), None))      # (variedade) pid
    if not k and (len(ws) == 1 or not all(w.replace('-', '').isalpha() for w in ws)): return a      # o id de uma peça, ou uma palavra só que a loja não conhece: como sempre
    if k and not n and pos[0] == 'vender': sys.exit(f"diga quantas unidades de {estado.nome_bem(k)} vender, ou `tudo`: `python3 mercado.py vender {estado.nome_bem(k)} tudo`")
    return [pos[0], k or ' '.join(ws), n or '1'] + op


# ---------- a entrada, o nascimento e a virada ----------
def efeitos_entrada(E):
    """[(tipo, efeitos, texto, lugar)]: o marco, os arrabaldes e a primeira feira (quem nasce hoje acha loja com prata). Recusa rodar duas vezes. A prata do mundo não muda"""
    import mercado
    if vale(E): sys.exit('a porta já entrou neste save: não roda duas vezes')
    out = [('entrada', [['mundo', 'oculto', MARCO, 'poe', _dia(E)]], 'a porta: o fio na primeira cena, o quadro de perto, o mato de perto, a feira da semana, a casa de quem criou e a batida na porta passam a valer', None)]
    out += [('gera', ef, txt, lid) for ef, txt, lid in _arrabaldes(E)]
    for lid, l in E['lugares'].items():
        if isinstance(l, dict) and l.get('tipo') in M.POVOADOS and mercado.tem_mercado(E, lid):
            ef, v = feira(E, lid)
            if ef: out.append(('semana', ef, f"a feira {estado.de(E, lid)}: quem mora ali gasta {v} de prata na loja", lid))
    return out


def entrada(E):
    """a entrada sozinha (as provas; no jogo ela vai pelo etapa310.das_frentes)"""
    import mercado
    antes = mercado.prata_do_mundo(E)
    for tipo, ef, txt, lid in efeitos_entrada(E): estado.aplica(E, tipo, ef, onde=lid, texto=txt)
    X = estado.valida(E)
    if X: sys.exit('A ENTRADA NÃO FOI GRAVADA, o estado ficou torto:\n  ' + '\n  '.join(X[:8]))
    if mercado.prata_do_mundo(E) != antes: sys.exit('A ENTRADA NÃO FOI GRAVADA: a prata do mundo mudou')


def nasce(E, pid):
    """(cria.nasce) o primeiro dia: quem o criou fica escrito, o quadro de perto, a conta de quando a porta bate, e o pedido do fio, com a pergunta já aberta"""
    if not vale(E) or not _vivo(E, pid): return
    dos_mortos(E)
    pai = next((k for k, t in (E['gente'][pid].get('lacos') or {}).items() if t in P.CRIOU), None); rs = estado.sorte_fixa(E, f'porta|nasce|{pid}|{_nm(E, pid)}')
    m = dict(_m(E, pid), desde=_dia(E), prox=_dia(E) + rs.randint(*P.PRIMEIRA)); m.update({'criou': pai} if pai else {})
    estado.aplica(E, 'gera', [_poe(pid, m)], onde=E['gente'][pid]['lugar'], quem=[pid], texto='quem o criou, e a conta da porta (segredo do Mestre)')
    garante(E, pid); _fio_na_porta(E, pid)


def virada(E):
    if not vale(E): return
    _feiras(E); dos_mortos(E); k = _eu(E)
    if not k: return
    import batida
    _fio_dia(E, k); garante(E, k); batida.virada(E, k); em_dia(E)


# ---------- a mesa ----------
def mesa(E):
    k = _eu(E)
    if not k: return []
    import batida
    return batida.mesa(E, k)


def so_mestre(E):
    k = _eu(E)
    if not k: return []
    import batida
    return batida.so_mestre(E, k)


def ver(E, pid):
    import batida, fio
    fora = estado.fora(E, pid); c = None if fora else lar(E, pid)      # (a equipe, o jogador de ofício) na estrada e no ermo não há casa nem mesa de ninguém
    paga = 'cama e comida se pagam' if E['lugares'][_p(E, pid)['lugar']].get('cama') else 'a comida se paga, e não há cama que se alugue: dorme-se no chão'      # (a equipe, a estrada) dizia "cama e comida se pagam" em Coval do Vento, que não tem cama
    L = [f"Onde você está: {estado.em(E, fora) + ', fora de casa: come-se da carga e dorme-se ao relento' if fora else 'come e dorme sem pagar, ' + lar_diz(E, c) if c else paga}."]
    F = fio.de(E, pid)
    if F: L.append(f"O fio: {fio.pista(E, F)} (`fio.py ver`).")
    return '\n'.join(L + batida.ver(E, pid))


def main(a=None):
    a = sys.argv[1:] if a is None else list(a)
    if not a or a[0] not in ('ver', 'faz', 'larga'): print(__doc__); return
    a = __import__('sombra').palavras('porta', a, {})      # (o que sobra) a palavra e a opção que o comando não conhece recusam aqui: tabelas_palavras.py
    E = estado.carrega(); pid = estado.eu(E) or sys.exit('não há personagem')
    if not vale(E): sys.exit('a porta ainda não entrou neste mundo (`etapa310.py entrada`)')
    import batida
    if a[0] == 'ver': print(ver(E, pid)); return
    if a[0] == 'faz': print(batida.faz(E, pid, a[1:]))
    else: print(batida.larga(E, pid))
    estado.grava(E)


if __name__ == '__main__':
    import signal; hasattr(signal, 'SIGPIPE') and signal.signal(signal.SIGPIPE, signal.SIG_DFL)
    main()
