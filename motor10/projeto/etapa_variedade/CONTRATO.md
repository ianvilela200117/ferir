# CONTRATO · a etapa da variedade (onda 0)

Vale para as 16 áreas. O que está aqui está fechado: quem precisar mudar, pede ao integrador (o Mestre), não muda sozinho.
Ler antes: `DESENHO.md` (seções 0, 14 e a da sua área), `PROGRAMAR.md`, este arquivo inteiro e o mapa da sua área em `mapas/` (tem arquivo:linha, formatos e armadilhas).
**Segredo não entra aqui.** O que o jogador não deve ler vai em `SO_O_MESTRE.md` (e a área lê de lá).

## 1. As essências (a palavra comum do jogo)
A lista fechada são **24 essências em 12 pares de opostas**, em `tabelas_essencias.py` (o que cada uma faz em arma, veste, ferramenta, foco, coleta e magia, por nível; o sinal, o defeito e o trato). A conta mora em `essencias.py`.
Pares: fogo–gelo · raio–terra · vento–peso · água–sal · luz–sombra · som–silêncio · vida–podridão · tempo–sorte · passagem–espinho · vazio–elo · veneno–sangue · fome–mente.
Famílias (vizinhas ligam fácil): céu (vento raio luz som) · fundo (terra peso sal sorte) · brasa (fogo sangue vida fome) · brejo (água veneno podridão espinho) · véu (sombra silêncio passagem vazio) · fado (tempo mente elo gelo).
- **Nível**: Comum 0 · Incomum e Rara 1 (sussurro) · Épica e Única 2 (voz) · Lendária para cima 3 (lei). O de cima substitui o de baixo.
- **A lei das vozes**: três essências acordadas por corpo; a quarta dorme.
- **A lei da briga**: opostas no mesmo corpo descem um nível cada.
- **O coro**: a mesma essência em três peças ou mais do corpo. Não soma número: abre UMA regra nova por essência, e o defeito dela passa a valer em dobro.
- A essência de uma peça é LIDA dos campos (`essencias.da_peca`), nunca gravada como lista de efeitos. A característica da matéria é certa; o efeito da peça é sorteado.
- Correspondência com o que já existe: o `elem` dos feitiços (`fogo gelo raio vento sombra`) são estas mesmas palavras. O que hoje não tem elemento continua sem.
- Os estados de luta que as essências usam (lista fechada, dona: área 2, `reacoes.py`): `encharcado, gelado, preso, lento, marcado, calado, cego, pesado, confuso, faminto, enraizado, ancorado` (mais o fogo e o sangue, que são os filetes de hoje, e o veneno de hoje). Pôr sempre por `reacoes.poe(S, e, estado, rodadas, de)`; ler por `reacoes.esta(S, e, estado)`.
- As reações (dois estados que se encontram) moram só em `reacoes.py`: encharcado+raio salta, encharcado+gelo prende, gelado+impacto trinca, fogo+veneno estoura, fogo+água vira névoa, vento+fogo espalha, luz+sombra revela, sal+podridão limpa, som+rígido estilhaça, passagem+espinho não sai do lugar.

