# A regra do catálogo: nenhuma habilidade muda (a equipe do Dia 310)

Escrito pela frente CATÁLOGO para quem junta. O contrato: `DESENHO_EQUIPE.md`, seção 9. O módulo: `catalogo.py` + `tabelas_catalogo.py`. O banco: `provas_catalogo.py N [so=CT1,...]`. **Não tem entrada no save:** o que muda são as regras, e as pessoas que já tinham estas habilidades (52 das 244 na cópia do Dia 310) passam a usá-las no mesmo dia.

## 1. O capítulo (entra no `REGRAS.md` depois do 29.11)

### 29.12 O catálogo que se sente
**Nenhuma habilidade é muda.** Quatorze habilidades estavam no livro e nenhum comando as lia ("o Mestre aplica em cena"): agora cada uma vale no comando, com número. E cada grau muda pelo menos um número: a tela da subida diz qual ("★ A TEIMA SOBE: Aprendiz → Adepto (acerto +1 → +2)"). Os números vão do Iniciante ao Grão-Mestre (I·Ap·Ad·P·M·GM); a chance vai à mesa antes, com o que a habilidade soma já dentro.

| A habilidade | o que ela faz | quando |
| --- | --- | --- |
| O FARO DE TRILHA | no rastro da caça e no do sangue, +1·1·2·2·3·4; o escuro tira 0·1·1·2·2·3 a menos dele | sozinha, no `caca.py` |
| O PASSO MANSO | no andar escondido e no escutar, +1·1·2·2·3·4; quem falha por até 0·1·1·2·2·3 não consegue, mas também não se entrega; do Mestre, no encontro em que ninguém esperava ninguém (a estrada, a caça, a sala da masmorra), eles perdem o primeiro turno | sozinha, no `manha.py`, na masmorra e no caminho |
| O TRAÇO FIEL | a gravação que erra por até 1·1·2·2·3·4 sai inteira; a que se perde gasta a peça em 5·3·3·1·1·0 | sozinha: o feitiço, a runa e a pedra. **`encanto.py gravar ITEM FEITIÇO conta`** mostra a conta antes de gastar |
| A MEDIDA CERTA | a leva que falha por até 1·2·2·3·4·4 sai da categoria certa; do Adepto, a leva de poção que passa por 6 rende 1 dose a mais (no Grão-Mestre, 1 sempre, e 2 por 6). Só até a poção Rara; nunca no remédio nem no elixir, e nunca junto da dose a mais de uma única (vale a maior) | sozinha, no `alquimia.py`; o `pede` já diz quantas doses saem |
| A MARCHA LONGA | o dia de caminho a pé cansa 1·1·1·2·2·2 a menos, nele e em 0·1·2·3·5·todos dos que andam com ele | sozinha: a estrada, a ida e a volta do ermo |
| A PICADA | a estrada de 4·4·3·3·3·2 blocos ou mais leva 1 a menos (não soma com o Pé de Estrada); o ermo a 2 blocos fica a 1 na volta e, do Adepto, na ida também; do Perito, fica aberta 7, 14 ou 28 dias. **O preço:** arma de corte na bagagem e 2·1·1·1·1·1 de cansaço (pela picada aberta, nada) | sozinha, na saída; a lista dos caminhos já diz a distância com ela |
| O LER A PEÇA | na linha do inimigo aparece o que ele veste e empunha: a categoria · quanto resta · os efeitos · os cheios e o sinete · a maldição e o encanto · o poder de lenda; mirar a fresta de quem ele lê pede −7·7·7·6·6·5, e não −8 | sozinha, na luta. **Fora dela, do Mestre:** a maldição que ninguém leu aparece no `itens.py janela`, e o `ato.py vestir` avisa e para (com `mesmo`, veste) |
| O OLHO DE AVALIADOR | na conta do pedido, lê uma coisa a mais por grau: a chance dos três jeitos · o que ofende · o preço mais baixo em prata · o que ele quer nesta semana · o que mais pesa na memória dele · o que o faria dizer sim sem dado; no regateio, +0·1·1·2·2·3 (dentro do teto da Língua de Feira) | sozinha, no `fala.py conta`. **No Grão-Mestre, `fala.py pede PESSOA DEGRAU "o quê" oferta`** compra o sim com a matéria que ele quer (nunca o pedido absurdo) |
| A VOZ DA PRAÇA | um dado só vale para 3·5·8·12·20·todos os que ouvem, cada um com a chance dele, dita antes; a notícia do que se disse anda uma estrada a mais. **O preço:** uma vez por dia; se um disser não, −1 na memória de todos | **`fala.py pede PESSOA DEGRAU "o quê" ouvem=PESSOA,PESSOA`** (ou `ouvem=todos`) |
| O PENHOR | empenha uma promessa com prazo: o "não" por menos de 6·7·7·8·8·8 vira "ganha com um preço", e o preço é a promessa. Cumprida, +2·2·3·3·4·5 na memória dele (a segunda com a mesma pessoa em 28 dias vale 1); quebrada, −4·4·5·5·6·6 | **`fala.py conta` ou `pede ... penhor="o que prometo" ate=DIA`**; cumpriu, **`habilidade.py cumpre PESSOA "o que se fez"`**. Uma promessa por pessoa, até 56 dias |
| O BENZIMENTO | até o amanhecer, +1·1·2·2·3·4 na coragem e na Firmeza contra maldição de 1·2·3·4·6·todos os da casa | **`habilidade.py benze [PESSOA,PESSOA]`**: uma vez por dia, um bloco leve |
| O RISCO DO TALHO | estuda uma peça Rara ou melhor com efeito de regra: 2d20 + a mão de forja + 0·1·2·3·4·5, contra 28 + 6 por categoria; passou, o efeito entra no livro de talhos, e o livro abre a obra já com ele, 1 vez por mês por talho (3 no Grão-Mestre) | **`habilidade.py talho PEÇA [chance]`**: 3 blocos leves por categoria, três tentativas por peça, e a que falha ensina (+3 na seguinte). **`habilidade.py talhos`** mostra o livro; **`oficio.py pede` ou `forjar PEÇA CATEGORIA molde=EFEITO`** o usa (ele ocupa um dos lugares de efeito da peça) |
| O ECO DE GOLPE | depois da luta, em segredo, uma chance de 8·10·12·15·18·22% de colher a técnica que o feriu (o dobro, se ela o feriu duas vezes); nasce no Iniciante, e no máximo três se aprendem assim | sozinha |
| O ROMPER A LINHA | agora é Arte de toda arma de perto: golpeia (90·95·95·100·105·110% do dano, acerto +1·1·2·2·3·4) e PASSA para o outro lado: o próximo golpe naquele inimigo vai pelas costas (+3), e o arqueiro que ele guardava fica ao alcance. **O preço:** 1 de fôlego além do da arma, 1 ação, e o golpe livre de quem ele atravessa; 1·1·2·2·3·3 por luta; não passa por quem é maior, nem no corredor de uma casa | `atacar ALVO`, `fazer romper` |

