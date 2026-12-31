# Área 9 · conserto 3

Tudo na cópia de trabalho; `mundo/` intocado, nada de commit. Ao começar, a prova dos combinados e a do save já passavam: nada estava pela metade. Os sete problemas procediam e estão consertados.

## O grave: a oficina que se foi
**Consertado, a classe inteira.** Quatro tratos moram na oficina (Banco, Sono, Bigorna, Corvo). Quando `oficina_propria` deixa de ser a de `r['onde']`, uma função só (`_orfaos`) os acaba: sem quebra, sem mágoa, a pergunta aberta se fecha, e o que é dele espera no lugar (metal, guarda da oficina, peça guardada, prata devida).
- Ela roda no aviso `queda.oficina` (calote, penhora, fogo, tomada), no começo da virada, para a perda que ninguém avisa, e no fim de toda saída que vende ou queima.
- Antes de o dia virar, `zela`, `puxa`, `larga`, `acaba`, `vira` e `ensina` recusam dizendo que a oficina já não é dele. Vender e queimar só alcançam a oficina do trato.
- Vendida ou queimada a oficina, os outros tratos dela acabam junto; a pergunta avisa antes e o comando diz quais.

**A matriz** (`provas_passivas_oficina.py`, nova):

| parte | casos |
|---|---|
| os dez tratos × calote, penhora, fogo, outra oficina noutra vila × passo 0, 1, 2 e quebra aberta (calote e fogo só nos quatro da oficina; os outros seis só no passo 2) | 88 |
| ordens dadas antes de o dia virar, e as letras já respondidas | 128 |
| o outro lado morto, e o dono preso | 60 |
| os nove fins da Peça que Fica, com e sem os 182 dias, com e sem essência do fundo | 36 |

No save, para cada um dos quatro: calote pela virada, outra oficina erguida de verdade noutra vila (300 de prata, 18 blocos), 60 dias. A nova ficou de pé, nada foi vendido, prata do mundo igual.

**Irmãos achados e consertados:**
- a peça que o aprendiz guardava se perdia no fim do trato (agora volta à mão onde quem a guarda estiver);
- o aviso do calote nascia antes da virada dos combinados e não chegava ao turno;
- o herdeiro recebia trato de oficina que não herdou;
- uma segunda venda apagava o que faltava receber da primeira;
- preso, ele podia sofrer uma quebra que não tinha como responder;
- os achados do corvo sumiam calados com o fim do trato (agora `ver` avisa antes, e o fim diz quais).

## Os seis menores
1. **A conta do ano: consertado.** `_repoe` saiu. A medida é outra prova (`provas_passivas_ano.py`): cópia do save, virada inteira, nada reposto. Decisões:
   - o inquilino vive do que forja: a loja lhe compra a obra da semana, do caixa dela (até 8, ou 4 com o dono em casa), e ele não promete o que não tem;
   - o aprendiz forja o que a loja paga melhor. No save a loja está cheia de espadas, machados e adagas e pagava zero; era por isso que o Banco nunca vendia.
2. **Ferramenta da Meia: consertado.** `deixa ITEM` troca; `ver` diz quantas semanas faltam; a nota avisa três antes e diz a saída.
3. **Saída do Ouvido: consertado.** A pessoa se muda para a vila da oficina ou, sem ela, para o povoado mais próximo, e o comando diz qual.
4. **Mão de fora: consertado.** Respeita `sem_passo_ate`.
5. **Peça que Fica: consertado.** Uma função (`_desfaz_fica`) em todos os fins, também na herança que não passa. O −3 dos 182 dias vale em toda retirada, e a tela já não diz "sem perda" nesse caso.
6. **`boca`: consertado.** Irmão: recusa que vem de outro módulo termina em "Nada mudou." em todos os comandos da área.

## Prata por semana (um ano, 364 dias)
| mão e lugar | sem zelar | zelo em dia |
|---|---|---|
| justo, em casa | 5,2 (9 sementes, de 1,6 a 6,7) | 5,5 (3) |
| aperto, em casa | 7,0 (9 sementes, de 4,0 a 11,8) | 7,7 (3) |
| justo, fora | 5,3 (3) | não se zela de longe |
| aperto, fora | 6,6 (3) | não se zela de longe |

- Médias dentro de 3 a 12; prata do mundo igual em todas as corridas. Nas mesmas 3 sementes, sem zelar, o justo em casa deu 4,3: zelar rende mais.
- **O limite de 1,5 vez:** com 3 sementes o aperto dava 1,6 vez o justo, acima do teto. Rodei mais 6 sementes para tirar o ruído, e com 9 dá 1,35. Uma corrida isolada ainda pode passar.
- A conta soma as peças do aprendiz a 40% do valor e não conta os 150 da oficina vendida. O personagem recebeu 400 de prata, metal, madeira e ferramentas para começar, e a vaga foi aberta para os três; o ensaio de caçada do quadro de missões é trocado por um número fixo.
- De longe, o inquilino ainda falha de 0 a 16 semanas no ano: a feira do mundo gasta a bolsa dele.
- **A conferir no gosto:** sem zelo, quase todos os tratos acabam dentro do ano.

## Varredura
No save, com gravação e relógio, oficina perdida e reerguida no meio: quatro sementes, 4.812 comandos (691 aceitos, 4.121 recusas), de 466 a 741 dias cada, nenhuma exceção, nenhum campo recusado, prata constante, toda recusa com "Nada mudou.". Foi feita antes do último ajuste do quanto a loja compra ao inquilino; depois dele rodaram as provas e as medidas do ano. Versão curta dentro de `provas_passivas_renda.py`. `symtable`: nenhum nome inexistente.

## Provas
Passam: `provas_passivas`, `_dons`, `_caminho`, `_forca`, `_porta`, `_renda`, `_save`, `_oficina`; e as antigas `provas_quedas` e `provas_coletor`. Cada uma leva em torno de um minuto; a área inteira não cabe em 60 s de uma vez.
- Não repeti depois do último ajuste do inquilino: `_dons`, `_caminho`, `_forca`, `_porta` e `quedas` (passaram logo antes).
- Mudei três coisas em provas: a medida do ano saiu de `_renda` para a prova nova, que mantém os limites de 3 a 12 e de 1,5 vez; em `_save`, o Corvo quebra antes da Bigorna, porque a venda da oficina agora o leva junto; em `_renda`, a herança dá a oficina ao herdeiro, ou os tratos dela não passam.
- Não rodei neste conserto: `provas_habilidades`, `provas_classes`, `provas_estrada`, `provas_caca`.

## Arquivos
`passivas.py`, `passivas_renda.py`, `tabelas_passivas_renda.py`, `provas_passivas_renda.py`, `provas_passivas_save.py`, `regras/09_passivas_renda.md`. **Novos, fora do git:** `provas_passivas_oficina.py`, `provas_passivas_ano.py`.

OUTRO CAMINHO: a conta do ano já tinha sido consertada uma vez (conserto 2) repondo a bolsa do inquilino. Agora nada se repõe: mudou a regra (a loja compra a obra dele; o aprendiz faz o que falta na loja) e a medida corre no save.
