#!/usr/bin/env python3
"""tabelas_vestes_foco.py — A ETAPA DA VARIEDADE, área 6, parte 2: O FOCO, A FERRAMENTA e O QUE DEIXA ATRAVESSAR (o desenho: areas/06_equipamentos.md, 3.2, 3.3, 3.4 e 3.8; as contas: vestes_foco.py).

As cinco perguntas (DESENHO §0):
  1. Que decisão nova? Esperar a chuva ou lançar já; que foco e que martelo levar; quem do grupo vai com a peça certa e quem paga o caminho de cara limpa.
  2. Quando é ruim? A hora má; o `custa` do foco e da ferramenta de parte de chefe ou de núcleo; o [g] que racha a peça; o lugar que cobra de quem não se vestiu.
  3. Quem mais quer? Quem lança do outro lado usa as mesmas leis; o freguês pede pelo avesso (`pede`); o mundo atravessa pela mesma tabela.
  4. Combina ou briga? A hora boa de um é a má de outro; a Mana que o foco poupa soma com a da lenha; nenhuma soma da bancada passa de +3.
  5. Que história nasce? O martelo que só ele sabe usar; o grupo parado na boca porque falta uma máscara.

Só está aqui o que o código faz. Linha que não coube ficou de fora inteira (a lista, no texto da regra): no nível dela o foco fala no de baixo.
"""
import re

# ================================================================ O FOCO
# FOCO[e] = {1, 2, 3 (só os que o código faz), 'custa', 'pede'}. 1 = 'hora' é a regra de 3.2.
FOCO = {}
def _f(e, um, dois, tres, custa, pede): FOCO[e] = {n: t for n, t in ((1, um), (2, dois), (3, tres)) if t}; FOCO[e].update(custa=custa, pede=pede)

