# MESA · turno 31 · Dia 128, madrugada (0h) · verão

## Você
**Ferord**, nível 10 · PV 116/116 · 1048 de prata · FORA, nas Grutas do Vento (mora em Ribeira da Névoa)
Corpo: sem fome (fome 2) · sem sono (sono 4) · com forças (cansaço 7) · fôlego máximo −2
```
Ferord (nível 10, mão de Iniciante) · PV 116/116 · fôlego 9 · 2 ações (a mais: 1 pelo dobro do fôlego)
  Martelo Incomum de Ferord: acerto +6,75 · 1d10 × 3 (impacto), força × 1,18 · 3 de fôlego por golpe
  Defesa 29,5 · proteção: tronco 3 · braços 3 · pernas 3 · cabeça 1
```
Peças (`ato.py vestir ITEM` · `ato.py tirar ITEM`): i0659 Couro de Ferord (Comum, 10/10) · na guarda · i0660 Elmo de Ferord (Comum, 10/10) · na guarda · i0677 Martelo Incomum de Ferord (Incomum, 19/20) · EM USO, na mão · o crítico é 19/11 (o de antes: o que nasceu, nasceu) · i0682 Jogo de Forja de Ferord (Comum, 10/10) · ferramenta, na carga · afinada · i0691 Martelo de Forja de Ferord (Incomum, 20/20) · ferramenta, na carga · i0701 Tenaz de Ferord (Comum, 10/10) · ferramenta, na carga · afinada · i0713 Segunda Tenaz de Ferord (Incomum, 20/20) · ferramenta, na carga · i0731 Malha de Ferord (Incomum, 19/20) · EM USO, no corpo · i0753 Elmo de Malha de Ferord (Comum, 9/10) · EM USO, na cabeça · Devolve 15% (cheio) · Couraça 5%
Carga: 2 de couro Comum, 1 de osso Comum, 2 de comida, 2 de metal Incomum (`ato.py comer carga` come da sua comida)
Treino: forja: 300 blocos (Treinado) · martelo: 62 blocos (Iniciante) · comércio: 32 dias de negócio (Iniciante) · coleta: 45 blocos (Iniciante)
As armas de peso (maça, martelo, malho) lhe custa (Lerdo): o que os outros firmam em 160 blocos, você firma em 240; a mão não passa de Mestre.
Com a forja você pega depressa (Jeitoso): o que os outros firmam em 375 blocos, você firma em 250.
Do povo dos humanos, 20 anos: a medida de todos.
HABILIDADES (1 de 6 vagas): **A Mão de Reparo** Iniciante, 0 de 7 marcas
NÍVEL 10 · 50 de 100 de experiência (hoje 0 de 100) · subida posta: Força +3, Vigor +2 · ordem do par: forja → Força
VÍCIOS DE OFÍCIO (1 de 3 vagas): o olho do fogo (forja): lê a categoria e a durabilidade de toda peça de metal à vista; o conserto rende 2 a mais por bloco

## Aqui
**Ferord está fora, nas Grutas do Vento.** Enquanto a saída estiver aberta, os atos da vila não valem (comer da carga vale: `ato.py comer carga`). O que há à frente está em "A caça e a coleta".

