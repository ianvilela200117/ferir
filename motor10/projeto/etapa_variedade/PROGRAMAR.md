# Programar a variedade: um subagente por área

Ordem de serviço para a conversa que vai programar. O que se quer de cada área, e por quê, está em `DESENHO.md`, nesta pasta: **todo subagente lê a seção 0, a 14 e a da área dele.** O diagnóstico de hoje está em `REVISAO.md`. O modelo de materiais é o do Ferir: `compendio/06_essencias_materiais.md`, na raiz do repositório.

**[J]** = o jogador pediu ou decidiu. **[P]** = proposta do Mestre: pode mudar se o banco de provas mostrar que desequilibra, e a mudança é dita no fim.

## Regras que valem para todos
1. **O save é sagrado.** Ninguém escreve em `motor10/mundo/` até a onda final. `mundo/eventos.jsonl` e `REGRAS.md` nunca se abrem inteiros: grep.
2. **Subagente programa e roda prova, mas não joga.** A regra do CLAUDE.md (nenhum script do jogo em subagente) segue valendo para o jogo: `turno.py`, `ato.py`, `viagem.py`, `fala.py` e qualquer dado sobre o save real. Aqui o subagente só roda as `provas_*.py` e medidas em mundo de teste.
3. **Cada subagente trabalha na própria cópia (worktree).** Antes de começar, conferir com `git log -1` que a cópia parte do último commit do ramo de trabalho. O `main` está velho e não serve.
4. **Característica, não número.** Cada coisa nova muda o que se pode fazer. "+N" sozinho não conta como variedade.
5. **O jogador e o mundo usam as mesmas regras.** Rival, soldado e mercador também usam o que é novo.
6. **Efeito de peça forjada continua sorteado** para todo mundo [J]. A característica da matéria é certa, porque quem forja escolheu a matéria; o resto sai no sorteio.
7. **O que já existe não piora.** A matéria comum de hoje vira a versão sem característica. Nenhuma peça, habilidade ou classe do save perde nada.
8. **Arquivo próprio.** Cada área cria o seu (`tabelas_X.py` e `X.py`) e toca nos grandes (`luta.py`, `oficio.py`, `estado.py`) só com ganchos pequenos. Quem é dono de cada gancho está no contrato da onda 0.
9. **Pronto quer dizer:** prova nova da área passando, provas antigas passando, regra escrita em `REGRAS.md`, e o que o Mestre precisa na mesa escrito em `GUIA_MUNDO.md`. Prova que falha se conserta; não se apaga nem se afrouxa.
10. **O que é segredo do mundo** (onde estão os materiais altos, os chefes, os reinos ainda não vistos) não vai para o jogador, nem no resumo final.

## Onda 0: o contrato (o chefe faz, sozinho)
Escrever `CONTRATO.md` nesta pasta, antes de chamar qualquer subagente:
- a lista fechada de essências (partir das 24 do Ferir), cada uma com oposta que bate dos dois lados;
- o que cada essência faz em arma, armadura, ferramenta, foco e magia, por categoria;
- os nomes dos campos novos em matéria, peça, núcleo, bicho e lugar;
- qual área é dona de cada arquivo e de cada gancho;
- o teto de força de uma peça com matéria, núcleo e efeitos somados;
- as ligações: para cada área, o que ela dá às outras e o que recebe (ao menos duas de cada).

## As áreas

### Onda 1: a base
**1. Materiais** · Matéria com nome e característica: metal, madeira, erva, couro, osso, peçonha. Cancelar magia, ampliar magia, velocidade, fogo, vento, teleporte e o resto das essências [J]. A mesma matéria muda conforme vira arma, armadura ou ferramenta, e tem um defeito. Matéria Épica, Única e Lendária, em lugar mais perigoso [J]. Preço, coleta e mercado das novas. Comum e Incomum também ganham variedade.

**2. Efeitos das peças** · Efeitos próprios da Rara, da Única e da Mítica, que hoje não têm nenhum. "Apelões" que se forjam para todo tipo de peça, inclusive escudo e foco, no nível dos de coleta [J]. Vento, raio, teleporte e antimagia que se usa.

**3. Monstros e núcleos** · Couro, osso e peçonha guardam a espécie. Todo chefe deixa algo com a característica dele [J]. Cada núcleo dá um poder muito forte, ligado ao monstro [J]. Espectro, alma e fogo-fátuo deixam matéria. Mais espécies no topo além de hidra e dragão. Fraqueza e resistência por elemento.

### Onda 2: o que usa a base
**4. Ofícios** · Núcleo exigido só na Mítica; na Épica, Única e Lendária é opcional e, posto, dá o poder do monstro [J]. Abrir a forja Mítica [J]. O campo `nucleo_de` já é gravado e ninguém lê: passar a ler. Couro, cozinha, alquimia e encanto mais fundos. A exigência do núcleo está em cerca de 10 programas: grep `pede_nucleo`, `nucleo`, `FORJA_ATE`, `MATERIA_ATE`.

