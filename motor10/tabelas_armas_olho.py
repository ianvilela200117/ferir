"""tabelas_armas_olho.py: a etapa da variedade, área 5 (armas), o OLHO (o desenho: projeto/etapa_variedade/areas/05_armas.md, §5 e §7.2). Quem lê daqui é armas_olho.py.

AS CINCO RESPOSTAS (o contrato, §9):
  1. O que muda na mão do jogador? O calejado reconhece a arma dele e responde antes de apanhar: trocar de arma no meio, fingir um golpe (erguer o malho só para o homem sair) e
     calar a arma passam a valer. A resposta se diz na tela ANTES de acontecer. E a arma que mata assina a ferida.
  2. O que é ruim? A arma com nome chama quem a quer; a ferida com essência aponta para quem a forjou.
  3. Quem mais quer? O chefe de bando e o mercenário (a arma de fama), a guarda (ler a ferida), o duelista (o respeito).
  4. O que combina e o que briga? Toda resposta custa a quem responde (a ação, o chão, o alvo que queria); a arma nova na mão volta a ser desconhecida.
  5. Que história nasce? O soldado que não quis bater no ferreiro que o vestiu; o corpo na estrada com a ferida que só uma forja do vale faz."""

# ---------- reconhecer (5.1) ----------
MAO = (2, 4, 6)              # a mão do observador para a família (grau 1), o tipo e o sinal (2) e o jeito inteiro (3; ou mão 4 na mesma família)
BICHO_INSTINTO, BICHO_FERIDAS = 4, 2
SAI_DA_VINGANCA = 'derruba o da frente já saindo da ponta da lança de {a}'      # a resposta à lança que vinga: quem conhece não fica onde ela bate
NO_GOLPE = ('adaga', 'martelo', 'alabarda', 'espada', 'maça', 'machado', 'lança', 'montante', 'malho', 'besta')      # os jeitos que se contêm no próprio golpe (o jogador: `conter o jeito`)
NEGA_FOLEGO = 2              # (armas_olho.nega) só quem ainda fica com fôlego paga 1 para o jeito não valer
CADENCIA = 2                 # a resposta ao mesmo dono, uma vez a cada N rodadas (grau 2)

