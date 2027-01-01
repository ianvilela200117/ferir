"""tabelas_cena_fala.py: MOTOR 10, A VARIEDADE, área 11: A BOCA no meio da luta, os vivos que sobram, a lei do lugar e a palavra (o desenho: projeto/etapa_variedade/areas/11_luta.md, §4 e §7).

AS CINCO PERGUNTAS
O que faz de diferente? No meio da luta se fala, e a hora decide: a oferta que falha na primeira rodada passa quando o chefe cai. Bate-se de chapa para pegar vivo, amarra-se, e depois se escolhe o que fazer com quem sobrou.
Quando é ruim? Falar custa a ação que era um golpe; o que falha cobra (agora sabem que há prata; o insulto riu); o preso come, foge e pesa; matar rendido fecha a rendição ali por uma estação.
Quem mais quer? O inimigo fala, pede trégua e oferece a passagem; o parente do preso, o chefe que não quer que ele fale, a guarda.
Com que combina ou briga? A índole (quem ouve o quê), o cenário (o insultado não olha), a essência, a fama e a palavra dada.
Que história conta? A do salteador que ele soltou, do resgate que não veio, da trégua que alguém quebrou."""

# a base de cada jeito de falar (soma-se a Vontade e a coragem de quem ouve)
BASE = dict(oferta=26, largar=26, tregua=26, semear=25, blefe=25, ameaca=22, insulto=22, nome=20, baixo=22)
# a hora: o que soma a quem fala (de alvo_50/25 e de abalado/acuado vale o maior)
HORA = dict(alvo_50=3, alvo_25=6, abalado=3, acuado=6, chefe_caiu=4, em_menos=3, em_dobro=-6, voce_25=-4, feriu_ninguem=3, sabe_medo=5, sabe_motivo=5, errou_motivo=-4,
            cumpriu=3, quebrou=-4, poupou=4, matou_caido_pede=-8, matou_caido_ameaca=3, segunda=-4, mentiu=-4, trocou_nome=6, errou_nome=-4, sem_fome=-6, sem_pagina_bicho=-4)
# como a parcela se lê na tela
HORA_DIZ = dict(alvo_50='ele está abaixo da metade', alvo_25='ele está por um fio', abalado='ele fraquejou', acuado='ele está acuado', chefe_caiu='o chefe deles caiu', em_menos='eles são menos',
                em_dobro='eles são o dobro', voce_25='você mal fica de pé', feriu_ninguem='a sua mão não feriu ninguém', sabe_medo='você sabe do que ele tem medo', sabe_motivo='você sabe por que ele está ali',
                errou_motivo='você errou o motivo', cumpriu='a sua palavra é conhecida', quebrou='aqui se sabe que você quebrou a palavra', poupou='você poupou um deles',
                matou_caido_pede='viram você matar um caído', matou_caido_ameaca='viram você matar um caído', segunda='é a segunda vez', mentiu='pegaram você mentindo', trocou_nome='você o chamou pelo nome',
                errou_nome='você trocou o nome dele', sem_fome='não é comida que ele quer', sem_pagina_bicho='você não conhece este bicho',
                indole='o jeito dele', aviso_ronda='o sino já tocou', forja='a sua mão de forja')
PEDE = ('oferta', 'largar', 'tregua', 'nome', 'baixo')

