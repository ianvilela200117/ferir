# A ETAPA DO DIA 310: o contrato (as respostas do turno 88)

As respostas do jogador (no caderno: 5a · 6a · 7c · 8a · 9a), nas palavras dele: "esse save também é muito medieval e pouco mágico, não se tem poção de cura, muitos magos, muitas classes
diferentes. 1a, mas a habilidade deve ser de acordo com a build montada no nascimento. 2a: o sistema de forja antes eu gostava, como matéria, técnica, acaso e um quarto que não lembro; a forja ficou
difícil não pela complexidade, ficou algo simples e difícil pra caramba; nos outros saves até a Sorte que eu upava contava: Agilidade e Força upavam a técnica, Percepção e outra coisa a matéria,
outra coisa o acaso, e outra upava a outra coisa. 3c. 4a, os povos A. 9a."

O QUARTO que ele não lembrava é o PROCESSO (SATISFY v5.2, linhas 261-267 e 779-789): matéria, processo, técnica, e no fim acaso OU paciência.

## 0. Regras de quem constrói (valem para todas as partes)
1. Trabalhar SÓ na sua cópia (worktree). NUNCA escrever em `motor10/mundo/`, nem rodar `turno.py`, `cria.py`, `estado.py mestre`, `ato.py`, `caca.py`... contra o `mundo/`. Prova que precisa do save copia-o
   para uma pasta temporária e usa `MOTOR10_MUNDO=<cópia>`. Os bancos (`provas_*.py`) já rodam em pasta temporária.
2. Mexer só nos arquivos da sua parte (a tabela da seção 9). Se precisar de um ponto num arquivo de outra parte, mexer o mínimo (uma linha, um gancho) e DIZER no relatório.
3. NÃO editar `REGRAS.md`, `GUIA_MUNDO.md`, `LEIA.md`, `MUDANCAS.md`, `CLAUDE.md`: escrever o texto da regra em `projeto/etapa_310/regra_<parte>.md` (o texto do capítulo, as linhas velhas a trocar com
   arquivo:linha, as linhas do GUIA, e a linha do MUDANCAS). O Mestre junta.
4. Português no código, nos textos e nos nomes, no estilo do repositório (docstrings que explicam o porquê; linhas de até ~200 colunas). Números só nas `tabelas_*.py`. Nada de identificador de modelo.
5. Todo dado de jogo sai de `teste.py`/`secrets`; o oculto não vai à mesa; a prata não nasce (só `gera`/`mestre`); nenhum texto do jogo promete o que o código não faz.
6. A LEI VELHA QUE O JOGADOR MUDOU, a prova muda junto (reescrita, com a meta nova e o porquê no texto da prova). A lei que ele NÃO mudou segue valendo: se a prova dela cai, o conserto é no motor, não na meta.
   Nenhuma prova é apagada nem pulada para ficar verde.
7. Todo campo novo tolera a ausência (saves velhos: `ensaio/`, vila de teste). `estado.valida(E) == []` depois de tudo.
8. Falhas já conhecidas da linha de base com N=300 (ruído ou aceitas): DN1, HB1 (N pequeno), M10 do `provas.py` (N pequeno), AN5, AN6, ROBÔS do `provas_ano`, e a "A FORJA DA GAZUA E DA ARMADURA MIÚDA" do `provas_manha`
   (falha às vezes: conferir se é só o dado). O resto passa hoje e tem de passar depois.
9. No fim: commit na sua cópia (mensagem em português, com as linhas de atribuição pedidas no pedido), sem push.

## 1. A FORJA DE QUATRO PARTES (parte FORJA)
Vale na forja e no couro (a Lei do Valor). O encanto, a alquimia, a gravação, a runa e o ajuste seguem no teste de passar (2d20), com o conserto da seção 1.7.

### 1.1 A conta
A obra rola QUATRO dados, um por parte, cada um 1d20 que rola de novo no 20 e soma. Cada parte tem a sua soma; o TOTAL é a soma das quatro; o total dá a categoria, como hoje (a maior CD alcançada, até o teto).

O bônus de um atributo na obra: `b(A) = 5 + (A − 50) // 5`, com A de agora (o nascimento, o nível, o uso: TUDO o que ele sobe conta), até 100. Função própria (`tabelas_oficio.bonus_parte`), sem depender de `T.PESO_NOVO`.

