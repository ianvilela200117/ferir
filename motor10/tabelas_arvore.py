"""tabelas_arvore.py — A ETAPA DOS RAMOS: a BUILD (as respostas do turno 42: 1c · 2a · 3b · 4a). Os números da build moram aqui; o `arvore.py` faz o resto.

Uma árvore por caminho (os 17). Cada árvore: três ramos de quatro degraus (I a IV), a FORQUILHA no degrau II (dois nós, um só, para a vida), o SELO no topo
(pede o degrau IV em dois ramos) e os CRUZAMENTOS entre duas árvores (pedem o degrau II nas duas).
Um nó faz uma de duas coisas (ou as duas):
  ('hab', CHAVE)          dá a habilidade do catálogo (29), nascida no grau do degrau (I Aprendiz, II Adepto, III Perito, IV Mestre; o apelão nasce Iniciante); ocupa vaga
  ('mod', GANCHO, N)      soma N num número que o motor lê (o gancho); não ocupa vaga. NENHUM NÓ MORTO: o que o teto engole vira outra coisa (o prumo acima de 5 vira cheio).
Os ganchos da luta valem, nas árvores de arma, só com a arma da família da árvore; nas outras, sempre.
(a etapa 310, as respostas 6c e 8b) AS ARTES: cada ramo das quatro árvores de arma tem dois nós a mais, `artes` = {2: a pequena, 4: a grande}. O nó de Arte é escolha, não troca: não
fecha a forquilha, não abre o degrau de cima e não conta para o selo nem para o cruzamento (`arte=True`)."""
import tabelas_habilidades as TH

PONTO_NIVEL = 1                  # 1c: cada nível dá 1 ponto livre (qualquer árvore em que haja mão; a primeira compra de uma árvore pede só o degrau I)
PONTO_MAO = 1                    # 1c: cada ponto de maestria no caminho (0 a 8) dá 1 ponto só para a árvore daquele caminho
CUSTO = {1: 1, 2: 2, 3: 3, 4: 4, 'selo': 5, 'cruz': 3}
MAO_PEDE = {1: 0, 2: 2, 3: 4, 4: 6}          # a maestria no caminho que cada degrau pede (Leigo, Iniciante, Treinado, Mestre)
GRAU_DO_DEGRAU = {1: 1, 2: 2, 3: 3, 4: 4}    # a habilidade nasce Aprendiz, Adepto, Perito, Mestre
GRAU_APELAO = 0                  # o apelão (a Roda) nasce Iniciante e sobe pelo uso
VAGAS_BASE, VAGAS_A_CADA = 4, 10             # 3b: 4 vagas, +1 a cada 10 níveis (até o turno 49; agora as FAIXAS)
# (o jogador, turno 49, a 6 mudada) os níveis baixos dão menos, os altos mais: (até o nível, pontos livres por nível como fração (num, den), níveis por vaga nova)
# no 5: 2 pontos e 4 vagas · no 100: 50 e 8 · no 150: 75 e 10 · no 300: 225 e 20 · no 500: 625 e 40 (as 17 árvores inteiras e os cruzamentos custam perto de 760)
FAIXAS = ((150, (1, 2), 25), (300, (1, 1), 15), (500, (2, 1), 10))
def _faixas(nivel):
    n = int(nivel or 0); lo = 0; pts = vg = 0
    for hi, (a, b), cada in FAIXAS:
        k = max(0, min(n, hi) - lo); pts += k * a // b; vg += k // cada; lo = hi
    return pts, vg
def livres_do_nivel(nivel): return _faixas(nivel)[0]
def vagas_do_nivel(nivel): return VAGAS_BASE + _faixas(nivel)[1]
def faixa_diz(nivel):
    n = int(nivel or 0); hi, (a, b), cada = next((f for f in FAIXAS if n < f[0]), FAIXAS[-1])
    return f"nesta faixa (até o nível {hi}): {'1 ponto livre a cada ' + str(b) + ' níveis' if b > 1 else ('1 ponto livre' if a == 1 else str(a) + ' pontos livres') + ' por nível'}, 1 vaga a cada {cada} níveis"
REFAZ = False                    # 4a: a escolha é para a vida (nada se desfaz)

