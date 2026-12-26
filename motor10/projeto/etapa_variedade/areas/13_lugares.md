# 13 · LUGARES E EXPLORAÇÃO (desenho final)
Arquivos: `tabelas_terras.py`, `terras.py`, `provas_terras.py`; de hoje, pode mexer em `masmorra.py`, nas linhas que leem `entrada` em `sombra.py` e `unica_oficio.py` (7.4), em `caca.py` (só o ermo) e, com a 12, em `viagem.py`. Comandos em `tabelas_palavras.py`. Sem segredo: o LID de cada lugar, a contagem dos veios, as marcas, as bocas, os fins e as verdades são literais prontos em `13_SO_O_MESTRE.md` §1, que o programador copia para o bloco `TERRAS` de `tabelas_segredo.py`: `TERRAS = dict(ONDE=..., MARCAS=..., ...)`, sem os comentários. `terras.py` lê dali; `tabelas_terras.py` só tem o que está neste arquivo.
Conteúdo: **18** lugares com regra própria, 6 encontros de mar, o veio de cada matéria alta, a mina que cai, **8** masmorras com passado (35 marcas, 19 bocas, 24 fins), a folha (8 traços), 6 ordens para quem vai no lugar dele, **14** achados de estrada. Força: **0 ponto** na luta e na forja; o que se tira daqui é matéria, e o poder dela é da área 1. Nenhuma prova foi rodada: os números de ritmo são meta, e quem os fecha é a seção 16.

## 1. O que muda na mão do jogador
1. Matéria alta está atrás de um problema, e o problema muda: numa terra a pergunta é quanto ferro largar na entrada; noutra, quem vai embaixo; noutra, quem sente falta de quem. Nada mata sem avisar, e preparo tira risco de verdade.
2. O mesmo lugar serve para mais do que tirar: forjar no melhor fogo da serra, guardar um moribundo, esconder um fugido, passar uma tropa. É por isso que ele volta.
3. Uma masmorra deixa de ser "matar até o fundo": as paredes contam o que houve, **quem ele leva decide o que consegue ler**, há mais de uma porta e mais de um fim, e o fim que ele escolhe muda a terra em volta.
4. Há dois mapas. O da cabeça só serve a ele e morre com ele. O da folha serve a quem ele manda e a quem o herdar, e pode ser roubado, copiado, vendido, queimado ou falsificado. Mandar alguém é uma ordem de verdade, e quem some tem prazo para ser buscado.
5. A estrada põe coisas no caminho que não são luta, com preço à vista e resposta semanas depois. **O que ele deixa, outro acha.** E o mundo usa tudo isto também: a coroa cerca o veio, o bando arma emboscada onde o mago é gente comum, o rival pode chegar antes e escolher o pior fim.

**As cinco perguntas.** *Faz de diferente?* Escolhe companhia pelo olho e pelo laço, não só pela arma; muda a hora, o que deixa em casa, o que promete e o que não põe no papel. *Quando é ruim?* Todo lugar cobra algo que não é PV mesmo quando dá certo (`CUSTA`, 3); ler gasta tempo com passos perto; concluir errado em praça estraga o nome; folha na rua atrai quem não presta; mandar mal enterra gente com família. *Quem mais quer?* O campo `quer` de cada lugar, a coluna da disputa (5), e nas masmorras a guilda, a coroa e quem mora escondido. *Combina e briga?* A essência de ofício, o céu, a estação, a lei do reino, a roupa (6), a alma de quem vai (14), os fins de chefe (3); a Picada do catálogo não soma com o caminho desenhado. *Que história conta?* A de quem esteve lá antes, os mortos dele inclusive.

## 2. A LEI DO AVISO (a máquina comum dos lugares)
**Duas formas.** `ermo`: lugar inteiro, LID próprio, nasce por `gera` quando alguém o acha (`tipo='ermo'`, `habitat` que já existe, `vizinhos` dos dois lados, `regra=dict(k, essencia)`). `recanto`: fica dentro de um ermo ou de uma sala que já existe, e grava `lugar.recantos=[k]`; o LID é o do hospedeiro. O `mar` só existe em rota de barco.
**A ida.** `caca.py coletar BEM ERMO` ou `caca.py sair ERMO`, com `recanto=K` e `preparo=a,b,c` (as letras seguem a ordem de `prep`; quem as confere é `PREPARO`, 3). Em terra com regra a saída é sempre `devagar`: para na boca e a cada bloco, e ele decide com `caca.py segue`, `caca.py volta` ou `terras.py faz K ATO`. Material cujo veio está num recanto só se tira lá dentro.
**A conta.** `marca.terra=dict(k, lid, conta, folga, blocos, preparo)` em quem conduz; some ao sair.
- `conta` começa em 0 e sobe pelo que o lugar MEDE (seção 3; cada um mede uma coisa só). Vai até 3.
- `folga` = um por preparo certo (até 3) + 1 se há na mão ferramenta com a essência da `resp` (`materiais.colhe(E, pid)`, 01 §2.3) + 1 se `vestes.passa(E, pids, VESTE[k])` (6) devolve o modo da peça para a companhia inteira (o jeito pobre não conta). **Cada folga engole uma subida.**
- conta 1: o `sinal` de dentro. conta 2: o **AVISO**, com o que vai acontecer e a saída aberta: sair agora nunca é punido. conta 3: o **GOLPE**, e a conta volta a 2.
- Golpe: teste de cada um contra 32 (salvo outro número escrito). Quem passa sofre um terço. Dois golpes na mesma ida, e quem já está abaixo de 1/3 do PV **morre ali**; fora isso, só se morre onde a seção 3 escreve (enterrado, sem ar, no mar, no poço). Nada disso vale antes de o aviso ter aparecido na tela dele, nesta ida.
- Catorze lugares medem coisa que não é conta (`própria`): a regra deles é inteira na seção 3. Neles cada preparo certo, a `resp` e a peça de `VESTE` tiram 4 cada do número de TODO teste do lugar (até −20; onde a regra dá outro efeito ao preparo, vale o dela, e não os dois), e o AVISO é o momento escrito em `aviso`: dali ainda se sai sem rolar nada.
**Regra de um dono só:** `lugar.regra` guarda uma. Se `k` está em `TERRA`, manda esta máquina; se é um perigo de roupa da 06 (`ar`, `frio`, `ouvido`...), manda a dela; se é núcleo dado (03), o lugar com regra da terra recusa. Aqui dentro o perigo da 06 não cobra outra vez: a roupa certa já é folga.
**O corpo conta para todos**: companheiro, rival e bicho que entram seguem a mesma regra. Combate num lugar com regra: `luta.cenario` põe o lugar em `S['terra']=k`, e cada rodada vale um terço de bloco na conta.
**A página.** `caderno`, chave `lugar/LID` (recanto: `lugar/LID@K`), quatro degraus; o `boato` é a própria chave, e cada degrau acima, uma página a mais (`...@visto`, `@regra`, `@senhor`): `boato` (nome da boca do povo e um sinal; o resto "?") · `visto` (esteve na boca: o que ele mede, em uma frase) · `regra` (passou por um aviso, ou perguntou a quem sabe: os preparos e a resposta) · `senhor` (três idas inteiras sem golpe: guia os outros, +1 folga para a companhia, e vende o serviço). Antes de `visto`, a tela escreve "?" no que mede.

