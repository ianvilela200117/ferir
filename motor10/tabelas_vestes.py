#!/usr/bin/env python3
"""tabelas_vestes.py — A ETAPA DA VARIEDADE, área 6: AS TABELAS DA VESTE (o desenho: projeto/etapa_variedade/areas/06_equipamentos.md; as contas: vestes.py).

As cinco perguntas (DESENHO §0):
  1. Que decisão nova? Que peça vestir para COMO vão lutar com você; chamar a voz agora ou guardá-la; falar baixo; trocar de roupa para o lugar.
  2. Quando é ruim? Cada essência cobra o `custa` dela (peça de parte de chefe ou de núcleo), a voz [g] racha a peça, e o que responde a cala.
  3. Quem mais quer? O guarda, o bandido, o rival e o morto usam as mesmas tabelas; o freguês pede pelo avesso (`pede`).
  4. Combina ou briga? Opostas no corpo descem um nível; o que some um golpe não se soma; o corte somado vai até metade.
  5. Que história nasce? A lei age uma vez por luta, por semana ou na vida da peça, e todos veem.
"""

# ---------- A VESTE: as 24 (literais do desenho 3.1) ----------
# VESTE[ess] = {1: sussurro, 2: voz, 3: lei, 'custa': o ruim que vale sempre, 'muda': o que o inimigo que já viu passa a fazer, 'pede': quem quer e como diz, 'salva': bool}
VESTE = {}
def _v(e, um, dois, tres, custa, muda, pede, salva=False): VESTE[e] = {1: um, 2: dois, 3: tres, 'custa': custa, 'muda': muda, 'pede': pede, 'salva': salva}
_v('fogo', 'quem o agarra leva um filete de 0,3 G por 2 rodadas (poe fogo; toca fogo)', 'o primeiro toque de fogo da luta fere inteiro; dali em diante filete de fogo não abre em você, e feitiço, frasco e sopro de fogo ferem metade',
   'fogo não o fere: cada toque devolve 2 de fôlego. Três por luta [g em cada um]; do quarto em diante, metade', 'brilha: não se esconde no escuro, e tiro contra você ali tem +2', 'não agarra; guarda o fogo e procura água', 'carvoeiro: "que a faísca não me coma o braço"')
_v('gelo', 'segunda ferida na MESMA parte não abre (o dano entra); fora da luta, a ferida não piora por andar, trabalhar ou por febre', 'quem o acerta de perto fica `lento` 1 turno, uma vez por rodada',
   '1/L o golpe que o derrubaria congela: fica com 1 de PV, age, e cai no fim da rodada SEGUINTE, a menos que uma cura o ponha acima de 10% do PV [g]', 'começa a luta com 1 de fôlego a menos; no calor, 2', 'bate de longe ou de haste; no que congelou, não bate mais: afasta-se e espera', 'velho soldado: "a perna abre toda vez no mesmo lugar"', True)
_v('raio', 'na 1ª rodada age antes de todos (dois assim: a iniciativa decide); não vale do lado surpreendido', 'quem o fere com arma de metal leva 10% do dano que fez, e `toca(raio)`; uma vez por atacante por rodada',
   '1/L `relampejo`, no seu turno, sem ação: joga outro turno logo a seguir [g]; custa 2 de fôlego, e na rodada seguinte você é o último', 'sob temporal, é o primeiro alvo de todo raio', 'troca por pau, osso ou pedra; espera você gastar o segundo turno', 'guarda de portão: "quem bate primeiro volta para casa"')
_v('terra', 'não é empurrado nem derrubado (bote, investida, rajada, vinha); a 1ª rodada na lama não o prende', 'terminou o turno anterior nesta mesma casa: a parte coberta mais fraca protege como a mais forte que você veste, até uma categoria acima; se são todas iguais, proteção × 1,2',
   '`fincar` (1 ação): `enraizado` por vontade até soltar (1 ação). Nada o move, agarrão não pega, e NINGUÉM cruza a sua casa, amigo ou inimigo (luta.barra) [g a cada um que tenta]', 'recuar e fugir custam 1 ação a mais; não nada', 'para de empurrar; dá a volta, atira, ou deixa você plantado e vai nos outros', 'carcereiro: "por aqui não passa ninguém"')
