# A ETAPA DOS RAMOS: o pedido do jogador (Dia 183 do mundo novo, turno 41)

## As palavras dele, como vieram
> "outra coisa eu quero ser possível eu montar uma build de habilidades personalizado igual nos rpgs onde vc consegue montar uma build diferenciada
> eu quero autencidades e grande variedade em build, assim como a possibilidade de aprender novas habilidades, inventar magias, forjas e equipamentos
> eu quero um mundo de variedade e autenticidade, onde exista regras intransponíveis, mas que vc tenha varias possibilidades de criação,
> que a luta na seja tão simples como ataque e defesa, magia também não, forja também deve ter mais variedade e não uma regra linear,
> mas quero ramos possíveis em todos os campos, um mundo de muitas possibilidades"

Antes disso, no mesmo dia: "Parece que os atributos e habilidades são muito fracos" (a resposta 2c do turno 40: as duas etapas, os atributos primeiro, depois as habilidades).

## O que já está respondido (a etapa do PESO DOS ATRIBUTOS)
- QUANTO PESA (livre): "um mix de A e C". A = o que passa de 50 conta dobrado: bônus = 5 + (atributo − 50) ÷ 5 (50 = +5, 69 = +8, 80 = +11; abaixo de 50 cai na mesma medida). C = acima de 60, cada 10 dá +1d4 no teste.
  CONFIRMADO (turno 41, a pergunta do mix, resposta 'c, porém o 1d4 é a cada 10 acima de 40'): o A inteiro (5 + (atributo − 50) ÷ 5) e +1d4 a cada 10 acima de 40 (Força 69: +8 e 2d4). Medir no banco antes de entrar.
- ONDE VALE: a) em tudo (luta, testes, coleta e forja); as CDs da forja ficam (a forja fica mais fácil para quem tem Afinidade alta).

## O que o pedido grande pede (a leitura do Mestre, para virar perguntas)
1. BUILD: as habilidades escolhidas e montadas (árvores ou ramos por caminho, com escolhas que se excluem), não só ganhas pelo uso; sinergias entre habilidades de caminhos diferentes.
2. APRENDER: novas habilidades por mestre, livro, cópia, estalo e invenção (o motor já tem ensino, cópia e estalo: REGRAS 29).
3. INVENTAR: magias novas (combinar efeitos com preço), receitas de forja novas (técnicas, ligas, têmperas), equipamento novo (formas e efeitos que não estão no catálogo), dentro de regras que não se quebram.
4. A LUTA com mais do que atacar e defender: posturas, manobras, alcance, finta, derrubar, desarmar, agarrar, o terreno, o golpe que prepara outro.
5. A MAGIA com mais do que lançar: forma, alcance, duração e preço que se combinam; escolas que se cruzam.
6. A FORJA não linear: ramos de técnica (a liga, a têmpera, o gume, o peso, o encaixe), cada um com o seu teste e o seu risco, e a peça que sai do caminho escolhido, não só da soma.
7. As REGRAS INTRANSPONÍVEIS: o dado de script, o preço de tudo, os tetos (as categorias, o teto 100, a sintonia), a morte de vez.

## A ordem (proposta do Mestre)
Primeiro o peso dos atributos (já respondido), depois as habilidades em ramos (a build), depois a luta com manobras, a forja em ramos, a magia que se inventa.
Cada parte com perguntas ao jogador antes de construir, o desenho aqui em projeto/, o banco que mede, e só então a entrada no save (como as etapas 32 a 36).

## A build: as respostas do turno 42 (1c · 2a · 3b · 4a) e o que foi construído no turno 43
- 1c: o nível dá 1 ponto livre; cada ponto de maestria dá 1 ponto da árvore do caminho. 2a: uma árvore por caminho, três ramos, a forquilha, o selo, os cruzamentos. 3b: 4 vagas, +1 a cada 10 níveis. 4a: nunca se refaz.
- Construído: `tabelas_arvore.py` (as 17 árvores, 20 cruzamentos), `arvore.py`, os ganchos (a ficha da luta, a soma e o prumo da obra, a coleta, o rastro, a manha, a fala, os preços, o tratar), o evento "arvore" no gravador; REGRAS 37; o banco `provas_arvore.py` (AR1 a AR5: passa inteiro).
- O peso dos atributos: fora da luta, inteiro (o bônus dobrado e os d4). Na luta, as chaves `tabelas.PESO_NA_LUTA` e `tabelas.D4_NA_LUTA`, desligadas até a resposta da pergunta 5 do turno 43 (o banco: o bônus dobrado derruba 11 metas, quase todas da magia; com os d4, 23).
- Ainda por fazer: a build da gente do mundo (pela semente e pela vida); as portas de INVENTAR do rascunho (Fundir, a Segunda Chama, a Assinatura que inventa efeito, a Forma Nova) ficam para a forja em ramos; a luta com manobras; a magia que se inventa.