## 2. Os nomes dos campos
**Matéria.** A conta continua `nome:categoria` (`'ferro-do-brejo:1'`): material novo é um NOME novo, nunca um terceiro pedaço. Nome sem `:`, `.` nem espaço. Um material tem UMA categoria só.
```python
tabelas_materiais.MATERIAL['ferro-do-brejo'] = dict(nome='ferro do brejo', base='metal'|'couro'|'osso'|'madeira'|'erva'|'peçonha', cat=1, essencia='sal', segunda=None|'fome',
    sinal='o que se vê antes de saber', defeito='o defeito próprio', trato=dict(k='chave', t='o jeito de trabalhar'), vivo=False, onde=('lugar ou habitat', ...),
    de=None|'chefe', dono=None|'reino', lei={'reino': 'proibido'|'sagrado'|'taxado'}, sobre='uma frase', grupo='minério'|'planta'|'parte')
```
`materiais.familia(nome)` dá a base (a de sempre devolve ela mesma); `materiais.teto(nome)` dá a maior categoria aceita (as seis de hoje: 2; a de nome: a dela). A matéria sem nome continua igual, no mesmo preço, para as mesmas obras.
**Peça.** Só ao nascer (depois, o gravador recusa): `materia_de` (o nome do material principal), `liga` (a chave), `liga_de` ([essências]), `nucleo_de` (a espécie ou a chave do chefe), `nucleo_cat`, `nucleo_essencia`, `mitica` (dict da saga), `conjunto` (chave). `material` continua couro/malha/placa.
Muda depois, em `mundo.oculto['peca/IID'] = {...}`: `segunda` revelada, despertar, feitos, crescimento, vontade do núcleo. Nunca em efeito.
**Núcleo.** O item de hoje (`tipo:'nucleo', de:ESPÉCIE, cat`), com `chefe:CHAVE` opcional ao nascer.
**Chefe.** `mundo.oculto['chefe/CHAVE'] = dict(nome, especie, cat, essencia, habito, motivo, medo, partes={...}, lugar, estado='vivo'|'morto'|'enganado'|'curado'|'aliado', dia)`.
**Lugar.** `regra=dict(k=..., essencia=...)` e `veios={material:n}` (com `veios_teto`), campos livres do lugar. A matéria alta mora em `veios`, nunca em `coleta`.
**Pessoa.** Tudo em `marca.`: `alma`, `passivas`, `ramo`, `escola`, `oficina_x`, `caderno`, `cidadania`, `renda`. Chave já tomada: ver mapa 08, seção 1.
**Mundo.** `mundo.oculto['x/...']` (livre) e a seção nova `mundo.fora` (os reinos; onda 0 a abre). O marco geral: `mundo.oculto['entrada/variedade']`.
**Caderno** (`caderno.py`, já pronto): `caderno.sabe(p, chave)`, `caderno.aprende(E, pid, chave, texto='')` → efeitos. Chaves: `mat/NOME`, `mat/NOME@USO`, `ess/E`, `ess/E@USO`, `seg/NOME` (segundo poder), `nuc/ESP`, `esp/ESP`, `chefe/K`, `liga/K`, `comb/K`, `lugar/LID`, `reino/R`, `hab/K`. **O que não está no caderno aparece como "?" na tela do jogador.**

## 3. O teto de força
Em pontos de vitória numa luta igual (a régua do `provas.py`). **Por peça**, tudo somado:
| | Comum | Incomum | Rara | Épica | Única | Lendária | Mítica | Primordial |
|---|---|---|---|---|---|---|---|---|
| matéria (a essência) | 0 | 3 | 5 | 9 | 11 | 15 | 20 | 24 |
| núcleo (ligado + ativo) | – | – | – | 9 | 11 | 15 | 22 | 26 |
| efeitos (o de hoje, sem mudar) | 5 | 10 | 10 | 20 | 20 | 40 | 40 | 40 |
**Por pessoa**: três vozes; dois núcleos acordados; um apelão de regra (já é assim). O ganho do conjunto inteiro (essências + núcleos, sem os efeitos) não passa de 1,6 vez o da melhor peça.
- Rara, Única, Mítica e Primordial ganham **marca própria** (não número): Rara, a peça lembra (guarda feitos); Única, só existe uma e tem nome; Lendária, uma lei; Mítica, muda uma guerra: age no mundo, fora da luta, e cobra; Primordial, só achada.
- Todo efeito forte tem **resposta** escrita (o que o anula) e o inimigo também pode tê-lo. Sem resposta, não entra.
- O golpe continua com teto de 7× e o fixo de +8. Quem aumenta usa `luta.pilha`; `luta.dano` só corta.
- Medir com `luta.duelos(..., var=True)` e dizer a medida na prova. Efeito de regra sem medida é reprovado.
- Economia: nada cria prata. O preço da matéria de nome: `preço da base na categoria × (1,0 a 1,6)`; a Épica para cima não tem loja que sempre tenha.

