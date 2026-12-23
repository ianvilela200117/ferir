"""tabelas_build.py — MOTOR 10, A ETAPA DO DIA 310, a parte 7: AS BUILDS DO NASCIMENTO (o pedido do jogador: "a habilidade devem ser de acordo com a build montada no nascimento";
antes: "só há o ataque básico"). O contrato: projeto/etapa_310/DESENHO.md, seção 7; a regra escrita: projeto/etapa_310/regra_build.md.

TRÊS BUILDS POR BERÇO, 33 ao todo. Cada uma: o nome; quem ele é; a arma (ou o foco) com que nasce e em que tem a mão de Iniciante; DUAS TÉCNICAS de luta que servem a ela; os
feitiços, se é mágica; e UMA CLASSE Comum (Recebida), com a habilidade única dela. Tudo de presente: nada disso gasta ponto da árvore (marca.nascenca); as duas técnicas ocupam vaga
(das 4 do nível 5), a da classe não. A primeira build de cada berço guarda a mão e as peças que o berço sempre deu (a da botica troca a mão na coleta pela da adaga, para nascer sabendo usá-la): é a que vale para quem não diz a build.
O que a build NÃO muda: os atributos do berço, o lugar, a família, a tradição (o Martelo do Altar é o único que abre uma: a fé, com o voto que ela pede).

  ma        a mão de Iniciante (None: a do berço). A soma é a do berço; a torre, que só tem uma mão, paga a segunda com um feitiço e com a prata
  pecas     as peças (None: as do berço); prata, carga, feiticos, tradicao: o mesmo
  tec       as duas técnicas: ('no', NÓ) o nó de degrau I da árvore (fica comprado, e abre o degrau II), ou (HABILIDADE) a técnica ou a Arte pequena; nascem no Aprendiz
  classe    a chave da classe Comum (tabelas_classes: a mão dela tem de fechar com `ma`)
  luta      False: a build é de OFÍCIO (na luta é a mais fraca das três do berço, e a oferta o diz)
  contra    a desvantagem da build, dita na oferta (a da classe vai ao lado, e sai da ficha dela). Só o que é DELA: o que todo berço tem (o inimigo do fio) não é contra de nenhum
O que a build muda no que o berço LEVA (a prata, a carga, os feitiços, as peças), a oferta diz sozinha, pela tabela (cria._muda): não se escreve no `contra`.
"""
import re
import tabelas_novas as TN  # (a equipe, novas)
GRAU = 1                    # as duas técnicas nascem no Aprendiz: o grau do nó de degrau I (tabelas_arvore.GRAU_DO_DEGRAU), para as duas valerem o mesmo

