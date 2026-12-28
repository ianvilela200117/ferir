"""tabelas_oficina_viva.py: A ETAPA DA VARIEDADE, ÁREA 16, parte 1: A CASA DO FERRO (níveis, cantos, gente, visitas, a loja) e o ritmo das portas. A conta: oficina_viva.py.

AS CINCO PERGUNTAS
1. O que muda na mão do jogador: quem põe para dentro, qual dos dois lados de cada canto ele constrói, o que põe na parede e por quanto, e o que responde a quem bate.
2. O defeito: cada canto cobra (carvão, pão, um segredo ouvido), cada boca come toda semana, a casa grande chama ladrão, cobrador e capitão, e o atraso derruba um nível.
3. A resposta: não construir, trocar o lado, mandar embora, descer a casa por querer, consertar o canto calado, pagar, fechar a porta a quem bate.
4. Quem mais quer: o ladrão, os cobradores, o recrutador, o curioso, quem compra casas; o lojista da vila perde freguês para o balcão.
5. Como se descobre: a tela diz o que a casa pede agora, o preço e a chance antes de cada escolha; o que não se sabe sai como "?".
"""

NIVEL = {  # banca: o que a bancada dele vale (0 a 4); olho: % de uma visita em 28 dias; semana: a paga da casa
    1: dict(nome='o Fogo Aceso', banca=0, cantos=1, bocas=1, semana=5, olho=10, custa=None, feito=None),
    2: dict(nome='a Porta com Nome', banca=1, cantos=2, bocas=2, semana=8, olho=20, custa=dict(prata=120, blocos=12, bens={'madeira:0': 6, 'metal:0': 4}), feito='5 peças suas já vendidas'),
    3: dict(nome='a Casa do Ofício', banca=2, cantos=3, bocas=3, semana=14, olho=35, custa=dict(prata=350, blocos=24, bens={'madeira:1': 4, 'metal:1': 4}), feito='uma Rara da sua mão, e alguém comendo à mesa há 28 dias'),
    4: dict(nome='a Forja Falada', banca=3, cantos=5, bocas=5, semana=24, olho=50, custa=dict(prata=1000, blocos=45, bens={'madeira:2': 3, 'metal:2': 3}), feito='uma Épica da sua mão, ou um aprendiz que chegou a Treinado'),
    5: dict(nome='a Forja que Ensina', banca=4, cantos=6, bocas=7, semana=40, olho=65, custa=dict(prata=2500, blocos=80, bens={}), feito='alguém que você ensinou o passar e você o dizer em voz alta, ou uma Única da sua mão'),
}

