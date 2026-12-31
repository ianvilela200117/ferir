#!/usr/bin/env python3
"""tabelas_elementos_var.py: A ETAPA DA VARIEDADE, ÁREA 7, parte 2: OS NÚMEROS E OS TEXTOS (o código: elementos_var.py; o desenho: projeto/etapa_variedade/areas/07_magia.md, §6 a §9 e §11).
Só tabelas. O segredo da área fica em tabelas_segredo.ELEMENTOS.

As cinco perguntas:
  1. O que é? Cortar a palavra de quem lança, 27 feitiços, o resto que a magia forte deixa no corpo e no chão, seis obras contra magia, o segundo uso de seis truques.
  2. Quem usa? Quem sabe magia, dos dois lados da luta; o ferreiro que bate o resto; a gente do mundo, toda semana.
  3. O que custa, e o que estraga? A coluna `defeito` de cada um. Todo feitiço forte deixa resto; todo corte custa a Mana do grau e mais 1.
  4. Como se responde? A coluna `resposta`. O jogador a lê quando abre a página dela no caderno.
  5. O que nunca acontece? Salto por casa fechada ou por quem está ancorado; peça que some por magia; prata que nasce; tela que nomeia essência que o jogador não abriu."""

# ==== OS 27 FEITIÇOS (§7)
NOVOS_EL = {}
_n = lambda k, *a: NOVOS_EL.__setitem__(k, dict(zip(('nome','trad','grau','mana','ess','onde','alc','dur','regra','defeito','resposta','quer','rob','mede'), a), tipo='var', var=True))
# ==== ARCANO (8)
_n('chama-mão', 'Chama-Mão', 'arcano', 1, 2, 'passagem', 'LF', 6, 0, '1 ação: coisa solta, à vista, que você carregaria numa mão, vem à sua mão ou vai à de um aliado: arma caída, frasco, tocha, a chave na mesa. No cinto de alguém: Agilidade dele contra a sua Conjuração. FORA: 1 lance, uma coisa que se vê pela janela: é furto (`sombra.furta`), e testemunha é quem viu a coisa voar',
   'a coisa vem como está: lâmina fere quem chama (Destreza contra 20, ou 3% do PV); prata não vem (metal cunhado é do reino)', 'fechar a mão; corda no cabo; pisar em cima (1 ação)', 'ladrão; ferreiro de uma mão só; carcereiro, para ter medo', 'desarmado e com a arma no chão: chama antes de correr', 'com desarme no campo +6; sem, 0')
_n('mão-de-chumbo', 'Mão de Chumbo', 'arcano', 2, 4, 'peso', 'L', 6, 3, 'uma palavra no meio do golpe (a primeira do turno devolve a ação, e não abre a guarda): põe `pesado` (o estado da 2, inteiro) em UM corpo, inimigo (Firmeza) ou amigo (aceita). No inimigo: voador desce, golpe custa fôlego, não salta. No amigo que bate de perto: +45%, o golpe não lhe custa mais fôlego, o primeiro que acerta em cada um lhe abre a guarda até o fim da outra rodada, e nada o empurra nem derruba',
   'quando o peso larga, leva 1 de fôlego do amigo; e o inimigo pesado bate mais forte de perto', 'vento o solta; `soltar`; não ficar colado nele', 'caçador de grifo; capataz de mina', 'há voador a até 6, ou aliado de impacto colado em inimigo', 'voador +12; amigo de malho +8; outros +5')
_n('contra-palavra', 'Contra-Palavra', 'arcano', 2, 4, 'vazio', 'L', 8, 2, 'espreita NOME com a chave de tudo: corta qualquer feitiço, mesmo que você nunca o tenha ouvido, e a espera dura 2 rodadas em vez de 1. Os 4 de Mana já são o preço do corte, e a palavra cortada volta na boca de quem a dizia (15% do PV dele por grau, nunca mais de 30%; em chefe, metade); quem erra não engasga. 1 ação',
   'dizer em voz alta uma palavra de grau 2 ou mais desfaz a espera; e o que você tinha posto nos seus (escudo, bênção em curso) cai na hora', 'esperar as 2 rodadas; ferir quem espera; ferro', 'guarda-costas de nobre; quem prende mago', 'mago contra quem canaliza ou já lançou grau 2 ou mais', 'contra mago +8; contra ferro, negativo')
_n('rédea-do-vento', 'Rédea do Vento', 'arcano', 3, 6, 'vento', 'L', 0, 4, '1 ação: o vento sopra para o lado que ele diz (muda uma vez, sem ação). Contra o vento: andar custa 1 casa, o tiro perde 2 casas de alcance, e os 4 primeiros tiros contra ele, seja de quem for, perdem 10 (depois os arcos corrigem a mira); a favor, o tiro ganha 2 casas. Casa acesa, névoa e pólen obedecem',
   'apaga tocha e candeia dos dois lados; o faro passa a trabalhar para quem está a favor', 'outro mago de vento puxa a rédea (disputa de Conjuração); parede; colar no mago', 'capitão de arqueiros; armador das Marés', 'o outro lado tem 2 arcos ou mais, ou há fogo ou pólen no chão do lado errado', 'contra 2 arqueiros +15; sem arco nem fogo +2')
_n('hora-emprestada', 'Hora Emprestada', 'arcano', 3, 6, 'tempo', 'L', 4, 0, 'uma palavra no meio do golpe (a primeira do turno devolve a ação, e não abre a guarda): um aliado de pé faz agora um turno inteiro, e nele o golpe corpo a corpo fere o dobro (a flecha fere o de sempre). O próximo turno dele não vem: fica parado, sem reação. Uma vez por luta por pessoa; nunca em si mesmo',
   'a hora é dele, e se paga. Acabou a luta antes? Paga em cansaço (+3) e acorda um bloco mais tarde no outro dia', 'aguentar o turno dobrado e bater em quem está parado', 'duelista com dívida; parteira', 'o aliado mais forte derruba alguém com um turno, ou está colado no mago inimigo', 'par +10; sozinho não se lança')
_n('dobra', 'Dobra', 'arcano', 3, 6, 'passagem', 'L', 10, 3, '1 ação: duas casas à vista, até 10 uma da outra, viram a mesma. Quem entra numa sai na outra: os seus, os deles, bicho, flecha e gente empurrada. Entrar gasta o passo, não a ação, uma vez por pessoa por rodada. Haste alcança por ela',
   'é porta para os dois lados, e fica aberta até vencer', 'pôr alguém forte em cima de uma das casas; `raiz-mestra`; empurrar VOCÊ por ela', 'capitão que tem uma ponte a tomar', 'bando com brutamontes: dobra a casa dele até a de quem está atrás. Nunca a abre ao lado do próprio mago', 'três contra três +9')
