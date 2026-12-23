"""tabelas_feiticos.py — OS FEITIÇOS NOVOS (a segunda leva: perto de 40, das quatro tradições, graus 0 a 4). Só números e frases; a regra mora no magia.py (a luta) e no magia_mundo.py (a cena).

Entra em cima das duas tabelas de hoje, sem mudar nenhum feitiço velho:
  tabelas.FEITICOS.update(T1)  ·  tabelas.TRUQUES + TRUQUES_NOVOS  ·  tabelas_magia.FEITICOS.update(T2)  ·  agora.FEITICO_FAZ.update(FAZ)  ·  tabelas_magia_mundo.CENA = CENA

Os campos novos do T2 (os outros são os de sempre):
  elem     fogo · raio · gelo · vento · sombra: o que a COMBINAÇÃO lê (magia._combina)
  limpa    só o alto do terreno e a cegueira pesam na mira (o granizo cai de cima)
  mais_um  pega também o inimigo mais perto do alvo, a até tantas casas dele (um lance para cada um)
  deixa    (estado, turnos): o que o feitiço de dano põe em quem ele fere
  lado     a área pega também tantas casas de cada lado da casa mirada
  alvos    a área pega no máximo tantos (sem isto, os 4 de sempre: tabelas_magia.AREA_ALVOS)
  derruba  quem a área fere vai ao chão (a lei de derrubar de sempre)
  casas    quantas casas o empurrão leva (negativo: puxa); no salto, quantas casas quem lança salta
  so_maldito   só pega em quem é maldito ou sem vida
  poe      no tipo `escudo`: o que ele põe (sem isto, o `guardado` de sempre)
  area     no `escudo` e na `cura`: também os aliados a até tantas casas de quem lança
  junto    no `escudo`: o que vai junto ('guarda', 'seiva')
  especie  no `chamar`: a fera que não sai da contagem do ermo, com o corpo da categoria do foco: a de sombra (some se quem chamou cai) e, com `velho`, o Velho do Ermo (o nome dele)
"""
F = lambda de, grau, mana, fora=False, **k: dict(de=de, grau=grau, mana=mana, fora=fora, **k)

