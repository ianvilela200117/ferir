#!/usr/bin/env python3
"""turno.py — MOTOR 10: O TURNO EM DOIS COMANDOS. `abre` gera a página do Mestre a partir do estado; `fecha` recusa fechar se algo ficou solto.

  python3 turno.py abre                         só lê. Gera e mostra a MESA.md CURTA (até 8 KB): a ficha, a prata do turno, as perguntas, os prazos e só o que mudou desde o turno anterior.
  python3 turno.py abre parte NOME              uma parte da MESA inteira (mercado, oficina, caça, magia, quadro, notícias, mestre...)
  python3 turno.py abre inteira                 a MESA inteira (também fica em MESA_INTEIRA.md) · `abre tudo`: a inteira com todas as explicações de novo
  python3 turno.py responde "1a.2b"             confere os códigos do jogador contra as perguntas abertas e diz o que cada um quer dizer
                                                (cada pergunta guarda o número com que foi aberta até o turno fechar; a já respondida recusa segunda resposta;
                                                 vale como o jogador escreve: "1c.2 a", "1c, 2a", "1c 2a")
  python3 turno.py pergunta "texto" "a=..." "b=..." ["c=..."]     abre uma pergunta para o fim do turno, e diz o número que ela terá na lista do RETOMAR (o do código)
  python3 turno.py livre N "o que o jogador disse"               a resposta LIVRE: o jogador respondeu a pergunta N com outra coisa que não uma das letras; fica escrita como ele disse
  python3 turno.py corrige N "texto" "a=..." "b=..." ["c=..."]   o Mestre conserta a pergunta N, ABERTA e ainda sem resposta (um número errado, um fato que o personagem não sabe):
                                                o número fica, o texto e as opções trocam; a redação de antes vai às notas do Mestre; o RETOMAR e a MESA saem de novo com a pergunta certa
  python3 turno.py nota "o que só o Mestre sabe"                  uma nota oculta (vai para o RETOMAR, na parte do Mestre)
  python3 turno.py fecha "o que houve" [parado] [git]             fecha o turno. `parado`: o turno foi só conversa, o relógio não andou. `git`: guarda no git e envia.

`fecha` RECUSA se: há luta aberta · há menos de 2 perguntas abertas
· um prazo do personagem vence em até 3 dias sem ter virado pergunta (`combinados.py ver`)
· o relógio não andou (e não foi dito `parado`) · o estado quebrou um invariante (moeda negativa, peça com dono que não existe, peça de quem morreu, saída torta...)
· um módulo do mundo recusa (recusa_fecha: a maldição do personagem no passo 4 sem pergunta aberta sobre ela, etapa da magia).
O RETOMAR NUNCA CORTA CALADO: o que se repete todo dia (comer, dormir, a cama, esperar) vira uma linha por dia; se os fatos ainda passam do teto, a primeira linha
diz quantos ficaram de fora e como lê-los (`estado.py eventos N`).
Se o personagem MORREU, a MESA e o RETOMAR abrem com isso, sem a lista de atos; o turno fecha (o herdeiro é da etapa 6: até lá, as perguntas do turno são do Mestre).
No meio do turno usa-se: ato.py (o que a pessoa faz), teste.py (o dado), ato.py luta (a luta), mercado.py, oficio.py, caca.py.
"""
import json, os, re, subprocess, sys
import tabelas_mundo as M
import estado, corpo, pessoas, teste


def _eventos_desde(n):
    return estado.le_eventos(n)      # (o conserto 3) a última linha cortada não derruba o turno


def _mil(n): return f'{int(n):,}'.replace(',', '.')          # 18.279


def _carga_diz(p):
    return ', '.join(f'{q:g} de {b}' for b, q in estado.bens_ditos(p.get('carga')))      # (variedade) bens_ditos · a matéria e as poções com a categoria por extenso


def _voce(E):
    import ato
    pid = estado.eu(E); p = E['gente'][pid]; f = estado.fora(E, pid)
    if p['estado'] != 'vivo':
        return [f"**{p['nome']} MORREU** ({estado.morte_diz(E, p).replace('morreu no', 'no').replace('já morreu', 'antes deste turno')}). Quem morreu não age: nenhum ato em nome de {p['nome']} vale.",
                _do_morto(E, pid) + (f" O herdeiro é {E['gente'][p['herdeiro']]['nome']}: `cria.py herda` passa o jogo a ele." if E['gente'].get(p.get('herdeiro') or '', {}).get('estado') == 'vivo'
                                     else ' Sem herdeiro vivo: o jogo recomeça com um estranho no mesmo mundo (`cria.py reabre` abre as perguntas da criação; depois, `cria.py nasce`).' if (E.get('mundo') or {}).get('meta') else ' O herdeiro e o recomeço são decisão do jogador (etapa 6 do projeto).')]
    L = [f"**{p['nome']}**, nível {p['nivel']} · PV {p['pv']}/{estado.pv_max(p)} · {p['moedas']} de prata · " + (f"FORA, {estado.em(E, f)} (saiu {estado.de(E, p['lugar'])})" if f else estado.em(E, p['lugar'])), f"Corpo: {corpo.diz(p)}"]
    for fe in p['feridas']: L.append(f"Ferida{' GRAVE' if fe['grave'] else ''}: {fe['parte']}{' · ' + corpo.ferida_faz(fe) if corpo.ferida_faz(fe) else ''} (Dia {fe['dia']}; {estado.num(fe['repouso'])} de {corpo.dias_ferida(p, fe, vista=True)} dias de repouso)")      # (o conserto F) sem o fardo do Osso Duro escondido
    if p['feridas']: L[-1] += f" · conta o dia sem luta, sem ermo nem estrada, e com menos de {corpo.M.PESADOS_SEM_REPOUSO} blocos pesados"      # (a equipe, o jogador de ofício) 27 dias de bigorna, e a ferida em "1,5 de 7", sem a mesa dizer por quê
    L.append('```'); L.append(pessoas.linha(pessoas.ficha(estado.lutador(E, pid, visivel=True)))); L.append('```')       # a ficha que vai à mesa: só o dom que a pessoa já viu
    pecas = ato.diz_pecas(E, pid)
    uso = [x for x in pecas if 'EM USO' in x]; resto = [x for x in pecas if 'EM USO' not in x]; cabe = max(0, PECAS_MESA - len(uso))      # (o conserto 1) A PEÇA EM USO NUNCA SE CORTA: todas saem; o corte, se houver, é só do que está na guarda
    L.append('Peças (`ato.py vestir ITEM` · `ato.py tirar ITEM`): ' + ' · '.join(uso + resto[:cabe]) + (f' · e mais {len(resto) - cabe} na guarda (`ato.py pecas`)' if len(resto) > cabe else ''))
    if _carga_diz(p): L.append('Carga: ' + _carga_diz(p) + (' (`ato.py comer carga` come da sua comida)' if (p.get('carga') or {}).get('comida', 0) >= 1 and p['corpo']['fome'] > 0 else ''))
    conta = lambda a, b: estado.tantos(b, 'dia de negócio', 'dias de negócio') if a == 'comércio' else estado.tantos(b, 'bloco')        # o comércio conta dias de negócio; o resto, blocos
    tr = [f"{a}: {conta(a, b)}" + (f" ({pessoas.T.MAESTRIAS[p.get('maestria', {}).get(a, 0)]})") for a, b in p.get('treino', {}).items()]
    if tr: L.append('Treino: ' + ' · '.join(tr))
    return L


def _do_morto(E, pid):
    """o que ficou de quem morreu, com as palavras certas: as peças, soltas junto do corpo; a carga e a prata, com o povo do lugar (num lugar com povo: entram no estoque e
    no caixa dele) ou no chão, junto do corpo (no ermo). O que era de um morto não muda de mão sozinho."""
    p = E['gente'][pid]; m = p.get('morte') or {}; lid = m.get('onde') if m.get('onde') in E['lugares'] else None
    if not lid: return f"O que {p['nome']} tinha caiu onde a morte veio."
    l = E['lugares'][lid]; pecas = [f"{it['nome']} ({i})" for i, it in E['itens']['itens'].items() if it.get('corpo') == pid and it.get('solto') and it.get('onde') == lid]
    carga = ', '.join(f'{q:g} de {b}' for b, q in estado.bens_ditos(m.get('carga')))      # (variedade)
    if 'prata' in m: partes = ([f'a carga ({carga})'] if carga else []) + ([f"a prata ({_mil(m['prata'])})"] if m.get('prata') else [])
    else: partes = ['a carga', 'a prata']                    # o save de antes desta regra não guardou quanto ele deixou
    L = [f"Com o corpo, {estado.em(E, lid)}, ficaram soltas: " + (', '.join(pecas) if pecas else 'nenhuma peça') + '.']
    um = len(partes) == 1; o_que = ' e '.join(partes)
    if not partes: L.append(f"{p['nome']} não tinha carga nem prata.")
    elif l.get('pop'): L.append(f"{o_que[0].upper() + o_que[1:]} {'ficou' if um else 'ficaram'} com o povo do lugar: {'entrou' if um else 'entraram'} no estoque e no caixa {estado.de(E, lid)}.")
    else: L.append(f"{o_que[0].upper() + o_que[1:]} {'ficou' if um else 'ficaram'} no chão, junto do corpo.")
    L.append('O que era de um morto não muda de mão sozinho: quem fica com o quê é decisão de cena, e o Mestre registra por evento (`itens.py dono ITEM PESSOA`, `estado.py mestre`).')
    return ' '.join(L)


