#!/usr/bin/env python3
"""tabelas_cena.py: MOTOR 10, A VARIEDADE, área 11: O CHÃO QUE SE USA e o que se quer da luta (o desenho: projeto/etapa_variedade/areas/11_luta.md, §2, §3, §9).

AS CINCO PERGUNTAS
O que faz de diferente? Antes de bater se olha: o que há no chão, quem já agiu, o que está atrás de quem se empurra. O lento ganha uma arma (o que cai só pega quem já gastou a vez), e a luta pode
ser para passar, segurar a porta ou pegar vivo, não só para matar.
Quando é ruim? Quase toda coisa pega dos dois lados e se gasta; mexer custa a ação que era um golpe; a ponte cortada fecha a volta; o objetivo cumprido larga o despojo.
Quem mais quer? O dono da coisa (taverneiro, moleiro, sacristão, tropeiro, as duas vilas), que cobra depois; o bando, que escolhe o ponto onde há o que lhe serve.
Com que combina ou briga? Estados e reações (área 2), a casa que arde (7), a essência oposta, que deixa atento; porta e ponte contra feitiço e tiro.
Que história conta? A da ponte que ele cortou, do sino que chamou a guarda, do moleiro que pede o pão de volta.

Os números que dão força a cada coisa moram só em COISA[k]['n']: é ali que se ajusta."""

FORCA_LIMPA = 85                  # quem tem tanta Força (ou é bicho grande) limpa andando o que barra
TETO_GENTE, TETO_CHEFE = .20, .08 # a lei 2: o dano de cena, por corpo e por rodada
BATE = .25                        # a lei 3: do golpe médio, por casa que faltou
PODA_ROBO = 0.6                   # o robô usa a coisa se o ganho passa de um golpe médio
MOSTRA = 3                        # coisas por luta (no corredor de uma casa, uma)
FUNDO = {'a janela': 1, 'o barranco': 1, 'a sacada': 1, 'a beira': 1, 'o poço': 2, 'a galeria aberta': 2, 'o penhasco': 3}


def _c(nome, ess, faz, sinal, n=None, acao=1, usos=1, nomes=None, oculta_em=(), bicho='', resposta='', verbo='mexer'):
    return dict(nome=nome, ess=ess, faz=faz, sinal=sinal, n=n or {}, acao=acao, usos=usos, nomes=nomes or {}, oculta_em=oculta_em, bicho=bicho, resposta=resposta, verbo=verbo)


