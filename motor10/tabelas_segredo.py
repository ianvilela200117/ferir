"""tabelas_segredo.py — SÓ O MESTRE. JOGADOR: NÃO ABRA ESTE ARQUIVO. Ele guarda o que o mundo esconde, e ler aqui estraga a descoberta.

Os valores secretos da etapa da variedade, um dict por área, copiados do arquivo SO_O_MESTRE de cada desenho. Nenhum comentário que explique; nenhum texto daqui vai a evento público,
notícia, livro ou tela sem ter sido descoberto em cena."""
MATERIAIS = {}
MATERIAIS.update(VEIOS_ENTRADA={
 'brejo_do_ferro': {'ferro-do-brejo': (12, 12), 'estanho-de-corrente': (4, 4), 'amieiro-afogado': (4, 4), 'boca-do-brejo': (2, 3)},
 'charneca_dos_sinos': {'ferro-sineiro': (8, 8), 'ferro-de-ceifa': (5, 5), 'carvalho-do-raio': (0, 3)}, 'souto_das_aguas': {'carvalho-do-raio': (1, 3)}, 'devesa_de_pedra_verde': {'cobre-de-raiz': (3, 3)},
 'bosque_do_urso': {'cobre-de-raiz': (6, 6), 'carvalho-do-raio': (0, 3), 'avô-da-mata': (3, 3), 'cerne-verde': (1, 1)},
 'penhascos_das_aguas': {'chumbo-manso': (8, 8), 'ferro-ouriço': (4, 4), 'aço-da-geada': (5, 5), 'chumbo-doce': (3, 3), 'ferro-da-outra-margem': (5, 5), 'flor-da-geada': (3, 3), 'osso-de-gigante': (3, 3)},
 'grutas_do_vento': {'ferro-do-vento': (6, 6), 'cobre-de-brasa': (3, 3), 'ferro-de-amanhã': (2, 6), 'ferro-da-outra-margem': (5, 5)}, 'rossio_de_castro_do_sal': {'barrilheira': (6, 6)},
 'penha_das_rosas': {'roseira-da-penha': (2, 2)}, 'toca_do_sal_12': {'prata-de-salina': (6, 6)}, 'ruinas_da_garca_9': {'ferro-de-soleira': (4, 4)}, 'ruinas_da_garca_20': {'vespeiro-azul': (1, 1)},
 'ruinas_da_garca_36': {'ouro-dalva': (4, 4)}, 'cripta_dos_vericor_8': {'prata-viúva': (4, 4)}, 'cripta_dos_miraves_6': {'chumbo-mudo': (4, 4)}, 'cripta_dos_miraves_3': {'candeia-de-cova': (2, 2)},
 'mina_da_nevoa_13': {'azougue-velho': (5, 5)}, 'ruinas_do_urso_35': {'ferro-cego': (5, 5)}, 'ruinas_do_urso_24': {'cobre-irmão': (4, 4)}, 'covil_dos_sinos_3': {'ouro-dormido': (6, 6)},
}, RECEITA={
 'latão-de-pregoeiro': (('som', 'sal'), 'sal'), 'bronze-tardio': (('som', 'gelo'), 'noite'), 'ferro-gêmeo': (('sangue', 'elo'), 'a-dois'), 'ouro-de-feirante': (('sal', 'podridão'), 'sozinho'),
 'amieiro-de-parteira': (('água', 'vida'), 'benta'), 'osso-de-fogueira': (('fogo', 'vento'), 'carvão'), 'ferro-de-penhor': (('espinho', 'sangue'), 'sangue'), 'ferro-semente': (('vida', 'fome'), 'céu'),
 'aço-de-neblina': (('fogo', 'gelo'), 'carvão'), 'aço-anzol': (('passagem', 'espinho'), 'sal'), 'couro-de-defunto': (('silêncio', 'podridão'), 'noite'), 'osso-de-responso': (('vento', 'mente'), 'sozinho'),
 'estanho-do-dado-guardado': (('sorte', 'tempo'), 'noite'), 'aço-de-trégua': (('vazio', 'elo'), 'a-dois'),
}, PISTA={
 'latão-de-pregoeiro': 'todo sino de pregoeiro é salgado, e ele diz que é contra a ferrugem', 'bronze-tardio': 'em noite de geada, o sino da charneca toca duas vezes para quem puxou uma',
 'ferro-gêmeo': 'uma viúva soube do marido antes da carta; a peça era de ferro de campo de batalha', 'ouro-de-feirante': 'a espada "Épica" que entortou na primeira pedra era ferrugem salgada por baixo',
 'amieiro-de-parteira': 'a parteira velha molhava a vara na pia do santuário', 'osso-de-fogueira': 'um acampamento queimado em que não sobrou nem o osso da janta',
 'ferro-de-penhor': 'o martelo do velho Guiomar aparece em três livros de contas, sempre com sangue no cabo', 'ferro-semente': 'um veio esgotado há cem anos, uma picareta nova ao lado, e o chão regado',
 'aço-de-neblina': 'o melhor aprendiz de Borda errou a têmpera, e não contou', 'aço-anzol': 'o arpoador que voltou contando a viagem agarrado ao bicho', 'couro-de-defunto': 'um coveiro que cochilava entre os que se levantam',
 'osso-de-responso': 'o frade que acertou três culpados e foi mandado calar', 'estanho-do-dado-guardado': 'todo Ninkel ruim é irmão de um Ninkel perfeito, do mesmo mês',
 'aço-de-trégua': 'só se faz com alguém que o odeia segurando o outro cabo',
}, REGRAS={
 'telhado': {'lugar': 'vale_do_corvo', 'sai': 'metal:1', 'poe': {'chumbo-manso:1': 4, 'chumbo-doce:2': 1}}, 'pote': {'tipo': 'cidade', 'sai': 'erva:1', 'poe': {'leite-de-surucucu:1': 1}},
 'rejeito': {'mat': 'ouro-de-tolo', 'n': 4, 'lugares': ('castro_branco', 'ribeira_da_nevoa', 'souto_negro')},
 'estrela': {'mat': 'ferro-de-estrela', 'n': 4, 'dias': (120, 400), 'longe': 2, 'sinais': ('um curral inteiro não dorme há três noites', 'a runa da porta falhou sem motivo', 'um velho anão mandou cobrir a bigorna antes do anoitecer')},
 'geada': {'mat': 'flor-da-geada', 'janela': (638, 91)}, 'andeja': {'mat': 'erva-andeja', 'n': 1}, 'queimada': {'mat': 'pinho-da-queimada', 'dias': (60, 364), 'n': (1, 3)},
 'liga_rival': {'ligas': ('osso-de-fogueira', 'ferro-semente'), 'mao': 6}, 'liga_nunca': ('aço-de-trégua',), 'tregua_rancor': 30, 'mente': {'cobica': 2},
})
MATERIAIS.setdefault('SEGUNDA', {'ferro-do-brejo': 'fome', 'prata-de-salina': 'silêncio', 'chumbo-doce': 'tempo', 'ouro-dalva': 'sangue', 'bronze-da-maré': 'água', 'seda-surda': 'elo', 'pele-do-lobisomem': 'mente', 'osso-de-gigante': 'terra', 'pinho-da-queimada': 'vida'})
EFEITOS = dict(
    fora=('pesa', 'abre'),
    nomes={'i0639': ('A Acha da Promessa', 'poupa'), 'i0644': ('O Arnês do Juramento', 'hospeda'), 'i0645': ('O Bordão da Viúva', 'guarda_luto'), 'i0646': ('O Escudo do Rei Velho', 'herda')},
    sem_decreto=('i0637', 'i0653', 'i0654'),
    presencas={'i0655': ('O Bordão da Serra', ('porta', 'dorme_a_serra'))},
    mais={'i0646': {'tecnica': 'brado'}},
    conta=dict(nasce=1, presenca=2),
    raio_onde='vale_do_corvo')
FERAS = {}
OFICIOS = {}      # área 4 (ofícios): o código da seção 1 do 04_SO_O_MESTRE.md
MITICAS_ENTRADA = {'i0655': dict(fogo='dragao', lugar='trancada', saber=None, preco=None, palavra='contra', alvo='dragão', presenca=['porta'], modo='uma', muda=False, dado=False, quem=None, d=None)}   # vai em peca/IID.mitica (o item já nasceu); se o IID não existir mais, nada
GASTOS_ENTRADA  = {'fogo': {'dragao': 'i0655'}, 'lugar': {}}      # a trancada NÃO entra como gasta: seção 4
DESPERTA_OF = {      # sempre por nucleos.desperta_ef(E, feito, n), com a chave `feito/ID` (a obra, a peça ou o chefe), separador sempre `/`: o mesmo feito não soma duas vezes, venha da área que vier
 'nega_ele_pede': 1, 'fria': 2, 'fugiu_foi_embora': -2, 'fugiu_reforjado': 1,             # a obra (seção 2)
 'mitica_muda': 6, 'mitica_acorda': 15, 'mitica_solta': 4, 'mitica_desfaz': -12,      # a saga. As duas primeiras usam a chave 'nasce/IID', que só soma a diferença (6, depois mais 9). Nascer (15; de chefe, 16) é só da 3, na mesma chave; presença usada (2) é só da 2, feito 'presenca/IID/DIA': aqui não se dispara nenhum dos dois
 'caca_chefe_que_pensa': 1, 'tambor_de_dragao': 2, 'urko_ajudado': -1}                    # os outros ofícios
ATOS_TETO = {3: 2, 4: 4, 5: 7}                     # atos contados na entrada: um a menos que a virada
RIVAL = dict(mao=6, fora_de='povoado do eu', exclui='quem tem laço 40+ com o eu')      # o de maior mão; empate, sorte_fixa('SAGA|rival|PID')
VELHO = dict(papel='ferreiro', mao_min=4)          # o mais velho que casar, fora do povoado do eu; não havendo, o boato vem na estrada
BOATOS_FOGO = {'raio': 'penhascos_das_aguas', 'frio': 'brejo_do_ferro'}     # um na entrada, o outro na vez seguinte da fila
MANIA_FIXA = {'urko': 'some', 'herinada': 'troca', 'feroria': 'corrige', 'ferorada': 'mede', 'jorano': 'quem', 'lucinda': 'boca', 'joranina': 'jura', 'eloi': 'ponto', 'erorino': 'retalho', 'droggash': 'fundo'}     # vence o sorteio; se a alma (14) de alguém disser o contrário, vale a alma
FALHA_DA_ARCA_LEMBRA = 2                           # na 2ª falha da arca de passagem vem a ficha do cais
COMPRA_BORRA = dict(cada_dias=(20, 40), preco='metade da matéria do lacre, do caixa do peçonheiro', por=('jarro', 1), muda_umbral_dias=7)
TARDIA = (200, 201)                                # o dia: 200 + sorte_fixa % 201; se o dono morrer antes, ela sobe no dia da morte
OFICIOS.update(MITICAS_ENTRADA=MITICAS_ENTRADA, GASTOS_ENTRADA=GASTOS_ENTRADA, ATOS_TETO=ATOS_TETO, RIVAL=RIVAL, VELHO=VELHO, BOATOS_FOGO=BOATOS_FOGO, MANIA_FIXA=MANIA_FIXA, FALHA_DA_ARCA_LEMBRA=FALHA_DA_ARCA_LEMBRA, COMPRA_BORRA=COMPRA_BORRA, TARDIA=TARDIA, DESPERTA_OFICIOS=DESPERTA_OF)
OFICIOS.update(SAGA_LUGARES=dict(rocha='penhascos_das_aguas', sinos='charneca_dos_sinos', brejo='brejo_do_ferro'))      # a saga (parte 2): onde ficam os lugares que o jogo não diz antes da hora
ARMAS = {}
ARMAS.update(erguer=dict(frase='onde você aprendeu a ter medo do teto?', idade=100, povo='anão', nomes=('Taskar',)),
             dente=dict(linha='no fundo do corte, marca de dente', despertar=40, passa=6, cada=90),
             raspado='Debaixo do couro do cabo há um nome raspado a faca: não se lê. O couro foi trocado há menos de um ano, e quem trocou viu o que estava embaixo.')
VESTES = dict(coros=(      # área 6, a entrada: (a chave do sorteio, os papéis, a essência, a categoria das três peças)
    ('1', ('guarda', 'porteiro', 'vigia'), 'terra', 2),
    ('2', ('bandido', 'capitão', 'salteador'), 'sangue', 2),
    ('3', ('curandeiro', 'curandeira', 'parteira'), 'vida', 3)), nivel=25)
ELEMENTOS = {'ONDE_PUXA': {'charneca_dos_sinos': 'som', 'grutas_do_vento': 'vento', 'brejo_do_ferro': 'sangue', 'souto_das_aguas': 'água', 'bosque_do_urso': 'vida', 'penha_das_rosas': 'espinho', 'castro_do_sal': 'sal'},
 'ACORDA': {'charneca_dos_sinos': 'o que se fala em voz alta ali chega inteiro aos dois povoados vizinhos, na voz de quem falou. Bom: um aviso corre sem mensageiro. Ruim: uma confissão, o preço de uma encomenda, um nome. O '
                                  'segredo (14) de quem passar por ali se espalha, 1 em 3',
            'souto_das_aguas': 'sobe uma névoa até Várzea da Névoa: por 7 dias nenhuma tropa, bando ou cobrador acha a vila, e nenhum doente sai dela. Poço cheio na seca',
            'bosque_do_urso': 'tudo brota: madeira e erva voltam ao teto, ferida cura em dobro ali, grávida pare antes. E os ursos acordam com fome e descem ao povoado mais perto na terceira noite',
            'penha_das_rosas': 'a roseira fecha a estrada e as portas: três dias em que ninguém entra nem sai. Quem estava fugindo fica preso com quem o perseguia. Fogo a abre, e ela não floresce por um ano',
            'castro_do_sal': 'todo encanto, poção e pedra de feitiço na vila dorme por 7 dias (não se estraga), e nenhum morto se levanta num raio de um dia. A feira de magia perde a semana; um cerco com mago também',
            'grutas_do_vento': 'o vento muda de sentido: sai. Traz para fora o que estava lá dentro: 1 unidade de matéria do lugar na boca, ou o que andava caçando no fundo (metade a metade)',
            'brejo_do_ferro': 'ferida aberta ali não fecha nem mata, por 7 dias. Quem está morrendo não morre enquanto não sair. E o rastro de quem já sangrou naquele chão, em qualquer ano, brilha de noite'},
 'QUEM_SABE': {'mão-de-chumbo': ('gente', 'droggash'),
               'risco-de-sal': ('gente', 'urraca'),
               'enxurrada': ('gente', 'terina'),
               'carrapicho': ('gente', 'noreu'),
               'aposta': ('gente', 'mararada'),
               'contra-palavra': ('gente', 'tomasia'),
               'raiz-mestra': ('gente', 'lauro'),
               'mão-limpa': ('gente', 'fabio'),
               'chama-mão': ('gente', 'roque'),
               'sombra-a-sombra': ('gente', 'mecia'),
               'nó-na-língua': ('gente', 'mecia'),
               'moeda-quente': ('gente', 'mecia'),
               'rédea-do-vento': ('lugar', 'grutas_do_vento'),
               'sino-de-guerra': ('lugar', 'charneca_dos_sinos'),
               'ferida-trocada': ('lugar', 'brejo_do_ferro'),
               'enquanto-eu-rezar': ('lugar', 'bosque_do_urso'),
               'sopro-do-cogumelo': ('escrito', 'souto_das_aguas'),
               'parede-de-terra': ('segredo', 'os_velhos'),
               'caminho-de-raiz': ('laço', 'aldo'),
               'volta-para-casa': ('livro', 'ribeira_da_nevoa'),
               'hora-emprestada': ('escrito', 'ruinas_da_garca'),
               'trovoada': ('escrito', 'ruinas_do_urso'),
               'ferrugem': ('escrito', 'cripta_dos_vericor'),
               'hora-surda': ('escrito', 'cripta_dos_miraves'),
               'dobra': ('escrito', 'ruinas_da_garca'),
               'prato-alheio': ('fora', 'r_quitania'),
               'voz-de-dentro': ('fora', 'r_grundar')},
 'FORTE': ('charneca_dos_sinos',),
 'MAIS_NO_CONTADOR': {'charneca_dos_sinos': 2},
 'FAZ': {'charneca_dos_sinos': {'ouve': 3},
         'souto_das_aguas': {'some': 'varzea_da_nevoa'},
         'bosque_do_urso': {'brota': True, 'cura': 2, 'bicho': 'urso'},
         'penha_das_rosas': {'fecha': 3},
         'castro_do_sal': {'surda': True},
         'grutas_do_vento': {'boca': True},
         'brejo_do_ferro': {'segura': True}},
 'BALANCA': {'em': 20, 'peso': 10, 'cada': 182, 'volta': 91},
 'FUNDO': {'cada': 10, 'vale': 1, 'ano': 2},
 'ACORDA_ANO': 4,
 'BALANCA_DIZ': 'E no mesmo instante {n} está de pé ao lado da marca de onde vocês saíram, com a roupa daquele dia, e pergunta por que está todo mundo tão velho de cara.',
 'FECHA_DIZ': 'a roseira que cresceu numa noite',
 'BICHO_DIZ': {'urso': 'os ursos desceram', 'solto': 'o que caçava no fundo saiu'},
 'SINAL_ACORDA': {'charneca_dos_sinos': 'o que se diz na charneca chega às vilas na voz de quem disse',
                  'souto_das_aguas': 'uma névoa baixa subiu do ribeiro e não quer ir embora',
                  'bosque_do_urso': 'no bosque brotou tudo de uma vez, e os bichos andam inquietos',
                  'penha_das_rosas': 'a roseira cresceu numa noite por cima da estrada',
                  'castro_do_sal': 'na vila, lume de encanto não acende',
                  'grutas_do_vento': 'o vento da gruta virou, e traz coisa de dentro',
                  'brejo_do_ferro': 'a água do brejo está mais vermelha, e há quem jure que brilha de noite'}}
ATIVAS = {}
ATIVAS['fixas'] = {
 'nuno': (('conta_tres', 3),), 'ursula': (('bate_dois', 2), ('segue_cava', 3)), 'herorino': (('corda_dois', 1),),
 'simao': (('ouve_ferro', 2),), 'herarina': (('ouve_ferro', 1),), 'tome': (('muda_forma', 2), ('poe_obra', 2)),
 'ines': (('bate_escuta', 3),), 'olimpia': (('arranca_uma', 3),), 'leonor': (('tapa_boca', 3),), 'lauro': (('le_agua', 3),),
 'nora': (('ceva', 3),), 'aldo': (('tira_vivo', 4),), 'felicia': (('paga_mato', 3),),
 'josefa': (('diz_errado', 2),), 'sancha': (('espera_curva', 2),), 'graca': (('dois_fogos', 2), ('paga_noticia', 2)), 'afonso': (('troca_rastro', 3),), 'tarvok': (('crava_marco', 3),),
 'fausto': (('cala_espera', 3), ('levanta_vai', 3)), 'urraca': (('verdade_troca', 3),), 'isabel': (('testemunha', 2),), 'tisso': (('pede_muito', 3),),
}
ATIVAS['mestres'] = {   # quem ensina por ofício (a `porta.mestre` do desenho): se ninguém vivo da lista fixa a tem, uma pessoa do primeiro destes papéis que tiver gente viva, por sorte fixa
 'conta_tres': ('capitão', 'guarda'), 'bate_dois': ('ladino', 'aventureiro'), 'canta_golpe': ('caçador', 'aventureiro'), 'eu_disse': ('aventureiro',), 'corda_dois': ('mineiro', 'guarda'),
 'balde_tempera': ('ferreiro',), 'choque_tempera': ('ferreiro',), 'deixa_ferro': ('ladino', 'aventureiro'), 'arranca_ferro': ('curandeiro', 'caçador'), 'toma_mal': ('curandeiro', 'benzedeira', 'bruxa'), 'cobra_junto': ('aventureiro',),
 'quebra_ler': ('ferreiro',), 'sei_onde': ('ferreiro',), 'forja_contra': ('ferreiro',), 'nasce_cru': ('ferreiro',), 'leva_brasa': ('ferreiro',),
 # as da lista fixa: o próximo do mesmo papel, quando quem a tinha morre
 'ouve_ferro': ('ferreiro',), 'muda_forma': ('ferreiro',), 'poe_obra': ('ferreiro',), 'bate_escuta': ('mineiro',), 'arranca_uma': ('mineiro',), 'tapa_boca': ('ladino', 'mineiro'), 'le_agua': ('druida', 'benzedeira', 'lenhador'),
 'segue_cava': ('ladino', 'caçador'), 'ceva': ('caçador',), 'tira_vivo': ('druida', 'caçador'), 'paga_mato': ('ancião', 'druida'), 'diz_errado': ('bardo', 'ladino'), 'espera_curva': ('caçador',), 'dois_fogos': ('mercador',),
 'troca_rastro': ('caçador',), 'paga_noticia': ('mercador', 'taverneiro'), 'crava_marco': ('mineiro', 'guarda'), 'cala_espera': ('mercador',), 'verdade_troca': ('bardo', 'sacerdote'), 'testemunha': ('escriba', 'sacerdote'),
 'pede_muito': ('taverneiro', 'mercador'), 'levanta_vai': ('mercador',),
}
ATIVAS['de_quebrar'] = ('quebra_ler', 'sei_onde', 'forja_contra')      # quem está em nao_quebram não ensina estas
ATIVAS['nao_quebram'] = ('eulalia', 'simao', 'davi', 'i1216', 'i1281')
ATIVAS['entrada'] = (   # (chave, dias depois da etapa, o que corre na boca de taverna; um por vez, pela fila comum)
 ('balcao', 2, 'um comprador fica calado tanto tempo do outro lado do balcão que o vendedor baixa o preço sozinho'),
 ('destinos', 9, 'alguém se despede na taverna de três pessoas, e diz a cada uma um destino diferente'),
 ('ouvido', 16, 'um ferreiro encosta o ouvido no ferro e manda todos calarem a boca'),
 ('sal', 20, 'no ermo acharam sal no chão, limpo demais, ao lado de uma pegada'),
 ('fogo', 30, 'há quem viu um fogo aceso longe da estrada, sem ninguém junto dele'),
 ('pedra', 35, 'um mineiro jura que bateu numa pedra, ouviu resposta, e mandou todos para longe'),
 ('obra', 91, 'uma obra vendida há pouco sumiu, e o comprador não se acha'),
)
PASSIVAS = dict(REGRA=dict(troca_palma='graca', um_por_vez='nuno', suor_reza='fabio', erro_guardado='simao', ouvido_credor='isabel', sai_chuva='ursula', dor_depois='mushag', deixa_um='aldo',
    lei_fogo=('rolko','tania','mateus'), fiel_balanca='lino', ferro_primeiro='urko', ferro_pai='jorarado', sonho_ferro=('nara','feroria'), barganha_chao='ernesto'),
  CADEIRA=dict(tisso='pascoal', agueda=None), BANCO=('hugo','adelaide','gilo'), LARGOU=dict(ernesto='terinada'))
RAMOS_GENTE = {
 'inacio':   ('aguas',          {'agua': 'nevoa'}),
 'valora':   ('fogo_so',        {'memoria': ['peso', 'fome']}),
 'simao':    ('molde_quebrado', {}),
 'tome':     ('fila',           {}),
 'herarina': ('peca_so',        {}),
 'eulalia':  ('peca_so',        {}),
 'urko':     ('pano_velho',     {}),
}
FILA = [
 (9,  'firma',     ('nuno', 'porta'),           ('herorino', 'porta')),
 (16, 'sem_sombra','inacio',                    None),
 (23, 'encomenda', ('herinada', 'pele_alheia'), ('lucinda', 'pele_alheia')),# Lucinda é do núcleo: só a encomenda, sem gravar lado
 (37, 'dada',      'eu',                        None),
 (44, 'panela',    None,                        None),
 (52, 'sinal1',    ('cosme', 'porta'),          ('nelo', 'porta')),
 (80, 'firma',     ('taskar', 'praca'),         None),
]
SINAIS_TRAICAO = {'sinal2': (14, 28), 'sinal3': (28, 42), 'ato': (42, 56)}
PROVADOR = 'daninina'
RAMOS = dict(GENTE=RAMOS_GENTE, FILA=FILA, SINAIS=SINAIS_TRAICAO, PROVADOR=PROVADOR)
CABOS_DO_SAVE = {
 'estrada_pedra_verde_ponte_da_cruz': dict(n='Belmiro da Foice', ind='sem_nada', mo='fome', teme='fogo', plano1='levar', outros=['arrastado', 'primeira'],
    boca='os da estrada de Pedra Verde pediram pão antes de pedir prata'),
 'estrada_pedra_verde_varzea_brava': dict(n='Ourico', ind='couro_velho', mo='ordem', teme='sangue', plano1='tempo', outros=['segundo'],
    boca='na estrada da Várzea Brava há dois homens que param carroça, olham a carga e deixam passar'),
 'estrada_castro_do_sal_pedra_verde': dict(n='Zulmira', ind='segundo', cabo='pe_leve', mo='divida', teme='agua', plano1='trapo', outros=[],
    boca='quem vem do sal paga taxa a uma mulher de luva, e ela dá recibo') }
