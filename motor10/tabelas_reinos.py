"""tabelas_reinos.py — MOTOR 10, A ETAPA DA VARIEDADE: AS TERRAS DE FORA (área 12; a conta: reinos.py; o desenho: projeto/etapa_variedade/areas/12_reinos.md).
Sem segredo: o que reino, cidade e gente escondem está em tabelas_segredo.REINOS (SÓ O MESTRE). Onde aqui se diz "?", a tela diz "?".

AS CINCO PERGUNTAS. O que se faz de diferente: escolher o que mostrar num portão, a quem dever, em que moeda guardar, onde passar o inverno e de que lado da porta ficar. Quando é ruim: tom alto traz dever, a
dívida protege e chama serviço, prego demais prende, papel assinado cai em mão ruim, e todo favor de reino traz junto o inimigo dele. Quem mais quer: as quatro casas de Belogar, os Ouvidores, os bancos e os rivais
jogam com a mesma conta. Combina e briga: com as essências vazio, silêncio, passagem e fogo (as leis), com o núcleo e com o nome na lâmina. Que história conta: a de um ferreiro que podia parar uma guerra e tinha
uma conta vencida.
O DEFEITO E A RESPOSTA de cada coisa estão no código que a faz: a runa ouve e fecha a loja com o dono fora; a colheita pode vir pela metade; o dono do penhor volta; a brasa morre na chuva; a sopa traz o sonho."""

# ---------- os quatro registros (o que muda com o jogo mora em mundo.fora: cofre, sabido, acordou, coroa)
FORA = {}
FORA['r_orvalia'] = dict(nome='Orvália', gent='orvaliano', lado='sul', borda='castro_branco', coroa='a Mesa dos Doze', essencias=('elo','água'), cara='ao sul, onde a magia é lei: quem não lança não vota, e toda porta tem runa', governo='doze regentes, eleitos só por quem tem tom de canto; a cadeira dura até a pessoa perder o tom', queria='os mudos de Lume de Baixo, que são sete em cada dez e não têm voto', povo={'elfo':.12,'gnomo':.08,'pequenino':.05,'anão':.01}, pop=31000, orgulho='ninguém morre de febre em Orvália', vergonha='a fila dos que não ouviram nada aos sete anos', crenca='A Primeira Fala: o mundo foi dito em voz alta, e cada um nasce com um resto dela. O mudo é a pausa entre duas palavras: precisa existir, e ninguém o escuta. Reza-se em Sete Torres; seis se visitam, e a Sétima só se nomeia de olhos fechados',
  costume='cumprimenta-se abaixando a cabeça para quem tem mais tom; nunca se chama alguém duas vezes pelo nome; à mesa, o de menos tom serve', festa=dict(k='noite_muda', nome='a Noite Muda', quando='a última noite do outono', regra='ninguém fala nem lança até o sol nascer, e os mudos mandam na cidade: nesse dia o tom de todos conta 0 na fala, e o pedido feito por gesto a um regente é ouvido'), comida='caldo claro de raiz e pão com furo no meio, por onde se sopra o nome de quem vai comer', fala={'estrangeiro':-1,'anão':-2,'mago':3,'ferreiro':-1}, trata={'estrangeiro':'mudo até provar o contrário','anão':'"pedra não canta"','mago':'tapete e perguntas','ferreiro':'mão útil, entrada dos fundos: o ferro não ouve'}, moeda='claro', compra={'sal':1.3,'erva:1':1.3,'erva:2':1.3,'metal:0':1.1}, vende={'poções':.8,'água benta':.7,'remédio':.75,'pano':.9}, falta='sal e braço',
  mentira='"nunca pedimos nada a ninguém"', sabido=[])
FORA['r_quitania'] = dict(nome='Quitânia', gent='quitano', lado='leste', borda='ermida_verde', coroa='a Casa-Mãe', essencias=('tempo','sangue'), cara='a leste, onde nada se rouba e tudo se deve: ninguém passa fome, e ninguém é livre', governo='três casas de banco e um livro; os contratos do Estado saem assinados pelo Primeiro Credor, cargo que passa sem festa e sem retrato', queria='a Casa Trigal, que tem o pão e quer o livro', povo={'pequenino':.10,'gnomo':.06,'anão':.05,'meio-orc':.05,'elfo':.01}, pop=44000, orgulho='em Quitânia ninguém dorme na rua: a rua também é de alguém', vergonha='criança que já nasce com nó no pulso', crenca='O Grande Livro: todo vivo deve uma morte, e quem a paga fecha a conta. O caixão é carregado pelos credores; quanto mais gente carregando, mais respeitado o morto',
  costume='nunca se diz "de graça" (é ofensa); presente se recebe com um nó no cordão; quem recusa dever um favor está dizendo que não quer ver o outro de novo', festa=dict(k='a_queima', nome='a Queima', quando='o primeiro dia do ano', regra='cada cidade sorteia UM cordão e o queima na praça: a maior dívida dele some. Quem está na cidade nesse dia, com nó no cordão, entra no sorteio: 1 chance em 30'), comida='carne de panela dividida em partes contadas, e vinho anotado a giz na parede', fala={'estrangeiro':0,'anão':2,'mago':-1,'ferreiro':3}, trata={'estrangeiro':'bem, assim que dever alguma coisa','anão':'vive mais, paga mais','mago':'com contrato, linha por linha','ferreiro':'como mina: a mão dele tem preço, e há quem a queira comprar inteira'},
  moeda='letra', compra={'metal:1':1.2,'metal:2':1.2,'ferramenta':1.3}, vende={'comida':.75,'pano':.75,'lenha':.9,'couro:0':.85}, falta='metal e forja', mentira='"a Casa-Mãe nunca deveu nada a ninguém"', sabido=[])
