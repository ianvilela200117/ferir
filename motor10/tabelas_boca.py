"""tabelas_boca.py — MOTOR 10, A ETAPA DA VARIEDADE, área 14: AS BOCAS (quem conta a notícia, o que cada um muda, o que cada um acerta sempre). A conta é do boca.py.

AS CINCO PERGUNTAS (DESENHO §0)
  1. O que faz de diferente? A mesma notícia chega diferente conforme quem a conta e quantas estradas andou. Antes de partir por causa dela, o jogador pergunta: quem contou, e de que ele gosta?
  2. Quando é ruim? De longe, uma boca só erra. Ouvir outras duas custa 1 bloco. A versão solta por ele pode cair: fama −2 e mágoa de quem foi citado.
  3. Quem mais quer? O inimigo põe a culpa nele na notícia seguinte; casa e reino põem na notícia a frase deles (a área 12 chama `boca.planta_ef`).
  4. Combina ou briga com quê? Laço e mágoa entram na frente (o amigo dá o mérito, o magoado dá a culpa); a Jura do Nome Calado não anda; o bardo amigo leva a versão sem teste.
  5. Que história conta? A do forasteiro que ia pagar pelo que o guarda contou, até a criança falar da bota limpa.

O DEFEITO é o erro de cada boca (`muda1`, `muda2`); A RESPOSTA são duas bocas diferentes (o que duas dizem igual fica certo) ou o favor de quem tem o livro (`boca.confirma_ef`).
Textos: {quem} {o_que} {onde} {peca} {de} {ele} {o} (o gênero de quem é citado) {bo} (o do bicho) {eu_o} (o de quem conta) {test} {din} {dia7} {parente} {cat1} {ano} {caso}. Frase que começa por "e" ou "mas" segue
na mesma linha; as outras abrem outra frase. Nada aqui é segredo: são os moldes. Área 14, regra escrita em projeto/etapa_variedade/regras/14_boca.md."""

SALTO_1 = 1             # a 1 ou 2 estradas de onde nasceu, a 1ª troca
SALTO_2 = 3             # a 3 ou mais, as duas, com "dizem"
VERSAO_ATE = 3          # dias depois do fato em que ainda se solta a sua versão
VERSAO_LUGARES = 3      # os próximos lugares em que ela rende (a fama, a culpa)
VERSAO_CAI = 0.25       # em cada lugar onde há quem viu, laço do citado, ou laço de quem viu
VERSAO_CAI_BASE = 0.10  # em qualquer outro lugar: há sempre quem faça a conta
MAIOR_CADA = 28         # dias entre uma história aumentada e a outra
VERSAO_FAMA = -2        # a versão que caiu
MESA_COTA = 250         # os bytes que a área inteira (as bocas e os laços) pode somar à MESA de um dia
BARDO_LUGARES = 4       # `minha_versao`: sem teste e sem trocar de boca por 4 lugares
VIU_MAX = 12            # quantos dos que estavam lá a versão guarda
BOATO_ESPERA = 28       # o boato do inimigo espera a próxima notícia que cite o alvo até tantos dias
MENTE = ('maior', 'culpa')      # estas mentem, e podem cair
JEITOS = ('maior', 'outro', 'culpa', 'calo')
CONTOS = 60             # os últimos contos que ninguém repete
CONTO_DE_CASA = 4       # o peso do que é da casa ou do lugar de quem conta
FERA_JUNTA = 3          # tantas feras do mesmo lugar em FERA_DIAS viram uma linha
FERA_DIAS = 28
OUVE_BLOCOS = 1
NOTICIA_DIAS_MESA = 7   # a boca que ele já ouviu fica gravada (só as notícias que a MESA pode mostrar)

# papel → de onde é a pessoa, no rótulo (sem gênero: o motor nem sempre sabe)
DA = {'taverneiro': 'da taverna', 'bardo': 'das cantigas', 'mercador': 'da banca', 'barqueiro': 'da balsa', 'guarda': 'da ronda', 'capitão': 'do quartel', 'sacerdote': 'do altar', 'benzedeira': 'das benzeduras',
      'druida': 'do mato', 'ancião': 'dos mais velhos', 'escriba': 'do livro', 'lavrador': 'da roça', 'pescador': 'da rede', 'lenhador': 'do machado', 'mineiro': 'da mina', 'caçador': 'da trilha',
      'curandeiro': 'das ervas', 'criança': 'que ainda é criança', 'aprendiz': 'que varre a oficina', 'senhor': 'da casa alta', 'nobre': 'da casa grande', 'mestre de guilda': 'da guilda', 'ferreiro': 'da forja',
      'coureiro': 'do curtume', 'alquimista': 'dos frascos', 'encantador': 'das runas', 'mago': 'dos livros', 'ladino': 'do beco', 'bruxa': 'da última casa', 'aventureiro': 'da estrada'}

