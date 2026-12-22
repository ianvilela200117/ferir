"""tabelas_build.py — MOTOR 10, A ETAPA DO DIA 310, a parte 7: AS BUILDS DO NASCIMENTO (o pedido do jogador: "a habilidade devem ser de acordo com a build montada no nascimento";
antes: "só há o ataque básico"). O contrato: projeto/etapa_310/DESENHO.md, seção 7; a regra escrita: projeto/etapa_310/regra_build.md.

TRÊS BUILDS POR BERÇO, 33 ao todo. Cada uma: o nome; quem ele é; a arma (ou o foco) com que nasce e em que tem a mão de Iniciante; DUAS TÉCNICAS de luta que servem a ela; os
feitiços, se é mágica; e UMA CLASSE Comum (Recebida), com a habilidade única dela. Tudo de presente: nada disso gasta ponto da árvore (marca.nascenca); as duas técnicas ocupam vaga
(das 4 do nível 5), a da classe não. A primeira build de cada berço guarda a mão e as peças que o berço sempre deu: é a que vale para quem não diz a build.
O que a build NÃO muda: os atributos do berço, o lugar, a família, a tradição (o Martelo do Altar é o único que abre uma: a fé, com o voto que ela pede).

  ma        a mão de Iniciante (None: a do berço). A soma é a do berço; a torre, que só tem uma mão, paga a segunda com um feitiço e com a prata
  pecas     as peças (None: as do berço); prata, carga, feiticos, tradicao: o mesmo
  tec       as duas técnicas: ('no', NÓ) o nó de degrau I da árvore (fica comprado, e abre o degrau II), ou (HABILIDADE) a técnica ou a Arte pequena; nascem no Aprendiz
  classe    a chave da classe Comum (tabelas_classes: a mão dela tem de fechar com `ma`)
  luta      False: a build é de OFÍCIO (na luta perde de quem nasceu para ela, e a oferta o diz)
  contra    a desvantagem da build, dita na oferta (a da classe vai ao lado, e sai da ficha dela)
"""
GRAU = 1                    # as duas técnicas nascem no Aprendiz: o grau do nó de degrau I (tabelas_arvore.GRAU_DO_DEGRAU), para as duas valerem o mesmo

_COURO = ('armadura', 'couro', 0, None, 'veste')
_MALHA = ('armadura', 'malha', 0, None, 'veste')
_ESCUDO = ('escudo', None, 0, None, 'escudo')
def _arma(f, c=0, uso='arma'): return ('arma', f, c, None, uso)
def _foco(f): return ('foco', f, 0, None, 'foco')