FIXAS_MESTRE = {
 'estrada_pedra_verde_ponte_da_cruz': dict(k='lustre', ela=1, nome='o fardo na corda', sinal='sapé amarrado alto demais para secar'),
 'charneca_dos_sinos': dict(k='sino', nome='a corda que sai do chão', mestre=1, sinal='uma corda nova num lugar sem ninguém'),
 'covil_dos_sinos_2': dict(k='sino', nome='o que pende na galeria', mestre=1, despertar=2, sinal='um eco que chega antes do passo') }
CENA = dict(CABOS_DO_SAVE=CABOS_DO_SAVE, FIXAS_MESTRE=FIXAS_MESTRE)
REINOS = {'SEGREDO': {'altafonte': {'t': 'Isaura não lança nada há dois anos: a moça ao lado lança por ela',
                           'p': ['ela só atende à tarde (diz-se que é a idade)', 'o chão da Sala acende um passo à esquerda dela', 'a moça fica rouca no dia seguinte'],
                           'se': 'contado na Sala: a cadeira cai, e os Luzarte tomam a Mesa'},
             'runal': {'t': 'as runas ouvem: tudo o que se diz numa soleira desce para o porão da guilda',
                       'p': ['porteiro nenhum aceita convite para jantar', 'a porta se abre antes de o dono dizer a palavra', 'no porão, prateleiras de tabuinhas com a data de cada conversa'],
                       'se': 'a runa na oficina DELE também ouve: a guilda sabe o que ele forja'},
             'vau_do_eco': {'t': 'a Torre rachou no Dia 310; por dentro é um poço, e está seco',
                            'p': ['luto sem defunto: ninguém sabe dizer por quem', 'o eco da ponte responde com frase que ninguém disse, em sotaque de Belogar', 'pedra atirada pela fresta não faz barulho de chegar'],
                            'se': 'descer: ermo da área 13, e a primeira prova de que as Torres bebem'},
             'lume_de_baixo': {'t': 'os mudos não são mudos: a prova dos sete anos é feita ao lado do forno, e o vidro bebe o truque da criança',
                               'p': ['filho de mudo nascido na estrada costuma ter dom', 'os claros mais fortes saem na semana da prova', 'Bartolo acendeu uma lâmpada com a mão, uma vez, e quebrou-a'],
                               'se': 'provado: sete em cada dez ganham voto, e a Mesa cai ou atira'},
             'pomar_dos_sete': {'t': 'as lembranças entregues são dadas a crianças que ouviram pouco: há meninos que se lembram de guerras',
                                'p': ['uma menina de oito anos assobia cantiga de quartel', 'ela chama um estranho pelo nome certo', 'a prateleira das maçãs tem etiqueta com nome de gente'],
                                'se': 'as mestras farejam que Ferroem guarda duas vidas: por UMA lembrança de Ferord ou de Fenrir ensinam um grau 3 inteiro. Quem a recebe passa a existir, e um dia bate à porta dele'},
             'barra_branca': {'t': 'a carga de cal que rachou a Torre foi trocada de propósito, por sal pago duas vezes',
                              'p': ['o fiscal comprou casa acima do ordenado', 'nas Salinas de Fora há sacos com lacre de Quitânia', 'o recibo tem a letra do Primeiro Credor'],
                              'se': 'o Selo queria a Maré: mais magia no norte, mais despertar, e o dragão se mexe de cima do ouro'},
             'mealha': {'t': 'há um cordão sem nome, no alto, mais velho que o Muro, e ele cresce sozinho à noite',
                        'p': ['os vigias trocam de turno para não ficar embaixo dele', 'a escada daquele pano de parede foi queimada', 'os nós são do mesmo jeito dos do Selo'],
                        'se': 'é a dívida da Casa-Mãe; puxado inteiro, desce até o chão da praça'},
             'penhor_da_ribeira': {'t': 'as viúvas compram de volta, escondidas, os penhores de criança, e os queimam',
                                   'p': ['o leilão de quinta acaba cedo demais', 'há meninos sem nó trabalhando na cozinha delas', 'as três nunca foram casadas'],
                                   'se': 'denunciar dá recompensa grande; calar dá três aliadas que sabem de toda peça que passa'},
             'trigais': {'t': 'o silo do meio está vazio há dois anos; Ilduara sela areia',
                         'p': ['não há rato no silo do meio', 'as carroças saem dali e voltam pesando igual', 'ela prova o pão antes de dar aos filhos'],
                         'se': 'conhecido: fome em metade do leste e guerra pelo pão de Belogar. Ela compra tempo até a colheita, e está quase conseguindo'},
             'dois_fiadores': {'t': 'a mesa de letras vende em segredo o nome do portador a quem pagar, inclusive a quem quer matar o ferreiro',
                               'p': ['dois homens na ponte sabiam da letra dele antes de ele dizer', 'o escrivão escreve com duas tintas', 'uma letra dele aparece copiada no bolso de um morto'],
                               'se': 'com prova, a mesa paga pelo silêncio: ele passa a escolher o portador, uma vez por ano'},
             'vila_quite': {'t': 'quitar tudo tem preço escondido: o último nó é a posteridade. Ninguém ali terá neto',
                            'p': ['não há berço à venda em Quitânia inteira que venha de lá', 'Aldonça paga quem a chame de avó', 'a letra miúda do último recibo diz "e o que vier"'],
                            'se': 'vale para o jogador se ele quitar o ÚLTIMO nó por escrito em Mealha: avisar pela letra miúda ANTES. Rasgar o recibo diante do Selo desfaz'},
             'juramento': {'t': 'o juiz não fugiu: achou o ano de 949, leu a Cláusula, e está escondido em Belogar com o livro',
                           'p': ['a página do índice foi arrancada com cuidado, por quem respeita livro',
                                 'alguém manda flores às escrivãs, com barro de Belogar no vaso',
                                 'um hóspede na Ermida Verde corrige a conta do taverneiro sem ser perguntado'],
                           'se': 'o livro vale uma coroa: Gilela o queima, os Astolan o leem em voz alta, Gualter o quer inteiro'}},
 'OCULTO': {'fora/r_grundar': {'vergonha': 'a forja funda foi trancada por vergonha: ali se fez o Bordão da Serra (544), e o rei que o fez vendeu o irmão por ele',
                               'mentira': '"por respeito"',
                               'trancou': 545,
                               'rei_velho': 'Hodrun',
                               'irmao': 'Ulvek',
                               'nome_raspado': 'Ulvek',
                               'chave': ('a do Terceiro Sino', 'a matriz de Urka'),
                               'pistas': []},
            'fora/r_mares': {'vergonha': 'afundaram o sétimo porto em 1141 para matar uma dívida com Quitânia',
                             'mentira': '"são sete, conte": são seis',
                             'fiador': 'marulho',
                             'almas_mortas': 1300,
                             'vivos': ['quinado', 'lanterna'],
                             'pistas': []},
            'fora/r_grundar/hurdum': {'segredo': 'não forja há nove anos: as mãos tremem. A peça da Prova é de outra mão', 'de': 'dolga', 'limite': 'se lhe perguntarem na frente do Livro, ele diz'},
            'fora/r_grundar/dolga': {'nome': 'Dolga',
                                     'povo': 'anão',
                                     'idade': 39,
                                     'onde': 'escoria',
                                     'mao': 8,
                                     'segredo': 'filha do rei; ele mandou raspar o nome dela porque ela forjou com núcleo, e hoje a coroa dele está de pé na bigorna dela',
                                     'quer': 'ouvir o nome dela dito na praça',
                                     'medo': 'virar igual a ele',
                                     'nunca': 'pôr núcleo de bicho que não morreu de frente'},
            'fora/r_grundar/kreldia': {'segredo': 'o fogo de 611 apagou uma noite, há seis invernos; ela o acendeu com pederneira e não contou', 'quem_sabe': 'um foleiro que mora em Belogar'},
            'fora/r_grundar/ulgrek': {'segredo': 'tem a metade da chave no pescoço, e ouve a bigorna de baixo quando não há ninguém lá', 'teme': 'que ela esteja chamando'},
            'fora/r_grundar/hargia': {'segredo': 'no inverno passado fechou na hora certa com o irmão do lado de fora. Conta alto para não ouvir batida'},
            'fora/r_mares/tiberio': {'segredo': 'sabe que são seis; o pai dele abriu a comporta', 'teme': 'que contem as cadeiras em voz alta', 'limite': 'não manda matar, e já lhe pediram duas vezes'},
            'fora/r_mares/sabina': {'segredo': 'é Falaroz, a última; guarda o selo da casa no fundo de um barril de piche', 'quer': 'saber se quer Várzea da Névoa de volta', 'teme': 'carta com brasão'},
            'fora/r_mares/nessico': {'segredo': 'tem vinte e dois nomes de Marulho no caderno dos doentes, e o primeiro é o do enfermeiro dele', 'teme': 'que Quitânia leia o caderno'},
            'fora/r_mares/quinado': {'nome': 'Quinado',
                                     'povo': 'elfo',
                                     'idade': 131,
                                     'onde': 'porto_manco',
                                     'papel': 'enfermeiro',
                                     'segredo': 'era o sineiro de Marulho: na noite de 1141 o sino não tocou, e ele acha que a culpa é dele',
                                     'quer': 'tocar aquele sino uma vez',
                                     'nunca': 'dizer o ano em que nasceu'}},
 'SEGREDO_CIDADE': {'porta_da_neve': 'a porta foi tomada, uma vez, por dentro: em 980 a guarda fechou contra os próprios mineiros dos Corredores. Batiam até o terceiro dia',
                    'bigorna_velha': 'a peça da Prova chega de noite, numa carroça de sucata',
                    'fornalha_do_meio': 'o fogo de 611 tem seis anos',
                    'candeia': 'o mofo branco vem da água, e a água vem de baixo do Terceiro Sino: está morna (é o despertar; ver 12)',
                    'poco_do_eco': 'a batida que volta é a da bigorna trancada. Repete sempre a mesma peça, e para no mesmo golpe',
                    'livro_de_pedra': 'o nome raspado mais velho é o do irmão, não o do rei: Ulvek. O cortador deixou o U por fazer direito, de propósito',
                    'escoria': 'metade da obra que Grundar exporta com orgulho sai dali, sem dizer',
                    'foz_da_penha': 'os três barcos traziam os Falaroz. A rua de cima inteira sabe, e ninguém pergunta',
                    'barra_grande': 'a areia do canal é a da comporta aberta em 1141. Draga-se, e sobe osso',
                    'sal_branco': 'os quadros velhos eram terra de Marulho: a escritura foi ao fundo com o cartório',
                    'cordame': 'construiu os barcos daquela noite. O livro de obra diz "seis cascos, sem lanterna"',
                    'porto_manco': 'nasceu como hospital dos que saíram da água',
                    'lanterna': 'a luz falha uma noite em nove de propósito: é quando os de Marulho vão ao mar, na maré baixa, visitar a cidade. A Lanterna Apagada são os filhos deles',
                    'marulho': 'na maré grande baixa, os telhados aparecem e os sinos tocam sozinhos. Vive gente nas duas torres mais altas: 40 pessoas, que saem por barco e não dizem de onde'},
 'CAMADA': {'caravana': ('traz na carga uma pessoa vendida', 'a mula da ponta come por duas', '+teto, e um reino inteiro finge que não sabia'),
            'casamento': ('o noivo é um substituto pago; o verdadeiro fugiu para as Marés', 'ele erra o nome da própria mãe', 'a festa vira +leito dos dois lados, ou um segredo que rende o que se quiser'),
            'emprestimo': ('a comida é da vila ao lado, comprada barata há um mês', 'o saco tem a costura de Pedra Velha', 'o contrato cai: a vila fica com o pão e sem o nó'),
            'entrega': ('na lista há um nome a mais: o de quem sabe demais', 'a última linha tem a tinta mais escura', 'tirar o nome salva um aliado que não se conhecia'),
            'fecho': ('os dois reinos combinaram, para subir o preço e dividir', 'as duas pontes fecham à mesma hora', 'contado no mercado: o fecho dura uma semana só, e os dois ficam com raiva dele'),
            'espia': ('o espião trabalha para os dois, e está cansado', 'ele paga a conta com moeda de lá e de cá', 'pode virar gente dele: abre o próximo lance de cada lado'),
            'aliciar': ('querem as mãos fora do outro, não querem as mãos', 'na bancada prometida há poeira velha', 'o ferreiro volta, humilhado, e devedor de quem o avisou'),
            'refugiados': ('o de nome matou quem os perseguia, e não conta', 'ele se senta sempre de frente para a porta', '+sangue se entregue tarde; um defensor leal se guardado'),
            'marcos': ('foi a gente da vila que moveu a pedra, por um pasto', 'o rastro na lama é de tamanco', 'apaga `marco` na hora, e envergonha a vila'),
            'ultimato': ('um dos dois motivos é plantado', 'a prova chegou rápido demais', 'desmontado o falso, sobra um pé: cai no chão'),
            'tregua': ('os dois capitães não querem mais, e mentem para as capitais', 'as espadas voltam limpas da patrulha', 'calar: +90 dias de paz. Contar: dois enforcados, e guerra'),
            'perdao': ('o morto devolvido não é aquele', 'o dente de ouro está do lado errado', 'dizer custa a paz; calar custa a uma viúva')},
 'SEGREDO_PONTE': {'portela': {'t': 'Leocádia apaga as velas dos que mentiram o tom, para os proteger: quem entra fraco em Orvália morre lá dentro',
                               'p': ['ela só apaga vela de gente nova [parece maldade]', 'os que ela barra ganham pão', 'Zeferino é irmão dela'],
                               'se': 'denunciada, sobe um capitão que deixa passar todos'},
                   'fiado': {'t': 'Tadeu não é penhor de ninguém: o pai pagou há três anos. Berenice esconde o recibo, porque ele a chama de mãe',
                             'p': ['no cordão dele não há nó', 'Firmina para de escrever quando se fala nele', 'Ximeno manda dinheiro ao pai, em nome da Casa'],
                             'se': 'dizer ao menino custa-lhe a única mãe; calar custa a um pai. As duas contas são certas'},
                   'batente': {'t': 'Durva pergunta de quem se é filho porque espera uma linhagem: a de quem levou a metade de uma chave',
                               'p': ['ela pergunta só a ferreiro', 'na bigorna da porta há um risco com a forma de meia marca', 'ao ouvir certo nome antigo, manda abrir e chora'],
                               'se': 'é o degrau 4 do fio de Ferroem (tronco, seção 3): só depois do 1 e do 2, e nunca pela boca do Mestre antes'},
                   'barra': {'t': 'na maré mais baixa ouve-se um sino que não é de porto nenhum. Olavo sabe de quem é: é filho de lá',
                             'p': ['ele rema sempre dando a volta no mesmo ponto', 'Mirela vende todo nome, menos o dele', 'na barca há um remo com o desenho de um sétimo porto'],
                             'se': 'o sétimo porto (4). Uma ida ao fundo, uma vez por ano'}},
 'PESSOA': {'isaura_serenal': 'já desconfia do poço, porque perdeu o tom na semana em que a de Vau do Eco rachou. O dela vinha de lá. Não contou: se é verdade, curou meio reino com o que era dos outros.',
            'bartolo_cinzel': 'tem tom, e forte. Escondeu aos sete anos porque a irmã não passou. Se mostrar, ganha o voto e perde os mudos.',
            'severo_luzarte': 'usa um anel de vazio por baixo da luva: sem ele, ouve as Torres engolirem, e não dorme. A faca que matou o filho foi feita por um mestre de Belogar que não sabia para quem; é a lâmina que ele procura, e o '
                              'filho ia contar a verdade à Mesa.',
            'aldonca_penaforte': 'a neta não existe. Contrata uma por temporada. A atual gosta dela de verdade, e está em penhor à Casa Trigal.',
            'gualter_mealheiro': 'a conta mais velha do livro, a que ele quer fechar, é a de Souto Alto. Acha que é a última e que depois dela fica livre. É a da própria Casa: fechando-a, derruba tudo. É o melhor aliado possível, e o pior '
                                 'inimigo se souber por outro.',
            'ilduara_trigal': 'além da areia, compra papel da Casa-Mãe por baixo, para derrubá-la num dia só. Se cai antes da colheita, cai junto.'},
 'TORRES': {'altafonte': 1, 'runal': 1, 'vau_do_eco': 0, 'lume_de_baixo': 1, 'pomar_dos_sete': 1, 'barra_branca': 1, 'setima': 0},
 'CLAUSULA': {'ano': 1219, 'lida': 0, 'deve': None, 'noticia': 'leram um papel velho em voz alta em Mealha'},
 'SELO': {'conta': 0},
 'SAL_DIAS': 60,
 'TORRE_DESPERTA': 8,
 'MARE_PEQUENA': 5,
 'CREDOR': {'onde': 'ermida_verde', 'dias': 28},
 'PLANTA': (('selo', ('letra', 'olho')), ('luzarte', ('materia',)), ('segundo', ('sangue',))),
 'FALSO': 4,
 'CAMADA_CADA': 3,
 'AFOGA': 1,
 'SELO_FALA': 'O senhor paga. Os outros prometem. Por quê?',
 'DESPERTA': {'batida': 15, 'mina_nevoa': 1, 'batalha': 1, 'mitica_guerra': 10, 'queima': 1}}
TERRAS = {}
ALMA = dict(
    FIXAS={
        'gilela': dict(q='coroa', m='sangue_meu:hilda', s='penhor:fausto', d='prata:fausto', f='cerimonia', n='joelho', t='para pagar a guerra, deu em penhor as portas da cidade: o papel está com {com}, que só o guarda para outro'),
        'fausto': dict(q='lucro', m='grandes', s='de_noite:osoro', d='silencio:gilela', f='conta', n='palavra', t='não é dono do que vende: mede a cidade para quem comprou o papel, e enterra um marco por mês, de luva, no mato'),
        'pedro': dict(q='bicho_meu', m='escuro', s='viu:fausto', d='berco:herorino', f='so_entre_nos', n='mentir_morto', t='quando se perdeu, viu um homem de luva fina enterrar uma pedra riscada, e o homem lhe deu um doce para calar'),
        'herorino': dict(q='muralha', m='vazia:pedro', s='posto:nuno', d='nome:nuno', f='repete', n='para_tras', t='na madrugada em que Cecília morreu, ele tinha saído do portão por uma hora, e {com} assinou o turno mesmo assim'),
        'simao': dict(q='ultimo', m='mortos', s='calou:tome', d='ofensa:tome', f='pergunta', n='mal_feito', t='um núcleo falou com ele na bigorna, uma vez, e pediu. Ele entregou a peça assim mesmo'),
        'tome': dict(q='obra', m='inutil', s='vista:simao', d='aluguel:gilela', f='comida', n='viuva'),
        'taskar': dict(q='capa', m='fechado', s='anota:eu_3', d='vida:tarvok', f='da_terra', n='nome_dele', t='foi mandado para o sul com prata que não é dele: encomenda a mesma espada a cada ferreiro que ouve no compasso certo, e escreve para a serra o que achou'),
        'ursula': dict(q='dever_nada', m='farda', s='matou:-', d='vida:eu_3', f='nega_antes', n='de_pobre'),
        'nara': dict(q='ensinar', m='so', s='peca_alheia:-', d='vida:eu_3', f='corrige', n='sem_pedir'),
        'vesanado': dict(q='nome_limpo:eu_3', m='cobranca', s='assina:-', d='prata:-', f='oferece', n='mentir_morto', t='o nome com que assina custa juro por lua, e ele não sabe a quem paga'),
        'eulalia': dict(q='perdao:eu_3', m='vazia:eu_3', s='irmao:eu_3', d='silencio:lino', f='o_morto', n='mentir_morto', t='criou Ferroem como filho, e é a irmã mais velha: mesmo sangue, mais curto'),
        'lino': dict(q='de_pe:dulce', m='esquecer', s='os_velhos:-', d='silencio:eulalia', f='pela_metade', n='nomes'),
        'constanca': dict(q='livre', m='cobranca', s='fugido:-', d='vida:eu_3', f='reza', n='palavra', t='fugiu de um contrato de Quitânia levando o próprio papel: quem tem o papel na mão é dono dela, pela lei de lá'),
        'felicia': dict(q='verdade', m='sonho', s='os_velhos:-', d='enterro:irania', f='ditado', n='crianca'),
        'boskul': dict(q='quieto', m='trovao', s='os_velhos:-', d='vida:serafina', f='colheita', n='hospede'),
        'gilelina': dict(q='partir', m='mortos', s='os_velhos:-', d='semente:-', f='baixo', n='palavra'),
        'davi': dict(q='cair:baltasar', m='sangue_meu:gilanado', s='jogo:rosareu', d='aposta:inacio', f='ri_no_fim', n='pao'),
        'baltasar': dict(q='perdao:davi', m='gostar', s='descrente:-', d='ofensa:davi', f='baixo', n='palavra'),
        'gilanado': dict(q='de_verdade', m='riso', s='viu:baltasar', d='berco:rosareu', f='repete', n='mentir_morto', t='viu a luta do começo: a primeira faca foi de Justa, e Davi mandou calar'),
        'danano': dict(q='saber_morte:eu_2', m='so', s='nao_quer:-', d='silencio:-', f='pela_metade', n='para_tras', t='não quer ofício nenhum: anda atrás de quem lembra o irmão, e tem medo do dia em que a lembrança errar'),
        'herarina': dict(q='obra', m='grandes', s='dom:-', d='prata:-', f='maos', n='mal_feito', t='na Noite da Maré acordou sabendo mais do que remendar: a mão bate num compasso que ninguém lhe ensinou'),
    },
    SEGREDO_RESERVADO='os_velhos | sangue | S | - | - | 3 | é o mais velho do lugar porque os de verdade saíram todos numa noite, e pediram que não contasse | uma lista de nomes na viga | noticia; nasce saber_morte',
    FIXAS_FORA={
        'isaura_serenal': dict(q='cargo', m='multidao', d='vida', f='seco', n='pao'),
        'bartolo_cinzel': dict(q='nome_casa', m='sangue_meu', d='ofensa', f='maos', n='mal_feito'),
        'severo_luzarte': dict(q='saber_morte', m='sonho', f='pergunta', n='palavra'),
        'aldonca_penaforte': dict(q='nome_casa', m='cobranca', f='conta', n='joelho'),
        'gualter_mealheiro': dict(q='dever_nada', m='vazia', d='berco', f='cerimonia', n='de_pobre'),
        'ilduara_trigal': dict(q='livro', m='fome', d='semente', f='corrige', n='pao'),
        'hurdum': dict(q='ensinar', m='inutil', d='nome', f='seco', n='nome_dele'),
        'kreldia': dict(q='muralha', m='esquecer', d='semente', f='colheita', n='para_tras'),
        'ulgrek': dict(q='quieto', m='mortos', d='silencio', f='pela_metade', n='crianca'),
        'hargia': dict(q='muralha', m='vazia', d='vida', f='alto', n='para_tras'),
        'tiberio': dict(q='obra', m='grandes', d='nome', f='ri_no_fim', n='matar'),
        'sabina': dict(q='dever_nada', m='cobranca', d='vida', f='cerimonia', n='hospede'),
        'nessico': dict(q='de_pe', m='inutil', d='oficio', f='ri_no_fim', n='de_pobre'),
    },
    RIVAL='herarina',
    MANDANTE=('fio', 'casa_mae'),
    DESTINO={'vale_do_corvo': 'r_quitania', 'castro_real': 'r_quitania', 'varzea_da_nevoa': 'r_orvalia', 'ribeira_da_nevoa': 'r_orvalia', 'castro_do_sal': 'r_mares', 'pedra_velha': 'r_mares', 'anão': 'r_grundar'},
    PLANTA={'r_orvalia': 'altar', 'r_quitania': 'carga', 'r_mares': 'beco'},
    CHAMADO={'acima': 60, 'cada': 91, 'onde': 'charneca_dos_sinos', 'conta': 'despertar'},
)
TRAMAS = {}
OFICINA = {
    'oficina/fora': ['herarina', 'vesanado', 'simao', 'tome', 'taskar'],
    'oficina/quer': dict(imitador='eulalia', cara='devoto', vestigios=('golpe', 'cuidado'), primeira='varzea_da_nevoa', segundo='valora', segundo_cara='fome', segundo_vestigios=('pressa', 'peso'), quebrador='davi', salvou=['i1267', 'i1158'], inocente='i1218', do_mestre='i0892'),
    'oficina/casa_fora': ['vesanado', 'herarina', 'taskar', 'gilanado'],
    'oficina/casa_quer': dict(sonho={'hugo': 'ficar', 'adelaide': 'passar', 'gilo': 'nao_quer', 'joaquim': 'nome_limpo', 'danano': 'obra', 'quiteria': 'arado'}, comprador=['zozzo', 'cofre:r_quitania'], dorme={'coval_do_vento': 'resgate', 'penha_das_rosas': 'deposito', 'ponte_da_cruz': 'pedagio'}, ditado={'eu': 'refaz', 'eu_2': 'mata'}),
    'chances': dict(nao_mata=(1 / 3, 1 / 3, 1 / 3), ferros=(.4, .3, .3), terceiro_golpe=.5, cadafalso=.5, do_menino=2 / 3, fumaca=1 / 3),
}
# o que se ouve quando ele pergunta à porta (a ordem segue OFICINA['chances'], onde houver) e o erro de `olha` de um falsário só
OFICINA_RESPOSTAS = {
    'nao_mata': ('"Vendo os vivos."', '"Há um filho meu do outro lado, e não o quero morto."', '"Quero que contem o que viram."'),
    'ferros': ('O preso é o que dizem dele.', 'O preso deve prata, e só.', 'O preso viu uma coisa que não devia.'),
    'cadafalso': ('O condenado não nega.', 'O condenado diz que não foi ele, e diz quem viu.'),
    'do_menino': ('[Ele|Ela] conta a metade: tem medo de alguém.', '[Ele|Ela] conta a metade: é para ninguém rir [dele|dela].'),
    'do_marido': ('a solda era fria.', 'um golpe por trás, de arma melhor.', 'ferrugem de meses: ele não cuidava.'),
    'olha_erro': {'eulalia': 'Você vira a peça na mão, devagar: podia ser sua.'},
}