# as dez bocas. acerta: os campos que ela nunca troca (e nunca cala); muda1/muda2: o que o jogador lê no caderno, depois de a pegar errando
BOCAS = {
 'balcao':  dict(papeis=('taverneiro', 'bardo'), nome='quem serve copo ou canta', acerta=('quem',), certo='quem ganhou', muda1='o número dobra e o bicho cresce', muda2='põe uma testemunha que não havia'),
 'carga':   dict(papeis=('mercador', 'barqueiro'), nome='quem vende e transporta', acerta=('onde', 'dia'), certo='a estrada, o preço e o dia', muda1='some com o nome', muda2='o porquê vira dinheiro'),
 'quartel': dict(papeis=('guarda', 'capitão'), nome='a guarda', acerta=('onde',), certo='o lugar', muda1='a culpa é de gente de fora', muda2='tira a falha da guarda'),
 'altar':   dict(papeis=('sacerdote', 'benzedeira', 'druida'), nome='quem reza', acerta=('ficou',), certo='quem ficou para trás', muda1='o motivo vira castigo ou graça', muda2='o vencido vira pecador'),
 'velho':   dict(papeis=('ancião', 'escriba'), nome='os mais velhos', acerta=('casa', 'peca'), certo='a casa e a peça', muda1='troca a pessoa pelo pai ou pelo avô', muda2='junta com caso antigo'),
 'roca':    dict(papeis=('lavrador', 'pescador', 'lenhador', 'mineiro', 'caçador', 'curandeiro'), nome='quem vive do mato e da terra', acerta=('o_que', 'onde'), certo='o bicho e o ermo', muda1='esquece o nome', muda2='o dia escorrega uma semana'),
 'menino':  dict(papeis=('criança', 'aprendiz'), nome='criança e aprendiz', acerta=('detalhe',), certo='um detalhe que ninguém mais conta', muda1='cala o que é grave', muda2='troca quem começou'),
 'salao':   dict(papeis=('senhor', 'nobre', 'mestre de guilda'), nome='quem manda', acerta=('mandou',), certo='quem mandou', muda1='o mérito é da gente dele', muda2='o povo vira multidão'),
 'bancada': dict(papeis=('ferreiro', 'coureiro', 'alquimista', 'encantador', 'mago'), nome='quem trabalha com as mãos ou com o livro', acerta=('de',), certo='quem forjou', muda1='só fala da peça', muda2='a categoria sobe uma'),
 'beco':    dict(papeis=('ladino', 'bruxa', 'aventureiro'), nome='o beco e a estrada', acerta=('quem',), certo='o culpado', muda1='põe mais gente do que havia', muda2='inventa a paga'),
}
DE_PAPEL = {p: b for b, r in BOCAS.items() for p in r['papeis']}
CAMPO = {'quem': 'quem foi', 'com': 'com quem', 'o_que': 'o que foi', 'onde': 'onde', 'peca': 'com que peça', 'de': 'quem a fez', 'como': 'como', 'dia': 'o dia', 'ano': 'o ano'}      # os campos que duas bocas confirmam

# O NÚCLEO: três jeitos de dizer cada fato. {com_peca} = ", com a besta de Fulano na mão" (ou nada); {onde} = "no Matagal"; {do_onde} = "do Matagal"
FATOS = {
 'fera':    ('{quem} matou {o_que} {onde}{com_peca}', '{quem} deitou {o_que} {onde}{com_peca}', '{quem} trouxe {o_que} mort{bo} {do_onde}{com_peca}'),
 'missao':  ('{quem} cumpriu a missão {do_lugar}: {o_que}{com_peca}', '{quem} deu conta do que se pediu {no_lugar}: {o_que}{com_peca}', '{quem} voltou com o serviço feito, {no_lugar}: {o_que}{com_peca}'),
 'morte':   ('{quem} morreu{como}', '{quem} não volta mais: morreu{como}', '{quem} já está debaixo da terra{como2}'),
 'frente':  ('{o_que}', 'vi eu: {o_que_b}', 'é a segunda vez que ouço: {o_que_b}'),
 'historia': ('{quem} conta que no ano {ano}, {o_que}', '{quem} jura que foi assim: no ano {ano}, {o_que}', '{quem} mostra na parede onde foi: no ano {ano}, {o_que}'),
 'laco casa': ('{quem} e {com} se casam: há festa', 'casaram {quem} e {com}, e a rua varreu a porta', '{quem} e {com} vão dormir debaixo do mesmo telhado'),
 'laco largou': ('{quem} deixou {com} e foi embora', '{quem} largou {com}, e levou o que cabia num saco', '{com} acordou só: {quem} foi embora'),
 'laco traiu': ('{quem} traiu {com}{levou} e foi embora', '{quem} virou as costas a {com}{levou}', '{quem} comia à mesa de {com}, e traiu{levou}'),
 'laco':    ('{o_que}', 'agora é certo: {o_que_b}', 'a vizinhança confirma: {o_que_b}'),
 'crime bando': ('salteadores sangraram {o_que} {onde}: a arma era {peca}', '{onde_m}, salteadores deixaram {o_que} sangrando, e a arma era {peca}', 'os salteadores levaram sangue {onde}: {o_que}, e a arma era {peca}'),
 'crime':   ('{o_que}', 'não se nega mais: {o_que_b}', 'a queixa foi feita: {o_que_b}'),
 'obra':    ('{de} forjou {peca}', '{de} assinou {peca}', 'saiu da bigorna de {de}: {peca}'),
 'segredo': ('dizem à boca pequena que {o_que_b}', 'a prova apareceu: {o_que_b}', 'já não se esconde: {o_que_b}'),
}
HISTORIA_EU = ('no ano {ano}, {o_que}', 'juro que foi assim: no ano {ano}, {o_que}', 'mostro na parede onde foi: no ano {ano}, {o_que}')      # quando quem conta é a própria pessoa
SO_A_PECA = ('{peca} aguentou, {onde}: pelo encaixe, é obra de {de}', 'quem trabalhou {onde} foi {peca}, da mão de {de}', '{onde_m}, {peca} mordeu e não abriu dente: {de} sabe o que faz')      # a bancada, do 1º salto em diante
MORTE_DA_CASA = ('morreu alguém da casa {da_casa}', 'há luto na casa {da_casa}: não me disseram de quem', 'a casa {da_casa} fechou as janelas: morreu alguém de lá')      # o laço do personagem, de longe

