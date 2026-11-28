# Conserto B da conferência da fase 3 no save do Dia 59: o nível e as frases

As notas deste conserto (B1 a B6), para quem junta os quatro consertos levar ao DESENHO 12.5 e ao MUDANCAS. Tudo foi reproduzido antes numa cópia do save do Dia 59 com a
entrada 3, no código do f4b46f3, e conferido depois no código novo: a frase do ato contra o `nivel.py ver` (e o PV contra o `tabelas.pv_max`). Os dados da forja e da
masmorra foram fixados com o invólucro dos conferentes (`dado_fixo.py`, só na cópia de teste); o Pé de Estrada, que não vale neste mundo, foi posto a valer só no teste
(`dons.feitos_vale` trocado em memória; a crônica não muda).

**B1 · "por pôr" quando a ordem já pôs o ponto.** A frase da subida (`nivel.diz_subida`) contava os pontos por pôr somando os da subida, sem tirar o ponto que a ordem do par
(ou o molde) já tinha posto no mesmo evento: dizia ao mesmo tempo "o ponto foi para Vigor, pela sua ordem" e "por pôr: 1 ponto", e o `poe` recusava. Agora a frase conta pelo
`_sim`, como o gravador (o ponto do `atributos.X soma` gasta os pontos e o par; no Couro de Bigorna, dois), e a pessoa simulada leva também os atributos e os postos do evento.
Provado nos cinco casos (a obra com ordem, a obra sem ordem, a nota da missão com ordem, o cânone com ordem, o Sangue Largo com Vigor 99): a frase diz o mesmo que o
`nivel.py ver` (no Sangue Largo, "1 ponto", e não "2"). Leitura: a do item (o conserto testado da conferência).

**B2 · a experiência do feito primeiro fora da frase.** O feito primeiro dá a experiência da região (50 na régua) no mesmo evento do ato, e podia fechar o nível; a saída só dizia
a experiência do ato ("+40 (80 de 100)" quando ele já estava no nível 6 com 20). Agora é UMA frase sobre toda a experiência do evento, calculada antes do aplica: na obra
(`oficio._dons_da_obra`: `diz_subida(x + fe)` no lugar da linha da obra), na luta (`dons.volta`: `diz_subida(x + ef_f)`; diz_subida, e não frase, porque o "acordou" já sai),
na chegada (`viagem.chega`: "o lugar novo e o feito: +50 de experiência ..."), na venda do Nome de Praça (`mercado.vender_peca`) e na volta do fundo (`masmorra.sair`, dentro
do `fim`, antes do `ato.passa` aplicar: depois contaria em dobro). Escolha do conserto (o texto não dizia a ordem): na obra e na luta a frase fica onde a do ato ficava (antes do
"algo mudou"); na venda e na volta do fundo, onde o ato não dá experiência própria, ela vem depois do "algo mudou", que diz de onde ela veio. Provado: nível 5 com 40 e a
primeira peça de 4 efeitos ("+80 (20 de 100); ★ SUBIU AO NÍVEL 6"), nível 8 com 90 ("+60 (50 de 100)"), a luta do Ferro Não Matou com 50 ("+80 (30 de 100)") e com 70
(saindo: "+40 (10 de 100)"; vencendo: "+80 (50 de 100)"), a venda, a volta do fundo e a chegada; a obra sem feito e a chegada sem feito saem iguais a antes, letra por letra.
No banco: DN7 (`_frase_da_obra_com_feito`), que falha no código de antes.

**B3 · a frase que some na masmorra e no encanto.** O grau de manha que nasce lá dentro (o bloco que fecha com o treino de quem procurou, escutou, andou escondido; abrir uma
fechadura; desarmar uma armadilha) e a peça de encanto feita pela forja (o amuleto, o foco: `oficio._remata_forja`) subiam o nível calados. Agora, no padrão do encanto.py:
os efeitos de experiência ficam guardados, a frase sai do `nivel.frase` antes do aplica e vai à saída, só do jogador. Na masmorra, a linha é a dos outros graus
("MAESTRIA: Ferord chega a Iniciante em manha (+20 de experiência (15 de 100); ★ SUBIU AO NÍVEL 7; ...)."), por um ajudante só (`masmorra._frase_manha`). Escolha do
conserto: a linha do grau sai sempre que o jogador ganha um grau de manha lá dentro, com a frase quando há experiência (antes, o grau de manha da masmorra já era calado, e
uma frase de experiência sem o grau não diria de onde veio). Provado na linha de comando: o bloco (nível 6 com 95 → 7 com 15), abrir com o grampo uma fechadura Rara e
desarmar um dardo Raro (Treinado com os blocos do Mestre: o feito firma o Mestre, nível 5 com 95 → 6 com 35) e o amuleto Comum (5 com 95 → 6 com 5). No banco: DN7
(`_frase_do_bloco`, `_frase_do_amuleto`), que falham no código de antes.