def _aqui(E):
    import ato
    pid = estado.eu(E); p = E['gente'][pid]; l = E['lugares'][p['lugar']]; of = p.get('grau_oficio', 'diarista'); f = estado.fora(E, pid)
    if f and estado.viajante(E, pid): return [f"**{p['nome']} está {estado.em(E, f)}, na viagem.** Enquanto a viagem estiver aberta, os atos da vila não valem (comer da carga vale: `ato.py comer carga`). O que há à frente está em \"A viagem\" (`viagem.py ver`)."]
    if f and estado.quem_desce(E, pid): return [f"**{p['nome']} está {estado.em(E, f)}, na descida.** Enquanto a descida estiver aberta, os atos da vila não valem (comer da carga vale: `ato.py comer carga`). O que há à frente está em \"A masmorra\"."]
    if f: return [f"**{p['nome']} está fora, {estado.em(E, f)}.** Enquanto a saída estiver aberta, os atos da vila não valem (comer da carga vale: `ato.py comer carga`). O que há à frente está em \"A caça e a coleta\"."]
    L = [f"**{l['nome']}** · comida no lugar: {_mil(l['estoque'].get('comida', 0))} · {'há cama' if l.get('cama') else 'não há cama: dorme-se no chão'}"] + __import__('frentes').aqui(E, p['lugar'])
    import gente                                            # (a etapa do Dia 310) quem está aqui, com a classe e a magia que se veem: gente.apresenta
    X = __import__('explica'); sabe = X.sabe(E, pid, 'atos'); QUEM = 999 if X.TUDO else QUEM_AQUI      # (as pequenas coisas) o truque de cada um e os limiares da maestria, uma vez só
    outros = [gente.apresenta(E, k, not sabe) for k, q in E['gente'].items() if k != pid and q['lugar'] == p['lugar'] and q['estado'] == 'vivo' and not estado.fora(E, k)]
    if outros: L.append('Quem está aqui: ' + ', '.join(outros[:QUEM]) + (f' e mais {len(outros) - QUEM}' if len(outros) > QUEM else ''))
    L += _perto(E, pid)
    feito = ato.jornada(E, pid); cama = ato.cama_diz(E, pid)
    dorme = (f"cama por {M.CAMA_PRECO} de prata, {'e a sua está ' + cama if cama else f'que vale {M.CAMA_VALE} blocos (um dia) a contar de quando se paga'}; cada bloco tira {-M.SONO_CAMA} de sono e de cansaço (no chão, {-M.SONO_CHAO})"
             if l.get('cama') else f"no chão, sem pagar; cada bloco tira {-M.SONO_CHAO} de sono e de cansaço")
    L += ['', '**O que dá para fazer, e o que custa** (1 bloco = 4 horas):',
          f"- comer: {M.REFEICAO_PRECO} de prata, fome −{-M.REFEICAO} (`ato.py comer`; da sua carga, sem pagar: `ato.py comer carga`)",
          f"- dormir: {dorme} e devolve PV (`ato.py dormir N`)",
          f"- trabalhar ({of}): {M.SALARIO[of]} de prata por bloco, esforço {M.ESFORCO_OFICIO[of]}; a jornada são {M.JORNADA} blocos pagos por dia (hoje: {feito} de {M.JORNADA}) (`ato.py trabalhar N`)",
          *([] if sabe else [f"- treinar com uma arma: esforço pesado; a maestria sobe aos {', '.join(_mil(v) for v in M.MAESTRIA_BLOCOS.values())} blocos (`ato.py treinar N ARMA`)"]),
          ("- treinar uma arma (pesado: `ato.py treinar N ARMA`) · " if sabe else '- ') + "descansar, esperar (`ato.py descansar N`, `ato.py esperar N`) · lutar (`ato.py luta nova CENARIO ARQ`) · testar (`teste.py`)"]
    L = __import__('porta').aqui(E, L)                      # (a equipe, porta) onde ele come e dorme sem pagar, a linha diz isso
    return L


PECAS_MESA = 10         # quantas peças a MESA diz; as EM USO saem todas, mesmo passando disto
OCULTAS = 4             # quantas das rolagens ocultas do turno a MESA conta por inteiro (as últimas)
def _titulo(r):
    """o título da pergunta respondida: até o ponto de interrogação ou o primeiro parêntese; a da caixa, com quem pede"""
    t = r['texto']; i = min([t.find(x) for x in ('?', ' (') if x in t] or [len(t)]); return t[:i + 1] if t[i:i + 1] == '?' else t[:i]
QUEM_AQUI = 16          # quantos nomes o "Quem está aqui" diz (a vila de teste com a etapa 4b tem 16 pessoas além do personagem: o Quim tem de aparecer)


def _perto(E, pid):
    """a masmorra vizinha do lugar, com o que o povo diz dela (etapa 4b: masmorra.perto). Sem masmorra vizinha (ou sem o módulo), nada: a MESA de hoje sai igual"""
    try: import masmorra
    except ModuleNotFoundError as x:
        if x.name != 'masmorra': raise
        return []
    return list(getattr(masmorra, 'perto', lambda E, pid: [])(E, pid))


def _so_o_que_vale(E, L):
    """(a equipe, acertos) A MESA SÓ OFERECE O QUE NÃO VAI RECUSAR: tira das linhas do "Aqui" a refeição de quem não tem fome e a comida da carga de quem não a leva. Passa por cima da linha pronta, venha a frase de quem
    vier (a do preço, a de quem o hospeda sem cobrar, a de quem está fora)"""
    p = E['gente'][estado.eu(E)]; leva = (p.get('carga') or {}).get('comida', 0) >= 1; fome = p['corpo']['fome'] > 0; out = []
    for x in L:
        if not (fome and leva): x = x.replace(' (comer da carga vale: `ato.py comer carga`)', '')
        if x.startswith('- comer:') and not fome: x = re.sub(r' \(`ato\.py comer`.*\)$', ' (agora, sem fome)', x)
        elif x.startswith('- comer:') and not leva: x = re.sub(r'; da sua carga[^)]*`ato\.py comer carga`', '', x)
        out.append(x)
    return out


def _modulos(E, gancho):
    """as linhas que cada módulo do mundo põe na página (voce, mesa, so_mestre), no resumo do turno (retomar) ou na recusa de fechar (recusa_fecha)"""
    L = [list(getattr(mod, gancho)(E) or []) for mod in estado.modulos(gancho)]
    return [x for x in L if x]


def _corta(x, n): return x if len(x) <= n else x[:n - 1].rstrip() + '…'


