#!/usr/bin/env python3
"""ganchos.py — MOTOR 10, A ETAPA DA VARIEDADE: O QUADRO DOS GANCHOS (o contrato: projeto/etapa_variedade/CONTRATO.md, seção 5).

Os arquivos grandes (luta, oficio, caca, viagem, fala...) têm PONTOS: um nome, um lugar da conta, e o que entra e sai dali. Os módulos da variedade se penduram no ponto:

    import ganchos as G
    @G.em('luta.dano')
    def brasa(dano, S, a, e, w): return dano

As regras do quadro:
  1. Ponto sem ninguém pendurado não muda nada: a conta de antes, dado por dado (provas_ganchos.py confere).
  2. PONTO DO MUNDO (o que recebe E) só chama alguém num mundo que já recebeu a etapa (`vale(E)`: o marco entrada/variedade). O save de antes da entrada fica igual.
  3. PONTO DA LUTA só chama alguém na luta com S['var'] (posto por ato.luta_nova no mundo que já recebeu a etapa, ou pelo banco com `luta.nova(..., var=True)`).
  4. A ordem é fixa: o número `ordem` (menor primeiro), depois o módulo na ordem de MODULOS, depois a linha. Nada depende da hora em que se importou.
  5. Erro dentro de gancho não se engole: estoura, com o nome do ponto. Um gancho que falha calado seria um segredo do código.

  6. DOIS MUNDOS NO MESMO PROCESSO: a conta das vagas (arvore.PROPRIA) e o nome dos bens (estado._OLHA) não recebem E, e guardam o ÚLTIMO mundo aberto. Quem os acerta é
     estado.carrega e estado.aplica (quando o marco entra). Prova que troca de mundo na memória, ou põe o marco à mão no dict, chama `estado.da_etapa_registra(E)` antes de medir;
     no jogo, pôr o marco é `estado.aplica(E, 'entrada', [['mundo', 'oculto', G.MARCO, 'poe', 1]])`.
     O módulo que põe coisa em tabela do motor (feitiço, habilidade) escreve `registra(E)`: `if G.vale(E): põe; senão: tira`. O quadro o chama (G.registra) ao abrir o mundo com o marco, ao abrir o mundo SEM ele
     que vem depois de um com ele no mesmo processo (para tirar), e na luta do banco (`luta.nova(..., var=True)`) quando nenhum mundo com o marco está aberto: ali E é BANCO, um mundo vazio com o marco.
     `registra` é nome reservado: nenhum módulo o usa para outra coisa. Pode correr mais de uma vez, com qualquer um deles.
  7. TRÊS PONTOS FALAM TAMBÉM NO MUNDO VELHO, porque ali não há E nem S para o quadro calar: `vagas` cala pelo marco do último mundo aberto (regra 6); `ficha.peca` e `ficha.bicho` nunca calam;
     `passiva` não cala em fome, sintonia e ferida_leve (E vem None). O módulo ali só lê campo que o mundo velho não tem (materia_de, nucleo_essencia, nucleo_cat, marca.X da etapa): sem o campo, sai sem mexer. `nucleo_de` NÃO serve de sinal: toda obra velha com núcleo já o tem.

Os sete jeitos de chamar (quem chama é o arquivo grande; quem escreve módulo só usa `em`):
  soma(ponto, ...)      a soma dos números que cada um devolve (None conta zero)
  cada(ponto, ...)      os mesmos números do soma, um por um (a venda: o que tira fica por fora do maior)
  passa(ponto, v, ...)  o valor passa por cada um e sai mudado (quem devolve None não mexeu)
  junta(ponto, ...)     a lista de tudo o que cada um devolveu (listas se emendam)
  primeiro(ponto, ...)  o primeiro que devolver algo que não seja None
  algum(ponto, ...)     True se alguém devolver verdade (e aí para de perguntar)
  avisa(ponto, ...)     chama todos, não devolve nada

  python3 ganchos.py          lista os pontos e quem está pendurado em cada um
"""
import sys, os, importlib

MARCO = 'entrada/variedade'
# a ordem das áreas (o contrato, seção 4). Módulo que ainda não existe fica de fora sem quebrar nada.
MODULOS = ['essencias', 'materiais', 'reacoes', 'feras', 'nucleos', 'forja_alta', 'armas_var', 'vestes', 'elementos', 'ativas', 'passivas', 'ramos', 'cena', 'indole',
           'reinos', 'terras', 'alma', 'tramas', 'oficina_viva', 'caderno']

