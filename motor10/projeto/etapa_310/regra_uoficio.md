# A regra das habilidades únicas do ofício (a etapa 310, a parte 10)

Escrito pela parte ÚNICAS-OFÍCIO para quem junta. O motor: `unica_oficio.py`. Os dados: `dados/unicas/*.json` (os domínios `obra`, `coleta`, `rastro`, `viagem`, e as da mesa de runas e da botica). O banco: `provas_unicas_oficio.py`, a seção CU7 a CU9 do `provas_unicas.py`.

## 1. O capítulo novo (entra no `REGRAS.md` depois do 33.12, com o número que couber)

### 33.13 As únicas do ofício: a bancada, o ermo e a estrada

**Cada uma tem a ordem dela no script do ofício dela.** A recusa vem antes de qualquer dado e de qualquer preço, e diz por quê. O preço e o limite saem no mesmo evento do ato. Quem não tem a classe não usa a palavra. A ficha e a MESA mostram a ordem exata, o que resta e o que está EM CURSO (até que dia, quantos golpes, o que cobra se quebrar).

**A PEÇA RUBRA.** A obra de quatro partes pára com os dados à vista **só** quando quem forja tem uma única que mexe neles e ainda a pode usar: a Última Martelada, o Avesso, a Brasa na Cinza, o Ferro com Sede. A mesa mostra as quatro partes, o total, o que sai SE FECHAR ASSIM, e cada coisa que ele pode fazer: a ordem, a chance de cada categoria depois dela, e o preço.
- **Os dados ficam gravados na obra.** Retomar (`oficio.py continua`) mostra a mesma mesa e não rola outra vez; a conta é a da hora em que caíram.
- **Um dado só se rola de novo uma vez.** O capricho, a única e o que mais vier não se somam no mesmo dado.
- `oficio.py fecha [OBRA]` fecha como está. Sem mais nada a fazer, a obra fecha sozinha. Quem não tem uma dessas quatro fecha num passo só, como sempre.

**A conta antes de abrir** (`oficio.py pede PEÇA ... [as palavras]`) já traz o que as únicas ditas rendem, e o que as quatro da peça rubra dão no melhor uso.

**O limite de uma obra:** tudo o que as únicas somam nela, juntas (a segunda classe traz outra), não passa de **24**. O teto da obra nunca sobe por causa de uma única. **Ninguém pula um degrau:** com a única, em qualquer degrau da classe, a chance de quem forja fica abaixo da de quem está um degrau acima, na mesma obra.

**As que estão em curso** (o coração cru, o manto, a vereda, o chão calado...): das que somam na mesma conta vale a maior; as penas somam. O dia da virada tira a que venceu.

**O que uma única faz "vir uma categoria acima" vai até a Incomum.** A matéria Rara é da mina e da feira dela.

**A do trio** (`o Ferro Enterrado e o Sangue`) é a do par, com a mesma ordem, e o remate da terceira mãe se ela pegou.

**A gente do mundo** com classe do ofício ganha com a dela pela conta rápida, um número pelo degrau: o ferreiro, +2, +4 e +6 na soma da obra; o coletor a soldo, +1, +2 e +3 no teste da coleta; o rival caçador, 10, 20 e 30% a mais no que a semana de caça rende e a menos no risco dela.

#### As ordens