## 3. OS 18 LUGARES
`mede` = o que a conta mede. `prep` = os três preparos que valem. `resp` = as essências de ofício que dão folga. `da` = o que se traz.
```python
CAMPOS = 'nome em forma habitat perigo longe ess onde sinais mede aviso golpe prep resp atos da quer sabe'.split(); TERRA = {}; _t = lambda k, *a: TERRA.__setitem__(k, dict(zip(CAMPOS, a)))
_t('caldeiras', 'as Caldeiras Mansas', 'nas Caldeiras Mansas', 'ermo', 'serra', 2, 2, 'fogo', 'norte de Belogar', ('neve que não pega numa encosta só', 'cheiro de ovo e de forja', 'a fivela queima a barriga'),
   'ferro', 'o cabo do martelo solta fumaça', dict(teste='Vigor', pv=.40, sem_ferro=.15, dur=-.10), ('largar o metal na boca, com alguém de guarda', 'couro molhado', 'ir de noite'), ('fogo', 'gelo'), ('despir', 'forja'), {'cobre-de-brasa': 'veio'},
   'pastor que inverna ali com o rebanho; o ferreiro que descobrir o fogo', ('caçador', 'ferreiro anão'))
_t('lingua', 'a Língua Branca', 'na Língua Branca', 'ermo', 'serra', 3, 2, 'gelo', 'Grundar, acima da Porta da Neve', ('estalo sem trovão', 'água correndo onde não há rio', 'o bordão afunda sem barulho'),
   'própria', 'uma risca fina corre entre os seus pés', dict(teste='Força', pv=.40, estado='preso'), ('sondar com o bordão', 'subir no bloco 1', 'guia da Porta da Neve'), ('gelo', 'vento'), ('atar', 'soltar', 'descer'), {'aço-da-geada': 'veio', 'morto do gelo': 'um por verão'},
   'família que perdeu alguém na passagem; o contrabandista, que a atravessa no inverno', ('ferreiro anão', 'caçador'))
_t('colo', 'o Colo da Véspera', 'no Colo da Véspera', 'recanto', 'serra', 3, 0, 'gelo', 'serra alta', ('cabra que anda sem berrar', 'neve pendurada como telhado', 'o próprio pulso parece alto'),
   'barulho', 'um punhado de neve desce, e para', dict(teste='Agilidade', pv=.45, estado='enterrado'), ('pano nas chapas e nas fivelas', 'combinar os gestos antes', 'até quatro pessoas'), ('silêncio', 'som'), ('gestos', 'gritar', 'cavar'), {'flor-da-geada': 'uma noite por inverno'},
   'casa com senhor doente, druida, boticário: todos na mesma noite', ('curandeiro', 'druida'))
_t('mata', 'a Mata Andante', 'na Mata Andante', 'recanto', 'floresta', 2, 0, 'vida', 'floresta velha', ('a trilha de ontem dá num tronco', 'marca de faca que ele fez, já com casca', 'as suas pegadas, à sua frente'),
   'própria', 'a clareira de onde você veio não está mais lá', dict(refem=True), ('muda ou semente na carga', 'druida junto', 'nada de ferro em árvore'), ('vida', 'passagem'), ('plantar', 'deixar', 'enterrar'), {'avô-da-mata': 'veio', 'cerne-verde': 'veio'},
   'lenhador da coroa, druida, quem precisa sumir', ('druida', 'caçador'))
_t('vela', 'a Galeria da Vela Curta', 'na Galeria da Vela Curta', 'recanto', 'caverna', 2, 0, 'veneno', 'mina morta', ('rato nenhum', 'a chama fica azul e baixa', 'bocejo que não é sono'),
   'própria', 'a vela apaga em pé', dict(teste='Vigor', cai=True), ('fole de forja e dois braços na boca', 'ir às escuras', 'escorar e abrir a segunda boca'), ('vento', 'podridão'), ('ventilar', 'arrastar', 'abafar'), {'azougue-velho': 'veio, só em jarro de barro'},
   'mineiro sem mina; bando que quer sufocar quem está dentro', ('mineiro', 'ferreiro anão'))
_t('calada', 'a Terra Calada', 'na Terra Calada', 'ermo', 'campo', 1, 1, 'vazio', 'perto de uma cidade', ('vagalume que apaga numa linha certa', 'a runa da faca perde a cor', 'a cicatriz coça'),
   'própria', 'a ferida que o santuário fechou começa a abrir', dict(pv=.30), ('pontos e remédio antes, por cima da cura', 'deixar em casa o que é de magia', 'ferro comum na mão'), ('vazio', 'sangue'), ('desfazer', 'enterrar', 'esperar'), {'lírio-cego': 'veio'},
   'quem foge de mago, mago que quer o campo queimado, bando que caça mago', ('curandeiro', 'benzedeira'))
_t('areia', 'a Areia do Avesso', 'na Areia do Avesso', 'ermo', 'campo', 2, 1, 'água', 'costa das Marés', ('gaivota que levanta de uma vez', 'casco de navio a duas léguas da água', 'a areia molha por baixo'),
   'própria', 'a pegada atrás de você já tem água', dict(teste='Agilidade', pv=(.20, .35, .50), perde='carga'), ('estacas com corda', 'catador da terra', 'barco chato a reboque'), ('água', 'tempo'), ('ir', 'largar'), {'âmbar-de-véspera': 'maré grande', 'amieiro-afogado': 'veio', 'madeira:0': 'resto de navio'},
   'catador, cobrador da Mesa, quem acende fogo falso para fazer naufrágio', ('pescador', 'barqueiro'))
_t('fundo', 'o Fundo do Sino', 'no Fundo do Sino', 'mar', None, 3, 0, 'mente', 'mar das Marés', ('sino sem torre', 'a rede sobe com telha', 'ouve-se o seu nome, na voz certa'),
   'própria', 'você não quer subir, e acha isso razoável', dict(fica=True), ('no barco, alguém que goste de você', 'cera nos ouvidos', 'água calma'), ('água', 'elo'), ('descer', 'chamar', 'buscar'), {'bronze-da-maré': 'um por descida'},
   'a Mesa, viúva de afogado, fundidor de sino', ('barqueiro', 'pescador'))
_t('mar', 'o Mar Aberto', 'no mar', 'mar', None, 2, 0, 'sal', 'as rotas da área 12', ('o piloto para de contar história',), 'própria', 'seis encontros, seção 4', None, ('água para o dobro dos dias', 'piloto da rota', 'carga atada'), ('água', 'vento'), (), {},
   'todo mundo que está no barco', ('barqueiro',))
_t('posto', 'o Posto do Último Guarda', 'no Posto do Último Guarda', 'recanto', 'ruína', 1, 0, 'elo', 'porta de uma ruína', ('fumaça de sopa numa ruína', 'lança areada, chapa sem ferrugem', '"Senha?", numa voz de oitenta anos'),
   'própria', '"é a segunda vez que o senhor me pede"', dict(luta='guarda'), ('saber de que casa era', 'levar comida', 'ir desarmado'), ('elo', 'mente'), ('senha', 'render', 'verdade', 'enganar'), {'o que ele guarda': '?'},
   'o povoado que lhe leva sopa; quem quer a porta aberta', ('ancião', 'escriba'))
_t('cratera', 'o Buraco da Estrela', 'no Buraco da Estrela', 'ermo', 'campo', 2, 2, 'vazio', 'onde cair', ('clarão que o reino inteiro viu', 'gado que não dorme', 'fogueiras de gente que não se fala'),
   'própria', 'alguém contou as unidades em voz alta', dict(luta='todos'), ('chegar com comida para outros', 'palavra dada a um grupo antes', 'quatro de guarda'), ('vazio', 'terra'), ('lei', 'dividir', 'sair'), {'ferro-de-estrela': 'evento'},
   'coroa, anões, magos, bando, e o dono do pasto', ('todo mundo',))
_t('campo', 'o Campo dos Dois Lados', 'no Campo dos Dois Lados', 'recanto', 'campo', 2, 0, 'sangue', 'campo de guerra velha', ('trigo que nasce em fileira', 'neblina que chega marchando', '"de quem és?", dos dois lados'),
   'própria', 'a pergunta vem três vezes', dict(luta='mortos'), ('saber as cores das duas casas', 'sacerdote junto', 'ir de dia e sair antes da neblina'), ('som', 'elo'), ('lado', 'quem_venceu', 'paz'), {'ferro-de-ceifa': 'veio'},
   'as duas casas, por vergonha; o coveiro; quem vende espada velha', ('ancião', 'coveiro'))
_t('passo', 'o Passo da Outra Margem', 'no Passo da Outra Margem', 'recanto', 'caverna', 2, 0, 'passagem', 'duas bocas longe uma da outra', ('vento que entra e não sai', 'a luz do fundo tem outra hora do dia', 'passos, no seu ritmo, vindo'),
   'solidão', 'os seus passos continuam depois que você para', dict(teste='Vontade', pv=.30, boca_errada=True), ('combinar a hora com alguém da outra boca', 'fio amarrado fora', 'peso igual ao seu, à espera'), ('passagem', 'espinho'), ('cruzar', 'esperar', 'murar'), {'ferro-da-outra-margem': 'veio, uma conta para as duas bocas'},
   'capitão em guerra, contrabandista, carteiro', ('ferreiro anão', 'ladino'))
_t('lenta', 'a Sala da Areia Lenta', 'na Sala da Areia Lenta', 'recanto', 'caverna', 1, 0, 'tempo', 'fundo de gruta', ('barba por fazer num defunto fresco', 'a gota demora', 'quem ficou fora já comeu duas vezes'),
   'sono', 'a sua sombra chega depois', dict(dias=30), ('alguém fora que o chame', 'entrar dormido em dia', 'recado escrito em casa'), ('tempo', 'mente'), ('deixar', 'buscar'), {'ferro-de-amanhã': 'veio, cresce'},
   'quem tem moribundo, quem tem preso, quem deve', ('curandeiro', 'mago'))
_t('encruzilhada', 'a Encruzilhada que Falta', 'na Encruzilhada que Falta', 'recanto', None, 1, 0, 'sorte', 'qualquer estrada, de noite', ('quatro caminhos onde o mapa tem três', 'a mesma moita', 'uma placa com o seu nome'),
   'própria', 'a placa muda enquanto você lê', None, (), (), ('colher', 'deixar_ir', 'passar'), {'erva-andeja': 'uma'},
   'quem se perdeu de propósito', ('barqueiro', 'bardo'))
_t('terceiro', 'abaixo do Terceiro Sino', 'abaixo do Terceiro Sino', 'ermo', 'caverna', 3, 1, 'terra', 'Grundar, com licença', ('sino embaixo da terra', 'o pó do teto cai em linha', 'todos param de bater ao mesmo tempo'),
   'própria', 'o segundo sino', dict(teste='Agilidade', pv=.50, estado='soterrado'), ('escora de madeira', 'alguém que não bate, só escuta', 'saída livre de carga'), ('terra', 'som'), ('bater', 'escutar', 'largar'), {'metal': 'por golpe'},
   'a Bancada, que fica com metade; o turno que perdeu gente ali', ('ferreiro anão', 'mineiro'))
_t('boca', 'a Boca do Eco', 'na Boca do Eco', 'ermo', 'caverna', 3, 1, 'silêncio', 'terra de Orvália', ('pedra atirada que não chega', 'cachorro que late sem som', 'você pergunta, e não se ouve perguntar'),
   'própria', 'você olha a corda e não sabe quem a segura', dict(fica=True), ('o próprio nome escrito no braço', 'gente de confiança na corda', 'corda para quatro patamares'), ('silêncio', 'mente'), ('descer', 'deixar', 'subir'), {'coisa que alguém deixou': 'uma por patamar'},
   'os magos, que a cercam e não dizem por quê', ('mago', 'ladino'))
_t('casal', 'o Casal Sem Dízimo', 'no Casal Sem Dízimo', 'ermo', 'floresta', 1, 2, 'sombra', 'entre dois ermos', ('horta sem cerca no meio do mato', 'criança que se cala ao vê-lo', 'ninguém diz o nome do lugar'),
   'própria', 'alguém dormiu na sua pegada', dict(descoberto=True), ('ir sem bicho de carga', 'chegar por caminho diferente', 'não vender o que é de lá'), ('sombra', 'silêncio'), ('calar', 'contar', 'esconder', 'trocar'), {'refúgio': 'para quem ele levar'},
   'cobrador, casa que caça um fugido, bando sem celeiro', ('caçador',))
CUSTA = {   # o defeito: o que o lugar cobra MESMO quando tudo dá certo (a tela o diz a partir de `visto`)
 'caldeiras': 'quem entra desarmado está desarmado para o que vier', 'lingua': 'atados, o erro de um é de todos', 'colo': 'três flores, e sempre há mais gente do que flor', 'mata': 'nada sai de graça: o que se tira se deve',
 'vela': 'dois braços bons ficam fora, soprando', 'calada': 'o curandeiro e o mago dele não valem nada ali', 'areia': 'uma maré por ida: o dia inteiro por um bloco de praia', 'fundo': 'uma vez por ano, e quem o chamou ouve o que o sino disse',
 'mar': 'dias em que ninguém o acha, nem para avisar', 'posto': 'com a porta aberta, o que estava dentro também sai', 'cratera': 'quem escreveu a lei fica até o último ir embora', 'campo': 'o lado que ele recusou não esquece o rosto',
 'passo': 'quem cruza de lá para cá sai no meio da sua gente', 'lenta': 'os dias de todos que ele deixou fora', 'encruzilhada': 'o encontro a que ele não vai', 'terceiro': 'metade é da Bancada, e 14 dias de bomba para quem entrou sem licença',
 'boca': 'o que se deixa num patamar fica lá dias', 'casal': 'cada ida gasta um pouco do segredo dos trinta',
}
PREPARO = {   # o que o código confere, na ordem de `prep`: `bem:n` gasta · `tem:X` leva, e não gasta · `sem:X` ninguém leva · `fica:n` tantos da companhia fora, na boca · `com:X` olho, papel ou povo presente · `ate:n` ou `min:n` pessoas · `hora` · `diz` basta escolher
 'caldeiras': ('fica:1', 'couro:0:1', 'hora:noite'), 'lingua': ('tem:madeira', 'hora:1', 'com:caçador|anão'), 'colo': ('pano:1', 'diz', 'ate:4'), 'mata': ('erva:0:1', 'com:druida', 'sem:machado|serrote'),
 'vela': ('fica:2', 'sem:luz', 'madeira:1:1'), 'calada': ('remédio:1', 'sem:encanto', 'tem:arma sem encanto'), 'areia': ('madeira:0:1', 'com:pescador|barqueiro', 'prata:4'), 'fundo': ('com:laço 20', 'pano:1', 'sem:vento'),
 'mar': ('comida: o dobro dos dias', 'com:barqueiro', 'diz'), 'posto': ('tem:1 marca lida dali', 'comida:1', 'sem:arma'), 'cratera': ('comida:6', 'diz', 'min:4'), 'campo': ('com:letra', 'com:fé', 'hora:dia'),
 'passo': ('tem:alguém seu na outra boca', 'pano:1', 'tem:peso igual'), 'lenta': ('fica:1', 'sono:0', 'papel:1'), 'encruzilhada': (), 'terceiro': ('madeira:0:2', 'min:2', 'sem:carga acima da metade'),
 'boca': ('diz', 'fica:1 com afeto 40+', 'corda:1'), 'casal': ('sem:bicho', '1 bloco a mais', 'sem:venda do que é de lá'),
}   # `diz` custa 1 lance e mais nada. Não cumpriu: a tela diz o que falta, e aquela letra não vira folga
VESTE = {'caldeiras': 'calor', 'lingua': 'frio', 'colo': 'ouvido', 'vela': 'ar', 'areia': 'fundo', 'campo': 'mortos', 'terceiro': 'ouvido'}   # o perigo de roupa da área 06 que a peça certa atravessa: vale 1 folga
```

