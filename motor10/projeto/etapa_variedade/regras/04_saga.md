# A saga da Mítica (área 4, parte 2: forja_saga.py)

Comando: `python3 forja_alta.py saga [verbo ...]`. Só no mundo com a etapa. A obra segue no `oficio.py continua`.

## O que se diz antes
O que gasta, rola ou não volta só se faz com `vai` no fim: `fogo`, `porta lugar rocha`, `porta saber mestre|peca`, trocar de núcleo com noites contadas, `despista`, `acende`. Sem ele, a tela diz o custo, a chance e o que se perde, e nada muda. A vigília mostra as duas respostas com o que cobram, a soma e a chance depois. A chance dita é a mesma conta que rola (com a pena da mão esquerda, se é ela o preço de quem forja).

## As sete portas
matéria, núcleo, fogo, lugar, saber, preço, palavra. `saga abre arma FAMÍLIA | armadura MATERIAL | escudo`, depois `saga porta ...` em qualquer ordem (o preço só depois do fogo). Porta já aberta igual: recusa.
O quadro mostra cada porta pelo que vale hoje: a que perdeu o que a abria aparece fechada, com o motivo. Mostra também o que cada uma soma, a briga ou o casamento, e como a peça nasce (uma, inteira ou partida); "?" no que ele não conhece.
Cada porta confere na hora e outra vez ao acender (a do preço também: quem ia pagar e não pode mais, ou a obra que mudou de mão, fecha a porta). O saber é a única que pode ficar fechada (vale 0).
- matéria: matéria de nome Lendária, ou parte de quem tem nome, na quantidade da obra de categoria 5.
- núcleo: seu, Único ou maior (de quem tem nome, Épico), fora de obra.
- fogo: na panela. lugar: estar nele (a laje da Rocha pede Percepção contra 30, 2 blocos; os Sinos, a noite). De longe, a tela só diz "não é aqui", salvo se ele já conhece o lugar.
- saber: `mestre ID` (mão 8, ali, 28 blocos) +14; `peca IID` (outra Mítica ali, 3 blocos) +10; `erro` (o velho ferreiro do rumor 2) +8; `nucleo` (14 noites com ele; trocar de núcleo recomeça a conta) +12.
- preço: os três de maior peso (doze anos; a mão esquerda; o nome; o saber; quem mais gosta; a melhor obra). Anos e mão: quem tem afeto 60 ali pode pagar (`paga=ID`). Dito na porta, sai ao acender, uma vez só. +12. Antes de `saga acende`, o quadro e a última porta dizem tudo o que acender gasta, e o que não volta.
- palavra: alguem ID · lugar (este) · contra ALVO · todos · calada (não nos Sinos).

## Os fogos (`saga fogo K [vai]`)
| K | como se pega | dura | dá | nega |
|---|---|---|---|---|
| velho | a brasa de 611 que ele já leva | 1 carvão por dia | peça não perde durabilidade | nunca muda |
| raio | Rocha ou Sinos, chuva e escuro: `raio mao` 25% (Agilidade 32; falha tira 45% do PV cheio, e mata quem não os tem) ou `fincado` 8% | 3 dias | age primeiro na 1ª rodada | sob teto, uma categoria menos |
| fera | núcleo do fogo vivo numa forja, ou o fogo dos três do Rescaldo | 2 carvão por dia | nunca escurece | não se esconde |
| dragao | núcleo de dragão numa forja; ou dragão vivo: `pedir` (1/3 da prata) / `aguentar` (75% do PV) | 1 dia | o medo de quem começa a luta | dragões sabem onde está |
| pira | pira de morto de até 3 dias que gostava dele: `pede` (Empatia 30) ou `leva` (fama −3, ou a que houver) | 7 dias | o morto responde a cada 28 dias | (narrado) |
| frio | de noite, `vai`: Vontade 28, 30, 32; uma falha, some; duas, −30% do PV | 28 dias | sem rastro (narrado) | ao meio-dia é ferro comum |
A panela leva um fogo só: o novo apaga o velho e fecha a porta dele; a tela o diz antes e depois, com o jeito de tê-lo de novo. O núcleo queimado não volta; o que é a porta do núcleo não se queima.

## Os lugares
Caldeiras Mansas (fogo; dois na tenaz), Rocha dos Penhascos (raio; só com vento, chuva ou neve), Chão dos Sinos (som; a palavra não se cala), Buraco da Estrela (vazio).
Cada fogo e cada lugar dão UMA Mítica, mesmo na falha.

