# Área 4, parte 1: a obra que pergunta, e a peça de nome (só com o marco da variedade)

Código: `forja_alta.py` (tabelas: `tabelas_forja_alta.py`). Prova: `python3 provas_forja_alta.py`.

## As duas portas
- Obra Épica, Única ou Lendária, em TODO ofício (a peça de forja e de couro, a ferramenta, o foco, o amuleto): matéria de nome da categoria (`materia=NOME`) OU um núcleo (`nucleo=ID`). Só com matéria comum, mesmo Rara, nenhuma abre. A Mítica só abre com núcleo. Uma função decide a porta de todas (`forja_alta.porta_nao`); a prova é a matriz F27. A matéria de nome vale a soma inteira (60/80/100): mesma chance.
- Núcleo um degrau abaixo da obra entra por cima de uma matéria de nome. Sem núcleo NO FOGO, a obra não passa da própria categoria.
- Leva, gravação e runa de ofício da Épica para cima: um núcleo, ou 1 de matéria de nome da categoria (`nucleo=NOME`). Gravação e runa em peça Mítica: só um núcleo Mítico. A runa em peça Épica ou acima não sai mais de graça. As duas portas estão na conta (`pede`); a unidade é dita ao abrir e ao perder, e volta à carga se largar antes do primeiro bloco.

- O foco e o amuleto vão pelo teste de passar, não pelas quatro partes: do que o jeito da matéria soma, entra um quarto (no máximo 3) no teste. `encanto.py pede` e `fazer` aceitam `materia=`, `trato=`, `nucleo=`, `assenta=`, `com=`, `troca=`, como o `oficio.py`.
- A obra de um teste só (foco, amuleto, leva, gravação, runa), da Épica para cima, diz ao abrir a chance de hoje e o que se perde, pelo nome. Sem `blocos=` ela só abre: larga-se sem custo antes do primeiro bloco. No reforço do foco, a linha diz de que categoria em diante ele pega, a chance, e o que se gasta se não pegar.
- O foco que já tem núcleo reforça-se como a arma: abre com matéria de nome, e o núcleo dele segue.

## A peça que se gasta
- A peça que está numa obra (ajuste, gravação, reforço) ou na bancada de outro não se gasta em nada: nem no jeito que come peças Raras (que também não come a peça do próprio reforço), nem no encanto que o lírio leva, no ouro dormido, no enxerto, no núcleo que come encanto ou pede despojo, no derreter, no Monte, na parede de Grundar, na Terra Calada, no rumo de um caso ou no que um laço pede. A tela diz onde ela está.
- `larga` diz o que o jeito cobrou ao abrir e não volta (as três peças, a bigorna, os anos).
- O pedido cuja peça sumiu, ou já não é sua, acabou: `manda PESSOA busca` diz o que houve com o sinal e com a matéria.

## A obra pergunta
- Pode parar em até 1 marco (Raro), 2 (Épico, Único) ou 3 (Lendário): o marco em que nenhum apuro cabe passa calado, e a tela diz "até N vezes". `oficio.py escolhe OBRA a|b|pressa`; enquanto pergunta, não anda. A tela diz custo, ganho e a chance de cada saída antes.
- Obra aberta antes da etapa (ou que andou por mão que não é a de quem forja): ao continuar, pergunta só o ÚLTIMO marco que já passou, uma vez; os outros ela não pergunta mais. Depois segue como as outras.
- A pressa: -3 no Processo, sem custo. Não se oferece onde uma saída de graça já rende mais (`tempo_virou`, `pancada_de_amanha`, `ja_e_boa`): ali é `a|b`. Onde o bicho pede (`ele_pede`), seguir sem olhar também é dizer não: ele fica em fúria. Nenhum apuro se repete na mesma obra.
- Quem bate à porta (o freguês, o dono da matéria, o outro martelo) não volta com a mesma pergunta antes de 28 dias, e a mesma pessoa não volta com nenhuma antes de 84.
- O bicho do núcleo pede uma palavra só (o que ele quer), sem dizer quanto nem em que noite. O que se ouviu fica no caderno e na ficha da peça; o resto do querer dele se aprende como antes.
- Quem forja e morre no meio dos blocos: a obra cai com ele, o comando o diz e grava.
- "Ela já podia ser boa": os dados caem na hora, um degrau abaixo (teto -1, matéria -20). Não se pergunta no reforço de um degrau: ali, um degrau abaixo nunca passa a peça velha.
- Em obra de reforço, a chance da tela é a de o reforço PEGAR (sair acima da peça velha; no reforço de dois degraus, vem junto a de sair na categoria da obra), e a tela diz o que se gasta se não pegar. A obra cujo teto não passa da categoria da peça não abre.
- A resposta diz, depois, o que saiu e o que entrou, com o número e quanto havia.
- Tudo o que soma no Processo (trato, casamento, apuros, passivas) fica entre -8 e +12; o corte aparece na conta com o número.

