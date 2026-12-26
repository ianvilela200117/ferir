"""tabelas_materiais_mundo.py — MOTOR 10, A ETAPA DA VARIEDADE, área 1, parte 2: AS TABELAS do que se faz com a matéria de nome FORA da bancada comum: achar e tirar, a ferramenta que fala,
o casamento, o cadinho e as catorze ligas, comprar, mandar, negociar e roubar, a cobiça, e o que o mundo faz com ela (as contas: materiais_mundo.py; a lista das matérias: tabelas_materiais.py;
o desenho: projeto/etapa_variedade/areas/01_materiais.md, §2.2, §2.3, §6, §8, §9 e §13). Só números e textos. O que é segredo mora em tabelas_segredo.MATERIAIS.

AS CINCO RESPOSTAS (o contrato, §9):
1. O que muda na mão do jogador? Ele olha o ermo antes de cavar: escora ou arrisca, poda ou arranca, chama quem tem mão ou perde a unidade. E na oficina junta duas matérias sem saber o que sai, e a
   escória lhe responde.
2. O que é ruim nela? O veio alto acaba e não volta; quem tira com mão curta destrói; quem arranca fecha a porta para sempre; toda liga tem uma virtude com o preço colado nela.
3. Quem mais quer? A cobiça: quem pergunta, vende ou manda buscar conta ao mundo o que tem, e alguém vem. O vizinho poda antes dele, a banca vende o que ele não achou, o rival acha a liga primeiro.
4. O que combina e o que briga? O par de essências decide: igual estica, vizinha fala por dois, distante troca o defeito, oposta tem duas caras. E alguns pares, com o gesto certo, dão metal novo.
5. Que história nasce? Cada liga tem quem a descobriu, e as sem dono levam o nome do primeiro que acertar. A peça roubada tem cara, a encomenda pode não chegar, e o enviado que não volta tem família.
"""

# ---------- achar ----------
VER = {1: 1 / 5, 2: 1 / 28, 3: 1 / 50, 4: 1 / 90}      # a chance, por bloco no ermo (ou por sala nova), de ver o sinal de UMA matéria dali; do Lendário (5) para cima, só por pista
TETO_GERADO = {1: 2, 2: 2, 3: 3, 4: 3}      # quantas cabem num veio de mundo gerado, quando a lista das matérias não o diz
MINIMO_NO_ERMO = (2, 2)      # quantas matérias Incomuns e Raras tem, ao menos, cada ermo (se o chão dele as cria): no mundo do save, e num mundo gerado
VER_MAX = .4                 # quem já conhece dobra, o anão dobra no metal, e nunca passa disto
METAL_VOLTA = {1: 60, 2: 120}      # dias por unidade, em média; o metal Épico para cima não volta
VOLTA_SEMPRE = {'ferro-de-amanhã': 182}      # o que cresce sozinho, mesmo sendo alto
NASCE_NO_CEU = {'fio-de-trovão': ('chuva', 1, 12)}      # matéria que o céu põe: (o céu, o teto, 1 em tantos dias desse céu), nos ermos de `onde`
NASCE_NA_PLANTA = {'carvalho-do-raio': ('chuva', 40)}      # a planta que volta com o céu, e não com os dias: 1 em tantos

# ---------- tirar ----------
BLOCOS = (1, 1, 1, 2, 3, 4, 4)      # blocos por unidade, pela categoria (o 0 não se usa)
CONTRA = (0, 40, 45, 52, 62, 71, 79)
MAO = (0, 2, 4, 4, 6, 8, 8)         # a mão pedida NÃO tranca: cada 2 que falta soma FALTA, e quem falha com mão a menos destrói 1
FALTA = 6
PREPARO = 4                  # cada escora (metal) ou preparo (planta): tanto a menos no número
ESCORAS = 3
FUNDO = 10                   # falhar por tanto, numa planta: acontece o perigo dela
MAO_DE_CASTA = {'druida': ('planta', 6), 'bruxa': ('peçonha', 6)}      # a bruxa também no brejo
MAO_DO_BICHO = {1: 2, 2: 4, 3: 6, 4: 6, 5: 8}      # a mão de caça que a condição do despojo pede
ARRANCOU_FALA = (-2, -8)     # o que druida e benzedeira tiram na fala, por arrancada, e o fundo disso
NOTICIA = .25                # por unidade Épica ou acima
DISPUTA_DIAS = 7             # sem a área dos lugares: alguém tira 1 a cada tantos dias

