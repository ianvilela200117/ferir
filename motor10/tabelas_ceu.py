"""tabelas_ceu.py — MOTOR 10: OS NÚMEROS DO CÉU DO DIA (a equipe do Dia 310, frente CÉU). A regra mora no ceu.py.

O céu não tem conta própria: ele só ESCOLHE qual dos tempos que o motor já conhece vale agora (tabelas.TEMPO: o tiro, o passo, o fôlego; tabelas_feiticos.COMBINA: o molhado com
o raio, o gelo e o fogo). Aqui fica só o que é dele: de quantos em quantos dias cada tempo vem, a que horas cai, quanto dura, em que rodadas da luta ele pesa, e o céu de cada tradição.

O FREIO saiu da medida (quem nasce, nível 5, contra o guarda de sempre, e o par contra o par de guardas; metade das lutas começa longe e metade perto): a luta inteira de neblina tirava 24
pontos de vitória do arqueiro, e a lama desde a primeira rodada dava 31 ao mago que começa perto. E a neblina do feitiço (a flecha só acha alguém até 3 casas), mesmo só por duas rodadas,
tirava 21 do par de arqueiros: por isso a do céu é mais rala. Com o freio, em pontos de vitória (de 500 a 3.000 lutas por casa, com as mesmas sementes em cada céu):
  chuva até −13 em quem atira ou mira feitiço (quem lança granizo, quase nada: no molhado o gelo prende; o par de magos com a faísca, −16: no molhado ele perde também o fogo) · vento −2 a −9 · neblina −2 a −10 (só nas duas primeiras rodadas) · lama −2 a +9 (de perto, só da 2ª rodada em diante) · calor −1 a +5.
Quem luta de aço e de perto quase não sente: por isso o céu é decisão de quem atira, lança, caça ou viaja.
"""

ESTADOS = ('limpo', 'chuva', 'vento', 'neblina', 'lama', 'calor')      # o limpo e os cinco tempos (os nomes são os do tabelas.TEMPO)

# ---------- O DIA ----------
# o tipo do dia de cada terra, por estação (em cem dias). A lama não se sorteia: é o que a chuva deixa
DIAS = {
    'primavera': dict(limpo=30, chuva=36, vento=16, neblina=14, calor=4),
    'verão':     dict(limpo=38, chuva=22, vento=12, neblina=6, calor=22),
    'outono':    dict(limpo=27, chuva=34, vento=20, neblina=19, calor=0),
    'inverno':   dict(limpo=31, chuva=28, vento=20, neblina=21, calor=0),
}
# (os blocos em que o tempo pode começar, quantos blocos ele pode durar): 0 madrugada, 1 alvorada, 2 manhã, 3 tarde, 4 entardecer, 5 noite. Nunca passa da meia-noite
JANELA = {
    'chuva':   ((0, 1, 2, 3, 4), (2, 3, 4)),
    'vento':   ((1, 2, 3, 4), (2, 3)),
    'neblina': ((1,), (1, 2)),               # só na alvorada e na manhã: à tarde ela já abriu, sempre
    'calor':   ((2, 3), (2,)),               # as horas de sol
}
LAMA = 2                    # os blocos de lama que a chuva deixa quando para
NOME_PUXA = {'névoa': ('neblina', 1.5), 'vento': ('vento', 1.5), 'águas': ('chuva', 1.3)}      # a terra cuja cidade tem isto no nome: aquele tempo vem mais (vezes o peso do dia)
OLHA = 6                    # até quantos blocos à frente a promessa olha (um dia)
AMANHA = 5                  # ... e, de tantos em diante, se já é o outro dia, ela diz "amanhã" (às 12h, "chuva, para à tarde" era a tarde do dia seguinte)

# ---------- NA LUTA ----------
FREIO = {'neblina': dict(ate=2, casas=6), 'lama': dict(de_perto=2)}      # a neblina cobre as duas primeiras rodadas, e nela se atira até 6 casas (na do feitiço, até 3); a lama só pega da 2ª em diante, se a luta não começa longe
LONGE = 6                   # a luta que começa a tantas casas ou mais é "de longe" (tabelas.INICIO: longe 8, perto 3, colado 1)
MANA_MENOS = 1              # no céu da tradição, cada feitiço dela custa isto a menos na luta (nunca abaixo de 1)
TRADICAO = {'chuva': 'verde', 'neblina': 'pacto', 'vento': 'arcano', 'calor': 'fé'}      # o céu de cada tradição
FE_ALVORADA = 1             # e a fé tem também a primeira luz: a alvorada (bloco 1) de céu limpo
NAO_PERDE_MIRA = {'raio': 'chuva'}      # o elemento que não perde a mira neste tempo (o raio corre na água): os −4 da chuva não pesam nele

# ---------- O QUE A MESA DIZ ----------
DIZ = {'limpo': 'limpo', 'chuva': 'chuva', 'vento': 'vento forte', 'neblina': 'neblina', 'lama': 'limpo, o chão em lama', 'calor': 'calor forte'}
QUANDO = ('de madrugada', 'na alvorada', 'de manhã', 'à tarde', 'ao entardecer', 'à noite')
PARA = {'chuva': 'para', 'vento': 'acalma', 'neblina': 'abre', 'lama': 'seca', 'calor': 'refresca'}      # como cada tempo acaba, quando o céu fica limpo
VEM = {'chuva': 'chove', 'vento': 'venta', 'neblina': 'a neblina desce', 'calor': 'esquenta'}            # como cada tempo chega
