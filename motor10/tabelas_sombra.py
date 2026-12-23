"""tabelas_sombra.py, MOTOR 10, A SOMBRA: todos os números da masmorra do ladino, do furto na vila e do dia de quem não tem prata (a regra mora no sombra.py).

  1. O GESTO ESCONDIDO na masmorra: abrir, procurar, desarmar, pegar e contornar com gente na sala, sem que ela veja
Esta página não importa nada.
"""

# ---------- 1. o gesto escondido (na masmorra, com o grupo na sala sem ser visto) ----------
GESTO = -4              # cada gesto é um teste de andar escondido de quem mexe (o grupo todo, para contornar), com isto a mais contra ele
GESTO_MAIS = -4         # e mais isto por gesto que a sala já sentiu: o silêncio se gasta, e quem quer levar tudo acorda todos
GESTO_ESFRIA = 1        # a sala esquece um gesto por dia (sair e voltar no mesmo dia não zera a conta)
GESTO_FUNDO = -4        # por degrau da categoria da sala acima do Comum: quem mora mais fundo tem o ouvido mais fino
GESTO_CHEFE = -10       # com o chefe de pé na sala: ele não dorme em cima do que é dele
GESTO_ALARME = 1        # falhou: quem mora na sala acorda, e o barulho soma isto no alarme da masmorra
PUNHADO_PRATA = 40      # escondido, cada `pegar` leva o que a mão leva calada: até isto de prata...
PUNHADO_BENS = 2        # ...e até isto de cada bem; ou UMA peça (sem prata nem bens à vista, ou quando se diz qual)
PECAS_DIZ = 4           # quantas peças da sala a linha do escondido lista pelo id
