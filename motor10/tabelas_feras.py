#!/usr/bin/env python3
"""tabelas_feras.py — A ETAPA DA VARIEDADE, ÁREA 3: AS FERAS (os números e as frases).      (variedade)
O que quebra cada bicho e como, o hábito dele e o preparo que o hábito abre, os meios da carga que viram resposta, e as 14 espécies novas. A regra mora em feras.py; os 14 chefes com nome, em
tabelas_chefes.py; os núcleos, em tabelas_nucleos.py. O texto das regras: projeto/etapa_variedade/regras/03_feras.md.

AS CINCO PERGUNTAS
  Faz de diferente?   Escolhe a carga (sal, tocha, estaca), a companhia (quem tem fio, quem tem mão livre), quem entra primeiro, e se vale a pena matar.
  Quando é ruim?      A quebra gasta ação e rende menos a cada vez; todo preparo tem um "mas"; a essência do próprio bicho rende metade; sem saber o hábito, não há preparo.
  Quem mais quer?     A coluna `quer`: o quartel quer a gralha viva, o ladrão quer o rói-ferro, a casa nobre quer o rosto guardado na poça, todo celeiro paga pela trança.
  Combina e briga?    Com a essência da arma (tabelas_essencias), os estados e as reações (reacoes), o elemento do feitiço, a carga, o tempo e o lugar da luta.
  Que história conta? A do bicho que tem motivo para estar ali: `sinal` é o que se vê antes de saber, `h` é o hábito que alguém aprendeu pagando.

Nenhuma espécie nem traço daqui entra em TB.ESPECIES, TC.ESPECIES ou T.TRACOS_NOVOS: estado.especie e bichos.especie leem ESPECIES desta página por último, e o problema (`pb`) só existe na luta com S['var'].
"""
import tabelas as T

# ---------- A QUEBRA ----------
RENDE   = {1: .10, 2: .15, 3: .20}      # golpe com a essência que o quebra (`q`), ou com a OPOSTA da essência dele: soma em luta.pilha, pelo nível da essência na arma. A oposta só rende; quem quebra é a `q`
FEITICO = {1: 1.15, 2: 1.25, 3: 1.35}   # feitiço do elemento que o quebra, ou do oposto. Nível: grau 1 -> 1; graus 2 e 3 -> 2; grau 4 para cima -> 3. Junto com o COMBINA de hoje (molhado), o produto para em 1,5: quem corta é a 7 (2.2); enquanto ela não existe, `feras`
TEIMA   = .5                            # feitiço da MESMA essência do bicho: metade do dano. O efeito a mais dela (queimar, prender...) não pega nele, venha de feitiço ou de arma
PEDE    = {0: 1, 1: 1, 2: 1, 3: 2, 4: 2, 5: 3}   # o nível mínimo para a quebra ACONTECER, pela categoria do corpo. Abaixo: sobra RENDE ou FEITICO
# DURA `nível` rodadas menos as vezes que já aconteceu NESTE bicho, NESTA luta (sussurro: uma vez; voz: 2 e depois 1; lei: 3, 2, 1). Depois, só RENDE. Nunca prende para sempre.
# DOIS JUNTOS: dois do mesmo lado que tocam o mesmo bicho com a mesma essência na mesma rodada valem um nível a mais (até a voz). Duas tochas calam uma hidra; uma só, não.
# COM A ÁREA 2: a reação vem antes, no mesmo golpe; se ela gasta o elemento (névoa, degelo), a quebra não acontece. Só `preso`, `cego`, `calado` e `confuso` têm calejo, e bicho grande e chefe nascem com 1: na PRIMEIRA quebra que põe um destes quatro neles, pedir 1 rodada a mais ao reacoes.poe, para ela pegar. Nas outras, nada a mais. Teto: 3 turnos.
MOLHADO = ('homem-lagarto', 'hidra', 'verme-do-brejo', 'serpe-do-lodo'); TEIA = ('aranha',)   # em ermo de brejo começam `encharcado` 2 turnos: a tocha do começo só faz névoa; raio e gelo adoram · a aranha (e a Fiandeira), uma vez por luta: a mordida que fere deixa `preso` 1 turno, modo teia (fogo solta)
MEIOS = {   # ordem de luta `quebrar ALVO com MEIO`: 1 ação, até 2 casas, sem dado, toca com nível 1 e não fere
 'tocha': dict(ess='fogo', gasta={'tocha': 1}, mas='de noite, fica uma luz a menos; na chuva não pega'), 'sal': dict(ess='sal', gasta={'sal': 1}, mas='ferido seu até 1 casa do alvo não recebe cura nesta rodada'),
 'água-benta': dict(ess='luz', gasta={'água benta': 1}, mas='custa caro, e só santuário faz'), 'estaca': dict(ess='espinho', gasta={'lenha': 1}, mas='quem a finca não anda neste turno'),
 'barulho': dict(ess='som', gasta={}, mas='precisa de metal na mão; masmorra: +1 no alarme; com gralha por perto, conta um grito'), 'água': dict(ess='água', gasta={}, mas='só onde há: chuva, lama, água, ou ermo de brejo'),
 'escuro': dict(ess='sombra', gasta={}, mas='apaga a própria luz: o escuro vale para os seus também, até acender (1 ação e 1 tocha)'), 'nome': dict(ess='mente', gasta={}, mas='só com a página que diz quem ele é (o nome, a casa, o dono)'),
}