MORTE_DE_LA = ('morreu alguém de {lugar}', 'há luto em {lugar}: não me disseram de quem', '{lugar} está de luto: o nome não chegou aqui')      # e quem não é de casa nenhuma

# O TOM de cada boca, onde a notícia nasceu: só a voz, nunca um fato novo
TOM = {
 'balcao': {
  'fera': ('e a rodada foi por conta da casa', 'na mesa do canto não se fala de outra coisa', 'e já me pediram a cantiga'), 'missao': ('hoje se bebe a isso', 'quem tinha apostado contra já pagou', 'e aqui bateram na mesa'),
  'morte': ('deixei um copo cheio na ponta do balcão', 'hoje ninguém cantou', 'a caneca continua no prego'), 'frente': ('a mesa calou quando ouviu', 'ninguém pediu a segunda caneca', 'hoje fecho mais cedo'),
  'historia': ('e quem ouviu pagou a bebida', 'e ninguém saiu antes do fim', 'e o fogo apagou sem ninguém ver'), 'laco': ('eu já tinha visto no copo', 'e o balcão já tem lado', 'aqui se bebeu pelos dois'),
  'crime': ('hoje sentaram todos de costas para a parede', 'contei os copos duas vezes', 'quem bebia só foi muito olhado'), 'obra': ('já querem ver de perto', 'falou-se disso até eu fechar', 'e ninguém soube pôr preço'),
  'segredo': ('a mim não contaram: eu ouvi', 'metade da sala já sabia', 'fez-se um silêncio que deu pena')},
 'carga': {
  'fera': ('passa carroça outra vez', 'o couro deve baixar', 'por mim, a estrada está paga'), 'missao': ('bom para a feira', 'serviço assim eu contrato', 'e o frete agradece'),
  'morte': ('ficou conta aberta na minha banca', 'tinha encomenda comigo', 'fiado de morto eu risco'), 'frente': ('compre antes da feira', 'o preço vai andar', 'já dobrei a lona'),
  'historia': ('e o sal valia prata', 'isto não vendo, só conto', 'e foi ruim ano de feira'), 'laco': ('já me ofereceram a mobília', 'casa que muda compra panela', 'e eu fiquei com a conta dos dois'),
  'crime': ('agora só ando em comboio', 'a carga vai de dia, ou não vai', 'já mudei de caminho'), 'obra': ('perguntei o preço, e riram', 'há comprador esperando', 'vale uma carroça cheia'),
  'segredo': ('isso tem preço', 'há quem pague para saber mais', 'eu, por mim, não vi nada')},
 'quartel': {
  'fera': ('um a menos para a ronda', 'a guarda tomou nota', 'e o portão fica aberto até mais tarde'), 'missao': ('está no livro da guarda', 'serviço limpo', 'e sem dar trabalho à ronda'),
  'morte': ('está no livro da guarda', 'ninguém mexa em nada', 'a ronda fez silêncio'), 'frente': ('fechem a porta cedo', 'a ronda dobrou', 'quem vir algo, fale comigo'),
  'historia': ('e a guarda já era a guarda', 'o portão ainda tem a marca', 'e ninguém dormiu no posto'), 'laco': ('cada um na sua casa, e em ordem', 'não houve queixa', 'a ronda passou lá, só por passar'),
  'crime': ('quem viu, fale', 'o nome está no livro', 'ninguém sai sem dizer aonde vai'), 'obra': ('isso não passa no portão sem nota', 'eu queria uma na ronda', 'e quem a levar, dê o nome'),
  'segredo': ('a guarda ouviu', 'vou ter de perguntar', 'e perguntar não é acusar')},
 'altar': {
  'fera': ('acendi uma vela, também pelo bicho', 'que não volte outro', 'houve quem rezasse a noite toda'), 'missao': ('agradeçam', 'promessa feita, promessa paga', 'e o sino bateu uma vez'),
  'morte': ('o sino bateu devagar', 'há vela acesa', 'rezem, que não custa'), 'frente': ('rezem de porta fechada', 'o altar está cheio desde cedo', 'pus sal na soleira'),
  'historia': ('que descansem', 'e a vela desse dia não se apagou', 'o santuário lembra os nomes'), 'laco': ('que seja como for para ser', 'eu ouvi os dois lados, e calo', 'há reza para isso também'),
  'crime': ('rezem também por quem fez', 'houve quem viesse ao altar tremendo', 'o sangue se lava com água fria'), 'obra': ('benzi o ferro', 'que não veja sangue tão cedo', 'e a mão que fez veio agradecer'),
  'segredo': ('eu já ouvira, e não disse', 'quem carrega isso dorme mal', 'que ninguém atire a primeira pedra')},
 'velho': {
  'fera': ('no meu tempo se ia em três', 'bicho sempre volta', 'já vi maior, e já vi pior'), 'missao': ('palavra ainda vale alguma coisa', 'gosto de ver', 'antes se fazia isso sem paga'),
  'morte': ('já enterrei muita gente mais nova do que eu', 'escrevi o nome', 'mais um que não me esperou'), 'frente': ('eu já vi isto começar', 'ninguém me ouve', 'guardem a semente'),
  'historia': ('e quem duvida não era nascido', 'e disso já não há quem lembre', 'e está escrito'), 'laco': ('eu dei três luas', 'isso vem de longe', 'a avó dos dois já dizia'),
  'crime': ('isso antes se resolvia na praça', 'está escrito, e fica', 'gente assim sempre houve'), 'obra': ('hei de ver se dura', 'já não se faz ferro assim', 'escrevi o dia e o nome'),
  'segredo': ('eu sabia, e esperei', 'casa velha tem porão', 'tudo aparece com o degelo')},
 'roca': {
  'fera': ('ainda vi o rastro', 'a cerca descansa', 'os cachorros sossegaram'), 'missao': ('serviço de gente direita', 'e a gente dorme melhor', 'fez falta quem fizesse'),
  'morte': ('parei a enxada quando ouvi', 'levei lenha à casa', 'a terra estava dura'), 'frente': ('recolhi os bichos cedo', 'a gente aqui não facilita', 'o mato está calado demais'),
  'historia': ('meu avô contava igual', 'e a pedra está lá', 'foi ano de pouca chuva'), 'laco': ('mandei uma galinha', 'a roça não repara nisso', 'cada um sabe da sua cerca'),
  'crime': ('já não deixo a ferramenta fora', 'dormi com o machado', 'vou à feira acompanhado, e volto'), 'obra': ('para mim bastava uma foice', 'bonita, e não capina', 'eu só vi o brilho'),
  'segredo': ('eu não pergunto', 'poço fundo tem disso', 'e quem sou eu para falar')},
 'menino': {
  'fera': ('eu toquei no pelo', 'e eu vou ser igual', 'tinha uma mosca no olho dele'), 'missao': ('eu carreguei a corda', 'e eu vi primeiro', 'me deixaram segurar uma coisa'),
  'morte': ('eu não chorei', 'me deram bolo, e eu guardei', 'o cachorro ficou na porta'), 'frente': ('eu durmo com a minha irmã agora', 'não me deixam ir ao poço', 'eu não estou com medo'),
  'historia': ('conta de novo', 'eu queria ver', 'essa eu já sei de cor'), 'laco': ('tinha uma cadeira na rua', 'o gato ficou', 'ninguém me explicou direito'),
  'crime': ('me mandaram entrar', 'eu vi o pano', 'eu não abro a porta a ninguém'), 'obra': ('eu segurei a vela', 'fica quente um dia inteiro', 'não me deixaram tocar'),
  'segredo': ('eu não contei', 'todo mundo parou de falar quando entrei', 'eu não sei o que quer dizer')},
 'salao': {
  'fera': ('mandei os parabéns', 'a casa sabe agradecer', 'era tempo'), 'missao': ('como se esperava', 'a casa tomou nota do nome', 'serviço que merece mesa'),
  'morte': ('a casa mandou flores', 'baixei a bandeira', 'era gente de valor'), 'frente': ('está sendo tratado', 'não há motivo para pressa', 'já mandei escrever'),
  'historia': ('a casa guarda o papel', 'e o retrato está na escada', 'isto não se conta à criadagem'), 'laco': ('não fui consultad{eu_o}', 'eu nunca aprovei', 'há casas que se cuidam'),
  'crime': ('haverá quem pague', 'isso não fica assim', 'mandei dobrar a paga do guarda'), 'obra': ('quero ver uma dessas nesta casa', 'mandei perguntar o preço', 'há mãos que se deve conhecer'),
  'segredo': ('eu não comento', 'há nomes que se poupam', 'e à mesa não se fala disso')},
 'bancada': {
  'fera': ('queria ver como ficou o fio', 'e a peça, voltou inteira?', 'o golpe diz mais que o morto'), 'missao': ('serviço bem acabado', 'e ninguém perguntou da ferramenta', 'assim se faz'),
  'morte': ('alguém recolha a arma', 'ainda havia uma peça por entregar', 'apaguei o fogo por uma hora'), 'frente': ('vou guardar carvão', 'já me pediram ferrolho', 'ferro não espera'),
  'historia': ('e a peça, onde foi parar?', 'eu queria ver a solda', 'e o ferro era daqui'), 'laco': ('fiz as dobradiças da casa', 'solda fria não segura', 'cada peça no seu lugar'),
  'crime': ('ferragem ruim, a daquela porta', 'já me pediram três trancas', 'olhei o corte: era fio bom'), 'obra': ('eu olhei a costura', 'e o peso está onde deve', 'queria ter sido eu'),
  'segredo': ('defeito escondido aparece no uso', 'eu já tinha visto a emenda', 'e agora, quem conserta?')},
 'beco': {
  'fera': ('eu não teria ido', 'e a pele, quem levou?', 'gente assim eu quero do meu lado'), 'missao': ('eu pedia mais', 'e pagaram, que é o raro', 'a mim nunca me chamam'),
  'morte': ('a bolsa não apareceu', 'eu devia uma caneca ali', 'a gente se via na estrada'), 'frente': ('eu durmo longe da janela', 'já vi gente sair com menos', 'procure quem ganha com isso'),
  'historia': ('e o ouro, ninguém achou', 'e disso não se fez papel', 'eu sei onde fica'), 'laco': ('eu já via', 'não olhem para mim', 'e a chave, com quem ficou?'),
  'crime': ('não fui eu', 'eu estava longe, e tenho quem diga', 'mal feito, por sinal'), 'obra': ('eu conheço quem compre', 'isso não fica sem dono', 'eu só olhei'),
  'segredo': ('eu não disse nada', 'e quem me contou não foi de graça', 'há mais, mas custa')},
}

