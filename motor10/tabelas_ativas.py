"""tabelas_ativas.py — MOTOR 10, A ETAPA DA VARIEDADE, área 8: AS HABILIDADES ATIVAS (a parte 1: lutar, as portas, criar a sua, quem usa). Forjar, coletar, viajar e falar: tabelas_ativas_mundo.py.
O desenho: projeto/etapa_variedade/areas/08_ativas.md. Sem segredo aqui (quem ensina o quê no save mora em tabelas_segredo.ATIVAS).

AS CINCO PERGUNTAS
1. O que muda no que se faz: uma habilidade prepara e outra cobra, e a cobrança não pergunta quem preparou; o companheiro se escolhe pela metade que falta.
2. O que é ruim nela: preparar gasta a vez e avisa o outro lado; cobrar solta o que segurava; todo `defeito` cai sobre gente, lugar, peça ou nome.
3. Quem mais quer: o campo `quer`, e o mundo usa as mesmas (capitão conta, salteador amarra a corda, urso arranca o ferro).
4. Com o que combina e briga: a conta junta golpes numa hora anunciada; o choque só cobra o quente que se molhou; cobrar tudo solta o preso.
5. A história que se conta: "fui eu que contei o três, e bati no dois".
"""
import tabelas_habilidades as _H

IMPACTO = tuple(x for x in getattr(_H, 'IMPACTO', ('maça', 'machado', 'alabarda', 'martelo', 'malho')) if x != 'punho')
CORTE_PONTA = ('espada', 'montante', 'adaga', 'machado', 'alabarda', 'lança', 'sabre', 'azagaia', 'tridente', 'foice', 'faca', 'estoque')