- Equilíbrio medido (prova F3): sete jeitos de escolher, três sementes de 240 casos por apuro, cobrada a média: nenhuma saída leva mais de 70%. O bicho que pede (`ele_pede`) entra na conta com um núcleo de verdade, sorteado entre todas as espécies: "não dar" custa 2 de cansaço, porque segura-se o ferro até ele desistir. SUPÕE-SE que 60% das peças ficam com quem as forja e 40% vão à praça; que um uso a mais do golpe do núcleo vale um quarto do golpe, repartido pelos que ele já tem, e metade disso a quem luta pouco; e que prazo pela metade é dar uma vez a mais. Se algo disso mudar, mede-se de novo. A prova conta todo custo que o código cobra, e cai sozinha se aparecer um que ela não conhece (F3a, F3b).
- Os custos estão na tela, na hora de escolher, com o número (blocos, bens, prata, cansaço, dias). "Faltou ferro": guardar a bancada custa 2 blocos parados e 2 de cansaço; completar com ferro comum, 2 de metal e 7% da durabilidade. Saída que pede blocos parados: os que o corpo não aguentar hoje entram na obra.
- Quatro mãos: quem ajuda recebe o que o grau dele ganha por jornada, x (categoria - 2), e a praça paga 10% menos pela peça de dois nomes. A trinca leva 1/4 da durabilidade.
- A prata enterrada sob a bigorna fica com a obra (conta na prata do mundo, não no caixa da vila) e volta inteira ao fechar ou largar; se o ferreiro morre, cai com a bolsa dele.
- O apuro `tempo_virou` deixa na peça `viram` (a, preço -15%) ou `ninguem` (b, preço +15%); a peça mostra.
- O freguês que deu sinal: largar ou perder a obra devolve o sinal (o que não couber vira dívida, cobrada quando vocês estiverem no mesmo lugar) e a prata enterrada volta; vender a outro devolve o sinal em dobro; sem o resto da prata, ele não recebe a peça, e no vencimento o sinal fica com o ferreiro.
- A marca velha: alguém aparece para cobrá-la na virada (a tela diz onde e até quando); sem ninguém vivo para aparecer, fecha.

## O núcleo se assenta de três jeitos (`assenta=`)
- `no-fogo` (o de sempre): o destino da obra é o dele. É o único que abre a obra sem matéria de nome, e o único que deixa a peça passar da categoria da obra.
- `frio` e `na-mao com=PESSOA` só entram por cima de uma matéria de nome da categoria. Neles o núcleo nunca se perde.
- `frio`: obra perdida ou abaixo da Épica (no reforço, o que não pega), ele fica na mão. Preço: prazo da vontade dois terços; ao levar um crítico, 1 em 4 de se soltar até o fim da luta.
- `na-mao`: prazo da vontade em dobro. Pede o acordo de quem segura o núcleo (aqui, viva, de 14 anos ou mais, sem querer mal a quem forja), no abrir e no último terço (a tela diz de que bloco em diante). Sem `com=`, ou com quem não existe, a tela lista quem aqui aceita; quem forja também pode segurar (`com=` o id dele). Se essa pessoa morre, sai ou deixa de querer no meio de um comando longo, o trabalho para naquele bloco, e o `continua` diz as saídas (o mesmo com quem guia a reforja). A peça continua de quem a forja. Obra perdida ou abaixo da Épica (no reforço, o que não pega): ferida grave nos braços de quem segurava, e o núcleo volta em fúria.
- Se essa pessoa morre, parte ou se recusa, a obra para onde a mão faz falta, diz o que houve, e tem saída sem perder a obra: `oficio.py continua OBRA com=ID` (outra pessoa de acordo, ou quem forja) ou `continua OBRA assenta=frio`.
- Os três jeitos, com o que cada um dá, cobra e a chance de perder o núcleo em número, estão no `pede` (com `nucleo=`), ao abrir, em `oficio.py ver` e `forja_alta.py ver` (a linha do jeito que vale, com a chance de hoje; antes do primeiro bloco, os outros jeitos), na ficha da peça e em `nucleos.py ver ID`.
- A chance dita na obra aberta já leva a pena do corpo: a linha diz quanto ele tira, e que vale o corpo do último bloco.
- `com=PESSOA` serve ao mesmo tempo ao jeito da matéria que pede alguém e ao núcleo na mão.
- Toda obra com núcleo que fecha diz o que houve com ele (fundiu-se, ficou preso nela no `frio`, perdeu-se, ficou na mão, voltou em fúria) e com a mão de quem segurava, qualquer que seja o fim.
- O núcleo que calou na mochila vale uma categoria a menos para obra (entra por cima de matéria de nome, um degrau abaixo); o Épico calado ainda faz o elixir Épico. No ferro, volta a servir.