_COURO = ('armadura', 'couro', 0, None, 'veste')
_MALHA = ('armadura', 'malha', 0, None, 'veste')
_ELMO = ('armadura', 'malha', 0, ['cabeça'], 'veste')          # quem luta com as duas mãos troca o escudo pelo elmo
_CAPUZ = ('armadura', 'couro', 0, ['cabeça'], 'veste')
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
        dict(chave='tocaia', nome='Tocaia', arma='arco, com uma adaga de reserva', quem='o que espera quieto, dá o tiro certo e some no mato', tec=[('no', 'tiro_mira'), 'pe_lebre'], classe='mateiro',
             contra='colado nele, só tem a adaga'),
        dict(chave='seta_ligeira', nome='Seta Ligeira', arma='arco, com uma adaga de reserva', quem='o que atira correndo e nunca está onde estava', tec=['tiro_andando', 'flecha_brasa'], classe='C:tiro',
             pecas=[_arma('arco'), _arma('adaga', uso='arma2'), _COURO, _CAPUZ], prata=5, contra='encurralado, acabou-se o arco'),
        dict(chave='espera_javali', nome='Espera de Javali', arma='lança e escudo', quem='o que espera a fera na ponta, e aproveita a pele', tec=['guarda_ponta', 'gancho'], classe='curtidor',
             ma={'couro': 2, 'lança': 2}, pecas=[_arma('lança'), _ESCUDO, _COURO, _CAPUZ], prata=0, carga={'comida': 1, 'couro:0': 1}, contra='não sabe rastrear nem atirar: troca o mato pelo curtume'),
    ],
    'guarda': [
        dict(chave='muro_espada', nome='Muro de Espada', arma='espada e escudo, em malha', quem='o guarda que não sai do posto', tec=[('no', 'fio_corte'), 'riposta'], classe='guarda_linha',
             contra='não sabe ofício nenhum'),
        dict(chave='alabarda_ronda', nome='Alabarda da Ronda', arma='alabarda, de duas mãos, em malha e elmo', quem='o que ninguém alcança sem passar pela ponta', tec=['guarda_ponta', 'estocada_longa'], classe='C:haste:2',
             ma={'alabarda': 2}, pecas=[_arma('alabarda'), _MALHA, _ELMO], contra='sem escudo, e não sabe ofício nenhum'),
        dict(chave='maca_ronda', nome='Maça da Ronda', arma='maça e escudo, em malha', quem='o que quebra osso debaixo do ferro', tec=[('no', 'peso_bigorna'), 'golpe_quebra'], classe='C:peso',
             ma={'maça': 2}, pecas=[_arma('maça'), _ESCUDO, _MALHA], contra='não sabe ofício nenhum'),
    ],
    'mercador': [
        dict(chave='faca_balcao', nome='Faca de Balcão', arma='adaga', quem='o filho do dono: vende sorrindo, com a faca debaixo do balcão', tec=['passo_fantasma', 'bigorna'], classe='tropeiro',
             contra='a adaga é a arma mais fraca: vive de não ser pego'),
        dict(chave='espada_escolta', nome='Espada de Escolta', arma='espada', quem='o que aprendeu a guardar a própria carroça', tec=[('no', 'fio_corte'), 'arco_aco'], classe='pelejador',
             ma={'comércio': 2, 'espada': 2}, pecas=[_arma('espada'), _CAPUZ], prata=110, contra='a espada levou o que era do couro: sem escudo e sem armadura no corpo, até comprar'),
        dict(chave='cobrador', nome='Cobrador', arma='maça', quem='o que vai buscar o que devem à casa', tec=['golpe_quebra', 'empurrao'], classe='C:peso',
             ma={'comércio': 2, 'maça': 2}, pecas=[_arma('maça'), _COURO], prata=80, contra='sai com menos prata, e sem escudo'),
    ],
    'templo': [
        dict(chave='mao_que_fecha', nome='Mão que Fecha', arma='maça', quem='o que cura na frente da briga', tec=[('no', 'cura_estanca'), ('no', 'peso_bigorna')], classe='erveiro',
             contra='aguenta muito e bate pouco'),
        dict(chave='martelo_altar', nome='Martelo do Altar', arma='maça e símbolo da fé', quem='o que jurou, e bate em nome disso', tec=[('no', 'fe_voto'), 'empurrao'], classe='benzedor',
             ma={'fé': 2, 'maça': 2}, tradicao='fé', feiticos=['luz', 'bênção', 'juízo'], pecas=[_arma('maça'), _foco('símbolo'), _COURO], prata=0, carga={'erva:0': 2}, contra='tem um voto, e o dado do nascimento diz qual (o da lâmina: não pôr em uso arma de corte nem de ponta; ou o do socorro: não recusar cura pedida): se o quebra, a magia da fé o deixa; e não sabe curar'),      # (a revisão da etapa) a oferta diz os dois votos que o berço pode dar (mare.compromisso, de quem vive da luta); qual é, o nascimento e a MESA dizem
        dict(chave='porta_santuario', nome='Porta do Santuário', arma='lança e escudo', quem='o que fica entre o altar e a rua', tec=[('no', 'haste_manter'), 'guarda_ponta'], classe='guarda_linha',
             ma={'cura': 2, 'lança': 2}, pecas=[_arma('lança'), _ESCUDO, _COURO], prata=0, contra='forte em quem vem até ele, fraco em quem fica longe; sai sem prata'),
    ],
    'nobre': [
        dict(chave='duelista_casa', nome='Duelista da Casa', arma='espada Incomum (a da família) e escudo, em malha', quem='o filho segundo, criado na sala de armas', tec=[('no', 'fio_corte'), 'passo_fantasma'], classe='pelejador',
             contra='só tem a mão da espada: nenhum ofício para ganhar a vida quando a prata da casa acabar'),
        dict(chave='montante_casa', nome='Montante da Casa', arma='montante Incomum (o da família), de duas mãos, em malha e elmo', quem='o que carrega a arma do avô', tec=['riposta', 'passo_fantasma'], classe='C:fio:2',
             ma={'montante': 2}, pecas=[_arma('montante', 1), _MALHA, _ELMO], prata=5, contra='sem escudo, e sem a prata da família; só tem a mão do montante, e nenhum ofício para ganhar a vida'),
        dict(chave='lanca_torneio', nome='Lança de Torneio', arma='lança Incomum (a da família) e escudo, em malha', quem='o que venceu na liça, onde ninguém morre', tec=[('no', 'haste_manter'), 'estocada_longa'], classe='C:haste',
             ma={'lança': 2}, pecas=[_arma('lança', 1), _ESCUDO, _MALHA], contra='só tem a mão da lança: nenhum ofício para ganhar a vida quando a prata da casa acabar'),
    ],
    'torre': [
        dict(chave='voz_torre', nome='Voz da Torre', arma='cajado e magia', quem='o aprendiz que luta de longe, com a seta', tec=[('no', 'arc_curta'), 'pe_lebre'], classe='C:arcano',
             contra='acabou a Mana, acabou a luta; e, com o inimigo colado, apanha antes de lançar'),
        dict(chave='riscador_torre', nome='Riscador da Torre', arma='cajado e magia', quem='o que grava runa em ferro e pedra', tec=[('no', 'arc_corrente'), 'pe_lebre'], classe='riscador',
             ma={'arcano': 2, 'encanto': 2}, feiticos=['acender', 'seta', 'faísca'], prata=5, contra='não aprendeu o escudo de luz: quem chega colado nele fere à vontade'),
        dict(chave='lamina_faisca', nome='Lâmina e Faísca', arma='adaga e varinha', quem='o que fugia da aula para treinar no pátio', tec=[('no', 'arc_corrente'), 'passo_fantasma'], classe='guarda_linha',
             ma={'arcano': 2, 'adaga': 2}, feiticos=['acender', 'seta', 'faísca'], pecas=[_arma('adaga'), _foco('varinha'), _COURO], prata=5, contra='nem mago inteiro, nem guerreiro inteiro: a varinha rende menos que o cajado'),
    ],
    'bruxa': [
        dict(chave='sangue_pago', nome='Sangue Pago', arma='talismã, magia e adaga', quem='o que paga o feitiço com a própria veia', tec=[('no', 'pacto_rito'), ('no', 'pacto_curta')], classe='C:pacto',
             contra='cada força dele custa vida, e ele nasce devendo'),
        dict(chave='erva_ruim', nome='Erva Ruim', arma='talismã, magia e adaga', quem='o que colhe de noite o que cura e o que mata', tec=[('no', 'pacto_curta'), 'pe_lebre'], classe='erveiro', luta=False,
             ma={'pacto': 2, 'coleta': 2}, carga={'erva:0': 5}, contra='é de erva e de remédio: a adaga ele mal sabe usar, e nasce devendo'),
        dict(chave='faca_encruzilhada', nome='Faca da Encruzilhada', arma='adaga e talismã', quem='o que joga o mau-olhado e chega junto', tec=[('no', 'pacto_rito'), 'passo_fantasma'], classe='C:fio:1',
             pecas=[_arma('adaga'), _foco('talismã'), _COURO], contra='a adaga fere pouco em quem veste ferro, e ele nasce devendo'),
    ],
    'druida': [
        dict(chave='casca_espinho', nome='Casca e Espinho', arma='cajado e magia', quem='o que prende com a raiz e fere de longe', tec=['bigorna', 'pe_lebre'], classe='C:verde',
             contra='se acabarem os bichos do ermo dele, a força acaba junto'),
        dict(chave='flecha_ermo', nome='Flecha do Ermo', arma='arco', quem='o que prende com a raiz e atira de longe', tec=['tiro_firme', 'pe_lebre'], classe='C:tiro',
             ma={'verde': 2, 'arco': 2}, feiticos=['benzedura', 'raízes', 'granizo'], pecas=[_arma('arco'), _COURO], contra='sem o cajado na mão, o feitiço dele pega menos; e, colado nele, só tem as mãos'),
        dict(chave='mao_folha', nome='Mão de Folha', arma='cajado e magia', quem='o que cura gente e bicho com o que o mato dá', tec=[('no', 'cura_estanca'), 'corrente'], classe='erveiro',
             ma={'verde': 2, 'cura': 2}, feiticos=['benzedura', 'espinho', 'granizo'], carga={'erva:0': 5, 'comida': 2}, contra='não sabe prender com a raiz: quem chega nele, chega; e, sem Mana, só tem o cajado'),
    ],
    'botica': [
        dict(chave='faca_frasco', nome='Faca e Frasco', arma='adaga', quem='o aprendiz que faz a poção e bebe a que sobra', tec=[('no', 'fio_corte'), 'pe_lebre'], classe='C:alquimia', luta=False,
             ma={'alquimia': 2, 'adaga': 2}, contra='é de bancada: colhe mal a erva que usa, e a adaga só serve para sair vivo'),
        dict(chave='flecha_botica', nome='Flecha de Botica', arma='arco, com uma adaga de reserva', quem='o que mistura o fogo e atira de longe', tec=['flecha_brasa', 'tiro_firme'], classe='C:tiro',
             ma={'alquimia': 2, 'arco': 2}, pecas=[_arma('arco'), _arma('adaga', uso='arma2'), _COURO], carga={'erva:0': 3, 'cura:0': 1}, prata=5, contra='compra a erva que os outros colhem; colado nele, só tem a adaga'),
        dict(chave='foice_curta', nome='Foice Curta', arma='adaga', quem='o que colhe no ermo e volta inteiro', tec=['passo_fantasma', 'pe_lebre'], classe='erveiro',
             ma={'coleta': 2, 'adaga': 2}, carga={'erva:0': 6}, contra='não faz poção: só colhe e trata'),
    ],
    'rua': [
        dict(chave='faca_beco', nome='Faca de Beco', arma='adaga', quem='o que ninguém viu chegar', tec=[('no', 'manha_corte'), 'passo_fantasma'], classe='esgueiro',
             contra='em luta franca contra ferro, a adaga fere pouco'),
        dict(chave='flecha_telhado', nome='Flecha do Telhado', arma='arco, com uma adaga de reserva', quem='o que resolve de cima e some', tec=['tiro_andando', 'tiro_firme'], classe='C:tiro',
             ma={'manha': 2, 'arco': 2}, pecas=[_arma('arco'), _arma('adaga', uso='arma2'), _CAPUZ, ('gazua', None, 0, None, None)], contra='sem armadura no corpo: colado nele, só tem a adaga, e pouco o segura'),
        dict(chave='duelista_taverna', nome='Duelista de Taverna', arma='espada', quem='o que aprendeu apanhando, e parou de apanhar', tec=['teima', 'passo_fantasma'], classe='pelejador',
             ma={'manha': 2, 'espada': 2}, pecas=[_arma('espada'), _CAPUZ, ('gazua', None, 0, None, None)], contra='luta em mangas de camisa: sem escudo e sem armadura no corpo'),
    ],
}

