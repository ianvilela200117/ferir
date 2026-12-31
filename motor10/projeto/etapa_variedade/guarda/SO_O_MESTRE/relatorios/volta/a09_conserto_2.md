# Área 9 · conserto 2

Tudo na cópia de trabalho; `mundo/` não foi tocado, nada de commit. Os nove problemas procediam e estão consertados.

## Os nove
1. **(grave) comandos trancados por `marca.duelo`: consertado.** A marca guarda o dia do próximo desafiante, o jogo a escreve sempre e nunca apaga. `livre` passou a olhar só luta aberta, viagem, caça e descida. Irmãos: a `boca` ficava trancada para sempre naquela masmorra (agora é por descida); o preparo de ajudante em 0, que o save traz, barrava o ajudante do banco. As provas tiravam a marca à mão antes de medir; não tiram mais.
2. **(grave) o banco nunca rendia com o dono em casa: consertado.** A virada devolvia o metal da guarda à carga antes de o aprendiz trabalhar. Agora ele gasta o que você deixou com ele (`deixa metal:0 n=N`), depois a guarda, depois a sua carga se você está lá. Sem metal, diz-se. Irmãos: a guarda da oficina se perdia calada ao vender ou queimar a oficina; o que sobrava de um trato acabado (metal, madeira, peça guardada, prata devida) sumia, e agora espera no lugar.
3. **(grave) o fim da quebra calado: consertado.** Pela letra ou pelo silêncio, o fim vai ao turno, à MESA (7 dias) e ao `ver`, com a pessoa, a peça e a prata que se foram; a pergunta velha sai. Prova R14: 30 letras e 10 silêncios.
4. **várias notas numa linha da MESA: consertado.** A MESA mostra a mais pesada e diz "(e mais N: `passivas.py ver`)"; `ver` mostra as de 7 dias.
5. **o texto da meia b e c: consertado.** Diz o que custa e o que volta. Também limpei textos de outras saídas que prometiam errado ou fixavam o gênero.
6. **a herança sem vaga: consertado.** Passa só o que cabe no herdeiro, e se diz o que ficou de fora.
7. **"o desafeto também" na oferta da cadeira: consertado** (a promessa saiu do texto).
8. **a Palavra que Vale só contava missão: consertado.** Contam também a encomenda entregue e o fiado pago no prazo.
9. **a fome que leva 1 de comida: consertado.** A frase diz o que levou.

## O que a matriz no save achou além deles (tudo consertado pela raiz)
- **O Cheiro Deles nunca contava um bicho numa luta de verdade** (grave). O código lia `especie`, e a ficha da luta guarda a espécie em `bicho`. Pelo mesmo erro, matar lobo contava como matar gente na Mão que Acaba, tirava ponto da Mão que Solta, e a Cicatriz e o Fel no Sangue não viam o bicho. A prova antiga punha o campo à mão, e por isso passava.
- **O Ferro que Morre Primeiro salvava de graça** (grave) quando a peça escolhida era das que não quebram: a tela dizia que ela se partia, e ela ficava inteira. Essa peça já não serve de escudo. A peça feita sob medida para ele, que a regra promete, também não era vista: o campo lido não existe.
- **A semana inteira dos combinados se perdia** (grave) quando o inquilino da bigorna devia mais do que tinha: a gravação recusava tudo, e a perda ficava só numa nota do Mestre. A conta agora desconta o que ele já entregou, e o mesmo vale para o que se tira do celeiro.
- O custo da Cicatriz ("a coragem custa mais") nunca era cobrado: o teste de coragem do motor não diz contra quem é. Agora vale enquanto houver de pé, do outro lado, quem bata com a causa lembrada.
- A loja com menos de 100 de prata nunca pagava a Parte da Marca (1% dava zero). Paga ao menos 1, e diz quanto fica.
- Morto quem guardava a Peça que Fica, a peça ia com ele; o lugar agora põe outro no posto.
- O corvo repetia a mesma frase toda noite; diz uma vez por sinal. Devolver a moeda achada agora diz quanta prata foi.
- "O ferro não mata o pai" vale para o golpe; o sangue e o fogo que o golpe deixa continuam matando. A tela não dizia, e passou a dizer.

## A matriz (cópia do save, Ferroem como está, com todas as marcas)
Duas provas novas:
- `provas_passivas_porta.py`: **13 de 13 regras** aprendidas pelo comando (o feito nasce da luta, ou há mestre vivo) e **11 de 11 dons do corpo** contados pelo que o jogo faz; grava, relê, e olha o efeito na luta aberta por `ato.luta_nova` ou no estado gravado.
- `provas_passivas_save.py`: os **10 combinados**, em dois grupos de cinco, 60 dias ou mais pela virada inteira. Os 10 são aceitos por comando, rendem em 30 dias, dão sinal, quebram na semana certa e o fim chega à tela. Prata do mundo constante, `valida` vazio, nenhuma virada engolida.

