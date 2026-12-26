# Área 8 · HABILIDADES ATIVAS (o desenho final)
Arquivos: `tabelas_ativas.py`, `ativas.py`, `provas_ativas.py`; de hoje, pode mexer em `tabelas_novas.py` e `tabelas_catalogo.py`. Sem segredo: quem ensina o quê no save, e o que há por trás, está em `08_SO_O_MESTRE.md`.
Ao todo **40 novas: lutar 12, forjar 8, coletar 8, viajar 6, falar 6**; 10 deixas, 7 portas, e a regra de criar a própria (9 verbos). Todo número de força e de ritmo é META: nada foi rodado, quem fecha é o banco de provas (15).

## 1. O que muda na mão do jogador
1. **Uma prepara, a outra cobra, e a cobrança não pergunta quem preparou.** O que se arma é de todos: o aliado cobra o seu, você cobra o do inimigo, o vizinho acha a sua ceva no mato. Quem demora arma para os outros.
2. **O par inteiro custa duas vagas; meio par custa uma, e pede alguém ao lado.** A pergunta deixa de ser "qual é a mais forte" e vira "quem anda comigo".
3. **Fora da luta ele passa a ter gesto, e não só dado:** bate na pedra e escuta, corta o montante em adaga no meio da obra, mente o rumo na taverna, cala e deixa o outro falar primeiro. Essas têm vaga própria, e ele escolhe em casa o que leva.
4. **A luta entra na forja, e a forja na luta:** o balde da têmpera racha couraça; a espada nasce crua e bebe a primeira coisa forte que encontrar; a espada do rival se compra para ser quebrada.
5. **Ele inventa a dele.** O erro que cometer inventando vira o defeito dela. Depois escolhe: guardar segredo, ensinar, ou ver o mundo aprender a resposta.

**As cinco perguntas.** (1) *Diferente:* escolhe companheiro pela metade que falta, sai de casa sabendo que mentira contou, volta ao ermo pelo que deixou lá, levanta da mesa sem fechar. (2) *Ruim:* preparar gasta a vez e avisa; cobrar solta o que segurava; todo `defeito` cai sobre gente, lugar, peça ou nome. (3) *Quem quer:* o campo `quer`, e o mundo usa as mesmas (10). (4) *Combina e briga:* seção 7. (5) *História:* cada uma se conta numa frase: "fui eu que contei o três, e bati no dois"; "fiz fogo longe e dormi no escuro".

## 2. As regras gerais
**2.1 As duas vagas.** O que fere ou acerta melhor (as 12 de lutar e `sei_onde`) ocupa **vaga de golpe**, como hoje. As outras 27 e as criadas levam `fora=True` e ocupam a vaga **"o que levo"**: `leva(n) = min(7, 3 + min(n,100) // 25)` (3 até o nível 24, 4 no 25, 5 no 50, 6 no 75, 7 no 100). Sabida não é pronta: pode saber quantas aprender (a nova entra pronta se há vaga; senão, guardada), e **troca as prontas ao dormir em casa** (`ativas.py leva A,B,C`; na estrada, nunca). Guardada não perde grau nem marca. Na tela: `GOLPES 4 de 4 · O QUE VALE SEMPRE 1 de 3 · O QUE LEVO 2 de 3`. Quem tem as quatro de golpe cheias não esquece nada para viajar melhor.
**2.2 O preparo (na luta).** Um por vez por pessoa (`f['atv']['prep']`); começar outro larga o primeiro. Aparece no quadro para os dois lados, como GESTO ("bate o pé: um"), nunca pelo nome da habilidade. **O preparo do inimigo pára a luta** na hora em que se mostra (a conta, no DOIS; o `canta`, sempre): `L._para(S, X, gesto)`, com X = quem você comanda (o `_para` cala o do outro lado); sem a parada não há quando responder. Se o preparador cai, o preparo cai com ele, menos o que já está no corpo do outro. **Toda ordem desta área na luta é `chamar PALAVRA [em ALVO]`** (a mesma das 2, 3 e 5); o campo `ordem` traz só o que vem depois de `chamar`.
**2.3 A deixa (fora da luta).** *Na cabeça* (`marca.ativas.deixa`): escuta, rumo, boato, isca, vivo, silêncio, não. **Cabem três; a quarta apaga a mais velha.** *No chão* (`mundo.oculto['ativas/chao'] = {'LID@ALVO': {t, de, dia, ate}}`, até 40 no mundo): ceva, tapado, conhecido. A do chão não ocupa cabeça e **qualquer um a acha e a cobra**. Cobrança gasta uma deixa; vencida, some na virada; nada rola duas vezes.
**2.4 O gesto.** Fora da luta, sempre dois passos, como a fala: `ativas.py usa K [ALVO] [...]` mostra a conta, o custo e o risco, sem dado; com `vai` no fim, paga e rola uma vez (`teste.rola`, com `mais = talento.mao_no(p, cam)` + o g, onde a linha diz "g soma"). `contra` é o número final (não passa por `T.cd`). O custo sai mesmo na falha. **Cada uma, uma vez por dia**, salvo o que a linha diz. Falhou por 10 ou mais, ou dois 1: **falha feia**, e cada linha diz a dela. Sem `atr`: não há dado. A que mente quando falha (`le_agua`, `diz_errado`, `segue_cava`) rola com `oculto=True`.
**2.5 O grau.** `g` são seis números, de Iniciante a Grão-Mestre. A marca vem por `CT.usou` (fora) e pela volta da luta: uma por dia, só em cena com risco. Mão pedida: a de sempre (Perito 2, Mestre 4, Grão-Mestre 6 no caminho).
**2.6 Onde mora.** `p['habilidades'][K]` como as de hoje, com `fora: True` nas 27. O resto em `marca.ativas = {'deixa':[{t,onde,alvo,ate}], 'dia':{K:dia}, 'pronta':[K], 'sofreu':{K:n}, 'criadas':[...], 'faisca':{...}, 'dito':{PID:[...]}, 'paginas':{'mao':{PID:dia}, 'resp':[EFEITO|ESSÊNCIA]}, 'brasa':{'fogo':K,'ate':DIA,'de':LID}, 'balde':'água'|'óleo'|ESSÊNCIA}` (o fogo e o prazo, com a 4; a água de essência, da 10), gravado inteiro no evento `habilidade` do gesto. Na luta: `f['atv'] = {}` e `S['atv'] = {}`, JSON puro, sempre por `.get`. Na obra: `o['atv']`. Na peça nascida: `mundo.oculto['peca/IID']['crua'|'contra'|'bebeu']`.
**2.7 Tetos.** **G** é o dano do último golpe do dono que feriu (área 2); o que sai em G entra por `unica_luta._fere`, com o teto da soltura. Estado só por `reacoes.poe` e `reacoes.tira`; `aberto` é o campo de hoje (`e['aberto'] = S['r']`, esta rodada; `S['r'] + 1`, até o turno seguinte). Contra chefe, o que segura vale 1 turno a menos (mínimo 1), e nenhuma tira turno inteiro. `teto` (fraco, normal, forte) é o preço de ensino de hoje; nenhuma é `apelão`. Fora da luta, nenhuma cria prata nem matéria: o que sai veio de `veios`, `coleta`, bolsa ou estoque de alguém (uma exceção, com teto: `tira_vivo`). Num pedido, a área 8 inteira soma até +6; numa obra, até +8 na Matéria. Nenhuma dá página de `motivo` nem de `teia` (14).

