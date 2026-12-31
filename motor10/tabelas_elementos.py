#!/usr/bin/env python3
"""tabelas_elementos.py: MOTOR 10, A ETAPA DA VARIEDADE, ÁREA 7 (a magia): OS NÚMEROS E AS FRASES DO ELEMENTO CONTRA QUEM E ONDE.
A conta: elementos.py. Os feitiços novos, o corte, o resto e as obras: tabelas_elementos_var.py. O segredo: tabelas_segredo.ELEMENTOS (só o Mestre). O desenho: projeto/etapa_variedade/areas/07_magia.md.

AS CINCO PERGUNTAS (o contrato, 1), para o que este arquivo traz (11 chãos, 7 céus, 3 roupas, 7 lugares que puxam, a balança da porta):
  Faz de diferente?  O feitiço deixa de ser o mesmo em todo canto: quem lança pergunta onde está, com que vento, e de que o outro se veste. Cada chão tem um jeito que nenhum outro tem.
  Quando é ruim?     Todo chão que ajuda uma essência estraga a contrária, e quase todos pegam os dois lados: o gás, o eco, o telhado e a pedra não perguntam de quem é o corpo. A porta serve também a quem vem de lá.
  Quem mais quer?    O mago do lugar escolhe o chão dele e troca de feitiço onde o seu é engolido; quem mora ao lado do lugar que puxa não quer mago ali; o porteiro vive da balança.
  Combina ou briga?  Com os estados e as reações (a água, a brasa, a névoa), com a quebra da fera (o mesmo teto de 1,5), com o céu e a lua, com a lei de cada terra, com a oficina que conhece o dono.
  Que história conta? O carvoeiro que só acendeu o cachimbo; a forja que segurou a metade do fogo; o saco de trigo pousado onde havia um homem.
Defeito e resposta de cada linha estão nela (`engole`, `resposta`, `contra`), e no código."""

# ---------- a essência de cada feitiço (2.1) ----------
# O bloco do desenho 3.3 da área 6: {essência: feitiços}. Um feitiço pode ter duas; só a PRIMEIRA decide fraqueza, chão, chave do corte e reação.
ESS_FEITICOS = {'fogo': 'lança-de-fogo bola-de-fogo faísca queda-de-estrela chuva-de-brasa acender fogo-manso fio-aceso', 'gelo': 'estilhaço granizo inverno conservar', 'raio': 'raio faísca',
 'terra': 'tremor casca escudo muralha-de-luz', 'vento': 'rajada', 'peso': 'tremor queda-de-estrela prender', 'água': 'aguaceiro névoa limpar cura cura-em-roda', 'sal': 'benzedura esconjuro círculo-santo quebrar-maldição casa-benta',
 'luz': 'luz clarão muralha-de-luz castigo achar ver-através', 'sombra': 'sombra breu unha-da-noite cão-de-sombra', 'som': 'afugentar medo palavra-verdadeira bênção', 'silêncio': 'mordaça sono aquietar',
 'vida': 'cura cura-em-roda seiva remendar chamado-de-volta velho-do-ermo ermo-em-armas', 'podridão': 'praga enxame breu mau-olhado', 'tempo': 'hora-parada conservar vigiar', 'sorte': 'mau-olhado dívida-passada',
 'passagem': 'passo-curto destrancar porta-da-torre', 'espinho': 'raízes vinha prender', 'vazio': 'desfazer nó', 'elo': 'bênção amparo guarda chamar língua-de-bicho', 'veneno': 'enxame',
 'sangue': 'sangria fio-de-cabelo sanguessuga dívida-passada', 'fome': 'fome-da-cova sanguessuga', 'mente': 'ler medo sono sonho-emprestado olho-de-gavião palavra-verdadeira'}
