# 05 · O GRAVADOR (estado.py), o turno, a virada, a entrada

Mapa técnico para quem programa a variedade. Linhas conferidas no commit `5b65687` (estado.py: 2904 linhas). Mexeu no arquivo, a linha anda: confira com `grep -n`.
`M` = tabelas_mundo, `T` = tabelas, `E` = o estado inteiro na memória. Tudo o que está em "medido" rodou numa CÓPIA do save (13) ou na memória.

## 0. Em dez linhas
1. Um só escritor: `estado.aplica(E, tipo, efeitos, onde, quem, texto)` (estado.py:2293). Ninguém escreve em `E[...]` direto, salvo `E['turno']` (o turno.py).
2. `aplica` ensaia numa cópia, recusa com `sys.exit(frase)` e só então troca. Recusou: nada mudou. Não mudou nada: devolve `None`, sem evento.
3. Campo novo: LUGAR aceita qualquer um; ITEM aceita ao nascer e recusa depois; PESSOA recusa sempre, menos `marca.X`; MUNDO recusa seção nova, e `oculto` aceita tudo.
4. Tipo de evento novo = uma palavra em `M.EVENTOS`. Verbo novo = um `if` em `_um` + uma linha em `_toca`.
5. Módulo novo = o nome em `M.MODULOS`. Os ganchos (`virada`, `mesa`, `voce`...) são achados pelo nome da função.
6. Entrada no save = `MARCO` + `efeitos_entrada(E)`, numa lista de frentes. Vale para o save e para o mundo que nasce.
7. Não existe replay no motor. Refiz os 36.294 eventos por fora: dá o save, com 1 evento recusado (7.2).
8. O dia custa 0,13 a 0,17 s e 58 KB de eventos. Cinco vezes o mundo: 0,4 a 0,7 s e 250 a 285 KB (13).
9. O gargalo não é o tempo, é o `eventos.jsonl` (21,8 MB hoje; o GitHub recusa arquivo de 100 MB) e a MESA (21,6 KB de um teto de 24).
10. Efeito que `_toca` não conhece copia o mundo inteiro: 30 ms em vez de 0,2 ms.

## 1. O formato do estado
`ARQS` (estado.py:107) = `relogio, lugares, gente, itens, turno, mundo`, um JSON cada em `pasta()` (:115: `$MOTOR10_MUNDO` ou `motor10/mundo`), mais `eventos.jsonl`.
- `carrega()`:119 lê os seis, põe `E['_novos']=[]` e chama `tempero.registra(E)` e `evolui.registra(E)`: o que o mundo INVENTOU (feitiço, trança) entra nas tabelas globais do processo e o de outro mundo sai.
- `grava(E)`:130 escreve cada um em `.tmp` + `os.replace` e acrescenta `_novos` ao jsonl. Recusa se `argv[0]` começa com `provas`/`estresse` e a pasta é a do save de verdade. **Script de medida com outro nome não tem essa trava.**
- `novo(semente)`:147 dá o esqueleto vazio. Tamanhos: gente 583 KB, itens 498, lugares 115, mundo 252.

```
relogio {"semente":5,"dia":432,"bloco":2,"eventos":36294}                      6 blocos/dia (M.BLOCOS_DIA), ano 364, semana 7
turno   {"n":133,"aberto":{"dia","bloco"},"evento0":N,"dados":[],"lutas":[],"perguntas":[{"n":1,"texto":"..","opcoes":{"a":".."}}],"respondidas":[],"notas":[]}
itens   {"seq":1290,"oseq":83,"obras":{},"itens":{"i0784":{..}}}
mundo   {"meta":{..},"casas":{},"reinos":{},"cronica":[],"frentes":{"f20":{..}},"missoes":{"m0233":{..}},"caixa":{"cx0021":{..}},"noticias":{"n00413":{..}},"oculto":{..},"seq":{"frente":20,"missao":233,"noticia":413,"caixa":21},..}
```
### 1.1 Pessoa (`E['gente'][pid]`; 245, das quais 215 vivas)
O jogador é `eu_3` hoje. **Nunca escrever `'eu'`: `estado.eu(E)` (:233).**
```
{"nome":"Ferroem","lugar":"vale_do_corvo","grau_oficio":..,"nivel":13,"atributos":{12 chaves de T.ATRIBUTOS},"maestria":{"forja":4},"treino":{},"moedas":9,
 "corpo":{"fome":0,"sono":0,"cansaco":0},"pv":163,"feridas":[{"parte":"braços","grave":false,"dia":375,"repouso":3.5}],"estado":"vivo","carga":{"madeira:0":1},
 "jogador":true,"povo":"anão","talento":{},"lacos":{"eulalia":"pai"},"habilidades":{"tranco":{"grau":1,"marcas":10,"origem":"arvore","desde":310,"dia_grau":null,"feitos":[]}},
 "arvore":[..],"feiticos":[..],"mana":..,"tradicao":..,"classe":{"chave","nome","rar"},"voto":..,"vicios":..,"alcunhas":..,"marca":{~52 chaves livres}}
```
NPC leva ainda `papel` (de `M.PAPEIS`), `guilda`, `rival`, `memoria:[{dia,de,o_que,peso}]` (até 12). Campo vazio costuma FALTAR: ler com `.get`.
### 1.2 Item (`E['itens']['itens'][iid]`; 1287)
```
{"id":"i0784","tipo":"arma","cat":0,"nome":"Besta de Ferord","familia":"besta","dur":[10,10],"efeitos":[{"chave":"gume","cheio":true}],"teto_efeitos":2,"efeitos_livres":2,"cheios_livres":1,
 "sob_medida":null,"historia":["Dia 93: ..."],"dono":null,"onde":"souto_negro","uso":null,"feito_por":"eu","dia":93}
```
- `dono` OU `onde`, nunca os dois. Armadura: `material`, `cobre`. Ferramenta: `oficio`, `forma`. `feito_por` guarda o pid da época (um `'eu'` velho não é o jogador de hoje).
- Por categoria hoje: 0:953, 1:220, 2:86, 3:15, 4:9, 5:3, 6:1. Nenhum `nucleo` no save hoje.
- O NÚMERO do efeito nunca se guarda (sai de categoria + cheio): `itens.efeito_erro` recusa chave a mais no efeito de luta (só `chave, cheio, emprestado, contra, gasto, vidro`). A "feição, não número" do DESENHO já é a forma do dado.
### 1.3 Lugar (`E['lugares'][lid]`; 198: 138 salas, 24 estradas, 12 ermos, 8 masmorras, 5 vilas, 5 aldeias, 3 postos, 2 cidades, 1 capital)
```
capital {"nome","tipo","em","x","y","estoque":{"metal:0":802,"prata":2970},"produz":{"comida":12.0},"pop":..,"vizinhos":{},"casa":"c_orirena","reino":"r_hoje","guarda":..,"alvo_pecas":..,"oficina":..,"povos":..,"preparo":..,"botica","runas","santuario"}
ermo    {"habitat","perigo","teto":{especie:n},"bichos":{especie:n},"coleta_teto":{"erva:0":n},"coleta":{..},"longe","covil","dragao"}
estrada {"tipo":"estrada","ponta":["a","b"],"longe":3,"perigo":1,"bando":0,"passa":..,"fechada":..}      estrada não leva vizinhos, bichos nem coleta
```
### 1.4 Mundo
`meta {"nome":"Belogar","ano0":1218,"anos":825,"semente_historia":5,"reino":"r_hoje"}` · `reinos.r_hoje {"nome":"o Reino de Belogar","fundado":949,"caiu":null,"casa":"c_orirena"}` (há 4 na história; só um é "o de hoje": `meta.reino`)
`noticias.n00413 {"dia","onde","texto","peso","tags","chegou":{lid:[dia,saltos]},"janela"}` · `caixa.cx0021 {"de","pede","prazo","opcoes","efeitos":{letra:[efeitos]},"padrao","motivo"}` (os efeitos guardados passam pelo gravador só quando a opção é escolhida)
`oculto`: 31 chaves hoje: os marcos `entrada/...`, `fio/eu_3`, `lamina`, `boato`, `tortos`, `feitiço/NOME`. Aceita dicionário aninhado, de qualquer tipo de evento.

