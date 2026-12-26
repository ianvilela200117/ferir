# MAPA 08: GENTE, CENAS, MISSÕES, OFICINA E LEGADO (áreas 14, 15 e 16 do DESENHO)

Lido em `motor10/` no save do Dia 432 (só leitura; nenhuma prova rodada). Linhas: `arquivo.py:N`, as do código de hoje. Se a linha mudou, procure pelo nome da função.
Os exemplos são registros reais, encurtados; os do fio têm nomes trocados (é segredo do Mestre).

## 1. A PORTA ÚNICA (o que todo módulo novo tem de obedecer)

- Estado `E = {relogio, lugares, gente, itens, turno, mundo, _novos}`. Ler: `estado.carrega()`. Gravar: `estado.grava(E)` (estado.py:130).
- `estado.aplica(E, tipo, efeitos, onde=None, quem=(), texto='')` (estado.py:2293). Ensaia numa cópia (`_ensaio`, 2256); um efeito ruim = `SystemExit` e nada muda;
  evento que não muda nada devolve `None`. `tipo` tem de estar em `tabelas_mundo.EVENTOS` (119). Com luta aberta só entram `luta` e `mestre` (`M.NA_LUTA`).
- **Referência velha:** depois de `aplica`, `E['gente'][k]` tocado é outro objeto. Um `p = E['gente'][k]` de antes fica com o valor antigo. Reler depois de cada `aplica`.
- Dado: `estado.sorte(E, chave)` (160: semente, dia, bloco, chave) e `estado.sorte_fixa(E, chave)` (226: uma vez na vida do mundo). **Rolagem nova = chave nova**
  (`'alma|pid'`); nunca um `r.choice` a mais no meio de um fluxo que já existe: tudo o que vem depois dele muda.
- Marco da frente: `mundo.oculto['entrada/NOME'] = dia`. `vale(E)` lê o marco; sem ele o módulo cala (o save velho fica igual, e as provas conferem isso).
- A entrada no save: `efeitos_entrada(E)` devolve `[(tipo, efeitos, texto, lugar)]`, com o marco no primeiro evento. O nome entra em `etapa310.FRENTES` (etapa310.py:26-52);
  quem roda é `etapa310.das_frentes` (pula a frente cujo marco já existe) e o mundo novo chama a mesma (gera.py:488). `MARCO = 'entrada/x'` no módulo.
- `tabelas_mundo.MODULOS` (140, com `append` por frente até 172): a ordem da lista é a ordem da virada **e** a dos blocos da MESA. Ganchos por nome de função, achados por
  `estado.modulos(gancho)` (523, com cache `_MODS`): `virada, bloco, casa, vestiu, pode_vestir, voce, mesa, so_mestre, retomar, recusa_fecha`.
- `importlib` só perdoa a falta do próprio módulo: um `import` errado dentro dele derruba a MESA.

### O que o gravador aceita (onde um campo novo seria recusado)
| Lugar | Linha | O que recusa | O jeito de passar |
|---|---|---|---|
| pessoa ao nascer | estado.py:754 (`_nasce_pessoa`, 736) | campo fora da lista (`a pessoa não tem o campo "X"`) | pôr dentro de `marca` (livre) |
| verbo na pessoa | estado.py:805-868 (`_um`; o erro final em 868) | raiz desconhecida | `['pessoa', PID, 'marca.X', 'poe'\|'soma', v]`: livre (844), menos `unicas`, `caca`, `masmorra`, `viagem`, `uso`, `postos` |
| campos da região | 1108-1165: `PESSOA_REGIAO`, `NASCE_REGIAO`, `REGIAO_EVENTOS`, `_regiao_erro` 1125, `_pessoa_regiao` 1145 | forma; e o evento certo (`casa, pais, papel, rival`: só `gera`/`mestre`; `herdeiro`: `herdeiro`/`mestre`/`heranca`) | campo formal novo pede mexer nos cinco e no `_valida_regiao` 2777: **evitar** |
| memória | `_memoria_ok` 1120 | `peso` fora de −5..5, `o_que` vazio | chave a mais (`x: ...`) **passa** |
| laço | 1147 | tipo fora de `M.LACOS` | estender a lista em tabelas_mundo.py:198 |
| missão | `_mundo_forma` 1189 | `tipo` fora de `MISSAO_TIPOS`, `estado` fora de `MISSAO_ESTADOS`; `onde` inexistente | chaves a mais **passam** (só `briga`/`troca` vão a `porta.torta`) |
| caixa | 1189 | menos de 2 opções, letra de 2 caracteres, `padrao` fora delas, `fim` fora delas | chaves a mais passam |
| notícia, frente | 1189 | dia/onde/texto; tipo em `FRENTE_TIPOS`, 6 `passos` de texto | chaves a mais passam |
| seção nova do mundo | `_mundo` 1244; `M.SECOES_MUNDO` tabelas_mundo.py:188 (lista fechada) | seção desconhecida | `mundo.oculto` é **livre**: `['mundo','oculto','x/ID','poe',v]` |
| nascer gente | dentro de `aplica` | fora de `gera`/`mestre` | evento `mestre` (ou `entrada` com `marca.fio_de` e sem moedas) |
| crônica, casas, reinos | dentro de `aplica` | fora de `gera`/`mestre` (a `entrada` junta crônica) | idem |
| item | 1102 | verbo fora da lista | `historia junta`, `nome poe`, `legado poe`; o que é novo vai em `mundo.oculto.lamina.IID` (§6) |

**Regra prática: na pessoa, `marca.X`; no mundo, `mundo.oculto['x/...']`. Assim o `estado.py` não precisa de linha nenhuma.**
Chaves de `marca` já tomadas (não reusar): `desejo` (dons, a Fome de Crescer), `segredos`, `missoes`, `plano`, `contrato`, `titulo`, `orgulho`, `laco`, `aviso`, `corte`, `surdo`, `nao`,
`manso`, `fio`, `fio_de`, `fala_cena`, `duelo*`, `desafeto`, `porta`, `encomendas`, `u_*`, `oficina_*`, `prep_*`, `licao_casa`, `ensina`, `ensino_aceito`, `cena`, `casou_de`, `abates`.

