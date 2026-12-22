# A regra do MUNDO MÁGICO (a etapa do Dia 310, a parte do mundo): o texto para o Mestre juntar

O pedido do jogador: "esse save é muito medieval e pouco mágico, não se tem poção de cura, muitos magos, muitas classes diferentes".
O contrato: `projeto/etapa_310/DESENHO.md`, seção 6. Os números: `tabelas_magia_mundo.py` ("O MUNDO MÁGICO"), `tabelas_regiao.py`, `tabelas_classes.py` (`GENTE`, `VARIANTES`). O código: `mare.py`.
As provas: `provas_mare.py` (MM1 a MM9).

## 1. O capítulo novo do REGRAS.md (o número é o que o Mestre der; aqui, NN)

## NN. O mundo mágico e a Maré (a etapa do Dia 310)

NN.1 **Quem sabe magia.** De cada dez pessoas com nome, sete ou oito sabem um TRUQUE DA CASA (grau 0), e uma em cinco sabe magia que serve na luta (um feitiço de grau 1 ou mais, ou uma
Arte). A MESA mostra na lista de quem está aqui a classe e a magia que se veem: "Fábio, sacerdote (Benzedor; cura, bênção)". A classe Secreta não aparece.

NN.2 **Os cinco truques da casa.** Custam 1 de Mana e nenhum bloco. Não pedem voto, laço, foco nem mão, não contam como treino e não entram na luta. Cada um pega uma vez por dia em quem
recebe (o remendar, uma vez por dia de quem o faz). `magia_mundo.py lancar TRUQUE [alvo=ID] [quem=ID] [paga=N]`; pedido a outra pessoa, custa 1 de prata.

| truque | o que faz |
|---|---|
| acender | o fogo pega com a mão: por um dia (6 blocos), cada bloco dormido no chão tira 1 a mais de sono e de cansaço (o chão vale a cama, nunca mais que ela); na saída ao ermo, vale para todos os que estão nela |
| benzedura | a ferida leve ganha meio dia de repouso (a grave não: essa se trata) |
| conservar | a próxima refeição da própria carga, dentro de um dia, não gasta a comida |
| remendar | a peça Comum gasta (não a quebrada) ganha 2 de durabilidade |
| aquietar | o bicho de casa vem à mão e dá o leite ou o ovo: tira 1 de fome (só onde há gente) |

Qualquer um que saiba ensina: 3 blocos de estudo (vezes o talento), ao salário de quem ensina.

NN.3 **Onde mora a magia.** Em toda vila, uma benzedeira com a fé ou o verde. Na aldeia e no posto, uma curandeira (metade delas com a fé ou o verde). Na capital e nas cidades, a torre de um
mago com dois aprendizes, um templo com mais de um sacerdote, um alquimista e um encantador. Dois druidas e duas bruxas na região, cada um com o seu ermo, um querer e um aprendiz, morando
no lugar de povo colado no ermo. A lista de feitiços de cada um sai da semente e da pessoa: um da base da tradição, os outros sorteados entre os que a mão alcança (na mão de Iniciante, 2 a
3; de Treinado, 3 a 5; de Mestre, 4 a 5; de Lendário, 5 a 6). O sacerdote tem voto, o druida tem laço, a bruxa tem dívida.

NN.4 **A poção de cura.** Em todo lugar de povo. A botica da vila faz a Comum; a das cidades e a da capital, também a Incomum. Onde não há botica, a curandeira a faz na panela: a prateleira
da aldeia guarda de 2 a 4, e a repõe devagar: se alguém leva todas, a primeira volta em 1 a 10 dias, e duas em até sete semanas (medido). O preço é o do estoque (a Comum vale 6 de tabela). A de Mana também se repõe, onde há botica. Na MESA, as
poções da mesma categoria com o mesmo tanto e o mesmo preço saem numa linha só ("antídoto, poção de Mana Comum (de cada)").

NN.5 **Os rivais.** Dos 37 que não são Lenda, doze seguem uma das quatro tradições (três de cada), com o foco dela. De quem chega a cada estação, 3 em 10, e o novato já entra com
classe. O núcleo de quem luta pelo foco vira um foco, e não uma espada, pelo mesmo ferreiro da capital e pela mesma conta (24.3). A notícia diz a magia quando
ela decidiu ("mata o ogro no Brejo do Ferro; a magia decidiu (lança de fogo)"). O rival de arma sabe uma Arte 12 vezes em 100 (a pequena com a mão de Treinado, a grande com a de Mestre),
quando o catálogo de habilidades a tem (`arte=True`).

NN.6 **As classes da gente.** A raridade sai da mão e da sorte (`tabelas_classes.GENTE`); a classe, pela semente, entre TODAS as da raridade que servem à pessoa (a do caminho do papel pesa 4, a
do segundo caminho da mão 1), e a que já tem muita gente viva pesa menos (dividida pelo quadrado de um mais quantos a têm). As VARIANTES do molde (37: `C:caminho:N` e `I:caminho:N`) são
Comuns e Incomuns com outra habilidade da lista da mãe; o personagem também as pode receber, com o dobro do trabalho visto da de base. As faixas: sem classe 15 a 30%, Comum 40 a 60, Incomum
15 a 28, Rara 4 a 12, Épica 0,5 a 3; cerca de 60 nomes de classe num mundo, e nenhum com mais de 8% da gente.

NN.7 **Os onze berços.** Aos seis de antes (a letra deles não muda) somam-se: **g)** o aprendiz da torre (arcano), **h)** o de criação da bruxa (pacto), **i)** o criado pelo druida (verde),
**j)** o aprendiz de botica (alquimia) e **k)** o criado na rua (manha). Os três de tradição nascem com ela, o foco Comum em uso, a mão de Iniciante, um truque e dois feitiços de grau 1, e o
que ela pede: o laço com o ermo de quem o criou, ou a dívida do pacto (1). Quem o criou é o mestre dele, não o pai: não há casa.

