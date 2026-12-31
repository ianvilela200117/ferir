# Área 9, parte 2 · Os combinados (o que rende sozinho)

## A regra
- Render é um combinado com alguém. São cinco portas, cada uma com dois lados, e só um lado por porta: a quem ensina (Banco do Aprendiz ou Punho Espalhado), de quem é a obra (Parte da Marca ou Peça que Fica), onde dorme (Sono ao Pé do Fogo ou Bigorna Emprestada), se é visto (Cadeira na Taverna ou Ouvido na Porta), do que vive (Meia do Veio ou Corvo da Cumeeira). Cada um ocupa uma vaga "do que vale sempre".
- A oferta vem pela caixa (letra `a` aceita, e vale até 14 dias, quando ele estiver onde a coisa se fecha) ou por `passivas.py aceita K`. A Peça que Fica se faz com `passivas.py deixa ITEM`.
- A mão: `puxa K folga|justo|aperto`. Folga rende menos e quase não dá sobressalto; aperto pede mais do outro lado e dá quase o dobro de sinais, e o teto da semana vale igual para os três.
- A semana: rende, e pode vir um sinal. Primeiro sinal: `zela K` (1 bloco, no lugar, uma vez a cada 28 dias; 56 no aperto) apaga. Segundo sinal: não volta; `acaba K a|b|c` escolhe antes, sem perder. Sem isso, 7 dias ou mais depois, quebra: três saídas, 7 dias para responder, e quem cala fica com a c.
- Onde ele tem de estar: todo trato se mexe de um povoado, nunca da estrada, da mina, da caça ou preso. As saídas a e b do banco, da bigorna, da cadeira, do fogo e do corvo se fazem no lugar da coisa; a c vale de qualquer lugar. A letra respondida de longe não se cumpre e fica anotada para ele, com o prazo. O achado se pega no beiral; guardado, vai com ele.
- No segundo sinal, `ver` diz as três saídas e o que cada uma custa. Antes de quebrar, a c acaba sem perda: a ferramenta da meia e a peça que fica voltam à mão, e é preciso estar lá. A galeria de pé e o fogo que não pegou só têm a c.
- A galeria caída dá 1 dia: `acaba meia a com=ID,ID` cava um bloco pesado por vez, com 6 blocos de ar.
- Inimigo perto (a até 3 estradas) faz o sobressalto certo, uma vez a cada 28 dias. Sem inimigo, não há. O sócio da bigorna e o ano dos dois nomes estão a salvo dele também.
- Tela e comandos só conhecem o sinal que já chegou: com um sinal ainda pela estrada, `ver`, `zela`, `larga`, `acaba` e `vira` respondem como se ele não existisse. O zelo feito assim apaga o primeiro; o segundo que já vinha chega do mesmo jeito.
- O que a quebra tira fica com a pessoa, com o trato ou sem ele: o desconto de 91 dias do Punho, a metade e as peças antigas da Parte. Largar e refazer não devolve.
- O sócio da bigorna é para sempre (`larga` recusa; só acaba com a oficina, com a porta virada ou com a morte dele): metade da paga passa a ser a parte dele, em casa ou fora, e a obra com você em casa segue levando 1 bloco a mais.
- `larga K` só antes do primeiro sinal. `vira PORTA` troca de lado uma vez na vida: diz o preço antes, e por 91 dias a porta não dá nada.
- A prata sai sempre de alguém (a loja, o inquilino, o dono do achado), até `12 + nível/5` por semana e 1% do caixa do lugar (a loja pequena paga ao menos 1). O que não coube fica devido, e a tela diz quanto.
- O aprendiz na bancada gasta 2 de metal por peça, nesta ordem: o que você deixou com ele (`deixa metal:0 n=N`; `n=0` pega de volta), a guarda da oficina e, com você em casa, a sua carga. Sem metal, ele varre, e se diz.
- O aprendiz forja, com 2 de metal, a arma que a loja dali paga melhor hoje; se ela já tem demais de tudo, a peça é sua.
- O inquilino da bigorna vive do que forja ali: a loja lhe compra a obra da semana (até 8 de prata, ou 4 com você em casa, do caixa dela). Disso ele paga primeiro a semana da oficina e entrega o resto quando você está lá; não promete o que não tem na bolsa. Semana em que nem a loja nem ele têm, ele não usa a bigorna, e se diz.
- Quatro tratos moram na oficina: Banco, Sono, Bigorna e Corvo. Perdida, vendida ou queimada aquela oficina, eles acabam no mesmo dia, sem quebra e sem mágoa, mesmo que você já tenha outra noutra vila; o que é seu espera no lugar. Nada do que era da oficina velha mexe na nova. O herdeiro só recebe esses quatro se ficou com a oficina.
- Preso, você não tem combinado que ande nem que quebre.
- A ferramenta da Meia gasta 1 por semana (2 no aperto). `ver` diz quantas semanas faltam, e a nota avisa três antes. `deixa ITEM`, na vila dele, põe outra no lugar, e a velha volta à sua mão.
- A Peça que Fica, em qualquer fim (largar, ceder, perder, gastar-se, virar a porta), leva embora o que dava ao lugar e o +1 de fama que ainda corria. Tirá-la depois de 182 dias, por qualquer caminho, magoa a gente do lugar (−3), e a tela diz antes.
- Ir buscar o Ouvido leva a pessoa para a vila da sua oficina ou, sem ela, para o povoado mais próximo; o comando diz qual.
- Todo fim de quebra, pela letra ou pelo silêncio, sai no turno, na MESA (por 7 dias) e no `ver`: a pessoa, a peça e a prata que se foram. A pergunta velha sai da tela. A MESA mostra uma nota e diz quantas mais há; `ver` mostra as de 7 dias.
- Acabado o trato, o que era dele (metal, madeira, prata devida) espera por ele no lugar e volta quando ele passa por lá; a peça guardada volta onde estiver quem a guarda. Os achados do corvo se vão com ele: resolvem-se antes.
- Quem herda recebe só os combinados que cabem nas vagas dele; a tela diz os que ficaram de fora.
- Outros verbos: `ensina PID PAGINA` (ao aprendiz: `ensina PID malho`, depois uma página `mat/` ou `liga/`), `assunto pessoa|estrada|bem|casa ALVO`, `achado N devolve|guarda|usa`, `mexe PID`.
- A gente do mundo tem os mesmos (`repara PID`), e se pode mexer no dela: três vezes, com 28 dias entre elas, e um terço de chance de saberem a cada uma.

