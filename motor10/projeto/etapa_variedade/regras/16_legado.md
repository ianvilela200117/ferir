# Área 16, parte 3: os aprendizes, a escola, a obra pública, a economia e o que fica

Código: `legado.py` e `tabelas_legado.py`, chamados por `oficina_viva.py`. Prova: `python3 provas_legado.py` (`longa` para a varredura grande).

## Os aprendizes
- Quem pode: 12 a 45 anos, mão de forja até Iniciante, com vaga na casa (nível 1: 1, nível 2: 1, nível 3: 2, nível 4: 3, nível 5: 3) e à mesa. Quem está fora (levado pelo recrutador, em viagem) não aprende, não rende e não abre porta até voltar; quem saiu, por qualquer motivo, sai da lista de uma vez, e se um dia voltar, as lições que sabia voltam com ele.
- O trabalho a meio com ele (a lição por acabar, a peça de quem morreu com o metal Raro já gasto) vai com quem sai e volta com quem volta, sem se pagar outra vez; com a morte dele, perde-se. Toda saída diz isso na hora; `casa solta`, `casa porta` e `casa desce` dizem antes, e então pedem `sim`.
- Cada um tem um sonho. O sinal dele sai na oficina; visto duas vezes, o caderno sabe qual é. Depois de uma estação ele pede o que quer (sim ou não, cada um com o seu preço). Negada a primeira arma, ele a faz às escondidas se houver 2 de metal comum na sua carga: a arma existe, e a fama cai 1.
- Treino: 8 por semana; as lições do fogo e do segredo dão 2 a mais. Chega a Treinado em cerca de 14 a 20 semanas.
- Lição é obra de dois: os blocos feitos ficam guardados na linha do aprendiz, e o mesmo comando segue até o fim (a tela diz quantos faltam). `casa licao QUEM obra` segue o que já está aberto com ele.
- Lições (`casa licao QUEM LIÇÃO`, 6 blocos dos dois, no máximo 5): fogo, malho (faz peça Comum com 2 de metal da sua carga, com você em casa; longe, espera; diz o talento), segredo (uma página sua vira dele), balança (serve de caixeiro e cobra 3 de prata por mês), nao (um dia ele diz não), erro (sem ela, sai com vício de ofício), nome (só depois de três).
- O que ele vê: dar, cobrar, recusar, calar, refazer, matar. Com 5 ou mais atos vistos, quem sai de casa faz como viu fazer.

## O dia
Só chega a quem leva a lição do nome, é Treinado e mostrou os três sinais (14 dias entre um e outro). Por semana: certo se a peça dele é de categoria maior que a melhor sua; 4% (8% se o sonho de passar foi ouvido) se a mão dele é igual ou maior; senão nunca. Calar é a letra b.
- O dia, os sonhos e o "não" respondem-se em casa, com o aprendiz ali; de outro povoado só vale calar (`b`). Se ele não está, a porta fecha, e o que ele queria dizer fica para a volta.
- a: admitir. Fama -2, ele ensina você (20 de prática e uma página).
- b: "faz outra". Ele vai embora em 4 a 13 semanas.
- c: pôr o seu sinal. Fama +3. 2% por semana de se saber (certo se ele tiver fama 10); sabido: até -6 de fama, os aprendizes vão embora, ele leva a mal, e não há mais quinto nível. A porta diz tudo isso.
- d: os dois, a mesma peça. A porta nomeia a ferramenta que ele perde se perder; só essa sai da mão, e se ela já não está com você a letra é recusada. Perder custa também 2 de fama.
- O dia, os sonhos e o "não": o que cada letra tira está escrito nela, e `provas_casa_letras.py` P7 mede no save.
- d: a prova. A chance aparece antes, pela mesma conta dos dados; 4 de metal comum; empate é seu; quem perde entrega o martelo.

## A casa de outro
`casa porta QUEM LUGAR [brasa|prata|martelo]`: ele abre porta (prata: 150). A recusa de quem ainda não tem mão diz só isso; o querer dele só se nomeia depois de você o ter visto (os sinais da semana). Levar prata ou o martelo pede `sim` no fim; sem ele, só se diz o que sai. O vício de ofício fica com a mão que ele tem de verdade, também abaixo de Treinado. Uma ação por semana, entre todos os que saíram, conforme o que viram.