| parte | atributos na forja | no couro | o que mais soma |
|---|---|---|---|
| MATÉRIA | Percepção + Inteligência | Percepção + Inteligência | a matéria (0/20/40), o núcleo (20/40/60 para Épico/Único/Lendário), a receita (+2) |
| PROCESSO | Vigor + Sabedoria (com núcleo: Afinidade + Sabedoria: o núcleo se acorda) | Vigor + Sabedoria (idem) | a oficina (0 a 4), o fogo (+2) |
| TÉCNICA | Força + Agilidade | Agilidade + Agilidade | o martelo e a tenaz (as tabelas de hoje), a bigorna (+2), a árvore, a pena do corpo |
| ACASO | Sorte + Sorte | idem | o ajudante (+2) |
| ou PACIÊNCIA | Vontade + Vontade | idem | o ajudante (+2) |

- A MAESTRIA (0 a 8) soma em CADA uma das quatro partes.
- O dom (visto ou escondido) segue com a mesma tampa do preparo (preparo + dom ≤ 8) e entra na Técnica; o escondido vai no total, não na conta da mesa.
- Os ganchos de povo (seção 4) entram por `povos.mod(p, 'obra', oficio=..., metal=True/False)`: soma em Matéria, Processo e Técnica (3 vezes o número), dito na mesa.

### 1.2 As escolhas de quem forja (ditas ao abrir a obra e guardadas nela)
- `quarto=acaso` (o padrão) ou `quarto=paciencia`. O ACASO: o 20 dele vale DOIS efeitos. A PACIÊNCIA: o dado dela não explode, e nem o 1 nem o 20 pesam; a obra leva METADE a mais de blocos (arredonda para cima, no mínimo +1).
- `capricho=materia|processo|tecnica|acaso` (uma parte só; opcional): essa parte rola DUAS vezes e fica a melhor; mais metade dos blocos. As duas escolhas somam (o dobro do tempo).
- O NPC (e o robô) usa o acaso, sem capricho, salvo onde a prova pedir.

### 1.3 Os dados especiais (só os dados que contam; o da paciência não conta)
- cada 20 da cadeia: +1 efeito (o do acaso, +2); · UM 1: um efeito a menos; · DOIS 1: a peça cai uma categoria (a Comum sai tosca); · TRÊS 1 ou mais: a matéria se perde (a ferramenta Épica segura, como hoje);
- DOIS 20 (ou mais) abrindo: a OBRA-PRIMA (sobe uma categoria se o teto deixa; no teto, +1 efeito).
- A fagulha (o 19), o quase, o prumo, o lastro, a têmpera, o molde e o laço seguem com o sentido de hoje, com as janelas na escala nova.

### 1.4 A escada (o ponto de partida, da conta exata; afinar no banco)
`VALOR_CD = [80, 120, 160, 204, 260, 322]`; matéria [0, 20, 40]; núcleo {3: 20, 4: 40, 5: 60}. A régua da faixa na escala nova: falta até 3 → 4 efeitos, até 8 → 3, até 13 → 2, até 25 → 1. SEGURA 5→8, QUASE 6→9.
O teto, a porta do degrau (Treinado), os blocos por categoria (3^cat), o limite de efeitos e a perda abaixo da CD do Comum seguem.
As quatro partes somam em média 44 nos dados (desvio 14,4). Um atributo que sobe 10 dá +2 (a Força, a Agilidade, a Percepção, a Inteligência, o Vigor, a Sabedoria) ou +4 (a Sorte ou a Vontade, que valem dobrado).

### 1.5 As metas (pela conta exata)
| quem | obra | meta |
|---|---|---|
| o recém-nascido do berço da forja (Iniciante, forja de vila, receita, fogo e bigorna até o Incomum, martelo e tenaz Comuns) | matéria Comum | faz a Comum 95% ou mais |
| o mesmo | matéria Incomum | Incomum 50 a 70% (hoje 28%) |
| o mesmo | matéria Rara | Rara 6 a 15%, Incomum a maior parte |
| Treinado de build de forja, equipado (atributos de forja ~62 a 75) | matéria Incomum | Incomum ou melhor 90%+; Rara 15 a 35% |
| o mesmo | matéria Rara | Rara 70 a 90% |
| Mestre do mundo (atributos do NPC de hoje) | núcleo Épico | Épica 25 a 45% |
| Mestre de build | núcleo Épico | Épica 70 a 90% |
| Mestre tardio (mão 7 a 8, ferramentas Épicas) | núcleo Único | Única 35 a 60% |
| Lendário de build (ferramentas Únicas) | núcleo Lendário | Lendária 8 a 25% |
| o melhor possível (tudo 100, ferramentas Lendárias) | núcleo Lendário | Lendária 60 a 85% |
A CADA ATRIBUTO CONTA: +10 em qualquer um dos nove atributos da obra sobe a chance da meta de quem está no meio da régua em 3 pontos ou mais (e a conta da mesa mostra isso).
A loja não vira mina (FJ8, MA9, HB9): se a forja mais farta passar da meta, quem cede é o que a loja paga (`tabelas_mercado`: a peça repetida, o PAGA_PECA), nunca as chances de cima. As janelas da ESCADA (Rara, Épica, Única,
Lendária em dias) podem encurtar até um terço em relação às de hoje, e a prova diz a janela nova.

