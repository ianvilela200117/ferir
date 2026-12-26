# 07 · MAGIA: o elemento contra quem e onde · cortar a palavra · saltar · o preço da magia forte
Arquivos: `tabelas_elementos.py`, `elementos.py`, `provas_elementos.py`; mexe em `tabelas_feiticos.py`, `magia.py`, `magia_cena.py`. O programador trabalha com este arquivo, o contrato e o mapa 02; do `07_SO_O_MESTRE.md` copia, sem comentar, os três literais (`ONDE_PUXA`, `ACORDA`, `QUEM_SABE`).
Ao todo **81 itens**: 27 feitiços, 2 ordens, 11 chãos, 7 céus, 3 roupas, 7 lugares que puxam, 6 restos no corpo, 6 nódoas, 6 obras, 6 segundos usos de truque. E os feitiços de hoje passam a ter essência.

## 1. O que muda na mão do jogador
1. **O lugar entra na escolha do feitiço.** Fogo no brejo acende o gás dos dois lados; na gruta come o ar de todos; no povoado pega no telhado de alguém. O vento sopra para um lado, e a tela diz qual.
2. **Magia se corta.** Quem sabe um feitiço corta esse feitiço na boca do outro. Quem tem `cura` corta a cura do curandeiro inimigo desde o primeiro dia. E o curandeiro inimigo corta a dele.
3. **Magia forte deixa resto**, e o resto vai para o corpo, para o chão ou para o ferro. O único lugar onde ele morre de verdade é debaixo de um malho. É serviço de ferreiro.
4. **Saltar é caminho inteiro**, um jeito para cada tradição, e se fecha com estaca de ferro que alguém tem de forjar. A porta de mago é uma balança: o que passa pede peso igual do outro lado.
5. **Vinte e sete feitiços que fazem outra coisa, e não mais dano:** trocam feridas, emprestam o turno de amanhã, adivinham por que alguém luta, enferrujam a tropa inteira e a sua chapa também.

**As cinco perguntas.** *Faz de diferente?* Pergunta "onde, com que vento, vestido de quê"; guarda a ação para a palavra do outro; escolhe onde largar o resto; põe lastro antes de viajar. *Quando é ruim?* Todo chão que ajuda uma essência estraga a contrária, e quase todos pegam os dois lados; o corte gasta o turno e a Mana, e o outro pode não lançar; o resto cobra em dias; a porta serve também a quem vem de lá. *Quem mais quer?* A coluna `quer`; o mago inimigo escolhe o chão dele, o bando com xamã espera a chuva, a guarda põe estaca no tesouro. *Com que combina ou briga?* Estados e reações (2), quebra da espécie (3), foco e hora boa (6), coisas do cenário (11), lei (12), lugar com regra (13). *Que história conta?* A moeda quente que um amigo lhe deu sem dever nada; o chão que ficou manchado; quem ouviu o próprio motivo dito em voz alta.

## 2. A conta do elemento (um dono só)
**2.1 Que essência tem cada feitiço.** `elementos.ess(k, f=None)`: o campo `elem` de hoje, se houver; senão a tabela `FEITICO_ESS` da área 6 mais os 27 daqui. Onde ela dá duas, o foco lê as duas, e **só a primeira** decide fraqueza, chão, chave do corte e reação:
```python
PRIMEIRA = {'faísca':'fogo','queda-de-estrela':'fogo','tremor':'terra','casca':'terra','muralha-de-luz':'luz','cura':'vida','cura-em-roda':'vida','conservar':'tempo','prender':'espinho','medo':'mente','sono':'silêncio','bênção':'elo',
            'palavra-verdadeira':'mente','enxame':'veneno','breu':'sombra','mau-olhado':'sorte','dívida-passada':'sorte','sanguessuga':'sangue'}
SEM = ('seta', 'juízo', 'espinho')   # o feitiço de pão: só tem a essência do foco que está na mão (área 6), e só para reação; o lugar e o bicho não o ajudam nem atrapalham. (a unha-da-noite tem `elem` sombra, e segue com ele)
```
`PRIMEIRA` **não** escreve o campo `elem` (a FE3 cairia): `magia.elem_de(k)` passa a cair nela, só com `S['var']`.
**2.2 A conta, em `luta.feitico`** (depois de `feras`): `dano × min(1,5; produto do que ajuda) × max(0,5; produto do que atrapalha)`.
- Ajuda: `COMBINA` (1,3, a de hoje), a quebra da espécie (3: 1,15 / 1,25 / 1,35 pelo grau), chão que puxa **1,15** (vale um só, entre habitat, lugar e nódoa), céu que puxa **1,15**, roupa **1,15**. Atrapalha: a teima da espécie (0,5), chão que engole **0,7**, céu que engole **0,7**, `COMBINA` de menos (0,7). O zero do come-magia continua zero.
- `COMBINA` e `feras` já aplicaram o deles antes: aqui entra só o que falta até o limite. Para isso `magia._combina` guarda o que fez em `S['_cx']`.
- Puxar é também **hora boa** do foco daquela essência, e engolir é hora má (6). O lugar mexe no dano e na Mana, e a tela mostra uma linha só.
- Feitiço de campo, cura e escudo não têm dano: onde a essência é puxada, **duram 1 rodada a mais**; onde é engolida, 1 a menos (mínimo 1). Cura de uma vez não muda.
**2.3 O que prende também toca.** Feitiço que não fere e pega (`poe`, `empurra`, campo sobre alguém) chama `elementos.pegou(S,f,e,k)`: uma vez, `reacoes.toca` e `feras.toca`, no nível do grau (1 sussurro; 2 e 3 voz; 4 lei, a escada da área 3). É assim que a mão de chumbo desce o grifo sem ferida nenhuma.
**2.4 A roupa.** Gente não tem fraqueza de nascença: vale o tronco (para `eu_3` também). As vestes de essência são da 6; isto é o pano, o couro e o ferro.
```python
ROUPA = {
'placa': dict(puxa='raio', regra='o raio que o fere segue para outro de placa ou malha a 1 casa, com metade (uma vez por turno); e sob fogo de feitiço ele perde 1 de fôlego: a chapa cozinha', resposta='couro cru por dentro (1 couro, 1 bloco, dura 28 dias): sem salto', nota="malha: puxa raio também, sem salto e sem cozinhar"),
'couro': dict(puxa=None, regra='`encharcado` dura 1 turno a mais nele: o raio, o gelo e o peso têm tempo de chegar. Seco, nenhum elemento ganha nada contra ele', resposta='sebo; secar junto de braseiro (1 ação)'),
'pano':  dict(puxa='gelo', regra='o primeiro fogo da luta abre filete mesmo sem ferir. Nunca fica encharcado mais de 1 turno', resposta='capa molhada segura o fogo, e chama o gelo'),
}
```

