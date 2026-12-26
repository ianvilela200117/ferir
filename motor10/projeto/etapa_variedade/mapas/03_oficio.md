# Mapa 03: OS OFÍCIOS (forja, couro, encanto, alquimia, cozinha, coleta, oficina)

Só leitura do código no estado de hoje; as linhas são as do repositório antes da etapa. Módulos: `O` = tabelas_oficio, `M` = tabelas_mundo,
`TE` = tabelas_efeitos, `W` = tabelas_magia_mundo, `B` = tabelas_bancada, `IT` = itens. Categoria (índice): Comum 0, Incomum 1, Raro 2, Épico 3, Único 4, Lendário 5, Mítico 6, Primordial 7.
Os números de chance marcados "medido" saíram de `oficio.dist_valor` (conta pura, sem gravar).

## 0. O resumo em dez linhas
1. A matéria é uma chave `'nome:cat'` na CARGA de quem forja; existe de 0 a `M.MATERIA_ATE = 2`. Acima disso a "matéria" é a Rara mais um NÚCLEO.
2. `O.pede_nucleo(cat)` é literalmente `cat > M.MATERIA_ATE` (tabelas_oficio.py:285). "Precisa de núcleo", "não há matéria desta categoria" e "é alta" são a MESMA pergunta no código. A etapa separa as três.
3. Subir só o `MATERIA_ATE` para 5 abriria a matéria alta, mas mudaria sozinho teto, preço, despojo, coleta, validação e o conserto (seção 6).
4. A obra tem dois caminhos: LEI DO VALOR (forja e couro: quatro dados, `_remata_valor` :1099) e TESTE DE PASSAR (foco, amuleto, gravação, runa, pedra, leva, ajuste).
5. A peça nasce em DOIS lugares: oficio.py:1158-1159 e :1369-1370. É ali que entra qualquer campo novo.
6. `nucleo_de` só é escrito nesses dois pontos, e ninguém o lê. No save, 0 peças o têm.
7. O estado ACEITA campo novo no `['item','nasce',it]` e no `['obra','abre',reg]`; RECUSA mudar campo desconhecido de peça que já existe (estado.py:1102).
8. O efeito é sorteado por `oficio.sorteia` :1765, com chance igual, por semente fixa da peça (não é dado do jogo).
9. A Mítica é barrada em `O.FORJA_ATE = 5` (tabelas_oficio.py:11), lido em `oficio.molde` :805, `O.teto` :89-90 e `_remata_forja` :1354. Vetores de 6 posições quebram ou enganam com cat 6.
10. O reforço (bancada.cresceu :563) copia uma lista FECHADA de campos: campo novo fora dela se perde quando a peça cresce.

## 1. O caminho inteiro de uma obra

### 1.1 Assinaturas (oficio.py)
| o quê | linha | assinatura |
|---|---|---|
| conferir o pedido | 801 | `molde(tipo, cat, nome, familia, material, cobre, forma, talhe, oficio)` → `peca` |
| ofício da peça | 829 | `oficio_de(x)` = `O.oficio_da(tipo, material)` |
| matéria nominal | 830 | `materia_de(x, cat=None)` = `O.materia(tipo, cat, familia/forma, material, cobre)` |
| matéria da obra | 848 | `materia_da_obra(E, pid, peca)` (desconta o poupa-ferro) |
| achar o núcleo | 833 | `_nucleo(E, pid, cat, nid=None)` → id, ou sys.exit |
| a conta antes de abrir | 888 | `pede(E, pid, peca, quarto, capricho, un, molde)` → texto |
| abrir | 985 | `forjar(E, pid, peca, blocos, nucleo, molde, rancor, reforca, quarto, capricho, un)` → R |
| trabalhar | 1051 | `continua(E, pid, oid, blocos, vigilia, junto)` |
| fechar | 1078, 1091 | `remata(E, oid, fecha)`, `fecha(E, pid, oid)` |
| Lei do Valor | 1099 | `_remata_valor(E, o, fecha)` |
| teste de passar | 1344 | `_remata_forja(E, o, fecha)` (na 1ª linha desvia forja/couro para `_remata_valor`) |
| as parcelas | 567 | `partes_da_obra(E, pid, cat, oficio, lid, quarto, capricho, peca, w)` |
| a conta exata | 603 | `valor(E, pid, cat, oficio, lid, quarto, capricho, peca, un)` → c |
| conta do teste | 252 | `conta(E, pid, cat, oficio, lid, contra)` |
| largar | 1436 | `larga(E, pid, oid)` (0 blocos: matéria volta; 1+: some; núcleo fica) |
| conserto, ajuste | 1457, 1521 | `consertar(...)`, `ajustar(...)` |

### 1.2 A ordem, do pedido à peça
1. **`molde`** (ou `encanto.main` :260-264 para foco e amuleto). Recusa família fora de `O.MATERIA_ARMA`, categoria > `FORJA_ATE`. Chama `itens.item` só para conferir e dar nome. Devolve, por exemplo:
   `{'tipo':'arma','cat':3,'nome':'espada Épica','familia':'espada'}` · armadura: `{'tipo','cat','nome','material':'placa','cobre':[...],'talhe'?}` · foco: `{...,'forma':'varinha'}` · ferramenta: `{...,'oficio':'forja','forma':'martelo'}`.
