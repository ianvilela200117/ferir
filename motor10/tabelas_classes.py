"""tabelas_classes.py — MOTOR 10, A PARTE 2, FASE 4: TODOS os números das CLASSES e da MISSÃO OCULTA (o contrato: projeto/etapa_efeitos/DESENHO.md, seção 8; o rascunho:
desenho/D5_classes.md; a missão: projeto/etapa_classes/MISSAO_OCULTA.md; o capítulo 33 das REGRAS).

A classe é uma IDENTIDADE que o mundo reconhece: um nome, uma raridade, assinaturas (habilidades do catálogo, H; próprias, P; passivas, ps), uma fraqueza e, da Rara para
cima, um voto ou um fardo. Não se escolhe num menu: o mundo reconhece e oferece (classe.reconhece) e nada entra sem o "aceito".
O NÚCLEO (46) mora aqui, escrito à mão. As GERADAS (o molde de Comum, as cruzadas de duas e de três mães, as Lendárias da crônica, as Únicas das medidas, as Secretas dos
feitos tortos) são FUNÇÃO PURA da semente: `gera(semente, chave)` (e, para as Lendárias, a crônica do mundo). Nada disso se grava inteiro: o mundo.json guarda só o que mudou.
A chave de uma gerada já diz a raridade (raridade(chave)): 'C:haste' (molde, Comum) · 'X:fio+forja' (cruzada, Rara) · 'X:fio+forja+encanto' (trio, Épica) ·
'L:nome' (Lendária da crônica) · 'U:medida' (Única) · 'S:torto:caminho' (Secreta).
Mudar as classes é mudar esta página e rodar `provas_classes.py` (o `provas_mundo.py` também o roda).
"""
import hashlib, random, re, unicodedata
import tabelas_talento as TT
import tabelas_unicas as U                 # (a etapa 310, a parte 10) o catálogo das habilidades únicas

# ---------- os caminhos (17: quatro mãos de arma, nove ofícios, quatro tradições) ----------
MAOS = list(TT.MAOS)                        # fio, haste, peso, tiro
OFICIOS = list(TT.OFICIOS)
TRADICOES = list(TT.TRADICOES)
CAMINHOS = MAOS + OFICIOS + TRADICOES       # a ordem que monta as chaves das cruzadas
def tipo_caminho(c): return 'mao' if c in MAOS else 'tradicao' if c in TRADICOES else 'oficio'
MAO_DIZ = {0: 'Leigo', 2: 'Iniciante', 4: 'Treinado', 6: 'Mestre', 8: 'Lendário'}

# ---------- A ESCADA (8.1) ----------
RARIDADES = ('Comum', 'Incomum', 'Rara', 'Épica', 'Única', 'Lendária', 'Mítica', 'Primordial')
NIVEL = {r: i for i, r in enumerate(RARIDADES)}
# entra: o grau em que a assinatura nova nasce · teto: o grau mais alto (Comum Perito, Incomum Mestre, Rara para cima Grão-Mestre) · fam: as famílias de estado mínimas ·
# dano: o teto do dano fixo (TÉCNICA) · valor: (a faixa de entrada, o topo) em pontos de vitória no campo da classe · feitio: o teto de entrada na régua de feitio
ESCADA = {
    'Comum':      dict(entra=0, teto=3, fam=1, dano=0.00, valor=((1, 5), 10), feitio=0.15, assin=3, campos=1),
    'Incomum':    dict(entra=1, teto=4, fam=2, dano=0.00, valor=((3, 7), 12), feitio=0.30, assin=3, campos=1),
    'Rara':       dict(entra=1, teto=5, fam=3, dano=0.03, valor=((5, 10), 20), feitio=0.30, assin=3, campos=2),
    'Épica':      dict(entra=2, teto=5, fam=4, dano=0.05, valor=((10, 20), 26), feitio=0.60, assin=4, campos=2),
    'Única':      dict(entra=2, teto=5, fam=4, dano=0.05, valor=((10, 20), 30), feitio=0.60, assin=4, campos=2),
    'Lendária':   dict(entra=0, teto=5, fam=5, dano=0.10, valor=((15, 25), 40), feitio=1.20, assin=5, campos=2),
    'Mítica':     dict(entra=2, teto=5, fam=5, dano=0.10, valor=((15, 40), 40), feitio=1.20, assin=5, campos=2),
    'Primordial': dict(entra=2, teto=5, fam=5, dano=0.10, valor=((15, 40), 40), feitio=1.20, assin=0, campos=1),
}
VALOR_MAX = 40              # nenhuma classe acima de 40 pontos (a CL1)
FOLGA = 1.5                 # a folga das classes nas bordas da faixa (seção 10)
SEGUNDA_TETO = 4            # o TRIBUTO: as assinaturas da segunda classe param no Mestre
SEGUNDA_DESDE = 2           # a segunda classe: as duas Rara ou maior (o nível na escada)
DEGRAUS = ('Recebida', 'Firmada', 'Plena')
FIRMADA = dict(grau=2, dureza=3)            # todas as assinaturas do catálogo no Adepto e um feito de dureza 3 com a classe
PLENA = dict(grau=4, dureza=5)              # todas no Mestre (ou no teto) e um feito de dureza 5 que vira notícia
# (a etapa 310, a parte 10) a passiva tem o número de cada degrau no catálogo das únicas (dados/unicas): a metade da Recebida, que zerava a de número 1, saiu
VOLTA = dict(Comum=28, Incomum=28, Rara=28, Épica=91)      # a oferta recusada volta em tantos dias (a Épica, uma vez por estação); a Secreta não volta
FAMA = dict(Rara=5, Épica=10, Única=20, Lendária=30)       # a fama de ganhar a classe (e de novo ao ficar Plena)
NOTICIA = ('Rara', 'Épica')                                # viram notícia no lugar; a Única e a Lendária vão à janela do mundo
PENITENCIA = dict(dias=28, dureza=4)        # o voto quebrado: a classe apaga; 28 dias para um feito de dureza 4 a serviço do voto
EXAME_SALARIO = 1           # o exame cobra o salário de tantos blocos da mão de quem examina (14.7)
EXAME_OPINIAO = 0           # quem examina não o odeia: opinião 0 ou mais
SEGREDO = dict(ensina_blocos=10, escrito_blocos=30, opiniao=3)      # quem ensina (10 blocos de lição juntos, opinião 3 ou mais) ou o escrito (30 de estudo)
LENDARIA_PRECO = 2          # o preço de entrada da Lendária: a melhor mão de arma volta um grau (2 na escala da maestria)
CADEIA = dict(obras=4, prazo=(2, 20), dureza_vencida=4, cat_minima=2)      # as quatro obras do mestre; o prazo 2d20 dias (oculto); vencido, +4 na dureza das que faltam

# ---------- AS FAMÍLIAS DE ESTADO e os CAMPOS (8.4: a variedade) ----------
FAMILIAS = ('cabeça', 'pernas', 'sangue', 'ânimo', 'exposto', 'mana', 'veneno', 'fogo')
CAMPOS = ('batalhar', 'curar', 'convencer', 'trabalhar', 'copiar', 'mover', 'lançar')
HAB_FAMILIAS = dict(roda=('cabeça',), sanha=('ânimo',), trunfos=('pernas', 'cabeça', 'sangue', 'ânimo'), tranco=('cabeça',), corte_fundo=('sangue',), rasteira=('pernas',),
                    bigorna=('cabeça',), brado=('ânimo',), teima=('ânimo',), varrida=('pernas',), manter=('pernas',), golpe_voto=('exposto',), rito_veia=('sangue',),
                    estanca=('sangue',), ferro_brasa=('fogo', 'sangue'), benzimento=('ânimo', 'mana'), ameaca_surda=('ânimo',), picada=('veneno',), pe_lebre=('pernas',),
                    romper_linha=('pernas',), corrente=('mana',), mana_curta=('mana',), vigilia=('sangue',), sopro_volta=('sangue',), mira_firme=('exposto',))