_f('fogo', 'hora', None, '`poupar em NOME, NOME` antes de um feitiço de fogo: quem você disser não queima [g]', 'fogo lançado dentro de casa pega em você: filete de 2 por 2 rodadas', 'incendiário de aluguel; bombeiro de vila')
_f('gelo', 'hora', '`suspender` antes de um feitiço com alvo: paga agora, ele fica no ar e sai no começo do seu turno seguinte. Um por vez; você caiu, ele se perde [g]', '1/L congela metade do primeiro feitiço inimigo que lhe tiraria 5% do PV ou mais: a outra metade entra; a que ficou no ar cai duas rodadas depois NA CASA onde você estava, esteja quem estiver. `suspender` continua valendo [g]', 'dedo dormente: -1 em golpe de arma', 'duelista de Orvália')
_f('raio', 'hora', 'o feitiço de raio escolhe o segundo alvo, o mais perto do primeiro a até 3 casas: leva metade', 'guarda a tempestade: uma vez a cada 30 dias, debaixo de chuva, `vestes.py guarda`. Na luta a céu aberto, `chamar tempestade` (1 ação) a solta: chove 5 rodadas, e nelas o raio que salta para o segundo leva o dano inteiro [g]', 'metal no corpo: quando você lança raio ele passa por você e fere 5% do PV', 'capitão de navio parado')
_f('terra', 'hora', '`casca`, `escudo` e `muralha-de-luz` seus não vencem por prazo: ficam até o fim da luta', 'o chão diz quem pisa nele: ninguém pega o seu lado de surpresa, e quem some a até 20 casas você acha. Em água o chão não diz nada. As paredes seguem sem prazo', 'não se salta com ele na mão', 'mestre de mina')
_f('vento', 'hora', None, 'feitiço de um alvo pega os que estão a 1 casa dele, com metade do dano: os seus também', 'os estados que você lança duram uma rodada a menos', 'arqueiro que envelheceu')
_f('peso', 'hora', 'o seu feitiço que fere derruba: Firmeza do alvo, um por turno', '1/L `dobrar em NOME` (1 ação, Firmeza): por 3 turnos anda 1 casa por vez e fica pesado; no começo de cada turno dele perde 2 de fôlego [g]', 'não se lança correndo: andou 2 casas, não lança', 'quem caça grifo')
_f('água', 'hora', 'a sua cura pega dois, o segundo a até 3 casas: cada um leva dois terços', '1/L `apagar` (1 ação): o campo do outro lado, ou o que alguém canaliza, se desfaz; a casa do mais perto deles molha [g]', 'na seca, a hora é sempre má: com calor no céu não há desconto', 'parteira; frei de enfermaria')
_f('sal', 'hora', None, '1/L `fechar` (1 ação): enquanto você não sair da casa, nada chamado nem saltado entra a até 6 casas: nem o seu [g]', 'a sua cura rende metade em quem tem ferida aberta', 'quem guarda cemitério')
_f('luz', 'hora', None, 'no começo do seu turno, a sombra em campo se desfaz sem Mana: a sua também', 'lançar no escuro diz a todos onde você está: -1 de Defesa até o seu turno', 'inquisidor; marido desconfiado')
_f('sombra', 'hora', None, '`marcar` (sem ação) deixa a sua sombra na casa; `trocar`, uma vez por turno, leva você de volta a ela [g]', 'ao sol (sem escuro nem neblina) o seu feitiço fere 10% menos', 'espião de corte')
_f('som', 'hora', None, '1/L `esperar em NOME` (1 ação): quem canaliza para no meio da palavra; a Mana volta para ele [g]', 'lançar acorda e chama: quem o ouve ataca você melhor (-1 de Defesa até o seu turno)', 'mestre de tropa')
_f('silêncio', None, '`calar em NOME` (1 ação, Firmeza): 1 turno sem lançar', '1/L `calar o lugar` (1 ação): 4 casas à sua volta, 3 rodadas: ninguém lança nada ali, nem você [g]', 'não abençoa nem comanda de voz: `bênção` não sai', 'ladrão que aprendeu a ler')
_f('vida', 'hora', 'a sua cura fecha ferida: a leve sara, a grave vira leve; uma vez por pessoa por luta', '1/L `devolver em NOME` (1 ação) quem caiu nesta rodada ou na anterior e não morreu: de pé, com 20% do PV; leva metade da Mana que lhe resta (no mínimo 4) e o salvamento do dia dele [g]', 'não lança nada que envenene ou apodreça', 'capelão de guerra')
_f('podridão', 'hora', None, '1/L `erguer em NOME` (1 ação) quem morreu nesta luta: luta por você com metade do PV até o fim da luta, e volta a ser um morto [g]', 'quem viu não esquece: a gente do seu lado perde 1 de fôlego', 'quem já não tem gente viva do seu lado')
_f('tempo', 'os estados que você lança (bênção, casca, prisão) duram uma rodada a mais', '`guardar FEITIÇO se me acertarem | se chegar NOME | se eu cair` (1 ação): paga a Mana agora, sai sozinho na hora. Um por vez [g]', '1/L `repetir` (sem ação): o próximo feitiço que você lançar na luta sai duas vezes, a segunda pela metade da Mana [g]', 'depois de repetir, a Mana que sobrar cai pela metade', 'guarda-costas que dorme')
_f('sorte', '`arriscar` antes de um feitiço (sem ação): metade das vezes ele sai duas vezes, metade falha e a Mana se vai', '1/L `roubar a sorte em NOME` (1 ação, Firmeza): até o fim da luta os críticos dele ferem metade [g]', 'uma vez por dia, `chamar dizer` (sem ação) antes de rolar: o primeiro dado do seu próximo golpe ou feitiço é um 18. No dia seguinte, o primeiro lance da luta rola duas vezes e fica o pior', 'sorte que se gasta: o seu primeiro feitiço da luta custa 1 de Mana a mais', 'apostador com padrinho')
_f('passagem', 'hora', 'o seu salto leva um companheiro colado', 'abre caminho entre dois lugares que você marcou: `vestes.py marca` em cada um (um bloco), e `vestes.py abre [com=ID,ID]`, uma vez a cada 30 dias: um bloco, até 6 pessoas, toda a Mana (com ao menos metade dela). Quem lhe quer mal e está no lugar também passa', 'sai uma casa errada quando você tem menos de 1/4 do PV', 'contrabandista; rei com medo')
_f('espinho', 'hora', 'com o foco na mão, inimigo a até 3 casas fica ancorado: não salta, não some', '1/L `cercar` (1 ação): um campo de 4 casas; quem sai dele perde a ação e leva 30% de um golpe seu; ninguém foge, nem você, até o foco quebrar ou você cair [g]', 'largar o foco custa caro: cada campo de espinho que você abre lhe custa 2% do PV', 'caçador de fugido')
_f('vazio', 'hora', None, '1/L `abrir o vazio` (1 ação): 3 casas, 3 rodadas: nada se lança ali, nem runa nem frasco de palavra [g]', 'não abençoa e não chama ninguém', 'exército sem mago')
_f('elo', 'hora', 'bênção, escudo e amparo seus alcançam também um vizinho do alvo, pelo 60% do prazo', '1/L `juntos em ALIADO e INIMIGO` (1 ação sua e 1 dele): saem num feitiço só, o de dano mais alto que um dos dois sabe, na hora, com 60% a mais no dano e no alcance; a Mana se reparte. A bênção continua alcançando o vizinho [g]', 'se cair o aliado que levava a sua bênção, você perde 10% do PV', 'irmãs de convento')
_f('veneno', 'hora', None, '1/L `temperar em NOME` (1 ação): o próximo feitiço que ele lançar o adoece: veneno por 3 turnos, e quem recebeu a cura ou a bênção dele também [g]', 'cura sua deixa enjoo: -1 de fôlego em quem a recebe', 'boticário que perdeu a paciência')
_f('sangue', 'faltou Mana, paga com PV: 3% do máximo por ponto (sem foco, 5%), e o lance NÃO é forçado', None, '1/L `atar em NOME e NOME` (1 ação, Firmeza de quem não é do seu lado): por 2 rodadas um sente metade do que o outro leva; você pode ser um dos dois [g]', 'PV pago assim não volta por magia na luta', 'quem não tem Mana e tem raiva')
_f('fome', 'hora; e o feitiço que fere tira 1 de fôlego dele e dá a você (uma vez por turno)', None, '1/L come metade de um feitiço lançado contra você, e o cospe de volta inteiro, de graça, no seu turno [g]', 'com ele na mão a fome não espera: cada feitiço da essência lhe tira 1 de fôlego', 'mago pobre')
_f('mente', 'hora', 'contra quem tem menos de 1/3 do PV e entende palavra, o seu feitiço de dano pede Firmeza no lugar do ferimento: falhou, rende-se; aguentou, o feitiço fere como sempre. Uma tentativa por pessoa', '`aprender` (sem ação): guarda o último feitiço que VIU outro lançar na luta, até grau 3; é seu enquanto o foco estiver na mão, com 1 de Mana a mais. Um por vez: aprender outro larga o de antes. A rendição continua valendo', 'sonha o que o outro sonhava: depois de fazer alguém se render, a sua Mana cai 2', 'quem quer ganhar sem viúva')

