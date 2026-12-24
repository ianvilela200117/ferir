# A PORTA (a etapa do Dia 310, a equipe): o texto para o Mestre juntar

> O contrato: `DESENHO_EQUIPE.md`, seção 2. Os números e as frases: `tabelas_porta.py`. O motor: `porta.py` (o fio, o quadro, o mato, a feira, a casa, o jornal, o nome do bem) e `batida.py` (quem bate à porta).
> O banco: `provas_porta.py` (PT1 a PT14). O marco: `mundo.oculto['entrada/porta']`; sem ele, tudo isto fica calado e o motor joga como antes.

---

## (a) O capítulo do `REGRAS.md` (o número é o que o Mestre der; aqui, NN)

## NN. A porta: o primeiro dia, e quem bate (a etapa do Dia 310)

O dia seguinte ao nascimento era vazio: o fio ficava parado noutra vila, 14 quadros de 16 não tinham missão, seis lugares não tinham mato ao lado, a loja de vila não tinha uma moeda, a cama da casa da mãe se pagava, o jornal gastava o bloco e pagava zero, e só quem forja era procurado por alguém. A porta cura isso. Ela não dá força a ninguém: põe gente, pedido, mato e prata ao alcance de quem nasce, e continua batendo depois.

### NN.1 O fio na primeira cena

Quem nasce num mundo com o fio (34) tem, no próprio dia, **um pedido na caixa**: alguém do lugar onde ele nasceu olha e reconhece alguma coisa (as mãos no martelo, a voz na reza, o jeito de ler um rastro, o nome: conforme o berço). A pergunta já está aberta no turno.

- **a) ouve:** gasta 1 bloco e abre a primeira camada do fio, pela porta de sempre (`fio.py investigar`).
- **b) outro dia:** a pessoa espera, sem mágoa, e o relógio do inimigo anda 1. **Calar o pedido por 4 dias vale isto.**
- **c) manda calar:** o relógio anda 1, a opinião dela cai 1, e abaixo de zero ela não conta. Desfeita a mágoa (um presente, um favor), conta.
- **Se quem lembra mora noutra vila,** a história passa a alguém dali, que a ouviu dele há muitos anos; ao contar, diz de quem veio ("ouviu de Selma, em Ponte da Cruz"), e só diz "antes de você nascer" se quem conta e quem contou são pelo menos 8 anos mais velhos que o personagem. Quem conta nunca é o inimigo do fio, e só é da casa do personagem se não houver mais ninguém no lugar.
- **O que a rua conta.** Todo passo do relógio do inimigo, este e os que vierem, deixa um sinal onde o personagem mora: "um homem de fora perguntou por Fulano na taverna, e pagou a bebida de quem respondeu". Sem número e sem o nome de quem manda. O sinal piora com o passo.

### NN.2 O quadro de perto

