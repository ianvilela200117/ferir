# A segunda leva da magia (a equipe do Dia 310, frente MAGIA): o texto da regra

O contrato: `projeto/etapa_310/DESENHO_EQUIPE.md`, seção 11. O pedido do jogador: "cada classe também deve ter habilidades especiais [...] Já viu um RPG sem habilidade?", e um mundo mais mágico.
Os números moram em `tabelas_feiticos.py` (e o grau e a Mana, em `tabelas.FEITICOS`). O motor: `magia.py` (a luta), `magia_cena.py` (a cena), `tempero.py` (o feitiço do seu jeito), `ensino.py` (a lição de magia),
`leva_magia.py` (a última lição, a rua, a entrada). O banco: `python3 provas_feiticos.py [N] [fe1 ...]` (FE1 a FE17). A FE14 confere este texto contra as tabelas: feitiço novo sem linha aqui, ou com a Mana errada, reprova.

## (a) O capítulo do `REGRAS.md` (o número é o que o Mestre der; aqui, NN; o lugar natural é logo depois do 39)

## NN. A segunda leva da magia (a etapa do Dia 310)

NN.1 **O que muda para quem joga.** São 42 feitiços novos (29 de luta e 13 de cena; três destes são truques da casa) por cima dos de sempre, que não mudaram. E sete coisas em volta deles: os elementos **se combinam** (NN.3); cada feitiço comum tem
o jeito **curto e o cheio** (NN.4); quem tem a mão faz **o feitiço do seu jeito**, com o nome que der (NN.5); todo personagem escolhe **a última lição** ao nascer (NN.6); a lição de magia se ganha **na fala** (NN.7);
o mago **não anda sozinho** para o inimigo, e a mesa só oferece o que faria alguma coisa (NN.8); e a magia **se vê na rua** (NN.9).

NN.2 **Os feitiços novos.** O nome vale como se escreve: com espaço, com hífen, sem acento, em maiúscula. "Longo" quer dizer que ele começa agora e sai no começo do próximo turno, com a concentração do raio (11.4). A área pega até 4 pessoas, menos onde a linha diz outra coisa.

**Arcano**

| feitiço | grau | Mana | alcance | o que faz |
|---|---|---|---|---|
| clarão | 1 | 4 | 6 | cega os inimigos de uma casa por 3 turnos: −4 no golpe, −8 no tiro e no feitiço que voa, e não acertam em cheio |
| rajada | 1 | 2 | 4 | joga o inimigo 3 casas para trás e o derruba; sai antes do golpe de quem está colado; leva a névoa que alguém pôs |
| breu | 1 | 2 | 8 | 4 turnos andando 1 casa por ação, e o próximo fogo fere 30% mais e segue ardendo |
| faísca | 1 | 2 | 5 | 1d6 de fogo no alvo e em mais um a 1 casa dele, um lance para cada |
| fio aceso | 1 | 2 | 4 | a arma de um dos seus fere 35% mais, abre um filete de fogo (15% do golpe, 3 rodadas) e conta inteira contra o que não tem corpo; até o fim da luta |
| estilhaço | 2 | 4 | 8 | 2d8 de gelo, e 3 turnos andando 1 casa por ação |
| passo curto | 2 | 4 | | some e aparece até 8 casas longe (`casa N`), sem golpe livre, e solto do feitiço que o prendia (agarrado, não sai: quem o segura vai junto) |
| desfazer | 2 | 4 | 6 | tira dos seus o que prende, cega, cala, amarra ou amaldiçoa a mira; do inimigo, contra a Firmeza, o escudo, a guarda, a bênção, a seiva, a arma acesa, a casca; e o campo que o outro lado mantém |
| tremor | 3 | 6 | 6 | longo: 1d8 em todos de uma casa, amigo ou inimigo, e os derruba |
| queda de estrela | 4 | 8 | 8 | longo: 1d12 de fogo na casa e em mais uma de cada lado; queima, e não toca os seus |
| destrancar | 1 | 2 | cena | uma fechadura da descida, sem chave e sem barulho; falhar por 5 ou mais emperra a porta |
| ver através | 2 | 4 | cena | quem está do outro lado da porta (quantos, e de que espécie); quem lança magia lá dentro sente |
| fogo manso | 1 | 3 | cena | o fogo da bancada conta como um preparo a mais (+2) na obra que se remata hoje, até a categoria do foco |
| porta da torre | 4 | 8 | cena | marca um lugar de povo (`alvo=marcar`) e depois abre a porta até ele: uma vez por semana, até 3 pessoas, sem a carga |

