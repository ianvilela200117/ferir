# 13 · SÓ O MESTRE (não ler quem joga)
Nada daqui vai em `texto=`, `historia`, notícia, nome de tarefa ou commit. A seção 1 é código: copiar inteira, sem os comentários, para o bloco `TERRAS` de `tabelas_segredo.py`; a regra que só está num comentário se escreve em `terras.py`. As outras são para quem narra. O que está marcado **(aceito)** inventa passado que outra área também toca: o integrador aceitou, contanto que nenhuma linha da crônica mude.

## 1. As tabelas para o código
### 1.1 Onde fica cada coisa
```python
ONDE = {   # k: hospedeiro (recanto) ou (povoados vizinhos, longe) do ermo que nasce ao ser achado. `mapa`: se ganha x,y
 'caldeiras': dict(vizinhos=['pinhal_do_ferro'], longe=2, mapa=True), 'lingua': dict(vizinhos=['porta_da_neve'], longe=2, mapa=True, depois='r_grundar'),
 'colo': dict(host='penhascos_das_aguas'), 'mata': dict(host='bosque_do_urso'), 'vela': dict(host='mina_da_nevoa_13'),
 'calada': dict(vizinhos=['varzea_da_nevoa'], longe=1, mapa=True), 'areia': dict(vizinhos=['foz_da_penha'], longe=1, mapa=True, depois='r_mares'),
 'fundo': dict(rota='foz_da_penha>barra_grande', depois='r_mares'), 'mar': dict(rota='*', depois='r_mares'), 'posto': dict(host='bosque_do_urso', boca=('ruinas_da_garca', 'c')),
 'cratera': dict(evento='queda'), 'campo': dict(host='charneca_dos_sinos', guerra=781), 'passo': dict(host='penhascos_das_aguas', outra='grutas_do_vento'),
 'lenta': dict(host='grutas_do_vento'), 'encruzilhada': dict(estrada='*'), 'terceiro': dict(vizinhos=['candeia'], longe=1, mapa=False, depois='r_grundar'),
 'boca': dict(vizinhos=['vau_do_eco'], longe=1, mapa=False, depois='r_orvalia'), 'casal': dict(vizinhos=['ermida_verde', 'ponte_da_cruz'], longe=2, mapa=False),
}   # vizinho que ainda não acordou: o lugar espera. `depois`: só abre pista passada a ponte daquele reino
VEIOS_TERRAS = {   # os de VEIOS_ENTRADA (01) ficam onde estão; o recanto só diz por onde se chega. Aqui só o que falta
 'caldeiras': {'cobre-de-brasa': (4, 4)}, 'lingua': {'aço-da-geada': (6, 6)}, 'calada': {'lírio-cego': (3, 3)}, 'areia': {'âmbar-de-véspera': (3, 3), 'amieiro-afogado': (6, 6)},
 'fundo': {'bronze-da-maré': (5, 5), 'chumbo-mudo': (4, 4)}, 'cratera': {'ferro-de-estrela': (4, 4)},
}   # o ferro-mãe (3) NÃO entra em `veios`: forja funda, saga da 04
RECANTO_DE = {   # material que só se tira dentro do recanto (o resto do ermo continua como a 01 deixou)
 ('penhascos_das_aguas', 'flor-da-geada'): 'colo', ('penhascos_das_aguas', 'ferro-da-outra-margem'): 'passo', ('grutas_do_vento', 'ferro-da-outra-margem'): 'passo', ('grutas_do_vento', 'ferro-de-amanhã'): 'lenta',
 ('bosque_do_urso', 'avô-da-mata'): 'mata', ('bosque_do_urso', 'cerne-verde'): 'mata', ('mina_da_nevoa_13', 'azougue-velho'): 'vela',
}   # o ouro-dalva fica na sala 36 da Garça e tira-se ali, venha-se pelo Posto ou por dentro; ferro-de-ceifa sai da charneca de dia, sem recanto; dentro do campo, +4 no teto depois da `paz`
SOLTOS = {   # material alto sem lugar da 13: onde está e quem já o sabe no Dia 432 (nenhum destes nomes vai à tela)
 'ferro-cego': 'ruinas_do_urso_35', 'prata-viúva': 'cripta_dos_vericor_8', 'chumbo-mudo': 'cripta_dos_miraves_6', 'candeia-de-cova': 'cripta_dos_miraves_3', 'osso-de-gigante': 'penhascos_das_aguas',
 'cobre-irmão': 'ruinas_do_urso_24', 'vespeiro-azul': 'ruinas_da_garca_20', 'roseira-da-penha': 'penha_das_rosas', 'ouro-dormido': 'covil_dos_sinos_3', 'fio-de-trovão': 'penhascos_das_aguas, chuva', 'ouro-de-tolo': 'um de três rejeitos (01 SO §2)',
}
FILA = ['calada', 'caldeiras', 'posto', 'campo', 'vela', 'lenta', 'mata', 'passo', 'casal', 'colo']   # ordem de desempate; ganha sempre o mais perto dele. O colo só abre do Dia 600 em diante (a flor pede inverno: 638)
# render um dos dois guardas que ninguém rendeu (o Posto; o Fiel, da 03) tira 6 do número do outro, se o jogador lhe contar
RENDIDO = dict(pares=('posto', 'fiel'), numero=-6)
```
### 1.2 As marcas (35)
`(sala, olho, inteira, meia)`; a meia acaba em "?". `boca` no comentário: a página da boca vem junto com a inteira.
```python
MARCAS = {
 'cripta_dos_miraves': [
  (1,'forja','A tranca da porta de pedra foi batida por fora, em ferro mole, com pressa: três cravos onde se põem seis.','três cravos na tranca?'),
  (2,'letra','Doze nomes na parede da capela, na mesma letra. Nove têm cruz. Três não.','uma lista de nomes, alguns com cruz?'),
  (4,'osso','Nas oferendas há prato, colher e osso de rato roído com dente de gente. Ninguém oferece isso a morto.','uma cozinha, na câmara das oferendas?'),
  (5,'pedra','A laje do canto sua e está fria por baixo. Há vão, há água, e o degrau que se vê é alto demais.','a laje soa oca?')],      # boca c
 'cripta_dos_vericor': [
  (1,'letra','O nome na porta foi aberto de uma vez, por quem não era canteiro. Vericor não é nome de casa: é nome de um homem.','um nome mal aberto na porta?'),
  (2,'forja','Os cravos dos caixões são todos do mesmo ferro e da mesma semana.','cravos todos iguais?'),
  (4,'fé','O rito da parede é o de quem morre por mão de outro. Rasparam essa linha e ainda se lê com o dedo.','uma linha raspada no rito?'),
  (7,'osso','Sete jazigos, sete idades, uma criança. Todos com a mesma mancha nos dentes.','a mesma mancha em todos?'),
  (9,'pedra','No ossário o ar puxa para baixo e cheira a gruta. Alguém tirou os ossos da frente, faz tempo.','sai vento do ossário?')],   # boca b
 'mina_da_nevoa': [
  (1,'letra','O livro de ponto acaba numa quinta. Entraram onze. Nenhum nome tem o risco da saída.','um livro de ponto sem fim?'),
  (3,'forja','A última picareta da forja foi temperada para romper escora, e não rocha. No cabo, a senha de quem fica preso: dois riscos, dois riscos.','uma picareta estranha?'),
  (5,'caça','O que vive aqui não passa do poço velho. As pegadas chegam, param, e voltam de costas.','as pegadas param?'),
  (6,'pedra','O veio escondido tem do outro lado uma galeria redonda, roída, que não é de gente. Vai para o norte.','a parede é fina aqui?'),   # boca c
  (8,'pedra','O teto da escada está preto de palha, e a fumaça desceu. Ninguém faz fogo de palha para descer: faz para fechar.','fuligem no teto da escada?')],
 'ruinas_da_garca': [
  (1,'forja','O portão está inteiro. As dobradiças nunca foram forçadas: caíram de velhas.','o portão não foi arrombado?'),
  (4,'caça','No pátio, os que correram correram para o poço, não para o portão.','todos na mesma direção?'),
  (7,'letra','Uma carta de paz com o selo do sal, chegada na véspera. Ninguém a tinha aberto.','uma carta com o lacre inteiro?'),
  (8,'osso','No quartel morreram deitados, de bota no chão. Ninguém gritou.','a guarda estava dormindo?'),
  (16,'pedra','O poço do pátio de baixo tem degrau na parede e porta no fundo. A tranca é por dentro, e está aberta.','há degraus no poço?')],   # boca b
 'ruinas_do_urso': [
  (1,'letra','O brasão do pórtico foi picado depois, com calma, por quem recebeu por dia.','um brasão apagado?'),
  (2,'forja','As pontas de flecha no corredor são de arsenal, todas com a marca da mesma mão. Bando não tem arsenal.','flechas todas iguais?'),
  (6,'osso','Na cozinha havia comida para trinta e berço para nove. Não era quartel de ninguém.','muito berço para um quartel?'),
  (7,'letra','Na parede do quartel alguém contou os dias de paz: trinta e quatro anos. A conta para em 745.','uma conta riscada até parar?'),
  (24,'pedra','Atrás da tapeçaria há porta baixa. O chão está gasto por pé pequeno, num sentido só: saindo.','uma porta baixa?')],   # boca b
 'toca_do_sal': [
  (3,'caça','No salão do fogo há cinza de lenha escolhida, uma camada por ano, sempre fina. Goblin não guarda lenha boa.','camadas de cinza?'),
  (4,'pedra','O poço é obra de gente, com degrau de ferro até um buraco seco, para o lado de Várzea Brava.','degraus de ferro no poço?'),   # boca b
  (5,'letra','Três traços e um círculo, riscados muitas vezes; debaixo do último, em letra de guarda: "se vier, leva de volta".','três traços e um círculo?'),
  (12,'osso','Os ossos do canto são de guarda velho, de fome, e foram postos em fila por quem veio depois.','ossos arrumados?')],
 'toca_do_touro': [
  (1,'forja','A corrente do portão foi solta da roda por dentro, elo por elo, e guardada com óleo.','a corrente não foi partida?'),
  (3,'letra','Um livro de soldo. A última coluna repete a mesma palavra, mês por mês, dois anos: "não veio".','um livro de contas?'),
  (6,'osso','No canto dos ossos há um casal na mesma cova. Ela é gente. Ele não é. Morreram velhos.','dois na mesma cova?'),
  (8,'manha','A despensa tem parede falsa; atrás, um túnel de guarda desce para o lado de Ponte da Cruz.','a parede da despensa é nova?')],   # boca b
 'covil_dos_sinos': [
  (1,'caça','Pegada de gente entrando com peso e saindo leve. Muitas, de muitos anos.','pegadas velhas de bota?'),
  (2,'letra','Nove nomes, cada um com um ano ao lado. O último: 1128.','nomes na pedra?'),
  (4,'forja','A fenda foi alargada a ponteiro, por mão de anão, sem um golpe que faça eco.','a fenda foi aberta à mão?')],   # boca b
}   # sem sair do nível 1 e sem passar pelo chefe: Miraves 4, Vericor 3, Mina 4, Garça 4, Urso 4, Sal 3, Touro 4
RESPOSTAS = {   # as três que a tela oferece; a certa está em CERTA, e a tela nunca o diz
 'cripta_dos_miraves': dict(a='enterraram doentes que ainda estavam vivos', b='alguém roubou a cripta e a fecharam por vergonha', c='os mortos já se levantavam e os Valedel ficaram para segurar a porta'),
 'cripta_dos_vericor': dict(a='uma peste que ninguém anotou', b='uma casa inteira envenenada, e quem fechou a porta ficou com o lugar dela', c='mataram-se todos por uma jura'),
 'mina_da_nevoa': dict(a='nada: morreram na queda', b='o que morava embaixo imitou gente para chamar mais', c='havia gente viva batendo, e quem estava fora abafou a boca'),
 'ruinas_da_garca': dict(a='pelo poço, que alguém deixou aberto ao fugir', b='pelo portão, por traição da guarda', c='já estavam lá dentro, como hóspedes'),
 'ruinas_do_urso': dict(a='a guerra da Ponte, com o ano errado', b='nenhuma: foi ordem de casa nobre, em tempo de paz', c='um bando que virou lenda'),
 'toca_do_sal': dict(a='a estrada do sal', b='os goblins do Souto', c='a serra e o que dorme nela, e uma coisa que tinha de voltar para lá'),
 'toca_do_touro': dict(a='ficou: sem soldo, abriu o portão e se misturou', b='morreu toda no portão', c='vendeu a torre aos orcs e fugiu rica'),
 'covil_dos_sinos': dict(a='ladrões que tiveram sorte', b='gente que foi levar, não buscar', c='ninguém: os nomes são dos comidos'),
}
CERTA = {'cripta_dos_miraves':'a','cripta_dos_vericor':'b','mina_da_nevoa':'c','ruinas_da_garca':'a','ruinas_do_urso':'b','toca_do_sal':'c','toca_do_touro':'a','covil_dos_sinos':'b'}
```
### 1.3 As bocas (as onze que não são a de entrada)
```python
BOCAS = {
 'cripta_dos_miraves': {'b': dict(sala=6,  de='souto_das_aguas', nome='o poço seco do Souto', acha='procurar na sala 6, ou os meninos de Várzea da Névoa: a cantiga diz a fundura'),
                        'c': dict(sala=5,  de='vale_do_corvo',   nome='a escada de gente alta', acha='marca 4, ou a Fundura 10 da casa dele (9)', blocos=2)},   # sai na casa dele. Também entra por ela
 'cripta_dos_vericor': {'b': dict(sala=9,  de='grutas_do_vento', nome='o sopro do ossário', acha='marca 5')},
 'mina_da_nevoa':      {'b': dict(sala=13, de='grutas_do_vento', nome='a boca errada', acha='golpe no Passo, ou cruzar', regra='passo'),   # a sala 13 é também a Vela: o ar conta
                        'c': dict(sala=6,  de='baldios_de_pinhal_do_ferro', nome='a galeria roída', acha='marca 4, ou seguir o boi-de-cerro')},   # é a primeira galeria oca da área 3
 'ruinas_da_garca':    {'b': dict(sala=16, de='ermida_verde', nome='a porta do poço', acha='marca 5, ou as duas casas de Ermida Verde'),
                        'c': dict(sala=36, de='bosque_do_urso', nome='a porta do Posto', acha='Custódio abre (seção 3 do desenho)', guarda='posto')},   # porta de fora, direto no nível 3: não passa por escada nenhuma
 'ruinas_do_urso':     {'b': dict(sala=24, de='penha_das_rosas', nome='a porta das crianças', acha='marca 5', guarda='fiel')},   # acordado o Fiel, só passa desarmado, rendido ele, ou lutando
 'toca_do_sal':        {'b': dict(sala=10, de='varzea_brava', nome='a cisterna', acha='marca 2')},
 'toca_do_touro':      {'b': dict(sala=10, de='capoeiras_de_ponte_da_cruz', nome='o túnel do soldo', acha='marca 4')},   # atalho por baixo da estrada mais perigosa
 'covil_dos_sinos':    {'b': dict(sala=4,  de='ribeira_do_lobo', nome='a porta dos que devolvem', acha='marca 3, ou a Terceira Luz')},   # por ela a vigília não conta o primeiro passo
}
```
Mina e Grutas são o maior atalho do reino, e ele obedece ao Passo: só se cruza com alguém vindo no sentido contrário. Enquanto o Passo não tiver nascido, a boca `b` da Mina não aparece. A do Covil não rende tesouro: rende chegar.
### 1.4 Os fins (24)
```python
FINS = {
 'cripta_dos_miraves': {
  'contar': dict(nome='dizer os doze nomes na praça de Várzea da Névoa', onde='varzea_da_nevoa', pede={'marcas':3,'certo':1}, faz=[('limpa',),('frente','cripta_dos_miraves','barra'),('vagantes','esqueleto',-9),('fama',4)], acaba=1, volta=[(12,'um Valedel de outro nome vem agradecer, e pedir os ossos',[('porta','casa valedel',0,'ossos')])]),   # é ele o vivo da casa que a `paz` do Campo dos Dois Lados pede. o guardião se deita sozinho. O coveiro tem neto em Várzea: farpa
  'selar':  dict(nome='fechar o que está embaixo', sala=5, pede={'pagina':'lugar/cripta_dos_miraves@poco','coisa':('sal',6),'nome':'dito em voz alta','gente':'quem aceite ficar'}, faz=[('limpa',),('frente','cripta_dos_miraves','barra'),('boca','b','tapa'),('boca','c','tapa')], acaba=1, volta=[(28,'quem ficou manda dizer que está frio e que não desçam',[])]),   # a pessoa sai do jogo, viva: papel `vigia`, lugar a cripta. Nunca o jogador sem ele dizer
  'abrir':  dict(nome='tirar a tranca e deixar que saiam', sala=1, pede={'marcas':2}, faz=[('vagantes','esqueleto',-3)], volta=[(1,'três saem de noite, atravessam a aldeia e sentam à porta das casas que foram deles',[('noticia','os mortos vieram para casa',3)]),(9,'uma família os deixou entrar. As outras mudam-se',[('pop','varzea_da_nevoa',-12)])], rival=1)},
 'cripta_dos_vericor': {
  'calar':     dict(nome='refazer a linha raspada e ir embora', sala=4, pede={'marcas':3,'gente':'fé'}, faz=[('limpa',),('vagantes','corpo-seco',-9),('abrigo',4)], acaba=1),
  'gilela':    dict(nome='levar o anel a quem tem a coroa', onde='vale_do_corvo', pede={'certo':1,'coisa':('anel-de-vericor',1)}, faz=[('lembra','casa orirena',-1),('fama',2)], volta=[(20,'ela paga com um favor da coroa e com um homem que o segue',[('porta','gilela',0,'favor')])], rival=1),
  'as_outras': dict(nome='contar aos Astolan, aos Astasal ou aos Terigar', onde='pedra_verde|castro_do_sal|varzea_brava', pede={'certo':1,'coisa':('anel-de-vericor',1)}, faz=[('lembra','casa orirena',-5),('noticia','a coroa é de criado',4)], volta=[(30,'a leitura de um papel é adiada, e ninguém diz qual',[])], rival=1),   # 12: +1 passo na coroa partida
  'devolver':  dict(nome='pôr o anel no dedo de quem o perdeu', sala=8, pede={'marcas':4,'coisa':('anel-de-vericor',1)}, faz=[('limpa',),('vagantes','esqueleto',-9)], acaba=1)},   # os jazigos calam. O segredo fica só com ele
 'mina_da_nevoa': {
  'escorar': dict(nome='tomar o lugar de quem segura', chefe='segura-teto:curar', faz=[('abrigo',8)], volta=[(15,'os velhos descem pela primeira vez, de chapéu na mão',[])], rival=1),
  'abrir':   dict(nome='cavar onde bateram', sala=9, pede={'certo':1,'gente':'pedra'}, custo={'blocos':3}, faz=[('fama',5),('lembra','papel ancião em pinhal_do_ferro',-3)], volta=[(1,'atrás há onze, sentados em roda. Quem batia não era nenhum deles',[]),(10,'onze casas querem o seu; três não querem que se fale',[('noticia','a Mina devolveu os homens',4)])], rival=1),   # escorar: a escora é a obra que cura o chefe (03 §2.7): não se cobra outra. O metal a mais de Pinhal é do trato de aliar, da 3: aqui não se soma
  'soterrar':dict(nome='derrubar a viga e deixar embaixo o que é de baixo', sala=8, pede={'marcas':2}, faz=[('limpa',),('soterra',2),('vagantes','goblin',-9)], acaba=1),   # o corpo de Drastum e os dois martelos ficam lá para sempre: a tela avisa
  'responder':dict(nome='bater de volta, dois e dois', sala=9, pede={'marcas':2,'vivo':'segura-teto'}, faz=[], volta=[(1,'param de bater. O Segura-Teto vira a cabeça para você',[]),(7,'batem na sua oficina, por baixo: três e dois',[('pagina','lugar/cripta_dos_miraves@boca-c','a escada de gente alta passa por aqui')])])},
 'ruinas_da_garca': {
  'porta':    dict(nome='levar a chave à porta que nunca abriu', chefe='mestre-ontem:curar', faz=[('limpa',),('vagantes','esqueleto',-9)], acaba=1),
  'fechar':   dict(nome='fechar a porta do poço, na noite deles', sala=16, pede={'certo':1,'hora':'noite','vivo':'mestre-ontem'}, faz=[('limpa',),('vagantes','esqueleto',-9),('boca','b','tapa')], acaba=1, volta=[(3,'na noite deles, dormiram. Mestre Ontem amanhece velho, e fala',[('pagina','reino/r_hoje@1134','como acabou o Vale da Bruma')])], rival=1),
  'acusar':   dict(nome='dizer em Ermida Verde quem deixou a porta aberta', onde='ermida_verde', pede={'certo':1}, faz=[('fama',2),('lembra','casa rego_ermida_verde',-6)], volta=[(18,'uma das duas casas vai embora de noite; a outra põe flores no poço',[('pop','ermida_verde',-7)])]),   # as duas casas do poço: a dos Rego (Nelo), que fica, e uma sem ficha, que vai
  'reerguer': dict(nome='trazer gente para morar', sala=1, pede={'fim':'limpa','fama':20,'coisa':('madeira:0',40)}, faz=[('abrigo',1),('perigo','bosque_do_urso',-1)], volta=[(60,'seis famílias, uma horta e um nome novo no portão. Pagam-lhe em pouso',[('noticia','há luz no Vale da Bruma',4)])])},   # vira ponto de descanso com gente; povoado novo de verdade é da 12
 'ruinas_do_urso': {
  'render':  dict(nome='render o Fiel no posto', chefe='fiel:curar', pede={'gente':'sabina|casa falaroz'}, faz=[('limpa',),('boca','b','abre'),('fama',5)], acaba=1, volta=[(25,'os Astasal perguntam, com educação, quem foi o ferreiro',[('porta','casa astasal',0,'pergunta')])]),
  'brasao':  dict(nome='refazer o brasão picado', sala=1, pede={'certo':1,'gente':'forja'}, custo={'blocos':2}, faz=[('noticia','o brasão que ninguém se lembra voltou ao pórtico',4),('lembra','casa astasal',-3)], volta=[(40,'alguém deixa sal e pão debaixo dele. Não é gente daqui',[])]),   # chama Sabina sem ninguém ir às Marés
  'netos':   dict(nome='levar a conta dos dias a Penha das Rosas', onde='penha_das_rosas', pede={'certo':1,'marcas':4}, faz=[('fama',2)], volta=[(14,'três casas de lá têm uma cantiga de porta baixa, e não sabiam de quê',[('pagina','lugar/ruinas_do_urso@boca-b','a porta das crianças')]),(45,'vêm em romaria ao pórtico, e o Souto tem gente andando de dia',[('bichos','souto_das_aguas','goblin',-3)])])},
 'toca_do_sal': {
  'trato': dict(nome='combinar com o xamã: vocês acendem, eu levo a lenha', sala=13, pede={'certo':1,'gente':'caça'}, custo={'madeira:0':6}, faz=[('limpa',),('vagantes','goblin',-9),('perigo','estrada_pedra_velha_varzea_brava',-1)], acaba=1, volta=[(90,'acenderam na noite certa. Do outro lado da serra, outra luz respondeu',[('pagina','lugar/penhascos_das_aguas@terceira','há uma terceira')])], rival=1),
  'luz':   dict(nome='limpar a torre e pôr gente a acender', sala=3, pede={'fim':'limpa','gente':'quem aceite ficar'}, faz=[('perigo','estrada_pedra_velha_varzea_brava',-1),('abrigo',3)]),
  'apagar':dict(nome='apagar o fogo e esquecer isto', sala=3, pede={'marcas':1}, faz=[('dorme','covil_dos_sinos_3',-60)])},   # `limpar` sem `luz` em 30 dias faz o mesmo. Uma vez só no save. A tela diz só: "a torre ficou escura pela primeira vez"
 'toca_do_touro': {
  'soldo':   dict(nome='pagar o soldo atrasado', sala=14, pede={'certo':1,'pagina':'lugar/toca_do_touro@2'}, custo={'prata':90}, faz=[('limpa',),('perigo','estrada_ponte_da_cruz_ermida_verde',-1),('vagantes','orc',-9),('bichos','penhascos_das_aguas','orc',-6)], acaba=1, volta=[(30,'guarda orc na estrada, com a bênção mal lida de seiscentos anos atrás. Cobram pedágio justo',[('noticia','há guarda no Bosque, e é orc',4)]),(365,'o soldo do ano',[('porta','guarda do touro',0,'soldo 20')])], rival=1),   # a prata vai para a toca e gasta-se em Ponte da Cruz
  'sangue':  dict(nome='levar Boskul a ver a cova do casal', sala=6, pede={'certo':1,'gente':'boskul'}, faz=[('lembra','boskul',+6),('noticia','os meio-orcs de Belogar vêm da guarda do rei',3)], volta=[(20,'meio-orcs de quatro vilas passam pela estrada para ver. Alguns ficam',[('vagantes','orc',-1)])]),
  'cobrar':  dict(nome='levar o livro do soldo à coroa', onde='vale_do_corvo', pede={'certo':1,'coisa':('livro-do-soldo',1)}, faz=[('lembra','casa orirena',-2),('fama',3)], volta=[(20,'a coroa reconhece a dívida e não a paga. Agora é escrito',[('pagina','reino/r_hoje@soldo','a coroa deve à guarda do Touro')])])},   # com esta página, `soldo` custa 45: a outra metade a coroa dá em terra
 'covil_dos_sinos': {},
}
COISAS = {'anel-de-vericor': 'cripta_dos_vericor_7, no dedo da criança: `procurar` com olho `osso` ou `letra`; peça Comum sem poder', 'livro-do-soldo': 'toca_do_touro_3, junto da marca 2'}
LETRA = {   # a ordem escrita nos golens de barro: (sala onde está a letra, a frase)
 'ruinas_da_garca': (5,  'NINGUÉM ENTRA DEPOIS DO SINO'),          # dizer que o sino ainda não tocou
 'ruinas_do_urso':  (2,  'DEIXA PASSAR QUEM NÃO ALCANÇA O TRINCO'),  # passa criança; e anão, se se abaixar
 'mina_da_nevoa':   (4,  'SEGURA ATÉ EU VOLTAR'),                  # a mesma mão que fez o Segura-Teto; reescrever aqui não muda o de lá
}
```
`pede['nome']`: a tela pergunta "que nome?" e aceita qualquer um de morto que ele saiba; é o que fica preso junto. O que acorda no Urso e na Garça segue o calendário da área 3. A trama `mesma_noite` (15) e os fins `porta` e `fechar` são a mesma história: quem chegar primeiro escreve `fim`, o outro o lê. O poço (`@poco`) aprende-se na primeira passagem pela boca `c`, ou pelo cruzamento 2. **Se um rival limpar:** morrem os fins com `rival=1`; "contar" e "acusar" ficam, porque a verdade não depende de quem limpou.
### 1.5 A verdade dos achados (`sorte_fixa('terras|verdade|K')` escolhe 0 ou 1)
`(verdade, sinal para quem tem o olho, volta, se deixou)`.
```python
VERDADES = {
 'banca': [('é de uma viúva que confia', 'o prato tem conta certa de quem pagou hoje', 'quem pagou acha pouso de graça na vila seguinte, sempre', 'o prato some em 7 dias; a banca fecha'),
           ('é armadilha de coletor: quem não paga é seguido', 'as moedas do prato são novas e iguais', 'quem levou sem pagar recebe multa de 20 na porta; quem pagou, é recomendado', 'multam um lavrador que ele conhece')],
 'cavalo': [('o dono fugiu ferido e está a 300 passos', 'o sangue é do lado de fora da sela', 'vivo, vira mensageiro dele, um recado por estação', 'acham-no morto: o cavalo levou outros'),
            ('o cavalo é roubado e a carta é a prova', 'a sela não é da medida do cavalo', 'aberta, compromete quem a leu; fechada, um capitão deve um favor', 'o ladrão volta e passa por vítima')],
 'enforcado': [('inocente: viu o que não devia', 'a corda é de guarda', 'testemunha viva (14) contra o capitão de um lugar', 'a notícia diz que confessou'),
               ('matou uma criança e disse', 'os nós foram dados por muitas mãos', 'solto, faz de novo em 30 dias; o nome de quem cortou a corda corre junto', 'a mãe sabe que alguém passou e não cortou, e agradece')],
 'ponte': [('a aldeia cortou para o coletor não passar', 'serraram do lado de lá', 'consertada, o coletor passa e a aldeia perde o inverno; deixada, a mãe dela guarda-lhe a passagem', 'alguém conserta em 15 dias'),
           ('há febre do lado de lá, e a menina é a única em pé', 'não há fumaça em casa nenhuma', 'atravessar com cura salva 6 e gasta 3 curas; consertar espalha: a frente da peste anda 1', 'a menina atravessa sozinha, com febre')],
 'eixo': [('é sal grosso contrabandeado para a guerra', 'peso demais para o tamanho', 'quem viu pode vender ou calar; os guardas pagam para calar uma vez só', 'a carga chega; o preço do sal dobra num lado'),
          ('é gente: crianças para as Marés', 'a lona respira', 'olhar e calar pesa: farpa em quem estiver junto; soltar faz inimigo com nome', 'uma delas foge e chega a Várzea Brava contando do ferreiro que consertou')],   # a prata do conserto sai do estoque do lugar de destino
 'meio_mapa': [('a outra metade está com o irmão de quem cortou, na mesma estrada', 'o corte é de quem divide em partes iguais', 'juntas, dão a boca b da Toca do Sal', 'o irmão vem perguntar na taverna'),
               ('é isca: quem procura a outra metade é roubado', 'o papel é velho e a tinta é nova', 'quem aparece quer a folha que ele leva, não a que oferece', 'outro cai; bando +1 na estrada')],
 'fogueiras': [('os dois dizem a verdade: eram um bando só, e brigaram', 'os dois lados amarram o cavalo do mesmo jeito', 'juntos à roda, contam onde está o que dividiam', 'um grupo mata o outro na noite'),
               ('nenhum é ladrão: são as duas metades de uma aldeia queimada', 'há panela de casa nos dois', 'juntos, vão morar onde ele disser: pop +20 lá', 'chegam separados, em duas vilas')],
 'crianca': [('a pedra é cobre-de-brasa, de um veio perto da casa', 'o pano está chamuscado', 'pago justo, a família vende só a ele; pago com pães, a guilda chega antes', 'a família muda-se, rica ou enganada'),
             ('é ferro de estrela, um caco: o céu já cai em pedaço', 'pesa como cabeça de martelo', 'é o primeiro sinal da queda (1); quem o levar leva também os homens que o querem', 'magos compram a casa inteira')],   # se a estrela da 1 já caiu, vale a primeira
 'cova': [('é aviso de cobrador para {conhecido}', 'a terra foi posta por quem sabe cavar', 'avisado, ele conta a quem deve; apagado o nome, o cobrador vem conversar', 'o conhecido some em 20 dias'),
          ('foi o próprio, para sumir', 'a cova está vazia e tem mantimento', 'cavar estraga o plano: ele fica, com medo e com raiva; calar dá uma alma que lhe deve tudo', 'dá certo; e a mulher dele chora de verdade')],
 'trocador': [('a folha é boa e é de um morto dele', 'a letra é a mesma da dúvida que ele tem em casa', 'é a folha que Ferord fez de Vericor', 'o velho a troca com um rival'),
              ('a folha é boa; a dele vai para quem paga', 'o saco tem lacre de guilda', 'o que ele deu vaza em 7 dias, com tudo o que tinha', 'nada')],
 'fumaca': [('é a fumaça do Casal', 'quem cozinha ali apaga o fogo antes de o vento virar', 'vale a pista `coisa` do Casal; desenhada, é 1 dos 3 rastros', 'nada, e isso é bom'),
            ('desertores da guerra das Torres, com família', 'as sentinelas são boas', 'escondem um amigo dele por um inverno; desenhados, vem o capitão', 'roubam uma carroça de comida')],
 'bigorna': [('o ferreiro a jogou fora depois da peça que matou o filho', 'há uma lasca que não é de uso', 'ele está vivo, a uma vila dali, e ensina a quem lha devolver sem perguntar', 'um ferro-velho a parte em três'),
             ('caiu de carga roubada: a marca da guilda foi limada', 'a lima é nova', 'usada na oficina, um dia alguém reconhece o som', 'a guilda acusa o ferreiro mais próximo')],   # a fixa da entrada: 0
 'pegada': [('alguém comprou a bota de Ferord, e o cravo é da forja da família', 'o passo é mais comprido que o dele', 'leva a quem saqueou Vericor e guardou a folha', 'o homem é morto por causa da bota'),
            ('um rival anda com o seu cravo para lhe pôr a culpa', 'afunda no calcanhar de propósito', 'alcançado, confessa quem paga; senão, em 10 dias há crime com a sua pegada', 'o crime acontece igual')],
 'procissao': [('vão cantar à Charneca para ele não acordar; a cadeira é de quem morreu este ano', 'cantam para dentro', 'quem entra na fila aprende a cantiga: +20 dias de sono, uma vez', 'faltou voz: −5 dias'),
               ('levam comida aos dos seus que viraram lobo', 'há pão cozido e carne crua', 'quem calar ganha a família do Sineiro (3); quem contar, perde Souto Negro', 'um deles não volta')],
}
```
`RENDE`, com os verbos de `VERBO`; `{vila}` é o próximo povoado da viagem, `{conhecido}` o da cova.
```python
RENDE = {   # (achado, verdade): {letra: verbos}
 ('banca',0): {'a': [('pagina','caso/banca','quem paga sem ninguém ver dorme de graça na vila seguinte')]}, ('banca',1): {'a': [('fama',1)], 'b': [('porta','o coletor da estrada',0,'multa 20')]},
 ('cavalo',0): {'b': [('porta','o dono do cavalo',0,'recado')]}, ('cavalo',1): {'a': [('porta','um capitão',0,'culpa')], 'b': [('porta','um capitão',0,'favor')], 'c': [('fama',-3)]},
 ('enforcado',0): {'a': [('porta','o homem da corda',0,'testemunho')]}, ('enforcado',1): {'a': [('noticia','o da corda fez de novo, e dizem quem o soltou',4),('fama',-4)]},
 ('ponte',0): {'a': [('noticia','o coletor passou pela ponte nova',3),('fama',-2)], 'c': [('pagina','caso/ponte','a mãe da menina guarda a passagem')]}, ('ponte',1): {'a': [('frente','peste','anda')], 'b': [('fama',4)]},   # b: só com as 3 curas
 ('eixo',0): {'b': [('porta','os guardas da lona',0,'calar 14')]}, ('eixo',1): {'a': [('noticia','uma criança fugida fala do ferreiro que consertou o eixo',4),('fama',-3)], 'b': [('porta','o dono da carga',0,'ameaça'),('fama',3)]},   # b: se soltou; se calou, só a farpa
 ('meio_mapa',0): {k: [('porta','o irmão de quem cortou',0,'juntar as metades: dá `lugar/toca_do_sal@boca-b`')] for k in 'ab'}, ('meio_mapa',1): {'b': [('porta','quem procura a metade',0,'troca, e é roubo')]},
 ('fogueiras',0): {'c': [('bem','remédio',3)]}, ('fogueiras',1): {'c': [('pop','{vila}',20)]}, ('crianca',0): {'a': [('bem','cobre-de-brasa',1)], 'b': [('bem','cobre-de-brasa',1),('porta','a mãe da criança',0,'venda')], 'c': [('pagina','lugar/caldeiras','a pista `coisa`')]},
 ('crianca',1): {k: [('porta','quem segue a estrela',0,'compra')] for k in 'ab'},   # o caco é prova e isca: não é unidade, não se forja
 ('cova',0): {'a': [('fama',-1)], 'b': [('lembra','{conhecido}',4)], 'c': [('porta','o cobrador',0,'conversa')]}, ('cova',1): {'a': [('lembra','{conhecido}',-4)], 'b': [('lembra','{conhecido}',-2)], 'd': [('lembra','{conhecido}',5)]},
 ('trocador',0): {'a': [('pagina','lugar/cripta_dos_vericor@folha','a folha do morto: `perigo` e `duvida`')]}, ('trocador',1): {'a': [('noticia','a folha dele corre de mão em mão',3)]},   # e vaza inteira (VAZA, vendida)
 ('fumaca',0): {'a': [('pagina','lugar/casal','a pista `coisa`')], 'b': [('rastro',1)], 'c': [('rastro',1)]}, ('fumaca',1): {'a': [('pagina','caso/fumaca','escondem um amigo por um inverno')], 'c': [('porta','um capitão',0,'pergunta')]},
 ('bigorna',0): {k: [('porta','o ferreiro que a jogou fora',0,'ensino')] for k in 'ac'}, ('bigorna',1): {'a': [('porta','a guilda da marca limada',0,'acusação')]},   # levada: na oficina onde ficar, `preparo.bigorna` vai a 1, se era menos
 ('pegada',0): {k: [('pagina','caso/pegada','quem comprou a bota')] for k in 'ab'}, ('pegada',1): {k: [('porta','o homem do cravo',0,'confissão')] for k in 'ab'},
 ('procissao',0): {'a': [('dorme','covil_dos_sinos_3',20)]}, ('procissao',1): {'a': [('lembra','papel ancião em souto_negro',4)]},
}
```
### 1.6 Riscos, cruzamentos, condições
```python
RISCOS = {'cripta_dos_vericor_1': [dict(de='eu', dia=183, t='a de baixo tem sete. não desçam por mim. F.')], 'mina_da_nevoa_7': [dict(de='drastum', dia=371, t='isto não é a boca por onde entrei')]}
CRUZA = [   # (folhas, traço que casa, a página que nasce)
 (('toca_do_sal','toca_do_touro'), 'marca lida 3 no Sal ou 2 no Touro', 'lugar/penhascos_das_aguas@terceira', 'As duas torres não olham para a estrada. Prolongadas, as linhas se encontram na serra.'),
 (('cripta_dos_miraves','varzea_da_nevoa'), 'duvida (a linha dos lírios, vista na Terra Calada)', 'lugar/cripta_dos_miraves@poco', 'A linha das flores não acaba no campo. Prolongada, passa por baixo da cripta.'),
 (('mina_da_nevoa','grutas_do_vento'), 'duvida (a água)', 'lugar/mina_da_nevoa@boca-b', 'O nível da água é o mesmo nas duas. Não são duas águas.'),
 (('estrada_ponte_da_cruz_ermida_verde','bosque_do_urso'), 'caminho nas duas', 'lugar/casal', 'Os dois caminhos dão a mesma volta larga, e nada ali explica a volta.'),   # pista do Casal, degrau `boato`; se já o conhece, nada nasce
 (('cripta_dos_vericor','cripta_dos_miraves'), 'marca lida 1 nas duas', 'caso/coveiros', 'Nas duas, o nome é de quem fechou.'),   # vale 1 marca em qualquer das duas
]
CONDICAO = {'meio_mapa': 'não sai se ele já sabe a boca b do Sal: vira a verdade 1', 'procissao': 'só de noite, a três estradas ou menos da Charneca', 'cova': 'alvo: alguém vivo, afeto entre 10 e 60, visto nos últimos 30 dias', 'pegada': 'só em estrada que ele já andou'}
```

