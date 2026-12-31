"""magia_cena.py — A MAGIA FORA DA LUTA (a segunda leva de feitiços): a porta, a estrada, o ermo, a bancada, a conversa e a casa.

  python3 magia_mundo.py lancar FEITICO [alvo=...] [com=ID,ID] [pergunta="..."] [coisa="..."]      (a mesma ordem de sempre: o magia_mundo.lancar chama daqui)
    destrancar alvo=SALA|guardado          a fechadura (na descida): 1 lance, sem barulho; falhar por 5 ou mais emperra a porta
    ver-através alvo=SALA                  quem está do outro lado da porta (número e espécie); quem lança magia lá dentro sente
    fogo-manso [alvo=QUEM]                 o fogo da bancada de quem forja, hoje, conta como um preparo a mais (+2), até a categoria do foco de quem lança
    porta-da-torre alvo=marcar | [com=..]  a marca (um lugar de povo) e a porta até ela: 1 por semana, até 3 pessoas, e a carga não passa
    casa-benta                             quem dorme esta noite na estrada ou na descida: metade dos encontros, e morto não entra
    palavra-verdadeira alvo=QUEM pergunta="..."   contra a Firmeza: uma resposta de sim ou não que não pode ser mentira (cada pessoa já perguntada na semana: +4 na Firmeza da seguinte)
    olho-de-gavião                         na estrada: o que espera nos próximos trechos
    língua-de-bicho                        no ermo: a conta certa dos bichos, e +4 no rastro de hoje
    fio-de-cabelo alvo=QUEM coisa="..."    com uma coisa da pessoa na mão: onde ela está hoje
    sonho-emprestado alvo=QUEM             contra a Firmeza: +4 no que se pedir a ela amanhã
    limpar · achar · vigiar                os truques da casa (1 de Mana; um de cada por dia)

Os números: tabelas_feiticos.CENA. Todo dado é do teste.rola (rola uma vez e fica no turno). Tudo recusa antes de gastar."""
import sys
import corpo, estado, talento, teste
import tabelas as T, tabelas_mundo as M, tabelas_magia_mundo as W, tabelas_feiticos as TF
import magia_mundo as MM

N = TF.CENA
_nf = T.nome_feitico


def _dia(E): return E['relogio']['dia']
def _m(p, k): v = (p.get('marca') or {}).get(k); return v if isinstance(v, dict) else None
def _cap(x): return x[:1].upper() + x[1:]


def _custo(E, p, pid, f):
    """o que o feitiço cobra, como no lancar de sempre: a Mana (com as únicas), a Jura do Sangue, o treino, a dívida do pacto"""
    import dons
    mn = __import__('unica_gente').mana(E, p, f, T.FEITICOS[f]['mana']); t = MM.trad_de(p, f)
    ef = [['ferida', pid, 'abre', 'braços', False] if dons.jura(p) == 'sangue_feitico' else ['pessoa', pid, 'mana', 'soma', -mn], ['pessoa', pid, 'treino.' + t, 'soma', 1]]
    if p.get('tradicao') == 'pacto' and T.FEITICOS[f]['de'] == 'pacto' and T.FEITICOS[f]['grau'] in W.DIVIDA_GRAU: ef.append(['pessoa', pid, 'divida', 'soma', W.DIVIDA_GRAU[T.FEITICOS[f]['grau']]])
    return ef + __import__('elementos').fora_ef(E, pid, f)      # (variedade) o que o chão guarda dele


class SoConta(Exception): pass      # (a conferência) `conta` no fim do comando: a conta inteira do feitiço, com as recusas dele, até a beira do dado; quem a pediu lê a chance, e nada se grava
_SO = []
ROLA = {'destrancar': f"Falhar por {N['destrancar']['emperra']} ou mais emperra a porta.", 'palavra-verdadeira': f"Pegue ou não, a pessoa sabe o que lhe fizeram (opinião −{abs(N['palavra-verdadeira']['opiniao'])}).",
        'sonho-emprestado': f"Se falhar, a pessoa sabe quem estava lá (opinião −{abs(N['sonho-emprestado']['falha'])})."}      # os de cena que rolam, e o que custa falhar


