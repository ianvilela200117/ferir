#!/usr/bin/env python3
"""provas_estrada.py — A ETAPA DO DIA 310, A EQUIPE: O JOGADOR DA ESTRADA (quatro vidas jogadas de verdade: o mercador, o caçador, a curtidora de lança e a que troca de cidade toda semana).

Cada linha daqui é um defeito que apareceu jogando, com a receita que o mostrou. Todas caíam antes do conserto.

ET1 O QUE A TELA CONTA: a poção não é matéria de forja; o `preco` diz o que a loja cobra e paga com o regateio ganho; a técnica de uma vez por dia não se lê "só de dia"; a soma negativa não sai "+ −1".
ET2 O BEM PELO NOME: `couro Incomum` vale no fiado e no regateio, como já valia no `comprar`.
ET3 A FRASE CERTA: a mulher do lugar no feminino, o bicho fêmea também; a ferida grave diz só a dela; a carga largada tem nome; "2 passos", e nunca "2 passo(s)"; a única sem vírgula solta no fim.
ET4 A ESTRADA: quem andou o último bloco chegou, mesmo com fome; quem para no meio lê quanto falta; e quem já levou a pessoa não é mandado viajar outra vez.
ET5 A CASA DOS SEUS: onde não há cama de aluguel, e ele tem cama na casa de alguém, a mesa não manda dormir no chão; onde não tem, o `porta.py ver` não diz "cama e comida se pagam", nem no mato.
ET6 O QUE SE LÊ DEPOIS DA ESTRADA: no RETOMAR, a viagem é uma linha, e não duas por bloco; o que o ferreiro de outra vila gravou na lança dele não entra; na estrada, a mesa não mostra a caça da vila que ficou.
ET7 O LUGAR QUE CAIU: a rua conta que a horda tomou a vila, e a mesa de quem chega lá o diz; onde não há cama, dormir é no chão, com a conta do chão.
ET8 O PEDIDO QUE ESPERA: a caixa e o `porta.py ver` dizem a mesma chance, a do corpo de agora, com o dia da conta (dizia "hoje, 72%" três dias depois, e a outra tela 79%); a resposta do jogador que ninguém cumpriu segura o turno (sumia, e no prazo valia "calou"); o que se pedia a quem morreu não espera quem nasce depois (o desafio a Marta estava na caixa de Berenice); e a missão se entrega na vila, não de dentro do mato.
ET9 PELO NOME, E POR ONDE: a matéria e o ermo pelo nome; de dois ermos, só um tem erva, e é a ele que se vai; a vila a duas estradas daqui (ou atrás de uma estrada fechada), a recusa diz por onde; `atacar lobo 2 sempre` é atacar o lobo 2.
ET10 A MÁGOA DE QUEM LEMBRA: quem foi mandada calar não conta o fio; a pista o diz antes de se andar até ela, e a recusa diz o porquê e o que desfaz (o presente, que desfaz mesmo).
ET11 A FUGA NA ESTRADA: diante do bicho a mesa diz a conta da fuga, como dizia diante do bando; e quem foge volta pelos blocos que andou (aparecia na vila na mesma hora).
ET12 PERDER A ESTRADA: quem larga a luta (ou a perde vivo) volta a pé, pelos blocos que andou, e a tela o diz; o estado fica inteiro.
ET13 ONDE SE ENTREGA: o bicho e a matéria, no lugar de quem pediu; de longe, a recusa diz onde e por onde ir, nada se paga, e a mesa o diz ao lado do **pronta**.
ET14 A CASA NÃO VIAJA: quem o criou, levado na viagem, não dá cama e prato de graça na vila dos outros.
ET15 NINGUÉM FICA PRESO NA ESTRADA: a luta da estrada rodada pelo `ato.py luta roda` e largada; o `viagem.py segue` faz as contas e o leva de volta (recusava, e nada se gravava).
ET16 A CONTA DO ENCONTRO: a chance de vencer e a de morrer vão à tela antes da escolha, batem com as lutas de verdade daquele cenário, e a conta não mexe nos dados do jogo.
ET17 O SOLDO PAGO NÃO FICA PARA TRÁS: quem contratou alguém e viaja sem o levar, a tela para e pergunta; depois, a mesa diz onde ele ficou.
ET18 A MESMA CONTA EM TODA TELA: a pergunta do pedido diz a chance que a caixa diz; a caça diz a conta do encontro e a fuga em cem; o jeito da técnica sai uma vez só na luta.
ET19 A MASMORRA DO MATO: seis das oito masmorras do mundo só dão para um ermo, e ninguém podia descer a elas; de alguma vila se desce a cada uma, e a tela diz o que costuma morar ali.
ET20 A FERIDA QUE SE TRATA: onde há quem a trate, a mesa diz a ordem ao ferido, com o remédio que falta; e a ordem funciona.
ET21 O PREÇO DO REGATEIO: quem passa por pouco leva 3 pontos por 5 (o mercador segura 2), dito antes do dado e depois, com e sem mercador de nome; a loja cobra e paga essa conta, e nenhuma pergunta de preço se abre.
ET22 O QUE SOBRA: a palavra e a opção que o comando não conhece recusam com uma frase, em todos os comandos da tabela (tabelas_palavras.py), sem mudar o save (`viagem.py volta volta`, `jeitto=manso`, `gti` no fecha passavam calados).
ET23 A MESA CURTA: o que é explicação sai por extenso uma vez, e o que é lista fica no comando; o que decide o turno (as perguntas, os preços, a vida, as ordens) segue lá; `abre tudo` mostra a inteira, sem mudar nada.
ET24 O PRAZO NA ESTRADA: quem sai com uma missão cujo prazo passa antes de chegar lê isso na saída, com a ordem de entregar; quem tem tempo não lê nada.
Uso: python3 provas_estrada.py [N] [et15 ...]
"""
import os, re, sys
import tabelas_leitura as TL, tabelas_novas as TN
import estado, ato, luta, leitura
from provas_acertos import _berco, _fim, mundo, quieto


def _solta(E, pid, lid, **k):
    """a pessoa posta num lugar, com o corpo e a carga ditos"""
    estado.aplica(E, 'mestre', [['pessoa', pid, 'lugar', 'poe', lid]] + [['pessoa', pid, 'carga.' + b, 'soma', n] for b, n in (k.get('carga') or {}).items()]
                  + ([['pessoa', pid, 'moedas', 'soma', k['prata']]] if k.get('prata') else []) + [['pessoa', pid, c, 'soma', v] for c, v in (k.get('corpo') or {}).items() if v], texto='a prova')


def _loja_com(E, bem, n):
    """um lugar cuja loja tem n ou mais deste bem e prata para comprar"""
    return next(l for l, x in E['lugares'].items() if (x.get('estoque') or {}).get(bem, 0) >= n and x['estoque'].get('prata', 0) >= 150)


def et1():
    import mercado, oficio, caca
    R = {}; E, pid = mundo(); lid = _loja_com(E, 'couro:0', 20); _solta(E, pid, lid, carga={'cura:0': 2, 'couro:0': 12}, prata=400)
    linha = next((l for l in str(oficio.ver(E, pid)).splitlines() if 'Matéria na carga' in l), ''); R['a bancada conta o couro e não a poção'] = 'couro' in linha and 'cura' not in linha
    dia = E['relogio']['dia']
    for passos in (1, 3):
        for que in ('comprar', 'vender'):
            E, pid = mundo(); _solta(E, pid, lid, carga={'couro:0': 12}, prata=400); estado.aplica(E, 'fala', [['pessoa', pid, 'marca.regateio', 'poe', dict(lugar=lid, dia=dia, alvo='couro:0', passos=passos)]], quem=[pid], texto='a prova')
            t = str(mercado.diz_preco(E, pid, 'couro:0', 8)); m = re.search(r'comprar .*? sai por (\d+).*?vender .*? rende (\d+)', t); antes = E['gente'][pid]['moedas']; quieto(getattr(mercado, que), E, pid, 'couro:0', 8)
            R[f'com {passos} de regateio, o `preco` diz o que {que} faz'] = bool(m) and abs(E['gente'][pid]['moedas'] - antes) == int(m[1 if que == 'comprar' else 2])
    E, pid = mundo(); fonte = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'habilidade.py'), encoding='utf-8').read(); R['a de uma vez por dia o diz'] = '(uma vez por dia: ' in fonte and '(de dia: {' not in fonte
    _solta(E, pid, next(l for l, x in E['lugares'].items() if (x.get('estoque') or {}).get('prata', 0) and caca.ermos(E, l))); E['gente'][pid]['atributos'].update({'Força': 20, 'Percepção': 20}); t = '\n'.join(caca.ver(E, pid)); R['a soma negativa não sai "+ −"'] = '2d20 − ' in t and '+ −' not in t
    return _fim('ET1 O QUE A TELA CONTA', R)


