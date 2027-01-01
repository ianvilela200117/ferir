# Área 11: problemas leves do juiz de código (a11_codigo_3.json), menos a LE14 da área 5
Cópia: /tmp/claude-0/s/431089497192/scratchpad/wt/a11/motor10 (sem commit; mundo/ não mexido).

## O que mudou
1. Plano por extenso só na primeira parada. indole.py `_lugar`: marca `S['plano_dito']` = [rodada, fila]; a mesma parada redita sai igual, depois sai `plano deles: NOME`.
   ato.py `luta_nova` e `luta_roda`: gravam a luta quando a marca nasce. (O `luta.py` de linha de comando solto não regrava: repete o extenso.)
   Prova: LE5, lutas na cópia do save pela porta de verdade, com cenário. Extenso no máximo 1 vez por luta, depois curto. O plano dessas lutas é posto à mão (`indole._poe_plano`), porque nenhuma o sorteou.
2. Tempo da leitura. tabelas_leitura.py `TURNOS_VAR = 1100`; leitura.py `conta` usa-o só com `_nova(S)` (marco e áreas). Sem o marco, ou sem área pendurada, TURNOS = 2000 como antes (GA2 112/112).
   Medida, 80 paradas, com lru_cache (só na cópia de medida wt/a11_medida): 2000=1,31 s; 1500=1,13; 1300=0,99; 1250=0,88; 1200=0,82; 1100=0,75; 1000=0,69.
   Na caminhada inteira da LE5: 1250 deu 0,90 s e 1200 deu 0,93 s, ambos com uma parada acima de 2500 (2755 e 2802). 1100 deu 0,78 a 0,84 s com cache e 0,87 s sem cache (nesta cópia), maior tela 2499.
3. LE5 (provas_leitura.py): teto de 1 s cobrado também com o marco; função nova `_com_save` (12 lutas na cópia do save).
4. caixa.py `responde` + `_razao`: efeito recusado sai só em português ("você tem 9 de prata e não paga 11. O pedido continua aberto. Nada mudou."), também no caminho `porta`.
   Prova: script na cópia do save, prata e metal a menos; o pedido segue aberto. O caminho `porta` não foi exercitado.
5. cena_fala.py `dia`: promessa a quem morreu some, com nota "(à mesa) NOME morreu: o conserto que você prometeu não se cobra mais."; se o pedido já tinha nascido, fecha sem custo.
   Prova: script, antes e depois do pedido nascer; fama igual, marca apagada. Morte posta à mão.
6. Extra (a LE14 caiu no caminho novo): a ordem que segue `fazer hora certa` sem inimigo aberto. leitura.py `cabeca` + `_nao_cabe`: acrescenta "(agora não cabe)".
   ATENÇÃO para o juiz: a LE14 agora aceita essa recusa, só quando a linha diz isso (como já fazia com o fôlego).

## Provas
cena, indole, cena_fala, duelo, luta_cli: 0 falhas. ganchos 112/112. provas_leitura com 300, em partes: LE1,2,3,7..13,16,17 12/12; LE4,5,6,14,15 5/5 (na própria a11, sem cache).
cena, ganchos e LE1..17 rodaram depois da última mudança; indole, cena_fala, duelo e luta_cli antes das duas últimas (TURNOS_VAR e "agora não cabe").
Precisão com os turnos novos (LE7, LE16, LE17 com TURNOS=TURNOS_VAR e com var=True): passam, sem mudar teto. A folga diminuiu na LE7: a maior diferença era 15 de PV e 10 em 100; com 1100/1250 fica em 22 a 25 de PV e 15 a 16 em 100.

## O que fica aberto
- Telas acima de 2500 com save e cenário: 6 de 29 (maior 3476). É o registro e o quadro: nenhuma passa quando ainda cabia com as ordens no mínimo. A LE5 cobra isso, e NÃO cobra 2500 nessas lutas. Encurtar registro e quadro não é desta área.
- A maior tela da LE5 antiga fica a 1 byte do teto (2499) e depende do caminho do robô: qualquer mudança de número pode trazer uma parada de registro longo acima de 2500.
- A falha da área 5 (`esticar ... : ?`) não apareceu neste caminho, mas não foi consertada: reapareceu com 1200 e 1250.