### 1.6 O que a mesa vê
Antes (o `pede`, o `valor`): as quatro partes, uma por linha, com os atributos pelo nome, o que soma e quanto; a conta fecha (nenhuma parcela escondida, fora o dom não visto); a chance de cada categoria; qual atributo
levantar rende mais ("+10 de Sorte: +4 no Acaso"); as escolhas (acaso ou paciência, capricho) com a chance de cada uma e os blocos.
Depois (o remate): cada parte com o seu dado, a sua soma e uma palavra (falhou feio no 1, fraca, boa, brilhou no 20), o total, a categoria, os efeitos.
A prova do dado de verdade contra a conta exata continua (obra por obra).

### 1.7 O resto da oficina
- `encanto.py` e `alquimia.py` passam `**oficio._bonus_lei(p, k)` ao `teste.rola` (hoje o dado e a conta da mesa podem divergir com o peso novo ligado).
- O AJUSTE (a forja e o couro no teste de passar): o bônus deixa de ser a Afinidade "da lei" e passa a ser a média dos dois atributos da TÉCNICA daquele ofício, na régua de antes (÷ 10), de agora.
- `T.PESO_NA_OBRA` sai (a obra tem conta própria). `nivel.afinidade_lei` deixa de existir na obra; NV6 e AT2 se reescrevem ao contrário ("a Lei do Valor VÊ tudo o que ele sobe").
- `pecas.obra` (o ferreiro do mundo), `rivais`, os robôs da loja: pela mesma conta e os mesmos quatro dados.
- O treino do uso: cada parte treina o MENOR dos seus dois atributos, 1 por obra rematada (o acaso, a Sorte; a paciência, a Vontade), além do que a bancada já treina.
- A obra aberta no save antes desta etapa (sem `quarto` nem `capricho`): vale o padrão.

## 2. O PESO NOVO FORA DA LUTA (parte PESO)
`T.PESO_NOVO = True` (o bônus 5 + (A − 50) ÷ 5 e 1d6 a cada 10 acima de 40), fora da luta e fora da obra: a coleta, o rastro, a fala, a manha, a viagem, a masmorra (fora do golpe), o sono, o exame de classe, a praga.
`PESO_NA_LUTA` e `D4_NA_LUTA` seguem desligados. Metas:
1. Quem tem 50 fica, em cada teste fixo, a ±5 pontos de hoje; quem tem 70 passa a ganhar 12 a 25 pontos em relação a quem tem 50; quem tem 40 perde. Sem degrau absurdo entre 49 e 50 (hoje +4,5 de uma vez): alisar se der.
2. A FUGA NÃO DESABA (a queixa: "pra coletar eu morro toda hora"): Agilidade 50 contra a ratazana e contra o lobo fica entre −3 e +8 pontos de hoje; Agilidade 70 foge bem mais que hoje. Quem não rola (o `passivo`) entra com metade
   do que o peso novo lhe daria a mais. Prova nova.
3. A fala não conta em dobro: o mesmo par (50 contra 50) dá a chance de hoje ±4.
4. A coleta: o Treinado de Força 75 tira o metal Raro em 33 a 45% por bloco (não cai para 20%), o de 90 em 50 a 65%; a trava da mão segue.
5. A manha: as metas da MA8 (o Leigo de Agilidade 60 na gazua: 55 a 75 / 20 a 40 / até 15%; o Mestre duas acima até 40%): CDs novas por tabela.
6. A mesa diz os d6 (a conta escrita bate com o dado): `caca`, `fala`, `manha`, `alquimia`, `masmorra`.
7. As lojas-mina (MA9, HB9, MG8) seguem nas metas.
A tabela "o que +10 muda" (cada atributo, onde entra, quanto) vai para o `regra_peso.md`, para o GUIA.

## 3. (junto da seção 7) A LUTA
Ver a seção 7 (a build) e a 8 (as Artes).

## 4. OS POVOS (parte POVOS): uma vantagem muito grande e uma desvantagem muito grande
A lei velha ("nenhum povo pese mais que o Grande Dom", soma zero) SAI. A lei nova: cada povo é claramente o melhor em alguma coisa e claramente o pior em outra; nenhum é o melhor escolhido para tudo.