# canto: {lado: (nome, prata, blocos, bens, o que faz, o que cobra, o que o cala ou None)}. Os {} saem na hora, com o número da casa de hoje (oficina_viva._lado_diz)
CANTO = {
    'fogo': {
        'brasa_velha': ('a Brasa que Não Morre', 90, 6, {'carvão': 10}, 'o preparo do fogo alcança {sobe} acima da do lugar, até a Única', '5 de carvão por semana e alguém dormindo perto', 'duas noites sem ninguém dormindo perto, ou a semana sem paga'),
        'fole_burro': ('o Fole do Burro', 60, 6, {'madeira:0': 4, 'couro:0': 2}, 'o primeiro bloco pesado do dia nesta bancada cansa como leve', '3 de prata de comida por semana', 'a semana sem paga'),
    },
    'bigorna': {
        'pedra_viva': ('a Bigorna na Pedra Viva', 120, 10, {'metal:1': 2}, 'o preparo da bigorna alcança {sobe} acima da do lugar, até a Única', 'não se leva; e o penhor da oficina vai a 500', None),
        'bigorna_carro': ('a Bigorna de Carroça', 90, 8, {'madeira:1': 3, 'metal:0': 4}, 'a oficina vai com você: armada (1 bloco) em qualquer povoado, é bancada própria', 'em casa o preparo da bigorna do lugar não vale para você (−2), e o bando da estrada vem com 1 a mais', None),
    },
    'porta': {
        'balcao': ('o Balcão', 100, 6, {'madeira:0': 6}, 'a sua loja: até {parede} peças à vista, uma venda por semana', 'fecha com você fora, se não há quem atenda (caixeiro, ou aprendiz com a lição da balança)', 'a porta lacrada pelo cobrador'),
        'porta_fundos': ('a Porta dos Fundos', 70, 5, {'madeira:0': 2, 'metal:0': 2}, 'uma venda por 28 dias, a 115% do que a loja pagaria, sem notícia nem fama', 'o aprendiz vê; 1 em 10 a guarda fica sabendo', 'o inverno (a neve no chão)'),
    },
    'guarda': {
        'arca_funda': ('a Arca Enterrada', 40, 5, {'metal:0': 3}, 'guarda até 6 peças, 30 de matéria e 300 de prata, que ladrão não acha', 'ninguém sabe dela: se você morrer sem contar, ela fica no chão; e quem perde a casa só tira o que ficou cavando ali (1 bloco)', None),
        'mastim': ('o Mastim', 25, 2, {'couro:0': 1}, 'o ladrão falha metade das vezes; quando passa, sai com a perna marcada e você fica sabendo o nome', '3 de prata de comida por semana; com você fora, freguês novo não entra (o balcão vende metade)', 'a semana sem paga'),
    },
    'mesa': {
        'mesa_comprida': ('a Mesa Comprida', 40, 3, {'madeira:0': 4}, 'sentado à mesa (1 bloco por semana), um dos de casa deixa escapar o que quer ou teme', 'o pão de cada boca custa 1 a mais', '56 dias sem sentar'),
        'quarto_trancado': ('o Quarto Trancado', 60, 5, {'metal:1': 1}, 'nada vaza daqui: o curioso não acha o que copiar', 'o aprendiz pergunta o que há atrás da porta (`casa mostra`, 1 bloco)', None),
    },
    'alto': {
        'sino': ('o Sino da Casa', 80, 6, {'metal:1': 3}, 'com você em casa, o toque traz a rua: o ladrão falha metade das vezes, e o salto não o engana', 'quando outro toca, ou você vai (`casa acode`) ou perde a rua', None),
        'patio': ('o Pátio', 50, 6, {'madeira:0': 3}, 'obra Rara ou melhor batida à vista da rua dá fama (1 por semana)', 'quem passa vê: o curioso vem o dobro', 'o inverno'),
    },
}
LADO_DE = {lado: canto for canto, x in CANTO.items() for lado in x}

# o lugar do código em que cada lado age (a prova confere que nenhum está vazio)
ONDE_AGE = {'brasa_velha': 'obra.valor', 'fole_burro': 'bloco', 'pedra_viva': 'obra.valor', 'bigorna_carro': 'carroca', 'balcao': 'loja', 'porta_fundos': 'casa fundos',
            'arca_funda': 'casa guarda', 'mastim': 'ladrao', 'mesa_comprida': 'casa mesa', 'quarto_trancado': 'visita curioso', 'sino': 'ladrao', 'patio': 'obra.fechou'}

# conserto do canto calado: (blocos, bens)
CONSERTA = {'brasa_velha': (4, {'carvão': 2}), 'fole_burro': (1, {}), 'pedra_viva': (6, {}), 'bigorna_carro': (2, {'madeira:0': 2}), 'balcao': (1, {}), 'porta_fundos': (1, {}),
            'arca_funda': (2, {}), 'mastim': (1, {'comida': 3}), 'mesa_comprida': (1, {}), 'quarto_trancado': (1, {}), 'sino': (1, {}), 'patio': (1, {})}

# posto: (paga por semana, para quem: 'lugar'|'ele', o que faz, o defeito)
POSTO = {
    'aprendiz': (3, 'lugar', 'aprende vendo', 'ocupa um lugar à mesa, e um dia cresce'),
    'oficial': (6, 'ele', 'com você fora, faz uma peça Comum ou Incomum por 28 dias', 'gasta 2 de metal por mês da sua bolsa (hoje, {metal} de prata), e a peça pode se perder; é da mão dele, e metade do que sobrar da venda dela também: no balcão, fiado, pelos fundos ou na loja da vila'),
    'caixeiro': (0, 'ele', 'o balcão abre com você fora (fica com 10% de cada venda dele)', 'com ele, o freguês não espera a sua palavra'),
    'vigia': (6, 'ele', 'o ladrão tem de passar por ele', 'come a paga cheia, e um ladrão bom ainda passa'),
    'fogueiro': (2, 'ele', 'dorme ao pé da brasa: ela não apaga', 'é uma boca a mais à mesa'),
    'mao_velha': (3, 'lugar', 'uma vez por 91 dias, salva metade da matéria de uma obra que se perde', 'com núcleo na bigorna, larga o avental por 28 dias'),
}
VAGAS_APRENDIZ = {1: 1, 2: 1, 3: 2, 4: 3, 5: 3}

