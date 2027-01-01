"""tabelas_leitura.py — MOTOR 10, A EQUIPE: A LEITURA DA LUTA. Todos os números e todas as frases do leitura.py (a regra mora lá).

  1. O QUE ELES VÃO FAZER: até onde se lê o inimigo, e como se diz cada ato
  2. A CONTA NA ORDEM: quantos ensaios, o arredondado, o que é pesar diferente
  3. SEMPRE PODE: quando cada ordem de sempre aparece
  4. A TELA do celular
  5. A ABERTA: a luta para também na hora boa
  6. FUGIR, e o morto que não larga a porta
Esta página não importa nada.
"""

# ---------- 1. o que eles vão fazer ----------
LE_CASAS = 4                # daqui para longe só lê quem tem bom olho
LE_PERCEPCAO = 60           # este é o bom olho
LE_ESCURO = 1               # no escuro (de quem não vê nele) e na névoa do feitiço, só quem está colado (na neblina do céu, mais rala, as quatro de sempre)
LE_ENSAIOS = 48             # quantas vezes se ensaia o turno que vem deles: diz-se o mais votado ...
LE_TURNOS, LE_ENSAIOS_PISO = 384, 24      # ... e na luta de mais de 8, menos (tantos turnos ao todo), nunca abaixo do piso: a parada custa o mesmo na luta de dois e na de dezesseis
LE_CERTO = 0.7              # em quem: só se diz o nome se é o mesmo em tantas das vezes; senão, "em um de vocês"
LE_LINHAS = 5               # quantas coisas diferentes a linha diz: o resto vira "e mais N"
# o ato que pesa no turno dele: (um só, mais de um). {a}: em quem · {q}: o quê
ATOS = {
    'bate': ('bate em {a}', 'batem em {a}'), 'vem_bate': ('vem e bate em {a}', 'vêm e batem em {a}'), 'levanta_bate': ('se levanta e bate em {a}', 'se levantam e batem em {a}'),
    'atira': ('atira em {a}', 'atiram em {a}'), 'recua_atira': ('recua e atira em {a}', 'recuam e atiram em {a}'), 'vem_atira': ('chega mais perto e atira em {a}', 'chegam mais perto e atiram em {a}'),
    'vem': ('vem vindo', 'vêm vindo'), 'vem_se': ('vem, e bate se alcançar', 'vêm, e batem se alcançarem'), 'recua': ('recua', 'recuam'), 'folego': ('toma fôlego', 'tomam fôlego'), 'levanta': ('só se levanta', 'só se levantam'), 'pega': ('apanha a arma', 'apanham a arma'),
    'recarrega': ('recarrega', 'recarregam'), 'espera': ('espera', 'esperam'), 'sopro': ('SOPRA', 'SOPRAM'), 'lanca': ('lança {q} em {a}', 'lançam {q} em {a}'), 'lanca_so': ('lança {q}', 'lançam {q}'),
    'comeca': ('começa a puxar {q}', 'começam a puxar {q}'), 'solta': ('solta {q} em {a}', 'soltam {q} em {a}'), 'solta_so': ('solta {q}', 'soltam {q}'), 'faz': ('faz {q} em {a}', 'fazem {q} em {a}'), 'faz_so': ('faz {q}', 'fazem {q}'),
    'bebe': ('bebe', 'bebem'), 'cuida': ('cuida das feridas', 'cuidam das feridas'), 'anima': ('chama os seus', 'chamam os seus'), 'perde': ('perde o turno', 'perdem o turno'), 'surpreso': ('não esperava: não age na primeira rodada', 'não esperavam: não agem na primeira rodada'),
    'longe': ('está longe demais para se ler', 'estão longe demais para se ler'), 'escuro': ('não se deixa ler no escuro', 'não se deixam ler no escuro'), 'neblina': ('não se deixa ler na neblina', 'não se deixam ler na neblina'), 'guarda': ('tem Mana e guarda um feitiço que você ainda não viu (a conta não o soma: espere levar mais)', 'têm Mana e guardam feitiço que você ainda não viu (a conta não o soma: espere levar mais)'),
}
DE_CAJADO = ('vem', 'vem_bate', 'vem_se', 'bate', 'levanta_bate', 'espera')      # o que o ensaio diz de um conjurador quando nenhum feitiço que fere foi visto ainda: na luta de verdade ele lança

