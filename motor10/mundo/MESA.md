# MESA · turno 64 · Dia 206, tarde (12h) · outono

## Você
**Fenrir**, nível 6 · PV 1/121 · 40 de prata · FORA, na escada (mora em Castro Branco)
Corpo: sem fome (fome 0) · sem sono (sono 1) · com forças (cansaço 3) · fôlego máximo −1
Ferida GRAVE: braços (Dia 206; 0 de 21 dias de repouso)
```
Fenrir (nível 6, mão de Iniciante) · PV 1/121 · fôlego 11 · 2 ações (a mais: 1 pelo dobro do fôlego)
  Martelo de Fenrir: acerto +1,5 · 1d10 × 1 (impacto), força × 1,18 · 3 de fôlego por golpe
  Defesa 25 · proteção: cabeça 1 · tronco 1 · braços 1 · pernas 1
```
Peças (`ato.py vestir ITEM` · `ato.py tirar ITEM`): i0691 Martelo de Forja de Ferord (Incomum, 20/20) · ferramenta, na carga · i0860 Terceira Tenaz de Ferord (Incomum, 20/20) · ferramenta, na carga · prumo 1 · i0926 Martelo de Fenrir (Comum, 9/10) · EM USO, na mão · i0927 Couro de Fenrir (Comum, 10/10) · na guarda · i0928 martelo de forja Comum (10/10) · ferramenta, na carga · afinada · fagulha · i0929 tenaz Comum (10/10) · ferramenta, na carga · fagulha · recobro · i0945 Elmo de Fenrir (Comum, 9/10) · EM USO, na cabeça · i0946 Malha de Fenrir (Comum, 7/10) · EM USO, no corpo · Leve · Couraça 5%
Carga: 2 de metal Comum, 2 de madeira Comum, 3 de tocha
Treino: forja: 110 blocos (Treinado) · martelo: 40 blocos (Iniciante) · comércio: 1 dia de negócio (Leigo)
Com a forja você pega depressa (Jeitoso): o que os outros firmam em 375 blocos, você firma em 250.
Do povo dos humanos, 17 anos: a medida de todos.
HABILIDADES (3 de 4 vagas): **A Têmpera Certa** Aprendiz, 10 de 20 marcas (de dia: pronta) · **A Guarda de Bigorna** Aprendiz, 10 de 30 marcas · **O Ajuste Fino** Aprendiz, 10 de 20 marcas
BUILD: 2 ponto(s) livre(s); vagas 3 de 4; nós: o Olho de Matéria, a Têmpera Certa, a Liga Dura, a Batida Firme, a Guarda de Bigorna, o Ajuste Fino
CORPO: Força 65 (+6), Agilidade 45 (+4), Vigor 60 (+6)
MENTE: Inteligência 48 (+4), Sabedoria 52 (+5), Percepção 52 (+5)
PRESENÇA: Carisma 47 (+4), Astúcia 42 (+4), Empatia 49 (+4)
ESPÍRITO: Vontade 50 (+5), Sorte 52 (+5), Afinidade 70 (+7)
NÍVEL 6 · 0 de 100 de experiência (hoje 20 de 100) · subida posta: Percepção +1 · ordem do par: nenhuma (`nivel.py par forja=Vigor`; sem ordem, a MESA pergunta cada ponto)
VÍCIOS DE OFÍCIO (1 de 3 vagas): o olho do fogo (forja): lê a categoria e a durabilidade de toda peça de metal à vista; o conserto rende 2 a mais por bloco
OFERTA DE CLASSE: o Malhador (Comum) · `classe.py ver` diz o que dá, custa e deixa · `classe.py aceita malhador` ou `recusa malhador`
PISTA: Inácio fala do Temperador (Incomum): «a obra-mestra: uma peça Incomum ou melhor, com efeito, que ele forjou, mostrada a quem tem a mão de Mestre»
PEDIDO: Fernão confia em você e pede: ir ver como estão as coisas em o pátio de dentro (até o Dia 229; paga 25 de prata)
**O fio** (`fio.py ver`): 2 de 5 camadas · só quem forja uma peça Rara ou melhor lê o que o mestre Constança deixou escrito na obra