2. **`forjar`** :985, nesta ordem: `_vivo` → banca → `escolha_ok` → `unica_oficio.abre` (A) → `materia_da_obra` e `A['muda'](mat)` (:997) → falta matéria = sys.exit (:998) → talho / `_molde_ok` → **:1001 núcleo** → **:1002 recusa núcleo em obra baixa** → **:1003 `reg`** → reforço (:1009-1020) → rancor → `ef` :1025 → `estado.aplica` :1030 → `continua`.
3. **`continua`**: exige estar no lugar da obra; o núcleo tem de seguir na mão (:1059); cada bloco passa por `ato.passa` e soma `obra.blocos`. Fechou o `pede` → `remata`.
4. **`remata`** despacha por `o['tipo']`: `leva` → alquimia.remata · `gravar` → encanto.remata · `pedra` → bancada.remata_pedra · `forjar` → `_remata_forja` · `ajustar` → `_remata_ajuste`. A lista fechada é `M.OBRAS` (tabelas_mundo.py:152); tipo fora dela é recusado por `estado.valida`.
5. **`_remata_valor`**: `valor()` → `unica_oficio.dados(...)` (aqui, e só aqui, rolam os quatro dados: `teste.rola_partes`) → `le_dados` → `_resolve` :375 → `conta_efeitos` :413 → `item(...)` → `teto_efeitos` → `_guarda` (molde) → `catalogo.talho_nasce` → `_sede` → `efeitos_livres`, `cheios_livres`, `sinete`, `degrau` → **:1158 `nucleo_de`** → :1159 história e `['item','nasce',it]` → feitos → reforço (`bancada.cresceu`) → recobro → `['item',nid,'some']` → `bancada.receita_feita` → `['obra',oid,'fecha']` → dons → **`unica_oficio.nasce`** (grava `it['obra_levou']`, :566) → `nome_lamina.orgulho` → `estado.aplica` → id novo `i{seq:04d}` → **`_escolhe_ao_nascer`** :1782 (sorteio).

### 1.3 O registro da obra (literal, `mundo/itens.json: obras[oid]`; hoje `{}`: nenhuma aberta)
```python
{'id':'o0084','quem':'eu_3','lugar':'...','tipo':'forjar','oficio':'forja','peca':{...},'cat':3,'blocos':0,'pede':27,'dia':325,
 'materia':{'metal:2':3},'nucleo':'i1291' or None,'quarto':'acaso',       # só forja e couro
 'capricho'?,'un'?,'sem_banca'?,'molde'?,'talho'?,'reforca'?,'rancor'?,'dados'?,'rubra'?}
# leva: {'tipo':'leva','oficio':'alquimia','pocao','cat','materia','nucleo','nome','fogo'?,'un'?}   gravar: {'tipo':'gravar','item','para','feitico','grau','sabe','cat','nucleo',...}
```
Campo novo no `reg` passa sem mudar o estado. Mudar depois: `['obra',oid,CAMPO,'poe',v]` aceita campo desconhecido; `id, quem, lugar, tipo, materia, nucleo, item, para` são conferidos.

### 1.4 As quatro partes (`partes_da_obra` :577-590)
Cada parte é um dict: `{'parte':'materia','nome':..,'atributos':[(qual,valor,bônus)],'mais':[('mão',6),('matéria',40),('núcleo',20)],'soma':..,'treina':..,'seco':..,'duas':..}`.
- MATÉRIA (:577): `('matéria', VALOR_MATERIA[min(cat, MATERIA_ATE)])` = [0,20,40] e `('núcleo', VALOR_NUCLEO.get(cat,0))` = {3:20,4:40,5:60}, ou `w['nucleo']` se uma única o disse.
- PROCESSO: oficina 0-4, fogo. TÉCNICA: martelo e tenaz [1,3,5,7,9,11], preparo, dom, árvore, corpo, título. Quarto dado: acaso ou paciência. Mais a mão e o povo em cada parte.
- `atributos_da_parte(parte, oficio, cat)` (tabelas_oficio.py:66): se `pede_nucleo(cat)`, o PROCESSO lê Afinidade e Sabedoria em vez de Vigor e Sabedoria.
- Parcela com 0 não aparece na mesa. A prova Q1 exige `soma` = a soma das parcelas: parcela nova entra em `dela`, nunca por fora.
- `valor` :611-613 devolve também `materia`, `nucleo`, `martelo`, `tenaz`, `ferramenta_cat`, `teto`, `contra`, `porta`, `prumo`, `corte`, `chances`. A linha 611 REPETE a conta de matéria e núcleo da 577: mudar uma sem a outra faz a prova da soma (provas_oficio.py:798) falhar.