## 3. LUTAR (12): cinco pares e um trio
`lado`: P prepara, C cobra. `acoes`: das 2 do turno. `se_ve` é o que a tela mostra antes de ele saber. Campo `batalhar`; `ritmo='luta'` onde há `vezes`, senão `mao`. `IMPACTO` é o de `tabelas_habilidades`, sem o punho.
```python
LUTAR = {
# ---- PAR 1 · A CONTA : a força do bando que bate junto, e a traição da própria conta
'conta_tres': dict(nome='Contar até Três', lado='P', par='bate_dois', ess='som', teto='forte', cam='arma', ordem='conta', acoes=1, folego=1, vezes=1,
   g=dict(acerto=(2,2,3,3,4,4), dano=(12,14,16,20,24,28)),
   faz='1 ação por rodada, em três rodadas seguidas: um, dois, três, em voz alta (dita uma vez, `luta.turno` repõe a ordem nas outras duas). Do TRÊS até o turno seguinte dele, o primeiro golpe de cada um dos seus (até 5 casas de quem conta) leva +acerto e +dano%, e quem o recebe não reage. Com menos de 2 aliados em pé, vale a metade (para baixo, mínimo 1)',
   defeito='todo mundo ouve: do DOIS até o três cair, o inimigo que pensa se guarda (10): +2 na Defesa e −2 no acerto, o preço da postura defensiva. São três rodadas de meia força, e quem conta não pode mudar de casa',
   resposta='calar quem conta (`calado`), empurrá-lo, derrubá-lo; ou guardar no três', quer='todo capitão; o goblin faz com tambor', se_ve='alguém bate o pé no chão, e os outros param de avançar',
   porta=dict(mestre='capitão ou guarda velho', feito='estar numa linha que bateu junto e venceu')),
'bate_dois': dict(nome='Bater no Dois', lado='C', par='conta_tres', ess='sorte', teto='forte', cam='arma', ordem='dois', acoes=0, folego=2, vezes=1,
   g=dict(acerto=(1,1,2,2,3,3), dano=(10,12,14,16,20,24)),
   faz='com uma conta de QUALQUER lado no DOIS, você e até 2 aliados avisados na 1ª rodada (`chamar avisa em NOME`, de graça) batem antes de qualquer outro agir (no próximo `luta.turno`, seja de quem for), com +acerto e +dano%. Um inimigo a sua escolha, dos que iam se guardar no três, fica `aberto` nesta rodada. A conta acaba ali',
   defeito='o aliado que ninguém avisou bate no três sozinho, sem nada; e o truque é um só: quem viu e viveu se guarda no dois e no três (`desafeto` e o cabo da 11 lembram)',
   resposta='quem não espera conta nenhuma (bicho, fúria); quem já o conhece', quer='salteador; e você, contra a conta deles', se_ve='um sorriso no dois',
   porta=dict(sofrer='perder a hora numa conta dos outros e viver', mestre='ladino')),
# ---- PAR 2 · A LEITURA
'canta_golpe': dict(nome='Cantar o Golpe', lado='P', par='eu_disse', ess='mente', teto='normal', cam='arma', ordem='canta bate|anda|guarda|lança em NOME', acoes=1, folego=0, vezes=None,
   g=dict(guarda=(1,1,2,2,2,3)),
   faz='diz o que ele fará no turno SEGUINTE ao que a tela já mostra. Acertou: 1 leitura dele (2, se não foi `bate`), e guarda até g.guarda. bate = golpe ou Arte · anda = muda de casa por querer · lança = feitiço, frasco, tiro · guarda = nada disso. Vale o que ele fizer em QUALQUER ação daquele turno; `guarda`, só se nenhuma outra',
   defeito='errou: ele percebe que você olhava o lado errado, e o próximo golpe dele em você leva +3. Contra 5 ou mais iguais, não há o que ler',
   resposta='variar: quem não repete não se lê. `confuso` e bicho enfurecido contam como erro', quer='duelista, caçador, capitão velho', se_ve='ele não olha a sua arma, olha o seu pé',
   porta=dict(mestre='duelista ou caçador', sofrer='cair duas vezes no mesmo golpe na mesma luta')),
'eu_disse': dict(nome='Eu Disse', lado='C', par='canta_golpe', ess='tempo', teto='forte', cam='arma', ordem='disse', acoes=0, folego=1, vezes=None,
   g=dict(corta=(30,33,37,42,47,50), volta=(20,22,25,28,32,36)),
   faz='postura de graça: gasta 1 leitura (e a reação da rodada) na hora em que ele faz o que você cantou. Bate: o golpe perde corta% e ele leva volta% de G. Lança: o que o atinge perde corta%. Anda: ele para na casa ao seu lado. Guarda: a guarda não vale contra o seu próximo golpe',
   defeito='gasta a reação: quem tem Riposta ou aparar escolhe um; a leitura é de UMA pessoa e morre se ela trocar de arma',
   resposta='trocar de arma; dois batendo em você ao mesmo tempo', quer='o duelista rival, contra o seu costume', se_ve='o seu golpe chega onde ele já não está',
   porta=dict(mestre='quem o venceu num duelo sem se ferir', feito='vencer um duelo tendo levado só um golpe')),
# ---- PAR 3 · A CORDA
'corda_dois': dict(nome='a Corda de Dois', lado='P', par='recolhe_corda', ess='elo', teto='normal', cam='arma', ordem='corda em NOME', acoes=1, folego=0, vezes=1,
   g=dict(casas=(3,3,4,4,5,6)),
   faz='pede 1 `corda` da carga, o mesmo bem da 11 (`ativas.py corda`: 1 pano e 1 de couro:0, 1 bloco; volta se ninguém a cortou). Você e um aliado colado ficam presos um ao outro até o fim, com até g.casas entre os dois. Ninguém empurra, puxa ou derruba da beira um sem vencer os dois (vale o melhor teste). Inimigo que cruza a linha entre os dois perde o resto do passo, uma vez por rodada',
   defeito='o que um leva o outro sente: raio que acerta um acerta o outro com metade; se um foge, arrasta; quem cai prende o outro na casa até ser puxado ou cortado',
   resposta='`chamar corta em NOME` (de todos, sem saber nada: 1 ação e uma lâmina, colado à linha, acerta em 12); fogo num dos dois', quer='salteador que pesca o último da fila; mineiro; pescador', se_ve='dois homens que andam no mesmo passo',
   porta=dict(quase='cair num buraco, num rio ou de uma beira, e ser puxado', mestre='mineiro ou guarda')),
'recolhe_corda': dict(nome='Recolher a Corda', lado='C', par='corda_dois', ess='passagem', teto='forte', cam='arma', ordem='recolhe', acoes=1, folego=2, vezes=2,
   g=dict(dano=(25,28,32,36,42,50)),
   faz='o outro volta para a casa ao seu lado, de pé ou caído, sem golpe livre de ninguém. Quem está na linha é varrido: Agilidade contra a sua Força, ou cai e leva dano% de G. Se ele acabou de bater, foi uma jogada só: entra, bate e some',
   defeito='na linha não há amigo: aliado no meio também é varrido; gente de placa, com Força abaixo de 24, só vem metade',
   resposta='a corda cortada; corpo que ninguém arrasta (`ancorado`, `enraizado`, chefe): então é você que vai até ele', quer='quem tem um companheiro mais corajoso que ele', se_ve='o homem que estava no meio deles já não está',
   porta=dict(feito='tirar um caído do meio dos inimigos')),
# ---- TRIO · A TÊMPERA NO CORPO : esquenta (ferro em brasa, tocha, frasco, brasa, corpo de fogo) -> molha -> racha
'balde_tempera': dict(nome='o Balde da Têmpera', lado='P', par='choque_tempera', ess='água', teto='normal', cam='forja', ordem='balde em NOME', acoes=1, folego=0, vezes=1,
   g=dict(rodadas=(1,2,2,2,3,3)),
   faz='UM balde por luta, enchido antes (`balde água` em forja, poço ou rio; `balde óleo` com 1 tocha). Alcance 2. ÁGUA: apaga o fogo dele (fica anotado `quente`) e o deixa `encharcado`, sem passar por `reacoes.toca`: não vira névoa; num aliado, também apaga e lava ácido. Com a água da 10: cala a segunda voz oposta, até o fim do dia. ÓLEO: o próximo fogo que o tocar dura +1 rodada, e chão e pé não o apagam',
   defeito='leva uma mão até ser jogado; a água que serve ao raio do seu mago serve ao raio do outro; óleo em quem está colado a você passa para você quando arder',
   resposta='corpo de fogo seca em 1 turno; de óleo, jogar-se na água', quer='a guarda em incêndio; o mago de raio, que paga quem carregue o dele', se_ve='um ferreiro que entra na briga com um balde: riem',
   porta=dict(feito='apagar com a têmpera uma coisa que não era ferro', mestre='ferreiro')),
'choque_tempera': dict(nome='Choque de Têmpera', lado='C', par='balde_tempera', ess='terra', teto='forte', cam='forja', armas='IMPACTO', ordem='choque em NOME', acoes=2, folego=3, vezes=1,
   g=dict(dano=(10,14,18,22,26,30), dur=(20,20,18,16,14,12)),
   faz='em quem tomou fogo há até 2 rodadas (`quente`) e agora está `encharcado`, de quem quer que tenha vindo a água: +dano%, e a peça da parte atingida `racha` por 3 rodadas (protege a metade); casca e carapaça também. O encharcado sai ANTES do golpe, acerte ou erre: nenhuma reação (2) o gasta primeiro. O ferro quente que esfria de uma vez não perdoa: o ferreiro sabe, o soldado não',
   defeito='a peça rachada perde g.dur% da durabilidade máxima: se é couraça que você queria, estragou-a. São três jogadas, e sozinho raramente se chega lá. Sem as duas metades, a ordem é recusada',
   resposta='couro e pano não racham; peça de gelo não esquenta; secar-se (fogo, sal, soltar)', quer='o quebrador de linha; o ferreiro da sua guerra', se_ve='a couraça estala antes do golpe',
   porta=dict(feito='perder uma obra na água, por vício ou por pressa', mestre='ferreiro de mão 5')),
# ---- PAR 4 · O FERRO DEIXADO
'deixa_ferro': dict(nome='Deixar o Ferro', lado='P', par='arranca_ferro', ess='peso', teto='normal', cam='arma', armas='corte ou ponta', ordem='crava em NOME', acoes=1, folego=2, vezes=1,
   g=dict(rodadas=(1,2,2,2,3,3)),
   faz='golpe de ponta ou corte; se fere, a arma fica nele. Um ferro por corpo, contando dentes, bico, azagaia e espinho da 5: o segundo fere e não fica. Enquanto está lá, ele é `lento`, renovado a cada turno dele (como na azagaia; não conta em `cobra_junto`), e fica `pesado` g.rodadas. Você passa à segunda arma ou ao punho. Martelo não fica em ninguém: quem é de malho leva outra coisa no cinto',
   defeito='a sua arma está no corpo do outro. Se ele fugir, vai com ele, e é perda de verdade: tem dono novo, e anda pelo mundo',
   resposta='ele mesmo a tira (`livrar`, da 5: 1 ação, leva 15% de G) e fica com ela na mão', quer='assassino; quem luta com faca barata e a deixa por gosto', se_ve='ele olha para o cabo que lhe sai do lado',
   porta=dict(feito='perder a arma num corpo que não caiu', mestre='ladino ou lanceiro')),
'arranca_ferro': dict(nome='Arrancar o Ferro', lado='C', par='deixa_ferro', ess='sangue', teto='forte', cam='arma', ordem='arranca em NOME', acoes=1, folego=1, vezes=None,
   g=dict(dano=(35,40,45,50,58,65)),
   faz='colado a quem tem ferro no corpo (o seu, o de um aliado, a haste da única, a seta ou o virote que tirou 10% do PV ou mais): sai com dano% de G de quem o pôs, e `sangue` 2 turnos. A arma fica com quem arrancou. Num ALIADO tira sem dano, com o mesmo sangue: é remédio de campo',
   defeito='o que estava preso se solta: acabam o `pesado` e o `lento`. Seta e virote valem a metade',
   resposta='chegar antes: qualquer um colado arranca; corpo sem sangue (morto, pedra) não sangra', quer='o urso, que tira a lança e a joga; o cirurgião', se_ve='uma mão que vai ao cabo, e não ao rosto',
   porta=dict(feito='tirar uma seta de alguém que gritava', mestre='curandeiro ou caçador')),
# ---- PAR 5 · O MAL QUE TROCA DE DONO : a que junta e a que acaba com tudo
'toma_mal': dict(nome='Tomar o Mal', lado='P', par='cobra_junto', ess='podridão', teto='forte', cam='cura', ordem='mal ESTADO em NOME', acoes=1, folego=1, vezes=2,
   g=dict(teste=(0,1,2,3,4,5)),
   faz='colado a um ALIADO, sem dado: um estado ruim ou filete dele passa a você, com o prazo que falta. Enquanto o carrega, o primeiro golpe seu que fere tenta passá-lo adiante: Vigor + g.teste contra o Vigor de quem levou',
   defeito='até lá é seu, conta nos três do seu corpo e age em você; ele resistiu: fica com você, e ganha +1 rodada',
   resposta='não se deixar ferir por ele; quem é imune devolve na hora', quer='o culto, que leva a podridão de casa em casa; a mãe com o filho no colo', se_ve='ele põe a mão na ferida do outro, e a dor muda de cara',
   porta=dict(feito='tratar alguém até pegar o que ele tinha', mestre='curandeiro ou bruxa')),
'cobra_junto': dict(nome='Cobrar Tudo Junto', lado='C', par='toma_mal', ess='fome', teto='forte', cam='arma', ordem='cobrança em NOME', acoes=2, folego=3, vezes=1,
   g=dict(cada=(12,14,17,20,24,28)),
   faz='um golpe; se acerta, cada estado ou filete DIFERENTE que o alvo já tinha antes dele, até 3, vira cada% de G a mais (soltura), e todos saem. Serve de cobrança a qualquer preparo, desta ou de outra área, seu ou dos outros',
   defeito='solta o alvo de tudo: o preso anda, o cego vê. Com um estado só, valia mais ter deixado. Errou: os estados ficam, o fôlego não',
   resposta='limpar-se antes (água, sal, `soltar`); chefe divide por três', quer='quem luta por último e leva o nome', se_ve='um golpe que parece ter esperado',
   porta=dict(feito='derrubar alguém em quem três pessoas puseram a mão', mestre='aventureiro de nível 40')),
}
```
**Trios que se armam com o que já existe:** fogo → `balde_tempera` (ou a água do cenário, 11) → `choque_tempera` · `balde_tempera` → raio de aliado (reação `salta`) → `cobra_junto` · `corda_dois` → o aliado avança e bate → `recolhe_corda` · `deixa_ferro` → `tranco` contra a parede → `arranca_ferro` · a conta DELES → `bate_dois`.
**Conferido:** o Compasso (2) apressa quem ainda não agiu, a conta junta golpes numa hora anunciada; o Arpéu (2) ancora e puxa, o ferro deixado pesa e se perde; a Água Passada (2) limpa um corpo inteiro de longe, e esta leva um mal no próprio corpo; o gelado que leva impacto já trinca sozinho (reação), por isso o choque só cobra o quente que se molhou.

