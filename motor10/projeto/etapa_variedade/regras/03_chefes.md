# 03. Os que têm nome (área 3)

Código: `chefes.py` (a luta de cada um, as partes, os conjuntos, os fins, a semana, os comandos), `tabelas_chefes.py` (os números). O segredo de cada um está em `tabelas_segredo.FERAS` e em `03_chefes_SO_O_MESTRE.md`. Prova: `provas_chefes.py`.
Só vale no mundo com o marco da etapa. O que o jogador não sabe sai "?" na tela, e fica "?" na boca do Mestre. Os comandos servem também por `feras.py`.

## 1. O jeito de matar
Soma-se na luta o dano que o corpo levou, por tipo. O jeito é o tipo com metade ou mais do total; sem metade, é `misto`. O jeito diz que parte se perde (estraga) e de qual saem duas (apura).

| Jeito | Estraga | Apura |
|---|---|---|
| corte | couro, sangue | osso |
| ponta | fole, tendão | sangue |
| impacto | osso, presa | couro |
| fogo | couro, olho, tendão | presa |
| gelo | sangue | olho |
| magia | olho, sangue | tendão |
| veneno | sangue, olho | fole |
| misto | o que o tipo do último golpe estraga | · |
| captura | nada | · |
| sono | nada | · |
| engano | todas menos uma | · |

- Uma ferida **grave** também estraga: cabeça, o olho; tronco, o fole; braços, a presa; pernas, o tendão. No que caiu preso ou morreu sem acordar, não.
- **Bicho comum** Incomum ou melhor: um a mais da matéria que o jeito apura (corte, osso; impacto, couro; veneno, peçonha de quem já a dá), até a Rara. Um por corpo, nunca dois. A matéria de nome da área 1, quando a condição dela se cumpre, vem em vez dele.

## 2. O corpo
O corpo do que tinha nome fica no chão por 3 blocos (6 no inverno, em masmorra, ou com 3 de sal). `tirar PARTE`: 1 bloco, uma parte.
- A chance é a da mão de couro ou de caça, a melhor (de forja, no corpo de barro ou de placa): mão 0, 35%, mão 1, 45%, mão 2, 55%, mão 3, 65%, mão 4, 75%, mão 5, 82%, mão 6, 90%, mão 7, 94%, mão 8, 98%. A parte apurada são duas, um dado cada.
- Quem ajuda (`com=ID`), com mão 2 ou mais, tira outra parte no mesmo bloco, com a chance dele.
- O que rasga vira 3 de matéria comum Rara da mesma base.
- No ermo, em cada bloco em que ainda sobra parte, 20% de chegar um bicho dali: `enfrentar carcaça`, ou `soltar carcaça` e perder o resto.
- Longe do corpo, a ida e a volta gastam blocos antes; o corpo não espera.
- **Preso** (caiu e não morreu, e o campo é seu): fica na sua mão até o fim do dia seguinte. `rematar` dá as três partes; `curar` e `aliar` baixam 6; `soltar`, vai embora. Passado o dia, foge e guarda rancor.

| Parte | O que é | Na bancada, faz |
|---|---|---|
| couro | a pele, a escama ou a casca | armadura |
| osso | o osso inteiro | arma (malho, maça, martelo), ferramenta, escudo |
| presa | a presa, a garra ou o bico | arma (adaga, espada, machado, lança, montante, alabarda), gazua |
| olho | o olho | amuleto, foco |
| tendão | o tendão ou a seda | arma (arco, besta), amuleto |
| fole | o fole, a bolsa ou a garganta | ferramenta, foco |
| sangue | um frasco de sangue | têmpera de uma peça de metal |

O sangue: `tempera K [sal]`. O frasco espera a próxima peça de metal da mão dele por 10 dias (30 com sal). A peça nasce com a essência do sangue e conta no conjunto.

## 3. O que cada um deixa
| Quem | Categoria | Partes | Inteiro, se morrer por |
|---|---|---|---|
| o Come-Ferro (`come-ferro`) | Raro | couro ferrado (couro), moela de ferro (fole), presa de arado (presa) | gelo, magia, veneno |
| a Mão-Leve (`mao-leve`) | Raro | manto de pena (couro), garra de ladra (presa), olho de ladra (olho) | ponta, gelo |
| o Coroa-Rasa (`coroa-rasa`) | Raro | pele do lobo-rei (couro), colmilho do lobo-rei (presa), tendão do lobo-rei (tendão) | gelo, magia, veneno |
| o Sineiro (`sineiro`) | Raro | pele do Sineiro (couro), osso do Sineiro (osso), sangue do Sineiro (sangue) | ponta |
| o Segura-Teto (`segura-teto`) | Épico | casca de barro cozido (couro), viga do peito (osso), olho de barro (olho) | ponta, gelo |
| o Trovão Manco (`trovao-manco`) | Épico | pluma de trovão (couro), bico de trovão (presa), osso oco (osso) | ponta, gelo, magia, veneno |
| o Bolor (`bolor`) | Épico | casca de bolor (couro), fole de esporo (fole), osso florido (osso) | gelo, magia, veneno |
| a Mãe-do-Brejo (`mae-do-brejo`) | Único | escama da Mãe (couro), costela da Mãe (osso), bolsa da Mãe (fole) | gelo, magia, veneno |
| Mestre Ontem (`mestre-ontem`) | Épico | olho de ontem (olho), falange de ontem (osso), sangue de ontem (sangue) | ponta |
| a Viúva dos Penhascos (`viuva`) | Épico | asa da Viúva (couro), esporão da Viúva (presa), garganta da Viúva (fole) | gelo, magia, veneno |
| o Fiel (`fiel`) | Épico | placa do Fiel (couro), osso do Fiel (osso), visor do Fiel (olho) | ponta, gelo |
| o Rescaldo (`rescaldo`) | Lendário | escama de rescaldo (couro), osso de rescaldo (osso), fole de rescaldo (fole) | gelo, magia, veneno |
| o Credor de Sangue (`credor`) | Épico | canino do Credor (presa), sangue do Credor (sangue), olho do Credor (olho) | ponta |
| a Fiandeira Cega (`fiandeira`) | Épico | casca cega (couro), seda cega (tendão), bolsa de fio (fole) | impacto, gelo, magia, veneno |

