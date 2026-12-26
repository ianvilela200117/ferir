# Mapa 07 · O MUNDO (gerador, história, região, viagem, frentes, rivais, notícias, masmorra, ermo, guerra)

Para quem programa as áreas 12 (reinos e política) e 13 (lugares e exploração). Só leitura do código e do save no Dia 432.
**Contém segredo: tudo que está sob SÓ O MESTRE não vai à mesa.** Os números de linha são os de hoje: confira com `grep -n "def NOME"`.
O que é medida, conta de papel ou leitura está dito onde aparece. Nenhuma simulação foi rodada.

## 0. O essencial em doze linhas
1. Um lugar é um dict livre em `E['lugares'][id]`. Campo desconhecido é ACEITO (`estado._lugar_erro`, estado.py:549, termina em `return None`). `tipo` também é texto livre.
2. Quem decide o custo e os efeitos colaterais é o `tipo`. Se está em `M.POVOADOS` (tabelas_mundo.py:186), entra em notícia, feira, comércio, fome, mapa, fio e céu.
3. `pop > 0` liga o mercado, em qualquer tipo (`mercado.povo`, mercado.py:80). `teto`/`bichos`/`coleta_teto` ligam a caça, em qualquer tipo (`caca.e_ermo`, caca.py:159).
4. Lugar, gente e prata só nascem em evento `'gera'` ou `'mestre'` (`M.NASCE`, tabelas_mundo.py:130).
5. O reino quase não existe no motor: `mundo.reinos` tem quatro registros, `lugar.reino` é gravado e NINGUÉM o lê. Só `r_hoje` é lido (frentes.py:275, cria.py:646).
6. A capital é achada por "a primeira de tipo capital" em nove pontos (seção 7). Uma segunda capital de tipo `capital` é arriscada.
7. Reino distante: guardar numa SEÇÃO NOVA de `mundo.json`, não em `mundo.reinos` nem como povoado (seção 8).
8. `mundo.reinos`, `mundo.casas` e `mundo.cronica` só se escrevem em `gera`/`mestre` (`SECOES_GERA`): uma virada comum não os muda.
9. A crônica é lida por REGEX do texto e pela tag. Linha nova com tag `lenda` ou `peça` cria classe Lendária e muda o catálogo (seção 6).
10. Tudo da crônica pode sair na boca de um bardo (`gente._q_conta`, gente.py:309), até a tag `ruína`: segredo NÃO entra nela.
11. O gerador (`gera.py`) usa UM `random.Random` em sequência: um dado a mais no meio muda todo o resto do mundo novo. O save atual não é afetado.
12. O molde para pôr lugar em save andado já existe: `porta._arrabaldes` (porta.py:797) mais `porta.efeitos_entrada` (porta.py:881).

## 1. O estado e a porta única
- `E = {relogio, lugares, gente, itens, turno, mundo, _novos}`; um arquivo json por chave. `eventos.jsonl` só cresce.
- `estado.aplica(E, tipo, efeitos, onde=None, quem=(), texto='')` estado.py:2293. Ensaia numa cópia (`_ensaio` :2256), recusa tudo se um efeito falha. Tipo tem de estar em `M.EVENTOS` (tabelas_mundo.py:119). Evento que não muda número devolve `None`.
- Efeitos deste mapa:
```python
['lugar','nasce', id, {nome, em, tipo, estoque:{}, ...}]      # nome obrigatório; nome/em/tipo/habitat/sobre são texto
['lugar', id, 'CAMPO' ou 'CAMPO.SUB', 'poe'|'soma', v]
['estoque', id, bem, 'soma', n]
['mundo', SECAO, ID, 'poe', registro ou None]                 # seção de registros (None apaga)
['mundo', SECAO, ID, 'CAMPO[.SUB]', 'poe'|'soma'|'junta', v]
['mundo', SECAO_UNICA, 'CAMPO[.SUB]', 'poe'|'soma', v]        # meta, ranking, leilao, torneio, oculto, seq
['mundo', 'cronica'|'janela', 'junta', registro]
```
- Acaso: `estado.sorte(E, chave)` :160 (semente, dia, bloco, chave) e `estado.sorte_fixa(E, chave)` :226 (semente, chave). Chave nova = dado novo sem mexer nos outros. NUNCA pedir um dado a mais de um `rs` que já existe.
- "Tem região?" = `bool(E['mundo'].get('meta'))`, repetido como `tem(E)` em cada módulo.
- `estado.valida(E)` :2550 roda depois de cada entrada; `_valida_regiao` :2777. `estado._mundo_forma` :1189; `_mundo` :1244.
- `estado.modulos(gancho)` :523 tem cache de processo (`_MODS`): módulo novo só entra pela lista `M.MODULOS` (tabelas_mundo.py:140 a 172).

### Onde um campo novo é recusado e onde passa
| Onde | Comportamento |
|---|---|
| campo novo em lugar | aceito. Validados: contas (bichos, teto, coleta, coleta_teto, produz), preparo, alvo_pecas, balcao, covil, pop, oficina 0–4, botica/runas/santuario 0–4, longe ≥1, perigo 1–3, vizinhos existentes, ponta, bando, passa, fechada `{por,dia}` |
| campo novo em masmorra/sala | aceito; os conhecidos (`CAMPOS_MASMORRA`, `CAMPOS_SALA`, estado.py:589) têm forma fixa em `_lugar4b_erro` :635. `molde` tem de estar em `M.MOLDES` |
| campo novo em `mundo.reinos`/`casas` | aceito; exige `nome`; casa exige tipo `nobre` ou `comum` |
| seção nova em `mundo` | RECUSADA até entrar em `M.SECOES_MUNDO` (tabelas_mundo.py:188). Forma opcional em `_mundo_forma` |
| tipo de frente, de missão, de evento, molde de masmorra | listas fechadas: `FRENTE_TIPOS` :192, `MISSAO_TIPOS` :195, `EVENTOS` :119, `MOLDES` :176 |
| matéria cat ≥3 em `coleta`/`coleta_teto` | recusada: `MATERIA_ATE = 2` (tabelas_mundo.py:71), conferida em `_conta_erro` estado.py:537 |
| habitat desconhecido | `caca.povoa` sai com erro; o efeito cru aceita qualquer texto |