- **Onde o personagem está, e em todo lugar de povo a até um dia de estrada aberta (6 blocos), o quadro tem sempre pelo menos uma missão que ele alcança:** no mato a até 2 blocos, ou na estrada da vila vizinha. Se a que havia venceu ou foi feita, outra aparece na virada; e, quando ele chega de viagem a outro lugar, o quadro de lá já tem a dele. Ela tem prazo de 8 a 14 dias, **não ocupa vaga do quadro** (23) e os rivais não a tomam. A que ele tomou vale por ela durante 3 dias; se ainda não a fez (o bicho não aparece, o bando é grande demais), o quadro põe outra, de outra coisa, até duas tomadas no mesmo lugar. Duas seguidas no mesmo lugar não pedem a mesma coisa, nem vêm da mesma pessoa, se há outra com bolsa.
- **A caça** (de 1 a 4 cabeças: corça, ratazana, javali, lobo, surucucu, urso) só é oferecida se ele, **descansado, de dia, com as peças de agora, só atacando e indo atrás do sangue**, derruba o menor bando dela em pelo menos **70 de 100** encontros e morre em no máximo **10**; e o pedido inteiro, contados os encontros em que a fera escapa, não o mata em mais de **12** (o número de cabeças encolhe até caber). Não é conta de cabeça: são 200 encontros corridos no mesmo motor da luta, com um dado à parte. Neles a fera achada pelo rastro perde o primeiro turno, como na caça de verdade; a que foge ferida é seguida na hora, com a chance que ele tem no `caca.py sangue`; e ele luta como quem o jogador comanda (não foge nem se rende sozinho) com a ordem mais simples: `atacar`, ou, em quem sabe um feitiço de ferir, lançá-lo sempre (`lancar seta sempre`; a mesa diz a ordem inteira a quem lança, que sem ela bate com a mão). **O quadro diz os dois números:** "contra uma, de dia, só atacando e indo atrás do sangue, você a derruba em 94 de 100 e morre em 3". **A que foge não conta para o pedido:** a corça foge ferida em perto de metade das brigas, e quem não vai atrás dela tem de rastrear outra. Ao tomar, a mesa diz isso, diz a conta contra o bando maior que pode aparecer (em quantos encontros cai ao menos uma, e em quantos ele morre), e lembra que se pode `caca.py deixar`. No escuro é pior; quem usa as suas habilidades, e não só `atacar`, costuma sair-se melhor.
- **Qual das duas.** Se o mato dá para caçar e para colher, a caça sai sempre a quem tem mão de caça, 85 vezes em 100 a quem só tem a da arma, 25 a quem tem mão de coleta, e 65 aos outros.
- **A colheita** (erva, madeira ou metal Comum): o que se entrega tem de ter saído do mato **pela mão dele, depois de tomada**. Comprar na loja e entregar não vale, e a mesa diz quanto ele já colheu.
- **O prazo que não cabe:** a missão que, saindo na hora e acertando tudo, já não se cumpre até o fim do último dia é recusada ao tomar, com a conta dos blocos. `missoes.py toma MID mesmo` a toma assim mesmo (quem tem com que encurtar o caminho).
- **A estrada.** A primeira missão dele num lugar é sempre do mato, se há mato que lhe sirva. Dali em diante, 35 vezes em 100, e sempre que o mato só daria a mesma coisa outra vez, o quadro quer que se **leve alguma coisa a quem mora na vila vizinha** (uma carta lacrada, a chave de um baú, meia colcha), a até 6 blocos de estrada aberta e que não seja das piores, de preferência entre gente da mesma família. O quadro diz quem confia a coisa e por quê, a quem ela vai, quantos blocos são e o perigo da estrada; a chegada diz que a pessoa já o viu. Entrega-se em mãos, onde a pessoa estiver (se ela veio passar o dia na vila de quem confiou, a tela o diz, e entrega-se ali mesmo), e **quem recebe paga, lá:** por bloco, 3 de prata na estrada tranquila, 4 na de assalto às vezes e 5 na perigosa, no mínimo 6. Ao tomar, a mesa lembra de sair de manhã: no escuro aparece mais coisa, e a luta é pior. A coisa não entra na carga, não se vende e só vale para quem a espera. Quem a confiou também lembra: +1 se chegou, −2 se não chegou. Se quem ia receber morre, a missão acaba, e a falta não é dele.
- **O que se tira do mato paga um pedido só.** A corça que pagou a missão de uma vila não paga a da vila vizinha, nem a de quem bateu à porta; e a erva entregue a um não conta para o outro. A mesa mostra o que ainda serve ("0 de 2"). O bicho morto na noite de guarda também já está pago.
- **A fama** de uma missão de perto é a de sempre (+1), e **para em 10**: lenha, corça e recado fazem o nome de quem começa, não o de quem já tem um. A paga, a experiência e a memória de quem pediu seguem, e a tela diz "sem fama". O nome grande vem das missões grandes: a masmorra (+5), o dono da frente (+8).
- **Paga quem tem a bolsa:** um morador com motivo e com prata (até 60% do que tem); sem ele, a loja; **sem prata no lugar, a paga é cama e comida por 2 a 6 dias, matéria do estoque (a do ofício dele, se o lugar tem de sobra) ou ensino** (blocos de treino numa arte que ele já começou, com quem é Treinado nela). O quadro diz qual.
- **A missão de um mato aparece no quadro das vilas encostadas nele,** e ali se toma: a que a capital pôs sobre o mato ao lado da aldeia, a aldeia mostra (até 2, "posta em Vale do Corvo").

