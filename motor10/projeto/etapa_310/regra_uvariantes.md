# A REGRA DAS ÚNICAS DAS 37 VARIANTES (Dia 310, a onda 2, parte UVARIANTES)

O texto para o `REGRAS.md`, o `GUIA_MUNDO.md` e o `MUDANCAS.md`. Quem junta as partes cola daqui (NN é o capítulo das habilidades únicas, que a parte do núcleo escreve; esta é uma seção dele).
Os dados: `dados/unicas/variantes.json`, uma habilidade por linha, no formato dos outros três. O vocabulário é o fechado (`cruzadas.json`): nenhum efeito, gatilho, preço ou limite novo.
**Nada disto roda ainda:** o núcleo (`unica.py`) já as lê, conta o limite e diz o texto; quem faz cada uma são os três domínios (luta, ofício, gente). Enquanto não fizerem, a mesa diz "o motor ainda não faz" e nada se paga.

---

## 1. O capítulo (NN.x)

NN.x **As únicas das variantes.** Cada variante do molde (`C:caminho:N`, 27 Comuns; `I:caminho:N`, 10 Incomuns) tem a SUA única, e não a da classe de que é a outra porta: o Gumeiro não faz o que o
Lâmina faz. Vale o que vale para todas: vem com a classe, desde a Recebida; cresce na Firmada e na Plena; dorme com a classe apagada; ninguém a ensina, copia nem herda. É uma ordem, com preço e limite.
A que é de fora da luta tem também um uso pequeno na luta, uma ou duas vezes por luta. O preço, o limite e os números de cada degrau: `python3 unica.py ver C:fio:1` (a chave da classe).

**As Comuns**

