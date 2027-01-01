# Área 10, parte 2 (ramos_mundo): relatório

Tudo em /tmp/claude-0/s/431089497192/scratchpad/wt/a10/motor10/ . Sem commit; o save não foi tocado.

## Arquivos
- Novos: ramos_mundo.py, tabelas_ramos_mundo.py, provas_ramos_mundo.py, projeto/etapa_variedade/regras/10_lados_mundo.md
- De outra área: reinos_vida.py (2 linhas com # (variedade), em _paga_dever: `jura REINO nome`)

## Provas (resultado real)
- provas_ramos_mundo.py 70: 0 falhas, ~20 s de CPU, numa cópia do save. Cobre: tabelas, contadores por ponto real e uma luta pela porta de sempre,
  relógio do dever (10 aberturas mínimas de 14 dias, também com dois lados), avisos/perda/volta, dever pela caixa, cidadão, inimigo, trair, um ano do mundo, fila, recusas,
  140 ordens de ramos.comando ao longo de 70 dias com gravação (sem exceção, _ap.n=0, ap_s.n=0, sem erro novo no valida).
- provas_reinos_vida.py: 47 de 47 certas.
- NÃO rodado: força em luta (a minha parte não muda número de luta), comparação de valor das obras dos dois lados do Temperador em 20 sementes (é P1.5, da parte 1;
  da minha parte só o intervalo dos deveres foi provado), custo da virada em ms, provas_ramos.py da parte 1 (não existia). Sem pyflakes.
- Limite da prova longa: a fome do personagem é zerada a cada dia e a caça/porta são fingidas; os comandos usados são só os da minha parte (dever, cumpre, trai, sinal, ver, viu, mestre).

## Ficou de fora (inteiro, sem menção na tela)
- §10 classe dada pela rua (toda). ramos.py ainda chama dada_mesa, que não existe e cai no vazio: pode tirar a chamada.
- Inimigo, passo 2: igual para todos (sem a `resposta` de cada lado).
- §7.4 discussão de dois lados no grupo; §7.5 conflitos de regra; §12 loja mostra / terceira colheita / Orvália compra a falta; pagas "além" do traidor e quem não lida com ele;
  lição com quem perdeu o lado; lei de reino (§8), que nenhum lado ligado tem.
- obra_do_lado (encomendas): tirei; exigia tabelas e desfecho novos. encomendas.py está sem mudança.

## Para o integrador
- Escopo = tabelas_ramos.FEITOS (10 lados, 6 pares).
- De Um: contador novo `cobriu` [muda]; `golpe_por` só pelo Mestre (`viu golpe_por`).
- `mesa()` minha só devolve recados com mais de 1 dia (os de hoje/ontem já saem por ramos.mesa).
- Traidor ganha fundo='traiu' (bloqueia o remate em c_plena).
- Fogo Só e Ferro Partido podem ficar meses sem dever: o primeiro só no inverno (ou por `viu motivo`), o segundo pula sem arma quebrada no mês.
- A área 11 não é chamada (não houve necessidade de cena.py/indole.py).