def et2():
    import provas_unicas as PU
    from provas_acertos import _Mesa
    R = {}
    with PU.rascunho() as raiz:
        d = os.path.join(raiz, 'mesa'); os.makedirs(d); era = os.environ.get('MOTOR10_MUNDO'); os.environ['MOTOR10_MUNDO'] = d
        try:
            E, pid = mundo(); lid = _loja_com(E, 'couro:1', 4); _solta(E, pid, lid, prata=300); m = _Mesa(d, E)
            um, dois = m.da(['fala.py', 'regateia', 'couro:1', 'passos=1', 'conta']), m.da(['fala.py', 'regateia', 'couro', 'Incomum', 'passos=1', 'conta']); R['o regateio pelo nome é o mesmo'] = um[0] == dois[0] == 0 and um[1] == dois[1] and 'a chance: passa' in dois[1]
        finally:
            if era is None: os.environ.pop('MOTOR10_MUNDO', None)
            else: os.environ['MOTOR10_MUNDO'] = era
    ditos = []
    for bem in ('couro:0', 'couro Comum'):
        c = PU._Cena('fiado', 0)
        try: ditos.append(str(quieto(c.manda, 'mercado', f'comprar {bem} 2 fiado')))
        except SystemExit as x: ditos.append(f'recusou: {x}')
    R['o fiado pelo nome é o mesmo (e o número não se perde)'] = ditos[0] == ditos[1] and '2 de couro Comum' in ditos[1] and 'recusou' not in ditos[1]
    return _fim('ET2 O BEM PELO NOME', R)


def et3():
    import agora, gente
    R = {}
    for sexo, sobre, papel, quer in (('f', 'o capitão da guarda', 'capitão', 'a capitã da guarda'), ('m', 'o capitão da guarda', 'capitão', 'o capitão da guarda'), ('f', 'o mago', 'mago', 'a maga'), ('f', 'aventureiro, anda sozinho', 'aventureiro', 'aventureira, anda sozinha'), ('f', 'da casa dos Prova; herdeiro do nome', 'nobre', 'da casa dos Prova; herdeira do nome')):
        nome = {'f': 'Tomásia', 'm': 'Bento'}[sexo]; R[f'{sobre} ({nome}): {quer}'] = gente.sobre_visto(dict(nome=nome, papel=papel, sobre=sobre)) == quer
    fem, mac = dict(nome='a corça', bicho='corça'), dict(nome='o lobo', bicho='lobo')
    R['a corça está presa, e aberta'] = leitura._no_genero(fem, TL.ABERTA['preso']).startswith('está presa') and leitura._no_genero(fem, TL.ABERTA['preso']).endswith('ABERTA'); R['o lobo fica no masculino'] = all(leitura._no_genero(mac, t) == t for t in TL.ABERTA.values())
    R['a corça está tonta'] = leitura._no_genero(fem, TN.ESTADOS['tonto']) == 'tonta'
    era = luta.resultado; luta.resultado = lambda S: dict(vencedor='A', rodadas=3, feridas={'a corça': [('pernas', True), ('tronco', False)]}, quebradas=[], **{k: [] for k in ('mortos', 'caidos', 'fugiram', 'sairam', 'presos')})
    try: t = luta.resultado_diz(dict(L=[dict(nome='a corça', bicho='corça', lado='B', estado='pe')]))
    finally: luta.resultado = era
    R['a ferida grave não passa para a outra'] = bool(t) and ', grave; ' in t and 'grave e ' not in t
    E, pid = mundo(); _solta(E, pid, E['gente'][pid]['lugar'], carga={'couro:0': 3}); t = '\n'.join(leitura.volta(E, dict(itens={}), dict(largou='carga'), pid)[1]); R['a carga largada tem nome'] = '3 de couro Comum' in t and 'couro:0' not in t
    ela = next(k for k, g in sorted(E['gente'].items()) if g.get('papel') == 'capitão' and gente._dela(g) and g['estado'] == 'vivo'); R['a ficha dela diz capitã'] = f'[{ela}] · capitã ·' in gente.ver(E, ela)
    import unica_gente
    m = next(k for k, g in sorted(E['gente'].items()) if g.get('papel') == 'mercador' and gente._dela(g) and g['estado'] == 'vivo'); era = unica_gente.balcao, unica_gente._mercador; unica_gente.balcao, unica_gente._mercador = lambda *x: 0.01, lambda *x: m
    try: R['a mercadora puxa para o lado dela'] = 'do preço para o lado dela, na compra' in unica_gente.balcao_diz(E, pid)
    finally: unica_gente.balcao, unica_gente._mercador = era
    fonte = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'fala.py'), encoding='utf-8').read(); R['"passos", e não "passo(s)"'] = 'passo(s)' not in fonte
    R['a única não acaba em vírgula'] = agora._faz_unica({}, dict(k='x', nome='o Vento na Cara', forma='fazer vento', faz='recua sem golpe livre; no ermo, `fazer vento`'))[1] == 'recua sem golpe livre; no ermo'
    return _fim('ET3 A FRASE CERTA', R)


def et4():
    import batida, viagem
    R = {}; E, pid = mundo(); e = next(k for k, l in E['lugares'].items() if l.get('tipo') == 'estrada' and l.get('longe') == 2 and not l.get('fechada')); a, b = E['lugares'][e]['ponta'][:2]
    era, passa = viagem._encontro, ato.passa; viagem._encontro = lambda *x, **k: None
    try:
        for bloco, que in ((2, 'no último bloco'), (1, 'no meio')):
            E, pid = mundo(); _solta(E, pid, a); conta = []
            def anda1(*x, **k): conta.append(1); return passa(*x, **k)[0], 'Prova está com fome' if len(conta) == bloco else None
            ato.passa = anda1; t = str(quieto(viagem.ir, E, pid, b)); chegou = E['gente'][pid]['lugar'] == b
            R[f'a fome que chega {que}'] = (chegou and 'No caminho: Prova está com fome' in t) if bloco == 2 else (not chegou and 'com 1 de 2 blocos andados' in t)
    finally: viagem._encontro, ato.passa = era, passa
    E, pid = mundo(); outro = next(k for k, p in E['gente'].items() if p.get('lugar') == a and k != pid and p['estado'] == 'vivo'); L = dict(mod='acompanha', fase='aberta', de=outro, onde=a, destino=b, est=e, ate=999)
    _solta(E, pid, a); antes = batida.como(E, pid, L); estado.aplica(E, 'mestre', [['pessoa', k, 'lugar', 'poe', b] for k in (pid, outro)], texto='a prova'); depois = batida.como(E, pid, L)
    R['antes de ir, manda viajar'] = 'viagem.py ir' in antes; R['quem já chegou só entrega'] = 'viagem.py ir' not in depois and '`porta.py faz`' in depois
    return _fim('ET4 A ESTRADA', R)


def et5():
    import porta
    R = {}; E, pid = mundo(); era = porta.lar; porta.lar = lambda *a, **k: dict(de=pid, ate=None)
    try: L = porta.aqui(E, ['**Coval** · comida no lugar: 10 · não há cama: dorme-se no chão', '- comer: 1 de prata', '- dormir: no chão'])
    finally: porta.lar = era
    R['a mesa não se contradiz'] = 'dorme-se no chão' not in '\n'.join(L) and any('cama sem pagar' in x for x in L)
    lid = next(k for k, l in sorted(E['lugares'].items()) if l.get('pop') and k not in (E['gente'][pid]['lugar'],)); _solta(E, pid, lid); porta.lar = lambda *a, **k: None
    try:
        diz = {}
        for ha in (True, False): E['lugares'][lid]['cama'] = ha; diz[ha] = porta.ver(E, pid).split('\n')[0]
        E['gente'][pid]['marca']['caca'] = dict(ermo=next(k for k, l in sorted(E['lugares'].items()) if l.get('tipo') == 'ermo'), casa=lid, quer='caça', alvo=None, restam=1, com=[], fase='procura', encontro=None); fora = porta.ver(E, pid)
    finally: porta.lar = era
    R['a cama que não há não se diz paga, e no mato não se diz nenhuma'] = 'cama e comida se pagam' in diz[True] and 'dorme-se no chão' in diz[False] and 'cama' not in fora
    return _fim('ET5 A CASA DOS SEUS', R)


