# OS ESTADOS DO CORPO E O QUE REAGE (área 2, parte 2)

Código: `estados_var.py`; números e frases: `tabelas_estados_var.py`; prova: `provas_estados_var.py`. As outras áreas chamam por `reacoes`.
Só vale em luta aberta com a variedade ligada (`S['var']`). Vale igual para o jogador, para os companheiros, para gente do mundo e para bicho.

## 1. As leis dos estados

1. Um estado dura no máximo 3 turnos **de quem o tem**. Conta no começo do turno dele.
2. Um corpo tem no máximo três destes estados. O quarto tira o mais velho.
3. O mesmo estado só pega uma vez por rodada no mesmo corpo.
4. Preso, cego, calado e confuso ensinam: a segunda vez na mesma luta dura 1 turno a menos, a terceira mais 1 a menos. Somando tudo, ninguém passa mais de 3 turnos da luta em cada um deles; quem luta até o fim (moral firme), 1.
5. Quem não tem vida não fica faminto nem confuso; quem não tem corpo não fica encharcado, gelado, preso nem pesado.
6. Com chuva ou dentro da água, todos contam como encharcados. Não se seca enquanto durar.
7. Os efeitos dos feitiços que já existiam (o `prender`, as `raízes`, o sono) seguem a regra deles e não saem com `soltar`.

## 2. Os doze

| estado | turnos | o que faz | o preço de quem o põe | sai com |
|---|---|---|---|---|
| **encharcado** | 3 | o raio salta dele, o gelo o prende; tiro dele com arco ou besta: -2 | fogo não pega nele: filete de fogo apaga e nenhum abre | fogo, sal, soltar |
| **gelado** | 1 | sem reação: não apara com Aparadora, não guarda ninguém, não dá golpe livre; quem bate de impacto o acerta melhor (+6), e o trinca | o sangue e o veneno dele PARAM enquanto dura (não tiram PV nem gastam prazo), e voltam depois | fogo, soltar |
| **preso** | 2 | não anda, não recua, não foge | nada o derruba, empurra ou puxa | soltar, fogo se é raiz ou teia, passagem, água |
| **lento** | 2 | anda 1 casa por ação | quem anda devagar não dá as costas: não leva golpe livre ao recuar | soltar, vento |
| **marcado** | 3 | não se esconde nem some; escuro, neblina e cobertura não pesam em quem o ataca | a luz é dele também: o escuro não pesa no golpe dele | sombra, soltar |
| **calado** | 2 | não lança feitiço, não dá ordem nem brado, não chama reforço, e NÃO CONSEGUE SE RENDER | grito, canto, brado e medo de peça não o pegam | som |
| **cego** | 1 | -4 no golpe, -8 no tiro, sem golpe livre (os números de hoje) | não vê o que apavora: Pavor, Temível e Medo não o testam | água, soltar |
| **pesado** | 2 | quem voa desce; todo golpe dele custa 1 de fôlego a mais; não salta | o golpe dele de perto cai com +15%, e nada o empurra | vento, soltar |
| **confuso** | 1 | no começo do turno perde 1 ação e acerta quem estiver MAIS PERTO dentro do alcance, de qualquer lado (metade do dano médio, sem dado; empate: quem o feriu por último, depois o nome) | ninguém lê o que ele vai fazer ("?" na tela), e medo não o pega | levar dano, soltar de um aliado |
| **faminto** | 3 | o fôlego que volta no turno (+1) vai para quem o pôs assim, se este está de pé a até 3 casas | se ele derruba alguém, o fôlego enche inteiro | derrubar alguém, beber ou comer (1 ação) |
| **enraizado** | 3 | nada o empurra, puxa ou derruba, e nenhum inimigo passa por ele | não anda; +25% do dano de feitiço de área nele | soltar, fogo se é raiz |
| **ancorado** | 2 | não salta, não some, e não se afasta mais de `casas` de quem o ancorou | a corrente tem duas pontas: quem o ancorou também não salta nem passa disso | soltar, quem o ancorou cair |

- **O gelo guarda, não cura.** O sangue e o veneno do gelado param, e voltam inteiros quando o gelo sai. Se a luta acaba com ele no gelo, o que sobrava é cobrado como sempre. O antídoto bebido no gelo é recusado, e não se gasta.
- **O calado não se rende.** Quando a coragem quebra, ele larga a arma, abre as mãos e espera. Se ninguém bater nele, rende-se quando a voz volta. Quem luta sem ordem o poupa, como poupa quem já se rendeu; bicho não poupa ninguém, e quem o jogador comanda só o fere se ele mandar (a mesa pergunta antes). Se todos os que sobram de pé estão de mãos abertas, os outros esperam a voz voltar. Se baterem, apanha a arma e não se entrega mais nesta luta.
- **O que não fala não lança, não brada e não anima.** A Mana e o turno ficam.