def mesa(E):
    t = E['turno']; pid = estado.eu(E)
    if not pid: return _mesa_criacao(E)                     # o mundo novo antes do personagem (etapa final): a criação
    vivo = E['gente'][pid]['estado'] == 'vivo'
    L = [f"# MESA · turno {t['n']} · {estado.quando(E)}"]
    L[0] += __import__('ceu').no_alto(E)                    # (a equipe, céu) o céu do dia, a promessa dele e o que ele muda para o personagem
    if vivo and __import__('explica').sabe(E, pid, 'mestre'): L.append('(MESA curta; com as listas e as explicações inteiras: `turno.py abre tudo`)')
    if estado.luta_aberta(E): L += ['', f"**LUTA ABERTA.** {estado.luta_diz(E)[0].upper() + estado.luta_diz(E)[1:]}"]
    L += ['', '## Você'] + _voce(E)
    if vivo:
        for linhas in _modulos(E, 'voce'): L += linhas            # o que cada módulo põe no "Você" (o talento que apareceu, a Mana, os feitiços, a maldição até onde se sabe)
        L += ['', '## Aqui'] + _so_o_que_vale(E, _aqui(E))      # (a equipe, acertos) a refeição, só a quem tem fome; a comida da carga, só a quem a leva
        for linhas in _modulos(E, 'mesa'): L += [''] + linhas      # cada módulo do mundo põe na mesa a sua parte (o mercado, a oficina, a caça)
    L += ['', '## Perguntas abertas']
    L += lista_perguntas(t, E) or ['(nenhuma: o turno precisa abrir pelo menos duas antes de fechar)']
    if t['respondidas']: L += ['', '**Respondido neste turno (cumprir antes de fechar):** ' + ' · '.join(f"{_titulo(r)} → {r['cod']}) {_corta(str(r['opcao']), 70) if r.get('cria') else r['opcao']}" for r in t['respondidas'])]      # (o Dia 310: a MESA cresceu) da pergunta, o título: inteira, ela já foi lida e respondida
    L += ['', '## SÓ O MESTRE']
    oc = [r for r in t['dados'] if r['oculto']]             # (o Dia 310: a MESA cresceu) das ocultas do turno, as últimas por inteiro; as de antes, numa linha só: o que se rolou, a conta e se passou
    if len(oc) > OCULTAS + 1: L.append('- as ocultas de antes: ' + ' · '.join(f"#{r['n']} {r['o_que']}: {r['total']} contra {r['contra']}, {'PASSA' if r['passou'] else 'FALHA'}" for r in oc[:-OCULTAS])); oc = oc[-OCULTAS:]
    L += [f"- {teste.diz(E, r, mestre=True)}" for r in oc] + [f"- nota: {n}" for n in t['notas']]
    L += [f"- LUTA ABERTA: {l['arq']} (`ato.py luta roda {l['arq']} \"Nome: ordem\"`)" for l in t['lutas'] if not l['fim']]
    for linhas in _modulos(E, 'so_mestre'): L += [x if x.startswith('- ') else '- ' + x for x in linhas]       # o que cada módulo do mundo só mostra ao Mestre (a contagem do ermo, o que os mortos deixaram lá...): a função so_mestre(E) do módulo; vale também com o personagem morto
    aqui = estado.onde(E, pid) if vivo else ((E['gente'][pid].get('morte') or {}).get('onde') if (E['gente'][pid].get('morte') or {}).get('onde') in E['lugares'] else estado.onde(E, pid)); soltos = [f"{i} {it['nome']}" for i, it in E['itens']['itens'].items() if it.get('onde') == aqui and it.get('solto')]
    n_ = 2 if pid and __import__('explica').sabe(E, pid, 'mestre') else 8
    if soltos: L.append(f"- no chão {estado.em(E, aqui)} (soltas; quem fica com elas entra por evento): " + ' · '.join(soltos[:n_]) + (f' · e mais {len(soltos) - n_}' if len(soltos) > n_ else ''))
    P = estado.valida(E); L += [f"- ESTADO QUEBRADO: {x}" for x in P] or ['- o estado está inteiro.']
    return '\n'.join(L) + '\n'


def _mesa_criacao(E):
    """A MESA DA CRIAÇÃO: o mundo está pronto, o personagem não nasceu. O jogador responde as perguntas (o povo, o berço, a inclinação, a build) e diz o nome; `cria.py nasce`.
    (a revisão da etapa do Dia 310) ENXUTA, porque o Mestre a lê inteira a cada `abre` (eram 34 KB): a oferta curta (cria.mesa_criacao); as perguntas da criação numa linha cada (as
    opções são as letras da oferta, logo acima; a lista inteira, opção por opção, mora no RETOMAR.md); e, do SÓ O MESTRE, só o que serve à criação: o que os outros módulos guardam
    (as frentes, o dragão, as peças malditas) volta com a MESA do personagem nascido."""
    import cria
    t = E['turno']; L = cria.mesa_criacao(E)
    L += ['', '## Perguntas abertas'] + (cria.perguntas_linhas(E) or ['(nenhuma: `cria.py perguntas` abre as da criação)'])
    corta = lambda x, n: x if len(x) <= n else x[:n - 1].rstrip() + '…'      # a resposta que não é da criação entra cortada (o título da pergunta e o começo do que se respondeu): inteira, ela mora no caderno e sai no RETOMAR ao fechar
    if t['respondidas']: L += ['', '**Respondido neste turno:** ' + ' · '.join(f"{r['texto'].split('?')[0]}? → {r['cod']}) {r['opcao']}" if r.get('cria') else f"{corta(r['texto'].split(' (')[0], 48)} → {r['cod']}) {corta(str(r['opcao']), 40)}" for r in t['respondidas'])]
    L += ['', cria.para_nascer(E), '', '## SÓ O MESTRE']
    L += ['- ' + x for x in cria.so_mestre(E)] + ['- o resto do SÓ O MESTRE (as frentes, o dragão, as peças malditas, os feitos) volta com a MESA de quem nascer; até lá: `frentes.py mestre`, `dragoes.py covil`.']      # só os comandos que respondem sem personagem vivo (o `dons.py mestre` pede um)
    W = E.get('mundo') or {}
    if W.get('cronica'): L += ['- a crônica tem ' + str(len(W['cronica'])) + ' linhas (`historia` no mundo.json).']      # as três últimas linhas dela saíram daqui: não servem à escolha do personagem, e a MESA da criação é lida inteira a cada `abre`
    P = estado.valida(E); L += [f"- ESTADO QUEBRADO: {x}" for x in P] or ['- o estado está inteiro.']
    return '\n'.join(L) + '\n'


# ---------- (o conserto 4) A MESA CURTA: a ficha, as perguntas e SÓ O QUE MUDOU desde o turno anterior, em até 8 KB ----------
MESA_TETO = 8000        # bytes: o teto da MESA.md que o Mestre lê a cada `abre`
GASTO_NOME = dict(comer='comida', dormir='cama', trabalhar='trabalho', compra='compras', venda='vendas', servico='serviços (a oficina e outros)', mestre='a mão do Mestre', gera='o nascimento', missao='missões', forjar='a forja',
                  viagem='a estrada', treinar='treino', cura='cura', fala='fala', contrato='gente a soldo', leilao='leilão', despojo='despojo', cacar='caça', coletar='coleta', alquimia='a botica', encantar='o encanto')


def prata_do_turno(E, evs):
    """A PRATA FECHA: de onde a prata do personagem saiu e entrou neste turno, somada por tipo de ato (a cama e a comida à frente), do começo ao fim. Uma linha, ou None"""
    pid = estado.eu(E); p = E['gente'].get(pid) if pid else None
    if not p: return None
    tot = {}; vezes = {}; posta = False
    for e in evs:
        for f in e.get('efeitos') or []:
            if not (isinstance(f, list) and len(f) == 5 and f[0] == 'pessoa' and f[1] == pid and f[2] == 'moedas'): continue
            if f[3] == 'soma' and isinstance(f[4], (int, float)): tot[e['tipo']] = tot.get(e['tipo'], 0) + f[4]; vezes[e['tipo']] = vezes.get(e['tipo'], 0) + 1
            else: posta = True
    if not tot and not posta: return f"**A prata do turno:** {p['moedas']} de prata, sem gasto nem ganho."
    ordem = [k for k in ('dormir', 'comer') if k in tot] + sorted((k for k in tot if k not in ('dormir', 'comer')), key=lambda k: tot[k])
    partes = [f"{GASTO_NOME.get(k, k)} {tot[k]:+g}".replace('-', '−') + (f" ({vezes[k]} vezes)" if vezes[k] > 1 else '') for k in ordem]
    fim = p['moedas']; ini = fim - sum(tot.values())
    return (f"**A prata do turno:** " + (f"começou com {ini:g}" if not posta else 'houve prata posta à mão (a conta não fecha sozinha)') + ' · ' + ' · '.join(partes) + f" · acabou com {fim:g}"
            + ('' if posta else f" (saldo do turno: {fim - ini:+g})".replace('-', '−')))


def _chave_bloco(b):
    """o nome de um bloco da MESA inteira: o começo da primeira linha, sem números (o que muda de turno para turno não muda o nome)"""
    l = b.strip().splitlines()[0] if b.strip() else ''; l = re.sub(r'[`*#]', '', l).strip(); l = re.split(r'[(:]', l)[0]; return re.sub(r'\d+', '', l).strip()[:48]


def _blocos(txt):
    """a MESA inteira em blocos {nome: [linhas]}, na ordem; o título (# MESA) fica de fora"""
    out = {}
    for b in txt.split('\n\n'):
        if not b.strip() or b.startswith('# MESA'): continue
        k = _chave_bloco(b); out.setdefault(k, []).extend(b.strip().splitlines())
    return out


def _mudou(novo, velho, teto_linha=420):
    """as linhas de um bloco que mudaram: de cada linha, só os pedaços (entre " · ") que o bloco de antes não tinha"""
    tinha = {x.strip() for l in velho for x in l.split(' · ')}; out = []
    for l in novo:
        if l in velho or l.strip() in ('```',): continue
        ps = l.split(' · '); novos = [x for x in ps if x.strip() not in tinha]
        if not novos: continue
        txt = ' · '.join(novos) if len(novos) == len(ps) or ps[0] in novos else _corta(ps[0].split(': ')[0], 60) + ': … ' + ' · '.join(novos)
        out.append(_corta(txt, teto_linha))
    return out


