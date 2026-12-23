"""tabelas_novas.py: MOTOR 10, a etapa do Dia 310 (a equipe), a parte 8, NOVAS: OS NÚMEROS (o código: novas.py, com os ganchos no habilidade.py; a regra: projeto/etapa_310/regra_novas.md).

  ARTES_NOVAS   as 19 técnicas novas: treze dos ofícios e das tradições (a ferramenta também briga), quatro das armas pobres (a adaga, o arco, a besta, o escudo) e duas de quem luta de mãos.
                Cada uma é UMA LINHA, com os campos do tabelas_habilidades.ARTES e lida pelo mesmo executor (habilidade.arte_faz)
  GESTOS        o que todo mundo com arma na mão sabe: fora das vagas, sem marca e sem mestre; o número sobe com a MÃO na arma (GESTO_CASA). Só em quem o jogador comanda. Não se aprende,
                não se ensina, não se copia e não conta no catálogo: `gesto=True`, e quem percorre as Artes para dar, sortear ou contar pula a linha que o tem
  FRASE         o que cada uma faz, numa frase de leigo, para a oferta do nascimento e para as ORDENS DE AGORA: o número da frase sai da tabela, na casa de quem a tem (`frase`)
  LANCE         (no tabelas_build) o lance do berço: a terceira técnica de quem nascia sem ordem que pesasse na primeira parada

Os campos novos da linha (quem os lê: novas.py):
  so_em     em que estado o alvo tem de estar (ESTADOS): chao · preso · sangra · tonto · folego · errou · agressor
  uma_vez   cada inimigo só cai nela uma vez por luta (pegue ou não)
  cega      (o acerto a menos nos golpes dele, por quantos turnos dele): vale a pior, não soma
  quebra    a armadura MELHOR que a arma protege só esta fração (o mesmo do Golpe de Quebra e da Perfura: vale a mais forte, não soma)
  golpes    na pequena também: quantas vezes o golpe sai, na mesma ação
  pv        a fração do PV máximo que ela cobra de quem a faz (nunca o derruba: fica com 1)
  escudo    só com o escudo no braço, inteiro, e a arma de uma mão em uso
  mao_livre a outra mão é que faz: não cobra o fôlego da arma
  parte     onde o golpe cai, quando o nome dela o diz (cabeça, tronco, braços, pernas): a ferida é a daquele lugar; a peça que protege continua a que o dado achou
  armas     as famílias em que vale, quando não são as da árvore dela (None: com qualquer arma na mão)
  degrau    o degrau do nó dela na árvore (sem o campo, o II); None: não tem nó, só o mestre a ensina
  recarga   (o gesto da arma) sai de novo só depois de tantos turnos: 2 quer dizer que descansa um turno
  devolve, abre   (a Guarda Fechada) o fôlego que volta; e quem erra em quem a fez, de perto, fica ABERTO para a Hora Certa
"""
_G6 = lambda x: (x,) * 6