_v('vento', 'a armadura não cobra fôlego nenhum (`fol_rodada` dela = 0), nem no calor', 'anda 3 casas por ação de andar, e a lama não o segura',
   'tiro e feitiço mirado de longe ferem metade em você e não abrem ferida', 'empurrão o leva uma casa a mais; aparar tem −2', 'para de atirar e chega junto; empurra', 'mensageiro gordo: "quero placa, e quero correr"')
_v('peso', 'golpe que tiraria menos de 3% do seu PV máximo não tira nada, nem gasta a peça', 'quem o agarra, monta ou derruba leva 0,5 G por turno enquanto segura',
   'inimigo que começa o turno colado em você perde 1 de fôlego, e recuar de você lhe custa 1 ação a mais', 'cansaço de estrada em dobro; caiu, levantar custa 2 ações; na água, afunda', 'os fracos param de bater e chamam o forte; ninguém fica colado', 'leão de chácara: "de garoto com faca eu não sangro"')
_v('água', 'filete de fogo não abre em você (o golpe de fogo ainda fere)', 'quem o agarrou perde você na hora, sem teste e sem ação, e fica sem reação até o turno dele',
   '1/L `correr`, no seu turno, sem ação: o PRÓXIMO golpe que acertaria passa por você como por água [g]. Ninguém bateu até o seu turno seguinte: perdeu-se', 'raio o fere um quarto a mais; na seca, longe de água, cala', 'vê você amolecer e segura o golpe grande: manda o fraco primeiro', 'barqueiro: "o rio me pega pelo pulso"')
_v('sal', 'veneno pega 2 turnos depois; doença e febre só no segundo dia de contágio: dá tempo de sair ou beber', 'maldição que pegaria escorre: vai a quem estiver mais perto, a até 3 casas, amigo ou não; sem ninguém perto, pega [g]',
   'o PRIMEIRO golpe de cada morto em você não sai: ele hesita e perde a ação. Apavorar e amaldiçoar de morto não o pegam', 'cura rende um quarto a menos em você', 'o que amaldiçoa espera você ficar sozinho; o morto que manda põe outro à frente', 'viúva de coveiro: "a praga dele procura casa"')
_v('luz', 'disfarce, ilusão e peça que mente falham diante de você (o ouro de feirante, a fama falsa, a peça vestida de outra); na luta, vê o escondido a até 3 casas', 'no escuro, quem o ataca de perto fica `cego` 1 turno, uma vez por atacante na luta',
   'nunca está do lado surpreendido: age na 1ª rodada mesmo que os seus não; golpe pelas costas e bote não valem contra você', 'não se esconde, nunca; e mentir tem −2', 'traz luz própria ou ataca de dia; fala com outro da sua mesa', 'juiz de feira: "quero ver a cara por trás da cara"')
_v('sombra', 'no escuro ou de noite, a armadura não pesa no andar escondido, e +2 nele', 'tiro contra você tem −4 (fica a maior entre isto e a cobertura)',
   'no escuro, sem andar nem bater desde o turno passado: ninguém o escolhe por alvo; golpe de área ainda pega. Bateu, acabou até parar de novo', 'ao sol do meio-dia cala; gente honesta tem −2 na fala com você à noite', 'acende tocha, joga frasco de fogo na casa onde o viu sumir', 'caçador: "o cervo me vê antes de eu ver o cervo"')
_v('som', 'ouve o que vem: cada inimigo além do primeiro não tira nada da sua Defesa (sem flanco)', 'grito, medo e canto não o pegam, nem quem está colado em você',
   'devolve o grito: quem tentou o medo ou o canto testa contra ele, com o mesmo número [g]', 'soa quando anda: −4 em andar escondido, e o seu grupo não surpreende ninguém', 'para de cercar e vem um por vez; o que grita, cala', 'capitão velho: "eles vêm sempre pelo lado surdo"')
