# SÓ O MESTRE: o segundo poder das matérias (área 1, parte 1)

O jogador não lê, e nada daqui vai em `texto=`, história, notícia nem tela. A tabela do código é `tabelas_segredo.MATERIAIS['SEGUNDA']`; os feitos, `tabelas_materiais.ACORDA`.

## 1. Quem guarda outra voz
| Matéria | A primeira | A outra | Acorda quando | A dica (depois de três usos estudados) |
|---|---|---|---|---|
| ferro do brejo | a podridão | a fome | 7 dias sem lutar, e a primeira luta derruba alguém | deixe-a esperar |
| prata de salina | o sal | o silêncio | 7 dias sem pedir nada a ninguém | fala com quem não fala |
| chumbo doce | o veneno | o tempo | 91 dias na mesma mão | espera, e nada mais |
| ouro-d'alva | a luz | o sangue | derruba alguém com o dono abaixo de 1/4 do PV | só acorda com pouco |
| bronze da maré | o som | a água | vence, na chuva, uma luta de 6 rodadas ou mais | o seco a emudece |
| pinho da queimada | o fogo | a vida | o dono cai e se levanta vivo | ainda não viu você voltar |
| seda surda | o silêncio | o elo | um aliado cai, e termina a luta vivo | não quer ser a única a voltar |
| pele do lobisomem | o sangue | a mente | aceita a rendição de quem podia matar | quer ver o que você faz com quem perdeu |
| osso de gigante | o peso | a terra | vence sem ter saído da casa em que começou | não gosta de quem anda |

Na mão do jogador, o feito se cumpre com a peça em uso; na de gente do mundo de nível 30 ou mais, com 91 dias na mesma mão, 10% por estação.
`python3 turno.py` mostra ao Mestre (bloco SÓ O MESTRE) quais peças dele ainda guardam a outra voz, e o que esperam.

## 2. O que mais só o Mestre sabe
- O risco que falha por 10 ou mais grava no caderno a família errada. A nota do turno avisa o Mestre; à mesa, a certeza é a mesma.
- Quem quer a matéria para si mente a categoria, uma abaixo. A nota do turno avisa. O risco na pedra desmente.
- O jeito `às escuras` (o azar) soma de -6 a +12 no Processo: só se diz no remate.
- O âmbar tem 12 usos. A tela só fala em dedos até a borda; não diga o número.

- Quem matou cada morto fica em `mundo.oculto['morte/PID']`, escrito pela luta ou pelo rival. O osso de responso só lê dali: morto sem essa linha não sabe, e o Mestre não inventa por ele.
- A arma da trégua que perdeu a obediência traz `tregua_morta` em `peca/ITEM`, com a mão que traiu. Só àquela mão ela não obedece: dada a outro, volta a servir. A luta diz que a arma não obedece mais; não diz que outra mão a acorda.
- A recusa do cadinho por mão curta é igual para todo par. Não diga "este nem adiantava".

## 3. Como narrar
- Antes de acordar: um gesto da peça que não combina com o que ela faz. Uma vez por estação, no máximo.
- Quando acorda: uma frase, na hora do feito, sem explicar. A explicação vem quando ele pegar a peça de novo.
- Quem já viu as duas caras espera a outra: o inimigo que volta traz a resposta certa.