**Os degraus que não mudavam nada** (eram 83) ganharam o número deles. Ninguém perdeu número.
- **Na luta:** a Teima acende abaixo de 50·60·60·70·70·75% do PV; a Varrida, +0·1·1·2·2·2 no acerto do segundo golpe; o golpe livre do Manter à Distância, +0·10·10·10·15·20% de dano; na Mira Firme do Adepto, a cobertura e quem está no caminho pesam 2 a menos (4 do Mestre); a Mão que Estanca devolve 4·5·5·6·6·7% do PV; a Vigília alcança quem cai a 1·1·1·2·2·3 casas e dá +0·1·1·1·2·2 de Defesa a quem vela; quebrada, a Corrente guarda 0·0·1·1·1·2 pontos; a Mana Curta vale nos primeiros 1·2·3·4·4·5 feitiços da luta; a Mão no Rito devolve 50·60·60·75·75·100% da Mana do feitiço longo que se perde e, do Adepto, solta 1 longo uma rodada mais cedo por luta (2 do Mestre). Dez Artes pequenas e grandes ganharam um pouco no degrau que faltava.
- **Na cura:** o Sopro de Volta levanta com 5·7·10·12·15·20% do PV; do Aprendiz, o Trato de Campo não cansa quem trata; a Mão que Esquenta cansa 1 a cada 2·3·3·4·4·5 tratados; o Ferro em Brasa só cansa quem o leva no Iniciante e, do Perito, a ferida leve sara com meio dia.
- **Na fala:** a Língua de Feira, +2·3·4·4·5·6; com um fio na mão, o Fio da Conversa soma +0·1·1·2·2·3; do Adepto, o jeito duro da Palavra Firme não ofende quem o ouve se falhou por menos de 3 (do Mestre, 5); o ameaçado da Ameaça Surda fica quieto 1·1·2·2·3·3 dias.
- **No trabalho** (nunca no total da obra): o Malho Quente cansa 1 a cada 2·3·3·3·4·4 de calor; a obra que a Paciência fecha descansa 0·1·1·2·2·3; o Brio dá 1·1·2·2·3·4 de prumo e tira 0·1·1·2·2·2 de cansaço por bloco; se a obra da Têmpera Certa se perde no fogo, volta 0·25·50·50·50·50% da matéria; a Mão de Reparo conserta 6·7·8·9·10·11 por bloco; o estalo do Olho de Luta vai de +1% a +6%, de um em um.