ARTES_NOVAS = {
    # ---- OS OFÍCIOS: a ferramenta também briga (degrau II do ramo; qualquer arma na mão; a que paga fôlego é um golpe, a que paga Mana é um lance) ----
    'carvao_vivo': dict(nome='o Carvão Vivo', arvore='forja', ramo=0, porte='pequena', alvo='um', alc=2, folego=1, acoes=1, cena='o duelo de espada',
                        parte='tronco', g=dict(acerto=(4, 4, 5, 5, 5, 6), dano=(.80, .80, .82, .82, .85, .85), queima=((.50, 3), (.52, 3), (.55, 3), (.60, 3), (.60, 3), (.65, 3))),
                        faz='a brasa da forja, da tenaz para o peito do outro, a até 2 casas: o golpe é raso, e o fogo fica por 3 rodadas'),
    'correia_pe': dict(nome='a Correia no Pé', arvore='couro', ramo=1, porte='pequena', alvo='um', alc=2, folego=1, acoes=1, cena='o duelo de espada',
                       parte='pernas', g=dict(acerto=(5, 5, 6, 6, 6, 7), dano=(1.10, 1.10, 1.15, 1.15, 1.20, 1.20), pernas=(8, 9, 10, 11, 12, 13)),
                       faz='o laço de couro pega o tornozelo a até 2 casas: fere como um golpe e enche a carga de pernas, até ele cair'),
    'bote_tocaia': dict(nome='o Bote da Tocaia', arvore='caça', ramo=1, porte='pequena', alvo='um', alc=None, folego=1, acoes=1, cena='o duelo de espada, os dois com o Corte Fundo', so_em=('chao', 'preso', 'sangra', 'tonto'),
                        g=dict(acerto=(5, 5, 6, 6, 7, 8), dano=(1.30, 1.33, 1.35, 1.38, 1.40, 1.40)),
                        faz='o caçador espera o bicho falhar: só sai em quem está no chão, preso, sangrando, ardendo ou tonto, e então acerta e fere muito mais'),
    'veia_pedra': dict(nome='a Veia da Pedra', arvore='coleta', ramo=0, porte='pequena', alvo='um', alc=None, folego=1, acoes=1, cena='o martelo contra a armadura uma acima',
                       g=dict(acerto=(4, 5, 5, 5, 6, 6), dano=(1.15, 1.15, 1.20, 1.25, 1.25, 1.30), quebra=(.60, .60, .50, .50, .40, 1 / 3)),
                       faz='bate na armadura como se bate na rocha, onde ela racha: a armadura melhor que a arma protege menos'),
    'berro_feira': dict(nome='o Berro de Feira', arvore='comércio', ramo=2, porte='grande', alvo='volta', alc=3, mana=2, acoes=0, contra='firmeza', cena='um contra quatro mais fracos',
                        g=dict(acerto=(2, 3, 4, 4, 5, 6), alvos=(3, 3, 4, 4, 5, 6), cega=((-3, 1), (-4, 1), (-4, 1), (-5, 1), (-5, 1), (-6, 1))),
                        faz='a voz que cala uma praça, em cima de quem ataca: os que a Firmeza não segura golpeiam pior no turno seguinte deles'),
    'dedo_nervo': dict(nome='o Dedo no Nervo', arvore='cura', ramo=1, porte='pequena', alvo='um', alc=1, folego=1, acoes=1, cena='o duelo de espada',
                       parte='braços', g=dict(acerto=(6, 6, 6, 6, 7, 7), dano=(1.18, 1.20, 1.22, 1.25, 1.25, 1.30), cega=((-3, 1), (-3, 1), (-4, 1), (-4, 1), (-5, 1), (-6, 1))),
                       faz='quem sabe onde sara sabe onde dói: o golpe curto deixa o braço dele dormente, e ele golpeia pior no turno seguinte'),
    'dose_ruim': dict(nome='a Dose Ruim', arvore='alquimia', ramo=2, porte='pequena', alvo='um', alc=2, folego=1, acoes=1, cena='o duelo de espada',
                      g=dict(acerto=(5, 5, 5, 5, 6, 6), dano=(.85, .85, .90, .90, .95, 1.0), sangra=((.35, 3), (.38, 3), (.40, 3), (.42, 3), (.45, 3), (.50, 3)), cega=((-1, 1), (-1, 1), (-1, 1), (-2, 1), (-2, 1), (-2, 1))),
                      faz='o resto azedo do tacho, jogado a até 2 casas: come a pele por 3 rodadas (sangra) e arde nos olhos, e ele golpeia pior no turno seguinte'),
    'sinal_amarra': dict(nome='o Sinal de Amarra', arvore='encanto', ramo=2, porte='grande', alvo='um', alc=3, mana=3, acoes=1, contra='firmeza', voa=True, cena='o arco contra a espada que chega',
                         g=dict(acerto=(-1, 0, 1, 2, 3, 4), prende=_G6(1)),
                         faz='um risco no ar e o nome da perna dele: quem a Firmeza não segura fica PRESO no lugar por um turno'),
    'areia_olhos': dict(nome='a Areia nos Olhos', arvore='manha', ramo=1, porte='pequena', alvo='um', alc=2, folego=0, acoes=0, cena='o duelo de espada', mao_livre=True, uma_vez=True,
                        parte='cabeça', g=dict(acerto=(5, 6, 7, 7, 8, 8), dano=(.10, .10, .15, .15, .20, .20), cega=((-5, 1), (-6, 1), (-6, 1), (-7, 1), (-7, 1), (-8, 1))),
                        faz='um punhado do chão na cara dele: não gasta ação nem fôlego, mas cada inimigo só cai nela uma vez por luta. Se pega, ele golpeia pior no turno seguinte'),
    # ---- AS TRADIÇÕES: o que o mago faz quando não é hora do feitiço grande (paga Mana, 1 ação) ----
    'dardo_mana': dict(nome='o Dardo de Mana', arvore='arcano', ramo=1, porte='grande', alvo='um', alc=5, mana=1, acoes=1, contra='defesa', voa=True, cena='o duelo de cajado',
                       g=dict(acerto=(2, 3, 4, 5, 5, 6), dado=('1d4', '1d4', '1d4', '1d4', '1d6', '1d6')),
                       faz='uma lasca de Mana, da ponta da mão, a até 5 casas: fere pouco, custa pouco e sai enquanto houver 1 de Mana'),
    'ajoelha': dict(nome='o Ajoelha', arvore='fé', ramo=2, porte='grande', alvo='um', alc=3, mana=2, acoes=1, contra='firmeza', voa=True, cena='o duelo de martelo',
                    g=dict(acerto=(1, 2, 3, 4, 4, 5), derruba=_G6(True), tonteia=(0, 0, 0, 0, 1, 1)),
                    faz='uma palavra só, dita como no altar: não fere, e quem a Firmeza não segura dobra os joelhos e está no chão (do Mestre em diante, perde também 1 ação)'),
    'cipo_espinho': dict(nome='o Cipó de Espinho', arvore='verde', ramo=0, porte='grande', alvo='um', alc=4, mana=2, acoes=1, contra='defesa', voa=True, cena='o duelo de cajado',
                         g=dict(acerto=(2, 2, 3, 3, 4, 4), dado=('1d3', '1d3', '1d4', '1d4', '1d4', '1d4'), sangra=((.22, 3), (.25, 3), (.28, 3), (.30, 3), (.32, 3), (.35, 3)), puxa=_G6(1)),
                         faz='o cipó sai da manga, morde e puxa: fere, sangra por 3 rodadas e traz o inimigo uma casa'),
    'cobranca': dict(nome='a Cobrança', arvore='pacto', ramo=1, porte='grande', alvo='um', alc=5, mana=2, pv=.05, acoes=1, contra='firmeza', voa=True, cena='o duelo de cajado', so_em=('agressor',),
                     g=dict(acerto=(0, 1, 2, 2, 3, 4), dado=('1d4', '1d4', '1d4', '1d6', '1d6', '1d6')),
                     faz='quem o acertou deve: só vai em quem o acertou por último, custa Mana e um pouco do próprio sangue, e vai contra a Firmeza, não contra a Defesa'),
    # ---- AS ARMAS POBRES (degrau III: o II do ramo já é da Arte pequena dele) ----
    'faca_costela': dict(nome='a Faca na Costela', arvore='fio', ramo=0, porte='pequena', alvo='um', alc=None, folego=1, acoes=1, cena='a adaga contra a armadura uma acima', armas=('adaga',), degrau=3,
                         parte='tronco', g=dict(acerto=(5, 6, 6, 6, 7, 7), dano=(1.25, 1.25, 1.30, 1.30, 1.35, 1.40), quebra=(.55, .55, .45, .40, 1 / 3, 1 / 3)),
                         faz='por dentro da guarda, na junta da couraça: a armadura melhor que a adaga protege menos'),
    'duas_setas': dict(nome='as Duas Setas', arvore='tiro', ramo=1, porte='pequena', alvo='um', alc=None, folego=2, acoes=1, cena='o duelo de arco', armas=('arco',), degrau=3,
                       g=dict(acerto=(-1, -1, 0, 0, 1, 1), dano=(.75, .76, .78, .80, .82, .85), golpes=_G6(2)),
                       faz='duas setas na mesma puxada, cada uma mais fraca que o tiro inteiro (caiu o primeiro alvo, a outra vai no seguinte)'),
    'virote_joga': dict(nome='o Virote que Joga', arvore='tiro', ramo=2, porte='pequena', alvo='um', alc=None, folego=1, acoes=1, cena='a besta contra a espada que chega', armas=('besta',), degrau=3,
                        g=dict(acerto=(3, 3, 4, 4, 4, 5), dano=(1.10, 1.10, 1.15, 1.15, 1.20, 1.25), afasta=_G6(1), pernas=(3, 4, 4, 5, 6, 7)),
                        faz='o virote pesado bate como coice: joga para trás e vai desequilibrando'),
    'ombrada': dict(nome='a Ombrada', arvore='peso', ramo=1, porte='pequena', alvo='um', alc=1, folego=1, acoes=1, cena='o duelo de espada', armas=None, escudo=True, degrau=3,
                    g=dict(acerto=(5, 6, 6, 6, 7, 7), dano=(1.20, 1.25, 1.25, 1.30, 1.30, 1.35), cabeca=(5, 5, 6, 7, 8, 9), afasta=_G6(1)),
                    faz='o escudo na frente e o corpo atrás: empurra uma casa e vai deixando o outro tonto (só com o escudo no braço)'),
    # ---- AS MÃOS: sem nó na árvore; quem as sabe ensina ----
    'agarrao': dict(nome='o Agarrão', arvore=None, ramo=None, porte='pequena', alvo='um', alc=1, folego=1, acoes=1, cena='o duelo de mãos, sem armadura', armas=('punho',), degrau=None,
                    g=dict(acerto=(2, 2, 3, 3, 4, 4), dano=(1.0, 1.05, 1.05, 1.10, 1.12, 1.20), pernas=(6, 7, 8, 9, 9, 11), prende=_G6(1)),
                    faz='abraça, trava e torce: ele não sai do lugar no turno seguinte e vai perdendo o pé'),
    'cabecada': dict(nome='a Cabeçada', arvore=None, ramo=None, porte='pequena', alvo='um', alc=1, folego=1, acoes=1, cena='o duelo de mãos, sem armadura', armas=('punho',), degrau=None,
                     parte='cabeça', g=dict(acerto=(1, 2, 2, 2, 3, 4), dano=(1.05, 1.05, 1.05, 1.08, 1.12, 1.20), cabeca=(3, 3, 4, 4, 4, 4)),
                     faz='testa na testa: enche a carga de cabeça até ele ficar tonto e perder o turno'),
}
for _h in ARTES_NOVAS.values(): _h.setdefault('degrau', 2)            # as dos ofícios e das tradições: o degrau II do ramo, também as que pagam Mana (são miúdas: nenhuma é do tamanho de uma Arte grande)
# o que o banco mediu (pontos de vitória a mais na cena de cada uma, I·Ap·Ad·P·M·GM; o guerreiro de nível 50, mão de Mestre, tudo Raro): do Iniciante ao Perito, 1.500 lutas por casa (±1,3 no duelo, ±1,8 nas
# outras cenas; a Areia, 5.000); no Mestre e no Grão-Mestre, 600 (±2,0 e ±2,9), e 1.500 no Berro, nas de mãos nuas e no último do Virote. A prova é a HB14
MEDIDO = dict(
    carvao_vivo=(5.0, 6.3, 11.5, 11.9, 12.7, 12.7), correia_pe=(3.3, 4.3, 6.5, 5.1, 11.2, 11.7), bote_tocaia=(4.5, 2.4, 4.7, 4.8, 6.2, 5.2), veia_pedra=(3.9, 8.0, 7.9, 8.1, 8.5, 12.0),
    berro_feira=(8.0, 8.2, 8.6, 11.3, 12.6, 13.1), dedo_nervo=(3.1, 3.9, 6.3, 7.7, 8.7, 9.8), dose_ruim=(6.8, 5.4, 8.2, 9.5, 11.0, 15.5), sinal_amarra=(5.4, 9.2, 7.4, 6.2, 6.1, 13.2),
    areia_olhos=(1.5, 3.9, 3.4, 4.3, 3.8, 6.0), dardo_mana=(6.3, 4.7, 5.5, 6.1, 14.8, 15.3), ajoelha=(5.0, 4.7, 5.3, 5.6, 7.8, 9.8), cipo_espinho=(3.5, 5.7, 10.3, 10.1, 11.7, 14.7),
    cobranca=(4.5, 3.4, 4.3, 10.2, 13.0, 14.8), faca_costela=(5.1, 5.8, 7.8, 6.3, 8.6, 7.2), duas_setas=(7.5, 6.5, 7.3, 6.2, 10.0, 9.5), virote_joga=(4.2, 5.8, 8.4, 12.6, 8.7, 14.3),
    ombrada=(1.7, 7.3, 9.3, 8.8, 9.7, 12.7), agarrao=(8.6, 8.0, 9.7, 12.8, 14.9, 16.6), cabecada=(4.3, 6.7, 9.5, 7.5, 12.2, 15.0))