| povo | atributos (os doze) | a vantagem grande | a desvantagem grande |
|---|---|---|---|
| humano | nenhum | A SEGUNDA INCLINAÇÃO (qualquer caminho) e aprende depressa: experiência ×1,25 e marcas de habilidade ×1,25 | sem traço, não vê no escuro, vida curta, nenhum atributo acima |
| anão | Vigor +10, Vontade +10, Força +5, Agilidade −15, Carisma −5 | A FORJA E A MINA: na obra de metal, +2 em Matéria, Processo e Técnica; na coleta de metal, +4; vê no escuro; o veneno pela metade | LENTO: foge mal (−4 na fuga), o verde contra (a Conjuração do verde −3, a coleta de erva −4), a iniciativa pela Agilidade baixa |
| elfo | Agilidade +15, Percepção +15, Afinidade +5, Força −15, Vigor −12 | O TIRO E O OLHO: +1 no acerto do tiro; rastro +4; vê no escuro; vida longa | FRÁGIL: pouco PV, a arma e a armadura pesadas pesam |
| meio-orc | Força +20, Vigor +5, Inteligência −10, Carisma −15, Afinidade −10 | A FORÇA E A FÚRIA: abaixo de metade do PV, +1 no acerto e +10% no dano (gancho próprio, sem ocupar vaga); vê no escuro | A GENTE DESCONFIA: fala −4, a opinião de quem o conhece começa 2 abaixo, a loja cobra 10% a mais; encanto −3 na soma |
| pequenino | Agilidade +10, Sorte +15, Vontade +5, Percepção +3, Força −20 | SEM MEDO E SEM SER VISTO: coragem +4; manha (escondido e furto) +4; a fuga +4; a Sorte (que agora entra na forja e no achado) | MIÚDO: a arma de peso pesado pede +10 de Força a mais; armadura de miúdo |
| gnomo | Afinidade +20, Inteligência +10, Força −15, Vigor −8 | O ENCANTO E O MECANISMO: encanto +3 na soma, Mana +4, gazua e armadilha +4 | FRACO DE BRAÇO e miúdo: pouco PV, coleta de metal e de madeira −3 |

- Os números são o ponto de partida; o banco afina. Os seis atributos novos entram por um campo à parte (`mods_novos`), somado em `atributos.novos`.
- O CAMINHO FORTE: cada povo tem dois caminhos fortes (anão: forja e coleta; elfo: tiro e verde; meio-orc: peso e haste; pequenino: manha e comércio; gnomo: encanto e arcano). No caminho forte o talento rola +2 vezes (vale o melhor) e
  nunca sai Lerdo nem Negado. O humano não tem caminho forte: tem a segunda inclinação, que rola +2 vezes também (hoje +1), à escolha dele. A inclinação do jogador segue somando a dela.
- `povos.mod(p, gancho, oficio=None, **k)`: UM ponto só que lê a vantagem e a desvantagem (o molde é `arvore.mod`). Ganchos: 'obra', 'encanto', 'coleta' (com o bem), 'rastro', 'fala', 'opiniao', 'preco', 'manha' (com a tarefa; aceita negativo e passa do
  teto de 2), 'fuga', 'mana', 'xp', 'marcas', 'conjura', 'acerto' (com a família da arma), 'furia'. Fora do povo (sem campo): 0.
- O que o ganchos muda na luta (acerto do tiro, fúria, Mana) entra na ficha (`estado.lutador`) por chave própria (`povo_p`), nunca `povo` (essa é das criaturas), e também no `povos.gerado`.
- A opinião do meio-orc: um termo à parte na fala e no ensino, sem mexer no `gente.opiniao`.
- A gente viva do save: os atributos gravados ficam; os ganchos valem na hora. NUNCA baixar `vida[2]`, nem mexer em fórmula de PV ou Mana que deixe gente viva fora da faixa (o `valida`).
- METAS: (a) o duelo de mesma arma, mesmo nível, contra o humano (níveis 5, 20, 50): cada povo entre 30 e 68%; no caminho forte de arma dele (elfo no tiro, meio-orc no peso) 55 a 68%; (b) cada povo vence os outros cinco, por margem clara, na coisa
  dele (a conta exata: a obra de metal do anão, o tiro e o rastro do elfo, o dano do meio-orc, a fuga e o escondido do pequenino, o encanto e a Mana do gnomo, a experiência do humano), e perde deles, por margem clara, na desvantagem;
  (c) a arma uma categoria acima ainda decide (quem a tem vence 70%+ de qualquer povo na mesma mão); (d) `valida` limpo na cópia do save.
- A OFERTA DO NASCIMENTO (`cria.ofertas`) mostra de cada povo: a vantagem, a desvantagem, os números dos doze e os caminhos fortes. A segunda inclinação segue só para o humano (os outros têm o caminho forte).

