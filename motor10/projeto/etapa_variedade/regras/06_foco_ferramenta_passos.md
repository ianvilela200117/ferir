# Área 6, parte 2: o foco, a ferramenta e o que deixa atravessar

Código: `vestes_foco.py`, `tabelas_vestes_foco.py`. Prova: `python3 provas_vestes_foco.py` e `python3 provas_vestes_vozes.py` (`forca N`: a força, em pares espelhados). Só está aqui o que o código faz.

## O foco

- O nível vem da categoria, como na veste. Linha que não existe no nível: fala o de baixo.
- A hora (nível 1 onde diz "hora"): o feitiço da essência custa 1 de Mana a menos; 2 na hora boa; nada na hora má; nunca menos de 1; o truque segue de graça. O raio é a exceção: só desconta na hora boa, 1, e só no primeiro feitiço da luta que o leva (medido sob chuva, 500 duelos: +8 sem o limite, +1 com ele; teto 3). O feitiço de pão (seta, espinho, juízo) reage como a essência do foco que está na mão, mas só desconta na hora boa, e 1 (no sal, nunca): com o corte da palavra a Mana passou a valer mais, e a seta pela metade dava de +7 a +9 no Incomum, teto 3.
- 1/L: uma vez por luta. O [g] gasta durabilidade do foco (`poupar` paga uma vez por feitiço, e só se alguém foi poupado de fato; acaba com esse feitiço).
- O `custa` do foco vale quando a essência vem de núcleo ou de parte de chefe; a matéria de nome comum cobra o defeito dela.
- Verbos: `chamar VERBO em NOME`. Antes do feitiço, sem ação: `suspender`, `poupar em NOME, NOME`, `arriscar`: manda-se junto do feitiço, no mesmo comando.
- A cerca de `chamar cercar` cai quando o foco que a abriu quebra, sai da mão, ou o dono cai; o registro o diz, e `fugir` volta a valer.