# ---------- AS PRÓPRIAS (P: habilidades só daquela classe, com grau) e AS PASSIVAS (ps: sem grau) ----------
# `luta`: o que a luta lê (classe.ficha monta F['classe']): dano (TÉCNICA, por grau), dano_propria (com a arma da própria mão), dano_contra ('presa', por grau), acerto,
# acerto1 (o primeiro golpe da luta), defesa, coragem, resist (à carga), temivel, grave_leve ((por grau), condição), expoe (o golpe que fere expõe). Tudo pelos tetos do D1 (P3).
def _g(*v): return tuple(v)
PROPRIAS = {
    # Raras
    'fio_assentado': dict(nome='o Fio Assentado', campo='trabalhar', fam=('exposto',), faz='1 bloco de bancada: a arma de um aliado (não a sua) ganha +5% a +10% de dano, grupo PEÇAS, até a próxima luta'),
    'runa_brasa':    dict(nome='a Runa na Brasa', campo='trabalhar', fam=('mana',), faz='diz o feitiço ao abrir a obra; no remate, o encanto rola à parte, sem os blocos do encanto e, até o Raro, sem a essência'),
    'chama_voto':    dict(nome='a Chama de Voto', campo='batalhar', fam=('ânimo', 'exposto'), faz='uma aura por vez, a 3 casas: do escudo +1 a +3 na Defesa; da lâmina +5% a +10% de dano (TÉCNICA); do firme +2 a +4 na coragem',
                          luta=dict(defesa=_g(1, 2, 2, 2, 2, 3))),
    'pele_brasa':    dict(nome='a Pele de Brasa', campo='batalhar', fam=('cabeça', 'sangue'), faz='na Sanha com 3 pontos ou mais: firme; do Adepto, a primeira ferida grave da luta vira leve; do Perito, também a segunda',
                          luta=dict(grave_leve=(_g(0, 0, 1, 2, 2, 2), 'sanha3'))),
    'sono_pedra':    dict(nome='o Sono de Pedra', campo='curar', faz='depois de uma luta com a Sanha, a noite tira o cansaço dela e soma um dia de repouso'),
    'presa_jurada':  dict(nome='a Presa Jurada', campo='batalhar', fam=('sangue',), faz='jura uma presa: +5% a +6% de dano contra ela (TÉCNICA; contra um só, o dobro do teto da Rara) e +2 para segui-la',
                          luta=dict(dano_contra=('presa', _g(0.05, 0.06, 0.06, 0.06, 0.06, 0.06)))),
    'brecha':        dict(nome='a Brecha', campo='convencer', faz='uma vez por pedido da caixa, troca o padrão por outra opção sem o custo; do Perito, também na missão'),
    'golpe_rito':    dict(nome='o Golpe de Rito', campo='batalhar', fam=('exposto', 'mana'), faz='depois de ver o acerto, 2 de Mana: o alvo fica exposto até o fim da rodada', luta=dict(expoe=2)),
    'passo_raio':    dict(nome='o Passo do Raio', campo='mover', fam=('pernas',), faz='1 de Mana: anda 4 casas sem golpe livre, uma vez por rodada'),
    'troco':         dict(nome='o Troco', campo='batalhar', fam=('ânimo',), faz='cada golpe recebido sem revidar soma 1 (até 3 a 5); o golpe seguinte solta todos, +10% de dano cada (TÉCNICA)',
                          luta=dict(dano=_g(0.03, 0.03, 0.03, 0.03, 0.03, 0.03))),
    'parentela':     dict(nome='a Parentela', campo='batalhar', fam=('ânimo',), faz='2 peças da mesma fera: +2 na resistência a uma carga e na coragem; 4 peças: o pavor daquela espécie não pega'),
    'vigilia_brasa': dict(nome='a Vigília da Brasa', campo='trabalhar', faz='trabalha de noite sem a pena do sono na bancada'),
    # Épicas
    'modo_rubro':    dict(nome='o Modo Rubro', campo='lançar', fam=('sangue', 'mana'), faz='o feitiço custa vida a 80% e sobe um grau de efeito (nunca acima do 4; no grau 5 paga só os 10 de Mana, nunca o preço, e o efeito não sobe); aceso, a cura recebida vale um décimo',
                          luta=dict(dano=_g(0.05, 0.05, 0.05, 0.05, 0.05, 0.05))),
    'gotas':         dict(nome='as Gotas', campo='lançar', fam=('sangue',), faz='guarda até 5, do sangue de quem caiu sangrando perto; cada uma paga um rito sem PV'),
    'molde':         dict(nome='o Molde', campo='trabalhar', faz='ao abrir a obra, diz um efeito; a peça que sai na categoria da obra ou acima, com efeito da faixa, ganha o dito, dentro do teto (um molde por obra)'),
    'sinete':        dict(nome='o Sinete de Mestre', campo='convencer', faz='a peça com o sinete vale 25% a mais na loja, dentro do teto; a encomenda de fora vem a ele'),
    'pendao':        dict(nome='o Pendão', campo='batalhar', fam=('ânimo',), faz='aliados a 3 casas: +2 na coragem (+4 do Mestre)', luta=dict(coragem=_g(2, 2, 2, 2, 4, 4))),
    'formar':        dict(nome='o Formar', campo='batalhar', fam=('pernas',), faz='ordem nova: o flanco não tira Defesa dos seus', luta=dict(defesa=_g(1, 1, 1, 1, 2, 2))),
    'chamar_fera':   dict(nome='o Chamar a Fera', campo='batalhar', fam=('pernas', 'sangue'), faz='até 2 bichos do ermo do laço, de categoria até a do foco'),
    'laco_firme':    dict(nome='o Laço Firme', campo='mover', fam=('ânimo',), faz='a fera do laço não o ataca'),
    'oficina_tres':  dict(nome='a Oficina de Três Mãos', campo='trabalhar', faz='com carpinteiro e rebitador, a tropa começa cada dia de batalha com as armas inteiras; por noite, uma peça Comum por grau'),
    'golpe_cinza':   dict(nome='o Golpe de Cinza', campo='batalhar', fam=('ânimo',), faz='o Golpe de Voto vira susto: o alvo testa a coragem contra 18 + o grau'),
    'chama_morta':   dict(nome='a Chama Morta', campo='batalhar', fam=('ânimo',), faz='assusta todos a 3 casas, os seus também'),
    'eco':           dict(nome='o Eco', campo='copiar', fam=('exposto',), faz='copia a técnica que o feriu com 20% a 50%; guarda 3, um degrau abaixo'),
    'solda_pacto':   dict(nome='a Solda de Pacto', campo='trabalhar', fam=('mana',), faz='junta matérias que não se juntam: +1 efeito fora do teto de efeitos (nunca do total nem da categoria), uma vez por obra, no lugar do molde'),
    'grilhao':       dict(nome='o Grilhão Soldado', campo='batalhar', fam=('pernas',), faz='prende a um objeto até vencer Força contra 28'),
    # Únicas
    'encomenda_rei': dict(nome='a Encomenda do Rei', campo='convencer', faz='o rei e as guildas mandam a obra grande a ele (a caixa)'),
    'bigorna_real':  dict(nome='a Bigorna Real', campo='trabalhar', faz='na obra de núcleo, +1 de prumo e o quase da ferramenta Única, sem ela (só a faixa: o total não muda)'),
    'marca_ser':     dict(nome='a Marca', campo='mover', faz='naquela parte do corpo não se veste armadura; +2 para seguir e entender o ser e a cria'),
    'carcaca_unica': dict(nome='a Carcaça Única', campo='trabalhar', faz='a matéria do ser vira peça Única por definição'),
    'marca_mae':     dict(nome='a Marca-Mãe', campo='trabalhar', fam=('mana',), faz='o único vivo que a grava (o gancho do D2, para depois)'),
    'nome_fica':     dict(nome='o Nome que Fica', campo='trabalhar', faz='a peça marcada não se apaga por magia abaixo do grau 4'),
    'nome_temido':   dict(nome='o Nome Temido', campo='batalhar', fam=('ânimo',), faz='quem começa a luta contra ele testa a coragem contra 22', luta=dict(temivel=22)),
    'desafio':       dict(nome='o Desafio', campo='convencer', faz='chama a duelo diante de testemunhas: recusar custa 5 de fama a quem foi chamado'),
    # Lendárias
    'golpe_mestre':  dict(nome='o Golpe do Mestre', campo='batalhar', fam=('cabeça', 'sangue', 'exposto', 'fogo'), faz='o fecho próprio da Roda, pelo tema da peça do mestre ("do Silêncio" ata, "do Lobo" sangra, "da Serra" expõe, "das Cinzas" queima)'),
    'firmeza_mestre': dict(nome='a Firmeza do Mestre', campo='batalhar', fam=('ânimo', 'pernas'), faz='+4 na resistência a toda carga e na coragem (nunca imune)', luta=dict(resist=_g(4, 4, 4, 4, 4, 4), coragem=_g(4, 4, 4, 4, 4, 4))),
    'chama_reino':   dict(nome='a Chama do Reino', campo='batalhar', fam=('ânimo', 'exposto'), faz='a Chama de Voto pega o grupo todo, a 5 casas', luta=dict(defesa=_g(1, 2, 2, 3, 3, 3))),
    'jura_prende':   dict(nome='a Jura que Prende', campo='convencer', faz='quem jura diante dele não mente naquele dia'),
    'morte_solta':   dict(nome='a Morte Solta', campo='curar', fam=('sangue',), faz='uma vez por luta, ao cair, rola a morte com +4; estável, levanta no fim da rodada com um quarto do PV'),
    'medo_para':     dict(nome='o Medo Para', campo='batalhar', fam=('ânimo',), faz='o medo nele para no abalado', luta=dict(coragem=_g(2, 2, 2, 2, 2, 2))),
    'mortos_falam':  dict(nome='os Mortos Falam', campo='convencer', faz='os mortos de Belogar o reconhecem e vêm falar'),
    'peca_mao':      dict(nome='a Peça e a Mão', campo='batalhar', faz='com a peça da lenda na mão, o poder de lenda dela não dobra o lugar na sintonia e vale sempre; sem ela, o dito vale uma vez por dia'),
    # Mítica e Primordial
    'forja_fria':    dict(nome='a Forja Fria', campo='trabalhar', fam=('fogo',), faz='a peça fria fere espírito e fada como prata e recusa encanto inimigo'),
    'uma_vez':       dict(nome='Uma Vez na Vida', campo='trabalhar', faz='uma vez, a obra nasce com o teto de efeitos da categoria que saiu, todos cheios, e o núcleo não se perde (a categoria sai pela Lei do Valor, como sempre)'),
    'primeiro_fole': dict(nome='o Primeiro Fole', campo='trabalhar', fam=('fogo',), faz='onde acende o fogo, a obra tem o quase e o lastro sem ferramenta e +3 de prumo (soma até 5: o total não muda); uma vez por estação, uma Marca-Mãe sem gravador'),
}
# OS GOLPES PERDIDOS das Lendárias da crônica (o molde pelo feito da lenda; teto apelão; a família que resiste +4)
MOLDES_LENDA = {
    'fera':    dict(re=r'matou o', golpe='o Golpe no Coração', faz='contra bicho ou criatura grande, a proteção conta pela metade e o crítico abre no 18', resiste='ânimo', h='faro_trilha', sufixo='o da Fera', campo='batalhar'),
    'ponte':   dict(re=r'segurou sozinh', golpe='Ninguém Passa', faz='na ordem segurar, quem passa leva golpe livre, e a Defesa sobe +2 por inimigo colado (até +6)', resiste='pernas', h='vigilia', sufixo='o da Ponte', campo='batalhar'),
    'ruina':   dict(re=r'desceu à', golpe='o Fio da Volta', faz='na masmorra, a saída se abre no mapa, e o primeiro golpe de cada luta lá dentro é de surpresa', resiste='ânimo', h='passo_manso', sufixo='o da Ruína', campo='mover'),
    'fenda':   dict(re=r'fechou a fenda', golpe='o Selo da Fenda', faz='contra morto e espírito, carga de cabeça 6 por golpe, e o golpe conta inteiro', resiste='mana', h='benzimento', sufixo='o da Fenda', campo='batalhar'),
    'serra':   dict(re=r'pela serra', golpe='a Marcha do Inverno', faz='a comitiva anda 3 dias sem cansaço nem fome; na luta, os seus não fraquejam no primeiro susto', resiste='ânimo', h='marcha_longa', sufixo='o da Serra', campo='mover'),
    'torneio': dict(re=r'torneio', golpe='a Terceira Vez', faz='no um contra um, cada rodada soma +1 no acerto (até +4), e a Riposta não gasta reação', resiste='cabeça', h='riposta', sufixo='o do Torneio', campo='batalhar'),
    'cerco':   dict(re=r'cerco', golpe='Romper o Cerco', faz='atravessa a linha inimiga (o Romper a Linha no topo), e os seus que o seguem também', resiste='pernas', h='romper_linha', sufixo='o do Cerco', campo='mover'),
    'orcs':    dict(re=r'orcs', golpe='a Caça ao Último', faz='quem foge dele leva o golpe livre com +4 e o dano inteiro; o povo que ele venceu testa a coragem contra 26 ao vê-lo', resiste='ânimo', h='brado', sufixo='o dos Orcs', campo='batalhar'),
    'veio':    dict(re=r'veio de ferro', golpe='o Olho do Veio', faz='a matéria que ele colhe dá +2 de prumo na obra (só a faixa: o total não muda)', resiste='cabeça', h='ler_peca', sufixo='o do Veio', campo='trabalhar'),
    'peste':   dict(re=r'peste', golpe='a Mão da Peste', faz='trata 5 por dia e a doença não o pega; na luta, a atadura fecha todos os filetes dos seus colados', resiste='veneno', h='esquenta', sufixo='o da Peste', campo='curar'),
}
LENDA_LUTA = dict(dano=0.10)                # o ps "+10% de dano" de toda Lendária (a Peça e a Mão, a resistência +4 e a H do feito vêm junto)
for _k, _m in MOLDES_LENDA.items():
    PROPRIAS['golpe_' + _k] = dict(nome=_m['golpe'], campo=_m['campo'], fam=(_m['resiste'],), faz=_m['faz'], apelao=True, luta={})      # (regra apelão: o dano fixo da Lendária é o +10% dela)
# AS LIGAS das cruzadas (a variante A · a B; pelo tipo do par: 8.7)
LIGAS = {
    ('mao', 'mao'):         (('mao_dupla', 'a Mão Dupla', 'a mão mais baixa das duas luta como a mais alta (acerto e Defesa), com a arma dela', dict(acerto=_g(1, 1, 1, 2, 2, 2))),
                             ('troca_ligeira', 'a Troca Ligeira', 'trocar entre as duas armas não gasta ação, e o primeiro golpe depois da troca tem +2', dict(acerto1=_g(2, 2, 2, 2, 2, 2)))),
    ('mao', 'oficio'):      (('oficio_luta', 'o Ofício na Luta', 'pelo ofício: forja +5% de dano com arma da própria mão · couro +1 na Defesa · caça +5% contra bicho · coleta uma ação a mais na 1ª rodada no ermo · comércio o rendido paga resgate · cura a atadura sem ação · alquimia o óleo dura a luta · encanto o encanto solta duas vezes · manha um dado a mais pelas costas', dict(dano_propria=0.05)),
                             ('luta_oficio', 'a Luta no Ofício', 'no dia de uma luta vencida, o ofício rende um passo a mais (bancada +1 de prumo; coleta 1 a mais; loja +5 pontos; tratamento +½ dia)', {})),
    ('mao', 'tradicao'):    (('golpe_rito_liga', 'o Golpe de Rito', 'depois de ver o acerto, 2 de Mana: fé +20% de dano (o dobro contra maldito) · arcano exposto até o fim da rodada · verde preso por 1 turno · pacto um filete de 1/4 por 3 rodadas, pago com 2% do PV', dict(expoe=2)),
                             ('arma_foco', 'a Arma de Foco', 'a arma vale foco um degrau abaixo, e lançar com ela na mão não pede a mão livre', {})),
    ('oficio', 'oficio'):   (('obra_cruzada', 'a Obra Cruzada', 'o que um ofício produz, usado no outro, rende um passo a mais (bancada +1 de prumo; botica +1 poção; loja +5 pontos; tratamento +½ dia)', {}),
                             ('atalho', 'o Atalho', 'a obra de um dos dois leva um bloco a menos (mínimo 1) com a mão de Treinado no outro', {})),
    ('oficio', 'tradicao'): (('rito_oficio', 'o Rito do Ofício', 'fé a obra nasce benta · arcano a obra guarda um truque · verde a matéria do ermo do laço dá +1 de prumo · pacto o sangue na têmpera (5% do PV por +1 de prumo, até 2)', {}),
                             ('mana_mao', 'a Mana na Mão', '1 de Mana por bloco tira 1 de cansaço do bloco pesado', {})),
}
for _par, _vs in LIGAS.items():
    for _k, _n, _f, _l in _vs:
        PROPRIAS[_k] = dict(nome=_n, campo='batalhar' if _par[0] == 'mao' and _l else 'trabalhar' if 'oficio' in _par else 'lançar', fam=('exposto',) if 'expoe' in _l else (), faz=_f, luta=_l, liga=True)

PASSIVAS = {
    'olho_oficina':  dict(nome='o Olho de Oficina', campo='trabalhar', faz='lê à vista a categoria e a durabilidade de uma peça'),
    'mao_vila':      dict(nome='a Mão de Vila', campo='trabalhar', faz='o conserto devolve 7 por bloco, não 5 (com a ferramenta de mão de reparo, vale o maior)'),
    'pedra_lembra':  dict(nome='a Pedra que Lembra', campo='trabalhar', faz='o grau 1 grava com um bloco a menos'),
    'olho_runa':     dict(nome='o Olho de Runa', campo='trabalhar', faz='sabe à vista se a peça tem encanto, e de que grau'),
    'o_posto':       dict(nome='o Posto', campo='batalhar', fam=('ânimo',), faz='no lugar onde serve, +2 na coragem', luta=dict(coragem_posto=2)),
    'olho_sentinela': dict(nome='o Olho de Sentinela', campo='mover', faz='+2 em notar a emboscada no lugar onde serve'),
    'primeiro_talho': dict(nome='o Primeiro Talho', campo='batalhar', faz='+1 no acerto no primeiro golpe da luta (metade na Recebida: nada)', luta=dict(acerto1=1)),
    'cara_briga':    dict(nome='a Cara de Briga', campo='convencer', faz='+2 no jeito duro da fala'),
    'ermo_conhecido': dict(nome='o Ermo Conhecido', campo='mover', faz='no ermo de 10 saídas, nunca é surpreendido'),
    'pe_mato':       dict(nome='o Pé no Mato', campo='mover', fam=('pernas',), faz='no ermo, o primeiro recuo da luta anda 3 casas'),
    'olho_erva':     dict(nome='o Olho da Erva', campo='trabalhar', faz='a coleta de erva rende 1 a mais por saída'),
    'cha_cama':      dict(nome='o Chá de Cama', campo='curar', faz='o remédio dele soma meio dia de repouso'),
    'preco_outro':   dict(nome='o Preço do Outro Lado', campo='convencer', faz='sabe o preço de um bem no lugar vizinho'),
    'meio_pedagio':  dict(nome='o Meio Pedágio', campo='mover', faz='o pedágio pela metade'),
    'mau_olhado':    dict(nome='o Sente o Mau-Olhado', campo='curar', fam=('mana',), faz='sabe, sem rito, se alguém perto tem maldição andando'),
    'mao_casa':      dict(nome='a Mão de Casa', campo='curar', faz='a bênção custa 1 de Mana a menos'),
    'mao_bolso':     dict(nome='a Mão no Bolso', campo='mover', faz='+2 em achar'),
    'cara_ninguem':  dict(nome='a Cara de Ninguém', campo='convencer', faz='a notícia do furto dele anda uma estrada a menos'),
    'olho_pele':     dict(nome='o Olho de Pele', campo='trabalhar', faz='sabe à vista a categoria do couro de um bicho morto'),
    'mao_correia':   dict(nome='a Mão de Correia', campo='trabalhar', faz='o conserto de couro devolve 7 por bloco'),
    'fogo_certo':    dict(nome='o Fogo Certo', campo='trabalhar', fam=('fogo',), faz='+1 de prumo na obra de matéria Incomum ou melhor (só a faixa: o total nunca muda)'),
    'runa_volta':    dict(nome='a Runa que Volta', campo='trabalhar', fam=('mana',), faz='a peça que ele grava solta o feitiço duas vezes por luta'),
    'recarga_muralha': dict(nome='a Recarga de Muralha', campo='batalhar', faz='a besta recarrega de graça uma vez por luta; a fresta pede −6, não −8'),
    'mao_firme':     dict(nome='a Mão Firme', campo='curar', fam=('sangue',), faz='o tratamento dele soma 2 dias de repouso, não 1'),
    'lance_alto':    dict(nome='o Lance Alto', campo='convencer', faz='quem dá lance contra ele paga 5% a mais'),
    'corpo_frente':  dict(nome='o Corpo na Frente', campo='batalhar', faz='guardar não gasta a reação, uma vez por rodada', luta=dict(defesa=1)),
    'bicho_lido':    dict(nome='o Bicho Lido', campo='trabalhar', faz='lê o grau e os traços de um bicho à vista; +1 no acerto contra o bicho que rastreou'),
    'nariz_botica':  dict(nome='o Nariz da Botica', campo='trabalhar', fam=('veneno',), faz='sabe à vista se a poção ou o veneno é o que diz'),
    'peca_canta':    dict(nome='a Peça que Canta', campo='trabalhar', faz='a peça que nasce encantada ganha +1 de prumo (só a faixa)'),
    'dano_propria':  dict(nome='a Mão do Mestre', campo='batalhar', faz='+10% de dano com arma da própria mão', luta=dict(dano_propria=0.10)),
    'dano_lenda':    dict(nome='a Força da Lenda', campo='batalhar', faz='+10% de dano (TÉCNICA)', luta=dict(dano=0.10)),
}
for _f in FAMILIAS:                         # a resistência +4 das Lendárias da crônica (uma por família)
    PASSIVAS['resiste_' + _f] = dict(nome=f'a Resistência ({_f})', campo='batalhar', fam=(_f,), faz=f'+4 contra a carga e o estado de {_f} (nunca imune)', luta=dict(resist=4) if _f in ('cabeça', 'pernas') else dict(coragem=4) if _f == 'ânimo' else {})