| Onde | As ordens |
| --- | --- |
| Ao abrir a obra (`oficio.py pede` ou `forjar PEÇA ... palavra`) | `rebite` o Rebite Dobrado · `firme` a Mão que Não Treme · `vigilia` a Vigília da Brasa · `runa=FEITIÇO` a Runa na Brasa · `dente=BICHO` o Dente na Liga · `azeda=FRASCO` a Têmpera Azeda · `sem_lenha` o Fogo sem Lenha · `promessa para=QUEM` a Obra Prometida · `para=INIMIGO` o Ferro do Inimigo · `casca` o Sumo de Casca · `empenha` o Forro de Carne · `solda=MATÉRIA` a Solda de Pacto · `real` a Bigorna Real · `carcaca=SER` a Carcaça Única · `fria` a Forja Fria · `uma_vez` Uma Vez na Vida · `fole` o Primeiro Fole · `molde=EFEITO` o Molde |
| Na peça rubra (`oficio.py`) | `martelada OBRA [parte=P]` a Última Martelada · `avesso OBRA [parte=P]` o Avesso · `cinza OBRA parte=P` ou `brasa OBRA parte=P` a Brasa na Cinza · `sede OBRA [parte=P]` o Ferro com Sede · `fecha [OBRA]` |
| Na oficina (`oficio.py`) | `atica OBRA` o Fogo do Vizinho · `acende` o Primeiro Fole · `pedra ITEM` a Pedra do Rio Serve · `consertar ITEM junto=ITEM` Dois Ferros no Fogo · `forrar ITEM` a Pele por Dentro · `empena` a Pena de Coruja · `assenta ITEM` o Fio Assentado · `enterra ITEM[,ITEM]` o Ferro Enterrado · `ferve ITEM contra=fogo\|veneno\|feitiço` o Couro Fervido · `derrete ITEM` a Volta ao Fogo · `hoste consertar\|fazer [ARMA]` a Oficina de Três Mãos |
| Na mesa de runas (`encanto.py`) | `gravar ITEM FEITIÇO remendo` a Runa no Remendo · `... tinta` a Tinta de Raiz (e `retoca ITEM`) · `... "jura=o que ele jura"` a Jura Gravada (o Mestre diz a quebra: `quebra ITEM`) · `arranca de=PEÇA para=PEÇA` a Runa Arrancada · `verniz ITEM FEITIÇO` o Verniz de Runa · `brota ITEM FEITIÇO` a Runa que Pega · `penhora [OBRA]` o Nome Penhorado |
| Na botica (`alquimia.py`) | `fazer POÇÃO CATEGORIA mae` a Mãe do Vinagre · `... sumo` o Sumo do Dia · `... meio` Nem Cabeça nem Cauda · `... dono=QUEM` o Veneno com Dono · `gota POÇÃO CATEGORIA` a Gota Forte · `ferve [OBRA]` a Segunda Fervura · `unge ITEM` o Óleo do Altar |
| No ermo (`caca.py`) | ao sair: `sair ERMO alvo=BICHO lua` Lua nas Costas · `... certo` Não Há Toca · `sair ERMO come` Onde o Bicho Come · `coletar metal:N veio` o Olho do Veio · `coletar BEM responde` o Cristal Responde · `... dizimo` o Dízimo do Mato · `... palmo` o Palmo a Mais. Lá: `palmo` · `chao` o Chão Não Mente · `cata` o que Ficou no Chão · `raizes` Come do Chão · `bate` Um Trecho na Frente · `cuida QUEM` Sarou no Caminho · `calado` o Chão Calado · `vento larga\|espera\|colado` o Vento na Cara · `olha` o Laço Firme · `veste BICHO` o Cheiro do Bando · `pede_pele` a Pele Pedida · `isca BICHO` a Isca no Frasco · `sinal BICHO` o Sinal na Pegada · `agradece` a Caça Agradecida · `coracao` o Coração Cru · `planta MATÉRIA` e `colhe` a Semente Guardada · `arranca` a Raiz que Grita · `toco MATÉRIA por=MATÉRIA` a Troca no Toco · `marca SER ["pergunta=..."]` a Marca. A palavra `devagar` pára a cada bloco |
| Na estrada (`viagem.py`) | `ir DESTINO marcha` a Marcha do Inverno · `ir DESTINO promessa` a Promessa de Estrada · `bate` · `corvo` os Olhos de Corvo · `vereda` a Vereda da Corça · `calado` · `cuida QUEM` · `acampa N manto=QUEM` o Manto para Três · `cata` · `raizes` · `chao` · `vento ...` |
| Na masmorra (`masmorra.py`) | `fio` o Fio da Volta · `marca` a Porta que Eu Abri · `amarra [com=ID]` e `desamarra` a Correia na Cintura · `calado` · `chao` |

As que valem sempre (o Bicho Lido, o Ermo Conhecido, o Fogo Certo, a Mão de Correia, a Mão de Vila, o Meio Pedágio, o Olho da Erva, o Olho de Oficina, o Olho de Pele, a Peça que Canta, a Pele sem Furo, a Leva Limpa, a Noite Longa, o Faro do Bosque, o Vento Conta, a Mão Cheia, a Limalha) não têm ordem: entram sozinhas na conta, e a mesa as diz nas parcelas. As que esperam um gatilho (Cheiro de Gente, o Vento na Cara, a Correia na Cintura) cobram o preço na hora em que servem.