### As regras, uma a uma (só o que a tabela não diz)
1. **Caldeiras (quanto ferro você larga?).** Soma o metal vestido e carregado por TODOS: até 4 unidades, 0 por bloco nos três primeiros e 1 daí em diante; 5 a 12, +1 por bloco; mais de 12, +2. A picareta conta 2: sem ferro não se tira o cobre. Golpe: `pv` em quem leva metal, `sem_ferro` em quem não leva, `dur` em cada peça de metal. `despir`: o monte fica na boca; sem guarda, 1 em 6 por bloco de alguém levar uma peça. `forja`: o chão é forno. O lugar nasce com `oficina=0` e `preparo={'fogo': 4, 'bigorna': 1}`, sem gastar carvão: **o melhor fogo da serra, no lugar onde o ferro queima quem o segura**. A obra anda lá, e cada bloco dela conta o metal da obra. Se a saga da 4 já gastou o lugar (`mundo.oculto['mitica/lugar/caldeiras']`), ele esfriou: sem regra, sem fogo, sem veio. *Combina:* gelo, linho molhado (`encharcado` gasta-se e vale 1 folga). *Briga:* chapa, e quem usa peça de fogo (o defeito dela dobra).
2. **Língua (amarrados ou soltos?).** Escolhe-se na boca e só se muda parado. Por bloco, chance de fenda: bloco 1, 1/8; blocos 2 e 3, 1/3; escuro, 1/2; cada preparo tira 1/16. A primeira de cada ida é sempre a risca (aviso). *Atados:* cai um, e os outros seguram com a Força somada em um teste só (a maior, +2 por pessoa além dela) contra 32: passou, ninguém se fere; falhou, **caem todos**, 25% do PV cada. *Soltos:* cai um só, 40% e `preso`: tirá-lo pede corda e 1 bloco, em que a fenda rola de novo. Fogo aceso no gelo abre fenda na hora. **O morto do gelo:** um por verão, inteiro, com o que levava e um nome que a crônica ou uma família conhece. O corpo entregue vale laço 20 e o preço de sangue; a peça é da família por lei, e só ele sabe que a achou.
3. **Colo (quem abre a boca?).** Sobe 1: cada chapa sem pano que anda, cada fala em voz alta, picareta, bicho de carga; 2: golpe, grito, feitiço de som, raio ou fogo. Com até quatro pessoas em silêncio, 0. `enterrado`: quem ficou de fora cava, 1 bloco por pessoa; ninguém cavou em 1 bloco, morre. **Na noite da flor sobem de um a três rivais, e ninguém pode brigar.** Decide-se por `gestos` (Empatia contra 30: troca, vez, metade) ou com `gritar`: a ameaça de derrubar a neve em cima de todos. Quem ameaça vence se os outros acreditam (Vontade, contra a deles) e ganha fama de doido (reputação −5 com os que estavam). *Combina:* silêncio, dedo de ladino. *Briga:* bronze da maré, latão de pregoeiro, criança.
4. **Mata (o que você deixa?).** Dívida da companhia: poda 1, lenha 1, bicho morto 1, luta 2, arranca 4, fogo 6. Paga: `plantar` (1 bloco e uma muda) 2; `enterrar` um morto alheio, 2; `deixar` peça, núcleo ou matéria de nome, 2 × categoria. A volta custa a ida mais (dívida − paga) blocos. Dívida líquida 6 ou mais, com o aviso dado: a companhia sai, menos um. **O refém é quem mais tirou**; fica vivo, enraizado e dormindo por 30 dias, e volta quando se paga o dobro. Passados os 30, não volta. **Crédito 4 ou mais: uma vez, a mata o deixa sair por qualquer ermo de floresta que ele já conheça**, no mesmo bloco. *Combina:* vida, o cervo da área 3. *Briga:* ferro de ceifa, machado, fogo.
5. **Vela (quem respira?).** O fôlego é da galeria: 12. Gasta por bloco: pessoa 1 (anão e gnomo meio, arredonda no fim), trabalho pesado +1, tocha 1, forja ou fogueira 3, ferido grave +1. Volta 2 por bloco vazia; `ventilar` põe 3 por bloco e pede dois fora. No 6 a vela se abaixa; no 3 apaga (aviso); no 0, Vigor contra 30 a cada bloco, e quem cai morre em 1 bloco se não for `arrastado` (cada um arrasta um). Escorar a segunda boca: 6 blocos de homem, e o lugar perde a regra para sempre, e a fama com ela. **Vale para os dois lados: `abafar` (palha molhada acesa na boca, −4 por bloco) tira de lá um bando, ou tira você.** Azougue sem jarro de barro escorre: perde a unidade.
6. **Calada (o que em você é magia?).** Quem cala é a função da 7, `elementos.surdo`, que lê `S['terra']=='calada'`; aqui não se pendura outra recusa. Lá dentro não há Mana, feitiço, poção de magia, runa, essência, bênção, núcleo nem maldição; valem para todos. Aviso na linha; quem passa: ferida que magia fechou nos últimos 10 dias **reabre** (30% do PV, até ser costurada: remédio e Inteligência contra 28). Prazo de efeito mágico corre seis vezes mais depressa. A maldição dorme: **peça amaldiçoada se tira do corpo e se quebra ali sem preço**; quem sai com ela inteira a acha acordada e um degrau acima. `desfazer` um encantamento ali não fere, mas perde a essência. Ninguém sonha, ninguém é achado por feitiço. *Briga:* foco, orbe, clérigo, ele mesmo se veste ferro de estrela (não muda nada: já vive assim).
7. **Areia (até onde você vai?).** Janela de um bloco: 1 e 4. Escolhe-se a faixa na ida: perto, meio, longe. Achado por bloco 1/6, 1/3, 1/2, do melhor da faixa. Volta: Agilidade contra 22, 30, 38, +2 a cada 4 de peso na carga; `largar` tira o peso depois de ver o dado do mar, antes de rolar o seu. Falhou: perde a carga e o PV da faixa. Falhou na `longe` por 10 ou mais, sem corda: o mar fica com ele. Maré grande (o dia em que `fila.lua(E)=='cheia'` e o seguinte, como na 12): as três faixas descem um número, e abre a quarta, onde está o âmbar (contra 38). No aviso, quem larga tudo e corre não rola. Lei dali: é de quem tocou primeiro, e a Mesa quer um décimo.
8. **Fundo (quem chama por você?).** Uma ida por ano por pessoa; até três descem. São três toques de sino: a cada um, Vontade contra 26, 30, 34, menos 1 a cada 8 de laço com quem chama no barco (até −10). Passou o terceiro, traz a unidade. Falhou uma vez: não quer subir (aviso; o barco pode puxá-lo, 30% do PV, sem nada). Falhou duas: só sobe se o que chama **descer** para buscar, com o mesmo teste. Cera: −4 no número, e ele não ouve o que o sino diz, que é uma pista. A quem o chama ele conta, na volta, o que o sino disse. **O melhor mergulhador do porto não tem ninguém: por isso não volta.**
9. **Mar (o que você joga na água?):** seção 4.
10. **Posto (como se passa por um homem bom?).** Custódio, 84 anos, guarda desde menino uma porta de fora de uma ruína, por ordem do senhor da casa. Não ataca quem recua; na terceira insistência luta até o fim. Matá-lo é crime e −20 no povoado que lhe leva sopa. `senha`: 2 blocos nos papéis da casa e Inteligência contra 32. `render`: um dos seus fica no lugar dele até a volta; ele dorme pela primeira vez em anos. `verdade`: Empatia contra 34; falhou, ele se cala 30 dias; passou, abre, e **não tem mais o que fazer na vida** (a área 14 diz o que ele vira). `enganar`: selo falso, Astúcia contra 30; se um dia souber, vai atrás. Posto vazio: +1 de perigo no ermo. Se ninguém resolver, em 40 dias chega quem não pergunta.
11. **Cratera (de quem é a primeira lei?).** Chegam, por dia da queda: 2, o dono do pasto; 4, um bando; 6, anões; 8, a coroa; 10, magos. O primeiro com três pessoas ou mais escreve a LEI, e ela vale até ser quebrada: `aberta` (uma unidade por grupo; ele leva 1), `quinhão` (1 dele, e um favor de cada grupo; pede quatro de guarda), `fechada` (todas; a cada chegada, um teste de medo ou luta). Fazer a contagem em voz alta quebra qualquer lei. O buraco fica aberto 30 dias (4), e depois é pasto. Magia não cura ali. Matéria e trato: 01.
12. **Campo (de que lado você morreu?).** De dia, chão de colher ferro. Com neblina ou em bloco escuro vem a pergunta. *Um lado:* luta com ele contra o outro (6 a 10 mortos de cada, categoria do ermo); e daí em diante o outro o conhece. *Nenhum:* vêm os dois. `quem_venceu`: dizer a verdade acaba com a guerra deles, e quem perdeu sai pela terra atrás da casa que o venceu (uma frente de 91 dias nas terras dela). Mentir que empataram: Carisma contra 34; os dois descansam enquanto **ninguém da companhia contar**. `paz`: um vivo de cada casa, juntos, enterram as bandeiras (4 blocos); uma das casas já não tem nome, e achar quem é dela é metade do trabalho. Acaba de vez, e o ferro dali fica manso.
13. **Passo (quem vem no sentido contrário?).** Só se cruza quando algo de peso parecido cruza de volta ao mesmo tempo: pesos da 7 (`elementos.balanca`: pessoa 10, cão 8, bicho pequeno 5, carga 1 por unidade), um por vez, diferença até 5. Faltou peso, não cruza: daqui só se leem os pesos, e o estoque não paga. Boca fechada (`elementos.fechado(E, lid)`), também não. Conta: +1 por bloco sem ninguém vindo. Combinado, 1 bloco, e são dias de estrada a menos. Não combinado: 1/6 por bloco de aparecer quem ande para cá (bicho, orc, carteiro, o contrabandista), e **ele sai do seu lado, entre a sua gente**. Golpe: sai na boca errada, sem a carga. Tropa passa, um por um. Guardar o segredo, vendê-lo ao capitão, cobrar passagem ou `murar` (perde o veio): sabido por três pessoas, a guerra o usa.
14. **Lenta (o que você deixa correr lá fora?).** Um bloco dentro é um dia fora; o corpo só sente o bloco. Mais para o fundo é mais, e ninguém voltou para dizer quanto. Conta: +1 a cada bloco em que o sono dele é 4 ou mais, e o sono sobe 2 por bloco. Golpe: adormece, e passam 30 dias. Prazo, encomenda, aprendiz, ameaça e prato em casa correm todos. `deixar` gente ou coisa: **um moribundo deitado ali ganha seis vezes o tempo** para alguém buscar o remédio; comida e erva duram seis vezes mais; preso não envelhece nem prova nada. Quem volta depois de 10 dias perde 1 de laço com cada um que o esperava, por dezena.
15. **Encruzilhada (onde você faz falta?).** O dado é o da andeja (01: 1 em 80 por bloco de estrada; sem prazo nenhum correndo, 1 em 25), só em bloco escuro, e a andeja só nasce aqui; nunca antes de 60 dias da última. `colher` a andeja (+1 bloco). `deixar_ir`: ele não chega aonde ia; chega, no mesmo tempo, **ao povoado em que uma frente está a um passo do fim** (o de menor prazo a até quatro dias; empate, o mais perto). O encontro marcado se perde. Sem frente assim, só há a erva. `passar`: nada.
16. **Terceiro Sino (mais um golpe?).** Cada unidade é um golpe. O número de golpes até o terceiro sino é fixo por ida (4 a 10, `sorte_fixa`). O primeiro toca a três do fim, o segundo a um ou dois. `escutar` (1 bloco, Percepção contra 30; anão, 26) diz se faltam dois ou menos. Metal comum, que só vai até a categoria 2: até o primeiro sino, 1 de `metal:1` por golpe; depois dele, 1 de `metal:2`; depois do segundo, 2 de `metal:2`. No terceiro, desaba (seção 6). Uma ida a cada 30 dias, com licença de dois da Bancada, e metade é dela; sem licença, 14 dias na bomba d'água (12).
17. **Boca (o que você deixa para subir com alguma coisa?).** Quatro patamares, um bloco cada, e em cada um o poço tira uma coisa: no 1, a voz; no 2, a cor e a letra; no 3, o calor (10% do PV por bloco); no 4, o nome (Mana e passivas dormem, e quem segura a corda esquece por quê: Vontade contra 30 a cada bloco). Subiu, volta tudo. Mas em cada patamar há uma coisa que alguém deixou ali, com dono, e **ela só sobe se ele `deixar` o que aquele patamar lhe tirou**: a *voz*, 10 dias sem fala, preço, ordem ou feitiço dito; a *cor e a letra*, 20 dias sem ler carta, marca ou rosto; o *calor*, 30 dias em que o cansaço da noite conta dobrado e a primeira rodada de toda luta é `gelado`; o *nome*, alguém que o ama deixa de saber quem ele é (laço 0, e recomeça). Golpe: caiu no 4, só sai se alguém descer e disser o nome dele. Uma coisa por ida. *Combina:* companheiro que lê e fala por ele esse mês. *Briga:* contrato a assinar, encomenda a gravar.
18. **Casal (a quem você conta?).** Trinta pessoas que não estão em livro nenhum. Cada ida, 1/6 de deixar `rastro` (cada preparo o reduz pela metade); 3 rastros, ou três pessoas de fora que saibam, e em 20 dias vêm cobrar o dízimo de todos os anos que devem. `contar` à coroa dá um favor grande, e eles sabem quem foi. `esconder`: quem ele deixar ali sai de toda perseguição, frente e feitiço de busca; se o acharem, acham os trinta. `trocar`: comida, pano, remédio a 0,7 do preço de hoje, porque ali ninguém soube da alta, um décimo do estoque por estação.