ESS_FEITICOS = {e: tuple(v.split()) for e, v in ESS_FEITICOS.items()}
PRIMEIRA = {'faísca': 'fogo', 'queda-de-estrela': 'fogo', 'tremor': 'terra', 'casca': 'terra', 'muralha-de-luz': 'luz', 'cura': 'vida', 'cura-em-roda': 'vida', 'conservar': 'tempo', 'prender': 'espinho', 'medo': 'mente',
            'sono': 'silêncio', 'bênção': 'elo', 'palavra-verdadeira': 'mente', 'enxame': 'veneno', 'breu': 'sombra', 'mau-olhado': 'sorte', 'dívida-passada': 'sorte', 'sanguessuga': 'sangue'}
SEM = ('seta', 'juízo', 'espinho')      # o feitiço de pão: o lugar e o bicho não o ajudam nem atrapalham
# {feitiço: a essência que decide}: é assim que a lei das terras de fora o lê (reinos_leis._ess_feitico). Os feitiços novos entram aqui no elementos.registra.
FEITICO_ESS = {}
for _e, _fs in ESS_FEITICOS.items():
    for _k in _fs: FEITICO_ESS.setdefault(_k, PRIMEIRA.get(_k, _e))
assert all(k in ESS_FEITICOS[e] for k, e in PRIMEIRA.items())

O_ESS = {'fogo': 'o fogo', 'gelo': 'o gelo', 'raio': 'o raio', 'terra': 'a terra', 'vento': 'o vento', 'peso': 'o peso', 'água': 'a água', 'sal': 'o sal', 'luz': 'a luz', 'sombra': 'a sombra', 'som': 'o som', 'silêncio': 'o silêncio', 'vida': 'a vida',
         'podridão': 'a podridão', 'tempo': 'o tempo', 'sorte': 'a sorte', 'passagem': 'a passagem', 'espinho': 'o espinho', 'vazio': 'o vazio', 'elo': 'o elo', 'veneno': 'o veneno', 'sangue': 'o sangue', 'fome': 'a fome', 'mente': 'a mente'}

# ---------- a conta (2.2) ----------
PUXA_V, ENGOLE_V = 1.15, 0.7
PUXA_FORTE = 1.25                       # a boca que devolve (tabelas_segredo.ELEMENTOS['FORTE'])
TETO, PISO = 1.5, 0.5                   # tudo o que ajuda, junto, e tudo o que atrapalha, junto
NIVEL = {0: 1, 1: 1, 2: 2, 3: 2, 4: 3, 5: 3}      # o grau do feitiço na escada da quebra: sussurro, voz, lei

# ---------- a roupa (2.4): vale o tronco, e só em gente ----------
ROUPA = {
'placa': dict(puxa='raio', salta=True, cozinha=1, regra='o raio que o fere segue para outro de placa ou malha a 1 casa, com metade (uma vez por turno); e sob fogo de feitiço perde 1 de fôlego: a chapa cozinha',
              resposta='couro cru por dentro (`elementos.py forra`: 1 couro, 1 bloco, dura 28 dias): sem salto'),
'malha': dict(puxa='raio', regra='o raio gosta dela, mas não salta nem cozinha', resposta='tirar o ferro antes da trovoada'),
'couro': dict(puxa=None, molha=1, regra='encharcado dura 1 turno a mais nele. Seco, nenhum elemento ganha nada contra ele', resposta='secar: fogo e calor tiram a água'),
'pano': dict(puxa='gelo', seca=1, arde=True, regra='o primeiro fogo de feitiço que o acerta na luta fica ardendo nele mesmo sem abrir ferida. Nunca fica encharcado mais de 1 turno', resposta='capa molhada segura o fogo, e chama o gelo'),
}
FORRO_DIAS = 28
FILETE = (0.04, 2)                      # a casa acesa, e o pano que pega: a fração do PV por rodada, e as rodadas

