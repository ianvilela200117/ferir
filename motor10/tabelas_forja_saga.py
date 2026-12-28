#!/usr/bin/env python3
"""tabelas_forja_saga.py — A ETAPA DA VARIEDADE, ÁREA 4 (parte 2): A SAGA DA MÍTICA (os números e as frases).      (variedade)
A regra mora em forja_saga.py (chamado por forja_alta); o que não se diz ao jogador (onde ficam os lugares), em tabelas_segredo.OFICIOS.
O texto das regras: projeto/etapa_variedade/regras/04_saga.md.

AS CINCO PERGUNTAS
  Faz de diferente?   A única peça de categoria 6 que se faz: sete portas que se abrem no mundo (matéria, núcleo, fogo, lugar, saber, preço, palavra), sete vigílias
                      e um dado só no fim. Cada fogo dá uma coisa e nega outra; a peça tem presença de lugar e não se vende.
  Quando é ruim?      O preço se paga antes da primeira martelada e não volta; a vigília sem guarda se perde; abaixo da conta sai muda, menor ou solta; o braço
                      de grau 6 paga 12; o lugar e o fogo se gastam para sempre, mesmo na falha.
  Quem mais quer?     O rumor cresce a cada porta vista: o ladrão do estoque, a carta do reino, o rival que abre a saga dele e gasta um fogo e um lugar antes.
  Combina e briga?    O fogo casa ou briga com a família da matéria, o lugar com a do núcleo; opostos fazem a peça nascer partida (as duas presenças).
  Que história conta? Quem pagou, o que foi esquecido, a palavra dita na forja, o nome do fogo e o do lugar, escritos na peça.
"""
import tabelas_mundo as M

CD = 390; BLOCOS = 63; VIGILIA = 9; TETO = 68; MAO = 6; MAO_CHEIA = 8; PENA_MAO = -12; CAT = 5
FOGO_MAIS = 10; LUGAR_MAIS = 10; CASA_FAMILIA = 4; BRIGA = -6; PRECO = 12; CUSTA = 2
EFEITOS_SOLTA = 3      # os efeitos da que se solta: no máximo
LAJE = dict(blocos=2, cd=30)      # achar a laje da Rocha
SABER = dict(mestre=14, peca=10, erro=8, nucleo=12)
MUDA = 15; MENOR = 40; NUCLEO_CAT = dict(nasce=6, muda=5, menor=5)
PARADO = 2      # os blocos que o fogo aguenta parado e sem guarda no meio de uma vigília; mais que isto, ela se perde
CADA_RIVAL = 91; ENTRE_SAGAS = 5 * M.ANO; RIVAL_ESPERA = 2 * M.ANO
MESTRE_BLOCOS = 28; PECA_BLOCOS = 3; NOITES = 14; DESFAZ_BLOCOS = 9; MAO_DO_MESTRE = 8

PORTAS = ('materia', 'nucleo', 'fogo', 'lugar', 'saber', 'preco', 'palavra')
PORTA_NOME = dict(materia='a matéria', nucleo='o núcleo', fogo='o fogo', lugar='o lugar', saber='o saber', preco='o preço', palavra='a palavra')
SEM_PORTA = 'saber'      # a única porta que pode ficar fechada (vale 0)

SABERES = dict(mestre='a Mão que Já Fez', peca='a Peça Aberta', erro='os Três Erros', nucleo='o que o Núcleo Conta')

PRECOS = dict(
    anos=dict(diz='doze anos do corpo dele', faz='envelhece 12 anos; cada presença usada envelhece mais 1'),
    mao=dict(diz='a mão esquerda', faz='sem escudo, arma de duas mãos pesa −12, e −4 na técnica da forja (−2 com ajudante)'),
    nome=dict(diz='o nome de quem fez', faz='perde metade da fama, e a peça não diz quem a fez'),
    saber=dict(diz='o saber de fazer outra', faz='nunca mais forja acima da Épica, nem conserta, reforja ou desfaz esta'),
    quem=dict(diz='quem mais gosta dele', faz='essa pessoa o esquece: o afeto vai a zero'),
    obra=dict(diz='a melhor obra que ele fez', faz='a peça entra no fogo e não volta'))