# PONTOS: {nome: (jeito, o que entra, o que sai)}. Nome fora daqui é erro na hora de pendurar e na de chamar.
PONTOS = {
    # ---- a luta (S['var'])
    'luta.abre': ('avisa', 'S', 'uma vez, na primeira rodada, antes da iniciativa'),
    'luta.rodada': ('avisa', 'S', 'o começo de cada rodada'),
    'luta.fecha_rodada': ('avisa', 'S', 'o fim de cada rodada, antes do teste de medo'),
    'luta.turno': ('avisa', 'S, f', 'o começo do turno de f'),
    'luta.decide': ('primeiro', 'S, f, pagou', 'a ação do robô (uma tupla de luta._turno) ou None; só para quem não tem ordem'),
    'luta.encara': ('primeiro', 'S, f', 'o nome do inimigo de pé que f encara agora (vale por cima do alvo da ordem e do de quem o jogador não comanda), ou None'),
    'luta.selados': ('junta', 'S, f', 'os feitiços que f, sem comando do jogador, não tem como lançar agora: saem da escolha dele'),
    'luta.alvo': ('primeiro', 'S, f, limpos', 'o alvo do robô, um dos elementos de `limpos`, ou None'),
    'luta.acao': ('algum', 'S, f, ac', 'True se a ação `ac` (tupla) é deste módulo e foi feita. A que custa mais de uma põe f["var_mais"] = quantas a MAIS: o que não cabe neste turno sai das ações do próximo (f["var_deve"], que só o motor escreve; não é atordoamento)'),
    'luta.passo': ('passa', 'passo, S, f', 'quantas casas f anda por ação, já com a lama, a água e o lento; quem voa não passa aqui (a tela também pergunta)'),
    'luta.barra': ('algum', 'S, f, nx', 'True se f não pode entrar na casa nx (parede, obstáculo)'),
    'luta.pisou': ('algum', 'S, f, de', 'f acabou de entrar na casa f["x"], vindo de `de` (andou, foi levado, saltou, trocou de lugar); True para o passo ali. S["anda"]: o nome de quem anda por si neste passo; outro nome, "" ou nada, f foi levado'),
    'luta.bateu': ('avisa', 'S, a, e, casas, dx', 'e foi empurrado (ou puxado) por a para o lado dx (+1 ou -1) e algo o parou com `casas` por andar: a parede ou a pessoa está em e["x"] + dx'),
    'luta.fixo': ('soma', 'S, f, qual, w, alvo', 'o que soma em acerto, defesa, coragem ou resistencia (o teto de +8 segura)'),
    'luta.pilha': ('soma', 'S, a, e, w', 'o que soma no grupo PEÇAS (0.10 = +10%; o teto de +100% segura)'),
    'luta.protecao': ('passa', 'prot, S, a, e, w, pc', 'a proteção da parte atingida (divide o dano: nunca zero); pc = a peça inteira que a cobre, ou None'),
    'luta.dano': ('passa', 'dano, S, a, e, w', 'o dano do golpe depois da pilha: só para CORTAR (o que aumenta vai em luta.pilha)'),
    'luta.golpeou': ('avisa', 'S, a, e, w, dano, parte', 'o golpe acertou (dano pode ser 0), já descontado'),
    'luta.dado': ('passa', 'j, S, a, e, w, df, bon', 'o dado do golpe (dict: total, já com o bônus; crit; falha), antes de se saber se acerta: df = a Defesa contra ele, bon = o que já entrou em j["total"]. Rolar de novo é devolver outro dict; S["gv"] já diz livre e extra'),      # S["gv"], o golpe aberto, do dado ao fim dele: dict(crit, falha, livre, extra, aparado, falta (o que faltou para acertar), prot (a proteção antes do luta.protecao)); o módulo põe chaves suas; o golpe dentro de outro tem o seu
    'luta.errou': ('avisa', 'S, a, e, w', 'o golpe errou ou foi aparado'),
    'luta.feitico': ('passa', 'dano, S, a, e, k, elemento', 'o dano de um feitiço, antes de descontar; k = a chave do feitiço ou da Arte, "frasco-fogo"/"frasco-ácido", ou (na única que fere sem golpe) o texto do que fere; elemento ou None'),
    'luta.vai_lancar': ('primeiro', 'S, f, k, alvo', 'o porquê (texto) de o feitiço k não sair, ou None (a ação vai, a Mana fica); alvo = o lutador, ou None (na casa, em roda); na luta com núcleo (S["nuc"]), f["var_lance"][k] = [a peça de onde sai ou None, se é o cheio, a casa]'),
    'luta.solta': ('primeiro', 'S, f, k, alvo', 'o porquê (texto) de o feitiço longo k, que f canalizava e ia sair agora, não acontecer, ou None (a Mana dele já foi). Quem o olha no começo é o luta.vai_lancar'),
    'luta.lancou': ('avisa', 'S, f, k, alvo', 'o feitiço saiu (o longo, quando se solta); alvo = o lutador, ou None'),
    'luta.feiticou': ('avisa', 'S, a, e, dano, k, elemento', 'o feitiço feriu e (dano > 0); k e elemento como no luta.feitico'),
    'luta.cai': ('algum', 'S, e, dano', 'True se e NÃO cai (fica com 1 de PV)'),
    'luta.caiu': ('avisa', 'S, e', 'e["estado"] virou caido ou morto; quem o derrubou está em e["agressor"]. O caído que morre depois avisa de novo: olhar o estado'),
    'luta.quebra': ('primeiro', 'S, f, rende', 'o jeito de f, que a coragem quebrou, sair: "foge", "rende" (contra bicho não vale), "fica" (acuado, na luta; se o módulo disser a frase, a do motor cala) ou None (o de hoje, que `rende` diz). Quem o jogador comanda não passa aqui'),
    'luta.cura': ('passa', 'g, S, e, de, tipo, k', 'o PV que entra em e, antes de somar (o teto corta outra vez depois): de = quem cura (o próprio na peça e no corpo; None na seiva); tipo = "magia", "poção", "peça", "corpo", "mão" ou "única"; k = o feitiço, a técnica, a única, "vampira", "regenera", "dreno", "seiva", "cura"'),
    'luta.firmeza': ('soma', 'S, e, k, fam', 'o que soma na Firmeza de e (dentro do teto de +8 dos fixos); k = o feitiço ou None, fam = a família do controle ou None. É pergunta: a tela também a faz'),
    'luta.agarra': ('algum', 'S, a, e', 'True se o bicho a, que acabou de ferir e, NÃO o agarra (e, se já o tinha, o solta no fim do turno)'),
    'luta.recusa': ('primeiro', 'S, f, ac', 'o porquê (texto) de f não fazer a ação `ac` (a tupla do luta._turno, ou ("fugir",)), ou None. É pergunta: a tela e a leitura também a fazem; a recusada vira espera, e o fugir não se oferece'),
    'luta.acaba': ('algum', 'S', 'True para a luta (com jogador) antes de fechar, com S["fim"] já dito: o módulo põe a pergunta em S["paradas"]. Uma vez por luta: ao voltar, ela fecha (S["vs_fim"] guarda o fim)'),
    'luta.ordem': ('primeiro', 'S, f, txt', 'a ordem escrita (sem o nome). Pergunta-se ANTES de o motor ler nome de técnica e de alvo (`virote`, `de chapa em Fulano` chegam aqui), e, nos verbos que são do motor (luta._ACOES), só quando ele ia recusar o nome ou a cauda (atirar o que não é dele, atar isto naquilo, `render dizendo o ofício`, `segurar a ponte`, `guardar luz`, `atacar a corda`, `fugir pela janela`), e depois da pergunta da jura e do voto: devolve o texto de resposta ("" = nada a dizer), ou None; a recusa é sys.exit. A que gasta a ação: S["ordens"][f["nome"]] = dict(acao="var", ac=[a tupla que o luta.acao faz], diz=como se escreve); o motor guarda a de antes'),
    'luta.linha': ('junta', 'S, f', 'pedaços curtos para a linha de f no quadro (estados novos)'),
    'luta.lugar': ('junta', 'S', 'pedaços curtos para a linha do lugar (o que se vê e se usa no cenário)'),
    'luta.opcoes': ('junta', 'S, f', 'opções na tela: dict(k, nome, ordem, faz, preco, pode, porque)'),
    'luta.ato': ('primeiro', 'S, f, ac', 'a frase do que o inimigo vai fazer com a tupla `ac` (singular, plural), ou None; com {a} na frase, entra o nome de quem ele mira'),
    'luta.esconde': ('avisa', 'S, o', 'apaga, na CÓPIA da leitura, o que o inimigo o ainda não mostrou'),
    # ---- do mundo para a luta, e de volta (E com o marco)
    'ficha.gente': ('avisa', 'E, p, F', 'o registro de luta F da pessoa p, como sai do estado.lutador (antes das contas de pessoas.ficha): acrescenta campos, e o campo novo chega à ficha com o mesmo nome'),
    'ficha.bicho': ('avisa', 'p, F', 'a ficha de luta F do bicho p, pronta (o corpo dele é p["bicho"]; sem E: o bicho de cena nasce da tabela)'),
    'ficha.peca': ('avisa', 'it, w', 'a peça `it` virou o dict de luta `w`: copiar o que a luta lê. Um aviso por dict: arma ("dado" in w), parte ("rd" in w), escudo ("bonus" in w), fonte (só item e efeitos)'),
    'luta.cenario': ('avisa', 'E, S, C', 'a luta do mundo acabou de ser montada do cenário C'),
    'luta.volta': ('junta', 'E, S, f, pid, ja', 'efeitos (de estado.aplica) no evento da luta que fecha, por lutador com id (ja: os que já vão nele)'),
    'luta.depois': ('junta', 'E, S', 'linhas, depois de fechada a luta (aqui se pode aplicar evento próprio)'),
    # ---- matéria, coleta, despojo
    'materia.preco': ('passa', 'preco, E, lid, bem', 'o preço de um bem numa praça'),
    'coleta.chance': ('soma', 'E, p, lid, bem', 'o que soma na chance de colher'),
    'coleta.recusa': ('primeiro', 'E, pid, lid, k', 'o porquê (texto) de não se poder tirar dali o veio ou a matéria k, antes de gastar o bloco, ou None; pid = quem comanda a coleta (None: o mundo)'),      # (variedade)
    'coleta.rendeu': ('junta', 'E, p, lid, bem, n, para', 'efeitos a mais no evento da coleta que deu certo; p é quem tirou, `para` o id de quem fica com a carga'),
    'coleta.depois': ('junta', 'E, pid, lid', 'linhas, depois do bloco de caça ou coleta (achado, sinal, perigo)'),
    'despojo': ('junta', 'E, corpos, quem, lid, como', 'efeitos a mais do que sobra dos corpos (partes de chefe, núcleo): corpos = [dict(especie, cat, nome, chefe?)]'),
    # ---- a oficina
    'obra.recusa': ('primeiro', 'E, pid, o', 'o porquê (texto) de a obra não poder abrir ou andar, ou None; também antes do conserto (nada gasto ainda): o["tipo"] = "conserto", com quem, lugar, oficio, item (e iid), cat, pontos, pago'),
    'obra.valor': ('passa', 'c, E, pid, o', 'a conta do valor (dict de oficio.valor), antes da soma e das chances: oficio.na_parte(c, parte, nome, n) soma, c["teto"] muda o teto, c["fx_mais"] = dict(prumo=1, tempera=1), c["un_d"] = (("fixo", (("tecnica", 18),)),) põe o dado daquela parte, na tela e na rolagem'),
    'obra.materia': ('passa', 'mat, E, pid, peca', 'a matéria que a obra gasta ({bem: quanto}), antes de se conferir a carga e de abrir: devolver outro dict (é pergunta: a tela também a faz)'),      # (variedade)
    'obra.abre': ('avisa', 'E, pid, o, ef', 'a obra vai abrir, já aceita: mudar o["pede"] (blocos) e juntar a `ef` os efeitos do que se paga ao abrir (o ainda não tem id)'),      # (variedade)
    'presenca.recusa': ('primeiro', 'E, pid, iid, k', 'o porquê de a presença da Mítica não poder agora, ou None'),      # (variedade)
    'presenca.cada': ('passa', 'dias, E, pid, iid', 'de quantos em quantos dias esta Mítica faz presença'),      # (variedade)
    'obra.ate': ('passa', 'n, E, pid, o', 'quantos blocos a obra pode andar AGORA (a hora, o céu, a espera): devolver menos, até zero; a obra fica aberta, e obra.mostra diz o que falta'),      # (variedade)
    'obra.bloco': ('junta', 'E, pid, o, i', 'efeitos no evento de cada bloco que a obra andou (i = 0, 1, 2... desde que este trabalho começou; a obra ainda sem ele)'),      # (variedade)
    'obra.pesos': ('passa', 'pesos, E, o, it', 'o peso de cada efeito no sorteio da peça: {chave: peso}, tudo 1.0 na entrada'),
    'obra.nasce': ('avisa', 'E, pid, o, it', 'a peça `it` vai nascer: acrescentar campos (materia_de, liga, nucleo_de...)'),
    'obra.fechou': ('junta', 'E, pid, iid, o', 'linhas, com a obra já fechada e gravada; iid = a peça que saiu ou levou a obra (um aviso por elixir), ou None: a perda, a leva de doses, a pedra; o = a obra (a mesma cópia para todos), com o["fim"] (acertou, abaixo, perdeu, maldita), o["dados"] (a rolagem) , o["sai"] (a categoria que saiu, na Lei do Valor) e o["volta"] (a matéria que o recobro ou a Têmpera Certa já devolveu; quem devolve mais, soma aqui)'),
    'oficio.emprestado': ('primeiro', 'E, pid, oficio', '(id da peça, a peça só com esse efeito) da ferramenta de OUTRO que vale agora na bancada de pid, ou None'),
    'obra.largada': ('junta', 'E, pid, o', 'linhas, com a obra largada e já fora do Livro; o["volta"] = True se nenhum bloco andou e a matéria voltou à carga'),      # (variedade)
    'obra.mostra': ('junta', 'E, pid, o', 'linhas na tela da obra'),
    'peca.mostra': ('junta', 'E, it, pid', 'linhas quando se examina uma peça'),
    'conserto': ('avisa', 'E, pid, iid, q', 'q pontos (1 ou mais) voltaram à peça iid, já gravados, pela mão ou pela prata de pid'),
    'peca.preco': ('passa', 'preco, E, lid, it', 'o valor da peça `it` na praça lid, antes da parte da loja, do regateio e do arredondar: vale na compra, na venda, na prateleira e para quem o mundo manda comprar'),
    'venda.recusa': ('primeiro', 'E, pid, iid, a_quem', 'o porquê (texto) de pid não passar a peça iid adiante (venda, presente, encomenda), ou None; a_quem = o id da pessoa, ou o do lugar quando é a loja'),
    # ---- viagem, lugar, fala
    'viagem.recusa': ('primeiro', 'E, pid, estrada, destino', 'o porquê de não poder partir, ou None'),
    'viagem.bloco': ('junta', 'E, pid, v', 'linhas de um bloco de estrada sem encontro (achado, sinal); quem põe v["parou"] = "por quê" para a viagem ali: `viagem.py segue` continua'),
    'viagem.segura': ('primeiro', 'E, pid, v', 'o texto do que segura a viagem aberta no meio do caminho até o personagem responder (o achado de estrada), ou None: pergunta-se antes de andar e depois de cada bloco'),
    'viagem.encontro': ('passa', 'encontro, E, pid, v', 'o encontro da estrada, já com o desafeto e tudo o que o motor põe e tira (só com encontro na mão): o dict trocado, ou False, que o tira; quem vem depois sai se `not encontro`; v["acampa"] é True na noite da estrada'),
    'queda.decide': ('primeiro', 'E, pid, v, S', 'quem comanda a viagem perdeu o campo (ou ficou nele, na luta com S["acordo"]) e está vivo; a prata já saiu, e a volta, em que ainda se morre, não começou: dict(onde, linhas), com o cativeiro já gravado (não há volta, nem a pergunta do desafeto), ou None; `ordem`: a 1 e a 15 antes, o `ultimo` da 4 no fim'),
    'viagem.chega': ('junta', 'E, pid', 'linhas ao chegar num povoado'),
    'ermo.terra': ('primeiro', 'E, pid, lid, quer, alvo, recanto, preparo', 'antes de a saída ao ermo abrir (nada gasto): dict(recusa=texto) ou dict(devagar=True, k), ou None; recanto = o lugar dentro do ermo que ele disse, preparo = as letras'),
    'ermo.sai': ('primeiro', 'E, pid, lid', 'ele vai voltar do ermo: dict(L=linhas, mais=blocos a mais na volta, fica=True se a volta não sai agora), ou None'),
    'masmorra.bloco': ('junta', 'E, pid, sid', 'linhas, depois de um bloco inteiro dentro de uma sala (com quem comanda vivo), antes do que vagueia'),
    'mar.bloco': ('primeiro', 'E, pid, destino, i, n, puxa, diz', 'o texto do que segura o barco no bloco i de n (o resto da viagem fica com o módulo, que chama reinos_leis.navega), ou None'),
    'ermo.entra': ('junta', 'E, pid, lid', 'linhas ao sair para um ermo ou descer a uma masmorra'),
    'ermo.ida': ('passa', 'n, E, pid, lid', 'os blocos de ida a um ermo, já contada a picada (a volta não muda)'),      # (variedade)
    'ermo.acaso': ('passa', 'x, E, pid, lid', 'a chance de aparecer, neste bloco, o bicho que ninguém procurava (o teto do motor vem depois); pid pode ser None (a conta do Mestre)'),      # (variedade)
    'ermo.certo': ('primeiro', 'E, pid, lid, escuro', 'o encontro que este bloco de caça traz sem rastro: dict(especie, n, viu, margem, escuro), ou None'),      # (variedade)
    'ermo.encontro': ('passa', 'enc, E, pid, L', 'o encontro do ermo antes de se gravar, já com `investe` e `persegue` (se viu == "bicho"): devolver outro dict; L = as linhas da tela'),      # (variedade)
    'masmorra.entrada': ('passa', 'ent, E, pid, mid', 'a sala em que o grupo chega ao descer (sem a Porta que Eu Abri)'),      # (variedade)
    'armadilha.pega': ('passa', 'pega, E, pid, sid, a, linhas', 'quem a armadilha `a` pega (ids), depois das únicas: devolver outra lista, até vazia; pid = quem comanda'),      # (variedade)
    'sala.viu': ('passa', 'viu, E, pid, sid, atento, L', 'quem viu primeiro na sala com gente ("grupo" ou "eles"), antes da emboscada; atento < 0: dormem'),      # (variedade)
    'comida.racao': ('primeiro', 'E, pid', '(quanto da comida da carga esta refeição gasta, [efeitos]), ou None: 1, como sempre'),      # (variedade)
    'sala.entra': ('junta', 'E, pid, sid', 'linhas quando o grupo de pid entra na sala sid (a cada entrada: "uma vez por sala" é do módulo), antes da armadilha do chão e de quem mora ali'),
    'fala.conta': ('junta', 'E, pid, ouvinte, degrau, jeito', 'pares (número, texto) na conta do pedido; o texto aparece ao jogador, e o número a conta escreve ao lado; ouvinte None é a loja'),
    'fala.recusa': ('primeiro', 'E, pid, ouvinte, caminho, jeito', 'o porquê (texto) de pid não conseguir falar por este caminho (negocio, oficio, sermao, mentira ou None), ou None; ouvinte None é a loja'),
    'fala.depois': ('junta', 'E, pid, ouvinte, ok, jeito', 'linhas depois do pedido rolado (pid é quem pede: pode ser a gente do mundo; ouvinte None é a loja)'),
    # ---- o corpo e a pessoa
    'luta.feitico_ordem': ('primeiro', 'S, f, k, alvo', 'o porquê (texto) de a ORDEM de lançar k ser recusada já, antes do turno, ou None. É pergunta: a tela também a faz (é por ela que a opção sai em "não agora"). alvo = o lutador, ou None (na casa, em roda)'),      # (variedade)
    'luta.opcoes_prontas': ('passa', 'ops, S, f', 'todas as opções da tela, já conferidas (pode, porque): devolver a lista. Uma ordem que não gasta ação pode levar a que vai junto: o["com"] = a ordem, o["junto"] = True'),      # (variedade)
    'luta.feitico_alvo': ('passa', 'e, S, f, k', 'em quem o feitiço de um alvo só (k, de f) vai pegar, já escolhido: devolver outro lutador o desvia'),      # (variedade)
    'luta.lance': ('passa', 'j, S, f, e, k, bon', 'o dado do lance de um feitiço contra e (dict: total, crit, falha), antes de se saber se pega: bon = o que já entrou em j["total"]. Rolar de novo é devolver outro dict (o irmão do luta.dado)'),      # (variedade)
    'manha.mais': ('soma', 'E, p, teste', 'o que soma (ou tira) num teste do ladino, na chance que a mesa mostra e no dado: a mesma conta'),      # (variedade)
    'teste.rolou': ('passa', 'r, E', 'o teste fora da luta, já rolado e ainda não escrito no turno: devolver outro dict é refazê-lo (nunca o da obra nem o oculto)'),      # (variedade)
    'passiva': ('soma', 'E, p, gancho, ctx', 'o que soma no gancho de única passiva (unica.mod): coleta, rastro, fuga, fala, venda, compra, prumo... (ctx: dict; em venda, o que vem negativo desconta por fora do maior; em fome, sintonia e ferida_leve o E vem None: aí o quadro não sabe calar, e o gancho só lê o que está na pessoa)'),
    'bloco.passou': ('junta', 'E, pid, esforco, dorme, para', 'depois do bloco gravado: os porquês (textos) de o ato parar aqui, como o corpo cansado o para; aqui se pode aplicar evento próprio. para = falso: o ato não para no meio'),
    'bloco': ('junta', 'E, pid, esforco, dorme', 'efeitos no evento do bloco que passou, por pessoa em cena'),
    'vagas': ('soma', 'p, passiva', 'vagas de habilidade a mais'),
    # ---- o mundo
    'noticia.fica': ('primeiro', 'E, n, de, para', 'verdade se a notícia NÃO passa de um lugar ao vizinho (a conversa de vila que não atravessa a fronteira), ou None'),
    'noticia.diz': ('primeiro', 'E, n, saltos', 'o texto da notícia NESTE lugar, na tela, ou None'),
    'frente.contra': ('soma', 'E, fid, f', 'o que soma no número que a frente tem de vencer na semana para andar um passo (a de quem alguém comprou, ou perdeu o patrão, anda menos)'),
    'missao.trama': ('junta', 'E, reg', 'pares (chave, valor) para o registro da missão que nasce'),
    'missao.confere': ('primeiro', 'E, m, pid', '(cumprida, o porquê) para a missão m que não é de limpar, matar nem escoltar, antes da conta de sempre; None: a conta de sempre'),
    'rival.desce': ('soma', 'E, pid, ids, mid, n', 'o que soma na chance do grupo de fora (pid à frente) no nível n da masmorra mid, antes de ele decidir se desce; um número bem negativo faz ele voltar'),
    'missao.fim': ('junta', 'E, mid, pid, ja', 'efeitos a mais no evento que cumpre a missão (ja: os que já vão nele; passar a noticias.nova)'),
    'gente.ver': ('junta', 'E, pid', 'linhas do Mestre sobre a pessoa (saem com "SÓ O MESTRE, " na frente)'),
    'peca.vendida': ('junta', 'E, pid, iid, lid', 'linhas, depois de vendida a peça'),
    'peca.revendida': ('avisa', 'E, iid, lid, preco', 'a peça iid saiu da prateleira de lid para a mão de alguém do mundo (o dono novo já está na peça), por `preco` de prata'),
    'peca.feito': ('avisa', 'E, iid, que, onde', 'uma peça de fora fez um feito no mundo'),
    'vencido': ('avisa', 'E, quem, nome, que, lid', 'o que `quem` fez, DEPOIS da luta, do vencido `nome` (com id ou sem): que = "matou_rendido", "matou_caido" ou "poupou"; só a indole.destino chama (o que se fez com a luta aberta vai em S["rendido_morto"] e S["poupou"])'),
    'queda.oficina': ('avisa', 'E, pid, lid, por', 'o personagem perdeu a oficina própria de lid; por = "calote" (a semana sem pagar, na virada do dia). Quem a tira por outra porta (penhora, fogo, tomada) avisa também'),
    'contrato.recusa': ('primeiro', 'E, eu, k', 'o porquê (texto) de eu não poder assinar contrato com k, ou None; o favor e o laço, que não têm papel, não passam por aqui'),
    'ato.tranca': ('primeiro', 'E', 'o porquê (texto) de nada poder andar agora (a cela, o cativeiro), ou None; corre antes de todo ato que grava: o módulo se cala enquanto roda verbo seu'),
    'heranca': ('junta', 'E, morto, herdeiro', 'efeitos no evento da herança'),
    'morte': ('junta', 'E, pid', 'linhas, depois da morte de alguém com nome: com a luta fechada, o dia virado, ou ao gravar (aqui se pode aplicar evento próprio)'),
    'mapa.lugares': ('passa', 'L, E', 'os lugares que o mapa, a história pública e o feito das estradas contam (a 12 tira os de fora)'),
    'historia.secao': ('junta', 'E', 'as linhas de uma seção a mais da história pública, antes do que ele já ouviu'),
    'prato.recusa': ('primeiro', 'E, pid, prato', 'o porquê (texto) de o prato do dia não fazer nada a pid (a refeição comum continua), ou None'),
    'frente.anda': ('soma', 'E, fid, f', 'os passos a mais, ou a menos, que a frente fid dá nesta semana em que o dado dela passou (o de sempre é 1; com -1 ela fica onde está)'),
    'ceu.tempo': ('passa', 'q, E, z, t', 'o tempo da terra z no bloco t (chuva, vento, neblina, calor, limpo, lama): só olha, não grava'),
    'capital': ('passa', 'lid, E', 'a capital de Belogar'),
}
_REG = {}; _PRONTO = None


