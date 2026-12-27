"""tabelas_terras.py — MOTOR 10, A ETAPA DA VARIEDADE: OS LUGARES, OS NÚMEROS (área 13; o desenho: projeto/etapa_variedade/areas/13_lugares.md, seções 2, 3, 4 e 11).
Sem segredo: onde cada lugar fica e o que há por trás dele mora em tabelas_segredo.TERRAS, e só o terras.py o lê.

AS CINCO PERGUNTAS
  1. O que o jogador faz de diferente?  Antes de sair, olha para o lugar e não para o bicho: larga o ferro na boca (Caldeiras), leva quem goste dele (o Fundo do Sino), vai em quatro e calado (o Colo),
     muda a hora, escolhe o que deixa em casa. A lei do aviso lhe dá sempre uma hora de sair de graça: insistir passa a ser escolha dele.
  2. Quando é ruim?  Todo lugar cobra algo que não é PV mesmo quando dá certo (CUSTA): dias de todos os que ficaram fora, uma maré inteira, metade para a Bancada, a voz por dez dias. O preparo de um lugar não serve no outro.
  3. Quem mais quer?  O campo `quer` de cada um. A gente do mundo entra nos mesmos lugares pela mesma conta (terras.ida_npc), chega antes, morre lá, e o nome fica.
  4. Com o que combina, e com o que briga?  A ferramenta de coleta com a essência de `resp`, a roupa de VESTE, o céu, a hora, a lua, o afeto de quem vai. Briga: chapa no calor e na neve, tocha onde falta ar, magia na Terra Calada.
  5. Que história isso conta?  A de quem esteve lá antes (o corpo de um que não voltou é a primeira pista), e a dele: quem ele deixou preso, o que ele deixou no poço, a quem contou do Casal.
"""
CAMPOS = 'nome em forma habitat perigo longe ess onde sinais mede aviso golpe prep resp atos da quer sabe'.split(); TERRA = {}; _t = lambda k, *a: TERRA.__setitem__(k, dict(zip(CAMPOS, a)))
_t('caldeiras', 'as Caldeiras Mansas', 'nas Caldeiras Mansas', 'ermo', 'serra', 2, 2, 'fogo', 'norte de Belogar', ('neve que não pega numa encosta só', 'cheiro de ovo e de forja', 'a fivela queima a barriga'),
   'ferro', 'o cabo do martelo solta fumaça', dict(teste='Vigor', pv=.40, sem_ferro=.15, dur=-.10), ('largar o metal na boca, com alguém de guarda', 'couro molhado', 'ir de noite'), ('fogo', 'gelo'), ('despir', 'forja'), {'cobre-de-brasa': 'veio'},
   'pastor que inverna ali com o rebanho; o ferreiro que descobrir o fogo', ('caçador', 'ferreiro anão'))
_t('lingua', 'a Língua Branca', 'na Língua Branca', 'ermo', 'serra', 3, 2, 'gelo', 'Grundar, acima da Porta da Neve', ('estalo sem trovão', 'água correndo onde não há rio', 'o bordão afunda sem barulho'),
   'própria', 'uma risca fina corre entre os seus pés', dict(teste='Força', pv=.40, estado='preso'), ('sondar com o bordão', 'subir no bloco 1', 'guia da Porta da Neve'), ('gelo', 'vento'), ('atar', 'soltar', 'descer'), {'aço-da-geada': 'veio', 'morto do gelo': 'um por verão'},
   'família que perdeu alguém na passagem; o contrabandista, que a atravessa no inverno', ('ferreiro anão', 'caçador'))
_t('colo', 'o Colo da Véspera', 'no Colo da Véspera', 'recanto', 'serra', 3, 0, 'gelo', 'serra alta', ('cabra que anda sem berrar', 'neve pendurada como telhado', 'o próprio pulso parece alto'),
   'barulho', 'um punhado de neve desce, e para', dict(teste='Agilidade', pv=.45, estado='enterrado'), ('pano nas chapas e nas fivelas', 'combinar os gestos antes', 'até quatro pessoas'), ('silêncio', 'som'), ('gestos', 'gritar', 'cavar'), {'flor-da-geada': 'uma noite por inverno'},
   'casa com senhor doente, druida, boticário: todos na mesma noite', ('curandeiro', 'druida'))
