# Área 10, 2ª leva: presa, prova, chão, leito

## Entrou (6 lados, 3 perguntas)
propria_pele, pele_alheia, estaca, raiz, todo_leito, leito_contado. Arquivos: ramos_chao.py, tabelas_ramos_chao.py, provas_ramos_chao.py, projeto/etapa_variedade/regras/10_ramos_chao.md (tabela lado a lado: abre, fecha, defeito, resposta, remate, o mundo).
Comandos: prova, estaca (finca/ronda/recolhe/arranca), raiz (finca/guarda/pergunta), leito (PESSOA/solta/passa); ordem de luta `recolher NOME`.

## Saiu
O par presa inteiro (flecha_so, batida). Flecha Só: 1 turno olhando, 1 golpe, 2 vazios, sem nunca um 2º golpe; pede ação nova de mirar e a peça sair inteira no despojo. Batida: pede "bordas" que a luta de corredor (só x) não tem.

## [muda]
- Pele Alheia: caiu o bônus de durabilidade na peça seguinte (dur_max só desce). Já feito: peça sua na mão de outro.
- Própria Pele: já feito = saber o que uma matéria de nome cobra. Dever pula sem matéria com "?".
- Estaca: remate = 2 unidades por semana.
- Raiz: já feito = 4 dias de coleta/caça no mesmo ermo (7 noites era inalcançável: a saída volta no dia). Caíram "dormir mal após 28 dias fora" e "a estrada muda". Remate = paz nos ermos a até 2 estradas.
- Todo Leito: remate = o caído do seu lado recolhido levanta com 1 PV (não a trégua).
- Inimigo da Estaca: 2º passo só espalha boca (o texto antigo dizia que arrancava a estaca).

## Arquivos de outros (linhas minhas, # (variedade))
- luta.py, _cai: 1 linha (S['ramo_manso']): golpe de Todo Leito derruba e não mata.
- magia_mundo.py, tratar: 1 linha chamando ramos_chao.leito_nega.
- Sem editar, ramos_chao._liga() troca em memória: RM.T.FEZ (propria_pele, pele_alheia, raiz), RM.T.RESPOSTA['estaca'], RM.T.CUMPRE_COM (estaca, raiz), RM.T.COM_MOTIVO (+propria_pele), TR.LADOS dos 6 (abre/fecha/o/remate); e embrulha RM.conta e ramos.virada.
Nenhuma linha a pedir.

## Provas (resultado real, na última rodada)
- provas_ramos_chao.py: 0 falhas, 49 s (listas; 40 lutas sem lado iguais com e sem os ganchos; cadeia dos 6 pelo comando com gravação, defeito e resposta provocados; matriz comando x 7 situações; 204 sorteados; 40 dias como é e 40 sem prata e sem metal; estado.valida igual; nenhum evento recusado).
- Força de Todo Leito (4000 lutas): 1x1 -2, 2x2 -1, 2x3 +1 (remate -2, -1, 0). É o único dos 6 que mexe em número de luta; o teto está folgado.
- provas_ramos, provas_ramos_mundo, provas_ramos_oficio, provas_ramos_rua: 0 falhas. provas_ganchos 114/114. provas_liga: 22316 chamadas, 0 erradas.

## Ressalvas
- Regra dos 15% de valor entre os dois lados: NÃO medida. Estaca rende 1 unidade comum/incomum por semana (2 no remate), tirada do estoque do ermo (não cria matéria); Raiz não rende matéria, dá paz. Um juiz pode achar desigual.
- A resposta "menos de 1" foi vista por comportamento, não por número de lutas.
- Na matriz, cada lado roda só os comandos dele (para caber em 60 s).
- Na matriz e em alguns passos da prova, marcas (viagem, saída, masmorra) e o atraso da ronda são postos direto no estado.