COISA = {
    'braseiro': _c('o braseiro', 'fogo', 'espalha brasa na casa dele e em mais uma, para o lado que se mandar; quem está ali pega fogo, e quem entra também', 'o calor na cara',
                   dict(dura=3, incendio=3, queima=.08), nomes=dict(forja='a boca da forja', ermo='a fogueira', cripta='o fogareiro'), bicho='fera sem fogo no corpo não pisa em brasa', resposta='água, chuva, andar para longe'),
    'lustre': _c('a roda de velas', 'peso', 'cortada a corda, cai larga: a casa de baixo e as duas coladas, em quem já agiu', 'a corda amarrada na parede, longe do que ela segura',
                 dict(m=3.0, p=.20, tiro=8, cd=14), nomes=dict(estrada='o fardo na corda', mina='o balde do poço', oficina='a talha com o fardo', masmorra='a gaiola pendurada'),
                 bicho='não olha para cima', resposta='olhar para cima (`segurar`)'),
    'estante': _c('a estante', 'terra', 'tomba na casa do lado: o pego fica preso um turno e a casa fica barrada', 'está solta da parede', dict(preso=2, m=1.5, p=.20),
                  nomes=dict(forja='a pilha de barras', cripta='a parede de ossos', estrada='a carroça', mata='a pilha de lenha', adega='as pipas'), bicho='o grande passa por cima',
                  resposta='muita Força limpa andando; 1 ação limpa'),
    'porta': _c('a porta', 'passagem', 'trancada, corta a luta em duas', 'o ferrolho está deste lado', dict(madeira=4, ferro=8), usos=9,
                nomes=dict(castelo='a grade', mina='a porta de tábua', cripta='a laje de correr'), bicho='fera sem mão desiste', resposta='machado, malho, fogo'),
    'ponte': _c('a ponte de corda', 'passagem', 'cortada, cai com quem está em cima e separa os lados', 'a corda gasta no meio', dict(fundo=2, dias=28), acao=2,
                nomes=dict(estrada='a pinguela', masmorra='a passarela', castelo='a prancha', cidade='a prancha do moinho'), bicho='fera grande não pisa em ponte que balança',
                resposta='lutar na margem', verbo='cortar'),
    'vao': _c('a beira', 'vazio', 'quem é empurrado para lá fica pendurado, e alguém decide', 'o ar frio que sobe', dict(fundo={'1': .08, '2': .20, '3': .40}), acao=0, usos=9,
              nomes=dict(cidade='a janela', cripta='o poço', castelo='a sacada', serra='o penhasco', mina='a galeria aberta', rio='o barranco'), bicho='o que voa não cai',
              resposta='preso, enraizado ou pesado não se empurra'),
    'agua': _c('a água', 'água', 'balde em quem está perto, ou empurrar alguém para dentro: encharca e apaga', 'o reflexo no teto', dict(casas=2, rod=3), usos=2,
               nomes=dict(forja='a tina da têmpera', estrada='o riacho', cidade='o cocho', mina='a galeria alagada', taverna='o caldeirão'), resposta='não ficar na borda'),
    'atoleiro': _c('o lamaçal', 'terra', 'segura o pesado e atrasa o leve; não se mexe nele: leva-se alguém até ele', 'pegada funda e sozinha', dict(casas=2), acao=0, usos=9,
                   nomes=dict(serra='a neve funda', praia='a areia fofa', estrebaria='o esterco', mina='a lama da galeria'), oculta_em=('brejo', 'campo'), bicho='o do brejo passa',
                   resposta='dar a volta, ou pesar pouco'),
    'farinha': _c('os sacos de farinha', 'vento', 'rasgados, enchem o ar e cegam quem já agiu; e ar cheio perto de fogo estoura', 'tudo ali é branco, e ninguém acende cachimbo', dict(m=1.3, p=.14, rod=2),
                  nomes=dict(mina='o pó de carvão', forja='o pó de carvão', cripta='a cal', vila='a palha miúda'), bicho='perde o faro', resposta='água assenta; apagar o fogo antes'),
    'fole': _c('o fole', 'vento', 'sopra cinza quente para um lado: quem já agiu queima e fica cego 2 rodadas', 'o couro cheio de ar', dict(casas=2, m=1.5, p=.12, rod=2), usos=2,
               nomes=dict(cozinha='o abanador', masmorra='o respiradouro'), bicho='recua', resposta='quem ficou em `segurar` não cega'),
    'sino': _c('o sino', 'som', 'chama quem ouve, e ninguém escolhe quem vem', 'a corda gasta de mão', dict(guarda=3),
               nomes=dict(estrada='a trompa do pedágio', acampamento='a panela de alarme', masmorra='o gongo'), bicho='a fera se assusta', resposta='cortar a corda', verbo='tocar'),
    'esteio': _c('o esteio', 'terra', 'derrubado, o teto vem: três casas', 'estala; cai pó fino', dict(m=3.0, p=.20, casas=3), acao=2,
                 nomes=dict(mata='o pinheiro morto', ruína='a parede rachada', casa='a viga mestra'), oculta_em=('mina', 'ruína', 'floresta'), bicho='o cavador passa por baixo depois',
                 resposta='sair de perto', verbo='derrubar'),
    'mula': _c('a mula de carga', 'vida', 'espantada, arranca derrubando quem está no caminho; parte do bando vai atrás da carga', 'orelha para trás', dict(cd=26, m=1.5, p=.20),
               nomes=dict(vila='os bois', estrebaria='os cavalos', acampamento='a montaria do chefe'), bicho='fera com fome vai atrás dela', resposta='sair do caminho', verbo='espantar'),
    'vespeiro': _c('o vespeiro', 'veneno', 'derrubado, o enxame vai no outro lado e segue quem corre: pica até três, e ali eles não têm feitiço nem reação, e batem pior', 'o zumbido, e nenhum pássaro', dict(rod=3, acerto=3, pica=.05, bocas=3),
                   nomes=dict(cripta='o ninho de morcegos', brejo='a nuvem de mosquito', pomar='a colmeia'), oculta_em=('floresta',), bicho='o urso se entretém no mel',
                   resposta='ficar parado; água, chuva, inverno', verbo='derrubar'),
    'altar': _c('o altar', 'sal', 'a mão na pedra: quem tem morte no corpo não chega, e gente hesita', 'vela nova em lugar vazio', dict(rod=3, cd=24),
                nomes=dict(estrada='o cruzeiro', cripta='a pedra do santo', mata='a pedra de oferenda'), resposta='tiro, ou empurrar para fora'),
    'vagoneta': _c('a vagoneta', 'peso', 'solta, corre até achar corpo, joga-o 2 casas adiante, no chão, e para ali', 'o calço de madeira', dict(casas=6, m=3.0, p=.20, empurra=2),
                   nomes=dict(rua='o barril na ladeira', serra='a pedra solta', cais='o rolo de toras'), bicho='o grande a segura', resposta='sair do trilho', verbo='soltar'),
}
APELIDOS = ('mexer', 'virar', 'derrubar', 'cortar', 'tocar', 'trancar', 'abrir', 'espantar')