def em(ponto, ordem=50):
    """pendura a função no ponto"""
    if ponto not in PONTOS: raise KeyError(f'ponto desconhecido: {ponto} (a lista está em ganchos.PONTOS)')
    def deco(fn):
        if fn.__module__ == '__main__' and any((os.path.basename(fn.__code__.co_filename)[:-3] + '_').startswith(m + '_') for m in MODULOS): return fn      # (variedade) `python3 terras.py`: o arquivo rodado é uma cópia; quem se pendura é o módulo importado, uma vez só
        chave = (fn.__module__, fn.__qualname__)
        L = [x for x in _REG.get(ponto, []) if (x[1].__module__, x[1].__qualname__) != chave]      # o módulo relido troca a função, não a repete
        nome = fn.__module__; n = MODULOS.index(nome) if nome in MODULOS else len(MODULOS)
        L.append(((ordem, n, nome, fn.__code__.co_firstlineno), fn)); L.sort(key=lambda x: x[0]); _REG[ponto] = L
        return fn
    return deco


def carrega():
    """importa os módulos da variedade que existem (uma vez)"""
    global _PRONTO
    if _PRONTO is not None: return
    _PRONTO = []                                         # antes do laço: um módulo que chama um ponto ao ser importado não entra em círculo
    for nome in MODULOS:
        try: _PRONTO.append(importlib.import_module(nome))
        except ModuleNotFoundError as e:
            if e.name != nome: raise