**Fé**

| feitiço | grau | Mana | alcance | o que faz |
|---|---|---|---|---|
| juízo | 1 | 2 | 4 | 1d6; no maldito e no morto-vivo, 1d10 (60% mais) |
| muralha de luz | 2 | 6 | | +6 na Defesa, por 5 turnos, em você e nos seus a até 2 casas |
| cura em roda | 2 | 6 | 2 | a cura (1d8) em você e em todos os seus a até 2 casas |
| esconjuro | 3 | 6 | 6 | longo: 2d6 na casa e em mais uma de cada lado, só no maldito e no morto-vivo, até 3 deles |
| círculo santo | 4 | 8 | | longo: você e os seus a até 2 casas ganham, por 7 turnos, o escudo, a guarda contra feitiço e a seiva |
| casa benta | 1 | 2 | cena | a noite na estrada ou na descida traz metade dos encontros, e morto não entra |
| palavra verdadeira | 2 | 4 | cena | contra a Firmeza: uma resposta de sim ou não que não pode ser mentira; ela sabe o que lhe foi feito (−1 na opinião), uma vez por semana em cada pessoa; e a notícia corre: cada pessoa a quem já a pôs nesta semana dá +4 à Firmeza da seguinte |

**Verde**

| feitiço | grau | Mana | alcance | o que faz |
|---|---|---|---|---|
| vinha | 1 | 2 | 6 | puxa o inimigo 3 casas para perto de você |
| casca | 1 | 2 | 4 | num dos seus, até o fim da luta: o golpe de aço tira 25% menos; o fogo, 30% mais |
| granizo | 1 | 2 | 6 | 1d6 de gelo que cai do alto: só o terreno mais alto e a cegueira de quem lança pesam na mira |
| aguaceiro | 1 | 2 | | faz chover: −4 no tiro e no feitiço que voa, e todos ficam molhados |
| enxame | 2 | 6 | 6 | 1d4 e veneno (metade do golpe por rodada, 3 rodadas) em até 3 de uma casa, amigo ou inimigo |
| inverno | 3 | 6 | 6 | longo: 1d10 de gelo na casa e em mais uma de cada lado, e 2 turnos quase sem andar; não toca os seus |
| velho do ermo | 4 | 8 | | longo: vem o Velho do Ermo, um javali da categoria do seu foco, e luta por você até o fim; um por luta; não sai da contagem do ermo |
| olho de gavião | 1 | 2 | cena | o que espera nos 2 próximos trechos da estrada |
| língua de bicho | 1 | 2 | cena | a conta certa dos bichos do ermo, e +4 no rastro de hoje |

**Pacto**

| feitiço | grau | Mana | alcance | o que faz |
|---|---|---|---|---|
| sombra | 1 | 3 | | apaga a luz da luta: quem não vê no escuro erra, os seus também; quem lança enxerga nela |
| unha da noite | 1 | 2 | 6 | 1d6 de sombra; o escuro não atrapalha, e nele fere 30% mais |
| mordaça | 2 | 4 | 6 | 3 turnos sem voz: não lança, e perde o feitiço que preparava |
| sono | 1 | 3 | 6 | o alvo perde o próximo turno, se ninguém bater nele antes (o sem vida não dorme) |
| sanguessuga | 2 | 4 | 6 | 2d6, e devolve a você tudo o que tirou |
| cão de sombra | 3 | 6 | | longo: um lobo de sombra da categoria do foco, com 60% do corpo; some se você cair, ou com a luz de um feitiço |
| fome da cova | 4 | 8 | 6 | longo: 1d12 em todos de uma casa, amigo ou inimigo, e devolve a você metade do que tirou |
| fio de cabelo | 2 | 4 | cena | com uma coisa da pessoa na mão, onde ela está hoje; quem lança magia sente o puxão; uma vez por semana |
| sonho emprestado | 2 | 4 | cena | contra a Firmeza dela, a qualquer hora do dia: ela sonha com você, e o que você pedir a ela amanhã tem +4; se falha, −2; uma vez por semana |

