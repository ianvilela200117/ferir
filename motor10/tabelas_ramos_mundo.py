"""tabelas_ramos_mundo.py — MOTOR 10, ÁREA 10 (OS LADOS), parte 2: o que já foi feito, o dever, o inimigo, a traição e a classe que a rua dá. As linhas cobrem os 37 lados do desenho: cada uma só vale quando o lado
entra em tabelas_ramos.FEITOS. As listas são as do desenho (projeto/etapa_variedade/areas/10_classes.md, §5, §7, §9 e §10).

CONTADORES DO FEZ (marca.ramo_conta, só pelo ramos_mundo.soma_ef; quem os escreve):
  · ramos_mundo: consertos, luta_conserto (ponto conserto) · obra_direta, obra_fora, obra_mesmo_fogo, tipo_igual, sem_repetir (obra.fechou)
    duelo, ganhou_a_vista, saiu_ultimo, vencido_vivo, quebrou_arma, ninguem_de_pe, cobriu, um_golpe (luta) · saiu_da_cela (virada)
  · ramos_chao: colheu_ali, noite_ali, dia_ao_lado, pagina_corpo, outro_provou · ramos_oficio: obra_inverno, veste_sua_caca, veste_refeita, desfez · ramos_presa: saida_junto
  · ramos_rua: promessa_cara, noticia_levada, guardou_estranho, errou_e_viveu, pagou_podia, pagaram, provou_quebra
  · ramos_altar: manha_para (recado e olheiro do manha.py), furto_justo (a virada lê o que a mão tirou), bencao_ali, bencao_na_rua
  · materiais_mundo (ensina): ensinou · magia_mundo (tratar): tratou_inimigo
  · lidos de marca.vistos: v:gravacoes, v:vendas, v:tratamentos"""