## 3. O CHÃO (11): `CHAO`, posto em `luta.cenario` por `elementos.chao(E,S,C)`
Qual vale: a sala de masmorra (capela é `santuário`; cripta e castelo, `ruína`; mina, toca e covil, `caverna`), a casa (oficina, santuário), `neve` (serra no inverno, ou gelo do lugar com regra da 13), `rio` (ponte, cais, `água` em `S['tempo']`), o habitat do ermo; estrada, o do ermo vizinho mais perto; lugar de gente, `povoado`. Cada chão tem **um jeito** que nenhum outro tem.
```python
CHAO = {
'brejo':    dict(puxa=('água','veneno'), engole=('terra',), jeito='o gás', regra='o primeiro feitiço de fogo de grau 2+ acende o gás: tudo o que está na casa do alvo e a 1 casa leva 40% do dano dele, amigo e inimigo. Uma vez por luta; daí em diante, fogo engolido', resposta='sair da beira da água antes; vento de 2 rodadas leva o gás; chuva também', sinal='bolha que estala, cheiro de ovo'),
'floresta': dict(puxa=('vida','espinho'), engole=('luz',), jeito='a folhada', regra='fogo de grau 2+ deixa a casa acesa 3 rodadas (a brasa da área 11); com o vento ela anda 1 casa. Dois fogos desses sem chuva: a mata pega, e depois da luta corre a QUEIMADA da área 1: madeira e erva a zero, bicho foge, e é crime se houver testemunha', resposta='água na casa acesa até o fim da luta desfaz a conta', sinal='folha seca que quebra'),
'campo':    dict(puxa=('vento','som'), engole=('sombra',), jeito='o descampado', regra='o feitiço de raio de grau 2+ vai no mais alto (quem voa, está montado ou no `alto`), seja quem for o alvo pedido', resposta='descer do cavalo; vala; carroça', sinal='nada entre você e o céu'),
'serra':    dict(puxa=('terra',), engole=('água',), jeito='a pedra solta', regra='som ou terra de grau 3+ solta pedra na casa do alvo: a Lei do Olho e `cena.peso(1.0, .10)` da 11, e chão. Com neve em cima, é avalanche: 3 casas', resposta='colar na parede de cima; `segurar`', sinal='seixo que rola sozinho'),
'caverna':  dict(puxa=('sombra','som'), engole=('vento','luz'), jeito='o ar e o eco', regra='ar: do terceiro feitiço de fogo em diante, todos perdem 1 de fôlego por rodada. Eco: o feitiço de som volta na rodada seguinte, pela metade, em quem estiver na casa do alvo, seja quem for', resposta='sair da casa; abrir a segunda boca; feitiço de vento devolve o ar', sinal='a chama se deita'),
'ruína':    dict(puxa=('podridão','sal'), engole=('vida',), jeito='o que está embaixo', regra='sangue ou podridão de grau 3+ com um corpo no chão há um dia ou mais levanta um morto (uma vez por luta), contra quem lançou', resposta='sal na casa; enterrar antes; luz', sinal='osso que não é de bicho'),
'povoado':  dict(puxa=('elo',), engole=('podridão',), jeito='o telhado', regra='fogo de grau 2+: 1 em 3 de pegar na casa mais perto (o incêndio da área 11: 4 rodadas, conta do dono). Todo feitiço de grau 2+ tem testemunha: a lei (12) e o medo de quem viu (14)', resposta='água; cada vizinho que gosta de você tira 1 rodada do fogo', sinal='alguém na janela'),
'oficina':  dict(puxa=('fogo',), engole=('gelo','água'), jeito='o fogo da casa conhece o dono', regra='fogo de inimigo contra quem forjou ali 10 obras ou mais: metade, uma vez por rodada; a outra metade a forja guarda, e a obra aberta ali ganha a marca `queimou de raiva` (peso x2 da essência fogo no sorteio dela, uma vez)', resposta='apagar a forja primeiro (água, balde): ele perde isso, e a forja', sinal='a brasa sobe sem fole'),
'rio':      dict(puxa=('água',), engole=('fogo',), jeito='a corrente', regra='quem está na casa da água fica `encharcado`; e feitiço que o empurra ali leva 1 casa a mais, rio abaixo. Há água: enxurrada e aguaceiro custam 1 de Mana a menos', resposta='sair; ponte seca; `segurar`', sinal='a margem mole'),
'santuário':dict(puxa=('luz','sal'), engole=('podridão','sangue'), jeito='a casa ouve', regra='pacto de grau 2+ lançado ali funciona, mas a dívida sobe em dobro, e o sacerdote saberá quem foi. Quem cai ali, de qualquer lado, não morre de sangrar', resposta='lutar na porta', sinal='vela acesa sem ninguém'),
'neve':     dict(puxa=('gelo',), engole=('fogo','vida'), jeito='o degelo', regra='fogo numa casa de neve a vira água (`encharcado` a quem está), e na rodada seguinte ela gela: `preso` 1 a quem ficou', resposta='andar', sinal='a neve que afunda sem ranger'),
}
```
A linha do chão só vai à tela se alguém na luta tem feitiço ou núcleo daquela essência. Tudo mora em `S['el'] = dict(chao, puxa, ceu, vento, surda, dobra, raiz, resto, ...)`, só com `S['var']`.

## 4. O CÉU (7), só a céu aberto; e o vento com lado
`COMBINA`, a tradição do dia e a alvorada da fé continuam. Se dois céus servem à mesma essência, vale o de cima. (`calor` não ganha linha: a hora do foco e o fôlego da armadura já o cobram.)
```python
CEU = {
'chuva':   dict(puxa=(), engole=('som',), regra='o raio 1,3 e o fogo 0,7 são os de hoje, pelo corpo molhado. Novo: apaga em 1 rodada casa acesa e pólen; feitiço de som não passa de 4 casas'),
'vento':   dict(puxa=('vento',), engole=('veneno',), regra='sopra para um lado (abaixo). Enxame e pólen passam pela casa em 1 rodada só'),
'neblina': dict(puxa=('sombra','água'), engole=('luz','raio'), regra='alcance de todo feitiço mirado cai a 4 casas, e quem lança mostra onde está'),
'sol':     dict(quando='limpo, nos blocos do meio do dia', puxa=('luz',), engole=('sombra',), regra='um lado tem o sol na cara (o que chegou por último ao lugar): cego dura 1 a mais nele'),
'noite':   dict(quando='bloco da noite', puxa=(), engole=(), regra='sombra 1,3 é a de hoje. Novo: feitiço de luz ou fogo mostra quem o lançou até o fim da rodada seguinte, e cega 1 a mais em quem vê no escuro (o anão também)'),
'inverno': dict(quando='a estação, com qualquer céu', puxa=('gelo',), engole=('vida',), regra='feitiço de água vira gelo no chão na rodada seguinte: quem anda na casa testa Agilidade 24 ou cai'),
'lua':     dict(quando='dia % 28 == 0, à noite, céu limpo', puxa=('mente','sorte'), engole=(), regra='feitiço de mente que falha pega em outro: o mais perto do alvo, de qualquer lado'),
}
```
**O vento.** `S['el']['vento'] = 'A' | 'B' | None`: em céu de vento, por `sorte_fixa(E,'elementos|vento|LID|DIA')`, o mesmo o dia todo; a tela diz "o vento sopra para o lado deles". Casa acesa, névoa, pólen e farinha andam 1 casa por rodada para lá. Chegar à luta por outro lado (1 bloco a mais na viagem, ou emboscar) inverte. Bicho de faro: contra o vento, dá para surpreendê-lo; a favor, ele já sabe de você.

## 5. OS LUGARES QUE PUXAM (7)
`elementos.puxa(E, lid)` → essência ou None. Lê, nesta ordem: `lugar.regra['essencia']` (13), `ONDE_PUXA` (**arquivo do Mestre**: quais são é coisa de descobrir), a nódoa (seção 8). Vale **no lugar do puxão do habitat**, mesmo que o habitat engula aquela essência; o jeito do habitat fica.
```python
PUXA = {   # sinal: o que se nota sem saber · ensina: o feitiço que se aprende ali · contra: o que o lugar estraga
'som':     dict(sinal='três notas, sem igreja que as toque', ensina='sino-de-guerra', contra='`calado` ali dura 1 turno a menos'),
'vento':   dict(sinal='a tocha se deita para o mesmo lado, onde quer que se entre', ensina='rédea-do-vento', contra='peso é engolido: `pesado` ali não pega'),
'sangue':  dict(sinal='água vermelha, e gosto de ferro no ar', ensina='ferida-trocada', contra='cura de feitiço ali estanca, e não fecha ferida'),
'água':    dict(sinal='o ribeiro faz curva para passar perto de quem chora', ensina='enxurrada', contra='fogo ali custa 1 de Mana a mais'),
'vida':    dict(sinal='toco cortado no outono, com folha na primavera', ensina='enquanto-eu-rezar', contra='podridão é engolida'),
'espinho': dict(sinal='uma roseira que ninguém rega, e ninguém poda duas vezes', ensina='carrapicho', contra='quem salta ali sai com espinho (2% do PV)'),
'sal':     dict(sinal='carne que não estraga nem no balcão', ensina='risco-de-sal', contra='poção e pedra de feitiço feitas ali valem uma categoria a menos naquele dia'),
}
```
- **Ensina.** Estudar ali o feitiço de `ensina`, tendo a tradição e a mão, dispensa mestre e escrito: `estudar K lugar`, os blocos de sempre e mais metade, metade deles **à noite**. Quem estudou assim fica com o sotaque do lugar: aquele feitiço é sempre hora boa ali, e hora má no lugar que puxa a oposta.
- **Bebe.** Feitiço de grau 3+ da essência do lugar, lançado ali, **não deixa resto em ninguém** (seção 8): o chão o leva. Magia forte de graça. Mas ele conta.
- **Responde.** Na terceira vez em 28 dias, seja de quem for (jogador, bando, tropa, bicho), **o lugar acorda**: por 7 dias acontece ali uma coisa que é só dele, boa e ruim, e o povoado vizinho sente (`ACORDA`, arquivo do Mestre). Antes da terceira, a tela avisa. Há quem acorde um lugar de propósito.
- **Guarda.** Um livro só por lugar: `mundo.oculto['elementos/LID'] = dict(n=[dias], acordado=dia|None, fam={familia:[n, dia]})`. Quem escreve é `elementos.marca(E, lid, ess, grau, dia)`, aberta à 13.
- **O mundo usa.** Mago com contrato espera no lugar da essência dele, e larga lá o que tem no corpo. Capitão com mago de vento quer a boca do de vento (`politica`, pretexto que a 12 lê). O povoado vizinho não quer mago no seu lugar: a segunda visita com feitiço forte em 28 dias já traz alguém para perguntar.

## 6. CORTAR A PALAVRA (duas ordens, para todo mundo que sabe um feitiço de grau 1 ou mais)
| ordem | regra |
|---|---|
| `cortar NOME` | 1 ação. NOME canaliza um feitiço longo, à vista, até 8 casas. Corta já |
| `espreitar NOME` | 1 ação. Até o começo do seu próximo turno, o primeiro feitiço que NOME começar (curto, encanto da mão, ou a primeira sílaba do longo) leva um corte. Não lançou: foi-se a ação. A mesa mostra a todos "FULANO não tira os olhos da boca de NOME" |

