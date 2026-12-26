# 04 · MATÉRIA, CAÇA, COLETA, MERCADO E MONSTROS (mapa técnico; o estado do código no turno 132, Dia 432)

Leitura feita só com grep/sed e um `python3 -B -c` que importa tabelas. Nenhuma prova foi rodada: o que se diz de prova vem de LER a prova. Caminhos relativos a `motor10/`.
Apelidos: `M`=tabelas_mundo · `K`=tabelas_caca (dentro de masmorra.py, `K`=tabelas_masmorra) · `C`=tabelas_mercado · `TB`=tabelas_bichos · `TC`=tabelas_criaturas · `TD`=tabelas_dragoes · `O`=tabelas_oficio · `T`=tabelas.
Categorias 0..7: Comum, Incomum, Raro, Épico, Único, Lendário, Mítico, Primordial.

## 0. O QUE IMPORTA EM DEZ LINHAS
1. Matéria é uma CONTA `{"nome:cat": n}` na carga, no estoque, na coleta do ermo e na obra. Não é item: não tem dono, origem, espécie nem história.
2. Só 6 nomes (`metal couro osso madeira erva peçonha`) × 3 categorias (0..2). Do Épico para cima não existe matéria: existe o NÚCLEO (item).
3. `M.le_materia` corta no PRIMEIRO `:` e exige número puro depois. Sufixo ("metal:2@fogo") vira "bem sem categoria" em todo o motor. O material de nome tem de ser um NOME NOVO na posição do nome: `ferro-do-brejo:1`.
4. A porta única do que se CARREGA é `estado.bem_conhecido` (estado.py:458); a da coleta do ermo é `estado._conta_erro` (536). O ESTOQUE não tem porta: o verbo `estoque` (961) aceita qualquer texto, calado.
5. O despojo perde a espécie em `bichos.despojo` (bichos.py:130) e `criaturas.despojo` (criaturas.py:215): devolvem chave genérica. São chamados de 8 pontos (seção 4.3).
6. A coleta está escrita DUAS vezes: `caca._bloco_coleta` (581) e `contrato._dia_do_coletor` (237).
7. O dado do mundo é um fluxo por chave (`estado.sorte(E, chave)`): dado novo = chave nova. Um `rs.random()` a mais num fluxo velho muda tudo o que vem depois nele.
8. As páginas TB (14 espécies, a prova aceita 12 a 16) e TC (19, a prova aceita 15 a 25) estão trancadas: bestiário grande vai em página própria.
9. O ermo guarda uma CÓPIA do teto (`lugar.teto`, `lugar.coleta_teto`) feita na criação: mudar a tabela não muda o save. Precisa de entrada por evento.
10. No save de hoje não há NENHUM núcleo no Livro de Itens, nenhuma peça com `nucleo_de` e nenhuma obra aberta: a mudança da lei do núcleo não quebra nada que exista.

## 1. A MATÉRIA: REPRESENTAÇÃO

### 1.1 O vocabulário (tabelas_mundo.py)
- `:56 MATERIAS = ['metal','couro','osso','madeira','erva','peçonha']` · `:57 materia(nome, cat) -> 'nome:cat'`
- `:58 le_materia(chave) -> (nome, int)` ou `(chave, None)`. Exemplos: `'metal:2'->('metal',2)`; `'comida'->('comida',None)`; `'metal:2@fogo'->('metal:2@fogo',None)`.
- `:61 BENS = ['comida','lenha','carvão','sal','pano','remédio','ferramenta','água benta','tocha']` (sem categoria) · `:64 POCOES`, `PEDRAS`, `PEDRA_DE` · `:69 POCAO_ATE=2`
- `:71 MATERIA_ATE = 2`. Usada em ~60 lugares e com DOIS sentidos: "a matéria vai até o Raro" e "acima disso a obra pede núcleo" (`O.pede_nucleo`, tabelas_oficio.py:285; `O.cat_materia`:284).
- `:80 MATERIA_ARMA` adaga metal1 · espada metal3 · maça metal3 · machado metal2 madeira1 · martelo metal3 madeira1 · lança metal1 madeira2 · montante metal5 · alabarda metal3 madeira2 · malho metal4 madeira1 · arco madeira3 · besta madeira3 metal1.
  Escudo madeira2 metal1 · foco: varinha madeira2 osso1, cajado madeira4 osso1, símbolo metal3, talismã osso2 couro1 · amuleto osso1 · gazua metal1.
- O que uma obra gasta: `O.materia(tipo, cat, familia, material, cobre) -> {'metal:1':3}` (tabelas_oficio.py:288) = nome genérico + `cat_materia(cat)`; `oficio.materia_de(x, cat)` (oficio.py:830); `oficio.materia_da_obra` (oficio.py:848, tira 1 com poupa-ferro só se o nome é `'metal'`). A obra compara chave LITERAL com `carga`.
- `M.MATERIAS` e `K.COLETA`/`C.BASE_MATERIA` são listas separadas: osso e couro têm preço e não se coletam; peçonha tem preço à parte.

### 1.2 Onde ela mora (o dado de verdade, Dia 432)
```
gente[pid].carga      {'metal:0': 9, 'comida': 4, 'cura:1': 1}          # muda por ['pessoa', pid, 'carga.BEM', 'soma', inteiro]
lugares[lid].estoque  {'prata': 812, 'comida': 5120, 'metal:0': 231}    # muda por ['estoque', lid, BEM, 'soma', n]
lugares[ermo].coleta       {'metal:0': 100, 'metal:1': 30, 'metal:2': 0}   # ['lugar', lid, 'coleta.BEM', 'soma', n]
lugares[ermo].coleta_teto  {'metal:0': 100, 'metal:1': 30, 'metal:2': 6}   # o teto copiado da tabela no nascimento
lugares[lid].produz   {'metal:2': 0.0123}                                # fração por dia, já multiplicada pelo povo
itens.obras[oid].materia {'metal:1': 3}  · obra.nucleo 'i0042' ou None
```
O mundo todo tem hoje: metal 2502/481/14, couro 3515/485/14, osso 1447/278/7, madeira 5886/970/27, erva 2883/476/20 (Comum/Incomum/Raro) em estoque; nas cargas, 441 metal:0, 5 madeira:0, 9 couro:0. Peçonha: zero.
O caminho do evento parte em pontos: o nome de um material NÃO pode ter `.` nem `:`. Hífen e acento servem (já há `dragão-da-serra-velho`); espaço não quebra o evento, mas quebra a linha de comando.