## A conta
A da obra Lendária (atributos, mão, ferramentas, oficina), sem o teto dela, mais: fogo +10, lugar +10; fogo com a família da matéria +4, oposto −6; lugar com a família do núcleo +4, oposto −6;
mão 6 ou 7: −12; saber; preço +12; cada vigília com o custo: +2. O que vem de fora soma no máximo 68. Contra 390. Os quatro dados uma vez.
Passa: nasce (dois dados em 1: muda). Falta até 15: muda (Lendária que acorda). Até 40: sai Lendária sem nada. Mais (ou três dados em 1): solta-se: vazia, sem o núcleo, no pior entre a Única e o que os dados derem pela conta de uma Única comum (sem o que as portas deram; até 3 efeitos; três dados em 1, a matéria se perde). A tela diz a chance de cada categoria antes de acender. O bicho volta a um ermo por 28 dias (a tela diz qual); vencido lá, o núcleo volta à mão. Conta entre as três falhas vivas da pessoa. Sem espécie que ande nos ermos, ou sem ermo, o núcleo se perde, e a tela o diz antes de acender. O preço pago vale para outra saga (menos o saber: quem o pagou não abre outra).
A chance dos quatro fins aparece antes de acender e a cada vigília. Se o corpo de quem bate tira pontos dela (cansaço, fome, maldição), a tela diz quantos, e que vale o corpo do último bloco.

## A obra
Mão 6 ou mais. 63 blocos, pergunta aos 9, 18, 27, 36, 45, 54 e 62 (`saga vigia a|b`; `a` custa e dá +2, dentro do teto: rancor 15 de quem pede, dito pelo nome (nem o guarda, nem a pessoa da palavra, nem quem paga, se houver outro; sem ninguém ali, fama 2); 1 da matéria; 2 carvão; 20 de prata; o núcleo nasce inquieto; um segundo preço (a pergunta diz qual, e fica na peça como o primeiro; a mão esquerda dá −2 no saldo); 25% do PV dos dois).
`saga guarda ID`: com o guarda ali nenhuma vigília se perde; sem ele, mais de 2 blocos parado no meio de uma vigília a perde; duas seguidas, o fogo morre. **Deixar o fogo morrer nunca paga:** o que as portas e as vigílias davam vai-se com ele, a obra passa a pedir os blocos de uma Lendária comum (243, contados os já feitos), sem vigília nem lei do lugar, e sai no pior entre a Lendária sem presença, o que uma Lendária comum daria com aqueles dados, e o que a obra viva daria com eles. Abaixo de Lendária, solta-se. Em vez disso, pode-se largar. A perda conta-se depois de cada bloco parado (não no bloco em que ele volta), em evento próprio, e o tempo com guarda não conta. A vigília perdida se diz no comando em que se perdeu, com a chance de verdade (a de hoje e a do fogo morto), e fica na linha da obra, no quadro e na MESA; a peça de fogo morto diz por quê. Criança (menos de 14 anos) não guarda o fogo.
Largar antes do primeiro bloco: matéria, núcleo e fogo voltam; o preço não, mas fica pago, e acender outra vez não cobra outro. Largar depois: matéria e preço perdidos, o núcleo volta, o fogo se gasta, o lugar não. A tela diz qual dos dois vale agora.

## O que nasce
Presença pela essência (matéria e núcleo iguais: inteira, descansa 14 dias; fogo oposto à matéria ou lugar oposto ao núcleo: partida, as duas). Não se vende. Conserta à mão: mão 8 e o fogo de origem na panela (o velho não precisa).
`saga desfaz IID` (onde nasceu, o mesmo fogo, 9 blocos, dono de acordo ou morto; sem o `sim` no fim, só diz o que custa): libera fogo e lugar, devolve o núcleo, quem esqueceu lembra. `saga cumpre IID sim` (o Mestre confere). `saga conselho IID` (pira).

## O mundo
Rumor 0 a 7: +1 por porta com testemunha, uma vez cada porta, máximo ao acender, −1 a cada 60 dias sem porta. Cada degrau acontece uma vez (ladrão leva 1 da matéria sem guarda; carta do reino na caixa, 14 dias: proteção = o primeiro uso é da coroa, 28 dias sem presença depois de pronta, e é a que vale no silêncio; juramento = 150 de prata quando ficar pronta, ou 28 dias sem presença; recusa = fiscal leva 200 de prata e não se acende por 28 dias; obra já acesa não para). `saga despista` (Astúcia 30).
Rival: um por saga dele; não anda nos primeiros 2 anos sem rumor 3; 5 anos entre um e outro. `saga rival junta|vende|atrasa|rouba` (um trato por semana, 1 bloco; vende só porta sua que ele não ouviu, até 6, e só se ele tem a prata; atrasa: Astúcia 30, ele perde 1 porta; rouba: Agilidade 32, perde 2; quem falha ganha rancor 30). `saga rival` sozinho diz isto.
Morte: o herdeiro fica com as portas (sem saber, preço e palavra; o preço pago pelo morto não serve a ele); obra acesa se perde, com fogo e lugar.

## A muda acorda (cada palavra a sua; a tela diz o que falta)
- alguém: a pessoa da palavra cai numa luta ao seu lado e sai viva. lugar: você vence uma luta nesse lugar com ela em uso. contra: o alvo é vencido. todos: três povoados diferentes pedem por ela (`saga cumpre IID sim` em cada). calada: alguém golpeia com ela abaixo de um quarto do PV e sai vivo.
- O jogo vê as lutas; `saga cumpre IID sim` é o Mestre confirmando a cena.
- O que os fogos prometem e a tela marca "(o Mestre julga)" não é conta do jogo.