- **A chave.** Só se corta o que se conhece: um feitiço que você sabe, ou um cuja essência é a OPOSTA da de um que você sabe. Quem tem `cura` (vida) corta cura e `ferrugem`; quem tem `amparo` (elo) corta `desfazer`, `nó` e `hora-surda`; quem tem `prender` (espinho) corta todo salto: a chave do ladrão é a prisão. Truque não abre nada. `seta`, `juízo` e `espinho` só os corta quem os sabe, e não servem de chave para mais nada. Sem chave a ordem é recusada antes de gastar: "você não conhece essa palavra".
- **O preço.** Mana = grau do feitiço cortado + 1, paga ao rolar (em `espreitar`, só se ele lançar). Sem Mana não corta; corte não se força.
- **A conta.** `2d20 (que explodem) + vontade_b + mão da tradição da chave + 4 se sabe o próprio feitiço + 3 × (categoria do seu foco − a do dele, de −1 a +1)` contra `22 + 3 × grau + mão dele + 4 por corte já tentado contra ele nesta luta` (ele aprende o seu tempo). A medir: mão 4 contra mão 4, sabendo o feitiço, grau 1 perto de 75%, grau 3 perto de 50%; mão 0 contra mão 4, grau 1 perto de 60%.
- **Deu:** o feitiço não acontece. Longo em curso: `magia.perde`, e a Mana dele se foi. Curto e primeira sílaba: a ação vai, a Mana fica (a regra do ponto `luta.vai_lancar`). **Falhou por 8 ou mais:** você engasga: `calado` 1.
- **Trava:** um corte por pessoa por rodada; contra chefe, o segundo que der certo na luta só atrasa um turno.
- **Resposta:** lançar um barato antes do caro; sair da vista; porta ou parede no caminho; foco de silêncio e runa posta em peça (4), que não têm palavra a cortar; ferir quem espreita (perdeu 8% do PV, baixou os olhos).
- **O outro lado:** mago, curandeiro e bruxa espreitam quem já mostrou o feitiço que eles conhecem, se têm a Mana e ninguém colado; o bando manda o mago olhar o curandeiro antes de bater. Dois clérigos calados, um de olho no outro, é cena que passa a existir.