## 4. O Mar Aberto: seis encontros
Rota de até 3 blocos: no máximo um; acima, dois. 1/8 por bloco (vento, 1/4). Ponto: `viagem.encontro`.
| chave | sinal | a escolha que custa |
|---|---|---|
| `calmaria` | a vela pende, e o óleo não faz onda | 2 a 6 blocos parado. Sem água para isso: remar (cansaço 4) ou beber do barril do outro, que está contado |
| `vaga_mae` | o mar recua do casco | lançar ao mar metade do peso, à escolha dele, ou Força do barco contra 34; falha, 25% do PV e tudo o que não estava atado |
| `sem_gente` | navio com a mesa posta | rebocar (a Mesa paga; +2 blocos), revistar (peste 1/4, ou uma carta com nome), ou passar e calar |
| `baixio` | o piloto diz que ali não havia areia | a rota da carta (seguro, +2 blocos) ou a do piloto (Percepção dele contra 30; falha, o casco abre) |
| `homem_na_agua` | uma mão | parar perde o vento (+1 bloco, e quem vinha atrás alcança). O salvo tem nome, dono e motivo |
| `cobrador` | bandeira da Mesa | mostrar a carga, pagar um décimo, ou jogar na água o proibido antes que encoste |

## 5. OS VEIOS DA MATÉRIA ALTA (os 27 de Épico para cima, e os quatro Raros de lugar)
Achar, tirar, preparos, volta e notícia são os da área 1 (§2.2). A contagem está em `VEIOS_TERRAS` (de 2 a 6 por veio); a das plantas já está em `tira`.
| matéria | onde | o problema que a guarda | quem disputa, e o que faz | outro caminho |
|---|---|---|---|---|
| fio-de-trovão (Ép) | serra, até 3 dias depois da chuva | subir com ferro no meio da trovoada | xamã de orcs, que sobe primeiro; magos compram inteiro | esperar o xamã descer |
| ouro-dalva (Ép) | capela morta, só no bloco 1 | uma hora por dia, e quem guarda a porta | santuário paga em favor; ladrão ouve a mesma notícia | devolver ao altar: o favor vale mais |
| prata-viúva (Ép) | cripta de casa | tirada, a conta da carga sai sempre uma a menos: alguém da companhia será acusado | capitão, para achar o ladrão que não há | comprar de herdeiro que quer se ver livre |
| chumbo-mudo (Ép) | cripta funda | quem o tira não consegue pedir ajuda | juiz (sala de segredo), assassino | sacerdote que o tem no confessionário |
| azougue-velho (Ép) | **Vela Curta** | o ar | juiz e espião | o espião vende, e lembra de você |
| ferro-cego (Ép) | fundo de ruína | luz de magia e runa apagam ao chegar perto: só tocha | reis e magos: cercam a ruína inteira | trocar com a coroa por uma peça |
| flor-da-geada (Ép) | **Colo da Véspera** | o barulho, e os outros | casas com doente | curandeiro reparte se ele salvou um dele |
| osso-de-gigante (Ép) | serra | um gigante senta ali 5 dias por estação (01 §5) | mestre de cerco manda carroça; o gigante a vira | conversar |
| candeia-de-cova (Ép) | cripta selada | cada uma tirada apaga o caminho de volta por 1 bloco | quem vela os mortos dali | deixar vela no lugar (01) |
| pele-da-corça-branca (Ép) | floresta ou campo, 91 dias por ano | seguir dá um lugar; matar dá pele e acaba com a sorte | noiva nobre paga caçador; druida o caça | a mecha no espinheiro |
| erva-andeja (Ép) | **Encruzilhada que Falta** | perder o caminho | contrabandista | nenhum: ela vem |
| chapéu-de-coveiro (Ép) | onde caíram dez | nasce do que ele e o mundo mataram | coveiro, alquimista, quem quer adoecer um acampamento | não precisar dele |
| ferro-da-outra-margem (Ún) | **Passo da Outra Margem** | alguém do outro lado | capitão, contrabandista | duas pessoas, duas bocas |
| ferro-de-amanhã (Ún) | **Areia Lenta** | os dias lá fora; tirar cedo deixa menos para o ano | mago; quem empresta a juro | esperar: cresce 1 por estação |
| cobre-irmão (Ún) | ruína de casa partida | a outra metade está com alguém, e zumbe quando ele chega perto | o dono da outra metade, que é uma pessoa | juntar as duas a meias |
| ouro-de-tolo (Ún) | rejeito de mina | cavar lixo à vista de todos: −1 de reputação por dia, até achar | ninguém ri depois do primeiro achado: vem a vila | pagar criança para cavar, e ela conta |
| lírio-cego (Ún) | **Terra Calada** | o que em você é magia | magos queimam o campo; curandeiro quer 1 | fugido dali troca por comida |
| vespeiro-azul (Ún) | oco de ruína | vivo e um só: tirar acorda | boticário, assassino | no inverno, dormindo |
| roseira-da-penha (Ún) | cova de saque | cada rosa pede o nome de um morto dali | o povoado, que a vela | ouvir o ancião até o fim |
| ouro-dormido (Len) | cama de dragão ancião | cada unidade é um punhado; a vigília sobe | todos, e ninguém vai | trocar com o dono, se ele fala |
| ferro-de-estrela (Len) | **Buraco da Estrela** | a primeira lei | os cinco que chegam | ser o ferreiro de quem o tem |
| bronze-da-maré (Len) | **Fundo do Sino** | quem chama por você | Mesa, fundidor | um por vez, na mão de quem não diz de onde |
| âmbar-de-véspera (Len) | **Areia do Avesso**, quarta faixa | a distância | catador, casa que quer mais um ano | mercador de porto, uma vez |
| osso-de-alba (Len) | altar ou cofre de casa | relíquia de um santuário ou de uma casa: tem dono e tem fiéis | santuário declara guerra a ladrão | serviço à casa que a guarda, até ela dever |
| avô-da-mata (Len) | **Mata Andante** | o que você deixa | druida, quem escreve história | contar-lhe uma coisa nova |
| ferro-mãe (Mít) | "?" | só pela saga da área 4 | Grundar inteiro | nenhum |
| cerne-verde (Mít) | **Mata Andante**, no meio: "?" | a mata o oferece, ou não | druida que morreria por ele | nenhum |
| Raros: cobre-de-brasa · aço-da-geada · ferro-de-ceifa · prata-de-salina | **Caldeiras** e grutas · **Língua** e serra no inverno · **Campo** e charneca · toca de sal | o ferro · a corda · o lado · o que mora no sal | ferreiro · açougue · capitão · botica | feira de nome (01 §8) |

**A disputa anda em quatro degraus** (`terras.disputa`: a 01 a chama quando a notícia corre; a chance da notícia é a dela, o prazo é o daqui). `mundo.oculto['terras/disputa/LID|MAT']=dict(grau, quem, dia)`; cada degrau, 7 dias.
- **1 Boato:** um enviado com nome pergunta na taverna. Mentir o lugar: Astúcia contra a Percepção dele; passou, 21 dias; falhou, ele sabe quem mentiu.
- **2 Enviado:** sobe com dois ou três e tira 1 por semana, com a mesma regra do lugar. **Metade das vezes o lugar o pega**: ele acha o enviado preso, enterrado ou perdido, e a dívida de quem o tirar vale mais que o metal.
- **3 Acampamento:** seis a dez, uma paliçada, um preço. Paga, trabalha a meias, negocia pela essência do dono, ou luta.
- **4 Cerca:** a coroa ou o reino põe guarda e selo. Tirar vira crime; pedir licença vira conversa. Dura até o veio acabar ou uma lei cair.
**Direito de mina:** ele pede ao senhor da terra antes do degrau 3 (fala, degrau médio): um quinto para a coroa, e o veio é dele por um ano; em troca, o lugar fica no livro, e o livro tem leitor.

## 6. SOTERRADO: a mina que cai com gente dentro (a 01 deixou para cá)
Vale em mina, caverna e no Terceiro Sino, quando se bate sem escora e se falha por 10 ou mais (terra em `coleta`: nunca). Sinal antes: pó em linha no teto, sempre, num bloco anterior.
- Quem está dentro e falha a Agilidade (32) leva a metade do golpe e fica. O fôlego é o da Vela Curta: 12, e não volta.
- **De fora:** 9 blocos de homem de cavar (até quatro por vez; anão vale dois; cada escora de 1 de madeira tira 1). Cada bloco sem escora, 1/6 de cair mais 2.
- **De dentro, ele decide uma vez por bloco:** `bater` (dois toques, dois toques: acham o lugar, −2 blocos, gasta 1 de fôlego), `cavar` (−1, gasta 2), `calar` (gasta metade; dois ali dormem) ou apagar a luz (`cego`, −1 de gasto).
- Quem pode vir ajudar: o desafeto dele também pode, e põe preço. O mundo faz igual: uma vez por ano, em qualquer mina, 3 a 6 presos e o sino da vila tocando; ele chega ou não chega, e os nomes ficam.