GANCHOS_LUTA = ('acerto', 'defesa', 'dano', 'pv', 'folego', 'ini', 'coragem', 'firmeza', 'mana', 'conjura')
GANCHOS_FORA = ('soma', 'prumo', 'coleta', 'rastro', 'manha', 'fala', 'venda', 'compra', 'tratar')
GANCHOS_DO_CORPO = ('pv', 'mana', 'conjura')      # (a equipe, acertos) os da luta que são do corpo e não da mão: valem com qualquer arma, também os das árvores de arma (o Couro Grosso, o Calejo)
TETO = dict(acerto=4, defesa=4, dano=0.25, pv=0.20, folego=4, ini=10, coragem=6, firmeza=4, mana=10, conjura=4,
            soma=8, prumo=5, coleta=6, rastro=8, manha=8, fala=8, venda=0.15, compra=0.15, tratar=2)
GANCHO_DIZ = dict(acerto='acerto', defesa='Defesa', dano='dano', pv='PV máximo', folego='fôlego', ini='iniciativa', coragem='coragem', firmeza='Firmeza',
                  mana='Mana', conjura='Conjuração', soma='soma da obra', prumo='prumo', coleta='coleta', rastro='rastro', manha='manha', fala='fala',
                  venda='preço de venda', compra='desconto na compra', tratar='dias de repouso a menos ao tratar')


def H(k): return ('hab', k)
def M(g, n): return ('mod', g, n)
def N(chave, nome, *ef, diz=''): return dict(chave=chave, nome=nome, ef=list(ef), diz=diz)
def R(nome, i, a, b, iii, iv): return dict(nome=nome, nos={1: [i], 2: [a, b], 3: [iii], 4: [iv]})


