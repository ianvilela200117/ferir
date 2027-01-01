"""tabelas_indole.py — MOTOR 10, A ETAPA DA VARIEDADE, ÁREA 11 (a luta): a índole de quem está na frente, o motivo, o plano e quem volta (o desenho: projeto/etapa_variedade/areas/11_luta.md, §5, §6, §8).

AS CINCO PERGUNTAS
  Que coisa nova se faz?  Lê-se quem está na frente: cada um dos três que mandam tem um sinal, uma regra de conduta e um fraco; o bando tem um motivo e às vezes um plano, que se quebra de um jeito próprio; quem sobrou vivo volta de outro jeito.
  Qual é o defeito?       Ler custa uma ação (`medir`); a resposta certa de um é a errada de outro (tapar a saída rende o Pé-Leve e não toca o Olho Branco); quem tem essência oposta cala a índole e pode soltar o que estava preso nela.
  Qual é a resposta?      Cada índole e cada plano têm a sua, escrita na tabela e cumprida no código.
  Quem mais quer?         O inimigo lê o jeito do jogador (o rival aprende a arma que ele usa); o mundo solta, prende e é traído pelos mesmos moldes.
  Que história conta?     A de quem ele deixou vivo.

Os textos em {n} recebem o nome do lutador. Nada aqui é segredo: os literais do Mestre vêm de tabelas_segredo.CENA."""

# nome, essência (o avesso é a oposta), o sinal (o que se vê antes de saber), o fraco
INDOLES = {
    'pe_leve': dict(nome='o Pé-Leve', ess='vento', sinal='{n} olha a saída duas vezes antes de olhar vocês', fraco='cada um que foge abala os outros; sem saída, rende-se'),
    'de_soldo': dict(nome='o de Soldo', ess='sorte', sinal='{n} conta vocês mexendo os lábios', fraco='não morre por ninguém: mude a conta na frente dele'),
    'cao': dict(nome='o Cão de Dono', ess='elo', sinal='{n} anda meio passo à frente do outro, de olho em vocês', fraco='cego para o resto; rendido o dono, larga a arma'),
    'peito': dict(nome='o Peito Aberto', ess='luz', sinal='{n} ajeita a capa e procura o maior de vocês', fraco='vai sozinho no meio'),
    'mao_fria': dict(nome='o Mão-Fria', ess='gelo', sinal='os homens dele se afastam quando {n} passa', fraco='os dele lutam por medo: caído ele, largam a arma'),
    'sem_nada': dict(nome='o Sem-Nada', ess='fome', sinal='{n} está descalço, a costela contando; olha a bolsa', fraco='quer comer, não quer você'),
    'primeira': dict(nome='o da Primeira Vez', ess='silêncio', sinal='{n} segura a arma com as duas mãos, e nenhuma está certa', fraco='ferido uma vez, solta a arma'),
    'couro_velho': dict(nome='o Couro Velho', ess='tempo', sinal='{n} não gasta passo, e bebe água antes de começar', fraco='não persegue e não arrisca'),
    'olho_branco': dict(nome='o Olho Branco', ess='sangue', sinal='{n} sorri quando sangra; tem um risco de cinza na testa', fraco='quem ele agarra leva golpe dos dois lados: saia de perto no fim'),
    'conta_certa': dict(nome='o de Conta Certa', ess='espinho', sinal='{n} não olha para mais ninguém', fraco='quem não é o alvo bate nele como de flanco'),
    'arrastado': dict(nome='o Arrastado', ess='água', sinal='o golpe de {n} passa largo de propósito; ele olha o chefe antes', fraco='não o fira: derrube o chefe primeiro'),
    'segundo': dict(nome='o Segundo', ess='sombra', sinal='{n} fica perto do chefe, de olho no chefe', fraco='não ajuda na hora em que faria falta'),
}
SO_COM_CABO = ('cao', 'segundo', 'arrastado', 'primeira')      # não entram no sorteio do cabo
DO_LADO_DE_CA = ('pe_leve', 'cao', 'peito', 'primeira', 'couro_velho', 'conta_certa')

PESO = {'salteador': dict(pe_leve=3, de_soldo=2, sem_nada=3, arrastado=2, mao_fria=1, segundo=2, primeira=2, couro_velho=1),
        'capanga': dict(de_soldo=4, cao=3, mao_fria=2, segundo=1, couro_velho=2),
        'guarda': dict(cao=4, couro_velho=2, primeira=3, peito=1, pe_leve=1),
        'culto': dict(olho_branco=5, arrastado=3, cao=1),
        'goblin': dict(pe_leve=5, segundo=3, cao=1, mao_fria=1),
        'orc': dict(peito=5, cao=2, couro_velho=2, conta_certa=1),
        'homem-lagarto': dict(couro_velho=3, conta_certa=3, cao=2),
        'aventureiro': dict(peito=2, de_soldo=2, couro_velho=2, cao=1, mao_fria=1)}
