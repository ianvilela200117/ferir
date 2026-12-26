"""provas_reinos_conserto.py — MOTOR 10, A ETAPA DA VARIEDADE, área 12: O QUE OS DOIS JUÍZES ACHARAM, e como ficou. As outras provas da área medem a regra; esta fecha as portas que estavam abertas.

As metas, escritas ANTES de rodar:
  C1 A LETRA ACABA: honrada, recomprada, recusada (no comando e na carta), calada e com prazo: em 60 dias com `caixa.virada` e `reinos.virada`, nenhuma letra volta, nenhum crime a mais, e os 28 dias do prazo ficam.
  C2 O MAR NÃO É FUGA: detido e expulso, em toda rota de tabelas_reinos_leis.ROTAS, não embarcam, e nada se paga.
  C3 O FAVOR SE COBRA: sem regente que responda, "?"; com ele, o favor volta em 28 a 60 dias; obra e prata o pagam; negar, ou calar, traz o grau 3 e a mágoa.
  C4 O FURTO É DE QUEM MANDA ALI: Quitânia ata o nó do triplo, sem multa nem cepo; as Marés cobram na hora; Orvália, Grundar e Belogar, a multa ou o cepo. A prata fecha.
  C5 TODA LEI NA TELA TEM GATILHO: as que esperam outra área não se vendem nem se mostram; `rei`, `mao_molhada`, `perguntar`, `teto` e `mao_leve` disparam sozinhas; os vetos `marca` e `ramo` têm efeito.
  C6 A PEÇA EMPENHADA, ou num pedido em aberto, não sai da mão por porta nenhuma; e o pedido resolvido olha o dono de agora.
  C7 O CADERNO VAZIO: TODOS os comandos, com todas as palavras, não dizem um nome de fora.
  C8 OS NÚMEROS QUE NÃO ANDAVAM: o claro mais caro quando os fornos apagam (sem lucro), a ponte que o lance abre, a pena maior que expulsa, a maré do nome.
  C9 AS PALAVRAS: "à Portela", o bem pelo nome, a lei pelo nome, a pena em dias, a chance do lance; a borda põe a ponte no caderno; nenhuma tela diz "em As Sete Marés", nem "uma espada Raro".
  C10 A MATÉRIA: as duas de fora na forma da área 1, se ela está nesta cópia; sem ela, nada.
  C11 O NÓ: por penhor, pequeno e no teto, em dois ciclos, não pagar nunca deixa mais do que pagar (bolsa, mais as peças a preço de loja, menos o que deve); por duas recusas também; a mesa se fecha a quem deu calote; o cofre fica na reserva; a prata fecha.
  C12 A MESA: detido, escolha e dever na frente; a linha comprida não apaga as outras; até 200 bytes; o que não coube se diz, e está no `ver`.
  C13 O QUE A TELA DIZ: a letra que voltou no retomar; a lei suspensa pela maré fora do que se conta de graça; o bem pelo nome; o lance que passou da hora.
  C14 O EXPULSO: a tela diz até quando sai; ficou, é procurado com aviso, uma vez; saiu, nada; um ano depois, a marca some.
  C15 O CARTAZ NO CAIS: quem chega por mar é barrado como na ponte, com a chance dita antes; escondeu-se, passa; com aviso só, passa.
  C17 O CALOTE NÃO PRESCREVE: executado e sem pagar, quatro anos depois ele segue procurado; nem o ano nem o serviço o limpam, e quem tira o cartaz por outra porta torna a tê-lo no mês seguinte; abater o juro do mês, em trabalho ou em prata, conta como aparecer; pagou tudo, limpa-se. O que se executou não o protege do bando, não o faz cidadão, e não o deixa "quite"; a letra não honrada fecha também o nó.
  C18 NENHUMA DATA VENCIDA na mesa, no RETOMAR e no `no`: prazo, nó vencido, braço, oficina, resto, palavra, e o expulso que ficou; a linha sozinha que passa de 200 bytes se corta e se diz.
  C19 O PREÇO DO NÓ: servir a cada chamado, com 1000 de dívida, em média custa prata; a obra não abate mais do que vale; pagar antes do 28º dia custa um mês de juro, uma vez só; o nó executado não tem serviço pendente nem segunda recusa.
  C20 A QUEIMA: no primeiro dia do ano, em cidade de Quitânia, com nó, 1 em 30, e some a maior; fora disso, nada.
  C21 AS PONTAS DO NÓ: o executado não se adia; aparecer custa o mesmo em prata e em trabalho (o juro do mês, somando), um bloco só não basta, e o que se trabalhou no último bloco do prazo conta; nas Marés o serviço pedido não vence, e na volta a tela diz que é hoje, e é; a letra vencida no mar não mostra dia passado; o RETOMAR diz o procurado; o `no` diz o que se paga para acertar hoje, e é isso que se paga.
  C22 A HISTÓRIA DIZ COMO A PEÇA SAIU: a arma do homem da terra, o dever de cidadão, a palavra, a venda na medida e a de sangue deixam linha, e o ladino não as busca; sem o marco, a venda não escreve nada.
  C16 A PALAVRA "grau" não sai em tela, evento nem nota de procurado, detido, acusado, fuga, audiência e serviço.

Nada é gravado no save: mundo gerado, em memória, com a pasta trocada por uma temporária (a de provas_reinos_leis, de onde vêm as ferramentas).
Uso: python3 provas_reinos_conserto.py [C1 C5 ...]      (sem nome nenhum, a C7 vê só a capital, e a C11 só o teto de cada penhor; pelo nome, ou `longas`, que é o que provas_reinos_longas.py roda, as duas inteiras; `tudo`: todas, inteiras)"""
import sys
_A = sys.argv[1:]; sys.argv = sys.argv[:1]
from provas_reinos_leis import *
import re, viagem, sombra, tabelas_manha as TM, tabelas_reinos_vida as TV, reinos_mesa as ME, tabelas_reinos_mesa as TME, reinos_cidades as RC
RES.clear()
def dias(E, n):
    for _ in range(n): ag(E, E['relogio']['dia'] + 1); q(caixa.virada, E); q(R.virada, E)
def nota(E): return ' '.join(E['turno'].get('notas') or [])
def fora_da_boca(E, *k): [E['gente'][estado.eu(E)]['marca'].pop(x, None) for x in k]


def c1():
    ruim = []
    for fim in ('honra', 'recompra', 'recusa', 'b', 'nada', 'prazo'):
        E, pid = mundo(); la(E, 'dois_fiadores'); cmd(E, 'letra', 'escreve', 'espada', 'Incomum', 'assina'); i, l = L.letras(E, pid)[0]; ag(E, l['volta'] - 1); dias(E, 1); l = L._oc(E, f'letra/{i}'); x = peca(E, 'arma', 1); c = Conta(E)
        if l.get('fase') != 'volta' or not l.get('cx'): ruim.append((fim, 'não voltou', l)); continue
        if fim == 'honra': cmd(E, 'letra', 'honra', x)
        elif fim in ('recompra', 'recusa'): cmd(E, 'letra', fim)
        elif fim == 'b': q(caixa.responde, E, l['cx'], 'b')
        elif fim == 'prazo':
            k = l.get('portador') or next(k for k, g in E['gente'].items() if g['estado'] == 'vivo' and k != pid); E['mundo']['oculto'][f'letra/{i}']['portador'] = k; E['gente'][k]['lugar'] = 'dois_fiadores'
            import fala; f0 = fala.pede; fala.pede = lambda *a, **kw: (dict(ganhou=True), 'ok')
            try: cmd(E, 'letra', 'prazo', 'pede')
            finally: fala.pede = f0
            y = L._oc(E, f'letra/{i}')
            if y['ate'] != l['ate'] + TL.LETRA['mais']: ruim.append(('prazo', 'os 28 dias', l['ate'], y['ate']))
            dias(E, l['ate'] + 5 - E['relogio']['dia']); z = L._oc(E, f'letra/{i}')
            if not z or z['ate'] != y['ate'] or m(E, 'letras') and m(E, 'letras').get('nunca'): ruim.append(('prazo', 'não valeu', z))
            cmd(E, 'letra', 'honra', x)
        a = json.dumps([m(E, 'avisado'), m(E, 'procurado')], sort_keys=True) if fim in ('honra', 'recompra', 'prazo') else None; dias(E, 60)
        if L._oc(E, f'letra/{i}') or L.letras(E, pid) or any('letra que ele assinou' in str(y) for _, y in caixa.abertos(E)): ruim.append((fim, 'a letra voltou'))
        if a is not None and a != json.dumps([m(E, 'avisado'), m(E, 'procurado')], sort_keys=True): ruim.append((fim, 'crime a mais', a, m(E, 'avisado')))
        h = m(E, 'letras') or {}; quer = dict(honra=(1, None), prazo=(1, None), recompra=(None, None)).get(fim, (None, True))
        if (h.get('honradas'), h.get('nunca')) != quer: ruim.append((fim, h))
        if L._oc(E, 'reinos/disse'): ruim.append((fim, 'ficou bilhete', L._oc(E, 'reinos/disse')))
        c(fim); ruim += c.ruim
    diz('C1 a letra acaba de seis jeitos, e em 60 dias não volta', not ruim, ruim)


def c2():
    ruim = []; n = 0; E0, pid = mundo(); d = E0['relogio']['dia']
    for a, b in {(a, b) for x in TL.ROTAS for a, b in ((x[0], x[1]), (x[1], x[0]))} if not isinstance(TL.ROTAS, dict) else {(a, y[0] if isinstance(y, tuple) else y) for a, v in TL.ROTAS.items() for y in v}:
        for como in ('detido', 'expulso', 'livre'):
            E = clona(E0); la(E, a)
            if a not in E['lugares']: continue      # porto que ainda não se visita: ninguém sai dele
            ag(E, d, 1); poe(E, 'furadas', 9); n += 1
            if como == 'detido': poe(E, 'detido', dict(r=MAR, onde=a, ate=d + 9, desde=d, por='x', g=2))
            if como == 'expulso': poe(E, 'expulso', {MAR: d - 1, R.reino_de(E, b): d - 1})
            import ceu; f0 = ceu.nome; ceu.nome = lambda *x, **k: 'limpo'
            try: t = str(cmd(E, 'barco', b))
            finally: ceu.nome = f0
            foi = E['gente'][pid]['lugar'] != a or m(E, 'furadas') != 9
            if como == 'detido' and (foi or 'SAIU' not in t) or como == 'expulso' and R.reino_de(E, a) != R.reino_de(E, b) and (foi or 'SAIU' not in t): ruim.append((a, b, como, t[:120]))
            if como == 'livre' and not foi and not any(x in t for x in ('maré', 'vento', 'sino', 'metal', 'arma')): ruim.append((a, b, como, t[:160]))
    diz('C2 detido e expulso não embarcam, em toda rota', not ruim and n, ruim[:4] or f'{n} tentativas')


def preso(tom=None, regente=True):
    E, pid = mundo(); i = peca(E, 'arma', 2); la(E, 'altafonte')
    if not regente: [g.update(estado='morto') for k, g in E['gente'].items() if L.tom_de(E, k) >= TL.REGENTE['tom'] and k != pid]
    if tom: poe(E, 'tom', dict(g=tom, com='cura', dia=1))
    poe(E, 'avisado', {ORV: ['corda']}); q(L.crime, E, pid, 'corda', iid=i, r=ORV); return E, pid, i, (caixa.abertos(E) or [(None, None)])[0]