## 2. Os verbos e os tipos de evento
### 2.1 Os nove verbos (`_um`, estado.py:805; o fim, "verbo desconhecido", em :1104)
| Verbo | Forma literal | Ramo |
|---|---|---|
| relogio | `['relogio', 1]` (blocos) | 809 |
| pessoa | `['pessoa','nasce',pid,reg]` · `['pessoa',pid,CAMPO,OP,val]` (sempre 5) | 812 · 813 |
| ferida | `['ferida',pid,'abre',parte,grave]` · `['ferida',pid,'repousa',n[,i]]` · `['ferida',pid,'sara',i]` | 897 |
| maldicao | `['maldicao',pid,'poe',reg sem id]` · `['maldicao',pid,MID,'passo'\|'quebra'\|'sabe'\|'suspensa'\|'condicao',v]` → `_maldicao`:2046 | 913 |
| lugar | `['lugar','nasce',lid,reg]` · `['lugar',lid,CAMPO[.sub],'poe'\|'soma',val]` | 914 · 915 |
| obra | `['obra','abre',reg]` · `['obra',oid,CAMPO,'soma'\|'poe',v]` (campo livre) · `['obra',oid,'fecha']` | 935 |
| estoque | `['estoque',lid,bem,'soma',n]` (a prata também) | 961 |
| item | `['item','nasce',reg]` · `['item',iid,'some']` · `['item',iid,CAMPO,OP,val]` | 973 · 990 · 993 |
| mundo | `['mundo',SEC,ID,'poe',reg\|None]` · `['mundo',SEC,ID,CAMPO[.sub],'poe'\|'soma'\|'junta',v]` · `['mundo',UNICA,CAMPO[.sub],'poe'\|'soma',v]` · `['mundo',LISTA,'junta',reg]` | 1103 → `_mundo`:1244 |

Uso no save: estoque 221.503, pessoa 37.152, lugar 9.217, mundo 5.342, item 3.376, relogio 2.586, obra 478, ferida 103.
### 2.2 Tipos de evento
`M.EVENTOS` (tabelas_mundo.py:119, com `+=` em :129): 64 nomes. Listas que olham o tipo:
- `NASCE=('gera','mestre')`:130: só aqui nasce lugar, gente e **prata**. Exceção: gente em 'entrada' com `marca.fio_de`. **'entrada' não faz nascer lugar, gente nem prata.**
- `NA_LUTA=('luta','mestre')`:131: com luta aberta, só estes. `ROTINA`:132 vira uma linha por dia no RETOMAR.
- `MUNDO_SOZINHO`:133: o tipo do mundo que não conta como fato do turno. **Tick diário novo: pôr o tipo aqui**, ou o RETOMAR (teto `RETOMAR_FATOS=40`) enche.
- Em estado.py, quem pode mexer em cada campo: `TALENTO_EVENTOS`:112, `REGIAO_EVENTOS`:1110, `HAB_*_EVENTOS`:1351-1360, `ARVORE_EVENTOS`:1422, `CLASSE_EVENTOS`:1516, `XP_EVENTOS`:1665, `JURA_EVENTOS`:1668, `VICIO_EVENTOS`:1669, `POVO_EVENTOS`:1940. **Tipo novo que dê XP, habilidade, talento ou laço entra também na lista certa**, senão "só entra em evento ...".