## 2. O lugar: formato literal
Povoado (a capital do save, sem estoque e produção):
```python
{"nome":"Vale do Corvo","em":"em Vale do Corvo","tipo":"capital","cama":True,"x":0.0,"y":0.0,"resiste":6,"guarda":40,
 "casa":"c_astolan","reino":"r_hoje","pop":3977,"oficina":3,"preparo":{"fogo":2,"bigorna":2},"botica":2,"runas":2,"santuario":3,
 "povos":{"anão":0.05,...},"alvo_pecas":{"0":23,"1":15,"2":6},"balcao":{"n":4,"dia":411},
 "feira_magia":1,"feira_masmorra":1,"feira_rara":310,"vizinhos":["matagal_de_vale_do_corvo"],
 "estoque":{"comida":52200,"metal:0":802,...,"prata":n},"produz":{"comida":3977.0,"metal:0":39.77,...}}
```
Estrada: `{nome:'a estrada de A a B', em:'na estrada...', tipo:'estrada', ponta:[a,b], longe:1..6, perigo:1..3, bando:n, passa:ERMO|None, fechada?:{por,dia}, estoque:{}}`. Id: `estrada_A_B`. Não é vizinha de ninguém e não tem bichos.
Ermo: `{nome, em, tipo:'ermo', habitat, perigo, longe, x, y, teto:{esp:n}, bichos:{esp:n}, coleta_teto:{'erva:0':60}, coleta:{...}, vizinhos:[...], estoque:{}, covil?:{especie,nome,teto,lider,...}, dragao?:{...}}`.
Masmorra: `{nome, em, tipo:'masmorra', molde, niveis:[{n,cat,salas:[ids],vazio?:dia}], entrada:SALA, portas:{'A|B':{estado,material,cat,fechadura}}, alarme, vagantes, longe, vizinhos:[UM], limpa:None|{dia,quem,chefe}, origem, estoque}`.
Sala: `{nome, em, tipo:'sala', masmorra, nivel, cat, atento, largura?, bichos?, teto?, chefe?:{qual,vivo,ergue,ergueu}, armadilhas?, segredos?:[{para,cat}], guardado?, vizinhos, estoque}`.

### O que cada módulo exige de um povoado
| Módulo | Exige | Se faltar |
|---|---|---|
| mercado.virada mercado.py:548 | `pop`, `produz`, `estoque` | sem pop: nada acontece |
| regiao._fome regiao.py:91 | `pop ≥ 2` e comida | pop sem comida: morre 1% ao dia e nasce a frente `fome` |
| regiao._comercio :123 | duas pontas povoadas, prata no caixa | sem prata não compra; com estoque, vende |
| noticias | tipo em POVOADOS e estrada aberta | não recebe; janela chega a TODOS |
| frentes.virada frentes.py:210 | `resiste`, `guarda` (0 se faltar) | a frente anda mais fácil |
| gente.virada gente.py:152 | gente com `papel` em `R.QUERER` | lugar mudo, sem forja nem missão |
| missoes.posta missoes.py:62 | quem manda (senhor, capitão, mestre de guilda, caçador) | quadro vazio |
| porta._feiras porta.py:838 | mercado e moradores com moedas | sem feira |
| ceu.terras ceu.py:63 | capital ou cidade COM x,y | não é terra de céu própria |
| mapa.gera mapa.py:56 | x,y | não é desenhado, nem as estradas dele |
| peças, oficina, torre | `oficina`, `preparo`, `runas`, `botica`, `santuario` | o serviço não existe ali |

### Abrir um povoado inteiro (a ordem do gerador, `Gerador.mercados`, gera.py:174)
1. efeito `lugar nasce`; 2. `mercado.funda(E, lid, pop, prata=None, prateleira_=True)` mercado.py:573 (pop, produção, estoque no alvo, prata **5 por pessoa**, prateleira); 3. oficina e `preparo` = `min(oficina,2)`; 4. botica, runas, santuario, povos; 5. `mercado.funda_magia` :599; 6. `funda_masmorra` :633; 7. `funda_rara` :676 (só capital e cidade); 8. gente (`Gerador.gente` gera.py:244, por `R.GENTE`); 9. estradas.
Todas as `funda*` chamam `aplica(E,'gera',...)` elas mesmas (não devolvem efeitos) e recusam rodar duas vezes. `efeitos_rara` :656 é a única versão que só devolve.
Só o tipo que está nas tabelas ganha coisa: `R.LUGARES`, `R.GENTE`, `R.POVOS_LUGAR`, `R.QUADRO`, `tabelas_mercado.prateleira_de(tipo)`, `alvo_pecas(tipo)`, `prateleira_magia_de`, `prateleira_ladino_de`, `FEIRA_RARA_EM` (tabelas_mercado.py:203).
`tabelas_povos.GENTE` (tabelas_povos.py:103) já traz moldes de povo sem uso no mundo: `'cidade da serra'` (65% anão), `'vila da floresta'`, `'fronteira orc'`, `'tocas da colina'`.

## 3. O gerador (só mundo novo)
`Gerador.tudo()` gera.py:484, nesta ordem: lugares :49, ermos :102, estradas :68, poe_estradas :86, plano_masmorras :144, historia :121, masmorras :157, mercados :174, marcos, gente :244, coletores :296, rivais :302, magia :367, habilidades :440, dons :448, classes :460, feras :388, pecas_altas :405, comeco :472, `etapa310.das_frentes` (etapa310.py:34), `estado.valida`.
`gera.mundo(semente)` :500 devolve `(E, linhas)` em memória. `gera.slug(nome, usados)` :26 faz o id.
Tabelas em tabelas_regiao.py: `LUGARES` :9 (1 capital, 2 cidades, 5 vilas, 5 aldeias, 3 postos), `ESTRADAS=24` :16, `LEGUA_BLOCOS=1.4`, `ERMOS` :28 (6), `MASMORRAS` :32 (8), `GENTE` :39, `RIVAIS` :129 (40), `GUILDAS=6` :147, `RARO` :154, `HISTORIA` :157, `FRENTES` :213.
**Gancho G1 (mundo novo):** depois de `self.comeco()` e pela lista `etapa310.FRENTES` (etapa310.py, `FRENTES += ('meu_modulo',)`): basta o módulo ter `efeitos_entrada(E)` devolvendo `[(tipo, efeitos, texto, lugar)]`. O mesmo código serve ao mundo novo e ao save.