## 5. A MATÉRIA RARA (parte MATÉRIA)
1. À VENDA, pouca e cara: `mercado.funda_rara(E, lid)` só em capital e cidade: metal, couro, osso, madeira e erva Raros; na capital ~8 a 12 de metal, nas cidades 3 a 5; a reposição pequena pelo `produz.<bem>:2` (o caminho A do mapa: ~0,55 do consumo),
   o preço da tabela (108 o metal, com a oferta e a procura, ~200 na prática). A MESA da cidade não estoura.
2. O COLETOR CONTRATADO: `caca.py contrata ID dias=N` (ou `mercado`/`gente`, onde couber melhor): a prata sai do personagem e entra no contratado (a prata fecha); `marca.contrato`; o preço pelo salário oficial e o risco do ermo; aceita ou
   não pela opinião e pela fala (sem recusa eterna). `caca.py coletar BEM ERMO tira=ID com=ID`: quem tira é o contratado (a trava da mão, o atributo e o dado dele), a carga vai a quem paga, o treino a quem tira; ele luta junto. O contrato acaba no dia.
3. NA CÓPIA DO SAVE: os coletores de mão Treinado que faltam (hoje nenhum vivo): `efeitos_entrada_materia(E)` promove por evento `mestre` 2 mineiros, 1 lenhador e 1 ervateiro vivos (a mineira Inês, de Castro Branco, colada às Grutas do Vento, é a primeira) e põe
   a feira rara nas três cidades. O gerador já nasce com eles.
4. O ERMO NÃO É MORTE CERTA para quem vai acompanhado: prova nova: o recém-nascido com um coletor Treinado e uma escolta contratada (`noemia`, caça Treinada, ou parecida) nas Grutas do Vento, 200 idas de um dia inteiro: morre em 6% ou menos, e volta com Raro em 40% ou mais.
   (A escolta se contrata do mesmo jeito.) Se não der, é o preço da escolta ou o acaso do ermo que cede, dito no relatório.

## 6. O MUNDO MÁGICO (parte MUNDO)
1. A POÇÃO DE CURA em todo lugar com gente: as cinco vilas com botica 1 e a produção; as aldeias e os postos com a curandeira que vende 2 a 4 curas Comuns (repõem devagar); a cura Incomum nas cidades; a antídoto e a de mana com reposição.
   Preço de hoje (7 a 8 a Comum).
2. MUITO MAIS MAGOS (a decisão 7c de RASCUNHO_MAGIA.md): quase todo mundo (70 a 85%) sabe um TRUQUE de grau 0 (criar 4 ou 5 truques além da luz: acender, benzer, conservar, remendar, chamar o bicho de casa... pequenos, úteis e baratos, fora da luta);
   uma pessoa em cada cinco (17 a 23%) sabe magia de luta (grau 1 ou mais, ou uma Arte); em cada vila uma benzedeira ou curandeiro com a fé ou o verde; nos ermos (ou na vila colada a eles) o druida e a bruxa, com nome, querer e aprendiz; nas cidades
   a torre da maga com 2 aprendizes, o templo com mais de um sacerdote, um alquimista e um encantador com nome. As listas de feitiços por pessoa pela semente (não a mesma).
3. OS RIVAIS com magia: os arquétipos mágicos das quatro tradições (e o guerreiro com Arte), na semente e no `rivais.novos`; a notícia diz a magia quando ela decidiu.
4. MUITAS CLASSES: hoje são 25 nomes no mundo e quatro cobrem 78 pessoas. O `classe.da_vida` escolhe, pela semente, entre TODAS as da raridade que servem à pessoa (o caminho, a mão, a tradição, o papel, os pares X: e os moldes C: e I:). Meta: 60 nomes ou mais
   entre os vivos, nenhum nome com mais de 8% da gente com classe; raridades: sem classe 15 a 30, Comum 40 a 60, Incomum 15 a 28, Rara 4 a 12, Épica 0,5 a 3 (a CL9 muda por decisão do jogador). E a classe se VÊ: a gente do lugar, na MESA e na apresentação, com a classe e a magia que se
   sabe dela (curto: "Fábio, sacerdote (Benzedor; cura, bênção)").
5. OS BERÇOS NOVOS, no FIM de `R.BERCOS` (a letra dos seis de hoje não muda): o aprendiz da maga (arcano), o criado pela bruxa (pacto), o criado pelo druida (verde), o aprendiz do boticário (alquimia), o criado na rua (manha e adaga). Cada um com a tradição,
   o foco Comum, 2 ou 3 feitiços de grau 0 e 1, a mão de Iniciante, o voto ou o laço que a tradição pede, a soma 340 dos seis, a linha em `tabelas_fio.DO_BERCO` e em `tabelas_atributos.PAPEL`.