## 2. As chaves de tudo
- **A cripta leva o nome de quem a fechou, não de quem está dentro.** Miraves e Vericor eram gente que pôs a pedra. O povo repete o nome como se fosse da casa, e a crônica chama pelo nome de hoje quem morreu ali antes (562, 1083).
- **A crônica erra o porquê, nunca o ano.** Peste em ano sem peste, guerra em ano sem guerra: o ano é bom, a desculpa é de quem escreveu. A `HISTORIA.md`, que ele já pode ler, tem as datas para desmentir as oito.
- **A obra velha** (9 e 11): degrau alto demais para anão. É a galeria que gente alta de Orvália abriu para dar de beber à Sétima (12), em 715. Liga a Fundura da casa dele à Cripta dos Miraves, e tem restos nas Grutas do Vento e na Mina. **A Sétima, para todas as áreas dizerem o mesmo:** a boca que Valelado fechou em 721 é a Terra Calada; o fundo do poço fica embaixo da cripta; a linha dos lírios une as duas. É poço, e não porta de mortos: os mortos são o que ele fez subir.
- **Culpa de vila** (Vela, Campo, Casal, Posto, Miraves) é o tom de Belogar: o livro mente por vergonha, não por maldade. Contar em praça conserta o lugar e parte o povoado; a 15 cobra.