## 4. Módulos do mundo: funções e ganchos
**Ordem da virada.** `ato.passa` (ato.py:94) fecha o dia e chama `_mundo_vira(E)` ato.py:137: `for mod in estado.modulos('virada'): mod.virada(E)`, na ordem de `M.MODULOS`: mercado, oficio, caca, contrato, magia_mundo, maldicao, criaturas, masmorra, dragoes, regiao, gente, missoes, rivais, frentes, caixa, noticias, dons, classe, fio, encomendas, porta, oficina_propria, catalogo, nome_lamina, duelo, desafeto, caminho.
Módulo posto no FIM da lista vê o dia pronto e não muda a ordem dos ids de evento dos outros.

**regiao.py.** `povoado` :19, `povoados` :20, `estradas(E,lid,abertas)` :24 (varre TODOS os lugares, também as 138 salas), `grafo(E)` :34 (cache `_CACHE`, chave recalculada a cada chamada), `caminho(E,a,b)` :46 → `[(estrada, próximo)]`, `saltos(E,origem,so_abertas)` :61 → `{lugar: n}`, `virada` :82, `anda` :162 (só sem personagem vivo), `mesa` :176.
O grafo é um só. Se um reino distante ganha uma estrada até Belogar, ele entra em `saltos` de rivais, missões, notícias, frentes e comércio no mesmo dia.

**viagem.py.** `_destino` :45, `rota` :54, `ir(E,pid,alvo,com,un,devagar)` :81, `_chance(E,l,pid)` :117, `_encontro` :123, `anda` :142, `chega` :168, `conhecidos` :191. Só anda de povoado a povoado por UMA estrada; o destino sem estrada direta é recusado com a rota.
`_chance` = `R.VIAGEM.base[perigo]` (0,02 / 0,05 / 0,09) + bando × 0,012, à noite × 1,5. O encontro tem dois tipos: `bicho` (do ermo de `passa`, categoria ≤ perigo) e `bando`.
Registro: `marca.viagem = {estrada, sai, para, feitos, longe, com, fase:'anda'|'encontro'|..., desde, encontro?}`; forma em `estado._viagem_erro` :1174.
- **Gancho G2 (achado de estrada):** viagem.py `anda`, logo depois de `enc = ...calado(...)`: `L += achados.no_bloco(E, pid, v, enc)`, só quando `enc` é None. Sorteio próprio (`estado.sorte(E,'achado|...')`). Não acrescentar dado dentro de `_encontro`.
- **Gancho G3 (chegar):** viagem.py `chega`, junto de `mesa += porta.chegou(E,pid)`: `mesa += lugares.chegou(E, pid)` (a cara da cidade, a alfândega, a lei do reino).
- **Gancho G4 (fronteira):** viagem.py `ir`, depois do teste de `fechada`: `reinos.passa(E, pid, e, o)` recusa com `sys.exit` antes de qualquer evento.

**noticias.py.** `origem(E,lid)` :17, `nova(E,onde,texto,peso=1,tags=(),janela=False,ja=(),quem=None,alcunha=None)` :32 devolve efeitos, `da(...)` :60 aplica, `virada` :67 (um salto por dia, some com 90 dias), `chegadas` :94, `diz` :87 (4 saltos: "dizem que").
Registro: `{"dia":432,"onde":"varzea_da_nevoa","texto":"...","peso":1,"tags":["missão"],"chegou":{"varzea_da_nevoa":[432,0]},"janela":false}`. `onde` e cada chave de `chegou` têm de existir.
- **Gancho G5 (notícia de fora):** `noticias.nova(E, 'ermida_verde', 'mercadores contam que...', 1, ('fora',))`. Entra por um posto de Belogar e anda sozinha. Não precisa de lugar novo.
- O campo `ja` conta as notícias do mesmo evento para o número: duas notícias num evento sem `ja` colidem no id.
- Não existe módulo de "novas do dia". `novas.py` é técnica de luta. As novas da mesa são `noticias.mesa` :100 e `diretor.dois_fatos` diretor.py:48.

**diretor.py** (68 linhas, nada grava). `pauta(E)` :22: até 3 frentes a até 2 estradas. `dois_fatos(E)` :48: notícias de até 3 dias. Notícia de fora já aparece ali. **Gancho G6:** somar à `pauta` a tensão entre reinos, por leitura.

**frentes.py.** `molde_de` :51, `registro(E,molde,dono,onde,alvo,cat,ermo,estrada,especie,forca,mais,ja)` :58, `nasce(...)` :74, `_efeitos` :86 (os verbos), `passo` :145, `barra` :168, `recua` :178, `_barrada` :187, `virada` :210, `gera` :240, `sabe`/`conhecidas` :320/:325, `investigar` :353.
Molde: `(tipo, nome com {dono}, meta, [6 passos], [6 listas de verbos], missão, barra)`. Verbos: estoque, prata, povo, rota, bando, bichos, vagantes, produz, morre, fama, acorda, fio, adoece, armas, casa.
Donos aceitos: pid, `casa:`, `guilda:`, `covil:`, `chefe:`, `dragao:`, `esp:X@ERMO`, `lugar:`, `masmorra:`. `reino:X` NÃO existe: acrescentar em `_dono_nome` :24 e `vivo_dono` :38.
`onde` da frente tem de ser lugar existente, e a virada lê `E['lugares'][f['onde']]`: guerra entre reinos distantes precisa de posto de fronteira em Belogar, ou mora na seção nova sem ser frente.
Dado da semana: 2d10 + força + pressão contra 17 + resiste + guarda//20 (−3 nos dois primeiros passos).
- **Gancho G7:** molde novo é linha de tabela: `R.FRENTES`, ou dict próprio lido em `molde_de` (:51), como `tabelas_lacos.FRENTES` e `tabelas_fio.FRENTE`. Verbo novo: um `elif` em `_efeitos`, ao lado de `adoece`/`armas`, delegando ao módulo.

**A guerra (hoje).** `peso.desfecho(E,fid)` peso.py:129: o trono no passo 6 abre a frente `guerra` na capital. `peso.verbo` :143 (`armas`: compra espadas dos ferreiros). `peso.espalha` :91 abre ramo no vizinho. Molde em `tabelas_lacos.FRENTES['guerra']`: recrutam, fecham estrada, metal −40% e comida −30%, saque. É guerra de CASA pela coroa. Reino contra reino não existe.

