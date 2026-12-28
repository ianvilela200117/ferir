# A casa do ferro (área 16, parte 1)

Código: `oficina_viva.py` (principal), `tabelas_oficina_viva.py`. Provas: `python3 provas_oficina_viva.py`, `python3 provas_casa_portas.py` (as portas únicas, a obra guardada e a vigia; `longa` roda 8 sementes de 400 dias) e `python3 provas_casa_letras.py` (o que a porta diz é o que a letra faz, medido no save; `tabela` imprime a `LETRAS`) e `python3 provas_casa_presenca.py` (quem está presente e pode agir: a matriz de comando e letra por estado dele, do outro e do prazo). A marca está em `marca_viva.py`; aprendizes, escola, obra pública e legado, em `legado.py`.

## Ritmo das portas
- `ver` e a abertura do turno dizem quem está à porta e o que pede, antes das letras.
- Uma porta por vez: entre duas, 7 dias. Com 5 pedidos na caixa, nenhuma abre. Fora (ermo, estrada, cela), ninguém bate.
- Ordem: passa (aprendiz), volta, dilema, visita. Volta a volta: 21 dias; dilema: 35; visita: 28.
- A primeira vez de cada coisa passa pela fila comum da etapa, nos dias da agenda da entrada.
- Calar vale: volta e dilema `z`, visita `c`, aprendiz `b`. Resposta: `oficina_viva.py responde XID LETRA`.

## Quem está presente
- Todo comando da área que não só mostra pergunta primeiro se ele pode agir: morto, em luta aberta, seguro pela guarda, na cela, na mão de alguém, na estrada, na caça ou na masmorra, recusa-se com a frase que diz por quê e nada muda. O que é da casa pede estar nela (também `casa tira`). Em qualquer povoado valem o que mostra (`ver`, `casa`, `casa canto`, `marca`, `imitador`), o que se faz com a peça ou o livro que vai com ele (`sinal`, `olha`, `casa cuida`, `casa escreve`), o testamento, a obra pública e o preço do lugar onde está.
- Comando que põe outra pessoa em cena pede essa pessoa ali e livre, também só para mostrar a chance de `casa posto`. Valem com ela longe: `casa solta` (quando voltar, já não é da casa), `casa testa` (a testemunha é que tem de estar), `casa filial` com quem já mora no lugar (por carta) e o freguês do balcão, que vem de até 2 trechos.
- Toda porta diz onde espera, até quando, que letra vale por recado, e que o prazo corre também com ele na estrada ou preso. Responde-se ali, em pessoa, com quem bateu ali e livre, e com quem mais a letra põe em cena (`USA`). De outro povoado só vale a letra do silêncio, por recado; na estrada, preso ou em luta, nenhuma. Pela caixa (`caixa.responde`) vale o mesmo.
- Vencido o prazo com ele ausente, vale a letra que a porta avisou. Quem bateu foi levado, preso, morreu ou mudou-se: a porta fecha, diz isso, e ninguém leva a mal. Quem só está na estrada, a porta espera até o prazo; vencendo com quem bateu fora, também fecha sem pena.
- O que ele carrega está onde ele está; o que é da casa está nela. A virada (dia, semana, prazo) só toca na matéria da carga com ele em casa e livre. O que a casa faria com ela espera, e diz-se uma vez.
- A peça que ficou na casa (na parede, na guarda ou na arca) só se usa lá: de longe não se veste, não se vende à loja, não se dá, não se marca, não se olha, não se entrega e não se conserta, e quem o prende ou rouba não a leva. A recusa diz onde ela está. Em casa, a peça que ele veste, vende ou dá sai da parede na hora.
- A peça que a casa faz ou recebe com ele longe vai à parede, se há balcão com vaga, ou fica na guarda da casa, e volta à mão dele quando ele chega. O mesmo com as da parede quando o balcão sai ou a casa se perde: ficam lá até ele passar; vencido o prazo de recuperar a casa, mandam-lhas.
- A prata é uma conta só: a paga da semana, a parte da venda, o fiado e o pão da escola correm com ele longe, como sempre correu a paga da oficina própria. Devedor do fiado que está preso ou fora não paga naquela semana.
- Se ele ou o outro sai no meio dos blocos (levado, preso, noutro lugar), o trabalho para naquele bloco, guarda o que se fez e diz quem saiu.
- Quem vem de longe para bater vem de verdade, fica no lugar da porta enquanto ela espera, e volta para casa quando ela fecha.
- O que ficou marcado e troca de mão (a peça resgatada, a parte da casa vendida, a prata que o aprendiz devolve) só se faz com os dois juntos. A tela diz uma vez que alguém espera; ao fim de 28 dias: a peça resgatada fica com ele (e só pesa se quem faltou foi ele); a casa cuja parte não se paga porque quem comprou sumiu volta a ser dele; a prata do aprendiz continua devida.

