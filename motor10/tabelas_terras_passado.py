"""tabelas_terras_passado.py — MOTOR 10, A ETAPA DA VARIEDADE: AS OITO MASMORRAS COM PASSADO E A FOLHA (área 13, §7 e §8; a regra mora em terras_passado.py; o que só o Mestre sabe, em tabelas_segredo.py).

AS CINCO PERGUNTAS (DESENHO §0)
  1. O que faz o jogador FAZER de diferente?  Descer com quem lê, e não só com quem bate; parar numa sala vazia; copiar e levar a alguém na vila; escolher por qual porta se entra; acabar com uma masmorra
     sem matar o que mora nela; pensar no que deixa de fora do mapa.
  2. O que ele não sabe, e descobre?  O que houve ali (a tela nunca diz se ele acertou), as outras portas (nem o "?" delas aparece), os outros fins, o que duas folhas dizem juntas.
  3. Qual o defeito, e qual a resposta?  Ler gasta lance e luz; quem completa a cópia passa a saber; a história errada contada em praça volta como mentira; a porta sabida por outros deixa entrar rival e
     sair vagante (guardar, tapar); a folha vaza (na carga não; em casa, pouco; com outro, mais). Quem não lê nada resolve a masmorra como sempre: limpando.
  4. Com o que combina, e com o que briga?  O olho dos sete ofícios, o segredo `anota` e o afeto (14), os chefes que se curam (3), o Posto, o Passo e o Casal (§3), as frentes e as missões, a Picada (não soma).
  5. Quem mais quer?  O rival que limpa primeiro e pisa a marca, a casa que não quer a história na rua, quem compra a folha, quem vem agradecer ou cobrar.
"""

OLHO = {   # quem lê: qualquer um dos três basta. maestria = grau no ofício; papel e povo da pessoa
    'forja': dict(maestria=('forja', 2), papel=('ferreiro', 'aprendiz'), povo=('anão',), le='metal, cravo, tranca, ferramenta', quem='quem entende de ferro'),
    'pedra': dict(maestria=('coleta', 3), papel=('mineiro',), povo=('anão',), le='obra, desabamento, água', quem='quem entende de pedra'),
    'osso':  dict(maestria=('cura', 2), papel=('curandeiro', 'benzedeira', 'bruxa', 'druida'), povo=(), le='como morreu, com que idade, se foi depressa', quem='quem entende de osso'),
    'letra': dict(maestria=('arcano', 2), papel=('escriba', 'mago', 'sacerdote', 'ancião', 'nobre'), povo=(), le='escrita velha, brasão, livro de conta', quem='quem lê letra velha'),
    'fé':    dict(maestria=('fé', 2), papel=('sacerdote', 'benzedeira'), povo=(), le='rito, e o que está errado num rito', quem='quem conhece o rito'),
    'caça':  dict(maestria=('caça', 2), papel=('caçador', 'druida'), povo=('orc', 'meio-orc', 'goblin'), le='rasto, hábito, fogo velho', quem='quem lê rasto'),
    'manha': dict(maestria=('manha', 2), papel=('ladino',), povo=('pequenino',), le='porta falsa, esconderijo, fechadura forçada', quem='quem conhece esconderijo'),
}
SENTIDO = {   # a linha de graça, ao entrar na sala com luz: só o que o olho de qualquer um percebe
    'forja': 'há ferro ali que alguém bateu com intenção', 'pedra': 'a pedra desta sala não está gasta por igual', 'osso': 'os ossos daqui não caíram: foram postos', 'letra': 'há letra na parede',
    'fé': 'o rito desta parede tem um lugar onde a mão hesita', 'caça': 'o chão guarda pegada velha', 'manha': 'uma destas paredes é mais nova que as outras'}
ESCURO = 'Há riscos na parede; no escuro não se lê.'

PUBLICO = {   # o que se diz (a tela mostra antes do "?"); a pergunta; marcas, bocas e fins só para o programador e para a prova: a tela nunca diz quantos há
    'cripta_dos_miraves': dict(curto='Cripta dos Miraves', diz='selada depois da peste', pergunta='o que houve na cripta para a selarem?', marcas=4, bocas=3, fins=3),
    'cripta_dos_vericor': dict(curto='Cripta dos Vericor', diz='selada depois da peste, há seis séculos', pergunta='quem está nos jazigos, e por que todos juntos?', marcas=5, bocas=2, fins=4),
    'mina_da_nevoa': dict(curto='Mina da Névoa', diz='o fundo desabou e o que morava embaixo subiu', pergunta='o que se ouviu depois do desabamento?', marcas=5, bocas=3, fins=4),
    'ruinas_da_garca': dict(curto='Ruínas da Garça', diz='Vale da Bruma, saqueado numa noite', pergunta='por onde entraram?', marcas=5, bocas=3, fins=4),
    'ruinas_do_urso': dict(curto='Ruínas do Urso', diz='Várzea Larga, saqueada na guerra da Ponte', pergunta='que guerra foi essa?', marcas=5, bocas=2, fins=3),
    'toca_do_sal': dict(curto='Toca do Sal', diz='uma atalaia, até a guarda deixar de subir', pergunta='o que a guarda vigiava?', marcas=4, bocas=2, fins=3),
    'toca_do_touro': dict(curto='Toca do Touro', diz='uma atalaia tomada', pergunta='o que foi feito da guarda?', marcas=4, bocas=2, fins=3),
    'covil_dos_sinos': dict(curto='Covil dos Sinos', diz='ninguém diz o nome do que dorme lá', pergunta='quem já entrou e saiu?', marcas=3, bocas=2, fins=0),
}
ABRE = {'covil_dos_sinos': 2}; ABRE_COM = 3      # quantas marcas abrem a pergunta (a meia vale 0,5)
MEIA = 0.5
LANCE_LE, LANCE_COPIA = 1, 1
COMPLETA = dict(afeto=40, prata=6, blocos=1)      # quem completa a cópia num povoado: de graça para o amigo
CONTA = dict(certo=3, errado=1, cai=-6, semana=1 / 8, desdiz=-1, vem=(5, 15), blocos=1, repetiram=2)      # a história contada em praça