def et6():
    import caca, turno, viagem
    R = {}; E, pid = mundo(); e = next(k for k, l in E['lugares'].items() if l.get('tipo') == 'estrada' and l.get('longe') == 3 and not l.get('fechada') and any(caca.ermos(E, x) for x in l['ponta'][:2])); a, b = E['lugares'][e]['ponta'][:2]
    if not caca.ermos(E, a): a, b = b, a
    _solta(E, pid, a); n0 = len(E['_novos']); era, passa = viagem._encontro, ato.passa; viagem._encontro = lambda *x, **k: None
    try:
        conta = []
        def anda1(*x, **k): conta.append(1); return passa(*x, **k)[0], 'Prova está com fome' if len(conta) == 2 else None
        ato.passa = anda1; quieto(viagem.ir, E, pid, b); na_estrada = turno.mesa(E); meio = turno.fatos(E['_novos'][n0:], eu=pid); quieto(viagem.segue, E, pid) if hasattr(viagem, 'segue') else quieto(viagem.anda, E, pid)
    finally: viagem._encontro, ato.passa = era, passa
    R['na estrada, a mesa não mostra a caça da vila que ficou'] = '## A caça e a coleta' not in na_estrada and '(saiu ' in na_estrada and '(mora ' not in na_estrada; R['e na vila mostra'] = '## A caça e a coleta' in turno.mesa(dict(E, gente={**E['gente'], pid: dict(E['gente'][pid], lugar=a)}))
    evs = E['_novos'][n0:]; F = turno.fatos(evs, eu=pid); andou = [x for x in F if ' anda ' in x]
    R['no meio, a estrada é uma linha, a do último bloco'] = len([x for x in meio if ' anda ' in x]) == 1 and any('2 de 3 blocos' in x for x in meio); R['quem chegou tem a saída e a chegada'] = not andou and any(' sai ' in x for x in F) and any(' chega' in x for x in F)
    ev = dict(id=1, dia=3, bloco=1, tipo='forjar', onde=b, quem=['um ferreiro'], efeitos=[], texto='Simão escolhe o efeito de machado Comum'); R['o efeito que o ferreiro de longe gravou não é fato do turno'] = 'Simão' not in ' '.join(turno.fatos([ev], eu=pid)) and 'Simão' in ' '.join(turno.fatos([dict(ev, quem=[pid])], eu=pid))
    ev = dict(id=1, dia=3, bloco=0, tipo='missao', onde=b, quem=[], efeitos=[], texto='a missão m1 venceu no quadro, sem ninguém'); R['o papel que caducou noutra vila não é fato do turno'] = 'venceu' not in ' '.join(turno.fatos([ev], eu=pid, lid=a)) and 'venceu' in ' '.join(turno.fatos([ev], eu=pid, lid=b))
    evs = [dict(id=i, dia=3, bloco=i, tipo=t, onde=a, quem=[pid], efeitos=[], texto=x) for i, (t, x) in enumerate((('viagem', 'Prova anda na estrada (1 de 5 blocos)'), ('missao', 'a missão m1 venceu'), ('viagem', 'Prova anda na estrada (3 de 5 blocos)'), ('viagem', 'Prova chega a Tal')))]
    R['nem com outro fato no meio do caminho'] = [x for x in turno.fatos(evs, eu=pid) if ' anda ' in x] == [] and len(turno.fatos(evs, eu=pid)) == 2 and len([x for x in turno.fatos(evs[:3], eu=pid) if ' anda ' in x]) == 2
    return _fim('ET6 O QUE SE LÊ DEPOIS DA ESTRADA', R)


def et7():
    import frentes, turno
    R = {}; E, pid = mundo(); fid = next(k for k, f in frentes.todas(E).items() if f['molde'] == 'horda'); f = frentes.todas(E)[fid]; lid = f['onde']; longe = next(k for k, l in E['lugares'].items() if l.get('tipo') in ('vila', 'aldeia', 'cidade') and k != lid)
    _solta(E, pid, lid); antes = '\n'.join(turno._aqui(E)); E['lugares'][lid]['cama'] = False; dia = E['relogio']['dia']; f.update(passo=6, fim='desfecho', ult=dia); t = '\n'.join(turno._aqui(E))
    R['o lugar que caiu o diz a quem chega'] = 'O que aconteceu aqui' not in antes and f'**O que aconteceu aqui** (Dia {dia}): {f["passos"][-1]}' in t; R['sem cama no lugar, dormir é no chão'] = '- dormir: no chão, sem pagar; cada bloco tira 2 de sono' in t and 'no chão, 2' not in t
    R['e a frente que acabou diz como'] = f"(chegou ao fim: {f['passos'][-1]})" in frentes.diz(E, pid, fid); _solta(E, pid, longe)
    R['noutra vila, a mesa é a de sempre'] = 'O que aconteceu aqui' not in '\n'.join(turno._aqui(E))
    return _fim('ET7 O LUGAR QUE CAIU', R)


def et8():
    import batida, caixa, porta
    R = {}; E, pid = mundo(); de, al = [k for k, g in sorted(E['gente'].items()) if g['estado'] == 'vivo' and k != pid][:2]; lid = E['gente'][pid]['lugar']; dia = E['relogio']['dia']
    L = dict(id='b1', xid='cx9001', mod='divida', onde=lid, desde=dia, ate=dia + 9, fase='pedida', ev0=0, de=de, alvo=al, valor=20, contra=30, paga=3)
    E['mundo'].setdefault('caixa', {})['cx9001'] = dict(de=de, pede='x', prazo=dia + 3, opcoes=batida._opcoes(E, pid, L), padrao='c', motivo=batida._motivo(E, pid, L), desde=dia, fim=None); E['gente'][pid]['marca']['porta'] = dict(E['gente'][pid]['marca'].get('porta') or {}, L=L)
    pc = lambda t: re.findall(r'\d+%', t); linha = lambda: next(x for x in caixa.linhas(E) if 'cx9001' in x); antes = linha(); E['gente'][pid]['corpo'] = dict(fome=9, sono=9, cansaco=9); depois = linha(); viva = batida.chance_diz(E, pid, L)
    R['a caixa diz a chance do corpo de agora'] = pc(antes) != pc(depois) and set(pc(viva)) == set(pc(depois)); R['com o dia da conta, e não "hoje"'] = f'no Dia {dia}, ' in depois and 'hoje, ' not in depois
    R['o pedido dos outros fica como foi escrito'] = batida.fresco(E, 'cx9002', antes) == antes
    E['mundo']['caixa']['cx9001']['prazo'] = dia; R['o pedido que vence hoje segura o turno de quem vive, e não o de quem morreu'] = bool(caixa.recusa_fecha(E)); E['gente'][pid]['estado'] = 'morto'; R['o pedido que vence hoje segura o turno de quem vive, e não o de quem morreu'] &= not caixa.recusa_fecha(E); E['gente'][pid]['estado'] = 'vivo'
    import missoes
    from provas_acertos import recusa
    E['mundo']['caixa']['cx9001']['prazo'] = dia + 9; E['turno']['respondidas'].append(dict(n=1, texto='[cx9001] a prova', cod='a', opcao='a', caixa='cx9001')); x = ' '.join(caixa.recusa_fecha(E)); R['a resposta dada e não cumprida segura o turno, e diz o que cumprir'] = '`caixa.py responde cx9001 a`' in x
    E['turno']['perguntas'].append(dict(n=2, texto='[cx9001] a prova', opcoes=dict(a='a'), caixa='cx9001')); R['perguntada de novo, não segura'] = not caixa.recusa_fecha(E); E['turno']['perguntas'].pop(); E['turno']['respondidas'].pop()
    E['mundo'].setdefault('missoes', {})['m9001'] = dict(estado='falhou', quem=pid, prazo=dia - 1, onde=lid, tipo='entrega', de=de, para=pid, alvo='erva:0', n=1, paga=1); R['a missão que venceu diz o dia'] = f'o prazo dela era o Dia {dia - 1}' in str(recusa(lambda: missoes.entrega(E, pid, 'm9001')))
    er = next(k for k, l in sorted(E['lugares'].items()) if l.get('tipo') == 'ermo'); E['mundo']['missoes']['m9002'] = dict(estado='tomada', quem=pid, prazo=dia + 9, onde=lid, tipo='entrega', de=de, para=pid, alvo='sal', n=1, paga=0); E['gente'][pid]['carga']['sal'] = 5
    E['gente'][pid]['marca']['caca'] = dict(ermo=er, casa=lid, quer='caça', alvo=None, restam=1, com=[], fase='procura', encontro=None); t = str(recusa(lambda: missoes.entrega(E, pid, 'm9002'))); R['de dentro do mato não se entrega na vila'] = 'está fora' in t and E['mundo']['missoes']['m9002']['estado'] == 'tomada'; E['gente'][pid]['marca'].pop('caca')
    linha = lambda: next(x for x in missoes.mesa(E) if 'm9002' in x); R['a missão pronta diz que está pronta'] = '**pronta**' in linha() and 'caca.py' not in linha(); E['gente'][pid]['carga']['sal'] = 0; R['a missão pronta diz que está pronta'] &= '**pronta**' not in linha()
    import cria
    E['mundo']['caixa']['cx9001'].update(padrao='c', fim=None, efeitos={'a': [], 'b': [], 'c': [['pessoa', pid, 'fama', 'soma', -1]]}); E['turno']['perguntas'].append(dict(n=2, texto='[cx9001] a prova', opcoes=dict(a='a'), caixa='cx9001')); fama = E['gente'][pid].get('fama'); E['gente'][pid]['estado'] = 'morto'; cria._deixa_cadeira(E, [pid])
    R['quem nasce depois não acha na caixa o que se pedia ao morto'] = not caixa.abertos(E) and E['gente'][pid].get('fama') == fama and not any(q.get('caixa') for q in E['turno']['perguntas'])
    return _fim('ET8 O PEDIDO QUE ESPERA', R)


