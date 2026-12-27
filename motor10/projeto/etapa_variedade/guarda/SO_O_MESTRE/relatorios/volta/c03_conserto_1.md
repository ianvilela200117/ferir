# Arremate da área 3 (cópia wt/c03): relatório

## Estado encontrado (conserto interrompido)
A prova da área falhava em 3 contas: a medida longa do golem não tinha `longo`/`longo_fome` (o resto já estava feito). Medido e fechado.

## Os três pontos desta volta
1. Papo Cheio na saída: consertado. `_papo_engole` é a mesma função nas duas portas (`luta.vai_lancar` e `luta.solta`). Provas: `contra()` (antes/durante; longo, cheio, casa) e `sobras()`.
   Serpe medida de novo (1500), nas três categorias: idêntica à gravada. Favor +5,1 / +5,3 / +5,7; contra o mago do raio +3,1 / +7,8 / +13,5 (tetos 9 / 11 / 15). Pares dela: nenhum passa. Não precisou baixar.
2. Irmãos (lista abaixo): provados em `contra()`, 91 contas, todas passam.
3. Preço na tela = total, com a segunda voz: consertado (`_precos`, `_papo_diz`). Prova em `vozes()` e `sobras()`.

## O que promete algo contra feitiço (provado com feitiço de agora, longo, cheio e jogado em casa)
- Núcleos: golem (Engole, antes e durante; Magia Escorre, no dano e na cura); serpe-do-lodo (Papo Cheio; Boca de Lodo: encanto, bênção, poção de cura); basilisco (pedra); dragão-da-serra (Sangue Quente e filete: cheio e casa, que são os de fogo); garça-velha (Desdiz); harpia, múmia, fiandeira (cortam a canalização e calam); bolor (canteiro contra a cura).
- Feras: come-magia, intocável, muralha, a da mesma essência (não arde, não prende, não derruba, não tira o turno), a garça fera (desdiz), preparo e quebra que tiram a voz.
- Chefes: segura-teto (casa), trovão manco (raio longo), a maré que desfaz o feitiço.

## Abertos (abertos_3.json)
1. Boca de Lodo e poção: consertado (o texto diz "poção de cura").
2. `calado` com a área 2: consertado (com `reacoes`, quem corta é ela).
3. Papo com pouco PV: consertado (a tela diz min(preço, PV-1); o livro diz que o papo nunca derruba).
4. Cena do mago de feitiço longo: consertado. Serpe e golem gravados nas três categorias, com teto exigido.
   Achado: o golem na Lendária dava +16,9 (1500) e +16,1 (4500) contra o teto 15. Regra nova, contínua: engolir feitiço longo custa dez pontos a mais (`engole_longo=.1`), com o mesmo teto de 45% do PV. Ficou +13,1 (fome +7,1), 4500 pares.
   As outras linhas não mudam (só a Lendária engole grau 3 nas cenas medidas). Conferido: golem Lendária favor 13,16, fome 6,56 e o par golem+serpe 4,2 saíram iguais ao gravado. Por isso só troquei a carimbada das outras, sem medir tudo de novo.
5. Tela avisa a ordem que a Boca beberia: consertado (`nas_ordens`).
6. Lobo "nem ordem": consertado (o texto só promete o feitiço).
7. Junção no ramo principal (`_esta` com `S`): não é desta cópia; anotado no `03_INTEGRADOR.md`. Fica com o integrador.

## Provas
`provas_nucleos.py` TUDO PASSA (47 s de processador), `provas_feras.py` TUDO PASSA (40 s), `provas_chefes.py` TUDO PASSA (34 s). `provas_leitura.py` não rodada (é do integrador). Nada escrito em `mundo/`, sem commit.

## Por fazer (integrador)
Juntar `_esta(S, ...)` e repetir as medidas longas depois da junção.
