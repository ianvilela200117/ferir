# Conserto 6 da área 11 (feito pelo integrador, sobre a11_jogo_5.json)
- GRAVE: `cena_fala._lei_ve` usa `regiao.povoado` e não conta o próprio vencido como testemunha; `_crime` só cobra se `_lei_ve` (a mesma conta que a tela disse antes).
- `_povoado_perto`: estrada responde pela ponta, sala pela masmorra, ermo pelo vizinho de menos passos; `quebrou()` traduz o lugar do mesmo jeito (91 dias, duas estradas).
- gênero certo em quedas.py e cena_fala.py (`_oa`); a lista dos presos diz só o que falta pagar; o quadro do desafeto sem nada a dizer não sai (só com S['var']).
- prova nova `provas_cena_fala.py lei`: 33 casos com TODAS as áreas da cópia entradas (3 estradas, 3 ermos, 3 salas, 2 a 3 povoados x preso, com nome, caixa): lei dita = lei cobrada; só em povoado.
- rodadas depois do conserto: cena_fala 0 falhas (com as duas matrizes curtas), quedas, tramas, luta_cli, ganchos 112, indole, cena 69/69. ceu 16/16 e leitura 17/17 são de antes dele.