QUEBRA_VEZES = 3            # nunca mais de tantas quebras no mesmo bicho, na mesma luta (a conta `nível menos as vezes` já dá isto: a lei, 3, 2, 1)
JUNTOS_ATE = 2              # o nível a mais dos dois juntos vai até a voz
QUEBRA_PV = .04             # `arde`: o filete de fogo, por rodada
TETO_FEITICO = 1.5          # FEITICO com a COMBINAÇÃO de hoje (o molhado): o produto para aqui
MEIO_TIRA = 2                           # a quebra que veio de um MEIO custou uma ação a quem o usou, e custa duas ao bicho no turno seguinte (só nas espécies de hoje, e não em bicho de chefe): medido, é o que faz o meio certo valer +4 a +12
CALEJO = ('preso', 'cego', 'calado', 'confuso')      # os quatro que a primeira quebra põe com 1 rodada a mais em bicho grande e em chefe
ELEMENTO = {'fogo': 'fogo', 'gelo': 'gelo', 'raio': 'raio', 'vento': 'vento', 'sombra': 'sombra', 'luz': 'luz', 'água': 'água', 'terra': 'terra', 'som': 'som'}      # o elemento do feitiço -> a essência
CALA_DIZ = {'investida': 'não arranca', 'voa': 'não sai do chão', 'regenera': 'a carne não fecha', 'couraça': 'a couraça abre', 'sopro': 'fica sem fôlego para soprar', 'noturno': 'o escuro não o ajuda',
            'veneno': 'a peçonha seca', 'agarra': 'não segura ninguém', 'imaterial': 'ganha carne', 'dreno': 'não bebe a vida de ninguém', 'ardente': 'o fogo dele baixa', 'bote': 'perde o salto', 'matilha': 'não caça junto',
            'espelho': 'volta a ser água suja', 'trança': 'o nó se solta', 'muralha': 'a testa baixa', 'desdiz': 'o que houve fica', 'come-magia': 'fecha a boca'}
ESTADO_DIZ = {'lento': 'fica lento', 'cego': 'fica cego', 'marcado': 'fica marcado', 'preso': 'fica preso', 'confuso': 'fica confuso', 'calado': 'perde a voz', 'enraizado': 'cria raiz no chão', 'ancorado': 'não sai mais dali', 'pesado': 'fica pesado'}