## 4. FORJAR (8): um trio, dois pares, e a brasa que serve a todos
Campo `trabalhar`, caminho `forja`. `blocos` é o que custa.
```python
FORJAR = {
# ---- TRIO · A MÃO DO OUTRO : quebrar -> saber onde quebra (na luta) OU forjar a resposta (na bancada)
'quebra_ler': dict(nome='Quebrar para Ler', lado='P', par=('sei_onde','forja_contra'), ess='mente', teto='normal', uso='IID mão|coisa', atr='Percepção', contra='28 + 4 por categoria acima da sua mão', blocos=2, vezes='1 a cada 7 dias',
   g=(0,1,2,4,6,8),
   faz='uma peça inteira, SUA, feita por outro, Incomum ou melhor, some na bancada; volta metade da matéria. Escolhe ANTES do dado: `mão` abre a página de como aquele ferreiro fecha uma peça; `coisa` abre a de UM efeito ou essência dela, à sua escolha. g soma no teste',
   feia='a peça estoura: ferida leve nos braços, e nada da matéria volta', defeito='falhou: a peça se foi, e a página não veio. É uma peça boa a menos no mundo; e, dê certo ou não, 1 em 3 de quem a fez ficar sabendo (−2 com ele)',
   resposta='ele muda o jeito: 182 dias depois de saber, a página da mão dele fica velha. Peça com núcleo se recusa a quebrar: arranque-o antes (3)', quer='todo ferreiro que perdeu freguês para você', se_ve='alguém compra a sua melhor espada, e ela nunca aparece na cinta de ninguém',
   porta=dict(mestre='ferreiro de mão 5', feito='ter na bancada uma peça melhor que qualquer sua', livro='um caderno de talhos')),
'sei_onde': dict(nome='Eu Sei Onde Quebra', lado='C', par='quebra_ler', ess='espinho', teto='forte', fora=False, ordem='rebite em NOME', acoes=1, folego=2, vezes=1,
   g=dict(acerto=(0,1,2,2,3,4)),
   faz='na luta, contra peça de uma mão que você leu: golpe com +acerto naquela peça, pela metade do dano. Armadura ou escudo: `racha` 2 rodadas. Arma: o dado dela desce um degrau até o fim da luta. (A costura da 16 é das SUAS peças; esta é para as dos outros.) Uma peça, uma martelada por luta: a que ACERTA fecha Malhar (5) e a costura (16) nela, e elas fecham esta (`S[\'martelada\'][IID] = \'onde\'`, anotado em `peca/IID.usou`)',
   defeito='metade do dano naquele golpe; a peça sai com −25% de durabilidade, e era boa; não serve contra garra, casca nem peça sem autor',
   resposta='peça de mão que você nunca abriu; peça consertada depois por outro ferreiro (a mão de cima esconde a de baixo)', quer='o senhor que vai à guerra: paga pela página, e página vendida serve contra gente que você conhece', se_ve='ele não bate na couraça: bate num rebite',
   porta=dict(feito='ver uma obra sua abrir na luta', mestre='ferreiro que foi soldado')),
'forja_contra': dict(nome='Forjar Contra', lado='C', par='quebra_ler', ess='sal', teto='normal', uso='OBRA EFEITO|ESSÊNCIA', atr=None, blocos=1, vezes='1 obra por página',
   g=(1,1,1,2,2,2),
   faz='na obra aberta (arma, armadura ou escudo, Incomum ou melhor), antes do último martelo: a peça nasce sabendo de UMA coisa, a que você leu. Por luta, as primeiras g vezes que aquilo agiria contra quem a leva, não age. Gasta a página: para outra, quebra-se outra',
   feia='-', defeito='toma o lugar de um efeito, e a peça não pode ser crua também. Contra quem não tem aquilo, é uma peça pior. O dono da coisa morre, e a peça vira pergunta de museu',
   resposta='bater com outra coisa primeiro; nome de Única, lei de Lendária e núcleo não se calam', quer='o rival, para a SUA espada mais famosa', se_ve='o golpe dele, que nunca falhou, falha uma vez',
   porta=dict(sofrer='perder duas vezes para a mesma peça', mestre='ferreiro de mão 5')),
# ---- PAR 6 · O OUVIDO
'ouve_ferro': dict(nome='Ouvir o Ferro', lado='P', par='muda_forma', ess='som', teto='normal', uso='OBRA processo|técnica', atr=None, blocos=1, vezes='1 por obra',
   g=(1,1,1,1,2,2),
   faz='com os blocos feitos e antes do último martelo: rola AGORA o dado de uma parte (do Mestre em diante, das duas), escrito no turno e com o valor de verdade. Na hora da obra, aquele dado já caiu. O da Matéria só a única mostra; o do Acaso ninguém ouve',
   feia='-', defeito='o que se ouviu não se desouve: aquele dado não se troca, não se cobre de cinza, não se vira. E o ferro parado esfria: −2 na outra parte das duas',
   resposta='oficina barulhenta (praça, sino, fole de burro) dá "?" e gasta a vez; ferro cego e chumbo mudo (1) não falam', quer='o mestre velho, que ouve a sua obra da rua e sabe a nota dela', se_ve='ele para o martelo no ar e encosta o ouvido',
   porta=dict(feito='três obras do mesmo metal, seguidas', mestre='ferreiro que mande todos calarem')),
'muda_forma': dict(nome='Mudar de Ideia', lado='C', par='ouve_ferro', ess='passagem', teto='forte', uso='OBRA corta PEÇA | OBRA cresce', atr=None, blocos=2, vezes='1 por obra',
   g=dict(sobra=(2,2,3,3,4,4), max=(5,5,6,7,8,8)),
   faz='só com um dado ouvido, antes de rolar o resto. CORTA: vira peça da mesma família que pede menos matéria (montante em espada, espada em adaga, couraça em elmo); cada unidade que sobra vira +sobra na Matéria, até g.max, porque só se usa o ferro bom; o resto é escória. CRESCE: só com o dado ouvido em 15 ou mais: põe 1 de matéria uma categoria acima e +3 blocos, e o teto da obra sobe um (até a Épica, e nunca acima da mão); se a soma não chegar ao novo degrau, nasce DUAS abaixo',
   feia='-', defeito='quem encomendou espada não quer adaga: o prazo corre, e a encomenda é outra conversa. Crescer é aposta: perde-se matéria cara',
   resposta='obra com núcleo não corta (o núcleo não divide), nem a que já respondeu a um apuro (4)', quer='o freguês que sai com mais do que pagou, e conta', se_ve='o montante que virou a melhor adaga da cidade',
   porta=dict(feito='terminar uma obra que saiu duas abaixo do que tentava', mestre='ferreiro de adaga')),
# ---- PAR 7 · A PEÇA CRUA
'nasce_cru': dict(nome='Deixar Cru', lado='P', par=('tempera_luta','leva_brasa'), cobra='vivo', ess='fome', teto='normal', uso='OBRA', atr=None, blocos=0, vezes='uma crua por vez',
   g=(21,28,28,35,42,56),
   faz='arma, armadura ou escudo, Incomum ou melhor: nasce inteira, menos UM efeito, que fica por dar. Espera até g dias pela têmpera, e a essência que ela beber puxa o sorteio dele. Se a obra saiu sem efeito nenhum por dar, não há o que esperar: nasce comum, e a tela diz. **Com matéria que tem a deixa `vivo`** (tirada de bicho que continua vivo) ela já nasce bebida, com a essência dele, sem luta',
   feia='-', defeito='enquanto crua, bate ou protege 10% menos, e só vende como peça de um efeito a menos. Venceu: o efeito sai no sorteio liso. A que bebeu de bicho vivo guarda de quem: se aquela espécie acabar naquele ermo, o efeito dorme até ela voltar',
   resposta='quem a vê sem cor sabe o que falta: derruba quem a leva antes que beba, ou compra barato', quer='quem compra crua e sabe onde temperar', se_ve='uma lâmina sem cor, que parece esperar',
   porta=dict(mestre='capitão que prefere espada sem batismo, e o ferreiro dele', feito='uma obra que saiu com efeito que ninguém queria')),
'tempera_luta': dict(nome='Temperar na Luta', lado='C', par='nasce_cru', ess='sangue', teto='forte', ordem='têmpera em NOME', acoes=2, folego=1, vezes=1,
   g=(3,3,4,4,5,6),
   faz='com a crua na mão ou no corpo, mete-a no que há de forte ali: inimigo que arde, congela, sangra ou envenena; feitiço que acaba de cair em você; bicho de essência; chefe. Terminada a luta, o efeito sai na hora (`oficio.sorteia`): os daquela essência pesam g, os da oposta, zero. De chefe, +1, e a peça guarda o nome dele',
   defeito='são as 2 ações de peito aberto (`aberto` até o seu turno), no pior lugar da luta. Não se escolhe duas vezes: quem tem pressa bebe sangue de ladrão',
   resposta='derrubar quem se expôs; morrer o alvo antes', quer='o rival, que manda um homem com a crua dele para a MESMA caçada que a sua', se_ve='o fio muda de cor e não volta',
   porta=dict(feito='uma arma nova sua na primeira morte de bicho de essência')),