# o que cada preparo escrito na planta quer de verdade: (que tipo de coisa, o quê). bem: na carga de alguém da companhia (gasta: some 1); junto: gente a mais; papel: gente deste papel; ceu: o céu agora;
# seco: sem chuva nem lama; estacao; dia: bloco claro; sabe: uma página do caderno que comece assim; veste: peça ou matéria de couro à mão; arma: ferramenta sem nome; sem_mana; nunca_arrancou; sempre
PREPAROS = {
 'corda': ('bem', 'corda', 0), 'segunda pessoa': ('junto', 1), 'dia de lama': ('ceu', ('lama',)), 'dia seco': ('seco',), 'luva': ('veste', ('couro', 'pano')), 'saco de pano': ('bem', 'pano', 1), 'dia sem vento': ('nao_ceu', ('vento',)),
 'água por perto': ('ceu_ou_rio', ('chuva', 'lama')), 'dia sem chuva': ('nao_ceu', ('chuva',)), 'isca de carne': ('bem', 'comida', 1), 'luva grossa': ('veste', ('couro',)), 'inverno': ('estacao', ('inverno',)),
 'roupa de frio ou couro de inverneira': ('veste', ('couro', 'pano', 'couro-de-inverneira')), '3 de sal': ('bem', 'sal', 3), 'saber a noite': ('sabe', ''), 'alavanca': ('bem', 'madeira:0', 0), 'saber de quem é': ('sabe', '@nome'),
 'água benta': ('bem', 'água benta', 1), 'sacerdote junto': ('papel', ('sacerdote',)), 'uma vela para deixar no lugar': ('bem', 'tocha', 1), 'lenço com barrilheira': ('bem', 'barrilheira:1', 1), 'coveiro junto': ('papel', ('coveiro', 'sacerdote')),
 'ninguém com Mana na companhia': ('sem_mana',), 'ferro comum': ('arma',), 'saber de quem era a magia': ('sabe', '@nome'), 'inverno: dorme (-12 no número, e só acorda na primavera)': ('estacao', ('inverno',), 12), 'fumaça': ('bem', 'lenha', 1),
 'antídoto tomado': ('bem', 'antídoto:0', 1), 'ouvir de alguém dali o nome de um morto': ('sabe', '@nome'), 'ir de dia': ('dia',), 'maré baixa': ('sabe', ''), 'rede fina': ('bem', 'pano', 0), 'saber a praia': ('sabe', ''),
 'druida junto': ('papel', ('druida',)), 'nenhum arranca seu': ('nunca_arrancou',), 'contar-lhe uma novidade': ('sempre',),
}
# o perigo de cada planta, quando se falha por FUNDO ou mais: pv (fração do máximo), ferida (parte), doença (
PERIGO = {
 'carvalho-do-raio': dict(ferida='braços'), 'barrilheira': dict(cansaco=1), 'pinho-da-queimada': dict(ferida='braços'), 'amieiro-afogado': dict(pv=.15, larga=True), 'boca-do-brejo': dict(ferida='braços'), 'flor-da-geada': dict(pv=.10),
 'osso-de-gigante': dict(noticia=True), 'candeia-de-cova': dict(alarme=1), 'erva-andeja': dict(cansaco=1), 'chapéu-de-coveiro': dict(pv=.10, cansaco=2), 'lírio-cego': dict(mana=True), 'vespeiro-azul': dict(pv=.25), 'roseira-da-penha': dict(ferida='braços'),
 'âmbar-de-véspera': dict(cansaco=2), 'avô-da-mata': dict(cansaco=3), 'cerne-verde': dict(noticia=True), 'osso-de-alba': dict(noticia=True), 'leite-de-surucucu': dict(pv=.15, cansaco=1), 'seda-surda': dict(pv=.10),
 'cálamo-de-grifo': dict(pv=.20), 'pele-da-corça-branca': dict(cansaco=1),
}
# a matéria de bicho: o que se lê do corpo e do bloco. n: quantas; escuro/estacao: quando; bando: mortos da espécie no mesmo despojo; vivo: não sai do corpo morto (vem por outra porta); nao: o que não pode ter havido
BICHO = {
 'couro-do-guia': dict(n=1, bando=3), 'couro-de-inverneira': dict(n=2, estacao=('inverno',), outono_tarde=True), 'goela-de-harpia': dict(n=1), 'leite-de-surucucu': dict(n=1, vivo=True), 'cálamo-de-grifo': dict(n=2),
 'pele-de-pantera': dict(n=1, escuro=True), 'seda-surda': dict(n=1, vivo=True), 'pele-do-lobisomem': dict(n=1, escuro=True), 'pele-de-trasgo': dict(n=1, sem_fogo=True), 'pele-da-corça-branca': dict(n=3, vivo=True),
}
# a matéria que se tira do bicho VIVO mora no ermo dele como um veio: (a espécie, de quantos em quantos dias volta 1, quantos têm de viver ali)
VIVOS_DO_BICHO = {'leite-de-surucucu': ('surucucu', 30, 1), 'seda-surda': ('aranha', 30, 3), 'cálamo-de-grifo': ('grifo', 364, 1)}
CAT_DO_CORPO = {}      # quando a categoria da matéria não é a do corpo de onde sai (nenhuma, nesta lista: a pele Rara é do bicho Raro)
CRU_PERDE = {'erva': 20, 'peçonha': 30}      # dias em que a unidade crua de planta mole e de peçonha ainda presta (na tina, ou na câmara fria, o dobro)
SINAL_ESPALHA = {'ferro-da-outra-margem': 'espelho'}      # uma conta só, espelhada em todos os ermos que a têm

