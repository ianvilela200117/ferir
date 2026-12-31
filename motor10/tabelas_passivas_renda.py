#!/usr/bin/env python3
"""tabelas_passivas_renda.py — a área 9, parte 2: os 10 combinados (o que rende sozinho). A conta mora em passivas_renda.py.

AS CINCO PERGUNTAS (DESENHO §0), por combinado, numa linha cada:
  Faz de diferente? Ele escolhe a quem ensina, de quem é a obra, onde dorme, se é visto e do que vive: cinco portas, um lado só.
  Quando é ruim?    Todo combinado tem defeito que vale todo dia (o metal que é seu, a página que deixa de ser sua, o desafeto que o acha na cadeira) e quebra no segundo sinal.
  Quem mais quer?   O aprendiz que o outro mestre alicia, o falsário, o senhor atrás da peça, o bando atrás da mina, o guarda atrás do ninho; a gente do mundo tem os mesmos (combinado_de).
  Combina e briga?  Os 11 braços dados mudam o número quando dois se encontram; a porta fechada, a jura e o ramo proíbem.
  Que história?     Cada quebra tem três saídas, e nenhuma é de graça.
"""

# mão: (vezes o que rende, % por semana de andar um passo, dias entre dois zelos)
MAO = {'folga': (0.5, 3, 28), 'justo': (1, 7, 28), 'aperto': (2, 20, 56)}

BANCO_FICA = 4      # (variedade) em 10: a chance de o aprendiz segurado ficar (a frase e o dado saem daqui)
BIGORNA = {'folga': 5, 'justo': 8, 'aperto': 14}      # (variedade) a paga do inquilino por semana fora (a frase e a conta saem daqui)

# K: (nome, porta, lado, o que se diz na oferta, o que custa)
RENDE = {
    'banco': ('o Banco do Aprendiz', 'saber', 'um aprendiz na sua bigorna: ajudante nas suas obras até a Incomum e, ensinado o malho, uma peça Comum por semana: metade do que a loja der, ou a peça', '3 de prata por semana de pão e cama, e 2 de metal seu por peça: o que você deixar com ele, o da guarda da oficina ou, com você na vila, o da sua carga'),
    'punho': ('o Punho Espalhado', 'saber', 'os que aprenderam com você mandam o que acham', 'o que se ensina deixa de ser só seu'),
    'parte': ('a Parte da Marca', 'obra', 'uma parte de cada revenda de arma sua', 'quem forja igual vai querer o seu sinal; a obra dada não paga nada'),
    'fica': ('a Peça que Fica', 'obra', 'uma peça sua serve o lugar', 'a melhor obra não está na sua mão no dia em que precisar; a peça se gasta'),
    'pe_fogo': ('o Sono ao Pé do Fogo', 'casa', 'o fogo aceso cura e descansa', '1 de carvão ou 2 de lenha por noite, da carga, da oficina ou comprado na loja; e todos sabem onde você dorme'),
    'bigorna_rua': ('a Bigorna Emprestada', 'casa', 'um sem porta paga a sua semana', 'quem usa a bigorna vê o que está na oficina'),
    'cadeira': ('a Cadeira na Taverna', 'rua', 'na semana em que senta, alguém vem até você', 'uma rodada de 6 de prata agora; quem pede pão leva 1 de comida da sua carga; e quem lhe quer mal, a até 3 estradas, mexe nela primeiro'),
    'ouvido': ('o Ouvido na Porta', 'rua', 'um fato por semana, de outro lugar', '2 de prata por semana, e o ouvido escuta dos dois lados'),
    'meia': ('a Meia do Veio', 'mato', 'metade do que ele tirar é sua', 'a ferramenta que você forjou vai com ele; o ermo se gasta, ela também, e o risco é dele'),
    'corvo': ('o Corvo da Cumeeira', 'mato', 'o corvo traz o que é dos outros', '1 de comida por semana, e tudo o que ele traz foi furtado'),
}
# o que a mão muda em cada um, dito ao aceitar e ao puxar (o que não muda nada de contável não tem linha)
MAO_DIZ = {
    'banco': {'folga': 'uma peça a cada duas semanas', 'justo': 'uma peça por semana', 'aperto': 'duas peças por semana, com o dobro do metal'},
    'punho': {'folga': 'uma notícia a cada 56 dias', 'justo': 'uma a cada 28', 'aperto': 'uma a cada 14'},
    'parte': {'folga': '1,5% de cada revenda', 'justo': '3%', 'aperto': '6%, e a loja paga menos pelas peças que você mesmo vende'},
    'fica': {'folga': 'trancada: serve semana sim, semana não', 'justo': 'serve toda semana', 'aperto': 'emprestada a quem precisa: serve em dobro'},
    'pe_fogo': {'folga': 'só a obra do dia seguinte, sem curar', 'justo': 'cura, e o primeiro bloco da obra não cansa', 'aperto': '3 de carvão ou 6 de lenha por noite, e os dois primeiros blocos não cansam'},
    'bigorna_rua': {'folga': f"{BIGORNA['folga']} por semana, só para a semana da oficina", 'justo': f"{BIGORNA['justo']} por semana", 'aperto': f"{BIGORNA['aperto']} por semana"},      # (variedade)
    'cadeira': {'folga': 'vem alguém em metade das semanas', 'justo': 'uma pessoa na semana em que você senta', 'aperto': 'duas pessoas, e 4 de prata em rodadas nessa semana'},
    'ouvido': {'folga': 'um fato a cada duas semanas', 'justo': 'um fato por semana', 'aperto': 'dois assuntos por semana'},
    'meia': {'folga': '1 por semana para você', 'justo': '2 por semana', 'aperto': '3 por semana, cavando fundo, e a ferramenta gasta em dobro'},
    'corvo': {'folga': 'um achado a cada duas semanas', 'justo': 'um por semana', 'aperto': 'dois por semana, da casa que você apontar (`puxa corvo aperto casa=PESSOA`)'}}
