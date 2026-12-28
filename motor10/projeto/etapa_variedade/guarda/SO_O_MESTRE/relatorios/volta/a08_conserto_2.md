# Área 8, conserto 2

Cópia: `v/wt/a08/motor10`. Nada foi escrito em `mundo/`; nenhum comando rodou sobre o save. O alcance "no save" foi medido numa cópia em pasta temporária.

## Problema por problema
1. **GRAVE, tampa e ceva: consertado.** O rival não toca em chave com marca viva, de quem for; escolhe outro veio. O que ele tapou descansa o dobro do tempo. A tampa pode ser achada de 7 em 7 dias (1 em 10; 1 em 5 com bom coletor perto), e quem acha tira 1. O jogador é avisado quando a tampa dele é achada ou vence, e quando a ceva vence. Há comando que abre: `ativas.py abre` (mostra o preço) e `abre vai` (1 bloco), para a própria e para a alheia que ele notou; a tela e a recusa dizem o comando. Prova W20: 60 dias, dono igual; pior veio do ano 122 dias. Na cópia do save, com veios de nome postos à mão (sem eles não há o que tapar): pior 166 dias em 365, nenhuma tomada em silêncio.
   Irmãos: o chão cheio (40 marcas) jogava fora primeiro a que vencia antes, mesmo a do jogador: agora sai a do mundo. A boca fechada diz até quando. A testemunha que morre se diz.
2. **GRAVE, teste oculto: consertado.** O cabeçalho é só `teste.diz`, sem número. Ler a Água e Seguir Quem Cava falham com a mesma cara do acerto (outro ermo, outro veio, conta maior, ou o silêncio). Prova W21 nos três, passando e falhando.
3. **GRAVE, Deixar e Arrancar o Ferro: consertado.** OUTRO CAMINHO: o conserto 1 subiu os números e não bastou. Agora mudou o mecanismo: a luta PARA quando o ferro entra; o inimigo só o tira do segundo turno em diante; se o ferro não fica, a vez não se gasta e a ordem segue na ação seguinte. Os números de Deixar até caíram, e o aumento saiu de `luta.dano` (ponto que é só para cortar) para `luta.pilha`.
4. **GRAVE, Paga do Mato: consertado.** A conta diz antes se há o que refazer ou se vem matéria. A matéria sai do ermo (categoria até a da peça, valor até metade dela, mínimo 1) e espera na raiz até a próxima ida. Sem nada a dar, a peça é recusada; se no dia não há nada, responde 7 dias depois. Prova W22.
5. **Força: consertado, com uma ressalva (abaixo).** OUTRO CAMINHO: além dos números, o três vale duas rodadas; Cobrar e Choque não gastam a vez quando o golpe não entra; o Choque paga por soltura, porque o teto de +100% da pilha comia o que a tela prometia; quem tem balde e choque dá uma ordem só; a peça rachada racha em todas as partes que veste.
6. **Telas: consertado.** Prova `precos` compara "ação/ações" da tela com a tabela.
7. **Estrada: consertado.** Procura nas pontas da estrada; a conta diz o preço. Prova W23: 12 de 12, prata total igual.
8. **Ensino: consertado.** (a) aceitei o ofício e corrigi a seção 1 do livro do Mestre: **o integrador precisa confirmar**. (b) toda a lista fixa tem papel substituto; (c) o da lista serve quando não há outro do papel; (d) quem está em `nao_quebram` não ensina as de quebrar. Na cópia do save: nenhuma sem mestre, nem com todos os fixos mortos.
9. **Bancos sem `controla`: consertado.** Os bancos comandam o personagem; a parada no DOIS é contada de verdade: 29 de 29.
10. **Miudezas: consertado.** A metade é dita; a peça quebrada de mestre que soube fecha a porta; o balde cheio não gasta outra tocha; água só em povoado ou perto dela.

Nota (d), nada se gasta sem efeito: a página do Forjar Contra e a deixa `vivo` voltam se a obra se perde ou nasce sem efeito; o fôlego e a vez do Bater no Dois voltam se a conta cai; o balde não se gasta em quem não tem corpo; a conta diz qual deixa se gasta. Uma ordem `chamar` apagava a que valia antes: agora a devolve.

## Força medida (800 lutas por caso, sementes fixas, erro de uns 2 pontos, personagem comandado)
@@TAB@@

As metas passam, mas várias por pouco (têmpera +4,3 a +4,4; mal +4,2 no Adepto; leitura +4,6). Os números foram ajustados nas mesmas sementes em que são medidos: com outras sementes, um caso no limite pode cair um ou dois pontos abaixo da meta.

## O que ficou aquém ou por decidir
- **Bater no Dois sozinho dá +10,5**, acima do "até 5" do desenho, quando o inimigo conta sempre e os dois aliados foram avisados. Vem dos três golpes de graça, não dos números: baixá-los quase não mudou nada. Não mexi no mecanismo.
- **A têmpera dividida entre duas pessoas** não chega à meta (6 a 12): medi −0,4 a 0 em 2 contra 2 e +1,6 em 3 contra 3, antes dos últimos ajustes. Quem carrega a brasa seca a água. O par numa pessoa só passa.
- **O balde jogado no inimigo em chamas, sem o Choque,** piora (−2,7): apaga o fogo dele. No aliado em chamas dá +6,6.
- **A corda** não dá vitória (+0,1 e +0,4): o companheiro morre menos (33,4 para 31,8%), diferença que cabe no acaso. Amarrar passou a não gastar ação para o jogador; o robô ainda gasta.
- **As 40 uma a uma:** medi em luta as 13 de golpe. Eu Disse e Recolher a Corda só no par, porque sozinhas não funcionam; o Choque também só no par. Das de fora, as de forjar têm medida na prova; as de coletar, viajar e falar NÃO foram medidas com e sem: conferi só a conta e a chance que a tela mostra. Arrancar de Uma Vez sai a 22% no exemplo que olhei (veio de nome, mão fraca): a tela diz.

## Provas
@@PRV@@