# ---------- 2. a conta na ordem ----------
SEMENTE = 310_000           # o dado do ensaio é outro, e sempre o mesmo: a mesma parada dá a mesma conta
ENSAIOS = 100               # quantas vezes cada ordem da tela se ensaia (com 40 o número pulava de uma parada para a outra)
PENEIRA = 24                # a primeira passada, em todas: escolhe as que vão à tela
TURNOS = 2000               # quantos turnos de luta uma parada ensaia ao todo (menos de um segundo de processador, mesmo com a máquina cheia): na luta grande os ensaios caem ...
TURNOS_VAR = 1100             # (variedade) com o marco na luta (S['var']) cada turno custa mais (os ganchos das áreas): a parada ensaia menos, para a tela sair em menos de um segundo
PISO, PISO_PENEIRA = 16, 6  # ... mas daqui não descem (os da tela, os da peneira)
ARREDONDA = 5               # "tira uns 30"
EM_DEZ = dict(acaba=2, abre=2, cai=1)      # "um a menos: 3 em 10": de quantas em dez para cima vale dizer (cair e morrer, sempre)
PESA = (8, 0.25, 0.2)       # pesar diferente: tirar (ou levar) 8 de PV a mais ou a menos e um quarto do maior, ou abrir o inimigo 2 vezes em 10 a mais
VALE_CAIR = 0.6             # na nota da ordem: cair custa isto (a parte do próprio PV que ela tira conta 1)
VALE_ACABAR = 0.25          # ... e acabar com um inimigo soma isto
VALE_ABRIR = 0.10           # ... e pôr um no chão, tonto ou preso, isto

# ---------- 3. sempre pode ----------
APERTO = 0.40               # com menos disto do PV, as saídas vêm primeiro
APERTO_CAI = 0.4            # ... e também quando até na melhor ordem de luta a conta o põe no chão tantas vezes
SALVA = 0.10                # a ordem que poupa isto do PV dele (contra a de atacar), e quase não fere, é uma saída: a poção, o emplastro, o escudo
FOLEGO_BAIXO = 0.5          # abaixo da metade do fôlego, a ordem de tomar fôlego aparece
FERIDO = 0.85               # o aliado abaixo disto do PV é o que se cobre
ATA_DESDE = 0.03            # `atar` aparece quando o filete mais forte tira isto do PV por rodada ...
ATA_SABE = 'estanca'                 # quem tem esta técnica já vê o `atar` dela no agora.opcoes
ATA_RODADAS = 2             # ... e a nota dela conta o sangue de até tantas rodadas depois desta (a luta raramente dura mais)
OUTRO_FERIDO = 0.15         # o inimigo mais ferido só ganha linha própria se está isto (da vida dele) abaixo do da ordem

# ---------- 4. a tela ----------
LINHAS = 10                 # as linhas de ordem, no máximo (com dois comandados, metade para cada um)
MINIMO = 3                  # e nunca menos que estas, por mais cheia que a tela esteja
TELA = 2500                 # bytes de uma parada inteira, com o registro do que aconteceu
REGISTRO = 700              # o registro acima disto junta numa linha os erros seguidos do mesmo golpe
RODAPE = 135                # o que o ato.py ainda escreve embaixo do quadro
# a tela encolhe até caber, passo a passo: (quantas letras do "o que faz" cabem na linha, com pelo menos quantas linhas de ordem, e se ainda leva o "não agora" e o "valem sozinhas"). A ordem que perde a linha
# vai no "também"; o que uma técnica faz é das últimas coisas a sair (o nome dela sozinho não diz nada a quem a lê pela primeira vez), e no passo −1 saem o preço e o nome que a ordem já diz
TEXTO = ((90, 8, True), (60, 7, True), (48, 6, True), (48, 4, False), (0, 3, False), (-1, 3, False))      # (48: a de render-se cabe inteira, com o preço)
PRECO_CURTO = (('sem gastar ação', 'sem ação'), (', sem ficar exposto por cima: a guarda aberta em dobro já é o preço', ''), (' (ninguém vindo, por duas rodadas)', ''), (' até o próximo turno dele', ' por uma rodada'), (', e, acabado o turno, fica exposto (+50% no dano que leva) até o fim da rodada', ', e depois fica exposto (+50% no dano que leva)'), ('se a luta acaba antes', 'se a luta acabar logo'))      # o preço da única em curto, para caber inteiro na linha
PRECO_UNICA = 170            # e até onde ele vai (o das outras ordens, 64)
SOZINHAS_BYTES = 200        # "valem sozinhas" e "não agora", no máximo