# ---------- O CHÃO (3) ----------
CHAO = {
'brejo': dict(nome='o brejo', puxa=('água', 'veneno'), engole=('terra',), jeito='o gás', de='fogo', grau=2, parte=0.40,
    regra='o primeiro feitiço de fogo de grau 2 ou mais que fere alguém acende o gás: tudo o que está na casa do alvo e a 1 casa leva 40% do dano dele, amigo e inimigo. Uma vez por luta; daí em diante, o chão engole o fogo',
    resposta='sair de perto antes; duas rodadas de vento levam o gás, e a chuva também', sinal='bolha que estala, cheiro de ovo'),
'floresta': dict(nome='a mata', puxa=('vida', 'espinho'), engole=('luz',), jeito='a folhada', de='fogo', grau=2, rodadas=3, conta=2,
    regra='feitiço de fogo de grau 2 ou mais deixa a casa do alvo acesa por 3 rodadas, e com vento ela anda 1 casa por rodada. Dois desses sem chuva nem água, e a mata pega depois da luta: madeira e erva a zero, e os bichos fogem',
    resposta='água de feitiço ou chuva apaga a casa, e desfaz a conta', sinal='folha seca que quebra'),
'campo': dict(nome='o descampado', puxa=('vento', 'som'), engole=('sombra',), jeito='o descampado', de='raio', grau=2,
    regra='o feitiço de raio de grau 2 ou mais vai em quem está mais alto (quem voa; depois, quem está no alto), seja quem for o alvo pedido',
    resposta='descer; ficar entre os outros', sinal='nada entre você e o céu'),
'serra': dict(nome='a serra', puxa=('terra',), engole=('água',), jeito='a pedra solta', de=('som', 'terra'), grau=3, peso=(1.0, 0.10),
    regra='feitiço de som ou de terra de grau 3 ou mais solta pedra na casa do alvo: quem já agiu na rodada apanha e vai ao chão, os outros saem',
    resposta='agir depois; não ficar ao pé de quem o mago mira', sinal='seixo que rola sozinho'),
'caverna': dict(nome='a gruta', puxa=('sombra', 'som'), engole=('vento', 'luz'), jeito='o ar e o eco', de=('fogo', 'som'), grau=1, conta=3, eco=0.5,
    regra='do terceiro feitiço de fogo em diante falta o ar: todos perdem 1 de fôlego por rodada. E o feitiço de som volta na rodada seguinte, pela metade, em quem estiver na casa do alvo, seja quem for',
    resposta='feitiço de vento devolve o ar; sair da casa antes que o eco volte', sinal='a chama se deita'),
'ruína': dict(nome='a ruína', puxa=('podridão', 'sal'), engole=('vida',), jeito='o que está embaixo', de=('sangue', 'podridão'), grau=3, morto='esqueleto',
    regra='feitiço de sangue ou de podridão de grau 3 ou mais levanta um morto daquele chão, uma vez por luta, contra quem lançou',
    resposta='feitiço de sal ou de luz antes, na mesma luta: o chão se aquieta', sinal='osso que não é de bicho'),
'povoado': dict(nome='o povoado', puxa=('elo',), engole=('podridão',), jeito='o telhado', de='fogo', grau=2, chance=3, rodadas=4, conserto=20,
    regra='feitiço de fogo de grau 2 ou mais: 1 em 3 de pegar numa casa. Se queimar 4 rodadas, o dono traz a conta',
    resposta='água de feitiço ou chuva apaga; cada vizinho que gosta de você tira 1 rodada do fogo', sinal='alguém na janela'),
'oficina': dict(nome='a oficina', puxa=('fogo',), engole=('gelo', 'água'), jeito='o fogo da casa conhece o dono', de='fogo', grau=1, obras=10,
    regra='o fogo de inimigo contra quem já forjou 10 peças na vida e luta na sua oficina: metade, uma vez por rodada. A outra metade a forja guarda, e a obra aberta ali fica com mais fome de fogo no sorteio dela',
    resposta='apagar a forja primeiro (feitiço de água): o dono perde isso', sinal='a brasa sobe sem fole'),
'rio': dict(nome='o rio', puxa=('água',), engole=('fogo',), jeito='a corrente', de='empurra', grau=1,
    regra='todos têm os pés na água: feitiço que empurra leva 1 casa a mais, rio abaixo; enxurrada e aguaceiro custam 1 de Mana a menos',
    resposta='sair da água; firmar o pé', sinal='a margem mole'),
'santuário': dict(nome='o santuário', puxa=('luz', 'sal'), engole=('podridão', 'sangue'), jeito='a casa ouve', de='pacto', grau=2,
    regra='feitiço do pacto de grau 2 ou mais funciona ali, mas a dívida sobe em dobro, e o sacerdote saberá quem foi. Quem cai ali, de qualquer lado, não morre de sangrar',
    resposta='lutar na porta', sinal='vela acesa sem ninguém'),
'neve': dict(nome='a neve', puxa=('gelo',), engole=('fogo', 'vida'), jeito='o degelo', de='fogo', grau=1,
    regra='feitiço de fogo derrete a casa do alvo (encharca quem está), e na rodada seguinte ela gela: prende quem ficou',
    resposta='andar', sinal='a neve que afunda sem ranger'),
}
DE_MOLDE = {'cripta': 'ruína', 'castelo': 'ruína', 'ruína': 'ruína', 'mina': 'caverna', 'toca': 'caverna', 'covil': 'caverna'}
CASA = ('oficina', 'santuário', 'rio', 'neve')      # o que o Mestre pode dizer no cenário da luta ("chao": "oficina"), além de todos os outros
CENA_TETO, CENA_TETO_CHEFE = 0.20, 0.08             # o que o cenário tira de um corpo de uma vez: a fração do PV máximo

