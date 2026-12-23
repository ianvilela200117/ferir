# A regra da sombra (a etapa 310, a equipe): o texto para o livro

Escrito pela frente SOMBRA para quem junta. A regra mora no `sombra.py`, os números no `tabelas_sombra.py`, a prova no `provas_sombra.py` (SO1 a SO11). O capítulo novo é a parte (a); logo depois dela vai a lista das linhas dos outros capítulos que mudam, uma por uma, com o texto novo.

## (a) O texto do REGRAS

### A sombra: a masmorra do ladino, a mão na bolsa e o dia sem prata

O ladino tinha ofício e não tinha trabalho: na masmorra, chegar sem ser visto só servia para atacar primeiro; na vila, o furto estava escrito e desligado. Aqui estão as duas coisas, e o que faz quem acorda sem prata nenhuma.

#### 1. A boca da escada espera

`masmorra.py atacar passagem` leva o grupo à boca do corredor, e **o grupo fica lá**: quem vai junto começa segurando o lugar, quem comanda também, e ninguém sai da boca antes da ordem do jogador. Quem segura bate em quem chega.

- **Quem fica na frente apanha.** É o primeiro da ordem de marcha (quem atira vai atrás). Se outro do grupo aguenta bem mais (15% a mais de PV), a tela do encontro diz quem é, com a ordem exata (`masmorra.py ordem ID,ID,...`, sem gastar lance).
- `NOME: atacar` (o nome de quem comanda) sai da boca. `grupo: atacar` solta os outros. `grupo: segurar` prende os outros de novo e **não mexe em quem comanda**.
- Quem recua passa por trás, e quem segura atrás toma o lugar dele. Quem atira abre passagem a quem recebeu a ordem de recuar, e fica na frente no lugar dele: é o preço da saída. Se quem está atrás caiu ou está sem fôlego, a escada está tapada, e a tela diz por quem.
- Quem atira ou lança ainda dá um passo atrás de quem cola nele, por conta própria.
- Quem segura não usa, por conta própria, a habilidade que o tira do lugar: nem o Salto da Vara, nem Romper o Cerco, nem o Passo do Raio, nem o Passo Fantasma, nem outra que o mude de casa. Solto, usa. O jogador, com a ordem dele, usa a dele quando quiser.
- Quem segura e apanha de longe sem alcançar ninguém fica assim mesmo: a luta para uma vez e diz, e a escolha é do jogador.
- Na boca a luta começa sempre perto. Com `inicio=colado` escrito junto, a mesa avisa que a passagem manda.
- Só vale na luta aberta pela passagem: em toda outra luta nada mudou, golpe por golpe.

#### 2. A recusa não conta o segredo

O grupo que ouviu gente no escuro sabe que há gente, e não quantos, nem o que são, nem o que a sala guarda. Nenhuma recusa e nenhuma linha da tela conta mais do que isso. Quem está visto lê só as saídas que tem (atacar ou recuar).

#### 3. O gesto escondido

Com o grupo numa sala com gente, sem ser visto, dá para mexer na sala: `abrir guardado` (de gazua, grampo ou chave), `abrir SALA`, `procurar`, `desarmar`, `pegar`, e `contornar SALA`, que passa o grupo todo ao largo deles e entra na sala seguinte. Cada um é **um gesto**, e cada gesto é um teste de andar escondido de quem mexe (de contornar, o mais barulhento do grupo), em rolagem oculta, contra 20 + a Percepção do melhor vigia (+4 alerta, −6 dormindo), com o peso:

| O que pesa | Quanto |
| --- | --- |
| o gesto | −4 |
| cada gesto que a sala já sentiu | mais −4 (a sala esquece um por dia) |
| a categoria da sala acima do Comum | −4 por degrau |
| o chefe de pé ali | −10 |
| a peça que vale mais do que a sala (só ao pegá-la) | −4 por degrau acima dela |

**A chance vai à mesa antes**, na linha SEM SER VISTO, com a mesma conta do dado; a peça que vale mais do que a sala leva a chance dela à parte ("debaixo do olho deles"). Passou: ninguém se mexe, e o ato acontece (a fechadura e a armadilha têm depois o teste delas). **Falhou: eles acordam**, a sala fica alerta, o alarme da masmorra sobe 1, nada saiu do lugar, e o grupo escolhe entre a luta e o recuo.