def dito(t):
    """os códigos curtos da tabela, por extenso, como o jogador lê"""
    t = _DITA.sub(r'`chamar \1', t)
    return t.replace('1/L ', 'uma vez por luta, ').replace('1/O ', 'uma vez por obra, ').replace('[g]', '(gasta a peça)').replace('1/L', 'uma vez por luta')


# a hora (3.2): ess: (boa, má), na boca do jogador. None: não é desconto (o nível 1 é outra coisa)
HORA = {      # as duas se leem depois de "quando": cada uma é uma oração inteira
 'fogo': ('há alguém ou algo queimando', 'chove, ou você está encharcado'), 'gelo': ('há alguém encharcado, ou neve', 'há alguém queimando a até 2 casas, ou faz calor'),
 'raio': ('chove, ou há alguém encharcado', 'a luta é debaixo da terra'), 'terra': ('você não saiu da casa desde o turno passado', 'você está na água'),
 'vento': ('há vento e céu aberto', 'o lugar é fechado'), 'peso': ('há quem voe, ou quem vista placa', 'você está com metade do fôlego ou menos'),
 'água': ('chove, ou há rio, lama ou quem queime', 'faz calor'), 'sal': ('há morto que anda, ou ferida aberta', 'você está encharcado'),
 'luz': ('está escuro', 'há névoa'), 'sombra': ('está escuro', 'há sol aberto'),
 'som': ('há três inimigos ou mais que ouvem', 'você está calado'), 'silêncio': None,
 'vida': ('há aliado com menos da metade do PV', 'há filete de fogo em você'), 'podridão': ('há um corpo no chão', 'o lugar é bento'),
 'tempo': None, 'sorte': None, 'sangue': None,
 'passagem': ('há dois inimigos ou mais colados em você', 'você está ancorado ou preso'), 'espinho': ('há inimigo no mato ou colado em outro dele', 'não há ninguém a até 2 casas'),
 'vazio': ('há feitiço em curso no campo, ou alguém canalizando', 'você está sob bênção'), 'elo': ('há dois aliados ou mais a até 3 casas', 'você está sozinho'),
 'veneno': ('há envenenado', 'só há quem não tem vida'), 'fome': ('há inimigo com bênção ou guarda', 'você está de barriga cheia (a mesa diz)'),
 'mente': ('há quem esteja com medo ou confuso', 'só há bicho e morto'),
}