_v('silêncio', 'passo mudo, de dia ou de noite: quem só OUVE não sabe de você (porta, teia, sentinela de costas), e o grupo não anda no seu passo. Quem olha, vê', 'medo e brado não o alcançam, venham de grito, de corpo ou de chefe; nem o brado dos SEUS: bênção de voz e ordem gritada também não chegam',
   '1/L o primeiro feitiço de palavra, de grau 2 ou mais, que o tem entre os alvos NÃO ACONTECE: para ninguém, na área toda; a Mana dele se foi [g]', 'não chama por ajuda: caído, ninguém longe sabe; e −2 em negociar', 'gasta em você um feitiço barato antes do caro; manda bicho', 'criada de casa rica: "ninguém pode saber que eu desci"')
_v('vida', 'cada dia de repouso vale um dia e meio para todas as feridas; dormir devolve 1 de cansaço a mais', 'todo sangramento seu acaba no fim da rodada em que abriu',
   '1/L caído e não morto, no começo do seu turno levanta-se com 15% do PV, sem ação. Golpe no chão antes disso: não levanta [g]', 'pede água todo dia: um dia sem beber, sem sol ou sem sangue, e cala até ter', 'dá o golpe no chão: não deixa ninguém caído para trás', 'lavrador: "não posso ficar três semanas de cama na colheita"', True)
_v('podridão', 'bicho só o escolhe se não houver outro alvo ao alcance; o faminto morde assim mesmo', 'quem o fere com carne nua (garra, presa, punho) adoece: −2 em tudo e 1 de fôlego a menos até o fim da luta, e a febre segue na vida dele',
   '1/L a primeira ferida grave não abre: o dano entra, a ferida não [g]. Por 3 dias você fede: −4 na fala', 'comida na sua carga dura metade; ferido que dorme perto de você sara um dia depois', 'o bicho vai no seu cavalo; o homem vem de luva e haste', 'cocheiro: "o lobo escolhe sempre a minha boleia"')
_v('tempo', 'veneno, fogo e sangue pegam um turno depois; apagou, estancou ou bebeu antes, não pegam', '1/L o golpe que o atingiu volta atrás (`voltar`, na sua vez; ou ao cair, e aí gasta o salvamento do dia): o PV e a ferida voltam, e METADE desse dano cai três rodadas depois, sem ferida, se a luta ainda andar [g]',
   'uma vez na vida da peça, com a luta acabada e antes de fechá-la, `vestes.py amanhece IID`: a luta não aconteceu (2.7)', 'cobra depois: no dia seguinte a uma voz usada, um bloco a menos', 'acaba depressa: bate tudo antes da terceira rodada; ou enrola, para a conta chegar', 'mãe: "se eu tivesse saído um minuto depois"')
_v('sorte', '1/L o crítico contra você perde metade do dano, e só abre ferida se passar do limite do golpe comum (`T.FERIDA`)', 'uma vez por semana, o golpe que o derrubaria erra (dano zero) [g]',
   '1/L a desgraça cai no vizinho: o golpe que o derrubaria, ou o controle que o pegaria, vai a quem estiver mais perto, a até 2 casas, AMIGO OU NÃO; sem vizinho, é seu mesmo [g]', 'cada vez que ela o salva, o seu próximo crítico não é crítico', 'fica longe de você e manda o outro; os seus é que começam a se afastar', 'jogador: "três dedos à esquerda e eu não estava aqui"', True)