## 4. Quem é dono de quê
Cada área escreve só nos arquivos dela e na prova dela. Os arquivos grandes já têm os pontos ligados (`ganchos.py`): **quase ninguém precisa abri-los**. Se faltar um ponto, a área o pede no relatório e o acrescenta em UMA linha, marcada `# (variedade)`.
A marca vai em cada linha mudada ou posta dentro de função que já existia. Em função nova basta a marca no `def`: o corpo e a docstring dela não a repetem.
| # | Área | Onda | Arquivos dela | Arquivos de hoje que pode mexer |
|---|---|---|---|---|
| 1 | Materiais | 1 | `tabelas_materiais.py materiais.py provas_materiais.py` | `estado.py` (só bem_conhecido, _conta_erro, nome_bem), `tabelas_caca.py`, `mercado.py` (só preço e lista), `caca.py`/`contrato.py` (só a coleta) |
| 2 | Efeitos das peças | 1 | `tabelas_efeitos_var.py reacoes.py provas_reacoes.py` | `tabelas_efeitos.py`, `itens.py`, `oficio.py` (só o sorteio e o gosto) |
| 3 | Monstros e núcleos | 1 | `tabelas_feras.py feras.py tabelas_nucleos.py nucleos.py provas_feras.py` | `bichos.py criaturas.py dragoes.py` |
| 4 | Ofícios | 2 | `tabelas_forja_alta.py forja_alta.py provas_forja_alta.py` | `oficio.py tabelas_oficio.py encanto.py alquimia.py cozinha.py` |
| 5 | Armas | 2 | `tabelas_armas_var.py armas_var.py provas_armas_var.py` | – |
| 6 | Equipamentos | 2 | `tabelas_vestes.py vestes.py provas_vestes.py` | – |
| 7 | Magia | 2 | `tabelas_elementos.py elementos.py provas_elementos.py` | `tabelas_feiticos.py magia.py magia_cena.py` |
| 8 | Habilidades ativas | 3 | `tabelas_ativas.py ativas.py provas_ativas.py` | `tabelas_novas.py tabelas_catalogo.py` |
| 9 | Habilidades passivas | 3 | `tabelas_passivas.py passivas.py provas_passivas.py` | `arvore.py` (só a vaga), `habilidade.py` (só a vaga) |
| 10 | Classes | 3 | `tabelas_ramos.py ramos.py provas_ramos.py` | `classe.py` |
| 11 | Luta | 3 | `tabelas_cena.py cena.py indole.py provas_cena.py` | `luta.py leitura.py agora.py novas.py` |
| 12 | Reinos | 4 | `tabelas_reinos.py reinos.py provas_reinos.py` | `viagem.py` (com a 13), `historia_publica.py mapa.py` |
| 13 | Lugares | 4 | `tabelas_terras.py terras.py provas_terras.py` | `masmorra.py`, `caca.py` (só o ermo) |
| 14 | Gente | 5 | `tabelas_alma.py alma.py provas_alma.py` | `gente.py fala.py noticias.py` |
| 15 | Cenas, missões, arcos | 5 | `tabelas_tramas.py tramas.py provas_tramas.py` | `missoes.py caixa.py classe.py` (só o pedido repetido), `diretor.py` |
| 16 | Oficina e legado | 5 | `tabelas_oficina_viva.py oficina_viva.py provas_oficina_viva.py` | `oficina_propria.py nome_lamina.py cria.py` (só a herança) |
O integrador: `ganchos.py tabelas_essencias.py essencias.py caderno.py etapa_variedade.py tabelas_mundo.py turno.py`, este contrato, os livros (REGRAS, GUIA, LEIA: a área entrega o texto em `projeto/etapa_variedade/regras/NN_nome.md` e ele junta).

### 4.1 Dois trilhos (decisão do jogador, depois da onda 0)
A programação anda em dois trilhos ao mesmo tempo, em vez de uma onda por vez. **Trilho A, a forja e a luta:** 1, 2, 3 → 4, 5, 6, 7 → 8, 9, 11 → 10. **Trilho B, o mundo:** 12, 14 → 13, 15 → 16.
Dentro do trilho a ordem vale: ninguém programa sobre uma área que ainda não foi juntada. O integrador junta UMA área por vez no ramo e roda as provas antes da próxima. Nota mínima 8,5 por área; commit, push e linha no PROGRESSO a cada grupo fechado.
O que um trilho precisa do outro e ainda não existe: ler com `try/import` que cala (como `essencias._material`), dizer no relatório, e fechar na costura final. A entrada no save continua sendo a última coisa, depois dos dois trilhos e do ensaio numa cópia.