**Os três truques novos da casa** (com os de 39.2, são oito, mais a luz; 1 de Mana, um de cada por dia, sem voto, laço, foco nem mão): **limpar** (o corpo e a roupa: +1 no que se pede hoje), **achar** (+2 em procurar armadilha e passagem, hoje) e **vigiar** (quem vier de noite não pega ninguém dormindo).
A ordem de cada feitiço de cena: `magia_mundo.py lancar NOME [alvo=...]` (a lista inteira, no começo do `magia_cena.py`). O dado é o do rito: 2d20 + metade dos dados do atributo + a Conjuração. Tudo o que não cabe é recusado antes de gastar.

**A chance antes do dado.** O feitiço que rola (destrancar, a palavra verdadeira, o sonho emprestado, a praga, quebrar a maldição) mostra a conta com `conta` no fim da mesma ordem: a chance e o que custa falhar. Não rola, não gasta, não grava. O que sai sempre diz que não rola dado.

NN.3 **A combinação.** O que já está no alvo, ou no tempo, muda o feitiço que chega. A mesa diz quando está armada ("molhado: o raio fere 30% mais").

| o que está | o que chega | o que acontece |
|---|---|---|
| molhado (a chuva, a água, o aguaceiro) | raio | fere 30% mais |
| molhado | gelo (granizo, estilhaço, inverno) | prende 1 turno, além do que o feitiço já deixa |
| molhado | fogo | fere 30% menos, e não pega |
| coberto de breu | fogo (lança, bola, faísca, estrela) | fere 30% mais, segue ardendo (15% por rodada, 3 rodadas), e o breu se gasta |
| com pele de casca | fogo | fere 30% mais |
| no escuro (a noite, a caverna, a sombra) | sombra (unha da noite) | fere 30% mais |

Quem é ardente não se molha. O resto (dobrar o dano, encadear) não existe: uma combinação por lance a favor, e nunca duas.

NN.4 **Curto ou cheio.** Doze dos feitiços de sempre têm dois jeitos. O curto é o que se conhece. O **cheio** (`lancar seta cheia em NOME`; `cheio`, `cheia` e `cheias` valem todos) gasta **o turno todo** e a Mana da tabela, sai um por turno, e é só de quem o jogador comanda. O de grau 2, que já gastava o turno, começa agora e sai no começo do próximo.
A mesa mostra a segunda linha só na cena que a pede: a seta cheia no escuro, na chuva ou com gente no caminho; a cura cheia quando o ferido está longe; o prender cheio em quem vem chegando, se há mais de um inimigo (num duelo, dois curtos rendem mais). A ordem escrita à mão vale sempre.

| feitiço | Mana | o cheio faz |
|---|---|---|
| seta cheia | 3 | o escuro, a chuva, a cobertura e gente no caminho não atrapalham, e +4 no lance |
| escudo cheio | 3 | em você e num dos seus a até 4 casas |
| cura cheia | 5 | alcança 4 casas |
| amparo cheio | 3 | todos os seus caídos, sangrando ou com veneno a até 2 casas |
| medo cheio | 5 | no alvo e em mais um a 1 casa dele |
| afugentar cheio | 5 | no alvo e em mais um bicho a 1 casa dele |
| espinho cheio | 3 | +4 no lance, e o veneno morde o dobro (metade do golpe) por 5 rodadas |
| sangria cheia | 3 | devolve tudo o que tirou, e quem está colado não bate antes |
| prender cheio | 4 | 4 turnos em vez de 2, e puxa o alvo 1 casa |
| raízes cheias | 4 | 4 turnos em vez de 2, e puxam o alvo 1 casa |
| lança de fogo cheia | 6 | atravessa: fere cada inimigo na linha até o alvo, e cada corpo tira 30% da força dela |
| bola de fogo cheia | 8 | poupa os seus |