NN.8 **A Maré.** Na noite do Dia 310 a Mana subiu nas pedras. Quem tinha jeito acordou sabendo um truque; as boticas aprenderam a cura; a gente dos ermos desceu à estrada. É a
entrada no save que já existe (`mare.efeitos_entrada_magia`, uma vez: a segunda recusa). A gente que o personagem conhecia segue quem era: ganha só o truque, a classe se não tinha
nenhuma, e o voto, o laço ou a dívida que faltava escrever a quem já seguia uma tradição. De quem ele nunca viu, os que passavam de três na mesma classe Comum ou Incomum acordam com
outra que lhes serve. A prata de quem chega sai do lugar. A notícia corre a região inteira no mesmo dia.

## 2. As linhas velhas a trocar

- `REGRAS.md:1581` (14.1): depois de "o grau 4 162.", acrescentar: "Os truques da casa (o capítulo NN) se estudam sem tradição nenhuma: qualquer um os aprende de quem os saiba."
- `REGRAS.md:2584` (24.1): depois de "em 6 guildas e soltos.", acrescentar: "Doze deles são de magia, das quatro tradições (o capítulo NN)."
- `REGRAS.md:2633` (26.2): "(uns 150: o papel," vira "(uns 190: o papel,".
- `REGRAS.md:2643` (27): "os 6 BERÇOS tirados das famílias do mundo (a forja de uma vila, os caçadores de uma aldeia, a casa da guarda, a casa de comércio da capital, o santuário que cria um
  enjeitado, a casa nobre que manda num lugar:" vira "os 11 BERÇOS tirados do mundo (a forja de uma vila, os caçadores de uma aldeia, a casa da guarda, a casa de comércio da capital, o
  santuário que cria um enjeitado, a casa nobre que manda num lugar, a torre do mago, a casa da bruxa, a do druida, a botica e a rua:".
- `REGRAS.md:3291` (33.6): depois de "o molde de Incomum (7: os caminhos sem Incomum à mão; LEITURA),", acrescentar "as 37 variantes dos dois moldes (o capítulo NN),".
- `REGRAS.md:3296` a `3303` (33.7, do "Pela mesma função" até "a Lâmina-Mor."): trocar pelo texto de NN.6, mais: "O veterano e a Lenda ganham uma segunda mão de Treinado. O primeiro do ranking
  com a mão de Mestre é a Lâmina-Mor." (O resto do 33.7 fica.)
- `REGRAS.md:3354` (34, o antepassado): "Caça, guarda, templo: uma lenda morta. Nobre, mercador: uma casa caída." vira "Caça, guarda, templo, torre, bruxa, druida: uma lenda morta. Nobre, mercador,
  botica, rua: uma casa caída."
- `LEIA.md:58`: "os seis berços (famílias do mundo)" vira "os onze berços (famílias do mundo, e quem cria o filho dos outros)".
- Na lista dos comandos do `REGRAS.md`: `python3 magia_mundo.py lancar acender|benzedura|conservar|aquietar [alvo=ID] [quem=ID] [paga=N] | lancar remendar alvo=ITEM` ·
  `python3 mare.py ver` (quanta gente sabe magia, por lugar; não grava) · `python3 provas_mare.py [N]`.

## 3. As linhas do GUIA_MUNDO.md

- O MUNDO É MÁGICO (o jogador, Dia 310; REGRAS NN): quase todo mundo sabe um truque da casa, e uma pessoa em cinco sabe magia que serve na luta. Na cena, a magia é ofício: a taverneira
  conserva o caldo, o guarda acende o fogo com a mão. Só o que a lista "Quem está aqui" e "A magia daqui" dizem que a pessoa sabe.
- A poção de cura está em todo lugar de povo (aldeia e posto: 2 a 4, na prateleira do mercado). Quem ensina: qualquer um que saiba (truque, 3 blocos).
- A pessoa apresenta-se pelo papel, a classe e a magia que se veem: "Fábio, sacerdote (Benzedor; cura, bênção)".
- A Noite da Maré (Dia 310) é fato do mundo: todos ouviram, e cada um que acordou com um truque se lembra (a memória dele).

## 4. A linha do MUDANCAS.md

**O mundo mágico (a etapa do Dia 310).** Por quê: o jogador ("muito medieval e pouco mágico, não se tem poção de cura, muitos magos, muitas classes diferentes"). Novos: `mare.py`,
`provas_mare.py` (MM1 a MM9), cinco truques de grau 0, cinco berços, 37 variantes de classe, os papéis alquimista, encantador e benzedeira. Mexidos: `gera.py`, `rivais.py`, `classe.py`, `gente.py`,
`magia_mundo.py`, `turno.py`, `cria.py` e as tabelas deles. As leis que o jogador mudou: a CL9 (as faixas das raridades na gente) e a RG3 (de 130–185 para 165–225 com nome, fora os rivais).

## 5. A entrada no save (para o `etapa310.py`)

`mare.efeitos_entrada_magia(E)` devolve `[(tipo, efeitos, texto)]`. Aplicar todos, na ordem, com `estado.aplica(E, tipo, efeitos, texto=texto)`, logo depois de chamar e sem criar item no meio
(as peças da gente nova levam o número da vez do Livro de Itens). Chamá-la DEPOIS das partes que mudam os povos, as peças e as Artes: assim a gente nova já nasce com elas. O marco é
`mundo.oculto['entrada/mare']`, à parte do `entrada/310`.
As perguntas da criação já abertas no turno mostram os seis berços de antes: reabri-las (`cria.py perguntas`) depois da entrada.