def et9():
    import caca, regiao, viagem
    from provas_acertos import recusa
    R = {}; E, pid = mundo(); viva = lambda x: [b for b in caca.coleta_teto(E, x)]
    lid, bem = next((k, b) for k, l in sorted(E['lugares'].items()) if l.get('pop') and len(caca.ermos(E, k)) > 1 for b in ('erva:0', 'madeira:0', 'metal:0') if len([x for x in caca.ermos(E, k) if b in viva(x)]) == 1)
    _solta(E, pid, lid); ermos = caca.ermos(E, lid); com = next(x for x in ermos if bem in viva(x)); nome = E['lugares'][com]['nome']; era, caca._anda = caca._anda, lambda E, pid, L: dict(texto='')
    try:
        quieto(caca.coletar, E, pid, bem, None, 1); R['de dois ermos, só um tem o que se pediu: é a ele que se vai'] = (caca.saida(E['gente'][pid]) or {}).get('ermo') == com
    finally: caca._anda = era
    E, pid = mundo(); _solta(E, pid, lid); R['o que não há em ermo nenhum, a recusa diz'] = 'nenhum ermo perto' in str(recusa(lambda: caca.coletar(E, pid, 'osso:2', None, 1))) or 'não se coleta' in str(recusa(lambda: caca.coletar(E, pid, 'osso:2', None, 1)))
    R['a matéria e o ermo pelo nome'] = caca.pelo_nome(E, pid, 'coletar', ['erva', 'Comum'] + nome.split()) == ['erva:0', com] and caca.pelo_nome(E, pid, 'sair', [nome]) == [com] and caca.pelo_nome(E, pid, 'coletar', ['erva:0', com]) == ['erva:0', com] and caca.pelo_nome(E, pid, 'coletar', ['erva']) == ['erva:0']
    viz = [o for _, o in regiao.estradas(E, lid)]; longe = next(k for k, l in sorted(E['lugares'].items()) if regiao.povoado(E, k) and k != lid and k not in viz and regiao.caminho(E, lid, k)); t = str(recusa(lambda: viagem.ir(E, pid, E['lugares'][longe]['nome'])))
    R['a vila a duas estradas: a recusa diz por onde'] = 'vai-se por ' in t and f'`viagem.py ir {regiao.caminho(E, lid, longe)[0][1]}`' in t
    ab, (e, o2) = next((k, x) for k, l in sorted(E['lugares'].items()) if regiao.povoado(E, k) and len(regiao.estradas(E, k)) > 1 for x in regiao.estradas(E, k)); _solta(E, pid, ab); E['lugares'][e]['fechada'] = dict(por='a prova'); t = str(recusa(lambda: viagem.ir(E, pid, o2)))
    volta = regiao.caminho(E, ab, o2); R['a estrada fechada diz a volta, se há'] = 'está FECHADA' in t and ('Vai-se ' in t) == bool(volta); E['lugares'][e]['fechada'] = None
    import bichos, provas_leitura as PL
    S = PL.abre([PL.heroi()], bichos.bando('lobo', estado.sorte_fixa(E, 'a prova'), n=2), 'perto'); o = lambda q: (luta.ordem(S, f'Prova: {q}'), {k: v for k, v in S['ordens']['Prova'].items() if k in ('acao', 'alvo', 'postura') and v})[1]
    R['atacar com `sempre` no fim é atacar'] = o('atacar lobo 2 sempre') == o('atacar lobo 2') and o('atacar lobo 2 agressiva sempre') == o('atacar lobo 2 agressiva') and o('atacar sempre') == o('atacar')
    return _fim('ET9 PELO NOME, E POR ONDE', R)


def et10():
    import fio, gente, tabelas_lacos
    from provas_acertos import recusa
    R = {}; E, pid = mundo(); q = next(k for k, g in sorted(E['gente'].items()) if k != pid and g.get('estado') == 'vivo' and not g.get('jogador') and not gente.opiniao(E, k, pid)[0]); _solta(E, pid, E['gente'][q]['lugar'], prata=50)
    F = dict(pid=pid, abertas=0, fim=None, camadas=[dict(k='lembra', quem=q, onde=E['gente'][q]['lugar'])], antepassado=dict(diz='a casa dos Prova'), heranca=dict(nome='a Prova', onde=None, quem=None)); E['mundo'].setdefault('oculto', {})[fio.chave(pid)] = F
    R['quem não tem mágoa, a pista é a de sempre'] = str(fio.pista(E, F)).endswith('e lembra')
    estado.aplica(E, 'mestre', gente.lembra(E, q, pid, 'mandou-me calar', -1), texto='a prova'); t = str(recusa(lambda: fio.investigar(E, pid)))
    R['a pista avisa antes da viagem que ela não vai contar'] = 'não conta' in str(fio.pista(E, F)); R['a recusa diz o porquê e o que desfaz'] = 'mandou-me calar' in t and f'gente.py presente {q}' in t and 'dele não deixa' not in t
    estado.aplica(E, 'laco', gente.lembra(E, q, pid, 'me deu um presente (5 de prata)', next(w for lim, w in tabelas_lacos.PRESENTE if 5 <= lim)), texto='a prova'); R['e o presente desfaz, como ela disse'] = str(fio.pista(E, F)).endswith('e lembra')
    frase = lambda tipo, nome: ' '.join(fio.abre_ef(E, dict(F, abertas=1, dias=[], camadas=[dict(k='lembra'), dict(k='investiga'), dict(k='limpa')], heranca=dict(tipo=tipo, nome=nome, masmorra=E['gente'][q]['lugar'])))[1])
    R['o selo e os papéis estão; a bigorna está'] = 'os papéis da casa estão ' in frase('selo', 'o selo e os papéis da casa') and 'a bigorna da casa está ' in frase('bigorna', 'a bigorna da casa')
    return _fim('ET10 A MÁGOA DE QUEM LEMBRA', R)


def et11():
    import regiao, viagem
    R = {}; E, pid = mundo(); lid, (e, o) = next((l, x[0]) for l in sorted(E['lugares']) if E['lugares'][l].get('tipo') not in ('estrada', 'ermo') for x in [regiao.estradas(E, l)] if x and E['lugares'][l].get('pop')); _solta(E, pid, lid); E['gente'][pid]['atributos']['Agilidade'] = 90
    E['gente'][pid].setdefault('marca', {})['viagem'] = dict(sai=lid, para=o, estrada=e, com=[], feitos=2, longe=4, fase='encontro', encontro=dict(tipo='bicho', especie='lobo', n=1, viu='eles', escuro=False)); antes = estado.agora(E)
    t = str(viagem.le(E, pid)); m = re.search(r'contra (\d+)[):,]', t); R['do bicho, a mesa conta a fuga, como conta do bando'] = 'a sua Agilidade, 2d20' in t and bool(m)
    import random; rs = random.Random(7); fora = []         # (o jogador de magia) a chance pronta é a dos dados que a própria tela escreve (4.000 rolagens de cada)
    for ag in (30, 45, 60, 75):
        E['gente'][pid]['atributos']['Agilidade'] = ag; u = re.search(r'2d20 \+ (?:(\d)d6)?(?:\+?(1d3))?(?: \+ )?(−?\d+), contra (\d+), (\d+)%', str(viagem.le(E, pid)))
        q = u and sum(rs.randint(1, 20) + rs.randint(1, 20) + sum(rs.randint(1, 6) for _ in range(int(u[1] or 0))) + (rs.randint(1, 3) if u[2] else 0) + int(u[3].replace('−', '-')) >= int(u[4]) for _ in range(4000)) / 40; fora.append((ag, u and u[0], q and abs(q - int(u[5])) <= 3))
    R[f'e a chance em cem está certa ({fora})'] = all(z[2] for z in fora); E['gente'][pid]['atributos']['Agilidade'] = 90
    x = str(quieto(viagem.fugir, E, pid)); R['e é contra esse número que se rola'] = bool(m) and f'contra {m[1]}' in x; R['a volta leva os blocos da ida'] = 'Fugiu' in x and estado.agora(E) - antes == 2 and '2 blocos de estrada' in x; R['e chega'] = not E['gente'][pid]['marca'].get('viagem') and E['gente'][pid]['lugar'] == lid
    return _fim('ET11 A FUGA NA ESTRADA', R)