# ---------- (a equipe, novas) O LANCE DO BERÇO: dez builds nasciam sem três ordens próprias na primeira parada (as duas técnicas valem sozinhas, ou uma delas só serve depois da ferida). Estas ganham uma
# TERCEIRA, no Iniciante, na terceira vaga das quatro do nível 5: a ordem que pesa desde o primeiro turno. As outras já têm as três, contando o gesto da arma e a Guarda Fechada (novas.py)
LANCE = dict(tocaia='bote_tocaia', alabarda_ronda='varrida', mao_que_fecha='dedo_nervo', voz_torre='dardo_mana', riscador_torre='sinal_amarra', erva_ruim='cobranca', mao_folha='cipo_espinho', faca_frasco='dose_ruim',
             foice_curta='dedo_nervo', duelista_taverna='areia_olhos')
LANCE_GRAU = 0              # o lance nasce no Iniciante
for _bs in BUILDS.values():
    for _b in _bs: _b['lance'] = LANCE.get(_b['chave'])

# O QUE CADA TÉCNICA FAZ, NUMA FRASE DE LEIGO (a oferta e as ORDENS DE AGORA leem pela `faz`). Só o que o código faz: o número da frase é um buraco ({}) que a tabela das habilidades enche, no
# grau de quem a tem (FAZ_NUM: o campo e, se ele é um par, qual dos dois); a prova BN2 confere que toda técnica e toda habilidade de classe de luta tem a frase
FAZ = {
    'corte_fundo': 'o golpe acerta menos, mas abre um corte que sangra por {} rodadas', 'riposta': 'quem erra você por pouco leva um golpe de volta', 'corte_brasa': 'a lâmina acende: quem ela fere queima por {} rodadas',
    'passo_fantasma': 'golpeia e recua {} casas, sem levar golpe', 'arco_aco': 'um golpe só em até {} inimigos colados, mais fraco em cada um', 'varrida': 'o golpe pega também outro inimigo colado',
    'manter': 'quem entra no alcance da haste leva um golpe antes de chegar', 'estocada_longa': 'a ponta vai uma casa além do alcance e fere mais fundo', 'gancho': 'puxa o inimigo e o desequilibra, até ele cair',
    'guarda_ponta': 'a ponta em riste: até o próximo turno, cada um que chegar leva o golpe', 'rasteira': 'o golpe acerta menos, mas vai desequilibrando até ele cair',
    'tranco': 'o golpe que acerta tira o turno do inimigo', 'golpe_quebra': 'a armadura melhor que a sua arma protege menos', 'bigorna': 'a postura firme: mais Defesa, menos acerto',
    'giro_malho': 'bate em até {} colados, e empurra quem ele fere', 'empurrao': 'joga o inimigo {} casas para trás', 'pele_ferro': 'endurece até o próximo turno: mais Defesa, sem gastar ação',
    'mira_firme': 'gasta uma ação mirando, e o tiro seguinte acerta mais', 'tiro_firme': 'parado, o tiro acerta muito mais (não anda nesse turno)', 'tiro_andando': 'recua {} casas e atira no mesmo gesto, com menos força',
    'flecha_brasa': 'a flecha acesa: quem ela fere queima por {} rodadas', 'golpe_voto': 'gasta Mana, e o golpe que acertou fere mais', 'rito_veia': 'perde vida para o golpe e o feitiço ferirem mais, por {} turnos',
    'corrente': 'cada feitiço seguido sai mais forte, até ele bater ou andar', 'mana_curta': 'o primeiro feitiço de cada luta custa menos Mana', 'mao_rito': 'o feitiço longo que se perde devolve metade da Mana',
    'pe_lebre': 'recua {} casas de uma vez', 'teima': 'abaixo de metade da vida, acerta mais', 'brado': 'o grito põe medo em quem está perto', 'estanca': 'estanca o sangue e devolve um pouco de vida, em si ou em quem está colado',
    'sanha': 'a fúria: cada golpe que sangra o deixa mais forte, e a Defesa cai', 'trunfos': 'os dados guardados para o golpe que importa', 'roda': 'o malho no compasso: cada golpe seguido bate mais forte', 'vigilia': 'segura quem cai ao seu lado',
    'ferro_brasa': 'o ferro quente fecha todo o sangue, e dói', 'sopro_volta': 'levanta quem caiu ao seu lado',
}
FAZ_NUM = {'corte_fundo': ('filete', 1), 'corte_brasa': ('queima', 1), 'passo_fantasma': ('recua', None), 'arco_aco': ('alvos', None), 'giro_malho': ('alvos', None), 'empurrao': ('afasta', None), 'tiro_andando': ('anda', None),
           'flecha_brasa': ('queima', 1), 'rito_veia': ('turnos', None), 'pe_lebre': ('casas', None)}