# ---------- a ferramenta que fala ----------
# O nível de cima toma o lugar do de baixo. Aqui só há o que o jogo faz: a linha None espera outra parte (COLETA_ESPERA), e até lá a ferramenta desse nível fala como a do nível de baixo (materiais_mundo.colhe).
COLETA_ESS = {   # essência: (sussurro, voz, lei)
 'fogo': ('no ermo, à noite, metade da chance de aparecer bicho', 'o metal que se tira no inverno sai em qualquer estação', None),
 'gelo': ('planta e peçonha cruas duram o dobro na carga', 'uma vez por saída: a parte rara do bicho sai inteira, mesmo com a mão curta', None),
 'raio': ('dobra a chance de ver sinal de metal (até 2 em 5)', 'uma vez por saída: um bicho até Incomum à sua frente cai atordoado, e não há luta', 'metal: 1 bloco a menos por unidade (mínimo 1)'),
 'terra': ('conta quantas unidades há em cada veio que você já viu', 'falhar com a mão curta não estraga unidade nenhuma', 'uma vez a cada 28 dias: um metal que volta devolve 1 na hora'),
 'vento': ('sabe o céu dali por três dias', 'na serra, tira-se com a Agilidade, se ela for a maior', None),
 'peso': ('o bloco de metal que falha rende 1 de metal Comum, se há ali', 'uma vez por saída: tira 2 num bloco, e um bicho dali vem ver o barulho', None),
 'água': ('o trato que pede água corrente se faz em qualquer lugar', 'no brejo, o perigo de tirar não acontece', None),
 'sal': ('nada se estraga na sua carga: nem comida, nem planta crua', None, None),
 'luz': ('+4 para achar rastro', 'uma vez por saída: mostra a armadilha do chão da sala antes de alguém pisar', 'a hora e a noite da janela não trancam matéria nenhuma'),
 'sombra': ('metade dos bichos que apareceriam de surpresa não vê você chegar', 'uma vez por saída: passa por um guardião que dorme sem o acordar', 'o que você tira não vira notícia nem cobiça'),
 'som': ('uma vez por saída: chama um bicho que mora ali, e ele vem no bloco seguinte de procura', None, 'uma vez a cada 28 dias: tira até 3 de um veio de metal num bloco, e a notícia corre, certa'),
 'silêncio': ('trabalhar no ermo não chama bicho', 'uma vez por saída: o perigo de tirar uma planta não acontece', 'o perigo de tirar não acontece, nem a você nem aos seus'),
 'vida': ('a planta que você já viu volta na metade do prazo', None, 'uma vez a cada 28 dias: leva tudo de uma planta sem a matar, e ela volta de uma em uma'),
 'podridão': ('sabe quem morreu no lugar, e há quantos dias', 'a planta que você já viu volta em um terço do prazo', None),
 'tempo': ('sabe o dia em que cada coisa dali volta ou abre', 'uma vez por saída: tira 1 até 7 dias antes da janela', 'uma vez a cada 28 dias: tudo o que volta ali, e você já viu, devolve 1 na hora'),
 'sorte': ('bloco de metal que falha: 1 em 4 de sair 1 de metal Comum, se há ali', 'uma vez por saída: a armadilha que ia pegar você emperra', 'uma vez a cada 28 dias: diga uma matéria do caderno; se há ali, vê-se; se não, sabe o ermo vizinho que a tem'),
 'passagem': ('1 bloco a menos na ida a um ermo (mínimo 1)', 'desce à masmorra direto para a sala vazia mais funda que você já pisou', None),
 'espinho': ('em floresta e brejo ninguém pega você de surpresa', 'uma vez por saída: a luta com um bicho até Raro abre com ele preso por duas rodadas', 'ladrão nenhum mexe na sua carga sem acordar você'),
 'vazio': ('a runa de masmorra não pega você', 'uma vez por saída: a runa que ia disparar se apaga, e não pega ninguém', 'runa de masmorra não pega nem você nem os seus'),
 'elo': ('cada pessoa que vai junto soma 1 para tirar (até 2)', 'cada pessoa que vai junto soma 2 para tirar (até 4)', None),
 'veneno': ('erva e peçonha não o ferem ao tirar', None, None),
 'sangue': ('+5 para seguir o sangue do bicho ferido', None, None),
 'fome': ('de cada duas refeições suas tiradas da carga, uma não gasta comida', None, 'comer da carga não gasta comida, nem a sua nem a de quem vai junto'),
 'mente': ('lê o bicho que viu você: se vai investir, e se corre atrás', 'procurar rastro no escuro não custa nada a mais', 'uma vez a cada 28 dias: o bicho à sua frente, se não é chefe, ouve um pedido e vai embora'),
}
COLETA_USO = {   # as que têm conta: S, uma vez por saída; M, uma vez a cada 28 dias. As outras valem sempre
 ('gelo', 2): 'S', ('raio', 2): 'S', ('peso', 2): 'S', ('luz', 2): 'S', ('sombra', 2): 'S', ('som', 1): 'S', ('silêncio', 2): 'S', ('tempo', 2): 'S', ('sorte', 2): 'S', ('espinho', 2): 'S', ('vazio', 2): 'S',
 ('terra', 3): 'M', ('som', 3): 'M', ('vida', 3): 'M', ('tempo', 3): 'M', ('sorte', 3): 'M', ('mente', 3): 'M'}
COLETA_SOZINHA = {('gelo', 2), ('luz', 2), ('sombra', 2), ('sorte', 2), ('espinho', 2), ('vazio', 2)}      # as de conta que agem sem ninguém pedir, na primeira ocasião
COLETA_ESPERA = {   # o que o desenho quer e ainda não há onde pendurar: (o que será, o que falta). Nenhuma peça sã de hoje chega a estes níveis nestas essências (medido na prova MM1)
 ('fogo', 3): ('calor, fumaça e lava de lugar não lhe tiram vida', 'os lugares que ferem'), ('gelo', 3): ('rio e lago não atrasam a companhia', 'os rios no caminho'), ('vento', 3): ('queda não lhe tira vida', 'a queda nos ermos'),
 ('peso', 3): ('carga nenhuma atrasa a viagem', 'o peso da carga na estrada'), ('água', 3): ('entre dois lugares de rio, metade dos blocos', 'os rios no caminho'), ('sal', 2): ('sem vida não entra no acampamento', 'os sem vida na estrada'),
 ('sal', 3): ('abre uma sala selada e ninguém ali acorda', 'as salas seladas'), ('som', 2): ('na porta, sabe se a sala ao lado está vazia', 'a escuta da masmorra'), ('vida', 2): ('um bicho manso vigia a noite', 'os bichos mansos'),
 ('podridão', 3): ('um corpo enterrado no veio faz a planta voltar hoje', 'o que se faz com os corpos'), ('passagem', 3): ('tira de uma sala vizinha sem entrar nela', 'as paredes da masmorra'), ('elo', 3): ('um dos seus larga o que faz e vem', 'as companhias'),
 ('veneno', 2): ('a isca mata uma toca até Incomum', 'as tocas por fora da luta'), ('veneno', 3): ('a peçonha tirada com ela cura o próprio veneno', 'os venenos'), ('sangue', 2): ('o maior predador dali vem até você', 'os hábitos dos bichos'),
 ('sangue', 3): ('uma gota diz a direção de um parente de quem sangrou', 'os parentes no mapa'), ('fome', 2): ('bicho faminto o segue sem atacar, por 1 de comida', 'os bichos mansos')}