# chave: (a linha do tabelas.FEITICOS, a linha do tabelas_magia.FEITICOS, a frase que o jogador lê)
NOVOS = {
    # ---------- ARCANO ----------
    'clarão':            (F('arcano', 1, 4), dict(tipo='poe', alc=6, poe='cego', dur=3, todos=True), 'cega os inimigos de uma casa: erram muito mais, e não acertam em cheio'),
    'rajada':            (F('arcano', 1, 2), dict(tipo='empurra', alc=4, casas=3, derruba=True, elem='vento', sem_livre=True), 'o vento joga o inimigo para trás e o derruba, antes que ele bata; leva a névoa'),
    'breu':              (F('arcano', 1, 2), dict(tipo='poe', alc=8, poe='untado', dur=4), 'cobre o alvo de breu: anda pouco, e o fogo pega nele muito mais'),
    'faísca':            (F('arcano', 1, 2), dict(tipo='dano', alc=5, dado='1d6', elem='fogo', mais_um=1), 'fogo que pula: fere o alvo e mais um a 1 casa dele, cada um menos do que a seta'),
    'fio-aceso':         (F('arcano', 1, 2), dict(tipo='escudo', alc=4, poe='acesa', dur=99), 'acende a arma de um dos seus até o fim da luta: fere mais, queima e corta fantasma'),
    'estilhaço':         (F('arcano', 2, 4), dict(tipo='dano', alc=8, dado='2d8', deixa=('lento', 3), elem='gelo'), 'fere com gelo, e o alvo quase não anda'),
    'passo-curto':       (F('arcano', 2, 4), dict(tipo='salto', alc=0, casas=8), 'some daqui e aparece longe, sem levar golpe na saída'),
    'desfazer':          (F('arcano', 2, 4), dict(tipo='desfaz', alc=6), 'desmancha o feitiço que está num dos seus, no inimigo ou no campo'),
    'tremor':            (F('arcano', 3, 6), dict(tipo='area', alc=6, dado='1d8', derruba=True), 'no turno seguinte, o chão treme numa casa: fere e derruba todos nela, seus também'),
    # (a conferência) o dado da estrela era 2d6: em 600 lutas (duas sementes) dava +17, acima do teto de +15; com 1d12, +15
    'queda-de-estrela':  (F('arcano', 4, 8), dict(tipo='area', alc=8, dado='1d12', lado=1, poupa=True, queima=True, elem='fogo'), 'uma estrela cai em três casas, no turno seguinte: fere fundo e queima, e não toca os seus'),
    'destrancar':        (F('arcano', 1, 2, True), dict(tipo='rito', alc=1), 'a fechadura abre sem chave e sem barulho'),
    'ver-através':       (F('arcano', 2, 4, True), dict(tipo='rito', alc=1), 'mostra quem está do outro lado da porta; quem lança magia lá dentro sente o olhar'),
    'fogo-manso':        (F('arcano', 1, 3, True), dict(tipo='rito', alc=1), 'o fogo da bancada obedece: um preparo a mais (+2) na obra que se remata hoje'),
    'porta-da-torre':    (F('arcano', 4, 8, True), dict(tipo='rito', alc=1), 'abre uma porta para o lugar onde a sua marca ficou'),
    # ---------- FÉ ----------
    'juízo':             (F('fé', 1, 2), dict(tipo='dano', alc=4, dado='1d10', dado_outro='1d6'), 'fere de perto; quem é maldito ou morto-vivo, 60% mais'),
    'muralha-de-luz':    (F('fé', 2, 6), dict(tipo='escudo', alc=0, area=2, dur=5), 'mais Defesa para você e para os seus por perto'),
    'cura-em-roda':      (F('fé', 2, 6), dict(tipo='cura', alc=2, dado='1d8', area=2), 'devolve vida a todos os seus por perto'),
    'esconjuro':         (F('fé', 3, 6), dict(tipo='area', alc=6, dado='2d6', lado=1, poupa=True, so_maldito=True, alvos=3), 'no turno seguinte, a palavra cai em três casas: só fere o maldito e o morto-vivo, até 3 deles, e fere fundo'),
    'círculo-santo':     (F('fé', 4, 8), dict(tipo='escudo', alc=0, area=2, dur=7, junto=('guarda', 'seiva')), 'no turno seguinte, um círculo: os seus por perto ganham Defesa, guarda contra feitiço e vida a cada rodada'),
    'casa-benta':        (F('fé', 1, 2, True), dict(tipo='rito', alc=1), 'benze onde se dorme: a noite traz metade dos encontros, e morto não entra'),
    'palavra-verdadeira': (F('fé', 2, 4, True), dict(tipo='rito', alc=1), 'uma pergunta de sim ou não, e a pessoa não consegue mentir; ela sabe o que você lhe fez, e outra, na mesma semana, resiste mais'),
    # ---------- VERDE ----------
    'vinha':             (F('verde', 1, 2), dict(tipo='empurra', alc=6, casas=-3), 'um cipó arrasta o inimigo para perto de você'),
    'casca':             (F('verde', 1, 2), dict(tipo='escudo', alc=4, poe='casca', dur=99), 'pele de casca num dos seus até o fim da luta: os golpes tiram menos; o fogo, mais'),
    'granizo':           (F('verde', 1, 2), dict(tipo='dano', alc=6, dado='1d6', elem='gelo', limpa=True), 'gelo do alto: nem o escuro, nem a chuva, nem a cobertura, nem gente no caminho o atrapalham'),
    'aguaceiro':         (F('verde', 1, 2), dict(tipo='campo', alc=0, poe_campo=('chuva',)), 'faz chover na luta: flecha e feitiço erram mais, e todos ficam molhados'),
    'enxame':            (F('verde', 2, 6), dict(tipo='area', alc=6, dado='1d4', veneno=(0.5, 3), alvos=3), 'vespas numa casa: ferem pouco e envenenam até 3 nela, seus também'),
    'inverno':           (F('verde', 3, 6), dict(tipo='area', alc=6, dado='1d10', lado=1, poupa=True, deixa=('lento', 2), elem='gelo'), 'no turno seguinte, o frio cai em três casas: fere, e o inimigo nelas quase não anda'),
    'velho-do-ermo':     (F('verde', 4, 8), dict(tipo='chamar', alc=0, especie='javali', velho='o Velho do Ermo'), 'no turno seguinte, vem o Velho do Ermo: um javali antigo, da força do seu foco, luta por você até o fim (um por luta)'),
    'olho-de-gavião':    (F('verde', 1, 2, True), dict(tipo='rito', alc=1), 'mostra do alto o que espera nos 2 próximos trechos da estrada'),
    'língua-de-bicho':   (F('verde', 1, 2, True), dict(tipo='rito', alc=1), 'os bichos daqui lhe contam: quantos são, e onde anda a sua caça'),
    # ---------- PACTO ----------
    'sombra':            (F('pacto', 1, 3), dict(tipo='campo', alc=0, poe_campo=('escuro',)), 'apaga a luz da luta: quem não vê no escuro erra, os seus também; você enxerga nela'),
    'unha-da-noite':     (F('pacto', 1, 2), dict(tipo='dano', alc=6, dado='1d6', elem='sombra'), 'a sombra da sua mão fere de longe; o escuro não atrapalha, e nele fere 30% mais'),
    'mordaça':           (F('pacto', 2, 4), dict(tipo='poe', alc=6, poe='mudo', dur=3), 'tira a voz: o alvo não lança, e perde o feitiço que preparava'),
    'sono':              (F('pacto', 1, 3), dict(tipo='poe', alc=6, poe='sono', dur=1), 'o alvo dorme e perde o turno, se ninguém bater nele antes'),
    'sanguessuga':       (F('pacto', 2, 4), dict(tipo='dano', alc=6, dado='2d6', rouba=1.0), 'fere e devolve a você tudo o que tirou'),
    'cão-de-sombra':     (F('pacto', 3, 6), dict(tipo='chamar', alc=0, pv=0.6, especie='lobo'), 'no turno seguinte, um cão feito de sombra luta por você; some se você cair, ou com a luz de um feitiço'),
    'fome-da-cova':      (F('pacto', 4, 8), dict(tipo='area', alc=6, dado='1d12', rouba=0.5), 'no turno seguinte, a terra morde uma casa: fere todos nela, seus também, e devolve a você metade'),
    'fio-de-cabelo':     (F('pacto', 2, 4, True), dict(tipo='rito', alc=1), 'com uma coisa da pessoa na mão, diz onde ela está hoje; quem lança magia sente o puxão'),
    'sonho-emprestado':  (F('pacto', 2, 4, True), dict(tipo='rito', alc=1), 'entra no sono de alguém: amanhã ele acorda mais disposto ao que você pedir'),
    # ---------- OS TRUQUES DA CASA (grau 0, de todas) ----------
    'limpar':            (F('todas', 0, 1, True), dict(tipo='rito', alc=1), 'a roupa e o corpo limpos: o que você pede hoje pega um pouco melhor'),
    'achar':             (F('todas', 0, 1, True), dict(tipo='rito', alc=1), 'a mão puxa para o que está escondido: ajuda a procurar armadilha e passagem, hoje'),
    'vigiar':            (F('todas', 0, 1, True), dict(tipo='rito', alc=1), 'um fio de luz em volta de onde se dorme: quem vier não pega ninguém dormindo'),
}
T1 = {k: v[0] for k, v in NOVOS.items()}
T2 = {k: v[1] for k, v in NOVOS.items()}
FAZ = {k: v[2] for k, v in NOVOS.items() if v[1]['tipo'] != 'rito'}      # a frase da mesa da luta (agora.FEITICO_FAZ)
FAZ_CENA = {k: v[2] for k, v in NOVOS.items() if v[1]['tipo'] == 'rito'}      # a frase da mesa do mundo
FAZ_RITO = {                  # os três ritos de antes, que não tinham frase nenhuma (a bruxa escolhia "ler" na última lição sem saber o que era)
    'ler': 'um rito de 1 bloco: lê a maldição, o dom ou a peça de alguém', 'quebrar-maldição': 'um rito de 1 bloco: tenta quebrar a maldição de alguém', 'praga': 'um rito de 1 bloco: roga uma maldição em alguém que esteja junto; cobra dívida',
}
TRUQUES_NOVOS = ('limpar', 'achar', 'vigiar')

