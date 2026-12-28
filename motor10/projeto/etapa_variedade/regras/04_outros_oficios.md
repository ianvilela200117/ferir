# Área 4, parte 3: os outros ofícios e as mesmas mãos (`forja_outros.py`)

## Fazer (`forja_alta.py faz COISA [IID|PESSOA...] mat=MATÉRIA [conta]`)
A tela diz a chance e o custo antes; `conta` só mostra. É obra (`oficio.py continua`), sem apuro nem falha. O teste é o de passar (28 + 6 x categoria), pela mesma conta que se disse.
Nível = o da categoria da matéria, até 2. Nível 1 pede mão 2; nível 2, mão 4. Madeira usa a maior entre forja e coleta.
Falhou por 1 a 4: sai no nível 1; no que já era nível 1 (e no Avesso e no Tambor) volta metade da matéria de nome. Por 5 ou mais: a matéria se perde e a peça trabalhada perde até 5 de durabilidade (nunca quebra).
Blocos: os de gravar (1, 1, 3, 9...); flechas, metade, no mínimo 1. O material comum pedido vai até a categoria Raro.

| coisa | matéria de nome | comum | rende | o que faz |
|---|---|---|---|---|
| flechas | madeira, osso, metal | 2 madeira, 1 metal | 6 (leva até 12) | um golpe cada com a essência dela no lugar da do arco; até 3 por luta |
| gole | erva, peçonha (ou de sangue) | 2 erva | 2 (Épico: 1; leva até 4) | a essência no corpo até o fim da luta; deixa 1 borra |
| bainha | couro, madeira, essência diferente da arma | 1 metal | a peça | o primeiro golpe que fere fala a bainha; só se a luta não foi emboscada sua nem a segunda do dia; volta no dia seguinte |
| avesso | couro ou erva da essência OPOSTA, em armadura de matéria de nome | 2 couro | a peça | o defeito se cala; o poder fala um nível abaixo |
| tambor | couro que é pele de um bicho | 2 madeira | 1 | 1 ação, 1 vez por luta: bicho da espécie, ou menor, testa coragem contra 26 + 4 x categoria |
| tregua (só se faz com `sim`; sem ele, só mostra) | elo, vida ou sal | 4 comida, 1 lenha | 1 bloco, sem teste | quem comeu não entra em luta contra quem comeu até a alvorada |

Na luta: `atirar flecha de MATÉRIA em ALVO` · `beber gole de ESSÊNCIA` · `bater o tambor`.
Gole: a essência entra na conta do corpo como peça a mais (três vozes, a lei da briga). Com as vestes (área 6) no jogo: no dia seguinte, ressaca, -2 em coragem e resistência. Sem elas o gole não protege, e não há ressaca.
Fora da luta: `abre gole de E` (1 bloco, vale na luta de hoje). `da flechas|gole|tambor PESSOA` passa adiante.
Trégua: não come quem tem opinião -6 ou pior de você ou de alguém da mesa (a tela diz quem, antes e na recusa; nada se gasta). Luta com mais gente do outro lado abre sem quem comeu; só se nega se não sobra ninguém.
`quebra`: acaba a trégua (se a luta abrir, o Mestre decide a surpresa); o veneno da comida tira 10% + 5% por categoria do PV (nunca mata; a tela diz quanto antes de comer) e a notícia sai com o nome.

## A borra
`abre rio` (de graça, onde há rio): em 14 dias o povoado de baixo, vizinho por estrada e com rio, sente e a notícia corre. `abre enterrar`: 1 bloco.
No jarro: três da mesma essência, ou duas opostas, estouram na virada: 15% do PV de quem é da casa e está no lugar (nunca mata). A tela o diz enquanto há borra, e o recado diz quando estoura.

## Mandar fazer (`manda PESSOA COISA [IID] mat=M [prazo=já|dele] [olho=fica|deixa] [marca=sua|dele|duas] [sim]`)
Sem o `sim`, só mostra o preço, o prazo e a chance; com ele, fecha o trato e paga a metade.
Pessoa no lugar, sem outro pedido, opinião -2 ou melhor, mão bastante; um pedido seu por vez. Preço: blocos x o salário de bloco da mão dela (já x1,5; marca: dele x0,9 (a que vale se nada se diz; não leva o seu nome) · duas x1,0 (quem faz passa a falar bem de você) · sua x1,25 (saindo como se quis, +1 de fama)), metade agora. A matéria é sua.
Prazo: metade dos blocos em dias (já: metade disso, -4 no teste; dele: +4), mais 0 a 6 de fila. olho=fica: gasta metade dos blocos ali (até 4, ditos antes), +2, a mania não age.
A peça fica com o artesão: não se veste nem serve a encomenda. O dado rola uma vez, na virada do dia da entrega. `manda PESSOA busca` paga o resto e recebe.
Roubada de lá, a peça muda de dono e o pedido cai. O trabalho fica no lugar do trato, e é lá que se busca, esteja o artesão ali, noutra vila ou morto (a tela diz onde; se ele mudou, a casa entrega e a prata chega a ele). Artesão morto: `manda PESSOA busca`, lá, devolve peça e matéria (1 bloco) por 28 dias; depois a peça volta sozinha e a matéria fica com a casa dele; o que já estava pronto se paga e se leva como pronto. Dono morto: o herdeiro leva o pedido.
Manias (uma por artesão; "?" até o primeiro pedido): dá um ponto a mais, guarda o retalho, quer saber para quem é, corrige sem pedir, fala enquanto trabalha, assina por dentro, não põe a mão em peça que matou inocente, só com o dono presente, some três dias, não quer prata. Só a de "deixa" mexe em número.
Peça que não volta (1 em 20; Rara em diante 1 em 10; nunca com olho=fica): doença, penhor, um graúdo, sumiço ou não quer dar. O trato diz o risco antes. A linha da encomenda diz o que buscar custa e até quando: 28 dias; depois ela aparece na mão de alguém, com a história, e um recado diz de quem é. A peça que muda de dono no meio (roubada, vendida) também: o pedido cai, e a matéria e a entrada não voltam.
Desistir: `manda PESSOA desiste` diz o que volta; com `sim`, desfaz. A entrada não volta. No lugar do trato, a peça volta como era, e a matéria também, se ele ainda não acabou. De longe só se desiste do que não levou peça sua, e a matéria fica com ele. Do que não voltou (ou de quem morreu), usa-se `busca`.

## O mundo
Gente de nível 30 ou mais, às vezes, anda com três flechas de nome, uma bainha ou um gole, sempre do mesmo jeito.

## O gole hoje
Só ocupa uma das três vozes do corpo (enfraquece a oposta, soma no coro); a proteção vem com as vestes (área 6). O teto de 1,6 do corpo inteiro só se mede com as áreas 5 e 6 (`provas_forja_outros.py` diz PENDENTE; com as duas no jogo, FALHA se a conta não correr).