LUZ_RASTRO = 4; SANGUE_RASTRO = 5; ELO_AJUDA = {1: (1, 2), 2: (2, 4)}      # as somas das que somam (elo: por pessoa, e o máximo)

# ---------- o casamento e o cadinho ----------
CASAMENTO = {
 'igual':    dict(vozes='[(e, n)]', mao=2, efeitos=0, regra='A MATÉRIA ESTICA: a alma pode ser até METADE da matéria, uma categoria abaixo, sem baixar a obra. No coro a peça conta por duas.', defeito='o do corpo', resposta='a de sempre: uma essência só'),
 'vizinha':  dict(vozes='[(e1, n), (e2, max(1, n-1))]', mao=4, efeitos=-1, regra='DUAS VOZES: a alma fala um nível abaixo (na Incomum e na Rara, onde não há nível abaixo, ela fala na luta só nas rodadas pares, e vale metade), e a peça nasce com um efeito sorteado a menos. Se o dado não deu efeito nenhum, a alma não coube: fica só a do corpo, e a tela diz. Não aceita núcleo (e por isso para na Rara).', defeito='o do corpo E o da alma, inteiro: o trato só abranda o do corpo', resposta='dois defeitos conhecidos: usa-se um contra o outro'),
 'distante': dict(vozes='[(e1, n)]', mao=4, efeitos=0, regra='TROCA DE DEFEITO: só o corpo fala, mas quem cobra é a alma. Não aceita núcleo (e por isso para na Rara).', defeito='só o da alma, inteiro', resposta='a RESPOSTA do corpo segue valendo, e o defeito da alma é o novo ponto fraco'),
 'oposta':   dict(vozes='[(e1, n), (e2, n)], uma por vez', mao=6, efeitos=0, regra='DUAS CARAS: na luta o corpo fala na rodada ímpar e a alma na par; fora dela, o corpo de dia e a alma nos blocos escuros. Não aceita núcleo (e por isso para na Rara).', defeito='na luta, o de quem fala; fora dela, os dois; e cada crítico, dado ou levado, tira 1 de durabilidade a mais', resposta='contar as rodadas: segurar a ruim e bater na outra'),
}
GESTOS = {   # um por tentativa. grupo: o que a escória denuncia quando o gesto erra
 'carvão': dict(grupo='coisa', pede='2 de carvão por par', diz='fogo alto, sem poupar'), 'sal': dict(grupo='coisa', pede='2 de sal por par', diz='salga antes de juntar'), 'benta': dict(grupo='coisa', pede='1 de água benta por par', diz='apaga na água benta'), 'sangue': dict(grupo='coisa', pede='10% do PV de quem funde', diz='a primeira gota é sua'),
 'noite': dict(grupo='hora', pede='um bloco de noite', diz='só com a luz da brasa'), 'céu': dict(grupo='hora', pede='chuva, vento ou neblina agora', diz='abre o telhado'), 'sozinho': dict(grupo='gente', pede='ninguém junto, nem ajudante', diz='manda todo mundo sair'), 'a-dois': dict(grupo='gente', pede='alguém presente e de acordo', diz='quatro mãos no mesmo cabo'),
}

# ---------- as ligas ----------
# o registro tem a forma do registro de MATERIAL (tabelas_materiais as junta à lista no fim): de='liga', grupo='liga', sem trato, sem veio, sem segundo poder
LIGA = {}
VISTO = {'metal': 'metal de duas cores', 'madeira': 'madeira tratada', 'osso': 'osso tisnado', 'couro': 'couro frio'}
def _l(k, nome, base, cat, essencia, uso, por, preco, sinal, virtude, defeito, resposta, quer, lei={}):
    LIGA[k] = dict(nome=nome, base=base, cat=cat, essencia=essencia, uso=uso, por=por, preco=preco, sinal=sinal, virtude=virtude, defeito=defeito, resposta=resposta, quer=quer, lei=lei, de='liga', grupo='liga',
                   visto=VISTO[base], segunda=None, g=(), anula=resposta, trato=None, vivo=False, onde=(), janela=None, dono=None, sabe=(), nega=(), sobre='', tira=None, so_ele=None, na_mao=None)
_l('latão-de-pregoeiro', 'latão de pregoeiro', 'metal', 1, 'som', 'escudo, elmo', 'Gil Pregoeiro, de Castro do Sal', 1.2, 'responde quando alguém grita na rua', '1 ação, uma vez por luta: bate nele. Cada inimigo a até 2 casas que ouve testa a Vontade contra a sua; quem falha só pode atacar você até o fim da rodada seguinte',
   'na masmorra, soma 1 ao alarme; no ermo, a chance de aparecer bicho dobra no bloco seguinte', 'surdo, calado e sem vida não atendem', 'capitão de guarda e carrasco')
