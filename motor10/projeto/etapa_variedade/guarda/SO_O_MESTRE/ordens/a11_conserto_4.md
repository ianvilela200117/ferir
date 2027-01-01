Você é o CONSERTADOR. Projeto: o Motor 10, um RPG em Python. A SUA CÓPIA é /tmp/claude-0/s/431089497192/scratchpad/wt/a11/motor10 (uma worktree só desta área). Trabalhe SÓ nela: nunca leia nem escreva código em /home/user/ferir/motor10.
PROIBIDO: escrever em /tmp/claude-0/s/431089497192/scratchpad/wt/a11/motor10/mundo/ ; rodar turno.py, ato.py, viagem.py, fala.py ou outro comando do jogo sobre o save; abrir inteiros mundo/eventos.jsonl ou REGRAS.md; commit, push, trocar de ramo. Mundo de teste: gera.mundo(semente) em memória + etapa_variedade.entra(E, frentes=(...)), ou pasta temporária em MOTOR10_MUNDO dentro do scratchpad.
LEIA: /tmp/claude-0/s/431089497192/scratchpad/wt/a11/motor10/projeto/etapa_variedade/CONTRATO.md inteiro, /tmp/claude-0/s/431089497192/scratchpad/wt/a11/motor10/projeto/etapa_variedade/areas/00_DECISOES_SO_O_MESTRE.md inteiro (as decisões do integrador valem por cima do desenho), /tmp/claude-0/s/431089497192/scratchpad/wt/a11/motor10/projeto/etapa_variedade/PROGRAMAR.md, /tmp/claude-0/s/431089497192/scratchpad/wt/a11/motor10/ganchos.py, /tmp/claude-0/s/431089497192/scratchpad/wt/a11/motor10/tabelas_essencias.py, /tmp/claude-0/s/431089497192/scratchpad/wt/a11/motor10/essencias.py, e o mapa da área em /tmp/claude-0/s/431089497192/scratchpad/wt/a11/motor10/projeto/etapa_variedade/mapas/.
A máquina tem 4 processadores divididos com outras equipes: a prova da área em até 60 s; teste antigo que passa de 2 minutos, em segundo plano, e só os que a área toca (a bateria inteira é do integrador). Nada de laço de espera.
Rascunhos e temporários só numa pasta sua, com o nome da área e da parte, dentro do scratchpad; nunca apague com curinga nem fora dela: a pasta é dividida com outras equipes.
Segredo do jogo só em arquivo com SO_O_MESTRE no nome ou no bloco da área em tabelas_segredo.py (você tem licença de copiar para lá a seção de código do NN_SO_O_MESTRE.md); nunca em comentário, em texto de evento que o jogador lê, nem no relatório.
O DESENHO a cumprir: /tmp/claude-0/s/431089497192/scratchpad/wt/a11/motor10/projeto/etapa_variedade/areas/11_luta.md (e /tmp/claude-0/s/431089497192/scratchpad/wt/a11/motor10/projeto/etapa_variedade/areas/11_SO_O_MESTRE.md, se houver). Mapa: 01_luta.md e 07_mundo.md. Dono de quê: contrato §4, área 11. Módulos e partes: cena.py e tabelas_cena.py: as seis leis (§2), o cenário (§3 inteiro), o objetivo que não é matar (§9), a tela e os comandos (§10, §11), a entrada (§14), provas_cena.py; é o módulo principal da cena | indole.py e tabelas_indole.py: a índole (§5), o motivo e o plano (§6), quem volta (§8), provas_indole.py. E o rival que aprende o jeito de lutar, adiado da área 14. Conserte também, só com o marco se for regra, as falhas antigas CE8 (provas_ceu.py) e LE5, LE8, LE14 (provas_leitura.py): estas já falham na partida | cena_fala.py e tabelas_cena_fala.py (importado e chamado por cena.py): falar no meio da luta (§4), poupar, prender e render, os vivos, a lei do lugar, a palavra (§7), provas_cena_fala.py. ATENÇÃO: as áreas 4 (forja_alta, forja_saga, forja_outros), 5 (armas_*), 6 (vestes*) e 7 (elementos*) estão nesta cópia como RASCUNHO, ainda em conserto por outras equipes: ligue-se a elas só pelas funções e pontos do contrato, não edite os arquivos delas, e se achar defeito nelas, só relate. As áreas 8, 9 e 11 são feitas AO MESMO TEMPO em cópias separadas: chame uma à outra por importação protegida, pelo nome combinado no contrato e nos desenhos. O início da área é o commit atual: o git diff mostra só o que é desta área. As áreas 1,2,3,4,5,6,7,12,13,14,15 JÁ ESTÃO nesta cópia: ligue-se a elas de verdade e não mude as regras delas. Antes de devolver, VARRA a sua parte como o jogador a usaria (os defeitos graves das outras áreas sempre escaparam da prova em memória): confira que nenhum nome chamado não existe; num mundo em pasta temporária, centenas de comandos DE VERDADE sorteados, com gravação e relógio, com o tempo passando além do maior prazo que grava, sem exceção, sem campo recusado, com estado.valida vazio; todo verbo que a tela manda digitar existe; toda recusa e todo erro calam o que o jogador não sabe. Os módulos que não são o principal da área não entram em MODULOS: o principal os importa e chama. Quem precisa de outra área que ainda não existe usa importação protegida e a coisa fica calada até ela chegar. Dois módulos da mesma área nunca penduram a mesma resposta no mesmo ponto. O que o crítico mandou medir primeiro (entra na prova): Sem S['var'], luta igual byte a byte; com ela, a taxa de impasse com beira, estante, porta e ponte no meio da linha não passa a de hoje | Bando com índole e plano, com e sem a resposta certa, em nível baixo e 3 contra 3: até +12 sem resposta, até +4 com ela, nunca abaixo de -6 | Cada coisa do cenário usada por um lado só, 1x1 e 3x3: +3 a +8 pontos; e a fala fecha de 10 a 15% das lutas, nunca mais de 25% ATENÇÃO: o último conserto foi interrompido no meio por uma pausa: comece lendo o git diff da cópia e rodando a prova da área; o que estiver pela metade, termine ou desfaça.
Dois juízes acharam estes problemas:
[
 {
  "grave": false,
  "onde": "/tmp/claude-0/s/431089497192/scratchpad/wt/a11/motor10/provas_leitura.py, le5 e _sem_areas; causa em luta.py _golpe/_decide/_turno, ganchos.py e armas_var.py 25-31 (_mod, _os_tres)",
  "o_que": "A LE5 ficou mais frouxa num ponto: o teto de 1 s só se cobra sem o marco (11 lutas, só a primeira parada), tela que o jogador da etapa nunca vê. Com o marco são 1,51 s em média (90% até 2,06) e a prova passa. O número é dito, não escondido. O resto da caminhada ficou mais duro (marco ligado, zero tela seca por erro). A lentidão não é da área 11: mesma amostra com var=True, commit de partida 1,59 s, cópia 1,52 s; sem o marco 0,54 e 0,46 s. De onde vem (cProfile, 10 paradas): leitura._monta > _bloco > conta > _ensaia > _ate_ele > luta.passo é quase tudo (76 de 84 s perfilados); cada parada ensaia uns 2150 turnos (TL.TURNOS = 2000) e cada turno ficou umas 3 vezes mais caro com os ganchos. Tempo próprio, sem -> com o marco: luta.py 8,1 -> 12,0; ganchos.py 0 -> 5,6; armas_var.py 0 -> 5,1; vestes.py e armas_ess.py 0 -> 2,4 cada; estados_var.py 0 -> 2,1; cena.py 0 -> 0,6. Maior desperdício isolado: armas_var._os_tres refaz importlib.import_module 910 mil vezes em 10 paradas (4,8 s dos 66).",
  "conserto": "(1) armas_var.py (área 5): functools.lru_cache em _mod e _os_tres; medido: 1,51 -> 1,29 s, com as telas idênticas (mesmo md5). (2) Com o marco, TURNOS menor na leitura.conta: com 1000 medi 0,76 s, sem o cache; com o cache, uns 1400 devem ficar abaixo de 1 s (estimado, não medido). Isso muda os números das ordens: repetir as provas de precisão da leitura. (3) Na LE5, cobrar o teto também com var=True, sobre todas as paradas; até lá, a linha deve sair como pendência, e não como passa."
 },
 {
  "grave": false,
  "onde": "/tmp/claude-0/s/431089497192/scratchpad/wt/a11/motor10/leitura.py _cabe e cena.py (linha do lugar)",
  "o_que": "O teto de 2500 bytes vale nas builds da prova, sem cenário. Com o personagem do save, todas as áreas e coisas de cenário, por ato.luta_nova e ato.luta_roda, 7 de 98 telas passaram dele (maior 3484, média 2376). Nas três que abri a leitura está inteira, sem erro engolido: são o registro longo, o quadro e a linha do lugar, com o plano por extenso.",
  "conserto": "Encurtar o plano na linha do lugar depois da primeira vez dita, e pôr na LE5 algumas lutas com `cena` e com a ficha do save."
 },
 {
  "grave": false,
  "onde": "/tmp/claude-0/s/431089497192/scratchpad/wt/a11/motor10/armas_var.py (área 5), visto pela LE14",
  "o_que": "A LE14 falha em 1 de 358 paradas: a tela diz que segue `esticar em guarda 1 se anda`, e a ordem reescrita é recusada com `a mão ainda não sabe: ?`. A ordem velha continua guardada. É da área 5, relatado por quem consertou; a bateria do integrador fica vermelha até lá.",
  "conserto": "Na área 5: a escrita da ordem armada tem de ser aceita de volta pelo mesmo leitor."
 },
 {
  "grave": false,
  "onde": "/tmp/claude-0/s/431089497192/scratchpad/wt/a11/motor10/cena.py _cobra (opção `a` sem prata) e caixa.py responde",
  "o_que": "`pagar 2 de prata (hoje você tem 1)`: quem escolhe recebe `evento \"caixa\" recusado ... efeito [\"pessoa\", \"eu_3\", \"moedas\", \"soma\", -2]`. Nada se perde e o pedido segue aberto, mas o registro cru chega ao jogador. A frase é antiga, da caixa; a área agora a põe ao alcance sempre.",
  "conserto": "Na caixa.responde, dizer só a razão: `você tem 1 de prata e não paga 2`."
 },
 {
  "grave": false,
  "onde": "/tmp/claude-0/s/431089497192/scratchpad/wt/a11/motor10/cena_fala.py dia (linha 1149) e volta (763)",
  "o_que": "O conserto prometido no meio da luta guarda a pessoa, e se ela morre antes do prazo o pedido nasce em nome do morto, e cobra fama. Visto pondo a marca à mão com uma pessoa morta do save.",
  "conserto": "Se `quem` não está vivo, apagar a promessa e dizê-lo numa nota."
 },
 {
  "grave": true,
  "onde": "/tmp/claude-0/s/431089497192/scratchpad/wt/a11/motor10/cena_fala.py, depois (linha 779, a lista `vivos`), com desafeto.py, nasce (ramo `na_mao`)",
  "o_que": "O mesmo corpo é decidido duas vezes, e o morto pede a vida. Luta ganha num povoado, com alguém caído ou rendido e ninguém fugido: desafeto.nasce dá nome a um dos vivos e abre o pedido na caixa (solta / entrego / acabo), mas o lutador dele segue sem `id` e entra também na lista dos presos. Rodado na cópia do save, pela linha de comando e em memória: dois salteadores, os dois rendidos, a tela diz `UM DELES SE RENDEU, e tem nome: Herana Ligeira` e, na linha de baixo, `Ficam vivos 2: Salteador 1, Salteador 2`. `destino mata todos`: `Salteador 1 morre ali mesmo. Salteador 2 morre ali mesmo` (fama 19 -> 16); o pedido de Herana continua aberto, e `c` a mata de novo (16 -> 15). `destino entrega` e depois `b`: fama 19 -> 20 -> 21 com dois corpos e uma captura. `entrega` e depois `a`: ela fica viva e volta. Os preços também não batem: matar pela caixa custa 1, pelos presos 3. Cai na primeira vitória dessas do personagem, e de novo a cada 75 dias. O desenho (7.2) diz: o que virou desafeto continua na caixa.",
  "conserto": "desafeto.nasce roda antes de `luta.depois`: deixar escrito no lutador qual é ele (por exemplo f['com_nome']=pid, com a marca) e tirá-lo da lista em cena_fala.depois; a linha `Ficam vivos` conta os outros, e a fama da entrega é uma só por luta. Prova: luta por ato.luta_nova num povoado, dois rendidos: pessoas a decidir = 2, e cada `destino` x cada letra da caixa soma uma decisão por corpo."
 },
 {
  "grave": true,
  "onde": "/tmp/claude-0/s/431089497192/scratchpad/wt/a11/motor10/viagem.py, acerta (linhas 398, 399 e 404)",
  "o_que": "Na estrada, quem poupa lê que matou. Três salteadores rendidos de chapa; o mesmo resultado diz `Ficam vivos 3: salteador 1 (rendido), salteador 2 (rendido), salteador 3 (rendido)` e, duas linhas abaixo, `3 salteadores morreram: saem do bando da estrada`; noutra, `A bolsa dos salteadores mortos: 32 de prata`. Visto nas 4 vitórias de estrada com vivos que rodei por viagem.ir / atacar / luta. Logo depois `indole.py presos` mostra os três vivos. A frase certa (`ficou no campo: sai`) existe, mas só sai quando a luta acaba em acordo. A conta do bando está certa; o texto é que é falso, no caminho principal de pegar vivo.",
  "conserto": "Com o marco, contar à parte: `N salteadores morreram` só os de estado `morto` (e os caídos que não respiram), e `M ficaram nas suas mãos: saem do bando da estrada`; a bolsa passa a ser `dos salteadores vencidos`. Prova na estrada pela porta de verdade, com 0, alguns e todos vivos."
 },
 {
  "grave": false,
  "onde": "/tmp/claude-0/s/431089497192/scratchpad/wt/a11/motor10/leitura.py, _linha (`c.find('leva ')`)",
  "o_que": "A frase que junta o risco igual corta no meio de `não leva nada`: a tela diz `tira uns 135, não leva o mesmo de cima`, que se lê ao contrário. Visto em 1 de 25 telas e em 4 ordens de uma varredura de 247.",
  "conserto": "Procurar também `não leva nada` e cortar antes do `não`, ou só juntar quando o pedaço não vem depois de `não `."
 },
 {
  "grave": false,
  "onde": "/tmp/claude-0/s/431089497192/scratchpad/wt/a11/motor10/leitura.py (telas acima de 2500) e ato.luta_roda",
  "o_que": "Telas grandes com a ficha do save e cenário: 10 de 162 passam de 2500 (maior 3778, média 2351). Li a maior e a terceira inteiras, e contei as linhas de ordem de outras: dá para entender e escolher. O excesso é registro de até três rodadas, antes do quadro; o PAROU PORQUE, o que eles vão fazer, 3 ordens com conta e a linha `também` saem sempre. O preço: no aperto as ordens caem para 3, e a coisa do cenário vai para `também` só como `mexer vagoneta`, sem dizer que não se sabe o que faz.",
  "conserto": "Aceitável. Se der para melhorar: com mais de uma rodada no registro, resumir as rodadas velhas numa linha por pessoa (golpes, PV), e guardar uma das linhas para a coisa do cenário quando ela rende."
 },
 {
  "grave": false,
  "onde": "/tmp/claude-0/s/431089497192/scratchpad/wt/a11/motor10/cena_fala.py, destino `jura`",
  "o_que": "Falta o artigo: `salteador 1 põe a mão em elmo de malha Incomum e jura`.",
  "conserto": "`põe a mão no elmo de malha Incomum` (ou `na`, pelo gênero da peça)."
 }
]
Confira cada um, conserte pela RAIZ todos os que forem verdade (os graves primeiro; ache os irmãos do mesmo defeito no resto da área), sem afrouxar prova e sem deixar coisa pela metade; não acrescente nada novo. O que não for verdade, diga por quê, com a evidência. Antes de devolver, VARRA a área como o jogador a usaria, porque os defeitos graves desta área sempre escaparam da prova por cena em memória: (1) confira com symtable (ou pyflakes, se houver) que nenhum módulo da área chama nome que não existe; (2) monte um mundo em pasta temporária e sorteie centenas de comandos DE VERDADE (a função comando do módulo, com gravação e relógio), em todos os lugares/casos/quedas/missões, sozinho e acompanhado, com e sem preparo, deixando o tempo passar além do maior prazo que a área grava; nenhuma exceção, nenhum campo recusado, estado.valida vazio, prata constante, nada caro sem aviso num comando ANTERIOR. Ponha uma versão curta dessa varredura na prova da área (a prova inteira em até 60 s de processador).
Rode a prova da área e as antigas tocadas; ponha as regras escritas em dia. Devolva problema por problema: consertado, ou não procede. Se um destes problemas já foi consertado antes e voltou, NÃO repita o mesmo remédio: tente outro caminho, e escreva na devolução uma linha começada por OUTRO CAMINHO: dizendo o que mudou.

COMO DEVOLVER: grave o relatório inteiro em /tmp/claude-0/s/431089497192/scratchpad/rel/a11_conserto_4.md e responda só com até 8 linhas (o que ficou por fazer, se houver, e o resultado das provas).

LEIA também /tmp/claude-0/s/431089497192/scratchpad/LICOES.md (as lições das outras áreas e a regra do gasto; o gasto ali vale por cima da lista LEIA acima).