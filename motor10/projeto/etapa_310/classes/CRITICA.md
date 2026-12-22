# A CRÍTICA DAS ÚNICAS

Lidos inteiros: `comuns.json` (68), `altas.json` (132) e `cruzadas.json` (122 pares, 598 trios por regra). São 322 habilidades escritas: 220 de ordem, 31 de reação, 71 passivas.
Os três foram consertados no lugar. Os originais estão em `../crit/`, com os scripts que fizeram a troca (`aplica*.py`; não rodar de novo depois de mexer nos JSON: eles partem dos originais).

**Conferido por script** (`confere.py`, `confere2.py`, `resumo.py`): os três abrem; as 940 classes do catálogo da semente 5 têm a sua (787 pela própria chave ou pela lista de trios, 153 `S:` pelo feito + o caminho); nenhuma chave repetida entre os três nem com HABILIDADES; toda função citada em `como` existe; todo degrau tem número e a Plena sempre difere da Firmada.
**Não medido**: nenhum número de força passou por luta simulada nem por prova de mercado. As contas de prata abaixo são de mesa, com os preços das tabelas.

## O que mudou, e por quê

### Furos (a loja, a forja, a prata)

- **gota_forte**: 4 doses Comuns (26 na loja) viravam 1 Incomum que vende por até 28,8, e 4 Incomuns (158) uma Rara que vende por 172: lucro sem risco. Com 6 / 5 / 5 doses, custa 33 e 198: perde em prata, como o texto promete
- **quem_da_mais**: o lance ia a 0,9 / 1,1 / 1,25 do valor: a espada Rara (vale 1.080, custa 809 de matéria na loja) virava mina. Agora 0,65 / 0,72 / 0,80: acima do teto da loja (0,60), abaixo do valor
- **brasa_na_cinza**: facas baratas eram mina de dados altos para a obra cara (+10 a +16 na soma, e um 20 de graça na Plena; as irmãs dão +3 a +10). Agora a brasa só passa entre obras da mesma categoria (uma acima na Plena), vale no máximo 18 e nunca é um 20
- **dois_pesos**: a Plena furava o teto da loja (60 → 65%): saiu; o salto da Plena são 3 negócios por semana e o 24 para notar
- **troca_no_toco**: "três viram uma da categoria de cima" fazia uma Rara por noite de três Incomuns (59 viram até 86 de prata, e a Rara é pouca de propósito): só de Comum para Incomum
- **sumo_do_dia**: duas doses a mais numa leva Rara eram ~300 de prata a cada 2 dias: a dose a mais só vale até a Incomum
- **raiz_que_grita**: 2 unidades por dia com 65% de subir de categoria davam ~100 de prata por dia (o soldo é 18): 1 unidade, 60%, e a Plena ganha um grito mais curto

### Impossível: o motor não cumpria

- **escama_solta**: "a proteção não conta": luta.py nunca deixa a proteção abaixo de um terço (PERFURA_PISO); agora quebra 0,67, e o texto diz o número certo da Recebida (1,25)
- **desafio, runa_arrancada, quem_da_mais, ponto_mole**: estado de 4 rodadas no inimigo: o motor corta em 3 (PRAZO_MAX). O salto da Plena fica nos outros números (no Desafio, +2 no acerto)
- **vale_cinco**: o número `frente_recua_estacao` não estava no texto nem tem gancho na luta: saiu
- **os três arquivos**: o MESMO nome dizia coisas opostas: `folego: 2` era preço em altas e devolução em cruzadas; `mana` igual; `raio`/`casas`, `mais`/`dano`/`vezes`/`dano_vezes`, `atordoa`/`carga_cabeca`, `rodadas`/`turnos`... Um executor só leria errado. Um vocabulário só (a tabela está em `cruzadas.vocabulario`)
- **quem_da_mais, gota_forte, palmo_a_mais, palavra_engolida, promessa_de_estrada, avesso (luta)**: gastavam ação ou escolha do jogador sem ter ordem escrita: ganharam `fazer cabeca|vapor|amarga|engole|responso|couro`
- **barriga_vazia, runa_volta, ps_marca_vista, runa_arrancada**: o `como` citava nomes que não existem (corpo.fome, encanto.por, magia.usar): trocados pelos que existem
- **golpe_mestre, escama_solta, ferro_partido, lua_costas**: prometiam 1,5 a 2 vezes o dano com a chave que entra no grupo TÉCNICA, que corta em +40%: o motor comeria metade da promessa. Ganharam a chave `vezes` (fora da TÉCNICA, dentro do teto da pilha). O executor tem de aplicá-la assim

### Repetição

- **meio_pedagio**: estava escrita duas vezes (comuns e altas) com os mesmos números; fica só a de comuns, com `tambem: [medianeiro]`
- **olho_pele / pele_sem_furo**: a chave velha era disputada: o Osseiro fica com olho_pele, o Curtidor com pele_sem_furo (passivas_de tem de trocar SÓ no Curtidor)
- **brasa_na_cinza (luta)**: "o próximo golpe tira 20 a 40% menos" aparecia em cinco (Riscador, Curtidor, Temperador, tala, forro): o Temperador ganha a Cinza Fria (apaga fogo)
- **tala_de_ferro (luta)**: era o mesmo "leva menos" do Forro de Carne: agora é guarda contra um homem só
- **semente_guardada (luta)**: era o laço da Cova de Lobo com outro nome (casa armada que prende)
- **pecado_contado (luta)**: tinha os dois efeitos da Letra Miúda (acerta pior e treme): ficou com a coragem, e a Plena tira a reação
- **febre_na_pedra (luta)**: era igual à baforada do Veneno com Dono
- **volta_ao_fogo (luta)**: era "o alvo acerta pior", como o Copo Batizado e a Pele do Bando: a escória agora queima
- **regra_trio (remate solto)**: a ordem era a palavra do remate (`fazer voto`, `fazer raiz`, `fazer ponta`): batia em ordem que já existe (o Golpe de Voto) e na do próprio par (coleta+comércio+verde). Agora é sempre `fazer remate`
- **sumo_do_dia (luta)**: era igual ao de Ainda com Orvalho e ao da Raiz Amarga (erva por 3 a 5 de fôlego): agora o sumo defende do veneno
- **moeda_de_esmola (luta)**: era a Moeda no Chão do Fiado (prata, Vontade, perde a ação): agora o homem abre a guarda, e quem aproveita são os seus
- **paga_quando_sarar (luta)**: rendia como a Jura que Prende: agora quem se rende sai dali devendo um favor (o rendido vira gente do livro, não só um a menos)

