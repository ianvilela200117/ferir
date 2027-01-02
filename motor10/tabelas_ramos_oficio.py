"""tabelas_ramos_oficio.py — (variedade, área 10, segunda leva) os lados de quem forja e veste: molde (molde_rua, molde_quebrado), letra (condicao, raspa), frio (neve, calor_alheio), pele (pele_inteira, pano_velho).
FEITOS e TELA são juntados por tabelas_ramos; o que o mundo precisa (FEZ, dever, inimigo, traição) entra aqui nas listas da parte 2. """
import tabelas_ramos_mundo as T2

FEITOS = ('molde_rua', 'molde_quebrado', 'condicao', 'raspa', 'neve', 'calor_alheio', 'pele_inteira', 'pano_velho')

# ---------- o texto da tela: o que o código faz, e mais nada ----------
TELA = {   # lado: (abre, fecha, deve, remate)
 'molde_rua': ('`ramos.py molde solta IID` (obra sua Incomum ou maior, arma de forja ou veste de couro, 1 bloco): a cada 28 dias um ferreiro do mundo a até 3 estradas faz a peça dele para a loja pelo seu molde; a cada 3 cópias você fica sabendo de um deles; dois feitos com cópias: +1 de fama',
               'daquele tipo você não faz mais nada acima da Rara; e 1 em 6 dos que o enfrentam com arma conhece o molde (+1 no acerto contra você)', 'quando uma cópia falha na mão de alguém: refazer de graça (`ramos.py molde refaz IID`) ou dizer quem errou (`ramos.py molde diz PESSOA`)',
               '1 em 4 cópias volta melhor que o molde: a sua próxima obra desse tipo leva +2 no Processo'),
 'molde_quebrado': ('toda obra de forja sua Rara ou maior nasce só uma: ninguém a copia, e na luta ninguém lê dela mais que a família',
               'a mesma combinação (tipo, feitio e matéria) Rara ou maior você não faz mais, mesmo se a obra falhar; e o que nasceu só uma não se conserta, nem por você', 'nunca mentir a quem pergunta se há outra igual (`ramos.py molde outra IID PESSOA ha|nao`)',
               '`ramos.py molde quebra IID` (peça de outro, de matéria com nome, 8 blocos): ninguém mais faz aquela combinação'),
 'condicao': ('`ramos.py condicao IID K [PESSOA]` (na forja, 2 blocos; arma sua Incomum ou maior; K: noite, defende, sozinho, casa, nome, nunca): dentro da condição +2 no acerto (Épica ou maior: +1); fora dela a arma é ferro comum, sem essência nem efeito',
              'o que você grava não sai, e peça com condição não recebe encanto', 'nunca entregar a peça sem ler a condição (`ramos.py condicao diz IID PESSOA`)',
              'a condição prende quem leva: um golpe dado fora dela cala a peça para sempre, e você fica sabendo'),
 'raspa': ('`ramos.py raspa IID defeito|encanto|condicao` (na forja ou mesa de runas, 4 blocos × categoria, com teste): tira aquilo da peça. Quem falha não tenta de novo nela por 28 dias',
           'não grava mais nada (nem feitiço, nem runa)', 'quem chega com peça encantada não sai como entrou (o Mestre ou a vida trazem: `ramos.py dever`)',
           '`ramos.py raspa poe IID`: o encanto ou a condição que você tirou (até 7 dias) vai para outra peça. Enquanto o carrega: −1 de Defesa e não raspa outra coisa'),
 'neve': ('`ramos.py neve TIPO CATEGORIA [familia=F]` (no inverno, na forja, 2 blocos para buscar o gelo; Incomum ou Rara): obra sem matéria, com voz de gelo; uma aberta por vez. Ela derrete no 1º dia da primavera, ou depois de 3 golpes de fogo',
          'na primavera e no verão não abre nem anda obra de forja; obra de neve não se vende a ninguém (nem em encomenda ou penhor): só se dá de presente', 'nunca dar obra de neve sem dizer o dia (`ramos.py neve diz IID PESSOA`)',
          '`ramos.py neve guarda IID`: uma por inverno dura um ano a mais'),
 'calor_alheio': ('`ramos.py calor IID para IID` (na forja, 6 blocos, sem dado): a essência de uma peça passa a outra que não tenha segunda voz; a que deu cala para sempre e perde metade da durabilidade máxima',
                  'o prato quente do dia não lhe faz nada', 'quando houver febre a até uma estrada, ir',
                  '`ramos.py calor tira PESSOA`: tira a febre de um doente aqui, uma vez a cada 28 dias; custa 1 ano seu'),
 'pele_inteira': ('a veste de couro que você abre até 7 dias depois de matar um bicho leva a pele dele: a espécie dele escolhe outro antes de quem a veste; os outros bichos escolhem quem a veste',
                  'não corta couro de bicho que não matou há até 7 dias', 'um bicho deixado ir a cada 91 dias (`ramos.py deixa`, numa saída ao ermo)',
                  'no começo da luta, os bichos daquela espécie testam coragem'),
 'pano_velho': ('`ramos.py remendo OBRA IID:EFEITO[,IID:EFEITO]`: até 2 peças quebradas (1/4 ou menos) entram numa armadura em obra, e cada uma dá um efeito que tinha, no lugar de um do sorteio',
                'armadura de couro sua não fecha sem um pedaço velho. Golpe crítico de ponta acha a emenda (proteção −1/4)', 'quando quem fez a peça velha a reconhece, responder (`ramos.py remendo devolve IID` ou `diz PESSOA`)',
                'armadura remendada que quebrar em luta volta com 3 de durabilidade e perde um efeito herdado'),
}

