Você é o CONSERTADOR. Projeto: o Motor 10, um RPG em Python. A SUA CÓPIA é __SCRATCH__/wt/a11/motor10 (uma worktree só desta área). Trabalhe SÓ nela: nunca leia nem escreva código em /home/user/ferir/motor10.
PROIBIDO: escrever em __SCRATCH__/wt/a11/motor10/mundo/ ; rodar turno.py, ato.py, viagem.py, fala.py ou outro comando do jogo sobre o save; abrir inteiros mundo/eventos.jsonl ou REGRAS.md; commit, push, trocar de ramo. Mundo de teste: gera.mundo(semente) em memória + etapa_variedade.entra(E, frentes=(...)), ou pasta temporária em MOTOR10_MUNDO dentro do scratchpad.
LEIA: __SCRATCH__/wt/a11/motor10/projeto/etapa_variedade/CONTRATO.md inteiro, __SCRATCH__/wt/a11/motor10/projeto/etapa_variedade/areas/00_DECISOES_SO_O_MESTRE.md inteiro (as decisões do integrador valem por cima do desenho), __SCRATCH__/wt/a11/motor10/projeto/etapa_variedade/PROGRAMAR.md, __SCRATCH__/wt/a11/motor10/ganchos.py, __SCRATCH__/wt/a11/motor10/tabelas_essencias.py, __SCRATCH__/wt/a11/motor10/essencias.py, e o mapa da área em __SCRATCH__/wt/a11/motor10/projeto/etapa_variedade/mapas/.
A máquina tem 4 processadores divididos com outras equipes: a prova da área em até 60 s; teste antigo que passa de 2 minutos, em segundo plano, e só os que a área toca (a bateria inteira é do integrador). Nada de laço de espera.
Rascunhos e temporários só numa pasta sua, com o nome da área e da parte, dentro do scratchpad; nunca apague com curinga nem fora dela: a pasta é dividida com outras equipes.
Segredo do jogo só em arquivo com SO_O_MESTRE no nome ou no bloco da área em tabelas_segredo.py (você tem licença de copiar para lá a seção de código do NN_SO_O_MESTRE.md); nunca em comentário, em texto de evento que o jogador lê, nem no relatório.
O DESENHO a cumprir: __SCRATCH__/wt/a11/motor10/projeto/etapa_variedade/areas/11_luta.md (e __SCRATCH__/wt/a11/motor10/projeto/etapa_variedade/areas/11_SO_O_MESTRE.md, se houver). Mapa: 01_luta.md e 07_mundo.md. Dono de quê: contrato §4, área 11. Módulos e partes: cena.py e tabelas_cena.py: as seis leis (§2), o cenário (§3 inteiro), o objetivo que não é matar (§9), a tela e os comandos (§10, §11), a entrada (§14), provas_cena.py; é o módulo principal da cena | indole.py e tabelas_indole.py: a índole (§5), o motivo e o plano (§6), quem volta (§8), provas_indole.py. E o rival que aprende o jeito de lutar, adiado da área 14. Conserte também, só com o marco se for regra, as falhas antigas CE8 (provas_ceu.py) e LE5, LE8, LE14 (provas_leitura.py): estas já falham na partida | cena_fala.py e tabelas_cena_fala.py (importado e chamado por cena.py): falar no meio da luta (§4), poupar, prender e render, os vivos, a lei do lugar, a palavra (§7), provas_cena_fala.py. ATENÇÃO: as áreas 4 (forja_alta, forja_saga, forja_outros), 5 (armas_*), 6 (vestes*) e 7 (elementos*) estão nesta cópia como RASCUNHO, ainda em conserto por outras equipes: ligue-se a elas só pelas funções e pontos do contrato, não edite os arquivos delas, e se achar defeito nelas, só relate. As áreas 8, 9 e 11 são feitas AO MESMO TEMPO em cópias separadas: chame uma à outra por importação protegida, pelo nome combinado no contrato e nos desenhos. O início da área é o commit atual: o git diff mostra só o que é desta área. As áreas 1,2,3,4,5,6,7,12,13,14,15 JÁ ESTÃO nesta cópia: ligue-se a elas de verdade e não mude as regras delas. Antes de devolver, VARRA a sua parte como o jogador a usaria (os defeitos graves das outras áreas sempre escaparam da prova em memória): confira que nenhum nome chamado não existe; num mundo em pasta temporária, centenas de comandos DE VERDADE sorteados, com gravação e relógio, com o tempo passando além do maior prazo que grava, sem exceção, sem campo recusado, com estado.valida vazio; todo verbo que a tela manda digitar existe; toda recusa e todo erro calam o que o jogador não sabe. Os módulos que não são o principal da área não entram em MODULOS: o principal os importa e chama. Quem precisa de outra área que ainda não existe usa importação protegida e a coisa fica calada até ela chegar. Dois módulos da mesma área nunca penduram a mesma resposta no mesmo ponto. O que o crítico mandou medir primeiro (entra na prova): Sem S['var'], luta igual byte a byte; com ela, a taxa de impasse com beira, estante, porta e ponte no meio da linha não passa a de hoje | Bando com índole e plano, com e sem a resposta certa, em nível baixo e 3 contra 3: até +12 sem resposta, até +4 com ela, nunca abaixo de -6 | Cada coisa do cenário usada por um lado só, 1x1 e 3x3: +3 a +8 pontos; e a fala fecha de 10 a 15% das lutas, nunca mais de 25% ATENÇÃO: o último conserto foi interrompido no meio por uma pausa: comece lendo o git diff da cópia e rodando a prova da área; o que estiver pela metade, termine ou desfaça.
Dois juízes acharam estes problemas:
[
 {
  "grave": true,
  "onde": "__SCRATCH__/wt/a11/motor10/cena.py, _objetivo('segurar') e _cabe; tabelas_cena.py OBJ['segurar']",
  "o_que": "`quero segurar` é um botão de vitória de graça. Escolhe-se antes da 1a rodada sem custo, perder o objetivo não tira nada, e 6 rodadas dão S['fim']='A' com os inimigos de pé (o robô nunca tenta passar da linha). Medido, vitórias do lado do jogador, sem -> com o objetivo: corredor de largura 1 (50 lutas, nível 12) 2x3 16% -> 88%, 2x5 2% -> 82%, 2x2 contra nível 30 40% -> 96%; chão aberto (60 lutas) 1x3 7% -> 32%, 3x5 48% -> 80%, 2x4 22% -> 42%. Pelo caminho real (ato.luta_nova/luta_roda, 2 contra 4, corredor): em 4 de 5 lutas a casa fica com o campo com 1 a 3 salteadores de pé. A tela o oferece onde há largura, porta ou ponte e alguma coisa no chão (degrau 4+): 240 das 433 salas de masmorra geradas em 3 mundos têm largura 1 ou 2, e 20 das 72 estradas têm ponte. Nenhuma prova mede a força: CN10 só confere que acaba.",
  "conserto": "Ou o fim cumprido vira acordo (`impasse`: ninguém fica com o campo nem com o despojo), ou os deles passam a forçar a linha e a vitória só vale se restar menos da metade de pé; e perder tem de custar algo. Pôr teto medido na prova: corredor e aberto, em menor número, no máximo +8 a +12 pontos sobre `vencer`."
 },
 {
  "grave": true,
  "onde": "__SCRATCH__/wt/a11/motor10/cena.py, _corta_ponte, _longe e usa_robo; provas_cena.py grade()",
  "o_que": "A ponte passa muito do teto aprovado (+3 a +8 por coisa) e só o jogador a usa. Medida (120 lutas por célula; o lado do jogador a corta quando só há inimigo em cima, com a Lei do Olho): 1x1, ponte na casa 1, 50% -> 73%; 1x2, 8% -> 50% (empate por `longe` vale meio); 2x3, 7% -> 31%, e na casa 3, 7% -> 42%. Quem cai sai da luta de vez, e a ponte caída separa os lados e encerra sem perda. O robô nunca corta ponte, nunca tranca porta e nunca usa sino nem altar por escolha (_ganho devolve 0; ponte e porta são puladas em usa_robo). A `grade` pula porta, ponte, beira, lamaçal, água, sino e altar: 7 das 16 coisas nunca foram medidas, embora o crítico tenha pedido cada uma.",
  "conserto": "Na ponte: o pego fica pendurado (como na beira) em vez de sair na hora, ou no máximo um cai; quem ainda não agiu sai; o corte pede 2 ações sempre. Ensinar o robô a cortar a ponte e a trancar a porta quando rende. Pôr as 7 coisas na `grade`, com uma política de uso escrita, e o teto na prova."
 },
 {
  "grave": true,
  "onde": "__SCRATCH__/wt/a11/motor10/provas_leitura.py (LE5, LE8); leitura.py fechou/abriu",
  "o_que": "Duas das falhas antigas que a área tinha de consertar continuam vermelhas no tamanho de praxe. Rodei `python3 provas_leitura.py` (300): 15 de 17; falham LE5 (a maior parada tem 2718 bytes, o teto é 2500) e LE8 (luta 242: a parada diz 'goblin 1 foi ao chão: a guarda está ABERTA' e o goblin já está caído, PV -2). O relatório diz que as quatro passam, com N=100: a amostra menor não chega à luta 242. A LE8 falha igual ao código de partida porque `fechou` só age com S['var'], e a prova joga sem ele.",
  "conserto": "LE5: achar a parada de 2718 bytes e fazer `_cabe` contar o que a estoura. LE8: a frase falsa é texto, não regra. Ou `fechou` tira o aviso também sem o marco (com o aceite do integrador, provando que a luta não muda), ou a prova ganha a mesma medida com var=True ao lado e a exceção velha fica escrita. Rodar sempre com 300."
 },
 {
  "grave": false,
  "onde": "__SCRATCH__/wt/a11/motor10/indole.py, _quem_volta (linha do fila.vez)",
  "o_que": "Quem volta quase nunca volta no mundo inteiro. `_quem_volta` pergunta `fila.vez` e nunca chama `fila.espera_ef`; as outras áreas ficam na espera e passam sempre na frente. Com o mundo todo ligado e gente no rol desde o dia 1: em 101 dias uma volta só (semente 6) e nenhuma (semente 12), e a vez foi negada em todos os dias conferidos. Rodando só as viradas da área, saem 7 em 364 dias. A IN7 usa só a virada da área e por isso não vê.",
  "conserto": "Quando há alguém pronto e a vez não veio, gravar `fila.espera_ef(E, 'indole')` (como faz a cena). Prova com o relógio de verdade e todas as áreas: ao menos 3 voltas em 180 dias."
 },
 {
  "grave": false,
  "onde": "__SCRATCH__/wt/a11/motor10/tabelas_indole.py / indole.py, planos `ferro_pescoco` e `trapo`; provas_indole.py",
  "o_que": "Medida minha com 500 lutas 3x3, nível 8 (base 49,4), sem -> com a resposta: ferro_pescoco +6,5 -> +7,6; trapo +6,3 -> +7,0; roda +8,5 -> +4,3; tempo +5,5 -> +1,9. Sem resposta, tudo cabe em +12. Com ela, roda e tempo estão na meta (os +6,5/+7,5 do relatório eram ruído); em ferro_pescoco e trapo a resposta não tira nada, e isso é defeito pequeno, não margem: a resposta escrita não funciona, ou a prova não a joga. Abaixo de -6 (conta_certa, levar, cansar, segundo, entre -7 e -10, com 200 lutas) é margem da medida, menos o arrastado, que é o prêmio declarado.",
  "conserto": "ferro_pescoco: qualquer dano em quem segura o refém solta o refém e quebra o plano. trapo: amarrar ou medir quem se ajoelha quebra o plano, e a prova joga essa resposta. Remedir só estes dois com 500 lutas."
 },
 {
  "grave": false,
  "onde": "__SCRATCH__/wt/a11/motor10/tabelas_cena.py (vagoneta, farinha, vespeiro, fole)",
  "o_que": "Coisas abaixo de +3 (números do relatório, 400 lutas; não remedi): 2,8 (vespeiro 1x1), 2,5 (fole 3x3) e 2,2 (vagoneta 1x1) estão dentro do erro da medida (uns 2,5 pontos): margem. A vagoneta 3x3 (+1,0) e a farinha 1x1 (+1,2) são fracas de verdade; a vagoneta também por ser usada em só 16 a 24% das lutas.",
  "conserto": "Não bloqueia. Vagoneta: o empurrão de 2 casas do desenho no primeiro pego, ou o robô soltá-la também quando pega um só. Farinha: 2 rodadas de cegueira em quem já agiu."
 },
 {
  "grave": false,
  "onde": "__SCRATCH__/wt/a11/motor10/cena.py, _opcoes (o preço) e regras/11_luta.md, lei (4)",
  "o_que": "O preço dito não é o cobrado: a tela diz '1 ação' para braseiro, roda, estante e as outras, mas `_faz_cena` devolve o golpe (f['_livre']); o jogador nunca fica sabendo que mexer não custa o golpe. O livro diz as duas coisas: 'Mexer custa a ação e 1 de fôlego' e, logo abaixo, 'não custa o golpe'. O esteio diz '2 ação' também a quem o derruba em uma.",
  "conserto": "Preço por função única: '1 de fôlego; ainda golpeia' nas ofensivas, `_precisa(S, f, c)` em ponte e esteio. Corrigir a lei (4)."
 },
 {
  "grave": false,
  "onde": "__SCRATCH__/wt/a11/motor10/cena.py, _c_prepara",
  "o_que": "Perda calada: `cena.py prepara porta` gasta 3 de metal e 2 blocos, `lustre` 1 corda, `farinha` 1 carvão ou 2 de comida, e nenhum comando nem o livro diz o preço antes (o uso só lista os nomes; o preço só aparece a quem não tem a matéria). Também `destino solta`, em bando com fome, tira 1 de comida por pessoa sem ter dito.",
  "conserto": "`cena.py prepara` sem palavra e `cena.py lugar` listam cada armação com matéria, blocos e prazo. Na linha do `solta`, dizer o pão quando o motivo for fome."
 },
 {
  "grave": false,
  "onde": "__SCRATCH__/wt/a11/motor10/cena_fala.py, chega() e destino('entrega')",
  "o_que": "Entregar aos poucos paga mais: em Belogar a fama é +1 por entrega, não por preso. Rodado: 4 presos no povoado, entregues um a um: fama 0 -> 4; num grupo que leva os quatro de uma vez, +1.",
  "conserto": "Um +1 por captura: guardar no registro que a fama já saiu."
 },
 {
  "grave": false,
  "onde": "__SCRATCH__/wt/a11/motor10/cena_fala.py, _cabe_destino e destino('fole')",
  "o_que": "Presença: em viagem, na estrada, `destino fole` é oferecido e aceito na hora, e o preso vira ajudante da forja no mesmo instante (rodado com marca.viagem posta: grava fole/eu e a ajuda). O código não pergunta se há forja nem se o personagem está em casa.",
  "conserto": "Só oferecer com o personagem no povoado onde ele forja; na estrada, dizer que é preciso levá-lo antes."
 },
 {
  "grave": false,
  "onde": "__SCRATCH__/wt/a11/motor10/provas_leitura.py (anda, LE14) e provas_ceu.py (CE8)",
  "o_que": "Julgamento das provas mudadas. LE14: a velha media 'a ordem que a tela diz que segue pode ser reescrita agora e dá a mesma'. A nova mede isso (só tolera recusa por fôlego) e confere a identidade com o fôlego cheio e o alvo caído sem nome: é justa, e LE14 passa com 300. CE8: o teto de 15 pontos é o mesmo e a célula que estoura se remede com 800 e folga menor: é justa; não conferi o resultado, a corrida não chegou à CE8. Falta declarar uma terceira mudança: `anda` agora passa o registro por leitura.enxuga antes de contar os bytes. Também é justa (ato.py:464 faz o mesmo na tela de verdade), mas mexe na medida da LE5 e não está no relatório.",
  "conserto": "O integrador pode aceitar as três. Escrever ao lado da linha do enxuga por que ela entrou. Na tela, ao dizer que segue uma ordem sem fôlego, acrescentar '(espera o fôlego)'."
 }
]
Confira cada um, conserte pela RAIZ todos os que forem verdade (os graves primeiro; ache os irmãos do mesmo defeito no resto da área), sem afrouxar prova e sem deixar coisa pela metade; não acrescente nada novo. O que não for verdade, diga por quê, com a evidência. Antes de devolver, VARRA a área como o jogador a usaria, porque os defeitos graves desta área sempre escaparam da prova por cena em memória: (1) confira com symtable (ou pyflakes, se houver) que nenhum módulo da área chama nome que não existe; (2) monte um mundo em pasta temporária e sorteie centenas de comandos DE VERDADE (a função comando do módulo, com gravação e relógio), em todos os lugares/casos/quedas/missões, sozinho e acompanhado, com e sem preparo, deixando o tempo passar além do maior prazo que a área grava; nenhuma exceção, nenhum campo recusado, estado.valida vazio, prata constante, nada caro sem aviso num comando ANTERIOR. Ponha uma versão curta dessa varredura na prova da área (a prova inteira em até 60 s de processador).
Rode a prova da área e as antigas tocadas; ponha as regras escritas em dia. Devolva problema por problema: consertado, ou não procede. Se um destes problemas já foi consertado antes e voltou, NÃO repita o mesmo remédio: tente outro caminho, e escreva na devolução uma linha começada por OUTRO CAMINHO: dizendo o que mudou.

COMO DEVOLVER: grave o relatório inteiro em __SCRATCH__/rel/a11_conserto_2.md e responda só com até 8 linhas (o que ficou por fazer, se houver, e o resultado das provas).

LEIA também __SCRATCH__/LICOES.md (as lições das outras áreas e a regra do gasto; o gasto ali vale por cima da lista LEIA acima).
NOTA DO INTEGRADOR: feche o GÊNERO. (a) TODO objetivo de luta: medir a vitória com e sem ele, em 1x1, 2x3, 2x5 e 3x3, no aberto e no corredor, pela porta (ato.luta_nova): nenhum dá vitória que a força não daria sem pagar por isso, e perder o objetivo custa o que o desenho diz; (b) a grade passa pelas 16 coisas do cenário e pelos dois lados: o que o jogador pode fazer, o inimigo também pode, e nada passa do teto; (c) LE5 e LE8 com as 300 lutas de praxe, passando (eram falhas antigas do motor; o desenho desta área manda fechá-las se estiverem nela; se a causa for de fora, prove com a cópia de antes e conserte mesmo assim se for pequeno); (d) os defeitos de força que o juiz chamou de defeito. Não invente regra: ajuste dentro do desenho e das regras.