# o que já foi feito (§5): lado: (o que a tela diz, as alternativas: basta uma). 'v:X' lê marca.vistos; o resto, marca.ramo_conta
# as alternativas, na ordem da frase, separadas por ' | '. Regra (o conserto 3): todo caminho dito aqui se anda por quem AINDA NÃO é do lado, só com comando do jogo (provas_ramos.py caminhos)
FEZ = {
    'fila': ('5 consertos feitos por você', [('consertos', 5)]),
    'peca_so': ('2 obras de forja seguidas, sem outra aberta e sem dia parado', [('obra_direta', 2)]),
    'aguas': ('3 obras de forja fechadas fora de oficina sua', [('obra_fora', 3)]),
    'fogo_so': ('5 obras seguidas na mesma forja', [('obra_mesmo_fogo', 5)]),
    'molde_rua': ('3 peças do mesmo tipo e matéria | uma liga sua ensinada a outro', [('tipo_igual', 3), ('ensinou', 1)]),
    'molde_quebrado': ('3 obras Rara ou maior sem repetir tipo com a mesma matéria', [('sem_repetir', 3)]),
    'arraial': ('2 dias com luta ao lado de alguém e, no mesmo dia, um conserto seu', [('luta_conserto', 2)]),
    'ferro_partido': ('2 inimigos vencidos por você que ficaram vivos | uma arma alheia quebrada em luta', [('vencido_vivo', 2), ('quebrou_arma', 1)]),
    'condicao': ('3 gravações', [('v:gravacoes', 3)]),
    'raspa': ('3 consertos feitos por você | 5 gravações', [('consertos', 3), ('v:gravacoes', 5)]),
    'neve': ('2 obras de forja fechadas no inverno', [('obra_inverno', 2)]),
    'calor_alheio': ('uma obra fechada com outra peça sua dentro (`oficio.py forjar ... reforca=PEÇA`)', [('desfez', 1)]),
    'pele_inteira': ('3 vestes de couro fechadas até 7 dias depois de matar o bicho', [('veste_sua_caca', 3)]),
    'pano_velho': ('3 vestes ajustadas por você', [('veste_refeita', 3)]),
    'porta': ('uma luta ganha num povoado, diante de 5 pessoas | sair de pé, por último, de uma luta em que os seus caíram', [('ganhou_a_vista', 1), ('saiu_ultimo', 1)]),
    'praca': ('uma luta ganha num povoado, diante de 5 pessoas | 2 duelos', [('ganhou_a_vista', 1), ('duelo', 2)]),
    'bainha': ('3 lutas em que ninguém do outro lado saiu de pé', [('ninguem_de_pe', 3)]),
    'de_um': ('3 lutas ganhas em que você saiu ferido e a mesma pessoa ao seu lado saiu inteira', [('cobriu', 3)]),
    'cobra_jura': ('um duelo ganho', [('provou_quebra', 1)]),
    'flecha_so': ('derrubar alguém na primeira rodada da luta', [('um_golpe', 1)]),
    'batida': ('3 saídas ao ermo com companhia', [('saida_junto', 3)]),
    'propria_pele': ('saber o que uma matéria de nome cobra', [('pagina_corpo', 1)]),
    'pele_alheia': ('uma peça da sua mão usada por outra pessoa', [('outro_provou', 1)]),
    'estaca': ('8 colheitas no mesmo ermo', [('colheu_ali', 8)]),
    'raiz': ('4 dias de coleta ou de caça no mesmo ermo', [('noite_ali', 4)]),
    'fianca': ('uma missão de 30 de prata ou mais cumprida | 15 vendas em dias diferentes', [('promessa_cara', 1), ('v:vendas', 15)]),
    'novidade': ('3 chegadas a um povoado com notícia nova que lá ninguém sabia', [('noticia_levada', 3)]),
    'todo_leito': ('10 tratamentos | tratar quem pensa mal de você', [('v:tratamentos', 10), ('tratou_inimigo', 1)]),
    'leito_contado': ('7 dias seguidos ao lado do mesmo companheiro ferido', [('dia_ao_lado', 7)]),
    'chave_casa': ('2 serviços de manha para a mesma pessoa', [('manha_para', 2)]),
    'sem_telhado': ('um furto de quem manda no lugar | uma cela da qual você saiu', [('furto_justo', 1), ('saiu_da_cela', 1)]),
    'selo': ('guardar, sem usar, uma peça Incomum ou maior com essência', [('guardou_estranho', 1)]),
    'folha_rasgada': ('lançar em luta um feitiço acima da sua mão ou da sua Mana, e sair de pé', [('errou_e_viveu', 1)]),
    'altar': ('5 bênçãos no mesmo santuário', [('bencao_ali', 5)]),
    'adro': ('3 bênçãos fora de santuário', [('bencao_na_rua', 3)]),
    'propria_conta': ('sair de pé, por último e com menos da metade do PV, de uma luta em que os seus caíram', [('pagou_podia', 1)]),
    'conta_alheia': ('sair inteiro de uma luta em que um dos seus caiu', [('pagaram', 1)]),
}
# a falta, dita na cara de quem faltou: frase curta, sem comando nem parêntese
FALTOU = {
    'fila': 'você passou o mês sem uma fila', 'peca_so': 'você largou obra aberta', 'aguas': 'a água lhe deu a têmpera e não recebeu nada', 'fogo_so': 'vieram pedir fogo e voltaram sem brasa',
    'arraial': 'chamaram ferreiro para a guerra e você não foi', 'ferro_partido': 'a família ainda espera o ferro que partiu', 'porta': 'atacaram onde você mora e você não estava', 'praca': 'você recusou um desafio diante de todos',
    'bainha': 'a lâmina saiu e voltou seca', 'de_um': 'você dormiu longe de quem guarda', 'molde_rua': 'a cópia do seu molde feriu alguém e você calou', 'molde_quebrado': 'você mentiu sobre haver outra igual',
    'condicao': 'você entregou a peça sem ler a condição', 'raspa': 'vieram presos à sua porta e saíram presos', 'neve': 'você deu obra de neve sem dizer o dia', 'calor_alheio': 'chamaram por febre e você não foi',
    'pele_inteira': 'você só tira do mato, e não deixou nenhum ir', 'pano_velho': 'pediram o pano de volta e você não respondeu', 'propria_pele': 'você tem matéria que não conhece e não provou', 'pele_alheia': 'quem provou por você ficou ferido, e você não foi lá',
    'estaca': 'a estaca ficou um mês sem ronda', 'raiz': 'a guerra chegou ao seu mato e você não foi', 'todo_leito': 'havia ferido à espera e você não foi', 'leito_contado': 'você largou o doente no meio',
    'fianca': 'você falou por alguém que falhou e não pagou', 'novidade': 'você calou um mês o que alguém devia ouvir', 'selo': 'trouxeram o que calar e você deixou falando', 'folha_rasgada': 'passou um mês e você não abriu nada',
    'propria_conta': 'passou um mês e você não pagou por ninguém', 'conta_alheia': 'perguntaram se foi você, e você mentiu', 'cobra_jura': 'ninguém sem prata jurou diante de você', 'flecha_so': 'o bicho que você feriu ainda anda sangrando',
    'batida': 'você não levou ninguém novo ao mato', 'chave_casa': 'o dono mandou e você não fez', 'sem_telhado': 'você tirou e não repartiu', 'altar': 'o templo mandou e você não fez', 'adro': 'você aceitou prata por bênção',
}
SEGUIDAS = ('obra_mesmo_fogo', 'dia_ao_lado')      # com alvo: só vale a sequência (mudou o alvo, os outros zeram)