# ---------- os números de luta ----------
ELEM = {'lança-de-fogo': 'fogo', 'bola-de-fogo': 'fogo', 'chuva-de-brasa': 'fogo', 'raio': 'raio'}      # o elemento dos feitiços velhos (só a combinação o lê)
ACESA = (0.35, 0.15, 3)     # a arma acesa: o golpe tira isto a mais, e abre um filete de fogo desta fração dele por tantas rodadas (o efeito Brasa da peça: filete de 0,20)
CASCA = 0.25                # a pele de casca: o golpe de aço tira isto a menos
CAO_NIVEL = (12, 25, 45, 75, 110, 150, 200, 260)      # o nível do cão de sombra, pela categoria do foco, do Comum ao Primordial (o corpo dele é da categoria do foco)
SEM_FIM = 99                # o prazo de "até o fim da luta"
FAMILIA = {'breu': 'pernas', 'rajada': 'pernas', 'vinha': 'pernas', 'sono': 'cabeca', 'mordaça': 'mana'}      # (a equipe, MAGIA) a família de cada controle novo (tabelas_efeitos.FEITICO_FAMILIA tem a dos velhos): o que pega caleja contra a carga de arma da mesma família, e a carga, contra ele; o clarão, como o mau-olhado, não tem família
PRAZOS = ('lento', 'untado', 'mudo', 'acesa', 'casca')      # contam em turnos de quem os tem, como o preso
MAUS = ('preso', 'cego', 'no', 'olhado', 'untado', 'lento', 'mudo')      # o que o desfazer tira de um aliado
BONS = ('guardado', 'benzido', 'seiva', 'acesa', 'casca', 'guarda')      # o que o desfazer tira de um inimigo (contra a Firmeza)
ESTADO_DIZ = {'cego': 'cego', 'untado': 'coberto de breu', 'lento': 'quase sem andar', 'mudo': 'sem voz', 'acesa': 'com a arma acesa', 'casca': 'com a pele de casca', 'guardado': 'com o escudo',
              'preso': 'preso', 'no': 'com a Mana atada', 'olhado': 'com mau-olhado', 'benzido': 'benzido', 'seiva': 'com seiva', 'guarda': 'guardado'}