### NN.3 O mato de perto (o arrabalde)

O lugar de povo sem mato nem masmorra ao lado ganha **um arrabalde a 1 bloco** (as Capoeiras, os Baldios, a Devesa, as Hortas Velhas, o Matagal, o Rossio), de perigo 1: de 12 a 14 corças, de 4 a 6 javalis, de 12 a 18 ratazanas, madeira e erva Comuns. É um quarto do que tem um ermo de verdade: sem lobo, sem urso, sem metal e sem matéria acima do Comum. O que se tira volta no passo de qualquer ermo (9). Quem já tinha mato não ganha outro.

### NN.4 A feira da semana

Cada lugar tem o seu dia de feira, **um por semana**. Se o caixa da loja está abaixo de **30% do que devia ter** (a prata por cabeça do 8), quem mora ali gasta nela até chegar lá: cada um dá, no máximo, **metade do que tem acima de 8 de prata** (o pão da semana). Nenhuma prata nasce: sai da bolsa de gente com nome. Se as bolsas não chegam, a loja fica com o que elas deram. Nenhuma loja passa mais de uma semana em zero, e a prata que o personagem tira dela volta em parte do bolso dos vizinhos, que ficam mais pobres por isso.

### NN.5 A casa de quem o criou

**Cama e prato não se pagam na casa do pai, da mãe ou de quem o ensinou,** se essa pessoa mora no lugar onde ele está, vive, e a opinião dela não é negativa. O prato sai do celeiro do lugar (celeiro vazio não dá prato), e a cama é a mesma cama paga de sempre. O mesmo vale para a **hospedagem ganha** (a paga de uma missão, ou do jornal), até o dia dito; em cada lugar, nunca mais de 14 dias à frente, e a que se ganha num lugar não apaga a de outro. A MESA diz isso no lugar do preço. Só vale para o personagem.

### NN.6 O jornal que não tem com que pagar

O `oficio.py jornal` olha o caixa **antes** de gastar o bloco:

- há prata: paga como sempre (7.12);
- não há, e ele não tem casa ali: cada bloco paga **1 a 2 dias de cama e comida** com quem responde pela oficina, e a tela diz com quem e até que dia;
- não há, e ele já come e dorme de graça ali (ou o celeiro está vazio): **recusa, e nada muda**; se a prata chega para um bloco e ele pediu dois, serve um, e o resto do dia fica livre (pediu mais blocos do que há serviço: também fica livre, e a tela diz).

### NN.7 A porta bate para todos

De tempos em tempos alguém com nome procura o personagem, **pelo que ele sabe fazer** (a mão, o berço, os atributos) e **por um motivo que já existe no mundo** (uma mágoa, um morto, um furto que aconteceu, um bicho contado no mato, uma frente que cresce). O pedido entra na caixa com a pergunta aberta.