def _rola(E, pid, f, o_que, contra):
    """o dado do feitiço fora da luta: 2d20 + metade dos dados do atributo + a Conjuração, como no rito e na praga"""
    p = E['gente'][pid]; t = MM.trad_de(p, f); at = T.TRADICOES[t]
    if _SO: raise SoConta(MM.conta_diz(E, pid, t, contra, _cap(o_que), f"{__import__('unica_gente').mana(E, p, f, T.FEITICOS[f]['mana'])} de Mana{__import__('elementos_var').custa_fora(E, pid, f)}", ROLA.get(f, '')))      # (variedade)
    vis, real = int(MM.conjuracao(E, pid, t, visivel=True)), int(MM.conjuracao(E, pid, t))
    return teste.rola(E, o_que, at, contra, mais=vis - T.bonus(p['atributos'][at]), quem=pid, rotulo=f"Conjuração d{'a' if t == 'fé' else 'o'} {t}", n4=T.dados_meia(p['atributos'][at]), **({'dom': real - vis} if real > vis else {}))


def _fim(E, pid, f, txt): return txt + __import__('elementos_var').ficou_diz(E, pid, f) + f"\nMana de {E['gente'][pid]['nome']}: {MM.diz_mana(E['gente'][pid])}{__import__('unica_gente').mana_diz(E, pid, f)}" + MM.sobe(E, pid, MM.trad_de(E['gente'][pid], f))


def _semana(E, p, f, chave):
    """uma vez por semana (por pessoa, no que mexe com a cabeça dela): recusa com o dia em que volta"""
    ult = (_m(p, 'magia_semana') or {}).get(f'{f}|{chave}'); falta = 7 - (_dia(E) - ult) if ult is not None else 0
    if falta > 0: sys.exit(f"{_cap(_nf(f))}: uma vez por semana" + (f" em {E['gente'][chave]['nome']}" if chave in E['gente'] else '') + f" (de novo no Dia {_dia(E) + falta})")
    novo = {k: v for k, v in (_m(p, 'magia_semana') or {}).items() if _dia(E) - v < 7}; novo[f'{f}|{chave}'] = _dia(E); return novo


def lanca(E, pid, f, alvo=None, paga_=None, op=None):
    if f in T.TRUQUES: return _truque(E, pid, f, alvo, paga_)
    op = op or {}; p = MM.lancador(E, pid, f, fora_ok=True)
    if not op.get('conta'): return FAZ[f](E, pid, p, f, alvo, op)
    _SO.append(1)
    try: return _conta_porta(E, pid, p, alvo) if f == 'destrancar' else FAZ[f](E, pid, p, f, alvo, dict(op, pergunta=op.get('pergunta') or '?'))
    except SoConta as x: return str(x)
    finally: _SO.clear()


# ---------- ARCANO ----------
def fechadura(E, pid, cat):
    """(masmorra.abrir, como='feitiço') o dado do destrancar: o foco é a gazua; a conta é a da gazua, pela diferença de categoria"""
    import manha
    c = MM.cat_foco(E, pid, 'arcano'); contra = manha._degrau(manha.TM.GAZUA_PESO, manha.TM.GAZUA, cat - c) + N['destrancar']['mais']
    r = _rola(E, pid, 'destrancar', f'destrancar uma fechadura {MM.FEM[cat] if cat < len(MM.FEM) else T.CATS[cat]}', contra)
    return r, _custo(E, E['gente'][pid], pid, 'destrancar') + (talento.mostra(E, pid) if talento.decidiu(r) else []), r['total'] - r['contra'] <= -N['destrancar']['emperra']