SEM_PAO = ('sal',)                     # (medida: +7,0 em 600 duelos, teto 3) a hora boa do sal é a ferida aberta, que quase toda luta tem: nele a seta nunca desconta
HORA_CURTA = ('raio',)                 # (medida: +8,0 sob chuva em 500 duelos, teto 3) a hora do raio só desconta na hora boa, 1, e só no primeiro feitiço que o leva: é o feitiço mais lançado e o de Mana mais curta

def na_luta(t):
    """o texto ao lado da ordem pronta: sem o molde da ordem (NOME, ALIADO...), que ninguém digita assim"""
    t = re.sub(r' \(`chamar coro[^`]*`\)', '', t)
    t = re.sub(r'`chamar guardar [^`]*`', 'guardar um feitiço para quando o acertarem, quando alguém chegar ou quando você cair', t)
    t = re.sub(r' \(`vestes\.py coro [^`]*`\)', '', t)
    return re.sub(r'`(?:chamar )?([^`]*?) em (?:NOME|ALIADO)[^`]*`', r'\1', t)


# usos de 1/L e de mês no foco (o resto vale sempre)
VEZ_FOCO = {(e, n): 'L' for e, n in (('gelo', 3), ('peso', 3), ('água', 3), ('sal', 3), ('som', 3), ('silêncio', 3), ('vida', 3), ('podridão', 3), ('tempo', 3), ('sorte', 2), ('espinho', 3),
                                    ('vazio', 3), ('veneno', 3), ('sangue', 3), ('fome', 3), ('elo', 3))}
VEZ_FOCO[('sorte', 3)] = 1             # uma vez por dia
VEZ_CEU = 30                           # a tempestade guardada e o caminho aberto: uma vez a cada 30 dias por foco
# quem paga [g] (a voz 6% e a lei 12% da durabilidade: vestes.gasta)
GASTA_FOCO = {('fogo', 3), ('gelo', 2), ('gelo', 3), ('raio', 3), ('elo', 3), ('peso', 3), ('água', 3), ('sal', 3), ('sombra', 3), ('som', 3), ('silêncio', 3), ('vida', 3), ('podridão', 3), ('tempo', 2), ('tempo', 3),
              ('sorte', 2), ('espinho', 3), ('vazio', 3), ('veneno', 3), ('sangue', 3), ('fome', 3)}