# a frase curta da única que vira ordem na luta: o texto do catálogo começa pela cena ("Baixa a arma e mostra o peito...") e diz o efeito no meio; cortado para o celular, sobrava só a cena. Aqui o efeito
# vem primeiro, em até 48 letras, sem número (os números são os do degrau, na tabela inteira e no corpo.py). A chave com " si" é a mesma única, usada no próprio corpo
CURTO = {
    'fio_assentado': 'o próximo golpe do aliado colado acerta mais', 'runa_brasa': 'o próximo golpe que acertar queima', 'chama_voto': 'luz do voto: Defesa, dano ou coragem aos seus',
    'linha_tripa': 'cura o aliado com parte do dano que deu agora', 'brecha': 'se falha na Vontade, não o golpeia', 'golpe_rito': 'o alvo fica exposto até o fim da rodada',
    'passo_raio': 'anda várias casas sem levar golpe livre', 'troco': 'quanto mais golpes levou, mais forte este sai', 'parentela': 'por uns turnos a arma bate como a fera batia',
    'modo_rubro': 'sangue por Mana: feitiço e lâmina mais fortes', 'gotas': 'paga o próximo rito, que sai mais forte', 'gotas si': 'devolve um bocado de PV e fecha um corte',
    'pendao': 'os seus perto do pano acertam e resistem mais', 'formar': 'os seus perto: mais Defesa, e o cerco não pesa', 'chamar_fera': 'vem um bicho lutar ao lado dele',
    'laco_firme': 'se a fera falha na Vontade, perde a vez', 'toma_ferro': 'dois aliados batem na mesma hora, mais forte', 'golpe_cinza': 'bate mais forte; o alvo fica exposto e teme',
    'chama_morta': 'todos perto testam a coragem; os seus, melhor', 'eco': 'devolve a técnica ou o feitiço que o feriu', 'grilhao': 'prende, queima e baixa a Defesa dele',
    'bigorna_real': 'se acerta, a peça dele perde muita durabilidade', 'nome_fica': 'a arma que caiu volta sozinha para a mão', 'desafio': 'um preso ao outro: bater em outro custa caro',
    'golpe_mestre': 'bate mais forte, e a peça diz o resto', 'chama_reino': 'o grupo todo: mais Defesa, coragem e menos dano', 'jura_prende': 'se falha na coragem, larga a arma e se rende',
    'forja_fria': 'se acerta, tira fôlego, e ele anda menos', 'fogo_todos': 'as lâminas dos seus acendem: cada golpe queima', 'cabeca_parede': 'ergue o troféu: a espécie dele testa a coragem',
    'quanto_te_pagam': 'se falha na Vontade, pega a prata e sai da luta', 'mao_firme_p': 'o golpe que acertar abre um corte que sangra', 'hoje_nao': 'se este cair, rola a morte na hora, com ajuda',
    'o_clique': 'se falha na Agilidade, vai ao chão', 'de_pe': 'os seus levantam batendo, com mais Defesa', 'acende_tudo': 'as peças encantadas dos seus soltam o feitiço',
    'escama_solta': 'o próximo golpe entra pela falha da armadura', 'golpe_fera': 'no bicho: fura a proteção, e crítico mais fácil', 'golpe_ponte': 'quem tenta passar leva golpe; mais Defesa',
    'golpe_fenda': 'bate mais forte, e conta inteiro no morto', 'golpe_cerco': 'atravessa a linha inimiga sem levar golpe', 'golpe_veio': 'ele perde o pé: ajuda a derrubar',
    'golpe_peste': 'uma atadura fecha os cortes de todos os colados', 'peca_mao': 'bate bem mais forte, e fura a proteção', 'mao_dono': 'um golpe com muito mais acerto e dano',
    'licao_virada': 'se ele soltar técnica, pode quebrá-la e bater', 'cuspir_brasa': 'fogo em linha: fere, e fica ardendo', 'mao_goela': 'prende e cala: sem ar, não lança',
    'barriga_vazia': 'troca fome por fôlego', 'apaga_luz': 'apaga a luz: no escuro, quase não pesa nele', 'minha_conta': 'toma parte do golpe que vier nele, e revida',
    'ferro_partido': 'quebra a arma num golpe muito mais forte', 'vai_conta': 'o ferido que falha na coragem larga a arma', 'ja_tive': 'passa para o outro o veneno ou o corte que tem',
    'outra_cara': 'finge que se rende: quem crê leva pelas costas', 'venham_todos': 'quem falha na Vontade só pode bater nele', 'ferro_contou': 'os próximos golpes nele furam mais a armadura',
    'montar_bravo': 'monta na fera: ela quase não o alcança', 'eu_jurei': 'jura: mais Defesa, ou mais coragem', 'ja_morri': 'no fim da vida: bate mais, e apanha menos',
    'bebe_do_meu': 'dá do próprio sangue: devolve vida ao aliado', 'bebe_do_meu si': 'paga vida e devolve fôlego', 'ultima_martelada': 'se acerta, a armadura dele ali protege menos',
    'risco_giz': 'runa: brasa queima, pedra protege, luz mostra', 'linha_no_chao': 'finca o pé: mais Defesa, e quem chega erra mais', 'convite': 'o primeiro que o golpear leva um golpe de volta',
    'vento_na_cara': 'recua sem levar golpe, e depois acerta mais', 'emplastro_mascado': 'devolve um pouco de PV', 'fiado': 'se falha na Vontade, perde a próxima ação',
    'mal_em_mim': 'puxa para si o pior mal do outro', 'casaco_vazio': 'o próximo golpe de perto fere menos, ou nada', 'avesso': 'o próximo corte ou ponta nele tira menos',
    'brasa_na_cinza': 'apaga o fogo que arde nele ou num colado', 'runa_arrancada': 'cala o encanto da arma dele por uns turnos',
    'virote_guardado': 'o tiro sai antes de ele agir; se fere, ele para', 'costura_em_pe': 'a ferida para de pesar até o fim da luta',
    'quem_da_mais': 'os aliados o acertam mais, e ele testa a coragem', 'por_cima_de_mim': 'leva no lugar dos colados, e apanha menos', 'ponto_mole': 'o bicho se protege menos por um tempo',
    'frasco_atirado': 'a poção boa num aliado, o veneno no inimigo', 'salto_da_vara': 'passa para as costas dele sem levar golpe', 'quebra_dedo': 'se acerta, a arma cai e a mão acerta menos',
    'duas_na_corda': 'duas flechas mais fracas, cada uma num inimigo', 'gota_forte': 'frasco na cara: se falha no Vigor, acerta menos',
    'palavra_na_boca': 'solta de uma vez o feitiço que guardava na boca', 'pele_emprestada': 'corça anda mais; lobo acerta mais o ferido', 'hora_emprestada': 'uma ação a mais agora, e fôlego',
    'bolso_falso': 'bebe a poção ou saca a adaga num instante', 'palmo_a_mais': 'devolve fôlego', 'ja_estava_atras': 'na segunda rodada, bate pelas costas dele',
    'palavra_engolida': 'corta o feitiço, ou assusta quem não lança', 'promessa_de_estrada': 'tira um degrau de medo dos seus em volta', 'cerca_viva': 'espinheiro: quem entra para e sangra',
    'nome_no_caderno': 'parte do dano que ele fizer volta nele', 'pedagio_sangue': 'quem chega entra sangrando', 'talho_despedida': 'corta e sai de perto, já de arco na mão',
    'fio_ultima_hora': 'os golpes seguintes furam melhor a armadura', 'corta_fivela': 'a armadura dele protege menos até o fim', 'faro_sangue': 'marca quem sangra: ele não some, e o acerta mais',
    'foice_baixa': 'corta o pé: ele anda menos', 'cara_ou_corte': 'aposta prata: quem cortar primeiro leva', 'gume_que_bebe': 'passa o veneno no gume sem perder a vez',
    'letra_na_carne': 'enquanto sangrar, ele não lança', 'faca_no_rim': 'sangra muito, se ele está ocupado com outro', 'corte_penitencia': 'sangra cada vez que ele levanta a arma',
    'roupa_de_espinho': 'quem o golpeia de perto se corta', 'palma_cortada': 'paga sangue: o corte sangra fundo e não estanca', 'prego_chao': 'prende os dois no lugar',
    'lanca_sem_volta': 'joga a lança: ele anda menos e se guarda pior', 'ponta_rubra': 'o primeiro que chegar pega fogo', 'correia_no_pulso': 'golpe de longe, e a volta dá Defesa',
    'espera_javali': 'quem vier correndo leva mais quanto mais correu', 'estacas_na_lama': 'quem passar ali perde o passo ou se fere', 'ponta_garganta': 'se falha na coragem, rende-se e paga',
    'guarda_do_caido': 'quem vier acabar com o caído leva a ponta antes', 'fumo_na_ponta': 'ele e os colados golpeiam às cegas', 'haste_fincada': 'perto dela, o feitiço inimigo fere menos',
    'rente_a_orelha': 'golpe que não se apara nem se responde', 'raio_na_vara': 'o feitiço que vier chega mais fraco', 'ninguem_recua': 'os seus não correm nem são empurrados',
    'haste_em_flor': 'prende o homem na ponta', 'divida_dois_passos': 'se ele chega, se afasta ou bate, paga em carne', 'seta_sem_ponta': 'empurra e ajuda a derrubar',
    'baque_de_volta': 'leva o golpe e se joga em cima de quem bateu', 'cansar_o_urso': 'cada golpe seguinte tira fôlego e firmeza dele',
    'tombar_tronco': 'o tronco cai em quem está embaixo, amigo também', 'acerto_de_contas': 'bate mais por golpe que ele deu nos seus', 'junta_no_lugar': 'põe um aliado de pé, solto e sem tontura',
    'odre_rebentado': 'fogo nele e em quem está colado', 'runa_de_chumbo': 'a arma dele pesa: golpeia tarde e anda pouco', 'pancada_na_nuca': 'atordoa; se acaba com ele, ele cai vivo',
    'pancada_atravessa': 'passa pelo escudo e pega quem está atrás', 'pe_de_carvalho': 'ninguém o empurra, e o malho bate mais', 'osso_por_osso': 'fere os dois: ele cai e acerta menos',
    'tres_pontas': 'escolhe a ponta: fura, sangra ou segura', 'seta_de_arreio': 'crava e puxa o homem para perto', 'capim_alto': 'de longe quase não o acertam',
    'tiro_de_aviso': 'se ele avança ou golpeia, leva o tiro antes', 'remedio_de_longe': 'fecha um corte do aliado, de longe', 'fel_no_vento': 'quem respira ali perde fôlego por umas rodadas',
    'seta_rancorosa': 'a flecha que errou volta na rodada seguinte', 'corta_corda': 'derruba o escudo, o arco ou a luz dele', 'onde_a_seta_cai': 'aparece onde a flecha crava, sem levar golpe',
    'sino_no_ar': 'os seus temem menos; morto e maldito erram mais', 'ramo_cravado': 'cobertura, e quem vem por ali perde o passo', 'nome_na_seta': 'cobertura e distância não contam',
    'rebite_dobrado': 'a armadura aberta volta a proteger mais', 'dente_na_liga': 'o próximo golpe entra melhor, e o bicho teme', 'volta_ao_fogo': 'escória na cara: arde, e ele acerta menos',
    'vendido_quente': 'a arma dele perde o fio, e ele acerta menos', 'tala_de_ferro': 'mais Defesa, só contra ele', 'tempera_azeda': 'a armadura dele protege menos por uns turnos',
    'chave_um_dente': 'um golpe livre com o ferro da bota', 'fogo_sem_lenha': 'o próximo golpe que ferir deixa fogo', 'obra_prometida': 'o aliado acerta melhor e se guarda melhor',
    'ferro_enterrado': 'quem cruza a casa se fere e anda menos', 'ferro_com_sede': 'paga sangue, e a arma bate mais fundo', 'sumo_de_casca': 'fecha um corte que sangra',
    'medida_do_fregues': 'o próximo golpe procura a folga da armadura', 'segunda_pele': 'fecha um corte e devolve um pouco de PV', 'runa_no_remendo': 'mais Firmeza contra o próximo feitiço',
    'sola_virada': 'empurra: ajuda a derrubar', 'luva_sem_mao': 'ele golpeia pior e fica sem reação', 'manto_para_tres': 'até o próximo turno, o golpe nele se perde',
    'pele_pedida': 'mais Defesa, menos passo', 'onde_o_bicho_come': 'se falha na Vontade, vai comer e perde a ação', 'vendido_no_mato': 'o próximo golpe do aliado entra melhor',
    'banha_de_caca': 'devolve um pouco de PV e apaga o fogo nele', 'isca_no_frasco': 'os bichos da luta vão nele, e ele não se esconde', 'sinal_na_pegada': 'ele anda menos e não some',
    'cova_de_lobo': 'o primeiro que entrar ali pode ficar preso', 'olhos_de_corvo': 'ele golpeia pior, e quem lança perde o fio', 'caca_agradecida': 'no quase morto: golpe melhor e mais fundo',
    'vereda_da_corca': 'sai do aperto sem levar golpe', 'coracao_cru': 'acerta melhor e se guarda pior', 'ainda_com_orvalho': 'o aliado recupera fôlego',
    'sarou_no_caminho': 'o veneno acaba antes, e o enjoo passa', 'sumo_do_dia': 'veneno pega menos nele até o fim da luta', 'tinta_de_raiz': 'o feitiço que mirar nele acerta mais',
    'virar_moita': 'some até o próximo turno: de longe mal o acertam', 'cristal_responde': 'fere de raio, não de ferro', 'dizimo_do_mato': 'morto e maldito não cruzam sem testar a Vontade',
    'semente_guardada': 'a ferida sangra mais tempo, e ele anda menos', 'raiz_que_grita': 'todos os colados testam a coragem', 'paga_quando_sarar': 'o ferido que falha na coragem se rende',
    'gole_de_prova': 'dá a poção na boca do aliado', 'letra_miuda': 'ele golpeia com menos gana', 'ler_o_bolso': 'sai de onde o próximo golpe dele vai cair',
    'moeda_de_esmola': 'se falha na Vontade, abre a guarda', 'troca_no_toco': 'põe uma cobertura na frente do aliado', 'assinado_em_sangue': 'parte do dano desse golpe volta em PV',
    'meia_dose': 'os dois bebem da mesma poção de cura', 'ponto_escrito': 'fecha um corte, e ele resiste melhor a feitiço', 'sono_no_pano': 'ele perde fôlego, e a cabeça roda',
    'febre_na_pedra': 'ele perde fôlego e não o toma de volta', 'vela_pelo_doente': 'fecha um corte dele e acalma o medo', 'cama_de_musgo': 'devolve um pouco de PV por rodada',
    'ferida_repartida': 'parte do que o aliado levar cai nele, já menor', 'verniz_de_runa': 'os golpes contam como de arma encantada', 'copo_batizado': 'sopra pó nos olhos: ele acerta menos',
    'frasco_de_centelha': 'raio em quem estiver ali e do lado, amigo também', 'oleo_do_altar': 'coragem, e o próximo golpe vale prata benta', 'mae_do_vinagre': 'o veneno no aliado acaba antes',
    'cegar_a_runa': 'tira Mana dele, e fica com uma parte', 'pedra_de_tropeco': 'o feitiço espera no chão quem pisar primeiro', 'jura_gravada': 'mais Defesa enquanto não recuar',
    'runa_que_pega': 'quem lança de cima dela gasta mais Mana', 'nome_penhorado': 'quem lança não lança; quem bate, bate pior', 'porta_esquecida': 'o próximo golpe dele vai em quem estiver perto',
    'pecado_contado': 'a coragem dele cai', 'chao_calado': 'o próximo golpe entra melhor, e ele não responde', 'sombra_alugada': 'ele não anda e se guarda pior',
    'sangue_nos_olhos': 'abre a testa: sangra, e ele acerta menos', 'meia_volta': 'mais Defesa contra ele, e o troco acerta mais', 'cancela': 'quem vem correndo bate no pau, para e volta',
    'porta_abaixo': 'se acerta, o escudo dele sai da guarda', 'pena_coruja': 'tiro de surpresa: mais acerto e mais crítico', 'fogo_do_vizinho': 'queima por umas rodadas; bicho testa a coragem',
    'pedra_do_rio': 'se acerta, a arma dele entorta e fere menos', 'correia_cintura': 'puxa um aliado para junto dele, sem golpe',
    'pele_por_dentro': 'pele na cara: ele acerta menos e se guarda pior', 'chao_nao_mente': 'bate na perna fraca: ajuda a derrubar',
    'cheiro_de_gente': 'o escuro e o cerco pesam menos por uns turnos', 'ficou_no_chao': 'joga o que achar: fere pouco e corta o feitiço',
    'come_do_chao': 'põe um aliado de pé: tira tonto, preso ou chão', 'olha_a_freguesia': 'tomba a mesa: para quem vem, e protege de tiro',
    'papel_prata': 'troca de lugar com o aliado, que bate melhor', 'faixa_vespera': 'corre até o aliado e lhe estanca um corte', 'caldo_grosso': 'devolve fôlego e tira um degrau de medo',
    'cabeca_cauda': 'a ferida pesa menos, e a mão acerta menos', 'pedra_gemea': 'luz nele: não se esconde, e o acertam mais', 'santo_de_pau': 'mais coragem e Firmeza para ele e os colados',
    'pelo_telhado': 'passa por cima dos inimigos, sem levar golpe', 'um_pelo_outro': 'derruba a poção ou a bolsa dele e se afasta', 'refrao': 'repete o último feitiço, mais barato e certeiro',
    'fala_no_adro': 'tira coragem dos inimigos e dá aos seus', 'lamparina_acesa': 'morto e maldito perto dele acertam menos', 'limo_na_pedra': 'chão liso: quem pisa ali pode cair',
    'amanha_eu_pago': 'parte do golpe que o derrubaria fica para depois', 'no_mesmo_corte': 'fere mais quem já sangra, e o corte dura mais',
    'ponta_e_conto': 'pega ele e quem está colado; o cerco não pesa', 'elmo_amassado': 'atordoa aos poucos; de elmo, ele acerta menos',
    'quem_tocar_nele': 'quem for bater no escolhido leva uma flecha', 'dois_ferros': 'devolve fôlego, e ninguém o empurra nem derruba',
    'trecho_na_frente': 'recua sem levar golpe, e leva aliados colados', 'porta_em_porta': 'recua sem levar golpe, e trava quem vinha atrás',
    'cadeira_da_cama': 'põe um aliado de pé, e a ferida pesa menos', 'segunda_fervura': 'joga o que fervia: fere ele e quem está colado', 'decalque': 'liga dois: parte do dano de um vai ao outro',
}

# ---------- 5. a aberta ----------
ABERTA_CASAS = 2            # o inimigo que se abre a até isto de quem o jogador comanda (ou no alcance da arma dele) para a luta
ABERTA = {'chao': 'foi ao chão: a guarda está ABERTA até se levantar', 'turno': 'está tonto e perde o próximo turno: a guarda está ABERTA', 'preso': 'está preso no lugar: a guarda está ABERTA', 'folego': 'está sem fôlego: a guarda está ABERTA até respirar'}

# ---------- 6. fugir ----------
# o número: a base de quem foge na caça (tabelas_caca.FUGA_BASE_PESO) e a Agilidade do mais ligeiro que pode ir atrás, e mais isto
COLADO = 4                  # com um inimigo colado
COLADO_MAIS = 3             # por inimigo colado a mais
NO_CHAO = 4                 # fugir do chão: ainda tem de se levantar
LARGA = -6                  # largando a carga ou a arma
LARGAR = {'carga': 'largando a carga', 'arma': 'largando a arma'}
PORTA = 4                   # na masmorra, o morto que guarda a sala não passa disto para lá da porta por onde se entrou (a casa 0)