# ---------- AS 33 DE HOJE, OS DRAGÕES E A GENTE ----------
# ess: a essência · q: (a essência que o quebra, o efeito) · sinal: o que se vê antes de saber · h: o hábito · p: (o nome do preparo, a regra, o que gasta) ou None · mas: o defeito do preparo
FERAS = {
'corça':    dict(ess='raio', q=('som','susto:24'), sinal='uma fila de pegadas finas que vai e volta da água', h='bebe na alvorada, sempre no mesmo lugar', p=('esperar na água','lugar:sem_saida',{}), mas='só na alvorada'),
'ratazana': dict(ess='podridão', q=('fogo','susto:26'), sinal='um risco engordurado ao pé da parede', h='corre rente à parede, uma no rabo da outra', p=('largar comida no canto','engoda_meio:2',{'comida':1}), mas='da próxima vez vem uma a mais'),
'javali':   dict(ess='peso', q=('espinho','cala:investida'), sinal='terra revirada em sulco reto', h='não faz curva depois que arranca', p=('atravessar um tronco','tira:investida:3',{'lenha':1}), mas='o tronco atrasa você também: ninguém recua por cima dele'),
'lobo':     dict(ess='elo', q=('fogo','susto:27'), sinal='uivos que se respondem, um mais grosso', h='antes de correr, todos olham para o alfa', p=('uivar de outro lado','longe:1',{}), mas='quem uiva fica sem voz no primeiro turno: nenhum feitiço sai dele'),
'surucucu': dict(ess='silêncio', q=('gelo','estado:lento'), sinal='um pedaço de trilha sem folha seca', h='sente o passo pelo chão, não vê', p=('bater o chão com a haste','tira:bote:99',{}), mas='pede arma de haste ou cajado'),
'urso':     dict(ess='vida', q=('fogo','susto:25'), sinal='casca arrancada à altura de dois homens', h='fica em pé antes de abraçar, e larga briga por comida', p=('largar comida','engoda:3',{'comida':3}), mas='no inverno está dormindo e acorda pior: +4 de coragem'),
'pantera':  dict(ess='sombra', q=('luz','estado:marcado'), sinal='o mato cala de um lado só', h='só salta em quem está de costas', p=('pintar um rosto na nuca','tira:bote:99',{'carvão':1}), mas='gente que cruza com você na volta conta a história'),
'aranha':   dict(ess='espinho', q=('fogo','estado:lento'), sinal='um fio que treme sem vento', h='não enxerga: lê a teia', p=('puxar um fio só','longe:1',{}), mas='a que vem primeiro já vem armada: sem surpresa'),
'grifo':    dict(ess='vento', q=('peso','cala:voa'), sinal='ossos de cavalo caídos do alto', h='mergulha vindo do lado do sol, e come no chão', p=('carcaça no aberto','tira:voa:2',{'comida':4}), mas='sem cavalo nem carne, ele escolhe um dos seus'),
'trasgo':   dict(ess='vida', q=('fogo','cala:regenera'), sinal='montinhos de pedras contadas à porta da toca', h='não deixa nada por contar', p=('derramar grão','engoda:3',{'comida':2}), mas='interrompido na conta, vem com raiva: +2 de coragem'),
'basilisco':dict(ess='terra', q=('raio','cala:couraça'), sinal='bichos de pedra que ninguém esculpiu', h='não suporta o próprio olho', p=('pôr metal polido à frente','pega:cego:1',{'metal:1':1}), mas='o metal vira pedra: perdido'),
'serpe':    dict(ess='veneno', q=('gelo','cala:sopro'), sinal='telhado e pedra com gotas amarelas', h='enche o papo uma rodada antes de soprar', p=('sujar o poço dela','tira:sopro:2',{'sal':2}), mas='o poço é de mais gente: a notícia corre no povoado mais perto, com o seu nome'),
'hidra':    dict(ess='vida', q=('fogo','cala:regenera'), sinal='mordidas de bocas diferentes na mesma carcaça', h='as cabeças brigam entre si pela comida', p=('jogar uma carcaça só','engoda:2',{'comida':8}), mas='comida ela cura: começa com o PV cheio, mesmo ferida'),
'dragão':   dict(ess='fogo', q=('gelo','cala:sopro'), sinal='o rio morno abaixo da serra', h='não aguenta ouvir o nome dele na boca de outro', p=('gritar outro nome de dragão','tira:voa:2',{}), mas='ele vem para quem gritou, e só para ele: duas rodadas'),
'goblin':   dict(ess='sorte', q=('luz','estado:cego'), sinal='riscos de contagem na casca da árvore', h='conta-se antes de atacar: menos que vocês, não vem', p=('acender três fogueiras','coragem:-6',{'lenha':3}), mas='fogueira chama os outros bichos: se o ermo tem lobo, vem um a mais'),
'orc':      dict(ess='sangue', q=('luz','cala:noturno'), sinal='armas penduradas por tamanho', h='todos querem a cabeça de quem leva a arma maior', p=('mostrar o malho de longe','alvo',{}), mas='o escolhido aguenta sozinho os primeiros golpes'),
'ogro':     dict(ess='fome', q=('mente','estado:confuso'), sinal='uma panela do tamanho de um berço', h='com a barriga cheia, dorme', p=('dar de comer','poupa',{'comida':8}), mas='ele aprende o caminho da sua casa: em 20 dias pede de novo (uma missão, não um ataque)'),
'homem-lagarto': dict(ess='água', q=('gelo','estado:lento'), sinal='lanças fincadas viradas para o nascente', h='de manhã cedo mal se mexe, à espera do sol', p=('chegar na alvorada','pega:lento:3',{}), mas='só na alvorada; no verão, nunca'),
'gigante':  dict(ess='peso', q=('som','estado:confuso'), sinal='pedras enormes empilhadas em jogo', h='não recusa aposta', p=('apostar','aposta',{}), mas='perdeu, paga: a melhor peça que não está na mão, até ganhar de volta'),
'esqueleto':dict(ess='elo', q=('sal','estado:preso'), sinal='um caminho gasto que dá voltas no nada', h='repete a última ordem: a ronda é sempre a mesma', p=('esperar a ronda passar','longe:3',{}), mas='gasta 3 lances ou um bloco'),
'cavaleiro-da-cova': dict(ess='elo', q=('som','estado:confuso'), sinal='poeira varrida diante de uma porta', h='responde a quem o desafia pela casa que serviu', p=('desafiar para duelo','alvo',{}), mas='palavra é palavra: os seus não o tocam enquanto o desafiado está de pé'),
'corpo-seco': dict(ess='gelo', q=('fogo','arde'), sinal='árvore morta com marca de abraço', h='abraça a primeira coisa que toca e não solta', p=('empurrar-lhe um tronco','engoda:4',{'lenha':1}), mas='só um deles; os outros vêm'),
'carniçal': dict(ess='podridão', q=('sal','cala:veneno'), sinal='túmulo aberto por fora', h='come primeiro o que já está morto', p=('deixar carne','engoda_meio:2',{'comida':2}), mas='de quem é a carne faz diferença: morto com nome, a família sabe'),
'múmia':    dict(ess='sal', q=('água','cala:agarra'), sinal='pano novo em cova velha', h='só persegue quem leva o que é dela', p=('não tocar em nada, ou devolver','poupa',{}), mas='o tesouro da sala fica'),
'fogo-fátuo': dict(ess='luz', q=('sombra','cala:imaterial'), sinal='uma luz que anda no seu passo', h='foge de quem o segue e segue quem foge', p=('apagar a luz e dar as costas','tira:voa:3',{}), mas='começa colado, no escuro'),
'alma-penada': dict(ess='passagem', q=('sal','cala:imaterial'), sinal='a mesma frase, à mesma hora', h='repete a hora em que morreu', p=('ouvir até o fim','poupa',{}), mas='um bloco inteiro e o teste de medo de sempre; dá uma pista, e ela volta em 7 dias se ninguém resolver'),
'espectro': dict(ess='passagem', q=('luz','cala:dreno'), sinal='geada na soleira, no verão', h='só entra por porta', p=('riscar a soleira com sal','pega:preso:2',{'sal':2}), mas='você também não sai por ali'),
'golem-de-barro': dict(ess='vazio', q=('água','estado:lento'), sinal='pegadas que vão até uma linha e voltam', h='cumpre a ordem ao pé da letra', p=('ficar fora da linha','poupa',{}), mas='o que ele guarda fica com ele; quem acha a letra da ordem (13) passa'),
'gárgula':  dict(ess='peso', q=('som','racha'), sinal='sujeira de pássaro em toda estátua menos numa', h='só cai em quem passa embaixo', p=('jogar um tronco antes','tira:bote:99',{'lenha':1}), mas='o barulho avisa: ninguém surpreende ninguém'),
'elemental-do-fogo': dict(ess='fogo', q=('água','cala:ardente'), sinal='cinza em roda, sem lenha', h='só pisa onde há o que queimar', p=('fazer uma trilha de lenha','engoda:3',{'lenha':3}), mas='depois ele sai maior: +10% de PV'),
'harpia':   dict(ess='som', q=('peso','cala:voa'), sinal='colher, fivela e osso no mesmo ninho', h='brigam entre si pelo que brilha', p=('espalhar sucata polida','engoda_meio:2',{'metal:0':1}), mas='levam o metal'),
'lobisomem':dict(ess='fome', q=('mente','estado:confuso'), sinal='roupa dobrada debaixo de uma pedra', h='volta para buscar a roupa', p=('esperar junto da roupa','tira:regenera:3',{}), mas='de manhã é uma pessoa: se ele morre assim, corre a notícia de um morto. E há quem já tenha sido curado disso'),
'vampiro':  dict(ess='sangue', q=('luz','cala:regenera'), sinal='uma casa que ninguém visita e todos elogiam', h='de dia não sai da sombra do próprio teto', p=('ir ao meio-dia','tira:noturno:99',{}), mas='de dia a casa tem criados vivos: dão o alarme (ninguém o surpreende), e não têm culpa')}
DRAGOES = {   # por tipo; vale para as cinco idades (o PEDE sobe com a categoria: o que cala o filhote não cala o ancião)
'serra':  dict(ess='fogo', q=('gelo','cala:sopro'), sinal='neve derretida em roda', h='depois de comer, dorme pesado de barriga para o lado', p=('ir até 5 dias depois de um ataque','pega:lento:3',{}), mas='alguém pagou essa janela com o gado e a casa'), 'brejo':  dict(ess='água', q=('sal','cala:veneno'), sinal='bolhas em fila na água parada', h='só o focinho fora: respira a cada três rodadas', p=('esperar a seca do verão','tira:veneno:3',{}), mas='só no verão; no brejo seco a cria dele está em volta (2 surucucus)'), 'grutas': dict(ess='sombra', q=('luz','estado:cego'), sinal='paredes lisas de tanto roçar', h='anda de cor: não olha, lembra', p=('mudar as pedras do caminho','pega:confuso:2',{}), mas='gasta um bloco dentro da casa dele')}
GENTE = {   # os chefes de ficha que são gente; xamã, senhor da guerra e guardião herdam a linha da espécie de que são feitos
 'necromante': dict(ess='podridão', q=('sal','estado:calado'), sinal='cova aberta por dentro, e a terra varrida', h='manda os mortos na frente e fica onde os vê a todos', p=('entrar pelo lado dele','lugar:sem_saida',{}), mas='os mortos ficam entre você e a saída'),
 'bruxa': dict(ess='sorte', q=('espinho','estado:calado'), sinal='nó em tudo: na cerca, no cabelo, no capim', h='não começa briga com quem lhe deve nem com quem lhe deu', p=('levar um presente','poupa',{'comida':2}), mas='ela aceita, e um dia cobra um favor')}