## 7. AS OITO MASMORRAS COM PASSADO
### 7.1 LER UMA MARCA
Ao entrar numa sala com marca, havendo luz ou olho que veja no escuro (`masmorra._alguem_ve`), sai uma linha de graça, só de sentido ("a pedra da escada está gasta de um lado só"). Uma vez por sala. Sem luz: "há riscos na parede; no escuro não se lê".
`python3 terras.py le` (1 lance; 2 se com vagante ouvido no lance anterior): a melhor pessoa do grupo lê. **Sem dado: depende de quem está ali.**
```python
OLHO = {   # quem lê: qualquer um dos três basta. maestria = grau no ofício; papel e povo da pessoa
 'forja': dict(maestria=('forja',2), papel=('ferreiro','aprendiz'), povo=('anão',),          lê='metal, cravo, tranca, ferramenta'),
 'pedra': dict(maestria=('coleta',3), papel=('mineiro',), povo=('anão',),                    lê='obra, desabamento, água'),
 'osso':  dict(maestria=('cura',2), papel=('curandeiro','benzedeira','bruxa','druida'), povo=(), lê='como morreu, com que idade, se foi depressa'),
 'letra': dict(maestria=('arcano',2), papel=('escriba','mago','sacerdote','ancião','nobre'), povo=(), lê='escrita velha, brasão, livro de conta'),
 'fé':    dict(maestria=('fé',2), papel=('sacerdote','benzedeira'), povo=(),                 lê='rito, e o que está errado num rito'),
 'caça':  dict(maestria=('caça',2), papel=('caçador','druida'), povo=('orc','meio-orc','goblin'), lê='rasto, hábito, fogo velho'),
 'manha': dict(maestria=('manha',2), papel=('ladino',), povo=('pequenino',),                 lê='porta falsa, esconderijo, fechadura forçada'),
}
```
- Com o olho: página inteira `lugar/MID@N` (N de 1 a 5). Sem o olho: **meia página**, que diz o que se vê e acaba em "?". Meia página conta como meia marca.
- **Copiar** (`le copia=1`, +1 lance, gasta 1 folha): leva a meia marca para fora. `terras.py mostra PID MID@N`: alguém com o olho certo a completa num povoado, 1 bloco, de graça se o afeto for 40 ou mais, senão 6 de prata. **O preço de verdade: essa pessoa passa a saber** (`caderno.aprende` nela também; se a alma dela tem o segredo `anota`, a notícia anda).
- Quem morreu lá antes conta: a sala onde um personagem do jogador esteve pode ter **risco** dele (7.6).
- Rival, guilda ou saque que passe pela sala pisa a marca: cada `rivais._limpa` numa masmorra apaga 1 marca não lida, por `sorte`. Marca apagada só se lê pela meia.
### 7.2 CONCLUIR
Lidas três marcas (no Covil, duas; meia vale 0,5), a pergunta da masmorra abre com três respostas possíveis. `terras.py conclui MID a|b|c`: não gasta tempo, **a tela não diz se acertou**, e troca-se a resposta quantas vezes quiser enquanto não a usar.
- **Usar** é: escolher um fim que pede a resposta certa (o fim simplesmente não acontece, e gasta a coisa posta) ou **contar em praça** (`terras.py conta MID`, meio bloco, num povoado; pela 14).
- `conta` nunca cumpre um fim (7.5), mesmo quando o fim também é contar: onde os dois cabem, a tela pergunta qual.
- Contou certo: +3 de fama ali, e quem tem interesse na história vem falar em 5 a 15 dias. Contou errado: a história corre igual, +1 de fama agora; quando alguém provar o contrário (`sorte`, 1 em 8 por semana), −6 de fama e farpa `mentira` em quem a repetiu. Pode-se desdizer antes: −1 e acaba.
### 7.3 AS OITO, NO QUE TODO MUNDO SABE
```python
PUBLICO = {   # nome; o que se diz (é o que a tela mostra antes de "?"); a pergunta; marcas; bocas; fins (além de limpar)
 'cripta_dos_miraves':  dict(diz='selada depois da peste',             pergunta='o que houve na cripta para a selarem?',         marcas=4, bocas=3, fins=3),
 'cripta_dos_vericor':  dict(diz='selada depois da peste, há seis séculos', pergunta='quem está nos jazigos, e por que todos juntos?', marcas=5, bocas=2, fins=4),
 'mina_da_nevoa':       dict(diz='o fundo desabou e o que morava embaixo subiu', pergunta='o que se ouviu depois do desabamento?', marcas=5, bocas=3, fins=4),
 'ruinas_da_garca':     dict(diz='Vale da Bruma, saqueado numa noite',  pergunta='por onde entraram?',                            marcas=5, bocas=3, fins=4),
 'ruinas_do_urso':      dict(diz='Várzea Larga, saqueada na guerra da Ponte', pergunta='que guerra foi essa?',                    marcas=5, bocas=2, fins=3),
 'toca_do_sal':         dict(diz='uma atalaia, até a guarda deixar de subir', pergunta='o que a guarda vigiava?',                 marcas=4, bocas=2, fins=3),
 'toca_do_touro':       dict(diz='uma atalaia tomada',                  pergunta='o que foi feito da guarda?',                    marcas=4, bocas=2, fins=3),
 'covil_dos_sinos':     dict(diz='ninguém diz o nome do que dorme lá', pergunta='quem já entrou e saiu?',                         marcas=3, bocas=2, fins=0),   # os fins do dragão são do tronco e de `dragoes.py`
}
```
São 35 marcas, 19 bocas, 24 fins além de "limpar". **Os três números da tabela são para o programador e para a prova: a tela nunca diz quantos há.** Toda masmorra se resolve sem ler nada: ler abre os fins melhores, não tranca o jogo.
### 7.4 AS BOCAS
Campo novo na masmorra: `bocas={'b':{sala, de:LID, nome, acha, guarda?, blocos?, regra?}}` (`blocos`: o caminho entre a boca e `de`, padrão 0; `regra`: o lugar da seção 3 que se cumpre para passar por ela). `entrada` (a boca `a`) fica como está. Função única `terras.boca(E, mid, k=None)` → a sala; `terras.boca_da_sala(E, sid)` → a letra, ou None. As cinco leituras de `entrada` em `masmorra.py` (`descer`, `recuar`, `acerta`, `_rota`, `sair`), as duas funções de `sombra.py` (`sai_dali`, `na_saida`) e as duas de `unica_oficio.py` (o fio da volta e a porta riscada) perguntam à boca por onde ele entrou (`d['boca']`, novo, padrão `a`); `sair` aceita qualquer sala com boca que ele conheça.
- `masmorra.py descer MID boca=b`: pede estar em `de` e **saber** a boca (página `lugar/MID@boca-b`, ou folha com ela). Boca de fundo não acorda o primeiro nível e não tem retaguarda: a rota de fuga é ela mesma.
- Sair por outra boca: o grupo aparece no lugar dela (`d['casa']` passa a ser `de`), com o relógio dos lances e os `blocos` da boca; a volta para casa de hoje não se cobra.
- Acha-se por: marca lida; pessoa (um segredo da 14, `achado`); `procurar` na sala de dentro (a boca conta como passagem escondida, cat 2); cruzar folhas (8); ou outra área que abre a parede (o boi-de-cerro da 3; o banco que cava, da 9).
- **Boca com `guarda`:** há alguém nela (um chefe da 03, ou o Posto da seção 3): só passa quem o resolver.
- **Guardar uma boca** (9) ou **tapar**: 4 de `pedra` ou `madeira:1` e 1 bloco. Boca tapada ou guardada não deixa rival, bando nem vagante passar por ali. Boca aberta e sabida por outros: +10% na chance semanal de um rival descer.
### 7.5 OS FINS
Fim com `acaba=1` fecha a masmorra: grava `fim={k, dia, quem}`, um só. Os outros são atos que mudam o lugar sem o fechar: gravam-se em `feitos=[k]`, cada um uma vez, antes ou depois. `limpar` é o de hoje e continua escrevendo `limpa`. Todo `acaba=1` escreve também `limpa` (missão, frente, rival e fio leem `limpa`: nada disso muda). `terras.py fins MID` mostra só os que ele tem como fazer, com custo e o que se sabe do efeito; os outros aparecem como "?". `terras.py fim MID K [com=PID] [coisa=ID]`, na `sala` do fim; sem `sala`, no povoado `onde`; sem os dois, na sala do `chefe`. Ordem: confere `pede` e `custo` (faltou: diz o quê e nada se gasta), gasta, faz os verbos na ordem escrita, tudo num evento. `certo` aparece como cumprido com QUALQUER resposta dada (a tela não denuncia); se era a errada, gasta e nada acontece (7.2). `limpa` que já estava escrita não se reescreve.
Onde o morador é chefe da área 3, o fim **usa** o de lá (`FIM[chefe].enganar|curar|aliar`) e soma só o que muda no lugar. Não há dado novo.
```python
FORMA_FIM = dict(nome='', sala=0, onde=None, pede={}, custo={}, lances=0, faz=[], volta=[], acaba=0, chefe=None, rival=0)   # rival=1: o fim morre se um rival limpar primeiro
PEDE = {'marcas':'n lidas', 'certo':'a resposta certa', 'gente':'olho | `casa X` | papel | PID, presente · `quem aceite ficar`: companheiro com afeto 40+, dito em com=, que o jogador confirma', 'coisa':'(bem, n), da carga da companhia ou do estoque dali, gasta. Chave de COISAS (arquivo do Mestre): mora em `marca.terras.coisas`, não pesa e não se vende', 'pagina':'chave do caderno', 'hora':'noite|dia', 'vivo':'o chefe', 'nome':'de um morto que ele saiba, dito', 'fim':'limpa: só depois de limpa', 'fama':'n'}
VERBO = {   # (verbo, ...) → efeitos do gravador. Só estes; quem não couber fica de fora, como em frentes._efeitos
 'limpa':   "(): limpa={dia,quem,chefe}, como quando o chefe do fundo cai; o morador que sobrou senta, foge ou se cala",
 'frente':  "(mid ou molde, 'recua'|'barra'|'anda'): a frente cujo dono é chefe:MID…, ou a mais perto daquele molde → frentes.recua / barra / passo",
 'bem':     "(bem, ±n): a carga dele; matéria de nome desconta de um veio que a tenha: sem veio, não sai",
 'rastro':  "(n): os rastros do Casal (3.18)",
 'vagantes':"(espécie, n): lugar MID vagantes.X soma, nunca abaixo de 0",
 'bichos':  "(ermo, espécie, n): teto e bichos do ermo, nunca abaixo de 0; espécie que não está ali: nada (não cai noutra)",
 'perigo':  "(estrada ou ermo, ±1): entre 1 e 3",
 'produz':  "(lugar, bem, vezes)",
 'pop':     "(lugar, n) com a escala de produz (regiao._escala_produz)",
 'fama':    "(n): dons.fama de quem fez",
 'lembra':  "(seletor, peso): gente.lembra em quem o seletor acha (`casa X` = os vivos de mundo.casas c_X; `papel P em L`; PID)",
 'boca':    "(K, 'abre'|'tapa')",
 'soterra': "(nível): campo soterra=[n]; ir e descer recusam sala desse nível: 'há pedra onde havia escada'",
 'dorme':   "(sala do dragão, ±dias): dragao.dorme_ate, se dorme",
 'abrigo':  "(sala): dormir ali não chama vagante; vira ponto de descanso na masmorra",
 'noticia': "(texto, peso): a versão pela 14",
 'pagina':  "(chave, texto): caderno.aprende; sem a 15, `terras` acrescenta o capítulo `caso`",
 'porta':   "(quem, dias, assunto): alguém vem à porta dele (`caixa.nova`, prazo 14, padrão `z`, 'deixar passar', que nada gasta e nada ganha); 'multa N', 'calar N' e 'soldo N' passam N de prata de uma bolsa à outra, até onde ela vai. quem: PID; `casa X` (o senhor; sem nenhum vivo, nasce um adulto da casa, uma vez); outra frase é gente sem ficha",
}
```
`volta=[(dias, texto, [verbos])]` fica em `mundo.oculto['terras/volta']` e a `virada` cobra no dia.
### 7.6 O RISCO NA PAREDE
`terras.py risca "até 60 letras"` (1 lance, giz ou ponta): fica na sala (`riscos=[{de,dia,t}]`, no máximo 3 por sala, o mais velho cai). Qualquer um lê, sem olho. Quem ele mandar àquela sala ganha +0,05; um rival que passe também. O herdeiro lê a letra do morto. Mentir na parede vale: rival que lê risco falso perde a semana (1 em 2), e se quem se machucar for gente sua, farpa `mentira`.