# ---- A BRASA : prepara para a crua, para qualquer obra e para o balde
'leva_brasa': dict(nome='Fogo na Panela', lado='P', par=('nasce_cru','choque_tempera'), ess='fogo', teto='normal', uso='colhe | acende OBRA | tempera IID', atr=None, blocos=1, vezes='uma brasa por vez',
   g=(3,3,4,5,6,7),
   faz='colhe fogo numa panela de barro: da sua oficina, da de um mestre que deixe, de árvore de raio, de casa que ardeu, de bicho de fogo morto há 1 bloco. Come 1 de carvão por dia e dura g dias sem voltar à forja. UM uso: ACENDE uma obra fora de casa (ali é forja; se a brasa é da sua, vale metade da sua oficina) · TEMPERA uma crua sem luta, com a essência do fogo de onde veio (peso 3) · na luta, `chamar panela em NOME` (1 ação): fogo a 2 casas, sem dado',
   feia='-', defeito='leva uma mão e um cuidado: chuva sem teto, rio e `encharcado` a apagam. Brasa de incêndio traz lembrança: quem perdeu a casa reconhece a peça (farpa `tomou`)',
   resposta='água', quer='ferreiro que perdeu a forja; quem acha que fogo de raio cura', se_ve='uma panela que ninguém pode carregar por ele',
   porta=dict(feito='uma noite na estrada com obra aberta em casa', mestre='ferreiro de caravana, ou fogueiro velho (16)')),
}
```
**Por que não repete o que há:** a Brasa na Cinza guarda um DADO, esta guarda FOGO e se gasta; o Ferro Me Contou mostra só a Matéria; a Lança sem Volta atira a haste e só o dono a cobra; o quebrador da 16 quebra por dor, na praça, e este para aprender, calado; o Enxerto (2) passa um efeito, Forjar Contra cala um. A Resposta da 3 nasce de saber de um bicho e cala o ativo do núcleo dele; esta nasce de uma peça quebrada e cala um efeito de gente: **uma peça leva uma OU outra**. O fogo que se carrega é um só, `marca.ativas.brasa`: o de 611 (12), os da saga e a brasa de clarão (4) e a brasa velha (16) são ele. **Fogo de nome dura o que a área dele diz, saiba-se ou não levar fogo; os g dias são do fogo comum.** Quem não sabe só tem o uso que aquela área dá; quem sabe tem os três.

## 5. COLETAR (8), VIAJAR (6), FALAR (6)
`arma`: a deixa que cria. `cobra`: a que gasta (`!` = sem ela não se faz). Campo do catálogo: coletar `trabalhar`, viajar `mover`, falar `convencer`; ritmo `dia`; `teto='normal'`. "Veio" inclui a matéria sem nome do ermo.
```python
COLETAR = {
'bate_escuta': dict(nome='Bater e Escutar', ess='som', arma='escuta', cobra='rumo', cam='coleta', atr='Percepção', contra=27, g=(1,1,1,2,2,3), custa='1 bloco num ermo de pedra ou gruta, com ferro na mão',
  faz='a pedra responde: até g veios que HÁ ali e ele não viu (o nome, se conhece o material; senão o sinal), e quantas unidades. Não havendo, "oco": poupa dias. Arma escuta no escolhido, 3 dias. Com rumo: +6',
  feia='o que mora ali ouviu: encontro certo neste bloco, e os dois se veem', defeito='a pancada anda: a chance de encontro do bloco dobra (com rumo, não), e quem coleta ali sabe que alguém procura',
  resposta='veio tapado responde "oco"; chuva forte e vento: contra +4', quer='mineiro; rói-ferro; quem perdeu gente em desabamento', se_ve='encosta a orelha na parede e para de respirar', porta=dict(mestre='mineiro ou anão da serra', feito='achar 3 veios')),
'arranca_uma': dict(nome='Arrancar de Uma Vez', ess='peso', arma=None, cobra='escuta!', cam='coleta', atr='Força', contra='o do material', g=(6,5,4,3,2,1), custa='os blocos de UMA unidade; o veio com 2 ou mais',
  faz='tira DUAS num teste só, com o contra +g', feia='a boca fecha 20 dias para todos, e ferida leve nos braços', defeito='falhou, perde as duas; e veio aberto assim não volta para `deixa_um` (9)',
  resposta='cada escora (1) tira 1 do g, e com 2 a boca não fecha. Planta e matéria viva não: morrem, e contam em `marca.arrancou`', quer='dono de mina com pressa; ladrão de veio', se_ve='sai correndo antes da poeira', porta=dict(feito='tirar 2 unidades no mesmo dia com bicho ou gente a caminho', mestre='mineiro')),
'tapa_boca': dict(nome='Tapar a Boca', ess='silêncio', arma='tapado (chão)', cobra='escuta!', cam='coleta', atr='Agilidade', contra=27, g=(10,15,20,30,45,60), custa='1 bloco, e 2 de madeira:0 ou pedra do lugar',
  faz='por g dias o veio some da notícia, da cobiça, da escolha do rival e da do coletor mandado; e responde "oco" a quem bate', feia='alguém viu: a notícia nasce hoje, com o lugar certo',
  defeito='tampa diz que ali vale: a cada 7 dias, 1 em 10 de ser achada (1 em 5 com coletor de mão 4 no ermo); quem acha tira primeiro, e conta de quem era a mão', resposta='olhar o musgo: quem entra no ermo acha tampa ALHEIA 1 vez em 3, e sempre depois de ter sofrido uma. Abri-la é tirar o que é de outro (farpa `tomou`, se ele souber)',
  quer='rival; contrabandista; a viúva que esconde uma cova', se_ve='o musgo de cabeça para baixo', porta=dict(sofrer='bater em pedra que mente e descobrir depois', mestre='ladino')),
'le_agua': dict(nome='Ler a Água', ess='água', arma='rumo', cobra=None, cam='coleta', atr='Percepção', contra=29, g=(1,1,2,2,3,3), custa='1 bloco à beira d\'água (brejo, serra, gruta, ou povoado vizinho de um deles); 1 por lugar por estação',
  faz='o que a corrente traz aponta UM ermo, a até g passos de estrada ou de vizinhança, onde há veio Raro ou melhor: a família da essência e o lado, nunca o nome. Arma rumo, 15 dias',
  feia='o rumo sai errado, e a tela diz o mesmo "a água parece dizer" (oculto)', defeito='na seca e no gelo não fala; com mina rio acima, quem prova passa mal: −2 no corpo até dormir', resposta='gente lavando minério rio acima: contra +6', quer='druida; tintureiro; quem procura quem envenenou o poço', se_ve='bebe, cospe e olha para o morro', porta=dict(mestre='druida ou barqueiro', livro='o livro de um poceiro')),
'segue_cava': dict(nome='Seguir Quem Cava', ess='sombra', arma='escuta', cobra=None, cam='manha', atr='Agilidade', contra='27 + metade do bônus de Percepção dele', g=(0,1,2,3,4,6), custa='o dia (4 blocos)',
  faz='atrás de quem tem mão 2+ em coleta ou caça e sai hoje, ou de um rói-ferro (3): mostra o veio de onde ele tira, quanto resta, e UMA coisa que ele faz lá e não conta (`pistas`, 14). g soma. Arma escuta naquele veio', feia='ele o leva a um lugar que não é o dele, e espera lá',
  defeito='visto, ele muda de veio e sabe; cavar ali em 30 dias dá farpa `tomou`', resposta='quem anda com cão; quem troca o rastro: segue-se quem não é ele', quer='guarda; cobrador; mulher de mineiro', se_ve='chega depois de você, e já sabe de onde você veio', porta=dict(sofrer='ter um veio seu tirado por outro', mestre='ladino ou caçador')),
'ceva': dict(nome='A Ceva', ess='fome', arma='ceva (chão)', cobra=None, cam='caça', atr='Percepção', contra=27, g=(3,4,4,5,6,7), custa='1 bloco e 3 de comida (ou 1 de sal) num ermo',
  faz='escolhe a espécie que vive ali. Do 2º dia ao dia g, quem voltar a encontra sem rastrear e a vê primeiro', feia='veio outra coisa: a maior espécie do ermo, e ela o esperava',
  defeito='comida no mato é de quem acha: se o povoado vizinho está com a comida cara, quem come é gente (pegada de criança). A terceira no mesmo ermo em 30 dias: a espécie desce à vila', resposta='bicho que pensa (corvo, raposa, o que tem nome) não come duas vezes; chefe nunca come', quer='caçador; quem tem fome; quem quer um bicho perto da casa de outro', se_ve='sal no chão, limpo demais, ao lado de pegada', porta=dict(mestre='caçador', feito='três caças da mesma espécie', quase='passar fome no ermo')),
'tira_vivo': dict(nome='Tirar sem Matar', ess='vida', arma='vivo', cobra='ceva!', cam='caça', atr='Agilidade', contra='27 + 4 por categoria do bicho', g=(0,1,2,3,4,6), custa='1 bloco, de mãos vazias: a arma fica no chão',
  faz='da espécie cevada tira 1 unidade de UMA parte que ela já dá e que cresce de novo (pelo, sangue, presa caída, peçonha, pena), sem luta; e ela continua na conta do ermo. Cada cabeça dali dá uma vez em 28 dias (`mundo.oculto[\'ativas/tosa\'][\'LID@ESPÉCIE\']` = os dias): acabaram as cabeças, a ordem é recusada. Arma vivo naquela matéria, 7 dias. g soma', feia='o bicho o pega: ferida, e a luta abre colado',
  defeito='falhou, a luta abre colado e a arma está a 1 ação; aquela espécie não aceita mão dele ali por 30 dias', resposta='bando: contra +4 por cabeça além da primeira', quer='druida (é a única que ele aprova); alquimista', se_ve='volta do mato com a mão cheia de pelo e sem arma', porta=dict(mestre='druida', feito='poupar um bicho que estava na mão')),
'paga_mato': dict(nome='A Paga do Mato', ess='elo', arma=None, cobra=None, cam='coleta', atr='Vontade', contra=27, g=(1,1,1,2,2,3), custa='uma peça que ELE forjou, Incomum ou melhor, deixada na raiz ou na pedra; 1 bloco; 1 por ermo por estação',
  faz='volta em 7 a 15 dias. O mato leva a peça e (a) desfaz até g estragos dele ali: boca fechada, espécie que desceu, planta arrancada (o teto volta a 1), ou (b) deixa matéria que SAI do veio ou da coleta do ermo, até a categoria da peça e metade do valor dela', feia='a peça ficou, enferrujada até a raiz: −1 de categoria',
  defeito='1 em 6: quem levou foi gente. A peça volta na mão de um salteador, com o seu sinal', resposta='ermo sem veio nem coleta não tem com que pagar; peça roubada, ou de outra mão, ele recusa', quer='druida; viúva de lenhador; goblin', se_ve='uma ferradura na raiz, sem ninguém explicar', porta=dict(mestre='velho de povoado de mata', heranca='de quem vivia do mato')),
}
VIAJAR = {
'diz_errado': dict(nome='Dizer Aonde Não Vai', ess='sorte', arma='boato', cobra=None, cam='comércio', atr='Astúcia', contra=27, g=(0,1,2,3,4,6), custa='1 bloco, na taverna ou a uma pessoa com nome, antes de sair',
  faz='planta um destino (g soma). Quem o espera (desafeto pronto, ladrão de cobiça, cobrador, rival) vai para a estrada errada: não aparece nesta viagem. Arma boato naquela estrada, até o fim dela. Não havendo ninguém, a tela NÃO diz', feia='acreditaram no contrário: quem espera está na estrada certa, avisado',
  defeito='quem ouviu e descobre: farpa `mentira`. E a primeira pessoa com nome que passar pela estrada falsa em 7 dias leva o encontro que era seu', resposta='quem gosta de você (opinião 4+) percebe, e pergunta; estrada com os seus marcos', quer='contrabandista; noiva em fuga; capitão', se_ve='despede-se de três pessoas com três destinos', porta=dict(mestre='bardo ou ladino', feito='escapar de quem o esperava', sofrer='esperar em vão por alguém')),
'espera_curva': dict(nome='Esperar na Curva', ess='espinho', arma='silêncio (se escolhe falar)', cobra='boato! ou isca! ou ceva!', cam='caça', atr='Agilidade', contra=29, g=(0,1,2,3,4,6), custa='2 blocos parado (com isca, nenhum); com boato, é na estrada FALSA que se espera',
  faz='g soma. Quem foi atrás de você (ou o bicho que veio comer) chega, e você o vê primeiro. Escolha: ATACAR (perde o primeiro turno), FALAR (arma silêncio com ele: ele diz quem o mandou ou responde uma pergunta, e só depois põe a mão na arma), ou DEIXAR PASSAR e seguir até quem o mandou', feia='ele esperava na curva antes',
  defeito='não vindo ninguém, foram-se os blocos e a deixa. Atacar quem ainda não fez nada é emboscada: crime onde há guarda, e a vila conta assim', resposta='cão, gralha ou batedor na frente: contra +6', quer='guarda; desafeto (ele faz com você)', se_ve='senta de costas para a estrada, e ouve', porta=dict(sofrer='uma emboscada, e viver', mestre='caçador', quase='cair numa')),
'dois_fogos': dict(nome='Dois Fogos', ess='fogo', arma='isca', cobra=None, cam='caça', atr=None, contra=None, g=(1.5,1.4,1.3,1.2,1.1,1.0), custa='2 de madeira:0 ao acampar',
  faz='sem dado. Acende um fogo longe e dorme sem nenhum. O encontro da noite vai ao fogo falso: você o vê primeiro, e pode sair sem teste, falar, ou cobrar na curva. Arma isca, só esta noite', feia='-',
  defeito='o fogo se vê de longe: a chance de encontro da noite × g. Dormiu frio: a noite não tira cansaço; na neve não se faz. E quem vinha pedir abrigo também acha o fogo vazio', resposta='o que caça pelo cheiro e o morto que anda não olham fogo: vêm a você', quer='mercador só; tropa; a mulher que viaja com criança', se_ve='um fogo longe da estrada, e ninguém junto dele', porta=dict(quase='assaltado dormindo', mestre='mercador de estrada ou soldado')),
'troca_rastro': dict(nome='Trocar o Rastro', ess='vento', arma=None, cobra='ceva (melhor), ou nada', cam='caça', atr='Astúcia', contra=27, g=(2,2,3,3,4,5), custa='1 bloco na estrada; só com alguém atrás (fugiu, desafeto, carga de cobiça)',
  faz='por g blocos, quem vem atrás segue outro, e você escolhe QUEM: a sua ceva naquele ermo (eles acham o bicho comendo, e a perseguição acaba), um bicho qualquer (3 de comida), ou o próximo que vier (de graça)', feia='seguem os dois',
  defeito='o próximo que vier tem nome: em 3 dias alguém que faz aquela estrada perde metade da bolsa para o bando, ou se fere; se souberem, farpa `outro_lado`', resposta='faro (cão, lobo, goblin): só água ou neve caindo corta', quer='fugido; caçador furtivo', se_ve='atravessa o rebanho dos outros sem precisar', porta=dict(feito='fugir duas vezes na mesma viagem', mestre='caçador')),
'paga_noticia': dict(nome='Pagar com Notícia', ess='veneno', arma='conhecido (chão)', cobra='tapado (vale 2 pedágios)', cam='comércio', atr='Carisma', contra=25, g=(50,60,70,80,90,100), custa='uma coisa VERDADEIRA que você sabe, dita ao bando',
  faz='abate g% do pedágio. O que você disse acontece em 7 dias: a caravana é assaltada, a casa sem guarda é roubada, o veio dito é cavado. Arma conhecido naquela estrada, 60 dias: o bando fala antes, e você pode cobrar UMA coisa (escolta de um trecho, um nome, uma peça de volta). Com tapado, arma também boato naquele ermo, 7 dias: você sabe onde eles vão estar', feia='já sabiam: pedágio inteiro e mais metade',
  defeito='você virou quem conta. Se a guarda pega um deles, o seu nome sai 1 vez em 4 (crime; farpa em quem perdeu). Mentir passa hoje: na mesma estrada, em 60 dias, taxa × 3 e sem conversa', resposta='bando sem prata não quer notícia, quer pão; desafeto não negocia', quer='o bando; a guarda; o mercador de quem você sabe a carga', se_ve='o bando já sabe o que vai na carga', porta=dict(sofrer='ser a notícia de outro', feito='pagar 3 pedágios', mestre='mercador ou taverneiro')),
'crava_marco': dict(nome='Cravar os Marcos', ess='terra', arma=None, cobra=None, cam='coleta', atr=None, contra=None, g=(1,1,2,2,3,3), custa='1 de metal:0 por bloco da estrada, e a viagem leva 1 bloco a mais, uma vez',
  faz='sem dado, e fica (`marcos={de,dia}` na estrada). Ferro com o seu sinal nas encruzilhadas: neblina, neve e noite não somam mais bloco ali para NINGUÉM; você foge ali com +g; e a cada 30 dias uma notícia daquela ponta chega a você no dia certo', feia='-',
  defeito='o seu sinal diz por onde você anda: `diz_errado` e `troca_rastro` não valem nessa estrada, e o desafeto o acha nela. Mais gente passa: em 60 dias, o bando ganha 1', resposta='quem quer a estrada morta arranca: 2 blocos, e 1 em 3 de ser visto', quer='mercador; rei com exército; salteador', se_ve='conta em voz baixa, na estrada, e falta um', porta=dict(feito='10 viagens na mesma estrada', mestre='anão ou pedreiro', livro='um roteiro de tropeiro')),
}
FALAR = {
'cala_espera': dict(nome='Deixar o Silêncio Trabalhar', ess='silêncio', arma='silêncio', cobra=None, cam='comércio', atr='Vontade', contra='25 + metade do bônus de Vontade dele', g=(0,1,2,3,4,6), custa='1 bloco à frente da pessoa, sem pedir nada',
  faz='g soma. Ele fala primeiro: diz o que quer de você, ou o preço que cobraria pelo que você ainda não pediu (a tela mostra o do "ganha com um preço" antes do pedido). Arma silêncio com ele, até o fim do bloco seguinte', feia='ele se ofende e fecha a conversa do dia',
  defeito='falhou, quem fala primeiro é você: o pedido de hoje leva −2. Entre anões e na guarda, calar é resposta: conta como "não"', resposta='Vontade igual ou maior que a sua; criança; quem está de luto', quer='mercador; confessor; juiz', se_ve='olha a peça e não diz nada', porta=dict(sofrer='perder dinheiro para um calado', mestre='mercador de mão 4')),
'verdade_troca': dict(nome='Uma Verdade por Outra', ess='luz', arma=None, cobra='silêncio (sem ela, há dado)', cam='comércio', atr='Empatia', contra=31, g=(1,1,2,2,3,3), custa='uma coisa verdadeira SUA, que ele não sabia; cada uma serve uma vez por pessoa',
  faz='ele responde uma pergunta com verdade. g diz até onde: 1, de outra gente ou lugar; 2, dele mesmo; 3, o que ele esconde (com o preço de tocar no que esconde, 14). Pode dizer "isso não" uma vez, e você troca a pergunta', feia='ele conta a sua a quem não devia, hoje',
  defeito='a sua verdade fica com ele (`dito`): vira boato, vira prova contra você (1 em 6 por mês), ou vira carinho, se ele gosta de você', resposta='quem mente por ofício dá meia verdade, e a tela diz "respondeu depressa demais"', quer='bardo; espião; quem está só', se_ve='conta uma culpa pequena, e espera', porta=dict(feito='contar uma verdade que lhe custou', mestre='bardo ou sacerdote')),
'poe_obra': dict(nome='Pôr a Obra na Mesa', ess='peso', arma=None, cobra='silêncio (dobra)', cam='forja', atr=None, contra=None, g=(2,3,4,5,6,6), custa='uma peça que ELE forjou, sobre a mesa, à vista de quem estiver',
  faz='no próximo pedido deste bloco a obra fala por ele: +2 por categoria dela acima da melhor peça que a pessoa tem (+4 com silêncio), até g. É a fala de quem não sabe falar', feia='(a do pedido) a peça tem um defeito, e quem o acha é ele: −4 de opinião, e a mesa inteira ouviu',
  defeito='no "ganha com um preço", o preço que ele pede é A PEÇA. Cada peça serve uma vez por pessoa. Se é Rara ou melhor, cobiça +1', resposta='outro ferreiro na sala aponta a falha: −4 (o que gosta de você, cala)', quer='nobre; ladrão; o rival que mede', se_ve='põe a peça na mesa e olha para o chão', porta=dict(feito='vender uma peça a quem não queria comprar', mestre='ferreiro de mão 6')),
'testemunha': dict(nome='Chamar Testemunha', ess='elo', arma=None, cobra='um "sim" ou promessa de hoje!', cam='comércio', atr=None, contra=None, g=(1,2,3,5,8,99), custa='1 bloco; um terceiro com papel (sacerdote, escriba, guarda, taverneiro, ancião) presente, e um favor devido a ele (14)',
  faz='sem dado. O combinado passa a ter olhos: enquanto a testemunha viver ali, o outro não falta com a palavra, e g pessoas do lugar sabem', feia='-',
  defeito='prende os dois: faltando VOCÊ, a farpa `palavra` nasce com peso 5 e as g pessoas perdem 2 de opinião. E o combinado deixou de ser segredo', resposta='a testemunha morre, muda ou se vende; negócio proibido no reino, ela denuncia', quer='quem empresta; pai de noiva; quem já foi enganado', se_ve='molha a pena antes de perguntarem', porta=dict(sofrer='ser enganado num combinado', mestre='escriba ou sacerdote', livro='um formulário de cartório')),
'pede_muito': dict(nome='Pedir para Ouvir Não', ess='vazio', arma='não', cobra=None, cam='comércio', atr='Carisma', contra='o do pedido grande', g=(2,3,4,5,6,6), custa='o pedido de hoje, dois degraus acima do que você quer',
  faz='rola o pedido grande, de verdade. "Não": arma não com ele, 2 dias, e o pedido menor leva +g, mesmo hoje. "Sim": é seu, e agora você deve um favor DO MESMO TAMANHO, com prazo de 30 dias', feia='ofendeu: nada se pede ali por 7 dias',
  defeito='1 vez por pessoa a cada 30 dias; na segunda ele já ri. Quem ouviu passa a achá-lo ganancioso: −1 em um presente', resposta='mão 4 em comércio percebe: o pedido menor leva −4', quer='filho de nobre; emissário', se_ve='pede a taverna inteira para ganhar uma cadeira', porta=dict(sofrer='ceder o pequeno depois de negar o grande', mestre='taverneiro ou mercador', feito='ouvir 5 nãos')),
'levanta_vai': dict(nome='Levantar e Ir Embora', ess='gelo', arma=None, cobra='não! ou um "ganha com um preço" de agora!', cam='comércio', atr=None, contra=None, g=(35,45,55,62,70,75), custa='larga o que estava na mão',
  faz='não aceita o preço. Em 1 a 3 dias, com g% (rolado na hora, guardado ao Mestre), ele vem atrás e aceita por metade; se não, a porta fecha 30 dias', feia='-',
  defeito='o que você quis fica à venda esses dias, e outro pode levar; se era urgente para alguém, farpa `esperou`', resposta='há outro do mesmo papel no lugar, ou você tem prazo correndo e ele sabe: g pela metade', quer='mestre de guilda; herdeiro', se_ve='ele agradece, e já está na porta', porta=dict(feito='recusar dinheiro de que precisava', mestre='mercador')),
}
```

## 6. O que fica na terra e na boca: as deixas
| Deixa | Onde, e quanto dura | Quem arma | Quem cobra |
|---|---|---|---|
| escuta | cabeça, 3 dias | bate_escuta, segue_cava | arranca_uma OU tapa_boca (nunca as duas: tirar já, ou guardar) |
| rumo | cabeça, 15 dias | le_agua | bate_escuta no ermo apontado |
| boato | cabeça, a viagem (ou 7 dias, no ermo vendido) | diz_errado, paga_noticia com tapado | espera_curva: o caçador vira caça |
| isca | cabeça, a noite | dois_fogos | espera_curva, sem gastar bloco |
| vivo | cabeça, 7 dias | tira_vivo | nasce_cru: a peça já nasce bebida |
| silêncio | cabeça, 1 bloco | cala_espera, espera_curva | verdade_troca sem dado OU poe_obra dobrada |
| não | cabeça, 2 dias | pede_muito | o pedido menor OU levanta_vai |
| ceva | chão, g dias | ceva, de qualquer um | tira_vivo OU espera_curva OU troca_rastro, de qualquer um |
| tapado | chão, g dias | tapa_boca, de qualquer um | o dono: paga_noticia. Quem acha: o veio |
| conhecido | chão (a estrada), 60 dias | paga_noticia | um pedido ao bando, uma vez |

## 7. O que se encadeia, o que briga, o que fecha
**Sete encadeamentos que atravessam** (a prova confere que fecham): *le_agua → bate_escuta → tapa_boca* (um veio que só você sabe) · *diz_errado → espera_curva → verdade_troca* (pega vivo quem o caçava, e ele fala) · *ceva → tira_vivo → nasce_cru* (a espada que bebeu de um bicho que continua vivo: agora você tem um motivo para guardar aquele mato) · *ceva → troca_rastro* (quem o seguia acha o urso) · *cala_espera → poe_obra → testemunha* (o ferreiro que não sabe falar fecha com o nobre) · *tapa_boca → paga_noticia → espera_curva* (vende o veio ao bando e espera por ele na boca) · *quebra_ler → forja_contra*, ou *→ sei_onde* (a mesma peça quebrada serve à bancada ou à guerra, nunca às duas).
**Briga:** `ceva` e `dois_fogos` no mesmo ermo (o cevado vem ao fogo) · `dois_fogos` e a Lei do Fogo (9): hóspede não senta em fogo vazio · `crava_marco` com tudo que esconde · `cala_espera` com o Fio da Conversa no mesmo bloco · `testemunha` que ouviu o seu `diz_errado`: recusa · `cobra_junto` com qualquer plano de prender vivo · peça em uso com a essência OPOSTA à do gesto: contra +4, ou −2 no acerto (a tela diz qual peça).
**O que fecha porta** (por ato, não por lista):
1. Pagou com notícia, e o seu nome saiu: por 182 dias ninguém naquela região aceita ser sua testemunha.
2. Arrancou de Uma Vez há menos de 91 dias: druida nenhum lhe ensina `tira_vivo`, `le_agua` nem `paga_mato`.
3. Quebrou uma peça de mestre vivo, e ele soube: esse não lhe ensina mais nada.
4. **Quem ensina uma metade não ensina a outra:** ou não sabe, ou não diz que há outra. `da_gente` nunca põe as duas de um par na mesma pessoa. A que falta se procura, se sofre, ou se acha num companheiro.

## 8. As portas, e o que é "?"
| Porta | O que se faz | Quanto | Origem no registro, e teto do grau |
|---|---|---|---|
| **mestre** | `ativas.py aprende K de=PID` (um caminho só, para as 40). As de golpe: as regras de hoje (estima, ou o salário dele). As de fora: **cobra coisa, e não prata**: um veio, uma peça, uma verdade, 3 dias de serviço | golpe: 10 blocos (forte, 20); fora: 6, juntos e NO lugar do gesto | `mestre`, 4 |
| **feito** | o de `porta`; o jogo pergunta uma vez: "fica com isto?" (recusou: volta em 91 dias) | na hora | `estalo`, 3 |
| **sofrer** | outro fez isso com você, e você percebeu (`sofreu[K]`) | 2 vezes, e depois 6 blocos sozinho | `estalo`, 3; e +2 contra quem lhe fez |
| **quase-morte** | sair da luta ou da fome com 1 de PV: abre a que o teria salvado (só as que têm `quase`) | na hora, com o cansaço cheio | `estalo`, 3 |
| **herança** | conviveu 28 dias com quem morreu: UMA das dele, a que mais usava | 10 blocos com uma coisa dele na mão | `legado`, 5 |
| **livro** | só as que têm `livro` | 10 blocos | `livro`, 4 |
| **criar** | seção 9 | seção 9 | `criada`, 3; depois de ensinar, a origem vira `mestre:PID` do aluno, 4 (as `origens` dela levam `Me`) |

`origens` do catálogo sai das portas (mestre `Me`, feito, sofrer e quase `E`, herança `Lg`, livro `Lv`). Ele pode passar do teto como hoje: outro mestre, com grau acima.
**O que aparece "?".** `ativas.py` lista as sabidas e as de `se_ve` visto: "um mineiro bate na pedra e para de respirar: ?". `faz` se escreve (página `hab/K`) quando ele a viu agir e dar certo; `defeito`, quando a viu falhar, quando o mestre diz, ou na primeira falha feia dele; `resposta`, quando alguém a usou, ou quando ele apanhou dela. `porta` nunca se mostra: o Mestre a deixa acontecer. As páginas da mão alheia vão ao caderno como `hab/mao@PID` e `hab/resp@K` (sem capítulo novo).

## 9. CRIAR A SUA
**9.1 A faísca.** Num teste que ele já ia fazer fora da luta (coletar, rastro, fuga, andar escondido, pedir, obra), diz antes: `ativas.py faisca MOMENTO VERBO "o gesto"`. O teste leva contra +3 (na obra, −3 na Técnica): é um jeito que ninguém faz. Passou (ou a obra saiu na categoria): 1 faísca. Precisa de **3, em 3 dias, em 2 lugares, com o mesmo verbo** (na obra, 3 obras). Uma aberta por vez; 60 dias parada, apaga.
**9.2 O erro faz o defeito.** A primeira falha no caminho o escreve, e ele não escolhe:
```python
ERRO = {   # falhou por até 4, até 9, mais
 'forjar':  {4:'leva 1 bloco a mais', 9:'come 1 de carvão e 1 de matéria comum a mais',                          99:'a peça sai com 10% menos durabilidade'},
 'coletar': {4:'leva 1 bloco a mais', 9:'deixa rastro: quem vier em 7 dias sabe o que você fez',                 99:'machuca a mão: −2 no próximo teste de mão do dia'},
 'viajar':  {4:'leva 1 bloco a mais', 9:'só serve sozinho: com companheiro, não se faz',                         99:'quem o vê uma vez reconhece: a mesma pessoa não cai duas'},
 'falar':   {4:'gasta o pedido do dia', 9:'quem está em volta entende o que você fez',                           99:'a pessoa gosta 1 a menos de você, dê certo ou não'}}
