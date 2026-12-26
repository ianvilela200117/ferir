# A marca de cada peça, e o sorteio que a matéria puxa (área 2, parte 3)

Código: `marcas_var.py` (chamado por `reacoes.py`); números e textos: `tabelas_marcas_var.py`; prova: `provas_marcas_var.py`. Comandos: `python3 reacoes.py VERBO ...`. Nada disto existe no mundo sem o marco `entrada/variedade`, nem na luta sem `S['var']`.

## 1. A regra em uma tela
| categoria | marca | quando nasce | quem decide |
|---|---|---|---|
| Comum, Incomum, Épica | nenhuma | | |
| Rara (e a Única também) | **lembra** uma coisa que viveu | do que acontece com ela em uso | o jogador, quando já havia outra |
| Única | **tem nome**: um de dez poderes | ao nascer, por sorteio puxado pela essência; sem poder livre nasce calada | quem lhe dá o nome |
| Lendária (sem lenda da história) | **dita um decreto** | ao nascer, por sorteio puxado | quem a ergue |
| Mítica, Primordial | **uma presença** que muda uma guerra | a saga da forja (área 4) | quem a tem, estando no lugar |

A marca não ocupa vaga de efeito nem lugar no teto.

## 2. A Rara lembra
| lembrança | nasce | dá | cobra |
|---|---|---|---|
| o cheiro (arma) | o dono derruba o terceiro da mesma espécie | ao abrir luta com ela, diz o que ela traz; a página da espécie entra no caderno | a fera vai primeiro nele |
| o ombro (escudo) | levou um golpe no lugar de alguém com nome | +6 num pedido a essa pessoa, 1 vez a cada 28 dias | −6 com quem lhe quer mal (opinião −3 ou menos) |
| o chão (armadura) | caiu com ela e viveu | `chamar chão`: abaixo de 1/4 do PV, 1 ação, até 2 casas para trás sem golpe livre, 1 vez por luta | quem o derrubou não tem mais medo dele |
| a mancha (arma) | matou quem se rendeu, ou fugiu com um dos seus caído | gente sem nome abaixo de 40% do PV se rende em vez de fugir | −6 na fala com guarda, capitão, sacerdote, curandeiro, benzedeira, lavrador, ancião |
| a saudade | passou de um morto a quem o conheceu | quem amou o morto a reconhece e conta uma coisa dele, 1 vez por pessoa | metade pede a peça de volta (28 dias); negar pesa −3, devolver +4 |
| a mão (ferramenta) | dela saiu a primeira peça de uma categoria | 1 vez a cada 28 dias, a obra perdida devolve metade da matéria | a praça e o rival pagam 1,5 vez por ela; a cada 28 dias alguém pergunta, e 7 dias depois pode mandar buscá-la (35%) |

Uma por peça. Coisa nova com outra já guardada: sai **PERGUNTA** na mesa, e a resposta é `lembra IID sim|nao`. Sem resposta em 3 dias, fica a velha. A gente do mundo escolhe sozinha (metade das vezes). **Resposta do mundo e do jogador:** lavar com um feito novo, ou evitar quem a reconhece.

## 3. A Única tem nome
São dez poderes no mundo inteiro. Sem nome, não serve: `nome IID "NOME"` (dito em voz alta, vira notícia). O que ela faz é `?` até a primeira vez em que servir, ou até sonhar com ela, 14 dias depois.
| poder | faz | cobra | comando |
|---|---|---|---|
| a que Volta | ao amanhecer está com quem lhe deu o nome (até 3 dias de estrada) | não se vende; quem a perde se ofende (−3) | |
| a que Repete | guarda a frase dita antes de ela ferir | na mão nova, repete a frase na praça | `escuta IID`; o Mestre grava com `escuta IID "a frase"` |
| a que Abre | 1 vez a cada 7 dias abre sala, guardado, cela, o que for | a cada 28 dias, 1 em 4 de a arca amanhecer aberta (3% a 10% da prata, até 40) | `abre IID [SALA\|guardado\|cela\|"o quê"]` |
| a que Poupa | não fere a pessoa escolhida, nunca | uma escolha na vida; ameaça dele não pega nela | `poupa IID PID` |
| a que Hospeda | de noite, gente que procura não acha o acampamento (bicho acha) | quem pede teto recebe: até 2 de comida | |
| a que Pesa | quem a segura não mente: diz o que pensa e o que quer | com ela em uso, o dono não tem o caminho da mentira | `segura IID PID` |
| a que Aponta | provado o sangue, diz onde a pessoa está, 28 dias | sem sangue novo, aponta para quem é do sangue dele | `aponta IID` |
| a que Herda | na luta, empresta a melhor técnica do último dono morto, 1 dia de uso por vez | +1 de cansaço no dia em que a usou | |
| a que Reparte | 1 vez a cada 7 dias, um dia de comida para o lugar | prato do dia nenhum lhe faz bem | `reparte IID` |
| a que Vela | o morto enterrado com ela não se levanta: nem de noite, nem pela mão de quem ergue mortos, nem na masmorra (`marcas_var.velado(E, pid)`) | em dia de casamento no lugar, não sai da bainha | `enterra IID MORTO` |

