# A arma vista de fora: o que o inimigo faz, a arma com nome e a ferida

Código: `armas_olho.py`; números: `tabelas_armas_olho.py`. Só vale em mundo que recebeu a etapa da variedade. Quem o jogador comanda nunca é levado por isto: aqui só se decide por quem o jogo decide.

## Reconhecer a arma

O quanto alguém sabe da arma do outro vai de 0 a 3 e sai da mão dele com a arma que empunha:

| Grau | Mão | O que sabe |
|---|---|---|
| 0 | 0 ou 1 | nada |
| 1 | 2 ou 3 | a família: tira o ferro que ficou cravado nele |
| 2 | 4 ou 5 | o tipo e o sinal: responde, uma vez ao mesmo dono a cada 2 rodadas |
| 3 | 6, ou 4 com a mesma família | o jeito inteiro: responde sempre que couber, e os dele, colados, sobem um grau até o fim da luta |

- Quem já viu o jeito ser usado nesta luta sabe ao menos a família. O que se viu vale para aquela arma: a sacada depois é outra.
- O desafeto que traz a lição daquela arma sabe o jeito inteiro.
- Cego, confuso ou no escuro sem luz: nada.
- Bicho: só o de instinto 4 ou mais, depois de ferido 2 vezes por ela, e só o grau 1.
- Sem fôlego, no chão ou encurralado, não se responde nada.

## As respostas (grau 2)

Duas espécies. As que gastam a ação ou o alvo dele (punho, corda, e a segunda resposta de adaga, martelo, alabarda e malho) e as que se fazem NO GOLPE em que o jeito ia valer: quem o conhece e tem 2 de fôlego paga 1, e até o fim da rodada aquele jeito não vale contra ele
(grau 2: uma rodada em cada duas; grau 3: toda rodada). Quem o jogador comanda contém quando manda: `conter o jeito` e `não conter o jeito` (sem ação; a ordem só aparece, e só é aceita, para quem conhece um jeito que está ali).

| Arma | Ele faz | Custo para ele |
|---|---|---|
| a Mão que Toma | laça a própria arma ao punho, com o outro a 2 casas | 1 ação |
| adaga | no golpe: dá o passo atrás junto com ele, e a adaga fere e não entra (fica 3 turnos do dono sem entrar); a quem já entrou, `livrar` | 1 de fôlego; ou 1 ação |
| espada na ponta ou no pomo | no golpe: fecha os braços sobre a junta; a ponta e o pomo não acham mais do que o corte acharia | 1 de fôlego |
| maça | no golpe: sai do ritmo do braço cansado; o golpe sem fôlego volta a errar como o de qualquer um | 1 de fôlego |
| machado | no golpe: gira o braço, e a guarda fica (o machado ficou preso ali do mesmo jeito: -4 nos outros) | 1 de fôlego |
| martelo malhando | no golpe: gira o corpo, e a peça não racha nem gasta; quem alcança bate nele | 1 de fôlego; o alvo que tinha |
| lança | no golpe: anda com o homem da frente entre ele e a ponta; o ombro volta a atrapalhar, e ele não fica pregado; quando derruba o da frente, já sai da ponta, e a lança não vinga | 1 de fôlego |
| montante | no golpe dele: entra no tempo da volta, e o cerco conta contra o montante; se fere, o giro para até ele golpear de novo | 1 de fôlego |
| alabarda fincada | no golpe: levanta a haste com o braço e passa por baixo, e a ponta não o segura; o mais fraco espera de fora e deixa o mais resistente gastar a reação | 1 de fôlego; uma rodada |
| malho no alto | bate em quem ergueu; com este preso ou no chão, sai de perto; e, quando cai, entra por baixo do cabo: a guarda conta, e o golpe perde metade do que juntou | o alvo que tinha, ou o turno; no golpe, 1 de fôlego |
| corda esticada | faz o contrário do que ela pede | a jogada que queria |
| besta | no golpe à queima-roupa: vira o corpo, e a proteção conta inteira | 1 de fôlego |
| quebra-lâmina | troca pela reserva de impacto ou de duas mãos | 1 ação |

Essência que se sente (fogo, veneno, sangue, podridão), falando na arma: quem está abaixo de metade do PV e colado recua, se deixa um dos seus mais inteiro na frente.

A frase do que ele vai fazer aparece antes, na tela, como qualquer outra intenção.

## A arma com nome

A arma tem nome quando carrega 3 feitos, quando o dono tem título ou quando é Única. Quem está do outro lado e mora aonde a notícia chegou (ou um em cada dois, se é bando de estrada) pode ter um olhar, um só:

| Olhar | Quem | O que muda |
|---|---|---|
| a mão | usa peça feita por alguém do outro lado, ou deve muito a quem a empunha | perde a primeira ação, olhando |
| respeito | guarda, ou mão 6 | não ataca o dono enquanto há outro ao alcance |
| cobiça | líder, mercenário ou rival com arma pior | vai atrás do dono |
| medo | de nível menor e pouca coragem | o medo cresce (mais com arma melhor) |

A arma que o jogador fez, na mão de um inimigo, aparece na linha dele com o que resta dela, se a marca na peça disser que é sua.

## A ferida (`armas_var.py le CORPO`)

Quem morre por arma com essência acordada guarda a assinatura no corpo.

- Lê-se até 3 dias depois, no lugar onde caiu. Custa 1 bloco.
- Teste: Percepção mais a mão de forja contra 26; a chance é dita antes do dado.
- Passou: a marca da ferida. O nome da essência só para quem já tem a página dela.
- Passou por 6: também a família da arma. Por 12: a mão que a fez, se foi a sua ou se você já teve peça daquele ferreiro (vale o que a marca diz).
- Silêncio no nível 3 não deixa nada. O tempo erra a hora em meio dia.
- Cada um lê cada corpo uma vez. Depois de 60 dias o registro some.
- Caça não conta: só gente morta por gente.