```
**Se as 3 vieram sem falha nenhuma, ela nasce com o defeito em branco:** "ninguém sabe ainda o que ela cobra: ?". A primeira falha o escreve **uma linha pior** (a que já era a pior: a pior, e em dobro). Quem nunca erra não sabe o que tem na mão.
**9.3 Fechar.** `ativas.py fecha "Nome" paga=A,B resposta=R [cobra=DEIXA]`: 10 blocos em até 14 dias, e o nome é dele. Nasce `jeito_PID_N`, origem `criada`, na vaga "o que levo".
```python
VERBO = {   # medida 1, 2, 3 (cresce com o grau: 1,1,2,2,3,3); os momentos em que cabe
 'mostra':   ('forjar coletar viajar falar', 'abre 1 página "?" do que está à vista ou na bancada, até Incomum', 'até Rara', '2 páginas, até Épica'),
 'esconde':  ('forjar coletar viajar',       'uma coisa sua sai da vista (cobiça, notícia, coletor, quem examina) por 3 dias', '7', '15'),
 'antecede': ('coletar viajar',              'no encontro deste bloco, "eles viram" vira "os dois se viram"', 'você viu', 'você viu, e escolhe a distância'),
 'troca':    ('forjar coletar viajar falar', '1 unidade do custo se paga com outro bem seu, de igual categoria e base', '2 unidades', '3, ou 1 bloco'),
 'segura':   ('coletar falar',               'falha por até 3 não destrói nem ofende: só perde o tempo', 'até 5', 'até 8'),
 'chama':    ('forjar coletar falar',        'no bloco seguinte vem alguém do lugar (ou bicho do ermo)', 'você diz o papel ou a espécie', 'e vem de boa vontade'),
 'prende':   ('falar',                       'o "sim" de hoje vale 7 dias sem que ele volte atrás', '15', '30, para os dois'),
 'desvia':   ('viajar',                      'o encontro deste bloco passa ao largo, por 3 de comida ou 1 peça Comum', 'por 1 bloco', 'por nada, 1 por viagem'),
 'apressa':  ('forjar coletar viajar',       'trabalho de 4 blocos ou mais sai com 1 a menos', 'de 3 sai em 2', 'de 2 sai em 1')}
