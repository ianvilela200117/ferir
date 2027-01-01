# Área 10 · conserto, volta 3 (cópia wt/j10; sem commit; mundo/ não tocado)

## Os problemas dos dois juízes (todos verdadeiros)
1. **Solto não soltava.** Era assim em quase todos os lados: cada proibição perguntava "é do lado?". Agora pergunta `ramos.fecha` (é do lado E não está solto), na luta e no mundo; o que abre está em `tabelas_ramos.SOLTO` (37 frases, ditas no `sim`). Caso: `solto_()` na curta prova os 37 um a um e os 31 comandos do ato menor soltos.
2. **Raspa (e irmãos) sem caminho.** A tabela FEZ foi refeita num lugar só; `provas_ramos.py caminhos` anda os 37 do zero, sem contador posto à mão: 37 de 37 chamam, 169 s. [muda] trocados os feitos que só quem já era do lado podia fazer. Achado andando: **lançar no osso nunca contava** quando a área dos elementos estava ligada (ela tirava o dado antes da nossa); consertado, e vale também para quem já é da Folha.
3. **"Faltam N" do Temperador.** O caminho impossível saiu; a tela diz `você tem 2 de 3` por caminho.
4. **Bainha: remate igual à Firmada.** [muda] Firmada: um só "seu" por luta. Remate: caído o seu, o próximo é o que ferir, e os outros rolam coragem (24).
5. **Porta: custo calado.** O +2 de quem atira está na tela e na opção.
6. **Dever da Porta/Arraial/Enraizado.** [muda] a mesma guerra chama uma vez; estar no lugar no vencimento cumpre (Porta e Arraial); quem respondeu "não vou" falta.
7. **Ferro Partido sem graça.** [muda] rola para partir da 3ª rodada em diante, 1 em 10 (1 em 8 no remate), uma vez por luta; quem perde puxa a de reserva, uma categoria abaixo. Medido no remate, das lutas que passam da 3ª rodada: 1 em 8 a 9 no 1x1 (no alvo), mas **1 em 9 a 1 em 17 no 2x2, fora do alvo de 1 em 6 a 10 em boa parte das células**. A frequência da Firmada não foi contada na grade. Porquê: com 1 em 6 o lado passava do teto (+6,9 Firmada, +11,8 remate).
8. **Praça, remate.** [muda] duelo de 5 rodadas (era 3), o vencido cai vivo, os companheiros dele rolam coragem. Porquê: uma rodada a mais não se sentia.
9. **Duelo furado por reação e ação combinada.** Barrado na entrada do golpe, no golpe livre, no guarda-costas e na recusa da ação. A prova nova achou que o feitiço de quem está de fora **quebrava a luta** (erro meu desta volta); consertado.
10. **Folha Rasgada no remate.** [muda] o arrancado perde 2 ações no turno seguinte; o mago não é mais empurrado à arma. Mago de dois feitiços e guerreiro, 2000 lutas, Firmada/remate: 20, -0,3/+1,3; 60, -0,8/+0,4; 120, +1,3/+3,5 (erro perto de 1,5).
11. **Fogo, causa errada.** Diz "sem carvão", "sem ninguém" ou os dois; a tela do `sim` diz quanto carvão se tem e quantas noites dá.
12. **Tela da escolha.** Segunda voz, águas uma por linha, inimigo, três faltas. Textos (a) a (e) feitos; "prazo à metade" só na Fila, nas Águas e no Ferro Partido.
13. **Regra escrita** em dia: os cinco 10_*.md.
Também: a lição de quem perdeu o lado não abria a Própria Pele (cobrava 4 blocos e não dava nada); agora abre os 37.

## Força (1x1 e 2x2; níveis 20, 60, 150; couro, malha, placa; 2000 a 3000 lutas; erro de 1,3 a 1,6)
Pior célula, Firmada/remate: Ferro +5,4/+6,4; Praça +4,1/+4,3; Bainha +4,9/+4,9. O +5,4 (60, malha, 1x1) passa 0,4 do teto, dentro do erro. Pior para baixo: Praça 20 couro 2x2, -2,2/-2,2.
Porta, De Um e Arraial não foram remedidos (os números deles não mudaram).

## Provas
provas_ramos curta 54 s, longo 91 s, caminhos 37 de 37: 0 falhas. _rua 49 s, _altar 59 s, _chao 47 s, _mundo 45 s, _oficio 46 s, _presa 33 s: 0 falhas (com outras provas rodando ao lado).
`cadeia`: 27 lados; a primeira passada deu 4 falhas em Arraial e Porta (erro meu: `ramos.py cumpre` passou a recusar os dois). Consertado e os dois refeitos, 0 falhas; os outros 25 não foram repetidos depois disso.
provas_liga 0 erradas; _ganchos 114 de 114; _classes 16 de 16; _magia 17 de 17; _luta_cli 7 de 7; _duelo 18 de 18 (inteira, 300).
Varredura em cópia do save, as 17 áreas ligadas, os 37 lados, Firmada e Plena (remate ou solto): 2.160 + 504 comandos sorteados, 4 dias por lado; 0 exceções, 0 recusas sem "Nada mudou", `valida` sem nada novo.

## O que a prova curta deixou de fazer sempre
Para caber no minuto: 30 lutas do Ferro em vez de 150, 16 dias em vez de 40, e o ferro entregue do começo ao fim. Tudo isso continua em `provas_ramos.py longo` (e o ferro também na `cadeia`). A _rua anda 29 dias em vez de 40 (`longo`: 40; passou com 40 antes do corte).
No modo `caminhos` a prova arruma como Mestre a classe, a mão do ofício, a matéria, a cura, o lugar e o amigo ferido; quando o personagem morre numa luta, ela volta ao ponto de antes e tenta outro dia.