_PC = lambda v: round(100 * v)      # (a equipe, catálogo) o campo que é fração sai em por cento
FAZ.update({                                                # (a equipe, catálogo) as duas que a luta não lia, e as que mudam com o grau
    'romper_linha': 'golpeia e passa para o outro lado dele: quem você atravessa ganha um golpe em você, e o seu próximo golpe nele vai pelas costas',
    'eco_golpe': 'a técnica que ferir você pode ficar no seu corpo: uma chance por luta de aprendê-la',
    'teima': 'abaixo de metade da vida, acerta mais (+{})', 'mana_curta': 'os primeiros feitiços de cada luta custam menos Mana (até {})', 'mao_rito': 'o feitiço longo que se perde devolve {}% da Mana',
    'vigilia': 'quem cai a até {} casas de você tem tempo: não morre na hora', 'corrente': 'cada feitiço seguido sai mais forte, até ele bater, andar ou cair',
})
FAZ_NUM.update({'teima': ('acerto', None), 'mana_curta': ('vezes', None), 'mao_rito': ('devolve', _PC), 'vigilia': ('casas', None)})
UMA_VEZ = ('tranco', 'varrida', 'brado', 'rito_veia', 'sanha')      # as de luta: a oferta o diz (na parada da luta, o que resta já o diz)