_t('mata', 'a Mata Andante', 'na Mata Andante', 'recanto', 'floresta', 2, 0, 'vida', 'floresta velha', ('a trilha de ontem dá num tronco', 'marca de faca que ele fez, já com casca', 'as suas pegadas, à sua frente'),
   'própria', 'a clareira de onde você veio não está mais lá', dict(refem=True), ('muda ou semente na carga', 'druida junto', 'nada de ferro em árvore'), ('vida', 'passagem'), ('plantar', 'deixar', 'enterrar'), {'avô-da-mata': 'veio', 'cerne-verde': 'veio'},
   'lenhador da coroa, druida, quem precisa sumir', ('druida', 'caçador'))
_t('vela', 'a Galeria da Vela Curta', 'na Galeria da Vela Curta', 'recanto', 'caverna', 2, 0, 'veneno', 'mina morta', ('rato nenhum', 'a chama fica azul e baixa', 'bocejo que não é sono'),
   'própria', 'a vela apaga em pé', dict(teste='Vigor', cai=True), ('fole de forja e dois braços na boca', 'ir às escuras', 'escorar e abrir a segunda boca'), ('vento', 'podridão'), ('ventilar', 'arrastar', 'abafar'), {'azougue-velho': 'veio, só em jarro de barro'},
   'mineiro sem mina; bando que quer sufocar quem está dentro', ('mineiro', 'ferreiro anão'))
_t('calada', 'a Terra Calada', 'na Terra Calada', 'ermo', 'campo', 1, 1, 'vazio', 'perto de uma cidade', ('vagalume que apaga numa linha certa', 'a runa da faca perde a cor', 'a cicatriz coça'),
   'própria', 'a ferida que o santuário fechou começa a abrir', dict(pv=.30), ('pontos e remédio antes, por cima da cura', 'deixar em casa o que é de magia', 'ferro comum na mão'), ('vazio', 'sangue'), ('desfazer', 'enterrar', 'esperar'), {'lírio-cego': 'veio'},
   'quem foge de mago, mago que quer o campo queimado, bando que caça mago', ('curandeiro', 'benzedeira'))
_t('areia', 'a Areia do Avesso', 'na Areia do Avesso', 'ermo', 'campo', 2, 1, 'água', 'costa das Marés', ('gaivota que levanta de uma vez', 'casco de navio a duas léguas da água', 'a areia molha por baixo'),
   'própria', 'a pegada atrás de você já tem água', dict(teste='Agilidade', pv=(.20, .35, .50), perde='carga'), ('estacas com corda', 'catador da terra', 'barco chato a reboque'), ('água', 'tempo'), ('ir', 'largar'), {'âmbar-de-véspera': 'maré grande', 'amieiro-afogado': 'veio', 'madeira:0': 'resto de navio'},
   'catador, cobrador da Mesa, quem acende fogo falso para fazer naufrágio', ('pescador', 'barqueiro'))
_t('fundo', 'o Fundo do Sino', 'no Fundo do Sino', 'mar', None, 3, 0, 'mente', 'mar das Marés', ('sino sem torre', 'a rede sobe com telha', 'ouve-se o seu nome, na voz certa'),
   'própria', 'você não quer subir, e acha isso razoável', dict(fica=True), ('no barco, alguém que goste de você', 'cera nos ouvidos', 'água calma'), ('água', 'elo'), ('descer', 'chamar', 'buscar'), {'bronze-da-maré': 'um por descida'},
   'a Mesa, viúva de afogado, fundidor de sino', ('barqueiro', 'pescador'))
_t('mar', 'o Mar Aberto', 'no mar', 'mar', None, 2, 0, 'sal', 'as rotas de barco, longe da terra', ('o piloto para de contar história',), 'própria', 'o piloto olha para trás, e a terra já não está lá', None, ('água para o dobro dos dias', 'piloto da rota', 'carga atada'), ('água', 'vento'), (), {},
   'todo mundo que está no barco', ('barqueiro',))