- **Quando.** A primeira vez, de 2 a 4 dias depois do nascimento; as outras, **de 6 a 12 dias depois da última**. Conta junto com a encomenda com história da bancada: nunca há dois pedidos abertos, nem um a menos de 6 dias do outro. Se no dia marcado ninguém tem motivo, ou ele está fora na estrada, a porta bate no primeiro dia em que houver motivo e ele estiver em casa. Os quatro últimos motivos não se repetem, se houver outro.
- **Quem.** Gente viva do lugar, que não o detesta e que **não sabe fazer aquilo sozinha**: quem dá conta do que ronda a casa não chama guarda, quem mata a fera não paga por ela (o senhor paga), o curandeiro Treinado não chama outro para a febre, e o mago Treinado lê a marca da própria porta.
- **As respostas.** a) aceita, pela paga dita · b) aceita **sem cobrar**: a pessoa lembra 1 a mais · c) diz não: ela lembra (−1), e a coisa se resolve sem ele. Calar por 3 dias vale não. Antes de aceitar dá para pedir mais prazo ou mais paga, com o teste de fala de sempre (`fala.py caixa`); ganha, cada uma das duas muda uma vez só por pedido.
- **A chance está ao lado de aceitar,** e é a do dado. O número do teste é escolhido na hora do pedido para dar a ele **de 58% a 78%** no jeito em que ele é melhor (o número vai de 23 a 60): quem tem mão melhor é procurado para caso mais difícil, e mais bem pago (8% por ponto acima de 27). Com `calma` no fim do comando, um bloco a mais e +3; quem sabe um feitiço que serve soma +2.
- **A paga** sai da bolsa de quem pede (até 60% dela) quando está feito; sem prata, casa, matéria ou ensino. Fazer vale também fama +1, a memória de quem pediu (+3) e a experiência de uma missão Comum.
- **Aceitar e faltar** é pior que dizer não: −2. Quem tentou até o fim e não conseguiu não faltou: +1. `porta.py larga` é faltar; não se larga quem já está na estrada com ele, nem quem já chegou.
- **A pergunta anda com o pedido.** Negociada a paga ou o prazo, a pergunta aberta ao jogador diz os novos; o pedido que venceu, ou que se resolveu por outra porta, sai das perguntas.
- **A Brecha** (a única do mercador; `caixa.py brecha`) serve para dizer não sem a mágoa, e para calar o fio sem mágoa e sem dar tempo ao inimigo. Aceitar e ouvir não têm custo de que fugir: a recusa vem antes do dado.
- **Se quem pediu se muda ou morre** antes do fim, o pedido se solta, sem culpa. O mesmo se quem se muda é a outra pessoa da história: quem tem a febre, quem deve, ou quem ficou com o objeto.
- **Se o personagem morre** com um pedido aberto, a história acaba sem ele, pelo dado do mundo, e ninguém o culpa; as missões de perto postas para a mão dele saem do quadro. Quem joga depois (o herdeiro ou um estranho) começa sem nada disso.
- **Se ele não faz, acontece.** O dado do mundo decide, e a rua conta com nome de gente. Em cinco motivos (o mau-olhado, a casa, a marca, o objeto e a dívida), **falhar no teste não encerra a história**: um ou dois dias depois a coisa acaba como acabaria sem ele.

| Quem procura, e por quê | O que se faz | Se ninguém faz |
| --- | --- | --- |
| **a noite de guarda:** o que ronda a casa (bicho contado no mato, ou salteador da estrada) | `porta.py faz`, de noite: uma luta de verdade no quintal, à luz do fogo, sozinho ou com quem pediu ao lado. A mesa diz antes, só atacando, em quantas ele vence (75 de 100 ou mais) e em quantas morre (até 10). O que morre sai da contagem do mato, e a carcaça é dele | a casa paga: um terço da prata de quem pediu (o salteador), ou de 20 a 60 de comida do celeiro (o bicho) |
| **a companhia na estrada:** quem vai ficar com os seus, quem tem medo de ficar, quem vai à feira da vila vizinha (e volta em 3 a 6 dias) | `viagem.py ir LUGAR com=ID`, e lá `porta.py faz`. O pedido diz quantos blocos são e o perigo da estrada (nunca uma das piores), e a paga sobe com ele | vai sem ele: 12% não chegam, 18% chegam sem metade do que levavam |
| **a fera que não larga a casa** | matá-la no mato (`caca.py sair ... alvo=...`) e `porta.py faz`; paga um quarto a mais que o quadro | o celeiro perde de 20 a 60 de comida; em 35%, quem pediu sai mordido |
| **o mau-olhado:** é a mágoa que alguém dali guarda de verdade | Vontade ou Afinidade, com a mão de magia, 1 bloco. Se passa, só ele fica sabendo de quem veio | a pessoa adoece mais, e culpa quem lhe quer mal (−2 entre os dois) |
| **a casa que não dorme:** a de um morto de verdade | Vontade ou Empatia, 2 blocos. Falhar tira-lhe o sono (+2) | a luz se acende sem ninguém dentro; em 60%, quem pediu se muda de vila, se nenhum posto o prende ali |
| **quem não voltou do mato:** alguém com nome, que está mesmo lá | Percepção, 2 blocos, quantas vezes quiser até o prazo; cada dia e cada busca somam 2 ao número | metade morre; a outra metade volta sem forças |
| **a marca na porta:** é de uma frente que anda | Inteligência ou Percepção, 1 bloco. Se passa, abre um dos campos dela (quem, o quê, há quanto tempo, de onde) | em 35%, a frente anda 1 |
| **a febre** | Sabedoria ou Afinidade, 1 bloco por dia até ceder; ou `cura.py doente` | 40% morrem |
| **o que ficou na casa errada:** um objeto que só vale para quem pede | às escondidas (Agilidade; falhar é ser visto com a mão no baú: −3 e a fama) ou `faz fala` (Carisma ou Empatia) | os dois deixam de se falar |
| **quem abriu a casa:** um furto que aconteceu, dos últimos 21 dias | Percepção ou Astúcia, 2 blocos. Achou: `faz denuncia` (volta a prata que ele ainda tem, e o ladrão não perdoa: a opinião dele cai 4, ou o que for preciso para chegar a −3; se foi quem criou o personagem, acabam a cama e o prato na casa dele) ou `faz cala` (o ladrão lhe dá 30% do que levou, e não esquece: +3) | ninguém soube |
| **a dívida velha:** de 20 a 40% do que o devedor tem mesmo, até 80 de prata | na conversa (Carisma ou Empatia) ou `faz aperta` (Força ou Vontade, 4 a mais no número, e −3 do devedor). A prata fica com ele: `faz entrega`, e leva um quarto. Ficar com ela: −4 de quem pediu, −2 do capitão, a fama | não se paga, e quem pediu não vende mais fiado |
| **a palavra que faltou:** na cova de um morto de verdade | Empatia ou Carisma, 1 bloco. Os parentes do morto lembram (+2) | a cova fica sem palavra |

