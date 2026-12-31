# Área 8: as habilidades ativas (regras gerais, LUTAR, portas e criar a sua)

Só vale no mundo que já recebeu a etapa. Forjar, coletar, viajar e falar ficam em `ativas_mundo.py`.

## Gerais
- As de golpe (luta) ocupam as vagas de golpe de sempre. As de fora vão em "o que levo": 3, mais 1 a cada 25 níveis (teto 7).
- Trocar o que se leva: `ativas.py leva A,B,C`; vale quando dormir numa cama. Habilidade guardada não se usa.
- Cada gesto de fora: uma vez por dia. `ativas.py usa NOME [ALVO]` mostra a conta e o custo sem dado; com `vai` no fim, paga e rola uma vez.
- Peça em uso com a essência oposta à do gesto: contra +4.
- O "?": a página diz o gesto visto; o que faz aparece quando ele a viu dar certo ou a aprendeu; o que cobra, quando viu falhar.

## Na luta (toda ordem é `chamar PALAVRA [em ALVO]`)
### Contar até Três (`chamar conta`; 1 ação, 1 de fôlego, 1 por luta)
- três rodadas seguidas: um, dois, três, em voz alta. O um custa 1 ação; o dois e o três saem sozinhos no começo do seu turno, sem ação. Quem conta luta e anda enquanto isso. Do TRÊS até o fim da rodada seguinte, o primeiro golpe de cada um dos seus em cada rodada (até 5 casas de quem conta) leva +acerto e +dano%, e quem o recebe não reage. Com menos de 2 aliados em pé, vale a metade (para baixo, mínimo 1)
- Cobra: todo mundo ouve: do DOIS até o três cair, o inimigo que pensa se guarda (10): +2 na Defesa e −2 no acerto, o preço da postura defensiva. O um gasta uma ação, e calar ou derrubar quem conta perde tudo
- A luta para para o jogador quando o INIMIGO diz o dois. Conta perdida antes do dois que alguém ia roubar: a vez e o fôlego do Bater no Dois voltam
- Responde-se: calar quem conta (`calado`), empurrá-lo, derrubá-lo; ou guardar no três

### Bater no Dois (`chamar dois`; 0 ação, 3 de fôlego, 1 por luta)
- com uma conta de QUALQUER lado no DOIS, a luta para e pergunta (na conta sua também). Quem dá a ordem corta a conta e abre a guarda de um inimigo à escolha, até o fim da rodada; ele mesmo não bate nessa hora. Quem bate, antes de todos, são os avisados na 1ª rodada (`chamar avisa em NOME`, de graça, até 2), com +dano%
- Cobra: cada avisado que bate adianta uma ação do turno seguinte. Sem ninguém avisado, só resta o alvo aberto
- Responde-se: quem não espera conta nenhuma (bicho, fúria); quem já o conhece
- Medida (1600 lutas por semente, Adepto, dois avisados, quatro sementes): sozinha vale +4,8, +2,9, +5,7 e +5,0 (média +4,6), com erro de uns 2 pontos; sem avisar ninguém, +3,4 a +5,1. O teto dela é 5, e vale para a média: uma semente sozinha pode passar um pouco

### Cantar o Golpe (`chamar canta bate|anda|guarda|lança em NOME`; 1 ação, 0 de fôlego)
- diz o que ele fará no turno SEGUINTE ao que a tela já mostra. Acertou: 1 leitura dele (2, se não foi `bate`), e guarda até g.guarda. bate = golpe ou Arte · anda = muda de casa por querer · lança = feitiço, frasco, tiro · guarda = nada disso. Vale o que ele fizer em QUALQUER ação daquele turno; `guarda`, só se nenhuma outra
- Cobra: errou: ele percebe que você olhava o lado errado, e o próximo golpe dele em você leva +3. Contra 5 ou mais iguais, não há o que ler
- Responde-se: variar: quem não repete não se lê. `confuso` e bicho enfurecido contam como erro