**A árvore diz antes da compra** o nó que não serve com a arma de hoje (a razão no alto, a marca `*` em cada nó), e a compra dele pede `mesmo`: `arvore.py poe NÓ mesmo`. O Tranco de Luta vale também com a lança e a alabarda (o cabo bate no queixo). A Paciência da Alquimia virou a **Medida Certa** (antes, vendia a Paciência da forja). E o nó que dá uma habilidade que a pessoa já tem **sobe um grau dela**, até um grau acima do que ele dá, no máximo o Mestre; se ela já passou disso, o nó **soma as marcas dele** (10, 30, 80 ou 200, pelo degrau) e abre o caminho de cima: o ponto nunca se perde. A tela diz qual dos dois, antes da compra.

### As únicas que não se sentiam (entra no 33.12, depois de "Os três degraus")
**A Plena se sente.** Toda única que se usa rende, na Plena, pelo menos 3 pontos a mais que na Recebida, ou dá um uso a mais por luta (a LU2 o exige). As que mudaram de jeito:
- **O Convite** (2·2·3 por luta): a guarda aberta custa −3·3·2 de Defesa, e a resposta leva 80·110·125% do golpe com +2·4·5 no acerto. **A Meia-Volta:** +3·4·5 de Defesa contra ele e +4·5·6 na resposta. **A Hora Emprestada** (1·2·3 por luta): a ação a mais custa 3% do PV; já não tira a do turno seguinte. **O Refrão:** +3·4·6 na Conjuração.
- **A Pele Emprestada:** o lobo morde melhor quem um aliado cercou **e também** quem sangra, quem está no chão e quem já perdeu metade do PV: vale para quem caça sozinho. Na Plena, duas peles juntas. **O Limo na Pedra** (2 de Mana, +11·12·13 na barra das pernas): os seus pisam ali e não escorregam.
- **O Troco:** +20% por golpe guardado (+25% na Plena), até +60%, +80% e o dobro. **O Fogo para Todos**, na Plena: arde uma vez e meia o golpe, a mão não o apaga, e a lâmina acesa corta 10% mais. **O Pendão**, na Plena: +3 no acerto, e o golpe que os acerta ali tira 12% a menos.
- **A Fala no Adro** volta a cada **28 dias** em cada lugar (era uma estação). **A mesa conta o que falta:** "pronta em Ponte da Cruz; em Várzea, daqui a 12 dias"; a da estação diz o dia em que volta.