PAGA = dict(bloco=1, materia=1, noite=1, deixa=2, opiniao=2, nome=2, peca=2, ferida=3)
#  1 bloco · 2 unidades da faixa do lugar, ou 3 de comida · a noite não descansa · gasta a deixa dita · −2 em quem está na cena · nasce notícia sua · 1 de durabilidade (perde-se a peça na falha feia) · ferida leve
PRECO = {1: 1, 2: 3, 3: 5}      # `paga=` é uma lista em ordem (pode repetir) que soma 5 ou mais; cada uso cobra os primeiros dela até chegar ao PRECO da medida usada; contra 27, 31, 37
ATR = dict(forjar='Inteligência', coletar='Percepção', viajar='Agilidade', falar='Carisma')
RESPOSTA = ('quem já a viu 2 vezes', 'chuva, neve ou vento', 'outro com mão 4 no mesmo caminho', 'bicho de faro, ou morto', 'gente que lhe quer mal (opinião −2)', 'a essência oposta em uso, em qualquer dos dois')
```
**9.4 Limites.** Uma criada até o nível 24, mais uma a cada 25, até 4. Uma vez por dia; a medida 3, uma a cada 7. `apressa` não pode pagar com bloco; `troca` e `apressa` não se somam a outra redução do mesmo custo. Igual a uma das 27 de fora no verbo, momento e deixa: o jogo recusa, e diz de quem é. Nunca dano, prata, categoria de obra, cura nem segredo. **Golpe não se cria aqui:** golpe próprio já nasce do jeito e da trança (`evolui`).
**9.5 Depois de criada.** Cada uso à vista de gente soma 1 em `vista`.
- **Segredo** (0 a 4): ninguém tem a resposta pronta. Contra −2.
- **Cópia** (5): na virada do mês, o rival, ou o mais hábil do caminho que a viu, faz a dele com **outro defeito** (o seguinte na tabela). Ver a cópia é o jeito de achar versão melhor da própria: pode-se trocar de defeito com 10 blocos ao lado dele.
- **Costume** (12, ou 3 alunos): o reino aprendeu a resposta. Contra +4 ali; em troca, o nome: gente daquele caminho o recebe com +2 na primeira conversa. Orvália registra e cobra selo; em Quitânia, quem a vendeu por papel não a usa mais lá; Grundar pergunta de que casa saiu; Sete Marés não pergunta.
- **Escola**, a qualquer hora: ele ensina (6 blocos). O aluno que a usa e vive para contar lhe abre o grau 4 e a chama pelo nome dele; pode também vendê-la, e o preço fica com o aluno.

## 10. O que o MUNDO faz com elas
**Quem tem, fora da luta:** `ativas.da_gente(E, pid)`, pura (`sorte_fixa`), nada gravado: mão 4 num caminho, uma das dele; mão 6, duas (nunca de um par só). Papel sem mão: bardo e escriba, uma de falar; druida, uma de coletar. A lista fixa passa por cima (`tabelas_segredo.ATIVAS['fixas']`, copiada do SÓ O MESTRE; vale também para as de golpe). Quem ensina é quem tem.
```python
QUEM = {   # na luta: (as que pode ter, chance por luta de tê-la, grau). No máximo 2 por bando e 1 por pessoa; sorte_fixa(E, 'ativa|dia|lugar|nome')
 'capitão': (('conta_tres','canta_golpe'), .35, 'min(4, nível // 15)'), 'guarda': (('conta_tres','corda_dois'), .10, 1), 'salteador': (('corda_dois','bate_dois','deixa_ferro'), .20, 1),
 'aventureiro': (('eu_disse','cobra_junto','recolhe_corda','arranca_ferro'), .25, 'min(4, nível // 15)'), 'culto': (('toma_mal',), .30, 1), 'goblin': (('conta_tres',), .40, 0),
 'ferreiro': (('choque_tempera','sei_onde'), .15, 'mão // 2'), 'urso|trasgo|ogro|gigante': (('arranca_ferro',), 1, 0) }   # o bicho não aprendeu: faz. Tira o ferro do corpo e o joga em quem o pôs