## 3. A ordem `soltar`

`NOME: soltar` tira de si o que mais prende. `NOME: soltar ALIADO` tira do companheiro ao lado. Custa 1 ação e não pede dado. A tela mostra uma linha para cada um que ele pode soltar, qualquer que seja o estado, e a dos que só saem com ajuda, com o porquê.
O ferro só sai com a mão de outro. `NOME: soltar ALIADO com fogo` pede chama na mão: fecha todo o sangue dele, até o que não se ata, custa 6% do PV máximo, e até o fim da rodada ele não reage (não apara com a Aparadora, não guarda ninguém, não dá golpe livre); ou queima a raiz e a teia que o prendem.
Quem não tem ordem (gente do mundo, companheiro solto) faz isto sozinho quando compensa.

## 4. O que reage

Uma reação é o que acontece quando uma coisa CHEGA a um corpo que já TEM outra. As leis:
1. Uma por corpo por rodada; a mesma no mesmo corpo, duas vezes por luta.
2. O dano de uma reação não passa de 20% do PV máximo de quem leva (8% em quem luta até o fim).
3. Uma reação não puxa outra. Nenhuma rola dado.
4. Não escolhe lado: pega o amigo como pega o inimigo.
5. Se mais de uma serve, acontece a primeira desta lista.
6. Na cena certa, armar compensa mais que bater: ali cada uma vale de 2 a 10 pontos de vitória a quem gasta a ação para a armar (medido por `python3 provas_estados_var.py mede`). Na média do mundo, com as cenas boas e as más, preparar vale zero (§6).

| reação | o corpo tem | chega | o que faz | o que gasta | o preço | como se responde |
|---|---|---|---|---|---|---|
| **O chamariz** | OUTRO corpo marcado a até 3 casas do atingido | raio | o raio corre para o marcado, seco ou molhado, com metade a mais do que feriu, em vez de procurar o vizinho | a marca | o marcado pode ser um dos seus | apagar a marca com sombra, soltar-se, ou ficar a mais de 3 casas de quem vai levar o raio |
| **O raio que salta** | encharcado | raio | o encharcado leva três quartos a mais, e metade do dano pula para até 2 outros a 1 casa dele que estejam encharcados ou de malha ou placa | só o encharcado do primeiro (a chuva não acaba) | pega os seus, e você se estiver molhado e colado; quem tem terra (matéria, ou enraizado) engole o salto | desencostar-se; secar-se com fogo, sal ou `soltar`; terra na veste, ou os pés fincados, engole o salto |
| **A água que segura** | encharcado | gelo | fica preso 1 turno (modo gelo) e exposto até o fim da rodada seguinte. No feitiço, o COMBINA já o prende: aqui só gasta | o encharcado | preso, ele não pode ser derrubado nem empurrado | secar-se antes; soltar custa uma ação |
| **O trinco** | gelado | impacto | a parte atingida racha (`racha`): protege METADE até o fim da rodada seguinte; na placa, METADE até o fim desta, e o ferro gelado entra na carne (10% do PV); parte nua: fica exposto na rodada | o gelado | a arma que trincou perde 2 de durabilidade; e o sangue parado volta a correr | soltar-se do gelo, ou afastar-se do martelo por um turno: o gelo passa sozinho |
| **O degelo** | gelado | fogo | sai o gelado, a peça atingida racha até o fim da rodada seguinte (do gelo ao fogo), e ele fica encharcado 2 turnos | o gelado e o fogo do golpe (não abre filete) | você apagou o próprio fogo: a jogada agora é o raio | soltar-se do gelo antes do fogo; e secar-se antes do raio que vem depois |
| **A névoa** | encharcado | fogo | vapor na casa dele e nas duas do lado até o fim da rodada seguinte: tiro que a cruza, -8; dentro dela ninguém fica marcado e quem sai não leva golpe livre | o encharcado e o fogo (com chuva ou luta na água não há névoa: o fogo só morre) | a névoa é de todos: é por ela que o ferido foge | entrar nela e lutar de perto |
| **O azeite que pega** | coberto de azeite ou de breu, e seco | fogo | o fogo agarra: um filete de 6% do PV por 3 rodadas (no feitiço de fogo, o breu já faz mais que isso, e gasta-se nele) | o azeite | o fogo respinga: quem está encostado nele, de qualquer lado, leva um quarto disso por 1 rodada | água: molhado, o azeite não pega; e não se encostar em quem está untado |
| **O veneno que estoura** | veneno (ou dose dormindo) | fogo | tira de uma vez 75% do que o veneno e as doses ainda tirariam | o veneno, as doses e o fogo do golpe | a fumaça cega 1 turno todos os colados nele, de qualquer lado, inclusive você | antídoto ou sal antes do fogo; não se encostar no envenenado |
| **A teia que arde** | preso ou enraizado, de raiz ou teia | fogo | solta na hora | a prisão | quem estava dentro fica com um filete de fogo (7% do PV por 2 rodadas) | prender com ferro ou gelo, que não ardem |
| **O ferro na ferida** | sangue | fogo de um ALIADO, pela ordem `soltar com fogo` | fecha todo o sangue, até o que não se ata | os filetes de sangue | 6% do PV máximo, e até o fim da rodada ele não reage (não apara com a Aparadora, não guarda ninguém, não dá golpe livre) | ferir de novo |
| **O fogo que anda** | fogo | vento | o filete mais forte passa também, pela metade, a quem estiver mais perto dele para o lado que o vento sopra (até 2 casas) | nada; se o filete só tinha 1 rodada, o vento o APAGA | o vento sopra para longe de quem o lançou: do outro lado, sopra em você | abrir espaço para o lado do vento; quem está encharcado não pega fogo |
| **Quem estava ali** | escondido, na sombra ou com sombra acesa | luz | perde o esconderijo, fica marcado 1 turno e exposto até o fim da rodada seguinte; a Sombra de Pé se desfaz | a sombra | o contrário também vale: sombra tocando um marcado apaga a marca | não sair da sombra perto de quem tem luz |
| **O sal na ferida** | veneno, dose ou podridão | sal | sai o veneno e a ferida volta a fechar | tudo isso | arde: cura nele rende metade por 2 turnos | guardar a dose para depois do sal |
| **O estilhaço** | rígido: placa, escudo, osso, carapaça ou gelado | som | placa e escudo perdem 3 de durabilidade, e a parte de placa atingida racha até o fim da rodada; osso, carapaça e gelado racham como no trinco | o gelado | BARULHO: acorda quem dorme; na masmorra, alarme +1 | couro não estala |
| **A corrente** | ancorado | passagem | o salto falha e se gasta; quem tentou fica preso 1 turno (ferro) e exposto até o fim da rodada seguinte | o ancorado | a corrente arrebenta: quem ancorou perde a dele | soltar-se antes de saltar |
| **O fundo** | encharcado | peso | vai ao chão e perde 2 de fôlego; se a luta é na água, fica preso 1 turno em vez disso | o encharcado | caído na água ou na lama, nem fogo nem raio de arma o acham até levantar | secar-se; preso ou fincado, não cai |
| **De que lado?** | cego | som | fica confuso 1 turno | o cego | confuso, bate no mais perto: afaste-se, ou é você | afastar-se do cego: ele bate no mais perto |
| **O sangue leva** | veneno acordado e sangue juntos | (fim da rodada) | o veneno perde 1 rodada de prazo a mais | nada | quem ata o sangue segura o veneno dentro: escolher qual dos dois | atar a ferida segura o veneno dentro |
| **A conta agora** | fogo, sangue ou veneno | tempo | tudo o que o mais forte deles ainda tiraria sai já, com 65% | ele | dava para atar e curar; agora não: serve também para ACABAR com o seu, se você aguenta | atar, apagar e curar antes que o tempo toque |

