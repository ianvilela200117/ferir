ÁREA 9 (passivas), cópia __SCRATCH__/wt/a09/motor10. Sem commit; nada escrito em mundo/. Os 13 problemas procediam (o 8 só em parte) e foram tratados.

1. Consertado. `_valor` não atribui mais o retorno de `na_parte`. Provado com `oficio.valor` e `oficio.forjar` reais, em oficina pior, nos 3 graus.
2. Consertado. O Sono de Estrada lê `p['corpo']`; provado por `ato.passa` (g1: chão igual a cama; g3: chão melhor que cama). Na cama, o custo agora é 1 de sono a menos (antes mexia no cansaço).
3. Consertado. O Deixa Um lê `coleta` e `veios` e devolve ao mesmo campo. A extração de veio chama `veio_tirado` (uma linha nova em materiais_mundo.py). Provado com coleta e com `MM._passo` real, até passar o prazo.
4. Consertado. O tempo é fixado na partida (`parte`, uma linha nova em viagem.ir), antes do primeiro encontro. Provado com `viagem.ir`: 0 bandos em 10 partidas (6 sem o dom) e o feito na 3a viagem. Só o nome do tempo no céu é posto pela prova.
5. Consertado.
 - Numa luta só age um dos jeitos de aguentar.
 - `dor_depois` segura só 2 feridas leves.
 - `ferro_primeiro` deixa o dono no chão.
 - A prova nova, provas_passivas_forca.py, reprova acima de +6 por dom e +10 somados. Com 600 pares: um_por_vez +4.7, mao_matou +2.2, ferro_primeiro +5.5, dor_depois +3.8, cicatriz+voto +6.3 (dois dons), as três juntas +8.8.
 - Ressalva: com 400 pares as três juntas dão +9.8, perto do teto.
6. Consertado. Matar rendido apaga a Mão que Solta, cada outra morte pela mão dele tira 1, e agressor desconhecido não conta. O gancho `vencido` está pendurado, poupar desconta da Mão que Acaba e a tela diz o custo.
7. Consertado. O Cheiro Deles conta por espécie, e o alvo é a mais morta. Provado com espécies misturadas.
8. Procede quanto à prova. O "aperto rende menos" e os valores abaixo de 3 eram artefato dela (mundo exaurido, passos zerados).
 - A prova agora roda 364 dias em 4 sementes, em casa e fora, e passa em 3 a 12 de prata por semana e no aperto. Não mudei valores em passivas_renda.py.
 - Para o integrador: `banco` sozinho dá prejuízo (cerca de -5 a -7 por semana). O trio bigorna+parte+meia em aperto, sem quebras, passa de 12.
9. Consertado. As três perdas da barganha são sorteadas com `sorte_fixa`.
10. Consertado. O travesseiro dá a essência principal e só insinua a segunda. O descanso não corta mais o sonho no primeiro bloco (`para=False`).
11. Consertado. `senta` não marcha mais: a viagem fica parada esperando `acampa` ou `segue`, e a Lei vale até o sol.
12. Consertado. A cobrança de Vontade 24 saiu da tela. `segura()` segue sem quem a chame; quando a área 11 ligar, o texto volta.
13. Consertado.
 - provas_passivas_dons.py, nova, prova cada um dos dons citados pelo caminho real.
 - O travesseiro agora exige sucesso.
 - A varredura prepara o que cada comando pede. Ela aceitou cerca de 70 de 200, contra 23 antes, em 13 verbos e além de um ano. `senta`, `julga` e `mete` quase nunca são aceitos nela.

PROVAS (última rodada)
- provas_passivas.py: tudo passa, 57 a 82 s conforme a carga da máquina.
- provas_passivas_dons.py: tudo passa, 22 a 39 s.
- provas_passivas_renda.py: 0 falhas, 57 s (rodada antes da guarda final em `parte`, que não toca a renda).
- provas_passivas_forca.py: tudo passa, 80 a 129 s. Passa do limite de 60 s, então rodar em segundo plano. Com `400` de argumento levou 80 s.

ANTIGAS TOCADAS
- provas_ganchos: 112 de 112. A GA2 quebrou com o meu gancho de partida e foi consertada: sem ninguém pendurado em `viagem.bloco`, a viagem fica como antes.
- provas_materiais_mundo e provas_terras_veios: sem falha.
- provas_estrada: 23 de 24. A ET22 (`oficio escolhe`) falha igual com os quatro arquivos que mudei (passivas, tabelas_passivas, materiais_mundo, viagem) devolvidos ao original; não é deste conserto, e não investiguei a causa.

Arquivos principais, todos em __SCRATCH__/wt/a09/motor10: passivas.py, tabelas_passivas.py, viagem.py, materiais_mundo.py, provas_passivas*.py, projeto/etapa_variedade/regras/09_passivas.md.