## 5. Os pontos (`ganchos.py`)
`python3 ganchos.py` lista os pontos, o que entra e o que sai. As leis do quadro estão no topo do arquivo. Em resumo:
- Ponto que recebe `E` cala no mundo sem o marco. Ponto de luta só fala com `S['var']`. **Assim o save e as lutas de antes ficam idênticos sem ninguém precisar conferir marco.**
- Módulo com `virada`, `mesa`, `voce`, `so_mestre`, `retomar` (os ganchos de `tabelas_mundo.MODULOS`, já registrados para as 16 áreas) recebe `E` sempre: a PRIMEIRA linha é `if not G.vale(E): return` (ou `[]`).
- Dado: na luta, `luta.D`, só dentro do `if` de quem tem a coisa. No mundo, `estado.sorte(E, 'AREA|...')` com chave nova, nunca um sorteio a mais num fluxo que existe. `random` solto é reprovado.
- `import` de módulo do jogo dentro da função, não no topo, quando o módulo é grande (`luta`, `oficio`, `estado`): senão entra em círculo.
- **Dois mundos no mesmo processo:** o nome dos bens (`estado._OLHA`) e o marco na conta das vagas (`arvore.PROPRIA`) não recebem `E` e guardam o último mundo aberto. O marco se põe com `estado.aplica(E, 'entrada', [['mundo', 'oculto', G.MARCO, 'poe', 1]])`; quem troca de mundo na memória chama `estado.da_etapa_registra(E)` antes de medir.
- **Quem põe coisa em tabela do motor** (feitiço, habilidade) escreve `registra(E)`: `if G.vale(E)`, põe; senão, **tira**. O quadro o chama ao abrir o mundo com o marco, ao abrir um mundo sem ele depois de um com ele, e na luta do banco (`luta.nova(..., var=True)`, com `E = G.BANCO`, um mundo vazio com o marco: ler tudo com `.get`). Pode correr mais de uma vez. `registra` é nome reservado para isto.
- **Pontos que falam também no mundo velho** (não têm `E` nem `S`): `ficha.peca` e `ficha.bicho` sempre; `passiva` em `fome`, `sintonia` e `ferida_leve` (o `E` vem `None`); `vagas` pelo último mundo aberto. O módulo ali só lê campo que o mundo velho não tem (`materia_de`, `nucleo_essencia`, `nucleo_cat`, uma `marca` da etapa). `nucleo_de` não serve de sinal: toda obra velha com núcleo já o grava. A essência da peça lê `nucleo_essencia` antes da espécie.
- **Exceções ditas (valem no mundo velho, sem efeito nele):** o gravador aceita os eventos `reino` e `variedade` e a seção `fora` mesmo sem o marco (a entrada precisa deles no mesmo evento que põe o marco; nenhum fluxo velho os escreve); `turno.secreto` esconde o evento `entrada` que começa por `(segredo do Mestre)`.
- **`sede` de quem não a tem e `fazer PALAVRA` desconhecida não chegam a `luta.ordem`:** ordem de módulo não usa essas duas formas.
- A entrada no save: `efeitos_entrada(E)` → `[(tipo, efeitos, texto, lugar)]`, por `sorte_fixa`, com o nome do módulo em `etapa_variedade.FRENTES`. Sem prata nova, sem `eu_3` em `quem`, sem tocar Ferroem.