**B4 · dois graus de uma vez.** Nos laços de sobe (`ato._sobe_maestria`, `oficio.sobe`, `caca.sobe`, `mercado.sobe`, `magia_mundo.sobe`), cada grau tem o seu evento, e o texto do
segundo trocava o do primeiro: sumia o grau de antes e a subida que ele fechou. Agora as frases de cada grau se juntam (". MAESTRIA: Iniciante em espada. MAESTRIA: Treinado
em espada (...)") e a experiência dos graus sai numa frase só, uma vez, contada da pessoa de antes do primeiro evento (`nivel.frase_de`: o registro de antes não muda, porque o
aplica o troca em vez de mexer nele). De quebra, a nota "falta o feito" ou "o talento para" que vinha depois de um grau ganho na mesma chamada também não apaga mais o grau:
vem depois dele. Com um grau só, a saída é a de antes, letra por letra. Provado nos cinco laços (espada, couro, caça, comércio, cura): "+80 de experiência (75 de 100); ★ SUBIU AO
NÍVEL 6; por pôr: ...", igual ao `nivel.py ver`.

**B5 · o PV acompanha o máximo.** LEITURA DO MESTRE: quando a subida levanta o PV máximo (2 × Vigor + nível ÷ 4), o PV atual sobe o mesmo tanto, no mesmo evento: o quarto de PV
a cada 4 níveis (no `nivel.sobe`, logo depois do nível) e os 2 de PV de cada ponto posto em Vigor, pela ordem ou pelo molde do NPC (`_poe_sozinho`), pelo `poe` e pelo `par`
(`_poe_sozinho_todos`), como o Sangue Largo do talento já fazia. O gravador corta no máximo, então nunca passa dele. O evento do Mestre que põe nível ou atributo à mão não é
subida e não mexe no PV. Escrito no REGRAS 1.2 (onde mora o quarto de PV) e 31.2. Provado: de vida cheia, a ordem, o `poe` e o `par` deixam "PV 113/113"; ferido (71), sobe
a 73/113; o quarto do nível 8, 112/112 cheio e 72/112 ferido; o NPC pelo molde sobe 3 (o quarto e o Vigor). Botão para voltar: `nivel._pv_do` devolver `[]` (o Vigor) e tirar o
`_pv(...)` do `nivel.sobe` (o quarto).

**B6 · o ponto preso do Couro de Bigorna.** Com o Couro, o ponto em Força ou Agilidade custa dois; com um ponto só do par Agilidade·Força, nada cabe até o nível seguinte, e a MESA
perguntava assim mesmo. Agora `nivel.preso` reconhece o caso (o Couro, ponto por pôr, nenhum atributo cabe agora, e Força ou Agilidade caberiam com mais um ponto) e a linha do
nível diz "1 ponto em Agilidade ou Força espera o próximo nível (o Couro de Bigorna: Força e Agilidade custam dois)", sem "PONTOS POR PÔR": não vira pergunta. Escolha do
conserto: a mesma frase sai na frase da subida e nas respostas do `poe` e do `par` ("Ainda: ..."), para nenhuma das quatro convidar a uma pergunta sem resposta. No nível
seguinte, os dois pontos voltam a ser pergunta, e Força (dois pontos) gasta os dois pares, como o gravador já fazia. Escrito no REGRAS 31.2 e 31.12 e no GUIA_MUNDO (o ponto
preso não vira pergunta). Botão para voltar: `nivel.preso` devolver `False`.

O REGRAS 31.12 diz também, agora, que a frase é uma só sobre toda a experiência do evento (B2), que os graus de uma vez saem juntos (B4) e onde a frase sai de novo (a peça de
encanto e a manha lá dentro da masmorra: B3).