# as duas passivas de cada caminho (o molde de Comum e as Secretas geradas)
PASSIVAS_CAMINHO = {
    'fio': ('primeiro_talho', 'cara_briga'), 'haste': ('ps_haste_distancia', 'olho_sentinela'), 'peso': ('ps_peso_ombro', 'cara_briga'), 'tiro': ('ps_tiro_olho', 'recarga_muralha'),
    'forja': ('olho_oficina', 'mao_vila'), 'couro': ('olho_pele', 'mao_correia'), 'caça': ('ermo_conhecido', 'pe_mato'), 'coleta': ('olho_erva', 'cha_cama'),
    'comércio': ('preco_outro', 'meio_pedagio'), 'cura': ('cha_cama', 'mao_firme'), 'alquimia': ('nariz_botica', 'ps_alq_leva'), 'encanto': ('pedra_lembra', 'olho_runa'),
    'manha': ('mao_bolso', 'cara_ninguem'), 'arcano': ('ps_arc_truque', 'ps_trad_mana'), 'fé': ('mau_olhado', 'mao_casa'), 'verde': ('ps_verde_bicho', 'ps_trad_mana'),
    'pacto': ('ps_pacto_selo', 'ps_trad_mana'),
}
PASSIVAS.update({
    'ps_marca_vista': dict(nome='a Marca que se Vê', campo='convencer', faz='a peça que ele gravou vale 10% a mais na loja, dentro do teto (o total não muda)'),
    'ps_couro_grosso': dict(nome='o Couro Grosso', campo='curar', fam=('sangue',), faz='a ferida leve dele fecha na metade do tempo'),
    'ps_noite_longa': dict(nome='a Noite Longa', campo='mover', faz='anda de noite sem a pena do escuro na estrada'),
    'ps_voz_tropa':   dict(nome='a Voz da Tropa', campo='convencer', fam=('ânimo',), faz='+2 na fala com soldado e guarda'),
    'ps_nome_abre':   dict(nome='o Nome que Abre', campo='convencer', faz='+2 na fala com nobre e guilda que conhecem a marca dele'),
    'ps_frio_estanca': dict(nome='o Frio que Estanca', campo='curar', fam=('sangue',), faz='a atadura dele fecha um filete a mais'),
    'ps_haste_distancia': dict(nome='o Passo Medido', campo='batalhar', fam=('pernas',), faz='+1 na Defesa contra quem vem colar, de longe', luta=dict(defesa=1)),
    'ps_peso_ombro':  dict(nome='o Ombro de Malho', campo='batalhar', fam=('cabeça',), faz='+1 de resistência à carga de cabeça', luta=dict(resist=1)),
    'ps_tiro_olho':   dict(nome='o Olho de Seteiro', campo='batalhar', fam=('exposto',), faz='+1 no acerto de longe', luta=dict(acerto=1)),
    'ps_alq_leva':    dict(nome='a Leva Limpa', campo='trabalhar', faz='a leva que falha devolve metade da essência'),
    'ps_arc_truque':  dict(nome='o Truque Guardado', campo='lançar', fam=('mana',), faz='um feitiço de grau 1 da tradição, sabido sem estudo'),
    'ps_trad_mana':   dict(nome='a Mana Mansa', campo='lançar', fam=('mana',), faz='o feitiço de grau 1 da tradição custa 1 de Mana a menos'),
    'ps_verde_bicho': dict(nome='o Faro do Bosque', campo='mover', faz='o bicho do ermo do laço não o ataca primeiro'),
    'ps_pacto_selo':  dict(nome='o Selo de Sangue', campo='lançar', fam=('sangue',), faz='a dívida do pacto cobra um dia mais tarde'),
})

# as listas das mães (8.7): a semente escolhe uma assinatura do catálogo na lista da mãe (as tradições: as três de lançar)
LISTAS = {'fio': ('riposta', 'corte_fundo', 'varrida'), 'haste': ('rasteira', 'manter'), 'peso': ('tranco', 'golpe_quebra', 'varrida'), 'tiro': ('mira_firme', 'pe_lebre'),
          'forja': ('malho_quente', 'paciencia', 'ler_peca', 'reparo', 'brio'), 'couro': ('ajuste_fino', 'reparo'), 'caça': ('faro_trilha', 'pe_lebre', 'picada'),
          'coleta': ('picada', 'marcha_longa'), 'comércio': ('lingua', 'avaliador', 'fio_conversa'), 'cura': ('estanca', 'esquenta', 'trato', 'ferro_brasa'),
          'alquimia': ('medida_certa', 'avaliador'), 'encanto': ('traco_fiel', 'ler_peca'), 'manha': ('passo_manso', 'romper_linha'),
          'arcano': ('corrente', 'mao_rito', 'mana_curta'), 'fé': ('corrente', 'mao_rito', 'mana_curta'), 'verde': ('corrente', 'mao_rito', 'mana_curta'), 'pacto': ('corrente', 'mao_rito', 'mana_curta')}
# a fraqueza de cada caminho (a cruzada leva a da mãe mais forte) e os fardos (8.4: mordem em cena sem quebrar nada)
FRAQUEZA_CAMINHO = {
    'fio': '−2 no acerto contra quem veste placa', 'haste': '−2 no acerto colado', 'peso': '+1 de fôlego no primeiro golpe de cada luta', 'tiro': 'colado, −2 no acerto',
    'forja': 'fora da própria oficina, o prumo da classe vale 0 (só a faixa)', 'couro': '−1 na fala com nobre', 'caça': 'entre muros, −2 em notar e no rastro', 'coleta': '−2 na coragem',
    'comércio': 'com carga na estrada, o perigo sobe um', 'cura': 'o pedido de cura recusado custa −3 de opinião', 'alquimia': '−1 na opinião de sacerdote',
    'encanto': 'cada gravação dá +1 de cansaço', 'manha': 'quem o pega lembra −3, não −2', 'arcano': 'de placa, nenhum feitiço', 'fé': 'não cobra a bênção',
    'verde': 'o ermo caçado o enfraquece', 'pacto': 'a entidade vem cobrar (o preço no SÓ O MESTRE)'}
FARDOS = ('a guerra o chama: quando uma frente chega ao passo 4 no lugar dele, o senhor o chama (recusar, −3 de opinião)',
          'a peça marcada que mata alguém com nome leva o nome dele: a família do morto lembra −2',
          'o cheiro de sangue: no ermo, o encontro de matilha vem com um a mais',
          'a presa que escapa volta a caçá-lo: no ermo dela, a primeira rodada é dela',
          'a luta em que lança e golpeia dá +1 de cansaço',
          'o nome anda: todo novato do lugar quer medir-se com ele (o desafio chega à caixa)',
          'os olhos fundos: −1 na fala com quem o vê de dia',
          'a mancha que o povo vê: −2 na fala com quem viu a classe agir')

# ---------- O TRABALHO VISTO (Comum), o EXAME (Incomum), a PROVA (Rara), o FEITO DO MUNDO (Épica) ----------
# os contadores do trabalho visto: 'bancada:OFÍCIO' lê o treino do ofício; os outros, marca.vistos (o classe.reconhece conta os eventos do personagem desde a última vez)
VISTOS_EVENTO = dict(forjar='obras', encantar='gravacoes', cacar='saidas_ermo', coletar='colheitas', cura='tratamentos', venda='vendas', rito='bencaos', alquimia='levas',
                     masmorra='descidas', viagem='viagens', servico='servicos')
VISTOS_FECHA = dict(forjar='obra', encantar='obra', alquimia='obra', cacar='saida', coletar='saida', cura='dele')      # destes conta o fim, e não a sequência de eventos: a obra que fecha, a volta do ermo, o tratamento que ele dá
VISTO_DIZ = dict(obras='obras rematadas', gravacoes='gravações tentadas', saidas_ermo='saídas ao ermo com rastro', colheitas='colheitas', tratamentos='tratamentos',
                 vendas='vendas feitas', bencaos='bênçãos dadas', levas='levas', descidas='descidas', viagens='viagens', lutas='lutas de verdade vencidas',
                 guarda='dias de guarda', escondido='vezes escondido com risco', defende='lutas defendendo um lugar de povo', servicos='serviços')
EXAMES = dict(obra_mestra=dict(diz='a obra-mestra: uma peça Incomum ou melhor, com efeito, que ele forjou, mostrada a quem tem a mão de Mestre', mostra=('forja', 1)),
              obra_couro=dict(diz='uma peça de couro Incomum ou melhor que ele fez, mostrada', mostra=('couro', 1)),
              gravar=dict(diz='gravar sem errar um feitiço de grau 1 diante de quem tem a mão de Mestre', teste=('Afinidade', 26)),
              tiro=dict(diz='dez tiros diante do capitão', teste=('Percepção', 24)), tratar=dict(diz='o tratamento diante de quem tem a mão de Mestre', teste=('Sabedoria', 24)),
              venda=dict(diz='a venda na praça diante do mestre da guilda', teste=('Carisma', 24)), guardar=dict(diz='guardar alguém numa luta diante do capitão', teste=('Vigor', 24)),
              caca=dict(diz='o rastro de um bicho de grau B diante do caçador-mestre', teste=('Percepção', 24)), botica=dict(diz='a leva diante do boticário-mestre', teste=('Inteligência', 24)))
# a PROVA (uma vez só; a chance mostrada antes; falhou, aquela classe fecha para sempre). 'cem': rola agora (o dado de cem, pela chance exata); 'luta': a próxima luta de
# verdade com a condição decide (a chance mostrada é a do conta.chance, ao abrir)
PROVAS = dict(
    luta_peso=dict(tipo='luta', diz='vencer uma luta de dureza 4 com arma de peso da própria mão', dureza=4, arma='peso', propria=True),
    gravar_primeira=dict(tipo='cem', diz='a peça Incomum ou melhor que forjou, gravada na primeira tentativa', base=0.48, por_mao=0.08, rara=-0.22),
    luta_maldito=dict(tipo='luta', diz='vencer uma luta de dureza 4 contra maldito, morto ou espírito sem quebrar o voto', dureza=4, contra=('morto', 'maldito', 'espírito')),
    quarto_pv=dict(tipo='luta', diz='vencer uma luta abaixo de um quarto do PV', dureza=1, quarto=True),
    salvar=dict(tipo='cem', diz='salvar quem já rolava a morte no chão', base=0.40, por_mao=0.08),
    caca_so=dict(tipo='cem', diz='caçar sozinho um bicho de grau C ou maior', base=0.45, por_mao=0.08),
    duas_partes=dict(tipo='cem', diz='ganhar um pedido grande das duas partes de uma briga no mesmo dia', base=0.30, por_mao=0.08),
    rito_golpe=dict(tipo='luta', diz='vencer uma luta de dureza 4 lançando e golpeando na mesma rodada', dureza=4),
    cruzada=dict(tipo='cem', diz='o ato das duas mães diante de quem sabe (o Mestre diz a cena)', base=0.40, por_mao=0.08),
)
PROVA_CHANCE = (0.05, 0.95)

# ---------- O NÚCLEO (46): as fichas (8.5; o D5 2.10 tem as frases de mesa por extenso) ----------
# num: as alternativas da mão ({caminho: mão}; 'arma' é qualquer mão de arma; 'arma2', uma segunda mão de arma, diferente) · feito: ('visto', ((contador, n), ...)) ·
# ('exame', EXAME) · ('prova', PROVA) · ('mundo', o que, checagem?) · ('medida', MEDIDA) · ('legado',) · ('torto', TORTO) · ('evento',) · segredo: True (a Épica) ·
# H: as do catálogo (a forte primeiro) · P: as próprias · ps: as passivas · campo: onde se mede (duelo, grupo, feitio, fala, d) · par: o par que ocupa entre as 130 cruzadas
def _c(nome, rar, maes, num, feito, H=(), P=(), ps=(), fraqueza='', voto=None, fardo=None, campo='d', fam=(), par=None, linha_pede=None, teto=None, secreta=False, torto=None,
       atributo=None, pista=None):
    return dict(nome=nome, rar=rar, maes=tuple(maes), num=list(num), feito=feito, H=tuple(H), P=tuple(P), ps=tuple(ps), fraqueza=fraqueza, voto=voto, fardo=fardo,
                campo=campo, fam=tuple(fam), par=par, teto=teto or {}, secreta=secreta, torto=torto, atributo=atributo, pista=pista)