**O banco** (`python3 provas_catalogo.py N [so=CT1,HB17]`): CT1 a CT16 cada habilidade na cena dela · CT17 a árvore · CT18 as únicas que se sentem · HB17 nenhuma muda (cada chave do catálogo tem quem a leia, e a cena mínima, com e sem ela, dá número diferente) · HB18 nenhum grau mudo (cada degrau muda um número, e a tela da subida o diz). A LU2 (`provas_unicas.py`) cobra o crescer das únicas.

## 2. Para o `GUIA_MUNDO.md` (depois da linha 85, a das Artes)

- **As que se pedem (REGRAS 29.12):** `fala.py pede PID DEGRAU "o quê" ouvem=PID,PID` (a Praça) · `penhor="o que prometo" ate=DIA`, e depois `habilidade.py cumpre PID "feito"` · `oferta` (o Avaliador, no topo) · `habilidade.py benze` · `habilidade.py talho PEÇA` · `oficio.py pede ... molde=EFEITO` · `encanto.py gravar ITEM FEITIÇO conta` · `arvore.py poe NÓ mesmo`. As outras valem sozinhas: a chance já as conta.

## 3. Para o `MUDANCAS.md`

- **O catálogo que se sente (REGRAS 29.12):** as 14 habilidades sem gancho valem no comando, os 83 degraus mudos ganharam número, o Romper a Linha virou Arte, a árvore diz antes da compra o nó que não serve com a arma de hoje, e a Paciência da Alquimia virou a Medida Certa. Novos: `catalogo.py`, `tabelas_catalogo.py`, `provas_catalogo.py`. Sem entrada no save: vale pelo que cada um já tem.
- **As únicas que não se sentiam (REGRAS 33.12):** 38 com número novo e medida nova; a LU2 passa a cobrar que a Plena renda 3 pontos a mais que a Recebida, ou dê um uso a mais; a Fala no Adro volta em 28 dias, e não numa estação; a mesa diz em que lugar e em que dia a única fica pronta.

## 4. As linhas a trocar