- Do primeiro bloco até a obra fechar ou ser largada, os dias do núcleo na mochila não contam, dos três jeitos (`03_nucleos.md`). Ao abrir, a tela diz quantos dias faltavam para ele calar. O núcleo de uma obra aberta não se vende, não se dá, não se devolve e não se abre: larga-se a obra antes.

## O terceiro jeito
- Quem fez peça da mesma matéria dos dois modos escreve o seu: `oficio.py jeito MATERIAL "NOME" [bens=X,Y]` (pede as duas condições, paga os dois custos, leva dois bens e os males dos dois). Cinco por vida. Usa-se com `trato=meu`.

## A obra falhada deixa uma coisa
- Só obra alta, caída ou um degrau abaixo, pela causa (dado 1 numa parte, essência, núcleo). `oficio.py falha [OBRA|ITEM] [ATO]` mostra e resolve. Três vivas por pessoa, contada a marca velha: a quarta tira a mais velha, e a tela diz qual. A fria e a que ainda não é moram na peça, e não contam.

- Limpar a bigorna (3 blocos e sal) e consertar o telhado (4 blocos e 6 de madeira): só ali; a matéria sai uma vez, e o efeito só vem com os blocos todos (o comando continua de onde parou).
- Alimentar o torrão: 1 carvão por dia (uma vez por dia); sem carvão no dia, a conta zera e ele come 1 matéria sem nome da carga (ou 1 de durabilidade de uma ferramenta), com o número na tela. Abre com 30 dias seguidos.
- O que fugiu (só com ermo e espécie conhecidos): vencer o bicho naquele ermo, ou caçá-lo, dentro do prazo devolve o núcleo, em fúria.

- A que mora na peça (a fria, a tardia, a marca velha) só nasce com peça: o reforço que não pega não faz peça nova, e não a deixa.
- A que ainda não é só nasce de obra que errou por pouco (a soma chegou, ou faltou menos de 5): falhar de longe não rende uma peça maior mais tarde.
- A que ainda não é deixa de esperar se for vendida, dada, consertada (por qualquer mão ou remendo), reforçada ou levada de volta ao fogo. O conserto o avisa antes (na oficina e na ficha) e o repete depois.

