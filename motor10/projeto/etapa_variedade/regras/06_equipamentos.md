# 06 · Equipamentos: as leis e a veste (vestes.py)

A peça com essência age em três níveis: Incomum e Rara dão o sussurro (1), Épica e Única a voz (2), Lendária para cima a lei (3). O nível de cima troca o de baixo; o de baixo só volta quando o de cima já se gastou. Peça que dorme (sintonia), quebrada ou coberta por capa não fala. A essência que responde cala a regra, nunca o defeito.

`[g]` na tela: a voz racha 6% da durabilidade máxima e a lei 12% (a armadura paga metade); a peça que não quebra cobra fôlego. Um salvamento por dia, contando o Imortal e o ferro. O que corta o golpe sem zerar não passa da metade dele. O que a roupa devolve num chefe vai até 8% do PV dele por rodada.

Sem a página da voz no nível da peça, `fala` responde a mesma frase em peça de qualquer nível, e nem `veste` nem `baixar` contam que há nível a baixar. Falar baixo: `python3 vestes.py fala IID baixo|alto` (fora da luta) ou `baixar ESSÊNCIA` (na luta: um nível abaixo até o fim dela; da rodada 2 em diante custa uma ação). Repetida, ou na que já fala no nível mais baixo, é recusada e nada cobra. `vestes.py veste` diz a quem tem a página quais ordens de `baixar` servem.

O que gasta a peça está numa tabela só (`GASTA`, `GASTA_FOCO`): o texto o diz, a tabela o lista e a luta o cobra, sempre os três. A veste de sorte 1 e a de fome 1 não gastam.

## A veste

### o fogo
1. quem o agarra leva um filete de 30% do seu golpe por 2 rodadas
2. o primeiro toque de fogo da luta fere inteiro; dali em diante filete de fogo não abre em você, e feitiço, frasco e sopro de fogo ferem metade
3. fogo não o fere: cada toque devolve 2 de fôlego. Três por luta (a peça racha um pouco em cada um); do quarto em diante, metade
- Cobra (só peça de parte de chefe ou de núcleo; matéria de nome cobra o defeito dela): brilha: no escuro, quem atira em você tem +2.
- Quem já viu: não agarra; guarda o fogo e procura água.

### o gelo
1. segunda ferida na MESMA parte não abre (o dano entra)
2. quem o acerta de perto fica de perna pesada (uma casa por vez) por 1 turno, uma vez por rodada
3. uma vez por luta, o golpe que o derrubaria congela: fica com 1 de PV, age, e cai no fim da rodada SEGUINTE, a menos que uma cura o ponha acima de 10% do PV (racha um pouco a peça)
- Cobra (só peça de parte de chefe ou de núcleo; matéria de nome cobra o defeito dela): começa a luta com 1 de fôlego a menos; no calor, 2.
- Quem já viu: bate de longe ou de haste; no que congelou, não bate mais: afasta-se e espera.

### o raio
1. na 1ª rodada age antes de todos (dois assim: a iniciativa decide); não vale do lado surpreendido
2. quem o fere com arma de metal leva de volta 10% do dano que fez, uma vez por atacante por rodada; se estiver molhado, o raio corre
3. uma vez por luta, `chamar relampejo`, no seu turno, sem ação: joga outro turno logo a seguir (racha um pouco a peça); custa 2 de fôlego, e na rodada seguinte você é o último
- Cobra (só peça de parte de chefe ou de núcleo; matéria de nome cobra o defeito dela): sob temporal (chuva e vento), em cada rodada há 1 chance em 10 de o raio o achar: 8% do seu PV.
- Quem já viu: troca por pau, osso ou pedra; espera você gastar o segundo turno.

### a terra
1. não é empurrado nem derrubado, e a 1ª rodada na lama não o prende
2. terminou o turno anterior nesta mesma casa: a parte coberta mais fraca protege como a mais forte que você veste, até uma categoria acima; se são todas iguais, cada uma protege 15% a mais
3. `chamar fincar` (1 ação): os pés não saem da casa até você mandar (`chamar soltar o chão`, 1 ação). Nada o move, agarrão não pega, e NINGUÉM cruza a sua casa, amigo ou inimigo (a peça racha a cada um que tenta)
- Cobra (só peça de parte de chefe ou de núcleo; matéria de nome cobra o defeito dela): pesa: você anda uma casa a menos por vez, nunca menos de 1.
- Quem já viu: para de empurrar; dá a volta, atira, ou deixa você plantado e vai nos outros.