# A COMBINAÇÃO (um feitiço arma, o outro colhe): (o que está no alvo, o elemento) → (× o dano, queima?, o que deixa, o filete de fogo, o que se gasta, a frase da mesa)
COMBINA = {
    ('molhado', 'raio'): dict(vezes=1.3, diz='molhado: o raio fere 30% mais'),
    ('molhado', 'gelo'): dict(deixa=('preso', 1), diz='molhado: o gelo o prende'),
    ('molhado', 'fogo'): dict(vezes=0.7, queima=False, diz='molhado: o fogo fere 30% menos, e não pega'),
    ('untado', 'fogo'): dict(vezes=1.3, queima=True, filete=(0.15, 3), gasta='untado', diz='coberto de breu: o fogo fere 30% mais, e segue ardendo'),
    ('casca', 'fogo'): dict(vezes=1.3, diz='com pele de casca: o fogo fere 30% mais'),
    ('escuro', 'sombra'): dict(vezes=1.3, diz='no escuro: a sombra fere 30% mais'),      # (a equipe, MAGIA) a noite, a caverna sem luz, ou a sombra que quem lança chamou
}

# ---------- (a equipe, MAGIA) CURTO OU CHEIO: o mesmo feitiço de dois jeitos ----------
# O curto é o de sempre. O CHEIO (`lancar seta cheia em NOME`) gasta o turno todo (as duas ações: quem lança não anda) e a Mana daqui. Os de grau 2 já gastavam o turno: o cheio deles começa agora e
# sai no começo do próximo turno, com a mesma concentração do raio. Só por ordem de quem o jogador comanda: os magos do mundo seguem no curto. Vale também para o feitiço do seu jeito que saiu de um destes.
#   mana  o que ele custa (o próprio, com o ganho ou a perda dele em cima) · pal: a palavra da ordem · diz: a frase da mesa · soma: o que se soma à linha do feitiço · poe: o que se troca nela
# Medido contra o curto (provas_feiticos, a prova do cheio): na cena em que a mesa o mostra, de −6 a +12 pontos; lançado sempre, na cena errada, perde. O desenho de fora dava ao espinho só o veneno longo, à
# sangria só a devolução inteira e ao prender 3 turnos: os três saíam sempre piores que dois curtos (−4 a −14), e escolha que nunca vale não é escolha. O que cada um ganhou a mais está aqui.
CHEIO = {
    'seta':          dict(mana=3, pal='cheia', diz='+4 no lance, e nem o escuro, nem a chuva, nem a cobertura, nem gente no caminho o atrapalham', poe=dict(limpa=True, conj=4)),
    'escudo':        dict(mana=3, pal='cheio', diz='em você e num dos seus a até 4 casas', poe=dict(dois=True)),
    'cura':          dict(mana=5, pal='cheia', diz='alcança 4 casas (a curta é colada)', soma=dict(alc=3)),
    'amparo':        dict(mana=3, pal='cheio', diz='todos os seus caídos e sangrando a até 2 casas', poe=dict(alc=2, roda=2)),
    'medo':          dict(mana=5, pal='cheio', diz='no alvo e em mais um a 1 casa dele', poe=dict(mais_um=1)),
    'afugentar':     dict(mana=5, pal='cheio', diz='no alvo e em mais um bicho a 1 casa dele', poe=dict(mais_um=1)),
    'espinho':       dict(mana=3, pal='cheio', diz='+4 no lance, e o veneno morde o dobro por 5 rodadas (o do curto, 3)', poe=dict(conj=4, veneno=(0.5, 5))),
    'sangria':       dict(mana=3, pal='cheia', diz='devolve a você tudo o que tirou (a curta, metade), e quem está colado não bate antes', poe=dict(rouba=1.0, sem_livre=True)),
    'prender':       dict(mana=4, pal='cheio', diz='4 turnos em vez de 2, e puxa o alvo 1 casa', soma=dict(dur=2), poe=dict(puxa=1)),
    'raízes':        dict(mana=4, pal='cheias', diz='4 turnos em vez de 2, e puxam o alvo 1 casa', soma=dict(dur=2), poe=dict(puxa=1)),
    'lança-de-fogo': dict(mana=6, pal='cheia', diz='atravessa, e fere cada inimigo na linha até o alvo (cada corpo tira 30% da força dela); sai no começo do próximo turno', poe=dict(linha=0.7)),
    'bola-de-fogo':  dict(mana=8, pal='cheia', diz='poupa os seus; sai no começo do próximo turno', poe=dict(poupa=True)),
}
CHEIO_PALAVRAS = ('cheia', 'cheio', 'cheias', 'cheios')      # a ordem aceita qualquer uma
PALAVRA_DA_ORDEM = CHEIO_PALAVRAS + ('em', 'casa', 'sempre', 'osso', 'neblina', 'lama', 'dominio')      # (a conferência) o que a ordem lê logo depois do nome do feitiço: o feitiço do seu jeito não se chama "Seta Cheia"