## Níveis (`casa sobe`)
| nível | nome | cantos | bocas | semana | visita/mês | custo | antes |
|---|---|---|---|---|---|---|---|
| 1 | o Fogo Aceso | 1 | 1 | 5 | 10% | - | - |
| 2 | a Porta com Nome | 2 | 2 | 8 | 20% | 120, 12 blocos, matéria | 5 peças vendidas |
| 3 | a Casa do Ofício | 3 | 3 | 14 | 35% | 350, 24 | uma Rara e alguém à mesa há 28 dias |
| 4 | a Forja Falada | 5 | 5 | 24 | 50% | 1000, 45 | uma Épica ou aprendiz Treinado |
| 5 | a Forja que Ensina | 6 | 7 | 40 | 65% | 2500, 80, uma matéria com nome, Épica ou melhor | um aprendiz o passar e ele dizer em voz alta (a letra `a` do dia), ou uma Única; nunca, se souberam que assinou obra de aprendiz |

- O nível 5 pede o módulo de materiais (área 1). Sem ele, a recusa vem antes de qualquer prata.
- A bancada da casa só soma quando é melhor que a do lugar. Casa 91 dias acima do lugar por 2 ou mais: a oficina do lugar sobe 1.
- Atraso: a cada 14 dias sem pagar, a casa desce um degrau (saem o último canto e a última boca). No nível 1 vale a regra de sempre (28 dias). A perda se conta uma vez só. No dia em que a bolsa não dá a paga, a mesa diz quanto faltou; daí em diante toda tela diz a mesma frase: atrasada desde que dia, e o que cai em que dia.
- Bolsa que só dá a casa: os cantos que comem (brasa, burro, mastim) calam e quem não recebeu espera uma semana antes de ir.
- O que custa caro avisa antes: `casa sobe`, `casa desce`, `casa canto LADO`, `casa filial`, `casa larga` dizem o preço (ou a perda) e só valem com `sim` no fim. Obra já paga segue com o mesmo comando, sem `sim`: os blocos feitos ficam guardados, e a tela diz quantos faltam. Fechada a obra, a tela diz PRONTO, e o corpo só avisa; PAROU é só quando falta bloco. Casa perdida na noite do meio: a obra fica por fazer, e diz-se.
- A casa que desce um nível, por atraso ou por `casa desce`, não perde a obra paga: ela fica guardada, com os blocos feitos, parada até a casa voltar ao nível de quem a abriu; a tela diz isso no aviso de atraso, no aviso do `casa desce`, na queda, em `casa ver` e na MESA. De volta ao nível, o mesmo comando segue de onde ficou, sem pagar outra vez. Obra paga só se perde em `casa larga sim`, com a casa que não voltou em 182 dias, ou com a morte de quem tocaria a filial; e então a tela diz quanta prata, quanta matéria e quantos blocos foram.
- O canto que a noite leva no meio do conserto: o trabalho para naquele bloco, a tela conta os blocos que passaram, e a matéria não se gasta.
- Calote que perde a oficina: se ela voltar em 182 dias, volta um degrau abaixo.

## Os seis cantos (um lado por canto; trocar refaz a obra)
fogo: `brasa_velha`, `fole_burro` · bigorna: `pedra_viva`, `bigorna_carro` · porta: `balcao`, `porta_fundos` · guarda: `arca_funda`, `mastim` · mesa: `mesa_comprida`, `quarto_trancado` · alto: `sino`, `patio`.
Cada um diz na tela o que faz, o que cobra e o preço. Calado: `casa conserta LADO` (os blocos se acumulam; a matéria só sai no fim; se ela faltar então, a tela diz o que falta, e com ela basta mais 1 bloco).
Numa obra, a área soma no máximo +5 (matéria Épica para cima) ou +7 (abaixo).

## Gente (`casa posto PESSOA POSTO`, depois `... sim`)
aprendiz, oficial, caixeiro, vigia, fogueiro, mao_velha. Sem `sim`, só a chance e o que se vai gastar. O oficial, com você fora, gasta 2 de metal por mês da sua bolsa (a tela diz quanto é em prata hoje), e a peça pode se perder. Aprendiz é o mesmo de `legado.py`, e mora só na lista de lá; os outros postos, só na casa.
- Quem é da casa entra por uma porta só e sai por uma só, por qualquer motivo (o nível que desce, duas semanas sem paga, o recrutador, `casa solta`, `casa porta`, a morte, a casa perdida). Quem saiu não cobra, não gasta metal, não bate peça e não abre balcão. Casa perdida: a gente vai embora, e a casa que volta, volta vazia.
- Quem está fora (o recrutador, 28 a 56 dias; a mão velha que larga o avental, 28 dias; viagem, sumiço) continua da casa, com o lugar guardado, mas não trabalha, não aprende, não recebe e não atende; `casa ver` diz "fora", e `casa porta`, `casa licao` e os gestos com essa pessoa são recusados até a volta, que a tela diz.

