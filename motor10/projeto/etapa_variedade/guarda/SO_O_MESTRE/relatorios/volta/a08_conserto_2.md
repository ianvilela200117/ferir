# Área 8, conserto 2

Cópia: `v/wt/a08/motor10`. Nada foi escrito em `mundo/`; nenhum comando rodou sobre o save. O alcance "no save" foi medido numa cópia em pasta temporária.

## Problema por problema
1. **GRAVE, tampa e ceva: consertado.** O rival não toca em chave com marca viva, de quem for; escolhe outro veio. O que ele tapou descansa o dobro do tempo. A tampa pode ser achada de 7 em 7 dias (1 em 10; 1 em 5 com bom coletor perto), e quem acha tira 1. O jogador é avisado quando a tampa dele é achada ou vence, e quando a ceva vence. Há comando que abre: `ativas.py abre` (mostra o preço) e `abre vai` (1 bloco), para a própria e para a alheia que ele notou; a tela e a recusa dizem o comando. Prova W20: 60 dias, dono igual; pior veio do ano 122 dias. Na cópia do save, com veios de nome postos à mão (sem eles não há o que tapar): pior 166 dias em 365, nenhuma tomada em silêncio.
   Irmãos: o chão cheio (40 marcas) jogava fora primeiro a que vencia antes, mesmo a do jogador: agora sai a do mundo. A boca fechada diz até quando. A testemunha que morre se diz.
2. **GRAVE, teste oculto: consertado.** O cabeçalho é só `teste.diz`, sem número. Ler a Água e Seguir Quem Cava falham com a mesma cara do acerto (outro ermo, outro veio, conta maior, ou o silêncio). Prova W21 nos três, passando e falhando.
3. **GRAVE, Deixar e Arrancar o Ferro: consertado.** OUTRO CAMINHO: o conserto 1 subiu os números e não bastou. Agora mudou o mecanismo: a luta PARA quando o ferro entra; o inimigo só o tira do segundo turno em diante; se o ferro não fica, a vez não se gasta e a ordem segue na ação seguinte. Os números de Deixar até caíram, e o aumento saiu de `luta.dano` (ponto que é só para cortar) para `luta.pilha`.
4. **GRAVE, Paga do Mato: consertado.** A conta diz antes se há o que refazer ou se vem matéria. A matéria sai do ermo (categoria até a da peça, valor até metade dela, mínimo 1) e espera na raiz até a próxima ida. Sem nada a dar, a peça é recusada; se no dia não há nada, responde 7 dias depois. Prova W22.
5. **Força: consertado, com uma ressalva (abaixo).** OUTRO CAMINHO: além dos números, o três vale duas rodadas; Cobrar e Choque não gastam a vez quando o golpe não entra; o Choque paga por soltura, porque o teto de +100% da pilha comia o que a tela prometia; quem tem balde e choque dá uma ordem só (molha e bate na mesma ação); a peça rachada racha em todas as partes que veste.
6. **Telas: consertado.** Prova `precos` compara "ação/ações" da tela com a tabela.
7. **Estrada: consertado.** Procura nas pontas da estrada; a conta diz o preço. Prova W23: 12 de 12, prata total igual.
8. **Ensino: consertado.** (a) aceitei o ofício e corrigi a seção 1 do livro do Mestre: **o integrador precisa confirmar**. (b) toda a lista fixa tem papel substituto; (c) o da lista serve quando não há outro do papel; (d) quem está em `nao_quebram` não ensina as de quebrar. Na cópia do save: nenhuma sem mestre, nem com todos os fixos mortos.
9. **Bancos sem `controla`: consertado.** Os bancos comandam o personagem; a parada no DOIS é contada de verdade: 29 de 29.
10. **Miudezas: consertado.** A metade é dita; a peça quebrada de mestre que soube fecha a porta; o balde cheio não gasta outra tocha; água só em povoado ou perto dela.

Nota (d), nada se gasta sem efeito: a página do Forjar Contra e a deixa `vivo` voltam se a obra se perde ou nasce sem efeito; o fôlego e a vez do Bater no Dois voltam se a conta cai; o balde não se gasta em quem não tem corpo; a conta diz qual deixa se gasta. Uma ordem `chamar` apagava a que valia antes: agora a devolve.

## Força medida, com as tabelas finais (personagem comandado)
Na volta, medi com sementes que nunca tinham sido usadas, e quatro metas que "passavam" caíram: têmpera, mal, conta (passava do teto) e leitura; depois também a corda e o ferro sem outra arma. Subi ou baixei números e medi de novo. Mudou de mecanismo: quem tem balde e choque molha e bate na mesma ação; Tomar o Mal não gasta fôlego; Recolher a Corda não gasta ação; quem deixa o ferro sem outra arma e sabe arrancar, arranca na ação seguinte; o Dois perdeu o bônus de acerto.