def _conta_porta(E, pid, p, alvo):
    """a chance do destrancar, sem tocar na porta (o abrir de verdade tem o gesto de quem está escondido, que rola antes)"""
    import masmorra
    d = pid if masmorra.descida(p) else masmorra.vai_com(p)
    if not d: sys.exit('Destrancar é da porta da descida: `magia_mundo.py lancar destrancar alvo=SALA conta` (ou alvo=guardado)')
    s = masmorra.descida(E['gente'][d])['sala']; gd = masmorra._sala(E, s).get('guardado') if alvo == 'guardado' else None; pt = masmorra.porta(E, s, alvo) if alvo in masmorra._viz(E, s) else None
    cat = gd.get('fechadura') if isinstance(gd, dict) and not gd.get('aberto') else pt.get('cat', 0) if pt and pt.get('estado') == 'trancada' else None
    if cat is None: sys.exit(f'"{alvo}" não tem fechadura trancada daqui' if alvo else 'diga a porta: alvo=SALA (a vizinha), ou alvo=guardado')
    return fechadura(E, pid, cat)


def _destrancar(E, pid, p, f, alvo, op):
    import masmorra
    d = pid if masmorra.descida(p) else masmorra.vai_com(p)
    if not d: sys.exit('Destrancar é da porta da descida: `magia_mundo.py lancar destrancar alvo=SALA` (ou alvo=guardado)')
    if not alvo: sys.exit('diga a porta: alvo=SALA (a vizinha), ou alvo=guardado')
    R = masmorra.abrir(E, d, alvo, como='feitiço', quem=pid)
    return _fim(E, pid, f, R['texto'] if isinstance(R, dict) else str(R))


def _ver_atraves(E, pid, p, f, alvo, op):
    import masmorra
    dono = pid if masmorra.descida(p) else masmorra.vai_com(p)
    if not dono: sys.exit('Ver através é da porta da descida: alvo=SALA')
    _, d = masmorra._minha(E, dono, fases=('anda',)); sid = d['sala']
    if alvo not in masmorra._viz(E, sid): sys.exit(f'"{alvo}" não é uma sala vizinha {masmorra._de(E, sid)}')
    n = masmorra.bichos_de(E, alvo); ch = masmorra._chefe_vivo(E, alvo); dr = masmorra._dragao(E, alvo)
    ve = [masmorra._nome(e, q) if q != 1 else masmorra._nome(e) for e, q in n.items()] + ([f"alguém que manda neles"] if ch else []) + ([f"um dragão"] if dr else [])
    sente = any((estado.especie(e) or {}).get('feiticos') for e in n) or bool(dr) or bool(ch and (estado.especie(ch.get('qual')) or {}).get('feiticos'))
    ef = _custo(E, p, pid, f) + (masmorra._alarme_ef(E, d['masmorra'], N[f]['sente']) if sente else []); d['lances'] = d.get('lances', 0) + 1
    masmorra._marca(E, dono, d, f"{p['nome']} olha através da porta para {masmorra._nm(E, alvo)}", mais=ef)
    L = [f"{p['nome']} encosta a mão {masmorra._em_nome(masmorra._porta_diz(E, sid, alvo, dono))} e a matéria fica como vidro (1 lance): " + (f"do outro lado, {estado_e(ve)}." if ve else 'ninguém do outro lado.')]
    if sente: L.append('ALGUÉM LÁ DENTRO OLHA DE VOLTA: quem lança magia sentiu o olhar (o alarme sobe).')
    R = masmorra._fecha_blocos(E, dono, L); return _fim(E, pid, f, R['texto'] if R else '\n'.join(L))


def estado_e(L): return ''.join(L) if len(L) < 2 else ', '.join(L[:-1]) + ' e ' + L[-1]


def _fogo_manso(E, pid, p, f, alvo, op):
    import oficio
    q = MM._junto(E, pid, alvo); b = E['gente'][q]; c = MM.cat_foco(E, pid, 'arcano')
    l = E['lugares'][estado.onde(E, q)]
    if l.get('oficina') is None and not l.get('bancas'): sys.exit(f"não há bancada {estado.em(E, estado.onde(E, q))}: o fogo manso é da oficina")
    estado.aplica(E, 'lancar', _custo(E, p, pid, f) + [['pessoa', q, 'marca.fogo_manso', 'poe', dict(dia=_dia(E), cat=c)]], onde=estado.onde(E, pid), quem=list(dict.fromkeys([pid, q])), texto=f"{p['nome']} amansa o fogo da bancada" + ('' if q == pid else f" de {b['nome']}"))
    return _fim(E, pid, f, f"{p['nome']} fala com o fogo, e ele obedece: na obra que {b['nome']} rematar HOJE, o fogo conta como um preparo a mais, até o {T.CATS[c]} (a categoria do foco de quem lançou): +2 na bancada, no lugar do fogo que não chegava lá ou do ajudante que falta.")