def et12():
    import json, regiao, viagem
    R = {}; E, pid = mundo(); lid, (e, o) = next((l, x[0]) for l in sorted(E['lugares']) if E['lugares'][l].get('tipo') not in ('estrada', 'ermo') for x in [regiao.estradas(E, l)] if x and E['lugares'][l].get('pop')); _solta(E, pid, lid); E['gente'][pid]['atributos']['Agilidade'] = 90
    E['gente'][pid].setdefault('marca', {})['viagem'] = dict(sai=lid, para=o, estrada=e, com=[], feitos=2, longe=4, fase='encontro', encontro=dict(tipo='bicho', especie='lobo', n=1, viu='eles', escuro=False)); nome = E['gente'][pid]['nome']; quieto(viagem.atacar, E, pid); antes = estado.agora(E); fim = ''; t = ''
    for _ in range(30):
        if E['gente'][pid]['marca'].get('viagem', {}) is None or 'viagem' not in E['gente'][pid]['marca'] or E['gente'][pid]['marca']['viagem'].get('fase') != 'luta': break
        try: t = str(quieto(viagem.luta, E, pid, [f'{nome}: fugir']))
        except SystemExit: t = str(quieto(viagem.luta, E, pid, []))      # (já tentou correr nesta rodada: a luta anda até a próxima)
    vivo = E['gente'][pid]['estado'] == 'vivo'; R['a luta largada devolve à vila de onde saiu'] = vivo and not E['gente'][pid]['marca'].get('viagem') and E['gente'][pid]['lugar'] == lid
    R['e a volta leva os blocos da ida'] = estado.agora(E) - antes == 2 and 'campo: volta para' in t and '2 blocos de estrada' in t; R['o estado fica inteiro'] = not estado.valida(E)
    return _fim('ET12 PERDER A ESTRADA', R)


def et13():
    import missoes, porta, regiao
    from provas_acertos import recusa
    R = {}; E, pid = mundo(); lid, o = next((l, x[0][1]) for l in sorted(E['lugares']) if regiao.povoado(E, l) for x in [regiao.estradas(E, l)] if x); de = next(k for k, q in sorted(E['gente'].items()) if q['lugar'] == lid and q['estado'] == 'vivo' and k != pid and (q.get('moedas') or 0) >= 5); dia = E['relogio']['dia']; velho = missoes.confere
    for t_, alvo in (('caça', 'corça'), ('entrega', 'sal')):
        F, _ = mundo(); F['mundo'].setdefault('missoes', {})['m9003'] = dict(estado='tomada', quem=pid, prazo=dia + 9, onde=lid, tipo=t_, de=de, para=pid, alvo=alvo, n=1, paga=5, ev0=0, perto=True, desde=dia); _solta(F, pid, o, carga={'sal': 2}); p0 = F['gente'][pid]['moedas']
        missoes.confere = lambda E, mid, pid: (True, '1 de 1')
        try:
            t = str(recusa(lambda: missoes.entrega(F, pid, 'm9003'))); linha = next((x for x in missoes.mesa(F) if 'm9003' in x), ''); R[f'{t_}: de longe, a recusa diz onde'] = f"se entrega {estado.em(F, lid)}" in t and 'viagem.py ir' in t and F['gente'][pid]['moedas'] == p0 and F['mundo']['missoes']['m9003']['estado'] == 'tomada'
            R[f'{t_}: e a mesa também'] = f"**pronta**: entrega-se {estado.em(F, lid)}" in linha; _solta(F, pid, lid); linha = next((x for x in missoes.mesa(F) if 'm9003' in x), ''); R[f'{t_}: lá, entrega e recebe'] = '**pronta**' in linha and 'entrega-se' not in linha and 'cumprida' in str(quieto(missoes.entrega, F, pid, 'm9003')) and F['gente'][pid]['moedas'] == p0 + 5
        finally: missoes.confere = velho
    return _fim('ET13 ONDE SE ENTREGA', R)


def et14():
    import porta, regiao, viagem
    R = {}; E, pid = mundo(); lid, (e, o) = next((l, x[0]) for l in sorted(E['lugares']) if regiao.povoado(E, l) for x in [regiao.estradas(E, l)] if x); q = next(k for k, g in sorted(E['gente'].items()) if g['lugar'] == lid and g['estado'] == 'vivo' and k != pid)
    _solta(E, pid, lid); velho = porta.criou, porta.vale; porta.criou, porta.vale = (lambda E, p: [q] if p == pid else []), (lambda E: True)
    try:
        R['na vila dele, há casa'] = bool(porta.lar(E, pid)); ida = lambda a, b: (E['gente'][pid]['marca'].__setitem__('viagem', dict(sai=a, para=b, estrada=e, com=[q], feitos=1, longe=1, fase='anda', encontro=None)), quieto(viagem.chega, E, pid))
        ida(lid, o); R['levado na viagem, não leva a casa junto'] = E['gente'][q]['lugar'] == o and porta.lar(E, pid) is None; ida(o, lid); R['de volta, a casa é a de sempre'] = E['gente'][q]['lugar'] == lid and bool(porta.lar(E, pid)) and not estado.valida(E)
    finally: porta.criou, porta.vale = velho
    return _fim('ET14 A CASA NÃO VIAJA', R)


def _na_estrada(esp='lobo', n=1, **k):
    """quem nasceu agora, diante de um bicho, na primeira estrada do lugar"""
    import regiao
    E, pid = mundo(); lid, (e, o) = next((l, x[0]) for l in sorted(E['lugares']) if regiao.povoado(E, l) for x in [regiao.estradas(E, l)] if x); _solta(E, pid, lid)
    E['gente'][pid].setdefault('marca', {})['viagem'] = dict(sai=lid, para=o, estrada=e, com=[], feitos=1, longe=4, fase='encontro', encontro=dict(dict(tipo='bicho', especie=esp, n=n, viu='eles', escuro=False), **k)); return E, pid, lid


def et15():
    """(o jogador de guerra) a luta da estrada rodada pelo `ato.py luta roda` e largada: o `viagem.py segue` recusava antes de gravar as contas, e ele ficava preso na estrada para sempre"""
    import ato, json, viagem
    R = {}; E, pid, lid = _na_estrada(); E['gente'][pid]['atributos']['Agilidade'] = 90; nome = E['gente'][pid]['nome']; quieto(viagem.atacar, E, pid); arq = estado.arq_abre(E['gente'][pid]['marca']['viagem']['luta']); t = ''
    for _ in range(30):
        try: t = str(quieto(ato.luta_roda, E, arq, [f'{nome}: fugir']))
        except SystemExit: t = str(quieto(ato.luta_roda, E, arq, []))
        if 'FIM: ' in t: break
    R['a luta acaba, e a tela diz que faltam as contas'] = '`viagem.py segue`' in ato._contas(E, t) and E['gente'][pid]['estado'] == 'vivo'
    x = str(quieto(viagem.segue, E, pid)); R['o segue faz as contas e o leva de volta'] = 'campo: volta para' in x and not E['gente'][pid]['marca'].get('viagem') and E['gente'][pid]['lugar'] == lid and not estado.valida(E)
    import caca
    for nome_, abre, fecha_ in (('na estrada', None, viagem.segue), ('na caça', 'caca', caca.volta)) * 8:      # quem morre na luta rodada por ali: a ordem dita fecha as contas, e o estado fica inteiro para quem nasce depois
        if f'quem morre {nome_}: a ordem dita fecha as contas' in R: continue      # (com 5 de PV ainda se vence às vezes: tenta-se até ele cair)
        E, pid, lid = _na_estrada('lobo', 6)
        if abre:
            er = next(k for k, l in sorted(E['lugares'].items()) if l.get('tipo') == 'ermo' and (l.get('bichos') or {}).get('lobo', 0) >= 3); E['gente'][pid]['marca']['viagem'] = None; E['gente'][pid]['marca']['caca'] = dict(ermo=er, casa=lid, quer='caça', alvo=None, restam=1, com=[], fase='encontro', encontro=dict(especie='lobo', n=3, viu='bicho', margem=0, escuro=False)); quieto(caca.atacar, E, pid)
        else: quieto(viagem.atacar, E, pid)
        E['gente'][pid]['pv'] = 5; ch = abre or 'viagem'; arq = estado.arq_abre(E['gente'][pid]['marca'][ch]['luta']); S = json.load(open(arq, encoding='utf-8')); S['L'][0]['pv'] = 5; json.dump(S, open(arq, 'w', encoding='utf-8'), ensure_ascii=False); t = ''
        for _ in range(60):
            t = str(quieto(ato.luta_roda, E, arq, []))
            if 'FIM: ' in t: break
        if E['gente'][pid]['estado'] != 'morto': continue
        t = ato._contas(E, t); quieto(fecha_, E, pid); R[f'quem morre {nome_}: a ordem dita fecha as contas'] = f"`{ch}.py " in t and not isinstance((E['gente'][pid].get('marca') or {}).get(ch), dict) and not estado.valida(E)
    R['as duas mortes foram vistas'] = sum('quem morre' in k for k in R) == 2
    return _fim('ET15 NINGUÉM FICA PRESO NA ESTRADA', R)


