"""tabelas_ramos_altar.py — (variedade, área 10, terceira leva) as perguntas `chave` (Chave de Casa, sem Telhado) e `altar` (Altar, Adro): o que está ligado, a tela e os números."""

FEITOS = ('chave_casa', 'sem_telhado', 'altar', 'adro')

DONO = ('senhor', 'nobre', 'mercador', 'mestre de guilda')      # quem pode ser o dono da chave
SERVEM = ('sacerdote', 'curandeiro', 'benzedeira')              # quem não serve ao interdito
PROIBE = ('sangue', 'fome', 'podridão')                         # a essência que o templo não aceita em quem é do Altar (a sombra já adormece o lado: é a oposta)

ENTRA_DIAS = 14        # a cada quantos dias a chave abre a porta de alguém
SOLTA_DIAS = 28        # de quantos em quantos dias a guarda o larga (o dono fala, o povo esconde)
CAIU_DIAS = 28         # caiu o dono: dias até poder servir outro
ORDEM_PAGA = 1         # a prata do dono por ordem feita com ele à vista (da bolsa dele; provas_ramos_altar.py valor)
TIRA = 10              # o que a ordem ruim tira do devedor, no máximo
ANUNCIO_DIAS = 56
ANUNCIO_PRAZO = 7
ANUNCIO_PENA = -2      # a mão que avisa: todos olham, e todo furto fica mais difícil enquanto o aviso corre
ANUNCIO_DE = 40        # só se anuncia contra quem tem ao menos isto na bolsa
POVO_DIAS = 91         # quanto tempo o povo o esconde depois do furto dito
TETO = 40              # a prata que o sem Telhado guarda
POBRE = 25             # quem tem menos que isto é pobre
ACHADO = 4             # 1 em N: quem recebeu é achado, e paga
INTER_CADA = 56
INTER_DURA = 91
INTER_ERRO = {1: 3, 2: 6}      # com N sinais do segredo, 1 em X o fato é falso; com o segredo inteiro, nunca
INTER_FALA = 6
INTER_CORAGEM = -2
VOLTA_DURA = 28        # o interdito que cai em você
ASILO_CADA = 91
ASILO_DURA = 7
ASILO_CORAGEM = -2
REPARTE_CADA = 7
RUA_CADA = 91
OFERTA_CADA = 56
OFERTA = 12
REPARTE_USOS = {False: 1, True: 2}      # `repartir`, vezes por luta

TELA = {
 'chave_casa': ('`ramos.py dono PESSOA` (senhor, nobre, mercador ou mestre de guilda que não lhe queira mal): você serve a essa pessoa. Onde ela mora: `ramos.py entra PESSOA` (1 bloco, a cada 14 dias, sem teste) entra na casa de quem tem menos prata que ela e traz um sinal do que esconde; `ramos.py pouso` dá cama e prato de graça; e, se a guarda o segurar ali, `ramos.py dono solta` (a cada 28 dias)',
                'não tira bolsa de ninguém por conta própria (`manha.py furtar` recusa)',
                'a cada 28 dias o dono manda uma ordem (`ramos.py ordem`, 2 blocos, paga 1 de prata), e 1 em 3 é contra alguém do lugar. Se o dono morrer, mudar ou deixar de gostar de você, a chave cai: três pessoas de lá pensam 1 pior, e outro dono só em 28 dias. Largar por querer é falta',
                '`ramos.py dono segredo`: o que o dono esconde; e uma vez você o larga sem falta'),
 'sem_telhado': ('`ramos.py anuncia PESSOA` (a cada 56 dias; quem tem 40 de prata ou mais): você diz em voz alta de quem vai tirar. Tirou em 7 dias (`manha.py furtar`, com −2 enquanto o aviso corre): por 91 dias o povo dali lhe dá cama e prato (`ramos.py pouso`) e o esconde da guarda que o segurar (`ramos.py some`, a cada 28 dias)',
                 'não guarda mais de 40 de prata: no fim do dia, num povoado, o que passa vai para quem tem menos ali. Com oficina sua, o que o lado abre dorme',
                 'dar metade do que tirou assim a quem tem menos de 25 de prata ali (`ramos.py da PESSOA`), em 28 dias. 1 em 4 vezes acham com quem está: a prata volta ao dono e quem a recebeu pensa 3 pior de você',
                 '`ramos.py verdade quer|teme|deve|esconde`: devolva à pessoa o que ainda não deu, e ela responde isso sem mentir'),
 'altar': ('`ramos.py interdita PESSOA` (a cada 56 dias, num santuário, com um sinal do que ela esconde; `olha` e `voz` do caderno, ou o segredo): três vizinhos pensam 2 pior dela, e ela 3 pior de você; em troca, você fala com ela com +6, e ela luta com −2 de coragem, até 91 dias ou até `ramos.py retrata PESSOA`',
           'não usa peça com voz de sangue, fome ou podridão: com ela, o que o lado abre dorme',
           'a cada 56 dias um sacerdote manda uma ordem (`ramos.py ordem`), e 1 em 3 é contra alguém que gosta de você. Com um sinal só, 1 em 3 o fato é falso (com dois, 1 em 6; com o segredo, nunca): aí o interdito é você, por 28 dias, e quem cura e reza ali não o serve',
           '`ramos.py asilo` (a cada 91 dias, num santuário): por 7 dias ali a guarda não o segura, e gente que lute contra você naquele lugar tem −2 de coragem'),
 'adro': ('na luta, `NOME: repartir ALIADO` (sem gastar ação, uma vez por luta): por uma rodada, o golpe que ferir esse aliado se divide entre ele e os colados a ele (três no máximo). Fora dela, `ramos.py reparte PESSOA` (a cada 7 dias): o cansaço dela se divide entre ela, você e até três que não lhe queiram mal',
          'bênção dada num santuário não pega em você nem na sua arma',
          'nunca aceitar prata por bênção (de tempos em tempos alguém oferece: aceitar é falta). Quem reparte também pode cair junto',
          '`repartir` duas vezes por luta; e `ramos.py rua` (a cada 91 dias): a guarda que o segura vai embora, e fica pensando 2 pior de você'),
}
