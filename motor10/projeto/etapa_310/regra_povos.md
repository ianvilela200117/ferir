# OS POVOS (a etapa do Dia 310): o texto da regra, para a junção

O jogador, Dia 310: "por que só pega humano e coloca forja? fica a mesma coisa. Cada coisa tem que ter uma vantagem muito grande e uma desvantagem muito grande". A resposta 4a: os povos.
O código está feito e provado (`tabelas_povos.py`, `povos.py`, `provas_povos.py`). Aqui está o texto do capítulo 19 que troca o velho, as linhas velhas a trocar noutros lugares, as linhas do guia e a entrada do diário.

---

## 1. O CAPÍTULO 19 DO REGRAS.md (as linhas 2212 a 2360)

Trocam-se as seções 19.1, 19.2, 19.5, 19.7, 19.11, 19.12, 19.13 e 19.14, mais as frases ditas das outras (a parte 2 deste texto). As seções 19.3 (os traços), 19.4 (o corpo), 19.6 (a vida), 19.8 (a gente do mundo), 19.10 (a vila de teste) e 19.15 seguem, com os consertos da parte 2.

### 19.1 Seis povos, cada um o melhor numa coisa e o pior noutra (a etapa do Dia 310)

O humano, o anão, o elfo, o meio-orc, o pequenino e o gnomo. **A lei:** cada povo é claramente O MELHOR dos seis numa coisa, e claramente O PIOR noutra, e nenhum é o melhor escolhido para tudo. A lei velha (a soma dos atributos igual à do humano, e nenhum povo acima do Grande Dom) saiu a pedido do jogador. Fica uma trava: **a arma uma categoria acima ainda decide**, contra qualquer povo; e, de peças iguais, nenhum duelo contra o humano (de espada, de adaga ou de arco) passa de 68% nem cai de 30%.
Quem não tem o povo escrito (a gente de antes, o save antigo) é humano comum: luta e trabalha como sempre, e não ganha a pressa do humano, que é de quem nasce escolhendo o povo. **O povo não se troca depois de nascer.** A gente viva de outros povos guarda os atributos que tem gravados; o que o povo soma fora dos atributos vale nela na hora. Ficam de fora: o meio-elfo, os povos das criaturas como personagem e todo povo de jogo ou livro.

| Povo | A vantagem | A desvantagem |
| --- | --- | --- |
| **humano** | **A SEGUNDA INCLINAÇÃO E A PRESSA.** Escolhe dois caminhos, e o segundo vale como caminho forte (19.5); a experiência e as marcas de habilidade rendem 25% a mais | **NENHUM DOM DE SANGUE.** Nenhum atributo acima, nenhum traço, cego no escuro, a vida curta |
| **anão** | **A FORJA E A MINA.** +4 em cada uma das três partes de trabalho da obra de metal (a Matéria, o Processo e a Técnica); +12 ao tirar metal; +2 em achar a armadilha e a passagem na pedra; vê no escuro; resiste a veneno | **LENTO.** A menor Agilidade de todos (age tarde, apanha mais); −4 ao fugir; −4 ao colher erva; −3 na Conjuração do verde |
| **elfo** | **O TIRO E O OLHO.** A maior Agilidade e a maior Percepção; no arco e na besta, +3 no acerto e +20% no dano; +4 no rastro; +2 em achar a armadilha e a passagem escondida; vê no escuro; a vida mais longa | **FRÁGIL.** O menor Vigor de todos (o PV), e pouca Força: a arma e a armadura pesadas lhe pesam |
| **meio-orc** | **A FORÇA E A FÚRIA.** A maior Força; ferido abaixo de metade do PV, +2 no acerto e +20% no dano, de perto; +2 em arrombar; vê no escuro | **A GENTE DESCONFIA.** O menor Carisma; −4 em todo pedido a gente de outro povo; a opinião de quem o conhece vale 2 a menos no pedido e no ensino (entre os seus, não); a loja cobra 10% a mais; −3 na soma do encanto |
| **pequenino** | **SEM MEDO E SEM SER VISTO.** A maior Sorte; +8 em andar escondido; +8 ao fugir (do bicho e na estrada); coragem +4 | **MIÚDO.** A menor Força; a arma pesada lhe pede 10 de Força a mais; a armadura de gente grande não lhe serve até um ferreiro a ajustar |
| **gnomo** | **O ENCANTO E O MECANISMO.** A maior Afinidade; +3 na soma do encanto; +4 de Mana; +10 em abrir fechadura e em desarmar armadilha; vê no escuro | **FRACO DE BRAÇO.** Pouco PV e pouca Força; −6 ao tirar metal e madeira; a armadura de gente grande não lhe serve até um ferreiro a ajustar |

