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
DIZ = {'fundo': 'vale um degrau acima e custa o dobro, e o deixa exposto na luta e mais cansado fora dela', 'largo': 'um uso a mais, e a vez a mais custa o dobro e 1 de cansaço', 'leve': 'metade do preço e sem gastar ação, mas vale um degrau abaixo (na Recebida, três quartos)', 'comum': 'a regra de sempre'}
PORQUE = {'fundo': 'o número dela não cresce', 'largo': 'ela não se conta por vezes, ou a segunda vez nunca viria', 'leve': 'o preço dela não se parte, ou ela não teria o que perder em troca'}      # por que um veio não serve a uma habilidade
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
                            # (medido: até o fim da rodada seguinte custava 5 pontos, até o turno seguinte dele 3 ou 4, o resto da rodada 1 ou 2, e a FUNDA empata com a de todo mundo)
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
# o mesmo, no que se TIRA DO OUTRO (ou do azar): o número é negativo no catálogo, e o bom é ficar mais negativo
DO_OUTRO = set("""acerto_alvo acerto_alvo_por_conta acerto_malditos acerto_teto acerto_fora coragem_alvo dano_alvo defesa_alvo durabilidade_alvo firmeza_alvo protecao_alvo encontro rastro_de_quem_segue cansaco_por_bloco""".split())
# ACIMA DE UM: o golpe, a poção, a paga: o que muda é o que passa de 1 (1,20 no FUNDO é 1,25). Abaixo de 1 é o golpe fraco que a única dá, e aí se multiplica inteiro
SOBRE_UM = {'dano', 'vezes', 'veneno_vezes', 'paga_pct'}
# MENOS É MELHOR: a pena que sobra, a parte que cai nele. Encolhe no FUNDO, cresce no LEVE (até 1: nunca pior que não ter)
MENOS_E_MELHOR = {'divide', 'escuro_pena', 'pena_da_ferida', 'paga_depois', 'fogo_nele', 'mana_em_pv', 'durabilidade_vezes', 'queda_dano', 'reconhecem_em_10'}
# PASSOS: o número contra o qual se rola, e o dado virado: não se multiplica, anda. (chave: quanto no FUNDO; o LEVE anda o mesmo para trás)
PASSOS = {'cd': 2, 'medo': 2, 'rende_cd': 2, 'critico_em': -1, 'vale_ate': 2, 'entra_valendo_ate': 2, 'guarda_de': -1, 'grave_dias': -1, 'juro': -0.05, 'doses_que_entram': -1, 'ate_do_valor': 0.05}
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
        'devolve': 1.0, 'devolve_mana': 0.6, 'adianta': 1.0, 'pv_teto': 0.4, 'encontro': 0.75, 'protecao_alvo': 0.6, 'golpe_livre': 1.6, 'pv_abaixo': 0.8, 'pv_abaixo_eu': 0.8, 'dano_teto': 0.4, 'coleta_vezes': 1.0,
        'cura_do_dano': 1.0, 'cura_pct': 0.5, 'sangra_se_ataca': 0.9, 'dano_quem_passa': 0.9, 'dano_raio': 1.6, 'vezes': 2.4, 'cura_vale': 2.5, 'atordoa': 18, 'derruba': 18, 'acerto_teto': 10, 'defesa_teto': 10,
        **dict.fromkeys(('acerto', 'acerto1', 'acerto_alvo', 'acerto_bicho', 'acerto_depois', 'acerto_do_aliado', 'acerto_fora', 'acerto_malditos', 'amigo_mais', 'cobertura', 'conjuracao', 'coragem', 'coragem_alvo', 'defesa', 'defesa_alvo',
                         'defesa_contra', 'defesa_de_longe', 'defesa_do_aliado', 'firmeza', 'firmeza_alvo'), 8), 'resist': 12}      # o tamanho (sem o sinal) que o FUNDO não passa (o número fixo para nos 8, a lei da casa); o que já passa disto no catálogo fica como está

# ---------- AS EXCEÇÕES, uma a uma (a chave é a da habilidade, sem o remate do trio) ----------
# o LEVE não desce disto: com um a menos ela não teria em quem valer (repartir a ferida com ninguém, a correia que amarra um só)
MINIMO = {('ferida_repartida', 'pessoas'): 2, ('chao_calado', 'pessoas'): 2, ('correia_cintura', 'pessoas'): 2, ('meia_dose', 'pessoas'): 2}
# fora da luta, o LARGO não se oferece: diz-se na partida e vale a saída (ou a viagem) toda, ou toma a noite inteira; a segunda vez nunca viria
SO_UMA = {'lua_costas', 'golpe_veio', 'troca_no_toco', 'golpe_serra', 'promessa_de_estrada', 'golpe_ruina', 'nao_ha_toca'}
JUNTO = {'ferro_enterrado': 'pecas'}                         # a que faz todos os usos da noite de uma vez: o uso a mais do LARGO é uma peça a mais na mesma cova
# o LEVE destas não gasta a única unidade de matéria do preço (a folha é a do caminho, o retalho é o da própria pele). Nas outras a unidade fica: ou é a coisa de que a obra se faz, ou é o frasco que se quebra
SOBRA = {'emplastro_mascado', 'avesso'}
# o preço destas é a GUARDA ABERTA, escrita como castigo na Defesa: o LEVE a abre pela metade
GUARDA_ABERTA = {'convite', 'palavra_na_boca'}
# na Recebida destas, três quartos do efeito são o efeito inteiro (não há fração a perder): o LEVE perde isto
LEVE_PERDE = {'ultima_martelada': ('soma_parte', -1), 'palavra_na_boca': ('conjuracao', -1)}
# O QUE SE PÕE NO INIMIGO DURA ATÉ 3 TURNOS (a lei da casa: tabelas_efeitos.PRAZO_MAX), em veio nenhum mais: o FUNDO para aí, e o texto diz o número que a luta faz
ATE_NELE = 3
SEMPRE_NELE = ('prende', 'silencia')                         # estes dois são sempre no outro; os `turnos`, só nas habilidades cujo tempo corre no inimigo
TURNOS_NELE = {'cara_ou_corte', 'corte_penitencia', 'divida_dois_passos', 'foice_baixa', 'osso_por_osso', 'runa_de_chumbo', 'venham_todos', 'desafio', 'quem_da_mais', 'tempera_azeda', 'sinal_na_pegada', 'porta_abaixo', 'pedra_gemea',
               'decalque', 'risco_giz'}
SEM_VEIO = {('frasco_de_centelha', 'leve')}                  # a Mana guardada pela metade do preço voltaria maior do que entrou: esse veio não se oferece ali