| essência | 1 (sussurro) | 2 (voz) | 3 (lei) | custa |
|---|---|---|---|---|
| fogo | a hora | - | `poupar em NOME, NOME` antes de um feitiço de fogo: quem você disser não queima (gasta a peça) | fogo lançado dentro de casa pega em você: filete de 2 por 2 rodadas |
| gelo | a hora | `suspender` antes de um feitiço com alvo: paga agora, ele fica no ar e sai no começo do seu turno seguinte. Um por vez; você caiu, ele se perde (gasta a peça) | uma vez por luta, congela metade do primeiro feitiço inimigo que lhe tiraria 5% do PV ou mais: a outra metade entra; a que ficou no ar cai duas rodadas depois NA CASA onde você estava, esteja quem estiver. `suspender` continua valendo (gasta a peça) | dedo dormente: -1 em golpe de arma |
| raio | a hora | o feitiço de raio escolhe o segundo alvo, o mais perto do primeiro a até 3 casas: leva metade | guarda a tempestade: uma vez a cada 30 dias, debaixo de chuva, `vestes.py guarda`. Na luta a céu aberto, `chamar tempestade` (1 ação) a solta: chove 5 rodadas, e nelas o raio que salta para o segundo leva o dano inteiro (gasta a peça) | metal no corpo: quando você lança raio ele passa por você e fere 5% do PV |
| terra | a hora | `casca`, `escudo` e `muralha-de-luz` seus não vencem por prazo: ficam até o fim da luta | o chão diz quem pisa nele: ninguém pega o seu lado de surpresa, e quem some a até 20 casas você acha. Em água o chão não diz nada. As paredes seguem sem prazo | não se salta com ele na mão |
| vento | a hora | - | feitiço de um alvo pega os que estão a 1 casa dele, com metade do dano: os seus também | os estados que você lança duram uma rodada a menos |
| peso | a hora | o seu feitiço que fere derruba: Firmeza do alvo, um por turno | uma vez por luta, `chamar dobrar em NOME` (1 ação, Firmeza): por 3 turnos anda 1 casa por vez e fica pesado; no começo de cada turno dele perde 2 de fôlego (gasta a peça) | não se lança correndo: andou 2 casas, não lança |
| água | a hora | a sua cura pega dois, o segundo a até 3 casas: cada um leva dois terços | uma vez por luta, `chamar apagar` (1 ação): o campo do outro lado, ou o que alguém canaliza, se desfaz; a casa do mais perto deles molha (gasta a peça) | na seca, a hora é sempre má: com calor no céu não há desconto |
| sal | a hora | - | uma vez por luta, `chamar fechar` (1 ação): enquanto você não sair da casa, nada chamado nem saltado entra a até 6 casas: nem o seu (gasta a peça) | a sua cura rende metade em quem tem ferida aberta |
| luz | a hora | - | no começo do seu turno, a sombra em campo se desfaz sem Mana: a sua também | lançar no escuro diz a todos onde você está: -1 de Defesa até o seu turno |
| sombra | a hora | - | `chamar marcar` (sem ação) deixa a sua sombra na casa; `chamar trocar`, uma vez por turno, leva você de volta a ela (gasta a peça) | ao sol (sem escuro nem neblina) o seu feitiço fere 10% menos |
| som | a hora | - | uma vez por luta, `chamar esperar em NOME` (1 ação): quem canaliza para no meio da palavra; a Mana volta para ele (gasta a peça) | lançar acorda e chama: quem o ouve ataca você melhor (-1 de Defesa até o seu turno) |
| silêncio | - | `chamar calar em NOME` (1 ação, Firmeza): 1 turno sem lançar | uma vez por luta, `chamar calar o lugar` (1 ação): 4 casas à sua volta, 3 rodadas: ninguém lança nada ali, nem você (gasta a peça) | não abençoa nem comanda de voz: `bênção` não sai |
| vida | a hora | a sua cura fecha ferida: a leve sara, a grave vira leve; uma vez por pessoa por luta | uma vez por luta, `chamar devolver em NOME` (1 ação) quem caiu nesta rodada ou na anterior e não morreu: de pé, com 20% do PV; leva metade da Mana que lhe resta (no mínimo 4) e o salvamento do dia dele (gasta a peça) | não lança nada que envenene ou apodreça |
| podridão | a hora | - | uma vez por luta, `chamar erguer em NOME` (1 ação) quem morreu nesta luta: luta por você com metade do PV até o fim da luta, e volta a ser um morto (gasta a peça) | quem viu não esquece: a gente do seu lado perde 1 de fôlego |
| tempo | os estados que você lança (bênção, casca, prisão) duram uma rodada a mais | `chamar guardar FEITIÇO se me acertarem | se chegar NOME | se eu cair` (1 ação): paga a Mana agora, sai sozinho na hora. Um por vez (gasta a peça) | uma vez por luta, `chamar repetir` (sem ação): o próximo feitiço que você lançar na luta sai duas vezes, a segunda pela metade da Mana (gasta a peça) | depois de repetir, a Mana que sobrar cai pela metade |
| sorte | `arriscar` antes de um feitiço (sem ação): metade das vezes ele sai duas vezes, metade falha e a Mana se vai | uma vez por luta, `chamar roubar a sorte em NOME` (1 ação, Firmeza): até o fim da luta os críticos dele ferem metade (gasta a peça) | uma vez por dia, `chamar dizer` (sem ação) antes de rolar: o primeiro dado do seu próximo golpe ou feitiço é um 18. No dia seguinte, o primeiro lance da luta rola duas vezes e fica o pior | sorte que se gasta: o seu primeiro feitiço da luta custa 1 de Mana a mais |
| passagem | a hora | o seu salto leva um companheiro colado | abre caminho entre dois lugares que você marcou: `vestes.py marca` em cada um (um bloco), e `vestes.py abre [com=ID,ID]`, uma vez a cada 30 dias: um bloco, até 6 pessoas, toda a Mana (com ao menos metade dela). Quem lhe quer mal e está no lugar também passa | sai uma casa errada quando você tem menos de 1/4 do PV |
| espinho | a hora | com o foco na mão, inimigo a até 3 casas fica ancorado: não salta, não some | uma vez por luta, `chamar cercar` (1 ação): um campo de 4 casas; quem sai dele perde a ação e leva 30% de um golpe seu; ninguém foge, nem você, até o foco quebrar ou você cair (gasta a peça) | largar o foco custa caro: cada campo de espinho que você abre lhe custa 2% do PV |
| vazio | a hora | - | uma vez por luta, `chamar abrir o vazio` (1 ação): 3 casas, 3 rodadas: nada se lança ali, nem runa nem frasco de palavra (gasta a peça) | não abençoa e não chama ninguém |
| elo | a hora | bênção, escudo e amparo seus alcançam também um vizinho do alvo, pelo 60% do prazo | uma vez por luta, `chamar juntos em ALIADO e INIMIGO` (1 ação sua e 1 dele): saem num feitiço só, o de dano mais alto que um dos dois sabe, na hora, com 60% a mais no dano e no alcance; a Mana se reparte. A bênção continua alcançando o vizinho (gasta a peça) | se cair o aliado que levava a sua bênção, você perde 10% do PV |
| veneno | a hora | - | uma vez por luta, `chamar temperar em NOME` (1 ação): o próximo feitiço que ele lançar o adoece: veneno por 3 turnos, e quem recebeu a cura ou a bênção dele também (gasta a peça) | cura sua deixa enjoo: -1 de fôlego em quem a recebe |
| sangue | faltou Mana, paga com PV: 3% do máximo por ponto (sem foco, 5%), e o lance NÃO é forçado | - | uma vez por luta, `chamar atar em NOME e NOME` (1 ação, Firmeza de quem não é do seu lado): por 2 rodadas um sente metade do que o outro leva; você pode ser um dos dois (gasta a peça) | PV pago assim não volta por magia na luta |
| fome | a hora; e o feitiço que fere tira 1 de fôlego dele e dá a você (uma vez por turno) | - | uma vez por luta, come metade de um feitiço lançado contra você, e o cospe de volta inteiro, de graça, no seu turno (gasta a peça) | com ele na mão a fome não espera: cada feitiço da essência lhe tira 1 de fôlego |
| mente | a hora | contra quem tem menos de 1/3 do PV e entende palavra, o seu feitiço de dano pede Firmeza no lugar do ferimento: falhou, rende-se; aguentou, o feitiço fere como sempre. Uma tentativa por pessoa | `chamar aprender` (sem ação): guarda o último feitiço que VIU outro lançar na luta, até grau 3; é seu enquanto o foco estiver na mão, com 1 de Mana a mais. Um por vez: aprender outro larga o de antes. A rendição continua valendo | sonha o que o outro sonhava: depois de fazer alguém se render, a sua Mana cai 2 |