## 8. A FOLHA (o mapa que o jogador desenha)
`terras.py desenha ALVO [sem=K,K]`: 1 bloco de luz e 1 papel. Papel não é bem de carga: é a conta `marca.terras.papel` (até 10), 2 de prata cada na bancada, no escriba ou na taverna, para o estoque do lugar; copiar também gasta 1. ALVO é lugar, ermo, estrada ou masmorra. Vai tudo o que ele sabe do alvo, menos o que ele mandar deixar de fora. Guarda em `marca.terras.folhas={ALVO:{tr:{K:{t,fonte,dia}}, d, onde:'carga'|'casa'|PID, copias:n}}`.
```python
TRACO = {   # o que se põe no papel: para que serve a quem leva a folha · o que acontece se ela vazar
 'caminho': dict(vale='−1 bloco na ida a pé, mínimo 1; não soma com a Picada',                      vaza='bando passa a usar o trecho: +1 de bando em 20 dias'),
 'boca':    dict(vale='descer por ela sem ter ido lá',                                             vaza='rival desce por ali: +10% por semana'),
 'veio':    dict(vale='o coletor mandado acha o veio de nome',                                       vaza='+1 de cobiça (área 1), e alguém cava antes'),
 'perigo':  dict(vale='na primeira vez, o que mora ali não surpreende quem leva a folha',           vaza='nada: avisar os outros é de graça'),
 'janela':  dict(vale='a MESA avisa dois dias antes de o lugar abrir',                         vaza='há mais gente lá no dia'),
 'abrigo':  dict(vale='acampar ali corta pela metade a chance de encontro da noite',                 vaza='alguém já está dormindo lá, 1 em 4'),
 'gente':   dict(vale='nada para você. Quem mora ali escondido passa a existir no papel (o Casal e o Passo entram aqui)',           vaza='em 20 a 40 dias, alguém vai cobrar imposto, escravo ou vingança'),
 'duvida':  dict(vale='o que não fechou: só serve para cruzar com outra folha',                     vaza='nada'),
}
VAZA = dict(carga=0.0, casa=.01, pessoa=.04, mostrada=.05, vendida=1.0)   # por semana; `mostrada`: uma vez, por taverna onde a abriu
```
- Na cabeça (página do caderno) ele tem os mesmos ganhos para si, **sem folha**. A folha serve para os outros.
- **Copiar** (1 bloco), **dar**, **vender** (a mercador, guilda ou escriba: 4 de prata por traço, 12 pelo traço `veio` ou `boca`, da bolsa de quem compra, que não paga o que não tem; vendida, vazou), **queimar** (some; quem já copiou, copiou), **pedir de volta**.
- **Falsificar**: `desenha ALVO falso=K`: aquele traço está errado de propósito. Deixada onde o ladrão alcança, quem a usar perde a viagem, e numa masmorra cai na sala errada (morre 1 em 6). Quem tem olho `letra` percebe 1 em 2. Dar folha falsa a quem confiou: farpa `mentira`, para sempre.
- **Antes de escrever `gente`, `veio` ou `boca`, a tela pergunta uma vez se é para pôr.** O que cabe na folha é o que a página do lugar já sabe (degraus da seção 2: `visto` dá `perigo`; `regra` dá `janela` e o preparo).
- **O que ele não desenha, a folha diz:** quem receber folha com buraco pergunta uma vez ("e aqui, por que está em branco?"). Calar custa −3 de afeto; dizer passa a saber.
- **Cruzar** (`terras.py cruza A B [C]`, 1 bloco, folhas na mesa): dedução dele, sem dado. Se as duas folhas têm o traço que casa, nasce uma página nova. Se não casa, "as linhas não se encontram", e a próxima tentativa é em 7 dias. A tela nunca sugere que existe o que cruzar; quem sugere é a gente, a cantiga e a dúvida anotada. São 5 cruzamentos.
- **A folha do morto.** O caderno morre com a pessoa (área 16 diz o que se herda). As folhas ficam onde estavam: na casa, com quem as guardou, ou no corpo. Ir buscar o mapa de quem morreu é uma viagem que vale.
- `terras.py folhas` lista em texto; `terras.py mapa` escreve `mundo/MAPA_MEU.svg` só com o que está nas folhas dele, com os buracos à vista. O `MAPA.svg` público (12) não muda.

## 9. MANDAR ALGUÉM NO LUGAR
`terras.py manda PID ORDEM ALVO [se=volta|insiste|larga] [diz=tudo|pouco|nada] [leva=folha,cura:N,prata:N] [de=PARTE]`. **Uma conta só no jogo:** os números são os de `MANDAR` (área 1: base .35, mão .10, guia .10, mapa .10, cura .05, perigo −.12, categoria −.08); a função é esta, e `materiais.py manda` a chama com `ORDEM=buscar`. Uma mudança: o `mapa` da conta é a **folha na mão de quem vai**, e não a página na cabeça de quem manda.
```python
ORDEM = {   # dif soma na conta · blocos no lugar · olho que melhora o que volta · medo (14) que recusa · o que traz
 'olhar':   dict(dif=+.15, no=1, olho=None,    medo=(),                         traz='o que mudou no lugar, e quem está lá'),
 'riscar':  dict(dif=+.05, no=2, olho='letra', medo=(),                         traz='uma folha com 1 a 3 traços; sem o olho, um deles é `duvida`'),
 'buscar':  dict(dif=.0,   no=2, olho='pedra', medo=(),                         traz='1 a 3 do bem (área 1, inclusive o terço escondido)'),
 'trazer':  dict(dif=.0,   no=1, olho=None,    medo=('mortos',),                traz='uma pessoa que aceite vir, ou um corpo com o que tinha'),
 'guardar': dict(dif=+.10, no=0, olho=None,    medo=('escuro',),                traz='nada: fica numa boca ou num ponto, até 30 dias, diária por dia; avisa quem passou'),
 'descer':  dict(dif=-.10, no=2, olho='pedra', medo=('escuro','fechado','mortos'), traz='as salas do nível dito e uma meia marca (inteira, se tiver o olho dela)'),
}
SE = {   # a única frase que se diz antes de ele sair: o que fazer se der errado
 'volta':   dict(conta=.0,   morre=1.0, torto=dict(nada=.60, ferido=.30, sumiu=.10)),
 'insiste': dict(conta=+.10, morre=1.5, torto=dict(nada=.20, ferido=.45, sumiu=.35)),
 'larga':   dict(conta=-.05, morre=0.5, torto=dict(nada=.80, ferido=.15, sumiu=.05)),   # perde o que levava
}
DIZ = {'tudo': dict(conta=+.05, aceita=-15), 'pouco': dict(conta=.0, aceita=0), 'nada': dict(conta=-.05, aceita=+10)}
META = .25          # a faixa logo abaixo do acerto: volta com metade
FAMILIA = dict(luto=60, soldo=20)
```
- **Aceita?** afeto + aceita do DIZ, 20 ou mais, e a diária adiantada (`contrato.diaria`) pela viagem inteira (`regiao.caminho` ×2 + blocos no lugar). Medo da alma que casa com a ordem: recusa, salvo afeto de 60 ou mais. Quem vai com `nada` e volta (ou não) descobre: farpa `mentira`, e a família também.
- **A conta:** `base + mao×(grau acima de 4) + guia (alguém dali, ou quem já foi) + mapa (folha do alvo na mão) + cura − perigo − cat + dif + SE + DIZ + 0,05 se o olho casa`, entre 0,10 e 0,80. Perigo do alvo: o do ermo ou da estrada; em masmorra, o do ermo vizinho + o nível. A tela mostra o número antes.
- **Um dado na volta** (`sorte 'terras|manda|PID|DIA'`). Primeiro a morte: 0,04 × perigo × `morre` do SE, metade com cura. Depois a conta: acertou, traz; até 0,25 abaixo, traz metade e um dia tarde; pior, a linha `torto`.
- **Sumiu** não é morreu. O último lugar sabido fica escrito, e há **6 dias**: ir lá (o próprio, ou outro mandado com `trazer`) e gastar 1 bloco ou 2 `procurar` o acha ferido. No 7º dia: 1 em 2 morto; senão volta só, com um medo novo (14); se o lugar é toca, está preso, e quem o prendeu manda preço.
- **Quem vai volta sabendo**: o que viu entra no caderno dela, e a cobiça sobe 1 (área 1). Se a alma tem `anota`, a folha que levou ganha uma cópia que ele não vê. Mandada duas vezes ao mesmo lugar, vira guia dele: +0,10 e pede o dobro.
- **Morreu**: a família vem à porta em 2 a 5 dias. A tela dá três saídas: soldo de 60 dias, ir buscar o corpo, ou não abrir. A última custa −20 de afeto na casa inteira e fecha a porta dela para contrato.
- **Lugar com regra (3):** quem vai roda a mesma conta de lá, sem tela. O preparo que ele mandar levar é folga dela (+0,05 cada, até três); golpe do lugar vira a linha `torto`. No máximo 2 mandados ao mesmo tempo.
- **O mundo também manda.** Na virada da semana, 1 em 12: uma guilda, um vizinho ou um rival manda alguém a uma das oito, pela mesma conta. Se sumir, a família procura, e o recado chega a ele pela porta (o caso `perdido` de `batida.py`). Achado por ele, essa pessoa deve a vida e sabe o que viu.

