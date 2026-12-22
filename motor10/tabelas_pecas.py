"""tabelas_pecas.py — MOTOR 10, A PARTE 2, FASE 5a: AS PEÇAS DO MUNDO (o contrato: projeto/etapa_efeitos/DESENHO.md, 4.6 e 4.7; a regra: o capítulo 35, rascunho em
projeto/etapa_pecas/regras_pecas.md). Nenhum número da fase 5a mora fora desta página.

OS TEMAS DO NOME (D1, 2.12): o nome da peça da história ("Martelo da Aurora") diz o tema; o tema dá o primeiro efeito (o primeiro da lista dele que cabe na peça: os dois do
D1 vêm na frente; os outros são a LEITURA da construção para o tipo de peça que o D1 não cobre) e, da Lendária para cima, o PODER DE LENDA.
O PODER DE LENDA: um apelão de regra só daquela peça (ocupa 2 lugares na sintonia, e é o apelão de regra dela), com o dito do tema; cada um medido no cenário dele, de 20 a 40.
O TESOURO (4.7): a peça Rara ou melhor da masmorra e do dragão sai com efeito pela chance da categoria.
A SEDE e O VIDRO (4.6): os efeitos com preço.
"""
MARCO = 'entrada/5a'                # o marco da entrada no mundo.oculto (o dia)

# ---------- OS TEMAS (D1 2.12): as palavras do nome, a ordem do primeiro efeito, o poder de lenda ----------
TEMAS = {
    'aurora':    dict(nomes=('da Aurora', 'da Vigília'), efeitos=('luz', 'certeira', 'foco_certeiro', 'temivel', 'coragem')),
    'juramento': dict(nomes=('do Juramento', 'da Promessa'), efeitos=('firmeza', 'robusta', 'firme', 'guarda', 'nao_quebra')),
    'noite':     dict(nomes=('da Última Noite', 'do Eclipse', 'do Corvo'), efeitos=('medo', 'temivel', 'coragem', 'dominio')),
    'rei':       dict(nomes=('do Rei Velho', 'da Ponte', 'da Coroa Partida'), efeitos=('guarda', 'guardia', 'couraca', 'aparadora', 'derruba', 'firmeza', 'foco_certeiro')),
    'inverno':   dict(nomes=('da Serra', 'do Inverno'), efeitos=('couraca', 'expoe', 'guarda_magica', 'guarda', 'chama')),
    'lobo':      dict(nomes=('do Lobo', 'do Sangue Antigo', 'da Viúva', 'da Fome'), efeitos=('sangria', 'vampira', 'regenera', 'temivel', 'coragem', 'chama')),
    'cinzas':    dict(nomes=('das Cinzas', 'do Primeiro Fogo'), efeitos=('brasa', 'chama', 'devolve', 'temivel', 'guarda_magica')),
    'mare':      dict(nomes=('da Maré', 'do Exílio'), efeitos=('arrancada', 'ponta_certa', 'aparadora', 'leve', 'nao_quebra')),
    'sete':      dict(nomes=('dos Sete',), efeitos=('segundo_golpe', 'varredura', 'devolve', 'guardia', 'foco_certeiro', 'coragem')),
    'silencio':  dict(nomes=('do Silêncio',), efeitos=('atar', 'aturdir', 'refletora', 'firmeza', 'robusta', 'foco_certeiro')),
}
LENDA_DESDE = 5                     # da Lendária para cima, o poder de lenda (4.7)
SEM_FERREIRO = 40                   # (a obra do rival sem ferreiro na capital: gente de 50 em tudo (5 em cada um dos oito lugares das quatro partes), sem mão nem ferramenta; somam-se a matéria e o núcleo)
# A OFICINA DO FERREIRO DO MUNDO (a decisão do Mestre sobre a D1: o mestre de uma capital não trabalha sem ferramenta). Pela mão de quem forja (a mínima: Mestre 6, Treinado 4,
# Iniciante 2; o Leigo, nada): o martelo e a tenaz da categoria do nível da oficina do lugar + `ferramenta` (a grande forja da capital, 3: o Mestre com as Épicas), e
# `preparos` dos quatro (receita, ajudante, fogo, bigorna) valendo até essa categoria. Só na conta da obra do rival e do ferreiro (pecas.obra): nenhum item nem prata no save;
# o jogador usa as dele. Medido (MU3, 2.000 obras; o Dia 310, a obra de quatro partes): o mestre da capital leva o núcleo Épico ao Épico em 25 a 45% (a meta do Mestre do mundo; medido 27%; sem a oficina, 3%).
OFICINA_MUNDO = {6: dict(ferramenta=0, preparos=4), 4: dict(ferramenta=-1, preparos=2), 2: dict(ferramenta=-2, preparos=0)}
HISTORIA_DESDE = 3                  # as peças altas da história: da Épica para cima

