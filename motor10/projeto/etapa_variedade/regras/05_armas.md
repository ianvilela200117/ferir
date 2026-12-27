# Armas: os jeitos, os tipos finos e as ordens (a etapa da variedade, área 5)

As essências na arma estão em `05_armas_essencias.md`; o que o inimigo faz ao reconhecer a arma, a arma com nome e a ferida lida, em `05_armas_olho.md`. Vale em mundo que recebeu a etapa e em luta nova (`var`).

## Regras gerais
- O jeito é de quem tem mão 2 ou mais naquela família. Com menos, a tela mostra o sinal e "a mão ainda não sabe: ?".
- Três espécies: age sozinho; `modo` (ordem que não gasta ação e fica); `ação`.
- Peça quebrada ou arma fora da mão: não há jeito.
- Um ferro só cravado em cada corpo. Nunca dois estados num golpe. A proteção que o jeito reduz nunca passa abaixo de um quarto.
- O que a arma tira do próprio dono nunca o deixa abaixo de 1 PV, e se diz com o número.

## As ordens de todos
- `sacar` (1 ação): a reserva vem à mão, a outra vai à cinta.
- `livrar` (1 ação): tira UMA coisa que a arma do outro deixou em você (dentes, bico, azagaia, adaga dentro da guarda, gola).
- `laçar a arma` (1 ação): amarra no pulso: ninguém a toma nem derruba, e você não larga nem saca outra.
- `largar o escudo` (sem ação): sem ele, a barba e a azagaia não têm o que segurar.
- `apanhar o escudo` (1 ação): o escudo volta ao braço.

