"""tabelas_marcas_var.py — MOTOR 10, A ETAPA DA VARIEDADE, área 2 (parte 3): A MARCA DE CADA CATEGORIA e O SORTEIO QUE A MATÉRIA PUXA (o desenho: projeto/etapa_variedade/areas/02_efeitos.md, §3 e §4).
Quem faz é marcas_var.py. O que é segredo mora em tabelas_segredo.EFEITOS.

As cinco perguntas (DESENHO §0):
  1. O que o jogador faz de diferente? Escolhe o que a peça lembra e o que ela esquece; dá nome (ou raspa); gasta uma ação e um dia num decreto que também o prende; muda uma guerra estando lá; e escolhe a
     matéria pensando no efeito que ela chama.
  2. O que custa? Toda lembrança tem um `cobra`, todo nome também; o decreto vale para os dois lados, e quem foge dele perde a peça por 28 dias; a presença cobra do lugar.
  3. Qual é a resposta do mundo? Está escrita em `resposta`, e vale para quem usa contra o jogador: feito novo por cima, raspar o nome, esperar três rodadas ou derrubar o dono, tirá-lo do lugar.
  4. Quem mais quer? O desafeto de quem ele guardou, o rival pela ferramenta que tem mão, o parente do morto, os reinos (a Mítica).
  5. O mundo usa também? Sim: a mesma lista, os mesmos dez nomes, a virada que os dá, o robô que dita, a Mítica usada a cada 28 dias."""

# ---------- a Rara lembra (peca/IID.lembra = {k, com, dia}). `peca`: em que peça fica primeiro. Só um por peça; feito novo pergunta
LEMBRAM = (2, 4)          # Rara e Única (a Lendária e a maior só guardam a que já tinham)
LEMBRANCAS = {
    'o_bicho': dict(nome='o cheiro', peca='arma', quando='o dono derrubou o terceiro da mesma espécie', faz='ao abrir luta com ela, vê-se o que ela traz e o que teme', cobra='ela também o reconhece, e vai primeiro nele'),
    'a_guarda': dict(nome='o ombro', peca='escudo', quando='levou um golpe no lugar de alguém com nome', faz='essa pessoa ouve um pedido dele como se fosse um degrau menor, uma vez a cada 28 dias', cobra='quem quer mal a ela passa a querer mal a ele'),
    'a_queda': dict(nome='o chão', peca='armadura', quando='caiu com ela e viveu', faz='uma vez por luta, abaixo de um quarto do PV, recua até 2 casas sem golpe livre (`chamar chão`)', cobra='quem o derrubou a reconhece, e nada dele o assusta mais'),
    'a_vergonha': dict(nome='a mancha', peca='arma', quando='matou quem se rendeu, ou fugiu com um dos seus caído', faz='gente de estrada se rende mais cedo (a partir de 40% do PV)', cobra='quem é honesto e a vê fala com ele um degrau abaixo'),
    'o_dono_antigo': dict(nome='a saudade', peca=None, quando='passou de um morto a outro que o conheceu', faz='quem amou o morto a reconhece e conta uma coisa dele, uma vez por pessoa', cobra='essa gente pode pedi-la de volta, e negar pesa'),
    'a_obra': dict(nome='a mão', peca='ferramenta', quando='dela saiu a primeira peça de uma categoria', faz='uma vez a cada 28 dias, a falha que perderia a matéria só perde metade', cobra='o rival paga por ela mais do que vale, ou manda buscar'),
}
BICHOS_LEMBRA = 3; MES = 28; DEGRAU = 6                    # um degrau da fala são 6 (tabelas_habilidades.FALA_DEGRAUS)
QUEDA = dict(pv=0.25, casas=2); VERGONHA_PV = 0.40
HONESTOS = ('guarda', 'capitão', 'sacerdote', 'curandeiro', 'benzedeira', 'lavrador', 'ancião')      # quem vira a cara para a mancha (até a área 14 dizer quem é honesto de verdade)
RIVAL_PAGA = 1.5; BUSCA = dict(espera=7, chance=0.35); PEDE_VOLTA = dict(dias=28, peso=-3)
AMA = 4                                                    # a opinião com que se ama um morto (ou qualquer laço com ele)