def et16(N=60):
    """(o jogador de guerra) A CONTA DO ENCONTRO: a chance de vencer e de morrer vai à tela antes da escolha, e é a das lutas de verdade daquele cenário"""
    import bichos, caca, leitura, luta, porta, random, viagem
    R = {}; k = max(150, 3 * N); pior = 0; liga = leitura.LIGADA; leitura.LIGADA = True
    try:
        for esp, n in (('ratazana', 3), ('javali', 1), ('lobo', 1), ('corça', 1)):
            E, pid, _ = _na_estrada(esp, n); luta.semente(5); st = random.getstate(); t = viagem.le(E, pid); m = re.search(r'A CONTA, com o corpo de agora e só atacando: de cada 100 lutas como esta, você vence (\d+) e morre em (\d+)', t); R[f'{esp}: a tela diz'] = bool(m); d1 = luta.D.d(1000); luta.semente(5); R[f'{esp}: e o dado do jogo não anda'] = d1 == luta.D.d(1000) and random.getstate() == st
            if not m: continue
            v = mo = 0
            for i in range(k):
                luta.semente(9000 + i); S = luta.nova([dict(estado.lutador(E, pid), controla=True)], bichos.bando(esp, random.Random(i), n=n), quieto=True, inicio='perto'); luta.corre(S, interativo=False); v += S['fim'] == 'A'; mo += S['L'][0]['estado'] == 'morto'
            dif = max(abs(int(m[1]) - 100 * v / k), abs(int(m[2]) - 100 * mo / k)); pior = max(pior, dif); R[f'{esp}: {m[1]} e {m[2]}, contra {100 * v / k:.0f} e {100 * mo / k:.0f} em {k} lutas'] = dif <= 14
            R[f'{esp}: briga de morte, quando é'] = ('BRIGA DE MORTE' in t) == (int(m[2]) >= 25) or abs(int(m[2]) - 25) <= 1
        E, pid, _ = _na_estrada('javali', 1); t = viagem.le(E, pid); m = re.search(r'contra (\d+), (\d+)%', t); p = E['gente'][pid]; p['atributos']['Agilidade'] = 90; m2 = re.search(r'contra (\d+), (\d+)%', viagem.le(E, pid)); R['a fuga diz a chance em cem, e quem corre mais escapa mais'] = bool(m and m2) and int(m2[2]) > int(m[2])
        E, pid, lid = _na_estrada('lobo', 4, viu='nós'); t = viagem.le(E, pid); R['quem viu primeiro volta sem teste, e a tela o diz'] = 'sem teste)' in t; d0 = len(E['turno']['dados']); x = str(quieto(viagem.fugir, E, pid)); R['e volta mesmo'] = 'sem ser visto' in x and E['gente'][pid]['lugar'] == lid and not E['gente'][pid]['marca'].get('viagem') and len(E['turno']['dados']) == d0 and not estado.valida(E)
        E, pid, _ = _na_estrada(); leitura.LIGADA = False; R['com a leitura desligada, cala'] = 'A CONTA' not in viagem.le(E, pid)
    finally: leitura.LIGADA = liga
    print(f'        ET16, a maior diferença: {pior:.0f} em 100'); return _fim('ET16 A CONTA DO ENCONTRO', R)


def et17():
    """(o jogador de guerra) quem pagou o soldo de alguém não sai sem ele por esquecimento, e a mesa diz onde ele ficou"""
    import contrato, regiao, viagem
    R = {}; E, pid, lid = _na_estrada(); E['gente'][pid]['marca']['viagem'] = None; o = regiao.estradas(E, lid)[0][1]; q = next(k for k, g in sorted(E['gente'].items()) if g['lugar'] == lid and g['estado'] == 'vivo' and k != pid); velho = contrato._a_soldo; contrato._a_soldo = lambda E, eu: [q]
    try:
        t = viagem.espera_quem(E, pid, o); R['para e pergunta, com as duas ordens'] = f'`viagem.py ir {o} com={q}`' in t and f'`viagem.py ir {o} sozinho`' in t; R['com ele, segue'] = viagem.espera_quem(E, pid, o, [q]) == ''
        R['ali, a mesa diz como se leva'] = f'com={q}' in contrato._onde_diz(E, pid, q); E['gente'][pid]['lugar'] = o; R['longe, diz onde ficou'] = 'ficou ' in contrato._onde_diz(E, pid, q) and not viagem.espera_quem(E, pid, lid)
    finally: contrato._a_soldo = velho
    return _fim('ET17 O SOLDO PAGO NÃO FICA PARA TRÁS', R)


def et18():
    """(o jogador de guerra) a mesma conta em toda tela: a pergunta do pedido e a caixa; a caça também diz a conta e a fuga em cem, e o dado foge nessa medida; o jeito da técnica sai uma vez só"""
    import batida, caca, caixa, evolui, leitura, masmorra, turno
    R = {}; E, pid = mundo(); de, al = [k for k, g in sorted(E['gente'].items()) if g['estado'] == 'vivo' and k != pid][:2]; lid = E['gente'][pid]['lugar']; dia = E['relogio']['dia']; pc = lambda t: re.findall(r'\d+%', t)
    L = dict(id='b1', xid='cx9001', mod='divida', onde=lid, desde=dia, ate=dia + 9, fase='pedida', ev0=0, de=de, alvo=al, valor=20, contra=30, paga=3); ops = batida._opcoes(E, pid, L)
    E['mundo'].setdefault('caixa', {})['cx9001'] = dict(de=de, pede='x', prazo=dia + 3, opcoes=ops, padrao='c', motivo=batida._motivo(E, pid, L), desde=dia, fim=None); E['gente'][pid]['marca']['porta'] = dict(E['gente'][pid]['marca'].get('porta') or {}, L=L)
    E['turno']['perguntas'].append(dict(n=7, texto='[cx9001] a prova', opcoes=dict(ops), caixa='cx9001')); acha = lambda: next(x for x in turno.lista_perguntas(E['turno'], E) if 'cx9001' in x); antes = acha(); E['gente'][pid]['corpo'] = dict(fome=9, sono=9, cansaco=9); depois = acha()
    linha = next(x for x in caixa.linhas(E) if 'cx9001' in x); R['a pergunta do pedido muda com o corpo, e diz o que a caixa diz'] = pc(antes) != pc(depois) and bool(pc(depois)) and set(pc(depois)) <= set(pc(linha))
    R['o jeito sai uma vez só'] = evolui.inteiro('a Estocada Longa, seguida', 'seguido') == 'a Estocada Longa, seguida' and evolui.inteiro('estocada_longa', 'seguido').count('seguid') == 1
    E, pid = mundo(); er = next(k for k, l in sorted(E['lugares'].items()) if l.get('tipo') == 'ermo'); liga = leitura.LIGADA; leitura.LIGADA = True
    try:
        for viu in ('bicho', 'caçador'):
            enc = dict(especie='lobo', n=1, viu=viu, margem=2, persegue=True, escuro=False); E['gente'][pid]['marca']['caca'] = dict(ermo=er, casa=E['gente'][pid]['lugar'], quer='caça', alvo=None, restam=1, com=[], fase='encontro', encontro=enc); t = str(caca._le_encontro(E, pid, enc, 1)); R[f'na caça, quando viu {viu}, a conta vem antes'] = 'A CONTA, com o corpo de agora' in t
            if viu == 'caçador':
                E['gente'][pid]['pv'] = estado.pv_max(E['gente'][pid]); velho = masmorra._de_tras; masmorra._de_tras = lambda E, k: True
                try: x = str(caca._le_encontro(E, pid, dict(enc, margem=20), 1)); y = str(caca._le_encontro(E, pid, dict(enc, margem=0), 1))
                finally: masmorra._de_tras = velho
                R['quem atira lê a conta de abrir longe, e do alto quando pode'] = 'atacar inicio=longe vantagem=alto`, com o corpo' in x and 'atacar inicio=longe`, com o corpo' in y and 'inicio=longe`' not in t
            m = re.search(r'contra (\d+), (\d+)% de escapar', t)
            if viu == 'bicho':
                import teste
                foi = sum(teste.rola(E, 'fugir', 'Agilidade', int(m[1]), mais=caca._soma(E, E['gente'][pid], 'fuga'), quem=pid)['passou'] for _ in range(1500)) / 15 if m else 0; R['e a fuga diz a chance em cem, a do dado'] = bool(m) and abs(foi - int(m[2])) <= 5
    finally: leitura.LIGADA = liga
    return _fim('ET18 A MESMA CONTA EM TODA TELA', R)


