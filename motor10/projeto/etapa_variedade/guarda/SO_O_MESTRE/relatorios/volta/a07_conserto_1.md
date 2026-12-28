# Área 7, conserto 1

## Os 10 problemas
1. **Rédea-do-vento passava do teto (grave): consertado pela regra.** O vento leva só os 4 primeiros tiros ao todo; depois "os arcos já conhecem o vento". Dois de machado contra três arqueiras, 400 lutas: robô +9,5, oferta +9,2, inimigo lançando +10,2 (era +31). A cena entrou na grade, com os tipos `arco` e `arco e malha` e os amigos de machado.
OUTRO CAMINHO: antes se baixava o número do desvio de cada tiro; agora mudou a regra (um total de tiros), e a cena que faltava está na grade e na prova comum.
2. **Mão-de-chumbo não valia nada: consertado.** A causa era o fôlego que cada golpe pesado custava. O golpe pesado devolve o fôlego, abre a guarda uma vez por corpo, e o preço vem quando o peso larga. Na cena dela: robô +6,5, escrita +3,0, oferta −0,2; dois de machado contra três de malha: +7,2, +6,8, +3,0. No inimigo que voa fica perto de zero: é de situação, e a regra escrita diz. A tela de antes da rodada também sugeria o alvo errado; consertado.
3. **O nome escapava quando a palavra saía sem efeito: consertado,** com prova.
4. **Primeira passada do funil fraca, e frase da regra sem lastro: consertado.** Funil 16/60/400 (sobe com +5 e com +12). A frase da regra diz o que foi medido.
5. **Trovoada na chuva (grave): consertado pela regra.** O raio dela não salta. 400 lutas na chuva: 3x3 placa +4,8/+4,8/+6,5; 2x2 placa +13/+13/+16,5, com o inimigo lançando +19,8 (erro 3,5); com mais lutas ela sobe (ver o 8).
OUTRO CAMINHO: não se mexeu no dano; fechou-se a dupla contagem (o raio dela já caía em vários e ainda saltava pela regra da outra área), e a chuva entrou na grade dos três feitiços que ela muda.
6. **O companheiro virado matava (grave): consertado.** Quem cai pela mão dele fica caído e firme, por ferro ou feitiço; 60 casos na prova.
7. **Frase de segredo na linha 110: consertado.** Foi para o arquivo do Mestre.
8. **A grade não tinha tempo, e o fundo nunca correu de uma vez: consertado.** A chuva entrou na grade. São 348 cenas, 492 nos três feitiços que a chuva muda. A saída está em `regras/07_grade_SO_O_MESTRE.txt`: 19.716 medidas, 597.967 lutas, **nenhuma acima do teto de +20, contados os dois erros de folga**. O `fundo` final correu de uma vez sobre o código final, mas leu de um diário as cenas da grade já medidas em partes (a máquina foi religada duas vezes); as dos dois feitiços que mudaram depois foram todas remedidas, e a luta dos outros não mudou.
OUTRO CAMINHO: a grade nova achou o que nenhuma cena escolhida mostrava. A hora-emprestada dava +26,8 a quem a dava a arqueiro no meio de arqueiros. Regra nova: ela dobra só o golpe corpo a corpo; a maior agora é +15,5. E quem luta sem ordem perdia até 11 pontos lançando o carrapicho em quem só vinha andando; agora só o lança em quem salta ou está para fugir, e a cena dele vale o mesmo.
As que ficam mais altas, repetidas com dado novo: trovoada 2x2 placa na chuva, na mão de quem lança tudo o que a tela oferece, +19,6 e +20,2 (1500 lutas cada, erro 1,7) e +21,1 (1000, erro 2,2): está **no teto**, dentro do erro, sem folga. Sombra 1x1 arqueira +17,0, +17,2 e +19,7. O resto, até +17,2.
9. **Sombra-a-sombra, 1x1 arqueira: não passa do teto.** Com dado novo, no nível 50: +14,9/+15,2/+15,2 e +19,7 (1000 lutas), +17,2 e +17,0 (1500). Na grade, com 400 lutas, sai +23 (erro 2,5): a amostra pequena sobe. A cena está na grade.
10. **Voz-de-dentro às cegas na abertura: consertado.** O sinal do rosto aparece já na abertura, e a chance, na linha. Com prova.

## As lições das outras áreas (matriz nova, EV13)
18 comandos do mundo x 8 situações (casa, ermo, viagem, preso, em luta, outro longe, outro morto, dono morto). Achou e consertou:
- `bate`, `fecha` e a `pergunta` paga gastavam sem avisar: agora dizem o preço, a chance e a perda, e só o `vai` faz. A prova de chão gastava uma pedra de feitiço sem dizer qual: agora pede o nome.
- A chance do `bate` ignorava o corpo cansado e o meio dado: agora é a conta do dado (dita 93,5%, rolada 94,4%).
- Moeda quente presa por 91 dias quando a pessoa morria; quatro estacas que fechavam a casa para sempre se uma sumia ou se o dono morria: as duas têm saída.
- Dois feitiços não tinham caminho nenhum no jogo, e num mundo gerado do zero outros quatro também não: agora os 26 têm, com prova.
- O vaso de resto rachava sem aviso: agora pergunta antes.
- A luta do jogador entra pela porta de verdade (`ato.luta_nova`), e toda opção da tela é aceita como está escrita: EV8.

## Provas
- `provas_elementos_var.py`: 33 de 33, em 59 s de processador (com a máquina cheia passa de 60). Para caber, cortei amostra da versão curta, sem mudar meta: 56 comandos em vez de 120, 240 lutas sorteadas em vez de 400, primeira passada de 5 lutas em vez de 6, e cinco cenas a menos; as grandes ficam no `fundo`. `provas_elementos.py`: 106 de 106.
- Antigas: `ganchos`, `magia`, `magia5`, `mare`, `feiticos` passam. `reacoes`, `estados_var`, `leitura`, `ceu` e `acertos` têm falhas, e são **as mesmas, uma a uma, na cópia sem a área 7** (HEAD): não vêm daqui, e não mexi nelas.
- Varredura de nomes que não existem: limpa, e virou prova (EV12). Comandos de verdade em mundo temporário: 3 dados x 260 antes dos consertos do EV13 e 1 x 260 depois, limpos; a versão curta (56) corre na prova comum.

## O que fica
- As quatro obras contra magia (prego, vaso, estaca, soleira) nascem da forja da área 4: sem ela no jogo, não há como fazê-las. É do integrador conferir.
- Estaca chumbada na pedra ainda pode ser levada por ladrão de estrada (o roubo é de outra área); agora ao menos a casa se abre e nada fica preso.
- Deslize meu: rodei uma vez `elementos.py resto ferro vai com=x` na cópia de trabalho; o programa recusou e o save ficou igual (`git status` do mundo vazio).