_v('passagem', 'preso por COISA (laço, teia, rede, vinha, grilhão) ou por abraço: no começo do seu turno está solto, uma casa para trás', '1/L o golpe que acertaria acha o ar: você surge 3 casas longe, para o lado que deixou dito (`sumir frente|trás`; sem dizer, trás). Com menos de 1/4 do PV, sai uma casa errada [g]. `reacoes.pode_saltar` antes',
   'uma noite a cada 28 dias, parede, porta ou cela não o prende: `vestes.py atravessa DESTINO`, sozinho, só com o que veste', 'a mão erra a distância: −1 em tiro e em prumo fino', 'crava espinho, segura pelo pé, cerca atrás de você', 'quem deve: "eu só preciso não estar"')
_v('espinho', 'quem bate de perto com arma curta ou com o corpo leva 8% do dano que fez; haste não leva', 'quem o agarra fica `preso` 2 turnos: não solta, não foge, e você bate nele com +2',
   'a casa à sua volta é difícil: entrar, sair ou passar colado em você custa 1 ação a mais e 0,2 G; os seus também pagam', 'vestir e tirar custa 2% do PV; quem o cura de perto leva 1 de dano', 'pega na haste; não agarra; contorna de longe', 'guarda de rico: "ninguém encosta no patrão"')
_v('vazio', 'feitiço contra você fere 15% menos, e +2 na Firmeza; poção e bênção em você também perdem 15%', '1/L engole a parte que lhe cabia de um feitiço (os outros da área levam a deles); o gole devolve 2 de Mana, ou 2 de durabilidade à peça [g]',
   'magia nenhuma o toca, nem a boa: cura, bênção, medo, dor, sono, salto de amigo. Poção vale metade', 'amuleto e foco seus rendem uma categoria a menos', 'o mago desiste de você e desaba o teto; o ferro passa a ser a resposta', 'carrasco de bruxo: "que ele fale o que quiser"')
_v('elo', 'bênção dura uma rodada a mais e poção rende um quarto a mais em você (no teto de cura do dia)', '`ligar NOME` (antes da luta, ou 1 ação; ele tem de aceitar): cada golpe num dos dois fere metade em cada; a ferida fica em quem o levou. Até 6 casas',
   'uma vez por luta, para o grupo: enquanto você está de pé, o primeiro dos seus que cairia fica com 1 de PV, e metade do que sobrou do golpe cai em você; gasta o SEU salvamento do dia [g]', 'quem caça magia o acha primeiro: +10% de encontro com esses', 'bate no mais fraco do par: fere os dois; derruba VOCÊ antes dos outros', 'irmão mais velho: "o que for dele, dá metade a mim"', True)
_v('veneno', 'veneno de categoria menor que a peça não pega; igual ou maior dura metade', 'golpe de perto que abre ferida ou sangue em você respinga: quem deu fica envenenado 2 turnos, mesmo de espada',
   'veneno em você cura o que tiraria, até o teto de cura do dia; beber o próprio frasco vale', 'comida feita pela sua mão adoece um em cada vinte que comem', 'bate de contusão ou de longe; não gasta frasco', 'provador de mesa: "bebo antes dele há nove anos"')
_v('sangue', 'só um sangramento corre por vez em você: o maior', 'ferido, não sente: medo não o abala e a pena das feridas não conta na luta. Depois dela, cada ferida aberta pede 2 dias a mais',
   '1/L abaixo de 1/4 do PV, o golpe que o derrubaria de uma vez deixa 1 de PV; o seguinte derruba [g]', 'sete dias sem luta e ele tira 5% do PV por dia até você sangrar por algum motivo', 'não gasta o golpe grande no fim: dois pequenos seguidos', 'veterano de cepo: "paro de doer e volto a prestar"', True)
_v('fome', '1/L come o primeiro dano, até 8% do seu PV máximo', 'come o primeiro veneno, o primeiro fogo e o primeiro sangramento da luta: não começam, e cada um devolve 2 de durabilidade à peça',
   'a arma que o fere perde o fio: −10% por golpe, até −50%, até alguém a amolar; garra e presa não', 'come uma ração a mais por dia; sem ela, 1 de durabilidade', 'abre com um golpe fraco, para o encher; bate com a arma ruim e guarda a boa', 'cobrador: "que gastem a espada em mim"')