### o vento
1. a armadura não cobra fôlego nenhum, nem no calor
2. anda 3 casas por ação de andar, e a lama não o segura
3. tiro e feitiço mirado de longe ferem 12% menos em você e não abrem ferida
- Cobra (só peça de parte de chefe ou de núcleo; matéria de nome cobra o defeito dela): empurrão o leva uma casa a mais; aparar com a arma vale 2 a menos.
- Quem já viu: para de atirar e chega junto; empurra.

### o peso
1. golpe que tiraria menos de 3% do seu PV máximo não tira nada
2. quem o agarra ou monta em você leva metade do seu golpe por turno enquanto segura
3. inimigo que começa o turno colado em você perde 1 de fôlego, e ao recuar de você anda uma casa a menos
- Cobra (só peça de parte de chefe ou de núcleo; matéria de nome cobra o defeito dela): cada noite que não é de repouso cansa 1; levantar do chão custa 2 ações.
- Quem já viu: os fracos param de bater e chamam o forte; ninguém fica colado.

### a água
1. filete de fogo não abre em você (o golpe de fogo ainda fere)
2. quem o agarrou perde você na hora, sem teste e sem ação, e fica sem reação até o turno dele
3. uma vez por luta, `chamar correr`, no seu turno, sem ação: o PRÓXIMO golpe que acertaria passa por você como por água (racha um pouco a peça). Ninguém bateu até o seu turno seguinte: perdeu-se
- Cobra (só peça de parte de chefe ou de núcleo; matéria de nome cobra o defeito dela): o raio o fere um quarto a mais; com calor, cala.
- Quem já viu: vê você amolecer e segura o golpe grande: manda o fraco primeiro.

### o sal
1. veneno pega 2 turnos depois: dá tempo de beber o antídoto antes
2. maldição que pegaria escorre: vai a quem estiver mais perto, a até 3 casas, amigo ou não; sem ninguém perto, pega (racha um pouco a peça)
3. o PRIMEIRO golpe de cada morto em você não sai: ele hesita e perde o golpe. Medo e maldição que um morto lance em você não pegam
- Cobra (só peça de parte de chefe ou de núcleo; matéria de nome cobra o defeito dela): a cura rende um quarto a menos em você.
- Quem já viu: o que amaldiçoa espera você ficar sozinho; o morto que manda põe outro à frente.

### a luz
1. na luta, vê quem se escondeu a até 3 casas
2. no escuro, quem o ataca de perto não vê nada por 1 turno, uma vez por atacante na luta
3. nunca está do lado surpreendido: age na 1ª rodada mesmo que os seus não; o bote não o derruba
- Cobra (só peça de parte de chefe ou de núcleo; matéria de nome cobra o defeito dela): alumia: 20 a menos para andar escondido; mentir, 2 a menos.
- Quem já viu: traz luz própria ou ataca de dia; fala com outro da sua mesa.

### a sombra
1. no escuro ou de noite, +2 para andar escondido
2. tiro contra você tem −4 (fica a maior entre isto e a cobertura)
3. no escuro, sem andar nem bater desde o turno passado: nenhum golpe nem tiro o escolhe enquanto houver outro ao alcance; feitiço e golpe de área ainda pegam. Bateu ou andou, acabou até parar de novo
- Cobra (só peça de parte de chefe ou de núcleo; matéria de nome cobra o defeito dela): ao sol do meio-dia cala; à noite gente honesta tem 2 a menos na fala com você.
- Quem já viu: acende tocha, joga frasco de fogo na casa onde o viu sumir.

### o som
1. ouve o que vem: cada inimigo além do primeiro não tira nada da sua Defesa (sem flanco)
2. +8 na coragem, em você e em quem é dos seus e está colado em você
3. devolve o grito: quem tentou o medo ou o canto testa contra ele, com o mesmo número (racha um pouco a peça)
- Cobra (só peça de parte de chefe ou de núcleo; matéria de nome cobra o defeito dela): soa quando anda: 4 a menos para andar escondido, e o seu lado perde a surpresa.
- Quem já viu: para de cercar e vem um por vez; o que grita, cala.

### o silêncio
1. passo mudo: +4 para andar escondido, de dia ou de noite
2. medo e brado não o alcançam (+8 na coragem e na Firmeza); nem o brado dos SEUS: bênção e amparo não chegam
3. uma vez por luta, o primeiro feitiço do outro lado, de grau 2 ou mais, lançado em você NÃO ACONTECE: para ninguém, na área toda; a Mana dele se foi (racha um pouco a peça)
- Cobra (só peça de parte de chefe ou de núcleo; matéria de nome cobra o defeito dela): a roupa cala metade do que você diz: 2 a menos na fala.
- Quem já viu: gasta em você um feitiço barato antes do caro; manda bicho.