_FESTA = {      # o casamento tem o tom dele
 'balcao': ('eu soube antes do altar', 'faltou copo, e ninguém reclamou', 'e a cantiga foi a de sempre'), 'carga': ('vendi o pano', 'casa nova compra panela', 'e a prata do enxoval passou pela minha mão'), 'quartel': ('a ronda passou lá, só por passar', 'e ninguém puxou faca, que é o raro', 'e o portão ficou aberto até tarde'),
 'altar': ('eu dei a bênção a quem pediu', 'e a vela não tremeu', 'que tenham pão e pouca briga'), 'velho': ('eu dei três luas', 'a avó dos dois já dizia', 'escrevi os dois nomes na mesma linha'), 'roca': ('mandei uma galinha', 'que chova logo, é bom sinal', 'dancei de bota suja'),
 'menino': ('teve bolo', 'eu carreguei as flores', 'e eu dormi debaixo da mesa'), 'salao': ('mandei a prata de costume', 'a casa mandou um pano bom', 'fiquei o tempo que se deve'), 'bancada': ('fiz as dobradiças da casa', 'as alianças têm boa solda', 'cada peça no seu lugar'), 'beco': ('e a bolsa dos convidados ficou inteira', 'eu fiquei perto da porta', 'não olhem para mim')}