_v('mente', 'medo, sono, encanto e confusão pegam um turno depois, e a tela diz "algo empurra a porta": dá para agir antes', '`ler NOME` (sem ação, um por rodada): você vê o que ele vai fazer neste turno, e tem +2 de Defesa contra isso. O robô lê o mais forte',
   'nada entra na sua cabeça sem licença, e você fica sabendo QUEM tentou, na luta e na conversa', 'guarda mágoa: depois de matar gente, a noite seguinte descansa metade', 'o esperto muda de plano depois de dito: a leitura vale na próxima', 'esposa de tabelião: "quero saber quem me faz mudar de ideia"')

# o que o código faz de outro jeito que o texto (a tela diz o que faz)
VESTE['mente'][1] = 'algo empurra a porta: +4 na Firmeza e na coragem contra medo, sono e encanto'
VESTE['elo'][1] = 'poção rende um quarto a mais em você (no teto de cura do dia)'
VESTE['silêncio'][2] = 'medo e brado não o alcançam (+8 na coragem e na Firmeza); nem o brado dos SEUS: bênção e amparo não chegam'
VESTE['passagem'][2] = '1/L o golpe que acertaria acha o ar: você sai 1 casa para o lado dito (`sumir`; sem dizer, trás), e dele só entra o que passar de 5% do seu PV [g]'
VESTE['sorte'][2] = '1/semana o golpe que o derrubaria erra por um dedo: ele fica com 1 de PV; a sua próxima sorte se gasta (o próximo crítico seu não é crítico) [g]'
VESTE['vento'][3] = 'tiro e feitiço mirado de longe ferem 12% menos em você e não abrem ferida'
VESTE['fome'][3] = 'a arma que o fere perde o fio: −4% por golpe, até −20%, até o fim da luta; garra e presa não'
VESTE['gelo'][1] = 'segunda ferida na MESMA parte não abre (o dano entra)'
VESTE['terra'][1] = 'não é empurrado nem derrubado, e a 1ª rodada na lama não o prende'
VESTE['luz'][3] = 'nunca está do lado surpreendido: age na 1ª rodada mesmo que os seus não; o bote não o derruba'
VESTE['passagem'][3] = 'uma noite a cada 28 dias, cela ou cativeiro não o prende: `vestes.py atravessa`. Sai sozinho, com o que veste: o que ficou na mão de quem o prendeu fica, e ele é procurado como quem foge'
VESTE['gelo'][2] = 'quem o acerta de perto fica de perna pesada (uma casa por vez) por 1 turno, uma vez por rodada'
VESTE['raio'][2] = 'quem o fere com arma de metal leva de volta 10% do dano que fez, uma vez por atacante por rodada; se estiver molhado, o raio corre'
VESTE['terra'][2] = 'terminou o turno anterior nesta mesma casa: a parte coberta mais fraca protege como a mais forte que você veste, até uma categoria acima; se são todas iguais, cada uma protege 15% a mais'
VESTE['terra'][3] = '`chamar fincar` (1 ação): os pés não saem da casa até você mandar (`chamar soltar o chão`, 1 ação). Nada o move, agarrão não pega, e NINGUÉM cruza a sua casa, amigo ou inimigo [g a cada um que tenta]'
VESTE['vento'][1] = 'a armadura não cobra fôlego nenhum, nem no calor'
VESTE['peso'][1] = 'golpe que tiraria menos de 3% do seu PV máximo não tira nada'
VESTE['peso'][2] = 'quem o agarra ou monta em você leva 0,5 G por turno enquanto segura'
VESTE['peso'][3] = 'inimigo que começa o turno colado em você perde 1 de fôlego, e ao recuar de você anda uma casa a menos'
VESTE['água'][3] = '1/L `chamar correr`, no seu turno, sem ação: o PRÓXIMO golpe que acertaria passa por você como por água [g]. Ninguém bateu até o seu turno seguinte: perdeu-se'
VESTE['raio'][3] = '1/L `chamar relampejo`, no seu turno, sem ação: joga outro turno logo a seguir [g]; custa 2 de fôlego, e na rodada seguinte você é o último'
VESTE['sal'][1] = 'veneno pega 2 turnos depois: dá tempo de beber o antídoto antes'
VESTE['sal'][3] = 'o PRIMEIRO golpe de cada morto em você não sai: ele hesita e perde o golpe. Medo e maldição que um morto lance em você não pegam'
VESTE['luz'][1] = 'na luta, vê quem se escondeu a até 3 casas'
VESTE['luz'][2] = 'no escuro, quem o ataca de perto não vê nada por 1 turno, uma vez por atacante na luta'
VESTE['sombra'][1] = 'no escuro ou de noite, +2 para andar escondido'
VESTE['sombra'][3] = 'no escuro, sem andar nem bater desde o turno passado: nenhum golpe nem tiro o escolhe enquanto houver outro ao alcance; feitiço e golpe de área ainda pegam. Bateu ou andou, acabou até parar de novo'
VESTE['som'][2] = '+8 na coragem, em você e em quem é dos seus e está colado em você'
VESTE['silêncio'][1] = 'passo mudo: +4 para andar escondido, de dia ou de noite'
VESTE['silêncio'][3] = '1/L o primeiro feitiço do outro lado, de grau 2 ou mais, lançado em você NÃO ACONTECE: para ninguém, na área toda; a Mana dele se foi [g]'
VESTE['podridão'][1] = 'bicho só o escolhe se não houver outro alvo ao alcance'
VESTE['podridão'][2] = 'quem o fere com carne nua (garra, presa, punho) adoece: −2 em tudo e 1 de fôlego a menos por turno, até o fim da luta'
VESTE['tempo'][1] = 'veneno, fogo e sangue pegam um turno depois; se você beber o antídoto antes, o veneno não pega'
VESTE['tempo'][2] = '1/L o golpe que o atingiu volta atrás (`chamar voltar`, na sua vez, sem ação; ou ao cair, e aí gasta o salvamento do dia): o PV e a ferida voltam, e METADE desse dano cai três rodadas depois, sem ferida, se a luta ainda andar [g]'
VESTE['sorte'][1] = '1/L o crítico contra você perde metade do dano, e só abre ferida se passar do limite do golpe comum'
VESTE['sorte'][2] = 'uma vez por semana, o golpe que o derrubaria erra por um dedo: ele fica com 1 de PV, e o próximo crítico seu não é crítico [g]'
VESTE['passagem'][2] = '1/L o golpe que acertaria acha o ar: você sai 1 casa para trás (`chamar sumir` troca o lado), e dele só entra o que passar de 5% do seu PV [g]'
VESTE['espinho'][2] = 'quem o agarra fica preso em você por 2 turnos: não larga, não foge, e você bate nele com +2'
VESTE['vazio'][1] = 'feitiço contra você fere 15% menos, e +2 na Firmeza; poção em você também perde 15%'
VESTE['vazio'][3] = 'feitiço contra você fere 40% menos, e cura e bênção de feitiço não chegam; contra medo, sono e dor de feitiço, +8 na Firmeza. Poção vale metade'
VESTE['elo'][2] = '`chamar ligar em NOME` (antes da luta, ou 1 ação; um dos seus): cada golpe num dos dois fere metade em cada; a ferida fica em quem o levou. Até 6 casas'
VESTE['veneno'][3] = 'veneno em você cura o que tiraria, até o teto de cura do dia'
VESTE['sangue'][2] = 'ferido, não sente: +8 na coragem, e o braço ferido não lhe tira a mira. Depois da luta, cada ferida aberta pede 2 dias a mais'
VESTE['mente'][2] = '`chamar ler em NOME` (sem ação, um por luta): você vê o que ele vai fazer agora, e ele o acerta com 2 a menos dali em diante'
VESTE['mente'][3] = 'nada entra fácil na sua cabeça: +8 na Firmeza e na coragem'

