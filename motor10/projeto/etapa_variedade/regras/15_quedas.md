# 15b. CAIR SEM MORRER (`quedas.py`, `tabelas_quedas.py`; prova: `provas_quedas.py`)

**Em uma linha:** perder a luta, a lei, a prata, o osso ou a casa não acaba o jogo; abre outro, com porta de saída em até 28 dias mesmo para quem não tem prata, amigo nem força.

Tudo sai por `python3 tramas.py ...`. `tramas.py quedas` mostra de uma vez o que caiu, em você e no mundo.

**Os freios.** No máximo duas quedas graves juntas (cativo, cela, sem oficina, degredo); a terceira vira dívida de 60, que soma à que você já tem com o mesmo credor. Entre dois cativeiros, 28 dias; do mesmo captor, 56; no ano, dois (depois disso só o roubam). O prazo do resto do mundo não para.

## O cativo
1. **Quando.** A luta contra gente acabou, o campo é deles, e você ficou caído ou se rendeu. Luta que acabou em acordo não prende ninguém (no acordo do objetivo, só quem ficou caído no chão). Bicho não prende. Na luta da cena, o Mestre usa `preso PESSOA por=... onde=LUGAR`.
2. **Quem prende.**

| Quem | Quando | Leva | Preço | Larga |
|---|---|---|---|---|
| salteadores | o bando tem 3 ou mais, e dá para ver que você tem ofício: dizendo (`render dizendo o ofício`, na luta), guardam sempre; só à vista (fama 10, ou duas peças sem uso na carga), 1 em 4, e no resto roubam e largam | a peça mais cara das mãos ou do corpo, além da metade da prata | 7 diárias | 4 em 6; senão, "só mais uma semana" |
| soldados de casa | você veste a cor de um lado, na estrada do outro, com guerra | as armas, que voltam na saída | 14 diárias | sempre |
| quem jurou vingança | já perdeu para você, ou tem rancor 60 | nada | não quer prata: quer UMA coisa (`cativo` diz qual; `cativo aceita`) | sempre |
| os homens do credor | dívida vencida há 28 dias (1 em 3) | nada | a dívida e metade; paga, a dívida acaba | 5 em 6 |
| gente de culto | o Mestre diz | a peça benta e o remédio | não se compra | no Dia 14 há um rito: você começa solto e sem arma (`cativo rito`) |

3. **A diária** é a sua se você **disse** quem é; 8 se **calou**. Preço mínimo 40. Com fama 25 ninguém cala. A peça tomada volta se, com o resgate, vier metade do valor dela.
4. **Um verbo por dia** (`tramas.py cativo VERBO`):
   - `diz` ou `cala`: só na primeira noite. Dizer: preço inteiro e vigia +1. Calar: vigia −1; 1 em 10 por dia, alguém o reconhece e o preço dobra, uma vez. Qualquer outro verbo na primeira noite é calar. A tela diz os dois preços só quando há preço; onde não se compra a saída, diz só o que muda na guarda.
   - `carta PESSOA [nao_venha]`: a cada 3 dias. Afeto 30 ou laço, com a prata: paga. De 15 a 29: até um terço da bolsa. Abaixo: silêncio. O que ela pagou vira dívida com ela, sem juro, 91 dias. Onde não há preço, a carta não se oferece: só vale com `nao_venha`. `espera N` mostra na hora o que chegou nesses dias. Sem preço (ou sem poder comprar a saída), a tela a oferece como "dizer a alguém que não venha".
   - `forja`: pede mão de forja, e um captor com fogo ou com preço (nem o jurado nem o culto): a tela só oferece `forja` e `torto` a quem o comando aceita. 3 blocos pesados, abate uma diária. A cada 3 dias sai uma arma, até 3 (veja "As armas dele").
   - `forja torto`: 2d20 + Astúcia + 3 × a mão de forja contra 30, uma vez por arma (a tela do `cativo` diz a chance, e não a oferece com a arma da vez já rachada): a arma parte no primeiro golpe que acertar. Falhou: ferida leve, vigia +2, e longe do fogo.
   - `olha`: a fuga fica 3 mais fácil, até 3 dias. No segundo, você aprende onde o bando dorme (`tramas.py pouso ESTRADA`, quando sair).
   - `conversa` e `atende`: três dias de conversa e o desejo atendido, e o guarda dorme: a fuga não rola. O que ele quer custa: um anzol, 1 de metal (sem metal seu, o deles, e 5 a mais no preço) e um bloco de forja; uma carta à mãe, saber escrever (quem se dizia diarista, e escreve, passa a valer o dobro); o próprio nome, duas lições (quatro, se você também não sabe as letras: aprendem juntos). E tem volta: em 28 dias se sabe o que houve com ele, que foi castigado, ou bate à sua porta e cobra 20 de prata; e aquele captor, por 182 dias, põe mais um de vigia em quem prender. Gente de culto não conversa.
   - `foge agilidade|astucia|forca [so]`: contra 24 + 2 × a vigia + 4 × as falhas − 3 × o que olhou; Força, +10; quem veio junto e está com ferida grave, +5 (`so` tira). Na primeira noite a conta já é a de quem se cala. O número e a chance da tela são os do dado. Uma vez a cada 3 noites. Passou: sai com o que veste. Falhou: ferida leve na perna, vigia +2. `so` deixa os outros, e isso é farpa.
   - `paga N`, `espera N`.