# ---------- LUTAR (12): cinco pares e um trio. lado: P prepara, C cobra ----------
LUTAR = {
# ---- PAR 1 · A CONTA : a força do bando que bate junto, e a traição da própria conta
'conta_tres': dict(nome='Contar até Três', lado='P', par='bate_dois', ess='som', teto='forte', cam='arma', ordem='conta', acoes=1, folego=1, vezes=1,
   g=dict(acerto=(4,5,5,5,5,5), dano=(50,56,62,64,66,68)),
   faz='três rodadas seguidas: um, dois, três, em voz alta. O um custa 1 ação; o dois e o três saem sozinhos no começo do seu turno, sem ação. Do TRÊS até o fim da rodada seguinte, o primeiro golpe de cada um dos seus em cada rodada (até 5 casas de quem conta) leva +acerto e +dano%, e quem o recebe não reage. Com menos de 2 aliados em pé, vale a metade (para baixo, mínimo 1)',
   defeito='todo mundo ouve: do DOIS até o três cair, o inimigo que pensa se guarda (10): +2 na Defesa e −2 no acerto, o preço da postura defensiva. O um gasta uma ação, e calar ou derrubar quem conta perde tudo',
   resposta='calar quem conta (`calado`), empurrá-lo, derrubá-lo; ou guardar no três', quer='todo capitão; o goblin faz com tambor', se_ve='alguém bate o pé no chão, e os outros param de avançar',
   porta=dict(mestre='capitão ou guarda velho', feito='estar numa linha que bateu junto e venceu')),
'bate_dois': dict(nome='Bater no Dois', lado='C', par='conta_tres', ess='sorte', teto='forte', cam='arma', ordem='dois', acoes=0, folego=3, vezes=1,
   g=dict(acerto=(0,0,0,0,0,0), dano=(4,5,6,7,8,9)),
   faz='com uma conta de QUALQUER lado no DOIS, você e até 2 aliados avisados na 1ª rodada (`chamar avisa em NOME`, de graça) batem antes de qualquer outro agir (no próximo `luta.turno`, seja de quem for), com +dano%. Um inimigo a sua escolha, dos que iam se guardar no três, fica `aberto` nesta rodada. A conta acaba ali',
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
   g=dict(corta=(40,46,52,56,60,64), volta=(36,43,50,55,60,65)),
   faz='postura de graça: gasta 1 leitura (e a reação da rodada) na hora em que ele faz o que você cantou. Bate: o golpe perde corta% e ele leva volta% de G. Lança: o que o atinge perde corta%. Anda: ele para na casa ao seu lado. Guarda: a guarda não vale contra o seu próximo golpe',
   defeito='gasta a reação: quem tem Riposta ou aparar escolhe um; a leitura é de UMA pessoa e morre se ela trocar de arma',
   resposta='trocar de arma; dois batendo em você ao mesmo tempo', quer='o duelista rival, contra o seu costume', se_ve='o seu golpe chega onde ele já não está',
   porta=dict(mestre='quem o venceu num duelo sem se ferir', feito='vencer um duelo tendo levado só um golpe')),
# ---- PAR 3 · A CORDA
'corda_dois': dict(nome='a Corda de Dois', lado='P', par='recolhe_corda', ess='elo', teto='normal', cam='arma', ordem='corda em NOME', acoes=0, folego=0, vezes=1,
   g=dict(casas=(3,3,4,4,5,6)),
   faz='pede 1 `corda` da carga, o mesmo bem da 11 (`ativas.py corda`: 1 pano e 1 de couro:0, 1 bloco; volta se ninguém a cortou). Você e um aliado colado ficam presos um ao outro até o fim, com até g.casas entre os dois. Ninguém empurra, puxa ou derruba da beira um sem vencer os dois (vale o melhor teste). Inimigo que cruza a linha entre os dois perde o resto do passo, uma vez por rodada',
   defeito='o que um leva o outro sente: raio que acerta um acerta o outro com metade; se um foge, arrasta; quem cai prende o outro na casa até ser puxado ou cortado',
   resposta='`chamar corta em NOME` (de todos, sem saber nada: 1 ação e uma lâmina, colado à linha, acerta em 12); fogo num dos dois', quer='salteador que pesca o último da fila; mineiro; pescador', se_ve='dois homens que andam no mesmo passo',
   porta=dict(quase='cair num buraco, num rio ou de uma beira, e ser puxado', mestre='mineiro ou guarda')),
'recolhe_corda': dict(nome='Recolher a Corda', lado='C', par='corda_dois', ess='passagem', teto='forte', cam='arma', ordem='recolhe', acoes=0, folego=1, vezes=2,
   g=dict(dano=(60,70,80,90,100,110)),
   faz='o outro volta para a casa ao seu lado, de pé ou caído, sem golpe livre de ninguém. Quem está na linha é varrido: Agilidade contra a sua Força, ou cai e leva dano% de G. Se ele acabou de bater, foi uma jogada só: entra, bate e some',
   defeito='na linha não há amigo: aliado no meio também é varrido; gente de placa, com Força abaixo de 24, só vem metade',
   resposta='a corda cortada; corpo que ninguém arrasta (`ancorado`, `enraizado`, chefe): então é você que vai até ele', quer='quem tem um companheiro mais corajoso que ele', se_ve='o homem que estava no meio deles já não está',
   porta=dict(feito='tirar um caído do meio dos inimigos')),
# ---- TRIO · A TÊMPERA NO CORPO : esquenta (ferro em brasa, tocha, frasco, brasa, corpo de fogo) -> molha -> racha
'balde_tempera': dict(nome='o Balde da Têmpera', lado='P', par='choque_tempera', ess='água', teto='normal', cam='forja', ordem='balde em NOME', acoes=1, folego=0, vezes=1,
   g=dict(rodadas=(1,2,2,2,3,3)),
   faz='UM balde por luta, enchido antes (`balde água` em povoado, na forja ou no poço; `balde óleo` com 1 tocha). Alcance 2. ÁGUA: apaga o fogo dele (fica anotado `quente`) e o deixa `encharcado`, sem passar por `reacoes.toca`: não vira névoa; num aliado, também apaga e lava ácido. Com a água da 10: cala a segunda voz oposta, até o fim do dia. ÓLEO: o próximo fogo que o tocar dura +1 rodada, e chão e pé não o apagam',
   defeito='leva uma mão até ser jogado; a água que serve ao raio do seu mago serve ao raio do outro; óleo em quem está colado a você passa para você quando arder',
   resposta='corpo de fogo seca em 1 turno; de óleo, jogar-se na água', quer='a guarda em incêndio; o mago de raio, que paga quem carregue o dele', se_ve='um ferreiro que entra na briga com um balde: riem',
   porta=dict(feito='apagar com a têmpera uma coisa que não era ferro', mestre='ferreiro')),
'choque_tempera': dict(nome='Choque de Têmpera', lado='C', par='balde_tempera', ess='terra', teto='forte', cam='forja', armas='IMPACTO', ordem='choque em NOME', acoes=1, folego=1, vezes=1,
   g=dict(dano=(180,200,220,240,260,280), dur=(20,20,18,16,14,12)),
   faz='em quem tomou fogo há até 2 rodadas (`quente`) e agora está `encharcado`, de quem quer que tenha vindo a água: o golpe leva um estalo de dano% de G (soltura), e a peça de metal da parte atingida `racha` por 3 rodadas (protege a metade); casca e carapaça também. O encharcado sai ANTES do golpe: nenhuma reação (2) o gasta primeiro; se o golpe não entra, volta, e a vez não se gasta. O ferro quente que esfria de uma vez não perdoa: o ferreiro sabe, o soldado não',
   defeito='a peça rachada perde g.dur% da durabilidade máxima: se é couraça que você queria, estragou-a. São três jogadas, e sozinho raramente se chega lá. Sem as duas metades, a ordem é recusada',
   resposta='couro e pano não racham; peça de gelo não esquenta; secar-se (fogo, sal, soltar)', quer='o quebrador de linha; o ferreiro da sua guerra', se_ve='a couraça estala antes do golpe',
   porta=dict(feito='perder uma obra na água, por vício ou por pressa', mestre='ferreiro de mão 5')),
# ---- PAR 4 · O FERRO DEIXADO
'deixa_ferro': dict(nome='Deixar o Ferro', lado='P', par='arranca_ferro', ess='peso', teto='normal', cam='arma', armas=CORTE_PONTA, ordem='crava em NOME', acoes=1, folego=1, vezes=1,
   g=dict(rodadas=(1,2,2,2,3,3), sangra=(30,32,34,37,40,44), dano=(20,23,26,29,32,34)),      # medido em duelo, com a segunda arma no cinto ou sabendo arrancar
   faz='golpe de ponta ou corte; se fere, a arma fica nele. Se não fica, a vez da luta não se gasta. Um ferro por corpo, contando dentes, bico, azagaia e espinho da 5: o segundo fere e não fica. Enquanto está lá, ele é `lento`, renovado a cada turno dele (como na azagaia; não conta em `cobra_junto`), e fica `pesado` g.rodadas. Você passa à segunda arma ou ao punho. Martelo não fica em ninguém: quem é de malho leva outra coisa no cinto',
   defeito='a sua arma está no corpo do outro. Se ele fugir, vai com ele, e é perda de verdade: tem dono novo, e anda pelo mundo',
   resposta='ele mesmo a tira (`livrar`, da 5: do segundo turno em diante, 1 ação, leva 15% de G) e fica com ela na mão', quer='assassino; quem luta com faca barata e a deixa por gosto', se_ve='ele olha para o cabo que lhe sai do lado',
   porta=dict(feito='perder a arma num corpo que não caiu', mestre='ladino ou lanceiro')),
'arranca_ferro': dict(nome='Arrancar o Ferro', lado='C', par='deixa_ferro', ess='sangue', teto='forte', cam='arma', ordem='arranca em NOME', acoes=1, folego=1, vezes=None,
   g=dict(dano=(64,70,76,80,84,88)),
   faz='colado a quem tem ferro no corpo (o seu, o de um aliado, a haste da única, a seta ou o virote que tirou 10% do PV ou mais): sai com dano% de G de quem o pôs, e `sangue` 2 turnos. A arma fica com quem arrancou. Num ALIADO tira sem dano, com o mesmo sangue: é remédio de campo',
   defeito='o que estava preso se solta: acabam o `pesado` e o `lento`. Seta e virote valem a metade',
   resposta='chegar antes: qualquer um colado arranca; corpo sem sangue (morto, pedra) não sangra', quer='o urso, que tira a lança e a joga; o cirurgião', se_ve='uma mão que vai ao cabo, e não ao rosto',
   porta=dict(feito='tirar uma seta de alguém que gritava', mestre='curandeiro ou caçador')),
# ---- PAR 5 · O MAL QUE TROCA DE DONO : a que junta e a que acaba com tudo
'toma_mal': dict(nome='Tomar o Mal', lado='P', par='cobra_junto', ess='podridão', teto='forte', cam='cura', ordem='mal ESTADO em NOME', acoes=1, folego=0, vezes=2,
   g=dict(teste=(7,8,10,11,12,13)),
   faz='colado a um ALIADO, sem dado: um estado ruim ou filete dele passa a você, com o prazo que falta. Enquanto o carrega, o primeiro golpe seu que fere tenta passá-lo adiante: Vigor + g.teste contra o Vigor de quem levou',
   defeito='até lá é seu, conta nos três do seu corpo e age em você; ele resistiu: fica com você, e ganha +1 rodada',
   resposta='não se deixar ferir por ele; quem é imune devolve na hora', quer='o culto, que leva a podridão de casa em casa; a mãe com o filho no colo', se_ve='ele põe a mão na ferida do outro, e a dor muda de cara',
   porta=dict(feito='tratar alguém até pegar o que ele tinha', mestre='curandeiro ou bruxa')),
'cobra_junto': dict(nome='Cobrar Tudo Junto', lado='C', par='toma_mal', ess='fome', teto='forte', cam='arma', ordem='cobrança em NOME', acoes=1, folego=1, vezes=1,
   g=dict(cada=(100,110,125,130,135,140)),
   faz='um golpe; se acerta, cada estado ou filete DIFERENTE que o alvo já tinha antes dele, até 3, vira cada% de G a mais (soltura), e todos saem. Serve de cobrança a qualquer preparo, desta ou de outra área, seu ou dos outros',
   defeito='solta o alvo de tudo: o preso anda, o cego vê. Com um estado só, valia mais ter deixado. Errou: os estados e a vez ficam, o fôlego não',
   resposta='limpar-se antes (água, sal, `soltar`); chefe divide por três', quer='quem luta por último e leva o nome', se_ve='um golpe que parece ter esperado',
   porta=dict(feito='derrubar alguém em quem três pessoas puseram a mão', mestre='aventureiro de nível 40')),
}