#### O que cada preço quer dizer
- **O PV que não volta por uns dias** (o Ferro com Sede, o Forro de Carne, o Nome Penhorado) baixa o PV máximo até lá. Sai uma vez por gole. Não mata.
- **A peça PROMETIDA** é de quem a ouviu prometer. Vendida, por quem for, o dom de quem a fez cala. A do Forro de Carne não se vende: volta para a pele dela.
- **A Mãe do Vinagre** nasce na primeira leva dita com ela e come uma dose; depois, uma dose por semana. A leva que falha a mata.
- **A Troca no Toco** devolve o que vale o mesmo, nunca mais; na Plena, cinco Comuns por uma Incomum.
- **A Jura Gravada:** quem decide se o jogador a quebrou é o Mestre, pela cena, e diz (`encanto.py quebra ITEM`). Da Firmada em diante a runa jurada lança uma vez a mais por dia, sem gastar carga.

#### Medido (N = 300; `python3 provas_unicas.py 300 so=CU7,CU8,CU9`)

A obra (a conta exata; quem forja, a obra, sem → com a única no melhor caso, na Plena):

| A única | O melhor caso | Um degrau acima, sem ela |
| --- | --- | --- |
| o Ferro com Sede | Mestre do mundo, obra Épica: 27% → 83% | 85% |
| a Obra Prometida | Mestre do mundo, obra Épica: 27% → 81% | 85% |
| o Dente na Liga | Mestre tardio, obra Única: 42% → 77% | 98% |
| a Carcaça Única | Mestre tardio, obra Única: 42% → 72% | 98% |
| a Brasa na Cinza | Mestre tardio, obra Única: 42% → 67% | 98% |
| a Bigorna Real | Mestre tardio, obra Única: 42% → 65% | 98% |

As outras que somam, na Plena, no mesmo Mestre do mundo e na mesma Épica (27% sem nada): o Rebite, a Têmpera Azeda e o Fogo sem Lenha, 45%; o Fogo do Vizinho, 43%; o Olho do Veio (no metal que saiu dele), 36%; a Forja Fria, 32%. A Mão que Não Treme baixa a chance (21%): ela é contra o 1, não a favor do 20.

A estação (91 dias a usar a única todo dia em que ela deixa, sem encontro que atrase: por cima do que se ganharia sem ela, na Plena, por dia, em matéria ao preço de base e em prata vendida de verdade):

| A única (na Plena, por dia) | Em matéria | Em prata vendida |
| --- | --- | --- |
| o Palmo a Mais | +7,8 | +3,5 |
| Onde o Bicho Come | +7,5 | +3,5 |
| a Raiz que Grita | +7,8 | +3,3 |
| a Semente Guardada | +7,5 | +2,8 |
| o Dízimo do Mato | +6,2 | +2,8 |
| a Pele Pedida | +6,0 | +2,6 |
| o que Ficou no Chão (uma briga a cada três dias) | +4,3 | +2,4 |
| o Olho do Veio, a Mão Cheia (numa mina que não acaba) | +6,0 | +2,1 |
| o Sumo do Dia | +5,8 | +1,4 |
| o Cristal Responde | +3,0 | +1,1 |
| o Olho da Erva | +2,0 | +0,8 |
| a Troca no Toco | +3,0 | −8,2 (troca o que se vende pelo que se quer) |

O limite posto: 8 por dia em matéria e 4 em prata. O bloco do oficial paga 6 por jornal, e o de mestre, 10.

A forja para a loja (o ferreiro de começo, com a única dita em toda obra): por dia, nos cinco primeiros e depois: sem ela 3,7 e 2,3; o Rebite 3,7 e 2,0; o Fogo sem Lenha 3,6 e 2,2; a Última Martelada 3,5 e 1,9; o Ferro com Sede 3,6 e 3,7. Ao nascer, as faixas de sempre (6 e 4) ficam de pé. **Na Plena duas passam da faixa de quem começa** (4 por dia): o Ferro com Sede, 7,1 por dia (197 no mês), e a Última Martelada, 4,3 (127 no mês). Ficam bem abaixo do mês do ferreiro Treinado sem única nenhuma (541), e o preço do Ferro com Sede (o PV que não volta por dias) o robô paga sem ter de lutar.

A botica, na vila sem botica e com a melhor mão de comércio que existe: a Mãe do Vinagre 0,01 e 0,65 de prata por dia (nos cinco primeiros e depois); o Sumo do Dia 0,07 e 0,31; Nem Cabeça nem Cauda 0,06 e −0,11 (perde prata: é de quem bebe). Ao preço de tabela a Gota Forte não faz mais prata do que gastou (as seis doses valem a de cima); com a poção Rara em falta na praça, vender a dose de cima pode fechar a favor num dia, e não é mina: o robô que ferve todo dia em que a conta fecha, na capital, com a Rara em falta, fez +187 de prata numa estação com a ficha no teto (a mão de Mestre em comércio, os atributos em 100 e os nós; 3 gotas, +97 no melhor dia: 2 por dia) e +13 com a ficha de nascença. Derreter uma peça nunca vale mais que vendê-la inteira, e **a Volta ao Fogo devolve do metal que a obra levou** (a categoria que entrou e a conta já com o poupa-ferro, gravadas na peça ao nascer): o robô que derrete e reforja a mesma espada perde metal a cada volta (40 de metal Comum dão 39 espadas com a tenaz que poupa ferro e 38 sem ela, e o metal acaba), e do fogo nunca sai metal melhor do que entrou; a peça que ele não forjou (a comprada, a achada) devolve o da receita, uma categoria abaixo da dela (`provas_unicas.py so=CU9`: os dois laços).