V = 'visto'
NUCLEO = {
    # COMUNS (a assinatura entra no Iniciante; teto Perito; sem voto)
    'malhador': _c('o Malhador', 'Comum', ('forja',), [{'forja': 2}], (V, (('bancada:forja', 50), ('obras', 20))), H=('malho_quente',), ps=('olho_oficina', 'mao_vila'),
                   fraqueza='longe de um lugar de povo, o conserto rende a metade e o Malho não esquenta', campo='feitio', fam=('fogo',), atributo='Força'),
    'riscador': _c('o Riscador', 'Comum', ('encanto',), [{'encanto': 2}], (V, (('gravacoes', 5),)), H=('traco_fiel',), ps=('pedra_lembra', 'olho_runa'),
                   fraqueza='o encanto falho tira 5 de durabilidade a mais', campo='feitio', fam=('mana',), atributo='Afinidade'),
    'guarda_linha': _c('o Guarda-Linha', 'Comum', ('arma',), [{'arma': 2}], (V, (('guarda', 30), ('defende', 5), ('lutas', 8))), H=('bigorna',), ps=('o_posto', 'olho_sentinela'),
                       fraqueza='−2 no acerto no turno em que anda mais de 2 casas', campo='duelo', fam=('cabeça', 'ânimo'), atributo='Vigor'),
    'pelejador': _c('o Pelejador', 'Comum', ('fio',), [{'fio': 2}], (V, (('lutas', 5),)), H=('riposta',), ps=('primeiro_talho', 'cara_briga'),
                    fraqueza='o guarda e o senhor do lugar começam com −1 de opinião', campo='duelo', fam=('exposto',), atributo='Agilidade'),
    'mateiro': _c('o Mateiro', 'Comum', ('caça',), [{'caça': 2}], (V, (('saidas_ermo', 10),)), H=('faro_trilha',), ps=('ermo_conhecido', 'pe_mato'),
                  fraqueza='entre muros, −2 em notar e no rastro', campo='d', fam=('pernas',), atributo='Percepção'),
    'erveiro': _c('o Erveiro', 'Comum', ('coleta', 'cura'), [{'coleta': 2}, {'cura': 2}], (V, (('colheitas', 20), ('tratamentos', 10))), H=('esquenta',), ps=('olho_erva', 'cha_cama'),
                  fraqueza='−2 na coragem', campo='d', fam=('sangue',), atributo='Sabedoria'),
    'tropeiro': _c('o Tropeiro', 'Comum', ('comércio',), [{'comércio': 2}], (V, (('vendas', 5),)), H=('lingua',), ps=('preco_outro', 'meio_pedagio'),
                   fraqueza='com carga na estrada, o perigo sobe um', campo='fala', fam=('ânimo',), atributo='Carisma'),
    'benzedor': _c('o Benzedor', 'Comum', ('fé',), [{'fé': 2}], (V, (('bencaos', 10),)), H=('benzimento',), ps=('mau_olhado', 'mao_casa'),
                   fraqueza='não cobra a bênção (o serviço dele é sempre de graça)', campo='d', fam=('mana',), atributo='Vontade'),
    'esgueiro': _c('o Esgueiro', 'Comum', ('manha',), [{'manha': 2}], (V, (('escondido', 5),)), H=('passo_manso',), ps=('mao_bolso', 'cara_ninguem'),
                   fraqueza='quem o pega lembra −3, não −2', campo='d', fam=('pernas',), atributo='Astúcia'),
    'curtidor': _c('o Curtidor', 'Comum', ('couro',), [{'couro': 2}], (V, (('bancada:couro', 50),)), H=('ajuste_fino',), ps=('olho_pele', 'mao_correia'),
                   fraqueza='−1 na fala com nobre (o curtume fede)', campo='feitio', fam=('veneno',), atributo='Afinidade'),
    # INCOMUNS (entram no Aprendiz; teto Mestre; sem voto)
    'temperador': _c('o Temperador', 'Incomum', ('forja',), [{'forja': 4}], ('exame', 'obra_mestra'), H=('paciencia', 'ler_peca'), ps=('fogo_certo',),
                     fraqueza='fora da própria oficina, o prumo de todas as fontes vale 0 e A Paciência não acende (só a faixa: o total nunca muda)', campo='feitio', fam=('fogo', 'cabeça'), linha_pede='malhador'),
    'runeiro': _c('o Runeiro', 'Incomum', ('encanto',), [{'encanto': 4}], ('exame', 'gravar'), H=('traco_fiel', 'ler_peca'), ps=('runa_volta',),
                  fraqueza='cada gravação dá +1 de cansaço', campo='feitio', fam=('mana', 'exposto'), linha_pede='riscador'),
    'besteiro': _c('o Besteiro', 'Incomum', ('tiro',), [{'tiro': 4}], ('exame', 'tiro'), H=('mira_firme', 'pe_lebre'), ps=('recarga_muralha',),
                   fraqueza='colado, perde a primeira ação do turno', campo='d', fam=('exposto', 'pernas')),
    'estancador': _c('o Estancador', 'Incomum', ('cura',), [{'cura': 4}], ('exame', 'tratar'), H=('estanca', 'trato'), ps=('mao_firme',),
                     fraqueza='o pedido de cura na caixa, recusado, custa −3 de opinião', campo='d', fam=('sangue', 'veneno'), linha_pede='erveiro'),
    'pregoeiro': _c('o Pregoeiro', 'Incomum', ('comércio',), [{'comércio': 4}], ('exame', 'venda'), H=('fio_conversa', 'voz_praca'), ps=('lance_alto',),
                    fraqueza='todo mundo o conhece: −4 em andar escondido em lugar de povo', campo='fala', fam=('ânimo', 'exposto'), linha_pede='tropeiro'),
    'anteparo': _c('o Anteparo', 'Incomum', ('arma',), [{'arma': 4}], ('exame', 'guardar'), H=('bigorna', 'vigilia'), ps=('corpo_frente',),
                   fraqueza='não golpeia no turno em que guarda', campo='duelo', fam=('cabeça', 'sangue'), linha_pede='guarda_linha', teto={'bigorna': 3}),
    'monteiro': _c('o Monteiro', 'Incomum', ('caça',), [{'caça': 4}], ('exame', 'caca'), H=('faro_trilha', 'picada'), ps=('bicho_lido',),
                   fraqueza='contra gente, −1 no acerto', campo='d', fam=('veneno', 'pernas'), linha_pede='mateiro'),
    'boticario': _c('o Boticário', 'Incomum', ('alquimia',), [{'alquimia': 4}], ('exame', 'botica'), H=('medida_certa', 'avaliador'), ps=('nariz_botica',),
                    fraqueza='−1 na opinião de sacerdote (o enxofre)', campo='d', fam=('veneno', 'fogo')),
    # RARAS (entram no Aprendiz; teto Grão-Mestre; voto ou fardo; a prova é uma vez só)
    'malheiro': _c('o Malheiro de Guerra', 'Rara', ('peso', 'forja'), [{'peso': 4, 'forja': 4}], ('prova', 'luta_peso'), H=('trunfos', 'golpe_quebra'), P=('fio_assentado',),
                   fraqueza='os Trunfos só valem com arma de peso', fardo=FARDOS[0], campo='duelo', fam=('pernas', 'cabeça', 'sangue', 'exposto'), par='peso+forja', atributo='Força'),
    'marcador': _c('o Marcador de Runas', 'Rara', ('forja', 'encanto'), [{'forja': 4, 'encanto': 4}], ('prova', 'gravar_primeira'), H=('traco_fiel', 'ler_peca'), P=('runa_brasa',), ps=('peca_canta', 'ps_marca_vista'),
                   fraqueza='na Runa na Brasa, o encanto que falha por 5 ou mais racha a peça (cai uma categoria)', fardo=FARDOS[1], campo='feitio', fam=('mana', 'fogo', 'exposto'), par='forja+encanto', atributo='Afinidade'),
    'fiel': _c('o Fiel do Santuário', 'Rara', ('fé', 'arma'), [{'fé': 4, 'arma': 4}], ('prova', 'luta_maldito'), H=('golpe_voto', 'penhor'), P=('chama_voto',),
               fraqueza='o voto', voto=('escudo', 'lamina', 'estrada'), campo='duelo', fam=('exposto', 'ânimo', 'mana'), par='peso+fé', atributo='Vontade'),
    'sanhudo': _c('o Sanhudo', 'Rara', ('arma',), [{'arma': 6}, {'arma2': 4}], ('prova', 'quarto_pv'), H=('sanha',), P=('pele_brasa', 'sono_pedra'),
                  fraqueza='−2 na fala com quem o viu na Sanha', voto=('nao_recua',), campo='duelo', fam=('ânimo', 'cabeça', 'sangue'), par='fio+peso', atributo='Força'),
    'sangrador': _c('o Sangrador de Campo', 'Rara', ('cura', 'fio'), [{'cura': 4, 'fio': 4}], ('prova', 'salvar'), H=('sopro_volta', 'corte_fundo', 'estanca'),
                    fraqueza='−2 na fala com quem ele não tratou', fardo=FARDOS[2], campo='grupo', fam=('sangue', 'exposto', 'ânimo'), par='fio+cura', atributo='Sabedoria'),
    'espreitador': _c('o Espreitador', 'Rara', ('caça', 'tiro'), [{'caça': 4, 'tiro': 4}], ('prova', 'caca_so'), H=('mira_firme', 'faro_trilha'), P=('presa_jurada',),
                      fraqueza='−2 contra gente que não é a presa', fardo=FARDOS[3], campo='duelo', fam=('sangue', 'exposto', 'pernas'), par='tiro+caça', atributo='Percepção'),
    'medianeiro': _c('o Medianeiro', 'Rara', ('comércio', 'manha'), [{'comércio': 4, 'manha': 4}], ('prova', 'duas_partes'), H=('fio_conversa', 'palavra_firme'), P=('brecha',), ps=('meio_pedagio',),
                     fraqueza='quem perde a mediação lembra −3', voto=('acordo',), campo='fala', fam=('ânimo', 'exposto', 'mana'), par='comércio+manha', atributo='Carisma'),
    'lamina_centelha': _c('a Lâmina de Centelha', 'Rara', ('arcano', 'fio'), [{'arcano': 4, 'fio': 4}], ('prova', 'rito_golpe'), H=('riposta',), P=('golpe_rito', 'passo_raio'),
                          fraqueza='de placa, nenhum feitiço', fardo=FARDOS[4], campo='duelo', fam=('exposto', 'mana', 'pernas'), par='fio+arcano', atributo='Afinidade'),
    'bigorna_viva': _c('a Bigorna-Viva', 'Rara', ('arma',), [{'arma': 2}], ('torto', 'vinte_golpes'), H=('bigorna', 'teima'), P=('troco',), ps=('ps_couro_grosso',),
                       fraqueza='−2 no acerto enquanto junta', fardo='soltar 5 dá +1 de cansaço na manhã seguinte', campo='duelo', fam=('ânimo', 'cabeça', 'pernas'), secreta=True, torto='vinte_golpes'),
    'osseiro': _c('o Osseiro', 'Rara', ('forja', 'couro'), [{'forja': 2}, {'couro': 2}], ('torto', 'tres_feras'), H=('ler_peca',), P=('parentela',), ps=('olho_pele',),
                  fraqueza='—', fardo='aquela espécie o caça (no ermo dela, o encontro vem a ele)', campo='d', fam=('ânimo', 'pernas', 'veneno'), secreta=True, torto='tres_feras'),
    'insone': _c('o Insone da Forja', 'Rara', ('forja',), [{'forja': 2}], ('torto', 'tres_noites'), H=('malho_quente', 'paciencia'), P=('vigilia_brasa',), ps=('ps_noite_longa',),
                 fraqueza='a cama cura pela metade', fardo=FARDOS[6], campo='feitio', fam=('fogo', 'ânimo', 'cabeça'), secreta=True, torto='tres_noites'),
    # ÉPICAS (entram no Adepto; teto Grão-Mestre)
    'sangradeira': _c('a Sangradeira', 'Épica', ('pacto', 'fio'), [{'pacto': 6, 'fio': 4}], ('mundo', 'pagar uma dívida inteira com o próprio sangue'), H=('rito_veia', 'corte_fundo'), P=('modo_rubro', 'gotas'),
                      fraqueza='sem cura de magia na cena do rito; a mancha que o povo vê (−2 na fala com quem viu)', fardo=FARDOS[7], campo='duelo', fam=('sangue', 'mana', 'exposto', 'ânimo'), atributo='Vigor'),
    'mestre_molde': _c('o Mestre de Molde', 'Épica', ('forja', 'encanto'), [{'forja': 6, 'encanto': 4}], ('mundo', 'uma peça Épica com o seu sinete em uso por outra pessoa', 'sinete_epica'),
                       H=('tempera_certa', 'risco_talho'), P=('molde', 'sinete'), fraqueza='o rival que forja copia, por estação, um efeito de uma peça dele', campo='feitio',
                       fam=('fogo', 'mana', 'cabeça', 'exposto'), linha_pede='temperador', atributo='Força'),
    'alferes': _c('o Alferes', 'Épica', ('arma',), [{'arma': 6, 'arma2': 4}], ('mundo', 'comandar e vencer com metade do seu lado no chão'), H=('brado', 'bigorna'), P=('pendao', 'formar'), ps=('ps_voz_tropa',),
                  fraqueza='se o pendão cai, todos os seus testam a coragem', campo='grupo', fam=('ânimo', 'pernas', 'cabeça', 'exposto'), teto={'brado': 4}, atributo='Vontade'),
    'chamador': _c('o Chamador do Ermo', 'Épica', ('verde', 'caça'), [{'verde': 6, 'caça': 4}], ('mundo', 'tirar uma frente do ermo do laço'), H=('faro_trilha', 'picada'), P=('chamar_fera', 'laco_firme'),
                   fraqueza='o ermo caçado o enfraquece', campo='d', fam=('pernas', 'sangue', 'ânimo', 'veneno'), atributo='Sabedoria'),
    'armador': _c('o Armador de Hoste', 'Épica', ('forja', 'arma'), [{'forja': 6, 'arma': 4}], ('mundo', 'uma frente de ameaça barrada com ele na luta'), H=('varrida', 'reparo'), P=('oficina_tres', 'fio_assentado'),
                  fraqueza='o inimigo manda matar o ferreiro (a frente o põe como alvo)', campo='d', fam=('pernas', 'exposto', 'cabeça', 'fogo'), atributo='Força'),
    'cinza_voto': _c('o Cinza-de-Voto', 'Épica', ('fé', 'arma'), [{'arma': 2}], ('torto', 'voto_quebrado'), H=('teima', 'ameaca_surda'), P=('golpe_cinza', 'chama_morta'),
                     fraqueza='sem a Mana da fé, para sempre', campo='d', fam=('ânimo', 'exposto', 'cabeça', 'mana'), secreta=True, torto='voto_quebrado'),
    'eco_ferida': _c('o Eco de Ferida', 'Épica', ('arma',), [{'arma': 2}], ('torto', 'tres_tecnicas'), H=('olho_luta', 'teima', 'colher_jeito'), P=('eco',),
                     fraqueza='a técnica copiada custa o dobro', campo='d', fam=('exposto', 'ânimo', 'cabeça', 'pernas'), secreta=True, torto='tres_tecnicas'),
    'soldador': _c('o Soldador da Encruzilhada', 'Épica', ('forja', 'pacto'), [{'forja': 4}], ('torto', 'encruzilhada'), H=('malho_quente', 'ler_peca'), P=('solda_pacto', 'grilhao'),
                   fraqueza='a entidade vem cobrar (o preço no SÓ O MESTRE)', campo='feitio', fam=('fogo', 'mana', 'pernas', 'sangue'), secreta=True, torto='encruzilhada'),
    # ÚNICAS (uma viva por vez)
    'rei_malhos': _c('o Rei dos Malhos', 'Única', ('forja',), [{'forja': 6}], ('medida', 'malhos'), H=('ler_peca', 'brio'), P=('encomenda_rei', 'bigorna_real'),
                     fraqueza='o segundo do rol sabe, e o rei quer exclusividade', campo='feitio', fam=('fogo', 'cabeça', 'exposto', 'ânimo')),
    'cacador_unico': _c('o Caçador do Único', 'Única', ('caça',), [{'caça': 4}], ('mundo', 'sobreviver a um ser único da história e ficar com uma parte dele'), H=('faro_trilha', 'pe_lebre'), P=('marca_ser', 'carcaca_unica'),
                        fraqueza='o ser, ou a cria, vem atrás', campo='d', fam=('pernas', 'sangue', 'ânimo', 'exposto')),
    'gravador_nome': _c('o Gravador do Nome', 'Única', ('encanto', 'forja'), [{'encanto': 6, 'forja': 6}], ('mundo', 'o escrito da Marca-Mãe'), H=('traco_fiel', 'ler_peca'), P=('marca_mae', 'nome_fica'), ps=('ps_nome_abre',),
                        fraqueza='cada Marca-Mãe custa um ano de vida', campo='d', fam=('mana', 'fogo', 'exposto', 'cabeça')),
    'lamina_mor': _c('a Lâmina-Mor', 'Única', ('arma',), [{'arma': 6}], ('medida', 'ranking'), H=('riposta', 'teima'), P=('nome_temido', 'desafio'),
                     fraqueza='todo novato quer o lugar: o desafio chega à caixa', fardo=FARDOS[5], campo='duelo', fam=('ânimo', 'exposto', 'cabeça', 'pernas')),
    # LENDÁRIAS (uma por mundo cada)
    'legatario': _c('o Legatário da Bigorna', 'Lendária', ('forja', 'peso'), [{'forja': 8, 'peso': 4}], ('legado',), H=('roda', 'ler_peca', 'reparo'), P=('golpe_mestre', 'firmeza_mestre'), ps=('dano_propria',),
                    fraqueza='o preço de entrada: a mão de arma volta um grau', campo='duelo', fam=('cabeça', 'sangue', 'exposto', 'fogo', 'ânimo', 'pernas')),
    'fiador': _c('o Fiador de Juras', 'Lendária', ('fé', 'arma'), [{'fé': 8, 'arma': 4}], ('legado',), H=('golpe_voto', 'bigorna', 'penhor'), P=('chama_reino', 'jura_prende'), ps=('dano_lenda',),
                 fraqueza='quebrou um voto, vira Cinza-de-Voto na hora', voto=('escudo', 'lamina', 'estrada'), campo='duelo', fam=('exposto', 'ânimo', 'mana', 'cabeça', 'pernas')),
    'voltado': _c('o Voltado da Cova', 'Lendária', ('arma',), [{'arma': 2}], ('torto', 'tres_covas'), H=('teima', 'vigilia'), P=('morte_solta', 'medo_para', 'mortos_falam'),
                  fraqueza='a cura de magia nele vale a metade', campo='d', fam=('sangue', 'ânimo', 'cabeça', 'pernas', 'mana'), secreta=True, torto='tres_covas'),
    # MÍTICA e PRIMORDIAL (só por evento do Mestre)
    'ferreiro_frio': _c('o Ferreiro do Frio', 'Mítica', ('forja',), [{'forja': 6}], ('evento',), H=('malho_quente', 'ler_peca', 'tempera_certa'), P=('forja_fria', 'uma_vez'), ps=('ps_frio_estanca',),
                        fraqueza='o fogo não o aquece (o frio vira pena do corpo)', campo='d', fam=('fogo', 'mana', 'cabeça', 'exposto', 'ânimo')),
    'herdeiro_fole': _c('o Herdeiro do Primeiro Fole', 'Primordial', ('forja',), [{'forja': 8}], ('evento',), P=('primeiro_fole',),
                        fraqueza='a coroa e a igreja querem o fogo de volta', campo='d', fam=('fogo',)),
}
# a fonte de pista de cada classe do núcleo (8.2: "toda classe do núcleo tem pelo menos uma fonte de pista no mundo gerado"): o papel de quem conta como a ganhou
PISTA_PAPEL = {'forja': 'ferreiro', 'encanto': 'mago', 'arma': 'guarda', 'fio': 'aventureiro', 'caça': 'caçador', 'coleta': 'curandeiro', 'cura': 'curandeiro', 'comércio': 'mercador',
               'fé': 'sacerdote', 'manha': 'ladino', 'couro': 'coureiro', 'tiro': 'guarda', 'alquimia': 'curandeiro', 'peso': 'aventureiro', 'haste': 'guarda', 'arcano': 'mago',
               'verde': 'caçador', 'pacto': 'mago'}