### 1.3 A validação que recusaria uma chave nova
| onde | o que recusa |
|---|---|
| estado.py:458 `bem_conhecido(b)` | carga (837), `do_morto` (655), obra.materia (954), valida da carga (2573); e as telas (porta.py:860-864, oficio.py:882, encomendas.py:159, fala.py:322, unica_gente.py:1954). Regra: `b in BENS` ou `n in MATERIAS and c<=MATERIA_ATE` ou poção/pedra |
| estado.py:542-544 `_conta_erro` | `coleta`/`coleta_teto`: `n in MATERIAS and c<=MATERIA_ATE`; `bichos`/`teto`: `especie(k)`; `produz.prata` proibido |
| estado.py:961 verbo `estoque`; 789 `nasce` do lugar | NADA sobre o nome do bem: a chave errada entra no estoque, e só estoura quando alguém tenta levar (a carga recusa, e o evento todo cai) |
| estado.py:2709 (valida) | contagem maior que o teto em bichos e coleta |
| estado.py:549 `_lugar_erro`, :450 `CONTAS`, :590 `CAMPOS_SALA`, :591 `CAMPOS_4B` | campo do lugar com forma conferida. `covil` (563) é registro LIVRE (menos 'prata'). Campo NOVO do lugar é aceito sem conferência nenhuma (`return None` no fim; `poe` e `soma` com `campo.sub`, 915-935): dá para gravar `lugar.materiais` hoje; para ter tranca, pôr a forma em `_lugar_erro` e a leitura no `valida` (2718) |
| estado.py:868, 1813 | campo de pessoa fora de `CAMPOS`, `treino.`, `maestria.`, `marca.`, `carga.`: recusado. `marca.X` é livre: é onde pôr estado novo da pessoa |
| itens.py:229 `item('nucleo', ...)` | recusa efeitos/sob/familia/material; aceita qualquer `**mais` (ex.: `abatido`, `essencia`, `como_morreu`) |
| estado.py:109 `TIPOS_ITEM` | tipo de item novo ("parte") tem de entrar aqui, no `item_` do valida (2685) e nas listas de loja |
| tabelas_mercado.py:43 `base`, :95 `consumo` | devolvem None/0: a loja não negocia ("não negocia X", mercado.py:177) |
| caca.py:382, contrato.py:219 | `nome not in K.COLETA or cat > MATERIA_ATE`: "não se coleta" |

`estado.aplica` (2293) ensaia numa cópia parcial e, no erro, não muda nada: um só efeito recusado derruba o evento inteiro (ex.: todo o despojo).

### 1.4 O nome à mesa
`estado.nome_bem(b)` (357): `'couro:0'->'couro Comum'`, feminino pela última letra `a` ('madeira Rara'). Para `ferro-do-brejo:1` sairia "ferro-do-brejo Incomum": o módulo novo deve dar o nome bonito por gancho aqui. Há DUPLICATAS da mesma lógica em `oficio._mat` (oficio.py:780) e em `caca._bem` (85): passar as duas para `estado.nome_bem`.
`porta.py:861` monta o dicionário de palavras do jogador com `M.MATERIAS + POCOES + PEDRAS`; `porta.py:514` lê a matéria do pedido: nome novo só é entendido na fala se entrar ali.

### 1.5 A forma recomendada para o material de nome
Uma página `tabelas_materiais.py` com `MATERIAL = {'ferro-do-brejo': dict(base='metal', cat=1, essencia=..., ...)}` e em `tabelas_mundo.py` duas funções: `familia(nome)` (devolve a base; o nome genérico devolve a si mesmo) e `materia_teto(nome)` (2 para o genérico; a categoria do material para o de nome). Trocas mínimas:
- `bem_conhecido` e `_conta_erro`: `M.familia(n) in M.MATERIAS and c <= M.materia_teto(n)`.
- quem indexa por nome passa a indexar por família: `K.COLETA[nome]` (caca.py:156,157,206,382,581,993; contrato.py:219,251; missoes.py:212), `C.BASE_MATERIA`/`CONSUMO_MATERIA`/`BASE_MAGIA_MATERIA`.
- quem compara `le_materia(b)[0] == 'metal'|'couro'|'osso'|'erva'`: oficio.py:553, 854 · contrato.py:424 · unica_gente.py:1825 · unica_oficio.py:719, 1202, 1206, 1257, 1274, 1287, 1290, 1370, 1426, 1429, 2294, 2497, 2572. (povos.py:63 olha o ofício, não a matéria.)
- a obra: `O.materia` segue pedindo `metal:1`; quem casa `ferro-do-brejo:1` com o pedido é a escolha do jogador (área de Ofícios), que troca a chave ao abrir a obra e grava o que levou. NÃO deixar a obra gastar sozinha o material de nome no lugar do genérico.
NÃO acrescentar os nomes a `M.MATERIAS`: provas_unicas:114, unica.py:207, oficio.py:2042, cozinha.py:15, bancada.py:729 e unica_oficio.py:1380 varrem essa lista e passariam a oferecer/trocar os novos sem peso.
NÃO mudar `MATERIA_ATE`: mudaria de uma vez o pede_nucleo, o teto da oficina (tabelas_oficio.py:91-93), os preços, os sorteios de cura da masmorra (masmorra.py:2074) e as poções.

## 2. A COLETA (caca.py, coleta_fx.py, tabelas_caca.py, contrato.py)

### 2.1 Quem acha o quê, e em que ermo
`K.COLETA`: metal (Força, rende 1, volta .004/dia, "minério") · madeira (Força, rende 2, volta .02) · erva (Percepção, rende 1, volta .04). `K.COLETA_PESO={0:23,1:32,2:52,'alto':20}` (o contra), `COLETA_FALTA=8` (mais difícil com o ermo gasto), `COLETA_MAO=[0,2,4]` (a tranca: Leigo só Comum, Iniciante Incomum, Treinado Raro; `coleta_mao(cat)` satura no último), `COLETA_BLOCOS={2:40,4:160,6:500,8:1500}` (treino para subir a mão), `COLETA_MAX=4` blocos.
`K.COLETA_TETO` (tabelas_caca.py:132): `habitat: {chave: (perigo desde, teto)}`. A BORDA (perigo 1) só dá Comum.
| habitat | perigo 1 | perigo 2 | perigo 3 |
|---|---|---|---|
| floresta | madeira:0 200, erva:0 60 | madeira:1 20, erva:1 10, madeira:2 4, erva:2 3 | |
| campo | erva:0 80, madeira:0 40 | erva:1 8 | |
| brejo | erva:0 90, madeira:0 60 | erva:1 20, erva:2 5 | |
| serra | metal:0 150, madeira:0 60 | metal:1 20, metal:2 5 | |
| caverna | metal:0 100 | metal:1 30, metal:2 6 | |
| ruína | metal:0 40, erva:0 30 | metal:1 10 | metal:2 4 |
Os ermos do mundo (tabelas_regiao.py:28): floresta 1, floresta 2, serra 3, brejo 2, campo 1, caverna 2. **Não há ermo de ruína nem brejo/caverna 3**: hidra e basilisco nunca nascem fora de masmorra, e o único "coração" é a serra. Mais 6 arrabaldes de perigo 1 (tabelas_porta.py:102, porta.py:805). Aumentar o mundo (DESENHO) passa por `R.ERMOS` e por uma entrada no save.