## Aqui
**Fenrir está na escada, na descida.** Enquanto a descida estiver aberta, os atos da vila não valem (comer da carga vale: `ato.py comer carga`). O que há à frente está em "A masmorra".

## A caça e a coleta
- **as Grutas do Vento** (caverna, interior), a 1 bloco [`grutas_do_vento`] · caça: ratazana (há fartura), urso (há pouco, e sempre foi assim), aranha-de-toca (é raro ver), trasgo (há pouco, e sempre foi assim) · tira-se: metal Comum (há fartura), metal Incomum (há fartura; pede mão de Iniciante), metal Raro (é coisa pouca, e sempre foi assim; pede mão de Treinado)
- A sua mão: caça Leigo (0 blocos), coleta Leigo (0 blocos). O rastro: 2d20 + 5 contra 20 ou mais (o bicho arisco e o que rareou pedem mais; de noite, −4). A coleta: 2d20 + 6 (minério, madeira) ou + 5 (erva) contra 20, mais 8 por categoria, e o que rareou pede mais; o bloco que passa rende 1 de minério, 2 de madeira ou 1 de erva, e o que falha não rende.
- `caca.py sair [ERMO] [alvo=ESPECIE] [blocos=N]` (ida, N de procura, volta; N de 1 a 6, 2 se não disser) · `caca.py coletar BEM [ERMO] [blocos=N]` (N de 1 a 4)

## Os bichos daqui (o que todo mundo sabe; a frase inteira: `bichos.py ameaca ESPECIE`)
- ratazana (grau F, Comum, pequena, bando de 3 a 6: matilha) · urso (grau D, Incomum, grande, sozinho: agarra) · aranha-de-toca (grau C, Raro, média, bando de 2 a 3: veneno) · trasgo (grau C, Raro, grande, sozinho: regenera)

## A masmorra
- **DESCIDA ABERTA:** Fenrir na escada (sala aberta), da Cripta dos Vericor, desde o Dia 206; 0 blocos lá dentro; 1 lance andados: faltam 11 para o bloco fechar.
- A luz: a tocha de Fenrir (3 na carga).
- A Cripta dos Vericor está quieta, com um eco ou outro.
- O grupo, na ordem de marcha: Fenrir (PV 1/121).
- O mapa que o grupo viu: [cripta_dos_vericor_1] a escada (aqui): uma passagem, uma passagem
- No chão, junto de um corpo: Martelo de Fernão, Armadura de couro de Fernão, Lança de Erarina, Armadura de malha de Erarina, Elmo de malha de Erarina, Escudo de Erarina, Arco de Teresa, Adaga de Teresa, Armadura de couro de Teresa, Couro de Ferord, Elmo de Ferord, Martelo Incomum de Ferord, Jogo de Forja de Ferord, Tenaz de Ferord, Segunda Tenaz de Ferord, Malha de Ferord, Elmo de Malha de Ferord, Segundo Martelo de Forja de Ferord, Quarta Tenaz de Ferord, Terceiro Martelo de Forja de Ferord, Quinta Tenaz de Ferord, Quarto Martelo de Forja de Ferord, Sexta Tenaz de Ferord, Quinto Martelo de Forja de Ferord, Sétima Tenaz de Ferord, Sexto Martelo de Forja de Ferord, Oitava Tenaz de Ferord, Sétimo Martelo de Forja de Ferord, 490 de prata, 2 de couro Comum, 1 de osso Comum, 3 de comida, 7 de metal Incomum e 3 de tocha (não muda de mão sozinho: é cena do Mestre).
- Passagens: cripta_dos_vericor_2 (uma passagem), cripta_dos_vericor_4 (uma passagem).
- Daqui: `ir SALA [escondido]` (1; escondido 2; no escuro, o dobro) · `escutar SALA` (1) · `procurar` (2) · `abrir SALA|guardado` (1 por tentativa) · `desarmar` · `contornar` · `disparar` (1) · `pegar` (1) · `descansar N` · `voltar` (1 por sala) · `sair`