## 2. OS FORMATOS (literais)

**Pessoa** (`gente.json`, 245, das quais 215 vivas; com memória 236, laço 105, afeto 49, casa 158, alcunha 12, vício de ofício 95, `querer` só 4):
```
"constanca": {"nome":"Constança","lugar":"varzea_brava","nivel":18,"grau_oficio":..,"atributos":{12},"maestria":{"fé":2,"cura":2},"treino":{},"moedas":78,"corpo":{},"pv":..,
 "feridas":[],"estado":"vivo","marca":{},"carga":{},"talento":..,"feiticos":[],"tradicao":"fé","voto":{},"idade":32,"sobre":"benze gente, casa e bicho, e trata ferida",
 "papel":"benzedeira","classe":{..},"habilidades":{},"memoria":[..],"lacos":{..},"afeto":{..},"casa":"c_..","pais":["pid"],"fama":0,"alcunhas":[..],"vicios":[..]}
```
- **memória** `{"dia":329,"de":"eu_3","o_que":"me achou no mato","peso":4}`; máximo 12: sai a de menor |peso|, a mais velha entre iguais (1160). Gravar por
  `gente.lembra(E, pid, de, o_que, peso, ajudou=False)` (gente.py:31): devolve efeitos (memória + afeto). A soma (±10) é `gente.opiniao(E, pid, sobre)` (126) → `(v, [motivos])`.
- **laço** `lacos: {"eu_3":"filho"}` (um só por par, um lado de cada vez: gravar os dois). Tipos (198): pai, mãe, filho, irmão, cônjuge, parente, aprendiz, mestre, jurado, amigo, rival, inimigo.
- **afeto** `{"eu_3":{"a":54,"r":0,"da":310,"pago":..,"presente":..}}`, 0 a 100; `gente.degrau(E, pid, de)` (65): inimigo r≥60; amigo do peito a≥70; amigo a≥40; mágoa r≥30.
- **querer** `{"o_que":"...","alvo":..,"ate":..}`: só `o_que` é obrigatório. É o de 4 pessoas e o de quem o Mestre põe; o querer da SEMANA não é gravado (§3).
- **companheiro**: `gente.ganancia(E, k)` (102): `sorte_fixa('ganancia|k')` → `('prata'|'fama'|'peça'|'vingança'|'casa', preço)`: já é meia "vontade própria".
- **alcunha** `{"nome":"o Sangue de X","boa":true,"dia":379,"tipo":"fio","onde":"varzea_da_nevoa","oficio":"forja"?}`; até 3; nasce por `dons.alcunha` (dons.py:318).
- **vício de ofício** `vicios: ["olho_fogo"]` (dons.vicio_novo 462, vicio 478). Não é vício de caráter.

**Caixa** (`mundo.caixa.cxNNNN`, até 7 abertos):
```
{"de":"taskar","pede":"uma espada de categoria Raro ou melhor, em 42 dias, por 972 de prata","prazo":435,"opcoes":{"a":"aceita a encomenda","b":"diz não, sem ofender"},
 "efeitos":{"a":[["pessoa","eu_3","marca.u_obra","poe",{"L":[..]}]],"b":[]},"padrao":"b","motivo":"escreve de Vale do Corvo: ouviu que ...","desde":428,"fim":"a"}
```
`caixa.nova(E, de, pede, prazo, opcoes, efeitos, padrao, motivo='', tipo='caixa', mais=())` (caixa.py:22) → id ou `None`. **Caixa cheia: o pedido mais velho vence à força, pelo padrão dele.
Não há conferência de pedido igual.** Os efeitos ficam gravados com o valor do dia em que nasceram: um `poe` de `marca.X` inteira apaga o que mudou no meio.

**Missão do quadro e de perto** (`mundo.missoes.mNNNN`):
```
{"de":"dulce","onde":"coval_do_vento","tipo":"caça","alvo":"surucucu","n":1,"cat":1,"paga":36,"prazo":442,"frente":null,"estado":"aberta","quem":null,"desde":431,"ermo":"souto_das_aguas",
 "perto":true,"para":"eu_3","porque":"fez ninho na trilha da água","briga":[0.99,0.01]}
{.. "tipo":"entrega","leva":true,"com":"jorano","alvo":"uma carta lacrada","porque":"Jorano escreveu, e não quer que passe pela taverna","ev0":36207,"estado":"cumprida","quem":"eu_3"}
```
Tipos (195): caça, entrega, limpar, matar, escolta, investigar. Estados (196): aberta, tomada, cumprida, falhou, venceu (46 das 64 do save venceram sem ninguém).

**Pedido de confiança** (a "missão oculta" da classe; mora na pessoa do jogador, não em `mundo.missoes`):
`marca.missoes = {"constanca":{"tipo":"segredo","prazo":91,"dureza":2,"paga":25,"segredo":false,"n":4,"cat":1,"sorte":0.4,"alvo":"vale_do_corvo","dia":349,"ate":440,"abates0":0}, ...}`; os já dados: `mundo.oculto.missoes_fechadas = [pid]`.

**Encomenda com história** (encomendas.py): `marca.encomendas = {"L":[reg],"prox":dia,"quem":[12 pids],"fim":["Dia N: Título. O que houve"],"soube":dia,"ult":pid}`,
`reg = {"id":"h419","mod":"filho","de":pid,"lugar":lid,"pede":{"tipo","cat","familia"|"material","cobre"}|{"bem","n"},"prata":n,"ate":dia,"fase":"pedida|aberta|entregue|sem","alvo":pid,"frente":fid,"fiado":true,"item":iid,"cat":n,"depois":dia}`.
**Encomenda por carta** (unica_gente): `marca.u_obra = {"L":[{"id":"e1","lugar":lid,"de":pid,"tipo":"arma","familia":"espada","cat":2,"cobre":null,"prata":972,"ate":470,"falha":-2,"fama":0}]}`; `_encomenda` 2064, `entrega` 2085, `_v_obra` 2101.