## 3. O que há em cada lugar (uma verdade por lugar; as *Pistas* daqui são da verdade, e saem na cena, depois das três que levam ao lugar)
1. **Caldeiras.** Não é vulcão: é o calor da forja funda, que sobe pela serra. Esquenta com `oculto['despertar']`: aos 40 a neve some da encosta vizinha; aos 60 (poços quentes) a conta das Caldeiras começa em 1; aos 80 o rebanho não sobe, e o fogo do chão chega a 5. Quem forja ali bate, sem saber, na mesma chapa que Grundar trancou: cada obra Épica ou acima dali soma 2 ao despertar, uma vez por peça: `nucleos.desperta_ef(E, 'nasce/IID', 2)`. Fim ou volta daqui que mexer no contador usa `fim/MID/K`. *Pistas:* o calor vem em ritmo de martelo · o anão velho de Pinhal que não encosta o ouvido no chão · as pedras de cima são tijolo.
2. **Língua.** O morto do primeiro verão é um carteiro de Grundar, com a metade de uma carta que não foi entregue: a outra metade está na Bancada. É a primeira prova de que alguém avisou que a chave tinha duas metades. Os outros mortos vêm da crônica (gente que saiu e não voltou).
3. **Colo.** O homem da casa rica não tem doente: quer a flor para que outra casa não a tenha. O caçador que sorri já derrubou a encosta uma vez, e foi assim que uma família de Ribeira do Lobo ficou sem pai. *Pista:* só a bolsa dele tem o fecho forrado.
4. **Mata.** A dívida mais velha não é dele: um forno anão foi aceso ali e nunca apagado de verdade; as raízes o cobriram para que parasse. O cervo (03) leva a ele. Quem o apaga (três blocos, água e terra) ganha crédito 4, e perde o forno, que seria a melhor oficina do leste. O refém volta falando de um nome que não é de ninguém vivo.
5. **Vela.** A mina não ficou sem ar em 1152: **abafaram**. O fundo desabou, algo subiu, e os de fora puseram palha na boca com onze ainda dentro. O livro de Pinhal do Ferro diz "desabou". O azougue lembra: na primeira noite com ele, quem o carrega sonha com alguém batendo dois toques, dois toques. Três famílias de Pinhal sabem.
6. **Calada.** Onde Valelado fechou a fenda em 721. Não era porta de mortos: é a Sétima torre-poço, a que rachou primeiro, e a terra ficou seca de magia. Os lírios nascem em linha reta: a linha aponta a Cripta dos Miraves. Quem mora ali é uma maga de Orvália, Amância, que fugiu com o desenho das raízes e envelheceu dez anos num mês sem a magia que a segurava. Ela mente sobre o motivo na primeira vez. Contar dela à guilda resolve qualquer dívida com os magos, e fecha a melhor porta para entender as torres.
7. **Areia.** Na maré grande a quarta faixa é uma rua. As lajes têm número de porta. O catador que guia conhece uma, a da avó.
8. **Fundo.** É Marulho, o sétimo porto (12). Em 1141, para matar a dívida com Quitânia, seis barcos sem lanterna abriram as comportas do dique de noite e enrolaram o sino de aviso em chumbo mudo; morreram perto de 1.300. O sino de baixo diz o que não disse naquela noite: o nome dos seis portos, e depois o dos mestres dos seis barcos. Sem cera, ele ouve três; um tem neto na Mesa de hoje. Quem já ouviu o sino uma vez pode, na descida seguinte, trazer 1 `chumbo-mudo` em vez do bronze. Os cinco bronzes são o mesmo sino: tirado o último, ele cala, e o mar para de avisar da maré grande. Olavo, o barqueiro, é filho de lá, e sabe. Quinado, que foi o sineiro (12), daria tudo para o tocar uma vez: é a melhor pessoa do mundo para ter no barco, e a pior para descer.
9. **Mar.** O `sem_gente` do primeiro ano saiu de Marulho naquela noite, com a mesa posta, e nenhum dos seis portos o deixou encostar: contaria. A carta é o pedido.
10. **Posto.** A porta é de fora, no Bosque do Urso, e dá direto na sala 36 das Ruínas da Garça, a galeria das estátuas (boca `c`): Custódio nunca viu a masmorra por dentro. Ele nasceu no ano do saque, 1134. Aos quatorze, o último senhor do Vale da Bruma, já sem vale, mandou-o guardar ali "até eu voltar", e o senhor morreu na estrada, na semana seguinte; tinha escrito que dispensassem o rapaz. O papel está com as duas casas de Ermida Verde que fugiram pelo poço: nunca o levaram, por vergonha do que ele perguntaria, e **a sopa vem delas**. *A senha é o nome da filha de Custódio.* Contado isso, ele abre, e vai a pé ver se ela vive (vive: viúva, em Ponte da Cruz; a mãe era quem trazia a sopa). Lá dentro está o altar do saque, com o sangue de quem morreu diante dele. De noite Custódio ouve a galeria: não conta, e acha que a culpa é de quem ficou do lado de fora. Se Ferroem já esteve na 36 por dentro, a porta dele era a parede lisa que não disse nada.
11. **Cratera.** O dono do pasto é quem perde tudo, e é quem ninguém consulta: com a palavra dele, a lei de quem chegou vale 7 dias a mais. Os magos não a querem para usar: querem-na longe dos poços.
12. **Campo.** Guerra da Ponte, 781 a 785, Orirena contra Valedel; a crônica diz que venceram os Orirena. Os mortos dos dois lados foram mortos na última noite pelos mesmos homens, pagos para que a guerra acabasse com um vencedor. Dizer "venceram os Orirena" é a verdade do livro e não é a deles: os Valedel vão atrás dos Orirena como a regra manda, mas os Orirena também não descansam (voltam na estação seguinte). A verdade inteira, dita ali, os levanta juntos uma noite e os deita para sempre. Os Valedel perderam a cadeira em 902 e o nome depois: o vivo que a `paz` pede é o de outro nome que aparece quando se dizem os doze da Cripta dos Miraves (fim `contar`), ou Nuno, se a 15 o tiver ligado à cripta. *Pistas:* feridas nas costas nos dois lados · moeda da mesma cunhagem em duas bocas · um recibo no Fiado de Quitânia.
13. **Passo.** Drastum não descia a Mina da Névoa: voltava pelo Passo, sem ninguém no sentido contrário, e saiu na boca errada. A sacola dele tem 1 unidade. Os passos no ritmo de quem anda são os dele, um pouco atrasados. Levar o corpo e cruzar com ele no lugar do contrapeso funciona uma vez, e cala os passos.
14. **Lenta.** Há alguém deitado lá desde 1138, com uma ferida de lança e um remédio que não chegou: um Terigar moço, de antes de a casa mudar de linha. No fundo da sala, onde se anda deitado, um bloco vale dois meses lá fora: para ele passaram menos de três meses (oitenta anos, oitenta dias). Quem vai buscá-lo gasta 2 blocos, quatro meses de vida de todos. Acordá-lo pede cura de verdade, e devolve um herdeiro que ninguém quer. Tirar todo o ferro de amanhã solta o tempo dele de uma vez.
15. **Encruzilhada.** Não escolhe quem precisa: escolhe onde a falta dele deixaria um buraco na história. Por isso a placa tem o nome dele. Uma vez na vida do save, se `despertar` passa de 60, ela tem cinco caminhos, e o quinto desce.
16. **Terceiro Sino.** O contador que toca o sino não é máquina: é gente, do lado de baixo, que mede o quanto a serra aguenta. A forja funda está sob a galeria. O irmão do rei do Bordão ficou lá, e o costume de deixar metade "para a Bancada" era comida para ele. Se o jogador deixa a metade na boca, em vez de entregá-la, o número de golpes da ida seguinte sobe 2.
17. **Boca.** Poço da torre de Vau do Eco, rachada no Dia 310. *As quatro coisas:* 1, o diapasão da torre, ainda no tom que Isaura perdeu na semana da racha (12: levado a ela, conta o que desconfia); 2, um caderno de menina, de Belogar, escrito em 1140, longe dali: o poço bebe de lá, e a página diz o que ela perdeu; 3, a ata em que os magos escrevem que a torre bebe, não dá; 4, **uma corda que vem de baixo**, com nós frescos: não sobe, e quem a segurou sabe que alguém segura do outro lado. O que se perde no poço chega a algum lugar, e a voz que ele deixa no 1 é usada: *uma vez, dentro dos 10 dias,* alguém recebe uma ordem na voz dele (a 14 escolhe quem). O nome deixado no 4 passa a andar com outro.
18. **Casal.** São os que sobraram de Souto Negro quando Drastum achou o veio de 1211 e a terra virou de outro. O velho do Casal tem a escritura. Se a coroa vier por causa dele, a escritura aparece, e os sete anos de dízimo que Souto Negro pagou à casa errada é que mudam de mão.