- **A desconfiança** (o meio-orc) são duas contas, e a oferta e o pedido dizem as duas: **−4 em todo pedido** a gente de outro povo, conheça-o ela ou não; e **−2 na opinião de quem o CONHECE** (quem tem um laço com ele, ou guarda alguma memória dele), no pedido e no ensino.
  Quem não o conhece não tem opinião para descontar: o estranho cobra só os 4, e o mestre que nunca o viu ensina-o como ensinaria um humano. Entre gente do mesmo povo nenhuma das duas pesa: um meio-orc ouve outro sem ela. (`povos.mod(p, 'fala', com=)`, `povos.opiniao`, `povos.conhece`.)
- **O teto da Lendária** (7.3: nenhuma obra Lendária passa de 90% de chance nos quatro dados, seja de quem for) vale para o anão como para todos, e é nele que morde: no topo do topo (tudo no máximo, as ferramentas Lendárias) ele soma +301 a +304, e só +296 contam.
  Tira a Lendária em 89% onde o melhor humano tira 81% (sem o teto, 95 a 97%: os dados já não decidiam). A mesa da forja diz o corte quando ele morde. Abaixo do topo o anão não perde nada: os +4 por parte valem inteiros.
- **A fúria** é do braço: vale no golpe de perto, e não no tiro nem no feitiço. A luta a diz uma vez, quando começa.
- **A arma pesada** é a da tabela das armas: o machado, o martelo, o montante, a alabarda e o malho.

### 19.2 Os números de cada povo

| Povo | Força | Agilidade | Vigor | Vontade | Percepção | Afinidade | Os seis novos | Traços | Coragem | Corpo |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| **humano** | 0 | 0 | 0 | 0 | 0 | 0 | | | 0 | gente |
| **anão** | +5 | −15 | +10 | +10 | 0 | 0 | Carisma −5 | vê no escuro, resiste a veneno | 0 | gente |
| **elfo** | −15 | +15 | −15 | 0 | +15 | +5 | | vê no escuro | 0 | gente |
| **meio-orc** | +20 | 0 | +5 | 0 | 0 | −10 | Inteligência −10, Carisma −15 | vê no escuro | 0 | gente |
| **pequenino** | −20 | +10 | +3 | +5 | +3 | 0 | Sorte +15 | | +4 | miúdo |
| **gnomo** | −15 | +5 | −8 | 0 | 0 | +20 | Inteligência +10 | vê no escuro | 0 | miúdo |

A soma das linhas não é mais zero. Quem nasce tem os atributos do berço (ou do começo, ou do molde) mais os do povo, e são esses que ficam gravados: o povo não soma de novo em conta nenhuma. Os seis novos ganham os do povo quando se rolam, ao nascer. Ninguém fica abaixo de 5 num atributo por causa do povo. O que o povo soma fora dos atributos (a tabela de 19.1) entra por um ponto só no código, `povos.mod(p, gancho, ...)`, e a oferta, o `ver` e a mesa são escritos dos mesmos números.

### 19.5 Os caminhos fortes, o contra e a segunda inclinação

Cada povo de fora do humano tem **dois caminhos fortes** e um contra. **No caminho forte o dado do talento rola três vezes e vale o melhor, e ali ninguém nasce Lerdo nem Negado.** No contra, rola duas vezes e vale o pior. A inclinação que cai num caminho forte soma mais um dado (melhor de quatro); no contra, as duas se anulam. **A segunda inclinação do personagem humano vale como um caminho forte**, no caminho que ele quiser: é a vantagem dele. Os outros caminhos rolam como sempre, com a mesma chave do dado do mundo.