### A hora

| essência | boa | má |
|---|---|---|
| fogo | há alguém ou algo queimando | chove, ou você está encharcado |
| gelo | há alguém encharcado, ou neve | há alguém queimando a até 2 casas, ou faz calor |
| raio | chove, ou há alguém encharcado | a luta é debaixo da terra |
| terra | você não saiu da casa desde o turno passado | você está na água |
| vento | há vento e céu aberto | o lugar é fechado |
| peso | há quem voe, ou quem vista placa | você está com metade do fôlego ou menos |
| água | chove, ou há rio, lama ou quem queime | faz calor |
| sal | há morto que anda, ou ferida aberta | você está encharcado |
| luz | está escuro | há névoa |
| sombra | está escuro | há sol aberto |
| som | há três inimigos ou mais que ouvem | você está calado |
| vida | há aliado com menos da metade do PV | há filete de fogo em você |
| podridão | há um corpo no chão | o lugar é bento |
| passagem | há dois inimigos ou mais colados em você | você está ancorado ou preso |
| espinho | há inimigo no mato ou colado em outro dele | não há ninguém a até 2 casas |
| vazio | há feitiço em curso no campo, ou alguém canalizando | você está sob bênção |
| elo | há dois aliados ou mais a até 3 casas | você está sozinho |
| veneno | há envenenado | só há quem não tem vida |
| fome | há inimigo com bênção ou guarda | você está de barriga cheia (a mesa diz) |
| mente | há quem esteja com medo ou confuso | só há bicho e morto |

## A ferramenta na bancada

- Vale na obra de quem a usa (a do martelo e a da tenaz; o jogo conta uma vez; opostas descem um nível). Nenhuma soma passa de +3 no total; o Processo fica dentro do teto comum.
- A lei: uma vez a cada 28 dias por ferramenta (a do tempo: uma na vida).
- Comando: `python3 vestes.py lavra ESSÊNCIA [IID|OBRA]` diz o que gasta; com `sim`, faz. Sem a página, o aviso e a recusa são uma frase só para as cinco: não contam efeito, custo nem condição.
- `guarda`, `marca` e `abre` sem a página: uma recusa só. `abre` não é fuga: detido, expulso, procurado e preso noutro lugar não passam. Passo ruim visto com a estrada já toda andada não para ninguém: a conta vale para a próxima.