# ---------- as bocas ----------
PISA = 2               # o rival que desce pisa uma marca por lida, no máximo estas por masmorra: sempre sobra com que abrir a pergunta
BOCA = dict(cat=2, rival=.10, vagante=.05, tapa=dict(blocos=1, bens=(('pedra', 4), ('madeira:1', 1))))      # achar: como passagem escondida; boca sabida por outros, por semana

# ---------- os fins ----------
FORMA_FIM = dict(nome='', sala=0, onde=None, pede={}, custo={}, lances=0, faz=[], volta=[], acaba=0, chefe=None, rival=0)      # rival=1: o fim morre se um rival limpar primeiro
PEDE = ('marcas', 'certo', 'gente', 'coisa', 'pagina', 'hora', 'vivo', 'nome', 'fim', 'fama')
VERBO = ('limpa', 'frente', 'bem', 'rastro', 'vagantes', 'bichos', 'perigo', 'produz', 'pop', 'fama', 'lembra', 'boca', 'soterra', 'dorme', 'abrigo', 'noticia', 'pagina', 'porta')
FICA = 40              # o afeto de quem aceita ficar

PORTAS = {   # quem vem à porta por causa disto (os que um fim traz estão em tabelas_segredo): assunto → (o que pede, {letra: (o que se responde, verbos)}, o padrão). {q}: quem veio. A última letra, sempre, é deixar passar
    'historia': ('ouvir da sua boca o que houve em {m}', dict(a=('contar tudo, até onde sabe', [('fama', 1), ('lembra', '{q}', 2)]), b=('dizer que não se mete nisso', [('lembra', '{q}', -1)]))),
    'mapa':     ('uma folha com o caminho e o que há em {m}', dict(a=('prometer a folha', [('papel', 1), ('lembra', '{q}', 2), ('lembra', '{r}', -2)]), b=('dizer que não faz mapa de lá', [('lembra', '{q}', -1), ('lembra', '{r}', 2)]))),
}
PORTA_PRAZO = 14; PASSA = ('z', 'deixar passar')

# ---------- o risco na parede ----------
RISCO = dict(letras=60, sala=3, lances=1, mais=.05, engana=.5)

# ---------- a ordem escrita no barro ----------
BARRO = dict(especie='golem-de-barro', passa=1, muda=2)

# ---------- a folha ----------
TRACO = {   # o que se põe no papel: para que serve a quem leva a folha · o que acontece se ela vazar
    'caminho': dict(vale='1 bloco a menos na ida, no mínimo 1; não soma com a Picada', vaza='bando passa a usar o trecho'),
    'boca':    dict(vale='descer por ela sem ter ido lá', vaza='há quem desça por ali antes de você'),
    'veio':    dict(vale='quem você mandar colher acha o veio', vaza='alguém cava antes'),
    'perigo':  dict(vale='na primeira descida, o que mora ali não surpreende quem leva a folha', vaza='nada: avisar os outros é de graça'),
    'abrigo':  dict(vale='acampar ali corta pela metade o encontro da noite', vaza='alguém já está dormindo lá, 1 noite em 4'),
    'gente':   dict(vale='nada para você: quem mora ali escondido passa a existir no papel', vaza='em 20 a 40 dias, alguém vai cobrar'),
    'duvida':  dict(nome='dúvida', vale='o que não fechou: só serve para cruzar com outra folha', vaza='nada'),
}
PERGUNTA = ('gente', 'veio', 'boca')      # o que a tela pergunta, uma vez, antes de ir ao papel
VAZA = dict(carga=0.0, casa=.01, pessoa=.04, mostrada=.05, vendida=1.0)      # por semana; `mostrada`: uma vez, por taverna onde a abriu
PAPEL = dict(max=10, preco=2, quem=('escriba', 'taverneiro', 'sacerdote', 'mago'), blocos=1)
VENDE = dict(traco=4, alto=12, altos=('veio', 'boca'), quem=('mercador', 'escriba', 'mestre de guilda'))
CALAR = -3             # o afeto de quem recebe folha com buraco e não ouve por quê
CRUZA_ESPERA = 7
FALSO = dict(morre=1 / 6, ve=.5)
BANDO_EM = 20; COBRA_EM = (20, 40)
ABRIGO = .5; ABRIGO_VAZOU = .25
