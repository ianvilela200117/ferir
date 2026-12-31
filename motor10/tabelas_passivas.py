"""tabelas_passivas.py — MOTOR 10, A ETAPA DA VARIEDADE, área 9 (parte 1): AS HABILIDADES PASSIVAS (o desenho: projeto/etapa_variedade/areas/09_passivas.md; a regra: regras/09_passivas.md).
Os dez combinados que rendem estão em tabelas_passivas_renda.py. Sem import de módulo do jogo: a árvore lê daqui.

As cinco perguntas (DESENHO 0):
  1. Faz de diferente? Escolhe onde dorme, a quem deixa dever, se tira o último pedaço, se poupa, se forja sempre a mesma peça, até que fundura manda cavar.
  2. Quando é ruim? Toda linha tem `custa`, que vale todo dia e não só na luta.
  3. Quem mais quer? O campo `quer`; e a gente do mundo tem as mesmas (passivas.da_gente).
  4. Combina e briga? A essência de cada uma com as peças vestidas; poupar contra matar; as portas; os braços dados.
  5. Que história conta? Cada uma nasce de um dia que se pode contar.
"""

# ---------- a vaga própria ----------
def vagas_passivas(n):
    n = int(n or 1); return min(12, 3 + min(n, 150) // 25 + max(0, n - 150) // 50)


RENDE_K = ('banco', 'punho', 'parte', 'fica', 'pe_fogo', 'bigorna_rua', 'cadeira', 'ouvido', 'meia', 'corvo')
NOME_RENDE = dict(banco='o Banco do Aprendiz', punho='o Punho Espalhado', parte='a Parte da Marca', fica='a Peça que Fica', pe_fogo='o Sono ao Pé do Fogo', bigorna_rua='a Bigorna Emprestada',
                  cadeira='a Cadeira na Taverna', ouvido='o Ouvido na Porta', meia='a Meia do Veio', corvo='o Corvo da Cumeeira')


def ocupam(p):
    """quantas vagas as de regra e os combinados desta pessoa ocupam (as da vida não ocupam)"""
    m = (p or {}).get('marca') or {}; reg = (m.get('passivas') or {}).get('regra') or {}; r = m.get('renda') or {}
    return sum(1 for v in reg.values() if v) + sum(1 for k in RENDE_K if isinstance(r.get(k), dict))


# ---------- as 14 que mudam uma regra ----------
ESSENCIA = dict(ferro_pai='sangue', ferro_primeiro='terra', barganha_chao='sorte', dor_depois='tempo', um_por_vez='espinho', suor_reza='sal', erro_guardado='mente', sonho_ferro='luz', troca_palma='elo',
                fiel_balanca='peso', deixa_um='vida', lei_fogo='fogo', sai_chuva='água')
UM_POR_VEZ = (2, 2 / 3)      # do 2º inimigo de perto que o acerta na rodada em diante, entra um terço a menos (medido: o "3º, pela metade" do desenho quase nunca agia)
PRIMEIRO = 2 / 3      # o primeiro golpe lembrado (cicatriz, voto): um terço a menos, uma vez por luta entre os dois (medido: pela metade e separados, +10)
QUEDA = ('ferro_primeiro', 'ferro_pai', 'barganha_chao')      # uma das três por luta, nesta ordem
AGUENTA = ('um_por_vez', 'dor_depois', 'ferro_primeiro', 'cicatriz', 'voto_velho', 'mao_brasa')      # os jeitos de aguentar: um só age por luta (o teto de +10 por pessoa)
DOR_FERIDAS = 2      # a Dor que Vem Depois segura só as duas primeiras feridas LEVES da luta (medido em 1600 pares: sem limite, +8; assim, +3)

# ganha: porta -> dict. mestre: quem ensina (papel), a mão mínima (oficio, n), os blocos e o preço dito. feito: a frase do que tem de acontecer. quase / come: idem
def _r(nome, momento, era, faz, custa, anula, sinal, quer, ganha, grupo=None):
    return dict(nome=nome, momento=momento, era=era, faz=faz, custa=custa, anula=anula, sinal=sinal, quer=quer, ganha=ganha, grupo=grupo)


def _m(papel, blocos, preco, mao=None): return dict(papel=tuple(papel), blocos=blocos, preco=preco, mao=mao)


REGRA = {
 'ferro_pai': _r('O Ferro não Mata o Pai', 'na luta', 'a arma mata quem for', 'golpe de arma que você forjou nunca o mata: a zero de PV você cai firme, e continua caído (o sangue e o fogo que ele deixa correm como sempre)',
    'vale ao contrário: golpe seu não mata quem veste armadura da sua mão; cai firme, e volta', 'largar a arma e bater com outra; matar depois, preso', 'a espada treme na mão de quem o ataca',
    'o rival, que compra peça sua só para lhe negar a arma', dict(feito='ser ferido por uma peça sua e viver'), 'queda'),
 'ferro_primeiro': _r('O Ferro vai Primeiro', 'na luta', 'quem chega a zero cai', 'o golpe de arma que o derrubaria parte uma peça que você veste (Incomum ou melhor, com metade da durabilidade, da sua mão ou feita para você): você vai ao chão, com 1 PV. É o salvamento do dia',
    'a peça acaba e não se conserta: só se funde', 'feitiço, sangue, veneno e fogo não param no ferro; gastar o aço antes', 'a veste dele tem uma costela a mais, de remendo',
    'o nobre medroso, que paga dobrado pela veste', dict(quase='cair vestindo peça sua e acordar', mestre=_m(('ferreiro',), 8, 'quebrar diante dele a sua melhor peça vestível', ('forja', 6))), 'queda'),
 'barganha_chao': _r('A Barganha no Chão', 'na luta', 'três falhas, ou o golpe que passa da metade, e morreu', 'você não morre: fica caído e firme, e perde outra coisa para sempre, à escolha entre três',
    'o que se perde; cada coisa só se perde uma vez, uma barganha por ano, e sem três que restem morre-se', 'golpe em quem já está caído; fogo que consome; morrer fora de luta', 'falta-lhe um pedaço, e ele não conta como foi',
    'quem está morrendo, e pergunta como', dict(quase='duas falhas no chão e levantar'), 'queda'),
 'dor_depois': _r('A Dor Vem Depois', 'na luta', 'a ferida aberta pesa na hora', 'as duas primeiras feridas leves abertas nesta luta não pesam nem derrubam até o fim dela (o sangue corre como sempre; a grave pesa na hora)',
    'acabada a luta, abrem todas, e a leve abre grave; se cair, abrem ali', 'alongar a luta: o sangue não espera', 'ri quando apanha, e depois some por uma semana',
    'o capitão que manda o homem de volta à linha', dict(feito='vencer com duas feridas abertas', mestre=_m(('guarda', 'capitão', 'aventureiro'), 6, 'uma ferida leve'))),
 'um_por_vez': _r('Um de Cada Vez', 'na luta', 'quantos couberem batem', 'se não saiu do lugar desde o turno passado, do segundo inimigo de perto que o acerta na rodada em diante o golpe entra um terço a menos',
    'o que não coube procura outro: o aliado colado em você leva o terço cortado', 'tiro, bicho grande, quem voa; empurrá-lo', 'escolhe a parede antes da cadeira',
    'quem guarda as costas dos outros', dict(mestre=_m(('guarda', 'capitão'), 6, 'apanhar dos alunos dele: uma ferida leve'))),
 'suor_reza': _r('O Suor que Reza', 'na magia', 'a Mana da fé só volta na prece', 'cada bloco pesado de malho (forja, treino) devolve 2 de Mana, até 6 por dia',
    'o sono e o descanso devolvem metade', 'tirar-lhe o martelo; bloquear a oficina', 'murmura no compasso do martelo',
    'o santuário, que quer ver milagre', dict(mestre=_m(('sacerdote',), 4, 'trabalhar com ele na obra do santuário, de graça'))),
 'erro_guardado': _r('O Erro na Parede', 'na oficina', 'a obra que sai pior do que se queria vende-se por menos', 'a obra sua que saiu abaixo pode ir para a parede (`pendura ITEM`): a próxima do mesmo tipo e categoria, em 91 dias, leva +8 no Processo',
    'a pendurada não rende nada, e enquanto está lá toda obra de outro tipo leva −2; se a segunda também sair torta, 28 dias sem pendurar', 'roubá-la, ou rir dela na praça', 'uma peça torta em lugar de honra',
    'o aprendiz do outro, que vem espiar a parede', dict(mestre=_m(('ferreiro',), 6, 'a sua pior peça, que fica na parede dele', ('forja', 6)))),
 'sonho_ferro': _r('O Ferro no Travesseiro', 'na oficina', 'o desconhecido se testa gastando', '`travesseiro BEM ou ITEM`: 2 blocos de sono, uma vez a cada 7 dias, trazem duas essências: a certa e uma da mesma família',
    'sono ruim: o dia seguinte pesa', 'vazio no corpo; vigia que o acorda', 'dorme de punho fechado',
    'a guilda dos magos, que o quer dormindo na casa dela', dict(come='beber um chá forte de erva rara e passar o dia seguinte com a pena do enjoo')),
 'troca_palma': _r('A Troca na Palma', 'na loja', 'loja sem prata não compra', '`troca ITEM BEM`: a loja paga a peça em bens dela, 15% acima do que daria em prata, e a prata do balcão não importa (uma peça por praça a cada 7 dias)',
    'a praça aprende: por 14 dias aquela loja paga 3 pontos a menos em prata', 'balcão vazio; mercador que lhe quer mal', 'aperta a mão antes de dizer o preço',
    'o mercador sem prata, que passa a procurá-lo', dict(mestre=_m(('mercador', 'barqueiro'), 4, 'carregar o fardo dele'))),
 'fiel_balanca': _r('O Fiel da Balança', 'na fala', 'ajudar um lado custa o outro', '`julga LUGAR a|b`: num nó de três gentes que está na rua, a sua sentença é aceita na hora, sem dado',
    'a sentença vira lei: o mesmo princípio tem de sair igual; contrariou, perde o dom de julgar', 'provar que você tem parte no caso', 'duas pessoas param de falar quando ele senta',
    'o senhor, a quem ele tira o tribunal', dict(feito='acabar um nó de gentes pelo terceiro caminho, pagando do seu')),
 'deixa_um': _r('Deixa Um', 'na mina e no mato', 'veio de Épico para cima não volta', 'o veio em que você deixou a última unidade volta: o Raro em 60 dias, o Épico em 182, o Único em 364, até 2',
    'o último pedaço fica para quem chegar primeiro; tirar o último de qualquer veio perde o dom por um ano', 'cavar o que ele deixou', 'põe uma pedra em cima e vai embora',
    'quem vive de cavar o que os outros deixam', dict(mestre=_m(('druida', 'mineiro'), 4, 'replantar ou escorar com ele'), feito='deixar o último em três veios')),
 'lei_fogo': _r('A Lei do Fogo', 'na estrada', 'bando à noite é assalto', 'acampado, o bando que chega é hóspede se cada um comer (`senta`: 1 de comida por cabeça): até o sol ninguém fere ninguém, e eles contam uma coisa verdadeira da estrada',
    'você também não fere; e eles veem a carga', 'bicho não senta; sem comida para todos, não vale', 'corta o pão antes de perguntar o nome',
    'o bando que usa a lei para chegar perto', dict(mestre=_m(('mercador', 'barqueiro'), 2, 'uma noite de estrada com ele, e a janta é por sua conta: 2 de comida'))),
 'sai_chuva': _r('Sai com a Chuva', 'na estrada', 'tempo ruim é só pior', 'partindo com chuva, neve, vento forte ou neblina, gente nenhuma o encontra na estrada (só se todos os seus também souberem)',
    'o bicho encontra, e vê primeiro; viajando com o tempo ruim, +1 de cansaço por bloco', 'esperá-lo na chegada; o céu limpo', 'olha o céu e se alegra com o que os outros maldizem',
    'o contrabandista', dict(mestre=_m(('ladino', 'barqueiro'), 4, 'andar um trecho debaixo de água'), feito='três viagens inteiras com tempo ruim')),
}

# ---------- as 12 que a vida faz ----------
def _v(nome, essencia, conta, passos, seca, passado, g, custa, se_ve, anula, quer):
    return dict(nome=nome, essencia=essencia, conta=conta, passos=passos, seca=seca, passado=passado, g=g, custa=custa, se_ve=se_ve, anula=anula, quer=quer)


VIDA = {
 'mao_brasa': _v('A Mão de Brasa', 'fogo', 'dia com bloco de forja', (20, 60, 150), 28, 'treino de forja',
    ('o primeiro fogo de cada luta tira dele metade', 'pode meter a mão na obra (`mete OBRA`): +4 no Processo, e uma ferida leve no braço, certa', 'todo fogo, metade; o corpo tem voz'),
    ('gelo morde um quarto a mais nele', 'gelo morde um quarto a mais nele', 'gelo morde um quarto a mais nele'), 'pega a peça quente e só nota pelo cheiro', 'gelo', 'os ferreiros anões reconhecem e respeitam'),
 'ferro_so': _v('A Mão de um Ferro Só', 'mente', 'obra fechada do mesmo tipo', (5, 12, 30), 182, 'as obras no Livro',
    ('nesse tipo, a conta usa a melhor oficina em que você já fez um', 'nesse tipo, +1 no Processo', 'nesse tipo, +2 no Processo; o corpo tem voz'),
    ('os outros tipos: −1 no Processo', 'os outros: −2', 'os outros: −3'), 'dizem "a espada do anão", e não o seu nome', '10 obras seguidas de outros tipos descem um grau', 'o imitador, e o freguês que só quer aquilo'),
 'palavra_vale': _v('A Palavra que Vale', 'elo', 'missão cumprida, encomenda entregue ou fiado pago no prazo', (3, 8, 20), 182, None,
    ('na praça, a loja fia bens a 10% acima do preço (`fia BEM N`), até 60 de prata', 'uma vez por estação, `volto` basta para um bando deixar passar', 'o fiado vai até 120 de prata; o corpo tem voz'),
    ('fiado vencido desce um grau inteiro', 'fiado vencido desce um grau inteiro', 'fiado vencido desce um grau inteiro'), 'ninguém lhe pede para assinar', 'uma falta provada', 'o inimigo, que tenta fazê-lo se atrasar'),
 'cicatriz': _v('A Cicatriz que Avisa', 'sangue', 'ferida que sarou', (2, 6, 14), None, 'as feridas que sararem',
    ('lembra 1 causa: o primeiro golpe dela em cada luta entra um terço a menos', 'lembra 2; bicho de espécie lembrada nunca o pega de surpresa', 'lembra 3; o golpe que o deixaria com mais uma ferida leve na parte marcada não abre; o corpo tem voz'),
    ('contra a causa lembrada, a coragem custa mais', 'contra a causa lembrada, a coragem custa mais; dormir sob chuva ou neve dá +1 de cansaço', 'contra a causa lembrada, a coragem custa mais; dormir sob chuva ou neve dá +1 de cansaço'), 'leva a mão ao lugar antes de o perigo chegar', 'trocar de arma', 'o desafeto que a fez, que quer ver'),
 'mao_matou': _v('A Mão que Acaba', 'gelo', 'gente morta pela mão dele fora de duelo', (3, 10, 25), 364, 'não conta',
    ('aliado que cai e sangue alheio não lhe testam a coragem', 'uma vez por luta, quando derruba alguém, um inimigo colado nele testa a coragem', 'gente que fugiria dele trava onde está; o corpo tem voz'),
    ('o pedido no manso leva −1', 'o pedido no manso leva −2, e a cura da fé rende metade em você', 'o pedido no manso leva −2, e a cura da fé rende metade em você'), 'a mãe puxa a criança para o outro lado da rua', 'sem vida, bicho, e quem não tem nada a perder', 'quem paga por morte'),
 'mao_poupa': _v('A Mão que Solta', 'vida', 'gente rendida ou caída deixada viva', (3, 8, 18), 364, 'não conta',
    ('gente que fugiria dele se rende', 'um dos poupados diz uma verdade antes de ir', 'bando que o conhece perde um homem antes do primeiro golpe; o corpo tem voz'),
    ('sabem que ele poupa: os inimigos têm mais coragem; cada morte pela sua mão tira 1 da conta, e matar um rendido a apaga', 'os inimigos têm mais coragem; cada morte tira 1 da conta, e matar um rendido a apaga', 'os inimigos têm bem mais coragem; cada morte tira 1 da conta, e matar um rendido a apaga'), 'há sempre alguém vivo para contar', 'chefe mais temido que ele', 'o santuário e o preso'),
 'sono_chao': _v('O Sono de Estrada', 'vento', 'noite dormida no chão', (10, 30, 80), 60, 'as viagens feitas',
    ('o chão descansa como cama', 'acampado, ninguém o surpreende', 'uma vez por dia, um bloco de sono vale dois, onde for; o corpo tem voz'),
    ('a cama descansa menos', 'a cama descansa menos; depois de 14 noites sob o mesmo teto, −1 no Processo', 'a cama descansa menos; depois de 14 noites sob o mesmo teto, −1 no Processo'), 'acorda no chão ao lado da cama paga', 'cadeia, cerco, inverno na cidade', 'o tropeiro e o espia'),
 'olho_fundo': _v('O Olho de Mina', 'terra', 'dia com bloco em masmorra, mina ou gruta', (6, 18, 45), 91, 'as descidas',
    ('antes de abrir a sala, sabe se alguma coisa respira nela', 'uma vez por descida, sai por outra boca (`boca`)', 'na descida nada o surpreende; o corpo tem voz'),
    ('de dia, a céu aberto, o tiro sai pior', 'de dia, a céu aberto, o tiro sai pior', 'de dia, a céu aberto, o tiro sai pior'), 'franze a cara ao meio-dia', 'luz; e o que não respira', 'o dono de mina; o ladrão de cripta'),
 'sangue_amargo': _v('O Fel no Sangue', 'veneno', 'dia em que foi envenenado ou bebeu duas poções', (8, 25, 60), 56, 'não conta',
    ('veneno nele dura a metade', 'bicho que o acerta fica envenenado', 'veneno nele dura um turno só; o corpo tem voz'),
    ('poção de cura rende 20% a menos', '35% a menos', '50% a menos'), 'a mosca pousa nele e não levanta', 'fogo; sal', 'o alquimista, que paga pelo sangue'),
 'cheiro_deles': _v('O Cheiro Deles', 'espinho', 'bicho morto da mesma espécie', (6, 15, 40), 91, 'não conta',
    ('bicho sozinho dessa espécie sai do caminho dele', 'o bando dela testa a coragem ao vê-lo', 'a espécie que ele mais caçou nunca o pega de surpresa; o corpo tem voz'),
    ('no bando dela, você é o primeiro alvo; no rastro dela, −4', 'no bando dela, você é o primeiro alvo; no rastro dela, −4', 'no bando dela, você é o primeiro alvo; no rastro dela, −4'), 'os cachorros da rua param de latir', 'banho de sal com três dias sem matar', 'o povoado que o chama'),
 'voto_velho': _v('O Voto Velho', 'sal', 'dia de voto inteiro', (30, 120, 365), None, 'os dias desde o voto',
    ('o feitiço da fé sai sem palavra: calado, ele ainda lança', 'o primeiro golpe de lâmina ou ponta de cada luta entra um terço a menos', 'a coragem dele não se dobra (+1); o corpo tem voz'),
    ('nada além do próprio voto', 'forjar lâmina ou ponta: −2 no Processo', 'forjar lâmina ou ponta: −4 no Processo'), 'o santo da casa dele não tem poeira', 'o que ele não jurou', 'o clérigo e o tentador'),
}
VIDA_SEM_SECA = tuple(k for k, v in VIDA.items() if not v['seca'])

# ---------- as perdas da barganha ----------
PERDAS = {
 'olho': dict(nome='um olho', faz='tiro −4 no acerto e uma reação a menos na primeira rodada, para sempre', se_ve='a pálpebra costurada'),
 'dedos': dict(nome='dois dedos', faz='toda obra pede 1 bloco a mais; não luta com duas armas', se_ve='a mão incompleta no cabo do martelo'),
 'anos': dict(nome='anos de vida', faz='a idade sobe um bom pedaço da vida do povo', se_ve='o cabelo branco de uma noite para a outra'),
 'nome': dict(nome='alguém', faz='esquece por inteiro a pessoa viva que mais lhe quer bem', se_ve='passa por ela na rua'),
 'voz': dict(nome='a voz', faz='o brado chega a metade das casas; o pedido no manso ou no firme leva −4', se_ve='fala sussurrando, e a sala se cala para ouvir'),
 'peca': dict(nome='a melhor peça', faz='a peça de maior categoria que ele leva emudece, em qualquer mão', se_ve='o aço ficou cinzento'),
}

PRINCIPIO = {
 'de quem tem ou de quem precisa': ('o_papel', 'o_muro'), 'quem fez ou quem ensinou': ('a_marca', 'mestre_cego'),
 'o que já está ou o que se quer': ('a_cadeira', 'as_cartas'), 'a verdade ou a paz': ('porta_fechada', 'duas_mesas', 'a_dose', 'o_perdao'),
}

# ---------- as portas dos combinados e o que fecha o quê ----------
PORTAS = {
 'saber': ('a quem você ensina?', 'banco', 'punho'), 'obra': ('de quem é o que você faz?', 'parte', 'fica'), 'casa': ('onde você dorme?', 'pe_fogo', 'bigorna_rua'),
 'rua': ('você é visto?', 'cadeira', 'ouvido'), 'mato': ('do que é de quem você vive?', 'meia', 'corvo'),
}
FECHA = {'nome_calado': ('parte', 'cadeira'), 'ferro_dado': ('parte',), 'fiel_balanca': ('ouvido',), 'deixa_um': ('meia@aperto',), 'sono_chao@2': ('pe_fogo',),
         'ramo:propria_conta': ('barganha_chao',), 'ramo:fogo_so': ('bigorna_rua',)}

NOMES = {**{k: v['nome'] for k, v in REGRA.items()}, **{k: v['nome'] for k, v in VIDA.items()}, **NOME_RENDE}
BEM_ERVA_RARA = 2      # a categoria da erva do chá do sonho