O que foi posto na cena, para ler com o tamanho certo:
- O personagem começa com o que os combinados pedem (prata tirada de outra pessoa, metal, comida, três peças dele na vila, uma ferramenta, uma pessoa longe que lhe quer bem), e a vaga foi aberta para caberem cinco de uma vez. Sem isso, no save de hoje, a Meia recusa com a picareta que ele tem e o Ouvido recusa por não haver quem lhe queira bem longe dali.
- A quebra foi apressada (raiz velha, segundo sinal já sabido); quem a abre e a fecha é a virada.
- Os dons do corpo foram levados até o primeiro grau. Os graus 2 e 3 seguem provados com o grau posto à mão, em `provas_passivas_dons.py` e `provas_passivas_caminho.py`.
- Para a prova caber no tempo, o ensaio de caçada que o quadro de missões faz na virada (outra área) é trocado por um número fixo nas duas provas novas. Antes disso, a `save` passou inteira também com o ensaio de verdade.

## Varredura
Fora das provas, na cópia do save, quatro sementes, 1.400 comandos sorteados com gravação e relógio, 196 a 267 dias cada, em casa, noutras vilas e no ermo: 264 aceitos, 1.136 recusas limpas, nenhuma exceção, nenhuma recusa de gravação, prata do mundo constante. Achou a moeda devolvida sem dizer quanto (consertada). A vaga estava aberta nessa varredura, e só o aviso de vagas a mais foi ignorado. `symtable`: nenhum nome inexistente.

## Medidas
**Prata do ano** (Banco, Bigorna e Meia juntos, contra o mesmo ano sem combinado):

| mão e lugar | 20 sementes | com o zelo em dia, sem quebra | virada inteira, 2 sementes | sinais | perdidos no ano |
|---|---|---|---|---|---|
| justo, em casa | 6,6 | 3,5 | 7,0 | 6,4 | 2,4 |
| aperto, em casa | 7,6 | 5,8 | 6,6 | 6,7 | 3,0 |
| justo, fora | 9,6 | 7,4 | 9,6 | 6,8 | 1,9 |
| aperto, fora | 10,5 | 7,6 | 9,7 | 7,1 | 2,9 |

- **As 20 sementes não rodaram a virada inteira**, como a ordem pedia: rodaram só o mercado, a oficina, a caixa, os contratos, os casos e as passivas. Com todos os módulos, só 2 sementes couberam (75 min). As duas contas caem na faixa de 3 a 12, e a prata do mundo não muda em nenhuma.
- **A primeira coluna engana um pouco.** Ela conta como ganho a venda da oficina ao inquilino (150 de prata) e o fim da semana dela, e não desconta a oficina perdida. O que os combinados rendem de pé é a coluna do zelo. Na virada inteira, com 2 sementes, essa coluna em casa e no justo dá 2,9, um pouco abaixo de 3 (o aperto dá 5,1; fora, 7,5 e 8,0).
- **O Banco do Aprendiz sozinho dá prejuízo em prata:** de 3 a 6 por semana com o dono em casa (3 sementes). Uma peça Comum gasta 6 de prata em metal e rende uns 4. O desenho já previa que o pão do aprendiz custa, e o retorno é o ajudante, o ofício dele e as peças mandadas guardar; por isso não mudei a conta. **Fica para a coordenação decidir** se a parte da venda deve ao menos cobrir o metal.

**Força na luta** (600 pares): o maior dom sozinho dá +5,5 (teto 6); a maior soma, +8,8 (teto 10).

## Provas
Todas da área passam. Processador: `provas_passivas` 26 s, `_dons` 12 s, `_caminho` 26 s, `_renda` 56 s, `_save` 44 s, `_porta` 48 s. **Cada uma cabe em 60 s; as seis juntas levam uns 3 min e meio**, e com a máquina cheia o relógio passa disso. A tabela do ano saiu da corrida padrão da `_renda` e se pede com `ano N`; nessa prova, a maior parte dos dias vira só os módulos que tocam os combinados.

Antigas: ganchos, árvore, catálogo, evolui, materiais do mundo, sombra, luta_cli, magia e duelo passam.

**Sem resultado:** `provas_habilidades` (parou em 25 min; até ali, B0 passou, e as linhas da HB1 que conferi saem iguais ou quase iguais às do rascunho) e `provas_classes` (parou em 18 min, sem nada escrito). `provas_estrada` e `provas_caca` não rodei neste conserto; no anterior, a primeira caía na ET22 também sem a área 9, e a segunda não terminou.

## O que depende de outra área
- O fiado que vence só faz descer a Palavra que Vale quando alguém der o aviso `vencido`, que hoje nenhum módulo dá (área 11). Pagar no prazo já conta.
- O save não tem novelos (frente da alma): O Fiel da Balança foi provado com essa frente ligada.

## Limite de desenho, sem mudar
- A Mão que Solta perde 1 por morte, e Ferroem mata em quase toda luta comum. Sobe para quem segura a mão e deixa os outros se renderem; de outro jeito, é rara.

## Arquivos mexidos neste conserto
`passivas.py`, `passivas_renda.py`, `tabelas_passivas.py`, `tabelas_passivas_renda.py`, `tabelas_palavras.py` (entrada passivas), `provas_passivas.py`, `provas_passivas_dons.py`, `provas_passivas_renda.py`, regras `09_passivas.md` e `09_passivas_renda.md`. **Novos e ainda fora do git:** `provas_passivas_save.py`, `provas_passivas_porta.py` (e `provas_passivas_caminho.py`, do conserto 1).