### 5.1 O que o motor escreve e o módulo lê (só com o marco, ou com `S['var']`)
| onde | o que é |
|---|---|
| `S['gv']` | o golpe aberto, do dado ao fim dele: `dict(crit, falha, livre, extra, aparado, falta, prot)`. `falta` = quanto faltou para acertar; `prot` já é o número quando `luta.protecao` fala. O golpe dentro de outro tem o seu e devolve o de fora. O módulo pode pôr chave sua (nasce limpo a cada golpe) |
| `S['anda']` | em `luta.pisou`: o nome de quem anda por si neste passo; outro nome, `''` ou nada: `f` foi levado (empurrado, puxado, carregado, montado) |
| `f['var_mais']` | o módulo escreve, dentro do `luta.acao`: quantas ações A MAIS aquele ato custa. O motor o lê e o tira |
| `f['var_deve']` | só o motor escreve: o que não coube no turno, e sai das ações do próximo. **Não é atordoamento:** quem lê `f['atordoado']` não o vê. O turno perdido inteiro também o paga |
| `S['acordo']`, `f['lado0']`, `f['quite']` | o módulo escreve (área 11): a luta que acaba sem dono do campo (a prata não sai, a viagem para em `queda.decide`); o lado em que ele começou (conta no bando, não divide o despojo); quem saiu quite, e não vira desafeto |
| `f['vs_mana']`, `f['vs_pv']` | o módulo escreve (área 6): `{feitiço: Mana a menos}` (nunca abaixo de 1) e a fração do PV máximo por ponto que falta, no lugar de `SEM_MANA_PV` |
| `w['ess']` com `'sal'`, `w['atira_colado']`, `f['atv_fora']`, `f['ind']['gesto']` | o módulo escreve: o sal vale no osso e no imaterial (o feitiço da arma); a besta carregada fica na mão e atira colada; a arma que está num corpo não se apanha do chão; o gesto que quem o jogador não comanda sabe |
| `viagem.encontro` | devolver `False` tira o encontro (o bloco segue, o sono também); `None` não mexe; um dict troca. A pergunta vale também na estrada de blocos 200+ |
| `obra.fechou`, em `o` | `o['fim']` (`acertou`, `abaixo`, `perdeu`, `maldita`), `o['dados']` (a rolagem), `o['sai']` (a categoria que saiu) |
| `obra.valor`, em `c` | `un_d` se relê depois do ponto, na forma do `unica_oficio.dados_un`: `(('fixo', (('tecnica', 18),)),)` é um dado já rolado na parte. Basta isto: entra na chance da tela e o motor o põe na parte (`x['fixo']`), que então não rola nem abre em 1 ou 20. Não pôr `x['caiu']` junto (a parte passaria a ler a abertura, que a chance não conta); `c['teto']`, `c['fx_mais']`; na parte, `oficio.na_parte` |
| `nucleo_de`, `nucleo_cat`, `abatido` | no núcleo e na peça que o rival, a masmorra e o dragão fazem nascer, quando há módulo pendurado (`G.viva(E)`) |
| `luta.ordem` | fala antes de o motor ler nome de técnica (`virote`, `de chapa em Fulano`). Os verbos do motor (`luta._ACOES`, todos: `render dizendo o ofício`, `segurar a ponte`, `recuar para a porta`, `guardar luz se eu cair`, `atacar a corda`, `fugir pela janela`) só chegam quando ele ia recusar o nome ou a cauda; a pergunta da jura ou do voto vem antes: não é preciso pôr verbo em `luta._ACOES`. O texto chega sem os artigos (`usar a pedra` vira `usar pedra`) |
| `passiva`, gancho `venda` | o número positivo disputa o maior com as únicas; o negativo desconta por fora |
| `passiva`, gancho `fuga` | o que soma em fugir do bicho, na estrada e no coletor (teto +6; o que tira não tem piso). Na luta a fuga lê `f['sola']`: o módulo o soma no `ficha.gente` ou durante a luta |
| `passiva`, sem classe | `rastro` e `surpresa` perguntam também a quem não tem classe, como `coleta` e `carcaca` |
| `venda.recusa`, `peca.preco` | toda porta por onde a peça troca de mão ou de preço: loja, presente, encomenda, leilão, medida, o sangue, a entrega |
| `conserto`, `obra.recusa` de `conserto` | todo conserto que devolve durabilidade pergunta antes e avisa depois: a mão, a prata, as únicas, o truque `remendar`, o nome que fica, o remate da forja |
| `oficina_viva.sinal_de(E, IID)` | `'nenhum'`: ninguém liga a peça a quem a fez (`estado.raspada`); outro texto: o sinal que se lê (`estado.sinal`) |
| `marca.cativo`, `marca.some` | `dict(onde=LUGAR, ...)`: `estado.fora` diz esse lugar, e nada da mesa se faz de lá |
| `d['boca']`, na descida | o módulo escreve (área 13): a letra da boca por onde o grupo entrou. `estado.boca(E, d)` diz a sala dela (por `terras.boca(E, mid, k)`), e `sombra.py` e `unica_oficio.py` já perguntam ali |
| `it['sem_cuidado']` | `materiais.vista` o põe na cópia da peça; `essencias.da_peca` desce um nível em cada essência |
| `forja_alta.ate_marco(E, o, n)`, `forja_alta.chegou(E, pid, oid)` | `oficio.continua` chama: o primeiro diz quantos dos `n` blocos se trabalham até o próximo marco; o segundo corre depois deles e grava a pergunta |
| origem `criada` (habilidade) | só o mundo com o marco a aceita |
| `luta.cura` | toda cura de luta passa, também a Linha de Tripa e o Bebe do Meu (nesta, quem dá perde o que deu, e o que o módulo corta se perde; quem se levanta fica com 1) |
| feitiço com `var=True` em `T.FEITICOS` | não sai em achado, órfão, truque, lista de quem nasce ou chega (`mare.lista`), lição do berço nem escrito da Noite da Maré, e nem santuário nem ermo o ensinam |