### a vida
1. cada dia de repouso vale um dia e meio para todas as feridas; dormir devolve 1 de cansaço a mais
2. todo sangramento seu acaba no fim da rodada em que abriu
3. uma vez por luta, caído e não morto, no começo do seu turno levanta-se com 15% do PV, sem ação. Golpe no chão antes disso: não levanta (racha um pouco a peça)
- Cobra (só peça de parte de chefe ou de núcleo; matéria de nome cobra o defeito dela): noite sem comida na carga custa 1 de cansaço; sem sol (masmorra), cala.
- Quem já viu: dá o golpe no chão: não deixa ninguém caído para trás.

### a podridão
1. bicho só o escolhe se não houver outro alvo ao alcance
2. quem o fere com carne nua (garra, presa, punho) adoece: −2 em tudo e 1 de fôlego a menos por turno, até o fim da luta
3. uma vez por luta, a primeira ferida grave não abre: o dano entra, a ferida não (racha um pouco a peça). Por 3 dias você fede: −4 na fala
- Cobra (só peça de parte de chefe ou de núcleo; matéria de nome cobra o defeito dela): cada noite 1 de comida estraga na sua carga; cheira: 4 a menos na fala.
- Quem já viu: o bicho vai no seu cavalo; o homem vem de luva e haste.

### o tempo
1. veneno, fogo e sangue pegam um turno depois; se você beber o antídoto antes, o veneno não pega
2. uma vez por luta, o golpe que o atingiu volta atrás (`chamar voltar`, na sua vez, sem ação; ou ao cair, e aí gasta o salvamento do dia): o PV e a ferida voltam, e METADE desse dano cai três rodadas depois, sem ferida, se a luta ainda andar (racha um pouco a peça)
3. uma vez na vida da peça, com a luta acabada e antes de fechá-la, `python3 vestes.py amanhece PEÇA`: a luta não aconteceu
- Cobra (só peça de parte de chefe ou de núcleo; matéria de nome cobra o defeito dela): cobra depois: dormir no dia seguinte a uma voz usada custa 1 de cansaço.
- Quem já viu: acaba depressa: bate tudo antes da terceira rodada; ou enrola, para a conta chegar.

### a sorte
1. uma vez por luta, o crítico contra você perde metade do dano, e só abre ferida se passar do limite do golpe comum
2. uma vez por semana, o golpe que o derrubaria erra por um dedo: ele fica com 1 de PV, e o próximo crítico seu não é crítico (racha um pouco a peça)
3. uma vez por luta, a desgraça cai no vizinho: o golpe que o derrubaria vai a quem estiver mais perto, a até 2 casas, AMIGO OU NÃO; sem vizinho, é seu mesmo (racha um pouco a peça)
- Cobra (só peça de parte de chefe ou de núcleo; matéria de nome cobra o defeito dela): cada vez que ela o salva, o seu próximo crítico não é crítico.
- Quem já viu: fica longe de você e manda o outro; os seus é que começam a se afastar.

### a passagem
1. preso por COISA (laço, teia, rede, vinha, grilhão) ou por abraço: no começo do seu turno está solto, uma casa para trás
2. uma vez por luta, o golpe que acertaria acha o ar: você sai 1 casa para trás (`chamar sumir` troca o lado), e dele só entra o que passar de 5% do seu PV (racha um pouco a peça)
3. uma noite a cada 28 dias, cela ou cativeiro não o prende: `vestes.py atravessa`. Sai sozinho, com o que veste: o que ficou na mão de quem o prendeu fica, e ele é procurado como quem foge
- Cobra (só peça de parte de chefe ou de núcleo; matéria de nome cobra o defeito dela): a mão erra a distância: 1 a menos no tiro e no prumo.
- Quem já viu: crava espinho, segura pelo pé, cerca atrás de você.

### o espinho
1. quem bate de perto com arma curta ou com o corpo leva 8% do dano que fez; haste não leva
2. quem o agarra fica preso em você por 2 turnos: não larga, não foge, e você bate nele com +2
3. a casa à sua volta é difícil: o inimigo colado anda uma casa a menos, e quem passa colado em você, amigo ou não, leva 20% do seu golpe
- Cobra (só peça de parte de chefe ou de núcleo; matéria de nome cobra o defeito dela): vestir custa 2% do PV; quem o cura de perto leva 1 de dano.
- Quem já viu: pega na haste; não agarra; contorna de longe.