## 10. OS ACHADOS DE ESTRADA (14)
Ponto `viagem.bloco`, num bloco sem encontro. `ACHADO = dict(chance=.10, vao=5)`: 1 em 10 por bloco, nunca dois em menos de 5 dias, cada um **uma vez no save**. Rola por `sorte 'terras|achado|DIA|BLOCO'`. Cada achado tem duas verdades possíveis, escolhidas por `sorte_fixa` na entrada; o **sinal** aparece se houver no grupo o olho dito. A viagem espera a resposta (`viagem.recusa` até escolher). Não escolher em cena vale a última opção.
```python
ACHADOS = {   # onde: cond do trecho · cena · sinal: (olho, o que ele nota) é da verdade, no SÓ O MESTRE · opções: (texto, custo) · deixou: o que faz quem achar depois
 'banca':     dict(nome='a banca sem dono', onde='perigo<=2', olho='letra', cena='Uma banca de estrada com pão, corda e um prato de moedas. Ninguém. O pão é de hoje.', op=[('pagar e levar','4 de prata: comida:3 e corda'),('levar sem pagar','nada'),('esperar o dono','1 bloco'),('seguir','nada')]),
 'cavalo':    dict(nome='o cavalo selado', onde='longe>=3', olho='caça', cena='Um cavalo selado, sangue seco na sela, uma carta no alforje com o lacre inteiro.', op=[('abrir a carta','o lacre: quem a esperava vai saber'),('entregar fechada','a viagem até lá'),('ficar com o cavalo','é de alguém'),('soltar','nada')]),
 'enforcado': dict(nome='o enforcado que respira', onde='perigo>=2', olho='osso', cena='Um homem na corda, com tabuleta no peito. O pé ainda mexe.', op=[('cortar a corda','4 lances e uma cura; quem o pendurou está perto'),('ler a tabuleta primeiro','ele tem menos tempo'),('seguir','ouve-se até a curva')]),
 'ponte':     dict(nome='a ponte que alguém cortou', onde='longe>=3', olho='forja', cena='A ponte está no riacho, cortada a serra. Do outro lado, uma menina: "não conserta, moço".', op=[('consertar','1 bloco, madeira:2'),('passar pela água','quem vai pesado testa Vigor; perde 1 bloco'),('perguntar por quê','ela só diz se você largar a arma'),('dar a volta','2 blocos')]),
 'eixo':      dict(nome='a carga coberta', onde='perigo<=2', olho='forja', cena='Uma carroça com o eixo partido, quatro guardas e uma lona amarrada com nó demais. Pagam bem, e pedem que não olhe.', op=[('consertar sem olhar','1 bloco; 14 de prata'),('consertar e olhar','igual; se virem, é briga ou fuga'),('recusar','eles lembram do seu rosto')]),
 'meio_mapa': dict(nome='o meio mapa', onde='*', olho='letra', cena='Uma bota velha com metade de uma folha dentro. O corte é de faca, não de rasgo.', op=[('guardar','quem tem a outra metade procura esta'),('perguntar em voz alta no próximo povoado','ela aparece mais depressa, com dono'),('queimar','acaba aqui')]),
 'fogueiras': dict(nome='as duas fogueiras', onde='longe>=3', olho='caça', cena='Noite. Dois acampamentos à vista um do outro. De cada um vem alguém: "não durma lá, são ladrões".', op=[('dormir no da direita','a noite'),('dormir no da esquerda','a noite'),('juntar os dois numa roda','fala; se falhar, você fica no meio'),('andar de noite','encontro ×1,5')]),
 'crianca':   dict(nome='a criança que vende', onde='perigo<=2', olho='pedra', cena='Uma criança à beira da estrada vende uma pedra embrulhada em pano por dois pães. "Tem mais em casa."', op=[('pagar os dois pães','comida:2'),('pagar o que vale','o que você achar justo: a tela diz o preço da praça'),('perguntar onde','ela conta; a mãe não queria'),('dizer que esconda','nada')]),
 'cova':      dict(nome='a cova com nome de vivo', onde='*', olho='fé', cena='Uma cova fresca com o nome de alguém que você cumprimentou este mês.', op=[('cavar','1 bloco e o luto de quem vir'),('avisar a pessoa','ela não vai rir'),('apagar o nome','quem escreveu volta para ver'),('seguir','nada')]),
 'trocador':  dict(nome='o velho dos caminhos', onde='longe>=3', olho='letra', cena='Um velho sentado num marco troca folha por folha. "Uma sua, uma minha. Não olho antes; você também não."', op=[('trocar uma folha sua','a folha some da sua mão e entra no saco dele'),('trocar por um segredo contado','uma página do caderno que ele passa adiante'),('recusar','ele agradece')]),
 'fumaca':    dict(nome='a fumaça onde não há casa', onde='perigo>=2', olho='caça', cena='Fumaça de cozinha num vale que ninguém nunca lhe disse que era habitado.', op=[('descer sozinho e sem arma','2 lances de medo'),('descer armado','eles fogem'),('desenhar a fumaça','traço `gente`'),('não ter visto','nada')]),
 'bigorna':   dict(nome='a bigorna no mato', onde='*', olho='forja', cena='Uma bigorna boa, inteira, jogada barranco abaixo. Ninguém joga fora uma bigorna.', op=[('levar','pesa 8; o próximo bloco custa 2'),('bater nela uma vez','o som corre longe'),('procurar de quem é','1 bloco'),('deixar','nada')]),
 'pegada':    dict(nome='a sua própria pegada', onde='andou', olho='caça', cena='Na lama, à frente, a marca da sua bota: o mesmo cravo torto. Vai no seu rumo, e é de hoje.', op=[('seguir a pegada','1 bloco'),('apressar para alcançar','fadiga'),('mudar de cravo e de caminho','metal:0 e 1 bloco')]),
 'procissao': dict(nome='a gente de lanterna coberta', onde='noite', olho='fé', cena='Uma fila atravessa a estrada no escuro, lanternas cobertas, sem falar. A última carrega uma cadeira vazia.', op=[('entrar no fim da fila','a noite inteira'),('perguntar a quem vai','só um responde'),('apagar a sua luz e esperar','2 lances'),('seguir','nada')]),
}
```
- **O que fica, outro acha.** Toda opção de deixar escreve `mundo.oculto['terras/deixou/K']=dia`. Depois de 7 dias a `virada` diz quem achou e o que fez, por notícia da 14 com nome e versão. Às vezes ele salva alguém deixando; às vezes o preço sobe.
- **O custo e o ganho escritos na opção** valem na hora (`levar sem pagar` leva o mesmo que pagar). **A volta** (14 a 60 dias, `sorte_fixa`) é a linha de `RENDE` (arquivo do Mestre): `bem`, `rastro` e `pagina` valem na hora, o resto no dia. Opção sem linha rende só a frase, em `so_mestre`, para o Mestre narrar. Nenhuma volta paga em prata mais do que custou.
- Achado pode ser a pista `coisa` de um lugar: a verdade no SÓ O MESTRE diz qual. Se a pista já saiu, vale a outra verdade.
- Dado que um achado pede (água, fala, fuga) é o verbo que já existe: `ato.py`, `fala`, `sangue`. Nada de luta nova: se virar briga, `ato.luta_nova` com gente do trecho.

## 11. Como se descobre, e o que aparece como "?"
**Os lugares.** Três pistas por lugar, com o texto de `sinais` e o ritmo da seção 15: **chão** (o 1º, de `coleta.depois`, chance da 01 §2.2 para Raro), **boca** (o 2º, por quem está em `sabe`, falando de outra coisa) e **coisa** (o 3º, na peça, na carga, no corpo de alguém). A da boca pode enganar no lugar (1 em 4, `sorte_fixa`: diz outro ermo), nunca no perigo. Com duas, `boato` no caderno; com três, ou seguindo o cervo, a corça ou o boi (03), ou com um segredo `achado` (14), a boca do lugar.
- *Teste:* na boca, 1 bloco de `terras.py olha K` (o melhor entre Percepção, Sabedoria e o ofício, contra 28) sobe para `regra` sem correr risco. *Pessoa:* quem sabe conta tudo por um favor da mesma medida; quem perdeu alguém ali conta de graça, e mal. *Erro:* o aviso também ensina, e cada golpe sobe um degrau da página de quem ficou vivo.
**O resto.**
| Coisa | antes | o que revela |
|---|---|---|
| marca | "há algo na parede da capela: ?" | luz e o olho; ou copiar e mostrar |
| a pergunta da masmorra | "? (1 de 3 marcas)" | três marcas |
| boca | não aparece. Nem "?" (a tela não conta que existe) | marca, pessoa, `procurar`, cruzar |
| fim | "? um outro jeito de acabar com isto" depois da primeira marca | cumprir o que ele pede; o nome aparece quando falta uma coisa só |
| achado | a cena, sem o que está por trás | o olho certo mostra o sinal; o resto, a volta |
| mandado | o número da conta; o que a pessoa teme, só se já sabe a alma dela | a volta dela |
| folha | os traços; "em branco" onde ele calou | cruzar |

A primeira vez de cada coisa vem com uma linha de explicação, e só essa. Conclusão errada desmentida escreve a página certa; mandado que volta sem nada diz por quê.
**Na MESA**, uma linha só, até 250 bytes, com o que está vivo (sem nada, nenhuma linha): `Terra: o Colo da Véspera (visto): mede o barulho · a noite: "?". Fora: Lourenço, 3 dias (55%). Cripta: 2 de 3 marcas.`

## 12. Os pontos de `ganchos.py`, e o que o mundo faz com a mesma coisa
| ponto | o jogador | gente, bicho, reino |
|---|---|---|
| `ermo.entra`, `coleta.depois`, `coleta.chance` | boca, pausa, conta, sinal; os traços `perigo` e `abrigo`; o mandado com `buscar` paga aqui | a saída de NPC à mesma terra roda a mesma conta, sem tela |
| `viagem.bloco`, `viagem.recusa` | o achado do trecho, que segura a viagem até a resposta; a encruzilhada | carteiro que chega antes do que podia: usou o Passo |
| `viagem.encontro` | o mar | navio, cobrador e náufrago são gente com nome |
| `sala.entra` | a linha da marca, uma vez por sala; o risco na parede | rival e mandado que passam na sala leem ou pisam a marca |
| `viagem.chega` | −1 bloco do `caminho` desenhado; quem vigiava a boca conta o que viu; a volta que mora ali | bando anda no caminho que vazou |
| `bloco` | sono e dias da Lenta (o corpo compensado em 5 de cada 6); o que a Boca lhe tirou | o moribundo e o preso que ele deixou |
| `luta.cenario`, `luta.fecha_rodada`, `luta.vai_lancar`, `luta.opcoes` | a conta em terços; na Calada, `surdo` (7) já responde; no Colo, `gritar`; na Língua, cortar a corda | o bando leva o mago à Calada e luta de faca; a cabra-montês sabe onde a neve pende |
| `noticia.diz` | a história contada em praça; o que correu do que ele tirou | quem achou o que ele deixou, com nome e versão |
| `fala.conta`, `fala.depois` | mentir o lugar, contar o Casal, direito de mina | o enviado pergunta; a vizinha viu a bota suja de cinza |
| `gente.ver` (a nota do Mestre; quem bate à porta vem por `caixa.nova`) | é família de quem não voltou; dono da história; recebeu folha com buraco | a mesma família vai à porta de quem mandou, seja quem for |
| `morte`, `heranca` | o nome entra no lugar; as folhas da casa passam ao herdeiro, as páginas não; o risco fica na parede | quem morre num lugar vira pista dele |
| `missao.fim` | "limpar" aceita fim com `acaba=1`; "investigar" numa das oito aceita a conclusão DADA, certa ou não (recusar a errada denunciaria; a errada segue como a contada em praça, 7.2) | o rival entrega a mesma missão |
| `virada` | voltas, vazamentos, prazos dos que sumiram | disputa, morto do gelo, mina que cai, posto tomado aos 40 dias, guilda que manda gente |

