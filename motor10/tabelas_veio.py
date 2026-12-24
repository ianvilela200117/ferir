#!/usr/bin/env python3
# MOTOR 10 — AS TABELAS DO VEIO DA ÚNICA (a equipe; projeto/etapa_310/DESENHO_EQUIPE.md, seção 6). "Cada classe também deve ter habilidades especiais, habilidades únicas" (o pedido do jogador)
"""Os números do veio, e só eles: o que cada veio muda, o que é preço, o que é efeito e como cada efeito cresce ou encolhe um quarto. Quem usa é o veio.py.

A ideia em uma linha: a habilidade única de uma classe era igual em todo mundo que tem a classe; agora ela nasce num VEIO, e o mesmo Quebra-Dedo é um em quem bate fundo, outro em quem repete,
outro em quem o faz sem pensar.

O número da habilidade continua morando em dados/unicas/*.json, por degrau; aqui não se repete número dela. Cada chave do vocabulário (tabelas_unicas.VOC) está em UM grupo daqui (a prova
VE2 confere): chave nova no catálogo sem lugar nesta tabela faz a prova falhar, e não um veio que cala."""

VEIOS = ('fundo', 'largo', 'leve')                           # os três; sem veio é o COMUM ('comum'): a regra de sempre, a de todo o resto do mundo
COMUM = 'comum'
NOME = {'fundo': 'FUNDO', 'largo': 'LARGO', 'leve': 'LEVE', 'comum': 'COMO TODO MUNDO'}
DIZ = {'fundo': 'vale um degrau acima (na Plena, passa dela) e custa o dobro', 'largo': 'um uso a mais, e a vez a mais custa o dobro e 1 de cansaço', 'leve': 'metade do preço e sem gastar ação, mas vale um degrau abaixo (na Recebida, três quartos)', 'comum': 'a regra de sempre'}
NASCE = {'fundo': 'mais forte (já nasce com os números do degrau de cima), pelo dobro do preço; na luta, o deixa exposto até o fim da rodada (o Convite: −6 na Defesa); fora dela, 1 de cansaço', 'largo': 'um uso a mais; a vez a mais custa o dobro e 1 de cansaço',
         'leve': 'metade do preço e sem gastar ação, com três quartos da força', 'comum': 'a regra de sempre'}      # os mesmos, ditos a quem ainda vai nascer (a sexta pergunta da criação)
PORQUE = {'cresce': 'o número dela não cresce', 'teto': 'mais do que isso passaria do teto da casa', 'conta': 'ela não se conta por vezes', 'segunda': 'a segunda vez nunca viria', 'mato': 'o mato não dá em dobro no mesmo dia',
          'preco': 'o preço dela não se parte', 'perder': 'ela não teria o que perder em troca', 'graca': 'pela metade do preço e sem ação, sairia de graça', 'sozinha': 'ali ela vale sem se pagar', 'nada': 'ali ela não se usa'}      # por que um veio não serve a uma habilidade
LETRA = {'a': 'fundo', 'b': 'largo', 'c': 'leve', 'd': 'comum'}      # as respostas da sexta pergunta da criação

# ---------- OS TRÊS NÚMEROS ----------
MAIS_FUNDO = 1.25           # o FUNDO na Plena (e onde o degrau de cima não muda nada): um quarto a mais no efeito
FUNDO_LUTA = (1.25, 1.5)    # na luta, onde o fôlego em dobro e a guarda aberta custam caro: o degrau de cima e MAIS um quarto; na Plena (e onde o de cima não muda nada), metade a mais.
                            # (medido, as 132 únicas de luta, 60 duelos por casa: com os números do degrau de cima e só, o FUNDO ficava de 5 a 6 pontos ABAIXO da de todo mundo: uma escolha que era um castigo)
MENOS_LEVE = 0.75           # o LEVE na Recebida, que não tem degrau abaixo: três quartos do efeito
PRECO_FUNDO = 2             # o preço em pontos, em dobro
PRECO_MINIMO = 2            # e nunca menos que isto; a que não tem preço em pontos paga isto de fôlego, na luta
PRECO_LEVE = 0.5            # metade (o quebrado é a favor dele: 1 vira nada; a matéria de uma unidade não se parte)
EXPOE = 1                   # as rodadas do exposto de quem usou a FUNDA: 1 é o que resta da rodada de agora (tabelas_efeitos.EXPOSTO: +50% no dano que leva). Começa quando o turno acaba, e não no golpe que ela responde.
# O PREÇO DESTA É A GUARDA ABERTA, e a FUNDA a abre em dobro (−6 na Defesa, e não −3) no lugar do fôlego e do exposto: o Convite chama o golpe, e exposto ele levaria metade a mais justamente no golpe que pediu
# (medida em 300 duelos, com os 2 de fôlego e o exposto: −6,1 na Recebida e −3,8 na Plena; assim, +5,9 e +9,9; a de todo mundo, nos mesmos dados, +2,9 e +1,6)
GUARDA_DOBRA = {'convite'}
GUARDA_DOBRA_DIZ = 'sem ficar exposto por cima: a guarda aberta em dobro já é o preço'
                            # (medido: até o fim da rodada seguinte custava 5 pontos, até o turno seguinte dele 3 ou 4, o resto da rodada 1 ou 2, e a FUNDA empata com a de todo mundo)
EXPOSTO_CURTO = 'depois fica exposto (+50% no dano que leva)'      # o mesmo, na linha das ORDENS DE AGORA (a tela do celular corta o preço em CABE_PRECO letras: o leitura._linha)
CABE_PRECO = 110
FOLEGO_DENTRO, FOLEGO_ALEM, FOLEGO_SO = ' (ou o do golpe, se for mais)', ' além do tiro', 'o fôlego do golpe'      # na única que é ela o golpe da arma sai o MAIOR entre o fôlego da arma e o dela (unica_luta.fol_do_golpe); nas ORDENS DE AGORA a linha diz a conta feita
CABE_VEIO, CABE_FAZ = 40, 24          # e o que a ordem faz: os números do veio têm lugar para pelo menos estas letras, e o texto dela, para estas
CANSA_FUNDO = 1             # fora da luta, a FUNDA cansa isto a mais
USO_LARGO = 1               # o LARGO: tantos usos a mais na janela
PRECO_LARGO = 2             # e a vez a mais custa em dobro
CANSA_LARGO = 1             # e isto de cansaço
GUARDA = 10                 # o degrau guardado numa obra, numa saída, numa peça: o degrau + 10 no FUNDO, + 20 no LARGO, + 30 no LEVE: quem o lê é o unica_oficio._num
COD = {'fundo': 1, 'largo': 2, 'leve': 3}