# ---------- a Única tem nome (oculto['singular/K'] = IID). São dez
SINGULARES = {
    'volta': dict(nome='a que Volta', ess='passagem', faz='ao amanhecer está onde o dono a guarda, tenha ido parar onde for (até 3 dias de estrada)', cobra='não se vende: volta também de quem pagou, e quem compra sabe'),
    'testemunha': dict(nome='a que Repete', ess='som', faz='repete, na voz de quem falou, a última frase dita antes de ela ferir', cobra='repete para qualquer um que a pegue'),
    'abre': dict(nome='a que Abre', ess='luz', faz='uma vez a cada 7 dias, abre uma porta, cela, arca ou algema fechada', cobra='nada do dono fica trancado enquanto ela está com ele'),
    'poupa': dict(nome='a que Poupa', ess='elo', faz='escolhida uma pessoa pelo nome, não a fere nunca, em mão nenhuma', cobra='a escolha é uma na vida do dono, e essa pessoa não o teme'),
    'hospeda': dict(nome='a que Hospeda', ess='terra', faz='quem dorme debaixo do mesmo pano ou teto que ela não é achado por quem o procura', cobra='o dono não pode negar teto a quem pede'),
    'pesa': dict(nome='a que Pesa', ess='mente', faz='quem a segura não consegue mentir', cobra='vale para o dono'),
    'aponta': dict(nome='a que Aponta', ess='sangue', faz='depois de provar o sangue de alguém, vira-se para onde ele está, por 28 dias', cobra='sem sangue novo, aponta para quem é do sangue do dono, à vista de todos'),
    'herda': dict(nome='a que Herda', ess='tempo', faz='empresta a melhor técnica de luta do último dono morto, um dia de luta por vez', cobra='o dono sonha com ele: 1 de cansaço quando a usou'),
    'reparte': dict(nome='a que Reparte', ess='fome', faz='uma vez a cada 7 dias, dá de comer a um lugar inteiro por um dia', cobra='o dono não sente gosto de nada: prato nenhum lhe faz bem'),
    'guarda_luto': dict(nome='a que Vela', ess='silêncio', faz='na mão de quem enterra, o morto não se levanta nem é chamado, nunca (o de uma cova, ou os de uma sala funda já limpa); e na luta, com o dono de pé, nenhum corpo se ergue', cobra='no dia em que há alegria na casa, não sai da bainha'),
}
SOLTO = 28; ABRE_CADA = 7; REPARTE_CADA = 7; APONTA_DIAS = 28; VOLTA_BLOCOS = 18      # 3 dias de estrada
ARCA_ABERTA = dict(chance=0.25, parte=(0.03, 0.10), teto=40)      # o que a que Abre deixa sair da casa do dono (a cada 28 dias)
TETO = dict(chance=0.25, comida=2)                         # quem pede teto a quem tem a que Hospeda (a cada 7 dias)

# ---------- a Lendária dita um decreto (peca/IID.dec = K)
DEC_RODADAS = 3; DEC_DORME = 28; DEC_SALA = 28
DECRETOS = {
    'ninguem_foge': dict(nome='Ninguém Foge', ess='espinho', faz='ninguém foge, salta nem some', sala='ninguém deixa o lugar antes do fim da conversa'),
    'so_aco': dict(nome='Só o Aço', ess='vazio', faz='nenhum feitiço, elixir nem poder de núcleo', sala='runa, tranca e ilusão se apagam'),
    'um_por_um': dict(nome='Um Por Um', ess='elo', faz='o primeiro que cada um golpeia é o seu par; golpe fora do par vale metade', sala='um duelo pedido não se recusa sem perder o nome'),
    'ninguem_morre': dict(nome='Ninguém Morre Aqui', ess='vida', faz='quem chega a zero cai vivo e firme, dos dois lados', sala='doente e ferido passam a noite'),
    'meio_dia': dict(nome='Meio-Dia', ess='luz', faz='nada se esconde: técnica, peça, feitiço, emboscada, dos dois lados', sala='a mentira dita em voz alta falha, a do dono também'),
    'sem_ordem': dict(nome='Cada Um Sabe de Si', ess='silêncio', faz='nenhuma ordem, brado nem guarda: cada um age sozinho', sala='ninguém fala por outro: o senhor responde sem o conselheiro'),
    'pe_no_chao': dict(nome='Pé no Chão', ess='terra', faz='ninguém muda de casa, por vontade ou empurrão', sala='ninguém é expulso, preso nem levado'),
    'quem_fere_sangra': dict(nome='Quem Fere Sangra', ess='sangue', faz='todo golpe que fere tira de quem o deu um quarto do que tirou', sala='quem levanta a mão primeiro sangra, e todos veem'),
}
FORA_DO_PAR = 0.5; SANGRA = 0.25
BRADOS = ('brado',)                                        # as técnicas que são voz de comando