# o dever (§7.1): 'cada' = relógio; 'vem' = pergunta na caixa, só com motivo no mundo; 'nunca' = proibição; p = dias entre dois
_P = {'aguas': 91, 'pele_inteira': 91, 'cobra_jura': 91, 'fogo_so': 14, 'porta': 14, 'todo_leito': 14, 'altar': 56}
_T = dict(nunca=('peca_so', 'molde_quebrado', 'condicao', 'neve', 'de_um', 'bainha', 'praca', 'leito_contado', 'adro', 'conta_alheia'),
          vem=('fogo_so', 'molde_rua', 'arraial', 'raspa', 'calor_alheio', 'pano_velho', 'porta', 'flecha_so', 'pele_alheia', 'raiz', 'fianca', 'todo_leito', 'chave_casa', 'selo', 'altar'))
DEVERES = {k: ({'t': 'nunca'} if k in _T['nunca'] else {'t': 'vem' if k in _T['vem'] else 'cada', 'p': _P.get(k, 28)}) for k in FEZ}
PRAZO_VEM = {'raiz': 14, 'fianca': 28}      # o resto, 7 dias
# 'cada' que só abre havendo motivo no último mês (ramos/motivo: quem faz o ato o escreve, ou o Mestre com `viu motivo`)
COM_MOTIVO = ('sem_telhado',)

# como se cumpre com `ramos.py cumpre`: (onde: 'alvo' = onde está quem pede; 'ermo' = num ermo (no do lado, se ele tem um); 'aqui'; blocos). O que não está aqui cumpre-se com o ato do próprio lado (CUMPRE_COM)
CUMPRE = {'fogo_so': ('alvo', 1), 'arraial': ('alvo', 1), 'porta': ('alvo', 1), 'calor_alheio': ('alvo', 1), 'pele_alheia': ('alvo', 2), 'todo_leito': ('alvo', 1), 'estaca': ('ermo', 2),
          'raiz': ('ermo', 1),  'fianca': ('alvo', 2), 'flecha_so': ('ermo', 1), 'batida': ('ermo', 1), 'pele_inteira': ('ermo', 1)}
CUMPRE_COM = {'porta': 'estar onde você mora no dia em que vence, ou `ramos.py cumpre` lá', 'arraial': 'estar lá no dia em que vence, ou `ramos.py cumpre` lá', 'fila': 'ramos.py fila', 'aguas': 'dar de graça uma obra sua Incomum ou maior a quem mora perto da água que mais usou', 'ferro_partido': 'ramos.py ferro',
              'molde_rua': 'ramos.py molde', 'raspa': 'ramos.py raspa', 'cobra_jura': 'ramos.py jura', 'pano_velho': 'ramos.py remendo', 'propria_pele': 'ramos.py prova', 'novidade': 'ramos.py troca', 'sem_telhado': 'ramos.py da', 'chave_casa': 'ramos.py ordem', 'altar': 'ramos.py ordem',
              'selo': 'ramos.py sela', 'folha_rasgada': 'abrir uma coisa que estava fechada (o Mestre confirma)', 'propria_conta': 'ramos.py compra'}