### NN.8 O bem pelo nome

No `mercado.py`, o bem se diz pelo nome, com espaço e sem crase: `comprar poção de cura Comum` é `comprar cura:0 1`. Serve maiúscula, minúscula, sem acento e no plural; o número vem antes ou depois; sem a categoria, vale a mais baixa. **Comprar sem número é comprar 1; vender sem número pergunta quantos.**

### NN.9 O que a porta não faz

- Não cria prata, não cria peça, e não dá matéria que não estivesse no estoque ou no mato.
- Não mexe na luta: a mesma luta, com a mesma semente, sai igual com a porta e sem ela.
- O mau-olhado, o ladrão e o dia da próxima batida são do Mestre: vão ao SÓ O MESTRE, e à mesa só quando ele descobre.
- Quem já vivia quando a porta entrou não ganha o pedido do fio (já passou da primeira cena); o quadro, a feira, a casa e quem bate valem para ele desde a primeira virada.

### NN.10 O que se mediu

| O quê | Quanto |
| --- | --- |
| o primeiro dia, nos 33 nascimentos (11 berços, 3 builds), no mundo gerado e no save do Dia 310 | pedido do fio 33, missão ao alcance 33, mato ou masmorra a até 2 blocos 33, loja com prata 33, casa e prato 33 |
| a caça do quadro, com outro dado | a vitória e a morte ficam a menos de 11 e 8 pontos do que a linha diz, em todas as medidas |
| 180 encontros de caça abertos pelo próprio `caca.py`, com três builds, seguindo só a ordem da tela e o sangue | a fera cai em 95 de 100 e ele morre em 3; a tela dizia 94 e 2 |
| 36 caçadas inteiras, do quadro à paga | 33 feitas, em 1 a 2 dias e meio cada; 3 mortes, onde a soma das linhas esperava de 1 a 2 |
| só atacar contra usar as habilidades (cinco pessoas, duas corças) | vitória de 52 a 72, morte de 34 a 17 |
| a noite de guarda dita "92 e 4", em 2.000 lutas com outros dados | vitória de 91 a 94, morte de 4 a 6 |
| o número do teste de quem bate | dá a ele de 61% a 78%; em 4.000 dados, a menos de 3 pontos do que a tela diz |
| 120 dias de mundo, com duas builds | a mesma prata do primeiro ao último dia; de 6 a 12 dias entre uma batida e outra; nunca dois pedidos abertos; nenhum dia sem missão ao alcance; nenhuma loja mais de 7 dias em zero |
| o quadro, em 80 pedidos seguidos no mesmo lugar | nenhuma coisa repetida em seguida, e a estrada em 1 de cada 4 (em 1 de cada 2, onde o mato só dá uma coisa) |