# visita: (peso, rótulos de a, b, c). O padrão é sempre c. Os {} saem na hora.
VISITAS = {
    'ladrao': (3, 'seguir o rastro agora (Percepção contra 24: {chance}%; se der, quem a levou leva a mal)', 'dar parte à guarda (1 em 3 de achar; ela cobra um terço do valor: {terco} de prata)', 'deixar para lá (a peça não volta)'),
    'selo': (3, 'pagar a um dos dois ({taxa} de prata; o outro leva a mal)', 'pagar aos dois ({dobro} de prata)', 'não pagar a nenhum (os dois levam a mal; na terceira vez lacram o balcão)'),
    'recruta': (2, 'dar {peca} a {rapaz} (a peça fica com {rapaz} e não volta para você; 28 a 56 dias fora, sem trabalhar nem receber)', 'pagar 40 de prata para outra pessoa ir no lugar', 'deixar ir de mãos vazias ({rapaz} leva a mal; 28 a 56 dias fora, sem trabalhar nem receber; 1 em 4 não volta)'),
    'curioso': (2, 'vender a página por {preco} de prata ({pagina}: em 28 dias um ferreiro daqui também a sabe, e melhora com ela)', 'mostrar a página errada (quem está na casa vê; em 28 dias quem veio descobre, e leva a mal)', 'mandar embora (1 em 3 volta de noite {leva})'),
    'fugido': (2, 'esconder por uma noite (fica devendo; 1 em 6 quem procura sabe, e leva a mal)', 'dar de comer e mandar seguir (3 de prata)', 'fechar a porta (quem veio leva a mal)'),
    'comprador': (1, 'vender a casa por {total} de prata, em 3 partes de 28 em 28 dias (quem compra paga a semana, leva 1/3 do que sobrar de cada venda da casa depois das outras partes, e você não sobe nem troca canto)', 'recusar e contar aos vizinhos (quem veio leva a mal)', 'recusar (outra pessoa pode propor em meio ano)'),
    'fumaca': (1, 'subir a chaminé (40 de prata)', 'apagar a brasa de noite (91 dias sem ela)', 'não fazer nada (quem veio leva a mal)'),
}
LETRAS_VISITA = ('a', 'b', 'c')

# a loja: preço -> (fração do valor, chance na semana)
LOJA = {'barato': (.70, .45), 'justo': (.80, .30), 'caro': (1.0, .18)}
FREGUES_BARATO = ('lavrador', 'guarda', 'aventureiro', 'caçador')
FREGUES_CARO = ('senhor', 'mercador', 'mestre', 'aventureiro')
FUNDOS = dict(cada=28, sobre=1.15, sabe=.10, longe=3)      # longe: de quantos trechos de estrada ainda vem quem compra por baixo do pano
FILIAL = dict(prata=200, blocos=10, parte=.20)
FIADO_PARTES = 12
ARCA = dict(pecas=6, bens=30, prata=300)

# o ritmo único da área
RITMO = dict(porta=7, caixa=5, volta=21, dilema=35, visita=28, mesma_volta=182, prazo=dict(volta=14, dilema=7, visita=5, passa=7), padrao=dict(volta='z', dilema='z', visita='c', passa='b'), cede=14)
ORDEM = ('passa', 'volta', 'dilema', 'visita')
AGENDA = ((5, 'sinal'), (10, 'volta_boa'), (17, 'frase'), (24, 'falsa'), (31, 'dilema'), (38, 'volta_pesada'), (45, 'ditado'), (52, 'quebrador'), (60, 'vento'))
QUEDA = 14
SOMA = dict(alta=5, baixa=7, desde=3)      # o teto de tudo o que a área soma numa obra: categoria 3 para cima, +5; abaixo, +7
MESA_BYTES = 240
FIM_MAX = 20
VEM_MAX = 60     # o que está marcado para chegar: uma porta por semana e um ano de prazo cabem; nada prometido se perde da lista