for _b, _t in _FESTA.items(): TOM[_b]['laco casa'] = _t

# A 1ª TROCA e a 2ª: o que cada boca acrescenta ('*' serve a qualquer fato)
MUDA1 = {
 'balcao': {'fera': ('e o segundo falava', 'e o menor era do tamanho de um boi', 'e nenhum caiu do primeiro golpe'), 'missao': ('e voltou antes da sopa', 'e nem suou', 'e ainda dançou de noite'), 'morte': ('e levou dois junto', 'e foram precisos cinco', 'e caiu de pé'),
            'frente': ('e com esta já são três', 'e da outra vez foram sete', 'e é o dobro do que contam'), 'historia': ('e eram mil de cada lado', 'e durou sete dias', 'e a terra ficou vermelha um ano'), 'laco': ('e a rua inteira saiu à janela', 'e não foi a primeira vez', 'e houve gente em cima do telhado para ver'),
            'crime': ('e eram doze', 'e levaram o dobro do que se diz', 'e voltaram na noite seguinte'), 'obra': ('e foram quarenta noites de fogo', 'e partiram-se três martelos', 'e ela acende vela de longe'), 'segredo': ('e não foi uma vez só', 'e foram três os que viram', 'e isso é só a metade')},
 'carga': {'fera': ('a estrada está boa', 'já se passa com carga', 'o couro baixa na próxima feira'), 'missao': ('o frete agradece', 'pagaram na hora', 'serviço assim eu contrato'), 'morte': ('ficou conta aberta comigo', 'tinha encomenda na minha banca', 'risquei o fiado'),
           'historia': ('e foi por causa de sal', 'e o mercado fechou três dias', 'e a dívida, diz-se, ainda corre'),
           '*': ('compre antes que o preço ande', 'quem vai para lá paga mais', 'foi no Dia {dia}, que eu anoto')},
 'quartel': {'fera': ('bicho corrido de fora', 'veio de outra terra, pelo rastro', 'aqui não se cria bicho assim'), 'missao': ('o estrago era de gente de fora', 'os daqui nunca deram trabalho', 'quem começou foi forasteiro'), 'morte': ('e há um forasteiro nisso', 'quem fez não é daqui', 'procuramos gente de fora'),
             'historia': ('e quem começou veio de fora', 'e os daqui só se defenderam', 'foi forasteiro, já naquele tempo'), 'obra': ('e o ferro é de fora', 'e querem levá-la para fora', 'há forasteiro de olho'), '*': ('coisa de gente de fora', 'foi forasteiro, está na cara', 'daqui não foi ninguém')},
 'altar': {'fera': ('foi promessa cumprida', 'a mão foi guiada', 'a prece foi ouvida'), 'missao': ('foi graça pedida', 'a mão foi guiada', 'estava prometido'), 'morte': ('foi descanso mandado', 'estava escrito', 'foi castigo, e não digo de quê'),
           'historia': ('foi castigo, e o altar já avisara', 'e a vela tinha caído na véspera', 'era promessa que não se pagou'), 'obra': ('foi obra de promessa', 'o fogo foi guiado', 'pediu a graça, e teve'), '*': ('há castigo nisso', 'quem planta colhe', 'foi aviso, e ninguém leu')},
 'velho': {'*': ('é sangue que se repete', 'eu conheci bem', 'a cara é a mesma'), 'frente': ('como no tempo do meu pai', 'e meu avô dizia que ia voltar', 'é a mesma mão, uma geração depois'), 'historia': ('e o avô de quem mora lá hoje estava junto', 'e foi o pai do meu pai que viu', 'foi gente da minha casa')},
 'roca': {'*': ('nem perguntei o nome', 'quem me disse ia com pressa', 'eu vi de longe'), 'morte': ('quem me disse ia com pressa', 'soube na cerca', 'não me contaram direito'), 'frente': ('soube na cerca', 'foi o que me disseram no poço', 'quem me disse não parou'), 'historia': ('foi o que me contaram no mutirão', 'o nome já não sei', 'eu ouvi capinando')},
 'menino': {'fera': ('e o resto me taparam os olhos', 'e depois me mandaram para casa', 'e tem uma parte que não posso dizer'), 'missao': ('e tem uma parte que não posso dizer', 'e me mandaram não perguntar', 'e o resto falaram baixo'), 'historia': ('e depois eu dormi', 'e o fim é feio, e não me contaram', 'e eu sei a parte do cavalo'), '*': ('e me mandaram sair da sala', 'e o resto falaram baixo', 'e me fizeram jurar uma coisa')},
 'salao': {'*': ('com licença nossa, claro', 'por ordem da casa', 'a casa pagou os cavalos'), 'morte': ('era dos nossos', 'servia a esta casa', 'a casa paga o enterro'), 'frente': ('a nossa gente já cuida disso', 'eu avisei primeiro', 'sem esta casa seria pior'), 'historia': ('e foi esta casa que decidiu', 'e os nossos estavam na frente', 'sem a minha gente não haveria história')},
 'bancada': {'*': ('com que ferro, ninguém sabe dizer', 'da ferramenta, como sempre, nem uma palavra', 'perguntei da peça, e me olharam torto'), 'fera': ('o ferro fez o serviço', 'eu queria pôr a mão nela', 'foi a têmpera, e não o braço'), 'historia': ('com que ferro, ninguém sabe dizer', 'e a peça daquele dia, quem a tem?', 'do ferreiro, como sempre, nem uma palavra')},
 'beco': {'fera': ('mas não estava só', 'mas alguém tocou o bicho para lá', 'mas havia outro no escuro'), 'missao': ('mas não foi só', 'mas alguém abriu a porta por dentro', 'mas outro fez a metade'), 'morte': ('mas não estava só', 'mas havia outro no escuro', 'mas alguém saiu correndo'), 'historia': ('mas houve quem abrisse a porta', 'mas o nome de quem ajudou foi raspado', 'mas eram dois, e só se conta um'), '*': ('mas há mais gente nisso', 'mas quem abriu a porta foi outro', 'mas não foi um só')},
}
MUDA2 = {
 'balcao': {'historia': ('e sobrou uma testemunha: um cego', 'e a avó de {test} viu tudo', 'e na casa de {test} guardam a lanterna daquela noite'), '*': ('{test} viu tudo', '{test} jura que estava lá', 'perguntem a {test}, que segurou a lanterna')},
 'carga': {'historia': ('foi por dinheiro: {din} de prata', 'e {din} de prata mudaram de mão', 'sigam a prata, que ela conta melhor'), '*': ('foi por dinheiro: {din} de prata', 'havia {din} de prata no meio', 'sigam a prata: {din}, bem contadas')},
 'quartel': {'historia': ('e a guarda chegou primeiro', 'e no posto ninguém dormia', 'e a ronda não teve culpa'), '*': ('a ronda já ia lá', 'e a guarda chegou primeiro', 'e no posto ninguém dormia')},
 'altar': {'*': ('e quem perdeu devia missa', 'e do lado que caiu ninguém rezava', 'e havia pecado guardado ali')},
 'velho': {'*': ('igual ao ano {ano2}: {caso}', 'foi assim também no ano {ano2}: {caso}', 'eu já misturo com o ano {ano2}: {caso}')},
 'roca': {'historia': ('foi noutro ano, ou perto', 'eu punha isso dez anos depois', 'os anos eu misturo'), '*': ('foi lá pelo Dia {dia7}', 'pelas minhas contas, no Dia {dia7}', 'era o Dia {dia7}, ou perto')},
 'menino': {'historia': ('mas quem começou foi o outro', 'mas foi por causa de um cachorro', 'mas o mau era o bom'), 'fera': ('mas quem começou não foi o bicho', 'mas cutucaram o bicho antes', 'mas o bicho estava quieto'), '*': ('mas quem começou foi o outro', 'mas não começou como contam', 'mas foi do outro lado que começou')},
 'salao': {'historia': ('e duzentas pessoas viram', 'e o povo todo desceu a rua', 'e a praça não cabia em si'), '*': ('a praça inteira viu', 'havia duzentas pessoas', 'e o povo todo desceu a rua')},
 'bancada': {'historia': ('e a peça era {cat1}, digam o que disserem', 'e trabalho assim só com brasa de três dias', 'e aquilo era têmpera dobrada'), '*': ('para mim, é obra {cat1}', 'quem disser que não é peça {cat1} não entende de fogo', 'e é peça {cat1}, digam o que disserem')},
 'beco': {'historia': ('e a paga foi {din} de prata, metade antes', '{din} de prata, em moeda velha', 'e alguém recebeu {din} por isso'), '*': ('e a paga foi {din} de prata, metade antes', '{din} de prata, em moeda velha', 'e alguém recebeu {din} por isso')},
}
for _b, _d in {      # o que não serve a qualquer fato
 'carga': {'laco': ('a casa deve ir à venda', 'já me perguntaram pela mobília', 'e a dívida ficou com quem ficou'), 'laco casa': ('o pano saiu da minha banca', 'e pagaram à vista', 'e o vinho veio de longe'), 'obra': ('já há quem pague o dobro', 'na feira não se fala de outro preço', 'vai para longe, escrevam')},
 'quartel': {'laco': ('e há forasteiro no meio', 'houve gente de fora rondando a casa', 'quem virou aquela cabeça não é daqui'), 'laco casa': ('e veio gente de fora', 'e havia forasteiro à mesa', 'e um dos dois não é daqui'), 'segredo': ('isso veio de fora', 'foi gente de fora que trouxe', 'quem ensinou isso não é daqui')},
 'altar': {'laco casa': ('estava prometido', 'foi graça pedida', 'a mão foi guiada'), 'segredo': ('é castigo, e chegou tarde', 'quem planta colhe', 'o altar já avisara')},
 'velho': {'laco casa': ('e entre as duas casas há briga antiga', 'e os avós já tinham tentado', 'é a segunda vez que as duas casas se juntam'), 'obra': ('como as do meu avô', 'o pai de quem fez já tinha essa mão', 'é a mesma mão, uma geração depois'), 'crime': ('e o pai já era assim', 'é sangue que se repete', 'e a casa deles sempre teve disso')},
 'roca': {'obra': ('eu vi de longe', 'nem sei para que serve', 'quem me disse ia com pressa')},
 'menino': {'morte': ('e me mandaram sair da sala', 'e o resto falaram baixo', 'e taparam o espelho'), 'obra': ('e não me deixaram chegar perto', 'e fez um barulho que ninguém explica', 'e o resto falaram baixo'), 'laco casa': ('e me mandaram dormir cedo', 'e alguém chorou, e não digo quem', 'e o resto falaram baixo')},
 'salao': {'laco': ('esta casa já tinha avisado', 'e quem recolheu os panos foi a minha gente', 'isso envergonha a casa toda'), 'laco casa': ('esta casa deu o consentimento', 'com licença nossa, claro', 'a casa pagou a festa'), 'crime': ('a minha gente já está atrás', 'foi esta casa que mandou apurar', 'os nossos chegaram primeiro'), 'segredo': ('esta casa já sabia', 'fui eu que mandei perguntar', 'a minha gente foi quem descobriu'), 'obra': ('foi encomenda desta casa', 'com carvão nosso, claro', 'a casa já mandou comprar')},
 'bancada': {'obra': ('têmpera de óleo, pelo som', 'três dobras, no mínimo', 'o cabo é que me tira o sono'), 'laco': ('a fechadura era boa, e não segurou', 'aliança ruim abre na solda', 'perguntei da chave, e me olharam torto'), 'laco casa': ('as alianças têm liga demais', 'perguntei do anel, e me olharam torto', 'solda boa, espero'), 'frente': ('perguntei da porta, e me olharam torto', 'ninguém olhou o ferrolho', 'com aquelas trancas, não espanta'),
             'crime': ('olhei o corte: era fio bom', 'e a ferramenta não era de quem a usou', 'ferragem fraca convida'), 'morte': ('e a arma, ninguém recolheu', 'perguntei do ferro, e me olharam torto', 'da peça que levava, nem uma palavra'), 'segredo': ('eu já tinha visto a emenda', 'e a ferramenta, quem a deu?', 'perguntei do ferro, e me olharam torto')},
 'beco': {'laco casa': ('mas havia quem não quisesse', 'mas alguém saiu antes do bolo, com pressa', 'mas houve um terceiro nome'), 'laco': ('mas houve um terceiro', 'mas alguém esperava na esquina com dois cavalos', 'mas não foi ideia de um só'), 'obra': ('mas não foi uma mão só', 'mas o metal veio de onde não se diz', 'mas há outra igual, e escondida')},
}.items(): MUDA1[_b].update(_d)
for _b, _d in {
 'menino': {'frente': ('mas foi porque alguém assobiou de noite', 'mas quem viu primeiro fui eu', 'mas não é o que dizem que é'), 'morte': ('mas ainda ontem estava rindo', 'mas foi por causa de outra pessoa', 'mas não foi assim'), 'laco casa': ('mas quem pediu foi o outro', 'mas quase não teve', 'mas um dos dois não queria'), 'obra': ('mas quem bateu o ferro foi o aprendiz', 'mas a primeira quebrou', 'mas era para ser outra coisa')},
 'altar': {'laco casa': ('e nem todos rezaram', 'e houve quem não se ajoelhasse', 'e um dos dois devia promessa'), 'obra': ('e a que ela partir devia missa', 'e no fogo caiu uma lágrima', 'e quem a pediu tem pecado')},
 'bancada': {'laco': ('e aliança barata dá nisso', 'e levaram a melhor panela', 'e o cadeado era de lata'), 'laco casa': ('e o anel é peça {cat1}, digam o que disserem', 'e as dobradiças da casa são minhas', 'quem disser que o anel não é peça {cat1} não entende de fogo'), 'frente': ('e tranca {cat1}, ninguém ali tem', 'e com ferro bom isso acabava', 'e há de haver quem peça ferrolho'),
             'morte': ('e o que levava era peça {cat1}', 'e alguém ficou com a arma', 'e ferro ruim mata quem o usa'), 'segredo': ('e o cadeado era de lata', 'e chave se copia em cera', 'e o ferro não mente'), 'missao': ('e com ferramenta {cat1}, digam o que disserem', 'e ferro ruim não aguentava', 'para mim, foi a ferramenta')},
 'quartel': {'laco': ('e a ronda passou lá nessa noite', 'e a guarda não foi chamada', 'e no portão ficou o nome'), 'laco casa': ('e a guarda ficou à porta', 'e ninguém brigou, por causa da ronda', 'e no portão ficou o nome'), 'obra': ('e a guarda viu primeiro', 'e no portão ficou o nome', 'e a ronda já vigia a forja')},
}.items(): MUDA2[_b].update(_d)
BECO_ABRE = 'eu não disse nada, mas '
CASO_SEM = ('igual ao ano da seca grande', 'como no tempo da outra ponte', 'igualzinho à primeira guerra, sem os cavalos')      # o velho sem crônica que sirva
SEM_NOME = {'carga': ('um freguês meu', 'gente que compra comigo', 'uma freguesia boa que eu tenho'), 'roca': ('um vivente aí', 'gente nova aí', 'uma pessoa aí')}
CAMPOS_NUM = ('fera', 'missao')