| Classe | A única | O que faz | Na luta (a palavra do `fazer`) |
| --- | --- | --- | --- |
| O Gumeiro (`C:fio:1`) | Sangue nos Olhos | corta a testa: o sangue desce nos olhos, e o outro golpeia pior até estancar | é a própria (`testa`) |
| O Esgrimeiro (`C:fio:2`) | A Meia-Volta | o golpe erra, e ele já está do lado aberto: mais Defesa contra aquele homem e mais acerto na resposta | é a própria (`gira`) |
| O Piqueiro (`C:haste:2`) | A Cancela | fecha o caminho com o pau: quem vinha correndo para, volta e fraqueja das pernas | é a própria (`cancela`) |
| O Marreteiro (`C:peso:2`) | A Porta Abaixo | derruba a porta com batente e tudo; da Firmada em diante, a luta abre com eles surpreendidos | racha o escudo (ou a arma) do outro (`racha`) |
| O Flecheiro (`C:tiro:2`) | A Pena de Coruja | empena flechas que não cantam: a sentinela cai, e o alarme não sobe | o tiro que não deixa reagir (`coruja`) |
| O Brasador (`C:forja:1`) | O Fogo do Vizinho | cuida do fogo da obra, dele ou de outro: o PROCESSO sobe, e o 1 que sair ali não conta | joga o tição: queima, e assusta o bicho (`ticao`) |
| O Bigorneiro (`C:forja:2`) | A Pedra do Rio Serve | conserta peça de metal sem forja, numa pedra, no ermo ou na masmorra; o barulho chama | entorta a lâmina do outro (`entorta`) |
| O Correeiro (`C:couro:0`) | A Correia na Cintura | amarra o grupo pela cintura: quem cai fica pendurado | puxa o aliado para junto dele (`cinta`) |
| O Peleiro (`C:couro:2`) | A Pele por Dentro | forra a malha e a placa com pelo: apagam a pena delas no andar escondido | joga a pele na cara do outro (`capuz`) |
| O Rastreiro (`C:caça:1`) | O Chão Não Mente | lê o chão sem teste: quantos, há quanto tempo, para onde, quem vai ferido ou à força | bate na perna que o outro poupa (`poupa`) |
| O Farejador (`C:caça:2`) | Cheiro de Gente | fareja a tocaia: não o pegam de surpresa (na Firmada, nem os seus) | luta pelo nariz, no escuro e cercado (`nariz`) |
| O Catador (`C:coleta:0`) | O que Ficou no Chão | cata a matéria Comum que ficou no campo da luta | atira o que está à mão e quebra o feitiço seguro (`apanha`) |
| O Raizeiro (`C:coleta:2`) | Come do Chão | dá de comer ao grupo com raízes; às vezes uma era a outra | a raiz-forte no nariz levanta o aliado (`arde`) |
| O Feirante (`C:comércio:1`) | Olha a Freguesia | grita na praça, e enquanto o olham os seus passam escondidos; a praça ainda lhe conta algo | tomba a banca: barra quem vem e cobre quem está atrás (`banca`) |
| O Cambista (`C:comércio:2`) | O Papel que Vale Prata | vende a uma loja sem prata e recebe em outra praça, com desconto e prazo | troca de lugar com o aliado, que entra batendo (`cambio`) |
| O Atador (`C:cura:1`) | A Faixa de Véspera | ata as juntas antes da briga: o primeiro filete de cada um fecha sozinho | corre até o aliado e fecha o corte (`aperta`) |
| O Mezinheiro (`C:cura:2`) | O Caldo Grosso | um caldo na noite do ermo: menos cansaço, mais coragem, a noite rende como cama | o resto do cantil devolve fôlego (`caldo`) |
| O Alambiqueiro (`C:alquimia:2`) | Nem Cabeça nem Cauda | guarda só o meio da leva: uma dose a menos, e cada uma cura até o dobro | o trago: coragem e dor de menos, mão pior (`trago`) |
| O Sinaleiro (`C:encanto:1`) | A Pedra Gêmea | parte uma pedra em duas: quem tem a outra metade o chama de onde estiver | o facho: o outro não se esconde, e os aliados acertam mais (`facho`) |
| O Entalhador (`C:encanto:2`) | O Santo de Pau | um boneco com a cara do dono fica com parte do primeiro feitiço que vier | ergue o santo: coragem e Firmeza para os colados (`santo`) |
| O Gatuno (`C:manha:0`) | Pelo Telhado | entra pelo telhado: a fechadura, a barra e o porteiro não contam; se falha, cai | passa por cima de quem está no caminho (`viga`) |
| O Ratoneiro (`C:manha:2`) | Um pelo Outro | troca o anel, a chave ou a carta do bolso por uma parecida; o dono demora dias a notar | a poção ou a bolsa do outro vai ao chão (`apalpa`) |
| O Rimador (`C:arcano:2`) | O Refrão | repete o feitiço do turno passado, mais barato e mais certeiro | é a própria (`refrao`) |
| O Orador (`C:fé:0`) | A Fala no Adro | fala no adro: se convence, um punhado de gente passa a gostar dele | a pregação: tira coragem de lá e põe cá (`prega`) |
| O Velador (`C:fé:2`) | A Lamparina Acesa | vela a noite acordado: ninguém é pego de surpresa, e os outros descansam | a luz no chão: morto, espírito e maldito batem pior (`lamparina`) |
| O Musgueiro (`C:verde:2`) | O Limo na Pedra | chama o limo na pedra: quem pisa ali escorrega, os seus também | é a própria (`limo`) |
| O Devedor (`C:pacto:2`) | Amanhã Eu Pago | põe o golpe na conta: a maior parte do dano só chega quando a luta acaba | é a própria (`amanha`) |

**As Incomuns**

| Classe | A única | O que faz | Na luta (a palavra do `fazer`) |
| --- | --- | --- | --- |
| O Talhador (`I:fio:0`) | No Mesmo Corte | bate no corte aberto: mais dano por filete, e cada filete corre mais | é a própria (`mesmo`) |
| O Hasteiro (`I:haste:1`) | A Ponta e o Conto | a ponta num, o conto no outro; e cercado ele não perde Defesa | é a própria (`conto`) |
| O Quebrador (`I:peso:1`) | O Elmo Amassado | amassa o elmo na cabeça do outro: tonteia e tapa a vista | é a própria (`elmo`) |
| O Arqueiro (`I:tiro:1`) | Quem Tocar Nele | vigia um dos seus com o arco: quem levanta a mão contra ele leva a flecha antes | é a própria (`vigia`) |
| O Foleiro (`I:forja:0`) | Dois Ferros no Fogo | no mesmo bloco de forja, conserta mais 1, 2 ou 3 peças | enche o peito: fôlego de volta, e ninguém o derruba (`peito`) |
| O Batedor (`I:caça:0`) | Um Trecho na Frente | vai na frente e volta com o que viu; o encontro fica mais raro, e a briga abre do jeito dele | acha a saída e leva os colados (`aqui`) |
| O Mascate (`I:comércio:0`) | De Porta em Porta | vende onde não há loja, com a prata dos moradores, e volta com verdades | larga a mala no caminho de quem o persegue (`mala`) |
| O Sarador (`I:cura:0`) | A Cadeira ao Pé da Cama | fica ao pé da cama o dia inteiro: a ferida anda mais depressa, e a febre tira menos | a correia nos dentes: levanta o aliado e tira o peso da ferida (`morde`) |
| O Fervedor (`I:alquimia:1`) | A Segunda Fervura | a leva que desandou volta ao fogo: rola o teste de novo, uma vez | joga a panela (`panela`) |
| O Traçador (`I:encanto:0`) | O Decalque | copia a runa de uma peça e a grava em outra, sem saber o feitiço | liga dois inimigos: o que um leva, o outro sente (`liga`) |