## 2. As linhas velhas a trocar

- `REGRAS.md:663` (7.15), no fim: juntar " Com uma única que mexe nos dados (33.13), a obra pára antes: a PEÇA RUBRA."
- `REGRAS.md:837` (o MOLDE DE MESTRE), no fim: juntar " (A única do Moldador faz o mesmo sem a ferramenta, com o que os moldes dele guardam: 33.13.)"
- `REGRAS.md:1538` (12.7), no fim: juntar " As únicas da gravação: 33.13."
- `REGRAS.md:3843` (os comandos do `caca.py`): trocar por "`python3 caca.py ver | sair [ERMO] [alvo=ESPECIE] [blocos=N] [com=ID,ID] [devagar] | coletar BEM [ERMO] [blocos=N] [devagar]      (procura: N de 1 a 6; coleta: N de 1 a 4; as palavras e as ordens das únicas: 33.13)`".
- `REGRAS.md:3836` e `3874` (os comandos do `oficio.py` e do `encanto.py`): juntar "as palavras das únicas: 33.13".
- `REGRAS.md`, "Os comandos": juntar `python3 oficio.py fecha [OBRA]` (a peça rubra fecha como está).

(Os números das linhas são os do ramo de onde esta parte saiu; conferir por grep antes de trocar.)

## 3. As linhas para o `GUIA_MUNDO.md`

- **A PEÇA RUBRA (REGRAS 33.13):** quem tem a Última Martelada, o Avesso, a Brasa na Cinza ou o Ferro com Sede vê os quatro dados antes de a obra fechar. O Mestre mostra a mesa como saiu, com as ordens e os preços, e PERGUNTA: é parada, a escolha é do jogador. `oficio.py fecha` fecha como está. Os dados estão gravados: nada se rola outra vez.
- **As únicas do ofício** se dizem ao abrir (`oficio.py forjar ... rebite`), ao sair (`caca.py sair ... lua`, `viagem.py ir ... marcha`) ou no meio, por ordem (`caca.py toco ...`). A ficha diz a ordem exata. Antes da obra, `oficio.py pede ... palavra` mostra o que ela rende.
- A saída `devagar` (`caca.py`, `viagem.py`) pára a cada bloco: é com ela que as ordens do meio do caminho cabem.
- **A JURA GRAVADA:** o que o jogador jura fica escrito na peça. O Mestre vigia a cena, e quando ele quebra a jura diz `encanto.py quebra ITEM`; na dúvida, avisa antes.
- **A MARCA** (`caca.py marca SER "pergunta=..."`): a resposta é do que o save sabe do bicho; não sabendo, diz que o rastro não conta.

## 4. A linha para o `MUDANCAS.md`

- **As únicas do ofício** (a etapa do Dia 310, a onda 2). **Por quê:** o jogador: "cada classe também deve ter habilidades especiais, habilidades únicas". **O que entrou:** `unica_oficio.py` (as 98 habilidades da obra, da mesa de runas, da botica, do ermo, da estrada e da masmorra), a PEÇA RUBRA (a obra pára com os quatro dados à vista só para quem tem o que fazer deles), as ordens nos scripts do ofício, as passivas no ponto de conta, a conta rápida da gente do mundo, e a seção CU7 a CU9 das provas. **Mexidos:** `oficio.py`, `encanto.py`, `alquimia.py`, `caca.py`, `viagem.py`, `masmorra.py`, `estado.py`, `classe.py`, `magia.py`, `luta.py`, `ato.py`, `pessoas.py`, `pecas.py`, `rivais.py`, `mercado.py`, `corpo.py`. **Medido:** ninguém pula um degrau da escada da obra, e nenhuma vira mina.

## 5. Os dados: o que se trocou no caminho (a ideia e o nome ficaram)