### Eu Disse (`chamar disse`; 0 ação, 1 de fôlego)
- postura de graça: gasta 1 leitura (e a reação da rodada) na hora em que ele faz o que você cantou. Bate: o golpe perde corta% e ele leva volta% de G. Lança: o que o atinge perde corta%. Anda: ele para na casa ao seu lado. Guarda: a guarda não vale contra o seu próximo golpe
- Cobra: gasta a reação: quem tem Riposta ou aparar escolhe um; a leitura é de UMA pessoa e morre se ela trocar de arma
- Responde-se: trocar de arma; dois batendo em você ao mesmo tempo

### a Corda de Dois (`chamar corda em NOME`; sem ação, sem fôlego, 1 por luta)
- pede 1 `corda` da carga, o mesmo bem da 11 (`ativas.py corda`: 1 pano e 1 de couro:0, 1 bloco; volta se ninguém a cortou). Você e um aliado colado ficam presos um ao outro até o fim, com até g.casas entre os dois. Ninguém empurra, puxa ou derruba da beira um sem vencer os dois (vale o melhor teste). Inimigo que cruza a linha entre os dois perde o resto do passo, uma vez por rodada
- Cobra: o que um leva o outro sente: raio que acerta um acerta o outro com metade; se um foge, arrasta; quem cai prende o outro na casa até ser puxado ou cortado
- Responde-se: `chamar corta em NOME` (de todos, sem saber nada: 1 ação e uma lâmina, colado à linha, acerta em 12); fogo num dos dois

### Recolher a Corda (`chamar recolhe`; sem ação, 1 de fôlego, 2 por luta; puxa na hora da ordem)
- o outro volta para a casa ao seu lado, de pé ou caído, sem golpe livre de ninguém. Quem está na linha é varrido: Agilidade contra a sua Força, ou cai e leva dano% de G. Se ele acabou de bater, foi uma jogada só: entra, bate e some
- Cobra: na linha não há amigo: aliado no meio também é varrido; gente de placa, com Força abaixo de 24, só vem metade
- Responde-se: a corda cortada; corpo que ninguém arrasta (`ancorado`, `enraizado`, chefe): então é você que vai até ele

### o Balde da Têmpera (`chamar balde em NOME`; 1 ação, 0 de fôlego, 1 por luta)
- UM balde por luta, enchido antes (`balde água` em povoado, na forja ou no poço; `balde óleo` com 1 tocha). Alcance 2. ÁGUA: apaga o fogo dele (fica anotado `quente`) e o deixa `encharcado`, sem passar por `reacoes.toca`: não vira névoa; num aliado, também apaga e lava ácido. Com a água da 10: cala a segunda voz oposta, até o fim do dia. ÓLEO: o próximo fogo que o tocar dura +1 rodada, e chão e pé não o apagam
- Cobra: leva uma mão até ser jogado; a água que serve ao raio do seu mago serve ao raio do outro; óleo em quem está colado a você passa para você quando arder
- A água não se joga em quem não tem corpo (o balde fica cheio). O balde cheio não se enche por cima: esvazia-se antes (`ativas.py solta balde`)
- Responde-se: corpo de fogo seca em 1 turno; de óleo, jogar-se na água

### Choque de Têmpera (`chamar choque em NOME`; 1 ação, 1 de fôlego, 1 por luta)
- em quem tomou fogo há até 2 rodadas (`quente`) e agora está `encharcado`, de quem quer que tenha vindo a água: o golpe leva um estalo de dano% de G (soltura), e a peça de metal da parte atingida `racha` por 3 rodadas (protege a metade); casca e carapaça também. O encharcado sai ANTES do golpe, para nenhuma reação (2) o gastar primeiro; se o golpe não entra, ou pega em couro, a água continua lá, a vez não se gasta e a ordem vale na ação seguinte. Quem tem as duas metades e o balde cheio dá uma ordem só, e molha e bate na mesma ação. O ferro quente que esfria de uma vez não perdoa: o ferreiro sabe, o soldado não
- Cobra: a peça rachada perde g.dur% da durabilidade máxima: se é couraça que você queria, estragou-a. São três jogadas, e sozinho raramente se chega lá. Sem as duas metades, a ordem é recusada
- A janela é curta, e a luta a mostra: para e pergunta quando o alvo fica quente (se quem é comandado tem o balde cheio de água, a arma de pancada e o choque por gastar) e quando ele fica quente e molhado
- Responde-se: couro e pano não racham; peça de gelo não esquenta; secar-se (fogo, sal, soltar)