# os verbos (a ordem é `chamar NOME [em ALVO]`; o alvo se junta com ' em ' e ' e ')
VERBOS = {
 'dobrar': dict(uso='foco', ess='peso', n=3, alvos=1, acao=1), 'apagar': dict(uso='foco', ess='água', n=3, alvos=0, acao=1),
 'fechar': dict(uso='foco', ess='sal', n=3, alvos=0, acao=1), 'marcar': dict(uso='foco', ess='sombra', n=3, alvos=0, acao=0),
 'trocar': dict(uso='foco', ess='sombra', n=3, alvos=0, acao=0), 'esperar': dict(uso='foco', ess='som', n=3, alvos=1, acao=1),
 'calar': dict(uso='foco', ess='silêncio', n=2, alvos=1, acao=1), 'calar o lugar': dict(uso='foco', ess='silêncio', n=3, alvos=0, acao=1),
 'devolver': dict(uso='foco', ess='vida', n=3, alvos=1, acao=1), 'erguer': dict(uso='foco', ess='podridão', n=3, alvos=1, acao=1),
 'guardar': dict(uso='foco', ess='tempo', n=2, alvos=0, acao=1), 'repetir': dict(uso='foco', ess='tempo', n=3, alvos=0, acao=0),
 'roubar a sorte': dict(uso='foco', ess='sorte', n=2, alvos=1, acao=1), 'cercar': dict(uso='foco', ess='espinho', n=3, alvos=0, acao=1),
 'abrir o vazio': dict(uso='foco', ess='vazio', n=3, alvos=0, acao=1), 'temperar': dict(uso='foco', ess='veneno', n=3, alvos=1, acao=1),
 'atar': dict(uso='foco', ess='sangue', n=3, alvos=2, acao=1), 'tempestade': dict(uso='foco', ess='raio', n=3, alvos=0, acao=1),
 'juntos': dict(uso='foco', ess='elo', n=3, alvos=2, acao=1), 'dizer': dict(uso='foco', ess='sorte', n=3, alvos=0, acao=0), 'aprender': dict(uso='foco', ess='mente', n=3, alvos=0, acao=0),
}
_DITA = re.compile('`(' + '|'.join(sorted(VERBOS, key=len, reverse=True)) + r')\b')      # no caderno, a ordem como se digita: `chamar VERBO`
# os três do lançar: dizem-se antes, sem ação, e valem para o próximo feitiço do mesmo turno
ANTES = {'poupar': ('fogo', 3), 'suspender': ('gelo', 2), 'arriscar': None}

# Que feitiço é de quem (3.3): a dona é a área 7 (tabelas_elementos.FEITICO_ESS); a cópia só serve enquanto ela não existe
FEITICO_ESS_LOCAL = {'fogo': 'lança-de-fogo bola-de-fogo faísca queda-de-estrela chuva-de-brasa acender fogo-manso fio-aceso', 'gelo': 'estilhaço granizo inverno conservar', 'raio': 'raio faísca',
 'terra': 'tremor casca escudo muralha-de-luz', 'vento': 'rajada', 'peso': 'tremor queda-de-estrela prender', 'água': 'aguaceiro névoa limpar cura cura-em-roda',
 'sal': 'benzedura esconjuro círculo-santo quebrar-maldição casa-benta', 'luz': 'luz clarão muralha-de-luz castigo achar ver-através', 'sombra': 'sombra breu unha-da-noite cão-de-sombra',
 'som': 'afugentar medo palavra-verdadeira bênção', 'silêncio': 'mordaça sono aquietar', 'vida': 'cura cura-em-roda seiva remendar chamado-de-volta velho-do-ermo ermo-em-armas',
 'podridão': 'praga enxame breu mau-olhado', 'tempo': 'hora-parada conservar vigiar', 'sorte': 'mau-olhado dívida-passada', 'passagem': 'passo-curto destrancar porta-da-torre',
 'espinho': 'raízes vinha prender', 'vazio': 'desfazer nó', 'elo': 'bênção amparo guarda chamar língua-de-bicho', 'veneno': 'enxame', 'sangue': 'sangria fio-de-cabelo sanguessuga dívida-passada',
 'fome': 'fome-da-cova sanguessuga', 'mente': 'ler medo sono sonho-emprestado olho-de-gavião palavra-verdadeira'}