_n('trovoada', 'Trovoada', 'arcano', 4, 8, 'raio', 'L', 0, 3, 'gasta o turno, e já troveja nele; a céu aberto. No fim de cada uma das 3 rodadas o raio cai em quem tem MAIS METAL no corpo, de qualquer lado: 2d10, e tira 1 ação; no mesmo corpo, do segundo raio em diante, um quarto disso, e não tira ação. Conta: placa 3, malha 2, malho 2, escudo de ferro 1, outra arma de metal 1. Empate: o mais alto. Escolhe-se de novo a cada rodada',
   'o ferreiro armado do seu lado costuma ser o alvo', '`largar ferro` (a arma) ou `largar escudo` (1 ação cada); fincar lança ou malho no chão (1 ação): vale 7, e o raio cai nele, ferindo só quem está na casa; entrar debaixo de teto', 'xamã de guerra; a Bancada de Grundar, que quer proibi-lo', 'o mais metálico em pé é inimigo por 2 pontos ou mais, e ou são dois, ou ninguém chegou perto', 'contra placa +20; com o alvo do próprio lado, negativo')
_n('hora-surda', 'Hora Surda', 'arcano', 4, 8, 'vazio', 'LF', 0, 2, 'LUTA: gasta o turno, e sai nele: 2 rodadas (esta e a outra), o campo inteiro sem magia, para TODOS: não se lança, e feitiço em curso, encanto, núcleo, essência de peça e poção de magia dormem. O aço decide. FORA: 1 bloco, uma casa: disfarce cai, `nó-na-língua` afrouxa, ninguém escuta nem vê de longe, runa e feitiço de pé dormem, e acordam depois',
   'o seu lado perde o mesmo, e quem a calou não faz nada no turno que vem; ferida fechada por magia nesta luta reabre pela metade', 'esperar atrás de escudo; sair do campo; ter mais ferro do que você', 'conselho que vai assinar trégua; juiz; exército sem mago', 'só se o lado dele tem menos Mana e mais ferro que o outro', 'bando de ferro contra bando de Mana +11; mago contra mago 0 a +3')
# ==== FÉ (5)
_n('risco-de-sal', 'Risco de Sal', 'fé', 1, 2, 'sal', 'L', 2, 3, 'risca uma casa. Morto que anda, espectro, chamado e coisa sem corpo não a cruzam nem batem através; se já está nela, leva o toque de sal (voz) e sai',
   'gasta 1 de sal da carga; cura de feitiço dentro do risco rende metade; os vivos passam', 'gente de carne pisa e apaga (1 ação); água; esperar', 'coveiro; vila com cemitério cheio', 'há morto ou imaterial a até 3, e alguém ferido atrás', 'contra mortos +15; contra gente 0')
_n('mão-limpa', 'Mão Limpa', 'fé', 1, 2, 'sal', 'F', 1, 0, '1 lance e 1 de sal. Tira 1 de resto do corpo de quem estende a mão. O sal fica preto e guarda o que saiu: é um bem, `sal preto`, 1 por resto. Uma vez por dia em cada pessoa',
   'o sal preto tem de ser enterrado longe de poço e horta, ou batido (8.3). Esquecido na carga 7 dias, volta para quem o carrega', 'não estender a mão; jogar o sal no poço de alguém é crime', 'todo mago velho; sacerdote sem freguês', None, 'mundo')
_n('sino-de-guerra', 'Sino de Guerra', 'fé', 3, 6, 'som', 'L', 3, 3, 'tudo o que é duro a até 3 casas trinca: placa, escudo, carapaça, osso, gelo (menos 1/3 da proteção por 3 rodadas); quem lança perde o feitiço; medo e confusão saem dos seus',
   'a sua placa também trinca, e a do seu amigo; ouve-se a uma légua (alarme +2; a guarda vem)', 'pano e couro não sentem; silêncio; estar a 4', 'capelão de tropa; quem sitia', '2 ou mais duros do outro lado e nenhum do seu a até 3, ou alguém canalizando', 'contra placa e osso +18; contra couro +3')
_n('enquanto-eu-rezar', 'Enquanto Eu Rezar', 'fé', 4, 8, 'vida', 'L', 3, 9, 'ajoelha. Enquanto não se levanta nem é interrompido, nenhum aliado a até 3 casas cai: o golpe que o derrubaria o deixa com 1 de PV. Cada um assim salvo custa a quem reza 12% do PV máximo; e 2 de Mana por rodada',
   'quem reza não anda, não se defende (−4) e não reza por si; salvou duas vezes, o corpo cobra depois: ferida grave', 'chegar a quem reza: golpe que fere testa a concentração (32); empurrar os outros para longe dele', 'rei que vai à guerra; mãe', 'dois aliados abaixo de 30% e nenhum inimigo a 2 casas de quem reza', '+20 com quem o guarde; +4 sozinho no meio')
_n('volta-para-casa', 'Volta para Casa', 'fé', 4, 8, 'passagem', 'L', 0, 0, 'ao sair, todos os seus vivos no campo, de pé ou caídos, estão no santuário onde você fez o voto. A luta acaba como fuga. Uma vez por estação',
   'fica no chão tudo o que não estava vestido nem na mão: carga, saque, corpo de amigo. Santuário a mais de 10 dias: chegam nus, e o que vestiam fica no campo, com dono a achar. O santuário cobra uma obra', 'cortar a palavra; `ancorado` em um só, e esse fica para trás', 'mãe de soldado', 'sacerdote de mão 4 com metade dos seus no chão', 'não é vitória: mede vidas salvas')
# ==== VERDE (7)
_n('enxurrada', 'Enxurrada', 'verde', 2, 5, 'água', 'L', 5, 0, '1 ação: linha de 5 casas a partir dele (longe de água, custa 2 de Mana a mais): 1d6, `encharcado` 3, empurra 2; apaga fogo de chão e de corpo. Pega tudo na linha, amigo também',
   'onde não há água por perto custa 2 de Mana a mais; em rua, entra nas casas (a conta vem)', '`segurar`, ancorado, pesado; estar atrás de parede; o raio depois serve aos dois', 'moleiro sem rio; quem quer derrubar gente da ponte', 'inimigo com `vao`, brasa ou outro inimigo atrás; ou aliado em chamas', '+9; com beira atrás +16')