def _ficha_curta(E):
    """(o conserto 4) A FICHA CURTA: quem é, o corpo, as feridas, a ficha de luta, TODAS as peças em uso (nunca se cortam) e a carga"""
    import ato
    V = _voce(E); pid = estado.eu(E); p = E['gente'][pid]
    if p['estado'] != 'vivo': return V
    L = [x for x in V if not x.startswith(('Peças (', 'Carga:', 'Treino:'))]
    pecas = ato.diz_pecas(E, pid); uso = [' · '.join(x.split(' · ')[:2]) for x in pecas if 'EM USO' in x]; resto = len([x for x in pecas if 'EM USO' not in x and x != '(nenhuma peça)'])
    L.append('Em uso: ' + (' | '.join(uso) if uso else 'nada') + (f" · e {resto} na guarda ou na carga (`ato.py pecas`)" if resto else ''))
    if _carga_diz(p): L.append('Carga: ' + _carga_diz(p))
    return L


def mesa_curta(E, inteira, base):
    """(o conserto 4) a MESA que o Mestre lê a cada `abre`, em até MESA_TETO bytes: a ficha curta, a prata, as perguntas, os prazos, e de cada parte da MESA inteira SÓ O QUE MUDOU
    desde o turno anterior (`base`: a MESA inteira de quando o turno anterior fechou). O que não mudou fica numa linha com os nomes das partes: `turno.py abre parte NOME` mostra
    uma, `turno.py abre inteira` mostra tudo. Nunca se cortam: a ficha, as peças em uso, as perguntas, os prazos, as rolagens ocultas e as notas do Mestre."""
    import combinados
    t = E['turno']; pid = estado.eu(E); vivo = E['gente'][pid]['estado'] == 'vivo'; topo = inteira.splitlines()[0]
    L = [topo, '(MESA curta: a ficha, as perguntas e só o que mudou. Uma parte: `turno.py abre parte NOME` · tudo: `turno.py abre inteira`)']
    if estado.luta_aberta(E): L += ['', f"**LUTA ABERTA.** {estado.luta_diz(E)[0].upper() + estado.luta_diz(E)[1:]}"]
    L += ['', '## Você'] + _ficha_curta(E)
    dias = E['relogio']['dia'] - t['aberto']['dia']
    if vivo:
        pr = prata_do_turno(E, _eventos_desde(t.get('evento0', 0)) + E['_novos'])
        if pr: L.append(pr)
        L.append(f"Este turno já andou {estado.tantos(dias, 'dia')} de jogo" + (f": PARE. O teto é {DIAS_POR_MENSAGEM} dias por mensagem: feche o turno e pergunte ao jogador." if dias >= DIAS_POR_MENSAGEM else f" (o teto é {DIAS_POR_MENSAGEM} por mensagem)."))
    L += ['', '## Perguntas abertas'] + (lista_perguntas(t, E) or ['(nenhuma: o turno precisa abrir pelo menos duas antes de fechar)'])
    if t['respondidas']: L += ['', '**Respondido neste turno (cumprir antes de fechar):** ' + ' · '.join(f"{_titulo(r)} → {r['cod']}) {_corta(str(r['opcao']), 70)}" for r in t['respondidas'])]
    if vivo:
        pz = [x for x in combinados.linhas_prazos(E) if 'não é seu' not in x and not x.startswith('(')]; nv = len(combinados.vivos())
        if pz or nv: L += ['', '## Prazos e combinados'] + pz + ([f"- {estado.tantos(nv, 'combinado vivo', 'combinados vivos')} (a lista está no RETOMAR; `combinados.py ver`)"] if nv else [])
    # o SÓ O MESTRE que nunca se corta: as rolagens ocultas, as notas, a luta aberta, o estado quebrado
    B = _blocos(inteira); A = _blocos(base) if base else {}; so = B.pop('SÓ O MESTRE', []); so_a = A.pop('SÓ O MESTRE', [])
    for k in ('Você', 'Perguntas abertas', 'Respondido neste turno'): B.pop(k, None)
    fixo = [x for x in so[1:] if x.startswith(('- #', '- nota:', '- LUTA ABERTA', '- ESTADO QUEBRADO', '- as ocultas de antes'))] or []
    fim = ['', '## SÓ O MESTRE'] + fixo
    cabe = lambda: MESA_TETO - len('\n'.join(L + fim).encode('utf-8')) - 700          # o que sobra para o que mudou (700: a linha das partes sem mudança e a folga)
    # o que mudou, parte por parte
    mud = []; iguais = []; cortou = 0
    if not base: mud.append('(primeira MESA curta deste save: não há turno anterior para comparar. Leia a inteira uma vez: `turno.py abre inteira`.)')
    else:
        ja = ('**', 'Corpo:', 'Carga:', 'Peças (', 'Ferida', '  ', '```'); ficha_i = [x for x in _blocos(inteira).get('Você', []) if not x.startswith(ja) and ' · PV ' not in x[:80]]; ficha_a = _blocos(base).get('Você', [])      # o que a ficha curta já diz não se repete
        for nome, novo, velho in [('Você (o resto da ficha)', ficha_i, ficha_a)] + [(k, v, A.get(k, [])) for k, v in B.items()]:
            d = _mudou(novo[1:] if novo and _chave_bloco(novo[0]) == nome else novo, velho) if velho else [_corta(x, 300) for x in novo[:6]] + ([f'(parte nova, com {len(novo)} linhas)'] if len(novo) > 6 else [])
            if not d: iguais.append(nome); continue
            bloco = [f'**{nome}:**'] + [x if x.startswith('- ') else '- ' + x for x in d[:8]] + ([f'- (e mais {len(d) - 8} linhas mudadas: `turno.py abre parte {nome.split()[-1].lower()}`)'] if len(d) > 8 else [])
            if len('\n'.join(mud + bloco).encode('utf-8')) > cabe() * 0.78: cortou += 1; continue
            mud += bloco
        sm = _mudou(so[1:], so_a) if so_a else []
        sm = [x for x in sm if not any(x.lstrip('- ').startswith(f.lstrip('- ')[:30]) for f in fixo)]
    L += ['', '## O que mudou desde o turno anterior'] + (mud or ['(nada mudou nas partes da MESA)'])
    if cortou: L.append(f"(mais {estado.tantos(cortou, 'parte mudou', 'partes mudaram')} e não {'coube' if cortou == 1 else 'couberam'} aqui: `turno.py abre inteira`)")
    if base:
        for x in sm:
            x = x if x.startswith('- ') else '- ' + x
            if len('\n'.join(L + fim + [x]).encode('utf-8')) > MESA_TETO - 500: fim.append('- (o SÓ O MESTRE mudou em mais pontos: `turno.py abre parte mestre`)'); break
            fim.append(x)
    P = estado.valida(E); fim += [] if any(x.startswith('- ESTADO QUEBRADO') for x in fim) else ([f'- ESTADO QUEBRADO: {x}' for x in P] or ['- o estado está inteiro.'])
    if iguais: fim += ['', _corta('Sem mudança (`turno.py abre parte NOME`): ' + ' · '.join(iguais), 600)]
    return '\n'.join(L + fim) + '\n'


DIAS_POR_MENSAGEM = 3   # (o conserto 4) quantos dias de jogo cabem numa mensagem do Mestre sem parar para perguntar ao jogador


def _mesa_pasta(): return os.path.join(estado.pasta(), 'mesa')
def _le(arq): return open(arq, encoding='utf-8').read() if os.path.exists(arq) else ''
def _sem_topo(txt): return txt.split('\n', 1)[1] if '\n' in txt else ''


def abre(E, fechou=False):
    """gera a MESA. A inteira fica em MESA_INTEIRA.md; a MESA.md é a curta (até 8 KB). Na criação e com o personagem morto, a MESA é a inteira (já é curta).
    `fechou`: o turno acabou de fechar; a MESA inteira de agora vira a base da comparação do turno seguinte."""
    inteira = mesa(E); p = estado.pasta(); pid = estado.eu(E)
    if not pid or E['gente'][pid]['estado'] != 'vivo':
        for arq in ('MESA.md', 'MESA_INTEIRA.md'): open(os.path.join(p, arq), 'w', encoding='utf-8').write(inteira)
        return inteira
    os.makedirs(_mesa_pasta(), exist_ok=True); b = os.path.join(_mesa_pasta(), 'base.md'); a = os.path.join(_mesa_pasta(), 'base_antes.md')
    base = _le(b)
    if not fechou and base and _sem_topo(base) == _sem_topo(inteira) and os.path.exists(a): base = _le(a)      # nada mudou desde que o turno fechou (a sessão nova): mostra o que mudou no turno que fechou
    curta = mesa_curta(E, inteira, base)
    open(os.path.join(p, 'MESA_INTEIRA.md'), 'w', encoding='utf-8').write(inteira); open(os.path.join(p, 'MESA.md'), 'w', encoding='utf-8').write(curta)
    if fechou or not os.path.exists(b):
        if os.path.exists(b): os.replace(b, a)
        open(b, 'w', encoding='utf-8').write(inteira)
    return curta