# o que o motivo faz no peso
PESO_MOTIVO = {'fome': dict(sem_nada=2, de_soldo=0), 'forcado': dict(arrastado=2), 'fe': dict(olho_branco=2)}

# como ouve cada fala: (ameaça, oferta, insulto, trégua, nome). 2 cede sem dado quando o caso vale agora (antes disso, '+'); '+'/'-' quatro na conta; 'x' sai ao contrário; 'c' 2 se o cabo caiu
RESPONDE = {
    'pe_leve': (2, 0, 0, '+', 0), 'de_soldo': ('-', 2, 0, '+', 0), 'sem_nada': ('x', 2, '-', 0, '+'),
    'cao': ('x', '-', 0, 0, '+'), 'peito': ('x', 'x', 2, '+', '+'), 'mao_fria': ('-', 0, 'x', '-', 0),
    'primeira': (2, '+', '-', 2, 2), 'couro_velho': ('-', 0, '-', 2, '+'), 'olho_branco': ('x', '-', 'x', '-', 0),
    'conta_certa': ('x', '-', '+', '-', '+'), 'arrastado': ('+', '+', '-', 'c', 2), 'segundo': (0, '+', 0, 'c', 0)}
COLUNA = dict(ameaca=0, largar=0, blefe=0, oferta=1, insulto=2, tregua=3, nome=4)

# o jeito de quebrar quando a coragem falha (pe_leve sem saída rende)
QUEBRA = {**{k: 'foge' for k in ('pe_leve', 'de_soldo', 'segundo')}, **{k: 'rende' for k in ('primeira', 'arrastado', 'couro_velho')},
          **{k: 'fica' for k in ('cao', 'conta_certa', 'peito', 'sem_nada', 'mao_fria', 'olho_branco')}}

# um por bando, LIDO do mundo: o que aceita e a verdade que o preso conta
MOTIVOS = {
    'vinganca': dict(nome='vingança', aceita='a verdade sobre a morte', verdade='"Quem me disse onde você estaria sabe o seu nome. Pergunte na feira."'),
    'ordem': dict(nome='ordem de cima', aceita='carta ou nome maior que o do chefe', verdade='"Mandaram. Paga-se depois, num lugar combinado, e não sou eu quem busca."'),
    'fe': dict(nome='fé', aceita='nada', verdade='"Nós nos juntamos onde a vela é acesa de dia."'),
    'forcado': dict(nome='à força', aceita='a segurança de quem ficou preso', verdade='"Um dos meus está amarrado lá atrás. Se eu não volto, ele paga."'),
    'fome': dict(nome='fome', aceita='comida, trabalho, um caminho', verdade='"Tem celeiro cheio e tem quem não abre. A gente não come papel."'),
    'divida': dict(nome='dívida', aceita='o papel quitado ou rasgado', verdade='"Devo um papel. Cada carroça abate uma linha dele."'),
    'terra': dict(nome='a terra deles', aceita='sair dali e não voltar', verdade='"Aqui é nosso. A entrada é por trás, pela pedra."'),
    'soldo': dict(nome='soldo', aceita='prata', verdade='"Pagaram em moeda limpa, contada em dúzias."')}
FRENTE_MOTIVO = (('ordem', ('bando', 'trono', 'guerra', 'cartel')), ('fe', ('culto', 'mortos')), ('fome', ('fome', 'seca')))