**O ranking da semana 30** (fama e peças): 1. Drastum (385) · 2. Nynena (338) · 3. Ernesto (118) · 4. Aerion (104) · 5. Aemine (98) · você: 0

## Perguntas abertas
1. A ESCADA (a luta aberta, rodada 1). Os esqueletos batem forte: dois golpes de 77 derrubaram Erarina (caída, 0 de 158, sangrando; caída, rola a cada rodada: três falhas e morre; se o grupo ficar com o campo, os seus a estancam). Fenrir quase não acerta (precisa de uns 30 nos dois dados contra a guarda deles); o martelo dele é a arma certa (osso cede ao impacto). Os três esqueletos estão inteiros (um com 114 de 121). O que Fenrir manda?  **a)** fica e luta por Erarina: Fenrir e Fernão na frente dela, Teresa atirando (se ganharem, ela vive) · **b)** recua para fora da cripta com Fernão e Teresa (os mortos não saem da sala deles); Erarina fica caída na escada e morre · **c)** Fenrir se põe sobre Erarina com a Guarda de Bigorna (a defesa, sem atacar) e Fernão e Teresa batem
2. O PONTO DO NÍVEL 6 (a descida deu o nível): Vigor (PV), Percepção ou Sabedoria?  **a)** Vigor (60 para 61: PV máximo) · **b)** Percepção (50 para 51: o olho, o achado, a investigação do fio) · **c)** Sabedoria (52 para 53)
3. A ESCADA, DEPOIS (Dia 206, 12h). Fenrir acorda no chão da escada com 1 de PV, o braço aberto (ferida grave: 21 dias de repouso), a tocha ainda acesa. Os três esqueletos voltaram à quietude no escuro da mesma sala. No chão: Fernão, Erarina e Teresa, mortos, e tudo o que levavam, e as coisas de Ferord. O que Fenrir faz?  **a)** sobe a escada e sai, sem tocar em nada (1 lance) · **b)** pega o martelo de Fernão antes de sair (1 lance a mais na sala dos esqueletos) · **c)** tenta arrastar o corpo do pai para fora (Força, vários lances na sala dos esqueletos)
4. DEPOIS DE SAIR (se sair): para onde?  **a)** Castro Branco, tratar a ferida (Selelina; o repouso de 21 dias) e mandar a notícia a Castro Real · **b)** Castro Real, levar ele mesmo a notícia a Branca e Danano (4 blocos pela estrada perigosa, com 1 de PV)