FAZ.update(TN.FRASE)        # (a equipe, novas) as técnicas novas e os gestos: a frase de cada um mora no tabelas_novas, ao lado dos números dela


def faz(k, grau=GRAU, oferta=False):
    """a frase da técnica no grau de quem a tem; `oferta`: com o "uma vez por luta" das que são de luta. '' se não há frase"""
    t = TN.frase(k, grau) or FAZ.get(k, '')                 # (a equipe, novas) a das técnicas novas e dos gestos traz os números do grau, ou da casa
    if k in FAZ_NUM:
        import tabelas_habilidades as H
        c, i = FAZ_NUM[k]; v = H.num(k, c, grau); v = i(v) if callable(i) else v[i] if i is not None else v; t = t.format(v)
        if v == 1: t = t.replace('1 turnos', '1 turno').replace('1 casas', '1 casa').replace('1 rodadas', '1 rodada')
    return ('uma vez por luta, ' if oferta and k in UMA_VEZ else '') + t


# A FAIXA DA PROVA (BN5), escrita ANTES de medir: cada build recém-nascida (humana, nível 5, com as técnicas e a classe) contra o humano do MESMO berço como ele nascia antes (a mão e as peças do
# berço, sem técnica nem classe), sozinhos, começando perto. A build de luta vence de 50% a 72% (nenhuma inútil, nenhuma dona do jogo; duas técnicas no Aprendiz valem, na tabela das Artes, de 2 a 15
# pontos, e a classe Comum mais uns poucos); a de ofício, de 30% a 72%. E contra o alvo comum a todas (o guarda recém-nascido de antes: espada, escudo e malha), nenhuma passa de 75%.
# A FORÇA DO BERÇO NA LUTA, na oferta (de cada 100 duelos contra o guarda de antes, a média das três builds): quem escolhe sabe onde começa. A BN5 confere a palavra com a medida
NA_LUTA = [(75, 'forte: a arma da família vence quase todo guarda'), (43, 'no meio: vale um guarda de igual para igual'), (28, 'abaixo do meio: um guarda ganha dele mais do que perde'), (0, 'fraco: um guarda quase sempre o vence, e ele escolhe a briga')]
BERCO_LUTA = dict(forja=0, caça=28, guarda=43, mercador=0, templo=0, nobre=75, torre=43, bruxa=28, druida=43, botica=0, rua=0)      # (a junção da etapa: com as únicas na luta o druida mede 49% contra o guarda, na média das três builds dele: é 'no meio', e não abaixo)
def na_luta(molde): return next(d for v, d in NA_LUTA if v == BERCO_LUTA[molde])