_t('posto', 'o Posto do Último Guarda', 'no Posto do Último Guarda', 'recanto', 'ruína', 1, 0, 'elo', 'porta de uma ruína', ('fumaça de sopa numa ruína', 'lança areada, chapa sem ferrugem', '"Senha?", numa voz de oitenta anos'),
   'própria', '"é a segunda vez que o senhor me pede"', dict(luta='guarda'), ('saber de que casa era', 'levar comida', 'ir desarmado'), ('elo', 'mente'), ('senha', 'render', 'verdade', 'enganar'), {'o que ele guarda': '?'},
   'o povoado que lhe leva sopa; quem quer a porta aberta', ('ancião', 'escriba'))
_t('cratera', 'o Buraco da Estrela', 'no Buraco da Estrela', 'ermo', 'campo', 2, 2, 'vazio', 'onde cair', ('clarão que o reino inteiro viu', 'gado que não dorme', 'fogueiras de gente que não se fala'),
   'própria', 'alguém contou as unidades em voz alta', dict(luta='todos'), ('chegar com comida para outros', 'palavra dada a um grupo antes', 'quatro de guarda'), ('vazio', 'terra'), ('lei', 'dividir', 'sair'), {'ferro-de-estrela': 'evento'},
   'coroa, anões, magos, bando, e o dono do pasto', ('todo mundo',))
_t('campo', 'o Campo dos Dois Lados', 'no Campo dos Dois Lados', 'recanto', 'campo', 2, 0, 'sangue', 'campo de guerra velha', ('trigo que nasce em fileira', 'neblina que chega marchando', '"de quem és?", dos dois lados'),
   'própria', 'a pergunta já veio, e só vem mais uma vez', dict(luta='mortos'), ('saber as cores das duas casas', 'sacerdote junto', 'ir de dia e sair antes da neblina'), ('som', 'elo'), ('lado', 'quem_venceu', 'paz'), {'ferro-de-ceifa': 'veio'},
   'as duas casas, por vergonha; o coveiro; quem vende espada velha', ('ancião', 'coveiro'))
_t('passo', 'o Passo da Outra Margem', 'no Passo da Outra Margem', 'recanto', 'caverna', 2, 0, 'passagem', 'duas bocas longe uma da outra', ('vento que entra e não sai', 'a luz do fundo tem outra hora do dia', 'passos, no seu ritmo, vindo'),
   'solidão', 'os seus passos continuam depois que você para', dict(teste='Vontade', pv=.30, boca_errada=True), ('combinar a hora com alguém da outra boca', 'fio amarrado fora', 'peso igual ao seu, à espera'), ('passagem', 'espinho'), ('cruzar', 'esperar', 'murar'), {'ferro-da-outra-margem': 'veio, uma conta para as duas bocas'},
   'capitão em guerra, contrabandista, carteiro', ('ferreiro anão', 'ladino'))
_t('lenta', 'a Sala da Areia Lenta', 'na Sala da Areia Lenta', 'recanto', 'caverna', 1, 0, 'tempo', 'fundo de gruta', ('barba por fazer num defunto fresco', 'a gota demora', 'quem ficou fora já comeu duas vezes'),
   'sono', 'a sua sombra chega depois', dict(dias=30), ('alguém fora que o chame', 'entrar dormido em dia', 'recado escrito em casa'), ('tempo', 'mente'), ('deixar', 'buscar'), {'ferro-de-amanhã': 'veio, cresce'},
   'quem tem moribundo, quem tem preso, quem deve', ('curandeiro', 'mago'))
_t('encruzilhada', 'a Encruzilhada que Falta', 'na Encruzilhada que Falta', 'recanto', None, 1, 0, 'sorte', 'qualquer estrada, de noite', ('quatro caminhos onde o mapa tem três', 'a mesma moita', 'uma placa com o seu nome'),
   'própria', 'a placa muda enquanto você lê', None, (), (), ('colher', 'deixar_ir', 'passar'), {'erva-andeja': 'uma'},
   'quem se perdeu de propósito', ('barqueiro', 'bardo'))