Sementes de sempre, 800 lutas por caso (erro de uns 2 pontos):
```
ok    a conta: conta_tres sozinha  [53.0→55.2% (+2.2; de +0 a +15)]
ok    a conta: bate_dois sozinha  [53.0→62.1% (+9.1; de +0 a +15)]
ok    a conta: o par, Adepto  [53.0→65.4% (+12.4; de +4 a +15)]
ok    a conta: o par, Grão-Mestre  [53.0→65.2% (+12.2; de +4 a +15)]
ok    a leitura: canta_golpe sozinha  [50.6→53.1% (+2.5; de +0 a +15)]
ok    a leitura: o par, Adepto  [50.6→58.5% (+7.9; de +4 a +15)]
ok    a leitura: o par, Grão-Mestre  [50.6→61.2% (+10.6; de +4 a +15)]
ok    a corda: o par, grau 2  [50.1→50.5% (+0.4; de +0 a +15)]
      (o companheiro morto no fim: 33.4→31.2%; cabe no acaso)
ok    a corda: o par, grau 5  [50.1→50.6% (+0.5; de +0 a +15)]
      (o companheiro morto no fim: 33.4→30.9%; cabe no acaso)
ok    a têmpera, contra placa: o par, Adepto  [63.4→70.1% (+6.8; de +4 a +15)]
ok    a têmpera, contra placa: o par, Grão-Mestre  [63.4→71.4% (+8.0; de +4 a +15)]
ok    a têmpera, contra couro  [75.9→75.9% (+0.0; de +0 a +2)]
ok    o balde sozinho, no aliado em chamas  [57.2→63.9% (+6.6; de +0 a +15)]
ok    o ferro, em duelo, com outra arma no cinto: deixa_ferro sozinha  [50.6→55.0% (+4.4; de +0 a +15)]
ok    o ferro, em duelo, com outra arma no cinto: o par, Adepto  [50.6→63.8% (+13.1; de +4 a +15)]
ok    o ferro, em duelo, com outra arma no cinto: o par, Grão-Mestre  [50.6→64.6% (+14.0; de +4 a +15)]
ok    o ferro, em duelo, o par sem outra arma  [50.6→58.2% (+7.6; de +0 a +15)]
ok    arrancar sozinho, a seta que ele já traz  [50.6→53.4% (+2.8; de +0 a +15)]
ok    o mal: toma_mal sozinha  [43.0→49.4% (+6.4; de +0 a +15)]
ok    o mal: o par, Adepto  [43.0→49.8% (+6.8; de +4 a +15)]
ok    o mal: o par, Grão-Mestre  [43.0→51.4% (+8.4; de +4 a +15)]
ok    cobrar sozinho, dois males no alvo  [60.6→66.9% (+6.2; de +0 a +15)]
ok    cobrar sozinho, dois males, Grão-Mestre  [60.6→67.5% (+6.9; de +0 a +15)]
ok    o rebite, contra placa de mão conhecida  [29.1→34.1% (+5.0; de +0 a +15)]
```
Sementes de 200000 em diante, 1600 lutas:
```
ok    a conta: conta_tres sozinha  [53.4→57.1% (+3.7; de +0 a +15)]
ok    a conta: bate_dois sozinha  [53.4→61.7% (+8.2; de +0 a +15)]
ok    a conta: o par, Adepto  [53.4→64.2% (+10.8; de +4 a +15)]
ok    a conta: o par, Grão-Mestre  [53.4→64.2% (+10.8; de +4 a +15)]
ok    a têmpera, contra placa: o par, Adepto  [59.9→68.5% (+8.6; de +4 a +15)]
ok    a têmpera, contra placa: o par, Grão-Mestre  [59.9→68.8% (+8.9; de +4 a +15)]
ok    a têmpera, contra couro  [75.0→75.0% (+0.0; de +0 a +2)]
ok    o balde sozinho, no aliado em chamas  [57.6→61.1% (+3.4; de +0 a +15)]
ok    o mal: toma_mal sozinha  [43.6→48.8% (+5.2; de +0 a +15)]
ok    o mal: o par, Adepto  [43.6→48.9% (+5.3; de +4 a +15)]
ok    o mal: o par, Grão-Mestre  [43.6→49.9% (+6.3; de +4 a +15)]
ok    cobrar sozinho, dois males no alvo  [63.0→68.1% (+5.1; de +0 a +15)]
ok    cobrar sozinho, dois males, Grão-Mestre  [63.0→69.0% (+6.0; de +0 a +15)]
ok    o rebite, contra placa de mão conhecida  [27.3→31.4% (+4.1; de +0 a +15)]
FALHA a leitura: canta_golpe sozinha  [51.6→51.3% (-0.3; de +0 a +15)]
FALHA a leitura: o par, Adepto  [51.6→53.9% (+2.3; de +4 a +15)]
ok    a leitura: o par, Grão-Mestre  [51.6→56.2% (+4.6; de +4 a +15)]
```
Sementes de 300000 em diante, 1600 lutas (o ferro com os números finais; a leitura não mudou entre as duas):
```
ok    a leitura: canta_golpe sozinha  [52.4→52.5% (+0.1; de +0 a +15)]
ok    a leitura: o par, Adepto  [52.4→58.2% (+5.8; de +4 a +15)]
ok    a leitura: o par, Grão-Mestre  [52.4→60.5% (+8.1; de +4 a +15)]
ok    o ferro, em duelo, com outra arma no cinto: deixa_ferro sozinha  [52.4→56.3% (+3.9; de +0 a +15)]
ok    o ferro, em duelo, com outra arma no cinto: o par, Adepto  [52.4→61.3% (+8.8; de +4 a +15)]
ok    o ferro, em duelo, com outra arma no cinto: o par, Grão-Mestre  [52.4→63.0% (+10.5; de +4 a +15)]
ok    o ferro, em duelo, o par sem outra arma  [52.4→57.5% (+5.1; de +0 a +15)]
ok    arrancar sozinho, a seta que ele já traz  [52.4→52.9% (+0.4; de +0 a +15)]
ok    a corda: o par, grau 2  [50.7→51.0% (+0.3)]; grau 5  [50.7→51.2% (+0.6)]; o companheiro morto: 31.6→31.7% e 31.8%
```