PODE_OUTRO = ('anos', 'mao')      # alguém com 60 de afeto, ali, pode pagar
AFETO_PAGA = 60
ANOS_PRECO = 12

PALAVRAS = dict(
    alguem='para uma pessoa: morta ela, a peça dorme 91 dias',
    lugar='para este lugar: aqui descansa 14 dias em vez de 28; em outro a presença não vem',
    contra='contra um alvo: cumprida a palavra, a muda acorda; a que já nasceu acordada vira Lendária de vez',
    todos='para todos: sem outra regra na peça acordada',
    calada='calada: sem outra regra na peça acordada')
# o que acorda a muda de cada palavra (o jogo vê a luta; o Mestre confirma a cena com `saga cumpre IID sim`)
MUDA_PEDE = dict(
    alguem='a pessoa da palavra cair numa luta do seu lado e sair viva',
    lugar='você vencer uma luta no lugar da palavra, com ela em uso',
    contra='o alvo da palavra ser vencido',
    todos='ela ser levada a três povoados diferentes que peçam por ela (em cada um, `saga cumpre IID sim`)',
    calada='alguém a erguer quase morto: numa luta, golpear com menos de um quarto do PV e sair vivo')
POVOADOS = 3                             # quantos povoados a muda `todos` atende
CARTA_PRAZO = 14                         # dias para responder a carta do reino
CARTA = dict(dias=28, jurar=150, recusar=200)
RIVAL_CD = (30, 32); RIVAL_RANCOR = 30     # atrasar (Astúcia) e roubar (Agilidade); quem falha é percebido
RIVAL_ENTRE_TRATOS = 7                   # um trato com o rival por semana; custa 1 bloco

# da: o que o fogo dá · nega: o que nega · resposta: como se enfrenta a peça dele
FOGOS = dict(
    velho=dict(nome='o Fogo que Não Apagou', epiteto='do Fogo Antigo', ess='tempo', come=1, da='nao_quebra',
               diz_da='não perde durabilidade', diz_nega='nunca muda: não ganha outra essência nem cresce', diz_resposta='quem a estudou uma vez a conhece para sempre (o Mestre julga)',
               boato='uma brasa que come um carvão por dia e nunca apagou', mata='morre de fome; na chuva sem coberta, o Mestre julga', outro='só levando a brasa outra vez de onde ela veio'),
    raio=dict(nome='o Fogo Caído', epiteto='do Raio', ess='raio', dias=3, da='primeiro',
              diz_da='quem a leva age primeiro na primeira rodada', diz_nega='debaixo de teto ela vale uma categoria menos', diz_resposta='leve a luta para dentro de casa',
              boato='fogo que cai com a chuva onde o ferro se ergue', mata='dura três dias (debaixo de teto, o Mestre julga)', outro='só com outro raio'),
    fera=dict(nome='o Fogo Vivo', epiteto='do Fogo Vivo', ess='fogo', come=2, da='acesa',
              diz_da='nunca escurece onde ela está', diz_nega='não se esconde (o Mestre julga)', diz_resposta='água a cala por três rodadas (o Mestre julga)',
              boato='um fogo que tem nome e come carvão', mata='morre de fome; três dias sem ninguém falar com ele, o Mestre julga', outro='só com outro núcleo do fogo vivo, ou com quem o tem'),
    dragao=dict(nome='o Sopro Pedido', epiteto='do Sopro', ess='fome', dias=1, da='medo',
                diz_da='quem começa a luta contra ela testa a coragem', diz_nega='todo dragão sabe onde ela está (o Mestre julga)', diz_resposta='quem já encarou um dragão não treme (o Mestre julga)',
                boato='sopro de dragão, pedido, aguentado ou tirado do núcleo', mata='dura um dia', outro='só com outro sopro, ou outro núcleo de dragão'),
    pira=dict(nome='o Fogo da Pira', epiteto='da Pira', ess='luz', dias=7, da='conselho',
              diz_da='uma vez a cada 28 dias o morto responde', diz_nega='não fere quem o morto amou (o Mestre julga)', diz_resposta='uma mentira sobre o morto a apaga (o Mestre julga)',
              boato='o fogo da pira de quem gostava do ferreiro', mata='dura sete dias (mentira sobre o morto perto, o Mestre julga)', outro='só de outra pira'),
    frio=dict(nome='a Luz do Brejo', epiteto='da Luz Fria', ess='sombra', dias=28, da='sem_rastro',
              diz_da='quem a leva não deixa rastro (o Mestre julga)', diz_nega='ao meio-dia é ferro comum', diz_resposta='duele com ela ao meio-dia',
              boato='uma luz fria que só vem a quem anda de costas', mata='dura vinte e oito dias (ao sol, o Mestre julga)', outro='só andando de costas outra vez'))