VIU_CUMPRE = {'abriu_fechado': 'folha_rasgada', 'pagou_podia': 'propria_conta'}
# quem pode ser o inimigo, por nome da linha do §7.2: papéis, em ordem (o primeiro grupo com alguém vivo a até 3 estradas). outro_lado, quem_quer_o_alvo, dono_da_outra e grande_que_quebrou se leem do estado antes
PAPEIS_INIMIGO = {
    'pago_da_terra': (('ferreiro',), ('mercador',)), 'fregues_espera': (('nobre', 'senhor'), ('mercador',)), 'quem_bebe': (('taverneiro', 'sacerdote'),), 'vizinho': (('ancião',), ('lavrador',)),
    'credor': (('mercador',),), 'dono_da_outra': (('nobre', 'senhor'), ('mercador',)), 'capitao_de_la': (('capitão',),), 'sem_ferro': (('ferreiro',), ('mercador',)),
    'preso_na_letra': (('guarda', 'aventureiro'),), 'quem_escreveu': (('escriba', 'encantador', 'mago'),), 'logrado': (('mercador', 'nobre'), ('guarda',)), 'dono_do_calor': (('taverneiro', 'lavrador'),),
    'herdeiro_do_pano': (('aprendiz', 'aventureiro'),), 'quem_quer_o_alvo': (('ladino',), ('aventureiro',)), 'bando': (('ladino',), ('aventureiro',)), 'vencido': (('aventureiro', 'guarda'),),
    'enlutado': (('lavrador', 'aventureiro'),), 'grande_que_quebrou': (('senhor', 'nobre', 'capitão'),), 'ferida': (('caçador',), ('aventureiro',)), 'dono_do_chao': (('caçador',), ('senhor', 'nobre')),
    'outro_lado': (('ferreiro', 'alquimista', 'curandeiro'), ('mago', 'sacerdote', 'encantador')), 'parente': (('ancião',), ('lavrador',)), 'quem_tirava': (('mineiro', 'lenhador', 'caçador'),),
    'quem_corta': (('lenhador', 'mineiro'), ('caçador',)), 'vendido': (('mercador', 'taverneiro'),), 'recusado': (('lavrador', 'ancião'),), 'lesado': (('mercador', 'ancião'),),
    'capitao': (('capitão',), ('guarda',)), 'ouvidor': (('mago',), ('sacerdote', 'guarda')), 'interdito': (('nobre', 'mercador'), ('taverneiro',)), 'sacerdote': (('sacerdote',),),
    'entidade': (('ladino', 'bruxa'), ('mercador',)), 'pagante': (('aventureiro', 'lavrador'), ('taverneiro',)),
}

# o segundo passo do inimigo (§7.2): o campo `resposta` de cada lado, fora da luta, uma vez. (o que mexe, a frase; {q} = o nome do inimigo)
#   boca: duas pessoas do lugar dele perdem 1 de opinião, e corre notícia · arma / veste: a peça em uso perde 3 de durabilidade (nunca a última) · carvao: até 5 de carvão da carga somem
#   barril: uma têmpera do barril se perde · obra: a obra aberta perde um dia de folga · fogo: quem dormia ao pé do fogo vai embora · cansaco: 1 de cansaço · gente: quem anda com você perde 1 de opinião
RESPOSTA = {
    'fila': ('arma', '{q} mandou na sua fila uma peça trincada por dentro, e ela abriu perto da sua'), 'peca_so': ('obra', '{q} bate à porta no dia errado'),
    'aguas': ('barril', '{q} jogou água contrária no seu barril'), 'fogo_so': ('fogo', '{q} levou embora quem dormia ao pé do seu fogo'), 'molde_rua': ('boca', '{q} soltou na rua uma cópia ruim com o seu nome'),
    'molde_quebrado': ('boca', '{q} mostra a quem quiser como é a peça que você jura ser só uma'), 'arraial': ('cansaco', '{q} faz você andar a noite inteira atrás de um chamado falso'),
    'ferro_partido': ('gente', '{q} convence quem anda com você de que você luta para não matar'), 'condicao': ('boca', '{q} conta na praça a hora em que a sua peça não vale'),
    'raspa': ('veste', '{q} lhe deixa na mão uma segunda peça presa, que rasga a sua roupa'), 'neve': ('boca', '{q} conta a todos o dia em que a sua melhor obra acaba'),
    'calor_alheio': ('cansaco', '{q} deixa você sem o que dar, e o frio cobra'), 'pele_inteira': ('veste', '{q} joga sobre a sua pele o cheiro de outro bicho'), 'pano_velho': ('veste', '{q} vai direto à emenda velha que conhece'),
    'porta': ('cansaco', '{q} faz barulho onde você dorme, e você passa a noite de pé'), 'praca': ('boca', '{q} recusa você rindo, diante de todos'), 'bainha': ('boca', '{q} espalha que quem se rende antes você fere assim mesmo'),
    'de_um': ('gente', '{q} põe quem anda com você contra o nome que você guarda'), 'cobra_jura': ('boca', '{q} ensina a praça a não jurar na sua frente'),
    'flecha_so': ('cansaco', '{q} anda sempre, e você passa o dia atrás sem um ponto'), 'batida': ('boca', '{q} avisa o lugar inteiro de onde vem a sua batida'),
    'propria_pele': ('boca', '{q} leu o defeito no seu corpo e conta a quem ouve'), 'pele_alheia': ('boca', '{q} achou quem provou por você, e fez contar'),
    'estaca': ('boca', '{q} arrancou a sua estaca de noite e diz que você abandonou a terra'), 'raiz': ('cansaco', '{q} põe fogo na beira do seu mato, e você não dorme'),
    'fianca': ('boca', '{q} fez falhar alguém por quem você falou'), 'novidade': ('boca', '{q} deu a você uma notícia falsa, e você a passou adiante'),
    'todo_leito': ('boca', '{q} conta que um salvo seu voltou a matar'), 'leito_contado': ('gente', '{q} manda um segundo doente na mesma noite, e quem anda com você vê você recusar'),
    'chave_casa': ('boca', '{q} mostra a conta do seu dono na praça'), 'sem_telhado': ('arma', '{q} trocou a sua lâmina por outra com sinal'), 'selo': ('boca', '{q} diz a todos onde estão guardadas as coisas que você calou'),
    'folha_rasgada': ('boca', '{q} conta que o seu feitiço erra quando fere os seus'), 'altar': ('boca', '{q} diz que o seu fato é falso'), 'adro': ('cansaco', '{q} separa quem você reparte, e o peso volta todo para você'),
    'propria_conta': ('cansaco', '{q} faz você pagar cedo o que não era seu'), 'conta_alheia': ('gente', '{q} avisa quem anda com você do preço que pode cair nele'),
}