## Os 12 jeitos
### a Mão que Toma (punho)
- Sinal: ele olha o cinto do outro, e não o rosto.
- Ordem: `tomar a arma de NOME | tomar o frasco de NOME`.
- Faz: 1 ação e 1 de fôlego, em inimigo colado que esteja no chão, tonto, preso, sem fôlego, ou que errou na sua guarda (`novas.esta`): um golpe de mão nua com o acerto de sempre e SEM dano. Acertou, a coisa sai dele. A arma cai 2 casas atrás de quem a tomou, e o dono vai lá buscá-la; o frasco ou a dose passa para a mão de quem tomou. Uma vez por inimigo por luta. De mãos nuas, ou com arma de uma mão e sem escudo (aí -4).
- Ruim: braço sem escudo o tempo todo, para um momento só; quem erra a mão leva um golpe livre, se o outro tem reação.
- O que a cala: laçar a arma. Bicho não tem o que tomar.
### Dentro da Guarda (adaga)
- Sinal: ele não para na distância certa: continua.
- Faz: o golpe de adaga que fere alguém colado deixa o dono DENTRO da guarda dele. Enquanto dura, aquele inimigo o golpeia com -4 se a arma é pesada, de haste ou de duas mãos, e com -3 se é média (bicho grande: -3); com ele ali, o malho não sobe.
- Ruim: quem está dentro de um está de costas para o resto: todo OUTRO inimigo colado o golpeia com +3. Em duelo aberto contra gente treinada, a adaga perde.
- O que a cala: `livrar`: a adaga fica 3 turnos do dono sem entrar. Acaba também se alguém muda de casa, cai, ou o dono fere outro.
### As Três Bocas (espada)
- Sinal: a outra mão desce e segura a própria lâmina.
- Ordem: `empunhar corte | ponta | pomo (uma troca por turno)`.
- Faz: escolhe com que parte da espada bate. CORTE, o de sempre. PONTA, com a mão na lâmina: conta como golpe de ponta (acha o elo da malha). POMO, virada ao contrário: conta como impacto (amassa a placa), com 7/10 do dano.
- Ruim: na ponta e no pomo, -2 na Defesa e o escudo não apara até o próximo turno dele; o pomo gasta 1 de durabilidade por golpe que acerta. Contra couro, trocar só perde.
- O que a cala: bater enquanto a mão está na lâmina; vestir couro; armadura misturada; quem conhece fecha os braços sobre a junta (1 de fôlego) e a ponta e o pomo não acham mais que o corte.
### Bate Cansada (maça)
- Sinal: o braço cai, e bate mesmo assim.
- Ordem: `teimar | respirar`.
- Faz: sem fôlego e com o braço ferido, o acerto da maça não cai. Teimando, o golpe sai mesmo sem fôlego, a Defesa não cai por isso, o turno não encolhe para uma ação só e o peso da cabeça cai inteiro (fere +30%): cada ponto que falta custa 1% do PV máximo, em vez de parar para respirar.
- Ruim: cada golpe desses sai do seu sangue, e quem não respira não se resguarda (perde o +2 na Defesa de quem toma fôlego); três golpes assim, e acaba a luta com +1 de cansaço.
- O que a cala: não disputar o fim; quem conhece sai do ritmo do braço cansado (1 de fôlego): o golpe sem fôlego volta a errar como o de qualquer um.
### a Barba do Machado (machado)
- Sinal: o golpe parou no escudo, e o machado não voltou.
- Faz: golpe de machado APARADO não se perde: a barba prende na borda do escudo ou na arma, e puxa. Até o fim da rodada, a guarda dele cai contra todos (sai da Defesa o que ela dava, até 8; até 4 se a lâmina traz o tempo, ou o vento da Épica para cima, que já dão a vez a mais). O machado abre; quem vem depois entra.
- Ruim: o machado ficou preso ali: até o fim do turno, o dono golpeia qualquer outro com -4. Contra quem não apara, não faz nada.
- O que a cala: largar o escudo; ou lutar sem aparar; quem conhece gira o braço (1 de fôlego) e a guarda fica.
### Malhar a Peça (martelo)
- Sinal: ele olha para a fivela, não para o homem.
- Ordem: `malhar o escudo | a arma | o elmo | o peito | os braços | as pernas [em NOME] · malhar nada`.
- Faz: o golpe é na peça: o homem leva nove décimos do dano, e a peça escolhida perde 15% da durabilidade máxima (nunca abaixo de 1). PRIMEIRA vez: a armadura racha ali (`reacoes.racha`, até o fim da rodada seguinte); o escudo conta metade pelo mesmo prazo; a arma golpeia com -2 até o fim da luta. SEGUNDA vez na mesma peça: a racha fica até o fim da luta; o escudo não conta mais; a arma cai da mão. Da terceira em diante, só gasta. Casca de bicho: só a primeira, uma vez por luta. PEÇA FEITA PELA MÃO DE QUEM MALHA (`feito_por`): a primeira já vale pela segunda.
- Ruim: o que ele abre, ele não leva inteiro; e são dois golpes sem matar ninguém.
- O que a cala: couro não racha: cede e volta. Derrubá-lo antes da segunda; pôr outro corpo na frente do malhado.
### Por Cima do Ombro (lança)
- Sinal: ele procura um ombro amigo antes de procurar o inimigo.
- Faz: com um ALIADO de pé entre a lança e o alvo, ele não atrapalha (devolve o -2), e quem a lança fere assim não contorna nem passa pelo da frente até o fim da rodada seguinte. Se o da frente cai com o culpado ao alcance, a lança bate nele na hora, sem gastar a reação (uma vez por rodada).
- Ruim: caiu o da frente, o lanceiro fica aberto (-4 na Defesa) até o próximo turno dele. Sozinha, é uma vara comprida.
- O que a cala: derrubar ou empurrar o da frente; vir por trás; atirar no lanceiro; quem conhece anda com o homem da frente entre ele e a ponta, e derruba o da frente já saindo dela (1 de fôlego).
### Ninguém Cerca (montante)
- Sinal: a lâmina não para, e o vento dela chega antes.
- Faz: no turno em que golpeou, e até o próximo dele, o segundo e o terceiro que o atacam ganham só 1 por ele estar cercado, em vez de 3 (devolve 2 do flanco de cada um, de até 2 homens; com o som da veste, 6, vale o maior).
- Ruim: o giro não escolhe: aliado na MESMA casa golpeia com -2. No corredor de largura 2 ou menos não há giro, e o acerto do dono cai 2. Turno sem golpear, está cercado como qualquer um.
- O que a cala: levá-lo para lugar apertado; fazê-lo parar (preso, tonto, sem fôlego); um só, bom, em vez de quatro; quem conhece entra no tempo da volta (1 de fôlego), e o cerco conta; se fere, o giro para até ele golpear de novo.
### a Cancela (alabarda)
- Sinal: ela finca o pé e deita a haste atravessada.
- Faz: quem não mudou de casa desde o turno passado, de pé e com reação, fecha o caminho: inimigo nenhum, a não ser voando, contorna nem passa pela casa dele, haja quantos houver; e quem SAI do alcance da haste (de 2 casas para 3), para qualquer lado, leva o golpe dela, gastando a reação. Com um dos seus ATRÁS, quem vem de longe e é ferido pelo golpe da haste ao chegar, ou só o apara, fica na ponta dela: não passa de 2 casas até o fim da rodada. Em passagem de largura 2 ou menos, com um dos seus atrás, ele tem 1 reação a mais, turno sim, turno não (a partir do segundo).
- Ruim: andou, abriu: a cancela só fecha no turno seguinte. Colado nela, a haste atrapalha (-2).
- O que a cala: entrar colado e ficar; empurrar o alabardeiro; voar; gastar a reação dele com o mais resistente e passar os outros.
### o Malho Erguido (malho)
- Sinal: sobe por cima da cabeça, e fica.
- Ordem: `erguer o malho [em ALVO]`.
- Faz: 1 ação e 1 de fôlego: o malho sobe, todos veem, e só cai no PRÓXIMO turno do dono, no primeiro golpe. Esse golpe não se apara (a guarda do alvo não conta, salvo a de quem conhece o jeito), fere +170% e, se tira PV, joga o alvo 1 casa (a lei do `_move`).
- Ruim: com ele no alto, -2 na Defesa. Golpe que tire 20% do PV máximo o derruba dos braços: perdeu a ação e o fôlego. Ninguém ao alcance quando ele cai: racha o chão, mais 1 de fôlego. Ordem que não seja atacar baixa o malho e perde tudo.
- O que a cala: sair de perto (a ação dele pela sua); feri-lo antes; pô-lo no chão; quem conhece entra por baixo do cabo (1 de fôlego): a guarda conta e o golpe perde metade do que juntou.
### a Corda Esticada (arco)
- Sinal: a flecha está na corda, e não sai.
- Ordem: `esticar em NOME se lança | se anda`.
- Faz: 1 ação e 1 de fôlego: em vez de atirar, espera UMA coisa de UM inimigo até o próximo turno, e sai já mirada (+8 no acerto). SE LANÇA: a flecha sai antes do feitiço; se tira 2% do PV máximo, o feitiço não sai (a ação dele vai, a Mana fica). SE ANDA: ela o pega no primeiro passo; se fere, ele para ali.
- Ruim: ele fez outra coisa: a flecha volta à aljava, e foi-se a ação e o fôlego.
- O que a cala: ver a corda e fazer o contrário; alguém no caminho; neblina; lançar de onde ele não vê.
### À Queima-Roupa (besta)
- Sinal: ele tem o virote pronto, e deixa você chegar.
- Ordem: `gatilho preso | gatilho solto · carregar a besta de NOME`.
- Faz: CARREGADA, atira também em quem está colado (nenhuma outra arma de tiro o faz) e, a 1 casa ou menos, a proteção conta sete décimos. Gatilho preso: não atira até alguém colar. Quem está colado no besteiro, de mão livre, pode carregá-la por ele (1 ação do ajudante).
- Ruim: um virote só. Com inimigo colado, recarregar custa 3 ações (`recarregar`); descarregada, ele luta com a faca que tiver. Guardar é não atirar em quem está longe.
- O que a cala: mandar primeiro o de escudo mais grosso, para gastá-lo; ficar longe; bater no ajudante; quem conhece vira o corpo na hora do gatilho (1 de fôlego) e a proteção conta inteira.