# ---------- O CÉU (4), só a céu aberto ----------
CEU = {
'chuva': dict(nome='a chuva', puxa=(), engole=('som',), alcance=('som', 4), regra='apaga em 1 rodada a casa acesa; feitiço de som não passa de 4 casas'),
'vento': dict(nome='o vento', puxa=('vento',), engole=('veneno',), regra='sopra para um lado: a casa acesa e a névoa andam 1 casa por rodada para lá'),
'neblina': dict(nome='a neblina', puxa=('sombra', 'água'), engole=('luz', 'raio'), alcance=(None, 4), regra='feitiço mirado não passa de 4 casas, e quem lança mostra onde está: a flecha o acha'),
'sol': dict(nome='o sol alto', puxa=('luz',), engole=('sombra',), quando='limpo, nos blocos do meio do dia', regra='um lado tem o sol na cara: cego dura 1 turno a mais nele'),
'noite': dict(nome='a noite', puxa=(), engole=(), quando='no escuro da noite', regra='feitiço de luz ou de fogo mostra quem o lançou até o fim da rodada seguinte, e cega 1 turno a mais quem vê no escuro'),
'inverno': dict(nome='o inverno', puxa=('gelo',), engole=('vida',), quando='a estação, com qualquer céu', regra='feitiço de água vira gelo no chão: quem anda para aquela casa na rodada seguinte testa Agilidade contra 24, ou cai'),
'lua': dict(nome='a lua cheia', puxa=('mente', 'sorte'), engole=(), quando='na cheia, à noite, céu limpo', regra='feitiço de mente que não pega procura outro: o mais perto do alvo, de qualquer lado'),
}
VISTO = 4                               # quanto do escuro (ou da neblina) o tiro recupera contra quem se mostrou lançando
GELO_CONTRA = 24