def _porta(E, pid, p, f, alvo, op):
    import regiao
    p = estado.presente(E, pid, 'abrir a porta aqui'); lid = p['lugar']
    if alvo != 'marcar' and __import__('ganchos').vale(E): return __import__('elementos').porta_torre(E, pid, p, f, op)      # (variedade) a porta é uma balança
    if alvo == 'marcar':
        if not regiao.povoado(E, lid): sys.exit('a marca da torre se põe num lugar de povo')
        if (p.get('marca') or {}).get('porta_da_torre') == lid: sys.exit('a marca já está aqui')
        estado.aplica(E, 'lancar', _custo(E, p, pid, f) + [['pessoa', pid, 'marca.porta_da_torre', 'poe', lid]], onde=lid, quem=[pid], texto=f"{p['nome']} risca uma marca no chão {estado.de(E, lid)}")
        return _fim(E, pid, f, f"A marca fica {estado.em(E, lid)} (uma só: a de antes se apaga). A porta da torre abre de qualquer lugar de povo para cá, uma vez por semana.")
    para = (p.get('marca') or {}).get('porta_da_torre')
    if not para: sys.exit('não há marca: primeiro `lancar porta-da-torre alvo=marcar`, no lugar aonde se quer voltar')
    if para == lid: sys.exit('a porta abre para cá mesmo: você já está na marca')
    vao = [pid] + [c for c in (op.get('com') or '').split(',') if c and c != pid]
    if len(vao) > N[f]['levas']: sys.exit(f"pela porta passam {N[f]['levas']}, contando quem a abre")
    for c in vao[1:]: MM._junto(E, pid, c)
    for c in vao:
        q = E['gente'][c]; cg = {k: v for k, v in (q.get('carga') or {}).items() if v}
        if cg: sys.exit(f"{q['nome']} leva carga ({', '.join(estado.nome_bem(k) for k in cg)}): a carga não passa pela porta (venda, dê ou guarde antes; as peças de cada um passam)")
    cena = _semana(E, p, f, 'porta')
    estado.aplica(E, 'viagem', _custo(E, p, pid, f) + [['pessoa', pid, 'marca.magia_semana', 'poe', cena]] + [['pessoa', c, 'lugar', 'poe', para] for c in vao], onde=lid, quem=vao, texto=f"{p['nome']} abre uma porta {estado.de(E, lid)} para {E['lugares'][para]['nome']}")
    return _fim(E, pid, f, f"A porta abre no ar, e do outro lado está {E['lugares'][para]['nome']}: {estado_e([E['gente'][c]['nome'] for c in vao])} {'passa' if len(vao) == 1 else 'passam'}, sem estrada e sem encontro. A porta fecha: outra, só daqui a 7 dias.")


# ---------- FÉ ----------
def _casa_benta(E, pid, p, f, alvo, op):
    ate = estado.agora(E) + M.BLOCOS_DIA
    if (_m(p, 'casa_benta') or {}).get('ate', -1) >= estado.agora(E): sys.exit('o lugar já está benzido')
    estado.aplica(E, 'lancar', _custo(E, p, pid, f) + [['pessoa', pid, 'marca.casa_benta', 'poe', dict(ate=ate)]], onde=estado.onde(E, pid), quem=[pid], texto=f"{p['nome']} benze o lugar onde vai dormir")
    return _fim(E, pid, f, 'O lugar fica bento até amanhã a esta hora: quem dormir com quem benzeu (na estrada ou na descida) tem METADE dos encontros da noite, e morto não entra.')