Preço da parte: 1,6 vez a matéria comum da base, na categoria dele. A parte **dada** (de quem foi curado, ou de aliado, uma por ano) não cobra o defeito da essência.

## 4. O conjunto
Conta a peça em uso feita da parte dele, ou temperada no sangue dele; e a ferramenta inteira, na carga ou na bancada de onde a pessoa está. Uma não faz nada; duas ligam o par; três, o trio, que inclui o par. O inimigo que veste também o tem. A resposta faz o conjunto calar enquanto dura.

| De quem | Duas | Três | Em troca | O que cala |
|---|---|---|---|---|
| o Come-Ferro | mastigar (1 de metal da carga; a primeira do turno não custa ação): a sua peça mais gasta recupera 5 de durabilidade, no meio da luta mesmo | peça que você quebra na luta lhe rende 1 de metal da categoria dela (até a Rara), uma vez por luta | come 1 de metal da carga por dia; sem ele, 1 de durabilidade da pior peça sua | inimigo sem metal |
| a Mão-Leve | ao abrir a luta, você vê a melhor peça deles e os efeitos dela | seu crítico, e todo golpe seu que abre ferida, arranca a peça de armadura da parte atingida: ela cai no chão, e vestir de novo custa 2 ações | ladrão escolhe você primeiro | quem não veste armadura; fivela dobrada (1 de couro, antes da luta) |
| o Coroa-Rasa | a cada rodada você diz o nome de um aliado: ele age logo depois de você | quem você feriu não recua nem foge enquanto um dos seus está colado nele | sozinho, −2 de coragem | afastar o companheiro |
| o Sineiro | seu terceiro golpe certo da luta atordoa (e cada terceiro) | e quem o ouve a até 3 casas testa coragem | nem você nem os seus surpreendem ninguém | calado, a conta para |
| o Segura-Teto | a sua guarda de um aliado não gasta reação, uma vez por rodada | sopro e feitiço de área: quem está na sua casa leva metade | você não recua por vontade | encharcado |
| o Trovão Manco | raio em você ou em quem está colado cai pela metade | e o seu próximo golpe o devolve: salta para o segundo | sob chuva, é o primeiro alvo de todo raio | terra; encharcado leva inteiro |
| o Bolor | você não pega febre | uma vez por semana, tira a doença de alguém: ela fica em você 3 dias, calada, e some | poção de cura rende metade | fogo: enquanto queima, o conjunto dorme |
| a Mãe-do-Brejo | a ferida leve mais nova fecha no fim da luta | uma vez por luta, a ferida grave só pesa 3 rodadas depois | o fogo em você dura uma rodada a mais | fogo |
| Mestre Ontem | uma vez por dia, refaz um teste falho fora da luta; vale o segundo, mesmo pior | uma vez por semana, desfaz o último bloco da bancada: a matéria volta, a hora não | a cada uso do trio, a última página do caderno volta a "?" | sorte acordada em quem está perto |
| a Viúva dos Penhascos | grito (1 ação, uma vez por luta): o inimigo que você nomeia vem até a sua casa no turno dele, por cima do que queria | depois de andar 2 casas, seu golpe empurra uma | em lugar fechado o conjunto dorme | calado, preso, ou sem ouvido (sem vida, quem está em silêncio) |
| o Fiel | a sua arma não se perde nem cai da mão | marque um alvo: até ele cair, os outros têm −4 contra você, e você −4 contra eles | não pode fugir enquanto o marcado está de pé | o marcado foge: acaba |
| o Rescaldo | a panela não pede lenha, em casa ou no ermo; e o frio do chão não cansa: no ermo, dormir no chão descansa como numa cama | a forja onde os três estão tem um fogo que não é comum (a saga da Mítica o aceita) | no inverno pede 1 de lenha por dia, ou dorme | encharcado |
| o Credor de Sangue | emprestado (sem ação, uma vez por luta): uma ação a mais agora, e uma a menos no seu turno seguinte; até lá, −4 de defesa | uma vez por luta, quem você feriu testa coragem: rende-se, ou sangra (não na luta em que o seu núcleo de hidra já brotou) | dívida vencida sua faz o conjunto dormir | bater nele no turno em que deve; quem não tem sangue não se rende à dívida |
| a Fiandeira Cega | você luta de ouvido: escuro, névoa e sombra não pesam contra quem fez barulho na rodada (golpeou, lançou, falou, andou de placa) | quem erra um golpe de perto em você fica preso 1 turno (teia), uma vez por inimigo e um por rodada | na luta, a sua ordem só chega a quem está a até 3 casas | ficar parado e quieto; atacar de longe; fogo na teia |

