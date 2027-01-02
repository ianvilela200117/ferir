"""tabelas_ramos_rua.py — (variedade, área 10, segunda leva) balcão, folha, conta e jura: os sete lados ligados, a tela deles e o que o mundo precisa saber.
Chave e altar são da terceira leva: tabelas_ramos_altar.py."""

FEITOS = ('fianca', 'novidade', 'selo', 'folha_rasgada', 'propria_conta', 'conta_alheia', 'cobra_jura')

TELA = {
 'fianca': ('`ramos.py fianca PESSOA`: por 14 dias, quando ela pedir algo a quem gosta mais de você que dela, vale a sua opinião (até +6). Um por vez a cada 14 dias',
            'peça sua com defeito da matéria não passa na loja',
            'se o seu afiançado for preso, sumir ou morrer no prazo, você paga o que faltou em 28 dias: em prata (até 60, `ramos.py fianca paga`) ou em 2 blocos de serviço (`ramos.py cumpre`)',
            '`ramos.py fianca lugar LUGAR`: até três lugares onde o seu nome vale +2 na fala'),
 'novidade': ('`ramos.py troca PESSOA`: uma notícia que chegou aqui há até 14 dias vale até 12 de prata da bolsa dela (a cada 28 dias). `ramos.py novidade solta TEXTO`: a cada 56, faz do que você disser uma notícia',
              'quem o conhece não se abre: pedido grande ou absurdo seu sai com −4',
              'a cada 28 dias levar uma verdade aonde ela dói (`ramos.py troca PESSOA`)',
              '`ramos.py novidade leva LUGAR`: a notícia mais nova daqui chega lá hoje (a cada 14 dias)'),
 'selo': ('na luta, `NOME: selar` (sem gastar ação, uma vez por luta): um feitiço que já saiu nesta luta não se lança por 2 rodadas, por ninguém, você também',
          'não lança feitiço no osso (sem a Mana inteira)',
          'o que lhe trazem para calar, você cala ou guarda (chega como pergunta; `ramos.py sela`, no lugar)',
          '`ramos.py sela PEÇA` (2 blocos): a essência dela dorme até você `ramos.py soltar PEÇA`'),
 'folha_rasgada': ('na luta, `NOME: arrancar o feitiço` (1 vez ao dia): lança o último feitiço que viu, pelo dobro da Mana; 1 em 4 cai na criatura mais perto do alvo',
                   'não lança feitiço longo (o que canaliza)',
                   'a cada 28 dias abrir uma coisa que estava fechada (o Mestre confirma)',
                   'ao arrancar, o inimigo que lançou fica com a boca vazia: perde o turno seguinte'),
 'propria_conta': ('na luta, `NOME: pago eu` (sem gastar ação, uma vez por luta): o seu fôlego e a sua Mana voltam ao cheio; o seu PV máximo perde 5% (soma até 20%) até 7 noites em cama',
                   'dos seus: o PV máximo preso, que nenhuma cura devolve',
                   'a cada 28 dias pagar algo que não era seu (`ramos.py compra PESSOA PRATA`, de 5 para cima)',
                   '`ramos.py compra divida PESSOA`: a dívida de quem está aqui passa para você'),
 'conta_alheia': ('na luta, `NOME: paga PESSOA` (sem ação, uma vez por luta): o mesmo, e quem paga é alguém que gosta muito de você (afeto 20+): 7 dias de cansaço. Não a mesma em 91 dias',
                  'ninguém passa de 40 de afeto por você',
                  'nunca mentir a quem pergunta "foi você?"',
                  '`ramos.py contrato PESSOA`: uma que aceite paga por você um ano, sem os 91 dias'),
 'cobra_jura': ('`ramos.py jura A,B paz|fica`: duas pessoas juram diante de você (até 3 vivas). Quando uma quebra, você sabe quem e onde (`ramos.py jura` lista)',
                'não perdoa: jura quebrada se cobra em 28 dias (`ramos.py jura cobra N`) ou é falta',
                'a cada 91 dias ouvir uma jura de graça (`ramos.py jura A,B ...`)',
                'na luta, `NOME: cobrar a jura de X` (sem gastar ação, uma vez por jura): quem a quebrou fica com −1 no acerto e na Defesa por 2 rodadas'),
}

FOLHA_TIRA = 2         # as ações que o arrancado perde, no remate
CONTA_PCT = 5          # o PV máximo que cada "pago eu" prende (soma até CONTA_MAX)
CONTA_MAX = 20
NOVIDADE_PRATA = 12
NOVIDADE_DIAS = 28
COBRA_PENA = dict(acerto=1, defesa=1)      # com 2 e 2 media +7,0 no 1x1, no teto do remate
PROMESSA_CARA = 30      # a missão com paga disto para cima é a promessa cara