_t('terceiro', 'abaixo do Terceiro Sino', 'abaixo do Terceiro Sino', 'ermo', 'caverna', 3, 1, 'terra', 'Grundar, com licença', ('sino embaixo da terra', 'o pó do teto cai em linha', 'todos param de bater ao mesmo tempo'),
   'própria', 'o segundo sino', dict(teste='Agilidade', pv=.50, estado='soterrado'), ('escora de madeira', 'alguém que não bate, só escuta', 'saída livre de carga'), ('terra', 'som'), ('bater', 'escutar', 'largar'), {'metal': 'por golpe'},
   'a Bancada, que fica com metade; o turno que perdeu gente ali', ('ferreiro anão', 'mineiro'))
_t('boca', 'a Boca do Eco', 'na Boca do Eco', 'ermo', 'caverna', 3, 1, 'silêncio', 'terra de Orvália', ('pedra atirada que não chega', 'cachorro que late sem som', 'você pergunta, e não se ouve perguntar'),
   'própria', 'você olha a corda e não sabe quem a segura', dict(fica=True), ('o próprio nome escrito no braço', 'gente de confiança na corda', 'corda para quatro patamares'), ('silêncio', 'mente'), ('descer', 'deixar', 'subir'), {'coisa que alguém deixou': 'uma por patamar'},
   'os magos, que a cercam e não dizem por quê', ('mago', 'ladino'))
_t('casal', 'o Casal Sem Dízimo', 'no Casal Sem Dízimo', 'ermo', 'floresta', 1, 2, 'sombra', 'entre dois ermos', ('horta sem cerca no meio do mato', 'criança que se cala ao vê-lo', 'ninguém diz o nome do lugar'),
   'própria', 'alguém dormiu na sua pegada', dict(descoberto=True), ('ir sem bicho de carga', 'chegar por caminho diferente', 'não vender o que é de lá'), ('sombra', 'silêncio'), ('calar', 'contar', 'esconder', 'trocar'), {'refúgio': 'para quem ele levar'},
   'cobrador, casa que caça um fugido, bando sem celeiro', ('caçador',))