PISTA_ESCRITO = ('o escrito', 'o túmulo', 'a crônica')       # as de cima (a Única e a Lendária) têm a pista na crônica, e a Secreta, a notícia de quem a ganhou

# ---------- OS VOTOS (8.4: de coisa que o script vê) ----------
VOTOS = dict(
    escudo=dict(nome='o voto do escudo', diz='não deixa cair quem está sob a sua guarda sem ter guardado', script=False),
    lamina=dict(nome='o voto da lâmina limpa', diz='não golpeia quem se rendeu ou está no chão desarmado', script=False),
    estrada=dict(nome='o voto da estrada', diz='não recusa escolta pedida por quem não pode pagar (o pedido da caixa)', script=False),
    nao_recua=dict(nome='o voto de não recuar', diz='não recua de luta começada (a ordem de recuar ou de render-se, dada por ele, quebra, salvo se todos os seus já caíram)', script=True, quebra=('recuar', 'render')),
    acordo=dict(nome='o voto do acordo', diz='não quebra acordo que mediou', script=False),
)

# ---------- AS MEDIDAS DO MUNDO e as ÚNICAS (8.8; a primeira versão conta o ranking e a caça) ----------
MEDIDAS = {
    'ranking': dict(nome='o ranking', unica='lamina_mor', caminho='arma', conta=True),
    'caca':    dict(nome='a caça (os bichos mortos)', unica='U:caca', caminho='caça', conta=True),
    'malhos':  dict(nome='o rol dos malhos', unica='rei_malhos', caminho='forja', conta=False),
    'bolsa':   dict(nome='a bolsa (a prata ganha em venda)', unica='U:bolsa', caminho='comércio', conta=False),
    'cura':    dict(nome='a cura (os tratados)', unica='U:cura', caminho='cura', conta=False),
    'masmorra': dict(nome='a masmorra (salas limpas)', unica='U:masmorra', caminho='arma', conta=False),
    'medo':    dict(nome='o medo (frentes barradas)', unica='U:medo', caminho='arma', conta=False),
    'encanto': dict(nome='o encanto (gravações que pegaram)', unica='U:encanto', caminho='encanto', conta=False),
}
UNICAS_GERADAS = {      # as Únicas que não estão no núcleo: o molde da medida (duas habilidades da lista do caminho e duas próprias da tabela)
    'U:caca': dict(nome='o Caçador-Mor', caminho='caça', P=('marca_ser', 'presa_jurada')), 'U:bolsa': dict(nome='o Senhor da Balança', caminho='comércio', P=('sinete', 'brecha')),
    'U:cura': dict(nome='o Sarador-Mor', caminho='cura', P=('morte_solta', 'mao_firme_p')), 'U:masmorra': dict(nome='o Desbravador', caminho='manha', P=('passo_raio', 'medo_para')),
    'U:medo': dict(nome='o Escudo do Reino', caminho='fio', P=('chama_voto', 'pendao')), 'U:encanto': dict(nome='o Runeiro-Mor', caminho='encanto', P=('runa_brasa', 'nome_fica')),
    'U:serpe': dict(nome='o Mata-Serpe', caminho='fio', P=('nome_temido', 'golpe_fera')),
}
PROPRIAS['mao_firme_p'] = dict(nome='a Mão do Reino', campo='curar', fam=('sangue',), faz='o tratamento dele soma 2 dias de repouso e fecha a ferida grave em 3')

# ---------- (a etapa 310, a parte 10) O CATÁLOGO DAS ÚNICAS: cada classe tem a sua (dados/unicas, tabelas_unicas.py) ----------
# As tabelas de cima são as de ANTES: as chaves velhas seguem lidas (os saves as têm). O que cada classe tem HOJE vem do catálogo: P (as próprias, a única primeiro) e ps (as
# passivas, com o número por degrau). `luta` da própria velha é o número fixo que ela tinha: vale só enquanto a luta não faz a habilidade de verdade (unica.feita), sem dobrar.
PASSIVA_LUTA = {            # a passiva que é NÚMERO na luta: a chave do número no catálogo → o que a classe.ficha põe (cada um com a sua condição, nos ganchos da classe.py)
    'primeiro_talho': dict(acerto='acerto1'), 'ps_tiro_olho': dict(acerto='acerto_tiro'), 'ps_haste_distancia': dict(defesa='defesa_chega'), 'corpo_frente': dict(defesa='defesa_guarda'),
    'o_posto': dict(coragem='coragem_posto', defesa='defesa_posto'), 'ps_peso_ombro': dict(resist='resist_fam'), 'bicho_lido': dict(acerto='acerto_rastreou'), 'dano_propria': dict(dano='dano_propria'), 'dano_lenda': dict(dano='dano'),
}
for _f in FAMILIAS: PASSIVA_LUTA['resiste_' + U.sem_acento(_f)] = dict(resist='resist_fam')
RESISTE_CD = 32             # (as Resistências) o sangrar, o exposto, o veneno e o fogo pegam sem teste: quem tem a família na classe rola 2d20 + Vigor + o número dela contra isto (perto de 4 em 10; nunca imune)


def _passiva_luta(o):
    """os números da passiva na luta, por degrau: {o que é: (Recebida, Firmada, Plena)} (o ×1,05 do dano vira 0,05: o grupo da pilha soma)"""
    m = PASSIVA_LUTA.get(o['chave']) or {}
    return {para: tuple(round(d.get(de, 1 if de == 'dano' else 0) - (1 if de == 'dano' else 0), 4) for d in U.graus(o)) for de, para in m.items()}


_PASSIVAS_ANTES = sorted(PASSIVAS)          # a tirada da variedade (_variedade) segue sobre a lista de antes: a classe gerada de cada mundo não muda de passiva
for _k, _o in U.HABS.items():
    _t = PASSIVAS if U.passiva(_k) else PROPRIAS; _v = _t.get(_k) or (_t.get(_o.get('substitui')) if U.APELIDO.get(_o.get('substitui')) == _k else None) or {}
    _t[_k] = dict(nome=_o['nome'], campo=_v.get('campo') or U.CAMPO_DO_DOMINIO[_o['dominio']], fam=tuple(dict.fromkeys(tuple(_v.get('fam') or ()) + U.familias(_o))), faz=_o['faz'],
                  luta=_passiva_luta(_o) if U.passiva(_k) else (_v.get('luta') or {}), unica=True, **({'apelao': True} if _v.get('apelao') else {}))
for _k, _n in U.APELIDO.items():            # a passiva que mudou de nome: a chave velha é a nova (o mesmo dict)
    if _n in PASSIVAS: PASSIVAS[_k] = PASSIVAS[_n]


def base_da_variante(chave):
    """a classe de que a variante é a outra porta: a Comum (ou a Incomum) do caminho"""
    r, c = str(chave).split(':')[:2]; rar = 'Comum' if r == 'C' else 'Incomum'
    return next((k for k, n in NUCLEO.items() if n['rar'] == rar and (c in n['maes'] or rar == 'Incomum' and c in MAOS and 'arma' in n['maes'])), f'{r}:{c}')


def proprias_de(chave, semente=None, P=(), ps=(), molde=None):
    """o que a classe `chave` tem hoje: (P: as próprias, a única primeiro; ps: as passivas). P e ps são os da tabela (ou do registro de um save, com as chaves velhas): das
    próprias só se lê o que a chave não diz (o molde da Lendária da crônica, a única do trio já tirada); as passivas ficam, com o nome de hoje, e entram as que faltam.
    O trio de um save de antes pede a semente (a tirada da única dele): sem ela, nenhuma"""
    p = str(chave).split(':'); P = tuple(P or ()); de = chave
    if p[0] == 'L': molde = molde or next((x[6:] for x in P if x.startswith('golpe_') and x[6:] in MOLDES_LENDA), None); de = chave if molde else 'legatario'
    pr, pa = U.do_padrao(de, molde)
    if p[0] == 'X' and p[1].count('+') == 2:
        t = next((x for x in P if '+' in x and U.hab(x)), None) or (U.chave_do_trio(semente, p[1].split('+')) if semente is not None else None); pr = (t,) if t else ()
    if not pr and p[0] in ('C', 'I') and len(p) == 3: pr = U.do_padrao(base_da_variante(chave))[0][:1]      # a variante que ainda não tem a sua no catálogo (o variantes.json) usa a da classe de base
    troca = {U.HABS[k].get('substitui'): k for k in pa if U.HABS[k].get('substitui')}
    ps = [troca.get(x) or U.APELIDO.get(x) or x for x in ps or ()]
    return pr, tuple(dict.fromkeys(ps + [x for x in pa if x not in ps]))


for _k, _n in NUCLEO.items(): _n['P'], _n['ps'] = proprias_de(_k, P=_n['P'], ps=_n['ps'])


def do_registro(c, semente=None):
    """(P, ps) do registro da classe de alguém (p.classe): a do núcleo, da tabela; a gerada, da chave dela e do que o registro guarda"""
    n = NUCLEO.get(c.get('chave'))
    return (n['P'], n['ps']) if n else proprias_de(c.get('chave'), semente, c.get('P'), c.get('ps'), c.get('molde'))