# QUEM TEM LAÇO OU MÁGOA fala do citado, e isso entra no lugar do tom: o amigo põe o mérito nele; o magoado, a culpa
AMIGO = {'feito': ('e {alvo} não vai se gabar, que eu sei', 'escrevam o nome: {alvo}', 'eu nunca duvidei de {alvo}', 'e sem {alvo} ninguém fazia'), 'morte': ('e {alvo} faz falta', 'eu ainda ponho o prato', 'digam o que quiserem, {alvo} valia', 'e eu não me despedi'),
         'outro': ('{alvo} teve motivo', 'ouçam {alvo} antes de falar', 'eu ponho a mão no fogo por {alvo}', 'e {alvo} não merece essa conversa'), 'peca': ('e o ferro era de {alvo}, que ninguém esqueça', 'e digam também quem forjou: {alvo}', 'sem a mão de {alvo}, voltava em pedaços', 'e quem fez a peça foi {alvo}')}
MAGOA = {'feito': ('e {alvo} vai cobrar, esperem', 'mas o estrago que {alvo} deixou ninguém conta', 'e que {alvo} não venha aqui buscar aplauso', 'alguém pagou por isso, e não foi {alvo}'), 'morte': ('de {alvo} eu não choro', 'e {alvo} ficou me devendo uma conversa', 'cada um colhe', 'eu não fui ver'),
         'outro': ('a culpa é de {alvo}', 'com {alvo} no meio, o que esperavam?', 'eu sempre disse quem é {alvo}', 'perguntem a {alvo} o que fez antes'), 'peca': ('e quem armou aquela mão foi {alvo}', 'e o ferro era de {alvo}: guardem o nome', 'arma não anda só: {alvo} a fez', 'e {alvo} vende a qualquer um')}