# o `custa`, como o código cobra (cada número é o da conta)
_CUSTA = {'fogo': 'brilha: no escuro, quem atira em você tem +2',
          'gelo': 'começa a luta com 1 de fôlego a menos; no calor, 2',
          'raio': 'sob temporal (chuva e vento), em cada rodada há 1 chance em 10 de o raio o achar: 8% do seu PV',
          'terra': 'pesa: você anda uma casa a menos por vez, nunca menos de 1',
          'vento': 'empurrão o leva uma casa a mais; aparar com a arma vale 2 a menos',
          'peso': 'cada noite que não é de repouso cansa 1; levantar do chão custa 2 ações',
          'água': 'o raio o fere um quarto a mais; com calor, cala',
          'sal': 'a cura rende um quarto a menos em você',
          'luz': 'alumia: 20 a menos para andar escondido; mentir, 2 a menos',
          'sombra': 'ao sol do meio-dia cala; à noite gente honesta tem 2 a menos na fala com você',
          'som': 'soa quando anda: 4 a menos para andar escondido, e o seu lado perde a surpresa',
          'silêncio': 'a roupa cala metade do que você diz: 2 a menos na fala',
          'vida': 'noite sem comida na carga custa 1 de cansaço; sem sol (masmorra), cala',
          'podridão': 'cada noite 1 de comida estraga na sua carga; cheira: 4 a menos na fala',
          'tempo': 'cobra depois: dormir no dia seguinte a uma voz usada custa 1 de cansaço',
          'sorte': 'cada vez que ela o salva, o seu próximo crítico não é crítico',
          'passagem': 'a mão erra a distância: 1 a menos no tiro e no prumo',
          'espinho': 'vestir custa 2% do PV; quem o cura de perto leva 1 de dano',
          'vazio': 'o seu amuleto rende uma categoria a menos',
          'elo': 'quem caça magia o acha mais: 10% a mais de encontro no ermo',
          'veneno': 'cada noite há 1 chance em 20 de o veneno passar à sua comida: 1 de cansaço',
          'sangue': 'sete dias sem luta: cada noite tira 5% do PV, até você lutar',
          'fome': 'come 1 de comida a mais por noite; sem comida, a peça perde 1 de durabilidade',
          'mente': 'guarda mágoa: depois de matar gente, a noite seguinte custa 2 de sono'}