6. A MARÉ: a razão no mundo. Na noite do Dia 310 a Mana subiu nas pedras (a "Maré"): quem tinha um jeito acordou sabendo um truque, as boticas aprenderam a cura, a gente dos ermos desceu à estrada. `efeitos_entrada_magia(E)` devolve os eventos (o marco à parte, a gente
   nova por `gera`, os truques e as classes, as poções, a memória e a notícia "a Noite da Maré" que todo mundo ouviu). Quem nasce depois já nasce num mundo assim (`gera.py` igual).
   A gente que o personagem conhecia segue quem era: só ganha o truque ou a classe que lhe serve.
7. Metas: o banco do ano, da região, da magia e das classes; o mundo gerado e a CÓPIA do save com os mesmos percentuais; MESA dentro dos limites; `valida` limpo.

## 7. A BUILD DO NASCIMENTO (parte BUILD; depois das outras)
1. Quem nasce escolhe: 1 povo · 2 berço · 3 inclinação · 4 A BUILD (as três de cada berço: a, b, c) · 5 segunda inclinação (só humano). A build tem nome, a arma (ou o foco), DUAS técnicas de luta da arma dela (um nó de degrau I da árvore e uma Arte pequena, ou duas
   habilidades que cabem: tabela por build), os feitiços, se é mágica, e UMA CLASSE Comum que combina. As técnicas de nascença são presente: não gastam ponto da árvore (`marca.nascenca`), e ocupam vaga como as outras.
   Um berço de ofício (a forja) tem builds de luta e de ofício (o Quebra-Escudo, a Muralha, o Ferreiro de Batalha).
2. A armadilha das vagas: `habilidade.py` e `classe.py` conferem 6 vagas e o gravador usa `arvore.vagas(p)`: trocar todos.
3. A PARADA DA LUTA mostra, para quem o jogador comanda: AS ORDENS DE AGORA: cada habilidade, Arte, feitiço e poção, com a ordem exata a escrever, o preço, o que resta e por que não pode, se não pode. Curto (uma linha por coisa, só o que serve à arma na mão).
4. APRENDER COM MESTRE: quem tem o grau Aprendiz já ensina (até um grau abaixo do seu; quem tem Aprendiz ensina o Iniciante); opinião 0/1/3 (fraca/normal/forte) OU paga em prata pelo salário; blocos 6/10/20; as técnicas que ninguém ensinava (corte fundo, golpe de quebra,
   varrida, teima, brado) passam a se ensinar; a MESA diz quem ensina o quê no lugar.
5. `cria.reabre(E)`: tira as perguntas `cria` abertas e faz as novas (o save tem as velhas abertas).

## 8. AS ARTES: a magia do guerreiro (parte ARTES; a decisão 6c · 8b de RASCUNHO_MAGIA.md, seção 5)
As 24 Artes da tabela do rascunho, uma PEQUENA (degrau II, paga fôlego) e uma GRANDE (degrau IV, paga Mana) em cada ramo das quatro árvores de arma: um nó a mais no degrau (não fecha a forquilha). Motor por dados: cada Arte é uma linha de tabela (alvo: um, os colados, a
linha, a casa; alcance; dano; acerto; efeito: queima, derruba, atordoa, afasta, prende, sangra, defesa; o preço; o tempo), lida por UM executor na luta. A ordem: `N: fazer ARTE [em ALVO | casa X]`. A arma na mão no lugar do foco; o grau sobe pelo uso como toda habilidade
(a Arte é uma habilidade do catálogo, com `arte=True`). O robô (e o rival) as usa. Contra a Arte grande, o amuleto e a Firmeza valem como contra o feitiço.
Metas: cada Arte pequena entre −1 e +14 pontos de vitória no duelo ou na cena dela, nos graus I a P; a grande até +25; nenhuma acima do feitiço do mesmo grau na mão do mago; AR1 e AR2 seguem (o ramo de +3 a +30 SEM a Arte; com ela até +40); a luta de quem não tem Arte
igual byte a byte (a B0).