CUSTA = {   # o defeito: o que o lugar cobra MESMO quando tudo dá certo (a tela o diz a partir de `visto`)
 'caldeiras': 'quem entra desarmado está desarmado para o que vier', 'lingua': 'atados, o erro de um é de todos', 'colo': 'três flores, e sempre há mais gente do que flor', 'mata': 'nada sai de graça, e o que se tira se deve',
 'vela': 'dois braços bons ficam fora, soprando', 'calada': 'o curandeiro e o mago dele não valem nada ali', 'areia': 'uma maré por ida: o dia inteiro por um bloco de praia', 'fundo': 'uma vez por ano, e quem o chamou ouve o que o sino disse',
 'mar': 'dias em que ninguém o acha, nem para avisar', 'posto': 'com a porta aberta, o que estava dentro também sai', 'cratera': 'quem escreveu a lei fica até o último ir embora', 'campo': 'o lado que ele recusou não esquece o rosto',
 'passo': 'quem cruza de lá para cá sai no meio da sua gente', 'lenta': 'os dias de todos que ele deixou fora', 'encruzilhada': 'o encontro a que ele não vai', 'terceiro': 'metade é da Bancada, e 14 dias de bomba para quem entrou sem licença',
 'boca': 'o que se deixa num patamar fica lá dias', 'casal': 'cada ida gasta um pouco do segredo dos trinta',
}
PREPARO = {   # o que o código confere, na ordem de `prep`: `bem:n` gasta · `tem:X` leva, e não gasta · `sem:X` ninguém leva · `fica:n` tantos da companhia fora, na boca · `com:X` olho, papel ou povo presente · `ate:n` ou `min:n` pessoas · `hora` · `diz` basta escolher
 'caldeiras': ('fica:1', 'couro:0:1', 'hora:noite'), 'lingua': ('tem:madeira', 'hora:1', 'com:caçador|anão'), 'colo': ('pano:1', 'diz:1', 'ate:4'), 'mata': ('erva:0:1', 'com:druida', 'sem:machado|serrote'),
 'vela': ('fica:2', 'sem:luz', 'madeira:1:1'), 'calada': ('remédio:1', 'sem:encanto', 'tem:arma sem encanto'), 'areia': ('madeira:0:1', 'com:pescador|barqueiro', 'prata:4'), 'fundo': ('com:laço 20', 'pano:1', 'sem:vento'),
 'mar': ('comida: o dobro dos dias', 'com:barqueiro', 'diz'), 'posto': ('tem:1 marca lida dali', 'comida:1', 'sem:arma'), 'cratera': ('comida:6', 'diz', 'min:4'), 'campo': ('com:letra', 'com:fé', 'hora:dia'),
 'passo': ('tem:alguém seu na outra boca', 'pano:1', 'tem:peso igual'), 'lenta': ('fica:1', 'sono:0', 'papel:1'), 'encruzilhada': (), 'terceiro': ('madeira:0:2', 'min:2', 'sem:carga acima da metade'),
 'boca': ('diz', 'fica:1 com afeto 40+', 'corda:1'), 'casal': ('sem:bicho', '1 bloco a mais', 'sem:venda do que é de lá'),
}   # `diz` é dito a si, e não custa; `diz:n`, combinado com os outros, leva n blocos na boca. Não cumpriu: a tela diz o que falta, e aquela letra não vira folga
DE_GRACA = {'colo': (('b', 1), ('c', 4))}      # a letra que já é verdade com até tantas pessoas: vale sem ninguém a escrever (um homem só não fala; quatro já são poucos)
VESTE = {'caldeiras': 'calor', 'lingua': 'frio', 'colo': 'ouvido', 'vela': 'ar', 'areia': 'fundo', 'campo': 'mortos', 'terceiro': 'ouvido'}   # o perigo de roupa da área 06 que a peça certa atravessa: vale 1 folga

# ---------- a lei do aviso (seção 2) ----------
SINAL, AVISO, GOLPE = 1, 2, 3        # a conta: o sinal de dentro, o aviso com a saída aberta, o golpe (e a conta volta ao aviso)
FOLGA_PREPARO = 3                     # um por preparo certo, até três; mais um pela ferramenta da `resp`, mais um pela roupa de VESTE
DESCONTO = 4; DESCONTO_MAX = 20       # nos lugares de regra própria: o que cada um deles tira do número do teste, e o teto
CONTRA = 32                           # o teste do golpe, salvo outro número escrito
PASSOU = 1 / 3                        # quem passa no teste do golpe sofre um terço
MORRE_ABAIXO = 1 / 3                  # dois golpes na mesma ida, e o PV já abaixo disto: morre ali
SENHOR = 3                            # idas inteiras sem golpe para ser senhor do lugar
RODADAS = 3                           # rodadas de luta que valem um bloco do lugar
CONTA = ('caldeiras', 'colo', 'passo', 'lenta')      # os quatro que medem coisa que é conta; os outros têm regra própria