# ---------- a força (a prova mede; botões) ----------
COND_ACERTO = {1: 2, 2: 2}          # dentro da condição, por categoria da arma; da Épica para cima, 1 (medido: 2 dava +7, teto 5)
PELE_PUXA = True

CONDICAO_DIZ = {'noite': 'só de noite (no escuro)', 'defende': 'só se o outro lado golpeou primeiro', 'sozinho': 'só sem nenhum aliado de pé', 'casa': 'só até 1 estrada do lugar gravado',
                'nome': 'só na mão de {n}', 'nunca': 'nunca contra {n}'}

# ---------- o que o mundo precisa (listas da parte 2) ----------
T2.DEVERES.update({'condicao': {'t': 'nunca'}, 'raspa': {'t': 'vem', 'p': 28}, 'neve': {'t': 'nunca'}, 'calor_alheio': {'t': 'vem', 'p': 28},
                   'pele_inteira': {'t': 'cada', 'p': 91}, 'pano_velho': {'t': 'vem', 'p': 28}})
T2.CUMPRE.update({'calor_alheio': ('alvo', 1)})
T2.CUMPRE_COM.update({'molde_rua': 'ramos.py molde refaz IID, ou molde diz PESSOA', 'raspa': 'ramos.py raspa IID O_QUE, na peça de quem pede', 'pele_inteira': 'ramos.py deixa', 'pano_velho': 'ramos.py remendo devolve IID, ou remendo diz PESSOA'})
T2.PAPEIS_INIMIGO.update({
    'preso_na_letra': (('lavrador',), ('aventureiro',)), 'quem_escreveu': (('encantador', 'mago'), ('escriba',)), 'logrado': (('aventureiro', 'guarda'),),
    'dono_do_calor': (('lavrador',), ('aventureiro',)), 'dono_do_chao': (('caçador',), ('nobre', 'senhor')), 'herdeiro_do_pano': (('aventureiro', 'guarda'), ('lavrador',)),
})
T2.PAPEL_PAR['ferreiro'] = tuple(T2.PAPEL_PAR.get('ferreiro', ())) + ('letra', 'frio')
T2.PAPEL_PAR.update({'coureiro': ('pele',), 'caçador': ('pele',)})
T2.TRAI.update({
    'letra': ('gravar o contrário do que leu em voz alta', 'Letra Torta'),
    'frio': ('tirar o calor de uma casa a mando', 'o que Levou o Inverno'),
    'pele': ('vestir gente com pele de cria', 'Pele de Filho'),
})