# ---------- a Mítica muda uma guerra (oculto['presenca/K'] = {iid, quem, lugar, ate}). Quem escolhe é a saga da forja (área 4: mitica.presenca, mitica.modo, mitica.muda)
PRESENCAS = {
    'porta': dict(nome='a Porta que Não Cai', ess='terra', dias=28, faz='por {d} dias o lugar não se toma de assalto: só pela fome', cobra='come o dobro do estoque; ninguém novo entra'),
    'de_pe': dict(nome='o Exército de Pé', ess='sangue', dias=28, faz='a guerra dos seus anda dois passos no tempo de um, por {d} dias', cobra='um em cada dez não volta a ser quem era: a vila produz menos por um ano'),
    'selo': dict(nome='a Palavra Jurada', ess='mente', dias=364, faz='o que se jurou sobre ela não se quebra por {d} dias: quem quebra adoece', cobra='qualquer dos que juraram pode chamar o dono, e ele tem de ir'),
    'ceu': dict(nome='o Céu que Obedece', ess='água', dias=7, faz='por {d} dias o tempo da região é o que ele escolheu', cobra='a região vizinha leva o contrário, e sabe de quem'),
    'esquecida': dict(nome='a Terra Esquecida', ess='sombra', dias=28, faz='por {d} dias nenhum exército, carta ou cobrador acha o caminho do lugar', cobra='nem o mercador: a praça não compra nem vende'),
}
PRESENCA_CADA = 28; PARTIDA_INTEIRA = 14; SABEM = 7; DE_PE = dict(tira=0.10, dias=364)
CEU = {'chuva': 'calor', 'calor': 'chuva', 'neblina': 'vento', 'vento': 'neblina', 'limpo': 'neblina'}      # o tempo que se pede (seca é calor), e o que sobra para a vizinha
ASSALTO = ('bando', 'horda', 'mortos', 'dragão', 'calamidade', 'trono', 'guerra', 'nemesis', 'nêmesis')      # as frentes que vêm de fora, com gente ou garra: a Porta as segura; a fome, a seca e a praga passam

# ---------- o sorteio que a matéria puxa
PESO_MIN, PESO_MAX, PARTE_MAX = 0.3, 5.0, 0.35
GOSTO = 2.0; PAR_SABIDO = 2.0
ESSENCIA_DO_EFEITO = {      # os que já existiam (os novos trazem a deles em NOVOS[k]['ess']); None: não puxa nem é puxado
    'gume': None, 'certeira': 'luz', 'critico': 'sorte', 'cacadora': 'mente', 'vampira': 'sangue', 'sangria': 'sangue', 'aturdir': 'som', 'medo': 'sombra', 'segundo_golpe': 'tempo', 'perfura': 'espinho',
    'couraca': 'terra', 'devolve': 'espinho', 'regenera': 'vida', 'temivel': 'sombra', 'robusta': 'peso', 'guarda': None, 'firmeza': 'silêncio', 'coragem': 'mente', 'guarda_magica': 'vazio', 'chama': 'fogo', 'foco_certeiro': 'luz',
    'leve': 'vento', 'pesa': 'peso', 'nao_quebra': 'sal', 'derruba': 'peso', 'firme': 'terra', 'luz': 'luz', 'fio_manso': 'vida', 'arrancada': 'raio', 'aparadora': 'água', 'expoe': 'gelo', 'ponta_certa': 'sorte',
    'desforra': 'sangue', 'escancara': 'podridão', 'amolece': 'veneno', 'folego': 'vento', 'ceifadora': 'fome', 'varredura': 'vento', 'brasa': 'fogo', 'atar': 'silêncio', 'refletora': 'vazio', 'escudo_que_conta': 'som',
    'guardia': 'elo', 'golpe_do_fim': 'peso', 'tempestade': 'raio', 'imortal': 'vida', 'dominio': 'tempo',
    'afinada': 'som', 'fagulha': 'fogo', 'recobro': 'água', 'remendo': 'vida', 'mao_de_medida': 'mente', 'sinete': None, 'prumo': 'terra', 'poupa_ferro': 'fome', 'lastro': 'peso', 'tempera': 'gelo', 'molde': 'mente', 'degrau': 'sorte',
    'cabo_leve': 'vento', 'passo_manso': 'silêncio', 'olho_do_veio': 'terra', 'mao_que_aprende': 'mente', 'insistencia': 'espinho', 'pe_na_trilha': 'vento', 'segunda_batida': 'sorte', 'veio_farto': 'terra', 'braco_de_pedra': 'peso',
    'veio_irmao': 'elo', 'terra_calma': 'silêncio', 'veio_vivo': 'vida', 'golpe_certo': 'luz', 'sangue_da_terra': 'sangue'}
JEITO_NOVOS = dict(gume=('le_na_ferida', 'golpe_guardado', 'come_o_nome', 'dose_que_espera'), guarda=('cai_por_voce', 'prende_o_aco', 'nada_gruda', 'risca_feitico'),
                   fôlego=('passa_por_baixo', 'punhado_de_casa', 'troca_de_casa', 'agua_passada', 'compasso'), tranco=('arpeu', 'guarda_trovao', 'tocha_viva', 'palavra_de_peso'))

# ---------- a entrada (§12, item 2): o que cada tipo de peça pode ganhar
ENTRA_PECAS = dict(arma=('arpeu', 'le_na_ferida'), armadura=('passa_por_baixo', 'prende_o_aco'), escudo=('compasso',), amuleto=('boca_costurada',))
ENTRA_N = 3