### o vazio
1. feitiço contra você fere 15% menos, e +2 na Firmeza; poção em você também perde 15%
2. uma vez por luta, engole a parte que lhe cabia de um feitiço (os outros da área levam a deles); o gole devolve 2 de Mana, ou 2 de durabilidade à peça (racha um pouco a peça)
3. feitiço contra você fere 40% menos, e cura e bênção de feitiço não chegam; contra medo, sono e dor de feitiço, +8 na Firmeza. Poção vale metade (o desenho dava feitiço nenhum; medido em mago contra mago, dava +45 pontos de vitória; com 40% dá +10, 600 duelos, metade de cada lado; o teto da Lendária é 15)
- Cobra (só peça de parte de chefe ou de núcleo; matéria de nome cobra o defeito dela): o seu amuleto rende uma categoria a menos.
- Quem já viu: o mago desiste de você e desaba o teto; o ferro passa a ser a resposta.

### o elo
1. poção rende um quarto a mais em você (no teto de cura do dia)
2. `chamar ligar em NOME` (antes da luta, ou 1 ação; um dos seus): cada golpe num dos dois fere metade em cada; a ferida fica em quem o levou. Até 6 casas
3. uma vez por luta, para o grupo: enquanto você está de pé, o primeiro dos seus que cairia fica com 1 de PV, e metade do que sobrou do golpe cai em você; gasta o SEU salvamento do dia (racha um pouco a peça)
- Cobra (só peça de parte de chefe ou de núcleo; matéria de nome cobra o defeito dela): quem caça magia o acha mais: 10% a mais de encontro no ermo.
- Quem já viu: bate no mais fraco do par: fere os dois; derruba VOCÊ antes dos outros.

### o veneno
1. veneno de categoria menor que a peça não pega; igual ou maior dura metade
2. golpe de perto que abre ferida ou sangue em você respinga: quem deu fica envenenado 2 turnos, mesmo de espada
3. veneno em você cura o que tiraria, até o teto de cura do dia
- Cobra (só peça de parte de chefe ou de núcleo; matéria de nome cobra o defeito dela): cada noite há 1 chance em 20 de o veneno passar à sua comida: 1 de cansaço.
- Quem já viu: bate de contusão ou de longe; não gasta frasco.

### o sangue
1. só um sangramento corre por vez em você: o maior
2. ferido, não sente: +8 na coragem, e o braço ferido não lhe tira a mira. Depois da luta, cada ferida aberta pede 2 dias a mais
3. uma vez por luta, abaixo de 1/4 do PV, o golpe que o derrubaria de uma vez deixa 1 de PV; o seguinte derruba (racha um pouco a peça)
- Cobra (só peça de parte de chefe ou de núcleo; matéria de nome cobra o defeito dela): sete dias sem luta: cada noite tira 5% do PV, até você lutar.
- Quem já viu: não gasta o golpe grande no fim: dois pequenos seguidos.

### a fome
1. uma vez por luta, come o primeiro dano, até 8% do seu PV máximo
2. come o primeiro veneno, o primeiro fogo e o primeiro sangramento da luta: não começam, e cada um devolve 2 de durabilidade à peça
3. a arma que o fere perde o fio: −4% por golpe, até −20%, até o fim da luta; garra e presa não
- Cobra (só peça de parte de chefe ou de núcleo; matéria de nome cobra o defeito dela): come 1 de comida a mais por noite; sem comida, a peça perde 1 de durabilidade.
- Quem já viu: abre com um golpe fraco, para o encher; bate com a arma ruim e guarda a boa.

### a mente
1. algo empurra a porta: +4 na Firmeza e na coragem contra medo, sono e encanto
2. `chamar ler em NOME` (sem ação, um por luta): você vê o que ele vai fazer agora, e ele o acerta com 2 a menos dali em diante
3. nada entra fácil na sua cabeça: +8 na Firmeza e na coragem
- Cobra (só peça de parte de chefe ou de núcleo; matéria de nome cobra o defeito dela): guarda mágoa: depois de matar gente, a noite seguinte custa 2 de sono.
- Quem já viu: o esperto muda de plano depois de dito: a leitura vale na próxima.

## O que o código faz do `custa`, com o número