_n('carrapicho', 'Carrapicho', 'verde', 2, 4, 'espinho', 'LF', 6, 3, 'uma palavra no meio do golpe (a primeira do turno devolve a ação, e não abre a guarda): gruda num corpo (Firmeza): 3 rodadas `ancorado` sem limite de casas (não salta, não some, mas anda) e 2% do PV por casa que anda por querer. **Se ele foge com o carrapicho, fica nele 3 dias:** o rastro não falha, e leva à toca, ao acampamento ou à porta de quem o mandou',
   'para seguir é preciso deixá-lo ir; e ele, solto, avisa os outros', 'arrancar: 1 ação e 4% do PV; fogo o queima; trocar de roupa ou banhar-se depois; quem o acha pode pô-lo num cachorro', 'caçador de recompensa; pai de filha levada', 'há quem salte ou suma, ou alguém prestes a fugir', '+6; o resto é no mundo')
_n('raiz-mestra', 'Raiz-Mestra', 'verde', 2, 5, 'espinho', 'LF', 6, 4, 'LUTA, uma palavra no meio do golpe (a primeira do turno devolve a ação, e não abre a guarda): escolhe uma casa; dela até 2 para cada lado, ninguém salta para dentro, para fora nem some, de lado nenhum (`elementos.fechado`), e o inimigo que já pisa ali fica `preso` 1 turno. FORA: 1 bloco, prende uma casa ou uma porta por 7 dias: porta de mago não abre ali',
   'o seu lado também não sai: sair andando dali custa 1 ação a mais. Na casa, a raiz levanta o piso: 6 de prata de conserto ao dono', 'fogo na raiz (1 ação); lutar fora das casas presas', 'dono de cofre; pai de moça roubada', 'quem tem bicho ou lança do lado dele, contra quem já saltou uma vez', 'contra quem salta +5; contra ferro 0')
_n('parede-de-terra', 'Parede de Terra', 'verde', 3, 6, 'terra', 'LF', 5, 0, '1 ação: ergue o chão numa casa vazia: barra passo, tiro e feitiço mirado dos dois lados, e bebe raio. Aguenta 6 golpes (impacto vale 2). **Fica:** na estrada, 28 dias ou até alguém cavar (4 blocos); na masmorra, a passagem fecha',
   'a cobertura é dos dois; em campo aberto contorna-se por 1 ação; ali nada nasce por um ano', 'enxurrada a derruba em 2; cavador passa por baixo; esperar do outro lado', 'mestre de obras; quem foge com criança', 'aliado abaixo de 30% com inimigo de longe, ou 2 a mais do outro lado em corredor', 'corredor +15; campo +5')
_n('sopro-do-cogumelo', 'Sopro do Cogumelo', 'verde', 3, 6, 'veneno', 'L', 6, 3, '1 ação: nuvem na casa e nas coladas; anda 1 casa por rodada com o vento, e sem vento fica. Cada rodada dentro é uma dose: 1, envenenado; 2, `lento` 2; 3, dorme (o `sono` de hoje). Não escolhe lado',
   'o vento vira, e é você; lançado perto de casa, criança e bicho também passam ali', 'pano molhado na cara (1 ação: come a próxima dose); sair; chuva; fogo a estoura (a reação da 2, em todos dentro)', 'mineiro com rato; quem quer uma casa dormindo', '2 inimigos parados e nenhum dos seus a favor do vento', '+12; com vento contra, negativo')
_n('caminho-de-raiz', 'Caminho de Raiz', 'verde', 3, 6, 'passagem', 'F', 0, 0, 'ao entardecer, num ermo com mata, até 6 pessoas entram num tronco e saem na alvorada noutro ermo com mata a até 2 estradas, sem encontro. Bicho de carga não entra',
   'não se dorme; a fartura dos dois ermos cai 5% por 28 dias; quem leva machado ou madeira cortada sai um ermo antes, sozinho', 'queimar o tronco de saída (ficam presos até a noite seguinte); ermo com fartura abaixo de 30% não abre', 'caçador furtivo; família em fuga; druida que não quer guerra na estrada', None, 'mundo')
_n('ferrugem', 'Ferrugem', 'verde', 4, 8, 'podridão', 'L', 5, 0, 'gasta o turno, e sai nele. 3 casas: metal, couro e corda apodrecem. Até o fim da luta armadura e escudo perdem um terço e arma tira um quarto a menos, dos dois lados. Depois, cada peça comum perde metade da durabilidade; Rara ou melhor, um quarto',
   'o espólio fica imprestável, e a sua chapa também estava ali', 'sal na peça (1 de sal, 1 bloco, 28 dias); osso, pedra, prata e ouro não sentem; mão nua', 'camponês com senhor de armadura; quem perde a guerra', '3 ou mais de malha ou placa do outro lado e 1 ou nenhum do seu', 'contra tropa armada +20; contra bicho 0')
# ==== PACTO (7)
_n('aposta', 'Aposta Falada', 'pacto', 2, 4, 'sorte', 'L', 6, 1, 'uma palavra no meio do golpe (a primeira do turno devolve a ação, e não abre a guarda): diz de alguém, amigo ou inimigo, "acerta" ou "erra", sobre o próximo golpe dele. Deu o que disse: o amigo que acertou bate +50%; o inimigo que errou fica `aberto` até o turno dele. Não há Firmeza',
   'deu o contrário, e é o mesmo contra você: o amigo que errou fica aberto, o inimigo que acertou bate +50%. A segunda na mesma luta paga metade', 'não bater: a aposta morre, e a Mana se foi; `segurar` muda a conta', 'jogador; quem deve', 'a chance do golpe passa de 70% ou fica abaixo de 30%', '+7 para quem sabe ler a chance; −3 às cegas')
_n('sombra-a-sombra', 'De Sombra a Sombra', 'pacto', 2, 6, 'passagem', 'LF', 6, 0, '1 ação, sem golpe livre: de uma casa escura para outra, até 6 casas dali, inclusive às costas de alguém que está no escuro (do primeiro golpe dali ele só apara metade). Escuro = noite, caverna, `escuro` no tempo. FORA, à noite: entra em casa com um cômodo escuro (Furtividade como sempre)',
   'onde há luz não há caminho; quem sai da sombra fica `aberto` até o fim da rodada, e outro inimigo ao pé dali o vê chegar e ganha um golpe livre; e a cada uso alguém que gosta dele não o reconhece por 1 dia', 'tocha na casa (1 ação); `luz`; dormir de luz acesa: 1 tocha por noite, e o sono vale menos', 'amante; assassino; prisioneiro', 'bruxa e assassino, só no escuro; o alvo é quem está sem tocha', 'no escuro +5; com luz 0')
_n('nó-na-língua', 'Nó na Língua', 'pacto', 2, 5, 'silêncio', 'F', 1, 28, '1 bloco e um fio do cabelo dela. A pessoa não consegue contar UMA coisa, dita em até 60 letras, por 28 dias: nem fala, nem escreve, nem aponta. Firmeza dela contra a sua Conjuração, se não aceitou',
   'ela sabe que há um nó, e de quem era a mão: −3 na memória, e farpa se não aceitou. Todo mundo vê a pessoa engasgar numa pergunta', 'perguntar outra coisa e ler o engasgo; `hora-surda`; `desfazer`', 'casa rica com criado antigo; o próprio criado, que quer poder jurar que não disse', None, 'mundo')
