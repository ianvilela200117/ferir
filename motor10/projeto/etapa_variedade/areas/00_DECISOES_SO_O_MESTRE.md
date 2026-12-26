# DECISÕES DO INTEGRADOR sobre os desenhos (SÓ O MESTRE). Valem por cima do que cada desenho diz.
## Comum
1. **A fila das novidades** é `fila.py` (do integrador): `fila.vez(E, area)` diz se já pode, `fila.marca_ef(E, area, chave)` devolve o efeito que ocupa a vez. Uma novidade a cada 7 dias em todo o mundo, nunca com 5 ou mais pedidos na caixa. Todas as áreas usam; ninguém tem fila própria (a 13 não usa 10 dias).
2. **Pontos novos aceitos** no quadro: `viagem.encontro`, `peca.preco`, `sala.entra`, `queda.decide`, `queda.oficina`, `ato.tranca`. `porta._no_quadro` também chama `missao.trama`.
3. **O despertar** é contado só por `nucleos.desperta_ef(E, feito, n)` (área 3), com chave por feito: o mesmo feito não soma duas vezes, venha de que área vier.
4. Nome de matéria: vale sempre a chave da área 1. Reinos: `r_orvalia r_quitania r_grundar r_mares`.
5. Nenhum lugar, ficha ou evento conta segredo ao jogador. Segredo no código: em arquivo `tabelas_X_SO_O_MESTRE.py`? Não: em `tabelas_segredo.py`, um só para todas as áreas (cada uma no seu bloco), com o aviso no topo. O módulo lê dali.
## Por área
- **1/13:** `manda` tem a tabela na 01 e a função na 13; o bônus de mapa é a folha na mão de quem vai.
- **9/14/16:** falsário e rival que copia são pessoas diferentes; a tabela do falsário é a da 16; as quebras de `parte` e `banco` da 9 apontam para ela. Um drama de aprendiz por vez.
- **12:** cofres dos reinos ficam fora de `prata_do_mundo`; `reinos.prata_total` soma tudo e a prova confere que não muda. O caixote da Feira não cria peça: sem peça sem dono, dá matéria. Quatro fatias, com prova entre elas. O tempo do Credor (28 dias) aceito. O detido do grau 1 pode forjar e falar; da cela (graus 2 e 3), só o que a pena permite (regra da 15).
- **13:** `sala.entra(E, pid, sid)` é ponto do quadro. `lugar.regra`: um dono por vez; a roupa certa é preparo e não se cobra duas vezes. `missoes.limpar/investigar` aceitam o fim que fecha a masmorra. Os três passados propostos: aceitos, se nenhuma linha da crônica mudar. Campos novos conferidos na forma, com `.get` (masmorra velha não os tem).
- **14:** a idade mínima de corte e de amor, no jogo inteiro, sobe de 16 para **20**, dos dois lados (`tabelas_lacos.CORTE_IDADE`). O segundo item do §3: aceito, com o cuidado escrito ali (os registros do save não mudam). As 13 pessoas de peso da 12 entram à mão.
- **15:** a missão da entrada que trata de morte por misericórdia **sai**; entra outra da lista. Três entregas.
- **16:** duas entregas (marca, depois casa). A gente citada que já morreu no save sai (usar a troca da 15). O nível 4 da casa serve à saga da Mítica como lugar de esforço, nunca no lugar do lugar especial. O testamento leva a folha do mapa; a página de cabeça não.