PAO_LOCAL = ('seta', 'juízo', 'espinho', 'unha-da-noite')

# ================================================================ A FERRAMENTA (3.4): FERRAMENTA[e] = {1, 2, 3 (só os que o código faz), 'custa'}
FERRAMENTA = {}
def _t(e, um, dois, tres, custa): FERRAMENTA[e] = {n: t for n, t in ((1, um), (2, dois), (3, tres)) if t}; FERRAMENTA[e]['custa'] = custa

_t('fogo', None, 'um bloco de forja conta por dois, uma vez por obra (obra de 3 blocos ou mais)', None, 'couro e madeira chamuscam: -3 no Processo da obra deles')
_t('gelo', 'o 1 no dado da Matéria não conta entre os uns da obra', None, None, 'a forja custa a pegar: 1 bloco a mais em obra de 9 blocos ou mais')
_t('raio', None, 'o 1 no dado do Processo não conta entre os uns da obra', None, 'sob chuva ninguém forja com ela: o raio procura o martelo')
_t('terra', None, None, None, 'pesa: cada bloco de malho cansa 1 a mais')
_t('vento', 'bloco de oficina cansa 1 a menos', None, None, 'sopra demais: -2 no Processo')
_t('peso', 'obra de 9 blocos ou mais leva um a menos', None, None, 'dedo grosso: amuleto, gazua e adaga têm -3 na Técnica')
_t('água', None, None, None, 'sem chuva a água dela fica muda: a obra leva 1 bloco a mais')
_t('sal', None, None, None, 'resseca: peça de couro ou madeira nasce com 10% menos de durabilidade')
_t('luz', 'antes de abrir a obra, a tela diz o defeito da matéria de nome', None, 'lê a história inteira de uma peça (`vestes.py lavra luz IID`): quem fez, quem usou, uma vez a cada 28 dias', 'não esconde nada: -2 no Acaso')
_t('sombra', None, None, None, 'de sombra o martelo não se vê: -2 na Técnica')
_t('som', None, 'o preparo `ajudante` vale +2 a mais: trabalham no compasso', None, 'a rua inteira sabe quando você forja: -2 no Acaso')
_t('silêncio', None, None, None, 'ninguém se ouve: o preparo `ajudante` não soma')
_t('vida', None, 'conserta sem matéria uma peça por dia, até metade do que falta (`vestes.py lavra vida IID`)', None, 'cria raiz na bancada: -2 no Processo')
_t('podridão', None, None, None, 'cheira: -2 no Acaso')
_t('tempo', '1/O o primeiro bloco da obra não cansa', None, 'uma vez na VIDA da ferramenta: a obra se forja com a mão um grau acima (`vestes.py lavra tempo OBRA`)', 'cobra depois: no dia seguinte a uma obra fechada, um bloco a menos')
_t('sorte', None, None, None, 'não repete: a mesma peça duas vezes seguidas leva -3 no Acaso')
_t('passagem', None, None, None, '1 em 12 dias ela muda de lugar sozinha: a obra leva 1 bloco a mais')
_t('espinho', None, None, None, 'fere quem a usa: cada bloco cansa 1 a mais')
_t('vazio', None, None, None, 'obra com núcleo: -3 na Matéria')
_t('elo', 'com o preparo `ajudante`, o elo dá paciência aos dois: +2 na Paciência', None, None, 'sozinho na oficina, -3 na Técnica')
_t('veneno', None, None, None, 'na casa onde ela trabalha não se come: -2 no Processo')
_t('sangue', 'paga 1 bloco a mais com 10% do PV máximo, até 2 por dia (`vestes.py lavra sangue OBRA`)', None, None, 'o 1 na Técnica corta a mão: ferida leve no braço')
_t('fome', 'come uma peça velha sua e se conserta inteira (`vestes.py lavra fome IID`)', None, None, 'come 1 de metal a mais em toda obra')
_t('mente', 'obra igual à anterior tem +1 de prumo', None, None, 'dá palpite em cada obra: -2 na Paciência')