## 9. Quem mexe em quê
| parte | arquivos |
|---|---|
| FORJA | `oficio.py`, `tabelas_oficio.py`, `teste.py` (o dado de quatro), `pecas.py` (obra), `nivel.py` (afinidade_lei), `encanto.py` e `alquimia.py` (só o `_bonus_lei`), `provas_oficio.py`, as provas da Lei em `provas_dons`, `provas_atributos`, `provas_talento`, `provas_pecas`, `provas_habilidades`, `provas_mercado` |
| PESO | `tabelas.py` (as chaves do peso), `caca.py` e `tabelas_caca.py` (a conta), `fala.py`, `manha.py`, `viagem.py`, `masmorra.py` (fora do golpe), `dragoes.py`, `gente.py`, `classe.py` (o exame), `magia_mundo.py` (a praga), e as provas deles |
| POVOS | `tabelas_povos.py`, `povos.py`, `talento.py`, `tabelas_talento.py`, `atributos.py` (mods_novos), `estado.py` (`_pessoa4b_erro`, `lutador`), `cria.py` (a oferta do povo), um gancho de uma linha em cada ponto de conta, `provas_povos.py`, `provas_talento.py`, `provas_4b.py`, `provas_fantasia.py`, RG13 |
| MATÉRIA | `mercado.py`, `tabelas_mercado.py`, `caca.py` (tira=, contrato), `gera.py` (a feira e os coletores), `provas_mercado.py`, `provas_caca.py` |
| MUNDO | `tabelas_regiao.py`, `gera.py`, `rivais.py`, `classe.py` (da_vida), `tabelas_classes.py`, `magia_mundo.py`, `tabelas_magia*.py` (os truques), `alquimia.py` (a botica), `mercado.py` (funda_magia), `gente.py`, `turno.py` (a gente na MESA), `tabelas_fio.py`, `tabelas_atributos.PAPEL`, módulo novo `mare.py` |
| ARTES | `tabelas_arvore.py`, `arvore.py`, `habilidade.py`, `tabelas_habilidades.py`, `luta.py`, `magia.py`, `provas_arvore.py`, `provas_habilidades.py` |
| BUILD | `cria.py`, `habilidade.py` (o ensino, as vagas), `luta.py` (o texto da parada), `turno.py` (a mesa da criação), `provas_regiao.py` (RG13, RG15) |
A entrada no save é UMA (`etapa310.py entrada`, o Mestre escreve na integração), que chama `efeitos_entrada_*` de cada parte, no padrão de `magia5.py:68` (o marco `entrada/310`, "não roda duas vezes").

## 10. A HABILIDADE ÚNICA DE CADA CLASSE (parte CLASSES; o pedido do jogador depois do contrato: "cada classe também deve ter habilidades especiais, habilidades únicas; já viu um RPG sem habilidade?")
O que há hoje (conferido no código): as 18 classes Comuns e Incomuns do núcleo e os 14 moldes NÃO têm nenhuma própria (só habilidades do catálogo, que qualquer um pode ter, e passivas); e a maior parte das próprias (P) e das passivas (ps) é só
texto: nenhum código as lê, fora os números soltos do campo `luta`.
1. TODA CLASSE TEM A SUA ÚNICA: pelo menos uma habilidade com nome, que nenhuma outra classe tem e que ninguém aprende, copia nem herda por outro caminho. A Comum e a Incomum têm uma (a da Incomum, mais forte); a Rara, a Épica e as de cima, as duas próprias de hoje (ou mais),
   de verdade. A cruzada (o par, o trio) tem a dela pela gramática: o GESTO de um caminho com o SABOR do outro, sempre com nome próprio e efeito diferente do das outras.
2. A ÚNICA SE USA: é uma ordem (na luta, na bancada, na estrada, na conversa, no leito), com preço (fôlego, Mana, 1 por luta, 1 por dia, 1 por obra...), que muda uma cena. Não é um +1 escondido. Vale desde o dia em que a classe entra e cresce com o degrau da classe
   (Recebida, Firmada, Plena).
3. NENHUM TEXTO MORTO: cada própria e cada passiva da tabela passa a ter código que a lê, ou dá lugar a outra que tem. Prova nova (CL-TEXTO): cada chave de PROPRIAS e PASSIVAS é lida por um gancho e muda um número ou uma cena medida.
4. O MOTOR É POR DADOS: na luta, o mesmo executor das Artes (seção 8); fora dela, um gancho por domínio (obra, coleta, rastro, fala, preço, cura, manha, viagem, estudo), num módulo `unica.py`, lido no ponto de conta (o molde: `arvore.mod`, `povos.mod`).
5. O EQUILÍBRIO: a régua de valor por raridade da `ESCADA` (Comum 1 a 5 pontos ao entrar, até 10; Incomum 3 a 7, até 12; Rara 5 a 10, até 20; ...) segue como teto; o item continua decidindo.
6. A MESA MOSTRA: a única aparece na parada da luta (as ordens de agora), na ficha, na oferta da classe, na oferta do nascimento (cada build diz a classe e a única dela) e na apresentação de quem se conhece. O robô, o rival e a gente do mundo a usam.