## A peça de nome
- Ganha um ato quando derruba alguém à altura; no 2º, um apelido; madura em 3, 5 ou 8 (Épica, Única, Lendária).
- `forja_alta.py cresce ITEM` lista: `aprende` (troca um efeito por um de três, ditos pelo nome), `reforja` (abaixo), `herda guardar|tomar` (só peça que veio de um morto; guardar: 28 dias sem usar, e o laço do morto passa inteiro, se houver vaga entre as 2 do herdeiro; tomar: usa já, laço zero), `ultimo sim|nao` (deixa que ela se parta no lugar do golpe que mataria você ou quem está colado; uma vez; pede laço 2).
- Voltar ao fogo: `cresce ITEM reforja` lista as formas; `cresce ITEM reforja EFEITO em FORMA` mostra a conta inteira; o mesmo com `sim` no fim abre a obra. Sem dado. Muda entre armas, entre armadura, elmo e escudo, ou entre focos, se a matéria e os efeitos que ficam couberem. Ficam nome, história, matéria, núcleo; perdem-se o efeito escolhido (não se repõe), o laço, a bainha e o avesso (a obra o diz ao abrir). Durante a obra não se usa nem se vende; largar devolve a peça como era (a matéria a mais só volta se nenhum bloco andou).
  - Blocos: um terço dos de forjar (9, 27, 81), e mais um nono (3, 9, 27) por unidade de matéria que a forma nova pede a mais; nunca mais do que forjar do zero.
  - Matéria: a diferença entre o que as duas formas levam, na matéria de nome da peça se ela é o corpo, na comum no resto.
  - Mão: a da categoria (Épica 4, Única 6, Lendária 8) no ofício da peça, ou `por PESSOA` antes do `sim`: alguém ali com essa mão, que não queira mal a você, guia a obra e recebe o jornal dele por bloco, a cada bloco. Sem ele, ou sem prata, a obra espera; `cresce ITEM reforja por OUTRO` troca quem guia.
  - Preço: a praça paga pelo tamanho que a peça tinha, se era menor (`vale_peso` na peça), em toda loja, leilão ou penhor. O conserto pago cobra por esse mesmo tamanho, e a conta o diz antes do `sim`. Voltar ao fogo nunca aumenta o preço, nem de forma em forma. A peça que cresceu assim não serve a encomenda (que paga pela tabela, e não pela peça). Virar coisa menor baixa. Derreter devolve do que entrou, somando a matéria a mais.
  - O fogo não conserta: o desgaste e a trinca ficam como estavam, e a tela o diz antes.
- "Espera por você" (MESA, `ver`, ficha e `cresce`, as quatro iguais) só se há `aprende` ou `reforja` que ela possa fazer agora; a gasta, a partida e a que está no fogo não esperam. O último serviço e a peça que veio de um morto se dizem à parte.
- O menu de `cresce ITEM` só lista `aprende` e `reforja` se há troca ou forma que caiba, pela mesma conta do comando.
- A peça nascida no Fogo que Não Apagou não aprende nem se reforja. A muda diz na ficha o que falta para acordar.
- Uma peça, uma obra: a que está numa obra aberta (ajuste, gravação, runa, reforço, reforja, avesso, bainha) não entra em outra, nem a que está na bancada de outra pessoa até a entrega, e a que ainda não é espera a obra acabar para crescer. Se ela muda de mão, se parte ou some no meio do reforço, a obra para, diz o nome dela e pede que se largue. A peça numa obra, ou na bancada de outro, também não vai ao fogo como preço da saga nem se desfaz (`saga desfaz`): a tela diz a obra. A que muda de código por cumprir a palavra leva a obra aberta com ela.
- Toda recusa de abrir, andar ou largar uma obra acaba em "Nada mudou."; a da peça ou do núcleo já ocupado diz o código da obra.
- A peça reforçada ou reforjada continua a mesma: nome, matéria, núcleo e história seguem. Segue também tudo o que ela só ganha ao nascer ou em vida (sinete, sob medida, encantos, maldição, conjunto, marcas), na arma, na armadura, no escudo, no foco e na ferramenta. No reforço mudam só: a categoria, a durabilidade (nova, com o que o jeito da matéria dá), os lugares de efeito, a mão de quem conta a obra e o laço, que volta ao grau 2. A tela o diz no `pede ... reforca=ITEM`, ao abrir e no fim.
- O que a peça não tem, entra (matéria de nome, ou núcleo). O que ela já tem não se troca calado:
  - Núcleo novo em peça que já traz um: recusado, e a tela diz qual ela traz. A obra abre com matéria de nome. O mesmo para outra matéria de nome (ou outro jeito dela), se a categoria é até a Rara ou se um núcleo no fogo já abre a obra.
  - Só quando a obra não abriria de outro modo sem tirar um deles se troca, com a palavra: `troca=materia` ou `troca=nucleo`. Sem ela, a recusa diz pelo nome o que se perde para sempre. Se o reforço não pega, nada se perde da peça.
  - O núcleo que já lhe arrancaram, ou que se apagou, não conta: outro entra. Peça de duas matérias casadas não recebe núcleo; peça de núcleo não recebe casamento (só o de duas iguais).
  - Obra de reforço aberta antes desta regra: vale o que a peça já tinha; o núcleo de fora volta à mão.