def _assin(t, k):
    """a linha da própria ou da passiva (a do trio, montada pela regra)"""
    d = (PROPRIAS if t == 'P' else PASSIVAS).get(k)
    if d is None and t == 'P' and '+' in str(k):
        o = U.hab(k)
        if o: d = PROPRIAS[k] = dict(nome=o['nome'], campo=U.CAMPO_DO_DOMINIO[o['dominio']], fam=U.familias(o), faz=o['faz'], luta={}, unica=True)
    return d


UNICA_MAO = 6               # a oferta da Única só vai a quem tem a mão de Mestre no caminho dela

# ---------- OS FEITOS TORTOS (o banco de 32; a semente tira 12 por mundo; quais valem fica no SÓ O MESTRE) ----------
# nucleo: a secreta do núcleo que o feito abre (as outras são geradas: 'S:torto:caminho', com a própria do torto e uma assinatura da lista do caminho de quem fez) ·
# ve: o que o script vê (a luta, os eventos) ou 'mestre' (o Mestre registra com `classe.py torto CHAVE`)
TORTOS = {
    'vinte_golpes':   dict(diz='apanhar 20 golpes numa luta sem golpear, e viver', rar='Rara', nucleo='bigorna_viva', ve='luta'),
    'tres_feras':     dict(diz='forjar com a matéria de três bichos de espécies diferentes que ele mesmo matou', rar='Rara', nucleo='osseiro', ve='mestre'),
    'tres_noites':    dict(diz='três dias sem dormir na forja, e uma obra Rara no fim', rar='Rara', nucleo='insone', ve='mestre'),
    'sete_dias_fundo': dict(diz='sete dias seguidos numa masmorra sem sair', rar='Rara', nome='o Que Mora Embaixo', P='medo_para', ve='mestre'),
    'peca_morto':     dict(diz='usar num feito a peça de um morto, sem a família dele saber', rar='Rara', nome='o Devedor de Morto', P='peca_mao', ve='mestre'),
    'voto_quebrado':  dict(diz='quebrar o voto do Fiel do Santuário', rar='Épica', nucleo='cinza_voto', ve='voto'),
    'tres_tecnicas':  dict(diz='sobreviver a três técnicas diferentes que o derrubaram', rar='Épica', nucleo='eco_ferida', ve='mestre'),
    'encruzilhada':   dict(diz='um pacto feito em cena numa encruzilhada, sendo ferreiro', rar='Épica', nucleo='soldador', ve='mestre'),
    'sem_mestre':     dict(diz='matar quem é o seu mestre (o laço)', rar='Épica', nome='o Sem-Mestre', P='eco', ve='mestre'),
    'ultimo_pe':      dict(diz='vencer sozinho contra três ou mais, com todos os seus caídos', rar='Épica', nome='o Último de Pé', P='firmeza_mestre', ve='luta'),
    'tres_covas':     dict(diz='cair e rolar a morte em três lutas, estável sem amparo, e viver', rar='Lendária', nucleo='voltado', ve='mestre'),
    'coracao_serpe':  dict(diz='comer o coração do dragão que matou', rar='Lendária', nome='o Sangue de Serpe', P='golpe_fera', ve='mestre'),
    # os 20 de depois (o banco cresce: os 12 de cima são só o começo dele)
    'mao_vazia':      dict(diz='vencer uma luta de dureza 4 sem arma nenhuma na mão', rar='Rara', nome='o Punho Nu', P='troco', ve='luta'),
    'fome_longa':     dict(diz='sete dias sem comer, trabalhando, e viver', rar='Rara', nome='o Jejuador', P='sono_pedra', ve='mestre'),
    'noite_escura':   dict(diz='vencer três lutas no escuro sem tocha nem luz', rar='Rara', nome='o Olho da Noite', P='passo_raio', ve='mestre'),
    'divida_paga':    dict(diz='pagar com a própria peça a dívida de um morto que não era seu', rar='Rara', nome='o Pagador', P='brecha', ve='mestre'),
    'ferro_quebrado': dict(diz='forjar de novo, inteira, a peça que quebrou na mão dele numa luta', rar='Rara', nome='o Remendeiro de Guerra', P='fio_assentado', ve='mestre'),
    'mil_blocos':     dict(diz='mil blocos de bancada sem uma obra falhar', rar='Rara', nome='o Mão Sem Erro', P='vigilia_brasa', ve='mestre'),
    'caca_noite':     dict(diz='caçar um bicho de grau B sozinho, de noite', rar='Rara', nome='o Caçador da Lua', P='presa_jurada', ve='mestre'),
    'rendido_solto':  dict(diz='soltar sem resgate três rendidos que o odiavam', rar='Rara', nome='o Que Solta', P='jura_prende', ve='mestre'),
    'peste_vivida':   dict(diz='tratar dez doentes da mesma peste e não pegá-la', rar='Rara', nome='o Intocado', P='mao_firme_p', ve='mestre'),
    'mentira_reino':  dict(diz='enganar um senhor e um sacerdote no mesmo dia, sem ser pego', rar='Rara', nome='o Duas-Caras', P='brecha', ve='mestre'),
    'queda_alta':     dict(diz='cair da altura que mata e levantar sem amparo', rar='Épica', nome='o Que Não Cai', P='morte_solta', ve='mestre'),
    'dez_contra_um':  dict(diz='segurar dez rodadas sozinho contra cinco ou mais', rar='Épica', nome='a Muralha de Um', P='formar', ve='mestre'),
    'feitico_mao':    dict(diz='receber o feitiço de grau 3 com a mão e devolver o golpe na mesma rodada', rar='Épica', nome='o Quebra-Rito', P='golpe_rito', ve='mestre'),
    'peca_falou':     dict(diz='ouvir o nome de uma peça da história dito por ela mesma (a peça Única na mão, numa luta perdida)', rar='Épica', nome='o Escutador de Ferro', P='molde', ve='mestre'),
    'fera_mansa':     dict(diz='amansar sem magia um bicho de grau B que o feriu', rar='Épica', nome='o Laçador Bravo', P='laco_firme', ve='mestre'),
    'ano_voto':       dict(diz='um ano inteiro sem quebrar jura nem voto, com os dois feitos', rar='Épica', nome='o Inquebrável', P='chama_voto', ve='mestre'),
    'morte_volta':    dict(diz='voltar da morte pelo rito de outro e lutar no mesmo dia', rar='Lendária', nome='o Que Voltou', P='medo_para', ve='mestre'),
    'reino_salvo':    dict(diz='barrar sozinho uma frente no passo 5', rar='Lendária', nome='o Escudo Só', P='firmeza_mestre', ve='mestre'),
    'sangue_dado':    dict(diz='dar o próprio sangue até cair para erguer quem rolava a morte', rar='Rara', nome='o Doador', P='sono_pedra', ve='mestre'),
    'obra_inimigo':   dict(diz='forjar a peça que salva o inimigo que o feriu', rar='Épica', nome='o Ferreiro do Inimigo', P='fio_assentado', ve='mestre'),
}
TORTOS_POR_MUNDO = 12
VINTE_GOLPES = 20           # a Bigorna-Viva: os golpes levados numa luta sem golpear
ULTIMO_PE = 3               # o Último de Pé: sozinho contra três ou mais, com todos os seus caídos

# ---------- OS NOMES (Nomes.classe: três agentes e três raízes por caminho, escritos à mão) ----------
RAIZES = {
    'fio': (('Talhador', 'Gumeiro', 'Esgrimeiro'), ('do Gume', 'do Talho', 'da Lâmina')),
    'haste': (('Lanceiro', 'Hasteiro', 'Piqueiro'), ('da Haste', 'da Lança', 'do Pique')),
    'peso': (('Maceiro', 'Quebrador', 'Marreteiro'), ('do Malho', 'da Maça', 'do Peso')),
    'tiro': (('Seteiro', 'Arqueiro', 'Flecheiro'), ('da Seta', 'do Arco', 'da Corda')),
    'forja': (('Foleiro', 'Brasador', 'Bigorneiro'), ('da Bigorna', 'do Fole', 'da Brasa')),
    'couro': (('Correeiro', 'Seleiro', 'Peleiro'), ('da Correia', 'da Pele', 'do Curtume')),
    'caça': (('Batedor', 'Rastreiro', 'Farejador'), ('do Faro', 'da Trilha', 'do Rastro')),
    'coleta': (('Catador', 'Colhedor', 'Raizeiro'), ('da Raiz', 'do Mato', 'da Colheita')),
    'comércio': (('Mascate', 'Feirante', 'Cambista'), ('da Feira', 'da Balança', 'do Ganho')),
    'cura': (('Sarador', 'Atador', 'Mezinheiro'), ('da Atadura', 'do Unguento', 'da Febre')),
    'alquimia': (('Destilador', 'Fervedor', 'Alambiqueiro'), ('do Alambique', 'do Fervo', 'da Essência')),
    'encanto': (('Traçador', 'Sinaleiro', 'Entalhador'), ('da Runa', 'do Traço', 'do Sinal')),
    'manha': (('Gatuno', 'Sorrateiro', 'Ratoneiro'), ('da Sombra', 'da Gazua', 'do Beco')),
    'arcano': (('Conjurador', 'Sabedor', 'Rimador'), ('do Rito', 'da Centelha', 'do Verbo')),
    'fé': (('Orador', 'Romeiro', 'Velador'), ('do Voto', 'da Prece', 'do Altar')),
    'verde': (('Silvano', 'Ramador', 'Musgueiro'), ('do Musgo', 'da Ramagem', 'do Bosque')),
    'pacto': (('Selador', 'Penhoreiro', 'Devedor'), ('do Pacto', 'do Selo', 'da Dívida')),
}
TITULOS = ('Arauto', 'Senhor', 'Peregrino', 'Capitão', 'Guardião', 'Juiz', 'Andarilho', 'Patrono', 'Vigia', 'Cavaleiro', 'Herói', 'Sábio')
def _palavra(nome): return re.sub(r'^(o|a|os|as)\s+', '', nome.strip().lower()).split()[0].split('-')[0]
PALAVRAS_NUCLEO = {_palavra(c['nome']) for c in NUCLEO.values()}

# ---------- A GENTE COM CLASSE (8.9) ----------
# (a etapa do Dia 310) A CHANCE de cada raridade, da mais alta à Comum, para quem tem mão que sirva (a que não serve passa à de baixo); quem não tem a mão de Iniciante no caminho, nenhuma.
# As faixas da CL9 mudaram com o pedido do jogador ("muitas classes diferentes"): sem classe 15 a 30%, Comum 40 a 60, Incomum 15 a 28, Rara 4 a 12, Épica 0,5 a 3.
GENTE_RARIDADES = ('Épica', 'Rara', 'Incomum', 'Comum')
GENTE = {'gente':    {'Épica': 0.30, 'Rara': 0.70, 'Incomum': 0.70, 'Comum': 1.0},
         'novato':   {'Incomum': 0.25, 'Comum': 1.0},
         'oficial':  {'Rara': 0.70, 'Incomum': 0.70, 'Comum': 1.0},
         'veterano': {'Épica': 0.15, 'Rara': 0.60, 'Incomum': 1.0, 'Comum': 1.0},
         'Lenda':    {'Épica': 0.50, 'Rara': 1.0, 'Incomum': 1.0, 'Comum': 1.0}}
GENTE_PESO = (4, 1, 1)      # o peso da classe do caminho do papel; o da classe do segundo caminho em que a pessoa tem mão (a taverneira que é Pelejadora); e o da que serve a
                            # qualquer arma (a do Guarda-Linha: com o peso cheio, um em cada dez saía com ela)
GENTE_ESPALHA = 4           # a classe que N pessoas vivas já têm pesa dividida por (1 + N) elevado a isto (com 2, um mundo em sete ficava com menos de 60 nomes de classe)
PAPEL_CAMINHO = {'ferreiro': 'forja', 'coureiro': 'couro', 'caçador': 'caça', 'lenhador': 'coleta', 'mineiro': 'coleta', 'lavrador': 'coleta', 'pescador': 'coleta',
                 'curandeiro': 'cura', 'sacerdote': 'fé', 'mago': 'arcano', 'bruxa': 'pacto', 'druida': 'verde', 'ladino': 'manha', 'mercador': 'comércio',
                 'mestre de guilda': 'comércio', 'guarda': 'arma', 'capitão': 'arma', 'senhor': 'arma', 'nobre': 'arma', 'aventureiro': 'arma', 'barqueiro': 'comércio',
                 'taverneiro': 'comércio', 'escriba': 'encanto', 'bardo': 'comércio', 'aprendiz': None, 'ancião': None, 'criança': None,
                 'alquimista': 'alquimia', 'encantador': 'encanto', 'benzedeira': None}      # (a etapa do Dia 310) a benzedeira, pela tradição dela (a fé ou o verde)
SEGUNDA_MAO = 4             # o veterano e a Lenda ganham uma segunda mão de Treinado pela semente (para a Rara e a Épica do rival terem chave)
MESTRE_CAPITAL = ('temperador', 'mestre_molde')           # o mestre ferreiro da capital (forja 6) nasce Temperador ou Mestre de Molde, meio a meio

# ---------- A ENCOMENDA (8.9: à caixa chegam pedidos pela classe) ----------
ENCOMENDA = dict(Comum=('o conserto do vizinho', 7, 15), Incomum=('a encomenda da guarda', 14, 40), Rara=('a peça marcada de um nobre', 21, 90),
                 Épica=('a obra de outro lugar', 28, 200), Única=('a obra do rei', 42, 400), Lendária=('a obra do rei', 42, 600))

# ---------- A MISSÃO OCULTA (a resposta 3a; projeto/etapa_classes/MISSAO_OCULTA.md) ----------
MISSAO_OPINIAO = 4          # a confiança: a opinião de quem pede sobre o personagem ("confia em você")
MISSAO_FAMA = 10            # o feito de quem não tem caminho no papel: a fama
MISSAO_MAO = 4              # o feito: a mão de Treinado no caminho do papel de quem pede
MISSAO_ABERTAS = 3          # até três pedidos abertos ao mesmo tempo
MISSAO_FALHA = -3           # o prazo vencido: −3 na opinião (um fato na memória), e o pedido fecha para sempre
MISSAO_SEGREDO = 0.25       # 1 em 4 pedidos traz a chave segredo de uma Épica da mãe do papel
MISSAO_PERTO = 2            # o SÓ O MESTRE mostra os selados de quem tem opinião 2 ou mais
MISSAO_TIPOS = dict(entrega=dict(prazo=21, dureza=2, ve='script'), caca=dict(prazo=28, dureza=3, ve='script'), visita=dict(prazo=28, dureza=2, ve='script'),
                    recado=dict(prazo=14, dureza=1, ve='mestre'), segredo=dict(prazo=91, dureza=2, ve='mestre'), vinganca=dict(prazo=28, dureza=4, ve='mestre'))