## A caça e a coleta
- **SAÍDA ABERTA:** tirando metal Incomum nas Grutas do Vento desde o Dia 127; resta 1 bloco; À FRENTE: 4 ratazanas: `caca.py atacar`, `deixar` ou `fugir` (a ameaça e o que a posição dá: `caca.py ver`)
- **o Brejo do Ferro** (brejo, interior), a 1 bloco [`brejo_do_ferro`] · caça: javali (há fartura), ratazana (há fartura), surucucu (há fartura), trasgo (há pouco, e sempre foi assim) · tira-se: erva Comum (há fartura), madeira Comum (há fartura), erva Incomum (há fartura), erva Rara (é coisa pouca, e sempre foi assim; pede mão de Treinado)
- **as Grutas do Vento** (caverna, interior), a 1 bloco [`grutas_do_vento`] · caça: ratazana (há fartura), urso (sumiu), aranha-de-toca (é raro ver), trasgo (há pouco, e sempre foi assim) · tira-se: metal Comum (há fartura), metal Incomum (há fartura), metal Raro (é coisa pouca, e sempre foi assim; pede mão de Treinado)
- A sua mão: caça Leigo (0 blocos), coleta Iniciante (45 blocos). O rastro: 2d20 + 4 contra 20 ou mais (o bicho arisco e o que rareou pedem mais; de noite, −4). A coleta: 2d20 + 8 (minério, madeira) ou + 6 (erva) contra 20, mais 8 por categoria, e o que rareou pede mais; o bloco que passa rende 1 de minério, 2 de madeira ou 1 de erva, e o que falha não rende.
- `caca.py sair [ERMO] [alvo=ESPECIE] [blocos=N]` (ida, N de procura, volta; N de 1 a 6, 2 se não disser) · `caca.py coletar BEM [ERMO] [blocos=N]` (N de 1 a 4)

## Os bichos daqui (o que todo mundo sabe; a frase inteira: `bichos.py ameaca ESPECIE`)
- ratazana (grau F, Comum, pequena, bando de 3 a 6: matilha) [o Brejo do Ferro, as Grutas do Vento] · javali (grau E, Comum, médio, sozinho: investida) [o Brejo do Ferro] · surucucu (grau D, Incomum, média, sozinha: bote, veneno) [o Brejo do Ferro] · aranha-de-toca (grau C, Raro, média, bando de 2 a 3: veneno) [as Grutas do Vento] · trasgo (grau C, Raro, grande, sozinho: regenera) [o Brejo do Ferro, as Grutas do Vento]

**O ranking da semana 19** (fama e peças): 1. Drastum (363) · 2. Nynena (328) · 3. Ernesto (118) · 4. Aerion (104) · 5. Aemine (98) · você: 10

## Perguntas abertas
1. AS RATAZANAS, À MEIA-NOITE NAS GRUTAS DO VENTO (Dia 128): no fim do 3º bloco de coleta (2 de metal Incomum já na carga), aparecem 4 ratazanas, e elas viram você. Está escuro: na luta, −4 no golpe. Sozinha, a ratazana não é nada; 4 juntas são perigo de morte para um homem só, mesmo com peças Incomuns: até 4 mordem de perto na mesma rodada, e cada uma que já mordeu tira 3 da sua Defesa para a próxima (até −9). Ferida, a ratazana testa a coragem e pode fugir. O seu martelo Incomum no pelo delas vale o triplo; o dente delas na sua malha Incomum vale um terço. Ferord está com PV 116/116, sono 4, cansaço 7 e o fôlego máximo −2. O que ele faz?  **a)** atacar: a luta começa perto, ninguém surpreendido; quem fica com o campo leva o despojo (dente e pelo) · **b)** deixar: fica onde está; elas podem investir, e aí a luta é a mesma · **c)** fugir: larga a coleta; se elas vierem atrás, Agilidade contra 27; alcançado, a luta começa colado e Ferord perde o primeiro turno
2. SE FERORD FICAR DE PÉ DEPOIS DAS RATAZANAS: resta 1 bloco de coleta e o bloco da volta, e o corpo já pesa (sono 4, cansaço 7). O que faz?  **a)** segue o bloco de coleta que falta e depois volta a Ribeira · **b)** volta já a Ribeira, com os 2 de metal Incomum
3. OS DIAS EM RIBEIRA, ENTRE UMA SAÍDA E OUTRA: cada saída às Grutas toma um dia inteiro (das 8h às 8h); o dia seguinte é de sono, e sobram 2 blocos da tarde antes da noite. Como Ferord os usa, daqui até juntar os 6 de metal Incomum de uma leva?  **a)** na bancada de Inácio, de jornal: 6 de prata por bloco (12 por dia livre), e a mão na forja · **b)** no treino do martelo de luta (62 blocos; a mão firma aos 240) · **c)** descansa, como na Charneca