## 7. OS 27 FEITIÇOS (`NOVOS_EL`)
Grau 3 e 4 são longos: gastam o turno, saem no começo do seguinte, e quem apanha testa a concentração, como hoje. "Firmeza" é o teste de hoje. `onde`: L luta, F fora, LF os dois. `rob` = quando o robô lança; `mede` = o que a prova compara, em pontos. Todo salto pergunta antes `reacoes.pode_saltar(S,f)`. O pacto cobra a dívida de hoje.
```python
NOVOS_EL = {}
_n = lambda k, *a: NOVOS_EL.__setitem__(k, dict(zip(('nome','trad','grau','mana','ess','onde','alc','dur','regra','defeito','resposta','quer','rob','mede'), a), tipo='var', var=True))
# ==== ARCANO (8)
_n('chama-mão', 'Chama-Mão', 'arcano', 1, 2, 'passagem', 'LF', 6, 0, '1 ação: coisa solta, à vista, que você carregaria numa mão, vem à sua mão ou vai à de um aliado: arma caída, frasco, tocha, a chave na mesa. No cinto de alguém: Agilidade dele contra a sua Conjuração. FORA: 1 lance, uma coisa que se vê pela janela: é furto (`sombra.furta`), e testemunha é quem viu a coisa voar',
   'a coisa vem como está: lâmina fere quem chama (Destreza contra 20, ou 3% do PV); prata não vem (metal cunhado é do reino)', 'fechar a mão; corda no cabo; pisar em cima (1 ação)', 'ladrão; ferreiro de uma mão só; carcereiro, para ter medo', 'desarmado e com a arma no chão: chama antes de correr', 'com desarme no campo +6; sem, 0')
_n('mão-de-chumbo', 'Mão de Chumbo', 'arcano', 2, 4, 'peso', 'L', 6, 2, 'põe `pesado` (o estado da 2, inteiro) em UM corpo, inimigo (Firmeza) ou amigo (aceita). No inimigo: voador desce, golpe custa fôlego, não salta. No amigo que bate de perto: +15%, e nada o empurra nem derruba',
   'o amigo também paga 1 de fôlego por golpe; e o inimigo pesado bate mais forte de perto', 'vento o solta; `soltar`; não ficar colado nele', 'caçador de grifo; capataz de mina', 'há voador a até 6, ou aliado de impacto colado em inimigo', 'voador +12; amigo de malho +8; outros +5')
_n('contra-palavra', 'Contra-Palavra', 'arcano', 2, 4, 'vazio', 'L', 8, 2, 'espreita NOME com a chave de tudo: corta qualquer feitiço, mesmo que você nunca o tenha ouvido, e a espera dura 2 rodadas em vez de 1. Os 4 de Mana já são o preço do corte',
   'enquanto espera você não lança nada, e quem recebe magia sua (escudo, bênção em curso) a perde na hora', 'esperar as 2 rodadas; ferir quem espera; ferro', 'guarda-costas de nobre; quem prende mago', 'mago contra quem canaliza ou já lançou grau 2 ou mais', 'contra mago +8; contra ferro, negativo')
_n('rédea-do-vento', 'Rédea do Vento', 'arcano', 3, 6, 'vento', 'L', 0, 4, 'o vento sopra para o lado que ele diz (muda uma vez, sem ação). Contra o vento: andar custa 1 casa, tiro perde 3 e 2 casas de alcance; a favor, o tiro ganha 2 casas. Casa acesa, névoa e pólen obedecem',
   'apaga tocha e candeia dos dois lados; o faro passa a trabalhar para quem está a favor', 'outro mago de vento puxa a rédea (disputa de Conjuração); parede; colar no mago', 'capitão de arqueiros; armador das Marés', 'o outro lado tem 2 arcos ou mais, ou há fogo ou pólen no chão do lado errado', 'contra 2 arqueiros +15; sem arco nem fogo +2')
_n('hora-emprestada', 'Hora Emprestada', 'arcano', 3, 6, 'tempo', 'L', 4, 0, 'um aliado de pé faz agora um turno inteiro. O próximo turno dele não vem: fica parado, sem reação. Uma vez por luta por pessoa; nunca em si mesmo',
   'a hora é dele, e se paga. Acabou a luta antes? Paga em cansaço (+3) e acorda um bloco mais tarde no outro dia', 'aguentar o turno dobrado e bater em quem está parado', 'duelista com dívida; parteira', 'o aliado mais forte derruba alguém com um turno, ou está colado no mago inimigo', 'par +10; sozinho não se lança')
_n('dobra', 'Dobra', 'arcano', 3, 6, 'passagem', 'L', 10, 3, 'duas casas à vista, até 10 uma da outra, viram a mesma. Quem entra numa sai na outra: os seus, os deles, bicho, flecha e gente empurrada. Entrar gasta o passo, não a ação, uma vez por pessoa por rodada. Haste alcança por ela',
   'é porta para os dois lados, e fica aberta até vencer', 'pôr alguém forte em cima de uma das casas; `raiz-mestra`; empurrar VOCÊ por ela', 'capitão que tem uma ponte a tomar', 'bando com brutamontes: dobra a casa dele até a de quem está atrás. Nunca a abre ao lado do próprio mago', 'três contra três +9')
_n('trovoada', 'Trovoada', 'arcano', 4, 8, 'raio', 'L', 0, 3, 'a céu aberto. No fim de cada uma das 3 rodadas o raio cai em quem tem MAIS METAL no corpo, de qualquer lado: 2d10, e tira 1 ação. Conta: placa 3, malha 2, malho 2, escudo de ferro 1, outra arma de metal 1. Empate: o mais alto. Escolhe-se de novo a cada rodada',
   'o ferreiro armado do seu lado costuma ser o alvo', 'largar ferro (1 ação larga arma ou escudo); fincar lança ou malho no chão (1 ação): vale 7, e o raio cai nele, ferindo só quem está na casa; entrar debaixo de teto', 'xamã de guerra; a Bancada de Grundar, que quer proibi-lo', 'o mais metálico em pé é inimigo por 2 pontos ou mais', 'contra placa +20; com o alvo do próprio lado, negativo')
_n('hora-surda', 'Hora Surda', 'arcano', 4, 8, 'vazio', 'LF', 0, 3, 'LUTA: 3 rodadas, o campo inteiro sem magia, para TODOS: não se lança, e feitiço em curso, encanto, núcleo, essência de peça e poção de magia dormem. O aço decide. FORA: 1 bloco, uma casa: disfarce cai, `nó-na-língua` afrouxa, ninguém escuta nem vê de longe, runa e feitiço de pé dormem, e acordam depois',
   'o seu lado perde o mesmo; ferida fechada por magia nesta luta reabre pela metade', 'esperar atrás de escudo; sair do campo; ter mais ferro do que você', 'conselho que vai assinar trégua; juiz; exército sem mago', 'só se o lado dele tem menos Mana e mais ferro que o outro', 'bando de ferro contra bando de Mana +11; mago contra mago 0 a +3')
# ==== FÉ (5)
_n('risco-de-sal', 'Risco de Sal', 'fé', 1, 2, 'sal', 'L', 2, 3, 'risca uma casa. Morto que anda, espectro, chamado e coisa sem corpo não a cruzam nem batem através; se já está nela, leva o toque de sal (voz) e sai',
   'gasta 1 de sal da carga; cura de feitiço dentro do risco rende metade; os vivos passam', 'gente de carne pisa e apaga (1 ação); água; esperar', 'coveiro; vila com cemitério cheio', 'há morto ou imaterial a até 3, e alguém ferido atrás', 'contra mortos +15; contra gente 0')
_n('mão-limpa', 'Mão Limpa', 'fé', 1, 2, 'sal', 'F', 1, 0, '1 lance e 1 de sal. Tira 1 de resto do corpo de quem estende a mão. O sal fica preto e guarda o que saiu: é um bem, `sal preto`, 1 por resto. Uma vez por dia em cada pessoa',
   'o sal preto tem de ser enterrado longe de poço e horta, ou batido (8.3). Esquecido na carga 7 dias, volta para quem o carrega', 'não estender a mão; jogar o sal no poço de alguém é crime', 'todo mago velho; sacerdote sem freguês', None, 'mundo')
_n('sino-de-guerra', 'Sino de Guerra', 'fé', 3, 6, 'som', 'L', 3, 3, 'tudo o que é duro a até 3 casas trinca: placa, escudo, carapaça, osso, gelo (menos 1/3 da proteção por 3 rodadas); quem lança perde o feitiço; medo e confusão saem dos seus',
   'a sua placa também trinca, e a do seu amigo; ouve-se a uma légua (alarme +2; a guarda vem)', 'pano e couro não sentem; silêncio; estar a 4', 'capelão de tropa; quem sitia', '2 ou mais duros do outro lado e nenhum do seu a até 3, ou alguém canalizando', 'contra placa e osso +18; contra couro +3')
_n('enquanto-eu-rezar', 'Enquanto Eu Rezar', 'fé', 4, 8, 'vida', 'L', 3, 9, 'ajoelha. Enquanto não se levanta nem é interrompido, nenhum aliado a até 3 casas cai: o golpe que o derrubaria o deixa com 1 de PV. Cada um assim salvo custa a quem reza 10% do PV máximo; e 2 de Mana por rodada',
   'quem reza não anda, não se defende (−4) e não reza por si; salvou duas vezes, o corpo cobra depois: ferida grave', 'chegar a quem reza: golpe que fere testa a concentração (32); empurrar os outros para longe dele', 'rei que vai à guerra; mãe', 'dois aliados abaixo de 30% e nenhum inimigo a 2 casas de quem reza', '+20 com quem o guarde; +4 sozinho no meio')
_n('volta-para-casa', 'Volta para Casa', 'fé', 4, 8, 'passagem', 'L', 0, 0, 'ao sair, todos os seus vivos no campo, de pé ou caídos, estão no santuário onde você fez o voto. A luta acaba como fuga. Uma vez por estação',
   'fica no chão tudo o que não estava vestido nem na mão: carga, saque, corpo de amigo. Santuário a mais de 10 dias: chegam nus, e o que vestiam fica no campo, com dono a achar. O santuário cobra uma obra', 'cortar a palavra; `ancorado` em um só, e esse fica para trás', 'mãe de soldado', 'sacerdote de mão 4 com metade dos seus no chão', 'não é vitória: mede vidas salvas')
# ==== VERDE (7)
_n('enxurrada', 'Enxurrada', 'verde', 2, 5, 'água', 'L', 5, 0, 'linha de 5 casas a partir dele: 1d6, `encharcado` 3, empurra 2; apaga fogo de chão e de corpo. Pega tudo na linha, amigo também',
   'onde não há água por perto custa 2 de Mana a mais; em rua, entra nas casas (a conta vem)', '`segurar`, ancorado, pesado; estar atrás de parede; o raio depois serve aos dois', 'moleiro sem rio; quem quer derrubar gente da ponte', 'inimigo com `vao`, brasa ou outro inimigo atrás; ou aliado em chamas', '+9; com beira atrás +16')
_n('carrapicho', 'Carrapicho', 'verde', 2, 4, 'espinho', 'LF', 6, 3, 'gruda num corpo (Firmeza): 3 rodadas `ancorado` sem limite de casas (não salta, não some, mas anda) e 2% do PV por casa que anda por querer. **Se ele foge com o carrapicho, fica nele 3 dias:** o rastro não falha, e leva à toca, ao acampamento ou à porta de quem o mandou',
   'para seguir é preciso deixá-lo ir; e ele, solto, avisa os outros', 'arrancar: 1 ação e 4% do PV; fogo o queima; trocar de roupa ou banhar-se depois; quem o acha pode pô-lo num cachorro', 'caçador de recompensa; pai de filha levada', 'há quem salte ou suma, ou alguém prestes a fugir', '+6; o resto é no mundo')
_n('raiz-mestra', 'Raiz-Mestra', 'verde', 2, 5, 'espinho', 'LF', 6, 4, 'LUTA: escolhe uma casa; dela até 2 para cada lado, ninguém salta para dentro, para fora nem some, de lado nenhum (`elementos.fechado`). FORA: 1 bloco, prende uma casa ou uma porta por 7 dias: porta de mago não abre ali',
   'o seu lado também não sai: sair andando dali custa 1 ação a mais. Na casa, a raiz levanta o piso: 6 de prata de conserto ao dono', 'fogo na raiz (1 ação); lutar fora das casas presas', 'dono de cofre; pai de moça roubada', 'quem tem bicho ou lança do lado dele, contra quem já saltou uma vez', 'contra quem salta +5; contra ferro 0')
_n('parede-de-terra', 'Parede de Terra', 'verde', 3, 6, 'terra', 'LF', 5, 0, 'ergue o chão numa casa vazia: barra passo, tiro e feitiço mirado dos dois lados, e bebe raio. Aguenta 6 golpes (impacto vale 2). **Fica:** na estrada, 28 dias ou até alguém cavar (4 blocos); na masmorra, a passagem fecha',
   'a cobertura é dos dois; em campo aberto contorna-se por 1 ação; ali nada nasce por um ano', 'enxurrada a derruba em 2; cavador passa por baixo; esperar do outro lado', 'mestre de obras; quem foge com criança', 'aliado abaixo de 30% com inimigo de longe, ou 2 a mais do outro lado em corredor', 'corredor +15; campo +5')
_n('sopro-do-cogumelo', 'Sopro do Cogumelo', 'verde', 3, 6, 'veneno', 'L', 6, 3, 'nuvem na casa e nas coladas; anda 1 casa por rodada com o vento, e sem vento fica. Cada rodada dentro é uma dose: 1, envenenado; 2, `lento` 2; 3, dorme (o `sono` de hoje). Não escolhe lado',
   'o vento vira, e é você; lançado perto de casa, criança e bicho também passam ali', 'pano molhado na cara (1 ação: come a próxima dose); sair; chuva; fogo a estoura (a reação da 2, em todos dentro)', 'mineiro com rato; quem quer uma casa dormindo', '2 inimigos parados e nenhum dos seus a favor do vento', '+12; com vento contra, negativo')
_n('caminho-de-raiz', 'Caminho de Raiz', 'verde', 3, 6, 'passagem', 'F', 0, 0, 'ao entardecer, num ermo com mata, até 6 pessoas entram num tronco e saem na alvorada noutro ermo com mata a até 2 estradas, sem encontro. Bicho de carga não entra',
   'não se dorme; a fartura dos dois ermos cai 5% por 28 dias; quem leva machado ou madeira cortada sai um ermo antes, sozinho', 'queimar o tronco de saída (ficam presos até a noite seguinte); ermo com fartura abaixo de 30% não abre', 'caçador furtivo; família em fuga; druida que não quer guerra na estrada', None, 'mundo')
_n('ferrugem', 'Ferrugem', 'verde', 4, 8, 'podridão', 'L', 5, 0, '3 casas: metal, couro e corda apodrecem. Até o fim da luta armadura e escudo valem metade e arma tira 20% a menos, dos dois lados. Depois, cada peça comum perde metade da durabilidade; Rara ou melhor, um quarto',
   'o espólio fica imprestável, e a sua chapa também estava ali; nenhum ferreiro perdoa quem o viu lançar', 'sal na peça (1 de sal, 1 bloco, 28 dias); osso, pedra, prata e ouro não sentem; mão nua', 'camponês com senhor de armadura; quem perde a guerra', '3 ou mais de malha ou placa do outro lado e 1 ou nenhum do seu', 'contra tropa armada +20; contra bicho 0')
# ==== PACTO (7)
_n('aposta', 'Aposta Falada', 'pacto', 2, 4, 'sorte', 'L', 6, 1, 'diz de alguém, amigo ou inimigo, "acerta" ou "erra", sobre o próximo golpe dele. Deu o que disse: o amigo que acertou bate +50% (`luta.pilha`); o inimigo que errou fica `aberto` até o turno dele. Não há Firmeza',
   'deu o contrário, e é o mesmo contra você: o amigo que errou fica aberto, o inimigo que acertou bate +50%. A segunda na mesma luta paga metade', 'não bater: a aposta morre, e a Mana se foi; `segurar` muda a conta', 'jogador; quem deve', 'a chance do golpe passa de 70% ou fica abaixo de 30%', '+7 para quem sabe ler a chance; −3 às cegas')
_n('sombra-a-sombra', 'De Sombra a Sombra', 'pacto', 2, 4, 'passagem', 'LF', 12, 0, '1 ação, sem golpe livre: de uma casa escura para outra, inclusive às costas de alguém que está no escuro (o primeiro golpe dali não se apara). Escuro = noite, caverna, `escuro` no tempo. FORA, à noite: entra em casa com um cômodo escuro (Furtividade como sempre)',
   'onde há luz não há caminho; e a cada uso alguém que gosta dele não o reconhece por 1 dia', 'tocha na casa (1 ação); `luz`; dormir de luz acesa: 1 tocha por noite, e o sono vale menos', 'amante; assassino; prisioneiro', 'bruxa e assassino, só no escuro; o alvo é quem está sem tocha', 'no escuro +5; com luz 0')
_n('nó-na-língua', 'Nó na Língua', 'pacto', 2, 5, 'silêncio', 'F', 1, 28, '1 bloco e um fio do cabelo dela. A pessoa não consegue contar UMA coisa, dita em até 60 letras, por 28 dias: nem fala, nem escreve, nem aponta. Firmeza dela contra a sua Conjuração, se não aceitou',
   'ela sabe que há um nó, e de quem era a mão: −3 na memória, e farpa se não aceitou. Todo mundo vê a pessoa engasgar numa pergunta', 'perguntar outra coisa e ler o engasgo; `hora-surda`; `desfazer`', 'casa rica com criado antigo; o próprio criado, que quer poder jurar que não disse', None, 'mundo')
_n('moeda-quente', 'Moeda Quente', 'pacto', 2, 4, 'elo', 'F', 1, 0, '1 a 3 do seu resto vão para dentro de uma coisa pequena (moeda, pão, prego). Quem a ACEITA da sua mão, por querer, fica com o resto. Não vale jogada, posta no bolso nem trocada por serviço: tem de ser dada',
   'quem deu sonha com quem levou, até ele se livrar; descoberto, é crime de peçonha e −20 de memória. Criança e bicho não contam: volta para você dobrado', 'pegar com pano ou tenaz (o ferreiro pega tudo com tenaz); devolver no mesmo dia, dizendo "isto é seu": volta para ele', 'mago cheio, com vergonha', None, 'mundo')
_n('ferida-trocada', 'Ferida Trocada', 'pacto', 3, 6, 'sangue', 'LF', 4, 0, 'dois corpos que sangram, quaisquer dois, trocam entre si os filetes e as feridas abertas. O PV fica onde está. Quem não quer testa Firmeza',
   'os dois têm de sangrar: às vezes é preciso cortar o seu amigo primeiro (1 ação, 3% do PV); a marca da ferida vai junto, e a pessoa acorda com a cicatriz de outro', 'estancar antes; não ter sangue; chefe troca só filete', 'cirurgião sem escrúpulo; mãe de soldado', 'aliado com ferida grave e inimigo com ferida leve, a até 4', '+12 com ferida grave no par; 0 sem')
_n('prato-alheio', 'Prato Alheio', 'pacto', 3, 6, 'fome', 'L', 4, 3, 'por 3 rodadas, toda cura, poção, comida e fôlego recuperado a até 4 casas, de amigo ou de inimigo, vai para quem lançou, e não para quem era. Enche até o PV máximo e o teto de cura do dia; o que sobra se perde',
   'os seus também passam fome; no dia seguinte ele acorda com fome 3', '**beber veneno, com ele olhando: vai para ele também**; não curar; curar de longe', 'usurário; tísico rico', 'o outro lado tem quem cure ou beba, e o seu não', 'contra quem cura +15; sem cura 0')
_n('voz-de-dentro', 'Voz de Dentro', 'pacto', 4, 8, 'mente', 'L', 5, 0, 'escolhe um e diz POR QUE ele luta (o motivo da 11, ou o desejo da 14). Certo: ele muda de lado até o fim, sem Firmeza. Errado: `confuso` 2 em quem lançou. Bicho, morto e quem não entende a língua: não vale',
   'quem ouviu lembra para sempre: solto, vira desafeto ou devoto (a 14 decide), nunca indiferente; o chefe só hesita: perde 1 turno', '**o companheiro cujo segredo ou desejo o líder já conhece não ouve nada** ("ele já me disse"); `calado` não o impede, surdo sim; derrubar o bruxo antes de acabar', 'embaixador; inquisidor; todo rei proíbe', 'só se o bando estudou o jogador: usa `alma.alavanca` do companheiro menos conhecido', 'com o motivo certo +20; no chute −4')
```
**Quem se parece, e no que não é igual.** `carrapicho` gruda em um corpo e o segue; `raiz-mestra` prende um lugar. `rédea-do-vento` desvia o tiro; `dobra` muda onde ele nasce. `hora-surda` pega o campo inteiro e os dois lados; o vazio do foco (6) são 3 casas em volta de quem o abriu. `enxurrada` encharca e tira do lugar; `aguaceiro` só molha, e a todos.
Contas de grau 1 por tradição (teto 16): arcano 11, verde 10, fé 7, pacto 7.
**Como entram no motor.** `elementos.registra(E)`, ao lado de `tempero.registra` no carregar: só no mundo com o marco (ou no banco com `var=True`) põe os 27 em `T.FEITICOS`, `TM.FEITICOS` e `agora.FEITICO_FAZ`, e os tira ao abrir um mundo sem ele. Assim FE1 a FE4, a lição do berço, `mare.lista` e `estresse` do mundo velho não mudam. `leva_magia.achado` pula `var=True` (o escrito deles tem lugar certo). Um ramo `'var'` em `resolve`, `_alvo_robo`, `a_toa`, `_confere_feitico` e `agora._em_quem` chama `elementos.solta(S,f,k,alvo,casa)`; os `F` vão à `magia_cena.FAZ`. O robô os lança por `luta.decide`, sem tocar `ORDEM_ROBO`.