## 3. `aplica` passo a passo (estado.py:2293)
1. `tipo in M.EVENTOS` (:2297); efeitos não vazios; luta aberta só com `NA_LUTA`.
2. Junta ao evento o treino dos dados rolados (`E['_uso']`, que o `teste.rola` encheu): **um teste rolado num ato alheio cai no próximo evento da mesma pessoa.**
3. `_ensaio(E, efeitos)`:2256 copia só o que `_toca(ef)`:2234 diz.
4. Para cada efeito, as portas por tipo de evento (2.2) e então `_um(ensaio, ef)` (texto de erro ou None). A ordem importa: o segundo efeito vê o primeiro.
5. As conferências de conjunto: limites de habilidade, dons, uso do dia, grau, e `_campos_faixa_erro`:2170 em cada peça tocada (efeitos dentro do teto e da faixa).
6. Nada mudou: `None`. Dois jogadores: recusa.
7. NPC que mudou de corpo, feridas, mana ou pv fora de 'casa' ganha `marca.cena` = o dia (o descanso de fundo o pula). **É efeito colateral fora da lista de efeitos.**
8. Troca `E[arq]` pelas cópias; `relogio.eventos += 1`; `_novos.append({id,dia,bloco,tipo,onde,quem,efeitos,texto})`; devolve o evento.

**Referência velha:** `p = E['gente'][pid]; aplica(...); p['moedas']` lê o objeto ANTIGO. Reler `E['gente'][pid]` depois de todo `aplica`.
**Ler também o retorno:** `None` é "nada mudou", não é erro.
**Id novo antes de nascer:** quem precisa do id no mesmo evento calcula `s0 = E['itens']['seq']` e usa `f"i{s0+k:04d}"` (gera.py:429, frentes.py:254). No mundo: `n = (seq.get('noticia') or 0)+1+[os já postos em ja]` e `['mundo','seq','noticia','soma',1]` no mesmo evento (noticias.py:41, caixa.py:30, missoes.py:71). Seção nova com id numerado segue esse molde.

## 4. Quem recusa o quê (testado na memória) e como abrir
| O que se tenta | Hoje | Quem recusa / o que fazer |
|---|---|---|
| Campo novo em LUGAR (`poe`, e `.sub` com `soma`) | ACEITA calado | `_lugar_erro`:549 acaba em `return None`. Pôr ali a forma do campo, e no `valida` |
| Campo novo em LUGAR ao nascer | ACEITA | `_nasce_lugar`:788 só exige texto em nome, em, tipo, habitat, sobre |
| Trocar o `tipo` do lugar | ACEITA; o `valida` depois reclama das estradas | ponta de estrada tem de ser `M.POVOADOS`:186. Tipo novo de povoado (reino, porto, feitoria) entra ali |
| `estoque` de bem que não existe, ou `metal:5` | ACEITA no gravador | ninguém confere em `_um`:961. Erro de digitação cria bem fantasma |
| `carga.BEM` que não existe, ou `metal:3` | recusa | `bem_conhecido`:458 + `M.MATERIA_ATE=2` |
| `coleta`/`coleta_teto` de matéria nova ou cat > 2 | recusa | `_conta_erro`:537 (`M.MATERIAS`, `M.MATERIA_ATE`) |
| `bichos`/`teto` de espécie nova | recusa | `especie`:470: a espécie tem de estar na tabela de bichos |
| Campo novo em PESSOA ao nascer | recusa | lista `ruins`:754 = fixos + `NASCE_MAGIA`:1297 + `PESSOA_4B`:1939 + `NASCE_REGIAO`:1109 + `NASCE_DONS`:1664 |
| Campo novo em PESSOA por `poe` | recusa | `campo not in CAMPOS`:868. Abrir: tupla `PESSOA_X` + ramo antes de :868 (ver 4.1) |
| `marca.X` em PESSOA | ACEITA (`poe`, e `soma` se número) | livre, menos `marca.unicas`, `marca.caca`, `marca.masmorra`, `marca.viagem` (com forma). Só o 1º ponto divide: `marca.alma.x` cria a chave `"alma.x"` |
| Campo novo em ITEM ao nascer | ACEITA | `_um`:973 confere tipo, cat, nome, dur, magia, 4b, habilidade; o resto passa |
| Campo novo em ITEM depois de nascido | recusa | lista fechada em `_um`:993-1101. Abrir: ramo + `_ITEM_LEVE`:2231 |
| `item.tipo` novo (anel) | recusa | `TIPOS_ITEM`:109; se for vestido, ver 9.2 |
| Chave de efeito nova | recusa | `_efeito_erro`:2127: tem de estar em `itens.EFEITOS` / `TO.FERRAMENTA_EFEITOS` |
| Campo a mais dentro do efeito | recusa | `itens.efeito_erro` (`sobra`) |
| Seção nova em MUNDO | recusa | `M.SECOES_MUNDO`:188 (e, se for o caso, `SECOES_LISTA`, `SECOES_UNICAS`, `SECOES_GERA`) |
| Campo a mais em frente, missão, reino, obra | ACEITA | `_mundo_forma`:1189 confere só os que conhece |
| `reinos`, `casas`, `cronica` fora de gera/mestre | recusa | `M.SECOES_GERA`:191 (a crônica entra também em 'entrada') |
| `mundo.oculto` qualquer chave | ACEITA de qualquer evento | sem forma nenhuma: escrever uma no `valida` do módulo |
| Verbo ou tipo de evento novo | recusa | `_um`:1104 / `M.EVENTOS`:119 |
| Gente ou lugar nascendo em 'entrada' | recusa | usar 'mestre' (como mestres.py) ou 'gera' |