CAMINHO = dict(agarrao='arma', cabecada='arma', ombrada='arma')      # as que não moram numa árvore de arma só: o caminho é a arma em que a pessoa tem mais mão
MAOS_NUAS = ('agarrao', 'cabecada')                                  # as de quem luta de mãos: do estalo, do mestre ou da lição (não há livro nem peça de legado disso)
FRACA = ('sinal_amarra', 'dardo_mana', 'ajoelha', 'cipo_espinho', 'cobranca', 'berro_feira')      # as que pagam Mana e são miúdas (o nó no degrau II, o teto normal): o robô de quem lança só as usa quando nenhum feitiço que fere sai

# ---------- OS GESTOS (3.3): a casa é da MÃO na arma, não do grau de uma habilidade ----------
GESTO_VALE = True                                 # False: a luta de antes, sem gesto nenhum (o banco compara os dois)
GESTO_CASA = {0: 0, 1: 0, 2: 1, 3: 2, 4: 3, 5: 3}      # a mão na arma: 0 ou 1, a primeira casa; 2; 3; 4 ou 5; e 6 ou mais, a última (GESTO_TOPO)
GESTO_TOPO = 4
def casa(mao): return GESTO_CASA.get(max(0, int(mao or 0)), GESTO_TOPO)


GESTOS = {
    # o de todos: a hora de cobrar. Só existe quando o outro está aberto
    'hora_certa': dict(nome='a Hora Certa', armas=None, porte='pequena', gesto=True, alvo='um', alc=None, folego=1, acoes=1, recarga=0, so_em=('chao', 'tonto', 'preso', 'folego', 'errou'), cena='o duelo de espada',
                       g=dict(acerto=_G6(4), dano=(1.30, 1.33, 1.35, 1.38, 1.40, 1.40)), faz='só em quem está no chão, tonto, preso, sem fôlego ou errou na sua guarda: o golpe vai com o corpo inteiro'),
    # o de todos, do outro lado: a postura defensiva custa mais do que poupa; esta gasta as ações do turno, poupa de verdade e prepara a hora de cobrar
    'guarda_fechada': dict(nome='a Guarda Fechada', armas=None, porte='pequena', gesto=True, alvo='si', alc=None, folego=0, acoes='resto', mao_livre=True, recarga=0, cena='o duelo de espada',
                           g=dict(defesa=(5, 5, 6, 6, 7, 7), devolve=_G6(1), abre=_G6(True)), faz='as ações do turno atrás da arma: mais Defesa até o próximo turno e 1 de fôlego de volta; quem erra em você, a até 2 casas, se abre para a Hora Certa'),
    # o da arma: um por família; o gesto que saiu descansa um turno
    'passo_lado': dict(nome='o Passo de Lado', armas=('espada', 'adaga'), porte='pequena', gesto=True, alvo='um', alc=None, folego=1, acoes=1, recarga=2, cena='o duelo de espada',
                       g=dict(acerto=(1, 1, 1, 2, 2, 2), dano=(.75, .77, .78, .80, .82, .85), recua=_G6(1)), faz='golpeia e sai uma casa sem dar abertura: ele gasta passo para voltar'),
    'cabo_queixo': dict(nome='o Cabo no Queixo', armas=('machado', 'montante'), porte='pequena', gesto=True, alvo='um', alc=1, folego=1, acoes=1, recarga=2, cena='o duelo de espada',
                        parte='cabeça', g=dict(acerto=(1, 1, 1, 2, 2, 2), dano=(.70, .72, .73, .75, .78, .80), cabeca=(4, 4, 5, 5, 6, 6)), faz='o outro lado da arma, de perto: fere menos e vai deixando tonto'),
    'ponta_baixa': dict(nome='a Ponta Baixa', armas=('lança', 'alabarda'), porte='pequena', gesto=True, alvo='um', alc=None, folego=1, acoes=1, recarga=2, cena='o duelo de espada',
                        parte='pernas', g=dict(acerto=(1, 1, 1, 2, 2, 2), dano=(.75, .77, .78, .80, .82, .85), pernas=(5, 5, 6, 6, 7, 7)), faz='a ponta vai na perna: vai desequilibrando até ele cair'),
    'pancada_elmo': dict(nome='a Pancada no Elmo', armas=('maça', 'martelo', 'malho'), porte='pequena', gesto=True, alvo='um', alc=None, folego=1, acoes=1, recarga=2, cena='o duelo de martelo',
                         parte='cabeça', g=dict(acerto=(0, 0, 0, 1, 1, 1), dano=(.75, .77, .78, .80, .82, .85), cabeca=(5, 5, 6, 6, 7, 7)), faz='na cabeça, sempre na cabeça: vai deixando tonto até ele perder o turno'),
    'tiro_perna': dict(nome='o Tiro na Perna', armas=('arco', 'besta'), porte='pequena', gesto=True, alvo='um', alc=None, folego=1, acoes=1, recarga=2, cena='o duelo de arco',
                       parte='pernas', g=dict(acerto=(1, 1, 1, 2, 2, 2), dano=(.75, .77, .78, .80, .82, .85), pernas=(6, 6, 7, 7, 8, 8)), faz='a seta vai na perna de quem vem: vai desequilibrando, e quem cai não chega'),
    'soco_seco': dict(nome='o Soco Seco', armas=('punho',), porte='pequena', gesto=True, alvo='um', alc=1, folego=1, acoes=1, recarga=2, cena='o duelo de mãos',
                      parte='cabeça', g=dict(acerto=(1, 1, 2, 2, 3, 3), dano=(.90, .92, .95, 1.0, 1.0, 1.0), cabeca=(5, 5, 6, 6, 7, 7)), faz='no queixo, curto: vai deixando tonto'),
    'ponta_cajado': dict(nome='a Ponta do Cajado', armas=('cajado',), porte='pequena', gesto=True, alvo='um', alc=1, folego=1, acoes=1, recarga=2, cena='o duelo de cajado',
                         g=dict(acerto=(2, 2, 2, 3, 3, 3), dano=(.90, .92, .95, .97, 1.0, 1.0), afasta=_G6(1)), faz='empurra uma casa quem colou: o mago volta a ter espaço'),
}
for _h in GESTOS.values(): _h.update(arvore=None, ramo=None)          # o gesto não mora em árvore nenhuma
GUARDA_CASAS = 2                                  # quem erra em quem está na Guarda Fechada se abre se estava a até tantas casas