def c3():
    ruim = []; E, pid, i, (x, c) = preso(regente=False)
    if '?' not in str(c['opcoes']['b']): ruim.append(('sem regente', c['opcoes']['b']))
    q(caixa.responde, E, x, 'b'); t = cmd(E, 'regente'); ruim += [('sem regente soltou', t)] * (not m(E, 'detido') or bool(m(E, 'favor_deve')) or '?' not in str(t)); dias(E, 8); ruim += [('ninguém respondeu', m(E, 'detido'), m(E, 'procurado'))] * (bool(m(E, 'detido')) or (m(E, 'procurado') or {}).get(ORV, {}).get('g') != 3)
    E, pid, i, (x, c) = preso(); t = cmd(E, 'regente'); ch = int(re.search(r'(\d+) em 100', t).group(1)); g = 0; E['mundo']['oculto']['p'] = 1; s0 = estado.sorte
    for k in range(400):
        class Um:
            def randint(self, a, b, r=random.Random(k)): return r.randint(a, b)
        E1 = dict(E, gente={**E['gente'], pid: clona(E['gente'][pid])}); estado.sorte = lambda E, c, k=k: Um() if 'regente' in c or 'favor' in c else s0(E, c)
        g += Um().randint(1, 100) <= ch
    estado.sorte = lambda E, c: type('S', (), dict(randint=lambda s, a, b: b))(); E1 = clona(E); t1 = cmd(E1, 'regente', 'pede'); t2 = cmd(E1, 'regente', 'pede'); estado.sorte = lambda E, c: type('S', (), dict(randint=lambda s, a, b: a))(); E2 = clona(E); t3 = cmd(E2, 'regente', 'pede'); estado.sorte = s0
    ruim += [('a fala', t1, t2, t3)] * (not (m(E1, 'detido') and 'SAIU' in t2 and not m(E2, 'detido') and m(E2, 'favor_deve')))
    volta = []
    for fim in ('obra', 'prata', 'nega', 'cala', 'promete e não faz'):
        E, pid, i, (x, c) = preso(tom=2); q(caixa.responde, E, x, 'b'); F = m(E, 'favor_deve'); d0 = E['relogio']['dia']
        if m(E, 'detido') or not F: ruim.append((fim, 'por direito não soltou')); continue
        reg = next(iter(F)); c = Conta(E); y = None
        for _ in range(61):
            dias(E, 1); y = next((k for k, z in caixa.abertos(E) if 'favor da corda' in str(z)), None)
            if y: break
        volta.append(E['relogio']['dia'] - d0)
        if not y: ruim.append((fim, 'ninguém cobrou')); continue
        a0 = L.gente_afeto(E, reg, pid) if hasattr(L, 'gente_afeto') else None; b0 = E['gente'][pid]['moedas']
        if fim == 'obra': j = peca(E, 'arma', 1); q(caixa.responde, E, y, 'a'); dias(E, 1); t = cmd(E, 'regente', 'entrega', j); dias(E, 40); bom = not m(E, 'favor_deve') and E['itens']['itens'][j]['dono'] == reg and not (m(E, 'procurado') or {}).get(ORV)
        elif fim == 'prata': q(caixa.responde, E, y, 'b'); dias(E, 40); bom = not m(E, 'favor_deve') and b0 - E['gente'][pid]['moedas'] == TL.REGENTE['prata'] and not (m(E, 'procurado') or {}).get(ORV)
        else:
            if fim == 'nega': q(caixa.responde, E, y, 'c')
            if fim.startswith('promete'): q(caixa.responde, E, y, 'a')
            dias(E, 31); bom = not m(E, 'favor_deve') and (m(E, 'procurado') or {}).get(ORV, {}).get('g') == 3 and any('negou o favor' in str(z) for z in E['gente'][reg].get('memoria') or [])
        ruim += [] if bom else [(fim, m(E, 'favor_deve'), m(E, 'procurado'))]; c(fim); ruim += c.ruim
    diz('C3 o regente responde se há um, pela fala ou por direito, e o favor se cobra', not ruim and min(volta) >= 28 and max(volta) <= 60, ruim or f'volta em {volta} dias; {ch} em 100 pela fala, sem tom')


