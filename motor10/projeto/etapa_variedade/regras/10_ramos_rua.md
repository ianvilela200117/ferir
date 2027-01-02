# Área 10: balcão, folha, conta, jura (ramos_rua.py) e chave, altar (ramos_altar.py)

Ligados (11): Fiança e Novidade (balcão) · Selo e Folha Rasgada (folha) · Própria Conta e Conta Alheia (conta) · Jura Cobrada (jura; o outro lado já existia) ·
Chave de Casa e sem Telhado (chave) · Altar e Adro (altar). O texto de cada um na mesa está em `tabelas_ramos_rua.TELA` e `tabelas_ramos_altar.TELA`.

## Comandos
| comando | o que faz |
|---|---|
| `fianca PESSOA` · `fianca paga` · `fianca lugar LUGAR` | afiança (14 dias); paga a conta do afiançado que falhou; dá o nome a um lugar (remate) |
| `troca PESSOA` | vende a notícia fresca (até 12 de prata, da bolsa de quem ouve, a cada 28 dias); cumpre o dever |
| `novidade solta TEXTO` · `novidade leva LUGAR` | cria notícia (56 dias); leva a mais nova a outro lugar (remate, 14 dias) |
| `sela` · `sela PEÇA` · `soltar PEÇA` | cumpre o dever; cala e solta a essência da peça (remate) |
| `compra PESSOA PRATA` · `compra divida PESSOA` | paga conta alheia (5 ou mais); assume a dívida (remate) |
| `contrato PESSOA` | quem aceita paga por você um ano (remate) |
| `jura A,B paz\|fica` · `jura` · `jura cobra N` · `jura viu N PESSOA` | ouve, lista, cobra; o Mestre marca a quebra vista |

Feitiço calado (`selar`) ou arrancado: ninguém o escolhe enquanto durar, nem o robô.
Na luta: `selar` (sem ação, 1 por luta) · `arrancar o feitiço` (1 ação, 1 por dia) · `pago eu` / `paga NOME` (sem ação, 1 por luta) · `cobrar a jura de X` (sem ação, 1 por jura).

## Força (ganho em %, quem tem contra quem não tem; teto Firmada +5, remate +7)
| lado | 1x1 | 2x2 | 2x3 | lutas por célula |
|---|---|---|---|---|
| Selo | +1 / +1 | -1 / -1 | +2 / +2 | 1000 |
| Folha Rasgada (mago) | 0 / 0 | 0 / 0 | +1 / +4 | 1000 |
| Própria Conta | +2 / +2 | +2 / +2 | 0 / 0 | 1000 |
| Conta Alheia | 0 / 0 | -1 a 0 | -1 / -1 | 1000 |
| Jura Cobrada (só o remate luta) | +2 | +4 | 0 | 4000 |

Com a resposta em campo (ninguém lança nada): Selo 0, Folha 0. A Jura tirava 2 e 2 e media +7,0 no 1x1, no teto: agora tira 1 e 1.

## [muda], em relação ao desenho
1. Selo: `selar` não gasta ação (com 1 ação media -25% no 1x1). O que fecha: não lançar no osso.
2. Folha: o que fecha é não canalizar feitiço longo (não há aprender por estudo para vedar). [muda] Remate: quem teve o feitiço arrancado perde 2 ações no turno seguinte. Mago de dois feitiços e guerreiro ao lado, 2000 lutas: 20, -0,3 / +1,3; 60, -0,8 / +0,4; 120, +1,3 / +3,5.
3. Conta: "pago eu" e "paga NOME" enchem fôlego e Mana na hora (com devolução no fim da rodada o ganho era 0). O preço do próprio é PV máximo preso
   (5% por vez, até 20%), solto com 7 noites em cama. Quem paga por você fica com cansaço 3 por 7 dias.
4. Própria Conta, remate: compra só a dívida (não há pacto, maldição ou penitência transferível).
   Solto, a Própria Conta se solta com 1 noite.
5. Jura: só `paz` e `fica`; o Mestre marca a quebra com `jura viu`. Remate: -1 no acerto e na Defesa por 2 rodadas, sem ação (gastando ação, media -49% no 1x1).
6. Novidade: a venda é a cada 28 dias (desenho: 7), só com notícia ouvida ali há até 14 dias.
7. Fiança: o lugar com o nome dá +2 na fala (não há porta, fiado ou guarda para abrir).
8. Os FEZ são os da tabela do mundo. `promessa_cara` é cumprir uma missão que paga 30 de prata ou mais (1 em 4 das que o mundo abre); as 15 vendas também servem.

## Economia
Nada cria prata: venda de notícia, fiança paga e conta comprada só mudam a prata de mão. A diferença de valor em prata entre os dois lados de uma pergunta
não se mede (um lado não mexe com prata); o teto de renda nova é o da Novidade, 12 a cada 28 dias, tirada de quem ouve.