### 2.2 As funções
`coleta_de(E,lid)`156 · `coleta_teto(E,lid)`157 (os dois FILTRAM por `le_materia(b)[0] in K.COLETA`: chave nova some calada) · `coleta_base(cat)`181 · `coleta_contra(E,lid,bem,p)`184 · `coleta_rende(bem,margem,ha)`206 · `coleta_pede(p,bem)`211 · `ferramenta_coleta(E,p,bem)`217 · `coleta_conta`225 (a conta que a tela mostra: tem de ser a do dado) · `_abre(E,pid,quer,ermo,alvo,blocos,com,tira,...)`360 (recusas) · `coletar(E,pid,bem,...)`458 · `_bloco_coleta(E,pid,L)`581.
Ordem de UM bloco (`_bloco_coleta`): `ato.passa` (tempo, treino) → `coleta_fx.abre/bate(teste.rola)` → `coleta_rende` + `unica_oficio.rendeu` → `atributos.achado` (a sorte, +1) → `coleta_fx.rende(b,bem,q,ha) -> {q, carga:{chave:n}, ermo:{chave:n}}` → um evento `'coletar'` com `lugar.coleta.X −n` e `pessoa.carga.X +n` + `unica_gente.colheu` → o acaso (fluxo `caca|pid|acaso`) → encontro.
`coleta_fx.rende` monta chaves `f'{nome}:{cat±1}'` (`sangue_da_terra` sobe a categoria, `veio_irmao` dá 1 da de baixo): com material de nome precisa devolver o genérico da família, ou recusar o efeito.
O coletor contratado (`contrato._dia_do_coletor`, 237) refaz a conta com fluxo `coletor|k` e guarda em `marca.oficina_guarda` (`_guarda`, 287; `_entrega`, 292). Gancho posto só na caça deixa o coletor sem o material novo.
Perigo da coleta: `caca.acaso(E, ermo)` (176; `ACASO_CADA=1500`, teto .5) a cada bloco; não há perigo próprio do material (gás, desabamento, veneno): é espaço livre.
A volta da matéria: `caca.virada` (976): `teto × volta` por dia, fluxo `caca|lid|BEM|volta` (por bem: acrescentar bem não mexe nos outros).
Janela (estação, lua, hora): não existe na coleta. `estado.estacao(E)` (155; M.ESTACAO=91 dias) e `ceu.py:86` já dão o que olhar.

## 3. A CAÇA
Estado em `gente[pid].marca.caca = dict(ermo,casa,quer,alvo,restam,com,dia,desde,fase('procura'|'encontro'|'luta'),encontro,luta,lutas,parou,sangue[,tira])`.
`_bloco_caca`488 → `_encontro`672 → `atacar`690 / `fugir`743 → luta (luta.py) → `acerta(E,pid)`787 → `sangue`878 → `volta`911.
Encontro: `dict(especie, n, viu='caçador'|'bicho', margem, escuro[, toca, feridos, perseguiu])`.
`K.TETO[espécie]=(perigo desde, teto)`: corça 1,80 · ratazana 1,90 · javali 1,40 · lobo 1,12 · surucucu 1,8 · urso 1,3 · pantera 2,2 · aranha 2,6 · grifo 2,2 · trasgo 2,2 · basilisco 3,1 · serpe 3,1 · hidra 3,1 · dragão 3,1.
`K.fauna(habitat,perigo)` (143) só olha TB: criatura só entra no ermo por covil, evento ou arrabalde. `caca.povoa(E,lid,habitat,perigo,vizinho,longe_,cheio,como)` (999) grava teto e contagem num evento `gera`, UMA vez (recusa povoar por cima).
Cria (`virada`): fera comum por dia `c × K.cria(cat) × (1−c/teto)` com `CRIA=[.04,.025,.01]`; menos de 2, espera um par de fora (60/100/180 dias); CHEFE renasce com chance 1/dias, `CHEFE_NASCE={3:180, 4:364, 5:0}` (o Lendário não renasce). Quem não é `fera` não cria aqui.
Rastro: `RASTRO_BASE=20` + arisco por categoria + 4 se chefe + falta. `INDOLE[espécie]=(ousadia, investe)`; sem registro, `INDOLE_PADRAO=(.6,.5)`.

## 4. O DESPOJO

### 4.1 A função
`bichos.despojo(esp, sorte=None, cat=None) -> (bens: {chave:n}, nucleo: item|None)` (bichos.py:130). De cada bem da tabela sai `randint(ceil(q/2), q)`: **um sorteio por bem, na ordem do dict, e nenhum se q==1**. Acrescentar bem no FIM do dict não muda os anteriores; no meio, muda. `cat` = a categoria de quem morreu (`cat_corpo` da luta): `na_cat` (120) desloca a categoria da matéria. Núcleo só se `e['nucleo']` e `c >= TB.NUCLEO_DESDE (3)`.
Espécie de TC vai para `criaturas.despojo` (215), que SEMPRE devolve núcleo `None`.
O item do núcleo: `{'tipo':'nucleo','cat':3,'nome':'núcleo de serpe','dur':[1,1],'dono':'eu','onde':None,'de':'serpe','abatido':'eu','historia':['Dia 40: tirado de serpe por ...']}`. `de` = chave de espécie, de dragão (`dragão-da-serra-adulto`) ou de chefe (`necromante`).

### 4.2 Como morreu
Em `caca.acerta` (`bs`), `masmorra.acerta` (`f`, `fc`) e `dragoes.depois_da_luta` (`f`) o lutador final está à mão: `f['estado'], f['pv'], f['pvmax'], f['feridas'] ([parte, grave...]), f['agressor'], f['cat_corpo'], f['nome']`. Dá para saber onde foi ferido e por quem; NÃO vi guardado o golpe/elemento que matou (conferir no mapa da luta).