5. **Vêm buscar.** Quem lhe quer bem (40) ou tem laço, e luta (mão de arma 4), vai uma vez, 2 dias por estrada depois. Passou: você sai com tudo. Falhou: volta ferido, ou fica também. `nao_venha` na carta segura a pessoa.
6. **No Dia 28** soltam-no de qualquer jeito, e a **argola** fica no pulso. A casa solta com jura: por 91 dias, vender arma na praça do outro lado, em guerra, faz de você procurado. O credor manda a dívida ao braço: trabalho.
7. **As armas dele na estrada.** Enquanto houver, até 3 salteadores daquela estrada lutam com arma uma categoria melhor (nunca passa de Rara), e a tela diz "esse martelado é seu". Vencido o dono, ela é sua de novo. Enquanto não, a cada 28 dias pode matar alguém ali, e quem perdeu sabe de quem era o martelo.
8. **Ao contrário.** Quem se rendeu a você, com nome: `prende PESSOA` leva em vez de largar. Come 1 por dia. `entrega PESSOA casa` (a família paga até 7 diárias) ou `solta`. No dia 14 a lei pergunta; no 28 ele foge.

## A cela
1. **Dias:** grau 2, 7; grau 3, 28 (em Belogar; fora, a conta do reino). O terceiro cepo na mesma vila em um ano já é cela.
2. **A oferta do senhor** (`tramas.py cela`): `cumpre` · `fiador PESSOA` (cargo, ou 100 de prata, e afeto 20; preso de novo em 182 dias, é ela quem entra) · `obra comum|incomum` (2 dias de forja abatem 2; 3 dias, na Incomum, abatem 5; o metal é da guarda, e a peça também) · `ferro` (grau 3: sai hoje, com a marca na mão) · `troca` (grau 3: vira degredo de 364 dias; quem tem oficina é perguntado com quem ela fica) · `nomeia PESSOA` (só de quem você sabe um segredo: metade da pena cai, ela entra, e a casa dela não perdoa). De quem prende e de quem tem o papel, a tela fala sem pronome: o gênero é o da ficha, e o nome basta.
3. **Fugir:** `cela foge ATRIBUTO` contra 34 + a guarda do lugar ÷ 10; `cela olha`, −3 cada, até 3; gazua, −5; uma vez por semana. Você sai sem o que ficou na portaria (as peças e a prata: a tela avisa antes), e procurado. Cumprir a pena ali, um dia, devolve tudo.
4. **Quem divide a cela** é um só por pena, e a história é da pessoa: preso de novo com ela, é a mesma; história nova, gente nova. Três dias de `cela conversa` abrem o que dá: ver selo falso, o caminho da patrulha, a letra miúda, o osso que se quebra de novo, a história do lugar, ou nada. O que não conta: ?
5. **A visita,** uma a cada 2 dias, sem dado: o sangue, quem lhe é grato (paga a semana da oficina, trata a ferida), o credor (paga a fiança e soma à dívida), o freguês (a verdade ou a desculpa), o rival. Se ninguém serve, a mesa diz isso.