ARVORES = {
 # ---------------- AS MÃOS DE ARMA ----------------
 'fio': dict(nome='o Fio', ramos=[
    R('a Lâmina', N('fio_corte', 'o Corte Fundo', H('corte_fundo')), N('fio_riposta', 'a Riposta', H('riposta')), N('fio_gume', 'o Gume Vivo', M('dano', .08)),
      N('fio_fresta', 'o Olho na Fresta', M('acerto', 1)), N('fio_sanha', 'a Sanha', H('sanha'))),
    R('a Dança', N('fio_pe', 'o Pé Leve', M('defesa', 1)), N('fio_lebre', 'o Pé de Lebre', H('pe_lebre')), N('fio_primeiro', 'o Primeiro Sangue', M('ini', 4)),
      N('fio_esgrima', 'o Fôlego de Esgrima', M('defesa', 1), M('folego', 1)), N('fio_trunfos', 'os Trunfos', H('trunfos'))),
    R('o Largo', N('fio_varrida', 'a Varrida', H('varrida')), N('fio_teima', 'a Teima', H('teima')), N('fio_couro', 'o Couro Grosso', M('pv', .06)),
      N('fio_peso', 'o Peso do Montante', M('dano', .03)), N('fio_brado', 'o Brado de Guerra', H('brado')))],
    selo=N('fio_selo', 'a Lâmina que Lê', M('acerto', 1), M('defesa', 1), M('ini', 2))),      # (turno 48) o dano .05 → a iniciativa 2: a AR2 do Fio ficava na beira do teto (+37,5 a +43)
 'haste': dict(nome='a Haste', ramos=[
    R('o Alcance', N('haste_manter', 'o Manter à Distância', H('manter')), N('haste_ponta', 'a Ponta Certa', M('acerto', 1)), N('haste_guarda', 'a Guarda Longa', M('defesa', 1)),
      N('haste_primeiro', 'o Primeiro Toque', M('ini', 4)), N('haste_estocada', 'a Estocada Funda', M('dano', .08))),
    R('o Derrubar', N('haste_rasteira', 'a Rasteira', H('rasteira')), N('haste_tranco', 'o Tranco de Luta', H('tranco')), N('haste_varrida', 'a Varrida', H('varrida')),
      N('haste_mao', 'a Mão Firme', M('acerto', 1)), N('haste_trunfos', 'os Trunfos', H('trunfos'))),
    R('a Muralha', N('haste_bigorna', 'a Guarda de Bigorna', H('bigorna')), N('haste_vigilia', 'a Vigília', H('vigilia')), N('haste_teima', 'a Teima', H('teima')),
      N('haste_chao', 'o Pé no Chão', M('pv', .06)), N('haste_brado', 'o Brado de Guerra', H('brado')))],
    selo=N('haste_selo', 'a Linha que Não Passa', M('defesa', 1), M('acerto', 1), M('coragem', 2))),
 'peso': dict(nome='o Peso', ramos=[
    R('a Roda', N('peso_batida', 'a Batida Firme', M('acerto', 1)), N('peso_larga', 'a Roda Larga', M('dano', .06)), N('peso_sanha', 'a Sanha', H('sanha')),
      N('peso_folego', 'o Fôlego de Malho', M('folego', 2)), N('peso_roda', 'a Roda do Malho', H('roda'))),
    R('o Tranco', N('peso_tranco', 'o Tranco de Luta', H('tranco')), N('peso_quebra', 'o Golpe de Quebra', H('golpe_quebra')), N('peso_rasteira', 'a Rasteira', H('rasteira')),
      N('peso_mao', 'a Mão Pesada', M('acerto', 1)), N('peso_trunfos', 'os Trunfos', H('trunfos'))),
    R('a Bigorna', N('peso_bigorna', 'a Guarda de Bigorna', H('bigorna')), N('peso_teima', 'a Teima', H('teima')), N('peso_calejo', 'o Calejo', M('pv', .06)),
      N('peso_chao', 'o Chão Firme', M('defesa', 1)), N('peso_brado', 'o Brado de Guerra', H('brado')))],
    selo=N('peso_selo', 'o Martelo que Decide', M('dano', .03), M('acerto', 1), M('pv', .02))),      # (o conferente do catálogo) eram +6% e +4%: com 46.000 lutas a árvore cheia do Peso segurava a arma uma categoria acima em 54,8% (a AR3 pede 55)
 'tiro': dict(nome='o Tiro', ramos=[
    R('a Mira', N('tiro_mira', 'a Mira Firme', H('mira_firme')), N('tiro_olho', 'o Olho Certo', M('acerto', 1)), N('tiro_ponta', 'a Ponta Funda', M('dano', .07)),
      N('tiro_primeiro', 'o Primeiro Tiro', M('ini', 3)), N('tiro_trunfos', 'os Trunfos', H('trunfos'))),      # (a equipe, acertos) o dano .08 → .07 e a iniciativa 4 → 3: a iniciativa das árvores de arma não valia, e quando passou a valer a Mira encostou no teto da AR1 (+29,2 a +30,2)
    R('o Passo', N('tiro_passo', 'o Passo Atrás', M('defesa', 1)), N('tiro_lebre', 'o Pé de Lebre', H('pe_lebre')), N('tiro_folego', 'o Fôlego Curto', M('folego', 1)),
      N('tiro_sombra', 'a Sombra', M('defesa', 1)), N('tiro_teima', 'a Teima', H('teima'))),
    R('o Caçador', N('tiro_rastro', 'o Rastro do Tiro', M('rastro', 2)), N('tiro_corte', 'o Tiro que Corta', M('dano', .06)), N('tiro_calma', 'a Calma', M('coragem', 2), M('acerto', 1)),
      N('tiro_frio', 'o Sangue Frio', M('firmeza', 1), M('ini', 2)), N('tiro_ultimo', 'o Último Tiro', M('dano', .08)))],
    selo=N('tiro_selo', 'o Olho de Gavião', M('acerto', 1), M('dano', .06), M('ini', 2))),
 # ---------------- OS OFÍCIOS ----------------
 'forja': dict(nome='a Forja', ramos=[
    R('a Liga', N('forja_olho', 'o Olho de Matéria', M('soma', 1)), N('forja_dura', 'a Liga Dura', M('soma', 2), diz='a peça sai mais vezes na categoria de cima'),
      N('forja_leve', 'a Liga Leve', M('prumo', 2), diz='a peça sai com mais efeitos'), N('forja_reparo', 'a Mão de Reparo', H('reparo')), N('forja_nucleo', 'o Fogo do Núcleo', M('soma', 2))),
    R('a Têmpera', N('forja_tempera', 'a Têmpera Certa', H('tempera_certa')), N('forja_malho', 'o Malho Quente', H('malho_quente')), N('forja_paciencia', 'a Paciência', H('paciencia')),
      N('forja_prumo', 'o Prumo da Têmpera', M('prumo', 1)), N('forja_brasa', 'a Brasa Viva', M('soma', 2))),
    R('o Gume', N('forja_ajuste', 'o Ajuste Fino', H('ajuste_fino')), N('forja_brio', 'o Brio de Oficina', H('brio')), N('forja_ferro', 'o Ferro em Brasa', H('ferro_brasa')),
      N('forja_mao', 'a Mão Certa', M('soma', 1)), N('forja_assinatura', 'a Assinatura', M('prumo', 2)))],
    selo=N('forja_selo', 'a Mão de Mestre Ferreiro', M('soma', 3))),
 'couro': dict(nome='o Couro', ramos=[
    R('o Curtume', N('couro_olho', 'o Olho de Pele', M('soma', 1)), N('couro_grosso', 'o Couro Grosso', M('soma', 2)), N('couro_fino', 'o Couro Fino', M('prumo', 2)),
      N('couro_paciencia', 'a Paciência', H('paciencia')), N('couro_curtido', 'o Curtido Velho', M('soma', 2))),
    R('a Costura', N('couro_ajuste', 'o Ajuste Fino', H('ajuste_fino')), N('couro_malho', 'a Mão Quente', H('malho_quente')), N('couro_reparo', 'a Mão de Reparo', H('reparo')),
      N('couro_ponto', 'o Ponto Certo', M('prumo', 1)), N('couro_mestre', 'a Costura de Mestre', M('soma', 2))),
    R('o Corpo', N('couro_pv', 'o Couro na Pele', M('pv', .04)), N('couro_defesa', 'a Peça Justa', M('defesa', 1)), N('couro_folego', 'a Peça Leve', M('folego', 1)),
      N('couro_brio', 'o Brio de Oficina', H('brio')), N('couro_calejo', 'o Calejo', M('pv', .06)))],
    selo=N('couro_selo', 'a Pele de Mestre', M('soma', 3))),
 'caça': dict(nome='a Caça', ramos=[
    R('o Rastro', N('caca_rastro', 'o Olho de Rastro', M('rastro', 2)), N('caca_fundo', 'o Rastro Fundo', M('rastro', 3)), N('caca_noite', 'o Olho da Noite', M('ini', 4)),
      N('caca_vento', 'o Vento a Favor', M('rastro', 2)), N('caca_mestre', 'o Rastro de Mestre', M('rastro', 3))),
    R('o Bote', N('caca_bote', 'o Bote', M('ini', 3)), N('caca_mira', 'a Mira Firme', H('mira_firme')), N('caca_corte', 'o Corte Fundo', H('corte_fundo')),
      N('caca_presa', 'a Presa Certa', M('acerto', 1)), N('caca_trunfos', 'os Trunfos', H('trunfos'))),
    R('o Ermo', N('caca_couro', 'a Pele do Ermo', M('pv', .04)), N('caca_coleta', 'a Mão do Ermo', M('coleta', 2)), N('caca_lebre', 'o Pé de Lebre', H('pe_lebre')),
      N('caca_calma', 'a Calma do Mato', M('coragem', 2)), N('caca_teima', 'a Teima', H('teima')))],
    selo=N('caca_selo', 'o Caçador do Ermo', M('rastro', 2), M('acerto', 1))),
 'coleta': dict(nome='a Coleta', ramos=[
    R('a Mão', N('coleta_mao', 'a Mão que Acha', M('coleta', 1)), N('coleta_funda', 'a Mão Funda', M('coleta', 2)), N('coleta_olho', 'o Olho de Veio', M('rastro', 2)),
      N('coleta_braco', 'o Braço de Mina', M('coleta', 1)), N('coleta_mestre', 'a Mão de Mestre', M('coleta', 2))),
    R('o Corpo', N('coleta_pv', 'o Corpo de Mina', M('pv', .04)), N('coleta_folego', 'o Fôlego de Pá', M('folego', 1)), N('coleta_calejo', 'o Calejo', M('pv', .04)),
      N('coleta_teima', 'a Teima', H('teima')), N('coleta_rocha', 'a Rocha', M('pv', .06))),
    R('o Ermo', N('coleta_calma', 'a Calma da Gruta', M('coragem', 2)), N('coleta_lebre', 'o Pé de Lebre', H('pe_lebre')), N('coleta_vigilia', 'a Vigília', H('vigilia')),
      N('coleta_ini', 'o Ouvido de Gruta', M('ini', 3)), N('coleta_venda', 'o Olho de Preço', M('venda', .05)))],
    selo=N('coleta_selo', 'o que a Terra Dá', M('coleta', 2))),
 'comércio': dict(nome='o Comércio', ramos=[
    R('a Banca', N('com_venda', 'a Banca Cheia', M('venda', .03)), N('com_lingua', 'a Língua de Feira', H('lingua')), N('com_compra', 'o Olho de Compra', M('compra', .04)),
      N('com_preco', 'o Preço Certo', M('venda', .04)), N('com_mestre', 'o Mercador', M('venda', .05), M('compra', .03))),
    R('a Palavra', N('com_fio', 'o Fio da Conversa', H('fio_conversa')), N('com_firme', 'a Palavra Firme', H('palavra_firme')), N('com_fala', 'a Boa Lábia', M('fala', 2)),
      N('com_voz', 'a Voz Mansa', M('fala', 2)), N('com_ouro', 'a Língua de Ouro', M('fala', 3))),
    R('a Estrada', N('com_calma', 'a Calma de Feira', M('coragem', 2)), N('com_lebre', 'o Pé de Lebre', H('pe_lebre')), N('com_vigilia', 'a Vigília', H('vigilia')),
      N('com_ini', 'o Olho de Estrada', M('ini', 3)), N('com_compra2', 'o Penhor Bom', M('compra', .05)))],
    selo=N('com_selo', 'o Nome de Praça', M('venda', .03), M('fala', 2))),
 'cura': dict(nome='a Cura', ramos=[
    R('a Mão', N('cura_estanca', 'a Mão que Estanca', H('estanca')), N('cura_esquenta', 'a Mão que Esquenta', H('esquenta')), N('cura_trato', 'o Trato de Campo', H('trato')),
      N('cura_dias', 'a Ferida Limpa', M('tratar', .5)), N('cura_sopro', 'o Sopro de Volta', H('sopro_volta'))),
    R('a Vigília', N('cura_vigilia', 'a Vigília', H('vigilia')), N('cura_ferro', 'o Ferro em Brasa', H('ferro_brasa')), N('cura_calma', 'a Calma do Leito', M('firmeza', 1), M('coragem', 2)),
      N('cura_pv', 'o Corpo Cuidado', M('pv', .05)), N('cura_dias2', 'o Leito Curto', M('tratar', .5))),
    R('a Erva', N('cura_coleta', 'a Mão de Erva', M('coleta', 1)), N('cura_fala', 'a Palavra que Acalma', M('fala', 2)), N('cura_venda', 'o Unguento', M('venda', .04)),
      N('cura_mana', 'o Fôlego da Cura', M('mana', 2)), N('cura_mestre', 'a Mão de Curandeiro', M('tratar', .5), M('venda', .03)))],
    selo=N('cura_selo', 'a Mão que Devolve', M('tratar', 1))),
 'alquimia': dict(nome='a Alquimia', ramos=[
    R('a Leva', N('alq_olho', 'o Olho de Frasco', M('soma', 1)), N('alq_dura', 'a Leva Forte', M('soma', 2)), N('alq_medida', 'a Medida Funda', M('soma', 1), M('coleta', 1)),      # (a equipe, acertos) dava +2 de prumo, que a leva e a gravação não têm (só a peça da forja e do couro): era nó morto
      N('alq_mao', 'a Mão de Leva', M('soma', 1)), N('alq_mestre', 'o Alambique de Mestre', M('soma', 2))),
    R('a Erva', N('alq_coleta', 'a Mão de Erva', M('coleta', 1)), N('alq_venda', 'o Frasco Vendido', M('venda', .04)), N('alq_compra', 'a Erva Barata', M('compra', .04)),
      N('alq_rastro', 'o Olho de Brejo', M('rastro', 2)), N('alq_fala', 'o Boticário', M('fala', 2))),
    R('o Corpo', N('alq_pv', 'o Corpo Curtido', M('pv', .04)), N('alq_firmeza', 'o Sangue Amargo', M('firmeza', 1)), N('alq_mana', 'o Vapor', M('mana', 2)),
      N('alq_paciencia', 'a Medida Certa', H('medida_certa')), N('alq_calejo', 'o Calejo do Veneno', M('pv', .05)))],
    selo=N('alq_selo', 'a Pedra do Boticário', M('soma', 3))),
 'encanto': dict(nome='o Encanto', ramos=[
    R('a Runa', N('enc_olho', 'o Olho de Runa', M('soma', 1)), N('enc_funda', 'a Runa Funda', M('soma', 2)), N('enc_traco', 'o Traço Largo', M('soma', 1), M('venda', .02)),      # (a equipe, acertos) idem
      N('enc_mao', 'a Mão de Runa', M('soma', 1)), N('enc_mestre', 'a Mesa de Mestre', M('soma', 2))),
    R('a Mana', N('enc_mana', 'o Poço', M('mana', 2)), N('enc_curta', 'a Mana Curta', H('mana_curta')), N('enc_rito', 'a Mão no Rito', H('mao_rito')),
      N('enc_conjura', 'o Traço no Ar', M('conjura', 1)), N('enc_corrente', 'a Corrente', H('corrente'))),
    R('a Guarda', N('enc_firmeza', 'a Runa de Guarda', M('firmeza', 1)), N('enc_def', 'o Escudo de Runa', M('defesa', 1)), N('enc_venda', 'a Peça Gravada', M('venda', .04)),
      N('enc_calma', 'a Mente Quieta', M('coragem', 2)), N('enc_firme2', 'a Pele de Runa', M('firmeza', 1), M('pv', .04)))],
    selo=N('enc_selo', 'o Gravador', M('soma', 2), M('conjura', 1))),
 'manha': dict(nome='a Manha', ramos=[
    R('a Sombra', N('manha_dedo', 'o Dedo Leve', M('manha', 2)), N('manha_fundo', 'a Sombra Funda', M('manha', 3)), N('manha_surda', 'a Ameaça Surda', H('ameaca_surda')),
      N('manha_ini', 'o Primeiro a Ver', M('ini', 4)), N('manha_mestre', 'a Mão de Gato', M('manha', 3))),
    R('a Faca', N('manha_corte', 'o Corte Fundo', H('corte_fundo')), N('manha_riposta', 'a Riposta', H('riposta')), N('manha_trunfos', 'os Trunfos', H('trunfos')),
      N('manha_fresta', 'a Fresta', M('acerto', 1)), N('manha_sanha', 'a Sanha', H('sanha'))),
    R('a Lábia', N('manha_fala', 'a Lábia', M('fala', 2)), N('manha_compra', 'o Preço Torto', M('compra', .05)), N('manha_venda', 'o Receptador', M('venda', .05)),
      N('manha_lebre', 'o Pé de Lebre', H('pe_lebre')), N('manha_ouro', 'a Língua de Cobra', M('fala', 3)))],
    selo=N('manha_selo', 'o Ninguém Viu', M('manha', 3), M('defesa', 1))),
 # ---------------- AS TRADIÇÕES ----------------
 'arcano': dict(nome='o Arcano', ramos=[
    R('a Corrente', N('arc_corrente', 'a Corrente', H('corrente')), N('arc_conjura', 'a Palavra Certa', M('conjura', 1)), N('arc_mana', 'o Poço Fundo', M('mana', 3)),
      N('arc_conj2', 'a Mão de Mago', M('conjura', 1)), N('arc_conj3', 'o Verbo', M('conjura', 1), M('mana', 2))),
    R('o Rito', N('arc_curta', 'a Mana Curta', H('mana_curta')), N('arc_rito', 'a Mão no Rito', H('mao_rito')), N('arc_mana2', 'o Fôlego Arcano', M('mana', 3)),
      N('arc_firme', 'a Mente Firme', M('firmeza', 1)), N('arc_ini', 'o Primeiro Verbo', M('ini', 4))),
    R('a Guarda', N('arc_def', 'o Escudo Arcano', M('defesa', 1)), N('arc_pv', 'a Carne Teimosa', M('pv', .05)), N('arc_lebre', 'o Pé de Lebre', H('pe_lebre')),
      N('arc_firme2', 'a Guarda do Verbo', M('firmeza', 1)), N('arc_calma', 'a Calma do Mago', M('coragem', 2), M('defesa', 1)))],
    selo=N('arc_selo', 'o Mago de Nome', M('conjura', 1), M('mana', 3))),
 'fé': dict(nome='a Fé', ramos=[
    R('o Voto', N('fe_voto', 'o Golpe de Voto', H('golpe_voto')), N('fe_conjura', 'a Prece Certa', M('conjura', 1)), N('fe_mana', 'o Fôlego da Prece', M('mana', 3)),
      N('fe_acerto', 'o Braço do Voto', M('acerto', 1)), N('fe_brado', 'o Brado de Guerra', H('brado'))),
    R('a Mão', N('fe_bencao', 'a Bênção', M('firmeza', 1), M('coragem', 2)), N('fe_estanca', 'a Mão que Estanca', H('estanca')), N('fe_sopro', 'o Sopro de Volta', H('sopro_volta')),
      N('fe_tratar', 'a Mão Benta', M('tratar', .5)), N('fe_vigilia', 'a Vigília', H('vigilia'))),
    R('a Palavra', N('fe_fala', 'a Palavra do Altar', M('fala', 2)), N('fe_firme', 'a Fé que Segura', M('firmeza', 1)), N('fe_calma', 'a Coragem da Fé', M('coragem', 3)),
      N('fe_pv', 'o Corpo Bento', M('pv', .05)), N('fe_firme2', 'a Muralha da Fé', M('firmeza', 1), M('coragem', 2)))],
    selo=N('fe_selo', 'o Santo da Vila', M('conjura', 1), M('firmeza', 1))),
 'verde': dict(nome='o Verde', ramos=[
    R('a Seiva', N('verde_conjura', 'a Raiz Certa', M('conjura', 1)), N('verde_mana', 'a Seiva Funda', M('mana', 3)), N('verde_corrente', 'a Corrente', H('corrente')),
      N('verde_conj2', 'a Voz do Mato', M('conjura', 1)), N('verde_rito', 'a Mão no Rito', H('mao_rito'))),
    R('o Ermo', N('verde_rastro', 'o Olho do Mato', M('rastro', 2)), N('verde_coleta', 'a Mão de Erva', M('coleta', 2)), N('verde_ini', 'o Ouvido do Mato', M('ini', 4)),
      N('verde_lebre', 'o Pé de Lebre', H('pe_lebre')), N('verde_coleta2', 'o Ermo que Dá', M('coleta', 2))),
    R('a Casca', N('verde_pv', 'a Casca', M('pv', .05)), N('verde_trato', 'o Trato de Campo', H('trato')), N('verde_firme', 'a Raiz Funda', M('firmeza', 1)),
      N('verde_tratar', 'o Chá Certo', M('tratar', .5)), N('verde_teima', 'a Teima', H('teima')))],
    selo=N('verde_selo', 'o Guarda do Ermo', M('conjura', 1), M('pv', .04))),
 'pacto': dict(nome='o Pacto', ramos=[
    R('a Veia', N('pacto_rito', 'o Rito de Veia', H('rito_veia')), N('pacto_conjura', 'a Dívida Certa', M('conjura', 1)), N('pacto_mana', 'o Sangue que Paga', M('mana', 3)),
      N('pacto_dano', 'a Veia Aberta', M('dano', .06)), N('pacto_sanha', 'a Sanha', H('sanha'))),
    R('o Preço', N('pacto_curta', 'a Mana Curta', H('mana_curta')), N('pacto_mao', 'a Mão no Rito', H('mao_rito')), N('pacto_corrente', 'a Corrente', H('corrente')),
      N('pacto_conj2', 'o Nome Secreto', M('conjura', 1)), N('pacto_firme', 'a Alma Vendida Caro', M('firmeza', 2))),
    R('a Sombra', N('pacto_ameaca', 'a Ameaça Surda', H('ameaca_surda')), N('pacto_manha', 'o Olho Torto', M('manha', 2)), N('pacto_fala', 'a Voz do Pacto', M('fala', 2)),
      N('pacto_pv', 'a Carne Paga', M('pv', .05)), N('pacto_teima', 'a Teima', H('teima')))],
    selo=N('pacto_selo', 'o Credor', M('conjura', 1), M('dano', .05))),
}