_l('bronze-tardio', 'bronze tardio', 'metal', 2, 'tempo', 'arma', 'Celidônia, sineira da Charneca dos Sinos', 1.4, 'bate-se nele, e o som vem depois', 'o golpe que fere deixa um eco na CASA do alvo: no começo da rodada seguinte, quem estiver nela leva 40% daquele dano. Um eco por arma', 'o eco não escolhe: fere você e os seus', 'sair da casa', 'quem caça bicho grande e lento')
_l('ferro-gêmeo', 'ferro gêmeo', 'metal', 2, 'elo', 'qualquer', 'os irmãos Osvino e Osmira, de Pedra Velha', 1.5, 'dois pedaços na mesma caixa amanhecem encostados', 'cada peça dele se liga à anterior da mesma mão que ainda está sem par. Na alvorada, quem leva uma sabe da outra: em que lugar está, se alguém vivo a leva, se está ferido',
   'vale para os dois lados: quem leva a outra, se souber o que tem, sabe de você', 'peça de vazio em quem leva; ou refundir uma, e a outra emudece', 'credor, espião, pai de soldado', {'r_quitania': 'taxado'})
_l('ouro-de-feirante', 'ouro de feirante', 'metal', 2, 'sombra', 'qualquer', 'Gil Dourado, enforcado em Vale do Corvo', 1.6, 'bonito demais para o peso', 'a peça PARECE uma categoria acima (até Épica) a quem a examina, avalia ou compra: o preço é o da falsa', 'o primeiro desgaste em luta descasca; não aceita sinete nem nome. Vendida, 8% por semana de ser descoberta: o comprador lembra (peso −4), a fama cai, a guarda cobra a diferença',
   'luz, o risco na pedra, quem lê peça', 'golpista; casa falida que precisa parecer rica', {'r_hoje': 'proibido', 'r_orvalia': 'proibido', 'r_quitania': 'proibido', 'r_grundar': 'proibido', 'r_mares': 'taxado'})
_l('amieiro-de-parteira', 'amieiro de parteira', 'madeira', 2, 'vida', 'arco, besta, lança', 'Damiana, parteira de Várzea Brava', 1.4, 'o corte do canivete fecha', 'uma vez por rodada, acerta de propósito um aliado que aceita: em vez de ferir, faz nele a poção que está na lâmina ou na flecha, inteira. Sem poção, estanca um sangramento', 'veneno passado nele vira água', 'derrubar quem atira, ou tapar a linha até o ferido', 'capelão de guerra')
_l('osso-de-fogueira', 'osso de fogueira', 'osso', 2, 'fogo', 'foco', None, 1.3, 'a lenha perto dele some mais depressa', 'uma vez por rodada, paga o feitiço de fogo queimando o que você carrega em vez de Mana: lenha ou matéria Comum de madeira, erva ou osso vale 1, Incomum 3, Rara 6', 'sem nada para queimar, o feitiço de fogo custa 1 de Mana a mais', 'encharcar: molhado, não queima', 'mago pobre, incendiário', {'r_orvalia': 'taxado'})
_l('ferro-de-penhor', 'ferro de penhor', 'metal', 2, 'fome', 'martelo de forja', 'mestre Guiomar, de Ermida Verde', 1.6, 'o prego que caiu ao lado amanhece mais fino', 'FORJA FIADO: a obra abre com até metade da matéria faltando (no máximo 3 unidades, só matéria sem nome, até Rara). Da peça pronta, 30 dias para pagar o que faltou e mais 1, em qualquer forja; até lá ela não se vende nem se dá, e sem pagar ela enferruja. Uma dívida por vez',
   'passou do prazo, a peça vira ferrugem onde estiver, em qualquer mão: vendida, o dono lembra (peso −5) e quer a prata de volta', 'comprar o metal da praça até o prazo', 'todo ferreiro sem prata; todo banqueiro', {'r_quitania': 'sagrado', 'r_hoje': 'taxado'})
_l('ferro-semente', 'ferro-semente', 'metal', 2, 'vida', 'ferramenta de coleta', None, 1.6, 'ferrugem verde, que cresce para o lado da luz', 'PLANTA: enterra 2 de um metal, madeira ou erva (até Raro sem nome, até Incomum de nome) num ermo onde aquilo nasce. Em 91 dias há ali 3 a 5. Uma cova por vez',
   'qualquer um pode colher: 4% por semana de alguém achar, 10% se mais alguém sabe; e −3 na coleta de metal sem nome', 'sal na cova mata; seguir quem planta', 'quem vive da mina teme quem planta', {'r_grundar': 'proibido'})