FORA['r_grundar'] = dict(nome='Grundar', gent='grundarano', lado='norte', borda='pinhal_do_ferro', coroa='Hurdum, o Rei do Malho', essencias=('som', 'vazio'), pop=20900, cara='debaixo da serra, os anões: a melhor forja do mundo, uma porta que fecha no inverno, e uma forja mais funda, trancada "por respeito"', governo='o rei é ferreiro. No dia 183 do ano (o primeiro do outono) põe na praça uma peça feita por ele, e três mestres batem. Se partir, o malho passa a quem fizer uma que aguente. No resto do ano manda a Bancada, um mestre por cidade', queria='a Fornalha do Meio, que quer a Porta aberta o ano inteiro', povo={'anão': .82, 'gnomo': .09, 'humano': .06, 'meio-orc': .03}, orgulho='nenhuma obra de Grundar se desmanchou sozinha', vergonha='?', mentira='?',
  crenca='A Primeira Batida: o mundo é obra, e alguém o fez bem. Não rezam, trabalham. Morto não tem túmulo: a melhor peça dele vai para a parede e o nome para o Livro de Pedra', costume='antes de comer diz-se quem fez a faca; não se dá ferro de presente a ferreiro (é dizer que ele não sabe); o maior elogio é "aguenta"; peça de mestre morto volta à família dele, se ela pedir',
  festa=dict(k='prova_do_rei', nome='a Prova do Rei', quando='dia 183 do ano', regra='só nesse dia a forja comum para, e qualquer um pode levar peça ao Toque de graça'), comida='pão de cogumelo, queijo de cabra da neve, cerveja preta', trata=dict(estrangeiro='conta-se na entrada e na saída', anão='"de quem você é filho?", e depois "quem lhe ensinou?"', mago='ninguém liga, desde que não ajude na obra', ferreiro='pedem para ver a mão, não a peça'), fala={'estrangeiro': -3, 'anão': 3, 'ferreiro': 3, 'nobre': -3}, moeda='prego', compra={'comida': 1.6, 'madeira': 1.5, 'carvão': 1.4, 'pano': 1.4, 'couro': 1.2, 'sal': 1.3}, vende={'metal': .8, 'ferramenta': .8, 'osso': .9}, falta='pão, lenha e gente moça', sabido=[])
FORA['r_mares'] = dict(nome='As Sete Marés', gent='da maré', lado='oeste', borda='penha_das_rosas', coroa='a Mesa das Marés', essencias=('sal', 'água'), pop=16500, cara='sete portos sem rei: ninguém pergunta de onde você veio, e ninguém garante o que vendeu', governo='uma cadeira por porto. A cada 28 dias a maré grande troca quem preside (o da vez) e a lei da vez. O que se quer que dure, vota-se de novo', queria='ninguém confessa que queria mandar', povo={'humano': .58, 'pequenino': .14, 'meio-orc': .10, 'gnomo': .07, 'elfo': .07, 'anão': .04}, orgulho='nunca se ajoelharam', vergonha='?', mentira='?', crenca='O mar tem dona, e não se diz o nome: "Ela". O que Ela dá é de quem acha. À mesa, um prato vazio para quem não voltou; em toda maré, sino, para o perdido achar a costa',
  costume='trato se fecha com a mão molhada de sal; não se assobia a bordo; "de onde você é?" responde-se "do mar"; quem é tirado da água não deve nada a quem o tirou', festa=dict(k='luzes', nome='a Noite das Luzes na Água', quando='dia 182 do ano, o último do verão', regra='cada luz é um nome dito em voz alta; nessa noite pode-se perguntar por um perdido, e quem sabe responde'), comida='peixe seco, caldo de concha, aguardente de alga', trata=dict(estrangeiro='cama primeiro, preço depois', anão='"faz prego?"', mago='bem-vindo, sem fogo', ferreiro='pagam adiantado para não o ver partir'), fala={'estrangeiro': 2, 'ferreiro': 3, 'nobre': -6}, moeda='furada', compra={'metal': 1.3, 'ferramenta': 1.3, 'madeira': 1.35, 'lenha': 1.3, 'carvão': 1.2}, vende={'sal': .7, 'pano': .8, 'remédio': .85, 'comida': .9}, falta='ferro, carvalho, e quem confie neles', sabido=[])
APELIDO = {'belogar':'r_hoje','magos':'r_orvalia','magia':'r_orvalia','divida':'r_quitania','dívida':'r_quitania','serra':'r_grundar','portos':'r_mares'}

# a história que cada um conta de si (a versão deles)
HISTORIA = {
 'r_orvalia': (
  '655: sete mestres descem para o sul, cansados do que a guerra dos Irmãos deixou, e erguem a primeira Torre.',
  '721: enquanto Valelado fecha a fenda em Várzea da Névoa, a Mesa proíbe a estrada do norte: chamam Belogar de a Terra Surda.',
  '802: a lei do voto: só escolhe quem lança.',
  '948: gente da coroa partida pede abrigo; entra quem lança, e o resto volta.',
  '1090: a lei da corda, depois que uma lâmina calou um regente na Sala.',
  '1196: a primeira parada dos vidreiros. Desde a Noite da Maré, mandam Ouvidores ao norte: a Terra Surda ouviu.',
 ),
 'r_quitania': (
  'Diz ser mais velha que a primeira coroa de Vale do Corvo, e que tem o recibo.',
  '560: as quatro casas fazem um livro só.',
  '704: os últimos parentes dos Falaroz chegam sem nada, e são os primeiros a penhorar o nome.',
  '874: compra o trigo de dois lados de uma guerra que não é dela.',
  '1097: acaba com a cela e a forca no mesmo dia: "preso não paga".',
  '1184: os Penaforte pagam tudo e saem do livro; o reino se pergunta até hoje se foi vitória ou castigo.',
 ),
 'r_grundar': (
  'Já cavavam quando os homens tiveram a primeira coroa (393). Rei, só em 431: ficou com o malho quem ficou de pé por último.',
  'Depois que Maskia, um deles, quebrou o cerco de Pedra Verde (514), venderam ferro aos homens. Foram os anos gordos.',
  'A forja mais funda foi trancada. A linha do Livro que diz quando está raspada. Quem pergunta ouve: "por respeito".',
  'Em 961 Marelão expulsou os orcs da serra. Os homens cantam. Os anões contam para onde os orcs foram: para baixo. A guerra dos Corredores durou 19 invernos.',
  'Em 980 a Porta fechou. Por dois séculos só saiu quem jurava calar o caminho. É por isso que, em Belogar, "os anões" nunca têm terra na história.',
  'Taskin (1206) e Drastum (1211) ficaram famosos lá fora. Em 1212 a Porta voltou a abrir nos meses quentes: "se cantam os nossos, alguém tem de ir ouvir".',
 ),
 'r_mares': (
  'O primeiro ano que lembram é 529: a coroa de Souto Alto tinha se partido (524), e a gente que fugia das casas chegou ao fim do rio.',
  'Em 704 caíram os Falaroz, em Várzea da Névoa. Três barcos desceram o rio com quem sobrou. Foz da Penha nasceu deles; quem vinha dentro, não se pergunta.',
  'Em 740 a peste levou um terço de Penha das Rosas. Belogar diz que veio do mar; os portos dizem que desceu o rio. A estrada virou mato, e o reino desaprendeu o mar.',
  'Em 958, nove anos depois de Belogar se coroar, sete portos penduraram sete sinos e juraram: nenhum rei.',
  'Em 1124, na guerra do Trigo, venderam pão aos dois lados. Penha das Rosas, saqueada, não esqueceu.',
  'Em 1141 a barra de Marulho fechou por areia. A Mesa continua com sete cadeiras.',
 ),
}
PORQUE_CALADO = 'em Belogar os livros têm folhas do leste cortadas à faca, e os velhos dizem que falar de Quitânia dá azar no negócio. Do sul, quem ia não voltava, ou voltava falando baixo.'