for _e, _t in _CUSTA.items(): VESTE[_e]['custa'] = _t

# na tela não vai código nem sigla
_TROCA = (('[g em cada um]', '(a peça racha um pouco em cada um)'), ('1/L ', 'uma vez por luta, '), ('0,3 G', '30% do seu golpe'), ('0,5 G', 'metade do seu golpe'), ('0,2 G', '20% do seu golpe'), (' (poe fogo; toca fogo)', ''), (' (luta.barra)', ''),
          (' (2.7)', ''), ('vestes.py amanhece IID', 'python3 vestes.py amanhece PEÇA'), (' (`T.FERIDA`)', ''), (' [g]', ' (racha um pouco a peça)'), ('[g a cada um que tenta]', '(a peça racha a cada um que tenta)'))
VESTE['sorte'][3] = 'uma vez por luta, a desgraça cai no vizinho: o golpe que o derrubaria vai a quem estiver mais perto, a até 2 casas, AMIGO OU NÃO; sem vizinho, é seu mesmo [g]'
VESTE['espinho'][3] = 'a casa à sua volta é difícil: o inimigo colado anda uma casa a menos, e quem passa colado em você, amigo ou não, leva 20% do seu golpe'
for _e in VESTE:
    for _n in (1, 2, 3):
        for _a, _b in _TROCA: VESTE[_e][_n] = VESTE[_e][_n].replace(_a, _b)