- **Escondido, `pegar` leva o que a mão leva calada:** até 40 de prata e 2 de cada bem, ou uma peça. Quem quer tudo mexe mais vezes, e cada vez pesa.
- **A peça debaixo do olho deles é uma tentativa só.** Quem é visto com a mão na peça que vale mais do que a sala não a tira mais dali calado: eles não tiram o olho dela, e só com eles caídos. (A falha por pouco do Passo Manso não conta: ninguém viu.) Medido no mundo de verdade: sem isto, 40 mãos na peça Única de uma cripta Comum davam 40 saídas sem perder um ponto de PV, porque o morto lento não vai atrás, e quem voltasse todo dia a levava.
- **A força não se esconde:** arrombar é recusado. A armadilha que ninguém achou, se estala, acorda a sala.
- **No escuro, às cegas,** só se contorna, espera, recua ou ataca.
- **A sala contornada continua com gente.** Na volta (`voltar`, `sair`, `recuar`), entra-se nela outra vez, escondido: vê-se primeiro, ou não. Quem recua para ela com alguém no encalço enfrenta primeiro quem veio atrás (o dragão acordado vem sempre); os que moram ali aparecem depois.
- **A escada com gente:** `descer escondido` chega a ela sem se anunciar. Quem volta de dentro (`voltar`, `sair`), acha gente ali e não foi visto tem no `sair` um gesto do grupo todo, como o contornar: passa ao largo deles e vai embora. Quem foi visto luta, ou recua para dentro e tenta outra vez (`ir SALA escondido`). A tela diz para onde o `recuar` leva.
- **O dragão que dorme** segue com a regra dele, o punhado (capítulo 20).
- **O tempo passa também para quem vagueia:** a cada bloco que fecha, um bando pode chegar à sala onde o grupo mexe escondido. O ninho não recebe da própria espécie mais do que comporta: quem não cabe segue vagueando.

Medido, na cripta da vila de teste (SO4): o ladino só, de Agilidade 80 e mão de Iniciante, leva em três rondas menos prata do que o grupo em dez dias, e é visto várias vezes. No mundo de verdade, uma ronda dele rende de 0 a 60 de prata conforme a masmorra, e nas mais fundas ele costuma morrer: é um caminho de quem sabe parar.

#### 4. A mão na bolsa

`manha.py furtar` lista as bolsas de hoje, com a chance de levar e a de ser pego. Se a bolsa é de alguém da gente dele, a lista diz o laço. `manha.py furtar NOME` tenta: 1 bloco, de dia (das 8h às 20h), uma vez por pessoa por dia, só o personagem do jogador, só onde há povo, e só no mundo de verdade.

O teste: 2d20 + os dados e o bônus da Agilidade + a manha (a Astúcia soma por cima) contra **23 + a Percepção da vítima, que não rola**, com o que pesa:

| O que pesa contra a mão | Quanto |
| --- | --- |
| guarda, capitão ou mercador | +4 |
| bolsa gorda (200 de prata ou mais) | +4, e a mão sai com 1,5 vez a prata |
| quem já desconfia de você (opinião −2 ou pior) | +4 |
| **o alerta da vila** | +3 por furto, por 7 dias; +3 a mais no próprio dia; +2 a mais se levou 15 de prata ou mais |

**Passou:** 1d6 × (1 + metade do grau de manha) de prata, da bolsa da vítima, até o que ela tem. Ninguém viu, mas a vila dá pela falta, e o alerta sobe. **Falhou por pouco:** a mão volta vazia. **Falhou por 5 ou mais: é pego.** Tentar treina a manha (1 bloco).

#### 5. Pego: a multa ou o cepo

A guarda segura o personagem, e **nada mais anda antes da escolha**:

- **a multa** (`manha.py multa`): três vezes o que a mão levaria, para o caixa da vila, sem gastar tempo. Cada vila a aceita duas vezes; daí em diante, ali, só o cepo;
- **o cepo** (`manha.py cepo`): 3 dias na praça, a pão e água, com o mundo andando. A guarda dá uma refeição por dia, e na hora a quem chega com fome 6 ou mais (do celeiro da vila; se ele está vazio, da carga de quem está preso): ninguém morre de fome na praça. Se não há pão nenhum, a escolha avisa antes. É no cepo (ou no segundo flagrante) que nasce a alcunha **Mão-Leve**, e ela corre a estrada: onde chega, desconfiam de você antes de conhecê-lo.

A vítima lembra −2 (−3 se a classe do ladino tem essa fraqueza), a guarda −2, cada um da vila −1; a notícia corre; o flagrante também sobe o alerta. O Casaco Vazio responde antes da guarda. Na mesa, quem lembra da mesma coisa sai numa linha só. Correr, lutar com a guarda ou alguém falar por ele é cena do Mestre: `manha.py solta "por quê"` tira a tranca, com o porquê escrito. A prisão é daquela vila: fora dela a guarda só espera.

No SÓ O MESTRE vai a lista dos furtos sem dono daquela vila (quem deu pela falta, de quanto, em que dia): é cena pronta.

#### 6. Sem prata