# ---------- as cidades: 26, e a que não se visita. pop é o número que cada reino declara: copiar, não recalcular
CIDADES = {
 'altafonte': dict(reino='r_orvalia', nome='Altafonte', tipo='cidade', pop=5200, coroa=True, cheiro='pedra lavada', orgulho='a Sala do Tom: o chão acende conforme quem fala', problema='a água das fontes baixa um dedo por verão', dono='a secretária que escreve a pauta dos Doze',
   bairros=('os Degraus', 'o Pátio dos Que Esperam'), so_aqui='Pedir à Mesa: uma vez por estação, quem tem tom de canto (ou tom de fala e sete curas dadas) fala diante dos Doze. Ouvido, uma lei do reino dorme para ele por 90 dias'),
 'runal': dict(reino='r_orvalia', nome='Runal', tipo='cidade', pop=3100, cheiro='lacre quente', orgulho='nenhuma tranca arrombada em cem anos', problema='há portas que não abrem mais para o dono', dono='a guilda dos porteiros',
   bairros=('Rua das Soleiras', 'Porta Velha'), so_aqui='a runa de soleira: 120 de prata e 4 de Mana põem ouvido na porta da oficina dele. O próximo roubo falha; mas freguês sem feitiço não entra sozinho, e com o dono fora ela não vende'),
 'vau_do_eco': dict(reino='r_orvalia', nome='Vau do Eco', tipo='cidade', pop=1900, cheiro='chuva que não veio', orgulho='a ponte que repete o que se diz nela', problema='a Torre está fechada, "de luto"; numa casa o truque falha, na do lado sai dobrado', dono='o hospedeiro da ponte, que ouve tudo duas vezes',
   bairros=('a Ponte', 'as Casas Dobradas'), so_aqui='o truque dobrado: na luta, aqui, feitiço de grau 0 e 1 rola um dado ao sair. No 1, não sai (a Mana fica); no 6, fere em dobro, ou a Mana volta. Vale para todos'),
 'lume_de_baixo': dict(reino='r_orvalia', nome='Lume de Baixo', tipo='cidade', pop=6400, cheiro='carvão e vidro', orgulho='toda lâmpada do reino nasceu aqui', problema='os vidreiros pararam duas vezes este ano, e na segunda a guarda atirou', dono='Bartolo Cinzel, que não tem cargo nenhum',
   bairros=('os Fornos', 'Rua Sem Placa'), so_aqui='acender claro apagado: 2 de prata cada, até 20 por semana, só os que ele deixou apagar. E ferreiro mudo tem fornalha boa'),
 'pomar_dos_sete': dict(reino='r_orvalia', nome='Pomar dos Sete', tipo='vila', pop=900, cheiro='maçã guardada', orgulho='os melhores curandeiros que há', problema='famílias somem na véspera da prova dos sete anos', dono='as mestras do dormitório',
   bairros=('o Pomar', 'a Casa da Fila'), so_aqui='estudo pago com lembrança: um feitiço de grau 1 ou 2 em dois terços do tempo e sem prata, em troca de uma lembrança forte dele. A pessoa lembrada vira estranha por 90 dias'),
 'barra_branca': dict(reino='r_orvalia', nome='Barra Branca', tipo='vila', pop=1300, cheiro='maré e cal', orgulho='o cais que não para nem no temporal', problema='o sal é contado grão a grão, e a conta não fecha', dono='o fiscal do sal',
   bairros=('o Cais', 'as Salinas de Fora'), so_aqui='a porta de trás: por 60 de prata um barqueiro põe a carga do outro lado sem revista. 15 em 100, o fiscal espera na praia'),
 'mealha': dict(reino='r_quitania', nome='Mealha', tipo='cidade', pop=7800, coroa=True, cheiro='cera e pó', orgulho='o Muro: o cordão de cada vivo do reino, pendurado', problema='o Muro está cheio, e já se pendura um por cima do outro', dono='o arquivista-mor, que sabe onde cada um está',
   bairros=('o Muro', 'Rua dos Fiadores'), so_aqui='ler o Muro: 10 de prata e um nome, e se sabe a quem ele deve e quanto'),
 'penhor_da_ribeira': dict(reino='r_quitania', nome='Penhor da Ribeira', tipo='cidade', pop=3600, cheiro='latão e roupa velha', orgulho='"aqui se acha tudo o que alguém amou"', problema='há mais penhor do que gente para comprar', dono='as três viúvas do leilão',
   bairros=('a Feira do Prazo', 'Beco das Alianças'), so_aqui='peça de prazo vencido: até três por semana, com o nome do antigo dono, a 70% do preço. O dono pode aparecer'),
 'trigais': dict(reino='r_quitania', nome='Trigais', tipo='cidade', pop=4100, cheiro='palha', orgulho='nenhum ano de fome desde que há livro', problema='três colheitas já vendidas adiante, e a quarta nasce rala', dono='Ilduara Trigal',
   bairros=('os Silos', 'o Rossio das Enxadas'), so_aqui='colheita comprada em pé: 100 de prata hoje, 180 de comida em 60 dias, posta onde ele disser. Seca ou guerra no caminho entrega metade'),
 'dois_fiadores': dict(reino='r_quitania', nome='Dois Fiadores', tipo='cidade', pop=2200, cheiro='rio e tinta', orgulho='a ponte com duas portas: uma só abre se a outra pagar', problema='gente fugida da guerra das casas chega sem nada e assina o que lhe põem na frente', dono='a mesa de letras',
   bairros=('a Ponte Dobrada', 'o Pátio dos Recém-Devidos'), so_aqui='a mesa de letras: escrever letra de obra, pedir emprestado com penhor, trocar papel'),
 'vila_quite': dict(reino='r_quitania', nome='Vila Quite', tipo='vila', pop=160, cheiro='jardim', orgulho='todo mundo aqui pagou tudo', problema='não nasce criança há onze anos', dono='Aldonça Penaforte',
   bairros=('uma rua só, com muro',), so_aqui='refúgio: cobrador, desafeto e guarda de Quitânia não entram. Só dorme ali quem não deve nada a ninguém do reino'),
 'juramento': dict(reino='r_quitania', nome='Juramento', tipo='vila', pop=1100, cheiro='incenso e tinta', orgulho='contrato feito aqui nunca foi quebrado em silêncio', problema='um juiz sumiu com o livro de um ano inteiro', dono='as escrivãs',
   bairros=('a Casa das Duas Penas', 'o Adro'), so_aqui='a jura de linho: um fio de linho-de-jura e 30 de prata sobre um acordo entre dois que se ouvem. Quem o quebra perde um quarto do fôlego por 14 dias, e a notícia corre'),
 'porta_da_neve': dict(reino='r_grundar', nome='Porta da Neve', tipo='cidade', pop=1300, cheiro='lã molhada, sebo, vento', orgulho='a porta nunca foi tomada', problema='todo inverno alguém fica do lado de fora', dono='Hargia, a porteira',
   bairros=('o Lado de Fora', 'a Garganta', 'o Quente'), so_aqui='a contagem: 1 prego e um nome. Passou por aqui? Quando, com quem, saiu?'),
 'bigorna_velha': dict(reino='r_grundar', nome='Bigorna Velha', tipo='cidade', pop=9000, coroa=True, cheiro='ferro quente; martelo em três turnos', orgulho='a única forja mestra aberta', problema='mais mestre do que aprendiz: bigorna parada por falta de mão', dono='a Bancada, quando o rei demora a responder',
   bairros=('os Três Turnos', 'a Praça do Toque', 'o Poço dos Sinos'), so_aqui='a forja mestra, e o Toque com três mestres'),
 'fornalha_do_meio': dict(reino='r_grundar', nome='Fornalha do Meio', tipo='cidade', pop=3200, cheiro='carvão; um ronco no pé', orgulho='o fogo não apaga desde 611', problema='falta carvão: compram a mata dos vizinhos, e a mata acaba', dono='Kreldia, mestra do fogo',
   bairros=('os Foles', 'a Rua Morna'), so_aqui='levar a brasa: 6 pregos, e uma panela com o fogo de 611. Come 1 de carvão por dia, e a chuva sem capa a apaga. Na oficina onde ele a puser, o fogo é de mestre por 28 dias'),
 'candeia': dict(reino='r_grundar', nome='Candeia', tipo='cidade', pop=2900, cheiro='terra úmida, azeite', orgulho='é quem dá de comer a todos', problema='mofo branco nas hortas; as hortelãs querem cadeira na Bancada', dono='as hortelãs',
   bairros=('as Hortas', 'o Salão das Panelas'), so_aqui='a sopa de três dias: uma vez por lua, 7 dias sem que o primeiro bloco pesado do dia canse. No sétimo, sonha-se com quem mais magoou'),
 'poco_do_eco': dict(reino='r_grundar', nome='Poço do Eco', tipo='vila', pop=1100, cheiro='água pingando; fala-se baixo', orgulho='ouvido que acha qualquer veio', problema='o eco devolve batida que ninguém deu', dono='os escutadores',
   bairros=('a Boca', 'o Banco dos Surdos'), so_aqui='escutar a peça: 3 pregos, e o poço diz em voz alta o que ela esconde. Quem estiver perto também ouve'),
 'livro_de_pedra': dict(reino='r_grundar', nome='Livro de Pedra', tipo='vila', pop=800, cheiro='pó de pedra, vela', orgulho='cada nome e cada obra, na parede', problema='falta parede: discute-se que nome velho tapar', dono='os cortadores de letra',
   bairros=('a Parede Velha', 'a Parede Nova'), so_aqui='procurar um nome: 1 prego. De um ferreiro ou de uma peça: quem fez, com quem aprendeu, a melhor obra'),
 'escoria': dict(reino='r_grundar', nome='Escória', tipo='vila', pop=2600, cheiro='fumaça ruim, sopa, música', orgulho='fazer coisa boa do que os outros jogam fora', problema='tosse; e ali vive quem teve o nome raspado', dono='ninguém, e funciona',
   bairros=('o Monte', 'a Rua Sem Letra'), so_aqui='refundir: desfaz uma peça e devolve toda a matéria dela. A peça e a história acabam'),
 'foz_da_penha': dict(reino='r_mares', nome='Foz da Penha', tipo='cidade', pop=1200, cheiro='lodo doce, corda molhada', orgulho='barco de fundo chato, que sobe qualquer rio', problema='o rio está raso, e na estrada Belogar cobra', dono='Sabina da Foz',
   bairros=('os Varais', 'o Cais do Sino', 'a Rua de Cima'), so_aqui='subir o rio: se choveu nos últimos três dias, um barco o leva com até 60 de carga a Penha das Rosas ou a Várzea da Névoa, sem estrada e sem bando. 3 furadas'),
 'barra_grande': dict(reino='r_mares', nome='Barra Grande', tipo='cidade', pop=6200, coroa=True, cheiro='peixe, piche, cem línguas', orgulho='a Mesa e o maior molhe da costa', problema='a areia entra dois palmos por ano; navio fundo já não encosta', dono='quem draga o canal',
   bairros=('o Molhe', 'as Sete Cadeiras', 'o Areal'), so_aqui='falar à Mesa: 10 furadas de aguardente e uma fala difícil, na semana antes da maré grande, para escolher a próxima lei da vez entre duas'),
 'sal_branco': dict(reino='r_mares', nome='Sal Branco', tipo='cidade', pop=2600, cheiro='vento seco; branco que cega', orgulho='o dinheiro dos portos sai do chão deles', problema='quem raspa o sal cega aos trinta, e parou de raspar', dono='as Irmãs do Sal, há três semanas sem acordo',
   bairros=('os Quadros', 'a Rua dos Olhos'), so_aqui='prensar: o sal vira furada'),
 'cordame': dict(reino='r_mares', nome='Cordame', tipo='cidade', pop=2700, cheiro='serragem, breu', orgulho='o navio daqui volta', problema='acabou o carvalho; falta prego de ferro', dono='a Companhia da Corda',
   bairros=('o Estaleiro', 'a Rua do Breu'), so_aqui='prego de navio: uma vez por semana, 10 de metal Comum e 4 blocos de bancada por 9 furadas'),
 'porto_manco': dict(reino='r_mares', nome='Porto Manco', tipo='vila', pop=1100, cheiro='vinagre, unguento, risada', orgulho='ninguém é deixado na água', problema='metade perdeu mão ou perna', dono='Nessico, o dos ganchos',
   bairros=('a Enfermaria', 'o Beco dos Ganchos'), so_aqui='Nessico costura: ferida grave vira leve em 3 dias. Não cobra prata: fica-se devendo uma mão de aço'),
 'lanterna': dict(reino='r_mares', nome='Lanterna', tipo='vila', pop=1400, cheiro='óleo de peixe; à noite, nada aceso no chão', orgulho='o farol se vê a um dia de mar', problema='o óleo encareceu, e a luz falha uma noite em nove', dono='a Lanterna Apagada',
   bairros=('o Farol', 'o Chão Escuro'), so_aqui='a Feira sem Lanterna, na noite da maré grande'),
 'marulho': dict(reino='r_mares', nome='Marulho', tipo='vila', pop=0, visita=False, cheiro='?', orgulho='?', problema='a barra fechou por areia em 1141', dono='?', bairros=(), so_aqui='pedir passagem dá sempre: "Para Marulho? Maré ruim."'),
}