### 4.3 Os 8 lugares que tiram despojo
| arquivo:linha | quem | fluxo do dado | núcleo |
|---|---|---|---|
| caca.py:810 `acerta` | bicho do ermo | `caca\|pid\|despojo\|lutas\|i` | nasce, com `abatido` |
| masmorra.py:1359 `acerta` | cada morto da sala | `masmorra\|pid\|despojo\|lutas\|i` | nasce, SEM `abatido` |
| masmorra.py:1378-1390 | o chefe da sala | `masmorra\|pid\|despojo_chefe\|lutas` | nasce se cat>=3 ("núcleo do necromante"), sem `abatido` |
| dragoes.py:213 `depois_da_luta` | o dragão (registro `lugar.dragao`) | `dragão\|lid\|corpo` | "o coração de NOME" (229-233), do adulto para cima |
| viagem.py:396 | encontro de estrada | `viagem\|despojo\|pid\|feitos\|i` | **`nuc` é jogado fora** |
| batida.py:639 `da_luta` | guarda da noite | `porta\|despojo\|i` | `[0]` só: descartado |
| rivais.py:424, 480 | rivais (fora da cena) | (não tira matéria) | criam o núcleo À MÃO, sem passar por despojo |
| criaturas.py:405 `depois_da_luta` | a toca: só prata e bens do estoque | (nenhum) | (nenhum) |
Depois do despojo, em caca e masmorra: a Sorte soma 1 em `mat[0]` = a PRIMEIRA chave em ordem alfabética entre as que têm categoria (caca.py:817, masmorra.py:1407): nome novo que comece por "a" passa a ser o premiado. Aí `unica_oficio.carcaca(E, leva, esp, bens, s)` (só na caça) e a divisão igual entre `ficaram`.
**Armadilha:** `caca.acerta` devolve `ids_nucleos` contando do `seq` para trás (`seq − k`): se o mesmo evento criar outros itens (partes de chefe) DEPOIS dos núcleos, os ids saem errados. Criar as partes ANTES dos núcleos na lista de efeitos, ou num segundo evento.

### 4.4 Quem morre e não deixa nada
fogo-fátuo, alma-penada, espectro, vampiro: `despojo={}`. Necromante e bruxa do brejo: são `molde` de gente, sem `povo`/`especie`: só o núcleo do necromante (cat 3); a bruxa (cat 2), nada. **O chefe da TOCA na caça** (xamã, senhor da guerra) é tirado de `bs` pelo nome (caca.py:800-801) e `criaturas.depois_da_luta` só zera `covil.chefe`: nem matéria nem peça. Dragão jovem e filhote: sem núcleo. Basilisco e gigante (cat 3): não são chefe, sem núcleo.

## 5. TODAS AS ESPÉCIES (cat/grau/nível/mão · corpo · traços · o que deixa · onde)
Registro de espécie (TB `_esp`): `nome, plural, artigo, cat, grau, nivel, instinto, atributos, armas, couro, tamanho, tracos, moral, coragem, bando, despojo, nucleo, chefe, habitat`. GRAUS: 0 F/E, 1 D, 2 C, 3 B, 4 A, 5 S. O couro do bicho: pelo=couro, escama=malha, carapaça=placa.

### 5.1 Bichos (tabelas_bichos.ESPECIES, 14)
| espécie | c/g/nív/mão | corpo | traços | despojo (máximo) | habitat | bando |
|---|---|---|---|---|---|---|
| corça | 0 F 4/0 | médio pelo | — | comida6 couro:0×2 osso:0×1 | floresta, campo | 1-2 |
| ratazana | 0 F 3/0 | pequeno pelo | matilha | comida1 couro:0×1 | brejo, ruína, caverna | 3-6 |
| javali | 0 E 10/0 | médio pelo | investida | comida6 couro:0×2 osso:0×2 | floresta, brejo | 1 |
| lobo | 1 D 20/2 | médio pelo | matilha | comida3 couro:1×2 osso:1×1 | floresta, serra, campo | 3-5 |
| surucucu | 1 D 25/2 | médio escama | bote, veneno | comida2 couro:1×2 osso:1×1 peçonha:1×1 | brejo, floresta, ruína | 1 |
| urso | 1 D 35/4 | grande pelo | agarra | comida10 couro:1×4 osso:1×2 | floresta, serra, caverna | 1 |
| pantera | 2 C 50/6 | médio pelo | bote | comida4 couro:2×2 osso:2×1 | floresta, serra | 1 |
| aranha | 2 C 45/2 | médio carapaça | veneno | couro:2×1 osso:2×1 peçonha:2×1 | caverna, ruína, floresta | 2-3 |
| grifo | 2 C 55/6 | grande pelo | voa | comida6 couro:2×2 osso:2×2 | serra | 1-2 |
| trasgo | 2 C 55/2 | grande pelo | regenera | couro:2×3 osso:2×3 | brejo, caverna, ruína | 1 |
| basilisco | 3 B 90/6 | grande escama | couraça, veneno | couro:2×5 osso:2×4 peçonha:2×2 | ruína, caverna, brejo | 1 |
| serpe (CHEFE) | 3 B 100/4 | enorme escama | sopro, veneno | comida12 couro:2×6 osso:2×5 peçonha:2×2 + núcleo Épico | serra, ruína | 1 |
| hidra (CHEFE) | 4 A 150/6 | enorme escama | regenera, veneno, apavora | couro:2×8 osso:2×6 peçonha:2×3 + núcleo Único | brejo, ruína | 1 |
| dragão (CHEFE) | 5 S 220/8 | enorme escama | voa, sopro, couraça, apavora | couro:2×12 osso:2×10 + núcleo Lendário | serra, ruína | 1 |
TRACOS (lista fechada de 10, cada um com prova): matilha, bote, investida, veneno, agarra, voa, regenera, apavora, couraça, sopro.

