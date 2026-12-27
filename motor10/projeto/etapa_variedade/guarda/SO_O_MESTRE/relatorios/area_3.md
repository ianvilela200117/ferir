ARREMATE DA ÁREA 3. Cópia: __SCRATCH__/wt/c03/motor10. Sem commit nem push; nada escrito em mundo/; nenhum comando do jogo sobre o save.

**(1) Papo Cheio na saída do feitiço longo: procedia, consertado.**
- `_papo_engole` agora é comum às duas portas (`vai_lancar` e `solta`), com a mesma conta, o mesmo custo e o mesmo estouro. A prova irmã do `longo()` passa.
- Só com isso a serpe passava muito do teto numa cena contra mago de feitiço longo: +17,7 / +18,5 / +24,6 nas categorias 3, 4 e 5, contra tetos de +9 / +11 / +15.
- Baixei por um número contínuo, `papo_longo=.5`: o longo que cai no papo custa em PV, além do custo de sempre, metade do que faria ao dono. A tela diz esse total (`_papo_diz`), já com a segunda voz. Depois disso, na mesma cena: -2,0 / +5,4 / +9,1. Essa cena foi medida por script avulso e não está gravada em medidas_feras.json.
- É regra nova, escrita na tabela e em regras/03_nucleos.md.
- Medida oficial da serpe (cena do mago, 1500): +5,1 / +5,3 / +5,7. Os pares dela e os do golem foram medidos de novo nas três categorias e nenhum passou de 1,6 vez o melhor. O par golem+grifo foi medido com 4500. A carimbada foi regravada.

**(2) Irmãos: a lista, provada em `contra()` (91 contas, passa), com feitiço de agora, longo, cheio e jogado em casa.**
- golem: Engole e A Magia Escorre (inclusive a cura).
- serpe-do-lodo: Papo Cheio, Boca de Lodo (bênção e encanto) e come-magia como fera.
- dragão-da-serra: Sangue Quente.
- basilisco: pedra.
- harpia, múmia e fiandeira: cortam a canalização e calam.
- garça-velha: Desdiz, no núcleo e na fera.
- bolor: Canteiro cortando a cura.
- Feras: intocável, muralha, teima, e calado por preparo ou por quebra.
- Chefes: segura-teto, trovao-manco e a maré do chefe fiandeira.

Não estão em `contra()`: mestre-ontem (a areia só restaura PV) e o foco que dorme perto da serpe.

O que não acontecia e foi consertado:
- A Boca de Lodo não bebia bênção nem encanto (agora bebe nas duas portas, também na bênção sobre si e no círculo-santo).
- A fera com teima ainda deixava prender, derrubar, tirar o turno e o mau-olhado pegarem.
- Calado por preparo ou quebra não impedia lançar nem cortava o que canalizava.

**(3) Preço na tela com a segunda voz: procedia, consertado.** Uma função só (`_total`) serve a cobrança e a tela, inclusive o "não há PV para isso". A prova está em `vozes()`.

**Item c (provas_leitura.py):** é do integrador e não foi tocado.

**Provas rodadas, todas passam:**
- provas_nucleos.py inteira (com NU1 força): 40 s de processador, abaixo dos 60.
- provas_feras.py e provas_chefes.py.
- provas_magia.py 17/17 e provas_magia5.py 3/3 metas. A magia5 rodou antes de nada mais mudar em magia.py.

A provas_magia.py rodou antes da última mudança (o preço do longo), que só mexe em nucleos_luta.py, tabelas_nucleos.py, texto e provas.

**Vi fora da lista e não mexi:**
- O golem dado a um lugar promete "feitiço não pega no lugar", mas isso é regra de texto do lugar, sem mecânica de luta.
- O ligado da Boca de Lodo fala em "poção"; poções que não são de cura continuam valendo perto da serpe.
- O lobo calado promete "nem ordem, nem feitiço": o feitiço agora é barrado, a ordem não.