# nome, atributo, a fala de quem fala (2), o verbo que a tela manda digitar
FALA = {
    'ameaca': dict(nome='ameaçar', atr='Força', ordem='ameaca', diz=('"Conta os que ainda estão de pé. Conta de novo."', '"A sua mãe sabe onde você está?"')),
    'oferta': dict(nome='oferecer', atr='Carisma', ordem='oferta', diz=('"Quanto te pagam? Eu pago isso e você janta em casa."', '"Esse cabo está rachado. Larga, vai embora, e eu conserto."')),
    'insulto': dict(nome='insultar', atr='Astúcia', ordem='insulto', diz=('"Mandaram o que sobrou?"', '"Segura direito, que isso não é enxada."')),
    'nome': dict(nome='chamar pelo nome', atr='Carisma', ordem='nome', diz=('"Olha para mim."', '"Como você se chama? Eu gosto de saber."')),
    'largar': dict(nome='mandar largar a arma', atr='Força', ordem='largar', diz=('"Larga. Hoje já morreu gente que chega."', '"No chão. A arma, não você."')),
    'tregua': dict(nome='pedir trégua', atr='Carisma', ordem='tregua', diz=('"Tem gente sangrando dos dois lados. Uma volta de vela."', '"Baixa você primeiro. Eu baixo junto."')),
    'semear': dict(nome='semear a dúvida', atr='Astúcia', ordem='semear', diz=('"Reparou que ele está atrás de vocês?"', '"Pergunta a ele quanto era a parte do que caiu."')),
    'blefe': dict(nome='mentir', atr='Astúcia', ordem='blefe', diz=('"Ouviram? São os cavalos da ronda."', '"A trilha de trás já está fechada."')),
    'aviso': dict(nome='gritar aviso', atr=None, ordem='aviso', diz=('"Abaixa!"', '"Sai daí!"')),
    'baixo': dict(nome='falar baixo e recuar', atr='Empatia', ordem='baixo', diz=('"Calma. É teu. Já vou."', '(não diz nada, e baixa a arma devagar)')),
}
# como o jogador escreve (sem acento, sem artigo) -> a chave
COMO_SE_DIZ = {'ameaca': 'ameaca', 'ameacar': 'ameaca', 'oferta': 'oferta', 'oferecer': 'oferta', 'insulto': 'insulto', 'insultar': 'insulto', 'nome': 'nome', 'chamar': 'nome', 'chamar pelo nome': 'nome',
               'largar': 'largar', 'mandar largar': 'largar', 'mandar largar arma': 'largar', 'tregua': 'tregua', 'pedir tregua': 'tregua', 'semear': 'semear', 'semear duvida': 'semear',
               'blefe': 'blefe', 'blefar': 'blefe', 'mentir': 'blefe', 'aviso': 'aviso', 'avisar': 'aviso', 'baixo': 'baixo', 'falar baixo': 'baixo'}

# os sete fatos que a dúvida aceita (o número é o que se escreve em `por`)
FATO = {1: 'o chefe não levou um golpe, e há dois deles caídos', 2: 'o chefe está na casa mais atrás', 3: 'o chefe se cuidou com um dos seus por um fio', 4: 'caiu um deles, e ninguém o recolheu',
        5: 'eles são pagos, e o dono não está aqui', 6: 'você poupou um deles nesta luta', 7: 'o que está na página: a dívida, o papel comprado'}

# os vivos (o que se faz com cada um)
DESTINOS = {
    'solta': dict(nome='vai embora', faz='sai com a arma; um dia pode voltar'),
    'descalca': dict(nome='descalço', faz='fica a arma e a bota; leva 28 dias para voltar à estrada'),
    'amarra': dict(nome='no tronco', faz='fica amarrado à beira do caminho: a patrulha, os dele ou o mato'),
    'entrega': dict(nome='à guarda', faz='vai junto: come 1 por dia, pode fugir; chega pela lei do lugar'),
    'jura': dict(nome='a mão no ferro', faz='jura sobre uma peça sua que não pisa mais ali'),
    'fole': dict(nome='catorze dias no fole', faz='um só: ajudante na sua forja (obra até Incomum), come 1 por dia, e pode ir embora com o que não é dele'),
    'troca': dict(nome='resgate', faz='só o cabeça: 3 a 7 dias de espera pela prata do bando'),
    'mata': dict(nome='ali mesmo', faz='fama −1; se tinha se rendido, é a palavra quebrada: fama −3, e ali ninguém mais se rende a você'),
}
# a lei do lugar para quem chega preso: (a frase, o que soma na fama)
LEI = {'r_hoje': ('Belogar enforca salteador: os que você trouxe vão à corda', 1),
       'r_quitania': ('Quitânia não enforca: cada um vira um papel de um mês de trabalho', 0),
       'r_grundar': ('Grundar dá a picareta por um ano', 0),
       'r_orvalia': ('Orvália pergunta primeiro se ele lança; quem não lança, ela guarda no trabalho', 0),
       'r_mares': ('nas Marés ninguém recebe preso: quem o trouxe que o sustente', None)}
# a jura: quem cumpre sempre; os outros quebram 1 em 2; o de Conta Certa não jura
JURA = dict(sempre=('cao', 'peito', 'couro_velho', 'primeira'), nao=('conta_certa',))

# os números
FALAS_POR_LADO = 4
OUVE = 8                      # casas
PRECO_NIVEL = 2               # prata por nível (o dobro com ele inteiro); a conta é da indole.quer_dinheiro
COMIDA_BASTA = 2
QUEBROU_DIAS, QUEBROU_RAIO, QUEBROU_FAMA = 91, 2, 3
FORJA_ATE = 5
CONSERTO_DIAS = 28
FOLE_DIAS = 14
FOLE_CAT = 1                  # o ajudante do fole alcança até a categoria Incomum
MINIMO_ROBO = .35             # o inimigo só fala com esta chance
RESGATE = (3, 7)
AMARRA = (50, 30)             # em 100: a patrulha acha; os deles soltam; o resto é o mato
