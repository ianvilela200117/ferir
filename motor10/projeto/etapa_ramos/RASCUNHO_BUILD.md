# A BUILD: o rascunho do Mestre (Dia 183, turno 42; antes das respostas)

O jogador (turno 42): "1a, e também habilidades, joguei com Ferord e não ganhei nada. Quero montar a build do meu personagem agora. 2a."
O novo personagem nasce só depois das duas etapas (o peso dos atributos e a build). Este rascunho é a forma proposta; as perguntas do turno 42 decidem o que fica.

## 1. Por que Ferord não ganhou nada (o diagnóstico)
- **O teto engolia o ganho.** O Malho Quente deu prumo 1 em cada obra, mas o prumo das ferramentas e do Fogo Guardado já batia o teto de 5: somou zero.
- **A habilidade só sobe com risco.** A Mão de Reparo ficou no Iniciante, 0 de 7 marcas: o conserto na vila não marca (o freio 1 de 29.2).
- **Nada se escolhe.** As habilidades vinham do mestre, do estalo ou da lição; o jogador não montava nada. Seis vagas, nenhuma decisão.
- **O atributo pesava pouco** (÷ 10): Força 50 e 69 davam +5 e +6. A etapa do peso já respondeu: 5 + (atributo − 50) ÷ 5 e +1d4 a cada 10 acima de 40.

## 2. Os princípios (o que a build não quebra)
1. **Nenhum nó morto.** O que um nó daria e o teto engole vira outra coisa, escrita no próprio nó (o prumo que passa de 5 vira cheio; o acerto que passa de +8 vira dano TÉCNICA). Ganhar um nó sempre muda um número que se vê.
2. **A escolha custa.** Em cada ramo há uma **forquilha**: dois nós, só um. Quem toma um fecha o outro (até refazer, se a resposta 4 deixar).
3. **O dado é de script, o preço é de tudo, os tetos ficam** (as categorias, o teto 100, a pilha ×7, a TÉCNICA +40%, a morte de vez). A build dá variedade, não poder sem fim.
4. **As portas de hoje ficam.** O mestre, o livro, o estalo, a cópia, o legado e a classe continuam dando habilidade; a árvore é mais uma porta, e a que o jogador escolhe.
5. **O mundo também tem build.** Rivais e gente com nome montam a deles pela semente e pela vida (o mesmo motor), para a luta continuar justa.

## 3. A forma proposta (a pergunta 2 decide)
**Uma árvore por caminho** (os 17: as mãos de arma, os ofícios, as tradições), cada uma com:
- **três ramos**, cada um com quatro degraus (I a IV); o degrau pede a mão no caminho (I livre, II Aprendiz, III Treinado, IV Mestre);
- **a forquilha** no degrau II de cada ramo (dois nós, um só);
- **o selo** no topo: pede o degrau IV em dois ramos; um por árvore;
- **os cruzamentos:** nós que só abrem com o degrau II em duas árvores diferentes (a sinergia: forja + peso, tiro + caça, fé + cura, manha + comércio...).

### O exemplo: a árvore da FORJA (os nomes e o desenho; os números são do banco)
| Ramo | I | II (forquilha: um só) | III | IV |
| --- | --- | --- | --- | --- |
| **A LIGA** (a matéria) | Olho de Matéria: sabe o defeito do metal; +1 na soma com matéria que ele mesmo tirou | Liga Dura (+durabilidade, a Couraça mais fácil) **ou** Liga Leve (a arma pesa uma faixa abaixo) | Fundir: duas matérias de uma categoria viram uma acima, com risco de perder as duas | Liga de Núcleo: a obra de núcleo arrisca menos sair abaixo |
| **A TÊMPERA** (o risco) | Têmpera Certa (a de hoje) | Têmpera de Água (+3 na soma, 1 em 6 trinca) **ou** Têmpera de Óleo (nunca trinca; +1 efeito na faixa) | Segunda Chama: uma vez por obra, rola de novo o pior d20, pagando 1 de matéria | Brasa Viva: o calor do Malho Quente não esfria de noite |
| **O GUME** (a forma) | Ajuste Fino (o de hoje) | Gume Fundo (a arma: +1 no crítico) **ou** Peso Certo (o martelo e a maça: +carga de cabeça) | Assinatura: a peça com o nome dele ganha um efeito inventado por ele (a porta de INVENTAR) | A Forma Nova: forja uma forma que não está no catálogo |
| **O selo** | Mão de Mestre Ferreiro: a categoria do teto deixa de cortar efeitos para 2 | | | |

Um cruzamento: **Quem Forja Sabe Bater** (forja II + peso II): com a arma que ele mesmo forjou, +1 no acerto e o efeito dela vale como um degrau acima.

### O exemplo: a árvore do PESO (o martelo e a maça)
| Ramo | I | II (forquilha) | III | IV |
| --- | --- | --- | --- | --- |
| **A RODA** (o ritmo) | Batida Firme | Roda Larga (+1 batida no teto) **ou** Fecho Seco (o fecho erra e não perde metade) | Entrada Quente | Roda do Malho (o apelão: só no IV) |
| **O TRANCO** (quebrar) | Tranco de Luta | Golpe de Quebra **ou** Derrubar (a carga de pernas no golpe pesado) | Desarmar | Rachar o Escudo |
| **A BIGORNA** (aguentar) | Guarda de Bigorna | Teima **ou** Calejo (−1 dano por golpe que passa) | Manter o Chão (não cai, não recua) | Muralha (o colado ao lado ganha a sua Defesa a −2) |

## 4. O que vem depois (já no pedido; não neste turno)
A luta com manobras (o desarmar, o agarrar, o terreno, o golpe que prepara outro), a forja em ramos (acima, o começo), a magia que se inventa (forma, alcance, duração e preço que se combinam). Cada uma com as suas perguntas.

## 5. A ordem do trabalho
1. As respostas do turno 42 (as quatro perguntas).
2. O peso dos atributos no motor (uma conta só, `tabelas.bonus_atr`, no lugar dos ÷ 10), medido no banco (a luta muda: o banco novo diz o quanto).
3. As 17 árvores escritas (os nós, as forquilhas, os selos, os cruzamentos) e medidas no banco, como as habilidades de 29.5.
4. O nascimento: `cria.py ofertas` e o jogador monta a build com os pontos de partida.
