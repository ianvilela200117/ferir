# Leves que sobraram (cópia wt/nlev, sem commit)

Números = posição no `ped/leves.json`, começando em 0. "Já não existia" = conferido lendo o código de hoje (não rejogado, salvo onde há prova).

## CONSERTADO
| n | área | o que |
|---|---|---|
| 1 | 4 | runa: a chance diz "sai MALDITA e perde N de durabilidade" |
| 2 | 4 | porta solta (gravação, runa, leva): diz o núcleo da categoria e só lista os que servem |
| 3 | 4 | obra só com núcleo não fala em "matéria"; a perda de durabilidade dita é a que houve |
| 4 | 4 | trato "jogar": frase deixou de dizer que a tela esconde a chance |
| 11 | 6 | o reforço leva os remendos (o brasão já ia) |
| 23, 24 | 7 | bate sal / fecha nódoa passando a meia-noite: responde em vez de estourar (sem prova própria) |
| 25 | 7 | mão-limpa não recomeça o prazo do sal já guardado (sem prova própria) |
| 26 | 7 | ferrugem / volta-para-casa: a ordem repetida na tela leva o `vai` (sem prova própria) |
| 27, 30 | 7 | resto em "você"; PASSOU DA CONTA sem CHEIO atrás; fado sem página não para o ato; "só se lança na luta" (prova só do "você") |
| 38 | 8 | Tomar o Mal: se o inimigo resiste, sangue/fogo/veneno também duram +1 rodada, com uma linha |
| 39 | 8 | prova c_toma_mal: não dá ordem ao aliado caído |
| 50 | 9 | título "O QUE É SEU E ESPERA"; castigos vêm depois |
| 51 | 9 | com o sinal visto 3 vezes, a tela cita também `aprende K de=PESSOA` (sem prova própria) |
| 54 | 9 | ponto depois de "Parou: ..." (sem prova própria) |
| 55 | 9 | sócia / ferreira / da sócia |

## JÁ NÃO EXISTIA
6, 7, 9, 10, 12, 13, 15 a 22 (6: a peça em reforço/obra/encomenda já não se gasta em nenhuma das portas citadas), 28, 32, 34 a 37, 40 (a prova inteira passou), 44 a 49, 57, 58, 59.

## DEIXADO
| n | por quê |
|---|---|
| 0 | recusar `nucleo=` na gravação até a Rara contraria a prova antiga F27, que exige que abra. Fiz, F27 reprovou, desfiz. Quem decide: o integrador |
| 5 | recado ao integrador (rodar CU7 a CU9 em provas_unicas.py) |
| 8 | frases: não achei hoje "voltam" errado, "de a Vila", "linho-de-jura Rara" nem "não há rumo". "é sua" só achei perto em forja_outros ("já não é sua"), e a prova antiga exige essa frase: não mexi |
| 14 | robô com foco de silêncio/vazio: desenho e força |
| 29 | trocar as linhas da grade guardada pede rodar a grade (mais de 2 h) |
| 31 | cobrar a dívida de Ouvir Não pede regra nova (o que conta como pago, que castigo) |
| 33, 41, 42, 43 | número de força ou desenho |
| 52, 53 | equilíbrio (cópia x mestre; trocar de mão) |
| 56 | '?' nas Cinco Portas pede um registro novo do que já foi oferecido |

## Listas antigas (guarda/SO_O_MESTRE/abertos)
Olhei por grep uma parte dos itens não graves; os olhados já estavam resolvidos. NÃO revi todos, nem os marcados graves (de voltas anteriores às notas). Vistos e deixados:
- abertos_3: poção perto da Boca de Lodo (muda regra); preço do núcleo com PV baixo (número).
- abertos_8: Eu Disse pode levar o fôlego a −1 (cortar em 0 ou não disparar é escolha de regra).
- abertos_6: a cela não cita `vestes.py atravessa` (desenho).

## PROVAS (um processo por vez)
Saída 0: provas_ganchos, provas_liga, provas_vestes_coro, provas_vestes, provas_passivas, provas_passivas_renda, provas_passivas_matriz, provas_ativas, provas_elementos, provas_elementos_var, provas_magia, provas_materiais, provas_forja_outros (depois de desfazer a frase), provas_forja_alta (depois dos ajustes: 0 falhas; antes 3, por causa do item 0 e da frase do item 3).
provas_ativas_cadeia: 1ª corrida, 1 FALHA (toma_mal, o defeito 39 da prova); depois do ajuste, "TUDO CERTO: 40 habilidades". O processo saiu com código 120 nas duas corridas, apesar do texto; com `so=toma_mal` sai 0 (nova e base). Não investiguei o 120.
provas_ganchos e provas_liga repetidas no fim: saída 0.
Arquivos ramos*.py: intocados.