### 1.5 O total vira categoria e efeitos
- `VALOR_CD=[80,120,160,204,260,324]`; sai na maior CD alcançada, até o `O.teto(cat, maestria, ferramenta_cat)` (:89): acima da Rara, o teto é a própria `cat` (+1 com ferramenta Lendária, até `FORJA_ATE`); na Rara ou abaixo, `min(cat+1, MATERIA_ATE)` com mão ≥ 4, senão `cat`.
- `O.faixa(total,k,teto,prumo,lastro)` :169: faltou para a CD de cima (3,4) (8,3) (13,2) (25,1) → nº de efeitos; no teto para em 2. A CD acima da última é `VALOR_CD_ACIMA = 390` (:156).
- `EFEITOS_MAX=(2,4,4,5,5,6,6,7)` já cobre Mítica e Primordial.
- Teste de passar (encanto etc.): 2d20 + mais contra `28+6*cat`; falha por 1 a 4 sai uma abaixo; por 5+ perde matéria e núcleo.

## 2. A matéria: exigida, gasta, guardada
- **Exigida**: `O.materia(tipo,cat,familia,material,cobre)` (:288) → `{'metal:2':3}`. Tabelas: `MATERIA_ARMA` {'espada':{'metal':3},'arco':{'madeira':3},...}, `MATERIA_ARMADURA` {'couro':('couro',1),'malha':('metal',1),'placa':('metal',2)} por peso das partes, escudo {'madeira':2,'metal':1}, foco, amuleto {'osso':1}, gazua {'metal':1}. A categoria passa por `O.cat_materia(cat)=min(cat,MATERIA_ATE)`.
- **Gasta**: `['pessoa',pid,'carga.metal:2','soma',-3]` no evento de abrir (:1025). Só da carga de quem forja. O estoque do lugar não é lido por obra nenhuma (chega à carga por compra, coleta, despojo).
- **Encanto**: `encanto.essencia(cat)` :41-43 → `{}` se `pede_nucleo(cat)`, senão osso 4 e erva 2 da categoria. **Alquimia**: `materia_leva(pocao,cat)` :51. **Pedra**: `B.PEDRA_MATERIA`. **Conserto**: `O.materia_conserto` :301. **Cozinha**: `_gasta` :11 tira da mais baixa para a mais alta, `range(M.MATERIA_ATE+1)`.
- **Leitura da chave**: `M.le_materia('metal:2')` → `('metal',2)`; usa `partition(':')` e `isdigit()`. `'metal:2:vento'` → `(chave, None)`: vira bem desconhecido em todo leitor (28 arquivos). **Não pôr terceiro campo na chave.** Um NOME novo (`'ferro-do-vento:3'`) passa pelo leitor.
- **Quem valida o nome**: `estado.bem_conhecido` :459 (nome em `M.MATERIAS`, cat ≤ `MATERIA_ATE`) na carga (:836) e em `obra.materia` ('poe'); a coleta do ermo em estado.py:544. O verbo `estoque` não confere. Há mais uma lista: `porta.py:861` (o que o jogador digita) e `caca.K.COLETA` (o que se coleta, por nome base), `bichos.py:124`, `tabelas_mercado.py:48,100` (preço).
- **Quem compara o nome base** (`== 'metal'`, `== 'couro'`, `== 'erva'`, `== 'osso'`): oficio.py:856, caca.py (K.COLETA[nome]), coleta_fx, contrato.py:218-250, missoes.py:212, unica_oficio.py:719,1206,1257,1274,1287,1290,1426,1429,2294,2497,2572, unica_gente.py:1825. Todos precisam ver o ferro-do-vento como metal: **uma função `M.base_da_materia(nome)` na tabela da área 1, usada por eles**, é o menor remendo.
- **O que a peça guarda**: `it['obra_levou'] = {'metal:1':2,'madeira:1':1}` (unica_oficio.py:566; 23 peças do save), só na forja e no couro. É o melhor registro da matéria com nome, e já é lido na Volta ao Fogo (:2293).

## 3. O núcleo
### 3.1 Como é guardado
Item do Livro (`itens.item('nucleo', cat, nome, de=ESPECIE, dono=, abatido=)`, itens.py:229-233):
`{'tipo':'nucleo','cat':3,'nome':'núcleo de serpe','dur':[1,1],'dono':'eu_3','onde':None,'de':'serpe','abatido':'eu_3'?,'solto':True?,'historia':[...],'id':'i1291'}`. Sem efeitos, sob_medida, família nem material (recusado em itens.py:230). Campo extra entra por `**mais`.
Nasce em: bichos.py:141, caca.py:815 (com `abatido`), rivais.py:480, masmorra.py:1387, dragoes.py:230. **O que `de` pode ser**: uma espécie de `tabelas_bichos.ESPECIES` (só três dão núcleo hoje: serpe, hidra, dragão), a chave de um dragão por tipo e idade (`tabelas_dragoes`, do adulto para cima),
um chefe de `tabelas_criaturas.CHEFES` (necromante, vampiro), que NÃO é espécie, ou None (núcleo criado sem origem, como os das provas). A tabela de poderes da área 3 tem de cobrir os quatro casos.