ORDEM = ('pe_fogo', 'banco', 'bigorna_rua', 'corvo', 'cadeira', 'meia', 'ouvido', 'parte', 'punho', 'fica')      # a ordem em que o mundo os oferece (D§12: a bigorna antes do corvo quando há atraso)
PORTA_LADOS = {'saber': ('banco', 'punho'), 'obra': ('parte', 'fica'), 'casa': ('pe_fogo', 'bigorna_rua'), 'rua': ('cadeira', 'ouvido'), 'mato': ('meia', 'corvo')}

ARMAS_APRENDIZ = ('adaga', 'espada', 'machado', 'maça', 'lança', 'martelo')      # o que o aprendiz faz sozinho com 2 de metal: a que a loja dali paga melhor
DA_OFICINA = ('banco', 'pe_fogo', 'bigorna_rua', 'corvo')      # os que moram na oficina dele: sem ela, acabam

# os 11 braços dados (D§5.4): o par -> a chave
BRACOS = {frozenset(p): k for p, k in (
    (('banco', 'meia'), 'metal'), (('banco', 'fica'), 'polidor'), (('punho', 'bigorna_rua'), 'inquilino_discipulo'), (('parte', 'ouvido'), 'nome_do_falso'),
    (('parte', 'cadeira'), 'falsa_a_mesa'), (('pe_fogo', 'corvo'), 'corvo_acorda'), (('bigorna_rua', 'ouvido'), 'olho_na_porta'),
    (('pe_fogo', 'mao_brasa'), 'dia_de_fogo'), (('banco', 'erro_guardado'), 'olha_o_erro'), (('cadeira', 'fiel_balanca'), 'causas_a_mesa'), (('meia', 'deixa_um'), 'pedra_em_cima'))}

# os dois sinais de cada quebra (D§5.8); {com} e {lid} são preenchidos
SINAL = {
    'banco': ('há limalha fresca na bigorna, de manhã', 'há na feira uma peça boa, da sua escola, sem o seu sinal'),
    'punho': ('alguém que você nunca viu faz a sua têmpera', 'uma lâmina do seu jeito abriu na mão de um homem'),
    'parte': ('uma loja pagou por peça que você não lembra', 'alguém lhe mostra uma quebrada, com o seu sinal'),
    'fica': ('alguém mediu a peça com um cordão', 'o senhor perguntou, em público, de quem ela é'),
    'pe_fogo': ('uma brasa acordou a um palmo da manta', 'há pegada na cinza, do lado de dentro'),
    'bigorna_rua': ('a bigorna tem uma pancada que não é sua', 'na vila já dizem "a oficina do" outro'),
    'cadeira': ('a cadeira estava quente quando você chegou', 'riram da sua história antes do fim'),
    'ouvido': ('a letra dele tremeu', 'ele mandou dizer que está tudo bem, e você não perguntou'),
    'meia': ('pó na sopa: ele tosse e diz que não é nada', 'uma escora estalou, e ele mandou o filho ficar em cima'),
    'corvo': ('uma menina apontou para o seu telhado', 'o guarda subiu uma escada, na casa ao lado'),
}
RASTRO = 'alguém de fora pagou a bebida dele'