# o que as onze essências sem regra própria SOMAM na bancada (nível 1 em diante): ess: (parte, n, condição). Nunca passa de +3 no total (vestes_foco.soma)
BOM_CONTA = {'terra': ('materia', 2, 'metal'), 'água': ('processo', 2, 'metal'), 'silêncio': ('tecnica', 2, 'sozinho'), 'podridão': ('materia', 2, 'couro_madeira'), 'sorte': ('acaso', 2, 'outra'),
             'passagem': ('paciencia', 1, ''), 'espinho': ('tecnica', 2, 'arma'), 'vazio': ('materia', 2, 'sem_nucleo'), 'veneno': ('processo', 2, 'arma')}
_BOM = {'terra': 'a bigorna firme assenta o metal: +2 na Matéria em obra de metal', 'água': 'a têmpera pega na água dela: +2 no Processo em obra de metal',
        'silêncio': 'sozinho e calado a mão acerta: +2 na Técnica sem ajudante', 'podridão': 'o que já morreu se entrega: +2 na Matéria em obra de couro ou madeira',
        'sorte': 'peça diferente da última: +2 no Acaso', 'passagem': 'o que ficou em casa chega à mão: +1 na Paciência', 'espinho': 'a ponta nasce sabendo: +2 na Técnica em obra de arma',
        'vazio': 'sem nada preso dentro, o ferro se entrega: +2 na Matéria em obra sem núcleo', 'veneno': 'a lâmina bebe a têmpera: +2 no Processo em obra de arma'}
for _e, _x in _BOM.items(): FERRAMENTA[_e][1] = _x
FERRAMENTA['sal'][1] = 'a peça de metal não se come de ferrugem: nasce com 10% mais de durabilidade'
FERRAMENTA['sombra'][1] = 'a peça não conta quem a fez: sai sem sinal de mão, e ninguém a liga a você'

# o que se cobra do processo, parte por parte: ess: (parte, n, condição)
CUSTA_CONTA = {'fogo': ('processo', -3, 'couro_madeira'), 'vento': ('processo', -2, ''), 'peso': ('tecnica', -3, 'miuda'), 'luz': ('acaso', -2, ''), 'sombra': ('tecnica', -2, ''),
               'som': ('acaso', -2, ''), 'silêncio': ('tecnica', -2, 'ajudante'), 'vida': ('processo', -2, ''), 'podridão': ('acaso', -2, ''), 'sorte': ('acaso', -3, 'repete'),
               'vazio': ('materia', -3, 'nucleo'), 'elo': ('tecnica', -3, 'sozinho'), 'veneno': ('processo', -2, ''), 'mente': ('paciencia', -2, '')}
VEZ_TOOL = 28                          # a lei: uma vez a cada 28 dias por ferramenta (a do tempo: uma na vida)

# ================================================================ OS PASSOS RUINS (3.8)
# PASSOS[k] = nome, sinal, custa (o que a cara limpa paga, por bloco), ess (vestida que isenta), partes, cortes, materias, pobre ((bem, n, 'pessoa'|'grupo') ou None), solo (só de noite)
PASSOS = {}
def _p(k, nome, sinal, custa, ess, partes, cortes=(), materias=(), pobre=None, onde_diz=''): PASSOS[k] = dict(nome=nome, sinal=sinal, custa=custa, ess=ess, partes=partes, cortes=cortes, materias=materias, pobre=pobre, peca=onde_diz)