BUILDS = {
    'forja': [
        dict(chave='quebra_escudo', nome='Quebra-Escudo', arma='martelo', quem='o filho do ferreiro que sabe onde a armadura cede', tec=['golpe_quebra', 'empurrao'], classe='C:peso',
             contra='sem escudo, e o martelo cansa'),
        dict(chave='muralha', nome='Muralha', arma='martelo e escudo', quem='o que fica na porta enquanto os outros correm', tec=[('no', 'peso_tranco'), 'pele_ferro'], classe='guarda_linha',
             pecas=[_arma('martelo'), _ESCUDO, _COURO], prata=15, carga={'metal:0': 2, 'madeira:0': 2}, contra='segura mais do que mata'),
        dict(chave='ferreiro_batalha', nome='Ferreiro de Batalha', arma='malho, de duas mãos', quem='de dia bate no ferro, de noite no que vier', tec=[('no', 'peso_tranco'), 'giro_malho'], classe='malhador',
             ma={'forja': 2, 'malho': 2}, pecas=[_arma('malho'), _COURO], contra='o malho pesa, e a classe dele rende na bigorna, não na briga'),
    ],
    'caça': [
        dict(chave='tocaia', nome='Tocaia', arma='arco, com uma adaga de reserva', quem='o que espera quieto e dá o tiro certo', tec=[('no', 'tiro_mira'), 'flecha_brasa'], classe='mateiro',
             contra='colado nele, só tem a adaga'),
        dict(chave='seta_ligeira', nome='Seta Ligeira', arma='arco, com uma adaga de reserva', quem='o que atira correndo e nunca está onde estava', tec=['tiro_andando', 'tiro_firme'], classe='C:tiro',
             contra='encurralado, acabou-se o arco'),
        dict(chave='espera_javali', nome='Espera de Javali', arma='lança', quem='o que caça de perto e aproveita a pele', tec=[('no', 'haste_manter'), 'gancho'], classe='curtidor',
             ma={'couro': 2, 'lança': 2}, pecas=[_arma('lança'), _COURO], carga={'comida': 1, 'couro:0': 2}, contra='não sabe rastrear nem atirar: troca o mato pelo curtume'),
    ],
    'guarda': [
        dict(chave='muro_espada', nome='Muro de Espada', arma='espada e escudo, em malha', quem='o guarda que não sai do posto', tec=[('no', 'fio_corte'), 'riposta'], classe='guarda_linha',
             contra='não sabe ofício nenhum'),
        dict(chave='alabarda_ronda', nome='Alabarda da Ronda', arma='alabarda, de duas mãos, em malha', quem='o que limpa a rua quando vêm muitos', tec=['varrida', 'gancho'], classe='C:haste',
             ma={'alabarda': 2}, pecas=[_arma('alabarda'), _MALHA], contra='sem escudo, e não sabe ofício nenhum'),
        dict(chave='maca_ronda', nome='Maça da Ronda', arma='maça e escudo, em malha', quem='o que quebra osso debaixo do ferro', tec=['golpe_quebra', 'giro_malho'], classe='C:peso',
             ma={'maça': 2}, pecas=[_arma('maça'), _ESCUDO, _MALHA], contra='não sabe ofício nenhum'),
    ],
    'mercador': [
        dict(chave='faca_balcao', nome='Faca de Balcão', arma='adaga', quem='o filho do dono: vende sorrindo, com a faca debaixo do balcão', tec=['passo_fantasma', 'corte_brasa'], classe='tropeiro',
             contra='a adaga é a arma mais fraca: vive de não ser pego'),
        dict(chave='espada_escolta', nome='Espada de Escolta', arma='espada', quem='o que aprendeu a guardar a própria carroça', tec=[('no', 'fio_corte'), 'arco_aco'], classe='pelejador',
             ma={'comércio': 2, 'espada': 2}, pecas=[_arma('espada'), _COURO], prata=80, contra='sai com menos prata, e sem escudo'),
        dict(chave='cobrador', nome='Cobrador', arma='maça', quem='o que vai buscar o que devem à casa', tec=['golpe_quebra', 'empurrao'], classe='C:peso',
             ma={'comércio': 2, 'maça': 2}, pecas=[_arma('maça'), _COURO], prata=80, contra='sai com menos prata, e sem escudo'),
    ],
    'templo': [
        dict(chave='mao_que_fecha', nome='Mão que Fecha', arma='maça', quem='o que cura na frente da briga', tec=[('no', 'cura_estanca'), 'pele_ferro'], classe='erveiro',
             contra='aguenta muito e bate pouco'),
        dict(chave='martelo_altar', nome='Martelo do Altar', arma='maça e símbolo da fé', quem='o que jurou, e bate em nome disso', tec=[('no', 'fe_voto'), 'empurrao'], classe='benzedor',
             ma={'fé': 2, 'maça': 2}, tradicao='fé', feiticos=['luz', 'bênção'], pecas=[_arma('maça'), _foco('símbolo'), _COURO], prata=5, contra='tem um voto: se o quebra, a magia da fé o deixa; e não sabe curar'),
        dict(chave='porta_santuario', nome='Porta do Santuário', arma='lança e escudo', quem='o que fica entre o altar e a rua', tec=[('no', 'haste_manter'), 'guarda_ponta'], classe='guarda_linha',
             ma={'cura': 2, 'lança': 2}, pecas=[_arma('lança'), _ESCUDO, _COURO], prata=0, contra='forte em quem vem até ele, fraco em quem fica longe; sai sem prata'),
    ],
    'nobre': [
        dict(chave='duelista_casa', nome='Duelista da Casa', arma='espada Incomum (a da família) e escudo, em malha', quem='o filho segundo, criado na sala de armas', tec=[('no', 'fio_corte'), 'passo_fantasma'], classe='pelejador',
             contra='tem inimigos que nunca viu, e nenhum ofício'),
        dict(chave='montante_casa', nome='Montante da Casa', arma='montante Incomum (o da família), de duas mãos, em malha', quem='o que carrega a arma do avô', tec=[('no', 'fio_varrida'), 'arco_aco'], classe='guarda_linha',
             ma={'montante': 2}, pecas=[_arma('montante', 1), _MALHA], contra='sem escudo; tem inimigos que nunca viu, e nenhum ofício'),
        dict(chave='lanca_torneio', nome='Lança de Torneio', arma='lança Incomum (a da família) e escudo, em malha', quem='o que venceu na liça, onde ninguém morre', tec=[('no', 'haste_manter'), 'estocada_longa'], classe='C:haste',
             ma={'lança': 2}, pecas=[_arma('lança', 1), _ESCUDO, _MALHA], contra='tem inimigos que nunca viu, e nenhum ofício'),
    ],
    'torre': [
        dict(chave='voz_torre', nome='Voz da Torre', arma='cajado e magia', quem='o aprendiz que luta de longe, com a seta', tec=[('no', 'arc_curta'), 'pe_lebre'], classe='C:arcano',
             contra='acabou a Mana, acabou a luta; de placa não lança'),
        dict(chave='riscador_torre', nome='Riscador da Torre', arma='cajado e magia', quem='o que grava runa em ferro e pedra', tec=[('no', 'arc_corrente'), 'pe_lebre'], classe='riscador', luta=False,
             ma={'arcano': 2, 'encanto': 2}, feiticos=['acender', 'seta'], prata=5, contra='é de oficina: na luta não tem o escudo de luz, e perde de quem o tem'),
        dict(chave='lamina_faisca', nome='Lâmina e Faísca', arma='adaga e varinha', quem='o que fugia da aula para treinar no pátio', tec=[('no', 'fio_corte'), 'corte_brasa'], classe='guarda_linha',
             ma={'arcano': 2, 'adaga': 2}, feiticos=['acender', 'seta'], pecas=[_arma('adaga'), _foco('varinha'), _COURO], prata=5, contra='nem mago inteiro, nem guerreiro inteiro: a varinha rende menos que o cajado'),
    ],
    'bruxa': [
        dict(chave='sangue_pago', nome='Sangue Pago', arma='talismã, magia e adaga', quem='o que paga o feitiço com a própria veia', tec=[('no', 'pacto_rito'), ('no', 'pacto_curta')], classe='C:pacto',
             contra='cada força dele custa vida, e ele nasce devendo'),
        dict(chave='erva_ruim', nome='Erva Ruim', arma='talismã, magia e adaga', quem='o que colhe de noite o que cura e o que mata', tec=[('no', 'pacto_curta'), 'pe_lebre'], classe='erveiro', luta=False,
             ma={'pacto': 2, 'coleta': 2}, carga={'erva:0': 5}, contra='é de erva e de remédio: mal sabe usar a adaga, e nasce devendo'),
        dict(chave='faca_encruzilhada', nome='Faca da Encruzilhada', arma='adaga e talismã', quem='o que joga o mau-olhado e chega junto', tec=['passo_fantasma', 'corte_brasa'], classe='C:fio:1',
             pecas=[_arma('adaga'), _foco('talismã'), _COURO], contra='a adaga fere pouco em quem veste ferro, e ele nasce devendo'),
    ],
    'druida': [
        dict(chave='casca_espinho', nome='Casca e Espinho', arma='cajado e magia', quem='o que prende com a raiz e fere de longe', tec=['bigorna', 'pe_lebre'], classe='C:verde',
             contra='se acabarem os bichos do ermo dele, a força acaba junto'),
        dict(chave='lanca_mato', nome='Lança do Mato', arma='lança', quem='o que prende com a raiz e chega com a ponta', tec=[('no', 'haste_manter'), 'gancho'], classe='C:haste',
             ma={'verde': 2, 'lança': 2}, feiticos=['benzedura', 'raízes'], pecas=[_arma('lança'), _COURO], contra='sem o cajado na mão, o feitiço dele pega menos'),
        dict(chave='mao_folha', nome='Mão de Folha', arma='cajado e magia', quem='o que cura gente e bicho com o que o mato dá', tec=[('no', 'cura_estanca'), 'corrente'], classe='erveiro', luta=False,
             ma={'verde': 2, 'cura': 2}, feiticos=['benzedura', 'espinho'], carga={'erva:0': 5, 'comida': 2}, contra='é de curar: sozinho, na luta, perde; ao lado de alguém, vale por dois'),
    ],
    'botica': [
        dict(chave='faca_frasco', nome='Faca e Frasco', arma='adaga', quem='o aprendiz que faz a poção e bebe a que sobra', tec=[('no', 'fio_corte'), 'passo_fantasma'], classe='C:alquimia', luta=False,
             contra='é de bancada: nunca treinou com a adaga, e na luta erra muito'),
        dict(chave='flecha_botica', nome='Flecha de Botica', arma='arco, com uma adaga de reserva', quem='o que mistura o fogo e atira de longe', tec=['flecha_brasa', 'tiro_firme'], classe='C:tiro',
             ma={'alquimia': 2, 'arco': 2}, pecas=[_arma('arco'), _arma('adaga', uso='arma2'), _COURO], carga={'erva:0': 3, 'cura:0': 1}, prata=15, contra='compra a erva que os outros colhem; colado nele, só tem a adaga'),
        dict(chave='foice_curta', nome='Foice Curta', arma='adaga', quem='o que colhe no ermo e volta inteiro', tec=['passo_fantasma', 'corte_brasa'], classe='erveiro',
             ma={'coleta': 2, 'adaga': 2}, carga={'erva:0': 6}, contra='não faz poção: só colhe e trata'),
    ],
    'rua': [
        dict(chave='faca_beco', nome='Faca de Beco', arma='adaga', quem='o que ninguém viu chegar', tec=[('no', 'manha_corte'), 'passo_fantasma'], classe='esgueiro',
             contra='em luta franca contra ferro, a adaga fere pouco'),
        dict(chave='flecha_telhado', nome='Flecha do Telhado', arma='arco, com uma adaga de reserva', quem='o que resolve de cima e some', tec=['tiro_andando', 'flecha_brasa'], classe='C:tiro',
             ma={'manha': 2, 'arco': 2}, pecas=[_arma('arco'), _arma('adaga', uso='arma2'), _COURO, ('gazua', None, 0, None, None)], prata=5, contra='colado nele, só tem a adaga; e arco na rua chama a guarda'),
        dict(chave='duelista_taverna', nome='Duelista de Taverna', arma='espada', quem='o que aprendeu apanhando, e parou de apanhar', tec=[('no', 'fio_corte'), 'arco_aco'], classe='pelejador',
             ma={'manha': 2, 'espada': 2}, pecas=[_arma('espada'), _COURO, ('gazua', None, 0, None, None)], prata=5, contra='sem escudo, e a guarda já sabe o nome dele'),
    ],
}