| essência | o que acontece |
|---|---|
| fogo | tiro contra ele no escuro +2 (a tela diz o número) |
| gelo | começa a luta com 1 de fôlego a menos (2 no calor) |
| raio | em temporal, 1 em 10 por rodada: 8% do PV |
| terra | em todo passo, avance ou recue, anda 1 casa a menos (nunca menos de 1); a tela diz |
| vento | aparar vale 2 a menos; empurrão leva uma casa a mais |
| peso | levantar custa 2 ações; +1 cansaço por bloco de esforço |
| água | raio fere um quarto a mais |
| sal | cura rende um quarto a menos |
| sombra | cala ao meio-dia |
| luz | andar escondido −20; na fala, mentira −2 |
| som | a surpresa do lado dele se perde; andar escondido −4 |
| silêncio | −2 em negociar |
| vida | cala na masmorra; dia sem comida: +1 cansaço |
| podridão | come uma ração a mais por dia |
| tempo | no dia seguinte a um uso guardado na peça: +1 cansaço |
| sorte | o próximo crítico seu depois de salvo não é crítico |
| passagem | −1 em tiro e em prumo (a tela diz o número) |
| espinho | vestir tira 2% do PV; quem o cura colado leva 1 |
| vazio | o amuleto rende uma categoria a menos |
| elo | +10% na chance de encontro |
| veneno | ao dormir, 1 em 20: +1 cansaço |
| sangue | 7 dias sem luta: 5% do PV por dia |
| fome | uma ração a mais por dia (sem comida, 1 de durabilidade) |
| mente | depois de matar gente, +2 de sono na noite seguinte |

## Amanhecer

Com a luta perdida ou ganha e ainda não fechada, a peça de tempo de nível 3 para a luta e diz o comando: `python3 vestes.py amanhece PEÇA`. A caça, a estrada ou a masmorra voltam ao encontro; a peça fica muda para sempre; as páginas do que se viu ficam. A ordem seguinte na luta aceita o fim. Não vale em duelo.

## A escolha do alvo

Uma conta só, nesta ordem: quem a sombra 3 esconde sai da lista; o bicho larga quem veste podridão 1; a gente que já viu a voz agir foge dela (o tiro larga o vento 3, o braço curto larga o espinho 1, o fraco larga o peso 1). Cada passo só tira alguém se sobrar outro ao alcance. O golpe livre não escolhe: cai em quem se descobriu. A sombra pede um turno sem andar nem bater, e quem luta colado bate com a ação que sobra: ela serve a quem cura, lança ou espera longe.

## O verbo que não responde

A ordem confere antes do turno e recusa sem mexer em nada. Se a cena muda entre a ordem e a vez, nada se gasta e a ação volta a quem o jogador comanda.

## Os outros comandos

`vestes.py veste` (o que veste, o que se sabe e o que cobra) · `vestes.py atravessa` (sai da cela ou do cativeiro, a cada 28 dias: sem `sim`, diz o que fica para trás; com `sim`, sai sem dado, e paga o que paga quem foge: na cela, o que não vai no corpo e a prata ficam na portaria, e o nome entra na lista dos procurados; no cativeiro, quem foi preso junto fica e não esquece, e a casa o procura). A tela da cela e a do cativeiro dizem `vestes.py atravessa` a quem tem a página, quando o comando a aceitaria. A detenção de grau 1 não tem parede: dela se sai por `reinos.py solta`. O que não se sabe aparece como "?" com o sinal da essência; a página se escreve depois de ver agir.

## O que a tela oferece

Toda ordem sai escrita com o nome de quem serve agora, e se digita como está. Sem a página: "a peça (o foco) puxa para FULANO" e uma recusa só; o que não serve agora não aparece. A ordem que não gasta ação sai escrita com o feitiço que vai junto (`suspender` e `lancar seta em FULANO sempre`), para quem luta de longe não passar o turno parado: digitam-se as duas; a que vale para o próximo feitiço leva um que lhe serve, e sem nenhum não se oferece. Cada ordem vai sozinha: com qualquer coisa a mais atrás (outro feitiço, um nome que ela não leva), é recusada inteira e nada muda. O feitiço que o lugar calado, o vazio, o foco ou a roupa do amigo não deixariam sair cai em "não agora" com o porquê, e a ordem é recusada antes do turno. A voz que o jogador já tem no caderno diz-se curta na luta. Antes da rodada 1 nada põe gente na fila nem move ninguém (o relampejo, a troca de casa, os coros de vento, som e tempo). A armadura da entrada nasce com o talhe do corpo do dono.

## O mundo

Quem não é comandado usa as mesmas regras e as ordens da veste. Na entrada, até três pessoas passam a ter uma peça que responde e até três herdam um conjunto de três peças. Um em cada três pedidos de gente pede uma essência vestida e paga um quarto a mais, do bolso de quem pede, a quem CUMPRE vestido do que se pediu; a tela diz quanto.