**Quem bate à porta**: `marca.porta = {"desde","prox","criou","fio":"cx0001","L":[pedido],"ult","quem":[8],"mods":[6],"mortos":[24],"fim":[5 frases],"pagos","voltas"}`;
pedido: `{"id":"b430","xid":"cx..","mod":"..","de":pid,"alvo":..,"onde":lid,"desde","ate","fase":"pedida|aberta|guarda|luta|achou|cobrou|sem","ev0","contra","paga","troca","fato"}`. 12 moldes: `tabelas_porta.BATE` (154).

**Fio** (`mundo.oculto['fio/PID']`):
```
{"pid":"eu_9","dia":310,"tipo":"mestre","berco":"forja","antepassado":{"nome":"Fulana","diz":"a mestra Fulana","ano":1049,"onde":"lugar_a","peca":"o Martelo X","cat":5},
 "heranca":{"tipo":"peça","nome":"O Martelo X","item":"i0000"},"erro":{"k":"aprendiz","diz":".."},"inimigos":["pid_a"],"titulos":[..],"ativo":0,"frente":"f19","raiz":null,
 "camadas":[{"k":"lembra","quem":pid,"onde":lid},{"k":"investiga","onde":lid,"contra":24},{"k":"feito","cat":2,"seq0":1186},{"k":"lugar","contra":22},{"k":"heranca"}],
 "abertas":4,"dias":[310,338,363,379],"perdido":null,"tomada":null,"desfeito":null,"fim":null}
```
Herança: peça, bigorna, túmulo, selo. Erro (tabelas_fio.py:32): aprendiz, pacto, divida, guerra, prende, traicao. Cinco camadas (`fio.confere` 289 abre; a paga de cada uma em `abre_ef` 236).
**É o molde pronto para "arcos em camadas"**: frente ligada (`mundo.frentes.f19 = {.., "tipo":"fio","passo":1,"passos":[6],"fio":"eu_9","barra":"dono"}`), camadas que só abrem com ato.

**Notícia** (`mundo.noticias.nNNNNN`): `{"dia":432,"onde":"varzea_da_nevoa","texto":"..","peso":1,"tags":["missão"],"chegou":{"varzea_da_nevoa":[432,0]},"janela":false,"alcunha":{..}?}`.
**Crônica**: `{"ano":490,"texto":"Martim funda a casa dos ...","onde":lid,"tags":["casa","c_x"]}`.
**A peça no mundo** (`mundo.oculto.lamina.IID`): `{"dia","onde","como":"comprada|dada|tomada","quem":pid,"contra":[fera,n],"antes","depois","pagou","n":3,"feitos":[{"dia","onde","quem","txt","que"}] (5),"bando","some":{..},"perdeu":{..},"caiu":{"dia","onde","quem","txt"},"viram","crime","perg","visto"}`.
**Peça**: `{"tipo":"arma","cat":2,"nome":"maça Rara","dur":[30,30],"efeitos":[],"historia":["Dia 419: X forjou em ..","Dia 422: X vendeu à loja de Y, por 419 de prata","Dia 428: Z comprou em Y, por 1080 de prata","Dia 431: Z matou a sós um javali .."],"dono":pid,"onde":null,"familia":"maça","feito_por":"eu_3","sinete":"eu_3"?,"id":"i1274","uso":"arma"}`.
**Desafeto** (`marca.desafeto` de quem fugiu): `{de,dia,ferida:[parte,funda],medo,licao,arma,armadura,linha,estrada,volta,voltas,solto,cadeia,fim}` (até 3 vivos). **Contrato**: `{de,ate,oficina?:{lid,ermo,bem,restam},volta?}`.
**Duelo**: `marca.duelo = {prox,seguidas,quem,lugares,conta,fim[3]}` e `marca.duelo_marcado = {com,de,lugar,ate,aposta}`. **Oficina**: `marca.oficina_obra = {lid,feitos}`, `marca.oficina_propria = LID`, `marca.oficina_paga = DIA`.

## 3. A ORDEM DAS CHAMADAS

1. O dia vira: `ato.py:138` → `virada(E)` de cada módulo, na ordem de MODULOS. Desta área: ... contrato, ..., regiao, **gente**, **missoes**, rivais, **frentes**, **caixa**, **noticias**, viagem, diretor, cria, dons, classe, **fio**, peso, bancada, **encomendas**, cozinha, **porta** (com batida), **oficina_propria**, catalogo, evolui, **nome_lamina**, **duelo**, **desafeto**, caminho...
2. `gente.virada` (152): todo dia o luto; em `(dia − 1) % 7 == 0`: `_semana_peso` (356) e, para cada nomeado vivo: inimigo age (428), amigo do peito ajuda (456), senão o querer da semana: `estado.sorte(E,'querer|pid').choices(R.QUERER[papel])` → `_q_NOME(E, pid, p, rs)` (182-353), com o `SystemExit` engolido.
   19 quereres: estuda, tira, curte, treina, conta, imposto, pede_materia, caca, lucra, forja, corte, patrulha, recompensa, contra_frente, serve, colhe, escolta, furta, limpar.