def parte(E, palavra):
    """(o conserto 4) uma parte da MESA inteira, achada pelo nome: `turno.py abre parte mercado`"""
    inteira = mesa(E); w = palavra.lower().strip(); B = _blocos(inteira)
    if w in ('mestre', 'so o mestre', 'só o mestre'): w = 'só o mestre'
    achou = [(k, v) for k, v in B.items() if w in k.lower()] or [(k, v) for k, v in B.items() if any(w in x.lower() for x in v)]
    if not achou: return f'nenhuma parte da MESA tem "{palavra}". As partes: ' + ' · '.join(B)
    return '\n\n'.join('\n'.join(v) for k, v in achou)


def numera(t):
    """cada pergunta aberta GUARDA O NÚMERO com que foi aberta (o que o jogador leu no RETOMAR.md) até o turno fechar: responder uma não muda o número das outras.
    Pergunta de save antigo, sem número, ganha um aqui: o primeiro livre, na ordem em que estão. Devolve as perguntas abertas."""
    usados = {q['n'] for q in t['perguntas'] if isinstance(q.get('n'), int)} | {r['n'] for r in t.get('respondidas', []) if isinstance(r.get('n'), int)}
    for q in t['perguntas']:
        if not isinstance(q.get('n'), int):
            q['n'] = next(k for k in range(1, len(usados) + 2) if k not in usados); usados.add(q['n'])
    return t['perguntas']


def lista_perguntas(t, E=None):
    """as perguntas abertas, cada uma com o número dela. (o jogador de guerra) Com E, a do pedido da caixa diz a chance de agora: a linha da caixa dizia 72% e a pergunta, aberta de manhã, ainda dizia 64%"""
    return [f"{q['n']}. {q['texto']}  " + ' · '.join(f"**{k})** {v}" for k, v in (__import__('caixa').de_agora(E, q) if E and q.get('caixa') else q['opcoes']).items()) for q in numera(t)]


def pergunta(E, texto, opcoes):
    ops = dict(o.split('=', 1) for o in opcoes if '=' in o); t = E['turno']
    if len(ops) < 2 or any(len(k) != 1 or not k.isalpha() for k in ops): sys.exit('a pergunta pede pelo menos duas opções, cada uma com uma letra: "a=..." "b=..."')
    usados = {q['n'] for q in numera(t)} | {r['n'] for r in t.get('respondidas', []) if isinstance(r.get('n'), int)}
    n = next(k for k in range(1, len(usados) + 2) if k not in usados)      # (o conserto 1) UM NÚMERO SÓ: o primeiro livre (nem aberto, nem respondido neste turno). É o mesmo na MESA, no RETOMAR e no save, até a resposta
    t['perguntas'].append(dict(n=n, texto=texto, opcoes=ops))
    return f"pergunta {n} aberta: é com esse número que o jogador responde ({n}{next(iter(ops))}, {n}{list(ops)[1]}...)."


def responde(E, codigos):
    """'1a.2b': cada código tem de bater numa pergunta aberta (pelo NÚMERO com que ela foi aberta) e numa opção dela. A pergunta já respondida neste turno recusa segunda resposta.
    Nada é executado: o Mestre cumpre com os comandos."""
    t = E['turno']; pares = []; abertas = {q['n']: q for q in numera(t)}; feitas = {r['n']: r for r in t.get('respondidas', []) if isinstance(r.get('n'), int)}
    import re
    cods = re.findall(r'(\d+)\s*([^\W\d_]*)', codigos); resto = re.sub(r'\d+\s*[^\W\d_]*', '', codigos)       # "1c.2 a", "1c, 2a", "1c 2a": o jogador escreve assim (espaço entre o número e a letra; vírgula, ponto ou espaço entre os códigos)
    if not cods or re.sub(r'[\s.,;]', '', resto): sys.exit(f'não entendi "{codigos}": cada código é o número da pergunta e a letra da opção ("1a.2b", "1a, 2b" ou "1 a 2 b"). Nada foi marcado.')
    for num, letra in cods:
        c = num + letra; letra = letra.lower()
        if num and int(num) in feitas and int(num) not in abertas:
            sys.exit(f'a pergunta {int(num)} já foi respondida neste turno ("{feitas[int(num)]["texto"]}" → {feitas[int(num)]["cod"]}) {feitas[int(num)]["opcao"]}): não aceita segunda resposta. Nada foi marcado.')
        if not num or int(num) not in abertas:
            sys.exit(f'o código "{c}" não bate em nenhuma pergunta aberta (' + (f"as abertas: {', '.join(str(k) for k in sorted(abertas))}" if abertas else 'não há nenhuma') + '). Nada foi marcado.')
        q = abertas[int(num)]
        if not letra: sys.exit(f'falta a letra da opção no código "{c}" (a pergunta {int(num)} tem: {", ".join(q["opcoes"])}). Nada foi marcado.')
        if letra not in q['opcoes']: sys.exit(f'a pergunta {int(num)} não tem a opção "{letra}" (tem: {", ".join(q["opcoes"])}). Nada foi marcado.')
        pares.append((int(num), letra))
    if len({n for n, _ in pares}) != len(pares): sys.exit('a mesma pergunta foi respondida duas vezes. Nada foi marcado.')
    for n, letra in pares:
        q = abertas[n]; t['respondidas'].append(dict(n=n, texto=q['texto'], cod=letra, opcao=q['opcoes'][letra], **{c: q[c] for c in ('cria', 'caixa') if q.get(c)}))
    for r in t['respondidas'][-len(pares):]: r.update({'evolui': dict(abertas[r['n']]['evolui'])} if abertas[r['n']].get('evolui') else {})      # (a equipe, evolui) a pergunta da técnica leva à resposta a marca do que cumprir
    t['perguntas'] = [q for q in t['perguntas'] if q['n'] not in {n for n, _ in pares}]
    if any(abertas[n].get('cria') in ('berco', 'build') for n, _ in pares): import cria; cria.respondeu(E)      # (a etapa do Dia 310) dito o berço, a pergunta da build mostra as três dele; dita a build, a resposta guarda o nome dela
    import leva_magia; licoes = leva_magia.respondeu(E, pares, abertas)      # (a equipe, MAGIA) a letra da última lição já a aplica: não fica para o Mestre cumprir
    out = [f"{r['n']}{r['cod']}: {r['texto']} → {r['opcao']}" for r in t['respondidas'][-len(pares):]] + licoes
    out += __import__('evolui').manda(E)                    # (a equipe, evolui) a escolha da técnica se cumpre com um comando
    out += __import__('caixa').manda(E)                     # (o jogador de guerra) o pedido da caixa também
    return '\n'.join(out) + (f"\nFicam abertas: {', '.join(str(q['n']) for q in t['perguntas'])}." if t['perguntas'] else '')


def livre(E, n, texto):
    """o jogador respondeu a pergunta n com outra coisa que não uma das opções: a resposta fica escrita com as palavras dele (código "livre"), e a pergunta fecha"""
    t = E['turno']; abertas = {q['n']: q for q in numera(t)}
    if not texto.strip(): sys.exit('diga o que o jogador respondeu, entre aspas')
    if n not in abertas: sys.exit(f'não há a pergunta {n} aberta (' + (f"as abertas: {', '.join(str(k) for k in sorted(abertas))}" if abertas else 'não há nenhuma') + ')')
    q = abertas[n]; t['respondidas'].append(dict(n=n, texto=q['texto'], cod='livre', opcao=texto.strip(), **{c: q[c] for c in ('cria', 'caixa') if q.get(c)}))
    if q.get('evolui'): t['respondidas'][-1]['evolui'] = dict(q['evolui'])      # (a equipe, evolui) a resposta nas palavras dele também leva a marca
    t['perguntas'] = [x for x in t['perguntas'] if x['n'] != n]
    import leva_magia; licoes = leva_magia.respondeu(E, [(n, None)], abertas, texto)      # (a equipe, MAGIA) o nome do feitiço, em vez da letra
    licoes += __import__('evolui').manda(E) + __import__('caixa').manda(E)      # (a equipe, evolui; o jogador de guerra) a escolha da técnica e o pedido da caixa se cumprem com um comando
    return f"{n} (livre): {q['texto']} → {texto.strip()}" + ''.join('\n' + x for x in licoes) + (f"\nFicam abertas: {', '.join(str(x['n']) for x in t['perguntas'])}." if t['perguntas'] else '')