### As linhas velhas que mudam

| Onde | O que está | O que fica |
| --- | --- | --- |
| 5.4 | "Refeição 1 de prata; cama 2 por noite." | somar: "Na casa de quem o criou, e onde está hospedado, o personagem não paga nenhuma das duas (NN.5)." |
| 7.12 | "Passado isso, ou sem prata na oficina, o bloco é só bancada: treina, e não paga." | "Passado isso, o bloco é só bancada: treina, e não paga. **Sem prata na oficina, para o personagem:** cama e comida, ou a recusa antes do bloco (NN.6)." |
| 16.7 | "**A gente do mundo não procura serviço sozinha.** Ninguém pede cura, leitura ou bênção ao personagem ..." | "A gente do mundo procura o personagem pelo que ele sabe (NN.7: a febre, o mau-olhado, a casa, a marca). O voto do socorro segue sem quem peça." |
| 23 (o quadro) | "a cidade, 4; a vila, 2; a aldeia e o posto, 1)" | somar: "A missão de perto do personagem (NN.2) não conta nas vagas." |
| 23 (os tipos) | "CAÇA (matar N de uma espécie num ermo: conta pelo registro, nos eventos em que quem tomou estava)" | somar: "o que o personagem abateu paga uma missão só: NN.2" |
| 23 (os tipos) | "ENTREGA (levar N de um bem a quem pediu)" | somar: "a de levar alguma coisa à vila vizinha entrega-se em mãos, onde a pessoa está: NN.2" |
| 23 (cumprida) | "a paga sai da bolsa de quem pediu, a fama sobe e quem pediu lembra (+3)" | somar: "a fama da missão de perto para em 10: NN.2" |
| 23 (tomar) | "Tomar só se toma no quadro" | "Tomar só se toma no quadro (o do lugar, ou o de uma vila encostada no mato da missão: NN.2)" |

### A entrada no save

`etapa310.py entrada` já a leva (`FRENTES`): o marco, um arrabalde para cada lugar sem mato (no save do Dia 310, seis: Vale do Corvo, Castro Real, Castro do Sal, Pedra Verde, Ponte da Cruz e Pinhal do Ferro) e a primeira feira. A prata do mundo é a mesma antes e depois, e a segunda vez é recusada. O mundo novo (`gera.mundo`) nasce com ela.

---

## (b) A linha do `GUIA_MUNDO.md`

- **A porta (REGRAS NN):** quem nasce tem um pedido do fio na caixa. Quem bate traz a chance ao lado de aceitar: ler as duas ao jogador. `porta.py ver` · `faz [JEITO] [calma]` · `larga`. Se ele não vai, acontece, e a rua conta: narrar com o nome. A caça do quadro é contra o MENOR bando e de DIA: o maior, `caca.py deixar`; a que foge ferida, `caca.py sangue`. Cama e prato são de graça na casa de quem o criou.

---

## (c) As linhas do `MUDANCAS.md`

- **A porta (`porta.py`, `batida.py`):** quem nasce já tem no primeiro dia alguém que reconhece o sangue dele, uma missão que ele alcança (a caça com a chance de vencer e de morrer escrita; a lenha e a erva; e, dali em diante, uma carta ou uma chave para levar à vila vizinha), mato a 1 ou 2 blocos, loja com prata, e cama e prato na casa de quem o criou.
- **A porta bate para todos:** a cada 6 a 12 dias, gente com nome procura o personagem pelo que ele sabe fazer (doze motivos tirados do que há no mundo); se ele faz, se falha ou se não vai, alguém lembra, sara, se muda ou morre. E `mercado.py comprar poção de cura Comum` funciona.