- `ajustar` peça que está sob medida para outra pessoa (ou talhada para outro corpo) pede `troca=medida`, e diz de quem é a medida que se perde; a mão menor do que a que fez a medida não a refaz para a mesma pessoa.
- A gravação ou a runa que falha feio em peça já maldita não troca a maldição dela.
- Quando a peça muda de categoria sem obra (a palavra cumprida, o dia que faltava), os lugares de efeito a mais seguem.

## Nenhuma obra fica sem fim
A metade que espera a outra oficina não se desfaz com o núcleo da hidra: nem na bancada nem na estrada. Levada, volta a valer a regra dela. Toda recusa de `materiais.py leva` diz onde continuar, e `larga`.
A outra metade do par: se a pessoa que a levaria morreu, ou já não tem peça de uso que sirva, o fim da obra o diz (a metade se perde, a peça fica sem irmã).
Do que uma obra em curso depende, e a saída que a tela diz:
| depende de | se faltar | saída |
|---|---|---|
| quem forja | morre | a obra sai do mundo com ele, e o comando o diz |
| lugar e bancada | está longe, ou não há mais banca | voltar, ou `larga` de onde estiver |
| núcleo | saiu da mão, ou calou antes do 1º bloco e já não basta | `larga` (volta à mochila, se ainda é dele) |
| matéria | entrou ao abrir; a que se come por bloco acabou | arranjar mais, ou `larga` |
| prata (guia da reforja, apuro) | não chega | trocar de guia ou `larga`; o apuro sempre tem saída sem custo |
| pessoa | mão do núcleo, guia, quem ia receber, quem perguntou | `com=`/`assenta=frio`; `por OUTRO`; `larga`; a outra letra |
| a peça (ajuste, gravação, reforço, reforja, avesso, bainha) | vendida, partida, sumida | `larga`; nenhuma segunda obra mexe nela |
| estação, céu, hora, descanso, fumaça, bigorna de outra essência | ainda não | esperar (tem data ou hora), ou `larga` |
| o que há no ferro (vampiro ao meio-dia, espectro 1 dia em 6) | hoje ou agora não anda | a tela diz o comando: esperar um bloco, ou outro dia |
| saber e nome (lei do lugar, veto, saber pago) | recusam | a recusa da tela, ou `larga` |

Toda recusa de `continua` numa obra em curso termina dizendo a saída.

## Conserto e prazo
- Peça de matéria de nome: até três quartos da durabilidade, só a matéria comum. O último quarto pede 1 da matéria dela por conserto, da carga de quem manda consertar, por mão própria ou pago. Sem ela, para nos três quartos.
- `oficio.py ver` e a ficha dizem antes: os blocos ou o preço, o que sai da carga, e o `pontos=N` que para nos três quartos sem gastá-la. O comando repete depois tudo o que saiu. A oficina só oferece o que o comando aceita.
- A unidade sai no bloco que passa dos três quartos. O conserto que o corpo interrompeu depois disso continua sem outra; se a peça se gastar de novo antes, é outro conserto.
- Remendo que não passa pelo `consertar` (o feitiço de remendar, as únicas que consertam, o fio que volta) não leva a matéria de nome: na peça que é dela, para nos três quartos e o diz; na que já está ali, recusa sem gastar. Na outra peça, vai até o fim. Exceções, por serem da própria peça ou de fora do jogo: o poder do núcleo dela, a peça que come metal na luta (de chefe), e o acerto do Mestre.
- Mítica não se conserta em oficina de aluguel.
- Quem dá sinal por uma obra tem prazo de 14 dias: `forja_alta.py entrega ITEM`. Vencido, o sinal volta.

## Fica para a segunda entrega (NÃO existe no jogo; a tela não oferece)
- Apuros e falhas além dos que o jogo pergunta hoje (o desenho tem mais; entre eles quatro falhas).
- Rumos da peça: corromper, redimir, descansar, recusar.
- Coisas de outros ofícios: runas irmãs, odre, cabo, vara, arca, umbral; encanto novo.

## Pendência do integrador (obrigatória quando as áreas 5 e 6 entrarem)
- Medir o teto de 1,6 do corpo inteiro: gole, flecha, segunda mão (o Avesso), arco e flecha de essências opostas, tudo junto, dentro das três vozes. `provas_forja_outros.py` já tem a linha: hoje sai como PENDENTE, e vira falha se as duas áreas estiverem no jogo e a conta não correr.