ACORDA = {
 'vau_do_eco':    dict(tipo='cidade', reino='r_orvalia', em='em Vau do Eco', pop=1900, guarda=16, resiste=5, oficina=2, preparo={'fogo':1,'bigorna':1}, botica=3, runas=3, santuario=2, povos={'elfo':.14,'gnomo':.08,'pequenino':.05}, gente=('capitão','guarda','taverneiro','mago','encantador','curandeiro','mercador','mercador','ferreiro','aprendiz','ancião')),
 'dois_fiadores': dict(tipo='cidade', reino='r_quitania', em='em Dois Fiadores', pop=2200, guarda=20, resiste=5, oficina=2, preparo={'fogo':2,'bigorna':1}, botica=1, runas=1, santuario=1, povos={'pequenino':.12,'gnomo':.06,'anão':.06,'meio-orc':.06}, gente=('capitão','guarda','escriba','escriba','mercador','mercador','taverneiro','curandeiro','ferreiro','ladino','criança')),
 'porta_da_neve': dict(tipo='cidade', reino='r_grundar', em='em Porta da Neve', pop=1300, guarda=30, resiste=8, oficina=3, preparo={'fogo': 3, 'bigorna': 3}, botica=1, runas=1, santuario=0, povos={'anão': .75, 'gnomo': .07, 'meio-orc': .03}, gente=('hargia', 'ferreiro', 'ferreiro', 'mercador', 'mercador', 'taverneiro', 'curandeiro', 'guarda', 'aprendiz', 'ancião')),
 'foz_da_penha':  dict(tipo='cidade', reino='r_mares', em='em Foz da Penha', pop=1200, guarda=10, resiste=4, oficina=2, preparo={'fogo': 1, 'bigorna': 1}, botica=2, runas=1, santuario=1, povos={'pequenino': .16, 'meio-orc': .10, 'elfo': .07, 'gnomo': .05, 'anão': .02}, gente=('sabina', 'mercador', 'mercador', 'taverneiro', 'curandeiro', 'ladino', 'pescador', 'pescador', 'ferreiro', 'bardo')),
}
CAMINHO = {'r_orvalia': [('vau_do_eco','runal',4),('runal','altafonte',3),('altafonte','lume_de_baixo',3),('altafonte','pomar_dos_sete',5),('lume_de_baixo','barra_branca',4)], 'r_quitania': [('dois_fiadores','penhor_da_ribeira',3),('penhor_da_ribeira','mealha',4),('mealha','trigais',3),('mealha','juramento',3),('trigais','vila_quite',5)], 'r_grundar': [('porta_da_neve','bigorna_velha',6),('bigorna_velha','fornalha_do_meio',4),('bigorna_velha','candeia',3),('candeia','poco_do_eco',3),('bigorna_velha','livro_de_pedra',2),('fornalha_do_meio','escoria',3)]}

