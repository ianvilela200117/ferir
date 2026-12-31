# Área 11, conserto 2

## Problema por problema
1. (grave) `quero segurar` como botão de vitória: **consertado**. Cumprido, acaba em acordo (impasse, sem dono do campo nem despojo). Desde a 2ª rodada eles forçam a linha, um por vez; perdido, não se retoma. Irmãos do mesmo defeito: `vivo` e `obra` só encerram com vitória se menos da metade deles está de pé; o que a cena impõe (guardar, antes que toque) não se troca; quem corre para o sino e tem o caminho cortado agora briga.
   Medida (100 lutas por casa, S aberta por ato.luta_nova, % de vitória; "imp" = impasse):
   | caso | sem | segurar | passar | vivo | obra | antes que toque |
   |---|---|---|---|---|---|---|
   | aberto 1x1 | 63 | 67 | 0 (imp 55) | 64 | 0 (imp 82) | 86 |
   | aberto 2x3 | 26 | 25 | 0 (imp 24) | 27 | 2 (imp 57) | 34 |
   | aberto 2x5 | 0 | 1 | 0 (imp 2) | 1 | 0 (imp 32) | 1 |
   | aberto 3x3 | 62 | 67 | 0 (imp 58) | 64 | 14 (imp 66) | 73 |
   | corredor 1x1 | 63 | 67 | 0 (imp 55) | 64 | 0 (imp 82) | 86 |
   | corredor 2x3 | 25 | 12 (imp 49) | 0 (imp 26) | 28 | 2 (imp 86) | 28 |
   | corredor 2x5 | 3 | 0 (imp 51) | 0 (imp 1) | 3 | 0 (imp 90) | 3 |
   | corredor 3x3 | 42 | 12 (imp 74) | 0 (imp 53) | 44 | 6 (imp 81) | 48 |
   Os que o jogador escolhe não vencem mais do que a luta de sempre (diferenças dentro do erro, uns 7 pontos). `antes que toque` fica acima dela porque um deles gasta a luta correndo; só o mundo o impõe, com dois ou mais do outro lado (o 1x1 da tabela não acontece), e perdê-lo chama o alarme. `obra` só entra pela cena do Mestre. `guardar` e `tirar` não entraram nesta tabela: `guardar` foi medido antes, com 60 lutas, no campo aberto 1x1 (57 contra 57); `tirar` não foi medido.
2. (grave) ponte acima do teto, só o jogador usa, e a `grade` pulava sete coisas: **consertado**. A ponte pede sempre dois golpes, um por pessoa por rodada; quando cai, um só fica pendurado, e o amigo ao lado o iça. O robô usa ponte, porta, sino, altar e água pela mesma conta. A `grade` mede as 16, dos dois lados, com a política escrita. Ela pegou mais uma: a **beira** (+8 a +13,5). Na rodada em que alguém fica pendurado ainda se segura, e a decisão passa aos outros, como o desenho diz.
   Medida final das que mudaram (150 pares; quem usa / só o lado de lá), em 1x1, 3x3, 1x2, 2x3:
   ponte +5,0/+5,6 · +3,5/+4,7 · +0,5/−0,3 · +5,0/+6,0; beira +5,7/+6,0 · +5,7/+5,3 · +1,0/+1,3 · +0,4/−0,7.
   As outras 13 (100 pares) ficaram entre −2,0 e +8,5 na conta dos dois lados; a mais alta é o vespeiro 3x3 (+8,5; +10,0 só do lado de lá), meio ponto sobre o teto e dentro do erro. Contando só o lado de lá (erro maior, uns 5 pontos), também passam de +8 no 3x3 a roda de velas (+9,0) e a farinha (+9,3).