| essência | 1 | 2 | 3 | custa |
|---|---|---|---|---|
| fogo | - | um bloco de forja conta por dois, uma vez por obra (obra de 3 blocos ou mais) | - | couro e madeira chamuscam: -3 no Processo da obra deles |
| gelo | o 1 no dado da Matéria não conta entre os uns da obra | - | - | a forja custa a pegar: 1 bloco a mais em obra de 9 blocos ou mais |
| raio | - | o 1 no dado do Processo não conta entre os uns da obra | - | sob chuva ninguém forja com ela: o raio procura o martelo |
| terra | a bigorna firme assenta o metal: +2 na Matéria em obra de metal | - | - | pesa: cada bloco de malho cansa 1 a mais |
| vento | bloco de oficina cansa 1 a menos | - | - | sopra demais: -2 no Processo |
| peso | obra de 9 blocos ou mais leva um a menos | - | - | dedo grosso: amuleto, gazua e adaga têm -3 na Técnica |
| água | a têmpera pega na água dela: +2 no Processo em obra de metal | - | - | sem chuva a água dela fica muda: a obra leva 1 bloco a mais |
| sal | a peça de metal não se come de ferrugem: nasce com 10% mais de durabilidade | - | - | resseca: peça de couro ou madeira nasce com 10% menos de durabilidade |
| luz | antes de abrir a obra, a tela diz o defeito da matéria de nome | - | lê a história inteira de uma peça (`vestes.py lavra luz IID`): quem fez, quem usou, uma vez a cada 28 dias | não esconde nada: -2 no Acaso |
| sombra | a peça não conta quem a fez: sai sem sinal de mão, e ninguém a liga a você | - | - | de sombra o martelo não se vê: -2 na Técnica |
| som | - | o preparo `ajudante` vale +2 a mais: trabalham no compasso | - | a rua inteira sabe quando você forja: -2 no Acaso |
| silêncio | sozinho e calado a mão acerta: +2 na Técnica sem ajudante | - | - | ninguém se ouve: o preparo `ajudante` não soma |
| vida | - | conserta sem matéria uma peça por dia, até metade do que falta (`vestes.py lavra vida IID`) | - | cria raiz na bancada: -2 no Processo |
| podridão | o que já morreu se entrega: +2 na Matéria em obra de couro ou madeira | - | - | cheira: -2 no Acaso |
| tempo | uma vez por obra, o primeiro bloco da obra não cansa | - | uma vez na VIDA da ferramenta: a obra se forja com a mão um grau acima (`vestes.py lavra tempo OBRA`) | cobra depois: no dia seguinte a uma obra fechada, um bloco a menos |
| sorte | peça diferente da última: +2 no Acaso | - | - | não repete: a mesma peça duas vezes seguidas leva -3 no Acaso |
| passagem | o que ficou em casa chega à mão: +1 na Paciência | - | - | 1 em 12 dias ela muda de lugar sozinha: a obra leva 1 bloco a mais |
| espinho | a ponta nasce sabendo: +2 na Técnica em obra de arma | - | - | fere quem a usa: cada bloco cansa 1 a mais |
| vazio | sem nada preso dentro, o ferro se entrega: +2 na Matéria em obra sem núcleo | - | - | obra com núcleo: -3 na Matéria |
| elo | com o preparo `ajudante`, o elo dá paciência aos dois: +2 na Paciência | - | - | sozinho na oficina, -3 na Técnica |
| veneno | a lâmina bebe a têmpera: +2 no Processo em obra de arma | - | - | na casa onde ela trabalha não se come: -2 no Processo |
| sangue | paga 1 bloco a mais com 10% do PV máximo, até 2 por dia (`vestes.py lavra sangue OBRA`) | - | - | o 1 na Técnica corta a mão: ferida leve no braço |
| fome | come uma peça velha sua e se conserta inteira (`vestes.py lavra fome IID`) | - | - | come 1 de metal a mais em toda obra |
| mente | obra igual à anterior tem +1 de prumo | - | - | dá palpite em cada obra: -2 na Paciência |

## Os passos ruins

- Cada lugar pede no máximo um. Cada pessoa passa pela peça (nada), pelo jeito pobre (gasta um bem) ou de cara limpa (paga). Nenhum dado; o de PV para em 1.
- A primeira vez num lugar, a conta se diz antes e a estrada para; dali em diante cobra, ao entrar no ermo e a cada bloco de estrada.
- `python3 vestes.py caminho LUGAR [com=ID,ID] [pergunta=ID]`: do lugar que ele nunca viu cobrar, "?", igual haja perigo ou não, e a quem perguntar: gente que mora ali ou no povoado mais perto conta (1 bloco; quem não gosta dele não conta). Visto, mas sem a página: o sinal, o custo de cara limpa e o jeito pobre; a peça que passa sem pagar é "?". A página (`hab/passo-K`) vem de quem é dali ou de passar com a peça.
- `python3 vestes.py entrega BEM PID` passa o bem ao companheiro.
- Nos lugares da área 13 não há segundo preço.

