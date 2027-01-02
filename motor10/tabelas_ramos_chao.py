#!/usr/bin/env python3
"""tabelas_ramos_chao.py — (variedade, área 10, 2ª leva) os lados dos pares prova, chao e leito. O par presa (Flecha Só, Batida) está em tabelas_ramos_presa.py."""

FEITOS = ('propria_pele', 'pele_alheia', 'estaca', 'raiz', 'todo_leito', 'leito_contado')

TELA = {   # lado: (abre, fecha, deve, remate) — o que o código faz, e mais nada
 'propria_pele': ('`ramos.py prova MATÉRIA` (1 bloco, 1 unidade sua) ou `ramos.py prova IID` (uma peça sua, sem gastar unidade): prova em si, e a página abre inteira (o que é, o jeito, o que cobra). +2 de cansaço; 1 em 8 de ferida grave (com 1 remédio na carga, ele é gasto e a ferida sai leve)',
                  'não vende nem dá peça de matéria que ainda não provou', 'a cada 28 dias, provar uma matéria que ainda tem "?" (se você não levar nenhuma, o dever pula)', 'o corpo aprendeu: provar cansa só 1 e a ferida grave cai para 1 em 16'),
 'pele_alheia': ('`ramos.py prova MATÉRIA em PESSOA` (1 bloco, 1 unidade): alguém adulto que está com você prova (você paga 5 de prata, ou gosta muito de você), e a página abre inteira sem nada no seu corpo. 1 em 6, quem provou fica com ferida grave',
                 'quem provou por você, e quem viu, não aceita mais nada da sua mão (venda, presente, encomenda)', 'se quem provou ficou ferido: vá até ele e `ramos.py cumpre` (2 blocos)',
                 '`ramos.py prova MATÉRIA casa`: alguém do lugar onde você mora prova por 8 de prata, sem você lá, uma vez a cada 14 dias'),
 'estaca': ('`ramos.py estaca finca ERMO` (ermo sem povoado, 1 bloco e a ida): é seu um ermo. Havendo gente de um povoado vizinho, a cada 7 dias 1 unidade do que há ali vai para o seu monte; a ronda já o traz para a carga (antes dela, `ramos.py estaca recolhe`)',
            'não se tira matéria Rara ou maior de outro ermo, nem por mão de coletor seu', 'a cada 28 dias, `ramos.py estaca ronda` (2 blocos, mais a ida se for do povoado vizinho); sem ronda (ou `cumpre` no ermo) em 35 dias a estaca é arrancada e o monte se perde',
            'o monte cresce 2 unidades por vez'),
 'raiz': ('`ramos.py raiz finca ERMO` (ermo sem povoado, 1 bloco e a ida): ali nenhum bicho aparece sem ser procurado nem ataca primeiro você e os seus, enquanto no dia não se tirar dali mais de 1 unidade ou 1 bicho. `ramos.py raiz pergunta PESSOA` (1 vez em 28 dias): onde ela está, se a até 3 estradas do ermo. A raiz não muda antes de 91 dias',
          'não se tira dali o que vive (erva, madeira), nem por mão de coletor seu', 'quando uma guerra, um bando ou uma horda chegar ao ermo ou a 1 estrada dele, `ramos.py raiz guarda` (2 blocos, mais a ida) em 14 dias', 'a mesma paz vale em todo ermo a até 2 estradas do seu'),
 'todo_leito': ('luta: enquanto não bateu e está de mãos vazias, gente que pensa escolhe outro alvo se houver. Ordem `recolher NOME` (caído colado, de qualquer lado): ele fica estável, e o inimigo recolhido lembra', 'golpe seu não mata: quem você derruba fica caído e vivo',
                'se alguém ferido de onde você mora precisar: vá até ele e `ramos.py cumpre` (1 bloco)', 'uma vez por luta, o caído do seu lado que você recolhe levanta com 1 de PV'),
 'leito_contado': ('`ramos.py leito PESSOA` (ferida, aqui): um doente por vez. Cada dia no mesmo lugar, as feridas dele ganham 1 dia a mais de repouso e não fecham tortas', 'com o leito ocupado, não trata mais ninguém',
                   'nunca deixar o doente antes de sarar ou morrer (duas noites longe, ou `ramos.py leito solta`)', '`ramos.py leito passa DE PARA` (1 bloco, uma vez a cada 28 dias): a ferida grave de um passa a outro que aceite'),
}

# o texto do desenho que a tela e o Mestre leem em TR.LADOS (dever, o que abre, o que fecha): só o que o código faz
AJUSTE = {k: dict(abre=v[0], fecha=v[1], o=v[2], remate=v[3]) for k, v in TELA.items()}

# o que já foi feito (§5): só as linhas que mudaram de jeito; o resto, os deveres, os inimigos e as traições são os de tabelas_ramos_mundo
# o segundo passo do inimigo da Estaca: o texto do desenho dizia que ele arranca a estaca; o código só faz a boca
RESPOSTA = {'estaca': ('boca', '{q} diz a quem ouve que você abandonou a terra da sua estaca')}

# os botões
PAGA_PROVA = 5; PAGA_CASA = 8
RISCO = {False: 8, True: 16}; CANSA = {False: 2, True: 1}; RISCO_OUTRO = 6
ESTACA_DIAS = 7; ESTACA_ARRANCA = 35; ESTACA_QUANTO = {False: 1, True: 2}
RAIZ_PERGUNTA = 28; RAIZ_LONGE = 2
VIVO_NO_ERMO = ('erva', 'madeira')
PASSA_DIAS = 28