| Povo | Caminhos fortes | Contra |
| --- | --- | --- |
| humano | o da segunda inclinação, à escolha | |
| anão | a forja, a coleta | o verde |
| elfo | o arco e a besta, o verde | as armas de peso |
| meio-orc | as armas de peso, as armas de haste | o encanto |
| pequenino | a manha, o comércio | as armas de haste |
| gnomo | o encanto, o arcano | as armas de peso |

| | Negado | Lerdo | Comum | Jeitoso | Prodígio | Jeitoso ou melhor |
| --- | --- | --- | --- | --- | --- | --- |
| uma vez | 2% | 10% | 76% | 10% | 2% | 12% |
| a inclinação (melhor de dois) | 0,04% | 1,4% | 76,0% | 18,6% | 3,96% | 22,6% |
| **o caminho forte** (melhor de três) | 0% | 0% | 68,1% | 26,0% | 5,9% | **31,9%** |
| o caminho forte e a inclinação (melhor de quatro) | 0% | 0% | 60,0% | 32,3% | 7,8% | 40,0% |
| o contra (pior de dois) | 3,96% | 18,6% | 76,0% | 1,4% | 0,04% | 1,4% |

### 19.7 O povo no ofício do ladino

(capítulo 18). O povo soma no teste da manha, e nunca mais que 10 num teste (era 2: a lei velha). O humano não soma nada.

| Povo | Soma |
| --- | --- |
| anão | +2 em achar a armadilha e a passagem na pedra (a cripta, a mina, a ruína; na toca e no covil, não) |
| elfo | +2 em achar a armadilha e a passagem escondida |
| meio-orc | +2 em arrombar |
| pequenino | +8 em andar escondido |
| gnomo | +10 em abrir fechadura e em desarmar armadilha |

### 19.11 A mesa

**Na criação**, a oferta (`cria.py ofertas`, e a MESA de quem ainda não nasceu) dá de cada povo a frase, a vantagem (+), a desvantagem (−), os números dos doze atributos, os caminhos fortes, o contra e até quando vive. No **Você**, o personagem com o povo e a idade escritos ganha uma linha com os dois lados, curtos ("Do povo dos humanos, 23 anos. A segunda inclinação e a pressa: a experiência rende 25% a mais; as marcas de habilidade rendem 25% a mais."); o humano de antes, sem o campo, não ganha linha nenhuma. O pedido diz "−4 do povo (meio-orc: a gente desconfia)" na conta e, quando quem ouve o conhece, mais uma linha: "−2 do povo (meio-orc: a opinião de quem o conhece vale menos)"; a loja, "10% porque a loja desconfia de você"; a gravação, "o povo +3". Em **Quem está aqui**, como antes: a gente de outro povo diz o povo no começo do que ela é, e uma linha à parte diz todos os de outro povo que estão ali. O povo não tem segredo: nada vai ao SÓ O MESTRE.

### 19.12 Os comandos
```
python3 povos.py lista              a oferta dos seis: a vantagem, a desvantagem, os números, os caminhos fortes
python3 povos.py ver POVO           um povo inteiro: a oferta, e o que cada traço, o corpo e a vida querem dizer
```

### 19.13 As metas

(o banco: `python3 provas_povos.py [N]`, com 4 × N lutas por linha, de semente fixa). CO1 a CO4 e PO6 a PO8 seguem como eram. PO1 a PO5 foram reescritas com a lei nova; PO9 a PO13 são novas.