| A única | O que se trocou, e por quê |
| --- | --- |
| o Primeiro Fole | da Firmada em diante, 1 efeito a mais numa peça da estação (o texto não dizia o que o fogo primeiro dava de seu) |
| a Obra Prometida | na Plena, +5 por parte (era 6: passava da chance do Mestre de build na Épica, 89% contra 85%) |
| a Carcaça Única | a carcaça vale o núcleo que a obra pediria, nunca mais (valendo sempre o dela, o Mestre do mundo ia de 27% a 98% na Épica) |
| o Ferro com Sede | o PV é cobrado uma vez por gole (estava saindo duas), e o limite da obra segura os goles |
| a Mãe do Vinagre | come uma dose ao nascer e uma por semana (era uma de cada leva: a leva rende 2, e a única tirava mais do que dava); até a poção Rara |
| a Gota Forte | pede 7, 6 e 6 doses (eram 6, 5 e 5: a prata nascia, 5 × 6 viravam 36) |
| a Volta ao Fogo | devolve parte do metal que a obra LEVOU, da categoria que entrou; a peça que ele não forjou, o metal da receita uma categoria abaixo (devolvia da categoria da PEÇA e pela receita cheia: 2 de metal Comum viravam 2 de Incomum quando a espada nascia acima, e com a tenaz que poupa ferro derreter e reforjar não gastava nada) |
| o Sumo do Dia, a Semente Guardada, Onde o Bicho Come, a Raiz que Grita, o Olho do Veio, o Palmo a Mais | os números do campo baixados até a CU9 passar: o canteiro leva de 9 a 10 dias e rende 3; o palmo dá uma Incomum em 3 de cada 10, e só quando tira Comum; o veio rende 1 a mais por bloco; uma categoria acima vai até a Incomum |
| a Troca no Toco | devolve o que vale o mesmo (trocava osso por metal, peça por peça); cinco Comuns por uma Incomum na Plena (eram três) |
| o Dízimo do Mato | o preço é a primeira unidade, e só ela |
| a Tinta de Raiz | gasta 2 ervas e volta para retocar uma vez (o que dizia poupar não existia na gravação) |
| o Verniz de Runa | grava sem mesa por uns dias, com um pouco mais de mão; tantas peças de cada vez |
| o Veneno com Dono | a dose tem o nome de um; o antídoto dela é um acima do comum |
| a Runa que Pega | cresce um grau, custa a essência e 1 de Mana por dia; um dia seco a mata |
| o Ferro do Inimigo | saiu "a Vontade dele rola para não baixar a mão" (nada rolava): a opinião dele sobe 2, 3 ou 4; quem anda com o ferreiro só se zanga se perceber (Percepção) |
| o Ferro Enterrado | saiu "quem o vê enterrar pode desenterrar" (não acontecia): o preço é a Mana e a noite dormida no chão do ermo |
| a Jura Gravada | a quebra é dita pelo Mestre (`encanto.py quebra ITEM`): o motor não lê a cena |
| a Runa Arrancada | paga a essência da categoria de baixo |
| a Presa Jurada | contra os outros, −2 de acerto; ganhou ordem e limite; +1 de acerto contra a presa já na Recebida (com só o dano, o Espreitador ficava em +2,1 pontos de duelo, abaixo da faixa da Rara; agora +3,9 e +5,6; antes desta parte, +4,1 e +3,5) |
| a Promessa de Estrada | saiu o "descalço" (não há pé calçado no motor); a meia-volta também a quebra; o dom cala 28 dias |
| o Meio Pedágio | só com salteador, que é quem cobra |
| a Marcha do Inverno | a conta do sono, da fome e do cansaço vem junta no fim, na virada; a estrada nunca encurta mais que a metade |
| a Vereda da Corça | uma por viagem, e só onde a estrada passa pelo mato |
| Sarou no Caminho | ganhou ordem (`cuida QUEM`): era passiva, e não dizia de quem |
| o Chão Calado | acaba na primeira luta; vale no ermo e na masmorra também |
| a Correia na Cintura | segura no fosso (o motor não tem rio nem penhasco) |
| Um Trecho na Frente | os seus abrem a luta atrás dele, em vez de uma rodada a mais |
| o Fio da Volta | saiu o que somava no golpe e no escuro dobrado (o motor não os tem na masmorra) |
| a Porta que Eu Abri | a porta marcada chama 1 vagante a mais, ao marcar e a cada passagem |
| o Manto para Três | ganhou ordem (`acampa N manto=QUEM`) |
| o Cristal Responde, o Coração Cru, a Jura Gravada, Onde o Bicho Come, a Semente Guardada | só a ordem ou o texto, para dizer o que o motor faz |