| passo | cara limpa, por bloco | peça | jeito pobre |
|---|---|---|---|
| o frio que senta | cansaço +2 | fogo ou vida vestida, couro de inverneira, ou Capa de Légua | 1 de lenha |
| a chuva teimosa (o terceiro dia seguido que chove àquela hora) | cansaço +2 | Capa de Légua, ou água vestida | 1 de pano |
| o ar parado | 8% do PV | Máscara de Bico, ou veneno, podridão ou vida vestida | 1 de remédio |
| o branco | cansaço +2 | Máscara de Fenda, ou luz ou sombra vestida | 2 de osso:1 |
| o caminho de cabra | 20% do PV | Bota de Prego, ou terra ou vento vestido | 1 de corda |
| a água sem pé | cansaço +3 | água vestida | 3 de lenha |
| o meio-dia | cansaço +2 | gelo, água ou sombra vestida, ou Avental de Brasa | 1 de água benta |
| o chão deles | cansaço +2 | sal vestido, couro de defunto, ou podridão vestida | 1 de água benta |
| a serra que escuta | 15% do PV | Bota de Feltro em todos, ou silêncio vestido em um | nenhum |

## O que o conserto mudou
- Os verbos do foco aparecem na tela desde a 1ª rodada: `chamar foco` com "?" enquanto o caderno não sabe; usado, o verbo vira página e passa a ter nome. Onde o grau não tem voz própria, a tela da peça diz que ele ainda fala como o de baixo (ou que ainda não fala).
- Bancada: as 24 essências têm pelo menos uma voz boa.
- Passos ruins: o lugar se acha pelo nome e, no mundo sem aquele nome, pelo tipo do chão (sempre o mesmo para a mesma semente). Na estrada cobra por bloco; no ermo e na masmorra, uma vez a cada entrada.
- As leis (nível 3) de gelo, raio, terra, sorte, passagem, elo e mente estão em código. As do mundo: `python3 vestes.py guarda` (raio: a tempestade que está no céu, a cada 30 dias), `python3 vestes.py marca` e `python3 vestes.py abre [com=ID,ID]` (passagem: duas marcas de um bloco; o caminho, a cada 30 dias, até 6 pessoas, um bloco e a Mana toda, com ao menos metade dela). Quem não tem o foco ouve a mesma recusa nas três.
- A sorte dita se paga no dia seguinte, no primeiro lance. O que a mente aprendeu mora no foco: fora da mão, o feitiço some.
- A Firmeza contra o foco é 2d20 + 2 + 4 por categoria DO FOCO; a chance que a tela diz é a que rola.
- `chamar repetir`, `suspender` e `chamar guardar`: o feitiço longo que já foi pago sai na hora, sem canalizar outra vez.
- O que a ordem não pode fazer agora ela recusa antes do turno; o que deixou de poder na vez não gasta nada, e a ação volta.
- A voz que age sozinha se diz quando age, e só então vira página: lançar outra coisa não ensina a lei.
- Medidas (duelo de magos iguais, metade de cada lado; o nível é o de quem costuma ter a peça): ver `provas_vestes_vozes.py forca`. Descidos pela medida: gelo 3 e fome 3 pegam METADE do feitiço (inteiro dava +30 e +32, teto 15); o dado dito da sorte é um 18 (com 20, +16,5); o desconto do raio.

## O que ficou de fora

- Foco: fogo 2; vento 2; sal 2; luz 2; sombra 2; som 2; silêncio 1; podridão 2; vazio 2; veneno 2; sangue 2; fome 2. Nos onze de grau 2 (Épico e Único) o foco fala a voz do Incomum, e a tela da peça o diz: "(neste grau ele ainda fala como o de baixo)"; o de silêncio Incomum e Raro ainda não fala, e a tela também o diz. É assim de propósito, e está aceito aqui: a voz que não coube no motor sai inteira, e não pela metade; escrever essas doze é obra nova, e não conserto. O alcance do raio 3 (o dobro na tempestade) e o "atrás da porta" da terra 3 não entraram: o alcance se lê da tabela em muitos pontos da conta do feitiço, e a luta não tem porta.
- Ferramenta: as linhas marcadas com "-" acima.
- Passos: o da runa (o guardião que acorda não tem mecânica); o dobro de vento e sombra em coro nos passos.
- `custa` adaptado ao que o motor tem: vento encurta estados (os campos não têm prazo); sombra tira 10% do dano ao sol (não há teste de Conjuração); som e luz tiram 1 de Defesa.