**Direto em `caca.py` (só o ermo):** `recanto=`, `preparo=`, o `devagar` obrigatório, os blocos da volta na Mata, e o material de recanto fora da coleta comum. **Direto em `masmorra.py`:** as leituras de boca (7.4), `soterra`, e `passivas.sente(E, pid, sala)` ao mostrar uma porta (pedido da 09).
**Mais do mundo.** Masmorra com boca aberta solta, 1 em 20 por semana, um vagante no ermo de lá. Coroa e casas pagam para uma história ser contada, ou para não ser. Gente escondida muda de vale se a folha com ela correr, e deixa a casa queimada.

## 13. As ligações
**Dá:** à 1, terreno para cada `onde`, o `manda` com ordem e o traço `veio` · à 3, cova, gelo e barreira como cenário, a galeria do boi-de-cerro, a recusa de núcleo em lugar com regra, e a **letra da ordem** dos golens de barro · à 4, o fogo 4 das Caldeiras e a quebra sem preço da Calada · à 6, onde a roupa certa vale (`VESTE`) · à 7, onde o lugar puxa ou cala a magia · à 9, o que há do outro lado de uma parede · à 11, `S['terra']`, e a sala escorada, soterrada ou com boca de fundo · à 12, o mar, o Terceiro Sino, a tropa pelo Passo, a cerca, o passado das casas · à 14, Custódio, os do Casal, o salvo do mar, quem foi mandado, o que se conta em praça · à 15, investigar, resgatar, calar, o refém da mata, o morto do gelo · à 16, dízimo de mina, o fogo que o rival também quer, folha e risco na herança.
**Recebe:** `veios`, `janela`, `tira`, `trato`, `COLETA_ESS`, `MANDAR`, cobiça (1) · `reacoes.poe` (2) · cervo, corça, boi, `FIM` e os chefes (3) · `vestes.passa` (6) · quem cava parede, `sente` (9) · rotas, maré, lei, casas (12) · laço, segredo `achado`, medo, `anota`, versão da notícia (14) · o `perdido` de `batida.py`, a diária de `contrato.py`, a Picada. Cada um por `try/import`: sem ele, a linha cala e o lugar fica.
**As funções que os outros chamam:** `regra(E, lid, recanto=None)` → k ou None (4, 6, 7) · `acha(E, pid, k=None)` → linhas: abre a boca de `k`, ou do lugar fechado mais perto (o bicho da 3, o `achado` da 14); sem nenhum, `[]` · `disputa(E, lid, mat)` e `manda(E, pid, ordem, alvo, **como)` (1) · `boca(E, mid, k)`, `boca_da_sala(E, sid)` · `fim_de(E, mid)` → o fim que fechou, ou None (3, 15).
**A letra da ordem** (golem-de-barro, 3): `LETRA` diz a sala e a frase. Quem a leu passa por ele com 1 lance, sem luta; quem a **reescreve** (olho `forja`, e `barro` ou `pedra`: 1, 2 lances) muda a ordem: segura, abre, ou anda atrás dele até a boca. Errou a letra: ele acorda.

## 14. Três cenas
**A noite da flor.** Quatro vultos na neve, e nenhum fala. A curandeira levanta três dedos: três flores. Aponta a si, abraça um corpo que não está ali: tem doente. O homem da casa rica abre uma bolsa devagar, para não tilintar. O caçador só olha o telhado de neve, e sorri. Você tem pano nas chapas e pulmão de forja. *Uma flor para cada, e o quarto fica sem; a bolsa, e a curandeira volta de mãos vazias; ou encher o peito.*
**O que ainda respira.** O companheiro tem um dia, e o remédio está a cinco. A Sala da Areia Lenta fica perto. Deitá-lo lá compra o tempo. Mas alguém tem de ficar fora, chamando, para que ele não durma um mês; a única que ele ouve é a mulher dele, e ela não sabe da ferida, nem de quem foi a culpa. *a) contar a ela e pedir que chame · b) ficar ele mesmo chamando, e mandar outro atrás do remédio (45%, a tela diz) · c) ir pelo remédio e deixá-lo dormir sem ninguém fora.*
**A marca que ele não lê.** Cripta, segunda sala, a tocha pela metade. Ferroem vê os cravos da tampa e sabe o que diz um cravo. Ao lado há letra miúda, que ele não sabe ler, e passos no corredor de baixo. *a) ler o que dá e seguir (1 lance; meia página) · b) copiar para o escriba de Vale do Corvo (2 lances; ele vai saber também) · c) sair e voltar com quem lê (1 dia; a missão tem prazo, e Nuno espera).*

## 15. A entrada no save (Dia 432, Belogar)
`terras.efeitos_entrada(E)`, dentro do marco `entrada/variedade`, devolve `[(tipo, efeitos, texto, lugar)]` com o texto "(segredo do Mestre)" e grava: `mundo.oculto['terras/K']` (o registro dos 18: hospedeiro ou povoado vizinho, pistas ditas, `aberto=False`); os `veios` que faltam; `bocas` nas 8 masmorras; `mundo.oculto['terras/achado/K']` com a verdade de cada achado (`sorte_fixa`); as folhas e os riscos que já existiam. **Nada nasce no mapa nesse dia; nada muda em ermo que ele conhece; nada na ficha, carga, peça, bolsa ou caderno dele; nenhuma prata.** Nome e `x,y` de um lugar só no evento `gera` de quando a boca dele for achada; o Casal e o Passo nascem sem `x,y`. Marcas, fins e letras são tabela: só ocupam o save depois de lidos (`lida=[n]` na masmorra).
**Aos poucos, uma novidade por vez**, na fila comum: cada item abaixo só abre com `fila.vez(E, 'terras')`, leva `fila.marca_ef(E, 'terras', k)` no mesmo evento, e, sem a vez, grava `fila.espera_ef(E, 'terras')` e tenta no dia seguinte (a distância é a da fila, 7 dias). O que ele provoca (comando dele, achado depois do primeiro) não ocupa a vez:
1. Um achado, no primeiro bloco livre da próxima viagem dele (fixo: `bigorna`, que é da sua mão).
2. A primeira marca, se ele descer a Cripta dos Miraves (a missão de Nuno está aberta até o Dia 454); senão, a primeira de qualquer masmorra.
3. A primeira pista de lugar, do Dia 440 em diante, sempre a até duas estradas dele. Depois, uma pista a cada 12 dias ou mais, também com a vez, um lugar em aberto por vez; o seguinte quando este virar `regra` ou passarem 60 dias.
4. A folha: alguém lhe pede o mapa de um lugar aonde ele foi, e outra pessoa pede que não o faça. Mandar aparece quando ele tem uma folha e alguém de afeto 40 ou mais.
5. A segunda boca, pela primeira que ele achar. Os seis lugares de fora, só depois da ponte daquele reino. Cratera, pela queda. Encruzilhada, depois de três lugares abertos.

Lugar fechado não custa: a `virada` só anda no aberto, nas disputas, nos prazos e no calendário. **Sem ele também anda:** no primeiro ano o mundo abre dois lugares sozinho, com o nome de quem achou, e ele chega em segundo. Mundo sem o marco: tudo cala, e `descer` lê `entrada` como antes.
**Comandos:** `terras.py olha K | faz K ATO | le [copia=1] | mostra PID MARCA | conclui MID a|b|c | conta MID | desdiz MID | fins MID | fim MID K | risca "..." | desenha ALVO [sem=] [falso=] | folhas | mapa | copia ALVO | da ALVO PID | vende ALVO PID | queima ALVO | cruza A B [C] | tapa MID K | manda PID ORDEM ALVO ... | fora | busca PID | responde a|b|c|d` · `masmorra.py descer MID boca=K` · `caca.py coletar|sair ... recanto=K preparo=a,b,c`.

## 16. O que a prova mede (`provas_terras.py`, 60 s, semente fixa), e o que fica
1. **Aviso:** em 20.000 idas simuladas, zero golpes sem aviso mostrado antes; zero mortes em quem sai no aviso.
2. **Preparo:** com três preparos certos, golpe em até 12% das idas de 3 blocos; sem nenhum, 55% a 75%. Morte de quem insiste depois do primeiro golpe: 15% a 30%.
3. **Não trocáveis:** a melhor companhia de um lugar (quem, o quê, hora), aplicada a outro, piora o resultado em 20% ou mais em pelo menos 90% dos 153 pares.
4. **Lotação:** em 364 dias, com um jogador que persegue tudo: 4 a 7 lugares abertos, 3 a 9 unidades de Épico para cima, no máximo 1 Lendária. Terceiro Sino: média de 5 golpes. Caldeiras: não mais que 1 em 4 obras altas saem dali.
5. **Disputa:** tira 10% a 25% por ano de um veio falado, e 0 de um calado; as duas bocas do Passo mostram sempre a mesma conta.
6. **Marcas:** 35, todas em sala que existe, com olho de `OLHO`; toda masmorra alcança 3 (Covil, 2) sem passar pelo chefe do fundo. **Ferroem só** lê inteiras de 1 a 3 por masmorra: nunca todas, nunca nenhuma.
7. **Bocas:** `de` e sala existem, há caminho dela até a boca `a`, `estado.valida == []`; `descer`, `recuar`, `acerta`, `sair` pelas 19.
8. **Fins:** cada um dispara em mundo de prova, só com verbos de `VERBO`; `acaba=1` escreve `limpa`, e frente, missão e rival o leem; em 400 semanas de rival, ao menos 1 fim sobra em cada masmorra.
9. **Achados:** em 250 mundos de 8 viagens de 3 blocos (são 14 por save, e acabam), um a cada 3 a 5 viagens, nunca dois em 5 dias, nenhum repetido; as 28 verdades saem.
10. **Manda:** conta entre .10 e .80; em 20.000, morte de 4%, 6% e 2% por grau de perigo (`volta`, `insiste`, `larga`), metade com cura; toda linha `torto` soma 1; sumido achado em 6 dias volta vivo.
11. **Folha:** vaza nas taxas de `VAZA` (±20%); o traço `gente` cobra; a Picada não soma.
12. **Saídas:** todo refém, enterrado, adormecido, sem voz e sem nome tem saída que o jogo aceita; a marca some ao sair, ao morrer e ao desmaiar.
13. **Segredo:** nenhuma tela dele contém texto dos literais do Mestre antes da hora. **Prata:** a do mundo fica igual antes e depois de cada comando. **Silêncio:** sem o marco, tudo idêntico byte a byte, uma descida gravada inclusive.
14. **Custo:** `virada` até 8 ms com tudo aberto; save abaixo de 1 KB por semana; MESA até 250 bytes.

**Ficou para depois:** lugar feito por ele (represa, santuário, mina com turnos) · o Passo com mais de duas bocas · construir no Casal · barco dele · deserto e selva · masmorra que nasce de lugar abandonado · escola de mapa com um escriba · fins do Covil (são do tronco e de `dragoes.py`).
**Ao programar:** os pontos `viagem.encontro` e `sala.entra(E, pid, sid)` já foram aceitos; a conferência das missões (12) é em `missoes.confere`; `CAMPOS_MASMORRA` recebe `bocas, fim, feitos, soterra, lida`; `CAMPOS_SALA`, `riscos, recantos`; o ermo, `recantos, regra`; todos lidos com `.get` e conferidos na forma, porque o lugar velho não os tem.