## Os 8 tipos finos
### quebra-lâmina (quebra-lâmina; adaga)
- Sinal: uma faca com dentes de pente num dos lados.
- Faz: ela APARA (o bônus da categoria mais 2, como a espada). A arma de UMA mão, de corte ou ponta, que ela aparou fica presa nos dentes: o inimigo gasta 1 ação em `livrar`, ou a larga. Uma vez por rodada, 3 por luta.
- Ruim: fere 1/10 menos; aparar arma pesada ou de duas mãos não prende, e custa 2 de durabilidade.
- O que a cala: impacto, dente e garra; arma grande; largar e sacar a outra.
- Golpe: ponta. Troca o jeito da família.
### sabre (sabre; espada)
- Sinal: uma espada que alguém entortou de propósito.
- Faz: CORTA E PASSA (ordem `atravessar` ou `não atravessar`): se o dono andou ao menos 1 casa no turno e o golpe fere, ele atravessa e fica do outro lado do alvo, sem golpe livre. O que ficou no meio de dois conta como cercado para o próximo golpe de um aliado, mesmo que ninguém o tenha batido ainda.
- Ruim: do outro lado ele está sozinho no meio deles; parado, é uma espada que não estoca; e não apara arma pesada.
- O que a cala: corredor, lama, alguém fincado, a Cancela; dois homens na mesma casa.
- Golpe: corte. Troca o jeito da família.
### mangual (mangual; maça)
- Sinal: ouve-se a corrente antes do homem.
- Faz: a bola DÁ A VOLTA: o escudo não conta contra ela, nem para aparar nem na Defesa (a arma que apara, conta).
- Ruim: quem erra por 8 ou mais, ou tira dois 1, acerta o próprio lado: metade de um golpe seu no aliado colado mais perto ou, sem nenhum, nele mesmo. No corredor de largura 2, -4. E faz barulho: com ele na mão, os seus não surpreendem ninguém.
- O que a cala: brigar em lugar apertado; colar nos aliados dele; largar o escudo e lutar com arma na mão.
- Golpe: impacto. Troca o jeito da família.
### bico de corvo (bico-de-corvo; martelo)
- Sinal: um martelo com um bico do outro lado, curvo para baixo.
- Faz: contra malha, placa e carapaça a proteção conta menos (a placa e a carapaça, pouco mais da metade; a malha, quase toda). Se fere através de metal ou casca, o bico FICA: o alvo golpeia com -1 enquanto o tem (`livrar` tira, e abre um filete de 1/5 do golpe por 2 rodadas).
- Ruim: para bater de novo com ele, o dono gasta 1 ação puxando; ou o deixa lá e saca outra. Contra couro é um martelo pior: não fura mais e não fica.
- O que a cala: couro; recuar com o bico dentro: o martelo vai junto, e o dono fica sem ele.
- Golpe: ponta. Troca o jeito da família.
### azagaia (azagaia; lança)
- Sinal: curta demais para lança, comprida demais para flecha.
- Faz: `arremessar em NOME`: 1 ação, de 2 a 5 casas, com o acerto da mão de lança (golpe de perto no código, `distancia=False`: por isso se apara, e conta no cerco). APARADA pelo escudo, crava nele: o escudo não conta até ele livrar-se dela ou largá-lo. FERIU, fica na carne: `lento`, renovado a cada turno dele, até `livrar`, que abre um filete de 1/5 do golpe por 3 rodadas. A arma fica onde o alvo está.
- Ruim: na mão, alcance 1 e não 2; jogada, ele luta com o que tem na cinta, e tem de ir buscá-la onde ela caiu.
- O que a cala: a 1 casa ou a 6 ela não voa; escudo velho, que se larga.
- Golpe: ponta. Troca o jeito da família.
### gola de ronda (gola-de-ronda; alabarda)
- Sinal: uma argola aberta, com espinhos por dentro, na ponta de uma vara.
- Faz: não é para matar. Acertou alguém do tamanho do dono ou menor: 1/3 do dano, e `preso` por até 2 turnos (modo ferro; o corpo aprende, área 2) enquanto o dono gastar 1 ação por turno segurando (`largar NOME` solta). Preso assim e abaixo de metade do PV, testa a moral como quem está cercado, e pode se render; quem ela leva a zero cai vivo e firme, sempre.
- Ruim: as duas mãos num homem só: qualquer outro bate à vontade.
- O que a cala: `livrar`, só para quem tem mais Força que o dono; um amigo com `soltar NOME`; ferir quem segura em 10% do PV; ser maior; não estar sozinho.
- Golpe: impacto. Troca o jeito da família.
### besta de soleira (besta-de-soleira; besta)
- Sinal: uma besta sem coronha, com um gancho para o cordão.
- Faz: ARMA-SE NUMA CASA: `armar na casa N` (2 ações, até 1 casa do dono): o PRIMEIRO que pisa ali, de qualquer lado, leva o virote com +6.
- Ruim: na mão, fere 1/20 menos. E ela não conhece ninguém: atira em quem pisar, seja seu ou do outro.
- O que a cala: não ser o primeiro a pisar: mandar o de armadura grossa na frente; lutar longe daquela casa.
- Golpe: ponta. Troca o jeito da família.
### martelo de dois ofícios (martelo-de-dois-oficios; martelo)
- Sinal: um martelo de forja com o cabo comprido demais.
- Faz: é arma E ferramenta. Na luta, malha a peça. Na bancada, conta como martelo de forja de uma categoria abaixo, sem efeito nenhum, se não houver melhor à mão.
- Ruim: fere 5% menos. E a boca que bateu em elmo marca a obra: depois de luta em que acertou alguém, a próxima obra feita com ele leva -2 na TÉCNICA, até `armas_var.py aplaina IID` (1 bloco).
- O que a cala: a do martelo: couro não racha, e quem o derruba antes da segunda batida não perde a peça.
- Golpe: impacto. Guarda o jeito da família.

