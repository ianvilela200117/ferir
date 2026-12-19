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

## A luta com o peso: a resposta 5b do turno 52 (Dia 183), e as palavras do jogador
A 5b: o d6 do atributo conta na luta só até o atributo 100 (no máximo 6d6) e a Defesa ganha a média dos d6 de quem defende; "a arma decide" passa a valer por uns 100 níveis, e não 450.
E o jogador, junto:
> "as armas também devem ser extremamente importantes. Exemplo: um cara de nível 300 vai ter várias habilidades boas, porém se ele tiver uma arma muito ruim, ele pode perder muito bem
> para uma pessoa com nível menor, com uma arma muito boa. [...] uma arma deve ter armas apelões, assim como deve ter habilidades apelonas, assim como deve ter magias apelonas [...]
> Se você tiver uma magia super apelona, você pode ganhar também. E as armas vai ajudar bastante. Por exemplo, imagine uma arma que faz você atacar 10 vezes [...] É importante você ter todas.
> Se você tiver habilidades apelonas, magias apelonas, e não tiver uma arma boa, e a outra pessoa tiver uma arma muito boa, uma arma tipo mítica, onde, sei lá, ela consegue dar dano
> verdadeiro, 80% do dano a cada hit [...] É só exemplo."

**A leitura do Mestre (o contrato da etapa da luta com o peso):** três pilares, e nenhum basta sozinho: o NÍVEL (o atributo com o teto de 6d6, as habilidades, a build), o ITEM e o PODER
(a habilidade e a magia). Cada pilar tem o seu degrau APELÃO, e quem junta os três vence; quem tem dois bons e um ruim pode perder para quem tem um só, se esse um for muito alto.
As metas novas (a escrever antes de medir): o 300 de arma Comum perde para o 150 de arma Lendária ou Mítica na maior parte das lutas; o 300 de arma Lendária vence o 150 de arma Lendária;
o feitiço apelão e a habilidade apelona viram a luta contra o igual de arma uma acima; o efeito apelão de peça Mítica (o dano verdadeiro, os golpes a mais) existe e é raro (a fase 1b já tem a
faixa "apelão: 20 a 40" e o poder de lenda da Lendária para cima, REGRAS 35). A ordem: depois do reajuste de fora da luta (RASCUNHO_AVANCO, seção 10).