def et19():
    """(o jogador de guerra) as masmorras que só dão para o mato: de alguma vila se desce a cada uma, pelos blocos do mato mais os dela; e o `ver` e o quadro dizem o perigo do tipo de lugar, sem contar o que há nas salas"""
    import leitura, masmorra, missoes, porta
    R = {}; E, pid = mundo(); Ls = E['lugares']; vilas = [k for k in Ls if Ls[k].get('tipo') in porta.M.POVOADOS]; todas = [k for k in Ls if Ls[k].get('tipo') == 'masmorra']; de = {m: [v for v in vilas if m in masmorra.masmorras(E, v)] for m in todas}
    R['a cada masmorra se chega de alguma vila'] = bool(todas) and all(de.values()); m = next(k for k in todas if all(Ls[v]['tipo'] == 'ermo' for v in Ls[k]['vizinhos']) and Ls[k]['molde'] != 'covil'); lid = de[m][0]; _solta(E, pid, lid, carga={'tocha': 6}); er = Ls[m]['vizinhos'][0]
    E['gente'][pid]['corpo'] = dict(fome=0, sono=0, cansaco=0); antes = estado.agora(E); quer = Ls[m].get('longe', 1) + (Ls[er].get('longe') or 2); quieto(masmorra.descer, E, pid, m); d = masmorra.descida(E['gente'][pid]); R['a do mato: desce, e a ida leva os blocos do mato e os dela'] = bool(d) and d['masmorra'] == m and estado.agora(E) - antes == quer == masmorra._longe(E, m) and not estado.valida(E)
    quieto(masmorra.sair, E, pid); R['e volta para a vila de onde saiu'] = E['gente'][pid]['lugar'] == lid and not masmorra.descida(E['gente'][pid]) and not estado.valida(E); liga = leitura.LIGADA; leitura.LIGADA = True
    try:
        t = masmorra.costuma_morar(E, pid, m); R['o `ver` diz o que costuma morar e a conta'] = 'costuma morar' in t and re.search(r'vence \d+ em 100 e morre em \d+', t) is not None and t in ' '.join(masmorra.ver(E, pid)).replace('  ', ' ')
        import bichos; velho = bichos.bando; cats = []; bichos.bando = lambda e, *a, **k: (cats.append((e, k.get('cat'))), velho(e, *a, **k))[1]
        try: Ls[m]['niveis'][0]['cat'] = 1; t = masmorra.costuma_morar(E, pid, m)
        finally: bichos.bando = velho
        R['e conta cada um com a categoria do lugar'] = bool(cats) and all(c == max(1, estado.especie(e)['cat']) for e, c in cats)
        for s in masmorra.salas(E, m): Ls[s].pop('bichos', None)
        R['e não conta o que há nas salas'] = masmorra.costuma_morar(E, pid, m) == t
    finally: leitura.LIGADA = liga
    E['mundo'].setdefault('missoes', {})['m9009'] = dict(estado='aberta', quem=None, prazo=E['relogio']['dia'] + 9, onde=lid, tipo='limpar', de=next(k for k, g in E['gente'].items() if g['lugar'] == lid and k != pid), para=None, alvo=m, n=1, paga=5, ev0=0, desde=1); R['o quadro manda ver o perigo'] = any('m9009' in x and '`masmorra.py ver`' in x for x in missoes.mesa(E))
    return _fim('ET19 A MASMORRA DO MATO', R)


def et20():
    """(o jogador de guerra) o ferido lê a ordem que o trata, e ela funciona; tratado hoje, a linha se cala"""
    import magia_mundo as MM
    R = {}; E, pid = mundo(); cura = next(k for k, q in sorted(E['gente'].items()) if q['estado'] == 'vivo' and k != pid and MM.mao_trata(q) >= MM.W.TRATAR_MAO[0] and MM.mao_trata(q) < MM.W.TRATAR_MAO[1] and not estado.fora(E, k) and E['lugares'][q['lugar']].get('pop')); _solta(E, pid, E['gente'][cura]['lugar'], prata=60)
    linha = lambda: next((x for x in MM.mesa(E) if 'a sua ferida' in x), '')
    R['inteiro, a linha não sai'] = not linha(); estado.aplica(E, 'mestre', [['ferida', pid, 'abre', 'cabeça', False]], texto='a prova'); t = linha(); m = re.search(r'tratar eu quem=(\w+)', t); R['ferido, a mesa diz a ordem'] = bool(m) and '`mercado.py comprar remédio 1`' in t or bool(m) and bool((E['gente'][m[1]].get('carga') or {}).get('remédio'))
    estado.aplica(E, 'mestre', [['pessoa', pid, 'carga.remédio', 'soma', 1]], texto='a prova'); f = E['gente'][pid]['feridas'][0].get('repouso', 0); quieto(MM.tratar, E, m[1], pid); R['e a ordem trata'] = not E['gente'][pid]['feridas'] or E['gente'][pid]['feridas'][0].get('repouso', 0) > f; R['tratado hoje, cala'] = not linha() and not estado.valida(E)
    return _fim('ET20 A FERIDA QUE SE TRATA', R)



def et21():
    import fala, mercado, tabelas_habilidades as H
    from provas_habilidades import _margem
    import teste
    R = {}
    for nome, com in (('com o mercador de nome', True), ('sem ele', False)):
        def cena(mg, passos=1):
            E, pid = mundo(); lid = next(l for l, x in E['lugares'].items() if (x.get('estoque') or {}).get('couro:0', 0) >= 20 and x['estoque'].get('prata', 0) >= 150 and bool(fala.mercador(E, l)) == com)
            _solta(E, pid, lid, carga={'couro:0': 12}, prata=400); antes = fala.regateia(E, pid, 'couro:0', passos, 'firme', so_conta=True); n = len(E['turno'].get('perguntas') or []); orig, r = _margem(mg); teste.rola = r
            try: depois = quieto(fala.regateia, E, pid, 'couro:0', passos, 'firme')
            finally: teste.rola = orig
            return E, pid, lid, antes, depois, len(E['turno'].get('perguntas') or []) - n
        E, pid, lid, antes, depois, abriu = cena(2); R[f'{nome}: o preço vai à mesa antes e depois'] = all('o mercador segura 2 dos 5 pontos, e você leva 3' in t for t in (antes, depois)) and ': 3 pontos no preço' in depois and not abriu and not estado.valida(E)
        contas = {ps: (mercado.custa_regateado(E, lid, 'couro:0', 8, pid, ps), mercado.paga_regateado(E, pid, 'couro:0', 8, ps)) for ps in (0, .6, 1, 2)}; ps = fala.passos(E, pid, 'couro:0'); m0 = E['gente'][pid]['moedas']; quieto(mercado.comprar, E, pid, 'couro:0', 8)
        R[f'{nome}: a loja cobra essa conta'] = ps == .6 and m0 - E['gente'][pid]['moedas'] == contas[.6][0] and contas[0][0] >= contas[.6][0] >= contas[1][0] and contas[0][0] > contas[1][0] and fala.passos(E, pid, 'couro:0') == 0
        E, pid, lid, _, _, _ = cena(2); m0 = E['gente'][pid]['moedas']; quieto(mercado.vender, E, pid, 'couro:0', 8); R[f'{nome}: e paga essa conta'] = E['gente'][pid]['moedas'] - m0 == contas[.6][1] and contas[0][1] <= contas[.6][1] <= contas[1][1]
        E, pid, lid, antes, depois, abriu = cena(H.FALA_BEM); R[f'{nome}: quem passa bem não paga o preço'] = fala.passos(E, pid, 'couro:0') == 2 and ': 10 pontos no preço' in depois and 'com um preço:' not in depois.split('pontos, e você leva')[-1]
        E, pid, lid, antes, depois, abriu = cena(-2); R[f'{nome}: quem não passa não leva nada'] = fala.passos(E, pid, 'couro:0') == 0
    return _fim('ET21 O PREÇO DO REGATEIO', R)


def et22():
    import provas_unicas as PU, shlex, sombra, tabelas_palavras as TW
    from provas_acertos import _Mesa
    R = {}; mau = []; n = 0
    for script, cs in TW.PALAVRAS.items():                   # a tabela: o que cabe passa como veio, o que sobra não
        for c, (livres, fixas, ops, uso) in cs.items():
            n += 1; cabe = [c] + ['a'] * min(livres, 4) + ['7' if f == '#' else f for f in fixas]; op = {k: '1' for k in ops}
            def torce(ps, o):
                try: return sombra.palavras(script, ps, o)
                except SystemExit as e: return str(e)
            if torce(cabe, op) != cabe or 'não entendi' not in torce(cabe, dict(op, jeitto='1')) or livres < TW.TEXTO and 'não entendi' not in torce(cabe + ['sobra9'], op) or 'Nada mudou' not in torce(cabe, dict(jeitto='1')): mau.append(f'{script} {c}')
    R[f'{n} comandos: o que cabe passa, o que sobra não' + (f': {mau[:5]}' if mau else '')] = not mau
    era = os.environ.get('MOTOR10_MUNDO')
    with PU.rascunho() as raiz:
        d = os.path.join(raiz, 'mesa'); os.makedirs(d); os.environ['MOTOR10_MUNDO'] = d
        try:
            E, pid = mundo(); it = next(i for i, x in E['itens']['itens'].items() if x.get('dono') == pid); m = _Mesa(d, E); mau = []
            T_ = ['viagem.py volta volta', 'viagem.py acampa 1 2', 'ato.py esperar 1 1', 'ato.py dormir 1 chaoo', 'ato.py trabalhar 1 blocos=2', 'caca.py volta ja', 'caca.py sair blocos=1 alvvo=lobo', 'mercado.py ver tudo', 'mercado.py comprar comida 1 desconto=9', f'mercado.py vender {it} 3', 'oficio.py jornal 1 2', 'oficio.py forjar arma espada Comum afiada boa',
                  'magia_mundo.py prece forte', 'magia_mundo.py jornal 1 2', 'alquimia.py jornal 1 2', 'encanto.py jornal 1 2', 'encanto.py pede amuleto Comum firmeza boa', 'maldicao.py ver eu ela', f'maldicao.py devolver {it} ja', 'fala.py regateia comida jeitto=manso conta', 'arvore.py pontos todos', 'classe.py ver minha', 'dons.py ver todos', 'habilidade.py mao direita', 'evolui.py treina 2',
                  'manha.py treinar 1 2', 'missoes.py toma m1 prata=9', 'nivel.py ver tudo', 'porta.py larga ja', 'fio.py investigar tudo', 'contrato.py ver todos', 'cura.py costura eu ja', 'manha.py casaco dias=1 larrga=1', 'turno.py fecha "o dia" gti', 'turno.py fecha o dia passou git', 'bancada.py larga o1 o2', 'tempero.py ver todos']
            for c in T_:
                rc, t, mudou = m.da(shlex.split(c))
                if rc == 0 or mudou or not ('não entendi' in t or 'entre aspas' in t): mau.append(f"`{c}`: {(t.strip().splitlines() or [''])[-1][:90]}")
            R[f'{len(T_)} ordens com sobra, na linha de comando: uma frase, e o save como estava' + (': ' + '; '.join(mau) if mau else '')] = not mau
            import unica, unica_oficio as UO; unica._dominios(); mau = []
            for s, ds in UO.ORDENS.items():                  # as ordens das únicas do ofício e do ermo: a palavra a mais, na que não lê nenhuma
                for w, (k, uso) in ds.items():
                    f = unica.feita(k, 'fora')
                    try: sombra.das_unicas(s, w, f, ['sobra9'], 'resto', {}); passou = True
                    except SystemExit: passou = False
                    if passou != ('resto' in sombra._le(f)): mau.append(f'{s} {w}')
            R['as ordens das únicas também' + (f': {mau}' if mau else '')] = not mau
            bons = ['ato.py esperar 1', 'mercado.py ver', 'fala.py regateia comida passos=1 conta', 'nivel.py ver', 'ato.py treinar 1 espada', 'dons.py mestre todos', 'mercado.py comprar comida 1']; ruim = [c for c in bons if 'não entendi' in m.da(shlex.split(c))[1]]
            R['e as ordens certas seguem' + (f': {ruim}' if ruim else '')] = not ruim
        finally:
            if era is None: os.environ.pop('MOTOR10_MUNDO', None)
            else: os.environ['MOTOR10_MUNDO'] = era
    return _fim('ET22 O QUE SOBRA', R)