```
- **O robô prepara e cobra:** `luta.decide` pergunta "há no campo algo que sei cobrar?" (cobra), depois "tenho aliado que cobra o que sei preparar?" (prepara), senão luta como hoje. Vale para a companheira e para o salteador. Quem cobra com `cobra_junto` espera 2 estados no alvo.
- **Quem se guarda no três:** índole (11) `couro_velho`, `cao`, `conta_certa`, sempre; o resto da gente, 6 em 10; bicho, nunca. É o que faz o Bater no Dois valer.
- **Quem lê você:** o inimigo com `canta_golpe` canta a SUA ação mais repetida das duas últimas rodadas. A tela avisa ANTES da sua ordem: "Fulano olha o seu pé: espera outro golpe."
- **O rival que quebra a sua obra** (a cada 91 dias, por `sorte`; só se `mundo.oculto['oficina/quebra_ano']` não é este ano, e ele o grava: uma por ano, e nunca no ano do quebrador da 16): ferreiro de mão 3+ e fama abaixo da sua compra, com a bolsa dele, a sua peça mais cara à venda até 3 estradas, e a quebra. Metade das vezes aprende a SUA mão; na outra, forja contra o efeito dela. Notícia: "venderam a sua melhor, e não se sabe a quem." Três saídas: mudar de matéria, comprar uma dele, ou ir falar.
- **A arma que foi embora num corpo** tem dono e lugar (`['item', iid, 'dono', 'poe', PID ou bando]`): volta pela 16, pela 14 ou por uma loja.

| Quem | O que faz com ela | Como o jogador sente |
|---|---|---|
| mercador de mão 4 | cala quando ele vem vender; levanta-se, se ele pediu demais | "Ele olha a peça e não diz nada." Falar primeiro: preço −10%. Calar também: Vontade contra 27. Sair: ele volta 1 vez em 2 |
| rival de forja | tapa um veio; segue VOCÊ depois da 3ª ida ao mesmo ermo; tempera a crua dele na sua caçada | a pedra "oca" que não era; o veio que tinha 3 e tem 1; um homem de espada sem cor à sua frente |
| desafeto | espera na curva; do nível 20, lê o boato | quem mente sempre o mesmo rumo é pego |
| salteador | paga com notícia ao contrário: vende o SEU nome | o bando sabe o que vai na carga |
| caçador, druida | põem ceva e tiram vivo; o druida cobra quem arranca (−3, e a porta fecha até uma Paga do Mato) | uma ceva que não é sua, e serve |
| senhor, rei | contratam quem crava marco; na guerra, arrancam os do outro | estrada que anda, estrada que some |

`virada`, de 7 em 7 dias, até 3 pessoas: um rival tapa ou acha, uma ceva alheia aparece, uma tampa vence; e a peça que bebeu de bicho vivo olha se ele ainda há. Na primeira vez, notícia; depois, só efeito.

## 11. Os pontos de `ganchos.py`
| Ponto | O que faz |
|---|---|
| `luta.ordem` · `luta.opcoes` | põe `S['ordens'][NOME] = dict(acao='var', ac=['atv', K, ALVO, extra], diz=...)` para os 17 `chamar` (os 12 de lutar, `rebite`, `têmpera`, `panela`, `avisa`, `corta`); PALAVRA que não é daqui: None; a de 0 ações devolve o texto e não mexe em `S['ordens']`; recusa em `sys.exit` limpo, antes do dado. Só mostra a que pode sair AGORA, até 2; a que falta metade diz por quê ("falta: ele estar quente") |
| `luta.acao` · `luta.ato` · `luta.linha` | executa as tuplas `('atv', K, ALVO, extra)`; a de 2 ações põe `f['var_mais'] = 1` (pedido 2) · "conta: dois" · preparo, ferro no corpo, corda |
| `luta.golpeou`, `luta.errou`, `luta.pisou`, `luta.lancou`, `luta.fecha_rodada` | **é aqui que se confere o que foi cantado** (`luta.acao` só recebe ação de módulo): golpe = bate, passo por querer = anda, feitiço ou tiro = lança, nada disso até o fim do turno = guarda |
| `luta.golpeou`, `luta.feiticou` | marca `quente` e ferro de seta; fecha `deixa_ferro`, `choque`, `cobra`; passa o mal tomado; metade do raio pela corda |
| `luta.fixo` · `luta.pilha` | acerto do três, do dois, do `onde quebra`, e o +3 de quem foi mal lido · os dano% |
| `luta.dano`, `luta.feitico` · `luta.protecao` | só cortam: o Eu Disse, a metade do `onde quebra`, os −10% da arma crua, o Forjar Contra · os −10% da veste crua |
| `luta.turno` · `luta.pisou` · `luta.fecha_rodada` · `luta.caiu` · `luta.decide` | repõe a ordem da conta (a que havia vai em `antes`), dá os golpes do dois, renova o `lento` do ferro · tropeço na corda · a conta anda ou se perde, e quem arde fica anotado `quente` · quem cai solta corda, ferro e conta · o robô |
| `ficha.gente` · `ficha.peca` | `F['atv_tem']` do `QUEM` · `w['feito_por']` (o mesmo que a 5 copia; `w['mao']` já é a mão de quem luta), o que a peça cala (`contra`) e a crua |
| `luta.volta` · `luta.depois` | balde e brasa gastos, corda, arma que foi embora, durabilidade · a crua que bebeu sorteia, com a linha na tela |
| `obra.valor` | a sobra em `na_parte(c,'materia',...)`, o −2 da que esfriou, `c['teto']` do CRESCE, metade da oficina na brasa; `x['caiu']` na parte ouvida |
| `obra.nasce` · `obra.pesos` · `obra.fechou` · `obra.mostra` · `peca.mostra` | tira 1 de `efeitos_livres` (e corta `cheios_livres` a isso) da crua e da forjada contra · o puxão · escreve em `peca/IID` · o que se ouviu e as duas saídas · "crua, até o Dia N" |
| `coleta.chance` · `coleta.rendeu` · `ermo.entra` | o g do arranca_uma · a segunda unidade, do mesmo veio e no mesmo efeito; boca fechada · ceva à espera (sua ou alheia), musgo torto, paga do mato |
| `passiva` (gancho `encontro`) | −1 na pancada (a chance dobra), −0,5 a 0 nos dois fogos. Quem tem passiva de classe que tira encontro fica com a dela |
| `viagem.encontro` (`encontro, E, pid, v`; novo, aceito) | recebe o encontro e devolve o trocado: boato, isca, rastro, conhecido, e os verbos `desvia` e `antecede` |
| `viagem.bloco` · `viagem.chega` | marcos · fim do boato, e quem pagou por ele |
| `fala.conta` · `fala.depois` | poe_obra, pede_muito, o −2 do silêncio perdido (até +6 no todo) · grava o "não", a peça pedida, a testemunha |
| `noticia.diz` · `bloco` · `heranca` · `morte` | veio tapado cala · a brasa come, dormiu frio · a que o morto mais usava · testemunha que morreu |
| módulo | `virada` (primeira linha `if not G.vale(E): return`), `mesa`, `voce`, `retomar`, `so_mestre`; `ativas.registra(E)` ao lado de `evolui.registra` (as criadas voltam ao catálogo a cada carga) |

**Comandos** (em `tabelas_palavras.py`; erro com `sys.exit`): `ativas.py` · `ver K` · `usa K [ALVO] [...] [vai]` · `leva A,B,C` · `aprende K de=PID` · `faisca` · `fecha` · `solta DEIXA` · `balde água|óleo` · `corda`. **MESA:** uma linha, só se há deixa, faísca, crua, brasa ou balde, até 200 bytes: "Armado: escuta nas Grutas do Vento (até amanhã) · a espada crua, até o Dia 451".
**Pedidos ao integrador** (uma linha `# (variedade)` cada): (1) aceito: a `_conta` da 9 pula registro com `fora`; (2) `luta._turno`, logo depois de `luta.acao`: `pula = f.pop('var_mais', 0); f['atordoado'] += max(0, pula - min(resta, base - feitas)); feitas += pula`, como a única já faz (sem isto, ação de módulo custa sempre 1; a que não coube neste turno se paga no outro); (3) `oficio.valor`: reler `un_d = c.get('un_d')` depois do ponto `obra.valor`, para o dado ouvido entrar como `fixo` na chance da tela (no dado, `teste.rola_partes` já lê `x['caiu']`); (4) `luta.py`, a ação `pega`: não apanhar a arma que está num corpo (`f.get('atv_fora')`), como já faz com `uni_fincada`; (5) aceito: `ORIGEM_TETO['criada']=3`, `ORIGEM_CURTA`, `ORIGEM_DIZ`; (6) `'corda'` em `tabelas_mundo.BENS`, ao lado da tocha, sem preço de loja; (7) `'ativas'` em `tabelas_mundo.MODULOS` (não está lá: sem ele não há `virada`, MESA nem `voce`) e `ativas.registra(E)` em `estado.py`, na linha depois do `evolui.registra`. Conferido no gravador (`estado.py`): `['obra', oid, 'peca'|'materia'|'atv', 'poe', v]` e `['item', iid, 'efeitos_livres', 'soma', 1]` passam.
As 40 entram no fim de `tabelas_habilidades`, antes do `import habilidade` (`HB.NOMES` é fotografia); nenhuma vai a lista sorteada que já exista (mapa 6, §11). Cada uma pede cena na HB17 e texto na HB18.