## A tela
- `linha`: o que está no corpo e na mão (dentro da guarda, malho no alto, corda em quem, ferro cravado, arma na casa N).
- Até 3 opções por parada, só o que cabe agora, com o custo e a chance (a mesma conta do dado, sem gastar dado).

## As páginas
- `hab/jeito-FAMÍLIA`: vendo duas vezes (uma, se for do inimigo), perguntando a quem tem mão 4 (1 bloco), ou forjando três armas da família. O próprio jeito (mão 2) não precisa de página.
- `hab/tipo-CHAVE`: desmontando uma peça (1 bloco; perde um terço da durabilidade), perguntando a quem é dono ou mestre, vendo em luta. O martelo de dois ofícios também vem ao forjar um martelo.

## A forja, o mercado, a porta
- `forjar arma FAMÍLIA CATEGORIA tipo=CHAVE`: pede a página, 1 bloco a mais e a matéria do tipo. Sem a página: "você não sabe fazer feitio com esse nome: ?" (a mesma para o que existe e o que não existe), antes de gastar.
- Uma arma nova do mundo em cada cinco nasce de um tipo fino que serve ao dono.
- O martelo de dois ofícios conta, na bancada, como martelo de forja de uma categoria abaixo, sem efeito; depois de luta em que acertou alguém, a próxima obra com ele leva a pena na TÉCNICA até `aplaina`.