3. (grave) LE5 e LE8 com 300 lutas: **consertado**, 17 de 17 com 300 lutas. A maior parada tem 2500 bytes, exatamente o limite: não há folga, e texto novo de outra área na tela da luta volta a estourar o LE5. No caminho, uma linha minha do problema 11 derrubava a leitura com o rito de sangue; achado pela própria prova, corrigido, e as 300 lutas refeitas depois.
4. `_quem_volta` sem espera: **consertado**. Quem está pronto entra em `fila.espera_ef`; a cena também. Relógio de verdade, todas as áreas, 180 dias: 5 voltas (mundo 6) e 4 (mundo 12), nada recusado. Repete-se com `provas_indole.py volta 180`; a prova rápida faz 80 dias.
5. Planos do refém e da rendição falsa: **consertado; a causa era outra nos dois**.
   OUTRO CAMINHO: além do remédio pedido (ferir solta o refém; `medir` ou `amarrar` desfaz o truque), o plano do refém nunca começava num bando de três, e por isso a resposta não mudava nada: agora quem o faz é o cabo. O da rendição falsa golpeava no mesmo turno em que se ajoelhava, sem tempo de resposta: agora só na rodada seguinte.
   500 lutas 3x3, nível 8, contra a base, sem -> com a resposta: refém −0,2 -> −0,4; rendição +1,9 -> 0,0 (o truque se cumpre em 67% -> 5%). Nível 2: +0,1 -> +0,3; +1,3 -> −5,8. Tudo abaixo de +4.
   A medida do refém mudou: põe do lado de cá alguém que se protege (sem ele o plano quase não aparece), e a prova só caça quem segura na hora em que segura. O plano quase não pesa na vitória; a resposta em si é provada à parte (IN9).
6. (não bloqueia) vagoneta e farinha: **consertado em parte**. A vagoneta joga 2 casas adiante e o robô a solta se o primeiro corpo é inimigo: +1,7 (1x1), +2,7 (3x3, era +1,0). A farinha cega 2 rodadas: +3,7 em 3x3 (+9,3 só do lado de lá), mas segue fraca em 1x1 (+1,3).
7. Preço dito e cobrado: **consertado** (`_preco`, função única; lei 4 do livro).
8. `prepara` sem palavra e `lugar` dizem matéria, blocos e quanto dura; a linha do `solta` diz o pão antes: **consertado**.
9. Fama por entrega: **consertado**; é uma por captura (prova CF11: quatro entregas, uma fama).
10. Fole na estrada: **consertado**. Na estrada o preso só vai junto; começa num povoado com forja (CF12).
11. Terceira linha mudada de prova (`enxuga`): **declarada** ao lado dela. O cabeçalho diz "(espera o fôlego)".

## A lição do save de verdade
Cópia do save em pasta temporária, com Ferroem (Dia 432) como está, as marcas todas e as áreas todas entradas; tudo por ato.luta_nova, ato.luta_roda e os comandos.
- Como ele está: 3 sorteios de 85 comandos, 24 lutas. A luta abre com a área em todas; as marcas do duelo não atrapalham. A índole não aparece nessas primeiras lutas porque o desenho solta uma novidade por luta.
- Com só os contadores das novidades adiantados: 2 sorteios de 140 comandos, 24 lutas: índole em 24, coisas no chão em 12, plano em 6.
- Nos cinco: nenhuma exceção, nenhum evento engolido, mundo válido depois de cada comando, até o Dia 536. As recusas são as esperadas.
- As marcas do save entraram na prova rápida (CK27).

## Provas
- Área: provas_cena 60/60 (44 s de processador); provas_cena_fala 0 falhas (35 s); provas_indole 0 falhas (40 s). Cada uma cabe em 60 s; as três juntas, não (2 min).
- provas_leitura com 300 lutas: 17/17.
- Antigas: provas_ganchos, provas_luta_cli, provas_ceu e provas_duelo saem com 0. provas_masmorra: 15/15 com 30 rodadas; com as 300 de costume não terminou em 25 minutos (a única mudança da área ali é uma recusa para quem leva preso).
- Varredura no mundo de prova: duas sementes, 316 comandos, 49 lutas, mais 100 dias no fim: 0 falhas. Param no limite de 10 minutos, antes dos 200 comandos pedidos; a terceira semente é a curta (40 comandos), dentro da prova rápida.
- Nomes soltos (symtable): nenhum nos módulos da área.

## Para o integrador
- Provas antigas mudadas, a aceitar: LE14, CE8 e a linha do `enxuga` em `provas_leitura.anda`.
- `leitura.paradas_diz` e `leitura.fechou` mudam texto de tela também sem a marca da variedade (nenhum dado muda).
- Defeito visto na área 5, não tocado: `armas_var.py` 553 e 578 recusam com "a mão ainda não sabe: ?", sem dizer o nome; no save real, `atravessar` fora de `quero passar` cai nessa frase.
