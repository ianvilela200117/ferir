# Área 10, terceira leva: chave e altar, e as ressalvas da rua

## Feito
Chave de Casa, sem Telhado, Altar e Adro ligados (as duas perguntas inteiras). Cada um tem o que abre, o que fecha, defeito, resposta, remate e dever, provocados pelo comando.
Comandos novos: dono, entra, pouso, ordem, anuncia, some, da, verdade, interdita, retrata, asilo, reparte, rua; na luta, `repartir ALIADO`.
Regras, comandos e os 8 [muda]: `projeto/etapa_variedade/regras/10_ramos_rua.md`.

## Provas (rodadas no fim, 0 falhas)
| prova | resultado |
|---|---|
| provas_ramos_altar | 0 falhas, 52 s |
| provas_ramos_rua | 0 falhas, 55 s (antes de tirar os ensaios: 79 s) |
| provas_ramos · provas_ramos_mundo | 0 falhas |
| provas_ganchos · provas_liga | 114/114 · 22689 chamadas, 0 erradas |

Força, em pontos. Jura no remate (4000 lutas, ±2): 1x1 +2, 2x2 +4, 2x3 0 (era +7 no 1x1). Adro (2000, ±3): de 0 a +3; com os corpos separados, 0.
Valor: 13 de prata por ano na Chave, 13 no sem Telhado.

## Ressalvas da rua, fechadas
- Estrada e longe na matriz, para 6 dos 7 lados: a Folha Rasgada só age na luta, sem comando fora dela. 40 dias para os 7.
- `promessa_cara` se escreve ao cumprir missão de 30 de prata ou mais. Ela não tem caso próprio na prova: só li o código.
- O comentário da linha 7 foi corrigido. Jura: −1 e −1 (era −2 e −2).

## O que o juiz deve saber
1. O valor da chave é uma conta minha: média dos 5 melhores alvos, manha de 2 a 6, metade doada. Não desconta a multa de quem é pego, que com pouca manha é o mais comum (na prova: 10% de levar, 82% de ser pego, com a bolsa gorda e o aviso). Com a multa, o sem Telhado rende menos que a Chave.
2. Os 4 lados do mundo foram provados pondo o lado à mão num ladino e num sacerdote. No save de hoje nenhum ladino tem nível 30: a Chave e o sem Telhado do mundo ainda não aparecem; os sacerdotes de 30 ou mais, sim.
3. "Sem lado, igual": 25 lutas idênticas e 20 dias de prata, memória e corpo idênticos, com a gente do mundo sem estes lados. Com eles, o mundo muda, de propósito.
4. As duas provas trocam por número fixo os ensaios de luta da tela `leitura` e do rival (`caminho.partido`), para caber em 60 s. A oferta de `repartir` foi lida no agora.linhas, não no leitura.
5. A peça que o templo proíbe foi provada com uma peça fingida, não com uma forjada. A bênção e o Benzimento: a prova chama a conta direto e confere que a linha está no código, não lança o feitiço.
6. O Adro é fraco na luta: quase tudo está dentro do erro. O peso dele está fora dela.

## Linhas em arquivos de outros, com # (variedade) onde é código de jogo
sombra.py (furta, presa, recado, olheiro), magia_mundo.py (preco_servico, lancar, água, benzer), catalogo.py (Benzimento), tabelas_ramos.py (MODULOS), tabelas_ramos_mundo.py (CUMPRE, CUMPRE_COM, a frase da Fiança), ramos_mundo.py (`_abre_dever`: o pedido diz o comando certo; sem a marca).
ramos_altar envolve `ramos.dorme_por` e `ramos_mundo._resposta` ao ser carregado.
Falta, no dono de ramos.py: citar estes comandos no texto de ajuda do topo.
O save (mundo/) não foi tocado. Sem commit.