def _de(ponto):
    if _PRONTO is None: carrega()
    L = _REG.get(ponto)
    if L is None and ponto not in PONTOS: raise KeyError(f'ponto desconhecido: {ponto}')
    return L or ()


def vale(E):
    """este mundo já recebeu a etapa da variedade?"""
    return isinstance(E, dict) and ((E.get('mundo') or {}).get('oculto') or {}).get(MARCO) is not None


BANCO = dict(relogio=dict(semente=1, dia=1, bloco=0), lugares={}, gente={}, itens=dict(itens={}, obras={}), mundo=dict(oculto={MARCO: 1}))      # o mundo das lutas sem mundo (luta.nova(var=True) numa prova)
_LIGADO = [False]                                        # os módulos estão com as coisas deles postas nas tabelas do motor?


def registra(E):
    """chama o `registra(E)` dos módulos da etapa: no mundo com o marco, e no primeiro mundo sem ele que se abre depois (para tirarem o que puseram). Processo que só abriu mundo velho não chama ninguém"""
    if not vale(E) and not _LIGADO[0]: return
    carrega(); _LIGADO[0] = vale(E)
    for f in [getattr(sys.modules.get(n), 'registra', None) for n in MODULOS]:
        if f: f(E)


def registra_banco():
    """(luta.nova, com var=True) a luta sem mundo nenhum aberto, ou aberta depois de um mundo velho: as coisas dos módulos entram nas tabelas; com um mundo da etapa aberto, já estão"""
    if not _LIGADO[0]: registra(BANCO)