# ---------- AS 14 NOVAS ----------
# f: (cat, grau, nível, instinto, atributos, armas, couro, tamanho, traços de hoje, coragem, bando) · teto: (perigo desde, quantos) · pb: o problema · quer: quem mais a quer, e por quê
NOVAS = {
'mutuca': dict(nome='a nuvem de mutucas', f=(1,'D',20,2,(30,90,50,20,70,20),['ferrão'],'pelo','médio',['voa'],0,(1,2)), hab=['brejo'], teto=(2,3), ess='sangue', q=('fogo','estado:cego'), pb='nuvem', sinal='o gado todo virado para o mesmo lado', h='acha quem sangra e esquece os outros', p=('largar carne sangrando','engoda:3',{'comida':2}), mas='no próximo dia a nuvem é maior (+1 na contagem, até o teto)', despojo={'peçonha:1':1}, quer='alquimista (o ferrão ralado faz o sangue correr)'),
'rói-ferro': dict(nome='o rói-ferro', f=(1,'D',24,2,(70,45,80,30,50,10),['presa'],'carapaça','médio',['noturno'],2,(1,2)), hab=['caverna','ruína'], teto=(2,3), ess='fome', q=('sal','racha'), pb='rói', sinal='pregos sumidos e a tábua no lugar', h='larga qualquer briga por ferro velho', p=('jogar sucata','engoda:3',{'metal:0':2}), mas='ele cresce do que come: +5% de PV por metal', despojo={'couro:1':1}, quer='posto e mina pagam pela cabeça; ladrão o quer vivo, para comer cadeado'),
'chama-nome': dict(nome='o chama-nome', f=(1,'D',26,4,(45,70,50,70,80,50),['garra'],'pelo','médio',['bote','noturno'],0,(1,1)), hab=['floresta','campo'], teto=(1,1), ess='mente', q=('som','cala:bote'), pb='voz', sinal='alguém conhecido chamando, longe demais', h='só sabe dizer nome: não sabe responder', p=('perguntar algo que só ele saberia','tira:bote:99',{}), mas='a pergunta gasta um bloco (na masmorra, três lances): se era gente de verdade, ela não o tinha', despojo={'couro:1':1,'osso:1':1}, quer='espião e bardo (a garganta)'),
'gralha-sineira': dict(nome='a gralha-sineira', plural='gralhas-sineiras', f=(0,'F',5,0,(20,90,20,60,90,30),['dente'],'pelo','pequeno',['voa'],-6,(2,4)), hab=['campo','serra','floresta'], teto=(1,9), ess='som', q=('sombra','susto:24'), pb='alarme', sinal='três notas de sino onde não há igreja', h='come na mão de quem vem todo dia', p=('jogar grão','engoda:4',{'comida':1}), mas='vicia: na próxima vez vem uma a mais (até o teto), e elas avisam os outros de onde você está', despojo={'comida':1}, quer='todo quartel e toda casa rica: viva, é o melhor vigia que há'),
'poça-espelho': dict(nome='a poça-espelho', plural='poças-espelho', f=(2,'C',45,4,(60,60,80,50,50,50),['garra'],'pelo','médio',['sem vida'],0,(1,1)), hab=['caverna','ruína'], teto=(2,1), ess='água', q=('sal','cala:espelho'), pb='espelho', sinal='seu reflexo se mexe um instante depois', h='imita quem chega primeiro à beira, e só ele', p=('mandar um à frente, desarmado','alvo',{}), mas='esse um está ao lado dela sem arma', despojo={}, quer='casa nobre (dá para guardar um rosto) e, por isso, a lei'),
'cervo-do-musgo': dict(nome='o cervo-do-musgo', f=(2,'C',40,6,(70,110,70,90,110,80),['chifre'],'pelo','grande',[],-8,(1,1)), hab=['floresta'], teto=(2,1), ess='vida', q=('podridão','estado:enraizado'), pb='poupar', sinal='broto novo em pegada velha', h='não foge de quem vem sem ferro na mão', p=('largar as armas','poupa',{}), mas='sem arma, no perigo que o ermo tiver', despojo={'comida':6,'couro:2':2,'osso:2':2}, quer='todos: nobre pela cabeça, bruxa pelo sangue, druida para ninguém tocar'),
'cava-fundo': dict(nome='o cava-fundo', f=(2,'C',50,4,(110,40,90,40,90,20),['garra'],'carapaça','grande',['agarra'],2,(1,1)), hab=['campo','serra'], teto=(1,1), ess='terra', q=('raio','estado:lento'), pb='debaixo', sinal='roda de terra fofa, e nenhuma formiga', h='vai no passo mais pesado; quem está parado não existe', p=('rolar uma pedra','engoda:2',{}), mas='a pedra o avisa: ninguém o surpreende, e ele sabe onde vocês pararam', despojo={'osso:2':2,'couro:2':1}, quer='mineiro e sitiador de castelo (as unhas)'),
'apaga-lume': dict(nome='o apaga-lume', f=(2,'C',48,4,(80,80,80,60,70,40),['garra'],'pelo','médio',['noturno','agarra'],0,(1,2)), hab=['caverna','ruína'], teto=(2,2), ess='sombra', q=('luz','estado:cego'), pb='bebe-luz', sinal='a chama se inclina para dentro do escuro, sem vento', h='bebe a luz maior primeiro', p=('deixar uma fogueira para trás','engoda:3',{'lenha':2,'tocha':1}), mas='a volta é no escuro', despojo={'couro:2':2}, quer='ladrão e contrabandista (a pele)'),
'trança-de-ratos': dict(nome='a trança-de-ratos', plural='tranças-de-ratos', f=(2,'C',42,4,(40,50,95,60,60,30),['dente'],'pelo','médio',['veneno'],2,(1,1)), hab=['ruína','caverna','brejo'], teto=(1,1), ess='elo', q=('fogo','cala:trança'), pb='trança', sinal='ratazanas em fila, sem comer', h='o bando come por ela: ela mesma nunca vai à comida', p=('grão longe da toca','longe:3',{'comida':3}), mas='o bando que foi volta cheio: +1 ratazana', despojo={'osso:1':1}, quer='ninguém a quer; todo celeiro paga'),
'raposa-de-duas-tocas': dict(nome='a raposa-de-duas-tocas', plural='raposas-de-duas-tocas', f=(2,'C',40,6,(45,120,55,70,100,60),['dente'],'pelo','pequeno',[],-4,(1,1)), hab=['floresta','campo'], teto=(1,1), ess='passagem', q=('espinho','estado:ancorado'), pb='leva', sinal='o rastro acaba no meio do limpo', h='entra por uma boca e sai pela outra: nunca duas vezes a mesma', p=('pôr alguém na outra boca','pega:ancorado:3',{}), mas='pede um companheiro, e ele fica sozinho lá', despojo={'couro:2':1}, quer='quem foi roubado, e quem rouba'),
'boi-de-cerro': dict(nome='o boi-de-cerro', plural='bois-de-cerro', f=(3,'B',90,4,(150,45,150,50,40,20),['chifre'],'carapaça','enorme',['investida'],6,(1,1)), hab=['serra'], teto=(3,1), ess='peso', q=('vento','cala:muralha'), pb='muralha', sinal='rocha lascada à altura do peito', h='não desvia: se erra o homem, acerta a parede', p=('esperá-lo de costas para a pedra','lugar:sem_saida',{}), mas='você também não tem para onde ir', despojo={'comida':12,'couro:2':5,'osso:2':5}, quer='anão (abre galeria melhor que pólvora) e general'),
'garça-velha': dict(nome='a garça-velha', plural='garças-velhas', f=(3,'B',95,6,(75,110,90,100,110,90),['presa'],'pelo','grande',['voa'],2,(1,1)), hab=['brejo','ruína'], teto=(2,1), ess='tempo', q=('sorte','cala:desdiz'), pb='desdiz', sinal='a gota que cai e, por um momento, sobe', h='pesca parada em água limpa: é ali que ela vê o que houve', p=('turvar a água','tira:desdiz:3',{'sal':2}), mas='a água turva é lama: 1 casa por ação', despojo={'osso:2':3,'couro:2':2}, quer='mago (as penas), viúva e juiz: todos têm algo para desfazer'),
'serpe-do-lodo': dict(nome='a serpe-do-lodo', plural='serpes-do-lodo', f=(4,'A',140,6,(120,60,110,100,80,80),['bocarra','cauda'],'escama','enorme',['veneno','apavora'],0,(1,1)), hab=['brejo'], teto=(3,1), chefe=True, ess='vazio', q=('elo','cala:come-magia'), pb='come-magia', sinal='o santuário mais perto perdeu o brilho', h='vai atrás do que é encantado, e larga gente comum', p=('largar um encantado à frente','engoda:3',{}), mas='a peça encantada dorme 7 dias', despojo={'couro:2':6,'osso:2':5,'peçonha:2':2}, quer='o reino dos magos a quer morta; o rei vizinho, o coração (12)'),
'andeja': dict(nome='a andeja', plural='andejas', f=(5,'S',230,0,(260,10,320,120,30,60),['cauda'],'carapaça','enorme',['couraça'],0,(1,1)), hab=['serra','campo'], teto=None, unica=True, ess='sal', q=('água','estado:lento'), pb='passa', sinal='o monte que não estava ali ontem', h='anda para onde a água é doce, um pé por hora', p=None, mas=None, despojo={}, quer='casas e reinos: quem a guia, arrasa um vale sem levantar espada'),
}
INDOLE_NOVA = {'mutuca':(1.0,.9),'rói-ferro':(.8,.5),'chama-nome':(1.0,.8),'gralha-sineira':(.2,0),'poça-espelho':(.1,0),'cervo-do-musgo':(.1,0),'cava-fundo':(.8,.9),'apaga-lume':(.8,.7), 'trança-de-ratos':(.3,.4),'raposa-de-duas-tocas':(1.0,.8),'boi-de-cerro':(.4,.8),'garça-velha':(.2,.3),'serpe-do-lodo':(.8,.8)}      # a forma do K.INDOLE
# teto=(perigo desde, quantos): a forma do K.TETO. Só entra em ermo pela entrada (seção 7) ou em ermo novo (13). Cria como a das outras, mas UMA cabeça nunca vira duas sozinha