### Forte ou fraca demais

- **sinete**: 15 / 20 / 25 pontos: a loja paga de 40 a 60% do valor, logo o que passa de 20 nunca chega; 10 / 15 / 20
- **nome_temido**: 20 na Recebida era pior do que os 22 fixos de hoje: 22 / 23 / 24
- **talho_despedida, fio_ultima_hora, corta_fivela, faro_sangue, foice_baixa, roupa_de_espinho e mais 19**: 25 pares de luta entravam com 1,3 a 3,4 pontos (o piso da Rara é 5): cada degrau recebeu os números do seguinte, e o efeito que só existe na Plena continua só na Plena
- **acerto_de_contas, nome_na_seta**: a Plena parava em 4,2 e 4,5 pontos: dois usos na Plena, em homens diferentes

### Nomes

- **forro_de_carne**: era "a Pele Empenhada": a uma letra de "a Pele Emprestada" (laço do verde)
- **volta_ao_fogo**: era "o Ferro que Volta": colado na Arte "o Martelo que Volta" (e havia oito nomes com "Ferro")
- **seta_rancorosa**: era "a Seta que Lembra": a passiva "a Pedra que Lembra", que fica, já usa a frase
- **quanto_te_pagam**: era "a Bolsa no Chão": "a Linha no Chão", "o Prego no Chão" e "a Moeda no Chão" já existem; a fala diz mais do que o chão

### Língua

- **toma_ferro, hoje_nao, de_pe, ja_morri, uma_vez**: palavras de ordem coladas (ferro_mao, hojenao, depe, jamorri, umavez) viraram toma, hoje, levanta, morri, uma_vez
- **cara_na_multidao, boca_de_praca, dose_medida, pele_sem_furo, o_posto, primeiro_talho e mais 4**: o parêntese "Hoje..." era recado ao programador e sairia na mesa: foi para o campo `nota`
- **cara_briga, cara_na_multidao, boca_de_praca, mao_bolso, mao_correia, mao_vila e mais 15**: o texto prometia um número fixo (+2, 5 pontos, 7 por bloco) e os números variam com o degrau: agora o texto diz os três

### Vocabulário

- **fio_assentado, runa_brasa, brecha, vigilia_brasa, molde, encomenda_rei e mais 20**: o uso pequeno na luta só existia em prosa: ganhou `luta_numeros`, como nas cruzadas (texto sem número é texto morto)
- **os três arquivos**: segunda leva: mais de 45 chaves que só uma habilidade usava viraram chave que o executor já tem (a tabela está em `cruzadas.vocabulario.apelidos`)
- **as reações e os usos sem ordem**: `gatilho_id` / `gatilho_luta`: o gatilho em prosa ganhou um nome de lista fechada (20), para o executor não ter de ler português

## O que ficou em dúvida

- **Força dos pares.** Pela estimativa dos autores, parte dos pares ainda entra abaixo do piso da Rara (cerca de 3,4 a 4,9 pontos, o piso é 5), e os trios vão de 3,5 a 13,5 contra a faixa de 10 a 20 da Épica. Subi 25 pares; o resto só a prova de classes decide.
- **Plenas fortes para medir primeiro:** `ja_morri`, `cuspir_brasa`, `acende_tudo`, `chamar_fera`, `golpe_fera`, `golpe_torneio`, `quantos_faltam`, `eu_jurei`, `vale_cinco`.
- **`vezes` é regra nova.** O Golpe do Mestre, a Escama Solta, o Ferro Partido Corta e as costas da lua multiplicam o golpe fora da TÉCNICA. Se o coordenador preferir manter tudo dentro dos +40%, os quatro têm de baixar no texto também.
- **Os dados na mesa.** `ultima_martelada`, `avesso`, `ferro_com_sede` e `brasa_na_cinza` só existem se a forja parar com os dados à vista antes de gravar a peça. Quem integra a forja de quatro partes tem de prever essa parada.
- **A carga na luta.** `estado.lutador` precisa levar erva, remédio, couro, poção, flecha e água benta, porque `materia_custa` gasta da carga no meio da briga.
- **Prova de mercado:** `mae_do_vinagre`, `semente_guardada`, `volta_ao_fogo` e `quem_da_mais` precisam de uma simulação de estação inteira. Na conta de mesa não viram mina.
- **`quebra_dedo`** depende de a decisão do inimigo (`_decide`) deixá-lo trocar de arma quando perde a sua.
- **`primeiro_talho`** lê `f['classe_bateu']`, que nenhum lugar do código grava hoje.
- **`resiste_cabeca` e `resiste_animo`** perderam o acento, e o código usa `resiste_cabeça` e `resiste_ânimo`: precisa de um apelido na entrada.
- **`quarto`** é a quarta parte da forja (o ACASO ou a PACIÊNCIA). O contrato usa `quarto=acaso|paciencia` para escolhê-la, mas `capricho=acaso` para caprichar nela: o executor tem de aceitar os dois nomes.
- **Passivas com o mesmo efeito** ficaram: o Chá de Cama e a Mão Firme (repouso), a família das resistências, os +N de fala e de preço. São a segunda habilidade da classe, já estão no motor, e trocá-las mexe no save.
- **A mesma palavra em classes diferentes** (`jura`, `nome`, `pele`, `cinza` e outras) fica, porque quem lê a palavra é a classe de quem age. Se um dia alguém tiver duas classes, o executor tem de perguntar qual.
- **Quem perde o +1 da mão dupla:** três pessoas do save, se a passiva for trocada como está escrito.

## RESUMO DO MOTOR