FORJAS = dict(
    caldeiras=dict(nome='as Caldeiras Mansas', ess='fogo', lei='dois na tenaz: um guarda junto', boato='umas caldeiras onde a água ferve sem lenha'),
    rocha=dict(nome='a Rocha dos Penhascos', ess='raio', lei='só se bate com vento, chuva ou neve', boato='uma laje alta nos penhascos, onde o raio volta'),
    sinos=dict(nome='o Chão dos Sinos', ess='som', lei='a palavra dele não pode ser calada', boato='um chão onde um sino toca sem badalo'),
    cratera=dict(nome='o Buraco da Estrela', ess='vazio', lei='obra à vista de todos: o rumor vai ao máximo', boato='o buraco que uma estrela abriu'))
MODO_DIZ = dict(uma='com uma presença', inteira='inteira: uma presença só, que descansa 14 dias em vez de 28 e cobra em dobro', partida='partida: duas presenças, que se alternam, e ele não escolhe a da vez',
                partida1='partida, mas as duas metades dão a mesma presença')

VIGILIAS = [
    ('a palavra', 'quem ele deve algo pede outro nome para a peça', 'repete o dele na cara de quem pede (rancor +15; sem ninguém perto, fama −2)', 'diz baixo'),
    ('a matéria', 'falta um dedo de matéria', 'mais uma unidade da matéria no fogo', 'fecha com o que há'),
    ('o fogo', 'o fogo pergunta o que come', 'dá o dobro do que falta (2 de carvão)', 'dá o justo'),
    ('o lugar', 'o lugar mostra o que se vai perder', 'olha, diz e deixa 20 de prata ali', 'manda embora'),
    ('o núcleo', 'o núcleo fala com uma voz', 'responde (o núcleo nasce inquieto: grau 2 de 4)', 'cala (grau 1 de 4)'),
    ('o preço', 'os três preços são mostrados outra vez', 'paga também o mais pesado dos que sobraram', 'o outro basta'),
    ('o saber', '"aqui os outros param"', 'mais um calor (25% do PV dele e de quem segura a tenaz)', 'tira agora')]

PRESENCA_DE = {}
for _es, _k in ((('terra', 'gelo', 'peso', 'espinho'), 'porta'), (('sangue', 'fome', 'fogo', 'som'), 'de_pe'), (('mente', 'elo', 'tempo', 'luz'), 'selo'),
                (('água', 'raio', 'vento', 'sal'), 'ceu'), (('podridão', 'vida', 'veneno', 'sorte'), 'volta_dos_seus'), (('sombra', 'silêncio', 'vazio', 'passagem'), 'esquecida')):
    for _e in _es: PRESENCA_DE[_e] = _k

# o rumor: o que acontece a cada degrau (uma vez cada)
RUMOR = {
    1: 'Um cachorro não chega perto da oficina; na casa, dois tiveram o mesmo sonho.',
    2: 'Um ferreiro velho pergunta qual porta ainda falta. Conte (`forja_alta.py saga velho conta`: ele diz os três erros, e o rumor sobe 1) ou mande embora (`saga velho manda`: os erros vão com ele).',
    3: 'Um ladrão veio atrás do que há de melhor guardado.',
    4: 'Chega carta do reino sobre a obra: a resposta está na caixa.',
    5: 'Três noites seguidas, bichos da mesma raça do núcleo rondam.',
    6: 'Já se sabe o lugar: há gente esperando lá.',
    7: 'Uma coluna de luz. Em sete dias os reinos sabem.'}