# OS NÚMEROS DOS 14 PROBLEMAS (a regra: feras.py). Medidos em provas_feras.py: "só bate" contra "jogada pela resposta".
PB = {
 'nuvem':   dict(teto=.10, abre=1),                       # o teto de um golpe, em PV máximo; por quantas rodadas o fogo a abre
 'rói':     dict(arma=3, cura=.05, entra=.4, armadura=4, metade=.5),
 'voz':     dict(confuso=1, sozinho=2),                   # sozinho e sem saber: as ações que o bote dele tira
 'alarme':  dict(em=4, quantas=(1, 3), gritos=3, casas=8, cat_max=1),
 'espelho': dict(casas=2, cat_max=3),
 'poupar':  dict(volta=2.0, morto=.25, dias=364),
 'debaixo': dict(aberto=1, chamado=2, bote=2.0),
 'bebe-luz':dict(tocha=2, feitico=3, vela=2, pesado=3, luzes=3),
 'trança':  dict(ratos=3, no_buraco=10, saem=2, sozinha=.3, so_defesa=-8),
 'leva':    dict(metade=.5),
 'muralha': dict(corta=.25, aberto=2),
 'desdiz':  dict(vezes=1.0, coragem=8),
 'come-magia': dict(cura=.10, estouro=.25, papo=5, rodadas=3, casas=2),
 'passa':   dict(anda=1),
}
ABERTO = dict(defesa=-6, rende=.40)      # `aberto`: quem ficou exposto (a queda da muralha, o cava-fundo que saiu às cegas): a Defesa dele cai, e o golpe rende mais
TETO_ERMO = {1: 2}; TETO_ERMO_RESTO = 3  # quantas das novas cabem num ermo, pelo perigo