## Comandos
- `armas_var.py desmonta IID`, `pergunta PID PÁGINA`, `aplaina IID`, `le CORPO [ver]`.

## A entrada no mundo
- Uma coisa por vez: uma gola na casa da guarda; um bico de corvo na parede de uma taverna; uma espada de matéria com essência à cinta de alguém; um guarda de caravana de sabre.

## Força medida (`provas_armas_forca.py`, a prova longa, com faixa que reprova; nível 40, Incomum, mão 6)
Doze famílias, cada uma contra as oito de guerra, com o jeito dos dois lados e os dois sabendo as respostas (% de vitória, média de três armaduras, 80 lutas por medida):

| punho | adaga | espada | maça | machado | martelo | lança | montante | alabarda | malho | arco | besta |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0 | 21 | 48 | 60 | 48 | 53 | 47 | 51 | 43 | 50 | 24 | 9 |

As oito armas de guerra: cada par entre 35 e 65, com erro de 5. As exceções escritas:
- punho sem arma contra armado: 0;
- arco e besta num duelo que já começa colado: até 45. Na cena deles (um da frente e distância), 35 a 65: medidos 57 e 39;
- adaga: no motor de antes, sem jeito nenhum, já ganhava só 26 em cem. Contra quem não conhece o jeito dela, 40 (faixa 35 a 65); contra quem conhece, volta aos 20 e tantos: a resposta existe para isto.

Cada jeito na cena dele (sem o jeito, o que ele soma, e o que sobra com o outro sabendo; 300 lutas, erro 7; a lança, 450):

| jeito | cena | sem | soma | com a resposta |
|---|---|---|---|---|
| punho | nível 72 contra malho de nível 20 | 9 | +12 | -2 |
| adaga | nível 60 contra malho | 26 | +12 | +3 |
| espada | contra placa, sem escudo | 26 | +7 | +1 |
| maça | os dois de placa, luta longa | 62 | +4 | -4 |
| machado | 3 contra 3, com escudos | 47 | +7 | +3 |
| martelo | placa uma categoria acima, com um aliado | 31 | +4 | 0 |
| lança | atrás do escudo de um amigo | 55 | +6 | +1 |
| montante | um contra quatro mais fracos | 66 | +9 | +3 |
| alabarda | guarda um mago numa passagem de largura 2 | 45 | +7 | +1 |
| malho | contra escudo | 60 | +3 | -4 |
| arco | contra mago | 68 | +4 | -3 |
| besta | deixa chegar o de placa (500 lutas) | 26 | +9 | +2 |