# ---------- O QUE É PREÇO ----------
# os PONTOS: o FUNDO e a vez a mais do LARGO os dobram, o LEVE os corta pela metade. Negativo é o que sai (a prata, o PV, o fio): o sinal fica
PONTOS = ('folego_custa', 'folego_cada', 'mana_custa', 'pv', 'pv_pct_fim', 'pv_se_cai', 'prata', 'durabilidade', 'cansaco', 'cansaco_se_acaba_antes', 'sono', 'fome', 'divida')
MATERIA = 'materia_custa'
# o resto do preço é o do DEGRAU DELE, sem dobrar nem cortar: o tempo não se parte (o bloco é da obra, da estrada, da noite), a palavra quebrada vale o mesmo em qualquer veio, e o que se paga uma vez na vida também
DO_DEGRAU = ('acao', 'reacao', 'blocos', 'blocos_mais', 'vigor', 'anos_de_vida', 'acoes_depois', 'voce_preso', 'sanha_gasta', 'sanha_min', 'preco_vezes', 'opiniao_falha', 'opiniao_se_quebra', 'opiniao_se_percebe',
             'dias_perde', 'exposto_se_quebra', 'medo_se_cai', 'gasta_dur_propria', 'divida_no_terceiro', 'pv_dias', 'mana_entra', 'essencia_vezes', 'anda_menos_eu')
# a JANELA (quantas vezes, de quanto em quanto): a do degrau dele em todo veio, e só o LARGO a abre
JANELA = ('usos', 'por', 'a_cada_dias', 'descanso_dias', 'uma_por_rodada', 'troca_dias', 'presas')