def noite(E, ids, enc=None):
    """(viagem.acampa, masmorra._vaga) quanto a casa benta de alguém do grupo multiplica a chance do encontro de quem dorme; com `enc`, True se ele não entra (é gente sem vida)"""
    ok = any((_m(E['gente'].get(i) or {}, 'casa_benta') or {}).get('ate', -1) >= estado.agora(E) for i in ids)
    if enc is not None: return ok and enc.get('tipo') == 'bicho' and 'sem vida' in ((estado.especie(enc.get('especie')) or {}).get('tracos') or [])
    return N['casa-benta']['encontro'] if ok else 1


def _palavra(E, pid, p, f, alvo, op):
    import gente
    q = MM._junto(E, pid, alvo); b = E['gente'][q]
    if q == pid: sys.exit('diga a quem: alvo=QUEM')
    if not op.get('pergunta'): sys.exit('diga a pergunta, de sim ou não: pergunta="..."')
    cena = _semana(E, p, f, q); ditas = sum(1 for k in cena if k.startswith(f + '|')) - 1; contra = MM.praga_contra(E, q) + N[f]['corre'] * ditas; r = _rola(E, pid, f, f"a palavra verdadeira em {b['nome']}", contra)
    ef = _custo(E, p, pid, f) + [['pessoa', pid, 'marca.magia_semana', 'poe', cena]] + (talento.mostra(E, pid) if talento.decidiu(r) else [])
    ef += gente.lembra(E, q, pid, 'pôs a palavra verdadeira na minha boca', N[f]['opiniao'])
    estado.aplica(E, 'lancar', ef, onde=estado.onde(E, pid), quem=[pid, q], texto=f"{p['nome']} põe a palavra verdadeira na boca de {b['nome']}")
    L = [teste.diz(E, r), f"  ({contra}: a Firmeza de {b['nome']} e o peso da Vontade" + (f", e +{N[f]['corre'] * ditas} porque a notícia correu: {estado.tantos(ditas, 'pessoa')} nesta semana" if ditas else '') + ')']
    if r['passou']: L.append(__import__('unica_gente')._verdades(E, pid, 'a Palavra Verdadeira', 1, b['nome'], f". A pergunta é: \"{op['pergunta']}\", e só vale sim, não ou \"não sei\"")); L.append(f"A mentira não sai da boca de {b['nome']}: a resposta que vem é a verdade (sim, não ou \"não sei\").")
    else: L.append(f"{b['nome']} engole a palavra e fica com ela: não responde.")
    return _fim(E, pid, f, '\n'.join(L) + f"\n{b['nome']} sabe o que lhe fizeram (opinião {N[f]['opiniao']}).".replace('-', '−'))


# ---------- VERDE ----------
def _gaviao(E, pid, p, f, alvo, op):
    import unica_oficio, viagem
    v = (p.get('marca') or {}).get('viagem')
    if not isinstance(v, dict) or v.get('de') is not None or v.get('fase') != 'anda': sys.exit('Olho de gavião é de quem comanda a viagem, na estrada (`viagem.py ir LUGAR devagar` anda um bloco de cada vez)')
    V = unica_oficio._espia(E, pid, N[f]['trechos']); vis = dict(v.get('visto') or {})
    for _, _, t, _ in V: vis.setdefault(str(t), 'viu')
    estado.aplica(E, 'viagem', _custo(E, p, pid, f) + [['pessoa', pid, 'marca.viagem', 'poe', dict(v, visto=vis)]], onde=estado.onde(E, pid), quem=[pid], texto=f"{p['nome']} olha a estrada do alto")
    return _fim(E, pid, f, ('Lá de cima: ' + '; '.join(f'{unica_oficio._daqui(i)}, {q}' for i, q, _, _ in V) + '. Esperar muda o que passa (`viagem.py acampa 1`); seguir é ir até lá sabendo.') if V else f"Lá de cima, {estado.tantos(N[f]['trechos'], 'trecho')} de estrada vazia.")