def c4():
    ruim = []; diz_ = {}
    for lid in ('fiado', 'dois_fiadores', 'sal_branco', 'portela', 'batente', None):
        for bolsa, jeito in ((2000, 'rico'), (5, 'pobre')):
            E, pid = mundo(); lid_ = lid or L._capital(E); la(E, lid_); p = E['gente'][pid]; v = next((k for k, g in sorted(E['gente'].items()) if g['lugar'] == lid_ and g['estado'] == 'vivo' and k != pid), None); tira = p['moedas'] - bolsa; estado.aplica(E, 'mestre', [['pessoa', pid, 'moedas', 'soma', -tira]], texto='x')
            r = R.reino_de(E, lid_); c = Conta(E); n = 60; poe(E, 'sombra_preso', dict(onde=lid_, vitima=v, multa=n, dia=E['relogio']['dia'])); bv = E['gente'][v]['moedas']; t = str(q(sombra.e_agora, E, pid)); c(lid_); ruim += c.ruim; diz_[(r, jeito)] = t; x = m(E, 'sombra_preso')
            nos = list((m(E, 'nos') or {}).values()); procura = m(E, 'detido')
            bom = (not x and nos and nos[0]['de'] == v and nos[0]['valor'] == math.ceil(math.ceil(3 * (n // TM.FURTO['pena'])) / 2) and p is not None and E['gente'][pid]['moedas'] == bolsa and not procura) if r == QUI else (not x and not nos and (E['gente'][v]['moedas'] - bv == min(bolsa, n)) and bool(procura) == (bolsa < n)) if r == MAR else bool(x) and not nos and E['gente'][pid]['moedas'] == bolsa
            ruim += [] if bom else [(lid_, jeito, t[:200], x, nos, procura)]
    E, pid = mundo(); la(E, 'fiado'); poe(E, 'avisado', {QUI: ['mao_leve']}); v = next(k for k, g in sorted(E['gente'].items()) if g['lugar'] == 'fiado' and g['estado'] == 'vivo' and k != pid); poe(E, 'sombra_preso', dict(onde='fiado', vitima=v, multa=60, dia=1)); q(sombra.e_agora, E, pid); inteiro = next(iter((m(E, 'nos') or {}).values()), {}).get('valor')
    E, pid = mundo(); la(E, 'fiado'); poe(E, 'sombra_preso', dict(onde='fiado', vitima=v, multa=60, dia=1)); dias(E, 1); tarde = not m(E, 'sombra_preso') and bool(m(E, 'nos'))      # o flagrante que ganhou dono dias depois
    E, pid = mundo(); tela = {l: str(L.furto_diz((la(E, l), E)[1], l)) for l in ('fiado', 'barra', 'portela')}
    diz('C4 o furto responde à lei de quem manda ali', not ruim and inteiro == 3 * (60 // TM.FURTO['pena']) and tarde and '?' in tela['fiado'] and 'cais' in tela['barra'] and tela['portela'] == 'None', ruim[:3] or (inteiro, tarde, tela) if ruim or not tarde or inteiro != 60 or '?' not in tela['fiado'] else f"da segunda vez, nó de {inteiro} por {60 // TM.FURTO['pena']}; Quitânia: {diz_[(QUI, 'rico')][:150]}")


def c5():
    ruim = []; esp = {(r, k) for r, X in TL.LEI.items() for k, x in X.items() if x.get('espera')}
    quer = {(ORV, 'sem_registro'), (QUI, 'sem_porta'), (QUI, 'selo_falso'), (GRU, 'terceiro_sino'), (GRU, 'mao_vendida'), (MAR, 'naufrago'), (MAR, 'divida_de_fora'), (R.HOJE, 'selo_falso')}; ruim += [('as que esperam', esp ^ quer)] * (esp != quer)
    for lid in ('portela', 'fiado', 'batente', 'barra'):
        E, pid = mundo(); la(E, lid); r = R.reino_de(E, lid); t = str(cmd(E, 'leis', 'paga')) + str(cmd(E, 'leis'))
        for k, x in TL.LEI[r].items():
            if k != 'herda' and (x['nome'] in t) == bool(x['espera']): ruim.append((r, k, 'na tela' if x['espera'] else 'fora da tela'))
        x = next((k for a, k in esp if a == r), None)
        if x: cmd(E, 'crime', x); ruim += [(r, x, 'o Mestre a aplica, e ela aparece')] * (TL.LEI[r][x]['nome'] not in str(cmd(E, 'leis')))
    E, pid = mundo(); la(E, 'altafonte'); t = str(q(RC.servico, E, pid, [])); ruim += [('os Doze', t)] * (any(k in t for k in ('sem_registro', 'mao_aberta', 'dizimo')) or TL.LEI[ORV]['sem_registro']['nome'] in t or TL.LEI[ORV]['dizimo']['nome'] not in t)
    # rei: o anel à mostra
    E, pid = mundo(); poe(E, 'senhorio', dict(lid='x', selo=None, desde=1)); a = chega(E, 'barra'); la(E, VI.borda(E, MAR)); q(L.chegou, E, pid, VI.borda(E, MAR), R.HOJE); b = chega(E, 'barra'); av = 'rei' in (m(E, 'avisado') or {}).get(MAR, []); ruim += [('rei', a, b)] * (not ('anel' in a and 'rei' in a and av))
    E, pid = mundo(); poe(E, 'senhorio', dict(lid='x', selo=None, desde=1)); poe(E, 'perguntou', ['lei_rei']); la(E, 'barra'); t = cmd(E, 'anel', 'guarda'); q(L.chegou, E, pid, 'foz_da_penha', MAR); g = not m(E, 'avisado'); fala_ = 'nobre' not in R._quem_e(E['gente'][pid]); la(E, 'castro_branco'); q(L.chegou, E, pid, 'castro_branco', R.HOJE); ruim += [('anel guardado', t, g, fala_, m(E, 'anel'))] * (not g or not fala_ or bool(m(E, 'anel')))
    # a mão molhada: paga antes do sino, ou a estaca
    for paga in (True, False):
        E, pid = mundo(); la(E, 'foz_da_penha'); v = next(k for k, g in sorted(E['gente'].items()) if g['lugar'] == 'foz_da_penha' and g['estado'] == 'vivo' and k != pid); ag(E, E['relogio']['dia'] + 1); import gente as GG; c = Conta(E)
        estado.aplica(E, 'missao', GG.lembra(E, v, pid, 'não entregou a encomenda que aceitou', -3), quem=[pid], texto='x'); q(R.virada, E); x = m(E, 'mao_molhada')
        if not x or x.get('ate') != E['relogio']['dia'] + 3: ruim.append(('mao_molhada', x)); continue
        if paga: t = cmd(E, 'trato', 'paga'); dias(E, 6); ruim += [('trato paga', t, m(E, 'avisado'))] * (bool(m(E, 'mao_molhada')) or 'mao_molhada' in (m(E, 'avisado') or {}).get(MAR, []))
        else: dias(E, 5); ruim += [('o sino', m(E, 'avisado'))] * ('mao_molhada' not in (m(E, 'avisado') or {}).get(MAR, []) or bool(m(E, 'mao_molhada')))
        c('mão molhada'); ruim += c.ruim
    # perguntar: a fala de verdade
    E, pid = mundo(); d = next(x for x in range(40, 400, 28) if L.da_vez(E, x // 28) != 'nome'); la(E, 'foz_da_penha'); ag(E, d, 2); v = next(k for k, g in sorted(E['gente'].items()) if g['lugar'] == 'foz_da_penha' and g['estado'] == 'vivo' and k != pid and g.get('papel') != 'criança'); av = {}
    import fala
    for o, crime in (('um copo de água', False), ('de onde veio esta peça', True)):
        E1 = clona(E); q(fala.conta_pedido, E1, pid, v, 'pequeno', 'firme'); t = q(fala.pede, E1, pid, v, 'pequeno', o, 'firme'); av[o] = 'perguntar' in (m(E1, 'avisado') or {}).get(MAR, []); ruim += [('perguntar', o, str(t)[:200])] * (av[o] != crime)
    # o teto: o procurado que ele esconde
    E, pid = mundo(); cap = L._capital(E); la(E, cap); v = next(k for k, g in sorted(E['gente'].items()) if g['lugar'] == cap and g['estado'] == 'vivo' and k != pid); estado.aplica(E, 'mestre', [['pessoa', v, 'marca.procurado', 'poe', {R.HOJE: dict(g=3, por='x', desde=1)}]], texto='x'); ef, t = L.escondeu_gente(E, pid, v, 3); estado.aplica(E, 'reino', ef, texto='x'); c = Conta(E); s = 0
    for k in range(1, 60):
        ag(E, 7 * k); q(L.virada, E); s += 1; ok = 'teto' in (m(E, 'avisado') or {}).get(R.HOJE, [])
        if ok: break
    E2, _ = mundo(); la(E2, cap); estado.aplica(E2, 'reino', L.escondeu_gente(E2, pid, v, 3)[0], texto='x'); ag(E2, 7); q(L._teto_virada, E2, pid); ruim += [('teto', t, ok, m(E, 'escondeu'), m(E2, 'escondeu'))] * (not ok or bool(m(E, 'escondeu')) or bool(m(E2, 'escondeu')) or 'crime em Belogar' not in t)      # quem não é procurado não põe ninguém em risco
    # os vetos
    E, pid = mundo(); la(E, 'dois_fiadores'); i = peca(E, 'arma', 2); it = E['itens']['itens'][i]; v0 = L._valor(E, 'dois_fiadores', it) if False else mercado.valor(it); f0 = G.passa('peca.preco', 1000, E, 'dois_fiadores', it); poe(E, 'veto', {QUI: {'marca': E['relogio']['dia'] + 90}}); f1 = G.passa('peca.preco', 1000, E, 'dois_fiadores', it); f2 = G.passa('peca.preco', 1000, E, 'altafonte', it); ruim += [('a marca', f0, f1, f2)] * (abs(f1 / f0 - .8) > .011)
    E, pid = mundo(); la(E, 'dois_fiadores'); o = dict(tipo='forjar', lugar='dois_fiadores', cat=1); a = L._recusa_obra(E, pid, o); poe(E, 'veto', {QUI: {'ramo': None}}); b = L._recusa_obra(E, pid, o); ruim += [('o ramo', a, b)] * ('riscaram' not in str(b) or 'riscaram' in str(a))
    diz('C5 toda lei na tela tem gatilho, e os vetos pesam', not ruim, ruim[:4] or f'{len(esp)} esperam a área delas')


def c6():
    ruim = []
    def leva(E, i): x = E['itens']['itens'].get(i); return not x or x.get('dono') != estado.eu(E)
    d0 = mundo()[0]['relogio']['dia']; no2 = dict(de='trigal', valor=50, juro=.1, vence=d0 + 50, desde=d0, penhor=None, tipo='letra', serve=d0 + 9)
    def let(E): estado.aplica(E, 'mestre', [['mundo', 'oculto', 'letra/l1', 'poe', dict(de=pid0, forma=L._forma('espada'), cat=1, q=60, tabela=180, dia=1, volta=d0, ate=d0 + 9, fase='volta', tipo='soldado')]], texto='x')
    def noite(E): ag(E, next(28 * n for n in range(2, 60) if L.da_vez(E, n) not in ('luto', 'ferro')), 4)
    pid0 = estado.eu(mundo()[0]); fi = lambda r: (lambda E: (estado.aplica(E, 'reino', R.aprende(E, pid0, r) or [['pessoa', pid0, 'marca.x', 'poe', 1]], texto='x'), poe(E, 'cidadania', {r: dict(desde=1, deve=d0 + 1)}))); sen = lambda E: poe(E, 'senhorio', dict(lid=E['gente'][pid0]['lugar'], selo=None, desde=1, deve=d0 + 1, tenencia='courela'))
    dono = lambda E: (R.ouvido(E, pid0, GRU), poe(E, 'nome_pedra', dict(desde=1, parede=d0 + 90, faltas=0))); favor = lambda E: poe(E, 'favor_deve', {next(k for k, g in E['gente'].items() if k != pid0): dict(desde=1, quando=2, cx='cx9')})
    portas = [('altafonte', lambda E: E['mundo']['fora'][ORV].update(cofre=9000), 'oferta', '{n}'), ('dois_fiadores', None, 'no', 'serve', 'n2', '{i}'), ('dois_fiadores', lambda E: poe(E, 'palavra', dict(casa='trigal', ate=d0 + 9)), 'palavra', '{i}'), ('dois_fiadores', let, 'letra', 'honra', '{i}'), ('bigorna_velha', dono, 'pedra', '{i}'),
              ('lanterna', noite, 'feira', 'vende', '{i}', 'vende'), ('portela', fi(ORV), 'jura', 'orvalia', '{i}'), ('fiado', fi(QUI), 'jura', 'quitania', '{i}'), ('portela', favor, 'regente', 'entrega', '{i}'), ('capital', sen, 'terra', 'homem', '{i}'), ('monte', None, 'escoria', '{i}'), ('capital', None, 'vender', '{i}')]
    soltas = 0
    for porque in ('nada', 'penhor', 'pedido', 'prometida'):
        for lid, arma_, *a in portas:
            E, pid = mundo(); la(E, L._capital(E) if lid == 'capital' else 'bigorna_velha' if lid == 'monte' else lid); i = peca(E, 'nucleo' if '{n}' in a else 'arma', 2); arma_ and arma_(E); nos = dict(n2=dict(no2)); d = E['relogio']['dia']; era = R.disse_ef(f'era_{i}', ['a', next(k for k in E['gente'] if k != pid), 1])
            if porque == 'penhor': nos['n1'] = dict(no2, de='casa_mae', penhor=f'peca:{i}', serve=None)
            if porque == 'pedido': caixa.nova(E, next(k for k, g in E['gente'].items() if g['estado'] == 'vivo' and k != pid and g['lugar'] == E['gente'][pid]['lugar']), 'a peça que era do pai', d + 5, dict(a='devolve', b='nega'), dict(a=[era], b=[]), 'b', motivo='x')
            if porque == 'prometida': estado.aplica(E, 'mestre', [era], texto='x')
            poe(E, 'nos', nos); a = [x.format(i=i, n=i) for x in a]; t = str(q(mercado.vender_peca, E, pid, i) if a[0] == 'vender' else q(RC.escoria, E, pid, [i], 'bigorna_velha') if a[0] == 'escoria' else cmd(E, *a))
            if porque == 'nada': soltas += leva(E, i); ruim += [] if leva(E, i) else [('livre, e não foi', lid, a, t[:160])]
            elif leva(E, i): ruim.append((porque, lid, a, t[:140]))
    # o pedido olha o dono de agora
    E, pid = mundo(); la(E, L._capital(E)); i = peca(E, 'arma', 1); k, k2 = [x for x, g in sorted(E['gente'].items()) if x != pid and g['estado'] == 'vivo'][:2]; estado.aplica(E, 'mestre', [['item', i, 'dono', 'poe', k2], R.disse_ef(f'era_{i}', ['a', k, 40]), R.disse_ef(f'penhor_{i}', [k, 40])], texto='x'); c = Conta(E); dias(E, 1); c('sumiu'); ruim += c.ruim + [('tirou de outro', E['itens']['itens'][i])] * (E['itens']['itens'][i].get('dono') != k2 or bool(R.disse(E)))
    E, pid = mundo(); i = peca(E, 'arma', 1); estado.aplica(E, 'mestre', [R.disse_ef(f'era_{i}', ['a', k, 40])], texto='x'); c = Conta(E); dias(E, 1); c('devolve'); ruim += c.ruim + [('não devolveu', E['itens']['itens'][i].get('dono'))] * (E['itens']['itens'][i].get('dono') != k or bool(R.disse(E)))
    diz('C6 a peça empenhada, ou num pedido, não sai; e o pedido olha o dono de agora', not ruim, ruim[:4] or f'{soltas} portas: abertas à peça livre, fechadas à empenhada, à pedida e à prometida')


NOMES = [n for r in R.IDS for n in [TR.FORA[r]['nome'], TR.FORA[r]['gent']]] + [c['nome'] for c in TR.CID.values()] + ['Sete Marés', 'Marés', 'os quatro reinos', 'mesa dos cinco', '10 pares', 'MESA DOS CINCO', 'Mesa dos Doze', 'Casa-Mãe', 'Torre', 'vidreiro', 'a Porta']
PALAVRAS = {'compra': (['claro', '3'], ['papel', '3'], ['furada', '3'], ['comida', '1', 'com=claro'], ['comida', '1']), 'troca': (['claro', '1'], ['papel', '1'], ['furada', '1']), 'tom': (['nada'], ['cura']), 'selo': (['i0001'],), 'no': (['pede'], ['pede', '10', 'penhor=marca'], ['paga', 'n1', '3'], ['presente', 'x', '1']),
            'letra': (['escreve'], ['escreve', 'espada', 'Comum'], ['honra', 'i0001'], ['recusa']), 'prego': (['bate', '3'], ['paga'], ['resgata']), 'toque': (['i0001', 'ver'],), 'pedra': (['i0001'],), 'barco': (['foz_da_penha'], ['x']), 'prensar': (['1'],), 'quebrar': (['1'],), 'feira': (['leva', 'caixote'], ['vende', 'i0001']),
            'sino': (['refaz'],), 'vez': (['rema'], ['larga']), 'leis': (['paga'], ['belogar'], ['orvalia'], ['mares']), 'crime': (['corda'], ['rei'], ['vez'], ['rol']), 'audiencia': (['ramo'],), 'oferta': (['i0001'],), 'sagrado': (['i0001'],), 'disse': (['i0001', 'diz'],), 'palavra': (['i0001'],), 'rol': (['i0001'],), 'regente': (['pede'], ['entrega', 'i0001']),
            'anel': (['guarda'],), 'trato': (['paga'],), 'passa': (['mostra'], ['esconde'], ['paga'], ['guia'], ['guia', 'tudo']), 'jura': (['orvalia'], ['quitania', 'prata'], ['belogar'], ['xis']), 'terra': (['compra', 'x'], ['courela', 'x'], ['colhe']), 'solta': (['foge'], ['fiador=x']), 'lance': (['1'], ['1', 'fala', 'favor'], ['x']), 'guerra': (['duelo'], ['cobre', '1'], ['conta'], ['abre']),
            'arma': (['i0001', 'para=x'], ['i0001', 'para=mares'], ['i0001', 'para=mares', 'vai']), 'coroa': (['fala', 'x'],), 'resgata': (['i0001'], ['x']), 'brasa': (), 'pano': (), 'portinhola': (), 'pares': (), 'quebrou': (['1', 'x'],), 'servico': (['x'],), 'ver': (['belogar'], ['orvalia'], ['a serra'], ['mares'], ['xis'])}
def c7():
    ruim = []; n = 0; falta = (set(R.comandos()) | {'servico', 'ver'}) ^ set(PALAVRAS)
    for onde in ('capital', 'borda') if _A else ('capital',):
        E, pid = mundo(5, False); p = E['gente'][pid]; p['marca']['caderno'] = {}; peca(E, 'arma', 1); dias(E, 1); p = E['gente'][pid]; p['marca']['caderno'] = {}; p['lugar'] = L._capital(E) if onde == 'capital' else 'vale_do_corvo'; bem = pickle.dumps(E, 5)
        for c in sorted(PALAVRAS) + ['nada']:
            for a in ([], *PALAVRAS.get(c, ())):
                E1 = pickle.loads(bem); E1['gente'][pid]['marca']['caderno'] = {}; t = str(cmd(E1, c, *a)); n += 1; v = [x for x in NOMES if re.search(r'(?<!\w)' + re.escape(x) + r'(?!\w)', t.replace(' '.join(a), '') if a else t)]
                if v: ruim.append((c, a, v, t[:200]))
        for t in R.mesa(E) + R.voce(E) + R.retomar(E): ruim += [('a mesa', t)] * any(x in t for x in NOMES)
    E = pickle.loads(bem); pr = cmd(E, 'prego', 'bate', 3); ruim += [('o prego sem a página', pr)] * (bool(m(E, 'pregos')) or '?' not in str(pr)); estado.aplica(E, 'reino', R.aprende(E, pid, GRU), texto='x'); pr = cmd(E, 'prego', 'bate', 3); ruim += [('só o nome não basta', pr)] * bool(m(E, 'pregos')); estado.aplica(E, 'reino', R.aprende(E, pid, GRU, 'prego'), texto='x'); pr = cmd(E, 'prego', 'bate', 3); ruim += [('com a página', pr)] * (not m(E, 'pregos'))
    diz('C7 com o caderno vazio, comando nenhum diz nome de fora', not ruim and not falta, (ruim[:5], falta) if ruim or falta else f'{n} comandos')


def c8():
    ruim = []; E, pid = mundo(); la(E, 'portela'); t0 = cmd(E, 'compra', 'claro', 10); b0 = E['gente'][pid]['moedas']; v0 = cmd(E, 'troca', 'claro', 5); g0 = E['gente'][pid]['moedas'] - b0
    k = next(k for k, x in TME.MOVES.items() if 'claro' in (x.get('preco') or {})); estado.aplica(E, 'mestre', [['mundo', 'oculto', 'reinos/move', 'poe', {k: E['relogio']['dia']}]], texto='x'); c = Conta(E); b = E['gente'][pid]['moedas']; t1 = cmd(E, 'compra', 'claro', 10); p1 = b - E['gente'][pid]['moedas']; b = E['gente'][pid]['moedas']; cmd(E, 'troca', 'claro', 10); g1 = E['gente'][pid]['moedas'] - b; c('claro'); ruim += c.ruim + [('o claro', p1, g0, g1)] * (not (p1 == 120 and g0 == 30 and g1 == 72 and g1 < 100))
    E, pid = mundo(5, False); estado.aplica(E, 'mestre', [['mundo', 'oculto', 'reinos/lances', 'poe', [dict(n=1, k='caravana', a=GRU, b=MAR, cai=99, peso=0, abriu=1)]]], texto='x'); x = VI._lances_de_fora(E); ruim += [('o lance dos dois lados', x)] * (set(x) != {GRU, MAR})
    for cid_, quer in ((False, True), (True, False)):
        E, pid = mundo(); la(E, 'altafonte'); d = E['relogio']['dia']; poe(E, 'detido', dict(r=ORV, onde='altafonte', ate=d, desde=d - 28, por='x', g=3)); poe(E, 'procurado', {ORV: dict(g=3, por='x', desde=1)})
        if cid_: poe(E, 'cidadania', {ORV: dict(desde=1, dever=d + 90)})
        VI._solta(E, pid, 'a pena acabou'); foi = bool((m(E, 'expulso') or {}).get(ORV)); la(E, VI.borda(E, ORV)); rec = str(G.primeiro('viagem.recusa', E, pid, R.ponte(ORV), 'portela') or ''); ruim += [('a pena maior', cid_, foi, rec)] * (foi != quer or ('expulso ' in rec) != quer)
    ag(E, E['relogio']['dia'] + TV.EXPULSO_DIAS); ruim += [('um ano depois', 1)] * ('expulso ' in str(G.primeiro('viagem.recusa', E, pid, R.ponte(ORV), 'portela')))
    # a maré do nome
    E, pid = mundo(); d = next(28 * n + 1 for n in range(1, 60) if L.da_vez(E, n) == 'nome'); foi = 0; N = 0
    for n in [n for n in range(1, 400) if L.da_vez(E, n) == 'nome'][:60]:
        E1 = clona(E) if N == 0 else E1; ag(E1, 28 * n + 1); [fora_da_boca(E1, x) for x in ('visto_em', 'nome_dito', 'vez_ouviu')]; E1['gente'][pid]['marca'].update(procurado={ORV: dict(g=2, por='x', desde=1)}, furadas=9); la(E1, 'barra'); L._reconhecido(E1, pid, 'barra'); N += 1; v = m(E1, 'visto_em'); foi += bool(v); ruim += [('as furadas', m(E1, 'furadas'))] * (m(E1, 'furadas') != (4 if v else 9)); ruim += [('duas vezes na maré', 1)] * bool(L._reconhecido(E1, pid, 'barra'))
    E, pid = mundo(); la(E, 'barra'); limpo = L._reconhecido(E, pid, 'barra'); diz('C8 os números que não andavam andam', not ruim and not limpo and 15 <= foi <= 45, ruim[:4] or f'claro a {p1 // 10} e volta a {g1 / 10:.1f}; reconhecido em {foi} de {N} marés do nome')


def c9():
    ruim = []; f = {'a Portela das Velas': 'à Portela das Velas', 'o Batente da Serra': 'ao Batente da Serra', 'os Dois': 'aos Dois', 'as Sete': 'às Sete', 'Pedra Rasa': 'a Pedra Rasa', 'Altafonte': 'a Altafonte'}; ruim += [(k, estado.ao_nome(k)) for k, v in f.items() if estado.ao_nome(k) != v]
    for r, lid in ((ORV, 'altafonte'), (QUI, 'fiado'), (GRU, 'batente'), (MAR, 'barra')):
        E, pid = mundo(); b = VI.borda(E, r); E['gente'][pid]['marca'].pop('caderno', None); t = chega(E, b); p = E['lugares'][R.ponte(r)]['nome']; ruim += [('a borda', b, t[:200])] * (not R.sabe(E, pid, r, 'ponte')); v = str(cmd(E, 'ver')); ruim += [('a borda fala, e o ver cala', b, v[:120])] * (R.nome(E, r) not in v)
        poe(E, 'conheceu', [R.ponte(r)]); v = str(cmd(E, 'ver', R.nome(E, r))); ruim += [('bem cru', re.findall(r'\w+:\d', v))] * bool(re.search(r'\w:\d', v)); la(E, lid); t = chega(E, lid) + str(cmd(E, 'leis', 'paga')) + str(cmd(E, 'leis')); ruim += [('grau na lei', re.findall(r'[^.]*grau \d[^.]*', t)[:2])] * bool(re.search(r'[Pp]ena[^.]*grau \d', t))
    G_ = TL.GRAU_DIZ; ruim += [('os dias', G_)] * (not all(str(TV.DETIDO['dias'][g]) in G_[g].replace('três', '3') for g in (1, 2, 3)) or str(TV.PROCURADO['multa']) not in G_[1])
    # a chance do lance é a do dado
    E, pid = mundo(); [estado.aplica(E, 'reino', R.aprende(E, pid, r), texto='x') for r in R.IDS]; o = E['mundo']['oculto']; erro = []
    for k, a, b, peso in (('caravana', GRU, MAR, 1), ('fecho', ORV, QUI, -1), ('marcos', R.HOJE, GRU, 0), ('caravana', R.HOJE, MAR, 2)):
        X = dict(n=7, k=k, a=a, b=b, cai=E['relogio']['dia'], peso=peso, abriu=1, luz=1); ch = ME._chance(E, X); s0 = estado.sorte; v = 0
        for z in range(600):
            rs = random.Random(z); pe = X['peso'] + ME._empurra(E, X, rs); pe = max(-TME.ABRE['peso'], min(TME.ABRE['peso'], pe)); v += rs.randint(1, 10) + rs.randint(1, 10) + pe >= TME.ABRE['contra']
        erro.append(round(100 * (v / 600 - ch), 1)); t = ME.lance_tela(E, pid, X); ruim += [('o lance', t[:200])] * ('Cai no' in t or 'Acontece no Dia' not in t or not re.search(r'hoje, (\d+ em 100|a chance é \?)', t))
    E['gente'][pid]['marca']['caderno'] = {}; t = ME._chance_diz(E, pid, X); ruim += [('sem saber, "?"', t)] * ('?' not in t); x = ' '.join(ME.retomar(E)); ruim += [('retomar', x)] * (' cai no' in x)
    # as Marés com artigo, e a categoria no gênero da peça
    E, pid = mundo(); d = E['relogio']['dia']; la(E, 'foz_da_penha'); T_ = []; ap = estado.aplica; estado.aplica = lambda E_, tipo, ef, **k: (T_.append(str(k.get('texto'))), ap(E_, tipo, ef, **k))[1]
    try:
        poe(E, 'procurado', {MAR: dict(g=2, por='x', desde=d)}); poe(E, 'expulso', {MAR: d - 2}); poe(E, 'acusado', {MAR: dict(g=1, por='x', ate=d + 3)}); poe(E, 'cidadania', {MAR: dict(desde=1, deve=d + 4, faltas=1)}); poe(E, 'escolhe', dict(entre=[MAR, ORV], ate=d + 7)); poe(E, 'retido', {MAR: dict(itens=['i1'])})
        T_ += [*R.mesa(E), *R.voce(E), *R.retomar(E), *VI.mesa(E), *R._fala(E, pid, next(k for k, g in E['gente'].items() if g['estado'] == 'vivo' and g['lugar'] == 'foz_da_penha' and k != pid), 'pequeno', 'manso').__repr__().split('|'), *[str(cmd(E, *a)) for a in (['ver'], ['ver', 'Marés'], ['no'], ['jura'], ['jura', 'mares'], ['jura', 'mares', 'prata'], ['jura', 'mares', 'limpa'], ['solta'], ['passa'], ['leis'], ['audiencia'])]]
        poe(E, 'detido', dict(r=MAR, onde='foz_da_penha', ate=d, desde=d - 28, por='x', g=3)); [poe(E, k, None) for k in ('cidadania', 'escolhe', 'retido')]; ag(E, d + 4); q(VI._papeis, E, pid); ag(E, d + 40); q(VI._papeis, E, pid); T_ += [nota(E), str(q(VI._entra, E, pid, 'foz_da_penha', MAR)), str(q(VI._sai, E, pid, MAR))]
        E, pid = mundo(5, False); k = next(iter(E['mundo']['noticias'])); estado.aplica(E, 'mestre', [['mundo', 'oculto', 'reinos/versao', 'poe', {k: dict(abre=(MAR, 'cara'))}]], texto='x'); E['mundo']['noticias'][k].setdefault('chegou', {})[E['gente'][pid]['lugar']] = 1; E['gente'][pid]['marca']['caderno'] = {}; R._paginas(E)
    finally: estado.aplica = ap
    ruim += [('As Sete Marés', x) for y in T_ for x in re.findall(r'.{0,20}\b(?:em|Em|de|De|a) As .{8}|As Sete Marés (?:o|já|está|paga|não) .{8}', y)][:4] + [('não se disse', w) for w in ('nas Sete Marés', 'das Sete Marés', 'às Sete Marés', 'ouve falar das Sete') if not any(w in y for y in T_)]
    x = [L._forma_diz(dict(forma=L._forma(f), cat=2), True) for f in ('espada', 'machado', 'escudo', 'placa')]; ruim += [('a categoria', x)] * (x != ['uma espada Rara', 'um machado Raro', 'um escudo Raro', 'uma armadura de placa Rara'])
    diz('C9 as palavras: a preposição, os nomes, os dias da pena e a chance', not ruim and max(map(abs, erro)) <= 6, ruim[:4] or f'erro da chance do lance, em pontos: {erro}')


def c10():
    import reinos_materia as RM
    try: import tabelas_materiais as TMA; tem = hasattr(TMA, '_p')
    except ModuleNotFoundError: tem = False
    E, pid = mundo()
    if tem: x = TMA.MATERIAL; ok = x[RM.LINHO]['dono'] == QUI and x[RM.BARBA]['dono'] == GRU and all(estado.bem_conhecido(R.chave_bem(k)) for k in (RM.LINHO, RM.BARBA)) and RC._ha(RM.LINHO)
    else: ok = RM.entra() is False and RM.virada(E) == [] and R.chave_bem(RM.LINHO) == RM.LINHO and not RC._ha(RM.LINHO)
    # a forma, com uma tabela de mentira da área 1
    import types; X = types.ModuleType('tabelas_materiais'); X.MATERIAL = {}; X._t = lambda *a: a; X._p = lambda k, nome, base, cat, *a, **m: X.MATERIAL.__setitem__(k, dict(nome=nome, base=base, cat=cat, a=a, **m)); era = sys.modules.get('tabelas_materiais'); sys.modules['tabelas_materiais'] = X
    try: ok2 = RM.entra() and RM.entra() and {k: (x['cat'], x['dono']) for k, x in X.MATERIAL.items()} == {RM.LINHO: (2, QUI), RM.BARBA: (1, GRU)} and R.chave_bem(RM.LINHO) == 'linho-de-jura:2' and all(k in TV.PROPRIA[r] for k, r in ((RM.LINHO, QUI), (RM.BARBA, GRU)))
    finally: sys.modules.pop('tabelas_materiais'); era and sys.modules.update(tabelas_materiais=era)
    diz('C10 o linho-de-jura e a barba-do-fundo entram na forma da área 1', ok and ok2, 'com a área 1' if tem else 'a área 1 não está nesta cópia: nada muda, e a forma confere')


def _saldo(E):
    """o que ele tem: a bolsa, as peças a preço de loja, menos o que ainda deve (no cordão e na palavra)"""
    pid = estado.eu(E); return E['gente'][pid]['moedas'] + sum(math.floor(mercado.valor(x) * .4) for x in E['itens']['itens'].values() if x.get('dono') == pid) - L.deve(E, pid)
def c11():
    ruim = []; tab = []; E0, pid = mundo(); la(E0, 'dois_fiadores'); poe(E0, 'oficina_propria', 'dois_fiadores'); E0['mundo']['fora'][QUI]['cofre'] = 2500; pc = [peca(E0, 'arma', 2) for _ in range(2)]; ob = [peca(E0, 'arma', c_) for c_ in (1, 1, 3)]
    def anda(E, n, para=lambda: False):
        for _ in range(n):
            ag(E, E['relogio']['dia'] + 1); q(L._nos_virada, E, pid)
            if para(): return
    s_ = estado.sorte
    for ph, como, tam in [(ph, como, tam) for ph in ('peca', 'marca', 'braco', 'oficina', 'palavra') for como in ('prazo', 'recusas') for tam in ((30 if como == 'prazo' else 120, 0) if _A else (0,))]:      # abaixo de 100 a casa não chama
        fim = {}; um = {}
        for paga in (True, False):
            for obra in ((None,) if ph != 'palavra' or paga else (None, 0, 2)):
                E = clona(E0); c = Conta(E); b0 = _saldo(E); dado = 0 if como == 'recusas' else .99
                class D(random.Random):
                    def random(s): return dado
                estado.sorte = lambda E_, k: D(1) if k.startswith('reinos|chama|') else s_(E_, k)
                try:
                    for ciclo in (0, 1):
                        P = f'peca:{pc[ciclo]}' if ph == 'peca' else ph; n = tam or min(L._penhor_teto(E, pid, P) if ciclo == 0 else n, 600) if paga or ciclo == 0 else n
                        t = cmd(E, 'no', 'pede', n, 'penhor=' + P); x = cmd(E, 'no', 'pede', n, 'penhor=' + P, 'assina')
                        if paga or ciclo == 0:
                            if 'Assinado' not in x: ruim.append((ph, como, n, x[:160])); break
                            if 'duas recusas' not in t or 'mesa nenhuma' not in t: ruim.append(('antes de assinar', t))
                        elif 'SAIU' not in x: ruim.append((ph, 'emprestaram a quem deu calote', x[:160])); break
                        if R.cofre(E, QUI) < TL.NO['reserva']: ruim.append((ph, 'o cofre', R.cofre(E, QUI)))
                        if paga:                             # paga no mesmo dia em que o outro seria executado, se foi por recusa; no prazo, se não
                            anda(E, 84 if como == 'prazo' else 70); k = next(iter(m(E, 'nos') or {}), None); k and cmd(E, 'no', 'paga', k); anda(E, 200 - (84 if como == 'prazo' else 70))
                            if m(E, 'nos'): ruim.append((ph, 'pagou e ficou', m(E, 'nos')))
                        else:
                            T0 = len(E['turno'].get('eventos') or []); d0 = E['relogio']['dia']; falas = []
                            for _ in range(200):
                                ag(E, E['relogio']['dia'] + 1); falas += q(L._nos_virada, E, pid) or []
                                w = m(E, 'palavra')
                                if w and obra is not None: v = cmd(E, 'palavra', ob[obra]); 'Cumprida' in v or cmd(E, 'palavra', ob[obra], 'assina')
                            f = next((str(x) for x in falas if 'executa o nó' in str(x)), '')
                            if ciclo == 0 and (('duas vezes ele não veio' in f) != (como == 'recusas') or ('Passaram 28 dias' in f) != (como == 'prazo')): ruim.append((ph, como, 'o porquê', f[:300]))
                        if ciclo == 0: um[paga, obra] = _saldo(E) - b0
                finally: estado.sorte = s_
                c(f'{ph} {como} {n} {paga}'); ruim += c.ruim; fim[paga, obra] = _saldo(E) - b0
        for quando, fim in (('um ciclo', um), ('dois ciclos', fim)):
          for k, v in fim.items():
            if not k[0] and v > fim[True, None]: ruim.append((ph, como, n, quando, 'não pagar rende', k[1], v, 'e pagar', fim[True, None]))
        tab.append(f"{ph}/{como}/{n}: {fim[True, None]} e {max(v for k, v in fim.items() if not k[0])}")
    # a mesa fechada: a dívida e o ano; acertou, e passou o ano: abre
    E = clona(E0); cmd(E, 'no', 'pede', 60, 'penhor=marca', 'assina'); anda(E, 114); la(E, 'dois_fiadores'); a = cmd(E, 'letra', 'escreve', 'espada', 'Incomum', 'assina'); k = next(iter(m(E, 'nos'))); cmd(E, 'no', 'paga', k); b = cmd(E, 'no', 'pede', 20, 'penhor=braco'); anda(E, 364); g = cmd(E, 'no', 'pede', 20, 'penhor=braco')
    ruim += [('a mesa fechada', a[:120], b[:120], g[:120])] * (not ('SAIU' in a and 'livro' in a and 'SAIU' in b and 'livro' in b and 'SAIU' not in g))
    # a palavra calada volta ao cordão, e o herdeiro recebe a dívida
    E = clona(E0); cmd(E, 'no', 'pede', 200, 'penhor=palavra', 'assina'); anda(E, 200, lambda: m(E, 'palavra')); v = m(E, 'palavra')['valor']; k = next(k for k, g in E['gente'].items() if k != pid and g['estado'] == 'vivo'); ef = L._heranca(E, pid, k); her = next((x[4] for x in ef if x[1] == k and x[2] == 'marca.nos'), {}); anda(E, 30); n = list((m(E, 'nos') or {}).values())
    ruim += [('a palavra calada', v, n, her)] * (not (len(n) == 1 and n[0]['valor'] == v and n[0].get('braco') and (m(E, 'procurado') or {})[QUI]['g'] == 2 and sum(map(L.devido, her.values())) == v))
    diz('C11 não pagar nunca deixa mais do que pagar, por penhor, em dois ciclos', not ruim, ruim[:4] or 'pagar e não pagar: ' + ' · '.join(tab))


def c12():
    ruim = []; E, pid = mundo(); d = E['relogio']['dia']; la(E, 'altafonte'); mx = 0
    poe(E, 'nos', dict(n1=dict(de='trigal', valor=240, juro=.1, desde=1, vence=d + 60, penhor='marca', tipo='letra'))); poe(E, 'claros', [[8, d - 1]]); poe(E, 'furadas', 12); poe(E, 'pregos', dict(rua={}, tenho={}, chama=dict(n=3, ate=d + 9, de='x'), falso=False))
    estado.aplica(E, 'mestre', [['mundo', 'oculto', 'letra/l1', 'poe', dict(de=pid, forma=L._forma('placa'), cat=2, q=60, tabela=1080, dia=1, volta=d, ate=d + 9, fase='volta', tipo='soldado')], ['mundo', 'oculto', 'reinos/lances', 'poe', [dict(n=i, k='casamento', a=GRU, b=MAR, cai=d + 5 + i, peso=0, abriu=1, luz=1) for i in (1, 2)]]], texto='x')
    for papel in ({}, dict(detido=dict(r=ORV, onde='altafonte', ate=d + 9, desde=d, por='x', g=2)), dict(escolhe=dict(entre=[ORV, QUI], ate=d + 7)), dict(cidadania={ORV: dict(desde=1, deve=d + 4), QUI: dict(desde=1, deve=d + 5)}), dict(detido=dict(r=ORV, onde='altafonte', ate=d + 9, desde=d, por='x', g=2), escolhe=dict(entre=[ORV, QUI], ate=d + 7), cidadania={ORV: dict(desde=1, deve=d + 4), QUI: dict(desde=1, deve=d + 5)}, procurado={r: dict(g=3, por='x', desde=1, premio=300) for r in R.IDS}, expulso={ORV: d - 1})):
        E1 = clona(E); [poe(E1, k, v) for k, v in papel.items()]; M_ = R.mesa(E1); t = '\n'.join(M_); n = len(t.encode()); mx = max(mx, n); v = str(cmd(E1, 'ver')); toda = R._mesa_toda(E1); fora = len(toda) - len(M_)
        if n > R.MESA_MAX or fora and f'(+{fora}: `reinos.py ver`)' not in t or not fora and '(+' in t.replace('(+1) ·', ''): ruim.append(('o teto', n, t))
        if papel and 'Papéis' not in M_[0]: ruim.append(('o que prende', t))
        if 'detido' in papel and f'DETIDO até o Dia {d + 9}' not in M_[0] or 'escolhe' in papel and 'dois juramentos' not in M_[0]: ruim.append(('o prazo', t))
        if len(M_) < 2 and len(toda) > 1 and any(len(x.encode()) + len(M_[0].encode()) < 150 for x in toda[1:]): ruim.append(('cabia', t))
        if any(x not in v for x in toda): ruim.append(('o ver não mostra', v[-300:]))
    diz('C12 na mesa, o que prende vem primeiro, e o que não cabe se diz', not ruim, ruim[:3] or f'até {mx} bytes')


def c13():
    ruim = []; E, pid = mundo(); d = E['relogio']['dia']; E['gente'][pid]['marca'].pop('letras', None)
    for fase in ('corre', 'volta', 'aceita'):
        estado.aplica(E, 'mestre', [['mundo', 'oculto', 'letra/l1', 'poe', dict(de=pid, forma=L._forma('espada'), cat=1, q=60, tabela=180, dia=1, volta=d, ate=d + 42, fase=fase, tipo='soldado')]], texto='x'); t = '\n'.join(R.retomar(E)); x = [y for y in t.split('\n') if 'Letra de obra' in y]
        ruim += [(fase, x)] * (len(x) != (fase != 'corre') or bool(x) and not all(z in x[0] for z in ('espada Incomum', f'Dia {d + 42}', str(math.ceil(180 * TL.LETRA['resgate'])))))
    # a lei que a maré suspende
    for vez_ in ('nome', 'outra'):
        E, pid = mundo(); n = next(n for n in range(2, 60) if (L.da_vez(E, n) == 'nome') == (vez_ == 'nome')); ag(E, 28 * n + 2, 1); la(E, 'foz_da_penha'); ef = [x for k in ('calar_sino', 'fogo_no_cais') for x in L._pagina(E, pid, MAR, k)]; estado.aplica(E, 'reino', ef, texto='x') if ef else None; t = '\n'.join(q(L.chegou, E, pid, 'foz_da_penha', MAR)); tem = TL.LEI[MAR]['perguntar']['crime'] in t; ruim += [('perguntar', vez_, t[:300])] * (tem != (vez_ == 'outra'))
    # o bem pelo nome
    E, pid = mundo(); la(E, 'escoria'); i = peca(E, 'arma', 1); t = str(q(RC.escoria, E, pid, [i], 'bigorna_velha')); n = next(n for n in range(2, 60) if L.da_vez(E, n) == 'ferro'); ag(E, 28 * n + 1); poe(E, 'entrou', {MAR: {}}); t2 = str(L._preso_na_vez(E, pid, 'ferro')); ruim += [('o bem cru', t, t2)] * (bool(re.search(r'\w:\d', t.split('carga')[-1][2:] + t2)) or 'metal Comum' not in t2 or 'acabou' not in t)
    # o lance da vez que passou
    E, pid = mundo(); [estado.aplica(E, 'reino', R.aprende(E, pid, r) or [['pessoa', pid, 'marca.x', 'poe', 1]], texto='x') for r in R.IDS]
    for cai in (d - 3, d, d + 5):
        ag(E, d); estado.aplica(E, 'mestre', [['mundo', 'oculto', 'reinos/lances', 'poe', [dict(n=1, k='caravana', a=GRU, b=MAR, cai=cai, peso=0, abriu=1, luz=1)]]], texto='x'); T_ = [' '.join(ME.mesa(E)), ' '.join(ME.retomar(E)), str(cmd(E, 'lance')), str(cmd(E, 'lance', '1'))]; ruim += [('o lance', cai - d, x[:160]) for x in T_ if ('qualquer dia desta semana' in x) != (cai < d) or (f'Dia {cai}' in x) != (cai >= d)]
    diz('C13 a letra no retomar, a lei suspensa, o bem pelo nome, o lance atrasado', not ruim, ruim[:4])


def c14():
    ruim = []
    for como in ('fica', 'sai', 'inverno'):
        E, pid = mundo(); r, lid = (GRU, 'bigorna_velha') if como == 'inverno' else (ORV, 'altafonte'); d = E['relogio']['dia']
        if como == 'inverno': d = 364 + 275; ag(E, d)
        la(E, lid); poe(E, 'detido', dict(r=r, onde=lid, ate=d, desde=d - 28, por='x', g=3)); E['turno'].pop('notas', None); VI._papeis(E, pid); a = '\n'.join(VI.voce_de(E, pid)) + '|' + ' '.join(VI.mesa(E)) + '|' + nota(E)
        ruim += [(como, 'não disse', a)] * (a.count(f'até o Dia {d + 7}') != 3 or 'xpulso de' not in a)
        if como == 'sai': la(E, 'castro_branco' if 'castro_branco' in E['lugares'] else L._capital(E))
        vezes = 0
        for n in range(1, 30):
            ag(E, d + n); g0 = VI.grau(E, pid, r); VI._papeis(E, pid); vezes += VI.grau(E, pid, r) > g0
            if n <= 7 and VI.grau(E, pid, r): ruim.append((como, 'antes dos 7 dias', n))
        ruim += [(como, vezes, m(E, 'procurado'), nota(E))] * (vezes != (como == 'fica') or como == 'fica' and (VI.grau(E, pid, r) != 1 or 'entrou na lista' not in nota(E)))
        ruim += [('a tela de fora', VI.voce_de(E, pid))] * (como == 'sai' and 'nem a ponte nem o barco' not in ' '.join(VI.voce_de(E, pid)))
        if como == 'sai': ag(E, d + TV.EXPULSO_DIAS); q(VI.virada, E); ruim += [('um ano depois', m(E, 'expulso'))] * bool(m(E, 'expulso'))
    diz('C14 o expulso sabe até quando sai, e quem fica é procurado, com aviso', not ruim, ruim[:4])


def c15():
    ruim = []; n = 0
    for lid, r in (('barra_branca', ORV), ('foz_da_penha', MAR), ('portela', ORV)):
        dentro = {'barra_branca': 'altafonte', 'foz_da_penha': 'barra_grande', 'portela': 'vau_do_eco'}[lid]
        for g in (0, 1, 2, 3):
            E, pid = mundo(); lid in E['lugares'] or q(VI.acorda, E, lid); la(E, lid); poe(E, 'passagem', {r: 1}); g and poe(E, 'procurado', {r: dict(g=g, por='x', desde=E['relogio']['dia'])}); t = '\n'.join(q(VI._entra, E, pid, lid, r)); x = str(G.primeiro('viagem.recusa', E, pid, 'x', dentro) or ''); n += 1; ch = VI.chance_esconder(E, pid, lid, sum(y['n'] for y in VI.proibido(E, pid, r)), [y['k'] for y in VI.proibido(E, pid, r)])
            if ('cartaz' in x) != (g >= 2) or ('cartaz' in t.lower()) != (g >= 2) or g >= 2 and f'{ch} em 100' not in t: ruim.append((lid, g, t[-200:], x[:160]))
            if g >= 2:
                import teste; r0 = teste.rola_cem; teste.rola_cem = lambda *a, **k: dict(passou=True); d0 = teste.diz; teste.diz = lambda *a: 'passou'
                try: v = cmd(E, 'passa', 'esconde')
                finally: teste.rola_cem = r0; teste.diz = d0
                x = str(G.primeiro('viagem.recusa', E, pid, 'x', dentro) or ''); ruim += [('escondido', lid, v[:120], x[:160])] * ('cartaz' in x)
    a = {x for y in TL.ROTAS for x in y[:2] if TR.CID[y[0]]['reino'] != TR.CID[y[1]]['reino']}; ruim += [('os cais', a)] * (a != set(TV.CAIS))
    diz('C15 no cais o cartaz vale como na ponte', not ruim, ruim[:3] or f'{n} chegadas')


def c16():
    ruim = []; T_ = []; ap = estado.aplica
    def grava(E, tipo, ef, **k): T_.append(('evento', str(k.get('texto')))) if '(segredo' not in str(k.get('texto')) else None; return ap(E, tipo, ef, **k)
    estado.aplica = grava
    try:
        for g in (1, 2, 3):
            for r, lid in ((ORV, 'altafonte'), (GRU, 'bigorna_velha'), (MAR, 'foz_da_penha')):
                E, pid = mundo(); la(E, lid); d = E['relogio']['dia']; q_ = next((k for k, x in E['gente'].items() if x['estado'] == 'vivo' and x['lugar'] == lid and k != pid), None); E['gente'][q_]['papel'] = 'capitão'; S_ = lambda *t: T_.extend(('tela', str(x)) for x in t)
                S_(q(L._grau, E, pid, r, 'rei', g)); S_(*VI.voce_de(E, pid), *VI.mesa(E), *VI.retomar(E), *R.voce(E), *R.mesa(E), *R.retomar(E), cmd(E), cmd(E, 'jura'), cmd(E, 'solta'), cmd(E, 'solta', 'foge'), cmd(E, 'solta', 'foge', 'ja'))
                E, pid = mundo(); la(E, lid); S_(q(L._grau, E, pid, r, 'rei', g, True)); S_(*VI.voce_de(E, pid), *VI.mesa(E), *R.voce(E), *R.mesa(E), cmd(E), cmd(E, 'jura'), cmd(E, 'passa'), cmd(E, 'audiencia'), cmd(E, 'audiencia', 'procurado'), q(VI._entra, E, pid, lid, r), q(VI._cobra_multa, E, pid, lid, r)); [S_(cmd(E, 'jura', R.nome(E, r).lower().split()[-1], 'limpa')) for _ in range(4)]
                E, pid = mundo(); la(E, lid); E['gente'][q_ if q_ in E['gente'] else pid]['papel'] = 'capitão'; poe(E, 'cidadania', {r: dict(desde=1)}); S_(q(L._grau, E, pid, r, 'rei', g)); S_(*VI.voce_de(E, pid), q(VI._contesta, E, pid, r, lid), q(VI._contesta, E, pid, r, lid)); ag(E, d + 20); poe(E, 'acusado', {r: dict(g=g, por='x', ate=d)}); q(VI._papeis, E, pid); S_(nota(E)); S_(G.primeiro('viagem.recusa', E, pid, 'x', lid))
                S_(*VI.perdoa(E, pid, r), *[cmd(E, 'leis'), cmd(E, 'leis', 'paga')]); q(L._grau_fora, E, pid)
    finally: estado.aplica = ap
    T_ += [('lei', str(y[k])) for x in TL.LEI.values() for y in x.values() for k in ('crime', 'pena', 'saida')] + [('serviço', RC.barra_branca(E, pid, [], 'barra_branca') if hasattr(RC, 'barra_branca') else '')]
    ruim = sorted({x for x in T_ if re.search(r'\bgraus?\b', x[1])}); tem = ' '.join(x[1] for x in T_); falta = [w for w in ('com aviso', 'com cartaz', 'com prêmio pela cabeça', 'o cartaz vira aviso', 'o prêmio vira cartaz') if w not in tem]
    diz('C16 a pena se diz aviso, cartaz e prêmio, nunca "grau"', not ruim and not falta, (ruim[:5], falta) if ruim or falta else f'{len(T_)} textos')


def _no(valor=600, penhor='palavra', d=1, **k): return dict(dict(de='trigal', valor=valor, juro=.1, desde=d, vence=d + 84, penhor=penhor, tipo='letra'), **k)
def _anos(E, n):
    """n dias do cordão e dos papéis dele, e mais nada"""
    pid = estado.eu(E)
    for _ in range(n): ag(E, E['relogio']['dia'] + 1); L._nos_virada(E, pid); VI._papeis(E, pid)
def c17():
    ruim = []; E, pid = mundo(); la(E, 'dois_fiadores'); cmd(E, 'no', 'pede', 600, 'penhor=palavra', 'assina'); cmd(E, 'no', 'pede', 100, 'penhor=braco', 'assina'); b = E['gente'][pid]['moedas']; la(E, L._capital(E)); c = Conta(E); _anos(E, 4 * 364)
    g = lambda E: VI.grau(E, pid, QUI); ruim += [('quatro anos', m(E, 'procurado'))] * (g(E) != 2); t = '\n'.join(R.voce(E)); ruim += [('a tela', t)] * ('nem o tempo nem o serviço' not in t or 'não o protege' not in t)
    la(E, 'fiado'); k = next(k for k, x in E['gente'].items() if x['estado'] == 'vivo' and x['lugar'] == 'fiado' and k != pid); E['gente'][k]['papel'] = 'capitão'; x = cmd(E, 'jura', 'quitania', 'limpa'); ruim += [('limpou-se devendo', x)] * ('SAIU' not in x or g(E) != 2)
    poe(E, 'procurado', None); la(E, L._capital(E)); _anos(E, 28); ruim += [('o cartaz não voltou', m(E, 'procurado'))] * (g(E) != 2)
    # quem aparece, todo mês, não é procurado: a abater o juro do mês em trabalho, ou em prata
    for como in ('trabalha', 'paga'):
        E1, _ = mundo(); poe(E1, 'nos', dict(n1=_no(300, 'braco', E1['relogio']['dia'], braco=True, calote=True, fez=E1['relogio']['dia']))); la(E1, 'fiado')
        for _ in range(4):
            _anos(E1, 20); la(E1, 'fiado'); d1 = E1['relogio']['dia']
            while (x := cmd(E1, 'no', como, 'n1', 3 if como == 'trabalha' else 45)) and 'SAIU' not in x and m(E1, 'nos')['n1']['fez'] < d1: la(E1, 'fiado')
            ruim += [(como, x)] * ('SAIU' in x)
        a = g(E1); _anos(E1, 28); ruim += [(como, a, g(E1))] * ((a, g(E1)) != (0, 2))
    estado.aplica(E, 'mestre', [['pessoa', pid, 'moedas', 'soma', 20000]], texto='x'); la(E, 'fiado'); c = Conta(E)
    for i in list(m(E, 'nos')): cmd(E, 'no', 'paga', i)
    x = [cmd(E, 'jura', 'quitania', 'limpa') for _ in range(5)]; ruim += [('pagou, e não se limpa', x)] * (g(E) != 1 or m(E, 'nos') is not None)
    # o que se executou não protege, não faz cidadão, e não é "quite"; o que ainda corre, sim
    for nos, pal, quer, cid_ in ((dict(n1=_no(2000, 'braco', braco=True, calote=True, fez=1)), None, 'leve', 0), (dict(n1=_no(2000, None, calote=True)), None, 'leve', 0), (None, dict(casa='trigal', ate=99, valor=984), 'leve', 0), (dict(n1=_no(2000, 'braco')), None, 'patrimônio', 1), (None, None, 'quite', 0)):
        E1, _ = mundo(); la(E1, 'fiado'); poe(E1, 'nos', nos); poe(E1, 'palavra', pal); est = next(k for k, l in E1['lugares'].items() if l.get('tipo') == 'estrada'); passa = mais = 0
        for f in range(120): e = L._bando_olha(dict(tipo='bando', n=3), E1, pid, dict(estrada=est, para='fiado', feitos=f)); passa += e is False; mais += isinstance(e, dict)
        t = cmd(E1, 'no') + ' '.join(R.voce(E1)); ruim += [('a faixa', quer, L.faixa(E1, pid), passa, mais, VI._pode_jurar(E1, pid, QUI)[0], t[:160])] * (L.faixa(E1, pid)[1] != quer or bool(passa) != bool(cid_) or bool(mais) != (quer == 'quite') or (VI._pode_jurar(E1, pid, QUI)[0] == '') != bool(cid_) or (pal is not None) != ('leve, 984 de prata, com a palavra empenhada' in t) or 'quite' in t.split('Quando é ruim')[0] and quer != 'quite' or bool(nos or pal) and not L.nos_de(E1, pid)['valor'])
    # a letra não honrada fecha o nó, por um ano
    E, pid = mundo(); la(E, 'dois_fiadores'); cmd(E, 'letra', 'escreve', 'espada', 'Rara', 'assina'); i = L.letras(E, pid)[0][0]; x = ' '.join(L._calote_letra(E, pid, i)); a = cmd(E, 'no', 'pede', 500, 'penhor=palavra', 'assina'); ag(E, E['relogio']['dia'] + 365); b = cmd(E, 'no', 'pede', 100, 'penhor=palavra', 'assina'); z = cmd(E, 'letra', 'escreve', 'espada', 'Incomum'); ruim += [('a letra fecha o nó', x, a, b[:90], z)] * (not ('por um ano' in x and 'SAIU' in a and 'livro' in a and 'Assinado' in b and 'SAIU' in z))
    diz('C17 o calote não prescreve, não protege, e fecha as duas mesas', not ruim and not c.ruim, (ruim + c.ruim)[:4])


def c18():
    ruim = []; E, pid = mundo(); d = 700; ag(E, d); la(E, L._capital(E)); estado.aplica(E, 'reino', R.aprende(E, pid, QUI, 'nos'), texto='x'); velha = lambda t: [int(x) for x in re.findall(r'Dia (\d+)', t) if int(x) < d]
    casos = dict(corre=(_no(d=d - 10), f'Dia {d + 74}'), vencido=(_no(d=d - 90), f'executa-se no Dia {d - 6 + 29}'), braco=(_no(d=5, braco=True, calote=True, fez=d - 5), f'procurado no Dia {d + 23}'), braco_velho=(_no(d=5, braco=True, calote=True, fez=d - 61), f'procurado no Dia {d + 23}'), oficina=(_no(d=5, casa=True, calote=True), 'a oficina paga 15'), resto=(_no(d=d - 5, penhor=None, calote=True, vence=d + 23), f'Dia {d + 23}'))
    for k, (n, quer) in casos.items():
        E1 = clona(E); poe(E1, 'nos', dict(n1=n)); M_, r, c_ = ' '.join(R.mesa(E1)), ' '.join(R.retomar(E1)), cmd(E1, 'no').split('`no pede')[0]
        for onde, t in (('mesa', M_), ('retomar', r), ('no', c_)): ruim += [(k, onde, t[:300])] * (bool(velha(t)) or quer not in t)
        dia_ = re.search(r'(executa-se|procurado) no Dia (\d+)', r)
        if dia_:                                            # e no dia dito acontece
            nn = lambda: (m(E1, 'palavra'), L._procurado(E1, pid)); a = nn(); _anos(E1, int(dia_[2]) - 1 - d); b = nn(); _anos(E1, 1); ruim += [(k, 'o dia dito', a, b, nn())] * (a != b or nn() == b)
    E1 = clona(E); poe(E1, 'nos', dict(n1=_no(d=5, braco=True, calote=True, fez=9))); poe(E1, 'procurado', {QUI: dict(g=2, por='calote', desde=9)}); t = ' '.join(R.mesa(E1) + R.retomar(E1)); ruim += [('procurado', t)] * (bool(velha(t)) or 'e é procurado' not in t)
    la(E1, 'foz_da_penha'); poe(E1, 'procurado', None); poe(E1, 'nos', dict(n1=_no(d=5))); poe(E1, 'palavra', dict(casa='trigal', ate=d - 9, valor=80)); t = ' '.join(R.mesa(E1) + R.retomar(E1)); ruim += [('no mar', t)] * (bool(velha(t)) or 'sair das Marés' not in t or 'espera do lado de cá' not in t)
    for ha in (2, 7, 30, 300): E1 = clona(E); la(E1, 'altafonte'); poe(E1, 'expulso', {ORV: d - ha}); t = ' '.join(VI.mesa(E1)); ruim += [('expulso', ha, t)] * (bool(velha(t)) or ('já devia ter saído' in t) != (ha > 7) or 'xpulso de Orvália' not in t)
    # a linha sozinha que não cabe
    E1 = clona(E); poe(E1, 'nos', dict(n1=_no(d=d - 10), n2=_no(d=d - 20))); poe(E1, 'palavra', dict(casa='trigal', ate=d + 9, valor=80)); poe(E1, 'pregos', dict(rua={}, tenho={}, chama=dict(n=3, ate=d + 9, de='x'), falso=False)); poe(E1, 'claros', [[8, d - 1]]); poe(E1, 'furadas', 12)
    estado.aplica(E1, 'mestre', [['mundo', 'oculto', f'letra/l{i}', 'poe', dict(de=pid, forma=L._forma('placa'), cat=2, q=60, tabela=1080, dia=1, volta=d, ate=d + 9 + i, fase='volta', tipo='soldado')] for i in (1, 2, 3)], texto='x'); M_ = R.mesa(E1); t = '\n'.join(M_); toda = L.mesa(E1)[0]; fora = re.search(r'\(\+(\d+): `reinos.py ver`\)$', t)
    ruim += [('a linha comprida', len(toda.encode()), M_)] * (not (len(toda.encode()) > R.MESA_MAX >= len(t.encode()) and t.startswith('Deve 1280 a leste (Dia ') and fora and t.split(' (+')[0].count('. ') + 1 + int(fora[1]) == toda.count('. ') + 1 and toda in cmd(E1, 'ver')))
    mt = R._mesa_toda; R._mesa_toda = lambda E: ['x' * 300, 'y' * 300]
    try: t = R.mesa(E1); ruim += [('nem uma parte', t)] * (t != ['Prazos de fora (+2: `reinos.py ver`)'])
    finally: R._mesa_toda = mt
    diz('C18 nenhuma data vencida na tela, e a mesa nunca se cala', not ruim, ruim[:4])


def c19():
    ruim = []; E0, pid = mundo(); la(E0, 'dois_fiadores'); poe(E0, 'oficina_propria', 'dois_fiadores'); E0['mundo']['fora'][QUI]['cofre'] = 2500; cmd(E0, 'no', 'pede', 600, 'penhor=palavra', 'assina'); cmd(E0, 'no', 'pede', 400, 'penhor=oficina', 'assina'); ganhos = []; serviu = 0; E1 = clona(E0); i_ = peca(E1, 'arma', 0); vale = mercado.valor(E1['itens']['itens'][i_])
    for s in range(12):
        E = clona(E0); E['relogio']['semente'] = s; b = E['gente'][pid]['moedas'] - 1000
        for _ in range(84):
            ag(E, E['relogio']['dia'] + 1); q(L._nos_virada, E, pid)
            for i, n in list((m(E, 'nos') or {}).items()):
                if n.get('serve'): i_ = peca(E, 'arma', 0); a = L.deve(E, pid); x = cmd(E, 'no', 'serve', i, i_); serviu += 1; ruim += [('abate', a - L.deve(E, pid), x[:120])] * (not 0 < a - L.deve(E, pid) <= vale)
        for i in list(m(E, 'nos') or {}): cmd(E, 'no', 'paga', i)
        ganhos.append(E['gente'][pid]['moedas'] - b)
    media = sum(ganhos) / len(ganhos); ruim += [('dever muito rende', media, ganhos)] * (media >= 0 or serviu < 12)
    # o mês que se paga sempre, uma vez
    for quando, partes, quer in ((1, 1, 660), (27, 1, 660), (27, 2, 660), (28, 1, 660), (56, 1, 720)):
        E = clona(E0); poe(E, 'nos', None); s_ = estado.sorte; estado.sorte = lambda E_, k: type('D', (random.Random,), dict(random=lambda s: .99))(1) if k.startswith('reinos|chama|') else s_(E_, k)
        try:
            d0 = E['relogio']['dia']; poe(E, 'nos', dict(n1=_no(600, 'marca', d0))); b = E['gente'][pid]['moedas']
            for _ in range(quando): ag(E, E['relogio']['dia'] + 1); q(L._nos_virada, E, pid)
            if partes == 2: cmd(E, 'no', 'paga', 'n1', 100); [(ag(E, E['relogio']['dia'] + 1), q(L._nos_virada, E, pid)) for _ in range(3)]
            cmd(E, 'no', 'paga', 'n1')
        finally: estado.sorte = s_
        ruim += [('o mês', quando, partes, b - E['gente'][pid]['moedas'])] * (b - E['gente'][pid]['moedas'] != quer or bool(m(E, 'nos')))
    # executado com serviço aberto: o pedido acaba ali
    for ph in ('braco', 'oficina'):
        E = clona(E0); d = 200; ag(E, d); poe(E, 'nos', dict(n1=_no(100, ph, d - 113, serve=d + 5, negou=1))); F = []
        for _ in range(40): F += L._nos_virada(E, pid); ag(E, E['relogio']['dia'] + 1)
        n = m(E, 'nos')['n1']; t = ' '.join(F); ruim += [('o serviço depois', ph, n, t)] * (t.count('executa o nó') != 1 or 'serviço não veio' in t or 'pede uma obra' in t or bool(n.get('serve')) or n['valor'] > 100)
    diz('C19 dever muito não rende, o primeiro mês se paga, e o executado não serve', not ruim, ruim[:4] or f'84 dias a dever 1000, servindo {serviu} vezes em {len(ganhos)}: {media:.0f} de prata em média')


def c20():
    ruim = []; saiu = []; E0, pid = mundo(); la(E0, 'dois_fiadores'); ag(E0, 365); poe(E0, 'nos', dict(n1=_no(100, 'marca', 300), n2=_no(300, 'braco', 300)))
    for s in range(600):
        E0['relogio']['semente'] = s; poe(E0, 'nos', dict(n1=_no(100, 'marca', 300), n2=_no(300, 'braco', 300))); t = ' '.join(L._queima(E0, pid)); foi = 'n2' not in m(E0, 'nos'); saiu += [s] * foi; ruim += [(s, t, m(E0, 'nos'))] * (('Queima' not in t) or foi != ('é o dele' in t and 'não é' not in t) or 'n1' not in m(E0, 'nos'))
    vezes = len(saiu); E0['relogio']['semente'] = saiu[0]
    for lid, dia_, tem in (('dois_fiadores', 366, 1), (L._capital(E0), 365, 1), ('fiado', 365, 1), ('dois_fiadores', 365, 0)):
        E = clona(E0); la(E, lid); ag(E, dia_); poe(E, 'nos', dict(n2=_no(300, 'braco', 300)) if tem else None); t = L._queima(E, pid); ruim += [(lid, dia_, tem, t)] * bool(t)
    E = clona(E0); poe(E, 'nos', dict(n2=_no(300, 'braco', 360))); la(E, 'dois_fiadores'); c = Conta(E); L.virada(E); c('a queima'); ruim += c.ruim + [('na virada', m(E, 'nos'), nota(E))] * (bool(m(E, 'nos')) or 'A Queima' not in nota(E))
    diz('C20 a Queima tira a maior dívida, 1 em 30, só no dia e na cidade', not ruim and 10 <= vezes <= 32, ruim[:3] or f'{vezes} em 600')


def c21():
    ruim = []; E0, pid = mundo(); d = 700; ag(E0, d); la(E0, 'fiado'); estado.aplica(E0, 'reino', R.aprende(E0, pid, QUI, 'nos') + R.aprende(E0, pid, QUI, 'letra'), texto='x'); ex = lambda **k: _no(300, 'braco', d, **dict(dict(braco=True, calote=True, fez=d), **k)); g = lambda E: VI.grau(E, pid, QUI); sal = L.diaria(E0, pid) // 3; n1 = lambda E: m(E, 'nos')['n1']
    # o executado não se adia; o que ainda corre, sim
    for k, n, vai in (('braço', ex(), 0), ('resto', _no(300, None, d, calote=True, vence=d + 28), 0), ('corre', _no(300, 'marca', d), 1)):
        E = clona(E0); poe(E, 'nos', dict(n1=n)); b = E['gente'][pid]['moedas']; x = cmd(E, 'no', 'adia', 'n1'); ruim += [('adia', k, x)] * (('SAIU' not in x) != bool(vai) or (E['gente'][pid]['moedas'] != b) != bool(vai))
    # a mesma medida: [(o dia, o que faz, quanto)] → procurado no 28º dia?
    for k, atos, foi in (('um bloco por mês', [(26, 'trabalha', 1)], 1), ('em duas partes', [(5, 'paga', 15), (20, 'paga', 15)], 0), ('falta um', [(5, 'paga', 15), (20, 'paga', 14)], 1), ('prata e trabalho', [(5, 'paga', 30 - sal), (20, 'trabalha', 1)], 0)):
        E = clona(E0); poe(E, 'nos', dict(n1=ex()))
        for a, c_, q_ in atos: _anos(E, d + a - E['relogio']['dia']); la(E, 'fiado'); x = cmd(E, 'no', c_, 'n1', q_)
        falta = re.search(r'se não abater mais (\d+), é procurado no Dia (\d+)', x); _anos(E, d + 28 - E['relogio']['dia']); ruim += [('aparecer', k, x, g(E))] * ((g(E) == 2) != bool(foi) or not falta or foi and int(falta[2]) != d + 28)
    E = clona(E0); poe(E, 'nos', dict(n1=ex())); _anos(E, 5); cmd(E, 'no', 'paga', 'n1', 15); poe(E, 'nos', dict(n1=dict(n1(E), fez=d - 28))); cmd(E, 'no', 'paga', 'n1', 15); ruim += [('o mês passado não soma', n1(E))] * (n1(E)['fez'] != d - 28)
    E = clona(E0); poe(E, 'nos', dict(n1=ex(fez=d - 27, falta=[0, sal]))); ag(E, d, M.BLOCOS_DIA - 1); a = L.deve(E, pid); x = cmd(E, 'no', 'trabalha', 'n1', 1); ruim += [('o último bloco', x, g(E), n1(E))] * (E['relogio']['dia'] != d + 1 or g(E) != 0 or n1(E)['fez'] != d or a - L.deve(E, pid) != sal)
    # nas Marés: o serviço, a execução e a letra
    E = clona(E0); la(E, 'foz_da_penha'); poe(E, 'nos', dict(n1=_no(600, 'marca', d - 5, serve=d + 2), n2=_no(200, 'braco', d - 120))); estado.aplica(E, 'mestre', [['mundo', 'oculto', 'letra/l1', 'poe', dict(de=pid, forma=L._forma('espada'), cat=2, q=60, tabela=1080, dia=1, volta=d - 60, ate=d - 9, fase='volta', tipo='soldado')]], texto='x'); _anos(E, 10); hoje = d + 10
    tela = lambda: ' '.join([L.mesa(E)[0], *L.retomar(E), cmd(E, 'no').split('`no pede')[0], cmd(E, 'letra').split('`letra')[0]]); velha = lambda t: [x for x in re.findall(r'Dia (\d+)', t) if int(x) < hoje]; t = tela()
    ruim += [('no mar', n1(E), t)] * (n1(E)['valor'] != 600 or bool(n1(E).get('negou')) or bool(velha(t)) or t.count('espera do lado de cá') < 5 or 'quando ele sair das Marés' not in t)
    la(E, 'fiado'); t = tela(); ruim += [('na volta', t)] * (bool(velha(t)) or 'executa-se hoje, na virada' not in t or 'só até a virada de hoje' not in t or 'das Marés' in t or 'lado de cá' in t); _anos(E, 1); ruim += [('a virada da volta', m(E, 'nos'))] * (n1(E)['valor'] != 660 or n1(E).get('negou') != 1 or not m(E, 'nos')['n2'].get('braco'))
    # o RETOMAR diz o procurado
    E = clona(E0); poe(E, 'nos', dict(n1=ex())); poe(E, 'procurado', {QUI: dict(g=4, por='morte', desde=d - 9, premio=90)}); t = '\n'.join(R.retomar(E)); ruim += [('retomar', t)] * ('Procurado' not in t)
    # o que se paga para acertar hoje
    E = clona(E0); poe(E, 'nos', dict(n1=_no(100, 'marca', d))); a = cmd(E, 'no'); b = E['gente'][pid]['moedas']; E1 = clona(E); cmd(E, 'no', 'paga', 'n1'); _anos(E1, 28); c_ = cmd(E1, 'no'); ruim += [('acertar hoje', a[:300], b - E['gente'][pid]['moedas'], c_[:300])] * ('para acertar hoje: 110' not in a or b - E['gente'][pid]['moedas'] != 110 or 'acertar hoje' in c_)
    diz('C21 as pontas do nó: adiar, aparecer, as Marés, o que se paga hoje', not ruim, ruim[:4])


def c22():
    import collections, lacos_var as LV, unica_gente as UG
    ruim = []; E0, pid = mundo(); chega(E0, 'fiado'); d = E0['relogio']['dia']; vazio = collections.defaultdict(lambda: 1, preco=.1); quem = lambda E: next(k for k, x in sorted(E['gente'].items()) if k != pid and x['estado'] == 'vivo' and x['lugar'] == 'fiado')
    def freg(E): k = quem(E); E['gente'][k].update(moedas=5000); E['gente'][k]['maestria'] = {'espada': 3}; [x.update(cat=0) for x in E['itens']['itens'].values() if x.get('dono') == k]; return k
    portas = {'terra': lambda E, i: (la(E, next(x['lugar'] for x in E['gente'].values() if x.get('papel') == 'guarda' and x['estado'] == 'vivo')), poe(E, 'senhorio', dict(lid=E['gente'][pid]['lugar'], qual='courela', deve=d + 1, desde=1, selo=None)), cmd(E, 'terra', 'homem', i))[-1],
              'dever': lambda E, i: (poe(E, 'cidadania', {QUI: dict(desde=1, como='x', deve=d + 1, faltas=0)}), cmd(E, 'jura', 'quitania', i))[-1],
              'palavra': lambda E, i: (poe(E, 'palavra', dict(casa='trigal', ate=d + 9, valor=10)), cmd(E, 'palavra', i, 'assina'))[-1],
              'medida': lambda E, i: q(UG._medida, E, pid, 'medida', vazio, peca=i, para=freg(E)), 'sangue': lambda E, i: q(UG._em_sangue, E, pid, 'sangue', vazio, coisa=i, com=freg(E))}
    pg = UG._paga; UG._paga = lambda *a, **k: []             # o preço e o limite da única não importam aqui
    for k, f in portas.items():
        for marco in (1, 0) if k in ('medida', 'sangue') else (1,):
            E = clona(E0); la(E, 'fiado'); i = peca(E, 'arma', 1); it = lambda: E['itens']['itens'][i]; antes = LV._foi_dele(E, pid, it()); h0 = list(it().get('historia') or [])
            if not marco: E['mundo']['oculto'].pop(G.MARCO)
            x = f(E, i); (m(E, 'u_medida') or {}).clear()        # sem a conta do freguês: só a história fala
            ruim += [(k, marco, str(x)[:160], it().get('historia'))] * (not antes or it().get('dono') == pid or (LV._foi_dele(E, pid, it()) if marco else it().get('historia') != h0))
    UG._paga = pg; diz('C22 a história diz como a peça saiu, e sem o marco nada se escreve', not ruim, ruim[:4])


if __name__ == '__main__':
    pede = [x.upper() for x in _A]; pede = ['C7', 'C11'] if pede == ['LONGAS'] else [] if pede == ['TUDO'] else pede; t = time.time()
    for n, f in (('C1', c1), ('C2', c2), ('C3', c3), ('C4', c4), ('C5', c5), ('C6', c6), ('C7', c7), ('C8', c8), ('C9', c9), ('C10', c10), ('C11', c11), ('C12', c12), ('C13', c13), ('C14', c14), ('C15', c15), ('C16', c16), ('C17', c17), ('C18', c18), ('C19', c19), ('C20', c20), ('C21', c21), ('C22', c22)):
        if pede and n not in pede: continue
        t1 = time.process_time()
        try: f()
        except (Exception, SystemExit) as e: import traceback; diz(f'{n} parou', False, ''.join(traceback.format_exception(e)[-3:])[-900:])
        print(f'       ({n}: {time.process_time() - t1:.1f} s de processador)', flush=True)
    print(f"{sum(RES.values())} de {len(RES)} certas em {time.time() - t:.0f} s" + ('' if all(RES.values()) else ' · FALHARAM: ' + '; '.join(k for k, v in RES.items() if not v))); sys.exit(0 if all(RES.values()) else 1)