| Meta | O que se mede | Faixa | Deu |
| --- | --- | --- | --- |
| PO1a | cada povo contra o humano de peças iguais: espada, adaga e arco, de dia e no escuro, níveis 5, 20 e 50 | de 30 a 68% (era de 40 a 60%) | anão de 45,9 a 60,8% · elfo de 33,4 a 63,2% · meio-orc de 52,2 a 66,6% · pequenino de 32,4 a 58,2% · gnomo de 32,2 a 49,2% (1.200 por linha) |
| PO1b | o caminho forte de arma: o elfo no arco; o meio-orc na maça, no martelo e no malho | de 55 a 68% | elfo de 57,8 a 60,4% · meio-orc de 58,7 a 63,2% |
| PO1c | a arma pesada (o malho) na mão do elfo, do pequenino e do gnomo | até 35%, e 5 pontos ou mais abaixo da espada | de 16,5 a 30,8% |
| PO2 | cada povo contra o humano com a mesma arma uma categoria acima | até 30% (era até 15%) | o pior caso, o elfo no arco: 25,4%; os outros, até 16,0% |
| PO3 | o anão contra a aranha-de-toca | 3 pontos ou mais acima do humano, até 95% (era até o Grande Dom mais 2) | 87,7% contra 79,0% |
| PO4 | os atributos: os do começo mais os do povo; o lutador igual à pessoa gerada | sempre (era a soma zero) | 222 nascimentos, todos certos |
| PO5 | os caminhos fortes, 20.000 nascimentos por povo | Jeitoso ou melhor de 29 a 35%, nunca Lerdo; o contra, Lerdo ou pior de 20 a 25%; o resto como sempre | de 31,5 a 32,3%; nenhum Lerdo; o contra de 21,9 a 23,0% |
| PO9 | cada povo é o melhor na coisa dele, com o peso velho e o novo do atributo | 10 pontos de chance, ou 10% do número, sobre o segundo | a obra de metal do anão 84 contra 63% · a flecha do elfo 1,55 vez a do humano · o rastro 70 contra 48% (peso novo: 88 contra 51%) · o golpe do meio-orc 1,27 vez · a fuga e o passo escondido do pequenino 84 contra 53% (94 contra 77%) · o encanto do gnomo 70 contra 48%, a Mana 16 contra 11, a fechadura 86 contra 53% (90 contra 77%) · a experiência do humano 1,25 vez, as marcas 1,25 vez |
| PO10 | cada povo é o pior na desvantagem dele, nos dois pesos | 10 pontos, ou 10%, sob o penúltimo (na loja, o que paga mais caro) | a fuga do anão 26 contra 48% (15 contra 51%) · a erva 32 contra 48% · o PV do elfo 71 contra 85 · o pedido do meio-orc a quem não o conhece 32 contra 48% (34 contra 51%; a quem o conhece, mais 2 a menos na soma) · o malho do pequenino 0,41 vez, contra 0,63 · o metal e a madeira do gnomo 20 contra 40% (12 contra 23%) |
| PO11 | os ganchos ligados nos comandos de verdade | a diferença é a da página, em 24 pontos (o pedido ao estranho, a quem o conhece e a um dos seus; o ensino de quem o conhece e de quem não) | todos |
| PO12 | a oferta do nascimento | os dois lados, os números, os caminhos fortes, e nada do que ele soma por dizer | sim |
| PO13 | o save do mundo novo, numa cópia | `valida` limpo; ninguém fora da faixa; alguém de cada povo nasce nele | 182 vivos, 27 de outros povos, nenhum fora |

### 19.14 O que mudou do contrato, e por quê

Os números do contrato da etapa (`projeto/etapa_310/DESENHO.md`, seção 4) eram o ponto de partida. Medidos, estes mudaram:
1. **A obra de metal do anão: +4 por parte, e não +2.** A Agilidade −15 lhe tira 3 da Técnica, e a Sorte do pequenino dá 6 no Acaso: com +2 por parte, o anão passava o pequenino por pouco. Com +4, tem 84% onde o segundo tem 63%.
2. **O tiro do elfo: +3 no acerto e +20% no dano, e não +1.** Com +1, o arqueiro elfo, de PV curto, perdia do humano no arco.
3. **A fúria do meio-orc: +2 no acerto e +20% no dano, só de perto, e não +1 e +10%.** Com a metade, a arma de peso ficava em 52 a 57%.
4. **O elfo com Vigor −15, e não −12:** com −12 ele e o gnomo quase empatavam no menor PV.
5. **A fuga e o andar escondido do pequenino: +8, e não +4; a gazua e o desarmar do gnomo: +10, e não +4; a coleta de metal do anão: +12, e não +4; a do gnomo: −6, e não −3.** Com o peso novo do atributo, 15 pontos de Agilidade ou 20 de Força valem de 8 a 11 num teste: com +4, o elfo, que não tem dom de ladino, fugia e se escondia quase tão bem quanto o pequenino.
6. **O gnomo ganhou Agilidade +5** (a mão fina) e **o pequenino, Vigor +3** (de espada, no nível 5, ele estava rente aos 30%).
7. **O furto não aparece nos textos:** o furto na vila está desligado no motor, e o texto não promete o que o código não faz.
8. **A arma pesada fica fora da faixa dos 30 a 68%** na mão do elfo, do pequenino e do gnomo (de 17 a 31% contra o humano): é a desvantagem deles, medida na PO1c. O caminho forte do elfo mede-se no arco; a besta pede Força, e com ela ele fica perto do humano.