**rivais.py.** `virada` :108, `escolhe` :137, `destino` :209, `resolve` :238, `um_novo` :525, `novos` :562 (repõe até 40), `ranking` :570, `torneio` :578, `leilao` :606, `lance` :629.
O alcance do rival é por saltos: novato 2, oficial 3, veterano 4, Lenda 6 (`R.RIVAL['longe']`). `escolhe` percorre todos os lugares (masmorra e ermo) por rival: custo rivais × lugares, uma vez por semana, e cada masmorra ao alcance custa uma conta de luta por nível.

**conta.py.** `chance(A,B)` :135, pesos em `dados/conta_pesos.json`, erro <8 pontos exigido na prova. Traço novo de bicho não pesa até entrar na lista e reafinar (`afina` :177).

**caca.py, o ermo.** `virada` :976, `povoa(E,lid,habitat,perigo,vizinho,longe_,cheio,como)` :999 (evento `gera`, liga os vizinhos dos dois lados), `ermos` :160, `longe` :161. Tabelas: tabelas_caca `PERIGOS`, `TETO`, `COLETA_TETO`, `HABITATS` (floresta, campo, brejo, serra, caverna, ruína), `fauna()`, `materia()`.
Habitat novo pede: `COLETA_TETO`; `habitat` nas espécies de tabelas_bichos/tabelas_criaturas (senão sai sem bicho); `mapa.HAB_DIZ` mapa.py:19; `ceu.aberto` ceu.py:52 (só `caverna` tira o céu); `R.ALDEIA_OFICIO` :126 e `MAGIA_ERMO` :58 (só mundo novo); `dragoes.tipo_do_lugar`.
- **Gancho G8 (regra do ermo):** campo livre `l['regra'] = 'gelo'` no registro, lido por módulo próprio na saída de caça e em `_encontro`. O campo passa sem mexer no estado.py.
- **Matéria alta no ermo:** não vai em `coleta`. Usar campo próprio (`l['veios']`), o núcleo (item), ou subir `MATERIA_ATE`, que mexe em mercado, ofício e provas.

**masmorra.py.** `gera(E,molde,nome,vizinho,niveis,cat,longe,origem)` :1977 e `poe(E,planta)` :1886 DEVOLVEM efeitos (aplicar em `gera`); `virada` :1849; `descer` :709; `mapa` :1772; `sair` perto de :1637; `limpa` é gravada em :1400.
`poe` aceita planta à mão com nomes, `sobre`, `origem`, segredos e chefe: é o caminho para masmorra com passado, sem molde novo.
`gera` semeia com `sorte(E,'masmorra|gera|ID')`: depende do dia e do bloco. A prata do tesouro nasce ali: 20 × 4^cat por sala.
- **Mais de uma entrada:** `entrada` é UM id, lido em :729, :1280, :1445, :1612 e :1637. Campo novo `entradas:[...]` (aceito), com uma função `boca(m, sala)` nesses cinco pontos. `entrada` fica como a principal.
- **Mais de um fim:** hoje o fim é `limpa` (caiu o chefe do fundo). Campo novo `fim:{qual,dia,quem}`; `limpa` tem de continuar a existir, porque rivais, missoes.limpar :104, frentes._barrada e fio.tira a leem.
- **Molde novo:** `M.MOLDES`, `tabelas_masmorra.MOLDES` e `NOMES_SALA`; no mundo novo, também `gera.plano_masmorras`, `historia.gera` (`ruinas` por molde) e `nomes`.
- Restrições do valida (`lugar4b`, estado.py:2723): sala só é vizinha de sala da mesma masmorra; masmorra sem bichos nem coleta; `entrada` tem de ser sala do NÍVEL 1; porta só entre salas ligadas. `masmorra.gera` recusa vizinho que seja sala ou masmorra (o valida não).

**povos.py.** Seis povos fechados (`TP.POVOS`): humano, anão, elfo, meio-orc, pequenino, gnomo. `lugar.povos` = frações que somam ≤ 1; o resto é humano.

**mapa.py.** `gera(E)` :56 desenha TODO povoado e ermo que tem x,y; `conhece` (:61) só muda o traço. A escala sai do mínimo e do máximo de todos os pontos.

## 5. Os números do save (Dia 432, semente 5)
198 lugares: 138 salas, 24 estradas, 12 ermos, 8 masmorras e 16 povoados. 215 pessoas vivas (37 rivais). 113 casas (6 nobres). 270 linhas de crônica. 20 frentes. 64 missões. 94 notícias.
`meta = {'nome':'Belogar','ano0':1218,'anos':825,'semente_historia':5,'reino':'r_hoje'}`.
Personagem `eu_3`, Ferroem, nível 13, em Vale do Corvo; andou 13 das 24 estradas e conhece 11 dos 16 povoados.

### Povoados (id = nome sem acento; posição em léguas; povo; casa)
| Lugar | Tipo | x,y | Povo | Casa |
|---|---|---|---|---|
| Vale do Corvo | capital | 0,0 | 3977 | Astolan (tomaram dos Orirena) |
| Várzea da Névoa | cidade | −5,25 −1,31 | 1283 | Orirena |
| Ribeira da Névoa | cidade | 2,1 −5,41 | 1519 | Orirena |
| Castro Real | vila | −3,14 −6,4 | 367 | Orirena |
| Castro do Sal | vila | 2,75 −1,49 | 402 | Astasal |
| Pedra Verde | vila | 4,83 2,44 | 298 | Astolan |
| Pedra Velha | vila | 5,25 −3,01 | 360 | Orirena |
| Várzea Brava | vila | 7,88 −0,25 | 377 | Terigar |
| Castro Branco | aldeia | 0,76 −10,11 | 110 | Orirena |
| Ponte da Cruz | aldeia | 7,66 2,94 | 108 | Orirena |
| Pinhal do Ferro | aldeia | −2,65 9,05 | 140 | Orirena |
| Coval do Vento | aldeia | −8,25 −3,43 | 49 | Orirena |
| Souto Negro | aldeia | 7,35 −4,26 | 118 | Orirena |
| Ribeira do Lobo | posto | 2,88 8,74 | 129 | Orirena |
| Ermida Verde | posto | 9,41 4,63 | 138 | Orirena |
| Penha das Rosas | posto | −9,93 −1,96 | 46 | Orirena |