# ---------- a gente de peso (13): entra à mão, com a cidade dela. "?" é "?" na tela
GENTE = {
 'isaura_serenal': dict(nome='Isaura Serenal', onde='altafonte', papel='mago', povo='humano', idade=71, nivel=34, casa='Serenal', tom=4, quem='a primeira cadeira da Mesa; curou meio reino', quer='morrer na cadeira',
   teme='o silêncio num salão cheio', deve='?', fala='frases curtas, e olha para a moça antes da última', nunca='deixa doente na porta'),
 'bartolo_cinzel': dict(nome='Bartolo Cinzel', onde='lume_de_baixo', papel='mestre de guilda', povo='humano', idade=44, nivel=16, tom=0, quem='mestre vidreiro; quando ele para, o reino fica no escuro', quer='um voto por forno',
   teme='que atirem de novo por causa dele', deve='a nove viúvas', fala='por gesto e por bilhete riscado em vidro; ri alto', nunca='manda outro fazer o que não faz'),
 'severo_luzarte': dict(nome='Severo Luzarte', onde='altafonte', papel='capitão', povo='humano', idade=52, nivel=29, casa='Luzarte', tom=3, quem='o Portador da Corda: caça o metal que apaga magia', quer='saber quem fez a faca que matou o filho',
   teme='dormir', deve='nada, e diz isso', fala='pergunta o que já sabe; agradece a resposta', nunca='enforca sem ouvir'),
 'aldonca_penaforte': dict(nome='Aldonça Penaforte', onde='vila_quite', papel='nobre', povo='humano', idade=63, nivel=20, casa='Penaforte', quem='"a Quite": a única rica do reino que não deve a ninguém; anda com quarenta guardas', quer='que a neta herde só o nome',
   teme='um favor', deve='nada', fala='paga uma moeda por pergunta que faz, e cobra uma por resposta', nunca='aceita presente'),
 'gualter_mealheiro': dict(nome='Gualter Mealheiro', onde='mealha', papel='mercador', povo='humano', idade=39, nivel=25, casa='Mealheiro', quem='o Bom Cobrador: nunca levantou a voz, e sabe o dia dos anos do filho de cada devedor', quer='fechar a conta mais velha do livro',
   teme='a porta que abre fácil', deve='à Casa-Mãe, desde que nasceu', fala='manso, com o nome da pessoa em cada frase', nunca='tira a ferramenta de quem trabalha'),
 'ilduara_trigal': dict(nome='Ilduara Trigal', onde='trigais', papel='senhor', povo='humano', idade=47, nivel=22, casa='Trigal', quem='a senhora do pão; empresta barato a quem a Casa-Mãe recusa', quer='ver o livro por dentro',
   teme='um verão seco', deve='três colheitas', fala='faz a conta em voz alta e erra a favor do outro', nunca='deixa um dos seus com fome'),
 'hurdum': dict(nome='Hurdum', onde='bigorna_velha', papel='senhor', povo='anão', idade=71, nivel=28, casa='Malho de Cima', forja=8, quem='o rei do malho, há 31 anos no trono', quer='passar o malho sem vergonha',
   teme='o dia 183', deve='uma resposta à Bancada', fala='pouco, olhando a mão dos outros', nunca='mente no Livro de Pedra'),
 'kreldia': dict(nome='Kreldia', onde='fornalha_do_meio', papel='ferreiro', povo='anão', idade=48, nivel=21, casa='Fogo do Meio', forja=7, quem='mestra do fogo da Fornalha do Meio', quer='carvão e porta aberta',
   teme='o fogo de 611 morrer na mão dela', deve='lenha a Pinhal do Ferro', fala='tudo é medida: "isso dura dois invernos"', nunca='deixa gente no frio por política'),
 'ulgrek': dict(nome='Ulgrek', onde='candeia', papel='ancião', povo='anão', idade=88, nivel=19, casa='Ouvido Fino', forja=6, quem='guarda do Terceiro Sino', quer='que ninguém pergunte',
   teme='?', deve='silêncio a um morto', fala='surdo de um lado; responde a outra pergunta', nunca='bate em quem desce chorando'),
 'hargia': dict(nome='Hargia', onde='porta_da_neve', papel='capitão', povo='anão', idade=41, nivel=20, casa='Malho de Cima', quem='porteira da Porta da Neve', quer='que o número da entrada bata com o da saída',
   teme='fechar com alguém fora, de novo', deve='um inverno a uma família', fala='conta tudo em voz alta', nunca='atrasa a hora de fechar'),
 'tiberio': dict(nome='Tibério Raso', onde='barra_grande', papel='senhor', povo='humano', idade=58, nivel=18, casa='os que já foram da vez', quem='o da vez na Mesa das Marés', quer='dragar o canal antes de morrer',
   teme='?', deve='a seis cadeiras', fala='alegre, muda de assunto, sabe o nome dos filhos de todos', nunca='manda matar (manda calar)'),
 'sabina': dict(nome='Sabina da Foz', onde='foz_da_penha', papel='mercador', povo='humano', idade=39, nivel=17, casa='a Foz', quem='mestra dos barcos da Foz', quer='que o rio encha',
   teme='?', deve='a quem a tirou da água', fala='educada demais para quem diz ter nascido num barco', nunca='deixa passageiro no caminho'),
 'nessico': dict(nome='Nessico', onde='porto_manco', papel='curandeiro', povo='pequenino', idade=44, nivel=15, casa='Porto Manco', quem='o cirurgião de Porto Manco', quer='uma mão de aço que feche',
   teme='só ter valor enquanto faz falta', deve='a perna, a um ferreiro que fugiu', fala='piada no meio da dor; mede o pulso de quem ouve', nunca='cobra de quem perdeu a mão ontem'),
}
REINO_CALA = {'r_quitania': ('jogo','penhor','comprado'), 'r_mares': ('de_noite','do_bando','outro_nome','fugido','peca_alheia'), 'r_orvalia': ('dom','descrente'), 'r_grundar': ('nao_le',)}