# ---------- CRIAR A SUA ----------
ERRO = {   # falhou por até 4, até 9, mais: o defeito que a primeira falha escreve. Só o que o motor cobra de fato.
 m: {4: 'quando falha, cansa o corpo (1)', 9: 'quando falha, cansa o corpo (2)', 99: 'quando falha, cansa muito (3)'} for m in ('forjar', 'coletar', 'viajar', 'falar')}
VERBO = {   # medida 1, 2, 3 (cresce com o grau); o primeiro campo diz os momentos em que cabe. Só entram os verbos que têm o efeito ligado no motor.
 'mostra':   ('forjar coletar viajar falar', 'abre a página de uma matéria que ele tem na carga, até Incomum', 'até Rara', 'até Épica'),
 'antecede': ('viajar',  'no próximo encontro da estrada, quem só foi visto passa a ver também', 'e quem se via junto passa a ver primeiro', 'você vê primeiro'),
 'desvia':   ('viajar',  'o próximo encontro passa ao largo, por 3 de comida', 'por 3 de comida', 'por nada'),
 'apressa':  ('forjar',  'uma obra aberta sai com 1 bloco a menos', 'a mesma, também a mais curta', 'a mesma, até a de dois blocos')}
PAGA = dict(bloco=1, materia=1, deixa=2, nome=2, peca=2, ferida=3)
#  1 bloco · 3 de comida · gasta a deixa dita (cobra=) · o nome sai na boca do povo · 1 de durabilidade da arma · ferida leve nos braços
PRECO = {1: 1, 2: 3, 3: 5}      # `paga=` é uma lista em ordem (pode repetir) que soma 5 ou mais; cada uso cobra os primeiros dela até chegar ao PRECO da medida usada; contra 27, 31, 37
ATR = dict(forjar='Inteligência', coletar='Percepção', viajar='Agilidade', falar='Carisma')
CAMPO_VERBO = dict(forjar='trabalhar', coletar='trabalhar', viajar='mover', falar='convencer')
CAM_VERBO = dict(forjar='forja', coletar='coleta', viajar='manha', falar='comércio')
RESPOSTA = dict(clima='chuva, neve ou vento a calam', rancor='gente que lhe quer mal não cai', costume='onde já a conhecem, é mais difícil')
DEIXAS_CRIAR = ('escuta', 'rumo', 'boato', 'isca', 'vivo', 'silêncio', 'não')