_n('moeda-quente', 'Moeda Quente', 'pacto', 2, 4, 'elo', 'F', 1, 0, '1 a 3 do seu resto vão para dentro de uma coisa pequena (moeda, pão, prego). Quem a ACEITA da sua mão, por querer, fica com o resto. Não vale jogada, posta no bolso nem trocada por serviço: tem de ser dada',
   'quem deu sonha com quem levou, até ele se livrar; descoberto, é crime de peçonha, e quem levou não esquece. Criança e bicho não contam: volta para você dobrado', 'pegar com pano ou tenaz (o ferreiro pega tudo com tenaz); devolver no mesmo dia, dizendo "isto é seu": volta para ele', 'mago cheio, com vergonha', None, 'mundo')
_n('ferida-trocada', 'Ferida Trocada', 'pacto', 3, 6, 'sangue', 'LF', 4, 0, 'dois corpos que sangram, quaisquer dois, trocam entre si os filetes e as feridas abertas. O PV fica onde está. Quem não quer testa Firmeza',
   'os dois têm de sangrar: às vezes é preciso cortar o seu amigo primeiro (1 ação, 3% do PV); a marca da ferida vai junto, e a pessoa acorda com a cicatriz de outro', 'estancar antes; não ter sangue; chefe troca só filete', 'cirurgião sem escrúpulo; mãe de soldado', 'aliado com ferida grave e inimigo com ferida leve, a até 4', '+12 com ferida grave no par; 0 sem')
_n('prato-alheio', 'Prato Alheio', 'pacto', 3, 6, 'fome', 'L', 4, 3, '1 ação: por 3 rodadas, toda cura, poção, comida e fôlego recuperado a até 4 casas, de amigo ou de inimigo, vai para quem lançou, e não para quem era. Enche até o PV máximo e o teto de cura do dia; o que sobra se perde',
   'os seus também passam fome; no dia seguinte ele acorda com fome 3', '**beber veneno, com ele olhando: vai para ele também**; não curar; curar de longe', 'usurário; tísico rico', 'o outro lado tem quem cure ou beba, e o seu não', 'contra quem cura +15; sem cura 0')
_n('voz-de-dentro', 'Voz de Dentro', 'pacto', 4, 8, 'mente', 'L', 5, 0, 'escolhe um e diz POR QUE ele luta (o motivo da 11, ou o desejo da 14). Certo: ele muda de lado até o fim, sem Firmeza. Errado: `confuso` 2 em quem lançou. Bicho, morto e quem não entende a língua: não vale',
   'quem ouviu lembra para sempre: solto, vira desafeto ou devoto (a 14 decide), nunca indiferente; o chefe só hesita: perde 1 turno', '**o companheiro cujo segredo ou desejo o líder já conhece não ouve nada** ("ele já me disse"); `calado` não o impede, surdo sim; derrubar o bruxo antes de acabar', 'embaixador; inquisidor; todo rei proíbe', 'só se o bando estudou o jogador: usa `alma.alavanca` do companheiro menos conhecido', 'com o motivo certo +20; no chute −4')