# ---------- os números de cada um (as regras, na ordem do desenho) ----------
CALDEIRAS = dict(ate=(4, 12), ferramenta=2, leva=6, fogo=4, bigorna=1)          # até 4 de metal: nada nos três primeiros blocos; até 12: +1 por bloco; mais: +2. leva: 1 em 6 por bloco de alguém levar peça do monte sem guarda
LINGUA = dict(fenda={1: 1 / 8, 2: 1 / 3, 3: 1 / 3, 4: 1 / 3}, escuro=1 / 2, preparo=1 / 16, soma=2, todos=.25, um=.40)
COLO = dict(gente=4, rivais=(1, 3), flores=3, gestos=30, rep=-5, enterrado=1, cava=32)
MATA = dict(poda=1, lenha=1, bicho=1, luta=2, arranca=4, fogo=6, plantar=2, enterrar=2, deixar=2, aviso=3, refem=6, dias=30, volta=6, credito=4)
VELA = dict(ar=12, baixa=6, apaga=3, vento=3, volta=2, vigor=30, escora=6, abafa=4)
CALADA = dict(dias=10, pv=.30, costura=28)
AREIA = dict(prep=1, janela=(1, 4), faixas=('perto', 'meio', 'longe', 'quarta'), acha=(1 / 6, 1 / 3, 1 / 2, 1 / 2), contra=(22, 30, 38, 38), pv=(.20, .35, .50, .50), peso=4, fica=10)
FUNDO = dict(toques=(26, 30, 34), laco=8, laco_max=10, cera=4, desce=3, puxa=.30, busca=30)
POSTO = dict(senha=32, blocos=2, verdade=34, enganar=30, cala=30, dias=40, povo=-20)
CRATERA = dict(lendarias=2, chega={2: 'o dono do pasto', 4: 'um bando', 6: 'anões', 8: 'gente da coroa', 10: 'magos'}, dias=30, unidades=4, tres=3, medo=32, briga=1 / 6, espera=3,
               cara={'o dono do pasto': ('camponês', 'pastor', 'ancião'), 'um bando': ('ladino', 'aventureiro', 'taverneiro'), 'anões': ('mineiro', 'ferreiro'), 'gente da coroa': ('capitão', 'guarda'), 'magos': ('mago', 'encantador')})      # briga: o que a lei tira (aberta) ou põe (fechada) na chance de tudo rebentar; espera: os dias que um grupo aguarda por quem fechou o buraco; cara: quem, do povoado, veio com cada grupo
CAMPO = dict(mortos=(6, 10), contra=2, mente=34, frente=91, enterra=4)
PASSO = dict(vem=6, pesa=5, sabem=3, pv=.30)
LENTA = dict(dias=1, sono=2, cai=4, golpe=30, vezes=6, laco=10)
ENCRUZILHADA = dict(chance=80, sem_prazo=25, espera=60, lugares=3, dias=4)
TERCEIRO = dict(golpes=(4, 10), escuta=30, anao=26, dias=30, bloco=3, laco=20)      # laco: o afeto de quem responde por ele na Bancada
BOCA = (dict(k='voz', dias=10, nome='a voz'), dict(k='letra', dias=20, nome='a cor e a letra'), dict(k='calor', dias=30, nome='o calor', pv=.10), dict(k='nome', dias=0, nome='o nome', contra=30, perde=7, laco=40))
CASAL = dict(paga=40, conta=1 / 4, jura=-3, rastro=1 / 6, rastros=3, sabem=3, dias=20, gente=30, parte=.7, decimo=10)

# ---------- o mar aberto (seção 4) ----------
MAR_CHANCE = 1 / 8; MAR_VENTO = 1 / 4; MAR_CURTA = 3        # por bloco; rota de até 3 blocos: no máximo um encontro; acima, dois
MAR = {   # chave: (o sinal, {letra: (o que se escolhe, o que custa)})
 'calmaria': ('a vela pende, e o óleo não faz onda', dict(a=('esperar o vento', '2 a 6 blocos parado, bebendo do que levou'), b=('remar', '1 bloco, e cansaço 4'), c=('beber do barril do outro e esperar', 'os mesmos blocos, sem gastar o seu; o barril está contado'))),
 'vaga_mae': ('o mar recua do casco', dict(a=('lançar ao mar metade do peso', 'a parte mais pesada da carga, e ninguém rola nada'), b=('segurar o barco no braço', 'Força contra 34; se falhar, 25% do PV e tudo o que não estava atado'))),
 'sem_gente': ('um navio com a mesa posta, e ninguém', dict(a=('rebocar', '2 blocos a mais; a Mesa dos Mestres paga por casco'), b=('revistar', 'pode haver carta; pode haver febre'), c=('passar e calar', 'nada'))),
 'baixio': ('o piloto diz que ali não havia areia', dict(a=('a rota da carta', '2 blocos a mais, e segura'), b=('a rota do piloto', 'a Percepção dele contra 30; se falhar, o casco abre'))),
 'homem_na_agua': ('uma mão', dict(a=('parar', '1 bloco: o vento se perde, e quem vinha atrás alcança'), b=('seguir', 'nada, por enquanto: só você e o piloto sabem o que viram'))),
 'cobrador': ('uma vela com a bandeira da Mesa', dict(a=('mostrar a carga', 'olham tudo: o que é proibido fica com eles, e o nome vai para o livro'), b=('pagar um décimo sem abrir', 'um décimo da carga'), c=('jogar na água o proibido antes que encoste', 'o que é proibido, e mais nada'))),
}
MAR_CONTA = dict(calmaria=(2, 6), rema=4, vaga=34, vaga_pv=.25, reboca=2, reboque=20, peste=4, carta=2, baixio=2, piloto=30, casco_pv=.25, homem=1, decimo=10, barril=6)      # barril: a prata que o porto cobra por um barril bebido fora da conta