## 4. O que houve em cada masmorra
- **Miraves (1112).** *A pergunta: o que houve para a selarem?* Doze Valedel, os últimos, caíram doentes; a própria gente os fechou vivos (1). Não era peste: era o que sobe do poço da Sétima, cavado embaixo. O coveiro Miraves pôs a pedra e voltou três noites para ouvir. O guardião guarda a vergonha.
- **Vericor (613)** **(aceito)**. Não houve peste em 613. Os Orirena da casa velha morreram todos numa ceia. O mordomo, Vericor, fechou a cripta, ficou com o anel, com o nome e com a cadeira, e pôs o próprio nome na porta: é a única confissão que fez. A linhagem não muda de letra: Beria (597 a 622, num duelo) está lá inteira; de 613 em diante, quem respondia por esse nome era ele. Os Orirena de hoje são sangue de Vericor. Gilela não sabe; Hilda desconfia, porque o anel da coroa não entra em dedo de mulher da casa. **Com a Cláusula (12):** a dívida de 949 vai com a cadeira, então isto não a apaga; dá só um pretexto para adiar a leitura do papel por 90 dias, e quem o usa entrega a coroa à dúvida.
- **Mina da Névoa (1152).** O fundo desabou, algo subiu, e os de fora puseram palha acesa na boca com onze ainda dentro (seção 3, a Vela). Os onze batiam **dois e dois**, o toque de "vivos, cavem". O que bate hoje bate **três e dois** (3): aprendeu com eles e errou o toque. É assim que um mineiro atento sabe que não é gente. Três famílias de Pinhal sabem. O mestre do Segura-Teto é um dos onze. Drastum (sala 7) voltava pelo Passo e saiu na boca errada, que é a sala 13.
- **Garça, a Vale da Bruma (1134).** A guerra do Sal de 1133 só acabou em 1138, mas aquele vale assinara a paz dele à parte: a carta chegou na véspera, e ninguém a abriu. Não entraram pelo portão nem pelo muro: alguém abriu a porta do poço para fugir com os seus, e não a fechou. É a noite que Mestre Ontem repete: a filha dele ficou atrás da porta trancada, com a chave no bolso dele. Os que fugiram pelo poço foram para Ermida Verde; duas casas de lá descendem deles, e sabem. A 15 (`mesma_noite`) já conta a noite assim; a dona dela é esta seção.
- **Urso, a Várzea Larga (745)** **(aceito)**. A guerra da Ponte é de 781 a 785. Em 745 não havia guerra nenhuma: Várzea Larga era onde se escondiam os Falaroz que sobraram de 704. Foi arrasada em paz, por ordem, e trinta e seis anos depois alguém a pôs na conta da guerra seguinte. O Fiel guarda a porta por onde as crianças saíram. **Ele a guarda para dentro (03), e foi enganado por amor:** o senhor da casa ficou por último no corredor, entre as crianças e quem vinha, mandou trancar por fora e disse "que ninguém passe"; queria dizer "que eu não saia atrás delas, que os levo comigo". Os riscos do lado de lá são dele. Rendido o Fiel, o senhor descansa junto; morto o Fiel, é o senhor que sai aos 90 dias, com o rosto que ele tinha. Custódio e o Fiel são **dois guardas que ninguém rendeu**, e um deve ouvir falar do outro. A casa certa para o render é Falaroz: Sabina, nas Marés (12). O necromante é o aprendiz de Mestre Ontem (3).
- **Toca do Sal (716) e Toca do Touro (607)** **(aceito)**. Duas das Três Luzes: a guarda jurada de vigiar a serra e, se alguém achasse o Bordão da Serra, **levá-lo de volta**. Por isso ele foi achado na Toca do Sal em 830 e na do Touro em 1128, e hoje está no Covil: já foi devolvido, mais de uma vez. No Sal, os goblins comeram a guarda e herdaram o ofício: acendem o fogo no alto na mesma noite do ano, e o xamã não sabe por quê, só que o avô apanhou por esquecer. No Touro ninguém matou a guarda: o soldo parou de chegar, ela desceu o portão para os orcs, casou, e de lá vêm os meio-orcs de Belogar. Boskul, em Castro Real, conta isso como piada.
- **Covil dos Sinos.** Quem entrou e saiu foi quem veio **devolver**. A fenda é a porta deles. Nove nomes na pedra, o último de 1128, e lugar para mais um.
- **A Terceira Luz** nunca caiu porque nunca esteve em mapa: um posto de pedra nos Penhascos, de frente para a boca do Covil. Não é lugar novo no save: é a página `lugar/penhascos_das_aguas@terceira`. Com ela, `terras.py olha covil` (1 dia, sem risco): diz como ele dorme (fundo, leve, virando), por faixa de `dorme_ate` (mais de 200 dias, 60 a 200, menos de 60).