### 5.2 Criaturas (tabelas_criaturas.ESPECIES, 19)
| espécie | c/g/nív/mão | corpo | traços | despojo | habitat | bando |
|---|---|---|---|---|---|---|
| goblin (povo) | 0 F 8/0 | pequeno | noturno | metal:0×1 couro:0×1 | caverna, ruína, floresta | 2-4 |
| orc (povo) | 1 D 15/0 | médio | noturno | metal:1×1 couro:1×1 | serra, caverna, ruína, campo | 2-4 |
| ogro (povo) | 2 C 45/4 | grande pelo | — | comida4 couro:2×2 osso:2×2 | serra, caverna, brejo | 1-2 |
| homem-lagarto (povo) | 1 D 20/2 | médio escama | — | couro:1×2 osso:1×1 | brejo | 2-3 |
| gigante (povo) | 3 B 100/6 | enorme pelo | — | comida12 couro:2×8 osso:2×6 | serra | 1 |
| esqueleto (povo) | 0 E 10/2 | médio | sem vida, ossos, noturno | osso:0×1 metal:0×1 | ruína, caverna | 2-4 |
| cavaleiro-da-cova (povo) | 3 B 90/6 | médio | sem vida, noturno | metal:2×3 osso:2×1 | ruína | 1 |
| corpo-seco | 0 E 8/0 | médio pelo | sem vida, agarra, noturno | osso:0×1 | ruína, brejo, caverna | 1-3 |
| carniçal | 1 D 22/2 | médio pelo | sem vida, veneno, matilha, noturno | osso:1×1 peçonha:1×1 | ruína, caverna | 2-4 |
| múmia | 2 C 50/4 | médio pelo | sem vida, agarra, apavora, amaldiçoa | pano3 osso:2×1 | ruína | 1 |
| fogo-fátuo | 1 D 18/2 | pequeno | voa, imaterial, lança | NADA | brejo, ruína | 1-3 |
| alma-penada | 1 D 20/2 | médio | sem vida, imaterial, apavora | NADA | ruína, brejo | 1-2 |
| espectro | 2 C 55/6 | médio | sem vida, imaterial, dreno, amaldiçoa | NADA | ruína | 1 |
| golem-de-barro | 1 D 30/2 | médio escama | sem vida, resiste | metal:0×2 | ruína, caverna | 1-2 |
| gárgula | 2 C 40/2 | médio carapaça | voa, bote | osso:2×1 metal:1×2 | ruína, serra | 1-2 |
| elemental-do-fogo | 2 C 60/6 | médio | sem vida, ardente, resiste | carvão6 | caverna, ruína, serra | 1 |
| harpia | 1 D 22/2 | médio pelo | voa | comida1 couro:1×1 osso:1×1 | serra, ruína | 2-4 |
| lobisomem | 2 C 55/6 | médio pelo | regenera, amaldiçoa, noturno | couro:2×2 osso:2×1 | floresta, campo | 1 |
| vampiro (CHEFE) | 3 B 100/6 | médio | dreno, regenera, apavora, noturno, lança | NADA (núcleo Épico só na masmorra) | ruína | 1 |
Traços novos (`T.TRACOS_NOVOS`, frases em `TC.TRACOS`): resiste, imaterial, amaldiçoa, lança, sem vida, ossos, dreno, ardente, noturno. `TC.PECONHA_ATE=2`.

### 5.3 Dragões (tabelas_dragoes.ESPECIES, 15 = 3 tipos × 5 idades; chave `TIPO-IDADE`)
| idade | c/g/nív/mão | corpo | traços comuns | despojo | núcleo |
|---|---|---|---|---|---|
| filhote | 1 D 30/2 | médio | sopro | comida4 couro:1×3 osso:1×2 | não |
| jovem (chefe) | 2 C 80/6 | grande | sopro, apavora | comida10 couro:2×5 osso:2×4 | não |
| adulto (chefe) | 3 B 110/6 | enorme | + couraça | couro:2×8 osso:2×6 | Épico |
| velho (chefe) | 4 A 160/6 | enorme | + resiste | couro:2×10 osso:2×8 | Único |
| ancião (chefe) | 5 S 220/8 | enorme | igual ao velho | couro:2×12 osso:2×10 | Lendário |
- `dragão-da-serra-*`: + voa; serra, ruína; fase a 30% (foge ou arde). `verme-do-brejo-*`: + veneno; brejo; + peçonha:1×1 (filhote) ou peçonha:2×2; fase a 50% (agarra). `dragão-das-grutas-*`: + noturno, agarra; caverna, ruína; fase a 50% (dreno).
- O dragão é INDIVÍDUO: `lugar.dragao = {'nome':'a Fome da Serra','tipo':'serra','idade':'ancião','dorme_ate':747,'punhados':0,'vila':None,'desde':1,'ataques':0,'fama':[],'prata_sono':1718}` (o de hoje, em covil_dos_sinos_3). `dragoes.poe`255, `monta`137, `depois_da_luta`194, `virada`350.
- O `dragão` de TB é outro bicho (contagem do ermo): há 1 em penhascos_das_aguas, sem nome nem covil.

### 5.4 Os chefes com ficha própria (tabelas_criaturas.CHEFES, 6)
| chefe | c/g/nív | de que é feito | o que faz | lacaios | o que deixa hoje |
|---|---|---|---|---|---|
| xamã goblin | 1 D 22 | povo goblin | mau-olhado, medo, sangria; fase 50% brado | 11 goblins | masmorra: metal:1, couro:1 (1 de cada); toca: NADA |
| senhor da guerra | 2 C 60 | povo orc | encanto do medo; fase 50% brado | 8 orcs | masmorra: metal:2, couro:2; toca: NADA |
| necromante | 3 B 85 | molde bruxa | sangria, nó, medo; ergue 3 a 70% e a 35% | cavaleiro-da-cova + 6 esqueletos cat 2 | só o núcleo Épico |
| bruxa do brejo | 2 C 55 | molde bruxa | mau-olhado, medo, sangria, nó; fase 40% amaldiçoa | trasgo, 3 fogos-fátuos, 2 afogados | NADA |
| vampiro | 3 B 100 | espécie vampiro | dreno, medo, sangria; fase <30% amaldiçoa | 3 carniçais, 3 lobos | masmorra: só o núcleo; caça: NADA |
| guardião da cripta | 0 E 25 | povo cavaleiro-da-cova | fase 50% ergue 2 | 2 esqueletos | metal:0 até 3, osso:0×1 |
As peças que o chefe veste (talismã Épico do necromante, machado Raro do senhor da guerra) são de cena: não vi nada que as ponha no Livro de Itens.
**Como nascem.** Masmorra: `MOLDES[molde]['chefe']` pela categoria do último nível (tabelas_masmorra.py:56): cripta 0/1 guardião, 3 necromante · mina e toca 1 xamã, 2 senhor da guerra · ruína 2 bruxa, 3 necromante · covil 3 serpe, 4 hidra, senão dragão (masmorra.py:2088). Grava `sala.chefe={'qual','vivo','ergue','ergueu'}` (masmorra.py:2038). O vampiro não está em molde nenhum: só nasce por mão do Mestre. Toca (`TC.COVIS`): goblin teto 16, xamã com 12 cabeças por 30 dias; orc teto 12, senhor com 10 por 60 (`criaturas.virada`:400).
**Nome e covil.** Só o dragão tem nome próprio (12 em TD.NOMES, + listas do gera.py). O chefe de TC tem nome de tipo ("o necromante"): os DOIS necromantes vivos hoje são indistinguíveis. `criaturas.no_cenario` (306) e `caca._nomes_chefes` (542) acham o chefe PELO NOME: dar nome próprio pede guardar em `sala.chefe`/`covil` um campo (`nome`) e fazer esses dois lerem dele.
**Vivos no save:** guardião (2 criptas), senhor da guerra (mina_da_nevoa_11, toca_do_touro_14), necromante (ruinas_da_garca_35, ruinas_do_urso_34), xamã (toca_do_sal_13, e a toca de souto_das_aguas), serpe e dragão (penhascos_das_aguas), dragão ancião dormindo.