## SÓ O MESTRE
- a contagem no Brejo do Ferro: javali 40/40 · ratazana 90/90 · surucucu 8/8 · trasgo 2/2 · acaso 4% por bloco
- a contagem nas Grutas do Vento: ratazana 84/90 · urso 0/3 · aranha-de-toca 1/6 · trasgo 2/2 · acaso 2% por bloco
- junto do corpo de Louado nas Grutas do Vento (não muda de mão sozinho: quem fica com o quê entra por evento): 450 de prata
- talento e dom de Ferord: Prodígio em fio, Lerdo em peso (já aparece), Jeitoso em tiro, Jeitoso em forja (já aparece), Lerdo em cura, Jeitoso em alquimia, Jeitoso em arcano, Negado em pacto · inclinação do jogador: forja · segunda inclinação: encanto
- peça maldita: i0009 malho Raro (a praga da Mina da Névoa, Rara, insônia); quebra: devolver malho Raro ao lugar dela, no poço velho
- peça maldita: i0022 montante Comum (a praga da Toca do Sal, Comum, míngua); quebra: devolver montante Comum ao lugar dela, na sala dos presos
- a Fome da Serra (dragão ancião da serra, grau S) na câmara do tesouro: PV 1337 de 1337 · dorme até o Dia 421 (vigília 31, mais 2 por punhado; 0 tirados neste sono) · o tesouro: 1718 de prata; as peças: O Bordão da Serra · sem vila (caça no ermo) (`dragoes.py covil covil_dos_sinos_3`)
- os salteadores nas estradas daqui: a estrada de Ribeira da Névoa a Pedra Velha: 0; a estrada de Ribeira da Névoa a Castro Branco: 0; a estrada de Ribeira da Névoa a Castro Real: 0; a estrada de Ribeira da Névoa a Castro do Sal: 0
- as frentes: f01 o bando de Sara na estrada (passo 2, barrada) · f02 a horda da toca do Souto das Águas (passo 3) · f03 os mortos da Cripta dos Miraves (passo 2) · f04 o dragão Brasa (passo 3, barrada) · f05 a ambição dos Astolan (passo 4) · f06 o cartel de Selina (passo 1) · f07 o culto de Moninho (passo 1) · f08 a corrida da Liga do Sino Rachado (passo 3) · f09 a seca de Pedra Verde (passo 4) · f10 a falta de sal de Castro Branco (passo 5) · f11 os sumiços da Charneca dos Sinos (passo 2, barrada) · f12 as luzes das Ruínas do Urso (passo 2) · f13 Fome da Serra, o que dorme (passo 0)
- a pauta do diretor (o que pode entrar em cena hoje): a falta de sal de Castro Branco (passo 5, a 0 estrada(s) daqui) · os mortos da Cripta dos Miraves (passo 2, a 2 estrada(s) daqui)
- dois fatos que não tocam o personagem (para a cena): Os bichos fogem do mato em Penha das Rosas
- habilidades da gente do mundo (as mais altas): Aemine: o Corte Fundo P 80m · Aerion: a Mana Curta P 80m · Alba: a Riposta P 80m · Drastum: a Teima Ad 30m, o Tranco de Luta P 80m · Ernesto: a Mão no Rito P 80m · Jorarino: a Mana Curta P 80m · Mushag: o Manter à Distância P 80m · Nynena: o Tranco de Luta P 80m (ao todo, 75 pessoas com habilidade)
- os feitos primeiros deste mundo (a semente): O que o Ferro Não Matou (aberto), O Fogo Guardado (aberto), O Laço de Núcleo (de Louorina), As Mãos que Puxam (aberto), O Nome de Praça (aberto), O Punho de Malho (aberto), O que Voltou do Fundo (aberto) (o que cada aberto pede: `dons.py mestre`)
- a conta do dom desperto do personagem: pecas 18, graus 2, escuro 1, obra3 1
- O Pé Mais Andado (as estradas andadas): Raul
- o estado está inteiro.