def _nova(k, d):
    """a espécie nova na forma do tabelas_bichos._esp, com o que a caça e o despojo pedem"""
    cat, grau, nivel, instinto, at, armas, couro, tam, tracos, coragem, bando = d['f']; art, nome = d['nome'].split(' ', 1); ch = bool(d.get('chefe'))
    pl = d.get('plural') or ' '.join([nome.split()[0] + 's'] + nome.split()[1:])
    return dict(nome=nome, artigo=art, plural=pl, cat=cat, grau=grau, nivel=nivel, instinto=instinto, atributos=dict(zip(T.ATRIBUTOS, at)), armas=list(armas), couro=couro, tamanho=tam, tracos=list(tracos),
                coragem=coragem, moral='firme' if ch else 'testa', bando=tuple(bando), despojo=dict(d['despojo']), nucleo=ch, chefe=ch, alfa=False, habitat=list(d['hab']), fera=True, nova=True,
                sabe=f"o que se vê: {d['sinal']}")


PLURAL = {'mutuca': 'nuvens de mutucas', 'rói-ferro': 'rói-ferros', 'chama-nome': 'chama-nomes', 'cervo-do-musgo': 'cervos-do-musgo', 'cava-fundo': 'cava-fundos', 'apaga-lume': 'apaga-lumes'}
for _k, _p in PLURAL.items(): NOVAS[_k].setdefault('plural', _p)
ESPECIES = {k: _nova(k, d) for k, d in NOVAS.items()}
TETO = {k: d['teto'] for k, d in NOVAS.items() if d['teto']}      # a forma do tabelas_caca.TETO: (perigo desde, quantos)