NN.5 **O feitiço do seu jeito** (`tempero.py ver`; `tempero.py faz FEITIÇO GANHO PERDA "o nome que você der"`). Quem sabe um feitiço de luta e tem a mão que o grau pede (Treinado para os graus 1 e 2, Mestre para o 3, Lendário para o 4) faz outro, dele, com **um ganho e uma perda**. Estuda os blocos do grau (NN.7) e, no fim, rola a Conjuração contra 28 + 6 por grau; o `ver` diz a chance de hoje antes de começar. Passou, nasce, e é dele: ninguém mais o sabe até ele ensinar (`magia_mundo.py estudar NOME com=ELE quem=QUEM`: quem aprende paga o salário dele por bloco). Falhou: estoura na mão (uma ferida leve no braço), e metade do estudo se perde. O que fica a meio guarda o nome, o ganho e a perda (a MESA diz; `tempero.py segue` continua); começar um de outro feitiço antes de acabar pede `larga=sim`. Cabem 2 na cabeça de um Treinado, 4 na de um Mestre, 6 na de um Lendário. O nome que já existe é recusado, de qualquer jeito que se escreva.
- **Os ganhos:** longe (3 casas a mais) · fundo (fere 20% mais; não no que pega uma casa inteira, nem na sanguessuga, que devolve tudo) · demorado (1 turno a mais; não no que cega, cala ou adormece) · ligeiro (sem golpe livre de quem está colado) · barato (1 de Mana a menos; não nos do grau 4) · fogo, raio ou gelo (ganha o elemento, e com ele a combinação).
- **As perdas:** caro (+1 de Mana; do grau 3 para cima, +2) · curto (3 casas a menos) · raso (fere 20% menos) · breve (1 turno a menos) · sangrento (tira 4% do PV máximo de quem lança, a cada lance). Gravado numa peça (`encanto.py gravar`), o sangrento sangra quem o solta do mesmo jeito; o caro não se grava (a peça não gasta Mana, e ele ficaria só com o ganho). O nome não pode ser o de outro feitiço, nem o de um feitiço seguido do que a ordem lê ("Seta Cheia", "Prender em Casa").
- O ganho e a perda que se desfazem (longe e curto, fundo e raso, barato e caro, demorado e breve) são recusados. Nenhum par sai melhor que o feitiço de sempre em toda cena (FE4).

NN.6 **A última lição.** Todo personagem que nasce escolhe **um truque da casa**, e quem nasce numa tradição escolhe também **um feitiço de grau 1 dela**. São as primeiras perguntas do jogo, com as letras e a frase de cada opção; a letra (ou o nome, escrito como se quiser) **já aplica a escolha**: nada rola, o relógio não anda. O comando `magia_mundo.py licao FEITIÇO` faz o mesmo. Enquanto falta escolher, o "Você" da MESA lembra. O personagem que morre leva a pergunta dele.
**Todo mago nasce com dois feitiços que ferem, ou mais:** o da torre, a seta e a faísca; o da bruxa, a sangria e a unha da noite; o do druida, o espinho e o granizo. As duas builds que lutam com a arma e levam a magia ao lado nascem com um: a Flecha do Ermo (o arco), o granizo; o Martelo do Altar (a maça), o juízo.

NN.7 **A lição de magia** (`ensino.py`). Um feitiço se aprende de quem o sabe, ao salário dele por bloco (3 blocos o truque, 6 o grau 1, 18 o 2, 54 o 3, 162 o 4, vezes o talento). Duas portas abrem a lição por menos:
- **A casa.** Quem criou o personagem (mestre, pai ou mãe) não cobra dele os truques nem **o primeiro feitiço**, à escolha dele: a escolha é uma só, e vale no primeiro bloco de estudo. O resto sai pelo preço de sempre.
- **O pedido ganho na fala.** `fala.py conta QUEM ensina=FEITIÇO` mostra a chance, e `fala.py pede QUEM ensina=FEITIÇO` rola, uma vez. O tamanho do pedido é o do feitiço: o truque e o grau 1, médio; o grau 2, grande; o 3 e o 4, absurdo. **Ganhou por 6 ou mais: de graça. Ganhou com um preço:** o jogador escolhe pela letra, e a letra já vale: em serviço (1 bloco de trabalho por bloco de lição), daqui a 7 dias de graça, por metade da prata, ou desiste. O "não" vale 7 dias. O combinado é daquele feitiço, com aquela pessoa, e dura até ele aprender.
- O que se combina na cena sem dado, o Mestre registra: `ensino.py combina FEITIÇO com=QUEM graca|servico|metade|prazo "por quê"`.
- **Quem não segue tradição** vê no "Você" a Mana que todo mundo tem, o que sabe, e quem ensina o arcano ali, com o preço. A primeira lição do arcano escolhe a tradição, uma só na vida.

