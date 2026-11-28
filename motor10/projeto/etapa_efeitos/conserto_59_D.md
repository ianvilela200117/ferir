# O conserto D da conferência da fase 3 no save do Dia 59: o mundo e o resto

A conferência rodou a fase 3 numa cópia do save de verdade (o do Dia 59, com a `estado.py entrada 3`). Este conserto pega os achados do mundo (as medidas, os rivais, as missões, as
alcunhas, o diretor, a mesa do Mestre) e dois do banco e do texto. Cada item foi reproduzido antes do conserto (com o código do f4b46f3, numa cópia à parte) e conferido depois,
na mesma reprodução, numa cópia do save do Dia 59 com a entrada. Quem junta os quatro consertos integra estas notas no DESENHO 12.5 e no MUDANCAS.

**D1, a medida nos fatos do turno.** O evento semanal "medida" (a conta das feridas e das estradas, e o sinal da estação) entrava nos fatos do turno do RETOMAR ("Dia 64,
madrugada: as medidas do mundo (a semana)"). Agora o tipo `medida` está em `tabelas_mundo.MUNDO_SOZINHO`: é o mundo andando sozinho, como a virada, a semana e o rival. A notícia do
sinal segue pelas notícias. Provado: andando o mundo até o Dia 66 e fechando o turno, a linha some do RETOMAR (antes, linha 14). Para voltar: tirar `'medida'` da tupla.

**D2, as pistas e os feitos primeiros para o Mestre.** As pistas dos dons raros (o campo `pista=` do `tabelas_dons.RAROS`) não saíam em lugar nenhum, e o `dons.py mestre` não dizia o
que cada feito primeiro pede. Agora a linha dos feitos primeiros diz, de cada aberto, "o primeiro a ..." (o `o_que` da tabela), e de cada fechado, o dono; o comando `dons.py mestre`
(e `mestre todos`) traz ainda uma linha com o que pediam os já fechados ("O Laço de Núcleo, o primeiro a forjar uma peça com o núcleo de um bicho que ele mesmo matou (de Louorina)") e
termina com a pista de cada dom raro, para o Mestre usar como boato, uma de cada vez (DESENHO 7.5 e 7.10: o feito que falta anda como pista, nunca como lista). A MESA mostra no SÓ O
MESTRE a mesma primeira linha (ela vem do `dons.so_mestre`); a dos fechados e as pistas ficam só no comando (`so_mestre(..., pistas=True)`). A escolha, medida: com o "o primeiro a"
de todos os sete na MESA, a MESA e o RETOMAR do robô mudo no dia 90 (o ROBÔS do `provas_ano`) davam 22.052 bytes, acima dos 22.000 da meta; só com os abertos, 21.921 (antes do
conserto, 21.570). A parte do jogador da MESA não muda por este item (a MESA do Dia 59 antes e depois difere em duas linhas: a dos feitos, no SÓ O MESTRE, e o texto da m0030 no
quadro, que é o D5).

**D3, os dois fatos filtrados pelo nome.** O `diretor.dois_fatos` ("dois fatos que não tocam o personagem") filtrava procurando o id `eu` no texto: deixava passar a notícia do próprio
Ferord ("dizem que Ferord é agora O Pé Mais Andado") e tirava toda notícia com "eu" dentro de uma palavra ("seu", "deu", "morreu": 7 notícias no save). Agora filtra pelo nome do
personagem (`E['gente'][pid]['nome']`). Provado no mundo do Dia 93 de antes: a notícia de Ferord sai da lista e "Acham um corpo sem sangue em Souto Negro (Irino morreu)" entra.

**D4, os rivais andam estradas (LEITURA DO MESTRE).** A medida das estradas só contava o personagem (a gente do mundo nunca gravava `marca.andou`), e o sinal "O Pé Mais Andado" saía de
graça para Ferord no fim da estação, com as 2 estradas que ele andou antes da regra. A leitura do Mestre: os rivais andam estradas. No `rivais.resolve`, quando o plano leva o grupo a
um lugar, as estradas do caminho mais curto (`regiao.caminho`) da casa de quem comanda até o destino entram em `marca.andou` de cada um do grupo, no evento que fecha o plano (o "volta
para casa", o mesmo que tira o `marca.plano`). O destino (`rivais.destino`) é o alvo do plano: a masmorra; o ermo do chefe; a missão (a masmorra que se limpa, a toca da horda, onde
está o dono da frente ou o dragão, o ermo da caça, o lugar que se investiga). Se o destino não fica numa ponta de estrada (as pontas são os lugares de povo), vale o lugar de povo da
região dele (`noticias.origem`). Não dá experiência nem conta como primeira chegada (nada em `marca.conheceu`): é só a conta das estradas. As escolhas deste conserto, onde a leitura
não dizia: (a) a forja do núcleo leva o grupo à capital, e conta ("quando o plano leva o grupo a um lugar"); (b) o descanso e a caça para viver ficam em casa (a caça para viver vende
no estoque do próprio lugar: não há estrada); (c) o caminho conta mesmo quando o plano falha ou o alvo já não está lá (o grupo andou até lá); (d) o caminho é medido antes do plano
mexer no mundo. Dois efeitos de lado, coerentes com o mundo e ditos aqui: o `viagem.conhecidos` lê as pontas das estradas andadas, então o rival que um dia viajar com o personagem já
conhece os lugares aonde o plano o levou (não ganha os 10 da primeira chegada lá); e o feito primeiro "andar todas as estradas do mapa" segue conferido só na chegada da viagem (o plano
sozinho não o dá). Provado: o mundo andado do Dia 59 ao 93 com Ferord parado (comer, esperar 3, comer, dormir 3, em laço). Antes: só `eu` tinha estradas, e no Dia 92 a notícia "dizem
que Ferord é agora O Pé Mais Andado (as estradas andadas: 2)". Depois: no Dia 92 Raul lidera com 5 estradas (Ernesto, Aerion e Drastum com 3; Ferord com 2; Lesoril e Nynena com 1)
e leva o sinal ("dizem que Raul é agora O Pé Mais Andado"); `dons.py ver` de Ferord não mostra sinal nenhum. O botão: `tabelas_dons.MEDIDA_ESTRADAS_RIVAIS` (False volta à conta só do
personagem). Escrito no REGRAS 31.9.

**PARA O MESTRE: o que a prova do D4 e do D6 achou, e não entrou (o grupo do rival não vai junto).** Andando o mundo, o grupo do plano do rival é, quase sempre, só quem comanda: no
`rivais.virada`, quem vai junto (o plano `junto`, que vence no mesmo dia) e vem antes de quem comanda na lista da gente resolve sozinho e volta para casa; quando o plano de quem comanda
se resolve, o grupo já não está nele (no Dia 61 do save, Mendo, Dora e Herelino voltaram para casa antes de Lesoril resolver a m0032). Assim a conta da luta, o risco, a experiência do
plano (a do `_xp_plano`, que já existia, e a do D6) e as estradas do D4 ficam só com quem comanda, contra o REGRAS 24.1 ("a guilda vai junto") e 31.1 ("para cada um do grupo"). É de antes
da fase 3. O conserto foi feito e medido (uma função `espera_quem_comanda` no `rivais.virada`: o plano `junto` não se resolve sozinho enquanto quem comanda está vivo com o plano do mesmo
dia; o `resolve` de quem comanda o leva): com ele, o grupo de Lesoril anda as estradas e o de Taskin (Laura, Jorarino, Quirino) também; mas ele mexe no equilíbrio dos rivais (o grupo luta
junto, e quem vai junto também morre), e o banco do ano cai no AN4 (as peças Épicas ou maiores em mãos vivas não caem em 13 de 20 anos; a meta pede 14, e o motor de agora dá 14, na beira).
Por isso NÃO entrou: o D6 e o D4 valem para o grupo que está no plano quando ele se resolve (o `resolve` direto, ou quem vem depois de quem comanda na lista). Fica para o Mestre: juntar
esse conserto e reafinar o AN4 (ou a morte de quem vai junto), ou deixar como está.

**D5, a m0030 que não se cumpria.** A missão 'limpar' contra a frente da horda (a f02, que se barra pelo covil) tem como alvo a espécie (`goblin`), e o `missoes.confere` procurava
`E['lugares']['goblin']`: nunca se cumpria (a entrega dava "ainda não foi limpa"; quem a tomasse perdia no prazo). É de antes da fase 3, mas pesa na pergunta 2c do turno 20. O conserto:
`missoes.toca` reconhece a missão (limpar, alvo que não é lugar, frente com barra `covil`; devolve a frente, o ermo da toca e a espécie). O `confere` dá a missão por cumprida quando o dono
da frente caiu (`not frentes.vivo_dono`) ou a frente foi barrada, E a pessoa (ou o grupo dela, nos eventos em que ela estava) tomou parte: matou da espécie desde que tomou (`_abates > 0`)
ou estava no evento em que o chefe ou as cabeças da toca caíram (`_na_queda`: o covil desfeito ou sem chefe, as cabeças da espécie que saem da contagem do ermo). O texto (`missoes.texto`):
"limpar a toca dos goblins do Souto das Águas, até o chefe da toca" (o nome do covil, ou o da tabela se o covil já caiu, e o ermo). Provado: `missoes.py toma m0030`, o evento do Mestre
(o covil desfeito e 15 goblins a menos, com Ferord no evento), `missoes.py entrega m0030`: paga 52 (7 → 59 de prata), fama +5 e +40 de experiência no nível 5; com as cabeças postas a
zero (sem abate somado) e Ferord no evento, também; sem Ferord no evento, "a toca caiu, sem você"; com a toca de pé, "a toca ainda está de pé". **O rival não a toma (ficou como estava).**
Fazer o rival tomá-la era simples no código (o `_ameaca_missao` devolvendo quem está na toca, `criaturas.toca`; vencida pela conta, as cabeças saem da contagem e o chefe e o líder caem;
testado: Quirino, Laura e Jorarino limpavam a toca, cumpriam a m0030 e a f02 era barrada na virada), mas não é simples no mundo: no banco do ano, uma frente a mais do Dia 1 é barrada em
todo ano (as barradas, mediana 6 contra a faixa de 2 a 5; só 4 de 20 anos na faixa), e o AN6 falha. Por isso o `_ameaca_missao` segue sem ameaça para essa missão (o rival não a toma;
a que o Mestre lhe der "perde o alvo"), e a conta dela fica para quando o Mestre quiser reafinar as frentes. Escrito no REGRAS 23.

**D6, a experiência do grupo na missão do rival.** A missão cumprida pelo plano do rival dava a experiência só a quem a tomou. Agora `missoes.cumpre(..., grupo=ids)` dá a cada um do grupo,
vivo, o `nivel.feito` da missão, no mesmo evento (e eles entram no `quem` do evento); a paga e a fama seguem com quem tomou. O `rivais._r_missao` passa o grupo nas três chamadas
(investigar, limpar a masmorra, o resto). Provado: Lesoril e a m0032 com o dado forçado ao melhor: Lesoril, Mendo, Dora e Herelino, +40 cada, no evento #4791 (antes, só Lesoril).
A entrega do personagem não muda (só quem tomou). O REGRAS 31.1 já dizia "para cada um do grupo". (Na virada do mundo, o grupo que chega ao plano é o que o defeito de ordem deixa:
o parágrafo PARA O MESTRE, acima.)

**D7, a alcunha do dono-bicho.** A alcunha do dono de uma frente que é bicho não nascia para o personagem (as frentes de dono `esp:BICHO@LUGAR`: os sumiços e o nêmesis bicho). Agora, no
`dons._alcunhas_da_luta`, o bicho morto por ele (o último golpe dele), no lugar da luta (`estado.onde`), dono de uma frente ativa `esp:{bicho}@{lugar}`, dá a alcunha 'frente' com o nome do
bicho (Mata-Lobisomem, Mata-Urso), com a notícia. O mesmo bicho em outro lugar não dá. Provado em memória: antes, nenhuma alcunha; depois, "Ferord matou o lobisomem: agora o chamam de
Mata-Lobisomem". O rival, que já tinha essa alcunha, passa a usar o mesmo nome (`dons.alvo_mata`, abaixo). Escrito no REGRAS 31.7.

**D8, o nome da alcunha do chefe.** O nome saía da última palavra do chefe: Mata-Cripta, Mata-Brejo, Mata-Goblin. Agora `dons.alvo_mata(qual, nome)` dá o substantivo: o campo `alcunha`
do chefe em `tabelas_criaturas.CHEFES`, se houver (o senhor da guerra orc: Senhor-da-Guerra; o senhor vampiro: Vampiro, onde o título vem antes), senão a primeira palavra do nome depois do
artigo: Mata-Guardião, Mata-Bruxa, Mata-Xamã, Mata-Necromante, Mata-Serpe, Mata-Hidra. O `masmorra.acerta` e as alcunhas do dono-bicho (o do personagem e o do rival) usam a mesma conta.
Provado: o guardião da cripta morto por Ferord (masmorra.acerta, a f03) dá "Mata-Guardião" (antes, "Mata-Cripta").

**D9, o B0 fora do git.** Fora do git o B0 do `provas_dons` quebrava ("A PROVA QUEBROU: FileNotFoundError"), porque o `git archive` rodava com `cwd=''`. Agora testa `if not raiz` antes e
diz "fora do git (sem o motor de antes, 3afa184): não conferido". Provado numa cópia do motor fora do git.

**D10, as frases do DESENHO 12.5 (o Peso).** Corrigidas no lugar: "as três técnicas que mais enchem o Peso" incluía a Roda do Aprendiz, que depois do conserto não põe peso nenhum (ela não
tem fecho); o texto agora diz que o NV3 e o B3 medem com três técnicas, das quais só o Corte Fundo e os Trunfos do Perito enchem o Peso, com os pesos por luta medidos (a Roda do Aprendiz
0,00, a do Adepto 0,60, o Corte Fundo 1,46, os Trunfos do Perito 1,66). "Todos abaixo do Grande Dom" virou "todos dentro da meta, até o Grande Dom +1,6": os Trunfos do Perito no 150
(+10,8 contra +10,1) ficam acima do Grande Dom, dentro da folga. LEITURA DO MESTRE: o despertar do Peso também conta só o fecho da Roda, coerente com `PESO['roda']='fecho'` (o código já
fazia assim: `habilidade.tecnica_dano` serve ao peso e à conta do despertar); dito no 12.5 e no REGRAS 31 (a linha do Peso na tabela de 31.3 e a técnica de dano de 31.4). O botão segue o
mesmo: `PESO['roda']='batida'` volta a batida no peso e no despertar.

**Os textos.** REGRAS 23 (a missão da horda; o rival não a toma), 31.3 e 31.4 (o despertar do Peso), 31.7 (o dono-bicho e o nome Mata-...), 31.9 (os rivais andam estradas; a medida
fora dos fatos do turno), 31.12 e os comandos (o `dons.py mestre`); GUIA_MUNDO (o `dons.py mestre`); DESENHO 12.5 (só as frases do Peso, o D10).

**Os bancos** (com o código final, numa cópia do `mundo_bancos`, TMPDIR no rascunho): `provas_masmorra.py` 15 de 15; `provas_regiao.py` 15 de 15; `provas_ano.py 20 robos=3` 9 de 9 (o AN4,
14 de 20; o AN6, as barradas na mediana 5 e 11 de 20 anos na faixa; o ROBÔS, 21,9 KB); `provas_dons.py 1000` no git, 18 de 19 (o B0, 300 de 300 lutas iguais), e fora do git, 17 de 19 (o B0
diz "não conferido"). Nos dois, o que falha é o DN3, só pela Jura do Sangue no Feitiço (+2,0 com 1.000 lutas por linha): é a beira de baixo que o 12.5 já diz, e dá o mesmo +2,0 com o
código do f4b46f3; com 4.000 lutas por linha, o DN3 passa (+3,1).