O raio que salta procura primeiro o molhado; depois quem veste malha ou placa e está encostado no atingido, do lado dele antes dos outros. Quem soltou o raio só leva se estiver molhado e colado.

## 5. O que a tela mostra

O estado se vê, com os turnos que faltam. O que ele arma aparece como `?` até o jogador ver acontecer nesta luta ou ter a página no caderno (`comb/...`).
Quem viu uma reação aprende uma página por luta, a mais forte das que não tinha. A página diz o que se viu, sem número. O Mestre não conta uma reação que o jogador ainda não viu nem ouviu de quem sabe.

## 6. O mundo também usa

Quem tem nível 5 para cima leva com que armar, uma vez por luta cada coisa. Vale igual para gente do mundo, para os companheiros e para o jogador; o que ele e os dele levam aparece na linha de cada um ("à mão: ..."):
- **o balde de água** (até 2 casas, encharca por 3 turnos): quem luta ao lado de um lançador de raio ou gelo, de quem leva gelo no saco, ou de quem põe o corpo no golpe; não ao lado de quem lança fogo ou veneno, que a água estragaria;
- **o gelo de poço num saco** (até 2 casas): em quem veste ferro, gela, e o martelo trinca; em quem está molhado e não veste ferro, segura (a água vira gelo em volta dele). Leva-o quem luta ao lado de um martelo ou maça contra malha ou placa (se só o do martelo tem mãos, ele mesmo joga e bate), quem tem um balde do lado ou a chuva em cima, e quem anda com uma tocha contra o ferro (o degelo racha a peça);
- **a bilha de azeite** (até 2 casas) e **a tocha** (colado): um unta e o outro acende; o azeite, sozinho, para quem luta ao lado do lançador de fogo; a tocha, para quem luta ao lado do que envenena;
- **o corpo inteiro no golpe** (acerta mais, custa 1 de fôlego a mais): quem luta de perto, quando o outro está encharcado (leva-o ao chão), ou quando o ferro dele está gelado e quem bate não tem martelo nem maça (o ferro racha: o trinco).