## A dívida em Belogar
1. **Nasce** do resgate, da fiança, da multa, da oficina comprada fiado, do papel que você assinou sem ler. Não tem juro. Ninguém empresta sem penhor além de 28 diárias.
2. **Vencida,** o credor chama pela caixa, uma vez por dívida a cada 28 dias: pagar · fazer o **serviço** · mais 28 dias (uma vez) · recusar. Duas recusas: ele leva a peça **mais barata que cobre a dívida**, das que não estão no corpo, e dá o troco até onde a bolsa dele vai (se nenhuma cobre, a melhor); sem peça, a oficina. A tela e a caixa dizem antes qual é a peça. Nunca a de herança.
3. **O serviço** (`tramas.py servico DÍVIDA`) depende de quem cobra: a mão por três dias, sem assinar (abate três diárias), uma arma para alguém que você não conhece (abate o preço dela), ensinar uma página do caderno (80 ou mais), levar um pacote fechado (60), cobrar de outro (Vontade contra o que a tela diz, com a chance: metade do que trouxer), calar uma coisa (100; se o segredo sai pela sua boca dentro do prazo, a dívida volta, e só se cala por um de cada vez), ficar do lado dele (80), servir a mesa dele (tudo, e −3 de fama). Cada um cobra depois o que está escrito nele.
4. **O papel muda de mão** quando o credor morre, empobrece, ou se cansa (1 em 8 por semana, depois de 28 dias): vende por 80%. O rancoroso só aceita a prata inteira, ou a vergonha; o senhor não aceita prata antes de 28 dias. `papel DÍVIDA AMIGO` pede a um amigo que a compre.
5. Morre quem deve: a dívida vai ao herdeiro.

## O osso que fecha torto
1. **Sem surpresa.** Cada dia de ferida grave aberta em que você lutou, forjou pesado ou dormiu no ermo conta 1; o dia em que foi tratado tira 1. A tela avisa a partir de 3. Quando a ferida fecha: até 3, limpa; 4 a 6, torta 1 em 4; 7 ou mais, torta. Quem repousa nunca chega lá.
2. **A sequela e o arrimo** (`arrimo PARTE [em=PESSOA] [por=PRATA]`: 4 blocos pesados numa oficina, mão de forja 4, sem dado):

| Parte | Sem arrimo | Arrimo e matéria | Com ele | O que custa |
|---|---|---|---|---|
| braços | acerto −1 | luva de aro: 2 de metal Incomum, 1 de couro Incomum | nada desarma | cada vez que segura, 1 de fôlego |
| pernas | defesa −1 | perna de mola: 2 de metal, 1 de couro | a primeira queda por ferida na perna, por luta, não derruba | 2 de fôlego quando segura; andar escondido −3 |
| tronco | fôlego −2 | cinta de lâminas: 2 de metal, 1 de couro | a primeira ferida grave no tronco, por luta, sai leve | noite no chão descansa metade |
| cabeça | iniciativa −2, e acerto −1 nas 2 primeiras rodadas | aro de testa: 1 de metal, 1 de pano, 1 de couro | firmeza +8 contra o que assusta ou cala | raio nele, +10% |

3. **Para outro,** só quem tem a mesma sequela, ou mediu aquele corpo (`mede PESSOA`, 3 blocos, afeto 10). Até 60 de prata; de graça, memória +4 e um favor devido.
4. **Livrar-se:** `requebra PARTE` (mão de cura 6 no lugar, ou o que o barbeiro da cela ensina): a ferida grave de novo, e 21 dias de repouso de verdade.
5. **As marcas na pele** não mudam número de luta, salvo a argola. A **mão ferrada:** guarda, escriba e mercador, no pedido grande, −6; ladino e quem já foi preso, +6; sai se o braço fechar torto por cima. A **argola:** coragem −2 na primeira rodada contra quem o prendeu, até você soltar alguém; com outro preso ao lado, a fuga fica 4 mais fácil.