Um bloco cada, um de cada por dia. Nenhuma prata nasce: a paga sai de uma bolsa que existe.

| Ato | O que é | Paga |
| --- | --- | --- |
| `manha.py recado` | o caminho honesto: leva, traz e avisa (não de madrugada). Quem mandou lembra (+1, uma vez) | 2 de prata, certos; conta na jornada do dia |
| `manha.py olheiro` | o caminho torto: vigia a rua para quem não quer ser visto. Percepção e manha contra 32. Falhar por 5 ou mais: a guarda lembra −1, e o alerta sobe 3 | 3 de prata; conta na jornada do dia |
| `manha.py achado` | a moeda caída da bolsa de alguém com nome. Percepção e manha contra 29 | 1 a 3 de prata; não conta na jornada |
| `manha.py devolve` | no mesmo dia, a moeda achada volta ao dono, que lembra (+1, uma vez) | |

Com menos de 5 de prata, a mesa mostra os que ainda valem hoje, com a chance de cada um.

#### 7. A palavra que o comando não conhece

Nos comandos da masmorra e da mão na bolsa, a palavra desconhecida **recusa com a frase**, em vez de sumir calada: `ir SALA escondda` andava às claras, e `sair blocos=9` saía. (`escondida` vale por `escondido`.) `masmorra.py luz` sem dizer qual só mostra a luz: antes, apagava. Diante de uma armadilha, o nome da sala no lugar do número dela recusa e explica.

#### 8. As metas (o banco: `provas_sombra.py`)

| Meta | O que pede |
| --- | --- |
| SO1 | a boca: ninguém sai antes da ordem, e `grupo: segurar` não mexe em quem comanda |
| SO2 | no escuro, nenhuma recusa nem tela conta quantos são ou o que a sala guarda |
| SO3 | a chance da mesa é a do dado, em cada gesto; o que falha acorda a sala e não tira nada do lugar |
| SO4 | o ladino só não rende mais do que o grupo, corre risco, e sempre há saída de lá |
| SO5 e SO6 | a prata sai da bolsa da vítima, o alerta sobe e some, e nada anda antes da multa ou do cepo |
| SO7 | com 0 de prata há sempre um caminho; de dia, o honesto e o torto |
| SO8 | a renda do furto, em 28 dias: ficando numa vila só, até a diária do ofício do mesmo grau (com 10% de folga); andando por quatro vilas, até 1,6 diária, com a estrada no meio |
| SO9 | quem não usa nada disto não sente nada |
| SO10 | todo comando que o texto diz existe |
| SO11 | o macaco: atos ao acaso, e nada quebra |

Medido (SO8, `provas_sombra.py 300`), em prata por dia, em 28 dias. Quem fica gasta a vila (o alerta não baixa); quem anda acha a vila seguinte calma, e por isso rende mais, com a estrada, a cama e a fama de Mão-Leve por conta dele:

| A mão | Agilidade | Uma vila só | Quatro vilas | A diária do ofício do mesmo grau |
| --- | --- | --- | --- | --- |
| Iniciante | 60 | 0,8 | 1,1 | 6 |
| Iniciante | 80 | 3,9 | 6,5 | 6 |
| Treinado | 70 | 4,0 | 6,9 | 12 |
| Treinado | 85 | 7,0 | 12,4 | 12 |
| Mestre | 75 | 7,2 | 11,6 | 20 |
| Mestre | 90 | 10,5 | 19,0 | 20 |
| Lendário | 95 | 16,2 | 27,7 | 20 |

### O que muda nos outros capítulos