**A soma num corpo só** (matéria + par + trio + núcleo) não passa de 1,6 vez a melhor peça. Mede-se com `provas_chefes.py soma [N]` (e a de dois núcleos, com `provas_nucleos.py pares CAT N`), que sai com erro se passar: rodar de novo quando a área 1 der número à matéria (é condição para ligar a frente: `03_INTEGRADOR.md`). O que quatro deles dão só aparece na cena própria (peça no fim da vida, inimigo de placa, aliado guardado, mago de fogo ou de raio), e é ali que a prova os mede.

O trio de Mestre Ontem devolve só o que a obra perdida ainda deve: o que o recobro, a Têmpera Certa ou a ferramenta de hidra já devolveram não volta outra vez.

Na luta: `chamar mastigar`, `chamar emprestado`, `chamar grito em NOME`, `junto NOME`, `marcar NOME`, `vestir`. Fora dela: `febre PESSOA` e `ontem`. As páginas do par e do trio só se escrevem vestindo.

## 5. O que se sabe
A página de cada um abre quando ele acorda (o boato). O resto:
- **O que faz:** `seguir K`, 1 bloco lá, Percepção contra 27 (Raro), 31 (Épico), 37 (Único), 43 (Lendário). Falhou por 8 ou mais: ele o achou primeiro.
- **O que teme:** a resposta, quando acontece na luta, se escreve sozinha.
- **Por que está ali:** nunca por dado. Pede a página do que ele faz, e a pessoa que vive perto dele: `ouvir PESSOA K`. Quem odeia o jogador não conta.
- **O que deixa:** vendo o corpo. **O jeito de matar:** cada um, na primeira vez que se vê.
- A resposta que ainda não se sabe não aparece nas ordens da luta; a frase da regra que morde é a pista.

## 6. Os quatro fins
| Fim | Pede | Testa |
|---|---|---|
| matar | a luta (`enfrentar K`) | · |
| enganar | a página do medo | Astúcia |
| curar | a página do porquê, e a **coisa** pronta | o atributo que a coisa pede |
| aliar | estar curado, ou ter sido enganado e voltado, ou estar preso | Empatia |

- **Ir ter com ele** (enfrentar, seguir, enganar, curar): só do povoado ou posto ao lado do lugar dele, ou de dentro. De longe, a recusa diz para onde ir, por onde e o primeiro passo; se ele mora em masmorra, também o `masmorra.py descer` que o alcança.
- O número: 31 (Raro), 37 (Épico), 43 (Único), 49 (Lendário). Menos 3 por página além da exigida; menos 6 se está preso; mais 3 se guarda rancor.
- Enganar deixa uma parte dele com você em três deles, e **só da primeira vez**: enganado de novo, ele se vai igual, e não larga nada.
- Falhou: a coisa se gasta, e de novo só em 10 dias. Por 8 ou mais, ele ataca e age primeiro.
- **A coisa** (`coisa K`): obra de bancada que não vira item. Força, mais a mão da forja, contra o número menos 4. Falhou, metade da matéria se perde. Quem não forja encomenda a um ferreiro de mão 4 ou mais, por 3 vezes a matéria.
- **O trato** vence a cada 28 dias (`paga K`). Duas faltas: ele se vai, e o favor se desfaz. Trato de palavra, quem julga é o Mestre.
- **O que a morte faz** começa em 20 dias; quem vem no lugar, em 90. O que tem prazo dura 60 dias e volta ao número de antes; o que muda a terra fica.
- Quem vivia dele guarda rancor de quem o matou, e abre a porta a quem o curou. Quem perdeu com ele junta prata pela cabeça dele: aparece na página, e se paga na morte.

## 7. O mundo
- Acordam um a um: das feras vem no máximo uma novidade por semana, seja um que tem nome, seja uma espécie nova. O que tem nome espera a fila grande do mundo (7 dias entre duas novidades grandes, de qualquer assunto); a espécie nova corre na fila miúda (3 dias), e não toma a vez de ninguém. E nunca duas no mesmo lugar em 28 dias. A espécie nova tem 6 dias de boato antes de aparecer. O que mora numa masmorra acorda se alguém entra lá.
- A cada 30 dias um rival à altura tenta um dos acordados (nunca o que o jogador seguiu nos últimos 10 dias), pela chance do motor, até 45%. Vencendo, a região sente igual, e nasce na mão dele uma peça do conjunto.