3. O jogador responde: `turno.py responde` → `caixa.responde` (49) → `_aplica_opcao` (43; o pedido da porta vai antes a `porta.dela` 258). Fechar com pedido vencido é recusado por `caixa.recusa_fecha` (149).
4. A MESA: `turno.mesa` (141): título e céu → `## Você` (`_voce` + ganchos `voce`) → `## Aqui` (`_aqui` 79: quem está aqui, até 16 por `gente.apresenta`; + ganchos `mesa`) → `## Perguntas abertas` → `## SÓ O MESTRE` (rolagens ocultas, `turno.notas`, ganchos `so_mestre`, o chão, `valida`).
5. O fecho: `turno.fecha` (364) separa os fatos: `secreto(e)` (297) só esconde evento `gera`/`mestre` com `(segredo do Mestre` no texto ou efeito em `SEGREDO` (285). O resto vira fato do RETOMAR e da HISTÓRIA.
   Nota só do Mestre: `E['turno'].setdefault('notas', []).append('(só o Mestre) ...')`.

## 4. CONSTANÇA E EULÁLIA: POR QUE O MESMO PEDIDO, COM AS MESMAS PALAVRAS

A causa não está na caixa: está em `classe.py` + `tabelas_classes.py`.
1. `tabelas_classes.missao_de(semente, pid, papel)` (945) sorteia o TIPO de `MISSAO_DO_PAPEL.get(papel, MISSAO_PADRAO)` (584; o padrão em 588). Ferreiro: `(entrega, visita, segredo)`. **Benzedeira não está na tabela**: cai no padrão `(recado, visita, segredo)`. As duas tiraram `segredo` (1 em 3 cada).
2. `classe._missoes_abrem` (1055) abre um pedido por passada, até 3 (`MISSAO_ABERTAS`, 577), a quem lembra do jogador, tem opinião ≥4 e está no lugar. Na linha **1072** (`m = _pedido(E, q, pid) ...; ms[q] = m`) **ninguém compara com os que já estão abertos em `ms`**.
3. `classe._missao_frase` (1046; dicionário em 1048-1049) tem **uma frase fixa por tipo**. `'segredo'` → "guardar um segredo que lhe confia e trazê-lo de volta na hora certa". O `alvo` sorteado (diferente nas duas) nem aparece em `recado`, `segredo`, `vinganca`.
4. O segredo não tem conteúdo: nada diz qual é, de quem, nem o que muda ao guardá-lo ou contá-lo. Só o Mestre o dá por cumprido (`ve='mestre'`), e o prazo de 91 dias deixa os dois na tela por meses (`voce` 1202, 1235, 1281).

**O conserto (3 linhas em classe.py):**
- 1072: `m = _pedido(E, q, pid); m = __import__('X').pedido_proprio(E, q, pid, m, ms)`: se o tipo já está em `ms` sem `feito` (ou a frase é a mesma), troca pelo próximo tipo do papel, em ordem fixa; põe `m['v']` (a variante) e `m['sobre']` (o assunto, tirado da alma de `q`).
- 1048: `t = __import__('X').frase(E, q, m) or {...}[m['tipo']]`. Sem `m['v']`, a frase de hoje.
- `missao_cumpre` 1087: antes do `aplica`, `ef += __import__('X').fim(E, q, m, como)`: guardou, contou, usou.
- `missao_de` fica **pura e igual** (o `so_mestre`, 1220, a usa para "perto de abrir"; a prova confere o sorteio). `provas_classes.py:468, 476` chamam `_missao_frase` com dicionários curtos (`dict(tipo='visita',alvo='mata',ate=9,paga=25,n=2)`): ler tudo o que é novo com `.get`.
- Para os dois já abertos no save: `efeitos_entrada` regrava `marca.missoes` com `v`/`sobre` em cada um (o `tipo` e o prazo ficam).
- Trancar também na caixa: `caixa.nova` (22), logo depois do `com_medo`: `if any(x['de'] == de and x['pede'] == pede for _, x in abertos(E)): return None`. **Cuidado:** quem chama precisa aceitar `None` (a caixa já devolve `None` hoje, com o ameaçado), e o que ia em `mais=` não entra.
- O molde de "não repetir" que já existe e se copia: `porta._pq(E, pqs, rs)` (629): o porquê ainda não usado; senão, o usado há mais tempo. E `batida.bate` (376), que foge dos últimos 4 `mods`.

## 5. AS NOTÍCIAS QUE REPETEM

94 notícias vivas no save: 40 "história", 17 rival, 9 frente, 8 missão, 8 porta, 4 encomenda.
| Fonte | Linha | Por que repete |
|---|---|---|
| "X conta da história: no ano N, ..." | gente.py:309-315 `_q_conta` | 30% por semana por ancião, escriba e bardo; `rs.choice(C)` na crônica inteira, sem lembrar o que já se contou. A MESA só mostra uma (`hist[1:]` sai, noticias.py:104) |
| "X matou a sós um Y em L, com a W de Z na mão" (13 ou mais) | nome_lamina.py:345 `fera` (~362) + `leva` 89 | um molde só, a cada 28 dias por portador |
| "X cumpriu a missão de L: matar # ..." | missoes.py:185 | o texto da missão colado |
| rivais (venceu, desceu, missão) | rivais.py:476-481; viagem.py:407 | um molde por desfecho |
| frentes | frentes.py:145-151 | o passo é próprio de cada frente; o verbo repete |

- `noticias.nova(E, onde, texto, peso=1, tags=(), janela=False, ja=(), quem=None, alcunha=None)` (32) é por onde todas passam. **Duas notícias no mesmo evento: passar `ja=ef`**, senão têm o mesmo número e uma apaga a outra.
- Gancho central de menor risco: `noticias.diz(E, n, saltos)` (87), só na TELA: `t = __import__('X').versao(E, n, saltos) or n['texto']`. O gravado fica igual e nada que lê o texto quebra. As versões por lugar e por saltos (o exagero, o nome errado, a culpa trocada) cabem aqui, por hash de `nid|lugar` (sem `sorte`).
  Precisa saber QUEM/O QUÊ: guardar em `nova` a chave a mais `reg['f'] = {'m':'fera','quem':pid,'o_que':..,'peca':iid}` (o gravador aceita).
