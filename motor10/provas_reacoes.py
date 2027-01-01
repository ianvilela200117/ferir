#!/usr/bin/env python3
"""provas_reacoes.py: A ETAPA DA VARIEDADE, ÁREA 2, parte 1: A PROVA DOS EFEITOS NOVOS E DAS COMBINAÇÕES (reacoes.py, efeitos_var.py, combina_var.py; o desenho: projeto/etapa_variedade/areas/02_efeitos.md, §2, §6, §7, §13).

As metas, escritas ANTES de rodar:
  RE1 NA LUTA, cada efeito faz o que diz, cobra o que diz, e a resposta escrita o anula de verdade.
  RE2 O QUE O CRÍTICO MANDOU MEDIR: Golpe Guardado, Dose, Sombra, Conta Aberta e Feitiço que Pensa na faixa deles; a Conta e a Sombra também em um contra três (o Feitiço que Pensa é arma de duelo de magos: ali se mede, e só ali se cobra); a cobrança da conta não se escreve de novo; o Compasso mexe na
      fila e a luta salva e reaberta segue igual; nenhuma luta fica sem fim. (O trinco do granizo, o sangue que volta e o calado que não se rende são de provas_estados_var.py: EV8, EV2, EV4.)
  RE3 AS COMBINAÇÕES: as doze acendem no gatilho, calam os pais marcados, cobram o troco, uma por corpo e por luta; sem a página o jogador vê o sinal, na segunda ela acende sozinha.
  RE4 O QUE NÃO MUDA: sem S['var'] a luta com efeito novo é a de sempre, dado por dado; com S['var'] e sem peça nova, também.
  RE5 A TELA: o que não se viu é "?"; a ordem torta recusa com uma frase; o que a luta grava, a alfândega aceita.
  RE6 NO MUNDO: cada efeito de fora da luta, as quatro combinações de fora, a gente do mundo usando, os prazos, a bancada. Nenhuma prata nasce. Sem o marco, nada existe.
      Em noventa dias de mundo, as peças novas chegam uma por vez, à mão de quem o desenho nomeia e à bigorna do mundo.
  RE7 A FORÇA (`mede`, a mesma luta e o mesmo dado com a peça e sem ela): fraco 0 a 5, normal 5 a 10, forte 10 a 20, apelão 20 a 40 pontos, com folga de 1 e mais o erro da conta; combinação: pelo menos +3 na luta em que acende, e na cena inteira nunca acima de +10 (+14 com pai forte).
      Aqui, sem `mede`, só os três apelões, com poucas lutas e a folga que isso pede; e contra quem sabe a resposta, cada um vale no máximo um efeito fraco (até 5).
      (A força de cada reação dos estados: python3 provas_estados_var.py mede.)

Nada é gravado no save: o mundo é gerado, em memória, numa pasta temporária.
Uso: python3 provas_reacoes.py                    tudo (menos de 1 minuto)
     python3 provas_reacoes.py mede [N] [NOME...] a força inteira, com N lutas por célula (padrão 1200: erro de uns 2 pontos)"""
import contextlib, copy, hashlib, io, json, os, random, secrets, sys, tempfile, time, types
RAIZ = os.path.dirname(os.path.abspath(__file__)); sys.dont_write_bytecode = True; sys.path.insert(0, RAIZ)
_TMP = tempfile.TemporaryDirectory(prefix='provas_reacoes_'); os.environ['MOTOR10_MUNDO'] = _TMP.name

import ganchos as G, luta as L, provas as P, tabelas as T, tabelas_efeitos as TE, tabelas_efeitos_var as V
from provas import _g, veste, padrao, mago, bruxa, arqueira
G.carrega(); G.registra_banco()
import efeitos_var as FX, combina_var as CB, estados_var as EV, reacoes as R
RES = {}


def diz(nome, ok, mais=''): RES[nome] = bool(ok); print(('ok     ' if ok else 'FALHA  ') + nome + (f'   {mais}' if mais != '' and not ok else ''), flush=True)
def q(fn, *a, **k):
    with contextlib.redirect_stdout(io.StringIO()) as b:
        try: r = fn(*a, **k)
        except SystemExit as e: return 'SAIU ' + str(e)
    return b.getvalue() if r is None or r is True else r


# ==================== NA LUTA, UM POR UM ====================
def fx(**k): return {a: ({b: True} if isinstance(b, str) else b) for a, b in k.items()}
def am(n, k, nivel=50): return veste(padrao(n, nivel, fx_prova={'amuleto': {k: True}}), arma=('espada', 2), armadura=('malha', 2), escudo=2, amuleto=2)
def luta_de(A, B, s=3, inicio='colado', **k): S = L.nova(A, B, inicio=inicio, var=True, **k); L.semente(s); S['r'] = 1; G.avisa('luta.abre', S); G.avisa('luta.rodada', S); return S
def quem(S, *n): return [L.por_nome(S, x) for x in n]
def bate(S, a, e, dano=60, w=None):
    """um golpe que já acertou: passa pelo corte e pelo aviso, como o motor faz"""
    w = w or L.arma_de(S, a); S['gv'] = {}; d = G.passa('luta.dano', dano, S, a, e, w); e['pv'] -= d; G.avisa('luta.golpeou', S, a, e, w, d, 'tronco'); return d
def ordem(S, t): return q(L.ordem, S, t)
def cont(S, k): return (S.get('conta') or {}).get(k, 0)