# ---------- REINOS: a mesa dos cinco (área 12, parte da mesa)
REINOS['CAMADA_EF'] = {'caravana': (('mot', 'teto'),), 'casamento': (('mot', 'leito'), ('morre',)), 'emprestimo': (('livra',),), 'entrega': (('alivia',),), 'fecho': (('dura', 7), ('raiva',)), 'espia': (('avisa',),),
                       'aliciar': (('morre',), ('deve',)), 'refugiados': (('leal',),), 'marcos': (('apaga', 'marco'), ('morre',)), 'ultimato': (('falso',),), 'tregua': (('paz', 90),), 'perdao': (('h', -3), ('morre',))}

# ---------- REINOS: as leis e os costumes (área 12, parte das leis)
REINOS['LETRA'] = dict(conta=3, fio=1 / 3, camada=2)      # as letras honradas até a mesa falar; o inimigo do fio como portador (só entre os que o odeiam), depois da segunda camada
REINOS['JEITOS'] = ('forja_alta/jeitos', 3)               # com tantos, a porteira ouve como pedido médio; nada na tela diz por quê


# ---- 03, chefes
FOI_GENTE = ('sineiro', 'mestre-ontem')
CALENDARIO = [
 (6,   'espécie', 'rói-ferro',            'grutas_do_vento',          'o mineiro que desce do posto, em Ribeira da Névoa: faltam pregos'),
 (18,  'espécie', 'gralha-sineira',       'charneca_dos_sinos',       'um pastor em Pedra Velha: três notas, sem igreja'),
 (30,  'espécie', 'mutuca',               'brejo_do_ferro',           'é verão: o gado de Ribeira da Névoa virado para o mesmo lado (fora do verão, espera)'),
 (42,  'núcleo',  'rival',                None,                       'a seção 7, número 2: quem dormiu na mesma pousada que ele acordou fraco'),
 (54,  'chefe',   'come-ferro',           'matagal_de_vale_do_corvo', 'os lavradores da capital: faltam relhas. Quem já viu o rói-ferro pensa que é outro'),
 (66,  'espécie', 'chama-nome',           'charneca_dos_sinos',       'uma viúva em Várzea Brava: o marido a chamou, e está enterrado'),
 (78,  'chefe',   'mao-leve',             'ruinas_da_garca',          'Várzea da Névoa: sumiu a melhor peça da banca, e ficou a pior'),
 (90,  'espécie', 'raposa-de-duas-tocas', 'matagal_de_vale_do_corvo', 'uma feirante na capital: o rastro acaba no limpo'),
 (102, 'chefe',   'coroa-rasa',           'bosque_do_urso',           'Ponte da Cruz: a matilha deixou o menino fugir, e veio atrás'),
 (114, 'espécie', 'trança-de-ratos',      'brejo_do_ferro',           'o moleiro de Ribeira da Névoa: os ratos levam e não comem'),
 (126, 'chefe',   'sineiro',              'charneca_dos_sinos',       'Souto Negro: o sino tocou duas, e a terceira foi um uivo'),
 (138, 'espécie', 'cava-fundo',           'penhascos_das_aguas',      'um carreteiro na Ribeira do Lobo: a roda afundou no seco'),
 (150, 'chefe',   'segura-teto',          'mina_da_nevoa',            'Pinhal do Ferro: alguém bate lá dentro, três e dois'),
 (162, 'espécie', 'apaga-lume',           'grutas_do_vento',          'um garimpeiro em Castro Branco: a tocha se inclinou'),
 (174, 'espécie', 'cervo-do-musgo',       'bosque_do_urso',           'ninguém conta: broto novo em pegada velha, visto por quem colhe'),
 (186, 'chefe',   'trovao-manco',         'baldios_de_pinhal_do_ferro', 'Pinhal do Ferro: o raio caiu no mesmo morro pela terceira vez'),
 (198, 'chefe',   'bolor',                'souto_das_aguas',          'Várzea da Névoa: o doente sarou, e a porta amanheceu mofada'),
 (210, 'espécie', 'poça-espelho',         'ruinas_da_garca',          'sala do nível 1 ou 2 SEM peça escondida; é guardiã, não fauna'),
 (222, 'chefe',   'rescaldo',             'penhascos_das_aguas',      'a primeira neve (o Dia 638 em diante): ferreiros com medo de apagar a forja'),
 (234, 'chefe',   'mae-do-brejo',         'brejo_do_ferro',           'pescadores de Ribeira da Névoa: de manhã ela não morde'),
 (246, 'chefe',   'mestre-ontem',         'ruinas_da_garca',          'um saqueador: ontem de noite foi igual a anteontem'),
 (258, 'espécie', 'boi-de-cerro',         'penhascos_das_aguas',      'a sentinela da Ribeira do Lobo: pedra lascada à altura do peito'),
 (270, 'chefe',   'fiel',                 'ruinas_do_urso',           'um bandido que saiu vivo e sem arma, com vergonha'),
 (282, 'espécie', 'garça-velha',          'brejo_do_ferro',           'um pescador: a gota subiu'),
 (294, 'chefe',   'viuva',                'penhascos_das_aguas',      'mineiros da Ribeira do Lobo: grita ao pôr do sol, e espera'),
 (306, 'chefe',   'fiandeira',            'grutas_do_vento',          'mineiros velhos de Castro Branco: pararam de ouvir tecer, e ninguém dormiu'),
 (318, 'chefe',   'credor',               'ermida_verde',             'a 12 o solta, 28 dias depois do quarto sinal dela: um homem que empresta sem juro'),
 (None,'espécie', 'serpe-do-lodo',        'brejo_do_ferro',           'por causa: a seção 5'),
 (None,'espécie', 'andeja',               None,                       'por causa: a seção 6'),
]
CHEFE = {
 'come-ferro':   dict(nome='o Come-Ferro', corpo='rói-ferro', cat=2, nivel=35, ess='fome', onde='matagal_de_vale_do_corvo', habito='vem de noite ao cheiro de forja acesa; come relha, prego e dobradiça, e dorme de dia onde o ferro o deixou pesado', medo='pedra-ímã: o ferro dentro dele puxa, e dói', motivo='o ferro o acalma: algo na barriga dele queima', luta='o `rói` da espécie, e cada mordida em metal engrossa a casca: +10% de proteção, até +30%', resposta='madeira, osso, pedra e feitiço; ou um ímã atirado (1 ação e 1 de metal:1): ele perde 1 ação, fica preso 1 turno e a casca volta ao que era'),
 'mao-leve':   dict(nome='a Mão-Leve', corpo='harpia', cat=2, nivel=45, ess='sorte', onde='ruinas_da_garca', lacaios=[('harpia',2)], habito='leva só a melhor peça à vista, ao meio-dia, e larga a pior; nunca volta duas vezes à mesma casa na mesma lua', medo='espelho: ataca a outra que vê nele', motivo='forra o ninho com o que brilha porque os ovos não esquentam', luta='crítico dela, ou golpe em quem está caído, arranca a peça de mão de maior categoria e ela foge com ela; a peça fica no ninho', resposta='correia no pulso (1 de couro, antes da luta), ou não ter nada acima de Comum à vista'),
 'coroa-rasa':   dict(nome='o Coroa-Rasa', corpo='lobo', cat=2, nivel=55, ess='elo', onde='bosque_do_urso', lacaios=[('lobo',4)], habito='deixa fugir o mais fraco e o segue até a casa; três uivos na véspera dizem em que clareira ele estará', medo='fogo no pelo dos seus', motivo='um aro de ferro lhe cresceu na testa, e a dor manda por ele', luta='com um lobo colado nele, a proteção dele vale um quinto a mais; sem lobo nenhum de pé, ele age mais duas vezes por turno', resposta='derrubar os lobos primeiro, ou haver um lobo queimando: a roda se abre'),
 'sineiro':      dict(nome='o Sineiro', corpo='lobisomem', cat=2, nivel=55, ess='som', onde='charneca_dos_sinos', habito='anda na lua cheia, entre o segundo e o terceiro toque de qualquer sino; de dia é gente, e tem as mãos em carne viva', medo='sino afinado', motivo='procura um sino que toque certo, para dormir', luta='conta até três: nas duas primeiras rodadas ronda (+4 de Defesa, não bate); na terceira cai em cima com os dados três vezes; recomeça', resposta='golpe de impacto que o acerta recomeça a conta'),
 'segura-teto':  dict(nome='o Segura-Teto', corpo='golem-de-barro', cat=3, nivel=70, ess='terra', onde='mina_da_nevoa', habito='não sai de baixo da viga mestra; à noite escora a galeria com as mãos; não persegue ninguém', medo='água correndo', motivo='mandaram-no segurar até o mestre voltar', luta='preso à casa dele: não anda nem é empurrado; se cair ali, o teto cai no fim da rodada: um quarto do PV máximo em quem estiver a até 4 casas', resposta='duas escoras (madeira:1, 2 cada; 1 ação cada) antes de ele cair; encharcado, ele amolece: a proteção vale metade'),
 'trovao-manco': dict(nome='o Trovão Manco', corpo='grifo', cat=3, nivel=80, ess='raio', onde='baldios_de_pinhal_do_ferro', habito='voa para dentro do temporal e desce no ferro mais alto; em dia limpo não sai do chão', medo='o brilho de ponta de lança', motivo='tem um ferro enterrado na asa, e o raio o acha primeiro', luta='com chuva ou vento, a cada duas rodadas um raio cai em quem veste mais metal (placa, malha, arma): um quinto do PV máximo, e não se apara', resposta='fincar uma arma de metal numa casa (1 ação): o raio cai nela; ou lutar de couro e madeira'),
 'bolor':        dict(nome='o Bolor', corpo='trasgo', cat=3, nivel=75, ess='podridão', onde='souto_das_aguas', habito='ronda casa com doente, espera à porta e entra quando o doente fica só; não toca em gente sã', medo='cal e sal', motivo='come a febre, não a pessoa; nem sempre sabe parar', luta='no fim da rodada, quem está colado nele testa a resistência ou fica envenenado; ele regenera', resposta='fogo seca o esporo por duas rodadas e corta a regeneração; vento o leva para o outro lado'),
 'mae-do-brejo':  dict(nome='a Mãe-do-Brejo', corpo='hidra', cat=4, nivel=150, ess='vida', onde='brejo_do_ferro', habito='bebe a água ruim da nascente ao nascer do sol e fica mansa e tonta até o meio-dia', medo='fogo perto do ninho', motivo='guarda um ovo que não choca', luta='cada ferida grave lhe dá mais um ataque por rodada, até três', resposta='enquanto ela queima, não nasce boca nova nem ela regenera'),
 'mestre-ontem': dict(nome='Mestre Ontem', corpo='necromante', cat=3, nivel=85, ess='tempo', onde='ruinas_da_garca', habito='toda meia-noite os mortos da ruína repetem a mesma noite, passo por passo; quem decora a noite atravessa a ruína sem luta', medo='o que muda de lugar na noite dele', motivo='repete a noite até ela acabar de outro jeito', luta='a cada três rodadas, o PV dele e dos mortos volta ao de duas rodadas antes (quem caiu, caiu)', resposta='quebrar a ampulheta (na casa dele: um golpe certo de impacto, ou dois de outro); ou um crítico na rodada da volta: a volta não vem'),
 'viuva':        dict(nome='a Viúva dos Penhascos', corpo='serpe', cat=3, nivel=105, ess='vento', onde='penhascos_das_aguas', habito='grita ao pôr do sol e espera a resposta; ataca quem leva couro, osso ou núcleo de serpe', medo='o grito da própria raça', motivo='procura o par que não voltou', luta='bate e volta: depois do golpe afasta-se 3 casas sem golpe livre', resposta='presa ou enraizada, não volta; em lugar estreito, também não'),
 'fiel':         dict(nome='o Fiel', corpo='cavaleiro-da-cova', cat=3, nivel=95, ess='peso', onde='ruinas_do_urso', habito='guarda uma porta; luta com um de cada vez, saúda antes, e não toca em quem não tem arma', medo='que lhe digam que a guarda acabou', motivo='jurou guardar a porta até ser rendido no posto', luta='toda arma que bate nele ou ele apara gasta o triplo; quem fica sem arma perde a luta e sai vivo pela porta por onde veio', resposta='peça com Não Quebra, punho ou feitiço; ou o bastão de rendição (2.7)'),
 'rescaldo':     dict(nome='o Rescaldo', corpo='dragão', cat=5, nivel=220, ess='fogo', onde='penhascos_das_aguas', habito='na primeira neve desce de noite e se enrosca em volta de uma forja acesa; não fere quem segue trabalhando', medo='água jogada no fogo', motivo='o fogo dele está acabando', luta='sopra só duas vezes na luta; depois de cada sopro a proteção cai um quarto', resposta='água e gelo o ferem em vez e meia (o limite); e não atacar: ele não começa'),
 'credor':       dict(nome='o Credor de Sangue', corpo='vampiro', cat=3, nivel=100, ess='sangue', onde='ermida_verde', lacaios=[('carniçal',3)], habito='empresta prata sem juro escrito, de porta em porta, sempre convidado; cobra no aniversário do empréstimo', medo='dívida quitada: não pode tocar em quem não lhe deve', motivo='ele também deve a alguém', luta='bebe: a cada três rodadas cura metade do que tirou; quem lhe deve não pode bater primeiro', resposta='sal na arma ou no chão; a conta paga na mesa (moeda por moeda) antes de sacar'),
 'fiandeira':    dict(nome='a Fiandeira Cega', corpo='aranha', cat=3, nivel=110, ess='silêncio', onde='grutas_do_vento', lacaios=[('aranha',3)], habito='tece sem parar no mesmo ponto da gruta; não vê: escuta, e vai no que faz mais barulho', medo='metal que canta: um som longo a deixa sem saber onde está', motivo='a teia tapa uma fenda que zumbe; ela não aguenta o zumbido', luta='a cada turno vai em quem fez mais barulho na rodada (golpe de impacto 3, feitiço 2, ordem falada ou placa que andou 1) e acerta-o com +8; quem não fez barulho não existe para ela', resposta='um seu longe dela batendo no escudo (1 ação) vale 4 de barulho, e enquanto o metal canta ela acerta muito pior (−12) e se defende pior (−6); a rodada toda calada, ela para e escuta: perde o turno'),
}
COISA = {'come-ferro':('uma fateixa de ímã',{'metal:1':3},2,'Vigor'), 'mao-leve':('um ninho de cobre com brasa',{'metal:1':2,'carvão':3},2,'Agilidade'), 'coroa-rasa':('uma torquês comprida',{'metal:1':4},2,'Força'),
 'sineiro':('um badalo novo, afinado',{'metal:2':2},4,'Percepção'), 'segura-teto':('uma escora de ferro com colar',{'metal:1':12,'madeira:1':4},6,'Inteligência'), 'trovao-manco':('uma tenaz de cabo de madeira',{'metal:2':1,'madeira:1':2},2,'Agilidade'),
 'bolor':('um turíbulo de cal',{'metal:1':2,'sal':6},2,'Sabedoria'), 'mae-do-brejo':('uma grade de poço, para a nascente',{'metal:2':3,'metal:1':6},8,'Vigor'), 'mestre-ontem':('uma chave igual à da noite dele',{'metal:2':1},4,'Empatia'),
 'viuva':('uma trompa que grita como serpe',{'metal:1':2,'osso:2':2},4,'Percepção'), 'fiel':('um bastão de rendição, com o selo da casa',{'metal:2':1,'madeira:2':1},4,'Carisma'), 'rescaldo':('um berço de ferro para a brasa',{'metal:2':6,'carvão':40},12,'Força'),
 'credor':('o cofre com a conta inteira',{'metal:2':2},4,'Inteligência'), 'fiandeira':('uma chapa curva, do tamanho da fenda',{'metal:2':3,'metal:1':8},6,'Percepção')}
FIM = {
 'come-ferro': dict(enganar='segue um rastro de ferro (6 de metal:0) até outro ermo: some 60 dias; no caminho deixa a presa de arado', de_novo='segue outra vez o rastro de ferro até outro ermo: some 60 dias. Desta vez não larga nada', curar='a fateixa tira o que queima: volta ao tamanho dos outros; solta metade do que comeu (`fera_bucho`) e a moela', aliar=('3 de metal:0 por semana','acha metal enterrado: +1 na coleta de metal de quem anda com ele, no Matagal'), matar=[('teto','matagal_de_vale_do_corvo','rói-ferro',+2)], sucessor='sem ele, o ferro volta a dormir no mato, e vem gente catar: bando na estrada (+2)', vivo='a druida do mato', morto='todo ferreiro de Vale do Corvo'),
 'mao-leve': dict(enganar='o espelho a põe a lutar consigo: o ninho fica só um bloco (as peças roubadas estão lá)', curar='com brasa no ninho os ovos chocam: devolve o que é seu e deixa o olho de um ovo gorado', aliar=('uma peça Incomum por estação','traz de volta uma peça roubada de alguém, uma por estação'), matar=[('vagantes','ruinas_da_garca','harpia',-2),('ratos','varzea_da_nevoa','comida',.9)], sucessor='as filhotes sobreviventes roubam pão, não brilho', vivo='quem teve peça roubada por ela: virou prova de boa obra', morto='mercadores de Várzea da Névoa'),
 'coroa-rasa': dict(enganar='fogo e carcaça levam a matilha ao Souto das Águas: os goblins perdem 2 por semana, 6 semanas; ele perde um colmilho', de_novo='fogo e carcaça levam a matilha outra vez ao Souto das Águas: os goblins perdem 2 por semana, 6 semanas. Desta vez ele não perde nada', curar='corta-se o aro: a estrada Ponte da Cruz–Ermida Verde desce 1 de perigo; dá o colmilho', aliar=('6 de comida por mês','avisa: nada surpreende você no Bosque; uma vez por estação, dois lobos lutam ao seu lado'), matar=[('teto','bosque_do_urso','javali',+30),('produz','ponte_da_cruz','comida',.8)], sucessor='três alfas novos, e nenhum manda: os lobos descem à estrada (perigo +1)', vivo='o druida do Bosque', morto='Ponte da Cruz'),
 'sineiro': dict(enganar='um sino tocado longe o leva para lá: uma lua sem ele na Charneca, e uma lua dele noutro lugar', curar='pendura-se o badalo e toca-se na lua cheia, com ele preso ou sentado: acorda gente, com nome; dá o próprio badalo velho (som, de metal)', aliar=('ninguém conta quem ele era','ouve o que vem: avisa Souto Negro e você de bando e guerra, três dias antes'), matar=[('morre','a pessoa que ele era')], sucessor='a Charneca volta a uivar', vivo='a família dele, que se cala', morto='Souto Negro'),
 'segura-teto': dict(enganar='água corrente o faz recuar um bloco: passa-se por baixo da viga e volta-se correndo', curar='a escora toma o lugar dele e alguém lhe diz que o turno acabou: senta e vira barro bom; dá a viga do peito', aliar=('a escora, e um dia de conversa por mês','a Mina fica de pé: coleta de metal na Mina para Pinhal do Ferro (produz metal:0 ×1,3)'), matar=[('fecha','mina_da_nevoa','nível 2',1),('morre','mineiro')], sucessor='água sobe pelo buraco: quem morava embaixo sai', vivo='os velhos de Pinhal do Ferro', morto='a guilda que quer o fundo'),
 'trovao-manco': dict(enganar='ferro alto noutro morro: o temporal segue para lá', curar='tira-se o ferro da asa em dia limpo: 1 em 4 de o céu fechar no meio; dá uma pluma', aliar=('um poste de ferro alto, conservado','leva um recado por cima de estrada fechada, uma vez por mês; em temporal, luta do seu lado'), matar=[('raio','pinhal_do_ferro','incêndio por temporal, 1 em 5',1)], sucessor='o raio volta a cair nas casas', vivo='Pinhal do Ferro: desde que ele veio, nenhum telhado queimou', morto='caçadores de troféu'),
 'bolor': dict(enganar='risca-se a porta com cal: ele passa à casa seguinte', curar='o turíbulo o adormece antes de ele passar da febre à carne; dá a casca', aliar=('ninguém o olha comer','come a febre de um povoado por estação: a frente da peste perde um passo'), matar=[('frente','peste','varzea_da_nevoa',1)], sucessor='a febre fica sem quem a coma', vivo='a benzedeira de Várzea da Névoa, em segredo', morto='quem perdeu alguém com ele à porta'),
 'mae-do-brejo': dict(enganar='na hora mansa, um cesto igual no lugar do ovo: some-se com ele (matéria viva; pesa 2 e tem dono)', curar='a grade tapa a nascente ruim: ela para de beber veneno e o ovo choca; dá uma escama', aliar=('ninguém pesca no fundo','a erva do Brejo volta em dobro; ela deixa passar quem leva o cheiro do lodo'), matar=[('coleta','brejo_do_ferro','erva',.5),('adoece','ribeira_da_nevoa','gente',1)], sucessor='o que nasce do ovo sem mãe', vivo='pescadores de Ribeira da Névoa', morto='o alquimista que quer a bolsa'),
 'mestre-ontem': dict(enganar='decorada a noite, troca-se uma coisa de lugar: 1 bloco com os mortos parados', curar='a chave abre na noite a porta que nunca abriu: a noite acaba, e ele com ela; dá o olho, e a ruína fica vazia de mortos', aliar=('uma noite por mês com ele, sem mudar nada','responde o que aconteceu numa noite do passado, uma por estação'), matar=[('teto','bosque_do_urso','esqueleto',+6)], sucessor='os mortos seguem a noite sem maestro, e ela já não cabe na ruína', vivo='escriba e guildas: é a única testemunha', morto='o santuário'),
 'viuva': dict(enganar='a trompa a leva a esperar noutra encosta, 30 dias', curar='a trompa responde ao grito, três tardes seguidas; e o que ela procura volta às pedras; dá a asa que mudou', aliar=('não usar pele, osso nem núcleo de serpe','sopra o caminho: nenhuma neblina nem voador o pega nos Penhascos'), matar=[('teto','penhascos_das_aguas','grifo',+3),('perigo','estrada_pedra_verde_ribeira_do_lobo',1)], sucessor='orcs voltam ao acampamento da serra', vivo='mineiros: ela afasta os orcs', morto='rivais, pelo núcleo'),
 'fiel': dict(enganar='chega-se desarmado e em hora de ronda: ele vira as costas por honra', curar='alguém da casa certa lhe dá o bastão e o rende: ele pousa a arma e tira o elmo; dá o visor', aliar=('a palavra dada, sempre cumprida','guarda UMA porta sua: a oficina, a cripta, um portão; quem entra armado luta com ele'), matar=[('abre','ruinas_do_urso','a porta',1)], sucessor='o que ele guardava sai', vivo='a casa a quem jurou', morto='a Liga do Sino Rachado'),
 'rescaldo': dict(enganar='uma forja falsa acesa longe: passa o inverno lá e queima o mato em volta', curar='o berço com brasa de três forjas de donos diferentes: o fogo pega de novo; dá uma escama', aliar=('uma forja que não se apaga, dele também','a sua bancada tem o fogo dele no inverno: a saga da Mítica o aceita; e ninguém ataca a oficina'), matar=[('inverno','ribeira_do_lobo','lenha',2.0),('produz','pinhal_do_ferro','comida',.7)], sucessor='a serra esfria, e outro acorda mais cedo', vivo='os anões, sem dizer por quê', morto='reis'),
 'credor': dict(enganar='paga-se com prata marcada: ele cobra de si mesmo e some até o aniversário', curar='quita-se a dívida DELE (a conta está com quem lhe cobra): envelhece os anos de uma vez e agradece; dá o olho', aliar=('um favor por ano, sem saber qual','empresta sem juro, e conta quem deve a quem em qualquer terra'), matar=[('dívida','ermida_verde','todos os empréstimos mudam de dono',1)], sucessor='chega cobrador vivo, com papel e soldado', vivo='quem ele livrou da fome', morto='os herdeiros dos devedores'),
 'fiandeira': dict(enganar='um ferro batendo noutra galeria a leva um bloco: passa-se, ou corta-se um rolo de seda', de_novo='o ferro noutra galeria a leva um bloco, e passa-se: rolo de seda a cortar não há mais', curar='a chapa tapa a fenda no lugar da teia: o zumbido acaba e ela dorme; dá a seda', aliar=('ninguém cava a menos de um dia dela','um rolo de seda por estação: corda, laço ou rede que prende'), matar=[('mare','castro_branco','feitiço falha 1 em 6, 60 dias',1)], sucessor='as filhas descem à estrada de Castro Branco (aranha +6)', vivo='os mineiros velhos, que a ouvem tecer e dormem melhor', morto='mercadores de seda'),
}
FERAS.update(CALENDARIO=CALENDARIO, CHEFE=CHEFE, COISA=COISA, FIM=FIM, FOI_GENTE=FOI_GENTE)