### 5.2 O que fica com a área (não é uma linha de `.get`: precisa da página ou da regra dela)
- **2:** em `luta.py`: `_nao_anda` e `_passo` (`preso`, `enraizado`, `lento`), `_derruba` (quem não cai), `_moral` (o bicho preso acuado), `_cai` (`reacoes.vive`), `_anda` (`colados`), `_fecha_luta` (`reacoes.fim(S)`, logo depois de `S['luta_fechada'] = True`); em `caca.py`, `acaso` (`barulho/ERMO`, até `K.ACASO_MAX`); em `oficio.py`, `efeitos_em_uso` (`o['mao_emprestada']`).
- **3:** `estado.especie` e `bichos.especie` lendo `tabelas_feras.ESPECIES`; as três `_luta_abre` (`caca`, `viagem`, `masmorra`) para a ficha nova; `K.indole` e `INDOLE_NOVA`; o feminino em `tabelas_bichos._FEMEA`; `sala.chefe.nome` em `criaturas.no_cenario`.
- **4:** `forja_alta.ate_marco` e `chegou` (a chamada em `oficio.continua` está ligada; a pergunta em `obra.mostra`, a trava em `obra.recusa` e o verbo `escolhe` são dela).
- **5:** `luta._decide` (a maça que teima; a arma tomada, só na casa onde está); escrever `w['atira_colado']`; o tipo fino em `oficio`, `mercado._feitio` e no voto; os verbos em `tabelas_palavras.py`.
- **7:** `estudar K lugar` em `magia_mundo._fonte`; o ramo `'var'` de `agora._em_quem`; o `ancorado` de `casas=99`; `reacoes.pode_saltar`; `sal preto` e `pedra de lastro` em `estado.bem_conhecido`, junto de `bem_do_mundo`; `unica_oficio.py`, a recusa de gravar peça lista todos os nomes de `T.FEITICOS`: tirar dali os `var=True` que ele não sabe.
- **8:** `ativas.registra(E)` corre por `estado.da_etapa_registra`; o ensino e a tela da habilidade `criada` (o teto, a letra `Cr` e o nome da origem já estão em `tabelas_habilidades`).
- **11:** o `cena.registra(k, dict)` do desenho muda de nome (`cena.nova_coisa`): `registra(E)` é do quadro, e estouraria ao abrir o mundo. `cena.separa(S, f, e)`: `leitura._atras` já pergunta; `luta.abre` põe o gesto (`S['hab']`, `prepara`, `f['hab']`, `S['artes']`).
- **12:** `frentes.molde_de`, `_dono_nome`, `vivo_dono` e o verbo `reina`; o filtro de Belogar em `mapa.py` e `historia_publica.py`.
- **13:** as leituras de `entrada` em `masmorra.py` (`descer`, `recuar`, `acerta`, `_rota`, `sair`) passam a `estado.boca(E, d)`; escrever `d['boca']`. Em `sombra.py` e `unica_oficio.py` já está.
- **15:** `missoes.toma`, `larga`, `virada` e `cumpre`; o caso na `diretor.pauta`.
- **16:** `nome_lamina.py`, o teto `N.COMPRA_SEMANA` dividido com a `loja` dela; `materiais.vista` (da 1) pondo `sem_cuidado`. A oficina no ermo (`estado.presente` fecha a bancada fora de casa), depois de `carroca` e `ramos.em_casa` dizerem que ali é casa.