# ---------- O MUNDO USANDO ----------
QUEM = {   # na luta: (as que pode ter, chance por luta de tê-la, grau). No máximo 2 por bando e 1 por pessoa; sorte_fixa(E, 'ativa|dia|lugar|nome')
 'capitão': (('conta_tres','canta_golpe'), .35, 'min(4, nível // 15)'), 'guarda': (('conta_tres','corda_dois'), .10, 1), 'salteador': (('corda_dois','bate_dois','deixa_ferro'), .20, 1),
 'aventureiro': (('eu_disse','cobra_junto','recolhe_corda','arranca_ferro'), .25, 'min(4, nível // 15)'), 'culto': (('toma_mal',), .30, 1), 'goblin': (('conta_tres',), .40, 0),
 'ferreiro': (('choque_tempera','sei_onde'), .15, 'mão // 2'), 'urso|trasgo|ogro|gigante': (('arranca_ferro',), 1, 0) }   # o bicho não aprendeu: faz. Tira o ferro do corpo e o joga em quem o pôs

CAMPO_DIZ = dict(acerto=('o acerto', 'n'), dano=('o dano', '%'), guarda=('leituras que guarda', 'n'), corta=('o que corta', '%'), volta=('o que devolve', '%'), casas=('casas de corda', 'n'),
                 rodadas=('rodadas', 'n'), dur=('a peça que se gasta', '%'), teste=('o teste', 'n'), cada=('por mal cobrado', '%'), g=('o número', 'n'), sobra=('a sobra', 'n'), max=('o teto da sobra', 'n'))