# ---------- como se descobre (seção 11) ----------
PISTAS = ('chao', 'boca', 'coisa')
PISTA_CADA = 21; PISTA_DE = 440; PISTA_LARGA = 60; PISTA_ESTRADAS = 2; ENGANA = 4       # dias entre duas pistas que o mundo traz; o primeiro dia; dias até outro lugar; estradas até ele; 1 em 4 a da boca erra o lugar
PISTA_CHANCE = 1 / 10                 # por bloco de ermo (a do Raro, na área 1), com a pista do chão esperando a vez
OLHA = 28                             # `terras.py olha K` na boca: o melhor entre Percepção, Sabedoria e a mão de coleta
DEGRAUS = ('boato', 'visto', 'regra', 'senhor')
MUNDO_ABRE = 2; MUNDO_CADA = 120      # no primeiro ano o mundo abre dois sozinho, e não antes de tantos dias um do outro
IDA_MUNDO = 12                        # 1 em 12 por semana: alguém do mundo vai a um lugar aberto
MESA = 250; MESA_PARTE = 120          # o teto da linha da MESA, e a parte dela que é deste módulo quando as outras duas têm o que dizer

FIM = {   # o lugar que acabou: o que a página diz que ficou dele · o que vê quem chega
 'caldeiras': ('a pedra esfriou, e a neve já pega na encosta', 'A neve pega na encosta inteira. A pedra está fria como qualquer pedra.'),
 'vela': ('a galeria tem duas bocas, e o vento passa de uma à outra', 'O ar corre de uma boca à outra. A vela arde direita, e ninguém olha para ela.'),
 'fundo': ('o sino calou, e naquele mar não toca mais nada', 'O mar bate nas estacas, e por baixo não responde nada.'),
 'posto': ('a porta do posto está aberta, e ninguém a guarda', 'A porta está aberta. A lança ficou encostada à parede, e ninguém pergunta quem vem.'),
 'cratera': ('o buraco voltou a ser pasto', 'Capim novo no fundo do buraco, e duas ovelhas. Quem não soubesse passava direto.'),
 'campo': ('as duas bandeiras estão na mesma cova, e os mortos não se levantam', 'A neblina vem, e passa. Há uma cova só, comprida, e ninguém de pé em volta.'),
 'passo': ('o Passo está murado, pedra sobre pedra', 'O muro está de pé. Não sopra vento nenhum entre as pedras.'),
 'casal': ('a coroa achou o Casal, e os trinta têm agora o nome num livro', 'As portas do Casal têm número pintado, e um selo na primeira. Quem ainda mora ali olha para o chão até você passar.'),
}
CORES = dict(caldeiras='a pedra morna', lingua='o gelo', colo='a neve', mata='a mata', vela='a galeria', calada='a terra', areia='a areia', fundo='a água', posto='a porta', cratera='o buraco', campo='o campo', passo='o corredor',
             lenta='a sala', encruzilhada='a encruzilhada', terceiro='a galeria', boca='o poço', casal='o casal', mar='o mar')