### 3.2 Onde a exigência aparece (tudo o que muda para o núcleo ficar opcional)
| arquivo:linha | hoje | o que tem de virar |
|---|---|---|
| tabelas_oficio.py:285 | `pede_nucleo(cat)=cat>MATERIA_ATE` | `cat >= 6`; e uma nova `aceita_nucleo(cat)= cat >= 3` |
| tabelas_oficio.py:66 | PROCESSO por `pede_nucleo(cat)` | por "a obra TEM núcleo" (parâmetro novo, padrão compatível) |
| tabelas_oficio.py:89-90 | teto: `cat > MATERIA_ATE` | separar da matéria (seção 6) |
| oficio.py:577 e :611 | `VALOR_NUCLEO.get(cat,0)` sempre que a cat é alta | só se há núcleo; a matéria alta soma por si |
| oficio.py:833-845 | `it['cat']==cat` exato | decidir: `>= cat`? O poder pela cat do núcleo |
| oficio.py:858, 896 | "e um núcleo X" | "leva, se quiser, um núcleo" |
| oficio.py:1001-1002 | exige / recusa | `_nucleo` só se `pede` ou se `nucleo=` foi dito; **não pegar sozinho** um núcleo guardado |
| oficio.py:1138 | "e núcleo X" se `cat>MATERIA_ATE` | se `nid` |
| oficio.py:1433, 1446, 2041-2076 | textos de largar e do `ver` | se `o.get('nucleo')` |
| alquimia.py:66, 82, 100-101 | exige / recusa | igual à forja |
| encanto.py:41-43, 86-88 | **essência `{}` na Épica+**, só o núcleo | cobrar essência alta quando não há núcleo, senão gravar sai de graça |
| encanto.py:97-126 | runa Épica+: `nucleo=None` e essência vazia | já hoje sai sem matéria: consertar junto |
| unica_oficio.py:888 | `bigorna_real` só na obra que pede núcleo | "obra Épica ou acima" ou "obra com núcleo" |
| unica_oficio.py:903-909 | `carcaca_unica`: `sem_nucleo` e `w['nucleo']` | segue valendo como núcleo; deve gravar `nucleo_de` = o ser |
| rivais.py:498-516 | o rival leva o núcleo à capital; a peça nasce **sem `nucleo_de`** | gravar também, ou o poder só existe na peça do jogador |
| pecas.py:200 | ferreiro sem nome soma `VALOR_NUCLEO` | vale: ali há núcleo |
| nome_lamina.py:433-472 | encomenda com o núcleo do aventureiro | confere que o núcleo se gastou: `forjar` tem de recebê-lo por `nucleo=ID` |
| dons.py:303, estado.py:1874, 2540 | jura e grau 5 pagos com núcleo fora de obra | nada |
| estado.py:2697-2700 | núcleo da obra existe e está na mão | nada (`if o.get('nucleo')`) |

Em regra: REGRAS.md 683-684, 694-696, 704, 710-713, 747-752, 776, 839-854, 907-934, 949, 972, 1036, 1679 (12.2), 1701 (12.6), 1703 (12.7), 2352, 2609, 3539, 5096; GUIA_MUNDO.md 142 e 144-145. A linha 972 diz que efeito que devolve o núcleo ficou de fora de propósito (o mundo dá 6 Épicos e 2 Únicos por ano, :934).

### 3.3 O que acontece com a chance se o núcleo sair e nada entrar no lugar (medido)
| quem, obra | com núcleo | sem as somas do núcleo |
|---|---|---|
| Mestre do mundo (+152), Épica | Épica 27% | 5% |
| Mestre de build (+174), Épica | 85% | 32% |
| Mestre tardio (+214), Única | 43% | 2% |
| Lendário de build (+263), Lendária | 13% | 1% |
| melhor possível (+292), Lendária | 81% | 2% |

Conclusão: a parcela de +20/+40/+60 tem de passar a ser da MATÉRIA Épica, Única e Lendária (`VALOR_MATERIA=[0,20,40,60,80,100]`), e o núcleo posto deixa de somar (dá o poder e troca o PROCESSO). Assim a escada medida e as provas de chance ficam iguais.