def et23():
    import provas_unicas as PU, explica, mercado, re
    from provas_acertos import _Mesa
    R = {}; era = os.environ.get('MOTOR10_MUNDO'); tams = []
    with PU.rascunho() as raiz:
        try:
            for i, molde in enumerate(('guarda', 'forja', 'torre')):
                d = os.path.join(raiz, f'm{i}'); os.makedirs(d); os.environ['MOTOR10_MUNDO'] = d
                E, pid = mundo(berco=_berco(molde), build='a'); m = _Mesa(d, E); vai = lambda c: m.da(c, volta=False); um = vai(['turno.py', 'abre', 'inteira'])[1]      # (o conserto 4) a MESA inteira: o `abre` sozinho dá a curta
                for x in ('pergunta "Aonde ir?" "a=lá" "b=cá"', 'pergunta "E depois?" "a=lá" "b=cá"'): vai(['turno.py'] + __import__('shlex').split(x))
                vai(['ato.py', 'esperar', '1']); f = vai(['turno.py', 'fecha', 'a noite passou'])[1]; ret = open(os.path.join(d, 'RETOMAR.md'), encoding='utf-8').read()
                dois = vai(['turno.py', 'abre', 'inteira'])[1]; rc, tudo, mudou = vai(['turno.py', 'abre', 'tudo']); G = estado.carrega(); p = G['gente'][pid]; sabe = p['marca'].get('explicado') or []
                tem = [k for k, x in explica.TRECHOS.items() if x in um]; volta = [k for k in tem if explica.TRECHOS[k] in dois]; tams.append((len(um.encode()), len(dois.encode()), len(tudo.encode())))
                Q = {}
                Q['fecha e o estado inteiro'] = 'fechado' in f and not estado.valida(G)
                Q[f'explica na primeira ({len(tem)} trechos)'] = len(tem) >= 5 and '`turno.py abre tudo`' in um
                Q[f'e não volta a explicar{": " + str(volta) if volta else ""}'] = not volta and set(sabe) == set(tem)
                Q['a marca não é fato do turno, nem o seguinte'] = 'já explicou' not in ret and 'já explicou' not in dois
                Q['`abre tudo` traz tudo de volta, sem mudar o save'] = rc == 0 and not mudou and all(explica.TRECHOS[k] in tudo for k in tem) and '| bem | no lugar |' in tudo and open(os.path.join(d, 'MESA_INTEIRA.md'), encoding='utf-8').read().strip() == dois.strip()
                falta = [x for x in ([f"PV {p['pv']}/{estado.pv_max(p)}", f"{p['moedas']} de prata", '`ato.py dormir N`', '`ato.py trabalhar N`', '`ato.py treinar N ARMA`', '## Perguntas abertas', '## SÓ O MESTRE', 'a pauta do diretor', '`viagem.py ir DESTINO`']
                         + [q['texto'] for q in G['turno']['perguntas']] + [v for q in G['turno']['perguntas'] for v in q['opcoes'].values()]
                         + [f"{estado.nome_bem(b)} {mercado._m(mercado.custa(G, p['lugar'], b, 10 if mercado.C.base(b) < 5 else 1, pid))}/" for b in ('comida', 'lenha', 'remédio') if G['lugares'][p['lugar']]['estoque'].get(b, 0) >= 10]) if x not in dois]
                loja = mercado.prateleira(G, p['lugar']); fe = {}
                for k, it in loja.items():
                    if mercado.preco_peca_de(G, pid, it, vista=True) <= p['moedas'] and it['dur'][0] == it['dur'][1] and not it.get('sob_medida'): fe.setdefault((it['nome'], it['cat'], mercado.preco_peca_de(G, pid, it, vista=True)), []).append(k)
                falta += [f'{n[0]} da prateleira' for n, ks in fe.items() if not any(re.search(rf'\b{k}\b', dois) for k in ks)]
                Q['o que decide o turno segue na mesa' + (f' (falta: {falta[:4]})' if falta else '')] = not falta
                Q[f'cabe: {tams[-1][1]} bytes (a inteira, {tams[-1][2]})'] = tams[-1][1] <= 15500 and tams[-1][1] < tams[-1][2]      # (o mago que acaba de nascer, com duas perguntas abertas, é a maior: 15,2 KB)
                R.update({f'{molde}: {k}': v for k, v in Q.items()})
            torto = m.da(['turno.py', 'abre', 'tudu']); R['`abre tudu` recusa'] = torto[0] != 0 and 'não entendi' in torto[1]
        finally:
            if era is None: os.environ.pop('MOTOR10_MUNDO', None)
            else: os.environ['MOTOR10_MUNDO'] = era
    return _fim(f'ET23 A MESA CURTA (bytes na primeira, na segunda e em `abre tudo`: {tams})', R)


def et24():
    """(o jogador de magia) a missão "pronta" vencia no caminho, custava fama, e nada o dizia ao sair"""
    import missoes, regiao, viagem; R = {}
    def sai(dias, bloco):
        E, pid = mundo(); lid = E['gente'][pid]['lugar']; k, m = next(iter(missoes.todas(E).items())); m.update(estado='tomada', quem=pid, onde=lid, prazo=E['relogio']['dia'] + dias); E['relogio']['bloco'] = bloco
        return k, viagem._prazos(E, pid, regiao.estradas(E, lid) and E['lugares'][regiao.estradas(E, lid)[0][0]]['longe'])
    k, t = sai(0, 5); R['no fim do último dia, a saída avisa, com a ordem'] = len(t) == 1 and f'missoes.py entrega {k}' in t[0]
    R['com nove dias, não diz nada'] = sai(9, 5)[1] == []
    return _fim('ET24 O PRAZO NA ESTRADA', R)


PROVAS = (et1, et2, et3, et4, et5, et6, et7, et8, et9, et10, et11, et12, et13, et14, et15, et16, et17, et18, et19, et20, et21, et22, et23, et24)


def main(N=60, so=None):
    import provas_unicas
    with provas_unicas.rascunho(): return _roda(N, so)            # num rascunho: a luta aberta grava o estado


def _roda(N, so):
    ruim = 0
    for f in PROVAS:
        if so and f.__name__ not in so: continue
        try: nome, txt, bom = f(N) if f.__code__.co_argcount else f()
        except BaseException as e:
            import traceback; nome, txt, bom = f.__name__.upper(), f'quebrou: {type(e).__name__}: {e} ({traceback.format_exc().splitlines()[-2].strip()[:120]})', False
        ruim += not bom; print(f"  {'passa' if bom else 'FALHA'}  {nome}: {txt}", flush=True)
    n = len([f for f in PROVAS if not so or f.__name__ in so]); print(f"{n - ruim} de {n} passam."); return ruim


if __name__ == '__main__':
    a = sys.argv[1:]; n = next((int(x) for x in a if x.isdigit()), 60); sys.exit(1 if main(n, [x.lower() for x in a if not x.isdigit()] or None) else 0)
