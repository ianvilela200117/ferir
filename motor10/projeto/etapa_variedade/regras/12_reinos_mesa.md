# 12 · A MESA DOS CINCO: a semana, Belogar no meio, a guerra e a arma dele nela (reinos_mesa.py)

## A regra
1. **Um humor por par de reinos**, de −5 a 5. Lê-se em palavra: aliados (3 ou mais), trato (1 e 2), frio (0 a −2), porta fechada (−3 ou menos). Oito semanas sem nada entre os dois, e ele anda 1 para o de sempre. Aliados e trato entregam procurado um ao outro; frio, não. Porta fechada põe 1,4 no preço da matéria própria do outro.
2. **Oito motivos de briga**: matéria proibida, dívida vencida, abrigo de procurado, sangue de nobre, casamento quebrado, espião preso, pedra da divisa mudada, refém não devolvido. No máximo três acesos por par; o que ninguém alimenta apaga em 180 dias. **Guerra pede dois acesos e porta fechada**, e só vem por ultimato.
3. **A semana é uma notícia só**: um sinal de fora, ou um lance que cai, ou um lance que se abre, ou uma linha da vida deles. O reino de que ainda não se ouviu falar não joga.
4. **O lance** é uma coisa em curso entre dois reinos, com dia marcado. No máximo dois em curso, e um só tocando Belogar. No dia, 2d10 mais o peso contra 9; o peso, que ele e as casas empurram, para em 3 para cada lado: de 45 a 90 em 100. A tela diz o dia em que acontece e a chance de hoje (o que perdeu a vez, "a qualquer dia desta semana"); quem não ouviu falar dos dois lados vê "?".

| Lance | Dias | O que faz ao cair |
|---|---|---|
| caravana | 14 | humor +1, e coisa de lá no estoque da borda |
| casamento | 28 | humor +2; a casa ganha apoio de fora. Desfeito: −1 e um motivo (com Quitânia, é contrato: paga-se a multa) |
| pão emprestado | 21 | comida para 40 dias, e a vila deve 1 de prata por cabeça em 84 dias; vencida, vem um cobrador morar lá |
| troca de procurados | 14 | humor +1; as duas listas viram uma por 90 dias |
| ponte que fecha | 14 | humor −1; 42 dias de matéria mais cara |
| gente que pergunta demais | 21 | metade das vezes vê o próximo lance do outro; na outra é pega: −1 e um motivo |
| mão de ferreiro comprada | 21 | o ferreiro vai embora, e a oficina cai 1 até haver outro. Se for ele, vira pedido na caixa |
| gente que chega | 14 | 10 a 40 pessoas na borda, uma delas com nome |
| briga de divisa | 14 | humor −1, um motivo, dois bandidos a mais na estrada |
| ultimato | 21 | guerra. O conselho pode ceder: 300 de prata, e um motivo a menos |
| trégua | 14 | 90 dias de paz, humor +1, um motivo a menos |
| perdão antigo | 28 | humor +2, uma vez por ano; o procurado dos dois lados desce um passo (prêmio, cartaz, aviso, limpo) |