# AS ARTES (a etapa 310): a linha de cada uma mora no tabelas_habilidades.ARTES (o motor é por dados); daqui sai só o nó: `arte_CHAVE`, no degrau II a pequena, no IV a grande
for _k, _h in TH.ARTES.items():
    if _h.get('arvore') not in ARVORES: continue            # (a equipe, novas e catálogo) a que não mora em árvore nenhuma (o Agarrão, a Cabeçada, o Romper a Linha, o gesto da arma) não tem nó
    ARVORES[_h['arvore']]['ramos'][_h['ramo']].setdefault('artes', {})[_h.get('degrau') or (2 if _h['porte'] == 'pequena' else 4)] = dict(N('arte_' + _k, _h['nome'], H(_k)), arte=True)      # (a equipe, novas) o `degrau` da linha, quando ela o diz

# OS CRUZAMENTOS: pedem o degrau II (um nó de degrau 2 ou mais) nas duas árvores; custam CUSTO['cruz']
CRUZAMENTOS = [
    dict(arvores=('forja', 'peso'), **N('x_forja_peso', 'Quem Forja Sabe Bater', M('acerto', 1), M('dano', .04))),
    dict(arvores=('forja', 'fio'), **N('x_forja_fio', 'O Gume de Casa', M('acerto', 1), M('dano', .04))),
    dict(arvores=('forja', 'haste'), **N('x_forja_haste', 'A Haste Bem Posta', M('acerto', 1), M('defesa', 1))),
    dict(arvores=('forja', 'comércio'), **N('x_forja_com', 'O Ferreiro de Banca', M('venda', .05), M('soma', 1))),
    dict(arvores=('forja', 'coleta'), **N('x_forja_coleta', 'O Metal que Ele Tirou', M('soma', 1), M('coleta', 1))),
    dict(arvores=('couro', 'caça'), **N('x_couro_caca', 'A Pele que Ele Caçou', M('soma', 1), M('rastro', 2))),
    dict(arvores=('tiro', 'caça'), **N('x_tiro_caca', 'O Tiro do Mato', M('acerto', 1), M('ini', 3))),
    dict(arvores=('fé', 'cura'), **N('x_fe_cura', 'A Mão Santa', M('tratar', .5), M('conjura', 1))),
    dict(arvores=('fé', 'peso'), **N('x_fe_peso', 'O Malho do Voto', M('acerto', 1), M('firmeza', 1))),
    dict(arvores=('verde', 'caça'), **N('x_verde_caca', 'O Ermo é Casa', M('rastro', 2), M('pv', .04))),
    dict(arvores=('verde', 'cura'), **N('x_verde_cura', 'A Erva que Sara', M('tratar', .5), M('coleta', 1))),
    dict(arvores=('manha', 'comércio'), **N('x_manha_com', 'O Negócio Torto', M('venda', .05), M('compra', .05))),
    dict(arvores=('manha', 'fio'), **N('x_manha_fio', 'A Faca no Escuro', M('ini', 4), M('dano', .04))),
    dict(arvores=('arcano', 'encanto'), **N('x_arc_enc', 'O Verbo Gravado', M('conjura', 1), M('soma', 1))),
    dict(arvores=('alquimia', 'cura'), **N('x_alq_cura', 'O Remédio Certo', M('tratar', .5), M('soma', 1))),
    dict(arvores=('alquimia', 'pacto'), **N('x_alq_pacto', 'O Sangue Destilado', M('mana', 3), M('firmeza', 1))),
    dict(arvores=('pacto', 'fio'), **N('x_pacto_fio', 'A Lâmina que Cobra', M('dano', .05), M('acerto', 1))),
    dict(arvores=('haste', 'peso'), **N('x_haste_peso', 'O Muro de Ferro', M('defesa', 1), M('pv', .04))),
    dict(arvores=('coleta', 'caça'), **N('x_coleta_caca', 'O Homem do Ermo', M('coleta', 1), M('rastro', 2))),
    dict(arvores=('comércio', 'cura'), **N('x_com_cura', 'O Boticário da Praça', M('venda', .04), M('fala', 2))),
]