Bordas livres para sair do reino: Penha das Rosas (oeste), Ermida Verde (leste), Pinhal do Ferro e Ribeira do Lobo (norte), Castro Branco (sul).

### Estradas (blocos, perigo). O bando é SÓ O MESTRE
Vale do Corvo–Castro do Sal 2 p1 **fechada** desde o Dia 183 (guerra dos Astolan) · Vale do Corvo–Várzea da Névoa 4 p1 (a única aberta da capital) · Castro do Sal–Pedra Velha 2 p2 · Castro do Sal–Pedra Verde 3 p1 (bando 2) · Ribeira da Névoa–Castro do Sal 3 p2 · Ribeira da Névoa–Pedra Velha 3 p2 · Ribeira da Névoa–Castro Branco 3 p2 · Ribeira da Névoa–Castro Real 4 p2 · Castro Real–Castro Branco 4 p3 · Castro Real–Coval do Vento 4 p2 · Várzea da Névoa–Castro Real 4 p2 · Várzea da Névoa–Coval do Vento 3 p2 · Várzea da Névoa–Penha das Rosas 3 p2 · Coval do Vento–Penha das Rosas 2 p3 **fechada** desde o Dia 309 (horda) · Pedra Velha–Souto Negro 2 p2 · Pedra Velha–Várzea Brava 3 p2 · Pedra Verde–Ponte da Cruz 2 p2 (bando 5) · Pedra Verde–Várzea Brava 3 p2 (bando 2) · Pedra Verde–Ribeira do Lobo 5 p2 · Várzea Brava–Ponte da Cruz 2 p2 · Várzea Brava–Souto Negro 3 p2 · Ponte da Cruz–Ermida Verde 2 p3 · Ponte da Cruz–Souto Negro 5 p2 · Pinhal do Ferro–Ribeira do Lobo 4 p3.

### Ermos (12)
Souto das Águas (floresta p1) · Bosque do Urso (floresta p2) · Penhascos das Águas (serra p3) · Brejo do Ferro (brejo p2) · Charneca dos Sinos (campo p1) · Grutas do Vento (caverna p2). Arrabaldes p1, a 1 bloco: Matagal de Vale do Corvo, Hortas Velhas de Castro Real, Rossio de Castro do Sal, Devesa de Pedra Verde, Capoeiras de Ponte da Cruz, Baldios de Pinhal do Ferro.
SÓ O MESTRE: a toca de goblins com xamã no Souto das Águas; o lobisomem da Charneca; nos Penhascos, o dragão jovem Brasa já morreu.

### Masmorras (8, nenhuma limpa). As origens são SÓ O MESTRE
| Masmorra | Junto de | Níveis (cat, salas) | Origem |
|---|---|---|---|
| Cripta dos Miraves | Várzea da Névoa | 0×6 | cripta dos Valedel, selada em 1112 |
| Cripta dos Vericor | Castro Branco | 1×5, 2×4 | cripta dos Orirena, selada em 613 |
| Mina da Névoa | Penhascos das Águas | 1×6, 2×8 | o ferro de Pinhal do Ferro, abandonada em 1152 |
| Ruínas da Garça | Bosque do Urso | 1×13, 2×9, 3×16 | era Vale da Bruma, saqueada em 1134 |
| Ruínas do Urso | Souto das Águas | 2×10, 3×15, 4×10 | era Várzea Larga, saqueada em 745 |
| Toca do Sal | Charneca dos Sinos | 0×10, 1×5 | atalaia perdida em 716 |
| Toca do Touro | Bosque do Urso | 1×10, 2×7 | atalaia perdida em 607 |
| Covil dos Sinos | Penhascos das Águas | 5×4 | o dragão ancião, a Fome da Serra, desceu em 398 sobre o ouro de Souto Alto e dorme sobre a peça Mítica |

### Casas e guildas
Nobres: Orirena (Vale do Corvo, 478, senhora Gilela, a coroa em `r_hoje.casa`), Terigar (Várzea Brava, 501, Orlando), Astasal (Castro do Sal, 550, Nororado), Astolan (Pedra Verde, 651, Valada), Falaroz (Várzea da Névoa, 490, caiu em 704), Valedel (Ribeira da Névoa, 522, caiu em 902).
**Desencontro vivo:** `vale_do_corvo.casa` é Astolan desde o desfecho de f05, mas `reinos.r_hoje.casa` segue Orirena. A área 12 decide quem reina e escreve por evento `mestre`.
Comuns (107; id `c_NOME_SEDE`, o mesmo nome se repete em várias sedes):
- Vale do Corvo: Moreno, Outeiro, Leal, Godinho, Veloso, Mota, Cordeiro, Cabral, Pardo, Amado, Ferreira, Antunes, Junqueira, Lemos, Bravo, Neiva, Lagos, Sampaio, Fontes
- Várzea da Névoa: Outeiro, Fontes, Amado, Cordeiro, Veloso, Raposo, Pardo, Antunes, Salgueiro, Lemos, Coelho, Teixeira, Caldas
- Ribeira da Névoa: Matos, Couto, Mota, Barreiro, Calvo, Moreno, Freitas, Coelho, Rego, Paiva, Rocha, Seixas, Antunes
- Castro Real: Neiva, Dorneles, Amado, Moleiro, Serra, Pastor, Sampaio · Castro do Sal: Teixeira, Prado, Dorneles, Junqueira, Matos, Tavares, Cabral
- Pedra Verde: Cabral, Pereira, Bastos, Teixeira, Souto, Faria, Ribeiro · Pedra Velha: Dorneles, Outeiro, Moleiro, Bastos, Pinheiro, Caldas, Rego
- Várzea Brava: Matos, Sampaio, Pinheiro, Franco, Leal, Cordeiro, Prado · Castro Branco: Neiva, Paiva, Cabral · Ponte da Cruz: Rocha, Valente, Caldas
- Pinhal do Ferro: Dorneles, Moreno, Bravo · Coval do Vento: Rego, Outeiro, Lemos · Souto Negro: Calvo, Valente, Pinheiro
- Ribeira do Lobo: Bravo, Gago, Teixeira, Coelho · Ermida Verde: Rego, Pardo, Leal, Barreiro · Penha das Rosas: Franco, Dorneles, Souto, Couto