- Mudar o texto GRAVADO tem leitores: `diretor.dois_fatos` (48: procura o nome do jogador), `provas_nome` (procura "cumpriu a missão", `leva()` começa em ", com a" e termina em " na mão"), `_linhas` do nome na lâmina, `provas_regiao` (frases exatas).
- `_q_conta`: guardar em `mundo.oculto['contos'] = [índices]` os 60 últimos e escolher entre os outros. Só mexe na escolha desta função: o `rs` acaba ali.
- Alcance: 1 estrada aberta por dia (`virada` 67); com 4 saltos ou mais, "dizem que" (`BOATO_SALTO`); some aos 90 dias; a MESA mostra 6, dos últimos 7 dias.

## 6. COMO A PEÇA VENDIDA VOLTA (nome_lamina.py)

Venda: `mercado.vender_peca(E, pid, iid, quebra=False)` (487) → "Dia N: X vendeu à loja de L, por V de prata" → `nome_lamina.vendida` (829, mercado.py:528). Depois, na `virada` (207):
- Todo dia: `_boato` 753 (o que se conta), `_nucleos`, `_nega`, `_caidas` (morreu quem a levava).
- Por semana, **nesta ordem**: `_usa`, `_compra` 237 (`lamina|compra`: 1/3 por loja, até 2 por semana; 1 em 6 cai em mão ruim → `_some` 483 → bando), `_bandos` 552 (o crime com a peça; a guarda pergunta pela caixa: conta ou nega), `_ladrao` 590, `_carta` 398 (a cada 28 dias alguém escreve pedindo peça → caixa).
- O feito: `feito(E, ids, que, onde, txt)` (322; `que`: missao, masmorra, chefe, ronda, fera), chamado de rivais.py:446 e 482, missoes.py:191 e, pela `ronda` (536), gente.py:285. Grava em `lamina.IID.feitos`, na história da peça, +1 de fama e 5 de experiência por semana.
- Presente: `da` 282 (gente.dar). Na estrada: `no_encontro`, `arma_bando`, `toma` (viagem.py:139, 156, 257, 340, 405). MESA: `mesa` 908 (até 3 linhas, 1000 bytes). Livro: `livro` 928.

**Ganchos para histórias novas** (o cavaleiro salvo, a herança de alguém, a peça quebrada que volta, a do assassino):
- 1 linha no fim da `virada`, depois de `_carta(E)`: `__import__('X').da_peca(E)`, com fluxo próprio (`peca|IID|dia`), que lê `obras(E)` (54) e `_rec(E, iid)`.
- 1 linha no fim de `feito`, depois do `aplica`: reagir a um feito forte (2º chefe morto com a mesma peça → visita, carta, criança com o nome dele).
- 1 linha em `_caidas`: a peça do morto (a viúva a traz; o filho a quer).
- Campo novo em `lamina.IID` é livre, mas `da` limpa `contra/antes/depois/pagou` e o retorno do bando limpa `_DO_BANDO`: não usar esses nomes.
- **`item.historia` é dado, não enfeite**: `unica_gente.ja_vendida` (2082) procura `' vendeu à loja '`, `' comprou '`, `' levou fiado da loja '`, `' entregou a encomenda '`, `' arrematada por '`; o nome na lâmina lê `startswith("Dia N: ")` e `' ficou com o corpo de '`. Linha nova: começar em `Dia N: ` e não usar essas frases, salvo se for venda.
- A encomenda com história já tem desfecho no mundo (`encomendas.desfecho` 248: vingança, patrulha, filho, doente, luto, furto, nome), rolado dias depois da entrega: é o lugar para a "consequência" ganhar capítulo 2 (`_fecha` 239: `ef` recebe o que for).

## 7. MARCA, OFICINA, APRENDIZ, ESCOLA, HERANÇA: O QUE JÁ HÁ

| Tema | Já há | Falta |
|---|---|---|
| Marca | `it['sinete']` (oficio.py:1151, só com o efeito do sinete); `noticias.sinete` 49; o nome na lâmina; fama; alcunha boa de ofício paga mais na loja (`dons.loja_paga` 387); `marca.orgulho {pecas,cats,primas,total}` (`nome_lamina.orgulho` 794) | a fama da MARCA à parte da pessoa, por lugar; **imitador e falsificação: nada no código** |
| Oficina | `oficina_propria.ergue` 19: 300 de prata, 18 blocos, 5 por semana, perde-se aos 28 dias de atraso; uma só; **não tem nível**: vale para o coletor (contrato.py:212, 247, 295) e para uma única (unica_oficio.py:175-180) | níveis, melhorias, loja própria, gente trabalhando. O nível da oficina do LUGAR é outro: `lugar.oficina` 0 a 4 (`oficio.poe_oficina`) |
| Preparos | `tabelas_oficio.PREPAROS` (29): pessoa: `prep_receita`, `prep_ajudante`; lugar: `preparo.fogo`, `preparo.bigorna` (também alquimia 81 e encanto 100 de tabelas_magia_mundo) | a melhoria da oficina deve dar ESTES preparos: assim a conta da obra não muda |
| Coletor | contrato.py: `da_oficina` 198, `coletor` 209, guarda `marca.oficina_guarda {bem:n}` 287 | |
| Aprendiz | laço `aprendiz`/`mestre`, papel `aprendiz` (22 pessoas), ajudante no preparo, companheiro (`TL.COMPANHEIRO`), pode herdar; o grau dele dá experiência ao mestre (nivel.py ~160); o erro "aprendiz" do fio (verbo em fio.py:343) | sonho próprio, lição, obra dele, a traição ou a superação |
| Escola | **nada**. Só a lição de magia (ensino.py: `marca.licao_casa`, `ensina`, `ensino_aceito`) | tudo |
| Herança | `cria.herdeiro` 525 (laço em `M.HERDA_LACOS`), `cria.herda` 549: peças que o matador não levou, a memória dos outros pela metade ("é do sangue de X"), a casa, o nêmesis | **não herda**: afeto, `marca` (oficina, guarda, porta, encomendas, orgulho), fama, alcunha, fio |
| Dinheiro | erguer oficina, festa de casamento (`gente.pede` 549), leilão (rivais.py:606), torneio 578 | obra pública, loja, escola, dívida comprada. **A prata não some**: sai da bolsa e entra em `['estoque', lid, 'prata', 'soma', n]` |