CURTO = dict(conta_tres='o três em voz alta', bate_dois='corta a conta no dois', canta_golpe='lê o que ele fará', eu_disse='responde o que leu', corda_dois='amarra um ao outro', recolhe_corda='puxa o outro de volta',
             balde_tempera='molha o quente', choque_tempera='racha o quente molhado', deixa_ferro='a arma fica nele', arranca_ferro='tira o ferro rasgando', toma_mal='leva o mal do aliado',
             cobra_junto='cobra os males dele', sei_onde='bate no ponto fraco da peça')

# ---------- A TELA : (o que faz, o que cobra, o que responde), em português de mesa; só o que o motor cumpre. Os textos de `faz`/`defeito`/`resposta` acima são do desenho e não vão à tela ----------
TELA = {
 'conta_tres': ('Pede três de pé do seu lado. Três rodadas seguidas, em voz alta: o um gasta uma ação, o dois e o três saem de boca, e quem conta luta enquanto isso. Do TRÊS até o fim da rodada seguinte, o primeiro golpe de cada um dos seus que esteja perto, em cada rodada, acerta melhor, bate mais forte, e quem o leva não reage. Uma vez por luta.',
                'Chegando o três com menos de dois aliados seus de pé, vale a metade. Do DOIS em diante, o inimigo que pensa pode se guardar.', 'Calar quem conta, empurrá-lo ou derrubá-lo; ou ficar em guarda no três.'),
 'bate_dois': ('Com uma conta, sua ou deles, no DOIS: você corta a conta, e o alvo que você escolher abre a guarda: até dois aliados avisados na primeira rodada batem nele antes de todos; sem ninguém avisado, ele fica aberto até o fim da rodada. Uma vez por luta.',
               'Quem corta a conta não bate nessa hora: só os avisados, e cada um adianta uma ação do turno seguinte. Quem não foi avisado fica para trás.', 'Quem não espera conta nenhuma: bicho, gente em fúria.'),
 'canta_golpe': ('Você diz o que ele fará no turno seguinte: bate, anda, guarda ou lança. Acertando, ganha uma leitura dele (duas, se não foi bate).',
                 'Errando, o próximo golpe dele em você leva +3. Contra cinco ou mais iguais, não há o que ler.', 'Variar: quem não repete não se lê.'),
 'eu_disse': ('Gasta uma leitura e a reação da rodada quando ele faz o que você cantou. Se bate, o golpe perde força e ele leva parte dele de volta; se lança, o que o atinge perde força; se anda, para ao seu lado; se guarda, a Defesa dele cai contra você.',
              'Gasta a reação da rodada. A leitura morre se ele trocar de arma.', 'Trocar de arma.'),
 'corda_dois': ('Prende você e um aliado colado um ao outro até o fim da luta (pede uma corda na carga; não gasta ação). Quem cruza a corda tropeça nela. Uma vez por luta. (A corda se faz antes, com 1 pano e 1 couro comum: ativas.py corda.)',
                'O raio que acerta um corre para o outro pela metade; um arrasta o outro.', 'Cortar a corda, ou fogo num dos dois.'),
 'recolhe_corda': ('Puxa quem está na sua corda para o seu lado, de pé ou caído, sem golpe livre de ninguém; o inimigo no caminho pode cair e se ferir. Não gasta ação. Duas vezes por luta.',
                   'De placa e com pouca força, ele só vem parte do caminho.', 'Cortar a corda; corpo que ninguém arrasta.'),
 'balde_tempera': ('Um balde cheio antes da luta, jogado a até duas casas, uma vez. Água: apaga o fogo e deixa encharcado. Óleo: o próximo fogo nele dura mais. (Encher antes: ativas.py balde água; o de óleo gasta 1 tocha.)',
                   'Gasta a vez e o balde; o encharcado serve também ao raio dos outros.', 'Secar-se.'),
 'choque_tempera': ('Golpe de arma de pancada em quem pegou fogo há pouco e está encharcado: a peça de metal estala em cima dele e racha. Uma ação, uma vez por luta; se o golpe não entra, a água fica e tenta-se outra vez. Quem tem as duas metades e o balde cheio molha e bate na mesma ação.',
                    'A peça rachada perde durabilidade, mesmo que você a quisesse.', 'Couro e pano não racham; secar-se antes.'),
 'deixa_ferro': ('Golpe de corte ou ponta, mais forte: ferindo, a arma fica no corpo dele, sangra, e ele anda lento e pesado. Um ferro por corpo (em quem já tem um, não se tenta); uma vez por luta (se o ferro não entrar, tenta-se outra vez).',
                 'Você fica sem a arma: sem outra no cinto, e sem saber arrancar o ferro, a luta piora. Se ele fugir com ela, ela se foi.', 'Um turno depois ele mesmo a arranca, ferindo-se, e fica com ela.'),
 'arranca_ferro': ('Colado a quem tem ferro no corpo, arranca-o: no inimigo, rasga e sangra; no aliado, tira sem golpe, só o sangue. A arma fica com quem arrancou.',
                   'Solto o ferro, acabam o peso e a lentidão. Flecha e virote rasgam pela metade.', 'Arrancar antes.'),
 'toma_mal': ('Colado a um aliado, passa para você um mal dele. O seu primeiro golpe que ferir tenta passá-lo ao inimigo. Duas vezes por luta.',
              'Até lá o mal é seu; se o inimigo resistir, dura mais uma rodada em você.', 'Não se deixar ferir por quem o carrega.'),
 'cobra_junto': ('Um golpe: cada mal que o alvo já tinha, até três, vira dano a mais, e todos saem. Uma ação, uma vez por luta; se o golpe não entra, os males ficam e tenta-se outra vez.',
                 'Solta o alvo de tudo: o preso anda, o cego vê. Errando, o fôlego se vai.', 'Limpar-se antes; num chefe vale um terço.'),
}