def _lingua(E, pid, p, f, alvo, op):
    import caca
    ermo = estado.onde(E, pid)
    if ermo not in E['lugares'] or not caca.e_ermo(E, ermo): sys.exit('Língua de bicho fala com os bichos do ermo: lance de dentro dele (na saída de caça ou de coleta)')
    B = caca.bichos_de(E, ermo)
    estado.aplica(E, 'lancar', _custo(E, p, pid, f) + [['pessoa', pid, 'marca.fala_bicho', 'poe', dict(dia=_dia(E), ermo=ermo)]], onde=ermo, quem=[pid], texto=f"{p['nome']} fala com os bichos {estado.de(E, ermo)}")
    return _fim(E, pid, f, f"Os bichos {estado.de(E, ermo)} contam quem anda ali: " + (estado_e([caca._nome(e, n) for e, n in sorted(B.items(), key=lambda x: -x[1])]) if B else 'ninguém') + f". Hoje, o rastro neste ermo tem +{N[f]['rastro']}.")


def rastro(E, p):
    """(unica_oficio.rastro) o que a língua de bicho soma no rastro de hoje"""
    m = _m(p, 'fala_bicho'); return N['língua-de-bicho']['rastro'] if m and m['dia'] == _dia(E) and (p.get('marca') or {}).get('caca') and p['marca']['caca'].get('ermo') == m['ermo'] else 0


# ---------- PACTO ----------
def _fio(E, pid, p, f, alvo, op):
    import gente
    b = E['gente'].get(alvo) or sys.exit(f'não há a pessoa "{alvo}"' if alvo else 'diga quem procurar: alvo=QUEM coisa="o lenço dela"')
    if alvo == pid: sys.exit('o fio procura outra pessoa')
    if not op.get('coisa'): sys.exit('o fio pede uma coisa da pessoa na mão, que o Mestre tenha visto chegar a ele: coisa="o lenço dela"')
    cena = _semana(E, p, f, alvo); ef = _custo(E, p, pid, f) + [['pessoa', pid, 'marca.magia_semana', 'poe', cena]]; sente = b['estado'] == 'vivo' and any(MM.mao(b, t) >= 2 for t in T.TRADICOES)
    if sente: ef += gente.lembra(E, alvo, pid, 'alguém me procurou pelo escuro', -1)
    estado.aplica(E, 'lancar', ef, onde=estado.onde(E, pid), quem=[pid], texto=f"{p['nome']} ata um fio de cabelo e pergunta onde ele puxa")
    if b['estado'] != 'vivo': return _fim(E, pid, f, f"O fio não puxa para lado nenhum: {b['nome']} não está entre os vivos.")
    onde = estado.onde(E, alvo)
    return _fim(E, pid, f, f"Com {op['coisa']} atado ao dedo, o fio puxa: {b['nome']} está {estado.em(E, onde)}." + (f"\n(só o Mestre) {b['nome']} sentiu o puxão: quem tem mão na magia sabe que foi procurado (opinião −1). O jogador não sabe que ele a tem, a não ser que já o tenha visto." if sente else ''))


def _sonho(E, pid, p, f, alvo, op):
    import gente
    q = MM._junto(E, pid, alvo); b = E['gente'][q]
    if q == pid: sys.exit('diga em quem: alvo=QUEM')
    cena = _semana(E, p, f, q); contra = MM.praga_contra(E, q); r = _rola(E, pid, f, f"o sonho em {b['nome']}", contra); amanha = _dia(E) + 1
    ef = _custo(E, p, pid, f) + [['pessoa', pid, 'marca.magia_semana', 'poe', cena]] + (talento.mostra(E, pid) if talento.decidiu(r) else [])
    if r['passou']: ef.append(['pessoa', q, 'marca.sonho', 'poe', dict(de=pid, dia=amanha)])
    else: ef += gente.lembra(E, q, pid, 'estava no meu sonho, onde não devia', N[f]['falha'])
    estado.aplica(E, 'lancar', ef, onde=estado.onde(E, pid), quem=[pid, q], texto=f"{p['nome']} empresta um sonho a {b['nome']}")
    return _fim(E, pid, f, teste.diz(E, r) + (f"\n{b['nome']} vai sonhar com {p['nome']}: AMANHÃ, o que {p['nome']} lhe pedir tem +{N[f]['pedido']}." if r['passou'] else f"\n{b['nome']} acorda no meio da noite e sabe quem estava lá (opinião {N[f]['falha']}).".replace('-', '−')))