# ---------- os números de cena (magia_mundo.cena) ----------
CENA = {
    'destrancar': dict(mais=0, emperra=5),      # a conta da gazua (manha.GAZUA_PESO), com o foco no lugar dela
    'ver-através': dict(sente=1),
    'fogo-manso': dict(),      # um preparo a mais (+2, oficio.PREPARO_CADA), até a categoria do foco
    'porta-da-torre': dict(por_semana=1, levas=3),
    'casa-benta': dict(encontro=0.5),
    'palavra-verdadeira': dict(opiniao=-1, por_semana=1, corre=4),      # (a conferência) `corre`: cada pessoa a quem ele já a pôs nesta semana soma isto à Firmeza da seguinte: sem isso, quem passa em 4 de 5 fechava qualquer mistério numa tarde, de porta em porta
    'olho-de-gavião': dict(trechos=2),
    'língua-de-bicho': dict(rastro=4),
    'fio-de-cabelo': dict(sente=True, por_semana=1),
    'sonho-emprestado': dict(pedido=4, falha=-2, por_semana=1),
    'limpar': dict(pedido=1), 'achar': dict(procura=2), 'vigiar': dict(),
}

# ---------- O FEITIÇO DO SEU JEITO (tempero.py): um ganho e uma perda num feitiço que a pessoa já sabe, com o nome que ela der ----------
# cabe: em que feitiço o ganho (ou a perda) faz sentido (t: a linha do tabelas_magia; m: a Mana); muda: o que muda nas duas linhas
GANHOS = {
    'longe':    dict(diz='alcança 3 casas a mais', cabe=lambda t, m: t.get('alc', 0) >= 3 and t['tipo'] not in ('campo', 'salto', 'chamar', 'rito'), muda=dict(alc=3)),
    'fundo':    dict(diz='fere 20% mais', cabe=lambda t, m: bool(t.get('dado')) and t['tipo'] == 'dano' and t.get('rouba', 0) < 1, muda=dict(vezes=1.2)),      # só o que mira um, e não devolve tudo: a estrela e o tremor já estão no teto da régua, e na sanguessuga os 20% contam duas vezes (+21 a +27 cada um, onde o de sempre dá +8 a +15)
    'demorado': dict(diz='dura 1 turno a mais', cabe=lambda t, m: isinstance(t.get('dur'), int) and 1 <= t['dur'] < 90 and t.get('poe') not in ('cego', 'mudo', 'sono'), muda=dict(dur=1)),      # não no que cega, cala ou adormece (o clarão de 4 turnos deixava a arqueira sem luta: +23)
    'ligeiro':  dict(diz='sai antes do golpe de quem está colado (sem golpe livre)', cabe=lambda t, m: not t.get('sem_livre') and t['tipo'] not in ('rito', 'salto'), muda=dict(sem_livre=True)),
    'barato':   dict(diz='custa 1 de Mana a menos', cabe=lambda t, m: 2 <= m < 8 and t['tipo'] != 'rito', muda=dict(mana=-1)),      # (a conferência) não nos de 8 de Mana, os do grau 4: a 7 cabem dois numa luta, e a queda de estrela ia de +17 a +23 (600 lutas)
    'fogo':     dict(diz='é de fogo: arde no breu, e pega na pele de casca', cabe=lambda t, m: t['tipo'] in ('dano', 'area') and not t.get('elem'), muda=dict(elem='fogo')),
    'raio':     dict(diz='é de raio: fere mais quem está molhado', cabe=lambda t, m: t['tipo'] in ('dano', 'area') and not t.get('elem'), muda=dict(elem='raio')),
    'gelo':     dict(diz='é de gelo: prende quem está molhado', cabe=lambda t, m: t['tipo'] in ('dano', 'area') and not t.get('elem'), muda=dict(elem='gelo')),
}
PERDAS = {
    'caro':      dict(diz='custa mais Mana', quanto='+1; do grau 3 para cima, +2', cabe=lambda t, m: t['tipo'] != 'rito', muda=dict(mana=1), contra='barato'),
    'curto':     dict(diz='alcança 3 casas a menos', cabe=lambda t, m: t.get('alc', 0) >= 5, muda=dict(alc=-3), contra='longe'),
    'raso':      dict(diz='fere 20% menos', cabe=lambda t, m: bool(t.get('dado')) and t['tipo'] in ('dano', 'area'), muda=dict(vezes=0.8), contra='fundo'),
    'breve':     dict(diz='dura 1 turno a menos', cabe=lambda t, m: isinstance(t.get('dur'), int) and 2 <= t['dur'] < 90, muda=dict(dur=-1), contra='demorado'),
    'sangrento': dict(diz='tira 4% do PV máximo de quem lança, a cada lance', cabe=lambda t, m: t['tipo'] != 'rito', muda=dict(sangra=0.04)),
}
TEMPERO = dict(mao={1: 4, 2: 4, 3: 6, 4: 8}, contra=28, por_grau=6, perde=0.5, por_mao={4: 2, 6: 4, 8: 6})      # a mão que cada grau pede; o teste final (28 + 6 por grau); o que se perde na falha; quantos feitiços próprios cabem na cabeça, pela mão