# ---- 03, chefes: o boato limpo de cada linha do CALENDARIO (é o que chega aos ouvidos), e os números dos fins
BOATO = {
 'rói-ferro': 'um mineiro que desceu do posto diz que lá faltam pregos, e ninguém os vendeu', 'gralha-sineira': 'um pastor jura que ouviu três notas de sino onde não há igreja',
 'mutuca': 'o gado amanheceu todo virado para o mesmo lado, e não come', 'come-ferro': 'nos campos faltam relhas: a terra está arada pela metade, e o ferro sumiu de noite',
 'chama-nome': 'uma viúva diz que o marido a chamou da charneca; ele está enterrado', 'mao-leve': 'sumiu a melhor peça de uma banca, e a pior ficou no lugar',
 'raposa-de-duas-tocas': 'uma feirante seguiu o rastro de quem a roubou, e ele acaba no limpo', 'coroa-rasa': 'uma matilha deixou um menino fugir, e veio atrás dele até a porta',
 'trança-de-ratos': 'um moleiro diz que os ratos levam o grão e não o comem', 'sineiro': 'o sino da vila tocou duas; a terceira foi um uivo', 'cava-fundo': 'a roda de um carreteiro afundou no seco',
 'segura-teto': 'na mina fechada alguém bate lá dentro: três, e depois duas', 'apaga-lume': 'um garimpeiro diz que a tocha se inclinou, sem vento, e apagou',
 'cervo-do-musgo': 'quem colhe no bosque viu broto novo dentro de pegada velha', 'trovao-manco': 'o raio caiu no mesmo morro pela terceira vez', 'bolor': 'o doente sarou, e a porta dele amanheceu mofada',
 'poça-espelho': 'um saqueador diz que numa sala rasa das ruínas a água não treme quando se pisa', 'rescaldo': 'caiu a primeira neve, e há ferreiro com medo de apagar a forja',
 'mae-do-brejo': 'os pescadores dizem que de manhã ela não morde; de quem falam, não dizem', 'mestre-ontem': 'um saqueador voltou dizendo que ontem de noite foi igual a anteontem',
 'boi-de-cerro': 'a sentinela achou pedra lascada à altura do peito', 'fiel': 'um bandido voltou vivo e sem arma, com vergonha, e não conta de onde', 'garça-velha': 'um pescador viu a gota subir da água',
 'viuva': 'os mineiros ouvem um grito ao pôr do sol, e depois um silêncio de quem espera', 'fiandeira': 'os mineiros velhos pararam de ouvir tecer, e naquela noite ninguém dormiu',
 'credor': 'um homem bem-vestido anda emprestando prata sem juro, de porta em porta'}
CHEFE_SOLTO = ('sineiro', 'viuva', 'rescaldo', 'mestre-ontem')      # o corpo que já anda no mundo É este: a contagem do lugar desce quando ele morre
ONDE_TIPO = {'credor': 'posto'}      # o tipo do lugar dele no mundo do jogador, quando não é ermo nem masmorra (a prova dá esse tipo à cópia)
CREDOR_ESPERA = 28      # dias depois do quarto sinal da área 12 (a chave do oculto que a 12 grava: CREDOR_CHAVE = dia)
CREDOR_CHAVE = 'reinos/quarto_sinal'
DESPERTA_CHEFE = {'morto': (1, 2), 'enganado': (0, 0), 'aliado': (-1, -1), 'curado': (-2, -2)}      # (categoria até 3, de 4 para cima)
# eng: (dias, parte que fica, o que se gasta, verbos) · dada: a parte do curado · cura: verbos · trato: (bem, n) por mês, ou None (a palavra: só o Mestre a dá por quebrada) · favor: verbos que valem enquanto dura
FIM_NUM = {
 'come-ferro': dict(eng=(60, 'presa', {'metal:0': 6}, []), dada='fole', cura=[], trato=('metal:0', 12), favor=[]),
 'mao-leve': dict(eng=(1, None, {}, []), dada='olho', cura=[], trato=('peça', 1), favor=[]),
 'coroa-rasa': dict(eng=(42, 'presa', {'comida': 6}, [('bichos', 'souto_das_aguas', 'goblin', -12)]), dada='presa', cura=[('perigo', 'estrada_ponte_da_cruz_ermida_verde', -1)], trato=('comida', 6), favor=[]),
 'sineiro': dict(eng=(28, None, {}, []), dada='badalo', cura=[], trato=None, favor=[]),
 'segura-teto': dict(eng=(1, None, {}, []), dada='osso', cura=[], trato=None, favor=[('produz', 'pinhal_do_ferro', 'metal:0', 1.3)]),
 'trovao-manco': dict(eng=(60, None, {'metal:0': 4}, []), dada='couro', cura=[], trato=None, favor=[]),
 'bolor': dict(eng=(14, None, {'sal': 2}, []), dada='couro', cura=[], trato=None, favor=[('frente', 'peste', 'varzea_da_nevoa', -1)]),
 'mae-do-brejo': dict(eng=(14, None, {}, []), dada='couro', cura=[], trato=None, favor=[('coleta', 'brejo_do_ferro', 'erva', 2.0)]),
 'mestre-ontem': dict(eng=(1, None, {}, []), dada='olho', cura=[('vagantes', 'ruinas_da_garca', 'esqueleto', -99)], trato=None, favor=[]),
 'viuva': dict(eng=(30, None, {}, []), dada='couro', cura=[], trato=None, favor=[]),
 'fiel': dict(eng=(1, None, {}, []), dada='olho', cura=[], trato=None, favor=[]),
 'rescaldo': dict(eng=(91, None, {'carvão': 20}, [('coleta', 'penhascos_das_aguas', 'madeira', .5)]), dada='couro', cura=[], trato=None, favor=[]),
 'credor': dict(eng=(364, None, {}, []), dada='olho', cura=[], trato=None, favor=[]),
 'fiandeira': dict(eng=(1, 'tendão', {}, []), dada='tendão', cura=[], trato=None, favor=[]),
}
SUCESSOR = {      # noventa dias depois da morte: o que muda de número (o texto é o da linha do FIM)
 'come-ferro': [('bando', 'matagal_de_vale_do_corvo', 2)], 'mao-leve': [], 'coroa-rasa': [('perigo', 'estrada_ponte_da_cruz_ermida_verde', 1)], 'sineiro': [], 'segura-teto': [], 'trovao-manco': [], 'bolor': [],
 'mae-do-brejo': [], 'mestre-ontem': [], 'viuva': [], 'fiel': [], 'rescaldo': [], 'credor': [], 'fiandeira': [('perigo', 'castro_branco', 1)],
}
CAUSA = {'serpe-do-lodo': 200, 'andeja': 300}; CAUSA_DESPERTAR = 20
CONDICAO = {'mutuca': {'estação': 'verão'}, 'rescaldo': {'estação': 'inverno'}}
RUMO = ['penhascos_das_aguas', 'estrada_pedra_verde_ribeira_do_lobo', 'pinhal_do_ferro', 'baldios_de_pinhal_do_ferro']
FERAS.update(CAUSA=CAUSA, CAUSA_DESPERTAR=CAUSA_DESPERTAR, CONDICAO=CONDICAO, RUMO=RUMO, BOATO=BOATO, CHEFE_SOLTO=CHEFE_SOLTO, ONDE_TIPO=ONDE_TIPO, CREDOR_ESPERA=CREDOR_ESPERA, CREDOR_CHAVE=CREDOR_CHAVE, DESPERTA_CHEFE=DESPERTA_CHEFE, FIM_NUM=FIM_NUM, SUCESSOR=SUCESSOR)

# ---- 03, núcleos: os três da entrada, o que cada feito soma no contador, e as seis frases ----
FERAS.update(
 ENTRADA_NUC=dict(sala=('ruinas_da_garca', 3, 3, 'espectro'), certo={'penhascos_das_aguas': 'serpe'}, conta='ribeira_do_lobo',
                  rival=dict(dia=42, nivel=60, fora='vale_do_corvo', nunca=('Nynena', 'Vesanado', 'Taskar'), esp='vampiro', sinal=(10, 20), indica='Simão')),
 DESPERTA=dict(ano=15, vale=dict(nasce={3: 1, 4: 2, 5: 5, 6: 15, 7: 15}, muda=6, toma=1, queima=1, desfaz=2, acordo=-1, devolve={3: -2, 4: -4, 5: -10, 6: -10, 7: -10})),
 SONHO_CADA=28,
 SONHOS={'dragão-da-serra': 'não é a prata. É o barulho dela, parecido com escama de mãe.', 'cavaleiro-da-cova': 'jurei a um rei debaixo da serra, e ele me vendeu o irmão.', 'golem-de-barro': 'a última ordem foi: não abra. Quem deu não voltou.',
         'múmia': 'a oferta era para quem foi tirado, não para quem tirou.', 'hidra': 'corta de novo. Da primeira vez, em 544, ninguém perguntou se doía.', 'harpia': None},
 SONHO_MESTRE={'harpia': 'repete uma frase do selo de Quitânia, com a voz dele, sem saber de quem é: o Mestre escolhe a frase no que o selo já disse em cena'},
)
FERAS['QUEM_DE'] = {'sineiro': ('souto_negro', 'pedra_velha', 'varzea_brava')}
# ---------- 13, A LEI DO AVISO E OS LUGARES (terras.py) ----------
TERRAS['ONDE'] = {
    'caldeiras': {'vizinhos': ['pinhal_do_ferro'], 'longe': 2, 'mapa': True},
    'lingua': {'vizinhos': ['porta_da_neve'], 'longe': 2, 'mapa': True, 'depois': 'r_grundar'},
    'colo': {'host': 'penhascos_das_aguas'},
    'mata': {'host': 'bosque_do_urso'},
    'vela': {'host': 'mina_da_nevoa_13'},
    'calada': {'vizinhos': ['varzea_da_nevoa'], 'longe': 1, 'mapa': True},
    'areia': {'vizinhos': ['foz_da_penha'], 'longe': 1, 'mapa': True, 'depois': 'r_mares'},
    'fundo': {'rota': 'foz_da_penha>barra_grande', 'depois': 'r_mares'},
    'mar': {'rota': '*', 'depois': 'r_mares'},
    'posto': {'host': 'bosque_do_urso', 'boca': ('ruinas_da_garca', 'c')},
    'cratera': {'evento': 'queda'},
    'campo': {'host': 'charneca_dos_sinos', 'guerra': 781},
    'passo': {'host': 'penhascos_das_aguas', 'outra': 'grutas_do_vento'},
    'lenta': {'host': 'grutas_do_vento'},
    'encruzilhada': {'estrada': '*'},
    'terceiro': {'vizinhos': ['candeia'], 'longe': 1, 'mapa': False, 'depois': 'r_grundar'},
    'boca': {'vizinhos': ['vau_do_eco'], 'longe': 1, 'mapa': False, 'depois': 'r_orvalia'},
    'casal': {'vizinhos': ['ermida_verde', 'ponte_da_cruz'], 'longe': 2, 'mapa': False},
}
TERRAS['RECANTO_DE'] = {
    ('penhascos_das_aguas', 'flor-da-geada'): 'colo',
    ('penhascos_das_aguas', 'ferro-da-outra-margem'): 'passo',
    ('grutas_do_vento', 'ferro-da-outra-margem'): 'passo',
    ('grutas_do_vento', 'ferro-de-amanhã'): 'lenta',
    ('bosque_do_urso', 'avô-da-mata'): 'mata',
    ('bosque_do_urso', 'cerne-verde'): 'mata',
    ('mina_da_nevoa_13', 'azougue-velho'): 'vela',
}
TERRAS['FILA'] = ['calada', 'caldeiras', 'posto', 'campo', 'vela', 'lenta', 'mata', 'passo', 'casal', 'colo']
TERRAS['RENDIDO'] = {
    'pares': ('posto', 'fiel'),
    'numero': -6,
}
TERRAS['COLO_DE'] = 600
TERRAS['CALDEIRAS'] = dict(neve=40, um=60, fogo=80, fogo5=5, obra=2, cat=3)
TERRAS['MATA'] = dict(forno=4, blocos=3)
TERRAS['TERCEIRO'] = dict(sobe=2)
TERRAS['LENTA'] = dict(fundo=2, dias=60, quem='terigar', desde=1138, idade=22, sobre='dormiu numa sala de pedra com uma ferida de lança, e acordou oitenta anos depois: a casa dele já é de outra linha')
TERRAS['CUSTODIO'] = dict(pid='custodio', nome='Custódio', idade=84, nivel=16, povo='humano', papel='guarda', sobre='guarda desde menino uma porta de pedra no Bosque do Urso, por ordem de um senhor que não voltou', povoado='ermida_verde', senha='o nome da filha dele', filha='ponte_da_cruz')
TERRAS['CASAL'] = dict(escritura=True, casa_certa='souto_negro')
TERRAS['CAMPO'] = dict(casas=('c_orirena', 'c_valedel'), venceu='c_orirena', volta=91, vivo='nuno')
TERRAS['PASSO'] = dict(fecha=3)
TERRAS['CALADA'] = dict(pid='amancia', nome='Amância', idade=61, nivel=9, povo='humano', papel='mago', sobre='mora sozinha onde a magia não pega, e diz que veio pelo ar do campo')
TERRAS['CORVO'] = dict(encruzilhada=60)
TERRAS['VERDADE'] = {
    'caldeiras': ('não é vulcão: é o calor da forja funda, que sobe pela serra', ('o calor vem em ritmo de martelo', 'o anão velho de Pinhal que não encosta o ouvido no chão', 'as pedras de cima são tijolo')),
    'lingua': ('o morto do primeiro verão é um carteiro de Grundar, com a metade de uma carta que não foi entregue: a outra metade está na Bancada', ()),
    'colo': ('o homem da casa rica não tem doente: quer a flor para que outra casa não a tenha. O caçador que sorri já derrubou a encosta uma vez', ('só a bolsa dele tem o fecho forrado',)),
    'mata': ('um forno anão foi aceso ali e nunca apagado de verdade; as raízes o cobriram. Quem o apaga (três blocos, água e terra: `faz mata apagar`) ganha crédito 4 e perde a melhor oficina do leste', ('o refém volta falando de um nome que não é de ninguém vivo',)),
    'vela': ('a mina não ficou sem ar em 1152: abafaram, com onze ainda dentro. Três famílias de Pinhal sabem', ('o azougue lembra: na primeira noite, dois toques, dois toques',)),
    'calada': ('é a Sétima torre-poço, a que rachou primeiro, fechada por Valelado em 721. Amância fugiu de Orvália com o desenho das raízes, e mente o motivo na primeira vez', ('os lírios nascem em linha reta: a linha aponta a Cripta dos Miraves',)),
    'areia': ('na maré grande a quarta faixa é uma rua: as lajes têm número de porta', ('o catador que guia conhece uma, a da avó',)),
    'fundo': ('é Marulho, o sétimo porto, afogado de propósito em 1141. O sino diz os seis portos, e depois os mestres dos seis barcos; Olavo é filho de lá', ('um dos nomes tem neto na Mesa de hoje', 'Quinado daria tudo para o tocar uma vez')),
    'mar': ('o navio de mesa posta do primeiro ano saiu de Marulho naquela noite, e nenhum dos seis portos o deixou encostar. A carta é o pedido', ()),
    'posto': ('a porta dá na galeria das estátuas das Ruínas da Garça. O senhor morreu na estrada na semana seguinte e tinha escrito que dispensassem o rapaz; o papel está em duas casas de Ermida Verde, de onde vem a sopa. A senha é o nome da filha dele, viúva em Ponte da Cruz', ('de noite ele ouve a galeria, e não conta',)),
    'cratera': ('o dono do pasto é quem perde tudo e quem ninguém consulta: com a palavra dele, a lei vale 7 dias a mais. Os magos a querem longe dos poços', ()),
    'campo': ('os mortos dos dois lados foram mortos na última noite pelos mesmos homens, pagos para que a guerra tivesse um vencedor. "Venceram os Orirena" é a verdade do livro, e não a deles', ('feridas nas costas nos dois lados', 'moeda da mesma cunhagem em duas bocas', 'um recibo no Fiado de Quitânia')),
    'passo': ('Drastum voltava pelo Passo, sem ninguém no sentido contrário, e saiu na boca errada: os passos no ritmo de quem anda são os dele. O corpo dele serve de contrapeso uma vez, e isso cala os passos', ()),
    'lenta': ('há alguém deitado no fundo desde 1138, com uma ferida de lança: um Terigar moço. No fundo, um bloco vale dois meses (`faz lenta fundo`: 2 blocos, quatro meses). Acordá-lo devolve um herdeiro que ninguém quer', ()),
    'encruzilhada': ('não escolhe quem precisa: escolhe onde a falta dele deixaria um buraco na história', ()),
    'terceiro': ('quem toca o sino é gente, do lado de baixo. A metade deixada na boca é comida para o irmão do rei do Bordão: quem a deixa ali ganha 2 golpes na ida seguinte', ()),
    'boca': ('as quatro coisas: o diapasão da torre; um caderno de menina, de Belogar, de 1140; a ata em que os magos escrevem que a torre bebe; uma corda que vem de baixo, com nós frescos. A voz deixada no 1 é usada uma vez, dentro dos dez dias', ()),
    'casal': ('são os que sobraram de Souto Negro. O velho tem a escritura: se a coroa vier, ela aparece, e o dízimo de sete anos muda de mão', ()),
}
TERRAS['POCO'] = (   # n, t e dica: o que ele vê com a coisa na mão. dono: ids (quem a perdeu) ou, sem essa pessoa no mundo, o papel, na terra `onde` (sem `onde`, a semente escolhe um povoado de Belogar). diz: o que o dono conta ao recebê-la. vale: a prata de quem a compra
    {'n': 'um diapasão de duas pontas', 't': 'ainda no tom', 'dica': 'no cabo há a marca de uma torre de Orvália, a de {onde}', 'dono': dict(ids=('isaura_serenal',), papel=('mago', 'encantador'), onde=('vau_do_eco',)), 'vale': 60,
     'diz': '"Este tom faltou no mundo na semana em que a torre de Vau do Eco rachou. Eu ouvi-o faltar. Não se perdeu no ar: desceu. Aquele poço bebe, e não é só de quem desce."'},
    {'n': 'um caderno de menina', 't': 'com data de 1140, e o nome de um povoado de Belogar', 'dica': 'o povoado escrito na capa é {onde}', 'dono': dict(papel=('ancião', 'taverneiro', 'curandeiro', 'sacerdote', 'capitão')), 'vale': 25,
     'diz': '"Era da irmã de minha avó. Perdeu-o no poço de casa, aqui, no ano em que deixou de falar. Aqui: não em Orvália, que ela nunca viu. A última página diz só que alguém lá em baixo falava com a voz dela."'},
    {'n': 'uma ata dobrada em oito', 't': 'com sete assinaturas', 'dica': 'as sete assinam como magos da torre de {onde}', 'dono': dict(papel=('mago', 'encantador'), onde=('vau_do_eco',)), 'vale': 90,
     'diz': '"Então chegou a sair daqui." Lê em voz baixa: "a torre não dá: bebe". Sete souberam, e assinaram para não dizer. "Agora somos oito. Não a mostre, que eu também não."'},
    {'n': 'a ponta de uma corda que vem de baixo', 't': 'com nós frescos: não sobe', 'dono': None, 'vale': 0,
     'diz': 'Ele puxa duas vezes. Alguém, do outro lado, puxa duas. Depois a corda estica, sempre para a mesma banda, como quem aponta.'})
TERRAS['SINO'] = ('o nome de seis portos', 'o nome de seis barcos sem lanterna', 'o nome dos seis mestres, e um deles tem neto na Mesa de hoje')
TERRAS['GELO'] = {'nome': 'um carteiro de Grundar', 'traz': 'a metade de uma carta com o selo da Bancada, que nunca foi entregue'}


# ---------- TERRAS: as oito masmorras com passado, a folha (área 13, a parte de terras_passado.py)
TERRAS['MARCAS'] = {'cripta_dos_miraves': [(1, 'forja', 'A tranca da porta de pedra foi batida por fora, em ferro mole, com pressa: três cravos onde se põem seis.', 'três cravos na tranca?'),
                        (2, 'letra', 'Doze nomes na parede da capela, na mesma letra. Nove têm cruz. Três não.', 'uma lista de nomes, alguns com cruz?'),
                        (4, 'osso', 'Nas oferendas há prato, colher e osso de rato roído com dente de gente. Ninguém oferece isso a morto.', 'uma cozinha, na câmara das oferendas?'),
                        (5, 'pedra', 'A laje do canto sua e está fria por baixo. Há vão, há água, e o degrau que se vê é alto demais.', 'a laje soa oca?')],
 'cripta_dos_vericor': [(1, 'letra', 'O nome na porta foi aberto de uma vez, por quem não era canteiro. Vericor não é nome de casa: é nome de um homem.', 'um nome mal aberto na porta?'),
                        (2, 'forja', 'Os cravos dos caixões são todos do mesmo ferro e da mesma semana.', 'cravos todos iguais?'),
                        (4, 'fé', 'O rito da parede é o de quem morre por mão de outro. Rasparam essa linha e ainda se lê com o dedo.', 'uma linha raspada no rito?'),
                        (7, 'osso', 'Sete jazigos, sete idades, uma criança. Todos com a mesma mancha nos dentes.', 'a mesma mancha em todos?'),
                        (9, 'pedra', 'No ossário o ar puxa para baixo e cheira a gruta. Alguém tirou os ossos da frente, faz tempo.', 'sai vento do ossário?')],
 'mina_da_nevoa': [(1, 'letra', 'O livro de ponto acaba numa quinta. Entraram onze. Nenhum nome tem o risco da saída.', 'um livro de ponto sem fim?'),
                   (3, 'forja', 'A última picareta da forja foi temperada para romper escora, e não rocha. No cabo, a senha de quem fica preso: dois riscos, dois riscos.', 'uma picareta estranha?'),
                   (5, 'caça', 'O que vive aqui não passa do poço velho. As pegadas chegam, param, e voltam de costas.', 'as pegadas param?'),
                   (6, 'pedra', 'O veio escondido tem do outro lado uma galeria redonda, roída, que não é de gente. Vai para o norte.', 'a parede é fina aqui?'),
                   (8, 'pedra', 'O teto da escada está preto de palha, e a fumaça desceu. Ninguém faz fogo de palha para descer: faz para fechar.', 'fuligem no teto da escada?')],
 'ruinas_da_garca': [(1, 'forja', 'O portão está inteiro. As dobradiças nunca foram forçadas: caíram de velhas.', 'o portão não foi arrombado?'),
                     (4, 'caça', 'No pátio, os que correram correram para o poço, não para o portão.', 'todos na mesma direção?'),
                     (7, 'letra', 'Uma carta de paz com o selo do sal, chegada na véspera. Ninguém a tinha aberto.', 'uma carta com o lacre inteiro?'),
                     (8, 'osso', 'No quartel morreram deitados, de bota no chão. Ninguém gritou.', 'a guarda estava dormindo?'),
                     (16, 'pedra', 'O poço do pátio de baixo tem degrau na parede e porta no fundo. A tranca é por dentro, e está aberta.', 'há degraus no poço?')],
 'ruinas_do_urso': [(1, 'letra', 'O brasão do pórtico foi picado depois, com calma, por quem recebeu por dia.', 'um brasão apagado?'),
                    (2, 'forja', 'As pontas de flecha no corredor são de arsenal, todas com a marca da mesma mão. Bando não tem arsenal.', 'flechas todas iguais?'),
                    (6, 'osso', 'Na cozinha havia comida para trinta e berço para nove. Não era quartel de ninguém.', 'muito berço para um quartel?'),
                    (7, 'letra', 'Na parede do quartel alguém contou os dias de paz: trinta e quatro anos. A conta para em 745.', 'uma conta riscada até parar?'),
                    (24, 'pedra', 'Atrás da tapeçaria há porta baixa. O chão está gasto por pé pequeno, num sentido só: saindo.', 'uma porta baixa?')],
 'toca_do_sal': [(3, 'caça', 'No salão do fogo há cinza de lenha escolhida, uma camada por ano, sempre fina. Goblin não guarda lenha boa.', 'camadas de cinza?'),
                 (4, 'pedra', 'O poço é obra de gente, com degrau de ferro até um buraco seco, para o lado de Várzea Brava.', 'degraus de ferro no poço?'),
                 (5, 'letra', 'Três traços e um círculo, riscados muitas vezes; debaixo do último, em letra de guarda: "se vier, leva de volta".', 'três traços e um círculo?'),
                 (12, 'osso', 'Os ossos do canto são de guarda velho, de fome, e foram postos em fila por quem veio depois.', 'ossos arrumados?')],
 'toca_do_touro': [(1, 'forja', 'A corrente do portão foi solta da roda por dentro, elo por elo, e guardada com óleo.', 'a corrente não foi partida?'),
                   (3, 'letra', 'Um livro de soldo. A última coluna repete a mesma palavra, mês por mês, dois anos: "não veio".', 'um livro de contas?'),
                   (6, 'osso', 'No canto dos ossos há um casal na mesma cova. Ela é gente. Ele não é. Morreram velhos.', 'dois na mesma cova?'),
                   (8, 'manha', 'A despensa tem parede falsa; atrás, um túnel de guarda desce para o lado de Ponte da Cruz.', 'a parede da despensa é nova?')],
 'covil_dos_sinos': [(1, 'caça', 'Pegada de gente entrando com peso e saindo leve. Muitas, de muitos anos.', 'pegadas velhas de bota?'),
                     (2, 'letra', 'Nove nomes, cada um com um ano ao lado. O último: 1128.', 'nomes na pedra?'),
                     (4, 'forja', 'A fenda foi alargada a ponteiro, por mão de anão, sem um golpe que faça eco.', 'a fenda foi aberta à mão?')]}