# quem: as índoles que sabem o plano (o cabo ou um dos dois); minimo de gente; o sinal; como se quebra (a página)
PLANOS = {
    'roda': dict(nome='a Roda Fechada', quem=('couro_velho', 'cao', 'mao_fria'), minimo=3, lugar='aberto', sinal='dois se afastam para os lados sem pressa', quebra='recue, acerte um tiro em quem dá a volta, ou fique de costas para a parede'),
    'isca': dict(nome='a Isca', quem=('segundo', 'goblin'), minimo=4, sinal='são menos do que se disse; um manca e olha para trás', quebra='não persiga'),
    'mao_que_cura': dict(nome='Primeiro a Mão que Cura', quem=('couro_velho', 'conta_certa'), minimo=2, sinal='o chefe aponta alguém com o queixo', quebra='ponha guarda em quem ele apontou, ou troque quem está em perigo'),
    'cansar': dict(nome='Deixar Cansar', quem=('couro_velho',), minimo=3, sinal='ninguém vem; olham o seu peito subir', quebra='parem também, ou use tiro e feitiço'),
    'tempo': dict(nome='Ganhar Tempo', quem=None, minimo=2, motivo=('ordem', 'fe', 'forcado'), sinal='ninguém vem; olham para trás deles', quebra='rompam já: passem a linha deles, ou firam o chefe a fundo'),
    'levar': dict(nome='Levar e Correr', quem=('sem_nada', 'pe_leve', 'segundo', 'goblin'), minimo=2, sinal='um deles não olha arma nenhuma: olha a bolsa', quebra='cole em quem leva, ou acerte o ladrão a fundo'),
    'ferro_pescoco': dict(nome='Ferro no Pescoço', quem=('mao_fria', 'segundo'), minimo=3, sinal='um deles se chega devagar de quem não luta', quebra='firam quem segura, e ele larga'),
    'chifre': dict(nome='o Chifre', quem=('goblin', 'guarda', 'cao'), minimo=2, sinal='um tem um chifre no peito e nenhuma arma na mão', quebra='derrubem, calem ou empurrem o do chifre antes do toque'),
    'chao': dict(nome='o Chão é Nosso', quem=None, minimo=2, lugar='cena', sinal='pisam sempre nos mesmos lugares', quebra='use a coisa primeiro, ou fique onde eles ficam'),
    'trapo': dict(nome='o Trapo Branco', quem=('mao_fria', 'segundo'), minimo=2, nivel=10, degrau=5, sinal='um se rende cedo demais, com o joelho no ar', quebra='`medir` ou `amarrar` quem se ajoelha, antes de lhe dar as costas'),
}
DE_GOBLIN = ('isca', 'levar', 'chifre')
CHANCE_PLANO = {2: .25, 3: .6}      # sozinho, nunca; 3 ou mais de gente usa a de 3
TRAPO_A_CADA = 12

# o gesto que cabe a cada índole (None: o da arma que leva)
GESTO_DE = dict(couro_velho='hora_certa', mao_fria='hora_certa', conta_certa='hora_certa', cao='guarda_fechada', de_soldo='guarda_fechada', peito=None, segundo=None, olho_branco=None)
GESTO_NIVEL = 8

# quem tem nome tira da alma (área 14): o primeiro que casar
DO_LIMITE = dict(para_tras='cao', costas='peito', joelho='peito', palavra='couro_velho', dormindo='couro_velho', matar='primeira')
DO_MEDO = dict(gostar='mao_fria', sangue='pe_leve', so='pe_leve')
DO_DESEJO = dict(cair='conta_certa', mesa='de_soldo', dever_nada='de_soldo', cargo='segundo', voz_deus='olho_branco')

# ---------- quem volta ----------
VOLTA_ENTRE = 28      # dias, no máximo uma volta fora da estrada
VOLTA_ESPERA = 14     # o solto do rol só volta depois disto
ROL_MAX = 12
DESCALCO_DIAS = 28    # o descalço só volta à estrada depois disto
MUNDO_A_CADA = 91
# nome, as índoles (e o como do rol) que a escolhem
VOLTAS = {
    'estrada': dict(nome='na estrada', quem=('conta_certa', 'peito', 'mao_fria')),
    'mao_de_ferro': dict(nome='a mão de ferro', quem=()),      # quem saiu com ferida grave no braço ou na perna
    'chefia': dict(nome='o novo dono da estrada', quem=('segundo', 'de_soldo')),
    'farda': dict(nome='a farda', quem=('cao', 'couro_velho', 'primeira')),
    'aviso': dict(nome='o aviso de noite', quem=('arrastado', 'primeira')),
    'parente': dict(nome='quem pergunta por ele', quem=()),
    'beira': dict(nome='caído na beira', quem=('sem_nada', 'pe_leve')),
    'preco': dict(nome='o preço', quem=('de_soldo', 'mao_fria')),
}
PRECO_PRATA = 8
MAO_PRATA, MAO_DIAS, ESPERA_DIAS = 8, 91, 56
MAO_LEVE = 4      # o que o mais ágil leva a mais na mão que vai à bolsa
SANGUE_PRATA = 12
FRASES = ('{a} solta um que prendeu, e ouve de volta o que não esperava', '{a} prende um à porta, e a família dele começa a perguntar', '{a} perdoa um, e agora ele anda de farda')