# O QUE CADA TÉCNICA FAZ, NUMA FRASE DE LEIGO (a oferta e as ORDENS DE AGORA leem daqui). Só o que o código faz: o número vai no `habilidade.py ver CHAVE`; a prova BN2 confere que toda técnica
# de build tem a frase, e que os números ditos por extenso (rodadas, casas, alvos) são os da tabela no grau em que ela nasce
FAZ = {
    'corte_fundo': 'o golpe acerta menos, mas abre um corte que sangra por 3 rodadas', 'riposta': 'quem erra você por pouco leva um golpe de volta', 'corte_brasa': 'a lâmina acende: quem ela fere queima por 3 rodadas',
    'passo_fantasma': 'golpeia e recua 3 casas, sem levar golpe', 'arco_aco': 'um golpe só em até 3 inimigos colados, mais fraco em cada um', 'varrida': 'uma vez por luta, o golpe pega também outro inimigo colado',
    'manter': 'quem entra no alcance da haste leva um golpe antes de chegar', 'estocada_longa': 'a ponta vai uma casa além do alcance e fere mais fundo', 'gancho': 'puxa o inimigo e o desequilibra, até ele cair',
    'guarda_ponta': 'a ponta em riste: até o próximo turno, cada um que chegar leva o golpe', 'rasteira': 'o golpe acerta menos, mas vai desequilibrando até ele cair',
    'tranco': 'uma vez por luta, o golpe que acerta tira o turno do inimigo', 'golpe_quebra': 'a armadura melhor que a sua arma protege menos', 'bigorna': 'a postura firme: mais Defesa, menos acerto',
    'giro_malho': 'bate em até 3 colados, e quem ele fere recua 1 casa', 'empurrao': 'joga o inimigo 2 casas para trás', 'pele_ferro': 'endurece até o próximo turno: mais Defesa, sem gastar ação',
    'mira_firme': 'gasta uma ação mirando, e o tiro seguinte acerta mais', 'tiro_firme': 'parado, o tiro acerta muito mais (não anda nesse turno)', 'tiro_andando': 'recua 2 casas e atira no mesmo gesto, com menos força',
    'flecha_brasa': 'a flecha acesa: quem ela fere queima por 4 rodadas', 'golpe_voto': 'gasta Mana, e o golpe que acertou fere mais', 'rito_veia': 'abre a própria veia: perde vida, e o golpe e o feitiço ferem mais por 2 turnos',
    'corrente': 'cada feitiço seguido sai mais forte, até ele bater ou andar', 'mana_curta': 'o primeiro feitiço de cada luta custa menos Mana', 'mao_rito': 'o feitiço longo que se perde devolve metade da Mana',
    'pe_lebre': 'recua 3 casas de uma vez', 'teima': 'abaixo de metade da vida, acerta mais', 'brado': 'uma vez por luta, o grito põe medo em quem está perto', 'estanca': 'estanca o sangue e devolve um pouco de vida, em si ou em quem está colado',
    'sanha': 'a fúria: cada golpe que sangra o deixa mais forte, e a Defesa cai', 'trunfos': 'os dados guardados para o golpe que importa', 'roda': 'o malho no compasso: cada golpe seguido bate mais forte', 'vigilia': 'segura quem cai ao seu lado',
    'ferro_brasa': 'o ferro quente fecha todo o sangue, e dói', 'sopro_volta': 'uma vez por dia, levanta quem caiu ao seu lado', 'romper_linha': 'uma vez por luta, passa pelo inimigo que segura a frente',
}
# os números que as frases dizem por extenso: {técnica: (campo da tabela, posição ou None, o número)} (a prova BN2)
FAZ_NUM = {'corte_fundo': [('filete', 1, 3)], 'corte_brasa': [('queima', 1, 3)], 'passo_fantasma': [('recua', None, 3)], 'arco_aco': [('alvos', None, 3)], 'giro_malho': [('alvos', None, 3), ('afasta', None, 1)], 'varrida': [('usos', None, 1)],
           'tranco': [('usos', None, 1)], 'empurrao': [('afasta', None, 2)], 'tiro_andando': [('anda', None, 2)], 'flecha_brasa': [('queima', 1, 4)], 'rito_veia': [('turnos', None, 2)], 'pe_lebre': [('casas', None, 3)]}