## Como narrar
- O sinal é um gesto no meio de outra cena, em uma frase, e a cena segue. O segundo é dito por quem não ganha nada com isso.
- Na quebra, o outro lado fala primeiro e tem razão em alguma coisa. Nunca dizer "combinado", "passo" nem "porta" dentro da cena.
- Quando a saída é a c por silêncio, a notícia chega pela boca de um terceiro, dias depois, já acabada.
- O Mestre não diz a chance da semana, o dia da quebra nem qual fato do ouvido é falso.

## As medidas (um ano numa cópia do save, com a virada inteira e sem repor nada; Banco, Bigorna e Meia juntos; `provas_passivas_ano.py`)
| mão e lugar | prata por semana, sem zelar | com o zelo em dia |
|---|---|---|
| justo, em casa | 5,2 (9 sementes; de 1,6 a 7) | 5,5 |
| aperto, em casa | 7,0 (9 sementes) | 7,7 |
| justo, fora o ano todo | 5,3 | não se zela de longe |
| aperto, fora o ano todo | 6,6 | não se zela de longe |

- Onde não se diz, são 3 sementes. Nas mesmas 3, sem zelar, o justo em casa deu 4,3: zelar rende mais.
- A conta é contra o mesmo ano sem combinado, com a matéria a preço de loja e as peças do aprendiz a 40% do valor. Os 150 da oficina vendida ao inquilino não contam.
- Sem zelo, quase tudo acaba dentro do ano. O inquilino termina com 0 a 25 de prata na bolsa, porque gasta na feira o que tem; quem o sustenta é a obra que a loja lhe compra. De longe, ele falha de 0 a 16 semanas no ano.

Nenhuma prata nasceu do nada, e o teto da semana nunca foi passado.