DONO_PARTE = 3      # casa vendida: quem a comprou leva 1 de cada tantas pratas do balcão

# ---------- a tabela das letras ----------
# chave: P visita letra. Valor: (o que a porta promete, (o que custa, o que muda), ...); mais de um par é sorte, e a porta diz a chance.
# "de quem" é quem veio; "dele" é o personagem. É medida, não desejo: a P6 de provas_casa_letras.py responde cada letra de verdade e confere as três coisas, e que todo custo está escrito na porta.
# (`python3 provas_casa_letras.py tabela` mede tudo outra vez.) A letra que mudar de efeito muda aqui, ou a prova cai.
LETRAS = {
    'P ladrao a': ('seguir o rastro agora (Percepção contra 24: 66%; se der, quem a levou leva a mal)', ('', ''), ('', 'a peça fica dele, memória de quem-')),
    'P ladrao b': ('dar parte à guarda (1 em 3 de achar; ela cobra um terço do valor: 60 de prata)', ('', ''), ('prata', 'a peça fica dele')),
    'P ladrao c': ('deixar para lá (a peça não volta)', ('', '')),
    'P selo a': ('pagar a um dos dois (9 de prata; o outro leva a mal)', ('prata', 'memória de quem+, memória do outro-, prata de quem+')),
    'P selo b': ('pagar aos dois (18 de prata)', ('prata', 'prata de quem+, prata do outro+')),
    'P selo c': ('não pagar a nenhum (os dois levam a mal; na terceira vez lacram o balcão)', ('', 'casa.selo_nao, memória de quem-, memória do outro-')),
    'P recruta a': ('dar espada Incomum [i0735] a Helena (a peça fica com Helena e não volta para você; 28 a 56 dias fora, sem trabalhar nem receber)', ('a peça fica de outra pessoa', 'fora: de outra pessoa')),
    'P recruta b': ('pagar 40 de prata para outra pessoa ir no lugar', ('prata', 'prata de quem+')),
    'P recruta c': ('deixar ir de mãos vazias (Helena leva a mal; 28 a 56 dias fora, sem trabalhar nem receber; 1 em 4 não volta)', ('', 'da casa: de outra pessoa, memória de outra pessoa-'), ('', 'fora: de outra pessoa, memória de outra pessoa-')),
    'P curioso a': ('vender a página por 30 de prata (a liga clara: em 28 dias um ferreiro daqui também a sabe, e melhora com ela)', ('', 'chega c:copia em 28, prata de quem-, prata+')),
    'P curioso b': ('mostrar a página errada (quem está na casa vê; em 28 dias quem veio descobre, e leva a mal)', ('', 'a casa viu, chega c:curioso em 28')),
    'P curioso c': ('mandar embora (1 em 3 volta de noite para levar espada Rara [i0736], se a guarda da casa não o segurar)', ('', ''), ('', 'chega c:ladrao em 3')),
    'P fugido a': ('esconder por uma noite (fica devendo; 1 em 6 quem procura sabe, e leva a mal)', ('', 'memória de outra pessoa-, memória de quem+'), ('', 'memória de quem+')),
    'P fugido b': ('dar de comer e mandar seguir (3 de prata)', ('prata', 'memória de quem+, prata de quem+')),
    'P fugido c': ('fechar a porta (quem veio leva a mal)', ('', 'a casa viu, memória de quem-')),
    'P comprador a': ('vender a casa por 600 de prata, em 3 partes de 28 em 28 dias (quem compra paga a semana, leva 1/3 do que sobrar de cada venda da casa depois das outras partes, e você não sobe nem troca canto)', ('', 'casa.vendida, chega c:parte em 28, prata de quem-, prata+')),
    'P comprador b': ('recusar e contar aos vizinhos (quem veio leva a mal)', ('', 'casa.comprador_dia, memória de outra pessoa+, memória de quem-, memória do outro+')),
    'P comprador c': ('recusar (outra pessoa pode propor em meio ano)', ('', 'casa.comprador_dia')),
    'P fumaca a': ('subir a chaminé (40 de prata)', ('prata', 'memória de quem+')),
    'P fumaca b': ('apagar a brasa de noite (91 dias sem ela)', ('', 'casa.calado')),
    'P fumaca c': ('não fazer nada (quem veio leva a mal)', ('', 'memória de quem-')),
}