**Ganchos:**
- Nível da oficina: chave nova `marca.oficina_x = {"nivel":1,"tem":["forja_dupla"],"gente":[pid]}`; linha em `oficina_propria.mesa` (51) antes do `return` final; em `virada` (40), o custo por nível no lugar de `SEMANA` (só se `oficina_x` existir). Ao perder a oficina (`PERDE`), limpar também `oficina_x`.
- Herança da oficina: em `cria.herda`, antes do `aplica('heranca', ...)` (574), `ef += __import__('X').herda_ef(E, eu, h)`: passar `oficina_propria`, `oficina_paga`, `oficina_x`, `oficina_guarda` e uma parte da fama. O herdeiro tem de estar vivo, e o evento não pode deixar dois jogadores.
- Imitador: pessoa com ofício e rancor (ou o fio) → item com `feito_por` = ele e `mundo.oculto['falsa/IID'] = {de, imita, dia}`; a notícia ruim cai em quem `noticias.diz` nomeia. **Não pôr `sinete` falso no item**: `sinete` é usado como id de quem forjou de verdade.
- Aprendiz: `marca.escola = {"L":[{pid, dia, sonho, licoes, obra}]}` no jogador; o sonho vem da alma do aprendiz (§8). A lição custa bloco (`ato.passa`).

## 8. A ALMA: DESEJO, MEDO, SEGREDO, JEITO DE FALAR, LIMITE (E DÍVIDA)

**Onde gravar:** `marca.alma` (livre; o `estado.py` não muda). Forma proposta:
```
"marca": {"alma": {"v":1, "quer":{"k":"terra","t":"comprar a várzea que o pai perdeu no jogo","alvo":"dulce"},
  "teme":{"k":"fogo","t":"fogo: perdeu a casa"}, "segredo":{"k":"filho_fora","t":"o filho mais velho não é do marido","com":"jorano","sabe":[],"solto":false},
  "deve":{"a":pid,"o_que":"60 de prata","desde":300}, "fala":{"k":"seco","t":"responde com pergunta; chama todo mundo de menino"},
  "nunca":{"k":"mentir_morto","t":"não mente sobre os mortos"}}}
```
- **Não usar `marca.desejo`** (dons.py:497) nem `p['querer']` para o desejo de vida (a semana usa esse campo na MESA, gente.py:649, e no `ver`, 665).
- **Gerar por função pura:** `alma.de(E, pid)` = o que está em `marca.alma`, ou a mesma coisa calculada por `estado.sorte_fixa(E, f'alma|{pid}')` a partir de `papel`, `idade`, `casa`, `pais`, `lacos`, `memoria`, `classe`, crônica da casa. Assim 215 pessoas não incham o `gente.json` e quem nasce depois tem alma sem gancho. **Só se grava quando algo muda** (o segredo saiu, o desejo cumpriu, o Mestre escreveu à mão).
  Atenção: o que entra no cálculo tem de ser fixo. `lacos` e `memoria` mudam: gravar a alma na primeira cena de cada pessoa, ou usar só `papel`, `casa`, `pais` e o id.
- **Coerência a respeitar:** o companheiro já tem `gente.ganancia` (o desejo dele concorda com ela); o desafeto já tem `medo` (de uma arma) e `licao`; o rival tem `marca.plano` (o motivo vem de `duelo.motivo` 326: rixa, mesma classe, inveja: bom molde); as 95 pessoas com vício de ofício e as com `marca.fio_de` já têm motivo: copiar, não inventar outro.
- **Variedade:** a mesma `k` de desejo não duas vezes no mesmo lugar: ordenar os vivos do lugar por id e pular as já tiradas.

**Como o Mestre vê:**
1. `gente.ver(E, pid)` (655): 1 linha depois do `quer:` (665): `L += __import__('alma').ver(E, pid)` → `SÓ O MESTRE, a alma: quer ...; teme ...; esconde ...; deve ...; nunca ...; fala: ...`.
2. MESA, `## SÓ O MESTRE`: `alma.so_mestre(E)` (basta estar em MODULOS): quem entrou em cena. **Não os 16 do lugar**: até 4 pessoas, 1 linha curta cada: companheiros aqui, quem está na caixa ou bate à porta, quem falou neste turno (`marca.fala_cena`), quem o Mestre pediu. Limite: 700 bytes. O resto, por `alma.py ver PID`.
3. O jeito de falar é público: cabe em `gente.apresenta` (621) só na primeira vez que o jogador vê a pessoa (senão a lista de 16 cresce demais). Melhor deixar em (2).
4. O jogador com Empatia alta já lê o querer da semana (gente.py:648-651): o desejo de vida pode entrar ali com uma régua maior, quando a amizade for ≥40.
5. Gravar segredo: evento `mestre` com `(segredo do Mestre)` no texto (`turno.secreto` 297). **Não** pôr `('pessoa','marca')` em `SEGREDO`: a chave é a raiz e esconderia toda `marca`.

