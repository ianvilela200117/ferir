# Área 10, segunda leva: o molde, a letra, o frio e a pele

Código: `ramos_oficio.py` e `tabelas_ramos_oficio.py` (ramos.py os importa). Prova: `python3 provas_ramos_oficio.py` (~70 s com a máquina carregada); `... forca 4000` (~5 min); `... tempera` (P1.5, 1 s).
A tela de cada lado (abre, fecha, dever, remate) está em `TELA`.

| pergunta | lados | comandos |
|---|---|---|
| Quem mais pode fazer isto? | do Molde na Rua · do Molde Quebrado | `molde solta IID`, `molde refaz IID`, `molde diz PESSOA` · `molde quebra IID`, `molde outra IID PESSOA ha/nao` |
| A letra prende ou solta? | da Condição · da Raspa | `condicao IID K [PESSOA]`, `condicao diz/cala IID PESSOA` · `raspa IID defeito/encanto/condicao`, `raspa poe IID` |
| De onde você tira o calor? | da Obra de Neve · do Calor Alheio | `neve TIPO CAT`, `neve diz/cala IID PESSOA`, `neve guarda IID` · `calor IID para IID`, `calor tira PESSOA` |
| Quantos bichos cabem numa veste? | da Pele Inteira · do Remendo | `deixa` · `remendo OBRA IID[:EFEITO][,IID[:EFEITO]]`, `remendo devolve IID`, `remendo diz PESSOA` |

## O que o código faz
- Molde na Rua: solta-se obra própria Incomum ou maior (arma de forja ou veste de couro), 1 bloco. A cada 28 dias um ferreiro do mundo a até 3 estradas faz a peça Comum dele para a loja pelo molde (troca o tipo; não nasce peça a mais nem prata). A 3ª, 6ª... cópia ensina quem a fez (caderno). Dois feitos com cópias: +1 de fama. Daquele tipo, nada acima da Rara. Na luta, 1 em 6 dos inimigos com arma conhece o molde: +1 no acerto contra o dono. Dever: um adulto do lugar compra a cópia da prateleira, ela parte; refazer (1 matéria, 2 blocos) ou dizer quem errou. Remate: 1 em 4 cópias volta melhor: +2 no Processo na próxima obra daquele tipo.
- Quem não é o jogador e é do Molde na Rua também tem o molde copiado por outro ferreiro.
- Molde Quebrado: obra de forja Rara ou maior fecha a combinação (tipo, feitio, matéria), mesmo se falhar; a peça não se conserta, ninguém a copia e na luta não se lê dela além da família. Perguntado se há outra, responde a verdade (mentir é falta, e a tela avisa antes). Remate: `molde quebra` fecha para todos a combinação da peça de outro (8 blocos).
- Trabalho em blocos (condição 2, raspa 4 × (categoria + 1), calor 6, retempera 6): o que foi feito fica guardado se o corpo parar; repete-se o comando.
- Condição: +2 no acerto dentro dela até Rara, +1 da Épica para cima. Fora dela, a arma fica sem essência e sem efeito. Só arma.
- Raspa: o teste é o de encanto do ofício; a falha trava a peça 28 dias. O dever vem de quem tem peça gravada a 1 estrada, ou de matéria com defeito a até 3, e a carta diz a peça e o comando: trabalhar nela até o fim cumpre, mesmo que não saia. O tirado fica 7 dias na mão (−1 de Defesa).
- Obra de neve: sem matéria; derrete no 1º dia da primavera; vale 1/4 do preço. Não se vende a ninguém (loja, pessoa, encomenda, feira, penhor, fiado, dívida) nem vira metal na forja: só se dá (`gente.py dar`), depois de dito o dia. Abre-se em qualquer oficina no inverno, e a tela diz tudo isso e pede `sim`.
- Calor: a peça que dá emudece e perde metade da durabilidade máxima.
- Pele: o despojo anota o que se matou por 7 dias. O bicho daquela espécie escolhe outro; os outros bichos preferem quem a veste. Na primavera o ermo onde há a espécie sempre acha algo.
- Remendo: armadura de couro de quem é do Remendo para antes do último bloco sem o pedaço velho.
- Quem não é o jogador: com o lado, leva na luta a condição (arma), a pele ou o remendo (veste) do que veste no Livro.

- Solto: o Molde Quebrado repete a combinação e conserta a própria; a obra de neve se vende; da Condição se tira a condição (`condicao tira IID`, 2 blocos).

## Medidas
- Condição (4000 lutas): +6, +2, +3 (Incomum, Rara, Épica) com o teto 5 e erro ±2; fora da condição, 0. Pele contra lobos e javalis: −1 e 0.
- Segunda voz do Fogo na veste (4000 lutas): Sorte passava o teto (+6 na Incomum, +7 na Rara): entrou em `NAO_CABE` (fica só o sinal).
- P1.5, 20 sementes de um ano (uma conta sobre os custos do código, com matéria e freguês sem fim): com o barril antigo (3 têmperas, 1 a 28 dias) as Águas faziam 58% do sem lado e o Fogo 99%.
  **[muda]** barril de 20 têmperas, que dura ao menos 28 dias: Águas 94% (87% sem a Pia), Fogo 99%, diferença 5% (12%).

## Mudou do desenho [muda]
- Molde: a cópia sai sempre Comum (o desenho dizia uma categoria abaixo); só arma de forja e veste de couro (o que ferreiro e coureiro do mundo fazem); em vez da página de jeito, +2 no Processo na próxima obra; "metade da fama" virou +1 a cada dois feitos.
- Neve: a venda é recusada em toda porta (antes só na loja).
- Condição: só arma Incomum ou maior; não há "1 vez vira 2" nem calar o defeito.
- Raspa: não tira sinal.
- Neve: na forja em qualquer lugar (não há serra no mapa); só Incomum e Rara; 2 blocos pelo gelo.
- Calor Alheio: a que dá perde metade da durabilidade máxima.
- Remendo: só entra peça com 1/4 da durabilidade ou menos; a volta com 3 de durabilidade vale ao fim da luta.