def viva(E):
    """o mundo tem a etapa E algum módulo dela já se pendurou: o que o motor escreve a mais no save SÓ para os módulos lerem (núcleo de quem, quem abateu) espera por isto"""
    if _PRONTO is None: carrega()
    return vale(E) and any(_REG.values())


def _cala(a):
    """o ponto que recebe o mundo cala no mundo que ainda não recebeu a etapa (o estado se conhece pelas chaves relogio e gente)"""
    return any(isinstance(x, dict) and 'relogio' in x and 'gente' in x and not vale(x) for x in a[:2])


def ha(ponto): return bool(_de(ponto))


def soma(ponto, *a, **k):
    L = _de(ponto)
    if not L or _cala(a): return 0
    return sum(fn(*a, **k) or 0 for _, fn in L)


def cada(ponto, *a, **k):
    """os números de um ponto `soma`, um por um e sem os zeros: para a conta em que o que tira não se mistura com o que põe (a venda)"""
    L = _de(ponto)
    if not L or _cala(a): return []
    return [n for n in (fn(*a, **k) for _, fn in L) if n]


def passa(ponto, v, *a, **k):
    L = _de(ponto)
    if not L or _cala((v,) + a): return v
    for _, fn in L:
        n = fn(v, *a, **k)
        if n is not None: v = n
    return v