def fala(E, p, o):
    """(fala.conta) o que a magia de casa soma no pedido: o sonho emprestado (amanhã) e o truque de limpar (hoje). Devolve [(valor, texto)]"""
    L = []; pid = next((k for k, q in E['gente'].items() if q is p), None); sn = _m(o or {}, 'sonho'); d = _dia(E)
    if sn and sn['de'] == pid and sn['dia'] == d: L.append((N['sonho-emprestado']['pedido'], f"o sonho da noite +{N['sonho-emprestado']['pedido']}"))
    if (p.get('marca') or {}).get('limpo') == d: L.append((N['limpar']['pedido'], f"limpo e penteado +{N['limpar']['pedido']}"))
    return L


# ---------- OS TRUQUES DA CASA ----------
def _truque(E, pid, f, alvo, paga_):
    """os três truques novos, no molde do magia_mundo.truque: 1 de Mana, sem bloco, sem voto nem foco; um de cada por dia em quem recebe; 1 de prata pelo serviço"""
    p = E['gente'].get(pid) or sys.exit(estado.falta_pessoa(pid))
    if p['estado'] != 'vivo': sys.exit(f"{p['nome']} não age: {estado.morte_diz(E, p)}")
    estado.sem_luta(E); estado.em_cena(E, pid); p = E['gente'][pid]; dia = _dia(E); custo = T.FEITICOS[f]['mana']
    if (x := getattr(estado.da_etapa('terras'), 'nao_lanca', lambda *a: None)(E, pid)): sys.exit(x)      # (variedade) sem voz ou sem nome, o feitiço não sai
    if f not in (p.get('feiticos') or []): sys.exit(f"{p['nome']} não sabe {_nf(f)}")
    if estado.mana(p) < custo: sys.exit(f"{_cap(_nf(f))} custa {custo} de Mana; {p['nome']} tem {MM.diz_mana(p)}")
    q = MM._junto(E, pid, alvo); b = E['gente'][q]; feitos = dict(_m(b, 'truques') or {})
    if feitos.get(f) == dia: sys.exit(f"{b['nome']} já teve {_nf(f)} hoje: um por dia")
    preco = MM.preco_servico(E, q, pid, W.SERVICO['truque'], paga_); feitos[f] = dia; de = '' if q == pid else f" de {b['nome']}"
    ef, txt = dict(limpar=([['pessoa', q, 'marca.limpo', 'poe', dia]], f"{p['nome']} passa a mão, e a lama do caminho cai da roupa e do corpo{de}: hoje, o que se pede tem +{N['limpar']['pedido']}"),
                   achar=([['pessoa', q, 'marca.acha', 'poe', dia]], f"a mão{de} fica com um puxão no meio da palma: hoje, procurar armadilha e passagem escondida tem +{N['achar']['procura']}"),
                   vigiar=([['pessoa', q, 'marca.vigia', 'poe', estado.agora(E) + M.BLOCOS_DIA]], f"{p['nome']} estica um fio de luz em volta de onde se dorme: até amanhã a esta hora, quem vier não pega ninguém dormindo"))[f]
    estado.aplica(E, 'servico' if preco else 'lancar', [['pessoa', pid, 'mana', 'soma', -custo], ['pessoa', q, 'marca.truques', 'poe', feitos]] + MM._paga(E, q, pid, preco) + ef, onde=estado.onde(E, pid), quem=list(dict.fromkeys([pid, q])),
                  texto=f"{p['nome']} faz o truque de {_nf(f)}" + ('' if q == pid else f" para {b['nome']}") + (f" (por {preco} de prata)" if preco else ''))
    return txt + f". Mana de {p['nome']}: {MM.diz_mana(E['gente'][pid])}." + (f" {b['nome']} pagou {preco} de prata." if preco else '')