# ---------- O QUE É EFEITO, E COMO ELE MUDA UM QUARTO ----------
# Só nas pontas (a Plena do FUNDO, a Recebida do LEVE) o número é calculado: no resto do caminho o veio lê o degrau vizinho, inteiro, como está no catálogo.
# VEZES: mais é melhor, e o número se multiplica. O número com sinal contrário ao bom é castigo dele mesmo (o −2 no acerto do Quebra-Dedo) e não muda
VEZES = set("""
abre adianta ate_prata blocos_noite chance coisas coleta_mais coleta_vezes compra_menos conserto_por_bloco dano_maldito dias dias_menos dias_perdidos doses_mais dura_blocos encurta escondido grupo lances males
materia_mais materia_volta pecas_comuns perguntas preco presos prumo rastro rende repouso_de_pe repouso_ermo resiste resposta_inteira salas soma_parte trechos unidades vantagens
acerto acerto1 cada_um_vale coragem cura_pct cura_vale defesa fecha_filete firmeza pecas pessoas pv_teto reduz_feitico repouso_dias resist soma turnos verdades opiniao
acerto_bicho acerto_depois acerto_do_aliado acerto_por_conta afasta alvos amigo_mais anda atordoa bicho_vira blocos_de_estudo casas cobertura conjuracao cura_do_dano cura_por_rodada cura_teto dano_por_conta
dano_quem_passa dano_raio dano_teto defesa_contra defesa_de_longe defesa_do_aliado defesa_por_conta defesa_teto derruba devolve devolve_mana erra_vizinho filete_mais filete_menos folego folego_por_golpe folego_tira
folego_tira_por_turno fome_limiar golpe_livre levanta_pct linha mana mana_a_mais mana_menos mana_tira medo_desce morte_mais paga passa_estados pecas_dormem prende protecao puxa pv_abaixo pv_abaixo_eu quebra recua reduz
sangra_se_ataca segundo_alvo silencia teto_do_pv_por_rodada tira_estados vale_por_homens veneno_recua
""".split())
# o mesmo, no que se TIRA DO OUTRO (ou do azar): o número é negativo no catálogo, e o bom é ficar mais negativo. Positivo é castigo dele mesmo (o encontro que o grito da raiz chama) e não muda
DO_OUTRO = set("""acerto_alvo acerto_alvo_por_conta acerto_malditos acerto_fora coragem_alvo dano_alvo defesa_alvo durabilidade_alvo firmeza_alvo protecao_alvo encontro rastro_de_quem_segue cansaco_por_bloco""".split())
DOS_DOIS = {'acerto_teto'}                                  # com o sinal que tiver: o teto do que se soma a ele, ou do que se tira do outro
# ACIMA DE UM: o golpe, a poção, a paga: o que muda é o que passa de 1 (1,20 no FUNDO é 1,25). Abaixo de 1 é o golpe fraco que a única dá, e aí se multiplica inteiro
SOBRE_UM = {'dano', 'vezes', 'veneno_vezes', 'paga_pct'}
# MENOS É MELHOR: a pena que sobra, a parte que cai nele. Encolhe no FUNDO, cresce no LEVE (até 1: nunca pior que não ter)
MENOS_E_MELHOR = {'divide', 'escuro_pena', 'pena_da_ferida', 'paga_depois', 'fogo_nele', 'mana_em_pv', 'durabilidade_vezes', 'queda_dano', 'reconhecem_em_10'}
# PASSOS: o número contra o qual se rola, e o dado virado: não se multiplica, anda. (chave: quanto no FUNDO; o LEVE anda o mesmo para trás)
PASSOS = {'cd': 2, 'medo': 2, 'rende_cd': 2, 'critico_em': -1, 'vale_ate': 2, 'entra_valendo_ate': 2, 'guarda_de': -1, 'grave_dias': -1, 'juro': -0.05, 'doses_que_entram': -1, 'ate_do_valor': 0.05}
# AO CONTRÁRIO: nestas, o mesmo número aponta para o outro lado: o teste é DELE (menos é mais fácil), a chance é a do azar, os dias são a espera, a parte do dano que ele toma do aliado é o bem que faz, e o acerto a menos é dele, contra quem não é a presa
AO_CONTRARIO = {('promessa_de_estrada', 'cd'), ('pele_pedida', 'cd'), ('fala_no_adro', 'cd'), ('assinado_em_sangue', 'chance'), ('come_do_chao', 'chance'), ('nome_fica', 'dias'), ('ferida_repartida', 'divide'), ('minha_conta', 'divide'), ('presa_jurada', 'acerto_fora'), ('firmeza_mestre', 'cd')}
FILETES = {'sangra', 'queima'}                               # [a fração do golpe, as rodadas]: muda a fração
DADO = {'dado'}                                              # '1d6': o dado de cima (d8), o de baixo (d4)
DADOS = (2, 3, 4, 6, 8, 10, 12)
DENTRO = {'opcoes', 'quem_bate'}                             # números dentro de números: a mesma conta, lá dentro
# FICA: sim ou não, texto, forma. O veio não mexe nas pontas (no meio do caminho vem com o degrau vizinho, como tudo)
FICA = set("""
a_qualquer_distancia ajudantes ajuste_feito atributo_processo blocos_menos blocos_menos_cada cara_fica categoria_acima chance_de cinco_por_uma_acima culpa_outro dado_fixo deixa divida_compra doenca_dois_dados doses_min
doses_que_saem efeito_dito efeitos_cheios efeitos_mais efeitos_no_teto encomenda encomenda_estacao escolhe_distancia escolhe_efeito escolhe_especie fagulha falha_no_remendo falhou fama_recusa ferida_fora fica_melhor
gasta_menos guarda_armadilha guarda_molde inofensivo_aos_outros lances_vezes lastro le_limite maldicao_recua mana_sai materia_da_coroa materia_menos nao_lembra nao_visto no_lugar_vale noticia_estradas nucleo_vale
nucleo_volta obra_prima onde opiniao_zero paciencia_sem_blocos paga_em_cansaco parte parte_nua pedido_ate pedido_degrau_menos pedra_dias perigo perigo_na_luva prazo_dias racha_por raro_sem_treino rastro_dia
recusa_livre responde retoque_dias revista_acha_com roubo_por_dia sai_por_ela saida_no_mapa sem_cansaco sem_dono sem_essencia_ate sem_explodir sem_fartura sem_fogo sem_fome sem_gosto sem_marca sem_oficina separa
serve_casa_toda serve_no_pedagio silenciosa so_sem_ajudante sobe surpresa surpreso tecnica_do_outro tempera tira_enjoo vale_na_barra vantagem ve_dado vinte_vale_dois viu volta_ao_dono
anula_um ate categoria_teto conta_benta familia favores golpes grau_mais grau_max grave_vira_leve guarda ignora_cobertura le muda_dias nao_o_golpeia rola_de_novo sem_reacao sem_surpresa solturas_mais teste vale_para
acoes_mais aliado_nao_atrapalha amolece anda_menos anula apaga_fogo atravessa blocos_vezes cai cai_a_bolsa cai_vivo cala chao_arde conta conta_encantada corte_pv costas de_dia de_pe degrau_menos derruba_na_conta desarma
dorme dura escuro espera espera_dias exposto fecha_veneno larga_arma leva_aliado levanta maldito_sempre manda medo_ate nao_ergue nao_se_esconde paga_rito para pavor_dois_dados pecas_min pega pega_os_seus
perde_canalizado por_tema pula punho_vale pv_custa_alvo pv_de quebra_vira_acuado recolhe_livre rodada seca_dias sem_atar sem_deslocar sem_escudo sem_flanco sem_folego sem_golpe_livre seu_passo sintonia_simples
so_perde_acao solta_depois sozinho_vale tambem_leve tira_acao troca_livre turnos_no_mato vira_alvo volta_fujao
""".split())
# as chaves que só as PASSIVAS têm (a passiva não tem veio: vale sempre, não se paga e não se repete)
DAS_PASSIVAS = set("""a_cada_usos acerto_livre couro cura_a_mais dias_vezes doses_a_mais falhou_nao_ofende_por feiticos fora forca fresta longe lugares marca_mae_estacao passa_ao_largo pedagio pontos prumo_se_grau2
pv_por_ponto recargas remate_solto resiste_apagar saidas sente volta_sem_pagar_dias""".split())
SEM_FIM = 99                                                 # "até o fim da luta", "a qualquer distância", "todos": não cresce nem encolhe
TETO = {'dano': 1.4, 'chance': 0.9, 'reduz': 0.9, 'reduz_feitico': 0.9, 'quebra': 0.67, 'materia_volta': 0.8, 'resiste': 0.9, 'levanta_pct': 0.95, 'segundo_alvo': 1.0, 'cada_um_vale': 1.0, 'repouso_de_pe': 1.0, 'repouso_ermo': 1.0,
        'devolve': 1.0, 'devolve_mana': 0.6, 'adianta': 1.0, 'pv_teto': 0.4, 'encontro': 0.75, 'protecao_alvo': 0.6, 'golpe_livre': 1.4, 'pv_abaixo': 0.8, 'pv_abaixo_eu': 0.8, 'dano_teto': 0.4, 'coleta_vezes': 1.0,
        'cura_do_dano': 1.0, 'cura_pct': 0.5, 'sangra_se_ataca': 0.9, 'dano_quem_passa': 0.9, 'dano_raio': 1.6, 'vezes': 2.4, 'cura_vale': 2.5, 'atordoa': 18, 'derruba': 18, 'acerto_teto': 10, 'defesa_teto': 10,
        **dict.fromkeys(('acerto', 'acerto1', 'acerto_alvo', 'acerto_bicho', 'acerto_depois', 'acerto_do_aliado', 'acerto_fora', 'acerto_malditos', 'amigo_mais', 'cobertura', 'conjuracao', 'coragem', 'coragem_alvo', 'defesa', 'defesa_alvo',
                         'defesa_contra', 'defesa_de_longe', 'defesa_do_aliado', 'firmeza', 'firmeza_alvo'), 8), 'resist': 12}      # o tamanho (sem o sinal) que o FUNDO não passa (o número fixo para nos 8, a lei da casa); o que já passa disto no catálogo fica como está