Eram 602 chaves de número, 414 de uma habilidade só. São 416, 227 de uma só. 169 das 322 habilidades rodam só com chaves partilhadas. O vocabulário está em `cruzadas.json` → `vocabulario`: `preco`, `limite`, `luta`, `fora`, `gatilhos`, `regras` (as gerais) e `apelidos` (nome velho → novo).

Onde ler: `numeros` é a única; `luta_numeros` é o uso pequeno na luta. `palavra` e `palavra_luta` são a palavra depois de `fazer`. `opcoes` guarda o que a ordem escolhe. Um número por degrau: recebida, firmada, plena.

### Regras gerais que o executor aplica sozinho

- UM dado só se rola de novo uma vez: capricho, selo e única não se somam no mesmo dado.
- A única não passa dos tetos do motor: TÉCNICA +40%, fixos +8, couraça 75%, proteção nunca abaixo de um terço, estado no inimigo até 3 turnos, 1 turno perdido em cada 3, cura até metade do PV por dia.
- Preço a mais é sempre DENTRO do teto da loja (80% dos bens, 60% das peças) e da bolsa dela; dois bônus de preço não se somam: vale o maior.
- `usos` anda sempre com `por`. O que está em `luta_numeros` é outro limite: por luta, a não ser que diga outra coisa.
- A palavra da ordem é lida pela classe de QUEM age: duas classes podem usar a mesma palavra; duas habilidades da mesma classe nunca a repetem. A ordem de fora e o uso pequeno da luta da MESMA habilidade podem ter a mesma palavra: o que separa é estar ou não na luta, e o alvo.
- O preço se paga ao dar a ordem, a não ser que o texto diga "só se o golpe acertou".
- PV pago em preço não volta na luta e pode deixar em 1, nunca matar, salvo quando o texto diz.
- O teto de 3 turnos é do ESTADO posto num inimigo. O lugar armado (a linha no chão, a cerca, as estacas), a montaria e a postura dele mesmo podem durar mais: quem sai do lugar sai do efeito.

### Gatilhos (lista fechada)

| gatilho | quantas | quando |
|---|---|---|
| `levei_golpe` | 11 | um golpe o acertou (a nota diz se tem de ferir ou derrubar) |
| `inimigo_chega` | 6 | um inimigo entra no alcance ou cola |
| `inimigo_lanca` | 5 | um inimigo lança |
| `inimigo_golpeia` | 4 | um inimigo vai golpear |
| `falhou_a_coragem` | 4 | ele ou um dos seus falhou na coragem |
| `primeiro_golpe` | 3 | o primeiro golpe dele na luta |
| `luta_comeca` | 3 | a luta abre |
| `aliado_caiu` | 3 | um aliado caiu, ou cairia |
| `inimigo_recua` | 2 | um inimigo recua ou foge |
| `sempre_no_lugar` | 2 | vale enquanto o lugar é aquele |
| `errei` | 2 | o golpe dele errou |
| `acaso_do_ermo` | 1 | o acaso traz um bicho |
| `falhou_o_teste` | 1 | falhou num teste de manha |
| `acertei` | 1 | o golpe dele acertou |
| `sempre_contra_o_marcado` | 1 | vale contra o marcado |
| `eu_cai` | 1 | o PV dele acabou |
| `armadilha` | 1 | uma armadilha disparou |
| `rodada_vira` | 1 | começa outra rodada |
| `derrubei` | 1 | ele derrubou alguém |
| `erraram_em_mim` | 1 | um inimigo o atacou e errou |

Sem gatilho, a única roda pela ordem do jogador, ou vale sempre (passiva).

### Preços

| chave | quantas | o que faz |
|---|---|---|
| `acao` | 155 | ações do turno que gasta (0: nenhuma; 2: o turno inteiro) |
| `folego_custa` | 56 | fôlego que paga |
| `mana_custa` | 55 | Mana que paga |
| `materia_custa` | 45 | o que sai da carga: {matéria: unidades} |
| `blocos` | 29 | blocos de 4 horas que gasta |
| `pv` | 24 | fração do PV máximo que paga (negativo); a cura da luta não a devolve |
| `cansaco` | 16 | cansaço a mais (negativo: a menos) |
| `reacao` | 10 | gasta a reação |
| `divida` | 9 | dívida (pacto) que contrai |
| `durabilidade` | 8 | durabilidade da peça dele (negativo gasta, positivo devolve) |
| `opiniao_se_percebe` | 5 | opinião de quem percebe |
| `prata` | 5 | prata que sai da bolsa dele |
| `blocos_mais` | 4 | blocos a mais na obra ou na saída |
| `opiniao_falha` | 4 | opinião se não cumpre |
| `sono` | 4 | sono a mais |
| `voce_preso` | 4 | ele também não anda enquanto dura |
| `dias_perde` | 3 | dias sem a única se quebra a palavra |
| `opiniao_se_quebra` | 3 | opinião se quebra o trato (ou se a peça quebra) |
| `durabilidade_vezes` | 2 | a durabilidade da peça atingida fica × isto |
| `exposto_se_quebra` | 2 | rodadas exposto se quebra a palavra ou recua |
| `folego_cada` | 2 | fôlego que paga por pessoa que o efeito pega |
| `preco_vezes` | 2 | o preço de sempre × isto |
| `pv_custa_alvo` | 2 | fração do PV que o outro (o aliado, ou o alvo) paga |

### Limites

| chave | quantas | o que faz |
|---|---|---|
| `usos` | 262 | quantas vezes (sempre com `por`) |
| `por` | 252 | por quê: luta, rodada, uso (da única a que se prende), dia, noite, saida, viagem, semana, estacao, obra, lugar, masmorra, pessoa por dia, dono, ser, peça, ferida, carcaça, fechadura, vida, de cada vez (quantas podem estar vivas ao mesmo tempo) |
| `turnos` | 82 | por quantos turnos (estado no inimigo: nunca mais de 3) |
| `casas` | 74 | até quantas casas (o alcance e o raio são a mesma chave) |
| `dias` | 19 | por quantos dias vale |
| `grau_max` | 16 | o grau mais alto do feitiço que serve |
| `vale_para` | 16 | para quem vale, quando não é só ele |
| `pessoas` | 12 | quantas pessoas |
| `alvos` | 10 | quantos alvos |
| `categoria_teto` | 8 | a categoria mais alta que serve (1 Comum a 4 Épica) |
| `guarda` | 6 | quantos golpes, gotas, dados ou caídos guarda |
| `pv_abaixo` | 6 | só em quem tem esta fração do PV, ou menos |
| `a_cada_dias` | 4 | uma vez a cada tantos dias |