## 4. O efeito: molde, faixa, sorteio
1. **Quantos**: `conta_efeitos` :413 = faixa + 20s (o do acaso vale 2) + fagulha + quase + laço − 1s, até `efeitos_max(cat)`; o que sobra vira cheio.
2. **Certo, dito ao abrir**: `molde=CHAVE` (ferramenta Lendária com o efeito `molde`, ou única): +1 fora do teto. `talho` (livro, `catalogo.talho_nasce`): ocupa uma vaga. `_sede`: toma uma vaga. Os três rodam ANTES do sorteio e já entram em `it['efeitos']`. **É o modelo para a característica certa da matéria e para o poder do núcleo.**
3. **Os que cabem**: `efeitos_que_cabem(it, emprestado)` :1601. Luta: `TE.EFEITOS` (47) filtrados por `TE.cabe` (tipo, família, porta). Ferramenta: `O.FERRAMENTA_EFEITOS` (26: 12 + 14 de coleta). Porta pela força: fraco 0, normal 1, forte 3, apelão 5. Um apelão de regra por peça. Rara, Única e Mítica não abrem força nova.
4. **O sorteio** `sorteia(E, iid, quem)` :1765: `rs = estado.sorte_fixa(E, f"sorteio|{iid}|{n_efeitos}")`; `k, emp = rs.choice(sorted(cabem))`; a Caçadora chama `rs.choice(TE.CONTRA)` em seguida. Ligado por `mundo.oculto['regra/efeito_sorteado']` (já está no save). Vale para o jogador, para o ferreiro do mundo e para a loja (`escolhe_sozinho` :1745).
5. **Gravar o efeito**: `_escolhe` :1692 → `['item',iid,'efeito','junta',{...}]`. Efeito: `{'chave':'gume','cheio'?,'emprestado'?,'contra'?,'gasto'?,'vidro'?}`; outra chave é recusada (itens.efeito_erro :119).

## 5. A peça: os campos e onde a validação recusa
Campos em uso no save (1.287 itens): tipo, cat, nome, dur, historia, dono, onde, id, uso (todos); efeitos, sob_medida, familia, material, cobre, feito_por, teto_efeitos, forma, dia, solto, corpo, feiticos, oficio, obra_levou, efeitos_livres, sinete, abre, maldita, talhe, cheios_livres; e encantos, unicas, legado, nucleo_de, degrau, obra_rancor.
| momento | onde | campo novo? |
|---|---|---|
| `itens.item(..., **mais)` | itens.py:221 (`it.update(mais)`) | passa nas peças de luta; `_ladino` :259, `_ferramenta` :276, `_magia` :294 tratam `mais` à parte: conferir |
| `['item','nasce',it]` | estado.py, verbo item; `_item_magia_erro` :2088, `_item4b_erro` :1991, `_item_hab_erro` :1975, `_campos_faixa_erro` :2170 | **passa** (só confere os que conhece) |
| `['item',id,CAMPO,...]` | última linha do bloco, estado.py:1102 | **RECUSA**: lista fechada |
| efeito com chave nova | `itens.EFEITOS` (juntado no import, :45-54) | RECUSA até entrar em `TE.EFEITOS` ou `O.FERRAMENTA_EFEITOS` |
| nº de efeitos | `_campos_faixa_erro`: `teto_efeitos` entre `efeitos_max(cat)` e +2; 1 apelão de regra; 1 emprestado | RECUSA acima |
| `valida(E)` | estado.py:2669-2700 | não olha campo desconhecido; por isso valor torto não é visto: **acrescentar a conferência do campo novo** |

Consequência: característica da matéria e poder do núcleo devem ser CAMPOS próprios (não efeitos), ou estouram o teto de efeitos e entram na conta de "um apelão de regra". `material` já existe e quer dizer couro/malha/placa: **não reutilizar esse nome para a matéria com nome**.

## 6. Abrir a Mítica e a matéria alta: a lista completa
| arquivo:linha | hoje | com a Mítica |
|---|---|---|
| tabelas_oficio.py:11 | `FORJA_ATE=5` | 6 (abre `molde`, a loja não: `PECA_LOJA_ATE=3`) |
| tabelas_oficio.py:12 | `blocos=3**cat` | 729 blocos (uns 210 dias): decidir número próprio |
| tabelas_oficio.py:36 | `MAO_DA_OBRA=[0,0,2,4,6,8]` | **IndexError** em oficio.py:906 (`pede`) com cat 6; em :1478 e :2066 há guarda por `len`, e a peça Mítica **não se conserta** (já hoje: há um foco Mítico no save): pôr o 7º |
| tabelas_oficio.py:77 | `VALOR_CD` com 6 | 7ª posição |
| tabelas_oficio.py:156 | `VALOR_CD_ACIMA=390` | tem de ficar ACIMA da 7ª CD (a da Primordial) |
| tabelas_oficio.py:83 | `VALOR_NUCLEO {3,4,5}` | conforme 3.3 |
| tabelas_oficio.py:84-85 | martelo e tenaz com 6 | a ferramenta Mítica rende como a Lendária (o índice já é limitado em :229 e na `mesa` do mundo, pecas.py:185) |
| tabelas_oficio.py:90 | +1 com ferramenta Lendária, até `FORJA_ATE` | **a obra Lendária passaria a poder nascer Mítica** sem núcleo Mítico nem saga: fixar o limite em 5, salvo obra de cat 6 |
| oficio.py:613 | `if c['teto'] >= len(O.VALOR_CD)-1` aplica os 90% da Lendária | **com 7 CDs o teto da Lendária deixa de valer**: comparar com o índice 5 |
| oficio.py:469, 747 | `L = len(O.VALOR_CD)-1` | `L = 5` fixo; `soma_da_lendaria()` passa de 296 para 362 se ninguém mexer (medido com CD 390) |
| oficio.py:1354 | encanto: `acima` se `cat < FORJA_ATE` | trocar por `cat < 5` (hoje não dispara: o encanto não tem ferramenta) |
| bancada.py:729 | `max(c for c in range(6) if ...MAO_DA_OBRA...)` | já é cortado pelo `min(MATERIA_ATE, ...)`: conferir ao subir |
| tabelas_magia_mundo.py:63 | `ALQUIMIA_ATE=5` | decisão: elixir Mítico? |
| provas_oficio.py:174, 181, 227 | robô até `FORJA_ATE` | tentaria a Mítica: a prova da escada muda de sentido |