# ---------- OS ESTADOS ENQUANTO A ÁREA 2 (reacoes.py) NÃO EXISTE ----------
# com a reacoes na casa, ela é a dona e isto aqui não se lê; sem ela, o estado da quebra vale só estes números, e só por feras.py
MANSO = {'lento': dict(defesa=-2), 'cego': dict(acerto=-6, defesa=-2), 'confuso': dict(acerto=-6), 'preso': dict(defesa=-3), 'enraizado': dict(defesa=-3), 'marcado': dict(defesa=-3), 'pesado': dict(defesa=-3, acerto=-2),
         'ancorado': {}, 'calado': {}, 'encharcado': {}}
FICA = ('preso', 'enraizado', 'confuso')      # com a reacoes na casa: a conta do MANSO destes três dura o prazo da quebra inteiro, mesmo que o bicho se solte ou a dor o acorde (sem isto, usar o meio certo rendia menos que bater)
NAO_PEGA = {'sem vida': ('confuso', 'faminto'), 'imaterial': ('preso', 'gelado', 'encharcado', 'pesado')}

# ---------- O "MAS" DOS PREPAROS QUE TEM CONTA (o resto da coluna `mas` é cena do Mestre, e a tela a diz) ----------
# coragem: soma na do bicho (inverno=True: só no inverno) · pv: soma no PV dele · enche: começa com o PV cheio · conta: mais tantos na contagem do ermo · outro: a contagem que cresce é desta espécie ·
# tempo: põe este tempo na luta · colado: a luta começa colada · sem_saida: também para os seus · chama: por tantas rodadas vem só a quem fez o preparo ·
# voz: quem fez o preparo fica sem voz por tantos turnos · vem: entram na luta mais tantos desta espécie · surpresa=False: ninguém surpreende ninguém · passa: gasta um bloco (na masmorra, três lances) · sabe: a notícia que corre na hora · morto: a que corre se ele morre assim
MAS = {'ratazana': dict(conta=1), 'urso': dict(coragem=4, inverno=True), 'hidra': dict(enche=True), 'rói-ferro': dict(pv=.10), 'elemental-do-fogo': dict(pv=.10), 'mutuca': dict(conta=1), 'trança-de-ratos': dict(conta=1, outro='ratazana'),
       'fogo-fátuo': dict(tempo='escuro', colado=True), 'garça-velha': dict(tempo='lama'), 'espectro': dict(sem_saida='A'), 'boi-de-cerro': dict(sem_saida='A'), 'necromante': dict(sem_saida='A'), 'aranha': dict(surpresa=False),
       'javali': dict(sem_saida='A'), 'lobo': dict(voz=1), 'trasgo': dict(coragem=2), 'serpe': dict(sabe='{nome} sujou de sal o poço de onde a serpe bebia: é o poço de mais gente'), 'dragão': dict(chama=2), 'verme-do-brejo': dict(vem=('surucucu', 2)), 'goblin': dict(conta=1, outro='lobo'),
       'gárgula': dict(surpresa=False), 'vampiro': dict(surpresa=False), 'lobisomem': dict(morto='Acharam um morto no mato, nu, a dois passos da roupa dobrada debaixo de uma pedra: era gente'), 'esqueleto': dict(passa=True), 'dragão-das-grutas': dict(passa=True),
       'chama-nome': dict(passa=True), 'gralha-sineira': dict(conta=1), 'cava-fundo': dict(surpresa=False)}