# ---------- OS LUGARES QUE PUXAM (5): sinal: o que se nota sem saber · ensina: o feitiço que se aprende ali · contra: o que o lugar estraga ----------
PUXA = {
'som': dict(sinal='três notas, sem igreja que as toque', ensina='sino-de-guerra', contra='calado ali dura 1 turno a menos'),
'vento': dict(sinal='a tocha se deita para o mesmo lado, onde quer que se entre', ensina='rédea-do-vento', contra='o peso é engolido: pesado ali não pega', engole=('peso',)),
'sangue': dict(sinal='água vermelha, e gosto de ferro no ar', ensina='ferida-trocada', contra='cura de feitiço ali estanca, e não fecha ferida'),
'água': dict(sinal='o ribeiro faz curva para passar perto de quem chora', ensina='enxurrada', contra='feitiço de fogo ali custa 1 de Mana a mais'),
'vida': dict(sinal='toco cortado no outono, com folha na primavera', ensina='enquanto-eu-rezar', contra='a podridão é engolida', engole=('podridão',)),
'espinho': dict(sinal='uma roseira que ninguém rega, e ninguém poda duas vezes', ensina='carrapicho', contra='quem salta ali sai com espinho (2% do PV)', espinho=0.02),
'sal': dict(sinal='carne que não estraga nem no balcão', ensina='risco-de-sal', contra='poção e pedra de feitiço que se terminam ali saem uma categoria abaixo'),
}
JANELA = 28                             # os dias em que o que se larga num lugar ainda conta
VEZES = 3                               # a vez que acorda o lugar
ACORDA_DIAS = 7
BEBE_GRAU = 3                           # daqui para cima o feitiço alimenta o chão (e fora dali deixaria resto)
ESTUDO_LUGAR = 1.5                      # os blocos de sempre, e mais metade; metade deles à noite
NODOA_DIAS = 28
MUNDO_LANCA = 0.10                      # por lugar e por semana: alguém que não é o jogador larga ali magia forte
MUNDO_ANO = 3                   # lugares que o mundo acorda sozinho num ano, no máximo

# ---------- A PORTA É UMA BALANÇA (10) ----------
PESO = {'pessoa': 10, 'bicho': 5, 'cão': 8}
LASTRO, LASTRO_CARGA = 15, 5            # quanto a pedra pesa na marca, e na carga
LASTRO_DE = 3                           # as unidades de matéria comum de que se faz
LASTRO_MATERIAS = ('pedra:0', 'metal:0')
LASTRO_ATE = 8                          # quantas cabem numa marca
CARGA_SEMANA = 12
PORTEIRO_PRATA = 40
PORTEIRO_DIAS = 128                      # os dias da entrada até a notícia dele, se ninguém pousou lastro antes
MARCAS_BASE = 2                         # e mais a mão

# ---------- COMO SE DESCOBRE (12) ----------
OLHO = 30                               # a Percepção ou a Sabedoria de quem nota o sinal
# {papel de quem conta: as páginas que ele sabe}
CONTA = {'caçador': ('fogo@brejo', 'fogo@floresta'), 'lenhador': ('fogo@floresta',), 'mineiro': ('fogo@caverna', 'som@caverna'), 'lavrador': ('terra@serra', 'raio@campo'), 'barqueiro': ('vento@vento', 'água@rio'), 'sacerdote': ('sangue@ruína', 'luz@santuário'),
         'coveiro': ('sangue@ruína',), 'pastor': ('terra@serra', 'raio@campo'), 'ferreiro': ('fogo@oficina',), 'druida': ('vida@floresta', 'gelo@inverno', 'gelo@neve'), 'mago': ('sombra@neblina', 'luz@sol', 'mente@lua'), 'taverneiro': ('fogo@povoado',)}
CONTA_OPINIAO = 2                       # a opinião de quem conta de graça; sem ela, paga-se
CONTA_PRATA = 4

# ---------- o que chega aos poucos (16), pela fila comum: k, miúda, dias desde a entrada, só se faltar a página, onde, a notícia ----------
CHEGA = (
    ('gas', True, 6, 'ess/fogo@brejo', 'brejo', 'um carvoeiro chegou chamuscado do brejo: "eu só acendi o cachimbo"'),
    ('eco', True, 40, None, 'som', 'um pastor conta que gritou no ermo, e ouviram em casa, a duas léguas'),
)
MARCO_ACORDA = 'elementos/%s'           # mundo.oculto: o livro de cada lugar