# ---------- OS ESTADOS (so_em): como a mesa os diz ----------
ESTADOS = dict(chao='no chão', preso='preso', sangra='sangrando ou ardendo', tonto='tonto', folego='sem fôlego', errou='que errou na sua guarda', agressor='que o acertou por último')

# ---------- A FRASE DE LEIGO: os buracos são os números da tabela, na casa ou no grau de quem a tem ({acerto} é o que soma; {dano}, os % a mais; {cega}, o acerto que tira). Cada uma cabe na linha da luta sem corte (FRASE_CABE letras), com o que ela faz primeiro ----------
FRASE_CABE = 90
FRASE = {
    'carvao_vivo': 'ele queima por {queima} rodadas, a até 2 casas: a brasa voa, e o golpe é raso', 'correia_pe': 'fere, e vai desequilibrando até ele cair: o laço no tornozelo, a até 2 casas',
    'bote_tocaia': 'fere {dano}% mais, só em quem caiu, sangra, arde, está preso ou tonto', 'veia_pedra': 'fere {dano}% mais; a armadura melhor que a arma protege menos',
    'berro_feira': 'até {alvos} inimigos golpeiam pior ({cega}) no turno seguinte, a até 3 casas, sem gastar ação', 'dedo_nervo': 'fere {dano}% mais, e o braço dele dorme: golpeia pior ({cega}) no turno seguinte',
    'dose_ruim': 'ele sangra {sangra} rodadas e golpeia pior ({cega}) no turno seguinte: azedo do tacho, a até 2 casas', 'sinal_amarra': 'prende no lugar por um turno, a até 3 casas, quem a Firmeza não segura',
    'areia_olhos': 'ele golpeia pior ({cega}) no turno seguinte: terra na cara, sem gastar ação, uma vez em cada inimigo', 'dardo_mana': 'uma lasca de Mana, a até 5 casas: fere pouco e custa pouco',
    'ajoelha': 'põe no chão quem a Firmeza não segura, a até 3 casas; não fere', 'cipo_espinho': 'a até 4 casas: fere, puxa uma casa e sangra por {sangra} rodadas',
    'cobranca': 'fere contra a Firmeza, não a Defesa, e custa sangue seu: só em quem o acertou por último',
    'faca_costela': 'fere {dano}% mais; a armadura melhor que a adaga protege menos', 'duas_setas': 'duas setas na mesma puxada, cada uma mais fraca',
    'virote_joga': 'o virote joga para trás e vai desequilibrando até ele cair', 'ombrada': 'fere {dano}% mais, empurra uma casa e vai deixando tonto: o escudo vai na frente',
    'agarrao': 'trava: ele não sai do lugar no turno seguinte, e vai perdendo o pé', 'cabecada': 'testa na testa: vai deixando tonto até ele perder o turno',
    'hora_certa': 'acerta +{acerto} e fere {dano}% mais, com o corpo inteiro, em quem está aberto',
    'guarda_fechada': '+{defesa} na Defesa; quem errar de perto se abre (Hora Certa); dura um turno e dá {devolve} de fôlego',
    'passo_lado': 'fere menos, e sai uma casa sem levar golpe', 'cabo_queixo': 'fere menos, e vai deixando tonto até ele perder o turno; só de perto', 'ponta_baixa': 'na perna: fere menos, e vai desequilibrando até ele cair',
    'pancada_elmo': 'fere menos, e vai deixando tonto até ele perder o turno', 'tiro_perna': 'fere menos, e vai desequilibrando até ele cair', 'soco_seco': 'no queixo: vai deixando tonto até ele perder o turno',
    'ponta_cajado': 'empurra uma casa quem colou',
}


