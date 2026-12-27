# 03. As feras (área 3, parte 1)

Código: `feras.py` (a quebra, as espécies novas, como se descobre, a semana delas) e `tabelas_feras.py` (os números e as frases). Prova: `provas_feras.py`. Os que têm nome: `03_chefes.md`. O núcleo: `03_nucleos.md`.
Tudo abaixo só vale no mundo com o marco da etapa da variedade. O que o jogador ainda não sabe sai "?" na tela, e fica "?" na boca do Mestre: o Mestre conta o **sinal** (o que se vê), nunca a fraqueza nem o hábito.

## 1. A quebra
- Cada espécie tem uma essência e **uma** outra que a quebra. A essência que quebra, na arma, rende +10%, +15% ou +20% (nível 1, 2, 3); no feitiço, ×1,15, ×1,25 ou ×1,35. A oposta da essência dela também rende, mas não quebra.
- Feitiço da mesma essência do bicho faz metade do dano, e o efeito a mais (arder, prender, derrubar, tirar o turno) não pega.
- Quem fica sem voz por um preparo ou por uma quebra não lança, e o que canalizava se perde.
- Além de render, a quebra **acontece**: cala um traço, põe um estado, assusta, racha a couraça ou põe fogo. O corpo pede um nível: 1 até o Raro, 2 no Épico e no Lendário, 3 no Mítico. Abaixo dele, só rende.
- Dura o nível, em rodadas, menos as vezes que já aconteceu nesta luta. No máximo três vezes. Depois, só rende.
- **Dois juntos:** dois do mesmo lado que tocam o mesmo bicho com a mesma essência na mesma rodada valem um nível a mais, até o 2.
- Bicho de água, no brejo, começa molhado por dois turnos: o primeiro fogo só faz névoa.

## 2. O que se tem na mão
`quebrar ALVO com MEIO`: 1 ação, até 2 casas, sem dado e sem ferir, com nível 1. Gasta da carga na hora.
| Meio | Essência | Gasta | O mas |
|---|---|---|---|
| tocha | fogo | 1 tocha | de noite, a última deixa todos no escuro; na chuva não pega |
| sal | sal | 1 sal | ferido seu até 1 casa do alvo não recebe cura nesta rodada |
| água-benta | luz | 1 água benta | cara, e só santuário faz |
| estaca | espinho | 1 lenha | quem a finca não anda neste turno |
| barulho | som | nada | pede metal na mão; com gralha por perto, conta um grito |
| água | água | nada | só com chuva, lama, água ou brejo |
| escuro | sombra | nada | apaga a própria luz: vale para os seus também |
| nome | mente | nada | só com o hábito dele no caderno |

Quando o meio quebra um bicho comum, ele perde **2 ações** no turno seguinte (não vale nas espécies novas nem em bicho de chefe). Longe demais, a tela diz a ordem inteira e a distância, e só do meio que você tem e que ali serve ("não agora: `quebrar X com sal`, chegue a 2 casas"). Outras ordens, só quando cabem: `bater chão`, `velar luz`, `fincar ARMA`.
Companheiro sem ordem usa o meio sozinho, se alguém do grupo sabe a página e ele tem o bem na carga.

## 3. Como se descobre
| Página | Como se escreve |
|---|---|
| o sinal | ver o bicho |
| o que o quebra | a primeira quebra que acontece, de quem for; a essência igual, que ele bebe; contada; espiada com sobra |
| o hábito | espiar; contado; a terceira luta com a mesma espécie |