### 5.5 Pôr espécie nova
- Nova página (ex.: `tabelas_monstros.ESPECIES`, mesma forma de TB). Os que resolvem espécie: `estado.especie` (470), `bichos.especie` (60), `bichos.despojo` (130), `bichos.ameaca` (165), `bichos` lista (293), `unica_oficio.py:733`, `nome_lamina.py:646`, `conta.py:146`, `magia.py:988-991`.
- Os que tratam "não está em TB" como CRIATURA e chamam `criaturas.*`, que sai com erro: `caca.py:713`, `viagem.py:343`, `masmorra.py:1201` (`criaturas.no_cenario`), `criaturas.py:71,199`. São o risco maior de página nova: os dragões já passam por aí, seguir o caminho deles.
- Os que só consultam TB para artigo/arma: luta.py:265, 811; unica_luta.py:2003, 2126; magia.py:1005 (erram o gênero, não quebram).
- Fauna: `K.TETO` + `K.fauna` (filtra `esp in TB.ESPECIES`) e `K.INDOLE`; masmorra: `MOLDES[..]['mora'/'fora'/'covil'/'chefe']`.
- `estado._FEMEA` guarda em cache os nomes femininos de TB e TC: página nova fica de fora se não entrar ali.
- Traço novo: `T.TRACOS_NOVOS` + frase em `TC.TRACOS` (provas_criaturas: os dois conjuntos IGUAIS) + a luta; `pessoas.py:153` recusa o desconhecido; `estresse.py:270,298,305` SORTEIA de `T.TRACOS_NOVOS` (a lista maior muda todas as sementes do estresse). Fraqueza/resistência por elemento fica melhor como CAMPO da espécie (`fraco=(..)`, `forte=(..)`), passado por `bichos.bicho(...)['bicho']`, do que como traço.

## 6. A MASMORRA (tesouro)
`masmorra.gera(E, molde, nome, vizinho, niveis, cat, longe, origem) -> efeitos` (1977): UM fluxo `masmorra|gera|mid` para tudo; um dado a mais muda toda masmorra nova (e as provas que a montam com semente fixa).
`TESOURO = dict(prata=(20,4), salas=(2,4), pecas_cada=3, acima=('escondida','chefe'), maldita=1/6, pocoes=(1,2), guardado=.5)`: a prata é 20×4^cat por sala. Cai prata, peça e cura. **Não cai matéria.** `MOLDES['mina']['minerio']=True` existe e ninguém o lê: é o lugar natural do minério de nome.
`_peca_comum` (1969) escolhe por `rs.choice`; `leva_magia.achado` pode trocar por escrito. `pegar` (1489) distribui. No gerador do mundo, a peça de cat>=3 da masmorra é jogada fora (gera.py:162, "o raro é contado").
Sala e masmorra não podem ter `coleta` nem `bichos` na masmorra (estado.py:2730): o veio de uma sala pede um campo novo da sala, ou entrar em `sala.estoque` (que `pegar` já reparte; ali a chave só é conferida na hora de ir para a carga).

## 7. O MERCADO
- Preço = `C.base(bem) × √(alvo/estoque)`, preso entre .4 e 3. Compra ×1.10; a loja paga .60 (+.05 por grau de comércio); peças .40 (até .60).
- Bens: comida, lenha 1, carvão 2, sal 3, pano 5, remédio 8, ferramenta 12. **Matéria** `BASE_MATERIA` metal 3, couro 2, osso 1, madeira 2, erva 2 (peçonha 2), ×6 por categoria: metal 3 / 18 / 108. Épico seguiria em 648, Lendário 23.328: pôr tabela própria para o alto, não a potência.
- Consumo por pessoa/dia: metal .01, couro .01, osso .005, madeira .02, erva .01, ÷6 por categoria. `alvo = consumo × povo × 30 dias` (o de bem sem consumo cai em `ALVO_MIN`).
- `base(bem)`:43, `bens_magia()`:57, `bens()`:68, `consumo(bem)`:95 em tabelas_mercado.py. mercado.py: `_base`174, `alvo`181, `fator`192, `preco`193, `lote`205, `custa`216, `paga`221, `comprar`292, `vender`308, `vender_cesta`329, `virada`548, `funda`573, `ver`781.
- `C.bens()` é a TABELA da mesa e o que `funda` abre no mundo novo: não acrescentar nela (MESA com teto de tamanho e as provas de mercado varrem). O bem que só `C.base` conhece já se compra e vende, e aparece em linha à parte (`_linha_rara`:689 é o molde).
- `mercado.virada`: fluxo por bem (`mercado|lid|BEM|produz` / `consome`): bem novo não mexe nos velhos.
- **A feira rara** (Dia 310): `efeitos_rara(E,lid)`656 devolve `[['lugar',lid,'produz.metal:2','poe',x], ['estoque',lid,'metal:2','soma',n], ['lugar',lid,'feira_rara','poe',dia]]`, só em capital e cidade; `produz = .55 × consumo`, o que assenta o estoque em 30% do alvo e o preço em 1,82× (metal ~196). `funda_rara`676 aplica; `raras`725 lista. Aberta em 3 lugares. É o molde pronto para uma feira de material de nome.
- `C.valor_peca`/`mercado.valor(it)`355 não olham a matéria nem o núcleo; `_feitio(it)`362 diz quais peças são "iguais" para o balcão: peça com essência precisa entrar aí, ou conta como repetida.
- O proibido: `C.CRIME=('veneno',)` recusa por NOME na loja (176) e `magia_mundo.py:771` avisa do guarda.

## 8. O CONTRATO E A MARÉ
- contrato.py: `diaria`65, `pede`119, `contrata`164, `coletor(E,eu,k,bem,ermo,so_conta)`209, `_dia_do_coletor`237, `virada`332, `ida`389, `_raras_de`401, `de_onde(E,pid,bem)`409 (a frase "De onde vem o metal Raro": só `FEIRA_RARA_CAT`), `efeitos_coletores`485, `efeitos_entrada_materia`505. `tira_ate(p)`:48 = a categoria mais alta que a mão tira, só até MATERIA_ATE.
- **O molde da entrada no save**: `efeitos_entrada_materia(E) -> [(tipo do evento, efeitos, texto)]`, sem aplicar; quem aplica é `etapa310.py entrada` com um marco; rodar de novo devolve `[]`. A prova confere prata, gente e itens iguais. Repetir esta forma para os materiais, ermos e espécies.
- mare.py NÃO é matéria: é a magia na gente (`gente_nova`, `magia_da_vida`, `pocoes(E,lid)`245, `efeitos_entrada_magia(E)`265, `vale(E)`26 pelo marco em `mundo.oculto`). Serve de segundo molde de entrada: monta os eventos numa cópia, um sobre o outro. Avisa: quem aplica, aplica logo e sem outro que crie item no meio (as peças levam o número da vez). O segredo que o `turno.py fecha` esconde se reconhece pelo TEXTO do evento.