# ---------- AS EXCEÇÕES, uma a uma (a chave é a da habilidade, sem o remate do trio) ----------
# o LEVE não desce disto: com um a menos ela não teria em quem valer (repartir a ferida com ninguém, a correia que amarra um só)
MINIMO = {('ferida_repartida', 'pessoas'): 2, ('chao_calado', 'pessoas'): 2, ('correia_cintura', 'pessoas'): 2, ('meia_dose', 'pessoas'): 2, ('decalque', 'alvos'): 2,
          ('salto_da_vara', 'casas'): 2, ('ponta_garganta', 'casas'): 2, ('raio_na_vara', 'casas'): 2}      # (e quem luta de haste fica a 2 casas: a 1 ele nunca chegaria a usá-la)
# fora da luta, o LARGO não se oferece: diz-se na partida e vale a saída (ou a viagem) toda, ou toma a noite inteira, ou se dorme uma vez só depois da fúria; a segunda vez nunca viria
SO_UMA = {'sono_pedra', 'lua_costas', 'golpe_veio', 'troca_no_toco', 'golpe_serra', 'promessa_de_estrada', 'golpe_ruina', 'nao_ha_toca'}
# nem nas que tiram do mato a matéria: uma vez por dia já rende quase o teto da casa (8 de matéria por dia por cima de quem não a tem: a CU9, REGRAS 33.14); duas renderiam o dobro
DO_MATO = {'dizimo_do_mato', 'palmo_a_mais', 'onde_o_bicho_come', 'raiz_que_grita', 'pele_pedida', 'ficou_no_chao'}
# e na luta: a que só vale quando a luta começa, a jura que se faz uma vez
SO_UMA_NA_LUTA = {'nome_temido', 'encomenda_rei', 'eu_jurei'}
# na luta, estas valem sem ninguém as usar (a marca já está feita, a ruína já foi lida, o morto já ouviu): ali nada se paga, e veio nenhum mexe nelas; o veio delas é o de fora da luta
SEM_PAGAR = {'marca_ser', 'golpe_ruina', 'mortos_falam'}
JUNTO = {'ferro_enterrado': 'pecas'}                         # a que faz todos os usos da noite de uma vez: o uso a mais do LARGO é uma peça a mais na mesma cova
# o LEVE destas não gasta a única unidade de matéria do preço (a folha é a do caminho, o retalho é o da própria pele). Nas outras a unidade fica: ou é a coisa de que a obra se faz, ou é o frasco que se quebra
SOBRA = {'emplastro_mascado', 'avesso'}
# o preço destas é a GUARDA ABERTA, escrita como castigo na Defesa: o LEVE a abre pela metade, e a vez a mais do LARGO, em dobro
GUARDA_ABERTA = {'convite', 'palavra_na_boca'}
# na Recebida destas, três quartos do efeito são o efeito inteiro (não há fração a perder): o LEVE perde isto
LEVE_PERDE = {'ultima_martelada': ('soma_parte', -1), 'palavra_na_boca': ('conjuracao', -1)}
# O QUE SE PÕE NO INIMIGO DURA ATÉ 3 TURNOS (a lei da casa: tabelas_efeitos.PRAZO_MAX), em veio nenhum mais: o FUNDO para aí, e o texto diz o número que a luta faz
ATE_NELE = 3
SEMPRE_NELE = ('prende', 'silencia', 'pecas_dormem')         # estes três são sempre no outro; os `turnos`, só nas habilidades cujo tempo corre no inimigo
TURNOS_NELE = {'cara_ou_corte', 'corte_penitencia', 'divida_dois_passos', 'foice_baixa', 'osso_por_osso', 'runa_de_chumbo', 'venham_todos', 'desafio', 'quem_da_mais', 'tempera_azeda', 'sinal_na_pegada', 'porta_abaixo', 'pedra_gemea',
               'decalque', 'risco_giz'}
# O QUE A MEDIDA MANDOU ACERTAR (de 300 a 900 duelos por casa, com a de todo mundo nos mesmos dados: o que passou do teto da raridade perde o que passou)
FUNDO_DELA = {'haste_fincada': (1, 1, 1.25), 'tiro_de_aviso': (1, 1, 1.25), 'fel_no_vento': (1.25, 1, 1.25), 'cuspir_brasa': (1, 1, 1.5), 'tombar_tronco': (1.125, 1.125, 1.25), 'por_cima_de_mim': (1.25, 1.25, 1.4),
              'limo_na_pedra': (1.25, 1.25, 1.4), 'ponta_e_conto': (1.75, 1.25, 1.5)}
# (na luta, quanto o FUNDO destas cresce por cima do degrau de cima, na Recebida, na Firmada e na Plena, no lugar do FUNDO_LUTA. O Tombar o Tronco, com o quarto inteiro, passava 9 pontos do teto; o Cuspir Brasa, 9; o Por Cima de Mim,
#  4; o Limo na Pedra, 9. A Ponta e o Conto é o contrário: dois golpes de 4 de fôlego comiam o que ela dá, e o FUNDO dela na Recebida ficava 10 pontos abaixo da de todo mundo)
SEM_CRESCER = {('tiro_de_aviso', 'alvos'), ('decalque', 'alvos'), ('gota_forte', 'doses_que_entram'), ('obra_prometida', 'soma_parte'), ('ferro_com_sede', 'soma_parte'),
               ('dizimo_do_mato', 'chance'), ('palmo_a_mais', 'chance'), ('onde_o_bicho_come', 'chance'), ('raiz_que_grita', 'chance'), ('semente_guardada', 'rende'), ('sumo_do_dia', 'doses_mais'),
               ('vendido_quente', 'preco'), ('guarda_do_caido', 'casas')}