# A FAIXA DA PROVA (BN5), escrita ANTES de medir: cada build recém-nascida (humana, nível 5, com as técnicas e a classe) contra o humano do MESMO berço como ele nascia antes (a mão e as peças do
# berço, sem técnica nem classe), sozinhos, começando perto. A build de luta vence de 50% a 72% (nenhuma inútil, nenhuma dona do jogo; duas técnicas no Aprendiz valem, na tabela das Artes, de 2 a 15
# pontos, e a classe Comum mais uns poucos); a de ofício, de 30% a 72%. E contra o alvo comum a todas (o guarda recém-nascido de antes: espada, escudo e malha), nenhuma passa de 75%.
FAIXA_LUTA = (50, 72)
FAIXA_OFICIO = (30, 72)
FAIXA_GUARDA = 75


def tecs(b): return [_hab(x) for x in b['tec']]
def nos(b): return [x[1] for x in b['tec'] if isinstance(x, tuple)]


def _hab(x):
    if not isinstance(x, tuple): return x
    import arvore
    return next(e[1] for e in arvore.NOS[x[1]]['ef'] if e[0] == 'hab')


def acha(molde, qual):
    """a build do berço pela letra ('a', 'b', 'c'), pelo número (0, 1, 2), pela chave ou pelo nome; None: a primeira. None se não há"""
    L = BUILDS[molde]
    if qual is None: return L[0]
    if isinstance(qual, int): return L[qual] if 0 <= qual < len(L) else None
    q = str(qual).strip().lower()
    if len(q) == 1 and q in 'abc': return L['abc'.index(q)]
    return next((b for b in L if q in (b['chave'], b['nome'].lower())), None)