## 8. O RESTO: o preço da magia forte
**8.1 Quanto fica.** Feitiço de grau 3: 1. Grau 4: 2. Grau 5: 4. Forçado ou no osso: +1. Corte certo em grau 3+: 1 para quem cortou. Porta de mago aberta: 1 para quem abre. Encanto de grau 2+ gravado: 1. Grau 1 e 2, truque, poção e runa não deixam nada: quem só cura ou remenda nunca vê isto no próprio corpo.
**Onde.** Até 1 bloco depois da luta, `elementos.py resto corpo|chao|ferro [com=IID]`. Sem resposta, corpo. No lugar que puxa a mesma essência, o chão bebe na hora (seção 5). Guarda-se `marca.resto = {essência: n}`, `marca.resto_dia`.
- **No corpo** cabem `2 + mão da tradição ÷ 2`. Sai 1 a cada 7 dias sem lançar grau 2 ou mais. **Opostas no mesmo corpo se comem**: 1 de fogo e 1 de gelo somem juntos e custam 5% do PV. Dois magos de essência oposta que não se suportam precisam um do outro: de mãos dadas uma noite, um passa 1 ao outro.
- **No chão**, some do corpo e vira problema do lugar (a nódoa). **No ferro**, vai para um `vaso-de-resto` ou `prego-cego` vazio, e o ferreiro o bate.
```python
RESTO_CORPO = {  # família: (sinal, com 1 · CHEIO, na conta exata: ganha · perde · TRANSBORDA, passou da conta: a noite em que acontece)
 'céu':   ('o cabelo levanta perto de ferro', 'sabe o céu de amanhã sem errar', 'não se esconde (−8), e o primeiro tiro da luta o escolhe', 'temporal de 3 dias sobre a casa onde ele dorme; a estrada vira lama'),
 'fundo': ('a cadeira geme quando ele senta', 'não é empurrado nem derrubado', 'anda 1 casa a menos, e cavalo nenhum o leva', 'a estrada mais perto cede: 3 dias fechada, e alguém estava nela'),
 'brasa': ('a neve não assenta na capa', 'não sente frio, e a ferida leva 2/3 do prazo', 'come por dois, e a febre é mentira: ninguém sabe quando adoece de verdade', 'fogo na casa onde dorme; quem dorme junto acorda com fumaça'),
 'brejo': ('flor murcha na mão dele', '+6 contra doença e veneno', 'comida na carga dele estraga em 2 dias; −2 em toda fala de perto', 'quem está sob o mesmo teto adoece 3 dias'),
 'véu':   ('esquecem de pôr o prato dele', '+6 para passar sem ser visto', 'esquecem também o que lhe prometeram: 1 em 4 encomendas e recados se perde', 'some, e acorda no povoado vizinho sem a carga'),
 'fado':  ('responde antes da pergunta', 'de manhã sabe se há encontro na estrada de hoje', 'o sono vale metade', 'a página mais nova do caderno volta a "?", e ele não sabe qual era'),
}
NODOA = {   # 3 restos da mesma família largados no mesmo chão em 28 dias abrem uma NÓDOA, por 28 dias: (sinal · o que muda ali · quem vem · como se fecha antes)
 'céu':   ('ovelha com o pelo em pé, e estalo no portão de ferro', 'temporal cai ali em dobro, e raio busca metal', 'ave grande e fera de raio', 'haste de ferro alta, aterrada: 4 de metal comum, e ela fica quente'),
 'fundo': ('carro atola em chão seco', 'viagem por ali leva 1 bloco a mais; na luta ninguém corre', 'golem e bicho de toca', 'passar com tropa ou gado: pisar 200 vezes'),
 'brasa': ('grama que não gela', 'fogo aceso ali não obedece: 1 em 6 pega na casa; a horta dá em dobro', 'bicho de fogo; o apaga-lume', 'deixar queimar de vez, com todo mundo olhando'),
 'brejo': ('leite azeda no balde', '1 em 20 por semana, um doente; cogumelo e erva de cat 2 nascem', 'praga e serpe', 'cal e sal: 6 unidades'),
 'véu':   ('cachorro late para o canto vazio', 'quem dorme ali perde uma lembrança pequena; crime ali não tem testemunha', 'espectro; a raposa-de-duas-tocas', 'acender luz três noites seguidas, com alguém acordado'),
 'fado':  ('galo canta na hora errada', 'o dado mais alto e o mais baixo de cada luta ali trocam de dono', 'quem lê sorte, e quem foge dela', 'contar ali, em voz alta, uma verdade que custe'),
}
```
**8.2 A nódoa** puxa (1,15, no lugar do habitat) as quatro essências da família, e o feitiço delas ali deixa +1 de resto: força que chama mais ferida. Lugar que puxa não faz nódoa da própria família: o que se larga ali conta para acordá-lo. `elementos.py fecha LID`. O povo que sabe quem a abriu cobra dele (memória do lugar, 14). O morto larga o resto dele onde caiu.
**O mundo.** Toda semana, `sorte_fixa(E,'variedade|resto|PID')` para quem sabe grau 3+ e não é da casa do jogador: 0 (2 em 3) ou 1. Quem fica cheio procura saída: compra vaso, larga no chão da aldeia (1 em 4), ou dá uma moeda quente. No máximo uma cena dessas por 28 dias.
**8.3 BATER O RESTO** (`elementos.py bate PESSOA|vaso|sal`): 1 bloco pesado na bigorna, mão de forja 2 ou mais. `teste.rola` de Vontade, `mais = 2 × mão da forja`, contra `24 + 2 × restos na bigorna` (até 6; a medir: 80% com 2 na mão 4, 50% com 6). Deu: o resto morre em faísca, e a faísca tem a cor da essência (abre a página `ess/`). Falhou: metade morre, metade entra no ferreiro. **A pessoa põe a mão na bigorna, e o malho desce ao lado dos dedos.** O preço sai da bolsa dela: 12 por resto, ou uma aula com metade do prazo, ou uma página. Recusar também é resposta: ela sai cheia, e vai largar em algum lugar. O resto batido durante uma obra puxa a essência dele no sorteio dela (peso ×2, uma vez, `obra.pesos`), e a peça guarda na história o sinal da família.