# a quebra: (o que aconteceu, a, b, c). O padrão é sempre a c.
QUEBRA = {
    'banco': ('{com} quer o nome na porta', 'os dois nomes: um ano sem sobressalto, e o nome dele vai nas peças', 'soltar, com um martelo seu: vira ferreiro noutra vila e fica devendo', f'segurar: {BANCO_FICA} vezes em 10 fica, e cala; nas outras vai embora com mágoa, e leva uma peça das que guardava para você'),
    'punho': ('morreu gente com o que um discípulo seu ensinou errado', 'ir lá e refazer a lição na praça (3 blocos, no lugar dele)', 'negar o discípulo: deixa de ser seu, magoado, e por 91 dias nenhum manda nada', 'calar: fama −3, e por 91 dias a loja paga 10% menos pelas suas peças'),
    'parte': ('há um falsário com o seu sinal, e a marca apanha', 'ir atrás dele (3 blocos)', 'mudar o sinal (8 blocos; peça velha nunca mais paga)', 'deixar valer: metade da parte passa a ser dele'),
    'fica': ('vêm buscar a peça que você deixou {lid}', 'ficar e guardar (3 noites: basta 6 vezes em 10, ou 3 em 4 se o seu aprendiz está lá; se não basta, a peça se vai)', 'ceder a peça ao senhor: a gente do lugar não gosta', 'não estar lá: a peça muda de dono'),
    'pe_fogo': ('fogo de noite na oficina: ela se perde, com o que está lá dentro e os outros tratos dela, e salva-se um', 'quem dorme ali perto', 'a melhor peça solta (`peca=ITEM` escolhe)', 'a guarda da oficina (metade das vezes, quem dorme perto sai com os braços queimados)'),
    'bigorna_rua': ('há outro nome na porta da sua oficina', 'fazer dele sócio: é para sempre, metade da paga passa a ser a parte dele, e a bigorna segue de dois', 'pôr na rua: a mágoa fica, e conta uma página sua', 'vender-lhe a oficina (150, em 15 por semana; os outros tratos dela acabam junto)'),
    'cadeira': ('alguém está sentado na sua cadeira, e a taverna calou', 'puxar outra e pagar o copo dele: ele fica seu amigo, e a cadeira se vai por 91 dias', 'mandar levantar (metade das vezes, o Carisma ajuda; se não colar, a cadeira se vai por 91 dias)', 'sair sem falar: a cadeira se vai, e 1 de fama'),
    'ouvido': ('pegaram {com} escutando', 'ir buscar, onde ele está (um dia; ele deixa aquela terra pela vila da sua oficina, ou, sem ela, pela mais próxima, e o trato acaba)', 'pagar a fiança (20 a 60 de prata; 28 dias sem ouvido)', 'dizer que não o conhece: ele conta a todos o que escutava'),
    'meia': ('a galeria veio abaixo com {com} dentro. Há ar para 6 blocos', 'cavar você (um bloco pesado por vez: `passivas.py acaba meia a com=PESSOA,PESSOA`; por bloco, 15 em 100, mais 5 por ajudante e por grau da sua mão de coleta, e 1 em 10 de o teto o ferir)', 'pagar braços: até 4, 5 de prata cada, os que a sua bolsa der; cada um tem 15 em 100 de o tirar com vida', 'fechar a boca e rezar: com você no lugar, ele morre lá dentro; com você longe, o povo o tira 4 vezes em 10'),
    'corvo': ('estão à porta, com o ninho na mão', 'devolver tudo na praça, dizendo de quem é, e a prata das moedas', 'dizer que é bicho (metade das vezes não cola: fama −2)', 'entregar o corvo'),
}

# mexer na alça dos outros (D§5.9): o que se faz, e o que acontece no terceiro passo
MEXE = {'banco': ('uma peça melhor na mão do aprendiz, e uma cama', 'ele troca de mestre'), 'parte': ('forjar com o sinal do outro', 'a marca do outro apanha'),
        'ouvido': ('contar ao ouvido uma mentira que alguém de mando vai seguir', 'quem manda age no lugar errado'), 'cadeira': ('sentar nela', 'a taverna escolhe')}

# quem vem à cadeira (D§5.6): (k, peso)
VEM = (('fregues', 25), ('recado', 25), ('juizo', 15), ('fome', 15), ('de_fora', 10), ('ninguem', 10))

# o que o corvo traz (D§5.7): k: (o que é, ao devolver a mais, ao guardar ou usar)
ACHADO = {
    'moeda': ('uma moeda de alguém', 'conta a história da moeda, e é só', 'fica na sua bolsa'),
    'anel': ('um anel de casado', 'agradece, e você fica sabendo o que quer da vida', 'um mercador dá até 4 de prata, e o dono acaba sabendo'),
    'botao': ('um botão, caído onde o dono não devia estar', 'agradece e cala', 'guarda-se o que se viu no caderno'),
    'chave': ('uma chave de porta de casa', 'passa a confiar em você', 'fica anotado de que porta é'),
    'carta': ('meio papel, rasgado', 'agradece, e você fica sabendo a quem deve', 'a outra metade tem dono, que paga até 10'),
    'lasca': ('uma lasca de pedra, de mineiro ou caçador', 'agradece', 'fica anotado de onde veio'),
    'vidro': ('uma conta, um prego, um selo de fora', 'agradece, sem explicar', 'fica anotado de onde veio'),
    'dente': ('um dente de leite', 'a criança agradece', 'ninguém guarda isso por querer'),
}

# a peça que fica: a família da essência dela -> (para o lugar, para ele)
FICA = {
    'fundo': ('o lugar aguenta mais', 'nada além disso'),
    'brasa': ('quem está ferido ali sara um dia a mais por semana', 'o mesmo, no dia em que chega'),
    None: ('tocam nela antes de viajar', '+1 de fama por 28 dias'),
}
PAPEL_GUARDIAO = ('sacerdote', 'taverneiro', 'capitão')
PAPEL_OUVIDO = ('taverneiro', 'criança', 'guarda', 'ladino', 'bardo', 'escriba', 'barqueiro', 'mercador')