_p('frio', 'o frio que senta', 'o cuspe estala', dict(cansaco=2), ('fogo', 'vida'), ('tronco', 'cabeça', 'pernas'), ('legua',), ('couro-de-inverneira',), ('lenha', 1, 'pessoa'), 'fogo ou vida vestida, couro de inverneira, ou Capa de Légua')
_p('chuva', 'a chuva teimosa', 'é o terceiro dia seguido em que chove a esta hora', dict(cansaco=2), ('água',), ('tronco', 'cabeça'), ('legua',), (), ('pano', 1, 'pessoa'), 'Capa de Légua, ou água vestida')
_p('ar', 'o ar parado', 'a tocha baixa azul', dict(pv=.08), ('veneno', 'podridão', 'vida'), ('tronco', 'cabeça', 'pernas'), ('bico',), (), ('remédio', 1, 'pessoa'), 'Máscara de Bico, ou veneno, podridão ou vida vestida')
_p('branco', 'o branco', 'não há sombra em nada', dict(cansaco=2), ('luz', 'sombra'), ('tronco', 'cabeça', 'pernas'), ('fenda',), (), ('osso:1', 2, 'pessoa'), 'Máscara de Fenda, ou luz ou sombra vestida')
_p('penha', 'o caminho de cabra', 'o limo brilha na pedra', dict(pv=.20), ('terra', 'vento'), ('tronco', 'cabeça', 'pernas'), ('prego',), (), ('corda', 1, 'grupo'), 'Bota de Prego, ou terra ou vento vestido')
_p('fundo', 'a água sem pé', 'o fundo some a três passos', dict(cansaco=3), ('água',), ('tronco', 'cabeça', 'pernas'), (), (), ('lenha', 3, 'grupo'), 'água vestida')
_p('calor', 'o meio-dia', 'o ar treme sobre o chão', dict(cansaco=2), ('gelo', 'água', 'sombra'), ('tronco', 'cabeça', 'pernas'), ('avental',), (), ('água benta', 1, 'pessoa'), 'gelo, água ou sombra vestida, ou Avental de Brasa')
_p('mortos', 'o chão deles', 'o grilo calado', dict(cansaco=2), ('sal', 'podridão'), ('tronco', 'cabeça', 'pernas'), (), ('couro-de-defunto',), ('água benta', 1, 'grupo'), 'sal vestido, couro de defunto, ou podridão vestida')
_p('ouvido', 'a serra que escuta', 'até a bota pede licença', dict(pv=.15), ('silêncio',), ('tronco', 'cabeça', 'pernas'), ('feltro',), (), None, 'Bota de Feltro em todos, ou silêncio vestido em um')
# onde vale hoje, por nome e tipo do lugar (o que não existe se pula)
ONDE_HOJE = (('grutas do Vento', 'ouvido'), ('penhascos das Águas', 'penha'), ('brejo do Ferro', 'ar'), ('charneca dos Sinos', 'frio'), ('mina da Névoa', 'ar'),
             ('ruínas da Garça', 'mortos'), ('ruínas do Urso', 'mortos'), ('Coval do Vento', 'mortos'))
# no mundo em que o nome não existe, o passo vai a um lugar que se pareça (palavras no nome)
ONDE_PARECE = (('ouvido', ('gruta', 'caverna')), ('penha', ('penhasco', 'cordilheira', 'serra', 'monte')), ('ar', ('brejo', 'lameiro', 'mina', 'charco')), ('frio', ('charneca', 'cordilheira', 'ermos')),
               ('mortos', ('mortos', 'ruína', 'coval')), ('fundo', ('lago', 'rio', 'vau', 'lameiro')), ('branco', ('salina', 'baldios', 'campo')))