# o que não coube inteiro sai inteiro: o nó na língua (nada no motor conta um segredo por boca, e o nó não teria o que calar); e, destes três, só o uso da luta
NOVOS_EL.pop('nó-na-língua')
for _k in ('chama-mão', 'hora-surda', 'sombra-a-sombra'): NOVOS_EL[_k]['onde'] = 'L'
def _tira(k, a, b=''): assert a in NOVOS_EL[k]['regra'] or a in NOVOS_EL[k]['resposta'] or a in NOVOS_EL[k]['defeito'], (k, a); NOVOS_EL[k].update({c: NOVOS_EL[k][c].replace(a, b) for c in ('regra', 'defeito', 'resposta')})
_tira('chama-mão', ' FORA: 1 lance, uma coisa que se vê pela janela: é furto (`sombra.furta`), e testemunha é quem viu a coisa voar'); _tira('chama-mão', '; prata não vem (metal cunhado é do reino)')
_tira('hora-surda', ' FORA: 1 bloco, uma casa: disfarce cai, `nó-na-língua` afrouxa, ninguém escuta nem vê de longe, runa e feitiço de pé dormem, e acordam depois'); _tira('hora-surda', 'LUTA: ')
_tira('sombra-a-sombra', ' FORA, à noite: entra em casa com um cômodo escuro (Furtividade como sempre)'); _tira('sombra-a-sombra', '; e a cada uso alguém que gosta dele não o reconhece por 1 dia'); _tira('sombra-a-sombra', '; dormir de luz acesa: 1 tocha por noite, e o sono vale menos')
_tira('dobra', ', flecha', ''); _tira('dobra', ' Haste alcança por ela'); _tira('hora-emprestada', ' e acorda um bloco mais tarde no outro dia')
_tira('voz-de-dentro', 'ele muda de lado até o fim, sem Firmeza', 'a sua Conjuração contra a Firmeza dele, com desconto de 3, porque o motivo é o dele; se cede, luta um turno do seu lado, acorda e volta para os seus. Quem é de nível ou de categoria acima da sua, quem comanda e quem está só hesitam, e perdem o próximo turno. Uma vez por luta de cada lado, ceda ele ou não'); _tira('voz-de-dentro', ' (o motivo da 11, ou o desejo da 14)', ': a prata, o medo de quem manda, a fome, a raiva, a palavra dada ou os de casa. O rosto dele diz qual, a quem sabe olhar')
_tira('voz-de-dentro', ': solto, vira desafeto ou devoto (a 14 decide), nunca indiferente'); _tira('volta-para-casa', 'Santuário a mais de 10 dias: chegam nus, e o que vestiam fica no campo, com dono a achar. ', 'Santuário a mais de 10 dias não ouve. ')
_tira('sopro-do-cogumelo', ' (o `sono` de hoje)'); _tira('sopro-do-cogumelo', ' (a reação da 2, em todos dentro)'); _tira('sopro-do-cogumelo', '; lançado perto de casa, criança e bicho também passam ali'); _tira('mão-de-chumbo', ' (o estado da 2, inteiro)')
_tira('enxurrada', '; em rua, entra nas casas (a conta vem)'); _tira('ferrugem', 'sal na peça (1 de sal, 1 bloco, 28 dias); '); _tira('mão-limpa', ' (8.3)'); _tira('mão-limpa', '; jogar o sal no poço de alguém é crime'); _tira('raiz-mestra', ' (`elementos.fechado`)')
_tira('raiz-mestra', 'sair andando dali custa 1 ação a mais', 'ali cada passo é uma ação'); _tira('parede-de-terra', '; ali nada nasce por um ano'); _tira('parede-de-terra', '; cavador passa por baixo'); _tira('parede-de-terra', '; na masmorra, a passagem fecha'); _tira('parede-de-terra', ', e bebe raio')
_tira('caminho-de-raiz', 'quem leva machado ou madeira cortada sai um ermo antes, sozinho', 'quem leva machado não entra'); _tira('caminho-de-raiz', 'queimar o tronco de saída (ficam presos até a noite seguinte); '); _tira('carrapicho', '; trocar de roupa ou banhar-se depois; quem o acha pode pô-lo num cachorro'); _tira('carrapicho', '; e ele, solto, avisa os outros')
_tira('ferida-trocada', '; a marca da ferida vai junto, e a pessoa acorda com a cicatriz de outro'); _tira('ferida-trocada', ': às vezes é preciso cortar o seu amigo primeiro (1 ação, 3% do PV)'); _tira('prato-alheio', ', comida e fôlego recuperado'); _tira('trovoada', '; entrar debaixo de teto')
_tira('moeda-quente', '. Criança e bicho não contam: volta para você dobrado'); _tira('sino-de-guerra', '; a guarda vem'); _tira('sino-de-guerra', 'silêncio; '); _tira('sino-de-guerra', ', gelo'); _tira('rédea-do-vento', '; o faro passa a trabalhar para quem está a favor'); _tira('rédea-do-vento', ' Casa acesa, névoa e pólen obedecem', ' Névoa e pólen obedecem')
_tira('risco-de-sal', 'água; ')
_tira('volta-para-casa', 'fica no chão tudo o que não estava vestido nem na mão: carga, saque, corpo de amigo', 'fica no campo, para sempre, a carga de todos os seus, e com ela o saque e os mortos (as peças, vestidas ou guardadas, vêm)'); _tira('volta-para-casa', '. O santuário cobra uma obra'); _tira('ferrugem', 'cada peça comum perde metade da durabilidade; Rara ou melhor, um quarto', 'cada peça Comum ou Incomum perde metade da durabilidade; Rara ou melhor, um quarto. Vale para as suas e as dos seus')
# os que mudaram de regra: o que o jogo faz (os números: TROVOADA e SAL, abaixo)
_tira('trovoada', ': 2d10, e tira 1 ação; no mesmo corpo, do segundo raio em diante, um quarto disso, e não tira ação', '. Só o primeiro é o grande (1d5), e tira 1 ação; o segundo e o terceiro são 1d3 e não tiram, caiam no mesmo corpo ou em outro. Este raio não salta, nem de placa em placa, nem pela água de quem está molhado. O raio que cai longe, ou na arma fincada, também se gastou')
_tira('hora-surda', 'O aço decide.', 'O aço decide. Uma vez por luta, seja de quem for')
_tira('rédea-do-vento', 'andar custa 1 casa,', 'o primeiro passo de cada turno perde 1 casa,'); _tira('rédea-do-vento', 'a favor, o tiro ganha 2 casas.', 'a favor, o tiro ganha 2 casas. Cada lado só puxa a rédea uma vez por luta.')
_tira('enxurrada', 'Pega tudo na linha, amigo também', 'Pega tudo na linha, amigo também; quem ela já pegou nesta luta só se molha')
_tira('sombra-a-sombra', '(do primeiro golpe dali ele só apara metade)', '(do primeiro golpe dali ele só apara metade; na segunda vez, venha de quem vier, ele já espera, e apara tudo)')
_tira('risco-de-sal', 'Morto que anda, espectro, chamado e coisa sem corpo não a cruzam nem batem através; se já está nela, leva o toque de sal (voz) e sai', 'Morto que anda, espectro, chamado e coisa sem corpo pagam em sal (16% do PV) para passar por ela, e o passo acaba ali; quem deles bate por cima dela paga 15%, uma vez por turno; se já está nela, leva o toque de sal e sai. Um risco só de cada vez: o novo desfaz o velho')

# ==== OS NÚMEROS NA LUTA
CORTE = dict(casas=8, base=22, grau=3, sabe=4, foco=3, tentou=4, engasga=8, fere=0.08, rodada=1)      # a conta do §6
SO_ELE = ('seta', 'juízo', 'espinho')      # só os corta quem os sabe, e não são chave de mais nada
PREGO = dict(casas=6, ate=3, seco=0.06)      # seco: o prego cheio, atirado, onde a essência não acha com que reagir
METAL = dict(placa=3, malha=2, malho=2, escudo=1, arma=1, fincado=7)
TROVOADA = dict(dado='1d5', depois='1d3', rodadas=3)      # o primeiro raio, e cada um dos outros: a soma é a mesma, haja um corpo de ferro ou cinco
SAL = dict(pisa=0.16, bate=0.15, chefe=0.5)      # a parte do PV dele que o morto paga por pisar no risco, e por bater por cima dele; em chefe, metade. É parte do PV, e não dado de feitiço: contra osso nu, que nada guarda, o dado de feitiço matava no primeiro passo
CARRAPICHO = dict(passo=0.02, arranca=0.04, dias=3)
REZA = dict(casas=3, custo=0.12, mana=2, defesa=-4, contra=32, graves=2)
SINO = dict(casas=3, rodadas=3, corta=1 / 3)
FERRUGEM = dict(casas=1, protecao=2 / 3, arma=0.75, comum=0.5, rara=0.25)
PAREDE = dict(golpes=6, impacto=2, dias=28, cava=4)
RAIZ = dict(prende=1, casas=2, dias=7, conserto=6)
VOLTA = dict(grau=0.15, teto=0.30, chefe=0.5)      # DESVIO DO DESENHO (que não tem esta volta): a palavra que a contra-palavra corta volta na boca de quem a dizia, tanto do PV por grau, até o teto; em chefe, metade. Sem ela, o feitiço media perto de zero contra mago, e o desenho pede +8
VENTO = dict(tiro=-10, alcance=2, tiros=4)      # tiros: quantos tiros o vento leva ao todo, de quem quer que sejam
SOPRO = dict(casas=1, rodadas=3, veneno=0.03, estoura=0.06)
PRATO = dict(veneno=0.05)      # o que o veneno bebido de propósito tira por rodada, dos dois
SOMBRA = dict(apara=0.5, aberto=1)      # quanto do que o alvo apara o golpe das costas tira · por quantas rodadas quem sai da sombra fica aberto
APOSTA = dict(certo=0.5)
CHAMA = dict(contra=20, fere=0.03)
TROCA = dict(corta=0.03)
FORA_LUTA = dict(hora_cansaco=3, prato_fome=3, casa_espera=91, nus=80)      # nus: em blocos de caminho (10 dias de estrada)
# quem não tem ordem: a chance que o faz cortar e espreitar, o grau que vale o olho, quantas rodadas entre duas espreitas, e entre dois lançamentos do mesmo feitiço
ROB = dict(reza=0.6, finca=0.2, corta=0.4, olha=0.6, grau=2, folga=4, atras=3, hora=1.0, aposta=0.6, voz=0.4, de_novo={'*': 4, 'aposta': 2, 'chama-mão': 1, 'trovoada': 5, 'hora-surda': 5, 'ferrugem': 9, 'mão-de-chumbo': 3, 'enxurrada': 2})
CHUMBO = 0.3      # o que o amigo pesado bate a mais, por cima do estado
CHUMBO_COBRA = 1  # o fôlego que ele paga quando o peso larga
HORA = 1.0        # o golpe corpo a corpo do turno emprestado; com a flecha junto, três arqueiros passavam de +20
ACOES = {'mão-de-chumbo': 1, 'contra-palavra': 1, 'carrapicho': 1, 'raiz-mestra': 1, 'aposta': 1, 'sombra-a-sombra': 1, 'rédea-do-vento': 1, 'hora-emprestada': 1, 'enxurrada': 1, 'prato-alheio': 1, 'sopro-do-cogumelo': 1, 'parede-de-terra': 1, 'dobra': 1}      # (a sombra vai a 6 casas, e não a 12, custa 6 de Mana, e não 4, e quem chega chega aberto: caía no mago na primeira rodada, e passava de +20)
# os que são uma palavra só: 1 ação, e não o turno
NA_HORA = ('trovoada', 'hora-surda', 'ferrugem')      # os de grau 4 que gastam o turno, mas saem nele. DESVIO DO DESENHO (o 7 os faz esperar o turno seguinte): esperando, não pagavam nem na cena deles; e só pegam metade da luta
MATA = ('floresta', 'brejo')
SOLTAS = ('aposta', 'hora-emprestada', 'mão-de-chumbo', 'carrapicho', 'raiz-mestra')      # ditos no meio do golpe: o primeiro do turno devolve a ação, e quem está colado não ganha o golpe livre. DESVIO DO DESENHO (o 7 cobra a ação): medidos com ela, nenhum pagava a flecha de magia que deixava de sair
VOZ = dict(turnos=1, le=30, peso=-5, certo=3)      # quem ouviu a voz luta deste lado por tantos turnos dele, e no fim da rodada volta para os seus · a leitura do rosto · o peso na memória · o que o motivo certo tira da Firmeza