def junta(ponto, *a, **k):
    L = _de(ponto); out = []
    if not L or _cala(a): return out
    for _, fn in L:
        n = fn(*a, **k)
        if n is None or n == '': continue
        if isinstance(n, (list, tuple)): out += list(n)
        else: out.append(n)
    return out


def de_lado(S, f):
    """uma cópia da luta e do mesmo lutador nela: para a tela que precisa preparar algo antes do luta.abre sem mexer na luta de verdade (olhar não muda nada)"""
    import copy
    i = next((i for i, x in enumerate(S['L']) if x is f), None); c = copy.deepcopy(S)
    return c, c['L'][i] if i is not None else copy.deepcopy(f)


def primeiro(ponto, *a, **k):
    L = _de(ponto)
    if not L or _cala(a): return None
    for _, fn in L:
        n = fn(*a, **k)
        if n is not None: return n
    return None


def algum(ponto, *a, **k):
    L = _de(ponto)
    if not L or _cala(a): return False
    return any(fn(*a, **k) for _, fn in L)


def avisa(ponto, *a, **k):
    L = _de(ponto)
    if not L or _cala(a): return
    for _, fn in L: fn(*a, **k)


# ---------- a tela ----------
def limpa(txt):
    """(variedade) a frase que vai aos olhos do jogador, sem a chave nem o nome da matéria que ele só conhece pela cara (materiais.so_a_cara)"""
    if not isinstance(txt, str) or not ('-' in txt or ':' in txt): return txt
    import estado; f = getattr(estado.da_etapa('materiais'), 'so_a_cara', None); return f(txt) if f else txt