TERRAS['RESPOSTAS'] = {'cripta_dos_miraves': {'a': 'enterraram doentes que ainda estavam vivos', 'b': 'alguém roubou a cripta e a fecharam por vergonha', 'c': 'os mortos já se levantavam e os Valedel ficaram para segurar a porta'},
 'cripta_dos_vericor': {'a': 'uma peste que ninguém anotou', 'b': 'uma casa inteira envenenada, e quem fechou a porta ficou com o lugar dela', 'c': 'mataram-se todos por uma jura'},
 'mina_da_nevoa': {'a': 'nada: morreram na queda', 'b': 'o que morava embaixo imitou gente para chamar mais', 'c': 'havia gente viva batendo, e quem estava fora abafou a boca'},
 'ruinas_da_garca': {'a': 'pelo poço, que alguém deixou aberto ao fugir', 'b': 'pelo portão, por traição da guarda', 'c': 'já estavam lá dentro, como hóspedes'},
 'ruinas_do_urso': {'a': 'a guerra da Ponte, com o ano errado', 'b': 'nenhuma: foi ordem de casa nobre, em tempo de paz', 'c': 'um bando que virou lenda'},
 'toca_do_sal': {'a': 'a estrada do sal', 'b': 'os goblins do Souto', 'c': 'a serra e o que dorme nela, e uma coisa que tinha de voltar para lá'},
 'toca_do_touro': {'a': 'ficou: sem soldo, abriu o portão e se misturou', 'b': 'morreu toda no portão', 'c': 'vendeu a torre aos orcs e fugiu rica'},
 'covil_dos_sinos': {'a': 'ladrões que tiveram sorte', 'b': 'gente que foi levar, não buscar', 'c': 'ninguém: os nomes são dos comidos'}}
TERRAS['CERTA'] = {'cripta_dos_miraves': 'a', 'cripta_dos_vericor': 'b', 'mina_da_nevoa': 'c', 'ruinas_da_garca': 'a', 'ruinas_do_urso': 'b', 'toca_do_sal': 'c', 'toca_do_touro': 'a', 'covil_dos_sinos': 'b'}
TERRAS['BOCAS'] = {'cripta_dos_miraves': {'b': {'sala': 6, 'de': 'souto_das_aguas', 'nome': 'o poço seco do Souto', 'acha': 'procurar na sala 6, ou os meninos de Várzea da Névoa: a cantiga diz a fundura'},
                        'c': {'sala': 5, 'de': 'vale_do_corvo', 'nome': 'a escada de gente alta', 'acha': 'marca 4, ou a Fundura 10 da casa dele (9)', 'blocos': 2}},
 'cripta_dos_vericor': {'b': {'sala': 9, 'de': 'grutas_do_vento', 'nome': 'o sopro do ossário', 'acha': 'marca 5'}},
 'mina_da_nevoa': {'b': {'sala': 13, 'de': 'grutas_do_vento', 'nome': 'a boca errada', 'acha': 'golpe no Passo, ou cruzar', 'regra': 'passo'},
                   'c': {'sala': 6, 'de': 'baldios_de_pinhal_do_ferro', 'nome': 'a galeria roída', 'acha': 'marca 4, ou seguir o boi-de-cerro'}},
 'ruinas_da_garca': {'b': {'sala': 16, 'de': 'ermida_verde', 'nome': 'a porta do poço', 'acha': 'marca 5, ou as duas casas de Ermida Verde'},
                     'c': {'sala': 36, 'de': 'bosque_do_urso', 'nome': 'a porta do Posto', 'acha': 'Custódio abre (seção 3 do desenho)', 'guarda': 'posto'}},
 'ruinas_do_urso': {'b': {'sala': 24, 'de': 'penha_das_rosas', 'nome': 'a porta das crianças', 'acha': 'marca 5', 'guarda': 'fiel'}},
 'toca_do_sal': {'b': {'sala': 10, 'de': 'varzea_brava', 'nome': 'a cisterna', 'acha': 'marca 2'}},
 'toca_do_touro': {'b': {'sala': 10, 'de': 'capoeiras_de_ponte_da_cruz', 'nome': 'o túnel do soldo', 'acha': 'marca 4'}},
 'covil_dos_sinos': {'b': {'sala': 4, 'de': 'ribeira_do_lobo', 'nome': 'a porta dos que devolvem', 'acha': 'marca 3, ou a Terceira Luz'}}}
TERRAS['FINS'] = {'cripta_dos_miraves': {'contar': {'nome': 'dizer os doze nomes na praça de Várzea da Névoa',
                                   'onde': 'varzea_da_nevoa',
                                   'pede': {'marcas': 3, 'certo': 1},
                                   'faz': [('limpa',), ('frente', 'cripta_dos_miraves', 'barra'), ('vagantes', 'esqueleto', -9), ('fama', 4)],
                                   'acaba': 1,
                                   'volta': [(12, 'um Valedel de outro nome vem agradecer, e pedir os ossos', [('porta', 'casa valedel', 0, 'ossos')])]},
                        'selar': {'nome': 'fechar o que está embaixo',
                                  'sala': 5,
                                  'pede': {'pagina': 'lugar/cripta_dos_miraves@poco', 'coisa': ('sal', 6), 'nome': 'dito em voz alta', 'gente': 'quem aceite ficar'},
                                  'faz': [('limpa',), ('frente', 'cripta_dos_miraves', 'barra'), ('boca', 'b', 'tapa'), ('boca', 'c', 'tapa')],
                                  'acaba': 1,
                                  'volta': [(28, 'quem ficou manda dizer que está frio e que não desçam', [])]},
                        'abrir': {'nome': 'tirar a tranca e deixar que saiam',
                                  'sala': 1,
                                  'pede': {'marcas': 2},
                                  'faz': [('vagantes', 'esqueleto', -3)],
                                  'volta': [(1, 'três saem de noite, atravessam a aldeia e sentam à porta das casas que foram deles', [('noticia', 'os mortos vieram para casa', 3)]),
                                            (9, 'uma família os deixou entrar. As outras mudam-se', [('pop', 'varzea_da_nevoa', -12)])],
                                  'rival': 1}},
 'cripta_dos_vericor': {'calar': {'nome': 'refazer a linha raspada e ir embora', 'sala': 4, 'pede': {'marcas': 3, 'gente': 'fé'}, 'faz': [('limpa',), ('vagantes', 'corpo-seco', -9), ('abrigo', 4)], 'acaba': 1},
                        'gilela': {'nome': 'levar o anel a quem tem a coroa',
                                   'onde': 'vale_do_corvo',
                                   'pede': {'certo': 1, 'coisa': ('anel-de-vericor', 1)},
                                   'faz': [('lembra', 'casa orirena', -1), ('fama', 2)],
                                   'volta': [(20, 'ela paga com um favor da coroa e com um homem que o segue', [('porta', 'gilela', 0, 'favor')])],
                                   'rival': 1},
                        'as_outras': {'nome': 'contar aos Astolan, aos Astasal ou aos Terigar',
                                      'onde': 'pedra_verde|castro_do_sal|varzea_brava',
                                      'pede': {'certo': 1, 'coisa': ('anel-de-vericor', 1)},
                                      'faz': [('lembra', 'casa orirena', -5), ('noticia', 'a coroa é de criado', 4)],
                                      'volta': [(30, 'a leitura de um papel é adiada, e ninguém diz qual', [])],
                                      'rival': 1},
                        'devolver': {'nome': 'pôr o anel no dedo de quem o perdeu', 'sala': 8, 'pede': {'marcas': 4, 'coisa': ('anel-de-vericor', 1)}, 'faz': [('limpa',), ('vagantes', 'esqueleto', -9)], 'acaba': 1}},
 'mina_da_nevoa': {'escorar': {'nome': 'tomar o lugar de quem segura', 'chefe': 'segura-teto:curar', 'faz': [('abrigo', 8)], 'volta': [(15, 'os velhos descem pela primeira vez, de chapéu na mão', [])], 'rival': 1},
                   'abrir': {'nome': 'cavar onde bateram',
                             'sala': 9,
                             'pede': {'certo': 1, 'gente': 'pedra'},
                             'custo': {'blocos': 3},
                             'faz': [('fama', 5), ('lembra', 'papel ancião em pinhal_do_ferro', -3)],
                             'volta': [(1, 'atrás há onze, sentados em roda. Quem batia não era nenhum deles', []), (10, 'onze casas querem o seu; três não querem que se fale', [('noticia', 'a Mina devolveu os homens', 4)])],
                             'rival': 1},
                   'soterrar': {'nome': 'derrubar a viga e deixar embaixo o que é de baixo', 'sala': 8, 'pede': {'marcas': 2}, 'faz': [('limpa',), ('soterra', 2), ('vagantes', 'goblin', -9)], 'acaba': 1},
                   'responder': {'nome': 'bater de volta, dois e dois',
                                 'sala': 9,
                                 'pede': {'marcas': 2, 'vivo': 'segura-teto'},
                                 'faz': [],
                                 'volta': [(1, 'param de bater. O Segura-Teto vira a cabeça para você', []),
                                           (7, 'batem na sua oficina, por baixo: três e dois', [('pagina', 'lugar/cripta_dos_miraves@boca-c', 'a escada de gente alta passa por aqui')])]}},
 'ruinas_da_garca': {'porta': {'nome': 'levar a chave à porta que nunca abriu', 'chefe': 'mestre-ontem:curar', 'faz': [('limpa',), ('vagantes', 'esqueleto', -9)], 'acaba': 1},
                     'fechar': {'nome': 'fechar a porta do poço, na noite deles',
                                'sala': 16,
                                'pede': {'certo': 1, 'hora': 'noite', 'vivo': 'mestre-ontem'},
                                'faz': [('limpa',), ('vagantes', 'esqueleto', -9), ('boca', 'b', 'tapa')],
                                'acaba': 1,
                                'volta': [(3, 'na noite deles, dormiram. Mestre Ontem amanhece velho, e fala', [('pagina', 'reino/r_hoje@1134', 'como acabou o Vale da Bruma')])],
                                'rival': 1},
                     'acusar': {'nome': 'dizer em Ermida Verde quem deixou a porta aberta',
                                'onde': 'ermida_verde',
                                'pede': {'certo': 1},
                                'faz': [('fama', 2), ('lembra', 'casa rego_ermida_verde', -6)],
                                'volta': [(18, 'uma das duas casas vai embora de noite; a outra põe flores no poço', [('pop', 'ermida_verde', -7)])]},
                     'reerguer': {'nome': 'trazer gente para morar',
                                  'sala': 1,
                                  'pede': {'fim': 'limpa', 'fama': 20, 'coisa': ('madeira:0', 40)},
                                  'faz': [('abrigo', 1), ('perigo', 'bosque_do_urso', -1)],
                                  'volta': [(60, 'seis famílias, uma horta e um nome novo no portão. Pagam-lhe em pouso', [('noticia', 'há luz no Vale da Bruma', 4)])]}},
 'ruinas_do_urso': {'render': {'nome': 'render o Fiel no posto',
                               'chefe': 'fiel:curar',
                               'pede': {'gente': 'sabina|casa falaroz'},
                               'faz': [('limpa',), ('boca', 'b', 'abre'), ('fama', 5)],
                               'acaba': 1,
                               'volta': [(25, 'os Astasal perguntam, com educação, quem foi o ferreiro', [('porta', 'casa astasal', 0, 'pergunta')])]},
                    'brasao': {'nome': 'refazer o brasão picado',
                               'sala': 1,
                               'pede': {'certo': 1, 'gente': 'forja'},
                               'custo': {'blocos': 2},
                               'faz': [('noticia', 'o brasão que ninguém se lembra voltou ao pórtico', 4), ('lembra', 'casa astasal', -3)],
                               'volta': [(40, 'alguém deixa sal e pão debaixo dele. Não é gente daqui', [])]},
                    'netos': {'nome': 'levar a conta dos dias a Penha das Rosas',
                              'onde': 'penha_das_rosas',
                              'pede': {'certo': 1, 'marcas': 4},
                              'faz': [('fama', 2)],
                              'volta': [(14, 'três casas de lá têm uma cantiga de porta baixa, e não sabiam de quê', [('pagina', 'lugar/ruinas_do_urso@boca-b', 'a porta das crianças')]),
                                        (45, 'vêm em romaria ao pórtico, e o Souto tem gente andando de dia', [('bichos', 'souto_das_aguas', 'goblin', -3)])]}},
 'toca_do_sal': {'trato': {'nome': 'combinar com o xamã: vocês acendem, eu levo a lenha',
                           'sala': 13,
                           'pede': {'certo': 1, 'gente': 'caça'},
                           'custo': {'madeira:0': 6},
                           'faz': [('limpa',), ('vagantes', 'goblin', -9), ('perigo', 'estrada_pedra_velha_varzea_brava', -1)],
                           'acaba': 1,
                           'volta': [(90, 'acenderam na noite certa. Do outro lado da serra, outra luz respondeu', [('pagina', 'lugar/penhascos_das_aguas@terceira', 'há uma terceira')])],
                           'rival': 1},
                 'luz': {'nome': 'limpar a torre e pôr gente a acender', 'sala': 3, 'pede': {'fim': 'limpa', 'gente': 'quem aceite ficar'}, 'faz': [('perigo', 'estrada_pedra_velha_varzea_brava', -1), ('abrigo', 3)]},
                 'apagar': {'nome': 'apagar o fogo e esquecer isto', 'sala': 3, 'pede': {'marcas': 1}, 'faz': [('dorme', 'covil_dos_sinos_3', -60)]}},
 'toca_do_touro': {'soldo': {'nome': 'pagar o soldo atrasado',
                             'sala': 14,
                             'pede': {'certo': 1, 'pagina': 'lugar/toca_do_touro@2'},
                             'custo': {'prata': 90},
                             'faz': [('limpa',), ('perigo', 'estrada_ponte_da_cruz_ermida_verde', -1), ('vagantes', 'orc', -9), ('bichos', 'penhascos_das_aguas', 'orc', -6)],
                             'acaba': 1,
                             'volta': [(30, 'guarda orc na estrada, com a bênção mal lida de seiscentos anos atrás. Cobram pedágio justo', [('noticia', 'há guarda no Bosque, e é orc', 4)]),
                                       (365, 'o soldo do ano', [('porta', 'guarda do touro', 0, 'soldo 20')])],
                             'rival': 1},
                   'sangue': {'nome': 'levar Boskul a ver a cova do casal',
                              'sala': 6,
                              'pede': {'certo': 1, 'gente': 'boskul'},
                              'faz': [('lembra', 'boskul', 6), ('noticia', 'os meio-orcs de Belogar vêm da guarda do rei', 3)],
                              'volta': [(20, 'meio-orcs de quatro vilas passam pela estrada para ver. Alguns ficam', [('vagantes', 'orc', -1)])]},
                   'cobrar': {'nome': 'levar o livro do soldo à coroa',
                              'onde': 'vale_do_corvo',
                              'pede': {'certo': 1, 'coisa': ('livro-do-soldo', 1)},
                              'faz': [('lembra', 'casa orirena', -2), ('fama', 3)],
                              'volta': [(20, 'a coroa reconhece a dívida e não a paga. Agora é escrito', [('pagina', 'reino/r_hoje@soldo', 'a coroa deve à guarda do Touro')])]}},
 'covil_dos_sinos': {}}
TERRAS['COISAS'] = {'anel-de-vericor': {'sala': 'cripta_dos_vericor_7', 'olho': ('osso', 'letra'), 'nome': 'o anel que estava no dedo da criança'}, 'livro-do-soldo': {'sala': 'toca_do_touro_3', 'olho': (), 'nome': 'o livro do soldo'}}
TERRAS['LETRA'] = {'ruinas_da_garca': (5, 'NINGUÉM ENTRA DEPOIS DO SINO'), 'ruinas_do_urso': (2, 'DEIXA PASSAR QUEM NÃO ALCANÇA O TRINCO'), 'mina_da_nevoa': (4, 'SEGURA ATÉ EU VOLTAR')}
TERRAS['RISCOS'] = {'cripta_dos_vericor_1': [{'de': 'eu', 'dia': 183, 't': 'a de baixo tem sete. não desçam por mim. F.'}], 'mina_da_nevoa_7': [{'de': 'drastum', 'dia': 371, 't': 'isto não é a boca por onde entrei'}]}
TERRAS['CRUZA'] = [(('toca_do_sal', 'toca_do_touro'), 'marca', {'toca_do_sal': 3, 'toca_do_touro': 2}, 'algum', 'lugar/penhascos_das_aguas@terceira', 'As duas torres não olham para a estrada. Prolongadas, as linhas se encontram na serra.'),
 (('cripta_dos_miraves', 'varzea_da_nevoa'), 'duvida', {}, 'as_duas', 'lugar/cripta_dos_miraves@poco', 'A linha das flores não acaba no campo. Prolongada, passa por baixo da cripta.'),
 (('mina_da_nevoa', 'grutas_do_vento'), 'duvida', {}, 'as_duas', 'lugar/mina_da_nevoa@boca-b', 'O nível da água é o mesmo nas duas. Não são duas águas.'),
 (('estrada_ponte_da_cruz_ermida_verde', 'bosque_do_urso'), 'caminho', {}, 'as_duas', 'lugar/casal', 'Os dois caminhos dão a mesma volta larga, e nada ali explica a volta.'),
 (('cripta_dos_vericor', 'cripta_dos_miraves'), 'marca', {'cripta_dos_vericor': 1, 'cripta_dos_miraves': 1}, 'as_duas', 'caso/coveiros', 'Nas duas, o nome é de quem fechou.')]
TERRAS['DUVIDA'] = {   # a dúvida que a folha guarda: de onde vem (a página que a acende, ou estar lá), o que se escreve
    'cripta_dos_miraves': ('lugar/cripta_dos_miraves@4', 'a laje do canto sua: há água embaixo, e ela vem de algum lado'),
    'varzea_da_nevoa': ('regra:calada', 'as flores do campo mudo nascem em linha reta'),
    'mina_da_nevoa': ('lugar/mina_da_nevoa@4', 'a água da mina não sobe nem desce, chova ou não'),
    'grutas_do_vento': ('ida', 'a água das grutas não sobe nem desce, chova ou não'),
    'cripta_dos_vericor': ('lugar/cripta_dos_vericor@4', 'sete na mesma semana, e o livro não diz de quê'),
}
TERRAS['GENTE'] = {'bosque_do_urso': 'posto', 'estrada_ponte_da_cruz_ermida_verde': 'casal', 'penhascos_das_aguas': 'passo'}      # quem mora ali escondido, por alvo da folha
TERRAS['FOLHAS'] = [   # as folhas de quem já morreu: (quem, o nome dele, alvo, traços, com quem ficou)
    ('eu', 'Ferord', 'cripta_dos_vericor', {'perigo': 'as armadilhas ficam na escada e no corredor; os mortos vêm devagar e não sobem', 'duvida': 'sete na mesma semana, e o livro não diz de quê'}, 'selelina'),
    ('eu_2', 'Fenrir', 'brejo_do_ferro', {'abrigo': 'a laje seca, do lado do sol', 'caminho': 'pela beira dos juncos, onde o chão segura'}, 'carga'),
    ('drastum', 'Drastum', 'grutas_do_vento', {'duvida': 'a água é a mesma'}, 'carga')]
TERRAS['POCO_MSG'] = 'A escada desce mais do que o chão da cripta, e no fim dela há um poço de pedra lavrada. A água não faz som nenhum.'
TERRAS['ESPERA'] = {   # quem vem falar da história contada: masmorra → (quem se diz, casa ou papel)
    'cripta_dos_miraves': 'casa valedel', 'cripta_dos_vericor': 'casa orirena', 'mina_da_nevoa': 'uma viúva de Pinhal do Ferro', 'ruinas_da_garca': 'uma velha de Ermida Verde',
    'ruinas_do_urso': 'casa falaroz', 'toca_do_sal': 'um pastor da serra', 'toca_do_touro': 'boskul', 'covil_dos_sinos': 'um homem que não diz o nome'}
TERRAS['PASSADO'] = dict(   # os casos que só valem numa das oito: o código lê daqui
    meio_soldo=('reino/r_hoje@soldo', 45),              # quem sabe que a coroa reconheceu a dívida paga metade: a outra metade ela dá em terra
    apaga=('toca_do_sal', 30, ('luz', 'apagar'), 'apagar', 'a torre ficou escura pela primeira vez'),      # limpa, e tantos dias sem ninguém que acenda: apaga-se sozinha (o fim, uma vez)
    descobre={('cripta_dos_miraves', 'c'): ('poco', TERRAS['POCO_MSG'])},      # o que se aprende só por passar numa boca
    coveiros=('caso/coveiros', ('cripta_dos_miraves', 'cripta_dos_vericor')),      # esta página vale uma marca a mais nestas
    guarda=dict(posto='a porta está trancada por dentro, e há um velho com uma lança atrás dela', fiel='há alguém de pé diante dessa porta, e ele olha para as mãos de vocês: armado, ninguém passa'),
    longe=('sabina',),                                  # quem um fim pede e ainda não está no mundo: a tela diz só que é alguém que não se conhece
    cobra=dict(casal=3))                                # a folha com `gente` que corre: rastro da Crina, por morador
TERRAS['VIGIA'] = dict(   # o posto de onde se vê o que dorme: a página que o ensina (e a boca que ela mostra), de onde se olha, e o que se vê, pelos dias que faltam
    pagina='lugar/penhascos_das_aguas@terceira', mid='covil_dos_sinos', boca='b', de='penhascos_das_aguas', nomes=('covil', 'covil_dos_sinos', 'covil dos sinos', 'o covil dos sinos'),
    como='Lá em cima, onde as linhas se encontram, há um posto de pedra que nenhum mapa tem, de frente para a boca do Covil. `terras.py olha covil`, de lá ou do povoado mais perto: 1 dia, sem risco.',
    faixas=((200, 'Um sopro a cada muito tempo, e a neve não derrete na boca. Dorme fundo.'), (60, 'O sopro vem mais vezes, e há dias em que a pedra pinga. Dorme leve.'), (0, 'Vira-se lá dentro, e a serra inteira ouve. Está perto de acordar.')),
    acordado='A pedra da boca está quente de longe, e nada pousa ali. Não dorme.', nada='O dia inteiro, e não sai dali sopro nenhum. Não há o que dormir.')