# ---------- OS PODERES DE LENDA (a chave na peça: 'lenda_TEMA'; o número de cada um, medido no cenário dele: MU5, de 20 a 40) ----------
LENDAS = {
    'lenda_aurora':    dict(tema='aurora', nome='a primeira luz', dito='quem anda com o dono não treme, e ele sai antes de todos',
                            faz='a luta inteira, o dono tem uma ação a mais por rodada (a Arrancada que não acaba) e quem o enfrenta tem a luz nos olhos (−{ofusca} no acerto); no começo de cada rodada, os aliados a {casas} casas saem do abalado e do acuado',
                            rodadas=99, ofusca=8, casas=2, cena='duelo'),
    'lenda_juramento': dict(tema='juramento', nome='o voto que segura', dito='contra quem ele jurou, o dono não cai',
                            faz='uma vez por luta, o golpe de quem o dono jurou (o rancor dele) que o derrubaria o deixa com {fracao} do PV; não gasta o salvamento do dia',
                            fracao=0.75, usos=1, cena='o jurado'),
    'lenda_noite':     dict(tema='noite', nome='a noite que não acaba', dito='o escuro é do dono',
                            faz='no escuro, o escuro não pesa no golpe nem no tiro do dono, e pesa {vezes} vezes no dos inimigos dele', vezes=3, cena='escuro'),
    'lenda_rei':       dict(tema='rei', nome='ninguém passa', dito='enquanto o dono está de pé, ninguém toca em quem ele guarda',
                            faz='todo golpe em quem o dono guarda (e, com a lenda, em todo aliado colado a ele) vai no dono, sem gastar a reação; e o dono, guardando alguém colado, é o muro: +{defesa} na Defesa e {corte} menos de dano em todo golpe que leva', casas=1, defesa=3, corte=0.4, todos=True, muro=True, cena='3 contra 3'),
    'lenda_inverno':   dict(tema='inverno', nome='o frio que prende', dito='o que o frio toca não anda',
                            faz='o golpe que fere deixa o alvo exposto até o fim da rodada seguinte e preso (não anda; −Defesa do preso) enquanto exposto', rodadas=2, cena='duelo'),
    'lenda_lobo':      dict(tema='lobo', nome='a lâmina que lembra', dito='o terceiro golpe no mesmo corpo não acha armadura',
                            faz='do {n}º golpe que acerta o mesmo alvo em seguida (sem trocar de alvo; o erro não quebra a conta), a armadura não conta', n=3, erro_zera=False, cena='duelo'),
    'lenda_cinzas':    dict(tema='cinzas', nome='o fogo que pula', dito='o fogo dele não fica num corpo só',
                            faz='o golpe que fere abre um filete de fogo ({fracao} do golpe por rodada, 3 rodadas) e o fogo pula, igual, em cada inimigo colado ao queimado; e no começo de cada rodada, de cada queimado aos colados dele', contagio=True, fracao=0.8, cena='um contra dez'),
    'lenda_mare':      dict(tema='mare', nome='a volta da maré', dito='quem tenta o dono leva a volta',
                            faz='até {vezes} vezes por rodada, golpeado de perto (acerte ou erre), o dono dá um golpe de graça em quem o golpeou', vezes=2, no_erro=True, cena='duelo'),
    'lenda_sete':      dict(tema='sete', nome='os sete de uma vez', dito='os sete de uma vez',
                            faz='{usos} vez por luta, o golpe que acerta pega também cada outro inimigo colado, com o dano inteiro', usos=1, cena='um contra dez'),
    'lenda_silencio':  dict(tema='silencio', nome='o silêncio', dito='o atado não grita nem chama',
                            faz='o golpe que fere ata (a carga de Mana do Atar) e cala o alvo até o fim da rodada seguinte: o calado, o atado e quem está a {colado} casas do dono não lançam feitiço nem dão ordem; e o silêncio desfaz a voz: o escudo de feitiço do ferido cai, o que ele canalizava se perde, e o dono se solta do feitiço que o prendia ou cegava',
                            rodadas=2, desfaz=True, colado=3, cena='o clérigo contra o mago'),
}
def lenda_de(tema): return f'lenda_{tema}'

# ---------- A HISTÓRIA PELA SEMENTE (4.7) ----------
# o primeiro efeito sai do tema; os outros, entre os que cabem (sem o defeito, sem os de antes, sem apelão de regra, sem cheio, sem preço), na ordem da semente
CONTRA_HISTORIA = ('bicho', 'morto', 'gente', 'dragão')     # a Caçadora da história: contra quem, pela semente (o povo fica de fora: LEITURA)

# ---------- O TESOURO (4.7): a chance da categoria e quantos efeitos ----------
TESOURO_CHANCE = {2: 0.25, 3: 0.50, 4: 0.75, 5: 1.0, 6: 1.0, 7: 1.0}
TESOURO_EFEITOS = {2: 1, 3: 1, 4: 2, 5: 2, 6: 2, 7: 2}

# ---------- A SEDE (4.6): o Ferro Rancoroso ----------
SEDE = dict(porta=3,                # arma; porta Épica
            dano=0.50,              # +50% de dano até o fim da luta (no grupo PEÇAS, até o teto dele)
            acorda_pv=0.5,          # quem o jogador não comanda acorda a Sede quando o PV dele cai abaixo disto (LEITURA)
            desce_dias=7,           # a maldição desce um passo a cada 7 dias sem a Sede
            maldicao=dict(nome='a Sede', tipo='míngua'),     # o molde: o tipo da maldição (o relógio de 6 passos); a condição: a contrapeça
            nome='Sede', faz='1 ação (`sede`): +50% de dano até o fim da luta; a mão não larga a peça, e cada luta em que acorda anda um passo da maldição')

# ---------- O VIDRO (4.6) ----------
VIDRO = dict(regra=1,               # o efeito de regra: uma força acima da que a categoria abre
             numero=2)              # o de número: o valor de duas categorias acima (até a Primordial)