# TRILHO A (a forja e a luta), e o que é comum aos dois
## O que o integrador escreve (as áreas só usam)
- **`essencias.no_corpo(pecas, corpo=None)`**, uma vez só, com tudo o que foi pedido: liga `casa-` lida por `materiais.vozes(it)`; `casa-igual` conta 2 no coro; a voz do corpo (passiva de grau 3) entra na briga e no coro, fora do corte das três, sem dar efeito sozinha; o gole (`corpo` traz) entra como peça a mais e ocupa voz; ferramenta fora da conta; peça com `gasto` calada; devolve o nível do coro e a peça que fala. `da_peca` respeita `segunda_n`.
- **`essencias.poe_na_ficha(f, pecas, armas, corpo, cara)`** escreve `f['ess']` e, em cada arma, `w['ess']`, no formato do desenho 06, seção 2.1. Um dono só: as áreas 5 e 6 chamam e leem, nunca escrevem outra conta. Refaz-se ao abrir, sacar, calar, acordar e quebrar.
- **`tabelas_essencias.PROCESSO_TETO = (-8, 12)`**: o teto comum do que trato, fogo, liga e passiva somam no Processo, para 1, 4 e 9 juntas.
- **`fila.lua(E)`**: 'cheia' quando `dia % 28 == 0`, 'nova' quando `dia % 28 == 14`, senão ''. Ninguém calcula lua por fora.
- **`caderno.esquece(E, pid, chave)`**, e os capítulos que as áreas pediram (`gente`, `obra`, `lado`, `apuro`, `falha`, `jeito`, `fogo`, `mao`). Capítulo novo: `caderno.CAPITULOS.append` no módulo da área.
- **`tabelas_segredo.py`**: um dict por área (`MATERIAIS`, `EFEITOS`, `OFICIOS`...). O programador TEM licença de abrir a seção de código do `NN_SO_O_MESTRE.md` da sua área e copiar para lá.
- **Pontos novos aceitos no quadro:** `luta.dado`, `luta.quebra`, `luta.cura`, `luta.firmeza`, `luta.agarra`, `peca.revendida`, `venda.recusa`, `conserto`. `obra.fechou` avisa também na perda, na leva e no tipo `outro`. `luta.bateu` recebe também `dx`. `S['gv']` (o golpe aberto: `aparado`, `falta`, `prot`) logo depois do dado, só com `S['var']`.
## Regras que valem para todos
1. **Poder que se ativa na luta:** `chamar NOME [em ALVO]`, em 2, 3, 5 e 8. `usar` fica para o que o motor já tem.
2. **`tomar`:** arma, frasco e dose são da 5; símbolo, chifre, bolsa e o resto são da 11. A 11 lê primeiro e passa adiante o que não é dela.
3. **O defeito em dobro** é um só: o do coro, uma vez por pessoa, conta feita na 6. O defeito próprio da matéria nunca dobra. As áreas 1 e 5 não multiplicam.
4. **Os níveis:** o de cima TOMA O LUGAR do de baixo. O de baixo só volta quando o de cima não pode falar (gasto, ou esperando). Vale na arma, na veste e no foco.
5. **RESPOSTA** (o que cala cada essência): a tabela é da 1, a leitura é de `reacoes.calada(S, f, essencia, uso, alvo=None)` (2). Na veste, "alvo" é quem bate.
6. **`racha`** é da 2; a quebra da 3 a chama.
7. **Coluna `ferramenta`** das essências: dona, a 6. **Coluna `coleta`:** dona, a 1 (regra e número).
8. **Nada muda sem o marco.** A conta nova de vaga de passiva (9) só vale em mundo com o marco `entrada/variedade`: nenhuma prova antiga pede referência nova. Na entrada do save ninguém perde habilidade, vaga nem golpe que já tem.
9. **Uma peça, uma martelada por luta:** Costura (16), Eu Sei Onde Quebra (8) e Malhar a Peça (5) dividem o mesmo uso, em `peca/IID.usou`.
10. **Rival que quebra e quebrador** nunca no mesmo ano: a trava é `mundo.oculto['oficina/quebra_ano'] = ano`.
## Por área
- **1:** 16 Raros aceitos. As 8 matérias provisórias da 12 viram as da 1; `linho-de-jura` e `barba-do-fundo` entram com a 12. Parte de chefe paga a matéria principal de uma obra inteira.
- **2:** as Lendárias que já têm lenda ficam sem decreto. Usos de semana e de mês em `peca/IID.usou`. Mão Dada e Enxerto: conferir com a 4; se repetirem, sai o da 2.
- **3:** três entregas (quebra e espécies; partes e chefes; núcleos). Bicho grande: uma rodada a mais só na primeira quebra. Peça dada cala o defeito da essência. Rival, masmorra e dragão gravam `nucleo_de`, `nucleo_cat` e `abatido`.
- **4:** três entregas. Os seis bens da magia: a obra na 4, a ficha e a regra na 7. `ultimo` entra em `queda.decide` depois dos outros, um por pessoa por dia. A Rocha e o Chão dos Sinos ficam como lugares da 4, sem tomar `lugar.regra`.
- **5:** o jeito de cada tipo de arma fica fora do teto da essência; jeito + essência juntos: teto da essência + 6.
- **6:** a peça dada e a capa obedecem às regras 3 e 4 acima.
- **7:** `FEITICO_ESS` mora na 7 (`tabelas_elementos`) e a 6 lê. **Terra sem magia** responde por uma função só, `elementos.surdo`; **salto**, por `elementos.balanca` e `elementos.fechado`: 2, 6 e 13 chamam. A 7 escreve `oculto['lei_salto']`; a 12 lê e pune. Prego cego e mordaça (cat 2 com matéria de cat 3): aceitos, só esses dois.
- **8:** origem nova `criada` (teto 3) aceita. A conta de vaga que pula o registro com `fora` é da 9. A corda é um bem só, com a 11. As `FIXAS_ATIVAS` vão para `tabelas_segredo.py`.
- **9:** vaga de passiva própria aceita, de 3 a 12, com a regra 8 acima. O falsário é registro da 16. O aprendiz: o sonho, a escola e a oficina são da 16; a mão e o passo são da 9.
- **10:** duas entregas. Quem ficou solto na Plena usa a vaga que a 9 deixou.
- **11:** o teto do cenário (+3 a +8 por coisa; +12 para o bando inteiro) aceito, desde que cada coisa tenha resposta e o inimigo também use. A queda da beira pode passar do teto de 20% de dano de cena: exceção única. `viagem.acerta` só muda quando há `S['acordo']`. As contas `S['rendido_morto']` e `S['poupou']` são daqui; 1, 2, 9, 12 e 14 leem.