# ---------- A MÃO LIVRE (a Areia nos Olhos): o que do golpe é dele, e o que é da arma que está na outra mão e fica nela (novas.punhado) ----------
DA_MAO = ('cat', 'dado', 'golpe', 'alcance', 'maos', 'mult', 'acerto', 'aparo', 'folego', 'fmult', 'd4', 'mao')
FICA_NA_ARMA = ('lenda', 'coruja', 'lobo_c', 'uni_na_mao', 'uni_mao', 'classe_golpes', 'classe_bateu')

# ---------- A ARMA QUE SE RECARREGA: sai uma técnica por turno, e ela pesa num golpe de dois ou três; na besta, que dá um tiro e recarrega, pesa em quase todos. Medido no duelo de besta (o nível 50, tudo Raro,
# o Perito): o Tiro Firme dava +20, a Flecha de Brasa +19 e a Veia da Pedra +17, e nada pequeno passa de +15. Na besta, estas três somam A METADE: no acerto, no que fere a mais e no fogo ----------
MEIA_NA_BESTA = ('tiro_firme', 'flecha_brasa', 'veia_pedra')
NA_BESTA = 'na besta, soma a metade'              # o fim da linha delas nas ORDENS DE AGORA, com a besta na mão


def linha(k): return ARTES_NOVAS.get(k) or GESTOS.get(k)
CAMPOS = ('so_em', 'uma_vez', 'escudo', 'recarga', 'pv', 'mao_livre')      # os campos que só o novas.py sabe ler: a linha de outra parte do motor que os traga passa por ele também