# ---------- A LIÇÃO DE MAGIA (ensino.py): o que se pede na fala, e a troca de quem ganha com um preço ----------
# degrau: o tamanho do pedido de que ensinem sem cobrar, pelo grau do feitiço; nao: por quantos dias o "não" vale; prazo: em quantos dias começa o "de graça" de quem escolhe esperar;
# metade: o que se paga da prata; servico: blocos de trabalho por bloco de lição; mesa: quantos mestres e quantos feitiços de cada a linha do "Você" mostra
ENSINO = dict(degrau=('medio', 'medio', 'grande', 'absurdo', 'absurdo'), nao=7, prazo=7, metade=0.5, servico=1, mesa=dict(quem=2, quantos=3))

# ---------- A MAGIA NO MUNDO (leva_magia.py): quem aprende, onde se lê, o que se vê na rua ----------
LEVA = {2: (0, 1), 4: (1, 1), 6: (1, 2), 8: (2, 2)}      # a segunda leva no save que já existe: quantos feitiços NOVOS de luta quem já seguia tradição acorda sabendo, pela mão (os de cena: LISTA_CENA)
LEVA_TRUQUE = 0.30            # a chance de quem já sabe um truque acordar com um dos novos
SANTUARIO_GRAU4 = 'capital'   # o grau 4 da fé: o santuário só ensina na capital; o do verde: o ermo só ensina com a fartura em ERMO_GRAU4 ou mais; o resto, de gente ou de escrito
ERMO_GRAU4 = 0.90
ESCRITO_ACHADO = 15           # em 100 peças de um tesouro novo, tantas são um escrito (no lugar da peça, e não a mais)
# os escritos novos: (nome, feitiços, em que tipo de lugar a loja o tem). O grau maior dá a categoria (itens.cat_escrito): paga-se como peça dela
ESCRITOS = (
    ('Folhas da Raiz Funda', ('vinha', 'casca'), 'vila'),
    ('O Caderno do Vento', ('rajada', 'clarão'), 'cidade'),
    ('Orações de Soleira', ('juízo', 'casa-benta'), 'cidade'),
    ('O Caderno do Arrombador', ('destrancar', 'ver-através'), 'capital'),
    ('Tratado do Gelo', ('estilhaço',), 'capital'),
    ('O Raio e o Chão', ('raio', 'tremor'), 'capital'),      # (a equipe, MAGIA) o grau 3 do arcano: no save que já existe não há mão que o ensine
)
# (a equipe, MAGIA) o que ninguém vivo pode ensinar (o grau 3 e o 4, onde não há mão que alcance): um escrito por tradição e grau, no fundo de uma masmorra
ESCRITOS_FUNDO = {('arcano', 3): 'O Caderno do Trovão', ('arcano', 4): 'O Mapa das Estrelas Caídas', ('fé', 3): 'O Livro das Cinzas', ('fé', 4): 'A Última Ladainha',
                  ('verde', 3): 'A Pele do Inverno', ('verde', 4): 'O Nome do Velho', ('pacto', 3): 'O Livro dos Cães', ('pacto', 4): 'O Rol da Cova'}