# DEPOIS DOS CRÍTICOS (valem por cima do que está acima, se brigarem)
## O ritmo das novidades
- **Duas filas, para o mundo não parar nem despejar.** `fila.vez(E, area)` é da novidade GRANDE (chefe, núcleo, reino, lugar de regra própria, arco, encomenda com dilema, saga): uma a cada 7 dias, no mundo todo. `fila.vez(E, area, miuda=True)` é da miúda (espécie comum, boato, achado, matéria de praça, sinal): uma a cada 3 dias, nunca no dia de uma grande. Quem espera há mais tempo passa na frente (`fila.espera_ef`, chamada todo dia por quem quer a vez).
- A data escrita em cada calendário é só "o dia mais cedo". O que ELE provoca (foi lá, perguntou, forjou, matou) nunca espera fila.
## O que o integrador liga antes das áreas
- Pontos: `viagem.encontro peca.preco sala.entra queda.decide queda.oficina ato.tranca peca.revendida venda.recusa conserto vencido luta.dado luta.quebra luta.cura luta.firmeza luta.agarra luta.recusa luta.acaba`. `S['gv']` é guardado e devolvido quando um golpe acontece dentro de outro. `S['anda']`. Ação de módulo que custa mais de uma: `f['var_mais']`.
- `queda.decide` corre antes de a morte ser gravada; na luta, quem segura é `luta.caiu`. O `ultimo` da 4 usa `luta.caiu` e pergunta no fim: aceito.
- `conserto`: antes, `obra.recusa` com `tipo='conserto'`; no fim, o aviso `conserto` (`E, pid, iid, q`).
- `['item', IID, 'dur_max', 'soma', -n]`: só para baixo, mínimo 1.
- Todo módulo da etapa entra em `tabelas_mundo.MODULOS`, no fim. `corda` entra em `BENS`, sem preço de loja (1 pano e 1 couro).
- `caderno.TOTAL[capítulo]` aceita várias contas: `caderno.soma_total(cap, fn)`; cada área conta só as páginas dela.
- `estado.carrega` guarda quem é o jogador para o nome na tela; `porta.bem_de` pergunta a `materiais.qual`. O amuleto e o foco que têm essência e nenhum efeito entram na luta.
## Por área
- **1:** o lado do trato que nasce com defeito em dose 2 continua: é escolha de quem forja. Toda peça passa por `materiais.vista` antes de `essencias.poe_na_ficha` (quem chama é a 6). `peca/IID.alma_dorme` = o dia em que acaba.
- **2:** as duas linhas em `luta.py` e a de `caca.acaso` são aceitas; escreve-as o programador da 2, marcadas. Mão Dada e Enxerto ficam os dois.
- **3, 4:** chave de feito sempre com `/`. O despertar da Mítica `muda` é disparado pela 4. O Credor vale pelos 28 dias depois do quarto sinal da 12.
- **5:** três entregas (jeitos, tipos e respostas; as essências; a ferida, as páginas e o mundo). Família nova e árvore do punho ficam para depois da etapa. **Um ferro por corpo:** `e['ferro'] = {de, iid, area}`, escrito por 5 e 8. A voz de podridão grava `e['rx_podre']`. Som 1 da veste e o montante não somam.
- **6:** três entregas (veste, foco e coro; ferramenta; cortes, passos, conjuntos e o que a roupa diz). `vestes.refaz(S, f)` é a única porta que as outras chamam. Gole na luta: `f['vs_corpo']['gole']`.
- **7:** a casa acesa é uma conta só, `elementos.acende` e `S['el']['acesa']` (2, 5 e 11 usam). O sorteio antigo de feitiço pula os que têm `var=True`.
- **8:** duas entregas (lutar e forjar; o resto).
- **9:** a conta de vaga sabe do marco por `arvore.registra(E)`, em `estado.carrega`. **Matar rendido zera** a `mao_poupa`; **matar caído tira 1**.
- **10:** `luta.recusa` e `dur_max` aceitos.
- **11:** três entregas. `desafeto._serve` pula quem saiu quite.
- **12:** a força de Orvália na borda de Castro Branco baixa de 7 para 4: as três fronteiras no mesmo ritmo (21 em 100). As áreas 7, 10, 15 e 16 chamam `reinos.crime`.
- **13:** três entregas. `sombra.py` e `unica_oficio.py` perguntam pela boca da masmorra (uma linha cada).
- **14:** duas entregas. `alma/semana` conta o ato de laço da semana, e a 10 a usa. Trégua (16): em vez de degrau, baixa a chance de ele falhar.
- **15:** `erva_em_dobro` sai também do sorteio e do código: no lugar entra `herda_a_briga` (quem pede quer que você resolva a briga que o pai deixou, e não diz que o outro lado tem razão), com os mesmos campos dos outros 19. Os dois pedidos abertos não são regravados (`LIDOS`).
- **16:** sim aos seis pedidos do §25 e à linha do golpe que não mata; a prata da arca conta na prata do mundo; a bigorna de carroça vale onde há `oficina_viva.carroca`; `o['velha'] = True` quando a mão velha salva a obra.