TERRAS['PORTAS_PASSADO'] = {   # quem vem à porta por causa de um fim (a mesma forma de tabelas_terras_passado.PORTAS)
    'ossos':    ('os ossos dos seus, para os enterrar com o nome certo', dict(a=('ir com ele e carregar', [('fama', 1), ('lembra', '{q}', 3)]), b=('dizer onde estão, e não ir', [('lembra', '{q}', 1)]))),
    'favor':    ('que aceite um favor da coroa, com um homem dela atrás de você', dict(a=('aceitar, e deixar que se saiba', [('fama', 3)]), b=('recusar, com educação', [('lembra', '{q}', 1)]))),
    'pergunta': ('saber, com educação, quem foi o ferreiro', dict(a=('dizer que foi você', [('fama', 2)]), b=('dizer que não sabe', [('lembra', '{q}', -1)]))),
    'soldo':    ('os {n} de prata do ano', dict(a=('pagar {n} de prata', [('paga', '{n}')]), b=('dizer que não deve nada', [('perigo', '{estrada}', 1)]))),
}
# ---------- (fim de terras_passado)

# ---------- TERRAS: os veios, os achados (área 13, a parte de terras_veios.py)
TERRAS['VEIOS_TERRAS'] = {
 'caldeiras': {'cobre-de-brasa': (4, 4)}, 'lingua': {'aço-da-geada': (6, 6)}, 'calada': {'lírio-cego': (3, 3)}, 'areia': {'âmbar-de-véspera': (3, 3), 'amieiro-afogado': (6, 6)},
 'fundo': {'bronze-da-maré': (5, 5), 'chumbo-mudo': (4, 4)}, 'cratera': {'ferro-de-estrela': (4, 4)},
}
TERRAS['SOLTOS'] = {
 'ferro-cego': 'ruinas_do_urso_35', 'prata-viúva': 'cripta_dos_vericor_8', 'chumbo-mudo': 'cripta_dos_miraves_6', 'candeia-de-cova': 'cripta_dos_miraves_3', 'osso-de-gigante': 'penhascos_das_aguas',
 'cobre-irmão': 'ruinas_do_urso_24', 'vespeiro-azul': 'ruinas_da_garca_20', 'roseira-da-penha': 'penha_das_rosas', 'ouro-dormido': 'covil_dos_sinos_3', 'fio-de-trovão': 'penhascos_das_aguas, chuva', 'ouro-de-tolo': 'um de três rejeitos (01 SO §2)',
}
TERRAS['VERDADES'] = {
 'banca': [('é de uma viúva que confia', 'o prato tem conta certa de quem pagou hoje', 'quem pagou acha pouso de graça na vila seguinte, sempre', 'o prato some em 7 dias; a banca fecha'),
           ('é armadilha de coletor: quem não paga é seguido', 'as moedas do prato são novas e iguais', 'quem levou sem pagar recebe multa de 20 na porta; quem pagou, é recomendado', 'multam um lavrador que ele conhece')],
 'cavalo': [('o dono fugiu ferido e está a 300 passos', 'o sangue é do lado de fora da sela', 'vivo, vira mensageiro dele, um recado por estação', 'acham-no morto: o cavalo levou outros'),
            ('o cavalo é roubado e a carta é a prova', 'a sela não é da medida do cavalo', 'aberta, compromete quem a leu; fechada, um capitão deve um favor', 'o ladrão volta e passa por vítima')],
 'enforcado': [('inocente: viu o que não devia', 'a corda é de guarda', 'testemunha viva (14) contra o capitão de um lugar', 'a notícia diz que confessou'),
               ('matou uma criança e disse', 'os nós foram dados por muitas mãos', 'solto, faz de novo em 30 dias; o nome de quem cortou a corda corre junto', 'a mãe sabe que alguém passou e não cortou, e agradece')],
 'ponte': [('a aldeia cortou para o coletor não passar', 'serraram do lado de lá', 'consertada, o coletor passa e a aldeia perde o inverno; deixada, a mãe dela guarda-lhe a passagem', 'alguém conserta em 15 dias'),
           ('há febre do lado de lá, e a menina é a única em pé', 'não há fumaça em casa nenhuma', 'atravessar com cura salva 6 e gasta 3 curas; consertar espalha: a frente da peste anda 1', 'a menina atravessa sozinha, com febre')],
 'eixo': [('é sal grosso contrabandeado para a guerra', 'peso demais para o tamanho', 'quem viu pode vender ou calar; os guardas pagam para calar uma vez só', 'a carga chega; o preço do sal dobra num lado'),
          ('é gente: crianças para as Marés', 'a lona respira', 'olhar e calar pesa: farpa em quem estiver junto; soltar faz inimigo com nome', 'uma delas foge e chega a Várzea Brava contando do ferreiro que consertou')],
 'meio_mapa': [('a outra metade está com o irmão de quem cortou, na mesma estrada', 'o corte é de quem divide em partes iguais', 'juntas, dão a boca b da Toca do Sal', 'o irmão vem perguntar na taverna'),
               ('é isca: quem procura a outra metade é roubado', 'o papel é velho e a tinta é nova', 'quem aparece quer a folha que ele leva, não a que oferece', 'outro cai; bando +1 na estrada')],
 'fogueiras': [('os dois dizem a verdade: eram um bando só, e brigaram', 'os dois lados amarram o cavalo do mesmo jeito', 'juntos à roda, contam onde está o que dividiam', 'um grupo mata o outro na noite'),
               ('nenhum é ladrão: são as duas metades de uma aldeia queimada', 'há panela de casa nos dois', 'juntos, vão morar onde ele disser: pop +20 lá', 'chegam separados, em duas vilas')],
 'crianca': [('a pedra é cobre-de-brasa, de um veio perto da casa', 'o pano está chamuscado', 'pago justo, a família vende só a ele; pago com pães, a guilda chega antes', 'a família muda-se, rica ou enganada'),
             ('é ferro de estrela, um caco: o céu já cai em pedaço', 'pesa como cabeça de martelo', 'é o primeiro sinal da queda (1); quem o levar leva também os homens que o querem', 'magos compram a casa inteira')],
 'cova': [('é aviso de cobrador para {conhecido}', 'a terra foi posta por quem sabe cavar', 'avisado, ele conta a quem deve; apagado o nome, o cobrador vem conversar', 'o conhecido some em 20 dias'),
          ('foi o próprio, para sumir', 'a cova está vazia e tem mantimento', 'cavar estraga o plano: ele fica, com medo e com raiva; calar dá uma alma que lhe deve tudo', 'dá certo; e a mulher dele chora de verdade')],
 'trocador': [('a folha é boa e é de um morto dele', 'a letra é a mesma da dúvida que ele tem em casa', 'é a folha que Ferord fez de Vericor', 'o velho a troca com um rival'),
              ('a folha é boa; a dele vai para quem paga', 'o saco tem lacre de guilda', 'o que ele deu vaza em 7 dias, com tudo o que tinha', 'nada')],
 'fumaca': [('é a fumaça do Casal', 'quem cozinha ali apaga o fogo antes de o vento virar', 'vale a pista `coisa` do Casal; desenhada, é 1 dos 3 rastros', 'nada, e isso é bom'),
            ('desertores da guerra das Torres, com família', 'as sentinelas são boas', 'escondem um amigo dele por um inverno; desenhados, vem o capitão', 'roubam uma carroça de comida')],
 'bigorna': [('o ferreiro a jogou fora depois da peça que matou o filho', 'há uma lasca que não é de uso', 'ele está vivo, a uma vila dali, e ensina a quem lha devolver sem perguntar', 'um ferro-velho a parte em três'),
             ('caiu de carga roubada: a marca da guilda foi limada', 'a lima é nova', 'usada na oficina, um dia alguém reconhece o som', 'a guilda acusa o ferreiro mais próximo')],
 'pegada': [('alguém comprou a bota de Ferord, e o cravo é da forja da família', 'o passo é mais comprido que o dele', 'leva a quem saqueou Vericor e guardou a folha', 'o homem é morto por causa da bota'),
            ('um rival anda com o seu cravo para lhe pôr a culpa', 'afunda no calcanhar de propósito', 'alcançado, confessa quem paga; senão, em 10 dias há crime com a sua pegada', 'o crime acontece igual')],
 'procissao': [('vão cantar à Charneca para ele não acordar; a cadeira é de quem morreu este ano', 'cantam para dentro', 'quem entra na fila aprende a cantiga: +20 dias de sono, uma vez', 'faltou voz: −5 dias'),
               ('levam comida aos dos seus que viraram lobo', 'há pão cozido e carne crua', 'quem calar ganha a família do Sineiro (3); quem contar, perde Souto Negro', 'um deles não volta')],
}
TERRAS['RENDE'] = {
 ('banca',0): {'a': [('pagina','caso/banca','quem paga sem ninguém ver dorme de graça na vila seguinte')]}, ('banca',1): {'a': [('fama',1)], 'b': [('porta','o coletor da estrada',0,'multa 20')]},
 ('cavalo',0): {'b': [('porta','o dono do cavalo',0,'recado')]}, ('cavalo',1): {'a': [('porta','um capitão',0,'culpa')], 'b': [('porta','um capitão',0,'favor')], 'c': [('fama',-3)]},
 ('enforcado',0): {'a': [('porta','o homem da corda',0,'testemunho')]}, ('enforcado',1): {'a': [('noticia','o da corda fez de novo, e dizem quem o soltou',4),('fama',-4)]},
 ('ponte',0): {'a': [('noticia','o coletor passou pela ponte nova',3),('fama',-2)], 'c': [('pagina','caso/ponte','a mãe da menina guarda a passagem')]}, ('ponte',1): {'a': [('frente','peste','anda')], 'b': [('fama',4)]},
 ('eixo',0): {'b': [('porta','os guardas da lona',0,'calar 14')]}, ('eixo',1): {'a': [('noticia','uma criança fugida fala do ferreiro que consertou o eixo',4),('fama',-3)], 'b': [('porta','o dono da carga',0,'ameaça'),('fama',3)]},
 ('meio_mapa',0): {k: [('porta','o irmão de quem cortou',0,'juntar as metades: dá `lugar/toca_do_sal@boca-b`')] for k in 'ab'}, ('meio_mapa',1): {'b': [('porta','quem procura a metade',0,'troca, e é roubo')]},
 ('fogueiras',0): {'c': [('bem','remédio',3)]}, ('fogueiras',1): {'c': [('pop','{vila}',20)]}, ('crianca',0): {'a': [('bem','cobre-de-brasa',1)], 'b': [('bem','cobre-de-brasa',1),('porta','a mãe da criança',0,'venda')], 'c': [('pagina','lugar/caldeiras','a pista `coisa`')]},
 ('crianca',1): {k: [('porta','quem segue a estrela',0,'compra')] for k in 'ab'},
 ('cova',0): {'a': [('fama',-1)], 'b': [('lembra','{conhecido}',4)], 'c': [('porta','o cobrador',0,'conversa')]}, ('cova',1): {'a': [('lembra','{conhecido}',-4)], 'b': [('lembra','{conhecido}',-2)], 'd': [('lembra','{conhecido}',5)]},
 ('trocador',0): {'a': [('pagina','lugar/cripta_dos_vericor@folha','a folha do morto: `perigo` e `duvida`')]}, ('trocador',1): {'a': [('noticia','a folha dele corre de mão em mão',3)]},
 ('fumaca',0): {'a': [('pagina','lugar/casal','a pista `coisa`')], 'b': [('rastro',1)], 'c': [('rastro',1)]}, ('fumaca',1): {'a': [('pagina','caso/fumaca','escondem um amigo por um inverno')], 'c': [('porta','um capitão',0,'pergunta')]},
 ('bigorna',0): {k: [('porta','o ferreiro que a jogou fora',0,'ensino')] for k in 'ac'}, ('bigorna',1): {'a': [('porta','a guilda da marca limada',0,'acusação')]},
 ('pegada',0): {k: [('pagina','caso/pegada','quem comprou a bota')] for k in 'ab'}, ('pegada',1): {k: [('porta','o homem do cravo',0,'confissão')] for k in 'ab'},
 ('procissao',0): {'a': [('dorme','covil_dos_sinos_3',20)]}, ('procissao',1): {'a': [('lembra','papel ancião em souto_negro',4)]},
}
TERRAS['CONDICAO'] = {'meio_mapa': 'não sai se ele já sabe a boca b do Sal: vira a verdade 1', 'procissao': 'só de noite, a três estradas ou menos da Charneca', 'cova': 'alvo: alguém vivo, afeto entre 10 e 60, visto nos últimos 30 dias', 'pegada': 'só em estrada que ele já andou'}
TERRAS['ACHADO_DIZ'] = {
 ('banca', 0, 'c'): 'Vem uma velha de luto, com mais pão no avental. "Fique com um. Quem espera já pagou."', ('banca', 1, 'c'): 'Vêm dois homens com caderno e tinta. Um conta as moedas do prato; o outro olha as suas mãos.',
 ('cavalo', 0, 'a'): 'A carta é para uma mulher, e só diz: "estou perto, e não consigo andar". O sangue ainda não escureceu na segunda dobra.', ('cavalo', 1, 'a'): 'Não é carta: é uma lista de cavalos levados, com o nome de quem fechou os olhos. Agora você a leu.',
 ('enforcado', 0, 'a'): 'Ele cai de joelhos, tosse, e diz um nome: o de um capitão. "Eu vi. Foi por isso."', ('enforcado', 1, 'a'): 'Ele cai de joelhos, tosse, e não agradece. Fica olhando as próprias mãos.',
 ('ponte', 0, 'b'): 'Do lado de lá, a aldeia inteira espera de foice na mão. Baixam-nas ao ver que é um só. "O coletor vem na segunda. Pela ponte."', ('ponte', 1, 'b'): 'Do lado de lá não há fumaça em casa nenhuma. A menina é a única em pé. "Estão todos quentes", diz ela.',
 ('ponte', 0, 'c'): 'A arma fica no chão. "É para o coletor não passar", diz ela. E mostra, entre os salgueiros, onde a água dá no joelho.', ('ponte', 1, 'c'): 'A arma fica no chão. "Todo mundo aqui está quente", diz ela. "Eu disse para ninguém vir."',
 ('eixo', 0, 'b'): 'Debaixo da lona, saco sobre saco: sal grosso, sem guia e sem marca. É muito sal para tempo de paz.', ('eixo', 1, 'b'): 'A lona respira. Uma mão pequena segura a borda por dentro, e solta quando vê o seu olho.',
 ('fogueiras', 0, 'c'): 'Na roda, um reconhece o cavalo do outro. Eram um bando só, e brigaram por um saco. O saco aparece: são remédios, e ninguém ali sabia ler o rótulo.', ('fogueiras', 1, 'c'): 'Na roda, uma mulher de um lado reconhece a panela do outro. É a mesma aldeia, a que queimou. Perguntam-lhe onde se pode recomeçar.',
 ('crianca', 0, 'c'): '"Atrás de casa, onde a neve não pega", diz ela, e tapa a boca.', ('crianca', 1, 'c'): '"Caiu", diz ela, e aponta para cima.',
 ('cova', 0, 'a'): 'Vazia, e funda, e de paredes retas: é trabalho de quem cava por ofício. No fundo, uma conta de três linhas, sem assinatura.', ('cova', 1, 'a'): 'No fundo há pão duro, uma manta e uma troca de roupa. Ninguém ia ser enterrado aqui: alguém ia sair daqui.',
 ('trocador', 0, 'a'): 'A folha que ele lhe dá é boa. A letra você já viu: está numa folha sua, com a mesma dúvida no mesmo canto.', ('trocador', 1, 'a'): 'A folha que ele lhe dá é boa. O saco dele, ao fechar, mostra um lacre de guilda.',
 ('fumaca', 0, 'a'): 'Uma horta sem cerca, e uma criança que se cala ao vê-lo. Uma velha põe mais um prato, e pede só uma coisa: que você não conte.', ('fumaca', 0, 'b'): 'A panela ainda ferve. A horta não tem cerca. Apagaram o rasto deles, e não o fogo: não deu tempo.',
 ('fumaca', 1, 'a'): 'Saem de trás das pedras com as mãos à vista: são de uma guerra que acabou, e têm filhos. "Se um dia precisar esconder alguém", diz um, "aqui não se pergunta."', ('fumaca', 1, 'b'): 'A panela ainda ferve. Pelo chão, buraco de sentinela: seis, bem postos. Quem mora aqui já foi soldado.',
 ('bigorna', 0, 'c'): 'No casebre mais perto, uma mulher olha a bigorna e fecha a porta. "Ele jogou fora depois do menino", diz por trás dela. "Mora na vila seguinte. Não pergunte."', ('bigorna', 1, 'c'): 'Ninguém dali perdeu bigorna. Mas onde devia haver marca, há lima; e a lima é de ontem.',
 ('pegada', 0, 'a'): 'O homem que anda com a sua bota é um carreteiro. Comprou-a numa feira. "De quem vende roupa de casa vazia", diz, e dá o nome.', ('pegada', 0, 'b'): 'Você o alcança sem fôlego. É um carreteiro, com a sua bota. Comprou-a de quem vende roupa de casa vazia, e dá o nome.',
 ('pegada', 1, 'a'): 'O homem para antes de você chegar. A bota é nova. O cravo torto, não: foi torcido de propósito. "Pagaram", diz ele. "Só me pagaram."', ('pegada', 1, 'b'): 'Você o alcança sem fôlego. A bota é nova, e o cravo foi torcido de propósito. "Só me pagaram", diz ele.',
 ('procissao', 0, 'a'): 'Cantam para dentro, até um morro. É uma cantiga de ninar, e tem o tamanho de um sino. Quando acaba, a cadeira volta mais leve.', ('procissao', 1, 'a'): 'No fim da fila há pão cozido e carne crua, dois pratos por pessoa. Deixam-nos na beira do mato, e chamam nomes de gente.',
 ('procissao', 0, 'b'): 'Um velho responde, sem parar: "É para ele não acordar. A cadeira é de quem morreu este ano."', ('procissao', 1, 'b'): 'Uma mulher responde, sem parar: "Levamos janta. São dos nossos."',
}
TERRAS['ACHADO_OUTRA'] = {
 'tabuleta': {0: ('A tabuleta diz, em letra de guarda: "TRAIU". Não diz a quem.', [('cortar a corda', 'uma cura, ou mão firme (Sabedoria contra 37): ele já quase não mexe', dict(cura=('Sabedoria', 37), como='a')), ('seguir', 'ouve-se até a curva', dict(deixa=1, faz='Você anda. Depois da curva ainda se ouve, e ninguém pergunta o quê.'))]),
              1: ('A tabuleta diz, em muitas letras diferentes: "TINHA SEIS ANOS".', [('cortar a corda', 'uma cura, ou mão firme (Sabedoria contra 37): ele já quase não mexe', dict(cura=('Sabedoria', 37), como='a')), ('seguir', 'ouve-se até a curva', dict(deixa=1, faz='Você põe a tabuleta no lugar, e anda.'))])},
 'outro_lado': {1: ('', [('dar as três curas', '3 doses de cura', dict(gasta={'cura': 3}, como='b', faz='Seis levantam antes do sol. A menina dorme, enfim, com a cabeça na sua perna.')), ('seguir', 'nada', dict(deixa=1, como='c', faz='Ela fica na beira da água até você sumir na curva.'))])},
 'lona': {1: ('', [('soltar', 'Agilidade contra 28; se falhar, apanha-se, e só metade corre', dict(teste=('Agilidade', 28, dict(pv=.25)), como='b', falha='A faca só corta metade do nó. Os que estão perto da borda correm; o resto quem paga é você.', faz='A corda da lona cai cortada. Correm para o mato, os maiores levando os menores.')),
                  ('calar', 'quem estiver com você viu', dict(como='z', farpa='outro_lado', faz='Você amarra a lona outra vez. O nó sai igualzinho.'))])},
}
TERRAS['DEIXOU'] = {
 'banca': ('a banca de pão da estrada de {vila} fechou: levaram o prato, e {quem} diz que era de uma viúva', 'multaram {quem} por um pão tirado de uma banca sem dono, na estrada de {vila}'),
 'cavalo': ('acharam um homem morto a trezentos passos da estrada de {vila}; {quem} diz que o cavalo dele andava solto', '{quem} jura que lhe roubaram um cavalo selado na estrada de {vila}, e pede paga por ele'),
 'enforcado': ('enforcaram um homem na estrada de {vila}; {quem} ouviu dizer que ele confessou', 'a mãe da menina de {vila} foi ver a corda com {quem}, e agradeceu a quem passou e não cortou'),
 'ponte': ('consertaram a ponte cortada perto de {vila}, diz {quem}, e na mesma semana passou o coletor', 'uma menina atravessou o riacho sozinha e chegou a {vila} com febre; {quem} a recolheu'),
 'eixo': ('passou por {vila} uma carga que ninguém viu, diz {quem}; e o sal dobrou de preço num lado só', 'uma criança fugida bateu à porta de {quem}, em {vila}, e fala de uma carroça'),
 'meio_mapa': ('{quem}, em {vila}, anda perguntando por uma bota velha', 'roubaram {quem} na estrada de {vila}: quis juntar duas metades de um mapa'),
 'fogueiras': ('acharam um acampamento morto na estrada de {vila}, e outro, vazio, à vista dele; {quem} contou', 'chegou a {vila} meia aldeia queimada, diz {quem}, e a outra metade foi parar noutro canto'),
 'crianca': ('{quem} viu mudar-se, de noite, a família de uma menina que vendia pedra na estrada de {vila}', 'compraram inteira a casa de uma menina da estrada de {vila}, diz {quem}: a casa, o chão e o quintal'),
 'cova': ('na estrada de {vila} fecharam uma cova que estava aberta; {quem} não quis dizer o nome da tábua', '{quem} viu uma mulher chorar numa cova da estrada de {vila}: chorava de verdade'),
 'trocador': ('um velho anda trocando mapas na estrada de {vila}; {quem} ficou com um bom', 'um velho anda trocando mapas na estrada de {vila}; {quem} não quis'),
 'fumaca': ('{quem} jura que não há nada no vale da estrada de {vila}', 'levaram uma carroça de comida na estrada de {vila}; {quem} diz que eram homens de passo certo'),
 'bigorna': ('um ferro-velho partiu em três uma bigorna boa, na estrada de {vila}, e {quem} ouviu o som', 'uma guilda anda atrás de uma bigorna, e já foi à porta de {quem}, em {vila}'),
 'pegada': ('mataram um carreteiro na estrada de {vila}, e levaram só as botas; foi {quem} que achou', 'houve um roubo perto de {vila}, e {quem} mostra a quem quiser a pegada: um cravo torto'),
 'procissao': ('a gente da lanterna passou pela estrada de {vila}, diz {quem}: faltava voz', 'da gente da lanterna que passou por {vila}, diz {quem}, um não voltou'),
}
TERRAS['PORTA'] = {
 'multa': ('20 de prata: levou pão de uma banca, e não pagou', 'c', {'a': ('pagar os 20', [('paga', 20)]), 'b': ('dizer que a banca não tinha dono', [('fama', -3)]), 'c': ('dizer que não foi você', [('fama', -4)])}),
 'recado': ('uma palavra: era dele o cavalo, e a carta chegou fechada. Quer saber como se paga isso', 'b', {'a': ('que leve um recado seu, uma vez por estação', [('pagina', 'caso/cavalo', 'o dono do cavalo leva um recado seu por estação, e não cobra'), ('fama', 1)]), 'b': ('que não deve nada', [('fama', 2)])}),
 'culpa': ('uma explicação: a carta chegou com o lacre partido, e o seu nome está na boca de quem a esperava', 'b', {'a': ('entregar os nomes que leu', [('noticia', '{eu} deu a um capitão os nomes de uma lista de cavalos roubados', 2), ('fama', 2)]), 'b': ('dizer que não leu', [('fama', -3)]), 'c': ('dizer que leu, e que vai calar', [('pagina', 'caso/cavalo', 'um capitão sabe que você leu a lista, e que se calou'), ('fama', -1)])}),
 'favor': ('que você saiba: a carta fechada valeu três prisões. Ele deve-lhe uma', 'a', {'a': ('guardar o favor', [('pagina', 'caso/cavalo', 'um capitão lhe deve um favor, e disse isso de pé')]), 'b': ('que solte da próxima vez quem você disser', [('pagina', 'caso/cavalo', 'um capitão soltará, uma vez, quem você disser'), ('fama', -1)])}),
 'testemunho': ('abrigo por uma noite: é o homem da corda, e quer contar em voz alta o que viu o capitão fazer', 'c', {'a': ('levá-lo a quem julga', [('noticia', 'um homem tirado da corda por {eu} acusou um capitão, de pé, diante de todos', 3), ('fama', 3)]), 'b': ('dar-lhe a noite, e que siga', [('pagina', 'caso/enforcado', 'o homem da corda viu um capitão matar; está vivo, e longe')]), 'c': ('não abrir', [('fama', -2)])}),
 'calar': ('que você esqueça a lona: põem 14 de prata em cima da mesa, uma vez só', 'b', {'a': ('pegar os 14 e calar', [('recebe', 14)]), 'b': ('não pegar, e calar', [('pagina', 'caso/eixo', 'sal sem guia, muito, para quem se prepara')]), 'c': ('não pegar, e contar', [('noticia', '{eu} contou o que ia debaixo de uma lona: sal sem guia', 3), ('fama', 2)])}),
 'ameaça': ('as crianças de volta, ou o preço delas. Sabe onde você dorme', 'b', {'a': ('pagar 30 para que ele esqueça a porta', [('paga', 30)]), 'b': ('fechar a porta na cara dele', [('noticia', 'o dono de uma carga jurou {eu} de morte, e não diz que carga era', 2), ('fama', 2)]), 'c': ('chamar a guarda ali mesmo', [('fama', 4), ('noticia', 'prenderam à porta de {eu} um homem que vendia criança', 3)])}),
 'juntar': ('a sua metade em cima da mesa, ao lado da dele: foi o irmão quem cortou', 'b', {'a': ('juntar as duas', [('pagina', 'lugar/toca_do_sal@boca-b', 'as duas metades dão uma segunda entrada para a Toca do Sal, pelo lado de onde ninguém olha')]), 'b': ('dizer que queimou', [('fama', -1)])}),
 'troca': ('ver a sua metade; ele traz uma folha melhor, e não tira a mão de dentro do casaco', 'b', {'a': ('mostrar', [('perde', 15), ('noticia', 'roubaram {eu} por meio mapa que não valia nada', 2)]), 'b': ('não mostrar', [('pagina', 'caso/meio_mapa', 'quem procurava a outra metade não a tinha')])}),
 'venda': ('que compre a que sobrou, pelo mesmo preço; só a você', 'b', {'a': ('comprar outra (30 de prata)', [('paga', 30), ('bem', 'cobre-de-brasa', 1)]), 'b': ('que guarde para o inverno', [('fama', 1)])}),
 'compra': ('o caco. São três, e nenhum tira o chapéu', 'b', {'a': ('entregar', [('pagina', 'caso/crianca', 'três homens pagam a quem acha pedra que caiu, e perguntam o dia')]), 'b': ('dizer que perdeu', [('noticia', 'três homens de fora perguntam por {eu}, e por uma pedra', 3)])}),
 'conversa': ('uma palavra sobre um nome que você raspou de uma tábua', 'b', {'a': ('dizer que raspou, e por quê', [('lembra', '{conhecido}', 3), ('fama', 1)]), 'b': ('dizer que não sabe de tábua nenhuma', [('fama', -1)])}),
 'pergunta': ('saber de um vale com fumaça: há um desenho seu na mão dele', 'b', {'a': ('contar onde é', [('noticia', 'pegaram num vale, com as famílias, gente que tinha largado a guerra', 3), ('fama', -2)]), 'b': ('dizer que desenhou de ouvir falar', [('pagina', 'caso/fumaca', 'um capitão procura os do vale, e você os calou')])}),
 'ensino': ('ver a bigorna. Não pergunta como você a achou, e fica olhando para ela', 'b', {'a': ('devolver, sem perguntar nada', [('treino', 'forja', 6), ('pagina', 'caso/bigorna', 'um ferreiro que parou de bater mostrou-lhe, uma tarde inteira, como se ouve o ferro')]), 'b': ('perguntar por que a jogou fora', [('pagina', 'caso/bigorna', 'era de um ferreiro que perdeu o filho por uma peça sua')])}),
 'acusação': ('a bigorna, ou o nome de quem lha vendeu: a marca foi limada, e o som não', 'b', {'a': ('entregar a bigorna', [('larga', 1), ('fama', 1)]), 'b': ('pagar 25 por ela', [('paga', 25)]), 'c': ('dizer que é outra', [('fama', -3)])}),
 'confissão': ('que o esconda: contaram-lhe o que ia acontecer com a pegada', 'b', {'a': ('escondê-lo, e ouvir quem pagou', [('pagina', 'caso/pegada', 'um homem do seu ofício pagou por crimes com o seu cravo'), ('fama', 1)]), 'b': ('mandá-lo embora', [('noticia', 'houve um roubo, e a pegada tem um cravo torto como o de {eu}', 2), ('fama', -2)])}),
}
TERRAS['ESPELHO'] = {'ferro-da-outra-margem': ('penhascos_das_aguas', 'grutas_do_vento')}
TERRAS['MUDA'] = {('meio_mapa', 0): ('sabe', 'lugar/toca_do_sal@boca-b', 1), ('crianca', 1): ('aberto', 'cratera', 0)}
TERRAS['FRENTE'] = ('a ponte que alguém consertou', 'há febre {em}, e veio pela ponte nova', 'a febre atravessa a ponte')
# ---------- (fim de terras_veios)
# ---------- TRAMAS: os casos, a marca, quem paga (área 15, parte 3)
TRAMAS['GATILHOS'] = {
 'ferro_que_falta': ('olha:matagal_de_vale_do_corvo', 'mostra:simao|mostra:tome|fim:come-ferro:curar', 'fala:nara|papel:guarda@vale_do_corvo'),
 'portas_no_papel': ('fala:fausto', 'mostra:isabel', 'mostra:hilda|fala:gilela'),
 'setimo_sino': ('fala:zozzo|fala:targo', 'pagina:mat/bronze-da-maré|pagina:mat/chumbo-mudo|olha:charneca_dos_sinos', 'obra:2&essencia:som@penha_das_rosas'),
 'agua_de_ribeira': ('olha:brejo_do_ferro', 'mostra:inacio', 'fala:erorino|fala:zeno'),
 'os_que_subiram': ('mostra:lino|mostra:boskul|mostra:gilelina|mostra:felicia', 'olha:charneca_dos_sinos', 'mostra:isabel|papel:sacerdote@varzea_da_nevoa'),
 'linha_dos_lirios': ('olha:cripta_dos_miraves|olha:varzea_da_nevoa', 'mostra:tomasia|mostra:iraria', 'fim:fiandeira|pagina:reino/r_orvalia'),
 'guerra_de_barriga': ('olha:pedra_verde|lugar:pedra_verde', 'fala:louao|fala:domingas', 'mostra:isabel|fala:valada'),
 'mesma_noite': ('fim:mao-leve|pagina:chefe/mestre-ontem@habito', 'mostra:tome|mostra:simao', 'mostra:isabel|fim:mestre-ontem:aliar'),
 'grito': ('olha:penhascos_das_aguas', 'fala:nynena|fala:olimpia', 'pagina:nuc/serpe|mostra:nynena'),
 'primeira_neve': ('estacao:inverno&olha:penhascos_das_aguas', 'mostra:taskar|mostra:tarvok|mostra:helena', 'mostra:hurdum|fim:rescaldo:curar'),
}
TRAMAS['TEXTOS'] = {
 'ferro_que_falta': dict(
  verdade='um porco-do-mato comeu escória de uma forja onde se fundiu um núcleo às escondidas; a lasca ainda quer. A oficina é {OF}',
  suspeitas=(('coisa','escória','o que jogaram fora de uma oficina'), ('gente','vesanado','o homem que compra o metal'), ('bicho','bando','ladrão de estrada, com carroça')),
  p=('Sumiram as relhas, e depois as dobradiças do estábulo. O ferro novo da loja, ninguém tocou.', 'O esterco ainda está morno, e tem prego roído. Nenhuma pedra de minério: só come o que já passou por fogo.', 'O ferreiro vira a lasca na tenaz e não a devolve logo. "Isto não é escória. Isto ainda quer." Na palma, ela dá três puxões, e para.', 'Há três luas uma forja da rua de baixo acende de madrugada, sem encomenda na tábua.'),
  s=(None,None,'tres',None), virada='A lasca, pendurada num fio, aponta. Você a segue pela rua até uma porta que conhece.',
  sem_voce=('Batem no homem que compra metal, e não era ele. O bicho desce à praça e come a corrente do poço.', ('opina:vale_do_corvo:-1','preco:ferramenta:vale_do_corvo:1.3:60'))),
 'portas_no_papel': dict(
  verdade='Gilela penhorou as portas da capital para segurar a cadeira até o outono; Fausto guarda o papel para outro. Quando a Cláusula for lida, quem tem o papel tem a rua',
  suspeitas=(('coisa','clausula','uma dívida mais velha que as casas'), ('gente','fausto','Fausto quer ser senhorio'), ('gente','valada','os Astolan compram a cidade por dentro')),
  p=('Um marco de pedra foi enterrado de novo, dois palmos para dentro. A terra em volta é fresca.', 'Fausto não vende a casa vazia por preço nenhum. "Não é minha. Eu só guardo a chave de quem não quer aparecer."', 'O escriba passa o dedo no lacre e tira a mão. "Está morno. Está morno desde que chegou, e chegou na primavera."', 'Hilda tem um anel que não usa. Pergunta quanto pesa uma coroa derretida, e ri antes da resposta.'),
  s=(None,None,'lacre',None), virada='O papel não fala de casas. Fala de "quem tiver a cadeira no dia da leitura", e as portas são só a garantia.',
  sem_voce=('No outono leem um papel na praça. Doze famílias descobrem que moram de favor.', ('opina:vale_do_corvo:-1','desce:4'))),
 'setimo_sino': dict(
  verdade='seis portos afundaram o sétimo em 1141 para matar o fiador e a dívida; o sino de aviso foi embrulhado em chumbo mudo. O da Charneca toca porque foi enterrado sem ninguém dizer o nome dos mortos',
  suspeitas=(('coisa','marulho','um porto de que ninguém fala'), ('bicho','lobisomem','um lobisomem que mexe em sino'), ('gente','targo','o capitão de Penha esconde contrabando')),
  p=('O sino tocou duas vezes, e a terceira foi um uivo.', 'Conta os portos nos dedos, em voz alta, e para no sexto. Recomeça. "Seis. Sempre foram seis." O cordão do sal, que era do avô, tem sete nós de volta dupla, com a ponta escondida.', 'O martelo bate nisto, e não se ouve. É chapa velha: alguém a arrancou de um telhado, com prego e tudo.', 'Quando a peça canta, dois velhos no cais tiram o gorro ao mesmo tempo, e um deles diz um nome de lugar.'),
  s=(None,'no',None,None), virada='Não é um sino perdido. É um porto. E quem o afundou preside a mesa onde se pergunta por ele.',
  sem_voce=('Na noite das luzes, um barco sem lanterna sai para o mar com um velho dentro. Volta vazio, e o sino da Charneca passa a tocar três.', ('pista:os_que_subiram.1','acorda:2'))),
 'agua_de_ribeira': dict(
  verdade='uma grade de anões, posta depois de 980, tapava a nascente ruim. A mina nova de Ribeira puxou o ferro dela para vender. A Mãe-do-Brejo bebe o veneno antes da cidade; a febre vem quando ela falta',
  suspeitas=(('coisa','grade','alguma coisa que tiraram do fundo'), ('bicho','mae-do-brejo','a coisa do brejo estraga a água'), ('gente','erorino','o alquimista despeja o que não serve')),
  p=('A coisa do brejo não morde de manhã. E há febre na rua de baixo.', 'De madrugada ela bebe na nascente, até ficar tonta. Onde bebeu, a água fica limpa meia hora. A água é morna.', 'O ferreiro raspa a ferrugem. "Isto é grade, e é de anão. Repare no rebite: três e um vazio. Vendi umas iguais ao quilo, no ano passado. Vieram da mina."', 'No dia em que ela não veio beber, entraram onze com febre. Está anotado. Ninguém juntou as duas colunas.'),
  s=(None,'morna','tres',None), virada='A cidade vendeu a tampa do poço, e um bicho está bebendo no lugar dela.',
  sem_voce=('Matam a coisa do brejo, com festa. Na semana seguinte a febre sobe a rua.', ('passo:peste:+1','opina:ribeira_da_nevoa:-1'))),
 'os_que_subiram': dict(
  verdade='há uma geração, os velhos de Belogar subiram juntos à Charneca para fazer dormir o que dorme, com a cantiga da mãe dele. Restam poucos. A voz está falhando',
  suspeitas=(('coisa','cantiga','foram cantar para alguma coisa'), ('coisa','peste','a peste levou os velhos'), ('gente','sacerdotes','o santuário os mandou embora')),
  p=('Dois "mais velhos do lugar" que não têm quarenta anos. Perguntados, os dois mudam de assunto com a mesma frase.', 'Tem uma lista de nomes riscada na viga. Um deles é da casa de quem lhe pergunta. "Prometi que ninguém ia atrás."', 'Um círculo sem neve nem mato, e a pedra morna. Pegadas de gente descalça, em roda, muitas vezes por cima das mesmas.', 'É cantiga de ninar, diz quem a copiou. Mas não tem menino nela, e o compasso é de quem respira muito devagar.'),
  s=(None,'cantiga','morna','cantiga'), virada='São nove, de cento e tantos. Cantam por turnos. O mais velho pergunta se você trouxe alguém.',
  sem_voce=('Uma manhã, em quatro povoados, o mais velho não está na cama. A porta ficou aberta, e o pão, cortado.', ('some:lino:0','some:gilelina:0','acorda:-6'))),
 'linha_dos_lirios': dict(
  verdade='os lírios crescem por cima da raiz de uma torre que bebe magia: a Sétima, cavada em 715, fechada em 721, embaixo da Cripta. O que sobe dela são os mortos da f03',
  suspeitas=(('coisa','setima','alguma coisa cavada, em linha'), ('bicho','necromante','o necromante da Cripta planta-os'), ('gente','valedel','uma maldição dos enterrados ali')),
  p=('Flor opaca num campo onde nem vaga-lume acende. Terra de cemitério, dizem.', 'Vistos do alto, os campos fazem uma linha reta, e a linha entra na Cripta. A parede do fundo tem nove caixões e doze nomes.', 'Põe a mão no chão, que está morno, e a vela dela apaga. "Isto não é maldição. Isto é sede." O sal na soleira é novo todo ano, e ninguém sabe quem põe.', 'O mesmo zumbido, no outro lado do reino, debaixo de outra coisa que alguém teceu para o tapar.'),
  s=(None,None,'morna',None), virada='Não é uma cripta com uma fenda. É um poço, e puseram uma cripta em cima.',
  sem_voce=('Em Várzea, uma benzedeira desmaia no meio da cura. No dia seguinte, os mortos vêm sem que ninguém os chame.', ('passo:f03:+1','acorda:4'))),
 'guerra_de_barriga': dict(
  verdade='Valada já assinou: três sacas por mês, desde a seca. Quem empresta vende ferro aos dois lados. A guerra não é para ganhar a coroa: é a única coisa que a deixam comprar fiado',
  suspeitas=(('coisa','emprestimo','alguém paga esta guerra'), ('gente','valada','ela quer o pão dos outros'), ('gente','gilela','a capital faz a vila passar fome')),
  p=('A senhora que marcha é a da vila que não tem pão.', 'No celeiro de Pedra Verde há três sacas novas, contadas, num canto. Ninguém pode tocar. Há recruta comendo casca.', 'O mercador conta os sacos à noite, em voz baixa. "Entram três. Saem seis lanças. Ninguém compra lança aqui."', 'A assinatura é dela e a letra do resto não é. O lacre está morno, e ela não o deixa sobre a mesa: segura-o, como se fosse mão de gente.'),
  s=(None,None,None,'lacre'), virada='As lanças do inimigo e as da capital vieram na mesma carroça.',
  sem_voce=('A guerra chega ao último passo. Quem ganha herda o papel.', ('passo:f15:+1','desce:4'))),
 'mesma_noite': dict(
  verdade='Vale da Bruma acabou na noite em que alguém fugiu pela porta do poço e não a fechou (1134; a verdade é a da 13). Mestre Ontem parou no pátio para ajudar um moço com um embrulho a carregar o cavalo; por isso não chegou à filha. O moço tem a cara de Vesanado',
  suspeitas=(('gente','fugidos','alguém da vila fugiu, e deixou por onde entrar'), ('gente','mestre-ontem','o necromante matou a vila'), ('bicho','mortos','os mortos vieram do bosque')),
  p=('"Ontem à noite foi igual a anteontem", disse o saqueador, e riu, e parou de rir.', 'Na noite repetida, os de fora só entram depois da terceira badalada, e o portão continua fechado.', 'O embrulho que o moço amarra na sela é pesado para o tamanho, e o nó é de volta dupla, com a ponta escondida. O ferreiro olha o desenho: "Isso é avental de forja. E esse volume é um molde."', 'Vale da Bruma devia oito anos de sal. No livro, a dívida acaba no dia em que a vila acaba.'),
  s=(None,None,'no',None), virada='Você fica no pátio e vê passar, a um palmo, uma cara que conhece. Oitenta e cinco anos mais nova. Nem um dia mais nova.',
  sem_voce=('A noite já não cabe na ruína. Um pastor da estrada volta para casa três vezes na mesma hora.', ('passo:f03:+1','opina:varzea_da_nevoa:-1'))),
 'grito': dict(
  verdade='o par da Viúva morreu pela mão de Nynena, e o núcleo dele está na peça Rara dela. É público que Nynena a tem; ninguém somou. Ela também tem o Martelo do Lobo',
  suspeitas=(('gente','nynena','alguém leva o par dela na mão'), ('bicho','grifo','os grifos mataram o par'), ('coisa','ninho','roubaram-lhe os ovos')),
  p=('Grita ao pôr do sol, e fica ouvindo.', 'Há dois lugares gastos na pedra, lado a lado. Um tem musgo.', '"Ela ataca quando eu passo", diz, como quem fala do tempo. "Sempre a mim. Deve ser o cheiro."', 'Encostado à peça dela, o pôr do sol dá um puxão. A mão dela fecha sozinha. Ela nunca disse isso a ninguém.'),
  s=(None,None,None,None), virada='A Viúva não caça ninguém. Está respondendo a uma voz que sai do cinto de uma lenda.',
  sem_voce=('Um rival derruba a Viúva, e a taverna canta. Ao pôr do sol, a peça de Nynena ainda puxa, e ninguém responde.', ('laco:nynena:-2','passo:f13:+1'))),
 'primeira_neve': dict(
  verdade='o Rescaldo, filhote, viu a noite em que se forjou o Bordão. É a única testemunha viva fora de Grundar. Curado, diz uma frase, uma vez: "a mãe não estava morta quando a puseram no fogo"',
  suspeitas=(('coisa','testemunho','ele viu alguma coisa que os anões calam'), ('bicho','rescaldo','ele quer o ouro das forjas'), ('gente','taskar','os anões o mandaram para vigiar')),
  p=('Nenhum ferreiro da serra quer apagar a forja.', 'Há um baú aberto ao lado dele, com prata, e ele dorme de costas para o baú. Olha a bigorna. Respira no compasso de uma cantiga.', 'O anão dobra o papel sem o ler até o fim. "Esse não se mata. Esse também não se ouve."', 'Quando se bate no ferro frio, três e um vazio, ele acorda e recua até à parede.'),
  s=(None,'cantiga',None,'tres'), virada='Ele não tem medo do frio. Tem medo do martelo grande.',
  sem_voce=('Caçam-no por conta de um rei. Morreu sem dizer nada, e os anões mandaram flores, que é coisa que anão não faz.', ('acorda:10','passo:f13:+1'))),
}
TRAMAS['RUMOS'] = {
 'ferro_que_falta': [
  dict(k='baixo', tela='levar a lasca à oficina, a sós', pede='fim:come-ferro', cobra='calar: em duas semanas alguém pergunta, e qualquer resposta desgosta um lado', cedo='o dono confessa antes de você falar', faz=('laco:OF:+3','pagina:caso/lasca','indaga:guarda:OF:14'), rua='o bicho sumiu, e ninguém soube de quê', depois='o dono volta a fazê-lo em 119 dias, melhor, e lhe conta'),
  dict(k='praca', tela='mostrar a lasca na praça', pede='', cobra='a oficina de alguém fecha 28 dias', cedo='a guarda protege o homem que compra metal, e ele fica devendo', faz=('some:OF:28','opina:vale_do_corvo:+1','farpa:OF:segredo_solto','preco:ferramenta:vale_do_corvo:1.25:28'), rua='foi o ferreiro que contou', depois='os aprendizes da oficina passam à do rival'),
  dict(k='fica', tela='guardar a lasca', pede='fim:come-ferro', cobra='ela quer ferro: 1 de metal por semana', cedo='já sabe como a calar com sal', faz=('pagina:nuc/lasca','acorda:1','peso:metal=0:1:7:17'), rua='', depois='na próxima obra Épica dele, a lasca entra no fogo sozinha: a peça fecha com um defeito a mais e o sinal de fome')],
 'portas_no_papel': [
  dict(k='rasga', tela='mudar os marcos de volta, numa noite, com os donos', pede='fala:fausto', cobra='3 noites, e o cobrador fica sabendo do seu nome', cedo='Fausto abre a gaveta', faz=('tarefa:9','opina:vale_do_corvo:+2','desce:4'), rua='amanheceu tudo no lugar, e ninguém viu', depois='Gualter aparece em 28 dias e pergunta o preço de uma dobradiça'),
  dict(k='regencia', tela='dizer a Gilela que ela pode perder com honra', pede='fala:gilela&mostra:hilda', cobra='um voto: Valada conta contra', cedo='Hilda fala primeiro', faz=('laco:gilela:+3','laco:valada:-2','pagina:reino/r_hoje@cadeira'), rua='a senhora mandou calar os tambores', depois='abre a regência (12): a única saída limpa da dívida'),
  dict(k='compra', tela='comprar o papel de uma rua só', pede='mostra:isabel', cobra='160 de prata, a Fausto', cedo='pela metade', faz=('prata:eu:fausto:160','laco:fausto:+2','farpa:gilela:outro_lado'), rua='há uma rua que tem dono de martelo', depois='são sete famílias que lhe devem o teto; escolher o que pedir é a conta')],
 'setimo_sino': [
  dict(k='sino', tela='fundir o sino e tocá-lo em público', pede='obra:3&pagina:mat/bronze-da-maré', so_um='bronze', cobra='uma obra Épica sua, que fica no porto', cedo='o velho sineiro segura a corda', faz=('peca:3:penha_das_rosas','acorda:-3','pagina:reino/r_mares@sino'), rua='disseram mil e trezentos nomes, e amanheceu', depois='a Mesa dos portos se parte, e Quitânia ouve que há um fiador vivo'),
  dict(k='badalo', tela='gastar o bronze no badalo da Charneca', pede='fim:sineiro', so_um='bronze', cobra='o bronze, que só dá para uma vez; e o porto continua sem nome', cedo='o homem dorme na mesma noite', faz=('opina:souto_negro:+2','acorda:-1'), rua='a Charneca calou', depois='o velho do porto deixa de o procurar, sem se zangar'),
  dict(k='cala', tela='não contar', pede='', cobra='o segredo de um porto inteiro: em duas semanas alguém pergunta, e qualquer resposta desgosta um lado', cedo='', faz=('laco:targo:+2','indaga:zozzo:targo:14'), rua='', depois='a Lanterna passa a dever-lhe; e uma vez alguém morre por não saber')],
 'agua_de_ribeira': [
  dict(k='grade', tela='refazer a grade da nascente', pede='fim:mae-do-brejo:curar', cobra='a água sobe no nível de baixo da mina: por 28 dias, o metal sai 30% mais caro em Ribeira', cedo='Inácio devolve o ferro velho', faz=('preco:metal=0:ribeira_da_nevoa:1.3:28','opina:ribeira_da_nevoa:+1'), rua='a febre parou, e a mina também', depois='o ovo choca'),
  dict(k='mina', tela='contar à cidade o que ela vendeu', pede='mostra:inacio', cobra='alguém sai da cidade por 28 dias, e não é o culpado', cedo='as duas colunas do sacerdote calam a praça', faz=('some:erorino:28','laco:inacio:-2','opina:ribeira_da_nevoa:+2'), rua='comeram do dinheiro da tampa', depois='a cidade faz a grade ela mesma, mal; aguenta um ano'),
  dict(k='bolsa', tela='entregar o bicho ao alquimista', pede='fim:mae-do-brejo:matar', cobra='um bicho que não tinha culpa', cedo='', faz=('prata:erorino:eu:60','passo:peste:+1'), rua='o brejo está livre', depois='a febre sobe a rua; o remédio que Erorino vende é feito dela')],
 'os_que_subiram': [
  dict(k='sino', tela='pôr um sino no lugar das vozes', pede='obra:3&pagina:mat/bronze-da-maré', so_um='bronze', cobra='uma obra Épica sua, que fica lá em cima', cedo='ensinam-lhe o compasso inteiro', faz=('peca:3:charneca_dos_sinos','acorda:-10','opina:varzea_brava:+1','marca:6'), rua='voltaram três velhos, a pé, de mãos dadas', depois='três deles desceram para morrer em casa. O sino pede quem o puxe, toda noite. Alguém de Souto Negro se oferece'),
  dict(k='gente', tela='deixar que outros subam', pede='mostra:lino', cobra='Lino e Gilelina vão, e não voltam', cedo='vai um só', faz=('some:lino:0','some:gilelina:0','acorda:-6'), rua='saíram antes do sol, com farnel', depois='Dulce fica à porta; ela não o culpa, e é pior'),
  dict(k='chama', tela='trazê-los para baixo', pede='', cobra='o que dorme, dorme pior', cedo='', faz=('acorda:15','opina:castro_real:+1','opina:varzea_brava:+1'), rua='nove famílias puseram mais um prato', depois='a f13 anda um passo na mesma lua')],
 'linha_dos_lirios': [
  dict(k='sela', tela='fechar o poço como fecharam da outra vez', pede='mostra:iraria', cobra='6 de sal, da sua carga, e alguém que fica', cedo='basta quem já está lá embaixo', faz=('gasta:sal:6','passo:f03:-3','some:iraria:0','acorda:-2'), rua='o santuário de Várzea ficou com uma cadeira vazia', depois='o sal novo dura uma vida, se alguém o trocar todo ano'),
  dict(k='racha', tela='rachar a parede e deixar sair', pede='olha:cripta_dos_miraves', cobra='feitiço falha 1 em 6 em Várzea por 60 dias', cedo='a cidade é avisada', faz=('passo:f03:-2','acorda:8','torto:varzea_da_nevoa:60','pagina:reino/r_orvalia@torres'), rua='choveu para cima, dizem', depois='a do sul seca um pouco mais'),
  dict(k='carta', tela='avisar quem sabe consertar', pede='pagina:reino/r_orvalia', cobra='gente de fora entra em Várzea, e Várzea não gosta', cedo='vem um só, e desarmado', faz=('passo:f03:-3','opina:varzea_da_nevoa:-1'), rua='uns de roupa clara compraram o cemitério', depois='eles não vieram fechar: vieram ligá-la, e um reino ganha motivo para entrar')],
 'guerra_de_barriga': [
  dict(k='pao', tela='levar pão a Pedra Verde, sem papel', pede='lugar:pedra_verde', cobra='40 dias de comida, de algum celeiro com nome', cedo='Louão ajuda a juntar', faz=('comida:pedra_verde:40','passo:f15:-2','passo:f20:-1','laco:valada:+3'), rua='ela parou para comer', depois='o que emprestava procura outra vila'),
  dict(k='praca', tela='ler o papel na praça de Pedra Verde', pede='mostra:isabel', cobra='Valada cai, e a vila fica 91 dias sem ninguém', cedo='Domingas lê, e ninguém bate nela', faz=('passo:f15:-3','some:valada:91','opina:pedra_verde:-1','desce:3'), rua='leram o nome de cada um que ia à guerra, e o preço', depois='um bando nasce dos recrutas sem soldo'),
  dict(k='toma', tela='assinar no lugar dela', pede='fala:valada', cobra='a dívida passa a ser sua', cedo='uma saca a menos', faz=('passo:f15:-3','laco:valada:+3','no:gualter_mealheiro:90','desce:4'), rua='o ferreiro pagou a guerra dos outros', depois='é um nó de verdade (12, 7.2): a 7.4 cobra')],
 'mesma_noite': [
  dict(k='abre', tela='abrir a porta que nunca se abriu', pede='fim:mestre-ontem:curar', cobra='a única testemunha acaba com a noite', cedo='antes de acabar, a testemunha aponta o moço', faz=('passo:f03:-1','marca:3'), rua='a ruína está vazia; ouviram uma menina rir', depois='as duas casas de Ermida Verde que descendem de quem fugiu (13) ficam sabendo que ele esteve lá'),
  dict(k='fica', tela='deixar a noite como está, e voltar', pede='fim:mestre-ontem:aliar', cobra='uma noite por mês, e uma menina atrás da porta', cedo='', faz=('marca:3','acorda:1','peso:noite:1:28:13'), rua='', depois='ele responde a uma pergunta por estação. A primeira é sempre a errada')],
 'grito': [
  dict(k='conta', tela='dizer a Nynena o que ela leva', pede='mostra:nynena', cobra='6 blocos de bancada: a peça dela, você a cala com as próprias mãos', cedo='ela já desconfiava, e agradece', faz=('tarefa:6','laco:nynena:+3','acorda:-2'), rua='a lenda subiu a serra a pé, só para ouvir o pôr do sol', depois='ela oferece o Martelo do Lobo por uma obra Épica dele, sem prata: é a porta da quinta camada do fio'),
  dict(k='troca', tela='trocar com ela obra por martelo, e não dizer nada', pede='fala:nynena', cobra='uma obra Épica sua; e o que você calou', cedo='', faz=('peca:3:nynena:martelo','laco:nynena:+1'), rua='trocaram obra por martelo', depois='ela soma sozinha em 182 dias: farpa, de nível 165'),
  dict(k='trompa', tela='ensinar a serra a responder', pede='fim:viuva:curar', cobra='três tardes; e a verdade fica com você', cedo='uma tarde só', faz=('tarefa:3', 'opina:ribeira_do_lobo:+1'), rua='há duas vozes na serra', depois='dura enquanto a trompa for boa: um ano')],
 'primeira_neve': [
  dict(k='brasa', tela='refazer o fogo dele, com brasa de três forjas', pede='fim:rescaldo:curar', cobra='o inverno da serra: por 56 dias, a lenha sai metade mais cara em Pinhal do Ferro', cedo='Tomé dá a brasa sem perguntar', faz=('marca:5','acorda:-3','preco:lenha:pinhal_do_ferro:1.5:56'), rua='nevou, e uma chaminé da serra não apagou', depois='ele diz a frase, uma vez, e não a repete'),
  dict(k='reis', tela='dizer aos reis onde ele dorme', pede='', cobra='a mágoa de quem é da serra, e sabe quem apontou o caminho', cedo='', faz=('acorda:10','farpa:taskar:outro_lado','opina:vale_do_corvo:+1'), rua='os reis mandaram gente à serra, atrás de um fogo que não mordia ninguém', depois='um rei lhe deve. O fim do bicho quem o escreve é a luta de lá (área 3), não este rumo. a Fome da Serra acorda 60 dias mais cedo (03)')],
}
TRAMAS['JUNTA'] = {
 'lacre':   dict(frase='O mesmo lacre morno, em duas mesas que não se conhecem. Quem o pôs é um só.', abre='degrau:4'),
 'no':      dict(frase='O mesmo nó, na sela de um morto e no cordão de um vivo. Alguém amarra tudo do mesmo jeito, há muito tempo.', abre='degrau:4'),
 'tres':    dict(frase='Três e um vazio. O rebite, a lasca, o sino, o susto do bicho. Alguma coisa bate, e tudo o que é de ferro sabe o compasso.', abre='marca:4'),
 'cantiga': dict(frase='A cantiga não é para menino. É para uma coisa que respira devagar.', abre='pista:os_que_subiram.4'),
 'morna':   dict(frase='A água do brejo, a pedra da Charneca. O chão está quente por baixo, e não é de hoje.', abre='pagina:caso/serra'),
 'metal':   dict(frase='Três cidades, três compradores, e o peso escrito do mesmo jeito: em sacas de sal.', abre='degrau:3'),
}
TRAMAS['MARCA'] = {
 1: dict(nome='A mão que não é a sua', porta='obra:2', pistas=(('peça','marca:primeira','A marca é a do mestre. A peça é nova. Está na cinta de um homem que bate em mulher.',None), ('gente','fala:adelaide|mostra:tome','"É a sua mão", diz quem vê, "e não é. Falta-lhe a pressa."',None), ('rua','missao:entrega@castro_do_sal|fala:herarina','O estoque veio de um vendedor que não discute preço e nunca volta à mesma feira.',None)),
         virada='Alguém ainda assina com o nome do morto. E assina bem.', da='pagina:caso/marca', cobra='duvida:14'),
 2: dict(nome='O juro', porta='caso:*', pistas=(('papel','mostra:isabel|olha:vale_do_corvo','Por lua nova, da mesma casa, sai uma bolsa e não entra nada. A boca vai atada com nó de volta dupla, a ponta escondida.','no'), ('gente','fala:tarvok|fala:alba','"Ele ganha mais do que qualquer um aqui, e é o único que nunca tem prata."',None), ('rua','noticia:f19&frente:f19>1','O metal que ele compra não fica na cidade. Sai em saco de sal.','metal')),
         virada='Ele não enriquece com o nome. Paga por ele.', da='passo:f19:-1', cobra='sabem:4:+1'),
 3: dict(nome='Não é molde', porta='ouve:vesanado|caso:mesma_noite', pistas=(('bicho','pagina:esp/poça-espelho|caso:mesma_noite','Um moço de avental, com um embrulho debaixo do braço. O embrulho tem dentes de um lado só, e o nó é de volta dupla, com a ponta escondida.','no'), ('gente','ouve:vesanado','"Tentei fundir nela a vida inteira. Não pega. O metal corre para um lado, como se faltasse o resto." E depois, mais baixo: "a obra era minha, sabe? A do Lobo. Ele assinou."',None), ('matéria','obra:3','O verso do Martelo, na sua própria mão de ferreiro: há duas marcas. A de baixo foi lixada com cuidado por quem teve pena.',None)),
         virada='Os dentes não são para o metal. São para uma fechadura.', da='escolha:tomar|comprar|trocar|deixar', cobra='o outro passa a andar dobrado, até você escolher'),
 4: dict(nome='De quem você é filho', porta='toque:3', pistas=(('gente','lugar:batente','Ela pergunta de quem você é filho, e depois quem lhe ensinou. Espera a segunda resposta de pé.',None), ('peça','mostra:hurdum|mostra:taskar','Um velho vê o desenho do molde e fica branco. "Onde está a outra metade" não foi uma pergunta.',None), ('lugar','lugar:livro_de_pedra','Na parede, no ano do Lobo, há um nome raspado. A pedra em volta está lisa de tanto passarem a mão.',None)),
         virada='Em Grundar o seu nome abre a boca das pessoas, e a fecha.', da='caminho:terceiro', cobra='o seu nome vai para o Livro como sangue de quem levou a chave, e não sai mais; quem forja lá fala com você'),
 5: dict(nome='O que está atrás da porta', porta='item:matriz&fala:ulgrek', pistas=(('gente','fala:ulgrek','"Ela chama. Eu digo que não há ninguém. Ela chama."','tres'), ('bicho','caso:primeira_neve','"A mãe não estava morta quando a puseram no fogo."',None), ('lugar','fala:kreldia|lugar:candeia','A canção de ninar fala do homem que segurava a tenaz. Não diz que ele largou.','cantiga')),
         virada='Não há tesouro. Há uma bigorna, uma tenaz ainda no fogo morto, e uma confissão cortada na parede, à altura de quem escreve ajoelhado.', da='bigorna funda (a Mítica pode nascer aqui)', cobra='não dá para desouvir, e quem manda naquela casa não sabe que mente'),
 6: dict(nome='Quem ouve', porta='batida', pistas=(('lugar','lugar:ribeira_do_lobo','A serra treme no compasso da batida que você deu. Uma vez. Depois espera.','tres'), ('peça','essencia:fogo@ribeira_do_lobo','Toda peça com núcleo, naquela noite, virou-se para o mesmo lado.',None), ('gente','caso:os_que_subiram','"Ela cantava. Nós só copiamos."','cantiga')),
         virada='O que dorme não guarda ouro. Dorme abraçado ao que sobrou da mãe.', da='saber: a f13 deixa de ser "um dragão"', cobra='acorda:15'),
 7: dict(nome='Devolver, matar ou forjar de novo', porta='frente:f13>3|escolha', pistas=(('peça','item:bordao','O Bordão, perto dele, fica pesado de um lado.',None), ('matéria','pagina:liga/aço-de-trégua','Duas mãos que se odeiam, no mesmo ferro. Já se fez, uma vez.',None), ('gente','ouve:vesanado|morte:vesanado','O que ele queria era um nome na peça. O dele. Só isso, e cento e setenta anos não chegaram para pedir.',None)),
         virada='', da='FINS_MARCA', cobra=''),
}
TRAMAS['FINS_MARCA'] = {
 'devolver': dict(pede='o Bordão, levado à boca do covil e largado', da='a serra dorme de verdade (f13 barrada, acorda = 0); passagem livre nos Penhascos e em Grundar para você e os seus, para sempre', tira='o mundo perde uma Mítica; Grundar perde a vergonha e o orgulho juntos; quem tinha o Bordão é inimigo'),
 'matar':    dict(pede='a Fome da Serra morta (a luta mais alta do jogo)', da='o maior núcleo que há, e o seu nome na crônica', tira='nenhum bicho grande volta a pedir nada a gente: os fins curar e aliar ficam fechados por dez anos; e o núcleo quer a mãe'),
 'forjar':   dict(pede='o aço de trégua, a bigorna funda, e OUTRA mão na obra: Vesanado, se vive e se vocês se falaram; senão, quem odeia você', da='a peça que não manda: fincada diante dele, os dois param e ouvem. Dois nomes assinados, lado a lado', tira='o voto da lâmina: a obra não pode levar só a sua marca. A mão penhorada do outro volta por uma noite, e os anos também: ele acaba velho, de manhã, contente'),
}
TRAMAS['QUEM_PAGA'] = {
 1: dict(quem='sorte', de='aventureiro ou ladino vivo de Vale do Corvo, sem guilda ou da Mesa do Corvo Branco, nível 15 a 45, sem laço bom com o jogador; sem ninguém assim, o degrau fica vazio até aparecer', paga=6, alavanca='alma', leva='voz'),
 2: dict(quem=('vesanado','lesoril','iria'), frente={'vesanado':'f19','lesoril':'f14','iria':'f16'}, paga=20, leva='mesa',
         vira={'vesanado':'tirar-lhe o juro de uma lua, ou dizer em voz alta que a obra era dele', 'lesoril':'ela não quer o que a peça prende solto: quer ver quem está lá dentro. É a mesma cara de um retrato que traz há duzentos anos', 'iria':'é Matos, como Ferroem. Eulália sabe de que ramo. A vingança é herdada, e ela está cansada dela'}),
 3: dict(quem='nororado', paga=60, leva='livro', faz='o metal desce em saco de sal para a Ponte do Fiado, na lua nova', cai={'expôs':'mostrar o sal de fora: Nicolau, o irmão, tem sal grosso de mar na bota', 'virou':'dizer que a veia secou, e que ele sabe; e ficar calado', 'quitou':'dois invernos de sal'}),
 4: dict(quem='gualter_mealheiro', paga=0, leva='?', nasce='com a área 12; até lá só se ouve falar: "um homem que sabe o dia dos anos dos meus filhos"', cai={'matou':'vem outro igual, mais novo, com a mesma frase', 'virou':'a conta mais velha do livro é dele: deve o próprio nome desde que nasceu'}),
 5: dict(quem='selo', paga=0, leva=None, diz='ver tronco §4: quer deixar de ser peça. Não aceita "sempre". Para se alguém escrever "quite" no cordão dele. Solto, quebra Quitânia, e a fome entra no lugar da dívida'),
}
TRAMAS['OFERTA'] = [
 dict(degrau=3, obra='doze grades de janela, com o trinco do lado de fora', paga=120, cat=1, fim='são para a casa de quem não pagou: 60 dias depois, uma família do lugar dele dorme atrás delas'),
 dict(degrau=4, obra='um fecho de livro, Raro, "que só abra para quem assinou"', paga=400, cat=2, fim='fecha o livro de 949: a cópia do juiz deixa de valer, e a regência fica um passo mais longe'),
 dict(degrau=4, obra='uma tenaz comprida, para segurar uma coisa que não se pode tocar', paga=900, cat=3, fim='é para o que assina. Quem a fez pode, uma vez, abri-la'),
]
TRAMAS['PAGINAS'] = {
 'caso/lasca': 'A lasca de escória ainda puxa. Voltou para a oficina de onde saiu, e ninguém falou nisso.',
 'nuc/lasca': 'Uma lasca de escória que não ficou quieta. Quer ferro: 1 de metal por semana, e aceita sal quando não há.',
 'caso/serra': 'O chão está quente por baixo, em lugares que não se conhecem. Não é de hoje.',
 'caso/marca': 'A mão que imita a do Martelo do Lobo tem um jeito: falta-lhe a pressa. Agora você a reconhece em qualquer peça.',
 'reino/r_hoje@cadeira': 'A cadeira de Belogar pode passar com honra: há um jeito de perder que não é derrota.',
 'reino/r_mares@sino': 'Eram sete os portos. O sino disse o nome do que falta.',
 'reino/r_orvalia@torres': 'Debaixo da Cripta há uma torre cavada, e ela bebe magia. Há outra no sul.',
}
TRAMAS['ITENS'] = {'bordao': 'i0655', 'martelo': 'i0654'}
TRAMAS['ANTES'] = {'no:gualter_mealheiro': 'valada'}
TRAMAS['FALA_METAL'] = (('varzea_da_nevoa', ('teodoro', 'prisca')), ('ribeira_da_nevoa', ('estela', 'inacio')))
TRAMAS['METAL'] = ('Em Várzea também houve quem comprasse todo o metal da praça, sem regatear. O peso vinha escrito em sacas de sal.', 'Em Ribeira, no ano da mina, o comprador pesou o ferro em sacas de sal, e ninguém achou estranho.',
                   'No Vale, o metal que um homem compra sai em saco de sal, de noite.')
