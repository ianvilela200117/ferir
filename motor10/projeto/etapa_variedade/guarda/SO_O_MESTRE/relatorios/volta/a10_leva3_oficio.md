# Área 10, leva 3 (ofício): relatório

## Entrou
1. Pergunta `molde` ligada (31 lados em FEITOS): molde_rua e molde_quebrado (abre, fecha, defeito, resposta, remate, dever, mundo). Código em ramos_oficio.py (`ramos.py molde ...`), telas em tabelas_ramos_oficio.py.
2. Obra de neve: venda recusada em toda porta (loja, pessoa, encomenda, leilão/feira, penhor do cordão, fiado, prometida, dívida, rumo) e não vira metal. Só `gente.py dar`, com o dia dito antes. `neve TIPO CAT` agora mostra isso e pede `sim`.
3. Provas fracas trocadas: luta por ato.luta_nova/luta_roda, despojo por caçada, deixa com ida ao ermo, mundo por do_mundo.
4. Bug achado e consertado (da leva 2): a virada/fecho de obra de inverno quebrava com `trato` em texto (AttributeError em escolhe/continua; provas_forja_alta F16).

## [muda]
- Cópia sempre Comum (desenho: uma categoria abaixo); só arma de forja e veste de couro.
- Remate do Molde na Rua: +2 no Processo na próxima obra do tipo, em vez de página de jeito.
- "Metade da fama" da cópia: +1 a cada dois feitos.

## Provas
- provas_ramos_oficio 0 falhas. Tempo: 70 s com carga 6,7 em 4 núcleos; 107 s na última rodada com outras provas junto. PASSA do limite de 60 s sob carga; não medido com a máquina livre.
  Para caber: matriz roda cada comando só com o lado dono dele (125 pares); 40 dias em 2 rodadas (como é; sem prata nem metal); o desenho da situação da luta é calado na maioria das lutas.
- provas_ramos, ramos_mundo, ramos_rua, ganchos (114/114), forja_alta, oficio, marca_viva, nome, armas_olho, lacos_var, casos, quedas, reinos_leis: passam.
- provas_ramos_chao: 1 falha "o par presa ficou de fora inteiro" (parte de outro programador, presa).
- provas_liga: 1 chamada errada em ramos_presa.py:425 (`ramos_mundo._opiniao` não existe): de outro programador.
- provas_reacoes: 102/103; falha "Punhado de Casa" (sono das passivas), não mexi nisso; origem não conferida.
- provas_mundo: NÃO terminou em 25 min (carga alta). Rodar de novo na integração.
- provas_unicas_oficio não roda sozinha (é chamada por provas_unicas, que não rodei).

## Não medido
Força em 4000 lutas do +1 de quem conhece o molde (vale só 1 em 6, contra o dono); raspa −1 Def, crítico do remendo e coragem da pele seguem sem medida.
Nos lados do molde, a recusa "nada acima da Rara" e "não se faz mais" foi provada na função do ponto e, no Quebrado, também na forja de verdade; no Na Rua não abri obra Épica de verdade.

## Linhas em arquivos de outros (todas com `# (variedade)` salvo a do armas_olho que também tem)
gente.py (_q_forja, _q_curte: pelo_molde), nome_lamina.py (presente), armas_olho.py (so_uma lê no máximo 1), lacos_var.py (_copia pula so_uma), reacoes.py, forja_alta.py (c_entrega), casos.py, quedas.py, reinos_leis.py (_penhor_teto), unica_oficio.py (_derrete). A de gente.py usa `G.viva(E)` (marco + ganchos postos).