MEDE = {   # o que cada lugar mede, em uma frase: aparece de `visto` em diante; antes, "?"
 'caldeiras': 'mede o ferro que vocês levam', 'lingua': 'mede como vocês andam: atados ou soltos', 'colo': 'mede o barulho', 'mata': 'mede o que se tira e o que se deixa', 'vela': 'mede o ar que cada um gasta',
 'calada': 'mede o que em você é magia', 'areia': 'mede até onde se vai, e com que peso', 'fundo': 'mede quem chama por você', 'mar': 'não mede nada: escolhe', 'posto': 'mede como se fala com um homem bom', 'cratera': 'mede quem escreveu a primeira lei',
 'campo': 'mede de que lado você diz que é', 'passo': 'mede se vem alguém no sentido contrário', 'lenta': 'mede o sono de quem entra', 'encruzilhada': 'mede onde você faz falta', 'terceiro': 'mede quantos golpes a pedra ainda aguenta',
 'boca': 'mede o que você larga para subir', 'casal': 'mede a quem você conta',
}
RESPOSTA = {   # o que a página diz em `regra`, além dos três preparos: o jeito do lugar
 'caldeiras': 'até quatro de metal somado, três blocos saem de graça; a picareta conta dois', 'lingua': 'atados, um cai e todos seguram; soltos, cai um só', 'colo': 'até quatro pessoas em silêncio não acordam a neve', 'mata': 'o que se tira se paga: planta, corpo enterrado, coisa boa deixada; quem deve demais deixa um',
 'vela': 'são doze de ar para todos, e tocha respira como gente', 'calada': 'ferida que a magia fechou há dias abre ali; peça amaldiçoada se quebra sem preço', 'areia': 'só na alvorada e no entardecer; quem larga tudo e corre chega', 'fundo': 'três toques; a cada um, o afeto de quem está no barco puxa para cima',
 'mar': 'água de sobra, piloto da rota, carga atada', 'posto': 'na terceira vez ele não pergunta mais', 'cratera': 'o primeiro com três pessoas dita a lei, e contar em voz alta a quebra', 'campo': 'de dia não perguntam', 'passo': 'só cruza quem encontra peso igual vindo de lá',
 'lenta': 'um bloco lá dentro é um dia aqui fora; não entre com sono', 'encruzilhada': 'ler devagar a placa, e escolher', 'terceiro': 'o primeiro sino toca a três do fim', 'boca': 'cada patamar tira uma coisa; subiu, volta, se nada ficou lá', 'casal': 'cada ida pode deixar rastro, e três rastros contam por você',
}
CAT_DA = {   # a categoria do que se traz (os nomes e as categorias são os da área 1; com ela no mundo, vale a tabela dela)
 'cobre-de-brasa': 2, 'aço-da-geada': 2, 'ferro-de-ceifa': 2, 'amieiro-afogado': 2, 'flor-da-geada': 3, 'azougue-velho': 3, 'chumbo-mudo': 3, 'erva-andeja': 3, 'ouro-dalva': 3,
 'lírio-cego': 4, 'ferro-da-outra-margem': 4, 'ferro-de-amanhã': 4, 'âmbar-de-véspera': 5, 'ferro-de-estrela': 5, 'bronze-da-maré': 5, 'avô-da-mata': 5, 'cerne-verde': 6,
}
LENDARIA = dict(cat=5, dias=364)      # de tudo o que os lugares dão, uma Lendária por ano (13, §16: 4); só escapa dela quem fecha o Buraco da Estrela e encara cada grupo que chega: até TT.CRATERA lendarias ao todo, na vaga da do ano
TIRA = dict(contra=(32, 32, 46, 56, 62, 68, 74, 80), planta=('flor-da-geada', 'erva-andeja', 'lírio-cego', 'âmbar-de-véspera', 'avô-da-mata'))      # sem a área 1, a mão do lugar tira pelo mesmo número (01, 2.2)