**"Aceita calado" é o perigo:** o campo escrito errado passa, o `valida` não vê e ninguém lê. Todo campo novo ganha a sua forma no dia em que nasce.
### 4.1 Abrir um campo de PESSOA (o molde: PESSOA_DONS)
```python
PESSOA_ALMA = ('alma', 'reputacao')                              # estado.py, perto de :1662
# em _um, junto dos outros (entre :813 e :868):
        if raiz in PESSOA_ALMA: return __import__('alma').verbo(E, pid, p, campo, op, val, ef)      # '' ou None = certo; texto = recusa
# em _nasce_pessoa:754, somar PESSOA_ALMA à lista
# em valida, no laço da gente:  P += alma.erros(E, pid, p)       # precedente: unica.valida, veio.valida, evolui.erros
```
Precedente de verbo entregue a um módulo: `evolui.verbo_tranca(E, pid, p, op, val, ef, tipo)`. `_toca` já cobre (pessoa de 5 partes = só aquela pessoa).
### 4.2 A escolha barata
- Do NPC ou do jogador, e só o módulo lê: `marca.X`. Zero linhas no gravador. É o que oficina_propria, laço, missões e classe fazem.
- Precisa ser conferido, visto na ficha ou nascer com a pessoa: campo próprio (4.1).
- Do mundo, pequeno e secreto: `mundo.oculto['x/...']`. Do mundo, com muitos registros e leitores: seção nova.
- Do item, fixo (de que matéria, de que fera, com que essência): campo no `nasce`. Mutável: ramo em `_um`.
### 4.3 A matéria: "nome:categoria"
`M.materia('metal',0) == 'metal:0'`; `M.le_materia(chave)`:58. `M.MATERIAS`:56 = metal, couro, osso, madeira, erva, peçonha. A matéria comum vai a `MATERIA_ATE=2`:71; dali para cima é NÚCLEO (item).
- **Matéria com nome (mithril, carvalho-negro) cabe de três jeitos.** (a) família nova em `MATERIAS`: muda sorteios em oficio, porta, unica, unica_oficio e tabelas_criaturas, que iteram a lista, e as provas. (b) Item `nucleo` com campos livres ao nascer (testado: `nucleo_de`, `poder`, `essencia` passam): o caminho sem abrir nada. (c) Chave de três partes `metal:3:mithril`: `le_materia` não a lê, é a mais cara.
- Subir `MATERIA_ATE` alcança 20 módulos (alquimia, bancada, bichos, caca, coleta_fx, contrato, cozinha, dragoes, magia_mundo, masmorra, mercado, oficio, unica_gente, unica_oficio e tabelas). Não subir; usar (b).

## 5. O ensaio e o custo
`_toca(ef)` devolve `[(arquivo, chave)]`, `'+'` (só a lista) ou `None` (deepcopy de tudo: 30 ms no mundo de hoje, cresce com ele). Cópia inteira hoje: `['pessoa',pid,'estado',..]` (a morte mexe em tudo), item com campo fora de `_ITEM_LEVE`:2231, `maldicao` (usa `itens.mseq`), e verbo desconhecido.
Verbo novo ou campo novo de item: **uma linha ali**. E o ramo não pode mexer em nada que `_toca` não declarou: mexeria no estado de verdade antes da recusa.

## 6. `valida(E)` (estado.py:2550-2774) e `_valida_regiao`:2777
Devolve lista de frases; vazia = certo. Percorre relógio, gente, itens (:2671 tipo, :2684 uso, :2695 obra), lugares, dragões, e a região (casas, frentes, missões, caixa, ids cruzados).
Corre em: `turno.fecha` (recusa fechar), MESA ("SÓ O MESTRE" mostra os erros), toda entrada, `gera.tudo`, quase toda prova. 0,05 s (0,4 s na primeira: importa os módulos).
Gancho: `P += X.valida(E)` no fim, ou `X.valida(E, pid, p)` no laço da gente. **Não há gancho por nome: é linha escrita.** Campo que o `valida` não conhece passa sem aviso.