# O aviso da mesa quando ele serve, mas o momento é ruim (a mão que lança tudo o que a tela oferece perdia com eles): o que ele quer para pagar o turno
RESSALVA = {
 'hora-emprestada': 'quer um dos seus que bata de perto, já colado num deles, com fôlego, e que já agiu nesta rodada',
 'aposta': 'quer um golpe quase certo dos seus, ou quase perdido deles', 'prato-alheio': 'quer um deles já ferido, e quem o cure',
 'sino-de-guerra': 'quer dois deles de placa, escudo ou osso ali perto', 'enquanto-eu-rezar': 'quer os seus já feridos, ou menos do que eles, e ninguém colado em você',
 'trovoada': 'quer o ferro deles ainda longe, e os seus batendo de longe (sozinho, só do nível 30 para cima)',
 'hora-surda': 'quer dois a mais lançando do lado deles, e mais ferro do seu', 'rédea-do-vento': 'quer mais arcos do lado deles do que do seu', 'mão-de-chumbo': 'quer um dos seus de perto, com fôlego e ao alcance de alguém',
 'sopro-do-cogumelo': 'quer dois deles juntos, e os seus batendo de longe', 'carrapicho': 'quer quem salta, ou está para fugir',
 'ferrugem': 'apodrece o dos seus também, e quer dois de ferro a mais do lado deles', 'dobra': 'quer um dos seus, livre, e um deles que lute de longe',
 'parede-de-terra': 'quer arcos só do outro lado, e ninguém ainda se batendo', 'ferida-trocada': 'quer ferida grave nos seus, e leve no outro',
}
# A PERDA, DITA ANTES. O que cada um tira de quem lança e dos seus, e que não volta quando ele acaba: vai ao lado da ordem em toda linha da tela, também no "também" (elementos_var.perde soma o resto no corpo e a dívida)
PERDE = {
 'volta-para-casa': 'toda a carga dos seus, que fica no campo', 'ferrugem': 'metade da durabilidade das peças dos seus perto dele (da Rara para cima, um quarto)', 'risco-de-sal': '1 de sal', 'prato-alheio': 'fome +3 depois',
 'hora-emprestada': 'o próximo turno dele, ou cansaço +3 se a luta acabar antes', 'enquanto-eu-rezar': '12% do seu PV por queda segurada, e na segunda uma ferida grave', 'contra-palavra': 'o que você pôs nos seus, que cai',
}
PERGUNTA = ('volta-para-casa', 'ferrugem')      # os que gastam para sempre o que é dos seus: a ordem só vale com `vai`; sem ele, a luta diz a perda e pergunta
# o mesmo, no feitiço lançado fora da luta (o `conta`, e a página)
PERDE_FORA = {
 'mão-limpa': '1 de sal, que fica preto na carga e tem de ser enterrado em 7 dias', 'moeda-quente': 'a confiança dela, se um dia souber (e é crime)', 'parede-de-terra': 'a estrada, fechada 28 dias, para você também',
 'caminho-de-raiz': 'a noite de sono de todos, e 5% da fartura dos dois ermos por 28 dias', 'ferida-trocada': 'a opinião de quem fica com a ferida pior e não queria',
}