`por` em número de usos: luta 135, dia 44, obra 19, uso 17, saida 15, de cada vez 7, noite 6, semana 5, rodada 4, viagem 3, estacao 3, lugar 2, carcaça 2, pessoa por dia 1, peça 1, ser 1, vida 1, masmorra 1, ferida 1, fechadura 1, dono 1.

### Efeitos na luta

| chave | quantas | o que faz |
|---|---|---|
| `acerto` | 41 | acerto a mais naquele golpe |
| `dano` | 35 | o golpe vale tantas vezes (1,05 = 5% a mais; o que passa de 1 entra no grupo TÉCNICA, teto +40%) |
| `golpe_livre` | 20 | um golpe livre que vale tantas vezes |
| `teste` | 20 | com que atributo se rola contra `cd` |
| `cd` | 19 | o alvo rola contra isto; passou, nada pega |
| `defesa` | 18 | Defesa a mais (ou a menos) dele |
| `acerto_alvo` | 17 | o que o alvo perde no acerto |
| `sangra` | 17 | filete: [fração do golpe, rodadas] |
| `coragem` | 16 | coragem a mais |
| `resist` | 15 | resistência a mais |
| `derruba` | 13 | carga nas pernas (barra cheia: chão) |
| `anda_menos` | 12 | casas a menos por ação |
| `familia` | 12 | a que família de carga ou mal (cabeça, pernas, sangue, ânimo, exposto, mana, veneno, fogo) |
| `folego` | 12 | fôlego de volta |
| `fecha_filete` | 11 | quantos filetes fecha |
| `medo` | 11 | testa a coragem contra isto |
| `queima` | 11 | filete de fogo: [fração, rodadas] |
| `conta` | 10 | o que se conta (golpe, caído, colado, casa, rodada) |
| `prende` | 10 | turnos preso: não anda |
| `reduz` | 10 | fração a menos daquele golpe |
| `golpes` | 9 | por quantos golpes vale |
| `atordoa` | 7 | carga na cabeça (barra cheia: perde o turno) |
| `cura_pct` | 7 | PV de volta, fração do máximo, dentro do teto do dia |
| `opcoes` | 7 | o que a palavra da ordem escolhe: {opção: efeitos} |
| `sem_reacao` | 7 | o alvo não tem reação contra este golpe |
| `tira_acao` | 7 | o alvo perde 1 ação |
| `acerto1` | 6 | acerto a mais no primeiro golpe da luta |
| `folego_tira` | 6 | fôlego que o alvo perde |
| `pega_os_seus` | 6 | não escolhe: aliado na área também leva |
| `protecao_alvo` | 6 | fração a menos de proteção do alvo |
| `coragem_alvo` | 5 | o que o alvo perde na coragem |
| `escuro_pena` | 5 | a pena do escuro para ele × isto |
| `exposto` | 5 | rodadas em que o alvo fica exposto |
| `morte_mais` | 5 | a mais no dado da morte do caído |
| `para` | 5 | o alvo perde o resto do passo |
| `quebra` | 5 | a fração da proteção que o golpe ignora (nunca abaixo de um terço: PERFURA_PISO) |
| `rende_cd` | 5 | testa a coragem contra isto ou se rende |
| `sem_golpe_livre` | 5 | ao andar assim não leva golpe livre |
| `silencia` | 5 | turnos sem lançar |
| `acerto_depois` | 4 | acerto a mais no próximo golpe nele |
| `acerto_do_aliado` | 4 | acerto a mais do aliado escolhido |
| `acoes_mais` | 4 | ações a mais no turno |
| `afasta` | 4 | empurra tantas casas |
| `anda` | 4 | anda até tantas casas junto |
| `conta_benta` | 4 | a arma conta como prata benta |
| `costas` | 4 | vale como golpe pelas costas |
| `critico_em` | 4 | o crítico abre neste número |
| `dano_por_conta` | 4 | dano a mais por coisa contada |
| `defesa_alvo` | 4 | o que o alvo perde na Defesa |
| `mana` | 4 | Mana de volta |
| `nao_o_golpeia` | 4 | o alvo não o golpeia (até ser ferido por ele) |
| `sem_deslocar` | 4 | não é empurrado, puxado nem derrubado por golpe comum |
| `troca_livre` | 4 | troca de arma ou de lugar com o aliado sem gastar ação |
| `vezes` | 4 | o golpe inteiro vale tantas vezes, FORA do grupo TÉCNICA (só golpe raro, 1 ou 2 por luta; o teto é o da pilha, 7 vezes o golpe de hoje) |
| `acerto_por_conta` | 3 | acerto a mais por coisa contada |
| `acerto_teto` | 3 | o teto disso |
| `cobertura` | 3 | Defesa a mais de quem está atrás, contra tiro |
| `cura_do_dano` | 3 | fração do dano do golpe que volta em PV |
| `dado` | 3 | dados de dano a mais (ou o dano, se não é golpe) |
| `dano_raio` | 3 | dano de magia: tantas vezes o golpe da arma dele, contra a Firmeza e não contra a armadura |
| `dano_teto` | 3 | o teto disso |
| `divide` | 3 | fração do dano do aliado que cai nele |
| `firmeza` | 3 | Firmeza a mais |
| `grau_mais` | 3 | o feitiço sai tantos graus acima |
| `grave_vira_leve` | 3 | a ferida grave vira leve |
| `levanta_pct` | 3 | levanta com esta fração do PV |
| `linha` | 3 | quantas casas em linha, contando a do alvo |
| `mana_menos` | 3 | Mana a menos no custo |
| `medo_desce` | 3 | degraus de medo que saem (acuado, abalado, firme) |
| `nao_se_esconde` | 3 | não some nem se esconde dele |
| `recua` | 3 | ele sai tantas casas |
| `segundo_alvo` | 3 | a fração do golpe, do feitiço ou da poção que pega o segundo, colado no primeiro |
| `sem_folego` | 3 | não toma fôlego enquanto dura |
| `acerto_malditos` | 2 | o que morto, espírito e maldito perdem no acerto |
| `apaga_fogo` | 2 | fecha os filetes de fogo |
| `ate` | 2 | até quando |
| `atravessa` | 2 | passa por cima de inimigos |
| `conjuracao` | 2 | a mais na Conjuração contra a Firmeza do alvo |
| `cura_vale` | 2 | a poção vale tantas vezes |
| `dano_quem_passa` | 2 | quem entra ou sai da casa leva tantas vezes o golpe da arma |
| `de_pe` | 2 | levanta na hora, sem gastar ação |
| `defesa_contra` | 2 | Defesa a mais só contra o alvo |
| `defesa_de_longe` | 2 | Defesa a mais só contra tiro e arremesso |
| `defesa_do_aliado` | 2 | Defesa a mais do aliado |
| `defesa_por_conta` | 2 | Defesa a mais por coisa contada |
| `defesa_teto` | 2 | o teto disso |
| `devolve` | 2 | fração do que veio que ele devolve |
| `doenca_dois_dados` | 2 | contra doença rola dois dados e fica com o melhor |
| `durabilidade_alvo` | 2 | durabilidade da arma do alvo |
| `escuro` | 2 | a luz se apaga na casa e em volta |
| `filete_mais` | 2 | rodadas a mais do filete |
| `filete_menos` | 2 | rodadas a menos do filete |
| `folego_tira_por_turno` | 2 | fôlego que perde por turno |
| `ignora_cobertura` | 2 | cobertura e corpo no meio não contam |
| `leva_aliado` | 2 | um aliado colado vai junto |
| `levanta` | 2 | levanta o caído |
| `mana_em_pv` | 2 | fração da Mana que falta paga em PV |
| `pecas_dormem` | 2 | turnos em que o encanto das peças dele não vale |
| `perde_canalizado` | 2 | o feitiço que ele segurava se perde |
| `perigo` | 2 | o que atrai (o perigo da cena sobe) |
| `puxa` | 2 | puxa tantas casas |
| `quem_bate` | 2 | os efeitos em quem o golpeia de perto |
| `recolhe_livre` | 2 | apanha a arma ao passar, sem ação |
| `reduz_feitico` | 2 | fração a menos daquele feitiço |
| `sem_escudo` | 2 | turnos sem o escudo |
| `sem_flanco` | 2 | estar cercado não tira Defesa |
| `sem_surpresa` | 2 | não é pego de surpresa |
| `seu_passo` | 2 | o passo dele enquanto dura |
| `veneno_recua` | 2 | rodadas a menos do veneno que corre |
| `veneno_vezes` | 2 | o veneno da lâmina tira tantas vezes por rodada |