# o par de quem não é o personagem, pelo papel
PAPEL_PAR = {
    'ferreiro': ('tempera', 'rua', 'guerra', 'molde', 'letra'), 'capitão': ('aco', 'lamina', 'escudo'), 'guarda': ('escudo', 'aco'), 'aventureiro': ('aco', 'lamina', 'presa'),
    'caçador': ('presa', 'chao'), 'coureiro': ('pele',), 'alquimista': ('prova',), 'curandeiro': ('leito', 'prova'), 'benzedeira': ('altar', 'leito'), 'sacerdote': ('altar',), 'druida': ('chao',),
    'mineiro': ('chao',), 'lenhador': ('chao',), 'mercador': ('balcao', 'conta'), 'taverneiro': ('balcao',), 'bardo': ('balcao',), 'ladino': ('chave',), 'mago': ('folha',), 'escriba': ('jura', 'letra'),
    'encantador': ('letra', 'folha'), 'bruxa': ('conta',), 'mestre de guilda': ('jura',), 'nobre': ('jura',), 'senhor': ('jura',),
}

# trair (§9): o par: (o ato, como passam a chamá-lo)
TRAI = {
    'rua': ('dar à guarda o nome de quem tem arma na fila; ou trocar a peça prometida', 'o que Contou'), 'tempera': ('sujar a água de baixo; ou apagar o fogo de outro ferreiro', 'Mão de Lodo'),
    'molde': ('vender o molde de quem lho ensinou', 'o das Duas Assinaturas'), 'guerra': ('armar os dois lados da mesma luta', 'Ferro dos Dois'), 'letra': ('gravar o contrário do que leu em voz alta', 'Letra Torta'),
    'frio': ('tirar o calor de uma casa a mando', 'o que Levou o Inverno'), 'pele': ('vestir gente com pele de cria', 'Pele de Filho'), 'aco': ('abrir o portão, ou bater no caído', 'o que Abriu'),
    'lamina': ('ferir depois da trégua', 'o do Golpe a Mais'), 'escudo': ('sair da frente', 'o que se Abaixou'), 'presa': ('caçar gente com o que servia para bicho', 'o Cão de Alguém'),
    'prova': ('pôr na conta do outro o que você mesmo fez', 'o das Duas Mangas'), 'chao': ('vender o ermo a quem o vai gastar', 'o que Vendeu o Mato'), 'balcao': ('vender o nome de quem confiou', 'Boca Dupla'),
    'leito': ('deixar morrer quem estava no leito', 'o da Mão Fria'), 'chave': ('dar a chave ao inimigo do dono', 'Chave Mole'), 'folha': ('abrir o que selou; ou selar o que era de todos', 'o da Folha Virada'),
    'altar': ('contar o que ouviu no altar', 'Língua de Altar'), 'conta': ('assinar com o nome de outro', 'o que Assinou por Outro'), 'jura': ('dizer quebrada uma jura inteira, ou inteira uma quebrada', 'Boca de Aluguel'),
}
# a paga que o traidor leva ALÉM do preço: 'prata' = outro comprador paga de novo (da bolsa dele) · 'peca' = a melhor peça da vítima passa à sua mão · 'favor' = um senhor passa a lhe dever (opinião +3)
# · 'fregues' = três pessoas do lugar +1 de opinião · 'taxa' = o dever de cidadão que corre é adiado um ano
TRAI_ALEM = {'rua': 'taxa', 'tempera': 'fregues', 'molde': 'prata', 'guerra': 'prata', 'letra': 'peca', 'frio': 'peca', 'pele': 'fregues', 'aco': 'prata', 'lamina': 'peca', 'escudo': 'prata',
             'presa': 'fregues', 'prova': 'fregues', 'chao': 'prata', 'balcao': 'fregues', 'leito': 'favor', 'chave': 'peca', 'folha': 'peca', 'altar': 'fregues', 'conta': 'taxa', 'jura': 'favor'}