# (estes números o FUNDO não melhora além do degrau de cima: cada alvo do Tiro de Aviso é um tiro inteiro de graça; a Gota Forte com uma dose a menos faria prata; as duas da forja passariam a chance de quem está um degrau acima, a lei da
# (o traço do Decalque liga dois, nem mais nem menos: com três pedidos ele nunca saía)
#  escada, REGRAS 33.14; e as seis do mato e da erva, medidas numa estação de 91 dias, encostavam no teto da casa ou o passavam, de 8 de matéria por dia por cima de quem não as tem: davam de 8,0 a 11,5; e o Vendido Ainda Quente, medido em 28 dias a uma espada Rara nova
#  por dia, passaria a paga de um mestre: 570, e o teto é 560. A Guarda do Caído a duas casas alcança o caído quase sempre, e isso já é a Plena dela: na Recebida passava 8 pontos do teto)
SEM_TRAZER = {('vendido_quente', 'encomenda')}               # nem isto o FUNDO traz do degrau de cima: com a próxima encomendada já na Firmada, o mesmo ferreiro faria 514 em 28 dias, e o teto do oficial é 336
SEGUNDA_MENOR = {'mao_dono', 'salto_da_vara', 'tombar_tronco'}      # na luta, a vez a mais do LARGO destas ainda vale um degrau abaixo (na Recebida, três quartos)
SEGUNDA_SEM = {'onde_a_seta_cai': ('golpe_livre',)}          # e a destas vem sem isto: na segunda vez ele muda de lugar, e não há outra flecha na corda
# onde um veio não se oferece: a Mana guardada pela metade do preço voltaria maior do que entrou; o feitiço repetido e o tiro à espera, sem gastar ação, eram um feitiço e um tiro de graça (+28 e +23)
SEM_VEIO = {('frasco_de_centelha', 'leve'), ('refrao', 'leve'), ('virote_guardado', 'leve')}

