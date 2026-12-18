# A MISSÃO OCULTA (a resposta 3a do jogador, Dia 59; o DESENHO 12.7 e a chave SEGREDO de 8.2)

O desenho curto, escrito ANTES da construção (o jogador mandou construir o motor inteiro sem parar: este desenho fica dentro do que a 12.7 e a 8.2 já dizem;
cada LEITURA marcada abaixo é do construtor e o Mestre confirma ou manda voltar).

## 1. O que é
Duas fontes, as duas SELADAS pela semente (função pura: `tabelas_classes.missao_de(semente, pid, papel)` e `tabelas_classes.segredo_de(semente, lugar)`; nada se grava
antes de abrir, como os feitos tortos):
1. **O PEDIDO DE CONFIANÇA de cada pessoa com nome** (viva, não o personagem, com papel). Um por pessoa, tirado do banco pelo papel dela (o ferreiro pede uma coisa de
   ferreiro, o guarda uma de guarda). Abre quando a CONFIANÇA e o FEITO batem:
   - a confiança: a opinião dela sobre o personagem (`gente.opiniao`, 22.1) em **+4 ou mais** ("confia em você" começa no +4: `tabelas_regiao.OPINIAO_DIZ`);
   - o feito: o personagem com a **mão de Treinado no caminho do papel** dela (o ferreiro: forja; o caçador: caça; o guarda e o capitão: uma mão de arma; o mercador:
     comércio...) ou com **fama 10 ou mais** (quem não tem caminho no papel: o taverneiro, o ancião, a criança).
2. **O SEGREDO DE ALGUNS LUGARES**: 1 em 5 lugares de povo e masmorras (no máximo 6 por mundo) guarda um, tirado da semente. Abre quando o personagem ESTÁ no lugar com o
   feito do segredo (a mão de Treinado no caminho dele). O segredo de lugar é um ESCRITO achado (30 blocos de estudo, 8.2): abre a chave segredo de uma Épica.

## 2. O que a janela diz (quando abre; antes, nada vai à mesa)
O quê (a frase do pedido, com o alvo resolvido pela semente: um bicho, um lugar, uma peça), o PRAZO (dias desde que abriu, pelo tipo), a PAGA e o CUSTO DA FALHA.
- **A paga** segue a tabela de valor: prata pela dureza do pedido (`tabelas_classes.MISSAO_PAGA`), **paga do bolso de quem pediu** (a prata nunca aparece nem some:
  quem não tem, paga o que tem e deve o resto como fato bom na memória); e, em 1 de cada 4 pedidos, **a chave SEGREDO** de uma classe (a Épica cuja mãe é o caminho do papel
  dela: "ela ensina", 10 blocos de lição juntos, no salário dela).
- **O custo da falha**: o prazo vencido sem cumprir: −3 na opinião dela (um fato na memória) e o pedido fecha para sempre.
- O prêmio nunca é peça nova (a Lei do Valor e o valor da peça não mudam): é prata, opinião e a chave segredo.

## 3. Os tipos de pedido (o banco; o que o script vê e o que o Mestre julga)
| Tipo | O que se pede | Quem confere | Prazo | Dureza (a paga) |
| --- | --- | --- | --- | --- |
| entrega | uma peça da categoria N ou melhor, de um tipo (o script vê: a peça na mão do personagem passa à pessoa) | script | 21 dias | 2 |
| caca | matar N bichos de uma espécie do ermo perto (o script vê: `marca.abates`) | script | 28 | 3 |
| visita | ir a um lugar longe e voltar com a notícia (o script vê: o personagem esteve lá depois de abrir, `marca.conheceu` e o lugar) | script | 28 | 2 |
| recado | levar um recado a uma pessoa com nome de outro lugar e voltar (o Mestre julga a cena) | Mestre | 14 | 1 |
| segredo | guardar um segredo dela (uma estação sem a notícia sair; o Mestre julga) | Mestre | 91 | 2 |
| vinganca | uma luta contra quem a feriu (o Mestre julga a cena; a luta é luta de verdade) | Mestre | 28 | 4 |

LEITURA (confirmar): o recado, o segredo e a vingança são julgados pelo Mestre (`classe.py missao cumpre PID` num evento "mestre"); os outros três, o script confere.

## 4. Os verbos e onde moram
- Selado: nada no save. Aberto: `pessoa.marca.missao = {de: PID, tipo, alvo, desde, ate, paga, segredo?}` (no personagem; uma aberta por pessoa que pediu, até 3 abertas
  ao mesmo tempo) e `mundo.oculto.missoes_fechadas = [PID]` (cumpridas ou falhadas: não voltam).
- `classe.py missao` (as abertas, com a janela) · `classe.py missao cumpre PID` (confere e paga; o tipo do Mestre só pelo evento "mestre") · `classe.py missao lugar` (o segredo
  do lugar onde está, se abre). O `reconhece` do fim do ato abre as que batem (a pista vai à mesa como a oferta da classe: "Fulana confia em você e tem um pedido").
- O prazo vencido fecha no `virada` do dia (o custo da falha, no evento "classe").
- SÓ O MESTRE: os pedidos selados de quem já está perto de abrir (opinião +2 ou mais) e os segredos de lugar perto (o personagem no lugar sem o feito).

## 5. O banco (CL5 e CL12 conferem junto com as classes)
Nada abre sem a confiança e o feito; o selado não vai à mesa; a paga sai do bolso de quem pede (a prata do mundo igual antes e depois); a chave segredo chega só pelo
pedido cumprido ou pelo escrito do lugar.