## O que ficou aquém ou por decidir
- **Bater no Dois sozinho dá +8 a +9**, acima do "até 5" do desenho, quando o inimigo conta sempre e os dois aliados foram avisados. Vem dos três golpes de graça, não dos números: baixá-los quase não mudou nada. Não mexi no mecanismo.
- **A têmpera dividida entre duas pessoas** não chega à meta (6 a 12): medi −0,4 a 0 em 2 contra 2 e +1,6 em 3 contra 3, antes dos últimos ajustes. Quem carrega a brasa seca a água. O par numa pessoa só passa.
- **O balde jogado no inimigo em chamas, sem o Choque,** piora (−2,7): apaga o fogo dele. No aliado em chamas dá +6,6.
- **A leitura (Eu Disse e Cantar o Golpe) está no limite:** o par Adepto deu +7,9, +2,3 e +5,8 nas três medidas (a média, pesada, +4,8, sobre a meta mínima de 4). Uma das três fica abaixo da meta. Cantar o Golpe sozinho é quase nulo (+2,5, −0,3 e +0,1).
- **A corda é neutra:** +0,3 a +0,6, e o companheiro NÃO morre menos (nas sementes de sempre parecia; em 1600 lutas novas, igual). A prova já não exige isso: só mostra o número. Vale pelo que faz na cena, não pela vitória.
- **As 40 uma a uma:** medi em luta as 13 de golpe. Eu Disse e Recolher a Corda só no par, porque sozinhas não funcionam; o Choque também só no par. Das de fora, as de forjar têm medida na prova; as de coletar, viajar e falar NÃO foram medidas com e sem: conferi só a conta e a chance que a tela mostra. Arrancar de Uma Vez sai a 22% no exemplo que olhei (veio de nome, mão fraca): a tela diz.

## Provas
- `provas_ativas_mundo.py`: tudo certo, com a W26 nova. `provas_ativas.py`: 0 falhas (parada no DOIS 29 de 29). Cada uma com menos de 60 s de processador; no relógio passam disso quando a máquina está cheia (70 a 149 s a do mundo).
- 250 lutas com ordens sorteadas, sementes novas: nenhuma quebra. Varredura de 260 comandos em 3 sementes, 424 a 494 dias: nenhuma quebra, prata igual (feita antes dos últimos ajustes de luta; a curta, W18, foi feita depois).
- Antigas: ganchos 112/112, porta 14/14, coletor 12/12, materiais 37/37, materiais_mundo 125/125, caça e coleta 40/40 (N=40). luta_cli LC1 a LC6 passam e coleta_fx não mostrou falha, mas não vi o código de saída das duas. **habilidades: 27 de 28; falha a HB1 A RÉGUA** (com 400 lutas), que já falhava sem a área. A caça e as habilidades correram enquanto eu fazia os últimos ajustes de números; as outras, antes deles.

## Uso numa cópia do save de verdade (pedido do coordenador)
Pasta temporária, com o personagem como ele está; só acrescentei as habilidades e o material.
- **Recusas:** `marca.duelo` não é lida por esta área. `marca.viagem` e `marca.caca` estão lá como vazias e são lidas assim. Tentei os 24 gestos de fora da luta. Recusas todas da regra (o ermo vizinho é mata, não serra; falta ceva; falta um sim de hoje; a peça tem de ser alheia e Incomum). Por isso 11 não chegaram a agir ali, e só as provas da área os cobrem: Quebrar para Ler, Nascer Cru, Bater e Escutar, Arrancar de Uma Vez, Tapar a Boca, Ler a Água, Tirar Vivo, Esperar na Curva, Pagar com Notícia, Levantar e Ir, Testemunha.
- **Luta:** aberta pelo `ato.py` na cópia, o Balde agiu e as outras ordens recusaram com a frase certa. Na luta real só o Balde chegou a agir; as demais, só nos bancos.
- **Virada: havia o mesmo erro, consertado.** A frase (tampa achada, ceva vencida, brasa morta) ficava dois dias e só as quatro últimas: numa viagem de dez dias se perdia calada. Agora fica até a MESA do turno seguinte mostrá-la (até 20). Provado na cópia pela MESA inteira e na W26.