NN.8 **O mago na luta.**
- **Sem ordem, quem luta de longe com a magia segura onde está,** e a luta pergunta; lançado o feitiço de uma vez, também segura (antes, ele andava sozinho para o inimigo). Quem luta com o aço segue como sempre, o clérigo da maça também. A ordem do grupo (`atacar`) continua mandando.
- **A mesa só oferece o que faria alguma coisa agora:** o amparo só com quem sangra, tem veneno ou caiu; a cura, enquanto há o que curar e o teto do dia deixa; a bênção, a guarda, a casca, a arma acesa e o mau-olhado, em quem ainda não os tem; a sombra e o aguaceiro, se ainda não está escuro nem chove; a mordaça e o nó, só em quem já se mostrou mago (o foco na mão, o feitiço que lançou ou prepara). **A ordem escrita à toa é recusada, com o porquê (e em quem ela faria alguma coisa), e nada se gasta.** Se a cena muda entre a ordem e a vez de quem lança (quem a vinha ia puxar já chegou, o sangue já parou), o feitiço não sai: a Mana fica, e a luta para e pergunta.
- **O que é segredo não se entrega:** a mesa não aponta a maldição escondida de ninguém. Quem desconfia manda o esconjuro ou o castigo assim mesmo, e paga a resposta com a Mana e o turno ("ninguém sente nada: ali não há maldito nem morto-vivo").
- **O medo que pega** ainda passa pela coragem do alvo, e a tela diz o que foi: tremeu, fugiu ou aguentou (antes, dizia só "PEGA").
- **O grau 5** (o capítulo 36): a mesa já escreve a ordem inteira, com `preco=` na primeira moeda que não mata; o `preco=` dito vale (era sempre recusado). O Chamado de Volta não pede alvo: vale por todos os seus, e é recusado se ninguém caiu nem está ferido. O Chamar e o Ermo em Armas são recusados, sem gastar, quando nenhum bicho daquele ermo atende ao seu foco.

NN.9 **A magia no mundo.**
- **Na rua, agora:** onde há quem saiba, a MESA mostra numa linha uma ou duas pessoas dali fazendo o que **sabem de verdade** ("Tomásia acende os lampiões da rua com o dedo"). De noite, a rua não mostra nada.
- **De quem se aprende:** quem o sabe; o escrito; o santuário (a fé; o grau 4, só o da capital); o ermo do laço (o verde; o grau 4, só com a fartura em 90% ou mais). Nenhum feitiço novo fica sem quem o ensine: o que nenhuma pessoa viva sabe dorme num escrito, no fundo de uma masmorra (`leva_magia.py ver` diz onde: SÓ O MESTRE). O feitiço do arcano ou do pacto que uma pessoa só sabe pode se perder com ela.
- **Os escritos no tesouro:** 15 em 100 das peças de um tesouro novo são um escrito, no lugar da peça (e não a mais), com um ou dois feitiços de uma tradição.
- **O feitiço que alguém inventou** só se aprende dele, ou de um escrito dele.

NN.10 **A entrada** (`leva_magia.efeitos_entrada`, no `etapa310.FRENTES`; o marco `mundo.oculto['entrada/magia']`). No save que já existe, quem seguia uma tradição acorda, na Noite da Maré, sabendo um ou dois dos novos, pela mão que tem; quem sabia um truque, três vezes em dez, sabe outro; as lojas ganham os escritos novos; e o que ninguém vivo ensina desce ao fundo das masmorras. O mundo que nasce do zero também a tem (a gente dele já nasce com os feitiços novos). **A prata e a matéria não mudam;** a segunda vez, recusa. Sem o marco, a rua fica calada.

NN.11 **A régua** (os pontos de vitória, em 100 lutas, que o feitiço soma ao kit de sempre, na cena que o pede; o lançador e os outros no nível 50, tudo Raro; de 300 a 1.800 lutas por linha, com erro de 2 a 4 pontos; a mira: de 5 a 15 na cena certa, e nada novo acima de 15 sozinho; a FE15 mede tudo de novo).

| Arcano | Fé | Verde | Pacto |
|---|---|---|---|
| clarão +4 (contra a arqueira, +12) · rajada +10 · breu +10 com a lança de fogo · faísca 0 a +3 · fio aceso +1 com três, +10 com cinco · estilhaço +10 · passo curto +12 · desfazer +12 contra a bruxa · tremor +13 · queda de estrela +15 | juízo +1 (contra o maldito, +14) · muralha +9 · cura em roda +2 com três, +6 com cinco · esconjuro +14 contra seis mortos-vivos · círculo santo +10 | vinha +8 contra o mago lá atrás · casca +4 a +6 · granizo 0 (de noite, +7) · aguaceiro +1 sozinho · enxame +13 · inverno +14 · velho do ermo +12 (com três de cada lado, +1) | sombra +9 a +11 · unha da noite 0 (de noite, +9) · mordaça +8 contra o mago · sono +7 · sanguessuga +8 · cão de sombra +8 · fome da cova +7 |