## 7. Os livros derivados e o replay
### 7.1 Quem escreve o quê
| Livro | Quem | Quando |
|---|---|---|
| os 6 JSON + eventos.jsonl | `estado.grava` | todo comando que muda |
| MESA.md | `turno.abre`:188 | abre, fecha, corrige |
| RETOMAR.md | `turno.fecha`:364 | fecha |
| HISTORIA.md | `historia_publica.py`, à mão | não é o fecha (o CLAUDE.md diz que é) |
| MAPA.svg | `mapa.py`, à mão | |
| LEIA.md do mundo | `gera.py` | ao nascer |
| saidas/*.txt | cada comando | 420 arquivos hoje |
Nada derivado é fonte: apagar a MESA e rodar `abre` a refaz.
### 7.2 O replay (não existe no motor; refeito fora dele)
`E = estado.novo(semente)`; para cada linha do jsonl, `_ensaio` + `_um` por efeito + a regra da `marca.cena` + relógio. 36.294 eventos em 5,4 s: gente, lugares e mundo saem IGUAIS; nos itens, 1 diferença: o evento 2167 põe `critico_19` em i0677, que a regra de hoje recusa.
- **Regra nova que aperte `_um` quebra o passado.** O molde certo é `legado_1b(E)`:214: aceita o velho enquanto o marco não entrou.
- Quem usa o histórico: `turno._eventos_desde`:28 (lê o arquivo todo, 0,30 s), `atributos._eventos` (de trás para a frente até o nascimento; a classe conta atos por ele).
- A docstring de estado.py (:8-60) lista todas as formas de efeito: **forma nova se escreve lá também**. Conferência da onda final: (1) `valida` vazio; (2) replay antes e depois com o mesmo número de diferenças (1); (3) `prata_do_mundo` igual; (4) retrato de Ferroem igual fora dos campos previstos.

## 8. turno.py: a MESA e o fecho
### 8.1 `mesa(E)`:141, na ordem
cabeça + `ceu.no_alto` · `## Você` (`_voce`:41 + gancho `voce`) · `## Aqui` (`_aqui`:79, chama `frentes.aqui` e `porta.aqui`) · gancho `mesa`, um bloco por módulo na ordem de `M.MODULOS`, com linha em branco antes · `## Perguntas abertas` · respondidas · `## SÓ O MESTRE` (4 últimas rolagens ocultas, notas, gancho `so_mestre`, peças soltas, `valida`).
Bloco novo: `def mesa(E): return []` ou `['**Título** ...', '- linha']`. Lista vazia não gasta nada. Só do que se VÊ: o que a cena não mostra vai em `so_mestre(E)`.
### 8.2 O orçamento
Hoje 21.574 bytes: Você 5,8 KB, encanto 3,3, mercado 2,8, SÓ O MESTRE 2,3, Aqui 1,5. Tetos fixados em prova:
- `provas_ano.py`:211: MESA e RETOMAR do dia 90 ≤ 24.000 bytes. `provas_estrada.py`:491: ≤ 15.500 no recém-nascido. `provas_build.py`:342/618: MESA da criação < 13 KB.
- Crescimento por área: provas_peso:509, provas_pecas:92, provas_magia5:175 (≤ 0,6 KB), provas_atributos:401 (≤ 0,4 KB), provas_nome:349 (≤ 1.000 bytes).
**Sobram 2,4 KB para a expansão TODA.** Cota no contrato: até 300 bytes por área, uma linha quando há algo e nada quando não há, o resto em comando `ver`.
Texto que se explica uma vez só: `explica.py` (`TRECHOS`, `explica.sabe(E,pid,chave)`, `marca.explicado`); `turno.py abre tudo` mostra tudo.
### 8.3 `fecha`:364, na ordem
`caixa.quita` · `evolui.no_fecho` · `porta.em_dia` · recusas (luta aberta, menos de 2 perguntas, relógio parado sem `parado`, `valida`, gancho `recusa_fecha`:377) · RETOMAR (fatos + gancho `retomar`:386) · `explica.aprende` · turno novo · grava · `abre` · git só com `git`.
`responde`:217 chama pelo nome, não por gancho: `cria.respondeu`, `leva_magia.respondeu`, `evolui.manda`, `caixa.manda`. Pergunta do motor com efeito automático pede uma linha ali, ou usa a caixa.
**Segredo:** `SEGREDO`:285 é o conjunto `(verbo, campo)` que `secreto(e)`:297 tira dos fatos. **Campo oculto novo (essência não identificada, plano de reino, desejo da alma) entra ali**, ou o RETOMAR conta ao jogador. Outra saída: o texto do evento com "(segredo do Mestre".
A CLI do turno.py é lista fechada (`abre, pergunta, responde, livre, corrige, nota, fecha`): módulo novo tem o próprio script.

## 9. A ficha e a luta
### 9.1 O caminho
`estado.lutador(E, pid)`:2454 (dict com cópias das peças) → `pessoas.ficha(p)` (pessoas.py:241, função pura do dict) → `luta.nova(lado_a, lado_b, ..)` (luta.py:150) → no fim, `ato.luta_fecha` devolve ao estado.
**O que não sai do `lutador` não existe na luta.** Efeito novo com campo só no item vai de carona (a peça é copiada inteira); campo novo da PESSOA pede uma linha no `lutador`.
A `ficha` chama em ordem: armas, partes, escudo, fontes, magia, povo, `_fx`:388 (os efeitos), lenda, firmeza, árvore, povos, habilidades, evolui, dons, título, classe, única, única de ofício. Gancho: no fim, `if p.get('x'): import x; x.ficha(F, p)`. A condição garante que quem não tem segue com a ficha igual (as provas comparam o registro da luta por hash, em provas.py).
### 9.2 Vaga nova de vestir (anel, cinto, manto, bota)
Sete pontos: `PARTES_VESTE`:108, `TIPOS_ITEM`:109, `USO_DO_TIPO`:110, `COM_ENCANTO`:111; `estado.pecas`:2444 (dict fixo `arma, arma2, escudo, veste, foco, pescoco`); o `equip` do `lutador` (`arma, arma2, escudo, armaduras, foco, amuleto`); `valida`:2684; `ato.uso_diz`; as listas de fontes na `ficha`. `PARTES_VESTE` só é usado por ato.py e estado.py, e `provas_4b`:67 só confere que gazua e chave CONTÊM: a lista pode crescer.

## 10. A virada do dia
`ato.passa(...)` (ato.py:59) anda bloco a bloco; no último: o evento do bloco, depois o evento `virada` (o corpo de cada um + `['relogio',1]`), depois `_mundo_vira(E)`:137: `for mod in estado.modulos('virada'): mod.virada(E)`. **O relógio já está no dia NOVO**: a produção de ontem usa `dia-1` (mercado.virada:548).
Sem personagem, o mundo anda por `regiao.anda(E, dias)` (regiao.py:162), que faz o mesmo. É o caminho das provas de ano.
### 10.1 A ordem (é a de `M.MODULOS`, tabelas_mundo.py:140-172)
mercado, oficio (→ unica_oficio.virada), caca, contrato, magia_mundo (→ unica_gente.virada), maldicao, criaturas, masmorra, dragoes, regiao, gente, missoes, rivais, frentes, caixa, noticias, dons, classe, fio, encomendas, porta, oficina_propria, catalogo, nome_lamina, duelo, desafeto, caminho.
### 10.2 Os ganchos (`estado.modulos(gancho)`, :523)
| Gancho | Assinatura → devolve | Quem o usa hoje |
|---|---|---|
| `virada(E)` | nada; aplica os próprios eventos | os 27 acima |
| `bloco(E,pid,esforco,dorme)` | lista de efeitos do bloco | magia_mundo, maldicao, atributos |
| `casa(E,pid,noites)` | lista de efeitos | magia_mundo |
| `vestiu(E,pid,iid)` / `pode_vestir(E,pid,iid)` | texto / '' ou a recusa | magia_mundo, maldicao / povos |
| `pena_laco` | | magia_mundo |
| `voce(E)`, `mesa(E)`, `so_mestre(E)`, `retomar(E)` | linhas | turno.py |
| `recusa_fecha(E)` | linhas (não vazia = não fecha) | maldicao, masmorra, caixa, evolui |
Registrar: `M.MODULOS += ['reinos']` no fim do bloco de tabelas_mundo.py. **Pôr no FIM**: no meio muda a ordem dos ids de notícia e de caixa dos que vêm depois, e a da MESA.
O teste é `callable(getattr(mod, 'virada', None))`: um `from x import mesa` no módulo novo vira gancho sem querer. O `_MODS` fica em cache: módulo registrado em meio de processo só entra por `estado._MODS.append(m)` (como faz provas_talento.py:368). Módulo que não existe é pulado calado (um nome errado na lista não avisa); módulo que existe e quebra ao importar derruba TODO comando do jogo.
### 10.3 O molde do tick
```python
def virada(E):
    if not vale(E): return                                  # sem o marco, o mundo de antes segue igual
    if E['relogio']['dia'] % M.SEMANA: return               # o longe: semana, não dia
    ef = []
    for k, r in sorted((E['mundo'].get('guerras') or {}).items()): ef += passo(E, k, r)     # ordem fixa, um evento só
    if ef: estado.aplica(E, 'guerra', ef, texto='...')
```
O modelo mais curto e completo é `oficina_propria.py` (69 linhas: comando, virada, mesa, marca).

## 11. A entrada no save
### 11.1 O molde
```python
MARCO = 'entrada/variedade_reinos'
def vale(E): return ((E.get('mundo') or {}).get('oculto') or {}).get(MARCO) is not None
def efeitos_entrada(E):                                     # -> [(tipo, efeitos, texto, lugar ou None)]
    if vale(E): sys.exit('os reinos já estão neste mundo: a entrada não roda duas vezes')
    return [('entrada', [['mundo','oculto',MARCO,'poe',E['relogio']['dia']]], 'os reinos ganham vida (segredo do Mestre)', None), ('mestre', ef, '...', None)]
```
O marco vai no PRIMEIRO evento. Só marco: ceu, duelo, evolui, nome_lamina. Marco + efeitos: porta.py:881-915, bancada, novas, leva_magia, mestres.py:52. Escolha de gente: `estado.sorte_fixa(E, f'x|{chave}')`:226, com `sorted(...)`.
### 11.2 etapa310.py
`FRENTES` (:26, e `+=` até :52) = bancada, porta, leva_magia, nome_lamina, duelo, novas, evolui, ceu, mestres. `das_frentes(E, ap)`:34 pula a que já tem o marco e aplica as outras. `gera.py`:488 chama a mesma função no fim de `Gerador.tudo` (com todos os eventos virando 'gera'): **quem está em FRENTES vale no save e no mundo novo.**
`etapa310.entrada(E)` valida antes e depois, exige a prata igual e **recusa: o marco 310 já está no save**. Então: `etapa_variedade.py` com o próprio MARCO e a própria `FRENTES`, copiando a casca de `entrada`, e uma linha a mais em gera.py:488.
**Mundo novo nasce ligado, e as provas de hoje geram mundo novo.** Frente nova no `gera` põe os sistemas novos dentro de ~40 provas antigas, inclusive as de ano (AN4 a AN7), que são estatísticas. Contrato: durante as ondas, a frente entra na lista só quando a área fecha; e cada área prova os dois: `vale` falso = tudo igual ao de hoje.
### 11.3 gera.py
`self.r = random.Random(f'gera|{semente}')`:42 é UMA corrente: um `self.r.random()` a mais no meio muda todo o mundo dali para a frente. Geração nova usa `estado.sorte_fixa` ou outra `Random(f'reinos|{semente}')`, e roda depois do que existe. Ordem de `tudo`: lugares, ermos, estradas, masmorras, história, mercados, gente, coletores, rivais, magia, habilidades, dons, classes, feras, peças altas, começo, frentes, `valida`.

## 12. O acaso
| Fonte | Chave | Uso |
|---|---|---|
| `estado.sorte(E,chave)`:160 | semente\|dia\|bloco\|chave | o mundo que anda (33 módulos). Mesmo bloco e chave: mesmo resultado |
| `estado.sorte_fixa(E,chave)`:226 | semente\|chave | o que uma coisa É, sempre igual (a entrada, a essência de uma peça) |
| `secrets` | nenhuma | os dados do JOGADOR: teste.py, luta.D, alquimia.d, magia_mundo.d, sombra._dado |
| `random.Random(f'gera\|..')`, `historia\|..`, `feitos\|..` | semente | o nascimento |
| `teste.GERADOR_CEM`, `luta.semente(n)` | prova | reprodutível |
- Chave NOVA não mexe em ninguém. Sorteio a mais DENTRO de uma corrente existente desloca o resto dela.
- `choice`/`sample` sobre tabela: **pôr uma linha na tabela muda o resultado de quem sorteia nela** (ESPECIES, MATERIAS, POVOS, FEITICOS, HABILIDADES, EFEITOS). É mudança do futuro do mundo, não do passado; as provas com semente fixa mudam de número.
- `bichos`/`criaturas` caem em `SystemRandom` se não recebem `sorte`: passar sempre.
- Peça forjada: a sorte sai de `estado.sorte` com a chave da obra; preservar a chave ao trocar a tabela de efeitos.

## 13. O desempenho (medido na cópia, 25/12)
Save de hoje, 27 dias seguidos (o personagem sem comer morreu no Dia 459, o que encerrou a volta; os dias são válidos): **0,13 a 0,17 s por virada** (mínimo 0,03; pior 0,91, a primeira, com importações e a calibração da porta).
| Módulo | s/dia | eventos/dia | | Módulo | s/dia | eventos/dia |
|---|---|---|---|---|---|---|
| porta | 0,075 (picos de 0,2 a 0,9) | 1 | | classe | 0,005 | 1 |
| mercado | 0,015 | 32 | | oficio | 0,003 | 0 |
| rivais | 0,012 | 16 | | nome_lamina | 0,003 | 0 |
| gente | 0,005 | 20 | | os outros | até 0,002 | 10 |

`aplica`: 0,2 ms. `carrega` 0,06 s, `grava` 0,07, `valida` 0,05, `mesa` 0,10 (0,9 na primeira), importar 0,15.
### 13.1 O mundo cinco vezes maior (clonei lugares, gente e itens na memória; 10 dias)
| | hoje | x5 (990 lugares, 1221 pessoas, 6435 itens) |
|---|---|---|
| virada, média | 0,17 s | 0,70 s (0,39 na volta sem personagem vivo) |
| eventos/dia | 93 | 441 |
| eventos.jsonl/dia | 58 KB | 285 KB |
| valida, 1ª vez | 0,37 s | 1,05 s |
| MESA | 21,6 KB | 23,1 KB |
rivais passa a ser o mais caro (0,24), depois porta (0,16), mercado (0,10), gente (0,08). Cresce em linha reta, sem quadrático grave até aqui.
- **O tempo cabe. O disco não:** 21,8 MB hoje; `consumo` 6,4 MB e `producao` 6,2 são mais da metade. A 58 KB/dia, os 100 MB do GitHub chegam em uns 1.350 dias de jogo; a 285 KB/dia, em uns 275. E o `_eventos_desde` relê tudo a cada fecho.
- Teto para o contrato: terras longe em UM evento por semana e por reino, sem mercado por povoado; até **+15 KB/dia** e **+0,1 s/dia** para a expansão toda. `producao`/`consumo` só onde o jogador pode chegar.
- `provas_ano` AN10: um ano em menos de 120 s por semente. A virada nova é paga 364 vezes por semente ali.
### 13.2 Refazer a medida
Pasta: `/tmp/claude-0/s/862519917718/scratchpad/medida_estado/` (some com a sessão): `mede.py DIAS`, `escala.py CLONES`, `replay.py`, `exp.py`. Receita:
```
cp -r motor10/mundo $S/mundo; export MOTOR10_MUNDO=$S/mundo PYTHONDONTWRITEBYTECODE=1
E = estado.carrega(); por dia: E['relogio'] no dia seguinte; cada mod de estado.modulos('virada') com o tempo tomado; somar len(json) de E['_novos']
```
Nunca contra `motor10/mundo`. Script de medida não chama `grava` com a pasta de verdade (a trava é só para nomes `provas*` e `estresse*`: seção 1).

## 14. As provas que fixam listas e números
- `provas_talento.py`:361: todo módulo de `M.MODULOS` que existe no disco tem de estar entre os carregados por `estado.modulos()`.
- `provas_4b.py`:60-72: caminhos == 17, `NOVOS == ['manha']`, espécies entre 12 e 16 (**bicho novo em `TB.ESPECIES` estoura; pôr em tabela à parte ou mudar a faixa de propósito**), traços de bicho 8 a 12, moldes e armadilhas iguais entre tabelas_masmorra e tabelas_mundo.
- `provas_duelo.py`:667-672 e `provas_novas.py`:391-398: comparam a conta exata de `das_frentes` (`{'duelo':1}`, `{}`). **Frente nova em `etapa310.FRENTES` as quebra**: mais uma razão para lista própria.
- `provas_ceu`:315, `provas_porta`:377, `provas_evolui`:281, `provas_feiticos`:720: o módulo e o marco na lista e no mundo nascido.
- `provas_acertos.py` AC7:499: cada `` `x.py palavra` `` escrito no GUIA, LEIA, REGRAS ou em qualquer .py é RODADO, com argumento torto: sem Traceback, sem registro cru na tela, sem recusar-e-mudar o save. :660: os comandos que a MESA oferece.
- `provas_veio.py`:219: as perguntas da criação são 1 a 6. `provas_ano`: as faixas da seção 8.2 e da 13.
- Quem cita número fechado de sorteio com semente muda quando uma tabela cresce: rodar as provas ANTES e guardar a saída, para saber o que já falhava.

## 15. As armadilhas, juntas
1. Referência velha depois de `aplica` (3). 2. `'eu'` fixo no código. 3. `None` de `aplica` não é erro. 4. `marca.a.b` cria a chave `"a.b"`.
5. Campo de lugar, de item no nascer e do `oculto` passam sem conferência; estoque aceita bem fantasma.
6. Prata: `mercado.prata_do_mundo(E)` (mercado.py:165: só `moedas` da gente + `estoque.prata` dos lugares) é constante fora de gera/mestre (AN2 confere todo dia). Tributo, espólio, resgate e leilão MOVEM prata: cada saída com a sua entrada no mesmo evento. Estado novo que guarda prata (o cofre de um reino) tem de entrar nessa conta.
7. Caches de módulo: `estado._MODS`, `estado._PAGINAS`, `regiao._CACHE` (o grafo, refeito quando mudam ponta/longe/fechada), `porta._MEDIDA`, `oficio._MEMO`, `evolui._GF`, `veio._FEITOS`, `tabelas_unicas._NL/_TRIO`, `classe._VIDA`. Tabela mudada depois do primeiro uso não é vista. O que depende do save e vai ao catálogo global segue o molde `registra(E)` (tira o de outro mundo, põe o deste), chamado em `carrega`.
8. Tabela copiada: `T.FEITICOS` e `TM.FEITICOS` são duas; `magia.ORDEM_ROBO`/`DANO_ROBO` são tuplas trocadas por `setattr`: quem fez `from magia import ORDEM_ROBO` fica com a velha.
9. O `teste.rola` grava em `E['turno']['dados']` e em `E['_uso']`: rolar em prova ou numa conta de previsão suja o estado.
10. `estado.presente(E,pid,'fazer x')`:415 é a porta de todo ato na vila; `sem_luta`:396, `fora`:268 e `viajante` cuidam do resto. Comando novo começa por ela.
11. `sys.exit` dentro de `virada` mata o ato no meio, depois de o relógio andar na memória, e nada é gravado: o jogador fica preso no dia. **Virada nunca recusa: confere antes e pula.**

## 16. A RECEITA: um módulo novo, do zero ao save
1. **Tabelas** em `tabelas_X.py`, só dados. **Código** em `X.py`: `import estado, tabelas_mundo as M, tabelas_X as X`. Import de outro módulo do jogo, dentro da função (há ciclos).
2. **Campo.** Decidir por 4.2. `marca.X` / `oculto`: nada a abrir. Lugar: a forma em `_lugar_erro`:549. Item: no `nasce`; se muda, ramo perto de :1066 + `_ITEM_LEVE`:2231. Pessoa: 4.1. Mundo: `SECOES_MUNDO`:188 + forma em `_mundo_forma`:1189.
3. **Tipo de evento**: a palavra em `M.EVENTOS += [...]`; se é do mundo sozinho, em `MUNDO_SOZINHO`; se dá XP/habilidade/laço, na lista do 2.2.
4. **Verbo** (só se nenhum dos nove serve): `if v == 'guerra': return __import__('reinos').verbo(E, ef)` antes de :1104; a linha em `_toca`:2234; a palavra na frase do erro. Verbo só mexe em `E` que recebeu (o ensaio) e devolve texto ou None.
5. **valida**: `P += X.valida(E)` antes do `return` do `valida`.
6. **Tick**: `virada(E)` com `vale(E)` na frente (10.3). `M.MODULOS += ['X']` no fim.
7. **MESA**: `mesa(E)` / `voce(E)` / `so_mestre(E)`; até 300 bytes; `[]` quando não há o que dizer. Segredo em `turno.SEGREDO`:285.
8. **Notícia**: `noticias.nova(E, onde, texto, peso, tags, ja=ef)` (noticias.py:32) devolve os efeitos: juntar ao próprio evento. Ou `noticias.da(...)`:60, num evento à parte.
9. **Pergunta ao jogador**: `caixa.nova(E, de, pede, prazo, opcoes, efeitos, padrao, motivo)` (caixa.py:22), com `efeitos` por letra. Até 7 abertos (`CAIXA_MAX`): o oitavo VENCE à força o mais antigo.
10. **Luta**: campo no `lutador`:2454 e `X.ficha(F,p)` condicional no fim da `ficha`.
11. **Comando**: `main()` com `sys.argv`; `estado.presente`; calcula, `ato.passa(...)` se gasta tempo, `aplica`, `estado.grava(E)` uma vez no fim, imprime o resultado e `ato.ultima_linha(E, eu)`. Argumento torto: `sys.exit('frase')`, nunca Traceback. Sem argumento: `print(__doc__)`.
12. **Entrada**: `MARCO`, `vale`, `efeitos_entrada` (11.1); o nome na `FRENTES` de `etapa_variedade.py`.
13. **Provas** `provas_X.py`: `os.environ['MOTOR10_MUNDO']` numa pasta temporária (molde: `rascunho()` de provas_pecas.py:28). Sempre: sem o marco, 30 dias iguais aos de hoje; com o marco, `valida` vazio e prata igual; a entrada duas vezes recusa; o tamanho da MESA; o tempo da virada. Chamar no `provas_mundo.py`.
14. **Livros**: capítulo no REGRAS.md, linhas no GUIA_MUNDO.md e no LEIA.md. Cada comando citado será rodado pela AC7.
15. **Onda final**: na cópia do save: entrada, `valida`, replay (7.2), retrato de Ferroem, 60 dias de virada, medida. Só depois no save de verdade, pela mão do Mestre.

## 17. Os ganchos, numa tabela
| Onde | Entra | Sai | Linhas |
|---|---|---|---|
| tabelas_mundo.py depois de :172 `MODULOS` | nome do módulo | todos os ganchos por nome | 1 |
| tabelas_mundo.py:119/133 `EVENTOS`, `MUNDO_SOZINHO` | palavra | tipo aceito, fora dos fatos | 1-2 |
| tabelas_mundo.py:186/188 `POVOADOS`, `SECOES_MUNDO` | tipo de lugar, seção | aceitos | 1 |
| estado.py:119 `carrega` | `X.registra(E)` | catálogo com o que o mundo inventou | 1 |
| estado.py:549 `_lugar_erro` | (E, raiz, sub, val) | texto ou None | 2 |
| estado.py:754 e antes de :868 | tupla `PESSOA_X`, `X.verbo(...)` | campo de pessoa | 3 |
| estado.py:993-1101 + :2231 | campo de item | mutável e barato | 2-4 |
| estado.py:1104 + :2234 | verbo | texto ou None; o que copia | 2 |
| estado.py:1189 `_mundo_forma` | (E, sec, rid, r) | texto ou None | 1-3 |
| estado.py:2454 `lutador` (fim) | d, E, pid | campo na luta | 1 |
| estado.py antes de :2774 `valida` | E | lista de frases | 1 |
| pessoas.py:241 `ficha` (fim) | F, p | F mudada, se houver o campo | 1 |
| turno.py:285 `SEGREDO` | (verbo, campo) | fora do RETOMAR | 1 |
| turno.py:217 `responde` | letra escolhida | efeito automático | 1-2 |
| gera.py:488 | `etapa_variedade.das_frentes(...)` | o mundo novo nasce com tudo | 1 |
| provas_mundo.py | o banco | roda junto | 1 |

**Arquivo de disputa:** estado.py, tabelas_mundo.py, turno.py e gera.py são tocados por todas as áreas. Convém que uma só mão (a do alicerce) ponha de uma vez as palavras, seções, tuplas e chamadas acima, com módulos-esqueleto, e que as áreas escrevam só nos arquivos delas.