NOME_ACHADO = {'arcano': ('Caderno chamuscado', 'Folhas de torre'), 'fé': ('Breviário sem dono', 'Orações de cova'), 'verde': ('Cascas riscadas', 'Folhas costuradas'), 'pacto': ('O Livro sem Capa', 'Pele escrita')}
FAZ_TRUQUE = {                # os cinco truques de sempre, na frase da escolha
    'acender': 'fogo na ponta do dedo: quem dorme no chão ao pé dele descansa como em cama', 'benzedura': 'a ferida leve sara meio dia mais cedo',
    'conservar': 'a próxima refeição da carga não gasta comida', 'remendar': 'a peça Comum gasta ganha 2 de durabilidade', 'aquietar': 'o bicho de casa se amansa e dá o que tem: 1 de fome a menos'}
RUA = {                       # o que se vê de quem sabe: a linha "Na rua, agora" da MESA ({n}: o nome). É o que a pessoa SABE de verdade: ninguém faz na rua o que não aprendeu
    'luz': '{n} sopra uma luz na ponta do dedo para achar o que caiu',
    'acender': '{n} acende os lampiões da rua com o dedo',
    'benzedura': '{n} passa a mão na testa de uma criança, e o choro para',
    'conservar': '{n} corre a mão por cima do peixe da banca, para durar mais um dia',
    'remendar': '{n} cola uma jarra quebrada com o polegar',
    'aquietar': '{n} assobia, e o burro que empacava volta a andar',
    'limpar': '{n} estala os dedos, e a lama cai da roupa',
    'achar': '{n} anda de mão aberta atrás de uma moeda perdida',
    'vigiar': '{n} estica um fio de luz na porta de casa',
    'seta': '{n} mostra a um menino como acertar uma lata com um risco de luz',
    'escudo': 'os meninos atiram casca de noz em {n}, e nenhuma chega: há uma placa de luz no meio',
    'destrancar': 'alguém perdeu a chave, e {n} abre a porta com dois dedos',
    'fogo-manso': '{n} fala com o fogo da forja, e ele abaixa',
    'rajada': '{n} varre a frente da casa sem vassoura',
    'faísca': '{n} acende o cachimbo de um velho com um estalo de dedos',
    'cura': 'há fila à porta de {n}: gente com corte, com febre, com criança no colo',
    'bênção': '{n} benze uma carroça que vai partir',
    'casa-benta': '{n} risca de água benta uma soleira nova',
    'juízo': 'quem deve desvia de {n} na rua',
    'raízes': 'as raízes levantam o calçamento por onde {n} passou',
    'espinho': '{n} desfia um cardo do tamanho de um braço',
    'névoa': 'há um palmo de névoa em volta dos pés de {n}, e não é hora dela',
    'casca': 'a mão de {n} está com casca de árvore, e ninguém estranha',
    'granizo': '{n} deixa cair três pedras de gelo na caneca de alguém',
    'língua-de-bicho': '{n} discute com um corvo em cima do muro',
    'olho-de-gavião': '{n} está parado, de olhos brancos: olha de cima, pelos olhos de um gavião',
    'mau-olhado': 'as mães puxam as crianças quando {n} passa',
    'sombra': 'onde {n} se senta, o canto fica mais escuro',
    'fio-de-cabelo': '{n} varre o chão do barbeiro antes que ele o faça',
    'unha-da-noite': 'a sombra de {n} na parede tem as unhas compridas demais',
    'sangria': 'os cães não latem para {n}: baixam a cabeça',
}