Chance da Mítica pela soma, com CD 390 (medido): +292 dá 1,5%; +304 (o maior possível hoje), 1,8%; +324, 8%; +340, 32%. A saga (lugar, fogo, saber, preço) tem de somar, ou a CD tem de ser outra. A obra-prima sobe uma categoria ATÉ o teto: numa obra Mítica ela já dá os 1,5%.

**`MATERIA_ATE` 2 → 5.** O que muda sozinho, a conferir um por um: `O.teto` (a Épica viraria "matéria" e poderia sair Única por mão) · `cat_materia` (a Épica passa a pedir `metal:3`) · `VALOR_MATERIA[min(cat,MATERIA_ATE)]` (IndexError sem as novas posições) · `valor` `porta` · conserto (`materia_conserto`: **peça Épica já existente passaria a pedir matéria Épica para consertar; hoje, Rara**) · bichos.py:126 e tabelas_criaturas (o despojo da serpe viraria Épico sozinho) · coleta_fx.py:87, estado.py:459 e 544, unica_oficio.py:1068, 2293, 2311, 2454, 2497 · cozinha :15 · bancada (pedra e runa) · mercado (`FEIRA_RARA_CAT`, `PRODUZ_ATE`, preços da tabela) · dragoes.py:295.
**Recomendado:** deixar `MATERIA_ATE = 2` como "até onde a matéria COMUM do mundo vai" e criar em área 1 `MATERIA_ALTA_ATE = 5` só para matéria com nome; trocar por ela APENAS em `bem_conhecido`, estado.py:544, `cat_materia` da forja nova e `VALOR_MATERIA`.

## 7. OS GANCHOS (1 a 5 linhas cada)
Módulo novo sugerido: `essencia_oficio.py` com `tabelas_essencia_oficio.py` (importado dentro da função, como já se faz com `unica_oficio`, para não criar ciclo).

- **G1. A matéria com nome na obra** · oficio.py:997 · entra `mat` (`{'metal:2':3}`), sai `mat` trocado (`{'ferro-do-vento:3':3}`). `mat = X.troca(E, pid, peca, mat, materia_dita)`, ao lado de `A['muda'](mat)`. Pede o argumento `materia=` em `forjar`, `pede` e na linha do `main` (:2130) e do encanto (:270). O mesmo em :890-893 (`pede`), senão a mesa diz uma coisa e a obra gasta outra.
- **G2. A categoria e a soma vêm da matéria** · oficio.py:577 e :611 · entra `peca` (levar `peca['materia_de']` dentro da peça da obra: `valor` já a recebe), sai a parcela `('matéria', n)` e `('núcleo', n)`.
- **G3. O núcleo opcional** · oficio.py:1001-1002 (forja, foco, amuleto), alquimia.py:100-101, encanto.py:86-88. `nid = _nucleo(...) if O.pede_nucleo(cat) or nucleo else None`; recusa se `nucleo and not O.aceita_nucleo(cat)`.
- **G4. A peça nasce com a característica** · oficio.py:1158 e :1369, antes de `it['historia'].append(como)` · entram `it`, `o` (com `o['materia']`), `L.get(nid)`; saem campos em `it` e um pedaço de `como`. Ex.: `como += X.marca(it, o, L.get(nid))`. Não rola dado.
- **G5. O que o reforço leva** · bancada.py:563, a tupla `('sob_medida','encantos',...,'legado')`: somar os campos novos e `nucleo_de`. Decidir se a matéria da obra NOVA vence a velha. `ferramenta` não passa por `cresceu` (oficio.py:1169): tratar ali também.
- **G6. O sorteio temperado** · oficio.py:1778, `rs.choice(sorted(cabem))` → `X.puxa(rs, sorted(cabem), it)`. Peça sem matéria de nome nem núcleo deve cair no MESMO `rs.choice`, com o mesmo consumo da semente.
- **G7. A alquimia e o encanto guardam a origem** · alquimia.remata :113 (elixir) e encanto.remata :169 (`encantos` da peça): hoje não gravam `nucleo_de`.
- **G8. O poder do núcleo na luta e fora** · lê `it['nucleo_de']`: a ficha sai de `estado.lutador` e `pecas_em_uso`. O verbo de gastar o poder precisa de campo permitido em estado.py:1102 (ex.: `['item',id,'poder','poe',{'dia':D}]`) ou guardar o uso em `pessoa.marca`, que já aceita (`marca.X` com 'poe'). **A marca é o caminho sem mexer no estado.**
- **G9. A saga da Mítica** · oficio.py:998, logo após a falta de matéria: `if cat >= 6: X.saga_pronta(E, pid, peca, nucleo)` (sys.exit com o que falta, antes de gastar). A soma da saga entra por `w['soma']` (unica_oficio.conta_obra :138) ou em `dela` (:577).
- **G10. As ligas descobertas** · guardar em `mundo.oculto['liga/CHAVE']`, no molde do feitiço próprio (tempero.py:86 grava `feitiço/CHAVE`; :25 `registra(E)` injeta na tabela ao carregar). Evento: `['mundo','oculto','liga/x','poe',{...}]`.
- **G11. A linha da mesa e a virada** · `M.MODULOS.append('modulo')` (tabelas_mundo.py:140-172) e as funções `mesa(E)`, `virada(E)`.
- **G12. O texto da peça** · itens.frase_efeito :67 e `janela(it)` :356 (a peça na mesa), itens.pede :343.
- **G13. O preço** · mercado.valor :355 → `C.valor_peca(cat, dur...)`: não lê efeito nem matéria. Um fator novo entra aqui e vale para loja, leilão (rivais.py:606) e encomenda.
- **G14. O mundo também usa** · pecas.obra :188 e rivais.py:498-516 (o rival), gente.py:199, mercado.py:535, encomendas.py:132: chamam `valor`, `molde`, `escolhe_sozinho`. Quem mudar a assinatura precisa de padrão compatível.
- **G15. Cozinha** · `come` :55 grava `marca.prato={'prato','dia','ate','pao'?}`; `vale(E,p,chave)` :30 é o leitor. Prato novo é linha em `tabelas_cozinha.PRATOS`; matéria com nome pede ajuste em `_gasta` :11, que só monta `M.materia(b,c)` por nome base.
- **G16. Coleta** · `coleta_fx.rende` :80 devolve chaves `nome:cat`: `sangue_da_terra` (:87) sobe uma categoria até `MATERIA_ATE` e trataria matéria com nome como base.