Na soma dos doze: +7,1 sem resposta, e menos de 1 com ela.

A Cancela em corredor cheio (alabarda e arqueiro atrás contra quatro, largura 2; 800 lutas, erro 4): de 34 para 43, e 34 contra quem a conhece.
De categoria Rara para cima, as armas de duas mãos ganham de espada e escudo mais de 80 em cem ANTES de qualquer jeito: é a conta do motor, não desta área.

Tipo contra a arma comum da família: bico de corvo +8 (contra malha; contra placa iguala), mangual +6, azagaia +6, sabre 0, gola -2, dois ofícios -2, quebra-lâmina -5, besta de soleira -5.

## Para o integrador (parte 1)
- A revista de arma na porta da cidade e o freguês que escolhe pelo tipo fino NÃO foram feitos: precisam de porta nas áreas 12 e 10.
- Ficou fora: a besta de soleira armada de noite em casa (o comando `arma`, o inocente, a seção 4 do SÓ O MESTRE): o jogo não tem ladrão que entre de noite.
- A marca falsa (SÓ O MESTRE 3) não foi feita: depende da área 16.
- `provas_estados_var.py`: EV6 tira o jeito da arma (mão 2) só na comparação com e sem `var`; EV8a e EV8e voltaram a passar com o robô nunca erguendo o malho no preso no gelo (ergue no que não revida já, e num só que apara com escudo); EV8d conta de novo, em 200 lutas, a reação que sai rara em 24 (mesmo limite).

## Depois dos juízes (o que mudou)
- `tomar`: a chance que a tela diz é a mesma conta que rola (conferida em 2.000 ações por arma, a 3 pontos).
- A resposta de quem conhece deixou de custar a ação inteira (o robô perdia mais do que o jeito lhe tirava): faz-se no próprio golpe, por 1 de fôlego. Ver `05_armas_olho.md`. O jogador manda com `conter o jeito`. Na lança, só se paga quando o homem da frente ainda cobre o golpe, e quem derruba o da frente já sai da ponta.
- A besta descarregada com inimigo colado não se recarregava nunca (o motor já a trocava pela faca): `recarregar`, 3 ações; à queima-roupa a proteção conta sete décimos.
- A maça que teima não perde a Defesa nem a ação do sem fôlego, e o peso cai inteiro (+30%); cada ponto que falta custa 1% do PV. O malho cai com +170% e não sobe com alguém dentro da guarda. O montante devolve 2 do flanco de cada um. A corda sai mirada (+8). A haste segura na ponta também quem só a apara. Em passagem de largura 2 ou menos, com um dos seus atrás, ela tem 1 reação a mais, turno sim, turno não; quem a conhece e a levanta gasta essa também.
- Com um mangual na mão do lado que ia surpreender, não há surpresa.
- SAIU o que não tinha regra nem quem chamasse: a revista na porta e o "serve a quem" do freguês, e as frases que os prometiam.
- CORTADO desta etapa (não há no jogo): o aviso "o seu está perto"; o robô tentar tomar a arma antes de matar; o duelo por respeito; os pares lança+elo, gola+fogo ou veneno, martelo+gelo, mangual+som e malho+silêncio.

## O arremate

- Nenhuma frase de efeito nem efeito de jeito ou de essência pega em quem já caiu (lança que prega, azagaia que fica, peça malhada, gasto de peso e de podridão, elo, passagem de atravessar).
- O malho: quem não é comandado não o ergue mais contra quem já entrou por baixo do cabo dele nesta luta.
- Machado com o tempo ou o vento: a barba tira até 4 da guarda (e não 8). Medido em duelo contra escudo, 1.200 lutas: Épica +14, Lendária +18 (tempo) e +15 (vento).
- Ligado, o `conter` se oferece como `não conter o jeito`, com a descrição do que faz. Onde uma ordem pedia alguém de exemplo, sai o nome de quem está do outro lado.
- A adaga fica como está: a página diz que perde em duelo aberto contra gente treinada.