**5. Armas** · Gesto e Artes próprios por família: maça, martelo e malho deixam de ser iguais; arco e besta também. Mais famílias. A matéria deixa marca na arma. Árvore para o punho.

**6. Equipamentos** · Lugares novos no corpo: anel, capa, luva, bota, cinto. Tipos de escudo e de amuleto. Conjuntos com bônus. Peça que serve fora da luta (estrada, fala, coleta, ofício).

**7. Magia** · Vento, raio, terra e água como elementos inteiros. O elemento importa contra quem se luta. Antimagia, velocidade e teleporte como caminhos. Matéria e núcleo mudam o feitiço. Mais feitiços de grau 3 e 4.

### Onda 3: a gente
**8. Habilidades ativas** · Muitas mais [J], sobretudo de ofício, estrada, coleta e conversa, que quase não existem. Couro, alquimia, encanto, coleta e caça ganham as próprias.

**9. Habilidades passivas** · Muitas mais [J], inclusive as que rendem sozinhas (prata, matéria, treino, fama, vida), com freio para não quebrar a economia. Vaga separada: passiva não disputa lugar com golpe [P]. Passiva ganha jeito e trança como as ativas. Menos nó de "+N" na árvore.

**10. Classes** · A classe evolui e se ramifica pelo que a pessoa fez. Escolhas dentro da classe. Passivas e fraquezas próprias, em vez de divididas por caminho. Classes que conversam com material, elemento e monstro.

**11. Luta** · Usar o cenário (derrubar, queimar, subir, empurrar contra algo). Falar no meio da luta: ameaçar, negociar, poupar. Inimigo escolhe alvo e manobra conforme quem é, e usa gestos. A tática pesa mais perto da categoria. Na parada, mostrar ao jogador as habilidades e magias que ele pode usar.

### Onda 4: o mundo
**12. Reinos e política** · O jogador achou o mundo pequeno, com reinos de poucas cidades [J]. Hoje há um reino de pé, com 1 capital, 2 cidades, 5 vilas, 5 aldeias e 3 postos.
- Meta [P]: 5 reinos de pé (Belogar e mais 4), cada um com capital, ao menos 4 cidades, vilas e aldeias. Belogar também cresce, em províncias distantes.
- Governo, lei, crime, crença, costume, ofício forte, matéria própria, casas, história. Diplomacia, comércio, guerra e espiões entre eles. O jogador pode ter posição em cada um.
- Nada do que existe muda de lugar nem de nome. A história nova encaixa nos 825 anos já escritos (`mundo/HISTORIA.md`, por grep) sem contradizer.
- O dia do jogo não pode ficar lento: terra longe anda com menos detalhe até o jogador chegar perto. Medir antes e depois.

**13. Lugares e exploração** · Cidades com bairro, orgulho, problema e segredo. Ermos de tipo novo com regra própria. Masmorras com passado e mais de um fim. A matéria alta mora nos mais perigosos, com sinal antes do perigo e preparo que conta.

### Onda 5: a vida
**14. Gente e relações** · Desejo, medo, segredo, dívida, jeito de falar e limite para cada pessoa com nome, e o Mestre vê isso quando ela entra em cena. Relações que duram. Companheiro com vontade própria. Rival e vilão com motivo.

**15. Cenas, missões e arcos** · Missão com motivo escondido, complicação e mais de um final. Pedidos, encomendas e notícias com muitas versões e continuação; dois pedidos iguais ao mesmo tempo, nunca. Falha que não é só morte. Arcos longos com viradas em camadas.

**16. Oficina, marca, legado e economia** · A peça vendida volta em história. Marca com fama e imitador. Oficina que cresce, aprendiz com sonho próprio, encomendas com dilema. Destino para o dinheiro. O caderno do que o jogador já descobriu.

## Como cada onda fecha
1. Cada subagente entrega primeiro meia página de desenho; o chefe confere com as cinco perguntas do `DESENHO.md` e com o contrato, e só então ele programa. Os da onda rodam em paralelo; o chefe junta um de cada vez e roda as provas entre um e outro.
2. O chefe dá nota de 0 a 10 a cada área, em variedade e em profundidade. Abaixo de 8,5, volta para o subagente com o que falta.
3. Medir a luta: o conjunto Lendário ainda vale um exército, a Mítica vale mais, e nível baixo com peça baixa não ficou invencível.
4. Commit e push, e uma linha em `PROGRESSO.md`, nesta pasta: o que entrou, a nota, o que falta. Se a conversa cair, a próxima continua dali.

## Onda final: entrar no save
1. Todas as `provas_*.py`, em partes para não estourar o tempo.
2. Ensaiar numa cópia do save: entrar com tudo, rodar 30 dias, `estado.py valida`.
3. Commit do save como está. Só então a entrada no save real, por evento, no molde de `estado.py entrada` (os eventos só crescem; nada se reescreve). O relógio não anda e nenhum dado do jogador rola.
4. Conferir que Ferroem continua igual: nível, vida, prata, peças, habilidades, encomendas e perguntas abertas.
5. O que mudou para ele vira notícia ou descoberta dentro do jogo, não lista de regras.
