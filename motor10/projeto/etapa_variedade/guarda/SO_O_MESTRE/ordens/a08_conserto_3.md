Você é o CONSERTADOR. Projeto: o Motor 10, um RPG em Python. A SUA CÓPIA é /tmp/claude-0/s/431089497192/scratchpad/wt/a08/motor10 (uma worktree só desta área). Trabalhe SÓ nela: nunca leia nem escreva código em /home/user/ferir/motor10.
PROIBIDO: escrever em /tmp/claude-0/s/431089497192/scratchpad/wt/a08/motor10/mundo/ ; rodar turno.py, ato.py, viagem.py, fala.py ou outro comando do jogo sobre o save; abrir inteiros mundo/eventos.jsonl ou REGRAS.md; commit, push, trocar de ramo. Mundo de teste: gera.mundo(semente) em memória + etapa_variedade.entra(E, frentes=(...)), ou pasta temporária em MOTOR10_MUNDO dentro do scratchpad.
LEIA: /tmp/claude-0/s/431089497192/scratchpad/wt/a08/motor10/projeto/etapa_variedade/CONTRATO.md inteiro, /tmp/claude-0/s/431089497192/scratchpad/wt/a08/motor10/projeto/etapa_variedade/areas/00_DECISOES_SO_O_MESTRE.md inteiro (as decisões do integrador valem por cima do desenho), /tmp/claude-0/s/431089497192/scratchpad/wt/a08/motor10/projeto/etapa_variedade/PROGRAMAR.md, /tmp/claude-0/s/431089497192/scratchpad/wt/a08/motor10/ganchos.py, /tmp/claude-0/s/431089497192/scratchpad/wt/a08/motor10/tabelas_essencias.py, /tmp/claude-0/s/431089497192/scratchpad/wt/a08/motor10/essencias.py, e o mapa da área em /tmp/claude-0/s/431089497192/scratchpad/wt/a08/motor10/projeto/etapa_variedade/mapas/.
A máquina tem 4 processadores divididos com outras equipes: a prova da área em até 60 s; teste antigo que passa de 2 minutos, em segundo plano, e só os que a área toca (a bateria inteira é do integrador). Nada de laço de espera.
Rascunhos e temporários só numa pasta sua, com o nome da área e da parte, dentro do scratchpad; nunca apague com curinga nem fora dela: a pasta é dividida com outras equipes.
Segredo do jogo só em arquivo com SO_O_MESTRE no nome ou no bloco da área em tabelas_segredo.py (você tem licença de copiar para lá a seção de código do NN_SO_O_MESTRE.md); nunca em comentário, em texto de evento que o jogador lê, nem no relatório.
O DESENHO a cumprir: /tmp/claude-0/s/431089497192/scratchpad/wt/a08/motor10/projeto/etapa_variedade/areas/08_ativas.md (e /tmp/claude-0/s/431089497192/scratchpad/wt/a08/motor10/projeto/etapa_variedade/areas/08_SO_O_MESTRE.md, se houver). Mapa: 06_habilidades.md e 01_luta.md. Dono de quê: contrato §4, área 8. Módulos e partes: ativas.py e tabelas_ativas.py: as regras gerais (§2), LUTAR (§3), o registro das habilidades, as portas e o "?" (§8), criar a sua (§9), a tela e os comandos, a entrada (§14), o robô usando (§10), provas_ativas.py; é o módulo principal e chama o outro | ativas_mundo.py e tabelas_ativas_mundo.py (importado e chamado por ativas.py): FORJAR (§4), COLETAR, VIAJAR e FALAR (§5), as deixas (§6), o que se encadeia, briga e fecha (§7), o mundo usando (§10), provas_ativas_mundo.py. ATENÇÃO: as áreas 4 (forja_alta, forja_saga, forja_outros), 5 (armas_*), 6 (vestes*) e 7 (elementos*) estão nesta cópia como RASCUNHO, ainda em conserto por outras equipes: ligue-se a elas só pelas funções e pontos do contrato, não edite os arquivos delas, e se achar defeito nelas, só relate. As áreas 8, 9 e 11 são feitas AO MESMO TEMPO em cópias separadas: chame uma à outra por importação protegida, pelo nome combinado no contrato e nos desenhos. O início da área é o commit atual: o git diff mostra só o que é desta área. As áreas 1,2,3,4,5,6,7,12,13,14,15 JÁ ESTÃO nesta cópia: ligue-se a elas de verdade e não mude as regras delas. Antes de devolver, VARRA a sua parte como o jogador a usaria (os defeitos graves das outras áreas sempre escaparam da prova em memória): confira que nenhum nome chamado não existe; num mundo em pasta temporária, centenas de comandos DE VERDADE sorteados, com gravação e relógio, com o tempo passando além do maior prazo que grava, sem exceção, sem campo recusado, com estado.valida vazio; todo verbo que a tela manda digitar existe; toda recusa e todo erro calam o que o jogador não sabe. Os módulos que não são o principal da área não entram em MODULOS: o principal os importa e chama. Quem precisa de outra área que ainda não existe usa importação protegida e a coisa fica calada até ela chegar. Dois módulos da mesma área nunca penduram a mesma resposta no mesmo ponto. O que o crítico mandou medir primeiro (entra na prova): A conta de três e o Bater no Dois: quantas chegam ao três, quanto valem com e sem inimigo que se guarda, e se a parada no DOIS aparece sempre sem deixar a luta arrastada. | A força dos pares e do trio da têmpera na cena que lhes serve: nenhum par acima de 15 pontos no Grão-Mestre, a metade que prepara até 3 sozinha, e Deixar o Ferro somado a Cobrar Tudo Junto. | A forja com Ouvir o Ferro e Mudar de Ideia somados ao +8 da 9: a Épica não passa de 45 em 100, e a peça crua dá o mesmo total de efeitos da comum. ATENÇÃO: o último conserto foi interrompido no meio por uma pausa: comece lendo o git diff da cópia e rodando a prova da área; o que estiver pela metade, termine ou desfaça.
Dois juízes acharam estes problemas:
[
 {
  "grave": true,
  "onde": "ativas_mundo.py: p_ficha_gente (laço `for k in ('arma','arma2','escudo','partes')`, ~l. 901-916), p_luta_dano, p_luta_protecao; provas_ativas_mundo.py l. 278 e 280",
  "o_que": "Forjar Contra, Temperar na Luta e o preço da crua (bate e protege 10% menos) nunca agem numa luta de verdade. O gancho 'ficha.gente' recebe o registro do estado.lutador, em que as peças ficam em F['equip']; o código as procura em F['arma'], F['escudo'], F['partes'], que ali não existem. Prova, na cópia do save: espada crua na mão e escudo com resposta à Brasa no braço, estado.lutador e pessoas.ficha saem sem nenhum atv_crua nem atv_contra; por `ato.py luta`, `chamar têmpera em Bandido 1` responde 'não traz peça crua' com a crua na mão. O jogador gasta a página, o bloco e um efeito da peça em Forjar Contra e não recebe nada. A prova passa porque escreve f['atv_crua'] e f['atv_contra'] à mão no lutador.",
  "conserto": "Ler as peças de F['equip'] (arma, arma2, escudo, armaduras, veste) pelo id de cada uma. Dentro da luta w['item'] vira chave local ('p1'), não o id do Livro: p_luta_dano e p_luta_protecao têm de comparar pelo id da peça guardada em S['itens'] (o `bebeu` continua com o id do Livro). Trocar as provas 278/280 por uma luta montada do estado (estado.lutador ou ato.py luta), com a peça vestida."
 },
 {
  "grave": true,
  "onde": "ativas_mundo.py: _c_levanta (~l. 1546-1553); tabelas_ativas_mundo.py: DEIXAS['não'] e TELA['levanta_vai']",
  "o_que": "Levantar e Ir Embora só funciona depois de Pedir para Ouvir Não. A tela diz 'Depois de um não, agradece e sai' e a recusa diz 'só se levanta depois de um \"não\" (ou de um preço que não se aceita)', mas só pede_muito grava a deixa 'não'. Prova, na cópia do save, com `fala.py pede`: depois de um 'não ganha' comum, recusado; depois de um 'ganha COM UM PREÇO', recusado; depois de pede_muito, aceito. Quem aprende só esta habilidade nunca a usa, e a mensagem manda fazer o que ele acabou de fazer.",
  "conserto": "Em _c_levanta, aceitar também o 'não' de hoje que o fala.py já grava (marca.nao[pessoa].dia) e o preço ainda em aberto (a pergunta da mesa com aquela pessoa, ou uma marca gravada no 'fala.depois'), fechando essa pergunta quando ele se levanta. Prova pelo fala.py de verdade, nos dois casos."
 },
 {
  "grave": false,
  "onde": "ativas.py: _bate_dois",
  "o_que": "Bater no Dois sozinho passa do +5 do desenho. Medida minha (800 lutas por caso, outras sementes, erro de uns 2 pontos): sem 55,5%; como está 63,2% (+7,7); sem avisar ninguém 62,4%; sem o alvo aberto 61,8%; sem alvo aberto e sem o dano a mais 61,4%; cobrando 1 ação do turno seguinte 63,0%; só cortando a conta e abrindo o alvo, sem golpe nenhum, 58,2% (+2,7). O excesso é o golpe de graça do autor. É defeito de medida, não grave: só vale contra quem sabe contar e chega ao dois.",
  "conserto": "O golpe do AUTOR sai com metade do dano (os avisados seguem como estão), ou o autor só corta a conta e abre o alvo, e quem bate são os avisados. Cobrar uma ação ou tirar só o dano a mais não basta. A primeira opção eu não medi: medir com duas sementes. A prova da força deve cobrar teto 5 para esta habilidade sozinha, não 15."
 },
 {
  "grave": false,
  "onde": "ativas.py: corda_dois / recolhe_corda; prova da força",
  "o_que": "O consertador tirou da prova 'o companheiro morre menos'. A habilidade cumpre o que a tela promete, que não fala em morrer menos: em 500 lutas dirigidas, no aperto, o Recolher levou os inimigos colados ao companheiro de 514 para 22 e derrubou 30. O valor em vida é quase nulo: companheiro morto 156 contra 150, vitória 247 contra 243. Tirar a cobrança foi honesto quanto à tela, mas nada na prova diz agora que a corda serve para alguma coisa.",
  "conserto": "Pôr no lugar uma prova do que a tela promete (inimigos colados antes e depois do Recolher; companheiro caído fora do alcance). Se quiser que valha a vaga, dar ao recolhido a guarda até o próximo turno dele."
 },
 {
  "grave": false,
  "onde": "ativas_mundo.py: _c_fogos (~l. 1176)",
  "o_que": "A linha dos Dois Fogos manda usar `viagem.py acampar`; o comando é `viagem.py acampa N`. Digitado como está, mostra a ajuda e a noite não passa.",
  "conserto": "Escrever `viagem.py acampa N`."
 },
 {
  "grave": false,
  "onde": "ativas.py: _crava e _devolve; _falta",
  "o_que": "Lido, não medido: contra um corpo que já tem ferro de outro, o ferro não fica e a vez da luta volta, então Deixar o Ferro vira golpe com dano a mais repetível, só pelo fôlego.",
  "conserto": "Recusar a ordem quando o alvo já traz ferro (e['ferro']), dizendo por quê; ou gastar a vez."
 },
 {
  "grave": false,
  "onde": "ativas_mundo.py: _cumpre / _estragos, tipo 'mato'",
  "o_que": "Lido: a Paga do Mato repõe unidades de qualquer veio, sem teto de categoria nem de valor (só o outro caminho tem o teto de metade do valor da peça), e a planta arrancada até o fim não volta, como o desenho pede.",
  "conserto": "Pôr no primeiro caminho o mesmo teto de valor e fazer a planta arrancada voltar com teto 1."
 },
 {
  "grave": false,
  "onde": "ativas_mundo.py: bate_escuta (o veio escolhido)",
  "o_que": "O veio que responde é escolhido sem o jogador. Se cair num fora da estação, ou em planta, Arrancar de Uma Vez recusa e o bloco se perdeu para esse fim (visto na cópia do save).",
  "conserto": "Dar preferência a veio que se possa tirar hoje; sem nenhum, dizer na resposta que não é a estação."
 }
]
Confira cada um, conserte pela RAIZ todos os que forem verdade (os graves primeiro; ache os irmãos do mesmo defeito no resto da área), sem afrouxar prova e sem deixar coisa pela metade; não acrescente nada novo. O que não for verdade, diga por quê, com a evidência. Antes de devolver, VARRA a área como o jogador a usaria, porque os defeitos graves desta área sempre escaparam da prova por cena em memória: (1) confira com symtable (ou pyflakes, se houver) que nenhum módulo da área chama nome que não existe; (2) monte um mundo em pasta temporária e sorteie centenas de comandos DE VERDADE (a função comando do módulo, com gravação e relógio), em todos os lugares/casos/quedas/missões, sozinho e acompanhado, com e sem preparo, deixando o tempo passar além do maior prazo que a área grava; nenhuma exceção, nenhum campo recusado, estado.valida vazio, prata constante, nada caro sem aviso num comando ANTERIOR. Ponha uma versão curta dessa varredura na prova da área (a prova inteira em até 60 s de processador).
Rode a prova da área e as antigas tocadas; ponha as regras escritas em dia. Devolva problema por problema: consertado, ou não procede. Se um destes problemas já foi consertado antes e voltou, NÃO repita o mesmo remédio: tente outro caminho, e escreva na devolução uma linha começada por OUTRO CAMINHO: dizendo o que mudou.

COMO DEVOLVER: grave o relatório inteiro em /tmp/claude-0/s/431089497192/scratchpad/rel/a08_conserto_3.md e responda só com até 8 linhas (o que ficou por fazer, se houver, e o resultado das provas).

LEIA também /tmp/claude-0/s/431089497192/scratchpad/LICOES.md (as lições das outras áreas e a regra do gasto; o gasto ali vale por cima da lista LEIA acima).
NOTA DO INTEGRADOR: terceira volta; feche a área. O gênero dos dois graves é um só: a cadeia inteira nunca foi percorrida. Faça UMA prova nova, a CADEIA: para CADA uma das 40 habilidades, aprender pelo comando, cumprir pelo comando a condição que a tela diz (todas as que ela diz, uma de cada vez), usar pelo comando ou na luta aberta por ato.luta_nova, e conferir no estado gravado e na conta da luta que o efeito prometido na tela aconteceu e que o preço caiu; nada de campo posto à mão. O que a tela promete e a cadeia não entrega: conserte o código, não o texto. Siga as respostas do juiz ao integrador no JSON (Bater no Dois, a exigência tirada da prova, os gestos sem medida). Rode a CADEIA também numa cópia do save.