## Prova
`python3 provas_ramos_rua.py` (cópia do save; menos de 60 s) · `python3 provas_ramos_rua.py forca 1000 [lados,resposta]` (10 a 15 min).

# Chave e altar (ramos_altar.py)

| comando | de quem | o que faz |
|---|---|---|
| `dono PESSOA` · `dono solta` · `dono larga` · `dono segredo` | Chave de Casa | toma dono; ele fala à guarda que o segura (28 dias, e pensa 2 pior); devolve a chave (falta; no remate, uma vez sem falta); o segredo dele (remate) |
| `entra PESSOA` | Chave de Casa | 1 bloco, a cada 14 dias, onde o dono mora, em quem tem menos prata que ele: um sinal do que a pessoa esconde |
| `ordem` | Chave de Casa, Altar | cumpre a ordem aberta: 2 blocos, com quem a deu |
| `pouso` | Chave de Casa, sem Telhado | cama e prato de graça até amanhã |
| `anuncia PESSOA` · `some` · `da PESSOA` | sem Telhado | diz de quem vai tirar (56 dias; 7 para fazer); o povo o tira da mão da guarda (28 dias); dá metade do que tirou |
| `verdade quer\|teme\|deve\|esconde` | sem Telhado (remate) | devolve o que não deu, e a pessoa responde |
| `interdita PESSOA` · `retrata PESSOA` · `asilo` | Altar | o interdito (56 dias, com um fato); desfaz; 7 dias sem guarda naquele lugar (remate, 91 dias) |
| `reparte PESSOA` · `rua` | Adro | divide o cansaço (7 dias); a guarda vai embora (remate, 91 dias) |

Na luta: `repartir ALIADO` (Adro; sem ação, 1 por luta, 2 no remate): por uma rodada o golpe se divide entre ele e até 2 colados.

## O que o mundo faz com eles
Ladino, sacerdote e benzedeira de nível 30 ou mais têm o lado deles e o usam: o sem Telhado avisa e em 7 dias tira de 4 a 9 (do personagem também, se ele tem 80 ou mais no dia do aviso e 40 ou mais no dia), e dá metade;
o da Chave cobra 3 para o dono (do personagem, se o dono não gosta dele); o sacerdote do Altar interdita quem ele tem em -3 ou menos, por 28 dias; o do Adro leva metade do cansaço de quem tem 3 ou mais.
Quem está interdito não é servido ali por sacerdote, curandeiro nem benzedeira (magia e bênção), e luta com -2 de coragem.

## O que já se fez, para poder escolher
Chave: 2 recados ou vigias (`manha.py recado`, `olheiro`) para a mesma pessoa. sem Telhado: um furto de senhor, nobre, mercador, mestre de guilda ou capitão, ou sair de uma cela.
Altar: 5 bênçãos no mesmo santuário. Adro: 3 fora de santuário. (Bênção, água benta, arma benta e o Benzimento contam.)

## [muda], em relação ao desenho
1. Chave, "entra e sai das casas": vira o sinal do segredo (o motor não tem planta de casa). "Não o prende por menos que sangue": vira `dono solta`, uma vez por mês.
2. Chave, a ordem paga 1 de prata: com 3 eram 39 por ano contra 13 do sem Telhado (medido com manha de 2 a 6); com 1 são 13 contra 13 (1% de diferença; `valor`).
3. sem Telhado, "ninguém pobre o entrega por 91 dias": vira cama e `some`. O aviso tira 2 da mão enquanto corre. Quem tem oficina sua não perde a oficina: o que o lado abre dorme.
4. sem Telhado, "quem o recebe paga por ele": 1 em 4 vezes acham, a prata volta ao dono e quem a recebeu pensa 3 pior.
5. Altar, o fato é o segredo do caderno: com um sinal, 1 em 3 é falso; com dois, 1 em 6; inteiro, nunca. Falso, o interdito cai em você por 28 dias. Coveiro ficou de fora (não há).
6. Altar, asilo: a guarda espera o prazo. "Nem ferido" vira -2 de coragem em quem luta contra você ali.
7. Adro, "nunca aceitar prata por bênção": a gente do mundo não paga serviço; por isso, a cada 56 dias alguém oferece 12 pela caixa. Aceitar é falta.
8. Adro, a rua solta de quem segura por furto ou detenção leve; cela de verdade, não.

## Força do Adro (ganho em pontos; 2000 lutas por célula)
| 1x1 | 2x2 | 3x3 | 2x3 | 3x2 |
|---|---|---|---|---|
| 0 / 0 | +2 / +2 | 0 / +3 | +1 / 0 | +2 / +2 |

Com a resposta (corpos separados, ninguém colado): 0 no 3x3 (remate).

## Prova
`python3 provas_ramos_altar.py` (menos de 60 s) · `forca N` · `valor`.