## 9. O NÚCLEO HOJE (fora do tema, mas nasce aqui)
Entra na obra só se `cat > MATERIA_ATE` e da categoria EXATA (oficio.py:835-845); abaixo disso a obra RECUSA núcleo (oficio.py:1002, alquimia.py:101). A lei nova (opcional do Épico ao Lendário, obrigatório na Mítica) troca essas linhas e `O.FORJA_ATE=5` (tabelas_oficio.py:11; a recusa em oficio.py:805; também 1354 e 2061). `it['nucleo_de']=L[nid]['de']` é gravado (oficio.py:1158, 1369) e **ninguém o lê**: gancho pronto do poder do monstro, com a CHAVE da espécie. Outros usos: dons (grau 5 e Laço de Núcleo por `abatido`), encanto, alquimia, rivais `_r_forja`, unica_oficio 888-906. `abatido` só é posto na caça e em `_r_chefe`: matar na masmorra ou um dragão não dá o Laço de Núcleo (parece esquecimento; decidir).

## 10. O JOGO VELHO (compendio/06_essencias_materiais.md)
Lá cada categoria tinha B (bônus) e D (dado): Incomum 1/1d4, Raro 2/1d6, Épico 3/2d6, Único 5/3d6, Lendário 8/5d6, Mítico 12/10d6, Primordial 20/20d6.
| essência | par | na arma | na armadura | na ferramenta | defeito |
|---|---|---|---|---|---|
| Fogo | Gelo | +D fogo | resiste fogo e frio | têmpera | molhado, racha |
| Gelo | Fogo | −B Defesa do alvo | resiste fogo | não empena | quebradiço no calor |
| Vento | Terra | alcance, empurra | Defesa contra projétil | mais leve | leve demais |
| Terra | Vento | derruba | proteção +B | matéria | pesa o dobro |
| Água | Raio | ignora B de Defesa | resiste fogo e veneno | sorte da obra | enferruja |
| Raio | Água | dano que salta | quem golpeia leva 2B | processo | atrai tempestade |
| Vida | Podridão | cura por golpe | cura por hora | cura | apodrece sem uso |
| Podridão | Vida | infecciona | resiste doença | matéria | cheiro de morte |
| Sangue | Luz | +D em quem sangra | teste de morte | +B 1×/dia do dono | custa 1 PV/dia |
| Sombra | Luz | +B no escuro | esconder no escuro | sem brilho nem som | fraca ao sol |
| Luz | Sombra | cega no 18-20 | revela invisível | técnica | denuncia no escuro |
| Som | Silêncio | atordoa | ouve longe | processo | canta ao mover |
| Silêncio | Som | +B em quem não viu | imune a magia de voz | turno rende mais | ouve mal |
| Mente | Fome | tira B da próxima ação | contra medo e encanto | técnica | sussurra à noite |
| Tempo | Sorte | 1 ataque a mais/luta | desfaz 1 golpe/dia | mais rápida | envelhece o dono |
| Peso | Vento | +2B dano, −1 ataque | não cai | matéria | afunda |
| Sal | Água | dobro contra mortos | morto não atravessa | nunca enferruja | seca a pele |
| Força | Fome | +5B Força | +5B Vigor | técnica pesada | cansa |
| Veneno | Vida | D por rodada | imune a veneno | alquimia | mata plantas |
| Sorte | Tempo | crítico no 19 | +B 1 teste/dia | sorte da obra | um revés por semana |
| Elo | Fome | corta laço mágico | sente aliados | encantar | perder dói |
| Metal | Podridão | quebra arma no 20 | contra lâmina | matéria e processo | pesado e frio |
| Fome | Vida | rouba 2B PV | devora 1 magia/dia | matéria (dobro de carvão) | come sangue e magia |
| Espinho | Fogo | prende | quem agarra sangra | conserta-se | floresce e pesa |
Pares mútuos (7): Fogo-Gelo, Vento-Terra, Água-Raio, Vida-Podridão, Sombra-Luz, Som-Silêncio, Tempo-Sorte. As outras 10 (Sangue, Mente, Peso, Sal, Força, Veneno, Elo, Metal, Fome, Espinho) apontam para quem não aponta de volta: o PROGRAMAR pede oposta dos dois lados, logo estas precisam de par novo.
**O que funcionava lá:** nome fixo em lista fechada; categoria + essência + origem + UM efeito por peça; o defeito sempre à vista; a parte do monstro com uso próprio (presa, couro, olho, osso, glândula, sangue, asa); a mesma essência somada sobe um degrau, a vizinha soma, a oposta sai instável; coração de Épico para cima = núcleo da categoria e da essência do bicho; "—" para o que ninguém sabe. **O que não trazer:** os nomes próprios de lá (o metal que come magia chama-se vaduar no Ferir) e os números B/D crus (a régua do Motor 10 é outra). Preço por quilo lá: 10-15, 40-60, 150-250, 600-1000, 2500-4000, 10000+ só em leilão: a curva ×4 é mais mansa que o ×6 daqui.
**Falta aqui, comparado:** essência, nome, defeito, origem, parte, combinação. **Já é melhor aqui:** a conta da matéria fecha, o ermo se esgota e volta, o preço responde, o dado é auditável.