**Cada turma escolhe um plano, e não são todas iguais.** O plano sai do que ela tem (quem lança, quem bate de impacto, quem é pesado), do que os outros vestem, do tempo que faz, do dia, do bloco e de quem está do outro lado. Não há dado: reabrir a mesma luta dá o mesmo, mas a mesma turma não leva sempre a mesma coisa. Na estrada pesa mais o azeite; na chuva, o gelo e o corpo no golpe, por igual, e o trinco quando há ferro do outro lado; na estrada com chuva, quando há ferro, sobretudo o trinco; na rua, só uma turma em cada seis sai de casa prevenida, fora as que andam na estrada ou com quem lance. O que se quer do mundo: nenhuma reação passa de metade das que acontecem em lugar nenhum (chuva, seca, estrada, estrada com chuva, corredor, noite), nem as duas primeiras de 85%, e nenhuma turma fixa vive de uma só; a prova conta (EV9d e EV9e, e o `mede`, com as lutas inteiras das turmas).

As ordens do jogador: `NOME: jogar balde em ALVO`, `jogar gelo em ALVO`, `jogar azeite em ALVO`, `jogar tocha em ALVO`, `pôr o corpo em ALVO` (também com pôr, usar ou atirar). Custam 1 ação. A coisa se chama pelo nome inteiro: `usar água benta em Gil` não é o balde. A que não cabe é recusada com o porquê, e a coisa não se gasta. Quem tem ordem só arma se mandado; mas quem leva as duas metades (o azeite e a tocha, o balde e o gelo, o gelo e a tocha, o gelo e o corpo, o balde e o corpo) e foi mandado fazer a primeira emenda a segunda no mesmo turno, se tiver a ação, quando a linha o diz ("emenda com uma tocha"). O que a linha não diz não se gasta: se outro dos seus aproveita melhor, ou se ninguém aproveita ("só isto"), a segunda metade fica na mão, à espera de outra ordem. A segunda metade (a emenda) só se gasta se quem arma sozinho armaria a primeira naquele alvo: no que um golpe quase derruba, ou já ardendo, sai só a coisa dita.
A tela diz o alcance de cada coisa, e põe na frente a que já tem quem a aproveite: "Rui aproveita já: ?" (o nome da reação, se ele já a viu), ou "Rui aproveita, se agir antes de Gil: ?", quando a ordem de agir da rodada ainda não saiu. Depois, a que ninguém dos seus aproveita agora, com o aviso "só isto"; a tocha também avisa, quando não há nele o que ela acenda mais; por fim, a que não cabe, com o porquê.

Quem não tem ordem só gasta a ação se compensa: há do lado dele quem feche a reação ANTES de o alvo se mexer (ele mesmo, se lhe sobra outra ação no turno; ou um companheiro que age antes do alvo nesta rodada e está perto o bastante), e um golpe médio dele não tiraria mais de 6/10 do PV que o outro ainda tem (quem está para derrubar, bate). Contado assim, na gente do mundo, preparar não dá nem tira pontos na média (entre -0,4 e +0,3 em três medidas, umas 13.700 vezes a mesma luta com e sem o que se levou, em oito mundos: zero, com erro de 0,2): ganha-se o que a cena certa dá, e não se perde o resto. O lançador que tem gelo o manda no de placa que o martelo dos seus alcança, um por rodada, antes de outro feitiço; se um deles já está armado para o elemento que ele tem (o molhado para o gelo e o raio, o untado para o fogo), procura esse, uma vez por rodada; e não põe fogo em quem está molhado quando a névoa ou a água o apagariam à toa.
Na chuva e na água todos estão molhados, e ninguém faz disso um plano: sem ordem, só põe o corpo no golpe quem tem outro dos seus colado no mesmo inimigo, e enquanto este tem mais de metade do PV.
Quanto vale gelar para o martelo (dois contra dois, contra placa): uns 9 pontos a mais do que a mesma luta sem o gelo; e só uns 3 ou 4 a mais do que gastar os mesmos turnos no espinho, para o lançador que sabe os dois. Quem só tem granizo ganha muito; quem tem coisa melhor ganha pouco.
Quem luta sem ordem prefere o alvo que já está armado para o que ele tem na mão, solta o companheiro preso, e não solta o raio com um dos seus molhado e colado no alvo.
Na masmorra, placa e escudo que estalam com o som sobem o alarme em 1, uma vez por luta.