**Como pesa na conta:**
- `fala.conta` (84), logo depois da linha 114 (`improviso.na_fala`): `for v_, t_ in __import__('alma').na_fala(E, pid, ouvinte, degrau, jeito, caminho, ameaca): nv += v_; habs.append(t_)`. Tocar no desejo +2 a +4; ameaçar com o medo +3 e rancor; pedir contra a linha que não cruza −6.
  Tem de ser determinístico: a chance mostrada (`mostra` 178) é comparada com a rolada (`_visto` 184) por 1e-6. O termo `t_` aparece na tela: dizer "toca no que ela quer", nunca o segredo.
- O limite (nunca): em `fala._presentes` (159), com `degrau`: `if alma.nunca(E, ouvinte, o_que): sys.exit(...)` não serve (`_presentes` não recebe o pedido). Pôr em `pede` (227), antes da rolagem, com um argumento novo `limite=False` que o Mestre liga, ou só avisar na tela do Mestre.
- `gente._q_*`: o desejo como peso do querer da semana é TENTADOR e PERIGOSO (§10.1). Em vez disso, 1 linha em `gente.virada`, depois do querer: `__import__('alma').semana(E, pid)`, com chave própria.
- `caixa.nova`: quem pede diz por quê: `motivo` recebe a alma de `de` (no módulo que chama, nunca dentro de `nova`).

## 9. CENAS E MISSÕES (área 15): ONDE ENTRA

- **Motivo escondido e dois finais (quadro):** em `missoes.posta` (62), depois do `reg = dict(...)`: `reg.update(__import__('X').trama(E, reg) or {})` → `{"oculto":{"k":"paga_para_calar","t":".."},"torce":{"quando":"no_lugar","t":".."},"fins":[{"k":"entrega"},{"k":"poupa","t":"..","ef":"mem_alvo"}]}`. Chaves a mais passam. Fluxo próprio (`trama|MID`), e não o `rs` da linha seguinte, que rola o prazo.
- **O fim de verdade:** `missoes.cumpre(E, mid, pid, tipo_ev='missao', frase=None, grupo=None, diz=None)` (172) é o único final bom e é usado também pelo rival (`tipo_ev='rival'`). Antes do `aplica`: `ef += __import__('X').fim(E, mid, pid, ja=ef)` só se `tipo_ev == 'missao'`. Finais alternativos: função nova `missoes.py fim MID LETRA` que muda `estado` para `cumprida` ou `falhou` (não criar estado novo: `M.MISSAO_ESTADOS`, a MESA e `virada` 261 o enumeram).
- **A complicação** vista na tela: `missoes.toma` (219) e `confere` (142) devolvem texto: 1 linha cada. Na estrada: ver o mapa da viagem.
- **Falha que não é só morte:** `missoes.larga` (252), `virada` (261: fama −1, memória −2) e `caixa.vence` (83): 1 linha cada para a consequência com nome (a carta lacrada aberta por outro).
- **Quem bate à porta** (molde novo): entrada em `tabelas_porta.BATE` (154) + a função que acha (`batida.ACHA` 261) + `TESTE` (188) ou tratamento em `responde` 406/`_fecho` 436 + a frase do não (`SEM` 201). `provas_porta.py:584, 682` percorrem `BATE` inteiro: molde sem achador ou sem frase quebra a prova.
- **Encomenda** (molde novo, com dilema): `tabelas_encomendas.MODELOS` + `PEDE` (por ofício) + ramo em `_candidatos` (48) + ramo em `desfecho` (248). **`provas_bancada.py:264` exige que todo modelo ache um motivo no mundo da prova**, e mudar os modelos muda o sorteio da linha `mod = r.choices(...)` (148): o que se pede no dia muda para todas as sementes. É aceitável em mundo novo; no save vale a partir do dia seguinte.
  Alternativa sem risco: guardar o dilema em `reg['dilema']`, decidido por chave própria, e abri-lo como 2º pedido da caixa na entrega.
- **O diretor** (diretor.py) não escreve nada: `pauta` 22 (até 3 frentes a 2 estradas), `dois_fatos` 48, `so_mestre` 57. Um gancho de cena bom: 1 linha em `so_mestre` antes do `return`: `L += __import__('X').cena(E)` ("quem está aqui e quer algo que choca com o que outro aqui quer"). `provas_peso.py:506` e `provas_regiao.py:291` conferem que ligá-lo não muda o estado: **só ler**.
- **Vilão com motivo:** a frente guarda chaves livres: `frentes.registro(E, molde, dono, onde, ..., mais=None)` (58): `mais={'porque':{..}}`; a do fio já aponta para o erro. A peça que o vilão usa é item normal com `dono`.
- **O caderno do descoberto, com "?":** não existe. Molde: `mundo.oculto['caderno'] = {"k":{"t":"..","dia":n,"visto":true}}` e um `caderno.py ver`. Fora da MESA (tamanho).

## 10. AS ARMADILHAS