_l('aço-de-neblina', 'aço de neblina', 'metal', 2, 'vento', 'arma', 'mestre Borda, de Várzea da Névoa', 1.4, 'sua quando muda de mão', 'o primeiro golpe que fere em cada luta, e depois todo crítico, solta névoa na casa do alvo e nas vizinhas até o fim da rodada seguinte: tiro e feitiço mirado não atravessam, e quem sai de dentro dela não é perseguido', 'os seus arqueiros também não veem; no calor não solta nada', 'vento desfaz, luz acha quem está dentro', 'emboscada de estrada, guarda-costas')
_l('aço-anzol', 'aço anzol', 'metal', 3, 'espinho', 'arma', 'Bastião do Arpão, dos portos', 1.5, 'gruda na luva', 'o ferido fica FISGADO por 3 rodadas (um por vez). Se ele anda, foge, salta ou voa, você pode ir junto, de graça, para a casa ao lado dele', 'se o alvo é maior que você, ou é empurrado, você vai mesmo sem querer', '1 ação corta a linha, e nesta luta ela não pega mais em quem a cortou; estar ancorado', 'caçador de recompensa')
_l('couro-de-defunto', 'couro de defunto', 'couro', 3, 'silêncio', 'veste', 'Fuas Coveiro, da Ribeira da Névoa', 1.4, 'frio do lado de dentro', 'OS MORTOS O TOMAM POR UM DELES: sem vida que não manda em outros não o escolhe por alvo enquanto você não ferir ninguém nesta luta', 'gente também sente: −2 na fala; e a cura de fé rende metade em você', 'o morto que manda (necromante, vampiro) vê e aponta', 'ladrão de cripta', {'r_hoje': 'taxado'})
_l('osso-de-responso', 'osso de responso', 'osso', 3, 'mente', 'talismã, amuleto', 'frei Anselmo, de Ermida Verde', 1.6, 'perto dele, lembra-se de um nome', 'uma vez a cada 7 dias, UMA pergunta a um morto de até 3 dias, com o corpo presente: quem o matou; o que mais lhe pesava; ou o que escondia (carga, dívida, lugar). A resposta é a verdade dele',
   'naquela noite o morto pergunta também, e o sono não descansa; a cada três perguntas, um deles pede uma coisa, com 14 dias: ignorado, todo sono rende menos até pagar', 'sal na boca do morto, ou queimar o corpo', 'capitão com crime sem dono, viúva, assassino', {'r_hoje': 'proibido', 'r_orvalia': 'taxado'})
_l('estanho-do-dado-guardado', 'estanho do dado guardado', 'metal', 4, 'sorte', 'martelo de forja', 'mestre Ninkel, de Várzea Brava', 1.6, 'a lasca cai sempre do lado que você não disse', 'GUARDA A SORTE: antes de rematar, você sacrifica o dado do acaso da obra: ele rola, fica no martelo à vista, e a obra leva 1 no lugar. Outra obra, até uma categoria acima, pode usá-lo em vez de rolar o dela. Guarda um só; uma vez por 30 dias', 'guardado mais de 91 dias, sai sozinho na próxima obra', 'nada salva a obra sacrificada: ela nasce pior, com o seu nome', 'mestre velho com uma obra só pela frente', {'r_grundar': 'proibido'})
_l('aço-de-trégua', 'aço de trégua', 'metal', 5, 'silêncio', 'arma', None, 1.6, 'duas pessoas discutem perto dele e se calam', '1 turno inteiro: finca-se a arma no chão. Enquanto ela estiver ali, ninguém que entende palavra começa golpe nem feitiço de ferir a até 6 casas: nem os seus, nem você. A cada rodada, quem quiser quebrar testa 2d20 + Vontade contra 21 + a sua. Abre a conversa no meio da luta (render, trocar, pagar, ir embora)',
   'quem finca está de mãos vazias: pegá-la custa 1 ação e desfaz a trégua; se for você, ou um dos seus, quem fere primeiro, a peça nunca mais obedece à sua mão', 'bicho, louco e sem vida não entendem palavra; de fora das 6 casas ainda se atira', 'quem quer paz, e quem vive de guerra', {'r_hoje': 'sagrado'})

# em que peça a virtude de cada liga fala: o uso (tabelas_essencias.USOS), a parte coberta, a forma da ferramenta. Nas outras peças vale só a essência
ESPERA = {'aço-de-neblina': ('reacoes', 'nevoa', 'enquanto a névoa não sobe neste mundo, ela só sua, e disto nada acontece')}      # a virtude que outra parte acende: (o módulo, a função, o que a tela diz até lá)
VALE_EM = {'latão-de-pregoeiro': ('escudo', 'cabeça'), 'bronze-tardio': ('arma',), 'ferro-gêmeo': ('tudo',), 'ouro-de-feirante': ('tudo',), 'amieiro-de-parteira': ('arco', 'besta', 'lança'), 'osso-de-fogueira': ('foco',),
           'ferro-de-penhor': ('martelo',), 'ferro-semente': ('coleta',), 'aço-de-neblina': ('arma',), 'aço-anzol': ('arma',), 'couro-de-defunto': ('veste',), 'osso-de-responso': ('foco', 'amuleto'),
           'estanho-do-dado-guardado': ('martelo',), 'aço-de-trégua': ('arma',)}
# os números das virtudes que agem na luta
PREGAO = dict(casas=2, ate=1)                # o latão: quem falha a Vontade só ataca quem bateu, até o fim da rodada seguinte
ECO = .40                                    # o bronze tardio: a parte do dano que volta na casa do alvo
FISGA = 3                                    # o aço anzol: as rodadas
TREGUA = dict(casas=6, contra=21)            # o aço de trégua
FOGUEIRA = {0: 1, 1: 3, 2: 6}                # o osso de fogueira: quanto vale de Mana cada unidade queimada, pela categoria
DEFUNTO_FALA = -2; DEFUNTO_FE = .5           # o couro de defunto: na fala, e a cura de fé
PENHOR = dict(max=3, dias=30, juro=1)      # os dias correm desde que a peça nasce
PARENTE = dict(chance=1 / 3, dias=14, paga=2.0, devolve=6, pagou=3, nega=-5, amigo=4)      # o ferro de ceifa: um parente o reconhece (uma vez por lugar); paga = tantos preços da matéria. amigo: a roseira com o nome gravado
COVA = dict(gasta=2, dias=91, da=(3, 5), acha=.04, sabem=.10, coleta=-3)
VAZA = dict(dias=91, chance=.25, feira=5)    # a liga que se copia; com tantos em `sabem`, chega à feira a preço 1,0
FEIRANTE = dict(descobre=.08, peso=-4)       # o ouro de feirante vendido: por semana, e o que o comprador lembra
DADO = dict(cada=30, sai=91)                 # o estanho do dado guardado
RESPONSO = dict(cada=7, morto=3, prazo=14, esmola=5, cansa_ate=6, mata=('rival',))      # mata: os eventos fora da luta em que o outro nome é o de quem matou
CADINHO = dict(base=28, cat=6, perto=4, pares=3)      # contra 28 + 6 por categoria; falhou por até 4, um par a menos; por mais, perde tudo
CADINHO_MAO = {1: 2, 2: 4, 3: 6, 4: 6, 5: 8}
FAMA_LIGA = 10