## 9. O QUE SE FORJA (6)
```python
FORJA_EL = {   # entram na tabela de obras da 4 (tipo `outro`); a essência vem da matéria, sem sorteio. `mat` pelo nome da área 1
'prego-cego':     dict(nome='Prego Cego', cat=2, ess='vazio', mat={'ferro-cego':1}, rende=3, regra='`prego em NOME` (1 ação): a até 6 casas, espreita como na seção 6 SEM saber magia, sem Mana e sem chave: o primeiro feitiço dele, até grau 3, entra no prego (sem dado). Cheio, serve a duas coisas: atirado, `reacoes.toca` daquela essência; ou na brasa, puxa a essência da obra seguinte (peso x1,5, um por obra)',
   defeito='um por pessoa por luta (a mão formiga). Prego cheio na bolsa com outro prego: os dois vazam, 2 de resto no dono', resposta='lançar um truque para gastar o prego; grau 4 o estoura, e o feitiço sai com metade', quer='guarda, contrabandista, marido de maga'),
'vaso-de-resto':  dict(nome='Vaso de Resto', cat=2, ess=None, mat={'metal:1':4}, rende=1, regra='guarda até 6 de resto, de qualquer essência, menos opostas (racham o vaso). Cheio, vai à bigorna ou à cova', defeito='pesa 5, e à noite faz barulho. Quebrado: larga tudo onde está, como chão', resposta='um martelo', quer='mago velho; e quem compra resto cheio sem dizer para quê'),
'sino-de-soleira':dict(nome='Sino de Soleira', cat=2, ess='som', mat={'ferro-sineiro':2}, rende=1, regra='pendurado numa casa: toca quando alguém chega ali por salto ou porta, ou lança grau 1+ lá dentro. Acorda todos: não há surpresa nem furto calado', defeito='não distingue: a cura da meia-noite acorda a rua, e o vizinho conta os toques', resposta='pano no badalo; entrar andando', quer='tesoureiro, abadessa, dono de estalagem'),
'estaca':         dict(nome='Estaca de Âncora', cat=2, ess='espinho', mat={'ferro-ouriço':2}, rende=4, regra='pede as 4, uma por canto: nada salta para dentro nem para fora daquela casa, porta de mago não abre, coisa não voa (`chama-mão`). Na luta ali, a casa inteira é `elementos.fechado`', defeito='nada passa fácil ali: parto e doença demoram mais um dia. Quem salta contra ela cai na soleira, de cara para a porta', resposta='arrancar UMA (1 bloco, faz barulho)', quer='cofre, cadeia, quem tem filha e quem tem inimigo que salta'),
'mordaça-ferro':  dict(nome='Mordaça de Ferro', cat=2, ess='silêncio', mat={'chumbo-mudo':1}, rende=1, regra='posta em preso: não lança nada de palavra, não chama, come com ajuda. Tirá-la pede chave ou 1 bloco de lima', defeito='todo mago que vir você vender uma lembra (−4 de memória); em Orvália é ferramenta da coroa, e a oficina entra no livro', resposta='feitiço sem palavra; alguém com lima', quer='carcereiro; e a família do preso, para saber quem a fez'),
'soleira-gêmea':  dict(nome='Soleira Gêmea', cat=4, ess='passagem', mat={'ferro-da-outra-margem':2}, rende=2, regra='uma obra em duas oficinas (o trato da 1). Duas soleiras, duas portas: quem pisa numa sai na outra, sem mago. Uma pessoa por vez, uma ida e uma volta por dia, com peso igual pousado na outra. Chumbada na pedra, não se muda', defeito='não tem tranca: quem tomar a outra casa entra na sua', resposta='arrancar a pedra; `raiz-mestra` ou estacas; pôr a cama longe dela', quer='irmãos separados; dois castelos; a guerra (12)'),
}
```
`ferro-cego` e `chumbo-mudo` são de cat 3 na área 1: a obra gasta matéria acima da categoria dela, de propósito (é cara, e some no uso).

## 10. A PORTA É UMA BALANÇA (teleporte no mundo)
A `porta-da-torre` de hoje continua na mesa: uma marca num povoado, uma vez por semana, até 3 pessoas. O que se acrescenta, em `elementos.balanca(E, de, para, peso)`, chamada também pelo Passo da Outra Margem (13), pelo foco de passagem na lei (6) e pela soleira gêmea:
- **Peso.** Pessoa 10, bicho pequeno 5, cão 8, carga 1 por unidade, **pedra de lastro** 15 (bem de cat 1: 3 de pedra ou metal comum; pesa 5 na carga). O que passa pede o mesmo peso pousado na marca. **Com lastro a carga passa**, até 12 unidades por semana. O lastro vai e não volta: é de quem estiver lá.
- **Sem lastro a porta abre assim mesmo**, e leva o contrapeso do que achar lá. No lugar de onde você saiu fica um saco de trigo, um banco, uma ovelha. A tela diz o que ficou; do que não se sabe, "?".
- **Marca** = `elementos.py porta risca LID` (1 bloco, à vista de quem estiver; sai com água e escova). Cada porteiro tem até 2 + mão. Quem acha a marca de outro pode apagá-la, roubar o lastro (quem ia vir, não vem) ou esperar ao lado dela.
- **Aduana.** Marca riscada, lastro pousado, porta aberta, estacas em volta com a marca no meio (só abre por ali): povoado com os quatro tem uma aduana, e alguém a guarda.
- **Porteiro é gente.** No máximo um por capital, chamado por carta: 40 de prata por pessoa, do bolso do jogador, mais o lastro. Recusa quem não sabe dizer o peso. Carteiro e contrabandista usam a mesma porta, e a mercadoria que vem por ela entra no preço da praça (o frete fica abaixo da semana de um ferreiro).
**A lei.** Uso as da 12: `corda` (vazio em Orvália: `hora-surda` e prego cego também), `guia`, `salto` (caução em Quitânia), `selo_falso`. **Belogar não tem lei para isto até alguém dar motivo.** `mundo.oculto['lei_salto'] = [roubos, dia]`: no segundo roubo ou fuga por salto com testemunha, de quem for, a capital chumba estacas no tesouro e na cadeia, e escreve: saltar para dentro de casa alheia é arrombamento, com pena em dobro à noite. Quem forja as estacas é um pedido da coroa, e ele pode ser o ferreiro e a causa. Ainda sem lei em Belogar, mas com fama ruim: `ferrugem`, `trovoada` em povoado e `voz-de-dentro` (o medo de quem viu, 14).