## A escola e a obra pública
- `casa escola funda QUEM paga|precisa tudo|porta nada|casa`: casa nível 4, um aprendiz com porta, um mestre Treinado que fique, 600 de prata (o lugar que tem prata dormindo paga metade), 30 blocos. Turma de 3 a cada 182 dias. Cada 6 formados tiram 5% do preço da peça Comum e Incomum do reino, até 15%. Na casa "precisa", você paga o pão: 3 por aluno por semana. Com o mestre morto, preso ou longe a turma para, o pão não se cobra e `casa escola` o diz; quando ele volta, a turma perde só os dias parados; aos 28 dias sem mestre, fecha. A jura pesa a cada turma que sai: `nada`, e na guerra os formados fazem três lanças (metal da loja de lá) para o lado de caixa mais cheio, que paga e soma 1 na conta das armas; `casa`, e a praça diz que ele responde, mas 1 vez em 4 alguém quebra a jura e vêm cobrar dele (fama -1). Sem o mestre, fecha em 28 dias seguidos; se ele volta, a conta recomeça do zero, e isso se diz. A fundação pede `sim`; a obra guarda os blocos, e `casa escola funda` (ou o mesmo comando) segue.
- `casa publica K` diz o preço, e começa com `sim`; diz o que pagou, os blocos ficam guardados, e o mesmo comando segue. As obras: poco (+8% de comida), ponte (uma estrada 1 bloco mais curta), portao (+1 de resistência), balanca (preço entre 0,6 e 1,7 da base; mercadores não gostam), forja_povo (+1 de oficina no lugar), muro (fama -2). Onde a prata dorme, o lugar paga 70% e parte volta a você pelos blocos.

## A economia
- A prata de um lugar "dorme" quando passa de 3 por cabeça (contada em 4 por habitante). Gasta até a metade, o lugar cresce 5% em 182 dias.
- Os ventos (no máximo dois): fome de ferro, carvão caro, sucata, moda, requisição. Valem o fator mais longe de 1 entre o do vento e o do reino, entre 0,6 e 1,8. `casa publica preco` mostra; `casa publica preco RESPOSTA` responde (segurar, acompanhar, subir; entregar, esconder, forjado).
- Peça Rara para cima, com essência, nascida depois da entrada, pede cuidado a cada 182 dias (`casa cuida PEÇA`; 1 de matéria: a de nome da peça, na categoria dela, ou a principal da peça, Rara; blocos iguais à categoria, guardados se o corpo parar). A falta só pesa quando a área dos materiais estiver no jogo.
- `casa cuida fogo`: o Fogo Novo do inverno, 40 de prata, com você em casa (longe, não se põe a mesa e nada se cobra); a vizinhança lembra.

## O que fica
- `casa testa oficina|livro|martelo QUEM` (com testemunha); `casa escreve` (4 páginas por bloco; só o escrito passa); `casa conta guarda N | tira N | QUEM` (a arca: o canto, os tetos e o lugar estão na parte 1; quem não sabe dela não a acha).
- Sem testamento, a lei da terra: parente, a melhor mão (Grundar) ou quem estiver presente (Mares).
- Os aprendizes ficam com o herdeiro se gostavam de quem morreu ou se o sonho era ficar.
- O que só o morto levantava não passa ao herdeiro, e a herança diz cada perda: a obra pública por acabar e a escola em obra (a prata, a matéria e os blocos), e a escola aberta, que fecha.
- O martelo herdado soma 5 na primeira obra; a última obra inacabada soma 5 numa igual, por 182 dias.

## Acertos (valem por cima do de cima)
- Requisição com você longe de casa: ninguém leva nada, porque o metal anda com você. Diz-se uma vez; quando você volta, tem uma semana para responder. Se o vento acabar antes, passou.
- Guerra ao lado: o vento é fome de ferro ou requisição (sorteio). Requisição: o senhor quer 1 em cada 10 do metal que ele leva (ao menos 1). `entregar`: leva, e quem manda ali fica lhe devendo um favor (um degrau a menos no próximo pedido, uma vez). `esconder`: 1 em 5 de acharem, e então levam o dobro. `forjado`: 3 blocos pesados na bancada, levam o metal batido, e fama +1; o metal separa-se no primeiro bloco (o que a semana gastar no meio não é dele), e volta à carga se o trabalho não acaba. Calada uma semana: levam, e ninguém fica devendo. A mesa e `casa publica preco` dizem tudo isso antes.
- A fama escrita na escolha e na resposta é a que a ficha leva: não desce de zero, e com zero nada se anuncia.