Guildas: Ordem da Raposa, Mesa do Corvo Branco, Liga do Sino Rachado (as três em Vale do Corvo), Companhia do Lobo Cinzento e Irmandade da Estrada (Várzea da Névoa), Guarda das Sete Pedras (Ribeira da Névoa).

### SÓ O MESTRE: frentes sem fim no Dia 432
f03 os mortos da Cripta dos Miraves (Várzea da Névoa, passo 4) · f09 a seca de Pedra Verde (4) · f13 a Fome da Serra, o que dorme (1) · f14 o herdeiro do erro (Várzea da Névoa, 4) · f15 a guerra dos Astolan (Vale do Corvo, 4) · f16 o herdeiro do erro (Ribeira da Névoa, 5) · f18 a horda da toca (Várzea da Névoa, 4) · f19 o herdeiro do erro (Vale do Corvo, 1) · f20 a fome de Pedra Verde (0).
Com desfecho: f02 e f17 a horda, f05 os Astolan, f08 a corrida da Liga, f10 o sal de Castro Branco, f12 as luzes das Ruínas do Urso. Barradas: f01, f04, f06, f07, f11.

## 6. A história: 825 anos (393 a 1218)
**Reinos (sucessão, nunca dois ao mesmo tempo):** `r_0` Souto Alto 393–524 · `r_1` Ribeira Brava 525–869 · `r_2` Pinhal Seco 870–948 · `r_hoje` Belogar 949–. Registro: `{nome, fundado, caiu, casa}`; `casa` é nula nos caídos. Os três caíram do mesmo jeito: "a coroa se parte, as casas se matam pelo que sobra".
**Guerras (17, todas entre casas):** 636–642 dos Irmãos (Orirena vencem Astasal) · 698–704 Dois Rios (Astasal; cai Falaroz) · 707–710 Inverno Longo (Orirena) · 781–785 da Ponte (Orirena vencem Valedel) · 853–856 da Coroa (Astasal; Vale do Corvo saqueado) · 868–873 Cem Dias (Terigar vencem Valedel) · 869–874 da Ponte (Terigar vencem Astolan) · 895–902 do Sal (Orirena; cai Valedel) · 901–906 do Sal (Orirena vencem Astolan) · 957–963 da Coroa (Astasal vencem Terigar) · 1000–1002 do Sal (Astasal vencem Astolan) · 1093–1097 Dois Rios (Astasal vencem Terigar) · 1104–1109 da Ponte (Astasal vencem Orirena) · 1124–1128 do Trigo (Astolan vencem Astasal) · 1133–1138 do Sal (Terigar vencem Astasal) · 1183–1184 das Torres (Orirena vencem Astolan) · 1194–1201 do Trigo (Astolan vencem Orirena).
**Pestes:** 740 Penha das Rosas, 851 e 868 Ribeira da Névoa, 873 Castro Branco, 986 Ponte da Cruz, 1166 Ribeira do Lobo. **Fomes:** 808 Várzea Brava, 844 Pedra Verde, 872 Pinhal do Ferro, 888 Coval do Vento, 997 Ermida Verde, 1062 Ponte da Cruz.
**Lendas (feito, morte):** Alba 455, 491 · Maskia, anões, 514, 562 · Fuma, pequeninos, 598, 615 · Tarnin, anões, 607, 649 · Valelado 721, 749 (fechou a fenda de onde saíam os mortos) · Aldo 780, 821 · Genoveva 812, 823 · Aerine, elfos, 830, 851 · Marana 833, 860 · Marelão 961, 984 (expulsou os orcs da serra) · Fiddana, gnomos, 1062, 1083 · Pilela, pequeninos, 1077, 1119 · Mapi, pequeninos, 1091, 1105 · Brarku, meio-orcs, 1127, 1165. Vivas no Dia 1: Nynena (elfos, 1195), Taskin (anões, 1206; morreu no Dia 68), Drastum (anões, 1211; morreu no Dia 371).
**O feito primeiro da crônica:** 1179, Louorina, o primeiro do mundo a forjar com núcleo de bicho que ele mesmo matou.

**O que se diz de fora do reino: NADA.** Busca em HISTORIA.md, na crônica e nos textos do motor: nenhum reino vizinho, mar, porto ou estrangeiro. A história pública diz que 393 é "a primeira coroa de que se tem lembrança". Pontas livres para encaixar sem contradizer: os povos não humanos sempre vêm "dos anões", "dos elfos", sem terra dita; os orcs expulsos "da serra até o último" em 961; o cerco de Pedra Verde em 514, sem dizer quem cercava; as quedas de 524, 869 e 948, sem causa externa.
**SÓ O MESTRE, a melhor ponta para o reino debaixo da serra:** em 544, "os anões da serra forjam o Bordão da Serra (Mítica)", crônica em Pedra Verde, tag `peça` (o livro do jogador a esconde). É a peça sobre a qual a Fome da Serra dorme. As outras peças altas: Martelo da Aurora 493 (Constança, Lendária), Arco da Última Noite 520 (Maskia, Lendária), Acha da Promessa 613 (Tarnin, Única), Arnês do Juramento 840 (Marana, Única), Bordão da Viúva 966 (Marelão, Única), Martelo do Lobo 1049 (Urka, Lendária), Escudo do Rei Velho 1063 (Fiddana, Única).
**Contradição que já existe (SÓ O MESTRE):** as Ruínas do Urso dizem 745 "na guerra da Ponte", e essa guerra é de 781 a 785. As Ruínas da Garça usam "saqueada em 1134" dentro da guerra de 1133, e batem.

### As leituras da crônica (armadilhas)
| Quem lê | Como | O que uma linha nova causa |
|---|---|---|
| `tabelas_classes.lendas_da_cronica` :811 | tags `lenda` + `lenda,morte`; `peça` com "O mestre X forja ... (Única)" ou "(Lendária)" | nasce classe Lendária `L:nome`; `classe.catalogo` classe.py:46 tem cache por (semente, nº de linhas) |
| `historia.mestres` :197, `lendas_mortas` :206 | regex do texto literal | entram no sorteio do fio do próximo personagem (`fio.tira` fio.py:73) |
| `dons._feito_da_cronica` dons.py:781 | texto e tag | alcunha herdada |
| `gente._q_conta` gente.py:309 | qualquer linha, `rs.choice` | vira notícia pública. Mudar o tamanho muda qual história é contada dali em diante |
| `historia_publica.publica` :35 | esconde só tags `ruína`, `feito`, `peça` | o resto vai ao HISTORIA.md |