def acha(E, p): return N['achar']['procura'] if (p.get('marca') or {}).get('acha') == _dia(E) else 0      # (manha._a_mais) o truque de achar, no teste de procurar
def vigia(E, ids): return any((E['gente'].get(i, {}).get('marca') or {}).get('vigia', -1) >= estado.agora(E) for i in ids if isinstance((E['gente'].get(i, {}).get('marca') or {}).get('vigia', -1), int))      # (o sono na descida, a fuga na estrada) o fio de luz


FAZ = {'destrancar': _destrancar, 'ver-através': _ver_atraves, 'fogo-manso': _fogo_manso, 'porta-da-torre': _porta, 'casa-benta': _casa_benta, 'palavra-verdadeira': _palavra,
       'olho-de-gavião': _gaviao, 'língua-de-bicho': _lingua, 'fio-de-cabelo': _fio, 'sonho-emprestado': _sonho}


# ---------- a mesa ----------
def _serve(E, pid, p, f):
    """o feitiço de cena serve aqui e agora? (a frase curta com o alvo, ou None)"""
    import masmorra, regiao, caca
    if (T.FEITICOS.get(f) or {}).get('var'): return __import__('elementos_var').serve(E, pid, p, f)      # (variedade)
    m = p.get('marca') or {}; d = masmorra.descida(p); v = m.get('viagem') if isinstance(m.get('viagem'), dict) else None; s = caca.saida(p); casa = not (d or v or s or masmorra.vai_com(p))
    if f in ('destrancar', 'ver-através'):
        if not d or d.get('fase') != 'anda': return None
        P = [(o, masmorra.porta(E, d['sala'], o)) for o in masmorra._viz(E, d['sala'])]; P = [o for o, x in P if x and x.get('estado') in (('trancada',) if f == 'destrancar' else ('trancada', 'fechada', 'emperrada'))]
        gd = masmorra._sala(E, d['sala']).get('guardado')
        if f == 'destrancar' and isinstance(gd, dict) and gd.get('fechadura') is not None and not gd.get('aberto'): P.append('guardado')
        return f"alvo={'|'.join(P)}" if P else None
    if f == 'olho-de-gavião': return 'na estrada' if v and v.get('de') is None and v.get('fase') == 'anda' else None
    if f in ('casa-benta', 'vigiar'): return 'antes de dormir' if v or d else None
    if f == 'língua-de-bicho': return 'neste ermo' if s else None
    if f == 'achar': return 'antes de procurar' if d else None
    if f == 'fogo-manso': return 'na bancada, no dia de rematar' if casa and E['lugares'][p['lugar']].get('oficina') is not None else None
    if f == 'porta-da-torre': return ('leva a ' + E['lugares'][m['porta_da_torre']]['nome'] if m.get('porta_da_torre') in E['lugares'] else 'alvo=marcar') if casa and regiao.povoado(E, p['lugar']) else None
    if f in ('palavra-verdadeira', 'sonho-emprestado', 'limpar', 'fio-de-cabelo'): return dict([('palavra-verdadeira', 'alvo=QUEM pergunta="..."'), ('sonho-emprestado', 'alvo=QUEM, para amanhã'), ('limpar', 'antes de pedir'), ('fio-de-cabelo', 'alvo=QUEM coisa="..."')])[f] if casa else None
    return None


def agora(E, pid):
    """A SUA MAGIA AQUI (o "Você" da MESA): os feitiços de cena que ele sabe e que servem agora, com a Mana e a frase. [] se nenhum"""
    p = E['gente'][pid]; L = []
    for f in p.get('feiticos') or []:
        if f not in N: continue
        s = _serve(E, pid, p, f)
        if s: L.append(f"{_nf(f)} ({T.FEITICOS[f]['mana']} de Mana; {s}{'; `conta` no fim: só a chance' if f in ROLA else ''}{__import__('elementos_var').custa_fora(E, pid, f)}): {TF.FAZ_CENA[f]}")      # (variedade)
    return [f"A sua magia aqui (`magia_mundo.py lancar FEITIÇO`): " + ' · '.join(L)] if L else []