FAIXA_LUTA = (50, 72)
FAIXA_OFICIO = (30, 72)
FAIXA_GUARDA = 75


_UM = {'casas': 'casa', 'turnos': 'turno', 'rodadas': 'rodada', 'estados': 'estado', 'verdades': 'verdade', 'vezes': 'vez', 'degraus': 'degrau', 'filetes': 'filete', 'peças': 'peça', 'aliados': 'aliado', 'dias': 'dia',
       'blocos': 'bloco', 'doses': 'dose', 'pontos': 'ponto', 'golpes': 'golpe', 'usos': 'uso', 'inimigos': 'inimigo', 'ações': 'ação', 'horas': 'hora', 'lutas': 'luta', 'dados': 'dado', 'homens': 'homem', 'passos': 'passo'}


def no_degrau(t, g=0):
    """o texto do catálogo das únicas escreve os três degraus juntos ("+2 / +3 / +4"): fica só o número do degrau g (0 Recebida, 1 Firmada, 2 Plena). O "%" escrito só no último vale para os três
    ("15 / 25 / 33%" é 15%), e o número 1 leva a palavra seguinte ao singular ("1 / 1 / 2 casas" é 1 casa)"""
    n = r'([+−-]?\d+(?:[.,]\d+)?%?)'
    def um(m):
        x = m.group(max(0, min(2, g)) + 1); x += '%' if m.group(3).endswith('%') and not x.endswith('%') else ''; w = m.group(4) or ''
        return x + (' ' + _UM[w.strip()] if x.lstrip('+−-') == '1' and w.strip() in _UM else w)
    return re.sub(f'{n} / {n} / {n}( [a-zà-ú]+)?', um, t)