# ---------- AS FRASES: o número do veio, dito em português curto (a ordem, a ficha, a pergunta) ----------
# {n} o número · {+} com o sinal · {p} em por cento · {+p} em por cento, com o sinal · {s} o plural · {a} ação ou ações · {c} a categoria · {t} o texto como está. O que não tem frase sai pelo vocabulário do catálogo.
FRASE = {
    'acerto': '{+} no acerto', 'acerto1': '{+} no acerto do primeiro golpe', 'acerto_depois': '{+} no acerto do próximo golpe nele', 'acerto_do_aliado': '{+} no acerto do aliado', 'acerto_bicho': '{+} no acerto se é bicho',
    'acerto_alvo': 'o alvo tem {+} no acerto', 'acerto_malditos': 'morto, espírito e maldito têm {+} no acerto', 'acerto_fora': 'quem ele desafiou tem {+} no acerto contra outro', 'acerto_por_conta': '{+} no acerto por vez', 'acerto_teto': 'até {+} no acerto ao todo',
    'acerto_alvo_por_conta': 'o alvo tem {+} no acerto por vez', 'golpe_livre': 'golpe livre de {p}% do golpe', 'golpes': 'vale por {n} golpe{s}', 'vezes': 'o golpe inteiro vale {n} vezes', 'dado': '{t} de dano a mais', 'critico_em': 'o crítico abre em {n}',
    'dano_por_conta': '{+p}% de dano por vez', 'dano_teto': 'até {+p}% ao todo', 'dano_raio': 'dano de magia: {p}% do golpe da arma', 'dano_maldito': '{+p}% de dano contra morto, espírito e maldito', 'dano_alvo': 'o alvo bate {p}% mais fraco',
    'dano_quem_passa': 'quem entra ou sai da casa leva {p}% do golpe da arma', 'quebra': 'ignora {p}% da proteção', 'protecao_alvo': 'a proteção do alvo cai {p}%', 'protecao': '{+p}% de proteção', 'segundo_alvo': 'o segundo, colado no primeiro, leva {p}%',
    'defesa': '{+} de Defesa', 'defesa_alvo': 'o alvo tem {+} de Defesa', 'defesa_contra': '{+} de Defesa contra o alvo', 'defesa_de_longe': '{+} de Defesa contra tiro e arremesso', 'defesa_do_aliado': '{+} de Defesa do aliado', 'defesa_por_conta': '{+} de Defesa por vez',
    'defesa_teto': 'até {+} de Defesa ao todo', 'cobertura': '{+} de Defesa contra tiro, a quem está atrás', 'reduz': 'o golpe chega {p}% menor', 'reduz_feitico': 'o feitiço chega {p}% menor', 'resiste': 'aquele mal chega {p}% menor',
    'coragem': '{+} de coragem', 'coragem_alvo': 'o alvo tem {+} de coragem', 'amigo_mais': 'os dele têm {+} de coragem contra este medo', 'firmeza': '{+} de Firmeza', 'firmeza_alvo': 'o alvo tem {+} de Firmeza', 'resist': '{+} de resistência',
    'conjuracao': '{+} na Conjuração', 'medo': 'testa a coragem contra {n}', 'rende_cd': 'testa a coragem contra {n} ou se rende', 'medo_desce': 'tira {n} degrau{s} de medo', 'silencia': '{n} turno{s} sem lançar', 'prende': 'preso por {n} turno{s}',
    'atordoa': '{+} na barra da cabeça', 'derruba': '{+} na barra das pernas', 'folego': '{n} de fôlego de volta', 'folego_por_golpe': '{n} de fôlego de volta a cada golpe que acerta', 'folego_tira': 'o alvo perde {n} de fôlego',
    'folego_tira_por_turno': 'o alvo perde {n} de fôlego por turno', 'mana': '{n} de Mana de volta', 'mana_tira': 'o alvo perde {n} de Mana', 'mana_menos': '{n} de Mana a menos no custo', 'mana_a_mais': 'quem lança dali gasta {n} de Mana a mais',
    'mana_em_pv': 'a Mana que falta se paga em PV, a {p}%', 'devolve_mana': '{p}% da Mana gasta volta', 'grau_mais': 'o feitiço sai {n} grau{s} acima', 'grau_max': 'feitiço até o grau {n}',
    'turnos': 'por {n} turno{s}', 'casas': 'a até {n} casa{s}', 'linha': '{n} casa{s} em linha, contando a do alvo', 'anda': 'anda até {n} casa{s} junto', 'recua': 'ele sai {n} casa{s}', 'afasta': 'empurra {n} casa{s}', 'puxa': 'puxa {n} casa{s}',
    'acoes_mais': '{n} {a} a mais no turno', 'tira_acao': 'o alvo perde {n} {a}', 'exposto': 'o alvo fica exposto por {n} rodada{s}', 'alvos': '{n} alvo{s}', 'leva_aliado': 'leva {n} aliado{s} colado{s}', 'grupo': 'passa com {n}', 'surpreso': 'acordado no susto, é pego de surpresa', 'pessoas': '{n} pessoa{s}', 'vale_para': 'vale para {t}', 'conta': 'a vez que conta: {t}', 'vale_por_homens': 'conta por {n} na linha', 'sozinho_vale': 'de pé sozinho, conta por {n}', 'pv_abaixo': 'só em quem tem {p}% do PV ou menos',
    'pv_abaixo_eu': 'só com {p}% do PV dele ou menos', 'corte_pv': 'o eco vale o golpe menos {p}% do PV dele', 'filete_mais': 'o filete corre {n} rodada{s} a mais', 'filete_menos': 'o filete corre {n} rodada{s} a menos', 'fecha_filete': 'fecha {n} filete{s}',
    'sangra_se_ataca': 'um filete de {p}% cada vez que o alvo golpeia', 'veneno_recua': 'o veneno corre {n} rodada{s} a menos', 'veneno_vezes': 'o veneno da lâmina tira {n} vezes', 'tira_estados': 'tira {n} estado{s}', 'passa_estados': 'passa {n} estado{s} ao alvo',
    'cura_pct': '{p}% do PV de volta', 'cura_por_rodada': '{p}% do PV de volta por rodada', 'cura_teto': 'até {p}% do PV por uso', 'cura_do_dano': '{p}% do dano do golpe volta em PV', 'cura_vale': 'a poção cura {p}% do que diz', 'pv_teto': 'até {p}% do PV',
    'teto_do_pv_por_rodada': 'até {p}% do PV por rodada', 'levanta_pct': 'levanta com {p}% do PV', 'morte_mais': '{+} no dado da morte do caído', 'divide': 'toma para si {p}% do que o aliado levar', 'paga': 'o nomeado paga {p}% do dano',
    'pv_custa_alvo': 'o outro perde {p}% do PV', 'durabilidade_alvo': 'a arma do alvo perde {n} de durabilidade', 'durabilidade_vezes': 'a durabilidade da peça atingida cai a {p}%', 'pecas_dormem': 'o encanto das peças dele dorme por {n} turno{s}',
    'pena_da_ferida': 'a ferida pesa {p}% na luta', 'maldicao_recua': 'a maldição recua {n} passo{s}', 'cada_um_vale': 'cada um recebe {p}% da dose', 'devolve': 'devolve {p}%', 'queda_dano': 'a queda tira {p}% do que tiraria', 'pv_de': 'o bicho chamado tem {p}% do PV',
    'soma': '{+} no teste', 'soma_parte': '{+} numa das partes da obra', 'rola_de_novo': 'rola de novo {n} dado{s}', 'vale_ate': 'o dado virado vale no máximo {n}', 'categoria_teto': 'até a categoria {c}', 'parte': 'na parte: {t}', 'materia_volta': '{p}% da matéria volta',
    'adianta': '{p}% adiantados', 'pecas': '{n} peça{s}', 'pecas_comuns': 'peças Comuns no mesmo serviço: {n}', 'conserto_por_bloco': '{n} de durabilidade por bloco de conserto', 'chance': '{p}% de chance', 'preco': '{+p}% na parte que a loja paga', 'paga_pct': 'a paga: {p}% do valor',
    'compra_menos': 'compra {p}% mais barato', 'ate_prata': 'até {n} de prata', 'juro': 'juro de {p}%', 'prazo_dias': 'vence em {n} dia{s}', 'opiniao': '{+} de opinião', 'verdades': '{n} verdade{s} do Mestre', 'perguntas': '{n} pergunta{s} de sim ou não ao Mestre',
    'lances': '{n} lance{s}', 'rastro': '{+} no rastro', 'rastro_de_quem_segue': 'quem o segue tem {+} no rastro', 'encontro': '{+p}% na chance de encontro', 'escondido': '{+} no andar escondido', 'abre': '{+} para abrir', 'trechos': 'vê {n} trecho{s} à frente',
    'salas': 'vê {n} sala{s}', 'encurta': 'a estrada encurta {p}%', 'dias': 'por {n} dia{s}', 'dura_blocos': 'por {n} bloco{s}', 'repouso_dias': '{n} dia{s} de repouso', 'repouso_ermo': 'a noite no ermo rende {n} de repouso', 'repouso_de_pe': 'o dia de pé rende {n} de repouso',
    'dias_perdidos': '{p}% dos dias de ferida somem na divisão', 'grave_dias': 'a ferida grave fecha em {n} dia{s}', 'blocos_noite': 'rendem {n} blocos da noite', 'fome_limiar': '{n} passo{s} de fome a mais antes da pena', 'unidades': '{n} unidade{s}', 'rende': 'dá {n} unidade{s}',
    'coleta_mais': '{n} unidade{s} a mais no bloco', 'coleta_vezes': 'a coleta rende {p}%', 'materia_mais': '{n} unidade{s} a mais da carcaça', 'doses_mais': '{n} dose{s} a mais na leva', 'doses_que_entram': 'entram {n} doses', 'paga_em_cansaco': '{p}% da Mana pode sair em cansaço',
    'reconhecem_em_10': 'em {n} de cada 10 vezes alguém reconhece a peça', 'bicho_vira': 'os bichos miram nele por {n} turno{s}', 'onde': 'vale em: {t}', 'blocos_de_estudo': 'o que ouviu vale {n} bloco{s} de estudo', 'vantagens': 'vantagens a escolher: {n}',
}
# e as que no vocabulário do catálogo são nome de coluna, e não frase ("matéria que poupa: 0,25", "categorias acima em que serve")
FRASE.update({
    'ajudantes': 'conta como {n} ajudantes', 'anda_menos': 'quem ele pega anda {n} casa{s} a menos por ação', 'anula_um': 'perdoa {n} dado{s} em 1 naquela parte', 'ate_do_valor': 'o lance vai até {p}% do valor', 'blocos_menos': '{n} bloco{s} a menos na obra',
    'blocos_menos_cada': 'um bloco a menos a cada {n}', 'blocos_vezes': 'o serviço leva {p}% dos blocos', 'cala': 'ferida {t} não pesa até o fim da luta', 'cansaco': 'tira {n} de cansaço', 'cansaco_por_bloco': '{n} de cansaço a menos por bloco de estrada',
    'categoria_acima': 'serve também {n} categoria{s} acima', 'chao_arde': 'a casa arde por {n} turno{s}', 'coisas': 'cabe até {n} coisa{s}', 'dado_fixo': 'o dado daquela parte sai {n}', 'deixa': 'do primeiro bloco, {n} fica no lugar', 'derruba_na_conta': 'na {n}ª vez, o alvo vai ao chão',
    'dias_menos': '{n} dia{s} a menos na estrada', 'dorme': 'dorme na arma do alvo: {t}', 'doses_min': 'de {n} doses para cima', 'dura': 'guarda {t}', 'durabilidade': '{n} de durabilidade de volta', 'efeitos_mais': '{n} efeito{s} a mais na peça',
    'encomenda_estacao': '{n} encomenda{s} de fora por estação', 'entra_valendo_ate': 'o dado guardado vale no máximo {n}', 'erra_vizinho': 'quem o erra feio acerta o vizinho, a {p}% do golpe', 'escuro_pena': 'o escuro lhe tira {p}% do que tiraria', 'espera': 'bate no turno que vem, depois de olhar',
    'espera_dias': 'a flecha espera {n} dia{s} se o alvo fugiu', 'falhou': 'se não pegou: {t}', 'ferida_fora': 'tira a ferida {t}', 'fogo_nele': 'queima a própria boca ({p}% da queimadura)', 'guarda': 'guarda até {n}', 'guarda_de': 'guarda dado de {n} para cima', 'lances_vezes': 'os lances de perigo caem a {p}%', 'le': 'lê {t}',
    'le_limite': 'mostra até quanto o outro vai', 'males': 'contra {n} dos três: fogo, veneno, feitiço', 'mana_sai': 'devolve {n} de Mana', 'materia_menos': 'poupa {p}% da matéria', 'medo_ate': 'o medo nunca passa de {t}', 'muda_dias': 'depois, a peça fica muda por {n} dia{s}',
    'no_lugar_vale': 'o dado que saiu vale {n} na obra de hoje', 'noticia_estradas': 'a notícia anda {n} estrada{s}', 'nucleo_vale': 'o núcleo vale {n} na MATÉRIA', 'paciencia_sem_blocos': 'a PACIÊNCIA não soma blocos', 'paga_depois': 'o corpo cobra {p}% no fim', 'pecas_min': 'só com {n} peças do mesmo bicho',
    'pedido_ate': 'até o pedido {t}', 'pedra_dias': 'a pedra passa o mal por {n} dia{s}', 'pega': 'chama para si: {t}', 'pega_os_seus': 'pega também os seus', 'perigo': 'o alarme sobe {n}', 'presos': 'a cova pega até {n}', 'racha_por': 'se falha por {n} ou mais, racha', 'rastro_dia': '{+} no rastro de dia',
    'resposta_inteira': '{n} pergunta{s} com resposta inteira', 'retoque_dias': 'pede retoque a cada {n} dias', 'rodada': 'aparece na rodada {n}', 'roubo_por_dia': '{p}% de chance de outro colher, por dia de atraso', 'seca_dias': 'a gota seca em {n} dia{s}',
    'sem_deslocar': 'não é empurrado, puxado nem derrubado por golpe comum', 'sem_escudo': 'o alvo fica {n} turno{s} sem o escudo', 'sem_essencia_ate': 'sem essência até a categoria {c}', 'sem_folego': 'enquanto dura, não se toma fôlego', 'seu_passo': 'anda {n} casa{s} por vez enquanto dura',
    'so_sem_ajudante': 'sem ajudante, o serviço rende {p}%', 'sobe': 'sobe {n} categoria{s}', 'solturas_mais': '{n} soltura{s} a mais por dia', 'tempera': '{n} de têmpera a mais', 'turnos_no_mato': '{n} turno{s} a mais no ermo ou no mato', 've_dado': 'vê {n} dado{s} antes de escolher o resto da obra',
})
SIM_OU_NAO = {'sem_deslocar', 'sem_folego', 'le_limite', 'paciencia_sem_blocos'}      # no catálogo têm o número 1, e ele quer dizer sim: a frase não o repete
# o número que é "todos", "até o fim": a frase dele
FRASE_FIM = {'turnos': 'até o fim da luta', 'casas': 'a qualquer distância', 'alvos': 'todos', 'leva_aliado': 'leva todos os aliados colados', 'grupo': 'passa com todos', 'fecha_filete': 'fecha todos os filetes', 'durabilidade': 'a peça volta inteira'}
# onde menos é melhor, o zero é o melhor de todos, e diz-se
FRASE_ZERO = {'escuro_pena': 'o escuro não lhe pesa', 'pena_da_ferida': 'a ferida não pesa na luta', 'lances_vezes': 'nenhum lance de perigo', 'reconhecem_em_10': 'ninguém reconhece a peça', 'queda_dano': 'a queda não o fere'}
# a mesma chave, dita de outro jeito nestas habilidades
FRASE_NELA = {
    ('sino_no_ar', 'turnos'): 'por {n} turno{s} nos seus (no inimigo, até 3)',
    ('vento_na_cara', 'casas'): 'recua {n} casa{s} sem golpe livre',      # (a equipe, a estrada) lá o número é o recuo, e não o alcance: saía "a até 5 casas"
    ('ultima_martelada', 'durabilidade_alvo'): 'a peça atingida perde {n} de durabilidade', ('porta_abaixo', 'durabilidade_alvo'): 'o escudo do alvo (ou a arma, se não há escudo) perde {n} de durabilidade',
    ('mal_em_mim', 'divide'): 'fica com {p}% do mal', ('presa_jurada', 'acerto_fora'): '{+} no acerto contra quem não é a presa', ('gota_forte', 'ate'): 'até a categoria {t}', ('gota_forte', 'doses_que_saem'): 'sai {n}',
    ('oficina_tres', 'durabilidade'): '{n} de durabilidade volta à peça', ('bebe_do_meu', 'pv'): 'custa {p}% do PV', ('minha_conta', 'corte_pv'): 'no golpe que tira {p}% do PV do outro ou mais', ('nome_fica', 'dias'): 'a cada {n} dia{s}', ('nome_fica', 'durabilidade'): '{n} de durabilidade volta', ('duas_na_corda', 'golpes'): '{n} flechas',
    ('vento_na_cara', 'viu'): 'ele vê o bicho primeiro', ('ultima_martelada', 'soma_parte'): 'a parte refeita sai com {+}', ('ultima_martelada', 'ate'): 'até o {t}',
    ('corta_fivela', 'ate'): 'até o {t}', ('chamar_fera', 'categoria_teto'): 'bicho de até grau {n}', ('dente_na_liga', 'materia_menos'): 'o dente vale por {n} de metal', ('pedra_gemea', 'le'): 'sabe {t}', ('pele_brasa', 'sem_deslocar'): 'por {n} turno{s}, nada o empurra nem o derruba', ('porta_minha', 'perigo'): 'mais {n} bicho{s} vagueando lá embaixo',
}
# o preço, em palavras (na luta, o que o unica_luta._preco ainda não diz; fora dela, tudo)
FRASE_PRECO_NELA = {('ultima_martelada', 'durabilidade'): '{n} de durabilidade do martelo de forja (se tem um)'}      # quem paga não é a peça da obra
FRASE_PRECO_FORA = {                                        # só fora da luta: o que não se paga de uma vez, ou só se paga se acontece: sem isto a linha do veio, que vale "e não os de cima", dizia "2 de sono" pela vigília que cobra 2 por bloco
    ('vigilia_brasa', 'sono'): '{n} de sono por bloco da vigília', ('forja_fria', 'cansaco'): '{n} de cansaço por bloco', ('forja_fria', 'pv'): '{p}% do PV por bloco', ('bigorna_real', 'cansaco'): '{n} de cansaço por bloco', ('dois_ferros', 'cansaco'): '{n} de cansaço por bloco',
    ('cegar_a_runa', 'mana_custa'): '{n} de Mana por bloco', ('runa_que_pega', 'mana_custa'): '{n} de Mana por dia de rega', ('sarou_no_caminho', 'cansaco'): '{n} de cansaço por dia', ('nome_fica', 'mana_custa'): '{n} de Mana por chamada', ('ferro_com_sede', 'pv'): '{p}% do PV por gole',
    ('nome_penhorado', 'divida'): '{n} de dívida se falha de novo', ('correia_cintura', 'cansaco'): '{n} de cansaço em quem segura, quando alguém cai'}