## 11. OS GANCHOS
| # | onde | entra → sai | para quê |
|---|---|---|---|
| G1 | tabelas_mundo.py:57 (funções novas `familia`, `materia_teto`) | nome → base / teto | a língua comum; tudo o mais depende dela |
| G2 | estado.py:463 e 544 | `(n,c)` → aceita | carga, estoque, coleta, obra |
| G3 | estado.py:357 `nome_bem` (e oficio.py:780, caca.py:85) | chave → nome à mesa | mostrar o nome e o adjetivo |
| G4 | tabelas_mercado.py:43 `base`, :95 `consumo` | chave → preço / consumo | vender e comprar; antes do teste de MATERIA_ATE |
| G5 | mercado.py:656 (função irmã `efeitos_feira_nome`) + gera.py:187 | `(E,lid)` → efeitos | a feira do material de nome |
| G6 | bichos.py:142 e criaturas.py:225, antes do `return` | `(esp, bens, c)` → bens | trocar `couro:2` por couro da espécie sem dado novo (conta igual). Vale para os 6 chamadores que passam por ali |
| G7 | caca.py:813, masmorra.py:1364 e 1390, dragoes.py:213 | `(E, esp, f, leva, i)` → (efeitos, bens a mais, linhas) | a parte de chefe: precisa de `E`, do lutador `f` e de quem tira. Chave própria: `partes\|onde\|lutas\|i` |
| G8 | criaturas.py:414 (chefe da toca caiu) | `(E, lid, qual, quem)` → efeitos | o xamã e o senhor da guerra deixarem algo na caça |
| G9 | viagem.py:396, batida.py:639, rivais.py:424 e 480 | núcleo e partes | os caminhos que hoje perdem ou inventam núcleo |
| G10 | caca.py:602 (logo depois de `coleta_fx.rende`, antes do evento) E contrato.py:259 | `(E, tq, ermo, g)` → g | achar o material de nome na coleta; os DOIS lugares |
| G11 | tabelas_caca.py:148 `materia(habitat,perigo)` | → `{chave:teto}` | ermo NOVO já nasce com ele; o ermo velho, só pela entrada |
| G12 | caca.py:993 (virada, a volta) | `(E, lid, bem)` → vezes | janela: estação, lua, dia; 0 fora dela |
| G13 | masmorra.py:2084 (em `gera`, depois de `ef = poe(E, pl)`) | `(E, mid, molde, niveis)` → efeitos `['estoque', sala, chave, 'soma', n]` | minério e tesouro, com fluxo próprio `masmorra\|materia\|mid` |
| G14 | estado.py:470, bichos.py:60 | chave → registro | a página nova de espécies |
| G15 | tabelas_mundo.py:136-157 `MODULOS.append('X')` | módulo com `virada/voce/mesa/so_mestre/retomar/recusa_fecha/bloco/vestiu/pode_vestir` | ligar módulo novo sem tocar em ato.py nem turno.py; a ordem é a da virada: pôr no FIM |
| G16 | contrato.py:409 `de_onde` | `(E,pid,bem)` → frase | dizer de onde vem o material |
| G17 | oficio.py:1158 (`nucleo_de`) | chave da espécie → poder | o poder do monstro na peça |
| G18 | `efeitos_entrada_X(E)` + um `etapaX.py entrada` | E → [(tipo, efeitos, texto)] | pôr tudo no save de Dia 432, uma vez, com marco |

## 12. AS ARMADILHAS
1. **Cópias do dado:** `lugar.teto`/`coleta_teto` (nascimento do ermo), `it.nucleo_de` e `it.de` (texto da chave): renomear espécie ou material depois de no save quebra. Escolher a chave e não mudar.
2. **Cache:** `estado._FEMEA`, `estado._PAGINAS`/`_TC`, `estado._MODS` (módulos importados uma vez), `bichos._tc/_td`. Prova que troca tabela em tempo de execução precisa limpar.
3. **Sementes:** nunca rolar dentro de `caca|pid|acaso`, `coletor|k` (decide coleta, bicho, fuga e ferida em seguida), `covil|lid|dia`, `masmorra|gera|mid`, `*|despojo|*`. `estado.sorte` inclui dia e bloco: para o que é do mundo e não do momento (o veio do ermo, o segredo do material), usar `estado.sorte_fixa`.
4. **Listas fechadas nas provas:**
   - provas.py:405-407: todo bem com `:` do despojo de TB tem nome em `M.MATERIAS` e categoria == `min(cat da espécie, 2)`; :412 pede 12 a 16 espécies, 8 a 12 traços e todos em uso. Por isso o couro da espécie entra na SAÍDA de `despojo` (G6), não na tabela.
   - provas_criaturas.py:28 `QUANTAS=(15,25)`; :109-110 o despojo de TC; :111 as duas trancas (nada de TC em TB); :112 frases == TRACOS_NOVOS; :316 bicho de veneno dá `peçonha:N` (a chave genérica na tabela; e `sai` olha `startswith('peçonha:')` na SAÍDA: a peçonha da espécie quebra esta prova, atualizar junto).
   - provas_4b.py:67 repete os limites 8-12 e 12-16.
   - provas_caca.py:190, 531-550, 936-940: 1 núcleo por serpe e `couro:2 >= 3` na carga de quem a matou (muda se o couro virar de espécie). :1323 e :1307-1391: a borda não rende Raro.
   - provas_masmorra.py:439: o metal do guardião. provas_mercado.py:91, 162, 248, 670: varrem `C.bens()`; a feira rara com 5 matérias.
   - provas_dragoes.py:175, 182: o jovem não dá núcleo; o adulto dá UM, chamado "o coração do Brasido".
   - provas_unicas.py:114 varre `M.MATERIAS`. provas_regiao.py:115-117: 8 masmorras e a conta exata de peças por categoria.
5. **`oficio.materia_do_mundo`** (785) soma toda chave com categoria: a conta de conservação das provas inclui os nomes novos; quem transforma matéria (liga) precisa gastar e criar no mesmo evento.
6. **Carga em massa:** `mercado.vender_cesta` ("vender tudo") leva tudo que `C.base` conhece: material de nome iria embora pelo preço de base. Pôr na exceção `C.de_usar` (tabelas_mercado.py:64).
7. **`cat=None` e `na_cat`:** despojo de bicho com `cat_corpo` diferente desloca a categoria até 2; o material de nome tem categoria FIXA: decidir (deixar o nome só quando a categoria bate, senão o genérico).
8. **A tela e o dado:** `coleta_conta` e `contrato.coletor(so_conta)` repetem a conta para mostrar; bônus novo entra nos dois lados ou a tela mente.
9. **O texto vaza:** o texto do evento vai à MESA e à HISTÓRIA; segredo de material não vai em `texto=` nem em `historia`. `so_mestre(E)` é a saída certa.
10. **Prata não nasce:** material caro vendido tira prata do caixa do lugar (o teto real do ganho é o caixa). A capital ainda assim compra um Lendário por menos do que vale: prever leilão/encomenda (encomendas.py:98, 185 casam por `le_materia(bem)[0]`).
11. **Balança:** a serra é o único ermo de perigo 3 e tem 5 metal:2 de teto com volta de .004/dia (1 a cada ~50 dias). Material de nome Épico na coleta sem subir `COLETA_MAO` seria tirado por qualquer Treinado: `coleta_mao` satura em 4.

## 13. O QUE NÃO FOI CONFERIDO
Nenhuma prova foi executada. Não li inteiros: luta.py/magia.py (traços e elemento), encanto.py, alquimia.py, rivais.py fora de 405-490, encomendas.py, unica_*.py (só as linhas citadas). Os números de linha são do commit 5b65687 e mudam com a primeira edição: procurar pelo nome da função.