def corrige(E, n, texto, opcoes):
    """o Mestre conserta uma pergunta ABERTA antes da resposta do jogador (um número que estava errado, um fato que o personagem não tem como saber): o número fica,
    o texto e as opções trocam, e a redação de antes vai às notas do Mestre (o rastro do conserto sai no SÓ O MESTRE do próximo RETOMAR). A pergunta já respondida
    não se conserta: a resposta foi dada ao que estava escrito. A lista do RETOMAR.md (o que o jogador lê) sai de novo com a pergunta certa; a MESA, pelo `abre`."""
    t = E['turno']; abertas = {q['n']: q for q in numera(t)}
    if n not in abertas: sys.exit(f'não há a pergunta {n} aberta (' + (f"as abertas: {', '.join(str(k) for k in sorted(abertas))}" if abertas else 'não há nenhuma') + '): a já respondida não se conserta')
    ops = dict(o.split('=', 1) for o in opcoes if '=' in o)
    if not texto.strip(): sys.exit('diga o texto novo da pergunta, entre aspas')
    if len(ops) < 2 or any(len(k) != 1 or not k.isalpha() for k in ops): sys.exit('a pergunta pede pelo menos duas opções, cada uma com uma letra: "a=..." "b=..."')
    q = abertas[n]; antes = f"{q['texto']}  " + ' · '.join(f"{k}) {v}" for k, v in q['opcoes'].items())
    q['texto'] = texto.strip(); q['opcoes'] = {k.lower(): v.strip() for k, v in ops.items()}
    t['notas'].append(f"o Mestre consertou a pergunta {n} antes da resposta do jogador; a redação de antes: {antes}")
    return f"pergunta {n} consertada: {q['texto']}  " + ' · '.join(f"{k}) {v}" for k, v in q['opcoes'].items())


def retomar_perguntas(E):
    """troca, no RETOMAR.md, só a lista das PERGUNTAS ABERTAS (entre o título dela e o SÓ O MESTRE) pela de agora: o resto do arquivo, o que o `fecha` escreveu, fica"""
    arq = os.path.join(estado.pasta(), 'RETOMAR.md')
    if not os.path.exists(arq): return 'não há RETOMAR.md para refazer'
    txt = open(arq, encoding='utf-8').read(); i = txt.find('## PERGUNTAS ABERTAS'); j = txt.find('## SÓ O MESTRE', i + 1)
    if i < 0 or j < 0: return 'o RETOMAR.md não tem as seções PERGUNTAS ABERTAS e SÓ O MESTRE: nada foi trocado'
    open(arq, 'w', encoding='utf-8').write(txt[:i] + '\n'.join(['## PERGUNTAS ABERTAS'] + lista_perguntas(E['turno'], E)) + '\n\n' + txt[j:])
    return 'RETOMAR.md: a lista das perguntas abertas saiu de novo'


SEGREDO = {('pessoa', 'talento'), ('pessoa', 'dom'), ('pessoa', 'dom_raro'), ('item', 'maldita'), ('lugar', 'maldito'), ('lugar', 'covil'),      # o que o Mestre (ou o gerador) põe e a gente do mundo não sabe
           ('lugar', 'dragao'), ('lugar', 'armadilhas'), ('lugar', 'segredos'), ('lugar', 'guardado'), ('lugar', 'portas'), ('lugar', 'vagantes'), ('lugar', 'chefe')}      # etapa 4b: o dragão e o mapa da masmorra


def da_entrada(e):
    """(a revisão da etapa do Dia 310) O SEGREDO DA ENTRADA de uma etapa no save: o evento do gerador ou do Mestre da Noite da Maré (a gente que desceu à estrada, quem acordou com o
    quê: o mare.py os escreve com "a Noite da Maré: " na frente) e quem ganhou a mão de Treinado na coleta. Decide-se pelo TIPO e pelo TEXTO do evento: o que o jogador pediu e aconteceu
    às claras (o marco, a Noite da Maré, as boticas com a cura, a notícia) é evento "entrada" ou "noticia"; a feira rara que abre é do Mestre, mas não tem este texto: seguem nos fatos."""
    t = e.get('texto') or ''
    return e.get('tipo') in ('gera', 'mestre') and (t.startswith('a Noite da Maré: ') or ' tem mão de Treinado em coleta' in t)


def secreto(e):
    """o evento do Mestre ou do gerador que só o Mestre sabe (o talento e o dom de alguém, a peça ou o lugar maldito, o covil, a maldição que a pessoa ainda não sente):
    não vai aos fatos do turno, vai ao SÓ O MESTRE do RETOMAR"""
    if e.get('tipo') == 'entrada' and (e.get('texto') or '').startswith('(segredo do Mestre)'): return True      # (variedade)
    if e.get('tipo') not in ('gera', 'mestre'): return False
    if da_entrada(e) or '(segredo do Mestre' in (e.get('texto') or ''): return True      # (ou o que se diz segredo no próprio texto: o lobisomem que a frente dos sumiços põe no ermo, o fio de quem nasce)
    for x in e.get('efeitos') or []:
        if not isinstance(x, list) or len(x) < 4: continue
        if x[0] == 'lugar' and x[1] == 'nasce' and isinstance(x[3], dict) and x[3].get('tipo') in ('masmorra', 'sala'): return True      # a masmorra que nasce (etapa 4b): o mapa que ninguém viu
        if x[0] == 'maldicao' and x[2] == 'poe' and isinstance(x[3], dict) and (x[3].get('sabe') or 0) < 2: return True
        if x[0] in ('pessoa', 'item', 'lugar') and (x[0], str(x[2]).split('.')[0]) in SEGREDO: return True
    return False


def de_bastidor(e, eu=None):
    """(o jogador de guerra) a conta que o motor faz sozinho, e que ninguém viu: a da classe depois de cada luta, e o ferreiro do mundo que dá o efeito a uma peça da loja dele (muitas vezes noutra vila)."""
    t = e.get('texto') or ''
    return e['tipo'] == 'classe' and t in M.CONTA_DA_CLASSE or e['tipo'] == 'forjar' and ' escolhe o efeito de ' in t and ' (o jeito d' in t and not (eu and eu in (e.get('quem') or ()))      # (o da peça do personagem é fato dele)


def fatos(evs, teto=None, nasce=False, eu=None, lid=None):
    """as linhas dos fatos do turno, tiradas do registro de eventos, para o RETOMAR.md. NUNCA CORTA CALADO.
    O mundo andando sozinho (o dia que vira, o lugar que produz e consome, o ermo que se refaz) não é fato do turno, a não ser que alguém morra.
    Com `nasce` (o primeiro turno de um mundo), os eventos do gerador que abrem o registro (o mundo nascendo) também ficam de fora: não são coisa que alguém fez.
    O que se repete todo dia (comer, dormir, a cama, descansar, esperar) vira UMA linha por dia. O mesmo fato repetido SEGUIDO no mesmo dia vira uma linha, com a conta
    e as horas do primeiro ao último ("manhã a noite: ... (× 4)"). O que aconteceu depois de outro fato fica na linha e na hora dele: nada vai parar na hora do primeiro.
    O evento que foi gravado SEM TEXTO (e não é o mundo andando sozinho) entra assim mesmo, com o número e o tipo dele: nada do que alguém fez some calado.
    Se ainda assim passa do teto (tabelas_mundo.RETOMAR_FATOS), ficam as mais novas, e a primeira linha diz quantas ficaram de fora e como lê-las."""
    teto = teto or M.RETOMAR_FATOS; linhas = []; onde = {}; ultimo = None
    for e in evs:
        morte = any(isinstance(x, list) and len(x) == 5 and x[0] == 'pessoa' and x[2:] == ['estado', 'poe', 'morto'] for x in e.get('efeitos', []))
        if nasce and (e['tipo'] == 'gera' or (e['tipo'] in M.MUNDO_SOZINHO and not morte)): continue      # o mundo nascendo (e andando sozinho enquanto nasce) não é fato
        nasce = False
        if e['tipo'] in M.MUNDO_SOZINHO and not morte: continue
        if eu and e['tipo'] == 'forjar' and e.get('quem') and eu not in e['quem']: continue      # (a equipe, a estrada) o que o ferreiro de outra vila gravou na lança dele não é fato do turno de ninguém
        if eu and e['tipo'] == 'missao' and (e.get('texto') or '').endswith(('venceu no quadro, sem ninguém', 'sai do quadro')) and e.get('onde') != lid: continue      # (idem) nem o papel que caducou na parede de uma vila onde ele não está
        if e['tipo'] == 'viagem' and ' anda ' in (e.get('texto') or ''):      # (a equipe, a estrada) os blocos da mesma estrada são uma linha, a do último: cada um saía duas vezes, e uma viagem de quatro blocos enchia o RETOMAR
            if not e['texto'].endswith(' blocos)'): continue
            if linhas and linhas[-1] is ultimo and ultimo and ultimo.get('anda'): ultimo.update(dia=e['dia'], bloco=e['bloco'], ate=e['bloco'], texto=e['texto']); continue
            ultimo = dict(dia=e['dia'], bloco=e['bloco'], ate=e['bloco'], texto=e['texto'], vezes=1, anda=True); linhas.append(ultimo); continue
        if e['tipo'] == 'viagem' and ' chega ' in (e.get('texto') or ''):      # (quem chegou, andou tudo)
            quem = e['texto'].split(' chega ')[0] + ' anda '; linhas = [x for x in linhas if not (x.get('anda') and x['texto'].startswith(quem))]; ultimo = None
        if secreto(e): continue                                                                 # o segredo do Mestre não é fato que o jogador lê (vai ao SÓ O MESTRE)
        if de_bastidor(e, eu): continue
        mudo = not e.get('texto')
        if mudo: e = dict(e, texto=f"(evento #{e.get('id', '?')}, {e['tipo']}, sem texto: `python3 estado.py eventos` mostra o que ele mudou)")      # o evento gravado sem texto não some calado: entra com o número dele
        if e['tipo'] in M.ROTINA and not morte:
            chave = ('rotina', e['dia'])
            if chave not in onde: onde[chave] = dict(dia=e['dia'], rotina={}, mudos={}); linhas.append(onde[chave])
            if mudo and e.get('id') is not None: onde[chave]['mudos'].setdefault(e['tipo'], []).append(e['id']); continue      # os da rotina juntam-se por tipo, com os números (o Dia 310: a mesma frase saía uma vez por evento)
            onde[chave]['rotina'][e['texto']] = onde[chave]['rotina'].get(e['texto'], 0) + 1
        else:
            if not (ultimo and ultimo['dia'] == e['dia'] and ultimo['texto'] == e['texto']):      # só se junta ao fato IGUAL que veio logo antes (a rotina e o mundo andando sozinho não contam como "entre os dois")
                ultimo = dict(dia=e['dia'], bloco=e['bloco'], texto=e['texto'], vezes=0); linhas.append(ultimo)
            ultimo['vezes'] += 1; ultimo['ate'] = e['bloco']
    vezes = lambda k: f' (× {k})' if k > 1 else ''
    def diz(x):
        if 'rotina' in x: return f"- Dia {x['dia']}, a rotina: " + ' · '.join([txt + vezes(k) for txt, k in x['rotina'].items()] + [f"({'evento' if len(ids) == 1 else 'eventos'} {', '.join(f'#{i}' for i in ids)}, {tipo}, sem texto: `python3 estado.py eventos` mostra o que {'ele mudou' if len(ids) == 1 else 'mudaram'})" for tipo, ids in x['mudos'].items()])
        hora = M.BLOCOS[x['bloco']] + (f" a {M.BLOCOS[x['ate']]}" if x['ate'] != x['bloco'] else '')        # "manhã a noite": do primeiro ao último dos fatos juntados
        return f"- Dia {x['dia']}, {hora}: {x['texto']}{vezes(x['vezes'])}"
    if not linhas: return ['- (nenhum fato registrado neste turno)']
    if len(linhas) <= teto: return [diz(x) for x in linhas]
    fora = linhas[:len(linhas) - (teto - 1)]; ficam = linhas[len(fora):]; d0, d1 = fora[0]['dia'], fora[-1]['dia']
    aviso = (f"- (ficaram de fora {estado.tantos(len(fora), 'fato mais antigo', 'fatos mais antigos')}, " + (f'do Dia {d0}' if d0 == d1 else f'do Dia {d0} ao Dia {d1}')
             + f": o registro inteiro do turno sai com `python3 estado.py eventos {len(evs)}`)")
    return [aviso] + [diz(x) for x in ficam]