O que vale 0 na régua vale noutra coisa: a faísca, o granizo e a unha da noite são o segundo feitiço que fere de quem nasce mago (e os dois últimos, os que o escuro não atrapalha), e o aguaceiro arma o gelo e o raio.
O cheio contra o curto, na cena em que a mesa o mostra: de −6 a +7 (o melhor, a lança de fogo que atravessa; o pior, o escudo com três de cada lado). A luta sem nada disso sai igual à de antes, dado por dado.
O feitiço do seu jeito fica na mesma régua. Os pares que mais somam: a sanguessuga barata e curta, +15; o estilhaço fundo, +13 a +15; o clarão barato, +15 contra a arqueira; o Velho do Ermo ligeiro, +16 (o de sempre dá o mesmo); o tremor barato e sangrento, +15; a queda de estrela longa, o mesmo que a de sempre. O barato no grau 4 passava do teto (a queda de estrela ia a +24: duas numa luta), e não se oferece. (De 200 a 600 lutas por linha.)

### As linhas velhas a trocar (achar pelo texto; o número da linha anda)

- **11.5, "O campo":** depois de "a névoa põe neblina ou lama", acrescentar "(da segunda leva: o aguaceiro põe a chuva, a sombra põe o escuro: NN.2)".
- **11.6, "Os feitiços na luta":** no fim, "Os da segunda leva: NN.2. O jeito cheio dos de sempre: NN.4."
- **11.11, a linha do `lancar`:** a ordem é `lancar FEITICO [cheio] [em ALVO | casa N] [sempre] [osso] [neblina|lama]`; depois de "uma vez (depois volta a ordem de antes", acrescentar "; se não havia ordem, quem lançou segura, e a luta pergunta: NN.8".
- **11.11, "A ordem é conferida antes de qualquer dado":** acrescentar "e o feitiço que não faria nada agora (NN.8)".
- **"O estado cego existe na luta, mas nenhum dos 24 feitiços o põe; não há feitiço de grau 4":** já não vale. O clarão o põe, e há cinco de grau 4 (a queda de estrela, a porta da torre, o círculo santo, o velho do ermo e a fome da cova).
- **14.1, "A fonte":** acrescentar "quem criou o personagem não cobra o primeiro, e a lição se ganha na fala (NN.7)".
- **14.4, "O resto só muda número na luta":** trocar por "Os de cena da segunda leva (NN.2) também se lançam assim; o resto só muda número na luta."
- **36, a ordem do grau 5:** acrescentar "A mesa já a escreve com o preço (a primeira moeda que não mata: NN.8)."
- **39.2, "Os cinco truques da casa":** são oito, com o limpar, o achar e o vigiar (NN.2).
- **39.7, "um truque e dois feitiços de grau 1":** trocar por "um truque e os feitiços de grau 1 da casa, dois deles de ferir, e escolhem mais um de cada na última lição (NN.6)".

## (b) Para o `GUIA_MUNDO.md` (até 450 bytes)

- **A MAGIA NOVA** (REGRAS NN): 42 feitiços; o CHEIO (`lancar seta cheia em X`); a combinação (molhado e raio, breu e fogo). A mesa só oferece o que faria algo: contar as ordens como estão. A ÚLTIMA LIÇÃO é a primeira pergunta do jogo (a letra a aplica). Lição de graça: `fala.py pede X ensina=F`. A mão de Treinado faz feitiço próprio, com nome (`tempero.py ver`). Quem ensina o quê: `leva_magia.py ver` (SÓ O MESTRE).

## (c) Para o `MUDANCAS.md` (duas linhas)

- **A segunda leva da magia (Dia 310, fora do jogo; o jogador: "já viu um RPG sem habilidade?"):** 42 feitiços novos na luta e na cena, a combinação dos elementos, o curto e o cheio, o feitiço do seu jeito com o nome que ele der, a última lição escolhida pela letra, a lição ganha na fala, a magia que se vê na rua e os escritos no tesouro; o mago que o jogador comanda não anda mais sozinho para o inimigo, o grau 5 com `preco=` passa, e a mesa só oferece o feitiço que faria alguma coisa.
- **O banco:** `provas_feiticos.py` (FE1 a FE17): cada frase conferida contra o que o feitiço faz, pela ordem e pelo comando; nada novo acima de +15 sozinho; a prata e a matéria não mudam; a luta sem magia nova sai igual, dado por dado.