## 12. As ligações
**Dá:** à **1**, o veio que se ouve, se tapa e se vende · à **3**, o bicho que vale mais vivo · à **4**, a crua, a obra que muda no meio, a brasa · à **9**, vaga que não briga com a dela · à **11**, o robô que prepara e cobra, e a luta que começa no lugar que ele escolheu · à **12**, estrada de reino, informante, costume · à **14**, verdades trocadas, farpas com autor, favor da testemunha · à **15**, o homem da estrada falsa, a pegada de criança na ceva · à **16**, o rival que quebra, a arma perdida que volta, a encomenda que mudou de forma, a sua invenção na mão de um aluno.
**Recebe:** da **1**, `veios`, escora, `marca.arrancou`, cobiça, metais que não falam · da **2**, estados, reações, puxão do sorteio · da **3**, rói-ferro, essência da espécie · da **5 e 7**, ordens (`luta.ordem`: nenhuma PALAVRA daqui é nome de essência, efeito ou veste) e o raio · da **9**, `deixa_um`, Lei do Fogo, a vaga · da **10**, o lado que dá uma de saída (`da8`: `ceva`, `cala_espera`, `diz_errado`, `leva_brasa`) · da **11**, índole, cenário (`mexer água em` serve ao choque), beira · da **13**, ermos com água · da **14**, `alma`, `pistas`, farpas, promessas · da **16**, costura, fogueiro.
**Tudo por `try/import` que cala:** sem a 1, só a matéria sem nome; sem a 3, o bicho de hoje e a essência pela tabela dele; sem a 14, memória comum, e a pergunta de `verdade_troca` quem responde é o Mestre.

## 13. Três cenas
1. **A conta deles.** O capitão bate o pé: um. Inês olha para você. No dois, você pode bater já, e a linha deles ainda está abrindo o ombro. Mas há dois guardas de Vale do Corvo ao seu lado que ninguém avisou, e que vão esperar o três sozinhos.
2. **O montante encomendado.** O dado da Técnica caiu 4, e o freguês espera na taverna da frente. Ir até o fim e entregar um montante medíocre, no prazo; ou cortar, e sair a melhor adaga que ele já fez, para um homem que pediu montante. E então pôr a adaga na mesa, calado, e ver quem fala primeiro.
3. **A estrada de Castro do Sal.** Um homem que ele deixou vivo está pronto. Ferroem diz na taverna que vai a Castro do Sal. Pode ir à Várzea da Névoa em paz; mas Graça, a mercadora, faz a estrada falsa esta semana. Ou pode ir ele mesmo à curva, dois blocos no frio, e perguntar ao homem quem o paga.

## 14. A entrada no save (Dia 432, Vale do Corvo)
- `efeitos_entrada(E)`: só `mundo.oculto['entrada/ativas']` e, no caderno, os `se_ve` que ele já viu. **Nada na ficha de Ferroem:** as quatro de golpe seguem cheias, e nascem 3 vagas "o que levo", vazias. Nenhuma viagem, obra ou pedido antigo conta como feito. Os mestres não precisam nascer: `da_gente` os lê.
- **Aos poucos, pela fila comum** (`fila.vez(E,'ativas')`; o evento do sinal leva `fila.marca_ef`; sem vez, `espera_ef`), um sinal por vez, e só em cena que já ia acontecer. A ordem e os dias: SÓ O MESTRE, §7. A faísca só aparece na tela depois da primeira "de fora" ganha, ou se ele perguntar.
- **O que está à mão dele:** as de forjar, `poe_obra` (pede obra, e não lábia), `crava_marco` (pede ferro) e `balde_tempera`. Nada o apressa: a espada de Taskar vence no Dia 470, e 6 blocos de ensino são um dia e meio de bancada. Nela, `ouve_ferro` e `muda_forma` valem, e a tela lembra que quem encomendou quer espada.

## 15. O que a prova mede (`provas_ativas.py`; semente fixa; até 60 s)
1. **A lista:** 40 chaves sem colisão com `HB.NOMES`, únicas e Artes; toda uma com custo, limite, defeito, resposta, `quer`, `se_ve` e `porta`; todo número de `g` lido e dito (HB17, HB18); cada deixa tem quem arme e quem cobre; os sete encadeamentos fecham; todo `defeito` acontece em ao menos uma semente.
2. **Força,** `luta.duelos(..., var=True)`, 4.000 por ponto, cena dita. Metade sozinha: 0 a 3 pontos (cobrar o que o inimigo armou, até 5). Par numa pessoa só, Adepto: 4 a 9. Par dividido, dois contra dois: 6 a 12. Trio da têmpera, três contra três de placa: 8 a 14; contra couro, até 2. **Teto: Grão-Mestre, nenhum par passa de 15, e todas as desta área numa pessoa somam até 15 na cena que lhes serve** (a linha da Lendária). Se a metade que prepara passar de 3 sozinha, está fazendo o serviço da outra: cortar.
3. **As apostas:** cantar sempre `bate` contra bruto acerta mais de 7 em 10 e rende até 3 pontos; contra duelista que varia, perde. `bate_dois` contra quem se guarda: 5 ou mais; contra bicho: 0.
4. **Frequência na luta:** em 200 lutas do mundo, preparo visto em 15 a 35%, cobrado em metade; o inimigo cobra preparo do jogador em ao menos 1 de 20. Conta que chega ao três: 40 a 65%; nenhum TRÊS do inimigo sem a parada no DOIS.
5. **Forja,** 20.000 obras por ponto: `ouve_ferro` sozinho muda a média em menos de 1 ponto; com CORTA, a chance da categoria pedida sobe 6 a 12 pontos, em peça menor; somado ao +8 da 9, a Épica dele não passa de 45 em 100. CRESCE vale em prata entre −5% e +5%. A crua dá o MESMO total de efeitos da comum: só a família muda (45 a 70% da essência bebida).
6. **Fora da luta,** em blocos poupados por semana, 200 semanas simuladas (1 bloco = 1 ponto): cada uma entre +0,5 e +3; o melhor trio até +6 no Iniciante e +9 no Mestre; nenhuma positiva em TODA situação.
7. **Nada nasce do nada:** matéria, prata e peças do mundo iguais depois de 1.000 usos; `arranca_uma` do Iniciante perde matéria em média num veio Épico sem escora; `pede_muito` e `levanta_vai` no mesmo freguês não baixam o preço mais de 50%; `SIM_MAX` intacto.
8. **Criar:** todas as combinações legais (momento, verbo, paga, resposta) geradas; nenhuma com PAGA abaixo do PRECO, nem acima do trio pronto equivalente; carregar, salvar e carregar dá a mesma ficha.
9. **Ritmo:** um ano do jogador simulado: 4 a 9 deixas cobradas por mês, 1 a 3 habilidades ganhas no ano além das compradas, 2 a 5 gestos alheios sofridos por mês, menos de 1 falha feia por mês.
10. **Limites:** um preparo por pessoa; 3 deixas na cabeça; teto de 7×, +8 e soltura; `S` vira JSON e volta igual; sem marco e sem `S['var']`, tudo igual dado por dado; luta até 4% mais lenta; +0,03 s e 1 KB por dia; MESA até 200 bytes.

## 16. Para depois
Virar a mesa e fazer o chão (é da 11) · segurar a última martelada por um céu ou uma hora · a conta de três fora da luta (içar, remar, arrombar) · Forjar Contra em joia e foco · duas pessoas numa deixa só · fundir uma criada com uma do catálogo · livro escrito pelo jogador com a sua · ativas de guiar tropa · criadas de família, que passam de pai para filho e mudam de defeito.