### Campos sugeridos para o contrato
`peca['materia_de']` e `it['materia_de']`: o nome da matéria principal (`'ferro-do-vento'`), ou lista de duas na liga · `it['liga']`: chave da liga · `it['nucleo_de']` (já existe): a espécie · `it['nucleo_cat']`: a categoria do núcleo (hoje se perde quando o núcleo some; o poder precisa dela) · `it['obra_levou']` (já existe): as chaves gastas. Nenhum colide com campo do save.

## 8. As armadilhas
1. **Cache de conta** `oficio._MEMO`: chaves levam `tuple(VALOR_CD)`, `REGUA_FAIXA` e `LENDARIA_ATE`, mas NÃO `VALOR_CD_ACIMA`, `TETO_FAIXA`, `VALOR_SEGURA` nem `EFEITOS_MAX`. Trocar esses num teste, no mesmo processo, devolve conta velha. Um parâmetro novo em `_resolve` ou `conta_efeitos` tem de entrar nas chaves de `_pedacos`, `dist_valor`, `soma_da_lendaria` e `dist_efeitos`.
2. **A conta duplicada**: matéria e núcleo em :577 e :611; a régua em `diz_regua`; o ferreiro sem nome em pecas.py:200; a mesa das únicas (unica_oficio.py:453) chama `valor` outra vez sem o que não estiver em `peca`. Por isso a matéria deve ir DENTRO de `peca`.
3. **Dado a mais**: `_remata_valor` rola 4 dados e `_remata_forja` 1. Rolar outro dentro do remate desloca toda prova de semente fixa. Usar `estado.sorte_fixa(E, 'chave|'+oid)` (não consome nada).
4. **Catálogo maior muda o sorteio não sorteado**: `rs.choice(sorted(cabem))` depende do tamanho e da ordem da lista. No save, 14 peças têm `efeitos_livres` por sortear: com efeitos novos elas dão outro resultado (não é perda: ainda não foram sorteadas). O que já foi sorteado está gravado e não muda.
5. **Efeito novo que entra no sorteio sem querer**: tudo em `TE.EFEITOS` que `cabe` e não está em `escolhe_nao` (:149) entra. O que é certo da matéria tem de entrar em `escolhe_nao`, ou não ser efeito.
6. **`from X import *` e listas copiadas no import**: `itens.EFEITOS` é montado UMA vez no import (:45-54). Tabela que se altera depois (como o tempero faz com `T.FEITICOS`) não chega lá.
7. **`_nucleo` sem id pega o primeiro que serve**: com o núcleo opcional, isso gastaria em silêncio um núcleo guardado. Só pegar sozinho quando a obra o exige; na Épica+, a mesa diz que ele existe.
8. **O rival e o leilão**: núcleo é lote (rivais.py:603) com preço de arma da mesma categoria (`dict(it, tipo='arma')`).
9. **Encanto com núcleo opcional**: `essencia` vazia (3.2) faz gravação e runa Épica+ de graça se só `pede_nucleo` mudar; ao virar `>=6`, `cat_materia` não é chamado em encanto.py:43 e a chave sairia `'osso:3'`, matéria que não existe: usar `O.cat_materia(cat)`.
10. **Dom e árvore com nome de núcleo**: `laco_nucleo` (tabelas_dons.py:164, +1 efeito com núcleo da própria caça) e `forja_nucleo` (tabelas_arvore.py:88, +2 na soma sempre): o primeiro fica raro se o núcleo virar escolha; o segundo não depende de núcleo.
11. **Obra aberta na virada da regra**: hoje não há nenhuma no save (`obras={}`), então não há migração de obra. Se o jogador abrir uma antes da onda final, `o['peca']` não terá os campos novos: ler sempre com `.get`.
12. **A alquimia usa `T.CATS[M.MATERIA_ATE+1]` nos textos** ("só do Épico para cima"); o mesmo em oficio.py:1002 e unica_oficio.py:888, 903. Subir `MATERIA_ATE` muda a frase sem mudar a regra.