def _p(t): return f'{t[0]} a {t[1]}'
NUM = dict(
 conta_tres=lambda g, n: f"+{n['acerto'][g]} no acerto e +{n['dano'][g]}% no dano", bate_dois=lambda g, n: f"+{n['dano'][g]}% no dano",
 canta_golpe=lambda g, n: f"guarda até {n['guarda'][g]} leitura(s)", eu_disse=lambda g, n: f"tira {n['corta'][g]}% do golpe e devolve {n['volta'][g]}%", corda_dois=lambda g, n: f"até {n['casas'][g]} casas entre os dois",
 recolhe_corda=lambda g, n: f"o caminho varrido leva {n['dano'][g]}% de um golpe seu", balde_tempera=lambda g, n: f"encharcado por {n['rodadas'][g]} rodada(s)",
 choque_tempera=lambda g, n: f"o estalo tira {n['dano'][g]}% de um golpe seu; a peça perde {n['dur'][g]}% da durabilidade", deixa_ferro=lambda g, n: f"+{n['dano'][g]}% no dano; pesado por {n['rodadas'][g]} rodada(s); sangra {n['sangra'][g]}% de G por turno",
 arranca_ferro=lambda g, n: f"{n['dano'][g]}% de um golpe de quem cravou", toma_mal=lambda g, n: f"+{n['teste'][g]} para passar o mal adiante", cobra_junto=lambda g, n: f"{n['cada'][g]}% de um golpe a mais por mal")