CLASSE = {'fera': 'feito', 'missao': 'feito', 'obra': 'feito', 'morte': 'morte', 'historia': 'feito'}      # o resto: 'outro'

# O DETALHE da criança (certo, do que está gravado). Sem peça que se ache, o dia certo
DETALHE = {'gasta': ('{a} {peca1} já tinha dente no fio', 'eu vi: {a} {peca1} estava gasta de um lado'), 'nova': ('{a} {peca1} não tinha um risco', 'eu vi o meu olho n{a} {peca1}, de tão lisa'), 'risco': ('{a} {peca1} tinha um risco gravado', 'há um desenho n{a} {peca1}, e ninguém reparou'),
           'dia': ('foi no Dia {dia}, que eu conto nos dedos', 'eu marquei na porta: Dia {dia}'), 'mandou': ('e quem pediu foi {mandou}', 'quem mandou foi {mandou}')}
FICOU = ('em casa ficou {parente}', 'e ficou {parente}, com a porta aberta', 'rezem por {parente}, que ficou')

# A SUA VERSÃO (e a do inimigo)
MAIOR = ('e foi muito mais do que contam', 'e quem viu não achou palavra', 'e ainda deixou metade por contar')
CULPA = ('e a culpa é de {alvo}', 'e quem começou tudo foi {alvo}', 'e perguntem a {alvo} o que fez')
ENXUGA = ('{Onde}, em {dias} dias, caíram {n}: {nomes}', '{n} a menos {onde}, contados em {dias} dias: {nomes}', '{nomes}, {onde}: {n} a menos em {dias} dias')
NUM = {2: 'dois', 3: 'três', 4: 'quatro', 5: 'cinco', 6: 'seis', 7: 'sete', 8: 'oito', 9: 'nove', 10: 'dez'}
