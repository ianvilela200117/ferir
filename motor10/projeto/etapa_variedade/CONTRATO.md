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
- A entrada no save: `efeitos_entrada(E)` → `[(tipo, efeitos, texto, lugar)]`, por `sorte_fixa`, com o nome do módulo em `etapa_variedade.FRENTES`. Sem prata nova, sem `eu_3` em `quem`, sem tocar Ferroem.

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

## 8. A tela do jogador
Português simples. Só o que pode fazer agora, com custo e chance. O que não se sabe: "?" e, se houver, o sinal. Novidade aparece dentro da história: um sinal, uma pessoa, uma notícia; nunca um aviso de sistema. Uma novidade grande por vez.

## 9. Pronto é
1. Responde às cinco perguntas do DESENHO §0, por escrito, no começo do `tabelas_X.py`.
2. O defeito, a resposta e quem mais quer existem no CÓDIGO, não só no texto.
3. O mundo usa também: gente, bicho ou reino com a mesma coisa.
4. A prova da área passa, com medida de força onde houver luta; as antigas que ela toca também.
5. O texto da regra e o de como narrar, em `regras/NN_nome.md` (sem segredo; segredo em `regras/NN_SO_O_MESTRE.md`).
6. Nada pela metade: o que não ficou completo sai da tabela e vai para a lista de depois, dita no relatório.