## 5. As folhas dos mortos
- **Ferord** (`cripta_dos_vericor_1`): risco na parede da escada, "a de baixo tem sete. não desçam por mim. F.". A folha dele (traços `perigo`, `duvida`) não está no corpo: foi levada com a bota. Verdades `trocador` 0 e `pegada` 0 levam a ela; se nenhuma saiu, Selelina, em Castro Branco, tem-na dentro de um livro. **Ninguém diz que Ferroem se lembra de a ter feito**; ele reconhece a letra, e só.
- **Fenrir** (Brejo do Ferro): folha do Brejo com `abrigo` e `caminho`, na lama, com o corpo. **Drastum** (Mina 7): folha das Grutas com `duvida`: "a água é a mesma".
- O lugar que o cervo mostra (3) é o forno sob a Mata.

## 6. As amarras do tronco (nenhuma resolve sozinha)
- **Torres-poço:** Calada (a sétima) + Boca (a que rachou) + a pressa dos magos em queimar lírio. Quem viu duas das três e olha o mapa vê a linha. A terceira só abre 60 dias depois da segunda.
- **Forja funda:** Caldeiras (o calor) + Língua (a carta) + Terceiro Sino (quem conta). O Bordão da Serra pende, em qualquer dos três, para o mesmo lado.
- **Marulho:** Areia (a rua) + Fundo (o sino) + Mar (o navio) + as tábuas da Foz, que rangem (12). Só depois da ponte das Marés.
- **Regra:** um segredo grande por vez; o da linha aberta (a que tem duas pistas) tem prioridade, e os outros lugares ficam só com a cena deles.