# O que a tela diz do feitiço, em uma linha (agora.FEITICO_FAZ): só o efeito, como se vê
FAZ = {
 'chama-mão': 'a arma caída volta à mão, sua ou de um aliado; ou o frasco do cinto dele vem à sua', 'mão-de-chumbo': 'um corpo pesa: o inimigo não corre nem voa; o seu bate mais forte, abre a guarda de quem acerta e não cai',
 'contra-palavra': 'por 2 rodadas, corta qualquer feitiço de quem você olha', 'rédea-do-vento': 'o vento sopra para o lado deles: os primeiros tiros contra ele se perdem, e as tochas de todos se apagam', 'hora-emprestada': 'um aliado age agora um turno inteiro, com o golpe de perto em dobro, e perde o próximo dele',
 'dobra': 'duas casas viram a mesma, para todos', 'trovoada': 'por 3 rodadas o raio cai em quem tem mais metal, seja de quem for: o primeiro é o grande', 'hora-surda': 'por 2 rodadas, magia nenhuma, de lado nenhum; e você perde o turno que vem',
 'risco-de-sal': 'morto e coisa sem corpo pagam para cruzar a casa riscada, ou para bater por cima dela', 'mão-limpa': 'com 1 de sal, tira 1 de resto de quem estende a mão', 'sino-de-guerra': 'o que é duro a até 3 casas trinca, seu também; quem canaliza perde o feitiço',
 'enquanto-eu-rezar': 'enquanto reza, nenhum dos seus a até 3 casas cai', 'volta-para-casa': 'a carga de todos fica no campo; os seus saem da luta e acordam no santuário do voto', 'enxurrada': 'água em 5 casas: molha, fere e empurra todos na linha',
 'carrapicho': 'gruda nele: não salta, e cada passo fere; se fugir, deixa rastro', 'raiz-mestra': 'ali ninguém salta nem some, e o inimigo que já pisa ali fica preso 1 turno; fora da luta, 6 de prata ao dono da casa', 'parede-de-terra': 'fecha uma casa, para os dois lados', 'sopro-do-cogumelo': 'nuvem que envenena, amolece e faz dormir quem fica nela',
 'caminho-de-raiz': 'de um ermo com mata a outro, numa noite sem sono', 'ferrugem': 'o ferro perto do alvo protege e fere menos até o fim; e as peças, dos seus também, perdem metade da durabilidade para sempre', 'aposta': 'diga se o próximo golpe de alguém acerta ou erra: o certo rende, o errado rende contra você', 'sombra-a-sombra': 'de uma casa escura às costas de alguém no escuro: o primeiro golpe dali se apara pela metade, e você fica de guarda aberta',
 'nó-na-língua': 'a pessoa não consegue contar uma coisa, por 28 dias', 'moeda-quente': 'passa o seu resto a quem aceitar a coisa', 'ferida-trocada': 'dois corpos que sangram trocam o sangue que perdem', 'prato-alheio': 'por 3 rodadas, a cura perto vem para você',
 'voz-de-dentro': 'diga por que ele luta (prata, medo, fome, raiva, dever ou casa: o rosto dele o diz): certo, e se ele cede, luta um turno por você; quem é mais que você só hesita; errado, a confusão é sua; uma vez por luta',
}
# Como se escreve cada um na luta (depois de `lancar NOME`)
COMO = {
 'chama-mão': 'em NOME', 'mão-de-chumbo': 'em NOME', 'contra-palavra': 'em NOME', 'rédea-do-vento': '', 'hora-emprestada': 'em ALIADO', 'dobra': 'casa N casa M', 'trovoada': '', 'hora-surda': '', 'risco-de-sal': 'casa N', 'sino-de-guerra': '',
 'enquanto-eu-rezar': '', 'volta-para-casa': '', 'enxurrada': 'em INIMIGO', 'carrapicho': 'em INIMIGO', 'raiz-mestra': 'casa N', 'parede-de-terra': 'casa N', 'sopro-do-cogumelo': 'casa N', 'ferrugem': 'em INIMIGO', 'aposta': 'em NOME acerta|erra',
 'sombra-a-sombra': 'em INIMIGO', 'ferida-trocada': 'em NOME com NOME', 'prato-alheio': '', 'voz-de-dentro': 'em INIMIGO dizendo MOTIVO',
}
# Em quem vai: 'inimigo', 'amigo', 'qualquer', 'casa', 'nada'
ALVO = {
 'chama-mão': 'qualquer', 'mão-de-chumbo': 'qualquer', 'contra-palavra': 'inimigo', 'rédea-do-vento': 'nada', 'hora-emprestada': 'amigo', 'dobra': 'casa', 'trovoada': 'nada', 'hora-surda': 'nada', 'risco-de-sal': 'casa', 'sino-de-guerra': 'nada',
 'enquanto-eu-rezar': 'nada', 'volta-para-casa': 'nada', 'enxurrada': 'inimigo', 'carrapicho': 'inimigo', 'raiz-mestra': 'casa', 'parede-de-terra': 'casa', 'sopro-do-cogumelo': 'casa', 'ferrugem': 'inimigo', 'aposta': 'qualquer',
 'sombra-a-sombra': 'inimigo', 'ferida-trocada': 'qualquer', 'prato-alheio': 'nada', 'voz-de-dentro': 'inimigo',
}
FAMILIA_CONTROLE = {'mão-de-chumbo': 'pernas', 'carrapicho': 'pernas', 'ferida-trocada': None}

# POR QUE ALGUÉM LUTA (a voz-de-dentro): {chave: (como se diz, o que se vê nele)}. Quem tem nome no mundo leva o que a alma dele tem; quem é da cena leva um destes
MOTIVO = {
 'prata': ('a prata', 'olha para a bolsa antes de olhar para a arma'), 'medo': ('o medo de quem manda', 'espia o chefe a cada golpe'), 'fome': ('a fome', 'tem o rosto chupado'),
 'raiva': ('a raiva', 'fala alto, e fala de alguém'), 'dever': ('a palavra dada', 'não recua, e não gosta do que faz'), 'casa': ('os de casa', 'leva no pescoço uma coisa de criança'),
}

# o querer da alma (tabelas_alma.DESEJOS) dito num dos seis; o que não está aqui é 'casa'
MOTIVO_DE = {'prata': ('terra', 'oficina', 'dever_nada', 'penhor', 'lucro'), 'fome': ('mesa', 'semente'), 'raiva': ('cair', 'fera', 'saber_morte', 'livre'), 'dever': ('cancao', 'nome_casa', 'cargo', 'muralha', 'capa', 'obra', 'sepultura', 'enterro')}
NAO_ENFERRUJA = ('osso', 'pedra', 'madeira', 'prata', 'ouro', 'pano')