5. **O que ele faz num lance de que ouviu** (`reinos.py lance N`), cada coisa uma vez: `fala` com quem decide (pedido grande, com a chance dita antes; ganhou, 2 para o lado que quis) · `da ITEM` (Rara 1, Épica ou melhor 2) · `conta` a quem perde com aquilo (1 contra, e em 14 dias o outro lado sabe quem contou) · `apaga` ou `acende` um motivo, com o que ele pede, na mão e no lugar · `olha` de perto (Percepção contra 26, um bloco), e `prova`, se achou o que dizer. **Apagar um pé derruba o ultimato sem dado, e acaba a guerra que já começou.**
6. **As quatro casas** votam casamento, entrega, porta fechada, perdão e ceder a ultimato: cada uma puxa para um lado, e o voto muda com o apoio de fora, com a amizade dele com o senhor que ele procurou, e com a arma dele na mão do senhor. Empate é não. O conselho empurra o lance 2; não o proíbe. (Ceder é a exceção: aí ele decide.)
7. **A coroa partida**: uma casa senta, outra tem o papel. O que um selo dá, o outro desfaz em 28 dias se ganhar, a não ser que se resgate (`resgata`: 100 de prata ou uma Rara). Fecha de três jeitos: a guerra das casas chega ao fim; é barrada, e fica quem senta; ou **a regência** (`coroa fala NOME`): três dos quatro senhores aceitam um ano sem rei, manda o mais velho, os dois selos valem, a guerra para, e todo reino gosta (+1).
8. **A guerra que toca Belogar** é uma frente comum na vila da borda, com seis passos: a investigação, a missão e a notícia de sempre valem. No sexto, a bandeira muda: o lugar não queima, muda de lei. Uma por vez, nunca antes de 90 dias da entrada, nem sem ele ter ouvido o ultimato (espera 14 dias, uma vez). Entre dois reinos de fora: uma batalha a cada 14 dias, e três vitórias acabam. Grundar nunca avança: fecha a Porta, o metal vai a 1,5, e um anão de nome por mês vai embora, até um inverno.
9. **As armas** (`reinos.py arma ITEM para=LADO` diz a conta: o que o caixa do lado paga hoje, quanto falta, o que cada paga daria no lugar, e os pontos; com `vai` no fim, entrega): três Comuns do mesmo dia valem 1, duas Incomuns 1, Rara 1, Épica 2, Única 3, Lendária 4. A soma vira ponto: 2 dá 1, 5 dá 2, 9 dá 3, e daí não passa. Cada ponto da defesa compra umas sete semanas. Vale igual na guerra das casas. **Arma não ganha a guerra: dá tempo de tirar um pé.**
10. **A paga**: 60% do valor, até metade do caixa do lado; o que falta, em `perdao` (se aquele lado o procura), `voto` (se quem recebe fala por uma casa que ainda não lhe deve a palavra) ou `materia` (se há). Onde não há o que dar, ou não falta nada, a tela diz antes, e a entrega é recusada sem mudar nada. `graca` é o que mais se lembra. O capitão pede pela caixa seis Comuns em 14 dias, ou uma Rara em 28. Os outros ferreiros também armam: três lanças por mês.
11. **O lado que perde** tem 1 em 3 de ter uma peça tomada: ela passa a valer para o outro, e quem a levava cai ferido (1 em 10, morto). Peça dele nos dois lados: a cada batalha, 1 em 4 de compararem as marcas (sem sinete, 1 em 10), e os dois capitães escrevem na mesma semana.
12. **A essência** da peça Épica ou melhor, na mão do capitão, do senhor ou do campeão, fala na guerra: a Épica e a Única uma vez, a Lendária sempre. Uma por lado; nenhuma passa de 5 com as armas. A oposta do outro lado cala as duas. O caderno escreve a página quando ele vê a batalha.
13. **Cinco jeitos de acabar uma guerra**: apagar um pé · o duelo dos campeões (`guerra duelo`: quem perde entrega a arma e recua 2; uma vez por guerra) · a regência · secar quem paga (o cofre de Quitânia; o contrato das Marés, `guerra cobre 300` na maré grande) · uma Mítica (`guerra acaba ITEM`), que cobra depois. E um de perdê-la bem: do terceiro passo em diante, `guerra abre LEI LEI LEI`: três leis de Belogar continuam ali.
14. **A vila que mudou de bandeira volta** por perdão entre os dois reinos, ou comprada (`resgata VILA`: 5 de prata por cabeça, com o humor em 0 ou mais).

## O defeito, a resposta, o mundo que também usa
Armar um lado é armar os dois: a peça tomada bate em quem a pediu. Quem conta segredo é sabido em 14 dias. Quem apaga um motivo entrega alguém ou alguma coisa. Os reinos, as casas e os outros ferreiros fazem os mesmos lances e a mesma conta sem ele: em 40 anos de prova sem jogador, houve 14 lances vencidos por ano, e guerra com Belogar em 18 de cada 100 anos.

## Como narrar
- O lance é gente parada numa porta: o arauto que lê devagar, a freguesa que pergunta pela renda do dote. O nome do lance não se diz.
- O humor nunca é número na mesa. É o preço do sal, a balança que voltou para a ponte.
- Quem decide tem precisão, não posição: um tem medo de dever, outro tem a vila com fome.
- Na guerra, contar pela arma: de quem era, na mão de quem está. A marca dele aparece antes de alguém dizer o nome dele.
- O ultimato tem dia. Dizer o dia, e deixar o tempo passar.
- A regência é o fim que nenhuma casa quer. Os quatro assinam sem se olhar.

## Um exemplo
Ermida Verde, fim de feira. O arauto do leste lê o papel na soleira da igreja: o que se deve, e até quando. Vinte e um dias. O capitão Nelo conta lanças, e faltam. O jogador pode bater seis delas; ou sentar com um escriba e refazer a conta que o arauto leu. A primeira coisa compra sete semanas. A segunda acaba com o papel.

## Os números que o Mestre pode dizer
Lance 2d10 contra 9 · fala 2, peça 1 ou 2, contar 1 · motivo 180 dias · porta fechada 1,4 · metal perto da guerra 1,25, com Grundar fechada 1,5 · trégua 90 · paga 60%, até metade do caixa · tomada 1 em 3 · Orvália 4, Marés 5, Quitânia 6 de força.