### 10.1 O catálogo e as decisões (depois da crítica)
O catálogo está em `projeto/etapa_310/classes/` (`comuns.json`, `altas.json`, `cruzadas.json`; a crítica e a lista fechada de efeitos, gatilhos, preços e limites em `CRITICA.md`): 322 habilidades escritas, as 940 classes da semente 5 com a sua. Os números de força NÃO foram medidos: a prova decide.
- OS DADOS NA MESA: a obra pára com os quatro dados à vista (a peça ainda rubra) SÓ quando quem forja tem uma única que mexe neles; os outros fecham num passo só, como sempre. O dado já rolado não se rola outra vez ao retomar (fica gravado na obra).
- `vezes` (fora do grupo TÉCNICA): aceito só nas quatro que o têm, uma ou duas vezes por luta, dentro do teto da pilha.
- A CARGA NA LUTA: o lutador leva a erva, o remédio, o couro, a água benta e as flechas da carga, e o fecho da luta desconta o que se gastou.
- `classe_bateu` passa a ser gravado (o +1 "no primeiro golpe" valia a luta inteira) e a passiva de número 1 deixa de zerar na Recebida (o número vem por degrau, do catálogo). Muda a luta de quem tem a classe: é conserto, e a prova diz de quem.
- A chave com acento de hoje (`resiste_cabeça`, `resiste_ânimo`) fica como apelido: o save não quebra.
- Nenhuma única entra no save sem passar por três medidas: a de luta (o duelo e o 3 contra 3, contra a faixa da raridade), a de mercado (uma estação inteira: nenhuma vira mina) e a CL-TEXTO (muda um número ou uma cena).

### 10.2 Como se constrói (a onda 2; parte do ramo `e310-junta`, que tem as seis partes da onda 1)
DADOS: `motor10/dados/unicas/{comuns,altas,cruzadas,variantes}.json`, UMA habilidade por linha (o git junta sem briga), tirados de `projeto/etapa_310/classes/`. O número mora ali; o código não repete número.
MÓDULOS: `unica.py` (o NÚCLEO: quem tem o quê, em que degrau, limite, preço, texto) · `unica_luta.py` (a parte LUTA) · `unica_oficio.py` (a parte OFÍCIO: obra, coleta, rastro, viagem, encanto, alquimia) · `unica_gente.py` (a parte GENTE: fala, preço, cura, manha, sono, estudo, magia de fora da luta).
A INTERFACE do núcleo (fechada; quem vem depois só a usa):
- `unica.da_classe(chave)` → a lista das habilidades daquela classe (cada uma o dict da tabela), a única primeiro. Vale para TODA chave de classe: núcleo, `C:`/`I:` e as variantes `C:caminho:N`, `X:` (par e trio, pela regra), `U:`, `L:`, `S:`.
- `unica.de(p)` → [(habilidade, degrau 0/1/2, números daquele degrau, números de luta daquele degrau)] das classes acesas da pessoa.
- `unica.mod(E, p, gancho, **ctx)` → a soma das PASSIVAS que valem naquele gancho (a regra dos tetos dentro); 0 para quem não tem classe, sem custo de tempo.
- `unica.pode(E, pid, chave, **ctx)` → None ou o motivo, em português, antes de qualquer dado · `unica.gasta(E, pid, chave, **ctx)` → os efeitos (preço e limite) para o evento do ato · a conta dos usos mora em `marca.unicas` ({chave: [quando, quantos]}), validada pelo gravador.
- `unica.diz(chave, degrau=None, curto=False)` → o texto da mesa (nome, a ordem, o preço, o limite, o que faz, com os números do degrau) · `unica.linhas(E, pid)` → as linhas da ficha/MESA (curtas).
- `unica.aprende` não existe: nenhuma única entra por mestre, livro, eco, lição ou legado sem a classe.
AS CLASSES DE ANTES: `tabelas_classes.PROPRIAS`/`PASSIVAS`/`LIGAS` passam a apontar para o catálogo (as chaves velhas seguem lidas: o save as tem); `classe.ficha` lê os números de lá.
O QUE É PRECISO CORTAR: se uma habilidade pede um efeito que só ela usa e que sai caro ou frágil, troca-se o efeito por outro do vocabulário, guardando a ideia e o nome, e anota-se. O que NÃO se aceita é texto sem código.
A LOJA: o `PAGA_PECA` volta a **40%** (decisão do jogador, REGRAS 1006). O equilíbrio da forja nova contra a loja sai de outra alavanca (a prateleira farta, a bolsa da loja, a peça repetida).
A LENDÁRIA continua difícil para quem existe de verdade (o Lendário de build: 1 em 8 por tentativa de 70 dias); os 81% são de quem tem tudo em 100. O jogador será avisado.
A MESA + o RETOMAR do Dia 90 têm de caber em 22 KB de novo (hoje 23,2 no conjunto): a parte ECONOMIA corta o que é repetido, sem esconder o que decide.
O QUE CADA UM RODA: só os bancos que tocou, N=100 enquanto afina e N=300 uma vez no fim; o `provas.py` inteiro e a bateria toda são de quem junta. Nunca mais de dois processos de prova ao mesmo tempo (a máquina tem 4 núcleos para todos).
