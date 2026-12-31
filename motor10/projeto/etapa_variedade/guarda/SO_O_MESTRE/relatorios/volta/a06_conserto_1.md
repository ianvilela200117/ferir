# Área 6 (Equipamentos) · conserto 1

Cópia: /tmp/claude-0/s/431089497192/scratchpad/wt/a06/motor10. Sem commit; nada escrito em mundo/ (git status de mundo vazio).

## Como a cópia estava
O conserto interrompido já tinha posto no código os remédios dos itens abaixo, e as provas pela porta (ato.luta_nova, ato.luta_roda, agora.linhas, entrada em 60 sementes) já existiam. Conferi item por item.
Por isso NÃO vi as provas falharem "com o código de hoje" antes de consertar. Em troca, desfiz o remédio numa cópia à parte (6 sabotagens): cerca, poupar, lugar calado, sobra na ordem e voz sem ação fizeram a prova falhar. A sexta (tirar a primeira trava do `baixar` repetido) não falha porque há uma segunda trava que também recusa.

## O que eu mudei agora
Só duas provas: provas_vestes_conserto.py e provas_vestes_vozes.py ainda liam G.junta('luta.opcoes') em três pontos; agora leem agora.opcoes (a tela). Em vozes, a ordem oferecida e recusada passou a contar como defeito (antes era ignorada, e ainda trocava a palavra NOME).

## Os problemas, um a um
1. cercar não acabava com o foco quebrado: consertado (a cerca cai, o registro diz, `fugir` aceito; provas_vestes_vozes, `quebrou`).
2. poupar não cobrava: consertado (cobra uma vez por feitiço que poupou alguém; `gasto`).
3. tela oferecia feitiço que o lugar calado ou o foco recusavam: consertado (ponto novo luta.feitico_ordem; `nao_lanca`).
4. sorte 1 e fome 1 gastavam a peça sem dizer: consertado (vestes.gasta só tira durabilidade do que está na tabela; texto, tabela e cobrança conferidos nas 24).
5. provas_vestes_porta.py fora do git: consertado (está marcado, A). Vai junto na junção.
6. soco seco, pôr o corpo, azeite, soltar oferecidos e recusados: não é da área 6; fica para o integrador e as áreas donas. Não toquei.
7. (grave) ordem engolia a sobra e a voz "sem ação" parava o mago: consertado (sobra é recusada; a tela escreve a ordem junto com o feitiço; `sobra`, `junto`).
8. baixar repetido cobrava de novo: consertado (recusa). A ordem aparece em `vestes.py veste`; a tela da luta segue sem mostrá-la (o juiz aceitava uma das duas).
9. vazio nível 3 acima do teto: consertado (feitiço fere 40% menos). A medida escrita na regra (+45 antes, +10 depois, 600 duelos) eu li, não refiz.
10. português e aviso repetido: consertado (concordância de "vestido/vestida", "1 vez", voz já no caderno diz-se curta; o aviso conferi por leitura do código).
11. cela e cativeiro não citavam `vestes.py atravessa`: consertado (a linha sai em quedas.py, só com a página e a força pronta; `prisoes`).

## Provas
- Área, todas com 0 falhas: vestes, vozes, conserto, coro, foco (rc=0).
- Tempo de processador por arquivo, máquina livre ou quase: vestes 49 s, vozes 45 s, conserto 77 s, coro 89 s, foco 103 s. PENDENTE: três arquivos passam de 60 s, e a soma passa muito. Não cortei prova.
- Amostra extra ao acaso pela porta (foco, veste, coro; 4 rodadas): 2223 lutas, 0 defeito.
- symtable/atributos: só falsos positivos (variáveis de lista no topo do módulo e o apelido local `M` da magia).
- Antigas que passam: ganchos, manha, luta_cli, quedas, materiais, materiais_mundo, magia, tramas.
- provas_leitura: 14 de 17. LE5, LE8 e LE14 falham, com a mesma mensagem, também no último commit sem a área (e5d4c96, copiado à parte). São de antes; ficam para o integrador.
- Não rodei a bateria inteira (é do integrador), nem a varredura longa `provas_vestes_porta.py longa` (fiz a amostra acima no lugar).

## Para a memória
Nada novo a guardar. Não usei memória do usuário.