# tipo, habitat ou molde: (o que pode haver, na ordem do peso; a chance de haver ao menos uma)
ONDE = {
    'taverna': ('lustre braseiro estante porta vao agua', .9), 'casa': ('porta braseiro estante vao', .7), 'oficina': ('fole braseiro agua farinha lustre estante porta', 1.0),
    'rua': ('sino vagoneta vao mula agua estante', .6), 'quintal': ('porta agua mula estante braseiro', .8), 'estrada': ('mula ponte atoleiro estante lustre vao', .55),
    'floresta': ('vespeiro esteio atoleiro agua', .45), 'serra': ('vao vagoneta atoleiro ponte', .55), 'brejo': ('atoleiro agua vespeiro', .7), 'campo': ('atoleiro altar agua', .3),
    'caverna': ('vao agua esteio', .5), 'mina': ('esteio vagoneta farinha lustre ponte agua', .8), 'cripta': ('altar estante porta vao farinha', .7), 'ruína': ('esteio vao sino estante altar', .7),
    'toca': ('sino braseiro vao mula', .7), 'covil': ('vao agua esteio', .5), 'castelo': ('porta vao sino lustre braseiro ponte', .9)}
SALA = {'forja velha': 'fole', 'poço velho': 'vao', 'vagonetas': 'vagoneta', 'câmara alagada': 'agua', 'desmoronado': 'esteio', 'depósito': 'farinha', 'capela': 'altar', 'ossário': 'estante',
        'cozinha': 'braseiro', 'biblioteca caída': 'estante', 'pátio': 'sino', 'escada de caracol': 'vao', 'o poço': 'vao', 'despensa': 'farinha', 'canto dos ossos': 'estante',
        'salão do fogo': 'braseiro', 'lago escuro': 'agua'}
NA_OFICINA = ('fole', 'braseiro', 'agua', 'farinha')
FIXAS = {'vale_do_corvo': ('sino', 'agua', 'vagoneta'), 'ponte_da_cruz': ('ponte', 'altar'), 'castro_real': ('porta', 'sino'), 'castro_do_sal': ('mula', 'atoleiro'), 'pedra_verde': ('estante', 'agua'),
         'pinhal_do_ferro': ('farinha', 'vagoneta'), 'coval_do_vento': ('vao',), 'souto_negro': ('altar', 'sino'), 'varzea_da_nevoa': ('agua', 'vao'), 'bosque_do_urso': ('vespeiro', 'esteio'),
         'souto_das_aguas': ('agua', 'vespeiro'), 'penhascos_das_aguas': ('vao', 'vagoneta'), 'brejo_do_ferro': ('atoleiro', 'agua'), 'charneca_dos_sinos': ('altar', 'atoleiro'),
         'grutas_do_vento': ('vao', 'esteio')}