## 9. As provas que fixam o que vai mudar (consertar a prova com a regra nova, não afrouxar)
| prova | linha | o que fixa |
|---|---|---|
| provas_oficio.py | 104-105, 115 | `entrega` dá núcleo se `pede_nucleo(cat)`: com `>=6`, o banco deixa de dar núcleo e a obra Épica passa a depender da matéria alta |
| provas_oficio.py | 390 | `teto(0)==1, teto(1)==2, teto(2)==2, teto(k)==k` de 3 a `FORJA_ATE` |
| provas_oficio.py | 303-, 410-437 | CDs, `L=len(VALOR_CD)-1` é a Lendária, 90% |
| provas_oficio.py | 748-751 | recusa: Épica sem núcleo, Épica com núcleo Único, Mítica, núcleo em Comum (as duas primeiras e a Mítica mudam de lado) |
| provas_oficio.py | 798 | soma = mão, oficina, preparo, matéria, núcleo, martelo, tenaz, atributos (parcela nova entra aqui) |
| provas_oficio.py | 1040-1080 | FJ3 e FJ4: `range(6)` tetos e `VALOR_CD_ACIMA` |
| provas_oficio.py | 1290-1291 | textos "núcleo ... (já na obra" e "você não tem" |
| provas_oficio.py | 1338-1365 | sorteio: TODOS com a mesma chance (malho Comum sem matéria de nome: passa se G6 mantiver o caso neutro) |
| provas_manha.py | 291 | gazua: `metal:2` na Épica e `pede_nucleo(3) and not pede_nucleo(2)` |
| provas_magia.py | 573-636 | gravação e leva Épicas gastam 1 núcleo; `essencia==6` |
| provas_dons.py | 352-360, 870-873 | jura e obra com núcleo de cat 3 |
| provas_catalogo.py | 418-438 | talho em obra Épica com `nucleo=` |
| provas_unicas_oficio.py | 107, 146, 330 | `bigorna_real` e `carcaca_unica` da Épica para cima, `VALOR_NUCLEO` |
| provas_veio.py | 717 | o mesmo |
| provas.py | 398-405 | despojo: nome em `M.MATERIAS` e `c == min(cat, MATERIA_ATE)`; `nucleo == chefe` |
| provas_criaturas.py | 110 | matéria conhecida até `MATERIA_ATE` |
| provas_nome.py | 186-199, 407-415 | núcleo encomendado gasto e devolvido |
| provas_pecas.py | 163, 181 | o rival que forja; o efeito pelo papel |
| provas_coleta_fx.py | 38-46 | o sorteio da ferramenta de coleta por categoria |
| provas_talento.py | 79 | `range(2, FORJA_ATE+1)` |

Nenhuma prova foi rodada para este mapa.

## 10. A ordem segura de programar (área 4)
1. Tabelas: `VALOR_CD` com 7, `VALOR_CD_ACIMA`, `MAO_DA_OBRA` com 7, `VALOR_MATERIA` com 6, `aceita_nucleo`, e o índice 5 fixo no teto da Lendária. Com `FORJA_ATE` ainda 5, rodar provas_oficio: só devem falhar as que contam posições.
2. Núcleo opcional (3.2) junto com a matéria alta da área 1. Um sem o outro derruba a escada (3.3).
3. G4 e G5 (campos na peça), depois G6 (sorteio), depois G8 (o poder, com a área 3).
4. `FORJA_ATE=6` e a saga (G9) por último.
5. REGRAS cap. 7 e 12, GUIA_MUNDO 142-145, provas e o evento de entrada (molde: `bancada.entrada` :827 com `MARCO='entrada/bancada'` :770).

### O que o save pede
Nada se converte: nenhum item tem `nucleo_de`, não há núcleo no Livro nem obra aberta, e peça sem campo novo é peça neutra. O jogador (`eu_3`) tem na carga metal, couro e madeira Comuns e mão 4 na forja: a Épica pede mão pela soma, não por tranca.