# ---------- Belogar: aqui só entra o que falta dizer (o resto já está nas tabelas do motor)
BELOGAR = dict(nome='Belogar', gent='belogarense', lado='aqui', coroa='a coroa de Belogar', moeda='corvo', cara='a terra de cá: ferro, madeira e trigo, e uma cadeira com dois donos',
    costume='a arma dorme amarrada à cinta na mesa do senhor; desamarrar é falar sério', vergonha='os livros têm folhas cortadas à faca, e ninguém diz por ordem de quem',
    vende_diz='ferro, madeira, trigo', falta='sal no inverno, remédio e quem guarde a estrada', permite='vender núcleo, calar magia, rezar a quem quiser, dever e ir embora',
    cidades={'vale_do_corvo': dict(orgulho='a feira que nunca fechou', problema='dois selos, duas filas de imposto'),
             'varzea_da_nevoa': dict(orgulho='dá o troco certo no escuro, e ainda diz "um lobo" por dez', problema='a horda na porta e o rio às costas'),
             'ribeira_da_nevoa': dict(orgulho='o ferro de Fuma', problema='vende a quem pagar antes, e gente de longe já mandou perguntar')})

# ---------- as casas, os malhos e as companhias
CASAS = {
 'r_orvalia': (('Serenal', 'a cura; três cadeiras'), ('Luzarte', 'a lei; duas cadeiras'), ('Doravante', 'as portas e as runas; duas cadeiras')),
 'r_quitania': (('a Casa-Mãe', 'o livro'), ('Trigal', 'o pão'), ('Mealheiro', 'a cobrança'), ('Penaforte', 'já foi a quarta, e pagou para sair')),
 'r_grundar': (('Malho de Cima', 'o do rei'), ('Fogo do Meio', 'quer lenha de Belogar e a Porta aberta'), ('Ouvido Fino', 'guarda os veios, e não diz tudo o que ouve'), ('Sem-Letra', 'os raspados: "não é malho", dizem todos; tem marca, tem lei e paga melhor')),
 'r_mares': (('a Corda', 'paga adiantado, cobra em dobro'), ('as Irmãs do Sal', 'em greve por água, óculos e um dia de folga'), ('a Lanterna Apagada', 'contrabando; nunca traiu freguês, e diz isso demais'), ('os que já foram da vez', 'não mandam em nada, e nada se faz sem perguntar a eles')),
}