CONSERTA = {'porta': 14, 'sino': 14, 'estante': 14, 'lustre': 14, 'fole': 14, 'braseiro': 14, 'farinha': 14, 'vagoneta': 14, 'ponte': 28, 'altar': 28}      # o esteio, nunca
# a conta: o que se paga, em prata ou em blocos de trabalho
CONTA = {'ponte': dict(prata=12, blocos=4, materia={'metal': 3, 'madeira': 6}, dono='as duas vilas'), 'braseiro': dict(prata=8, blocos=2, dono='quem mora'),
         'estante': dict(prata=2, blocos=1, dono='o dono do que estava nela'), 'lustre': dict(prata=3, blocos=1, dono='o dono da casa'),
         'farinha': dict(prata=4, blocos=1, dono='o moleiro'), 'sino': dict(prata=3, blocos=1, dono='o sacristão'), 'porta': dict(prata=3, blocos=1, dono='quem mora'),
         'altar': dict(prata=0, blocos=4, dono='o sacerdote'), 'fole': dict(prata=4, blocos=1, materia={'couro': 1}, dono='o ferreiro')}
FECHA = {'ponte_da_cruz': 'estrada_pedra_verde_ponte_da_cruz'}
POR_PONTE = 'a ponte caída'
CONTA_DIAS, PREPARO_DIAS, FUNDO_DIAS = 7, 7, 2
PREPARO = {'lustre': dict(gasta=dict(corda=1), blocos=1, diz='o fardo na corda'), 'farinha': dict(gasta={'carvão': 1}, ou={'comida': 2}, blocos=1, diz='os sacos'),
           'estante': dict(gasta={}, blocos=1, diz='a estante, solta da parede'), 'porta': dict(gasta={'metal': 3}, blocos=2, diz='a porta reforçada com ferro', sempre=True),
           'sino': dict(gasta={'metal': 1}, blocos=1, diz='a panela de alarme')}

# ---------- a escada (uma novidade por vez) ----------
DEGRAU_MAX = 5

# ---------- o objetivo que não é matar ----------
OBJ = {
    'vencer': dict(nome='vencer', faz='a luta de sempre'),
    'passar': dict(nome='passar', faz='todos os seus 2 casas além do último deles (`atravessar`, uma corrida por rodada); sem despojo'),
    'segurar': dict(nome='segurar a porta', faz='6 rodadas sem nenhum deles passar de você e ficar; aí eles largam, sem despojo; eles forçam, e quem passa bate pelas costas'),
    'guardar': dict(nome='ninguém toca nele', faz='acabar a luta com ele de pé'),
    'tirar': dict(nome='tirar de lá', faz='`tomar` a coisa (2 ações) e voltar com ela'),
    'vivo': dict(nome='pegar vivo', faz='os marcados rendidos, nenhum morto'),
    'toque': dict(nome='antes que toque', faz='derrubar quem corre, antes de ele chegar'),
    'obra': dict(nome='terminar a obra', faz='5 pontos de trabalho (`trabalhar`) em 8 rodadas'),
}
OBJ_PONTOS, OBJ_PRAZO, OBJ_SEGURA = 5, 8, 6
OBJ_FORCA = 2                     # a rodada em que eles começam a forçar a linha de quem segura

# ---------- o que as páginas dizem ----------
def pagina(k):
    c = COISA[k]; t = f"{c['nome']}: {c['faz']}."
    if c['resposta']: t += f" Contra: {c['resposta']}."
    return t

# o que o ofício já sabe, sem página (molde ou ofício)
OFICIO_SABE = {'ferreiro': ('fole', 'braseiro', 'agua', 'farinha'), 'minerador': ('esteio', 'vagoneta', 'farinha'), 'caçador': ('atoleiro', 'vespeiro'), 'tropeiro': ('mula', 'ponte'),
               'sacerdote': ('altar', 'sino'), 'clérigo': ('altar', 'sino')}