# os preparos cujo `mas` nenhuma conta cobra: a tela diz que é da cena, e o Mestre julga
MAS_CENA = ('pantera', 'grifo', 'ogro', 'carniçal', 'dragão-da-serra', 'bruxa', 'apaga-lume', 'cavaleiro-da-cova', 'múmia', 'alma-penada', 'golem-de-barro', 'cervo-do-musgo')
MAS_NELE = ('basilisco', 'orc', 'gigante', 'corpo-seco', 'harpia', 'poça-espelho', 'serpe-do-lodo')      # o `mas` já está na regra ou no gasto do próprio preparo (o metal que some, o alvo escolhido, a aposta, só um deles, a peça que dorme)
PREPARO_LADO = {'corça': 'B', 'boi-de-cerro': 'A', 'necromante': 'A'}      # de quem é a falta de saída no preparo `lugar:sem_saida`

# ---------- O MUNDO DELAS ----------
SEMANA = 7                              # um passo das espécies por semana
ESPIA = dict(base=23, cat=3, sobra=5, visto=-10)      # espiar: Percepção e a mão da caça contra base + cat × categoria; passou por `sobra`, sai também o que o quebra; errou por `visto`, ele viu você
APOSTA = dict(contra=32, revanche=7, jogos={'braço': 'Força', 'enigma': 'Vontade', 'pedra': 'Agilidade'})
PERGUNTA = dict(prata=2, vezes=3, dias=7, mao=4, odeia=-4)      # 2 de prata × 3^categoria; uma por pessoa por semana; a categoria que ele alcança: 1, mais 1 a cada `mao` de maestria de caça; a opinião em que ele ensina errado
CONTAM = ('caçador', 'mateiro', 'druida', 'ancião', 'anciã', 'coletor', 'lenhador')      # o papel (ou parte dele) de quem conhece o mato; druida de classe e quem passa de IDADE também
IDADE = 60
VOZ = dict(em=12, dias=60, contra=26)
CERVO = dict(erva='erva:1', dias=91, galhada={'osso:2': 2})
COME = {'rói-ferro': dict(ermo=(('metal:0', 5), ('metal:1', 1)), vila=('metal:0', 5)), 'trança-de-ratos': dict(comida=.01), 'mutuca': dict(por=50), 'raposa-de-duas-tocas': dict(vezes=3, cabe=4)}
BURACO = dict(dias=20)                  # a estrada que o cava-fundo desceu: 1 bloco a mais
ANDEJA = dict(passo=91, aviso=10, fecha=20, sal=30, campo=180, mortos=364, perde=.20)
DIZEM = 'dizem que '                    # a página que alguém contou errada começa assim: não vale na luta, e a primeira quebra de verdade a reescreve