def um_por_um():
    # Golpe Guardado
    S = luta_de([_g('Eu', fx(arma='golpe_guardado'), controla=True)], [_g('Ele')]); a, b = quem(S, 'Eu', 'Ele'); r = ordem(S, 'Eu: chamar golpe guardado'); d1, d2 = bate(S, a, b, 20), bate(S, a, b, 15); ordem(S, 'Eu: chamar golpe guardado'); pv = b['pv']; bate(S, a, b, 10)
    diz('Golpe Guardado: guarda dois, solta com o terceiro, em dobro em quem os levaria', (d1, d2) == (0, 0) and pv - b['pv'] == 10 + 70 and 'SAIU' in str(ordem(S, 'Eu: chamar golpe guardado')), (r, d1, d2, pv - b['pv']))
    S = luta_de([_g('Eu', fx(arma='golpe_guardado'), controla=True)], [_g('Ele')]); a, b = quem(S, 'Eu', 'Ele'); ordem(S, 'Eu: chamar golpe guardado'); bate(S, a, b, 40); a['sem_arma'] = True; pv = a['pv']; G.avisa('luta.fecha_rodada', S); diz('  a resposta: desarmado, metade cai nele', pv - a['pv'] == 20 and cont(S, 'fxv_guarda_perdida'), pv - a['pv'])
    # Dose
    S = luta_de([_g('Eu', fx(arma='dose_que_espera'), controla=True)], [_g('Ele')]); a, b = quem(S, 'Eu', 'Ele'); bate(S, a, b, 20); bate(S, a, b, 20); n = R.doses_de(S, b); r = ordem(S, 'Eu: chamar dose'); pv = b['pv']; G.avisa('luta.turno', S, a); diz('Dose que Espera: dorme, não dói, e acorda toda de uma vez, à palavra', n == 32 and pv - b['pv'] == 32 and not R.doses_de(S, b), (n, pv - b['pv'], r))
    S = luta_de([_g('Eu', fx(arma='dose_que_espera'))], [_g('Ele')]); a, b = quem(S, 'Eu', 'Ele'); bate(S, a, b, 20); EV.tira(S, b, 'veneno'); n = R.doses_de(S, b); bate(S, a, b, 20); a['pv'] = 0; L._cai(S, a, 5); diz('  as respostas: o antídoto as tira; derrubado o dono, morrem com ele', n == 0 and R.doses_de(S, b) == 0 and cont(S, 'fxv_doses_mortas'))
    # Lê na Ferida
    S = luta_de([_g('Eu', fx(arma='le_na_ferida'))], [mago('Ele')]); a, b = quem(S, 'Eu', 'Ele'); bate(S, a, b, 9); k = next(iter(b.get('fxv_lido') or {}), ''); f0 = G.soma('luta.fixo', S, a, 'acerto', L.arma_de(S, a), b); b.setdefault('fxv_lanc', {})[k[4:]] = 1; G.avisa('luta.turno', S, b)
    diz('Lê na Ferida: mostra um feitiço que ele escondia; o golpe conta com isso; gasto, custa-lhe uma ação e a leitura se acaba', k.startswith('fei:') and f0 >= 1 and b['atordoado'] >= 1 and G.soma('luta.fixo', S, a, 'acerto', L.arma_de(S, a), b) < f0, (k, f0, b['atordoado']))
    S = L.nova([_g('Eu', fx(arma='le_na_ferida'))], [_g('Ele')], var=True, surpresa='B'); G.avisa('luta.abre', S); diz('  o defeito: com ela na mão não há emboscada', S['surpresa'] is None)
    # Arpéu
    S = luta_de([_g('Eu', fx(arma='arpeu'))], [_g('Ele', controla=True)]); a, b = quem(S, 'Eu', 'Ele'); bate(S, a, b, 12); b['x'] = a['x'] + 2; x0 = b['x']; G.avisa('luta.turno', S, a); diz('Arpéu: ancora e puxa uma casa', EV.esta(S, b, 'ancorado') and b['x'] == x0 - 1, (b['x'], x0)); q = [G.soma('luta.fixo', S, a, 'acerto', a['arma'], b)]; S['r'] += 1; q.append(G.soma('luta.fixo', S, a, 'acerto', a['arma'], b)); diz('Arpéu: acerta melhor quem a corrente acabou de puxar, e só nessa rodada', q[0] - q[1] == V.NOVOS['arpeu']['n']['fisga'], q)
    S = luta_de([_g('Ele', controla=True)], [_g('Eu', fx(arma='arpeu'))]); a, b = quem(S, 'Eu', 'Ele'); bate(S, a, b, 12); ordem(S, 'Ele: soltar'); G.algum('luta.acao', S, b, tuple(S['ordens']['Ele']['ac'])); diz('  a resposta: `soltar` o livra (e o gancho rasga)', not EV.esta(S, b, 'ancorado'), S['log'][-3:])
    # Come o Nome
    S = luta_de([am('Eu', 'come_o_nome')], [_g('Ele', habilidades={'corte_brasa': dict(grau=2), 'tranco': dict(grau=1)})]); a, b = quem(S, 'Eu', 'Ele'); b['id'] = 'p1'; b['agressor'] = 'Eu'; b['pv'] = 0; L._cai(S, b, 5); diz('Come o Nome: derrubou quem tem nome, a peça come uma coisa dele', (a['fxv'].get('comeu_novo') or {}).get('hab') in ('corte_brasa', 'tranco'), a['fxv'])
    # Passa por Baixo
    S = luta_de([_g('Eu', fx(armadura='passa_por_baixo'), controla=True)], [_g('Ele')]); a, b = quem(S, 'Eu', 'Ele'); s0 = a['x'] < b['x']; S['gv'] = {}; G.avisa('luta.errou', S, b, a, L.arma_de(S, b)); s1 = a['x'] < b['x']; f0 = G.soma('luta.fixo', S, a, 'acerto', L.arma_de(S, a), b); S['tempo'] = ['lama']; S['r'] = 2; x = a['x']; G.avisa('luta.errou', S, b, a, L.arma_de(S, b))
    diz('Passa por Baixo: ele erra, o dono sai do outro lado e pega o flanco; na lama, não', s0 != s1 and f0 == FX.n_('passa_por_baixo')['acerto'] and a['x'] == x and cont(S, 'fxv_passa_barrado'), (s0, s1, f0))
    # Prende o Aço
    S = luta_de([_g('Eu', fx(armadura='prende_o_aco'), controla=True)], [_g('Ele')]); a, b = quem(S, 'Eu', 'Ele'); bate(S, b, a, 60); p = b['sem_arma'] and G.algum('luta.barra', S, a, a['x'] - 1); S2 = luta_de([_g('Eu', fx(armadura='prende_o_aco'))], [_g('Ele', {'arma': {'brasa': True}})]); a2, b2 = quem(S2, 'Eu', 'Ele'); bate(S2, b2, a2, 60); diz('Prende o Aço: a arma fica, os dois ficam amarrados; o fogo a solta', p and not b2['sem_arma'] and cont(S2, 'fxv_prende_fogo'), (p, b2['sem_arma']))
    # Nada Gruda
    S = luta_de([_g('Eu', fx(armadura='nada_gruda'))], [_g('Ele')]); a, b = quem(S, 'Eu', 'Ele'); EV.poe(S, a, 'marcado', 3, 'Ele'); L._filete(S, a, 5, 3, 'fogo', soma=False); a['veneno'] = [3, 4]; a.setdefault('est', {})['benzido'] = 5; G.avisa('luta.fecha_rodada', S); diz('Nada Gruda: no fim da rodada cai tudo, o bom também', not a['filetes'] and not a.get('veneno') and not EV.esta(S, a, 'marcado') and not a['est'].get('benzido'), (a['filetes'], a.get('veneno'), a['est']))
    # Tocha Viva
    S = luta_de([_g('Eu', fx(armadura='tocha_viva'), controla=True), _g('Meu')], [_g('Ele')]); a, m, b = quem(S, 'Eu', 'Meu', 'Ele'); m['x'] = a['x']; r = ordem(S, 'Eu: chamar tocha viva'); p0, p1, p2 = a['pv'], m['pv'], b['pv']; G.avisa('luta.fecha_rodada', S); ag = G.algum('luta.agarra', S, b, a); diz('Tocha Viva: queima os dois lados e o dono; ninguém o agarra', m['pv'] < p1 and b['pv'] < p2 and a['pv'] < p0 and m['filetes'] and b['filetes'] and ag, (r, p0 - a['pv'], p1 - m['pv'], p2 - b['pv']))
    S['tempo'] = ['chuva']; G.avisa('luta.turno', S, a); diz('  a resposta: a chuva apaga, e molhado não acende', not R.tem_fogo(S, a) and 'molhado' in str(ordem(S, 'Eu: chamar tocha viva')))
    S = luta_de([_g('Eu', fx(armadura='tocha_viva'), controla=True)], [_g('Ele')]); a, b = quem(S, 'Eu', 'Ele'); b['pv'] = b['pvmax'] = 90000; ordem(S, 'Eu: chamar tocha viva'); G.avisa('luta.fecha_rodada', S); diz('  o bicho enorme não arde aos pedaços: nunca mais que um golpe médio', 0 < 90000 - b['pv'] < 200, 90000 - b['pv'])
    # Compasso
    S = luta_de([_g('Eu', fx(escudo='compasso'), controla=True), _g('Meu'), _g('Outro')], [_g('Ele')]); a, m, o = quem(S, 'Eu', 'Meu', 'Outro'); S['fila'] = ['Ele', 'Meu', 'Outro']; EV.poe(S, o, 'calado', 2, 'Ele'); G.algum('luta.acao', S, a, ('fxv', 'compasso', None, None)); f1 = list(S['fila']); i0 = m['ini_mod']; G.avisa('luta.rodada', S); i1 = m['ini_mod']; G.avisa('luta.fecha_rodada', S); diz('Compasso: os que ouvem agem já, o calado não; na rodada seguinte são os últimos, e só nela; e ouve-se longe', f1 == ['Meu', 'Ele', 'Outro'] and i1 == i0 - V.ATRASO and m['ini_mod'] == i0 and S['fxv'].get('barulho'), (f1, i0, i1, m['ini_mod']))
    # Guarda-Trovão
    S = luta_de([_g('Eu', fx(escudo='guarda_trovao'), controla=True)], [_g('Ele'), _g('Vizinho')]); a, b, v = quem(S, 'Eu', 'Ele', 'Vizinho'); v['x'] = b['x']; a['fxv']['g'] = 30
    for _ in range(5): S['gv'] = dict(aparado=True); G.avisa('luta.errou', S, b, a, L.arma_de(S, b))
    c = a['fxv'].get('carga'); pb, pv = b['pv'], v['pv']; G.algum('luta.acao', S, a, ('fxv', 'guarda_trovao', 'Ele', None)); diz('Guarda-Trovão: carrega até 3, sai no colado e corre no ferro do vizinho', c == 3 and pb - b['pv'] >= 40 and v['pv'] < pv, (c, pb - b['pv'], pv - v['pv']))
    a['fxv']['carga'] = 3; r = ordem(S, 'Eu: chamar guarda-trovão em Ele'); op0 = next((o for o in G.junta('luta.opcoes', S, a) if o['k'] == 'fxv_guarda_trovao'), None); EV.poe(S, a, 'encharcado', 3, 'Ele'); pa = a['pv']; d = FX.molhado_descarrega(S, a); ac = L._decide(S, a, False); G.algum('luta.acao', S, a, ac)
    diz('  molhou depois da ordem: segura a carga, e a luta pergunta', not r and op0 and op0['pode'] and a['pv'] == pa and a['fxv']['carga'] == 3 and any('cairiam nele' in str(x) for x in S['paradas']), (r, op0, ac, S.get('paradas')))
    op = next((o for o in G.junta('luta.opcoes', S, a) if o['k'] == 'fxv_guarda_trovao'), None); r = ordem(S, 'Eu: chamar guarda-trovão em Ele'); diz('  molhado: a tela não a oferece como ataque, e a ordem recusa dizendo quanto cai em quem', op and not op['pode'] and 'em Eu' in op['porque'] and 'SAIU' in str(r) and f'uns {d} em Eu' in str(r) and (S['ordens'].get('Eu') or {}).get('acao') != 'var', (op, r))
    r = ordem(S, 'Eu: chamar guarda-trovão em Ele assim mesmo'); S = json.loads(json.dumps(S)); a = quem(S, 'Eu')[0]; ac = L._decide(S, a, False); G.algum('luta.acao', S, a, ac); diz('  a resposta: molhado, a carga cai nele, e só se ele disser `assim mesmo`', not r and pa - a['pv'] == d > 0, (r, ac, pa - a['pv'], d))
    # Cai por Você
    S = luta_de([_g('Eu', fx(escudo='cai_por_voce'), controla=True)], [_g('Ele')]); a, b = quem(S, 'Eu', 'Ele'); it = S['itens'][FX.fontes(S, a, 'cai_por_voce')[0]]; d0 = it['dur'][0]; d = bate(S, b, a, a['pv'] + 5); d1 = it['dur'][0]; e = bate(S, b, a, 30); diz('Cai por Você: o golpe mortal dá no escudo, que perde um terço da vida; a segunda vez na luta passa', d == 0 and d0 - d1 >= it['dur'][1] // 3 and e == 30 and a['atordoado'], (d, d0, d1, e))
    S = luta_de([_g('Eu', fx(escudo='cai_por_voce'), controla=True)], [_g('Ele')]); a, b = quem(S, 'Eu', 'Ele'); r = ordem(S, 'Eu: chamar cai por você: nunca'); diz('  o dono manda guardar', bate(S, b, a, 90) == 90, r)
    # Conta Aberta
    S = luta_de([_g('Eu', fx(escudo='conta_aberta'), controla=True)], [_g('Ele'), _g('Outro')]); a, b, o = quem(S, 'Eu', 'Ele', 'Outro'); S['fila'] = ['Ele', 'Outro']; ordem(S, 'Eu: chamar conta aberta'); c = a['fxv']['conta']; pv = a['pv']; bate(S, b, a, 50); bate(S, o, a, 40); ok = a['pv'] == pv and c['por'] == dict(Ele=50, Outro=40); bate(S, a, b, 10); ok2 = c['por']['Ele'] == 0; bate(S, b, a, 20); o['estado'] = 'fugiu'; S['r'] = c['ate']; G.avisa('luta.fecha_rodada', S)
    diz('Conta Aberta: nada fere, tudo se escreve; quem ele fere se risca; o de quem fugiu está pago; cai o resto', ok and ok2 and pv - a['pv'] == int(20 * FX.n_('conta_aberta')['cobra']), (ok, ok2, pv - a['pv'])); diz('  a cobrança passa pelo PV sem se escrever de novo na conta', 'conta' not in a['fxv'] and cont(S, 'fxv_conta_escrito') == 110, cont(S, 'fxv_conta_escrito'))
    S = luta_de([_g('Eu', fx(escudo='conta_aberta'), controla=True)], [_g('Ele', moral='firme')]); a, b = quem(S, 'Eu', 'Ele'); S['fila'] = ['Ele']; ordem(S, 'Eu: chamar conta aberta'); ac = G.primeiro('luta.decide', S, b, 0); S['r'] = a['fxv']['conta']['r'] + 2; d = bate(S, a, b, 100); diz('  a resposta: quem sabe para de bater, e o golpe do dono em quem não deve vale menos', ac and ac[0] in ('anda', 'espera') and d == int(100 * FX.n_('conta_aberta')['nao_deve']), (ac, d))
    # Risca o Feitiço
    S = luta_de([mago('Eu', fx_prova=fx(foco='risca_feitico'), controla=True)], [mago('Ele')]); a, b = quem(S, 'Eu', 'Ele'); k = b['feiticos'][0]; r0 = ordem(S, 'Eu: chamar risca o feitiço'); G.primeiro('luta.vai_lancar', S, b, k, a); r = ordem(S, 'Eu: chamar risca o feitiço'); diz('Risca o Feitiço: só o que já viu; some dos dois lados', 'SAIU' in str(r0) and k not in b['feiticos'] and k not in a['feiticos'] and b['atordoado'], (r0, r))
    # Sombra de Pé
    S = luta_de([_g('Ele', controla=True)], [am('Eu', 'sombra_de_pe')]); a, b = quem(S, 'Eu', 'Ele'); G.algum('luta.acao', S, a, ('fxv', 'sombra_de_pe', None, None)); n = cont(S, 'fxv_sombra_golpe'); G.avisa('luta.turno', S, a); n2 = cont(S, 'fxv_sombra_golpe'); r = ordem(S, 'Ele: apagar sombra em Eu'); G.algum('luta.acao', S, b, tuple((S['ordens'].get('Ele') or {}).get('ac') or ('x',)))
    diz('Sombra de Pé: ao se levantar ainda não bate, e daí bate quatro vezes por turno; `apagar sombra` a desfaz sem dado, e ele fica sem sombra e com menos Firmeza', n == 0 and n2 == 4 and not R.sombra_de(S, a) and G.soma('luta.firmeza', S, a, 'prender', 'x') == FX.n_('sombra_de_pe')['firmeza'], (n, n2, r)); a['fxv'].pop('sem_sombra', None); a['fxv']['n'] = {}; S['tempo'] = ['escuro']; diz('  no escuro sem luz ela não vem', 'escuro' in str(FX.porque(S, a, 'sombra_de_pe')))
    # Troca de Casa
    S = luta_de([_g('Eu', fx(escudo='troca_de_casa'), controla=True), _g('Meu')], [_g('Ele')], inicio='perto'); a, m, b = quem(S, 'Eu', 'Meu', 'Ele'); m['x'] = a['x'] - 2; xa, xm = a['x'], m['x']; G.algum('luta.acao', S, a, ('fxv', 'troca_de_casa', 'Meu', None)); t = (a['x'], m['x']) == (xm, xa); EV.poe(S, m, 'ancorado', 3, 'Ele'); x = a['x']; G.algum('luta.acao', S, a, ('fxv', 'troca_de_casa', 'Meu', None)); diz('Troca de Casa: aliado troca; o ancorado não sai do lugar', t and a['x'] == x and cont(S, 'fxv_troca_presa'), (t, a['x'], x))
    # Água Passada
    vai = volta = 0
    for s in range(40):
        S = luta_de([am('Eu', 'agua_passada')], [_g('Ele')], s=s); a, b = quem(S, 'Eu', 'Ele'); a['veneno'] = [4, 3]; L._filete(S, a, 6, 3, 'sangria:Ele', soma=False); G.algum('luta.acao', S, a, ('fxv', 'agua_passada', 'Ele', 'Eu')); vai += bool(b.get('veneno') and b['filetes'] and not a.get('veneno') and not a['filetes']); volta += bool(a.get('veneno') and not b.get('veneno'))
    diz('Água Passada: o mal vai inteiro para o outro, ou fica se ele resiste', vai and volta and vai + volta == 40, (vai, volta))
    # Feitiço que Pensa
    S = luta_de([mago('Eu', fx_prova=fx(foco='feitico_que_pensa'), controla=True), _g('Meu')], [_g('Ele')], inicio='perto'); a, m, b = quem(S, 'Eu', 'Meu', 'Ele'); ordem(S, 'Eu: chamar feitiço que pensa'); G.avisa('luta.lancou', S, a, 'lança-de-fogo', b); v = S['fxv'].get('vivo'); m['x'] = (v or {}).get('x', 0); b['x'] = m['x'] + 1; p0, p1 = m['pv'], b['pv']
    for y in (m, b): y['pv'] = y['pvmax'] = 3000      # as quatro mordidas têm de achar o corpo ainda de pé
    p0, p1 = m['pv'], b['pv']; FX._pensa_sai(S); cedo = cont(S, 'fxv_pensa_sai'); S['r'] += 2
    for _ in range(4): FX._pensa_sai(S)
    diz('Feitiço que Pensa: leva uma volta inteira a abrir os olhos', not cedo and v['desde'] == 3, (cedo, v)); pv_ = a['pv']
    diz('Feitiço que Pensa: fica vivo numa casa e sai no corpo mais perto, amigo ou não', v and cont(S, 'fxv_pensa_sai') == 4 and m['pv'] < p0 and b['pv'] == p1, (v, p0 - m['pv'], p1 - b['pv'])); b['arma']['acerto'] = 90; b['x'] = v['x']; G.algum('luta.acao', S, b, ('fxv_apaga', 'feitiço', None)); diz('  a resposta: um golpe nele o mata, e quem o fez sente na carne', not S['fxv'].get('vivo') and a['pv'] < pv_, (pv_, a['pv']))


    S = luta_de([mago('Eu', fx_prova=fx(foco='feitico_que_pensa')), _g('Meu')], [_g('Ele'), _g('Dois')], inicio='perto'); a, m, b, o = quem(S, 'Eu', 'Meu', 'Ele', 'Dois'); m['pv'] = 1; m['x'] = a['x'] + 3; b['x'] = o['x'] = a['x'] + 30; S['fxv']['vivo'] = dict(de='Eu', k='lança-de-fogo', x=m['x'], ate=99, cat=2); n = 0; lados = set()
    while m['estado'] == 'pe' and n < 80: n += 1; FX._pensa_sai(S); lados.add(a['lado']); S['fxv'].setdefault('vivo', dict(de='Eu', k='lança-de-fogo', x=m['x'], ate=99, cat=2))
    diz('Feitiço que Pensa: o feitiço vivo mata o último companheiro, e a luta segue com quem o fez de pé', m['estado'] != 'pe' and a['estado'] == 'pe' and a['lado'] == 'A' and lados == {'A'} and not S['fim'] and '_vivo' not in S, (n, m['estado'], S['fim'], lados)); torto = []
    for s in range(290, 640):                                # (no motor de antes, 299, 492, 538, 562 e 627 acabavam com a vitória de quem ainda tinha inimigo de pé)
        L.semente(s); S = L.nova([mago('Eu', fx_prova=fx(foco='feitico_que_pensa')), _g('Meu')], [_g('Ele'), _g('Dois')], var=True); L.corre(S)
        if S['fim'] in ('A', 'B') and L.de_pe(S, L.outro(S['fim'])): torto.append(s)
    diz('  350 lutas inteiras: nenhuma acaba com gente de pé no lado que perdeu', not torto, torto)


    # quem chega no meio da luta
    from pessoas import ficha
    def reforco(p, s=4):
        L.semente(s); S = L.nova([_g('Eu', None, 60)], [_g('Ele', None, 60)], var=True)
        while S['r'] < 3 and not S['fim']: L.passo(S)
        antes = 'fxv' in S; f = L._entra(S, ficha(p), 'B', L.por_nome(S, 'Ele')['x']); return S, f, antes
    S, f, antes = reforco(_g('Novo', fx(arma='golpe_guardado', escudo='compasso'), 60)); ok = not antes and bool((S.get('fxv') or {}).get('n')) and 'g' in (f.get('fxv') or {}); L.corre(S); usado = cont(S, 'fxv_golpe_guardado')
    S, f, _ = reforco(_g('Novo', {'arma': {'vampira': TE.valor('vampira', 3), 'sangria': TE.valor('sangria', 3)}})); conversa = 'sede_antiga' in (f.get('comb_pode') or ()); S, f, _ = reforco(_g('Novo')); L.corre(S)
    diz('o reforço que entra na rodada 3 com um efeito novo o usa, e as peças dele conversam; sem peça nova, nada se marca', ok and usado and conversa and 'fxv' not in S, (ok, usado, conversa, 'fxv' in S))


# ==================== AS CENAS (a força) ====================
val = lambda k, c=3: TE.valor(k, c)
def _n(n, k=None, onde=None, **kw): return lambda: _g(n, {onde: {k: True}} if k else None, **kw)
def _ma(n, k=None, onde='foco', **kw): return lambda: mago(n, **({'fx_prova': {onde: {k: True}}} if k else {}), **kw)
def _am(n, k=None): return lambda: veste(padrao(n, 50, **({'fx_prova': {'amuleto': {k: True}}} if k else {})), arma=('espada', 2), armadura=('malha', 2), escudo=2, amuleto=2)
def _comeu(): p = _g('com', {'amuleto': {'come_o_nome': True}}, habilidades={'corte_brasa': dict(grau=2)}); p['fxv'] = dict(comeu=dict(hab='corte_brasa', de='x')); p['da_var'] = ['fxv']; return p
def _tres(n=3): return [_n(f'b{i}') for i in range(n)]
def _um(k=None, onde=None, am_=False): return lambda: veste(padrao('com', 60, moral='firme', **({'fx_prova': {onde: {k: True}}} if k else {})), arma=('espada', 3), armadura=('malha', 3), escudo=3, amuleto=3)
_FERE = lambda: _g('fere', {'arma': {'sangria': TE.valor('sangria', 2), 'brasa': True}})
_SO1 = dict(sabe=('seta', 'prender', 'escudo', 'raio'))
def _duelo(k, onde): return ('duelo', [_n('com', k, onde)], [_n('com')], [_n('b')], {})
CENAS = {   # efeito: [(cena, com, sem, inimigos, como a luta é)]; a primeira é a que decide a faixa
 'le_na_ferida': [('contra quem traz Arte, brado e poção', [_n('com', 'le_na_ferida', 'arma')], [_n('com')], [_n('b', habilidades={'corte_brasa': dict(grau=2), 'tranco': dict(grau=2), 'brado': dict(grau=1)}, carga={'cura': 2})], {})],
 'arpeu': [('contra atirador que recua', [_n('com', 'arpeu', 'arma')], [_n('com')], [lambda: arqueira('b', 90)], {})],
 'golpe_guardado': [_duelo('golpe_guardado', 'arma')], 'dose_que_espera': [_duelo('dose_que_espera', 'arma')],
 'come_o_nome': [('duelo, com uma Arte comida', [_comeu], [_n('com')], [_n('b')], {})],
 'passa_por_baixo': [_duelo('passa_por_baixo', 'armadura')], 'prende_o_aco': [_duelo('prende_o_aco', 'armadura')],      # (no nível 50 o golpe médio dá quase um quinto do PV, no degrau do limiar: +3,6; do 44 ao 60 a média é +8,1. Baixar o limiar o levaria a +11 na média)
 'nada_gruda': [('contra bruxa', [_n('com', 'nada_gruda', 'armadura')], [_n('com')], [lambda: bruxa('b')], {}), ('contra quem fere e queima', [_n('com', 'nada_gruda', 'armadura')], [_n('com')], [_FERE], {})],
 'tocha_viva': [_duelo('tocha_viva', 'armadura'), ('um contra três', [_um('tocha_viva', 'armadura')], [_um()], _tres(), {})],
 'compasso': [('3 contra 3, dono rápido', [_n('com', 'compasso', 'escudo', atributos={'Agilidade': 80}), _n('a2'), _n('a3')], [_n('com', atributos={'Agilidade': 80}), _n('a2'), _n('a3')], _tres(), {})],
 'guarda_trovao': [_duelo('guarda_trovao', 'escudo')], 'cai_por_voce': [_duelo('cai_por_voce', 'escudo')],
 'conta_aberta': [_duelo('conta_aberta', 'escudo'), ('um contra três', [_um('conta_aberta', 'escudo')], [_um()], _tres(), {})],
 'risca_feitico': [('mago contra mago', [_ma('com', 'risca_feitico', **_SO1)], [_ma('com', **_SO1)], [_ma('b')], {})],
 'sombra_de_pe': [('duelo', [_n('com', 'sombra_de_pe', 'amuleto')], [_n('com')], [_n('b')], {}), ('um contra três', [_um('sombra_de_pe', 'amuleto')], [_um()], _tres(), {})],
 'troca_de_casa': [('3 contra 3, mago atrás', [_n('com', 'troca_de_casa', 'escudo'), _n('a2'), _ma('a3')], [_n('com'), _n('a2'), _ma('a3')], [_n('b1'), _n('b2'), _ma('b3')], {})],
 'agua_passada': [('contra quem fere e queima', [_am('com', 'agua_passada')], [_am('com')], [_FERE], {})],
 'feitico_que_pensa': [('mago contra mago', [_ma('com', 'feitico_que_pensa')], [_ma('com')], [_ma('b')], {}), ('3 contra 3', [_ma('com', 'feitico_que_pensa'), _n('a2'), _n('a3')], [_ma('com'), _n('a2'), _n('a3')], _tres(), {})]}


def _par(k, efs, inim, meus=(), cheio=False, **kw):
    """a combinação k: (com a conversa, sem ela) no mesmo corpo, com as mesmas peças"""
    def faz(on):
        def f():
            p = _g('com', {a: dict(b) for a, b in efs.items()}, 50)
            if efs.get('amuleto'): p = veste(p, arma=('espada', 2), armadura=('malha', 2), escudo=2, amuleto=2)
            c = 'comb_quer' if on else 'comb_olhado'; p[c] = k if on else True; p['da_var'] = [c]; return p
        return f
    return ('no gatilho', [faz(True)] + list(meus), [faz(False)] + list(meus), inim, kw)
def _x(n, nv, **k): return lambda: _g(n, None, nv, **k)
CENAS_COMB = {
 'ferro_em_brasa': _par('ferro_em_brasa', {'arma': {'brasa': True}, 'armadura': {'devolve': val('devolve')}}, [_n('b')]), 'laco_de_fogo': _par('laco_de_fogo', {'arma': {'arpeu': True}, 'armadura': {'tocha_viva': True}}, [_n('b')]),
 'sede_antiga': _par('sede_antiga', {'arma': {'vampira': val('vampira'), 'sangria': val('sangria')}}, [_n('b')]), 'bate_estaca': _par('bate_estaca', {'arma': {'segundo_golpe': val('segundo_golpe'), 'derruba': val('derruba')}}, [_n('b1'), _n('b2')], [_n('a2')]),
 'resposta_do_ferro': _par('resposta_do_ferro', {'arma': {'segundo_golpe': val('segundo_golpe')}, 'armadura': {'devolve': val('devolve')}}, [_x('b1', 40), _x('b2', 40)], [_x('a2', 40)]),
 'nome_que_corre': _par('nome_que_corre', {'arma': {'medo': val('medo')}, 'armadura': {'temivel': val('temivel')}}, [_x(f'b{i}', 22) for i in range(3)], [_x('a2', 28)]),
 'mao_que_poupa': _par('mao_que_poupa', {'arma': {'fio_manso': val('fio_manso')}, 'amuleto': {'coragem': val('coragem')}, 'armadura': {'temivel': val('temivel')}}, [_x(f'b{i}', 24) for i in range(3)], [_x('a2', 28)]),
 'espelho_fundo': _par('espelho_fundo', {'escudo': {'refletora': val('refletora')}, 'amuleto': {'guarda_magica': val('guarda_magica')}}, [_ma('b')]),
 'rastro_quente': _par('rastro_quente', {'arma': {'arrancada': val('arrancada'), 'ceifadora': val('ceifadora')}}, [(lambda i=i: arqueira(f'b{i}', 34)) for i in range(4)], [_x('a2', 28)], inicio='perto'),
 'no_dos_dois': _par('no_dos_dois', {'arma': {'atar': val('atar')}, 'amuleto': {'firmeza': val('firmeza')}}, [_ma('b', nivel=70)]),
 'lanterna_de_caca': _par('lanterna_de_caca', {'arma': {'luz': val('luz'), 'cacadora': (val('cacadora'), 'gente')}}, [_n('b')], tempo=['escuro']),
 'carne_de_bigorna': _par('carne_de_bigorna', {'armadura': {'regenera': val('regenera'), 'robusta': val('robusta')}}, [_FERE])}


def _faz(fs): return lambda: [f() for f in fs]
CONTA = {}
def mede_uma(cena, n, seed=7000, k=None):
    """LUTA POR LUTA, COM O MESMO DADO dos dois lados (com a peça e sem ela): o que não muda não faz ruído. (pontos, % com, % sem, o erro dos pontos, a conta por luta); com k (uma combinação), também
    (em quantas acende, os pontos na luta em que acende, o erro disso)"""
    nome, com, sem, ini, kw = cena; A = B = 0; d = []; difs = []; C = {'imp': 0, 'longa': 0}
    for i in range(n):
        r = []
        for lado in (com, sem):
            L.semente(seed + i); S = L.nova(_faz(lado)(), _faz(ini)(), var=True, **kw); L.corre(S); r.append(S['fim'] == 'A')
            if lado is not com: continue
            C['imp'] += S['fim'] not in ('A', 'B'); C['longa'] = max(C['longa'], S['r']); acende = k is not None and (L.por_nome(S, 'com').get('comb') or {}).get('k') == k
            for x, y in (S.get('conta') or {}).items(): C[x] = C.get(x, 0) + y
        A += r[0]; B += r[1]; d.append(r[0] - r[1])
        if acende: difs.append(r[0] - r[1])
    def conta(v): m = len(v); md = sum(v) / m if m else 0; return 100 * md, 100 * (sum((x - md) ** 2 for x in v) / m / m) ** 0.5 if m else 100
    p, e = conta(d); r = p, 100 * A / n, 100 * B / n, e, {x: (y if x == 'longa' else y / n) for x, y in C.items()}
    return r if k is None else r + (len(difs) / n, *conta(difs))


SABE = 'contra quem sabe a resposta'
APELAO = {k: [c for c in CENAS[k] if c[0] != '3 contra 3'] + [(SABE, CENAS[k][0][1], CENAS[k][0][2], [_ma('b', moral='firme') if k == 'feitico_que_pensa' else _n('b', moral='firme')], {})] for k in ('conta_aberta', 'sombra_de_pe', 'feitico_que_pensa')}
def faixa(f): return TE.PISO_PONTOS[f], TE.FORCA_PONTOS[f]
def mede(n, so=()):
    """a faixa da força (com 1 de folga e uma vez e meia o erro medido); o apelão contra quem sabe não passa de um fraco; a combinação, na cena e NA LUTA EM QUE ACENDE"""
    ruins = []
    for k, cs in CENAS.items():
        if so and k not in so: continue
        for i, c in enumerate(cs + APELAO.get(k, [])[-1:]):
            d, a, b, e, ct = mede_uma(c, n); lo, hi = faixa(V.NOVOS[k]['forca']); f = TE.FOLGA + 1.5 * e; ok = d <= TE.FORCA_PONTOS['fraco'] + f if c[0] == SABE else lo - f <= d <= hi + f if i == 0 or c[0] == 'um contra três' and k in APELAO else d >= -5
            print(f"{'ok   ' if ok else 'FORA '} {V.NOVOS[k]['nome']:<20} {V.NOVOS[k]['forca']:<7} {c[0]:<38} {d:+5.1f} (erro {e:.1f}; {a:.0f}% contra {b:.0f}%)  usado {ct.get('fxv_' + k, 0):.2f} por luta, a mais longa {ct['longa']}", flush=True); ruins += [] if ok else [k]
    for k, c in CENAS_COMB.items():
        if so and k not in so: continue
        d, a, b, e, ct, f, dp, ep = mede_uma(c, n, k=k); fo = V.COMB[k]['f']; ok = f and dp >= 3 - 1 - 1.5 * ep and d <= TETO_CENA[fo] + 1 + 1.5 * e and dp <= TETO_ACESA[fo] + 1 + 1.5 * ep
        print(f"{'ok   ' if ok else 'FORA '} {V.COMB[k]['nome']:<24} {fo:<7} {d:+5.1f} na cena ({a:.0f}% contra {b:.0f}%), acende em {100 * f:.0f}% das lutas: {dp:+.1f} na luta em que acende (erro {ep:.1f})", flush=True); ruins += [] if ok else [k]
    print('fora da faixa: ' + (', '.join(ruins) or 'nenhum')); return ruins


# o teto de uma combinação: o desenho dá +10 na cena (+14 com pai forte); na luta em que ela acende, a prova não aceita mais que um normal e meio (15), ou um efeito forte inteiro (20) com pai forte
TETO_CENA = dict(normal=10, forte=14); TETO_ACESA = dict(normal=15, forte=20)


def criticas():
    """as mesmas contas do `mede`, com menos lutas, em DUAS SÉRIES de sementes: a faixa vale para a média das duas (erro de uns 3: a folga é de 4), e nenhuma das duas, sozinha, pode sair dela em mais de duas folgas"""
    n = 140; series = (7000, 20000); r = {}; imp = longa = 0; folga = 4
    for k, cs in APELAO.items():
        for c in cs:
            for s in series: d, a, b, e, ct = mede_uma(c, n, s); r.setdefault((k, c[0]), []).append(d); imp += ct['imp']; longa = max(longa, ct['longa'])
    md = lambda x: sum(x) / len(x); tx = lambda q: ' · '.join(f"{V.NOVOS[k]['nome']}, {c} {md(x):+.0f} ({', '.join(f'{y:+.0f}' for y in x)})" for (k, c), x in q.items()); a, b = {k: x for k, x in r.items() if k[1] != SABE}, {k: x for k, x in r.items() if k[1] == SABE}
    diz(f'RE2 os três apelões, no duelo, e a Conta e a Sombra também em um contra três: 20 a 40 pontos (folga {folga}), em duas séries', all(20 - folga <= md(x) <= 40 + folga and all(20 - 2 * folga <= y <= 40 + 2 * folga for y in x) for x in a.values()), tx(a)); print('       ' + tx(a))
    diz(f'RE2 os três contra quem sabe a resposta: não passam de um efeito fraco (até 5; folga {folga}), em duas séries', all(md(x) <= 5 + folga and max(x) <= 5 + 2 * folga for x in b.values()), tx(b)); print('       ' + tx(b))
    diz('RE2 nenhuma luta sem fim', imp <= 0.05 and longa < T.MAX_RODADAS, (imp, longa))


# ==================== AS COMBINAÇÕES ====================
def combinacoes():
    mal = []; foi = {}
    for k, c in CENAS_COMB.items():
        n = 0
        for s in range(60):
            L.semente(s); S = L.nova(_faz(c[1])(), _faz(c[3])(), var=True, **c[4]); L.corre(S); f = L.por_nome(S, 'com'); n = s
            if (f.get('comb') or {}).get('k') == k:
                foi[k] = s + 1; resta = {x for _, _, e in CB._pecas(f) for x in e} & set(CB.cala(k))
                if resta: mal.append((k, 'o pai não dormiu', resta))
                if cont(S, 'comb') > 1: mal.append((k, 'mais de uma no mesmo corpo'))
                break
        else: mal.append((k, 'não acendeu em 60 lutas'))
    diz('RE3 as doze acendem, calam os pais marcados, uma por corpo', not mal, mal)
    def corpo(**mais): p = _g('Eu', {'arma': {'vampira': val('vampira'), 'sangria': val('sangria')}}, controla=True); p.update(mais); p['da_var'] = list(mais); return p
    def roda(**m):
        for s in range(40):
            L.semente(s); S = L.nova([corpo(**m)], [_g('Ele', None, 60)], var=True); L.corre(S); f = L.por_nome(S, 'Eu')
            if f.get('comb_sinal') or f.get('comb'): return S, f
        return S, f
    S, f = roda(); a = f.get('comb_sinal') == ['sede_antiga'] and not f.get('comb') and any(x.rstrip().endswith(': ?') for x in S['log'])
    S, f = roda(comb_viu=['sede_antiga']); b = f.get('comb_foi') == ['sede_antiga'] and any('se falam: ?' in x for x in S['log'])
    S, f = roda(rx_sabe=['comb/sede_antiga']); c = not f.get('comb') and not f.get('comb_sinal')
    S = luta_de([corpo(rx_sabe=['comb/sede_antiga'])], [_g('Ele')]); r = ordem(S, 'Eu: juntar sede antiga'); d = L.por_nome(S, 'Eu').get('comb_quer') == 'sede_antiga'; S = luta_de([corpo()], [_g('Ele')]); e = str(ordem(S, 'Eu: juntar sede antiga')).startswith('SAIU')
    diz('RE3 sem a página, o sinal; depois, sozinha; com a página, só com `juntar`; sem saber, a ordem recusa', a and b and c and d and e, (a, b, c, d, e, r))
    S = luta_de([_g('Eu', {'arma': {'fio_manso': True}})], [_g('Ele')]); f, b = quem(S, 'Eu', 'Ele'); S.setdefault('fxv', {}); f['comb'] = dict(k='mao_que_poupa', v={}, pecas=[]); b['agressor'] = 'Eu'; b['pv'] = 0; L._cai(S, b, 9999); diz('RE3 A Mão que Poupa: quem ele derruba vive, mesmo do golpe maciço', b['estado'] == 'caido', b['estado'])
    S = luta_de([_g('Eu', {'armadura': {'devolve': .3}})], [_g('Ele')]); f = quem(S, 'Eu')[0]; S.setdefault('fxv', {}); f['comb'] = dict(k='resposta_do_ferro', v={}, pecas=[], q=30); w = S['itens'][f['arma']['item']]; d = w['dur'][0]; R.fim(S); diz('RE3 A Resposta do Ferro: acabou carregada, a arma perde 3', d - w['dur'][0] == 3)


# ==================== O QUE NÃO MUDA, E A LUTA SALVA ====================
def _resumo(S): return hashlib.sha1(json.dumps([S['log'], S['r'], S['fim'], [(f['nome'], f['pv'], f['x'], f['estado'], f['fol']) for f in S['L']]], ensure_ascii=False, default=str).encode()).hexdigest()


def igual():
    dif = 0; campos = set(); N = 0
    for i, (k, cs) in enumerate(CENAS.items()):
        if k in ('come_o_nome',): continue
        for s in range(3):
            r = []; N += 1
            for lado in (1, 2):
                L.semente(100 * i + s); S = L.nova(_faz(cs[0][lado])(), _faz(cs[0][3])(), var=False); L.corre(S); r.append([S['r'], S['fim'], [(f['nome'], f['pv'], f['x'], f['estado']) for f in S['L']]]); campos |= {x for x in S if x.startswith(('fxv', 'comb'))} | {x for f in S['L'] for x in f if x.startswith(('fxv', 'comb', 'doses_var'))}
            dif += r[0] != r[1]
    diz(f"RE4 sem S['var'], a peça nova não faz nada ({N} lutas, dado por dado)", dif == 0 and not campos, (dif, campos)); dif = 0
    import armas_var; era_j = armas_var.jeito; armas_var.jeito = lambda *a, **k: None      # o JEITO da arma (área 5) vale só com S['var'] e muda o dado por si: fica de fora, que aqui se mede a peça
    # o corte de feitiço (área 7) é regra nova de todo mago, com peça nova ou sem ela, e gasta ação e dado: aqui ele cala, para esta prova medir só o que é desta área. O que o corte muda, provas_elementos_var.py (EV3) mede
    try: import elementos_var as Z; corte = Z._rob_corte; Z._rob_corte = lambda S, f, ini: None
    except ImportError: corte = None
    for i, c in enumerate([CENAS['troca_de_casa'][0], CENAS['golpe_guardado'][0], CENAS['nada_gruda'][0]]):
        for s in range(12):
            r = []
            for v in (False, True): L.semente(1000 * i + s); S = L.nova(_faz(c[2])(), _faz(c[3])(), var=v); L.corre(S); r.append(_resumo(S))
            dif += r[0] != r[1]
    armas_var.jeito = era_j
    if corte: Z._rob_corte = corte
    diz("RE4 com S['var'] e sem peça nova, a luta é a mesma (36 lutas)", dif == 0, dif)
    mal = []; N = 0; tudo = [(k, c) for k, cs in CENAS.items() for c in cs[:1]] + list(CENAS_COMB.items())
    for i, (k, c) in enumerate(tudo):
        def nasce(): L.semente(i); return L.nova(_faz(c[1])(), _faz(c[3])(), var=True, **c[4])
        S = nasce(); L.D.r.seed(50 + i); L.corre(S); um = _resumo(S); S = json.loads(json.dumps(nasce(), ensure_ascii=False)); L.D.r.seed(50 + i); N += 1
        while not S['fim'] and S['r'] < T.MAX_RODADAS: L.passo(S); S = json.loads(json.dumps(S, ensure_ascii=False))
        L.corre(S)
        if um != _resumo(S): mal.append(k)
        if S['fim'] == 'empate': mal.append((k, 'sem fim'))
    diz(f'RE4 salva e reaberta a cada turno, a luta segue igual ({N} cenas: a fila do Compasso, a conta, a sombra, as conversas)', not mal, mal)


def tela():
    S = luta_de([_g('Eu', controla=True)], [_g('Ele', fx(arma='golpe_guardado', escudo='conta_aberta')), _g('Outro')]); a, b = quem(S, 'Eu', 'Ele'); c = copy.deepcopy(b); G.avisa('luta.esconde', S, c); t = json.dumps(c, ensure_ascii=False, default=str); l = G.junta('luta.linha', S, b); s = q(L.situacao, S)
    diz('RE5 o que ele traz é um sinal e "?"', 'golpe_guardado' not in json.dumps([c['arma'], c.get('fontes')], default=str) and any(x.endswith(': ?') for x in l) and not any(V.NOVOS[k]['nome'] in str(s) for k in ('golpe_guardado', 'conta_aberta')), l)
    FX.viu(S, 'golpe_guardado'); c = copy.deepcopy(b); G.avisa('luta.esconde', S, c); diz('  visto uma vez, vê-se', 'golpe_guardado' in c['arma']['efeitos'])
    S = luta_de([_g('Eu', {'arma': {'golpe_guardado': True, 'dose_que_espera': True}, 'escudo': {'compasso': True, 'troca_de_casa': True}, 'armadura': {'tocha_viva': True}}, controla=True), _g('Meu')], [_g('Ele')]); antes = json.dumps(S, sort_keys=True, default=str); op = G.junta('luta.opcoes', S, quem(S, 'Eu')[0]); diz('RE5 as opções: tudo o que ele tem, o que não dá agora com o porquê, e olhar não muda nada', {o['k'] for o in op if not o['k'].startswith('av/')} == {'fxv_' + k for k in ('golpe_guardado', 'dose_que_espera', 'compasso', 'troca_de_casa', 'tocha_viva')} and all(bool(o['ordem']) if o['pode'] else bool(o['porque']) for o in op) and all(set(o) >= {'k', 'nome', 'ordem', 'faz', 'preco', 'pode', 'porque'} for o in op) and json.dumps(S, sort_keys=True, default=str) == antes, op)
    def mostra(resp=None, visto=None):
        S = luta_de([_g('Eu', controla=True)], [am('Ele', 'sombra_de_pe')]); quem(S, 'Eu')[0].update({'fxv_resp': resp} if resp else {}); e = quem(S, 'Ele')[0]; q(G.algum, 'luta.acao', S, e, ('fxv', 'sombra_de_pe', None, None)); S['fxv']['vivo'] = dict(de='Ele', k='projetil', x=quem(S, 'Eu')[0]['x'], ate=S['r'] + 4, cat=4)
        if visto: S['conta'][visto] = 1
        op = [o['ordem'] for o in G.junta('luta.opcoes', S, quem(S, 'Eu')[0])]; return op, str(q(L.situacao, S)), ordem(S, 'Eu: apagar'), ordem(S, 'Eu: apagar sombra em Ele')
    a, b, c = mostra(), mostra(['sombra_de_pe', 'feitico_que_pensa']), mostra(visto='fxv_sombra_desfeita'); em = lambda m: any('apagar sombra' in x or 'apagar feiti' in x for x in m[0]) or 'apagar sombra' in m[1] or 'apagar feiti' in m[1] or 'sombra' in str(m[2])
    diz('RE5 o que cala o apelão dos outros não se diz antes de descoberto: só o sinal e "?"', not em(a) and 'o que a desfaz: ?' in a[1] and 'o que o mata: ?' in a[1], a[:3]); diz('  com a página da resposta, ou vista a resposta nesta luta, a mesa diz', 'apagar sombra em Ele' in b[0] and any('feitiço' in x for x in b[0]) and 'desfaz: ?' not in b[1] and 'apagar sombra em Ele' in c[0], (b[0], c[0]))
    diz('  e quem adivinha pode tentar', not a[3], a[3])
    S = luta_de([_g('Eu', {'arma': {'golpe_guardado': True}, 'escudo': {'compasso': True}}, controla=True), _g('Meu', controla=True)], [_g('Ele')]); r0 = str(ordem(S, 'Eu: compasso')); r1 = str(ordem(S, 'Eu: dançar')); r2 = str(ordem(S, 'Meu: compasso')); S2 = L.nova([_g('Eu', {'escudo': {'compasso': True}}, controla=True)], [_g('Ele')]); r3 = str(ordem(S2, 'Eu: compasso'))
    diz('RE5 a palavra que ninguém conhece: a recusa lista as ordens da etapa que ele tem, e sugere a do efeito dito', all('soltar NOME' in x for x in (r0, r1, r2)) and 'chamar Golpe Guardado|Compasso' in r1 and 'Será `Eu: chamar Compasso`?' in r0 and 'Será' not in r1 and 'Compasso' not in r2 and r3.endswith('com a Sede: sede)'), (r0, r1, r2, r3))
    quem(S, 'Meu')[0]['rx_leva'] = ['balde', 'corpo']; r = str(ordem(S, 'Meu: dançar')); diz('  e o que ele leva para armar', 'jogar balde em NOME' in r and 'pôr o corpo em NOME' in r, r)
    r = random.Random(4); W = ['chamar', 'apagar', 'juntar', 'golpe', 'guardado', 'dose', 'tocha', 'em', 'Ele', 'Meu', ':', 'nunca', 'compasso', 'troca', 'de', 'casa', 'sombra', 'espelho', 'risca', '7', 'água', 'conta']; mal = []
    for _ in range(300):
        T_ = json.loads(json.dumps(S)); t = 'Eu: ' + r.choice(W[:3]) + ' ' + ' '.join(r.choice(W) for _ in range(r.randint(0, 4)))
        try: ordem(T_, t)
        except Exception as x: mal.append((t, repr(x)))
    diz('RE5 ordem torta recusa com uma frase (300)', not mal, mal[:3])
    preso = []
    for i, k in enumerate(('prende_o_aco', 'le_na_ferida', 'risca_feitico', 'compasso', 'cai_por_voce')):
        c = CENAS[k][0]
        for s in range(8):
            L.semente(900 + 10 * i + s); S = L.nova(_faz(c[1])(), _faz(c[3])(), var=True); perdeu = {}
            while not S['fim'] and S['r'] <= 8:
                n = (S['fila'] or [None])[0]; L.passo(S); f = L.por_nome(S, n) if n else None
                if f and f.get('perde_turno'): perdeu[n] = perdeu.get(n, 0) + 1
            preso.append(max(perdeu.values(), default=0))
    diz('RE5 ninguém perde mais de 3 dos primeiros 8 turnos', max(preso) <= 3, max(preso))


# ==================== O MUNDO ====================
_E0 = {}
def _pouca_conta(liga=[None]):
    """a tela com um ensaio só por ordem (e, na segunda vez, a de sempre): para olhar o que aparece e o que se aceita, não o quanto rende"""
    import tabelas_leitura as TL
    ks = ('TURNOS', 'PISO', 'PISO_PENEIRA', 'PENEIRA', 'ENSAIOS', 'LE_ENSAIOS', 'LE_ENSAIOS_PISO', 'LE_TURNOS')
    if liga[0] is None: liga[0] = {k: getattr(TL, k) for k in ks}; [setattr(TL, k, 1) for k in ks]
    else: [setattr(TL, k, v) for k, v in liga[0].items()]; liga[0] = None


def olhar(n=int(os.environ.get('N_OLHAR', 24))):
    """DESENHAR A TELA NÃO MUDA A LUTA: em lutas sorteadas, com efeitos, conversas, decretos, estados e preparos dos dois lados, a luta e o dado são os mesmos antes e depois de cada tela, e de cada linha que um módulo põe nela"""
    import tabelas_marcas_var as TM_
    _pouca_conta(); r = random.Random(77); mal = []; telas = 0; TIPOS = ('arma', 'armadura', 'escudo', 'amuleto'); viu = set(); conv = [(k, [p.rstrip('!') for p in c['pais']]) for k, c in V.COMB.items() if all(p.rstrip('!') in TE.EFEITOS for p in c['pais'])]
    def gente_(nm_, **k):
        fx_ = {}; ks = [k_ for k_ in V.NOVOS if V.NOVOS[k_]['cena'] != 'fora']; par = r.choice(conv)
        for e in r.sample(ks, 3) + (['prende_o_aco'] if r.random() < .5 else []) + (par[1] if r.random() < .5 else []):
            t = next((t for t in TIPOS if t in TE.EFEITOS[e]['pecas']), None); t and fx_.setdefault(t, {}).update({e: 'gente' if e == 'cacadora' else True if TE.EFEITOS[e].get('tipo') != 'numero' else val(e)})
        p = _g(nm_, fx_, **k) if r.random() < .7 else mago(nm_, **k); p['comb_viu'] = [par[0]]; p['rx_sabe'] = ['comb/' + par[0]] if r.random() < .5 else []; return p
    for i in range(n):
        L.semente(5000 + i); S = L.nova([gente_('Ana', controla=True), gente_('Rui', controla=i % 3 == 0)], [gente_('Gil'), gente_('Leo')], var=True, inicio=r.choice(('colado', 'perto')), tempo=r.choice(([], ['chuva'], ['escuro'], ['água']))); FX.marca(S); CB._marca(S); EV.leva_preparo(S, lambda f: r.choice(('salteador', 'guarda', '')))
        d = r.choice(list(TM_.DECRETOS)); S['L'][r.randrange(4)]['mv'] = dict(dec=[dict(iid='i9', k=d, cat=5, nome='a peça')])
        for _ in range(40):
            if S['fim']: break
            f = r.choice(L.de_pe(S)); r.random() < .15 and EV.poe(S, f, r.choice(list(EV.ESTADOS)), 2, 'Leo:raiz'); r.random() < .05 and (S['itens'][f['arma']['item']].__setitem__('dur', [0, 9]) if f['arma'].get('item') in S['itens'] else None)
            era = json.dumps(S, sort_keys=True, default=str); dado = L.D.r.getstate(); telas += 1
            if _ % 5 == 0: q(L.situacao, S)
            for f in S['L']:
                for h in ('luta.opcoes', 'luta.linha'): viu |= {o['k'] if isinstance(o, dict) else o.split(':')[0][:12] for o in G.junta(h, S, f)}
            G.junta('luta.lugar', S); [G.avisa('luta.esconde', S, copy.deepcopy(f)) for f in S['L']]
            if json.dumps(S, sort_keys=True, default=str) != era: d_ = json.loads(era); mal.append((i, S['r'], [k for k in S if json.dumps(S[k], sort_keys=True, default=str) != json.dumps(d_.get(k), sort_keys=True, default=str)])); break
            if L.D.r.getstate() != dado: mal.append((i, S['r'], 'o dado andou')); break
            for f in S['L']:
                if f.get('controla') and f['estado'] == 'pe' and r.random() < .5 and (op := [o for o in G.junta('luta.opcoes', S, f) if o['pode'] and o['ordem']]):
                    o = r.choice(op); s_ = q(L.ordem, S, f"{f['nome']}: {o['ordem']}"); str(s_).startswith('SAIU') and 'não ouve ordem' not in str(s_) and mal.append((i, 'a ordem da tela foi recusada', o['ordem'], str(s_)[:160]))
            L.passo(S)
    _pouca_conta(); diz(f'RE9 olhar não muda nada: {telas} telas em {n} lutas sorteadas, e toda ordem que a tela oferece é aceita ({len([k for k in viu if str(k)[:3] in ("fxv", "rx_", "dec", "com", "jun")])} linhas diferentes)', not mal and telas > n * 5, mal[:6])


def _abre(E, pid, B, meus=(), **C):
    """a luta do mundo pelo caminho do jogo: ato.luta_nova, e o arquivo que ela deixou; devolve (a luta, a primeira tela)"""
    import ato
    arq, sai = os.path.join(_TMP.name, 'ab_c.json'), os.path.join(_TMP.name, 'ab_l.json'); json.dump(dict(A=[dict(id=pid)] + [dict(id=x) for x in meus], B=B, **C), open(arq, 'w')); E['turno']['lutas'] = []
    if os.path.exists(sai): os.remove(sai)
    r = q(ato.luta_nova, E, arq, sai); os.path.exists(sai) or sys.exit(str(r)); E['turno']['lutas'] = []; return json.load(open(sai)), r


def abertura():
    """A PARADA DE ABERTURA, pelo caminho do jogo (ato.luta_nova, a tela, luta.leva com a primeira ordem; nenhum aviso à mão): cada efeito, cada combinação, cada decreto, cada estado e cada preparo aparece nela, e a ordem que ela oferece é aceita"""
    import estado, itens, caderno, tabelas_marcas_var as TM_
    _pouca_conta()
    E, pid = mundo(); vivo = sorted(k for k, p in E['gente'].items() if p['estado'] == 'vivo' and k != pid and p['nivel'] >= 12 and p.get('papel') in ('guarda', 'capitão', 'aventureiro', 'caçador')); meus = vivo[:1]; B = [dict(nome='Ralo', nivel=20, veste=dict(arma=['espada', 1], armadura=['couro', 1])), dict(nome='Bruno', nivel=20, veste=dict(arma=['espada', 1], armadura=['malha', 1]))]
    U = dict(arma='arma', armadura='veste', escudo='escudo', amuleto='pescoco', foco='foco'); SLOT = {}
    def nua(): [estado.aplica(E, 'mestre', [['item', k, 'uso', 'poe', None]], texto='tira') for k, it in list(E['itens']['itens'].items()) if it.get('dono') == pid and it.get('uso')]
    def veste_(tipo, ks, cat=5, **k):
        if tipo == 'arma': k.setdefault('familia', 'espada')
        if tipo in ('armadura', 'foco'): k.setdefault(*(('material', 'malha') if tipo == 'armadura' else ('forma', 'varinha')))
        estado.aplica(E, 'gera', [['item', 'nasce', itens.item(tipo, cat, dono=pid, efeitos=[dict(chave=x, **({'contra': 'gente'} if x == 'cacadora' else {})) for x in ks], **k)]], texto='a peça'); i = f"i{E['itens']['seq']:04d}"; estado.aplica(E, 'mestre', [['item', i, 'uso', 'poe', U[tipo]]], texto='veste'); return i
    def tenta(S, tela, nm_, acha, passivo=False):
        """a linha (ou o porquê) está na lista e na tela; a tela não muda nada; a ordem oferecida entra, e a luta anda"""
        f = next(f for f in S['L'] if f.get('id') == pid); era = json.dumps(S, sort_keys=True, default=str); t2 = q(L.situacao, S); op = [o for o in G.junta('luta.opcoes', S, f) if acha(o)]
        if json.dumps(S, sort_keys=True, default=str) != era or json.dumps(json.load(open(os.path.join(_TMP.name, 'ab_l.json')))['r']) != '0': return 'a tela mexeu na luta'
        if passivo: return None if nm_ in tela + t2  else 'não aparece'
        if not op: return 'não está nas opções'
        o = op[0]; onde = tela + t2
        if o['pode'] and o['ordem'] not in onde or not o['pode'] and nm_ not in onde: return f"não está na tela: {o['ordem'] or o['porque']}"
        if o['pode']:
            r = q(L.leva, S, [f"{f['nome']}: {o['ordem']}"])
            if str(r).startswith('SAIU'): return str(r)
            q(L.corre, S, interativo=True)
        return None
    mal, n, luta_ = [], 0, dict(inicio='colado')
    for k, x in V.NOVOS.items():
        if x['cena'] == 'fora': continue
        nua(); tipo = x['pecas'][0]; veste_(tipo, [k]); tipo == 'arma' or veste_('arma', []); S, t = _abre(E, pid, B, meus, **luta_); f = next(f for f in S['L'] if f.get('id') == pid)
        if k == 'risca_feitico': f['fxv_paginas'] = ['raio']
        e = tenta(S, t, x['nome'], lambda o: o['k'] == 'fxv_' + k, passivo=k in FX.SOZINHOS); n += 1; e and mal.append((k, e))
    diz(f'RE8 A ABERTURA: cada efeito de luta aparece na primeira tela, e a ordem que ela oferece é aceita ({n})', not mal, mal)
    # muitos juntos: o que só se cala não toma o lugar do que se chama, e o que se chama nunca vai seco para o `também:`
    nua(); veste_('arma', ['golpe_guardado', 'dose_que_espera']); veste_('armadura', ['prende_o_aco', 'tocha_viva']); veste_('escudo', ['cai_por_voce', 'compasso']); veste_('amuleto', ['sombra_de_pe', 'agua_passada'])
    S, t = _abre(E, pid, B, meus, **luta_); f = next(f for f in S['L'] if f.get('id') == pid); ls = t.split('\n'); cima = [l for l in ls if l.startswith('  `')]; tam = next((l for l in ls if l.startswith('  também:')), ''); ops = [o for o in G.junta('luta.opcoes', S, f) if o['k'].startswith('fxv_') and o['pode']]
    cala = [o['ordem'] for o in ops if o['k'][4:] in FX.MODOS]; chama = [o for o in ops if o['k'][4:] not in FX.MODOS]
    diz('RE8 na abertura, o que só se liga e desliga vai no fim, com o que vale agora, e o que se chama está em cima ou diz em `também:` o que faz e quanto custa', len(cala) >= 2 and len(chama) >= 3 and all(c in tam and not any(c in l for l in cima) for c in cala) and all(any(f"`{o['ordem']}`" in l for l in cima) or f"`{o['ordem']}` ({V.CURTO[o['k'][4:]]})" in tam for o in chama) and '`chamar cai por você: nunca` (vale sozinho: qualquer golpe grande; ou `: mortal`)' in tam, (cala, [o['ordem'] for o in chama], cima, tam))
    diz('RE8 e todo efeito que se chama tem as poucas palavras e o preço', {k for k, x in V.NOVOS.items() if x['cena'] != 'fora' and k not in FX.MODOS and k not in FX.SOZINHOS} == set(V.CURTO) and all(len(x) <= 50 for x in V.CURTO.values()), sorted(V.CURTO))
    # o efeito e o núcleo na mesma mão: `chamar` é dos dois, cada um atende ao seu nome, e a recusa traz a lista inteira
    nua(); i = veste_('arma', ['golpe_guardado', 'dose_que_espera']); E['itens']['itens'][i].update(nucleo_de='serpe', nucleo_cat=3); R_ = {}
    def nova(): S, t = _abre(E, pid, B, meus, **luta_); return S, next(f for f in S['L'] if f.get('id') == pid), t
    S, f, t = nova(); era = json.dumps(S, sort_keys=True, default=str); q(L.situacao, S); [G.junta('luta.opcoes', S, x) for x in S['L']]; R_['a tela da abertura não muda a luta'] = json.dumps(S, sort_keys=True, default=str) == era; R_['e mostra os dois'] = '`chamar golpe guardado`' in t and '`chamar núcleo`' in t
    r = str(ordem(S, f"{f['nome']}: chamar trombeta")); R_['o nome errado: a recusa com a lista inteira'] = r.startswith('SAIU') and all(x in r for x in ('`chamar núcleo`', '`chamar golpe guardado`')); R_['e nada se gasta'] = not S['ordens'].get(f['nome']) and not (f.get('fxv') or {}).get('guarda')
    r = str(ordem(S, f"{f['nome']}: chamar golpe guardado")); R_['o efeito atende ao nome dele'] = not r.startswith('SAIU') and bool((f.get('fxv') or {}).get('guarda')) and not any(x['armado'] for x in f.get('nuc') or ()) and (S['ordens'].get(f['nome']) or {}).get('ac', [''])[0] != 'nucleo'
    S, f, t = nova(); r = str(ordem(S, f"{f['nome']}: chamar núcleo")); R_['`chamar núcleo` vai ao núcleo'] = not r.startswith('SAIU') and (S['ordens'].get(f['nome']) or {}).get('ac', [''])[0] == 'nucleo' and not (f.get('fxv') or {}).get('guarda'); L.semente(5); S['r'] = 1; q(G.avisa, 'luta.abre', S); ac = L._decide(S, f, False); q(G.algum, 'luta.acao', S, f, ac); R_['e ele responde na luta'] = ac[0] == 'nucleo' and (S.get('conta') or {}).get('nucleo', 0) == 1
    nua(); veste_('arma', ['golpe_guardado']); S, f, t = nova(); r = str(ordem(S, f"{f['nome']}: chamar núcleo")); R_['sem núcleo, a recusa é a do efeito'] = r.startswith('SAIU') and 'Golpe Guardado' in r
    ruins = [(k, v) for k, v in R_.items() if v is not True]; diz('RE8 o efeito e o núcleo no mesmo lutador: `chamar` acha os dois, e recusa com a lista inteira', not ruins, ruins)
    mal, n = [], 0
    for k, c in V.COMB.items():
        if k in ('nada_se_perde', 'feita_para_um', 'teima_da_pedra', 'penhor_de_segredo'): continue
        for sabe in (True, False):
            nua(); por = {}; [por.setdefault(next(t for t in ('arma', 'escudo', 'armadura', 'amuleto') if t in TE.EFEITOS[p.rstrip('!')]['pecas'] or t == 'amuleto'), []).append(p.rstrip('!')) for p in c['pais']]; [veste_(t, ks, **({'familia': 'espada'} if t == 'arma' else {})) for t, ks in por.items()]
            if sabe: estado.aplica(E, 'mestre', caderno.aprende(E, pid, 'comb/' + k, 'x'), texto='x')
            else: E['gente'][pid]['marca'].get('caderno', {}).pop('comb/' + k, None)
            S, t = _abre(E, pid, B, meus, **luta_); n += 1; f = next(f for f in S['L'] if f.get('id') == pid)
            e = tenta(S, t, c['nome'], lambda o: o['nome'] == c['nome'] or c['nome'] in o['faz'] or o['k'].endswith(k)) if sabe else ('sem a página, a tela conta o segredo' if c['nome'] in t else None if k in (f.get('comb_pode') or ()) else 'o par não se conhece'); e and mal.append((k, sabe, e))
        E['gente'][pid]['marca'].get('caderno', {}).pop('comb/' + k, None)
    diz(f'RE8 cada combinação: com a página, `juntar` está na primeira tela e é aceita; sem ela, nada se diz ({n})', not mal, mal)
    mal = []
    for k, x in TM_.DECRETOS.items():
        nua(); i = veste_('arma', [], familia='espada'); estado.aplica(E, 'mestre', [R._p(E, i, 'dec', k), R._p(E, i, 'u_dec', None)], texto='x'); S, t = _abre(E, pid, B, meus, **luta_); e = tenta(S, t, x['nome'], lambda o: o['k'] == 'decreto'); e and mal.append((k, e))
    diz(f'RE8 cada decreto ({len(TM_.DECRETOS)})', not mal, mal)
    mal = []; nua(); veste_('arma', [], familia='martelo')
    for k in EV.TX.PREPARA:
        S, t = _abre(E, pid, B, meus, **dict(luta_, tempo=['chuva'] if k == 'corpo' else [])); f = next(f for f in S['L'] if f.get('id') == pid); f['rx_leva'] = [k]; e = tenta(S, '', EV.TX.PREPARA[k]['rotulo'], lambda o: o['k'] == 'rx_prepara'); e and mal.append((k, e))
    for k in EV.TX.SOLTA:
        S, t = _abre(E, pid, B, meus, **luta_); f = next(f for f in S['L'] if f.get('id') == pid); f['rx_leva'] = []; EV.poe(S, f, k, 2, 'Ralo:ferro'); e = tenta(S, '', 'Soltar-se', lambda o: o['k'] == 'rx_soltar'); e and mal.append((k, e))
    _pouca_conta()
    diz(f'RE8 cada preparo ({len(EV.TX.PREPARA)}) e o soltar-se de cada estado que se solta ({len(EV.TX.SOLTA)})', not mal, mal)


def mundo(marco=True, s=1):
    import estado, gera, cria, peso
    if s not in _E0: _E0[s] = q(gera.mundo, s)[0]; q(cria.nasce, _E0[s], 'humano', 2, 'fio', 'Prova'); q(peso.entrada, _E0[s])
    E = copy.deepcopy(_E0[s])
    if marco: estado.aplica(E, 'entrada', [['mundo', 'oculto', 'entrada/variedade', 'poe', 1]], texto='a etapa, na prova')
    estado.da_etapa_registra(E); return E, estado.eu(E)


def noMundo():
    import estado, itens, mercado, caderno, gente, ato, corpo, pessoas, oficio, coleta_fx, tabelas_oficio as TO, tabelas_mundo as M
    E, pid = mundo(False); fora = [k for k in V.NOVOS if k in TE.EFEITOS] + [k for k in V.FERRAMENTA_NOVOS if k in TO.FERRAMENTA_EFEITOS]; x = json.dumps(E, sort_keys=True, default=str); R.virada(E); diz('RE6 sem o marco: nada no catálogo, a virada e a mesa calam, os comandos recusam', not fora and not R.mesa(E) and not R.so_mestre(E) and json.dumps(E, sort_keys=True, default=str) == x, fora)
    E, pid = mundo(); diz('RE6 com o marco: os 24 no catálogo, e a peça da história não muda', all(k in TE.EFEITOS for k in V.NOVOS) and all(k in TO.FERRAMENTA_EFEITOS for k in (*V.FERRAMENTA_NOVOS, *V.COLETA_NOVOS)) and len(V.NOVOS) + len(V.FERRAMENTA_NOVOS) + len(V.COLETA_NOVOS) == 24); lid = E['gente'][pid]['lugar']
    def poe(tipo, cat, **k): estado.aplica(E, 'gera', [['item', 'nasce', itens.item(tipo, cat, **k)]], texto='a peça da prova'); return f"i{E['itens']['seq']:04d}"
    def veste_(p, i, uso): [estado.aplica(E, 'mestre', [['item', k, 'uso', 'poe', None]], texto='tira') for k, it in list(E['itens']['itens'].items()) if it.get('dono') == p and it.get('uso') == uso]; estado.aplica(E, 'mestre', [['item', i, 'uso', 'poe', uso]], texto='veste')
    def com(tipo, cat, ks, uso=None, dono=None, **k): i = poe(tipo, cat, dono=dono or pid, efeitos=[dict(chave=x) for x in ks], **k); uso and veste_(dono or pid, i, uso); return i
    def cli(*a): return q(R.VERBOS[a[0]], E, list(a[1:]))
    def dia(n): E['relogio']['dia'] += n
    prata = lambda: mercado.prata_do_mundo(E); ouve = sorted(k for k, x in E['gente'].items() if x['lugar'] == lid and x['estado'] == 'vivo' and k != pid and x.get('papel') != 'criança'); k, k2 = ouve[0], ouve[1]
    # Punhado de Casa
    i = com('amuleto', 2, ['punhado_de_casa'], 'pescoco'); a = G.junta('bloco', E, pid, 'nada', 'chao'); r = cli('terra', i); b = G.junta('bloco', E, pid, 'nada', 'chao'); s = sum(x[4] for x in b if x[2] == 'sono'); dia(28); c = G.junta('bloco', E, pid, 'nada', 'chao'); diz('Punhado de Casa: com a terra o chão descansa como cama; 28 dias depois, não', not [x for x in a + c if x[2] == "sono"] and s == M.SONO_CAMA - M.SONO_CHAO and 'terra de' in r, (a, b, c, r))
    # Boca Costurada
    i = com('amuleto', 2, ['boca_costurada'], 'pescoco'); r = cli('segredo', i, k, 'foi ele quem abriu a porteira'); g = R._r(E, i).get('segredo') or {}; r2 = cli('segredo', i, k2, 'outra'); r3 = cli('trinca', i); diz('Boca Costurada: uma verdade a cada 7 dias; repetida, a peça trinca e a pessoa sabe', g.get('de') == k and 'SAIU' in r2 and E['itens']['itens'][i]['dur'][0] == 0 and gente.opiniao(E, k, pid)[0] < 0, (r, r2, r3, gente.opiniao(E, k, pid)))
    r = cli('segredo', com('amuleto', 2, ['boca_costurada'], 'pescoco'), k, 'x'); diz('  a resposta: quem odeia o dono recusa', 'não abre a boca' in r, r)
    # Palavra de Peso
    i = com('amuleto', 3, ['palavra_de_peso'], 'pescoco'); estado.aplica(E, 'mestre', [['pessoa', k2, 'moedas', 'soma', 500]], texto='x'); p0 = prata(); teto = mercado.valor(E['itens']['itens'][i]); r0 = cli('fiado', i, k2, str(int(teto) + 1)); v = min(100, int(teto)); m0 = E['gente'][pid]['moedas']; r = cli('fiado', i, k2, str(v)); a = E['gente'][pid]['moedas'] - m0 == v and prata() == p0; r1 = cli('paga', i); b = not R._r(E, i).get('fiado') and E['gente'][pid]['moedas'] == m0
    dia(29); cli('fiado', i, k2, str(v)); dia(29); q(R.virada, E); it = E['itens']['itens'][i]; dia(1); j = com('amuleto', 3, ['palavra_de_peso'], 'pescoco'); r4 = cli('fiado', j, k2, '10'); diz('Palavra de Peso: até o preço da peça, sai da bolsa dele, paga-se; venceu, o amuleto é do credor; e quem quebrou não acha outro; nenhuma prata nasce', 'SAIU' in r0 and a and b and it['dono'] == k2 and 'não cumpriu' in r4 and prata() == p0, (r0, r, r1, a, b, it['dono'], r4, prata() - p0))
    # o mau nome dura 28 dias, e não a vida
    fal = f'faltou/{pid}'; E['mundo']['oculto'][fal] = R._dia(E); dia(27); q(R.virada, E); a = cli('fiado', j, k2, '10'); dia(1); b = R._faltou(E, pid); r = cli('fiado', j, k2, '10'); q(R.virada, E); diz('Palavra de Peso: quem não cumpriu fica 28 dias sem achar credor: aos 27 recusam, aos 28 aceitam, e a marca some', 'não cumpriu' in a and '1 dia' in a and b == 0 and 'adianta' in r and fal not in E['mundo']['oculto'], (a, b, r)); cli('paga', j)
    # a peça em penhor não passa adiante; e, por outro caminho fora da mão dele, o credor a acha
    dia(29); r = cli('fiado', j, k2, '10'); estado.aplica(E, 'mestre', [['item', j, 'uso', 'poe', None]], texto='x'); m0 = E['gente'][pid]['moedas']; r1 = q(mercado.vender_peca, E, pid, j); import unica_gente as UG; r2 = q(UG.nao_passa, E, pid, j, k2); est = (E['itens']['itens'][j]['dono'], E['gente'][pid]['moedas'])
    r3 = cli('paga', j); r4 = q(UG.nao_passa, E, pid, j, k2); diz('Palavra de Peso: em penhor não se vende nem se dá, e a recusa diz como pagar; paga, vende-se', 'adianta' in r and 'em penhor' in str(r1) and 'paga ' + j in str(r1) and 'em penhor' in str(r2) and est == (pid, m0) and 'paga' in r3 and not r4, (r, r1, r2, est, r3, r4))
    for nome_, faz_ in (('na prateleira da loja', lambda: [['item', j, 'dono', 'poe', None], ['item', j, 'onde', 'poe', lid]]), ('largada no chão', lambda: [['item', j, 'dono', 'poe', None], ['item', j, 'onde', 'poe', lid], ['item', j, 'solto', 'poe', True]]), ('na mão de outro', lambda: [['item', j, 'dono', 'poe', k]])):
        E['mundo']['oculto'].pop(fal, None); estado.aplica(E, 'mestre', [['item', j, 'dono', 'poe', pid], ['item', j, 'uso', 'poe', None]], texto='x'); veste_(pid, j, 'pescoco'); dia(29); r = cli('fiado', j, k2, '10'); p0 = prata(); estado.aplica(E, 'mestre', ([['item', j, 'uso', 'poe', None]]) + faz_(), texto='x'); dia(29); q(R.virada, E); it = E['itens']['itens'][j]
        diz(f'  o dia passou com ela {nome_}: é do credor', 'adianta' in r and it['dono'] == k2 and it.get('onde') is None and not it.get('solto') and not R._r(E, j).get('fiado') and prata() == p0 and not estado.valida(E), (r, it['dono'], it.get('onde'), estado.valida(E)[:2]))
    E['mundo']['oculto'].pop(fal, None)
    # a dose fora da luta
    i = com('arma', 3, ['dose_que_espera'], 'arma', familia='espada'); estado.aplica(E, 'mestre', [R._p(E, i, 'doses', {k: [R._dia(E), 7], k2: [R._dia(E) - 3, 9]})], texto='x'); pv = E['gente'][k]['pv']; m = R.mesa(E); r = cli('dose', k); r2 = cli('dose', k2); diz('Dose que Espera, no mundo: à palavra ela acorda; passadas 3 noites, não há mais', pv - E['gente'][k]['pv'] == 7 and 'SAIU' in r2 and any('Dorme veneno' in x for x in m), (r, r2, m))
    # Come o Nome, a fome e a ficha
    i = com('arma', 3, ['come_o_nome'], 'arma', familia='espada'); estado.aplica(E, 'mestre', [R._p(E, i, 'comeu', dict(hab='corte_brasa', de='Tião', grau=1, dia=1, mao=pid)), R._p(E, i, 'u_fome', R._dia(E))] , texto='x'); lv = E['gente'][pid]['marca']['caderno']; velha = min(lv, key=lambda k_: (lv[k_]['d'], k_)); nl = len(lv); F = q(estado.lutador, E, pid); a = 'corte_brasa' in (F.get('habilidades') or {}) and F.get('fxv', {}).get('comeu') and 'habilidades' in F['da_var'] or 'corte_brasa' in str(F.get('habilidades')); dia(28); vr = q(R.virada, E); b = not caderno.sabe(E['gente'][pid], velha) and sum(1 for v_ in E['gente'][pid]['marca']['caderno'].values() if v_) == nl - 1; dia(28); q(R.virada, E); b = b and sum(1 for v_ in E['gente'][pid]['marca']['caderno'].values() if v_) == nl - 2; diz('Come o Nome: na mão dele, luta-se com o que ela comeu; 28 dias de fome comem a página mais velha', a and b, (F.get('fxv'), b, vr))
    # Cai por Você, a vida da peça; feita para um
    i = com('escudo', 3, ['cai_por_voce'], 'escudo'); estado.aplica(E, 'mestre', [R._p(E, i, 'caiu', 2)], texto='x'); F1 = q(estado.lutador, E, pid); estado.aplica(E, 'mestre', [R._p(E, i, 'caiu', 3)], texto='x'); F2 = q(estado.lutador, E, pid); tem = lambda F: any(e.get('chave') == 'cai_por_voce' for e in (F['equip'].get('escudo') or {}).get('efeitos') or []); diz('Cai por Você: a conta da vida da peça chega à luta; na terceira, dorme', tem(F1) and F1.get('fxv', {}).get('caiu') == 2 and not tem(F2), (F1.get('fxv'), tem(F1), tem(F2)))
    x = R._fechou(E, pid, i, dict(id='o9997', tipo='forjar', oficio='forja', reforca=i, fim='acertou', materia={})); diz('  a matéria nova o acorda', not R._r(E, i).get('caiu') and tem(q(estado.lutador, E, pid)) and x, x)
    i = com('escudo', 3, ['compasso', 'cai_por_voce'], 'escudo'); v0 = mercado.valor(E['itens']['itens'][i]); estado.aplica(E, 'mestre', [R._p(E, i, 'um', k)], texto='x'); F = q(estado.lutador, E, pid); pr = G.passa('peca.preco', 100.0, E, lid, E['itens']['itens'][i]); ks = [e.get('chave') for e in F['equip']['escudo'].get('efeitos') or []]; r = cli('acorda', i); diz('Feita para Um: na mão de outro o último efeito dorme, e vale metade; vivo o dono, ninguém a acorda', ks == ['compasso'] and pr <= 50.0 and 'vive' in r, (ks, pr, r))
    # o que a peça mostra
    a = q(R.VERBOS['ver'], E, [i]); j = com('arma', 3, ['golpe_guardado'], dono=k2, familia='espada'); b = q(R.VERBOS['ver'], E, [j]); estado.aplica(E, 'mestre', caderno.aprende(E, pid, 'hab/efeito-golpe_guardado', 'x'), texto='x'); c = q(R.VERBOS['ver'], E, [j]); diz('RE5 a peça: a dele se lê, com a resposta em "?"; a do outro é um sinal até haver a página', 'Compasso' in a and 'O que a cala: ?' in a and 'Golpe Guardado' not in b and ': ?' in b and 'Golpe Guardado' in c, (a, b, c))
    # Enxerto
    I = lambda x: E['itens']['itens'][x]
    a = com('arma', 2, ['le_na_ferida'], familia='espada'); b = com('arma', 3, ['golpe_guardado'], familia='espada'); e0 = R._enxerto_erro(E, pid, I(a), I(b)); ef, t = R._enxerta_ef(E, pid, I(a), I(b)); estado.aplica(E, 'variedade', ef, texto='x'); ks = [e['chave'] for e in I(b)['efeitos']]
    c = com('arma', 2, ['arpeu'], familia='espada'); e1 = R._enxerto_erro(E, pid, I(c), I(b)); n = TO.efeitos_max(1); cheia = com('arma', 1, ['le_na_ferida', 'arpeu'][:n], familia='espada'); g = com('arma', 1, ['arpeu'], familia='espada'); I(cheia)['efeitos_livres'] = max(0, n - len(I(cheia)['efeitos'])); e2 = R._enxerto_erro(E, pid, I(g), I(cheia))
    diz('Enxerto: passa um efeito, a doadora some, uma vez na vida de cada peça, e nunca passa do teto', e0 is None and a not in E['itens']['itens'] and set(ks) == {'golpe_guardado', 'le_na_ferida'} and 'já levou' in str(e1) and 'não tem lugar' in str(e2) and not estado.valida(E), (e0, ks, e1, e2, t, estado.valida(E)[:2]))
    # Enxerto e Palavra de Peso: o penhor não se funde, e a peça que sumiu não apaga a dívida
    r_ = {}
    for vez in ('doadora', 'receptora'): a = com('arma', 2, ['le_na_ferida'], familia='espada'); b = com('arma', 3, ['golpe_guardado'], familia='espada'); estado.aplica(E, 'mestre', [R._p(E, a if vez == 'doadora' else b, 'fiado', dict(quem=pid, credor=k, valor=5, ate=R._dia(E) + 3))], texto='x'); r_[vez] = R._enxerto_erro(E, pid, I(a), I(b)); estado.aplica(E, 'mestre', [R._p(E, a if vez == 'doadora' else b, 'fiado', None)], texto='x')
    diz('Enxerto: peça em penhor não dá nem recebe', all('penhor' in str(x) for x in r_.values()), r_)
    # (a peça some por outro caminho: fundida, roída, partida)
    E['mundo']['oculto'].pop(f'faltou/{pid}', None); i = com('amuleto', 3, ['palavra_de_peso'], 'pescoco'); estado.aplica(E, 'mestre', [['pessoa', k, 'moedas', 'soma', 50]], texto='x'); r = cli('fiado', i, k, '5'); op = gente.opiniao(E, k, pid)[0]; estado.aplica(E, 'mestre', [['item', i, 'some']], texto='x'); p0 = prata(); n0 = set(E['mundo'].get('noticias') or {}); a = any('palavra dada' in x for x in R.mesa(E)); D_ = R._dia(E); dia(29); q(R.virada, E); fal = E['mundo']['oculto'].get(f'faltou/{pid}'); dep = gente.opiniao(E, k, pid)[0]
    diz('Palavra de Peso: a peça sumiu, e a dívida é cobrada assim mesmo (a falta, a opinião, a notícia)', 'adianta' in r and a and fal is not None and dep < op and any('não pagou' in json.dumps(x, ensure_ascii=False) for y, x in (E['mundo'].get('noticias') or {}).items() if y not in n0) and not R._r(E, i).get('fiado') and prata() == p0 and not estado.valida(E), (r, a, fal, op, dep, estado.valida(E)[:2])); E['mundo']['oculto'].pop(f'faltou/{pid}', None)
    import essencias as ES
    ess = R.MV.essencia_do_efeito('le_na_ferida'); era = ES.da_peca; a = com('arma', 2, ['le_na_ferida'], familia='espada'); b = com('arma', 3, ['golpe_guardado'], familia='espada'); ES.da_peca = lambda it_: [(ES.oposta(ess), 1)] if ess and it_.get('id') == b else []
    try: ef, t = R._enxerta_ef(E, pid, I(a), I(b))
    finally: ES.da_peca = era
    diz('  a resposta: naturezas opostas, e as duas se perdem', [x[2] for x in ef] == ['some', 'some'], (ess, t))
    # Mão Errada e Teima da Pedra, com uma tabela de matéria de mentira
    TM = types.ModuleType('tabelas_materiais'); TM.MATERIAL = {'ferro-da-prova': dict(nome='ferro da prova', base='metal', cat=1, sinal='uma pedra que pesa demais', onde=('*',))}; era = sys.modules.get('tabelas_materiais'); sys.modules['tabelas_materiais'] = TM; usa = coleta_fx.usa
    try:
        ermo = next(l for l, x in E['lugares'].items() if not x.get('pop') and x.get('tipo') != 'sala'); p = E['gente'][pid]; f = dict(id='ix', efeitos=[dict(chave='mao_errada')], dur=[9, 9], tipo='ferramenta'); coleta_fx.usa = lambda *a_: f; era_v = E['lugares'][ermo].get('veios'); E['lugares'][ermo]['veios'] = {'ferro-da-prova': 3}; n = 0; D = R._dia(E)
        for _ in range(60):
            dia(1); ef = R._rendeu(E, p, ermo, 'erva:0', 2, pid)
            if ef: n += 1; o = E['mundo']['oculto'].setdefault('peca/ix', {}); o['u_errada'] = R._dia(E)
        E['relogio']['dia'] = D; E['mundo']['oculto'].pop('peca/ix', None); diz('Mão Errada: vem matéria de nome, e no máximo quatro por mês', 1 <= n <= 9, n)
        f['efeitos'] = [dict(chave='golpe_certo'), dict(chave='mao_errada')]; diz('  a resposta: o Golpe Certo a cala', not any(R._rendeu(E, p, ermo, 'erva:0', 2, pid) for _ in range(30)))
        i = poe('ferramenta', 3, dono=pid, forma='picareta') if 'picareta' in str(TO.FERRAMENTA_COLETA) else None
        if i:
            I(i)['efeitos'] = [dict(chave='insistencia'), dict(chave='olho_do_veio')]; coleta_fx.usa = lambda *a_: I(i); d0 = I(i)['dur'][0]; p = E['gente'][pid]; p.setdefault('marca', {})['caca'] = dict(ermo=ermo, quer='coleta', alvo='metal:0'); p['marca']['coleta_fx'] = dict(dia=R._dia(E), insiste=3); a = q(R._coleta_depois, E, pid, ermo); b = q(R._coleta_depois, E, pid, ermo); c = q(R._coleta_depois, E, pid, ermo); E['gente'][pid]['marca'].pop('caca', None)
            diz('Teima da Pedra: o sinal, depois a pedra fala, uma vez por lugar, e a ferramenta perde 5', any(': ?' in x for x in a) and any('ferro da prova' in x for x in b) and not c and d0 - I(i)['dur'][0] == 5, (a, b, c))
        if era_v is None: E['lugares'][ermo].pop('veios')
        else: E['lugares'][ermo]['veios'] = era_v
    finally:
        coleta_fx.usa = usa
        if era is None: sys.modules.pop('tabelas_materiais')
        else: sys.modules['tabelas_materiais'] = era
    # Nada se Perde
    P_ = E['gente'][pid]
    for _ in range(10): R._limalha(E, pid, lid, 'metal:1')
    P_ = E['gente'][pid]; n = len((P_.get('marca') or {}).get('raspas') or []); c0 = (P_.get('carga') or {}).get('metal:1', 0); r = cli('raspas', pid); P_ = E['gente'][pid]; diz('Nada se Perde: da quinta obra em diante a limalha se junta, e 5 raspas viram 1 matéria do nome delas', n >= 5 and P_['carga'].get('metal:1', 0) == c0 + 1 and len(P_['marca'].get('raspas') or []) == n - 5, (n, r))
    # a mão emprestada
    ob = dict(id='o9999', quem=pid, tipo='forjar', oficio='forja', blocos=0, materia={'metal:1': 2}); mt = poe('ferramenta', 3, dono=k, forma='martelo'); I(mt)['efeitos'] = [dict(chave='poupa_ferro')]; E['itens'].setdefault('obras', {})['o9999'] = ob; E['mundo']['oculto']['emprestada/o9999'] = dict(de=k, iid=mt, ef='poupa_ferro'); fx_ = oficio.efeitos_em_uso(E, pid, 'forja'); E['itens']['obras'].pop('o9999'); E['mundo']['oculto'].pop('emprestada/o9999'); fx2 = oficio.efeitos_em_uso(E, pid, 'forja'); diz('Mão Emprestada: na obra dele vale o efeito da ferramenta do outro, e só nela', fx_.get('poupa_ferro') and not fx2.get('poupa_ferro'), (fx_, fx2)); E['itens']['itens'].pop(mt)
    mt = poe('ferramenta', 3, dono=pid, forma='martelo'); I(mt)['efeitos'] = [dict(chave='poupa_ferro')]; E['itens'].setdefault('obras', {})['o9998'] = dict(ob, id='o9998', quem=k); E['mundo']['oculto'][f'mao_deve/{k}'] = dict(a=pid, ate=R._dia(E) + 5); a = oficio.efeitos_em_uso(E, k, 'forja').get('poupa_ferro'); E['mundo']['oculto'][f'mao_deve/{k}']['ate'] = R._dia(E) - 1; b = oficio.efeitos_em_uso(E, k, 'forja').get('poupa_ferro'); E['itens']['obras'].pop('o9998'); E['mundo']['oculto'].pop(f'mao_deve/{k}'); diz('  e o outro lado: na obra dele vale o da ferramenta de quem lhe deve, até o prazo', a and not b, (a, b)); E['itens']['itens'].pop(mt)
    # o nome que corre, a lanterna, o confessor
    o = E['mundo']['oculto']; o[f'nome/{lid}/{pid}'] = R._dia(E) + 3; a, b = R._fala_conta(E, pid, k, 0, 'duro'), R._fala_conta(E, pid, k, 0, 'manso'); o[f'lanterna/{pid}'] = dict(onde=lid, ate=R._dia(E) + 2); c = R._passiva(E, E['gente'][pid], 'rastro', None); dia(5); d = R._fala_conta(E, pid, k, 0, 'duro'), R._passiva(E, E['gente'][pid], 'rastro', None); q(R.virada, E); diz('O Nome que Corre pesa na fala, a Lanterna no rastro; e os dois acabam no prazo', a[0][0] == 2 and b[0][0] == -2 and c == V.LANTERNA_RASTRO and d == ([], 0) and f'nome/{lid}/{pid}' not in E['mundo']['oculto'], (a, b, c, d))
    # quem sabe uma página
    s = [(x, R.sabe_comb(E, x)) for x in E['gente'] if R.sabe_comb(E, x)]; diz('RE6 o ferreiro, o capitão e o caçador de nível 20 sabem uma página cada', s and all(k_ in V.COMB for _, k_ in s), len(s))
    # a gente do mundo usa, um ano; a virada em conta
    fer = [x for x, y in E['gente'].items() if y.get('papel') == 'ferreiro' and y['estado'] == 'vivo'][:2]; mer = [x for x, y in E['gente'].items() if y.get('papel') == 'mercador' and y['estado'] == 'vivo'][:1]
    for x in fer: i = poe('ferramenta', 3, dono=x, forma='martelo'); E['itens']['itens'][i]['efeitos'] = [dict(chave='enxerto')]; a = com('arma', 1, ['le_na_ferida'], dono=x, familia='espada'); E['itens']['itens'][a]['dur'][0] = 1; com('arma', 3, [], dono=x, familia='espada')
    pobre = next(x for x, y in E['gente'].items() if y['estado'] == 'vivo' and y['lugar'] == E['gente'][mer[0]]['lugar'] and x not in mer and not y.get('jogador') and y.get('papel') != 'criança'); E['gente'][pobre]['moedas'] = 5; E['gente'][mer[0]]['moedas'] = 600; pal = com('amuleto', 2, ['palavra_de_peso'], 'pescoco', dono=pobre); p0 = prata(); t = time.time(); N = 120
    for _ in range(N): dia(1); q(R.virada, E)
    t = (time.time() - t) / N; enx = sum(1 for x in E['mundo']['oculto'].values() if isinstance(x, dict) and x.get('enxerto')); diz('RE6 o ferreiro do mundo enxerta, o pobre leva fiado, e nenhuma prata nasce em 120 dias', enx >= 1 and R._r(E, pal).get('u_palavra') is not None and prata() == p0, (enx, R._r(E, pal), prata() - p0)); diz('RE6 a virada em até 0,01 s', t <= 0.02, t); print(f'       a virada (com a das marcas): {1000 * t:.1f} ms')
    # uma luta do mundo, do começo ao fecho
    E, pid = mundo(); lid = E['gente'][pid]['lugar']; i = com('amuleto', 5, ['sombra_de_pe'], 'pescoco'); j = com('arma', 3, ['golpe_guardado', 'dose_que_espera'], 'arma', familia='espada'); com('escudo', 3, ['compasso'], 'escudo'); P_ = E['gente'][pid]; P_['pv'] = estado.pv_max(P_); arq = os.path.join(_TMP.name, 'c.json'); sai = os.path.join(_TMP.name, 'l.json'); json.dump(dict(A=[dict(id=pid)], B=[dict(bicho='lobo'), dict(bicho='lobo', nome='o outro lobo')]), open(arq, 'w')); E['turno'].setdefault('lutas', []); r = q(ato.luta_nova, E, arq, sai); os.path.exists(sai) or sys.exit(str(r)); S = json.load(open(sai)); L.semente(5); f = next(f for f in S['L'] if f.get('id') == pid); f['pv'] = f['pvmax'] = 900
    [x.pop('controla', None) for x in S['L']]; q(L.corre, S); S.setdefault('fxv', {})['barulho'] = 1; f = next(f for f in S['L'] if f.get('id') == pid); f['controla'] = True; r = q(ato.luta_fecha, E, S, sai); mc = E['gente'][pid].get('marca') or {}; pg = [x for x in mc.get('caderno') or {} if x.startswith('hab/efeito-')]; F = q(estado.lutador, E, pid); gasta = any(e.get('chave') == 'sombra_de_pe' for e in (F['equip'].get('amuleto') or {}).get('efeitos') or []); ruim = estado.valida(E)
    diz('RE5 a luta do mundo volta ao estado: a página do que ele viu, a sombra gasta por hoje, o save inteiro', 'SAIU' not in str(r)[:5] and pg and (not gasta or not (f['fxv'].get('n') or {}).get('sombra_de_pe')) and not ruim, (str(r)[-300:], pg, gasta, (f['fxv'] or {}).get('n'), ruim[:2]))
    # palavra torta
    r_ = random.Random(3); W = [pid, k, i, j, 'nada', '', '7', '-3', 'segredo', 'pedra', 'o0001', 'poupa_ferro']; mal = []
    for v in R.VERBOS:
        for _ in range(8):
            a = [v] + [r_.choice(W) for _ in range(r_.randint(0, 4))]
            try: s = cli(*a)
            except Exception as x: mal.append((a, repr(x))); continue
            if not s: mal.append((a, s))
    diz('RE5 comando torto recusa com uma frase, e o save fica inteiro', not mal and not estado.valida(E), (mal[:3], estado.valida(E)[:2]))


def cheio(E, n):
    """enche o mundo de peças comuns nas mãos da gente, até n: a virada mede-se em mundo cheio, não em mundo novo"""
    import copy; its = E['itens']['itens']; de = sorted(i for i, it in its.items() if it.get('tipo') in ('arma', 'armadura', 'escudo') and it['cat'] <= 1 and not it.get('efeitos')); gs = sorted(p for p, x in E['gente'].items() if x['estado'] == 'vivo' and not x.get('jogador')); j = 0
    while len(its) < n: E['itens']['seq'] += 1; i = f"i{E['itens']['seq']:04d}"; its[i] = dict(copy.deepcopy(its[de[j % len(de)]]), dono=gs[j % len(gs)], uso=None, onde=None, id=i); j += 1


def chegam():
    """noventa dias de mundo com a etapa (e com a das peças, como no save: a bigorna do mundo faz a obra pela Lei do Valor): as peças novas chegam uma por vez, pela fila, à mão de quem o desenho nomeia e à bigorna do mundo; a gente as usa; nenhuma prata nasce; sem o marco, nada"""
    import estado, etapa_variedade, itens
    NOVA = (*V.NOVOS, *V.FERRAMENTA_NOVOS); novas = lambda it: [e['chave'] for e in it.get('efeitos') or () if isinstance(e, dict) and e.get('chave') in NOVA]; ruim = []; usos = set(); tot = []; piores = []
    for s in (1, 2, 3):
        custo = []; E, pid = mundo(False, s); E['mundo']['oculto'][__import__('tabelas_pecas').MARCO] = 1; cheio(E, 1300); q(etapa_variedade.entra, E, frentes=('reacoes',)); seq = E['itens']['seq']; prata = lambda: sum(p.get('moedas') or 0 for p in E['gente'].values()) + sum((l.get('estoque') or {}).get('prata', 0) for l in E['lugares'].values()); p0 = prata()
        meu = json.dumps([E['gente'][pid].get('moedas'), sorted(R.MV._dele(E)), [E['itens']['itens'][i] for i in sorted(R.MV._dele(E))]], sort_keys=True, default=str); antes = E['mundo']['oculto'].get('chegou/pecas'); dias = []
        metal = lambda: sum(v for l in E['lugares'].values() for k, v in (l.get('estoque') or {}).items() if k.startswith('metal:')); m0 = metal(); __import__('oficio')._MEMO.clear()      # como na abertura de um comando: nenhuma conta do ofício feita
        for _ in range(90):
            E['relogio']['dia'] += 1; c0 = time.process_time(); q(R.virada, E); custo.append(1000 * (time.process_time() - c0)); x = E['mundo']['oculto'].get('chegou/pecas')
            if x != antes: dias.append(x['dia']); antes = x
            usos |= {u for v in E['mundo']['oculto'].values() if isinstance(v, dict) for u in ('u_palavra', 'u_enxerto', 'fome') if v.get(u) is not None} | {'mao' for k in E['mundo']['oculto'] if k.startswith('mao_deve/')}
        piores.append(custo)
        nasc = [it for i, it in E['itens']['itens'].items() if int(i[1:]) > seq]; forj = [it for it in nasc if it.get('feito_por')]; tem = {k for it in E['itens']['itens'].values() for k in novas(it)}
        if not set(V.PLANTA) <= tem: ruim.append((s, 'faltou plantar', sorted(set(V.PLANTA) - tem)))
        if len(forj) < 4 or any(it['cat'] < 1 for it in forj) or not any(novas(it) for it in forj): ruim.append((s, 'a bigorna do mundo', [(it['nome'], it['cat'], novas(it)) for it in forj]))
        if min((b - a for a, b in zip(dias, dias[1:])), default=0) < V.CHEGA_DIAS: ruim.append((s, 'depressa demais', dias))
        if prata() != p0 or metal() >= m0: ruim.append((s, 'prata ou metal do nada', prata() - p0, metal() - m0))
        if meu != json.dumps([E['gente'][pid].get('moedas'), sorted(R.MV._dele(E)), [E['itens']['itens'][i] for i in sorted(R.MV._dele(E))]], sort_keys=True, default=str): ruim.append((s, 'mexeu no que é do jogador'))
        if x := estado.valida(E): ruim.append((s, x[:2]))
        tot.append(f'{len(nasc)} peças, {sum(bool(novas(it)) for it in forj)} de {len(forj)} da bigorna com efeito novo')
    # sem o marco, noventa dias iguais, byte a byte
    E, pid = mundo(False, 1); x = json.dumps(E, sort_keys=True, default=str); [q(R.virada, E) for _ in range(90)]
    diz('RE6 noventa dias: peças novas aos poucos, na mão de quem as quer e saídas da bigorna do mundo; nenhuma prata nasce', not ruim and x == json.dumps(E, sort_keys=True, default=str), ruim or 'sem o marco, mudou'); print('       ' + ' · '.join(tot))
    pico = max(max(v) for v in piores); c = sorted(x for v in piores for x in sorted(v)[:-1])      # nada se prepara antes: a primeira obra de ferreiro de cada comando faz a conta do ofício, uma vez só, e é o pico
    diz(f'RE6 a virada, num mundo de 1.300 peças, em {len(c) + len(piores)} dias seguidos desde o primeiro: até 10 ms de processador por dia, e até 60 no da primeira obra do comando (folga: o dobro, com a máquina dividida)', c[-1] <= 20 and c[len(c) // 2] <= 2 and pico <= 120, (pico, c[-6:])); print(f'       o dia da primeira obra {pico:.0f} ms; o pior dos outros {c[-1]:.1f} ms; o do meio {c[len(c) // 2]:.2f} ms')
    diz('RE6 e a gente do mundo usa o que recebeu (a palavra, a mão emprestada)', {'u_palavra', 'mao'} <= usos, usos)


@contextlib.contextmanager
def _grava_ligeiro():
    """o save de teste sem o recuo das linhas (era metade do tempo da varredura): o que se escreve e se relê é o mesmo"""
    era = json.dump; json.dump = lambda o, f, indent=None, **k: f.write(json.dumps(o, **k))
    try: yield
    finally: json.dump = era


@_grava_ligeiro()
def varre(n=int(os.environ.get('N_VARRE', 70)), s=int(os.environ.get('S_VARRE', 1))):
    """COMO O JOGADOR USA: comandos de verdade (`reacoes.main`, que carrega e grava) num mundo em pasta temporária, sorteados, sozinho e acompanhado, em qualquer lugar, com as peças da área na mão, e o tempo passando além do maior prazo.
    Nenhuma exceção, nenhum campo recusado, `estado.valida` vazio, a prata do mundo constante"""
    import estado, itens, gente, etapa_variedade, traceback, collections, oficio, mercado, tabelas_marcas_var as TM_
    MV = R.MV; r = random.Random(s); era = os.environ.get('MOTOR10_MUNDO'); D_ = os.path.join(_TMP.name, f'varre{s}'); os.makedirs(D_, exist_ok=True); E, pid = mundo(False, 1); os.environ['MOTOR10_MUNDO'] = D_; q(etapa_variedade.entra, E, frentes=('reacoes',)); mal = []; C = collections.Counter(); NAO = collections.defaultdict(collections.Counter)
    CAT = dict(fraco=2, normal=2, forte=3); PEDE = dict(terra='punhado_de_casa', segredo='boca_costurada', trinca='boca_costurada', fiado='palavra_de_peso', paga='palavra_de_peso'); SIG = dict(ver='i', terra='i', segredo='ip', trinca='i', fiado='ipn', paga='i', dose='p', raspas='p', enxerta='ii', acorda='i', pergunta='p', junta='i', lembra='is', nome='it', raspa='i', decreta='i', presenca='i', quebrou='p', poupa='ip', abre='it', reparte='i', escuta='it', segura='ip', aponta='i', enterra='im', devolve='i', mao='ope', marcas='')
    def m_(*ef): ef = [x for x in ef if x]; ef and estado.aplica(E, 'mestre', ef, texto='a varredura arruma a mesa')
    def poe(t, c, ks=(), **k): estado.aplica(E, 'gera', [['item', 'nasce', itens.item(t, c, dono=k.pop('dono', pid), efeitos=[dict(chave=x) for x in ks], **k)]], texto='x'); i = f"i{E['itens']['seq']:04d}"; meus.append(i); return i
    meus = []; F_ = dict(familia='espada'); K_ = dict(arma=F_, armadura=dict(material='malha'))
    def sacola():
        for t in ('arma', 'armadura', 'escudo', 'amuleto'): ks = r.sample([k for k in V.NOVOS if t in V.NOVOS[k]['pecas']], 1); poe(t, max(CAT.get(V.NOVOS[k]['forca'], 5) for k in ks), ks, **K_.get(t, {}))
        for k in ('palavra_de_peso', 'punhado_de_casa', 'boca_costurada'): poe('amuleto', 3, [k])
        poe('arma', 3, ['dose_que_espera'], **F_); poe('arma', 2, ['le_na_ferida'], **F_); poe('arma', 3, [], **F_)
        for sg in TM_.SINGULARES: i = poe('arma', 4, ['gume'], **F_); m_(MV._p(E, i, 'sing', sg), MV._p(E, i, 'visto', True), MV._p(E, i, 'nome', dict(n=f'Nome {i}', dia=1, quem=pid)) if r.random() < .8 else None)
        i = poe('arma', 5, ['gume'], **F_); m_(MV._p(E, i, 'dec', r.choice(list(TM_.DECRETOS)))); any(MV._r(E, j).get('mitica') for j in meus) or m_(MV._p(E, poe('arma', 6, ['gume'], **F_), 'mitica', dict(presenca=['porta', 'de_pe'], modo='inteira')))
        i = poe('ferramenta', 4, [], forma='martelo'); E['itens']['itens'][i]['efeitos'] = [dict(chave='enxerto'), dict(chave='mao_emprestada')]
    sacola(); P = E['gente'][pid]; P['maestria'] = dict(P.get('maestria') or {}, forja=8); m_(['pessoa', pid, 'moedas', 'soma', 500]); estado.grava(E); onde = sorted({g['lugar'] for g in E['gente'].values() if g['estado'] == 'vivo' and g.get('lugar') in E['lugares']}); dias = 0
    def serve(v):
        I = E['itens']['itens']; oc = lambda i: MV._r(E, i); f = {'decreta': lambda i: oc(i).get('dec'), 'presenca': lambda i: I[i]['cat'] == 6, 'devolve': lambda i: oc(i).get('pede'), 'lembra': lambda i: oc(i).get('lembra_novo'), 'nome': lambda i: I[i]['cat'] == 4, 'raspa': lambda i: I[i]['cat'] == 4, 'escuta': lambda i: oc(i).get('sing') == 'testemunha', 'acorda': lambda i: oc(i).get('um'), 'enxerta': lambda i: I[i]['tipo'] == 'arma' and I[i]['cat'] <= 3}.get(v, lambda i: any(e.get('chave') == PEDE.get(v) for e in I[i].get('efeitos') or ()) or oc(i).get('sing') == dict(segura='pesa', enterra='guarda_luto').get(v, v))
        al = [i for i in meus if i in I and I[i].get('dono') == pid]; bons = [i for i in al if f(i)]; return r.choice(bons if bons and r.random() < .9 else al or ['i0001'])
    for k in range(n):
        E = estado.carrega(); P = E['gente'][pid]; v = r.choice(list(R.VERBOS) + list(MV.VERBOS)); viz = [x for x, g in E['gente'].items() if x != pid and g['estado'] == 'vivo' and not g.get('presa')]
        if r.random() < .15: m_(['pessoa', pid, 'lugar', 'poe', r.choice(onde)])
        lid = P['lugar']; x, y = r.sample(viz, 2); m_(['pessoa', x, 'lugar', 'poe', lid]); r.random() < .6 and m_(*gente.lembra(E, x, pid, f'a varredura {k}', r.choice((3, 5, -4)))); i = serve(v); it = E['itens']['itens'].get(i) or {}; dia = E['relogio']['dia']      # a companhia, bem ou mal com ele
        if it.get('tipo') == 'amuleto' and r.random() < .9: m_(*[['item', j, 'uso', 'poe', None] for j, z in E['itens']['itens'].items() if z.get('dono') == pid and z.get('uso') == 'pescoco'], ['item', i, 'uso', 'poe', 'pescoco'])
        if v == 'dose': j = serve('ver'); a_ = next(a for a in meus if any(e.get('chave') == 'dose_que_espera' for e in (E['itens']['itens'].get(a) or {}).get('efeitos') or ())) if any(any(e.get('chave') == 'dose_que_espera' for e in (E['itens']['itens'].get(a) or {}).get('efeitos') or ()) for a in meus) else None; a_ and m_(*[['item', b, 'uso', 'poe', None] for b, z in E['itens']['itens'].items() if z.get('dono') == pid and z.get('uso') == 'arma'], ['item', a_, 'uso', 'poe', 'arma'], MV._p(E, a_, 'doses', {x: [dia, r.randint(3, 60)]}))
        if v in ('devolve', 'aponta', 'escuta') and it: m_(MV._p(E, i, 'pede', dict(quem=x, dia=dia, ate=dia + 7)) if v == 'devolve' else None, MV._p(E, i, 'provou', dict(id=x, nome=E['gente'][x]['nome'], dia=dia)) if v != 'devolve' else None)
        if v == 'presenca' and it.get('cat') == 6: m_(MV._p(E, i, 'mitica', dict(presenca=[r.choice(list(TM_.PRESENCAS))], modo='inteira')))
        if v == 'nome' and it.get('cat') == 4 and r.random() < .8: m_(MV._p(E, i, 'nome', None))
        if v == 'trinca' and it: m_(MV._p(E, i, 'segredo', dict(de=x, dia=dia, t='o que ele calava')))
        if v == 'paga' and it and not MV._r(E, i).get('fiado'): m_(MV._p(E, i, 'fiado', dict(quem=pid, credor=x, valor=9, ate=dia + 28)))
        if v == 'junta' and it: it.update(sinete=pid, sob_medida=dict(id=x)); m_(*R._comb_pagina(E, pid, 'feita_para_um'))
        if v == 'quebrou': m_(['mundo', 'oculto', 'presenca/selo', 'poe', dict(iid=next(j for j in meus if (E['itens']['itens'].get(j) or {}).get('cat') == 6), jurados=[x, pid], quem=pid, desde=dia, lugar=lid, ate=dia + 28)])
        if r.random() < .5: x in (P.get('lacos') or {}) or m_(['pessoa', pid, f'lacos.{x}', 'poe', 'amigo'])
        if v == 'lembra' and it: m_(MV._p(E, i, 'lembra', dict(k='a_queda', dia=dia)), MV._p(E, i, 'lembra_novo', dict(k='a_vergonha', dia=dia)))
        if v == 'acorda' and it: m_(MV._p(E, i, 'um', y), ['pessoa', y, 'estado', 'poe', 'morto'] if r.random() < .5 else None)
        if v == 'enterra': m_(['pessoa', y, 'lugar', 'poe', lid], ['pessoa', y, 'estado', 'poe', 'morto'])
        if v == 'raspas': m_(['pessoa', pid, 'marca.raspas', 'poe', ['metal:1'] * V.RASPAS]); x = pid
        if v in ('enxerta', 'mao', 'acorda', 'raspa') : E['lugares'][lid]['oficina'] = 2
        oid = None
        if v == 'mao': oid = 'o9001'; E['itens'].setdefault('obras', {})[oid] = dict(id=oid, quem=pid, oficio='forja', tipo='forjar', cat=2, blocos=0, pede=4, lugar=lid, dia=dia); j = poe('ferramenta', 2, [], forma='martelo', dono=x); E['itens']['itens'][j]['efeitos'] = [dict(chave='prumo')]; meus.pop()
        a = [v] + [str(dict(i=i if c_ == 0 else serve(v), p=x, m=y, o=oid, e='prumo', n=r.randint(1, 60), s=r.choice(('sim', 'nao')), t=f'A Fria {k}')[c]) for c_, c in enumerate(SIG[v])] if r.random() < .9 else [v] + [str(r.choice((i, x, 'nada', 7, '-3', 'segredo'))) for _ in range(r.randint(0, 3))]
        if v == 'presenca' and a[1:] == [i]: ks = R.MV.presencas_da(E, it) if it else (); a += [r.choice(list(TM_.CEU))] if 'ceu' in ks else (m_(['pessoa', y, 'lugar', 'poe', lid]), [x, y])[1] if 'selo' in ks else []
        oid and estado.valida(E) and mal.append((k, 'a prova pôs torto', estado.valida(E)[:2])); estado.grava(E); p0 = mercado.prata_do_mundo(E)
        try: t = str(q(R.main, a))
        except Exception: mal.append((k, a, traceback.format_exc()[-400:])); continue
        C[v + (' não' if t.startswith('SAIU') else '')] += 1; t.startswith('SAIU') and NAO[v].update([t[5:90]]); E = estado.carrega(); w = estado.valida(E); p1 = mercado.prata_do_mundo(E)
        if w or p1 != p0 or v != 'marcas' and ('None' in t or "{'" in t) or 'fora da' in t and 'tabela' in t or not t.strip(): mal.append((k, a, w[:2], p1 - p0, t[:200]))
        if oid: E['itens'].get('obras', {}).pop(oid, None); m_(['mundo', 'oculto', f'emprestada/{oid}', 'poe', None])
        if r.random() < .3:
            try:
                for _ in range(r.choice((1, 2, 7, 31))): E['relogio']['dia'] += 1; dias += 1; q(R.virada, E)
                R.mesa(E); R.so_mestre(E)
            except Exception: mal.append((k, 'a virada', traceback.format_exc()[-400:])); break
            if (w := estado.valida(E)) or mercado.prata_do_mundo(E) != p1: mal.append((k, 'a virada', w[:2], mercado.prata_do_mundo(E) - p1))
        if r.random() < .04: sacola()
        estado.grava(E)
    os.environ['MOTOR10_MUNDO'] = era; diz(f'RE10 como o jogador usa: {n} comandos de verdade em {dias} dias, sozinho e acompanhado; nenhuma exceção, nenhum campo recusado, o save inteiro e a prata constante', not mal and sum(c for k, c in C.items() if ' não' not in k) >= n * .4, mal[:4] or dict(C)); print('       ' + ', '.join(f'{k} {c}' for k, c in sorted(C.items())))
    if os.environ.get('N_VARRE'): print('       feito nunca: ' + str({v: NAO[v].most_common(3) for v in NAO if not C[v]})); [print('  ', x) for x in mal[:8]]


def main(a):
    if a[:1] == ['mede']: so = [x for x in a[1:] if not x.isdigit()]; sys.exit(1 if mede(next((int(x) for x in a[1:] if x.isdigit()), 1200), so) else 0)
    t = time.time(); faltam = [k for k, x in V.NOVOS.items() if any(c not in x for c in ('nome', 'ess', 'forca', 'pecas', 'faz', 'defeito', 'resposta', 'robo', 'quer', 'cena', 'n')) or k not in V.PAGINA] + [k for k, x in V.COMB.items() if any(c not in x for c in ('nome', 'pais', 'quando', 'faz', 'troco', 'resp', 'sinal')) or k not in V.VISTO_COMB]; diz('os dicts estão inteiros: 24 efeitos e 16 combinações, cada um com defeito e resposta', not faltam and len(V.COMB) == 16, faltam)
    for f in (um_por_um, combinacoes, igual, tela, abertura, olhar, noMundo, chegam, varre, criticas):
        if a and f.__name__ not in a: continue
        t1 = time.time(); f(); print(f'       ({f.__name__}: {time.time() - t1:.1f} s)', flush=True)
    print(f'{sum(RES.values())} de {len(RES)} passam ({time.time() - t:.0f} s)'); sys.exit(0 if all(RES.values()) else 1)


if __name__ == '__main__': main(sys.argv[1:])