### Deixar o Ferro (`chamar crava em NOME`; 1 ação, 1 de fôlego, 1 por luta)
- golpe de ponta ou corte; o golpe leva +dano% e, se fere, a arma fica nele e sangra por 3 turnos. Se o ferro não fica, a vez da luta não se gasta (o fôlego, sim) e a ordem vale na ação seguinte; ficando, a luta para e pergunta. Quem sabe Arrancar o Ferro, está colado e não tem outra arma no cinto já o arranca na ação seguinte do mesmo turno (senão bateria de mão vazia). Um ferro por corpo, contando dentes, bico, azagaia e espinho da 5: em quem já traz um, a ordem é recusada antes do dado, sem gastar vez nem fôlego. Enquanto está lá, ele é `lento`, renovado a cada turno dele (como na azagaia; não conta em `cobra_junto`), e fica `pesado` g.rodadas. Você passa à segunda arma ou ao punho. Martelo não fica em ninguém: quem é de malho leva outra coisa no cinto
- Cobra: a sua arma está no corpo do outro: só vale com outra arma no cinto, ou sabendo Arrancar o Ferro. Se ele fugir, sair, ou ficar com o campo, ela vai com ele, e é perda de verdade: tem dono novo (ou fica solta no lugar, quando foi bicho), e anda pelo mundo
- Responde-se: ele mesmo a tira, do segundo turno em diante (`livrar`, da 5: 1 ação, leva 15% de G) e fica com ela na mão

### Arrancar o Ferro (`chamar arranca em NOME`; 1 ação, 1 de fôlego)
- colado a quem tem ferro no corpo (o seu, o de um aliado, a haste da única, a seta ou o virote que tirou 10% do PV ou mais): sai com dano% de G de quem o pôs, e `sangue` 2 turnos. A arma fica com quem arrancou. Num ALIADO tira sem dano, com o mesmo sangue: é remédio de campo
- Cobra: o que estava preso se solta: acabam o `pesado` e o `lento`. Seta e virote valem a metade
- Responde-se: chegar antes: qualquer um colado arranca; corpo sem sangue (morto, pedra) não sangra

### Tomar o Mal (`chamar mal ESTADO em NOME`; 1 ação, 0 de fôlego, 2 por luta)
- colado a um ALIADO, sem dado: um estado ruim ou filete dele passa a você, com o prazo que falta. Enquanto o carrega, o primeiro golpe seu que fere tenta passá-lo adiante: Vigor + g.teste contra o Vigor de quem levou
- Cobra: até lá é seu, conta nos três do seu corpo e age em você; ele resistiu: fica com você, e ganha +1 rodada
- Responde-se: não se deixar ferir por ele; quem é imune devolve na hora

### Cobrar Tudo Junto (`chamar cobrança em NOME`; 1 ação, 1 de fôlego, 1 por luta)
- um golpe; se acerta, cada estado ou filete DIFERENTE que o alvo já tinha antes dele, até 3, vira cada% de G a mais (soltura), e todos saem. Serve de cobrança a qualquer preparo, desta ou de outra área, seu ou dos outros
- Cobra: solta o alvo de tudo: o preso anda, o cego vê. Com um estado só, valia mais ter deixado. Errou: os estados e a vez da luta ficam, o fôlego não
- Responde-se: limpar-se antes (água, sal, `soltar`); chefe divide por três

Eu Sei Onde Quebra (`chamar rebite em NOME`): pede ter lido a mão de quem fez uma peça do alvo (parte 2). Uma vez por luta, 2 de fôlego: metade do dano, com mais acerto, e a peça cede. A armadura racha 2 rodadas em todas as partes que veste. Se o golpe não entra, a vez não se gasta.

Ajustes feitos na implementação:
- Quem conta e é comandado luta como quem ataca até o TRÊS (ou até perder a conta) e depois volta à ordem que tinha.
- Uma ordem `chamar` guarda a que valia antes, e a devolve depois de feita.
- O robô só prepara quando há quem cobre ao lado, ou quando a habilidade lhe veio do mundo; no máximo 2 por bando com o que o mundo dá.