**Regra para linha nova:** `dict(ano=, texto=, onde=None ou lugar existente, tags=['fora','reino_x'])`. Não usar `lenda`, `peça`, `morte`, `guerra`, `queda` nem `reino`. A linha tem de ser de conhecimento público.

**historia_publica.escreve** (historia_publica.py:110) supõe UMA sucessão: `reinos = sorted(M['reinos'].values(), key=fundado)` :116, "a de hoje é `reinos[-1]`", conta as coroas caídas e divide a linha do tempo por reino. Reino vizinho em `mundo.reinos` fundado depois de 949 viraria "o reino de hoje"; fundado antes de 393 mudaria os "825 anos". Também lista todo povoado e ermo (:223): lugar secreto aparece no livro do jogador.

## 7. O que quebra (ou muda) quando um lugar novo entra no save andado
1. **Segunda `capital`.** Usam a primeira achada: frentes.py:140 e :284, peso.py:135, rivais.py:216, :492, :581, :608, nome_lamina.py:429, mare.py:297. historia.py:41 idem (mundo novo). Vale do Corvo é o primeiro da ordem do json e seguiria achado, mas é sorte de ordem. `classe.py:880` aceita qualquer capital. Saída segura: tipo `cidade` com campo `coroa: 'r_x'`, ou tipo próprio.
2. **Céu.** `ceu.terras` ceu.py:63 é toda capital e cidade com x,y, e `terra` pega a mais perto. Cidade nova perto da borda muda a terra dos vizinhos e a promessa do céu já dita. Longe o bastante, não muda. Sem x,y, não entra.
3. **Feito "Pé de Estrada".** viagem.py `chega` compara `len(andou)` com TODAS as estradas do jogo: estrada nova sobe a meta do jogador (13 de 24 hoje) e dos rivais. Filtrar por reino, ou fixar o conjunto de antes.
4. **Mapa.** Lugar com x,y aparece no MAPA.svg e encolhe o resto (seção 4). Lugar distante nasce SEM x,y, ou com `mx,my` lidos por um mapa próprio.
5. **Janela.** `noticias.nova(janela=True)` chega na hora a todo povoado, também ao de outro reino.
6. **Grafo.** Ligou estrada, liga comércio (a prata do mundo pode escorrer para fora), notícia, rival e missão.
7. **Estrada** só liga dois POVOADOS, com 1 a 6 blocos (`ESTRADA_LONGE` :187), uma por par. Distância maior pede postos no caminho, ou outro meio (navio, caravana) que mude `pessoa.lugar` por evento próprio.
8. **Sorteios com lista de povoados** mudam dali em diante (o passado não muda): `fio._novo_inimigo` fio.py:172, `rivais.um_novo`, `nome_lamina`, `mare`. Gente e rivais podem NASCER num reino distante.
9. **`porta.sem_mato`** porta.py:790 e a entrada da porta já rodaram: povoado novo não ganha arrabalde sozinho. Pôr o ermo na mesma entrada.
10. **Prata.** Cada povoado aberto cria 5 de prata por pessoa. A entrada confere a soma do mundo (`mercado.prata_do_mundo` mercado.py:165): declarar quanto nasceu, em vez de exigir igual.
11. **Peças raras.** A prateleira e o tesouro de masmorra novos somam peças. No mundo novo, `R.RARO` é contado.
12. **`em`.** Usar `nomes.em(nome)` e `estado.de_nome`; sem `em`, o texto sai "em o Porto".
13. **Texto com "o reino", "a capital", "Belogar"** sem qualificar está em sobre, mesa e notícias: revisar o que o jogador lê fora de Belogar.

## 8. Quanto custa, e onde guardar o reino distante
**Medido no registro (dias 2 a 432):** 83,1 eventos e 49,1 KB por dia. Por povoado com mercado: 2 eventos (`producao`, `consumo`) e **1,8 KB por dia**. Fora isso: `rival` 15,1/dia, `querer` 14,3/dia (gente com nome), `ninhada` 3,2/dia (12 ermos), `covil` 2/dia, `noticia` 1/dia (~2 KB).
**Conta de papel:** 60 povoados inteiros a mais = +108 KB/dia, +39 MB/ano. `eventos.jsonl` já tem 21,8 MB, e o GitHub recusa arquivo acima de 100 MB. O arquivo é percorrido do começo em atributos.py:193, maldicao.py:149, missoes.py:119 e :131, porta.py:765 e turno.py:29. Só a cauda, do fim para trás: batida.py:237 (1,5 MB finais), classe.py:88 e :114, atributos.py:341.
**CPU:** não medida aqui. O registro em MUDANCAS.md:286 dá 364 dias em 21 s (~58 ms/dia, 16 povoados). Cresce mais que linear: cada `aplica` copia os dicionários tocados, e `regiao.estradas` varre todos os lugares a cada chamada, por povoado. Medir com `provas_ano.py` num rascunho (`MOTOR10_MUNDO`), antes e depois.

### Três níveis de detalhe (recomendação)
| Nível | Onde mora | Custo | Quem o vê |
|---|---|---|---|
| **1. longe** | seção nova `mundo.fora[rid]` (cidades são dados dentro do registro) | 1 evento por semana para todos | só a seção nova |
| **2. ponte** | 1 ou 2 povoados de verdade na fronteira (`posto`, pop ~100), ligados a Penha das Rosas ou Ermida Verde | ~1,8 KB/dia cada | todos os módulos |
| **3. perto** | a cidade acorda: nasce por `gera`, com `funda` e gente, quando o jogador entra na ponte | inteiro | todos os módulos |