TRAMAS['METAL_NOMES'] = 'Os três compradores: Lesoril, em Várzea; Iria, em Ribeira; e o homem que compra metal no Vale do Corvo.'
TRAMAS['FONTE_MARCA'] = {'herarina': ('2.3', '3.3'), 'falsario': ('2.1', '3.3'), 'mao-leve': ('3.1', '2.1'), 'sucata': ('3.3', '2.3')}
TRAMAS['FINS_PEDE'] = {'devolver': 'item:bordao', 'matar': 'fim:fome-da-serra:matar|dragao:covil_dos_sinos_3', 'forjar': 'pagina:liga/aço-de-trégua&batida'}
TRAMAS['MARCA_SEM'] = {3: ('vesanado', 'f19', 'olha:vale_do_corvo')}
TRAMAS['MARCA_PAPEIS'] = dict(inimigo='vesanado', frente='f19', serra='f13', reino='r_grundar', compra='vesanado', opcoes={'a': ('sangue:vesanado', ()), 'b': ('', ('prata:eu:vesanado:400',)), 'c': ('', ('barra:f19',)), 'd': ('', ('laco:vesanado:+3',))})
TRAMAS['PISTA_MISSAO'] = 'quem pediu conhece alguém que viu aquilo de perto'
TRAMAS['OFERTA_JUNTO'] = 'lacre'      # quem já juntou este detalhe lê o contrato sem escriba