# ---------- obter sem cavar ----------
PRECO_ALTO = {3: 500, 4: 1500, 5: 5000}      # por unidade de metal, do Épico ao Lendário; o Mítico não tem preço
PRECO_PARTE = {'metal': 1, 'couro': 2 / 3, 'madeira': 2 / 3, 'erva': 2 / 3, 'peçonha': 2 / 3, 'osso': 1 / 3}
PROIBIDO_VALE = 2.5                          # sem loja: a mão errada, que é pessoa com nome e bolsa
BANCA = dict(cada=14, lotes=(2, 3), n={1: (2, 5), 2: (1, 3)}, falso=1 / 6)      # lotes: (nas outras, na capital)
ENCOMENDA = dict(sinal=.40, dias=20, chega=.55, atrasa=.25, volta=.13, mais=30)      # o que sobra (7%): a caravana foi roubada
MANDAR = dict(base=.35, mao=.10, guia=.10, mapa=.10, cura=.05, perigo=-.12, cat=-.08, entre=(.10, .80), morre=.04)      # mao: por grau acima de 4; perigo: por grau acima de 1; cat: acima de Raro
MANDA_TRAZ = (1, 3); MANDA_DIARIA = 6; MANDA_ESCONDE = 40      # quantas traz; a prata por dia (comida e diária), adiantada; abaixo deste afeto, quem quer prata esconde um terço
MOEDA = {'peça':'uma peça sua, guardada, da categoria do bem', 'favor':'uma missão dele, com prazo', 'página':'uma página do seu caderno que ele não tem', 'passagem':'por um ano, metade do que você tirar dessa matéria, onde for, e de qualquer outra nos ermos do lugar dele', 'segredo':'o segredo de alguém que você descobriu (o traído pode saber: 20%)', 'palavra':'jurar não vender aquilo a outra casa nobre, nem na praça dela, nem a inimigo dele (a um santuário: a ninguém); quebrou, rancor da casa inteira'}
DONO = {'casa nobre':(('palavra','peça'),'segredo'), 'guilda':(('página','peça'),'passagem'), 'santuário':(('favor','palavra'),'peça'), 'povo do ermo':(('peça','passagem'),'página'), 'mercador':(('página','segredo'),'palavra'), 'gente comum':(('peça','página','segredo'),'palavra')}      # quem não é de nenhuma casa quer o que serve amanhã: jura de estranho é ofensa
VALE = {'peça':3, 'favor':2, 'página':1, 'passagem':4, 'segredo':2, 'palavra':2}     # em unidades de matéria Rara; Épica vale 3 Raras, Única 6, Lendária 12
VALE_CAT = {1: .2, 2: 1, 3: 3, 4: 6, 5: 12}
DONO_DE = {'nobre': 'casa nobre', 'senhor': 'casa nobre', 'mestre de guilda': 'guilda', 'sacerdote': 'santuário', 'druida': 'povo do ermo', 'bruxa': 'povo do ermo', 'caçador': 'povo do ermo', 'mercador': 'mercador'}
TROCA_PECA = 40; TROCA_TRAIDO = .20; ROUBO_RECONHECE = .05; ROUBO_ANO = 364      # 5% por categoria, por semana, durante um ano
ROUBO = {'banca': ('escondido', 0), 'oficina': ('gazua', 1), 'cofre': ('desarmar', 2)}      # o teste do ladino e o que soma na categoria

# ---------- a cobiça ----------
COBICA = dict(desde=2, desce=30, oferta=.80, ladrao=1 / 3)      # só do Raro para cima; cai 1 a cada tantos dias sem a matéria na carga
LEI_VE = dict(comum=1 / 6, reino=1 / 2)
TAXA = dict(parte=.10, minimo=5, dias=90)

