Você é o CONSERTADOR. Projeto: o Motor 10, um RPG em Python. A SUA CÓPIA é /tmp/claude-0/s/431089497192/scratchpad/wt/a09/motor10 (uma worktree só desta área). Trabalhe SÓ nela: nunca leia nem escreva código em /home/user/ferir/motor10.
PROIBIDO: escrever em /tmp/claude-0/s/431089497192/scratchpad/wt/a09/motor10/mundo/ ; rodar turno.py, ato.py, viagem.py, fala.py ou outro comando do jogo sobre o save; abrir inteiros mundo/eventos.jsonl ou REGRAS.md; commit, push, trocar de ramo. Mundo de teste: gera.mundo(semente) em memória + etapa_variedade.entra(E, frentes=(...)), ou pasta temporária em MOTOR10_MUNDO dentro do scratchpad.
LEIA: /tmp/claude-0/s/431089497192/scratchpad/wt/a09/motor10/projeto/etapa_variedade/CONTRATO.md inteiro, /tmp/claude-0/s/431089497192/scratchpad/wt/a09/motor10/projeto/etapa_variedade/areas/00_DECISOES_SO_O_MESTRE.md inteiro (as decisões do integrador valem por cima do desenho), /tmp/claude-0/s/431089497192/scratchpad/wt/a09/motor10/projeto/etapa_variedade/PROGRAMAR.md, /tmp/claude-0/s/431089497192/scratchpad/wt/a09/motor10/ganchos.py, /tmp/claude-0/s/431089497192/scratchpad/wt/a09/motor10/tabelas_essencias.py, /tmp/claude-0/s/431089497192/scratchpad/wt/a09/motor10/essencias.py, e o mapa da área em /tmp/claude-0/s/431089497192/scratchpad/wt/a09/motor10/projeto/etapa_variedade/mapas/.
A máquina tem 4 processadores divididos com outras equipes: a prova da área em até 60 s; teste antigo que passa de 2 minutos, em segundo plano, e só os que a área toca (a bateria inteira é do integrador). Nada de laço de espera.
Rascunhos e temporários só numa pasta sua, com o nome da área e da parte, dentro do scratchpad; nunca apague com curinga nem fora dela: a pasta é dividida com outras equipes.
Segredo do jogo só em arquivo com SO_O_MESTRE no nome ou no bloco da área em tabelas_segredo.py (você tem licença de copiar para lá a seção de código do NN_SO_O_MESTRE.md); nunca em comentário, em texto de evento que o jogador lê, nem no relatório.
O DESENHO a cumprir: /tmp/claude-0/s/431089497192/scratchpad/wt/a09/motor10/projeto/etapa_variedade/areas/09_passivas.md (e /tmp/claude-0/s/431089497192/scratchpad/wt/a09/motor10/projeto/etapa_variedade/areas/09_SO_O_MESTRE.md, se houver). Mapa: 06_habilidades.md e 08_gente.md. Dono de quê: contrato §4, área 9. Módulos e partes: passivas.py e tabelas_passivas.py: as regras gerais (§2), as 14 que mudam uma regra (§3), as 12 que a vida faz (§4), a vaga própria (§6), a tela (§7), a entrada (§12), provas_passivas.py; é o módulo principal e chama o outro | passivas_renda.py e tabelas_passivas_renda.py (importado e chamado por passivas.py): os 10 combinados (§5 inteiro: portas, semana, braços dados, FICA, VEM, ACHADO, QUEBRA, mexer na alça dos outros), o mundo com a mesma coisa (§9), provas_passivas_renda.py. ATENÇÃO: as áreas 4 (forja_alta, forja_saga, forja_outros), 5 (armas_*), 6 (vestes*) e 7 (elementos*) estão nesta cópia como RASCUNHO, ainda em conserto por outras equipes: ligue-se a elas só pelas funções e pontos do contrato, não edite os arquivos delas, e se achar defeito nelas, só relate. As áreas 8, 9 e 11 são feitas AO MESMO TEMPO em cópias separadas: chame uma à outra por importação protegida, pelo nome combinado no contrato e nos desenhos. O início da área é o commit atual: o git diff mostra só o que é desta área. As áreas 1,2,3,4,5,6,7,12,13,14,15 JÁ ESTÃO nesta cópia: ligue-se a elas de verdade e não mude as regras delas. Antes de devolver, VARRA a sua parte como o jogador a usaria (os defeitos graves das outras áreas sempre escaparam da prova em memória): confira que nenhum nome chamado não existe; num mundo em pasta temporária, centenas de comandos DE VERDADE sorteados, com gravação e relógio, com o tempo passando além do maior prazo que grava, sem exceção, sem campo recusado, com estado.valida vazio; todo verbo que a tela manda digitar existe; toda recusa e todo erro calam o que o jogador não sabe. Os módulos que não são o principal da área não entram em MODULOS: o principal os importa e chama. Quem precisa de outra área que ainda não existe usa importação protegida e a coisa fica calada até ela chegar. Dois módulos da mesma área nunca penduram a mesma resposta no mesmo ponto. O que o crítico mandou medir primeiro (entra na prova): A vaga: sem o marco, a conta igual à de hoje nas quatro cópias, também depois de carregar um mundo com ele; com o marco, todo registro do save continua cabendo. | Um ano, 20 sementes, três combinados: número de sinais e de quebras por mão, líquido de 3 a 12 de prata por semana e a prata do mundo sem mudar. | Força em `luta.duelos(var=True)`: `um_por_vez` contra três, `ferro_primeiro` com a peça, `mao_matou` g2 e todas juntas até +10; sem `S['var']`, as mesmas lutas dado por dado. ATENÇÃO: o último conserto foi interrompido no meio por uma pausa: comece lendo o git diff da cópia e rodando a prova da área; o que estiver pela metade, termine ou desfaça.
Dois juízes acharam estes problemas:
[
 {
  "grave": true,
  "onde": "passivas.py:livre (testa marca.duelo); passivas._mesmo_passo; passivas_renda._livre, _aqui, _semana",
  "o_que": "A área fica trancada para sempre depois dos primeiros dias. livre() trata marca.duelo como 'duelo aberto', mas essa marca é o calendário permanente de duelo.py ({prox, seguidas, quem...}) e nunca sai. Medido em mundo novo: no Dia 1 `repara` e `troca` funcionam; no Dia 3, com marca.duelo={'prox': 13}, os dois respondem 'agora não: há luta, viagem, caça, descida ou duelo aberto', sem nada aberto. O mesmo teste guarda aprende, copia, pendura, troca, fia, travesseiro, repara e julga, e as saídas a e b de banco, bigorna, cadeira, fogo e corvo ('isso se faz lá', dito a quem está lá). Na semana, `if _livre` dá falso: nenhum sinal, nenhuma quebra e nenhuma mão de fora acontecem. Em 200 dias pelo ato.passa, com até 4 combinados na mão justa e sem zelo, nenhum sinal apareceu nos combinados. A ficha eu_3 do save já tem marca.duelo: ele entraria trancado. As provas passam porque apagam a marca antes (provas_passivas.py:145 e 188, provas_passivas_dons.py:42) ou chamam a virada da renda sem a do duelo.",
  "conserto": "Tirar 'duelo' de livre() (a luta de duelo já é vista por estado.luta_aberta) e, se for preciso, olhar só o que está mesmo aberto. Tirar das provas o pop de 'duelo'. Prova nova: mundo novo, 60 dias por ato.passa, os oito comandos ainda aceitos e sinais e quebras acontecendo pela virada inteira. Medir de novo a tabela do ano, que nunca rodou no jogo."
 },
 {
  "grave": true,
  "onde": "passivas_renda.py:_r_banco (c.guarda) com contrato.py:_entrega",
  "o_que": "O Banco do Aprendiz nunca rende com o dono em casa. Ele só tira metal de marca.oficina_guarda, e contrato._entrega passa essa guarda para a carga do dono em toda virada em que ele está na vila da oficina. Não há comando que deposite metal: só o mineiro de contrato enche a guarda, e só com o dono fora. Medido: 200 de metal na carga, aprendiz com fogo e malho, 6 semanas: 18 de prata pagos, 0 peças, e toda semana 'varre: falta metal na oficina', que ainda dobra a chance de sinal. A prova da renda põe 400 na guarda e não roda a virada do contrato: os 5,9 de prata por semana medidos não existem no jogo.",
  "conserto": "Tirar o metal da guarda e, faltando, da carga dele quando está na vila da oficina (como o zelo e _comida já fazem), dizendo na oferta que sai dali. Para as semanas fora, dar um modo de deixar metal na oficina que o _entrega não desfaça. Fazer passo_dias da prova rodar a virada inteira (ato.passa) e conferir que nasce peça."
 },
 {
  "grave": true,
  "onde": "passivas_renda.py:virada (as duas chamadas de _sai) e _nota da quebra",
  "o_que": "O fim da quebra pela letra da caixa ou pelo silêncio não é contado. _sai devolve a frase (quem morreu, o que ardeu, quanto pagou, o que foi levado) e a virada a joga fora: não vai às notas dele, nem às do turno, nem à MESA. Medido, com turno.py abre: meia pela letra b tirou 20 de prata, o homem morreu, a picareta ficou com ele, e nada liga uma coisa à outra; meia por silêncio matou o homem e a MESA do dia seguinte não diz nada; pe_fogo por silêncio queimou 4 peças soltas (0/30) e só se diz que a oficina se perdeu; banco c: o aprendiz levou uma peça da guarda e nada se diz; ouvido b tirou 22 de prata calado. E no dia em que já acabou a MESA ainda mostra 'a galeria veio abaixo... `passivas.py acaba meia a|b|c`'.",
  "conserto": "Guardar o retorno de _sai em R['notas'] (na renda já gravada depois da saída) e em E['turno']['notas'], com peso alto em candidatas, e apagar a nota velha da quebra quando ela se fecha. Prova: as 30 saídas pela letra e as 10 pelo silêncio, e a tela diz a pessoa, a peça e a prata perdidas."
 },
 {
  "grave": false,
  "onde": "passivas_renda.py:_nota, candidatas, ver; passivas.mesa",
  "o_que": "Várias notas do mesmo dia (banco, ouvido, corvo, cadeira, meia caem na mesma virada) disputam uma linha só da MESA, e `ver` não mostra as notas: as outras se perdem sem leitura. Visto: duas notas no Dia 169 e duas no Dia 176.",
  "conserto": "Mostrar em `ver` as notas dos últimos 7 dias, e na MESA dizer que há mais."
 },
 {
  "grave": false,
  "onde": "tabelas_passivas_renda.QUEBRA['meia'] e _sai",
  "o_que": "A saída b diz '5 de prata cada' mas contrata sozinha até 4 braços (20 de prata), sem dizer quantos nem a chance (15% cada, 48% com quatro). A c com ele no lugar é morte certa, e não se diz.",
  "conserto": "Dizer na pergunta: até 4 braços, 5 cada, 15 em 100 por braço; e que a c deixa o homem lá."
 },
 {
  "grave": false,
  "onde": "passivas_renda.py:heranca",
  "o_que": "O herdeiro recebe todos os combinados sem conferir vaga. Medido: nível 5, 2 golpes e 5 combinados: 'já guarda 5 (cabem 4)'.",
  "conserto": "Chamar arvore.cabe a cada combinado herdado e deixar de fora o que não couber, dizendo qual."
 },
 {
  "grave": false,
  "onde": "tabelas_passivas_renda.RENDE['cadeira']",
  "o_que": "A oferta cobra um preço que não existe: 'quem o procura o acha, o desafeto também'. Nenhuma linha fora da área lê a cadeira (busca por passivas nos módulos: só alquimia, magia_mundo, masmorra, materiais_mundo, vestes e viagem). Por leitura.",
  "conserto": "Ligar isso à busca do desafeto ou tirar a frase da oferta."
 },
 {
  "grave": false,
  "onde": "passivas.py:_missao (palavra_vale)",
  "o_que": "A Palavra que Vale só conta missão (missao.fim). A tabela promete 'prazo cumprido' e passado de 'encomendas e missões entregues': encomenda entregue e fiado pago no prazo não contam. Por leitura.",
  "conserto": "Contar a encomenda entregue no prazo e o fiado pago, ou corrigir a tabela e a regra."
 },
 {
  "grave": false,
  "onde": "passivas_renda.py:_vem ('fome')",
  "o_que": "Na cadeira, quem pede pão leva 1 de comida da carga sem que o jogador escolha: 'pede pão, e leva'.",
  "conserto": "Dar a escolha, ou dizer isso na oferta da cadeira."
 }
]
Confira cada um, conserte pela RAIZ todos os que forem verdade (os graves primeiro; ache os irmãos do mesmo defeito no resto da área), sem afrouxar prova e sem deixar coisa pela metade; não acrescente nada novo. O que não for verdade, diga por quê, com a evidência. Antes de devolver, VARRA a área como o jogador a usaria, porque os defeitos graves desta área sempre escaparam da prova por cena em memória: (1) confira com symtable (ou pyflakes, se houver) que nenhum módulo da área chama nome que não existe; (2) monte um mundo em pasta temporária e sorteie centenas de comandos DE VERDADE (a função comando do módulo, com gravação e relógio), em todos os lugares/casos/quedas/missões, sozinho e acompanhado, com e sem preparo, deixando o tempo passar além do maior prazo que a área grava; nenhuma exceção, nenhum campo recusado, estado.valida vazio, prata constante, nada caro sem aviso num comando ANTERIOR. Ponha uma versão curta dessa varredura na prova da área (a prova inteira em até 60 s de processador).
Rode a prova da área e as antigas tocadas; ponha as regras escritas em dia. Devolva problema por problema: consertado, ou não procede. Se um destes problemas já foi consertado antes e voltou, NÃO repita o mesmo remédio: tente outro caminho, e escreva na devolução uma linha começada por OUTRO CAMINHO: dizendo o que mudou.

COMO DEVOLVER: grave o relatório inteiro em /tmp/claude-0/s/431089497192/scratchpad/rel/a09_conserto_2.md e responda só com até 8 linhas (o que ficou por fazer, se houver, e o resultado das provas).

LEIA também /tmp/claude-0/s/431089497192/scratchpad/LICOES.md (as lições das outras áreas e a regra do gasto; o gasto ali vale por cima da lista LEIA acima).
NOTA DO INTEGRADOR: a nota 4,0 veio de provar em mundo limpo. Feche o GÊNERO: (a) para cada uma das passivas da área, uma linha de matriz provada numa cópia do save de verdade, com o personagem como ele está: o comando aceita? rende o que a tela promete em 60 dias? o sinal nasce? a quebra acontece e é contada? (b) toda condição de recusa da área: leia quem escreve e quem apaga cada marca; (c) toda frase de virada chega à saída. Preço pago sem retorno é defeito.