## 11. O SEGUNDO USO DO TRUQUE (6)
Um por truque, por pessoa, por dia, além do uso de hoje. Aprende-se (seção 12); antes, a ficha mostra `segundo uso: ?`. `magia_cena` com `op='outro'`. (`acender`, `aquietar` e `limpar` ficam como são: o que se inventou para eles era só número.)
```python
TRUQUE_OUTRO = {   # truque: (Mana, faz, custa ou estraga, resposta)
 'luz':       (1, 'de noite, na bancada: posta DENTRO da matéria, mostra o defeito dela por um sinal de cor (vale metade do teste da página `mat/`)', 'quem passa vê a oficina acesa, e conta', 'pano na janela, e o lance perde a cor'),
 'benzedura': (2, 'criança com febre dorme a noite inteira; se vive (o corpo decide, como hoje), a mãe nunca esquece (+6)', 'no dia seguinte há três mães na porta. Se morre, foi a sua mão', 'dizer não'),
 'conservar': (2, 'parte de fera chega inteira: 3 dias sem perder grau', 'enquanto dura, a sua comida estraga', 'sal faz o mesmo, e pesa'),
 'remendar':  (3, 'peça QUEBRADA volta à mão por um dia, com durabilidade 1 e sem efeito. À meia-noite morre, e nem a forja a refaz', 'vendê-la assim é fraude: a marca é sua', 'bater nela: um toque basta'),
 'achar':     (2, 'na porta de uma casa: há aqui peça que saiu da minha mão? sim, não, e quantas', 'quem a tem sente a peça esquentar', 'peça calada (5) não responde'),
 'vigiar':    (1, 'fio na porta da oficina por uma noite: alguém entrou, quantos, que altura', 'gato, vento e aprendiz também contam', 'entrar por salto: o fio não vê, o sino de soleira sim'),
}
```

## 12. Como se descobre, e o que mostra "?"
Páginas: `ess/E@CHAO`, `ess/E@CEU`, `lugar/LID` (campo `puxa`), `comb/fei-K` (o feitiço visto), `comb/corte`, `comb/resto`, `comb/porta`, `mat/N`, `hab/K` (segundo uso).
| coisa | sinal, sem página | teste | pessoa | erro |
|---|---|---|---|---|
| chão, céu | o `sinal`, a quem tem Percepção ou Sabedoria 30+: `fogo aqui: ?` | `elementos.py prova LUGAR` (1 bloco, 1 de Mana ou uma pedra de feitiço): puxa, engole ou nada, para a essência usada | caçador sabe o gás e a folhada; mineiro, o ar e o eco; barqueiro, o vento; coveiro, o que está embaixo; pastor, a pedra solta (favor pequeno, ou laço 20) | a primeira vez que age, a tela diz a regra inteira e a página abre, mesmo contra ele |
| lugar que puxa | a coluna `sinal` de PUXA; só entra no mapa quando a página abre | a prova; ou uma têmpera ali, que pega sabor | quem mora ao lado | abusar dele, e ele acordar |
| feitiço novo | nome e efeito de quem o usou; defeito e resposta "?" | aprendê-lo | grau 1 e 2: gente que o sabe. Grau 3 e 4: um escrito num fundo, o lugar que puxa, ou quem tem vergonha de o saber (`QUEM_SABE`) | responder certo abre a resposta |
| cortar | "a voz dele falhou, e ele olhou para o outro lado do campo" | tentar: a ordem aparece a quem tem a chave, com a chance em `?` até o primeiro corte visto | uma maga que corta por gosto; clérigo de mão 3 | engasgar uma vez abre a página |
| resto | o `sinal` da família, em gente, sem nome; `Resto: ?` | 7 dias perto da pessoa, ou bater o primeiro | quem o tem há anos | ficar cheio sem saber o que é |
| moeda quente | "a moeda está morna, e ninguém lhe devia nada" | tenaz | bruxa que não gosta de falar disso | aceitar |
| nódoa | a primeira coluna de NODOA, na `noticia.diz` do lugar | dormir ali uma noite | druida; velho do povoado | lançar ali |
| porta | "onde ele estava, há um saco de trigo" | pesar o que ficou | porteiro; carregador de lastro | abrir sem lastro |
| obras | mago para na soleira e dá a volta; lume de magia apaga | encostar no truque `luz` | a encomenda descreve, sem nomear a essência | gastar a matéria em faca, e ela sair muda |
| segundo uso | "a benzedeira fez diferente hoje" | fazer o primeiro uso 5 vezes | quem sabe o truque há mais tempo, por um favor | `remendar` numa quebrada por engano |

**O robô também não sabe.** Só conta com o chão se é dali, se é mago de grau 2+, ou depois que ele agiu nesta luta. A tela nunca nomeia essência que o jogador não abriu.

## 13. Os pontos de `ganchos.py`
| ponto | faz | o mundo |
|---|---|---|
| `luta.cenario`, `luta.abre` | `S['el']`: chão, lugar, céu, vento, estacas; copia motivo e desejo que `voz-de-dentro` lê | mago com contrato já escolheu o lugar |
| `luta.feitico`, `luta.feiticou` | a conta de 2.2 (hora surda: zero) · jeitos do chão (gás, folhada, telhado, eco, ar), roupa | iguais para os dois lados |
| `luta.ordem`, `luta.acao`, `luta.opcoes`, `luta.ato` | `cortar`, `espreitar`, `prego`; tuplas `('el_corta',N)`, `('el_olha',N)`, `('el_prego',N)`; `f['el_olha'] = (N, até, chave)`; opções só a quem tem chave ou prego, até 2 linhas | guarda leva prego contra mago procurado |
| `luta.vai_lancar` | `surdo(S,f)` primeiro; depois a espreita e o prego, na ordem da iniciativa, UM por feitiço; `fechado` para salto | a espreita do inimigo pega o jogador aqui |
| `luta.lancou` | soma o resto em `S['el']['resto'][nome]`; gasta o `el_olha` de quem errou | idem |
| `luta.decide` | os `rob`; na hora surda o mago larga o foco, pega a faca e recua | |
| `luta.turno`, `luta.fecha_rodada` | doses do sopro, turno perdido da hora emprestada · o raio da trovoada, o que anda com o vento, o eco, os prazos | |
| `luta.barra`, `luta.pisou`, `luta.fixo`, `luta.protecao`, `luta.pilha` | parede, risco · carrapicho, neve, dobra (inclusive de empurrado) · vento no tiro, reza −4 · sino, ferrugem · aposta, ferrugem na arma | brutamontes entra pela dobra |
| `luta.golpeou`, `luta.errou`, `luta.cai`, `luta.linha`, `luta.lugar` | aposta · quem reza · `olha a boca de N`, `aposta` · `vento: para eles`, `surdo 2`, `dobra 4=11` | |
| `luta.depois` | resto a `marca.resto`; queimada, casa que pegou, parede na estrada, peça enferrujada, carrapicho em fuga (`oculto['elementos/grudado']`), livro do lugar, páginas; `volta-para-casa` muda o lugar e deixa a carga | fera de magia (3) fareja: chega em 1 a 5 dias |
| `ficha.gente` | ganho e perda do CHEIO | NPC cheio também |
| `obra.pesos`, `obra.recusa`, `peca.mostra` | resto batido, prego cheio, `queimou de raiva` · fraude de peça remendada · a história | ferreiro rival também compra resto |
| `viagem.recusa`, `viagem.bloco`, `ermo.entra` | caminho-de-raiz, porta, parede, nódoa no caminho; lado do vento na emboscada; o sinal do lugar | família em fuga pela raiz |
| `virada` | sai 1 por 7 dias; transborda; nódoa e raiz vencem; lugar acorda e dorme; `sorte_fixa` semanal; quem estuda; o bando que aprende | cena de saída (8.2) |
| `mesa`, `voce`, `so_mestre`, `retomar` | uma linha, até 250 bytes, só com resto, lugar acordado ou rastro vivo: `Resto: 2 de brasa no corpo (cabem 4). A neve não assenta na capa` | lugares com 2 na conta, e de quem: só ao Mestre |
| `fala.conta`, `noticia.diz` | quem viu o corte, o salto e a mão na bigorna conta | ladrão de salto: "levaram, e a porta estava trancada por dentro" |

**As funções que os outros chamam:** `ess(k)`, `puxa(E,lid)`, `marca(...)`, `pegou(...)`, `surdo(S,x)` (hora surda, o vazio e o silêncio do foco, o decreto Só o Aço e a Terra Calada respondem pela mesma boca), `fechado(S,casa)`, `balanca(...)`.
**Quem mais usa.** Xamã de orc com enxurrada espera na ponte. Druida ergue a parede, e o povoado fica 28 dias sem estrada. O bando que perdeu para o seu malho volta com quem lance ferrugem. Um em cada seis ladrões da 16 vem por salto, só depois de existir na região alguém que salta: o cão não pega, o sino pega.