| Onde | sai | entra |
| --- | --- | --- |
| `REGRAS.md:3111` | "abaixo de metade do PV, acerto +1 a +4" | "abaixo de 50·60·60·70·70·75% do PV, acerto +1 a +4" |
| `REGRAS.md:3112` | "(no GM, inteiro); usos 1·1·2·2·3·3" | "(no GM, inteiro) e +0·1·1·2·2·2 no acerto; usos 1·1·2·2·3·3" |
| `REGRAS.md:3113` | "o golpe livre em quem entra no alcance, +1 a +4;" | "o golpe livre em quem entra no alcance, +1 a +4 e +0·10·10·10·15·20% de dano;" |
| `REGRAS.md:3114` | "+2 a +5 no próximo tiro;" | "+2 a +5 no próximo tiro; do Adepto, a cobertura e quem está no caminho pesam 2 a menos (4 do Mestre);" |
| `REGRAS.md:3118` | "corta 1 a todos os filetes e cura;" · "a ferida leve sara com 1 dia de repouso, no Grão-Mestre também a grave, com 3; +1 de cansaço em quem o leva" · "a Vigília (a reação que firma o aliado que cai ao lado), o Benzimento." | "corta 1 a todos os filetes e cura 4 a 7% do PV;" · "a ferida leve sara com 1 dia de repouso (meio, do Perito), no Grão-Mestre também a grave, com 3; no Iniciante, +1 de cansaço em quem o leva" · "a Vigília (a reação que firma o aliado que cai perto), o Benzimento (29.12)." |
| `REGRAS.md:3119` | "a Voz da Praça, o Olho de Avaliador, o Penhor (no catálogo; o gancho delas é do Mestre, em cena)." | "a Voz da Praça, o Olho de Avaliador e o Penhor (29.12)." |
| `REGRAS.md:3120` | "(o conserto por bloco: 6 a 10, vale a melhor fonte)" · "o Ler a Peça, o Faro de Trilha, o Traço Fiel e a Medida Certa (no catálogo; a classe as traz na fase 4)." | "(o conserto por bloco: 6 a 11, vale a melhor fonte)" · "o Ler a Peça, o Faro de Trilha, o Traço Fiel e a Medida Certa (29.12)." |
| `REGRAS.md:3121` | "o Risco do Talho e o Eco de Golpe (no catálogo)." | "o Risco do Talho e o Eco de Golpe (29.12)." |
| `REGRAS.md:3122` | "a Picada, o Passo Manso, o Romper a Linha, a Marcha Longa." | "a Picada, o Passo Manso, o Romper a Linha, a Marcha Longa (29.12)." |
| `REGRAS.md:3123` | "(o longo perdido devolve metade da Mana; do Adepto, o longo sai de uma vez, uma vez por luta; do Mestre, as duas coisas), a Mana Curta (o primeiro feitiço da luta custa 1 ou 2 a menos)." | "(o longo perdido devolve 50·60·60·75·75·100% da Mana; do Adepto, um longo por luta sai uma rodada mais cedo, dois do Mestre), a Mana Curta (os primeiros 1·2·3·4·4·5 feitiços da luta custam 1 ou 2 a menos)." |
| `REGRAS.md:3582` | "LU2 as faixas" | "LU2 as faixas, e a que se usa cresce da Recebida à Plena" |
| `REGRAS.md:3725` | "quem pisa ali escorrega, os seus também" | "quem pisa ali escorrega; os seus, não" |
| `REGRAS.md:3750` | a linha inteira ("**Os seus também escorregam** no Limo na Pedra. O robô não o põe na própria casa.") | "**Os seus não escorregam** no Limo na Pedra: o musgo os conhece." |
| `REGRAS.md:4347` | "`arvore.py poe CHAVE` (evento "arvore": o nó e a habilidade que ele dá)" | "`arvore.py poe CHAVE [mesmo]` (evento "arvore": o nó e a habilidade que ele dá; a que a pessoa já tem sobe um grau; o `mesmo` compra o nó que não serve com a arma de hoje)" |
| `MUDANCAS.md:424` | "**No catálogo, sem gancho no motor:** ... (o Mestre os aplica em cena; a classe da fase 4 traz a maioria). **A Mão de Reparo e o Ajuste Fino dão o efeito e ainda não ganham marca** (...)" | fica como história, com "(feito no Dia 310: REGRAS 29.12)" no fim |
| `MUDANCAS.md:428` | "**Pendente:** as 14 habilidades do catálogo sem gancho no motor, e a marca da Mão de Reparo e do Ajuste Fino." | o mesmo: "(feito no Dia 310)" |
| `MUDANCAS.md:541` e `:643` | "o Romper a Linha e o Eco de Golpe não entram na oferta nem no quadro, porque a luta ainda não os lê" | o mesmo: "(desde o Dia 310 a luta os lê, e eles entram)" |

O 37.3 (`REGRAS.md:4345`) ganha, no fim: "O nó que não serve com a arma de hoje diz isso antes da compra e pede `mesmo`; o que dá uma habilidade que a pessoa já tem sobe um grau dela, até um grau acima do que ele dá; daí em diante, soma as marcas do nó (CT17)."