**As regras que elas pedem ao pé da letra**
- **O dado não se rola duas vezes.** A Segunda Fervura rola OUTRO teste, uma vez, e vale o segundo, seja qual for; a leva que já usou outra única ou o capricho não a aceita. Um Trecho na Frente rola o encontro antes de o grupo
  andar: é aquele dado que vale quando o grupo chega, e não outro.
- **As duas da botica param na poção Rara.** Da Épica para cima a leva rende 6: perder uma dose ali não custa nada, e salvar a leva valeria mais que a classe.
- **A prata vem de uma gaveta que existe.** O Papel que Vale Prata tira a prata da loja de lá; de Porta em Porta, das moedas dos moradores, nunca mais de um quarto da bolsa de cada um. Nenhuma prata nasce.
- **O que se troca não se vende** (Um pelo Outro): tem dono, e tem cara. Serve para abrir, provar, entrar.
- **Dois Ferros no Fogo é do grupo.** A peça de freguês só entra no jornal, e não se cobra à parte.
- **O preço em PV não mata**, e a conta de Amanhã Eu Pago também não: pode deitar o Devedor no chão, vivo.
- **Os seus também escorregam** no Limo na Pedra. O robô não o põe na própria casa.
- Os tetos são os de sempre: a TÉCNICA (+40%), o número fixo (±8), o estado no inimigo (até 3 turnos), a Pele por Dentro só até apagar a pena da armadura.

### As contas de mesa: nenhuma vira mina
Pela tabela de preços do motor (a loja paga 60 a 80% dos bens e 40 a 60% das peças; comprar custa 110%; um bloco de oficial paga 6, o de mestre, 10):

| A única | A conta | Fica em |
| --- | --- | --- |
| O que Ficou no Chão | 1 bloco, 1 por dia, só onde alguém tombou: 1/2/3 de metal Comum e 10/20/30% de um ser Incomum | 3,6 / 7,2 / 10,8 de prata por bloco vendendo a 80% (de osso: 1,2 / 2,4 / 3,6): o salário de um bloco, e pede uma luta antes |
| O Papel que Vale Prata | recebe 15/10/5% menos do que a loja daria, em outro lugar, até 40/120/360 | de 100 de mercadoria, 45 a 75 (sem o papel, 60 a 80): quem compra a 110 perde sempre |
| De Porta em Porta | a parte é a da loja; até 15/40/90 por semana em cada lugar, da bolsa dos moradores | revender o que se comprou perde 27% no melhor caso; escoa o que se fez ou achou |
| A Segunda Fervura | a leva Rara: 2 doses de 216, 288 de matéria; a segunda chance vale p × (1 − p) da leva | com 70% de acerto, +36 (Plena +73) numa leva que, comprando a matéria, dá −75: não a faz lucrar |
| Nem Cabeça nem Cauda | uma dose a menos em 2, e a loja paga preço comum | perde 5 / 29 / 173 de prata por leva (Comum, Incomum, Rara): só serve a quem bebe |
| A Pedra do Rio Serve | 5/7/9 pontos por dia, com a matéria do conserto | consertar para vender, a 60% (o Lendário em comércio): na Recebida e na Firmada, de −0,5 a −17 por bloco (a matéria custa mais do que a peça sobe); na Plena, +0,2 · +1,4 · +8,6 (Comum, Incomum, Rara), 1 bloco por dia: menos que o bloco de um mestre. A quem a loja paga 40%, sempre perde |
| Dois Ferros no Fogo | 5, 12 ou 24 pontos a mais no bloco, cada peça com a matéria dela | consertar para vender: de −0,4 a −60 por bloco |
| Come do Chão, o Caldo Grosso | não se vendem | poupam até 6/12/18 de comida por dia; o caldo gasta 3 de prata em erva e osso |
| Um pelo Outro, o Decalque | não se vendem; a gravação com o Decalque paga a essência, os blocos e o risco de sempre | nada a mais |