---

## 2. AS LINHAS VELHAS A TROCAR

**REGRAS.md**
- **1298** (10.5, a inclinação): depois de "em vez de 12)", pôr: "O personagem humano escolhe ainda uma **segunda inclinação**, que vale como um caminho forte (19.5): o d100 rola três vezes, e ali ele não nasce Lerdo nem Negado."
- **2134** (capítulo 18): trocar o parágrafo por: "Cada povo pode somar num teste do ladino (o passo leve, o olho bom, o faro da pedra, a mão miúda), até +10 num teste (a etapa do Dia 310: era +2, e o jogador pediu que o povo pese). Os números de cada povo estão no capítulo dos povos (19.7); o humano não soma nada."
- **2212** (o título): "## 19. Os povos do personagem (etapa 4b e a etapa do Dia 310)". **2214 a 2238** (19.1 e 19.2): o texto novo da parte 1.
- **2247** (19.3, "O nome do povo não vai à luta: o lutador leva só os traços e a coragem."): trocar por "O lutador leva os traços, a coragem e o nome do povo (`povo_p`; o humano não o leva), de onde a luta tira o que o povo soma nela: o tiro do elfo, a fúria do meio-orc, a arma pesada do pequenino, a Conjuração do verde do anão e a Mana do gnomo."
- **2253 a 2272** (19.5) e **2287 a 2297** (19.7): o texto novo.
- **2305** (19.9): "a tendência e, se o corpo é miúdo" vira "os caminhos fortes e, se o corpo é miúdo"; e "**A segunda inclinação é só do personagem humano** (capítulo 10)" vira "**A segunda inclinação é só do personagem humano**, e vale como um caminho forte (19.5)".
- **2317** (19.10): "com a tendência do povo" vira "com os caminhos fortes e o contra do povo".
- **2319 a 2355** (19.11 a 19.14): o texto novo.
- **2359** (19.15): tirar "a opinião e o preconceito entre povos (a memória da gente é da etapa 3);" e pôr "o preconceito entre os outros povos (só o meio-orc paga a desconfiança);".
- Se o capítulo da forja for reescrito nesta etapa: na obra de metal, o anão soma 4 em cada parte de trabalho (`povos.mod(p, 'obra', oficio=, metal=)`); e o teto da Lendária (a 7.3 nova, `regra_forja.md`) vale para ele: no topo, 89% onde o melhor humano tira 81%.
- **2643** (capítulo 27): "`cria.py ofertas` mostra os 6 povos" vira "`cria.py ofertas` mostra os 6 povos (cada um com a vantagem, a desvantagem, os números dos doze e os caminhos fortes)".
- **3174** (32.2, o nascer): depois do "+10 nos dois do papel", pôr "mais os do povo (19.2: o Carisma do meio-orc, a Sorte do pequenino)".
- No capítulo do encanto (12): a soma da gravação ganha "e o povo (o gnomo +3; o meio-orc −3)". No capítulo da fala (30): "e o povo (o meio-orc −4, e −2 na opinião de quem o conhece; entre os seus, nada)". No do mercado (8): "o meio-orc paga 10% a mais em toda compra". No da caça (9) e no da estrada (21): "o rastro (o elfo +4), a coleta (o anão +12 no metal e −4 na erva; o gnomo −6 no metal e na madeira) e a fuga (o pequenino +8; o anão −4) somam o povo". No do nível (31): "o personagem humano (com o povo escrito) ganha 25% a mais, dentro dos mesmos tetos do dia". No das habilidades (29): "e as marcas que o grau lhe pede são as de sempre ÷ 1,25 (10 viram 8)"; e, no ensino, "a opinião do mestre que conhece o meio-orc vale 2 a menos (o que nunca o viu não tem opinião a descontar)".