1. **O querer da semana é calculado de novo noutro arquivo:** `catalogo._querer` (catalogo.py:455-460) repete `sorte('querer|q').choices(...)`; `provas_catalogo.py:316-317` exige resultado igual e `set(quereres) == set(tabelas_catalogo.QUERER_DIZ)` (100). Querer novo ou peso novo em `R.QUERER` (tabelas_regiao.py:179) = mexer nos dois e em `gente._q_NOME`. Uma rolagem a mais ANTES do `choices` quebra a prova.
2. **O fio** (`fio.tira` 73) usa um fluxo só para tudo, inclusive o nome do inimigo novo: uma rolagem a mais muda todo fio de mundo novo.
3. **Lidos do `eventos.jsonl` inteiro (lento):** missoes.py:119, 131; porta.py:765; batida.py:237; classe.py:88, 114, 970. Não acrescentar outro: contador em `marca` (o `abates`) ou em `mundo.oculto`. O ano tem de rodar em menos de 120 s (provas_ano.py:207).
4. **Tamanho:** a MESA e o RETOMAR do dia 90 até 24000 bytes (provas_ano.py:212). A MESA do save já tem 21,6 KB. O orçamento das três áreas juntas: **1,2 KB**, contando o SÓ O MESTRE; o resto por comando.
5. **Caixa:** no máximo 7 abertos (`valida` acusa). Módulo que chama `caixa.nova` de `virada` deve calar com 5 ou mais abertos: do contrário vence à força o pedido mais velho de outro.
6. **Os canais que batem à porta são quatro** (encomendas, porta/batida, carta de `unica_gente`, carta do nome na lâmina), mais o duelo e o desafeto: um pedido novo entra em um deles, ou alterna como `batida.virada` (747) faz com as encomendas.
7. **Prata do mundo constante:** as provas somam bolsa + caixa + carga (`etapa310._prata`). Todo gasto tem destino.
8. **A Jura do Nome Calado** (`dons.calado` 45): sem fama, sem notícia, sem sinete, sem alcunha. Usar `dons.fama(E, pid, n)` (46) e passar `quem=` a `noticias.nova`.
9. **Quem morre sai de cena:** conferir `estado == 'vivo'` e `estado.fora(E, k)` (268) antes de falar por alguém. O pedido do morto: `caixa.do_morto` 76, `encomendas.orfas` 313.
10. **Comando novo do jogador ou do Mestre:** `provas_acertos.py` (`_palavras`, `ac7`) roda todo `x.py palavra` citado no GUIA, no LEIA, no REGRAS e nos `.py`, com argumento torto: sem `sys.exit` limpo, falha. As palavras entram em `tabelas_palavras.PALAVRAS`.
11. **Módulo na lista sem arquivo** passa; arquivo que não importa quebra (`provas_talento.py:362` importa todos).
12. **Silêncio sem o marco:** `provas_duelo.py:640-670`, `provas_nome.py:312-349`, `provas_porta.py:377` conferem que, sem o marco, nada aparece, que a entrada não roda duas vezes e que o segredo fica abaixo de `## SÓ O MESTRE`.
13. **Listas fechadas em prova:** `BATE` (porta), `MODELOS` (bancada 264, 521), `QUERER_DIZ` (catálogo), 3 linhas e 1000 bytes do "SUAS PEÇAS" (nome 349), 1 linha do desafeto (duelo 403).
14. **O texto da memória** aparece ao jogador na MESA ("O que a gente daqui lembra de você"): nunca pôr segredo em `o_que`.
15. **Efeito congelado na caixa** (§2): se o módulo guarda a sua `marca` inteira no efeito, reler e refazer ao responder, como `porta.dela` 258.

## 11. OS GANCHOS, NUMA TABELA

| # | Arquivo:linha | Entra | Sai / faz |
|---|---|---|---|
| G1 | tabelas_mundo.py:172 | `MODULOS.append('alma')`, e as outras frentes | liga virada, mesa, so_mestre, voce |
| G2 | etapa310.py ~52 | `FRENTES += ('alma', ...)` | entrada no save e no mundo novo |
| G3 | classe.py:1072 | `(E, q, pid, m, ms)` | `m` com tipo não repetido, `v`, `sobre` |
| G4 | classe.py:1048 | `(E, q, m)` | a frase própria, ou `''` |
| G5 | classe.py:1087 (antes do `aplica`) | `(E, q, m)` | efeitos do fim do pedido |
| G6 | caixa.py:27 (depois de `com_medo`) | `de, pede` | recusa o pedido igual |
| G7 | gente.py:665 | `(E, pid)` | as linhas da alma no `ver` |
| G8 | gente.py:169 (fim do laço da `virada`, depois do querer) | `(E, pid)` | a semana do desejo, com chave própria (o laço tem `continue`: inimigo, amigo do peito e papel sem querer não chegam aqui) |
| G9 | gente.py:313 | `(E, C)` | a história ainda não contada |
| G10 | fala.py:114 | `(E, pid, ouvinte, degrau, jeito, caminho, ameaca)` | `[(bônus, texto)]` |
| G11 | noticias.py:87 (`diz`) | `(E, n, saltos)` | a versão do lugar, só na tela |
| G12 | noticias.py:43 (`reg`) | `f={..}` | os fatos soltos da notícia |
| G13 | missoes.py:76 (`posta`, depois do `reg`) | `reg` | `oculto`, `torce`, `fins` |
| G14 | missoes.py:172 (antes do `aplica`) | `(E, mid, pid, ef)` | os efeitos do motivo escondido |
| G15 | nome_lamina.py:207 (fim da `virada`) e 322 (fim de `feito`) | `(E)`; `(E, ids, que, onde)` | a volta da peça |
| G16 | encomendas.py:239 (`_fecha`) | `x, ef` | o capítulo 2 da encomenda |
| G17 | oficina_propria.py:40, 51 | `marca.oficina_x` | nível, custo e linha da MESA |
| G18 | cria.py:574 (antes do `aplica`) | `(E, eu, h)` | a oficina, a marca e o que mais se herda |
| G19 | diretor.py:57 (`so_mestre`) | `(E)` | a sugestão de cena (só leitura) |
| G20 | frentes.py:58 (`mais=`) | `{'porque':..}` | o motivo do vilão |

## 12. A ORDEM SUGERIDA PARA PROGRAMAR
1. O conserto da §4 (G3 a G6) e `_q_conta` (G9): pequenos, resolvem a queixa do jogador, não pedem marco.
2. `alma.py` + `tabelas_alma.py` (G1, G2, G7, G10): os outros módulos leem `alma.de(E, pid)`. **É a peça do contrato:** missões, encomendas, caixa, vilões e aprendiz tiram dela o motivo.
3. As versões da notícia (G11, G12). 4. A missão com trama (G13, G14). 5. A volta da peça (G15, G16). 6. A oficina, a escola e a herança (G17, G18). 7. A cena (G19).
Cada regra nova vai escrita: a regra em `REGRAS.md`, o comando e o como narrar em `GUIA_MUNDO.md`.