1. **18, a abertura:** "(e o furto, que fica escrito para a etapa 3)" vira "e a mão na bolsa (o capítulo da sombra)".
2. **18.13 inteiro** vira: "### 18.13 O furto. Ligado na etapa 310: a regra está no capítulo da sombra. A base é a que estava escrita (contra 20 mais a Percepção da vítima e o degrau de 3 da régua nova; 1d6 vezes 1 mais metade do grau; o triplo ou 3 dias); o que faltava era o freio, e ele é o alerta da vila: sem ele o ladino de começo tirava uns 34 de prata por dia."
3. **18.14, o último parágrafo:** "o furto desligado" vira "a renda do furto na faixa dos ofícios".
4. **18.15, a tabela:** a linha do furto vira "`python3 manha.py furtar [NOME] [ver]` · `multa` · `cepo` · `recado` · `olheiro` · `achado` · `devolve`: a mão na bolsa e o dia sem prata (o capítulo da sombra)".
5. **18.16:** sai "O furto (etapa 3);".
6. **17.2, os comandos:** entra `python3 masmorra.py contornar SALA`, "com gente na sala, sem ser visto: o grupo passa ao largo deles (2 lances; no escuro, o dobro)"; `luz` passa a `luz [tocha|feitiço|nada]`, "sem dizer qual, só mostra"; `descer` aceita `escondido`, "1 lance a mais".
7. **17.3, a tabela dos lances:** entra "passar ao largo de quem mora na sala: 2; sem luz e sem quem veja no escuro, o dobro".
8. **17.6, item 1, o fim:** "Escolhe: atacar (...), esperar escondido (1 lance), **mexer na sala sem ser visto (o capítulo da sombra)** ou recuar sem ser visto."
9. **17.6, item 4:** acrescenta "O grupo segura a boca até a ordem do jogador (o capítulo da sombra)." E **17.10, o que vagueia,** acrescenta: "O ninho (a sala com `teto`) não recebe da própria espécie mais do que comporta: de quem vagueia ou vem pelo barulho, entram os que cabem, e o resto fica onde estava."
10. **19 (os textos dos povos), item 7:** "O furto não aparece nos textos: está desligado" sai: hoje existe.
11. **31.7, a alcunha ruim:** "o furto visto, quando houver furto: o motor ainda não o tem" vira "o cepo por furto, ou o segundo flagrante".
12. **32, a Astúcia:** "(os dois testes ainda não existem; quando entrarem, ela já soma)" vira "(o engano ainda não existe; quando entrar, ela já soma)".
13. **A lista geral dos comandos:** "furtar ALVO (recusa: o furto é da etapa 3)" vira "furtar [NOME] [ver] · multa · cepo · recado · olheiro · achado · devolve".

## (b) Para a cola do Mestre (o GUIA)

**A sombra:** na boca da escada todos seguram até a ordem do jogador. Escondido com gente na sala: `abrir`, `procurar`, `desarmar`, `pegar`, `contornar SALA`, a chance na mesa; falhou, acordam. Na vila: `manha.py furtar [NOME]`; pego, `multa` ou `cepo`, e nada anda antes (a cena mudou: `solta "por quê"`). Sem prata: `recado`, `olheiro`, `achado`. O furto sem dono está no SÓ O MESTRE: vire cena.

## (c) Para o MUDANCAS

- **A sombra (`sombra.py`):** o grupo espera na boca da escada até a ordem; escondido, dá para abrir, procurar, desarmar, pegar e contornar, cada gesto com a chance dita antes; a recusa não conta mais quantos há no escuro.
- **O furto ligado, com freio:** a bolsa é de alguém com nome, cada furto põe a vila em alerta por 7 dias, e quem é pego paga a multa ou vai três dias ao cepo; e quem está sem prata tem o recado, o olheiro e o achado.

## Para quem junta

- **`luta.py`, em `_troca`:** a regra de sempre passou a chamar-se `_troca_sempre` (a linha dela não mudou, e a frente NOVAS pode mudá-la), e o `_troca` só escolhe entre ela e a da boca. Conferido par a par com as onze frentes: nenhum arquivo meu briga com o de ninguém, e o meu banco passa em cada par (a boca, a recusa, o gesto, a luta igual e os textos).
- **`unica_luta.py` (`_robo`, `_anda_livre`) e `habilidade.py` (`_robo_arte`):** uma linha nova em cada ponto, e só na boca da escada: quem segura não escolhe a habilidade que o tira do lugar. Habilidade nova que mude de casa quem a usa entra sozinha se a tabela dela tiver `anda`, `recua` ou `atravessa` (a Arte: `recua` ou `passa`); sem nenhum deles, o nome vai em `tabelas_sombra.BOCA_TIRA_DITAS`. A SO1 passa todas as únicas do motor pela boca e acusa a que escapar.
- **A frente LEITURA:** com ela no motor, cada tela da luta ensaia as ordens e custa meio segundo. A tela da boca é escrita uma vez só, com a leitura dentro, e o meu banco anda com ela desligada (`MOTOR10_SEM_LEITURA`); a SO1 a liga para conferir a tela. O `fugir` dela vale na boca.
- **`tabelas_mundo.MODULOS`:** `MODULOS += ['sombra']` está em linha própria, logo depois das `OBRAS`, para não brigar com a dos outros.
- **Provas que mudaram de propósito:** `provas_manha.py` 18.13 (exigia o furto desligado; agora mede a renda), `provas_4b.py` (a frase da recusa do furto) e `provas_masmorra.py` (o robô solta o grupo na boca, como faz o jogador).
- **O Passo Manso (a frente CATÁLOGO):** `sombra.por_pouco` já o chama. Com o módulo dela no motor, a falha por pouco de quem o tem não acorda a sala, e nada foi feito; sem o módulo, nada muda. O bônus dele entra sozinho na chance, pela conta do `manha.testa`.
- **Entrada no save:** não precisa. As marcas (`marca.sombra_*`) toleram a falta.