## SÓ O MESTRE
- a contagem nas Grutas do Vento: ratazana 86/90 · urso 2/3 · aranha-de-toca 2/6 · trasgo 2/2 · acaso 3% por bloco
- junto do corpo de Louado nas Grutas do Vento (não muda de mão sozinho: quem fica com o quê entra por evento): 450 de prata
- talento e dom de Fenrir: Jeitoso em forja (já aparece), Jeitoso em coleta, Lerdo em arcano · inclinação do jogador: forja · segunda inclinação: encanto
- peça maldita: i0009 malho Raro (a praga da Mina da Névoa, Rara, insônia); quebra: devolver malho Raro ao lugar dela, no poço velho
- peça maldita: i0022 montante Comum (a praga da Toca do Sal, Comum, míngua); quebra: devolver montante Comum ao lugar dela, na sala dos presos
- a masmorra (o mapa inteiro; `masmorra.py mapa cripta_dos_vericor`): 
-   a Cripta dos Vericor [cripta_dos_vericor] · cripta · alarme 1 · o que vagueia: o corpo-seco (chance por bloco 27%)
-   nível 1 (Incomum):
-     [cripta_dos_vericor_1] a escada (sala aberta): 3 esqueletos (alertas) · junto de um corpo: Martelo de Fernão, Armadura de couro de Fernão, Lança de Erarina, Armadura de malha de Erarina, Elmo de malha de Erarina, Escudo de Erarina, Arco de Teresa, Adaga de Teresa, Armadura de couro de Teresa, Couro de Ferord, Elmo de Ferord, Martelo Incomum de Ferord, Jogo de Forja de Ferord, Tenaz de Ferord, Segunda Tenaz de Ferord, Malha de Ferord, Elmo de Malha de Ferord, Segundo Martelo de Forja de Ferord, Quarta Tenaz de Ferord, Terceiro Martelo de Forja de Ferord, Quinta Tenaz de Ferord, Quarto Martelo de Forja de Ferord, Sexta Tenaz de Ferord, Quinto Martelo de Forja de Ferord, Sétima Tenaz de Ferord, Sexto Martelo de Forja de Ferord, Oitava Tenaz de Ferord, Sétimo Martelo de Forja de Ferord, 490 de prata, 2 de couro Comum, 1 de osso Comum, 3 de comida, 7 de metal Incomum e 3 de tocha · passagem escondida para cripta_dos_vericor_5 (Raro) · passagens: cripta_dos_vericor_2, cripta_dos_vericor_4
-     [cripta_dos_vericor_2] o corredor dos nichos (corredor de um): 6 ratazanas (dormindo) · ninho: ratazana até 6 · passagens: cripta_dos_vericor_1, cripta_dos_vericor_3 (porta fechada, madeira)
-     [cripta_dos_vericor_3] a capela (corredor de um): 4 ratazanas (dormindo) · ninho: ratazana até 4 · passagens: cripta_dos_vericor_2 (porta fechada, madeira), cripta_dos_vericor_6
-     [cripta_dos_vericor_4] a câmara das oferendas (sala aberta): 3 esqueletos · o dardo Incomum no chão (armadilha escondida) · tesouro: 80 de prata e 2 de poção de cura Incomum · passagens: cripta_dos_vericor_1
-     [cripta_dos_vericor_5] o nicho escondido (corredor de um): tesouro: 80 de prata e escudo Raro · passagens: nenhuma
-   nível 2 (Raro):
-     [cripta_dos_vericor_6] os degraus (sala de 2): passagens: cripta_dos_vericor_7 (porta fechada, madeira), cripta_dos_vericor_3
-     [cripta_dos_vericor_7] a sala dos jazigos (corredor de um): 6 ratazanas (dormindo) · ninho: ratazana até 6 · a lâmina Rara no chão (armadilha escondida) · passagens: cripta_dos_vericor_6 (porta fechada, madeira), cripta_dos_vericor_8 (porta trancada, ferro, fechadura Raro), cripta_dos_vericor_9
-     [cripta_dos_vericor_8] a câmara do túmulo (sala de 2): 2 almas penadas · o chefe: o guardião da cripta · o baú, fechadura Raro · tesouro: 320 de prata, 1 de poção de cura Rara e a Ladainha do Chamado de Volta · passagens: cripta_dos_vericor_7 (porta trancada, ferro, fechadura Raro)
-     [cripta_dos_vericor_9] o ossário (sala aberta): 4 ratazanas (dormindo) · ninho: ratazana até 4 · o baú, fechadura Raro · tesouro: 320 de prata, 1 de poção de cura Rara e lança Rara · passagens: cripta_dos_vericor_7
- a Fome da Serra (dragão ancião da serra, grau S) na câmara do tesouro: PV 1337 de 1337 · dorme até o Dia 421 (vigília 31, mais 2 por punhado; 0 tirados neste sono) · o tesouro: 1718 de prata; as peças: O Bordão da Serra e o Livro da Chuva de Brasa · sem vila (caça no ermo) (`dragoes.py covil covil_dos_sinos_3`)
- os salteadores nas estradas daqui: a estrada de Ribeira da Névoa a Castro Branco: 0; a estrada de Castro Real a Castro Branco: 2
- as frentes: f01 o bando de Sara na estrada (passo 2, barrada) · f02 a horda da toca do Souto das Águas (passo 4) · f03 os mortos da Cripta dos Miraves (passo 2) · f04 o dragão Brasa (passo 3, barrada) · f05 a ambição dos Astolan (passo 6, desfecho) · f06 o cartel de Selina (passo 1) · f07 o culto de Moninho (passo 2, barrada) · f08 a corrida da Liga do Sino Rachado (passo 6, desfecho) · f09 a seca de Pedra Verde (passo 4) · f10 a falta de sal de Castro Branco (passo 5) · f11 os sumiços da Charneca dos Sinos (passo 2, barrada) · f12 as luzes das Ruínas do Urso (passo 2) · f13 Fome da Serra, o que dorme (passo 0) · f14 o herdeiro do erro (passo 1) · f15 a guerra dos Astolan (passo 2) · f16 o herdeiro do erro (passo 3) · f17 a horda da toca do Souto das Águas (passo 1)
- a pauta do diretor (o que pode entrar em cena hoje): a falta de sal de Castro Branco (passo 5, a 0 estrada(s) daqui) · o herdeiro do erro (passo 3, a 1 estrada(s) daqui, andou nesta semana) · o herdeiro do erro (passo 1, a 2 estrada(s) daqui)
- dois fatos que não tocam o personagem (para a cena): Há preço na cabeça de alguém do lugar em Castro Real · O bando da toca cresce em Coval do Vento
- habilidades da gente do mundo (as mais altas): Aemine: o Corte Fundo P 80m, a Guarda de Bigorna P 80m, a Vigília Ap 10m · Aerion: a Mana Curta P 80m, a Mira Firme Ap 10m, o Pé de Lebre Ap 10m · Alba: a Riposta P 80m · Drastum: a Teima P 80m, o Tranco de Luta P 80m, a Riposta Ad 30m · Ernesto: a Mão no Rito P 80m, o Golpe de Voto P 80m, o Penhor P 80m · Mushag: o Manter à Distância P 80m, a Guarda de Bigorna P 80m, a Vigília Ap 10m · Nynena: o Tranco de Luta P 80m, a Sanha P 80m · Simão: a Mão de Reparo P 80m, a Têmpera Certa P 80m, o Risco do Talho P 80m (ao todo, 137 pessoas com habilidade)
- os feitos primeiros deste mundo (a semente): O que o Ferro Não Matou (aberto), O Fogo Guardado (de Ferord), O Laço de Núcleo (de Louorina), As Mãos que Puxam (aberto), O Nome de Praça (aberto), O Punho de Malho (aberto), O que Voltou do Fundo (aberto) (o que cada aberto pede: `dons.py mestre`)
- a conta do dom desperto do personagem: graus 1, grave 1
- O Couro Mais Cortado (as feridas graves vividas): Veseleu
- O Pé Mais Andado (as estradas andadas): Ferord
- classes: os feitos tortos deste mundo: tres_feras, tres_noites, sem_mestre, tres_covas, coracao_serpe, fome_longa, noite_escura, mil_blocos, peste_vivida, mentira_reino, morte_volta, sangue_dado
- classes: pedidos selados perto de abrir: Boskul (2: visita), Branca (2: visita), Danano (2: recado)
- o fio: o mestre Constança · erro guerra · o inimigo Iria (1/1), relógio 3/6 · a próxima chave: feito
- no chão na escada (soltas; quem fica com elas entra por evento): i0407 Martelo de Fernão · i0408 Armadura de couro de Fernão · i0412 Lança de Erarina · i0413 Armadura de malha de Erarina · i0414 Elmo de malha de Erarina · i0415 Escudo de Erarina · i0416 Arco de Teresa · i0417 Adaga de Teresa · e mais 20
- o estado está inteiro.