## Aprender
- De um mestre (`ativas.py aprende NOME de=PESSOA`): golpe pela regra de hoje (estima ou salário; havendo prata, o primeiro comando só diz o preço inteiro, e começa com `pago=1`); as de fora custam uma coisa, que o Mestre confirma (`pago=1`), e 6 blocos, que param e retomam. O estudo de cada habilidade fica guardado: começar outra não apaga o anterior.
- Toda habilidade com porta de mestre tem quem a ensine, por ofício; se essa pessoa morre, outra do mesmo ofício passa a ensinar.
- Mestre que soube que você quebrou para ler uma peça dele não ensina mais nada a você. Recolher a Corda e a Têmpera na Luta não têm mestre: só o feito ao fim de uma luta.
- Sofrida duas vezes: 6 blocos sozinho (`ativas.py aprende NOME`).
- Saiu da luta por um fio, ou conviveu com quem morreu: a oferta vem uma vez (`ativas.py aceita` / `recusa`); o não adormece 91 dias.
- Quem ensina uma coisa de um par não ensina a outra.

## Criar a sua
- `ativas.py faisca MOMENTO VERBO "o gesto"`: o próximo teste do momento (forjar, coletar, viajar, falar) sai 3 mais difícil. Três acertos em três dias, em dois lugares (na bancada, três obras).
- `ativas.py fecha "Nome" paga=A,B resposta=R [cobra=DEIXA]`: 10 blocos de ensaio no povoado, que param e retomam; o preço soma 5 ou mais. A primeira falha escreve o que ela cobra.
- Verbos que existem: mostra (forjar coletar viajar falar): abre a página de uma matéria que ele tem na carga, até Incomum; antecede (viajar): no próximo encontro da estrada, quem só foi visto passa a ver também; desvia (viajar): o próximo encontro passa ao largo, por 3 de comida; apressa (forjar): uma obra aberta sai com 1 bloco a menos.
- Partes do preço: bloco 1, materia 1, deixa 2, nome 2, peca 2, ferida 3.
- Quem a vê copia: 5 vistas, alguém do mundo aprende; 12, o reino se acostuma (contra +4 lá).

## O que ficou de fora do desenho (o Mestre não promete)
- Criar a sua: só os verbos mostra, antecede, desvia e apressa. Esconde, troca, segura, chama e prende não existem.
- A porta do livro não existe: nenhuma habilidade se aprende lendo.
- Portas que abrem sozinhas, nas de luta: ver fazerem com você duas vezes (treina-se sozinho), sair por um fio (a Corda) e dois feitos ao fim de uma luta (Recolher a Corda e a Têmpera na Luta). Os outros feitos escritos nas fichas (Contar até Três, Eu Disse, Balde, Choque, Deixar e Arrancar o Ferro, Tomar o Mal, Cobrar Tudo Junto) não abrem sozinhos: aprende-se de mestre.
- Criar a sua: os preços são bloco, matéria, deixa, nome, peça e ferida (não há noite nem opinião); as respostas do mundo são só clima, rancor e costume.
- Levantar e Ir Embora: o preço de um pedido quem diz é o Mestre, e a metade dele também (o motor avisa que a pessoa veio atrás). A porta fechada por 30 dias é do motor.
- Chamar Testemunha: que o OUTRO não falte com a palavra é aviso ao Mestre. A promessa do personagem diante dela o motor cobra, em dobro.

## As provas
- `python3 provas_ativas.py`: a prova da parte (menos de 60 s). `python3 provas_ativas_mundo.py`: a de fora da luta.
- `python3 provas_ativas_cadeia.py [save] [so=chave,chave] [semente=N]`: A CADEIA. Para cada uma das 40: aprende-se pelo comando, cumpre-se pelo comando cada condição da tela, usa-se pelo comando ou na luta aberta por `ato.luta_nova`, e confere-se no estado gravado que o efeito veio e que o preço caiu. Leva uns 4 minutos; com `so=` corre-se uma parte; com `save`, numa cópia do save. Mudou um gesto, corre-se a cadeia dele.
- `python3 provas_ativas.py forca [grupo] [semente] [lutas]`: a balança, em segundo plano. Preparar sem ter quem cobre não vale nada, e até perde (o balde sozinho contra placa: uns 7 pontos a menos).