### Efeitos fora da luta

| chave | quantas | o que faz |
|---|---|---|
| `soma` | 24 | a mais no teste (2d20 + atributo), da fala, da manha ou do ofício |
| `paga_em_cansaco` | 21 | que fração do preço em Mana pode ser paga em cansaço, 1 por 1 |
| `rola_de_novo` | 13 | dados que rola de novo (vale o novo, salvo `fica_melhor`). UM dado já rolado de novo (pelo capricho, pelo selo, por outra única) não rola outra vez |
| `parte` | 12 | a parte da obra: materia, processo, tecnica, quarto (o ACASO ou a PACIÊNCIA, o que a obra escolheu) |
| `repouso_dias` | 12 | dias de repouso a mais |
| `preco` | 11 | fração a mais na parte que a casa paga (dentro do teto da casa e da bolsa dela) |
| `prumo` | 11 | prumo a mais |
| `verdades` | 10 | verdades que o Mestre dá |
| `le` | 9 | o que lê à vista, sem teste |
| `opiniao` | 9 | opinião de quem recebeu |
| `rastro` | 9 | a mais (ou a menos) no rastro |
| `soma_parte` | 9 | a mais em UMA das quatro partes da obra |
| `chance` | 8 | chance (um dado de verdade) do que `chance_de` diz |
| `chance_de` | 8 | o que o dado decide |
| `unidades` | 8 | quantas unidades |
| `encontro` | 7 | a chance de encontro muda nesta fração (−0,3 = três décimos a menos) |
| `coleta_mais` | 6 | unidades a mais no bloco |
| `pecas` | 6 | quantas peças |
| `materia_mais` | 5 | unidades a mais da carcaça |
| `prazo_dias` | 5 | em quantos dias vence |
| `solturas_mais` | 5 | solturas a mais por dia |
| `escondido` | 4 | a mais no andar escondido |
| `anula_um` | 3 | um 1 naquela parte deixa de contar |
| `blocos_menos` | 3 | blocos a menos na obra |
| `maldicao_recua` | 3 | passos que a maldição recua (nunca abaixo de 1) |
| `materia_menos` | 3 | matéria que poupa (menor que 1: fração; 1 ou mais: unidades) |
| `materia_volta` | 3 | fração da matéria que volta |
| `pena_da_ferida` | 3 | a pena da ferida na luta vezes isto |
| `pv_dias` | 3 | dias em que esse PV não volta |
| `repouso_ermo` | 3 | quanto vale de repouso a noite no ermo |
| `abre` | 2 | a mais para abrir |
| `ate_prata` | 2 | até quanta prata |
| `categoria_acima` | 2 | categorias acima em que serve (ou que vêm) |
| `conserto_por_bloco` | 2 | durabilidade que cada bloco de conserto devolve |
| `dura_blocos` | 2 | blocos que dura |
| `efeitos_mais` | 2 | efeitos a mais na peça |
| `escolhe_distancia` | 2 | escolhe a distância da abertura |
| `essencia_vezes` | 2 | fração da essência que gasta |
| `falhou` | 2 | o que acontece se não pegou |
| `lances` | 2 | lances (de bolsa, ou de dado) |
| `perguntas` | 2 | perguntas de sim ou não ao Mestre |
| `sem_fartura` | 2 | a venda não conta para a fartura |
| `sem_marca` | 2 | não deixa marca |

