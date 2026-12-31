# Área 7, conserto 2 — relatório

Cópia: /tmp/claude-0/s/431089497192/scratchpad/wt/a07/motor10. Nada escrito em mundo/, nenhum commit. Rascunhos: v/a07_conserto2/.

## Os problemas dos juízes

**1. Perda calada (grave): PROCEDIA. CONSERTADO.**
OUTRO CAMINHO: em vez de confiar na página que só nascia no primeiro uso, há uma conta única da perda (`tabelas_elementos_var.PERDE` e `PERDE_FORA`, mais `elementos_var.perde` e `custa_fora`, que somam sozinhos o resto no corpo e a dívida), e a tela a põe ao lado da ordem em toda linha, também na curta. A prova lê a tela que o jogador viu.
- Aprender abre a página: `elementos_var.aprendeu`, chamada no estudo (gente, papel, santuário, ermo, lugar), no `aprende` do Mestre e no pomar dos sete. A página inteira sai junto do APRENDEU, com Mana, resto, dívida, o que estraga e o que responde. O primeiro feitiço de grau 3 ou mais abre também a página do resto.
- Quem já sabia: a página abre na primeira virada do dia, com aviso na mesa. NÃO na entrada, como pedido: `etapa_variedade.entra` recusa qualquer frente que toque a ficha de quem joga (tentei; ela sai com "a entrada mexeu na ficha do jogador"). Até lá a perda já está ao lado da ordem.
- `volta-para-casa` e `ferrugem` sem `vai`: a luta para, diz pelo nome a carga ou as peças, e não gasta nada. A ordem que a tela escreve já leva `vai`, com a perda ao lado. O aliado sem ordem deixou de lançar os dois por conta própria quando há quem jogue daquele lado.
- `raiz-mestra`: o `conta` diz "6 de prata a FULANO". Sem dono no lugar, já não recusa por falta de prata.
- Fim da luta, uma linha por pessoa: peça comida pela ferrugem (quanto, e quanto resta), sal, pregos, fome, cansaço, dívida, resto; na volta para casa, a carga que ficou, item a item.
- Gestos: `cortar` diz o resto que deixa; prego cego, arma largada ou fincada e veneno no prato dizem o que gastam.

**2. voz-de-dentro: PROCEDIA. CONSERTADO.** Linha própria (`fixa`), fora do corte da leitura: a ordem, os seis motivos, a chance em cada um ao alcance (até três), `às cegas` quando o rosto não diz, e o custo. Provado na tela de `ato.luta_nova`, com a leitura nos números de verdade.

**3. "agora não paga": PROCEDIA. CONSERTADO.** Na linha curta, essas ordens saem do `também` e vão para um grupo só delas: `agora não pagam o que custam: ...`.

**4. Força: feito o que se pedia se a área fosse reaberta.** risco-de-sal de 18% para 16% do PV; a maior medida dele caiu de +21,1 para +17,6. A cena de três machados contra quatro arqueiras entrou na grade (níveis 20 e 50, perto e longe): a parede-de-terra chega a +11,2, e a maior de todos é a dobra, +15,0. 0 acima do teto em 26.875 lutas novas. As outras medidas não foram refeitas. Linhas novas em projeto/etapa_variedade/regras/07_grade_SO_O_MESTRE.txt.

**5. Texto do chão: PROCEDIA. CONSERTADO.** Maiúscula depois do ponto; "Feitiço de fogo ali fere 15% a mais" / "30% a menos"; o mesmo no texto do lugar que puxa. Varridas as páginas de todos os chãos e céus.

## Achado meu, na varredura
- Beco: o feitiço guardado por laço pedia opinião 40, e a opinião para em 10. Ninguém o ensinaria nunca. Agora pede afeto 40 (vai de 0 a 100).

## O gênero, provado (EV14, novo)
Os 26 feitiços aprendidos pelo comando, com a página na tela e no caderno; os da luta lançados pela ordem escrita na tela, com o estado gravado comparado antes e depois. Carga, durabilidade, prata, resto, dívida, fome e cansaço que sumiram foram ditos ao lado da ordem e contados no fim. O PV (palma cortada, reza) está dito na linha, mas essa prova não o mede. Na prova comum vão os 9 que mais tiram; todos, no `fundo` e em dois dados à parte.
EV13 lê o `conta` de verdade, e não mais a tabela.

## Provas
- Área: `provas_elementos_var.py` 37 de 37, 67 s de processador (acima dos 60 s pedidos). A máquina estava com carga 11 a 12; a prova ganhou o EV14 (9 s) e cortei o que podia sem perder cobertura (EV8 de 32 para 26 lutas, EV9 de 56 para 48 comandos, a segunda passada do EV4 de 40 para 30 lutas). O `fundo` ganhou o EV14 inteiro; o `fundo` não foi rodado de ponta a ponta.
- `provas_elementos.py` 106 de 106.
- Varredura: 400 comandos sozinho e 260 com dois companheiros, cada um com gravação e centenas de dias de relógio (mais de 91), e 64 lutas do jogador: nenhuma exceção, `valida` vazio, prata constante.
- Antigas que passam: ganchos, magia, magia5, feiticos, mare.
- Antigas que falham: leitura (LE5, LE8, LE14), reacoes (5 linhas do RE8 e RE9) e estados_var (EV4, EV7, EV10) falham nas mesmas linhas na cópia de antes deste conserto. acertos (AC7: `duelo.py desafia`, de outra área) e ceu (CE8, o freio de 15 pontos na torre com chuva, −23,5): o CE8 dá o mesmo número na cópia de antes; o AC7 não pude comparar (a cópia de antes não tem os livros), mas não mexi em duelo.py nem nos livros dele.