## 6. As ligações (cada área DÁ a pelo menos duas e RECEBE de pelo menos duas)
| Área | Dá | Recebe |
|---|---|---|
| 1 Materiais | 4 (o que se forja), 12 (o que se proíbe), 13 (o que se busca), 16 (preço) | essências, 3 (partes), 13 (veios) |
| 2 Efeitos | 5, 6, 11 (estados e reações) | 1 (a matéria puxa o sorteio), 3 (o núcleo) |
| 3 Monstros | 1 (partes), 4 (núcleo), 13 (guardião), 12 (cobiça) | 7 (fraqueza por essência), 13 (onde mora) |
| 4 Ofícios | 5, 6, 16 | 1, 2, 3 |
| 5 Armas | 11 (o que o inimigo teme), 14 (o gosto de cada um) | 1, 2, 4 |
| 6 Equipamentos | 7 (foco), 13 (atravessar lugar ruim), 14 (o que se vê em você) | 1, 2, 4 |
| 7 Magia | 3 (fraqueza), 11 (terreno), 12 (a lei) | 1, 6 (foco), 13 (o lugar puxa) |
| 8 Ativas | 11, 4, 14 (cinco momentos) | 2 (estados), 10 (classe) |
| 9 Passivas | 16 (o que rende), 12 (informante) | 14 (aprendiz), 10 |
| 10 Classes | 8, 9, 12 (deveres e inimigos) | o que a pessoa fez, 11, 4 |
| 11 Luta | 14 (rendição, desafeto), 3 (o jeito de matar) | 2, 13 (cenário), 7 |
| 12 Reinos | 13 (cidades), 15 (leis, guerra), 16 (mercado) | 1, 16 (suas armas), 3 |
| 13 Lugares | 1 (veios), 3, 15 | 6, 7, 12 |
| 14 Gente | 15 (motivo), 16 (aprendiz), 11 (medo) | 12 (costume), 16 |
| 15 Tramas | 12, 14, 16 | 14 (alma), 12, 3 |
| 16 Oficina | 12 (armas na guerra), 14 (fama), 15 (a peça volta) | 4, 5, 9 |

## 7. Limites de máquina
- MESA: cota de 250 bytes por área (a MESA tem teto de 24 KB e hoje usa 21,6). O resto, por comando.
- Mundo: as 16 áreas juntas até +0,1 s por dia e +15 KB por dia de eventos. Reino longe: 1 evento por semana para todos. Nada relê `eventos.jsonl` inteiro.
- Prova da área: até ~60 s, com semente fixa. Prova antiga não se apaga nem se afrouxa.
- Comando novo em CLI: palavra errada sai com `sys.exit` limpo (a AC7 roda todo comando citado nos livros), e entra em `tabelas_palavras.py`.
- `eventos.jsonl` e `REGRAS.md` nunca inteiros.

### 7.1 Quem faz o quê (pedido do jogador, 26/12/2026)
O modelo vai dito em CADA agente disparado, para nenhum herdar o mais caro.
- Haiku: só achar arquivo, listar e contar.
- Sonnet: programar o que já está planejado, escrever textos, criar provas, pesquisar e resumir; e o primeiro conserto de uma lista clara.
- Opus: o plano de cada parte antes de programar, o problema difícil (o grave que o primeiro conserto não resolveu), julgar e dar a nota.
- Fable: não se usa. Se o Opus errar o mesmo problema duas vezes, tenta-se outro caminho e conta-se ao jogador no resumo.

## 8. A tela do jogador
Português simples. Só o que pode fazer agora, com custo e chance. O que não se sabe: "?" e, se houver, o sinal. Novidade aparece dentro da história: um sinal, uma pessoa, uma notícia; nunca um aviso de sistema. Uma novidade grande por vez.

## 9. Pronto é
1. Responde às cinco perguntas do DESENHO §0, por escrito, no começo do `tabelas_X.py`.
2. O defeito, a resposta e quem mais quer existem no CÓDIGO, não só no texto.
3. O mundo usa também: gente, bicho ou reino com a mesma coisa.
4. A prova da área passa, com medida de força onde houver luta; as antigas que ela toca também.
5. O texto da regra e o de como narrar, em `regras/NN_nome.md` (sem segredo; segredo em `regras/NN_SO_O_MESTRE.md`).
6. Nada pela metade: o que não ficou completo sai da tabela e vai para a lista de depois, dita no relatório.