# ---------- TRAMAS: as missões (área 15, parte 1)
TRAMAS['ENTRADA'] = {
    'm0233': ('boca_de_outro', None, 'josefa', 0),
    'm0229': ('hora_escondida', 'mora_ali', None, 0),
    'm0228': ('ferro_que_conta', 'ouvido_na_porta', 'bilita', 0),
    'm0231': ('fera_de_casa', None, 'lino', 0),
}
TRAMAS['TEXTO_PROPRIO'] = {
    'm0233': {'diz': '"Berço, sim. Fica melhor feito em casa. Para quem? Para quem nascer."', 'rua': 'Tisso não tem mais ninguém em casa desde Moninho', 'mao': 'a medida que ele deu é de berço que caiba atrás de um balcão, e não num quarto'},
    'm0229': {'diz': '"Seis de prata é o que há. E antes da lua cheia, se puder."', 'rua': 'o capitão mandou contar os degraus da cripta duas vezes, e não disse o número a ninguém', 'mao': 'o ar ali não sobe: desce'},
    'm0228': {'diz': '"Já não é de ninguém daqui. Só entregue na mão dela."', 'rua': 'ninguém em Várzea Brava viu Constança noiva, e em Ponte da Cruz ninguém viu Bilita de visita', 'mao': 'por dentro do aro há um sinal gravado que não é de noivo: é número de folha, e está morno', 'v': 'não é joia, é aviso: quem o recebe sabe o que tem de queimar', 'ou': 'o número de dentro vale dinheiro para alguém, e Constança quer ver-se livre dele', 'vence': 'Constança manda o anel por outra mão, e ele chega', 'x': {'oficio': {'n': 'raspar o número de dentro'}, 'dono': {'n': 'devolver a Constança', 'coisa': 'de', 'de': 4, 'suj': 0, 'conta': None}, 'fica': {'n': 'ficar com ele, e derretê-lo', 'rende': ('metal:0', 1)}}},
    'm0231': {'diz': '"É uma cobra como as outras. Só não a traga para dentro de casa."', 'rua': 'o remédio daquela casa sempre veio de uma cobra viva, e nunca faltou', 'mao': 'ela não arma o bote: levanta a cabeça e espera, como quem espera comida'},
}
TRAMAS['AGENDA'] = {
    432: ('gente', 'tibalde'),
    434: ('tenta', 'constanca'),
    437: ('tenta', 'eulalia'),
    440: ('vence', 'os dois pedidos'),
    441: ('livre', 'reescrito'),
    443: ('gente', 'ludovina'),
    445: ('janela', 'oficina'),
    446: ('caso', 'guerra_de_barriga'),
    453: ('queda', 'mundo'),
    486: ('caso', 'ferro_que_falta'),
    547: ('caso', 'portas_no_papel'),
    638: ('caso', 'primeira_neve'),
}
TRAMAS['AGENDA_FIXA'] = (434, 437, 440, 445)
TRAMAS['TENTA'] = {'constanca': 'um homem educado, de luva, que não passa da soleira, oferece 20 de prata só para ver a caixa por fora', 'eulalia': 'alguém do sangue dela pergunta, preocupado de verdade, para quem ela anda escrevendo'}
TRAMAS['JANELA'] = 'Alguém parou diante da oficina que você aluga e mediu a janela com a mão, de luva, sem entrar'
TRAMAS['GENTE_NOVA'] = {
    'tibalde': dict(nome='Tibalde', nivel=12, idade=44, papel='guarda', lugar='vale_do_corvo', sobre='guarda dispensado: a perna fechou torta, e a casa não paga quem não corre', marca={'sequela': {'pernas': {'d': 380, 'arrimo': None}}}),
    'ludovina': dict(nome='Ludovina', nivel=6, idade=29, papel='lavrador', lugar='capital', sobre='presa na capital por dívida que assinou sem ler', marca={'detido': {'r': 'r_hoje', 'por': 'dívida', 'g': 1}}, dias=28),
}
TRAMAS['LETRA'] = dict(em=('fiador', 'carta_que_prende', 'bolsa_alheia'), chance=1 / 3, conta='tramas/g', max=3, sinal='A letra do papel fecha o g por baixo, como quem dá um nó.')
# ---- as quedas (quedas.py)
TRAMAS['NAO_CONTA'] = {   # a coluna "?" da COMPANHIA: (o defeito, as três pistas)
 'selador':  ('o selo que o pôs ali era dele mesmo, e quem encomendou paga para ele ficar preso: solto, morre em 28 dias', ('come bem demais para preso pobre', 'o carcereiro não o revista', 'pergunta sempre quem mais entrou hoje')),
 'desertor': ('não desertou: saiu com ordem de ver quem ajuda desertor. Dito a ele o nome de um amigo, esse amigo é preso em 14 dias', ('as botas são novas', 'dorme na hora certa da troca', 'sabe a patrulha de amanhã, não a de ontem')),
 'devedora': ('o irmão morreu, e ela paga a dívida de um morto para ninguém ir perguntar como. Os 20 de prata vão ao dono do papel', ('não diz o nome do irmão duas vezes igual', 'o papel é dobrado de um jeito que ninguém dobra ali', 'o lacre, na mão dela, está morno')),
 'barbeiro': ('cortou o senhor errado por ordem de alguém da casa; se sair, é procurado pelos dois lados, e quem o ajudou também', ('sabe o quarto por dentro', 'pergunta se o senhor ainda manca', 'não quer fiador')),
 'velho':    ('é um dos que subiram à Charneca dos Sinos e voltou. Pediu para ser preso: dentro da pedra ele não ouve', ('canta a mesma nota e para no mesmo lugar', 'não aceita a janela', 'onze anos preso, e o livro da cela não tem a entrada')),
 'calada':   ('é gente do lado de quem procura o ferreiro. O favor é real e é avaliação: ela conta o que ele fez quando não tinha nada', ('não toca na comida até você tocar', 'as mãos têm calo de martelo', 'sai um dia antes, pela porta da frente')),
}
TRAMAS['CAPTOR_OCULTO'] = dict(depois_de='caso:*', chance=(1, 4), por=('bando', 'culto'), sinais=('não tomam a peça das mãos', 'pedem que ele forje diante deles', 'contam as marteladas'))

# (variedade) área 9, parte 2: o que o fundo da meia mostra (09_SO_O_MESTRE §7)
PASSIVAS_RENDA = dict(fundo={6: 'o mineiro traz uma pedra que não conhece; ele jura que há mais dela ali', 10: 'do outro lado da parede há um corredor cortado por gente, alto demais para anão'})