# ---------- o que o mundo faz ----------
SEMANA = dict(poda={1: .12, 2: .06}, arranca=.25)      # medido: com .25 e .10 (o desenho) o vizinho tira o dobro do que a terra devolve, e em meio ano não há Incomum no chão
CALADO_PRECO = {'chumbo-manso': 1.05, 'cobre-de-brasa': .75, 'aço-da-geada': .85, 'prata-de-salina': 1.5}      # o que a matéria faz na praça que a tem: tudo 5% mais caro (a balança mente); o carvão mais barato; a comida mais barata no verão; e a prata de salina, meio preço acima onde mora mago ou encantador
POVOADO = {'ferro-sineiro': 6, 'ferro-de-soleira': 4, 'cobre-de-brasa': 3, 'aço-da-geada': 3, 'ferro-do-vento': 3, 'chumbo-manso': 1}      # quantas no estoque para a regra do lugar valer; a do sino e a da soleira gastam o que pedem
MESA = dict(tudo=250, veios=3, nome=34)      # a MESA: os bytes desta metade; quantos veios se mostram; e o tamanho de cada nome
RAIZ = dict(n=3, mais=.5, dias=364)          # o cobre de raiz replantado: a madeira e a erva do ermo voltam metade mais depressa por um ano
ESTACAO = dict(liga=.10, leva=1 / 12, feirante=1 / 12, sem_dono=.15)
INIMIGO = {'homem-lagarto': ('ferro-do-brejo', 1 / 2), 'goblin': ('ferro-do-brejo', 1 / 6)}      # quem usa, na luta, a matéria do chão dele, com o defeito junto
CAPITAO = ('ferro-de-ceifa', 1 / 4)
XAMA = ('fio-de-trovão', ('goblin', 'orc'))      # quem lança e é destes povos traz o fio, se ele nasceu num ermo perto e ninguém foi buscar: na chuva, o raio fere-o metade a mais
BREJO_COME = 60                              # o ferro do brejo na mão do inimigo: por cento da durabilidade que sobra ao metal que ele veste
# o que cada um FAZ com a matéria na semana dele: (os papéis, a frase). {q} é a pessoa, {m} o que a mesa vê da matéria, {l} o lugar: nunca a chave, a categoria nem a essência
QUER = {
 'ferro-do-brejo': (('ferreiro', 'caçador'), '{q} bate uma lança de {m} {l}, e reclama do cheiro'), 'ferro-sineiro': (('sacerdote', 'ferreiro'), '{q} pede {m} para o sino do santuário {l}'), 'cobre-de-raiz': (('druida', 'lenhador'), '{q} compra {m} {l} e o leva de volta para o mato'),
 'chumbo-manso': (('mercador',), '{q} guarda {m} debaixo da balança {l}'), 'ferro-de-soleira': (('ancião', 'ferreiro'), '{q} põe {m} de volta na porta de uma casa {l}'), 'estanho-de-corrente': (('caçador', 'mercador'), '{q} prega {m} no casco de um barco {l}'),
 'ferro-ouriço': (('guarda', 'capitão'), '{q} manda pôr {m} na grade {l}'), 'prata-de-salina': (('sacerdote', 'mercador'), '{q} compra {m} {l}, e não diz para que porta'), 'ferro-de-ceifa': (('guarda', 'aventureiro'), '{q} reconhece {m} na mão de um estranho {l}, e fica calado'),
 'cobre-de-brasa': (('ferreiro', 'taverneiro'), '{q} forra o forno com {m} {l}, e o carvão sobra'), 'aço-da-geada': (('taverneiro', 'curandeiro'), '{q} põe {m} na despensa {l}'), 'ferro-do-vento': (('caçador', 'bardo'), '{q} troca de flecha por {m} {l}'),
 'chumbo-doce': (('taverneiro',), '{q} serve um vinho mais doce {l}, e não diz com quê'), 'carvalho-do-raio': (('lenhador', 'sacerdote'), '{q} põe uma viga de {m} na torre {l}'), 'barrilheira': (('benzedeira', 'curandeiro'), '{q} risca a soleira com {m} {l}'),
 'boca-do-brejo': (('mercador', 'bruxa'), '{q} planta {m} na porta do armazém {l}'), 'amieiro-afogado': (('lenhador',), '{q} serra {m} para uma ponte {l}'), 'pinho-da-queimada': (('lenhador',), '{q} vende {m} {l}, e lhe perguntam de onde veio o fogo'),
}
QUER_BASE = {'metal': (('ferreiro', 'mineiro'), '{q} anda atrás de {m} {l}, e paga sem perguntar'), 'madeira': (('lenhador',), '{q} leva {m} {l}, enrolado num pano'), 'erva': (('curandeiro', 'benzedeira'), '{q} pergunta por {m} {l}'),
             'couro': (('coureiro',), '{q} estende {m} no varal {l}, e recolhe antes da noite'), 'osso': (('caçador', 'encantador'), '{q} mostra {m} {l} a quem paga a bebida'), 'peçonha': (('bruxa', 'curandeiro'), '{q} compra {m} {l}, e fecha a porta')}
# o primeiro contato, uma novidade por vez, nesta ordem: (a chave na fila, quem a traz, a frase, o que o Mestre faz com ela)
# o primeiro contato: (a chave, quem o traz, o que se ouve, a matéria que ele passa a conhecer: a contra-prova pede uma conhecida, e sem estas quatro o começo não deduz nada)
AOS_POUCOS = (
 ('torrao', ('mineiro', 'ferreiro'), '{q} mostra dois torrões cinzentos, iguais à vista, e de peso diferente. O pesado tem nome: chumbo manso. Ensina a riscar na pedra, a provar no fogo, e a encostar no que se conhece o que não se conhece', 'chumbo-manso'),
 ('cabo', ('lenhador', 'caçador'), '{q} traz um feixe de cabos, e jura que um deles estala na véspera da chuva: é carvalho do raio, cortado debaixo de trovoada', 'carvalho-do-raio'),
 ('lanca', ('caçador', 'guarda'), '{q} conta que a lança de um bicho do brejo lhe comeu a cota: ferro do brejo, barrento, com cheiro de fruta passada', 'ferro-do-brejo'),
 ('banca', ('mercador',), '{q} abre uma banca de matéria de nome na feira, e tem um lote que não sabe dizer o que é', None),
 ('pele', ('coureiro',), '{q} recusou uma pele que, diz, ainda fecha onde a faca corta', None),
 ('poda', ('benzedeira', 'curandeiro', 'druida'), '{q} pergunta, antes de vender o que sabe, se quem colhe poda ou arranca; e mostra uma erva que estala e arde na língua, a barrilheira', 'barrilheira'),
 ('epico', ('mercador', 'bardo'), '{q} ouviu de um veio que não é da terra, e de gente que já arrumou a mula', None),
)