MISSAO_PAGA = {1: 10, 2: 25, 3: 45, 4: 80}                 # a paga pela dureza (prata, do bolso de quem pede: a prata nunca aparece nem some)
MISSAO_DO_PAPEL = {'ferreiro': ('entrega', 'visita', 'segredo'), 'coureiro': ('entrega', 'caca'), 'caçador': ('caca', 'visita'), 'curandeiro': ('entrega', 'visita', 'recado'),
                   'sacerdote': ('recado', 'segredo', 'vinganca'), 'mago': ('entrega', 'segredo'), 'mercador': ('entrega', 'recado', 'visita'), 'guarda': ('caca', 'vinganca', 'recado'),
                   'capitão': ('caca', 'vinganca'), 'senhor': ('vinganca', 'visita', 'segredo'), 'nobre': ('segredo', 'recado'), 'taverneiro': ('recado', 'segredo', 'entrega'),
                   'ladino': ('segredo', 'vinganca', 'recado'), 'ancião': ('visita', 'recado', 'segredo'), 'lavrador': ('caca', 'recado')}
MISSAO_PADRAO = ('recado', 'visita', 'segredo')
SEGREDO_LUGAR = dict(parte=5, max=6, blocos=30)            # 1 em 5 lugares guarda um segredo (no máximo 6 por mundo); o escrito achado pede 30 blocos de estudo


# ======================================================================================================================================================================
# AS FUNÇÕES PURAS (a semente e a chave; nada se grava)
# ======================================================================================================================================================================
def _r(semente, *chave):
    h = hashlib.sha256('|'.join(str(x) for x in (semente,) + chave).encode()).digest()
    return random.Random(int.from_bytes(h[:8], 'big'))


def _sem_acento(s): return ''.join(c for c in unicodedata.normalize('NFD', s.lower()) if unicodedata.category(c) != 'Mn')
def slug(s): return re.sub(r'[^a-z0-9]+', '_', _sem_acento(s)).strip('_')


def raridade(chave):
    """a raridade de uma classe pela chave (sem o mundo): o núcleo pela ficha; a gerada pelo prefixo"""
    if chave in NUCLEO: return NUCLEO[chave]['rar']
    p = str(chave).split(':')
    if p[0] == 'C': return 'Comum'
    if p[0] == 'I': return 'Incomum'
    if p[0] == 'X': return 'Rara' if len(p[1].split('+')) == 2 else 'Épica'
    if p[0] == 'L': return 'Lendária'
    if p[0] == 'U': return 'Única'
    if p[0] == 'S' and len(p) == 3 and p[1] in TORTOS: return TORTOS[p[1]]['rar']
    return None


def existe(chave):
    p = str(chave).split(':')
    if p[0] in ('C', 'I') and len(p) == 3: return p[1] in VARIANTES[p[0]] and p[2] in {str(k) for k in VARIANTES[p[0]][p[1]]}      # (a etapa do Dia 310) a variante do molde
    if p[0] in ('C', 'I') and (len(p) != 2 or p[1] not in (MOLDE_COMUM if p[0] == 'C' else MOLDE_INCOMUM)): return False
    return raridade(chave) is not None
def nivel(chave): return NIVEL.get(raridade(chave), -1)
def entra(chave): return ESCADA[raridade(chave)]['entra']
def teto(chave): return ESCADA[raridade(chave)]['teto']


def pares():
    """as 130 cruzadas de duas mães (sem duas tradições: uma tradição por pessoa)"""
    return [(a, b) for i, a in enumerate(CAMINHOS) for b in CAMINHOS[i + 1:] if not (a in TRADICOES and b in TRADICOES)]


def trios():
    """os 598 trios (no máximo uma tradição)"""
    out = []
    for i, a in enumerate(CAMINHOS):
        for j in range(i + 1, len(CAMINHOS)):
            for k in range(j + 1, len(CAMINHOS)):
                t = (a, CAMINHOS[j], CAMINHOS[k])
                if sum(1 for x in t if x in TRADICOES) <= 1: out.append(t)
    return out


PAR_DO_NUCLEO = {c['par']: k for k, c in NUCLEO.items() if c.get('par')}


def chave_cruzada(maes):
    ms = sorted(maes, key=CAMINHOS.index)
    k = '+'.join(ms)
    return PAR_DO_NUCLEO.get(k) or f"X:{k}"


def _tipo_par(a, b):
    ta, tb = sorted((tipo_caminho(a), tipo_caminho(b)), key=('mao', 'oficio', 'tradicao').index)
    return (ta, tb)


def _forte(maes):
    """a mãe mais forte (a fraqueza da cruzada é a dela): a de luta antes da de ofício, e a de ofício antes da tradição"""
    return sorted(maes, key=lambda c: (('mao', 'oficio', 'tradicao').index(tipo_caminho(c)), CAMINHOS.index(c)))[0]


def _nome_gerado(semente, maes, tipo, usados=None):
    """Nomes.classe: a cruzada leva o agente de uma mãe e a raiz da outra; a de três, um título e duas raízes; sem nome repetido no mundo, famoso, feio, nem começado pela
    palavra de uma classe do núcleo"""
    import nomes
    r = _r(semente, 'nome', tipo, *maes); usados = usados if usados is not None else set()
    for _ in range(60):
        if tipo == 'cruzada':
            a, b = r.sample(list(maes), 2); n = f"o {r.choice(RAIZES[a][0])} {r.choice(RAIZES[b][1])}"
        else:
            a, b = r.sample(list(maes), 2); ra, rb = r.choice(RAIZES[a][1]), r.choice(RAIZES[b][1]); n = f"o {r.choice(TITULOS)} {ra} e {rb.replace('do ', 'do ', 1)}"
        k = _sem_acento(n)
        if k in usados or nomes.famoso(n.split(' ', 1)[1]) or nomes.feio(n.split(' ', 1)[1]) or _palavra(n) in PALAVRAS_NUCLEO: continue
        usados.add(k); return n
    n = f"o {RAIZES[maes[0]][0][0]} {' e '.join(RAIZES[m][1][0] for m in maes[1:])} ({'-'.join(maes)})"; usados.add(_sem_acento(n)); return n


def ficha_cruzada(semente, maes, usados=None):
    """A CRUZADA (Rara, duas mães; Épica, três): uma assinatura da lista de cada mãe (a semente escolhe), a LIGA do tipo do (primeiro) par, a fraqueza da mãe mais forte,
    o fardo da tabela"""
    ms = tuple(sorted(maes, key=CAMINHOS.index)); r = _r(semente, 'cruzada', *ms); tres = len(ms) == 3
    H = []
    for m in ms:
        cands = [h for h in LISTAS[m] if h not in H] or list(LISTAS[m])
        H.append(r.choice(cands))
    H = list(dict.fromkeys(H))
    liga = LIGAS[_tipo_par(ms[0], ms[1])][r.randrange(2)][0]
    num = {m: 4 for m in ms}
    if tres: num[r.choice(ms)] = 6
    rar = 'Épica' if tres else 'Rara'
    fam = set(PROPRIAS[liga].get('fam') or ())
    for h in H: fam |= set(HAB_FAMILIAS.get(h, ()))
    for m in ms:
        for x in (FAMILIAS[CAMINHOS.index(m) % len(FAMILIAS)], FAMILIAS[(CAMINHOS.index(m) + 3) % len(FAMILIAS)]):
            if len(fam) < ESCADA[rar]['fam']: fam.add(x)
    return dict(nome=_nome_gerado(semente, ms, 'tres' if tres else 'cruzada', usados), rar=rar, maes=ms, num=[num],
                feito=('mundo', 'o feito do mundo das três mães (o que vira notícia com ele)') if tres else ('prova', 'cruzada'),
                H=tuple(H), P=(liga,), ps=(), fraqueza=FRAQUEZA_CAMINHO[_forte(ms)], voto=None, fardo=FARDOS[r.randrange(len(FARDOS))], campo='d',
                fam=tuple(sorted(fam, key=FAMILIAS.index)), par='+'.join(ms) if not tres else None, teto={}, secreta=False, torto=None, gerada='tres' if tres else 'cruzada', liga=liga)


def ficha_molde(c):
    """o MOLDE DE COMUM (as 7 que não estão no núcleo: haste, peso, tiro, alquimia, arcano, verde, pacto): a primeira habilidade da lista da mãe e duas passivas do caminho"""
    h = LISTAS[c][0]; ps = PASSIVAS_CAMINHO[c]
    fam = tuple(HAB_FAMILIAS.get(h, ())[:1]) or tuple(PASSIVAS[ps[0]].get('fam') or ()) or (FAMILIAS[CAMINHOS.index(c) % len(FAMILIAS)],)
    return dict(nome=f"o {RAIZES[c][0][0]}", rar='Comum', maes=(c,), num=[{c if c not in MAOS else c: 2}], feito=(V, ((f'bancada:{c}', 50), ('lutas', 5) if c in MAOS else ('obras', 20))),
                H=(h,), P=(), ps=ps, fraqueza=FRAQUEZA_CAMINHO[c], voto=None, fardo=None, campo='d', fam=fam, par=None, teto={}, secreta=False, torto=None, gerada='molde')


MOLDE_COMUM = [c for c in CAMINHOS if not any(n['rar'] == 'Comum' and c in n['maes'] for n in NUCLEO.values())]
# O MOLDE DE INCOMUM ("1 ou 2 por caminho, 8 à mão": os caminhos sem Incomum à mão; as mãos de arma já têm o Anteparo): duas habilidades da lista da mãe e uma passiva do
# caminho; a chave do feito, o exame do ofício diante de quem tem a mão de Mestre (LEITURA da construção: o 8.7 não lista o molde de Incomum; a CL9 pede a Incomum em todo caminho)
EXAME_MOLDE = dict(couro=('Percepção', 24), coleta=('Vigor', 24), manha=('Agilidade', 24), arcano=('Inteligência', 24), fé=('Sabedoria', 24), verde=('Sabedoria', 24), pacto=('Vontade', 24))
MOLDE_INCOMUM = [c for c in CAMINHOS if c not in MAOS and not any(n['rar'] == 'Incomum' and c in n['maes'] for n in NUCLEO.values())]
for _c0 in MOLDE_INCOMUM: EXAMES[f'oficio_{_c0}'] = dict(diz=f'o ofício ({_c0}) diante de quem tem a mão de Mestre', teste=EXAME_MOLDE[_c0])


def ficha_molde_incomum(c):
    hs = tuple(LISTAS[c][:2]) if len(LISTAS[c]) > 1 else (LISTAS[c][0], 'teima'); ps = (PASSIVAS_CAMINHO[c][1],)
    fam = set(PASSIVAS[ps[0]].get('fam') or ())
    for h in hs: fam |= set(HAB_FAMILIAS.get(h, ()))
    for x in (FAMILIAS[CAMINHOS.index(c) % len(FAMILIAS)], FAMILIAS[(CAMINHOS.index(c) + 3) % len(FAMILIAS)]):
        if len(fam) < 2: fam.add(x)
    return dict(nome=f"o {RAIZES[c][0][1]}", rar='Incomum', maes=(c,), num=[{c: 4}], feito=('exame', f'oficio_{c}'), H=hs, P=(), ps=ps, fraqueza=FRAQUEZA_CAMINHO[c], voto=None,
                fardo=None, campo='d', fam=tuple(sorted(fam, key=FAMILIAS.index)), par=None, teto={}, secreta=False, torto=None, gerada='molde_incomum')


# ---------- (a etapa do Dia 310) AS VARIANTES: "muitas classes diferentes" (o pedido do jogador) ----------
# O molde dava UMA Comum e UMA Incomum por caminho, e a vila inteira saía Guarda-Linha e Tropeiro. A VARIANTE usa os outros agentes do caminho (RAIZES, os nomes já escritos à mão):
# a chave é 'C:caminho:N' ou 'I:caminho:N' (N, o agente), função pura da tabela. Cada uma leva OUTRA habilidade da lista da mãe (a ordem gira com N), as passivas do caminho e a
# fraqueza dele: a mesma régua do molde, nenhum número novo. O trabalho visto pede o DOBRO do da classe base (o personagem vê a base primeiro; a variante é a outra porta).
VARIANTES = {
    'C': {c: (2,) if c in MOLDE_COMUM else (0, 2) if c in MOLDE_INCOMUM else (1, 2) for c in CAMINHOS},      # (o agente 0 é o do molde de Comum; o 1, o do molde de Incomum)
    'I': {c: (1,) if c in MOLDE_COMUM else (0,) for c in CAMINHOS if c not in MOLDE_INCOMUM},
}
VARIANTE_VISTO = 2          # o trabalho visto da variante: tantas vezes o da base


def _visto_base(c):
    """o trabalho visto da Comum de base do caminho (a do núcleo, ou o molde)"""
    n = next((n for n in NUCLEO.values() if n['rar'] == 'Comum' and c in n['maes']), None)
    return (n or ficha_molde(c))['feito'][1]


def ficha_variante(rar, c, k):
    """a VARIANTE k do molde do caminho c ('C': Comum; 'I': Incomum): o nome é o agente k do caminho; a habilidade, a da lista da mãe que a base não leva"""
    ls = LISTAS[c]; ps = PASSIVAS_CAMINHO[c]; gira = lambda n: ls[n % len(ls)]
    if rar == 'C':
        base = next((n['H'][0] for n in NUCLEO.values() if n['rar'] == 'Comum' and c in n['maes']), ls[0]); outras = [h for h in ls if h != base] or list(ls)
        h = outras[VARIANTES['C'][c].index(k) % len(outras)]; f = ficha_molde(c)
        fam = tuple(HAB_FAMILIAS.get(h, ())[:1]) or f['fam']
        return dict(f, nome=f"o {RAIZES[c][0][k]}", H=(h,), ps=(ps[1], ps[0]) if k == 2 else ps, fam=fam, feito=(V, tuple((x, n * VARIANTE_VISTO) for x, n in _visto_base(c))), gerada='variante')
    exame = next((n['feito'][1] for n in NUCLEO.values() if n['rar'] == 'Incomum' and c in n['maes']), 'guardar')      # o exame da Incomum do caminho (a mão de arma, o do capitão)
    f = ficha_molde_incomum(c); hs = tuple(dict.fromkeys((ls[-1], ls[0]))) if len(ls) > 1 else f['H']
    return dict(f, nome=f"o {RAIZES[c][0][k]}", H=hs, feito=('exame', exame), gerada='variante')