### A força das de luta (ESTIMATIVA, não medida)
Pontos de vitória no duelo de iguais, pela conta de mesa das cruzadas (com pesos de quem escreveu para os efeitos que ela não tinha), na Recebida/Firmada/Plena. Nenhuma luta foi rolada com elas.
A faixa: Comum 1 a 5 ao entrar, até 10; Incomum 3 a 7, até 12.

Gumeiro 2,8/4,1/8,8 · Esgrimeiro 1,6/3,7/6,6 · Piqueiro 1,8/3,8/8,0 · Rimador 1,5/3,0/5,0 · Musgueiro 1,3/2,7/8,1 · Devedor 2,2/3,1/7,0 · Talhador 3,6/4,4/9,9 · Hasteiro 4,3/5,6/9,6 · Quebrador 3,4/7,2/10,9 · Arqueiro 3,1/5,9/11,3

As de fora da luta não têm medida de duelo: o uso pequeno delas soma de 0,6 a 2,3 na entrada e até 7,0 na Plena (a mais forte, a Pena de Coruja). A prova de luta decide; o Arqueiro (Plena 11,3) e o
Quebrador (Plena 10,9) são os dois a olhar primeiro, por estarem perto do teto.

---

## 2. As linhas velhas a trocar

- `REGRAS.md:3291` (33.6): a parte do MUNDO acrescenta ali "as 37 variantes dos dois moldes (o capítulo NN)": acrescentar logo depois ", cada uma com a sua habilidade única (NN.x)".
- `REGRAS.md:3279` (33.5): depois de "e sobem pelo uso até o teto dela.", acrescentar: "Toda classe tem ainda uma única, que não ocupa vaga nem sobe pelo uso: cresce com o degrau da classe (NN)." (Se o núcleo já a trocou, não repetir.)
- `projeto/etapa_310/regra_mundo.md`, NN.6: "são Comuns e Incomuns com outra habilidade da lista da mãe" vira "são Comuns e Incomuns com outra habilidade da lista da mãe e uma única só delas".
- `tabelas_classes.py`, o comentário logo acima de `VARIANTES`: "nenhum número novo" deixa de ser certo: "a mesma régua do molde; a única de cada uma, em `dados/unicas/variantes.json`". (E o `proprias_de`, que dava à variante a única da classe de base
  enquanto este arquivo não existia, nunca mais cai nesse ramo: pode ficar, como rede.)

## 3. As linhas do GUIA_MUNDO.md (na seção AS CLASSES)

- A classe que é a outra porta de um caminho (o Gumeiro, o Peleiro, o Cambista...) tem a única dela, não a da irmã: `python3 unica.py ver CHAVE` diz a ordem, o preço e o limite. O Mestre diz à mesa o preço antes de o jogador dar a ordem.
- As que dão VERDADES (Olha a Freguesia, de Porta em Porta) e a que lê o chão (o Chão Não Mente): o Mestre dá só o que é verdade no save (`noticias.py`, a gente do lugar, o rastro); não havendo, diz que não há, e não inventa.
- Cada linha do catálogo traz em `narra` uma imagem de como ela aparece na cena: é o tom, não o texto a repetir.

## 4. A linha do MUDANCAS.md

- **As únicas das 37 variantes** (a etapa do Dia 310, a onda 2). **Por quê:** o jogador: "cada classe também deve ter habilidades especiais, habilidades únicas"; as 37 variantes nasceram na onda 1 com a única da classe irmã. **Novo:**
  `dados/unicas/variantes.json` (37 habilidades: 10 de luta, 27 de fora com um uso pequeno na luta), só dados, no vocabulário fechado. **Medido:** o conferidor dos dados, sem problema; a força de luta é estimativa até a prova do domínio LUTA.