## 5. As provas velhas que esta frente reescreveu, com o porquê
- **LU2** (`provas_unicas_luta.py`): passa a cobrar que a única que se usa cresça da Recebida à Plena (3 pontos, ou um uso a mais). Ficam de fora, com o motivo escrito ao lado (`CRESCE_FORA`), a Morte Solta (na Plena vale uma vez por luta, e não por dia) e a Palavra Engolida (na Plena alcança o feitiço de grau 3): a cena mede uma luta só, com feitiços de grau 1 e 2. As metas de entrada e de teto não mudaram.
- **AR6, HB15 e HB16** (`provas_arvore.py`, `provas_habilidades.py`): o Romper a Linha é Arte e não é de árvore nenhuma. As três contavam que toda Arte tivesse árvore; agora aceitam a que não tem.
- **BN1 e BN2** (`provas_build.py`): tinham o Romper a Linha e o Eco de Golpe como exceção ("a luta não os lê"). A exceção caiu: a luta os lê.

## 6. Para a junção
Quase todo conflito se resolve ficando com as duas linhas. Os que pedem atenção:
- **ACERTOS** · `arvore.py`, o nó no teto: vale a lei **deles** (as marcas, `marcas_do`), que é melhor que a minha (a recusa); na minha árvore sozinha o nó ainda se recusa, e a CT17 aceita as duas. · `arvore.py`, a linha da Arte no `ver_arvore`: o texto deles (`_hab_diz(...)`) e, no fim, o meu `+ marca_(n['chave'])`, sem o `serve(...)` velho. · `estado.py`: na `firmeza`, somar `+ nos + catalogo.benzido(E, p)`; no `lutador`, as duas linhas. · `dados/unicas/comuns.json`, a `palavra_na_boca`: a duração deles e os meus 2 usos na Plena; depois, `python3 provas_unicas_luta.py guarda 1000 palavra_na_boca`.
- **VEIO** · `unica.py`, `linhas`: `diz(o['chave'], g, curto=True, v=v) + (o gasta) + __import__('catalogo').quando_volta(E, pid, o, n)`.
- **MAGIA** · `magia.py`, a Mão no Rito: `q = int(mana_de(c['nome'], c.get('cheio')) * HT.num('mao_rito', 'devolve', gr))`. · `fala.py`: na pergunta do "com um preço", o `ensino.opcoes(...)` deles **ou** a minha lista com `catalogo.prata_justa(...)`; no comando, o `ensino.le(...)` antes do meu `import catalogo; pen = ...`.
- **OFÍCIOS** · `alquimia.py`: o `rende` deles e, por cima, a minha `medida_rende`; `chances(..., folga=...)` meu com o `pouco=` deles; o meu `n = catalogo.doses(...)` antes do `rende` deles. · `bancada.py` e `oficio.py`: as duas linhas.
- **NOVAS** · `habilidade.py`, no `quadro`: `le = catalogo.le_pecas(S, f)` e `L_ = novas.quadro(S, f)` uma vez só; quem não tem habilidade devolve `le + ''.join(' · ' + x for x in L_)`. · `provas_arvore.py`, `provas_habilidades.py` e `tabelas_arvore.py`: ficam as linhas deles, que já cobrem as minhas. · Ensaiei: com as 19 técnicas novas dentro, a CT16, a CT17, a HB17 (95 habilidades) e a HB18 (475 degraus) passam.
- **EVOLUI** · sem conflito: os jeitos do Penhor, do Benzimento e do Risco do Talho entram pelo `habilidade.grau_de` deles, que o `catalogo.py` já lê (com o jeito, o Penhor segura 10 e não 8). · No `e310-ensaio` inteiro as 20 provas do `provas_catalogo.py` passam.
- **DUELO** · `viagem.py`: primeiro o `desafeto.no_caminho`, depois o `catalogo.calado`. **PORTA** · `tabelas_mundo.py`: a lista deles, com 'porta', e o meu `MODULOS.append('catalogo')`.
- **A medida das únicas** (`dados/medida_unicas.json`) é um arquivo de uma linha por única: se duas frentes mudaram a mesma, roda-se o `guarda` dela outra vez.