Forma proposta para o nível 1:
```python
E['mundo']['fora']['r_magia'] = dict(nome='...', coroa='...', cara='o que todo mundo sabe', lei={...}, crime=[...], compra={'bem':1.4}, vende={...},
  cidades={'cid_x': dict(nome=, tipo=, pop=, sobre=, acordou=None)}, humor={'r_hoje':0,'r_divida':-2}, tensao=0, desde=dia, sabido=[])   # sabido: o que o jogador já ouviu
```
Por que não em `mundo.reinos`: só se escreve em `gera`/`mestre` (a virada não o mudaria) e quebra o livro da história. O segredo de cada reino NÃO vai no registro público: vai em `mundo.oculto['fora/r_x']` e no `SO_O_MESTRE.md`.
Um lugar de tipo novo fora de POVOADOS (`'longe'`) também passa no valida e fica inerte sem pop. Mas aparece em varreduras de `E['lugares']`, não recebe estrada, e quem o visse iria a um lugar sem nada: serve só como marcador.

**Dormir de novo.** Não há como apagar lugar (nenhum efeito o faz, e item, gente e notícia apontam para ele). Para esfriar, guardar `pop`/`produz` em campo próprio e pôr `pop` em 0: mercado e fome param. Custo residual: as varreduras.

## 9. Os ganchos (contrato)
| Nº | Arquivo:linha | Entra | Sai |
|---|---|---|---|
| G1 | etapa310.py `FRENTES += ('reinos',)`; `reinos.efeitos_entrada(E)` | E | `[(tipo, efeitos, texto, lugar)]`: marco, seção, lugares. Vale para save e mundo novo |
| G2 | viagem.py:142 `anda`, depois do encontro resolvido | E, pid, v, enc | linhas de achado; sorteio próprio |
| G3 | viagem.py:168 `chega`, junto de `porta.chegou` | E, pid (já no lugar novo) | linhas: a cara da cidade, a lei, a alfândega |
| G4 | viagem.py:81 `ir`, depois de `fechada` | E, pid, estrada, destino | recusa ou nada |
| G5 | noticias.py:32 `nova` (chamar) | posto de Belogar, texto, tag `fora` | efeitos |
| G6 | diretor.py:22 `pauta` | E | uma linha a mais, só leitura |
| G7 | frentes.py:51 `molde_de`, :86 `_efeitos`, :24/:38 dono `reino:` | molde, verbo | efeitos, textos |
| G8 | campo `lugar.regra` e módulo próprio | E, lid, bloco | efeito no corpo, no encontro, na coleta |
| G9 | tabelas_mundo.py:140+ `MODULOS += ['reinos','lugares']` | ganchos `virada`, `mesa`, `voce`, `so_mestre`, `retomar` | a virada semanal |
| G10 | tabelas_mundo.py:188 `SECOES_MUNDO += ('fora',)` e um `if sec == 'fora'` em estado.py:1189 | registro | a forma conferida |
| G11 | tabelas_mundo.py:119 `EVENTOS += ['reino']` e :133 `MUNDO_SOZINHO` | tipo do evento da virada | fora dos fatos do turno |
| G12 | mercado.py:193 `preco` (um fator) | E, lid, bem | × fator do reino. Passa por tudo: comércio, venda, rivais. Só para lugar com `reino` de fora |
| G13 | masmorra.py:1886 `poe` (planta à mão), `entradas`, `fim` | planta | efeitos |
| G14 | historia_publica.py:110 | `mundo.fora[...].sabido` | seção "As terras de fora", só com o que se ouviu |
| G15 | mapa.py:62 | filtrar `l.get('reino') in (None,'r_hoje')` | o mapa de Belogar intacto |

### Receita da entrada no save
1. `if marco: sys.exit('não roda duas vezes')`; marco em `mundo.oculto['entrada/reinos']`, evento `'entrada'`.
2. `antes = estado.valida(E)`; recusar se já estiver torto. Guardar `prata_do_mundo`.
3. Seção `fora` por evento `'gera'`. Lugares de ponte: `lugar nasce`, estradas depois dos dois povoados, ermo ao lado, vizinhos dos dois lados.
4. Tudo por `sorte_fixa`, id por `gera.slug(nome, set(E['lugares']))`, nomes por `nomes.Nomes(r, usados=[...])`. O relógio não anda.
5. `estado.valida(E) == []`; prata = antes + a declarada; só então `grava`. A saída inteira vai para `mundo/saidas/`, SÓ O MESTRE.
6. Ensaiar numa cópia (`MOTOR10_MUNDO`). `estado.grava` recusa prova rodando no mundo do jogador (estado.py:130).

## 10. As provas que fixam números
| Prova | O que fixa |
|---|---|
| provas_regiao.py:115 | os tipos iguais a `R.LUGARES`, 24 estradas, grafo conexo, ≥6 ermos, 8 masmorras |
| provas_regiao.py:116 | 165–225 pessoas, 40 rivais, 6 guildas, raras 12/4/3/1 por categoria |
| provas_regiao.py:117 | 45–90 peças Raras, 13 frentes. A mesma semente dá o mesmo mundo; nasce em <5 s |
| provas_ano.py | prata igual no fim do ano, 3–8 frentes com desfecho, 2–5 barradas, comida 0,6–2,2, ano <2 min |
| provas_masmorra.py:631 | molde, contagem de lugares e prata da masmorra gerada |
| provas_ceu.py, provas_porta.py | o módulo em `etapa310.FRENTES` e em `M.MODULOS`; a promessa do céu |
| provas_povos, provas_mercado, provas_caca, provas_criaturas | tabelas por tipo de lugar e por habitat |

Se a entrada nova rodar DENTRO de `gera.mundo` e criar povoado, provas_regiao.py:115 a 117 caem: contar só `reino == 'r_hoje'`, ou pôr a ponte fora do gerador. MESA + RETOMAR têm teto de 22 KB: a mesa dos reinos cabe em 1 ou 2 linhas.

## 11. Ordem sugerida
1. Seção `fora`, a virada semanal e as notícias por posto (G1, G5, G9, G10, G11). Não toca em lugar nenhum: risco quase zero.
2. Filtros de Belogar: capital, mapa, "Pé de Estrada", livro da história (G14, G15). Antes de qualquer povoado novo.
3. Uma ponte (posto) e a chegada (G3, G4). Medir a virada.
4. Acordar a primeira cidade; preço por reino (G12).
5. Ermos com regra e masmorras com passado, dentro de Belogar (G8, G13). Independe dos reinos: pode ir em paralelo.