## Sem oficina
Perde-se por calote (28 dias sem pagar), penhora, fogo ou tomada. Uma semana depois, alguém entra (o rival da praça, o aprendiz que você largou, um ferreiro de perto), ou a chave fica na taverna. **As voltas** (`tramas.py oficina`; a tela só mostra as que estão abertas hoje): `compra [fiado]` (150 e as semanas) · `desafio` (14 dias, uma peça de cada, a de maior valor fica; ganhando, quem entrou pode ficar como oficial por 56 dias: prepara as obras, por 5 de prata a semana, e sai com mágoa funda ou sem a paga) · `metade N` (28 blocos para quem entrou: dois nomes na porta, e um quarto do valor de cada venda é dele) · `pergunta` (2 blocos, Astúcia contra 26, com a chance na tela, uma vez por semana: se a perda foi torta, a página de quem a fez) · `prova PÁGINA` (só com a página certa, diante de quem manda, e nunca diante de quem fez) · `espera` (a porta fica livre 14 dias a quem pagar as semanas) · `refaz` (só o fogo: 6 blocos e 60 de prata em 28 dias; as vigas se pagam uma vez, e o que já subiu fica se o trabalho parar; enquanto esse prazo corre não há porta para comprar) · erguer outra. Enquanto isso, `oficina alheia N` é o jornal de sempre, e em 10 blocos ao lado de um ferreiro você aprende o que ele não conta. `avisa`: os fregueses dão mais 14 dias.

## O degredo
1. **Vem** da `troca` na cela, ou do Mestre (`bane PESSOA LUGAR DIAS`). Há 7 dias para arrumar a casa: `degredo guarda PESSOA fechada|aberta` (afeto 20). Sem guarda, a oficina é tomada.
2. **Fora.** A estrada recusa a chegada às claras. `entra LUGAR`: na chegada, Agilidade contra 22 + a guarda ÷ 10; até o dia virar, uma coisa e uma pessoa. Pego, ou se ficar: cela. Quando não é cela (você já caiu demais, ou outro responde), é multa, no máximo uma por semana, e a rua.
   **Saindo da cela num lugar que o baniu,** a guarda o deixa fora do muro, no povoado mais perto; se os 7 dias ainda correm, ou não há para onde, você tem ao menos 3 dias para sair. Ninguém volta à cela por ter saído dela.
3. **Volta-se** pela data; pelo pedido de alguém com cargo, depois de 28 dias (`degredo perdao PESSOA`); por uma missão do lugar cumprida de fora; quando quem baniu cai; ou porque outro assume a culpa (`degredo culpa PESSOA`, afeto 60: ela sai no seu lugar).
4. **A acolhida,** uma por degredo, com senhor de outra casa até 3 estradas: `bancada` (56 dias sem pagar, e um pedido depois) ou `cor` (o degredo perde a data).

## O mundo cai igual
Uma pessoa a cada 28 dias, no máximo: o mercador na estrada de bando, o ferreiro sem prata, o guarda que voltou ferido à ronda, o capitão na guerra. Em 14 dias paga quem lhe quer bem e tem; em 28 volta com a argola, e lembra quem não foi buscar. `resgata PESSOA` paga (numa ponta da estrada), e o `pouso` tira à força: favor de 3, e memória que fica.

## As medidas (prova de 26 de dezembro)
A saída de quem não tem nada: 28 dias nos captores, 14 no culto, 7 e 28 na cela, 5 a 14 na oficina, 7 na dívida. O banido que ficou parado, tentou à noite ou caiu com o bando, por sete caminhos: uma prisão e uma multa de 60, no máximo, em 130 dias, e livre em até 28. Mil vidas: nunca três quedas juntas. Quem viaja 1 em 4 dias em estrada de bando e luta sempre: 1,3 cativeiro por ano (nunca mais de 2); sem o freio do ano e dos dias, 1,4. Cada um dura até a fuga dar certo: de 3 a 28 dias, 5 na média. O osso: 0% em quem repousa, 12% em quem pega pesado um dia em cinco e se trata um em dez, 77% em quem teima. No duelo de iguais (14 a 40 mil lutas), sem e com arrimo: braços −3,4 e −0,4; pernas −2,8 e +0,7; tronco −2,5 e +0,1; cabeça −2,5 e +0,4 pontos. A prata do mundo não muda em nenhuma queda.