## 7. Se ele fizer o inesperado
Queimar a Mata: dívida 6 por pessoa e a volta do forno aceso; o Bosque vira queimada (01) e o refém é ele. · Forjar tudo nas Caldeiras: ótimo, cada Épica anda o despertar, e a serra avisa. · Vender o Passo: em 60 a 120 dias uma tropa passa, e a casa que o comprou põe guarda nas duas bocas. · Deitar um inimigo na Lenta: pode; acorda sem saber que passou, com o mesmo ódio e nenhum aliado. · Levar o morto do gelo à Calada: nada; ele só está morto. · Tapar a Boca: os magos agradecem, e a corda aparece noutro poço. · Pôr um dos seus no lugar de Custódio e não voltar: em 40 dias a pessoa abre a porta sozinha, para ver o que guarda. · Deixar o nome no poço de propósito, para sumir de quem o caça: funciona com um, e é sempre com quem o ama. · Contar a verdade errada de uma masmorra e ser aplaudido: deixar correr; o desmentido vem.

## 8. Como narrar
O lugar avisa pela coisa, nunca pelo número: a fivela que queima, a vela azul, a sombra atrasada. A marca se conta pelo que se vê, e depois se cala. Nunca dizer "você acertou". Quem conclui errado e conta deve ser aplaudido na praça: é assim que história falsa funciona. O mandado que some volta à conversa pelos outros ("ele não vinha hoje?"). A torre apagada não se explica: anota-se que está escura, e a serra faz o resto. Dos números daqui, na mesa só o que a parte pública manda mostrar.