PONTE_DE = {'r_orvalia': 'portela', 'r_quitania': 'fiado', 'r_grundar': 'batente', 'r_mares': 'barra'}      # o lugar que a parte da vida ergue
PRIMEIRA = {'r_orvalia': 'vau_do_eco', 'r_quitania': 'dois_fiadores', 'r_grundar': 'porta_da_neve', 'r_mares': 'foz_da_penha'}      # a cidade que acorda primeiro
for _k, _c in CIDADES.items(): _c['id'] = _k; _c.setdefault('visita', True); _c.setdefault('coroa', False)
CID = CIDADES
PADRAO = {'cidade': dict(resiste=5, oficina=2, botica=2, runas=1, santuario=1, n=9), 'vila': dict(resiste=3, oficina=1, botica=1, runas=0, santuario=1, n=6)}      # guarda: pop // 110
POR_CIMA = {'bigorna_velha': dict(oficina=4, preparo={'fogo': 4, 'bigorna': 4}), 'lume_de_baixo': dict(oficina=3, preparo={'fogo': 3, 'bigorna': 2}), 'runal': dict(runas=3), 'pomar_dos_sete': dict(botica=3)}
COFRE = 2500                                                # com quanto nasce o cofre de cada reino de fora


def nasce(cid):
    """tudo o que o lugar da cidade precisa ao acordar: dict(id, nome, tipo, em, reino, coroa, pop, guarda, resiste, oficina, preparo, botica, runas, santuario, povos, gente). `gente`: papéis e ids de GENTE, na ordem"""
    c = CID[cid]; r = c['reino']; a = ACORDA.get(cid); p = PADRAO[c['tipo']]
    base = dict(id=cid, nome=c['nome'], tipo=c['tipo'], em=f"em {c['nome']}", reino=r, pop=c['pop'], **({'coroa': r} if c['coroa'] else {}))
    if a: base.update({k: a[k] for k in ('guarda', 'resiste', 'oficina', 'preparo', 'botica', 'runas', 'santuario', 'povos')}); lista = list(a['gente'])
    else:
        base.update(guarda=c['pop'] // 110, **{k: p[k] for k in ('resiste', 'oficina', 'botica', 'runas', 'santuario')}, preparo={'fogo': p['oficina'], 'bigorna': p['oficina']}, povos={k: v for k, v in FORA[r]['povo'].items() if k != 'humano'})
        if r == 'r_grundar': base['santuario'] = 0
        base.update(POR_CIMA.get(cid, {})); lista = [x for x in ACORDA[PRIMEIRA[r]]['gente'] if x not in GENTE][:p['n']]
    base['gente'] = tuple(dict.fromkeys([k for k, g in GENTE.items() if g['onde'] == cid])) + tuple(x for x in lista if x not in GENTE)
    return base


def vizinhas(cid):
    """[(cidade, blocos)] pelo CAMINHO do reino (nas Marés vai-se de barco: a lista é vazia)"""
    return [(b if a == cid else a, n) for a, b, n in CAMINHO.get(CID[cid]['reino'], ()) if cid in (a, b)]


# ---------- a comida, a festa e o que a tela diz do que ainda não se sabe
SINAL = {'r_orvalia': 'dizem que ao sul se paga pão com luz', 'r_quitania': 'dizem que a leste ninguém rouba', 'r_grundar': 'dizem que é debaixo da serra', 'r_mares': 'o troco tem gosto de sal'}
CHEGA = {'r_orvalia': 'Aqui se abaixa a cabeça para quem tem mais tom, e ninguém é chamado duas vezes pelo nome.', 'r_quitania': 'Aqui ninguém diz "de graça", e presente se recebe com um nó no cordão.',
         'r_grundar': 'Aqui se conta quem entra e quem sai, e antes de comer se diz quem fez a faca.', 'r_mares': 'Aqui trato se fecha com a mão molhada de sal, e "de onde você é?" se responde "do mar".'}

# ---------- as páginas do caderno (o texto que ele lê depois de descobrir)
PAGINA = {
 ('r_orvalia', None): 'Orvália, ao sul: a magia é lei. Quem não lança não vota, e se paga pão com conta de vidro que brilha', ('r_quitania', None): 'Quitânia, a leste: nada se rouba e tudo se deve. Compram dívida de vila inteira, "sem pressa"',
 ('r_grundar', None): 'Grundar, ao norte, debaixo da serra: os anões. Dão de troco um prego com sinete, e não explicam', ('r_mares', None): 'As Sete Marés, a oeste: sete portos sem rei. O sal deles vem com lacre',
 ('r_orvalia', 'moeda'): 'o claro: conta de vidro com luz dentro. Inteiro por 40 dias, metade até 80; depois, só vidro. Gasta-se logo', ('r_quitania', 'moeda'): 'a letra de casa: papel com três nós de fio. Vale o crédito de quem a assinou; se a casa quebra, é papel',
 ('r_grundar', 'moeda'): 'o prego: aço com o sinete de quem bateu. É trabalho prometido; quem o tem na mão pode cobrar', ('r_mares', 'moeda'): 'a furada: disco de sal prensado num cordão. Derrete na chuva',
 ('r_orvalia', 'tom'): 'o tom: o feitiço que se mostra na vela da ponte diz quem o ouve em Orvália. Mostrar cura traz dever: não se nega nem se cobra', ('r_orvalia', 'ponte'): 'a Portela das Velas: acende-se a vela com um feitiço, ou leva-se fita cinza no braço',
 ('r_quitania', 'nos'): 'o cordão: cada nó no pulso é uma dívida. Credor não deixa morrer quem lhe deve', ('r_quitania', 'letra'): 'a letra de obra: prata hoje por uma peça que se forja quando o papel voltar, na mão de quem estiver com ele', ('r_quitania', 'ponte'): 'a Ponte do Fiado: entrar é de graça; sair custa',
 ('r_grundar', 'prego'): 'bate-se o próprio prego: vale um bloco de trabalho dele, e um dia alguém o traz de volta', ('r_grundar', 'toque'): 'o Toque: três mestres batem na peça, uma vez na vida dela. Se aguenta, vale mais; se não, racha ali', ('r_grundar', 'porta'): 'a Porta fecha no Dia 274 do ano e abre no primeiro do ano novo. Quem está dentro fica',
 ('r_grundar', 'ponte'): 'o Batente da Serra: bate-se na bigorna da porta, e olham a mão', ('r_mares', 'ponte'): 'a Barra da Maré Seca: só se passa na maré baixa. O nome não se pergunta, e é vendido no mesmo dia',
 ('r_mares', 'furada'): 'com sal se prensa furada; furada quebrada volta a ser sal', ('r_mares', 'vez'): 'a lei da vez: a cada maré grande o sino diz uma lei nova nos portos. A que chega por notícia já pode estar velha', ('r_mares', 'feira'): 'a Feira sem Lanterna: na noite da maré grande, sem luz, compra-se fechado. Um sentido só por volume', ('r_mares', 'sino'): 'os sinos não se calam: nenhum porto perdoa isso',
 ('r_hoje', 'selos'): 'há dois selos em Belogar: quem tem a cadeira e quem tem o papel da capital. O que um dá, o outro pode desfazer',
}


# de que reino é cada comando que só existe nele: sem ter ouvido o nome do reino, a tela diz "?" (reinos.comando)
COMANDO_DE = {**dict.fromkeys(('tom', 'selo', 'oferta'), 'r_orvalia'), **dict.fromkeys(('no', 'letra', 'palavra'), 'r_quitania'), **dict.fromkeys(('prego', 'toque', 'pedra', 'portinhola', 'disse', 'brasa'), 'r_grundar'),
              **dict.fromkeys(('barco', 'prensar', 'quebrar', 'feira', 'sino', 'vez', 'pano', 'anel', 'trato'), 'r_mares')}

PRONTO = lambda cid: False                                 # (reinos_cidades o troca) a cidade já tem o serviço dela? Sem ele, a página não o promete


def pagina_txt(r, assunto=None):
    if (r, assunto) in PAGINA: return PAGINA[(r, assunto)]
    a = assunto or ''
    if a.startswith('cid_') and a[4:] in CID: c = CID[a[4:]]; return f"{c['nome']}: cheira a {c['cheiro']}. {c['orgulho'][0].upper()}{c['orgulho'][1:]}." + (f" SÓ AQUI: {c['so_aqui']}" if PRONTO(a[4:]) else '')
    return f"{(FORA.get(r) or BELOGAR)['nome']}: {a}" if a else (FORA.get(r) or BELOGAR)['nome']


# ---------- os sete sinais da entrada: a ordem, nunca a data. onde: um lugar, 'fome' (o povoado com menos comida por pessoa) ou 'ele'. abre: a página que se escreve quando a notícia chega a ele
SINAIS = {
 1: dict(onde='ribeira_do_lobo', texto='{vogrok} deu de troco um prego com sinete, e não quis explicar', longe='pagaram um homem com prego', abre=('r_grundar', None), pessoa='vogrok', senao='um anão de passagem'),
 2: dict(onde='castro_branco', texto='um homem de roupa clara pagou o pão com uma conta de vidro que brilha; o padeiro não quer gastar e não quer guardar', longe='tem padeiro vendendo pão por luz', abre=('r_orvalia', None)),
 3: dict(onde='penha_das_rosas', texto='o sal veio com lacre, e mais caro; quem trouxe diz que "as moças pararam"', longe='o sal acabou', abre=('r_mares', None)),
 4: dict(onde='fome', texto='um mercador do leste ofereceu comprar as dívidas da vila inteira, "sem pressa"', longe='venderam uma vila', abre=('r_quitania', None), lance='emprestimo'),
 5: dict(onde='ele', texto='um anão de fora pergunta quem é o ferreiro, e pede para ver a mão, não a peça', longe='um anão anda contando ferreiros', abre=('r_grundar', 'prego'), pede='prego'),
 6: dict(onde='ribeira_da_nevoa', texto='dois Ouvidores perguntam de porta em porta quem acordou com um dom na Noite da Maré', longe='o sul leva quem lança', abre=('r_orvalia', 'tom')),
 7: dict(onde='penha_das_rosas', texto='na costa mudou a lei de novo', longe='na costa cada um faz a sua lei', abre=('r_mares', 'vez')),
}
GRANDES = 4                                                 # os sinais que pedem a vez grande da fila; os outros saem na vez miúda (a prova mede o ritmo)
BATE_PORTA = 60                                             # dias depois do último sinal, sem ele ter ido a reino nenhum: alguém bate à porta, uma vez

# as três penas de quem é procurado, como se dizem na mesa (por dentro, 1 a 3)
PENA = {1: 'aviso', 2: 'cartaz', 3: 'prêmio pela cabeça'}
PENA_DESCE = {1: 'o nome fica limpo', 2: 'o cartaz vira aviso', 3: 'o prêmio vira cartaz'}