### O que só uma habilidade usa

Ficaram porque são o próprio efeito dela, e trocá-los tiraria a única. Os de fora são quase todos uma linha no módulo do ofício (forja, viagem, manha, mercado), não um efeito do executor da luta. Se for preciso cortar trabalho, comece pelos da luta.

**Preço** (14)

- `acoes_depois` (hora_emprestada): ações a menos no turno seguinte
- `anos_de_vida` (marca_mae): anos de vida que paga
- `cansaco_por_bloco` (promessa_de_estrada): cansaço por bloco de estrada
- `cansaco_se_acaba_antes` (hora_emprestada): cansaço se a luta acaba antes de ele pagar
- `descanso_dias` (vigilia_brasa): dias até poder outra vez
- `fome` (barriga_vazia): fome a mais
- `gasta_dur_propria` (ferro_partido): fração da durabilidade da própria arma que se gasta
- `medo_se_cai` (pendao): se quem segura cai, os seus testam a coragem contra isto
- `pv_pct_fim` (ja_morri): fração do PV cobrada quando o efeito acaba (pode derrubá-lo)
- `pv_se_cai` (montar_bravo): fração do PV que perde se cai ou falha
- `pv_teto` (bebe_do_meu): até que fração do PV máximo pode dar
- `sanha_gasta` (pele_brasa): pontos da Sanha que queima
- `sanha_min` (pele_brasa): só com tantos pontos de Sanha
- `vigor` (uma_vez): o atributo que perde para sempre

**Limite** (3)

- `presas` (presa_jurada): presas juradas ao mesmo tempo
- `troca_dias` (presa_jurada): dias para trocar de alvo
- `uma_por_rodada` (passo_raio): além do `usos`, só uma vez em cada rodada

**Luta** (76)

- `acerto_alvo_por_conta` (cansar_o_urso): o que o alvo perde no acerto por coisa contada
- `acerto_bicho` (espera_javali): acerto a mais se é bicho
- `acerto_fora` (desafio): o acerto do desafiado contra outro que não ele
- `aliado_nao_atrapalha` (porta_minha): o aliado no caminho não tira acerto
- `amigo_mais` (chama_morta): coragem a mais dos seus contra este medo
- `amolece` (parentela): o alvo fica amolecido (o estado que já existe)
- `anda_menos_eu` (pele_pedida): casas a menos dele
- `anula` (licao_virada): o golpe do outro não sai
- `bicho_vira` (isca_no_frasco): turnos em que os bichos miram nele
- `cada_um_vale` (meia_dose): cada um recebe esta fração da dose
- `cai` (o_clique): falhou, vai ao chão
- `cai_a_bolsa` (corta_corda): a poção ou a bolsa cai na casa dele
- `cai_vivo` (pancada_na_nuca): se o PV acaba, cai desacordado e não morre
- `cala` (costura_em_pe): que feridas param de cobrar até o fim da luta
- `chao_arde` (odre_rebentado): turnos em que a casa arde
- `conta_encantada` (verniz_de_runa): a arma conta como encantada
- `corte_pv` (eco): o eco vale o golpe menos isto do PV dele
- `cura_a_mais` (sabor_alquimia): dado a mais na poção
- `cura_por_rodada` (cama_de_musgo): PV de volta por rodada, dentro do teto do dia
- `cura_teto` (linha_tripa): o teto da cura por uso, fração do PV
- `dano_alvo` (ferro_inimigo): fração a menos no dano do alvo
- `de_dia` (vigilia_brasa): vale também de dia
- `degrau_menos` (eco): o eco sai um degrau abaixo
- `derruba_na_conta` (cansar_o_urso): na contagem tal, a barra das pernas enche
- `desarma` (quebra_dedo): a arma do alvo cai (apanhar custa 1 ação)
- `devolve_mana` (palavra_engolida): fração da Mana gasta que volta
- `dorme` (runa_arrancada): o que dorme na arma do alvo
- `erra_vizinho` (venham_todos): quem erra feio acerta o vizinho
- `espera` (escama_solta): turnos entre olhar e bater
- `espera_dias` (nome_na_seta): dias que a flecha espera se o alvo fugiu
- `fecha_veneno` (emplastro_mascado): tira o veneno até esta categoria
- `firmeza_alvo` (tinta_de_raiz): Firmeza do alvo a menos
- `fogo_nele` (cuspir_brasa): rodadas de fogo em quem bateu
- `folego_por_golpe` (chama_reino): fôlego de volta a cada golpe que acerta
- `fome_limiar` (barriga_vazia): passos de fome a mais antes da pena
- `forca` (runa_volta): a segunda soltura vale × isto
- `fresta` (recarga_muralha): o acerto da mira na fresta
- `larga_arma` (lanca_sem_volta): a arma fica na casa do alvo
- `longe` (ps_tiro_olho): alcance a mais
- `maldito_sempre` (corte_penitencia): o maldito sangra mesmo parado
- `mana_a_mais` (runa_que_pega): quem lança dali gasta tanto a mais
- `mana_tira` (cegar_a_runa): Mana que o alvo perde
- `manda` (montar_bravo): a fera montada bate em quem ele mandar
- `medo_ate` (medo_para): o medo nunca passa deste degrau
- `muda_dias` (acende_tudo): dias em que a peça fica muda depois
- `nao_ergue` (golpe_fenda): o morto que cai não se levanta mais
- `paga` (nome_no_caderno): fração do dano que o nomeado paga
- `paga_rito` (gotas): a gota paga o próximo rito
- `parte_nua` (marca_ser): sabe onde a carne não tem casco
- `passa_estados` (ja_tive): quantos males dele passam ao alvo
- `pavor_dois_dados` (parentela): o alvo testa o medo com dois dados e fica com o pior
- `pecas_min` (parentela): só com tantas peças do mesmo bicho
- `pega` (por_cima_de_mim): o que ele chama para si (golpe, tiro, feitiço)
- `por_tema` (golpe_mestre): o efeito é o do caminho do mestre
- `protecao` (rebite_dobrado): fração a mais de proteção
- `pula` (faro_sangue): caiu o marcado, a marca passa a outro que sangre
- `punho_vale` (mao_goela): o punho vale por arma leve
- `pv_de` (chamar_fera): o PV do bicho chamado, fração do comum
- `quebra_vira_acuado` (pendao): quem ia debandar só fica acuado
- `queda_dano` (chao_devolve): o dano de queda × isto
- `recargas` (recarga_muralha): recargas sem ação
- `resiste_apagar` (nome_fica): resiste a tantas quebras de encanto
- `rodada` (ja_estava_atras): a rodada em que ele aparece
- `sangra_se_ataca` (corte_penitencia): filete de tal fração cada vez que o alvo golpeia
- `sem_atar` (palma_cortada): atadura não o estanca
- `sintonia_simples` (peca_mao): a peça da lenda ocupa um lugar só
- `so_perde_acao` (vigilia_brasa): o golpe que tiraria o turno só tira 1 ação
- `solta_depois` (palavra_engolida): pode soltar depois o que engoliu
- `sozinho_vale` (quantos_faltam): de pé sozinho, conta como tantos
- `tambem_leve` (vale_cinco): vale também contra o golpe que acertou e não feriu
- `teto_do_pv_por_rodada` (nome_no_caderno): o teto disso, fração do PV por rodada
- `tira_estados` (junta_no_lugar): quantos estados saem (chão, atordoado, preso, agarrado)
- `turnos_no_mato` (roupa_de_espinho): turnos a mais no ermo ou no mato
- `vale_por_homens` (linha_no_chao): conta como tantos homens na linha
- `vira_alvo` (porta_esquecida): o próximo golpe dele vai em outro; sem outro ao alcance, perde a ação
- `volta_fujao` (de_pe): quem fugia volta

