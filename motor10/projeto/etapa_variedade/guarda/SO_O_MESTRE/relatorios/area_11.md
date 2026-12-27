TESTADOR DA ÁREA 11. Cópia: __SCRATCH__/wt/a11/motor10. Sem commit, e nada escrito em mundo/.

RESULTADO: os defeitos de uso listados abaixo foram consertados. A meta de força das coisas de cenário e parte das metas da índole NÃO foram atingidas; a área não está pronta nesse ponto.

PROVAS RODADAS
- provas_cena.py 41/41 (48 s), com os casos novos CK1-CK13. Rodam sozinhos com `provas_cena.py consertos` (14 linhas).
- provas_cena_fala.py 0 falhas (14 s); `medida 150` 0 falhas (99 s).
- provas_indole.py 0 falhas (46 s).
- Antigas: provas_ganchos 112/112, provas_ceu 16/16, provas_luta_cli 7/7, provas_leitura le5/le8/le14 3/3. O resto da bateria fica com o integrador.
- Jogo aleatório em mundo temporário: cerca de 4.800 comandos e 560 lutas na rodada maior, 0 exceções, 0 efeitos recusados, estado.valida vazio.

CONSERTADO (com os irmãos)
- Armar porta ou sino nunca funcionava com matéria guardada por categoria (metal:N). Agora armar, descer e pagar gastam, conferem de novo depois do tempo passar e dizem o que gastaram. Descer aborta se ninguém andou. Pagar conserta só a ponte daquele lugar, não todas.
- Prévia diferente do uso (essência; estante; vagoneta). O tiro na corda agora diz a chance.
- A tela mandava usar coisa ofensiva que não pegava ninguém.
- Conta em trabalho sem prazo cobrado: agora vence em 28 dias, custa fama e mágoa. A tela diz material, prazo e perda.
- MESA com os presos e quem está à porta.
- Presos: a lista não oferece destino que o destino recusa; entregar já no povoado vale na hora.
- Falas: `largar` onde ninguém mais se rende é recusado antes; segunda fala na mesma vez é recusada em vez de engolida.
- Fole dá mesmo o ajudante na forja e o retira na saída. Descalço leva os 28 dias prometidos.
- Perdas ditas com número (comida, fama em mata, chefia, conserto, roubo).
- `indole.py` recusa destino e volta com luta aberta. Volta de gente não dispara com o personagem fora.
- Parada de quem fica pendurado na beira diz o comando.

ITEM POR ITEM
1. Atos longos com corpo real: os três passam por ato.passa. Os casos novos de prazo usam o relógio real. Ficou: CN15 (provas_cena.py) e a parte de volta de provas_indole.py ainda avançam o dia à mão.
2. Custo completo: conferido nos comandos da cena (matéria, tempo, comida). Não há conta de balanço que some também o custo em ação e fôlego separadamente.
3. Força em grade: NÃO ATINGE. Níveis 20/50/100/200, 1x1, 2x2 e 3x3 em malha, mais couro e placa no nível 50, com 40 pares por célula (margem larga por célula). Média das 16 células por coisa, robô / ordem escrita:
   - lustre +1,4 / -1,2; esteio +0,2 / +0,2; mula +0,4 / +2,7; estante +0,1 / -1,2
   - braseiro +0,2 / +0,2; vagoneta -1,0 / -1,1 (ordem oferecida em só 7 células); fole -0,2 / -3,1
   - vespeiro -1,1 / -1,1; farinha -0,2 / a tela não ofereceu
   A meta era +3 a +8; as células vão de cerca de -17 a +21. Não mexi: exige rebalancear.
   Índole no nível 3, 3x3 (200 lutas): conta_certa -9,0, peito -8,2, arrastado -7,2, sem_nada -7,0. Planos: levar -31,5, roda -9,2, cansar -8,5. O piso pedido é -6. A medida é de vitória do lado deles, e "levar" pode ter outro objetivo que não vencer; isso não foi conferido. Com a resposta certa ao plano não foi medido. No nível 8, com 500 lutas, arrastado -3,0 e segundo -3,8.
   Fala encerra 21% (1x1), 9% (3x3), 19% (2x3): abaixo do teto de 25%, fora do alvo de 10-15% em 1x1 e 2x3.
   `passar` 3x3 cumprido em 17 de 20 (85%).
4. Já em curso antes da entrada: a etapa recusa entrar com luta aberta, com mensagem clara. Nada preso.
5. Nada achado que multiplique valor sem custo.
6. Promessas e custos: os furos achados estão consertados (acima).
7. Tela oferece o que o jogo recusa: resta um, fora da área 11. armas_var.py (área 5, perto da linha 1193) oferece `empunhar corte|ponta` depois de já trocada a boca, e a linha 586 recusa "uma troca de boca por turno". Saiu 18 vezes. O conserto é o `op` olhar `troca_t`.
8. Chance dita: a do tiro na corda foi conferida por fórmula, não por amostragem.
9. Nome desconhecido em tela ou recusa: nenhum visto.
10. Olhar a tela não muda a luta: conferido no jogo aleatório.
11. Perdas com número: consertado.
12. Opção dominante ou cena repetida: não auditado a fundo. Pela grade, nenhuma coisa domina.
13. Sem o marco: CN1 passa, igual dado a dado.
14. Gênero: o motor não tem campo de gênero nas fichas; os textos seguem o masculino do motor.

CRÍTICO, impasse: CN2 (beira, estante, ponte, porta) passa.

SOBRE A TROCA DE MODELOS DOS SUBAGENTES (a pergunta do usuário): Haiku para achar e listar; Sonnet para programar o que já está planejado e rodar provas; Opus para o plano, defeito difícil e juiz; sem Fable. O juiz Opus lê só o diff e a saída das provas, e uma peça só volta ao Opus depois de o Sonnet ser reprovado nela. O relógio desta rodada foi quase todo gasto em provas longas numa máquina com carga 20 a 30 em 4 processadores, mais que no modelo: vale limitar sementes e deixar a bateria só para o integrador.

Arquivos (todos em __SCRATCH__/wt/a11/motor10/): cena.py, cena_fala.py, indole.py, tabelas_cena_fala.py, tabelas_indole.py, provas_cena.py, projeto/etapa_variedade/regras/11_luta.md.
Grade: __SCRATCH__/a11_test/g1.txt e g2.txt.