**Raspar** (`raspa IID`): 1 bloco, onde haja ferreiro ou forja. Cala o poder até outra pessoa lhe dar nome. Raspada ou partida, em 28 dias o poder pode pousar numa Única calada.

## 4. O decreto da Lendária
1 ação, 1 vez por dia, 3 rodadas, **os dois lados**. Na luta: `NOME: chamar decreto`. A linha do lugar mostra o nome, o dono e a última rodada.
- Dois decretos: vale o da peça de maior categoria; iguais, caem os dois.
- O dono cai: a lei acaba. O dono foge, se rende ou larga a peça: a lei acaba e a peça **dorme 28 dias**, sem efeito nenhum.
- Quem é do mundo só dita quando a lei o ajuda mais do que ao outro lado (`marcas_var.quer`).
- Contra um decreto: esperar as três rodadas, usar a regra contra quem a ditou, ou derrubá-lo.

Numa sala, 1 vez a cada 28 dias: `decreta IID`. Vale o bloco. O motor cumpre: Ninguém Foge (não se parte), Meio-Dia (não há mentira), Cada Um Sabe de Si (+6 com senhor, nobre, capitão e mestre de guilda), Ninguém Morre Aqui (quem estava por um fio passa a noite). **O Mestre cumpre em cena:** Só o Aço, Um Por Um, Pé no Chão, Quem Fere Sangra.

## 5. A presença da Mítica
`presenca IID [o que ela pede]`: 1 bloco, 1 vez a cada 28 dias, estando num lugar com gente. `mitica.modo`: `inteira` dura 14 dias e cobra em dobro; `partida` alterna as duas; `muda` não age. Em 7 dias todos os reinos sabem onde ela está. Sai do lugar, morre ou perde a peça: acaba (menos a Palavra Jurada, o Céu e o Exército de Pé). Duas Míticas no mesmo lugar se calam; a Primordial não se cala.
| presença | faz | cobra |
|---|---|---|
| a Porta que Não Cai | 28 dias: a frente de fora (bando, horda, mortos, dragão, guerra...) não anda; fome e seca andam | come o dobro; ninguém sem gente lá dentro entra |
| o Exército de Pé | 28 dias: a frente do dono (ou da casa, ou da guilda dele) dá 2 passos por vez | o lugar produz 10% menos por 364 dias |
| a Palavra Jurada | `presenca IID PID PID...`: 364 dias; `quebrou PID` dá a maldição da Palavra Quebrada | qualquer dos que juraram pode chamar o dono (o Mestre cobra em cena) |
| o Céu que Obedece | `presenca IID chuva\|calor\|neblina\|vento\|limpo`: 7 dias, na terra dele | a terra vizinha leva o contrário |
| a Terra Esquecida | 28 dias: as estradas do lugar se fecham, e a frente não anda | nem mercador passa |

A Última Noite (os mortos que lutam mais uma noite) **não entrou**: pede a batalha da área 12.

## 6. O sorteio que a matéria puxa
Cada efeito tem uma essência. A matéria de nome (com a liga) e o núcleo puxam: a mesma essência ×3, a vizinha ×1,5, a oposta ×0,3; as duas origens se multiplicam. O peso fica entre 0,3 e 5, e nenhum efeito passa de 35% (com três ou menos na lista, da parte igual). Sem matéria nem núcleo, o dado é o de sempre. Ferreiro do mundo puxa ×2 o que é do jeito dele, e ×2 o par de uma combinação que ele conheça; a mão do jogador não tem gosto escondido. O nome e o decreto usam a mesma conta. Na tela da obra: `?` sem a página `ess/ESSÊNCIA`; com ela, "perto de 1 em N". Três peças da mesma matéria escrevem a página.

## 7. Como narrar
- A lembrança é pequena e do corpo: a mão que procura o cabo antes de o lobo aparecer. Uma frase, e a pergunta.
- O poder da Única se mostra numa cena, nunca por explicação. Até lá: "ela espera", "há nela uma coisa".
- O decreto é voz e silêncio: diga a frase, e o que muda no campo para os DOIS lados. Conte as rodadas em voz alta.
- A presença muda a vila antes de mudar a guerra: a fila do pão, a estrada que ninguém acha, o céu errado. A cobrança aparece no mesmo dia.
- A calada não é defeito: é um lugar vazio. Não diga quantos nomes há, nem de quem são.
- O que a tela mostra como `?` fica `?` na boca do Mestre.