# ---------- quem tem prazo: 'L' a luta · 'V' a vida da peça · número: dias ----------
VEZ = {'veste': {('gelo', 3): 'L', ('raio', 3): 'L', ('água', 3): 'L', ('silêncio', 3): 'L', ('vida', 3): 'L', ('podridão', 3): 'L', ('tempo', 2): 'L', ('tempo', 3): 'V', ('sorte', 1): 'L',
                 ('sorte', 2): 7, ('sorte', 3): 'L', ('passagem', 2): 'L', ('passagem', 3): 28, ('vazio', 2): 'L', ('elo', 3): 'L', ('sangue', 3): 'L', ('fome', 1): 'L'}}
VEZES = {('fogo', 3): 3}                    # três por luta, e depois a metade: não desce de nível, a própria regra muda
GASTA = {('fogo', 3), ('gelo', 3), ('raio', 3), ('terra', 3), ('água', 3), ('sal', 2), ('som', 3), ('silêncio', 3), ('vida', 3), ('podridão', 3), ('tempo', 2), ('sorte', 2), ('sorte', 3), ('passagem', 2), ('vazio', 2), ('elo', 3), ('sangue', 3)}
GOL = {2: .06, 3: .12}                      # o [g]: fração da durabilidade máxima (a armadura paga metade)

# ---------- os números das regras (um só lugar para a medida descer) ----------
NUM = dict(
    fogo_agarra=.3, fogo_folego=2, gelo_fica=1, gelo_cura=.10, raio_volta=.10, raio_folego=2, terra_par=1.15, peso_minimo=.03, peso_segura=.5,
    agua_raio=1.25, sal_cura=.75, sombra_tiro=4, vento_tiro=.12, tempo_volta=.5, tempo_depois=3, vazio_fere=.85, vazio_come=.4, vazio_firme=2, elo_pocao=1.25, elo_casas=6,
    espinho_fere=.08, espinho_passa=.2, veneno_dura=2, fome_come=.08, fome_fio=.04, fome_fio_teto=.20, fome_dur=2, vida_levanta=.15, sorte_vizinho=2, tempestade=.08, salto_casas=1, salto_teto=.05)

# ---------- o dia (fora da luta) ----------
DIA = dict(sangue_dias=7, sangue_pv=.05, vida_repouso=.5, tempo_cansa=1, mente_sono=2, fede_dias=3, salto_dias=28)
VIDA_DUNGEON = True

# o que a fala lê de quem veste (a parte 3 lê em vestes.VESTE_FALA): essência → (número, quando, frase)
VESTE_FALA = {'luz': (-2, 'mentira', 'a luz na roupa não deixa mentir bem'), 'sombra': (-2, 'noite', 'gente honesta desconfia de quem a luz não pega'),
              'silêncio': (-2, 'negocio', 'a roupa cala metade do que ele diz'), 'podridão': (-4, 'fede', 'cheira doce demais')}

# ---------- as ordens da veste: verbo → (essência, nível, alvos, custa ação) ----------
VERBOS = {
    'relampejo': dict(uso='veste', ess='raio', n=3, alvos=0, acao=0), 'fincar': dict(uso='veste', ess='terra', n=3, alvos=0, acao=1),
    'soltar o chão': dict(uso='veste', ess='terra', n=3, alvos=0, acao=1), 'correr': dict(uso='veste', ess='água', n=3, alvos=0, acao=0),
    'voltar': dict(uso='veste', ess='tempo', n=2, alvos=0, acao=0), 'sumir': dict(uso='veste', ess='passagem', n=2, alvos=0, acao=0),
    'ligar': dict(uso='veste', ess='elo', n=2, alvos=1, acao=1), 'ler': dict(uso='veste', ess='mente', n=2, alvos=1, acao=0)}

# a frase da parada do fim (tempo 3)
AMANHECE = 'a luta está no fim, e a peça de {n} ainda não contou o tempo: `python3 vestes.py amanhece {iid}` faz a luta não ter acontecido; a próxima ordem aceita o fim'