def fecha(E, resumo, parado=False, git=False):
    estado.guarda_dados(E)                                 # (o conserto 2) o livro dos dados recebe o que faltar antes de o caderno do turno se limpar
    t = E['turno']; R = []; __import__('caixa').quita(E)    # (a junção) o pedido já resolvido não fica entre as perguntas abertas
    respondido = list(t['respondidas'])                     # o que o jogador respondeu neste turno (a linha "Respondido" do RETOMAR)
    sem_vivo = not any(isinstance(q, dict) and q.get('jogador') and q.get('estado') == 'vivo' for q in E['gente'].values())
    if sem_vivo and any(q.get('cria') for q in t['perguntas'] + t['respondidas']):      # (a revisão da etapa do Dia 310) OS CÓDIGOS NUM TURNO, O NOME NO OUTRO: enquanto ninguém nasceu, as
        import cria; cria.volta_ao_caderno(E)                                         # respostas da criação não somem com o turno: as perguntas voltam às abertas, na frente, de 1 a 5, guardando a letra dada
    if sem_vivo: t['perguntas'] = [q for q in t['perguntas'] if not q.get('licao')]      # (a última lição é de quem nasceu: se ele morreu, a pergunta morre com ele)
    __import__('evolui').no_fecho(E)                        # (a equipe, evolui) a técnica que chegou ao Adepto por outro caminho (a árvore, a classe, o Mestre) abre a pergunta dela; a que já não vale sai
    if estado.luta_aberta(E): R.append(estado.luta_diz(E))
    __import__('porta').em_dia(E)                           # (a equipe, porta) o pedido da caixa que já se resolveu sai das perguntas, e o negociado diz a paga de hoje
    if len(t['perguntas']) < 2: R.append(('não há pergunta aberta' if not t['perguntas'] else 'há uma pergunta aberta só') + ': o turno fecha com pelo menos duas (`turno.py pergunta`)')
    if estado.agora(E) == (t['aberto']['dia'] - 1) * M.BLOCOS_DIA + t['aberto']['bloco'] and not parado: R.append('o relógio não andou neste turno. Todo ato custa tempo; se foi só conversa, feche com `parado`')
    R += [f'o estado quebrou: {x}' for x in estado.valida(E)]
    import combinados
    if not sem_vivo: R += combinados.recusa_fecha(E)         # (o conserto 1) o prazo do personagem que vence em até 3 dias sem ter virado pergunta ao jogador
    R += [x for linhas in _modulos(E, 'recusa_fecha') for x in linhas]       # o que os módulos do mundo recusam (a maldição no passo 4 sem pergunta aberta)
    if not resumo.strip(): R.append('falta dizer o que houve no turno')
    if R: sys.exit('O TURNO NÃO FECHA:\n  - ' + '\n  - '.join(R))
    if sem_vivo:
        for i, q in enumerate(t['perguntas']): q['n'] = i + 1     # só na criação (ninguém nasceu) as perguntas voltam a 1, 2, 3...: é a ficha de nascimento, sempre na mesma ordem
    else: numera(t)                                           # (o conserto 1) O NÚMERO NÃO MUDA NO FECHAR: a pergunta que a MESA mostrou como 7 sai no RETOMAR e fica no save como 7
    t['perguntas'].sort(key=lambda q: q['n'])
    pid = estado.eu(E); p = E['gente'][pid] if pid else None; evs = _eventos_desde(t.get('evento0', 0)) + E['_novos']; f = estado.fora(E, pid) if pid else None
    if not p: agora = 'o personagem ainda não nasceu (a criação está aberta)'
    elif p['estado'] != 'vivo': agora = f"**{p['nome']} MORREU** ({estado.morte_diz(E, p).replace('morreu no', 'no').replace('já morreu', 'antes deste turno')})"
    else: agora = f"{p['nome']} " + (f"FORA, {estado.em(E, f)} (a {'descida' if estado.quem_desce(E, pid) else 'viagem' if estado.viajante(E, pid) else 'saída'} está aberta)" if f else estado.em(E, p['lugar'])) + f" · PV {p['pv']}/{estado.pv_max(p)} · {corpo.diz(p)} · {p['moedas']} de prata"
    L = [f"# RETOMAR · depois do turno {t['n']}", '', f"**Agora:** {estado.quando(E)} · {agora}", '', f"**O que houve no turno {t['n']}:** {resumo}"]
    for linhas in _modulos(E, 'retomar'): L += [''] + linhas
    if respondido: L += ['', '**Respondido:** ' + ' · '.join(f"{r['texto']} → {r['opcao']}" for r in respondido)]
    pr = prata_do_turno(E, evs) if p and p['estado'] == 'vivo' else None      # (o conserto 4) a prata fecha: a cama e a comida, com a quantia
    if pr: L += ['', pr]
    andou = E['relogio']['dia'] - t['aberto']['dia']
    if andou > DIAS_POR_MENSAGEM: L += ['', f"**ATENÇÃO:** este turno andou {andou} dias de jogo; o teto é {DIAS_POR_MENSAGEM} por mensagem sem perguntar ao jogador (REGRAS 53.4)."]
    mao = [f"- DO MESTRE · Dia {e['dia']}" + ('' if secreto(e) or not e.get('texto') else f": {e['texto']}") + ' → ' + ' · '.join(e['mao']) for e in evs if e.get('mao')] + [f'- DO MESTRE · {x}' for x in t.get('do_mestre') or []]
    if mao: L += ['', '**DO MESTRE** (a mão do Mestre em prata, nível, vida ou item, e a luta largada; com a quantia):'] + mao      # (o conserto 2)
    meus = fatos(evs, nasce=not t.get('evento0'), eu=estado.eu(E), lid=(E['gente'].get(estado.eu(E)) or {}).get('lugar'))
    if meus == ['- (nenhum fato registrado neste turno)']: meus = []
    L += ['', '**Os fatos do turno** (do registro de eventos):'] + (meus or ['- (nenhum fato registrado neste turno)'])
    antes = t.get('antes') if isinstance(t.get('antes'), dict) else None      # (o conserto 1) O SEGUNDO `fecha` NÃO APAGA O PRIMEIRO: o turno sem fato próprio (só conversa) repete, inteiros, o resumo e os fatos do turno de antes
    leva = antes if antes and not meus else None
    if leva: L += ['', f"**O turno de antes ({leva['n']}), que continua valendo:** {leva['resumo']}"] + (['', f"**Os fatos do turno {leva['n']}:**"] + leva['fatos'] if leva.get('fatos') else [])
    elif antes: L += ['', f"**O turno de antes ({antes['n']}):** {antes['resumo']} (inteiro em `turnos/turno_{antes['n']:04d}.md`)"]
    combinados.no_fecho(E, respondido)
    L += ['', '## COMBINADOS VIVOS (só saem quando o jogador mandar: `combinados.py`)'] + [f'- {x}' for x in combinados.linhas()]
    L += ['', '## PRAZOS DOS PRÓXIMOS 7 DIAS'] + combinados.linhas_prazos(E)
    L += ['', '## PERGUNTAS ABERTAS'] + lista_perguntas(t, E)
    ocultas = [f"- {teste.diz(E, r, mestre=True)}" for r in t['dados'] if r['oculto']] + [f"- {n}" for n in t['notas']]
    houve = any(e.get('tipo') == 'entrada' for e in evs)    # a entrada de uma etapa rodou NESTE turno (o mundo novo do gera.py já nasce com ela: as coletoras dele são o gerador a fazer o mundo, e o primeiro RETOMAR falava de uma entrada que não houve)
    ocultas += [f"- Dia {e['dia']}, {M.BLOCOS[e['bloco']]}: {e.get('texto') or e['tipo']} (evento #{e.get('id', '?')}, do {'gerador' if e['tipo'] == 'gera' else 'Mestre'}: fora dos fatos)" for e in evs if secreto(e) and not (houve and da_entrada(e)) and not (not t.get('evento0') and e['tipo'] == 'gera')]
    ent = [e for e in evs if houve and da_entrada(e)]       # o segredo da entrada de uma etapa (a gente da Maré, as coletoras) é muito para uma linha por evento: uma linha só, com o caminho da saída inteira
    if ent:
        arq = os.path.join(estado.pasta(), 'saidas', 'entrada_310.txt')
        ocultas.append(f"- a entrada da etapa (Dia {ent[0]['dia']}): {estado.tantos(len(ent), 'evento', 'eventos')} só do Mestre, fora dos fatos (a gente que desceu à estrada, quem acordou com o quê, quem ganhou a mão de Treinado), do #{ent[0].get('id', '?')} ao #{ent[-1].get('id', '?')}: "
                       + ('a saída inteira está em `saidas/entrada_310.txt`' if os.path.exists(arq) else f"`python3 estado.py eventos {len(evs)}` mostra cada um"))
    if (E.get('mundo') or {}).get('meta'): import cria; ocultas += [f'- {x}' for x in cria.so_mestre(E)]      # o save sem a entrada da etapa; o que o jogador já respondeu da criação (os códigos num turno, o nome no outro)
    L += ['', '## SÓ O MESTRE'] + (ocultas or ['- nada oculto neste turno.'])
    txt = '\n'.join(L) + '\n'; __import__('explica').aprende(E)      # (as pequenas coisas) o que a MESA deste turno explicou não volta a explicar
    segue = f(E) if estado.G.vale(E) and (f := getattr(estado.da_etapa('materiais'), 'conta_passa', None)) else []      # (variedade) o que as peças cobraram e o que houve de novo: fica na MESA até o próximo turno fechar
    E['turno'] = dict(n=t['n'] + 1, aberto=dict(dia=E['relogio']['dia'], bloco=E['relogio']['bloco']), evento0=E['relogio']['eventos'], dados=[], lutas=[], perguntas=t['perguntas'], respondidas=[], notas=[])
    if isinstance(t.get('testes'), dict): E['turno']['testes'] = t['testes']      # (o conserto 2) o que já se testou neste bloco não se esquece ao fechar com o relógio parado
    if segue: E['turno']['conta'] = segue      # (variedade)
    E['turno']['antes'] = dict(n=leva['n'], resumo=f"{leva['resumo']} · depois (turno {t['n']}): {resumo}", fatos=leva.get('fatos') or []) if leva else dict(n=t['n'], resumo=resumo, fatos=meus)
    estado.grava(E); open(os.path.join(estado.pasta(), 'RETOMAR.md'), 'w', encoding='utf-8').write(txt); abre(E, fechou=True)
    os.makedirs(os.path.join(estado.pasta(), 'turnos'), exist_ok=True)      # (o conserto 1) cada turno fechado fica guardado para sempre, num arquivo dele: nenhum `fecha` escreve por cima
    arq_t = os.path.join(estado.pasta(), 'turnos', f"turno_{t['n']:04d}.md")
    if not os.path.exists(arq_t): open(arq_t, 'w', encoding='utf-8').write(txt)
    out = f"Turno {t['n']} fechado. RETOMAR.md e MESA.md gerados; o turno ficou guardado em turnos/turno_{t['n']:04d}.md."
    if git:
        raiz = estado.pasta(); cmds = [['git', 'add', '-A', '.'], ['git', 'commit', '-q', '-m', f"Dia {E['relogio']['dia']}: {resumo[:120]}"], ['git', 'push']]
        for c in cmds:
            r = subprocess.run(c, cwd=raiz, capture_output=True, text=True)
            if r.returncode != 0: out += f"\nATENÇÃO: `{' '.join(c[:2])}` falhou: {(r.stderr or r.stdout).strip()[:300]}. O save NÃO foi enviado; diga ao jogador."; break
        else: out += '\nGuardado no git e enviado.'
    return out