PRECO_DO_FEITICO = {'runa_pele': 'a Mana do feitiço', 'pedra_de_tropeco': 'a Mana do feitiço', 'refrao': 'o preço do feitiço'}      # o que se paga e não é número da tabela: a linha do veio também o diz
PRECO_ENGOLIDO = {1: 'a Mana do feitiço, se o engole', 2: 'o dobro da Mana do feitiço, se o engole', 0.5: 'metade da Mana do feitiço, se o engole'}      # (a Palavra Engolida) a Mana que ela pede é a do feitiço do outro: o veio dobra ou parte essa (veio.vezes_da_mana)
FRASE_PRECO = {
    'acao': '{n} {a}', 'folego_custa': '{n} de fôlego', 'folego_cada': '{n} de fôlego por pessoa que pega', 'mana_custa': '{n} de Mana', 'pv': '{p}% do PV', 'pv_pct_fim': '{p}% do PV quando acaba', 'pv_se_cai': '{p}% do PV se cai', 'prata': '{n} de prata',
    'durabilidade': '{n} de durabilidade da peça', 'cansaco': '{n} de cansaço', 'cansaco_se_acaba_antes': '{n} de cansaço se a luta acaba antes', 'sono': '{n} de sono', 'fome': '{n} de fome', 'divida': '{n} de dívida', 'reacao': 'a reação', 'blocos': '{n} bloco{s}',
    'blocos_mais': '{n} bloco{s} a mais na obra', 'vigor': '{+} de Vigor para sempre', 'anos_de_vida': '{n} ano{s} de vida', 'acoes_depois': '{n} {a} a menos no turno que vem', 'voce_preso': 'ele também não anda', 'sanha_gasta': 'queima {n} de Sanha',
    'sanha_min': 'só com {n} de Sanha', 'opiniao_falha': '{+} de opinião se falha', 'opiniao_se_quebra': '{+} de opinião se quebra o trato ou a peça', 'opiniao_se_percebe': '{+} de opinião de quem percebe', 'dias_perde': '{n} dias sem a única se quebra a palavra',
    'exposto_se_quebra': 'exposto por {n} rodada{s} se quebra a palavra', 'medo_se_cai': 'se ele cai, os seus testam a coragem contra {n}', 'gasta_dur_propria': '{p}% da durabilidade da própria arma', 'divida_no_terceiro': '{n} de dívida na terceira vez na mesma obra',
    'pv_dias': 'esse PV não volta por {n} dia{s}', 'mana_entra': 'nele entram {n} de Mana', 'essencia_vezes': '{p}% da essência', 'anda_menos_eu': '{n} casa{s} a menos para ele',
}
PARTES = {'materia': 'MATÉRIA', 'processo': 'PROCESSO', 'tecnica': 'TÉCNICA', 'quarto': 'a quarta (o ACASO ou a PACIÊNCIA)', 'paciencia': 'PACIÊNCIA', 'ermo': 'ermo', 'estrada': 'estrada', 'medio': 'médio'}
CATEGORIAS = ('Comum', 'Incomum', 'Rara', 'Épica', 'Única', 'Lendária', 'Mítica', 'Primordial')