def frase(k, grau=0):
    """a frase de leigo de k ('' se não é daqui), com os números da casa ou do grau de quem a tem"""
    h = linha(k)
    if not h or k not in FRASE: return ''
    def v(c):
        x = h['g'].get(c); x = x[max(0, min(5, int(grau)))] if x is not None else 0
        if c == 'cega': return f'{x[0]}'.replace('-', '−')
        if c in ('queima', 'sangra'): return x[1]
        return round(100 * (x - 1)) if c == 'dano' else x
    return FRASE[k].format(**{c: v(c) for c in ('acerto', 'dano', 'cega', 'queima', 'sangra', 'alvos', 'defesa', 'devolve') if '{' + c + '}' in FRASE[k]})


def custo_diz(h):
    """o preço da linha, por extenso (o catálogo e a ficha)"""
    if h.get('mao_livre'): c = 'nenhum fôlego (a outra mão é que faz)' if h['alvo'] != 'si' else 'nenhum fôlego'
    elif h['porte'] == 'pequena': c = f"{h['folego']} de fôlego" + (' (além do da arma)' if h['alvo'] != 'si' else '')
    else: c = f"{h['mana']} de Mana (não volta na luta)" + (f" e {round(100 * h['pv'])}% do PV" if h.get('pv') else '')
    return c + {0: ', sem ação', 1: ', 1 ação', 2: ', 2 ações', 'resto': ', as ações do turno'}[h['acoes']]


# ---------- QUEM ENSINA (a entrada: novas.efeitos_entrada). O contrato dizia só "a mão 5 ou mais": num mundo de duzentas pessoas são três, e onze das treze não teriam mestre ----------
ENSINA_MAO = 5                                    # o mestre de ofício ou de tradição com a mão nisto ou mais tem a do ramo dele
ENSINAM = 2                                       # e cada técnica tem no mundo ao menos tantas pessoas que a ensinam (as de melhor mão no ramo, em lugares diferentes quando há)
ENSINA_GRAU = {2: 1, 4: 2, 6: 3}                  # o grau que a mão explica: Iniciante, o Aprendiz (com ele já se ensina); Treinado, o Adepto; Mestre ou mais, o Perito
ENSINA_VIZINHA = dict(virote_joga=('arco',))      # quem atira de arco também ensina a besta (é a mesma árvore, e a mão de besta é rara)
ARMAS_DE_ESCUDO = ('adaga', 'espada', 'machado', 'maça', 'martelo', 'lança')      # a mão que explica a Ombrada e as de mãos nuas em quem vive da luta: a de uma arma de uma mão