# ==== O RESTO (§8)
RESTO = dict(grau={3: 1, 4: 2, 5: 4}, forcado=1, corte=1, gravou=1, corpo=2, dias=7, come=0.05, vaso=6, bate_base=24, bate_por=2, bate_max=6, bate_mao=2, prata=12, prata_janela=24, nodoa=3, janela=28, cena=28, chao=0.25, desvio=91, preto=7)
RESTO_CORPO = {  # família: (o sinal, com 1 · CHEIO, na conta exata: ganha · perde · PASSOU DA CONTA: o que acontece naquela noite)
 'céu':   ('o cabelo levanta perto de ferro', 'sabe o céu de amanhã sem errar', 'o primeiro tiro da luta o escolhe', 'três dias de temporal sobre a terra onde ele dorme'),
 'fundo': ('a cadeira geme quando ele senta', 'na luta não é derrubado nem empurrado', 'anda 1 casa a menos', 'a estrada mais perto cede: 3 dias fechada'),
 'brasa': ('a neve não assenta na capa', 'a ferida fecha mais depressa', 'come por dois', 'fogo onde ele dorme: ele e quem dorme junto acordam queimados (10% do PV)'),
 'brejo': ('flor murcha na mão dele', 'veneno nele passa numa rodada', 'a comida na carga dele estraga, 1 por dia; −2 em toda fala', 'quem está sob o mesmo teto adoece: cansaço +3'),
 'véu':   ('esquecem de pôr o prato dele', 'na primeira rodada da luta o golpe o procura mal (Defesa +3)', 'a gente esquece com quem falou: −3 em toda fala', 'some, e acorda no povoado vizinho sem a carga'),
 'fado':  ('responde antes da pergunta', 'Defesa +1', 'o sono vale metade', 'a página mais nova do caderno se apaga, e ele não sabe qual era'),
}
# o que a meia-noite leva de quem passou da conta, dito curto ao lado da ordem (elementos_var._noite diz o mesmo com o nome das coisas, e é ela que cobra)
TRANSBORDA = {'céu': 'três dias de temporal', 'fundo': 'a estrada mais perto fecha 3 dias', 'brasa': '10% do PV, seu e de quem mora com você', 'brejo': 'cansaço +3, seu e de quem mora com você', 'véu': 'a carga toda, e você acorda noutro povoado', 'fado': 'a página mais nova do caderno'}
NODOA = {   # 3 restos da mesma família largados no mesmo chão em 28 dias abrem uma NÓDOA, por 28 dias: (o sinal · como se fecha antes · os bens que custa · os blocos pesados)
 'céu':   ('ovelha com o pelo em pé, e estalo no portão de ferro', 'uma haste de ferro alta, aterrada: 4 de metal', dict(metal=4), 1),
 'fundo': ('carro atola em chão seco', 'pisar a terra de volta: 2 blocos pesados', {}, 2),
 'brasa': ('grama que não gela', 'deixar queimar de vez: 5 de lenha, com alguém olhando', dict(lenha=5), 1),
 'brejo': ('leite azeda no balde', '6 de sal, espalhado e revirado', dict(sal=6), 1),
 'véu':   ('cachorro late para o canto vazio', 'luz acesa sem parar, com alguém acordado: 3 tochas', dict(tocha=3), 1),
 'fado':  ('galo canta na hora errada', 'contar ali, em voz alta, uma verdade que custe (`verdade="..."`): quem ouvir guarda', {}, 1),
}

# ==== O QUE SE FORJA (§9): a ficha e a regra daqui; a obra é da área 4
FORJA_EL = {   # entram na tabela de obras da 4 (tipo `outro`); a essência vem da matéria, sem sorteio. `mat` pelo nome da área 1
'prego-cego':     dict(nome='Prego Cego', cat=2, ess='vazio', mat={'ferro-cego':1}, rende=3, regra='`prego em NOME` (1 ação): a até 6 casas, espreita SEM saber magia, sem Mana e sem chave: o primeiro feitiço dele, até grau 3, entra no prego (sem dado). Cheio, serve de pedra: atirado, solta de uma vez a essência que bebeu',
   defeito='um por pessoa por luta (a mão formiga). Dois pregos cheios na mesma bolsa vazam: 1 de resto por dia no dono', resposta='lançar um truque para gastar o prego; grau 4 o estoura, e o feitiço sai com metade', quer='guarda, contrabandista, marido de maga'),
'vaso-de-resto':  dict(nome='Vaso de Resto', cat=1, ess=None, mat={'metal:1':4}, rende=1, regra='guarda até 6 de resto, de qualquer essência, menos opostas (racham o vaso). Cheio, vai à bigorna', defeito='essências opostas o racham: tudo o que havia cai no chão onde ele está', resposta='não misturar', quer='mago velho; e quem compra resto cheio sem dizer para quê'),
'estaca':         dict(nome='Estaca de Âncora', cat=2, ess='espinho', mat={'ferro-ouriço':2}, rende=4, regra='pede as 4, uma por canto: ninguém salta para dentro nem para fora daquela casa, e porta de mago não abre. Na luta ali, ninguém salta', defeito='vale para os dois lados: nem você salta ali, nem a porta de mago abre para sair', resposta='arrancar UMA (1 bloco): as quatro caem', quer='cofre, cadeia, quem tem filha e quem tem inimigo que salta'),
'soleira-gêmea':  dict(nome='Soleira Gêmea', cat=4, ess='passagem', mat={'ferro-da-outra-margem':2}, rende=2, regra='Duas soleiras, duas portas: quem pisa numa sai na outra, sem mago. Uma pessoa, uma vez por dia, sem carga. Chumbada na pedra, não se muda', defeito='não tem tranca: quem tomar a outra casa entra na sua', resposta='arrancar a pedra; `raiz-mestra` ou estacas', quer='irmãos separados; dois castelos; a guerra (12)'),
}

# ==== O SEGUNDO USO DO TRUQUE (§11)
TRUQUE_OUTRO = {   # truque: (Mana, faz, custa ou estraga, resposta). A luz, a benzedura, o conservar e o vigiar ficam sem segundo uso: o motor ainda não tem o que eles mudariam
 'remendar':  (3, 'peça QUEBRADA volta à mão por um dia, com durabilidade 1 e sem efeito. À meia-noite morre, e nem a forja a refaz: a tela o diz e pede `vai` antes de gastar', 'vendê-la assim, não se vende: a mão não deixa', 'bater nela: um golpe basta'),
 'achar':     (2, 'na porta de uma casa: há aqui peça que saiu da minha mão? sim, não, e quantas', 'quem a tem sente a peça esquentar, e se lembra de você', 'deixar a peça longe de casa'),
}

# ==== AS FRASES
TRUQUE_TOTAL = 5      # quantas vezes se faz o primeiro uso até ver o segundo
PAGINA = dict(corte='Cortar a palavra: `cortar NOME` enquanto ele canaliza, `espreitar NOME` antes de ele abrir a boca. Só se corta o que se sabe, ou o que é o contrário do que se sabe. Quem erra feio engasga.',
              resto='A magia de grau 3 para cima deixa resto no corpo de quem a fez: 1 no grau 3, 2 no 4, 4 no 5; mais 1 com mão menor do que ela pede, ou no osso. Gravar feitiço de grau 2 ou mais deixa 1. Os ritos (quebrar maldição, praga) não deixam. Sai 1 a cada 7 dias sem lançar nada de grau 2 ou mais; o que é contrário se come, e tira 5% do PV; e na bigorna se bate. Passou do que o corpo aguenta, a meia-noite cobra, dormindo ou não, pelo que mais há nele: ' + '; '.join(f'{k}, {v}' for k, v in TRANSBORDA.items()) + '.')