**GUIA_VILA.md 24 a 27** (o povo na vila de teste): "O povo mexe nos atributos com a soma igual, dá de nenhum a dois traços (...), uma coragem, a tendência nos talentos (um caminho a favor, um contra), a idade (...) e um +2 num teste do ladino" vira "Cada povo é o melhor numa coisa e o pior noutra (a etapa do Dia 310): mexe nos atributos, dá de nenhum a dois traços (vê no escuro, resiste a veneno), uma coragem, dois caminhos fortes nos talentos e um contra, a idade (a de adulto do povo mais um d10) e o que soma fora dos atributos (a obra, o tiro, a fúria, o encanto, a fuga)". E "`humano` (a medida de todos)" vira "`humano` (aprende depressa, e escolhe dois caminhos)".

**LEIA.md 58** (a criação): "a MESA da criação: os povos, ..." vira "a MESA da criação: os povos (cada um com a vantagem, a desvantagem, os números e os caminhos fortes), ...".

## 3. A LINHA DO GUIA_MUNDO.md (depois da linha 14)

- OS POVOS (Dia 310): cada povo é o melhor numa coisa e o pior noutra (`python3 povos.py lista`; a regra: REGRAS 19). Na escolha, o Mestre lê a oferta inteira de cada um ao jogador, os dois lados. Na cena, o povo aparece: a loja e o estranho desconfiam do meio-orc (a conta já o diz: −4 em todo pedido, e mais 2 a menos na opinião de quem o conhece), o anão fica para trás na fuga, o pequenino passa sem que o vejam. O motor soma sozinho; o Mestre não soma nada à mão.

## 4. A ENTRADA DO MUDANCAS.md

### Os povos com vantagem grande e desvantagem grande (Dia 310; a resposta 4a)
- **Por quê:** o jogador: "por que só pega humano e coloca forja? fica a mesma coisa. Cada coisa tem que ter uma vantagem muito grande e uma desvantagem muito grande". O povo mexia de 5 a 10 num atributo com a soma zero, e a escolha não se sentia.
- **O que mudou:** a soma zero e o teto do Grande Dom saíram. Cada povo tem atributos maiores, dois caminhos fortes de talento (melhor de três, nunca Lerdo) e o que soma fora dos atributos, num ponto só (`povos.mod`): a obra de metal e a coleta do anão, o tiro e o rastro do elfo, a fúria do meio-orc e a desconfiança da gente, a fuga e o passo escondido do pequenino, o encanto, a Mana e a gazua do gnomo, a pressa do humano (experiência e marcas, 25% a mais), cuja segunda inclinação vale agora como caminho forte. A oferta do nascimento conta os dois lados de cada um.
- **A revisão da etapa:** a oferta e a conta do meio-orc dizem o mesmo: −4 em todo pedido a gente de outro povo, e −2 só na opinião de quem o CONHECE (um laço, ou uma memória dele). O pedido cobrava os 6 de todo ouvinte, e o ensino descontava a opinião de quem nem o conhecia
  (`povos.opiniao`, `povos.conhece`; `fala.conta` e `habilidade.ensino_conta` leem dali); a PO11 passa a 24 pontos. E o teto da Lendária (a forja) vale para o anão: no topo, 89%.
- **O save:** ninguém vivo muda de atributo; o que o povo soma vale na hora para a gente de outros povos. O humano de antes, sem o povo escrito, segue igual.
- **As provas:** `provas_povos.py` com PO1 a PO5 reescritas (a lei delas era a que o jogador mandou mudar) e PO9 a PO13 novas; `provas_4b.py` (B1, B6, B9), `provas_fantasia.py` (FA2) e `provas_regiao.py` (RG13) acertadas à lei nova. Com N=300: `provas_povos.py` 22 de 22; `provas_4b.py` 10 de 10; `provas_fantasia.py` 6 de 6; `provas_regiao.py` 15 de 15; `provas_talento.py` 22 de 22. A luta de quem não tem povo segue idêntica: 2.000 lutas ao acaso, golpe por golpe, contra o motor de antes desta mudança.