**Fora da luta** (134)

- `a_qualquer_distancia` (vela_pelo_doente): o doente não precisa estar presente
- `adianta` (encomenda_rei): fração adiantada
- `ajudantes` (oficina_tres): conta como tantos ajudantes
- `ajuste_feito` (medida_do_fregues): a peça já sai ajustada nele
- `ate_do_valor` (quem_da_mais): o lance vai até esta fração do valor
- `atributo_processo` (forja_fria): o PROCESSO vai por este atributo
- `blocos_de_estudo` (palavra_engolida): blocos de estudo que o que ouviu vale
- `blocos_menos_cada` (vigilia_brasa): um bloco a menos a cada tantos
- `blocos_noite` (vigilia_brasa): blocos da noite que rendem
- `blocos_vezes` (ferro_partido): os blocos do serviço × isto
- `cara_fica` (outra_cara): a máscara não cai no fim
- `coisas` (bolso_falso): coisas que cabem
- `coleta_vezes` (palmo_a_mais): o que sai é a coleta do bloco × isto
- `compra_menos` (moeda_de_esmola): fração a menos no que compra
- `culpa_outro` (sola_virada): o rastro aponta a outro
- `dado_fixo` (carcaca_unica): o dado daquela parte sai neste número
- `dano_maldito` (oleo_do_altar): dano a mais contra morto, espírito e maldito
- `deixa` (dizimo_do_mato): unidades que ficam no lugar
- `dias_menos` (golpe_serra): dias a menos na estrada
- `dias_perdidos` (ferida_repartida): fração dos dias de ferida que some na divisão
- `dias_vezes` (ps_couro_grosso): os dias da ferida × isto
- `divida_compra` (quanto_te_pagam): pode comprar a dívida de outro
- `divida_no_terceiro` (ferro_com_sede): dívida se bebeu três vezes na mesma obra
- `doses_a_mais` (dose_medida): poções a mais no dia sem enjoo
- `doses_mais` (sumo_do_dia): doses a mais na leva
- `doses_min` (gole_de_prova): de quantas doses para cima
- `doses_que_entram` (gota_forte): doses que entram
- `doses_que_saem` (gota_forte): doses que saem
- `dura` (palavra_na_boca): quanto dura guardado
- `efeito_dito` (molde): escolhe um dos efeitos
- `efeitos_cheios` (uma_vez): todos com o número cheio
- `efeitos_no_teto` (uma_vez): efeitos em relação ao teto da categoria
- `encomenda` (vendido_quente): o freguês deixa uma encomenda na caixa
- `encomenda_estacao` (sinete): encomendas de fora por estação
- `encurta` (vereda_da_corca): fração da estrada que some
- `entra_valendo_ate` (brasa_na_cinza): o dado guardado vale no máximo isto
- `escolhe_efeito` (solda_pacto): escolhe o efeito a mais
- `escolhe_especie` (nao_ha_toca): escolhe a espécie do encontro
- `fagulha` (primeiro_fole): a obra acesa ali leva a fagulha
- `falha_no_remendo` (runa_no_remendo): a falha cai no remendo, não na peça
- `falhou_nao_ofende_por` (cara_briga): falhar por isto ou menos não ofende
- `fama_recusa` (desafio): fama de quem recusa
- `favores` (paga_quando_sarar): favores guardados
- `feiticos` (ps_arc_truque): feitiços que já sabe
- `ferida_fora` (mal_em_mim): a ferida que tira fora da luta
- `fica_melhor` (ultima_martelada): fica com o melhor dos dois dados
- `gasta_menos` (forja_fria): a peça não gasta contra aço pior
- `grave_dias` (mao_firme_p): dias em que a ferida grave fecha
- `grupo` (porta_minha): quantos passam
- `guarda_armadilha` (o_clique): guarda a armadilha armada
- `guarda_de` (brasa_na_cinza): guarda dado deste número para cima
- `guarda_molde` (molde): o molde serve a outra obra
- `inofensivo_aos_outros` (veneno_com_dono): não faz nada em outro
- `juro` (fiado): o juro
- `lances_vezes` (golpe_ruina): os lances de perigo × isto
- `lastro` (primeiro_fole): a peça leva o selo dele
- `le_limite` (ler_o_bolso): mostra até quanto o outro vai
- `lugares` (preco_outro): preço de quantos lugares vizinhos
- `males` (couro_fervido): quantos males
- `mana_entra` (frasco_de_centelha): Mana que põe
- `mana_sai` (frasco_de_centelha): Mana que devolve
- `marca_mae_estacao` (primeiro_fole): uma Marca Mãe por estação ali
- `materia_da_coroa` (encomenda_rei): a matéria vem do rei
- `nao_lembra` (sono_no_pano): acorda sem lembrar
- `nao_visto` (lua_costas): ninguém o vê chegar
- `no_lugar_vale` (brasa_na_cinza): o dado que saiu vale isto na obra de hoje
- `noticia_estradas` (sinete): a notícia anda tantas estradas
- `nucleo_vale` (carcaca_unica): o núcleo vale tanto na MATÉRIA
- `nucleo_volta` (uma_vez): o núcleo não se perde
- `obra_prima` (uma_vez): conta como obra-prima
- `onde` (vento_na_cara): onde vale
- `opiniao_zero` (outra_cara): a máscara começa com opinião zero
- `paciencia_sem_blocos` (sumo_de_casca): a PACIÊNCIA não soma blocos
- `paga_depois` (golpe_serra): o corpo cobra tudo no fim
- `paga_pct` (encomenda_rei): a paga, fração do valor (da bolsa do senhor)
- `passa_ao_largo` (virar_moita): o encontro que não o vê passa, e a mesa recebe a conta deles
- `pecas_comuns` (oficina_tres): peças Comuns que faz no mesmo serviço
- `pedagio` (meio_pedagio): o pedágio muda nesta fração
- `pedido_ate` (letra_miuda): até que tamanho de pedido
- `pedido_degrau_menos` (paga_quando_sarar): o pedido conta um degrau abaixo
- `pedra_dias` (febre_na_pedra): dias em que a pedra passa o mal
- `perigo_na_luva` (luva_sem_mao): a armadilha de um alvo só pega a luva, não ele
- `presos` (cova_de_lobo): quantos caem
- `prumo_se_grau2` (peca_canta): o prumo se o encanto é de grau 2 ou mais
- `racha_por` (runa_brasa): falhou por isto, racha
- `raro_sem_treino` (cristal_responde): colhe o Raro sem a mão de Treinado
- `rastro_de_quem_segue` (sola_virada): o que perde quem o segue
- `rastro_dia` (lua_costas): o rastro de dia, pior
- `reconhecem_em_10` (casaco_vazio): chance em 10 de reconhecerem
- `recusa_livre` (encomenda_rei): recusa sem ofender
- `rende` (semente_guardada): unidades que dá
- `repouso_de_pe` (segunda_pele): quanto vale de repouso o dia em que trabalha ou anda
- `resiste` (couro_fervido): fração a menos daquele mal
- `responde` (jura_prende): o rendido tem de responder
- `resposta_inteira` (marca_ser): perguntas com resposta inteira
- `retoque_dias` (tinta_de_raiz): de quantos em quantos dias pede retoque
- `revista_acha_com` (bolso_falso): o que a revista precisa tirar
- `roubo_por_dia` (semente_guardada): chance de outro colher, por dia de atraso
- `sai_por_ela` (porta_minha): sai dali direto para fora
- `saida_no_mapa` (golpe_ruina): sabe a saída desde a porta
- `saidas` (ermo_conhecido): saídas ao mesmo ermo que pede
- `salas` (sombra_alugada): quantas salas
- `seca_dias` (gotas): dias até a gota secar
- `sem_cansaco` (golpe_serra): a marcha não cansa
- `sem_dono` (casaco_vazio): a peça largada não aponta para ele
- `sem_essencia_ate` (runa_brasa): até esta categoria, sem essência
- `sem_explodir` (nao_treme): o 20 não explode
- `sem_fogo` (forja_fria): não precisa de fogo
- `sem_fome` (golpe_serra): a marcha não dá fome
- `sem_gosto` (veneno_com_dono): não se acha provando
- `sem_oficina` (fogo_sem_lenha): serve onde não há forja
- `sente` (mau_olhado): o que sente sem rito
- `separa` (nao_ha_toca): o bicho vem só
- `serve_casa_toda` (chave_um_dente): tenta qualquer porta da casa
- `serve_no_pedagio` (fiado): serve também no pedágio
- `silenciosa` (chave_um_dente): não faz barulho
- `so_sem_ajudante` (oficina_tres): sem ajudante, o serviço rende × isto
- `sobe` (runa_que_pega): categorias que sobe
- `surpresa` (virar_moita): pode abrir a luta com o outro lado surpreendido
- `surpreso` (sono_pedra): 1: pode ser pego de surpresa
- `tecnica_do_outro` (rebite_dobrado): a TÉCNICA pode usar os atributos do outro ofício
- `tempera` (tempera_azeda): têmpera a mais
- `tira_enjoo` (febre_na_pedra): tira o enjoo da poção a mais
- `trechos` (olhos_de_corvo): quantos trechos à frente vê
- `tres_por_uma_acima` (troca_no_toco): três viram uma da categoria de cima
- `vale_ate` (avesso): o dado virado vale no máximo isto
- `vale_na_barra` (porta_esquecida): abre também a barra
- `vantagem` (olhos_de_corvo): senão, abre a luta com a vantagem que escolher
- `vantagens` (vento_na_cara): vantagens que escolhe
- `ve_dado` (ferro_contou): quantos dados vê antes de escolher o resto da obra (1: o da MATÉRIA; 2: também o do PROCESSO)
- `vinte_vale_dois` (rebite_dobrado): o 20 naquela parte vale dois efeitos
- `viu` (vento_na_cara): quem viu primeiro
- `volta_ao_dono` (forro_de_carne): a peça perdida ou roubada volta no dia seguinte
- `volta_sem_pagar_dias` (meio_pedagio): na volta, dentro destes dias, não paga