# ---------- o que ele faz e quanto custa (5.2): chave do jeito -> (o que NÃO faz a partir do grau 1, o que FAZ a partir do grau 2, o custo, a frase: singular e plural) ----------
CONTRA = {
    'punho': ('não toma fôlego colado nele', 'laça a arma no pulso', '1 ação; não saca mais', ('amarra a arma no pulso: conhece a mão de {a}', 'amarram as armas no pulso: conhecem a mão de {a}')),
    'adaga': ('não o deixa colar sem ter um aliado ao lado', 'livra-se de quem entrou', '1 ação', ('vai tirar {a} de dentro da guarda', 'vão tirar {a} de cima dele')),
    'espada': ('não confia na placa: sabe que o pomo vem', 'fecha os braços sobre a junta: a ponta e o pomo não acham mais do que o corte acharia', '1 de fôlego por rodada', ('vê a mão na lâmina de {a}, e fecha os braços sobre a junta', 'veem a mão na lâmina de {a}, e fecham os braços sobre a junta')),
    'maça': ('não disputa fôlego', 'sai do ritmo do braço cansado: o golpe da maça sem fôlego volta a errar como o de qualquer cansado', '1 de fôlego por rodada', ('sai do ritmo do braço cansado de {a}', 'saem do ritmo do braço cansado de {a}')),
    'machado': ('não põe o escudo na frente dos outros', 'gira o braço quando a barba prende: a guarda fica', '1 de fôlego por rodada', ('gira o braço e solta a barba do machado de {a}', 'giram o braço e soltam a barba do machado de {a}')),
    'martelo': ('não deixa o de placa sozinho com ele', 'quem alcança bate em quem malha', 'larga o alvo que tinha', ('vai em {a}, antes que ele abra a peça', 'vão em {a}, antes que ele abra a peça')),
    'lança': ('não corre para o lanceiro', 'anda com o homem da frente entre ele e a ponta: o ombro volta a atrapalhar, e ele não fica pregado', '1 de fôlego por rodada', ('põe o homem da frente entre ele e a lança de {a}', 'põem o homem da frente entre eles e a lança de {a}')),
    'montante': ('não entra em três onde cabem dois', 'entra no tempo da volta: o cerco volta a contar contra o montante', '1 de fôlego por rodada', ('entra no tempo da volta da lâmina de {a}', 'entram no tempo da volta da lâmina de {a}')),
    'alabarda': ('não tenta passar correndo', 'deixa o mais resistente levar o golpe da haste', 'o golpe da haste no mandado', ('espera alguém gastar a haste de {a}', 'esperam alguém gastar a haste de {a}')),
    'malho': ('não fica encostado na parede', 'malho no alto: bate em quem o ergueu; com ele preso ou no chão, sai uma casa', '1 ação', ('sai de baixo do malho de {a}', 'saem de baixo do malho de {a}')),
    'malho-bate': ('não espera o malho cair', 'bate em quem ergueu: o golpe forte o derruba dos braços', 'o alvo que tinha', ('bate em {a} antes que o malho caia', 'batem em {a} antes que o malho caia')),
    'malho-golpe': ('não espera o malho cair', 'entra por baixo do cabo: a guarda conta, e o malho cai com metade do que juntou', '1 de fôlego por rodada', ('entra por baixo do cabo do malho de {a}', 'entram por baixo do cabo do malho de {a}')),
    'adaga-golpe': ('não o deixa colar sem ter um aliado ao lado', 'dá o passo atrás junto com ele: a adaga fere e não entra na guarda', '1 de fôlego por rodada', ('dá o passo junto com {a}, e não o deixa entrar na guarda', 'dão o passo junto com {a}, e não o deixam entrar na guarda')),
    'martelo-golpe': ('não deixa o de placa sozinho com ele', 'gira o corpo na batida: a peça não racha nem gasta', '1 de fôlego por rodada', ('gira o corpo na batida do martelo de {a}: a peça aguenta', 'giram o corpo na batida do martelo de {a}: a peça aguenta')),
    'alabarda-golpe': ('não tenta passar correndo', 'levanta a haste com o braço e passa por baixo: a ponta não o segura, nem volta a tempo de outro', '1 de fôlego por rodada', ('levanta a haste de {a} com o braço e passa por baixo', 'levantam a haste de {a} com o braço e passam por baixo')),
    'arco': ('não lança na mira', 'faz o contrário do que a corda pede', 'a jogada que queria', ('não se mexe como queria: a flecha de {a} está nele', 'não se mexem como queriam: a flecha de {a} está neles')),
    'besta': ('não cola primeiro, se há outro', 'vira o corpo na hora do gatilho: a proteção conta inteira', '1 de fôlego por rodada', ('vira o corpo na hora do gatilho de {a}', 'viram o corpo na hora do gatilho de {a}')),
    # o tipo fino usa a resposta DELE no lugar da da família (só os que têm o que um homem faça no golpe seguinte)
    'quebra-lâmina': (None, 'larga a arma e saca a que bate de impacto', '1 ação', ('troca de arma contra os dentes de {a}', 'trocam de arma contra os dentes de {a}')),
    'bico-de-corvo': (None, 'tira o bico que ficou', '1 ação e um filete', ('vai arrancar o bico de {a}', 'vão arrancar o bico de {a}')),
    'azagaia': (None, 'arranca a azagaia, ou larga o escudo cravado', '1 ação', ('vai se livrar da azagaia de {a}', 'vão se livrar da azagaia de {a}')),
    'gola-de-ronda': (None, 'força a gola', '1 ação', ('força a gola de {a}', 'forçam a gola de {a}')),
    # o ferido por uma arma cuja essência ele já sente
    'ferido': (None, 'o ferido sai e deixa o inteiro na frente', 'o chão que perde', ('sai ferido de perto de {a}: sente o que aquela arma põe', 'saem feridos de perto de {a}: sentem o que aquela arma põe')),
}
FERIDO_PV = .5
FERIDO_ESS = ('fogo', 'veneno', 'sangue', 'podridão')

# ---------- a arma com nome (5.3): o olhar -> (quem, o que faz, o custo ao dono) ----------
OLHAR = {
    'medo': ('nível menor e coragem abaixo de 0', 'testa o medo na primeira rodada', 'os que fogem contam onde ela está'),
    'cobiça': ('chefe de bando, mercenário ou rival com arma pior', 'escolhe o dono como alvo', 'é ele que todos querem'),
    'respeito': ('guarda, ou mão 6', 'não ataca o dono enquanto houver outro', 'recusar corre'),
    'a mão': ('gente que usa obra de quem está à frente dela, ou o conhece de opinião 2 ou mais', 'perde a primeira ação olhando a fivela', 'matá-lo com a sua malha no corpo anda'),
}
FEITOS_FAMA = 3              # feitos da peça para ela ter nome (ou título, ou Única para cima)
UNICA = 4
MEDO_BASE, MEDO_CAT = 16, 2
BANDO_SABE = .5              # bando de estrada (sem id): a chance de já ter ouvido
OPINIAO = 2
FRASE_OLHAR = {'medo': '{o} viu a arma de {d}, e a mão dele treme', 'cobiça': '{o} não tira o olho da arma de {d}', 'respeito': '{o} reconhece a arma de {d}, e vai por outro', 'a mão': '{o} reconhece a mão que fez o que veste'}

# ---------- a ferida (7.2) ----------
FERIDA_DIAS = 60             # apaga; a leitura só até LER_ATE
LER_ATE = 3
LER_CONTRA = 26
LER_FAMILIA, LER_MAO = 6, 12
MARCA_SEM_TABELA = 'uma ferida que não parece só de lâmina'
OFICIO_LER = 'forja'
VENDA_DIAS = 365
QUEM_FAZ_CAT = 2             # arma Incomum nunca acusa ninguém