ALEM_DIZ = {'prata': 'um segundo comprador paga também, da bolsa dele', 'peca': 'a melhor peça que a vítima tem passa à sua mão', 'favor': 'um senhor do lugar passa a lhe dever um favor',
            'fregues': 'três pessoas do lugar passam a pensar melhor de você', 'taxa': 'o dever de cidadão que corre (se há) é adiado um ano'}

# §8, a lei de reino: onde o lado é proibido (a chave da lei do reino que cobra quem insiste)
LEI_LADO = {'r_orvalia': (('folha_rasgada', 'raspa', 'propria_conta', 'conta_alheia'), 'sem_registro'), 'r_quitania': (('sem_telhado',), 'sem_porta')}

# §7.4: a pergunta que o par faz quando os dois lados dele andam juntos
DIAS_DISCUSSAO = 14

# §10, a classe que a rua dá. Só as quatro que o código sabe contar e fazer valer: (nome, o que a conta, quantos fatos para a boca, o contador, o que faz na rua, o que veste faz, o que veste fecha, como se nega)
DADAS = {
    'ultimo': dict(nome='o que Voltou', conta='voltar vivo de 3 lutas em que morreu um dos seus', n=3, c='d_ultimo', rua='viúva e mãe vêm perguntar como foi',
                   veste='na luta, quem é seu e cai ao seu lado (a 1 casa) fica caído e vivo', fecha='não pode mentir sobre morto nenhum (o Mestre cobra)',
                   nega='trazer todos de volta de uma luta de 2 ou mais contra 2 ou mais, depois que a rua começou', ess='tempo'),
    'na_frente': dict(nome='o que Vai na Frente', conta='voltar 3 vezes de luta com 2 ou mais dos seus, sem perder nenhum', n=3, c='d_frente', rua='quando há barulho, olham para você, e não para o capitão',
                      veste='na luta, você e os seus têm coragem +2', fecha='sair do lugar com perigo à porta desfaz tudo, e quem anda com você guarda a mágoa', nega='dizer na praça que não vai (2 blocos)', ess='luz'),
    'toque': dict(nome='a Mão que Livra', conta='3 lutas em que um dos seus caiu e viveu', n=3, c='d_toque', rua='trazem doentes à porta da oficina',
                  veste='uma vez por estação, na luta, um dos seus que cai fica caído e vivo, esteja onde estiver', fecha='não cobra por nada feito a doente (o Mestre cobra)',
                  nega='dizer a uma mãe, na frente de todos, que não pode nada (1 bloco)', ess='vida'),
    'armeiro': dict(nome='o Ferro da Terra', conta='6 armas ou escudos seus na mão de gente viva do mesmo lugar', n=6, c=None, rua='o senhor manda contar o que você tem em casa',
                    veste='`ramos.py dada segura`: a frente que ronda o lugar não anda por 14 dias (uma vez a cada 91)', fecha='não vende a quem está contra o lugar (o Mestre cobra)',
                    nega='passar 91 dias sem armar ninguém dali', ess='peso'),
}