## 14. As ligações
- **Dá:** à 1, uso para ferro cego, ferro ouriço, chumbo mudo e ferro sineiro, e o lugar que dá sabor à têmpera · à 2, toque de quem não fere e do prego cheio · à 3, `pegou`, o cheiro do resto, a nódoa como toca · à 4, seis obras, o resto na brasa · à 6, `ess`, `surdo`, o chão que é hora boa · à 11, vento, parede, dobra, casa acesa · à 12, feitiço com testemunha, lei por ato, aduana, estacas · à 13, `puxa`, `marca`, a balança · à 14, a mãe da benzedura, a moeda, o nó, quem ouviu o próprio motivo · à 15, o lugar acordado, o rastro que leva à porta de alguém · à 16, o freguês que põe a mão na bigorna.
- **Recebe:** da 1, matérias, queimada, trato das duas oficinas · da 2, `poe toca pode_saltar`, `calado ancorado pesado` · da 3, `FERAS`, fator e teima, quem fareja · da 4, a runa que solta sem palavra · da 6, `FEITICO_ESS`, `HORA`, categoria do foco · da 11, Lei do Olho, `peso`, `vao`, incêndio, `MOTIVOS` · da 12, as leis · da 13, `regra.essencia`; na Terra Calada ninguém fica cheio: ir a pé até ela esvazia 2, e é peregrinação de mago · da 14, `alma.de`, `alavanca`, farpa · da 16, visita. Cada um por `try/import`: sem ele, a linha some.
- **Pedidos ao integrador** (uma linha cada, `# (variedade)`): (1) `estado.carrega` e o banco chamam `elementos.registra`; (2) `leva_magia.achado` pula `var=True`; (3) `magia_mundo._fonte` aceita `lugar`; (4) o ramo `'var'` em `agora._em_quem`; (5) `essencias.no_corpo` devolve vazio se `elementos.surdo`; (6) `reacoes.pode_saltar` pergunta `elementos.fechado`; (7) `ancorado` aceita `casas=99` e, nesse caso, a corrente só tem uma ponta.

## 15. Quatro cenas
**O gás do brejo.** Fim de tarde na água parada. Cinco homens-lagarto entre a carroça e o seco; a encantadora tem o fogo pronto, e a água estala. Um feitiço só leva três deles e pega Inês, que está colada no maior. Gritar para ela recuar custa a rodada em que ela segura a carroça; não gritar custa Inês, talvez. *Ou esperar o vento levar o gás, e lutar cinco contra três.*
**O mais armado.** Descampado, chuva grossa. O mago do outro lado ergue a mão, e o ar cheira a ferro. Ferroem, de placa e malho, soma cinco; o capitão, de placa e espada, quatro. Fincar o malho no chão chama o raio para o ferro, e o deixa de mãos vazias diante do capitão. *Largar o malho aos pés* basta para a conta virar: o próximo raio é do capitão, que ainda não a fez. Mas ele já viu Ferroem de mãos nuas, e vem.
**A mão na bigorna.** Uma encantadora de quinze anos de ofício pede um vaso, e não diz para quê. As unhas dela estalam perto do malho. *Fazer o vaso* e não perguntar; *bater*, com o risco de metade entrar nele na semana da encomenda grande; ou *dizer não*, e em nove dias a horta de alguém no vale dá em dobro, no inverno.
**O peso certo.** A irmã está doente a nove dias de estrada. O porteiro abre hoje, por 40, mas a marca de lá não tem lastro, e a resposta por carta leva quatro dias. *Ir agora* e não saber o que vai faltar lá; *esperar a carta*; ou *ir a pé*, com o remédio inteiro na carga.

## 16. A entrada no save (Dia 432, Belogar)
`elementos.efeitos_entrada(E)`, dentro do marco `entrada/variedade`, por `sorte_fixa`. **A ficha do jogador não muda:** nenhum resto antigo, nenhum feitiço dado, nenhuma peça tocada, nenhuma página. O que ele tem no dia 1 é o que qualquer um tem: a chave do que já sabe (`cura`, `amparo`), e o segundo uso `?` no `remendar`. Luta aberta sem `S['var']` termina como começou.
**O que nasce:** os livros dos sete lugares, dormindo; os feitiços de grau 1 e 2 em gente viva que já é da tradição (`QUEM_SABE`; morto ou longe, o de mais mão da mesma tradição; ninguém, vira escrito em ruína); os de grau 3 e 4 ficam onde o Mestre anotou, e só viram item quando alguém os acha; 0 a 2 de resto em quem sabe grau 3+. Nenhuma prata, nenhuma nódoa, nenhum porteiro, nenhuma gente nova.
**Aos poucos,** pela fila comum (`oculto['variedade/ultima']`), no máximo uma novidade desta área por 14 dias, nesta ordem:
1. Na primeira luta com magia, só a linha do vento ou do chão, com "?".
2. Alguém do Vale do Corvo repara que a encantadora não dorme, e que a neve não assenta nela.
3. Um carvoeiro chega chamuscado: "eu só acendi o cachimbo". O gás.
4. A sacerdotisa da capital risca sal na soleira, e deixa ver. **É o primeiro que Ferroem pode aprender:** é da fé dele, é de grau 1, e pede sal, que com guerra na estrada não é barato.
5. A encomenda do vaso, se ele está na oficina. Depois do primeiro vaso, ou da recusa, os fregueses da bigorna: um por 28 dias.
6. Numa tarde na Várzea da Névoa, uma maga corta a palavra de alguém à vista dele.
7. Um pastor conta que gritou no ermo, e ouviram em casa, a duas léguas. É a porta dos sete lugares.
8. Dia 470 em diante: um bando traz um feitiço novo por estação, nunca dois. Dia 500: o primeiro ladrão que salta. Dia 560, ou depois do primeiro lastro: o porteiro, por carta. Grau 4 em mão inimiga, só depois de ele ter ouvido falar.
Quem não quer magia nunca é obrigado: tudo lhe chega como encomenda, freguês ou inimigo.

## 17. A prova (`provas_elementos.py`, até 60 s, semente fixa) e o que ficou
| medida | como | alvo |
|---|---|---|
| feitiço | cada um contra o mesmo par sem ele, `luta.duelos(..., var=True)`, níveis 8, 13 e 20, na cena dele e no duelo limpo | de +5 a +20 na cena, nunca acima; no limpo pode dar zero. Passou: desce número, não regra |
| onde | o mesmo mago, chão que puxa contra chão que engole | 6 a 14 pontos; tudo junto nunca passa de ×1,5 nem desce de ×0,5; come-magia 0 |
| amigo | gás, sopro, trovoada, ferrugem e sino mal lançados | perdem pontos; o robô os lança mal em menos de 5% das vezes |
| resposta | cada feitiço com a `resposta` usada | o ganho cai a menos de um terço; companheiro de segredo conhecido nunca muda de lado |
| corte | mago contra mago, mão igual, com e sem as ordens, 400 de cada lado | até 5 pontos; tentado em 15 a 40% das lutas, metade certo; luta com dois curandeiros não passa de +2 rodadas |
| prego cego | ferreiro sem magia contra mago de nível igual | até 5 pontos |
| frequência | 400 lutas de Belogar com magia | o chão fala em 25 a 40%, nenhum passa de um quarto das vezes; feitiço novo em 10 a 20% |
| resto | 364 dias, 10 mundos | 1 a 4 pessoas cheias por vez; 0 a 2 nódoas; transborda até 1 por 91 dias; lugar acorda 0 a 3 vezes por ano sem o jogador |
| dinheiro | bater, lastro, frete | até 24 de prata por 28 dias, sempre da bolsa de alguém; nenhuma prata nasce |
| igualdade | sem `S['var']` e sem o marco | luta igual byte a byte; FE1 a FE4, `mare`, `leva_magia` e `estresse` como antes; tela, robô e lance dão a mesma chance |
| travas | | nenhum salto passa por `ancorado` ou casa fechada; nenhuma tela nomeia essência fechada; `volta-para-casa` nunca apaga peça; carrapicho leva a lugar que existe; parede abre em 28 dias |
| custo | | até +5% na luta, `S` até 1 KB; `virada` abaixo de 8 ms; save abaixo de 1 KB por semana |

**Suspeitos de passar:** hora-emprestada, enquanto-eu-rezar, voz-de-dentro; a espreita em grupo de três magos (se passar, uma por LADO por rodada); hora-surda na mão de quem já luta de ferro (sobe a Mana, não encurta).
**Saiu na junção:** Pão Repartido (era o `ligar` da veste de elo), Luz que Testemunha (o `medir` da 11 mais a palavra-verdadeira), Pegada Velha (o rastro de hoje e o carrapicho), o céu de calor, a malha como roupa à parte, e os segundos usos de `acender`, `aquietar` e `limpar`.
**Depois:** feitiço de duas essências; clima feito por gente que fica no mapa; ilusão e metamorfose; guerra de portas entre reinos (12); mago que aprende a viver cheio, como classe (10); duelo de palavras sem arma, em corte; o metal que nasce onde uma porta fechou no meio.