## Balcão
`casa vende PEÇA barato|justo|caro`: 70%, 80% ou 100% do valor, com 45%, 30% ou 18% de chance na semana, no máximo uma venda por semana, e ela conta no teto de compras do mundo.
Quem compra tem de ter a prata, estar perto e não ter igual: o mercado de uma vila se enche (cerca de uma dúzia de fregueses).
Com o personagem em casa e sem caixeiro, o freguês espera `casa vende sim|nao` (7 dias calado vende; se o freguês se foi para mais de 2 trechos, ou está fora ou preso, a venda não se faz, e diz-se). `fiado=PESSOA` paga em doze partes.
As partes de uma venda saem em ordem, cada uma do que sobrou: 10% do caixeiro (na casa de fora, 20% de quem a toca), metade do oficial que fez a peça, um terço de quem comprou a casa. O resto é do personagem, nunca menos de zero, e a frase da venda diz quanto levou cada um. As mesmas partes valem no fiado (tiradas de cada parcela, com a soma igual à da venda à vista), nos fundos (ditas antes do `sim`; o caixeiro não entra) e na loja da vila (só a metade do oficial que bateu a peça). Vale igual quando ele cala e os 7 dias vendem. Freguês que já não pode pagar vai embora, e isso se diz.

## Arca, carroça, mesa, quarto, sino, pátio
- `casa guarda|retira PEÇA|matéria=N`, com qualquer matéria que ele leva ou que está na arca, também a que tem nome (`ferro-do-brejo:1=2`, ou o nome que a tela mostra); a prata é `casa conta guarda|tira N`. Contar onde é: `casa conta PESSOA`.
- A arca pede o canto `arca_funda` de pé. Cabem 6 peças, 30 de matéria e 300 de prata. Ela fica no povoado em que foi enterrada: só ali se põe e se tira. Canto calado, ou casa que já não é dele: só se tira (sem a casa, 1 bloco de cava). Arca cheia não muda de lugar com a casa nova; vazia, abre-se outra, e ninguém sabe dela.
- A peça enterrada sai da mão dele: não se vende, não se dá, não se veste, não se conserta e não leva gesto, em cidade nenhuma, até `casa retira`. Peça que por outro caminho já está na mão de alguém não é da arca: não se puxa de volta nem se herda.
- Na morte, quem sabia da arca herda o que há nela, onde ela está: as peças ficam na terra até essa pessoa as tirar. O que ninguém sabe fica no chão.
- `casa arma` (1 bloco) arma a bigorna de carroça onde ele estiver; na estrada o bando vem com um a mais.
- `casa mesa` uma vez por semana: alguém deixa escapar o que quer ou teme. `casa mostra` e `casa acode` respondem ao quarto e ao sino.
- Pátio: obra Rara ou melhor batida à vista (fora do inverno) dá fama +1, uma vez por semana.

## Quem bate
Ladrão, cobradores do selo, recrutador, curioso, fugido, comprador da casa, a fumaça. Só vem com casa crescida (nível/canto) e só gente que existe e vive. A mesma pessoa não vem duas vezes com a mesma coisa.
A tela diz o custo de cada letra e a chance antes do dado. O que cada letra promete, custa e muda está na tabela `LETRAS` (visitas em `tabelas_oficina_viva.py`; voltas e dilemas em `tabelas_marca_viva.py`), e a prova confere as três coisas, letra por letra. Letra que muda de efeito muda na tabela.
Quem pode levar uma peça sua leva só a que a tela nomeou. Recrutador: a arma mais simples das guardadas, fora da parede, com o nome na letra; ela fica com quem vai e não volta; sem arma guardada a letra não aparece. Curioso mandado embora: 1 em 3 volta de noite pela peça que a letra nomeou; a guarda da casa vale contra ele como contra qualquer ladrão, e, se levar, abre-se a porta do ladrão com as três letras; peça que já não está na guarda não é trocada por outra. `casa ver` diz qual peça um ladrão levaria hoje.

## Para narrar
- A casa é lugar: quem come à mesa tem nome, cansaço e opinião. Perda se conta com o que foi e quanto.
- Visita é uma cena curta: quem é, o que pede, o que se vê. O motivo que o personagem não sabe não se diz.
- Balcão: o freguês é uma pessoa do mapa; quando não há comprador, diga que ninguém dali tem essa prata.

## Acertos (valem por cima do de cima)
- `casa fundos PEÇA` mostra o preço e o risco; só vende com `casa fundos PEÇA sim`. Quem compra vem de até 3 trechos de estrada; sem ninguém ali com a prata, hoje não há quem pague.
- Casa vendida: quem comprou paga a semana da casa, leva um terço do que sobra de cada venda (ver as partes), e subir, canto e filial ficam recusados e não aparecem em `casa ver`, que diz de quem é a casa e o que ficou com ele. Morto quem comprou, a casa volta a ser dele na hora, e a semana também, e isso se diz.
- Fiado sem prata: a mesa diz quem não pagou e quanto deve (na primeira semana e de quatro em quatro).
- Guarda: o sino traz a rua (diz quem veio); o mastim que não segura marca a perna, e fica-se sabendo o nome (o salto passa longe dele).