class _Tela:
    """(variedade) a saída do comando, com cada escrita passada por `limpa`"""
    def __init__(self, de): self._de = de
    def write(self, t): return self._de.write(limpa(t))
    def __getattr__(self, k): return getattr(self._de, k)


def na_tela(main):
    """(variedade) o `main` de um comando: tudo o que ele imprime, e a frase com que recusa, passam por uma função só (`limpa`) antes de chegar ao jogador. Quem escreve a frase continua a usar
    estado.nome_bem; isto é a rede de baixo, para a frase velha que ecoa a chave"""
    import functools
    @functools.wraps(main)
    def g(*a, **k):
        de = sys.stdout; sys.stdout = _Tela(de)
        try: return main(*a, **k)
        except SystemExit as x: x.code = limpa(x.code); x.args = (x.code,); raise
        finally: sys.stdout = de
    return g


def tela_inteira():
    """(variedade) a mesma rede, para o processo inteiro: a primeira linha de quem é chamado na linha de comando (há comando que fala fora do `main`, e a recusa vai para o stderr)"""
    if not isinstance(sys.stdout, _Tela): sys.stdout = _Tela(sys.stdout); sys.stderr = _Tela(sys.stderr)


if __name__ == '__main__':
    import ganchos as G                                  # o quadro de verdade é o do módulo importado, não o do __main__
    if len(sys.argv) > 1: sys.exit('uso: python3 ganchos.py (sem palavra nenhuma: lista os pontos)')
    G.carrega()
    for p, (jeito, entra, sai) in G.PONTOS.items():
        print(f'{p} · {jeito}({entra}) → {sai}'); [print(f'    {fn.__module__}.{fn.__qualname__}') for _, fn in G._REG.get(p, [])]
