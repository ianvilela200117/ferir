# Área 8: os 7 menores (cópia wt/a08; nada em mundo/, sem commit)

1. Dívida de Pedir para Ouvir Não. ativas_mundo.py: _c_muito (diz antes como se paga e o que acontece), _f_muito, novas _devo_abre/_devo_diz/_devo_custo/_devo_vira/devo_recusa; vira; mesa_ (linha velha saiu); materiais_mundo.carta_recusa (+1 linha, # variedade); tabelas_ativas_mundo.DEVO; regras/08_ativas_mundo.md.
   Caminho: a caixa (prazo = dia+30). a) prata = catalogo.justo do pedido; b) dia de braço (cansaço/sono/fome +6/3/3, ou 8/4/4; só com a pessoa à frente e com o corpo aguentando); c) não paga (padrão): lembrança -2 (absurdo -3). Dívida aberta: não pede de novo a ela. Morto um dos dois, acaba. Guardada em oculto `ativas/devo/PID/Q` (marca.ativas.devo acabou).
   Prova: a08_leves/divida.py, cópia do save, 0 de prata, sim "grande" de Gilo, 40 dias: cala -> fecha em c no Dia 465, lembrança lá; braço -> corpo 6/3/3, sem lembrança, chave apagada; longe -> b recusada, depois c; prata 0 -> "a" recusada ("tem 0 e não paga 87"), depois c; morto -> fecha sem custo. estado.valida vazio em todos. Não rodei o caso "com prata paga".
   Limite conhecido (lido): se a caixa encher (7) e este for o de prazo mais próximo, o padrão vale antes do dia, como em todo pedido da caixa.
2. Bater no Dois: número não mudou (+4,6 em média, teto +5). Medida com o erro (~2 pontos) em regras/08_ativas.md e no comentário de provas_ativas.py. Não remedi: uso as medidas do juiz.
3. c_bate_dois: capitão com nível m.duro, Vigor e Agilidade 99 e PV cheio; 80 sementes; alvo é um Bandido; sem KeyError; se a cena não vier, diz "A CENA NÃO ACONTECEU". O que confere não mudou. Prova: save sementes 41-44 (so=bate_dois) e 41 inteira: tudo certo.
4. Opções: ativas.py nova _longe, usada em p_luta_opcoes (recolhe separado e arrastável; choque/crava/cobra/rebite ao alcance; arranca colado; balde até 2). Prova: varredura do juiz (cópia a08_leves/varre.py), sementes 9001 e 9002, 40 lutas cada: RUINS 0 (nenhuma pode=True recusada, nenhuma exceção).
5. Balde: ativas.c_balde só em povoado; texto "rio" saiu (recusa, tabelas_ativas faz, regras/08_ativas.md, rótulo W25).
6. Metal mudo: _c_ouve recusa na conta ("nada se gasta"). Prova: chamada direta com obra de ferro-cego (_base não é chamado).
7. Tela de Levantar e Ir Embora: "Depois de um não, ou de um preço que não aceita, ..." (tabelas_ativas_mundo.TELA).

Provas: provas_ativas 0 falhas; provas_ativas_mundo tudo certo; provas_ganchos 112/112; cadeia save semente=41 40/40; cadeia mundo novo semente=8 40/40.
ABERTO: cadeia mundo novo semente=7 (a padrão) teve 1 falha, toma_mal "o primeiro golpe que fere o passa ao inimigo": a cena não aconteceu (Aliado caído, ordem recusada). Sozinha passa nas sementes 7 a 10. A habilidade não foi tocada; a corrida usa um fluxo de dados único, então mudar o c_bate_dois mexe nas cenas seguintes. Não provei que falhava antes (os arquivos novos não têm versão anterior no git).