- **Espiar** (`feras.py espia`): com o bicho à frente e sem ter sido visto. 1 bloco da procura na caça, 1 bloco na estrada, os lances de esperar na masmorra. Percepção e a mão da caça contra 23, mais 3 por categoria. Passou: o hábito; por 5, também a fraqueza. Falhou: ele vai embora. Por 10 a menos, na caça: ele viu você.
- **Preparar** (`feras.py prepara [ESPÉCIE] [alvo=NOME]`): usa o hábito, uma vez por encontro, antes do atacar; pede ter visto primeiro. Gasta na hora, e tem sempre um mas, que a mesa diz antes. O mas quase sempre é regra, e o motor o cobra: o que se perde no lugar (aço no chão, armadura, tocha, carga), o alvo que muda, a posição pior, quem mais chega, o bloco que passa (o que espera a noite gasta a hora, e a procura encurta). Quando é da história, e não da conta, a tela diz "Na cena, o Mestre julga": são doze, e é o Mestre quem cobra. Alguns preparos dispensam a luta. A poça copia quem foi mandado à frente (`alvo=NOME`), seja forte ou fraco, que vai sem arma na mão.
- **Perguntar** (`feras.py pergunta PID ESPÉCIE [página]`): quem caça, colhe, é do mato ou passou dos 60. Sabe das espécies dos ermos vizinhos, até a categoria 1, mais uma a cada 4 de mão de caça. Custa 2 de prata, vezes 3 por categoria, ou uma página sua que ele não tenha. Uma por pessoa por semana. Quem odeia você conta errado: a página diz "dizem que", não vale na luta, e a primeira quebra a corrige.
- **O que o encontro diz** (na caça, na estrada e na masmorra): sempre o que se vê. O que o quebra só aparece se está no caderno de quem lê; senão, "?". Ficha de bicho nenhuma conta sozinha a resposta.
- **O sinal na trilha:** no máximo um por saída, de quem mora ali e ele não conhece.
- **Uma voz conhecida no escuro:** `feras.py voz vai`, `voz cala`, `voz pergunta` (Vontade contra 26). No máximo uma em 60 dias. Quem está em cena nunca é imitado. O Mestre não diz de quem é.
- **A aposta do gigante** (`feras.py aposta braço|enigma|pedra`, depois do preparo): Força, Vontade ou Agilidade contra 32. Ganhou: passagem, e uma página. Perdeu: a melhor peça que não está na mão fica no ermo; do sétimo dia em diante, ganhar de novo ali a devolve.
- **Seguir o cervo** (`feras.py seguir cervo`, na mesma hora em que o deixou ir): 1 bloco, uma vez por estação. **A toca** (`feras.py toca`, durante a procura): 2 blocos sozinho, 1 com companheiro.

## 4. As espécies novas
São catorze. O que cada uma faz na luta, a mesa mostra quando faz. A resposta de cada uma está em `tabelas_feras.NOVAS` (`q`, `p`, `h`): só o Mestre a lê, e não a diz.
Só entram num ermo pela fila da etapa ou em ermo que nasce depois: no máximo duas num ermo de perigo 1, três nos outros. A serpe-do-lodo e a andeja só vêm por causa.

## 5. A semana delas
Um passo por semana, num evento só, e no máximo uma notícia de fera por semana.
- O que come metal guarda na barriga (`fera_bucho` do ermo); sem minério, desce ao povoado vizinho. Morto, sai tudo.
- O que rouba guarda na toca (`fera_toca`): da loja vizinha, 1 bem por semana; na luta, da carga ou da bolsa, nunca da mão, do corpo, nem peça que uma missão, obra ou encomenda nomeia. O dono anterior fica escrito na história da peça.
- Os outros: ratazana que cria em dobro e, com o ermo cheio, 1% da comida do vizinho; no verão, comida perdida perto do brejo; uma estrada com 1 bloco a mais por 20 dias; a erva e a madeira em dobro onde vive o cervo, e a um quarto por um ano onde ele morreu; um item sem dono que aparece na margem, uma vez por estação.
- **A andeja** é uma só. Um passo por estação, com aviso de dez dias. A estrada por onde passa fecha 20 dias; o povoado perde 20% da comida, ninguém morre, e nunca é o povoado onde o jogador está; no campo, a erva não volta por 180 dias, fica sal, e morto não anda.

## 6. O que a prova mediu
A diferença entre só bater e jogar pela resposta, em pontos de 100, está no topo da saída de `provas_feras.py`. Mudou um número de `PB`, `MEIO_TIRA`, `RENDE` ou de um preparo: rodar de novo.