def variantes():
    """{chave: ficha} de todas as variantes (a tabela inteira; não depende da semente)"""
    return {f'{r}:{c}:{k}': dict(ficha_variante(r, c, k), chave=f'{r}:{c}:{k}') for r in ('C', 'I') for c in CAMINHOS if c in VARIANTES[r] for k in VARIANTES[r][c]}


def molde_da_lenda(feito):
    for k, m in MOLDES_LENDA.items():
        if re.search(m['re'], feito): return k
    return 'fera'


def ficha_lendaria(semente, de, feito, tipo='lenda'):
    """A LENDÁRIA DA CRÔNICA: "o Legado de [nome], [o do feito]" (o molde pelo feito); o mestre ferreiro deixa o seu Legatário da Bigorna (o núcleo, com o nome do mestre)"""
    if tipo == 'mestre':
        n = dict(NUCLEO['legatario']); n.update(nome=f"o Legatário da Bigorna de {de}", de=de, gerada='legatario', base='legatario'); return n
    mk = molde_da_lenda(feito); m = MOLDES_LENDA[mk]; r = _r(semente, 'lenda', de)
    fam = {m['resiste']} | set(PROPRIAS['golpe_' + mk].get('fam') or ()) | set(HAB_FAMILIAS.get(m['h'], ()))
    for x in FAMILIAS:
        if len(fam) < 5: fam.add(x)
    maes = ('arma',) if m['campo'] == 'batalhar' else (('caça',) if mk == 'fera' else ('forja',) if mk == 'veio' else ('cura',) if mk == 'peste' else ('manha',))
    return dict(nome=f"o Legado de {de}, {m['sufixo']}", rar='Lendária', maes=maes, num=[{maes[0]: 8}], feito=('legado',), H=(m['h'], LISTAS['fio'][r.randrange(3)] if m['campo'] == 'batalhar' else 'teima'),
                P=('golpe_' + mk, 'peca_mao'), ps=('resiste_' + m['resiste'], 'dano_lenda'), fraqueza='o preço de entrada: a mão de arma volta um grau', voto=None, fardo=None,
                campo='duelo' if m['campo'] == 'batalhar' else 'd', fam=tuple(sorted(fam, key=FAMILIAS.index)), par=None, teto={}, secreta=False, torto=None, gerada='lendaria', de=de, molde=mk)


def ficha_unica(chave):
    u = UNICAS_GERADAS[chave]; c = u['caminho']
    return dict(nome=u['nome'], rar='Única', maes=(c,), num=[{c if c not in MAOS else 'arma': UNICA_MAO}], feito=('medida', next((m for m, d in MEDIDAS.items() if d['unica'] == chave), 'serpe')),
                H=tuple(LISTAS[c][:2]), P=u['P'], ps=(), fraqueza='a cobiça: o mundo sabe, e o segundo da medida quer o lugar', voto=None, fardo=FARDOS[5], campo='d',
                fam=tuple(FAMILIAS[:4]), par=None, teto={}, secreta=False, torto=None, gerada='unica')


def ficha_secreta(semente, torto, caminho):
    """A SECRETA GERADA: o feito torto e o caminho de quem fez (o mesmo feito faz uma classe diferente num ferreiro e num sacerdote): a própria do torto, uma assinatura da
    lista do caminho e, pela raridade, mais da lista"""
    t = TORTOS[torto]; rar = t['rar']; r = _r(semente, 'secreta', torto, caminho)
    lista = list(LISTAS[caminho]); r.shuffle(lista); n_h = ESCADA[rar]['assin'] - 1 - (1 if rar == 'Lendária' else 0)
    H = tuple(lista[:max(1, min(len(lista), n_h))]) + (('teima',) if len(lista) < n_h else ())
    fam = set(PROPRIAS.get(t['P'], {}).get('fam') or ())
    for h in H: fam |= set(HAB_FAMILIAS.get(h, ()))
    for x in FAMILIAS:
        if len(fam) < ESCADA[rar]['fam']: fam.add(x)
    return dict(nome=f"{t['nome']} {RAIZES[caminho][1][r.randrange(3)]}", rar=rar, maes=(caminho,), num=[{caminho if caminho not in MAOS else caminho: 2}], feito=('torto', torto),
                H=H, P=(t['P'],), ps=('dano_lenda',) if rar == 'Lendária' else (), fraqueza=FRAQUEZA_CAMINHO[caminho], voto=None, fardo=FARDOS[r.randrange(len(FARDOS))], campo='d',
                fam=tuple(sorted(fam, key=FAMILIAS.index)), par=None, teto={}, secreta=True, torto=torto, gerada='secreta')


def tortos_vale(semente):
    """os 12 feitos tortos que valem neste mundo (a semente tira do banco; o SÓ O MESTRE os mostra)"""
    r = _r(semente, 'tortos'); ks = sorted(TORTOS); r.shuffle(ks)
    return sorted(ks[:TORTOS_POR_MUNDO], key=list(TORTOS).index)


def lendas_da_cronica(cronica):
    """as Lendárias da crônica: uma por lenda morta (o feito dela) e por mestre de peça Única ou Lendária. Devolve [(chave, de, feito, tipo)]"""
    feitos = {}; mortos = []; mestres = []
    for c in cronica or []:
        tg = c.get('tags') or []; tx = c.get('texto') or ''
        if 'lenda' in tg and 'morte' not in tg and 'viva' not in tg:
            nome = re.split(r',| (matou|segurou|desceu|fechou|levou|venceu|quebrou|expulsou|achou|curou) ', tx, maxsplit=1)[0].strip(); feitos[nome] = tx
        elif 'lenda' in tg and 'morte' in tg: mortos.append(tx.split(' morre')[0].strip())
        elif 'peça' in tg and tx.startswith('O mestre ') and ('(Única)' in tx or '(Lendária)' in tx): mestres.append(tx[len('O mestre '):].split(' forja')[0].strip())
    out = []
    for n in mortos:
        if n in feitos: out.append((f"L:{slug(n)}", n, feitos[n], 'lenda'))
    for n in mestres:
        if f"L:{slug(n)}" not in [x[0] for x in out]: out.append((f"L:{slug(n)}", n, '', 'mestre'))
    return out


def gera(semente, chave, cronica=None, usados=None):
    """A FUNÇÃO PURA: a ficha da classe pela semente e pela chave (o núcleo, da tabela; as Lendárias pedem a crônica do mundo). None se não existe neste mundo."""
    if chave in NUCLEO: return dict(NUCLEO[chave], chave=chave)
    p = str(chave).split(':')
    f = _gera(semente, chave, cronica, usados)
    return _com_unica(semente, _variedade(f)) if f is not None and chave not in NUCLEO else f


def _gera(semente, chave, cronica=None, usados=None):
    p = str(chave).split(':')
    if p[0] in ('C', 'I') and len(p) == 3: return dict(ficha_variante(p[0], p[1], int(p[2])), chave=chave) if existe(chave) else None
    if p[0] == 'C' and p[1] in MOLDE_COMUM: return dict(ficha_molde(p[1]), chave=chave)
    if p[0] == 'I' and p[1] in MOLDE_INCOMUM: return dict(ficha_molde_incomum(p[1]), chave=chave)
    if p[0] == 'X':
        ms = p[1].split('+')
        if not all(m in CAMINHOS for m in ms) or len(set(ms)) != len(ms) or sum(1 for m in ms if m in TRADICOES) > 1: return None
        if len(ms) == 2 and chave_cruzada(ms) != chave: return None
        return dict(ficha_cruzada(semente, ms, usados), chave=chave)
    if p[0] == 'U' and chave in UNICAS_GERADAS: return dict(ficha_unica(chave), chave=chave)
    if p[0] == 'S' and len(p) == 3 and p[1] in TORTOS and p[2] in CAMINHOS and 'nucleo' not in TORTOS[p[1]]: return dict(ficha_secreta(semente, p[1], p[2]), chave=chave)
    if p[0] == 'L':
        for k, de, feito, tipo in lendas_da_cronica(cronica):
            if k == chave: return dict(ficha_lendaria(semente, de, feito, tipo), chave=chave)
    return None


def _variedade(f):
    """(8.4: a variedade) a gerada que não chega ao mínimo da raridade ganha o que falta: uma passiva de outro campo (a das mães primeiro) e as famílias de estado na ordem"""
    esc = ESCADA.get(f['rar']) or ESCADA['Comum']
    if len(campos(f)) < esc['campos']:
        cs = campos(f); cands = [x for m in f['maes'] if m in PASSIVAS_CAMINHO for x in PASSIVAS_CAMINHO[m]] + _PASSIVAS_ANTES
        x = next((x for x in cands if PASSIVAS[x]['campo'] not in cs and x not in f['ps'] and not x.startswith('resiste_') and x not in ('dano_lenda', 'dano_propria')), None)
        if x: f = dict(f, ps=tuple(f["ps"]) + (U.APELIDO.get(x, x),))
    fs = set(familias(f))
    for x in FAMILIAS:
        if len(fs) >= esc['fam']: break
        fs.add(x)
    return dict(f, fam=tuple(sorted(set(f.get('fam') or ()) | fs, key=FAMILIAS.index)))


def _com_unica(semente, f):
    """a gerada com as próprias e as passivas do catálogo das únicas (o sorteio, o nome e as assinaturas dela ficam como sempre foram)"""
    P, ps = proprias_de(f['chave'] if f.get('base') is None else f['base'], semente, f['P'], f['ps'], f.get('molde'))
    return _variedade(dict(f, P=P, ps=ps))


def catalogo(semente, cronica=None):
    """todas as classes deste mundo (perto de mil), com os nomes sem repetir: {chave: ficha}. Calculado na hora, nunca gravado"""
    usados = {_sem_acento(c['nome']) for c in NUCLEO.values()}; out = {k: dict(c, chave=k) for k, c in NUCLEO.items()}
    for c in MOLDE_COMUM: f = ficha_molde(c); usados.add(_sem_acento(f['nome'])); out[f'C:{c}'] = dict(f, chave=f'C:{c}')
    for c in MOLDE_INCOMUM: f = ficha_molde_incomum(c); usados.add(_sem_acento(f['nome'])); out[f'I:{c}'] = dict(f, chave=f'I:{c}')
    for k, f in variantes().items(): usados.add(_sem_acento(f['nome'])); out[k] = f      # (a etapa do Dia 310)
    for a, b in pares():
        k = chave_cruzada((a, b))
        if k in NUCLEO: continue
        out[k] = dict(ficha_cruzada(semente, (a, b), usados), chave=k)
    for t in trios(): k = 'X:' + '+'.join(t); out[k] = dict(ficha_cruzada(semente, t, usados), chave=k)
    for k, de, feito, tipo in lendas_da_cronica(cronica): out[k] = dict(ficha_lendaria(semente, de, feito, tipo), chave=k)
    for k in UNICAS_GERADAS: out[k] = dict(ficha_unica(k), chave=k)
    for t in tortos_vale(semente):
        if 'nucleo' in TORTOS[t]: continue
        for c in CAMINHOS: k = f"S:{t}:{c}"; out[k] = dict(ficha_secreta(semente, t, c), chave=k)
    return {k: (f if k in NUCLEO else _com_unica(semente, _variedade(f))) for k, f in out.items()}


# ---------- os números das assinaturas na luta ----------
def num(v, g):
    """o número de uma assinatura no grau g (a tupla por grau, ou o número fixo); a passiva do catálogo tem três: o degrau da classe"""
    return v[max(0, min(len(v) - 1, g))] if isinstance(v, tuple) else v


def assinaturas(f):
    """[(tipo, chave)] de uma ficha, a forte primeiro (H, P, ps)"""
    return [('H', h) for h in f['H']] + [('P', x) for x in f['P']] + [('ps', x) for x in f['ps']]


def nome_assin(t, k):
    if t == 'H':
        import tabelas_habilidades as H
        return H.HABILIDADES[k]['nome']
    return _assin(t, k)['nome']


def faz_assin(t, k):
    if t == 'H':
        import tabelas_habilidades as H
        return H.HABILIDADES[k].get('faz', '')
    return _assin(t, k)['faz']


def campos(f):
    import tabelas_habilidades as H
    cs = []
    for t, k in assinaturas(f):
        c = H.HABILIDADES[k]['campo'] if t == 'H' else _assin(t, k)['campo']
        if c not in cs: cs.append(c)
    return cs


def familias(f):
    fs = set(f.get('fam') or ())
    for t, k in assinaturas(f):
        fs |= set(HAB_FAMILIAS.get(k, ()) if t == 'H' else (_assin(t, k).get('fam') or ()))
    return [x for x in FAMILIAS if x in fs]


def dano_fixo(f, g=5):
    """o dano fixo (TÉCNICA) da classe no grau g das próprias e com as passivas cheias: o que a CL3 confere contra o teto da raridade"""
    d = 0.0
    for t, k in assinaturas(f):
        if t == 'H': continue
        L = (_assin(t, k).get('luta') or {})
        if 'dano' in L: d += num(L['dano'], g)
    return round(d, 4)


# ---------- a MISSÃO OCULTA selada (função pura) ----------
def missao_de(semente, pid, papel):
    """o pedido de confiança selado desta pessoa: {tipo, prazo, dureza, paga, segredo (bool)}"""
    r = _r(semente, 'missao', pid); tipos = MISSAO_DO_PAPEL.get(papel or '', MISSAO_PADRAO)
    t = r.choice(tipos); d = MISSAO_TIPOS[t]
    return dict(tipo=t, prazo=d['prazo'], dureza=d['dureza'], paga=MISSAO_PAGA[d['dureza']], segredo=r.random() < MISSAO_SEGREDO, n=r.randint(2, 4), cat=r.choice((1, 1, 2)), sorte=r.random())


def segredo_de(semente, lugar):
    """o segredo selado de um lugar (ou None): 1 em 5 lugares; o caminho do feito e a Épica cuja chave segredo ele guarda"""
    r = _r(semente, 'segredo_lugar', lugar)
    if r.randrange(SEGREDO_LUGAR['parte']): return None
    c = r.choice(CAMINHOS)
    return dict(caminho=c, o_que=r.choice(('a oficina velha', 'o túmulo de um mestre', 'o caderno escondido', 'a pedra escrita')))