def tecs(b): return [_hab(x) for x in b['tec']]
def nos(b): return [x[1] for x in b['tec'] if isinstance(x, tuple)]


# (a equipe, novas) o que a pessoa nasce sabendo mandar: as duas técnicas (no GRAU) e o lance do berço, se a build tem um (no LANCE_GRAU). [(chave, grau)]
def ordens(b): return [(k, GRAU) for k in tecs(b)] + ([(b['lance'], LANCE_GRAU)] if b.get('lance') else [])


# ... e a frase MÍNIMA de cada uma, ao lado do nome na oferta curta (a MESA da criação, que o jogador lê no celular inteira: cabe em 13.000 bytes). Só palavra que o código cumpre; a frase com os números é a `faz`
CURTA = {
    'corte_fundo': 'deixa sangrando', 'riposta': 'revida quem erra', 'passo_fantasma': 'bate e recua', 'arco_aco': 'bate em volta', 'varrida': 'pega dois', 'manter': 'fere quem vem',
    'estocada_longa': 'alcança mais', 'gancho': 'puxa e derruba', 'guarda_ponta': 'fere quem chega', 'tranco': 'tira o turno', 'golpe_quebra': 'vence armadura', 'bigorna': 'mais Defesa',
    'giro_malho': 'bate em volta', 'empurrao': 'joga para longe', 'pele_ferro': 'mais Defesa, sem ação', 'mira_firme': 'espera e acerta mais', 'tiro_firme': 'parado, acerta mais', 'tiro_andando': 'recua e atira',
    'flecha_brasa': 'queima', 'golpe_voto': 'Mana vira dano', 'rito_veia': 'vida vira dano', 'corrente': 'feitiço cresce', 'mana_curta': 'poupa Mana', 'mao_rito': 'salva a Mana', 'pe_lebre': 'recua longe',
    'teima': 'ferido, acerta mais', 'estanca': 'fecha o sangue',
    'bote_tocaia': 'fere mais quem caiu', 'dedo_nervo': 'ele golpeia pior', 'dardo_mana': 'fere por 1 de Mana', 'sinal_amarra': 'prende no lugar', 'cobranca': 'fere quem o feriu', 'cipo_espinho': 'fere e puxa',
    'dose_ruim': 'corrói e atrapalha', 'areia_olhos': 'ele golpeia pior',
    'carvao_vivo': 'queima a 2 casas', 'correia_pe': 'laça e vai derrubando', 'veia_pedra': 'vence armadura', 'berro_feira': 'vários golpeiam pior', 'ajoelha': 'põe no chão', 'faca_costela': 'vence armadura',
    'duas_setas': 'dois tiros', 'virote_joga': 'joga para trás', 'ombrada': 'empurra e tonteia', 'agarrao': 'trava e desequilibra', 'cabecada': 'vai deixando tonto',      # (as que se aprendem no mundo: a linha "Ensinam aqui" da MESA as diz assim)
}
# as outras que alguém no mundo ensina (as velhas de arma, as Artes grandes, a cura, a fala, o trabalho): a linha "Ensinam aqui" diz de todas o que fazem
CURTA.update(
    sanha='fere, e fica mais forte', trunfos='guarda o dado para a hora', rasteira='vai derrubando', brado='põe medo em volta', romper_linha='golpeia e atravessa', corte_brasa='queima', lamina_vento='fere de longe',
    danca_laminas='dois golpes de luz', ciclone='corta todos em volta', lanca_luz='fere em linha', varrer_terra='derruba em volta', muro_pontas='ninguém chega sem se ferir', martelo_volta='o martelo voa e volta',
    trovao_malho='tira a ação em volta', golpe_terra='derruba em linha', tiro_certo='nem escudo para o tiro', chuva_setas='setas numa casa inteira', flecha_prende='prende no lugar',
    esquenta='cada paciente ajuda o outro', ferro_brasa='fecha o sangue com fogo', vigilia='quem cai perto tem tempo', fio_conversa='um pedido puxa o outro', lingua='regateia melhor', palavra_firme='pede duro e ofende menos',
    ameaca_surda='ameaça melhor', paciencia='o trabalho cansa menos', tempera_certa='uma obra do dia sai cheia', reparo='conserta mais por bloco', ajuste_fino='ajusta em menos tempo', colher_jeito='copia melhor o que viu')
def curta(k): return CURTA.get(k, '')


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