if __name__ == '__main__':
    import signal; hasattr(signal, 'SIGPIPE') and signal.signal(signal.SIGPIPE, signal.SIG_DFL)      # a saída cortada (`| head`) acaba o comando calada, sem erro de programa: tudo já foi gravado antes de falar
    a = sys.argv[1:]
    if not a or a[0] not in ('abre', 'pergunta', 'responde', 'livre', 'corrige', 'nota', 'fecha'): print(__doc__); sys.exit()
    E = estado.carrega()
    if a[0] == 'abre':
        if a[1:] == ['tudo']: __import__('explica').TUDO = True; print(mesa(E)); sys.exit()      # (as pequenas coisas) a MESA inteira, com o que já foi explicado: só mostra
        if a[1:] == ['inteira']: abre(E); print(mesa(E)); sys.exit()      # (o conserto 4) a MESA inteira de agora (a de antes do conserto)
        if a[1:2] == ['parte'] and len(a) >= 3: print(parte(E, ' '.join(a[2:]))); sys.exit()
        if a[1:]: sys.exit(f"não entendi \"{' '.join(a[1:])}\": `turno.py abre`, `turno.py abre inteira`, `turno.py abre parte NOME` ou `turno.py abre tudo`. Nada mudou.")
        print(abre(E)); sys.exit()
    if a[0] == 'pergunta':
        if len(a) < 2 or not a[1].strip(): sys.exit('diga a pergunta e as opções: `turno.py pergunta "O que fazer de manhã?" "a=trabalhar" "b=treinar"`')
        print(pergunta(E, a[1], a[2:])); estado.grava(E)
    elif a[0] == 'responde':
        if len(a) < 2: sys.exit('diga os códigos do jogador: `turno.py responde "1a.2b"` (vale também "1a, 2b" e "1 a 2 b")')
        print(responde(E, ' '.join(a[1:]))); estado.grava(E)
    elif a[0] == 'livre':
        if len(a) != 3 or not a[1].isdigit(): sys.exit('diga o número da pergunta e o que o jogador respondeu: `turno.py livre 1 "quero forjar ferramenta"`')
        print(livre(E, int(a[1]), a[2])); estado.grava(E)
    elif a[0] == 'corrige':
        if len(a) < 5 or not a[1].isdigit(): sys.exit('diga o número da pergunta, o texto novo e as opções: `turno.py corrige 2 "O que fazer?" "a=..." "b=..."`')
        print(corrige(E, int(a[1]), a[2], a[3:])); estado.grava(E); print(retomar_perguntas(E)); abre(E); print('MESA.md gerada de novo.')
    elif a[0] == 'nota':
        if len(a) != 2 or not a[1].strip(): sys.exit('diga a nota, entre aspas: `turno.py nota "o que só o Mestre sabe"`')
        E['turno']['notas'].append(a[1]); estado.grava(E); print('nota guardada (só o Mestre vê).')
    elif any(x not in ('parado', 'git') for x in a[2:]): sys.exit('o que houve vem entre aspas, e depois só `git` ou `parado`: `turno.py fecha "o que houve" git` (veio "' + ' '.join(x for x in a[2:] if x not in ('parado', 'git')) + '"). Nada mudou.')      # (o que sobra) `fecha o que houve git` guardava só "o"; `gti` fechava sem enviar
    else: print(fecha(E, a[1] if len(a) > 1 else '', parado='parado' in a[2:], git='git' in a[2:]))
